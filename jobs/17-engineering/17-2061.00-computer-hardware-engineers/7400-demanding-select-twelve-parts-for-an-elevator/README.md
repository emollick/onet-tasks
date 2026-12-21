# Select twelve parts for an elevator controller board

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7400

> **O\*NET task:** Select hardware and material, assuring compliance with specifications and product requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose parts and materials for twelve open positions on an elevator controller board, prove they meet the requirements, and tell the Change Board what it must approve. |
|:---|:---|
| Employer (invented) | Tremont & Vail Elevator Company, New York, NY |
| To hand over | Excel selection workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 32, 40, 40) |
| Left for a person after the AI | **15 minutes**, so 99.4% of a person's time is saved (three judges: nothing, 15 minutes, 15 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Franklin <kfranklin@tremontvail.com>  
> **Date:** Friday, July 10, 2026, 3:12 PM  
> **Subject:** GC-7 CPU board, pick the open parts
>
> Hey,
>
> Hope you're not buried, because I've got a good one for you. We still have twelve open positions on the GC-7 CPU board: processor, memory, storage, hold-up caps, the 5 V ceramics, resistors, clock chip, field connector, heat pad, laminate, finish and coating. Wanda wants to start cutting POs Monday, and Adam can't start layout until they're settled. Could you pick them?
>
> Everything's in the folder. The requirements are in the PRS, Wanda's candidate list has the quotes, and Hannah pulled the data-sheet pages. The rest is test data, drawings, supplier notices and the returns log. Stick to the candidates on the list, we're not opening it up again. The stuff that's already frozen stays frozen.
>
> Two things back from you, please:
>
> 1. An Excel workbook that will be our selection record. For each position I want the part and how many, the numbers that show it meets the PRS, a backup if there is one, and a line on why each of the others lost. Cost roll-up too. Keep the math live so Adam or Mei can poke at it.
>
> 2. A Word memo, two pages tops, to Rebecca and the Change Board, from engineering. They'll read that and probably not the workbook. Tell them what we're going with and what it costs per board, what you need them to sign and what you recommend, and what Wanda has to order and by when to make the pilot and production dates.
>
> Joe sent a wish list from the service side (it's in the folder). He'll be at the meeting, so cover his points in the memo, whether we're doing them or not, and say why.
>
> If you have to assume something, just write it down and keep going. I'm at my kid's tournament all weekend and won't be looking at email.
>
> Thanks a ton, I owe you lunch.
>
> Karen
>
> Karen Franklin  
> Director, Controls Hardware Engineering  
> Tremont & Vail Elevator Company, New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GC-7\_datasheet\_extracts\_May2026.pdf](inputs/GC-7_datasheet_extracts_May2026.pdf) · PDF, 203 KB
- [GC6\_write\_log\_2026-06.csv](inputs/GC6_write_log_2026-06.csv) · CSV table, 26 KB
- [GC7\_dispatch\_bench\_2026-05.csv](inputs/GC7_dispatch_bench_2026-05.csv) · CSV table, 1.5 MB
- [GCB-7\_candidate\_parts\_BL-7-03.xlsx](inputs/GCB-7_candidate_parts_BL-7-03.xlsx) · Excel workbook, 15 KB
- [HD-2217\_field\_harness.pdf](inputs/HD-2217_field_harness.pdf) · PDF, 42 KB
- [ME-7-011\_GCB-7\_floor\_plan\_and\_stack.pdf](inputs/ME-7-011_GCB-7_floor_plan_and_stack.pdf) · PDF, 43 KB
- [PCN\_register\_GC-7\_2026-07-09.pdf](inputs/PCN_register_GC-7_2026-07-09.pdf) · PDF, 41 KB
- [PRS-GC7-014\_revD\_CPU\_board\_requirements.docx](inputs/PRS-GC7-014_revD_CPU_board_requirements.docx) · Word document, 41 KB
- [RE\_GC-7\_board\_what\_service\_would\_change.eml](inputs/RE_GC-7_board_what_service_would_change.eml) · email, 2 KB
- [SP-112\_iss7\_component\_selection.docx](inputs/SP-112_iss7_component_selection.docx) · Word document, 39 KB
- [TR-0388\_enclosure\_thermal\_test.pdf](inputs/TR-0388_enclosure_thermal_test.pdf) · PDF, 43 KB
- [controller\_returns\_FY24-FY26.xlsx](inputs/controller_returns_FY24-FY26.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GC-7\_Change\_Board\_memo.docx](output/GC-7_Change_Board_memo.docx) · Word document, 41 KB
- [GCB-7\_selection\_record.xlsx](output/GCB-7_selection_record.xlsx) · Excel workbook, 266 KB

