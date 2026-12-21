# Test a transformer offer against supply data

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › demanding assignment for O\*NET task 15876

> **O\*NET task:** Analyze or interpret logistics data involving customer service, forecasting, procurement, manufacturing, inventory, transportation, or warehousing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze two years of transformer demand, stock and order data, then advise a utility executive whether to sign for twelve reserved production lots. |
|:---|:---|
| Employer (invented) | Erieview Energy Corporation (Northcoast Illuminating), Cleveland, OH |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **65 minutes**, so 96.6% of a person's time is saved (three judges: 50 minutes, 65 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#transformer-supply**  
> Monday, November 9, 2026
>
> **Regina Hill** 8:12 AM  
> Soo-ah, Trumbull's twelve-lot offer lapses Friday the 20th. Diane Foster signs it or lets it go. Joshua says pass. Aaron says take all twelve as 25s. They are both reading our own data and they cannot both be right.
>
> **Regina Hill** 8:15 AM  
> I want your reading of it, not the midpoint of theirs. Two things by noon Thursday: an Excel workbook, and a Word memo to Diane, two pages at most. The memo goes from you, through me.
>
> **Regina Hill** 8:21 AM  
> Workbook, all 16 stock codes, MLS-214 definitions throughout:
> 1. What the field required each month, Nov 2024 to Oct 2026, with event and program material separate, set against what we issued. Include what is still unfilled at the cut.
> 2. The lead time to plan on for each vendor for an order placed today: the typical figure, and the one we would beat four times in five.
> 3. Month-end position, Nov 2026 to Sep 2027, on orders already placed, against a storm reserve you have refigured. The reserves in the master are from 2023.
> 4. The lots you would take, by stock code and ship month, and what is still short afterward. Score it in unit-months, December through September month-ends, with and without the lots.
>
> **Regina Hill** 8:24 AM  
> Memo: sign or not, what goes in the lots and what it commits us to in dollars, what stays short and until when, and what else we should do about it. Say where Joshua's reading and Aaron's hold up and where they don't. Diane has both of theirs already.
>
> **Regina Hill** 8:26 AM  
> I will have someone rerun this. Every figure has to trace back to the extracts. State your assumptions, and where a number is a range, give me the range.
>
> **Joshua Greene** 8:33 AM  
> My pre-read is in the folder. Issues are down almost 10% and lead times have nearly halved. I'd want a good reason to put non-cancellable money into that.
>
> **Aaron Thibodeaux** 8:37 AM  
> Come stand in the Mentor yard and tell me demand is down.
>
> **Regina Hill** 8:39 AM  
> Enough. Soo-ah, the folder has the SAP extracts (reservations, movements, work orders, POs, confirmations, stock), the standard, Trumbull's offer, Hargrove's open order status, Gerald's VC-3 schedule, and the two notes. Data cut is October 31. There is nothing newer, so work with that.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hargrove\_open\_order\_status\_10-30-26.pdf](inputs/Hargrove_open_order_status_10-30-26.pdf) · PDF, 8 KB
- [IW38\_work\_orders.csv](inputs/IW38_work_orders.csv) · CSV table, 324 KB
- [MB25\_reservations\_441-443.csv](inputs/MB25_reservations_441-443.csv) · CSV table, 285 KB
- [MB51\_movements\_Nov24-Oct26.csv](inputs/MB51_movements_Nov24-Oct26.csv) · CSV table, 425 KB
- [MB52\_stock\_and\_material\_master.xlsx](inputs/MB52_stock_and_material_master.xlsx) · Excel workbook, 9 KB
- [ME2M\_PO\_lines\_since\_Jul23.xlsx](inputs/ME2M_PO_lines_since_Jul23.xlsx) · Excel workbook, 45 KB
- [MLS-214\_Transformer\_Planning\_Standard\_rev6.pdf](inputs/MLS-214_Transformer_Planning_Standard_rev6.pdf) · PDF, 6 KB
- [PO\_confirmation\_log.csv](inputs/PO_confirmation_log.csv) · CSV table, 57 KB
- [Preread\_Trumbull\_offer\_Greene\_110626.docx](inputs/Preread_Trumbull_offer_Greene_110626.docx) · Word document, 83 KB
- [Thibodeaux\_email\_110526.eml](inputs/Thibodeaux_email_110526.eml) · email, 1 KB
- [Trumbull\_offer\_TM-26-1187.pdf](inputs/Trumbull_offer_TM-26-1187.pdf) · PDF, 4 KB
- [VC-3\_transformer\_schedule.xlsx](inputs/VC-3_transformer_schedule.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Foster\_Trumbull\_offer\_TM-26-1187.docx](output/Memo_Foster_Trumbull_offer_TM-26-1187.docx) · Word document, 80 KB
- [Transformer\_supply\_analysis\_TM-26-1187.xlsx](output/Transformer_supply_analysis_TM-26-1187.xlsx) · Excel workbook, 1.9 MB

