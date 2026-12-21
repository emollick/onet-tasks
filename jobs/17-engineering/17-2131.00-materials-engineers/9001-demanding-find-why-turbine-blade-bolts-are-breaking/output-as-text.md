# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cache\_Draw\_blade\_bolts\_report.docx

[Open the file](output/Cache_Draw_blade_bolts_report.docx) · Word document, 265 KB

For Timothy Richards, VP Operations. Copy: Christine Vandenberg. 11 March 2026. Running hours to 28 February 2026. Tags such as \[W5\] give the tab of the attached workbook where a number is worked out. Tab 13 lists the main numbers with their source files.

#### The short answer

**Most of the broken bolts were never tight enough, and that is our doing.** In September 2022 our work instruction changed the thread paste from M-70 to N-1400 and kept the same torque. With the new paste, that torque clamps the joint 30% less \[W5\]. An under-tightened bolt flexes with every turn of the rotor, cracks, and breaks after roughly 8,800 to 16,200 running hours \[W2\]. This explains 48 of the 54 broken bolts, from both suppliers. I am confident in it: field load readings, the lab's torque tests and the break record all point the same way.

**The other six came from one bad furnace batch,** Pacific Crest lot 23-118, charge C. That is a supplier fault, and we can claim for it. The lab blamed hydrogen and Pacific Crest for everything. It is right about these six bolts and wrong about the 48.

**Eleven turbines must stop today.** Each has two or more broken bolts in one blade joint. The turbine maker, Norvane, does not allow a turbine to run in that state. Five more have one broken bolt and may run only with a 10 m/s wind limit. All 16 are running now with no limit.

#### Decisions needed from you

|     | **Decision**                                                                                                  | **By**    | **Reason and cost**                                                                                                                               |
|-----|---------------------------------------------------------------------------------------------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Stop and pin** CD-08, 11, 14, 19, 22, 31, 39, 45, 55, 58 and 63                                             | Today     | Norvane bulletin, section 2. They return one by one, about 19 March to 7 April. Lost output about 3 GWh, my estimate \[W8\]                       |
| 2   | **Limit to 10 m/s** CD-27, 36, 42, 50 and 71. Also CD-03, 04, 66 and 69 until each is checked, about 17 March | Today     | The five have one broken bolt, so the limit stays until new bolts arrive: 29 May to 12 June. About 7 GWh \[W8\]. The other four are my precaution |
| 3   | **Go back to M-70 paste** at 2,450 N·m and bar N-1400 from blade bolts                                        | 13 March  | Crews start on 16 March and need the corrected instruction. We hold 14 kg. Reorder now                                                            |
| 4   | **Order 1,620 more bolts** to a tighter specification, and put the same terms on the open order for 1,620     | 27 March  | We need 56 more sets after 10 April and the open order covers 30 \[W9\]. Try Halvorsen first, so one supplier's delay cannot stop us              |
| 5   | **Fund a second crew from 25 May**                                                                            | 27 March  | Last loose joint replaced by 28 August instead of 4 December \[W10\]. The folder has no crew cost. Lucas to price it                              |
| 6   | **Claim for the 640 bolts of charge 23-118C only.** Do not send the drafted letter                            | This week | A claim for every bolt would fail on our own evidence \[W11\]                                                                                     |

#### Where the 72 turbines stand

| **State**                                                  | **From today**          | **By 10 April**                            |
|------------------------------------------------------------|-------------------------|--------------------------------------------|
| Stopped                                                    | 11                      | 0                                          |
| 10 m/s limit                                               | 5, plus 4 until checked | 5                                          |
| No limit, checked for broken bolts every 500 running hours | 0                       | 15                                         |
| No limit, normal running                                   | 52                      | 52, of which 48 have no loose joint \[W3\] |

**This does not remove the risk by the windy season.** We have 71 loose joints and good bolts for 17. Fifty-six joints must wait for new bolts. I expect about 7 of them to break a first bolt by 25 May (range 3 to 12) \[W8\]. Each time, that turbine drops to 10 m/s. The plan is built to catch these one bolt at a time, before a joint loses a second.

#### Why the bolts break

**Cause 1, 48 bolts: the paste change left the joints loose.** A torque wrench measures how hard the nut is to turn, not how hard the bolt pulls. N-1400 is the less slippery paste, so more of the same 2,450 N·m is lost to friction. Revision D of WI-PB-114 (12 September 2022) swapped the pastes as a stores consolidation and noted "torque values unchanged". The revision table lists Stores and EHS as reviewers, not Engineering.

(picture: Left: load in 144 bolts, four M-70 joints at 481 to 563 kN and four N-1400 joints at 294 to 440 kN against a 470 kN minimum. Right: running hours by paste and supplier, with first breaks only in N-1400 joints.)

Figure 1. A: February load audit, 144 bolts \[W5\]. B: every bolt set fitted since 2021 except the November trial on CD-31B \[W3, W4\].

- **Measured load.** Bolts in M-70 joints average 524 kN and in N-1400 joints 368 kN. All 72 N-1400 bolts are below Norvane's 470 kN minimum. No M-70 bolt is. The audit's overall mean, 446 kN, hides this \[W5\].

- **The lab rig agrees.** New bolts at 2,450 N·m gave 578 kN with M-70 and 408 kN with N-1400 \[W5\]. Both pastes keep about 90% of that in service, so the joints did not work loose. They started loose.

- **The record agrees.** None of 45 M-70 sets has broken a bolt, after 17,100 to 25,100 hours. Of 72 N-1400 sets, 21 have \[W4\].

- **The physics agrees.** On the strain-gauged turbine, a bolt at 500 kN or more never sees a stress swing large enough to do damage. At 375 kN the design life is about 4,500 hours \[W6\]. A design curve is cautious, so first breaks at about twice that are what one would expect.

- **The break pattern agrees.** All 48 broke in the first loaded thread, in two arcs of the joint (positions 10 to 16 and 36 to 43), as bending would do. The five hard bolts in CD-31B broke at scattered positions \[W2\].

##### Other explanations, and why they fail

| **Explanation**                                        | **Evidence against it**                                                                                                                                                             |
|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Poor Pacific Crest bolts                               | Halvorsen bolts break too: 4 of 12 sets with N-1400. Pacific Crest lot 22-061 broke in 14 of 36 sets with N-1400 and in 0 of 15 with M-70 \[W4\]                                    |
| A careless crew or a bad wrench                        | Both crews and all three wrenches appear on both sides. The largest wrench error is 2.1%, against a 30% loss of load \[W4\]                                                         |
| Bolts are tight: every joint passed its 500-hour check | The check turns the nut with the same torque that left it loose, so it cannot move. The four N-1400 joints in the audit all passed at zero degrees and measure 356 to 379 kN \[W5\] |
| M-70 is the worse paste (CD-31B trial)                 | All five bolts that broke in the trial were from the hard batch, and the joint measures 523 kN \[W5\]. See cause 2                                                                  |

**Cause 2, six bolts: one furnace batch is too hard.** The supplier's own certificate shows charge C of lot 23-118 was tempered at about 450 °C instead of 545 °C, with an alarm, and released. The two bolts tested measure 42.1 and 42.6 HRC. The limit for this bolt class is 39. Steel that hard can crack under steady load within days. In the November trial on CD-31B, 32 of the 54 bolts were from this batch, because stores drew from two bins. Five of the 32 broke within 195 running hours. None of the others did \[W2, W11\]. The sixth was a single replacement in CD-11B.

#### What I think of the lab's conclusion

[TABLE]

Do not act on its advice to withdraw all Pacific Crest bolts. That would strip 15 joints that have never broken a bolt, leave 12 loose Halvorsen joints running, and cut our usable stock from 925 bolts to 160. I will ask the lab to correct sections 9 and 10. The correction matters because Aisha's claim will rest on this report.

#### Lucas's four points

| **Proposal**                                           | **Answer**                           | **Reason**                                                                                                                                                                                                                                                                                                                                 |
|--------------------------------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Re-torque the 71 joints to 3,450 N·m, no new bolts | **Reject**                           | Our wrenches stop at 3,300 N·m. Norvane's torque is 2,450. On the lab's figures, bolts tightened a second time would average 508 kN at 3,450, and 5 of 8 would still be under the 510 kN minimum. One of 12 new bolts would reach 727 kN, against a 640 maximum \[W5\]. And no torque repairs a bolt that has already started to crack     |
| 2\. Stay on N-1400                                     | **Reject**                           | The trial failed because of the bolts, not the paste. All five that broke were from the hard batch. The joint itself measures 523 kN, as it should \[W5\]. A 500-hour check at zero degrees does not show that a joint is tight, as explained above                                                                                        |
| 3\. Keep the six-month ultrasonic inspection           | **Reject**                           | It can find a crack only once it is 4 mm deep. From there, the marks on the fractures count about 140 to 150 running hours to the break, or one to four weeks. March to August is 3,200 hours \[W7\]. Setting it to find something else does not change that. A break check every 500 hours replaces it (see "How the waiting joints run") |
| 4\. 1,611 bolts on hand, enough for 29 joints          | **Reject the count.** Full sets: yes | Usable: 925, which is 17 sets. Take out 551 from the hard batch, 88 used bolts (Norvane bars re-use) and 47 with no known lot \[W9\]                                                                                                                                                                                                       |

The plan uses Lucas's crew figures. His CD-31B trial was useful: its load readings show that the old paste and procedure still give a properly tight joint.

#### What Aisha can claim

**Do not send the drafted letter. Send a short notice this week for charge 23-118C only,** then the amounts once ten unbroken bolts from bin R4-07 have been hardness tested \[W11\].

| **Can claim**                                                                                                                      | **Cannot claim**                                                                                                |
|------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| All 640 bolts of charge C: 551 in stores, about 80 in joints, 3 pulled, 6 broken. Ask for replacements, which would make 11 sets   | Lot 22-061 and charges A, B and D of 23-118. They are within limits on certificate, and in the lab where tested |
| The second CD-31B set (54 bolts, one crew-day), the call-outs for the six breaks, and taking hard bolts out of CD-27B, 42A and 71C | The 48 other broken bolts, new sets for those joints, and the turbine time. Our paste change caused them        |
| A share of the lab cost (two of five broken samples)                                                                               | CD-31 standing still. CD-31C would stop it anyway                                                               |

Expect two counter-arguments. The certificate showed the 450 °C record and we filed it without objection. And only two hard bolts have been tested, both broken. The certificate also helps us: it carries test results for charges A, B and D but none for C. Price, warranty period and contract terms are not in the folder. Aisha needs them before naming a sum.

#### What we do

##### Now, 11 to 13 March

- Stop 11 turbines and limit nine (decisions 1 and 2). Any new break anywhere: one bolt, 10 m/s the same day. Two in one joint, stop.

- Quarantine the 551 hard bolts as evidence, and the 47 and 88. Issue the interim work instruction: M-70, new bolts only, and bolt length measured on at least 6 bolts per joint to show 510 to 640 kN.

- Report all breaks to Norvane, as its bulletin asks (section 5), and have Norvane confirm that M-70 matches its original assembly condition.

##### 16 March to 10 April: two crews, 12 calm days, 925 bolts

| **Calm day** | **Job**                                                                                                                                                               | **Crew-days**  | **Bolts**      |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|----------------|
| 1 to 2       | Turbines still turning first: hard bolts out of CD-42A, 71C and 27B. Check CD-03, 04, 36, 50, 66 and 69 for broken bolts                                              | 3              | 15             |
| 2 to 5       | Full sets on the six stopped turbines with one bad joint: CD-11B, 14A, 58A, 55C, 63C, 19B                                                                             | 6              | 324            |
| 5 to 10      | Full sets on the five with two: CD-45A+C, 08A+B, 31B+C, 22C+A, 39B+C. On CD-22A and CD-39C one bolt has broken; replacing them here frees the turbines from the limit | 10             | 540            |
| 10 to 11     | Re-measure the audited bolts in CD-38A, 06B and 52C (see "What I am not sure of")                                                                                     | 1.5            | 0              |
|              | **Total**, with 3.5 crew-days and 46 bolts in hand \[W9, W10\]                                                                                                        | **20.5 of 24** | **879 of 925** |

I use 16 of the 17 possible sets. A 17th would leave 7 bolts, enough for one new break before 25 May. The 46 I keep cover nine. There is about one chance in five that more than nine joints break by then \[W8\]. Those turbines, and any that loses a second bolt in one joint, would stand until new bolts arrive. If calm days run short, drop the re-measuring first, then CD-39C, then CD-22A.

##### After 10 April

**13 April to 22 May:** no bolts for full sets. The one crew checks the load on the 16 new sets (Norvane requires this at 300 to 600 hours) and makes the rounds for broken bolts. This fills its time. **From 25 May:** 56 sets, if the 18 May delivery passes inspection. The five joints with a broken bolt go first, then whole turbines, most hours first. One crew at two joints a week finishes on 4 December. Two crews finish on 28 August, if the new order is here by about 13 July. From 25 May the break checks need up to 1.25 crew-days a week on top of the bolt work \[W10\]. That is a further reason for the second crew.

