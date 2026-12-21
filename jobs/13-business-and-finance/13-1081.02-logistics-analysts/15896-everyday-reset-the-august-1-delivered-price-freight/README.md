# Reset the August 1 delivered-price freight adders

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15896

> **O\*NET task:** Manage systems to ensure that pricing structures adequately reflect logistics costing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate 45 freight charges built into a feed maker's delivered prices using new carrier rates, then prepare the pricing workbook and system load file. |
|:---|:---|
| Employer (invented) | Tarryall Livestock Nutrition, Inc., Denver, CO |
| To hand over | Excel workbook and CSV pricing load file |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TARRYALL LIVESTOCK NUTRITION, INC.**  
> **MEMO**
>
> **To:** Beverly Gilbert, Logistics Analyst  
> **From:** Danielle Torres, Manager, Freight and Pricing Systems (dtorres@tarryallnutrition.com)  
> **Cc:** Sven Fields, VP Dealer Sales; Brian Simmons, Transportation  
> **Date:** July 15, 2026  
> **Re:** Freight adders for August 1
>
> The freight adders in our delivered prices expire July 31. Both carriers start new rates on August 1, and Medicine Bow's went up most out of Garden City. Please reset all 45 adders under LP-214 Rev 6.
>
> I need two files by Wednesday, July 22:
>
> 1. **An Excel workbook** with:
>    - The new adders in dollars per net ton, by plant, zone and load class, on one page Sven can print.
>    - The calculation behind each adder, from the re-rated shipments through to the published figure. Keep the formulas live so I can trace a number back.
>    - Present against new for each adder, with the percent change and which rule in section 5 applied.
>    - What the January to June tons come to at the present adders, at the new adders and at the calculated adders, by plant and in total.
>    - The adders held at the cap, with the dollars per ton left uncovered and what that comes to on the January to June tons. Sven will decide on those from this list.
> 2. **The ZFRA load file (CSV)** for August 1. Load the capped figures. If Sven releases any, we will send a correction.
>
> Attached:
>
> - LP-214 Rev 6, the procedure
> - Shipment register, January to June 2026
> - Bijou Basin (BJBT) Schedule A, Amendment 4
> - Medicine Bow (MBFL) rate schedule 2217-C
> - Zone chart ZC-26, unchanged since February
> - Brian's fuel index log, through July 13
> - The February 1 load file, which has the present adders
>
> Danielle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BJBT\_Schedule\_A\_Amendment\_4.pdf](inputs/BJBT_Schedule_A_Amendment_4.pdf) · PDF, 5 KB
- [LP-214\_Freight\_Adders\_Rev6.docx](inputs/LP-214_Freight_Adders_Rev6.docx) · Word document, 39 KB
- [MBFL\_rate\_schedule\_2217-C.xlsx](inputs/MBFL_rate_schedule_2217-C.xlsx) · Excel workbook, 8 KB
- [ZFRA\_load\_2026-02-01.csv](inputs/ZFRA_load_2026-02-01.csv) · CSV table, 3 KB
- [fuel\_index\_log\_2026.csv](inputs/fuel_index_log_2026.csv) · CSV table, 1 KB
- [shipment\_register\_2026H1.csv](inputs/shipment_register_2026H1.csv) · CSV table, 172 KB
- [zone\_chart\_ZC-26.xlsx](inputs/zone_chart_ZC-26.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Freight\_Adders\_2026-08-01.xlsx](output/Freight_Adders_2026-08-01.xlsx) · Excel workbook, 560 KB
- [ZFRA\_load\_2026-08-01.csv](output/ZFRA_load_2026-08-01.csv) · CSV table, 3 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Danielle,
>
> The workbook and the August 1 ZFRA load file are ready. All 45 adders are reset under LP-214 Rev 6, and the load carries the capped figures. Five adders are held at the cap and need Sven's decision.
>
> **January to June tons at each set of adders**
>
> | Plant | Net tons | Present | New | Calculated | New vs present |
> |---|---|---|---|---|---|
> | GRE | 4,793.6 | \$275,840 | \$285,321 | \$286,184 | +3.4% |
> | GCK | 4,160.0 | \$235,959 | \$257,839 | \$261,862 | +9.3% |
> | SBF | 3,170.2 | \$191,764 | \$200,356 | \$200,790 | +4.5% |
> | **Total** | **12,123.8** | **\$703,563** | **\$743,516** | **\$748,835** | **+5.7%** |
>
> The new adders come to \$5,319 less than the calculated ones. The cap accounts for \$3,955 of that, adders kept at present under the 2 percent rule for \$1,233, and quarter-dollar rounding for \$130.
>
> Five adders stay at present (5.1), five are capped (5.2), and 35 move to the calculated figure (5.3). Three of those 35 go down: GRE Z3 TL, SBF Z2 TL and SBF Z3 LTL.
>
> **For Sven: adders held at the cap**
>
> | Adder | Present | Calculated | New (capped) | Uncovered per ton | On Jan–Jun tons |
> |---|---|---|---|---|---|
> | GCK Z2 LTL | 137.25 | 160.92 | 157.75 | \$3.17 | \$280 |
> | GCK Z3 VOL | 66.50 | 78.79 | 76.25 | \$2.54 | \$1,030 |
> | GCK Z3 LTL | 171.50 | 205.24 | 197.00 | \$8.24 | \$681 |
> | GCK Z4 VOL | 82.50 | 99.84 | 94.75 | \$5.09 | \$1,643 |
> | SBF Z5 TL | 64.25 | 75.57 | 73.75 | \$1.82 | \$320 |
>
> - **Garden City:** On the same shipments, Medicine Bow's linehaul goes up 13.5 percent there, against about 5 percent at the other two plants. With fuel, the increase is 15.1 percent.
> - **SBF Z5 TL:** This one is not mainly the new rates, since Bijou Basin went up only 3.4 percent at Scottsbluff. Its loads there already cost \$68.95 a ton in linehaul and fuel, against the \$64.25 adder.
> - **If released:** The Capped sheet shows each adder if released in full, to the nearest quarter. LP-214 doesn't say how to round a release, so that is my assumption.
>
> **Please look at the thin cells before loading**
>
> Four cells had fewer than six shipments, so 4.4 prices them from a standard load. In three of them that gives a much higher adder than their own few shipments would:
>
> | Adder | Shipments | Published | On own shipments |
> |---|---|---|---|
> | GCK Z5 VOL | 4 | 145.50 | 129.75 (present adder kept) |
> | SBF Z5 LTL | 2 | 336.75 | 281.25 |
> | GRE Z5 LTL | 3 | 322.75 | 295.50 |
>
> I followed the procedure. The tons are small, but dealers there may ask. The fourth, SBF Z1 TL, barely changes.
>
> **Basis**
>
> - **Fuel:** Diesel is \$3.924, the average of the four weeks June 22 to July 13. That gives \$0.45 a mile for Bijou Basin and 24.5 percent for Medicine Bow.
> - **Shipments:** 1,110 of the 1,273 register lines are used. Pickup, collect, plant transfers and voided bills are out.
> - **Load file dates:** The records run August 1, 2026 to January 31, 2027, with reference text LP-214 AUG26.
>
> To trace an adder, start at the Calc sheet, then filter column AA of Shipments on the cell name, for example GCK-Z3-VOL. Sven's one-page print is the first sheet.
>
> Files are in output/:
> - Freight_Adders_2026-08-01.xlsx
> - ZFRA_load_2026-08-01.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 45 freight charges from the shipment records and carrier rates, and every published figure matched. The load file follows the required format, the formulas are live, and the five capped charges are listed for Sven's decision.
- **Nothing** (counts). Recalculating all 45 charges from the shipment records and new carrier rates gave the same figures throughout. The load file matches the last one's layout, the five capped charges are listed for decision, and the formulas are traceable.
- **Nothing**. I recalculated all 45 freight charges from the source files and every one matched, as did the totals. The load file follows the required format, the capped list is ready for Sven, and the formulas can be traced.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 45 freight charges match an independent recalculation from the shipment records and new carrier rates. The workbook traces each figure and lists the five capped charges with their shortfall. The load file matches the required format. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 45 adders match an independent recalculation, and live formulas trace each one back to the individual re-rated shipments. | All 45 adders match an independent recalculation, and live formulas trace each one back to individual shipments and carrier rates. | All 45 adders match an independent recalculation, and live formulas trace each one from shipment through to the published figure. |
| What holds it back | The handover has no short summary of headline results, and the background table on the capped page slightly crowds Sven's decision list. | The wide shipment sheet prints too small to read, and there is no short summary of the headline results for Danielle. | No short summary of the headline results comes with it, so the manager must open several tabs to find the overall story. |
| Why this grade | I recalculated every price from the raw shipments and all 45 matched, including the tricky carrier rules. The load file is ready to use, the price page prints cleanly, and the five capped prices are set out for decision. | Every price, total and capped item checks out, and the load file is ready to use. It also explains why prices hit the cap and includes self-checks, which most working analysts would not supply. | Every rate I recalculated matched, the load file is ready to use, and the capped list gives the sales VP what he needs to decide. Most professionals would slip on a rating rule or show less working. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 45 charges from the source files and every one matched, as did the totals and the capped list. The load file follows the last one's format, and the workbook's formulas are live and traceable.
- **Nothing** (counts). An independent recalculation from the shipment records and new carrier rates matched all 45 published figures and the totals. The load file follows the required format, and the workbook covers everything requested with traceable formulas.
- **Nothing**. I recalculated all 45 freight charges from the shipment records and new carrier rates, and every one matched. The load file follows the required format, the workbook has everything asked for, and the capped charges are ready for Sven's decision.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 45 freight adders, the capped list, the January to June totals and the load file match an independent recalculation from the source files. Formulas are live and traceable, the cover message is accurate, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 45 adders match an independent recalculation, and live formulas trace each one from shipment to published figure. | All 45 adders match an independent recalculation, and live formulas trace each one back to the individual shipments. | All 45 adders are correct and trace through live formulas from each re-rated shipment to the published figure and the load file. |
| What holds it back | The shipment sheet prints too small to read, and the workbook's many tabs take some finding your way around. | The Shipments sheet is too wide to read when printed, and the cover message is somewhat dense. | The warning about thinly shipped cells appears only in the message, not on the sheets Sven will print or use. |
| Why this grade | Every price and the load file checked out against the procedure. The manager can trace any number, the VP gets a clear decision list, and the message flags oddly high prices built on few shipments. | Every price, total and capped item checked out against the source files, and the load file matches the required format. It also explains the Garden City increase and flags thinly supported prices, which most analysts would not do. | I recalculated every price from the raw shipments and all 45 matched, as did the totals and load file. Everything requested is there, easy to trace, with useful explanations of the capped prices and thin data. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated all 1,110 DLV / status C shipments independently in Python (zone by plant and ZIP3, BJBT mileage bands and minimum, MBFL breaks with deficit weight and minimum): linehaul, fuel and tons match the Calc sheet in all 45 cells
- Fuel: the four most recent weeks (June 22 to July 13) average 3.92375, which gives 0.45 per mile for BJBT and 24.5 percent for MBFL; matches
- Accessorial allowance excluding DET and RDL: TL 1.0855, VOL 2.0214, LTL 17.4000; matches
- Standard-load pricing for the four cells with fewer than six shipments (GRE Z5 LTL, GCK Z5 VOL, SBF Z1 TL, SBF Z5 LTL); matches
- Section 5 rules on all 45 cells: 5 kept, 5 capped, 35 at calculated, caps rounded down to the quarter; all published figures match
- Jan-Jun tons at present, new and calculated adders, by plant and in total; match the workbook and the message
- Capped list: uncovered dollars per ton and on Jan-Jun tons, total 3,955.32; matches
- Message claims: thin-cell own-shipment figures, MBFL Garden City +13.5 and +15.1 percent, BJBT Scottsbluff +3.4 percent and SBF Z5 TL 68.95; all check out
- CSV: 45 records, same column order and format as the February file, dates 20260801 to 20270131, REF\_TEXT LP-214 AUG26, file name correct, amounts equal the workbook
- Register, carrier rate, zone, fuel and present-adder inputs in the workbook compared with the source files; no differences
- Formulas are live and consistent down the columns; a full LibreOffice recalculation gave the same values with no errors and all built-in checks OK
- Page images of the main sheets: the one-page adder table prints on one page and is readable, and the capped flags are on the right cells

