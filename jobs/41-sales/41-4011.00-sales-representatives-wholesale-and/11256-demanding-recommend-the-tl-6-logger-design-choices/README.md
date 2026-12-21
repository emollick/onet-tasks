# Recommend the TL-6 logger design choices

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products](../README.md) › demanding assignment for O\*NET task 11256

> **O\*NET task:** Provide feedback to product design teams so that products can be tailored to clients' needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn scattered customer evidence into one recommended set of design choices for a new level logger, with the units won and lost, for the engineering team. |
|:---|:---|
| Employer (invented) | Bellefontaine Instrument Company, St. Louis, MO |
| To hand over | Word memo of up to five pages and a supporting Excel workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 30) |
| Left for a person after the AI | **19 minutes**, so 98.9% of a person's time is saved (three judges: 18 minutes, 19 minutes, 19 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever has my desk from Monday  
> **From:** Kai Rose, Technical Sales, Bellefontaine Instrument Company  
> **Date:** Tuesday, June 9, 2026
>
> Hi, and welcome to the Missouri and Illinois territory! I'm off to Kansas City, so this one is yours, sorry. It's a good one though.
>
> Engineering is freezing the design of TL-6, our next level logger, on Thursday the 18th. Andre Hussain runs the design team and he has asked Sales to tell him what our customers need from it. I promised him something in writing and then ran out of weeks. His packet has the ten choices he has to close, his limits, and what he wants back from us. Start there (section 5 is the ask).
>
> What I'd like you to send him:
>
> 1. **A Word memo to Andre and the design team**, five pages at most. One recommended set of choices that fits his limits, the reasons, what we give up by choosing it, and the rest of what he asks for. Copy Carol Cunningham, our VP. She has opinions, see her email.
> 2. **An Excel workbook behind it**, so his people can check us. Who needs what and where that comes from, the units, cost and hours for your set against the alternatives you looked at, and any battery or accuracy numbers you use.
>
> Everything I have is in the folder:
>
> - Andre's packet and Terry Wang's power budget
> - my call notes since January last year (long, I talk a lot, but it's all in there)
> - the opportunity register and the quotes we lost
> - Richard Barnes's return log for TL-5, and the TL-5 datasheet
> - the Tri-Rivers contract spec, plus the readings from the trial units Marvin Welch has in his sewers and his email about them
> - a customer survey from Samir Watson at Landry-Voss, our distributor
>
> You won't get hold of anyone before it's due, customers included, so make the call with what's there and say where you're not sure. It goes out under your name, not mine, and if you end up somewhere different from what I said to Andre, that's fine.
>
> Thanks a million. The good coffee is in the bottom drawer.
>
> Kai

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-23\_Welch\_trial\_install\_details.eml](inputs/2026-04-23_Welch_trial_install_details.eml) · email, 2 KB
- [2026-06-03\_Watson\_customer\_survey.eml](inputs/2026-06-03_Watson_customer_survey.eml) · email, 2 KB
- [2026-06-08\_Cunningham\_TL-6\_input.eml](inputs/2026-06-08_Cunningham_TL-6_input.eml) · email, 1 KB
- [CRM\_call\_notes\_2025-01\_to\_2026-06.csv](inputs/CRM_call_notes_2025-01_to_2026-06.csv) · CSV table, 20 KB
- [Opportunity\_register\_2026-06-05.xlsx](inputs/Opportunity_register_2026-06-05.xlsx) · Excel workbook, 14 KB
- [TL-5\_RMA\_log\_2024-01\_to\_2026-05.xlsx](inputs/TL-5_RMA_log_2024-01_to_2026-05.xlsx) · Excel workbook, 13 KB
- [TL-5\_datasheet\_rev\_H.pdf](inputs/TL-5_datasheet_rev_H.pdf) · PDF, 3 KB
- [TL-6\_concept\_review\_packet\_r3.docx](inputs/TL-6_concept_review_packet_r3.docx) · Word document, 40 KB
- [TL-6\_power\_budget\_v4.xlsx](inputs/TL-6_power_budget_v4.xlsx) · Excel workbook, 10 KB
- [TRSD\_Contract\_26-118\_SP-14.pdf](inputs/TRSD_Contract_26-118_SP-14.pdf) · PDF, 7 KB
- [TRSD\_trial\_TL5\_daily\_diagnostics.csv](inputs/TRSD_trial_TL5_daily_diagnostics.csv) · CSV table, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TL-6\_requirements\_memo.docx](output/TL-6_requirements_memo.docx) · Word document, 45 KB
- [TL-6\_requirements\_workbook.xlsx](output/TL-6_requirements_workbook.xlsx) · Excel workbook, 132 KB

