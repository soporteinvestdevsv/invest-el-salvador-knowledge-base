# Phase 1 Tasks

## Checkbox Legend

- [ ] Pending
- [~] In Progress
- [x] Completed
- [!] Blocked
- [?] Needs Review

## P1-T01

- [x] Completed
- Task ID: `P1-T01`
- Title: `Harden the task template`
- Purpose: Add evidence, validation, and artifact fields so tasks cannot be "completed" with vague prose alone.
- Inputs: `plan/ACTIVE_PHASE.md`, `plan/plan_1.md`, existing `tasks_0.md`, critique of the planning system.
- Outputs: hardened task schema applied to the active phase task file format.
- Dependencies: None.
- Acceptance Criteria: The active task template explicitly includes `Validation Command`, `Evidence`, and `Artifacts`.
- Validation Command: `manual review of tasks_1.md and plan/OPERATING_INSTRUCTIONS.md`
- Evidence: `updated task schema present in plan files`
- Artifacts: `plan/tasks_1.md`
- Status: `completed`
- Summary ID on completion: `P1-S01`

## P1-T02

- [x] Completed
- Task ID: `P1-T02`
- Title: `Harden the summary template`
- Purpose: Force every completion claim to carry proof and repo-state impact.
- Inputs: `plan/ACTIVE_PHASE.md`, `plan/plan_1.md`, existing `summary_0.md`, critique of the planning system.
- Outputs: hardened summary schema for the active phase.
- Dependencies: `P1-T01`
- Acceptance Criteria: The active summary template explicitly includes `Claimed result`, `Proof`, `Repo state impact`, and `Blocking issue`.
- Validation Command: `manual review of summary_1.md and plan/OPERATING_INSTRUCTIONS.md`
- Evidence: `updated summary schema present in plan files`
- Artifacts: `plan/summary_1.md`
- Status: `completed`
- Summary ID on completion: `P1-S02`

## P1-T03

- [x] Completed
- Task ID: `P1-T03`
- Title: `Implement plan-state verifier`
- Purpose: Add a script that mechanically checks task, summary, and instruction consistency.
- Inputs: `plan/`, hardened schemas, repo file paths.
- Outputs: verifier script under `scripts/`.
- Dependencies: `P1-T01`, `P1-T02`
- Acceptance Criteria: The verifier detects missing summary links, inconsistent checkbox/state pairs, duplicate IDs, invalid next-task references, and missing required fields.
- Validation Command: `python <verifier> --phase 0`
- Evidence: `verifier output`
- Artifacts: `scripts/verify_plan_state.py`
- Status: `completed`
- Summary ID on completion: `P1-S03`

## P1-T04

- [x] Completed
- Task ID: `P1-T04`
- Title: `Backfit Phase 0 to the hardened contract`
- Purpose: Make the existing Phase 0 records pass the stricter verifier.
- Inputs: `plan/tasks_0.md`, `plan/summary_0.md`, verifier script.
- Outputs: corrected Phase 0 plan-state files.
- Dependencies: `P1-T03`
- Acceptance Criteria: Phase 0 passes the verifier with no contract errors.
- Validation Command: `python <verifier> --phase 0`
- Evidence: `successful verifier result for phase 0`
- Artifacts: `plan/tasks_0.md`, `plan/summary_0.md`
- Status: `completed`
- Summary ID on completion: `P1-S04`

## P1-T05

- [x] Completed
- Task ID: `P1-T05`
- Title: `Document the execution closeout and reset loop`
- Purpose: Prevent partial task drift by making reconciliation, bilingual closeout, commit/push recommendation, and context reset required end-of-cycle steps.
- Inputs: hardened instructions, verifier behavior.
- Outputs: updated operating instructions and phase documentation.
- Dependencies: `P1-T03`
- Acceptance Criteria: Instructions explicitly require end-of-cycle reconciliation and define what to do on blockers, review state, amendments, scope changes, bilingual closeout, commit/push recommendations, and context reset.
- Validation Command: `manual review of plan/OPERATING_INSTRUCTIONS.md`
- Evidence: `closeout and reset protocol text added`
- Artifacts: `plan/OPERATING_INSTRUCTIONS.md`
- Status: `completed`
- Summary ID on completion: `P1-S05`

## P1-T06

- [x] Completed
- Task ID: `P1-T06`
- Title: `Reconcile Phase 1 state`
- Purpose: Close the phase with matching task, summary, and verification state.
- Inputs: Phase 1 implementation outputs, verifier results.
- Outputs: updated `tasks_1.md` and `summary_1.md`.
- Dependencies: `P1-T04`, `P1-T05`
- Acceptance Criteria: Every completed Phase 1 task has a summary entry, valid checkbox state, and verifier-backed evidence.
- Validation Command: `python <verifier> --phase 1`
- Evidence: `successful verifier result for phase 1`
- Artifacts: `plan/tasks_1.md`, `plan/summary_1.md`
- Status: `completed`
- Summary ID on completion: `P1-S06`
