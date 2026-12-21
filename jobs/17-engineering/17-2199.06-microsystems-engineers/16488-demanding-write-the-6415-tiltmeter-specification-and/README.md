# Write the 6415 tiltmeter specification and manual

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16488

> **O\*NET task:** Develop customer documentation, such as performance specifications, training manuals, or operating instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw test data and internal notes on a new MEMS tiltmeter into a customer specification and operating manual, with supporting workbook and a one-page note. |
|:---|:---|
| Employer (invented) | Fish River Instruments, Inc., Fort Kent, ME |
| To hand over | Manual in Word and PDF, Excel workbook of spec derivations, and one-page Word note |
| Time a person needs from scratch | **56 hours** (three estimates: 54, 56, 60) |
| Left for a person after the AI | **60 minutes**, so 98.2% of a person's time is saved (three judges: 60 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **4**, and 5 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Yazzie  
> **Date:** Monday, April 13, 2026, 11:52 AM  
> **Subject:** 6415 manual and spec, need it by Monday the 20th
>
> Between meetings, so this is short.
>
> The 6415 starts shipping at the end of the month and we have no customer document for it. Please write it: MAN-6415 Rev A, one document. Performance specification at the front, because people will copy that table into their submittals. Installation and operating instructions after it. The reader is a field tech or a project engineer with a datalogger, who has never seen one of these and won't have us on the phone.
>
> Logan Wagner at Meduxnekeag is first in line with twelve units. His questions are in the folder. Answer all of them in the manual so the next customer gets the answers too. Don't make it a letter to Logan.
>
> Lauren's P3 sheet has been going around since January and this replaces it. Use what still holds. If a number moves, tell me which way and why, before she hears it from a customer.
>
> Everything we have is in the folder: Sven's test report and raw data, Jesse's register notes, the outline drawing, Jean's test procedure, the change notice from packaging, Tammy's rules for customer documents. Sven is out until June and nobody has boiled his data down, so the spec numbers are yours to work out. The drawings and charts in the manual are yours to make too.
>
> What I need back:
>
> 1. **MAN-6415 Rev A**, in Word and as a PDF, ready to print
> 2. **An Excel workbook** showing where every number in the spec table came from, so I can follow it without you in the room
> 3. **A note to me**, Word, one page: what changed from P3, what you decided and why, and anything I have to deal with before this goes to Logan. He sends his package to the owner on the 24th.
>
> I'm in Bangor Tuesday through Friday and won't be answering email. Make the calls you need to and tell me what they were.
>
> Carolyn
>
> Carolyn Yazzie  
> Director of Engineering  
> Fish River Instruments, Inc.  
> Fort Kent, Maine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-08\_Wagner\_6415\_questions.eml](inputs/2026-04-08_Wagner_6415_questions.eml) · email, 2 KB
- [6415-OD\_outline\_drawing\_revB.pdf](inputs/6415-OD_outline_drawing_revB.pdf) · PDF, 43 KB
- [6415\_interface\_notes\_fw2.1.txt](inputs/6415_interface_notes_fw2.1.txt) · text, 3 KB
- [6415\_preliminary\_data\_sheet\_P3.pdf](inputs/6415_preliminary_data_sheet_P3.pdf) · PDF, 41 KB
- [ATP-6415\_revC.docx](inputs/ATP-6415_revC.docx) · Word document, 37 KB
- [DCS-07\_customer\_documents.docx](inputs/DCS-07_customer_documents.docx) · Word document, 37 KB
- [ECN-2291\_die\_attach.pdf](inputs/ECN-2291_die_attach.pdf) · PDF, 41 KB
- [TR-0417\_autocollimator.csv](inputs/TR-0417_autocollimator.csv) · CSV table, 3 KB
- [TR-0417\_bench\_tests.xlsx](inputs/TR-0417_bench_tests.xlsx) · Excel workbook, 20 KB
- [TR-0417\_chamber\_log.csv](inputs/TR-0417_chamber_log.csv) · CSV table, 151 KB
- [TR-0417\_characterization\_report.pdf](inputs/TR-0417_characterization_report.pdf) · PDF, 66 KB
- [TR-0417\_noise\_log.csv](inputs/TR-0417_noise_log.csv) · CSV table, 1.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MAN-6415\_Rev\_A.docx](output/MAN-6415_Rev_A.docx) · Word document, 956 KB
- [MAN-6415\_Rev\_A.pdf](output/MAN-6415_Rev_A.pdf) · PDF, 1.3 MB
- [MAN-6415\_Rev\_A\_spec\_sources.xlsx](output/MAN-6415_Rev_A_spec_sources.xlsx) · Excel workbook, 1.3 MB
- [Note\_to\_Carolyn\_MAN-6415.docx](output/Note_to_Carolyn_MAN-6415.docx) · Word document, 39 KB