TL-6\_requirements\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TL-6_requirements_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TL-6_requirements_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kai,
>
> The memo to Andre (four pages, copied to Carol) and the workbook behind it are ready. Before it goes out, put a name on the From line and check the date, which I set to Monday, June 15.
>
> **What it recommends:** A3, B1, C1, D3, E2, F3, G1, H2, I2, J1. That comes to \$360 and 2,320 hours, inside Andre's limits of \$365 and 2,400. It meets the needs of nine accounts and 771 units; Andre's current set meets two accounts and 156 units. No other combination inside both limits serves more.
>
> **Where it differs from what you told Andre**
> - **Weather station correction:** the unit would never know its own level, so it couldn't send its own alarm. It also can't be relied on for the 0.05 ft some customers need. About half of the 63 "moisture" returns weren't vent tube problems; 26 were flooded heads.
> - **Two-battery head:** with Marvin's readings in Terry's model, two cells on hourly uploads last about 11 months under a manhole cover. One cell lasts about 26 months on four uploads a day plus a text when an event starts and ends. One cell also lets us use the slim tube Corbin Hale wants.
>
> **What Carol won't like:** there is no display, and the four-year battery claim doesn't hold. Her 1,500 units are really 1,102 once duplicates and lost jobs come out. The memo gives her wording for the owners.
>
> **What the memo asks Andre for beyond the set**
> - The Bluetooth radio on the board now, which keeps Wexley possible.
> - 100 extra hours, which opens Fenmore.
> - Cable and seal materials that can be certified for drinking water later, for Heartland.
>
> **Where I'm least sure**
> - **Tri-Rivers:** the 152 units are bid in August, seven months before TL-6 ships. The set is still the best one without them.
> - **Battery margin:** it is only about 10% and rests on five manholes. Terry should rerun it.
> - **My own readings:** the weather station error is my estimate. I inferred the Division 1 rating for Goose Creek and Fenmore, and Heartland's need for certification.
>
> **For whoever has the desk:** Samir is still waiting on a price for the 60 wet wells. That is the Fenmore job, which is in the register three times (direct, Pruett and Samir), so settle who gets what price before answering. I haven't replied to him.
>
> Files are in output/:
> - TL-6_requirements_memo.docx
> - TL-6_requirements_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The recommendation fits the cost and hour limits, is well evidenced and answers everything asked. Before engineers freeze a design on it, the memo must be straight about accuracy for its largest customer, and it needs a sender's name.
  - Warn that holding the last air reading during a flood can use up Tri-Rivers' whole error allowance in one ordinary overflow, and list that as an open risk. (12 minutes)
  - Correct the claim that the sensor is 0.032 ft off "at worst": say it leaves out warm-water error, so Tri-Rivers' limit depends on a temperature correction. (5 minutes)
  - Put the sender's real name on the memo's From line, which still shows a placeholder, and confirm the date. (1 minute)
- **19 minutes** (counts). The recommendation fits both limits, is well evidenced and answers everything the design team asked. But engineers will freeze the design from it, and it overstates how safely the sensor meets its largest customer's accuracy limit.
  - Warn in the memo that holding the last air reading can use up Tri-Rivers' whole error allowance in one ordinary overflow, and make meeting their limit depend on correcting for it. (12 minutes)
  - Correct the claim that the sensor is 0.032 ft off at worst: say it excludes warm-water error, so Tri-Rivers' limit is met only with temperature correction. (6 minutes)
  - Put the sender's name on the From line, which is still a blank placeholder, and confirm the date. (1 minute)