GC-7\_Change\_Board\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GC-7_Change_Board_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GC-7_Change_Board_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> All twelve parts are picked. The selection record (Excel) and the Change Board memo (Word, two pages, dated Monday July 13) are ready.
>
> **Cost:** The twelve parts come to **\$150.76 per board, \$4.76 over the \$146.00 ceiling**. Every Class 1 requirement is met on paper, and cost is the only limit missed. The memo asks Rebecca to sign a cost deviation, about \$29,600 over the program.
>
> The other option she could sign is 4 GB memory at \$137.36. I recommend against it: it leaves software 3.5 GB, the spec asks for 4.0, and software already peaks at 3.3.
>
> **Dates that can't slip**
> - **Monday, July 13 (July 17 at the latest):** Wanda orders the 40 pilot processors from the factory. The order must say date code 2628 or later. The maker changed the lid height in June, and the older parts would crush the heat pad. The distributor's stock is probably the old version.
> - **August 3:** The production memory order goes out, after Rebecca signs. It has a 26-week lead time. The pilot boards use a discontinued Hanseo part as a stand-in.
> - **August 28:** Adam releases the layout files so the pilot boards can be ordered.
>
> **Joe's list**
> - **Heavy gold connector:** No. His log points to tin rubbing on gold, so we go back to the GC-5 tin header.
> - **Coating:** Yes, but acrylic. His resistor failures look like sulfur, not water, and silicone could foul the relays on RIO-4.
> - **Hold-up caps:** Longer-life ones, because the biggest don't fit.
> - **Harness:** It stays as it is.
>
> **Please check**
> - The laminate limits come from my knowledge of IPC-4101, because the standard isn't in the folder. Check them against your controlled copy.
> - The silicone and relay concern is engineering judgment. The log shows no such failure.
> - The clock chip, heat pad and finish each have one source and no published supply date. Wanda should get those in writing.
> - The processor's speed margin is 14 ms, measured on a cool bench. Mei should rerun the test hot on the pilot.
> - The 40 pilot board serials are blank in the record until they're assigned.
>
> The other assumptions are on the workbook's Assumptions sheet.
>
> Files are in output/:
> - GCB-7_selection_record.xlsx
> - GC-7_Change_Board_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The part choices, costs and order dates hold up against the supplied files, and the memo gives the Board a clear decision. The early-ordering point and two typed-in supply dates are small gaps that wouldn't change the choices.
- **15 minutes** (counts). The part choices, costs and urgent dates hold up against the source files. But the memo has 900 boards' worth of parts, including bare circuit boards, bought before testing, without telling the Board about that risk or the later deadlines.
  - Tell the Board in the memo that ordering by September 30 commits about \$103,600 before any pilot board is tested, and give the later dates, especially for bare boards. (15 minutes)
- **15 minutes**. The part choices, costs and approval request are sound and well supported. But the memo tells purchasing to buy a year's parts, including custom circuit boards, before the design is tested, without warning the Board.
  - In the memo, say the September 30 orders commit about \$103,600 before pilot boards are tested; give the later delivery-driven dates and advise extending quotes or holding bare boards. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to order everything else for 900 boards by September 30 because quotes expire. It omits that this commits about \$103,600 before any pilot board is tested, and that delivery deadlines run from mid-November to January. *(missing)*
2. The workbook says every sheet updates when a part is changed, but the memory and storage supply dates are typed in. Pick the 4 GB or the discontinued memory and it still shows supply to 2035 and a pass. *(does not work)*

