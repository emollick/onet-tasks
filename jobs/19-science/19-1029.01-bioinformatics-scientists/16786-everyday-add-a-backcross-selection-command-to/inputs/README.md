# kaspgrid

Turns the KASP exports we get back from Cayuga Genotyping into tables.
One file, no install: copy `kaspgrid.py` where you need it.

Needs Python 3.11 or later, pandas and openpyxl (both are in the `breeding`
environment on the lab server).

## Commands

    python kaspgrid.py grid CU26-041_results.csv --panel cucumber_panel_v3.csv --out grid.csv
    python kaspgrid.py qc   CU26-041_results.csv --panel cucumber_panel_v3.csv --out CU26-041

`grid` writes one row per DNA well and one column per marker. No-calls are `-`.
`qc` writes `<prefix>_markers.csv` and `<prefix>_samples.csv`. A marker is
FAILED when fewer than 80% of the plants have a call.

The nightly job in the marker lab runs both commands on every new order, so
keep their arguments and output columns as they are.

## Files

**Results export.** Order details on top, then a `SNPs` block and a `Data`
block. `Data` has one row per well per marker. `Call` is a genotype such as
`A:G` (`INS:DEL` for indel markers) or one of the service's codes: `?`,
`Uncallable`, `Bad`, `Missing`, `Over`, `Short`, `Unused`, `Dupe`, `NTC`.

**Control wells.** Six per DNA plate, named on the submission form:

| SubjectID starts with | what it is |
|---|---|
| `RP_` | recurrent parent (2 wells) |
| `DP_` | donor parent (2 wells) |
| `F1_` | F1 of the two (1 well) |
| `NTC` | water (1 well) |

**Panel.** One row per marker. `cM` is the position on our consensus map.
Unplaced markers have `chr`, `pos_bp` and `cM` empty. `allele_x` and `allele_y`
are the FAM and HEX alleles of the assay. They say nothing about which parent
carries which. Lines starting with `#` are comments.

## Changes

- 1.4.2 (2026-03) indel markers no longer crash `grid`
- 1.4.0 (2025-11) `qc` leaves control wells out of the marker call rate
- 1.3.0 (2025-06) reads the service's new export with the `SNPs` block
- 1.2.0 (2024-09) panel order instead of alphabetical

Questions: Randy Baker
