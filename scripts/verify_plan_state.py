from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLAN_DIR = ROOT / "plan"

REQUIRED_TASK_FIELDS = [
    "Task ID",
    "Title",
    "Purpose",
    "Inputs",
    "Outputs",
    "Dependencies",
    "Acceptance Criteria",
    "Validation Command",
    "Evidence",
    "Artifacts",
    "Status",
    "Summary ID on completion",
]

REQUIRED_SUMMARY_FIELDS = [
    "Summary ID",
    "Task ID",
    "Date",
    "Claimed result",
    "Proof",
    "Repo state impact",
    "Validation performed",
    "Blocking issue",
    "Next recommended task",
]

VALID_CHECKBOXES = {
    "[ ]": "pending",
    "[~]": "in_progress",
    "[x]": "completed",
    "[!]": "blocked",
    "[?]": "needs_review",
}

STATUS_TO_CHECKBOX = {
    "pending": "[ ]",
    "in_progress": "[~]",
    "completed": "[x]",
    "blocked": "[!]",
    "needs_review": "[?]",
}


@dataclass
class TaskEntry:
    section_id: str
    checkbox: str
    checkbox_label: str
    fields: dict[str, str]


@dataclass
class SummaryEntry:
    summary_id: str
    fields: dict[str, str]


def parse_key_value_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped.startswith("- "):
        return None
    content = stripped[2:]
    if ": " not in content:
        return None
    key, value = content.split(": ", 1)
    return key.strip(), value.strip()


def parse_tasks(path: Path) -> list[TaskEntry]:
    entries: list[TaskEntry] = []
    current_id: str | None = None
    checkbox: str | None = None
    checkbox_label: str | None = None
    fields: dict[str, str] = {}

    def flush() -> None:
        nonlocal current_id, checkbox, checkbox_label, fields
        if current_id is not None:
            entries.append(TaskEntry(current_id, checkbox or "", checkbox_label or "", fields.copy()))
        current_id = None
        checkbox = None
        checkbox_label = None
        fields = {}

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^##\s+(P\d+-T\d+)\s*$", raw_line)
        if heading:
            flush()
            current_id = heading.group(1)
            continue
        if current_id is None:
            continue
        checkbox_match = re.match(r"^- \[(.| )\]\s+(.+)$", raw_line.strip())
        if checkbox_match and checkbox is None:
            checkbox = f"[{checkbox_match.group(1)}]"
            checkbox_label = checkbox_match.group(2).strip()
            continue
        parsed = parse_key_value_line(raw_line)
        if parsed:
            key, value = parsed
            fields[key] = value
    flush()
    return entries


def parse_summary_entries(path: Path) -> list[SummaryEntry]:
    entries: list[SummaryEntry] = []
    current_heading: str | None = None
    fields: dict[str, str] = {}

    def flush() -> None:
        nonlocal current_heading, fields
        if current_heading and current_heading.startswith("P"):
            entries.append(SummaryEntry(current_heading, fields.copy()))
        current_heading = None
        fields = {}

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"^##\s+([A-Z]\d+-S\d+)\s*$", raw_line)
        if heading:
            flush()
            current_heading = heading.group(1)
            continue
        if re.match(r"^##\s+[A-Z].+$", raw_line):
            flush()
            current_heading = None
            continue
        if current_heading is None:
            continue
        parsed = parse_key_value_line(raw_line)
        if parsed:
            key, value = parsed
            fields[key] = value
    flush()
    return entries


