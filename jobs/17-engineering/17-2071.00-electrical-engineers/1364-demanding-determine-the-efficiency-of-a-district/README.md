# Determine the efficiency of a district electric system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 1364

> **O\*NET task:** Collect data relating to commercial or residential development, population, or power system interconnection to determine operating efficiency of electrical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how efficiently a small district's electric system ran for a year, explain the losses by feeder, and forecast efficiency after approved development. |
|:---|:---|
| Employer (invented) | Bullfrog Landing Improvement District, Tampa, FL |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **50 minutes**, so 97.8% of a person's time is saved (three judges: 45 minutes, 50 minutes, 58 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vernon Patterson <vpatterson@bullfroglandingid.org>  
> **To:** Mason Roberts <mroberts@bullfroglandingid.org>  
> **Date:** Monday, August 17, 2026, 7:12 AM  
> **Subject:** System efficiency, July 2025 to June 2026
>
> Mason,
>
> The Board meets on August 27. I need the operating efficiency of our electric system for the twelve months July 1, 2025 through June 30, 2026, for the whole system and for each of the four feeders.
>
> Efficiency means energy delivered to customers and to our own facilities and street lights, divided by energy put into the equipment we own. Count customer generation as energy in. Give me kWh and percent.
>
> I want the following:
>
> 1. The energy balance by feeder and by month, then the year for the system.
> 2. The losses split into substation transformer, primary conductor, distribution transformer no-load, distribution transformer load, secondary and service, and whatever you cannot account for.
> 3. The same efficiency figures for the twelve months ending June 30, 2029, with the approved development built and occupied. Hold existing customers at this year's use. Give the load you assumed for each project and where it came from.
> 4. What we should do, in order, with the kWh each step is worth.
>
> Marvin Elliott intends to ask the Board to pay for a theft sweep of Feeder 22, because he has been told it has the worst losses on the system. Tell me whether the numbers support that. He will read your memo, so write it for a Board chair who is not an engineer.
>
> Send me two files by noon Thursday:
>
> - An Excel workbook (.xlsx) with the data, the balance, the loss split and the 2029 case. I will check it, so leave the calculations where I can follow them. Every figure must trace to a file or to an assumption you have written down.
> - A memo to me (.docx), two pages at most.
>
> The files are in the job folder: the Bay Counties delivery point intervals, invoices and Exhibit B; our feeder SCADA; Nicole's account master and meter reads; Igor's meter shop log and interconnection register; Clyde's transformer and lighting inventories and his crew log; the feeder data sheet; and Kayla's development status report. That is everything we have. I am in hearings until Thursday and cannot take questions.
>
> Do not give me a range where a number will do. Where you are not sure of a number, say how far off it could be.
>
> Vernon Patterson, P.E.  
> District Engineer  
> Bullfrog Landing Improvement District, Tampa, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IWS-0417\_Exhibit\_B\_delivery\_points.pdf](inputs/IWS-0417_Exhibit_B_delivery_points.pdf) · PDF, 5 KB
- [bcp\_delivery\_point\_intervals.csv](inputs/bcp_delivery_point_intervals.csv) · CSV table, 475 KB
- [bcp\_wholesale\_invoices.xlsx](inputs/bcp_wholesale_invoices.xlsx) · Excel workbook, 6 KB
- [cis\_account\_master.xlsx](inputs/cis_account_master.xlsx) · Excel workbook, 77 KB
- [cis\_meter\_reads\_2025-06\_to\_2026-07.csv](inputs/cis_meter_reads_2025-06_to_2026-07.csv) · CSV table, 777 KB
- [development\_status\_DS-2026-02.docx](inputs/development_status_DS-2026-02.docx) · Word document, 37 KB
- [feeder\_data\_sheet.pdf](inputs/feeder_data_sheet.pdf) · PDF, 6 KB
- [interconnection\_register.xlsx](inputs/interconnection_register.xlsx) · Excel workbook, 9 KB
- [line\_crew\_switching\_log.pdf](inputs/line_crew_switching_log.pdf) · PDF, 5 KB
- [meter\_shop\_log.xlsx](inputs/meter_shop_log.xlsx) · Excel workbook, 12 KB
- [scada\_feeder\_hourly\_avg\_kW.csv](inputs/scada_feeder_hourly_avg_kW.csv) · CSV table, 354 KB
- [street\_lighting\_inventory.xlsx](inputs/street_lighting_inventory.xlsx) · Excel workbook, 7 KB
- [transformer\_inventory.xlsx](inputs/transformer_inventory.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Efficiency\_memo\_2025-26.docx](output/Efficiency_memo_2025-26.docx) · Word document, 84 KB
- [Efficiency\_workbook\_2025-26.xlsx](output/Efficiency_workbook_2025-26.xlsx) · Excel workbook, 10.8 MB

