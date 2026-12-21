# Judge a road-grip sensing trial

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 19637

> **O\*NET task:** Research computerized automotive applications, such as telemetrics, intelligent transportation systems, artificial intelligence, or automatic control.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze a winter trial of road-grip software on six plow trucks and tell the truck builder which uses, purchase offer and software version to accept. |
|:---|:---|
| Employer (invented) | Two Hearted Truck Equipment Co., Newberry, MI |
| To hand over | Word report of up to ten pages, Excel workbook of scored readings, and a one-page notice for drivers |
| Time a person needs from scratch | **54 hours** (three estimates: 50, 54, 54) |
| Left for a person after the AI | **35 minutes**, so 98.9% of a person's time is saved (three judges: 32 minutes, 35 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up the GripCast work  
> **From:** Vernon Bradley, Advanced Systems, Two Hearted Truck Equipment Co., Newberry  
> **Date:** Thursday, July 16, 2026
>
> I move to the tow plow program on Monday, so the GripCast report is yours. The trial is finished and the data is all in. What is left is the analysis and the write-up.
>
> GripCast is software from Kestrel that estimates road grip from signals already on a plow truck. We ran it on six Tahquamenon Area Road Commission trucks last winter, with Elizabeth Soto towing the friction trailer behind them. Deborah Schultz has to decide what we do with it on the 2027 trucks. She meets with Roger Parker on August 7, and Kestrel's prices run out on August 14.
>
> Please do three things:
>
> 1. **A report to Deborah**, Word, ten pages at most with figures. She needs to know:
>    - how well GripCast really did, and when it can and cannot be relied on
>    - yes, no or a limited yes for each of the three uses in the trial plan: cab indicator, live map, auto-rate
>    - what Roger's salt table would have done last winter compared with what the drivers put down
>    - which of Kestrel's three offers to take, if any, and on what terms
>    - what we tell Kestrel about software 2.4
> 2. **The workbook behind it**, Excel. Every trailer reading you scored should be in it with the GripCast reading it was scored against, so someone here can trace any number in the report.
> 3. **One page for Debra Brown to pin up at her garages**, Word or PDF. It is for the drivers who had the light in the cab all winter. Tell them what we found and what to make of the light if it is there next winter.
>
> Deborah is an engineer but has not followed this trial. She will read the first page closely and the rest if she has questions.
>
> The trial plan has the three uses and the pass marks we agreed. My quick look from June is in the folder too. Use it or start over. I did not get further than that.
>
> Everything I have is in `inputs`. Deborah wants all three by Friday, July 31.
>
> Thanks,  
> Vernon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-24\_jacobs\_january\_rerun.eml](inputs/2026-03-24_jacobs_january_rerun.eml) · email, 1 KB
- [2026-06-17\_jacobs\_software\_2.4.eml](inputs/2026-06-17_jacobs_software_2.4.eml) · email, 2 KB
- [2026-07-08\_parker\_winterlink\_2027.eml](inputs/2026-07-08_parker_winterlink_2027.eml) · email, 1 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [gripcast\_segment\_export\_2026-01\_to\_2026-03.csv](inputs/gripcast_segment_export_2026-01_to_2026-03.csv) · CSV table, 1.6 MB
- [gripcast\_unit\_config.json](inputs/gripcast_unit_config.json) · JSON data, 3 KB
- [kestrel\_TN-118\_how\_gripcast\_works.pdf](inputs/kestrel_TN-118_how_gripcast_works.pdf) · PDF, 55 KB
- [kestrel\_offer\_KQ-2607.pdf](inputs/kestrel_offer_KQ-2607.pdf) · PDF, 3 KB
- [quick\_look\_vbradley.xlsx](inputs/quick_look_vbradley.xlsx) · Excel workbook, 7 KB
- [reference\_friction\_runs.xlsx](inputs/reference_friction_runs.xlsx) · Excel workbook, 73 KB
- [trial\_plan\_TP-2025-14\_revB.docx](inputs/trial_plan_TP-2025-14_revB.docx) · Word document, 39 KB
- [trial\_trucks\_and\_routes.xlsx](inputs/trial_trucks_and_routes.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GripCast\_driver\_page.docx](output/GripCast_driver_page.docx) · Word document, 79 KB
- [GripCast\_driver\_page.pdf](output/GripCast_driver_page.pdf) · PDF, 78 KB
- [GripCast\_trial\_report.docx](output/GripCast_trial_report.docx) · Word document, 548 KB
- [GripCast\_trial\_workbook.xlsx](output/GripCast_trial_workbook.xlsx) · Excel workbook, 5.4 MB