Inspector 2:

- Recomputed all 45 adders from the register, both carrier schedules, the zone chart and the fuel log: every calculated figure, section 5 rule and published adder matches the workbook and the CSV
- Diesel: the four weeks June 22 to July 13 average 3.92375, which gives \$0.45 a mile for BJBT and 24.5% for MBFL; correct
- Shipment filter: 1,110 of 1,273 lines are DLV and completed; 9 voided bills each have a reissued bill that is counted; no class mismatches and no NS zones
- Accessorial allowance: TL 1.0855, VOL 2.0214, LTL 17.4000, with DET and RDL left out; matches
- Thin cells: four cells under six shipments, priced from the standard load correctly; the own-shipment figures in the message (129.75, 281.25, 295.50) are correct
- January to June dollars by plant and in total at present, new and calculated adders all match, as does the split of the \$5,319 gap (3,955 / 1,233 / 130)
- Capped list: five adders; caps, uncovered dollars per ton and dollars on tons all match
- Background claims: MBFL up 13.5% at GCK (15.1% with fuel) and about 5% elsewhere, BJBT up 3.4% at SBF, and \$68.95 a ton on SBF Z5 TL; all reproduce
- The note that MBFL re-rating gives a constant ratio to billed linehaul at each plant holds (1.052, 1.135, 1.047)
- The note that January was billed at earlier adders holds: all 199 January lines differ from the February adders and no later line does
- Register, zone chart and carrier rate tables in the workbook match the inputs
- Recalculated the workbook in LibreOffice: no changed values and no errors; formulas are live and consistent down the columns
- CSV: 45 records, same column order, formats and line endings as the February load; dates 20260801 to 20270131, reference LP-214 AUG26 and file name are correct
- Page images: Sven's adder table fits on one readable page with the capped cells marked; the summary sheets are legible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Shipments used: 1,110 of 1,273 register rows (TERMS DLV, STATUS C), 12,123.78 net tons. Excluded: 85 CPU, 28 COL, 41 IPT, 9 voided DLV.
   - The work **agrees**
