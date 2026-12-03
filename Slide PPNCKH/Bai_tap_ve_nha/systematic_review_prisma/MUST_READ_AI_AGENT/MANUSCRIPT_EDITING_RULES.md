# Academic manuscript writing and editing rules

Use these rules for every HK261 manuscript edit. The approved evidence, PRISMA
2020, author decisions and existing project gates govern all changes. The
authors retain responsibility for research decisions and approval.

## 1. Authorial voice and evidence

- Use direct scientific prose for documented actions. Replace audit narration
  such as “R1 reported that two reviewers assessed the reports” with “Two
  reviewers independently assessed all 136 full texts” only where supported.
  Preserve which reviewer performed each action and who supplied an attestation
  in the evidence record. The authors state the procedure, evidence and limits
  in the paper and reader-facing evidence. Remove outside-reviewer narration
  such as “according to R2” or “as a reviewer, I recommend” from those texts.
- State archival limitations directly in *Threats to validity*. For example,
  “File metadata alone cannot verify that both workbooks were locked before the
  first comparison.” Preserve field-level duplicate extraction limits.
- State that reviewers did not contact study authors only when documented.
  Apply a PDF-only condition only to the reviewer for whom it is documented.

## 2. Internal artifacts and submission declarations

- Keep spreadsheet cells, local paths, project-only filenames, workflow notes
  and unnecessary correspondence out of manuscript prose, acknowledgments and
  reader-facing supplementary notes. Preserve precise locators in approved
  evidence ledgers and audit tables.
- Use authors and the original LaTeX citation in narrative prose. For example,
  write “Kasianchuk and Lastivka [4]” in place of visible “R0121”. Preserve
  citation keys. Report IDs may remain in adjudication tables and traceability
  supplements.
- Keep correspondence details in the title-page author information or
  authorized data-availability correspondence line.
- Keep AI's role in preparing this review in **Use of Generative AI**. Write
  and verify the disclosure against the actual workflow. AI cannot be an author
  or speak for a reviewer. Scholarly statements about AI in included studies
  belong with the evidence and citations. Preserve original reviewer records
  and verifiable provenance. Do not convert machine suggestions into reviewer
  judgments or replace the name of the actual person who performed an action.
- Keep explicit pending approval in working copies. For submission, flag
  pending declarations and placeholders (TBD, TODO) and resolve them before
  release. Change approval wording only after author confirmation.

## 3. Abstract

- Use at most 250 words, or the stricter limit required by the confirmed venue.
  Count after every edit and check the compiled abstract. Set the limit using
  --max-words when needed.
- Define abbreviations on first use. Avoid R1, R2, RoB, S2, S4 and other
  internal shorthand. Prefer corpus-level findings over isolated study
  metrics. Check punctuation after math and counts.
- Check against Methods, Results and *Threats to validity*. Report agreement
  from archived forms with its actual provenance and limitations.

### Abbreviations and source labels

- Define necessary abbreviations at first visible use. Use the published name
  followed by its abbreviation. Introduce the research-question labels as a
  range. Give each reviewer’s full name next to R1 or R2 at first mention.
  Treat the Abstract and main text as independent reading scopes.
- Read headings before the paragraphs they introduce. Follow the literal TeX
  input order in source, then verify actual reading order in the compiled PDF.
  Give a table or figure its own caption or legend for field-specific terms,
  including visible TikZ labels. A marked table continuation may refer to
  its own table’s earlier legend. Another table cannot supply that legend.
- Keep units, established scientific notation, citation/evidence locators and
  product/model names as written. Preserve study and comparator labels and give
  a short contextual descriptor or the source’s own expansion. Do not guess
  an expansion. Use S2 for exclusion-code definitions. Ignore reference titles,
  DOI and URL targets, and internal TeX commands when identifying first use.
- The lint registry covers managed terms. Inspect new or unregistered terms,
  graphics without literal labels and actual float placement in the PDF.

## 4. PRISMA, counts and agreement

- Use the approved S2 register, PRISMA reconciliation and analysis ledgers as
  sources for counts. Keep S2 and 48/88/0 frozen absent a separate authorized
  reconciliation. Inspect all dependent summaries after an authorized change:
  Abstract, flow and reason codes, Methods, Results, sensitivity analyses,
  figures, tables, checklist and supplements.
- Compare definitions and ID sets before interpreting unequal counts. For
  continuity, Figure 4(d) classifies evidence and the risk-of-bias domain
  assesses claims. The current groups of 27 and 26 overlap in 23 studies.
  Explain their different criteria without forcing counts to match.
- Report agreement on archived forms descriptively. Reserve locked
  pre-comparison reliability wording for verifiable pre-comparison decision
  pairs with timestamp evidence. Preserve dates, denominators and deferrals.
- Maintain one declared synthesis population. Keep eligible reports identified
  outside the locked search distinct from inclusions in that search. Use the
  existing reconciliation tests and report-level joins for affected analyses.

## 5. LaTeX, tables and references

- Use math mode and commands for symbols and variables in English pdfLaTeX,
  such as $\kappa$ and $A_{\mathrm{inf}}$. Keep sentence periods and commas
  outside math. Inspect rendered glyphs.
