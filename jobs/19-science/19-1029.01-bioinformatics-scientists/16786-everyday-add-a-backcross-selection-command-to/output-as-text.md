# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CU26-041.toml

[Open the file](output/CU26-041.toml) · TOML file, 1 KB

```
# kaspgrid mabc settings for one backcross batch.
# For a new project: copy this file, change the values, keep the names.

project = "CU26-041"

# Names as they appear in the control wells: RP_P114, DP_DM27
[parents]
recurrent = "P114"
donor = "DM27"

# One [[targets]] block per QTL. Marker names as on the panel; the chromosome
# and cM positions come from there.
[[targets]]
name = "dm4.1"
left_flank = "CsK4_11.72"
peak = "CsDM41-K2"
right_flank = "CsK4_12.71"

[[targets]]
name = "dm5.2"
left_flank = "CsK5_15.83"
peak = "CsDM52-K1"
right_flank = "CsK5_18.30"

[cutoffs]
min_marker_call_pct = 80     # markers called in fewer plants than this don't count
offtype_donor_calls = 3      # this many homozygous donor calls or more = Off-type
max_missing_pct = 10         # plants missing more than this = Re-run
min_recurrent_pct = 80       # never pick a plant below this

[picks]
number = 12
max_per_mother = 4
```

## CU26-041\_selection.xlsx

[Open the file](output/CU26-041_selection.xlsx) · Excel workbook, 51 KB

**Sheet: Picks**

| CU26-041 picks, DM27 into P114 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 of 37 candidates, 180 plants. Ranked by clean flanks, then P114 % over all chromosomes. At most 4 per mother, none under 80%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick | Plant | BC1 mother | Tray | Cell | dm4.1 |   |   | dm5.2 |   |   | Clean flanks | P114 % |   |   | Other chr with donor |
|   |   |   |   |   | Left flank CsK4\_11.72 | Right flank CsK4\_12.71 | Donor segment cM | Left flank CsK5\_15.83 | Right flank CsK5\_18.30 | Donor segment cM |   | All chr | Chr 4, 5 | Other chr |   |
| 1 | CU26-041-025 | CU25-118-07 | T1 | C5 | het | het | 33.85 | clean | clean | 6.1 | 2 | 93.6544 | 89.661 | 95.2841 | 1, 2, 3 |
| 2 | CU26-041-075 | CU25-118-23 | T2 | C5 | het | clean | 45.65 | het | clean | 23 | 2 | 89.4839 | 76.6304 | 94.7296 | 2, 6 |
| 3 | CU26-041-113 | CU25-118-52 | T3 | B3 | het | clean | 50.05 | het | clean | 73.65 | 2 | 86.4349 | 67.9865 | 93.9639 | 1, 3, 7 |
| 4 | CU26-041-064 | CU25-118-19 | T2 | B4 | clean | het | 47.15 | het | clean | 23 | 2 | 80.5303 | 81.8452 | 79.9726 | 1, 2, 3, 7 |
| 5 | CU26-041-121 | CU25-118-52 | T3 | C1 | het | het | 57.05 | het | clean | 52.25 | 1 | 90.7445 | 70.5232 | 98.6639 | 1, 7 |
| 6 | CU26-041-100 | CU25-118-23 | T2 | E10 | het | het | 54.2 | het | clean | 23 | 1 | 89.934 | 76.5399 | 95.4003 | 2, 6 |
| 7 | CU26-041-139 | CU25-118-52 | T3 | D9 | het | het | 47.45 | het | clean | 73.65 | 1 | 89.5852 | 64.8939 | 99.662 | 7 |
| 8 | CU26-041-048 | CU25-118-19 | T1 | E8 | clean | het | 47.15 | het | het | 102.1 | 1 | 88.4976 | 61.3742 | 99.567 | 3 |
| 9 | CU26-041-057 | CU25-118-19 | T2 | A7 | clean | het | 37.55 | het | het | 102.1 | 1 | 86.9862 | 63.8587 | 96.4248 | 1, 2, 6 |
| 10 | CU26-041-134 | CU25-118-52 | T3 | D4 | het | het | 91.1 | het | clean | 60.2 | 1 | 86.8062 | 60.8437 | 97.4018 | 1, 7 |
| 11 | CU26-041-059 | CU25-118-19 | T2 | A9 | clean | het | 47.15 | het | het | 80.45 | 1 | 84.3419 | 66.9772 | 91.5257 | 1, 2, 3, 6, 7 |
| 12 | CU26-041-176 | CU25-118-66 | T4 | C6 | het | het | 76.55 | het | clean | 73.65 | 1 | 81.0794 | 61.1284 | 89.2216 | 1, 3 |
| Skipped on the way down: under 80% recurrent: CU26-041-043 (rank 5); already 4 from CU25-118-52: CU26-041-129 (rank 12), CU26-041-124 (rank 13), CU26-041-136 (rank 17); already 4 from CU25-118-19: CU26-041-066 (rank 15), CU26-041-072 (rank 16), CU26-041-065 (rank 18). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flanks: clean = homozygous recurrent, het = still carries donor, ? = did not call. Genotypes: order CGS-26-03318, reported 2026-07-14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: All plants**

