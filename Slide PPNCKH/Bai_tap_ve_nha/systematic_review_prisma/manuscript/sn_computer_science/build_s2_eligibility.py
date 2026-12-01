"""Build or check the S2 full-text decision register from accepted inputs."""

import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
RESTART = PROJECT / "restart_2026_11_26"
SCREEN = "restart_2026_11_26/fulltext_screening/fulltext_screening.csv"
SUPPLEMENTAL = "restart_2026_11_26/supplemental_screening/screening_decisions.csv"
QUEUE = "restart_2026_11_26/unique_record_queue.csv"
STUDIES = "restart_2026_11_26/synthesis/final_46/study_characteristics.csv"
RECHECK = "restart_2026_11_26/supplemental_screening/prior_awaiting_recheck.json"
LOG = "manuscript/sn_computer_science/human_adjudication_log.csv"
EXCLUSIONS = "manuscript/sn_computer_science/supplement_fulltext_exclusions.csv"
REASON_UPDATES = "manuscript/sn_computer_science/s2_author_reason_updates.csv"
OUT = HERE / "supplement_s2_eligibility.csv"
sys.path.insert(0, str(RESTART / "prisma"))
from reconcile import JOINT_DECISIONS, JOINT_MINUTES, JOINT_REVIEW, read_joint_decisions