2. Fuel: average of the last four weekly prices (3.902, 3.918, 3.934, 3.941) is 3.92375, giving \$0.45 per mile for BJBT and 24.5% for MBFL.
   - The work **agrees**
3. Accessorial allowance per net ton, excluding DET and RDL: TL 7,925/7,300.625 = 1.0855; VOL 8,055/3,984.875 = 2.0214; LTL 14,586/838.275 = 17.4000.
   - The work **agrees**
4. New published adders, \$/net ton as TL/VOL/LTL. GRE: Z1 26.50/48.75/123.75; Z2 27.75/58.50/158.50; Z3 33.50/75.75/198.25; Z4 47.75/93.00/249.50; Z5 70.25/137.25/322.75 | GCK: Z1 26.50/53.00/133.50; Z2 27.75/60.50/157.75; Z3 36.00/76.25/197.00; Z4 52.00/94.75/232.50; Z5 67.50/145.50/328.25 | SBF: Z1 27.50/48.50/139.25; Z2 29.75/58.75/157.75; Z3 34.25/75.75/197.00; Z4 51.50/100.75/247.75; Z5 73.75/117.00/336.75. LTL and VOL rating uses gross weight with deficit weight; GRE Z5 LTL, GCK Z5 VOL, SBF Z1 TL and SBF Z5 LTL have under six shipments and use standard loads.
   - The work **agrees**
