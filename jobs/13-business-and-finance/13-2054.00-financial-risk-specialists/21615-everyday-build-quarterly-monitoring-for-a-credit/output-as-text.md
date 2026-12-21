# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TCS3\_monitoring\_procedure.docx

[Open the file](output/TCS3_monitoring_procedure.docx) · Word document, 43 KB

Model CRM-012. Meets Credit Policy CR-07 (version 4) section 5.8. Model owner: Agnieszka Ferguson. Takes effect once the model owner approves it (section 9). Review it once a year, and whenever the model or the policy changes.

#### 1. What this is for

Each quarter we check that the scorecard still works: that we score the same kind of customer (stability), that riskier grades still default more (ranking power), that default rates match the grades (calibration), that analysts change grades for good reason (overrides), and that the system calculates correctly (implementation). Everything runs in one Excel workbook, **TCS3_monitoring_workbook**. You need the workbook from last quarter, two files from Credit Systems and the notes that come with them.

#### 2. Who does what, and by when

| **Step**                                                                             | **Who**                                                           | **Due after quarter end**    | **Q3 2026** |
|--------------------------------------------------------------------------------------|-------------------------------------------------------------------|------------------------------|-------------|
| 1\. Send the full scoring log, the full default event file and notes with row counts | Bryan Knight, Credit Systems (data provider)                      | 6th business day             | Oct 8       |
| 2\. Load the files, run the checks, settle any question with Credit Systems          | Kayla Jimenez (model monitor)                                     | 9th business day             | Oct 13      |
| 3\. Write the commentary and pass the workbook to the reviewer                       | Kayla Jimenez                                                     | 13th business day            | Oct 19      |
| 4\. Check the run (section 7)                                                        | Keoni Dunn, Treasury Risk (reviewer)                              | 17th business day            | Oct 23      |
| 5\. Sign off the results and responses                                               | Agnieszka Ferguson (model owner)                                  | 21st business day            | Oct 29      |
| 6\. Send the override exceptions; reply within 10 business days                      | Kayla Jimenez sends, Luis White (National Credit Manager) replies | Day of sign-off              | Oct 29      |
| 7\. Send the Summary page to the Credit Risk Committee                               | Agnieszka Ferguson to Tammy Moreno (chair)                        | 45 calendar days at most     | Nov 13      |
| 8\. File the records (section 8)                                                     | Kayla Jimenez                                                     | 5 business days after step 7 | Nov 20      |

Business days here are Monday to Friday. Move a date if a company holiday falls in between, but never past day 45. If day 45 is a weekend, send the results on the Friday before. If the monitor is away, the model owner names a stand-in, who may not be the reviewer or anyone who approves credit lines or overrides.

#### 3. Run the quarter

1.  Open last quarter's signed-off workbook and save it under a new name, such as TCS3_monitoring_workbook_2026Q3. Type only in yellow cells. The other sheets are locked, without a password, to prevent accidents.

2.  On **Start**, copy last quarter's log row count (C7) into "Scores in the log at the end of last quarter" (C10). Then clear the sign-off date, the explanations and the sign-off table.

3.  Open the scoring log file by double-clicking it, select everything and copy. In the workbook, go to **Log**, select the whole sheet and press the Delete key. This clears the contents; do not delete rows or columns. Click cell A1 and paste as values. The headings belong in row 1.

4.  Do the same with the default event file on **Events**. Both files hold the full history since July 1, 2024, so they replace the old data. Never add them below it.

5.  On **Start**, type the new quarter-end date and the row and void counts from Bryan's notes. The workbook may take a minute to recalculate. The quarters, populations and default outcomes all follow from the date.

6.  Work through the checks on **Start** until none says FAIL (section 4).

7.  Read **Summary**. For each area that is amber or red, open its sheet to see which grade, characteristic or reason caused it. Then use **Causes**: cell E4 lets you take out one customer segment and see whether the problem goes with it, and part 3 shows which attributes have more defaults than expected. "Early look" on **Ranking** shows where next quarter is heading.

8.  On **Commentary**, add an Overall row and one row per amber or red area, with the quarter-end date in column A. Say what the data shows, what is only a likely explanation, and what you recommend. Summary picks the rows up by date. Keep each cell under about 300 characters.

9.  Print **Summary**. It must fit one page with no text cut off. Enter your name and date in the sign-off table and tell the reviewer it is ready.

The log sheet has room for 20,000 scores, enough until early 2028. Check 5 says when to extend the Calc sheet and how.

#### 4. Checks on the input files

Start runs 25 checks. **FAIL** means stop: no result may be used until it is fixed, and Summary shows CHECK DATA. **LOOK** means find out why, write the reason beside the check and carry on. Do not correct the data yourself. Bryan Knight corrects and resends the whole file.

| **What is checked**                                                                                                    | **Checks**   | **If it is wrong**                                                                           |
|------------------------------------------------------------------------------------------------------------------------|--------------|----------------------------------------------------------------------------------------------|
| Layout, row counts and capacity against Bryan's notes                                                                  | 1 to 5       | FAIL. Paste again. If it still fails, ask for a new file.                                    |
| Repeated score or event numbers, text in place of dates or numbers, unknown status, codes or grades                    | 6 to 11      | FAIL. Text is usually an Excel import problem (Data, Text to Columns). The rest go to Bryan. |
| Full history present, both files run to the quarter end, voids match the notes                                         | 13 to 16     | FAIL. Wrong or partial file, or wrong date typed.                                            |
| Lines under \$25,000, voids with no replacement, override codes that contradict the change, changes to closed quarters | 12, 17 to 19 | LOOK. Ask Bryan, or Luis White for override codes.                                           |
| Unusual volumes: new scores or events more than 25% from normal, or few events in the last month                       | 20 to 22     | LOOK. Late postings hide defaults, so ask before accepting.                                  |
| Four full quarters of outcomes, totals that agree, valid date and limits                                               | 23 to 25     | FAIL. Check the date and the limits, or go back to the master copy.                          |

#### 5. Limits and why we chose them

All limits are on the **Limits** sheet. CR-07 sets those for stability (amber from 0.10, red from 0.25), ranking power (amber from a 10% fall in Gini, red from 20%) and implementation (any difference is red). The limits below are ours to set. They apply once the model owner approves them.

**Calibration.** We compare defaults with the number the assigned PDs predict, for six grade groups and overall. Grades 1 to 3 form one group, and grades 4 to 8 are judged one by one. Each result needs a gap that is both unlikely to be luck and big enough to matter.

|                     | **Amber**                                                                                                                                                                             | **Red**                                                                                          |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **One grade group** | Less than a 5% chance of this many defaults if the PD were right, **and** at least 1.25 times expected. Also amber: less than a 5% chance of so few, and at most 0.75 times expected. | Less than a 1% chance, **and** at least 1.5 times expected, **and** at least 5 defaults expected |
| **Overall**         | Less than a 5% chance and at least 1.10 times expected (or at most 0.90 times)                                                                                                        | Less than a 1% chance and at least 1.25 times expected                                           |
| **Area**            | Overall amber, or one group red, or two groups amber or worse                                                                                                                         | Overall red, or two groups red                                                                   |

- **Why a chance test.** It allows for small numbers. Grade 1 expects only about one default a year in 400 scores, so a fixed percentage limit would swing on a single account. The chance (an exact binomial probability) asks for a bigger gap where there are fewer defaults. 1 in 20 and 1 in 100 are the usual levels for "worth a look" and "hard to call luck".

- **Why grades 1 to 3 together.** They had only 35 defaults between them at development and expect about 11 now. They also carry the same terms (30 days, full line), so no decision turns on telling them apart. Each still has its own line in the table.

- **Why at least 5 expected.** Below that, one or two accounts can decide the answer. Such a group can be amber but not red.

- **Why a size test too.** With thousands of scores, even a trivial gap passes a chance test. Each PD is about 1.5 to 2.5 times the one before, so at 1.5 times a group behaves at least like the next grade down. The overall limits are tighter because the total is steadier and these PDs also feed the reserve for credit losses.

- **Why two groups for red.** Red starts a revalidation, so it should not rest on one odd result. We simulated 100,000 quarters at Q2 2026 volumes. With every PD right, the area came out amber 14% of the time and red 0.02%. With every PD 25% too low it was amber or red 99% of the time and red 50%. With every PD 50% too low it was red almost every time.

- **Why too few defaults is never red.** A PD that is too high costs sales but does not add losses.

- **What the test cannot do.** It treats customers as independent. In a downturn defaults come together, so the chance is understated. The size test guards against reading too much into it.

**Overrides.** Normal use is 8%: 8% in the parallel run and 8.1% in July to December 2024 (5.8% up, 2.4% down).

| **Share of scores this quarter** | **Amber from** | **Red from** |
|----------------------------------|----------------|--------------|
| All overrides                    | 10%            | 16%          |
| Upgrades (better grade)          | 7.5%           | 11.5%        |
| Downgrades (worse grade)         | 3.5%           | 5%           |
| Reason R01, financial statements | 4%             | 5%           |
| Any other single reason          | 2%             | 3%           |

- **Why these levels.** Amber starts where a normal quarter of 1,300 scores would land less than about 1% of the time. Red is about twice normal, when analysts are replacing the scorecard rather than correcting it. R01 has a higher limit because it was already 2.5% of scores. The other reasons were 0.5% to 1.3%.

- **Defaults of overridden scores.** We judge all overridden, upgraded and downgraded scores against the PD of the **final** grade, because that grade sets the terms. The one-group calibration limits apply. Single reasons have too few defaults to judge, so they are shown for information.

