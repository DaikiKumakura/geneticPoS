"""Compare inst/extdata/mapping.tsv.gz row by row with Minikel et al. merge2.tsv.gz.

Download https://raw.githubusercontent.com/ericminikel/genetic_support/main/data/merge2.tsv.gz
and run: python reproducibility/check_mapping_provenance.py merge2.tsv.gz
Keys are gene, indication MeSH ID and outcome study ID (the last part of original_link).
"""
import collections, csv, gzip, sys
from pathlib import Path

mapping = Path(__file__).resolve().parents[1] / "inst/extdata/mapping.tsv.gz"
l2g, sim = collections.defaultdict(set), collections.defaultdict(set)
for r in csv.DictReader(gzip.open(sys.argv[1], "rt", encoding="utf-8"), delimiter="\t"):
    k = (r["gene"], r["indication_mesh_id"], r["original_link"].rstrip("/").split("/")[-1])
    l2g[k].add(r["l2g_share"]); sim[k].add(r["comb_norm"])

def num(x):
    try: return round(float(x), 6)
    except ValueError: return None

n = found = mismatch = 0; absent = collections.Counter()
for r in csv.DictReader(gzip.open(mapping, "rt", encoding="utf-8"), delimiter="\t"):
    n += 1; k = (r["target_id"], r["indication_id"], r["outcome_id"])
    if k not in l2g:
        absent["GCST" if k[2].startswith("GCST") else "non-GCST (FinnGen endpoint)"] += 1; continue
    found += 1
    for col, src in (("l2g_share", l2g), ("mesh_similarity", sim)):
        v = num(r[col]); vals = {num(x) for x in src[k]} - {None}
        if v is not None and vals != {v}: mismatch += 1
print(f"rows {n}; keys in Minikel {found}; value mismatches {mismatch}; absent {dict(absent)}")
