# Design low-power heater film for freezer doors

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › everyday assignment for O\*NET task 19671

> **O\*NET task:** Design nano-enabled products with reduced toxicity, increased durability, or improved energy efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a silver nanowire heater film for two sizes of freezer door and write the build specification that the coating line and the customer will use. |
|:---|:---|
| Employer (invented) | Narrows Thermal Films, Inc., Brooklyn, NY |
| To hand over | Build specification (PDF) with layout drawings, and calculation workbook (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Oliver <roliver@narrowsthermal.com>  
> **To:** Folake Chapman <fchapman@narrowsthermal.com>  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** Build spec for the Bruckner freezer door heaters, D24 and D30
>
> Folake,
>
> Bruckner is dropping its always-on tin-oxide freezer glass and wants a 24 V nanowire heater film in its place. I need the design finished and written up as our build specification, BS-118 Rev A, covering both door sizes. Matthew will run the pilot lot on Line 2 from it, and Judy Kealoha at Bruckner has to approve it first. I want it by end of day Thursday.
>
> Choose the ink, overcoat, adhesive and busbars from what we have in stock, and set the coat weights and line settings. The heater has to hold the dew point margin at the end of its life and stay under Bruckner's power limit on day one. Show me both numbers for both doors, at the proper worst case, next to the limits.
>
> I would like to run one coat weight for both sizes. If the numbers don't allow it, specify two and show why.
>
> Follow ED-07 for the method and for what goes in the document. The layout drawings belong inside it, one per door, fully dimensioned. A flat 2D drawing is fine.
>
> Send me two files:
>
> 1. BS-118 Rev A as a PDF, ready to go to Bruckner and to the line.
> 2. The calculation workbook (.xlsx) with live formulas, so I can change an input and follow it through.
>
> Attached are Bruckner's spec and glass drawing, ED-07, Abebe's spring coating trials, Soo-ah's ageing results, and the current stock and Line 2 settings.
>
> Please don't round anything in our favor. If a margin is thin, the document should say how thin.
>
> Rosemary
>
> Rosemary Oliver  
> Director of Engineering  
> Narrows Thermal Films, Inc.  
> Brooklyn, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BDC-D-2087\_outer\_lite.pdf](inputs/BDC-D-2087_outer_lite.pdf) · PDF, 45 KB
- [BDC-ES-0412\_RevB\_heater\_film\_spec.pdf](inputs/BDC-ES-0412_RevB_heater_film_spec.pdf) · PDF, 47 KB
- [ED-07\_Rev4\_heater\_film\_design.docx](inputs/ED-07_Rev4_heater_film_design.docx) · Word document, 69 KB
- [Line2\_AgNW\_coating\_trials.xlsx](inputs/Line2_AgNW_coating_trials.xlsx) · Excel workbook, 10 KB
- [Materials\_and\_Line2.xlsx](inputs/Materials_and_Line2.xlsx) · Excel workbook, 10 KB
- [Overcoat\_ageing\_Q2-2026.xlsx](inputs/Overcoat_ageing_Q2-2026.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BS-118\_RevA\_build\_specification.pdf](output/BS-118_RevA_build_specification.pdf) · PDF, 73 KB
- [BS-118\_RevA\_calculations.xlsx](output/BS-118_RevA_calculations.xlsx) · Excel workbook, 60 KB

