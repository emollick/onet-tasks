# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Steering\_Group\_Memo\_October\_Trial.docx

[Open the file](output/Steering_Group_Memo_October_Trial.docx) · Word document, 121 KB

**Memo**

**What to put in the October trial slot, and whether the 94% is right**

**To:** Technology steering group (Roger Rivera, Joe Howell, the finance director, Carmen Richardson)  
**From:** Tuan Coleman **Date:** July 16, 2026 **For decision:** Tuesday, July 21, 2026

Sources are in square brackets. \[4, Table 3\] is paper 4 in the list on the last page. \[calc: Trial\] is my calculation, on that sheet of the workbook. \[ROC s3\] is Joe’s operating profile. \[log\] is last year’s dispatch log.

#### 1. Recommendation

Run one trial in October: **an alarm limit shared across groups of similar racks, set to one false alarm per rack every 1,000 days** \[4, s3.3\]. It uses readings and servers we already have \[4, s3.1; ROC s2\]. It is the only method and setting in the eight papers that meets both of Joe’s rules for the analytics queue: no more than 30 tickets a day, and at least one ticket in eight a useful catch \[ROC s3\].

A useful catch is a ticket raised at least four hours before the rack’s own high-temperature alarm, for a confirmed failure with product at risk \[ROC s4\]. We had 742 such failures last year \[log\]. If the method did as well on every rack we monitor as it did in the study, I would expect about **230 useful catches a year, 3.4 false tickets a day, and 6.4 tickets opened for each useful catch** \[calc: Results\]. The margin is thin. The study’s sample size alone puts that 6.4 anywhere from 5 to just over 8 \[calc: Calc\], and Joe’s limit is 8. The study covers only racks like 1,314 of ours; on those alone, expect about 131 useful catches a year at much the same ratio \[calc: Calc\]. I still prefer this to an empty slot. Nobody is dispatched on a trial ticket \[ROC s5\], and it would take about 23 analyst hours at most \[calc: Trial\].

I need three decisions on July 21:

1.  **Approve the trial** with the settings and the stop rule in section 5.

2.  **Stop our server averaging away readings older than 180 days.** It is a setting we chose in 2021 to save disk space \[ROC s2\]. If it changes by July 22, we keep everything back to January 23; each day’s delay loses a day \[calc: Trial\]. The trial can run without this, but later options cannot. I have not priced the disk space.

3.  **Decline Brightloop’s October pilot** and let its July 31 terms lapse. After the free period its price comes to about \$405,000 a year for the fleet \[calc: Other_checks, from the \$14 a rack in the Brightloop email\].

#### 2. Roger’s question: is the 94% right?

No, not as it was put to you. It is a real score from a published test, but it is not the share of failures caught before product is lost. You can say this to a customer:

| “The 94% is a score from a research test, and that test starts its clock when the rack’s own alarm goes off, so it doesn’t measure early warning. When an independent university ran the same model on 318 American racks, it gave at least four hours’ warning on 29% of failures, about the same as much simpler tools. We plan to test early warning on our own racks this fall.” |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

The last sentence holds only if the group approves the trial. The support for the rest:

- **What was scored.** In the test data a failure starts at the rack controller’s high-temperature alarm \[3, s4.2\]. The model’s first flag came a median of 47 minutes after that \[1, s5.1\]. By Joe’s definition none of it counts.

- **The test is easy to pass.** One flagged reading earns credit for the whole failure \[1, s4.3\]. I calculated that a detector flagging readings at random would score about 93% on it \[calc: Check_94\].

- **The independent result.** The model gave four hours’ warning on 76 of 264 failures, or 29%. A small regression model gave it on 91, or 34%, a gap within chance \[2, Table 3, s5.2\]. With our mix of failures the 29% becomes 26%, at 47 tickets for each useful catch, or 32 at a stricter setting \[calc: Results\]. The 2023 model Joe switched off needed about 40 \[ROC s3\].

- **“Three independent studies.”** The first study’s lead author and two colleagues own equity in Brightloop \[1, disclosures\]. The second is the one just quoted. The third only counts papers (section 3).

- **An open question.** The model was trained on records from the same Norwegian and Swedish archive the test data was cut from \[1, Table 1; 3, s2.1\]. The paper says the test files were left out \[1, s3.3\]. It does not say whether other records from the same racks were.

- **In fairness to Brightloop,** the independent test used the research version, and the commercial one may differ \[2, s6.2\]. If theirs is better, they can show it on our own records without taking the October slot (section 4). Waiting costs us little.

One customer has already repeated the 94% to his board. I would call him before he uses it again.

#### 3. What is changing in the research, and how solid it is

**How methods are scored is changing, and that changes which one wins.** Up to 2024, 2 of 16 published comparisons counted whole failures at a false-alarm rate or limit fixed beforehand. Since then it is 8 of 18. Under the older, lenient scoring, large pretrained models such as FrostFM came first in 14 of 15 comparisons that included one. Counting whole failures, they came first in 1 of 4, and in none of the 3 on working fleets. The survey’s 76% adds these together \[calc: Survey_recount, from 8, Table 1\].

**The false-alarm rate is becoming something the desk chooses.** Paper 4 fixes the rate first and then reports how many failures are found. Limits set rack by rack came within a tenth of the chosen rate \[4, s5.1\]. Limits shared by a group ran over it, mostly in summer \[4, s5.2\].

**What has not changed is sudden failure.** Compressor and control failures are 308 of our 742, or 42% \[log\]. All three field studies say these rarely give warning in controller data \[2, s5.2; 4, s5.1; 5, s4\]. No method in this review gets past that.

**How solid is it?** Good on direction, thin on size. Three studies measured four-hour warning on working American racks: 318, 214 and 164 of them \[2, s2.2; 4, s4; 5, s3.1\]. Each covers a single operator, contractor or pair of chains. Paper 4, which I lean on most, is a preprint: not peer reviewed, and not repeated by anyone else in our folder. All three fleets also fail far more often than ours, at 0.8 to 1.2 failures per rack per year against our 0.3, so the same false-alarm rate buys us fewer catches. Paper 4’s headline setting costs 4 tickets per useful catch on its own racks and 14 on ours \[calc: Other_checks\]. That is why every figure in section 4 is restated for our failures.

#### 4. Verdict on each technique

| **Technique**                                               | **Verdict** | **Useful catches a year** | **False tickets a day** | **Tickets per useful catch** | **Why, and what would change my mind**                                                                                                                                                                                                                                                                                                                             |
|-------------------------------------------------------------|-------------|---------------------------|-------------------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Alarm limit shared by a group of similar racks, 0.001 \[4\] | **TRIAL**   | 230                       | 3.4                     | 6.4                          | The only one that passes both desk rules. At 0.002, the next setting up, it needs 11 tickets per useful catch and fails.                                                                                                                                                                                                                                           |
| Alarm limit set rack by rack, 0.005 \[4\]                   | **WATCH**   | 363                       | 13.0                    | 14                           | Finds more failures, but fails one in eight. It needs 250 fault-free days per rack \[4, s3.3\], more than we keep, and even then cannot be set low enough \[calc: Trial\]. **Would change my mind:** about 500 such days, which permits 0.002 (fall 2027 if we change the server now \[calc: Trial\]), and 8 tickets or fewer per useful catch on our own history. |
| Physics model plus correction \[5\]                         | **WATCH**   | 255                       | 11.9                    | 18                           | The 71% claim is any warning at all; four hours or more is 59% \[5, Table 2\]. Two-thirds of its failures were leaks and condenser airflow, against 28% of ours. Only one setting was recorded \[5, s5\]. **Would change my mind:** results at a stricter setting, with about 60% fewer false alarms and the same catches \[calc: Calc\].                          |
| FrostFM, the model behind Brightloop, 0.005 \[1, 2\]        | **WATCH**   | 143                       | 12.1                    | 32                           | Shown at its best setting. Level with simple tools on racks it had not seen. **Would change my mind:** Brightloop scores our stored readings from the trial weeks without seeing the failures, and needs 8 tickets or fewer per useful catch. That uses no trial slot, but customers must agree to share the data.                                                 |
| Chronolith, a general pretrained model, 0.010 \[2\]         | **DROP**    | 183                       | 24.1                    | 49                           | No better than the moving average below. It was never trained on refrigeration data \[2, s3\].                                                                                                                                                                                                                                                                     |
| Regression model with a fixed limit, 0.005 \[2\]            | **DROP**    | 177                       | 12.1                    | 26                           | Too many tickets on its own. The trial uses the same kind of model with a better limit.                                                                                                                                                                                                                                                                            |
| Moving average, 0.010 \[2\]                                 | **DROP**    | 201                       | 24.1                    | 45                           | Too many tickets.                                                                                                                                                                                                                                                                                                                                                  |
| AmpNet, motor-current sensing \[6\]                         | **DROP**    |                           |                         |                              | We have no such sensors and no budget before 2027 \[ROC s2\]. It recognized faults already present on 12 compressors; it did not show early warning \[6, s2, s5\].                                                                                                                                                                                                 |
| Language-model alarm triage \[7\]                           | **DROP**    |                           |                         |                              | It sorts alarms already raised, so it gives no early warning. Its 31% cut compares summer with winter \[7, Table 1\]. Our dispatches fell 34% across the same months with nothing installed \[calc: Other_checks\].                                                                                                                                                |

(picture: Bar chart of tickets opened per useful catch for each technique. Only the shared limit at 0.001 is under the desk limit of 8.)

Bar colors follow the verdicts. A setting such as 0.005 is the chance of a false alarm per rack per day. All catch and ticket figures are calculated for all 2,412 racks \[calc: Results\], and assume each fault type is caught as often on our racks as in the study. Tickets per useful catch is a minimum for papers 2 and 4, which do not report tickets that came too late. Blank means the paper cannot support the number. Papers 3 and 8 are a data set and a survey, so they get no verdict. I would not accept a score on paper 3’s data as evidence of early warning.

#### 5. The October trial

Each rack gets a simple model of its normal behavior. Each day’s worst departure from normal is compared with past fault-free days on similar racks, and a ticket is raised only if it is more extreme than all but one in 1,000.