Efficiency\_memo\_2025-26.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Efficiency_memo_2025-26.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Efficiency_memo_2025-26.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vernon,
>
> The workbook and the two-page memo are ready. System efficiency for the year was **96.26 percent**, which could be off by 0.20 point. We put in 56,043,797 kWh and delivered 53,945,284.
>
> | | Feeder 11 | Feeder 12 | Feeder 21 | Feeder 22 | System |
> |---|---|---|---|---|---|
> | This year | 95.76% | 97.46% | 97.29% | 93.47% | 96.26% |
> | Year ending June 30, 2029 | 95.70% | 97.45% | 97.29% | 95.05% | 96.28% |
>
> **Theft sweep:** the numbers do not support it. Feeder 22 does lose the largest share of its energy. But 61 percent of that loss is in 26 energized transformers with no customers. The unexplained part is 10,045 kWh, less than one house uses in a year. It could be off by 36,456 kWh.
>
> **What to do first**
> 1. **Tarpon Cold Storage:** its new meter was set at a multiplier of 160, not 240, on November 12. That left 688,790 kWh unbilled through July 24. Read the CT nameplate before anyone rebills. The files do not say how far back we may bill.
> 2. **Commerce Park:** de-energize the seven empty transformers. That saves 198,151 kWh a year.
>
> The other steps are in the memo, each with its kWh.
>
> **Corrections to the source data**
> - **DP2 meter:** it adds the loss of Bay Counties' own transformer to our reading. I took that out.
> - **Feeder 21 SCADA:** it shows reverse flow as load. I rebuilt it from the DP2 meter.
> - **Feeder 22 SCADA:** it was stuck on one value for four days in August 2025. I rebuilt those days the same way.
> - **Section 11-C:** its return to Feeder 11 was never logged. I set it at 2 p.m. on December 3, where SCADA shows the step. This moves energy between Feeders 11 and 12 but does not change the system figure.
>
> **Where to be careful**
> - **Loss split:** the total is measured, but the split rests on the 2023 planning model and my own error estimates. Primary conductor loss could be off by 20 percent.
> - **Single months:** one month's efficiency can be off by 2 points, because meters are not read at month end. Use the year for decisions.
> - **Gulfline Corrugated:** its use fell by a third after its November meter change. The Feeder 12 balance says the meter is right, but someone should call them.
>
> The workbook is 11 MB with live formulas. Start at the Summary sheet; the assumptions and data corrections each have their own sheet.
>
> Files are in /work/output:
> - Efficiency_workbook_2025-26.xlsx
> - Efficiency_memo_2025-26.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The energy balance, 2029 case and advice against the theft sweep are sound and traceable. But the memo's main Feeder 22 fact is miscounted, a saving is missing, and the 2029 loads lack the error statement requested.
  - Count the twelve empty Heron Reach Phase 2 transformers: correct 26 and 61% to 38 and 64%, add their 14,191 kWh saving, and update the chart, workbook and cover message. (35 minutes)
  - State in the memo how far off the 2029 project loads could be (15%, about 1.07 million kWh) and Feeder 22's 2029 efficiency (0.61 point), as the request required. (10 minutes)
- **50 minutes** (counts). The energy balance, efficiency figures and advice against the theft sweep are sound and traceable. But the headline count of empty transformers is wrong, one saving is missing, and the 2029 loads lack the error margin requested.
  - Correct the empty-transformer count from 26 to 38 and its share of Feeder 22 loss to 64%, in text, chart and workbook, and add switching off the twelve missed units. (40 minutes)
  - State in the memo that the 2029 new-load figures could be off by 15%, and Feeder 22's 2029 efficiency by about 0.6 point. (10 minutes)