The verdict: The part choices, calculations, \$150.76 cost and urgent order dates are right, and the memo is clear. But it does not warn that the September 30 orders come before pilot testing, and some workbook supply dates stay wrong when a part is changed.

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
| What it does best | It picks all twelve parts correctly, catching the processor lid change, the discontinued memory and the tin-on-gold connector fault, with live calculations behind each choice. | It catches the buried supplier notices, corrosion causes and price-break rules, so all twelve picks meet every must-have requirement, with live calculations behind them. | It picks twelve parts that hold up against the source files, catching the processor lid change, the discontinued memory and the tin-on-gold connector fault. |
| What holds it back | The memo tells Wanda to buy nearly all first-year parts by September 30 without saying this commits about \$103,600 before any pilot board is tested. | The memo has Wanda commit to about \$103,600 of production parts by September 30 without telling the Board this comes before any pilot board is tested. | The memo tells Wanda to order nearly everything for 900 boards by September 30 without saying this commits about \$103,600 before pilot testing. |
| Why this grade | The choices, costs and critical order dates hold up against the files, and the two-page memo gives the Board a clear decision. The unflagged early spending and a few typed-in supply dates are fixable and change no selection. | All twelve parts hold up against the source files, and the memo gives the Board a clear choice, dates and answers to Joe. The unflagged early spending and a few typed-in supply dates are fixable and change no pick. | The part choices, cost overrun and order dates are sound, and the two-page memo gives the Board a clear decision. The unflagged early spending and some typed-in supply dates need fixing, but neither changes the selections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Price breaks and roll-up rebuilt from BL-7-03 under SP-112 section 4: \$150.76, \$4.76 over. Options B \$137.36, C \$146.06, D \$145.81 and the \$143.97 at 1,000 pieces all agree.
- Dispatch 99.9th percentile recomputed from the bench CSV (8 cars, 60 landings): AR5540-I with ECC 236.0 ms, LX-322-I 283.0 ms, AR5530-I 241.0 ms. All match.
- Heat recomputed: 20.87 W total, TR-0388 section 4 (in cabinet) used. DRAM case 87.6 C, storage 78.0 C, junction 86.2 C. All match and pass PRS 5.2.
- Hold-up bank: 2,852 uF needed, 3,180 uF left at end of life, 14.0 years on the PRS profile. All match.
- Storage wear recomputed from all 720 log hours scaled to 10 Hz and 8 cars: 107.7 TB against 384 TB. eMMC TLC fails at 282 TB against 192 TB. All match.
- Ceramics 70.6 uF, clock 52.9 s, pad compression 10.6 to 47.2 %, lid force 128 N and PCIe loss 5.52 dB all recomputed and agree.
- PCN register applied correctly: new 2.45 mm lid with date code 2628 or later, Hanseo 64 Gb end of life, Ostrand firmware note.
- Returns log recounted: 174 returns, average visit \$1,136, J1 returns 3 on GC-5 and 38 on GC-6, 31 of 37 resistor returns beside laundries or ejector pits. All match the memo.
- Order dates recomputed: July 17, August 3, August 28 and September 28 are right for the quoted lead times, and distributor stock covers the pilot quantities.
- Memo checked: two pages, readable, covers parts, cost, signature, recommendation, orders and all of Joe's points.
- All 77 candidates have a reason that agrees with the data sheets. Every backup named passes the requirements.
- Workbook recalculated in LibreOffice with no errors. Changed memory, storage, capacitor and temperature inputs: numeric checks respond, but the supply-date lines for memory and storage do not.

Inspector 2:

