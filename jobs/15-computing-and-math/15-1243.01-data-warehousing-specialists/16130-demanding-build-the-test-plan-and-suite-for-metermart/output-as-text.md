# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_RC1\_Results\_and\_Go-Live.docx

[Open the file](output/Memo_RC1_Results_and_Go-Live.docx) · Word document, 38 KB

**Memo**

**To** Wanda Owens, Director of Data Operations

**From** Kai Tidwell, Data Warehouse Analyst

**Date** January 15, 2026

**Subject** MeterMart 3.0 RC1: test results and go-live date

**RC1 cannot go live on February 2. I recommend Monday, February 23.** RC1 has ten defects that can put a wrong figure in front of a client with nothing to show it (Severity 1) and one of Severity 2. The specification allows none.

**What I found**

Of 107 tests, 78 pass, 26 fail and 3 wait for a decision from you. The ordinary nightly load is sound: the three December nights agree in every table, and Opal's pack and all five Severity 1 incident tests pass. The faults appear when something is corrected, late or missing:

- **Site demand is wrong.** Estimates can still set the site peak, which is what Cranston complained about. D‑21 was built for meters only. Energy that solar sites send back is also added to their demand.

- **Corrections do not always reach the reports.** Evening corrections, late or corrected multipliers, withdrawn readings and corrected past peaks leave old totals in the day or month tables. With the 2024 Warwick error repeated (120 keyed for 12), our test month stays at 11,520 kWh after the correction and should be 1,152.

- **The last reading of a day can get the next day's multiplier.** Running December 3 again doubles one reading at Plainfield St Town Offices.

- **A site counts as complete when one of its meters sent nothing.**

- **A rejected batch leaves its meter changes behind.** After a failed re-run, an outdated meter file can also get in.

**Why February 23**

| **Step**                                                                                  | **Date**                |
|-------------------------------------------------------------------------------------------|-------------------------|
| Frank corrects the defects: 4 working days, with leave January 20 to 23                   | RC2 on Wed Jan 28       |
| Two years of history reloaded: 31 hours without a break. First window that fits after RC2 | Fri Jan 30 to Sun Feb 1 |
| Totals agreed; five nights side by side with 2.4; differences explained                   | Mon Feb 2 to Mon Feb 9  |
| Release Board                                                                             | Thu Feb 12              |
| Go-live. Monday, February 16, is Presidents' Day                                          | **Mon Feb 23**          |

Even a clean RC1 would have missed February 2, because the reload and the steps after it run past the January 29 Board. If the January 30 reload is missed or RC2 fails, the date becomes March 2. That is the last workable one: version 2.4 cannot read the new QMS files, and the last old one is for February 28.

**What I need from you**

1.  **By Friday, January 16: a rule for clock-change days.** The specification expects 96 readings every day, but March 8 has only 92. As written, all 44 sites would print "Data incomplete" for March in the first-quarter reports. I propose that we expect the readings the day really has (wording in section 8 of the plan). It must be in RC2; later, it costs another reload.

2.  **Tell the Board and the account team** that the date is February 23.

3.  **Ask QMS to keep sending the old layout** for a few weeks after February 28, in case we need March 2.

## MeterMart\_3.0\_Test\_Plan.docx

[Open the file](output/MeterMart_3.0_Test_Plan.docx) · Word document, 147 KB

Weybosset Utility Advisors, Inc.

**MeterMart 3.0 test plan**

Version 1.0, January 15, 2026. Prepared by Kai Tidwell for the Release Board and Opal Grant.

#### 1 Summary for the Release Board

**MeterMart 3.0 should go live on Monday, February 23, 2026, and not on February 2 as announced.** The first release candidate (RC1) does not meet the acceptance criteria. It has ten Severity 1 defects and one of Severity 2, and the specification allows none of either.

The announced date would have been missed even if RC1 had been clean. The first time the test server was free long enough for the history reload is January 16 to 20. The steps that must follow run past the Board of January 29, and the next release Monday after the following Board is February 9.

Three things fix the new date:

- Frank Gonzalez needs four working days for the corrections and is on leave from January 20 to 23. RC2 is due at the end of January 28.

- The reload takes just over 31 hours without a break. The only window it fits after January 28 and before February 6 is January 30 to February 1.

