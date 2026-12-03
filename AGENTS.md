@/Users/joker/.codex/RTK.md

# HK261 PRISMA agent contract

Read
`Slide PPNCKH/Bai_tap_ve_nha/systematic_review_prisma/AI_AGENT_START_HERE.md`,
then the manifest core and matching route. Keep HK261 separate from the
dissertation roadmap.

For HK261, apply [the PRISMA 2020 project rule](Slide%20PPNCKH/Bai_tap_ve_nha/systematic_review_prisma/MUST_READ_AI_AGENT/PRISMA_2020_RULE.md) before evaluating any change, improvement, or rejection. Use the project's PRISMA release gate before calling a manuscript final or ready to submit.

Before finalizing HK261, require documented human verification of all
quantitative data and core classifications against the original PDFs. Limit AI
in this process to initial extraction and cross-checking. Claim full human
verification only after the evidence record confirms complete coverage.

Apply this rule to all content and wording used to draft, revise, translate, or
finalize HK261 in either language. Every substantive statement must reflect its
supporting evidence and the verification actually performed, including in
abstracts, titles, headings, tables, figures, captions and supplements.

For every HK261 English manuscript draft or revision, apply `scientific-writing`
first, then [project-local Blader Humanizer](.agents/skills/humanizer/SKILL.md).
Follow the [manuscript writing and copyedit workflow](Slide%20PPNCKH/Bai_tap_ve_nha/systematic_review_prisma/MUST_READ_AI_AGENT/03_WORKFLOW_AND_GATES.md#manuscript-writing-and-copyedit).
PRISMA 2020 and the source evidence govern every edit.

## K-Dense skill selection for HK261

Use Academic Research Suite to coordinate the review and manuscript workflow.
For each HK261 task below, open the corresponding K-Dense `SKILL.md` before
work and apply the skills relevant to the requested outcome. Record the skills
used and the evidence or deliverable produced in the existing task record.

| Work | Skill | Required check or output |
| --- | --- | --- |
| Discover or verify bibliographic records | `paper-lookup` | Record the DOI, publication version, publisher or registry source, and unresolved metadata. |
| Audit searches or plan an authorized review update | `literature-review` | Check S1 against the executed queries, fields, filters, dates, source counts, and exports. Keep any supplemental searches separate until an update is authorized. |
| Reconcile references or prepare BibTeX | `citation-management` | Verify DOI and publication metadata against authoritative sources, check duplicate records, and reconcile citations with the bibliography. |
| Check RQ5 measurements or normalize units | `uncertainty-and-units` | Record the original value, unit, denominator, measurement boundaries and conditions, and any conversion. Check comparability before comparing or combining values. |
| Reproduce agreement metrics, counts, or sensitivity analyses | `statistical-analysis` | Keep the input, method, denominators and assumptions traceable. Use descriptive synthesis when workloads, comparators, or measurement boundaries prevent pooling. |
| Make or audit figures and charts | `scientific-visualization` | Check values against source data, units and denominators, missing-data labels, legibility at IEEE print size, and grayscale contrast. |
| Draft, revise, or audit manuscript and supplement prose | `scientific-writing` | Trace claims to evidence and check PRISMA reporting. When drafting or revising the English manuscript, use the Scientific Writing then Humanizer sequence above and the approved English source for any Vietnamese refresh. |
| Turn review gaps into follow-up research questions | `hypothesis-generation` | Record testable hypotheses, plausible alternatives, measurement definitions, and criteria for rejecting each hypothesis. |

For separately authorized benchmark work, use `hypothesis-generation` first,
then `experimental-design` to set conditions, baselines, outcomes and
replications. Use `simpy` for discrete-event simulation, `networkx` when
topology analysis is needed, and `statistical-analysis` for results. Open
these optional skills when the work calls for them and keep benchmark outputs
separate from the HK261 review dataset.

PRISMA 2020, the protocol, and verified source evidence govern every use.
Record human verification of quantitative data and core classifications
against the original PDFs. Use AI for initial extraction and cross-checking.
Preserve S2 and the reconciled PRISMA counts unless the author approves a
separate evidence-based change. Keep unpublished manuscripts, private
reviewer files, and restricted PDFs local unless their external use is
explicitly authorized and permitted by the applicable policies.

## HK261 task brief

Before each new task, publish exactly:

```text
TASK: one concrete task
OWNER: CODEX_WRITING or GEMINI_RESEARCH
OWNED_PATHS: explicit paths
BINARY_ACCEPTANCE: countable or binary checks
PRE_TASK_GIT_STATUS: branch, staged/modified/untracked counts, preceding commit
CODE_FIRST_DECISION: REUSE_EXISTING | WRITE_SCRIPT | MANUAL -- one sentence
```

For each HK261 task that edits the paper, add the required scope brief from
the [manuscript edit scope and independent check](Slide%20PPNCKH/Bai_tap_ve_nha/systematic_review_prisma/MUST_READ_AI_AGENT/03_WORKFLOW_AND_GATES.md#manuscript-edit-scope-and-independent-check)
before anyone edits it. Under B3, require one independent, read-only subagent
to verify that the final diff covers every requirement and stays within that
brief. A FAIL or BLOCKED verdict requires an immediate warning and stops
approval, commit, publication and integration until a recheck passes. Record
each verdict in the HK261 review history.

For every HK261 manuscript edit, record the approved content that must
survive and verify it in the source, PDF, and S1–S4 package before B3.
Treat a change in factual wording and removal of the underlying approved
content as separate decisions. Require explicit authorization to remove an
approved passage, label, link, file, or disclosure. When a confirmed fact
rules out an earlier phrase, preserve the rest of the passage and request a
decision if no evidence-supported wording can retain its purpose.

## Git workflow and user approval

**Local commits only for AI agents.** AI agents may create commits locally.
They must never run `git push` or use an API, a tool, or another agent to push
changes to any remote. Only the user may push. B4–B6 still govern approval
and integration into the local `main` branch.

1. **B1 — Check Git before starting.** Record the branch and HEAD. Check
   `git status --short`, the unstaged diff, and the staged diff. Start only
   with zero staged, unstaged, or untracked changes. If any exist, warn the
   user and pause. Before opening another task, inventory local branches and
   worktrees with `git for-each-ref refs/heads` and `git worktree list --porcelain`.
   Finish any outstanding authorized cleanup. Identify any remaining branch or
   worktree by task, commit, and reason it is still needed. Resolve unidentified
   leftovers and pending decisions under the closeout rules below before
   creating another task branch.
2. **B2 — Isolate the task.** Create a new, descriptively named branch and a
   separate worktree from the current committed main branch.
3. **B3 — Complete and verify the request before committing.** Edit only the
   agreed scope. Check every user requirement against the actual deliverables,
   locked constraints, and relevant validation results. Mark each requirement
   PASS, FAIL, or BLOCKED and record the supporting evidence. If any required
   item fails or remains unverified, continue all authorized work that can
   resolve it and recheck. If work remains blocked, state what is missing, why,
   and the concrete next steps. Ask only for a specific dependency that needs
   the user. Keep incomplete task changes uncommitted on the same worktree
   and withhold closeout approval requests. Once every requirement passes,
   audit the diff for leftovers and secrets, stage only the intended paths,
   and create a descriptive local commit. For Gemini.app, a required setup or
   batch checkpoint may be committed on the phase branch only after its own
   established gate passes. It does not trigger phase approval.
4. **B4 — Request approval of the verified revision.** Show the user the branch,
   exact commit ID, what was completed, and the evidence that each requirement
   passed. Ask for closeout approval only at this point and wait for explicit
   approval of that exact revision before merging into local main.
5. **B5 — Revise when requested.** Return to B3 on the same branch and worktree.
   Recheck the complete request and all affected deliverables before committing
   a new revision. Repeat B4 for the new commit. Approval applies only to the
   revision shown to the user.
6. **B6 — Audit, integrate, and clean up after approval.** Review every changed
   file and check both worktrees. Remove only confirmed task leftovers. Rerun
   affected checks before committing any cleanup. If cleanup or integration
   preparation changes the approved deliverables, repeat B4. Use a fast-forward-only
   merge when possible. If main has diverged, preserve both histories and
   resolve integration safely on the task branch. Verify the integrated
   result and confirm the approved commits are reachable from main before
   removing the clean task worktree and deleting the merged branch without
   force. Also remove clean temporary worktrees and branches created for that
   task after verifying they contain no work to preserve. Check that the
   primary checkout is on `main`, its porcelain status is empty, and the
   branch/worktree inventory contains only `main` and explicitly retained work.
   Report the integrated commit, remaining branch/worktree counts, and the
   reason for each retained item before marking the task closed.

Advance an HK261 phase only after its acceptance gate and B4 approval pass.

### Conventional Commits

Use Conventional Commits for every new task commit in this repository. The
subject format is `type(scope): imperative summary`. Use lowercase English
for the type and scope. Keep the summary in English, concise, and free of a
trailing period. Use one commit per distinct change. Add an optional body after
a blank line when the rationale, verification, or migration needs explaining.

| Type | Use |
| --- | --- |
| `feat` | Add a capability or new deliverable |
| `fix` | Correct a defect or verified error |
| `docs` | Update documentation, rules, or review records |
| `refactor` | Reorganize sources with equivalent output |
| `test` | Add or improve verification |
| `build` | Change build tools or packaging |
| `ci` | Change CI configuration |
| `chore` | Perform other repository maintenance |

Use a short scope naming the affected area, such as `ieee`, `prisma`,
`supplements` or `git`. A scope may contain lowercase letters, digits and
hyphens. Before committing, review the staged paths and verify that the type,
scope and summary describe the staged outcome. Follow B4–B6 for approval and
local integration. Existing commit history is preserved.

Examples:

- `refactor(ieee): split bilingual manuscripts into section files`
- `docs(git): standardize commit messages`
- `fix(prisma): correct the full-text exclusion label`

### Task closeout reminders

A task is ready for closeout approval only after every requirement passes B3
and the verified revision is committed. If it is incomplete, give a progress
or blocker update with the next steps to completion. While a verified task
still awaits a decision, repeat the reminder at the next check-in and before
starting an unrelated repository task. List any other completed tasks still awaiting a decision by commit.
Pause new changes until the user explicitly approves, requests revision,
declines or defers those tasks.

- **Approved:** Follow B6 through verification and cleanup in the same task.
- **Deferred:** Record the branch, exact commit, and decision needed in the
  handoff. Keep the branch. Remove its worktree only after checking that it is
  clean and contains no required local-only files, including ignored files.
  Retain the worktree if the user asks to keep it or local work requires it,
  and report the reason. Recreate it from the recorded commit when resumed.
- **Declined:** Preserve unmerged work until the user explicitly authorizes
  disposal. Check the exact branch tip and worktree contents before removing
  either. Include the outcome in the final branch/worktree inventory.

## English and Vietnamese manuscript deliverables

For HK261, English is the sole source for manuscript drafting, scientific and
editorial revisions, and submission. Make manuscript improvements in English.
The Vietnamese PDF is a reading copy for the author, translated from the
approved English version. Refresh it when the author requests an updated
translation. Use the approved English as the source of any correction and
check the translation for fidelity to its terminology, figures, citations,
claims, and disclosures.

For other academic papers drafted or revised in this repository, deliver two
separate, complete versions, one in English and one in Vietnamese. Keep the
English entry point as `main.tex` and `main.pdf`, and use `main_vi.tex` and
`main_vi.pdf` for the Vietnamese version. Build and check both PDFs for each
revision.

Keep the two versions aligned on methods, claims, numerical results, citations,
and disclosures. Translate reader-facing text, including headings, figure and
table captions, and labels where applicable. Preserve bibliographic metadata
and any locked evidence or counts across both versions.

## Data file presentation and storage

Apply these rules to every data file created or revised in this repository.

- Make human-facing data easy to scan. Use descriptive titles and column
  headers, show units where applicable, and use consistent number and date
  formats. For spreadsheets, check column widths, freeze headers, and add
  filters where they help readers navigate.
- Preserve raw inputs and machine-readable schemas. When raw data needs
  explanation, document its fields or provide a readable view alongside it.
- Store data, quantitative summaries, and supporting evidence in the
  corresponding project directory. Follow its existing layout for raw inputs,
  processed data, and deliverable exports. Use descriptive, consistent file
  names and include a date or version when it distinguishes retained releases.
- List each dataset in the nearest project README or existing catalog with its
  purpose, source, repository-relative path, and current version when applicable.
  Update the entry when a file moves and verify that the link resolves before
  handoff.

## Code-first and durable evidence

Search before coding:
`python3 .codex/hooks/automation_registry.py search "<task keywords>"`.
Prefer a verified existing tool, then a small deterministic tested script, then
manual work only for unsafe, judgment-heavy or uneconomical automation. Do not
overengineer. Record the final decision in `automation/decision_log.jsonl`,
register reused/new code in `artifact_catalog.json`, and run
`python3 .codex/hooks/automation_registry.py validate` before commit. Logs are
append-only; supersede a decision instead of rewriting it.

## Current state and history

`MUST_READ_AI_AGENT/current_state.json` is the only current-state source. Update
it at phase setup, batch acceptance/rejection and phase completion, and append
a matching event to `events.jsonl`. Keep the active decision ID consistent.
Save each Gemini.app bridge receipt with its batch review. Validate with
`python3 .codex/hooks/project_state.py validate`; render with `... show`.
`CURRENT_HANDOFF.md` and `corpus_expansion/current_tasks.md` are compatibility
pointers, not independent state. Git, events and decisions preserve history.

Use RFC 3339 seconds with a known timezone, normally `+07:00`. Record
`started_at`, `updated_at`, and `completed_at` for completed/rejected work. Do
not invent historical times. The latest event must match the current task and
state `updated_at`.

## Ownership and A2A

Codex owns writing/editing, project files, acceptance, Git and final text.
Gemini through the approved Gemini.app bridge or legacy router owns read-only
research, discovery, extraction, verification, classification and structured
synthesis. Each brief must contain TASK, REQUIRED WORK, REQUIRED OUTPUT,
ACCEPTANCE CRITERIA and BOUNDARIES with numeric/binary checks. Codex must issue
a criterion-by-criterion PASS/FAIL review; use research only when every
mandatory criterion passes.
Use the mandatory no-fabrication clause and independent source verification
in HK261's `MUST_READ_AI_AGENT/04_A2A_DELEGATION.md`.
For Gemini.app, commit the brief first and authorize only the next batch in
canonical state. Use the checkpoint fields in the delegation rules.

## HK261 manuscript hard gate

1. Use direct authorial prose for documented work. Keep internal audit wording
   and file locators in the evidence record. Require confirmed author approval
   in submission mode and preserve an accurate pending declaration in drafts.
2. Report the executed search dates required by PRISMA. Keep dates of internal
   review operations in S4 rather than the manuscript narrative.
3. Inspect the compiled PDF for math symbols, table labels, footnotes and
   wrapped citation years. Check the DOI targets against BibTeX.
4. Guard Matplotlib exports against label clipping. Inspect the actual
   rendered PDF for all affected figures, including TikZ Figure 5.
5. After every manuscript edit, build the PDF and run
   `bash scripts/lint_manuscript.sh manuscript/ieee_journal/main.pdf` from HK261.
   Require exit 0 and `ALL LINT GATES PASSED` before marking the edit complete.
   Use `--submission` for release and follow the
   [manuscript rules](Slide%20PPNCKH/Bai_tap_ve_nha/systematic_review_prisma/MUST_READ_AI_AGENT/MANUSCRIPT_EDITING_RULES.md)
   for evidence and rendering checks.

## Skills and hooks

The advisory router selects at most one primary and two non-overlapping support
skills; an explicitly named installed skill wins. Read every selected
`SKILL.md` completely. Do not co-load equivalent pipelines. Lawful retrieval
priority is `paper-lookup` -> `lawful-paper-pdf-retriever` ->
`nature-downloader`; never auto-select unauthorized retrieval.

Hooks are guardrails, not a security boundary. Live activation remains
unverified, so manually enforce this contract. Hook details and tiered test
commands live in `.codex/hooks/README.md`.
