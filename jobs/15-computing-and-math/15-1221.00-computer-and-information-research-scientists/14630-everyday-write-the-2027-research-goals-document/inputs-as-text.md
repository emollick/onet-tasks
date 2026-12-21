# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2027\_company\_goals.pdf

[Open the file](inputs/2027_company_goals.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Berryessa Sorting Systems, 2027 company goals, approved December 3, 2026. Internal.
Page 1
Berryessa Sorting Systems
2027 company goals
From: Lawrence Alvarez, CEO
To: All department heads
Date: December 4, 2026
The board approved these goals yesterday. We finish 2026 with more than 40 new machines in the
field, the best almond detector we have ever shipped and a service team that is stretched thin. Next
year we launch the Model 820, step into one new crop and stop spending so many of Robert's
hours on setup.
Each department now writes its own goals to match. Please bring them to leadership staff on
Thursday, December 17. Goals 1 to 3 are the ones the year will be judged on. If your plan is full
after those, that is fine with me.
The five goals
No.
Goal
How we will know
Lead
1
Launch the Model 820 for
almonds.
Pilot machines running at two customers by June
7. General release September 1. Machines meet
the requirements in Attachment A.
Regina Castro
2
Enter in-shell walnuts. We sort
shelled walnuts today. In-shell is a
new market for us.
Two 640 trial machines running at growers through
the 2027 harvest, and at least one of them converts
to a purchase by December 31. Requirements in
Attachment B.
Regina Castro
3
Halve the time it takes to set up
a machine.
Median on-site tuning time of 12 hours or less, for
all new installs commissioned July through
December, every commodity.
Robert Garrett
4
Raise gross margin from 41% to
44%.
Full-year figure. The largest single piece is the
820's smaller computer module, which saves
$1,150 a machine.
Regina Castro,
with
Operations
5
Grow service contracts.
Share of installed machines under contract up from
38% to 50%. Customers tell us they would pay for
a warning before performance slips.
Robert Garrett
Two things we decided against for 2027. We will not start a second crop program alongside in-shell
walnuts, and we will not redesign the 640.
Headcount is fixed at the numbers already approved, including the one open position in Research.
Lawrence

--- page 2 of 2 ---
Berryessa Sorting Systems, 2027 company goals, approved December 3, 2026. Internal.
Page 2
Attachment A. Model 820 requirements that involve Research
Taken from the 820 product requirements, release C, November 20, 2026.
Ref
Requirement
Value
820-R14
Belt speed at rated throughput
5.0 m/s
820-R15
Distance from camera scan line to air nozzles
400 mm
820-R16
Image capture and transfer, worst case
28 ms
820-R17
Valve command to air at the nozzle, worst case
18 ms
820-R18
Timing reserve
4 ms
820-R19
Detector time per frame, 99th percentile, all processing included
Must fit in what R14 to
R18 leave
820-R20
Computer module
Orin NX 16GB
820-R31
Glass and stone detection, pooled, at no more than 1.0% false rejects,
almonds
98.0% or better
820-R32
Shell fragment detection at no more than 1.0% false rejects, almonds
92.0% or better
820 date
Milestone
May 14, 2027
Pilot software freeze. The detector that goes to pilot must meet R19, R31 and R32 by
this date.
June 7, 2027
Pilot machines running at two almond customers
August 6, 2027
General release software freeze. Fixes only after this.
September 1, 2027
General release
Attachment B. In-shell walnut trial requirements
Agreed with the two growers in November. Trials run on the Model 640 with its current AGX Orin
computer and a SWIR camera added.
Ref
Requirement
Value
W-1
Mold and insect damage detection, pooled, at no more than
2.0% false rejects
90.0% or better on our own frozen
test set before the trial starts
W-2
Software on both trial machines
August 27, 2027
W-3
Trial period
September 13 to November 12,
2027
W-4
Written results to both growers
December 3, 2027
```

## 2027\_team\_ideas.docx

[Open the file](inputs/2027_team_ideas.docx) · Word document, 39 KB

**2027 ideas from the Research team**

Collected by Marisol Murphy, December 2 to 9, 2026. Lightly edited. Person-weeks are in the capacity workbook.

These are in the order I got them. The person-week numbers are the authors' own and include help from other people in the group.

##### I-1 Almond detector for the 820

*Luz Fields.* Keep going on the 6.x line until it meets the 820 numbers for glass, stone and shell. Half of what we still miss in shell is thin edge-on fragments, and most missed glass is clear glass lying flat on the belt. Both look fixable with two-frame input and harder training samples. I can have a release candidate by the end of April, before the software freeze.

##### I-2 Fit the detector on the Orin NX

*Jose Sorensen.* 6.1 runs on the NX today, but it is too slow for the 820. The half-width student model from November is fast enough, I think, but gives up too much shell. The plan is to prune less, distill from the full model and move the crop step onto the GPU. Has to land together with I-1, since Luz changing the input changes my timing.

##### I-3 ALM-T5, a bigger almond test set

*Luz Fields.* T4 is thin on glass and stone. I'd collect and label about 600 more glass and stone pieces, add them to T4, freeze it as T5 and re-run 6.1 on it. Labeling goes to the usual outside service. Mid-February if we start right after New Year.

##### I-4 SWIR for in-shell walnuts

*Aaron Ferguson.* Mold under the shell hardly shows in RGB and NIR. The November run with SWIR added was only on part of the set, but mold moved a lot. I need to capture the rest of WAL-T2 in SWIR, train the fused model properly and calibrate the cameras on the two trial machines. We own one SWIR camera. The vendor is quoting 14 weeks on a second, so a PO in January gets it here around early May. I'm out from August 30 for twelve weeks, so anything after that needs someone else.

##### I-5 Self-calibration for every install

*Bradley Vandenberg.* v1 did well at the four almond sites this fall. First step is packaging it so any field tech can run it, in the 640 release planned for June. Then v2, which covers walnuts, pistachios and dried fruit. v1 assumes almond color and does nothing useful for them. v2 would be out in September. The rest of the year is fixing what the techs find. I'm half on loan to the 820 mechanical team until the end of June, so this can't start before Q2.

##### I-6 Set thresholds from the first hour of product

*Alan Oliver.* Techs still set reject thresholds by hand, one class at a time. The machine could pick the hundred or so images it is least sure of in the first hour, have the tech label them, and set the thresholds from that. A good first job for the new hire. First version with Field Service in September, finished by year end.

##### I-7 Walnut harvest trials

*Bradley Vandenberg.* Somebody has to be with the two trial machines through harvest, collect misses and report how they did. Mid-September to mid-November. Happy to lead it.

##### I-8 Drift alerts

*Jose Sorensen.* Watch the score distribution on each machine and warn Field Service when it shifts, before the customer calls. Lamp aging and dirty windows are the usual causes. Robert's team would pilot it on ten machines in Q4. Useful for the service contracts.

##### I-9 Pistachio open and closed shell

*Luz Fields, for Robert Garrett.* Robert has two customers asking. The pistachio machines we sell today still use the old rule-based color sorting. Our almond model does badly on pistachios as it stands (see the September run), and there is no frozen test set. It would be a real project from scratch.

##### I-10 Self-supervised pretraining

*Luz Fields.* We have three years of unlabeled belt images, about 60 million frames. Pretraining one backbone on them could cut the labels we need for each new crop. Full version is the estimate in the workbook. A small version would be one backbone, almonds and walnuts only, about 12 person-weeks any time after the 820 work.

##### I-11 Learned ejector timing

*Bradley Vandenberg.* Pieces bounce and roll between the camera and the air jets. A small model predicting where each piece will be could cut the good product lost with each reject. I like this one a lot, but nobody has asked for it.

##### I-12 Invention disclosures and one paper

*Alan Oliver.* We filed one disclosure out of two this year. The second, on self-calibration, is half written. The glare normalization paper is also sitting there. Small, steady effort.

## Research\_Planning\_Guide\_rev5.docx

[Open the file](inputs/Research_Planning_Guide_rev5.docx) · Word document, 39 KB

**Research Planning Guide**

Rev. 5, November 2026. Kept by Marisol Murphy, Research Program Manager. Replaces Rev. 4 (October 2025).

#### 1. The goals document

Research writes one goals document a year. It closes out the old year and commits the group to the new one. The leadership staff approve it in December, and Regina and Marisol run the quarterly reviews from it. People outside the group read it, including Sales and Field Service, so it has to make sense to someone who has never opened the benchmark log.

Length is four to six pages. The layout is in section 6.

#### 2. Objectives and key results

- Three or four objectives for the year, each with two to four key results.

- Each objective says which company goal it serves. One objective may be the group's own.

- A key result is an outcome, not a task. "Run experiments on SWIR" is a task.

- Each key result carries a baseline, a target, how it is measured, one named owner and a due date. If the thing does not exist yet, the baseline is "none".

- Nobody owns more than three key results. A new hire does not own one due in their first two quarters.

- Mark each key result Committed or Stretch. Committed means another department is planning around it, and we expect to score 1.0. Stretch means 0.7 would be a good year.

- Due dates are dates, not quarters, wherever a product or harvest date depends on them.

#### 3. Measurement

##### Detection results

- Quote detection rate at the false-reject ceiling. For a given run, take the threshold that gives the highest detection rate while the share of good product rejected stays at or under the ceiling. The ceiling is 1.0% for almonds and 2.0% for in-shell walnuts.

- When a key result covers more than one defect class, pool the objects. Do not average the class rates.

- Only runs of record on a frozen test set count. Development runs are useful for judging what is possible, but they are never a baseline or a result.

- The baseline is the latest run of record, on the hardware the work will ship on.

- If a test set is replaced, the baseline model is re-run on the new one and progress is counted from the re-run. The target does not move.

##### Is the test set big enough? (new in Rev. 5)

We have claimed half-point gains on a few hundred objects, and that has to stop. For each detection key result, work out the 95% Wilson interval at the target rate with the number of objects in the test set. Its half-width must be no more than half the gain being claimed (target minus baseline). If it is wider, the plan has to include growing the test set before the result is due.

##### Field results

Commissioning effort is the median of tuning_hours in the Field Service log. Count new installs only. Relocations and season re-tunes are a different job. Compare like periods: July to December against July to December.

#### 4. Closing out the old year

- Numeric key results score (result - baseline) / (target - baseline), held between 0 and 1.

- Milestones score 1.0 if done by the due date, 0.7 if done in the quarter after, and 0 otherwise.

- Counts score as a share of the target.

- Round each key result score to one decimal. An objective's score is the plain average of its key results, rounded to one decimal.

- Use the last run of record on or before November 30.

- Anything under 0.7 is carried over, reworked or dropped. Say which, and why.

#### 5. Capacity

Plan in person-weeks, by quarter. Available person-weeks for one person are weeks on payroll, less weeks out, times the share of time that belongs to Research.

- A new hire counts at half for the first quarter they are here. Interns count at half throughout.

- Goals may use up to 80% of available person-weeks in any quarter. The other 20% goes to product support and small experiments, and it always gets used.

- A proposal can be taken whole, cut down, moved or left out. Say what was left out, so nobody finds out in June.

#### 6. Layout

| **Section**                    | **What goes in it**                                                                                                                     |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Summary                    | Half a page at most. What we are committing to and what we need from others.                                                            |
| 2\. Close-out of the old year  | Table of key results with baseline, target, result and score. A line or two on each objective. What happens to the misses.              |
| 3\. Objectives and key results | One table per objective, with the items in section 2 of this guide. A short paragraph on why it matters and how we expect to get there. |
| 4\. Fit with company goals     | Which objective serves which company goal. If we do nothing for a goal, say so.                                                         |
| 5\. Capacity                   | Person-weeks available, the 80% limit and person-weeks planned, by quarter.                                                             |
| 6\. Not doing this year        | Each proposal left out or cut down, with the reason.                                                                                    |
| 7\. Dependencies and risks     | What we need from whom, and by when. What could go wrong and what we would do.                                                          |

#### Annex: columns in the benchmark log

| **Column**                     | **Meaning**                                                                                                         |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------|
| run_type                       | record = run of record on a frozen test set. dev = everything else.                                                 |
| class, n_class, n_detected     | Defect class, objects of that class in the test set, and how many were caught at this threshold.                    |
| threshold                      | Reject score cut-off. Each run is logged at seven.                                                                  |
| n_good, n_false_reject         | Good product pieces in the test set, and how many were rejected at this threshold. Same for every class in the run. |
| latency_p50_ms, latency_p99_ms | Detector time per frame on the listed hardware, pre- and post-processing included.                                  |

## benchmark\_runs\_2026.csv

[Open the file](inputs/benchmark_runs_2026.csv) · CSV table, 66 KB

| run\_id | run\_date | model\_tag | test\_set | run\_type | hardware | class | threshold | n\_class | n\_detected | n\_good | n\_false\_reject | latency\_p50\_ms | latency\_p99\_ms | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.30 | 268 | 260 | 36480 | 782 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.35 | 268 | 259 | 36480 | 585 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.40 | 268 | 257 | 36480 | 454 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.45 | 268 | 254 | 36480 | 339 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.50 | 268 | 251 | 36480 | 255 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.55 | 268 | 247 | 36480 | 194 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | glass | 0.60 | 268 | 243 | 36480 | 148 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.30 | 301 | 294 | 36480 | 782 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.35 | 301 | 292 | 36480 | 585 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.40 | 301 | 290 | 36480 | 454 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.45 | 301 | 287 | 36480 | 339 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.50 | 301 | 284 | 36480 | 255 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.55 | 301 | 279 | 36480 | 194 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stone | 0.60 | 301 | 274 | 36480 | 148 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.30 | 1240 | 1120 | 36480 | 782 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.35 | 1240 | 1097 | 36480 | 585 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.40 | 1240 | 1071 | 36480 | 454 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.45 | 1240 | 1041 | 36480 | 339 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.50 | 1240 | 1007 | 36480 | 255 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.55 | 1240 | 968 | 36480 | 194 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | shell | 0.60 | 1240 | 925 | 36480 | 148 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.30 | 690 | 641 | 36480 | 782 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.35 | 690 | 632 | 36480 | 585 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.40 | 690 | 621 | 36480 | 454 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.45 | 690 | 609 | 36480 | 339 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.50 | 690 | 595 | 36480 | 255 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.55 | 690 | 579 | 36480 | 194 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | stick\_hull | 0.60 | 690 | 561 | 36480 | 148 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.30 | 820 | 731 | 36480 | 782 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.35 | 820 | 712 | 36480 | 585 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.40 | 820 | 690 | 36480 | 454 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.45 | 820 | 664 | 36480 | 339 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.50 | 820 | 634 | 36480 | 255 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.55 | 820 | 601 | 36480 | 194 | 34.8 | 52.3 | 2026 goal baseline |
| R26-003 | 2026-01-14 | almond-det-5.2 | ALM-T3 | record | AGX Orin 64GB | insect\_damage | 0.60 | 820 | 564 | 36480 | 148 | 34.8 | 52.3 | 2026 goal baseline |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.30 | 268 | 261 | 36480 | 800 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.35 | 268 | 260 | 36480 | 616 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.40 | 268 | 258 | 36480 | 470 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.45 | 268 | 256 | 36480 | 354 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.50 | 268 | 254 | 36480 | 269 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.55 | 268 | 251 | 36480 | 202 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | glass | 0.60 | 268 | 248 | 36480 | 152 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.30 | 301 | 295 | 36480 | 800 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.35 | 301 | 293 | 36480 | 616 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.40 | 301 | 291 | 36480 | 470 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.45 | 301 | 289 | 36480 | 354 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.50 | 301 | 286 | 36480 | 269 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.55 | 301 | 283 | 36480 | 202 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stone | 0.60 | 301 | 279 | 36480 | 152 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.30 | 1240 | 1131 | 36480 | 800 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.35 | 1240 | 1111 | 36480 | 616 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.40 | 1240 | 1089 | 36480 | 470 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.45 | 1240 | 1063 | 36480 | 354 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.50 | 1240 | 1034 | 36480 | 269 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.55 | 1240 | 1000 | 36480 | 202 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | shell | 0.60 | 1240 | 963 | 36480 | 152 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stick\_hull | 0.30 | 690 | 651 | 36480 | 800 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stick\_hull | 0.35 | 690 | 641 | 36480 | 616 | 33.0 | 49.6 |   |
| R26-009 | 2026-02-25 | almond-det-5.3-rc1 | ALM-T3 | dev | AGX Orin 64GB | stick\_hull | 0.40 | 690 | 629 | 36480 | 470 | 33.0 | 49.6 |   |

… (466 more rows in the original file)

## field\_commissioning\_log.csv

[Open the file](inputs/field_commissioning_log.csv) · CSV table, 6 KB

| job\_no | site | town | commodity | model | job\_type | commissioned | sw\_release | self\_cal | visits | tuning\_hours | tech | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FS-411 | S301 | Hughson, CA | Almond | 640 | New install | 2025-07-07 | 9.0 | N | 3 | 36.5 | JV |   |
| FS-412 | S303 | Denair, CA | Almond | 640 | New install | 2025-07-14 | 9.0 | N | 2 | 24.5 | DM |   |
| FS-415 | S305 | Yuba City, CA | Walnut (shelled) | 640 | New install | 2025-07-16 | 9.0 | N | 2 | 26 | RO |   |
| FS-416 | S307 | Hughson, CA | Almond | 640 | New install | 2025-07-29 | 9.0 | N | 3 | 30.5 | TL |   |
| FS-419 | S309 | Arbuckle, CA | Almond | 640 | New install | 2025-07-30 | 9.0 | N | 2 | 22 | DM |   |
| FS-420 | S310 | Fowler, CA | Dried fruit | 440 | New install | 2025-08-15 | 9.0 | N | 2 | 25 | RO |   |
| FS-422 | S313 | Escalon, CA | Almond | 640 | New install | 2025-08-19 | 9.0 | N | 3 | 29 | TL |   |
| FS-423 | S315 | Ceres, CA | Almond | 640 | Relocation | 2025-08-19 | 9.0 | N | 1 | 12.5 | JV |   |
| FS-426 | S317 | Madera, CA | Almond | 640 | New install | 2025-08-29 | 9.0 | N | 3 | 35 | DM |   |
| FS-429 | S318 | Gridley, CA | Walnut (shelled) | 640 | New install | 2025-09-18 | 9.0 | N | 3 | 30 | KP |   |
| FS-431 | S320 | Chico, CA | Almond | 640 | New install | 2025-09-24 | 9.0 | N | 3 | 31 | JV |   |
| FS-433 | S322 | Orland, CA | Almond | 640 | New install | 2025-10-01 | 9.1 | N | 2 | 26 | KP |   |
| FS-436 | S324 | Linden, CA | Walnut (shelled) | 640 | New install | 2025-10-02 | 9.1 | N | 3 | 38 | TL |   |
| FS-439 | S326 | Lost Hills, CA | Pistachio | 640 | New install | 2025-10-08 | 9.1 | N | 3 | 34 | DM |   |
| FS-442 | S328 | Turlock, CA | Almond | 640 | New install | 2025-10-13 | 9.1 | N | 2 | 27.5 | JV |   |
| FS-444 | S331 | Newman, CA | Almond | 640 | New install | 2025-10-14 | 9.1 | N | 3 | 32 | DM |   |
| FS-446 | S332 | Newman, CA | Almond | 640 | New install | 2025-10-30 | 9.1 | N | 3 | 33.5 | KP |   |
| FS-448 | S334 | Madera, CA | Almond | 640 | New install | 2025-11-17 | 9.1 | N | 3 | 39 | TL |   |
| FS-450 | S337 | Turlock, CA | Almond | 640 | New install | 2025-11-20 | 9.1 | N | 3 | 44.5 | KP |   |
| FS-452 | S339 | Selma, CA | Dried fruit | 640 | New install | 2025-11-20 | 9.1 | N | 3 | 29.5 | DM |   |
| FS-454 | S340 | Linden, CA | Walnut (shelled) | 640 | New install | 2025-12-02 | 9.1 | N | 3 | 33.5 | TL |   |
| FS-456 | S342 | Lost Hills, CA | Pistachio | 640 | New install | 2025-12-02 | 9.1 | N | 3 | 37.5 | JV |   |
| FS-457 | S344 | Live Oak, CA | Dried fruit | 640 | New install | 2025-12-08 | 9.1 | N | 3 | 36 | DM | waited on product half a day (not counted) |
| FS-460 | S347 | Ceres, CA | Almond | 640 | New install | 2026-01-30 | 9.1 | N | 2 | 23.5 | RO | second visit for glass threshold |
| FS-463 | S348 | Yuba City, CA | Walnut (shelled) | 640 | New install | 2026-02-13 | 9.1 | N | 3 | 32.5 | TL |   |
| FS-466 | S351 | Kingsburg, CA | Dried fruit | 440 | New install | 2026-02-25 | 9.1 | N | 3 | 33 | JV |   |
| FS-467 | S352 | Newman, CA | Almond | 640 | Relocation | 2026-03-02 | 9.1 | N | 1 | 8 | JV | waited on product half a day (not counted) |
| FS-468 | S354 | Newman, CA | Almond | 640 | New install | 2026-03-11 | 9.1 | N | 2 | 25 | TL | customer changed variety mid-week |
| FS-469 | S357 | Terra Bella, CA | Pistachio | 640 | New install | 2026-04-02 | 9.1 | N | 3 | 35 | DM |   |
| FS-470 | S358 | Madera, CA | Almond | 640 | New install | 2026-04-03 | 9.1 | N | 3 | 34 | KP |   |
| FS-471 | S360 | Madera, CA | Almond | 640 | New install | 2026-04-13 | 9.1 | N | 2 | 27 | JV |   |
| FS-473 | S363 | Terra Bella, CA | Pistachio | 640 | New install | 2026-04-27 | 9.2 | N | 3 | 30.5 | RO |   |
| FS-475 | S364 | Turlock, CA | Almond | 640 | New install | 2026-04-28 | 9.2 | N | 2 | 21 | KP | waited on product half a day (not counted) |
| FS-476 | S367 | Gridley, CA | Walnut (shelled) | 640 | New install | 2026-05-01 | 9.2 | N | 2 | 24 | TL |   |
| FS-477 | S369 | Hamilton City, CA | Walnut (shelled) | 640 | New install | 2026-05-05 | 9.2 | N | 3 | 29 | RO |   |
| FS-479 | S371 | Shafter, CA | Almond | 640 | New install | 2026-05-15 | 9.2 | N | 2 | 26.5 | JV | lamp swap first day |
| FS-480 | S373 | Chowchilla, CA | Almond | 640 | Relocation | 2026-05-22 | 9.2 | N | 1 | 9 | DM | waited on product half a day (not counted) |
| FS-483 | S375 | Ceres, CA | Almond | 640 | New install | 2026-05-28 | 9.2 | N | 2 | 28 | KP |   |
| FS-485 | S377 | Newman, CA | Almond | 640 | New install | 2026-06-11 | 9.2 | N | 3 | 31 | DM |   |
| FS-486 | S379 | Madera, CA | Almond | 640 | Relocation | 2026-06-12 | 9.2 | N | 1 | 14 | TL | waited on product half a day (not counted) |
| FS-487 | S380 | Shafter, CA | Almond | 640 | New install | 2026-06-16 | 9.2 | N | 3 | 29.5 | DM |   |
| FS-490 | S383 | Kingsburg, CA | Dried fruit | 640 | New install | 2026-06-18 | 9.2 | N | 2 | 26 | TL |   |
| FS-492 | S384 | Linden, CA | Walnut (shelled) | 640 | New install | 2026-07-08 | 9.2 | N | 2 | 25.5 | TL |   |
| FS-495 | S387 | Yuba City, CA | Walnut (shelled) | 640 | New install | 2026-07-14 | 9.2 | N | 2 | 27 | TL |   |
| FS-496 | S388 | Salida, CA | Almond | 640 | New install | 2026-07-16 | 9.2 | N | 2 | 27.5 | DM |   |
| FS-499 | S391 | Newman, CA | Almond | 640 | New install | 2026-07-22 | 9.2 | N | 2 | 27 | KP |   |
| FS-501 | S392 | Shafter, CA | Almond | 640 | New install | 2026-07-23 | 9.2 | N | 2 | 26 | TL |   |
| FS-503 | S395 | Escalon, CA | Almond | 640 | Season re-tune | 2026-07-23 | 9.2 | N | 1 | 8.5 | JV |   |
| FS-504 | S397 | Salida, CA | Almond | 640 | New install | 2026-07-27 | 9.2 | N | 3 | 34.5 | DM |   |
| FS-505 | S399 | Linden, CA | Walnut (shelled) | 640 | New install | 2026-07-27 | 9.2 | N | 3 | 29 | TL |   |
| FS-506 | S401 | Firebaugh, CA | Pistachio | 440 | New install | 2026-07-27 | 9.2 | N | 2 | 28 | JV | lamp swap first day |
| FS-507 | S402 | Orland, CA | Almond | 640 | New install | 2026-07-30 | 9.2 | N | 3 | 30 | JV |   |
| FS-509 | S404 | Orland, CA | Almond | 640 | Season re-tune | 2026-08-12 | 9.2 | N | 1 | 7 | JV |   |
| FS-510 | S407 | Firebaugh, CA | Pistachio | 440 | New install | 2026-08-20 | 9.2 | N | 3 | 32 | JV |   |
| FS-513 | S409 | Stockton, CA | Walnut (shelled) | 640 | Season re-tune | 2026-08-20 | 9.2 | N | 1 | 6.5 | JV |   |
| FS-516 | S411 | Ceres, CA | Almond | 640 | Season re-tune | 2026-08-24 | 9.2 | N | 1 | 5.5 | JV |   |
| FS-518 | S412 | Denair, CA | Almond | 640 | New install | 2026-08-25 | 9.2 | N | 2 | 28.5 | DM | customer changed variety mid-week |
| FS-521 | S414 | Hamilton City, CA | Walnut (shelled) | 640 | Season re-tune | 2026-08-25 | 9.2 | N | 1 | 9 | KP |   |
| FS-523 | S416 | Wasco, CA | Almond | 640 | New install | 2026-08-26 | 9.2 | N | 2 | 24.5 | RO |   |

… (16 more rows in the original file)

## research\_capacity\_2027.xlsx

[Open the file](inputs/research_capacity_2027.xlsx) · Excel workbook, 10 KB

**Sheet: Availability 2027**

| Research availability 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks out = company holidays, planned vacation and leave. Share = part of the working week that belongs to Research. MM, Dec 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | Role | Q1 wks on payroll | Q1 wks out | Q1 share | Q2 wks on payroll | Q2 wks out | Q2 share | Q3 wks on payroll | Q3 wks out | Q3 share | Q4 wks on payroll | Q4 wks out | Q4 share | Note |
| Alan Oliver | Research lead | 13 | 1 | 0.4 | 13 | 1 | 0.4 | 13 | 2 | 0.4 | 13 | 3 | 0.4 | Rest is management, patents and customer visits |
| Luz Fields | Senior scientist, detection | 13 | 1 | 1 | 13 | 1 | 1 | 13 | 3 | 1 | 13 | 2 | 1 |   |
| Aaron Ferguson | Scientist, imaging and spectral | 13 | 1 | 1 | 13 | 1 | 1 | 13 | 6 | 1 | 13 | 9 | 1 | Parental leave Aug 30 to Nov 19 (5 wks in Q3, 7 in Q4) |
| Jose Sorensen | Senior engineer, embedded inference | 13 | 1 | 0.8 | 13 | 2 | 0.8 | 13 | 2 | 0.8 | 13 | 2 | 0.8 | One day a week with Platform Software for 640 releases |
| Bradley Vandenberg | Scientist, calibration and controls | 13 | 2 | 0.5 | 13 | 1 | 0.5 | 13 | 2 | 1 | 13 | 2 | 1 | Half on loan to 820 mechanical team to June 30 |
| New hire (req 26-041) | Scientist, machine learning | 0 | 0 | 0 | 12 | 0 | 1 | 13 | 1 | 1 | 13 | 2 | 1 | Offer accepted, starts Apr 5. 12 weeks in Q2. |
| Summer intern | Intern | 0 | 0 | 0 | 3 | 0 | 1 | 9 | 0 | 1 | 0 | 0 | 0 | Jun 14 to Sep 3 |

**Sheet: Idea estimates**

| Person-weeks by idea |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Authors' estimates. Text of each idea is in 2027\_team\_ideas.docx |   |   |   |   |   |   |   |
| ID | Idea | Author | Q1 | Q2 | Q3 | Q4 | Total |
| I-1 | Almond detector for the 820 | Luz Fields | 13 | 12 | 0 | 0 | 25 |
| I-2 | Fit the detector on the Orin NX | Jose Sorensen | 10 | 8 | 0 | 0 | 18 |
| I-3 | ALM-T5, a bigger almond test set | Luz Fields | 5 | 0 | 0 | 0 | 5 |
| I-4 | SWIR for in-shell walnuts | Aaron Ferguson | 6 | 14 | 8 | 0 | 28 |
| I-5 | Self-calibration for every install | Bradley Vandenberg | 0 | 6 | 10 | 6 | 22 |
| I-6 | Set thresholds from the first hour of product | Alan Oliver | 0 | 0 | 8 | 8 | 16 |
| I-7 | Walnut harvest trials | Bradley Vandenberg | 0 | 0 | 4 | 6 | 10 |
| I-8 | Drift alerts | Jose Sorensen | 0 | 0 | 6 | 8 | 14 |
| I-9 | Pistachio open and closed shell | Luz Fields | 0 | 0 | 10 | 14 | 24 |
| I-10 | Self-supervised pretraining (full version) | Luz Fields | 0 | 8 | 12 | 10 | 30 |
| I-11 | Learned ejector timing | Bradley Vandenberg | 4 | 6 | 6 | 4 | 20 |
| I-12 | Invention disclosures and one paper | Alan Oliver | 1 | 0 | 2 | 2 | 5 |
|   | All ideas |   | 39 | 54 | 66 | 58 | 217 |

## research\_goals\_tracker\_2026.xlsx

[Open the file](inputs/research_goals_tracker_2026.xlsx) · Excel workbook, 8 KB

**Sheet: 2026 goals**

| Research goals 2026: tracker |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quarterly notes by key result owners. Year-end result and score to be filled at close-out. Last edited Dec 9, 2026, MM |   |   |   |   |   |   |   |   |   |   |   |
| KR | Key result | Baseline (Jan 2026) | Target | Due | Owner | Q1 note | Q2 note | Q3 note | Q4 note | Year-end result | Score |
| O1 | Catch more foreign material in almonds on the 640 |   |   |   |   |   |   |   |   |   |   |
| 1.1 | Glass and stone detection (pooled), almonds, 640 | 95.1% on ALM-T3 (R26-003) | 97.0% | 2026-11-30 | Luz | 5.3-rc1 looks good | 5.3 shipped in 640 sw 9.2 | ALM-T3 retired in July: it shared near-duplicate frames with training data and read high. ALM-T4 frozen July 6. 5.2 re-run on it as R26-027. | 6.1 is the final model for the year |   |   |
| 1.2 | Shell fragment detection, almonds, 640 | 84.0% on ALM-T3 (R26-003) | 90.0% | 2026-11-30 | Luz |   | Thin edge-on pieces still the problem | Same test set change as 1.1 | Better again in 6.1, not there yet |   |   |
| 1.3 | Detector p99 latency on AGX Orin, 640 | 52 ms | 35 ms | 2026-11-30 | Jose |   | 47 with 5.3 | New backbone in 6.0 | Post-processing moved to GPU in 6.1 |   |   |
| O2 | Make new machines quicker to set up |   |   |   |   |   |   |   |   |   |   |
| 2.1 | Median tuning hours, new almond installs, Jul to Dec | 31.0 h (Jul to Dec 2025) | 20.0 h | 2026-12-31 | Bradley |   |   | Self-cal v1 to Field Service Aug 28 | Robert says no more almond installs booked this year |   |   |
| 2.2 | New-install sites commissioned with self-calibration | 0 | 6 sites | 2026-12-31 | Bradley | Bench rig working | Delayed by 820 loan | First site in September | Two sites slipped to January when the customers moved their dates |   |   |
| O3 | Be ready to decide on in-shell walnuts |   |   |   |   |   |   |   |   |   |   |
| 3.1 | Freeze WAL-T2 with at least 40,000 good nuts and 1,500 defects | none | Done | 2026-09-30 | Aaron | Trays designed | Collecting with two growers | Frozen September 4. 41,208 good, 1,800 defects. |   |   |   |
| 3.2 | Go or no-go on SWIR imaging for in-shell walnuts | none | Decision made | 2026-06-30 | Aaron | Camera on loan from vendor | Loan camera failed in May, replacement took five weeks | Go decision August 19 with Regina. Camera bought. | First fused model run in November |   |   |
| 3.3 | Invention disclosures filed with counsel | 0 | 2 filed | 2026-12-31 | Alan |   | Glare normalization filed June 11 |   | Self-calibration disclosure half written, will not make year end |   |   |

**Sheet: 2025 (closed)**

| Research goals 2025: closed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Approved at leadership staff December 11, 2025 |   |   |   |   |   |   |
| KR | Key result | Baseline | Target | Result | Score | Close-out note |
| O1 | Replace the rule-based almond classifier |   |   |   | 0.8 |   |
| 1.1 | Shell fragment detection, almonds (ALM-T3) | 71.5% | 85.0% | 84.0% | 0.9 | 5.2 shipped in 640 sw 9.1 |
| 1.2 | Detector running on every 640 built after July 1 | none | Done by Jul 1 | Done Jul 24 | 0.7 | Waited on modules |
| O2 | Know what sets installation time |   |   |   | 0.8 |   |
| 2.1 | Field Service log capturing tuning hours for every job | none | Done by Jun 30 | Done Jun 27 | 1 |   |
| 2.2 | Tuning time explained by cause, installs studied | 0 | 20 | 12 | 0.6 | Carried into the 2026 self-calibration work |
| O3 | Look beyond almonds |   |   |   | 0.7 |   |
| 3.1 | Written comparison of in-shell walnut, pistachio and raisin | none | Done by Sep 30 | Done Oct 22 | 0.7 | Walnut picked |