- Releases go out on Mondays when the office is open. The Monday after the February 12 Board is Presidents' Day.

**If the January 30 reload is missed, or RC2 has to be corrected again, go-live moves to March 2, the last workable date.** Version 2.4 reads only the old QMS layout (Rev D), and QMS sends the last such file for Saturday, February 28.

The Board is asked to meet on Thursday, February 12, at 10:00 and to sign acceptance criterion A‑6. One decision is needed well before then, from Wanda Owens by January 16: the rule for the two clock-change days (section 8).

#### 2 Schedule

(picture)

| **Date**                                         | **Step**                                                                                      | **Who**       | **Finished when**                                                                                        |
|--------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------|----------------------------------------------------------------------------------------------------------|
| Mon Jan 12 to Thu Jan 15                         | Test suite built and run on RC1                                                               | Kai           | Plan, suite and memo are with Wanda. Frank has the defect list by the close of Thursday                  |
| Fri Jan 16                                       | Decision on the clock-change days. D‑21 and the new decision entered in the log               | Wanda, Olga   | Frank has the decision on his first day of corrections                                                   |
| Fri Jan 16, then Mon Jan 26 to Wed Jan 28        | Corrections (4 working days; office closed Jan 19, Frank on leave Jan 20 to 23)               | Frank         | RC2 issued by the end of Jan 28                                                                          |
| Fri Jan 16, 18:00, to Sun Jan 18                 | Rehearsal reload with RC1. It does not count towards A‑4                                      | Kai           | Time for each month of history is measured and the rejects are listed (Tue Jan 20)                       |
| Thu Jan 29                                       | Whole suite on RC2, defects retested                                                          | Kai, Opal     | Exit code 0. If not, the reload does not start                                                           |
| **Fri Jan 30, 18:00, to Sun Feb 1, about 02:30** | Full history reload with RC2: 24 months in 31 h 12 min, then January 2026 in about 1 h 20 min | Kai           | All nights loaded. Database copied off TESTWH before noon on Sunday, when month-end jobs take the server |
| Mon Feb 2                                        | History totals agreed (A‑4)                                                                   | Opal          | Every difference has a known cause                                                                       |
| Mon Feb 2 to Fri Feb 6                           | Five side-by-side nights (A‑5). Loads at 02:00 on Feb 3, 4, 5, 6 and 7                        | Kai, Opal     | Both versions loaded on all five nights                                                                  |
| Tue Feb 3 to Thu Feb 5                           | Tests by hand, M‑01 to M‑05                                                                   | Opal          | Section 5 filled in                                                                                      |
| Mon Feb 9                                        | Differences explained                                                                         | Opal          | List complete, no open defect of Severity 1 or 2                                                         |
| Tue Feb 10, noon                                 | Papers to the Board                                                                           | Kai           | Results, totals, differences and defect list sent                                                        |
| Thu Feb 12, 10:00                                | Release Board (A‑6)                                                                           | Latoya, Wanda | Signed                                                                                                   |
| **Mon Feb 23, 06:00**                            | **Go-live**                                                                                   | Frank, Kai    | Section 5, step 5                                                                                        |
| Mon Mar 9                                        | First clock change checked (Sunday, Mar 8)                                                    | Opal          | 63 meters, none flagged short without cause                                                              |

##### Why the reload decides the date

Any later change to the load code means the reload is done again (A‑4). It has no restart point. These are the windows on TESTWH up to mid-February that are long enough. The weeknight windows (12 hours) and the weekend of January 23 to 26 (power work; 13 and 11 hours) are not.

| **Window**                         | **Length** | **Use**                                                                                                                     |
|------------------------------------|------------|-----------------------------------------------------------------------------------------------------------------------------|
| Jan 16, 18:00, to Jan 20, 06:00    | 84 hours   | Before any corrections are ready. Used for the rehearsal                                                                    |
| **Jan 30, 18:00, to Feb 1, 12:00** | 42 hours   | **The reload.** About 9 hours to spare. If it breaks off after about 03:00 on Saturday it cannot be finished in this window |
| Feb 6, 18:00, to Feb 9, 06:00      | 60 hours   | Fallback, leads to March 2                                                                                                  |
| Feb 13, 18:00, to Feb 17, 06:00    | 84 hours   | Too late: leads to March 9                                                                                                  |