- **Area status.** Red if the total or upgrade share is red, or if the defaults of all overridden or upgraded scores are red. Any other amber or red result here makes the area amber. Downgrades cannot turn it red alone because they protect us from loss. A red reason cannot either, as with a red characteristic in CR-07 5.4.

- **Exceptions.** Overrides with no reason code or of more than two grades are listed on **Overrides** and go to the National Credit Manager. They do not change the status (CR-07 5.5).

#### 6. How the measures are worked out

- **Current population:** every valid score dated in the quarter. **Performance population:** every valid score from the latest four quarters that have a full 12 months of outcomes. For June 30, 2026 that is July 1, 2024 to June 30, 2025. Voided scores are left out. An account scored twice counts twice.

- **Default:** at least one default event after the score date and on or before the same date 12 months later. Several events on one account count once.

- **Stability index:** for each group, (current share less development share) times the natural logarithm of (current share divided by development share), added up. An empty group is counted as half a score, because the logarithm of zero does not exist.

- **Gini and KS:** measured across the eight model grades, with customers in a grade treated as tied. The Gini is 0.636 at development, held unrounded in the workbook.

- **Expected defaults:** scores in a grade times its assigned PD. Overridden scores use the PD of the final grade.

#### 7. Review, reporting and response

**The reviewer** was not involved in building or running the workbook. The reviewer (1) compares the row counts with Bryan's files; (2) traces ten scores on **Trace** back to both files, including five defaults; (3) recomputes the grade stability index and the Gini in a separate workbook from the Log and Events sheets; (4) confirms that "Changed?" on **Limits** is blank or the change was approved; (5) checks every number in the commentary; and (6) signs the table on **Start**. Differences go back to the monitor and are settled before sign-off.

**The model owner** signs off and enters the date on Start, which sets the response dates. The worst area is the status of the model. The Committee receives the Summary page.

**Response (CR-07 5.7).** Amber area: the model owner records the likely cause and planned action within 30 days. Red area: the model owner tells the Committee chair within five business days, and an independent revalidation starts within 60 days. The Committee chair decides whether a red model stays in use. We count these days from sign-off, because CR-07 does not name a starting point. The monitor carries open actions into the next quarter's commentary until they are closed.

#### 8. Records and changes

Keep for seven years: Bryan's two files and notes as received, the signed-off workbook (read-only), a PDF of the Summary as sent, the reviewer's recalculation, and the National Credit Manager's replies. Folder: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ (model owner to name). Do not edit a filed workbook. If a past result was wrong, file a corrected version beside it and tell the Committee.

Only the model owner may change a limit. The new value, the reason and the date go on the Limits sheet and in section 5. If a formula changes, the reviewer tests the workbook on the last signed-off quarter before it is used.

#### 9. Approval

| **Role**                                                      | **Name**           | **Signature** | **Date** |
|---------------------------------------------------------------|--------------------|---------------|----------|
| Model owner                                                   | Agnieszka Ferguson |               |          |
| Trial run from this procedure, by someone new to the workbook |                    |               |          |

## TCS3\_monitoring\_workbook\_2026Q2.xlsx

[Open the file](output/TCS3_monitoring_workbook_2026Q2.xlsx) · Excel workbook, 4.2 MB

**Sheet: Summary**

| Trade Credit Scorecard v3: quarterly monitoring |   |   |   |   |
|---|---|---|---|---|
| Quarter ended June 30, 2026.  For the Credit Risk Committee, due August 14, 2026 (CR-07 5.1). |   |   |   |   |
| Red |   | Model status: the worst of the five areas (CR-07 5.6). The scorecard is calculated correctly and still separates good customers from bad, though less well than when it was built. Customers are defaulting more often than their grades say, above all delivery-only kitchens and customers in grades 1 to … |   |   |
| Results |   |   |   |   |
| Area | Status | Figures behind it |   | What it tells us |
| Stability | Amber | Stability index 0.13 (amber from 0.10, red from 0.25) on 1,322 scores. Characteristics above 0.10: years in business 0.11, customer segment 0.17. |   | Our customers have changed. More now fall in the riskier grades: the average PD is 6.3%, against 4.7% at development. |
| Ranking power | Amber | Gini 0.54 against 0.64 at development, a fall of 15.2% (amber from 10%, red from 20%). Fall by quarter: 11%, 0%, 22%, 26%. KS 0.43 against 0.50. |   | Grades still sort customers by risk, but less sharply. (Gini: 0 is no better than chance, 1 is perfect.) |
| Calibration | Red | 284 defaults against 241 expected (6.1% against 5.2%) on 4,658 scores. Overall: amber. Red grades: 1 to 3, 5. Amber grades: 7. |   | Customers default 18% more often than their grades say. Terms based on these PDs are too generous and reserves may be too low. |
| Overrides | Red | 14.9% of grades overridden: 10.7% up, 4.2% down (8% in the parallel run). Upgraded scores: 24 defaults against 7.3 expected. Downgraded: 6 against 9.6. Exceptions: 8. |   | Upgraded customers default 3.3 times as often as the grade they were given. They get better terms than they have earned. |
| Implementation | Green | All 9,792 scores and grades in the log recomputed. Differences: 0. |   | The system calculates the scorecard as approved. |
| Likely cause and recommended action |   |   |   |   |
| Area | What we think is behind it |   | What we recommend |   |
| Stability | Mainly growth in delivery-only kitchens: 17.0% of scores this quarter against 5.1% when the scorecard was built. Without them the index would be 0.09, which is green. Customers under a year old are also up (17.9% against 9.7%), and more customers pay late. |   | No change to the scorecard for this alone. Include the new customer mix in the revalidation. Ask the sales division how it assigns the delivery-only segment, because it sets that field. |   |
| Ranking power | Not the delivery-only kitchens: without them the Gini is 0.50, no better. Guarantor score and bank balance look weaker than the scorecard assumes. Customers with guarantor scores of 740 or above had 36 defaults against 19 expected. This is a lead, not proof. |   | Have the revalidation test the points for guarantor score and bank balance first. Expect red next quarter: on defaults seen so far, the scores we report then already show a fall of 21%. |   |
| Calibration | Delivery-only kitchens had 83 defaults against 47 expected: 36 of the 43 extra defaults. Few were in the development sample. Grade 5 is still high without them (30 against 18). The overall gap narrowed over the four quarters, from 36% to 6%. |   | Start the revalidation and reset the PDs and delivery-only points. Until then, Committee to decide whether delivery-only kitchens get the terms of one grade lower. Tell whoever sets the credit loss reserve that these PDs are too low. |   |
| Overrides | Upgraded scores defaulted at 7.6%. Their final grades imply 2.3% and their model grades 5.3%, so upgrades have not picked out better customers. All four upgrade reasons show this, on small numbers. Upgrades rose from 6% of scores in 2024 to 11%, across all analysts. |   | Until the revalidation reports: National Credit Manager approves every upgrade first, with none on a sales request alone (R04). Review the 24 upgraded defaults and answer the 8 exceptions. Block uncoded and three-grade overrides in the system. |   |
| Implementation | No action needed. |   |   |   |
| Policy response (CR-07 5.7).  Red: tell the Committee chair within five business days of sign-off; independent revalidation starts within 60 days.  Amber: model owner records cause and action within 30 days. |   |   |   |   |
| Data checks: 24 OK, 1 to look at, 0 failed (see Start).  Limits for calibration and overrides are proposals awaiting the model owner's approval. |   |   |   |   |
| PD = the share of customers in a grade expected to default within 12 months. Default results cover the latest four quarters of scores with a full 12 months of history. Grade 1 is lowest risk, grade 8 highest. |   |   |   |   |

(2 charts on this sheet)

**Sheet: Start**