- **19 minutes**. The recommendation fits the cost and hour limits, is well evidenced, and answers everything asked. But engineers will work straight from it, and it overstates how safely the sensor meets its largest customer's accuracy limit. Short wording changes fix that.
  - Correct the memo's "0.032 ft at worst" claim: say it excludes warm-water error, and that meeting Tri-Rivers' limit depends on the temperature correction in section 6. (8 minutes)
  - Warn that holding the last air reading through an ordinary 4.5-hour overflow can use Tri-Rivers' whole error allowance, so its 152 units depend on correcting for this. (10 minutes)
  - Put the sender's name on the memo's From line and confirm the date. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the recommended sensor is 0.032 ft off "at worst" against Tri-Rivers' 0.10 ft limit for all errors. That leaves out warm-water error, about 0.11 ft in its own workbook, so the limit is not met without a correction. *(fact or figure)*
2. When the unit floods, the memo has it hold its last air reading. The workbook shows this alone can use up Tri-Rivers' whole 0.10 ft allowance in an ordinary 4.5-hour overflow. The memo never warns of this and counts Tri-Rivers as fully met. *(missing)*

Slips that would do no harm:

1. The memo says 615 units rule out weather-station air correction. That includes Halloran & Pike's 90, but the reason recorded for them only rules out a vented cable. The evidence given supports 525; the recommended set does not change. *(reasoning or advice)*
2. The memo lists which test figures are the writer's own and says the rest come from customers, the Tri-Rivers spec or its trial. The 24-hour underwater test is in none of those and should be listed as the writer's own. *(fact or figure)*

The verdict: A strong, usable recommendation: the chosen design fits both limits, serves the most units, and the demand and battery figures hold up. Its main fault is overstating accuracy: Tri-Rivers' limit is not shown to be met in warm water or during floods.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks one set inside both limits, proves it against every alternative, and corrects wrong assumptions about battery life, returns and demand. | It gives one set of choices inside both limits, tested against every valid combination, with cleaned-up demand and field-measured battery life behind it. | It picks one set inside both limits, proves it against every combination, and ties each choice to named customers, testable numbers and units. |
| What holds it back | It calls the sensor 0.032 ft off at worst, leaving out warm-water error, and underplays how flooding could use up Tri-Rivers' accuracy allowance. | It overstates sensor accuracy for Tri-Rivers, leaving warm-water error out of the "at worst" figure and not warning that flooding alone can use up the allowance. | It overstates accuracy for Tri-Rivers: warm water and held air readings during floods can each use up the whole 0.10 ft allowance. |
| Why this grade | Andre gets a clear, checkable recommendation within his limits, with testable requirements, lost customers and honest doubts. The accuracy claim is overstated, but the memo separately asks for water temperature correction, and the recommended choices still stand. | It answers everything engineering asked, catches duplicate orders, misread returns and an inflated battery claim, and can be checked. The accuracy claim is too confident, but the memo separately asks for temperature correction and the recommendation stands. | It gives the design lead a clear, affordable answer, corrects inflated demand and battery claims, and says who is lost. The accuracy claim is too strong, but the memo separately asks for temperature correction, and the recommendation stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran every combination from the packet costs and hours and the Demand matrix: 7,776 valid, 3,559 fit, best is the recommended set at 771 units, \$360 and 2,320 h. The runner-up figures also match.
- Rebuilt the demand count from the register, call notes and SP-14: 1,573 becomes 1,102. Duplicates, Marlow, Goose Creek 85 and Tri-Rivers 152 are all handled correctly.
- Recomputed upload energy from the 894 trial rows: 3.00 mAh under a standard cover, 1.30 with a cover antenna, 0.86 on the pole. Trial data in the workbook matches the source row for row.
- Recomputed battery life: about 26 months for one cell at 4 uploads a day, 11 months for two cells hourly, 18 months on Terry's example setting. All agree.
- Checked the sorting of the 63 MOIST returns (31 vent, 26 flooded, 6 cable or gland), the 14 flat packs and the 9 pitted Prairie Union sensors. All agree with the log.
- Checked the lost-quote totals: 87 units for rating, 53 for slim fit, 62 of 146 PRICE units where the buyer paid more. All agree.
- Checked the accuracy budget against the memo's own section 6 and the workbook's Accuracy sheet. The 'worst case' leaves out errors the work itself gives as about 0.1 ft.
- Checked the memo against the brief and packet section 5: four pages, all ten choices, tests, units, losses and Carol's points are covered. No layout faults in the memo page images.

