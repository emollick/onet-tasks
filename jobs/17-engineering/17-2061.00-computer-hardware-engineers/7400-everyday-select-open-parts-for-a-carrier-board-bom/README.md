# Select open parts for a carrier board BOM

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7400

> **O\*NET task:** Select hardware and material, assuring compliance with specifications and product requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose primary and alternate parts and materials for ten open lines on a food-sorter circuit board, prove each meets requirements, and complete the bill of materials. |
|:---|:---|
| Employer (invented) | Applegate Sorting Systems, Inc., Medford, OR |
| To hand over | Excel workbook: completed bill of materials, part selection record and candidate list |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Justin Begay  
> **From:** Svetlana Marquez  
> **Date:** Friday, April 17, 2026  
> **Re:** 610-0487 Rev C, the ten open parts
>
> Hi Justin,
>
> Thank you so much for picking this up. I'm on leave from Monday, and it's a relief to know the carrier board is with you.
>
> The Rev C BOM is done except for ten lines: the laminate, F1, D1, Q1, C1/C2, the eMMC, the camera magnetics, the camera connectors, the PHY oscillator and the SoC gap pad. Please select a primary and an alternate for each, show that they meet the HRS and our derating standard, and finish the workbook so it can go to release.
>
> What I need back is one file, the completed BOM workbook (.xlsx), saved as `610-0487_RevC_BOM.xlsx`:
>
> - **BOM tab:** all ten lines filled in and closed.
> - **Selection Record tab:** every check for each part, with the numbers.
> - **Candidates tab:** every library part in those ten classes, and why it was used or not.
>
> I did the battery (BT1) and the coating (MP5) first, so you can follow those two as the pattern. Just carry on below them.
>
> In the folder:
>
> - `610-0487_RevC_BOM_draft.xlsx`
> - `HRS-0487_RevC_Hardware_Requirements.docx`
> - `ES-0412_RevF_Component_Selection_and_Derating.pdf`
> - `component_library_export_2026-04-15.xlsx`, which Joshua pulled this week. Please stay within it, as there's no time to qualify anything new before the pilot.
> - `610-0487_RevC_open_positions.xlsx`, my notes on what each part sees
> - `610-0487_RevC_input_stage_and_SoC_stack.pdf`, which has the input schematic and Kevin's gap stack
>
> Start with D1, because Q1 and C1/C2 depend on its clamp voltage. If a part turns out to have no alternate, the standard says how to note it.
>
> Donald reviews it on Thursday the 23rd, and Carlos places the pilot orders for 25 boards on Friday the 24th. Donald likes to follow the arithmetic, so please keep the working in the record.
>
> Thanks again, Justin. I know it's in good hands.
>
> Svetlana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [610-0487\_RevC\_BOM\_draft.xlsx](inputs/610-0487_RevC_BOM_draft.xlsx) · Excel workbook, 22 KB
- [610-0487\_RevC\_input\_stage\_and\_SoC\_stack.pdf](inputs/610-0487_RevC_input_stage_and_SoC_stack.pdf) · PDF, 47 KB
- [610-0487\_RevC\_open\_positions.xlsx](inputs/610-0487_RevC_open_positions.xlsx) · Excel workbook, 8 KB
- [ES-0412\_RevF\_Component\_Selection\_and\_Derating.pdf](inputs/ES-0412_RevF_Component_Selection_and_Derating.pdf) · PDF, 50 KB
- [HRS-0487\_RevC\_Hardware\_Requirements.docx](inputs/HRS-0487_RevC_Hardware_Requirements.docx) · Word document, 41 KB
- [component\_library\_export\_2026-04-15.xlsx](inputs/component_library_export_2026-04-15.xlsx) · Excel workbook, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [610-0487\_RevC\_BOM.xlsx](output/610-0487_RevC_BOM.xlsx) · Excel workbook, 39 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Svetlana,
>
> The Rev C BOM workbook is finished, with all ten lines closed and ready for Donald on Thursday. Nine lines have a primary and an alternate. The camera connectors (J3-J6) have no alternate and are marked single source.
>
> | Line | Primary | Alternate | Tightest check on the primary (applied / limit, lead time aside) |
> |---|---|---|---|
> | Laminate | NC-370ML | YM-6N | Decomposition temperature, 0.94 |
> | F1 | HS24-4000 (4 A) | BTS2410-4R0 | Continuous current, 0.93 |
> | D1 | TSB33CA | NSMB-33B | Working voltage, 0.97 |
> | Q1 | TPD100P060 | NKP10P055D | Junction temperature, 0.93 |
> | C1/C2 | VHY101M1H1010 | KHL50V101-F10 | Surge, 0.95 (0.97 with the alternate D1) |
> | eMMC | OME128T3-I | SVE128-T5W | Write endurance, 0.70 |
> | Magnetics | PM5G-24P720 | EV10G-1P1000 | Isolation, 1.00; PoE current, 0.98 |
> | Connectors | LM12X-8F-PR16 | None | Mating cycles, 1.00 |
> | Oscillator | CX32-50.0-33-25 | QO3225-50M0-3V3-B | Frequency error, 0.74 |
> | Gap pad | TV-A40-200 | GSF-35-2.0 | SoC lid 77.6 °C against 80 °C, 0.97 |
>
> - **D1 clamp voltage:** it clamps at 47.74 V, or 48.62 V with the alternate. I checked Q1 and C1/C2 against both, so any mix of primaries and alternates works.
> - **Magnetics:** the primary is class A because no class P part passes. The 600 mA class P part derates to 510 mA.
> - **Cost and lead:** material comes to \$671.77 per board, and the longest quoted lead is 7 weeks.
>
> **To settle before Carlos orders on Friday the 24th**
> 1. **Board lead time:** the laminate is quoted at 4 weeks and Cascade's process-only fab at another 4. If Cascade can't start until the laminate arrives, that is 8 weeks, one week past 12 June. NC-370ML is already the fastest laminate that passes, so someone needs to ask Cascade whether they hold stock or can overlap the two.
> 2. **Minimum order quantities:** at the library minimums, the ten primaries cost about \$13,400, against about \$2,700 for what 25 boards use. The eMMC (152 pieces), Q1 (2,500) and the magnetics (500) account for most of that. Carlos may want to ask for smaller lots.
> 3. **Connector seal material:** the library doesn't name it. Please have Lindqvist confirm it isn't silicone (ENV-05).
>
> **For the assembly drawing:** C1/C2 (10.2 mm) and J3-J6 (18 mm) are over 8 mm tall, so ENV-06 requires staking. MP7 is already on the BOM for this.
>
> I changed the BOM status to "COMPLETE, 0 lines open, for review". The completed, reviewed and released fields are blank for signature, and your BT1 and MP5 entries are unchanged.
>
> The file is `output/610-0487_RevC_BOM.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten parts are correctly chosen against the rules and the library, with the arithmetic shown and every candidate explained. The blank "Completed by" space changes no part or order, and can be signed at review.
- **Nothing** (counts). All ten parts are correctly chosen, the sums agree with the source data, and every rejected part has a sound reason. The blank sign-off name changes nothing about what is reviewed or ordered.
- **Nothing**. All ten open parts are chosen correctly from the library, with the arithmetic shown and every rejected part explained. The blank "Completed by" space is a signature formality that changes nothing about the review or the orders.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The parts list header now says the work is complete, but the "Completed by" space beside it is still empty. It should show the name of the person who finished it and the date, as the "Prepared" entry does. *(missing)*

The verdict: All ten open parts are chosen correctly, with sound arithmetic, valid alternates and a correct reason for every library part used or rejected. The only fault is a blank \"Completed by\" entry in the header, which takes a moment to fill in.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All ten parts and their alternates are correctly chosen, with live formulas and written-out arithmetic the reviewer can follow line by line. | All ten parts are chosen correctly, with every check worked in live formulas and either surge clamp proven against either transistor and capacitor. | All ten parts are correctly chosen, and the arithmetic is shown for both primary and alternate, including Q1 and the capacitors checked against either D1 clamp voltage. |
| What holds it back | The header says complete but "Completed by" is blank, and the lead-time and seal-material warnings sit deep in the record. | Open points, such as the laminate possibly arriving a week late, sit in note cells, and "Completed by" is blank. | The header says complete but "Completed by" is blank, and the possible eight-week laminate-plus-fab delay is mentioned only in a record note. |
| Why this grade | Every selection follows the company standard and the numbers check out. It also tests backup part combinations and flags a possible one-week board delay. Most engineers would slip somewhere across this many checks; the only fault is a blank sign-off. | Every part choice follows the company standard, the arithmetic holds and every library part is accounted for. It also catches a possible board delivery delay. Most engineers would slip on at least one selection or check. | Every selection follows the company standard and avoids the traps in the parts library. The working can be followed line by line, and real delivery and sealing risks are flagged. Only a blank sign-off field needs fixing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten open parts are filled in correctly, backed by arithmetic that matches the source data and company rules. Every library part is accounted for, and the ordering risks are clearly flagged. It can go to Donald's review as it stands.
- **Nothing** (counts). All ten parts are correctly chosen from the approved library, the arithmetic holds, and every candidate is accounted for. The ordering questions are flagged clearly in the message, so it can go straight to Donald's review.
- **Nothing**. All ten open parts are chosen by the company's rules, with correct figures and shown working. Every library part is accounted for, and real ordering risks are flagged. It can go to Thursday's review as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The parts list is complete and ready for review: all ten open parts are correctly chosen, with the arithmetic shown and every library part accounted for. It also flags real ordering risks, such as board lead time and minimum quantities. No mistakes were found.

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
| What it does best | All ten parts are chosen correctly under the company standard, with live arithmetic for every check, including each surge clamp option against the parts behind it. | All ten selections follow the standard's rules, with live ratio formulas and written working, including Q1 and capacitors checked against both surge clamps. | All ten parts are correctly chosen under the standard, with live formulas and written arithmetic, including surge checks against both the primary and alternate clamp. |
| What holds it back | Stress ratios use numbers typed into each formula instead of linked cells, so a changed clamp voltage would not carry through automatically. | The possible 8-week laminate-plus-fab sequence and the minimum-order costs are left for others to settle, with the laminate line already marked closed. | Order-quantity costs and the seal question sit mainly in the message, and the lead-time risk is easy to miss in the workbook itself. |
| Why this grade | Every part choice and rejection I checked holds up, and the working is easy to follow. It also warns about a possible eight-week board lead time and costly minimum orders, which many engineers would miss. | Every part choice and calculation I checked holds up, and every library part has a sound reason. It also warns of schedule, order-quantity and seal-material risks that many experienced engineers would miss before ordering. | Every part choice and calculation holds up against the requirements, every library part is accounted for, and it warns of a schedule clash and costly minimum orders that many engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all ten selections from the HRS, ES-0412, the open-positions sheet, the drawing and the library before comparing. Every primary and alternate matches, including no alternate for J3-J6.
- Checked all 92 library parts against the Candidates tab. Every part is listed once, with the right MPN, description and preference class, and the rejection reasons hold.
- Checked the ten filled BOM lines against the library. CPN, maker, MPN, cost, lead and alternate all agree.
- Recalculated the BOM. All 69 lines extend correctly, the total is \$671.772 and the longest lead is 7 weeks, as stated.
- D1 clamp: 47.74 V primary and 48.62 V alternate against a 54 V limit. The TSA33CA (56.5 V) and TSB36CA (56.0 V) are correctly rejected.
- Q1: surge VDS is 79.74 V and 80.62 V against 90 V. Junction is 101.9 °C against 110 °C, and 101.3 °C against 135 °C. Correct.
- F1: 2.70 A and 2.73 A derated against 2.50 A needed. Pulse limits are 3.30 and 3.06 A²s against 1.2 A²s. Correct.
- C1/C2: DC voltage, surge with both D1 parts, ripple, 160 µF minimum and life (181,000 h and 113,100 h) are all correct.
- eMMC: 216 TB needed against 307.2 TB, and 48 GB of space needed. Correct.
- Laminate loss: 4.93 dB and 5.23 dB against 6.0 dB, and NC-180HR at 6.95 dB. Correct.
- Magnetics 612 mA, connector contacts 350 mA, oscillator ±37 and ±31 ppm. All correct.
- Gap pad: gap 1.25 to 1.75 mm, 12.5% and 37.5% compression, 210 and 240 kPa, lid 77.6 and 78.6 °C. All correct.
- Compared the draft with the submission cell by cell. BT1, MP5 and the other closed lines are unchanged, and the signature fields are blank.
- Message figures: minimum-order cost comes to about \$13,390 and 25-board use to about \$2,700. The 8-week laminate plus fab lead and the 12 June date also check.
- Looked at the BOM, Selection Record and Candidates page images. Nothing is cut off or overlapping enough to mislead, and there are no hidden rows, columns or sheets.

Inspector 2:

- Worked out all ten selections independently from the HRS, ES-0412, the library and the open-positions sheet: every primary and alternate matches the submission, and J3-J6 is correctly single source.
- D1: surge current 23.81 A; clamp 47.74 V primary and 48.62 V alternate, against a 54 V limit. Correct.
- Q1: surge VDS 79.74 V and 80.62 V against 90 V; TJ 101.9 °C against 110 °C and 101.3 °C against 135 °C. Correct.
- F1: 2.50 A against 2.70 A and 2.73 A; pulse limits 3.30 and 3.06 A²s against 1.2 A²s. Correct.
- C1/C2: voltage, surge with either D1, ripple, 160 µF at low tolerance, and life of 181,000 h and 113,100 h. Correct.
- eMMC: 216 TB of writes against 307.2 TB; 48 GB needed against 128 GB. Correct.
- Magnetics: 720 mA part derates to 612 mA and the 600 mA class P part to 510 mA, so going to class A is justified.
- Oscillator: 37 and 31 ppm over 10 years against 50 ppm; jitter within the limit. Correct.
- Gap pad: gap 1.25 to 1.75 mm, 12.5% and 37.5% compression, 210 and 240 kPa, lid 77.6 and 78.6 °C. Correct.
- Laminate: trace loss 4.93 and 5.23 dB against 6.0 dB; all MTL requirements met. Correct.
- Candidates tab: all 92 library parts are listed once, descriptions and preference classes match the library, and the rejection reasons hold.
- BOM tab: CPN, manufacturer, MPN, cost and lead match the library for all ten lines; total \$671.77 and longest lead 7 weeks recalculate.
- Compared with the draft: closed lines and the BT1 and MP5 entries are unchanged, with no formula errors or failed checks.
- Message figures: minimum-order cost about \$13,392, 25-board use about \$2,700, and the 8-week laminate plus fab risk all check out.
- Viewed the BOM, Selection Record, Candidates and revision history page images: text is readable and matches the cells.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Input protection. F1: primary 231-00043 (HS24-4000, 4 A slow), alternate 231-00067 (BTS2410-4R0). Current is 45 W / 18 V = 2.50 A against 0.75 x 4 x 0.90 = 2.70 A; inrush 1.2 A2s against 0.30 x 11.0 = 3.3 A2s. The 3.15 A and 3.5 A parts fail current, the 4 A fast and 1206 chip parts fail pulse, and 7 A exceeds the 5 A harness limit. D1: primary 242-00115 (TSB33CA, SMB bidirectional), alternate 242-00131 (NSMB-33B). Surge is 1000 / 42 = 23.8 A; clamp is 47.7 V (alternate 48.6 V) against 0.9 x 60 = 54 V. The SMA 33 V part clamps at 56.5 V and the SMB 36 V part at 56.0 V, so both fail.
   - The work **agrees**
2. Q1: primary 245-00215 (TPD100P060), alternate 245-00231 (NKP10P055D). Surge VDS is 32 + 47.7 = 79.7 V against 0.9 x 100 = 90 V, so the 60 V and 80 V parts fail (80 V part limit is 72 V). P = 2.5^2 x 0.060 x 1.70 = 0.64 W and TJ = 70 + 0.64 x 50 = 101.9 C against 110 C. Alternate TJ is 101.3 C against 135 C.
   - The work **agrees**
3. C1/C2: primary 214-00343 (VHY101M1H1010, hybrid 100 uF 50 V), alternate 214-00371 (KHL50V101-F10). 32 V against 40 V continuous, 47.7 V against 50 V surge; ripple 1.2 A each against 1.6 A (alternate 1.52 A); pair gives 160 uF at -20% against 150 uF; life at 70 C is about 181,000 h (alternate 113,000 h) against 60,000 h. The cheaper 120 uF part is out at 20 weeks lead.
   - The work **agrees**
4. U12: primary 285-00059 (OME128T3-I, 128 GB TLC), alternate 285-00071 (SVE128-T5W). NAND writes are 1.8 GB/h x 60,000 h x 2.0 = 216 TB against 0.8 x 128 GB x 3,000 = 307 TB. 64 GB TLC gives 154 TB and 128 GB QLC gives 102 TB, both fail; 32 GB pSLC is under the 48 GB needed.
   - The work **agrees**
5. Camera ports. T1-T4: primary 271-00045 (PM5G-24P720), alternate 271-00051 (EV10G-1P1000). Both are class A because no class P part passes; 600 mA against 0.85 x 720 = 612 mA. J3-J6: 332-00087 (LM12X-8F-PR16) with alternate None, single source. The other X-coded female parts fail on panel thickness (2.0 mm max against a 2.5 mm wall) or on IP65, +70 C and 50 mating cycles.
   - The work **agrees**
6. Y1: primary 261-00072 (CX32-50.0-33-25), alternate 261-00090 (QO3225-50M0-3V3-B). Ten-year error is 25 + 3 + 9 x 1 = 37 ppm (alternate 20 + 2 + 9 = 31 ppm) against 50 ppm. The alternate is cheaper, but class P ranks first. The 50 ppm part reaches 62 ppm, the 30 ppm part 53 ppm, and the MEMS part fails jitter at 0.90 ps.
   - The work **agrees**
7. MP3: primary 751-00034 (TV-A40-200, 4.0 W/m-K, 2.0 mm, silicone-free), alternate 751-00047 (GSF-35-2.0). Gap is 1.50 +/-0.25 mm, so compression is 12.5% at maximum gap and 37.5% at minimum gap; pressure is 210 kPa (alternate 240 kPa) against 300 kPa; SoC lid is 77.6 C (alternate 78.6 C) against 80 C. The 2.5 W/m-K pad reaches 82.1 C and fails.
   - The work **agrees**
8. Laminate and roll-up. Laminate: primary 760-00011 (NC-370ML), alternate 760-00021 (YM-6N). Trace loss over 190 mm (7.48 in) at 8 GHz is 4.93 dB (alternate 5.23 dB) against 6.0 dB; the Rev B material NC-180HR gives 6.95 dB and fails. With all ten primaries entered (\$107.98 added to \$563.79), BOM material cost is \$671.77 per board and the longest lead is 7 weeks.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
