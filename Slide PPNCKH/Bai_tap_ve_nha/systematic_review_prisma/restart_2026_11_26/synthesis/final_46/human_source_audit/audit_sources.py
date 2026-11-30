"""Recheck HK261 evidence with local PDFs and regenerate non-author audit files."""
import argparse
import csv
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from functools import lru_cache
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import unicodedata
from zipfile import ZipFile

import pymupdf

HERE = Path(__file__).resolve().parent
FINAL = HERE.parent
PROJECT = FINAL.parents[2]
MANUSCRIPT = PROJECT / "manuscript/ieee_journal"
SOURCE = PROJECT / "manuscript/sn_computer_science"

NUMBER = re.compile(r"(?<![A-Za-z\d.])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?!\d|\.\d)")
LOCATION = re.compile(r"\bp(?:p|age)?\.?\s+(\d+)(?:\s*[-–—]\s*(\d+))?", re.I)
FIELDS = ("t2_topology", "t2_workload", "t2_partition", "t2_decisions_objective_solver",
          "t3_platform_modality", "t3_network_event_response")
MECHANISM = ("layer", "spatial", "branch", "adaptive", "request")
MODALITY = ("analytical", "sim", "trace", "bench", "flight")
RETAINED = {"matched", "descriptive"}


def rows(path, delimiter=","):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def keyed(records, key):
    result = {row[key]: row for row in records}
    if len(result) != len(records):
        raise ValueError(f"Duplicate {key}")
    return result


