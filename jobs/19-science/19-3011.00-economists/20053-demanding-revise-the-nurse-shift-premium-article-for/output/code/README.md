# Code for JAHLE-2026-0117, revision 1

`analysis.py` produces every number, table, and figure in the revised paper, the online
appendix, and the response to referees.

## Run it

    python analysis.py --panel rn_unit_quarter_panel_2020Q3_2025Q3.csv \
                       --workbook SPP_program_workbook.xlsx --out results

Python 3.10 or later with numpy, pandas, scipy, matplotlib, and openpyxl. A full run takes
3 to 10 minutes. The seed is fixed, so results repeat exactly. `--reps 200` gives a quick run
with slightly different standard errors.

The panel and workbook are not included. They may not leave Strathmoor systems (terms of use
DG-24-112). Outside researchers may apply to the Strathmoor Health Data Governance Office for
supervised on-site access. Replacement costs ($56,300 and $8,400) come from the Corporate
Finance memo of October 8, 2025, and are set at the top of the program.

The program stops if the data fail any check in section 1: the headcount identity, the
departure types summing to the total, the workbook's 2022 rates and ranks matching the panel,
and go-live dates matching.

## Where each result comes from

| Exhibit | Output file | Section of analysis.py |
|---|---|---|
| Table 1 | `table1_characteristics.csv` | 11 |
| Figure 1 | `figure1_selection.png` | 4, 12 |
| Table 2 | `table2_effects_all_designs.csv` | 5 |
| Figure 2 | `figure2_event_study.png`, `event_study_*.csv` | 6, 12 |
| Table 3, panel A | `table3_elasticity.csv` | 9 |
| Table 4 | `table4_cost.csv` | 10 |
| Tables A1, A2, A4 | `appendix_robustness.csv`, `table2_effects_all_designs.csv`, `results.json` | 5, 8 |
| Table A3 | `results.json` (`main`, `pooled`) | 5, 7 |
| Tables A5, A6 | `results.json` (`lines`, `placebo`, `rd`) | 4, 8 |
| Table A7 | `results.json` (`main`) | 5 |
| Figures A1, A2 | `figureA1_by_wave.png`, `figureA2_transfers.png` | 6, 12 |
| Submitted estimates and bridge to the new ones | `results.json` (`replication`, `submitted_event`) | 3 |
| Other numbers quoted in the text | `results.json` | all |

Table 3, panel B, is taken from published papers and is not computed.

## Confidentiality

The output holds aggregates only. No hospital-level estimate is written, and the program stops
if any point in Figure 2 or Figure A1 rests on fewer than 10 events.