##### How the waiting joints run

| **Joints that wait**        | **Turbines**                                           | **How they run until replaced**                                                                                                                           |
|-----------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5 with one broken bolt      | CD-27, 36, 42, 50, 71                                  | 10 m/s limit. Only about 5% of fatigue damage is done below 10 m/s \[W6\], but about three-quarters of output is lost \[W8\]                              |
| 39 whole, above 8,000 hours | The 11 that return, the 5 above, and CD-03, 04, 66, 69 | No limit, but every bolt is checked for breaks every 500 running hours, about every four weeks. **If the check is overdue, the turbine goes to 10 m/s**   |
| 12 whole, below 8,000 hours | CD-25, 33, 48, 60                                      | Normal. Checks start at 8,000 hours: CD-25 about 20 May, CD-48 about 10 July, CD-60 about 21 October. CD-33 from 15 April, because the audit disturbed it |

Why 8,000 hours: the earliest break was found at 8,830. Why 500: in all 14 joints with repeat breaks, the first find was a single bolt and the next came at least 778 hours later \[W2\]. **The safer alternative** is 10 m/s on every turbine with a joint above 8,000 hours. It would prevent most of the expected breaks but cost about 45 GWh more by 31 August, some 16% of site output \[W8\]. I do not recommend it while the checks are kept. If Lucas cannot staff the checks, it becomes the plan.

#### What has to change so this does not come back

| **Change**                                                                                                                                                                                                                                                                                                  | **Proposed owner**   | **By**   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------|
| **Work instruction Rev E.** Name M-70 by product, not only by stock number. Accept a joint on measured bolt load, not on torque or nut rotation. Replace the 500-hour torque check with a load check on 6 bolts (470 kN minimum). Never return used bolts to stock. Write in Norvane's stop and limit rules | Jorge Valdez         | 31 March |
| **Change control.** No change to paste, torque, bolt or washer without an engineer's signature and a torque test. Review what else change MCR-2022-088 replaced                                                                                                                                             | Christine Vandenberg | 30 April |
| **Bolt specification,** including PO-76840 before it ships: hardness 32 to 38 HRC, tests and furnace chart for every charge, no release after a furnace alarm without our consent, blast cleaning instead of acid pickling                                                                                  | Aisha Torres         | 27 March |
| **Receiving and stores.** Read the certificate, not just file it. Test five bolts per charge for hardness. One charge per joint where possible. Lot and position recorded for every bolt                                                                                                                    | Stores, J. Baker     | 18 May   |
| **One break record per joint,** counted the Norvane way. The count triggers the limit or stop. The log today mixes in duplicates and false calls and gives no count per joint \[W2\]                                                                                                                        | Lucas Mendez         | 31 March |

#### What I am not sure of

| **Open point**                        | **How uncertain**                                                                                                                                           | **What settles it**                                                                                    |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Is all of charge C too hard?          | Very likely. One furnace record covers the batch, but only two bolts are tested                                                                             | Hardness on 10 unbroken bolts, before the claim is priced                                              |
| Is charge C of lot 22-061 also weak?  | Broke in 8 of 12 sets, against 6 of 24 for A and B \[W4\]. About a 3% chance of luck alone. Its certificate is normal                                       | Hardness on five bolts as they come out, by 10 April. Could add to the claim. Does not change the plan |
| Did the audit loosen good joints?     | In CD-06B, 38A and 52C, 18 bolts each were re-tightened to the current instruction, which names N-1400. Paste used is not recorded                          | Re-measure their length, calm days 10 and 11. Not urgent: breaks take thousands of hours               |
| Which bolts are really in each joint? | Three bolts recorded as replaced later broke with their original head mark \[W2\]                                                                           | Crews read every head mark as they work                                                                |
| Crews, checks and paste               | I assumed two joints a week continues after July, a quarter crew-day per check, and under 0.8 kg of paste per set. Output figures use a generic power curve | Lucas confirms by 20 March. Weigh the first tub after one joint                                        |

Limits of 39 HRC (ISO 898-1) and the fatigue curve (Eurocode 3) are from published standards, not from the folder. Aisha should check the edition named in the purchase order.

#### Where the numbers come from

| **Tab**      | **Worked out there**                                            | **Source files**                                                 |
|--------------|-----------------------------------------------------------------|------------------------------------------------------------------|
| \[W1\]       | Action list, 117 joints                                         | All below                                                        |
| \[W2\]       | Broken bolts, cause, hours at break                             | CD_blade_bolt_defect_log.csv, CD_scada_monthly_2021-2026.csv     |
| \[W3, W4\]   | Hours per set; breaks by paste, supplier, crew, wrench, charge  | CD_blade_joint_history.xlsx, SCADA file                          |
| \[W5\]       | Bolt load and torque tests                                      | CD_bolt_load_measurements.xlsx, TBM-26-0147_raw_data.xlsx        |
| \[W6, W7\]   | Fatigue life; crack growth time                                 | Same two files; Norvane_SB-PB-017_rev2.pdf                       |
| \[W8\]       | Forecast of new breaks; lost output                             | SCADA file, joint history; generic power curve for output        |
| \[W9, W10\]  | Bolts; crew plan                                                | M36_bolt_stores_2026-03-06.xlsx, Lucas Mendez's email of 6 March |
| \[W11, W12\] | Claim; lab review                                               | PCF certificates, TBM-26-0147_lab_report.pdf                     |
| \[W13\]      | The main numbers in this report, page by page, with source file |                                                                  |

## Cache\_Draw\_blade\_bolts\_workbook.xlsx

[Open the file](output/Cache_Draw_blade_bolts_workbook.xlsx) · Excel workbook, 169 KB

**Sheet: Read me**

| Cache Draw blade bolts: analysis workbook |   |
|---|---|
| Supports the report of 11 March 2026. Operating hours run to 28 February 2026. |   |
| Tab | What is in it |
| 1 Actions | One line for each of the 117 joints re-bolted since 2021, in the order we act on them: hours, broken bolts, what we do, when. |
| 2 Breaks | Every line of the defect log, which ones count as a broken bolt, which of the two causes each belongs to, and hours at the break. |
| 3 Hours | Operating hours on each bolt set, computed from the SCADA hour counter. |
| 4 Comparison | Break counts by paste, supplier, crew, torque tool and furnace charge. |
| 5 Loads | The February load audit and the lab torque tests, summarised by paste. |
| 6 Fatigue | Fatigue life at each bolt load, from the CD-17A strain survey. Effect of the 10 m/s limit. |
| 7 Crack growth | Time from a detectable crack to a broken bolt, from the lab striation counts. |
| 8 Forecast | How many more joints will break and when. What stops and limits cost in output. |
| 9 Bolts | Stock count, what may be used, allocation of 925 usable bolts, paste. |
| 10 Plan | Calm-day plan 16 March to 10 April. Week plan from 25 May with one crew and with two. |
| 11 Claim | Where the 640 bolts of charge 23-118C are, what can be claimed, what cannot. |
| 12 Lab review | Each lab conclusion against the lab's own data. |
| 13 Report numbers | The main numbers in the report, page by page, with the value here and the source file. |
| SCADA h / SCADA counter | Monthly operating hours and month-end counter by turbine, copied from the SCADA file. |
| Conventions |   |
| • | Blue figures are typed in from the source files. Black figures are formulas. |
| • | Hours on a set = SCADA counter at the cut-off less counter at the end of the installation day. Part months are prorated by day, so each figure is good to about a day of running (10 to 20 h). |
| • | A break is dated when it was found, not when it happened. True hours at the break are somewhat lower than shown. |
| • | "M-70" is stock item 40-1108, named in WI-PB-114 revisions B and C. "N-1400" is stock item 40-2217, named in revision D from 12 September 2022. |
| • | Calm-day dates are expected dates if 12 calm days fall evenly over the 20 working days. The firm commitment is the end date, 10 April. |
| • | Judgment values of mine, not from the folder: 8,000 h start of checks; 500 h between checks; a quarter crew-day per broken-bolt check; half a crew-day per load re-measurement; the generic 2.3 MW power curve on tab 8; Eurocode 3 detail category 50 for bolts in tension on tab 6; ISO 898-1 limits for … |

**Sheet: 1 Actions**