| Plant | BC1 mother | Tray | Cell | Status | Why | Rank | Pick | Not picked because | dm4.1 peak | dm4.1 left flank | dm4.1 right flank | dm4.1 donor segment cM | dm5.2 peak | dm5.2 left flank | dm5.2 right flank |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CU26-041-001 | CU25-118-07 | T1 | A1 | No target | no dm5.2 |   |   |   | het | het | het | 47.45 | recurrent | clean | clean |
| CU26-041-002 | CU25-118-07 | T1 | A2 | No target | no dm5.2 |   |   |   | het | het | het | 57.05 | recurrent | clean | clean |
| CU26-041-003 | CU25-118-07 | T1 | A3 | Candidate |   | 26 |   | ranked below the last pick | het | het | het | 57.05 | het | het | het |
| CU26-041-004 | CU25-118-07 | T1 | A4 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-005 | CU25-118-07 | T1 | A5 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-006 | CU25-118-07 | T1 | A6 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-007 | CU25-118-07 | T1 | A7 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-008 | CU25-118-07 | T1 | A8 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-009 | CU25-118-07 | T1 | A9 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | clean | het |
| CU26-041-010 | CU25-118-07 | T1 | A10 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-011 | CU25-118-07 | T1 | B1 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-012 | CU25-118-07 | T1 | B2 | Re-run | dm4.1 no call; too many missing |   |   |   | ? | het | het |   | het | het | het |
| CU26-041-013 | CU25-118-07 | T1 | B3 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-014 | CU25-118-07 | T1 | B4 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | clean |
| CU26-041-015 | CU25-118-07 | T1 | B5 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-016 | CU25-118-07 | T1 | B6 | Candidate |   | 22 |   | ranked below the last pick | het | het | het | 57.05 | het | het | het |
| CU26-041-017 | CU25-118-07 | T1 | B7 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-018 | CU25-118-07 | T1 | B8 | No target | no dm4.1 |   |   |   | recurrent | het | clean |   | het | het | het |
| CU26-041-019 | CU25-118-07 | T1 | B9 | Candidate |   | 30 |   | ranked below the last pick | het | het | het | 57.05 | het | het | het |
| CU26-041-020 | CU25-118-07 | T1 | B10 | Off-type | 9 homozygous donor calls |   |   |   | het | clean | het | 23.95 | donor | donor | donor |
| CU26-041-021 | CU25-118-07 | T1 | C1 | Dead |   |   |   |   | het | het | het | 57.05 | het | het | het |
| CU26-041-022 | CU25-118-07 | T1 | C2 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-023 | CU25-118-07 | T1 | C3 | Candidate |   | 33 |   | ranked below the last pick | het | het | het | 57.05 | het | het | het |
| CU26-041-024 | CU25-118-07 | T1 | C4 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-025 | CU25-118-07 | T1 | C5 | Candidate |   | 1 | 1 |   | het | het | het | 33.85 | het | clean | clean |
| CU26-041-026 | CU25-118-07 | T1 | C6 | No target | no dm5.2 |   |   |   | het | het | het | 57.05 | recurrent | clean | clean |
| CU26-041-027 | CU25-118-07 | T1 | C7 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-028 | CU25-118-07 | T1 | C8 | No target | no dm4.1 |   |   |   | recurrent | clean | het |   | het | het | het |
| CU26-041-029 | CU25-118-07 | T1 | C9 | No target | no dm5.2 |   |   |   | het | het | het | 57.05 | recurrent | clean | clean |
| CU26-041-030 | CU25-118-07 | T1 | C10 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-031 | CU25-118-07 | T1 | D1 | No target | no dm5.2 |   |   |   | het | het | het | 57.05 | recurrent | clean | clean |
| CU26-041-032 | CU25-118-07 | T1 | D2 | Dead |   |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-033 | CU25-118-07 | T1 | D3 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | ? | clean |
| CU26-041-034 | CU25-118-07 | T1 | D4 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-035 | CU25-118-07 | T1 | D5 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-036 | CU25-118-07 | T1 | D6 | No target | no dm5.2 |   |   |   | het | het | het | 57.05 | recurrent | clean | het |
| CU26-041-037 | CU25-118-19 | T1 | D7 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | het |
| CU26-041-038 | CU25-118-19 | T1 | D8 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-039 | CU25-118-19 | T1 | D9 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-040 | CU25-118-19 | T1 | D10 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-041 | CU25-118-19 | T1 | E1 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | het |
| CU26-041-042 | CU25-118-19 | T1 | E2 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-043 | CU25-118-19 | T1 | E3 | Candidate |   | 5 |   | under 80% recurrent | het | clean | het | 37.55 | het | het | clean |
| CU26-041-044 | CU25-118-19 | T1 | E4 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-045 | CU25-118-19 | T1 | E5 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-046 | CU25-118-19 | T1 | E6 | No target | no dm5.2 |   |   |   | het | clean | het | 23.95 | recurrent | clean | clean |
| CU26-041-047 | CU25-118-19 | T1 | E7 | Dead |   |   |   |   | het | clean | het | 14.65 | het | clean | het |
| CU26-041-048 | CU25-118-19 | T1 | E8 | Candidate |   | 9 | 8 |   | het | clean | het | 47.15 | het | het | het |
| CU26-041-049 | CU25-118-19 | T1 | E9 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-050 | CU25-118-19 | T1 | E10 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-051 | CU25-118-19 | T2 | A1 | Candidate |   | 20 |   | under 80% recurrent | het | clean | het | 47.15 | het | het | het |
| CU26-041-052 | CU25-118-19 | T2 | A2 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-053 | CU25-118-19 | T2 | A3 | No target | no dm4.1, no dm5.2 |   |   |   | recurrent | clean | clean |   | recurrent | clean | clean |
| CU26-041-054 | CU25-118-19 | T2 | A4 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | clean |
| CU26-041-055 | CU25-118-19 | T2 | A5 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-056 | CU25-118-19 | T2 | A6 | Dead |   |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-057 | CU25-118-19 | T2 | A7 | Candidate |   | 10 | 9 |   | het | clean | het | 37.55 | het | het | het |
| CU26-041-058 | CU25-118-19 | T2 | A8 | No target | no dm4.1 |   |   |   | recurrent | clean | clean |   | het | het | het |
| CU26-041-059 | CU25-118-19 | T2 | A9 | Candidate |   | 14 | 11 |   | het | clean | het | 47.15 | het | het | het |

… (121 more rows and more columns in the original file)

**Sheet: Picture**

| CU26-041 candidates, best at the top |   |   |   |   |   |   |   |   |   |   |   | R | recurrent |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rank | Pick | Plant | All chr % | Chr 1 |   |   |   |   |   |   |   |   |   | Chr 2 |   |
|   |   |   |   | CsK1\_00.91 | CsK1\_09.25 | CsK1\_12.03 | CsK1\_14.22 | CsK1\_15.33 | CsK1\_16.36 | CsK1\_17.82 | CsK1\_19.29 | CsK1\_22.16 | CsK1\_31.14 | CsK2\_00.49 | CsK2\_02.98 |
|   |   |   |   | 0.5 | 17.9 | 25.9 | 35.4 | 43.5 | 53.8 | 64.3 | 70.8 | 79.5 | 98.4 | 0 | 5.5 |
| 1 | 1 | CU26-041-025 | 93.6544 | R | R | R | R | H | R | R | R | R | R | H | H |
| 2 | 2 | CU26-041-075 | 89.4839 | R | R | R | R | R | R | R | R | R | R | R | R |
| 3 | 3 | CU26-041-113 | 86.4349 | H | R | R | R | R | R | H | H | H | H | R | R |
| 4 | 4 | CU26-041-064 | 80.5303 | H | H | H | R | R | H | H | H | H | H | H | H |
| 5 |   | CU26-041-043 | 75.2363 | H | H | H | R | R | H | H | H | H | R | H | H |
| 6 | 5 | CU26-041-121 | 90.7445 | R | R | R | R | R | R | R | R | R | H | R | R |
| 7 | 6 | CU26-041-100 | 89.934 | R | R | R | R | R | R | R | R | R | R | R | R |
| 8 | 7 | CU26-041-139 | 89.5852 | R | R | R | R | R | R | R | R | R | R | R | R |
| 9 | 8 | CU26-041-048 | 88.4976 | R | R | R | R | R | R | R | R | R | R | R | R |
| 10 | 9 | CU26-041-057 | 86.9862 | H | R | R | R | R | R | R | R | R | R | R | R |
| 11 | 10 | CU26-041-134 | 86.8062 | H | H | R | R | R | R | R | R | R | R | R | R |
| 12 |   | CU26-041-129 | 85.9248 | H | H | R | R | R | R | R | R | R | R | R | - |
| 13 |   | CU26-041-124 | 85.7973 | H | H | R | R | R | R | R | R | R | R | R | R |
| 14 | 11 | CU26-041-059 | 84.3419 | R | R | R | R | R | R | R | R | R | H | H | H |
| 15 |   | CU26-041-066 | 83.6134 | R | R | R | R | R | R | R | R | R | H | H | H |
| 16 |   | CU26-041-072 | 83.3933 | H | R | R | R | R | R | R | R | R | R | R | R |
| 17 |   | CU26-041-136 | 83.1758 | H | H | R | R | R | R | H | H | H | H | R | R |
| 18 |   | CU26-041-065 | 83.1083 | R | R | R | R | R | R | R | R | R | R | R | R |
| 19 | 12 | CU26-041-176 | 81.0794 | R | H | R | R | R | H | H | H | H | H | R | R |
| 20 |   | CU26-041-051 | 79.4667 | R | R | H | R | R | H | H | H | H | H | H | H |
| 21 |   | CU26-041-060 | 77.539 | H | H | H | R | R | H | H | H | H | R | H | H |
| 22 |   | CU26-041-016 | 92.9176 | R | R | R | R | R | R | R | R | R | R | R | R |
| 23 |   | CU26-041-082 | 92.863 | R | R | R | R | R | R | R | R | R | R | R | R |
| 24 |   | CU26-041-108 | 90.189 | R | R | R | R | R | R | R | R | R | R | H | R |
| 25 |   | CU26-041-092 | 89.0264 | R | R | R | R | R | R | R | R | R | R | R | R |
| 26 |   | CU26-041-003 | 88.4976 | R | R | R | R | R | R | R | R | R | R | R | R |
| 27 |   | CU26-041-147 | 86.1236 | R | R | R | R | R | R | R | R | R | R | R | R |
| 28 |   | CU26-041-180 | 84.1809 | H | H | R | R | R | R | R | - | R | H | R | R |
| 29 |   | CU26-041-168 | 83.8096 | H | H | R | R | R | R | R | R | R | H | R | R |
| 30 |   | CU26-041-019 | 83.4871 | R | R | R | R | R | R | R | R | R | R | R | H |
| 31 |   | CU26-041-149 | 82.6058 | R | R | R | R | R | H | H | H | H | R | R | R |
| 32 |   | CU26-041-146 | 82.4857 | H | H | R | R | R | H | H | H | H | H | R | R |
| 33 |   | CU26-041-023 | 82.0695 | R | R | R | R | R | R | R | R | R | R | H | H |
| 34 |   | CU26-041-169 | 81.4079 | - | R | R | R | R | H | H | H | H | H | R | R |
| 35 |   | CU26-041-165 | 81.0569 | H | H | R | R | R | H | H | H | H | H | R | R |
| 36 |   | CU26-041-162 | 80.9443 | R | H | R | R | R | H | H | H | H | H | R | R |
| 37 |   | CU26-041-158 | 80.5431 | H | R | R | R | R | H | H | H | H | H | R | R |