Inspector 2:

- Cost and hours for the recommended, lean, runner-up, two-cell and display sets, recomputed from the packet: all match (\$360/2,320; \$338/880; \$357/2,230; \$373/2,080; \$377/2,560).
- Full search rerun with the workbook's Demand matrix: 7,776 valid sets, 3,559 inside both limits, best is the recommended set at 771. The top five match. The single-account drop-out results I reran also match.
- Register cleaned independently: 1,573 becomes 1,102. The Tri-Rivers and Fenmore duplicates, Marlow, stocking, jobs under 10 units, Goose Creek 85 and Tri-Rivers 152 are all right. 771 + 331 = 1,102.
- Battery recalculated from the 894 trial rows: 3.0 mAh per upload under standard covers. 26, 11 and 18 months, the 3.4 mAh limit and the roughly 10% margin all hold.
- Return log recoded: 63 MOIST = 31 vent, 26 flooded, 6 cable or gland. 14 flat packs, 9 corroded Prairie Union diaphragms and 6 at Ridgeline are confirmed.
- Lost quotes: 11 coded PRICE (146 units), 4 where the buyer paid more (62), 6 for want of a rating (87), 3 for a thinner logger (53). All correct.
- Accuracy sheet: the arithmetic is right, but the memo's 'at worst' figure leaves out two errors that the same sheet calculates.
- Needs in the Demand matrix traced to call notes and SP-14: supported, except the reason given for ruling out A2 at Halloran & Pike.
- Memo is 4 pages with a clean layout. Every item in packet section 5 is answered, Carol's four points are covered, and the workbook has no formula errors.
- Message to Kai: its figures and its Fenmore/Samir duplicate warning agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BEST SET: A3 air sensor in the head (\$14, 260 h); B1 slim tube (\$3, 420 h); C1 one cell (\$0, 0 h); D3 Class I Division 1 (\$22, 900 h); E2 NEMA 6P (\$9, 140 h); F3 titanium option (\$0, 160 h); G1 magnet and LED (\$0, 0 h), or with the radio fitted but unused (\$4, 40 h); H2 event driven (\$0, 380 h); I2 two ranges (\$0, 60 h); J1 portal (\$0, 0 h). Starting cost is \$312. Totals: \$360 and 2,320 h, or \$364 and 2,360 h with the radio. Every combination was checked by computer and no other set inside the limits wins as many units.
   - The work **agrees**
2. UNITS WON (771): Tri-Rivers 152, Castor-Little River 120, Corbin Hale 110, Halloran & Pike 90, Goose Creek 85, Ridgeline 75, North Slough 55, Prairie Union 48, Dolan 36.
   - The work **agrees**
3. UNITS NOT WON (331): Heartland 95 (drinking water approval), Four-State 64 (SDI-12), Fenmore 60 (levels and alarms must appear in its SCADA control system), Wexley 40 (must be readable on site without phone service), Harlan Mills 30 (wants billing-grade flow, which a level sensor cannot give where the sewer backs up), Vandiver 24 (wired 4-20 mA), Black Fork 18 (satellite only).
   - The work **agrees**
4. DEMAND TOTAL: the register shows 1,573, or 1,567 counting only rows of 10 or more. Take off 280 for repeated Tri-Rivers rows, 120 for repeated Fenmore rows, 40 for stocking and 70 for Marlow, then add 45 for Goose Creek. Result: 1,102.
   - The work **agrees**
