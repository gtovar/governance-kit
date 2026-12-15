"""Record screen design evidence and render a local, read-only history."""
import argparse
import hashlib
import html
import json
import subprocess
import sqlite3
import sys
import tempfile
import uuid
from contextlib import closing, contextmanager
from functools import cache
from pathlib import Path

STAGES = {
    "Task and sources": ("task", "rules"),
    "Flow and structure": ("flow", "alternatives"),
    "Interface and handoff": ("brief", "acceptance"),
    "Build": ("implementation",),
    "Verification": ("checks", "user-observation"),
}
STAGE_NAMES = ("Entender la tarea", "Diseñar el recorrido", "Preparar la entrega", "Construir", "Verificar")
LABELS = dict(zip((key for group in STAGES.values() for key in group),
                  ("Necesidad de la persona", "Reglas y permisos", "Flujo de uso", "Opciones de diseño",
                   "Especificación", "Criterios de aceptación", "Implementación", "Pruebas", "Observación de usuarios")))
STATUS = {"pending": "Sin documentar", "in-progress": "En curso", "blocked": "Por resolver",
          "completed": "Completado", "not-applicable": "Fuera del alcance"}
QUESTIONS = dict(zip(LABELS, (
    "¿Quién necesita hacer qué y con qué resultado?",
    "¿Qué fuente autoriza la acción y define sus condiciones?",
    "¿Cómo se entra, se decide, se recupera y se sale?",
    "¿Qué opciones se compararon y qué justifica la elección?",
    "¿Dónde se describe la pantalla y su alcance?",
    "¿Qué resultados observables debe cumplir?",
    "¿Qué versión implementó el comportamiento acordado?",
    "¿Qué casos pasaron y en qué entorno?",
    "¿Qué pasó cuando una persona representativa probó el flujo?",
)))
ORIGINS = {"declared": "Declarado por el agente", "reviewed": "Revisión humana registrada",
           "observed": "Capturado por el sistema", "gate": "Capturado por el sistema",
           "request": "Encargo registrado", "summary": "Declarado por el agente"}

CONTROLS = {key for group in STAGES.values() for key in group}
OPTIONAL = {"alternatives", "user-observation"}
BEFORE_BUILD = tuple(control for group in list(STAGES.values())[:3] for control in group)
RESOLVED = {"completed", "not-applicable"}
STATES = ("pending", "in-progress", "blocked", "completed", "not-applicable")
VERSION = "screen-v2"
MISSION_STATES = (*STATES, "partial")
MISSION_LABELS = {**STATUS, "pending": "Planificada", "completed": "Aplicada", "partial": "Parcial"}
MISSION_PREFIX = "mission:"
PATTERNS = (
    ("detail", "Detalle dedicado", ("Solicitud", "Motivo y evidencia", "Decisión"),
     "Revisar un registro conocido con documentos, historial o una decisión compleja.",
     "Da espacio a la evidencia. Si se llega desde una lista, hay que conservar el punto de retorno.",
     "https://design-system.service.gov.uk/patterns/check-answers/", "GOV.UK Check answers"),
    ("dialog", "Diálogo modal", ("Pantalla de origen", "Confirmar una acción"),
     "Resolver una acción breve desde una pantalla conocida.",
     "Devuelve a la tarea original. Se queda corto cuando hace falta comparar documentos largos.",
     "https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/", "W3C Modal Dialog Example"),
    ("embedded", "Sección integrada", ("Ficha del registro", "Historial relacionado", "Acciones del registro"),
     "Consultar información secundaria sin perder el contexto de la ficha.",
     "Mantiene visible el registro principal. Una sección extensa puede necesitar una página propia.",
     "https://support.atlassian.com/jira-service-management-cloud/docs/about-the-issue-view-in-jira-service-management/",
     "Jira Service Management"),
    ("queue", "Cola de trabajo", ("Filtros", "S-024 · Pendiente", "S-031 · En revisión"),
     "Encontrar qué registros requieren atención y abrir el siguiente.",
     "Facilita la revisión repetida. Hace falta definir qué entra en la cola y quién puede verlo.",
     "https://support.atlassian.com/jira-service-management-cloud/docs/find-work-in-the-queue/", "Colas de Jira"),
)


@cache
def mission_catalog():
    root = Path(__file__).resolve().parents[1]
    installed = root / "docs/SCREEN_MISSIONS.json"
    source = installed if installed.is_file() else root / "core/docs/SCREEN_MISSIONS.json"
    entries = json.loads(source.read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in entries}