Memo\_Foster\_Trumbull\_offer\_TM-26-1187.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Foster_Trumbull_offer_TM-26-1187.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Foster_Trumbull_offer_TM-26-1187.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Regina, the workbook and the two-page memo to Diane are done. I checked them in LibreOffice, not Excel or Word. All 17 tie-out checks in the workbook pass.
>
> **My reading:** sign for all twelve lots, as six of the 25 kVA poles (441125) and six of the 50 kVA poles (441150). That is 288 units and \$686,160, non-cancellable.
>
> | Unit-months short, Dec–Sep | Pass | Sign |
> |---|---|---|
> | If every vendor date holds | 331 | 123 |
> | **Plan case** | **2,548** | **1,140** |
> | If open orders run late | 4,092 | 2,628 |
>
> - **Joshua:** the field required 2,977 units against 2,964 the year before, so demand is level. Issues fell because 304 units are still unfilled. His 29-week lead time averages only lines already received; none of the 22 lines ordered from Hargrove that quarter has arrived.
> - **Aaron:** the shortage is worse than his 256, but his 14% growth counts the same need more than once. Twelve lots of 25s would score 1,731, because we are shortest of 50s.
> - **Still short:** 25s and 50s stay short until about April whatever Diane signs.
>
> **Before you forward it**
> 1. **PO 4500728037:** SAP shows 48 of the 50s on order, but Hargrove doesn't list that PO. I counted none of them.
> 2. **480Y drawings:** Hargrove says our Distribution Standards group has had these since March 2. They are holding up 32 pads, which I also left out.
> 3. **VC-2:** 17 of the 304 unfilled units sit on work orders for this closed program. I left them out of the forward position. Putting them back adds 170 unit-months if we pass, and tips the best mix to seven 50s and five 25s.
> 4. **June and July lots:** these four are the closest call. An ordinary Trumbull order would score almost the same (1,149), and the memo gives Diane that option.
>
> **For whoever reruns it:** a few figures are fixed values worked out outside the workbook: the lead-time ranges, the lead-time slices on Item2, and the search for the best mix. Everything else recalculates from the extracts.
>
> The folder doesn't give Soo-ah's last name or title, so the "From" line needs both.
>
> Files are in /work/output:
> - Transformer_supply_analysis_TM-26-1187.xlsx
> - Memo_Foster_Trumbull_offer_TM-26-1187.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The advice to sign for all twelve lots is sound and well supported. But the money cannot be cancelled, and the memo omits an assumption that affects the mix, while the workbook makes a claim a recheck would disprove.
  - Tell Diane in the memo that the scores leave out 17 unfilled units the company standard counts, and give the scores and best mix with them included. (15 minutes)
  - Correct the workbook's false claim that no other mix scores lower, show the slightly better and cheaper mix with 15 kVA units, and say why six and six is still preferred. (20 minutes)
  - Warn in the memo that the winter shortage could be worse, because the plan needs Hargrove to deliver over twice its recent monthly average. (10 minutes)
  - Give Hargrove's cautious lead time in the memo as a range of 64 to 72 weeks, with 67 as a minimum. (5 minutes)