| **Setting**      | **Value**                                                                                                                                                                                                                                                                                                                    |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| False-alarm rate | 0.001 per rack per day, pooled by group (“family-wise” in the paper) \[4, s3.3, Table 3\]                                                                                                                                                                                                                                    |
| Racks            | 400, drawn at random within groups of the same refrigerant, compressor count and controller type, 25 or more to a group. Five-minute history, power meter, and R-448A, R-449A or R-407A only. We have 1,314 racks with that history and refrigerant \[calc: Inputs\]. CO2, R-404A and 15-minute racks are outside the study. |
| Model            | Predict suction pressure, rack power, liquid-line and case temperature from outdoor temperature, hour, weekday and defrost. Fit on 60 days \[4, s3.1\]. The paper does not say which; I would spread them across all the months we hold.                                                                                     |
| Comparison days  | All other fault-free days we hold. Leave out days with an open work order and the seven days before one \[4, app. B\].                                                                                                                                                                                                       |
| Tickets          | At most one per rack per day \[ROC s3\]. My additions: repeats within three days join the open ticket \[as in 5, s2.3\], and none is raised once the controller has alarmed.                                                                                                                                                 |
| Freeze           | Everything fixed by October 4 and unchanged to December 27. A rack that gets a new compressor or refrigerant leaves the trial.                                                                                                                                                                                               |

**What to expect.** On 400 racks over twelve weeks, about 25 failures, 8 useful catches and 35 to 55 tickets, or about 23 hours of one analyst’s time at most \[calc: Trial; 25 minutes a ticket from 5, s4.4\]. The trial needs no license and no new hardware. Analytics must write the code, because the authors have not released theirs \[4, app. B\]. Joe would need to supply compressor counts and controller types; they are not in his profile. Our comparison days will lean toward summer, so the fall count of both tickets and catches could come in lower than this.

##### The rule when the twelve weeks end

Count on Monday, January 11, 2027, so that tickets from the last day have 14 days to prove themselves. A ticket is a useful catch if the same rack has a confirmed failure with product at risk within 14 days, and the ticket beat the controller alarm by four hours.

| **Result on the 400 racks**                                             | **What we do**                                                                                                                                                                                                                                      |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Continue:** 5 or more useful catches, and 6 or fewer tickets for each | Run it again in the April to June slot, still in shadow, into the heat. It does not go to the desk yet.                                                                                                                                             |
| **Stop:** fewer than 3 useful catches, or more than 8 tickets for each  | Switch it off. The April slot is open to something else.                                                                                                                                                                                            |
| **Anything in between**                                                 | Score the rest of the 1,314 racks for the same weeks with limits frozen before October 5. Nobody sees those tickets. All racks together must give 6 or fewer tickets per useful catch, or we stop. If Joe does not want the extra scoring, we stop. |

The line is 6, not 8, because fall flatters the method. In the study, false alarms ran 2.75 times higher from June to September than in the cooler months \[4, s5.2\]. About 6 in the fall works out to 8 over a year \[calc: Trial\]. The minimums of 5 and 3 are my judgment. Joe’s cap of 30 tickets a day scales to 5 a day on 400 racks, and I expect fewer than one. If the method does as well as in the study’s cooler months, the 400 racks say “continue” about four times in five. If the truth is one useful ticket in twelve, they say it less than once in 100 \[calc: Trial\].

**What the trial can show:** how many tickets a day the method raises on our racks, whether the share worth opening is closer to one in six or one in twelve, how much warning the catches give, and whether it runs reliably on our server.

**What it cannot show:** summer, when I calculate 7.9 tickets per useful catch, right at Joe’s limit \[calc: Trial\]; CO2, R-404A or 15-minute racks; which fault types it catches, since 8 catches is too few to split; the exact catch rate, since chance alone could make that 8 anything from 2 to 14 \[calc: Trial\]; or product saved, since nobody is dispatched.

##### What I assumed

Each fault type is caught as often on our racks as in the study. Last year’s failures are a normal year, since we have only one year of log. The papers’ “confirmed fault that ended in a controller alarm” is the same as our “confirmed, product at risk”; none of them recorded product risk. The 14-day window is borrowed from paper 5 \[5, s3.3\], and Joe should confirm it. The full list is in the workbook \[Inputs\].

##### Papers

**1** Munoz 2025, FrostFM. **2** Nelson 2026, independent transfer test. **3** CRB Consortium 2024, CRB-24 data set. **4** Morgan 2026, alarm budgets, preprint. **5** Bennett 2025, physics-guided model. **6** Rotating Equipment Diagnostics Laboratory 2024, AmpNet. **7** Store Systems Research Group 2026, language-model triage. **8** Working Group 2026, survey. Full titles are in the workbook, sheet Read_me.

## Steering\_Group\_Workbook.xlsx

[Open the file](output/Steering_Group_Workbook.xlsx) · Excel workbook, 162 KB

**Sheet: Read\_me**

| Research review for the technology steering group: workbook |   |
|---|---|
| Supports the memo of 16 July 2026. Formulas are live; change a blue cell and everything below it moves. |   |
| Start with | Results. One block per paper: claim, measurement, and what it comes to on our fleet. Then Trial for the October numbers and the rule. |
| Results | The answer to the request. F to H are the three numbers asked for; grey cells are blank because the paper cannot support them, with the reason alongside. |
| Inputs | Desk rules, fleet, and eight assumptions (A1 to A8). |
| Our\_failures | Failures counted live from the log, by type, refrigerant, history interval and month. |
| Published | Counts typed from papers 2, 4 and 5. |
| Calc | The arithmetic behind Results. Also shows each method on only the racks its study covers, and a rough error range. |
| Trial | Expected catches and tickets, the line of 6, the odds of each outcome, and history dates. |
| Check\_94 | The 94% taken apart, for Roger's question. |
| Survey\_recount | Paper 8 Table 1, recounted by how each comparison was scored. |
| Other\_checks | Season effect in paper 7, the twelve compressors in paper 6, failure rates, vendor price. |
| Tie\_out | Typed numbers against printed totals. |
| Dispatch\_Log | Unaltered copy of the log, same cell addresses. |
| Colors | Blue text: typed from a source, named on the same row or in the sheet note. Black: formula or label. Yellow: the numbers the recommendation rests on. Grey: deliberately blank. |
| Useful catch | A ticket at least four hours before the controller high-temperature alarm, for a failure with disposition CF and product risk Y (ROC-OP-07 s4). |
| Tickets per useful catch | All tickets divided by useful catches. The desk needs 8 or fewer. |
| Rate such as 0.001 | Chance of a false alarm per rack per day. 0.001 means one false alarm per rack every 1,000 days, if the limit holds. |
| Paper 1 | S. Munoz, FrostFM Team. FrostFM. Proc. 9th MLRB, 2025. |
| Paper 2 | R. Nelson, Lakeshore group. Do pretrained models transfer? J. Applied Telemetry Analytics 11(1), 2026. |
| Paper 3 | CRB Consortium. CRB-24. Refrigeration Data Letters 3, 2024. |
| Paper 4 | D. Morgan, Fleet Reliability Group. Alarm budgets by construction. Preprint v2, 9 June 2026, not peer reviewed. |
| Paper 5 | R. Bennett. Physics-guided residual models. Building Systems Diagnostics 18(4), 2025. |
| Paper 6 | Rotating Equipment Diagnostics Laboratory. AmpNet. Trans. Industrial Sensing and Diagnostics 9, 2024. |
| Paper 7 | Store Systems Research Group. Language-model triage. Service Operations and Field Analytics, May 2026. |
| Paper 8 | Working Group on Learning for Building Systems. Survey 2022 to 2026. Annual Review of Building Systems Informatics 7, March 2026. |
| ROC-OP-07 | Remote Operations Center operating profile, revision 6, 6 July 2026. |
| Log | Dispatch log, 1 July 2025 to 30 June 2026, report RD-114. |

**Sheet: Results**