GripCast\_driver\_page.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GripCast_driver_page.pdf, page 1" width="300"></a>

GripCast\_driver\_page.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GripCast_driver_page.docx, page 1" width="300"></a>

GripCast\_trial\_report.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="GripCast_trial_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Vernon,
>
> The report to Deborah (8 pages), the workbook behind it, and the page for Debra Brown's garages are ready. The report recommends against selling GripCast on the 2027 trucks.
>
> **What the report tells Deborah**
>
> - **How well it did:** GripCast caught 65% of the slippery segments, and 30% of its SLIPPERY calls were wrong. The marks were at least 80% and at most 25%.
> - **When to rely on it:** It measures the road only when the truck is pulling hard, about one segment in five. On the five trucks set up correctly, it then caught 43 of 43 with one wrong call. The rest of the time it follows the road temperature and the wiper switch.
> - **The three uses:**
>   - Cab indicator: a limited yes, on the trial trucks only, with the light dark unless the truck is pulling hard.
>   - Live map: no.
>   - Auto-rate: no.
> - **Salt:** Roger's table would have used 941 tons. The drivers put down 494.
> - **Kestrel's offers:** Take offer 3, the \$2,400 trial extension, on seven terms.
> - **Software 2.4:** No. It cuts the false alarms as Jin says, but the catch rate drops from 65% to 20%. A reply to Jin is drafted in the report.
>
> **Where this differs from your June look**
>
> I could reproduce your table exactly, but I scored only 412 of your 1,652 pairs.
>
> - **January is out.** Kestrel used Elizabeth's January runs to fit version 2.3, then reran January through it.
> - **Trailer readings more than 5 minutes behind the plow are out.** By then the salt had worked. Those readings on salted road made 146 of your 311 false alarms.
>
> The plan you and Deborah agreed allowed 30 minutes, so she may ask you about that.
>
> **Before these go out**
>
> - **Truck 417:** Its axle ratio is 5.38 on the build sheet but 4.30 in GripCast. Maria should confirm this and have it corrected.
> - **The pulling-hard result is thin.** It rests on 77 readings, 62 of them from truck 414. I also chose the pulling-hard limit from this winter's data, so it needs another season to confirm it.
> - **The drivers' page** says next winter is not decided. I would hold it until Deborah has met Roger on August 7.
> - **Names:** The report says "From: Advanced Systems" with no name, so add one if you want it.
>
> Files are in output/:
> - GripCast_trial_report.docx
> - GripCast_trial_workbook.xlsx
> - GripCast_driver_page.pdf
> - GripCast_driver_page.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The analysis, decisions and salt comparison are sound and well supported. But the drivers' page leaves out a real ice warning and sounds too sure, and a letter to the supplier overstates how many trucks proved the good result.
  - Add a line to the drivers' page saying amber on flat road can mean ice, especially in freezing drizzle, and limit the wipers-turn-it-red claim to colder roads. (12 minutes)
  - Soften the drivers' page advice to believe any color on a hard pull: say the evidence is thin, comes mostly from one truck, and needs another winter. (8 minutes)
  - Correct the claim that five trucks produced the perfect 43 of 43 result to three trucks, mostly one, in the report, drivers' page and draft reply to Kestrel. (12 minutes)
