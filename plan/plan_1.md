# Phase 1 Plan

## Title

Planning Control System Hardening

## Objective

Strengthen the `plan/` operating system so future LLMs cannot easily drift, fake completion, or lose execution state. This phase focuses on converting the current markdown planning loop into a stricter control loop with evidence, reconciliation, and automated verification.

## Scope

- Add stronger task and summary contracts.
- Add explicit checkbox state semantics and enforce them in instructions.
- Add evidence and validation fields to task tracking.
- Add automated consistency verification between plan, tasks, summaries, and repo state.
- Add an execution-cycle closeout rule so every run ends in reconciliation.
- Add a bilingual post-task closeout contract with conditional commit/push recommendations and a file-based context-reset protocol.

## Key Design Changes

### Task Contract Hardening

- Every task must include:
  - `Task ID`
  - `Title`
  - `Purpose`
  - `Inputs`
  - `Outputs`
  - `Dependencies`
  - `Acceptance Criteria`
  - `Validation Command`
  - `Evidence`
  - `Artifacts`
  - `Status`
  - `Summary ID on completion`
- Every task must include exactly one checkbox line from the legend.

### Summary Contract Hardening

- Every summary entry must include:
  - `Summary ID`
  - `Task ID`
  - `Date`
  - `Claimed result`
  - `Proof`
  - `Repo state impact`
  - `Validation performed`
  - `Blocking issue`
  - `Next recommended task`

### Post-Task Closeout Hardening

- After every `Completed`, `Blocked`, or `Needs Review` outcome, the LLM must emit a bilingual English/Spanish closeout block.
- That block must include:
  - `Task ID`
  - `Status`
  - `What changed`
  - `Files changed`
  - `Validation run`
  - `Commit recommendation`
  - `Push recommendation`
  - `Next task`
  - `Context reset note`
- Commit and push must be recommendations plus approval requests, not automatic actions.
- Context reset must be defined as resuming from the plan files, not as an unverifiable memory claim.

### Loop Integrity Rules

- One task per execution cycle by default.
- No task may be checked off without evidence and validation.
- If task state and repo state disagree, repo state wins and the task must be reopened.
- If scope changes mid-task, update the phase plan before continuing implementation.
- Every cycle must end with reconciliation of checkbox state, status field, and summary linkage.
- Every cycle must end with a bilingual closeout plus commit/push recommendations.

### Automation

- Add a verifier script that checks:
  - checkbox/state consistency
  - completed-task to summary-entry mapping
  - duplicate or missing IDs
  - missing evidence fields
  - invalid next-task references
  - references to files that do not exist

## Execution Order

1. Update task and summary templates for strict control.
2. Rewrite operating instructions to enforce the hardened loop.
3. Implement the plan-state verifier script.
4. Document and enforce the bilingual closeout and reset protocol.
5. Run the verifier against existing Phase 0 artifacts and repair gaps.

## Completion Criteria

- `OPERATING_INSTRUCTIONS.md` defines strict checkbox semantics and control-loop rules.
- `tasks_1.md` and `summary_1.md` use the hardened schema.
- A verifier script exists and runs locally.
- Existing phase files can be checked by the verifier.
- The next LLM can resume from `plan/` with less room for hallucinated completion.
- The system defines post-task bilingual reporting, conditional commit/push recommendations, and a concrete context-reset protocol.