- **65 minutes** (counts). The advice to sign is sound and well supported. But the memo hides a departure from the company standard and a winter risk, and a planned rerun would disprove the claim that this mix is best.
  - Tell Diane the scores leave out 17 unfilled units the company standard counts, give the scores with them included, and say how that shifts the best mix. (20 minutes)
  - Correct the workbook's false claim that no mix scores better, add the cheaper mix with two 15 kVA lots, and explain why six and six is still preferred. (30 minutes)
  - Warn Diane that the main forecast needs Hargrove to deliver over twice its recent monthly average this winter, so the winter shortage could be worse. (15 minutes)
- **85 minutes**. The advice to sign is sound and well supported. But the order cannot be cancelled, the chosen mix is wrongly called the best, and the executive signing is not told about an exclusion and a winter risk.
  - Recheck the lot mix with two lots of 15 kVA poles swapped in, choose the final mix, and correct the false "no better mix" claim and any affected figures. (45 minutes)
  - Tell Diane the scores leave out 17 unfilled units the company standard counts, and give the scores and preferred mix with them included. (25 minutes)
  - Warn Diane that the plan case needs Hargrove to deliver about 135 units a month this winter against its recent 57, so winter shortages could be worse. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says no other mix of lots scores lower than six 25s and six 50s. That is false: swapping in two lots of 15 kVA poles scores 1,125 against 1,140 and costs \$19,200 less. A rerun would expose this. *(fact or figure)*
2. The memo never tells Diane its scores leave out 17 unfilled 50 kVA units that the company standard says still count. Including them gives 2,718 without the lots and 1,299 with them, and favours seven 50s and five 25s. *(missing)*
3. The memo dismisses Hargrove's dates because it averages 57 units a month, yet its own plan case needs about 135 a month from Hargrove from November to January. Diane is not told the winter shortage could be worse for this reason. *(missing)*
4. The memo says ordering now prevents the 300 kVA pad shortage, but sends the order to Piedmont, arriving in August after the shortage starts in July. Trumbull is also approved, about nine weeks faster, and would clear the plan-case shortage. *(reasoning or advice)*

Slips that would do no harm:

1. The memo gives Hargrove's safe lead time as a flat 67 weeks. The workbook shows a range of 64 to 72 and says to treat 67 as a minimum; Regina asked for ranges. *(missing)*
2. The test of starting the VC-3 project three months later moves only some of its transformer sizes. Moving the whole schedule gives 1,018 in the plan case and 2,276 in the late case, not 1,019 and 2,300. *(fact or figure)*
3. A workbook note says the delivery-date rule ran ahead of Hargrove's actual arrivals in the latest two test periods. Its own table shows three: 216 against 190, 230 against 202, and 226 against 144. *(fact or figure)*

The verdict: The advice to sign for twelve lots split between 25s and 50s is sound, and the demand, reserve and lead-time figures hold up. But it wrongly claims the best possible mix, and the memo omits two assumptions Diane needs.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It rebuilds true demand from messy records, ties both managers' conflicting figures to it exactly, and turns that into a clear, costed decision. | It untangles true field need from both managers' misread data and turns it into a clear, priced, scored lot recommendation within two pages. | It rebuilds true demand, lead times and shortages from messy records, and turns them into a clear, priced decision that fairly settles both colleagues' claims. |
| What holds it back | It wrongly claims no lot mix scores better, and the memo does not tell Diane that 17 unfilled units were left out of the scores. | It wrongly claims no mix scores lower, and Diane's memo omits the 17 unfilled units left out of the scores. | The workbook wrongly claims no mix scores lower, and the memo does not tell Diane that 17 unfilled units were left out of its scores. |
| Why this grade | The advice to sign for twelve mixed lots is sound and traceable, and it catches traps most would miss, such as a missing order and stalled drawings. The confirmed errors shift scores slightly but not the decision. | The decision is sound, fully costed and traceable, and it catches problems most would miss, such as the unlisted order and stalled drawings. The confirmed mistakes shift scores modestly but do not overturn signing for 25s and 50s. | The decision to sign is sound, and traps most people would miss were caught, including double-counted demand and an order the vendor doesn't list. The confirmed errors shift the best mix slightly but don't overturn the advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo tells Diane that Joshua is right that new residential work is down. The work orders do not show that. New-business requirement is flat and subdivision work is up. A fall in one pad size is a change in that code, not evidence of less residential construction.
  - Dropped: The 1,480 is wrong: base new-business need fell from 1,483 to 1,369. Subdivision plus new service fell 767 to 724, so the direction holds.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the requirement from MB25, MB51 and IW38 (one per order and operation, first need date, first stock code, net of returns): 2,964 / 2,977, base/event/program split and 304 unfilled all match