def verify_phase(phase: int) -> list[str]:
    errors: list[str] = []
    tasks_path = PLAN_DIR / f"tasks_{phase}.md"
    summary_path = PLAN_DIR / f"summary_{phase}.md"

    if not tasks_path.exists():
        return [f"Missing tasks file: {tasks_path}"]
    if not summary_path.exists():
        return [f"Missing summary file: {summary_path}"]

    tasks = parse_tasks(tasks_path)
    summaries = parse_summary_entries(summary_path)
    tasks_by_id: dict[str, TaskEntry] = {}
    summaries_by_id: dict[str, SummaryEntry] = {}

    for task in tasks:
        if task.section_id in tasks_by_id:
            errors.append(f"Duplicate task heading: {task.section_id}")
        tasks_by_id[task.section_id] = task

        if task.checkbox not in VALID_CHECKBOXES:
            errors.append(f"{task.section_id}: invalid checkbox marker `{task.checkbox}`")
        for field in REQUIRED_TASK_FIELDS:
            if field not in task.fields:
                errors.append(f"{task.section_id}: missing task field `{field}`")

        field_task_id = strip_ticks(task.fields.get("Task ID", ""))
        if field_task_id and field_task_id != task.section_id:
            errors.append(f"{task.section_id}: Task ID field does not match section heading")

        status = strip_ticks(task.fields.get("Status", "")).lower()
        if status not in STATUS_TO_CHECKBOX:
            errors.append(f"{task.section_id}: invalid status `{status}`")
        elif task.checkbox and STATUS_TO_CHECKBOX[status] != task.checkbox:
            errors.append(f"{task.section_id}: checkbox {task.checkbox} does not match status `{status}`")

    for task in tasks:
        dependencies = extract_tick_list(task.fields.get("Dependencies", ""))
        my_status = strip_ticks(task.fields.get("Status", "")).lower()
        for dep in dependencies:
            if dep and dep != "None" and dep not in tasks_by_id:
                errors.append(f"{task.section_id}: dependency `{dep}` does not exist")
            if dep in tasks_by_id and my_status in {"in_progress", "completed"}:
                dep_status = strip_ticks(tasks_by_id[dep].fields.get("Status", "")).lower()
                if dep_status != "completed":
                    errors.append(f"{task.section_id}: dependency `{dep}` is not completed")

        artifact_value = task.fields.get("Artifacts", "")
        for artifact in extract_tick_list(artifact_value):
            rel = artifact.strip()
            if not rel or rel == "None":
                continue
            if not (ROOT / rel).exists():
                errors.append(f"{task.section_id}: artifact path does not exist `{rel}`")

    for summary in summaries:
        if summary.summary_id in summaries_by_id:
            errors.append(f"Duplicate summary heading: {summary.summary_id}")
        summaries_by_id[summary.summary_id] = summary
        for field in REQUIRED_SUMMARY_FIELDS:
            if field not in summary.fields:
                errors.append(f"{summary.summary_id}: missing summary field `{field}`")
        task_id = strip_ticks(summary.fields.get("Task ID", ""))
        if task_id and task_id not in tasks_by_id:
            errors.append(f"{summary.summary_id}: references missing task `{task_id}`")
        next_task = strip_ticks(summary.fields.get("Next recommended task", ""))
        if next_task and next_task != "None" and next_task not in tasks_by_id:
            errors.append(f"{summary.summary_id}: next recommended task `{next_task}` does not exist")

    for task in tasks:
        status = strip_ticks(task.fields.get("Status", "")).lower()
        summary_id = strip_ticks(task.fields.get("Summary ID on completion", ""))
        if status == "completed":
            if not summary_id:
                errors.append(f"{task.section_id}: completed task missing summary id")
            elif summary_id not in summaries_by_id:
                errors.append(f"{task.section_id}: summary id `{summary_id}` not found")
            else:
                linked_task = strip_ticks(summaries_by_id[summary_id].fields.get("Task ID", ""))
                if linked_task != task.section_id:
                    errors.append(f"{task.section_id}: linked summary `{summary_id}` points to `{linked_task}`")
        elif summary_id:
            errors.append(f"{task.section_id}: non-completed task should not have completion summary id")

    return errors


def strip_ticks(value: str) -> str:
    return value.strip().strip("`")


def extract_tick_list(value: str) -> list[str]:
    if not value:
        return []
    ticked = re.findall(r"`([^`]+)`", value)
    if ticked:
        return ticked
    return [part.strip().rstrip(".") for part in value.split(",") if part.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify plan/task/summary consistency.")
    parser.add_argument("--phase", type=int, required=True, help="Phase number to verify.")
    args = parser.parse_args(argv)

    errors = verify_phase(args.phase)
    if errors:
        print(f"FAIL phase {args.phase}")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS phase {args.phase}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