5. Rules applied: 5 held within 2% (GRE Z2 VOL, GRE Z3 LTL, GRE Z4 TL, GCK Z3 TL, SBF Z1 VOL); 5 capped; 3 decreases (GRE Z3 TL, SBF Z2 TL, SBF Z3 LTL); 32 other increases. Load file has 45 records, valid 20260801 to 20270131, REF\_TEXT LP-214 AUG26, named ZFRA\_load\_2026-08-01.csv.
   - The work **agrees**
6. Capped adders (calculated, published, \$/ton uncovered, dollars on H1 tons): GCK Z2 LTL 160.92, 157.75, 3.17, \$280; GCK Z3 VOL 78.79, 76.25, 2.54, \$1,030; GCK Z3 LTL 205.24, 197.00, 8.24, \$681; GCK Z4 VOL 99.84, 94.75, 5.09, \$1,643; SBF Z5 TL 75.57, 73.75, 1.82, \$320. Total about \$3,955.
   - The work **agrees**
7. January to June tons at present / new / calculated adders: GCK \$235,959 / \$257,839 / \$261,862; GRE \$275,840 / \$285,321 / \$286,184; SBF \$191,764 / \$200,356 / \$200,790; Total \$703,563 / \$743,516 / \$748,835. Recovery rises from 94.0% to 99.3%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
