# kaspgrid

Turns the KASP exports we get back from Cayuga Genotyping into tables.
One file, no install: copy `kaspgrid.py` where you need it.

Needs Python 3.11 or later, pandas and openpyxl (both are in the `breeding`
environment on the lab server).

## Commands

    python kaspgrid.py grid CU26-041_results.csv --panel cucumber_panel_v3.csv --out grid.csv
    python kaspgrid.py qc   CU26-041_results.csv --panel cucumber_panel_v3.csv --out CU26-041

    python kaspgrid.py mabc CU26-041_results.csv --panel cucumber_panel_v3.csv \
        --config CU26-041.toml --plants CU26-041_greenhouse_list.xlsx \
        --out CU26-041_selection.xlsx

`grid` writes one row per DNA well and one column per marker. No-calls are `-`.
`qc` writes `<prefix>_markers.csv` and `<prefix>_samples.csv`. A marker is
FAILED when fewer than 80% of the plants have a call.
`mabc` writes the backcross selection workbook, see below.

The nightly job in the marker lab runs `grid` and `qc` on every new order, so
keep their arguments and output columns as they are.

## mabc: picking backcross plants

Takes the export, the panel, a project config and the greenhouse list, and
writes one workbook:

| Sheet | What's on it |
|---|---|
| Picks | the picked plants in rank order, one landscape page for the greenhouse |
| All plants | every plant with status, reason, rank and numbers, set up for filtering |
| Picture | graphical genotype of the candidates, best at the top |
| Markers | the whole panel: parent calls, call rate, used or not, and why not |

It also prints the number of plants per status. Anything odd it can live with
is a `warning:` line. Anything it can't stops the run with a message, and no
workbook is written.

### The config

A text file (TOML) per project. `CU26-041.toml` is a working example. All
settings are required, and a misspelt one is an error.

| Setting | What it is | CU26-041 |
|---|---|---|
| `project` | used in the titles, checked against "Customer reference" in the export | `"CU26-041"` |
| `[parents]` `recurrent`, `donor` | names as in the control wells, without `RP_` and `DP_` | `"P114"`, `"DM27"` |
| `[[targets]]` `name` | the QTL or gene. One `[[targets]]` block for each | `"dm4.1"` |
| `left_flank`, `peak`, `right_flank` | marker names as on the panel, left being the lower cM | `"CsK4_11.72"`, ... |
| `[cutoffs]` `min_marker_call_pct` | markers called in fewer plants than this don't count | `80` |
| `offtype_donor_calls` | this many homozygous donor calls or more is an off-type. Fewer are treated as no-calls | `3` |
| `max_missing_pct` | a plant missing more than this is a re-run | `10` |
| `min_recurrent_pct` | never pick a plant below this | `80` |
| `[picks]` `number` | how many plants to pick | `12` |
| `max_per_mother` | most picks from one mother | `4` |

`min_marker_call_pct` is for `mabc` only. `qc` keeps its own 80%.

### A new project

1. Make a panel file with the same columns as `cucumber_panel_v3.csv`.
   Chromosomes can be numbers or names (`4`, `Cp04`), any number of them.
2. Copy `CU26-041.toml` and change the values. For one target, keep one
   `[[targets]]` block and delete the other. Chromosomes and cM positions are
   looked up on the panel.
3. Run `mabc` with the new files. No change to the code is needed.

### The rules

**Markers that count** are on the map, pass the call rate, and are homozygous
and different in the two parents, going by the parent wells that called.

**Status** is the first that fits: Dead, Off-type, No target (homozygous
recurrent at a peak), Re-run (a peak didn't call, or too many missing),
Candidate.

**Ranking** is by number of clean (homozygous recurrent) flanks, then by
recurrent parent % over all chromosomes. Exact ties stay in greenhouse list
order.

**Recurrent parent %** is weighted by cM, from one called marker to the next:
recurrent-recurrent counts in full, het-het half, one of each three quarters.
Nothing outside the first and last called marker of a chromosome counts.

**Donor segment** is the unbroken het stretch around a peak, ending halfway to
the first recurrent marker, or at the last called marker if it runs to the end
of the chromosome. It is blank when the plant doesn't carry the target or the
peak didn't call.

Details worth knowing:

- Missing % includes the one or two homozygous donor calls that are treated as
  no-calls. They are counted in their own column and show red in the picture.
- In off-types the homozygous donor calls are kept. They count as no recurrent
  genome in the percentages and as donor in the segments.
- A peak marker that can't be used stops the run. A flank that can't be used
  gives a warning and shows `?` for every plant.

## Files

**Results export.** Order details on top, then a `SNPs` block and a `Data`
block. `Data` has one row per well per marker. `Call` is a genotype such as
`A:G` (`INS:DEL` for indel markers) or one of the service's codes: `?`,
`Uncallable`, `Bad`, `Missing`, `Over`, `Short`, `Unused`, `Dupe`, `NTC`.

**Greenhouse list** (`mabc` only). First sheet of an .xlsx. Title lines on top
are fine, the header row starts with `Plant`. Needs `Plant`, one column ending
in `mother` (`BC1 mother`), `Tray`, `Cell`, `DNA plate`, `DNA well`, `Status`
and `Note`. Status is `OK` or `Dead`. Plants in the export have to be on the
list, in the same DNA well.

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

- 1.5.0 (2026-07) new command `mabc`. `grid` and `qc` unchanged
- 1.4.2 (2026-03) indel markers no longer crash `grid`
- 1.4.0 (2025-11) `qc` leaves control wells out of the marker call rate
- 1.3.0 (2025-06) reads the service's new export with the `SNPs` block
- 1.2.0 (2024-09) panel order instead of alphabetical

Questions: Randy Baker
