# tap_counts.py

Counts sulfate reducers, methanogens and other sulfide makers at each tap, per mL, g or cm2, and works out the change from the round before. Works for any client. Opens the database read-only.

## Run it

Needs Python 3.9+ and pandas. Keep `tap_counts.py`, `bug_list.csv` and `tap_tags.csv` in one folder.

    python tap_counts.py --db sbm_lab.sqlite --client PBM --rounds Q3-25 Q4-25 Q1-26 --out PBM.csv
    python tap_counts.py --db sbm_lab.sqlite --client CBR --rounds Q4-25 Q1-26       --out CBR.csv

- `--rounds all` means every quarterly round. Special trips (`SLUG-PRE SLUG-POST`) also work.
- Quarterly rounds are compared with the quarterly round before, even if you did not ask for that one. Special trips are compared with the trip just before.
- **Read what it prints.** It lists the tenfold rises, the ones it could not call, new tags that may be re-tags, and suspicious names missing from the bug list.

## Before each quarter

1. Ask the client about tag changes and add them to `tap_tags.csv`. `same_spot` = `yes` joins the two tags into one tap; `no` keeps them apart.
2. If a name is flagged as missing, add it to `bug_list.csv`. The `group` column takes `SRB`, `METHANOGEN`, `OTHER_SULFIDE` or `NOT_COUNTED`.

## Reading the CSV

Each group (`srb`, `methanogen`, `other_sulfide`) has five columns:

| column | meaning |
|---|---|
| `_per_unit` | the number. `per_unit` says mL, g or cm2 |
| `_note` | why the number is or isn't there |
| `_change_x` | this round divided by the round in `compared_with` |
| `_rose_tenfold` | YES, NO, CANNOT TELL, FIRST ROUND or NO SAMPLE |
| `_change_note` | what was compared, or why it could not be |

Codes at the start of the notes:

| code | meaning |
|---|---|
| OK | good number. The note names the test: 16S, or the dsrA or mcrA gene |
| NOT_DETECTED | tested and not found |
| NOT_MEASURED | the test used that round cannot see this group. Not the same as zero |
| BACTERIA_ONLY | archaea matter at this tap and the test missed them. The note gives the bacterial part |
| BELOW_BLANK | sample reads under 10x its extraction blank |
| REJECTED | bottle arrived warm or late with no preservative |
| NOT_SAMPLED | no bottle from this tap that round |
| NO_LIBRARY / NO_QPCR | sequencing or qPCR missing or failed |
| DIFFERENT_SAMPLE | swab against debris, for example. Units do not match |
| NEW_TAP | nothing earlier from this spot |
| NO_LIKE_FOR_LIKE | the two rounds have no test in common |

The other columns show the working: sample, lab flags, dilutions, totals, reads, gene tests, ATP, and the names behind each count.

## How it counts

- **Bacteria:** TBAC copies per unit x (the group's bacterial reads / all bacterial reads).
- **Archaea:** TARC copies per unit x (the group's archaeal reads / all archaeal reads). The two are added.
- Per-unit math is SOP-07 section 4, mean of the wells, void plates left out.
- Taxonomy is SBM_2025b. ASVs never re-classified fall back to SILVA_132, and the bug list carries the old names.
- dsrA or mcrA stands in when the 16S primers could not see the group. A change is only worked out when both rounds used the same test.
- These are gene copies, not cells. A cell carries one to several 16S copies.

## Rules that are our judgment, not the SOP

All are at the top of the script.

| rule | setting | why |
|---|---|---|
| Inhibited wells | internal control more than 1 Cq late, or dead | Good wells are all within 0.5 and bad ones are all past 5, so the exact cutoff does not matter |
| Blank margin | 10x | Below that the blank is a real share of the count |
| Warm or late | above 10 C or over 72 h, unpreserved only | Every normal bottle came in under 7 C and 28 h |
| 27F/519R rounds | bacteria-only count accepted if archaea are under 10% of the group at that tap in later rounds, or the tap runs below 45 C | Archaeal sulfide makers on the list are heat lovers |

## Known limits

- The September 2025 round used different sequencing primers. At Palmetto Bend taps with no rise, sulfate reducers moved 0.8x to 1.6x across the change, so it does not explain a tenfold rise.
- Blanks were only run on TBAC. TARC, dsrA and mcrA are not checked against one. The blanks also used the PowerSoil kit, while water samples used PowerWater.
- Some undiluted wells read above the 10^7 top standard. They are used and flagged in `lab_flags`.