| Results: what each paper comes to on our fleet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Full fleet: 2,412 racks and 742 failures, under ROC-OP-07 section 4 definitions. All numbers in F to J are calculated here; blank means the paper cannot support the number. |   |   |   |   |   |   |   |   |   |   |   |
| Paper | Study | What it claims | How it was measured | Method and setting | Useful catches a year | False tickets a day | Tickets per useful catch | Within 30 a day? | At least 1 in 8 useful? | If blank, why. If not, what to know | Source |
| 1 | Munoz 2025, FrostFM | F1 of 94.2% on CRB-24; first on three benchmarks; "ready for use as an early-warning layer". | Readings, not faults. One flagged reading credits the whole fault interval. Threshold picked for best F1 on the test data. The interval starts at the controller alarm. | FrostFM as published |   |   |   |   |   | Catches: nothing was measured before the controller alarm (paper 1 s4.3; paper 3 s4.2). False tickets: errors are counted in readings at a threshold fitted to the test set, with no alarm rate. Tickets per catch: needs both. Random flags score about 93% on this test (Check\_94). See paper 2 for the … | Paper 1 abstract, s4.3, Table 3, s5.1; paper 3 s4.2 |
| 2 | Nelson 2026, transfer evaluation | On 318 US racks FrostFM finds 53% of faults, 29% four hours early. Two inexpensive methods match it. | 264 confirmed faults on one Midwest operator, 2024. Faults counted once. All methods held to the same false-alarm rate, set on separate data. Four-hour criterion the same as ours. | FrostFM, 0.005 | 143.184 | 12.06 | 31.7431 | yes | no | Research weights, not the commercial version (s6.2). | Paper 2 Tables 1, 3 and 5; s4.1, s4.2, s5.2. Numbers calculated: Calc rows 2a to 2h |
|   |   |   |   | FrostFM, 0.010 | 190.207 | 24.12 | 47.2854 | yes | no | More tickets per useful catch than the 2023 isolation forest Joe turned off (about 40, ROC-OP-07 s3). |   |
|   |   |   |   | FrostFM, 0.020 | 238.856 | 48.24 | 74.7165 | no | no | Over the desk limit of 30 a day. |   |
|   |   |   |   | Chronolith, 0.010 | 182.901 | 24.12 | 49.1342 | yes | no | General model, no refrigeration training. Only this rate is published by fault type. |   |
|   |   |   |   | Regression residual, fixed limit, 0.005 | 176.943 | 12.06 | 25.8775 | yes | no | Default settings, not tuned (s1). Cheapest to run: 40 minutes on a laptop for a year of data. |   |
|   |   |   |   | Regression residual, 0.010 | 228.782 | 24.12 | 39.4812 | yes | no | Differences between the four methods are within sampling error (s5.2). |   |
|   |   |   |   | Regression residual, 0.020 | 272.19 | 48.24 | 65.6887 | no | no | Over the desk limit of 30 a day. |   |
|   |   |   |   | Moving average, 0.010 | 200.907 | 24.12 | 44.8203 | yes | no | Only this rate is published by fault type. |   |
| 3 | CRB Consortium 2024, CRB-24 benchmark | Open data: 327 labelled faults on 38 Norwegian CO2 racks, for comparing methods. | A data set, not a detector. Labels run from controller alarm to work-order closure. Eight-day excerpts chosen to contain a fault. | None |   |   |   |   |   | All three: no detector is proposed. Two reference runs are scored by reading only (s6). The authors say the share of faulty time is far above service and alarm rates need correcting (s7). One country, one refrigerant, highest outdoor temperature 31 C. | Paper 3 s2.3, s4.2, s6, s7 |
| 4 | Morgan 2026, alarm budgets (preprint, not peer reviewed) | 62% of faults found four hours early, with false alarms held near a rate the desk chooses. | Prospective: limits frozen, then 300 days on 214 Texas and Oklahoma racks, 171 confirmed faults. Four-hour criterion the same as ours. A live desk received the per-rack alarms only. | Family limit, 0.001 | 230.115 | 3.3917 | 6.3798 | yes | yes | The only published setting that passes both rules. Rough 95% range and the racks it covers: Calc V to AB. | Paper 4 Tables 1 to 3; s3.2, s3.3, s4, s5.2. Numbers calculated: Calc rows 4a to 4h |
|   |   |   |   | Family limit, 0.002 | 272.889 | 7.4851 | 11.0116 | yes | no | Fails one in eight. |   |
|   |   |   |   | Family limit, 0.005 | 331.782 | 15.9059 | 18.4983 | yes | no | Fails one in eight. |   |
|   |   |   |   | Family limit, 0.010 | 372.313 | 29.9015 | 30.3141 | no | no | At the limit of 30 a day once useful catches are added. |   |
|   |   |   |   | Family limit, 0.020 | 423.563 | 55.7095 | 49.0069 | no | no | Over 30 a day. |   |
|   |   |   |   | Per-rack limit, 0.005 | 363.231 | 13.021 | 14.0844 | yes | no | The headline version. Needs 250 fault-free days; we keep 180 in all. Cannot be set below 0.004 (Trial part 5). |   |
|   |   |   |   | Per-rack limit, 0.010 | 403.762 | 25.3402 | 23.9075 | yes | no | Fails one in eight. |   |
|   |   |   |   | Per-rack limit, 0.020 | 448.4 | 49.9397 | 41.6512 | no | no | Over 30 a day. |   |
| 5 | Bennett 2025, physics-guided residual | 71% of 203 faults found ahead of the controller; 0.09 false alarms per site per week. | 52 weeks at 63 south-eastern stores, each store held out in turn. The 71% is any lead at all; four hours or more is 59%. One limit only. | Limit 3.2 SD | 255.299 | 11.9194 | 18.4098 | yes | no | Two-thirds of its faults were leaks and condenser airflow, against 28% of ours, so 59% becomes 34%. The false rate cannot be lowered: scores below the limit were not stored (s5). A false alarm here also required the contractor to find nothing, so the count may be low by our definition (s3.3). | Paper 5 Tables 1 and 2; s3.1, s3.3, s5. Numbers calculated: Calc row 5a |
| 6 | REDL 2024, AmpNet | 98.7% accuracy naming compressor faults from motor current. | Twelve compressors, each recorded healthy and in one known fault. Overlapping ten-second windows shuffled between training and test, so near-copies sit in both. | AmpNet |   |   |   |   |   | Catches: faults were already present; no warning time was measured (s5). False tickets: no service period. Tickets per catch: needs both. Also cannot run here: it needs current sampled far above 50 Hz (s4.1) and we have no such sensor (ROC-OP-07 s2). | Paper 6 s2, s2.1, s4.1, s5, Table 1 |
| 7 | SSRG 2026, language-model triage | Dispatches down 31% at 64 stores. | Before and after: May to August against October to January, all stores switched together, no comparison group. | Triage of controller alarms |   |   |   |   |   | Catches: it sorts alarms the controller has already raised, so it cannot give four hours of warning. False tickets and tickets per catch: it raises no tickets of its own, and none are reported. The 31% matches a seasonal fall: our dispatches fell 34% between the same months with nothing installed … | Paper 7 Table 1, s2, s3, s5.1; our log |
| 8 | Working Group 2026, survey | Pretrained models first in 16 of 21 comparisons (76%); "evidence has converged". | A count of papers, whichever way each was scored. No significance tests. | None |   |   |   |   |   | All three: no detector is tested and no alarm rate is given. Recounted by scoring: pretrained models are first in 14 of 15 under the lenient rule, 1 of 4 when faults are counted at a fixed alarm rate, 0 of 3 on working fleets (Survey\_recount). | Paper 8 abstract, s2.2, Table 1 |
| Columns F to J are calculated (Calc sheet) from the tables named in column L, the dispatch log and ROC-OP-07. They assume each method would do as well, type by type, on every one of our racks (Inputs, A1 and A2). |   |   |   |   |   |   |   |   |   |   |   |
| Tickets per useful catch counts false tickets plus useful catches. It is a floor for papers 2 and 4, which do not report late alarms (Inputs, A5). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed from a source. Black = formula. |   |   |   |   |   |   |
| Desk rules and calendar |   |   |   |   |   |   |
| Item | Value | Source or basis |   |   |   |   |
| Analytics tickets allowed per day, whole fleet | 30 | ROC-OP-07 s3 |   |   |   |   |
| At least one ticket in this many must be a useful catch | 8 | ROC-OP-07 s3 |   |   |   |   |
| Warning needed for a useful catch, hours | 4 | ROC-OP-07 s4 |   |   |   |   |
| Days in the year | 365 | Dispatch log covers 1 Jul 2025 to 30 Jun 2026 |   |   |   |   |
| Trial racks, maximum | 400 | ROC-OP-07 s5 |   |   |   |   |
| Trial start | 2026-10-05 | ROC-OP-07 s5 |   |   |   |   |
| Trial end | 2026-12-27 | ROC-OP-07 s5 |   |   |   |   |
| Trial days | 84 | Calculated |   |   |   |   |
| Full-resolution history kept, days | 180 | ROC-OP-07 s2. A setting on our own server. |   |   |   |   |
| Desk minutes per analytics ticket | 25 | Paper 5 s4.4 (contractor estimate, not ours) |   |   |   |   |
| Paper 5 study days | 364 | Paper 5 s3.1 (52 weeks) |   |   |   |   |
| Paper 5 racks | 164 | Paper 5 s3.1 |   |   |   |   |
| Brightloop price, \$ per rack per month | 14 | Smith email to Rivera, 9 July 2026 |   |   |   |   |
| Racks (ROC-OP-07 s1 table) |   |   |   |   |   |   |
| Refrigerant | R-448A/449A | R-404A | R-407A | R-744 (CO2) | All | Source or basis |
| Racks | 1312 | 611 | 285 | 204 | 2412 | ROC-OP-07 s1 |
| of which 15-minute history | 230 | 107 | 53 | 36 | 426 | ROC-OP-07 s1 |
| of which 5-minute history | 1082 | 504 | 232 | 168 | 1986 | Calculated |
| Where each field study has evidence: 1 = refrigerant was in the study |   |   |   |   |   |   |
| Study | R-448A/449A | R-404A | R-407A | R-744 (CO2) | Racks in scope | Source or basis |
| Paper 2 | 1 | 1 | 0 | 0 | 1586 | Paper 2 s2.2: R-448A, R-449A, R-404A. Five-minute racks only. |
| Paper 4 | 1 | 0 | 1 | 0 | 1314 | Paper 4 s4: R-448A, R-449A, R-407A. Five-minute racks only. |
| Paper 5 | 1 | 1 | 1 | 0 | 1818 | Paper 5 s3.1: R-404A, R-448A, R-407A. Assumption: R-449A counted too, because our log does not separate it from R-448A. Five-minute racks only. |
| Assumptions I made (change the cell named, or tell me the assumption is wrong) |   |   |   |   |   |   |
| A1 Type-by-type transfer | A fault type is found on our racks as often as on the paper's racks. Only the mix of types and the number of failures are changed to ours. |   |   |   |   |   |
| A2 Full-fleet columns | Results!F:J apply each paper to all 2,412 racks so methods can be compared. 426 racks store 15-minute data and 204 are CO2; no field study covers either. Calc columns V to AB show the racks each study really speaks to. |   |   |   |   |   |
| A3 What the papers call a fault | Papers 2, 4 and 5 count technician-confirmed faults that ended in a controller high-temperature alarm. None records product risk. I treat those as equal to our CF and Y. All 742 of ours had a controller alarm (Our\_failures). |   |   |   |   |   |
| A4 False tickets | Paper rate per fault-free rack-day times all rack-days. Days with a fault open are not removed; they are too few to matter. |   |   |   |   |   |
| A5 Tickets per useful catch is a floor | Tickets = false tickets + useful catches. Papers 2 and 4 do not say how many alarms came with under four hours to spare; those would add tickets. Paper 5 does say, so its late alarms are included. |   |   |   |   |   |
| A6 Paper 2 rate | The set rate (0.005, 0.010, 0.020) is used. Realized rates at evaluation lay between 0.0091 and 0.0117 for the 0.010 setting (paper 2 appendix). |   |   |   |   |   |
| A7 Matching window in the trial | A failure within 14 days of a ticket on the same rack belongs to that ticket (borrowed from paper 5 s3.3). ROC-OP-07 sets no upper limit. Joe to confirm. |   |   |   |   |   |
| A8 Year | FY26 failures are taken as a normal year. There is only one year of log. |   |   |   |   |   |

**Sheet: Our\_failures**