- Refigured the storm reserve by event for all 16 codes: matches (210 against 122)
- Recomputed vendor lead times counting open lines: Hargrove 60.4/67.1, Piedmont 36.3/43.0, Trumbull 27.4/31.6 weeks, all match
- Matched all 85 Hargrove lines (1,398 units) to ME2M: only PO 4500728037 is missing; the 428 November units and the 57 a month both hold
- Rebuilt month-end positions, size-up and scores: plan 2,548/1,140, vendor 331/123, late 4,092/2,628, all-25s 1,731, all match
- Searched the lot mixes across the four 13.2 kV pole sizes: found mixes scoring 1,125, below the recommended 1,140; confirmed by entering one in the submitted workbook and recalculating
- Set the VC-2 switch to 0 and recalculated: 2,718 without the lots, 1,299 with them
- Checked new-business requirement by work-order type and description: flat overall, subdivisions up
- Checked lot prices, monthly invoicing, the \$686,160, action costs and the March 8 drawing date: correct
- Compared 443300 and 443150 ordinary orders from Piedmont and Trumbull using the work's own lead times
- Viewed both memo pages and the chart: two pages, legible, figures agree with the workbook

Inspector 2:

- Rebuilt required units from MB25/IW38/MB51 under MLS-214 s.2 (one per operation, first date, first code, net of returns, cancelled orders out): 2,964 in year 1, 2,977 in year 2, 304 unfilled. Base, event and program match Item1 for every code and month.
- Recomputed storm reserves from event work orders: 210 in total. All 16 codes agree.
- Recomputed lead times counting open lines as censored: Hargrove 60.4/67.1, Piedmont 36.3/43.0, Trumbull 27.4/31.6 weeks. All agree, and so do the fixed-value slices.
- Rebuilt forward need, VC-3 net of project stock, receipts, size-up and score in all three cases: 331/123, 2,548/1,140 and 4,092/2,628. All agree.
- Re-scored the alternatives: all 25s 1,731; eight lots plus ordinary order 1,149; ordinary only 1,445; lots a month late 1,372; with actions 635/3/1,928. All agree.
- Re-scored the VC-3 delay: got 1,018 plan and 2,276 late, against 1,019 and 2,300 in the work.
- Searched lot mixes across the 13 eligible codes: found a valid mix that scores lower than the recommended one. Confirmed it by entering it in the workbook's own yellow cells and recalculating in LibreOffice.
- Checked lot prices, monthly invoicing, the \$686,160, \$479,160, \$23,040, \$702,240 and \$767,000 totals, and the 14-week and ordinary-order dates: correct.
- Checked the Hargrove list against SAP: 85 lines and 1,398 units, PO 4500728037 absent, 32 pads on hold, 428 units shown for November. All correct.
- Viewed both memo pages: two pages, readable, and the chart figures match the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the input files alone. Codes: 441115/125/137/150/175 are 15/25/37.5/50/75 kVA poles on the 7620 V system; 4412xx are 7200 V poles; 4421xx are single-phase pads (442100 is 100 kVA); 443xxx are three-phase pads.
   - The work **agrees**