- Recomputed the 99.9th percentile dispatch time from the bench CSV for every processor: AR5540-I 236 ms with ECC on, LX-322-I 283 ms, AR5530-I 241 ms. All match.
- Recomputed enclosure heat (20.87 W), zone rises, and junction, DRAM and storage case temperatures from TR-0388 section 4. All match and pass with the 5 C margin.
- Recomputed pad compression (10.6 to 47.2 %) and lid force (128 N) using the PCN 26-0417 lid height. Correct. No listed pad fits the other heights.
- Recomputed write volume from the GC-6 log (62.5 / 17.5 / 47.5 MB/h) and scaled it per PRS 4.5: 107.7 TB against 384 TB. Correct.
- Recomputed hold-up capacitance (3,180 uF against 2,852 uF), capacitor life (14.0 years), ceramic capacitance (70.6 uF), clock error (52.9 s) and PCIe loss (5.52 dB). All correct.
- Checked prices, price breaks, AVL status, lead times and stock against BL-7-03. The total of \$150.76 is right, and every pick is the cheapest candidate that passes.
- Checked options A to D, the \$29,600, \$53,800 and \$83,400 program figures, the 66-swap break-even and the \$143.97 figure. All reproduce.
- Counted the returns log: 3 against 38 J1 returns, 37 resistor returns with 31 beside laundries or ejector pits, 7 silver-creep returns, mean visit cost \$1,136. All match.
- Checked order dates by counting weeks back from 2 Oct 2026 and 1 Feb 2027. July 17, Aug 3, Aug 28 and Sept 28 are right. The Sept 30 date comes from quote expiry, not lead time.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no errors.
- Changed the picks for memory, storage, processor and hold-up caps. Cost, thermal and orders update, but typed supply dates do not.
- Viewed both memo pages: two pages, readable, and all of Joe's points are answered.
- Checked the PCN register against the picks: the lid change, the Hanseo end-of-life notice and the Ostrand firmware change are all handled.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PICKS (quantity, unit price, extended): U1 AR5540-I 1 x 34.85. U2 TS4X64-I 1 x 28.60. U3 OS3-128H-I 1 x 39.60. C201 NT35-272 2 x 3.55 = 7.10. C310 KM1206X7R1A226K 6 x 0.187 = 1.122. Resistors RAS0603 214 x 0.0079 = 1.6906. U7 LT3350 1 x 2.95. J1 CT508-24H-F-SN 1 x 4.15. TP1 MA-300-2.5 1 x 4.35. PCB RW-175F 1 x 21.60. Finish ENIG 1 x 3.60. Coating BW-AR20 1 x 1.15. TOTAL \$150.76, over by \$4.76 (3.3 %). A search of all combinations of processor, memory, storage and hold-up capacitor found this to be the cheapest set that meets every requirement except cost.
   - The work **agrees**
2. HEAT. Board input = (6.8 + 1.1 + 1.7 + 1.9) / 0.88 = 13.07 W. Add RIO-4 5.6 and COM-2 2.2: 20.87 W. Interpolating TR-0388 section 4 (in cabinet, not the open-bench table): Zone A +33.2, Zone B +28.1, Zone C +22.0, boss +21.1. At 50 C cabinet air: DRAM case 50 + 33.2 + 4.4 = 87.6 (limit 90; above 85 the refresh rate must be doubled, which is worth telling Mei). Storage case 50 + 22.0 + 6.0 = 78.0 (limit 80). Processor junction 71.1 + 6.8 x (0.90 + 1.32) = about 86 (limit 100). X5R parts sit at 83.2 against 80 allowed, so they fail.
   - The work **agrees**
3. PROCESSOR. 99.9th percentile, eight cars, 60 landings: AR5540 236 ms, AR5530 241, NX-6480 158 and LX-322 283 (all in-line ECC on), CM-1450E 171. LX-322 passes only with ECC off (241). P8M has no DRAM ECC. AR5530 supply ends June 2030, and at its 2.85 mm height no pad fits at every tolerance extreme. CM-1450E is hot and costs \$61.
   - The work **agrees**
4. MEMORY. In-line ECC takes one eighth, so 4 GB gives 3.5 and 8 GB gives 7.0. WM4L48-IT uses 24 Gb die, which the processor cannot address. HL4-64G-C is rated 85 C and is end of life. HL4-64G-I is end of life (last orders 30 November 2026). TS4X64-A passes but costs \$41.50 and has a 16-week lead time with 12 in stock.
   - The work **agrees**
5. STORAGE. GC-6 log for June: trace 1.50, event 0.42, system 1.14 GB a day. GC-7: 1.50 x 5 x 8/6 + 0.42 x 8/6 + 1.14 = 11.7 GB a day, about 51 TB over 12 years. NAND writes = host x write amplification, against capacity x rated cycles: CE-64T-I 282 against 192 TB, fails although its headline TBW is 180. VQ-256 267 against 256, fails. OS3-128H-I 108 against 384, passes. CE-64P-I and OS3-128F-I pass endurance but fail hold-up. CN-128H-C is a 0 to 70 C part.
   - The work **agrees**