##### What a delay does

| **If this happens**                                                                                                                                                                                                             | **Go-live**    |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| The side-by-side run starts late, but by Friday, Feb 6. It then ends on Feb 12, is explained on Feb 13, and goes to the Board of Feb 19                                                                                         | Still Feb 23   |
| RC2 is not ready for the Jan 30 window, the reload breaks off, or the suite finds a Severity 1 or 2 defect in RC2. Reload Feb 6 to 8, totals Feb 9, nights Feb 9 to 13, differences Feb 17 (office closed Feb 16), Board Feb 26 | Mar 2          |
| The fallback reload fails as well. Version 2.4 would then have no new data after Feb 28                                                                                                                                         | Mar 9 or later |

With go-live on March 2 the readings for Sunday, March 1, arrive in Rev F only. Version 3.0 would load them that morning, after the release. Both February 23 and March 2 leave time for the first-quarter reports (report job April 2, reports April 9).

#### 3 What is tested, and how

The tests follow specification v1.2, sections 3 to 6, as amended by decisions D‑01 to D‑20 and by D‑21, which Wanda approved by e-mail on January 8. Every rule in force has at least one test (Appendix A). R‑12 is withdrawn (D‑15) and has none.

| **Level**                    | **What it does**                                                                                                                                   | **Tests** | **Pass on RC1** | **Fail** | **Undecided** |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------|-----------------|----------|---------------|
| Unit (U-)                    | One load step by itself, on a small seeded warehouse                                                                                               | 36        | 34              | 2        |               |
| Integration (I-)             | Whole batches through the real load: rejection, rollback, replay, corrections, late meter changes, site demand, completeness                       | 40        | 20              | 20       |               |
| Regression, 2.4 pack (RG-)   | Opal's cases in the new file layout                                                                                                                | 14        | 14              | 0        |               |
| Regression, incidents (INC-) | The five Severity 1 incidents since January 2024, and four of Severity 2                                                                           | 9         | 8               | 1        |               |
| Whole nightly load (N-)      | The three December nights, and six made-up weeks for nine meters, compared table by table with a second calculation written from the specification | 5         | 2               | 3        |               |
| Clock change (Q-)            | Waiting for the decision in section 8                                                                                                              | 3         | 0               | 0        | 3             |
| **Total**                    |                                                                                                                                                    | **107**   | **78**          | **26**   | **3**         |

**The suite itself was checked.** Against a private copy of RC1 with the eleven defects corrected, all tests pass except the three that wait for a decision. Each defect was then put back by itself, and 45 other faults were planted one at a time; the suite caught every one. The private copy is not a fix and is not handed over.

**Environment.** The suite needs Python 3.11 and SQLite 3.39 or later and nothing else, runs in one to two minutes, and works on a copy of the build. It can run on TESTWH in any window or on a workstation. The reload and the side-by-side run need TESTWH.

**Not tested:** moving a meter between sites (not in 3.0, D‑06), and SiteBook and QMS themselves.

#### 4 The version 2.4 regression pack

Fourteen of the fifteen cases come forward under their old numbers. Nine keep their expected values. Five have new values because the rule changed, and one is retired. In all of them the interval start of Rev D has become the interval end of Rev F, with its UTC offset and a version number.

| **Case**                              | **Title**                                                                                                           | **2.4 expected**   | **3.0 expected**       | **Reason**                                                                             |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------|--------------------|------------------------|----------------------------------------------------------------------------------------|
| RG‑01, 02, 03, 07, 09, 10, 11, 12, 14 | Flat load, evening step, first interval, hourly meter, correction, solar, unknown meter, same file twice, leap year |                    | Unchanged              | In RG‑09 the correction now carries version 2                                          |
| RG‑04                                 | One hour missing                                                                                                    | count 96, complete | count 92, not complete | R‑21, R‑28, INC‑0139                                                                   |
| RG‑05                                 | Estimated spike                                                                                                     | peak 800 kW        | peak 320 kW            | D‑21: actual readings only                                                             |
| RG‑06                                 | Two meters, different peak times                                                                                    | site peak 1,040 kW | site peak 720 kW       | R‑36: the whole site in one interval                                                   |
| RG‑08                                 | Multiplier changed mid-month                                                                                        | 15,360 kWh         | 11,520 kWh             | R‑19: each day at its own multiplier                                                   |
| RG‑15                                 | G‑32 billing demand                                                                                                 | 300 kW             | 160 kW                 | D‑18: eleven months back. May 2024 is the twelfth. I‑27 tests a peak inside the eleven |
| RG‑13                                 | Manual adjustment file                                                                                              | +500 kWh           | Retired                | D‑03 drops adj.csv. I‑37 checks that the file is ignored                               |

