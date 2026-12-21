Michelle,

The design memo, the workbook and the run files for the 2019 season are ready. The present-climate run can go on November 2. The changed-climate run can't start until Caleb builds its warmed input files.

**Recommendation.** I recommend a different set of runs from Sharon's. We would run 16 past seasons twice each, once as they happened and once with the average change from all 12 climate models added. Her three models would also be run on their own for four of those seasons, as a high-side case.

| | Sharon's 60 seasons | Recommended |
|---|---|---|
| Chance of showing a true 15% change, whole book | 46% | 91% |
| Core-hours, with the whole book covered (188,270 left) | about 280,000 | 168,100 |
| Disk (11.2 TB free) | not worked out | 7.0 TB |

- **Her cost figure:** The 1,700 core-hours per season came from a pilot grid that leaves out 40% of our liability. It also excluded the months of run-up the soil needs.
- **Schedule:** All runs finish by December 18, and Sharon gets the final result on February 5.
- **Model setup:** I used Priya's pilot P6. P4 scored better on 2019, but it resets the soil to observed conditions every three days, which would cancel part of the warming.
- **Limits:** The test is met for the book, not for the zones. The result may also not differ from zero, since the 2024 trial showed only +5%. The memo says both plainly.

**To settle before November 2**
1. **Warmed input files.** The code used for the 2024 warmed runs is not in the folder. Please ask Caleb on Monday whether he has it. The launch note says what the files must contain.
2. **"Present climate."** I took it as 1998–2025, to match the radar record. The CMIP6 summary starts from 1985–2014, so the monthly changes must be recomputed. Sharon is asked to object by October 30.

**What to know**
- I could not run WRF here. Caleb's first-season checks are the real test, and the other seasons wait on them.
- I added a short script that copies the run-up soil to the 3 km grid. It has been tested only on made-up files.
- The 91% rests on eight trial seasons with no West counties. We will recheck it after nine pairs.
- The 2019 radar counts in the pilot file and the 28-year record disagree for Central and East. It doesn't change the choice of setup, but someone should check the county file behind the record.
- Core-hours for the preparation jobs are my assumption, because the job records don't show any.

The memo lists Linda and Raymond as copied. Please decide whether Raymond should get it directly.

Everything is in `output/`; start with `HX27_design_memo_Hussain.docx`. The workbook is `HX27_design_workbook.xlsx`, and Caleb's files are in `run_files_2019/`.