2. REQUIREMENT. One requirement per work order and operation: net quantity drawn if filled; original quantity if not filled and the order is not cancelled; dated at the earliest requirement date; code of the first reservation; nothing dated after October 31. Year 1 / year 2 requirement, then year 1 / year 2 net issues:<br>441115 180/181, 180/181. 441125 551/658, 551/449. 441137 242/265, 242/352. 441150 404/475, 403/292. 441175 92/91, 93/114. 441225 299/277, 297/277. 441237 102/110, 104/110. 441250 150/159, 150/159. 442100 75/111, same. 442125 119/93, same. 442150 462/262, same. 442175 106/96, same. 443150 52/49, same. 443300 48/54, 48/49. 443301 34/38, same. 443501 48/58, 48/41. Total 2,964/2,977, 2,964/2,673.<br>Split: base 2,636 then 2,563; event 328 then 240; program (VC-2) 0 then 174 (90 of 441125, 34 of 441137, 50 of 441150). Raw reservations rise 2,964 to 3,392 (+14%), which is Aaron's figure.
   - The work **agrees**
3. UNFILLED AT OCTOBER 31: 441150 157, 441125 113, 443501 17, 441137 9, 443300 5, 441175 3; total 304. The live past-due list shows 256: 218 genuine, 20 repeats of open needs, 16 already filled, 2 cancelled. Another 86 were deleted by the 60-day job and still stand.
   - The work **agrees**
4. STORM RESERVE: 441115 21, 441125 61, 441137 23, 441150 37, 441175 6, 441225 23, 441237 9, 441250 13, 442125 3, 442150 5, 442175 2, 442100 3, 443150 1, 443300 1, 443301 1, 443501 1.
   - The work **agrees**
5. LEAD TIME, weeks, typical / beaten four times in five, with open lines included. Hargrove orders since January 2025: survival curve 60 / 67, fitted lognormal 58 / 67. Trumbull since July 2025: 27 / 32. Piedmont, all: 35 / 42. A somewhat different cut-off date for the Hargrove change is fine; a later cut-off gives about 64. Pre-read averages by order quarter, received lines only: 48, 46, 36, 33, 29, 22 from Q1 2025 to Q2 2026. Received lines by vendor for Q1 2026: Hargrove 0 of 22, Trumbull 16 of 18, Piedmont 8 of 16.
   - The work **agrees**
6. POSITION. Unrestricted stock less unfilled need, less base need of the same month a year earlier, less VC-3 (441150 needs 56, less 24 in project stock), plus expected receipts. Expected receipts use each open order's chance of arriving given its age; the held and missing orders are excluded. Units above or below reserve before size-up, at December / April / September month-end:<br>441115 +5/+8/-68. 441125 -89/-59/-164. 441137 -8/+31/+11. 441150 -158/-140/-189. 441175 +9/+25/+28. 442100 +24/+13/-33. 443300 0/+4/-14. 443501 -17/-17/-21. 443150 turns slightly short in August-September. 442150 is 232 or more above reserve throughout; all 7200 V codes stay above.<br>A simpler method (order date plus vendor median, or first confirmation plus usual slip) gives the same ranking and totals of about 2,000-2,220 without lots. All are acceptable.
   - The work **agrees**
7. UNIT-MONTHS, December-September, after size-up. Without lots 2,571. With lots: 7 of 441150 + 5 of 441125 = 1,130 (reference); 6 + 6 = 1,140; 7 of 441150 + 3 of 441125 + 2 of 441115 = 1,141; 8 + 4 = 1,130; 5 + 7 = 1,181; 4 + 8 = 1,275; 12 of 441150 = 1,130 but costs \$816,480 and needs the most size-up; 12 of 441125 (Aaron) = 1,844. A month-by-month size-up calculation instead of an optimizer gives about 1,210 for the reference. Faster receipt methods give about 730-870. Accept 700-1,400 with lots. Judge the mix, not an exact score: the best mixes are nearly tied, so a worker who says so is right.<br>Commitment at offer prices: reference \$707,880; 6 + 6 \$686,160; 7 + 3 + 2 \$688,680.<br>What stays short with the reference mix: December-February about 636 unit-months that no lot can touch; 441150 until about April; 441125 until about April and again slightly in August-September; 441115 from about June-July, 442100 from June-July and 443300 from June-July; 443501 all period unless the drawings go back. Returning them in November cuts the with-lots total to about 1,000.
   - The work **agrees**