| Action list: 117 joints re-bolted since 2021 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In action order. Hours to 28 February 2026. Broken bolts counted on the present set, whatever the cause, as Norvane SB-PB-017 section 2 requires. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Colour: red = stop now; amber = 10 m/s limit (or replaced with a stopped turbine); blue = waits, checked every 500 h; green = keep. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Joint | Set installed | Bolt supplier | Lot / charge | WI rev | Paste | Operating hours on set | Broken bolts | of which hard batch | Norvane rule | What we do | How it runs until then | When | Planned or latest date | New bolts from |
| 1 | CD-11B | 2023-01-31 | Pacific Crest Fastener | 22-061C | D | N-1400 | 16071.6 | 4 | 1 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 2, Crew 2, about 19 Mar. No later than 10 Apr | 2026-03-19 | 54 × HB-22-19 |
| 2 | CD-14A | 2022-11-28 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 17505.9 | 4 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 3, Crew 1, about 20 Mar. No later than 10 Apr | 2026-03-20 | 54 × HB-22-19 |
| 3 | CD-58A | 2023-02-27 | Pacific Crest Fastener | 22-061C | D | N-1400 | 15358.1 | 3 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 3, Crew 2, about 20 Mar. No later than 10 Apr | 2026-03-20 | 54 × 23-118A |
| 4 | CD-55C | 2023-03-22 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 15893.9 | 2 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 4, Crew 1, about 24 Mar. No later than 10 Apr | 2026-03-24 | 54 × 23-118A |
| 5 | CD-63C | 2023-03-29 | Pacific Crest Fastener | 22-061C | D | N-1400 | 14662.9 | 2 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 4, Crew 2, about 24 Mar. No later than 10 Apr | 2026-03-24 | 54 × 23-118A |
| 6 | CD-19B | 2024-02-13 | Pacific Crest Fastener | 23-118B | D | N-1400 | 10396.1 | 2 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 5, Crew 1, about 26 Mar. No later than 10 Apr | 2026-03-26 | 54 × 23-118B |
| 7 | CD-45A | 2022-12-05 | Pacific Crest Fastener | 22-061C | D | N-1400 | 16816.4 | 4 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 5, Crew 2, about 26 Mar. No later than 10 Apr | 2026-03-26 | 54 × 23-118B |
| 8 | CD-08A | 2022-10-10 | Pacific Crest Fastener | 22-061A | D | N-1400 | 16737.3 | 5 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 6, Crew 1, about 27 Mar. No later than 10 Apr | 2026-03-27 | 54 × 23-118B |
| 9 | CD-45C | 2022-12-07 | Pacific Crest Fastener | 22-061B | D | N-1400 | 16796 | 2 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 6, Crew 2, about 27 Mar. No later than 10 Apr | 2026-03-27 | 54 × 23-118B |
| 10 | CD-08B | 2022-10-11 | Pacific Crest Fastener | 22-061B | D | N-1400 | 16726.9 | 3 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 7, Crew 1, about 31 Mar. No later than 10 Apr | 2026-03-31 | 54 × 23-118B |
| 11 | CD-31B | 2025-11-05 | Pacific Crest Fastener | 23-118C ×32, 23-118D ×22 | C | M-70 | 1236.88 | 5 | 5 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 7, Crew 2, about 31 Mar. No later than 10 Apr | 2026-03-31 | 54 × 23-118D |
| 12 | CD-22C | 2022-11-09 | Pacific Crest Fastener | 22-061A | D | N-1400 | 17069.6 | 4 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 8, Crew 1, about 2 Apr. No later than 10 Apr | 2026-04-02 | 54 × 23-118D |
| 13 | CD-31C | 2023-01-04 | Pacific Crest Fastener | 22-061C | D | N-1400 | 16691.4 | 2 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 8, Crew 2, about 2 Apr. No later than 10 Apr | 2026-04-02 | 54 × 23-118D |
| 14 | CD-22A | 2022-11-07 | Pacific Crest Fastener | 22-061B | D | N-1400 | 17090.5 | 1 | 0 | 10 m/s limit | Replace full set of 54 with M-70 paste | Turbine already stopped for the other joint. Replace in the same visit | Calm day 9, Crew 1, about 3 Apr. No later than 10 Apr | 2026-04-03 | 34 × 23-118A + 20 × 23-118B |
| 15 | CD-39B | 2023-01-24 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 16770.6 | 3 | 0 | Stop | Replace full set of 54 with M-70 paste | Turbine stopped and rotor pinned from today | Calm day 9, Crew 2, about 3 Apr. No later than 10 Apr | 2026-04-03 | 54 × 23-118D |
| 16 | CD-39C | 2023-01-25 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 16760.2 | 1 | 0 | 10 m/s limit | Replace full set of 54 with M-70 paste | Turbine already stopped for the other joint. Replace in the same visit | Calm day 10, Crew 2, about 7 Apr. No later than 10 Apr | 2026-04-07 | 21 × 23-118B + 33 × 23-118D |
| 17 | CD-36A | 2023-05-22 | Pacific Crest Fastener | 22-061C | D | N-1400 | 14853 | 1 | 0 | 10 m/s limit | Replace full set of 54 with M-70 paste | 10 m/s limit from today until the full set is replaced | Week of 25 May, one crew (with two crews: week of 25 May) | 2026-05-29 | PO-76840, if it passes inspection |
| 18 | CD-27B | 2023-04-25 | Pacific Crest Fastener | 22-061C | D | N-1400 | 14713.2 | 1 | 0 | 10 m/s limit | First take out the 5 hard 23-118C bolts. Then replace full set | 10 m/s limit from today until the full set is replaced | Hard bolts out: calm day 2, about 19 Mar. Full set: week of 25 May, one crew (with two crews: week of 25 May) | 2026-05-29 | 5 now from 23-118D / HB-22-19. PO-76840, if it passes inspection |
| 19 | CD-50C | 2023-06-21 | Pacific Crest Fastener | 22-061C | D | N-1400 | 13662.6 | 1 | 0 | 10 m/s limit | Replace full set of 54 with M-70 paste | 10 m/s limit from today until the full set is replaced | Week of 1 Jun, one crew (with two crews: week of 25 May) | 2026-06-05 | PO-76840, if it passes inspection |
| 20 | CD-71C | 2024-03-27 | Pacific Crest Fastener | 23-118B | D | N-1400 | 9968.94 | 1 | 0 | 10 m/s limit | First take out the 5 hard 23-118C bolts. Then replace full set | 10 m/s limit from today until the full set is replaced | Hard bolts out: calm day 1, about 17 Mar. Full set: week of 1 Jun, one crew (with two crews: week of 25 May) | 2026-06-05 | 5 now from 23-118D / HB-22-19. PO-76840, if it passes inspection |
| 21 | CD-42A | 2024-03-04 | Pacific Crest Fastener | 23-118B | D | N-1400 | 9953.46 | 1 | 0 | 10 m/s limit | First take out the 5 hard 23-118C bolts. Then replace full set | 10 m/s limit from today until the full set is replaced | Hard bolts out: calm day 1, about 17 Mar. Full set: week of 8 Jun, one crew (with two crews: week of 1 Jun) | 2026-06-12 | 5 now from 23-118D / HB-22-19. PO-76840, if it passes inspection |
| 22 | CD-14B | 2022-11-29 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 17494 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 8 Jun, one crew (with two crews: week of 1 Jun) | 2026-06-12 | PO-76840, if it passes inspection |
| 23 | CD-14C | 2022-11-30 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 17482.2 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 15 Jun, one crew (with two crews: week of 1 Jun) | 2026-06-19 | PO-76840, if it passes inspection |
| 24 | CD-22B | 2022-11-08 | Pacific Crest Fastener | 22-061C | D | N-1400 | 17080 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 15 Jun, one crew (with two crews: week of 1 Jun) | 2026-06-19 | PO-76840, if it passes inspection |
| 25 | CD-45B | 2022-12-06 | Pacific Crest Fastener | 22-061A | D | N-1400 | 16806.2 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 22 Jun, one crew (with two crews: week of 8 Jun) | 2026-06-26 | PO-76840, if it passes inspection |
| 26 | CD-39A | 2023-01-23 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 16781 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 22 Jun, one crew (with two crews: week of 8 Jun) | 2026-06-26 | PO-76840, if it passes inspection |
| 27 | CD-08C | 2022-10-12 | Pacific Crest Fastener | 22-061C | D | N-1400 | 16716.6 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 29 Jun, one crew (with two crews: week of 8 Jun) | 2026-07-03 | PO-76840, if it passes inspection |
| 28 | CD-31A | 2023-01-02 | Pacific Crest Fastener | 22-061A | D | N-1400 | 16714 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 29 Jun, one crew (with two crews: week of 8 Jun) | 2026-07-03 | PO-76840, if it passes inspection |
| 29 | CD-11A | 2023-01-30 | Pacific Crest Fastener | 22-061B | D | N-1400 | 16081.9 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 6 Jul, one crew (with two crews: week of 15 Jun) | 2026-07-10 | PO-76840, if it passes inspection |
| 30 | CD-11C | 2023-02-01 | Pacific Crest Fastener | 22-061A | D | N-1400 | 16060 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 6 Jul, one crew (with two crews: week of 15 Jun) | 2026-07-10 | PO-76840, if it passes inspection |
| 31 | CD-55A | 2023-03-20 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 15920 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 13 Jul, one crew (with two crews: week of 15 Jun) | 2026-07-17 | PO-76840, if it passes inspection |
| 32 | CD-55B | 2023-03-21 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 15907 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 13 Jul, one crew (with two crews: week of 15 Jun) | 2026-07-17 | PO-76840, if it passes inspection |
| 33 | CD-58B | 2023-02-28 | Pacific Crest Fastener | 22-061A | D | N-1400 | 15346.1 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 20 Jul, one crew (with two crews: week of 22 Jun) | 2026-07-24 | PO-76840, if it passes inspection |
| 34 | CD-58C | 2023-03-01 | Pacific Crest Fastener | 22-061B | D | N-1400 | 15333 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 20 Jul, one crew (with two crews: week of 22 Jun) | 2026-07-24 | PO-76840, if it passes inspection |
| 35 | CD-36B | 2023-05-23 | Pacific Crest Fastener | 22-061A | D | N-1400 | 14831.7 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 27 Jul, one crew (with two crews: week of 22 Jun) | 2026-07-31 | PO-76840, if it passes inspection |
| 36 | CD-36C | 2023-05-24 | Pacific Crest Fastener | 22-061B | D | N-1400 | 14810.5 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 27 Jul, one crew (with two crews: week of 22 Jun) | 2026-07-31 | PO-76840, if it passes inspection |
| 37 | CD-27A | 2023-04-24 | Pacific Crest Fastener | 22-061B | D | N-1400 | 14732.3 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 3 Aug, one crew (with two crews: week of 29 Jun) | 2026-08-07 | PO-76840, if it passes inspection |
| 38 | CD-27C | 2023-04-26 | Pacific Crest Fastener | 22-061A | D | N-1400 | 14694.1 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 3 Aug, one crew (with two crews: week of 29 Jun) | 2026-08-07 | PO-76840, if it passes inspection |
| 39 | CD-63A | 2023-03-27 | Pacific Crest Fastener | 22-061A | D | N-1400 | 14691.2 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 10 Aug, one crew (with two crews: week of 29 Jun) | 2026-08-14 | PO-76840, if it passes inspection |
| 40 | CD-63B | 2023-03-28 | Pacific Crest Fastener | 22-061B | D | N-1400 | 14677.1 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 10 Aug, one crew (with two crews: week of 29 Jun) | 2026-08-14 | PO-76840, if it passes inspection |
| 41 | CD-50A | 2023-06-19 | Pacific Crest Fastener | 22-061A | D | N-1400 | 13701.1 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 17 Aug, one crew (with two crews: week of 6 Jul) | 2026-08-21 | PO-76840, if it passes inspection |
| 42 | CD-50B | 2023-06-20 | Pacific Crest Fastener | 22-061B | D | N-1400 | 13681.8 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 17 Aug, one crew (with two crews: week of 6 Jul) | 2026-08-21 | PO-76840, if it passes inspection |
| 43 | CD-66A | 2023-06-12 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 13464.2 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 24 Aug, one crew (with two crews: week of 6 Jul) | 2026-08-28 | PO-76840, if it passes inspection |
| 44 | CD-66B | 2023-06-13 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 13444.6 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 24 Aug, one crew (with two crews: week of 6 Jul) | 2026-08-28 | PO-76840, if it passes inspection |
| 45 | CD-66C | 2023-06-14 | Halvorsen Bolt Works | HB-22-19 | D | N-1400 | 13425 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 31 Aug, one crew (with two crews: week of 13 Jul) | 2026-09-04 | PO-76840, if it passes inspection |
| 46 | CD-04A | 2023-07-17 | Pacific Crest Fastener | 22-061B | D | N-1400 | 13430.5 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 31 Aug, one crew (with two crews: week of 13 Jul) | 2026-09-04 | PO-76840, if it passes inspection |
| 47 | CD-04B | 2023-07-18 | Pacific Crest Fastener | 22-061C | D | N-1400 | 13413.2 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 7 Sep, one crew (with two crews: week of 13 Jul) | 2026-09-11 | New order, due by 31 Aug |
| 48 | CD-04C | 2023-07-19 | Pacific Crest Fastener | 22-061A | D | N-1400 | 13396 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 7 Sep, one crew (with two crews: week of 13 Jul) | 2026-09-11 | New order, due by 31 Aug |
| 49 | CD-69A | 2023-08-14 | Pacific Crest Fastener | 22-061C | D | N-1400 | 12515.1 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 14 Sep, one crew (with two crews: week of 20 Jul) | 2026-09-18 | New order, due by 31 Aug |
| 50 | CD-69B | 2023-08-15 | Pacific Crest Fastener | 22-061A | D | N-1400 | 12499.3 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 14 Sep, one crew (with two crews: week of 20 Jul) | 2026-09-18 | New order, due by 31 Aug |
| 51 | CD-69C | 2023-08-16 | Pacific Crest Fastener | 22-061B | D | N-1400 | 12483.4 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s until first check (calm day 1, about 17 Mar). Then check every 500 h, or 10 m/s if overdue | Week of 21 Sep, one crew (with two crews: week of 20 Jul) | 2026-09-25 | New order, due by 31 Aug |
| 52 | CD-19A | 2024-02-12 | Pacific Crest Fastener | 23-118A | D | N-1400 | 10407.8 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 21 Sep, one crew (with two crews: week of 20 Jul) | 2026-09-25 | New order, due by 31 Aug |
| 53 | CD-19C | 2024-02-14 | Pacific Crest Fastener | 23-118D | D | N-1400 | 10384.4 | 0 | 0 | none | Replace full set of 54 with M-70 paste | Turbine stopped with its other joint. After return: broken-bolt check every 500 h, or 10 m/s if overdue | Week of 28 Sep, one crew (with two crews: week of 27 Jul) | 2026-10-02 | New order, due by 31 Aug |
| 54 | CD-71A | 2024-03-25 | Pacific Crest Fastener | 23-118D | D | N-1400 | 9998.21 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 28 Sep, one crew (with two crews: week of 27 Jul) | 2026-10-02 | New order, due by 31 Aug |
| 55 | CD-71B | 2024-03-26 | Pacific Crest Fastener | 23-118A | D | N-1400 | 9983.58 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 5 Oct, one crew (with two crews: week of 27 Jul) | 2026-10-09 | New order, due by 31 Aug |
| 56 | CD-42B | 2024-03-05 | Pacific Crest Fastener | 23-118D | D | N-1400 | 9939.82 | 0 | 0 | none | Replace full set of 54 with M-70 paste | 10 m/s with the turbine until its broken joint is replaced. Then broken-bolt check every 500 h, or 10 m/s if overdue | Week of 5 Oct, one crew (with two crews: week of 27 Jul) | 2026-10-09 | New order, due by 31 Aug |

… (62 more rows and more columns in the original file)

**Sheet: 2 Breaks**

