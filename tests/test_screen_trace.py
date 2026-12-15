"""Verify project-local screen history across hooks and the portable CLI."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/screen_trace.py"
spec = importlib.util.spec_from_file_location("screen_trace", SCRIPT)
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)


class ScreenTraceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.script = self.root / "scripts/screen_trace.py"
        self.script.parent.mkdir()
        self.script.write_bytes(SCRIPT.read_bytes())
        catalog = self.root / "docs/SCREEN_MISSIONS.json"
        catalog.parent.mkdir()
        catalog.write_bytes((SCRIPT.parents[1] / "core/docs/SCREEN_MISSIONS.json").read_bytes())

    def test_reopened_rule_blocks_prebuild_and_preserves_prior_evidence(self):
        with trace.connect(self.root) as db:
            request = trace.start(db, "<review>")
            db.execute("UPDATE requests SET version='screen-v1' WHERE id=?", (request,))
            for controls in list(trace.STAGES.values())[:3]:
                for control in controls:
                    trace.record(db, request, control, "completed", "declared", "Source reviewed", "brief.md")
        check = [sys.executable, str(self.script), "check", request, "--before-build", "--record"]
        self.assertEqual(subprocess.run(check, capture_output=True).returncode, 0)
        with trace.connect(self.root) as db:
            trace.record(db, request, "rules", "blocked", "reviewed", "Approval policy changed")
            with self.assertRaises(ValueError):
                trace.record(db, request, "rules", "not-applicable", "declared", "Unknown policy")
        result = subprocess.run(check, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr.strip(), b"Unresolved: rules")
        page = trace.report(self.root)
        for text in ("&lt;review&gt;", "brief.md", "Approval policy changed",
                     "Revisión humana registrada", "Capturado por el sistema",
                     "Pendiente · Reglas y permisos"):
            self.assertIn(text, page)

    def test_unattributed_events_and_raw_inputs_do_not_enter_turn_history(self):
        payload = {"session_id": "one", "hook_event_name": "UserPromptSubmit", "prompt": "screen-trace private"}
        for turn in ("first", "second"):
            trace.hook(self.root, "codex", dict(payload, turn_id=turn))
        for turn in ("first", None):
            trace.hook(self.root, "codex", dict(payload, hook_event_name="PostToolUse", tool_name="Read", turn_id=turn))
        with trace.connect(self.root) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM requests").fetchone()[0], 2)
            self.assertEqual(db.execute("SELECT count(*) FROM events").fetchone()[0], 3)
            request = db.execute("SELECT request FROM events WHERE note='PostToolUse Read'").fetchone()[0]
        subprocess.run([sys.executable, str(self.script), "start", "Review equipment",
                        "--id", request, "--request", "Review the equipment details"],
                       check=True, capture_output=True)
        with trace.connect(self.root) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM requests").fetchone()[0], 2)
        page = trace.report(self.root)
        self.assertIn("Review the equipment details", page)
        self.assertNotIn("private", page)

    def test_view_separates_recorded_actions_from_checklist_and_other_requests(self):
        with trace.connect(self.root) as db:
            first = trace.start(db, "First request")
            second = trace.start(db, "Second request")
            trace.record(db, first, "rules", "blocked", "declared", "Missing approval source")
            trace.record(db, first, "flow", "completed", "declared", "Draft flow", "brief.md")
            trace.record(db, first, "rules", "completed", "reviewed", "Policy confirmed", "policy.md")
        page = trace.report(self.root)
        first_view = page.split(f'id="request-{first}"', 1)[1].split("</article>", 1)[0]
        history, checklist = first_view.split("Controles del playbook", 1)
        positions = [history.index(note) for note in ("Missing approval source", "Draft flow", "Policy confirmed")]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn("Construir", history)
        self.assertIn("Construir", checklist)
        self.assertIn("Revisión humana registrada", history)
        second_view = page.split(f'id="request-{second}"', 1)[1].split("</article>", 1)[0]
        self.assertIn("Todavía no hay pasos documentados", second_view)
        self.assertNotIn("Missing approval source", second_view)

    def test_catalog_and_named_artifact_use_local_links(self):
        with trace.connect(self.root) as db:
            request = trace.start(db, "Review the results")
        (self.root / "comparison.html").write_text("<p>Example</p>", encoding="utf-8")
        command = [sys.executable, str(self.script), "artifact", request, "<Compare layouts>"]
        subprocess.run(command + ["comparison.html#mobile"], check=True, capture_output=True)
        invalid = subprocess.run(command + ["../comparison.html"], capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        local_page = trace.report(self.root, local=True)
        self.assertIn('href="#patterns">Catálogo de patrones', local_page)
        self.assertEqual(local_page.count('aria-label="Esquema de pantalla"'), 4)
        self.assertIn('comparison.html#mobile">&lt;Compare layouts&gt;', local_page)
        self.assertNotIn('file://', trace.report(self.root))

    def test_superseded_and_archived_artifacts_remain_in_previous_versions(self):
        with trace.connect(self.root) as db:
            request = trace.start(db, "Review")
            other = trace.start(db, "Other request")
            trace.record(db, request, None, None, "artifact", "Comparison", "original.html")
            trace.record(db, request, None, None, "artifact", "Comparison", "current.html")
            trace.record(db, request, None, None, "artifact", "Trial", "trial.html")
            trace.record(db, other, None, None, "artifact", "Trial", "trial.html")
        for name in ("original.html", "current.html", "trial.html"):
            (self.root / name).write_text("<p>Example</p>", encoding="utf-8")
        command = [sys.executable, str(self.script), "artifact", request, "Trial", "trial.html", "--archive"]
        for _ in range(2):
            subprocess.run(command, check=True, capture_output=True)
        page = trace.report(self.root, local=True)
        view = page.split(f'id="request-{request}"', 1)[1].split("</article>", 1)[0]
        active, previous = view.split("Versiones anteriores", 1)
        self.assertIn("current.html", active)
        self.assertNotIn("original.html", active)
        self.assertNotIn("trial.html", active)
        self.assertIn("original.html", previous)
        self.assertIn("trial.html", previous)
        other_view = page.split(f'id="request-{other}"', 1)[1].split("</article>", 1)[0]
        self.assertNotIn("Versiones anteriores", other_view)
        self.assertIn("trial.html", other_view)

    def test_local_viewer_previews_current_png_artifacts(self):
        capture = self.root / "approval view.png"
        capture.touch()
        with trace.connect(self.root) as db:
            request = trace.start(db, "Review")
            trace.record(db, request, None, None, "artifact", "Approval at 390 px", capture.name)
        self.assertIn(f'<img src="{capture.resolve().as_uri()}"', trace.report(self.root, local=True))
        self.assertNotIn("<img", trace.report(self.root))

    def test_new_requests_start_with_32_missions_and_gate_unassessed_work(self):
        with trace.connect(self.root) as db:
            request = trace.start(db, "Design review")
            other = trace.start(db, "Different request")
            for control in trace.BEFORE_BUILD:
                trace.record(db, request, control, "completed", "declared", "Checked", "brief.md")
        command = [sys.executable, str(self.script)]
        check = command + ["check", request, "--before-build"]
        plan = subprocess.run(command + ["missions", request], check=True, capture_output=True, text=True).stdout
        self.assertEqual(plan.count("[unassessed]"), 32)
        self.assertIn("18 · Screen Pattern Library", plan)
        self.assertIn(b"mission:18", subprocess.run(check, capture_output=True).stderr)
        entries = [{"mission": f"{index:02}", "state": "pending", "note": "Planned for this fixture", "evidence": ""}
                   for index in range(1, 33)]
        path = self.root / "plan.json"
        path.write_text(json.dumps(entries), encoding="utf-8")
        subprocess.run(command + ["missions", request, "--record-from", str(path)], check=True)
        self.assertEqual(subprocess.run(check, capture_output=True).returncode, 0)
        subprocess.run(command + ["mission", request, "18", "blocked", "Pattern decision reopened"], check=True)
        self.assertEqual(subprocess.run(check, capture_output=True).stderr.strip(), b"Unresolved: mission:18")
        page = trace.report(self.root)
        self.assertIn("32 misiones del encargo · 32 de 32 evaluadas", page)
        self.assertIn("Pattern decision reopened", page)
        other_view = page.split(f'id="request-{other}"', 1)[1].split("</article>", 1)[0]
        self.assertIn("32 misiones del encargo · 0 de 32 evaluadas", other_view)
        self.assertNotIn("Pattern decision reopened", other_view)