def read_csv(path, key):
    with (PROJECT / path).open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    result = {row[key]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate {key} in {path}")
    return result


def build():
    counts = json.loads((RESTART / "prisma/prisma_counts.json").read_text())
    ids = counts["report_ids_by_fulltext_decision"]
    included, excluded = set(ids["INCLUDE"]), set(ids["EXCLUDE"])
    log = read_csv(LOG, "Record_ID")
    studies = read_csv(STUDIES, "report_id")
    titles = read_csv(QUEUE, "screening_id")
    screening = read_csv(SCREEN, "screening_id")
    supplemental = read_csv(SUPPLEMENTAL, "id")
    exclusions = read_csv(EXCLUSIONS, "screening_id")
    reason_updates = read_csv(REASON_UPDATES, "report_id")
    joint_decisions = read_joint_decisions(PROJECT)
    rechecks = {row["id"]: row for row in json.loads((PROJECT / RECHECK).read_text())["records"]}
    codes = {rid: code for code, records in counts["fulltext_exclusions_by_primary_reason"].items()
             for rid in records}
    if (len(included), len(excluded), len(log)) != (48, 88, 136) or (
        included & excluded or included | excluded != log.keys()
        or ids["AWAITING_CLASSIFICATION"] or not included - joint_decisions.keys() <= studies.keys()
        or codes.keys() != excluded
    ):
        raise ValueError("S2, S3 and PRISMA report IDs do not reconcile")

    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("report_id", "title", "final_disposition", "primary_exclusion_code",
                     "decision_basis", "source_locators", "source_record",
                     "original_pdf", "original_pdf_sha256",
                     "documented_item_level_author_decision_date"))
    for rid, row in sorted(log.items()):
        disposition = "INCLUDE" if rid in included else "EXCLUDE"
        code = codes.get(rid, "")
        author_date = row["Adjudicated_Date"]
        if rid in joint_decisions:
            update = joint_decisions[rid]
            if (disposition, code) != (update["final_disposition"], update["final_primary_code"]):
                raise ValueError(f"{rid}: R1/R2 decision differs from PRISMA")
            minutes = f'{JOINT_MINUTES}:{update["minutes_line"]}'
            reason = update["final_eligibility_basis"] or re.sub(
                r"</Volumes/JokerData/PhD/.*?/systematic_review_prisma/([^>]+)>",
                r"\1", update["minutes_rationale"],
            )
            locator = update["final_eligibility_locator"] or f"{minutes} (PDF page or section listed in the minutes)"
            source = f"{minutes}; {JOINT_DECISIONS} / report_id={rid}"
            author_date = update["author_closure_date"]
            if rid == "R0308":
                reason += (" E3 applies to the MobiSys proceedings paper (DOI 10.1145/3745756.3809186). "
                           "The archived local PDF and checksum identify the separate arXiv v1 copy.")
                source += (f"; {JOINT_REVIEW}/published_source_verification/R0308_mobisys_2026.pdf"
                           f"; {JOINT_REVIEW}/published_source_verification/README.md#r0308")
            elif rid in {"R0271", "R0238"}:
                source += f"; {JOINT_REVIEW}/published_source_verification/README.md#{rid.lower()}"
            elif rid == "R0302":
                reason += (" E3 applies to the published ACM report. "
                           "The archived local PDF and checksum identify the separate arXiv v1 copy.")
                locator = "ACM published PDF, physical pp. 8–9, 11 and 12–18."
                source += "; https://www.research-collection.ethz.ch/server/api/core/bitstreams/eec3ea53-b46d-4f76-8129-8306bb81add4/content"
            elif rid == "R0082":
                reason += (" The archived local PDF and checksum identify arXiv v1. "
                           "The cited IEEE proceedings copy is the included version.")
                locator = "IEEE proceedings PDF, physical pp. 1–3 and 5–6; §§II and IV."
                source += "; restart_2026_11_26/synthesis/final_46/r0082_publisher_crosscheck.json"
            if rid == "R0157":
                locator = "Physical pp. 4–6, §3.2 and Figs. 7–8."
            elif rid == "R0113":
                locator = "Physical pp. 7–9 and 12–13, including Table 4."
        elif rid in reason_updates:
            update = reason_updates[rid]
            if disposition != "EXCLUDE" or update["primary_reason"] != code:
                raise ValueError(f"{rid}: author reason update differs from the reconciled exclusion")
            reason, locator = update["decision_basis"], update["source_locators"]
            source = f'{REASON_UPDATES} / report_id={rid}; archived R1 screening workbook, row {update["r1_row"]}'
            author_date = update["author_date"]
        elif row["Final_Human_Decision"]:
            if (row["Final_Human_Decision"], row["Primary_Reason_Code"]) != (disposition, code):
                raise ValueError(f"{rid}: author entry differs from the reconciled decision")
            reason, locator = row["Adjudication_Notes"], row["PDF_Page_Evidence"]
            source = f"{LOG} / Record_ID={rid}"
        elif disposition == "EXCLUDE":
            ex = exclusions[rid]
            if ex["primary_reason_code"] != code:
                raise ValueError(f"{rid}: exclusion code differs from the accepted ledger")
            reason, locator = ex["decision_reason"], ex["decision_locators"]
            source = ex["decision_evidence"]
        else:
            study = studies[rid]
            reason = " ".join(study[field] for field in (
                "uav_architecture_role_and_topology", "partition_and_assignment",
                "evaluation_platform_simulator_hardware_and_traces",
            ))
            source = f'{STUDIES} / report_id={rid}; {study["accepted_extraction_source"]}'
            if rid in screening:
                locator = screening[rid]["decision_locators"]
                source += f"; {SCREEN} / screening_id={rid}"
            else:
                screening_row = supplemental[rid]
                locator = screening_row["principal_locators"]
                source += f'; {screening_row["decision_evidence"]}#id={rid}'
            if rid in rechecks:
                publisher = rechecks[rid]["publisher_evidence"]
                reason += f' E5: {publisher["field"]}, {publisher["display_value"]}.'
                source += f'; {RECHECK} / id={rid}; {publisher["source"]}'
        if not all((reason.strip(), locator.strip(), source, row["PDF_SHA256"],
                    (PROJECT / row["Source_PDF"]).is_file())):
            raise ValueError(f"{rid}: missing decision rationale or evidence")
        writer.writerow((rid, titles[rid]["title"], disposition, code, reason, locator, source,
                         row["Source_PDF"], row["PDF_SHA256"], author_date))

    if Counter(row["Final_Human_Decision"] for row in log.values()) != {
        "INCLUDE": 7, "EXCLUDE": 3, "": 126
    }:
        raise ValueError("The documented item-level author decision count changed")
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = build()
    if args.check:
        if OUT.read_text(encoding="utf-8") != content:
            raise SystemExit(f"{OUT.name} differs from accepted inputs")
    else:
        OUT.write_text(content, encoding="utf-8")
    print("S2: 136 unique reports, 48 included, 88 excluded, 0 awaiting.")


if __name__ == "__main__":
    main()