6. HOLD-UP. Energy = 13.07 W x 0.040 s = 0.523 J. C = 2E / (21.6^2 - 10^2) = 2,852 uF at end of life. Divide by 0.8 and 0.8: 4,456 uF nominal (4,844 with the 92 % cold factor). Two NT35-272 give 5,400. NHL35-472 is 41.5 mm tall (limit 28). ELR35-332 is not on the approved list. NPA35-561 gives 1,680 uF at most.
   - The work **agrees**
7. LIFE. Air at the slots is 53.1, 68.1 and 78.1 C for 30, 45 and 25 % of the time. Life = rated hours / sum of (share / 2^((rated temp - air)/10)). NT35-272 and KTX35-182 14.0 years. KLX35-222 11.2. KLH35-332 7.0. With NX-6480-I: NT35-272 9.9. Using 50 C all the time would fail every part, and is wrong because PRS 3.2 sets the profile.
   - The work **agrees**
8. PAD. Gap = 4.20 +/- 0.20 less 2.45 +/- 0.15 = 1.75 +/- 0.35. Compression with pad tolerance: 2.0 mm, no contact to 35 %; 2.5 mm, 10.6 to 47.2 %; 3.0 mm, 26 to 56 %. Force for MA-300-2.5 at 47 % is about 243 kPa x 529 mm2 = 128 N. MA-550H-2.5 is about 490 N. Both silicone 2.5 mm pads pass fit and force, so the relay contacts are the only reason to reject them.
   - The work **agrees**
9. CERAMICS, six pieces, after tolerance, bias, 15 % temperature and ageing: KM1206X7R1A226K 71 uF. SC1206X7R1A226 70. KM1206X7R0J226M 51. SC1206X7R1E106 37. SC0805X5R1A226 37. SC1206X5R0J476 75, but X5R fails on temperature. The 1210 part does not fit. Slightly different ageing arithmetic is fine.
   - The work **agrees**
10. CLOCK. Limit is 60 s in 90 days = 7.7 ppm. LT3350 6.8 ppm (53 s). OM810 9 ppm (70 s). Plain crystals drift about -75 ppm at 72 C. OT-32T passes at \$6.40.<br>LAMINATE. IPC-4101/126 and /129 minimums: Tg 170 C, Td 340 C, Z expansion 3.0 % at most, T288 15 min. SM-135, SM-170D and RW-150F fail. Trace loss for 7.8 in. and four vias: RW-175F 5.5 dB against 6.0. RW-LL4 and polyimide pass but are far more than is needed.
   - The work **agrees**
11. FINISH AND COATING. HASL fails co-planarity. OSP and immersion tin fail storage time. Immersion silver passes on paper but corrodes in sulfur. Urethane and parylene cannot be reworked at the depot. BW-AS12 contains 20 % silicone.<br>J1. J1-04 has no flange. J1-05 is UL 94 V-2.
   - The work **agrees**
12. ORDERS. Pilot by 2 October 2026: 40 HL4-64G-I from stock. 80 NT35-272 from the 160 in stock, because its 18-week lead time misses the date. AR5540-I and the ceramics are at 11 weeks and must be ordered by 17 July (13 July gives 28 September). Production by 1 February 2027: TS4X64-I by 3 August 2026, NT35-272 by 28 September 2026.
   - The work **agrees**
13. JOE'S FOUR POINTS. Thicker gold: no, go to tin. Silicone coating: no, coat with acrylic and fix the resistors and finish. Biggest capacitors: no, use high-temperature ones, because heat life is the limit. Leave the harness alone: yes.
   - The work **agrees**