| Start here: inputs, data checks and sign-off |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type only in yellow cells, here and on every other sheet. The monitoring procedure explains each step. There are no macros. |   |   |   |   |   |   |
| 1. Inputs for this run |   |   |   |   |   |   |
|   | Input | Enter here | Note |   |   |   |
|   | Quarter-end date | 2026-06-30 | Last day of the quarter being reported. |   |   |   |
|   | Rows in the scoring log, from Bryan's note | 9792 | Copy from Bryan's notes. Do not count them yourself: the check compares the two. |   |   |   |
|   | Rows in the default event file, from Bryan's note | 1068 | As above. |   |   |   |
|   | Voided scores, from Bryan's note | 46 | As above. |   |   |   |
|   | Scores in the log at the end of last quarter |   | The row count from last quarter's run. Leave blank on the first run. |   |   |   |
|   | Date results were signed off by the model owner |   | Fill in after sign-off. It starts the response dates in CR-07 section 5.7. |   |   |   |
|   | Committee deadline (45 calendar days, CR-07 5.1) | 2026-08-14 | If this falls on a weekend, send the results on the business day before. |   |   |   |
|   | Quarter number used by the Calc sheet | 8106 | Calculated. |   |   |   |
| 2. Data checks |   | FAIL: stop and fix before using any result.   LOOK: find out why, write the explanation in column G, then continue. |   |   |   |   |
| No. | Check | Found | Expected | Result | What to do if it is not OK | Explanation for this quarter |
| 1 | Scoring log columns are in the agreed order | 18 | 18 | OK | Paste with the heading row in cell A1. If Bryan changed the layout, ask him for the old order. |   |
| 2 | Event file columns are in the agreed order | 5 | 5 | OK | As above. |   |
| 3 | Scoring log rows match Bryan's count | 9792 | 9792 | OK | Part of the file is missing, or old rows were left below the new ones. Clear the sheet and paste again. |   |
| 4 | Event rows match Bryan's count | 1068 | 1068 | OK | As above. |   |
| 5 | The Calc sheet has enough formula rows | 9792 | 20000 | OK | Unprotect Calc, copy its last row down past the last row of the log. |   |
| 6 | Repeated score\_id | 0 | 0 | OK | Ask Bryan to correct and resend. |   |
| 7 | Repeated event\_id | 0 | 0 | OK | Ask Bryan to correct and resend. |   |
| 8 | Dates, lines, scores and grades not stored as numbers | 0 | 0 | OK | Excel has read a column as text. Select it, then Data, Text to Columns, Finish. |   |
| 9 | Status other than A or V | 0 | 0 | OK | Ask Bryan what the new status means. |   |
| 10 | Attribute codes missing from the scorecard | 0 | 0 | OK | Find BAD in Calc column F. These scores also show as differences on the Implementation sheet. |   |
| 11 | Model or final grades outside 1 to 8 | 0 | 0 | OK | Ask Bryan to correct and resend. |   |
| 12 | Lines below the \$25,000 scoring threshold | 0 | 0 | OK | These accounts should follow the bureau rule. Ask Bryan why they were scored. |   |
| 13 | First score date is 1 July 2024 (file is cumulative) | 2024-07-01 | 2024-07-01 | OK | Bryan has sent part of the history. Ask for the full file. |   |
| 14 | Last score date falls in the last week of the quarter | 2026-06-30 | 2026-06-30 | OK | The wrong file, a short file or the wrong quarter-end date. |   |
| 15 | Last event date falls in the last week of the quarter | 2026-06-30 | 2026-06-30 | OK | As above. Defaults would be missed. |   |
| 16 | Voided scores match Bryan's count | 46 | 46 | OK | Ask Bryan to confirm the number. |   |
| 17 | Voided scores with no valid score the same day | 0 | 0 | OK | A customer may have dropped out of the count. Ask Bryan. |   |
| 18 | Override codes that are unknown, or disagree with the direction of the change | 0 | 0 | OK | Ask the National Credit Manager. Results by reason may be slightly off. |   |
| 19 | Scores dated before this quarter match last quarter's total | 8463 | First run | OK | Scores have been added to or removed from closed quarters. Earlier results may change. |   |
| 20 | New scores this quarter, against the average of the four before | 1329 | 1237 | OK | More than 25% away from normal. Ask Bryan if the file is complete. |   |
| 21 | New events this quarter, against the average of the four before | 156 | 146 | OK | As above. |   |
| 22 | Events in the last month, against the average of the 11 before | 39 | 52.4545 | LOOK | Fewer than chance would normally explain. Late postings are the usual reason. Ask Bryan. | June 2026 has 39 events, against about 52 a month before. Ask Bryan if late June postings are still to come. None of the 284 defaults counted this quarter rests on a June event, so the effect on these results should be very small. |
| 23 | Quarters in the performance population that have scores | 4 | 4 | OK | The quarter-end date is wrong or the log is incomplete. |   |
| 24 | Population totals agree across the result sheets | 0 | 0 | OK | A formula has been overwritten. Go back to the master copy. |   |
| 25 | Quarter-end date and limits are sensible | 0 | 0 | OK | The date must be a quarter end, and every red limit must be looser than its amber limit. |   |
|   | Checks failed / to look at / OK | 0 | 1 | 24 |   |   |
| 3. Sign-off for this run |   |   |   |   |   |   |
|   | Step | Name | Date |   | Comments |   |
|   | Run and commentary by the model monitor |   |   |   |   |   |
|   | Independent check by the reviewer |   |   |   |   |   |
|   | Results and responses signed off by the model owner |   |   |   |   |   |
|   | Sent to the Credit Risk Committee |   |   |   |   |   |
|   | Override exceptions sent to the National Credit Manager |   |   |   |   |   |

**Sheet: Limits**

| Limits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells drive every status in the workbook. Change a yellow cell and the results change at once. CR-07 sets the first two rows. The rest are proposals until the model owner approves them below. The procedure gives the reasons in full. |   |   |   |   |   |   |   |
|   |   | In use |   | As first set |   |   |   |
| Area | Measure | Amber from | Red from | Amber from | Red from | Changed? | Why |
| Stability | Stability index (model grades and each characteristic) | 0.1 | 0.25 | 0.1 | 0.25 |   | Set by CR-07 5.4. Do not change unless the policy changes. |
| Ranking power | Fall in Gini from development | 0.1 | 0.2 | 0.1 | 0.2 |   | Set by CR-07 5.4. Do not change unless the policy changes. |
| Calibration | Chance of this many defaults if the assigned PD were right: below | 0.05 | 0.01 | 0.05 | 0.01 |   | A 1-in-20 result deserves a look. A 1-in-100 result is hard to put down to luck. This is what allows for grades with few defaults. |
| Calibration | and actual defaults at least this many times expected, one grade | 1.25 | 1.5 | 1.25 | 1.5 |   | A gap must also be big enough to matter. The PD of each grade is about 1.5 to 2.5 times the one before, so 1.5 means customers are behaving at least like the next grade down. |
| Calibration | and actual defaults at least this many times expected, overall | 1.1 | 1.25 | 1.1 | 1.25 |   | Tighter than one grade because the total is less affected by chance and feeds the reserve for credit losses. |
| Calibration | Too few defaults: at or below this many times expected, one grade | 0.75 |   | 0.75 |   |   | The PD looks too high. Amber at most: it costs sales, not losses. |
| Calibration | Too few defaults: at or below this many times expected, overall | 0.9 |   | 0.9 |   |   | As above. |
| Calibration | Expected defaults needed before a grade can be red |   | 5 |   | 5 |   | With fewer than 5 expected, one or two accounts can change the answer. The grade can be amber but not red. |
| Calibration | Number of grade groups that turns the area | 2 | 2 | 2 | 2 |   | Amber: this many groups amber or worse, or any one red. Red: this many groups red, or overall red. One group can be off by chance, two at once rarely are. |
| Overrides | Share of scores overridden, total | 0.1 | 0.16 | 0.1 | 0.16 |   | 8% in the parallel run and 8.1% in July to December 2024. Amber is above normal quarterly variation, red is twice normal. |
| Overrides | Share of scores upgraded | 0.075 | 0.115 | 0.075 | 0.115 |   | 5.8% in July to December 2024. Same rule. |
| Overrides | Share of scores downgraded | 0.035 | 0.05 | 0.035 | 0.05 |   | 2.4% in July to December 2024. Same rule. Downgrades alone cannot turn the area red. |
| Overrides | Share of scores with reason R01 | 0.04 | 0.05 | 0.04 | 0.05 |   | 2.5% in July to December 2024, the most used reason. A red reason makes the area amber, not red. |
| Overrides | Share of scores with reason R02 | 0.02 | 0.03 | 0.02 | 0.03 |   | Each of these was 0.5% to 1.3% of scores in July to December 2024. A red reason makes the area amber, not red. |
| Overrides | Share of scores with reason R03 | 0.02 | 0.03 | 0.02 | 0.03 |   | As R02. |
| Overrides | Share of scores with reason R04 | 0.02 | 0.03 | 0.02 | 0.03 |   | As R02. |
| Overrides | Share of scores with reason R05 | 0.02 | 0.03 | 0.02 | 0.03 |   | As R02. |
| Overrides | Share of scores with reason R06 | 0.02 | 0.03 | 0.02 | 0.03 |   | As R02. |
| Overrides | Share of scores with reason R07 | 0.02 | 0.03 | 0.02 | 0.03 |   | As R02. |
| How overridden scores are judged on defaults |   |   |   |   |   |   |   |
| The calibration limits for one grade (rows 8, 9, 11 and 13) are used again here, with the PD of the final grade as the expected rate. Red needs enough expected defaults, as for a grade. |   |   |   |   |   |   |   |
| Approval of the proposed limits |   |   |   |   |   |   |   |
| Approved by |   |   |   |   |   |   |   |
| Date approved |   | Limits out of order (checked on Start) |   |   |   | 0 |   |

**Sheet: Commentary**

| Commentary |   |   |   |   |   |
|---|---|---|---|---|---|
| One row for each area that is amber or red, plus an Overall row. Add new rows below for each quarter and keep the old ones. The Summary picks up the rows whose date matches the quarter-end date on Start. Keep each cell to about 300 characters so it fits the page. |   |   |   |   |   |
| Quarter end | Area | Likely cause (Overall row: main message) | Recommended action | Who | Key (calculated) |
| 2026-06-30 | Overall | The scorecard is calculated correctly and still separates good customers from bad, though less well than when it was built. Customers are defaulting more often than their grades say, above all delivery-only kitchens and customers in grades 1 to 3 and 5. Customers whose grade was improved by an … |   |   | 46203\|Overall |
| 2026-06-30 | Stability | Mainly growth in delivery-only kitchens: 17.0% of scores this quarter against 5.1% when the scorecard was built. Without them the index would be 0.09, which is green. Customers under a year old are also up (17.9% against 9.7%), and more customers pay late. | No change to the scorecard for this alone. Include the new customer mix in the revalidation. Ask the sales division how it assigns the delivery-only segment, because it sets that field. | Model monitor, with the sales division | 46203\|Stability |
| 2026-06-30 | Ranking power | Not the delivery-only kitchens: without them the Gini is 0.50, no better. Guarantor score and bank balance look weaker than the scorecard assumes. Customers with guarantor scores of 740 or above had 36 defaults against 19 expected. This is a lead, not proof. | Have the revalidation test the points for guarantor score and bank balance first. Expect red next quarter: on defaults seen so far, the scores we report then already show a fall of 21%. | Model owner | 46203\|Ranking power |
| 2026-06-30 | Calibration | Delivery-only kitchens had 83 defaults against 47 expected: 36 of the 43 extra defaults. Few were in the development sample. Grade 5 is still high without them (30 against 18). The overall gap narrowed over the four quarters, from 36% to 6%. | Start the revalidation and reset the PDs and delivery-only points. Until then, Committee to decide whether delivery-only kitchens get the terms of one grade lower. Tell whoever sets the credit loss reserve that these PDs are too low. | Model owner; Committee for interim terms | 46203\|Calibration |
| 2026-06-30 | Overrides | Upgraded scores defaulted at 7.6%. Their final grades imply 2.3% and their model grades 5.3%, so upgrades have not picked out better customers. All four upgrade reasons show this, on small numbers. Upgrades rose from 6% of scores in 2024 to 11%, across all analysts. | Until the revalidation reports: National Credit Manager approves every upgrade first, with none on a sales request alone (R04). Review the 24 upgraded defaults and answer the 8 exceptions. Block uncoded and three-grade overrides in the system. | National Credit Manager; Credit Systems for the block | 46203\|Overrides |

