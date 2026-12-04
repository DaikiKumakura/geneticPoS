# Changelog

## geneticPoS 0.7.0

- The L2G share threshold of Karim et al. (0.5) was set on Open Targets
  Genetics v8 (October 2022). Open Targets Genetics has since been
  merged into the Open Targets Platform, which recomputes L2G every
  release, so a share from a later release can pass or fail the
  threshold differently.
  [`karim_pos()`](https://daikikumakura.github.io/geneticPoS/reference/karim_pos.md)
  accepts an optional `l2g_version` and returns `l2g_version` and
  `l2g_caution`. A user-supplied L2G share not recorded as `"v8"` is
  flagged, with a warning; verdicts are unchanged.

## geneticPoS 0.6.0

- Karim et al. posted a corrected version (medRxiv v3, 2026-10-20) of
  the preprint that
  [`karim_pos()`](https://daikikumakura.github.io/geneticPoS/reference/karim_pos.md)
  benchmarks against. The MR+coloc support group of Figure 1a changed
  from 20/36 (55.56%) to 20/39 (51.28%) launched, and the comparison
  group from 760/7,164 to 761/7,176.
  [`karim_pos()`](https://daikikumakura.github.io/geneticPoS/reference/karim_pos.md)
  now uses the v3 figures by default.
- New argument `benchmark = c("v3", "v2")`. Use `benchmark = "v2"` to
  reproduce results from geneticPoS 0.5.0. Candidate classification is
  unchanged; only the attached historical proportions differ.
- The bundled reference gains the 16 Figure 1a rows of v3 Supplementary
  Table 4 (132 rows in total). `reproducibility/add_v3_fig1a.py` records
  how they were added.

## geneticPoS 0.5.0

- [`karim_pos()`](https://daikikumakura.github.io/geneticPoS/reference/karim_pos.md)
  accepts, through `links`, the MR-to-coloc row correspondences that you
  have confirmed from papers or analysis records, together with their
  evidence.
- Known MR and coloc column names and supplementary metadata are used to
  retrieve the matching Karim benchmark from the bundled reference.
- The package ships the steps of an independent check on real pQTL data
  and a script that reruns its application to the support group.