- **58 minutes**. The energy balance ties to the invoices and the advice against the theft sweep holds. But the headline count of idle transformers is wrong, and the 2029 loads lack the error margin the request asked for.
  - Count the twelve missed empty Heron Reach Phase 2 transformers: correct 26 and 61% to 38 and 64%, and add their 14,191 kWh saving to the memo, chart, steps and workbook. (40 minutes)
  - Say in the memo how far off the 2029 figures could be: about 1.07 million kWh on new load and 0.61 point on Feeder 22. (10 minutes)
  - Reword the chart and workbook labels calling 10,045 kWh the most theft could be; the upper limit is about 46,500 kWh. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says 26 energized transformers on Feeder 22 serve no one and cause 61% of its loss. The files show 38 and 64%. Twelve empty Heron Reach Phase 2 units are counted as serving customers, and their 14,191 kWh yearly saving is missing from the action list. *(fact or figure)*
2. The memo gives the 2029 project loads to the single kWh with no warning about error. The workbook says new load could be off by 15%, about 1.07 million kWh, and Feeder 22 efficiency by 0.61 point. The request asked for this. *(missing)*

Slips that would do no harm:

1. The 117,253 kWh saving from low-loss replacements is too low. For four sizes the District owns no modern unit, so 59 old transformers are compared with themselves and show zero saving. The memo does not say they are left out. *(fact or figure)*
2. The Feeder 22 chart and the workbook call 10,045 kWh 'all theft could be' or the most a sweep could find. That is the middle estimate; by the memo's own margin the top is about 46,500 kWh. The advice against the sweep still holds. *(wording)*
3. The memo says the 28% gap between customer bills and the Feeder 22 meter 'is not loss'. About a quarter of it is real loss, 393,902 of roughly 1,669,000 kWh. It should say most of the gap is not loss. *(wording)*
4. The memo says Tarpon's 688,790 unbilled kWh is already counted in the year's delivered energy. Only about 622,394 kWh is; the rest was used in July 2026, after the study year ended. *(fact or figure)*
5. The workbook summary says the crew log is included 'as received'. The sheet holds only 15 selected entries, and some are shortened, so a checker must go back to the original log. *(wording)*

The verdict: The efficiency figures, loss split, Tarpon billing finding and advice against a theft sweep are sound and traceable. But the memo misses twelve empty transformers on Feeder 22 and does not say how uncertain the 2029 project loads are.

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
| What it does best | It finds and corrects the hidden faults in the meter and feeder data, so the energy balance closes and the theft question gets a clear answer. | It finds and corrects the hidden metering, SCADA and switching faults, so the energy balance ties to the invoices and the theft question is answered. | It finds the metering, SCADA and switching faults hidden in the files, corrects them, and closes the energy balance to within a fraction of a percent. |
| What holds it back | It counts 26 empty Feeder 22 transformers instead of 38, and the memo omits the 15 percent uncertainty on the 2029 project loads. | It misses twelve empty Phase 2 transformers worth 14,191 kWh a year, and the memo omits the 15 percent uncertainty on 2029 loads. | It misses twelve empty energized Phase 2 transformers and gives 2029 project loads in the memo without saying they could be off by 15 percent. |
| Why this grade | The efficiency figures are sound and traceable, and the theft advice is right. It caught data errors many engineers would miss. The transformer undercount and missing 2029 warning need fixing but change no conclusion. | The efficiency figures are sound and traceable, and the theft advice is right and plainly explained. It caught source-data faults many engineers would miss. The undercounted empty transformers and missing load warning need small fixes but change no decision. | The efficiency figures, theft answer and main actions are sound and traceable. Most engineers would miss at least one buried data fault. The undercounted transformers and missing load warning need a quick fix but change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt energy in from the interval file, T-2 compensation removal and solar reads: 56,043,797 kWh, matches; the twelve invoices tie to within 3 kWh
- Rebuilt delivered energy from raw meter reads (Tarpon at 240, 23 rollovers, exchanges) plus street lights: about 53,944,400 kWh against 53,945,284 handed in; 96.26% confirmed
- Recalculated the T-1 loss (179,185 kWh), no-load loss by feeder (834,248 kWh in total) and primary conductor loss on Feeders 11, 12 and 22: all match
- Checked the 11-C return: SCADA steps on 12/03/2025 at 14:00 (Feeder 11 up about 600 kW, Feeder 12 down about 900 kW), as stated
- Checked the stuck Feeder 22 SCADA point (1,003 kW, 08/12 to 08/16) and the unsigned Feeder 21 point: both real, and the corrections are sound
- Checked the Tarpon error: 8,609.87 register units x 80 = 688,790 kWh; CT inventory 1200:5 = 240; correct
- Checked the 2029 loads: 19 homes at 15,410 kWh, groceries 47.4, shops 15.7, Tarpon 23.1 kWh per sq ft; projects and approvals match DS-2026-02
- Checked the Feeder 22 theft conclusion: 26 empty units = 239,268 kWh = 61% of the loss; conclusion holds
- Recalculated steps 2 to 6: 198,151, 35,916, 18,922, 48,080 and 68,308 kWh all confirmed
- Recalculated step 7 by transformer size: the arithmetic repeats, but 59 old units are credited with zero saving
- Read both memo pages and four of the fourteen workbook page images: within two pages, nothing cut off or overlapping; no error values in the workbook