**Sheet: Stability**

| Stability: are we scoring the same kind of customer the scorecard was built on? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Current population: every valid score dated in the quarter. Compared with the 14,000 development scores. The stability index (PSI) is 0 when the two mixes are identical. An empty group is counted as half a score so that the logarithm can be taken. |   |   |   |   |   |   |   |   |
| Model grade | Development scores | Development share | Current scores | Current share | Change in share | Index |   |   |
| Grade 1 | 1491 | 0.1065 | 53 | 0.0401 | -0.0664 | 0.0649 |   |   |
| Grade 2 | 1513 | 0.1081 | 86 | 0.0651 | -0.043 | 0.0218 |   |   |
| Grade 3 | 1995 | 0.1425 | 149 | 0.1127 | -0.0298 | 0.007 |   |   |
| Grade 4 | 2231 | 0.1594 | 229 | 0.1732 | 0.0139 | 0.0012 |   |   |
| Grade 5 | 2166 | 0.1547 | 222 | 0.1679 | 0.0132 | 0.0011 |   |   |
| Grade 6 | 1833 | 0.1309 | 212 | 0.1604 | 0.0294 | 0.006 |   |   |
| Grade 7 | 1501 | 0.1072 | 191 | 0.1445 | 0.0373 | 0.0111 |   |   |
| Grade 8 | 1270 | 0.0907 | 180 | 0.1362 | 0.0454 | 0.0185 | Status |   |
| Total | 14000 | 1 | 1322 | 1 |   | 0.1315 | Amber |   |
| Average assigned PD, development mix / current mix |   | 0.0474 |   | 0.0627 |   |   |   |   |
| Area status | Amber | Red if the grade index is red. Amber if the grade index is amber or any characteristic is red (CR-07 5.4). |   |   |   |   |   |   |
| Characteristics, this quarter |   |   |   |   |   |   |   |   |
| Characteristic | Index | Status | Largest mover |   |   |   | Development share | Current share |
| Years in business | 0.1149 | Amber | Under 1 year |   |   |   | 0.0966 | 0.1785 |
| Commercial bureau percentile | 0.0441 | Green | 81 to 100 |   |   |   | 0.1785 | 0.1142 |
| Average days beyond terms | 0.0874 | Green | 0 to 5 |   |   |   | 0.3614 | 0.2405 |
| Guarantor personal credit score | 0.0012 | Green | 740 or above |   |   |   | 0.1856 | 0.1944 |
| Customer segment | 0.1681 | Amber | Delivery-only kitchen |   |   |   | 0.0514 | 0.1702 |
| Bank balance to requested line | 0.0115 | Green | 2x or more |   |   |   | 0.222 | 0.1846 |
| Index by quarter (for information; only the current quarter sets the status) |   |   |   |   |   |   |   |   |
| Index | Q3 2024 | Q4 2024 | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Q2 2026 |
| Model grades | 0.009 | 0.0038 | 0.0159 | 0.0345 | 0.0244 | 0.0572 | 0.0929 | 0.1315 |
| Years in business | 0.0079 | 0.0095 | 0.015 | 0.0576 | 0.0266 | 0.0449 | 0.0725 | 0.1149 |
| Commercial bureau percentile | 0.0035 | 0.0012 | 0.0173 | 0.0036 | 0.0018 | 0.0169 | 0.0115 | 0.0441 |
| Average days beyond terms | 0.0033 | 0.0094 | 0.0097 | 0.0272 | 0.0222 | 0.0456 | 0.0597 | 0.0874 |
| Guarantor personal credit score | 0.003 | 0.0096 | 0.0011 | 0.0019 | 0.0032 | 0.005 | 0.0008 | 0.0012 |
| Customer segment | 0.0275 | 0.0542 | 0.0745 | 0.127 | 0.0569 | 0.1136 | 0.0748 | 0.1681 |
| Bank balance to requested line | 0.0016 | 0.0034 | 0.0032 | 0.009 | 0.0055 | 0.004 | 0.0212 | 0.0115 |
| Attribute groups, this quarter |   |   |   |   |   |   |   |   |
| Characteristic and attribute | Code | Points | Development scores | Development share | Current scores | Current share | Index |   |
| Years in business: Under 1 year | Y1 | 8 | 1353 | 0.0966 | 236 | 0.1785 | 0.0502 |   |
| Years in business: 1 to under 3 years | Y2 | 24 | 2646 | 0.189 | 321 | 0.2428 | 0.0135 |   |
| Years in business: 3 to under 7 years | Y3 | 41 | 3796 | 0.2711 | 327 | 0.2474 | 0.0022 |   |
| Years in business: 7 to under 15 years | Y4 | 58 | 3413 | 0.2438 | 285 | 0.2156 | 0.0035 |   |
| Years in business: 15 years or more | Y5 | 79 | 2792 | 0.1994 | 153 | 0.1157 | 0.0455 |   |
| Commercial bureau percentile: No bureau file | C0 | 38 | 1566 | 0.1119 | 193 | 0.146 | 0.0091 |   |
| Commercial bureau percentile: 1 to 20 | C1 | 6 | 1722 | 0.123 | 201 | 0.152 | 0.0062 |   |
| Commercial bureau percentile: 21 to 50 | C2 | 34 | 3898 | 0.2784 | 362 | 0.2738 | 0.0001 |   |
| Commercial bureau percentile: 51 to 80 | C3 | 61 | 4315 | 0.3082 | 415 | 0.3139 | 0.0001 |   |
| Commercial bureau percentile: 81 to 100 | C4 | 85 | 2499 | 0.1785 | 151 | 0.1142 | 0.0287 |   |
| Average days beyond terms: No trade history | D0 | 44 | 2008 | 0.1434 | 202 | 0.1528 | 0.0006 |   |
| Average days beyond terms: 31 or more | D1 | 0 | 1004 | 0.0717 | 135 | 0.1021 | 0.0107 |   |
| Average days beyond terms: 16 to 30 | D2 | 29 | 2066 | 0.1476 | 286 | 0.2163 | 0.0263 |   |
| Average days beyond terms: 6 to 15 | D3 | 57 | 3862 | 0.2759 | 381 | 0.2882 | 0.0005 |   |
| Average days beyond terms: 0 to 5 | D4 | 88 | 5060 | 0.3614 | 318 | 0.2405 | 0.0492 |   |
| Guarantor personal credit score: No guarantor (corporate or public body) | P0 | 47 | 3416 | 0.244 | 313 | 0.2368 | 0.0002 |   |
| Guarantor personal credit score: Below 620 | P1 | 5 | 1381 | 0.0986 | 126 | 0.0953 | 0.0001 |   |
| Guarantor personal credit score: 620 to 679 | P2 | 26 | 2843 | 0.2031 | 260 | 0.1967 | 0.0002 |   |
| Guarantor personal credit score: 680 to 739 | P3 | 49 | 3761 | 0.2686 | 366 | 0.2769 | 0.0002 |   |
| Guarantor personal credit score: 740 or above | P4 | 72 | 2599 | 0.1856 | 257 | 0.1944 | 0.0004 |   |
| Customer segment: Institutional (schools, care homes, public) | INS | 66 | 2100 | 0.15 | 142 | 0.1074 | 0.0142 |   |
| Customer segment: Hotel and resort | HTL | 52 | 1455 | 0.1039 | 105 | 0.0794 | 0.0066 |   |
| Customer segment: Quick-service restaurant | QSR | 41 | 3323 | 0.2374 | 304 | 0.23 | 0.0002 |   |
| Customer segment: Full-service restaurant | FSR | 30 | 4948 | 0.3534 | 426 | 0.3222 | 0.0029 |   |
| Customer segment: Caterer and mobile | CAT | 19 | 1455 | 0.1039 | 120 | 0.0908 | 0.0018 |   |
| Customer segment: Delivery-only kitchen | DLV | 22 | 719 | 0.0514 | 225 | 0.1702 | 0.1424 |   |
| Bank balance to requested line: Below 0.5x | B1 | 7 | 2406 | 0.1719 | 260 | 0.1967 | 0.0033 |   |

… (44 more rows in the original file)

**Sheet: Ranking**

