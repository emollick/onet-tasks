# Forecast a power station lake's condition to 2036: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-2041.03-industrial-ecologists/16895-everyday-forecast-a-power-station-lakes-condition-to/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-2041.03-industrial-ecologists/16895-everyday-forecast-a-power-station-lakes-condition-to/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [PinOakLake\_forecast\_WY2027-2036.xlsx](output/PinOakLake_forecast_WY2027-2036.xlsx) · Excel workbook, 192 KB
- [PinOakLake\_forecast\_summary.docx](output/PinOakLake_forecast_summary.docx) · Word document, 327 KB

## The covering note the AI wrote with it

Doris,

The lake forecast for water years 2027 to 2036 is ready: the workbook with live formulas, and a three-page summary for the 14 January pack.

**What it says**

| Case | Algae | Submerged plants | Dissolved solids | Summer heat, average summer |
|---|---|---|---|---|
| As-is | Good | Good | Good | Poor |
| Plan | Fair 2029-30, most likely Poor from 2031 | Fair 2029-30, most likely Poor from 2031 | Good, still rising in 2036 | Poor 2027, Fair 2028-29, Good from 2030 |
| Plan with a dry spell | As the plan | As the plan | Fair from 2033 | As the plan, but Fair in the dry years 2032-33 |

- **Chlorophyll:** under the plan it reaches about 65 µg/L by 2036, against about 21 now. The method's 80 percent range is 51 to 83. Allowing for settling as well, it is about 47 to 92. Poor is the likely result, but high Fair is possible.
- **Fish:** from the winter of 2029-30, blue tilapia have some losses in a normal winter and heavy losses in a hard one. A hard winter also brings some losses of threadfin shad and red drum. No winter loss is expected for bass or catfish.
- **Hot summers:** a summer as hot as 2023 would still be Poor in 2028 or 2029, when bass would stop growing in the main lake. From 2030 it would be Fair.
- **Golden alga:** in the dry-spell case the water is salty enough for it from the winter of 2032-33. The drought causes that, not the plan.

**Worth knowing before the meeting**

- **There are two chlorophyll ranges.** Dennis's band covers differences between reservoirs, not how fast this lake will settle phosphorus from reclaimed water. The wider one allows a quarter either way on settling. That quarter is my judgment; the record cannot confirm it.
- **Nitrogen is not in the method.** Reclaimed water is low in nitrogen for its phosphorus. That favours cyanobacteria but could hold total algae below this forecast.
- **2029 and 2031 could be greener than the table shows.** Phosphorus is still climbing in those summers, so chlorophyll could be nearer 38 and 60 µg/L than 33 and 54. The classes do not change.
- **The check against 2019 to 2026 is a light test.** The misses are small, but most of the model was fitted to those years and no class changed in them. It does not test the move to Poor.
- **I added an as-is dry spell, which is not on Vikram's planning basis.** As-is also passes 1,000 mg/L in 2033 and peaks at about 1,240 in 2034, against about 1,210 under the plan. Under the plan the salt clears more slowly. I assumed the same dry-year release, 3,000 ac-ft; Vikram should confirm that.
- **The hard-winter result assumes Unit 3 keeps running.** It will be the only unit left. If it were off in a week like February 2021, shad losses would be heavy. This check is also not on the planning basis.

**One judgment call:** the method note doesn't say whether the water clarity fit uses logs. I used a straight line, which fits the regional reservoirs better. The log version gives the same classes.

Neither file names a preparer, so add that if the pack needs it.

Files are in output/:
- PinOakLake_forecast_WY2027-2036.xlsx
- PinOakLake_forecast_summary.docx