#### 5 Working instructions

##### Step 1. Test a build (every build, Thu Jan 29 for RC2)

1.  Unzip the build into a new folder. Do not change anything in it.

2.  Run python run_tests.py --build \<folder\> from the suite folder. Results go to results/results\_\<release\>.csv.

3.  Filter the result column for anything other than PASS. If a logged defect is named, it is not fixed: tell Frank. If it says NEW, give it the next number in defects.csv and tell Frank and Kai the same day.

4.  Close a defect when all its tests pass. The build is accepted when the exit code is 0.

5.  When the clock-change decision is made, Kai sets short_day_rule in settings.json. From then on the Q- tests count like the others.

##### Step 2. Reload the history (Fri Jan 30, 18:00)

Use the same zip file that passed step 1. Start with an empty database (--init) and load every night in date order, January 1, 2024, to January 31, 2026. Stop at the first batch that is rejected and find out why. At 78 minutes a month, September 2024 should be done by 06:00 on Saturday and June 2025 by 18:00. If not, warn Wanda. Copy the database off the server before noon on Sunday.

##### Step 3. Agree the history totals (Mon Feb 2)

- etl_batch shows LOADED for each of the 731 days from January 1, 2024, to December 31, 2025, and nothing REJECTED.

- rej_interval is listed. Each NO_METER and BAD_VALUE row has an explanation.

- kWh and peak kW for each meter and month are compared with 2.4. A difference that would show in a report (1 kWh or 0.1 kW) is put down to a cause in the table below. One that fits no cause is a defect.

##### Step 4. Side-by-side nights (Mon Feb 2 to Fri Feb 6) and differences (Mon Feb 9)

On Monday evening first bring 3.0 up to date with the file for February 1. Both versions then load the same business date at 02:00, 2.4 from Rev D and 3.0 from Rev F. Compare them the next morning in the same way. These differences are expected:

| **Difference**                                           | **Cause**                                                                                     | **See**           |
|----------------------------------------------------------|-----------------------------------------------------------------------------------------------|-------------------|
| 2.4 says complete, 3.0 says incomplete                   | Missing readings no longer count                                                              | RG‑04             |
| Meter peak lower in 3.0                                  | An estimate no longer sets the peak                                                           | RG‑05             |
| Site peak lower in 3.0                                   | One interval for the whole site, not the sum of meter peaks; no estimates; no received energy | RG‑06, I‑28, I‑32 |
| kWh differ in a month with a multiplier change           | 3.0 uses the multiplier of each day                                                           | RG‑08             |
| G‑32 billing demand lower in 3.0                         | Eleven months back and not twelve; also any of the peak reasons above                         | RG‑15             |
| kWh differ by a round amount                             | Manual adjustment in 2.4                                                                      | RG‑13             |
| An older day differs after a correction or a resent file | 3.0 keeps the highest version, 2.4 the last file                                              | INC‑0134, I‑18    |

##### Tests by hand (Tue Feb 3 to Thu Feb 5)

| **No.** | **Rule**   | **What to do**                                                                             | **Passes when**                                                                             |
|---------|------------|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| M‑01    | R‑38, D‑08 | Run the report pack on the 3.0 month tables for one complete and one incomplete site-month | The incomplete month prints "Data incomplete" and is left out of savings and demand charges |
| M‑02    | D‑07       | In the same reports, compare the figures with the month tables                             | kW have one decimal and kWh none; the tables hold the unrounded values                      |
| M‑03    | D‑04       | Open the month tables from Excel with a staff account, then try to change a value          | Reading works, the change is refused                                                        |
| M‑04    | D‑20       | Note start and finish of 3.0 on each side-by-side night, over the full history             | Each night takes under 45 minutes                                                           |
| M‑05    | D‑10, R‑36 | List the interval lengths of the active meters at each site in dim_meter                   | No site has two                                                                             |

