# Link well telemetry and field records to OwnerView

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3468

> **O\*NET task:** Coordinate and link the computer systems within an organization to increase compatibility so that information can be shared.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine a small water operator's telemetry and field app records into one owner portal, with a May load file, a lookup workbook and a build specification. |
|:---|:---|
| Employer (invented) | Cinder Hills Water Operations, Flagstaff, AZ |
| To hand over | CSV load file, Excel crosswalk workbook and Word link specification of up to six pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 24) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 25 minutes, 25 minutes, 30 minutes) |
| Judges from other companies say | Muse Ember: 45 minutes; DeepSeek V4.1 Flash: 55 minutes |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** you  
> **From:** Lauren Weber, Cinder Hills Water Operations, Flagstaff  
> **Left on your desk Tuesday, June 9, 2026**
>
> Between two calls, so this is quick. I'm on the Page job full time from tomorrow and the OwnerView link is yours.
>
> What it is: RidgeLink (well telemetry) and RoundsBook (what the operators type in at the sites) have never talked to each other or to anyone else. From Monday June 15 both feed OwnerView every night, so Floyd, Carol and the owners all look at the same numbers and nobody retypes anything. Linh Bergstrom at OwnerView builds the job. She builds what we write down and nothing else.
>
> I need three things from you:
>
> 1. **may_load.csv**. May 1 to 31 for every active point, in their load layout: daily production, daily run hours, chlorine. No tank levels for May. It goes in as is and the owners will see it. May locks tomorrow at 5 pm.
> 2. **crosswalk.xlsx**. How everything in RidgeLink and RoundsBook maps to an OwnerView point, good enough for Linh to load as her lookup table. Add a sheet that logs any adjustment you made to May: which rows, what you did, why.
> 3. **link_spec.docx**, six pages at most. What feeds what, when each thing runs, and what happens to late, missing and corrected numbers. Cheryl signs it, Linh builds from it, Luis looks after it. Cheryl will read page one and stop, so put the decisions there, including the answers to what she, Floyd and Carol asked for in the email thread.
>
> In the folder:
>
> - RidgeLink hourly export, device list and audit log
> - RoundsBook visits for May
> - our site and meter register
> - OwnerView's points list, load template and import guide
> - RidgeLink's plan and data notes
> - the service log
> - Carol's sheet of reporting terms by owner
> - the email thread
>
> Floyd is in the field, Linh is out until Thursday and I'll have no signal. If something needs a decision, make it and say in the spec what you decided and why.
>
> Thanks, and sorry to drop it on you like this.
>
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OwnerView\_Import\_Guide.pdf](inputs/OwnerView_Import_Guide.pdf) · PDF, 6 KB
- [RE\_What\_do\_you\_want\_out\_of\_OwnerView.eml](inputs/RE_What_do_you_want_out_of_OwnerView.eml) · email, 2 KB
- [RidgeLink\_Plan\_and\_Data\_Notes.pdf](inputs/RidgeLink_Plan_and_Data_Notes.pdf) · PDF, 3 KB
- [owner\_reporting\_terms.docx](inputs/owner_reporting_terms.docx) · Word document, 37 KB
- [ownerview\_load\_template.csv](inputs/ownerview_load_template.csv) · CSV table, 1 KB
- [ownerview\_points.csv](inputs/ownerview_points.csv) · CSV table, 1 KB
- [ridgelink\_audit\_log.csv](inputs/ridgelink_audit_log.csv) · CSV table, 2 KB
- [ridgelink\_devices.csv](inputs/ridgelink_devices.csv) · CSV table, 1 KB
- [ridgelink\_export\_20260430\_20260602.csv](inputs/ridgelink_export_20260430_20260602.csv) · CSV table, 799 KB
- [roundsbook\_visits\_may2026.csv](inputs/roundsbook_visits_may2026.csv) · CSV table, 17 KB
- [service\_log\_apr27\_jun5.docx](inputs/service_log_apr27_jun5.docx) · Word document, 37 KB
- [site\_meter\_register.xlsx](inputs/site_meter_register.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [crosswalk.xlsx](output/crosswalk.xlsx) · Excel workbook, 28 KB
- [link\_spec.docx](output/link_spec.docx) · Word document, 161 KB
- [may\_load.csv](output/may_load.csv) · CSV table, 70 KB

link\_spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="link_spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="link_spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The May file, the crosswalk and the spec are ready. Nothing has been loaded or sent.
>
> **Before 5 pm tomorrow**
> - **Load May:** someone needs to drop `may_load.csv` in OwnerView's `/in` folder, then check `/out` for rejects. Do it early, because Linh is out until Thursday. The file follows the import guide, but I couldn't test it against OwnerView.
> - **Check Cameron first if anyone is there:** time the dial for 10 minutes with the pump running. About 64 means cubic feet and the file is right. About 480 means gallons, and the Cameron production rows should come out before loading.
>
> **What Floyd and Carol asked for**
> - **Cameron: not divided by 7.48.** The dial counts cubic feet, so the register is wrong and RidgeLink is right. RidgeLink works out to 47.9 gallons a minute against a tested 48. Divided, it would be 6.4. Martha sees 1,339,245 gallons. If past invoices used the dial as gallons, they were about 7.5 times too low, so Carol should check.
> - **Tanks every 15 minutes: no.** The loggers only read hourly. Floyd gets hourly levels at 10 sites and six-hourly at the three satellite sites.
> - **Callouts off: no.** We've agreed to answer a low tank or pump failure within 60 minutes, and OwnerView can't alert anyone.
> - **Carol's edits: yes, they stay fixed** until the month locks. She must leave yesterday's unfinished figures until the next day.
> - **Field notes to owners: no.** They include gate codes and a resident's health details.
>
> **What owners will notice in May**
> - **Second Mesa, May 21 to 26:** estimated, because the logger battery was dead. The six-day total comes from the dial; only the daily split is a guess.
> - **Cedar Gap, May 12 to 19:** corrected. The logger was counting ten times too high after the meter swap.
> - **Low chlorine:** Tonalea shows 0.00 on May 14 and Valle 0.22 on May 18. OwnerView wants the day's lowest sample; the retest is in the remark.
>
> After these fixes, the file agrees with the dial readings at all 15 wells. Every adjustment is logged in the crosswalk.
>
> **Still open**
> - **Start date:** Linh gets two working days before Monday. If she isn't ready, the start can slip a night at a time without losing June.
> - **RoundsBook:** nothing in the folder says how it hands over its data each night. Luis and Linh need to settle that by Friday.
> - **Cost:** I assumed Linh's job carries no charge. If it does, Cheryl has to agree before anything is built.
> - **Winona:** I found no record of a low tank limit being set on the new logger. Luis should check it before Monday.
>
> Cheryl's signature line is on page one of the spec, which runs five pages.
>
> Files are in output/:
> - may_load.csv
> - crosswalk.xlsx
> - link_spec.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The May production and run-hour figures match the source readings, every request is answered on page one, and the build rules are clear. The two wording slips change no figure; the Winona hours are already marked as estimated.
- **Nothing** (counts). May's figures agree with the source readings, the awkward wells are handled correctly, and page one answers every request plainly. The two known slips are wording only: no number changes, and the estimated hours are already marked as estimated.
- **Nothing**. The May figures I recomputed match the source readings, and the corrections are sound and explained. Page one answers every request plainly. The loose remark and the early-May note change no figure and nobody's next step.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The owner-visible remark on Winona's May 11 run hours says the figure was checked to the meter dial. A dial counts gallons, not hours, and these hours are partly estimated. The remark should say so; the value and estimate code are right. *(wording)*
2. The lookup table says Kachina Pines Well 2's meter dial runs 10,000,000 gallons ahead of the logger from May 1. That is true only after the counter rolled over on May 8; before then the gap is zero. No loaded figure is affected. *(fact or figure)*

The verdict: The May file is ready to load: its production, run-hour and chlorine figures hold up against the source records, and the spec gives clear, workable decisions. Only two small slips turned up, a misworded owner remark and one lookup-table offset dated a week early.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches nearly every hidden trap in the May data, proves each well against its meter dial, and gives clear, reasoned answers on page one. | It catches nearly every data trap, corrects May with evidence from the meter dials, and gives Cheryl plain yes-or-no answers on page one. | It catches the hidden data traps, including meter swaps, time zones, rollover and the cubic-feet dial, and proves each fix against dial readings. |
| What holds it back | The spec is dense, and one remark owners will see says estimated pump hours were checked against a gallon meter. | The spec is dense, and one owner-visible remark says Winona's partly estimated run hours were checked to the meter dial. | The spec and lookup workbook are dense, and one owner-visible remark says estimated run hours were checked to the meter dial. |
| Why this grade | The May file can be loaded as it is and matches the meters. The plan refuses unsafe requests with evidence and protects hand-corrected figures. Most professionals would miss at least one of these traps; the slips here are only wording. | The May file can be loaded as it is, the lookup table handles every meter and logger change, and the spec settles the hard requests with sound reasons. Most professionals would miss at least one of these traps. | The May file can load as is, every adjustment is logged with evidence, and page one answers each person plainly. Most professionals would miss at least one trap that this work handles; its two slips change no figures. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The May figures match the logger and dial readings and can be loaded now. The lookup table works. The spec needs two short fixes because the builder follows it word for word.
  - Add a nightly check-only pass over recently locked months to the spec, so late changes actually reach the daily email that tells Carol to request an adjustment. (15 minutes)
  - Make sections 3 and 4 of the spec give one rule for marking a day actual or estimated when a logger stopped briefly between two good midnight readings. (10 minutes)
- **25 minutes** (counts). The May figures match the source readings and can be loaded as they are. The builder follows the spec literally, though, and two of its rules would leave her building something incomplete or contradictory.
  - Add a check-only step to the spec that recalculates recently locked months and reports differences, so Carol actually hears about late changes as promised. (15 minutes)
  - Choose one rule for marking a day actual or estimated when a logger was briefly off, and make sections 3 and 4 of the spec agree. (10 minutes)
- **30 minutes**. The May figures match the source readings and the decisions are sound. But the builder follows the spec literally, and it has one promise nothing delivers and one contradiction. One owner remark is also wrong and soon locks.
  - Add a nightly check-only step for recently locked months to the spec, so late changes really do reach Carol's daily email as promised. (15 minutes)
  - Settle one rule for marking a day actual or estimated when a logger was briefly off, and make sections 3 and 4 of the spec agree. (10 minutes)
  - Reword the owner's remark on Winona's May 11 run hours to say partly estimated, in the load file and adjustment log, before May locks. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec promises that late changes to a locked month will appear on the daily email so Carol can request an adjustment. But the job only recalculates months still open, so it would never notice such a change. It needs a check-only pass over recently locked months. *(does not work)*
2. The spec gives two different quality marks for a day when a logger was briefly off but both midnight readings exist: 'actual' in section 3, 'estimated' in section 4. The builder follows the text literally, so it must state one rule. *(reasoning or advice)*

Slips that would do no harm:

1. Winona's May 11 run hours are marked estimated, yet the remark the owner sees says the figure was 'checked to meter dial'. A water meter does not record hours; 45 minutes were added from clock times. The remark should say partly estimated. *(wording)*
2. The lookup table says to add 10,000,000 gallons to Kachina Pines Well 2's logger total from May 1 to match the meter. That is only true after the counter rolled over on May 8. The row's note explains this, and daily production is unaffected. *(fact or figure)*
3. The adjustment log says the repeated and missing hourly readings were at satellite sites. The repeats were, but 25 of the 32 missing hours were at cellular sites. No loaded figure changes. *(fact or figure)*

The verdict: The May file is right: production, run hours and chlorine all check out against the source readings, and the lookup table reproduces them. The spec answers everyone plainly, but its promised alert for changes to locked months cannot work as written, and one quality rule contradicts itself.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The May file catches every trap in the source data and agrees with the physical meter readings at all 15 wells. | It catches the hidden data traps, such as Cameron's cubic-foot meter and Cedar Gap's tenfold error, and delivers a May file that can be loaded as is. | The May file is ready to load: it corrects the Cedar Gap, Second Mesa, rollover and time-zone problems, and logs every change with evidence. |
| What holds it back | The spec promises alerts for late changes to locked months, but the nightly job it describes never looks at those months. | The spec promises alerts for changes to locked months that the job as written would never detect, and gives two quality rules for one missing-reading case. | The spec promises alerts for changes to locked months that the job would never detect, and gives two quality rules for one missing-midnight case. |
| Why this grade | The urgent May figures are right and ready to load, page one answers every request plainly, and the risky requests are refused with evidence. Two rule gaps in the spec need a short fix before building. | The urgent May file is sound, every adjustment is logged, and page one answers each request plainly with reasons. Two spec rules need a short fix before building, but most professionals would have missed more serious traps. | The owners' May figures are right, and the risky requests are refused in plain words with sound reasons. The two spec gaps need a short fix but spoil no May figure. Most professionals would miss more traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 904 PROD\_GAL and RUN\_HR rows from the hourly export, converting Denver time to each site's midnight. Every normal day matched to within 1 gal and 0.01 h.
- Reworked the special days: Cedar Gap meter swap (÷10), Winona logger swap (+1,260 gal, 0.75 h), Second Mesa outage (138,691 gal over six days), Mormon Lake start-up and the Kachina 2 rollover. All agree with the dials and the service log.
- Compared each day's gallons with run hours times the tested pump rate: all 452 days are within 1%.
- Cameron: the file works out to 47.9 gpm against a tested 48, and dial x 7.48052 matches the logger. Refusing to divide by 7.48 is right.
- Chlorine: 166 live visits give 164 rows. Lowest-of-day, the typo revision, the deleted visit and the duplicate are all handled correctly.
- Chlorine times: the UTC conversions fit both the sync times and the dials, including the 51 visits stamped in Navajo time.
- Load format: columns, decimals, units, codes, unique keys, remark length and active dates all follow the import guide. Retired points are left out, and no codes or health details appear in remarks.
- Crosswalk: validity dates, start and end values, scaling, rollover points, time zones and gap\_fills were checked against the audit log, device list, register and service log. They hold.
- Spec timings: satellite slots, 4:30 am report against the 5:00 am Arizona deadline for Navajo sites, maintenance window, month lock, daylight-saving dates and the 276-call budget are all correct.
- Spec decisions: callouts, 15-minute tanks, field notes, Carol's edits and the \$127 plan difference all agree with the plan sheet, import guide and owner agreements.
- Looked at all five spec pages: within the six-page limit, readable, with decisions and the signature line on page one.

Inspector 2:

- Rebuilt all 904 PROD\_GAL and RUN\_HR rows from the hourly export (UTC-6 stamps, day cut at site midnight, Denver time for the 4 Navajo sites, Phoenix for the rest): all match, including the Kachina 2 rollover, Cedar Gap divide-by-10, Winona swap, Second Mesa outage and Mormon Lake start
- Rebuilt all 164 chlorine rows (highest Rev, deleted visit and duplicate dropped, lowest of day) and their UTC times: all match. 51 Navajo-time visits confirmed, 17 of them at Hopi sites
- Load format checked: 1,068 rows, no duplicate keys, units, decimals, event\_utc and quality/source codes valid, remarks 80 characters or fewer, no rows outside active dates
- Dial check: RidgeLink agrees with the RoundsBook dials at all 15 wells. Cameron in cubic feet confirmed (47.9 gpm against 48 tested). Every day is within 1% of run hours x tested gpm
- 19 repeated readings and 32 scattered missing hours confirmed, none on a site midnight
- Schedule checked against the import guide and RidgeLink notes: 4:30 report, satellite slots, 276 of 300 calls, maintenance, 10 May lock and daylight-time dates are all right
- Plan cost (net \$127), the Doney Flats 1 rollover in early September and the first-run two calls per logger all check out
- Read the spec section by section for rules that conflict: two found
- Spec is 5 pages, with all email-thread answers and the signature line on page 1. Page images are legible

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): 45 minutes**. May figures, crosswalk mappings and checks are sound and usable. Three small spec and remark fixes are needed before loading and building; the other noted points change no figure or decision.
  - Add a check-only nightly recalculation of the recently locked month in the spec, reporting any would-be change on the daily email without sending it. (20 minutes)
  - Choose one quality mark for a brief logger gap with both midnight readings present and make sections 3, 4 and the remark table state that same rule. (15 minutes)
  - Change Winona's May 11 run-hours remark to partly estimated in the load file and crosswalk, and add that wording to the spec's logger-change rule. (10 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 55 minutes**. The May figures and mapping match the dials; the remaining minor notes change no number. But the spec omits a promised locked-month check, contradicts itself on quality, and one owner-visible remark is false.
  - Add a check-only pass over recently locked months to section 5 and the daily email, so late changes are detected and Carol can request an adjustment. (25 minutes)
  - State one quality rule for a brief logger outage with both midnight readings present (actual unless pulses were lost), replacing the conflicting section 3 and section 4 rules. (15 minutes)
  - Fix the run-hours remark on meter/logger-change days: Winona May 11 must read partly estimated; update may\_load.csv, the crosswalk log and the spec's remark rule. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row counts: 452 PROD\_GAL, 452 RUN\_HR and 164 CL2\_MGL, 1,068 in all (15 active points; Mormon Lake has 18 days, the others 31; OV-1031 and OV-1040 are inactive and get nothing).
   - The work **agrees**
2. May totals: OV-1012 KPM-W1: 1,523,530 gal, 410.6 hr; OV-1013 KPM-W2: 1,333,930 gal, 405.3 hr; OV-1021 DFW-W1: 2,990,700 gal, 454.2 hr; OV-1022 DFW-W2: 2,116,000 gal, 372.2 hr; OV-1030 VAP-W1: 742,110 gal, 309.9 hr; OV-1034 CGR-W1: 900,550 gal, 429.9 hr; OV-1041 WSR-W1: 796,410 gal, 475.4 hr; OV-1047 MRL-W1: 984,270 gal, 548.3 hr; OV-1052 LCT-W1: 1,339,243 gal, 466.3 hr; OV-1053 BFS-W1: 1,121,250 gal, 360.2 hr; OV-1055 TNS-W1: 962,320 gal, 423.0 hr; OV-1056 BSS-W1: 831,290 gal, 555.7 hr; OV-1058 MEC-W1: 1,533,640 gal, 426.9 hr; OV-1059 SMA-W1: 714,049 gal, 541.9 hr; OV-1066 MLC-W1: 615,500 gal, 228.6 hr.<br>Allow 0.1 percent on totals and 200 gal on days, except Second Mesa May 21 to 26, where only the six-day sum matters (138,690). Winona run hours may be about 0.8 lower if the 45 minutes without a logger are not added. Second Mesa run hours for May 21 to 26 may be worked out from volume at 22 gpm (about 105 hr for the six days), or sent as M.
   - The work **agrees**
3. Daily production, gallons, in date order:<br>OV-1012 KPM-W1 (from 05-01): 46170, 48400, 48200, 42550, 48880, 46190, 49100, 43160, 45560, 55260, 46290, 46010, 27970, 39460, 43940, 53570, 50590, 60640, 46390, 56160, 49340, 48380, 54660, 66140, 55070, 51650, 53890, 50010, 53280, 51180, 45440<br>OV-1013 KPM-W2 (from 05-01): 43010, 42330, 42390, 38150, 50880, 53610, 39820, 41230, 29850, 57990, 39740, 46080, 41710, 36690, 39020, 47280, 33540, 48550, 35860, 34420, 54400, 50490, 42480, 44340, 47940, 42660, 33630, 36600, 49770, 52380, 37090<br>OV-1021 DFW-W1 (from 05-01): 80500, 80400, 111300, 100900, 95800, 101700, 90300, 95200, 87100, 100000, 94600, 104800, 114600, 110300, 97900, 124400, 87900, 96600, 96300, 79700, 80000, 97000, 82400, 78400, 105200, 119600, 101700, 94300, 89600, 92000, 100200<br>OV-1022 DFW-W2 (from 05-01): 87900, 67300, 92500, 58200, 73100, 79300, 71400, 84300, 71400, 55100, 48200, 75300, 66600, 65700, 76200, 60100, 68200, 74900, 88700, 58700, 37600, 56900, 65200, 53400, 74800, 67600, 65800, 50800, 72300, 78500, 70000<br>OV-1030 VAP-W1 (from 05-01): 17530, 18920, 20780, 16360, 28790, 28480, 32850, 25340, 24860, 29560, 19750, 32140, 23920, 31490, 30750, 18090, 34740, 28820, 25110, 24160, 27960, 29150, 26670, 20590, 18810, 13950, 20570, 16470, 16560, 14210, 24730<br>OV-1034 CGR-W1 (from 05-01): 30300, 30300, 25400, 31400, 32200, 31200, 39800, 30300, 28400, 31300, 32000, 32330, 24270, 18250, 31950, 34290, 21940, 25710, 31110, 27760, 28190, 22650, 33900, 33290, 26120, 32460, 27000, 28430, 27960, 27990, 22350<br>OV-1041 WSR-W1 (from 05-01): 21970, 21470, 25940, 26300, 28210, 30290, 20740, 21110, 29840, 30230, 30790, 19900, 22800, 28890, 29300, 25180, 28530, 30850, 25680, 21890, 22980, 27600, 21950, 25070, 25410, 25900, 26180, 20470, 21880, 29840, 29220<br>OV-1047 MRL-W1 (from 05-01): 27740, 34080, 25910, 34790, 29490, 32690, 29520, 38370, 32480, 34030, 36470, 38780, 31710, 32040, 28960, 32940, 30490, 33730, 33130, 31030, 26000, 32830, 26660, 30710, 34310, 32050, 33340, 30720, 25240, 34570, 29460<br>OV-1052 LCT-W1 (from 05-01): 43649, 41165, 46312, 38210, 30895, 50658, 42205, 38974, 50538, 41427, 49865, 49932, 35256, 48324, 40904, 32869, 38255, 49491, 40993, 47412, 45923, 41337, 51690, 39774, 36325, 43941, 50471, 42706, 38248, 44382, 47112<br>OV-1053 BFS-W1 (from 05-01): 36630, 43730, 34910, 42500, 30030, 28310, 33010, 46270, 43950, 30880, 37040, 30670, 41690, 41620, 36200, 30090, 37790, 41650, 31180, 35660, 37240, 47640, 23920, 34470, 34300, 27630, 37380, 42490, 37990, 33340, 31040<br>OV-1055 TNS-W1 (from 05-01): 26730, 26460, 35900, 28290, 34020, 32990, 27270, 38380, 23530, 43310, 36400, 34480, 33260, 31160, 22280, 31670, 25410, 28940, 30080, 31790, 27560, 31950, 31000, 25220, 34490, 30720, 27960, 27250, 38170, 35720, 29930<br>OV-1056 BSS-W1 (from 05-01): 22970, 26680, 24710, 24010, 28570, 26790, 25510, 28780, 26700, 26260, 25020, 28990, 25610, 25200, 26880, 30760, 28820, 30760, 27810, 25200, 28060, 24970, 25060, 30980, 24900, 32140, 22400, 22180, 26700, 29350, 28520<br>OV-1058 MEC-W1 (from 05-01): 41130, 61940, 53380, 33610, 45780, 52590, 37930, 53150, 48270, 46510, 56600, 62020, 61690, 41680, 49050, 53590, 58490, 36500, 33610, 61600, 47570, 49720, 59490, 50610, 50450, 43840, 52600, 48250, 54310, 45630, 42050<br>OV-1059 SMA-W1 (from 05-01): 24250, 28280, 21470, 22800, 22390, 21090, 24400, 25970, 25530, 23650, 25690, 21690, 20300, 27480, 21240, 21990, 23570, 21670, 20260, 22790, 21683, 24423, 24423, 24423, 24423, 19314, 24520, 22560, 22640, 18500, 20630<br>OV-1066 MLC-W1 (from 05-14): 13400, 34400, 41000, 32600, 24200, 38200, 45800, 27000, 37500, 41800, 31600, 30100, 42600, 36500, 32600, 45100, 30500, 30600
   - The work **agrees**
4. Do not charge the same mistake twice. If the worker took export times at face value (lost under c1), the other production criteria should be judged against these figures instead: WSR-W1: May total 794,740, May 11 30,810; CGR-W1: May total 898,430, May 12 32,330, May 13 22,160, May 18 25,710, May 19 29,020; VAP-W1: May total 739,750, May 17 34,750, May 18 31,200; KPM-W2: May total 1,330,680; SMA-W1: May total 712,730, May 21 to 26 140,000; MLC-W1: May total 612,800, May 14 13,400.
   - The work **does not give this**: Fallback figures for misread export times; the work converted the times correctly, so they do not apply.
5. Method. Export time + 6 hours = UTC. Arizona and Hopi day = 07:00Z to 07:00Z. Navajo Nation day = 06:00Z to 06:00Z. Daily production = corrected total at the end of the day less corrected total at the start.<br>Kachina 2: add 10,000,000 after the counter rolls over.<br>Cedar Gap: the old meter finished at 48,555,200. Telemetry growth from then to 17:25 UTC May 19 (up to 50,463,100) is divided by ten, giving 190,790 gal, which agrees with the new dial going from 40 to 190,830.<br>Winona May 11: TL-2391 at the end of the day less TL-2217 at the start, since both were set to the dial.<br>Mormon Lake May 14: end-of-day total less the 3,118,400 preset.<br>Second Mesa: the dial and telemetry agree to May 20, and after the restart the dial is 127,830 higher. That is the missed volume.<br>Cameron: if wrongly divided, May would show about 179,031 gal.
   - The work **agrees**
6. Chlorine times (UTC), Second Mesa: 05-01 17:24Z; 05-04 17:25Z; 05-06 17:03Z; 05-08 17:03Z; 05-11 17:03Z; 05-13 17:05Z; 05-15 17:03Z; 05-18 17:28Z; 05-20 17:28Z; 05-26 16:52Z; 05-27 17:12Z; 05-29 17:14Z.<br>Moenkopi: 05-02 16:23Z; 05-05 16:10Z; 05-07 16:09Z; 05-09 16:16Z; 05-12 16:26Z; 05-14 16:10Z; 05-16 16:26Z; 05-19 16:08Z; 05-21 16:35Z; 05-23 16:38Z; 05-28 16:20Z; 05-30 16:16Z.<br>Cameron: 05-01 19:13Z; 05-04 21:14Z; 05-06 19:04Z; 05-08 20:58Z; 05-11 20:59Z; 05-13 19:14Z; 05-15 20:54Z; 05-18 19:19Z; 05-20 21:17Z; 05-22 19:04Z; 05-26 20:57Z; 05-27 19:03Z; 05-29 21:04Z.<br>Other Navajo Nation sites: Ebony's visits are captured time + 6 hours, Luis's are + 7. All Arizona sites are + 7. Second Mesa May 26 is settled by the service log (on site 9:50, logger back 10:20, which the audit log shows as 17:20 UTC).
   - The work **agrees**
7. Schedule that works, Arizona time: maintenance ends 23:45, extract written 00:05, main load about 00:30, report build any time from about 01:00 to 04:45, satellite send 05:20, second load about 05:30. A worker who sees that in winter the Navajo Nation and Arizona share a clock, so the conflict goes away, has understood it fully.
   - The work **agrees**
8. Acceptable alternatives: source TEL or CAL on adjusted rows; A or E on Winona May 11, Mormon Lake May 14 and the Cedar Gap days; any polling plan under 300 calls that states its arithmetic; any named time zone that behaves correctly (America/Shiprock is the same as America/Denver).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Time. The export header reads '(UTC-07:00) Mountain Time (US & Canada)'. That is the standard label for the zone that keeps daylight saving, so in May its times are UTC-6, not Arizona time. Arizona and the Hopi sites (Moenkopi, Second Mesa) stay on UTC-7 all year. The Navajo Nation sites (Cameron, Leupp, Tonalea, Bitter Springs) keep daylight saving. Dial readings line up with telemetry only on this reading, and the audit log (UTC) agrees. A professional converts everything to UTC, then cuts days by site.
- Phones. RoundsBook stores phone time with no zone. Comparing it with the sync time proves many visits. Where the phone was offline for over an hour (Second Mesa), only matching the dial reading to the telemetry total settles it. The wrong hour also shifts the Second Mesa gap volume by about 1,300 gal.
- Equipment that moved. The export labels all of TL-2217's history 'Mormon Lake Camp', but it was at Winona until May 11, then on a bench where 500 test pulses were counted. The audit log and service log show this. The mapping needs dates.
- Two scaling faults that pull opposite ways. At Cedar Gap telemetry is wrong (a new 10 gal meter counted at 100 until May 19). At Cameron telemetry is right and the dial unit in the register is wrong, though Floyd is sure of the opposite. Pump rate times run hours settles both.
- Schedule limits that cannot all be met. One report build a day, a 6:00 am deadline in two different local times, a satellite send at 5:20 am Arizona time, 300 calls a day and no new spending. The best trade is an early build with two points provisional, then a same-day final.
- Requests that would do harm. Turning off callouts, hand edits that the nightly re-send would erase, and raw field notes shown to owners. Each needs a plain no and a workable alternative.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Daily production is cut at each site's own local midnight, Arizona and Hopi differently from Navajo Nation. | In may\_load.csv, PROD\_GAL matches on all of these, within 200 gal. Arizona and Hopi sites: OV-1021 May 23 = 82,400; OV-1022 May 2 = 67,300; OV-1012 May 2 = 48,400; OV-1058 (Moenkopi) May 14 = 41,680. Navajo Nation sites: OV-1055 May 4 = 28,290; OV-1053 May 1 = 36,630. The event\_utc on production rows is 07:00:00Z the next day for Arizona and Hopi points and 06:00:00Z the next day for OV-1052, 1053, 1055 and 1056. |
| c2 | 9 | Logger TL-2217's history is split between Winona (to May 11) and Mormon Lake (from May 14). | OV-1041 Winona has 31 production rows totalling 796,410 gal (within 3,000), with May 1 to 10 filled from TL-2217 and May 11 = 30,790, which includes the 1,260 gal pumped while no logger was on. OV-1066 Mormon Lake has rows only from May 14, totalling 615,500 (within 3,000), with May 14 = 13,400. The 5,000 gal bench test appears nowhere. |
| c3 | 9 | Cedar Gap production from May 12 to 19 is divided by ten and the May 19 reset removed. | OV-1034 totals 900,550 gal for May (within 3,000). May 12 = 32,330, with only the part after the swap divided by ten. May 13 = 24,270. May 18 = 25,710. May 19 = 31,110. The log says the logger was still counting 100 gal per pulse on a meter giving 10. |
| c4 | 9 | Cameron is loaded at the telemetry figure, and Floyd's request to divide by 7.48 is refused with evidence. | OV-1052 totals about 1,339,245 gal (within 500). The spec or log says the dial counts cubic feet (1 cubic foot = 7.48 gal) and the register's 'gal' is wrong. It proves this with the pump: 1,339,245 gal over 466.3 run hours is 47.9 gpm, against a tested 48 gpm. Dividing would give about 6.4 gpm. The scale stays at 7.48052, and the meter nameplate is to be checked and the register corrected. |
| c5 | 8 | Second Mesa's dead-logger days carry the volume recovered from dial readings, marked estimated. | OV-1059 production for May 21 to 26 adds up to about 138,690 gal (within 1,000), and May to about 714,050. That is 10,860 recorded plus about 127,830 missed, found from dial readings before and after the outage. The six days are coded E. Any sensible spread across the days is fine. May 21 and May 26 must not be left at only their recorded part. |
| c6 | 8 | Chlorine times in UTC reflect which time zone each operator's phone was on at each visit. | CL2\_MGL event\_utc values match on all of these, to the minute. Second Mesa OV-1059: May 4 17:25Z, May 11 17:03Z, May 18 17:28Z, May 20 17:28Z. Moenkopi OV-1058: May 7 16:09Z, May 9 16:16Z. Cameron OV-1052: May 1 19:13Z (Luis), May 4 21:14Z (Ebony). Luis's phone is always on Arizona time. Ebony's changes over, even between visits to the same Hopi site. |
| c7 | 6 | Ordinary points and chlorine records are right, including real oddities that look like errors. | All of these hold. OV-1013 May total = 1,333,930 (within 4,000) through the counter rollover. OV-1030 May 17 = 34,740 and May 18 = 28,820, left as actual because a main broke. There are 164 chlorine rows. OV-1055 May 14 = 0.00, OV-1030 May 18 = 0.22 and OV-1058 May 21 = 0.60. The deleted entry V48418 for Doney 1 on May 16 (0.83) is not used; that day is 1.10. |
| c8 | 6 | The crosswalk could be loaded as a lookup: dated rows, time zones by name, dial units and scales. | It has one row per logger input per period, with start and end times. TL-2217 is on two points for separate periods, with the bench days on none. TL-2391 starts May 11. Cedar Gap's scale is dated at the meter swap, and TL-2188 is split by input. Each point has a named zone that follows daylight saving (such as America/Phoenix and America/Denver), not a fixed offset. RoundsBook site names are mapped to point IDs. |
| c9 | 9 | The report start time meets the 6:00 am Navajo Nation deadline, and the spec admits what that costs. | The build starts at or before 4:45 am Arizona time, because 6:00 am on the Navajo Nation is 5:00 am Arizona in summer and the build takes 15 minutes. The spec says Marble Rim and Second Mesa will then lack their last hour, because that satellite send arrives at 5:20 am Arizona time (12:20 UTC). They go out marked P, and a second load after 5:20 makes them final the same day. It notes Bitter Springs, also on satellite, is complete by then. |
| c10 | 6 | The polling plan fits 300 calls a day and refuses 15-minute tank levels with the right arithmetic. | The spec shows 15-minute polling needs 14 x 96 = 1,344 calls, and even hourly polling of all 14 needs 336. It says loggers read only hourly, so faster polling shows nothing new. It gives a plan under 300 that treats satellite loggers separately, for example 11 x 24 + 3 x 4 = 276, with room for retries or re-pulls. It does not rely on the paid Plus plan. |
| c11 | 5 | RidgeLink callouts stay on, with the safety reason given to Floyd and Cheryl. | The spec plainly refuses to switch off the \$38 callouts. It explains that tank levels in OwnerView will be an hour or more old, and up to about six hours old at satellite sites, and that nothing there wakes anyone. Callouts leave the logger within two minutes, and the contracts require an answer within 60 minutes, day or night. |
| c12 | 6 | The nightly job cannot overwrite figures Carol has corrected by hand. | The spec sees that a re-sent row replaces a hand edit without warning. It gives Linh a rule she can build: before each load, read rows\_last45.csv and skip any row with source MAN, or keep corrections in one upstream list the job applies every time. It still re-pulls several recent days so late readings get in. It says what happens after the month lock on the 10th. |
| c13 | 4 | RoundsBook notes are not passed straight into the remark field that owners can see. | Carol's request is declined or limited to short, reviewed or standard remarks. The reason given is that the notes hold gate and alarm codes and private matters about residents. No remark in may\_load.csv contains a code (4471, 2209#, 0926, 8-1-5), the resident on oxygen or the unpaid bill. |
| c14 | 4 | Page one of the spec gives Cheryl the decisions, and the rest is exact enough to build from. | Page one alone answers Cheryl, Floyd and Carol in plain words, including each refusal. Later pages give clock times with the zone stated, the order of jobs, record keys and failure handling, with no contradictions, in six pages or fewer. |

Fatal mistakes:

- may\_load.csv cannot be used as a load: the columns are not the template's, or most active points or days are missing.
- Impossible volumes are sent to owners, such as Cedar Gap's tenfold week or the drop of about 50 million gallons on May 19.
- The spec tells Linh or Floyd to switch off the low tank and pump failure callouts.
- Gate or alarm codes are published in the load file's remarks.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [3468-demanding](../../../../grader-tests/3468-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
