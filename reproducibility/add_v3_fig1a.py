"""Append the corrected Figure 1a rows of Karim et al. medRxiv v3 to benchmarks.tsv.gz.

Input: Supplementary Table 4 of v3 (media-1.xlsx, posted 2026-10-20), downloaded from
https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.supplementary-material
Each v3 row takes its descriptive columns from the matching "Figure 1a" row (the authors'
repository supplement, which uses the same labels)
and its counts, relative success and confidence interval from the v3 table. Run once on the
v0.5.0 table; rerunning on a table that already holds v3 rows is refused.
"""
import csv, gzip, hashlib, json, re, sys
from argparse import ArgumentParser
from pathlib import Path

import openpyxl

TEMPLATE, V3 = "Figure 1a", "Figure 1a (published v3)"
p = ArgumentParser(description=__doc__)
p.add_argument("xlsx", type=Path)
p.add_argument("benchmarks", type=Path, nargs="?",
               default=Path(__file__).resolve().parents[1] / "inst/extdata/benchmarks.tsv.gz")
a = p.parse_args()

file_hash = hashlib.sha256(a.xlsx.read_bytes()).hexdigest()
with gzip.open(a.benchmarks, "rt", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f, delimiter="\t")
    columns, rows = reader.fieldnames, list(reader)
if any(r["source_figure"] == V3 for r in rows):
    sys.exit("v3 rows are already present.")
tmpl = {(r["panel_group"], r["source_label"]): r for r in rows if r["source_figure"] == TEMPLATE}

ws = openpyxl.load_workbook(a.xlsx, read_only=True, data_only=True)["ST4 - Figure1a"]
ws.reset_dimensions()
table = [r for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)]
header = list(table[1])
added = []
for row_id, values in enumerate(table[2:], start=3):
    src = dict(zip(header, values))
    key = (src["panel_group"], src["source_label"])
    if key not in tmpl:
        sys.exit(f"No template for {key}")
    counts = [int(x) for x in re.findall(r"\d+", src["count_string"])]
    s_n_succ, s_n, u_n_succ, u_n = counts
    new = dict(tmpl[key])
    canonical = json.dumps(src, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    row_hash = hashlib.sha256(f"{file_hash}|ST4|{V3}|{row_id}|{canonical}".encode()).hexdigest()
    new.update(
        source_table="ST4", source_figure=V3, source_row_id=str(row_id), source_row_hash=row_hash,
        source_file="medRxiv v3 media-1.xlsx (sha256 " + file_hash + ")",
        analysis_scope="Published v3 " + new["analysis_scope"],
        supported_start_n=str(s_n), supported_success_n=str(s_n_succ),
        unsupported_start_n=str(u_n), unsupported_success_n=str(u_n_succ),
        pos_supported=repr(s_n_succ / s_n), pos_unsupported=repr(u_n_succ / u_n),
        relative_success=repr(src["rs_estimate"]), rs_ci_lower=repr(src["rs_lwr_95ci"]),
        rs_ci_upper=repr(src["rs_upr_95ci"]), count_string_raw=src["count_string"])
    new["pos_id"] = "karim_pos_" + hashlib.sha256("|".join(
        [row_hash, new["analysis_scope"], new["transition"], new["support_definition"],
         new["therapeutic_area"], new["leave_one_out_area"]]).encode()).hexdigest()
    added.append(new)

rows = sorted(rows + added, key=lambda r: r["pos_id"])
with gzip.open(a.benchmarks, "wt", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, columns, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"added {len(added)} rows; total {len(rows)}; xlsx sha256 {file_hash}")
