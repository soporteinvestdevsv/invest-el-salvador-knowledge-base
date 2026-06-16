# Phase 0 Plan

## Objective

Implement a reusable PDF-to-Markdown and PDF-to-TOON conversion system for the Invest in El Salvador RAG corpus, execute Batch 2 for the 12 pending English law PDFs, and maintain resumable LLM state in `plan/`.

## Scope

- Build a manifest-driven conversion workflow.
- Enforce UTF-8 output and direct file-content mojibake validation.
- Validate the 5 completed Spanish law outputs and remediate only if real UTF-8 issues are found.
- Convert the 12 pending English law PDFs and mark them processed after validation.
- Add non-law schema scaffolding for future categories.
- Add tests and instructions so another LLM can continue with minimal context.

## Output Contracts

### Laws (`Ley`)

- Markdown frontmatter contains `id` and `cat`.
- Title uses the slug-derived display title.
- Body contains one heading per article.
- TOON uses:

```text
Source: <id>
Articles[N]{no, txt}:
```

### Non-law Categories

- Markdown uses section-based headings.
- TOON uses:

```text
Source: <id>
Sections[N]{idx, title, kind, body}:
```

- Allowed kinds: `section`, `subsection`, `table`, `list`, `fact`.

## Workflow Rules

- `manifest.toon` is the canonical queue.
- Outputs are written only to the manifest-declared paths.
- No document is marked `processed` until both output files pass validation.
- Mojibake validation is a hard gate.
- Planning files in `plan/` must be updated as tasks complete.

## Execution Order

1. Establish plan, task, and summary contracts.
2. Write workflow instructions for future LLM runs.
3. Implement the manifest parser and conversion CLI.
4. Implement UTF-8 and mojibake validation.
5. Validate the completed Spanish law files.
6. Convert the 12 pending English laws.
7. Add non-law scaffolding and tests.
8. Reconcile manifest state and phase closeout.

## Completion Criteria

- `plan/` contains stable operating instructions, a complete phase plan, task queue, and summary ledger.
- The repo contains a reusable conversion script and tests.
- The 5 existing Spanish law outputs are validated as clean or remediated if needed.
- The 12 English laws are converted to `.md` and `.toon`.
- The manifest statuses for those 12 English laws are updated to `processed`.
- Future LLM sessions can resume from `plan/` and `CONVERSION_WORKFLOW.md` alone.
