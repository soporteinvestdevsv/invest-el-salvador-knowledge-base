# Phase 0 Tasks

## P0-T01

- [x] Completed
- Task ID: `P0-T01`
- Title: `Establish planning state`
- Purpose: Write the phase plan, task queue, summary ledger contract, and operating instructions.
- Inputs: Approved plan, repo manifest, existing `plan/` directory.
- Outputs: `plan/plan_0.md`, `plan/tasks_0.md`, `plan/summary_0.md`, `plan/OPERATING_INSTRUCTIONS.md`.
- Dependencies: None.
- Acceptance Criteria: Planning files exist, are machine-scannable, and define stable IDs and update rules.
- Validation Command: `manual review of plan/plan_0.md, plan/tasks_0.md, plan/summary_0.md, and plan/OPERATING_INSTRUCTIONS.md`
- Evidence: `required Phase 0 control files exist and contain stable IDs`
- Artifacts: `plan/plan_0.md`, `plan/tasks_0.md`, `plan/summary_0.md`, `plan/OPERATING_INSTRUCTIONS.md`
- Status: `completed`
- Summary ID on completion: `P0-S01`

## P0-T02

- [x] Completed
- Task ID: `P0-T02`
- Title: `Write conversion workflow instructions`
- Purpose: Capture the repo-level conversion contract so another LLM can operate without reconstructing decisions.
- Inputs: Phase plan, manifest schema, existing law outputs.
- Outputs: `CONVERSION_WORKFLOW.md`.
- Dependencies: `P0-T01`
- Acceptance Criteria: Workflow doc defines read order, output schemas, UTF-8 rules, commands, validation, and new PDF intake.
- Validation Command: `manual review of CONVERSION_WORKFLOW.md`
- Evidence: `workflow document defines schemas, commands, and intake steps`
- Artifacts: `CONVERSION_WORKFLOW.md`
- Status: `completed`
- Summary ID on completion: `P0-S02`

## P0-T03

- [x] Completed
- Task ID: `P0-T03`
- Title: `Implement manifest-driven conversion CLI`
- Purpose: Build a reusable script that filters manifest rows and converts PDFs into Markdown and TOON outputs.
- Inputs: `manifest.toon`, `invest_pdfs/`, conversion contracts.
- Outputs: `scripts/rag_converter.py`, `scripts/__init__.py`.
- Dependencies: `P0-T02`
- Acceptance Criteria: Script supports `convert` and `validate` commands with manifest filters and specific ids.
- Validation Command: `manual review of scripts/rag_converter.py`
- Evidence: `converter script exposes convert and validate commands with manifest filters`
- Artifacts: `scripts/rag_converter.py`, `scripts/__init__.py`
- Status: `completed`
- Summary ID on completion: `P0-S03`

## P0-T04

- [x] Completed
- Task ID: `P0-T04`
- Title: `Implement UTF-8 and mojibake validation`
- Purpose: Ensure files are validated by content, not terminal rendering.
- Inputs: Conversion script, existing outputs.
- Outputs: Validator logic inside `scripts/rag_converter.py`.
- Dependencies: `P0-T03`
- Acceptance Criteria: Validation fails on mojibake markers and checks output presence and schema.
- Validation Command: `manual review of scripts/rag_converter.py`
- Evidence: `converter script contains UTF-8 normalization, mojibake checks, and output validation`
- Artifacts: `scripts/rag_converter.py`
- Status: `completed`
- Summary ID on completion: `P0-S04`

## P0-T05

- [x] Completed
- Task ID: `P0-T05`
- Title: `Validate completed Spanish laws`
- Purpose: Confirm whether the current five Spanish law outputs need remediation.
- Inputs: Existing files in `invest_mds/` and `invest_toons/`.
- Outputs: Validation results and any required rewrites.
- Dependencies: `P0-T04`
- Acceptance Criteria: All five completed Spanish law outputs are validated in Python and either confirmed clean or remediated.
- Validation Command: `python scripts/rag_converter.py validate --category Ley --language es --status processed --priority true`
- Evidence: `validator output confirms all five processed Spanish law files pass`
- Artifacts: `invest_mds/bitcoin-law-es.md`, `invest_toons/bitcoin-law-es.toon`, `invest_mds/free-zones-law-es.md`, `invest_toons/free-zones-law-es.toon`
- Status: `completed`
- Summary ID on completion: `P0-S05`

## P0-T06

- [x] Completed
- Task ID: `P0-T06`
- Title: `Convert Batch 2 English laws`
- Purpose: Produce Markdown and TOON outputs for the 12 pending English law PDFs.
- Inputs: Pending law rows in `manifest.toon`, source PDFs.
- Outputs: 12 `.md` files, 12 `.toon` files, manifest updates.
- Dependencies: `P0-T05`
- Acceptance Criteria: All 12 English law outputs exist, validate, and are marked `processed` in the manifest.
- Validation Command: `python scripts/rag_converter.py validate --category Ley --language en --status processed --priority true`
- Evidence: `validator output confirms all 12 English law files pass and manifest rows are processed`
- Artifacts: `manifest.toon`, `invest_mds/bitcoin-law-en.md`, `invest_toons/bitcoin-law-en.toon`, `invest_mds/high-rise-real-estate-incentives-en.md`, `invest_toons/high-rise-real-estate-incentives-en.toon`
- Status: `completed`
- Summary ID on completion: `P0-S06`

## P0-T07

- [x] Completed
- Task ID: `P0-T07`
- Title: `Add non-law conversion scaffolding`
- Purpose: Establish the section-based output path for guides, one-pagers, sectorials, and overviews.
- Inputs: Conversion script, non-law PDFs.
- Outputs: Non-law section extraction and TOON schema support in `scripts/rag_converter.py`.
- Dependencies: `P0-T03`
- Acceptance Criteria: The script contains a non-law section path and a documented section schema.
- Validation Command: `manual review of scripts/rag_converter.py and CONVERSION_WORKFLOW.md`
- Evidence: `converter script emits Sections[N]{idx, title, kind, body} and workflow doc describes the schema`
- Artifacts: `scripts/rag_converter.py`, `CONVERSION_WORKFLOW.md`
- Status: `completed`
- Summary ID on completion: `P0-S07`

## P0-T08

- [x] Completed
- Task ID: `P0-T08`
- Title: `Add tests`
- Purpose: Cover manifest parsing, mojibake detection, law extraction, and output formatting.
- Inputs: Conversion script.
- Outputs: `tests/test_rag_converter.py`.
- Dependencies: `P0-T04`
- Acceptance Criteria: Tests run successfully locally.
- Validation Command: `python -m unittest tests.test_rag_converter`
- Evidence: `unit test suite for rag_converter passes`
- Artifacts: `tests/test_rag_converter.py`
- Status: `completed`
- Summary ID on completion: `P0-S08`

## P0-T09

- [x] Completed
- Task ID: `P0-T09`
- Title: `Reconcile phase state`
- Purpose: Finalize manifest state and record the phase progress for the next LLM session.
- Inputs: Conversion results, validation results, planning files.
- Outputs: Updated `plan/summary_0.md` and final task statuses.
- Dependencies: `P0-T06`, `P0-T08`
- Acceptance Criteria: Completed tasks have summary entries and the next recommended work is clear.
- Validation Command: `manual review of plan/tasks_0.md and plan/summary_0.md`
- Evidence: `Phase 0 task statuses and summary links are aligned with the completed conversion work`
- Artifacts: `plan/tasks_0.md`, `plan/summary_0.md`
- Status: `completed`
- Summary ID on completion: `P0-S09`
