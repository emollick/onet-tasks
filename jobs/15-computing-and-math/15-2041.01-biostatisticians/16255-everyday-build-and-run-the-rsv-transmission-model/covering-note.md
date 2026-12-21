The run workbook and its script are complete, and all section 8 checks passed. The model puts all three campuses at or near their peak now and declining through the holidays. A separate re-implementation of the model gave matching estimates and closely matching census projections.

| Campus | Census 5 Dec | Peak median (BASE) | Median reaches Level 2 | Chance of Level 2 on at least one night (BASE / NOBREAK) | Median falls below Level 1 (BASE / NOBREAK) |
|---|---|---|---|---|---|
| Kirkwood | 51 | 60 | 7 Dec | 0.94 / 0.95 | 4 Jan / 10 Jan |
| Perimeter North | 36 | 42 | Not reached | 0.79 / 0.81 | 4 Jan / 10 Jan |
| South Fulton | 7 | 13 | Not reached | 0.85 / 0.87 | 3 Jan / 6 Jan |

No campus median reaches Level 3. Kirkwood has about an even chance of reaching it on at least one night (0.53 / 0.55).

**For Tuesday's decisions**
- **Kirkwood:** Agency staff approved on 15 December would arrive about 22 December, after the projected plateau of 9 to 20 December. The chance of being at or above Level 2 on a given night is 0.53 on 22 December and 0.23 by 2 January. Without a school-break effect it is 0.56 and 0.39.
- **South Fulton:** The extract shows 18 RSV patients on both 7 and 8 December, already above Level 2 (16). The model's medians for those nights are 11 and 12. The specification excludes these partial days from the projection, so use the live census here.
- **Kirkwood's current census:** It had at least 55 on 8 December, plus one patient outside the model's case definition. That puts it at about Level 2 (56) now.
- **If the winter break does not slow spread:** The peaks stay the same, but the decline is slower. On 2 January the Kirkwood median is 51 instead of 45.
- **"At least one night" figures:** These cover the whole six weeks. For holiday schedules, use the nightly probabilities in Census_Daily.

**How far to trust it**
- **Thanksgiving week:** Infant admissions were well above the fit (143 against 104). Leaving that count out lowers the Kirkwood peak by 4 to 5 patients, close to the Level 2 line.
- **Last week's test:** The same model fitted to data through 1 December projected a system census of 121 for 5 December, and 94 was observed. That is near the bottom of its 80% range (92 to 147).
- **True uncertainty is wider than the intervals show:** They leave out error in the fixed inputs, campus shares and length-of-stay estimates.

**Before you issue it and for next week**
- Please fill in "Prepared by" on Run_Info; I left it marked for completion.
- I chose the run ID, 20,000 draws and the seed; all three are recorded on Run_Info.
- Next week's run needs week 2027-03 added to the Calendar and Immunization sheets of the fixed-inputs file. The script stops with a message until it is there.
- Run note 10, which covers the Thanksgiving and last-week tests, was typed in for this run. The script won't repeat it unless you supply it again with `--add-note`.

Files are in /work/output:
- RSV_model_run_2026-48.xlsx
- rsv_model_v3_run.py