BS-118\_RevA\_build\_specification.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BS-118_RevA_build_specification.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BS-118_RevA_build_specification.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> BS-118 Rev A (8 pages, both layout drawings inside) and the calculation workbook are done. Both doors meet both limits, but the margins are thin. One coat weight won't work for both, so I specified two.
>
> | | D24 | D30 | Limit |
> |---|---|---|---|
> | Dew point margin, end of life, worst case | 2.12 K | 2.16 K | 2.0 K or more |
> | Power, new film, worst case | 54.5 W | 81.0 W | 56 W / 84 W |
> | Nominal sheet resistance | 33.8 Ω/sq | 20.9 Ω/sq | – |
> | Silver coat weight | 53.0 mg/m² | 72.5 mg/m² | 90 mg/m² |
> | Busbar | BB-6 | BB-10 | – |
>
> **Materials:** NW-40 ink, TC-210 overcoat at 110 nm and OCA-22-100 adhesive. No other ink and overcoat set we have aged passes every rule.
>
> **Why two coats:** D24 needs 32.9 to 34.7 Ω/sq and D30 needs 20.2 to 21.6. With D24's coat, D30's margin falls to 0.36 K. With D30's coat, D24 draws 88.1 W.
>
> **Where it could go wrong**
> - **Contact resistance:** we only have 24-hour readings. If it grew to ED-07's 1 % limit, with tail resistance and bar placement also against us, D24 would fall to 1.98 K. I suggest an aged contact test.
> - **Ageing:** I allowed 9 %, and D24 runs out of margin at 11.9 %. D24's coat is also lighter than any coupon Soo-ah aged.
> - **Ink:** this lot has never been coated, so Matthew must check the set-up web first. The 3.23 L left over would not cover a full repeat of D30.
>
> **To close before Judy signs** (listed on page 1)
> - We need supplier statements on PFAS and RoHS. Our records certify RoHS for the busbar foil only.
> - We hold no outgassing data for the DT-25 tape or the busbar adhesive, and both sit inside the sealed unit.
> - Bruckner needs to agree the tail end: 6 mm foil, with the last 10 mm bare.
>
> **My assumptions, please check**
> - I dated it 07/16/2026 and left "Prepared by" blank.
> - The film size tolerance (+0/−1 mm), the 2 % set-up aim and the size check are mine, not ED-07's.
> - I had no laser or laminator settings, so the spec points to Line 2's current recipes.
>
> The workbook recalculates when you change an input; I tested it with other inks, bars and limits. A last cosmetic tidy of the workbook's cell spacing didn't get done; no numbers are affected.
>
> Files are in output/:
> - BS-118_RevA_build_specification.pdf
> - BS-118_RevA_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The key figures hold up when recalculated, both doors meet their limits, and thin margins and missing supplier statements are stated openly. The 89.0 versus 88.9 slip is only an expected reading; the pass limit is 86.5.
- **Nothing** (counts). Both doors meet their limits, the thin margins are stated openly, and the settings and drawings are complete. The 89.0 against 88.9 % slip is only an expected reading, far above the 86.5 % limit, so it changes nothing.
- **Nothing**. Both heaters meet the limits, the workbook recalculates cleanly, and the drawings and line settings are complete. The 0.1-point light transmission mismatch changes no decision, and missing supplier statements are openly listed for closing before approval.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The test table on page 7 says to expect 89.0 % light transmission for the D24 film at its heaviest coat. The performance table on page 3 says 88.9 %. The calculated value is 88.98 %, so 88.9 % is right under the no-favorable-rounding rule. *(fact or figure)*

The verdict: A sound, complete build specification: materials, coat weights, layouts and worst-case results all check out against the source files, and it says plainly how thin the margins are. The only fault found is one harmless rounding mismatch in a light transmission figure.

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
| What it does best | It proves both doors meet both limits at the true worst case, and says plainly how thin the margins are and what could use them up. | It finds a design that meets both tight limits on both doors and states plainly how thin each margin is and what could erode it. | Correct design for both doors at the true worst cases, with thin margins stated openly and tested against effects the standard leaves out. |
| What holds it back | One expected light transmission figure is rounded up to 89.0 % in the test table while the performance table correctly says 88.9 %. | The document is dense, and one expected light transmission figure on page 7 is rounded up, disagreeing slightly with the page 3 table. | Expected light transmission for D24 reads 89.0 % in the test table but 88.9 % elsewhere, a harmless rounding mismatch. |
| Why this grade | The design is right, the factory line can run from it, and the customer can approve it. It avoids the traps in the source files, shows why two coatings are needed, and flags missing supplier evidence. The only slip is harmless. | The design choices are sound, both doors pass at true worst case, and two coat weights are clearly justified. Drawings, line settings and a live workbook are usable as delivered. The only slip found is a harmless rounding mismatch. | Materials, coat weights and line settings are right, both limits are met and honestly shown, and two coats are justified. Drawings and live workbook are usable. Only a trivial rounding slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design figures check out against the supplied data, both doors meet both limits, drawings and line settings are complete, and thin margins and missing supplier papers are stated openly. The two small slips change nobody's decision.
- **Nothing** (counts). Both heaters are fully designed, the key figures check out against the source files, and thin margins and missing supplier papers are stated openly. The two known slips change no decision, setting or pass result.
- **Nothing**. Key results recompute correctly, both doors meet both limits, and the drawings and line settings are complete. Missing supplier statements are openly listed. The 0.1-point rounding slip and fixed tape length change nobody's decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test table on page 7 says to expect 89.0 % light transmittance for the smaller door at its heaviest coat; page 3 says 88.9 %. The calculated 88.98 % should be rounded down, as the document promises. The limit is 86.5 %, so it still passes. *(fact or figure)*
2. The workbook says everything follows the inputs, but the insulating tape length is typed in as 50 mm per tail. Changing the tail length leaves the tape total at 10.5 m. Today's figure is right, and 300 m is in stock. *(does not work)*

