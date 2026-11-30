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

Before each new task, publish exactly:

```text
TASK: one concrete task
OWNER: CODEX_WRITING or GEMINI_RESEARCH
OWNED_PATHS: explicit paths
BINARY_ACCEPTANCE: countable or binary checks
PRE_TASK_GIT_STATUS: branch, staged/modified/untracked counts, preceding commit
CODE_FIRST_DECISION: REUSE_EXISTING | WRITE_SCRIPT | MANUAL -- one sentence
```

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
3. **B3 — Make and commit the change.** Edit only the agreed scope, stage
   explicit paths, audit the diff for leftovers and secrets, and run relevant
   checks. Use descriptive commit subjects that state the action and affected
   area. Add a commit body when needed to explain the reason or provenance.
   For Gemini.app phases, keep setup and batch checkpoints on the phase branch.
4. **B4 — Request approval.** Show the user the branch, commit ID, change
   summary, and verification results. Wait for explicit approval of that
   revision before merging into main.
5. **B5 — Revise when requested.** Return to B3 on the same branch and worktree.
   Commit the revisions with a descriptive message, then repeat B4. Approval
   applies to the revision shown to the user.
6. **B6 — Audit, integrate, and clean up after approval.** Review every changed
   file and check both worktrees. Remove only confirmed task leftovers. Commit
   cleanup and rerun affected checks. If cleanup or integration preparation
   changes the approved deliverables, repeat B4. Use a fast-forward-only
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

### Task closeout reminders

When a task's changes are committed and verified, end the handoff by asking the
user to approve the exact commit for closeout. Include the branch and the
verification results. While a completed task still awaits a decision, repeat
the reminder at the next check-in and before starting an unrelated repository
task. List any other completed tasks still awaiting a decision by commit.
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

For every academic paper drafted or revised in this repository, deliver two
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

## Skills and hooks

The advisory router selects at most one primary and two non-overlapping support
skills; an explicitly named installed skill wins. Read every selected
`SKILL.md` completely. Do not co-load equivalent pipelines. Lawful retrieval
priority is `paper-lookup` -> `lawful-paper-pdf-retriever` ->
`nature-downloader`; never auto-select unauthorized retrieval.

Hooks are guardrails, not a security boundary. Live activation remains
unverified, so manually enforce this contract. Hook details and tiered test
commands live in `.codex/hooks/README.md`.
