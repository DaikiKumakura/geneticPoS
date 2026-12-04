# Sources and regeneration of the reference data

| File | Content and transformation |
|----|----|
| `inst/extdata/benchmarks.tsv.gz` | 132 rows in `pos_id` order: 116 extracted from the Karim summary Parquet, plus the 16 Figure 1a rows of Supplementary Table 4 of [medRxiv v3](https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.supplementary-material) (posted 2026-10-20), added by `reproducibility/add_v3_fig1a.py`. The candidate reference is the MR + coloc comparison of v3 Figure 1a by default, or of v2 with `benchmark = "v2"`. The authors’ repository and Zenodo record had not been updated for v3 as of 2026-12-04, so only these 16 rows follow v3. |
| `inst/extdata/mapping.tsv.gz` | The clinical mapping, aggregated by gene, indication MeSH ID and GWAS ID. The L2G share and the MeSH similarity are each taken as the unique value. |
| `inst/extdata/measured.tsv.gz` | Flags of pQTL-measured targets that resolve uniquely per gene. |
| `reproducibility/data/delange_il23r_source.csv` | The extract of one locus from public summary statistics, used in the independent check. Its origin and the matching steps are in the [real-data check](https://daikikumakura.github.io/geneticPoS/reproducibility/INDEPENDENT_PQTL.md). |

This is a processed snapshot based on the public materials of Karim,
Hukku, Ariano and others. GPL-3 applies to the code of this package. The
bundled tables in `inst/extdata/` are adapted from materials released
under CC BY 4.0 and are redistributed under [CC BY
4.0](https://creativecommons.org/licenses/by/4.0/), with attribution to
the works below. The changes are the selection and aggregation steps in
the table above.

| Upstream material | Terms stated by the source (checked 2026-11-30) |
|----|----|
| Karim et al., [GitHub repository](https://github.com/mohdkarim/mrcoloc) (supplementary tables, Figure 1a counts) | CC BY 4.0 (repository licence) |
| Karim et al., [Zenodo record 18451758](https://doi.org/10.5281/zenodo.18451758) | CC BY 4.0 (record licence) |
| Minikel et al., [genetic_support repository](https://github.com/ericminikel/genetic_support) (target-indication pairs, L2G share, MeSH similarity) | CC BY 4.0. The repository states that Citeline Pharmaprojects permitted the public release of the subset of its data included there |

Row-level provenance of `mapping.tsv.gz` (checked 2026-12-04 with
`reproducibility/check_mapping_provenance.py`): of 1,106,351 rows,
1,086,627 (98.2%) have the same gene, indication MeSH ID and outcome
study ID in Minikel et al. `merge2.tsv.gz`, with no differing L2G share
or MeSH similarity value. The other 19,724 rows all have FinnGen
endpoint IDs, which come from the outcomes Karim et al. added; they are
not in the Minikel data.

The bundled tables contain no clinical phase per target-indication pair;
`benchmarks.tsv.gz` holds only aggregate counts reported by Karim et
al. [Karim et al.](https://doi.org/10.64898/2026.02.23.26346731) ·
[Authors’ repository](https://github.com/mohdkarim/mrcoloc) · [Zenodo
DOI of the authors’ data](https://doi.org/10.5281/zenodo.18451758) ·
[Minikel et al.](https://doi.org/10.1038/s41586-024-07316-0)

To regenerate the references, put the two input Parquet files in one
folder and run this in an environment with the DuckDB Python package.

``` sh
python reproducibility/build_karim_refs.py PATH_TO_PARQUETS NEW_OUTPUT_DIRECTORY
```

The bundled TSV files and the regenerated output can be compared as
expanded tables. To rerun the authors’ upstream analysis, see the
authors’ repository. The Zenodo DOI above identifies the authors’
materials. If a new Zenodo DOI is issued for the processed tables of
this package, record its version and the file hashes in this document.