| Defect log, cleaned |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: CD\_blade\_bolt\_defect\_log.csv, all 62 lines in original order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work order | Date found | Turbine | Blade | Pos. | Location | Head mark | Note in log | Counts as broken? | Cause | Bolt set | Set installed | Hours on set at break | Why treated this way |
| WO-50014 | 2022-06-14 | CD-44 | B | 20 | - | - | cap missing, thread end rusty. Cleaned, recapped | No | - | - |   |   | Not a broken bolt, see note |
| WO-53236 | 2023-10-03 | CD-18 | C | 7 | - | - | nut corroded, bolt OK. Nut not disturbed | No | - | - |   |   | Not a broken bolt, see note |
| WO-53856 | 2024-07-24 | CD-08 | A | 12 | thread, first engaged | PCF 10.9 22-061A | broken, stub removed from nut side | Yes | Fatigue | CD-08A | 2022-10-10 | 9019.19 | First engaged thread |
| WO-53883 | 2024-08-28 | CD-14 | A | 39 | thread, first engaged | HBW 10.9 HB-22-19 | bolt end found in hub | Yes | Fatigue | CD-14A | 2022-11-28 | 10037.2 | First engaged thread |
| WO-53934 | 2024-09-05 | CD-45 | A | 40 | thread, first engaged | PCF 10.9 22-061C | head loose, pulled by hand | Yes | Fatigue | CD-45A | 2022-12-05 | 9455.7 | First engaged thread |
| WO-54203 | 2024-10-03 | CD-22 | C | 13 | thread, first engaged | PCF 10.9 22-061A | head loose, pulled by hand | Yes | Fatigue | CD-22C | 2022-11-09 | 10119.1 | First engaged thread |
| WO-54434 | 2024-12-05 | CD-27 | B | 33 | - | - | UT indication. Re-scanned, false call, bolt left in | No | - | - |   |   | Not a broken bolt, see note |
| WO-54464 | 2025-01-15 | CD-08 | B | 38 | thread, first engaged | - | head loose, pulled by hand | Yes | Fatigue | CD-08B | 2022-10-11 | 11162.2 | First engaged thread, head mark not recorded |
| WO-54525 | 2025-02-03 | CD-11 | B | 43 | thread, first engaged | PCF 10.9 22-061C | head loose, pulled by hand | Yes | Fatigue | CD-11B | 2023-01-31 | 10541.1 | First engaged thread |
| WO-54593 | 2025-02-17 | CD-39 | B | 12 | thread, first engaged | HBW 10.9 HB-22-19 | head loose, pulled by hand | Yes | Fatigue | CD-39B | 2023-01-24 | 11209.2 | First engaged thread |
| WO-54805 | 2025-03-11 | CD-71 | C | 12 | - | - | cap missing, recapped | No | - | - |   |   | Not a broken bolt, see note |
| WO-54848 | 2025-03-17 | CD-45 | A | 12 | thread, first engaged | PCF 10.9 22-061C | broken in thread, rusty stain on face | Yes | Fatigue | CD-45A | 2022-12-05 | 11661.1 | First engaged thread |
| WO-54848 | 2025-03-17 | CD-45 | A | 13 | thread, first engaged | PCF 10.9 22-061C | broken in thread, rusty stain on face | Yes | Fatigue | CD-45A | 2022-12-05 | 11661.1 | First engaged thread |
| WO-54874 | 2025-03-31 | CD-08 | A | 41 | thread, first engaged | PCF 10.9 22-061A | found at semiannual | Yes | Fatigue | CD-08A | 2022-10-10 | 12037.3 | First engaged thread |
| WO-54874 | 2025-03-31 | CD-08 | A | 42 | thread, first engaged | PCF 10.9 22-061A | found at semiannual | Yes | Fatigue | CD-08A | 2022-10-10 | 12037.3 | First engaged thread |
| WO-54940 | 2025-04-23 | CD-14 | A | 13 | thread, first engaged | HBW 10.9 HB-22-19 | found during pitch grease | Yes | Fatigue | CD-14A | 2022-11-28 | 13034.7 | First engaged thread |
| WO-54940 | 2025-04-23 | CD-14 | A | 14 | thread, first engaged | HBW 10.9 HB-22-19 | found during pitch grease | Yes | Fatigue | CD-14A | 2022-11-28 | 13034.7 | First engaged thread |
| WO-54979 | 2025-04-23 | CD-31 | C | 40 | thread, first engaged | - | found on tap test | Yes | Fatigue | CD-31C | 2023-01-04 | 12263.4 | First engaged thread, head mark not recorded |
| WO-55021 | 2025-04-23 | CD-55 | C | 43 | thread, first engaged | HBW 10.9 HB-22-19 | found on tap test | Yes | Fatigue | CD-55C | 2023-03-22 | 11261.5 | First engaged thread |
| WO-55103 | 2025-04-24 | CD-22 | C | 39 | thread, first engaged | PCF 10.9 22-061A | bolt end found in hub | Yes | Fatigue | CD-22C | 2022-11-09 | 12635.2 | First engaged thread |
| WO-55103 | 2025-04-24 | CD-22 | C | 40 | thread, first engaged | PCF 10.9 22-061A | bolt end found in hub | Yes | Fatigue | CD-22C | 2022-11-09 | 12635.2 | First engaged thread |
| WO-55120 | 2025-05-01 | CD-58 | A | 14 | thread, first engaged | PCF 10.9 22-061C | broken, stub removed from nut side | Yes | Fatigue | CD-58A | 2023-02-27 | 11202.3 | First engaged thread |
| WO-55367 | 2025-05-26 | CD-45 | C | 16 | thread, first engaged | PCF 10.9 22-061B | bolt end found in hub | Yes | Fatigue | CD-45C | 2022-12-07 | 12939.9 | First engaged thread |
| WO-55424 | 2025-06-16 | CD-08 | B | 11 | thread, first engaged | PCF 10.9 22-061B | broken in thread, rusty stain on face | Yes | Fatigue | CD-08B | 2022-10-11 | 13484.8 | First engaged thread |
| WO-55424 | 2025-06-16 | CD-08 | B | 12 | thread, first engaged | PCF 10.9 22-061B | broken in thread, rusty stain on face | Yes | Fatigue | CD-08B | 2022-10-11 | 13484.8 | First engaged thread |
| WO-55482 | 2025-06-23 | CD-36 | A | 41 | thread, first engaged | - | found at semiannual | Yes | Fatigue | CD-36A | 2023-05-22 | 11559 | First engaged thread, head mark not recorded |
| WO-55485 | 2025-06-24 | CD-36 | A | 41 | thread | - | pos 41 broken, already pulled when we got there | No | - | - |   |   | Duplicate. Same bolt as WO-55482 the day before |
| WO-55522 | 2025-07-24 | CD-63 | C | 13 | thread, first engaged | PCF 10.9 22-061C | broken in thread, rusty stain on face | Yes | Fatigue | CD-63C | 2023-03-29 | 12083.4 | First engaged thread |
| WO-55560 | 2025-07-28 | CD-39 | B | 36 | thread, first engaged | HBW 10.9 HB-22-19 | broken in thread, rusty stain on face | Yes | Fatigue | CD-39B | 2023-01-24 | 14044 | First engaged thread |
| WO-55560 | 2025-07-28 | CD-39 | B | 37 | thread, first engaged | HBW 10.9 HB-22-19 | broken in thread, rusty stain on face | Yes | Fatigue | CD-39B | 2023-01-24 | 14044 | First engaged thread |
| WO-55576 | 2025-07-31 | CD-22 | C | 15 | thread, first engaged | PCF 10.9 22-061A | piece in spinner | Yes | Fatigue | CD-22C | 2022-11-09 | 14596.4 | First engaged thread. Position shown as replaced on 2024-10-03 (23-118D) but head mark is the original lot |
| WO-55591 | 2025-08-12 | CD-31 | B | 13 | thread, first engaged | PCF 10.9 22-061B | broken in thread, rusty stain on face | Yes | Fatigue | CD-31B old | 2023-01-03 | 14397.3 | First engaged thread |
| WO-55669 | 2025-08-12 | CD-50 | C | 11 | thread, first engaged | PCF 10.9 22-061C | found on tap test | Yes | Fatigue | CD-50C | 2023-06-21 | 11478.1 | First engaged thread |
| WO-55672 | 2025-08-14 | CD-50 | C | 11 | thread | PCF 10.9 22-061C | pos 11 - same one as day shift wrote up | No | - | - |   |   | Duplicate. Same bolt as WO-55669 |
| WO-55722 | 2025-08-25 | CD-31 | C | 12 | thread, first engaged | PCF 10.9 22-061C | found at semiannual | Yes | Fatigue | CD-31C | 2023-01-04 | 14605.8 | First engaged thread |
| WO-55786 | 2025-09-09 | CD-11 | B | 11 | thread, first engaged | PCF 10.9 22-061C | found at semiannual | Yes | Fatigue | CD-11B | 2023-01-31 | 14345.3 | First engaged thread |
| WO-55786 | 2025-09-09 | CD-11 | B | 12 | thread, first engaged | - | found at semiannual | Yes | Fatigue | CD-11B | 2023-01-31 | 14345.3 | First engaged thread, head mark not recorded |
| WO-55789 | 2025-09-17 | CD-06 | B | 51 | - | - | head mark painted over, no defect | No | - | - |   |   | Not a broken bolt, see note |
| WO-55822 | 2025-10-03 | CD-11 | B | 10 | thread | PCF 10.9 23-118C | new bolt, broken in thread | Yes | Hard batch | CD-11B | 2023-01-31 | 14681.1 | Furnace batch 23-118C, not examined by lab, assigned by head mark and short life |
| WO-55857 | 2025-10-06 | CD-19 | B | 12 | thread, first engaged | PCF 10.9 23-118B | bolt end found in hub | Yes | Fatigue | CD-19B | 2024-02-13 | 8829.95 | First engaged thread |
| WO-55913 | 2025-10-07 | CD-31 | B | 41 | thread, first engaged | PCF 10.9 22-061B | head loose, pulled by hand | Yes | Fatigue | CD-31B old | 2023-01-03 | 15175.7 | First engaged thread |
| WO-55931 | 2025-10-14 | CD-58 | A | 38 | thread, first engaged | PCF 10.9 22-061C | found on tap test | Yes | Fatigue | CD-58A | 2023-02-27 | 13926.5 | First engaged thread |
| WO-55931 | 2025-10-14 | CD-58 | A | 39 | thread, first engaged | PCF 10.9 22-061C | found on tap test | Yes | Fatigue | CD-58A | 2023-02-27 | 13926.5 | First engaged thread |
| WO-55934 | 2025-10-15 | CD-58 | A | 39 | thread | PCF 10.9 22-061C | reported again at handover | No | - | - |   |   | Duplicate. Same bolt as WO-55931 |
| WO-55993 | 2025-10-21 | CD-14 | A | 40 | thread, first engaged | HBW 10.9 HB-22-19 | found at semiannual | Yes | Fatigue | CD-14A | 2022-11-28 | 16207.4 | First engaged thread. Position shown as replaced on 2024-08-28 (HB-22-19); same lot, so new or original cannot be told |
| WO-56022 | 2025-10-23 | CD-22 | A | 42 | thread, first engaged | PCF 10.9 22-061B | head loose, pulled by hand | Yes | Fatigue | CD-22A | 2022-11-07 | 15758.2 | First engaged thread |
| WO-56212 | 2025-11-07 | CD-45 | A | 37 | thread, first engaged | PCF 10.9 22-061C | broken, stub removed from nut side | Yes | Fatigue | CD-45A | 2022-12-05 | 15620.3 | First engaged thread |
| WO-56248 | 2025-11-08 | CD-31 | B | 22 | under head | PCF 10.9 23-118C | head off, lying in hub, bright face | Yes | Hard batch | CD-31B | 2025-11-05 | 30.73 | Furnace batch 23-118C, not examined by lab, assigned by head mark and short life |
| WO-56323 | 2025-11-11 | CD-31 | B | 5 | under head | PCF 10.9 23-118C | head popped, bright face | Yes | Hard batch | CD-31B | 2025-11-05 | 61.46 | Furnace batch 23-118C, examined by lab, intergranular |
| WO-56323 | 2025-11-11 | CD-31 | B | 49 | thread | PCF 10.9 23-118C | new bolt, broken in thread | Yes | Hard batch | CD-31B | 2025-11-05 | 61.46 | Furnace batch 23-118C, not examined by lab, assigned by head mark and short life |
| WO-56341 | 2025-11-16 | CD-31 | B | 31 | under head | PCF 10.9 23-118C | head off, lying in hub, bright face | Yes | Hard batch | CD-31B | 2025-11-05 | 112.677 | Furnace batch 23-118C, not examined by lab, assigned by head mark and short life |
| WO-56411 | 2025-11-24 | CD-08 | A | 14 | thread, first engaged | PCF 10.9 22-061A | found on tap test | Yes | Fatigue | CD-08A | 2022-10-10 | 15743.5 | First engaged thread. Position shown as replaced on 2024-07-24 (23-118A) but head mark is the original lot |
| WO-56411 | 2025-11-24 | CD-08 | A | 15 | thread, first engaged | PCF 10.9 22-061A | found on tap test | Yes | Fatigue | CD-08A | 2022-10-10 | 15743.5 | First engaged thread |
| WO-56428 | 2025-11-24 | CD-31 | B | 27 | under head | PCF 10.9 23-118C | head popped, bright face | Yes | Hard batch | CD-31B | 2025-11-05 | 194.623 | Furnace batch 23-118C, examined by lab, intergranular |
| WO-56467 | 2025-12-09 | CD-27 | B | 15 | thread, first engaged | PCF 10.9 22-061C | piece in spinner | Yes | Fatigue | CD-27B | 2023-04-25 | 14067.5 | First engaged thread |
| WO-56535 | 2025-12-11 | CD-45 | C | 10 | thread, first engaged | PCF 10.9 22-061B | found at semiannual | Yes | Fatigue | CD-45C | 2022-12-07 | 15945.5 | First engaged thread |
| WO-56595 | 2025-12-11 | CD-55 | C | 14 | thread, first engaged | HBW 10.9 HB-22-19 | broken, stub removed from nut side | Yes | Fatigue | CD-55C | 2023-03-22 | 14976.4 | First engaged thread |