| Ranking power: do riskier grades still default more often? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Performance population: valid scores from the latest four quarters whose 12-month outcome window has closed. Customers in the same grade are treated as tied, as at development (trapezoid method). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From highest to lowest risk | Development sample |   |   |   |   | Performance population, all four quarters |   |   |   |   |   |   |   |   |   |
| Model grade | Scores | Defaults | Cumulative defaults | Cumulative non-defaults | Gap | Scores | Defaults | Cumulative defaults | Cumulative non-defaults | Gap |   |   |   |   |   |
| Start |   |   | 0 | 0 |   |   |   | 0 | 0 |   |   |   |   |   |   |
| Grade 8 | 1270 | 294 | 0.4434 | 0.0732 | 0.3703 | 494 | 112 | 0.3944 | 0.0873 | 0.307 |   |   |   |   |   |
| Grade 7 | 1501 | 141 | 0.6561 | 0.1752 | 0.481 | 534 | 66 | 0.6268 | 0.1943 | 0.4324 |   |   |   |   |   |
| Grade 6 | 1833 | 99 | 0.8054 | 0.3052 | 0.5003 | 622 | 28 | 0.7254 | 0.3301 | 0.3952 |   |   |   |   |   |
| Grade 5 | 2166 | 59 | 0.8944 | 0.4631 | 0.4313 | 762 | 39 | 0.8627 | 0.4954 | 0.3672 |   |   |   |   |   |
| Grade 4 | 2231 | 35 | 0.9472 | 0.6278 | 0.3194 | 733 | 18 | 0.9261 | 0.6589 | 0.2672 |   |   |   |   |   |
| Grade 3 | 1995 | 21 | 0.9789 | 0.7758 | 0.2031 | 623 | 9 | 0.9577 | 0.7993 | 0.1585 |   |   |   |   |   |
| Grade 2 | 1513 | 9 | 0.9925 | 0.8886 | 0.1039 | 471 | 6 | 0.9789 | 0.9056 | 0.0733 |   |   |   |   |   |
| Grade 1 | 1491 | 5 | 1 | 1 | 0 | 419 | 6 | 1 | 1 | 0 |   |   |   |   |   |
| Total | 14000 | 663 |   |   |   | 4658 | 284 |   |   |   |   |   |   |   |   |
| Measure | Development | Now | Fall | Status |   | Gini runs from 0 (no better than chance) to 1 (perfect ranking). KS is the widest gap between the share of defaults and the share of non-defaults caught when you start from the riskiest grade. The fall is measured from the unrounded development Gini, which the model summary shows as 0.636. |   |   |   |   |   |   |   |   |   |
| Gini | 0.6358 | 0.5394 | 0.1516 | Amber |   |   |   |   |   |   |   |   |   |   |   |
| KS (largest gap, no limit) | 0.5003 | 0.4324 | 0.1356 |   |   |   |   |   |   |   |   |   |   |   |   |
| Area status | Amber |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each quarter on its own (for information; the four together set the status) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Q3 2024 |   |   |   | Q4 2024 |   |   |   | Q1 2025 |   |   |   | Q2 2025 |   |   |
| Model grade | Scores | Defaults | Cumulative defaults | Cumulative non-defaults | Scores | Defaults | Cumulative defaults | Cumulative non-defaults | Scores | Defaults | Cumulative defaults | Cumulative non-defaults | Scores | Defaults | Cumulative defaults |
| Start |   |   | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   | 0 |
| Grade 8 | 104 | 28 | 0.4 | 0.0725 | 113 | 25 | 0.3731 | 0.0799 | 138 | 33 | 0.4286 | 0.0929 | 139 | 26 | 0.3714 |
| Grade 7 | 96 | 13 | 0.5857 | 0.1517 | 138 | 20 | 0.6716 | 0.1869 | 147 | 15 | 0.6234 | 0.2097 | 153 | 18 | 0.6286 |
| Grade 6 | 143 | 7 | 0.6857 | 0.2815 | 149 | 8 | 0.791 | 0.3149 | 158 | 7 | 0.7143 | 0.3434 | 172 | 6 | 0.7143 |
| Grade 5 | 188 | 12 | 0.8571 | 0.4494 | 181 | 11 | 0.9552 | 0.4691 | 203 | 8 | 0.8182 | 0.5159 | 190 | 8 | 0.8286 |
| Grade 4 | 173 | 4 | 0.9143 | 0.6107 | 193 | 1 | 0.9701 | 0.6434 | 184 | 7 | 0.9091 | 0.6726 | 183 | 6 | 0.9143 |
| Grade 3 | 161 | 3 | 0.9571 | 0.7615 | 168 | 1 | 0.9851 | 0.7949 | 161 | 2 | 0.9351 | 0.8133 | 133 | 3 | 0.9571 |
| Grade 2 | 140 | 1 | 0.9714 | 0.8941 | 116 | 0 | 0.9851 | 0.9002 | 111 | 3 | 0.974 | 0.9088 | 104 | 2 | 0.9857 |
| Grade 1 | 113 | 2 | 1 | 1 | 111 | 1 | 1 | 1 | 105 | 2 | 1 | 1 | 90 | 1 | 1 |
| Total | 1118 | 70 |   |   | 1169 | 67 |   |   | 1207 | 77 |   |   | 1164 | 70 |   |
| Quarter | Gini | Fall from development | KS | Defaults | Margin of error | The margin of error on the Gini is an approximate 95% range (Hanley and McNeil). One quarter holds only about 70 defaults, so its Gini can move a good deal by chance. Read the four quarters as a direction, not as four separate verdicts. |   |   |   |   |   |   |   |   |   |
| Q3 2024 | 0.5636 | 0.1135 | 0.434 | 70 | 0.13 |   |   |   |   |   |   |   |   |   |   |
| Q4 2024 | 0.6355 | 0.0004 | 0.4861 | 67 | 0.1253 |   |   |   |   |   |   |   |   |   |   |
| Q1 2025 | 0.4983 | 0.2161 | 0.4136 | 77 | 0.1288 |   |   |   |   |   |   |   |   |   |   |
| Q2 2025 | 0.4692 | 0.2619 | 0.4019 | 70 | 0.1368 |   |   |   |   |   |   |   |   |   |   |
| All four together | 0.5394 | 0.1516 | 0.4324 | 284 | 0.0655 |   |   |   |   |   |   |   |   |   |   |
| Early look at next quarter (not a CR-07 result) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model grade | Scores | Defaults so far | Cumulative defaults | Cumulative non-defaults |   |   |   |   |   |   |   |   |   |   |   |
| Start |   |   | 0 | 0 |   | Gini so far | 0.5016 |   |   |   |   |   |   |   |   |
| Grade 8 | 505 | 105 | 0.3671 | 0.089 |   | Fall so far | 0.2111 |   |   |   |   |   |   |   |   |
| Grade 7 | 592 | 69 | 0.6084 | 0.2054 |   |   |   |   |   |   |   |   |   |   |   |
| Grade 6 | 658 | 27 | 0.7028 | 0.3459 |   | These are the scores that will make up next quarter's performance population. The newest of the four quarters has not finished its 12 months, so more defaults will come and the figures will move. Use this as a warning of where the status is heading. |   |   |   |   |   |   |   |   |   |
| Grade 5 | 773 | 41 | 0.8462 | 0.5088 |   |   |   |   |   |   |   |   |   |   |   |
| Grade 4 | 780 | 22 | 0.9231 | 0.6775 |   |   |   |   |   |   |   |   |   |   |   |
| Grade 3 | 635 | 9 | 0.9545 | 0.8168 |   |   |   |   |   |   |   |   |   |   |   |
| Grade 2 | 443 | 8 | 0.9825 | 0.9136 |   |   |   |   |   |   |   |   |   |   |   |
| Grade 1 | 393 | 5 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Total | 4779 | 286 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Calibration**

