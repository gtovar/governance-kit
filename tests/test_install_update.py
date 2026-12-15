#!/usr/bin/env python3
"""Integration tests for portable skill installation and safe updates."""

import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


KIT_ROOT = Path(__file__).resolve().parent.parent
INSTALLER = KIT_ROOT / "bin" / "install.sh"
CHECKER = KIT_ROOT / "scripts" / "governance-kit-update.py"


class InstallUpdateIntegrationTest(unittest.TestCase):
    def run_installer(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(INSTALLER), *args],
            check=True,
            cwd=KIT_ROOT,
            text=True,
            capture_output=True,
        )

    def run_updater(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(KIT_ROOT / "scripts/update.py"), *args],
            check=True,
            cwd=KIT_ROOT,
            text=True,
            capture_output=True,
        )

    def test_project_install_vendors_skills_for_opencode_and_codex(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            result = self.run_installer(str(target))

            self.assertIn("bootstrap templates installed", result.stdout)
            self.assertIn(
                "personalize README.md and docs/process/CURRENT_STAGE.md",
                result.stdout,
            )
            self.assertIn(
                "python3 scripts/governance-audit.py reports no template blockers",
                result.stdout,
            )

            skill_files = ("SKILL.md", "references/reconciliation.md")
            destinations = []
            for destination_root in (".opencode/skills", ".agents/skills"):
                for relative_path in skill_files:
                    source = (
                        KIT_ROOT
                        / "skills/governance-gatekeeper"
                        / relative_path
                    )
                    destination = (
                        target
                        / destination_root
                        / "governance-gatekeeper"
                        / relative_path
                    )
                    self.assertEqual(destination.read_bytes(), source.read_bytes())
                    destinations.append(destination)

            manifest = json.loads(
                (target / ".governance-kit/manifest.json").read_text()
            )
            for destination in destinations:
                relative_path = str(destination.relative_to(target))
                self.assertIn(relative_path, manifest["files"])
            for process_doc in (
                "docs/process/CURRENT_STAGE.md",
                "docs/process/PROJECT_MAP.md",
                "docs/process/DEVELOPMENT_WORKFLOW.md",
            ):
                self.assertIn(process_doc, manifest["files"])

            playbook = "docs/SCREEN_DESIGN_PLAYBOOK.md"
            screen_template = "docs/templates/screen_brief_template.md"
            screen_pattern_library = "docs/SCREEN_PATTERN_LIBRARY.md"
            screen_files = [
                (playbook, f"core/{playbook}"),
                ("docs/SCREEN_MISSIONS.json", "core/docs/SCREEN_MISSIONS.json"),
                ("docs/SCREEN_VISUAL_TREATMENTS.md", "core/docs/SCREEN_VISUAL_TREATMENTS.md"),
                ("docs/SCREEN_INTERACTION_PATTERNS.md", "core/docs/SCREEN_INTERACTION_PATTERNS.md"),
                (screen_pattern_library, f"core/{screen_pattern_library}"),
                (screen_template, "core/templates/screen_brief_template.md"),
            ]
            self.assertFalse((target / "docs/screen-patterns").exists())
            self.assertFalse((target / "reports").exists())
            for installed_path, source_path in screen_files:
                self.assertEqual(
                    (target / installed_path).read_bytes(),
                    (KIT_ROOT / source_path).read_bytes(),
                )
                self.assertEqual(manifest["files"][installed_path]["src"], source_path)
            self.assertIn(playbook, (target / "AGENTS.md").read_text())
            self.assertIn("SCREEN_PATTERN_LIBRARY.md", (target / playbook).read_text())
            self.assertIn("SCREEN_PATTERN_LIBRARY.md", (target / "docs/index.md").read_text())

            self.assertEqual(
                manifest["distribution"]["github_repository"],
                "gtovar/governance-kit",
            )
            self.assertEqual(manifest["distribution"]["installed_version"], (KIT_ROOT / "VERSION").read_text().strip())

            audit = target / "scripts/governance-audit.py"
            self.assertTrue(audit.is_file())
            self.assertTrue(os.access(audit, os.X_OK))
            self.assertTrue((target / "scripts/governance-kit-update.py").is_file())

    def test_install_records_configured_github_release_source(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            self.run_installer(str(target), "--github-repo", "example/governance-kit")

            manifest = json.loads(
                (target / ".governance-kit/manifest.json").read_text()
            )
            self.assertEqual(manifest["version"], 3)
            self.assertEqual(
                manifest["distribution"]["github_repository"],
                "example/governance-kit",
            )
            self.assertEqual(manifest["distribution"]["installed_version"], (KIT_ROOT / "VERSION").read_text().strip())

    def test_reinstall_for_an_adapter_does_not_reset_customized_file_baselines(
        self,
    ) -> None:
        # Regression: bin/install.sh's final manifest step used to rehash every
        # tracked file against current disk content on every run, including a
        # re-run that only adds an adapter or profile to an already-installed
        # project. That reset a customized file's tracked baseline to its own
        # customized content, so the next `update` treated it as "unmodified"
        # and silently overwrote it with the kit's generic version — destroying
        # real project content (observed live: AGENTS.md, README.md,
        # docs/index.md, docs/instruction-registry.json all got overwritten
        # this way on a production project after a plain `--adapter claude`
        # re-run followed by `update`).
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))

            agents_path = target / "AGENTS.md"
            with agents_path.open("a") as f:
                f.write("\nproject-specific customization line\n")
            customized_content = agents_path.read_text()

            # Re-running the installer to add an adapter must not disturb the
            # tracked baseline for a file the project already customized.
            self.run_installer(str(target), "--adapter", "claude")

            self.assertEqual(agents_path.read_text(), customized_content)

            result = self.run_updater("update", str(KIT_ROOT), str(target))
            self.assertIn("customized — kept (never overwrite)", result.stdout)
            self.assertIn("AGENTS.md", result.stdout)
            self.assertEqual(
                agents_path.read_text(),
                customized_content,
                "update must never overwrite a file customized before a "
                "later --adapter/--profile re-install",
            )

    def test_update_syncs_claude_adapter_only_when_already_installed(self) -> None:
        # Gap found alongside the baseline-reset bug: .claude/skills/*,
        # CLAUDE.md, and .claude/settings.json were never in update.py's
        # collect_pairs at all, so a project that opted into --adapter claude
        # would never receive future kit changes to those files through
        # `update` — permanently frozen at install time with no report even
        # mentioning them. Fix must be opt-in: a project that never installed
        # the Claude adapter must not have it silently created by `update`.
        with tempfile.TemporaryDirectory() as temp_dir:
            with_claude = Path(temp_dir) / "with-claude"
            without_claude = Path(temp_dir) / "without-claude"
            self.run_installer(str(with_claude), "--adapter", "claude")
            self.run_installer(str(without_claude))

            manifest = json.loads(
                (with_claude / ".governance-kit/manifest.json").read_text()
            )
            self.assertIn(".claude/settings.json", manifest["files"])
            self.assertIn(
                ".claude/skills/governance-reviewer/SKILL.md", manifest["files"]
            )

            skill_source = KIT_ROOT / "skills/governance-reviewer/SKILL.md"
            original_content = skill_source.read_text()
            try:
                skill_source.write_text(original_content + "\nupdate-sync-probe\n")

                self.run_updater("update", str(KIT_ROOT), str(with_claude))
                synced = (
                    with_claude / ".claude/skills/governance-reviewer/SKILL.md"
                ).read_text()
                self.assertIn("update-sync-probe", synced)

                self.run_updater("update", str(KIT_ROOT), str(without_claude))
                self.assertFalse((without_claude / "CLAUDE.md").exists())
                self.assertFalse((without_claude / ".claude").exists())
            finally:
                skill_source.write_text(original_content)

    def test_install_detects_spec_kit_and_adds_integration_guide(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            (target / ".specify/memory").mkdir(parents=True)
            (target / ".specify/memory/constitution.md").write_text("# Constitution\n")

            result = self.run_installer(str(target))

            guide = target / "docs/SPEC_KIT_INTEGRATION.md"
            self.assertTrue(guide.is_file())
            self.assertIn("Spec Kit detected", result.stdout)
            manifest = json.loads((target / ".governance-kit/manifest.json").read_text())
            self.assertIn("docs/SPEC_KIT_INTEGRATION.md", manifest["files"])

    def test_install_without_spec_kit_never_adds_integration_guide(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            result = self.run_installer(str(target))
            self.run_updater("update", str(KIT_ROOT), str(target))

            self.assertNotIn("Spec Kit", result.stdout)
            self.assertFalse((target / "docs/SPEC_KIT_INTEGRATION.md").exists())

    def test_update_adds_integration_guide_once_spec_kit_is_present(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            (target / ".specify").mkdir()

            self.run_updater("update", str(KIT_ROOT), str(target))

            self.assertTrue((target / "docs/SPEC_KIT_INTEGRATION.md").is_file())

    def test_install_warns_when_existing_agents_md_keeps_constitution_inactive(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            target.mkdir()
            (target / "AGENTS.md").write_text("# Project design notes\n")

            result = self.run_installer(str(target))

            self.assertEqual((target / "AGENTS.md").read_text(), "# Project design notes\n")
            self.assertIn("kit constitution is NOT active", result.stdout)

    def test_reinstall_over_kit_constitution_does_not_warn(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))

            result = self.run_installer(str(target))

            self.assertNotIn("kit constitution is NOT active", result.stdout)

    def test_configure_update_migrates_a_legacy_install(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            (target / "scripts/governance-kit-update.py").unlink()
            manifest_path = target / ".governance-kit/manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["files"].pop("scripts/governance-kit-update.py")
            manifest.pop("distribution", None)
            manifest_path.write_text(json.dumps(manifest))

            result = subprocess.run(
                [
                    str(INSTALLER),
                    "configure-update",
                    str(target),
                    "--github-repo",
                    "example/governance-kit",
                ],
                check=True,
                cwd=KIT_ROOT,
                text=True,
                capture_output=True,
            )

            configured = json.loads(manifest_path.read_text())
            self.assertIn("configured GitHub Releases source", result.stdout)
            self.assertTrue((target / "scripts/governance-kit-update.py").is_file())
            self.assertEqual(
                configured["distribution"]["github_repository"],
                "example/governance-kit",
            )
            self.assertEqual(configured["distribution"]["installed_version"], "0.0.0")

    def test_installed_update_checker_fails_open_without_source(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            manifest_path = target / ".governance-kit/manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest.pop("distribution", None)
            manifest_path.write_text(json.dumps(manifest))

            result = subprocess.run(
                [sys.executable, "scripts/governance-kit-update.py", "check"],
                cwd=target,
                check=False,
                text=True,
                capture_output=True,
            )

            self.assertEqual(result.returncode, 0)
            self.assertIn("not configured", result.stdout)

    def test_installed_update_checker_configures_default_source(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            target.mkdir()
            manifest_path = target / ".governance-kit/manifest.json"
            manifest_path.parent.mkdir()
            manifest_path.write_text(json.dumps({"version": 3, "files": {}}))

            result = subprocess.run(
                [sys.executable, str(CHECKER), "configure", "--root", str(target)],
                check=False,
                text=True,
                capture_output=True,
            )

            manifest = json.loads(manifest_path.read_text())
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("configured: gtovar/governance-kit", result.stdout)
            self.assertEqual(
                manifest["distribution"]["github_repository"],
                "gtovar/governance-kit",
            )
            self.assertEqual(manifest["distribution"]["installed_version"], "0.0.0")

    def test_update_checker_reports_a_newer_github_release(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            manifest_path = target / ".governance-kit/manifest.json"
            manifest_path.parent.mkdir(parents=True)
            manifest_path.write_text(
                json.dumps(
                    {
                        "version": 3,
                        "distribution": {
                            "github_repository": "example/governance-kit",
                            "installed_version": "0.1.0",
                        },
                        "files": {},
                    }
                )
            )
            spec = importlib.util.spec_from_file_location("kit_update_checker", CHECKER)
            assert spec and spec.loader
            checker = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(checker)
            checker.request_release = lambda _repository: {
                "tag_name": "v0.1.1",
                "body": "- Commit boundary\n",
                "html_url": "https://example.test/releases/v0.1.1",
            }
            output = io.StringIO()
            with redirect_stdout(output):
                result = checker.cmd_check(target)

            self.assertEqual(result, 0)
            self.assertIn("0.1.0 -> v0.1.1", output.getvalue())
            self.assertIn("Commit boundary", output.getvalue())

    def test_project_install_does_not_audit_unpersonalized_templates(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            result = self.run_installer(str(target))

            self.assertNotIn("advisory governance audit", result.stdout)

    def test_update_runs_trusted_audit_not_customized_project_copy(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            project_audit = target / "scripts/governance-audit.py"
            project_audit.write_text(
                "from pathlib import Path\n"
                "Path('CUSTOM_AUDIT_RAN').write_text('yes')\n"
            )

            result = self.run_installer("update", str(target))

            self.assertFalse((target / "CUSTOM_AUDIT_RAN").exists())
            self.assertIn("advisory governance audit", result.stdout)
            self.assertIn(
                "resolve only the blocker coordinates above",
                result.stdout,
            )

    def test_installed_start_ritual_runs_governance_audit_once(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            self.run_installer(str(target))

            ritual = (target / "docs/session_rituals.md").read_text()
            self.assertIn(
                "run it once after reading the\n   canonical entry documents",
                ritual,
            )
            self.assertIn(
                "blockers: make `reconcile` the primary intent",
                ritual,
            )

    def test_project_install_delivers_proactive_commit_boundary(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"

            self.run_installer(str(target))

            constitution = (target / "AGENTS.md").read_text()
            git_hygiene = (target / "docs/git_hygiene.md").read_text()
            session_rituals = (target / "docs/session_rituals.md").read_text()
            self.assertIn("## Commit boundary", constitution)
            self.assertIn("before starting new implementation", constitution)
            self.assertIn("Commit boundary before scope expansion", git_hygiene)
            self.assertIn("`commit-readiness` decision", session_rituals)

            for destination_root in (".opencode/skills", ".agents/skills"):
                gatekeeper = (
                    target
                    / destination_root
                    / "governance-gatekeeper"
                    / "SKILL.md"
                ).read_text()
                self.assertIn("### Proactive commit boundary", gatekeeper)
                self.assertIn("Do not stage, stash, commit, push", gatekeeper)

    def test_update_delivers_automatic_audit_to_an_older_managed_ritual(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            ritual_path = target / "docs/session_rituals.md"
            legacy_content = "# Session Rituals\n\nLegacy managed content.\n"
            ritual_path.write_text(legacy_content)

            manifest_path = target / ".governance-kit/manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["files"]["docs/session_rituals.md"]["hash"] = (
                hashlib.sha256(legacy_content.encode()).hexdigest()
            )
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n"
            )

            result = self.run_installer("update", str(target))

            self.assertIn("docs/session_rituals.md", result.stdout)
            self.assertIn(
                "run it once after reading the\n   canonical entry documents",
                ritual_path.read_text(),
            )

    def test_update_reports_all_project_owned_process_documents_as_protected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            current_stage = target / "docs/process/CURRENT_STAGE.md"
            customized_content = "# Project-owned current stage\n"
            current_stage.write_text(customized_content)
            manifest_path = target / ".governance-kit/manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["files"] = {
                path: entry
                for path, entry in manifest["files"].items()
                if not path.startswith("docs/process/")
            }
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n"
            )

            result = self.run_installer("update", str(target))

            self.assertEqual(current_stage.read_text(), customized_content)
            self.assertIn(
                "protected project-owned docs — kept (conscious review): 6",
                result.stdout,
            )
            for process_doc in (
                "docs/process/CURRENT_STAGE.md",
                "docs/process/PROJECT_MAP.md",
                "docs/process/DEVELOPMENT_WORKFLOW.md",
            ):
                self.assertIn(f"  - {process_doc}", result.stdout)

    def test_update_refreshes_unchanged_constitution_but_keeps_project_state(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            next_kit = Path(temp_dir) / "next-kit"
            self.run_installer(str(target))
            original_state = (target / "PROJECT_STATE.md").read_text()
            shutil.copytree(KIT_ROOT, next_kit, ignore=shutil.ignore_patterns(".git"))
            next_constitution = next_kit / "core/AGENTS.md"
            next_constitution.write_text(
                next_constitution.read_text() + "\n## Test release rule\n\nTest only.\n"
            )

            result = self.run_updater("update", str(next_kit), str(target))

            self.assertIn("AGENTS.md", result.stdout)
            self.assertIn("Test release rule", (target / "AGENTS.md").read_text())
            self.assertEqual((target / "PROJECT_STATE.md").read_text(), original_state)

    def test_update_adds_codex_skills_to_a_legacy_install(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))

            shutil.rmtree(target / ".agents")
            manifest_path = target / ".governance-kit/manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["files"] = {
                path: entry
                for path, entry in manifest["files"].items()
                if not path.startswith(".agents/skills/")
            }
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n"
            )

            result = self.run_installer("update", str(target))

            installed_skill = (
                target / ".agents/skills/governance-gatekeeper/SKILL.md"
            )
            self.assertTrue(installed_skill.is_file())
            self.assertIn("installed (new from kit)", result.stdout)

    def test_reinstall_does_not_overwrite_project_skill_customization(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))
            skill_path = target / ".agents/skills/governance-gatekeeper/SKILL.md"
            customized_content = "project-specific customization\n"
            skill_path.write_text(customized_content)

            self.run_installer(str(target))

            self.assertEqual(skill_path.read_text(), customized_content)

    def test_installed_doc_health_ignores_vendored_skill_documents(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "project"
            self.run_installer(str(target))

            result = subprocess.run(
                [str(target / "scripts/doc-health.sh")],
                check=False,
                cwd=target,
                text=True,
                capture_output=True,
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_source_kit_doc_health_uses_core_layout(self) -> None:
        result = subprocess.run(
            [str(KIT_ROOT / "scripts/doc-health.sh")],
            check=False,
            cwd=KIT_ROOT,
            text=True,
            capture_output=True,
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_source_kit_registry_check_uses_core_layout(self) -> None:
        result = subprocess.run(
            [sys.executable, str(KIT_ROOT / "scripts/check-registry.py")],
            check=False,
            cwd=KIT_ROOT,
            text=True,
            capture_output=True,
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