Inspector 2:

- Rebuilt energy in from the hourly delivery point data, with T-2 compensation removed, plus solar: DP1 37,097,584 + DP2 15,119,869 + Landing Solar 3,333,813 + rooftop about 492,500. This matches the 56,043,797 kWh in the work.
- Rebuilt delivered energy from the raw meter reads, with 23 rollovers and Tarpon at 240: 53.63 to 53.64 million kWh before street lights. This matches, and system efficiency of 96.26% holds.
- Intervals against the 12 wholesale invoices: they agree within about 1 kWh a month.
- Feeder SCADA realigned to standard time: the Feeder 22 stuck window (08/12 to 08/16), the 11-C return step at 14:00 on 12/03/2025 and the Feeder 21 reverse-flow correction are all confirmed. Feeder totals match.
- T-1 loss, and conductor losses on Feeders 11, 12 and 22, recomputed from the planning-model coefficients: they match. The Feeder 21 blend of net and gross flow is disclosed as an assumption.
- Tarpon multiplier: 1200:5 CTs give 240. Unbilled energy through July 24 is 688,790 kWh, confirmed. About 622,000 kWh of it falls inside the study year.
- Matched every transformer in the inventory to the account master: 38 energized units on Feeder 22 have no account, not 26.
- 2029 project loads recomputed from homes and kWh per square foot: they match. Mangrove Flats, Commerce Park and Landing Solar II are correctly left out.
- Action step kWh for steps 2, 3, 4, 5 and 6 recomputed from inventory watts and night hours: the arithmetic matches.
- Recalculated the workbook in LibreOffice: no errors, and no differences from the saved values on the result sheets.
- Looked at both memo pages and the first four workbook page images: the memo is two pages, readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are MWh for July 1, 2025 to June 30, 2026 unless stated. Reads were prorated by day between read dates. Small differences from other proration methods are expected.
   - The work **agrees**
2. ENERGY IN. DP1 at 69 kV 37,098. DP2 compensated net 15,248, less T-2 compensation of about 128, gives 15,120 at 13.2 kV. Customer generation received 3,826 (Landing Solar I 3,334, rooftop 492). Total 56,044. ENERGY OUT. Metered delivery 53,629 after the Tarpon correction, plus street lights about 301 (4,150 burning hours a year; 4,000 to 4,300 is the normal range for photocell lights). Total 53,930. Loss 2,113, efficiency 96.2%. If generation is netted off the input in place of being added, the result is 95.9 to 96.0%; accept this if the basis is stated. Without the Tarpon correction the result is 95.1% (2,735 loss).
   - The work **agrees**
3. BY FEEDER (after all corrections)<br>Feeder: net input / generation / metered delivery / lights / loss / loss % of (input + generation)<br>11: 13,900 / 99 / 13,334 / 69 / 597 / 4.3% (efficiency 95.7%)<br>12: 23,002 / 22 / 22,371 / 81 / 572 / 2.5% (97.5%)<br>21: 9,146 / 3,669 / 12,371 / 73 / 371 / 2.9% (97.1%; 4.1% loss if divided by net input only)<br>22: 5,994 / 36 / 5,554 / 78 / 398 / 6.6% (93.4%)<br>T-1: 179.<br>Delivery on 11 and 12 is on the as-switched basis. Scaling the feeders to the delivery point meters shifts each by less than 0.2% and is fine.
   - The work **agrees**