… (20 more rows in the original file)

**Sheet: 3 Hours**

| Operating hours on each bolt set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 118 sets: the 117 now fitted and the earlier CD-31B set. Sources: CD\_blade\_joint\_history.xlsx, SCADA file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Turbine | Installed | End of count | WI rev | Paste | Supplier | Crew | Tool | Lot | Charge | Hours on set | Fatigue breaks | Hard-batch breaks | Hours at first fatigue break |
| CD-02A | CD-02 | 2021-03-08 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-03 | HB-21-40 | - | 25089 | 0 | 0 | - |
| CD-02B | CD-02 | 2021-03-09 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-03 | HB-21-40 | - | 25075.9 | 0 | 0 | - |
| CD-02C | CD-02 | 2021-03-10 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-03 | HB-21-40 | - | 25062.7 | 0 | 0 | - |
| CD-03A | CD-03 | 2024-06-17 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 23-118 | A | 8578.04 | 0 | 0 | - |
| CD-03B | CD-03 | 2024-06-18 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 23-118 | B | 8557.66 | 0 | 0 | - |
| CD-03C | CD-03 | 2024-06-19 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 23-118 | D | 8537.28 | 0 | 0 | - |
| CD-04A | CD-04 | 2023-07-17 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 22-061 | B | 13430.5 | 0 | 0 | - |
| CD-04B | CD-04 | 2023-07-18 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 22-061 | C | 13413.2 | 0 | 0 | - |
| CD-04C | CD-04 | 2023-07-19 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-05 | 22-061 | A | 13396 | 0 | 0 | - |
| CD-06A | CD-06 | 2021-04-19 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 25114.5 | 0 | 0 | - |
| CD-06B | CD-06 | 2021-04-20 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 25102.7 | 0 | 0 | - |
| CD-06C | CD-06 | 2021-04-21 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 25090.9 | 0 | 0 | - |
| CD-08A | CD-08 | 2022-10-10 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | A | 16737.3 | 5 | 0 | 9019.19 |
| CD-08B | CD-08 | 2022-10-11 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | B | 16726.9 | 3 | 0 | 11162.2 |
| CD-08C | CD-08 | 2022-10-12 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | C | 16716.6 | 0 | 0 | - |
| CD-09A | CD-09 | 2021-05-31 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 23982.4 | 0 | 0 | - |
| CD-09B | CD-09 | 2021-06-01 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 23960.9 | 0 | 0 | - |
| CD-09C | CD-09 | 2021-06-02 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 23939.3 | 0 | 0 | - |
| CD-11A | CD-11 | 2023-01-30 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | B | 16081.9 | 0 | 0 | - |
| CD-11B | CD-11 | 2023-01-31 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | C | 16071.6 | 3 | 1 | 10541.1 |
| CD-11C | CD-11 | 2023-02-01 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | A | 16060 | 0 | 0 | - |
| CD-12A | CD-12 | 2022-04-18 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | A | 20691.8 | 0 | 0 | - |
| CD-12B | CD-12 | 2022-04-19 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | B | 20674.1 | 0 | 0 | - |
| CD-12C | CD-12 | 2022-04-20 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | A | 20656.4 | 0 | 0 | - |
| CD-14A | CD-14 | 2022-11-28 | 2026-02-28 | D | N-1400 | Halvorsen | Westpass Tower Services | TW-05 | HB-22-19 | - | 17505.9 | 4 | 0 | 10037.2 |
| CD-14B | CD-14 | 2022-11-29 | 2026-02-28 | D | N-1400 | Halvorsen | Westpass Tower Services | TW-05 | HB-22-19 | - | 17494 | 0 | 0 | - |
| CD-14C | CD-14 | 2022-11-30 | 2026-02-28 | D | N-1400 | Halvorsen | Westpass Tower Services | TW-05 | HB-22-19 | - | 17482.2 | 0 | 0 | - |
| CD-17A | CD-17 | 2021-07-09 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-05 | HB-21-40 | - | 24491.3 | 0 | 0 | - |
| CD-17B | CD-17 | 2021-07-12 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-05 | HB-21-40 | - | 24433.8 | 0 | 0 | - |
| CD-17C | CD-17 | 2021-07-12 | 2026-02-28 | C | M-70 | Halvorsen | Westpass Tower Services | TW-05 | HB-21-40 | - | 24433.8 | 0 | 0 | - |
| CD-19A | CD-19 | 2024-02-12 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 23-118 | A | 10407.8 | 0 | 0 | - |
| CD-19B | CD-19 | 2024-02-13 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 23-118 | B | 10396.1 | 2 | 0 | 8829.95 |
| CD-19C | CD-19 | 2024-02-14 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 23-118 | D | 10384.4 | 0 | 0 | - |
| CD-21A | CD-21 | 2021-08-19 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 22664.5 | 0 | 0 | - |
| CD-21B | CD-21 | 2021-08-20 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 22648.4 | 0 | 0 | - |
| CD-21C | CD-21 | 2021-08-23 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-03 | HB-21-40 | - | 22600.1 | 0 | 0 | - |
| CD-22A | CD-22 | 2022-11-07 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | B | 17090.5 | 1 | 0 | 15758.2 |
| CD-22B | CD-22 | 2022-11-08 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | C | 17080 | 0 | 0 | - |
| CD-22C | CD-22 | 2022-11-09 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | A | 17069.6 | 4 | 0 | 10119.1 |
| CD-24A | CD-24 | 2022-05-23 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-07 | 22-061 | B | 19214 | 0 | 0 | - |
| CD-24B | CD-24 | 2022-05-24 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-07 | 22-061 | A | 19195.3 | 0 | 0 | - |
| CD-24C | CD-24 | 2022-05-25 | 2026-02-28 | C | M-70 | Pacific Crest | Westpass Tower Services | TW-07 | 22-061 | B | 19176.5 | 0 | 0 | - |
| CD-25A | CD-25 | 2024-09-09 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-07 | 23-118 | B | 6677.34 | 0 | 0 | - |
| CD-25B | CD-25 | 2024-09-10 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-07 | 23-118 | D | 6664.77 | 0 | 0 | - |
| CD-25C | CD-25 | 2024-09-11 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-07 | 23-118 | A | 6652.19 | 0 | 0 | - |
| CD-27A | CD-27 | 2023-04-24 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | B | 14732.3 | 0 | 0 | - |
| CD-27B | CD-27 | 2023-04-25 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | C | 14713.2 | 1 | 0 | 14067.5 |
| CD-27C | CD-27 | 2023-04-26 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-05 | 22-061 | A | 14694.1 | 0 | 0 | - |
| CD-29A | CD-29 | 2021-09-30 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 22798.4 | 0 | 0 | - |
| CD-29B | CD-29 | 2021-10-01 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 22787.1 | 0 | 0 | - |
| CD-29C | CD-29 | 2021-10-04 | 2026-02-28 | C | M-70 | Halvorsen | CD site crew | TW-05 | HB-21-40 | - | 22753.3 | 0 | 0 | - |
| CD-31A | CD-31 | 2023-01-02 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | A | 16714 | 0 | 0 | - |
| CD-31B | CD-31 | 2025-11-05 | 2026-02-28 | C | M-70 | Pacific Crest | CD site crew | TW-05 | 23-118 | C+D | 1236.88 | 0 | 5 | - |
| CD-31C | CD-31 | 2023-01-04 | 2026-02-28 | D | N-1400 | Pacific Crest | Westpass Tower Services | TW-03 | 22-061 | C | 16691.4 | 2 | 0 | 12263.4 |
| CD-33A | CD-33 | 2024-11-18 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-03 | 23-118 | D | 6352.82 | 0 | 0 | - |
| CD-33B | CD-33 | 2024-11-19 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-03 | 23-118 | A | 6342.44 | 0 | 0 | - |
| CD-33C | CD-33 | 2024-11-20 | 2026-02-28 | D | N-1400 | Pacific Crest | CD site crew | TW-03 | 23-118 | B | 6332.07 | 0 | 0 | - |

… (61 more rows in the original file)

**Sheet: 4 Comparison**

| Who breaks and who does not |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts of bolt sets with at least one fatigue break, from tab 3. Fatigue breaks only: the hard batch is a separate cause. |   |   |   |   |   |   |
| By paste |   |   |   |   |   |   |
| Group | Bolt sets | Sets with fatigue breaks | Share | Lowest hours on set | Highest hours on set | Reading |
| M-70 (WI rev B/C) | 46 | 0 | 0 | 1236.88 | 25114.5 | 46 sets including the trial set. None has a fatigue break |
| N-1400 (WI rev D) | 72 | 21 | 0.2917 | 4142.51 | 17505.9 | 72 sets including the earlier CD-31B set |
| By paste and supplier |   |   |   |   |   |   |
| Group | Bolt sets | Sets with fatigue breaks | Share | Lowest hours on set | Highest hours on set | Reading |
| M-70, Halvorsen | 30 | 0 | 0 | 20728.9 | 25114.5 |   |
| M-70, Pacific Crest lot 22-061 | 15 | 0 | 0 | 17128.4 | 20691.8 | Same lot as below, different paste |
| N-1400, Halvorsen | 12 | 4 | 0.3333 | 13425 | 17505.9 | The other supplier breaks too |
| N-1400, Pacific Crest lot 22-061 | 36 | 14 | 0.3889 | 12483.4 | 17090.5 |   |
| N-1400, Pacific Crest lot 23-118 | 24 | 3 | 0.125 | 4142.51 | 10407.8 | Younger sets |
| By crew |   |   |   |   |   |   |
| Group | Bolt sets | Sets with fatigue breaks | Share | Lowest hours on set | Highest hours on set | Reading |
| N-1400, CD site crew | 27 | 6 | 0.2222 | 4142.51 | 16816.4 | Both crews, in both groups |
| N-1400, Westpass | 45 | 15 | 0.3333 | 5523.73 | 17505.9 |   |
| M-70, CD site crew | 19 | 0 | 0 | 1236.88 | 25114.5 |   |
| M-70, Westpass | 27 | 0 | 0 | 17128.4 | 25089 |   |
| By torque tool |   |   |   |   |   |   |
| Group | Bolt sets | Sets with fatigue breaks | Share | Lowest hours on set | Highest hours on set | Reading |
| N-1400, TW-03 | 18 | 7 | 0.3889 | 6332.07 | 16737.3 | All three tools |
| N-1400, TW-05 | 27 | 7 | 0.2593 | 5523.73 | 17505.9 | All three tools |
| N-1400, TW-07 | 27 | 7 | 0.2593 | 4142.51 | 16816.4 | All three tools |
| M-70, TW-03 | 24 | 0 | 0 | 17456 | 25089 |   |
| M-70, TW-05 | 16 | 0 | 0 | 1236.88 | 25114.5 |   |
| M-70, TW-07 | 6 | 0 | 0 | 17128.4 | 19214 |   |
| By furnace charge, lot 22-061 with N-1400 |   |   |   |   |   |   |
| Group | Bolt sets | Sets with fatigue breaks | Share | Lowest hours on set | Highest hours on set | Reading |
| Charge A | 12 | 2 | 0.1667 | 12499.3 | 17069.6 |   |
| Charge B | 12 | 4 | 0.3333 | 12483.4 | 17090.5 | Includes the earlier CD-31B set |
| Charge C | 12 | 8 | 0.6667 | 12515.1 | 17080 | Higher than A and B. Never used with M-70, never sampled by the lab. Certificate 36.3 HRC is normal. Settled by hardness on five removed bolts |
| Could it be chance? |   |   |   |   |   |   |
| Original sets only (45 Rev C, 72 Rev D): probability of 0 and 21 by luck | 0 |   |   |   |   |   |
| Charge C against A+B within 22-061, N-1400 (Fisher exact, two-sided, computed outside Excel) | 0.029 |   |   |   |   |   |
| Joints on one turbine share their hours, so these probabilities are a guide only. The stronger evidence is the direct load measurement on tab 5. |   |   |   |   |   |   |
| Torque tool calibration as found at 2,450 N·m |   |   |   |   |   |   |
| Tool | Rated max, N·m | Aug 2025 error, % | Aug 2023 error, % |   |   |   |
| TW-03 | 3300 | -1.2 | 0.9 |   |   |   |
| TW-05 | 3300 | 0.7 | -1.6 |   |   |   |
| TW-07 | 3300 | -2.1 | -0.8 |   |   |   |
| Largest error 2.1%. It cannot explain a 30% loss of bolt load. None of the three tools can reach 3,450 N·m. Source: CD\_blade\_joint\_history.xlsx, Torque tools. |   |   |   |   |   |   |

**Sheet: 5 Loads**