The verdict: The specification is sound and ready to use: materials, two coat weights, line settings and drawings check out, and the thin margins are stated openly. Only two harmless slips remain, a 0.1-point rounding mismatch and one tape length that ignores input changes.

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
| What it does best | Gets every design choice right and states plainly how thin each margin is, including what could push D24 below the limit. | It picks the only workable material set, proves two coat weights are needed, and states plainly how thin each margin is. | It picks the right materials and two coat weights, shows both worst-case numbers beside the limits, and states plainly how thin the margins are. |
| What holds it back | The drawings are plain, the workbook layout is left a little untidy, and one tape length does not follow the inputs. | Supplier statements and outgassing data are still open, and small slips remain, such as 89.0 % against 88.9 % transmittance. | Small loose ends remain, such as one transmittance figure that differs between pages and a tape length in the workbook that does not update. |
| Why this grade | Both heaters meet both limits with correct worst-case sums. The document covers everything the company standard asks for, the line can run from it, and open risks are stated honestly. The only slips found are harmless. | The design meets both limits on both doors, and the line could run from it. Drawings, tests, stock and rejected options are all covered. It openly flags thin margins and missing evidence, and the two slips found are harmless. | The design is correct, follows the company standard section by section, and includes usable drawings and line settings. It also flags missing supplier evidence and untested risks that many engineers would miss. The slips found are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Heat balance recalculated independently: dew point 18.29 °C, 45.84 W/m² needed at worst case and 27.94 W/m² at rating. Matches.
- Ageing allowance recalculated for all 10 coupon sets, leaving out A031: NW-40 with TC-210 at 110 nm gives 8.53 %, rounded up to 9 %. All ten match.
- Nominal Rs windows: 32.86 to about 34.8 Ω/sq (D24) and 20.14 to about 21.7 Ω/sq (D30). They do not overlap, so two coat weights are justified.
- Worst-case results: 54.44 W and 80.96 W. Margins are 2.126 K and 2.160 K, or 2.14 K and 2.18 K if the bar drop is taken at aged current. The quoted figures are correct and slightly conservative.
- Layout traced from the glass drawing and ED-07: film 556 × 1546 and 708 × 1800, heated area 540 × 1542 and 684 × 1796, bars hidden, tails clear the 12 mm slot. Correct.
- Busbar choice: volt drop 1.07 % for BB-6 on D24, 1.11 % for BB-10 on D30, and 1.87 % for BB-6 on D30, which fails. Correct.
- Coat weight fit: the quadratic gives 33.56 and 20.85 Ω/sq at 53.0 and 72.5 mg/m². The local slope is about −1.5 % Rs per 1 % ink. Correct.
- Wet thickness for lot NW40-2606, pump rates, shim overrun, web, ink, overcoat, foil and tape quantities all match the stock and Line 2 data.
- Section 9 alternatives: every rejection reason (window, contact, haze, PFAS, tape) is supported by the data.
- Workbook recalculated in LibreOffice as supplied and with changed ink, overcoat thickness, bar, adhesive, power limits and Rs tolerance. Changes carry through with no error cells, and the checks turn to FAILS where they should.
- All eight PDF pages and both layout drawings viewed: dimensions agree with the text, nothing is unreadable, and the stated scales measure correctly on the D24 sheet.
- Every ED-07 §10 content item is present, and the claims in the message match the files.

Inspector 2:

- Heat balance, dew point, power, energy and case-off temperature recalculated from the inputs: all match (dew point 18.29 °C, 45.84 W/m² needed, 54.44 and 80.96 W, 0.558 and 0.824 kWh, 35.2 and 35.3 °C).
- Dew point margin at end of life recalculated: 2.14 and 2.18 K using the drop in the aged film, against 2.12 and 2.16 K stated. The submission uses the nominal-Rs drop, which is slightly conservative.
- Ageing allowance for all ten ink and overcoat sets recalculated (mean + 2 sample standard deviations, rounded up): every figure matches, and withdrawn coupon A031 is excluded.
- Nominal Rs windows and the two-coat conclusion recalculated: 32.9 to 34.7 and 20.2 to 21.6 Ω/sq, with no overlap. Correct.
- Coat weight fit checked: the quadratic log fit follows the trial points better than a plain power law. 53.0 and 72.5 mg/m², and the XRF ranges, are supported.
- Wet thickness, pump rates, web length, ink, overcoat, foil and tape quantities recalculated: all agree, and stock covers the order.
- Busbar choice, volt drop, contact share, line current against test bias, and adhesive-to-foil ratio checked: correct.
- Layout drawings checked against BDC-D-2087 and ED-07 §3: film, bar, slot, sightline and tail dimensions are right, and the stated scales measure correctly.
- Every trial run and ageing coupon in the workbook compared with the source files: no transcription errors. Void run L2-436 is listed as not used.
- Workbook recalculated in LibreOffice with 16 changed-input cases (ink, overcoat, bars, adhesive, RH, quantity, shim, tolerance, voltage, geometry): results and pass/fail flags follow, except the tape length noted below.
- ED-07 §10 contents list and the brief's requests checked against the PDF: all nine items are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Heat load: worst-case dew point 18.3 C, glass held at 20.3 C, needs about 45.8 W/m2 at the film plane. Rating condition dew point 14.3 C, needs about 27.9 W/m2. From the glazing resistances in BDC-ES-0412 and the 2.0 K margin in ED-07.
   - The work **agrees**
2. Only NW-40 ink with TC-210 overcoat at 110 nm works. Ageing allowance is 9 % (mean 7.3 + 2 x 0.62 = 8.5, rounded up). NW-70 fails haze (about 2.3 % on D24, 3.0 % on D30, limit 1.8 %); TC-F40 is PFAS; TC-210 at 220 nm fails the 1 % contact limit (about 1.8 to 2.5 %); TC-110 (30 % or 45 %), TC-210 at 60 nm (22 %) and NW-25 with TC-210 at 110 nm (23 %) age too much, leaving no usable Rs range.
   - The work **agrees**
3. Layout: film 556 x 1546 mm (D24) and 708 x 1800 mm (D30). D24 uses BB-6 (volt drop 1.07 %), heated area 540 x 1542 mm = 0.833 m2. D30 needs BB-10 (1.11 %; BB-6 gives 1.88 %, over the 1.5 % limit), heated area 684 x 1796 mm = 1.228 m2. Adhesive is OCA-22-100 (acid-free and at least 90 um thick).
   - The work **agrees**
4. Nominal sheet resistance: D24 range 32.9 to 34.8, set 33.8 ohm/sq. D30 range 20.1 to 21.7, set 20.9 ohm/sq. The ranges do not overlap, so two coat weights are needed.
   - The work **agrees**
5. Coat weight from the NW-40 fit, and wet thickness at the stock lot assay of 0.196 %: D24 about 53 mg/m2, 27 um wet, 580 mm shim, about 47 mL/min. D30 about 72.5 to 73 mg/m2, 37 um wet, 730 mm shim, about 81 mL/min. Overcoat 11 um wet, about 19 and 24 mL/min. Line speed 3.0 m/min.
   - The work **agrees**
6. Worst-case results: greatest power about 54.4 W on D24 (limit 56) and 81.0 W on D30 (limit 84). End-of-life output at the far end of the bars about 47.1 and 47.4 W/m2 against 45.8 needed, so the margins are only about 3 %.
   - The work **agrees**
7. Film resistance about 11.8 ohm (D24) and 7.96 ohm (D30), both +/- 7 %. Nominal current about 2.0 A and 3.0 A, power about 49 W and 72 W. Greatest line current about 14 and 18 mA/cm, below the 25 mA/cm ageing bias. Case-off glass about 35 C (limit 45).
   - The work **agrees**
8. Energy at the rating condition: about 0.56 kWh/day for D24 (limit 0.70, now 2.02) and 0.82 kWh/day for D30 (limit 1.00, now 3.07), roughly 73 % less. Pilot lot with 5 % spares is 63 and 42 pieces and takes about 6.3 L of NW-40 including purge, from 9.5 L in stock.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