… (more columns in the original file)

**Sheet: Markers**

| Marker | Chr | cM | Type | Target | P114 call | P114 wells called | DM27 call | DM27 wells called | Call rate % | Used | Why not | Panel note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CsK1\_00.91 | 1 | 0.5 | background |   | A:A | 4 of 4 | T:T | 4 of 4 | 98.3333 | yes |   |   |
| CsK1\_05.65 | 1 | 9.8 | background |   | C:C | 4 of 4 | C:C | 4 of 4 | 99.4444 | no | parents the same |   |
| CsK1\_09.25 | 1 | 17.9 | background |   | A:A | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsK1\_12.03 | 1 | 25.9 | background |   | A:A | 4 of 4 | C:C | 4 of 4 | 97.2222 | yes |   |   |
| CsK1\_14.22 | 1 | 35.4 | background |   | C:C | 4 of 4 | G:G | 4 of 4 | 98.3333 | yes |   |   |
| CsK1\_15.33 | 1 | 43.5 | background |   | T:T | 4 of 4 | G:G | 4 of 4 | 99.4444 | yes |   |   |
| CsK1\_16.36 | 1 | 53.8 | background |   | A:A | 4 of 4 | G:G | 4 of 4 | 98.8889 | yes |   |   |
| CsK1\_17.82 | 1 | 64.3 | background |   | T:T | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsK1\_19.29 | 1 | 70.8 | background |   | C:C | 4 of 4 | G:G | 4 of 4 | 97.7778 | yes |   |   |
| CsK1\_22.16 | 1 | 79.5 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 98.3333 | yes |   |   |
| CsK1\_26.72 | 1 | 89.8 | background |   | A:G | 4 of 4 | G:G | 4 of 4 | 98.3333 | no | P114 not a clean homozygote |   |
| CsK1\_31.14 | 1 | 98.4 | background |   | T:T | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsK2\_00.49 | 2 | 0 | background |   | A:A | 4 of 4 | C:C | 4 of 4 | 98.3333 | yes |   |   |
| CsK2\_02.98 | 2 | 5.5 | background |   | G:G | 4 of 4 | T:T | 4 of 4 | 96.6667 | yes |   |   |
| CsK2\_07.29 | 2 | 16.4 | background |   | A:A | 4 of 4 | A:A | 4 of 4 | 97.7778 | no | parents the same |   |
| CsK2\_09.72 | 2 | 25.3 | background |   | T:T | 4 of 4 | A:A | 4 of 4 | 97.2222 | yes |   |   |
| CsK2\_11.08 | 2 | 33.8 | background |   | T:T | 4 of 4 | C:C | 4 of 4 | 98.8889 | yes |   |   |
| CsK2\_11.68 | 2 | 39.9 | background |   | A:A | 4 of 4 | T:T | 4 of 4 | 63.8889 | no | call rate under 80% |   |
| CsK2\_12.57 | 2 | 49.6 | background |   | G:G | 4 of 4 | T:T | 4 of 4 | 98.3333 | yes |   |   |
| CsK2\_13.73 | 2 | 57.2 | background |   | G:G | 4 of 4 | G:G | 4 of 4 | 96.6667 | no | parents the same |   |
| CsCcu-K1 | 2 | 61.3 | trait |   | G:G | 4 of 4 | G:G | 4 of 4 | 97.7778 | no | parents the same | Ccu scab |
| CsK2\_15.86 | 2 | 65.7 | background |   | T:T | 4 of 4 | T:T | 4 of 4 | 98.3333 | no | parents the same |   |
| CsK2\_19.91 | 2 | 76.4 | background |   | C:C | 4 of 4 | T:T | 4 of 4 | 98.3333 | yes |   |   |
| CsK2\_22.55 | 2 | 82.3 | background |   | G:G | 4 of 4 | T:T | 4 of 4 | 97.7778 | yes |   |   |
| CsK3\_00.98 | 3 | 0.3 | background |   | C:C | 4 of 4 | A:A | 4 of 4 | 98.8889 | yes |   |   |
| CsK3\_07.24 | 3 | 12.1 | background |   | G:G | 4 of 4 | A:A | 4 of 4 | 98.8889 | yes |   |   |
| CsK3\_10.73 | 3 | 19.5 | background |   | A:A | 4 of 4 | G:G | 4 of 4 | 98.8889 | yes |   |   |
| CsK3\_13.33 | 3 | 26 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 72.7778 | no | call rate under 80% |   |
| CsK3\_16.58 | 3 | 36.7 | background |   | C:C | 4 of 4 | T:T | 4 of 4 | 97.2222 | yes |   |   |
| CsK3\_18.43 | 3 | 46.4 | background |   | A:A | 4 of 4 | A:A | 4 of 4 | 98.3333 | no | parents the same |   |
| CsK3\_19.43 | 3 | 54.4 | background |   | A:A | 4 of 4 | G:G | 4 of 4 | 96.6667 | yes |   |   |
| CsK3\_20.46 | 3 | 64.5 | background |   | G:G | 4 of 4 | A:A | 4 of 4 | 98.3333 | yes |   |   |
| CsK3\_21.52 | 3 | 72.6 | background |   | T:T | 4 of 4 | C:C | 4 of 4 | 98.8889 | yes |   |   |
| CsK3\_23.52 | 3 | 82.6 | background |   | G:G | 4 of 4 | A:A | 4 of 4 | 99.4444 | yes |   |   |
| CsK3\_26.62 | 3 | 92.6 | background |   | A:A | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsK3\_29.18 | 3 | 98.9 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 99.4444 | yes |   |   |
| CsK3\_34.07 | 3 | 109 | background |   | C:C | 4 of 4 | T:T | 4 of 4 | 98.3333 | yes |   |   |
| CsK3\_38.47 | 3 | 117.2 | background |   | C:C | 4 of 4 | A:A | 4 of 4 | 96.1111 | yes |   |   |
| CsK4\_00.70 | 4 | 0.5 | background |   | T:T | 4 of 4 | G:G | 4 of 4 | 98.8889 | yes |   |   |
| CsK4\_04.34 | 4 | 9.3 | background |   | A:A | 4 of 4 | T:T | 4 of 4 | 98.8889 | yes |   |   |
| CsK4\_08.22 | 4 | 20.8 | background |   | A:A | 4 of 4 | C:C | 4 of 4 | 98.3333 | yes |   |   |
| CsK4\_09.82 | 4 | 27.5 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 97.2222 | yes |   |   |
| CsK4\_11.24 | 4 | 36.8 | background |   | C:C | 4 of 4 | C:C | 3 of 4 | 97.2222 | no | parents the same |   |
| CsK4\_11.72 | 4 | 41.6 | background | dm4.1 left flank | T:T | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsDM41-K2 | 4 | 47.3 | trait | dm4.1 peak | A:A | 4 of 4 | G:G | 4 of 4 | 98.8889 | yes |   | dm4.1 downy mildew, peak marker |
| CsK4\_12.71 | 4 | 53.8 | background | dm4.1 right flank | G:G | 4 of 4 | A:A | 4 of 4 | 96.6667 | yes |   |   |
| CsK4\_14.21 | 4 | 64.4 | background |   | T:T | 4 of 4 | G:G | 4 of 4 | 97.2222 | yes |   |   |
| CsK4\_16.11 | 4 | 72.4 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 98.3333 | yes |   |   |
| CsK4\_19.72 | 4 | 83 | background |   | A:A | 4 of 4 | A:A | 4 of 4 | 99.4444 | no | parents the same |   |
| CsK4\_23.26 | 4 | 91.6 | background |   | T:T | 4 of 4 | C:C | 4 of 4 | 98.3333 | yes |   |   |
| CsK5\_01.27 | 5 | 1.5 | background |   | T:T | 4 of 4 | G:G | 4 of 4 | 97.2222 | yes |   |   |
| CsK5\_04.66 | 5 | 9.3 | background |   | T:T | 4 of 4 | G:G | 3 of 4 | 97.7778 | yes |   |   |
| CsK5\_08.91 | 5 | 20.6 | background |   | G:G | 4 of 4 | C:C | 3 of 4 | 98.3333 | yes |   |   |
| CsK5\_10.29 | 5 | 25.2 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 97.7778 | yes |   |   |
| CsK5\_12.28 | 5 | 34.1 | background |   | T:T | 4 of 4 | T:T | 4 of 4 | 97.7778 | no | parents the same |   |
| CsPsl-K3 | 5 | 38.7 | trait |   | G:G | 4 of 4 | G:G | 4 of 4 | 96.1111 | no | parents the same | psl angular leaf spot |
| CsK5\_13.63 | 5 | 43.8 | background |   | G:G | 4 of 4 | C:C | 4 of 4 | 97.2222 | yes |   |   |
| CsK5\_14.42 | 5 | 52.7 | background |   | T:T | 4 of 4 | T:T | 4 of 4 | 98.3333 | no | parents the same |   |
| CsK5\_15.12 | 5 | 60.5 | background |   | T:T | 4 of 4 | A:A | 4 of 4 | 98.8889 | yes |   |   |

