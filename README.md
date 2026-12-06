# geneticPoS

<!-- badges: start -->
[![R-universe](https://daikikumakura.r-universe.dev/badges/geneticPoS)](https://daikikumakura.r-universe.dev/geneticPoS)
[![R-CMD-check](https://github.com/DaikiKumakura/geneticPoS/actions/workflows/R-CMD-check.yaml/badge.svg)](https://github.com/DaikiKumakura/geneticPoS/actions/workflows/R-CMD-check.yaml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24549534.svg)](https://doi.org/10.5281/zenodo.24549534)
<!-- badges: end -->

**Hold your own cis-pQTL MR and colocalization results against the genetic-support criteria of
Karim et al., and read the historical launch proportion that goes with them.**

## Installation

```r
install.packages("geneticPoS", repos = c("https://daikikumakura.r-universe.dev", "https://cloud.r-project.org"))
```

```r
# install.packages("remotes")
remotes::install_github("DaikiKumakura/geneticPoS")
```

## Quick start

One MR result and one coloc result, joined by the pQTL assay, the outcome GWAS, the genome build and the
locus:

```r
library(geneticPoS)

keys <- data.frame(exposure_id = "P1", outcome_id = "D1", build = "GRCh38", locus_id = "L1")
mr <- cbind(keys, mr_id = "M1", target_id = "G1", indication_id = "UC",
            mr_p = 4e-10, l2g_share = 0.67, mesh_similarity = 0.91, measured = TRUE)
coloc <- cbind(keys, coloc_id = "K1", h4 = 0.93)

res <- karim_pos(mr, coloc)
res$candidates[, c("mr_id", "matched_coloc_id", "status", "match_basis", "reference_group", "historical_launch_rate")]
res$benchmark[, c("group", "phase1_n", "launched_n", "relative_success", "rs_lower", "rs_upper")]
```

```text
  mr_id matched_coloc_id         status       match_basis reference_group historical_launch_rate
1    M1               K1 thresholds_met exact_identifiers       supported              0.5128205

       group phase1_n launched_n relative_success rs_lower rs_upper
1  supported       39         20         4.835742 3.535472 6.614224
2 comparison     7176        761         4.835742 3.535472 6.614224
```

The candidate meets the criteria, so it is given the launch proportion of the support group of Karim v3
Figure 1a (20/39). This proportion is a past population outcome, not a probability for the candidate.
`benchmark = "v2"` applies the uncorrected v2 figures (20/36) and reproduces geneticPoS 0.5.0.

## Documentation

[Package website](https://daikikumakura.github.io/geneticPoS/) · [Function reference](https://daikikumakura.github.io/geneticPoS/reference/) · [Changelog](https://daikikumakura.github.io/geneticPoS/news/) · [Releases](https://github.com/DaikiKumakura/geneticPoS/releases) · [R-universe](https://daikikumakura.r-universe.dev/geneticPoS)

To see genetic target validity (published ML-GPS and RareGPS scores) beside these results, as a separate axis, use [geneticValidity](https://github.com/DaikiKumakura/geneticValidity).

## Overview

`geneticPoS` is for a statistical geneticist who has their own cis-pQTL MR and colocalization results and wants
to know where they stand against the benchmark of [Karim et al. v3](https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.full).
The one function, `karim_pos()`, keeps your rows, matches each MR result to its coloc result, checks the support
criteria, and looks up the benchmark. It does not fill in a missing value by guessing: unmatched rows, multiple
matches, missing references and unmet thresholds stay in `status`.

## Your results

1. Prepare a cis-MR result table and a coloc result table. Data frames, CSV and TSV files are accepted. Column
   names such as `pval` from TwoSampleMR and `PP.H4.abf` from coloc are recognized.
2. Give both tables the pQTL assay, the outcome GWAS, the genome build and a locus identifier. If a locus has
   several signals, add `signal_id` to both tables. The MR table also needs the gene symbol and the MeSH ID of
   the indication.
3. If the bundled reference lacks something for your locus, pass `l2g_share`, `mesh_similarity` and `measured`
   (whether the target is measured). Information missing from your tables can be passed in `metadata`. If you
   have confirmed from the source papers which MR row belongs to which coloc row, pass that with its evidence
   in `links`.

## The result

| Output | Content |
|---|---|
| `candidates` | Per candidate: verdict, MR p-value, H4, reference value and its source, how the reference was matched, missing items |
| `benchmark` | Denominators, launches and historical launch proportion of the support and comparison groups of Figure 1a |
| `references` | The 132 rows of the bundled reference, including the other benchmarks |
| `inputs` | The input before the reference was resolved |

The support group requires MR p ≤ 0.05/47,000,000, H4 ≥ 0.8, L2G share ≥ 0.5, MeSH similarity ≥ 0.8 and a
measured target. A single analysis failing a threshold does not by itself put a gene–indication pair in the
comparison group. See `?karim_pos` for the arguments and the details of the verdict.

## Validation and limitations

Details are in [`reproducibility/INDEPENDENT_PQTL.md`](reproducibility/INDEPENDENT_PQTL.md).

- The tests cover row matching, missing values and multiple matches.
- A public data set (IL23R × Crohn's disease, one pair) reproduces the verdict: the pair meets the support
  criteria and returns 20/39 (51.28%). To run it from a clone of the repository:

  ```sh
  Rscript --vanilla reproducibility/check_delange_pqtl.R
  ```

- **L2G release.** The L2G share threshold was set on Open Targets Genetics v8 (October 2022). The
  current Open Targets Platform recomputes L2G every release, and its shares differ from v8. Record the
  release in `l2g_version`; a share not recorded as `"v8"` is flagged in `l2g_caution`, with a warning.
- **Limitations.** The check on real data covers one pair. How well the package predicts the launch of an
  individual candidate has not been evaluated. The bundled reference is a processed snapshot; its sources and
  terms are in [DATA_SOURCES.md](DATA_SOURCES.md).

## Citation

Kumakura, D. (2026). *geneticPoS* [Computer software]. Zenodo. [https://doi.org/10.5281/zenodo.24549534](https://doi.org/10.5281/zenodo.24549534)

```r
citation("geneticPoS")
```

Cite the archived version: <https://doi.org/10.5281/zenodo.24549534> (all versions). The metadata is in
[`CITATION.cff`](CITATION.cff). The source of the reference benchmark is
[Karim et al. v3](https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.full).

## License

The code is licensed under GPL-3. See [LICENSE](LICENSE). The sources, transformations and terms of the
reference data are in [DATA_SOURCES.md](DATA_SOURCES.md).