| Calibration: do customers default as often as their grade says? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Performance population, by model grade. Expected defaults are scores times assigned PD. A score counts once as a default if the account has any default event after the score date and up to the same date 12 months later. |   |   |   |   |   |   |   |   |   |   |   |   |
| Model grade | Scores | Defaults | Actual default rate | Assigned PD | Expected defaults | Actual / expected | Chance of this many or more | Chance of this few or fewer | Status | How it is judged |   |   |
| Grade 1 | 419 | 6 | 0.0143 | 0.003 | 1.257 | 4.7733 | 0.0018 | 0.9997 | See group | Grades 1 to 3 judged together |   |   |
| Grade 2 | 471 | 6 | 0.0127 | 0.006 | 2.826 | 2.1231 | 0.0668 | 0.9749 | See group | Grades 1 to 3 judged together |   |   |
| Grade 3 | 623 | 9 | 0.0144 | 0.011 | 6.853 | 1.3133 | 0.2511 | 0.8462 | See group | Grades 1 to 3 judged together |   |   |
| Grade 4 | 733 | 18 | 0.0246 | 0.016 | 11.728 | 1.5348 | 0.0517 | 0.9702 | Green | On its own |   |   |
| Grade 5 | 762 | 39 | 0.0512 | 0.027 | 20.574 | 1.8956 | 0.0002 | 0.9999 | Red | On its own |   |   |
| Grade 6 | 622 | 28 | 0.045 | 0.054 | 33.588 | 0.8336 | 0.8613 | 0.1845 | Green | On its own |   |   |
| Grade 7 | 534 | 66 | 0.1236 | 0.094 | 50.196 | 1.3148 | 0.014 | 0.9902 | Amber | On its own |   |   |
| Grade 8 | 494 | 112 | 0.2267 | 0.231 | 114.114 | 0.9815 | 0.6065 | 0.4353 | Green | On its own |   |   |
| Grades 1 to 3 together | 1513 | 21 | 0.0139 | 0.0072 | 10.936 | 1.9203 | 0.0042 | 0.998 | Red | Too few defaults one by one |   |   |
| Grades 1 to 3 share the same terms (30 days, full line) and had 35 development defaults between them, so they are judged as one group. The other five grades are judged one by one. |   |   |   |   |   |   |   |   |   |   |   |   |
| All grades (overall) | 4658 | 284 | 0.061 | 0.0518 | 241.136 | 1.1778 | 0.0031 | 0.9975 | Amber | Overall limits |   |   |
| Grade groups amber or red | 3 | There are six groups: grades 1 to 3 together, then 4, 5, 6, 7 and 8. The area is red if the overall result is red or two groups are red. It is amber if the overall result is amber, one group is red, or two groups are amber or worse. The numbers are on the Limits sheet. A group or the total is red … |   |   |   |   |   |   |   |   |   |   |
| Grade groups red | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Area status | Red |   |   |   |   |   |   |   |   |   |   |   |
| Each quarter on its own (for information) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Q3 2024 |   |   | Q4 2024 |   |   | Q1 2025 |   |   | Q2 2025 |   |   |
| Model grade | Scores | Defaults | Actual default rate | Scores | Defaults | Actual default rate | Scores | Defaults | Actual default rate | Scores | Defaults | Actual default rate |
| Grade 1 (PD 0.3%) | 113 | 2 | 0.0177 | 111 | 1 | 0.009 | 105 | 2 | 0.019 | 90 | 1 | 0.0111 |
| Grade 2 (PD 0.6%) | 140 | 1 | 0.0071 | 116 | 0 | 0 | 111 | 3 | 0.027 | 104 | 2 | 0.0192 |
| Grade 3 (PD 1.1%) | 161 | 3 | 0.0186 | 168 | 1 | 0.006 | 161 | 2 | 0.0124 | 133 | 3 | 0.0226 |
| Grade 4 (PD 1.6%) | 173 | 4 | 0.0231 | 193 | 1 | 0.0052 | 184 | 7 | 0.038 | 183 | 6 | 0.0328 |
| Grade 5 (PD 2.7%) | 188 | 12 | 0.0638 | 181 | 11 | 0.0608 | 203 | 8 | 0.0394 | 190 | 8 | 0.0421 |
| Grade 6 (PD 5.4%) | 143 | 7 | 0.049 | 149 | 8 | 0.0537 | 158 | 7 | 0.0443 | 172 | 6 | 0.0349 |
| Grade 7 (PD 9.4%) | 96 | 13 | 0.1354 | 138 | 20 | 0.1449 | 147 | 15 | 0.102 | 153 | 18 | 0.1176 |
| Grade 8 (PD 23.1%) | 104 | 28 | 0.2692 | 113 | 25 | 0.2212 | 138 | 33 | 0.2391 | 139 | 26 | 0.1871 |
| All grades, actual | 1118 | 70 | 0.0626 | 1169 | 67 | 0.0573 | 1207 | 77 | 0.0638 | 1164 | 70 | 0.0601 |
| All grades, expected |   | 51.564 | 0.0461 |   | 57.973 | 0.0496 |   | 65.405 | 0.0542 |   | 66.194 | 0.0569 |
| Actual / expected |   |   | 1.3575 |   |   | 1.1557 |   |   | 1.1773 |   |   | 1.0575 |

**Sheet: Overrides**

| Overrides: how often do analysts change the grade, and are they right? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rates use valid scores in the quarter. Default results use the performance population. Up means the final grade is better (lower risk) than the model grade. Overrides with no reason code are counted by the direction of the change. |   |   |   |   |   |   |   |   |   |   |   |
| Override rate, this quarter |   |   |   |   |   |   |   |   |   |   |   |
| Direction | Scores | Share of scores | July to Dec 2024 | Amber from | Red from | Status |   |   |   |   |   |
| Up (better grade) | 141 | 0.1067 | 0.0577 | 0.075 | 0.115 | Amber |   |   |   |   |   |
| Down (worse grade) | 56 | 0.0424 | 0.0236 | 0.035 | 0.05 | Amber |   |   |   |   |   |
| Total | 197 | 0.149 | 0.0813 | 0.1 | 0.16 | Amber |   |   |   |   |   |
| Valid scores in the quarter | 1322 |   |   |   |   |   |   |   |   |   |   |
| Reason | Scores | Share of scores | Direction | Amber from | Red from | Status |   |   |   |   |   |
| R01 Financial statements reviewed, stronger than score shows | 49 | 0.0371 | Up | 0.04 | 0.05 | Green |   |   |   |   |   |
| R02 Guarantee or security taken | 42 | 0.0318 | Up | 0.02 | 0.03 | Red |   |   |   |   |   |
| R03 Parent or group support | 22 | 0.0166 | Up | 0.02 | 0.03 | Green |   |   |   |   |   |
| R04 Sales request, strategic account | 23 | 0.0174 | Up | 0.02 | 0.03 | Green |   |   |   |   |   |
| R05 Adverse trade or bureau information since score | 20 | 0.0151 | Down | 0.02 | 0.03 | Green |   |   |   |   |   |
| R06 Ownership or management change | 21 | 0.0159 | Down | 0.02 | 0.03 | Green |   |   |   |   |   |
| R07 Site visit or sales rep concern | 14 | 0.0106 | Down | 0.02 | 0.03 | Green |   |   |   |   |   |
| No reason code | 6 | 0.0045 |   |   |   | Listed below |   |   |   |   |   |
| Area status | Red | Red if the total or upgrade rate is red, or the defaults of all overridden or upgraded scores are red. Downgrades and single reasons can make it amber only. Exceptions do not change the status (CR-07 5.5). |   |   |   |   |   |   |   |   |   |
| Share of scores by quarter (for information) |   |   |   |   |   |   |   |   |   |   |   |
|   | Q3 2024 | Q4 2024 | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Q2 2026 |   |   |   |
| Up | 0.059 | 0.0565 | 0.0737 | 0.0816 | 0.0815 | 0.089 | 0.105 | 0.1067 |   |   |   |
| Down | 0.0188 | 0.0282 | 0.0298 | 0.0241 | 0.0242 | 0.0323 | 0.0255 | 0.0424 |   |   |   |
| Total | 0.0778 | 0.0847 | 0.1036 | 0.1057 | 0.1057 | 0.1213 | 0.1305 | 0.149 |   |   |   |
| R01 | 0.0268 | 0.024 | 0.024 | 0.0352 | 0.0371 | 0.0339 | 0.0342 | 0.0371 |   |   |   |
| R02 | 0.0107 | 0.0145 | 0.0199 | 0.0223 | 0.0202 | 0.0213 | 0.0318 | 0.0318 |   |   |   |
| R03 | 0.0081 | 0.0094 | 0.0116 | 0.0112 | 0.0073 | 0.0134 | 0.0119 | 0.0166 |   |   |   |
| R04 | 0.0134 | 0.0086 | 0.0182 | 0.012 | 0.0169 | 0.0205 | 0.027 | 0.0174 |   |   |   |
| R05 | 0.0089 | 0.0094 | 0.0108 | 0.0077 | 0.0097 | 0.0126 | 0.008 | 0.0151 |   |   |   |
| R06 | 0.0063 | 0.0111 | 0.0166 | 0.0077 | 0.0113 | 0.0126 | 0.0119 | 0.0159 |   |   |   |
| R07 | 0.0036 | 0.006 | 0.0025 | 0.0086 | 0.0032 | 0.0071 | 0.0056 | 0.0106 |   |   |   |
| No reason code | 0 | 0.0017 | 0 | 0.0009 | 0 | 0 | 0 | 0.0045 |   |   |   |
| Valid scores | 1118 | 1169 | 1207 | 1164 | 1239 | 1270 | 1257 | 1322 |   |   |   |
| Did overridden scores default as often as their final grade says? |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Against the PD of the final grade (sets the status) |   |   |   |   |   | Model grade |
| Performance population | Scores | Defaults | Actual default rate | PD of final grade | Expected defaults | Actual / expected | Chance of this many or more | Chance of this few or fewer |   | Status | Expected at model grade PD |
| All overridden | 434 | 30 | 0.0691 | 0.0391 | 16.962 | 1.7687 | 0.0022 | 0.9989 |   | Red | 20.757 |
| Upgraded | 316 | 24 | 0.0759 | 0.0232 | 7.317 | 3.28 | 0 | 1 |   | Red | 16.904 |
| Downgraded | 118 | 6 | 0.0508 | 0.0817 | 9.645 | 0.6221 | 0.9269 | 0.1431 |   | Green | 3.853 |
| Not overridden (for comparison) | 4224 | 254 | 0.0601 | 0.0522 | 220.379 | 1.1526 | 0.0122 | 0.9897 |   | Information | 220.379 |
| R01 Financial statements reviewed, stronger than score shows | 128 | 10 | 0.0781 | 0.0236 | 3.015 | 3.3167 | 0.001 | 0.9998 |   | Information | 7.013 |
| R02 Guarantee or security taken | 79 | 5 | 0.0633 | 0.0256 | 2.022 | 2.4728 | 0.0523 | 0.984 |   | Information | 4.477 |
| R03 Parent or group support | 47 | 4 | 0.0851 | 0.0208 | 0.977 | 4.0942 | 0.0164 | 0.9971 |   | Information | 2.376 |
| R04 Sales request, strategic account | 61 | 5 | 0.082 | 0.0213 | 1.297 | 3.8551 | 0.0096 | 0.9981 |   | Information | 3.027 |
| R05 Adverse trade or bureau information since score | 43 | 0 | 0 | 0.0885 | 3.805 | 0 | 1 | 0.0186 |   | Information | 1.492 |
| R06 Ownership or management change | 49 | 4 | 0.0816 | 0.0737 | 3.613 | 1.1071 | 0.4925 | 0.7069 |   | Information | 1.504 |
| R07 Site visit or sales rep concern | 24 | 2 | 0.0833 | 0.0735 | 1.765 | 1.1331 | 0.5355 | 0.7426 |   | Information | 0.709 |
| No reason code | 3 | 0 | 0 | 0.156 | 0.468 | 0 | 1 | 0.6012 |   | Information | 0.159 |
| The last column shows how many defaults the model grade, before the override, would have expected. If upgrades pick out better customers, actual defaults should be below it. |   |   |   |   |   |   |   |   |   |   |   |
| Upgraded scores by quarter (for information) |   |   |   |   |   |   |   |   |   |   |   |
|   | Q3 2024 | Q4 2024 | Q1 2025 | Q2 2025 |   |   |   |   |   |   |   |
| Upgraded scores | 66 | 66 | 89 | 95 |   |   |   |   |   |   |   |
| Defaults | 7 | 4 | 4 | 9 |   |   |   |   |   |   |   |
| Expected at final grade PD | 1.604 | 1.48 | 2.193 | 2.04 |   |   |   |   |   |   |   |
| Downgraded scores | 21 | 33 | 36 | 28 |   |   |   |   |   |   |   |
| Defaults | 0 | 3 | 2 | 1 |   |   |   |   |   |   |   |
| Expected at final grade PD | 1.8 | 2.928 | 2.174 | 2.743 |   |   |   |   |   |   |   |
| Exceptions for the National Credit Manager (CR-07 5.5), this quarter |   |   |   |   |   |   |   |   |   |   |   |
| Overrides with no reason code: 6.  More than two grades: 2.  Exceptions listed: 8 |   |   |   |   |   |   |   |   |   | Number | 8 |
| What is wrong | Score | Account | Score date | Distribution center | Analyst | Line requested (\$) | Model grade | Final grade | Grades moved | Reason code |   |
| No reason code | S427946 | 225822 | 2026-04-27 | SAN1 | CA23 | 32500 | 7 | 5 | -2 | none |   |