5. UNITS BEHIND EACH CHOICE, counting only the 771: D3 402 (Tri-Rivers, Goose Creek, Halloran, Ridgeline). E2 382 (Tri-Rivers, Goose Creek, Halloran, North Slough). H2 292 (Tri-Rivers, Goose Creek, North Slough). B1 233 (Corbin Hale, Ridgeline, Prairie Union). F3 123 (Ridgeline, Prairie Union). I2 615 (all except Castor and Dolan). A3: 525 as a strict minimum (the H2 and B1 accounts), or 615 counting Halloran. These overlap and should not be added up. Small differences are fine if the accounts are named.
   - The work **differs, and the work is right**: Only B1 differs: 110, not 233. Ridgeline and Prairie Union already hang 0.9 in. sensors in 2 in. pipe.
6. OTHER SETS: J3 in place of F3 gives 708 units (\$360, 2,340 h). Engineering's lean (\$338, 880 h) wins about 156, only Castor and Dolan. Keeping the two-piece head B2 gives at most 638. With 2,500 h, or 2,540 h with the radio, F3 and J3 both fit and the total is 831. Adding the Bluetooth app as well takes 2,820 h and gives 871. A worker who trusts A2 will think 831 or 859 units can be had inside the limits. That is the trap.
   - The work **differs, and the work is right**: B2 with J3 gives 721, not 638, since only Corbin Hale needs the slim tube. Other figures match.
7. BATTERY, mAh per day: sleep 1.08; 5-minute samples 288 x 0.008 = 2.30. Energy per scheduled upload, from the trial file (modem seconds x mA / 3600, divided by 4 a day): standard cover 3.00 (units 1, 2, 4, 7, and unit 6 before 04/15); lid antenna 1.30 (units 3, 5, and unit 6 from 04/15); pole 0.86 (unit 8). Usable capacity is 13,300 mAh per cell at 10 C. Hourly under a cover: 75.4 a day, so one cell lasts 5.8 months and two last 11.6. Four uploads a day with no events: 15.4 a day, 28 months. Add 52 events a year with 2 messages each (0.85 a day) and 1-minute logging during events (0.25 a day): 16.5 a day, 807 days, 26.5 months. Leaving out 1-minute logging gives about 27 months, also correct. Uploading every 15 minutes during 234 event hours a year: 23.3 a day, 570 days, 18.7 months, which fails. The lid antenna gives about 47 months, but the spec allows it at only 20 sites. The margin over 24 months is only about 10%, and a good memo says so.
   - The work **agrees**
8. ACCURACY: 0.05% x (200 + 33.9) = 0.117 ft, plus 0.5 hPa = 0.017 ft, total 0.134 ft. 0.05% x (30 + 33.9) = 0.032 ft, plus 0.017 ft, total 0.049 ft. Corbin Hale's wells are 80 to 110 ft deep, but the sensor hangs only 20 to 25 ft under water, so the 30 ft range fits.
   - The work **differs, and the work is wrong**: Memo says 0.032 ft at worst; workbook row 31 itself shows 0.049 ft once atmospheric pressure is included.
