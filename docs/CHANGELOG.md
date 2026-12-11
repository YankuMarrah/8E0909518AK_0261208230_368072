# Releases

## xdf-v109 — public definition refresh

- Publish the exact expanded v109 artifact from the separate validated expansion effort: 1,044 data views plus three retained legacy non-data entries (two patches and one checksum entry).
- Refine eight nominal start/model temperature axes from raw codes to `X*0.75-48` °C; retain measured/model source qualifications.
- Source validation reports 58 current knots, 2,048 byte-conversion cases and 464 converted edit/export/undo cases for this refinement. Full runtime coverage was 1,956 fields / 33,070 cells; 619 legacy fields remain semantically unverified.
- Preserve the original public XDF under `legacy/` without rewriting its bytes or Git history.
- Add a clean download entry point, integrity manifest and XML validator. No BINs, FR documents, workbench HTML or private package archives are published.

Native TunerPro import, firmware semantics for unverified fields and hardware/flash behavior remain unverified. Source-project test counts are reported evidence, distinct from the repository's independently rerun artifact checks.