… (7 more rows in the original file)

**Sheet: Implementation**

| Implementation: does the system calculate the score correctly? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every score in the log, valid or voided, is recomputed from its six attribute codes and compared with the score and model grade recorded. |   |   |   |   |   |   |   |   |
| Scores in the log | 9792 |   |   |   |   |   |   |   |
| Scores recomputed | 9792 |   |   |   |   |   |   |   |
| Code not in the scorecard, so cannot be recomputed | 0 |   |   |   |   |   |   |   |
| Scores and grades that match | 9792 |   |   |   |   |   |   |   |
| Scores or grades that differ | 0 |   |   |   |   |   |   |   |
| Area status | Green | Any difference makes the area red. There is no amber (CR-07 5.4). |   |   |   |   |   |   |
| By quarter | Q3 2024 | Q4 2024 | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Q2 2026 |
| Scores in the log | 1128 | 1175 | 1212 | 1168 | 1244 | 1274 | 1262 | 1329 |
| Differences | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Differences found (first 25) |   |   |   |   |   |   |   |   |
| Score | Score date | Score in log | Score recomputed | Grade in log | Grade recomputed |   |   |   |
| None |   |   |   |   |   |   |   |   |

**Sheet: Causes**

| Looking for causes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not part of the CR-07 measures and no limits apply. Expected defaults use the model grade PD. Use it to see where a gap comes from before writing the commentary. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. One segment against the rest |   |   | Segment to single out: | DLV | Delivery-only kitchen |   |   |   |   |   |   |   |
|   | All |   | Segment singled out |   |   |   | Everyone else |   |   |   | Scores this quarter |   |
| Model grade | Scores | Defaults | Scores | Defaults | Expected | Actual / expected | Scores | Defaults | Expected | Actual / expected | Segment | Everyone else |
| Grade 1 | 419 | 6 | 17 | 0 | 0.051 | 0 | 402 | 6 | 1.206 | 4.9751 | 3 | 50 |
| Grade 2 | 471 | 6 | 16 | 0 | 0.096 | 0 | 455 | 6 | 2.73 | 2.1978 | 4 | 82 |
| Grade 3 | 623 | 9 | 41 | 0 | 0.451 | 0 | 582 | 9 | 6.402 | 1.4058 | 7 | 142 |
| Grade 4 | 733 | 18 | 77 | 4 | 1.232 | 3.2468 | 656 | 14 | 10.496 | 1.3338 | 33 | 196 |
| Grade 5 | 762 | 39 | 88 | 9 | 2.376 | 3.7879 | 674 | 30 | 18.198 | 1.6485 | 43 | 179 |
| Grade 6 | 622 | 28 | 95 | 7 | 5.13 | 1.3645 | 527 | 21 | 28.458 | 0.7379 | 35 | 177 |
| Grade 7 | 534 | 66 | 97 | 20 | 9.118 | 2.1935 | 437 | 46 | 41.078 | 1.1198 | 48 | 143 |
| Grade 8 | 494 | 112 | 123 | 43 | 28.413 | 1.5134 | 371 | 69 | 85.701 | 0.8051 | 52 | 128 |
| Total | 4658 | 284 | 554 | 83 | 46.867 | 1.771 | 4104 | 201 | 194.269 | 1.0346 | 225 | 1097 |
| Excess defaults (actual less expected) | 42.864 |   | 36.133 |   |   |   | 6.731 |   |   |   |   |   |
| Gini | 0.5394 |   | 0.514 |   |   |   | 0.5004 |   |   |   |   |   |
| Share of scores this quarter | 1 |   | 0.1702 |   |   |   | 0.8298 |   |   |   |   |   |
| Share of development scores | 1 |   | 0.0514 |   |   |   | 0.9486 |   |   |   |   |   |
| Stability index of model grades, this quarter | 0.1315 |   |   |   |   |   | 0.0853 |   |   |   |   |   |
| Expected defaults if treated one grade worse |   |   | 67.515 |   |   |   |   |   |   |   |   |   |
| 2. New accounts against reviews |   |   |   |   |   |   |   |   |   |   |   |   |
| Score type | Scores | Defaults | Actual default rate | Expected | Actual / expected | Scores this quarter |   |   |   |   |   |   |
| New account | 2089 | 117 | 0.056 | 106.697 | 1.0966 | 546 |   |   |   |   |   |   |
| Annual review | 2569 | 167 | 0.065 | 134.439 | 1.2422 | 776 |   |   |   |   |   |   |
| 3. Each attribute: defaults against what the grades expected |   |   |   |   |   |   |   |   |   |   |   |   |
| A low-risk attribute with far more defaults than expected suggests the scorecard gives it too much credit. With 30 rows, one or two will look unusual by chance. The chance column is approximate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Attribute | Code | Points | Scores | Defaults | Actual default rate | Expected | Actual / expected | Chance of this many or more | Excess defaults |   |   |   |
| Years in business: Under 1 year | Y1 | 8 | 611 | 81 | 0.1326 | 70.611 | 1.1471 | 0.1069 | 10.389 |   |   |   |
| Years in business: 1 to under 3 years | Y2 | 24 | 903 | 70 | 0.0775 | 68.171 | 1.0268 | 0.4267 | 1.829 |   |   |   |
| Years in business: 3 to under 7 years | Y3 | 41 | 1229 | 63 | 0.0513 | 60.991 | 1.0329 | 0.4141 | 2.009 |   |   |   |
| Years in business: 7 to under 15 years | Y4 | 58 | 1114 | 55 | 0.0494 | 30.974 | 1.7757 | 0 | 24.026 |   |   |   |
| Years in business: 15 years or more | Y5 | 79 | 801 | 15 | 0.0187 | 10.389 | 1.4438 | 0.1039 | 4.611 |   |   |   |
| Commercial bureau percentile: No bureau file | C0 | 38 | 524 | 36 | 0.0687 | 36.734 | 0.98 | 0.5744 | -0.734 |   |   |   |
| Commercial bureau percentile: 1 to 20 | C1 | 6 | 600 | 107 | 0.1783 | 82.739 | 1.2932 | 0.0032 | 24.261 |   |   |   |
| Commercial bureau percentile: 21 to 50 | C2 | 34 | 1280 | 82 | 0.0641 | 74.69 | 1.0979 | 0.2066 | 7.31 |   |   |   |
| Commercial bureau percentile: 51 to 80 | C3 | 61 | 1493 | 44 | 0.0295 | 38.337 | 1.1477 | 0.1969 | 5.663 |   |   |   |
| Commercial bureau percentile: 81 to 100 | C4 | 85 | 761 | 15 | 0.0197 | 8.636 | 1.7369 | 0.03 | 6.364 |   |   |   |
| Average days beyond terms: No trade history | D0 | 44 | 621 | 40 | 0.0644 | 37.397 | 1.0696 | 0.3534 | 2.603 |   |   |   |
| Average days beyond terms: 31 or more | D1 | 0 | 346 | 76 | 0.2197 | 55.563 | 1.3678 | 0.0025 | 20.437 |   |   |   |
| Average days beyond terms: 16 to 30 | D2 | 29 | 763 | 68 | 0.0891 | 67.73 | 1.004 | 0.5047 | 0.27 |   |   |   |
| Average days beyond terms: 6 to 15 | D3 | 57 | 1365 | 72 | 0.0527 | 54.66 | 1.3172 | 0.0124 | 17.34 |   |   |   |
| Average days beyond terms: 0 to 5 | D4 | 88 | 1563 | 28 | 0.0179 | 25.786 | 1.0859 | 0.3562 | 2.214 |   |   |   |
| Guarantor personal credit score: No guarantor (corporate or public body) | P0 | 47 | 1123 | 61 | 0.0543 | 48.675 | 1.2532 | 0.0452 | 12.325 |   |   |   |
| Guarantor personal credit score: Below 620 | P1 | 5 | 440 | 56 | 0.1273 | 55.356 | 1.0116 | 0.4846 | 0.644 |   |   |   |
| Guarantor personal credit score: 620 to 679 | P2 | 26 | 913 | 75 | 0.0821 | 71.481 | 1.0492 | 0.3495 | 3.519 |   |   |   |
| Guarantor personal credit score: 680 to 739 | P3 | 49 | 1253 | 56 | 0.0447 | 46.884 | 1.1944 | 0.1021 | 9.116 |   |   |   |
| Guarantor personal credit score: 740 or above | P4 | 72 | 929 | 36 | 0.0388 | 18.74 | 1.921 | 0.0002 | 17.26 |   |   |   |
| Customer segment: Institutional (schools, care homes, public) | INS | 66 | 578 | 10 | 0.0173 | 12.514 | 0.7991 | 0.8026 | -2.514 |   |   |   |
| Customer segment: Hotel and resort | HTL | 52 | 420 | 16 | 0.0381 | 13.498 | 1.1854 | 0.2797 | 2.502 |   |   |   |
| Customer segment: Quick-service restaurant | QSR | 41 | 1046 | 52 | 0.0497 | 41.492 | 1.2533 | 0.0602 | 10.508 |   |   |   |
| Customer segment: Full-service restaurant | FSR | 30 | 1652 | 88 | 0.0533 | 95.17 | 0.9247 | 0.7895 | -7.17 |   |   |   |
| Customer segment: Caterer and mobile | CAT | 19 | 408 | 35 | 0.0858 | 31.595 | 1.1078 | 0.2889 | 3.405 |   |   |   |
| Customer segment: Delivery-only kitchen | DLV | 22 | 554 | 83 | 0.1498 | 46.867 | 1.771 | 0 | 36.133 |   |   |   |
| Bank balance to requested line: Below 0.5x | B1 | 7 | 815 | 89 | 0.1092 | 87.535 | 1.0167 | 0.4507 | 1.465 |   |   |   |
| Bank balance to requested line: 0.5x to under 1x | B2 | 25 | 1433 | 96 | 0.067 | 90.038 | 1.0662 | 0.2726 | 5.962 |   |   |   |
| Bank balance to requested line: 1x to under 2x | B3 | 43 | 1475 | 75 | 0.0508 | 47.195 | 1.5892 | 0.0001 | 27.805 |   |   |   |
| Bank balance to requested line: 2x or more | B4 | 62 | 935 | 24 | 0.0257 | 16.368 | 1.4663 | 0.0438 | 7.632 |   |   |   |