| Our failures, counted from the dispatch log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every count is a live COUNTIFS on the Dispatch\_Log sheet. A failure is disposition CF and product risk Y (ROC-OP-07 s4). |   |   |   |   |   |   |   |
| All racks |   |   |   |   |   |   |   |
| Fault type (log code) | R-448A/449A | R-404A | R-407A | R-744 (CO2) | All | Share | Source |
| Compressor | 121 | 53 | 27 | 13 | 214 | 0.2884 | Counted from log, code CMP |
| Refrigerant leak | 73 | 23 | 14 | 8 | 118 | 0.159 | Counted from log, code LEAK |
| Expansion valve / liquid line | 49 | 20 | 5 | 9 | 83 | 0.1119 | Counted from log, code EXV |
| Condenser fan, coil | 51 | 26 | 7 | 8 | 92 | 0.124 | Counted from log, code COND |
| Evaporator, icing, defrost | 80 | 40 | 12 | 9 | 141 | 0.19 | Counted from log, code EVAP |
| Controls, sensor, power | 49 | 29 | 11 | 5 | 94 | 0.1267 | Counted from log, code CTRL |
| All | 423 | 191 | 76 | 52 | 742 | 1 | Calculated |
| Racks with five-minute history |   |   |   |   |   |   |   |
| Fault type (log code) | R-448A/449A | R-404A | R-407A | R-744 (CO2) | All | Share | Source |
| Compressor | 97 | 49 | 25 | 13 | 184 | 0.2953 | Counted from log, code CMP |
| Refrigerant leak | 62 | 19 | 9 | 5 | 95 | 0.1525 | Counted from log, code LEAK |
| Expansion valve / liquid line | 38 | 18 | 5 | 8 | 69 | 0.1108 | Counted from log, code EXV |
| Condenser fan, coil | 45 | 21 | 7 | 8 | 81 | 0.13 | Counted from log, code COND |
| Evaporator, icing, defrost | 68 | 34 | 11 | 7 | 120 | 0.1926 | Counted from log, code EVAP |
| Controls, sensor, power | 37 | 24 | 9 | 4 | 74 | 0.1188 | Counted from log, code CTRL |
| All | 347 | 165 | 66 | 45 | 623 | 1 | Calculated |
| Failures and dispatches by month opened |   |   |   |   |   |   |   |
| Month | Failures | All dispatches |   |   |   |   | Source |
| 2025-07-01 | 88 | 148 |   |   |   |   | Counted from log |
| 2025-08-01 | 72 | 144 |   |   |   |   | Counted from log |
| 2025-09-01 | 67 | 122 |   |   |   |   | Counted from log |
| 2025-10-01 | 59 | 98 |   |   |   |   | Counted from log |
| 2025-11-01 | 60 | 88 |   |   |   |   | Counted from log |
| 2025-12-01 | 40 | 84 |   |   |   |   | Counted from log |
| 2026-01-01 | 51 | 92 |   |   |   |   | Counted from log |
| 2026-02-01 | 48 | 86 |   |   |   |   | Counted from log |
| 2026-03-01 | 48 | 96 |   |   |   |   | Counted from log |
| 2026-04-01 | 61 | 102 |   |   |   |   | Counted from log |
| 2026-05-01 | 72 | 124 |   |   |   |   | Counted from log |
| 2026-06-01 | 76 | 134 |   |   |   |   | Counted from log |
| All | 742 | 1318 |   |   |   |   |   |
| Other facts used |   |   |   |   |   |   |   |
| Fact | Value | Source |   |   |   |   |   |
| Failures per rack per year | 0.3076 | Calculated: 742 / 2,412 |   |   |   |   |   |
| Share of failures that are compressor or controls | 0.4151 | Calculated. The types papers 2, 4 and 5 say rarely give warning. |   |   |   |   |   |
| Number of those | 308 | Calculated |   |   |   |   |   |
| Duplicate tickets with product risk Y, left out | 33 | Log. Disposition is DUP, not CF, so ROC-OP-07 s4 excludes them. |   |   |   |   |   |
| Failures with a controller high-temperature alarm time | 742 | Log, column J |   |   |   |   |   |
| Confirmed faults with no product at risk, left out | 148 | Log. ROC-OP-07 s4 excludes them. |   |   |   |   |   |

**Sheet: Published**

| Published counts by fault type |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Typed from the papers. "Found" means at least four hours before the controller high-temperature alarm. |   |   |   |   |   |   |   |   |   |   |   |
| Row | Method and setting | Compressor | Refrigerant leak | Expansion valve / liquid line | Condenser fan, coil | Evaporator, icing, defrost | Controls, sensor, power | All (sum) | Printed total | Match | Source |
| D2 | Paper 2: faults in Fleet-M | 61 | 52 | 31 | 39 | 55 | 26 | 264 | 264 | yes | Paper 2 Table 1 |
| D4 | Paper 4: faults in evaluation | 24 | 46 | 19 | 41 | 33 | 8 | 171 | 171 | yes | Paper 4 Table 1 |
| D5 | Paper 5: faults in field study | 17 | 71 | 22 | 64 | 26 | 3 | 203 | 203 | yes | Paper 5 Table 1 |
| 2a | FrostFM at 0.005 | 3 | 22 | 7 | 13 | 13 | 0 | 58 | 58 | yes | Paper 2 Table 5 |
| 2b | FrostFM at 0.010 | 5 | 27 | 9 | 17 | 17 | 1 | 76 | 76 | yes | Paper 2 Table 3 |
| 2c | FrostFM at 0.020 | 7 | 32 | 12 | 21 | 22 | 1 | 95 | 95 | yes | Paper 2 Table 5 |
| 2d | Chronolith at 0.010 | 5 | 26 | 8 | 16 | 17 | 1 | 73 | 73 | yes | Paper 2 Table 3 |
| 2e | Regression residual (GBM), fixed limit, at 0.005 | 4 | 26 | 9 | 16 | 15 | 1 | 71 | 71 | yes | Paper 2 Table 5 |
| 2f | Regression residual (GBM), fixed limit, at 0.010 | 7 | 31 | 11 | 21 | 20 | 1 | 91 | 91 | yes | Paper 2 Table 3 |
| 2g | Regression residual (GBM), fixed limit, at 0.020 | 9 | 36 | 13 | 25 | 24 | 1 | 108 | 108 | yes | Paper 2 Table 5 |
| 2h | Moving average (EWMA) at 0.010 | 6 | 28 | 9 | 18 | 18 | 1 | 80 | 80 | yes | Paper 2 Table 3 |
| 4a | Conformal, limit shared by rack family, 0.001 | 3 | 29 | 7 | 21 | 12 | 0 | 72 | 72 | yes | Paper 4 Table 3 |
| 4b | Conformal, limit shared by rack family, 0.002 | 4 | 32 | 8 | 25 | 15 | 0 | 84 | 84 | yes | Paper 4 Table 3 |
| 4c | Conformal, limit shared by rack family, 0.005 | 5 | 35 | 10 | 29 | 18 | 1 | 98 | 98 | yes | Paper 4 Table 3 |
| 4d | Conformal, limit shared by rack family, 0.010 | 6 | 38 | 11 | 32 | 21 | 1 | 109 | 109 | yes | Paper 4 Table 3 |
| 4e | Conformal, limit shared by rack family, 0.020 | 8 | 40 | 13 | 35 | 24 | 1 | 121 | 121 | yes | Paper 4 Table 3 |
| 4f | Conformal, limit per rack, 0.005 | 6 | 37 | 11 | 31 | 20 | 1 | 106 | 106 | yes | Paper 4 Table 2 |
| 4g | Conformal, limit per rack, 0.010 | 7 | 40 | 12 | 34 | 23 | 1 | 117 | 117 | yes | Paper 4 Table 2 |
| 4h | Conformal, limit per rack, 0.020 | 9 | 42 | 13 | 36 | 26 | 1 | 127 | 127 | yes | Paper 4 Table 2 |
| 5a | Physics-guided residual, limit 3.2 SD, 4 h or more | 2 | 58 | 9 | 43 | 7 | 0 | 119 | 119 | yes | Paper 5 Table 2 |
| 5x | Physics-guided residual, any lead at all | 5 | 63 | 14 | 52 | 10 | 0 | 144 | 144 | yes | Paper 5 Table 2 |
| Type names differ between papers. I matched: paper 5 "Valve or liquid line" to EXV, "High-side airflow" to COND, "Low-side airflow, ice" to EVAP, "Supply or controller" to CTRL (paper 5 Table 1 note; log Codes sheet). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc**

