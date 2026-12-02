# Workflow and Gates

## Session start gate

1. Complete the manifest core and the smallest matching task route.
2. Read only the task-relevant canonical files from `06_FILE_MAP.md`.
3. Apply B1 in the repository-root `AGENTS.md`. Inspect the Git status, local
   branches, and registered worktrees before opening another task.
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
9. Apply the [project PRISMA rule](PRISMA_2020_RULE.md)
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
| PRISMA 2020 release | Checklist, abstract and flow diagram verified against the final English PDF and supplements under the [release gate](PRISMA_2020_RULE.md#prisma-2020-release-gate) |
| Author approval | Authors, order, affiliations, email, contributions, declarations, and final text approved |
| Submission | Live route verified; submitted files/metadata match; manuscript ID and receipt archived |
| Course evidence | Correct recipient, subject, name, student ID, manuscript ID, and receipt forwarded |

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

## Manuscript writing and copyedit

Draft and revise HK261 in English. Read the surrounding section for context
and edit only the prose authorized in the task brief.

1. **Draft for scientific accuracy.** Read the installed `scientific-writing`
   skill (on the project host, `/Users/joker/.codex/skills/scientific-writing/SKILL.md`).
   Use it to organize the argument, describe methods as performed, tie claims
   to verified evidence, distinguish findings from interpretation, and report
   uncertainty and limitations. Draft in the project's IEEE LaTeX sources and
   use the existing HK261 evidence records and PRISMA 2020 checklist.
2. **Edit for natural academic English.** Read and apply the repository's
   `.agents/skills/humanizer/SKILL.md` to the authorized draft. Prefer direct
   wording, clear transitions and readable sentence lengths. Remove repetitive
   phrasing when the distinction being repeated is already clear.
3. **Verify before keeping the edit.** Compare each edit with the scientific
   draft and its evidence. Keep it only if the prose reads more clearly and the
   same claim, scope and level of certainty remain. Keep the earlier wording
   when an edit weakens a necessary qualification or obscures a technical term.
   Resolve conflicts in favor of the PRISMA 2020 project rule and the evidence.
   For example, preserve the distinction between an unknown test setting and
   a test that the study did not perform.

Preserve domain terms, definitions, labels and acronyms, measured values and
units, denominators, conditions, uncertainty, the scope and strength of claims,
citations and locators. Keep reviewer roles and AI disclosures accurate.
Protect technical terminology and LaTeX syntax during stylistic edits.

When the author requests a refreshed Vietnamese reading copy, translate the
approved English manuscript and check the translation for fidelity. Send any
proposed scientific or editorial change through the English revision process
first, then reflect the approved result in the translation.

Record both skill passes and any material wording decisions in the task review.
The usual independent scope check still applies to the final diff.

## Change and review gate

For every material change:

1. Work on a dedicated branch/worktree per phase or standalone change.
2. Change only owned paths. Use one branch/worktree throughout a Gemini.app phase.
3. Run relevant validation, builds, and audits. Mark each user requirement
   PASS, FAIL, or BLOCKED against evidence from the actual deliverables.
4. Inspect the diff for dead files, debug output, placeholders, secrets,
   unsupported claims, and unrelated edits. Resolve failures within scope and
   recheck. If blocked, report the remaining requirement, the blocker, and the
   concrete next steps without requesting closeout approval.
5. Commit the task revision only when all requirements pass. Validate canonical
   state and the automation registry when their records change. Required
   Gemini.app checkpoints are governed by their own gates below.
6. Show the user the exact commit and verification evidence. Apply B4–B6 and
   the task closeout rules in root `AGENTS.md`. After approval, verify the
   integrated commit and the final branch/worktree inventory before closing the
   task. Record the commit and reason for any deferred work. If Gemini.app
   can only see an input from the canonical checkout, keep the checkpoint
   isolated until the user approves integration.

## Manuscript edit scope and independent check

Apply this check to every HK261 English paper revision, including copyedits
and changes introduced through shared LaTeX inputs, tables, figures, data,
citations or supplements. For a requested Vietnamese translation refresh,
apply the scope check to fidelity against the approved English.

The task owner records the scope brief with the [review history](REVIEW_CASE_HISTORY.md#phạm-vi-sửa-và-kiểm-tra-độc-lập)
and includes it in the implementer's assignment before editing. Give the
independent subagent the same brief verbatim, with the baseline and candidate.

    BASELINE: exact Git commit, feedback IDs and affected PRISMA items
    ALLOWED_EDITS: one row per location
      ID | EN/VI file | section and paragraph opening or stable LaTeX label |
      exact change and required result | binary check
    ALLOWED_SYNC: named derived files or outputs, permitted changes and checks
    LOCKED: every location outside the list and any named evidence, counts,
      citations, disclosures or other invariants that must be preserved

Use a table, figure or equation label and row, panel or caption where
applicable. Page and line numbers can supplement those anchors. Name each
language's target, even when the edit is equivalent. List intended rebuilds,
checklist and supplement updates explicitly. Expected pagination, line-wrap
or generated metadata changes may be approved as derived effects. A rebuild
does not authorize unrelated changes to source, data, archive contents or
claims. If work requires another location, report it and obtain scope
approval before editing it. Append the brief revision and its authorizing
decision to the history.

### Retention check for approved manuscript content

Record the exact Git baseline and the approved content that must remain in
the candidate. Check the title, authors and affiliations, Abstract, each
section, figures and captions, tables, equations, references, declarations
(including acknowledgments and AI disclosure), checklist, and S1–S4 entry
points. List any authorized removal with its prior locator, scope, approval
reference, and intended disposition. A correction to a factual claim only
authorizes changing that claim. For example, removing an unsupported
statement about institutional support leaves any approved neutral thanks in
place. If the purpose cannot be retained with wording supported by the
record, ask for a decision before deleting the passage.

Review removed and replaced lines against the inventory, compare section
and element presence in the rendered PDF, and compare the supplement
archive's inventory and payload changes. Check hyperlinks and artifact
locators after moves or pagination changes. Record a PASS, FAIL, or BLOCKED
result and source, physical page, or archive member for each affected item
in the review history. The independent reviewer repeats this check and
flags any unexplained loss before commit.

After editing and validation, dispatch one read-only subagent who did not
design or implement the changes. Give it the exact baseline, final candidate
and applicable evidence. It inspects the full candidate diff, including
staged, unstaged and relevant new files, and compares affected PDF or archive
contents where source alone cannot establish scope. The review must account
for every requested location and every changed hunk or derived output.
The subagent returns PASS/FAIL/BLOCKED separately for requirement coverage
and scope compliance, with file and location evidence. Overall PASS requires
both checks to pass and zero unapproved changes.

For a missing edit, unapproved change or unverifiable diff, the subagent
alerts the task owner immediately, with the exact location and expected
behavior. The task owner surfaces that warning to the user and stops the B3
gate before commit or closeout approval. Correct within the authorized scope
or obtain approval for a scope change, then submit the updated candidate for
independent recheck. If the subagent or evidence is unavailable, record
BLOCKED. Record all attempts, corrections and the independent recheck. Any
subsequent change to the reviewed deliverables invalidates their PASS. The
check verifies revision scope and does not replace human PDF-source
verification, the PRISMA release gate or the user's approval of the commit.

## Manuscript review regression gate

Use the [HK261 review register](REVIEW_REGRESSION_REGISTER.md) as the entry
point for reviewer comments and previously observed defects. Before a
manuscript, data, or supplement revision, record the baseline and identify the
affected issue IDs and PRISMA items. Add each finding with its source and
reuse the existing ID when it recurs. Before acting, record the degree of
agreement, evidence, proposed handling and acceptance criteria for each
concern. Split distinct concerns into linked subitems. After revision, record
what changed, its commit, the expected and observed results, the tested
revision and evidence locator, and which original concerns still remain.
Append these records in chronological order. Close an issue only after each
original concern has been checked or resolved with an evidence-based rationale.
Reopen failed issues. Before calling a package final or ready to submit, run
all applicable checks, including checks for closed issues, alongside the PRISMA
release gate. Resolve applicable failures or document a justified scope decision
before release.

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
scientific sequence and any batches already in flight. Each checkpoint can
be committed only when it satisfies its own gate. A checkpoint records part
of the phase and does not trigger a phase closeout request.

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