4. LOSS SPLIT (no-load / transformer load / primary / secondary / unexplained)<br>11: 187 / 54 / 231 / 102 / +23<br>12: 191 / 29 / 304 / 60 / -12<br>21: 139 / 28 / 106 / 45 / +53<br>22: 317 / 11 / 40 / 16 / +13<br>T-1: no-load 124, load 54.<br>Unexplained energy within about 1% of a feeder's input is metering and proration error. Accept unexplained values within about 100 MWh of those shown.<br>Primary and secondary are the reference kW multiplied by the sum over hours of (feeder kW / reference kW) squared.
   - The work **agrees**
5. WHAT UNCORRECTED DATA GIVES, for recognizing errors. Invoices 52,345 against billed kWh 50,548 for the same twelve billing months gives 96.6%, which looks fine but omits solar, District use and lights and hides the faults. By feeder with no transfer, sign or multiplier correction: Feeder 11 about -155 loss (-1.1%), Feeder 12 about 1,946 (8.5%), Feeder 21 about 675 (5.1%, or 7.1% of net input), Feeder 22 about 408 (6.8%). With the transfer returned on November 7 and no multiplier correction: Feeder 11 353, Feeder 12 1,438. With the transfer right and no multiplier correction: Feeder 12 1,195 (5.2%).
   - The work **does not give this**: Uncorrected results are only a guide to spotting errors; the request did not need them.
6. TARPON. Corrected annual use 3,004. Unrecorded 622 from November 12 to June 30; about 1,001 a year. The Feeder 12 monthly gap averages about 50 before November and about 130 from December. A one-third loss could also come from one failed CT phase; the kWh correction is the same, so a field check is the right first step. An answer that says this is fully acceptable.
   - The work **agrees**
7. IDLE TRANSFORMERS ON FEEDER 22. Commerce Park seven pads 198; Town Center pads 25 (energized October 2025); Phase 3 pads 16 (August to September 2025); empty Phase 2 pads 14. Total 253. Two 500 kVA pads are set but not energized and count as zero. The cell tower on section 22-E has its own transformer and is a live customer.
   - The work **differs, and the work is wrong**: Work counts 26 units and 239 MWh; it misses twelve empty Phase 2 units using 14 MWh.
8. MINOR DATA POINTS. Feeder 22 SCADA is stuck at one value from August 12, 2025, 16:00, to August 16, 09:00. Replacing it with DP2 less Feeder 21 changes Feeder 22 by about 10 MWh. Nine builder homes show use (18 MWh) with no bill. Some registers roll over. Some reads are estimated. None of these carries its own points.
   - The work **agrees**
9. 2029 CASE. Added on Feeder 22: 168 homes x 15.4 = 2,589; the nine builder homes and the Phase 2 homes occupied for part of the year rise to full-year use, about 276; grocery 44,000 SF x 47.4 = 2,087; shops 36,000 SF x 15.7 = 567. Total about 5,520. A worker who leaves out the 276 is still within range. Added on Feeder 12: 0.40 x 3,004 = 1,202. Section 11-C (about 760 at feeder level) goes back to Feeder 11. New no-load loss: one 1,000 kVA unit (about 11) and two 500 kVA units (about 13).<br>Delivered with lights / known losses: 11: 14,153 / 629. 12: 22,903 / 599. 21: 12,444 / 318. 22: 11,152 / 593 (no-load 344, transformer load 38, primary 150, secondary 61). T-1 about 182. System loss about 2,320, or 2,400 with this year's unexplained energy carried. System efficiency 96.2 to 96.3%. Feeder 22 94.9%, or about 96.5% with the Commerce Park pads off. The system figure barely moves because the gain on Feeder 22 no-load loss is offset by higher conductor loss. Carrying today's 6.6% forward for Feeder 22 is wrong.
   - The work **agrees**