| Bolt load: February audit and lab torque tests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sources: CD\_bolt\_load\_measurements.xlsx (144 readings) and TBM-26-0147\_raw\_data.xlsx, Torque-tension (32 tests). |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | Paste | Readings | Mean, kN | Lowest, kN | Highest, kN | Below 470 kN (Norvane residual min.) | Hours on set | Date | Joint | Pos. | Elongation, µm | Load, kN |
| CD-06B | M-70 | 18 | 529.056 | 501 | 558 | 0 | 25102.7 | 2026-02-09 | CD-06B | 1 | 769 | 511 |
| CD-38A | M-70 | 18 | 518.056 | 490 | 550 | 0 | 19126 | 2026-02-09 | CD-06B | 4 | 800 | 532 |
| CD-52C | M-70 | 18 | 527 | 483 | 563 | 0 | 20728.9 | 2026-02-09 | CD-06B | 7 | 755 | 502 |
| CD-31B (trial set) | M-70 | 18 | 523.056 | 481 | 554 | 0 | 1236.88 | 2026-02-09 | CD-06B | 10 | 827 | 550 |
| CD-27A | N-1400 | 18 | 370.833 | 294 | 427 | 18 | 14732.3 | 2026-02-09 | CD-06B | 13 | 786 | 522 |
| CD-33C | N-1400 | 18 | 379.111 | 325 | 426 | 18 | 6332.07 | 2026-02-09 | CD-06B | 16 | 810 | 538 |
| CD-50A | N-1400 | 18 | 356.056 | 300 | 440 | 18 | 13701.1 | 2026-02-09 | CD-06B | 19 | 790 | 525 |
| CD-66B | N-1400 | 18 | 366 | 305 | 406 | 18 | 13444.6 | 2026-02-09 | CD-06B | 22 | 790 | 525 |
| M-70, four joints |   | 72 | 524.292 | 481 | 563 | 0 |   | 2026-02-09 | CD-06B | 25 | 808 | 537 |
| N-1400, four joints |   | 72 | 368 | 294 | 440 | 72 |   | 2026-02-09 | CD-06B | 28 | 804 | 535 |
| All readings (mean in the source file) |   | 144 | 446.146 |   |   |   |   | 2026-02-09 | CD-06B | 31 | 832 | 553 |
| Loss of load, N-1400 against M-70 |   |   | 0.2981 |   |   |   |   | 2026-02-09 | CD-06B | 34 | 821 | 546 |
| The overall mean of 446 kN in the source file describes no real joint: it averages two groups that do not overlap. |   |   |   |   |   |   |   | 2026-02-09 | CD-06B | 37 | 761 | 506 |
| For the audit, nuts were released and "tightened again to the WI". The current WI names N-1400. The 18 audited bolts in each of CD-06B, CD-38A and CD-52C may therefore now be loose. The file does not say which paste was used. Their lengths at zero load are on file, so length can be re-measured … |   |   |   |   |   |   |   | 2026-02-09 | CD-06B | 40 | 791 | 526 |
|   |   |   |   |   |   |   |   | 2026-02-09 | CD-06B | 43 | 840 | 558 |
| Lab torque-tension tests |   |   |   |   |   |   |   | 2026-02-09 | CD-06B | 46 | 754 | 501 |
| Test | Paste | First or repeat | Torque, N·m | Load, kN | Load scaled to 3,450 N·m | Inside 510-640 at 2,450? | Inside 510-640 at 3,450? | 2026-02-09 | CD-06B | 49 | 833 | 554 |
| TT-01 | M-70 | first | 2450 | 580 | 816.735 | yes | no | 2026-02-09 | CD-06B | 52 | 755 | 502 |
| TT-02 | M-70 | first | 2450 | 573 | 806.878 | yes | no | 2026-02-09 | CD-27A | 1 | 533 | 354 |
| TT-03 | M-70 | first | 2450 | 603 | 849.122 | yes | no | 2026-02-09 | CD-27A | 4 | 631 | 419 |
| TT-04 | M-70 | first | 2450 | 607 | 854.755 | yes | no | 2026-02-09 | CD-27A | 7 | 574 | 381 |
| TT-05 | M-70 | first | 2450 | 614 | 864.612 | yes | no | 2026-02-09 | CD-27A | 10 | 500 | 332 |
| TT-06 | M-70 | first | 2450 | 588 | 828 | yes | no | 2026-02-09 | CD-27A | 13 | 546 | 363 |
| TT-07 | M-70 | first | 2450 | 583 | 820.959 | yes | no | 2026-02-09 | CD-27A | 16 | 542 | 360 |
| TT-08 | M-70 | first | 2450 | 537 | 756.184 | yes | no | 2026-02-09 | CD-27A | 19 | 596 | 396 |
| TT-09 | M-70 | first | 2450 | 548 | 771.673 | yes | no | 2026-02-09 | CD-27A | 22 | 643 | 427 |
| TT-10 | M-70 | first | 2450 | 578 | 813.918 | yes | no | 2026-02-09 | CD-27A | 25 | 443 | 294 |
| TT-11 | M-70 | first | 2450 | 572 | 805.469 | yes | no | 2026-02-09 | CD-27A | 28 | 563 | 374 |
| TT-12 | M-70 | first | 2450 | 548 | 771.673 | yes | no | 2026-02-09 | CD-27A | 31 | 524 | 348 |
| TT-13 | N-1400 | first | 2450 | 431 | 606.918 | no | yes | 2026-02-09 | CD-27A | 34 | 618 | 411 |
| TT-14 | N-1400 | first | 2450 | 405 | 570.306 | no | yes | 2026-02-09 | CD-27A | 37 | 506 | 336 |
| TT-15 | N-1400 | first | 2450 | 404 | 568.898 | no | yes | 2026-02-09 | CD-27A | 40 | 592 | 393 |
| TT-16 | N-1400 | first | 2450 | 377 | 530.878 | no | yes | 2026-02-09 | CD-27A | 43 | 551 | 366 |
| TT-17 | N-1400 | first | 2450 | 404 | 568.898 | no | yes | 2026-02-09 | CD-27A | 46 | 584 | 388 |
| TT-18 | N-1400 | first | 2450 | 516 | 726.612 | yes | no | 2026-02-09 | CD-27A | 49 | 535 | 356 |
| TT-19 | N-1400 | first | 2450 | 374 | 526.653 | no | yes | 2026-02-09 | CD-27A | 52 | 568 | 377 |
| TT-20 | N-1400 | first | 2450 | 392 | 552 | no | yes | 2026-02-10 | CD-31B | 1 | 776 | 516 |
| TT-21 | N-1400 | first | 2450 | 404 | 568.898 | no | yes | 2026-02-10 | CD-31B | 4 | 797 | 530 |
| TT-22 | N-1400 | first | 2450 | 426 | 599.878 | no | yes | 2026-02-10 | CD-31B | 7 | 780 | 518 |
| TT-23 | N-1400 | first | 2450 | 359 | 505.531 | no | no | 2026-02-10 | CD-31B | 10 | 767 | 510 |
| TT-24 | N-1400 | first | 2450 | 406 | 571.714 | no | yes | 2026-02-10 | CD-31B | 13 | 724 | 481 |
| TT-25 | N-1400 | repeat | 2450 | 305 | 429.49 | no | no | 2026-02-10 | CD-31B | 16 | 800 | 532 |
| TT-26 | N-1400 | repeat | 2450 | 360 | 506.939 | no | no | 2026-02-10 | CD-31B | 19 | 762 | 506 |
| TT-27 | N-1400 | repeat | 2450 | 363 | 511.163 | no | yes | 2026-02-10 | CD-31B | 22 | 755 | 502 |
| TT-28 | N-1400 | repeat | 2450 | 426 | 599.878 | no | yes | 2026-02-10 | CD-31B | 25 | 807 | 536 |
| TT-29 | N-1400 | repeat | 2450 | 357 | 502.714 | no | no | 2026-02-10 | CD-31B | 28 | 833 | 554 |
| TT-30 | N-1400 | repeat | 2450 | 355 | 499.898 | no | no | 2026-02-10 | CD-31B | 31 | 772 | 513 |
| TT-31 | N-1400 | repeat | 2450 | 363 | 511.163 | no | yes | 2026-02-10 | CD-31B | 34 | 805 | 535 |
| TT-32 | N-1400 | repeat | 2450 | 356 | 501.306 | no | no | 2026-02-10 | CD-31B | 37 | 826 | 549 |
|   |   |   |   |   |   |   |   | 2026-02-10 | CD-31B | 40 | 777 | 516 |
| Summary | Tests | Mean load, kN | Lowest | Highest | Mean at 3,450 | Inside limits at 2,450 | Inside limits at 3,450 | 2026-02-10 | CD-31B | 43 | 813 | 541 |
| M-70, first tightening | 12 | 577.583 | 537 | 614 | 813.332 | 12 | 0 | 2026-02-10 | CD-31B | 46 | 794 | 528 |
| N-1400, first tightening | 12 | 408.167 | 359 | 516 | 574.765 | 1 | 10 | 2026-02-10 | CD-31B | 49 | 771 | 513 |
| N-1400, tightened again | 8 | 360.625 | 305 | 426 | 507.819 | 0 | 3 | 2026-02-10 | CD-31B | 52 | 805 | 535 |
|   |   |   |   |   |   |   |   | 2026-02-10 | CD-33C | 1 | 500 | 332 |
| Loss of load, N-1400 against M-70, first tightening |   |   | 0.2933 |   |   |   |   | 2026-02-10 | CD-33C | 4 | 559 | 372 |
| Field load as share of lab load, M-70 |   |   | 0.9077 |   |   |   |   | 2026-02-10 | CD-33C | 7 | 569 | 378 |

… (87 more rows in the original file)

**Sheet: 6 Fatigue**

| Fatigue life against bolt load |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: CD\_bolt\_load\_measurements.xlsx, CD-17A strain survey. Life curve: Eurocode 3 (EN 1993-1-9), detail category 50 for bolts in tension, with size reduction for M36. |   |   |   |   |   |   |   |
| Detail category, MPa at 2 million cycles | 50 |   |   |   |   |   |   |
| Size factor (30/36)^0.25 | 0.9554 |   |   |   |   |   |   |
| Reference strength, MPa | 47.7721 |   |   |   |   |   |   |
| Constant-amplitude limit at 5 million, MPa | 35.1988 |   |   |   |   |   |   |
| Cut-off: ranges below this do no damage, MPa | 19.334 |   |   |   |   |   |   |
| Wind bin, m/s | Hours per year | Rotor rpm | Cycles per year | Range at 575 kN, MPa | Range at 500 kN, MPa | Range at 440 kN, MPa | Range at 375 kN, MPa |
| 4-6 | 900 | 11.8 | 637200 | 4 | 5 | 7 | 10 |
| 6-8 | 1010 | 13.6 | 824160 | 5 | 7 | 11 | 18 |
| 8-10 | 960 | 14.6 | 840960 | 7 | 10 | 17 | 28 |
| 10-12 | 860 | 15.1 | 779160 | 9 | 13 | 23 | 40 |
| 12-14 | 660 | 15.2 | 601920 | 10 | 15 | 28 | 48 |
| 14-18 | 620 | 15.2 | 565440 | 11 | 17 | 31 | 53 |
| 18-25 | 280 | 15.2 | 255360 | 12 | 18 | 32 | 56 |
| Year | 5290 | 14.1909 | 4504200 |   |   |   |   |
| Damage per year (1.0 = life used) |   |   |   | 575 kN | 500 kN | 440 kN | 375 kN |
| 4-6 |   |   |   | 0 | 0 | 0 | 0 |
| 6-8 |   |   |   | 0 | 0 | 0 | 0 |
| 8-10 |   |   |   | 0 | 0 | 0 | 0.0536 |
| 10-12 |   |   |   | 0 | 0 | 0.0186 | 0.2287 |
| 12-14 |   |   |   | 0 | 0 | 0.0383 | 0.3053 |
| 14-18 |   |   |   | 0 | 0 | 0.0599 | 0.3861 |
| 18-25 |   |   |   | 0 | 0 | 0.0317 | 0.2057 |
| Total per year |   |   |   | 0 | 0 | 0.1485 | 1.1793 |
| Design life, operating hours |   |   |   | no limit | no limit | 35611.4 | 4485.77 |
| Damage done below 10 m/s, share |   |   |   | - | - | 0 | 0.0454 |
| Operating hours above 10 m/s, share | 0.4575 |   |   |   |   |   |   |
| Reading: at 500 kN and above the stress swing never reaches the damage threshold, so a properly tightened bolt has no fatigue limit. At 375 kN, the load the N-1400 joints carry, the design life is about 4,500 h. The design curve is set so that about 98 of 100 pass it, so first breaks at about twice … |   |   |   |   |   |   |   |
| Below 10 m/s only about 5% of the damage is done. That is why the 10 m/s limit is an effective holding measure. It slows new cracks. It does not repair old ones. |   |   |   |   |   |   |   |

**Sheet: 7 Crack growth**

