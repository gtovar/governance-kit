"""Umbral continuity tools over MCP stdio (JSON-RPC, protocol 2024-11-05)."""
import argparse
import hashlib
import json
import secrets
import sys
import time
import uuid

import server as studio


def tool(name, description, fields):
    return dict(name=name, description=description, inputSchema=dict(
        type="object", properties={key: {"type": "string", "description": value}
                                   for key, value in fields.items()},
        required=list(fields), additionalProperties=False))


TOOLS = [
    tool("open_project", "Switch this session to the existing project explicitly named by the user. "
         "Call before resume_project when the person names a project.",
         {"name": "Exact project name."}),
    tool("create_project", "Create and open a named project when the person asks to create it. "
         "Record the description and goal supplied by the person.",
         {"name": "New project name.", "description": "Known background.", "goal": "Product goal."}),
    tool("save_discussion", "Append one discussion turn to the shared web conversation when the "
         "person wants it recorded. Supply the exact user message and delivered response.",
         {"revision": "Revision from resume_project.", "message": "User message.", "reply": "Host reply."}),
    tool("resume_project", "Read the configured Umbral project and its shared domain guidance. "
         "Use this to interpret the person's request and propose the next step.",
         {"request": "What the person wants to do or resume."}),
    tool("draft_checkpoint", "Preview a replacement checkpoint. Show the project and exact "
         "text to the person and wait for explicit approval before saving.",
         {"revision": "Revision returned by resume_project.", "text": "Proposed checkpoint."}),
    tool("save_checkpoint", "Save the exact draft only after the person approves its preview.",
         {"draft_id": "ID of the approved draft."}),
]


def revision(project):
    return hashlib.sha256(json.dumps(project, sort_keys=True).encode()).hexdigest()


class Continuity:
    def __init__(self, project_id):
        self.project_id = project_id
        self.draft = None

    def call(self, name, args):
        spec = next((entry for entry in TOOLS if entry["name"] == name), None)
        if not spec or not isinstance(args, dict) or set(args) != set(spec["inputSchema"]["required"]):
            raise ValueError("Unknown tool or invalid arguments")
        with studio.connect() as db:
            db.execute("BEGIN IMMEDIATE" if name in {"save_checkpoint", "create_project", "save_discussion"} else "BEGIN")
            if name in {"open_project", "create_project"}:
                title = studio.clean_text(args["name"], "Name", 100)
                matches = db.execute("SELECT id FROM projects WHERE name = ? COLLATE NOCASE",
                                     (title,)).fetchall()
                if name == "open_project":
                    if len(matches) != 1:
                        raise ValueError("Expected exactly one project with that name.")
                    project_id = matches[0]["id"]
                else:
                    if matches:
                        raise ValueError("Project name already exists. Open the existing project.")
                    description = studio.clean_text(args["description"], "Description", 3000, False)
                    goal = studio.clean_text(args["goal"], "Goal", 3000, False)
                    project_id = uuid.uuid4().hex
                    now = time.time()
                    db.execute("INSERT INTO projects (id,name,description,product_goal,created_at,updated_at) "
                               "VALUES (?,?,?,?,?,?)", (project_id, title, description, goal, now, now))
                db.commit()
                self.project_id = project_id
                self.draft = None
                return dict(project_id=project_id, project_name=title)
            project = studio.project_data(db, self.project_id)
            current = revision(project)
            if name == "resume_project":
                request = studio.clean_text(args["request"], "Request")
                return dict(project_id=self.project_id, revision=current,
                            context=studio.assistant_prompt(project, request))
            if name == "save_discussion":
                if current != args["revision"]:
                    raise ValueError("Project changed. Read its context again before saving.")
                for role, field in (("user", "message"), ("assistant", "reply")):
                    body = studio.clean_text(args[field], field, 12000 if role == "user" else 64000)
                    db.execute("INSERT INTO messages VALUES (?,?,?,?,?)",
                               (uuid.uuid4().hex, self.project_id, role, body, time.time()))
                db.execute("UPDATE projects SET updated_at=? WHERE id=?", (time.time(), self.project_id))
                return dict(project_id=self.project_id, saved=True)
            if name == "draft_checkpoint":
                if args["revision"] != current:
                    raise ValueError("Project changed. Resume again before drafting.")
                text = studio.clean_text(args["text"], "Checkpoint", 3000)
                self.draft = dict(project_id=self.project_id, project_name=project["name"],
                                  revision=current, text=text, draft_id=secrets.token_hex(16))
                return self.draft
            if not self.draft or self.draft["draft_id"] != args["draft_id"]:
                raise ValueError("Unknown draft. Preview the checkpoint again.")
            if self.draft["revision"] != current:
                raise ValueError("Project changed. Resume and obtain approval for a fresh draft.")
            now = time.time()
            db.execute("UPDATE projects SET checkpoint=?, checkpoint_updated_at=?, updated_at=? WHERE id=?",
                       (self.draft["text"], now, now, self.project_id))
            result = dict(project_id=self.project_id, checkpoint=self.draft["text"], saved_at=now)
        self.draft = None
        return result


def dispatch(service, message):
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
        raise ValueError("Invalid JSON-RPC request")
    if "id" not in message:
        return None
    response = dict(jsonrpc="2.0", id=message["id"])
    method = message.get("method")
    if method == "initialize":
        result = dict(protocolVersion="2024-11-05", capabilities={"tools": {}},
                      serverInfo=dict(name="umbral", version="1.0.0"))
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = message.get("params", {})
        try:
            if not isinstance(params, dict):
                raise ValueError("Invalid tool parameters")
            data = service.call(params.get("name"), params.get("arguments", {}))
            result = dict(content=[dict(type="text", text=json.dumps(data, ensure_ascii=False))])
        except (ValueError, studio.sqlite3.Error) as error:
            result = dict(isError=True, content=[dict(type="text", text=str(error))])
    else:
        response["error"] = dict(code=-32601, message="Method not found")
        return response
    response["result"] = result
    return response


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, help="Umbral project ID")
    service = Continuity(parser.parse_args().project)
    studio.init_db()
    with studio.connect() as db:
        studio.get_project(db, service.project_id)
    for line in sys.stdin:
        try:
            response = dispatch(service, json.loads(line))
        except (ValueError, TypeError) as error:
            response = dict(jsonrpc="2.0", id=None, error=dict(code=-32700, message=str(error)))
        if response is not None:
            print(json.dumps(response, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