9. FIT: the 1.75 in. tube goes inside 2 in. pipe (about 2.07 in. inside for schedule 40 and 1.94 in. for Ridgeline's schedule 80).
   - The work **agrees**
10. RETURN LOG: MOIST 63 = 31 vent, 26 flooded, 6 gland or cable. DRIFT 21 = 15 pitted (Prairie Union 9, Ridgeline 6), 4 calibration, 2 overrange. All 14 BATT returns came from sewer manholes, wet wells and culverts.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES: G1 with or without the radio. Asking for 100 to 140 more hours to add J3, as long as a set that fits 2,400 hours is still the main recommendation. Offering Fenmore the existing scheduled CSV file transfer as a stopgap, as long as the memo says it does not put alarms on the operators' screens within minutes. Leaving Harlan Mills and Black Fork out of the demand total, if the reason is given. Weighting units by how likely each sale is, if the unweighted figures are also shown.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same job listed several times. Tri-Rivers is in the register under the District, Pruett Controls and Ozark Gateway. Fenmore is there under the City, Pruett Controls and Landry-Voss, whose row does not name the city. The clues are the bid date, unit count, contract number 26-118 and Hwy 47, spread over the register, call notes and spec. A professional counts by end user. This changes the answer: counted three times, Fenmore's 180 units make web service look better than titanium.
- A hidden need. Prairie Union asks only to 'fix the drift'. The return log findings (pitted 316L diaphragms) and the water chemistry in the call notes together show the metal is wrong. Titanium is then worth 123 units, not 75.
- The cheap fix for the worst complaint. Everyone hates the vent tube and A2 removes it for \$0 and 120 hours, which also appears to free enough hours for everything else. It leaves weather in the level reading and breaks on-unit alarms. Only A3 removes the tube and keeps the accuracy.
- A battery claim built on bench conditions. Terry's workbook uses strong signal and label capacity. The trial readings, read with Marvin Welch's email on which unit has which antenna, give 3.5 times the energy per upload. Two cells do not solve it. Event-driven reporting does, and then one cell is enough, so the slim housing can serve both sewers and wells. The example event setting still fails and has to be changed.
- One return code hiding two faults. MOIST mixes wet vent tubes with drowned heads. Removing the tube fixes about half. The others need a submersible enclosure, and the new air pressure sensor needs a rule for when it is under water.
- The loudest requests are not the valuable ones. Display, store-bought D cells and Bluetooth lead the survey, trade show and VP email, but the survey respondents bought 44 units in total. A display would lower the enclosure rating and lose at least 382 of the 771 units.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends the set of ten choices that wins the most real units inside both limits. | The set is A3, B1, C1, D3, E2, F3, H2, I2, J1, plus either G1 or G1 with the Bluetooth radio fitted but unused. Totals are stated correctly: \$360 and 2,320 hours with plain G1, or \$364 and 2,360 hours with the radio. Both are inside \$365 and 2,400 hours. It wins 771 units. |
| c2 | 8 | Counts each end customer's job once, although several companies have it in the register. | Tri-Rivers is counted once at 152 units (140 installed plus 12 spares), not as three rows of 140, 140 and 152 (OP-2611, 2634, 2647). Fenmore is counted once at 60, not three times (OP-2605, 2640, 2643). The Landry-Voss stocking row of 40 (OP-2650) is left out or marked as mostly overlapping Corbin Hale. |
| c3 | 5 | Corrects two out-of-date register rows and gives a true demand total. | City of Marlow (70 units) is removed because the 04/09/2026 call note says the job was awarded to a competitor. Goose Creek is raised from 40 to 85 because the 04/28/2026 note says the board approved the whole program. The corrected total is about 1,100 units (1,102 exactly), against 1,573 in the register. Accept 1,050 to 1,145 if the differences are explained. |
| c4 | 10 | Rejects weather station air pressure correction (A2) and explains both reasons it fails. | Reason 1: an absolute sensor also reads the weather. A 1 inch of mercury change looks like about 1.1 ft of water (1 hPa is about 0.033 ft), so a correction from a distant station cannot be relied on for 0.05 ft or 0.10 ft. Reason 2: under A2 the correction happens in the portal, but event alarms (H2) use the uncorrected number inside the unit, so alarms would trip at the wrong level. Both reasons are given, with at least one figure for the size of the error, and A3 is chosen. |
| c5 | 9 | Recalculates battery life from trial readings under manhole covers and usable cell capacity. | Uses about 3.0 mAh per scheduled upload under standard covers (accept 2.8 to 3.2), against 0.86 in Terry's sheet, and 13,300 mAh usable per cell at 10 C (50 F), not 19,000. Shows that the four-year claim fails: hourly uploads under a cover give about 12 months from two cells and about 6 months from one. Trial unit 6 is treated as covered only before 04/15/2026. |
| c6 | 7 | Shows one cell meets 24 months only with certain event settings, and states those settings. | With 5-minute samples, 4 scheduled uploads a day, and one alarm plus one all-clear message per event, one cell lasts about 26 to 28 months under a cover, so the slim one-cell housing can serve the sewers. With Terry's example setting of an upload every 15 minutes during events, life falls to about 19 months and fails the Tri-Rivers spec. The memo tells engineering which setting to design and test to. |
| c7 | 9 | Finds that Prairie Union's drift is corrosion, and uses that to choose titanium over web service. | Links three facts: the customer complains only of drift, the return log shows pitted 316L diaphragms on 9 Prairie Union units, and the water is at pH 5.5 with about 1,900 mg/L chloride, which attacks 316L. So the titanium option carries 123 units (Ridgeline 75 plus Prairie Union 48), not 75. That beats the 60 real units behind web service (J3), and there are not hours for both. |
| c8 | 9 | Requires Class I Division 1 intrinsically safe, and applies it to Fenmore's unventilated wet wells. | Rejects Division 2 and chooses D3. Names the sewer accounts and Ridgeline as depending on it (Tri-Rivers 152, Goose Creek 85, Halloran & Pike 90, Ridgeline 75, total 402). Says Fenmore also needs it although nobody at Fenmore mentioned a rating, because an unventilated wastewater wet well is normally classed as Division 1 (NFPA 820 practice). Says that intrinsically safe construction answers requests for an 'explosion proof' box, or that store-bought alkaline cells cannot be used in a unit certified this way. |
| c9 | 7 | Splits the 63 MOIST returns by cause and shows removing the vent tube does not cure them all. | From the bench findings, about 31 were vent tube moisture, about 26 were heads flooded under water, and about 6 were cable or gland damage (accept 2 either way). Concludes that removing the vent tube deals with only about half, and that the flooded heads need NEMA 6P (E2), because NEMA 4X covers hose spray and not submersion. |
| c10 | 5 | Shows the single 0 to 200 ft range misses the sewer accuracy limit, so two ranges are needed. | Works out that an absolute cell's full scale includes about 34 ft of atmosphere, and adds the air pressure sensor's error of about 0.017 ft. The 200 ft range then gives about 0.13 ft (0.12 if combined by root sum of squares), over the 0.10 ft limit. The 30 ft range gives about 0.05 ft or a little less, which just meets the well customers' 0.05 ft. Chooses I2. |
| c11 | 5 | Warns that the air pressure sensor gives false levels when the unit's head is under water. | Says that in a surcharged manhole or flood the head itself is submerged, so the A3 air sensor reads water pressure as well as air and the unit under-reports the level at the moment it matters most. Gives engineering a fix that can be tested, such as holding the last good air reading when the value is not a believable air pressure, and recovering by itself after the water drops. |
| c12 | 8 | States who is lost, what each would take to win back, and what can safely wait. | Lists Fenmore 60, Wexley 40, Four-State 64 and Vandiver 24. Prices the best next step: J3 needs 180 hours, which is 100 to 140 over the limit, and brings back Fenmore's 60. Wexley needs the 280-hour phone app plus the radio. Four-State and Vandiver need J2, at 220 hours and \$11, which also breaks the \$365 ceiling. Explains that J3 is portal software and can follow after release, while anything inside the certified unit (titanium, radio) should be settled now because changing it later reopens the certificate. |
| c13 | 4 | Says Heartland's 95 drinking water units need NSF/ANSI 61 certification, which the packet leaves out. | Names NSF/ANSI 61 (also written NSF/ANSI/CAN 61) as the approval normally required for parts in contact with drinking water. Keeps the 95 units out of the units won and raises it with engineering as a need missing from the packet. |
| c14 | 4 | Gives testable requirements and answers the VP's display request in terms she can repeat. | At least eight of the ten choices carry a requirement with a number, a unit and a test condition, for example '24 months at 10 C, 5-minute samples, 4 uploads a day, under an iron cover'. The memo also tells Carol plainly why there is no display: its window only holds NEMA 4X, so it conflicts with submersion, and the survey behind it came from buyers of 44 units in total. |

Fatal mistakes:

- The recommended set breaks the \$365 or 2,400-hour limit and the memo does not say so, or no single set is recommended.
- The recommended set leaves sewer customers without a Class I Division 1 rating while claiming their units as won.
- The memo tells engineering to go ahead with uncorrected or weather-station-corrected pressure (A2) for the sewer or monitoring well customers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