| From detectable crack to broken bolt |   |   |   |   |
|---|---|---|---|---|
| Source: TBM-26-0147\_raw\_data.xlsx, Striations. One striation per rotor turn (strain survey: one cycle per revolution). |   |   |   |   |
| Crack depth, mm | S1 spacing, µm | S1 turns in this step | S3 spacing, µm | S3 turns in this step |
| 4 | 0.023 |   | 0.029 |   |
| 5 | 0.039 | 34559.6 | 0.044 | 28605 |
| 6 | 0.056 | 21749.1 | 0.06 | 19697 |
| 8 | 0.09 | 28968.3 | 0.105 | 26190.5 |
| 10 | 0.144 | 18055.6 | 0.136 | 16876.8 |
| 12 | 0.197 | 12020.6 | 0.209 | 12137.6 |
| 14 | 0.289 | 8536.35 | 0.27 | 8488.39 |
| 16 | 0.345 | 6358.76 | 0.326 | 6771.19 |
| Turns, 4 mm to 16 mm |   | 130248 |   | 118766 |
| Average rotor speed, rpm | 14.1909 |   |   |   |
| Operating hours, 4 mm to 16 mm |   | 152.971 |   | 139.486 |
| If only winds above 10 m/s drive the crack, h |   | 334.388 |   | 304.91 |
| Fleet hours, March to August | 3214.15 |   |   |   |
| Six months divided by S1 growth time |   | 21.0115 |   |   |
| Calendar days for S1 at June hours |   | 7.4815 |   |   |
| Calendar days for S1 at November hours |   | 15.0385 |   |   |
| Phased array inspection finds cracks of 4 mm or more (Norvane SB-PB-017, section 4). A crack that just escapes one inspection breaks the bolt in one to four weeks. An inspection every six months cannot catch it, whatever it is set to find. |   |   |   |   |
| The lab could not count below 4 mm. The crack covers 58% of the section at final break, about 17 to 18 mm deep, so stopping the count at 16 mm loses only a few hours. |   |   |   |   |

**Sheet: 8 Forecast**

| How many more joints will break, and what stops and limits cost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Weibull life of N-1400 sets to first fatigue break, fitted to 72 sets (21 broken, 51 still whole). |   |   |   |   |   |   |   |
| Shape (fitted) | 4.057 | Scale, h (fitted) | 17781 |   |   |   |   |
| Month | Fleet mean operating hours, 2021-25 | Cumulative from 1 March |   |   |   |   |   |
| Start, 1 March | 0 | 0 |   |   |   |   |   |
| Mar | 421.944 | 421.944 |   | Before bolts arrive / end of August | 2026-05-25 | 2026-09-01 |   |
| Apr | 538.48 | 960.424 |   |   |   |   |   |
| May | 597.998 | 1558.42 |   |   |   |   |   |
| Jun | 613.396 | 2171.82 |   |   |   |   |   |
| Jul | 549.829 | 2721.65 |   |   |   |   |   |
| Aug | 492.505 | 3214.15 |   |   |   |   |   |
| Sep | 394.604 | 3608.75 |   |   |   |   |   |
| Oct | 335.556 | 3944.31 |   |   |   |   |   |
| Nov | 305.159 | 4249.47 |   |   |   |   |   |
| Dec | 308.185 | 4557.65 |   |   |   |   |   |
| A. Chance of a first break, joint by joint (51 whole N-1400 sets) |   |   |   |   |   |   |   |
| Joint | Hours at 28 Feb | Replaced, one crew | Replaced, two crews | To 25 May | To 31 Aug, one crew | To 31 Aug, two crews | To 31 Aug, nothing replaced |
| CD-14B | 17494 | 2026-06-12 | 2026-06-05 | 0.2951 | 0.3635 | 0.3367 | 0.6013 |
| CD-14C | 17482.2 | 2026-06-19 | 2026-06-05 | 0.2946 | 0.3893 | 0.3361 | 0.6006 |
| CD-22B | 17080 | 2026-06-19 | 2026-06-05 | 0.2781 | 0.3694 | 0.318 | 0.577 |
| CD-45B | 16806.2 | 2026-06-26 | 2026-06-12 | 0.2672 | 0.3805 | 0.3311 | 0.5607 |
| CD-39A | 16781 | 2026-06-26 | 2026-06-12 | 0.2662 | 0.3792 | 0.33 | 0.5592 |
| CD-08C | 16716.6 | 2026-07-03 | 2026-06-12 | 0.2636 | 0.3989 | 0.327 | 0.5553 |
| CD-31A | 16714 | 2026-07-03 | 2026-06-12 | 0.2635 | 0.3988 | 0.3269 | 0.5552 |
| CD-11A | 16081.9 | 2026-07-10 | 2026-06-19 | 0.2391 | 0.3855 | 0.3213 | 0.5172 |
| CD-11C | 16060 | 2026-07-10 | 2026-06-19 | 0.2383 | 0.3844 | 0.3203 | 0.5158 |
| CD-55A | 15920 | 2026-07-17 | 2026-06-19 | 0.233 | 0.396 | 0.3137 | 0.5074 |
| CD-55B | 15907 | 2026-07-17 | 2026-06-19 | 0.2325 | 0.3953 | 0.3131 | 0.5066 |
| CD-58B | 15346.1 | 2026-07-24 | 2026-06-26 | 0.212 | 0.3832 | 0.3086 | 0.4726 |
| CD-58C | 15333 | 2026-07-24 | 2026-06-26 | 0.2116 | 0.3825 | 0.308 | 0.4718 |
| CD-36B | 14831.7 | 2026-07-31 | 2026-06-26 | 0.1941 | 0.3725 | 0.2845 | 0.4416 |
| CD-36C | 14810.5 | 2026-07-31 | 2026-06-26 | 0.1933 | 0.3714 | 0.2836 | 0.4403 |
| CD-27A | 14732.3 | 2026-08-07 | 2026-07-03 | 0.1907 | 0.3824 | 0.299 | 0.4356 |
| CD-27C | 14694.1 | 2026-08-07 | 2026-07-03 | 0.1894 | 0.3803 | 0.2972 | 0.4333 |
| CD-63A | 14691.2 | 2026-08-14 | 2026-07-03 | 0.1893 | 0.3951 | 0.297 | 0.4332 |
| CD-63B | 14677.1 | 2026-08-14 | 2026-07-03 | 0.1888 | 0.3943 | 0.2963 | 0.4323 |
| CD-50A | 13701.1 | 2026-08-21 | 2026-07-10 | 0.1575 | 0.3532 | 0.2664 | 0.3746 |
| CD-50B | 13681.8 | 2026-08-21 | 2026-07-10 | 0.1569 | 0.3521 | 0.2655 | 0.3735 |
| CD-66A | 13464.2 | 2026-08-28 | 2026-07-10 | 0.1503 | 0.3533 | 0.2555 | 0.3609 |
| CD-66B | 13444.6 | 2026-08-28 | 2026-07-10 | 0.1497 | 0.3521 | 0.2546 | 0.3598 |
| CD-66C | 13425 | 2026-09-04 | 2026-07-17 | 0.1491 | 0.3586 | 0.2683 | 0.3586 |
| CD-04A | 13430.5 | 2026-09-04 | 2026-07-17 | 0.1493 | 0.3589 | 0.2686 | 0.3589 |
| CD-04B | 13413.2 | 2026-09-11 | 2026-07-17 | 0.1488 | 0.3579 | 0.2677 | 0.3579 |
| CD-04C | 13396 | 2026-09-11 | 2026-07-17 | 0.1483 | 0.357 | 0.2669 | 0.357 |
| CD-69A | 12515.1 | 2026-09-18 | 2026-07-24 | 0.1235 | 0.3076 | 0.2397 | 0.3076 |
| CD-69B | 12499.3 | 2026-09-18 | 2026-07-24 | 0.1231 | 0.3067 | 0.2389 | 0.3067 |
| CD-69C | 12483.4 | 2026-09-25 | 2026-07-24 | 0.1227 | 0.3058 | 0.2382 | 0.3058 |
| CD-19A | 10407.8 | 2026-09-25 | 2026-07-24 | 0.0747 | 0.2018 | 0.1527 | 0.2018 |
| CD-19C | 10384.4 | 2026-10-02 | 2026-07-31 | 0.0743 | 0.2008 | 0.1611 | 0.2008 |
| CD-71A | 9998.21 | 2026-10-02 | 2026-07-31 | 0.0669 | 0.1837 | 0.1468 | 0.1837 |
| CD-71B | 9983.58 | 2026-10-09 | 2026-07-31 | 0.0667 | 0.1831 | 0.1463 | 0.1831 |
| CD-42B | 9939.82 | 2026-10-09 | 2026-07-31 | 0.0659 | 0.1812 | 0.1447 | 0.1812 |
| CD-42C | 9926.19 | 2026-10-16 | 2026-08-07 | 0.0656 | 0.1806 | 0.152 | 0.1806 |
| CD-03A | 8578.04 | 2026-10-16 | 2026-08-07 | 0.0439 | 0.128 | 0.1064 | 0.128 |
| CD-03B | 8557.66 | 2026-10-23 | 2026-08-07 | 0.0436 | 0.1273 | 0.1058 | 0.1273 |
| CD-03C | 8537.28 | 2026-10-23 | 2026-08-07 | 0.0433 | 0.1266 | 0.1052 | 0.1266 |
| CD-25A | 6677.34 | 2026-10-30 | 2026-08-14 | 0.0221 | 0.0712 | 0.0614 | 0.0712 |
| CD-25B | 6664.77 | 2026-10-30 | 2026-08-14 | 0.022 | 0.0708 | 0.0612 | 0.0708 |
| CD-25C | 6652.19 | 2026-11-06 | 2026-08-14 | 0.0219 | 0.0705 | 0.0609 | 0.0705 |
| CD-33A | 6352.82 | 2026-11-06 | 2026-08-14 | 0.0193 | 0.0634 | 0.0546 | 0.0634 |

… (72 more rows in the original file)

**Sheet: 9 Bolts**

| Bolts and paste: what we have and what it covers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: M36\_bolt\_stores\_2026-03-06.xlsx. |   |   |   |   |   |   |
| Lot / charge | Received | Issued | Receipts less issues | On hand | Usable | Verdict |
| HB-22-19 | 854 | 694 | 160 | 160 | 160 | Use. Halvorsen, same lot runs in 12 joints; breaks there are due to the paste |
| 23-118A | 665 | 469 | 196 | 196 | 196 | Use. 36.4 HRC on certificate, temper 544 to 546 °C |
| 23-118B | 779 | 468 | 311 | 311 | 311 | Use. 36.8 HRC on certificate, temper 543 to 547 °C |
| 23-118D | 750 | 492 | 258 | 258 | 258 | Use. 36.2 HRC on certificate, 36.3 HRC measured by the lab (S6) |
| 23-118C | 640 | 89 | 551 | 551 | 0 | Quarantine. Tempered at about 450 °C, 42 HRC. Claim evidence |
| PCF, lot not recorded |   |   | - | 47 | 0 | Quarantine. All receipts are fully accounted for by the lots above, so these 47 were issued once already. They may have been tightened |
| Cleaned returns, mixed lots |   |   | - | 88 | 0 | Scrap. Norvane 3.2: a bolt tightened to full torque and removed shall not be used again. May also include up to 3 hard 23-118C bolts pulled from CD-11B |
| Total |   |   |   | 1611 | 925 | Other lots received and fully issued: HB-21-40 1,620; 22-061A 1,080; 22-061B 1,026; 22-061C 648 |
| Full sets of 54 |   |   |   | 29.8333 | 17.1296 | 17 full sets and 7 bolts over |
| Allocation to 10 April |   |   |   |   |   |   |
| Use | Sets | Bolts each | Bolts |   |   | Reason |
| Joints with two or more broken bolts | 14 | 54 | 756 |   |   | Norvane: the turbine may not run until the full set is replaced |
| CD-22A and CD-39C, one broken bolt each | 2 | 54 | 108 |   |   | On turbines already stopped. Replacing them frees both turbines from the 10 m/s limit |
| Hard bolts out of CD-27B, CD-42A, CD-71C | 3 | 5 | 15 |   |   | Removes the last hard bolts from service |
| Held in reserve |   |   | 46 |   |   | 9 breaks at 5 bolts each before new bolts arrive. Forecast: about 7 (3 to 12) |
| A 17th full set is possible but would leave 7 bolts: enough for one new break before 25 May, and too few to remove the hard bolts from the two single-break joints left over. I hold the bolts instead. |   |   |   |   |   |   |
| Set make-up: HB-22-19 2 sets; 23-118A 3 sets; 23-118B 5 sets; 23-118D 4 sets; 23-118 A/B/D mixed 2 sets. Reserve is 46 HB-22-19. Record lot and position for every bolt. |   |   |   |   |   |   |
| Bolts needed after 10 April |   |   |   |   |   |   |
| N-1400 joints still to replace | 56 | sets |   |   |   |   |
| Bolts for them | 3024 |   |   |   |   |   |
| PO-76840, promised 18 May | 1620 | 30 sets, if accepted |   |   |   |   |
| Short | 1404 | 26 sets |   |   |   |   |
| Audited bolts in CD-06B, CD-38A, CD-52C | 54 | only if the re-measurement finds them loose |   |   |   |   |
| New breaks and spares | 162 |   |   |   |   |   |
| New order | 1620 | round figure, same size as PO-76840 |   |   |   |   |
| M-70 paste |   |   |   |   |   |   |
| On hand, kg | 14 |   |   |   |   | Restricted, no reorder (Consumables tab) |
| Sets to 10 April | 16 |   |   |   |   | plus 15 single bolts |
| Paste available per set, kg | 0.8601 |   |   |   |   | I expect a set to use less than half a kilogram. The folder has no figure. Weigh the first tub after the first joint |
| Sets after 10 April | 56 |   |   |   |   | Reorder now. Needed by 18 May |