… (33 more rows in the original file)

## kaspgrid.py

[Open the file](output/kaspgrid.py) · Python code, 41 KB

```
#!/usr/bin/env python3
"""
kaspgrid - turn KASP genotyping exports into something a breeder can open.

Reads the long-format CSV that comes back from the genotyping service (one row
per well per marker, with a few header sections on top) and writes:

    grid    sample x marker table of calls, markers in panel order
    qc      call rate per marker and per DNA sample
    mabc    backcross selection workbook: picks, all plants, picture, markers

Usage
    python kaspgrid.py grid RESULTS.csv --panel PANEL.csv --out GRID.csv
    python kaspgrid.py qc   RESULTS.csv --panel PANEL.csv --out PREFIX
    python kaspgrid.py mabc RESULTS.csv --panel PANEL.csv --config PROJECT.toml
                            --plants GREENHOUSE.xlsx --out WORKBOOK.xlsx

See README.md for the file formats.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

import pandas as pd

__version__ = "1.5.0"

# Anything the service writes in the Call column that is not a genotype
NO_CALLS = {"", "?", "UNCALLABLE", "BAD", "MISSING", "OVER", "SHORT",
            "UNUSED", "DUPE", "NTC"}

# SubjectIDs that start with one of these are control wells, not plants
CONTROL_PREFIXES = ("RP_", "DP_", "F1_", "NTC")

# Markers below this call rate (plants only, controls left out) are failed
MIN_MARKER_CALL = 0.80

PANEL_COLUMNS = ["marker", "chr", "pos_bp", "cM", "allele_x", "allele_y",
                 "type", "note"]
DATA_COLUMNS = ["DaughterPlate", "MasterPlate", "MasterWell", "Call", "X", "Y",
                "SNPID", "SubjectID", "Norm", "DaughterWell"]


class InputError(Exception):
    """Something is wrong with a file the user gave us."""


# ---------------------------------------------------------------- reading ---

def read_export(path):
    """Split a service export into (header dict, data DataFrame).

    The export is several CSV blocks in one file. A block starts with a line
    holding just its name (SNPs, Data). Lines above the first block are
    key,value pairs.
    """
    header, blocks, current = {}, {}, None
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.reader(fh):
            cells = [c.strip() for c in row]
            if not any(cells):
                continue
            if len([c for c in cells if c]) == 1 and cells[0] in ("SNPs", "Data"):
                current = cells[0]
                blocks[current] = []
            elif current is None:
                header[cells[0]] = cells[1] if len(cells) > 1 else ""
            else:
                blocks[current].append(cells)

    if not blocks.get("Data"):
        raise InputError(f"{path}: no Data section, is this a service export?")

    cols, rows = blocks["Data"][0], blocks["Data"][1:]
    missing = [c for c in DATA_COLUMNS if c not in cols]
    if missing:
        raise InputError(f"{path}: Data section lacks {', '.join(missing)}")
    data = pd.DataFrame(rows, columns=cols)
    data["geno"] = data["Call"].map(clean_call)
    return header, data


def clean_call(call):
    """'G:A' -> 'A:G', no-call codes -> None. Alleles come out sorted."""
    call = call.strip().upper()
    if call in NO_CALLS:
        return None
    alleles = call.split(":")
    if len(alleles) != 2:
        raise InputError(f"unexpected call '{call}'")
    return ":".join(sorted(alleles))


def read_panel(path):
    """Panel CSV. Unplaced markers have chr and cM empty (NaN)."""
    panel = pd.read_csv(path, comment="#", dtype={"marker": str, "note": str})
    missing = [c for c in PANEL_COLUMNS if c not in panel.columns]
    if missing:
        raise InputError(f"{path}: panel file lacks {', '.join(missing)}")
    dup = panel.loc[panel["marker"].duplicated(), "marker"]
    if len(dup):
        raise InputError(f"{path}: marker listed twice: {', '.join(dup)}")
    return panel


def is_control(subject_id):
    return subject_id.upper().startswith(CONTROL_PREFIXES)


# ---------------------------------------------------------------- tables ---

def build_grid(data, panel):
    """One row per DNA well, one column per panel marker, cells 'A:G' or None.

    Controls sit in several wells under the same SubjectID, so the index is
    (MasterPlate, MasterWell, SubjectID) and not SubjectID alone.
    """
    unknown = sorted(set(data["SNPID"]) - set(panel["marker"]))
    if unknown:
        print(f"warning: {len(unknown)} marker(s) not on the panel, skipped: "
              f"{', '.join(unknown)}", file=sys.stderr)
        data = data[~data["SNPID"].isin(unknown)]

    keys = ["MasterPlate", "MasterWell", "SubjectID"]
    if data.duplicated(keys + ["SNPID"]).any():
        raise InputError("same well and marker appear twice in the export")

    grid = data.set_index(keys + ["SNPID"])["geno"].unstack("SNPID")
    order = [m for m in panel["marker"] if m in grid.columns]
    grid = grid[order]
    grid.columns.name = None
    # plate, then down the columns: A01, B01 ... H01, A02
    return grid.sort_index(key=lambda lv: lv.map(_well_key)
                           if lv.name == "MasterWell" else lv)


def _well_key(well):
    return int(well[1:]) * 100 + ord(well[0].upper())


def plants_only(grid):
    keep = [not is_control(s) for s in grid.index.get_level_values("SubjectID")]
    return grid[keep]


def marker_call_rates(grid):
    """Share of plants with a call, per marker."""
    return plants_only(grid).notna().mean(axis=0)


def sample_call_rates(grid):
    """Share of markers with a call, per well."""
    return grid.notna().mean(axis=1)


# ---------------------------------------------------------- mabc: inputs ---

# What a project config has to hold, and of which type
CONFIG_KEYS = {
    "parents": {"recurrent": str, "donor": str},
    "targets": {"name": str, "left_flank": str, "peak": str,
                "right_flank": str},
    "cutoffs": {"min_marker_call_pct": float, "offtype_donor_calls": int,
                "max_missing_pct": float, "min_recurrent_pct": float},
    "picks": {"number": int, "max_per_mother": int},
}
PLANT_COLUMNS = ["Plant", "Tray", "Cell", "DNA plate", "DNA well", "Status",
                 "Note"]

# A plant's genotype at a marker, seen from the parents
REC, HET, DON, MISS = "R", "H", "D", "-"
# Share of recurrent genome at a marker; an interval is the mean of its ends
REC_SHARE = {REC: 1.0, HET: 0.5, DON: 0.0}

STATUSES = ["Candidate", "Re-run", "No target", "Off-type", "Dead"]


def warn(text):
    print(f"warning: {text}", file=sys.stderr)


def read_config(path):
    """Project TOML -> dict. Missing, misspelt or mistyped keys are errors."""
    import tomllib
    with open(path, "rb") as fh:
        try:
            cfg = tomllib.load(fh)
        except (tomllib.TOMLDecodeError, UnicodeDecodeError) as err:
            raise InputError(f"{path}: {err}") from None

    def check(table, keys, where):
        if not isinstance(table, dict):
            raise InputError(f"{path}: {where} should be a section")
        for key in keys.keys() - table.keys():
            raise InputError(f"{path}: {where} lacks '{key}'")
        for key in table.keys() - keys.keys():
            raise InputError(f"{path}: {where} has unknown setting '{key}'")
        for key, kind in keys.items():
            value = table[key]
            if kind is str:
                good = isinstance(value, str) and value.strip()
            elif kind in (int, float):
                good = (isinstance(value, (int, kind))
                        and not isinstance(value, bool) and value >= 0
                        and (value <= 100 or not key.endswith("_pct")))
            else:
                good = isinstance(value, kind)
            if not good:
                raise InputError(f"{path}: {where}: bad value for '{key}': "
                                 f"{value!r}")

    check(cfg, {"project": str, "parents": dict, "targets": list,
                "cutoffs": dict, "picks": dict}, "config")
    for section in ("parents", "cutoffs", "picks"):
        check(cfg[section], CONFIG_KEYS[section], f"[{section}]")
    if not cfg["targets"]:
        raise InputError(f"{path}: no [[targets]]")
    for target in cfg["targets"]:
        check(target, CONFIG_KEYS["targets"], "[[targets]]")
    names = [t["name"] for t in cfg["targets"]]
    if len(set(names)) < len(names):
        raise InputError(f"{path}: two [[targets]] with the same name")
    if cfg["cutoffs"]["offtype_donor_calls"] < 1:
        raise InputError(f"{path}: offtype_donor_calls must be 1 or more")
    return cfg


def read_plants(path):
    """Greenhouse list -> (DataFrame indexed by plant, name of mother column).

    The header is the row that starts with 'Plant'; anything above it is a
    title. The mother column is the one whose name ends in 'mother'.
    """
    import openpyxl
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except FileNotFoundError:
        raise
    except Exception as err:
        raise InputError(f"{path}: can't open as .xlsx ({err})") from None
    rows = [["" if v is None else str(v).strip() for v in row]
            for row in book.worksheets[0].iter_rows(values_only=True)]
    start = next((i for i, row in enumerate(rows) if row[0] == "Plant"), None)
    if start is None:
        raise InputError(f"{path}: no header row starting with 'Plant'")
    plants = pd.DataFrame(rows[start + 1:], columns=rows[start])
    plants = plants[plants["Plant"] != ""]

    missing = [c for c in PLANT_COLUMNS if c not in plants.columns]
    if missing:
        raise InputError(f"{path}: greenhouse list lacks {', '.join(missing)}")
    mother = [c for c in plants.columns if c.lower().endswith("mother")]
    if len(mother) != 1:
        raise InputError(f"{path}: need one column ending in 'mother', "
                         f"found {len(mother)}")
    plants = plants[["Plant", mother[0], *PLANT_COLUMNS[1:]]]

    dup = plants.loc[plants["Plant"].duplicated(), "Plant"]
    if len(dup):
        raise InputError(f"{path}: plant listed twice: {', '.join(dup)}")
    orphans = plants.loc[plants[mother[0]] == "", "Plant"]
    if len(orphans):
        raise InputError(f"{path}: no mother for {', '.join(orphans)}")
    odd = plants.loc[~plants["Status"].str.lower().isin(["ok", "dead"]), "Plant"]
    if len(odd):
        raise InputError(f"{path}: status is neither OK nor Dead for "
                         f"{', '.join(odd)}")
    return plants.set_index("Plant"), mother[0]


def match_plants(grid, plants):
    """Genotypes of the greenhouse plants, in list order, plates checked."""
    geno = plants_only(grid).reset_index()
    name = geno["SubjectID"]
    if name.duplicated().any():
        raise InputError("plant in more than one DNA well: "
                         + ", ".join(name[name.duplicated()].unique()))
    extra = sorted(set(name) - set(plants.index))
    if extra:
        raise InputError("in the export but not on the greenhouse list: "
                         + ", ".join(extra))
    geno = geno.set_index("SubjectID")
    moved = [p for p in geno.index
             if (geno.at[p, "MasterPlate"], _well_key(geno.at[p, "MasterWell"]))
             != (plants.at[p, "DNA plate"], _well_key(plants.at[p, "DNA well"]))]
    if moved:
        raise InputError("DNA well differs between export and greenhouse "
                         "list: " + ", ".join(moved))
    absent = [p for p in plants.index if p not in geno.index]
    if absent:
        warn(f"on the greenhouse list but not in the export: "
             f"{', '.join(absent)}")
    return geno.drop(columns=["MasterPlate", "MasterWell"]).reindex(plants.index)


# --------------------------------------------------------- mabc: scoring ---

def _chr_label(value):
    """Chromosome as text. Blanks on the panel make pandas read 4 as 4.0."""
    if pd.isna(value):
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def _chr_key(label):
    """Sorts 2 before 10, with or without a prefix such as Cp."""
    return [(0, int(s), "") if s.isdigit() else (1, 0, s)
            for s in re.split(r"(\d+)", label) if s]


def parent_calls(grid, prefix, name):
    """The calls one parent gave at each marker, as a list per marker."""
    wells = [s for s in grid.index.get_level_values("SubjectID")
             if s.upper().startswith(prefix)]
    other = sorted({s for s in wells if s.upper() != f"{prefix}{name}".upper()})
    if other:
        raise InputError(f"config says {prefix}{name}, export has "
                         f"{', '.join(other)}")
    if not wells:
        raise InputError(f"no {prefix}{name} wells in the export")
    rows = grid[grid.index.get_level_values("SubjectID").isin(wells)]
    return {m: list(rows[m].dropna()) for m in rows.columns}, len(wells)


def _clean_homozygote(calls):
    """The genotype if all called wells agree on one homozygote, else None."""
    if len(set(calls)) != 1:
        return None
    a, b = calls[0].split(":")
    return calls[0] if a == b else None


def judge_markers(grid, panel, cfg):
    """One row per panel marker: parents, call rate, used or not, why not."""
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    rp_calls, rp_wells = parent_calls(grid, "RP_", rp)
    dp_calls, dp_wells = parent_calls(grid, "DP_", dp)
    rates = marker_call_rates(grid)
    floor = cfg["cutoffs"]["min_marker_call_pct"]
    roles = {}
    for t in cfg["targets"]:
        roles[t["peak"]] = f"{t['name']} peak"
        roles[t["left_flank"]] = f"{t['name']} left flank"
        roles[t["right_flank"]] = f"{t['name']} right flank"

    rows = []
    for p in panel.itertuples():
        chrom = _chr_label(p.chr)
        r, d = rp_calls.get(p.marker, []), dp_calls.get(p.marker, [])
        r_geno, d_geno = _clean_homozygote(r), _clean_homozygote(d)
        why = []
        if not chrom or pd.isna(p.cM):
            why.append("not on the map")
        if p.marker not in rates.index:
            why.append("not in the export")
        else:
            if rates[p.marker] < floor / 100:
                why.append(f"call rate under {floor:g}%")
            for name, calls, geno in ((rp, r, r_geno), (dp, d, d_geno)):
                if not calls:
                    why.append(f"{name} did not call")
                elif not geno:
                    why.append(f"{name} not a clean homozygote")
            if r_geno and r_geno == d_geno:
                why.append("parents the same")
        rows.append({
            "marker": p.marker, "chr": chrom, "cM": p.cM, "type": p.type,
            "note": "" if pd.isna(p.note) else p.note,
            "role": roles.get(p.marker, ""),
            "rp_call": " / ".join(sorted(set(r))) or MISS,
            "rp_wells": f"{len(r)} of {rp_wells}",
            "dp_call": " / ".join(sorted(set(d))) or MISS,
            "dp_wells": f"{len(d)} of {dp_wells}",
            "rp_geno": r_geno, "dp_geno": d_geno,
            "call_rate": rates.get(p.marker), "used": not why,
            "why": "; ".join(why)})
    return pd.DataFrame(rows).set_index("marker")


def check_targets(markers, cfg):
    """Stop on a target we can't score. Returns warnings about flanks."""
    notes = []
    for t in cfg["targets"]:
        for key in ("left_flank", "peak", "right_flank"):
            if t[key] not in markers.index:
                raise InputError(f"{t['name']}: {t[key]} is not on the panel")
        left, peak, right = (markers.loc[t[k]] for k in
                             ("left_flank", "peak", "right_flank"))
        if not (left["chr"] == peak["chr"] == right["chr"]
                and left["cM"] < peak["cM"] < right["cM"]):
            raise InputError(f"{t['name']}: the panel does not have the flanks "
                             "on either side of the peak")
        if not peak["used"]:
            raise InputError(f"{t['name']}: peak marker {t['peak']} can't be "
                             f"used: {peak['why']}")
        for flank in (left, right):
            if not flank["used"]:
                notes.append(f"{t['name']} flank {flank.name} can't be used "
                             f"({flank['why']}), shown as ? for every plant")
    return notes


def code_genotypes(geno, used):
    """Plants x used markers in R / H / D / -, columns in map order."""
    out = {}
    for m in used.itertuples():
        r, d = m.rp_geno, m.dp_geno
        het = ":".join(sorted([r.split(":")[0], d.split(":")[0]]))
        code = {r: REC, d: DON, het: HET}
        calls = geno[m.Index]
        odd = sorted(set(calls.dropna()) - set(code))
        if odd:
            raise InputError(f"{m.Index}: plants called {', '.join(odd)}, "
                             f"parents are {r} and {d}")
        out[m.Index] = calls.map(code).fillna(MISS)
    return pd.DataFrame(out, index=geno.index)


def recurrent_pct(chroms):
    """Recurrent parent % by map length over [(cM, code), ...] lists."""
    recurrent = covered = 0.0
    for markers in chroms:
        called = [(cm, REC_SHARE[c]) for cm, c in markers if c != MISS]
        for (cm1, s1), (cm2, s2) in zip(called, called[1:]):
            covered += cm2 - cm1
            recurrent += (cm2 - cm1) * (s1 + s2) / 2
    # rounded so that equal plants tie whatever order the cM were added in
    return round(100 * recurrent / covered, 9) if covered else None


def donor_segment(markers, peak_cm):
    """cM of unbroken donor stretch around the peak, None if not carried.

    Ends halfway to the first recurrent marker, or at the last called marker
    when the stretch runs out to the end of the chromosome.
    """
    called = [(cm, c) for cm, c in markers if c != MISS]
    if not any(cm == peak_cm and c in (HET, DON) for cm, c in called):
        return None
    ends = []
    for side in ([x for x in reversed(called) if x[0] <= peak_cm],
                 [x for x in called if x[0] >= peak_cm]):
        end = peak_cm
        for cm, c in side:
            if c == REC:
                end = (end + cm) / 2
                break
            end = cm
        ends.append(end)
    return ends[1] - ends[0]


def score_plants(codes, plants, used, cfg):
    """Status, flanks, percentages and segments, one row per plant."""
    cut = cfg["cutoffs"]
    chroms = {c: list(g.index) for c, g in used.groupby("chr", sort=False)}
    carriers = {used.at[t["peak"], "chr"] for t in cfg["targets"]}

    rows = []
    for plant, raw in codes.iterrows():
        n_donor = int((raw == DON).sum())
        off_type = n_donor >= cut["offtype_donor_calls"]
        # One or two donor homozygotes are bad calls: no-calls from here on
        code = raw if off_type else raw.where(raw != DON, MISS)
        n_miss = int((code == MISS).sum())
        by_chr = {c: [(used.at[m, "cM"], code[m]) for m in ms]
                  for c, ms in chroms.items()}
        peaks = [code[t["peak"]] for t in cfg["targets"]]
        flanks = [code.get(t[k], MISS) for t in cfg["targets"]
                  for k in ("left_flank", "right_flank")]

        too_many = 100 * n_miss > cut["max_missing_pct"] * len(code)
        dead = plants.at[plant, "Status"].lower() == "dead"
        lost = [t["name"] for t, c in zip(cfg["targets"], peaks) if c == REC]
        blank = [t["name"] for t, c in zip(cfg["targets"], peaks) if c == MISS]
        if dead:
            status, why = "Dead", ""
        elif off_type:
            status, why = "Off-type", f"{n_donor} homozygous donor calls"
        elif lost:
            status, why = "No target", ", ".join(f"no {q}" for q in lost)
        elif blank or too_many:
            status = "Re-run"
            why = "; ".join([f"{q} no call" for q in blank]
                            + ["too many missing"] * too_many)
        else:
            status, why = "Candidate", ""

        rows.append({
            "plant": plant, "status": status, "why": why,
            "peaks": peaks, "flanks": flanks, "clean": flanks.count(REC),
            "segments": [donor_segment(by_chr[used.at[t["peak"], "chr"]],
                                       used.at[t["peak"], "cM"])
                         for t in cfg["targets"]],
            "rp_all": recurrent_pct(by_chr.values()),
            "rp_carrier": recurrent_pct(v for c, v in by_chr.items()
                                        if c in carriers),
            "rp_rest": recurrent_pct(v for c, v in by_chr.items()
                                     if c not in carriers),
            "other_chr": ", ".join(c for c, v in by_chr.items()
                                   if c not in carriers
                                   and any(x in (HET, DON) for _, x in v)),
            "n_donor": n_donor, "missing": 100 * n_miss / len(code)})
    return pd.DataFrame(rows).set_index("plant")


def rank_and_pick(table, mothers, cfg):
    """Add 'rank' (candidates), 'pick' (1..n) and 'passed' (why not picked).

    Plants equal on clean flanks and recurrent parent % stay in list order.
    """
    cand = table[table["status"] == "Candidate"].sort_values(
        ["clean", "rp_all"], ascending=False, kind="stable")
    rank, pick, passed, per_mother = {}, {}, {}, {}
    floor = cfg["cutoffs"]["min_recurrent_pct"]
    for i, (plant, row) in enumerate(cand.iterrows(), start=1):
        rank[plant] = i
        mother = mothers[plant]
        if not row["rp_all"] >= floor:
            passed[plant] = f"under {floor:g}% recurrent"
        elif len(pick) >= cfg["picks"]["number"]:
            passed[plant] = "ranked below the last pick"
        elif per_mother.get(mother, 0) >= cfg["picks"]["max_per_mother"]:
            passed[plant] = (f"already {cfg['picks']['max_per_mother']} "
                             f"from {mother}")
        else:
            pick[plant] = len(pick) + 1
            per_mother[mother] = per_mother.get(mother, 0) + 1
    for name, values in (("rank", rank), ("pick", pick), ("passed", passed)):
        table[name] = pd.Series({p: values.get(p) for p in table.index},
                                dtype=object)
    return table


# -------------------------------------------------------- mabc: workbook ---

FILLS = {REC: "8CC98A", HET: "FFE066", DON: "E0463C", MISS: "D0D0D0"}
CODE_NAMES = {REC: "recurrent", HET: "het", DON: "donor homozygous",
              MISS: "no call"}
FLANK_WORDS = {REC: "clean", HET: "het", DON: "donor", MISS: "?"}
HEAD_FILL, PEAK_FILL, FLANK_FILL = "DCE6DD", "2F5D50", "A9C7BC"


def write_workbook(path, cfg, header, plants, mother_col, markers, used,
                   codes, table, notes):
    import openpyxl
    book = openpyxl.Workbook()
    book.remove(book.active)
    listed = plants.join(table)
    _sheet_picks(book.create_sheet("Picks"), cfg, header, listed, mother_col,
                 used, notes)
    _sheet_all(book.create_sheet("All plants"), cfg, listed, mother_col, used)
    _sheet_picture(book.create_sheet("Picture"), cfg, listed, used, codes)
    _sheet_markers(book.create_sheet("Markers"), cfg, markers)
    book.save(path)


def _put(ws, row, col, value, fill=None, bold=False, size=11, color="000000",
         align="center", wrap=False, rotate=0, fmt=None, edge=True):
    """Write one formatted cell."""
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    cell = ws.cell(row, col, None if value is None or value == ""
                   or pd.isna(value) else value)
    cell.font = Font(name="Calibri", size=size, bold=bold, color=color)
    cell.alignment = Alignment(horizontal=align, vertical="center",
                               wrap_text=wrap, text_rotation=rotate)
    if fill:
        cell.fill = PatternFill("solid", start_color=fill)
    if edge:
        side = Side(style="thin", color="BFBFBF")
        cell.border = Border(left=side, right=side, top=side, bottom=side)
    if fmt:
        cell.number_format = fmt
    return cell


def _widths(ws, widths):
    from openpyxl.utils import get_column_letter
    for i, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width


def _landscape(ws, pages_tall):
    """Letter, landscape, one page wide. pages_tall 0 = as many as it takes."""
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, pages_tall
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = 0.4
    ws.page_margins.bottom = 0.75
    ws.print_options.horizontalCentered = True
    ws.oddFooter.left.text = "&A"
    ws.oddFooter.right.text = "Page &P of &N"


def _carrier_names(cfg, used):
    chroms = dict.fromkeys(used.at[t["peak"], "chr"] for t in cfg["targets"])
    return _chr_title(", ".join(chroms))


def _chr_title(label):
    """'Chr 4', but just 'Cp04' when the name is more than a number."""
    return f"Chr {label}" if label[0].isdigit() else label


def _sheet_picks(ws, cfg, header, listed, mother_col, used, notes):
    """The clipboard page: the picks in rank order on one landscape page."""
    picks = listed[listed["pick"].notna()].sort_values("pick")
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    carriers = _carrier_names(cfg, used)

    # with 20 chromosomes the donor list gets long: wider column, taller rows
    longest = max((len(x) for x in picks["other_chr"]), default=0)
    donor_wide = min(28, max(11, longest * 0.6))

    # (group heading, column heading, width)
    cols = [("", "Pick", 6), ("", "Plant", 17), ("", mother_col, 14),
            ("", "Tray", 7), ("", "Cell", 7)]
    for t in cfg["targets"]:
        cols += [(t["name"], f"Left flank {t['left_flank']}", 11.5),
                 (t["name"], f"Right flank {t['right_flank']}", 11.5),
                 (t["name"], "Donor segment cM", 11)]
    cols += [("", "Clean flanks", 8),
             (f"{rp} %", "All chr", 8),
             (f"{rp} %", carriers, 8), (f"{rp} %", "Other chr", 8),
             ("", "Other chr with donor", donor_wide),
             ("", "Greenhouse note", 17)]
    _widths(ws, [c[2] for c in cols])
    last = len(cols)

    _put(ws, 1, 1, f"{cfg['project']} picks, {dp} into {rp}", bold=True,
         size=18, align="left", edge=False)
    counts = listed["status"].value_counts()
    _put(ws, 2, 1, f"{len(picks)} of {counts.get('Candidate', 0)} candidates, "
         f"{len(listed)} plants. Ranked by clean flanks, then {rp} % over all "
         f"chromosomes. At most {cfg['picks']['max_per_mother']} per mother, "
         f"none under {cfg['cutoffs']['min_recurrent_pct']:g}%.",
         align="left", edge=False)
    ws.row_dimensions[1].height, ws.row_dimensions[2].height = 27, 20

    for c, (group, title, _) in enumerate(cols, start=1):
        _put(ws, 3, c, group or title, HEAD_FILL, bold=True, wrap=True)
        _put(ws, 4, c, title if group else None, HEAD_FILL, wrap=True, size=10)
    c = 1
    while c <= last:
        group = cols[c - 1][0]
        wide = sum(x[0] == group for x in cols) if group else 1
        ws.merge_cells(start_row=3, end_row=3 if group else 4,
                       start_column=c, end_column=c + wide - 1)
        c += wide
    ws.row_dimensions[3].height, ws.row_dimensions[4].height = 19, 34

    row = 4
    for plant, p in picks.iterrows():
        row += 1
        donor_lines = 1 + int(len(p["other_chr"]) * 1.15 / donor_wide)
        ws.row_dimensions[row].height = max(33, 17 * donor_lines)
        values = [int(p["pick"]), plant, p[mother_col], p["Tray"], p["Cell"]]
        for c, value in enumerate(values, start=1):
            _put(ws, row, c, value, bold=c != 3, size=12 if c == 3 else 14)
        c = len(values) + 1
        for i, segment in enumerate(p["segments"]):
            for flank in p["flanks"][2 * i:2 * i + 2]:
                _put(ws, row, c, FLANK_WORDS[flank], FILLS[flank], size=12)
                c += 1
            _put(ws, row, c, segment, size=12, fmt="0.0")
            c += 1
        _put(ws, row, c, int(p["clean"]), size=12)
        _put(ws, row, c + 1, p["rp_all"], bold=True, size=12, fmt="0.0")
        _put(ws, row, c + 2, p["rp_carrier"], size=12, fmt="0.0")
        _put(ws, row, c + 3, p["rp_rest"], size=12, fmt="0.0")
        _put(ws, row, c + 4, p["other_chr"] or "none", size=12, wrap=True)
        _put(ws, row, c + 5, p["Note"], size=11, wrap=True)

    lines = []
    if len(picks) < cfg["picks"]["number"]:
        lines.append(f"Only {len(picks)} plants qualify, "
                     f"{cfg['picks']['number']} were asked for.")
    above = listed[listed["passed"].notna()
                   & (listed["passed"] != "ranked below the last pick")]
    above = above[above["rank"] < (picks["rank"].max() if len(picks) else 0)]
    if len(above):
        reasons = [f"{why}: " + ", ".join(
                       f"{plant} (rank {p['rank']})" for plant, p in g.iterrows())
                   for why, g in above.sort_values("rank").groupby(
                       "passed", sort=False)]
        lines.append("Skipped on the way down: " + "; ".join(reasons) + ".")
    lines += [f"Note: {n}." for n in notes]
    lines.append("Flanks: clean = homozygous recurrent, het = still carries "
                 "donor, ? = did not call. Genotypes: order "
                 f"{header.get('Order number', '?')}, reported "
                 f"{header.get('Date reported', '?')}.")
    for i, line in enumerate(lines, start=row + 1):
        _put(ws, i, 1, line, align="left", wrap=True, size=10, edge=False)
        ws.merge_cells(start_row=i, end_row=i, start_column=1, end_column=last)
        chars = sum(c[2] for c in cols) * 1.05
        ws.row_dimensions[i].height = 15 * (1 + int(len(line) / chars)) + 3

    ws.freeze_panes = "C5"
    _landscape(ws, pages_tall=1)
    ws.print_area = f"A1:{ws.cell(row + len(lines), last).coordinate}"


def _sheet_all(ws, cfg, listed, mother_col, used):
    """Every plant, one header row, ready for the filter."""
    rp = cfg["parents"]["recurrent"]
    carriers = _carrier_names(cfg, used)
    cols = [("Plant", 14), (mother_col, 13), ("Tray", 6), ("Cell", 6),
            ("Status", 11), ("Why", 32), ("Rank", 7), ("Pick", 7),
            ("Not picked because", 26)]
    for t in cfg["targets"]:
        cols += [(f"{t['name']} peak", 10), (f"{t['name']} left flank", 10),
                 (f"{t['name']} right flank", 10),
                 (f"{t['name']} donor segment cM", 11)]
    cols += [("Clean flanks", 8), (f"{rp} % All chr", 9),
             (f"{rp} % {carriers}", 9), (f"{rp} % Other chr", 9),
             ("Other chr with donor", 13), ("Missing %", 9),
             ("Donor homozygous calls", 12), ("DNA plate", 13),
             ("DNA well", 8), ("Greenhouse note", 24)]
    _widths(ws, [w for _, w in cols])
    for c, (title, _) in enumerate(cols, start=1):
        _put(ws, 1, c, title, HEAD_FILL, bold=True, wrap=True)
    ws.row_dimensions[1].height = 62

    peak_words = {REC: "recurrent", HET: "het", DON: "donor", MISS: "?"}
    shade = {"Candidate": "DDF0DC", "Re-run": "FFF2B3", "No target": None,
             "Off-type": "F6C9C5", "Dead": "D0D0D0"}
    for r, (plant, p) in enumerate(listed.iterrows(), start=2):
        values = [plant, p[mother_col], p["Tray"], p["Cell"], p["status"],
                  p["why"], p["rank"], p["pick"], p["passed"]]
        for i, t in enumerate(cfg["targets"]):
            values += [peak_words[p["peaks"][i]],
                       FLANK_WORDS[p["flanks"][2 * i]],
                       FLANK_WORDS[p["flanks"][2 * i + 1]], p["segments"][i]]
        values += [p["clean"], p["rp_all"], p["rp_carrier"], p["rp_rest"],
                   p["other_chr"] or "none", p["missing"], p["n_donor"],
                   p["DNA plate"], p["DNA well"], p["Note"]]
        for c, ((title, _), value) in enumerate(zip(cols, values), start=1):
            left = title in ("Why", "Not picked because", "Greenhouse note")
            decimals = "%" in title or title.endswith("cM")
            _put(ws, r, c, value, shade[p["status"]] if title == "Status"
                 else None, bold=title == "Plant" and pd.notna(p["pick"]),
                 align="left" if left else "center",
                 fmt="0.0" if decimals else None)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    ws.print_title_rows = "1:1"
    _landscape(ws, pages_tall=0)


def _sheet_picture(ws, cfg, listed, used, codes):
    """Graphical genotype, candidates x used markers in map order."""
    from openpyxl.styles import Border, Side
    cand = listed[listed["status"] == "Candidate"].sort_values("rank")
    left = [("Rank", 6), ("Pick", 6), ("Plant", 14), ("All chr %", 8)]
    first, last = 6, len(cand) + 5          # rows of the body
    widths = [w for _, w in left]

    _put(ws, 1, 1, f"{cfg['project']} candidates, best at the top", bold=True,
         size=14, align="left", edge=False)
    for c, (title, _) in enumerate(left, start=1):
        for row in range(2, 6):
            _put(ws, row, c, title if row == 2 else None, HEAD_FILL, bold=True,
                 wrap=True)
        ws.merge_cells(start_row=2, end_row=5, start_column=c, end_column=c)
    for r, (plant, p) in enumerate(cand.iterrows(), start=first):
        picked = pd.notna(p["pick"])
        for c, value in enumerate([p["rank"], p["pick"], plant, p["rp_all"]],
                                  start=1):
            _put(ws, r, c, value, bold=picked, fmt="0.0" if c == 4 else None)

    thick, thin = Side(style="medium"), Side(style="thin", color="FFFFFF")
    col, spots = len(left), []
    for chrom, group in used.groupby("chr", sort=False):
        widths.append(1.2)                  # gap before each chromosome
        col += 1
        start = col + 1
        for m in group.itertuples():
            col += 1
            spots.append(col)
            widths.append(3)
            peak, flank = m.role.endswith(" peak"), m.role.endswith(" flank")
            fill = PEAK_FILL if peak else FLANK_FILL if flank else None
            ink = "FFFFFF" if peak else "000000"
            role = m.role if peak else "flank" if flank else None
            _put(ws, 2, col, _chr_title(chrom) if col == start else None,
                 HEAD_FILL, bold=True)
            for row, value, fmt in ((3, role, None), (4, m.Index, None),
                                    (5, m.cM, "0.0")):
                _put(ws, row, col, value, fill, rotate=90, size=10, color=ink,
                     bold=peak, fmt=fmt, edge=row > 3 or bool(role))
            for r, plant in enumerate(cand.index, start=first):
                code = codes.at[plant, m.Index]
                cell = _put(ws, r, col, code, FILLS[code], size=8,
                            color="FFFFFF" if code == DON else "6B6B6B",
                            bold=code == DON)
                cell.border = Border(
                    left=thick if peak else thin, right=thick if peak else thin,
                    bottom=thick if peak and r == last else thin, top=thin)
        if col > start:
            ws.merge_cells(start_row=2, end_row=2, start_column=start,
                           end_column=col)
    _widths(ws, widths)

    # colour key on the title row, each swatch followed by its name
    for i, (code, name) in enumerate(CODE_NAMES.items()):
        at = spots[8 + 7 * i] if len(spots) > 29 else len(left) + 9 + 8 * i
        _put(ws, 1, at, code, FILLS[code], size=8, bold=True,
             color="FFFFFF" if code == DON else "6B6B6B")
        _put(ws, 1, at + 1, name, align="left", size=10, edge=False)
    for row, height in ((1, 22), (2, 18), (3, 62), (4, 74), (5, 34)):
        ws.row_dimensions[row].height = height
    ws.freeze_panes = ws.cell(first, len(left) + 1)
    ws.print_title_rows = "1:5"
    _landscape(ws, pages_tall=0)


def _sheet_markers(ws, cfg, markers):
    """The whole panel in panel order: parents, call rate, used or why not."""
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    cols = [("Marker", 14), ("Chr", 7), ("cM", 8), ("Type", 12),
            ("Target", 18), (f"{rp} call", 11), (f"{rp} wells called", 10),
            (f"{dp} call", 11), (f"{dp} wells called", 10),
            ("Call rate %", 9), ("Used", 7), ("Why not", 42),
            ("Panel note", 30)]
    _widths(ws, [w for _, w in cols])
    for c, (title, _) in enumerate(cols, start=1):
        _put(ws, 1, c, title, HEAD_FILL, bold=True, wrap=True)
    ws.row_dimensions[1].height = 34
    for r, m in enumerate(markers.itertuples(), start=2):
        chrom = int(m.chr) if m.chr.isdigit() else m.chr
        rate = None if pd.isna(m.call_rate) else 100 * m.call_rate
        values = [m.Index, chrom, m.cM, m.type, m.role, m.rp_call, m.rp_wells,
                  m.dp_call, m.dp_wells, rate, "yes" if m.used else "no",
                  m.why, m.note]
        for c, value in enumerate(values, start=1):
            _put(ws, r, c, value, None if m.used else "EDEDED",
                 align="left" if c > 11 else "center",
                 bold=c == 1 and bool(m.role),
                 fmt="0.0" if c in (3, 10) else None)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    ws.print_title_rows = "1:1"
    _landscape(ws, pages_tall=0)


# -------------------------------------------------------------- commands ---

def cmd_grid(args):
    _, data = read_export(args.results)
    grid = build_grid(data, read_panel(args.panel))
    grid.to_csv(args.out, na_rep="-")
    print(f"{args.out}: {grid.shape[0]} wells x {grid.shape[1]} markers")


def cmd_qc(args):
    _, data = read_export(args.results)
    panel = read_panel(args.panel)
    grid = build_grid(data, panel)

    markers = marker_call_rates(grid).rename("call_rate").to_frame()
    markers["status"] = ["ok" if r >= MIN_MARKER_CALL else "FAILED"
                         for r in markers["call_rate"]]
    markers.index.name = "marker"
    samples = sample_call_rates(grid).rename("call_rate").to_frame()

    m_out, s_out = Path(f"{args.out}_markers.csv"), Path(f"{args.out}_samples.csv")
    markers.round(3).to_csv(m_out)
    samples.round(3).to_csv(s_out)
    n_bad = (markers["status"] == "FAILED").sum()
    print(f"{m_out}: {len(markers)} markers, {n_bad} failed")
    print(f"{s_out}: {len(samples)} wells")


def cmd_mabc(args):
    cfg = read_config(args.config)
    header, data = read_export(args.results)
    panel = read_panel(args.panel)
    plants, mother_col = read_plants(args.plants)
    if Path(args.out).suffix.lower() != ".xlsx":
        raise InputError(f"{args.out}: the workbook has to end in .xlsx")
    order_ref = header.get("Customer reference", "")
    if order_ref and order_ref != cfg["project"]:
        warn(f"config is for {cfg['project']}, export is for {order_ref}")

    grid = build_grid(data, panel)
    markers = judge_markers(grid, panel, cfg)
    notes = check_targets(markers, cfg)
    for note in notes:
        warn(note)
    used = markers[markers["used"]].sort_values("cM", kind="stable")
    used = used.sort_values("chr", kind="stable",
                            key=lambda col: col.map(_chr_key))
    codes = code_genotypes(match_plants(grid, plants), used)
    table = score_plants(codes, plants, used, cfg)
    table = rank_and_pick(table, plants[mother_col], cfg)

    try:
        write_workbook(args.out, cfg, header, plants, mother_col, markers,
                       used, codes, table, notes)
    except PermissionError:
        raise InputError(f"{args.out}: can't write, is it open in Excel?") \
            from None
    counts = table["status"].value_counts()
    print(f"{args.out}: {len(table)} plants, {len(used)} of {len(markers)} "
          "markers used")
    print("  " + ", ".join(f"{s} {counts.get(s, 0)}" for s in STATUSES))
    n_pick = table["pick"].notna().sum()
    print(f"  {n_pick} picked")
    if n_pick < cfg["picks"]["number"]:
        warn(f"asked for {cfg['picks']['number']} picks, only {n_pick} plants "
             "qualify")



… (the rest is in the original file)
```

## README.md

[Open the file](output/README.md) · text, 6 KB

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