##### Step 5. Go-live (Mon Feb 23, 06:00)

From February 7 version 3.0 keeps loading every night on TESTWH, so that its database is current on the day. Frank copies that database and the tested build to the reporting server. Kai checks that the last business date is LOADED and that the month tables match TESTWH. Version 2.4 goes on loading in parallel until its last file, for February 28. That is the way back for the first week. After it there is none.

#### 6 Acceptance criteria

|     | **Criterion**                                                 | **How it is shown**                                                  | **Position on Jan 15**                 | **Due** |
|-----|---------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------|---------|
| A‑1 | A test for every rule                                         | Appendix A. The suite stops with an error if a live rule has no test | Suite done; five tests by hand to come | Feb 5   |
| A‑2 | A named test for each Severity 1 incident                     | INC‑0093, INC‑0108, INC‑0134, INC‑0139, INC‑0163                     | Done. All five pass on RC1             | Jan 29  |
| A‑3 | No open Severity 1 or 2 defect                                | defects.csv and the suite results                                    | **Not met:** 10 and 1 open             | Jan 29  |
| A‑4 | History reloaded with the build that goes live, totals agreed | Step 2 and step 3                                                    | Not started                            | Feb 2   |
| A‑5 | Five business nights side by side, differences explained      | Step 4                                                               | Not started                            | Feb 9   |
| A‑6 | Release Board has signed                                      | Signature on the last page                                           | Not started                            | Feb 12  |

No change is made to the load code after the suite has passed on January 29. A change sends the plan back to step 1, and the reload to the next window.

#### 7 Defects in RC1

Severity follows A‑3. Severity 1: a wrong figure can reach a client with nothing to show it is wrong. Severity 2: a figure is wrong or missing and we can see it. Where each fault sits in the code, with an example, is in defects.csv in the suite. Opal keeps the list; only Frank changes the code.

| **No.** | **Sev.** | **What is wrong**                                                        | **Rules**              | **Tests that show it**           |
|---------|----------|--------------------------------------------------------------------------|------------------------|----------------------------------|
| DEF‑01  | 1        | A rejected or failed batch leaves its changes behind                     | R‑04, R‑03             | I‑04, I‑05, I‑07                 |
| DEF‑02  | 1        | The last interval of a day is treated as the next day's                  | R‑19, R‑15, R‑18, R‑05 | U‑22, I‑13, I‑14, I‑15, N‑02     |
| DEF‑03  | 1        | Readings withdrawn by QMS stay in                                        | R‑16, R‑21             | U‑19, I‑18, N‑05                 |
| DEF‑04  | 1        | Evening corrections do not reach the day and month tables                | R‑06, R‑15             | I‑22, I‑23, N‑04, N‑05           |
| DEF‑05  | 1        | Late and corrected meter changes do not reach the day and month tables   | R‑06, R‑23, D‑12       | INC‑0121, I‑24, I‑25, I‑40, N‑04 |
| DEF‑06  | 1        | Later billing months keep an old peak                                    | R‑06, R‑33, D‑18       | I‑26                             |
| DEF‑07  | 1        | Estimated and missing readings can still set the site peak               | D‑21, R‑36             | I‑28, I‑29, I‑30, N‑04, N‑05     |
| DEF‑08  | 1        | Energy sent back by a site is added to its demand                        | R‑22, R‑36             | I‑32, N‑04, N‑05                 |
| DEF‑09  | 1        | A site is complete although one of its meters sent nothing               | R‑37                   | I‑33, I‑40                       |
| DEF‑10  | 1        | After a failed re-run of the latest batch, an older meter file is let in | R‑13, R‑04             | I‑10                             |
| DEF‑11  | 2        | A control total out by exactly 0.001 is rejected                         | R‑02                   | I‑03                             |
| SPEC‑01 | 1 and 2  | The specification has no rule for the two clock-change days              | R‑29, R‑30, R‑32       | Q‑01, Q‑02, Q‑03                 |