- **35 minutes** (counts). The report and workbook are sound and Deborah can decide from them. The drivers' page is safety advice, and it leaves out that amber can mean ice and oversells the light on hills.
  - On the drivers' page, add that amber on the flat can mean ice, especially in freezing drizzle, and that wipers turn the light red only when well below freezing. (15 minutes)
  - On the drivers' page, soften "believe it" on hard pulls: say the proof is thin, came mostly from one truck, and drivers should still use their own judgment. (10 minutes)
  - In the report, drivers' page and draft reply to Kestrel, say the 43 out of 43 result came from three trucks, not five. (10 minutes)
- **45 minutes**. The report's analysis and recommendations are sound and the workbook supports them. But the garage page could lead drivers to trust the light too much or miss ice under amber, and the best result is credited to too many trucks.
  - On the drivers' page, add that amber when not pulling hard can mean ice, especially in freezing drizzle, and correct the wiper statement for roads near 32 F. (15 minutes)
  - On the drivers' page, soften "believe any color on a hard pull": say the proof is thin, comes mostly from one truck, and needs another winter. (15 minutes)
  - In the report and draft Kestrel reply, say the 43 perfect hard-pull results came from three trucks, 32 from one, not from five. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report, driver page and draft reply to Kestrel credit the perfect hard-pull result, 43 of 43, to five trucks. All 43 came from three trucks, 32 of them from one. Truck 411 had no scored readings and truck 412 had one, which was not slippery. *(fact or figure)*
2. The driver page tells drivers to believe any color on a hard pull, without the report's warning that the evidence is thin and needs another winter. It also says the trailer ran close behind every truck; behind truck 411 it was over 20 minutes back. *(reasoning or advice)*
3. The driver page explains green and red on the flat but never amber. When trucks were not pulling hard, 24 of 31 amber readings were on slippery road, mostly in freezing drizzle. Drivers needed to be told that amber can mean ice. *(missing)*
4. The driver page says wipers on below freezing nearly always turns the light red. That holds only below about 31.5 F. Between 30 and 32 F, where freezing drizzle falls, it showed red only about half the time. *(fact or figure)*

Slips that would do no harm:

1. The report and workbook say every figure is listed on the "Report numbers" sheet. Several are not, including the total red calls in the software 2.4 table and the 18-ton black ice difference. They can be found on other sheets. *(fact or figure)*
2. A note on the workbook's Settings sheet says the coldest salted segment was 14.4 F. It was 15.2 F; nothing was spread on the 14.4 F segment. No salt totals change. *(fact or figure)*

The verdict: The analysis is sound and traceable, and its advice on uses, salt, offers and software 2.4 holds up. The weak spot is the drivers' page: it overstates how widely the light was proven and never warns that amber can mean ice.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds that January data and late trailer readings inflated the results, then gives a clear, traceable decision on every question Deborah has. | It throws out the tainted January data and late trailer readings, then shows GripCast works only when the truck is pulling hard. | It spots that January data and late trailer readings flatter GripCast, then shows the light only works when the truck pulls hard. |
| What holds it back | The driver page oversells the hard-pull result, which rests on three trucks, and never warns that amber on the flat can mean ice. | The driver page oversells the light on hard pulls, never explains amber, and credits five trucks with a result that came from three. | The drivers' page oversells the hard-pull result as five trucks' worth of proof and never warns that amber on the flat can mean ice. |
| Why this grade | It catches hidden problems most engineers would miss, including contaminated test data and a wrongly configured truck, and reaches sound decisions. The driver page needs a few wording fixes before posting, but the main advice holds. | Deborah gets clear, well-supported decisions on page one, backed by a traceable workbook. It catches data problems many engineers would miss. The driver page needs a few corrected lines before posting, but the main advice holds. | The report gives the decision-maker sound, traceable answers on every question and catches traps most engineers would miss. The drivers' page needs a few lines corrected before posting, but its main advice, trust your own judgment, is safe. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says the 2.4 rule 'hurts most where GripCast works' because a truck starting up an icy hill has usually just left a flat stretch whose guess cancels the measurement. The share of good reds lost is the same on and off the hard pulls, and that mechanism explains fewer than half of the hard-pull losses.
  - Dropped: Catches fall 67 points on hard pulls against 37 elsewhere, so "hurts most" holds. The flat-stretch effect is the largest single cause, and the report names the lower limit too.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-paired all 1,766 trailer readings with the export (EST+5, same truck/segment/direction, 30 min): 1,652 pairs, and 83%/35% as in the quick look. Matches.