**Sheet: 10 Plan**

| Crew plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Crew facts from the 6 March proposal: two crews, 20 working days, 12 calm; a full set is one crew-day; single bolts in a joint half a crew-day; then one crew, two joints a week. |   |   |   |   |   |   |   |
| Full sets to 10 April |   |   |   | 16 |   | N-1400 sets left after 10 April | 56 |
| Crew-days used |   |   |   | 20.5 |   | Crew-days available | 24 |
| Spare for weather |   |   |   | 3.5 |   |   |   |
| Calm day | Crew | Joint or turbine | Job | Crew-days | Expected date | Turbine back in service | Bolts |
| 1 | Crew 1 | CD-42A | Take out 5 hard 23-118C bolts, fit 5 new. Check other blades | 0.5 | 2026-03-17 |   | 5 |
| 1 | Crew 1 | CD-71C | Take out 5 hard 23-118C bolts, fit 5 new. Check other blades | 0.5 | 2026-03-17 |   | 5 |
| 1 | Crew 2 | CD-04 | Broken-bolt check, all three blades | 0.25 | 2026-03-17 | CD-04 limit lifted | 0 |
| 1 | Crew 2 | CD-66 | Broken-bolt check, all three blades | 0.25 | 2026-03-17 | CD-66 limit lifted | 0 |
| 1 | Crew 2 | CD-69 | Broken-bolt check, all three blades | 0.25 | 2026-03-17 | CD-69 limit lifted | 0 |
| 1 | Crew 2 | CD-03 | Broken-bolt check, all three blades | 0.25 | 2026-03-17 | CD-03 limit lifted | 0 |
| 2 | Crew 1 | CD-27B | Take out 5 hard 23-118C bolts, fit 5 new. Check other blades | 0.5 | 2026-03-19 |   | 5 |
| 2 | Crew 1 | CD-36 | Broken-bolt check, all three blades | 0.25 | 2026-03-19 |   | 0 |
| 2 | Crew 1 | CD-50 | Broken-bolt check, all three blades | 0.25 | 2026-03-19 |   | 0 |
| 2 | Crew 2 | CD-11B | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-19 | CD-11 returns | 54 |
| 3 | Crew 1 | CD-14A | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-20 | CD-14 returns | 54 |
| 3 | Crew 2 | CD-58A | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-20 | CD-58 returns | 54 |
| 4 | Crew 1 | CD-55C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-24 | CD-55 returns | 54 |
| 4 | Crew 2 | CD-63C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-24 | CD-63 returns | 54 |
| 5 | Crew 1 | CD-19B | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-26 | CD-19 returns | 54 |
| 5 | Crew 2 | CD-45A | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-26 |   | 54 |
| 6 | Crew 1 | CD-08A | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-27 |   | 54 |
| 6 | Crew 2 | CD-45C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-27 | CD-45 returns | 54 |
| 7 | Crew 1 | CD-08B | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-31 | CD-08 returns | 54 |
| 7 | Crew 2 | CD-31B | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-03-31 |   | 54 |
| 8 | Crew 1 | CD-22C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-04-02 |   | 54 |
| 8 | Crew 2 | CD-31C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-04-02 | CD-31 returns | 54 |
| 9 | Crew 1 | CD-22A | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-04-03 | CD-22 returns | 54 |
| 9 | Crew 2 | CD-39B | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-04-03 |   | 54 |
| 10 | Crew 1 | CD-38A | Re-measure the 18 audited bolts | 0.5 | 2026-04-07 |   | 0 |
| 10 | Crew 1 | CD-06B | Re-measure the 18 audited bolts | 0.5 | 2026-04-07 |   | 0 |
| 10 | Crew 2 | CD-39C | Replace full set with M-70 paste. Check the other two blades for broken bolts | 1 | 2026-04-07 | CD-39 returns | 54 |
| 11 | Crew 1 | CD-52C | Re-measure the 18 audited bolts | 0.5 | 2026-04-09 |   | 0 |
| The first two calm days go to turbines that are still turning: hard bolts out and first checks. Then the six stopped turbines with one bad joint, then the five with two, because the first group returns a machine per crew-day. If calm days run short, cut from the bottom: re-measurements first, then … |   |   |   |   |   |   |   |
| 16 March start depends on an interim work instruction issued by 13 March: M-70 paste, new bolts only, length measured on at least 6 bolts per joint, 510 to 640 kN. |   |   |   |   |   |   |   |
| 13 April to 22 May: no bolts for full sets, one crew, about 12 crew-days |   |   |   |   |   |   |   |
|   |   |   | Load check on the 16 new sets at 300 to 600 h (Norvane 3.4), 11 turbines | 2.75 |   | quarter crew-day per turbine, joined with the broken-bolt check |   |
|   |   |   | Broken-bolt checks: 20 turbines, about 1.5 rounds | 7.5 |   | quarter crew-day each |   |
|   |   |   | New breaks: about 3 or 4 in these six weeks | 1.75 |   | half crew-day each |   |
|   |   |   | Total | 12 |   | against 12 available. No slack: a turbine whose check falls overdue goes to 10 m/s |   |
| From 25 May: 56 full sets |   |   |   |   |   |   |   |
| Order: the five joints with a broken bolt first, because one more break stops the turbine. Then by turbine, most hours first. A joint that breaks a bolt moves to the front. |   |   |   |   |   |   |   |
| Order | Joint | Hours at 28 Feb | Why here | Broken bolts | Done by, one crew (2 a week) | Bolts from | Done by, two crews (4 a week) |
| 1 | CD-36A | 14853 | One broken bolt, running at 10 m/s | 1 | 2026-05-29 | PO-76840 | 2026-05-29 |
| 2 | CD-27B | 14713.2 | One broken bolt, running at 10 m/s | 1 | 2026-05-29 | PO-76840 | 2026-05-29 |
| 3 | CD-50C | 13662.6 | One broken bolt, running at 10 m/s | 1 | 2026-06-05 | PO-76840 | 2026-05-29 |
| 4 | CD-71C | 9968.94 | One broken bolt, running at 10 m/s | 1 | 2026-06-05 | PO-76840 | 2026-05-29 |
| 5 | CD-42A | 9953.46 | One broken bolt, running at 10 m/s | 1 | 2026-06-12 | PO-76840 | 2026-06-05 |
| 6 | CD-14B | 17494 | Whole, N-1400, above 8,000 h | 0 | 2026-06-12 | PO-76840 | 2026-06-05 |
| 7 | CD-14C | 17482.2 | Whole, N-1400, above 8,000 h | 0 | 2026-06-19 | PO-76840 | 2026-06-05 |
| 8 | CD-22B | 17080 | Whole, N-1400, above 8,000 h | 0 | 2026-06-19 | PO-76840 | 2026-06-05 |
| 9 | CD-45B | 16806.2 | Whole, N-1400, above 8,000 h | 0 | 2026-06-26 | PO-76840 | 2026-06-12 |
| 10 | CD-39A | 16781 | Whole, N-1400, above 8,000 h | 0 | 2026-06-26 | PO-76840 | 2026-06-12 |
| 11 | CD-08C | 16716.6 | Whole, N-1400, above 8,000 h | 0 | 2026-07-03 | PO-76840 | 2026-06-12 |
| 12 | CD-31A | 16714 | Whole, N-1400, above 8,000 h | 0 | 2026-07-03 | PO-76840 | 2026-06-12 |
| 13 | CD-11A | 16081.9 | Whole, N-1400, above 8,000 h | 0 | 2026-07-10 | PO-76840 | 2026-06-19 |
| 14 | CD-11C | 16060 | Whole, N-1400, above 8,000 h | 0 | 2026-07-10 | PO-76840 | 2026-06-19 |
| 15 | CD-55A | 15920 | Whole, N-1400, above 8,000 h | 0 | 2026-07-17 | PO-76840 | 2026-06-19 |
| 16 | CD-55B | 15907 | Whole, N-1400, above 8,000 h | 0 | 2026-07-17 | PO-76840 | 2026-06-19 |

… (41 more rows in the original file)

**Sheet: 11 Claim**

| Claim on Pacific Crest: furnace charge 23-118C only |   |   |
|---|---|---|
| Sources: PCF certificates, lab report, stores, defect log. |   |   |
| Where the 640 bolts are | Bolts | Source |
| Received 14 Nov 2023, PO-73052 | 640 | Stores, Receipts |
| In bin R4-07 | 551 | Stores, On hand |
| Broken | 6 | Tab 2. Five in CD-31B, one in CD-11B |
| Pulled as neighbours from CD-11B, 3 Oct 2025 | 3 | Positions 9, 11 and 12 by the records. May be among the 88 cleaned returns |
| Still fitted, by records | 80 | 27 in CD-31B; 53 in CD-08A (6), CD-11B (2), and 5 each in CD-14A, 19B, 22A, 27B, 39C, 42A, 45A, 55C, 71C |
| Evidence of nonconformity |   |   |
| Property | Limit | Charge C against the good charges |
| Core hardness, HRC | 32 to 39 | S4 42.6 and S5 42.1. Good bolts 36.3 to 37.1 |
| Charpy at -20 °C, J | 27 min | S4 23 and S5 25. Good bolts 44 to 49 |
| Tempering temperature, °C | 545 set | Charge C 452 / 447 / 449 with thermocouple alarm, released QA-118. Charges A, B, D 543 to 548. The standard allows tempering from 425 °C, so the breach is the hardness and toughness, not the temperature itself |
| Certificate tests | each charge | Test pieces came from charges A, B and D. Charge C was shipped on a certificate without a test |
| Service | - | 5 of 32 broke in CD-31B within 195 running hours. None of the 23-118D bolts in the same joint broke, at the same torque, paste and load |
| What to claim and what not |   |   |
| Item | Claim? | Reason |
| 640 bolts of 23-118C with nuts and washers | Yes | Replacement to the corrected specification is worth more to us than credit: 640 bolts is 11 full sets |
| Second change of the CD-31B set: 54 bolts, 1 crew-day | Yes | The set would have been sound without the hard bolts. 27 other bolts (22 + 5 replacements) are lost with it |
| CD-31B single replacements, 8 to 24 Nov 2025: 4 visits, 5 bolts | Yes | Direct result of hard-bolt breaks |
| CD-11B position 10 visit, 3 Oct 2025: 5 bolts | Yes | Head mark 23-118C, broke within 24 days. Not examined by the lab |
| Taking hard bolts out of CD-27B, 42A, 71C: 15 bolts, 1.5 crew-days | Yes | Needed only because of the hard batch |
| Lab cost | Share | Two of the five broken samples are from this batch |
| Full sets in the other nine joints that hold hard bolts | No | They need new sets because of our paste, whatever the batch |
| CD-31 standstill | No | CD-31C on the same turbine has two fatigue breaks and stops it anyway |
| Lots 23-118 A, B, D and 22-061 | No | Within limits on certificate, and in the lab where tested (22-061 A and B, 23-118 B and D). Lot 22-061 has run 17,000 to 20,700 h in 15 M-70 joints without a break |
| The 48 fatigue breaks and the turbine time they cost | No | Caused by our change of paste. Halvorsen bolts broke the same way |
| Open order PO-76840 | No claim | Amend the specification before it ships |
| Weak points Pacific Crest will raise |   |   |
| 1. Only two hard bolts have been tested, and both had broken. Test 10 unbroken bolts from bin R4-07 for hardness before the amount is claimed. |   |   |
| 2. Their certificate showed the 450 °C record. We filed it as "cert on file" and used the bolts. Expect them to argue we accepted it. |   |   |
| 3. The lab report blames all Pacific Crest bolts and calls fatigue secondary. If attached as it stands, it ties this claim to one we would lose. |   |   |
| 4. Prices, warranty period and the text of PO-73052 are not in the folder. They set the amount and the deadline. |   |   |
| 5. Charge 22-061C broke more often than A and B (tab 4). Its certificate is normal. Reserve the right to add it until five removed bolts are hardness tested. |   |   |

… (4 more sheets in the original file: 12 Lab review, 13 Report numbers, SCADA h, SCADA counter)