- Use compound modifiers such as UAV-based, full-text, real-time, ground-based,
  event-driven, air-edge-cloud, Mid-Air-driven and profile-driven. Check
  dropped letters, displaced hyphens and plural acronyms such as UAVs.
- Bind citations and years where necessary. Match footnote markers to rows,
  inspect question marks, ticks and triangles, and leave room between numeric
  columns. Check the PDF before treating extraction artifacts as print errors.
- Check the source bibliography and PDF link targets. A DOI must be ASCII,
  contain no whitespace and use the correct characters. Apply the target
  venue's bibliography style. If a DOI is unavailable, use a verified
  publication URL when appropriate. Report evidence limits when documented.

## 6. Figures, tables and rendered PDF

- For Matplotlib, use `bbox_inches='tight'` with `pad_inches` of at least 0.06.
  An explicit `subplots_adjust(left=0.28)` or wider on the same figure directly
  before saving is also accepted for horizontal plots. Inspect the exported
  labels in the PDF. Adjust bounds in TikZ or LaTeX for figures made there.
- Use patterns or other distinguishable encodings alongside color where needed
  for grayscale and accessibility. Keep floats near their first callout where
  feasible without impairing layout.
- Inspect affected pages and spot-check the Abstract, PRISMA flow, appraisal
  figure, Tables I–VIII and References for clipping, overlap, missing glyphs
  and page spillover. Recheck checklist and supplement locators if pages move.

## 7. Completion and status

1. Separate scientific and count changes from copyediting whenever practical.
   Inspect the diff for changes outside the brief and reintroduced defects.
2. Run `bash scripts/lint_manuscript.sh` from the HK261 directory.
   The default target is `manuscript/ieee_journal/main.tex`. The linter scans
   literal TeX and BibTeX inputs and checks S2 against the PRISMA ledger,
   including 48/88/0, flow arithmetic, the Partial status of items 9 and 19,
   and local checklist links and Markdown headings. Editorial notes flag
   selected terminology, unit spacing and filler phrases for human review.
   Abbreviation errors flag undefined managed terms at first use in each of
   the Abstract and body, and missing local definitions in figures or tables. Use `--entry PATH`
   for a different English LaTeX source and `--prisma-root PATH` to include
   the HK261 evidence checks with that source. Use `--max-words N` for the
   venue limit and `--submission` to require confirmed author approval.
   Default editorial checks cover reviewer narration, AI workflow outside the
   acknowledgment, AI in the byline, and known text regressions. For the
   standard entry point they also inspect source supplements and the
   S1–S4 ZIP. Use `--evidence-zip PATH` for another package. Diagnostics
   identify the file and line or the worksheet and cell. ZIP scanning covers
   TeX, Markdown, plain text, CSV, JSON, PSV and readable XLSX cell strings.
   Review images, scanned pages, and authored PDF content that has no source
   in the package separately. The checker reports patterns for review and
   leaves evidence intact.
   Use `--hcmut` for the HCMUT writing profile. It checks a title below 20
   words, keywords, an abstract of at least 150 words and cited BibTeX keys.
   The existing HK261 abstract ceiling is 250 by default. Title acronyms,
   possible absence of a numerical result and unused bibliography keys
   are notes. Add `--submission` to check the HCMUT/VNU-HCM affiliation and
   author email domain. Verify actual eligibility, roles, applicable funding,
   venue and the submission requirements in the author record.
3. Build the English PDF and run the hard gate from the HK261 directory:

   ```sh
   bash scripts/lint_manuscript.sh manuscript/ieee_journal/main.pdf
   bash scripts/lint_manuscript.sh --submission manuscript/ieee_journal/main.pdf
   ```

   The first command checks the draft. The second is for release and requires
   documented author approval. The hard gate rejects internal audit wording,
   internal work dates, known table and symbol errors, and Cyrillic homoglyphs.
   It preserves the PRISMA search window, database search date and documented
   backward search on 30 November 2026. Keep internal task dates in S4.
   Preserve the locked **Use of Generative AI** text and evidence provenance.

   Use `HK261_PYTHON` to select an existing Python environment with pypdf.
   The linter checks the referenced bibliography against PDF link targets.
   It checks compiled text at κ, Tables II, VI and VIII, and Figure 5. Python
   scripts next to the entry point and under its `scripts/` are scanned. Pass
   `--figure-script PATH` for each generator outside those directories.
   Inspect the actual PDF and run reconciliation tests as applicable.

   Exit 0 prints `ALL LINT GATES PASSED`. Exit 1 reports findings. Exit 2
   reports missing inputs or an execution failure. Resolve findings against
   the evidence, rebuild and rerun before declaring completion.
4. Report lint, build, visual inspection and PRISMA results separately as
   PASS, FAIL or BLOCKED. Resolve findings within the authorized edit and
   follow the existing approval workflow.

5. For a confirmed editorial fault, update the existing
   [regression register](REVIEW_REGRESSION_REGISTER.md) with the case ID,
   location, cause, and check that would catch it again. Add a failing
   example and a neighboring valid example to the linter tests when the
   distinction is detectable in source. Give context-dependent checks an
   explicit human verification step and record it in the same register.