#### 8 Decision and answers needed

**Clock-change days (Wanda, by Friday, January 16).** R‑29 expects 96 quarter-hour readings on every day. On March 8, 2026, the clocks go forward and only 92 exist. Every meter would be flagged short, March could never be complete, and all 44 sites would print "Data incomplete" in the first-quarter reports. On the day the clocks go back there are 100, so an hour can be missing without a flag. This also explains INC‑0147 (57 meters "short" on March 9, 2025). It was not a QMS fault. Proposed wording:

- D‑22. expected_count is the number of minutes that really pass in the local day, divided by the interval length: 1,380 minutes on the day the clocks go forward, 1,500 on the day they go back, 1,440 on every other day. This changes R‑29 only.

It has to go into RC2. Made after the reload, the change would cost a second reload.

| **Question**                                                                                                                                                                                                                                                                                                                                                                      | **Who**     | **By** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|--------|
| Where do the meter versions for the history reload come from? Batch folders are kept for 90 days, and meter.csv shows only the present version of each meter. In the December 4 file three meters (W40229, W40375, W40763) show a change or correction, and nothing says what applied before it. Their earlier readings would go to rejects, or be priced at the wrong multiplier | Olga, Frank | Jan 16 |
| Can all eleven defects and D‑22 be done in the four days?                                                                                                                                                                                                                                                                                                                         | Frank       | Jan 16 |
| Can QMS send Rev D for a few weeks after February 28? It would keep the way back to 2.4 open and make March 2 safer (M. Armstrong at QMS)                                                                                                                                                                                                                                         | Wanda       | Jan 23 |
| Who points the report pack at the 3.0 month tables, so that M‑01 can be done?                                                                                                                                                                                                                                                                                                     | Olga        | Jan 30 |

##### Other risks

- **The reload may take longer than 78 minutes a month.** That was measured on RC0, before the site-month table, billing demand and the RC2 corrections. The window allows up to 100 minutes a month for the 25 months. The January 16 rehearsal shows how close RC1 comes.

- **Only Frank maintains the load code.** A day lost between January 26 and 28 can still be made up, because January 30 is free until 18:00. Two days cannot.

##### How the papers were read

- In D‑21, a missing (M) reading that we hold is not an actual reading, so it rules the interval out for the site peak. A meter that did not yet exist does not.

- A night that was missed and is loaded late is treated like an older batch run again (R‑13): its readings count, its meter and site files do not.

- Where a meter has no actual reading at all in a period, the specification does not say whether the peak is 0 or empty. The suite accepts both.

- On December 4 QMS sent nine estimated readings in a row for W40967, two and a quarter hours. Its layout allows two hours. No result depends on it, but QMS should be told.

#### Appendix A Rules and the tests that cover them

N‑04 and N‑05 cover most load rules a second time. They are left out below, except N‑04 for R‑06.

