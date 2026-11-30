# Workflow and Gates

## Session start gate

1. Complete the manifest core and the smallest matching task route.
2. Read only the task-relevant canonical files from `06_FILE_MAP.md`.
3. Inspect Git status/branches and record pre-existing changes.
4. State one concrete task and measurable completion criteria.
5. Identify whether the task is writing/editing (Codex) or research/synthesis
   (eligible for routed delegation).
6. Publish `CODE_FIRST_DECISION: REUSE_EXISTING | WRITE_SCRIPT | MANUAL -- reason`
   after the five governance fields. Verify existing automation before writing
   new code; write code before repetitive manual work; keep judgment-heavy or
   uneconomical one-off work manual.
7. Search `automation/artifact_catalog.json` through
   `.codex/hooks/automation_registry.py search` before implementing code.
8. Report current evidence boundary and any missing user decision.
9. Apply the [project PRISMA rule](../AGENTS.md#prisma-2020-is-the-primary-standard)
   before judging or implementing changes. Include any affected items in the
   task acceptance criteria.

## Project workflow

| Stage | Gate before advancing |
|---|---|
| Requirements | Every official and later user requirement maps to an artifact/action |
| Protocol | RQs, eligibility, information sources, extraction, appraisal, and synthesis are fixed or amended prospectively |
| Discovery | Exact query, platform, date, filters, returned/exported counts, raw file, and limitation recorded |
| Deduplication | Zero duplicate records after DOI/title normalization; preprint/published families linked |
| Screening | Every record has a decision; every excluded full text has one primary reason; uncertainty remains explicit |
| Full-text intake | Identity/version/readability checked; lawful provenance logged |
| Extraction | Every required field has evidence locator or `not reported` |
| Quality appraisal | Ten domains completed with rationale for every included study |
| PRISMA reconciliation | Record/report/study arithmetic passes with zero unexplained difference |
| Synthesis | Every RQ claim maps to accepted included-study evidence; heterogeneous outcomes are not pooled without compatibility/variance |
| Manuscript | Methods-Results-Discussion-Introduction agree; Title/Abstract/Keywords updated after substantive changes |
| Integrity/build | Zero placeholders/unverified citations/fabricated values; LaTeX builds; PDF pages inspected |
| PRISMA 2020 release | Checklist, abstract and flow diagram verified against the exact final PDFs and supplements as described below |
| Author approval | Authors, order, affiliations, email, contributions, declarations, and final text approved |
| Submission | Live route verified; submitted files/metadata match; manuscript ID and receipt archived |
| Course evidence | Correct recipient, subject, name, student ID, manuscript ID, and receipt forwarded |

## PRISMA 2020 release gate

Run this check before designating either manuscript edition as final or ready
to submit. Save the audit with the versioned release evidence in the repository.

1. Check all 27 main items and their subitems against the
   [official expanded checklist](https://www.prisma-statement.org/prisma-2020-checklist).
   Verify each applicable statement against the compiled PDFs or the supplements
   supplied with them. Record the item, status, and page, section or supplement
   locator. Give a reason and locator for each limitation, unperformed method or
   inapplicable item. Keep unresolved evidence distinct from inapplicability.
2. Check the abstract in each language against the
   [PRISMA 2020 abstract checklist](https://www.prisma-statement.org/abstracts).
   Verify that the abstracts, main text and supplements agree on scope, methods,
   counts, outcomes and limitations.
3. Verify the [PRISMA flow diagram](https://www.prisma-statement.org/prisma-2020-flow-diagram)
   against the reconciled ledger and exclusion reasons. Check records, reports
   and studies separately, and reconcile counts across the diagram, both
   manuscripts and the released supplements. Verify that the exact executed
   searches, their dates and filters, screening and extraction roles, and
   declared data or code access are traceable from the package.
4. Record PASS or FAIL for each check. Fix applicable reporting omissions,
   contradictions, broken evidence locators and pending required declarations
   before marking the release as final. Where a method was not performed,
   report that fact and its implications, and determine from the protocol and
   evidence whether additional work is necessary before release.

## Manuscript drafting order

Use the user's HCMUT workflow order for drafting, while preserving the journal's
section order in the final manuscript:

1. Authors and roles.
2. Abstract draft.
3. Keywords.
4. Title.
5. Methods.
6. Results.
7. Discussion.
8. Introduction.
9. Conclusion.
10. Acknowledgements/declarations.
11. References.
12. Appendix.

Iterate Methods -> Results -> Discussion -> Introduction until all claims and
measurements agree. Never repair a scientific mismatch only by rewriting prose.

## Change and review gate

For every material change:

1. Work on a dedicated branch/worktree per phase or standalone change.
2. Change only owned paths. Use one branch/worktree throughout a Gemini.app phase.
3. Run relevant validation/build/audit.
4. Inspect diff for dead files, debug output, placeholders, secrets, unsupported
   claims, and unrelated edits.
5. Commit each checkpoint atomically with an intent-revealing message. Validate
   canonical state and the automation registry when their records change.
6. At phase completion, show the user the committed revision and verification
   results. Follow B4–B6 in root `AGENTS.md` for approval, integration and cleanup.
   If Gemini.app can only see an input from the canonical checkout, keep the
   checkpoint isolated until the user approves integration.

## Status language

Use only evidence-bounded labels:

- `accepted`: all mandatory criteria PASS after Codex review.
- `unreviewed`: provider/task completed but no full gate yet.
- `rejected`: at least one mandatory criterion FAILS.
- `uncertain`: evidence does not support a final eligibility/claim decision.
- `historical`: retained for audit but not current source of truth.

## Commit checkpoints for Gemini.app phases

Apply the repository-root `AGENTS.md` pre-task, code-first and Git contract.
Apply this workflow from the next phase after integration. Preserve the approved
scientific sequence and any batches already in flight.

1. **Setup commit.** Store the phase manifest, predictable briefs and stable
   message IDs together. Authorize only the first batch in canonical state.
2. **Send and monitor.** Use the same brief, message ID and inputs to recover a
   lost receipt. Inspect an existing task by ID once known. The bridge receipt
   records dispatch between setup and review. Save the receipt with the review.
3. **One review commit per batch.** Save the receipt, raw provider output,
   criterion-by-criterion review and only accepted data. Update canonical
   state and append its matching event in that commit. On PASS authorize the
   next planned batch. On FAIL quarantine the result and authorize only a
   committed correction with its own stable ID linked to the failed parent,
   when a correction is ready. Preserve the reviewed failure if correction
   preparation is deferred.
4. **Phase close.** Consolidate and validate the complete phase, record final
   canonical state/event, integrate and verify it before entering the next
   approved phase. Record the automation decision once per phase and append a
   decision when the approach changes.

In each batch/phase acceptance commit, register its artifacts in the progress
tracker and refresh the [PRISMA evidence index](../prisma_evidence/README.md).
See [evidence maintenance](../prisma_evidence/MAINTENANCE.md) for required files.

Owned scopes must be clean and the authorized brief must be committed before
each send. Read-only lookups and repairing current work remain available while
owned scopes are dirty. Codex verifies these conditions before dispatch.

## Timestamp rule (user request: 2026-11-25T23:02:44+07:00)

Store task timestamps once in `current_state.json`: `started_at`, `updated_at`,
and `completed_at` for completed/rejected work. Append a matching timestamped
event. Use actual RFC 3339 seconds with a known timezone, normally `+07:00`;
never use future, date-only, relative or invented historical times. Require
`started_at <= completed_at <= updated_at <= current time` when completed.

Run `python3 .codex/hooks/project_state.py validate`. For Gemini.app, the
phase manifest or batch review and its state transition share a commit.
Record provider and acceptance timestamps from their respective observations.
Compatibility Markdown and the manifest do not duplicate task timestamps.