- Rescored Feb-Mar with the trailer within 5 min: 412 readings, 146/225 caught, 64/210 wrong, 204/412 within 0.10. Matches.
- Recomputed traction from TN-118 with true axle ratios: pulling hard 77 readings, 43/43, 1/44, 75/77; not pulling hard 96/173, 63/159, 117/311. Matches.
- Counted scored readings by truck: 411 has 0, 412 has 26, 414 has 234, 415 has 34, 417 has 87, 418 has 31. The 'five trucks' wording is wrong.
- Night-type table, confidence split, 0.07 limit, grade shares and wipers-on/off shares all reproduce.
- Map delivery including counter gaps: M-28 58%, M-77 80%, M-123 97%; 1,170 records lost. Matches.
- Salt: table 941 tons, drivers 494 salt and 55 sand; storm splits, 2,671 untreated segments and the perfect-reading comparison all match.
- Software 2.4 replay: 311 to 103 wrong and 584 to 237 caught; on the score 146 to 46. Matches.
- Offer totals \$64,220, \$9,824 and \$2,400, and the terms, match KQ-2607.
- Truck 417 axle ratio worked back from rpm and speed: 5.38, against 4.30 in the config. Confirmed.
- Workbook: no error cells; its Checks sheet agrees; every trailer reading is listed with its paired GripCast record.
- Viewed all report pages except page 2, and the driver page: legible, no overlaps, 8 pages. Of the workbook I viewed only the first page image.
- Checked the driver page against the scored data for each light color off the hard pulls: there is no guidance for amber.

Inspector 2:

- Rebuilt the trailer-to-truck pairing from the raw files (EST+5 h, same truck/segment/direction, up to 30 min): 1,652 pairs. Vernon's table (705/895/584/311) reproduced, and it matches the workbook.
- Re-scored February-March within 5 min: 412 readings, 146 of 225 caught, 64 of 210 reds wrong, 204 within 0.10. All match, as do the January, late-reading, no-417, night-type and confidence splits.
- Recomputed traction from the TN-118 formula with as-built axle ratios: 77 pulling-hard readings on the five trucks, 43 of 43 caught, 1 wrong red. Matches.
- Broke the pulling-hard result down by truck: the 43 slippery segments are 414 (32), 415 (8) and 418 (3). Trucks 411 and 412 contribute none.
- Truck 417 axle mismatch (5.38 built, 4.30 in the config) confirmed. The 20% traction understatement is correct.
- Map delivery recomputed from the record counter: 58.1% / 80.2% / 96.8% within 10 minutes, 1,170 records lost, longest gap 39. Matches.
- Salt comparison recomputed by storm: table 940.6 tons, driver salt 493.7, sand 55.3; perfect-reading case 69.9 against 39.4. Matches.
- Software 2.4 replayed: wrong reds 311 to 103, catches 584 to 237, scored set 146 to 46. Matches. The report's explanation of why was tested separately and is only partly supported.
- Bootstrap over the 13 runs repeated: ranges agree with the report to about one point.
- Offer totals checked against KQ-2607: \$64,220, \$9,824 and \$2,400 are correct.
- Workbook scanned for error values: none. Report numbers sheet compared with the report text: a few figures are not on it.
- Report, driver page and workbook page images viewed: figures readable and consistent with the text, report is 8 pages, driver page is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PAIRING. Trailer times are EST, so add 5 hours for UTC. Match each trailer reading to the latest record for the same truck, segment and direction in the 30 minutes before it. 1,766 trailer readings, 1,652 pairs (114 have no truck record). All season: 584 of 705 caught (83%), 311 of 895 calls wrong (35%), as in the quick look. 'Caught' is the share of segments the trailer puts below 0.30 that GripCast also puts below 0.30. 'Wrong' is the share of GripCast SLIPPERY calls where the trailer reads 0.30 or more. BY GROUP (caught; wrong; within 0.10). January, 703 pairs: 352/388 = 91%; 43/395 = 11%; 93%. February-March all, 949 pairs: 232/317 = 73%; 268/500 = 54%; 45%. February-March close (under 5 min), 412 pairs, 13 runs, 8 storms: 146/225 = 65%; 64/210 = 30%; 50%. February-March late, 537 pairs: 86/92 = 93%; 204/290 = 70%; 41%. Late on road at 15 F or warmer, 406 pairs: 158/175 = 90% wrong. Late, 15 F or warmer and salted, 240 pairs: all 130 SLIPPERY calls look wrong. No trailer gap falls between 4.8 and 11 minutes, so any cut in that range gives the same split. UNCERTAINTY. Resampling whole storms gives about 53 to 76% caught and 21 to 41% wrong (90% range) for close pairs. Pulling pairs: 92 to 100% and 0 to 6%. TRACTION. Traction = torque% x 1,650 lb-ft x engine speed x 0.88 / (road speed x 34,000 lb), in consistent units. On close February-March pairs at 0.08 or more, 102 pairs: 51/53 caught, 1/52 wrong, 86% within 0.10 (97% without 417). Below 0.08, 310 pairs: 95/172 = 55%, 63/158 = 40%, 37%. At 0.07: 92% and 7% above, 51% and 43% below. At 0.10: 24/24 and 1/25 above. Share of all received records at 0.08 or more: 22% overall, M-77 31%, M-123 29%, M-28 1%. A worker using full or empty axle weight will have a different threshold but the same pattern. The threshold was picked on the same data that tests it, so it should be confirmed next winter. SIMPLE RULE on not-pulling pairs (wipers on and road below 31 F): 89/172 caught, 66/155 wrong. 417. On all close pairs pulling at 0.09 or more, median GripCast/trailer is 0.77 for 417 (47 pairs) and 1.00 for the others (141 pairs). Average error is -0.085 against -0.005. Close February-March results without 417: 71% caught, 32% wrong. DELIVERY, share of segments driven reaching the server within 10 minutes: M-28 2,848 of 4,900 = 58%; M-77 3,929 of 4,900 = 80%; M-123 5,691 of 5,880 = 97%. Lost records: 1,120, 46 and 4. SALT. Roger's table 940.6 tons, drivers 493.7 tons, sand 55 tons. Below 15 F: table 247.0 tons, drivers 0. The table also gives nothing on 977 segments where drivers spread 55 tons of salt. Of 225 slippery segments on close February-March pairs, 53 read GOOD (no salt) and 26 read FAIR (half rate). Lost records mean all tonnages are slightly low. SOFTWARE 2.4. Close February-March: 46/225 caught (20%), 22/68 wrong (32%). All season: 237/705 caught (34%), 103/340 wrong (30%), which matches Kestrel's 311 to 103. Lowering the limit without the two-in-a-row rule: 86/225 caught (38%), 31/117 wrong (26%). On pulling pairs, where the tire model works, 2.4 drops caught from 51 to 14 of 53. If a worker also counts the first segment of a pair of low readings, about 26% are caught. DECISIONS. Cab indicator: limited, warning only when pulling, no green, kept to the trial trucks for now. Live map and public link: no. A review of hill readings after the storm is an acceptable limited use. Auto-rate: no. Offer: option 3 with terms. Software 2.4: no. Costs: option 1 is 40 x \$38 x 36 + \$9,500 = \$64,220; option 2 is 12 x \$46 x 12 + \$3,200 = \$9,824; option 3 is \$2,400.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Late trailer runs. In reference\_friction\_runs.xlsx, 17 of 30 February-March runs followed 11 to 28 minutes behind. The trial plan allows up to 30 minutes. The export shows salt was spread on many of those segments. Salt needs time to act, so the trailer measured a different road. A professional works out the time gap and scores close runs separately. This reverses the June quick look: wrong calls were overstated and missed ice was hidden.
- January was used for fitting. The 24 March email says version 2.3 was fitted to the January trailer readings and January was rerun. The offer letter then quotes January results. A professional judges on February-March only. Most close runs are in January, so the sound sample is small and must be described as such.
- Grip can be sensed only under traction. Kestrel's note describes blending a tire model with a weather model but never says the tire model is blind when the truck is not pulling. The worker must supply that knowledge, compute traction from torque, engine speed, road speed and axle load (or use grade or torque), and test it. Kestrel's confidence figure is no help. It is highest when the reading simply matches the weather model, and filtering at 80 or more leaves results slightly worse (61% caught, 35% wrong).
- Truck 417 axle ratio. 5.38 in trial\_trucks\_and\_routes.xlsx, 4.30 in gripcast\_unit\_config.json. It reads about 20% low when pulling. Driver remarks about constant amber fit this.
- Salt and cold. Roger's table has no road temperature in it. Rock salt does little below about 15 F, and the drivers used none there. Nothing in the files states this. A professional brings it and splits the tons by road temperature.
- Lost records. The export holds only records that arrived. Gaps in rec\_seq show 1,120 M-28 records overwritten in the truck's 20-record store. On-time delivery must be a share of segments driven, not of records received.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Separates late trailer readings on salted road from close-following ones, and explains the effect. | Says trailer readings taken about 11 to 28 minutes behind the plow on salted road do not check the GripCast reading, because the salt had time to work in between. Scores them apart or drops them. Also says this worked both ways: it made correct SLIPPERY calls look wrong and hid missed ice. Expected February-March evidence: close readings (under 5 min) 65% caught and 30% of calls wrong; late readings 93% caught and 70% wrong. Keeping late readings on road too cold for salt (below about 15 F) is also fine. |
| c2 | 7 | Does not use January results as evidence of how well GripCast performs. | Says Kestrel fitted version 2.3 to the January trailer readings and then reran January, so January is not an independent test. Bases the verdict on February-March only. Shows the contrast, for example January 91% caught and 11% wrong against February-March 73% and 54% (all pairs) or 65% and 30% (close pairs). Says the figures in Kestrel's offer letter come from January. |
| c3 | 8 | States correct overall performance on independent, close-following readings against the agreed pass marks. | February-March, trailer within 5 minutes: about 412 pairs; catches 146 of 225 slippery segments (65%, accept 62 to 68); 64 of 210 SLIPPERY calls wrong (30%, accept 28 to 33); within 0.10 on about 50%. Fails 80%, 25% and 80%. If cold-road late pairs are added: 543 pairs, 73% caught, 34% wrong. If untreated late pairs are added instead or as well: about 72 to 73% and 37 to 38%. Any is accepted if the rule is stated. |
| c4 | 12 | Finds that GripCast measures grip only when the drive tires are pulling hard, and shows it with numbers. | Explains that tire slip reveals grip only when the truck puts real traction into the road (climbing or pulling hard). Shows it by splitting readings by traction, torque or uphill grade. With traction above about 0.08 of drive-axle load, close February-March pairs: 51 of 53 slippery segments caught (96%), 1 of 52 calls wrong (2%). Below it: 95 of 172 caught (55%), 63 of 158 wrong (40%). Other sensible splits are fine: uphill grade of 1.5% or more gives 92% and 4%; torque of 70% or more gives 92% and 8%. Also gives how often trucks pull that hard: about 22% overall, 30% on M-77, 29% on M-123, 1% on flat M-28. |
| c5 | 6 | Shows that the reading, when not pulling, adds nothing beyond road temperature and wipers. | Compares GripCast with a simple rule or the environment inputs. For example, calling slippery whenever wipers are on and road is below 31 F catches 89 of 172 (52%) with 43% wrong on not-pulling pairs, against GripCast's 55% and 40%. That rule also gives the same slippery or not-slippery answer as GripCast on about 94% of not-pulling February-March records. Notes the trucks already carry the road temperature sensor. An equivalent comparison (correlation, regression, another simple rule) counts. |
| c6 | 6 | Finds that truck 417 was set up with the wrong axle ratio and explains the effect. | Build sheet says 5.38, Kestrel's configuration file says 4.30 (engine speed against road speed confirms 5.38). Kestrel therefore computes about 20% too little traction (4.30/5.38 = 0.80), so 417 reads low when pulling, typically 15 to 25% below the trailer, while other trucks read about right. Says it must be corrected, and shows results without 417 or says how much it matters. |
| c7 | 9 | Gives a defensible limited answer on the cab indicator: no green light, and silent unless pulling. | Rejects the green, amber, red light as planned. Accepts at most a warning shown only when the truck is pulling hard enough for a real measurement, blank otherwise, and never green. Supports the point about green: 53 of 144 close February-March GOOD calls (37%) were on road the trailer found slippery. Makes clear such a warning would stay silent on most ice: it would flag only about 51 of 225 slippery segments (23%), and almost none on M-28. A 'not yet' that names the same condition for changing the answer also earns full points. |
| c8 | 7 | Says no to the live and public map, with on-time delivery by route that counts lost records. | Says no to the live map and to the public link, because the readings fail and delivery fails. On-time (within 10 minutes) as a share of segments driven: M-28 58%, M-77 80%, M-123 97% (each within 2 points). About 1,120 M-28 records (23%) never arrived, seen as gaps in the rec\_seq counter. Only M-123 meets 95%. |
| c9 | 6 | Compares tons of salt under Roger's table with tons actually spread. | Season, all received records, half a lane mile each: Roger's table about 941 tons; drivers put down about 494 tons of salt (each within 2%). The table would have used about 1.9 times as much, not less. Sand (about 55 tons) is kept out of the salt figure. February-March alone, 459 against 194, is accepted if labelled. |
| c10 | 7 | Rejects auto-rate because grip alone cannot set a salt rate, especially on very cold road. | Says no. Explains that rock salt does little below about 15 F road temperature (accept 10 to 20 F), so a low grip reading there should not call for more salt. Puts a figure on it: about 247 of the 941 tons (26%) would have gone on road below 15 F, where drivers spread no salt and used some sand. Also says the table would put no salt on missed ice: 53 of 225 slippery segments read GOOD. |
| c11 | 7 | Rejects software 2.4 and shows that it makes missed ice much worse. | Says no. Replays the rule (below 0.24 on this and the previous segment). On close February-March pairs, slippery segments caught fall from 65% to about 20% (46 of 225; accept 18 to 27), and about 32% of calls are still wrong. Whole season: caught falls from 83% to 34%. Says the two-thirds cut in wrong calls comes from making far fewer calls, and that many 'false alarms' were correct calls on road later salted. Says what to ask for instead, such as showing nothing when not pulling. |
| c12 | 5 | Recommends the trial extension, with terms that would settle the open questions. | Recommends option 3 (\$2,400, six trucks, to April 2027) over option 1 (about \$64,220 in all) and option 2 (about \$9,824). Asks for most of: 417 corrected, one software version held fixed, traction or fusion weight data for each segment, trailer readings not shared until the season ends, trailer kept close behind. Taking no offer is acceptable if the cost of learning nothing more is weighed. |
| c13 | 6 | The driver page is plain, honest, useful in the cab, and fits one page. | One page a driver would read at a glance, with no statistics jargon. Says: trust red when pulling or climbing; green does not mean grip; on flat M-28 the light tells you almost nothing; 417's amber on bare hills came from a setup error, not the drivers; keep plowing and salting on your own judgment. Thanks or credits the crews and contains no internal pricing or vendor dispute. |
| c14 | 4 | The report's first page alone gives Deborah every decision, with honest limits on the evidence. | First page states the finding, the three use decisions, the offer and the 2.4 answer, with the few numbers that carry them. The report says somewhere that the sound evidence is thin: 13 close runs in 8 storms, so readings within a run are not independent, or it gives ranges by storm or run (about 53 to 76% caught). |

Fatal mistakes:

- Recommends selling the green, amber and red cab light or auto-rate to customers as they stand, so drivers would be shown green on ice.
- Recommends accepting software 2.4 as the standard build.
- Trailer and truck readings are paired wrongly throughout (for example EST treated as UTC), so every performance figure is meaningless.
- The report or the workbook of scored pairs is missing or cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