@contextmanager
def connect(root):
    folder = root / ".screen-trace"
    folder.mkdir(mode=0o700, exist_ok=True)
    (folder / ".gitignore").write_text("*\n")
    db = sqlite3.connect(folder / "history.sqlite3", timeout=10)
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS requests(
          id TEXT PRIMARY KEY, title TEXT NOT NULL, version TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS events(
          id INTEGER PRIMARY KEY, request TEXT NOT NULL, control TEXT, state TEXT,
          origin TEXT, note TEXT, evidence TEXT, stamp TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    try:
        with db:
            yield db
    finally:
        db.close()


def start(db, title, request=None):
    request = request or uuid.uuid4().hex
    db.execute("INSERT OR IGNORE INTO requests VALUES(?,?,?)", (request, title, VERSION))
    return request


def record(db, request, control, state, origin, note, evidence=""):
    if not db.execute("SELECT 1 FROM requests WHERE id=?", (request,)).fetchone():
        raise ValueError("Unknown request")
    if control and control.startswith(MISSION_PREFIX):
        if control.removeprefix(MISSION_PREFIX) not in mission_catalog() or state not in MISSION_STATES:
            raise ValueError("Unknown mission or state")
        if not note.strip():
            raise ValueError("Record a mission outcome or reason")
        if state in {"completed", "partial"} and not evidence.strip():
            raise ValueError("Applied or partial missions require an evidence reference")
    elif control:
        if control not in CONTROLS or state not in STATES:
            raise ValueError("Unknown control or state")
        if state == "completed" and not evidence.strip():
            raise ValueError("Completion requires an evidence reference")
        if not note.strip() or (state == "not-applicable" and control not in OPTIONAL):
            raise ValueError("Give a reason and only exclude optional controls")
    db.execute("INSERT INTO events(request,control,state,origin,note,evidence) VALUES(?,?,?,?,?,?)",
               (request, control, state, origin, note, evidence))


def record_missions(db, request, entries):
    for entry in entries:
        record(db, request, MISSION_PREFIX + entry["mission"], entry["state"],
               "declared", entry["note"], entry["evidence"])


def mission_history(events):
    return {event["control"].removeprefix(MISSION_PREFIX): event
            for event in events if (event["control"] or "").startswith(MISSION_PREFIX)}


def unresolved_missions(version, latest, before_build):
    if version != VERSION and not latest:
        return []
    return [number for number in mission_catalog()
            if number not in latest or latest[number]["state"] == "blocked"
            or (not before_build and latest[number]["state"] not in RESOLVED)]


def hook(root, client, payload):
    event = payload.get("hook_event_name")
    session = payload.get("session_id")
    turn = payload.get("turn_id")
    prompt = payload.get("prompt", "")
    requested = event == "UserPromptSubmit" and prompt.startswith("screen-trace ")
    if not requested and not (root / ".screen-trace/history.sqlite3").is_file():
        return
    key = hashlib.sha256(json.dumps([client, session, turn]).encode()).hexdigest() if session and turn else None
    with connect(root) as db:
        if requested:
            request = start(db, f"{client} screen request", key)
            record(db, request, None, None, "observed", event)
            print(json.dumps({"hookSpecificOutput": {"hookEventName": event,
                  "additionalContext": f"Screen trace ID {request}. Start with all 32 screen missions "
                                       "under this ID and use the installed screen playbook as guidance."}}))
        elif key and db.execute("SELECT 1 FROM requests WHERE id=?", (key,)).fetchone():
            record(db, key, None, None, "observed", f"{event} {payload.get('tool_name', '')}".strip())


def local_evidence_url(root, reference):
    name, _, fragment = reference.partition("#")
    candidate = (root / name).resolve()
    if len(name.encode()) < 240 and candidate.is_relative_to(root) and candidate.is_file():
        from urllib.parse import quote
        return candidate.as_uri() + ("#" + quote(fragment) if fragment else "")
    return None


def evidence_link(root, reference, local, title=None):
    if title is None and " · " in reference:
        return " · ".join(evidence_link(root, part.strip(), local) for part in reference.split(" · "))
    label = html.escape(title or reference)
    url = local_evidence_url(root, reference) if local and reference else None
    if url:
        return f'<a href="{html.escape(url)}">{label}</a>'
    path = f"<code>{html.escape(reference)}</code>"
    return f"{label} · {path}" if title else path


VIEW_STYLE = """
:root { color-scheme: light; font: 16px/1.55 system-ui, sans-serif; color: #182b2d;
        background: #f4f6f4; --muted: #4a6062; --line: #c2cfcd; --accent: #175a50; }
* { box-sizing: border-box; }
body { margin: 0; }
.shell { max-width: 83rem; margin: auto; padding: 1.25rem clamp(1rem, 4vw, 3.5rem); }
header { border-bottom: 1px solid var(--line); background: white; }
.masthead { font-size: 1.15rem; font-weight: 700; }
.workspace { display: grid; grid-template-columns: minmax(12rem, 15rem) minmax(0, 1fr); gap: 2.25rem; }
nav { align-self: start; border-right: 1px solid var(--line); padding: .55rem 1rem 1rem 0; }
nav h2 { font-size: .95rem; margin: 1.05rem .65rem .55rem; }
nav ul { list-style: none; padding: 0; margin: 0; }
nav li + li { margin-top: .2rem; }
nav a { display: block; color: #284645; padding: .6rem .65rem; border-radius: .4rem;
        text-decoration: none; overflow-wrap: anywhere; }
nav a:hover { background: #e9efec; text-decoration: underline; }
body:not(:has(main :target)) nav li:first-child a, body:has(#patterns:target) .catalog-link {
  background: #dcece6; color: #173f37; font-weight: 700;
}
a { color: var(--accent); text-underline-offset: .18em; }
a:focus-visible, summary:focus-visible { outline: 3px solid #28796e; outline-offset: 3px; }
h1, h2, h3, p { margin: 0 0 .65rem; }
h1 { font-size: 2.15rem; line-height: 1.15; letter-spacing: -.035em; }
h2 { font-size: 1.3rem; line-height: 1.25; }
h3 { font-size: 1rem; }
p { max-width: 72ch; white-space: pre-line; }
code { overflow-wrap: anywhere; }
small, .eyebrow, .question { color: var(--muted); }
.eyebrow { font-size: .82rem; font-weight: 650; }
.request { padding: .5rem 0 2rem; overflow-wrap: anywhere; }
.request ~ .request { display: none; }
main:has(.request:target) .request { display: none; }
main:has(.request:target) .request:target { display: block; }
main:has(#patterns:target) .request, main:has(#patterns:target) .empty-requests { display: none; }
#patterns { display: none; padding: .5rem 0 2rem; }
#patterns:target { display: block; }
blockquote { margin: 1.15rem 0; padding: .2rem 0 .2rem .9rem; border-left: 3px solid #588a81; }
blockquote p { margin: 0; }
.overview { display: grid; grid-template-columns: 1.15fr 1fr; gap: .85rem; margin: 1.3rem 0 1.7rem; }
.card, .secondary { background: white; border: 1px solid var(--line);
                    border-radius: .65rem; padding: 1rem; }
.card h2 { font-size: 1.08rem; }
.card p:last-child, .entry-body p:last-child { margin-bottom: 0; }
.card.blocked { background: #fff5e4; border-color: #d4ae73; }
.history { list-style: none; margin: 1rem 0 1.5rem; padding: 0 0 0 1rem; }
.history li { position: relative; margin-left: -.65rem; padding: 0 0 .65rem 1rem; }
.history li:not(:last-child) { border-left: 1px solid #8daa9f; }
.history li:last-child { border-left: 1px solid transparent; padding-bottom: 0; }
.history li::before { content: ""; position: absolute; width: .55rem; height: .55rem; border-radius: 50%;
  background: #49776c; left: -.32rem; top: .96rem; }
.history li[data-state="blocked"]::before { background: #a46313; }
.history details { border: 1px solid var(--line); background: white; border-radius: .48rem; }
.history summary { padding: .55rem .8rem; }
.history summary:hover { background: #f5f9f7; border-radius: .48rem; }
.entry-note { display: -webkit-box; margin: .2rem 0 .15rem 1rem; overflow: hidden;
              white-space: pre-line; -webkit-box-orient: vertical; -webkit-line-clamp: 2; }
.history details[open] .entry-note { display: block; }
.entry-body { padding: .05rem .8rem .85rem; }
.entry-body p { margin: .3rem 0; }
.state { font-size: .8rem; font-weight: 650; color: var(--muted); }
.event-title { margin-right: .5rem; }
.state.blocked { color: #804600; }
.state.completed { color: var(--accent); }
.source { font-size: .88rem; }
.secondary { margin-top: .65rem; }
.secondary > summary { font-weight: 650; }
.secondary > p { margin-top: .65rem; }
.checklist { margin-top: .85rem; }
.checklist h3 { margin: 0; }
.checklist section { border-top: 1px solid var(--line); padding: .65rem 0; }
.checklist ul { list-style: none; padding: 0; margin: .3rem 0 0; }
.checklist li { display: flex; flex-wrap: wrap; column-gap: .75rem; justify-content: space-between; }
.checklist .pending-note { width: 100%; margin: .15rem 0 .55rem; }
summary { cursor: pointer; }
.technical ol { padding-left: 1.4rem; }
.design-material { margin: 0 0 1.45rem; }
.design-material h2 { font-size: 1rem; }
.design-material ul { display: flex; flex-wrap: wrap; gap: .5rem .75rem; margin: 0; padding: 0; list-style: none; }
.design-material a { display: block; padding: .4rem .65rem; border: 1px solid var(--line);
                     border-radius: .4rem; background: white; }
.design-material .image-artifact { flex: 1 1 14rem; max-width: 22rem; }
.image-artifact img { display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover;
                      object-position: top; margin-bottom: .35rem; background: #f4f6f4; }
.pattern-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; margin-top: 1.1rem; }
.pattern-sketch { display: grid; gap: .35rem; min-height: 7rem; margin: .7rem 0 1rem; padding: .6rem;
                  background: #edf2ef; border: 1px solid var(--line); border-radius: .35rem; }
.pattern-sketch span { padding: .28rem .45rem; align-content: center; background: #fff;
                       border: 1px solid #b8c9c3; border-radius: .23rem; font-size: .8rem; }
.pattern-sketch.detail { grid-template-columns: 1.5fr 1fr; }
.pattern-sketch.detail span:first-child, .pattern-sketch.queue span { grid-column: 1 / -1; }
.pattern-sketch.dialog { grid-template: 1fr 3fr 1fr / 1fr 3fr 1fr; }
.pattern-sketch.dialog span:first-child { grid-area: 1 / 1 / -1 / -1; background: #d9e3de; align-content: start; }
.pattern-sketch.dialog span:last-child { grid-area: 2 / 2 / 3 / 3; border-color: #6b958a; }
.pattern-sketch.embedded span:nth-child(2), .pattern-sketch.queue span:nth-child(2) {
  border-color: #6b958a; background: #dcece6;
}
@media (max-width: 58rem) {
  .workspace { grid-template-columns: minmax(0, 1fr); gap: .9rem; }
  nav { border-right: 0; border-bottom: 1px solid var(--line); padding: .2rem 0 .75rem; }
  nav h2 { margin-left: 0; }
  nav ul { display: flex; flex-wrap: wrap; gap: .25rem; }
  nav li + li { margin-top: 0; }
}
@media (max-width: 40rem) {
  h1 { font-size: 1.7rem; }
  .overview, .pattern-grid { grid-template-columns: 1fr; }
}
"""


def render_history(root, events, local):
    output = ['<h2>Trabajo registrado</h2>']
    entries = [event for event in events if event["control"] in CONTROLS and event["state"] != "pending"]
    if not entries:
        return "".join(output) + "<p>Todavía no hay pasos documentados para este encargo.</p>"
    output.append('<ol class="history" aria-label="Pasos registrados en orden">')
    for index, event in enumerate(entries):
        control, state = event["control"], event["state"]
        expanded = " open" if index == 0 else ""
        origin = html.escape(ORIGINS.get(event["origin"], event["origin"]))
        output.append(f'<li data-state="{state}"><details{expanded}><summary>'
                      f'<strong class="event-title">{LABELS[control]}</strong>'
                      f'<span class="state {state}">{STATUS[state]}</span>'
                      f'<span class="entry-note">{html.escape(event["note"])}</span></summary>'
                      f'<div class="entry-body"><p class="question">{QUESTIONS[control]}</p>'
                      f'<p><small>{origin}</small></p>')
        if event["evidence"]:
            output.append(f'<p class="source">Evidencia · {evidence_link(root, event["evidence"], local)}</p>')
        output.append("</div></details></li>")
    return "".join(output) + "</ol>"


def render_checklist(root, latest, local):
    output = ['<details class="secondary"><summary>Controles del playbook</summary>'
              '<p>Estado actual de los controles que ayudan a detectar omisiones.</p><div class="checklist">']
    for stage, members in zip(STAGE_NAMES, STAGES.values()):
        output.append(f'<section><h3>{stage}</h3><ul>')
        for control in members:
            event = latest.get(control)
            state = event["state"] if event else "pending"
            output.append(f'<li>{LABELS[control]} <span class="state {state}">{STATUS[state]}</span>')
            if event and state == "pending":
                origin = html.escape(ORIGINS.get(event["origin"], event["origin"]))
                output.append(f'<p class="pending-note"><small>{origin}</small><br>{html.escape(event["note"])}')
                if event["evidence"]:
                    output.append(f' · {evidence_link(root, event["evidence"], local)}')
                output.append("</p>")
            output.append("</li>")
        output.append("</ul></section>")
    return "".join(output) + "</div></details>"


def render_current_artifact(root, title, path, local):
    if local and Path(path.partition("#")[0]).suffix.lower() == ".png":
        url = local_evidence_url(root, path)
        if url:
            url = html.escape(url)
            return (f'<li class="image-artifact"><a href="{url}">'
                    f'<img src="{url}" alt="" loading="lazy">{html.escape(title)}</a></li>')
    return f'<li>{evidence_link(root, path, local, title)}</li>'


def render_artifacts(root, events, local):
    current = {}
    previous = {}
    for event in events:
        if event["origin"] not in ("artifact", "artifact-archive"):
            continue
        title, path = event["note"], event["evidence"]
        prior = current.pop(title, None)
        if prior and (prior != path or event["origin"] == "artifact-archive"):
            previous[title, prior] = None
        if event["origin"] == "artifact":
            current[title] = path
            previous.pop((title, path), None)
    if not current and not previous:
        return ""
    links = "".join(render_current_artifact(root, title, path, local) for title, path in current.items())
    history = ""
    if previous:
        old_links = "".join(f"<li>{evidence_link(root, path, local, title)}</li>" for title, path in previous)
        history = f'<details class="secondary"><summary>Versiones anteriores</summary><ul>{old_links}</ul></details>'
    current_links = f"<ul>{links}</ul>" if links else "<p>No hay material vigente en este encargo.</p>"
    return f'<section class="design-material"><h2>Material de diseño</h2>{current_links}{history}</section>'


def render_patterns():
    output = ['<section id="patterns" tabindex="-1"><h1>Catálogo de patrones</h1>'
              f'<p>{len(PATTERNS)} ejemplos desarrollados de la biblioteca. Se pueden combinar. '
              'Una cola, por ejemplo, puede abrir un detalle dedicado o mostrarlo al lado de la lista.</p>'
              '<div class="pattern-grid">']
    for layout, title, regions, purpose, tradeoff, url, source in PATTERNS:
        sketch = "".join(f"<span>{region}</span>" for region in regions)
        output.append(f'<article class="card"><h2>{title}</h2><div class="pattern-sketch {layout}" '
                      f'aria-label="Esquema de pantalla" role="group">{sketch}</div><p>{purpose}</p><p>{tradeoff}</p>'
                      f'<p class="source"><a href="{url}">{source}</a></p></article>')
    return ("".join(output) + '</div><section class="secondary"><h2>Por qué este visor usa lista y detalle</h2>'
            '<p>En escritorio, la lista permite cambiar de encargo sin perder la referencia del que está abierto. '
            'En un ancho reducido, la lista queda arriba y el detalle ocupa todo el ancho. El historial y sus fuentes '
            'se consultan dentro del encargo seleccionado.</p></section></section>')


def render_missions(root, latest, local):
    catalog = mission_catalog()
    output = [f'<details class="secondary"><summary>32 misiones del encargo · '
              f'{len(latest)} de {len(catalog)} evaluadas</summary><ol class="history">']
    for number, mission in catalog.items():
        event = latest.get(number)
        title = html.escape(mission["title"])
        state = event["state"] if event else "unassessed"
        label = MISSION_LABELS.get(state, "Sin evaluar")
        output.append(f'<li data-mission="{number}" data-state="{state}"><details><summary>'
                      f'<strong class="event-title">{number} · {title}</strong>'
                      f'<span class="state {state}">{label}</span></summary><div class="entry-body">')
        if event:
            origin = html.escape(ORIGINS[event["origin"]])
            output.append(f'<p>{html.escape(event["note"])}</p><p><small>{origin}</small></p>')
            if event["evidence"]:
                output.append(f'<p class="source">Evidencia · {evidence_link(root, event["evidence"], local)}</p>')
        else:
            output.append(f'<p>{html.escape(mission["guide"])}</p>')
        output.append("</div></details></li>")
    return "".join(output) + "</ol></details>"


def render_request(root, request, events, local):
    esc = html.escape
    request_id = esc(request["id"])
    context = {event["origin"]: event["note"] for event in events}
    latest = {event["control"]: event for event in events if event["control"] in CONTROLS}
    states = {control: event["state"] for control, event in latest.items()}
    missing = [key for key in BEFORE_BUILD if states.get(key) not in RESOLVED]
    blocked = [key for key in BEFORE_BUILD if states.get(key) == "blocked"]
    missions = mission_history(events)
    missing_missions = unresolved_missions(request["version"], missions, before_build=True)
    output = [f'<article class="request" id="request-{request_id}" tabindex="-1"><p class="eyebrow">Encargo</p>'
              f'<h1>{esc(request["title"])}</h1>'
              f'<blockquote><p>{esc(context.get("request", "El texto del encargo no quedó registrado."))}'
              '</p></blockquote><div class="overview"><section class="card"><h2>Hasta dónde llegó</h2>']
    if "summary" in context:
        output.append(f'<p>{esc(context["summary"])}</p><small>{ORIGINS["summary"]}</small>')
    else:
        output.append('<p>El agente aún no ha registrado un resumen.</p>')
    waiting = missing or missing_missions
    status = "Faltan requisitos para construir" if waiting else "Controles previos a construcción resueltos"
    card_class = "card blocked" if waiting else "card"
    output.append(f'</section><section class="{card_class}"><h2>{status}</h2>')
    if blocked:
        for key in blocked:
            output.append(f'<p><strong>{LABELS[key]}</strong> · {esc(latest[key]["note"])}</p>')
    elif missing:
        output.append(f'<p>Falta documentar · {", ".join(LABELS[key] for key in missing)}</p>')
    if missing_missions:
        output.append(f'<p>Misiones sin evaluar o bloqueadas · {", ".join(missing_missions)}</p>')
    if "gate" in context:
        output.append(f'<p><small>{ORIGINS["gate"]} · Último resultado del control previo: '
                      f'{esc(context["gate"])}</small></p>')
    reviewed = any(event["origin"] == "reviewed" for event in events)
    observed = any(event["origin"] in ("observed", "gate") for event in events)
    output.extend([
        '</section></div>', render_missions(root, missions, local) if request["version"] == VERSION or missions else "",
        render_artifacts(root, events, local),
        render_history(root, events, local), render_checklist(root, latest, local),
        '<details class="technical secondary"><summary>Captura del sistema y revisión humana</summary>',
        f'<p>{"Hay una revisión humana registrada." if reviewed else "Sin revisión humana registrada."}</p>',
        '<ol>',
    ])
    for event in events:
        if event["origin"] in ("observed", "gate"):
            output.append(f'<li><small>{esc(event["stamp"])} UTC · {ORIGINS[event["origin"]]}</small>'
                          f' <code>{esc(event["note"])}</code></li>')
    if not observed:
        output.append('<li>Sin eventos automáticos.</li>')
    output.append(f'</ol><small>ID {request_id} · {esc(request["version"])}</small></details></article>')
    return "".join(output)


def report(root, local=False):
    root = root.resolve()
    path = root / ".screen-trace/history.sqlite3"
    requests = []
    if path.is_file():
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            requests = [
                (request, list(db.execute("SELECT * FROM events WHERE request=? ORDER BY id", (request["id"],))))
                for request in db.execute("SELECT * FROM requests ORDER BY rowid DESC")
            ]
        requests.sort(key=lambda entry: entry[1][-1]["id"] if entry[1] else 0, reverse=True)
    selection = ", ".join(
        f"body:has(.request:nth-child({index}):target) nav li:nth-child({index}) a"
        for index in range(1, len(requests) + 1)
    )
    selected_style = f"{selection} {{ background: #dcece6; color: #173f37; font-weight: 700; }}" if selection else ""
    output = ['<!doctype html><html lang="es"><head><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width, initial-scale=1">'
              f'<title>Registro de diseño</title><style>{VIEW_STYLE}{selected_style}</style></head>'
              '<body><header><div class="shell"><div class="masthead">Registro de diseño</div></div></header>']
    output.append('<div class="shell workspace"><nav aria-label="Navegación del registro">'
                  '<a class="catalog-link" href="#patterns">Catálogo de patrones</a>')
    if requests:
        output.append('<h2 id="saved-heading">Encargos guardados</h2><ul aria-labelledby="saved-heading">')
        for request, _ in requests:
            output.append(f'<li><a href="#request-{html.escape(request["id"])}">'
                          f'{html.escape(request["title"])}</a></li>')
        output.append('</ul>')
    output.append('</nav><main>')
    if requests:
        output.extend(render_request(root, request, events, local) for request, events in requests)
    else:
        output.append('<p class="empty-requests">Todavía no hay peticiones registradas en este proyecto.</p>')
    return "".join(output) + render_patterns() + "</main></div></body></html>"


def log_runtime(db, request, event):
    kind = event.get("type", "")
    item = event.get("item", {})
    if item.get("type") == "command_execution" or kind.startswith(("turn.", "thread.")):
        code = item.get("exit_code")
        note = " ".join(filter(None, (kind, item.get("type"), item.get("id"),
                                      f"exit {code}" if code is not None else "")))
        record(db, request, None, None, "observed", note)
        db.commit()


def run_codex(root, title, prompt):
    with connect(root) as db:
        request = start(db, title)
        record(db, request, None, None, "request", prompt)
        db.commit()
        print(request, flush=True)
        fields = {"control": {"type": "string", "enum": sorted(CONTROLS)},
                  "state": {"type": "string", "enum": list(STATES)},
                  "note": {"type": "string"}, "evidence": {"type": "string"}}
        entry = {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}
        mission_fields = {**fields, "mission": {"type": "string", "enum": list(mission_catalog())},
                          "state": {"type": "string", "enum": list(MISSION_STATES)}}
        mission_fields.pop("control")
        mission_entry = {"type": "object", "properties": mission_fields,
                         "required": list(mission_fields), "additionalProperties": False}
        schema = {"type": "object", "properties": {"answer": {"type": "string"},
                  "entries": {"type": "array", "items": entry},
                  "missions": {"type": "array", "items": mission_entry}},
                  "required": ["answer", "entries", "missions"],
                  "additionalProperties": False}
        instruction = (f"Screen trace ID {request}. Start by reviewing all 32 missions in "
                       "docs/SCREEN_MISSIONS.json, using docs/SCREEN_DESIGN_PLAYBOOK.md as guidance. "
                       "Return a disposition for each mission with its outcome or reason and evidence. "
                       "Return only controls addressed in this request. Write the answer in plain Spanish.\n")
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json") as contract:
            json.dump(schema, contract)
            contract.flush()
            command = ["codex", "exec", "--output-schema", contract.name, "--json", "-"]
            return capture_response(db, request, command, root, instruction + prompt)


def capture_response(db, request, command, root, prompt):
    final = None
    with subprocess.Popen(command, cwd=root, text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        process.stdin.write(prompt)
        process.stdin.close()
        for line in process.stdout:
            event = json.loads(line)
            log_runtime(db, request, event)
            item = event.get("item", {})
            if item.get("type") == "agent_message":
                final = item.get("text")
        result = process.wait()
    if result:
        return result
    response = json.loads(final or "{}")
    record_missions(db, request, response["missions"])
    for entry in response["entries"]:
        record(db, request, entry["control"], entry["state"], "declared", entry["note"], entry["evidence"])
    record(db, request, None, None, "summary", response["answer"])
    print(response["answer"])
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    begin = commands.add_parser("start")
    begin.add_argument("title")
    begin.add_argument("--request", help="Task description shown in the viewer")
    begin.add_argument("--id", help="Add a title and description to an existing host request")
    summary = commands.add_parser("summary")
    summary.add_argument("request")
    summary.add_argument("text")
    artifact = commands.add_parser("artifact", help="Show a named local design artifact on a request")
    artifact.add_argument("request")
    artifact.add_argument("title")
    artifact.add_argument("path", help="Project-relative file path with optional fragment")
    artifact.add_argument("--archive", action="store_true", help="Move an attached artifact to previous versions")
    run = commands.add_parser("run-codex")
    run.add_argument("title")
    run.add_argument("prompt")
    mark = commands.add_parser("mark")
    mark.add_argument("request")
    mark.add_argument("control", choices=sorted(CONTROLS))
    mark.add_argument("state", choices=STATES)
    mark.add_argument("note")
    mark.add_argument("--evidence", default="")
    mark.add_argument("--reviewed", action="store_true", help="Record an explicit human review")
    missions = commands.add_parser("missions", help="Inspect the 32 missions or record a JSON batch")
    missions.add_argument("request")
    missions.add_argument("--record-from", type=Path)
    mission = commands.add_parser("mission", help="Record work and evidence for one mission")
    mission.add_argument("request")
    mission.add_argument("number")
    mission.add_argument("state", choices=MISSION_STATES)
    mission.add_argument("note")
    mission.add_argument("--evidence", default="")
    mission.add_argument("--reviewed", action="store_true", help="Record an explicit human review")
    check = commands.add_parser("check")
    check.add_argument("request")
    check.add_argument("--before-build", action="store_true")
    check.add_argument("--record", action="store_true", help="Save the pre-build check result in the local history")
    commands.add_parser("view")
    commands.add_parser("hook").add_argument("client", choices=("codex", "claude"))
    args = parser.parse_args()
    if args.action == "check" and args.record and not args.before_build:
        parser.error("--record requires --before-build")
    root = Path(__file__).resolve().parents[1]
    if args.action == "run-codex":
        sys.exit(run_codex(root, args.title, args.prompt))
    if args.action == "hook":
        hook(root, args.client, json.load(sys.stdin))
    elif args.action == "view":
        with connect(root):
            pass
        path = root / ".screen-trace/index.html"
        path.write_text(report(root, local=True), encoding="utf-8")
        print(path)
    else:
        with connect(root) as db:
            if args.action == "check":
                request = db.execute("SELECT version FROM requests WHERE id=?", (args.request,)).fetchone()
                if not request:
                    raise ValueError("Unknown request")
                events = list(db.execute("SELECT * FROM events WHERE request=? ORDER BY id", (args.request,)))
                states = {event["control"]: event["state"] for event in events}
                scope = BEFORE_BUILD if args.before_build else LABELS
                missing = [control for control in scope if states.get(control) not in RESOLVED]
                mission_ids = unresolved_missions(request["version"], mission_history(events), args.before_build)
                missing += [MISSION_PREFIX + number for number in mission_ids]
                if args.record:
                    labels = [LABELS.get(key, "Misión " + key.removeprefix(MISSION_PREFIX)) for key in missing]
                    result = "Pendiente · " + ", ".join(labels) if missing else "Resuelto"
                    record(db, args.request, None, None, "gate", result)
                if missing:
                    print("Unresolved: " + ", ".join(missing), file=sys.stderr)
                    return 1
                print("Recorded controls resolved")
            elif args.action == "start":
                request = args.id or start(db, args.title)
                if args.id:
                    changed = db.execute("UPDATE requests SET title=? WHERE id=?", (args.title, request))
                    if changed.rowcount != 1:
                        raise ValueError("Unknown request")
                if args.request:
                    record(db, request, None, None, "request", args.request)
                print(request)
            elif args.action == "summary":
                record(db, args.request, None, None, "summary", args.text)
            elif args.action == "missions":
                if not db.execute("SELECT 1 FROM requests WHERE id=?", (args.request,)).fetchone():
                    raise ValueError("Unknown request")
                if args.record_from:
                    entries = json.loads(args.record_from.read_text(encoding="utf-8"))
                    if not isinstance(entries, list) or any(
                            not isinstance(entry, dict) or set(entry) != {"mission", "state", "note", "evidence"}
                            or not all(isinstance(value, str) for value in entry.values()) for entry in entries):
                        raise ValueError("Expected a list of mission, state, note, and evidence entries")
                    record_missions(db, args.request, entries)
                else:
                    latest = mission_history(db.execute(
                        "SELECT * FROM events WHERE request=? ORDER BY id", (args.request,)))
                    for number, definition in mission_catalog().items():
                        event = latest.get(number)
                        state = event["state"] if event else "unassessed"
                        print(f'{number} · {definition["title"]} [{state}] · {definition["guide"]}')
                        if event:
                            print(f'  {event["note"]} {event["evidence"]}'.rstrip())
            elif args.action == "mission":
                record(db, args.request, MISSION_PREFIX + args.number, args.state,
                       "reviewed" if args.reviewed else "declared", args.note, args.evidence)
            elif args.action == "artifact":
                candidate = (root / args.path.partition("#")[0]).resolve()
                if Path(args.path).is_absolute() or not candidate.is_relative_to(root) or not candidate.is_file():
                    raise ValueError("Design artifacts require a file inside the project")
                if args.archive:
                    attached = db.execute(
                        "SELECT origin,evidence FROM events WHERE request=? AND note=? "
                        "AND origin IN ('artifact','artifact-archive') ORDER BY id DESC LIMIT 1",
                        (args.request, args.title)).fetchone()
                    if not attached or attached["evidence"] != args.path:
                        raise ValueError("No matching design artifact on this request")
                    if attached["origin"] == "artifact-archive":
                        return 0
                origin = "artifact-archive" if args.archive else "artifact"
                record(db, args.request, None, None, origin, args.title, args.path)
            else:
                record(db, args.request, args.control, args.state,
                       "reviewed" if args.reviewed else "declared", args.note, args.evidence)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, sqlite3.Error, OSError) as error:
        sys.exit(str(error))
