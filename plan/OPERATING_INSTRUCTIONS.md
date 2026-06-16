# Plan Directory Operating Instructions

The `plan/` directory is the canonical state handoff for LLM-driven work in this repository.

## Files

- `plan_<n>.md`: the phase-level source of truth for phase `n`.
- `tasks_<n>.md`: the executable queue for phase `n`.
- `summary_<n>.md`: the append-only completion ledger for phase `n`.
- `ACTIVE_PHASE.md`: the authoritative selector for the currently active phase.

## Read Order

1. Read this file.
2. Read `ACTIVE_PHASE.md`.
3. Read the active `plan_<n>.md` named there.
4. Read the active `tasks_<n>.md` named there.
5. Read the latest entry in the active `summary_<n>.md` named there.
6. Read any workflow or repo files referenced by the active task.

## Checkbox Legend

Use these exact checkbox markers in every `tasks_<n>.md` file:

- `- [ ] Pending`: not started
- `- [~] In Progress`: actively being worked
- `- [x] Completed`: finished and validated
- `- [!] Blocked`: cannot continue without an external decision, missing input, or repo change
- `- [?] Needs Review`: implementation exists but acceptance is not yet proven

## Operating Rules

- No implementation work starts until it is represented in the active `tasks_<n>.md`.
- Work exactly one task per execution cycle unless the active plan explicitly authorizes a grouped exception.
- Every task entry in `tasks_<n>.md` must include exactly one checkbox summary line using the legend above.
- A task cannot be marked `completed` without a matching summary block in `summary_<n>.md`.
- When task state changes, the checkbox marker must change too.
- `summary_<n>.md` is append-only except for corrections added as explicit amendment entries.
- If scope changes, update `plan_<n>.md` first and then reconcile `tasks_<n>.md`.
- Every task must keep a stable `Task ID`.
- Every completion summary must keep a stable `Summary ID`.
- A completed task without evidence, validation, and a summary entry is invalid even if the checkbox says `- [x]`.
- Every task must define `Validation Command`, `Evidence`, and `Artifacts`.
- If task state and repo state disagree, repo state wins and the task must be reopened.
- `Blocked` and `Needs Review` tasks are not auto-selected if a resumable `In Progress` task already exists.
- A blocker may only be recorded in `summary_<n>.md`; free-form status notes are not an allowed substitute.

## Task Lifecycle

1. Determine the next task deterministically:
   - resume the first `- [~] In Progress` task if one exists
   - otherwise select the first `- [ ] Pending` task whose dependencies are completed
   - do not auto-select `- [!] Blocked` or `- [?] Needs Review` tasks
2. Mark the selected task `in_progress` by changing its checkbox to `- [~]` and its status field to `in_progress`.
3. Complete the work and validate against the task acceptance criteria.
4. If blocked, change the checkbox to `- [!]` and record the blocker in `summary_<n>.md`.
5. If implemented but not yet proven, change the checkbox to `- [?]` until validation is complete.
6. Once validated, mark it `completed`.
7. Mark the task checkbox as `- [x]` in `tasks_<n>.md`.
8. Append the completion summary block to `summary_<n>.md`.
9. Reference the summary id from the task entry.
10. Reconcile the cycle by checking checkbox state, status field, summary linkage, and evidence fields before ending the run.

## Summary Block Format

Each summary block must contain:

- `Summary ID`
- `Task ID`
- `Date`
- `Claimed result`
- `Proof`
- `Repo state impact`
- `Validation performed`
- `Blocking issue`
- `Next recommended task`

## Bilingual Closeout Block

After every task closeout, the LLM must emit a user-facing closeout message in both English and Spanish.

The closeout block must contain these fields in both languages:

- `Task ID`
- `Status`
- `What changed`
- `Files changed`
- `Validation run`
- `Commit recommendation`
- `Push recommendation`
- `Next task`
- `Context reset note`

Rules:

- Keep the English and Spanish sections semantically equivalent.
- Use concise, factual language.
- This block is required for `Completed`, `Blocked`, and `Needs Review` outcomes.
- This block does not replace the summary ledger; it supplements it.

## Commit And Push Recommendation Rules

- After each task, the LLM must explicitly state whether commit is recommended.
- After each task, the LLM must explicitly state whether push is recommended.
- The LLM must use recommendation language, not assume approval.
- The LLM must request user approval before any commit or push action.
- A commit recommendation is appropriate only when repo-tracked changes for the task are coherent and validation has passed.
- A push recommendation is appropriate only when:
  - commit-worthy changes already exist, and
  - publishing them remotely is justified for the current milestone.
- Planning-only or partial work should usually recommend `do not push yet`.

## Evidence Rules

Acceptable evidence must be concrete and auditable. Each completed task must reference at least one of:

- a command and its result
- a test run
- a verifier run
- created or modified file paths
- a manifest or repo-state change

Place evidence references in the task entry and supporting proof in the matching summary entry.

## Amendment Rules

- Do not silently rewrite a prior summary entry after another task depends on it.
- If a factual correction is needed, append a new amendment block in the same `summary_<n>.md`.
- Amendment blocks must include:
  - `Amendment ID`
  - `Corrects Summary ID`
  - `Reason`
  - `Corrected Fact`
  - `Date`

## Execution Closeout

Every execution cycle must end with:

1. task checkbox and status reconciliation
2. summary append or blocker append
3. summary id back-reference in the task entry when applicable
4. confirmation that the `Next recommended task` exists in `tasks_<n>.md`
5. if available, a verifier run against the active phase
6. a bilingual closeout block to the user
7. explicit commit recommendation
8. explicit push recommendation
9. context-reset protocol execution

## Context Reset Protocol

“Clear the context window” must be treated as a file-based reset protocol, not as a memory claim.

After a task closeout, the LLM must:

1. stop relying on free-form prior reasoning as authoritative state
2. ensure the active `tasks_<n>.md` and `summary_<n>.md` contain the latest task outcome
3. ensure the next task is explicitly named
4. on the next execution cycle, restart from:
   - `plan/OPERATING_INSTRUCTIONS.md`
   - `plan/ACTIVE_PHASE.md`
   - active `plan_<n>.md`
   - active `tasks_<n>.md`
   - latest relevant entries in active `summary_<n>.md`

The reset note in the bilingual closeout block must explicitly say that the next cycle should resume only from the plan files and summary ledger.

## Phase Rollover

When the current phase is finished:

- create the next numbered `plan_<n+1>.md`, `tasks_<n+1>.md`, and `summary_<n+1>.md`
- copy only the still-relevant context forward
- keep prior phase files unchanged as history
- update `ACTIVE_PHASE.md` to point to the new phase only after the prior phase meets all close criteria

## Phase Close Criteria

A phase is finished only when all of the following are true:

- there are no `- [ ] Pending` tasks
- there are no `- [~] In Progress` tasks
- there are no `- [?] Needs Review` tasks
- there are no `- [!] Blocked` tasks unless the new phase explicitly carries them forward
- every completed task has a matching summary entry
- the active phase passes any available verifier checks