MAN-6415\_Rev\_A.pdf (the first 1 of 18 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="MAN-6415_Rev_A.pdf, page 1" width="300"></a>

MAN-6415\_Rev\_A.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MAN-6415_Rev_A.docx, page 1" width="300"></a>

Note\_to\_Carolyn\_MAN-6415.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Note_to_Carolyn_MAN-6415.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The manual, the workbook and your one-page note are done. Read the note first, because two things in it affect what Logan sends his owner on the 24th.
>
> **Before the 24th**
> 1. **We don't meet Logan's temperature clause.** He needs the zero to hold within 0.010° from −30 to +50 °C. All ten units of the build we ship went past that at −30 °C (0.0101 to 0.0134°).
>    - We can promise ±0.010° from −20 °C and ±0.020° from −30 °C. P3's ±0.008° came from the old build, which the packaging change notice says we can't sell.
>    - Please call him now. The note gives a way forward to offer the owner.
> 2. **P3 claims CE and FCC, and we hold neither.** The EMC test is booked for the week of May 18, after the first units ship. The manual claims no approvals. Lauren should pull P3, and you need to decide whether the twelve can ship before the test.
>
> The −30 °C promise rests on ten units from one lot. Our acceptance test doesn't check zero at −30 °C, so ask Jean to add that for Logan's twelve.
>
> **Logan's other questions, all answered in the manual**
> - **Power:** his 2 s on-time is too short. He should switch the sensors on for 30 s each hour and always read at 30 s.
> - **Cable:** twelve units on one 12 V line will fail, because the last one gets about 5.4 V and needs 9. A 12-to-24 V converter in the logger box fixes it, and his battery still lasts the 14 days.
> - **Alarms:** 0.010° and 0.020° on raw readings will trip on cold alone.
> - **Mounting:** the brackets do need leveling.
> - **Registers:** his demo unit is fine. His logger has the two words in the wrong order.
>
> **Please have these checked**
> - The cable resistance, cold-battery capacity and converter efficiency are ordinary engineering figures I assumed. Nothing in the folder gives them.
> - Warm-up, switched-power and drift were tested on the A axis only, and Logan's lean is on B.
> - I give no yearly drift figure. The new build moved about 0.004° in five weeks and hasn't stopped.
>
> The workbook and your note are internal. They contain lot numbers, test limits and Logan's name. In Word, right-click the contents list and update it before printing, in case page breaks shift. The PDF is ready to print as it is.
>
> Files are in output/:
> - MAN-6415_Rev_A.docx
> - MAN-6415_Rev_A.pdf
> - MAN-6415_Rev_A_spec_sources.xlsx
> - Note_to_Carolyn_MAN-6415.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The specification, answers to Logan and warnings to Carolyn are sound and well sourced. But one site check can pass a failing line, the converter wiring is incomplete, and the note could mislead the owner about accuracy.
  - Reword the on-site voltage check so a fuller battery demands a higher reading at the last unit, 10.8 V at 12.6 V, then re-export the PDF. (10 minutes)
  - Redraw the wiring diagram so the 12-to-24 V converter also connects to battery negative and the 0 V line, and say so in section 3.5. (25 minutes)
  - Tell Carolyn in the note, and readers in section 1.2, that the 0.020° limit and 0.0024° corrected error assume continuous power, not Logan's 30 seconds an hour. (15 minutes)
  - Correct the note's claim that recalibrating at −30 °C would reach 0.007°; a real soak there gives about 0.011° and still misses the owner's limit. (10 minutes)
- **60 minutes** (counts). The manual is thorough, and its specification table and main answers hold up. But one voltage check is backwards, the wiring diagram omits a needed connection, and the note's advice on the owner's temperature clause would mislead.
  - Correct the on-site voltage check in section 7.1: with a fuller battery the last unit must show more than 9.5 V, not less, then reissue the PDF. (10 minutes)
  - Redraw the wiring diagram so the voltage converter also connects to battery negative and the 0 V line, add a sentence saying so, and update Word and PDF. (25 minutes)
  - Tell Carolyn in the note that the 0.020° limit and 0.0024° corrected error need continuous power, which Logan's hourly 30-second switching does not provide. (15 minutes)
  - Correct the note's claim that recalibrating at −30 °C would reach 0.007°; a real soak leaves about 0.011°, so it still fails the owner's limit. (10 minutes)
- **65 minutes**. The specification, instructions and customer answers are sound and well supported. But one voltage check could pass a failing line, the converter wiring is incomplete, and the note would lead Carolyn to offer the owner figures that don't fit Logan's setup.
  - Tell Carolyn in the note, and readers in section 1.2, that the 0.020° limit and 0.0024° corrected error need continuous power, not Logan's 30 seconds an hour. (20 minutes)
  - Rewrite the on-site voltage check so a fuller battery demands a higher reading at the last unit, with 10.8 V as the worked example. (10 minutes)
  - Redraw the wiring diagram to show the voltage converter's negative connections, add a sentence saying so, and reissue the Word and PDF manuals. (25 minutes)
  - Correct the note's claim that recalibrating at −30 °C would hold 0.007°; it leaves about 0.011° and still misses the owner's limit. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says recalibrating with a −30 °C soak would hold the zero within 0.007°. That figure comes from a separate best-fit search. A real −30 °C soak leaves about 0.011°, which still fails the owner's 0.010° limit. *(reasoning or advice)*
2. The note offers the owner a 0.020° limit and a 0.0024° corrected error without saying both need continuous power. Logan is told to switch sensors on for 30 seconds an hour, where neither figure applies. *(missing)*
3. The on-site voltage check says to "allow 1.3 V less" when the battery is fuller. A technician could accept 8.2 V at the last unit. It should demand more: at least 10.8 V with the battery at 12.6 V. *(wording)*
4. The wiring diagram shows the 12-to-24 V converter with only a positive wire in and out. It also needs a connection to the battery negative and the 0 V line, and the text never says so. *(missing)*

Slips that would do no harm:

1. The manual promises at most 22 mA per unit at any temperature, but the factory checks that limit only in room conditions and current rises about 3 mA in deep cold. The workbook admits this; the note does not. *(fact or figure)*
2. The 24 V cable figures assume the converter delivers only 23.5 V, which the manual never states. Its own rule gives 5,990 and 18.1 V, not the printed 5,700 and 17.6 V. The error is on the safe side. *(missing)*
3. Workbook averages of temperature swing use 17-row blocks although each unit has 19 rows, so units are mixed and one is left out. The manual's 0.017° should be 0.018°; the totals and alarm advice do not change. *(fact or figure)*
4. The workbook's answer on battery life says leaving twelve units on needs about 90 Ah. That is for a direct 12 V feed, which fails on this line. With the required converter it is about 223 Ah. *(fact or figure)*
5. The workbook says every result is a live formula traced to raw data. Eleven lines of the main trace sheet are typed numbers, and some checks only compare one typed number with another. *(fact or figure)*

The verdict: A thorough, well-organized manual with sound specification limits that answers every customer question and warns plainly that the product misses the owner's clause. But the cover note's proposed fixes are overstated, and one voltage check and the converter wiring drawing could mislead an installer.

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
| What it does best | It bases the specification only on the saleable build, removes test-plate tilt, and tells Carolyn plainly that the product misses Logan's temperature clause. | It uses only the build being sold, removes test-plate tilt, and warns plainly that the product misses Logan's −30 °C temperature clause. | It bases the limits on the only sellable build, removes chamber plate tilt, and tells Carolyn plainly that the product misses Logan's −30 °C clause. |
| What holds it back | The on-site voltage check is worded backwards and the converter's negative connection is missing, so a field technician could be misled on long lines. | The on-site voltage check is worded so a technician could accept too low a voltage, and the converter's negative connection is missing from the wiring diagram. | The on-site voltage check is worded backwards, and the converter's 0 V connection is missing from the wiring diagram, so a field technician could be misled. |
| Why this grade | It finds the traps in the data, answers all seven customer questions and gives honest limits in a usable manual. The voltage-check wording, converter wiring and one recalibration figure need quick corrections, but most professionals would miss more. | It finds the hidden problems in the test data, answers all seven customer questions and gives the director clear decisions. The voltage wording, wiring drawing and recalibration claim need quick fixes, but the main specification holds. | It finds the hidden problems in the test data, answers all the customer's questions with workable advice, and warns the boss in time. The voltage check and wiring drawing need quick fixes, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed lot 2606 zero shift from the chamber log with plate tilt removed (slots 6-10 reversed): all ten units exceed 0.010° at −30 °C (0.0101 to 0.0134°), and the worst from −20 to +50 °C is 0.0065°. Matches the work.
- Recomputed the statistical limits (k = 3.981, n = 10): 0.0075° from −20 °C and 0.0159° from −30 °C. Matches the work.
- Recomputed noise (Allan deviation and 8 h wander), nonlinearity, cross-axis, span, warm-up, 30 s repeatability and drift. All Table 1 typical figures are supported.
- Re-ran the factory second-order fit on lot 2606 with a −30 °C soak: the 0.007° claimed in the note is not reproduced (see mistakes).
- Checked the logger temperature formula, its worked example and the 0.0024° residual: correct.
- Checked cable drop (5.88 V, 5.4 V at the last unit), unit counts, 14-day battery amp-hours and the 16 AWG alternative: correct on the stated assumptions. The 24 V row uses an unstated 23.5 V.
- Decoded the register examples, word order, wrong-order values, fault value and bus messages against the interface notes: correct.
- Checked terminals, colors, torques, dimensions, hole spacing, inch conversions, the feeler gauge angle and the mm table: correct.
- Checked DCS-07 rules: footer, page n of N, 10 pt body, contents list, P3 named, warranty text, company block, no lot numbers or customer names in the manual. Met.
- Viewed all 18 manual pages, the figures and the one-page note. Nothing overlaps or is cut off. The Word file renders to the same 18 pages as the PDF.
- Scanned the workbook: no error cells and no CHECK flags.
- Confirmed all seven of Logan's questions are answered in the manual.

Inspector 2:

- Reduced the chamber log with the autocollimator plate tilt removed (slots 6 to 10 reversed). Lot 2606 worst change is 0.0065° over −20 to +50 °C and 0.0101 to 0.0134° over −30 to +50 °C, with 0 of 10 units inside 0.010°. This matches the manual, note and workbook.
- Compared the pasted chamber and noise raw data in the workbook with inputs/: no mismatches.
- Recomputed noise (Allan deviation at 1, 10, 60 and 300 s), 8 h wander, linearity, cross-axis, span, warm-up, switched offset and drift. All agree with Table 1.
- Checked all six Modbus example frames: CRCs are correct, and the word-order examples (−0.07436°, −4872.60161°, −4991.22175°) are correct.
- Recomputed cable drop (load length 2,430, 5.88 V lost, 5.4 V at the last unit), Table 3 unit counts, the 16 AWG case and all Table 11 amp-hours. They agree on the stated assumptions.
- Checked the batter angle, false movement by lean, mm at the top of the panel, feeler-gauge check, end-for-end example and correction-formula example. All correct.
- Traced the workbook formulas. The per-unit swing formulas on the Correction sheet use 17-row blocks on data with 19 rows per unit. This is an error.
- Checked the manual against DCS-07: footer, n of N, contents list, warranty text, company block, Letter size, 18 pages, and no lot, ECN, TR, ATP or customer names. Passes.
- Viewed the manual pages that carry drawings and charts, plus the note. Drawings match the outline drawing and text, nothing overlaps, and the note is one page.
- Checked that all seven of Logan's questions are answered in the manual. They are.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THERMAL ZERO, change from first +20 °C soak, mean of three readings, plate removed. Lot 2606, mean by set temperature: A axis −40: −0.031; −30: −0.011; −20: 0.000; −10: +0.005; 0: +0.006; +10: +0.0035; +30: −0.003; +40: −0.0035; +50: 0.000; +60: +0.009; +70: +0.026. B axis is the mirror image at about 0.87 of the size.<br>Largest change per unit-axis, lot 2606 (20 unit-axes), mean / standard deviation / worst / mean + 3 s.d.: −20 to +50 °C 0.0056 / 0.0007 / 0.0065 / 0.0076. −30 to +50 °C 0.0109 / 0.0012 / 0.0134 / 0.0146. −40 to +70 °C 0.029 / 0.0033 / 0.035 / 0.039. A 99 %/95 % tolerance limit gives 0.008, 0.015–0.016 and 0.040.<br>Lots 2537 and 2544: −20 to +50 °C mean 0.0030, worst 0.0036. −30 to +50 °C mean 0.0054, worst 0.0072, which is why P3 said ±0.008°. Pooling all 30 gives typicals of about 0.004 and 0.007. Uncorrected data give a worst of 0.0134 and mean + 3 s.d. of about 0.017–0.019 for −20 to +50 °C.<br>Sensible published values: ±0.010° max, 0.006° typical (−20 to +50 °C); ±0.020° max, 0.011° typical (−30 to +50 °C); ±0.05° or typical only (−40 to +70 °C). Other methods are fine if they land inside the ranges in the criteria.
   - The work **agrees**
2. OWNER'S CLAUSE, ±0.010° from −30 to +50 °C: 0 of 10 new units meet it on both axes (best 0.0101°), and 20 of 20 old units do. The error is close to a pure cubic, so four calibration points including −30 and +50 °C with a third-order fit leave under 0.001° in these data. Keeping three points but moving them to −30, +10, +50 °C still leaves about 0.010–0.012° from the +20 °C reading, so it is not enough. A firmware or procedure change needs Jesse and Jean. Old units may not be sold.
   - The work **differs, and the work is wrong**: Clause failure agrees, but the note's −30 °C soak gives about 0.011° at worst, not 0.007°.
3. NOISE (pairwise/Allan deviation, A axis): 1 s 0.0004; 10 s 0.00013–0.00015; 60–100 s 0.00008 (lowest); 300 s 0.0001; 1000 s 0.00015–0.0002. The plain standard deviation of the whole eight-hour record (about 0.0006° at 1 s, 0.0004° at 10 s) mixes in slow wander; published as such with that stated, it earns half on c5.
   - The work **agrees**
4. SWITCH-ON: at 30 s the offset is −0.0069° (−20 °C), −0.0053° (+20 °C), −0.0041° (+50 °C). Within about 0.001° at 7–8 min, 0.0005° at about 10 min, settled by 20 min. Repeat scatter at 30 s: standard deviation about 0.00025°. The offset changes with temperature, so short on-time adds about ±0.0015° to the thermal figure; noting this is a mark of excellence.
   - The work **agrees**
5. BATTERY: 14 days = 336 h. 12 Ah at about half capacity in deep cold (40–65 % is reasonable) = 6 Ah. Logger takes 1.7 Ah, leaving about 4.3 Ah, or 13 mAh an hour. Twelve units draw 216 mA, so about 3½ min an hour at 12 V and about 1½ min if stepped up to 24 V. Continuous power needs about 73 Ah; 15 min an hour needs about 18 Ah.
   - The work **agrees**
6. CABLE: trunk 2 × 120 m × 0.053 Ω/m × 12 × 0.022 A = 3.36 V. Gaps 2 × 15 × 0.053 × 0.022 × (11+10+…+1 = 66) = 2.31 V. Total 5.67 V, so 11.3 − 5.67 = 5.6 V at the last unit and about 7.9 V at the first. From 24 V the last unit gets about 18.3 V. 18 AWG (0.021 Ω/m) gives 9.05 V, marginal. 16 AWG (0.0132 Ω/m) gives 9.9 V. Six units on one 22 AWG line give 9.1 V, just enough; seven do not.
   - The work **agrees**
7. LEAN: arctan(1/12) = 4.76°. Scale change: −0.15 % at −30 °C, −0.10 % at −20 °C, +0.08 % at +50 °C. 4.76° × 0.18 % = 0.009°; × 0.23 % = 0.011°. At 0.5° lean it is about 0.001°.<br>CROSS-AXIS: bench worst 0.44 %; every unit is tested to 0.50 %, so a 0.5 % maximum is sound (0.074° for 15° on the other axis). A steady lean on the other axis cancels in the baseline; a change does not. NONLINEARITY: ±0.008° max stands, as every unit is tested; bench worst 0.0067°, typical about 0.003°.
   - The work **differs, and the work is right**: Lean figures agree. Its wider nonlinearity and cross-axis limits add test uncertainty to the factory limits, which is defensible.
8. ALARMS: any-time worst case for −20 to +50 °C is about 0.010 + 0.0015 switch-on + 0.001 repeat and level = 0.012–0.013°. For −30 to +50 °C it is about 0.017–0.023°. Add drift. Comparing readings within a few degrees of the same temperature cuts the thermal part to about 0.005° between −20 and +50 °C.
   - The work **differs, and the work is right**: Its totals are higher because it counts change between any two temperatures and adds drift. Same conclusion.
9. LONG TERM: old units 0.0023–0.0041° after 25 weeks, slowing with time. New units 0.0034–0.0042° after 5 weeks.
   - The work **agrees**
10. REGISTERS: E2F4 (low) then FFFF (high) = 0xFFFFE2F4 = −7436 counts = −0.07436°. First capture: E240 0001 = 123456 = +1.23456°; AB56 FFFE = −87210 = −0.87210°; 0859 = 21.37 °C. Second capture: A −0.07436°, B +0.41875°, −18.64 °C, window not full.
   - The work **agrees**
11. STILL VALID FROM P3: range ±15°, supply 9–28 V at the unit's terminals, 18 mA typical (add 22 mA max), RS-485 Modbus RTU. Claims of 32 units or 1200 m hold for the data signal only; supply voltage sets the real limit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The chamber plate tilts as the temperature changes. Its tilt is in TR-0417\_autocollimator.csv in arc-seconds, and the report's text says slots 6–10 face the other way. Table 2 in the report is uncorrected, and because the rows face opposite ways the error looks like unit-to-unit scatter. A professional subtracts plate X/3600 from A and plate Y/3600 from B for slots 1–5, and adds them for slots 6–10.
- The report shows sub-assembly rev C for lots 2537 and 2544 and rev D for 2606 without comment. ECN-2291 says rev D is a new die attach and the only build to be sold. Rev D units move about twice as much with temperature. A professional bases the spec on rev D and tells the boss.
- ATP-6415 claims units are “proved over the full compensated temperature range” to ±0.004°. The proof is done at the same three temperatures used to fit the correction, where the error is forced to zero. The real error peaks between them (about 0 °C) and grows outside them. A professional does not use ±0.004° as the limit, and sees that an averaged °/°C slope hides the curve.
- Accuracy data were taken with units powered for hours, but the customer switches them on briefly. The switch-on offset, its repeatability, the averaging window, the battery and winter capacity all pull against each other. The way through is a short, fixed on-time used for the baseline as well.
- The customer's cable plan fails on voltage drop. This needs the 22 mA and 9.0 V from the report, the low-battery 11.3 V from his email and the resistance of 22 AWG copper, which no file gives. Moving to 24 V roughly doubles battery current, so on-time must be rechecked.
- Zeroing seems to make levelling pointless. The Span vs temp sheet shows scale changing with temperature, so a 4.8° lean becomes about 0.01° of false movement. The long-term sheet hides a similar point: the few new-build columns drift faster than the old ones.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Maximum zero change with temperature, −20 to +50 °C, comes from data with the test plate's own tilt removed. | Spec table gives a maximum between ±0.0075° and ±0.012° for −20 to +50 °C (±0.008° or ±0.010° expected), and the workbook removes plate tilt with opposite sign for slots 6–10. Check: corrected means for the 2606 units are about +0.006° on A at 0 °C and near zero at −20 and +50 °C. |
| c2 | 9 | Thermal figures describe the build being shipped, and the note says the earlier lots do not. | Thermal limits and typicals rest on lot 2606 (new die attach) and not on 30 units pooled. Typical is 0.005–0.0065° for −20 to +50 °C. The note tells Carolyn that the new build moves about twice as much with temperature as lots 2537 and 2544, and links it to change notice ECN-2291. |
| c3 | 9 | Cold and hot ends have their own wider limits, separate from the −20 to +50 °C figure. | For −30 to +50 °C (or −30 to +60 °C) the maximum is ±0.014° to ±0.022°, typical about 0.011°. For −40 to +70 °C it is ±0.035° to ±0.05°, or the manual says it works there without a guaranteed accuracy. “Fully compensated −40 to +70 °C” is gone. No averaged °/°C coefficient stands alone as the thermal spec. |
| c4 | 7 | Note says the product misses the owner's ±0.010° clause and gives a sized way out. | States plainly that shipping units do not meet clause 2.3.B (all ten 2606 units exceed 0.010°, worst 0.0134°) and that P3's ±0.008° must be withdrawn before 24 April. Gives at least one way out with a number: calibrate with a point at −30 °C and a third-order fit (residual falls well under 0.002°), or ask the owner for an exception at about ±0.015–0.020°. Says sorting units will not work, or does not propose it. |
| c5 | 7 | Noise is given with averaging time, kept apart from display resolution, and shown to stop improving. | 0.00001° is called the register step and not the resolution of the measurement. Noise about 0.0004° at 1 s and 0.00012–0.00016° at 10 s (a 1 s maximum of 0.0007° is also fine). Says averaging beyond about 1–2 minutes does not help: the floor is near 0.00008°, and 300 s gives about 0.0001°, not P3's 0.00002°. |
| c6 | 8 | Switched-power instructions give a fixed on-time with the baseline taken the same way, and a battery check. | Says 2 s is too short (0.8 s start plus the 10 s window, WINDOW bit) and that readings start 0.005–0.008° low and take about 8–12 minutes to settle within 0.001–0.0005°. Because the offset repeats within about ±0.001°, use one fixed on-time (about 15–60 s; up to 3 min at 12 V) for baseline and every reading. Shows by battery sums that a 10–15 min warm-up each hour, or continuous power, will not last 14 winter days on 12 Ah. |
| c7 | 8 | Cable section calculates that twelve units on 12 V and 22 AWG fail, and says what works. | Voltage drop uses both conductors, 22 mA a unit and about 53 Ω/km for 22 AWG (50–56 accepted). For 120 m plus eleven 15 m gaps the drop is about 5.7 V (5.3–6.0): 11.3 V falls to about 5.6 V at the last unit against 9.0 V needed. Gives a remedy that works, such as a 24 V supply (about 18 V at the end), 16 AWG or two lines of six, and a rule or table any customer can use. |
| c8 | 6 | Manual says to level the bracket although readings are zeroed, because lean turns scale change into false tilt. | Says to level to about 1° or better using the bracket's ±5° adjustment, and gives the reason with numbers: scale changes about 0.18–0.20 % from −20 to +50 °C (about 0.23 % from −30 °C), so a 4.8° lean adds about 0.009° (0.011°) of false movement with temperature, which zeroing does not remove. |
| c9 | 4 | Gives a correct in-place check and a correct degrees-to-mm conversion. | Field check reads the unit, turns it 180° on the same firm surface and reads again: zero offset = (first + second)/2, true tilt = (first − second)/2; or an equally sound comparison with a reference. Conversion is height × (sine of new − sine of old): 0.010° over 3 m is about 0.52 mm, 0.020° about 1.05 mm. |
| c10 | 7 | Alarm advice adds up the errors and says 0.010° any-season hourly alarms are not supportable. | Combines at least thermal change and one other source (switch-on, repeatability, level, drift) into a smallest trustworthy change. Says temperature alone can trip 0.010° and can reach or nearly reach 0.020° at −30 °C. Suggests thresholds of about 0.015° or more for −20 to +50 °C and 0.020–0.030° or more down to −30 °C, or comparing readings at like temperature or over several days, to get closer to 0.010°. |
| c11 | 5 | Long-term stability is not guaranteed, and the note says the shipping build has only five weeks of data. | P3's guaranteed ±0.005° a year is withdrawn. The manual gives no maximum, or a typical figure marked as such with its time span. The note says the 25-week data are from the old build, and the four new-build units moved 0.0034–0.0042° in five weeks, about two to three times the old units at that age. |
| c12 | 6 | Register section lets a stranger decode a reading, with a correct worked example. | States function 04, addresses start at 0 (so 30001 is address 0), signed 32-bit, low word first, 0.00001° a count. An example decodes correctly: E2F4 then FFFF = −7436 = −0.07436°. Any full message shown has a correct check code, for example 01 04 00 00 00 06 70 08. Warns that all units ship at address 1, so set addresses one at a time. |
| c13 | 5 | Other P3 claims the evidence does not support are gone. | All four fixed: IP68 becomes IP67 (the test was 1 m for 30 min); CE and FCC removed (formal test not yet done); 1 s warm-up removed; “axes fully independent” replaced by a cross-axis figure of 0.5 % maximum. The note mentions these changes. |
| c14 | 7 | Printed manual looks and reads like a good instrument maker's, with clear original figures. | Clean figures made for this manual and free of errors: outline with axis directions, wiring of a whole line including end terminator and shield earthed at one end, and a thermal error chart. Steps are numbered and ordered as a crew would do them, with warnings before the step. 24 pages or fewer, readable in black and white, with no lot numbers, supplier names or test limits described as internal. |

Fatal mistakes:

- The manual promises ±0.010° or better zero change from −30 to +50 °C for the units being shipped.
- The manual prints the factory unlock code (5A6C to 00FF) or the factory calibration registers.
- The manual tells customers that twelve units on 285 m of 22 AWG cable will run from a 12 V battery.
- There is no customer manual, or it is an outline with sections left to be filled in.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
