# Prepare Harbeck Foods' July transportation report

[All jobs](../../../README.md) › [Management](../../README.md) › [Transportation, Storage, and Distribution Managers](../README.md) › everyday assignment for O\*NET task 21359

> **O\*NET task:** Implement specific customer requirements, such as internal reporting or customized transportation metrics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a glass container maker's first monthly delivery performance workbook for a food customer, using the customer's own metric definitions, template and cause codes. |
|:---|:---|
| Employer (invented) | Corrigan-Lathrop Glass Container Corp., Toledo, OH |
| To hand over | Excel workbook (customer's seven-tab report, live formulas) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Matthew Baker, Manager, Customer Transportation  
> **From:** Cynthia Alvarado, Director of Distribution  
> **Cc:** Wei Murray, Ravi OBrien  
> **Date:** August 5, 2026  
> **Subject:** Harbeck Foods, first STR-1 report (July)
>
> Harbeck's new transportation reporting requirements (TL-114 Rev C) took effect July 1. The first monthly report is due to Ngozi Le on August 10. I want the finished workbook on my desk by end of day Friday, August 7.
>
> Prepare the July STR-1 in Harbeck's template, all seven tabs, as one Excel file named the way TL-114 asks. It goes to Harbeck as you hand it to me, so it must be complete and clean.
>
> Please hold to the following.
>
> 1. Use Harbeck's definitions, not ours. Our own scorecard counts on-time differently, and I do not want its numbers in this report.
> 2. Summary, By Plant and By Lane must calculate by live formula from the Load Detail and Dunnage tabs. So must the Y/N, turn and CO2e columns on those two tabs. Wei's group will run August by replacing the July rows, and I do not want the arithmetic redone by hand.
> 3. Every exception carries Harbeck's cause code and an explanation written for their plant managers. Do not paste in dispatch notes.
> 4. Corrective actions are limited to what Ravi's email says has been agreed. Use the owners and dates he gives.
> 5. Nothing internal goes out: no linehaul, no fuel surcharge, no remarks about carriers' rates or contracts.
>
> You have TL-114, the blank template, the TMS extract, Harbeck's portal receipts for the period, the dunnage pickup log and Ravi's email on the July misses.
>
> Send me the workbook only. I do not need a cover note.
>
> C. Alvarado  
> Corrigan-Lathrop Glass Container Corp., Toledo

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dunnage\_pickup\_log\_2026.xlsx](inputs/Dunnage_pickup_log_2026.xlsx) · Excel workbook, 8 KB
- [Harbeck\_TL-114\_RevC\_Transportation\_Reporting.pdf](inputs/Harbeck_TL-114_RevC_Transportation_Reporting.pdf) · PDF, 8 KB
- [Harbeck\_portal\_receipts\_2026-07.csv](inputs/Harbeck_portal_receipts_2026-07.csv) · CSV table, 36 KB
- [RE\_Harbeck\_July\_misses.eml](inputs/RE_Harbeck_July_misses.eml) · email, 3 KB
- [STR-1\_template\_RevC.xlsx](inputs/STR-1_template_RevC.xlsx) · Excel workbook, 12 KB
- [TMS\_Harbeck\_loads\_2026-07.xlsx](inputs/TMS_Harbeck_loads_2026-07.xlsx) · Excel workbook, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STR1\_60418\_2026-07.xlsx](output/STR1_60418_2026-07.xlsx) · Excel workbook, 65 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The July STR-1 is finished: all seven tabs in Harbeck's template, named as TL-114 asks. It covers 244 loads. Three metrics missed target.
>
> | Metric | Result | Target | Status |
> |---|---|---|---|
> | M2 On-time, net | 93.2% (220 of 236) | 95.0% | Missed |
> | M3 In full | 98.4% | 98.0% | Met |
> | M4 On time and in full, net | 91.9% (217 of 236) | 94.0% | Missed |
> | M5 Damaged pallets | 0.11% | 0.25% | Met |
> | M6 ASN on time | 97.1% (237 of 244) | 98.0% | Missed |
> | M7 Dunnage pickups | 97.0% (32 of 33) | 95.0% | Met |
>
> - **By plant:** Bloomington (87.5%) and Seymour (92.2%) missed M2.
> - **Exclusions:** Eight late loads are left out of the net figures: four C1, two C2 and two F1 with closure numbers. All 27 exceptions are coded and explained.
>
> **Check before it goes out**
> - **Prepared by and date:** I entered Matthew Baker and 08/07/2026. Change the date if it goes out Monday.
> - **One owner per entry:** Harbeck wants a single owner for each corrective action, but Ravi's email splits some. I named the owner of the main action and put the other person in the text.
> - **Carrier names:** Tab 7 names the carriers when giving causes and actions. Nothing on rates, cover cost or the bid appears.
> - **No agreed action:** Ravi's email gives none for the July 8 rain delay to Holland (load 2614631). It is counted, and I added no action for it.
>
> **For Wei in August**
> - **What to replace:** Paste over the input columns on tabs 4 and 6 and change the reporting month. Cause codes, explanations and corrective actions are still typed by hand.
> - **Added column:** I added "PO lines below ordered count" at the right of Load Detail, because Harbeck judges in-full by PO line. It needs filling each month.
> - **Warnings:** A red line appears above the table on tabs 3 to 6 for an unlisted lane, a date outside the month, or a missed load with no cause code.
>
> I checked the formulas against a separate calculation and with changed test data, using LibreOffice. I did not have Excel, so open it there once before sending.
>
> The file is `output/STR1_60418_2026-07.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The loads, times and pallet counts match the source records, and the results follow Harbeck's rules. The three delays not described in entry 1 are counted there by cause and explained on the Exceptions tab.
- **Nothing** (counts). Every load and headline figure matched my recalculation from the source files, formulas are live and nothing internal shows. The three delays not explained in corrective action entry 1 are each explained on the Exceptions tab.
- **Nothing**. Rechecking all 244 loads against the source records matched every figure. Formulas are live and nothing internal leaks. The three delays only counted in corrective action entry 1 are each explained on the Exceptions tab.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The corrective action tab says all 16 late or early loads are explained in entry 1, but that entry explains only 13. The two traffic or weather delays and one brake failure are just counted there; their causes should be stated. *(missing)*

The verdict: The report is accurate and ready to use: every load, metric and exclusion matches the source files, the formulas are live, and nothing internal leaks out. Its one flaw is a corrective action entry that leaves three of 16 missed loads unexplained.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Applies Harbeck's own rules correctly throughout, including time zones, appointment changes, exclusions and receipt revisions, with live formulas that will carry into August. | Every metric matches an independent recalculation from the source files, including time zones, rescheduled appointments, exclusions and revised receipts, all by live formula. | Every headline count matches the source files under Harbeck's own definitions, and live formulas let next month's rows drop straight in. |
| What holds it back | Corrective action entry 1 counts the two traffic or weather delays and one brake failure but never states their causes. | The all-plants on-time corrective action counts 16 loads but explains the cause of only 13, leaving two traffic or weather delays and a breakdown unexplained there. | The first corrective action entry counts 16 late or early loads but leaves three of them (traffic, weather, brake failure) without a stated cause. |
| Why this grade | The figures hold up, all seven tabs are complete, the explanations are plain and nothing internal leaks. Most professionals would slip on at least one of the hidden traps; this has only a small gap in one entry. | The customer's tricky counting rules are applied correctly to all 244 loads, next month's data can be dropped in, explanations are plain, and nothing confidential leaks. The one gap is small and covered elsewhere in the workbook. | I recalculated the loads from the raw files and all 244 matched. The traps were avoided, explanations are plain, nothing confidential leaked, and only agreed actions appear. Most professionals would slip somewhere on this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loads, quantities and late-load causes match the source records, and nothing confidential appears. Three one-off delays lack a sentence in one entry, but they are counted there by cause and explained load by load on another tab.
- **Nothing** (the middle answer). Every load matches the source records, and the results and exclusions follow the customer's rules. Three late loads lack a sentence in one entry, but their causes are counted beside it and explained elsewhere in the workbook.
- **Nothing**. I rebuilt the load list and late, short and excluded loads from the source records, and they matched. Three loads lack a sentence in the first action entry, but their causes are counted beside it and explained elsewhere.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On tab 7, add the brake failure, the Hammond traffic delay and the Jackson rain delay to entry 1's cause text, so all 16 loads are explained and entry 2's reference holds.
- **10 minutes** (counts). On the Corrective Action tab, add the brake failure, traffic delay and rain delay to entry 1's cause text, and note the brake repair, so entry 2's reference holds true.
- **10 minutes**. Add the brake failure, Bloomington traffic delay and Holland rain delay to the first entry's cause text, note the brake repair, and check all 16 loads are covered.

### Confirmed mistakes

Mistakes that matter:

1. The first corrective action entry counts 16 late or early loads but explains only 13, omitting a brake failure, a traffic delay and a rain delay. The second entry says all 16 are explained there. Harbeck requires each entry to state the cause. *(missing)*

The verdict: The report's figures, exclusions, cause codes and live formulas all match the source records, and nothing internal leaks out. One gap needs fixing before it goes to Harbeck: the main on-time corrective action entry leaves three of its 16 missed loads unexplained.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | All 244 loads, appointments, time zones and revised receipts match the source files, and every summary figure calculates live from them. | Applies Harbeck's on-time, time-zone, reschedule and receipt-revision rules correctly to all 244 loads, with live formulas Wei's group can reuse in August. | Every load, on-time, in-full and shipping-notice result I recomputed from the source files matched, and the formulas are live and reusable for August. |
| What holds it back | The first corrective action entry counts 16 missed loads but describes causes for only 13, while the second says all 16 are explained there. | The first corrective action counts 16 missed loads but explains only 13, leaving out the brake failure, traffic delay and rain delay. | The first corrective action counts 16 missed loads but explains only 13, leaving out the brake failure, traffic delay and rain delay. |
| Why this grade | The customer's tricky rules are applied correctly, the numbers hold up against the source files, and nothing internal leaks out. The one gap is three loads lacking a written cause in one entry, fixable in minutes. | I recalculated the main delivery figures from the source files and they matched. Exceptions are coded and plainly explained, and nothing confidential leaks. One corrective action entry omits three causes, which a few added sentences would fix. | The numbers follow the customer's rules through several traps, such as time zones and carrier-moved appointments. Explanations are plain and nothing confidential leaks. One corrective action entry needs two more sentences, a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the covered load set from the TMS extract (delivered, prepaid, July check-in at plant local time, Bloomington converted to Central): 244 loads, and all 244 match Load Detail with none extra or missing
- Compared every Load Detail input and calculated column (appointments, check-in, gate-out, pallets at highest receipt revision, weight, miles, Y/N flags, turn, CO2e) with my own calculation: no differences
- Recomputed M1 to M9b for all plants and by plant: all match (M2 220/236, M4 217/236, M6 237/244, M8a 95.6 min, M8b 28, M9a 138.8 t)
- Recomputed all nine lanes: loads, on time, excluded, M1, M2 and M4 all match
- Recomputed dunnage business days with the July 3 holiday: 33 July pickups, 32 on time, only DR-1210 late; matches
- Checked all 27 exceptions against the TMS codes, notes and receipts: codes, minutes, closure numbers, exclusions and explanations agree
- Checked tab 7 against Ravi's email: load counts by cause, actions, owners and dates agree; no rates, cover cost or bid information appears anywhere
- Compared template tabs, headings, order and file name with TL-114: unchanged, with one column added at the right of Load Detail as allowed
- Recalculated the workbook in LibreOffice: no value changed. With altered inputs, the 15/16-minute boundary, blank rows and the warnings on tabs 3 to 6 all worked
- Read the text of tab 7 entries 1 and 2 against their load counts: 3 of the 16 late loads have no cause stated

Inspector 2:

- Rebuilt the report from the TMS extract, portal receipts and TL-114 rules (Central time for Bloomington, highest receipt revision, applicable appointment): 244 loads, 8 excluded, 220 on time. Matches.
- Compared all 244 Load Detail rows, 26 columns each, with my own rebuild: no differences.
- Recalculated M1 to M9b for All plants and each plant, and M1, M2 and M4 for all nine lanes: all match.
- Rebuilt the dunnage log for July pickups with the July 3 holiday: 33 pickups, 32 on time, DR-1210 late at 5 days. Matches.
- Checked the 27 exceptions for codes, minutes, closure numbers and wording against the TMS notes and portal: all correct, no pasted notes.
- Recalculated the workbook in LibreOffice: stored values match the live formulas.
- Changed test rows to +15 and +16 min, exactly 24 h early, ASN at 60 and 61 min, an unlisted lane, an August date, a missing closure number and a blank row: formulas and warnings all behaved correctly.
- Compared tab names, headings and order with the template: unchanged. File name follows TL-114.
- Searched for linehaul, surcharge, cost, bid and rate remarks: none found.
- Checked corrective action owners, dates and counts against Ravi's email: they agree. One gap in cause coverage, listed below.
- Viewed the Summary, By Plant, By Lane, Exceptions, Dunnage and Corrective Action pages and the first Load Detail page: nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Population: 244 prepaid loads checked in during July plant time (Archbold 56, Holland 62, Bloomington 74, Seymour 52), from 284 extract rows less collect, cancelled, in-transit and June/August loads; 5,277 pallets shipped. File name STR1\_60418\_2026-07.xlsx.
   - The work **agrees**
2. M1 gross on-time 220/244 = 90.2%. M2 net 220/236 = 93.2%, missed against 95.0%. 8 loads are excluded. Arrivals convert from Eastern to Central for Bloomington; only CUST reschedules move the appointment, so the 3 carrier-moved loads (2615036, 2615154, 2615417) are late.
   - The work **agrees**
3. Eight exclusions: C1 x4 (2614590, 2614828, 2614892, 2615534), C2 x2 (2614957, 2615583), F1 x2 with closure numbers (2615227, 2615239). Three on-time loads with TMS code 51 and the rain-delayed load 2614631 (no closure number, S5) are not excluded.
   - The work **agrees**
4. M2 by plant: Archbold 53/54 = 98.1%, Holland 57/59 = 96.6%, Bloomington 63/72 = 87.5% (missed), Seymour 47/51 = 92.2% (missed). Weakest lane Rossford to Bloomington, 28/35 = 80.0% net.
   - The work **agrees**
5. M3 in full 240/244 = 98.4%, met (highest receipt revision clears two apparent shorts). M4 OTIF net 217/236 = 91.9%, missed against 94.0%. M5 damage 6/5,277 = 0.11%, met.
   - The work **agrees**
6. M6 ASN 237/244 = 97.1%, missed against 98.0%: 5 Marion loads held by the expired EDI certificate July 14-15 and 2 Rossford loads. M7 dunnage 32/33 = 97.0%, met, counting pickups made in July and treating July 3 as a holiday; DR-1210 is the one late pickup (5 days).
   - The work **agrees**
7. M8a average turn 95.6 minutes over 174 live loads; M8b 28 loads over 120 minutes (23 at Holland). M9a 138.75 t CO2e (825,909 short ton-miles x 0.168); M9b 27.4 kg per short ton on 5,061.7 short tons.
   - The work **agrees**
8. 27 exception rows: 24 not on time and 4 not in full, with 2615247 both. Five corrective action entries: M2, M4 and M6 at All plants, M2 Bloomington, M2 Seymour. The 16 counted M2 misses are S1 4, S2 1, S3 7, S4 2, S5 2; M4 adds 3 loads refused for damage (Q2).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