| **Rule** | **In short**                                                       | **Standing**                                    | **Tests**                                                                                         |
|----------|--------------------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------------------------------------------------|
| R‑01     | A batch is one folder with four files                              | In force                                        | I‑01, I‑06, N‑01                                                                                  |
| R‑02     | Row counts and raw total agree with the manifest (tolerance 0.001) | In force                                        | I‑01, I‑02, I‑03, I‑04                                                                            |
| R‑03     | Every batch is recorded as LOADED or REJECTED with the reason      | In force                                        | I‑01, I‑02, I‑05, I‑06, INC‑0104, INC‑0130, N‑01                                                  |
| R‑04     | A batch goes in complete or not at all                             | In force                                        | I‑01, I‑04, I‑05, I‑06, I‑07, I‑10, INC‑0104, INC‑0130                                            |
| R‑05     | A loaded batch may be run again and changes nothing                | In force                                        | U‑08, I‑08, I‑09, I‑14, RG‑12, INC‑0093, N‑02                                                     |
| R‑06     | Day and month tables always equal a complete rebuild               | In force                                        | I‑18, I‑20, I‑21, I‑22, I‑23, I‑24, I‑25, I‑26, I‑38, I‑40, RG‑09, INC‑0121, INC‑0155, N‑01, N‑04 |
| R‑07     | dim_site is overwritten in place                                   | In force                                        | U‑04, N‑01                                                                                        |
| R‑08     | dim_meter holds a row for each version of a meter                  | In force                                        | U‑06, U‑07, U‑14, N‑01                                                                            |
| R‑09     | Versions neither overlap nor leave a gap                           | In force                                        | U‑06, U‑07, U‑15                                                                                  |
| R‑10     | A change opens a new version from eff_date                         | In force; D‑12 for reason CORR                  | U‑07, U‑08, U‑14, U‑15, I‑24, I‑39, RG‑08                                                         |
| R‑11     | Same eff_date overwrites; an earlier one is ignored                | In force                                        | U‑09, U‑10, U‑15                                                                                  |
| R‑12     | Absent meter is closed                                             | Withdrawn by D‑15                               | None                                                                                              |
| R‑13     | An older batch run again: readings yes; meter and site files no    | In force                                        | U‑05, U‑13, I‑09, I‑10, I‑14, I‑39, INC‑0155, N‑02                                                |
| R‑14     | One row for each meter channel and interval; start in UTC          | In force                                        | U‑01, U‑02, U‑03, I‑12, RG‑03, N‑01                                                               |
| R‑15     | A reading belongs to the local day on which it starts              | In force                                        | U‑01, U‑02, U‑03, U‑22, I‑11, I‑12, I‑13, I‑15, I‑22, I‑23, RG‑02, RG‑03                          |
| R‑16     | The highest version is held whatever the order                     | In force                                        | U‑17, U‑19, I‑16, I‑17, I‑18, I‑38, RG‑09, INC‑0134, N‑01                                         |
| R‑17     | Negative raw_usage is rejected as BAD_VALUE                        | In force                                        | U‑20, I‑19                                                                                        |
| R‑18     | Unknown meter is rejected as NO_METER and tried again              | In force; no time limit (D‑05)                  | U‑21, I‑15, I‑20, RG‑11, N‑01                                                                     |
| R‑19     | kWh is raw_usage times the multiplier in force on the local day    | In force                                        | U‑16, U‑22, I‑13, I‑14, RG‑08, N‑01                                                               |
| R‑20     | kW is kWh times 60 over the interval length                        | In force                                        | U‑16, RG‑07, INC‑0163, N‑01                                                                       |
| R‑21     | Quality M is kept with kWh and kW null                             | In force                                        | U‑18, U‑19, I‑18, RG‑04, INC‑0139                                                                 |
| R‑22     | Demand is always delivered demand                                  | In force                                        | U‑25, U‑28, I‑32, RG‑10                                                                           |
| R‑23     | Readings held are restated when a version starts in the past       | In force; extended by D‑12                      | U‑23, I‑07, I‑24, I‑25, I‑40, INC‑0121                                                            |
| R‑24     | kWh and kW are stored unrounded                                    | In force                                        | U‑24                                                                                              |
| R‑25     | One day row for each meter and local day with a reading            | In force                                        | U‑25, RG‑01, N‑01                                                                                 |
| R‑26     | Day kWh by channel; 0 where nothing to add                         | In force                                        | U‑25, RG‑01, RG‑10                                                                                |
| R‑27     | Day peak                                                           | Amended by D‑21: actual readings only           | U‑28, I‑17, RG‑01, RG‑02, RG‑05                                                                   |
| R‑28     | interval_count counts channel 1 readings of quality A or E         | In force                                        | U‑27, I‑19, RG‑01, RG‑04, RG‑05, INC‑0139                                                         |
| R‑29     | expected_count is 1440 over the interval length                    | In force; clock-change days undecided           | U‑26, RG‑01, RG‑07, Q‑01, Q‑02, Q‑03                                                              |
| R‑30     | Complete when interval_count reaches expected_count                | In force                                        | U‑26, I‑19, RG‑01, RG‑04, INC‑0139, Q‑01, Q‑02                                                    |
| R‑31     | Meter-month sums and highest daily peak                            | In force                                        | U‑29, I‑12, I‑21, I‑23, RG‑08, RG‑09, RG‑14, N‑01                                                 |
| R‑32     | Meter-month complete when every calendar day is                    | In force                                        | U‑29, I‑34, I‑35, RG‑14, Q‑03                                                                     |
| R‑33     | G‑32 billing demand with 75% look-back                             | Amended by D‑18: eleven months                  | U‑30, I‑26, I‑27, RG‑15                                                                           |
| R‑34     | Other rate classes; class on the last day of the month             | In force                                        | U‑30, U‑31, U‑36, I‑25                                                                            |
| R‑35     | Site-month sums and net                                            | In force                                        | U‑32, I‑23, RG‑10, N‑01                                                                           |
| R‑36     | Site peak in one interval                                          | Amended by D‑21: actual readings only           | U‑33, I‑28, I‑29, I‑30, I‑31, I‑32, RG‑06, N‑01                                                   |
| R‑37     | Site-month complete when every active meter is                     | In force                                        | U‑34, I‑33, I‑34, I‑35, I‑36, I‑40, Q‑03                                                          |
| R‑38     | Client reports use complete site-months only                       | In force; lives in the report pack              | By hand (M‑01)                                                                                    |
| D‑02     | UTC start and local date side by side                              | Approved                                        | U‑35                                                                                              |
| D‑03     | adj.csv is dropped                                                 | Approved                                        | I‑37                                                                                              |
| D‑04     | Account staff read through Excel; no client logins                 | Approved                                        | By hand (M‑03)                                                                                    |
| D‑05     | NO_METER rejects have no time limit                                | Approved                                        | I‑20                                                                                              |
| D‑07     | The warehouse does not round; the report pack does                 | Approved                                        | U‑24; M‑02                                                                                        |