| Calculation: published results applied to our failures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Catches = sum over fault types of (share the paper found at 4 h or more) x (our failures of that type). False tickets a day = paper false-alarm rate per rack-day x our racks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | False-alarm rate |   |   | Share found at 4 h or more, by type |   |   |   |   |   | Full fleet (2,412 racks, 742 failures) |   |   |   |   |
| Row | Method and setting | False alarms | Rack-days | Rate per rack-day | Compressor | Refrigerant leak | Expansion valve / liquid line | Condenser fan, coil | Evaporator, icing, defrost | Controls, sensor, power | Share found, paper's mix | Share found, our mix | Useful catches a year | False tickets a day | Late tickets a year (under 4 h) |
| 2a | FrostFM at 0.005 | not given | not given | 0.005 | 0.0492 | 0.4231 | 0.2258 | 0.3333 | 0.2364 | 0 | 0.2197 | 0.193 | 143.184 | 12.06 |   |
| 2b | FrostFM at 0.010 | not given | not given | 0.01 | 0.082 | 0.5192 | 0.2903 | 0.4359 | 0.3091 | 0.0385 | 0.2879 | 0.2563 | 190.207 | 24.12 |   |
| 2c | FrostFM at 0.020 | not given | not given | 0.02 | 0.1148 | 0.6154 | 0.3871 | 0.5385 | 0.4 | 0.0385 | 0.3598 | 0.3219 | 238.856 | 48.24 |   |
| 2d | Chronolith at 0.010 | not given | not given | 0.01 | 0.082 | 0.5 | 0.2581 | 0.4103 | 0.3091 | 0.0385 | 0.2765 | 0.2465 | 182.901 | 24.12 |   |
| 2e | Regression residual (GBM), fixed limit, at 0.005 | not given | not given | 0.005 | 0.0656 | 0.5 | 0.2903 | 0.4103 | 0.2727 | 0.0385 | 0.2689 | 0.2385 | 176.943 | 12.06 |   |
| 2f | Regression residual (GBM), fixed limit, at 0.010 | not given | not given | 0.01 | 0.1148 | 0.5962 | 0.3548 | 0.5385 | 0.3636 | 0.0385 | 0.3447 | 0.3083 | 228.782 | 24.12 |   |
| 2g | Regression residual (GBM), fixed limit, at 0.020 | not given | not given | 0.02 | 0.1475 | 0.6923 | 0.4194 | 0.641 | 0.4364 | 0.0385 | 0.4091 | 0.3668 | 272.19 | 48.24 |   |
| 2h | Moving average (EWMA) at 0.010 | not given | not given | 0.01 | 0.0984 | 0.5385 | 0.2903 | 0.4615 | 0.3273 | 0.0385 | 0.303 | 0.2708 | 200.907 | 24.12 |   |
| 4a | Conformal, limit shared by rack family, 0.001 | 87 | 61870 | 0.0014 | 0.125 | 0.6304 | 0.3684 | 0.5122 | 0.3636 | 0 | 0.4211 | 0.3101 | 230.115 | 3.3917 |   |
| 4b | Conformal, limit shared by rack family, 0.002 | 192 | 61870 | 0.0031 | 0.1667 | 0.6957 | 0.4211 | 0.6098 | 0.4545 | 0 | 0.4912 | 0.3678 | 272.889 | 7.4851 |   |
| 4c | Conformal, limit shared by rack family, 0.005 | 408 | 61870 | 0.0066 | 0.2083 | 0.7609 | 0.5263 | 0.7073 | 0.5455 | 0.125 | 0.5731 | 0.4471 | 331.782 | 15.9059 |   |
| 4d | Conformal, limit shared by rack family, 0.010 | 767 | 61870 | 0.0124 | 0.25 | 0.8261 | 0.5789 | 0.7805 | 0.6364 | 0.125 | 0.6374 | 0.5018 | 372.313 | 29.9015 |   |
| 4e | Conformal, limit shared by rack family, 0.020 | 1429 | 61870 | 0.0231 | 0.3333 | 0.8696 | 0.6842 | 0.8537 | 0.7273 | 0.125 | 0.7076 | 0.5708 | 423.563 | 55.7095 |   |
| 4f | Conformal, limit per rack, 0.005 | 334 | 61870 | 0.0054 | 0.25 | 0.8043 | 0.5789 | 0.7561 | 0.6061 | 0.125 | 0.6199 | 0.4895 | 363.231 | 13.021 |   |
| 4g | Conformal, limit per rack, 0.010 | 650 | 61870 | 0.0105 | 0.2917 | 0.8696 | 0.6316 | 0.8293 | 0.697 | 0.125 | 0.6842 | 0.5442 | 403.762 | 25.3402 |   |
| 4h | Conformal, limit per rack, 0.020 | 1281 | 61870 | 0.0207 | 0.375 | 0.913 | 0.6842 | 0.878 | 0.7879 | 0.125 | 0.7427 | 0.6043 | 448.4 | 49.9397 |   |
| 5a | Physics-guided residual, limit 3.2 SD, 4 h or more | 295 | 59696 | 0.0049 | 0.1176 | 0.8169 | 0.4091 | 0.6719 | 0.2692 | 0 | 0.5862 | 0.3441 | 255.299 | 11.9194 | 94.1449 |
| Sources: columns C and D: paper 4 Tables 2 and 3 (false alarms) and s4 (61,870 rack-days); paper 5 s3.3 (295 false alarms) and s3.1 (164 racks, 52 weeks). Column E, blue: paper 2 s4.1 and s5.4 (rate set in advance). Columns F to K: Published sheet. Columns L to AB: calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late tickets (P): only paper 5 reports alarms that beat the controller by under four hours (Table 2). Blank means not reported, so the ratio in Q is a floor (assumption A5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column U: the false-alarm rate at which the method would give exactly one useful catch in eight on our fleet, if it kept the same catches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AA and AB: rough 95% range on column Q from counting error alone (log scale, binomial on catches, Poisson on false alarms). It does not cover the risk that our racks behave differently. Blank for paper 2, which does not print its false-alarm counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The one highlighted row is the only published setting that meets both desk rules. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Trial**

| October trial: expected numbers, rule and odds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 400 racks, 5 October to 27 December 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Expected numbers on 400 racks in twelve weeks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fault type | Our failures, same 12 weeks of 2025, all racks | Share found at 0.001 | Expected failures on 400 racks | Expected useful catches | Our failures, Jun to Sep, all racks | Expected catches, Jun to Sep, fleet | Source |   |   |   |   |   |   |   |   |
| Compressor | 44 | 0.125 | 7.2968 | 0.9121 | 98 | 12.25 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| Refrigerant leak | 28 | 0.6304 | 4.6434 | 2.9274 | 46 | 29 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| Expansion valve / liquid line | 15 | 0.3684 | 2.4876 | 0.9165 | 27 | 9.9474 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| Condenser fan, coil | 19 | 0.5122 | 3.1509 | 1.6139 | 44 | 22.5366 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| Evaporator, icing, defrost | 27 | 0.3636 | 4.4776 | 1.6282 | 54 | 19.6364 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| Controls, sensor, power | 19 | 0 | 3.1509 | 0 | 34 | 0 | Log; paper 4 Table 3; calculated |   |   |   |   |   |   |   |   |
| All | 152 |   | 25.2073 | 7.9981 | 303 | 93.3703 | Calculated |   |   |   |   |   |   |   |   |
| Rack-days in the trial | 33600 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False-alarm rate, cooler months, at 0.001 | 0.0008 | Paper 4 s5.2 (Dec to May; October and November were not observed) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False-alarm rate, June to September, at 0.001 | 0.0022 | Paper 4 s5.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False-alarm rate, whole evaluation, at 0.001 | 0.0014 | Paper 4 Table 3: 87 / 61,870 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False tickets in the trial, at the cooler-month rate | 26.88 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False tickets in the trial, at the whole-evaluation rate | 47.2475 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful catches expected | 7.9981 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets expected, low | 34.8781 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets expected, high | 55.2455 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets a day, high | 0.6577 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Analyst hours to log them, high | 23.019 | Calculated at 25 minutes a ticket (paper 5 s4.4) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful catches: low end of a 95% range | 2.455 | Calculated, Poisson approximation |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful catches: high end of a 95% range | 13.5411 | Calculated, Poisson approximation |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fleet desk hours a day if it went live | 1.6759 | Calculated: all tickets a day x 25 minutes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets per useful catch on the fleet, June to September only | 7.9335 | Calculated: summer rate, our summer failures, 122 days |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False tickets a day on the fleet, June to September | 5.3064 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Where the line of 6 comes from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| False tickets a year that still give one in eight | 1610.8 | Calculated: 7 x useful catches a year |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summer rate as a multiple of the cooler rate | 2.75 | Calculated from paper 4 s5.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cooler-month rate that gives one in eight over the year | 0.0012 | Calculated: 122 summer days at the multiple, 243 at the base rate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| That rate on 400 racks for twelve weeks: false tickets | 38.7884 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets per useful catch in the trial that equals one in eight over the year | 5.8497 | Calculated. Rounded to 6 for the rule. The cool season flatters the method, so the bar is tighter than 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tickets a day on 400 racks equal to 30 on the fleet | 4.9751 | Calculated. Never the limit that bites at this setting. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. The rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Continue: at least this many useful catches | 5 | Judgment. Fewer is too little to read a ratio from. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Continue: no more than this many tickets per useful catch | 6 | From part 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop: more than this many tickets per useful catch | 8 | ROC-OP-07 s3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop: fewer than this many useful catches | 3 | Judgment. Under half what paper 4 predicts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In between: the replay on the other in-scope racks decides |   | Frozen limits scored after the event on the remaining racks; line of 6 applied to all in-scope racks together. No replay: stop. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Racks available for trial plus replay | 1314 | Calculated: five-minute R-448A/449A and R-407A racks. Those without a power meter drop out; the profile does not say which. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful catches expected on all of them | 26.2737 | Calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. What the rule would do, if the truth were... |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Paper 4 cooler months | Paper 4 average rate | Family setting 0.002 | One in 12 | One in 18 |   | Source |   |   |   |   |   |   |   |   |
| Expected useful catches | 7.9981 | 7.9981 | 9.4503 | 7.9981 | 7.9981 |   | Section 1; paper 4 Table 3 |   |   |   |   |   |   |   |   |
| Expected false tickets | 26.88 | 47.2475 | 104.27 | 87.9788 | 135.967 |   | Section 1; last two are stated ratios |   |   |   |   |   |   |   |   |
| Chance the 400 racks say continue | 0.8084 | 0.3217 | 0.0022 | 0.0045 | 0 |   | Calculated from the table below: independent Poisson counts. Late and repeat tickets ignored. |   |   |   |   |   |   |   |   |
| Chance the 400 racks say stop | 0.0644 | 0.3446 | 0.9369 | 0.9192 | 0.9992 |   | Calculated |   |   |   |   |   |   |   |   |
| Chance the replay has to decide | 0.1272 | 0.3337 | 0.0609 | 0.0764 | 0.0008 |   | Calculated |   |   |   |   |   |   |   |   |
| Useful catches in trial | P(n): Paper 4 cooler months | P(n): Paper 4 average rate | P(n): Family setting 0.002 | P(n): One in 12 | P(n): One in 18 |   | Columns J to N: P(n) and continue. O to S: P(n) and stop. | Continue: Paper 4 cooler months | Continue: Paper 4 average rate | Continue: Family setting 0.002 | Continue: One in 12 | Continue: One in 18 | Stop: Paper 4 cooler months | Stop: Paper 4 average rate | Stop: Family setting 0.002 |
| 0 | 0.0003 | 0.0003 | 0.0001 | 0.0003 | 0.0003 |   |   | 0 | 0 | 0 | 0 | 0 | 0.0003 | 0.0003 | 0.0001 |
| 1 | 0.0027 | 0.0027 | 0.0007 | 0.0027 | 0.0027 |   |   | 0 | 0 | 0 | 0 | 0 | 0.0027 | 0.0027 | 0.0007 |
| 2 | 0.0108 | 0.0108 | 0.0035 | 0.0108 | 0.0108 |   |   | 0 | 0 | 0 | 0 | 0 | 0.0108 | 0.0108 | 0.0035 |
| 3 | 0.0287 | 0.0287 | 0.0111 | 0.0287 | 0.0287 |   |   | 0 | 0 | 0 | 0 | 0 | 0.0244 | 0.0287 | 0.0111 |
| 4 | 0.0573 | 0.0573 | 0.0261 | 0.0573 | 0.0573 |   |   | 0 | 0 | 0 | 0 | 0 | 0.021 | 0.0572 | 0.0261 |
| 5 | 0.0917 | 0.0917 | 0.0494 | 0.0917 | 0.0917 |   |   | 0.0373 | 0 | 0 | 0 | 0 | 0.0049 | 0.0881 | 0.0494 |
| 6 | 0.1222 | 0.1222 | 0.0778 | 0.1222 | 0.1222 |   |   | 0.0932 | 0.0006 | 0 | 0 | 0 | 0.0003 | 0.0918 | 0.0778 |
| 7 | 0.1396 | 0.1396 | 0.1051 | 0.1396 | 0.1396 |   |   | 0.1322 | 0.0054 | 0 | 0 | 0 | 0 | 0.0507 | 0.1051 |
| 8 | 0.1396 | 0.1396 | 0.1241 | 0.1396 | 0.1396 |   |   | 0.1386 | 0.0228 | 0 | 0 | 0 | 0 | 0.0128 | 0.1241 |
| 9 | 0.124 | 0.124 | 0.1303 | 0.124 | 0.124 |   |   | 0.124 | 0.0507 | 0 | 0 | 0 | 0 | 0.0014 | 0.1303 |

… (46 more rows and more columns in the original file)

**Sheet: Check\_94**

| Checking the 94% |   |   |   |   |   |
|---|---|---|---|---|---|
| What paper 1 measured, what a random detector would score on the same test, and each claim in the Brightloop email. |   |   |   |   |   |
| 1. What the 94.2% is |   |   |   |   |   |
| Item | Value | Source |   |   |   |
| F1 on CRB-24 | 0.942 | Paper 1 Table 3. F1 blends precision and recall; it is not a catch rate. |   |   |   |
| Precision | 0.931 | Paper 1 Table 3 |   |   |   |
| Recall | 0.953 | Paper 1 Table 3. Counted in readings, not faults. |   |   |   |
| F1 recomputed | 0.9419 | Calculated; agrees |   |   |   |
| Test readings | 1877760 | Paper 1 Table 2; paper 3 s5 |   |   |   |
| Share of readings inside a fault label | 0.054 | Paper 1 Table 2; paper 3 s5 |   |   |   |
| Median delay after the label starts, minutes | 47 | Paper 1 s5.1. The label starts at the controller high-temperature alarm (paper 3 s4.2), so this is 47 minutes AFTER our desk would already have the alarm. |   |   |   |
| Useful catches this can support |   | None. A detection inside the label is by definition after the controller alarm. ROC-OP-07 s4 gives it no credit. |   |   |   |
| False readings implied | 7161.87 | Calculated. Readings cannot be turned into tickets: the paper does not say how they cluster, and the threshold was picked on the test data itself (s4.3). |   |   |   |
| 2. What a detector that flags readings at random scores on the same test |   |   |   |   |   |
| The scoring rule credits a whole segment if any one reading in it is flagged (paper 1 s4.3). Segments are hundreds of readings long, so random flags nearly always hit. |   |   |   |   |   |
| Each reading is flagged independently with probability q. Recall = sum of L x (1-(1-q)^L) / sum of L. Precision = a x recall / (a x recall + (1-a) x q), a = share of readings in labels. |   |   |   |   |   |
| CRB-24 lengths: four equal groups of 300, 500, 680 and 1,000 minutes, my approximation to paper 3 Table 4 (quartiles 414, 598, 775; mean 620). The other two use the mean length only (paper 1 Table 2). |   |   |   |   |   |
| Probability of flagging a reading, q | CRB-24 recall | CRB-24 F1 | ChillerBench-B F1 | MallHVAC-3 F1 | Source |
| 0.001 | 0.501 | 0.6599 | 0.5477 | 0.757 | Calculated |
| 0.002 | 0.7348 | 0.8304 | 0.7531 | 0.9122 | Calculated |
| 0.003 | 0.8505 | 0.8938 | 0.8498 | 0.9596 | Calculated |
| 0.004 | 0.9112 | 0.9198 | 0.8995 | 0.9745 | Calculated |
| 0.005 | 0.9449 | 0.9298 | 0.9257 | 0.9779 | Calculated |
| 0.006 | 0.9646 | 0.9321 | 0.9389 | 0.977 | Calculated |
| 0.007 | 0.9766 | 0.9304 | 0.9449 | 0.9746 | Calculated |
| 0.008 | 0.9842 | 0.9266 | 0.9465 | 0.9715 | Calculated |
| 0.009 | 0.9891 | 0.9215 | 0.9455 | 0.9683 | Calculated |
| 0.01 | 0.9924 | 0.9157 | 0.943 | 0.9649 | Calculated |
| 0.012 | 0.9962 | 0.903 | 0.9355 | 0.9582 | Calculated |
| 0.015 | 0.9986 | 0.8832 | 0.9222 | 0.9483 | Calculated |
| 0.02 | 0.9997 | 0.8508 | 0.8993 | 0.9323 | Calculated |
| Best score for random flags |   | 0.9321 | 0.9465 | 0.9779 | Calculated. Best over q, the same way paper 1 picks its threshold (s4.3). |
| FrostFM |   | 0.942 | 0.951 | 0.979 | Paper 1 Table 3 |
| Isolation forest |   | 0.871 | 0.883 | 0.944 | Paper 1 Table 3. Below random flags on all three. |
| 3. The Brightloop email, claim by claim |   |   |   |   |   |
| Claim (Smith email, 9 July 2026) | What the source says |   |   |   | Source |
| "Catches 94% of refrigeration failures before they turn into product loss" | The 94% is an F1 score on detection after the controller alarm. Product loss was not measured. On working US racks the model gave four hours of warning on 76 of 264 faults, 29%. |   |   |   | Paper 1 s4.3, Table 3; paper 3 s4.2; paper 2 Table 3 |
| "Confirmed in three independent studies": the FrostFM paper | Not independent. The lead author and two team members hold equity in Brightloop, and the paper lists Brightloop as an affiliation. |   |   |   | Paper 1 title block and disclosures |
| The Lakeshore evaluation | Independent, but it does not confirm. FrostFM was level with two inexpensive methods on a fleet it had not seen. |   |   |   | Paper 2 abstract, s5.2, s7 |
| This year's survey, "first in 76% of comparisons" | It counts papers. 14 of the 16 first places use the scoring rule tested in part 2; 11 of 16 are on CRB-24; three are the FrostFM paper itself. Scored by fault at a fixed alarm rate, pretrained models came first in 1 of 4, and in none of 3 working fleets. |   |   |   | Paper 8 Table 1, recounted in Survey\_recount |
| "Nothing to train" | True of the paper (zero-shot, seven days to standardize). But it was built for one-minute data, and ours is five or fifteen. Paper 1 did not test that; paper 2 did at five minutes, and the loss was small (0.74 to 0.71). |   |   |   | Paper 1 s3.4, s5.5; paper 2 s6 |
| Possible overlap between training and test data | CRB-24 is an extract of the NRTA archive. FrostFM was pretrained on 412 NRTA racks, 2019 to 2023; CRB-24 covers March 2021 to October 2022. Paper 1 says the CRB-24 release files were left out. It does not say the same racks' original records were. Open question, not a finding. |   |   |   | Paper 1 Table 1, s3.3; paper 3 s2.1, s2.2 |

**Sheet: Survey\_recount**

| Paper 8 recounted by form of scoring |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Table 1 of paper 8, typed in full. A = any flagged reading credits the whole segment. B = readings as they stand. C = faults, at a false-alarm rate or threshold fixed beforehand (paper 8 s2.3). |   |   |   |   |   |   |   |   |
|   |   | Scoring form | Comparisons with a pretrained model | Pretrained came first | Share |   |   |   |
|   |   | A | 15 | 14 | 0.9333 |   |   |   |
|   |   | B | 2 | 1 | 0.5 |   |   |   |
|   |   | C | 4 | 1 | 0.25 |   |   |   |
|   |   | All | 21 | 16 | 0.7619 |   |   |   |
|   |   | C, private | 3 | 0 | 0 |   |   |   |
|   |   | CRB-24 only | 11 | 11 | 1 |   |   |   |
|   |   | FrostFM Team | 3 | 3 | 1 |   |   |   |
|   |   | Period | All comparisons | Scored by fault at a fixed alarm rate (C) | Share |   |   |   |
|   |   | 2022 to 2024 | 16 | 2 | 0.125 |   |   |   |
|   |   | 2025 to Mar 2026 | 18 | 8 | 0.4444 |   |   |   |
|   |   | Form C: first | Conformal | 5 |   |   |   |   |
|   |   | Form C: first | Residual | 4 |   |   |   |   |
|   |   | Form C: first | Pretrained | 1 |   |   |   |   |
| Row 33 used a pretrained score under a conformal limit; the survey files it under Conformal, and so do I. It is not in our folder. |   |   |   |   |   |   |   |   |
| The survey says its members wrote 13 of the 34 (Statement). Vestland, Rhine and Kanto account for 13. The three FrostFM entries are extra, although their lead author is at Vestland (paper 1). |   |   |   |   |   |   |   |   |
| No. | Year | Group | Study | Data | Scoring | Pretr. | First | Public? |
| 1 | 2022 | Delmarva | Recurrent autoencoder for rack power | Private, 22 racks | A | no | Recurrent | no |
| 2 | 2022 | Great Plains | Isolation forest for case temperature | Laboratory rig | B | no | Other | no |
| 3 | 2022 | Vestland | Attention model for CO2 racks | Private, 60 racks | A | no | Attention | no |
| 4 | 2023 | Vestland | Masked modelling, first version | ChillerBench-A | A | yes | Pretrained | yes |
| 5 | 2023 | Kanto | Pretrained forecaster for chillers | ChillerBench-A | A | yes | Attention | yes |
| 6 | 2023 | Delmarva | Graph network over case circuits | Private, 31 racks | A | no | Graph | no |
| 7 | 2023 | Great Plains | Spectral features for compressors | Laboratory rig | B | no | Other | no |
| 8 | 2023 | Brazos Valley | Conformal limits for walk-in coolers | Private, 140 units | C | no | Conformal | no |
| 9 | 2024 | Vestland | Masked modelling, second version | CRB-24 | A | yes | Pretrained | yes |
| 10 | 2024 | Vestland | Synthetic pretraining for CO2 racks | CRB-24 | A | yes | Pretrained | yes |
| 11 | 2024 | Kanto | Chronolith as detector | CRB-24 | A | yes | Pretrained | yes |
| 12 | 2024 | Rhine | Prompted forecaster, zero-shot | CRB-24 | A | yes | Pretrained | yes |
| 13 | 2024 | Rhine | Prompted forecaster, zero-shot | MallHVAC-2 | A | yes | Pretrained | yes |
| 14 | 2024 | Great Plains | AmpNet | 12 compressors | B | no | Attention | no |
| 15 | 2024 | Delmarva | Recurrent autoencoder with defrost mask | CRB-24 | A | no | Recurrent | yes |
| 16 | 2024 | Tennessee Ridge | Physics-guided residual, pilot | Private, 5 stores | C | no | Residual | no |
| 17 | 2025 | FrostFM Team | FrostFM | CRB-24 | A | yes | Pretrained | yes |
| 18 | 2025 | FrostFM Team | FrostFM | ChillerBench-B | A | yes | Pretrained | yes |
| 19 | 2025 | FrostFM Team | FrostFM | MallHVAC-3 | A | yes | Pretrained | yes |
| 20 | 2025 | Vestland | FrostFM with adapters | CRB-24 | A | yes | Pretrained | yes |
| 21 | 2025 | Vestland | Distilled FrostFM for edge devices | CRB-24 | A | yes | Pretrained | yes |
| 22 | 2025 | Rhine | Mixture of pretrained forecasters | CRB-24 | A | yes | Pretrained | yes |
| 23 | 2025 | Kanto | Chronolith with domain prompts | CRB-24 | A | yes | Pretrained | yes |
| 24 | 2025 | Delmarva | Chronolith on case temperature | Private, 31 racks | B | yes | Pretrained | no |
| 25 | 2025 | Iberia | Pretrained models on cold stores | Private, 18 stores | B | yes | Residual | no |
| 26 | 2025 | Iberia | Pretrained models, alarm-matched | Private, 44 racks | C | yes | Residual | no |
| 27 | 2025 | Tennessee Ridge | Physics-guided residual, 52 weeks | Private, 63 stores | C | no | Residual | no |
| 28 | 2025 | Brazos Valley | Conformal limits for display cases | Private, 90 racks | C | no | Conformal | no |
| 29 | 2025 | Laurentian | Online false-discovery control | Private, 120 racks | C | no | Conformal | no |
| 30 | 2026 | Rhine | FrostFM with retrieval | CRB-24 | A | yes | Pretrained | yes |
| 31 | 2026 | Lakeshore | Transfer evaluation | CRB-24 | C | yes | Pretrained | yes |
| 32 | 2026 | Lakeshore | Transfer evaluation | Fleet-M, 318 racks | C | yes | Residual | no |
| 33 | 2026 | Laurentian | Pretrained score with conformal limit | Private, 75 racks | C | yes | Conformal | no |
| 34 | 2026 | Laurentian | Conformal limits under seasonal change | Private, 120 racks | C | no | Conformal | no |
| Source: paper 8 Table 1, all columns except "Public?", which I added (named public benchmark = yes; private fleets and laboratory data = no). |   |   |   |   |   |   |   |   |

**Sheet: Other\_checks**

| Other checks: papers 4, 6 and 7, and the Brightloop price |   |   |   |   |   |
|---|---|---|---|---|---|
| 1. Paper 7: would dispatches have fallen anyway? Our own log, same months, no language model |   |   |   |   |   |
| Period | Paper 7, 64 stores | Ansley log |   |   | Source |
| May to August | 1412 | 550 |   |   | Paper 7 Table 1. Ours: Jul and Aug 2025, May and Jun 2026. |
| October to January | 974 | 362 |   |   | Paper 7 Table 1. Ours: Oct 2025 to Jan 2026. |
| Change | -0.3102 | -0.3418 |   |   | Calculated. Our dispatches fell as much with nothing installed. Paper 7 had no comparison stores (s5.1). |
| Product-loss claims after: alarms first graded "can wait" | 3 | of 7 |   |   | Paper 7 s4.3 |
| Urgent by the dispatcher, not graded urgent by the model | 0.1831 | Calculated from paper 7 Table 2 |   |   |   |
| 2. Paper 6: how much independent evidence is in 48,216 windows? |   |   |   |   |   |
| Compressor | CNN errors | AmpNet errors | Gain |   | Source |
| 1 | 58 | 44 | 14 |   | Paper 6 Table 2 |
| 2 | 41 | 47 | -6 |   | Paper 6 Table 2 |
| 3 | 73 | 61 | 12 |   | Paper 6 Table 2 |
| 4 | 52 | 58 | -6 |   | Paper 6 Table 2 |
| 5 | 66 | 49 | 17 |   | Paper 6 Table 2 |
| 6 | 39 | 43 | -4 |   | Paper 6 Table 2 |
| 7 | 402 | 96 | 306 |   | Paper 6 Table 2 |
| 8 | 61 | 48 | 13 |   | Paper 6 Table 2 |
| 9 | 47 | 53 | -6 |   | Paper 6 Table 2 |
| 10 | 88 | 61 | 27 |   | Paper 6 Table 2 |
| 11 | 36 | 41 | -5 |   | Paper 6 Table 2 |
| 12 | 50 | 26 | 24 |   | Paper 6 Table 2 |
| All | 1013 | 627 | 386 |   | Printed totals 1,013 and 627 (paper 6 Table 1) |
| Share of the gain from compressor 7 |   |   | 0.7927 |   | Calculated |
| Compressors where AmpNet was worse |   |   | 5 |   | Calculated. Twelve machines, not 48,216 independent tests. |
| 3. Failures per rack: why published ratios look better than ours |   |   |   |   |   |
| Fleet | Failures | Racks | Days | Failures per rack-year | Source |
| Paper 2, Fleet-M | 264 | 318 | 366 | 0.8279 | Paper 2 s2.2. Understated: nine faults and 6,400 rack-days of Jan and Feb were set aside (appendix). |
| Paper 4 | 171 | 214 | 300 | 0.9722 | Paper 4 s4 |
| Paper 5 | 203 | 164 | 364 | 1.2412 | Paper 5 s3 |
| Ansley | 742 | 2412 | 365 | 0.3076 | Log; ROC-OP-07 s1 |
| Tickets per useful catch, per-rack 0.005, on paper 4's own fleet |   |   |   | 4.1509 | Calculated from paper 4 Table 2 |
| The same method and setting on ours |   |   |   | 14.0844 | Calc, row 4f |
| Tickets a day implied by those counts |   |   |   | 1.4667 | Calculated. Paper 4 s5.4 reports 1.5 a day sent, so late and repeat tickets were few. |
| 4. Brightloop price |   |   |   |   |   |
| Item | Value | Source |   |   |   |
| Fleet price a year | 405216 | Calculated: \$14 x 12 x 2,412 |   |   |   |
| Per useful catch, FrostFM at 0.005 | 2830.05 | Calculated |   |   |   |
| Per useful catch, FrostFM at 0.010 | 2130.4 | Calculated |   |   |   |
| 5. How many late tickets would break one in eight? (trial setting) |   |   |   |   |   |
| Item | Value | Source |   |   |   |
| Spare tickets a year before the ratio reaches 8 | 372.837 | Calculated |   |   |   |
| Failures missed at four hours | 511.885 | Calculated |   |   |   |
| Share of them that could also raise a late ticket | 0.7284 | Calculated. The trial setting that stops tickets once the controller has alarmed keeps this low. |   |   |   |

**Sheet: Tie\_out**

| Tie-out: do the typed numbers add up to the printed totals? |   |   |   |
|---|---|---|---|
| Check | Workbook | Printed | OK? |
| Published rows where types add to the printed total (21 rows) | 21 | 21 | ok |
| Fleet racks (ROC-OP-07 s1) | 2412 | 2412 | ok |
| 15-minute racks (ROC-OP-07 s1) | 426 | 426 | ok |
| 5-minute racks (ROC-OP-07 s2) | 1986 | 1986 | ok |
| Failures by month = failures by type | 742 | 742 | ok |
| Dispatches by month = rows in the log | 1318 | 1318 | ok |
| Failures with a controller alarm time = all failures | 742 | 742 | ok |
| Paper 4 per-rack 0.005 share (Table 2: 0.62) | 0.6199 | 0.62 | ok |
| Paper 4 family 0.001 realized rate (Table 3: 0.0014) | 0.0014 | 0.0014 | ok |
| Paper 5 share at 4 h (Table 2: 59%) | 0.5862 | 0.59 | ok |
| Paper 5 false alarms per site-week: 295 / 3,276 (abstract: 0.09) | 0.09 | 0.09 | ok |
| Paper 2 FrostFM share (Table 3: 0.288) | 0.2879 | 0.288 | ok |
| Survey: pretrained tested (paper 8 abstract: 21) | 21 | 21 | ok |
| Survey: pretrained first (paper 8 abstract: 16) | 16 | 16 | ok |
| AmpNet errors (paper 6 Table 1: 627) | 627 | 627 | ok |
| Paper 1 F1 from precision and recall (Table 3: 0.942) | 0.9419 | 0.942 | ok |
| CRB-24 test share of faulty readings, 163 x 620 / 1,877,760 (5.4%) | 0.0538 | 0.054 | ok |

**Sheet: Dispatch\_Log**

| Ansley Refrigeration Services, Remote Operations Center: refrigeration dispatches, 1 Jul 2025 to 30 Jun 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-07-06 07:42 from service desk, report RD-114. One row per dispatch. Times are Eastern. |   |   |   |   |   |   |   |   |   |   |   |
| Unaltered copy of 10\_Dispatch\_Log\_FY26.xlsx, sheet "Dispatches FY26"; cell addresses match the original. |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Site | Rack | Refrigerant | History interval (min) | Fault type | Disposition | Product risk | Controller high-temp alarm | Closed | Technician note |
| RD481224 | 2025-07-01 04:19 | TN-2593 | B | R-407A | 5 | COND | CF | Y | 2025-07-01 03:30 | 2025-07-01 16:13 | Cond fan cycling control failed, fans off. Replaced. |
| RD481274 | 2025-07-01 05:04 | FL-2609 | A | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-01 04:13 | 2025-07-01 11:14 | Evap fan motors out in ckt B1, replaced 4. |
| RD481332 | 2025-07-01 19:19 | GA-1408 | B | R-744 (CO2) | 5 |   | NFF | N | 2025-07-01 18:58 | 2025-07-02 06:36 | No fault found, temps OK on arrival. |
| RD481391 | 2025-07-02 00:22 | GA-3684 | C | R-448A/449A | 5 | COND | CF | N |   | 2025-07-02 14:35 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481397 | 2025-07-02 07:38 | GA-3056 | E | R-448A/449A | 5 | CMP | CF | Y | 2025-07-02 07:21 | 2025-07-02 13:43 | Comp 2 tripped on overload, contactor pitted. Replaced contactor, reset. |
| RD481408 | 2025-07-02 07:55 | FL-2958 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-02 07:11 | 2025-07-02 17:16 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481416 | 2025-07-02 08:40 | SC-2512 | A | R-744 (CO2) | 15 | EVAP | CF | Y | 2025-07-02 07:48 | 2025-07-02 15:31 | Coil iced solid ckt A3. Manual defrost, reset schedule. |
| RD481475 | 2025-07-02 09:33 | SC-2288 | B | R-407A | 5 | EVAP | CF | Y | 2025-07-02 09:23 | 2025-07-02 16:56 | Coil iced solid ckt B1. Manual defrost, reset schedule. |
| RD481501 | 2025-07-02 14:20 | GA-3134 | D | R-448A/449A | 5 |   | CUS | N | 2025-07-02 13:32 | 2025-07-02 16:06 | Case overloaded above load line, advised store. |
| RD481548 | 2025-07-02 19:42 | AL-2043 | D | R-448A/449A | 15 | CMP | CF | Y | 2025-07-02 19:01 | 2025-07-03 01:46 | Comp 2 open winding, locked out. Temp unit ordered. |
| RD481570 | 2025-07-03 00:17 | FL-2958 | C | R-407A | 5 | CMP | CF | Y | 2025-07-02 23:36 | 2025-07-03 08:10 | Comp 4 low oil, failed to restart. Added oil, replaced OL switch. |
| RD481621 | 2025-07-03 09:59 | TN-2746 | E | R-448A/449A | 5 |   | NFF | N | 2025-07-03 09:34 | 2025-07-03 13:59 | No fault found, temps OK on arrival. |
| RD481668 | 2025-07-03 10:52 | FL-1545 | D | R-404A | 15 | COND | CF | N | 2025-07-03 10:43 | 2025-07-03 15:31 | Cond fan cycling control failed, fans off. Replaced. |
| RD481691 | 2025-07-03 21:09 | FL-3470 | B | R-448A/449A | 5 | COND | CF | Y | 2025-07-03 20:48 | 2025-07-04 01:37 | Dirty condenser, head press high on arrival. Cleaned. |
| RD481746 | 2025-07-03 21:25 | FL-1784 | A | R-448A/449A | 5 | CMP | CF | Y | 2025-07-03 20:55 | 2025-07-04 01:43 | Comp 1 open winding, locked out. Temp unit ordered. |
| RD481788 | 2025-07-04 14:38 | TN-3749 | C | R-448A/449A | 15 | LEAK | CF | Y | 2025-07-04 14:09 | 2025-07-04 23:26 | Found leak at evap return bend. Pulled, brazed, recharged 55 lb. |
| RD481832 | 2025-07-04 16:30 | GA-3402 | D | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-04 16:21 | 2025-07-05 07:16 | Defrost termination stat failed, case iced. |
| RD481850 | 2025-07-04 16:53 | GA-2173 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-04 16:39 | 2025-07-05 06:24 | Coil plugged w/ cottonwood, washed. HP back to normal. |
| RD481858 | 2025-07-04 19:21 | GA-3979 | A | R-448A/449A | 15 | CTRL | CF | Y | 2025-07-04 19:13 | 2025-07-05 03:02 | Suction transducer reading bad, replaced. |
| RD481895 | 2025-07-04 20:51 | SC-3256 | E | R-404A | 5 | CTRL | CF | Y | 2025-07-04 20:01 | 2025-07-05 06:36 | Control xfmr blown. Replaced. |
| RD481933 | 2025-07-05 12:47 | GA-1480 | C | R-448A/449A | 5 | COND | CF | Y | 2025-07-05 11:56 | 2025-07-05 17:19 | Cond fan cycling control failed, fans off. Replaced. |
| RD481968 | 2025-07-05 16:23 | TN-3906 | B | R-448A/449A | 15 | CMP | CF | Y | 2025-07-05 15:40 | 2025-07-05 23:56 | Comp 5 low oil, failed to restart. Added oil, replaced OL switch. |
| RD482022 | 2025-07-06 05:40 | AL-3938 | C | R-448A/449A | 5 |   | CUS | N | 2025-07-06 04:49 | 2025-07-06 13:19 | Breaker switched off by cleaning crew. |
| RD482044 | 2025-07-06 05:50 | GA-1636 | A | R-448A/449A | 5 | EXV | CF | Y | 2025-07-06 05:32 | 2025-07-06 07:40 | Liquid line solenoid ckt B4 not opening. New coil. |
| RD482104 | 2025-07-06 15:08 | GA-4025 | B | R-448A/449A | 5 | EXV | CF | Y | 2025-07-06 14:52 | 2025-07-06 18:58 | TXV hunting, ckt C2. Adjusted superheat, replaced powerhead. |
| RD482129 | 2025-07-06 15:16 | SC-3471 | D | R-448A/449A | 5 | CMP | CF | Y | 2025-07-06 14:59 | 2025-07-07 01:10 | Comp 5 tripped on overload, contactor pitted. Replaced contactor, reset. |
| RD482162 | 2025-07-06 18:04 | NC-1844 | A | R-404A | 5 | CMP | CF | N | 2025-07-06 17:59 | 2025-07-06 20:52 | Comp 5 open winding, locked out. Temp unit ordered. |
| RD482197 | 2025-07-06 21:46 | NC-2075 | D | R-448A/449A | 5 | CMP | CF | Y | 2025-07-06 21:29 | 2025-07-06 23:45 | Comp 2 broken valve plate. Rebuilt head. |
| RD482199 | 2025-07-06 22:46 | GA-1625 | B | R-448A/449A | 5 |   | NFF | N |   | 2025-07-07 02:51 | Case in defrost at time of alarm. No action. |
| RD482230 | 2025-07-07 02:54 | GA-3922 | A | R-404A | 5 |   | CUS | N | 2025-07-07 02:48 | 2025-07-07 04:48 | Curtains left down / product blocking return air. |
| RD482242 | 2025-07-07 03:51 | TN-3770 | A | R-448A/449A | 5 | CTRL | CF | Y | 2025-07-07 03:01 | 2025-07-07 12:12 | Lost phase from utility. Reset after power restored. |
| RD482290 | 2025-07-07 17:43 | FL-2956 | C | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-07 17:39 | 2025-07-08 02:10 | Found leak at receiver sight glass. Pulled, brazed, recharged 75 lb. |
| RD482298 | 2025-07-07 18:24 | GA-4040 | A | R-404A | 5 | CMP | CF | Y | 2025-07-07 17:32 | 2025-07-08 01:55 | Comp 3 broken valve plate. Rebuilt head. |
| RD482358 | 2025-07-08 12:07 | GA-1583 | B | R-404A | 5 | CMP | CF | Y | 2025-07-08 11:52 | 2025-07-08 21:45 | Comp 4 broken valve plate. Rebuilt head. |
| RD482415 | 2025-07-09 05:18 | AL-3272 | B | R-404A | 15 | COND | PM | N |   | 2025-07-09 08:58 | PM visit: coil plugged w/ cottonwood, washed. HP back to normal. |
| RD482457 | 2025-07-09 06:06 | AL-3362 | C | R-448A/449A | 15 | EXV | CF | Y | 2025-07-09 06:00 | 2025-07-09 10:39 | Drier plugged, high DP. Changed cores. |
| RD482467 | 2025-07-09 09:29 | GA-2021 | C | R-407A | 5 | CTRL | CF | Y | 2025-07-09 08:51 | 2025-07-09 14:42 | Control xfmr blown. Replaced. |
| RD482472 | 2025-07-09 11:03 | AL-3798 | B | R-448A/449A | 5 |   | CUS | N | 2025-07-09 10:59 | 2025-07-09 17:16 | Breaker switched off by cleaning crew. |
| RD482507 | 2025-07-09 16:27 | GA-1625 | B | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-09 16:23 | 2025-07-09 18:31 | Found leak at discharge vibration line. Pulled, brazed, recharged 42 lb. |
| RD482555 | 2025-07-09 16:56 | GA-1451 | C | R-448A/449A | 5 |   | CUS | N | 2025-07-09 16:41 | 2025-07-10 01:06 | Breaker switched off by cleaning crew. |
| RD482562 | 2025-07-09 17:33 | GA-3618 | A | R-448A/449A | 5 | CMP | CF | Y | 2025-07-09 17:29 | 2025-07-10 07:15 | Comp 3 VFD fault F-07. Replaced drive. |
| RD482616 | 2025-07-09 20:20 | GA-4098 | A | R-448A/449A | 5 | EVAP | CF | Y | 2025-07-09 19:53 | 2025-07-10 01:02 | Defrost termination stat failed, case iced. |
| RD482650 | 2025-07-09 21:17 | FL-1493 | A | R-448A/449A | 5 | COND | CF | Y | 2025-07-09 20:44 | 2025-07-10 01:25 | Cond fan cycling control failed, fans off. Replaced. |
| RD482678 | 2025-07-09 22:09 | GA-2557 | C | R-448A/449A | 5 | LEAK | CF | Y | 2025-07-09 22:04 | 2025-07-10 01:30 | Found leak at evap return bend. Pulled, brazed, recharged 55 lb. |
| RD482687 | 2025-07-10 02:42 | NC-1211 | B | R-404A | 15 |   | NFF | N | 2025-07-10 02:09 | 2025-07-10 13:38 | Case in defrost at time of alarm. No action. |
| RD482714 | 2025-07-10 06:17 | NC-1264 | C | R-407A | 5 |   | NFF | N | 2025-07-10 05:30 | 2025-07-10 15:56 | No fault found, temps OK on arrival. |
| RD482721 | 2025-07-10 09:25 | SC-1813 | B | R-407A | 5 | CMP | CF | Y | 2025-07-10 08:46 | 2025-07-10 18:32 | Comp 2 broken valve plate. Rebuilt head. |
| RD482737 | 2025-07-10 17:44 | SC-3818 | D | R-448A/449A | 5 | COND | PM | N |   | 2025-07-10 22:04 | PM visit: dirty condenser, head press high on arrival. Cleaned. |
| RD482744 | 2025-07-10 18:50 | TN-3601 | C | R-448A/449A | 5 |   | NFF | N |   | 2025-07-11 02:35 | Ops normal. Monitored 30 min. |
| RD482759 | 2025-07-10 23:02 | GA-4097 | B | R-448A/449A | 5 | CMP | CF | Y | 2025-07-10 22:47 | 2025-07-11 03:58 | Comp 2 VFD fault F-07. Replaced drive. |
| RD482788 | 2025-07-11 00:32 | GA-1286 | A | R-448A/449A | 5 |   | NFF | N |   | 2025-07-11 06:33 | Ops normal. Monitored 30 min. |
| RD482795 | 2025-07-11 07:18 | NC-2270 | B | R-404A | 15 |   | NFF | N | 2025-07-11 06:24 | 2025-07-11 16:00 | No fault found, temps OK on arrival. |
| RD482849 | 2025-07-11 07:21 | GA-4102 | D | R-404A | 5 | COND | CF | Y | 2025-07-11 06:30 | 2025-07-11 23:48 | Dirty condenser, head press high on arrival. Cleaned. |
| RD482867 | 2025-07-11 09:48 | GA-3935 | C | R-744 (CO2) | 15 | EXV | CF | Y | 2025-07-11 09:15 | 2025-07-11 18:12 | Drier plugged, high DP. Changed cores. |
| RD482922 | 2025-07-11 12:22 | GA-3203 | A | R-448A/449A | 15 |   | NFF | N | 2025-07-11 11:58 | 2025-07-12 11:27 | Ops normal. Monitored 30 min. |
| RD482961 | 2025-07-11 18:04 | SC-2103 | E | R-448A/449A | 5 | EVAP | DUP | Y | 2025-07-11 17:55 | 2025-07-12 04:14 | Dup of earlier ticket, same rack. |

… (1,262 more rows in the original file)