@lru_cache
def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache
def read_pdf(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected original PDF digest for {path.name}")
    with pymupdf.open(path) as doc:
        return tuple((page.get_text(), page.get_text(sort=True)) for page in doc)


def normalized(text):
    text = unicodedata.normalize("NFKC", text).casefold().replace("\u00ad", "")
    return " ".join(re.sub(r"-\s*\n\s*(?=\w)", "", text).split())


def literals(text):
    return [token.replace(",", "") for token in NUMBER.findall(text)]


def loc_pages(text):
    locators = LOCATION.findall(re.sub(r"\(printed[^)]*\)", "", text, flags=re.I))
    return sorted({page for start, end in locators
                   for page in range(int(start), int(end or start) + 1)})


def outcome_rows(pdf_project, source_outcomes, prior):
    results = []
    for row in source_outcomes:
        path = pdf_project / row["source_pdf"]
        pages = read_pdf(path, row["pdf_sha256"])
        page = int(row["pdf_page"])
        if not 1 <= page <= len(pages):
            raise ValueError(f"Out-of-range PDF page for {row['outcome_id']}")
        target = row["outcome_id"]
        values = literals(row["reported_value"])
        raw, sorted_text = pages[page - 1]
        page_values = set(literals(raw)) | set(literals(sorted_text))
        missing = [value for value in values if value not in page_values]
        comparator_values = set(literals(row["comparator"]))
        excerpt = row["source_excerpt_or_transcription"]
        if excerpt and any(normalized(excerpt) in normalized(text) for text in (raw, sorted_text)):
            assessment = "STORED_EXCERPT_FOUND"
        elif values and not missing:
            assessment = "REPORTED_DIGITS_FOUND"
        else:
            assessment = "RENDER_OR_RECHECK"
        results.append(dict(
            **{key: value for key, value in row.items() if not key.startswith("human_")},
            checked_pdf_page=page, codex_selectable_text_status=assessment,
            missing_reported_literals=" / ".join(dict.fromkeys(missing)),
            comparator_literals_for_review=" / ".join(sorted(comparator_values - page_values)),
            prior_locator_check=prior[target]["automated_check"],
        ))
    return results


def coded_rows(pdf_project, index, coding, study_map, characteristics):
    results = []
    for report, row in coding.items():
        source = study_map[report]
        pdf = Path(index[report]["original_pdf"])
        digest = index[report]["original_pdf_sha256"]
        pages = read_pdf(pdf_project / pdf, digest)
        if (source["original_pdf"], source["original_pdf_sha256"]) != (pdf.as_posix(), digest):
            raise ValueError(f"Source map disagrees with the included-study index for {report}")
        source_file = PROJECT / index[report]["extraction_source"]
        accepted_report = keyed(read_json(source_file)["reports"], "report_id")[report]
        accepted_fields = accepted_report["fields"]
        by_key = keyed([item for items in accepted_fields.values() if isinstance(items, list)
                        for item in items], "key")
        for field in FIELDS:
            locator = source[field]
            references = loc_pages(locator)
            if any(page > len(pages) or page < 1 for page in references):
                raise ValueError(f"Out-of-range classification locator for {report} / {field}")
            keys = list(dict.fromkeys(re.findall(r"\b[a-z][a-z_]+:\d+\b", locator)))
            evidence = []
            for key in keys:
                item = by_key.get(key) or accepted_fields.get(key.split(":")[0])
                if not item:
                    continue
                excerpt = item.get("excerpt") or item.get("quote") or ""
                if not isinstance(excerpt, str) or not excerpt.strip() or not isinstance(item.get("page"), int):
                    continue
                item_page = item["page"]
                if 1 <= item_page <= len(pages) and any(
                    normalized(excerpt) in normalized(text) for text in pages[item_page - 1]
                ):
                    evidence.append(f"{key} (p. {item_page}): {excerpt}")
            labels = {
                "t2_topology": ("topology",), "t2_workload": ("family", "workload"),
                "t2_partition": ("unit", "partition"),
                "t2_decisions_objective_solver": ("decisions", "objective", "optimizer", "solver"),
                "t3_platform_modality": ("evaluation", "platform"),
                "t3_network_event_response": ("channel_mobility", "resilience", "disruption", "action"),
            }[field]
            results.append(dict(
                report_id=report, study_id=index[report]["study_id"], doi=characteristics[report]["doi"],
                source_pdf=pdf.as_posix(), pdf_sha256=digest, coding_field=field,
                coded_values=" | ".join(f"{label}={row[label]}" for label in labels),
                physical_pdf_pages=" / ".join(map(str, references)), locator=locator,
                source_passage_status=("STORED_EXCERPT_FOUND" if evidence else
                                       "PAGE_LOCATOR_ONLY" if references else "RECHECK_LOCATOR"),
                matching_extraction_excerpts=" | ".join(evidence),
            ))
    return results


def table_numbers(path):
    table = []
    for line in path.read_text().splitlines():
        delimiter = line.find(r"\\")
        if delimiter >= 0 and " & " in line:
            cells = [cell.strip() for cell in line[:delimiter].split(" & ")]
            if all(re.fullmatch(r"\d+(?:\.\d+)?", cell) for cell in cells[1:]):
                table.append([Decimal(cell) for cell in cells[1:]])
    return table


def latex_study_ids(path):
    return re.findall(r"^\\cite\{(R\d{4})\}", path.read_text(), flags=re.M)


def s4_source_yield(included, supplement_text):
    restart = PROJECT / "restart_2026_11_26"
    raw = keyed(rows(restart / "records_normalized.csv"), "record_id")
    dedup = keyed(rows(restart / "dedup_map.csv"), "record_id")
    if raw.keys() != dedup.keys():
        raise ValueError("Raw search IDs and deduplication map differ")
    source_names = {"IEEE": "IEEE Xplore", "SCOPUS": "Scopus",
                    "ACM": "ACM Digital Library", "OPENALEX": "OpenAlex"}
    source_pairs = [(source_names.get(row["source"], row["source"]), dedup[key]["screening_id"])
                    for key, row in raw.items()]
    unique = Counter(report for _, report in set(source_pairs))
    expected = {}
    for source in source_names.values():
        linked = {report for name, report in source_pairs if name == source}
        in_source = linked & included
        expected[source] = [sum(name == source for name, _ in source_pairs), len(linked), len(in_source),
                            sum(unique[report] == 1 for report in in_source)]
    expected["Union"] = [len(raw), len(unique), len(included),
                         sum(unique[report] == 1 for report in included)]
    section = supplement_text.split("## Search yield by source", 1)[1].split("##", 1)[0]
    observed = {}
    for line in section.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 5 and all(cell.isdecimal() for cell in cells[1:]):
                observed[cells[0]] = [int(cell) for cell in cells[1:]]
    return expected, observed


def sensitivity_rows(included, coding, outcomes):
    expected = []
    for omitted in (set(), {"R0145"}, {"R0223"}, {"R0145", "R0223"}):
        kept = included - omitted
        retained = [row for row in outcomes if row["report_id"] in kept
                    and row["comparison_status"] in RETAINED]
        expected.append([len(kept), sum(coding[report]["unit"] == "request" for report in kept),
                         len({row["report_id"] for row in retained}), len(retained),
                         sum(row["comparison_status"] == "matched" for row in retained)])
    observed = []
    for line in (SOURCE / "supplement_s3.md").read_text().splitlines():
        if line.startswith(("| Final corpus |", "| Omit ")):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 6 and all(cell.isdecimal() for cell in cells[1:]):
                observed.append([int(cell) for cell in cells[1:]])
    return expected, observed


def aggregate(index, coding, characteristics, outcomes, coverage):
    audit = []
    outcome_status = Counter(row["comparison_status"] for row in outcomes)
    by_report = Counter(row["report_id"] for row in outcomes if row["comparison_status"] in RETAINED)
    for report in index:
        if by_report[report] != int(coverage[report]["retained_numeric_rows"]):
            raise ValueError(f"Outcome count differs from the coverage ledger for {report}")
    modality_table = [[sum(row["unit"] == unit and row["evaluation"] == mode for row in coding.values())
                       for mode in MODALITY] for unit in MECHANISM]
    modality_table = [line + [sum(line)] for line in modality_table]
    coverage_table = []
    for unit in MECHANISM:
        records = [report for report, row in coding.items() if row["unit"] == unit]
        status = Counter(coverage[report]["exact_outcome_status"] for report in records)
        coverage_table.append([len(records), status["VERIFIED_EXACT"], status["PLOT_ONLY"],
                               len(records) - status["VERIFIED_EXACT"] - status["PLOT_ONLY"],
                               sum(by_report[report] for report in records)])
    ratings = rows(FINAL / "appraisal_table.csv")
    appraisal = []
    for domain in (f"D{i:02}" for i in range(1, 11)):
        counts = Counter(row[domain] for row in ratings)
        yes = counts["YES"]
        appraisal.append([yes, counts["PARTIAL"], counts["NOT_REPORTED"], counts["NO"],
                          (Decimal(100 * yes) / len(ratings)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)])
    for name, table, total in [
        ("editorial_mechanism_setting.tex", modality_table, True),
        ("editorial_outcome_coverage.tex", coverage_table, True),
        ("technical_appraisal.tex", appraisal, False),
    ]:
        if total:
            table.append([sum(column) for column in zip(*table)])
        for folder in (MANUSCRIPT, MANUSCRIPT / "vi"):
            actual = table_numbers(folder / name)
            audit.append({"file": (folder / name).relative_to(PROJECT).as_posix(),
                          "check": "numeric cells and totals", "rows": len(table),
                          "matches": actual == table,
                          "expected": [[str(value) for value in line] for line in table],
                          "observed": [[str(value) for value in line] for line in actual]})
    for name in ("technical_architecture.tex", "technical_evaluation.tex"):
        for folder in (MANUSCRIPT, MANUSCRIPT / "vi"):
            ids = latex_study_ids(folder / name)
            audit.append({"file": (folder / name).relative_to(PROJECT).as_posix(),
                          "check": "one row per included study", "rows": len(ids),
                          "matches": len(ids) == len(set(ids)) and set(ids) == index.keys()})
    macros = (MANUSCRIPT / "technical_macros.tex").read_text()
    for field in ("topology", "unit", "family", "optimizer", "evaluation", "resilience"):
        expected = dict(Counter(row[field] for row in coding.values()))
        observed = {label: int(value) for label, value in re.findall(
            rf"csname num{field}(\w+)\\endcsname\{{(\d+)\}}", macros
        )}
        audit.append({"file": "manuscript/ieee_journal/technical_macros.tex", "check": field,
                      "matches": expected == observed, "expected": expected, "observed": observed})
    bib_types = {key: kind.lower() for kind, key in re.findall(
        r"@(\w+)\{\s*(R\d{4})\s*,", (MANUSCRIPT / "references.bib").read_text())}
    by_year = Counter((characteristics[report]["citation_year"],
                       "Journal" if bib_types[report] == "article" else "Conference") for report in index)
    year_macros = {(year, venue): int(value) for venue, year, value in
                   re.findall(r"csname year(Journal|Conference)(\d+)\\endcsname\{(\d+)\}", macros)}
    audit.append({"file": "manuscript/ieee_journal/technical_macros.tex", "check": "year and venue",
                  "matches": all(by_year[key] == value for key, value in year_macros.items())
                  and all(key in year_macros for key in by_year),
                  "expected": {f"{year} {venue}": by_year[year, venue] for year, venue in year_macros}})
    cross_tab = [[sum(row["unit"] == unit and row["topology"] == topology
                      for row in coding.values()) for topology in ("peer", "cluster", "tier")]
                 for unit in MECHANISM]
    cross_tab = [line + [sum(line)] for line in cross_tab]
    cross_tab.append([sum(column) for column in zip(*cross_tab)])
    s4 = (MANUSCRIPT / "supplement_s4.md").read_text()
    s4_section = s4.split("## Topology by partition or dispatch unit", 1)[1].split("##", 1)[0]
    actual = []
    for line in s4_section.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 5 and all(cell.isdecimal() for cell in cells[1:]):
                actual.append([int(cell) for cell in cells[1:]])
    audit.append({"file": "manuscript/ieee_journal/supplement_s4.md", "check": "topology by unit",
                  "matches": cross_tab == actual, "expected": cross_tab, "observed": actual})
    for filename, estimator, comparison in (
        ("manuscript/ieee_journal/supplement_s4.md", s4_source_yield(set(index), s4), "search yield"),
        ("manuscript/sn_computer_science/supplement_s3.md",
         sensitivity_rows(set(index), coding, outcomes), "scope sensitivity"),
    ):
        expected, observed = estimator
        audit.append({"file": filename, "check": comparison, "matches": expected == observed,
                      "expected": expected, "observed": observed})
    return {
        "included_studies": len(index), "retained_outcomes": sum(by_report.values()),
        "studies_with_retained_outcomes": len(by_report),
        "matched_outcome_studies": len({row["report_id"] for row in outcomes if row["comparison_status"] == "matched"}),
        "outcome_statuses": dict(outcome_status),
        "retained_outcome_domains": dict(Counter(row["domain"] for row in outcomes
                                                if row["comparison_status"] in RETAINED)),
        "coverage_statuses": dict(Counter(row["exact_outcome_status"] for row in coverage.values())),
        "reporting_checks": audit,
    }


def write_output(path, records, check):
    if check:
        with path.open(encoding="utf-8", newline="") as stream:
            if stream.read() != records:
                raise ValueError(f"Generated evidence drift: {path.name}")
        return
    with path.open("w", encoding="utf-8", newline="") as stream:
        stream.write(records)


def csv_output(path, records, check):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    write_output(path, stream.getvalue(), check)


def archive_checks():
    root = "HK261_IEEE_S1-S4/"
    with ZipFile(MANUSCRIPT / "HK261_IEEE_S1-S4.zip") as archive:
        manifest = archive.read(root + "SHA256SUMS").decode().splitlines()
        changed = []
        exact = 0
        for line in manifest:
            digest, name = line.split(maxsplit=1)
            name = name.removeprefix("./")
            packaged = archive.read(root + name)
            if sha256(packaged).hexdigest() != digest:
                raise ValueError(f"Invalid S1–S4 archive checksum for {name}")
            if name in {"README.md", "PROJECT_ONLY_LINKS.md"}:
                continue
            original = PROJECT / name
            if original.exists():
                if packaged == original.read_bytes():
                    exact += 1
                else:
                    changed.append(name)
    return {"internal_sha256_entries": len(manifest), "repo_mapped_identical": exact,
            "repo_mapped_different": sorted(changed)}


def check_review_rows(retained, all_keys):
    illustrations = rows(HERE / "table_vi_9_contrasts.csv")
    contrast_ledger = {(row["report_id"], row["key"]) for row in rows(FINAL / "contrast_evidence.csv")}
    illustrated_ids = [row["report_id"] for row in illustrations]
    for row in illustrations:
        if any((row["report_id"], key) not in contrast_ledger for key in row["s4_contrast_key"].split(" / ")):
            raise ValueError(f"Unknown S4 contrast key for {row['report_id']}")
        if any(key not in all_keys or all_keys[key]["report_id"] != row["report_id"]
               for key in row["rq5_outcome_key"].split(" / ")):
            raise ValueError(f"Unknown RQ5 ledger entry for {row['report_id']}")
    for name in ("main.tex", "main_vi.tex"):
        source = (MANUSCRIPT / name).read_text().split(r"\label{tab:outcomes}", 1)[1]
        table = source.split(r"\end{table*}", 1)[0]
        if illustrated_ids != re.findall(r"\\cite\{(R\d{4})\}", table):
            raise ValueError(f"Table VI illustration order differs in {name}")
    pdf_pages = {}
    for name in ("main.pdf", "main_vi.pdf"):
        with pymupdf.open(MANUSCRIPT / name) as pdf:
            pdf_pages[name] = len(pdf)
            display = re.sub(r"\s+", "", pdf[13].get_text(sort=True)).replace("∼", "~")
            for row in illustrations:
                if any(re.sub(r"\s+", "", value) not in display for value in row["printed_values"].split(" / ")):
                    raise ValueError(f"Table VI contrast literals not located in {name}: {row['report_id']}")
    targeted = keyed(rows(HERE / "targeted_pdf_readings.csv"), "outcome_id")
    if not targeted.keys() <= all_keys.keys():
        raise ValueError("Targeted source reading contains an unexpected outcome ID")
    return {"ieee_pdf_page_counts": pdf_pages, "table_vi_illustrations": len(illustrations), "table_vi_source_reports": len(set(illustrated_ids)),
            "targeted_source_readings_retained": len(targeted.keys() & retained.keys()),
            "targeted_source_readings_other": len(targeted.keys() - retained.keys())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf_project", type=Path, help="HK261 project directory containing the original full texts")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    index = keyed(rows(FINAL / "synthesis_input_index.csv"), "report_id")
    coding = keyed(rows(SOURCE / "technical_coding.psv", "|"), "id")
    study_map = keyed(rows(SOURCE / "s4_study_row_sources.csv"), "report_id")
    characteristics = keyed(rows(FINAL / "study_characteristics.csv"), "report_id")
    coverage = keyed(rows(FINAL / "report_coverage.csv"), "report_id")
    prisma = read_json(PROJECT / "restart_2026_11_26/prisma/prisma_counts.json")
    included = set(prisma["report_ids_by_fulltext_decision"]["INCLUDE"])
    if not (len(index) == 46 and index.keys() == coding.keys() == study_map.keys()
            == characteristics.keys() == coverage.keys() == included):
        raise ValueError("Included study ID mismatch")
    outcomes = rows(FINAL / "outcomes.csv")
    all_keys = keyed(outcomes, "outcome_id")
    retained = [row for row in outcomes if row["comparison_status"] in RETAINED]
    worksheet = rows(FINAL / "HK261_doi_chieu_PDF_RQ5_97.csv")
    if len(retained) != 97 or keyed(retained, "outcome_id") != keyed(
        [{key: value for key, value in row.items() if not key.startswith("human_")} for row in worksheet],
        "outcome_id",
    ):
        raise ValueError("RQ5 outcome worksheet does not match 97 retained ledger rows")
    prior = keyed([row for row in rows(PROJECT / "restart_2026_11_26/integrity/dual_ai_full_136"
                                     / "extraction_locator_audit.csv") if row["kind"] == "outcome"], "item")
    if prior.keys() != all_keys.keys():
        raise ValueError("Prior audit item IDs differ from current outcome ledger")
    classified = coded_rows(args.pdf_project, index, coding, study_map, characteristics)
    scanned = outcome_rows(args.pdf_project, retained, prior)
    data = aggregate(index, coding, characteristics, outcomes, coverage)
    data["prisma"] = {key: prisma["counts"][key] for key in (
        "reports_assessed", "included_reports", "reports_excluded", "reports_awaiting_classification")}
    data["source_readings"] = check_review_rows(keyed(retained, "outcome_id"), all_keys)
    data["supplement_archive"] = archive_checks()
    if not all(row["matches"] for row in data["reporting_checks"]):
        print("At least one aggregate differs from the published files. See recomputed_aggregates.json.")
    data["pymupdf"] = pymupdf.VersionBind
    data["rq5_selectable_text_statuses"] = dict(Counter(row["codex_selectable_text_status"] for row in scanned))
    data["classification_passage_statuses"] = dict(Counter(row["source_passage_status"] for row in classified))
    data["unique_source_pdfs_opened"] = read_pdf.cache_info().misses
    csv_output(HERE / "rq5_97_source_checks.csv", scanned, args.check)
    csv_output(HERE / "classification_46_source_checks.csv", classified, args.check)
    write_output(HERE / "recomputed_aggregates.json", json.dumps(data, indent=2, sort_keys=True) + "\n", args.check)
    print(json.dumps({key: value for key, value in data.items() if key != "reporting_checks"}, sort_keys=True))
    print(f"Reporting comparisons matched: {sum(row['matches'] for row in data['reporting_checks'])}"
          f"/{len(data['reporting_checks'])}")


if __name__ == "__main__":
    main()