… (the rest is in the original file)

## MeterMart\_3.0\_Test\_Suite.zip

[Open the file](output/MeterMart_3.0_Test_Suite.zip) · ZIP archive, 153 KB

```
metermart_test_suite/december/batch_20251203/site.csv  (2,452 bytes)
metermart_test_suite/december/batch_20251203/interval.csv  (324,863 bytes)
metermart_test_suite/december/batch_20251203/manifest.json  (308 bytes)
metermart_test_suite/december/batch_20251203/meter.csv  (2,684 bytes)
metermart_test_suite/december/batch_20251204/site.csv  (2,452 bytes)
metermart_test_suite/december/batch_20251204/interval.csv  (325,164 bytes)
metermart_test_suite/december/batch_20251204/manifest.json  (308 bytes)
metermart_test_suite/december/batch_20251204/meter.csv  (2,727 bytes)
metermart_test_suite/december/batch_20251202/site.csv  (2,452 bytes)
metermart_test_suite/december/batch_20251202/interval.csv  (324,863 bytes)
metermart_test_suite/december/batch_20251202/manifest.json  (308 bytes)
metermart_test_suite/december/batch_20251202/meter.csv  (2,684 bytes)
metermart_test_suite/cases/reads.csv  (8,541 bytes)
metermart_test_suite/cases/meters.csv  (5,074 bytes)
metermart_test_suite/cases/cases.csv  (4,306 bytes)
metermart_test_suite/cases/batches.csv  (3,267 bytes)
metermart_test_suite/cases/expected.csv  (11,298 bytes)
metermart_test_suite/settings.json  (36 bytes)
metermart_test_suite/harness/reference.py  (9,319 bytes)
metermart_test_suite/harness/__init__.py  (0 bytes)
metermart_test_suite/harness/core.py  (15,709 bytes)
metermart_test_suite/harness/tables.py  (5,977 bytes)
metermart_test_suite/harness/eastern.py  (1,813 bytes)
metermart_test_suite/rules.csv  (4,342 bytes)
metermart_test_suite/README.txt  (4,243 bytes)
metermart_test_suite/tests/t2_batches.py  (9,961 bytes)
metermart_test_suite/tests/__init__.py  (0 bytes)
metermart_test_suite/tests/t1_unit.py  (19,933 bytes)
metermart_test_suite/tests/t4_open_question.py  (2,056 bytes)
metermart_test_suite/tests/t3_nightly.py  (10,113 bytes)
metermart_test_suite/results/results_3.0.0-rc1.csv  (19,553 bytes)
metermart_test_suite/run_tests.py  (7,931 bytes)
metermart_test_suite/defects.csv  (5,806 bytes)
```