8. OTHER ACTIONS a strong answer may include: return the Hargrove drawings; settle and replace PO 4500728037; place ordinary Trumbull orders now for 441115, 442100 and 443300; move 442150 pads from Brook Park to the yards and slow or convert open 442150 orders (168 units); size up from 441137 and 441175; clear the 11 blocked 441150 units; ration new-service work to rebuild reserve.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Taking only the eight March-May lots is sound if the June-July volume goes on ordinary Trumbull orders now, since those would arrive at about the same time. Treating a lot as usable the month after it ships raises the score to about 1,400 and leaves the decision unchanged.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Issues understate demand, reservations overstate it. Movements show what could be supplied; reservations contain repeats at a second storeroom, re-entered lines and doubled quantities. The professional counts one requirement per work order operation, dates it at first need, nets returns, uses the code first called for and drops cancelled orders. (Reservations, movements, work orders, MLS-214 section 2.)
- The backlog is partly invisible. The overnight job deletes reservations 60 days past due. About 86 units of live need have no live reservation, while about 38 units on the live list are repeats, already filled or cancelled. Only joining reservations to work order status shows this.
- Lead-time averages by order quarter are censored. Of lines ordered recently, only fast ones have been received, so the average falls for every vendor whatever is really happening. Hargrove has in fact lengthened from about 41 to 58-60 weeks, and Trumbull has truly shortened from about 44 to 27. The professional brings open lines into the estimate and separates old and new conditions. Nothing in the files says this.
- Confirmed dates are not forecasts. The confirmation log shows Hargrove moving dates again and again, and its own status report shows lines due within weeks as Not started. Open orders need a remaining-time estimate that accounts for their age.
- Two blocks of open orders will not arrive as listed. PO 4500728037 (48 units of 441150) is missing from both the confirmation log and Hargrove's full list. POs 4500727975 and 4500728285 wait on our own drawings. The first changes the lot mix; the second makes the 500 kVA shortage a paperwork problem.
- The best lot mix depends on size-up. The 25 kVA pole is the biggest mover, but surplus 37.5 kVA units cover part of its gap from January on. The 50 kVA pole has only about 25 spare 75 kVA units behind it and is deeper in shortage, so it takes the early places. A spare 50 can also release a 37.5 for a 25, which makes 50s the more flexible buy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | True field requirement is flat, not down, and is right by stock code | Workbook shows total requirement about 2,964 units (Nov 24-Oct 25) and 2,977 (Nov 25-Oct 26), within 2%, against net issues of 2,964 and 2,673. Key codes within 4%: 441125 (25 kVA pole) 551 to 658; 441150 (50 kVA pole) 404 to 475; 441137 (37.5 kVA pole) 242 to 265, although its issues were 352; 442150 (50 kVA pad) 462 to 262. |
| c2 | 8 | Unfilled requirement at October 31 is counted correctly | Total about 304 units (290-318), led by 441150 about 157 and 441125 about 113, then 443501 about 17. It is recognised that this differs from the 256 units on live past-due reservations: duplicates, filled and cancelled work come out (about 38 units) and about 86 units whose reservations the overnight job deleted go back in. |
| c3 | 5 | Storm reserve is refigured for each code from the largest single event | Reserves: 441125 61, 441150 37, 441137 23, 441225 23, 441115 21, 441250 13, 441237 9, 441175 6, small pads 1-5; total 210 (within 4 units). Built from every order with an EV code, including the replacement (RM) orders, and from what was required, not what was issued. |
| c4 | 9 | Explains why the pre-read's falling lead-time chart is false | States that averaging only received lines by order quarter leaves out the slow lines still open, so recent quarters can only show fast ones (censoring or survivorship). Supports it with the data, for example that none of the 22 Hargrove lines ordered in Q1 2026 has arrived, so the 29-week average for that quarter is Trumbull and Piedmont only. |
| c5 | 8 | Planning lead times per vendor use open orders and current conditions | For an order placed today, typical / beaten four times in five, in weeks: Hargrove 55-65 / 63-72 (reference 58-60 / 67); Trumbull 26-29 / 30-34 (27 / 32); Piedmont 34-37 / 39-44 (35 / 42). Older orders are kept apart: Hargrove was about 41 before January 2025, Trumbull about 44 before July 2025. The method includes open lines (survival curve, censored fit or equivalent). |
| c6 | 9 | Open orders are timed from realistic lead times, not vendor confirmed dates | Projected cumulative receipts by March 31, 2027 are about 175 for 441150 (accept 150-215) and 280 for 441125 (accept 245-320), against 348 and 444 on confirmed dates. Explains that Hargrove repeatedly moves its dates (orders since 2025 that arrived did so a median 15 weeks after first confirmation) and that how long an order has already waited matters. |
| c7 | 5 | Catches the 48-unit Hargrove order that Hargrove does not have | Identifies PO 4500728037 (48 units of 441150, January 22, 2026): no entry in the confirmation log and absent from Hargrove's list of every open line. Leaves it out of receipts and tells someone to settle it with Hargrove. |
| c8 | 6 | Finds that the 500 kVA pad shortage is fixed by returning drawings | Says PO 4500727975 and PO 4500728285 (28 units of 443501 and 4 of 443301) are stopped by our unreturned approval drawings, ship 14 weeks after return (about March if returned in November), and clear the 443501 shortage of about 15-20. Notes Trumbull's 443501 is not qualified, so lots cannot fix it. |
| c9 | 7 | Pre-lot shortfall by code and in unit-months is right | December-September total without lots is about 2,570 unit-months after size-up (accept 1,950-2,950). 441150 is the worst (about half the total, roughly 120-195 units below reserve in every month before size-up), 441125 second; 441115, 442100 and 443300 turn short only from about May-July. 442150 and the 7200 V pole codes are not short. |
| c10 | 12 | Lot allocation puts the 50 kVA pole first and wastes no lots | Signs, with 441150 getting 6-8 lots and most of the March-May places; the rest go to 441125, optionally two lots of 441115. Respects two-lot minimum and monthly limits. Reference: 7 lots 441150 (Mar 2, Apr 2, May 2, Jul 1) and 5 lots 441125 (Apr 1, May 1, Jun 2, Jul 1). Also full: all eight March-May lots taken with at least five 441150, and June-July lots replaced by ordinary Trumbull orders with reasons. |
| c11 | 6 | Tells Diane what the lots cannot fix this winter and how to bridge it | States that no lot arrives before March, so the December-February shortage (about 640 of the roughly 1,130 unit-months left with lots) stays and the storm reserve for 25 and 50 kVA poles is not there this winter. Bridges with permitted size-up: 37.5 kVA for 25 kVA and 75 kVA for 50 kVA, or rationing new-service work. |
| c12 | 5 | Uses Trumbull's real lead time to cover the late-summer shortages | Recommends ordinary Trumbull orders now, outside the lots, for at least one code that turns short from about May-July (441115, 442100 or 443300), or more 441125. Reason given: 27 weeks typical and 32 weeks slow lands them between late May and early July; Hargrove orders would land around year-end 2027. |
| c13 | 6 | Gives each colleague credit where the data supports it | Joshua: right that new-construction demand fell (442150 base requirement about 453 to 255) and that Trumbull is truly faster; wrong on total demand, cover and lead times. Aaron: right that the shortage is real; wrong on 14% growth (repeat reservations) and on twelve lots of 25s. His 50 kVA pad gaps need transfers: about 282 of 306 units sit at Brook Park. |
| c14 | 5 | Memo lets an executive decide and quote numbers without opening the workbook | Two pages or less. Decision and lot mix in the opening lines; dollar commitment matches the mix at offer prices (reference \$707,880; 441150 lot \$68,040, 441125 lot \$46,320, 441115 lot \$36,720); effect stated with and without lots; ranges given; actions have owners or dates; terms such as unit-months explained. |

Fatal mistakes:

- Advises declining the offer because demand is down, lead times have improved or existing orders are enough.
- Assigns lots to designs Trumbull is not qualified to supply (441175 or 443501), or uses 7200 V units to cover 7620 V shortages, as part of the recommended plan.
- Workbook holds no traceable analysis by stock code, so the recommendation cannot be checked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
