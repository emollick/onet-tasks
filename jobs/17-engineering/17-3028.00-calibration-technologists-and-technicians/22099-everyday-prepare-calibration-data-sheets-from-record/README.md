# Prepare calibration data sheets from record drawings

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22099

> **O\*NET task:** Read blueprints, schematics, diagrams, or technical orders.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a 20-sheet drawing set for a feed mill's new boiler and fat system and set up twelve instrument calibration data sheets with an index. |
|:---|:---|
| Employer (invented) | Sandy Bayou Feeds, Inc., Inverness, MS |
| To hand over | Excel workbook of twelve calibration data sheets and an index |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Earl Black, Calibration Technician  
> **From:** Joyce Schmidt, Maintenance Manager, Sandy Bayou Feeds, Inc.  
> **Copy:** Tamika Matthews, Quality and Feed Safety  
> **Date:** Monday, September 14, 2026  
> **Subject:** Calibration data sheets, Boiler No. 2 and liquid fat system
>
> Loess Bluff turned over the record drawings on project 26-118. Boiler 2 and the fat system come down Monday, September 21, and every new instrument gets its first in-house calibration that week. I need the data sheets made up from the drawings before then.
>
> Prepare one data sheet for each instrument that has a loop sheet in the set. LY-201 and LV-201 share a sheet, so that is twelve sheets. Use the CF-07 forms as they are and follow CP-07 Rev 5. PT-103 in the forms file shows how a finished set-up looks.
>
> Requirements:
>
> 1. Every set-up field is filled. Ranges, test points, limits, terminals and drawing revisions all come from the record set. Serial numbers and sensor limits come from the instrument list.
> 2. Where the calibrated range differs from the display range, the arithmetic is on the sheet. I will check it against the drawing.
> 3. The out-of-service line names the equipment that stops or changes. Operations will sign the outage from that line.
> 4. As-found, as-left, standards, remarks and signature blocks stay blank.
> 5. Each sheet prints on one letter page.
>
> Hand over one Excel workbook named `26-118_Cal_Data_Sheets.xlsx`, with the CF-07X index as the first tab and one tab per tag behind it. It is due to me by noon Thursday, September 17. Tamika reviews the Class A and Class S sheets that afternoon, and I print the set Friday.
>
> Attached:
>
> - `26-118_Record_Set.pdf`, 20 sheets
> - `26-118_Instrument_List.xlsx`
> - `CP-07_Instrument_Calibration_Rev5.docx`
> - `CF-07_Forms.xlsx`
>
> J. Schmidt  
> jschmidt@sandybayoufeeds.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_Instrument\_List.xlsx](inputs/26-118_Instrument_List.xlsx) · Excel workbook, 8 KB
- [26-118\_Record\_Set.pdf](inputs/26-118_Record_Set.pdf) · PDF, 110 KB
- [CF-07\_Forms.xlsx](inputs/CF-07_Forms.xlsx) · Excel workbook, 16 KB
- [CP-07\_Instrument\_Calibration\_Rev5.docx](inputs/CP-07_Instrument_Calibration_Rev5.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Cal\_Data\_Sheets.xlsx](output/26-118_Cal_Data_Sheets.xlsx) · Excel workbook, 44 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The calibration data sheets are done: the CF-07X index is the first tab, with the twelve tag sheets behind it. As-found, as-left, standards, remarks and signature blocks are blank. I converted the workbook to PDF, and the index and every sheet each print on one letter page.
>
> **Ranges worked out from the drawing dimensions, for your check**
>
> | Tag | 4 mA | 20 mA | Basis |
> |---|---|---|---|
> | LT-201 | -23.06 inWC | -5.36 inWC | 26 in wet leg on the low side; the 4'-0" below the lower tap cancels |
> | PT-203 | 6.24 psig | 206.24 psig | 14'-6" condensate leg adds 6.24 psi |
> | LT-301 | -28.25 inWC | +208.03 inWC | Transmitter is 3'-0" above nozzle N4, so the fill leg subtracts |
> | LT-302 | -106.59 inWC | -18.75 inWC | 10 ft of fill between seals; nitrogen cancels |
>
> **Decision needed before Thursday afternoon**
> - **Should PT-207 be Class A?** L-207 marks it Class B, so the sheet carries B and ± 0.16 mA. But it trips the burner through CR-207, and CP-07 puts boiler safety transmitters in Class A. As Class B it is not on Tamika's review list, so I suggest she look at it. If it goes to A, the tolerance becomes ± 0.5 % (± 0.08 mA) and the mA limits tighten to match.
>
> **For the outage sign-off**
> - **LT-201, PT-207 and PSHH-206** each trip the Boiler 2 burner. There is no bypass. The L-201 notes mention only LIC-201 going to manual; the trip is on E-601.
> - **LV-201** goes full open when its loop is opened.
> - **P-301 and P-302** still run in HAND with LT-301 or LT-302 out, with no low level protection. TSL-305 stops P-301 in both HAND and AUTO.
> - **SV-303** is not interlocked with P-301. It can stay open on a batch call with the pump stopped.
>
> **For the calibration week**
> - Every transmitter except TT-303 needs re-ranging from its as-shipped range. TT-204 shipped at 50 to 250 °F; L-204 Rev 2 is 100 to 300 °F. TSL-305 shipped not set.
> - FT-205 takes square root in the transmitter. FT-202 stays linear, with the root taken in PLC-2.
> - LT-301 and LT-302 inputs are at the transmitter. If you pump at the seals in place, add 33.62 or 112.08 inWC to each input. I put this on both sheets.
>
> **My choices on the forms**
> - I entered a revision with each P&ID number, per CP-07 2.2, though PT-103 shows none.
> - FT-202, PT-203, TT-204 and FT-205 list E-601 only because it shows horn AH-2. E-601 does not say whether a bad fat-system signal also sounds AH-2, so the fat sheets don't mention it.
> - On the index I made the filled rows slightly taller so two-line entries print. The rest of the form layout is unchanged.
>
> The workbook is at `/work/output/26-118_Cal_Data_Sheets.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve sheets and the index match the drawings, instrument list and procedure. The range arithmetic is right, outage lines name the equipment affected, field-completed boxes are blank, and each sheet prints on one page.
- **Nothing** (counts). All twelve sheets and the index are there. Ranges, test points, limits, terminals and shutdown effects match the drawings, instrument list and procedure. Fields meant for the field work are blank, and each sheet fits one page.
- **Nothing**. All twelve sheets and the index are complete. Ranges, limits, terminals, serial numbers and shutdown notes match the drawings and procedure. Fields to be filled on site are blank, and each sheet prints on one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All twelve data sheets and the index are complete and match the drawings, instrument list and procedure. Ranges, test points, limits, terminals and shutdown effects all check out, and each sheet fits one letter page. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All the tricky ranges, terminals and outage lines match the drawings, with head-correction arithmetic laid out so the manager can check it line by line. | Every calibrated range, including the tricky wet-leg and remote-seal levels, is correct, with arithmetic the manager can check line by line against the drawings. | All twelve ranges, limits, terminals and revisions match the drawings, including the tricky wet-leg, remote-seal and square-root cases, with arithmetic the manager can check. |
| What holds it back | Some out-of-service and derivation boxes are packed with small text, so Operations must read past extra detail to find the equipment affected. | Some out-of-service boxes are dense, mixing the equipment that stops with side notes Operations must read through before signing. | Some out-of-service boxes pack in extra detail, so Operations must read several terse sentences to find which equipment stops. |
| Why this grade | All twelve sheets and the index are complete, correct and print on one page each. It avoids the traps in the drawings, such as moved terminals and liquid-leg corrections, where many experienced technicians would slip at least once. | All twelve sheets and the index are complete and match the drawings, including late terminal and range changes. Outage lines name exactly what stops. Most technicians would slip on at least one range, terminal or outage statement. | Every sheet is complete, correct and ready to print. It avoids traps that catch experienced technicians, such as a moved terminal, a changed temperature range and pumps that still run in HAND. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve sheets match the drawings, instrument list and procedure. Ranges, limits, terminals and shutdown warnings are right, and each prints on one page. The slip in the cover message changes nothing on the sheets.
- **Nothing** (counts). All twelve sheets and the index match the drawings, the arithmetic checks out, shutdown warnings are correct, and each prints on one page. The one slip is a side remark in the cover message and changes nothing.
- **Nothing**. All twelve sheets match the drawings, instrument list and procedure. Ranges, limits, terminals and shutdown warnings are right, and each prints on one page. The message's slip about one drawing note changes nothing on the sheets.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says the notes on drum level drawing L-201 mention only the level controller going to manual. Note 1 also names the low-level relay CR-201 and points to E-601. The burner-trip warning itself is correct. *(fact or figure)*

The verdict: All twelve sheets and the index are complete and match the drawings: ranges, test points, limits, terminals and outage effects all check out, one page each. The only fault is a harmless misstatement in the cover message about one drawing's notes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every range, terminal, limit and revision matches the drawings, including the tricky wet-leg and seal-fill level ranges, with arithmetic shown for checking. | All four ranges with fluid-leg corrections are right, and the arithmetic is laid out so the manager can check it against the drawings. | All four hard range calculations are right, with the arithmetic shown step by step so the manager can check them against the drawings. |
| What holds it back | Some out-of-service boxes and the cover message are dense, and the message slightly misdescribes the notes on drawing L-201. | The cover message is dense and slightly misstates what the drum level drawing's notes say. | The cover message is long and slightly misstates what the drum level drawing's notes say about the burner trip. |
| Why this grade | All twelve sheets are complete, correct and printable. Outage lines name exactly what stops, and it questions a safety-related classification on the drawing. Most technicians would slip on at least one range, terminal or shutdown effect. | All twelve sheets are complete, correct and ready to print. It avoids traps in the drawings that catch many technicians, names exactly which equipment stops, and questions a doubtful safety classification without changing it. | All twelve sheets are complete, correct and ready to print. The shutdown lines name the equipment that stops, and it flags a questionable safety class. Most technicians would slip on at least one range, terminal or shutdown effect. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated LT-201, PT-203, LT-301 and LT-302 ranges and all mid-points from I-501 to I-504 dimensions and SGs: all match to 0.01
- Recalculated the FT-202 (root in PLC-2) and FT-205 (root in transmitter) test points and displays: correct
- Checked TT-204 ohms and TT-303 mV against CP-07 Attachments A and B: all match
- Checked tolerances, mA limits, switch limits and I/P psig limits against CP-07 section 5: correct
- Compared service, manufacturer, model, serial number, sensor limits and location with the instrument list: no differences for the 11 transmitter and switch sheets by script; LV-201/LY-201 checked by eye
- Traced junction box, KD, shield and PLC addresses on every loop sheet image, including FT-205 moved to TB3-15/16 channel 7: all match
- Checked drawing revisions, including L-204 Rev 2: correct
- Traced every out-of-service line through the loop notes, E-601 and E-602, including HAND/AUTO and SV-303: correct
- Compared form labels, layout, row heights and print setup with CF-07: unchanged except the taller index rows, which the message discloses
- Converted the workbook to PDF: 13 letter pages, one per sheet, no cut-off text; as-found, as-left, standards, remarks and signature blocks are blank
- Checked tab order, tab names and index entries: index first, 12 tags behind it, entries agree with the sheets
- Checked the statements in the message (re-ranging, seal offsets 33.62 and 112.08, PT-207 class question) against the files: supported

Inspector 2:

- Worked out LT-201, PT-203, LT-301 and LT-302 ranges from I-501 to I-504 before comparing: -23.06/-5.36, 6.24/206.24, -28.25/+208.03 and -106.59/-18.75 all match
- Recomputed the test-point inputs for the linear transmitters, the FT-202 and FT-205 square-root points, and the rounding to CP-07 section 6: all match
- Checked TT-204 ohms and TT-303 mV against CP-07 Attachments A and B: all match
- Checked cal classes, tolerances, mA limits, I/P psig limits and switch set point limits against CP-07 section 5 and the loop sheets: all match
- Compared tag, service, make, model, serial number, sensor limits and location with the instrument list: no differences
- Traced junction box, KD, shield, PLC address and drawing revisions to the loop sheets, including FT-205 moved to TB3-15/16 channel 7 and L-204 Rev 2: all match
- Checked every out-of-service line against the loop notes, E-601 and E-602, including HAND/AUTO and SV-303 behaviour: consistent with the drawings
- Compared labels, merges, styles and column widths with the CF-07 forms: unchanged except the taller index rows, which the message discloses
- Converted the workbook to PDF: 13 letter pages, one per sheet, with no clipped text; the as-found, as-left, standards, remarks and signature blocks are blank
- Checked the message's statements against the files: PT-207 class question, re-ranging list and seal corrections of 33.62 and 112.08 are right; one statement about the L-201 notes is inaccurate

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LT-201 (I-501, wet leg on LP): DP = h(0.890) + (26-h)(0.005) - 26(0.994). At h=3 in (-10 in) LRV = -23.06 inWC; at h=23 in (+10 in) URV = -5.36 inWC; span 17.70. Test inputs -23.06, -18.63, -14.21, -9.78, -5.36. The 4 ft below the lower tap cancels. Class A, +/-0.08 mA.
   - The work **agrees**
2. PT-203 (I-502): leg = EL 112'-9" minus 98'-3" = 174 in x 0.994 = 172.96 inWC / 27.73 = 6.24 psi. Range 6.24 to 206.24 psig for a 0-200 psig display; points 6.24, 56.24, 106.24, 156.24, 206.24. Class A.
   - The work **agrees**
3. LT-301 (I-503): transmitter is 36 in above N4, so capillary head is -36 x 0.934 = -33.62 inWC. LRV = 6(0.895) - 33.624 = -28.25; URV = 270(0.895) - 33.624 = 208.03 inWC; span 236.28. Points -28.25, 30.82, 89.89, 148.96, 208.03 for 0, 5.5, 11.0, 16.5, 22.0 ft.
   - The work **agrees**
4. LT-302 (I-504): two seals 120 in apart, fill SG 0.934; transmitter elevation and N2 pressure cancel. LRV = 6(0.915) - 112.08 = -106.59; URV = 102(0.915) - 112.08 = -18.75 inWC; span 87.84. Points -106.59, -84.63, -62.67, -40.71, -18.75 for 0, 2, 4, 6, 8 ft.
   - The work **agrees**
5. Flow loops differ in square root location. FT-202 is linear with root in the PLC: inputs 0, 37.5, 75, 112.5, 150 inWC give 4/8/12/16/20 mA and display 0, 12,500, 17,680, 21,650, 25,000 lb/hr. FT-205 takes the root in the transmitter: inputs 0, 12.5, 50, 112.5, 200 inWC give 4/8/12/16/20 mA and display 0, 15, 30, 45, 60 gpm.
   - The work **agrees**
6. Temperature and draft inputs: TT-204 (100-300 F, L-204 Rev 2, Pt100) 114.68, 125.37, 135.97, 146.49, 156.91 ohms. TT-303 (50-250 F, Type J) 0.507, 1.942, 3.412, 4.907, 6.421 mV. PT-207 -2.00, 0.00, 2.00, 4.00, 6.00 inWC. All Class B, +/-0.16 mA.
   - The work **agrees**
7. LV-201 with LY-201: 4/8/12/16/20 mA gives 3/6/9/12/15 psig (+/-0.12) and 100/75/50/25/0 % open (+/-3 %), air to close, fails open. PSHH-206 trips at 140 psig rising, limits 137.2 to 142.8, manual reset at 130 or lower. TSL-305 trips at 100 F falling, limits 97 to 103, recloses by 110 F rising.
   - The work **agrees**
8. Out of service: LT-201 drops CR-201, PT-207 drops CR-207 and PSHH-206 opens wires 5-6, each tripping Boiler 2 burner. FT-202/FT-205 put LIC-201 in single element. PT-203 holds burner at low fire. TT-204 alarm only. LV-201 opens on loss of signal. LT-301/LT-302 stop P-301/P-302 in AUTO but HAND still runs. TT-303 drops CR-303 and shuts SV-303. TSL-305 stops P-301 in HAND and AUTO. FT-205 meter point is TB3-16, address 1:3/7.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
