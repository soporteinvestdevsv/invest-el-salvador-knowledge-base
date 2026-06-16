import tempfile
import unittest
from pathlib import Path

from scripts import verify_plan_state


class VerifyPlanStateTests(unittest.TestCase):
    def test_phase_passes_with_minimal_valid_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            plan_dir = root / "plan"
            plan_dir.mkdir()
            (root / "artifact.txt").write_text("ok", encoding="utf-8")
            (plan_dir / "tasks_1.md").write_text(
                "# Tasks\n\n"
                "## P1-T01\n\n"
                "- [x] Completed\n"
                "- Task ID: `P1-T01`\n"
                "- Title: `Task`\n"
                "- Purpose: `Purpose`\n"
                "- Inputs: `Input`\n"
                "- Outputs: `Output`\n"
                "- Dependencies: None.\n"
                "- Acceptance Criteria: `Criteria`\n"
                "- Validation Command: `pytest`\n"
                "- Evidence: `test output`\n"
                "- Artifacts: `artifact.txt`\n"
                "- Status: `completed`\n"
                "- Summary ID on completion: `P1-S01`\n",
                encoding="utf-8",
            )
            (plan_dir / "summary_1.md").write_text(
                "# Summary\n\n"
                "## P1-S01\n\n"
                "- Summary ID: `P1-S01`\n"
                "- Task ID: `P1-T01`\n"
                "- Date: `2026-06-16`\n"
                "- Claimed result: `Done`\n"
                "- Proof: `Proof`\n"
                "- Repo state impact: `artifact.txt created`\n"
                "- Validation performed: `pytest`\n"
                "- Blocking issue: `None`\n"
                "- Next recommended task: `None`\n",
                encoding="utf-8",
            )

            old_root = verify_plan_state.ROOT
            old_plan = verify_plan_state.PLAN_DIR
            verify_plan_state.ROOT = root
            verify_plan_state.PLAN_DIR = plan_dir
            try:
                errors = verify_plan_state.verify_phase(1)
            finally:
                verify_plan_state.ROOT = old_root
                verify_plan_state.PLAN_DIR = old_plan
        self.assertEqual(errors, [])

    def test_detects_missing_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            plan_dir = root / "plan"
            plan_dir.mkdir()
            (root / "artifact.txt").write_text("ok", encoding="utf-8")
            (plan_dir / "tasks_1.md").write_text(
                "# Tasks\n\n"
                "## P1-T01\n\n"
                "- [x] Completed\n"
                "- Task ID: `P1-T01`\n"
                "- Title: `Task`\n"
                "- Purpose: `Purpose`\n"
                "- Inputs: `Input`\n"
                "- Outputs: `Output`\n"
                "- Dependencies: None.\n"
                "- Acceptance Criteria: `Criteria`\n"
                "- Validation Command: `pytest`\n"
                "- Evidence: `test output`\n"
                "- Artifacts: `artifact.txt`\n"
                "- Status: `completed`\n"
                "- Summary ID on completion: `P1-S01`\n",
                encoding="utf-8",
            )
            (plan_dir / "summary_1.md").write_text("# Summary\n", encoding="utf-8")

            old_root = verify_plan_state.ROOT
            old_plan = verify_plan_state.PLAN_DIR
            verify_plan_state.ROOT = root
            verify_plan_state.PLAN_DIR = plan_dir
            try:
                errors = verify_plan_state.verify_phase(1)
            finally:
                verify_plan_state.ROOT = old_root
                verify_plan_state.PLAN_DIR = old_plan
        self.assertTrue(any("summary id `P1-S01` not found" in error for error in errors))