10. ACTIONS. (1) Open the Tarpon CT cabinet, verify ratio and phases, correct the multiplier, then rebill: about 622 to June 30 and 1,001 a year. This is billed energy, not saved energy. (2) De-energize the seven Commerce Park pads: 198 a year of real loss, about 0.35 points of system efficiency. Keep the cell tower on and test the pads before any later use. (3) Set the Feeder 21 SCADA point to signed: no energy saved, removes an error of about 300. Town Center pads (about 36 a year) may also be opened until fit-out. (4) No theft sweep. Other orders are acceptable if the reasons are sound.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Feeder 21 SCADA has no sign. The feeder has a 1,750 kW solar plant and rooftop solar, and it sends power back to the bus at midday from autumn to spring. The DP2 meter file is signed, so in those hours Feeder 21 plus Feeder 22 exceeds DP2 by twice the reverse flow. To see it, the worker must align clocks (DP file is EST, hour ending; SCADA is local time, hour beginning) and remove the DP2 compensation. A professional gives those hours a negative sign.
- Section 11-C was fed from Feeder 12 from September 22, 2025. The crew log gives a planned return of November 7, then a failed cable test, and then no return entry. SCADA shows the return at 14:00 on December 3: Feeder 11 goes from about 1,340 to 1,940 kW while Feeder 12 falls from about 4,510 to 3,600. Using November 7 leaves about 240 MWh on the wrong feeder and hides the start of the Tarpon fault.
- Tarpon Cold Storage (account 23119-7, Feeder 12) had its meter changed on November 12, 2025. The multiplier was set to 160 from an order sheet with the CT cabinet locked. The old multiplier was 240 and the CT inventory shows 1200:5, which is 240. The fault overlaps the 11-C transfer. Gulfline Corrugated, with a real drop after a shift cut, and Bayline Printing, with a valid multiplier change, look similar.
- Feeder 22 has the highest percentage loss because it has many energized transformers with no load: seven Commerce Park pads energized since 2007, the Town Center pads and the Heron Reach Phase 3 pads. The inventory must be matched to the accounts. The obvious reading, theft, is wrong.
- The two delivery points have different ownership. T-1 belongs to the District and is inside the DP1 meter. T-2 belongs to Bay Counties and its losses have been added to the DP2 registers and invoices. The boundary must follow ownership.
- The 2029 case depends on the corrections above. The Tarpon addition scales from corrected use. Section 11-C must go back to Feeder 11. Feeder 22 no-load loss is already being paid, so new load spreads it out while conductor loss about quadruples. Load letters give connected load and far overstate energy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | System efficiency for the year is right and uses the correct kWh in and out. | About 96.2% (accept 95.9 to 96.5) as the actual operating efficiency. Energy in about 56,040 MWh (DP1 37,098 + DP2 at 13.2 kV 15,120 + customer generation 3,826). Delivered about 53,930 MWh including District facilities (2,177) and street lights (about 300). Losses about 2,110 MWh (accept 1,950 to 2,280). |
| c2 | 6 | Each delivery point is measured at the place where the District takes ownership. | Removes the T-2 loss compensation from the DP2 billing kWh (15,248 becomes about 15,120 MWh, roughly 128 MWh removed) because Bay Counties owns T-2. Keeps the loss of District-owned T-1 (about 179 MWh, accept 165 to 195) as a District system loss. |
| c3 | 9 | Finds that the Feeder 21 SCADA value has no sign and corrects for reverse flow. | Says Feeder 21 exported to the bus at midday (about 520 hours, about 150 MWh) and SCADA recorded it as positive. Shows this by comparing the two feeders with the DP2 meter. Feeder 21 net input falls from about 9,450 to about 9,146 MWh (accept 9,090 to 9,200), and its loss is about 370 MWh (accept 300 to 450). |
| c4 | 9 | Moves section 11-C to Feeder 12 for the correct dates, September 22 to December 3, 2025. | Sets the return at December 3, 2025 (accept December 2 to 4) from the hourly step in SCADA (about 14:00, Feeder 11 up about 600 kW and Feeder 12 down by a similar amount or more). The crew log never records the return. About 750 MWh (accept 700 to 810) is moved. Feeder 11 loss comes out at 500 to 680 MWh, about 4.3%. |
| c5 | 11 | Finds the Tarpon Cold Storage billing multiplier fault and sizes it. | Names the November 12, 2025 meter exchange, where the multiplier went from 240 to 160 with the CT cabinet unopened. Energy is recorded at two-thirds of actual. About 622 MWh (accept 590 to 650) went unrecorded from November 12 to June 30, or about 1,000 MWh a year. Supports it with both the CT record (1200:5) or usage step, and the Feeder 12 balance, whose monthly gap rises by about 83 MWh. |
| c6 | 6 | Separates Tarpon from the two other large customers that look similar. | Says the Gulfline Corrugated drop (about 245 to 170 MWh a month from mid-November 2025, next to a November 18 meter exchange) is a real load change: multiplier unchanged at 320, and the Feeder 12 gap does not grow by that much. Says the Bayline Printing change from 80 to 40 is valid because its CTs were replaced. |
| c7 | 9 | Loss split uses sound methods: no-load loss constant, conductor loss following the square of load. | Conductor loss is scaled by (load / reference load) squared over the hours, or with a proper loss factor. No-load loss is applied to every energized unit for its energized hours. System values near: T-1 179, primary 681, transformer no-load 834, transformer load 122, secondary 223 MWh. Accept within 15% (transformer load loss and secondary within 40%). |
| c8 | 8 | Explains Feeder 22 loss by energized transformers that serve nobody. | Feeder 22 loss about 6.6% or 400 MWh (accept 350 to 450). About 253 MWh of it (accept 235 to 275) is no-load loss in energized units with no customers, found by matching the transformer list to accounts. About 198 MWh of that is the seven Alafia Commerce Park pads. Units set but not energized are left out. |
| c9 | 7 | Gives a clear, reasoned answer on the Feeder 22 theft sweep. | Says no. Feeder 22 does have the highest percentage loss, but its known equipment losses explain almost all of it. The unexplained part is small (about 13 MWh, accept within plus or minus 70) and inside metering error. Says the real unexplained energy was on Feeder 12. |
| c10 | 6 | Keeps the Tarpon billing error separate from real electrical loss. | States that the Tarpon energy was delivered and used, so correcting it recovers billed energy and improves the recorded figure (about 95.1% to 96.2%) but saves no energy. Says that opening idle transformers is what cuts real loss. Does not call Tarpon theft. |
| c11 | 8 | 2029 added load is built from metered use of similar customers, for approved projects only. | Adds 168 homes at about 15,400 kWh (about 2,590 MWh), the grocery at about 47 kWh/SF (about 2,090), shops at about 16 kWh/SF (about 570) and Tarpon at 40% of its corrected use (about 1,200). Each within 15%. Leaves out Mangrove Flats, Commerce Park and Landing Solar II. The homes figure comes from homes occupied all year. |
| c12 | 8 | 2029 efficiency is recalculated from how each loss behaves, not from today's percentage. | No-load loss is held fixed plus new units, and conductor loss rises with the square of load. Feeder 22 improves from about 93.4% to about 94.9% (accept 94.3 to 95.6). The system stays about 96.2% (accept 95.9 to 96.6). Feeder 11 about 95.6, Feeder 12 about 97.5, Feeder 21 about 97.1. If Commerce Park pads are assumed off, Feeder 22 about 96.5 is accepted when stated. |
| c13 | 3 | Recommended actions are practical, in order, and carry the right cautions. | Puts first a field check of the Tarpon CTs and multiplier before any rebilling. Then de-energizes the seven Commerce Park pads (about 198 MWh a year), with the cell tower on section 22-E kept in service or a test before the pads are used again. Also corrects the Feeder 21 SCADA sign. |
| c14 | 2 | The memo lets a Board chair who is not an engineer find and understand the answer. | The first paragraph gives the system efficiency and the answer on the theft sweep. Terms such as no-load loss are put in plain words. Memo and workbook figures agree. Two pages or less. |

Fatal mistakes:

- Recommends the Feeder 22 theft sweep, or tells the Board that theft is the cause of Feeder 22 losses.
- Reports a feeder with negative losses, or delivered energy above energy in, as a final result without saying it is wrong.
- Accuses Tarpon Cold Storage or any other customer of theft as a finding.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