**Sheet: Trace**

| Trace a score to its outcome |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type up to 12 score numbers in the yellow cells. Use this for the reviewer check and for Internal Audit. An outcome shows only for scores in the performance population. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Score | Account | Score date | Status | Score in log | Score recomputed | Model grade | Grade recomputed | Final grade | Window closes | In performance population | Counted as default | Events on the account | Events in the window | First event | Type |
| S419325 | 220472 | 2025-06-17 | A | 639 | 639 | 4 | 4 | 4 | 2026-06-17 | Yes | Yes | 2 | 2 | 2026-04-10 | D90 |
| S410261 | 233244 | 2024-07-02 | A | 579 | 579 | 6 | 6 | 6 | 2025-07-02 | Yes | Yes | 2 | 2 | 2024-10-15 | D90 |
| S410254 | 218444 | 2024-07-02 | A | 610 | 610 | 5 | 5 | 3 | 2025-07-02 | Yes | Yes | 1 | 1 | 2025-05-05 | D90 |
| S410256 | 218768 | 2024-07-02 | A | 530 | 530 | 8 | 8 | 8 | 2025-07-02 | Yes | No | 1 | 0 | 2026-03-20 | D90 |
| S411471 | 209601 | 2024-08-20 | A | 729 | 729 | 1 | 1 | 1 | 2025-08-20 | Yes | Yes | 2 | 2 | 2024-12-02 | D90 |
| S410234 | 208147 | 2024-07-01 | A | 736 | 736 | 1 | 1 | 1 | 2025-07-01 | Yes | No | 0 | 0 |   |   |
| S410264 | 238232 | 2024-07-02 | V | 644 | 644 | 4 | 4 | 4 | 2025-07-02 | No | n/a | 0 | 0 |   |   |
| S428308 | 233917 | 2026-05-08 | A | 551 | 551 | 7 | 7 | 4 | 2027-05-08 | No | n/a | 0 | 0 |   |   |
| A score counts as a default if at least one event is dated after the score date and on or before the date the window closes. D90 = 90 days past due, CHO = charge-off, BKR = bankruptcy, LGL = placed with counsel or agency. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Reference**

| Reference tables |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from TCS3\_reference\_tables.xlsx. These are the approved model tables. Change them only if the model itself is changed and approved. |   |   |   |   |   |   |   |
| Grade table and development sample |   |   |   |   |   |   |   |
| Grade | Standard terms | Score from | (score range) | Score to | Assigned 12-month PD | Development scores | Development defaults |
| 1 | 30 days, full line | 725 | 725 to 817 | 817 | 0.003 | 1491 | 5 |
| 2 | 30 days, full line | 695 | 695 to 724 | 724 | 0.006 | 1513 | 9 |
| 3 | 30 days, full line | 665 | 665 to 694 | 694 | 0.011 | 1995 | 21 |
| 4 | 21 days, full line | 635 | 635 to 664 | 664 | 0.016 | 2231 | 35 |
| 5 | 21 days, full line | 605 | 605 to 634 | 634 | 0.027 | 2166 | 59 |
| 6 | 14 days, full line | 575 | 575 to 604 | 604 | 0.054 | 1833 | 99 |
| 7 | 14 days, half line | 540 | 540 to 574 | 574 | 0.094 | 1501 | 141 |
| 8 | 7 days, line capped at \$25,000 | 410 | 410 to 539 | 539 | 0.231 | 1270 | 294 |
| Total |   |   |   |   |   | 14000 | 663 |
| Scorecard: score = 365 plus the points for each of the six characteristics |   |   |   |   | Constant | 365 |   |
| Log field | Characteristic | Attribute code | Attribute | Points | Development scores |   |   |
| yib | Years in business | Y1 | Under 1 year | 8 | 1353 |   |   |
| yib | Years in business | Y2 | 1 to under 3 years | 24 | 2646 |   |   |
| yib | Years in business | Y3 | 3 to under 7 years | 41 | 3796 |   |   |
| yib | Years in business | Y4 | 7 to under 15 years | 58 | 3413 |   |   |
| yib | Years in business | Y5 | 15 years or more | 79 | 2792 |   |   |
| cbs | Commercial bureau percentile | C0 | No bureau file | 38 | 1566 |   |   |
| cbs | Commercial bureau percentile | C1 | 1 to 20 | 6 | 1722 |   |   |
| cbs | Commercial bureau percentile | C2 | 21 to 50 | 34 | 3898 |   |   |
| cbs | Commercial bureau percentile | C3 | 51 to 80 | 61 | 4315 |   |   |
| cbs | Commercial bureau percentile | C4 | 81 to 100 | 85 | 2499 |   |   |
| dbt | Average days beyond terms, last 6 months | D0 | No trade history | 44 | 2008 |   |   |
| dbt | Average days beyond terms, last 6 months | D1 | 31 or more | 0 | 1004 |   |   |
| dbt | Average days beyond terms, last 6 months | D2 | 16 to 30 | 29 | 2066 |   |   |
| dbt | Average days beyond terms, last 6 months | D3 | 6 to 15 | 57 | 3862 |   |   |
| dbt | Average days beyond terms, last 6 months | D4 | 0 to 5 | 88 | 5060 |   |   |
| pgs | Guarantor personal credit score | P0 | No guarantor (corporate or public body) | 47 | 3416 |   |   |
| pgs | Guarantor personal credit score | P1 | Below 620 | 5 | 1381 |   |   |
| pgs | Guarantor personal credit score | P2 | 620 to 679 | 26 | 2843 |   |   |
| pgs | Guarantor personal credit score | P3 | 680 to 739 | 49 | 3761 |   |   |
| pgs | Guarantor personal credit score | P4 | 740 or above | 72 | 2599 |   |   |
| seg | Customer segment | INS | Institutional (schools, care homes, public) | 66 | 2100 |   |   |
| seg | Customer segment | HTL | Hotel and resort | 52 | 1455 |   |   |
| seg | Customer segment | QSR | Quick-service restaurant | 41 | 3323 |   |   |
| seg | Customer segment | FSR | Full-service restaurant | 30 | 4948 |   |   |
| seg | Customer segment | CAT | Caterer and mobile | 19 | 1455 |   |   |
| seg | Customer segment | DLV | Delivery-only kitchen | 22 | 719 |   |   |
| bnk | Average bank balance to requested line | B1 | Below 0.5x | 7 | 2406 |   |   |
| bnk | Average bank balance to requested line | B2 | 0.5x to under 1x | 25 | 4234 |   |   |
| bnk | Average bank balance to requested line | B3 | 1x to under 2x | 43 | 4252 |   |   |
| bnk | Average bank balance to requested line | B4 | 2x or more | 62 | 3108 |   |   |
| Override reason codes (Up = better final grade than model grade) |   |   |   |   |   |   |   |
| Code | Reason | Direction |   |   |   |   |   |
| R01 | Financial statements reviewed, stronger than score shows | Up |   |   |   |   |   |
| R02 | Guarantee or security taken | Up |   |   |   |   |   |
| R03 | Parent or group support | Up |   |   |   |   |   |
| R04 | Sales request, strategic account | Up |   |   |   |   |   |
| R05 | Adverse trade or bureau information since score | Down |   |   |   |   |   |
| R06 | Ownership or management change | Down |   |   |   |   |   |
| R07 | Site visit or sales rep concern | Down |   |   |   |   |   |

… (3 more sheets in the original file: Log, Events, Calc)