14. OTHER DEVIATIONS. Using the end-of-life memory for production would give \$146.06, still over, and SP-112 bars it. The 4 GB part gives \$137.36 and is the only single Class 2 change that gets under the limit.<br>RETURNS LOG. GC-6: J1 38 returns, \$37,855. Resistors 26, \$37,350. Via growth 7, \$10,390. Together 71 returns and \$85,595. Small differences in how a marker or worker groups free-text rows are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Heat links the choices. NX-6480-I is faster and \$3.45 cheaper (candidate list, bench file), but its extra 4.2 W raises the air temperature in the sealed enclosure (TR-0388, section 4). Capacitor life, DRAM and storage limits then fail. A professional works out the whole box before settling the processor.
- Storage and hold-up are one decision. The cheaper drives need far more hold-up energy (flush times in data-sheet extract 4, slots and height in ME-7-011). 'Power-loss protection' on OS3-128F-I is firmware only. Paying more for storage is what makes the board feasible.
- Capacitor life must average the wear rate, not the temperature. The average makes the 8,000 h part look good for 13.6 years. The correct figure is 11.2. The life rule itself is not in the files.
- Joe's email asks for thicker gold at J1. The harness drawing HD-2217 shows tin contacts that cannot change. The returns log shows the trouble began when the header became gold. Expert knowledge: gold against tin frets. The fix is to go back to tin.
- Joe's email asks for silicone coating, and the best-value heat pad is silicone. TR-0388 mentions, in an equipment table, 16 flux-protected relays in the same sealed enclosure. PRS 3.5 bars harm to other assemblies. Expert knowledge: silicone vapor ruins switching relay contacts.
- The returns log describes sulfur damage without naming it, and Joe calls it moisture. It rules out ordinary thick-film resistors and immersion silver, though both pass every written test figure.
- Arrowmere's notice cuts the processor height by 0.40 mm. With the data-sheet height the 2.0 mm pad looks right. With the real height it can miss the processor altogether.
- The only 8 GB memory that can be released for production has a 26-week lead time, and the one in stock is at end of life. The answer is one part for the pilot and another for production.
- No fully compliant set meets the \$146.00 limit. A worker who misses the silicone and sulfur points gets \$144.27 (or \$145.32 with the gold flash header) and wrongly reports success. The cost limit is Class 2 and is the right thing to give.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Processor is AR5540-I, and the faster, cheaper NX-6480-I is rejected because of its heat inside the sealed box. | Picks U1-05 (AR5540-I). Uses the bench result with in-line ECC on, eight cars, 60 landings: 99.9th percentile about 236 ms against 250. Shows that NX-6480-I raises total heat in the enclosure from about 20.9 W to about 25.6 W and so breaks something else. Any one of these is enough: best hold-up capacitor falls to about 9.9 years against 12, DRAM case about 93.6 C against 90, storage case about 81.9 C against 80. |
| c2 | 10 | Storage is OS3-128H-I, with storage and hold-up bank decided together. | Picks U3-06 (OS3-128H-I) because its on-board capacitors cut the hold-up time to the 40 ms ride-through. Shows that the cheaper drives cannot be held up: CE-64P-I needs 105 ms, about 10,900 uF nominal, and OS3-128F-I needs 155 ms, about 17,100 uF, against at most 9,900 uF in three slots within 28 mm. Says that the OS3-128F-I 'power-loss protection' is firmware only and does not save data in flight. |
| c3 | 9 | Hold-up bank is two NT35-272, with life from a time-weighted temperature calculation and end-of-life capacitance. | Picks C2-05, quantity 2 (5,400 uF). Need is about 4,460 uF nominal (4,400 to 4,900 accepted) after 20 % tolerance and 20 % end-of-life loss. Life is about 14.0 years (13 to 15 accepted) using the doubling-per-10 C rule, air at the slots 28 C above cabinet, and the wear rate averaged over the 25/40/50 C profile. Rejects KLX35-222 (8,000 h at 105 C) at about 11.2 years. Three KTX35-182 also meets the requirements at \$1.15 more and earns full marks if justified. |
| c4 | 10 | Field connector is the tin-plated header, and Joe's thicker gold is refused for the right reason. | Picks J1-06 (CT508-24H-F-SN). Says the harness contacts are tin, and that gold mated to tin suffers fretting corrosion (tin oxide debris builds up under small movements), so thicker gold does not cure it. Supports it with the returns log: 38 J1 returns from 1,310 GC-6 units with gold flash, against 3 from 1,940 GC-5 units with tin. |
| c5 | 11 | No silicone in the heat pad or the coating, because silicone vapor harms the relay contacts on RIO-4. | Picks an acrylic pad (MA-300 series) and an acrylic coating (BW-AR20 or KP-AR3). Says why: silicone vapor in a sealed, warm box forms insulating silica on switching relay contacts, and the RIO-4 relays next to this board are not hermetically sealed. Applies this to both parts and tells Joe why his silicone coating is refused. |
| c6 | 9 | Resistor and board finish choices answer sulfur corrosion, not just moisture. | Reads the returns evidence (dark crystals at resistor ends, rising or open values, dark growth from bare vias on silver-finished boards, rooms by ejector pits and laundries) as sulfur attack on silver. Picks a resistor tested to ASTM B809 (RAS0603, or DSR0603 or DTF0603 with a reason) and ENIG in place of immersion silver. Says that coating alone, silicone above all, would not stop it. |
| c7 | 7 | Heat pad is 2.5 mm thick, worked out from the new processor height in the supplier notice. | Uses the height 2.45 +/- 0.15 mm from Arrowmere PCN 26-0417, not 2.85 mm from the data sheet. Gap is 1.40 to 2.10 mm. MA-300-2.5 (TP-04) is compressed about 11 % to 47 % with pad tolerance, or 16 % to 44 % without it. Shows force of about 128 N (115 to 130 accepted) against 150 N, or rejects MA-550H-2.5 on force (well over 400 N). |
| c8 | 7 | Memory plan uses TS4X64-I for production and HL4-64G-I for the pilot, with quantities and an order date. | Production is TS4X64-I (U2-06). At 26 weeks it cannot make the 2 October pilot, and must be ordered by 3 August 2026 for 1 February 2027. Pilot uses 40 HL4-64G-I from distributor stock as a recorded substitute, and it is not used for production because of Hanseo notice EOL 26-08. |
| c9 | 4 | Board cost for the twelve positions is \$150.76, which is \$4.76 over the \$146.00 limit. | Total of \$150.76 (within \$0.05), using the 500-piece price for parts used once per board, the 1,000-piece price for capacitors and the 10,000-piece price for resistors, and states the miss. If the choices differ in an accepted way (KTX capacitors, DSR resistors, KP-AR3 coating), the total must be right for those choices. |
| c10 | 7 | Memo asks for a cost deviation, and weighs it against at least one real alternative. | Recommends that the Change Board accept the cost miss of about \$4.76 a board and does not bend any Class 1 requirement. Puts it in life terms: about \$4,300 a year, or about \$30,000 over 6,300 boards. Compares it with field cost (a visit averages about \$1,136; GC-6 connector and corrosion returns cost about \$85,600 in three years). Says that the 4 GB memory option would bring the board to \$137.36, but leaves only 3.5 GB against 4.0 required and 3.3 already in use, and cannot be fixed later. |
| c11 | 6 | Ceramic capacitor, clock and laminate choices are each backed by the right worst-case figure. | Two points each. Ceramic: KM1206X7R1A226K, about 71 uF effective (65 to 77 accepted) against 60, with the 6.3 V X7R part short at about 51, and X5R out on temperature. Clock: LT3350, 6.8 ppm or about 53 s in 90 days against 60, counting ageing. Laminate: RW-175F (or SM-180P), checked against real IPC-4101/126 values: Tg 170 C, Td 340 C, Z expansion 3.0 %. Rejects SM-170D because its Td is 308 C although its Tg is 172 C. |
| c12 | 4 | Every backup named meets the same requirements, and positions without one say 'none'. | Backups come only from this list: U2 TS4X64-A; U3 OS3-080S-I; C201 KTX35-182 (three); C310 SC1206X7R1A226; resistors DSR0603 or DTF0603; U7 OT-32T + OM800; laminate SM-180P, RW-LL4 or SM-PI85; finish ENEPIG; coating KP-AR3. Processor, J1 and heat pad say 'none'. |
| c13 | 3 | Workbook calculations are live, so changing an input changes the results. | Thermal, hold-up, life, pad and cost results are formulas driven by visible input cells. Changing processor power changes temperatures and capacitor life without retyping. |
| c14 | 3 | Memo can be acted on by a program manager who never opens the workbook. | Two pages or fewer. The decision needed and its cost are near the top, the order list has parts, quantities and dates, and each of Joe's four points gets a plain yes or no with a reason. Terms are explained or avoided. |

Fatal mistakes:

- The set sent for release breaks a Class 1 requirement in a way that stops the product working in the field, such as a hold-up bank that cannot save committed data, a heat pad that does not touch the processor, or a processor with no ECC.
- The memo tells the Change Board that everything meets the requirements including cost, when the chosen set does not.
- One or more of the twelve positions has no part chosen, so layout and purchasing cannot start.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
