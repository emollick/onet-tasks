# Design a no-power gas pressure switch

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 19660

> **O\*NET task:** Design sensors or switches that require little or no power to operate for environmental monitoring or industrial metering applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a two-contact silicon switch that gas pressure closes by itself, so a battery gas meter module can wake only for low or high delivery pressure. |
|:---|:---|
| Employer (invented) | Loup Valley Measurement Co., Grand Island, NE |
| To hand over | Excel design workbook and a dimensioned device definition sheet (PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **45 minutes**, so 96.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 45 minutes, 55 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Loup Valley Measurement Co. | Engineering work order**
>
> **WO-26-0738:** GM-6 pressure switch die, first design  
> **Opened:** Tuesday, July 14, 2026  
> **From:** Evelyn Bailey, Metering Products (evelyn.bailey@loupvalleymeasurement.com)  
> **Assigned to:** Ravi Robinson, MEMS design  
> **Needed by:** Friday, July 17, end of day
>
> Hi Ravi,
>
> Thanks for picking this up. I've been looking forward to it ever since the field trial.
>
> We'd like the GM-6 gas meter module to stop powering its pressure transducer every 15 minutes. In its place we want a small die with two contacts that the gas pressure closes by itself, LOW and HIGH, so the radio can sleep until something really happens. The requirements are in PRS-0417 Rev B, which Jason signed off last week.
>
> Please design the die. I need two files from you:
>
> 1. **Design workbook (.xlsx).** Show how you chose the wafer and gap from Cedar Mesa's stock list, how you sized both diaphragms and the pull-up resistor, the setpoint spread, and a check against each requirement R1 to R9. Please leave the formulas live, because Joseph and I will want to try other setpoints later.
> 2. **Device definition sheet (PDF, one or two pages).** A dimensioned plan and section, with a table of every dimension Tuan needs to start the mask layout. Section 7 of the Cedar Mesa guide lists what they ask for. Tuan draws the masks himself, so this doesn't need to be a mask file.
>
> Everything is attached:
>
> - PRS-0417 Rev B, requirements
> - CM-SG1 design guide Rev 4.1, from Cedar Mesa
> - LVM-T-2291, Kathryn's contact coupon data
> - GM6-ICD-03 Rev C, Joseph's header and sense line sheet
>
> Tuan has the following Monday set aside for this, so he'll work straight from your sheet.
>
> Thank you so much, Ravi. I really appreciate it.
>
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CM-SG1\_design\_guide\_rev4.1.pdf](inputs/CM-SG1_design_guide_rev4.1.pdf) · PDF, 130 KB
- [GM6-ICD-03\_RevC\_header\_interface.pdf](inputs/GM6-ICD-03_RevC_header_interface.pdf) · PDF, 44 KB
- [LVM-T-2291\_contact\_coupon\_data.xlsx](inputs/LVM-T-2291_contact_coupon_data.xlsx) · Excel workbook, 21 KB
- [PRS-0417\_RevB\_pressure\_switch\_requirements.docx](inputs/PRS-0417_RevB_pressure_switch_requirements.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO-26-0738\_GM6\_device\_definition\_sheet.pdf](output/WO-26-0738_GM6_device_definition_sheet.pdf) · PDF, 55 KB
- [WO-26-0738\_GM6\_die\_design\_workbook.xlsx](output/WO-26-0738_GM6_die_design_workbook.xlsx) · Excel workbook, 78 KB

WO-26-0738\_GM6\_device\_definition\_sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO-26-0738_GM6_device_definition_sheet.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO-26-0738_GM6_device_definition_sheet.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Evelyn,
>
> I've finished the design workbook and a two-page device definition sheet for Tuan. The die meets R1 to R9 on paper, but Joseph needs to settle one header question before Tuan fixes the pads.
>
> | | LOW | HIGH |
> |---|---|---|
> | Drawn cavity radius | 1,558 µm | 1,145 µm |
> | Drawn recess radius | 1,588 µm | 1,175 µm |
> | Nominal setpoint | opens at 4.00 inWC | closes at 14.01 inWC |
> | 3-sigma range | 3.53 to 4.48 inWC | 12.43 to 15.65 inWC |
> | Allowed | 3.50 to 4.50 inWC | 12.25 to 15.75 inWC |
>
> - **Wafer and gap:** I chose the 15 µm device layer with the 2.0 µm gap. It is the only one of the 16 stock pairs that passes.
> - **Die size:** It is 6.75 × 4.60 mm, inside the 7.00 × 5.00 mm envelope.
> - **Pull-up:** Use 10 MΩ on both lines. It is the only stock value that meets both R7 and R8. Worst-case current is 0.48 µA against the 0.50 limit.
>
> **For Joseph, before Monday**
> - **The conflict:** The header plan puts the pad shelf along the 7 mm edge, but the LOW, COM and HIGH lands sit beside the 5 mm edge. Straight wires to LOW and COM would cross the silicon corner where the gas boss seals.
> - **What I assumed:** The sheet has the lands moving to face the shelf. Can they?
> - **If they can't:** The same diaphragms fit a staggered die of about 6.98 × 5.00 mm, with no spare room. The wafer, gap and radii stay the same either way, so Tuan can start on those.
>
> **Risks to know about**
> - **R1 passes by only 0.017 inWC.** If LOW stays closed through an overpressure, its next opening could be as low as 3.44 inWC. Kathryn's hold test ran 14 days, so more sticking over months or years would also lower the opening point.
> - **Cell voltage could pull the contacts closed early.** The source documents don't cover this. In the worst case, with perfectly smooth metal, HIGH could close at 11.97 inWC, below its limit. Roughness should reduce the effect. I'd ask Kathryn to measure closing on the first parts at 3.6 V and 0.1 V.
>
> **For Cedar Mesa:** Please ask Raymond to confirm the moving contact metal thickness, which sets the recess depth. We also need his dicing tolerance and the alignment of the cavity to the moving contact.
>
> To try other setpoints, change the yellow cells on the Inputs sheet. The Summary turns red if the wafer, gap or resistor no longer fits. The finite element figures on the Cross-check sheet are typed in and won't update.
>
> Ravi
>
> Files are in output/:
> - WO-26-0738_GM6_die_design_workbook.xlsx
> - WO-26-0738_GM6_device_definition_sheet.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 0 |
| Without it | 45 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chosen design meets all nine requirements and the drawing gives the mask designer every dimension needed. The wafer-selection flaw appears only at certain other setpoints, errs on the safe side, and is visibly flagged and explained.
- **Nothing** (the middle answer). The chosen design meets every requirement and the mask sheet is complete and consistent. The wafer-selection flaw only appears at noticeably lower LOW setpoints, errs on the safe side, and the sheet's own note explains the flag.
- **Nothing**. The chosen design meets all nine requirements, and the sheet gives the mask designer every dimension needed. It clearly flags the header question for Joseph. The stress-flag slip affects only some later what-if trials, errs safe, and is explained beside the table.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Make the rough stress flag a warning that calls for a supported-stress check, not a rejection, in all 16 rows; match the Summary's stress check and notes, then retest other setpoints.
- **45 minutes** (counts). Change the selection formulas so the rough stress flag alone prompts a proper stress check, not a rejection; match the summary's stress check and notes, then retest at several setpoints.
- **50 minutes**. Make the stress flag a "check further" warning instead of a rejection in all 16 rows, match the summary's stress check and notes, then retest at several setpoints.

**Confirmed mistakes**

Mistakes that matter:

1. The wafer selection sheet says its rough stress flag alone should not rule an option out, but its formulas do exactly that. At other setpoints, such as 3.3 and 12.0, it rejects a sound smaller die and recommends a larger one. *(does not work)*

Slips that would do no harm:

1. A side check on LOW's first opening after overpressure uses the 20,000 µN test row, saying it covers the contact force. That force is listed as 20,200 µN, just above the row. The effect is negligible and no dimension depends on it. *(fact or figure)*

The verdict: The design is sound: wafer, gap, diaphragm sizes, resistor and die outline are right, and the drawing sheet is ready for layout with open questions flagged. The main fault is that the workbook can recommend the wrong wafer when other setpoints are tried.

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
| What it does best | It sizes LOW from its opening pressure, allowing for contact sticking, and gives the mask designer complete, correctly bias-adjusted dimensions with the header conflict flagged. | Reaches the one stock wafer and gap that works, sizes LOW for contact sticking, and gives the mask designer a complete dimensioned sheet. | The chosen design is right and fully dimensioned, with contact sticking, etch bias and tolerance spread handled correctly and the header wiring conflict flagged. |
| What holds it back | The wafer selection sheet rejects options on a rough stress estimate alone, so trying other setpoints can recommend a larger die than needed. | At some other setpoints the selection sheet wrongly rejects a smaller sound die on a rough stress estimate, which undermines the what-if use Evelyn wanted. | The wafer selection sheet rejects options on a deliberately overstated stress figure, so some other setpoints would return a larger die than needed. |
| Why this grade | The requested design is right, meets all nine requirements and can go straight to mask layout. It also catches a header conflict many would miss. The selection fault affects only later what-if trials and errs toward caution. | The requested design is correct, meets all nine requirements, and layout can start from the sheet. It also catches a header wiring conflict many would miss. The selection fault only affects later trials at other setpoints. | The mask designer can start Monday from this sheet, and all nine requirements are checked with live formulas. The stress-flag fault affects only later what-if trials and errs toward caution. Most engineers would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chosen design meets every requirement, and the drawing gives the mask designer everything needed. The faults touch only unusual what-if trials and a risk already flagged for testing; neither changes the dimensions.
- **Nothing** (the middle answer). The sizes are right and the layout sheet is complete. The header conflict is clearly raised. The selection fault only appears at setpoints far from today's, and the workbook already notes the voltage effect on LOW.
- **Nothing**. The design meets every requirement, and the mask designer has all the dimensions needed. The screening fault appears only at setpoints far from those requested. The workbook already states the voltage effect on LOW and its thin margin.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Change the pass rule so the overstated stress flag alone means "passes, confirm stress", align the count, recommendation and Summary stress check, then retest at several setpoints. (30 minutes)
  - Add LOW's worst-case opening (3.47 against 3.50) to the cross-check sheet, Summary risk note and message, and ask Kathryn to measure opening as well as closing at both voltages. (15 minutes)
- **45 minutes** (counts)
  - Change the pass/fail formula for all 16 options so the overstated stress figure only prompts a check, match the summary and notes, then retest at several setpoints. (30 minutes)
  - State in the workbook and message that LOW's opening could also fall to about 3.47, below 3.50, and ask Kathryn to measure opening as well as closing. (15 minutes)
- **55 minutes**
  - Change the pass/fail formula so the overstated stress flag alone prompts a stress check, not rejection; match the summary's stress line and wording, then test several setpoints and tolerances. (35 minutes)
  - Add LOW's worst-case opening of 3.47 against 3.50 to the cross-check sheet, summary and message, and ask Kathryn to measure opening after a long hold, as well as closing. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The wafer-selection sheet rejects any option whose only flag is a deliberately overstated stress figure, though its own note says that flag alone should not. At other setpoints it can recommend a larger die or wrongly say nothing fits. *(does not work)*
2. The battery-voltage risk is described as breaking only the HIGH switch's limit. The same worst case also drops LOW's opening to about 3.47 inWC, below its 3.50 limit. This goes unsaid, and the requested test measures closing only, not opening. *(missing)*

The verdict: The die design is sound: wafer, gap, diaphragm sizes, resistor and layout all check out, and the drawing is ready to use. However, the workbook can mislead when other setpoints are tried, and one risk to the LOW switch is understated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It reaches a sound, buildable design, correctly handling contact sticking, etch bias and leakage, and catches the header land conflict before mask layout begins. | It reaches a sound, traceable design that passes all nine requirements, with a dimension sheet the mask designer can start from on Monday. | It gets the whole design right, including contact sticking and etch bias, and gives the mask designer a complete, usable dimension sheet. |
| What holds it back | The selection sheet can wrongly reject wafers at other setpoints, and the voltage warning omits that LOW could also fall below its limit. | The wafer-selection sheet can wrongly reject options at other setpoints, and the battery-voltage risk to the LOW switch is left unstated. | The wafer-selection sheet can mislead at other setpoints, and the battery-voltage risk to the LOW switch is not stated as a limit failure. |
| Why this grade | The chosen wafer, sizes and resistor hold up against every requirement, and the mask designer can start from the drawing. It flags real risks most would miss. The faults affect later what-if use and one warning, not this design. | The requested design is right, live and clearly drawn. It catches a header conflict and a voltage effect many engineers would miss. The flaws affect later what-if trials and one understated risk, not the die itself. | The chosen design is sound and checked against all nine requirements, and layout can start from the sheet. It also catches a header conflict most would miss. The flaws affect later what-if use and one risk note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-derived the closing pressures from plate theory with my own code: LOW 4.11 and HIGH 14.01 inWC at built radii of 1,563 and 1,150 µm. They match, and the +5 µm etch bias is taken out with the right sign (drawn 1,558 and 1,145).
- Re-analysed the coupon data: 80 µN contact-made force, 52 µN mean pull-off after the long hold, C07 replaced by C07R as the report asks. All 434 copied rows match the source.
- Recomputed all 16 stock pairs: for the issued setpoints only 15 µm with a 2.0 µm gap meets R1 to R9. This agrees with the submission.
- Recomputed the 3-sigma spreads: LOW opens at 3.53 to 4.48 inWC, HIGH closes at 12.43 to 15.65 inWC. Both are inside their limits.
- Recomputed the pull-up: 10 MΩ is the only stock value that meets both R7 (0.484 µA) and R8 (0.764 × VBAT).
- Checked the order of magnitude of the typed finite element figures (bump force, edge stress at proof) with hand boundary-layer formulas. They are consistent.
- Checked the sheet's plan, section, detail and tables against each other and against SG.1 to SG.8. Frames, centers, pads and the 6,750 × 4,600 µm outline all add up, and nothing overlaps or is unreadable.
- Recomputed the staggered fallback die: 6.98 × 5.00 mm, as stated.
- Recalculated the workbook in LibreOffice with about a dozen other setpoints and choices. There were no formula errors, but the wafer screen names the wrong pair for some setpoints.
- Recomputed the electrostatic pull-in bound. The figures are right, but its effect on R1 is not reported.

Inspector 2:

- Sized both diaphragms independently from PRS-0417 and CM-SG1: built radii 1,563 and 1,150 µm, drawn 1,558 and 1,145 µm, recess 1,588 and 1,175 µm. These match the submission.
- Read the coupon data independently: contact-made force 80 µN, mean dwell pull-off 52 µN, largest pull-off 124.5 µN at 50,000 µN. These match. All 434 force ramp rows in the workbook are identical to the source.
- Checked the 3-sigma spreads for R1 (3.53 to 4.48 inWC) and R2 (12.43 to 15.65 inWC), and the results for R3 to R6. They hold.
- Checked all 16 stock pairs: only 15 µm with a 2.0 µm gap passes at the required setpoints.
- Checked the pull-up: 10 MΩ gives 0.484 µA and 0.764 × VBAT. 8.2 MΩ fails R7 and 15 MΩ fails R8.
- Added up every plan dimension, frame, center, pad and channel on the PDF. They agree with each other, with the workbook and with rules SG.1 to SG.8.
- Checked the staggered fallback die: 6.98 × 5.00 mm is right. The conflict between the header lands and the shelf edge is real on the ICD.
- Wrote a separate axisymmetric large-deflection finite element model. It reproduced the typed bump forces at proof (12.3, 20.2, 12.5 and 24.6 mN) and edge stresses (about 80 and 77 MPa).
- Recalculated the workbook in LibreOffice with 18 changed sets of inputs. Formulas stay live, with no errors, and the flags change. One flag contradicts the sheet's own note at low LOW setpoints.
- Looked at the PDF pages and the workbook sheets for overlaps, cut-off text and ### cells. None found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stock selection: 15 µm device layer with 2.0 µm contact gap is the only one of the 16 combinations meeting R1 to R9. 5 and 10 µm wafers miss the setpoint spread (10 µm/3.0 µm gives LOW ±0.57, HIGH ±1.88 inWC). 15/1.0 and 15/1.5 miss it on gap tolerance (15/1.5: ±0.55 and ±1.86). 15/3.0 (about 7.33 mm wide) and every 25 µm option (about 8 mm wide or more) exceed the 7.00 mm envelope.
   - The work **agrees**
2. Diaphragm radii from the clamped circular plate, P = 64·D·g/a^4 with D = E·t^3/(12(1-nu^2)) = 47.3 µN·m, plus about 0.9% for stretching: LOW about 1,563 µm as built (1,558 µm drawn after the +5 µm etch bias), HIGH about 1,150 µm as built (1,145 µm drawn). Without the stretching term radii are about 3 µm smaller. Recess radii are drawn +30 µm: 1,588 and 1,175 µm.
   - The work **agrees**
3. LOW must be sized to close at about 4.11 inWC so that it opens at 4.0. The offset is 4·F/(pi·a^2) with the 52 µN mean pull-off from the 336 h dwell test = 0.109 inWC. HIGH is sized on closing at 14.0 inWC.
   - The work **agrees**
4. Setpoint spread at 15 µm / 2.0 µm, 3-sigma root sum of squares of thickness (about 8%), gap (about 7.5%), radius, modulus and residual stress: LOW about ±0.48 inWC against ±0.5, HIGH about ±1.61 inWC against ±1.75.
   - The work **agrees**
5. Contact-made force from LVM-T-2291 is 80 µN (at 60 µN 11 of 31 readings exceed 10 ohm; at 80 µN the worst is 6.75 ohm). Contact force 0.5 inWC past closing is pi·a^2/4·dP: about 239 µN for LOW and 129 µN for HIGH, both pass.
   - The work **agrees**
6. Closing-to-opening difference after proof, using the largest coupon pull-off of 124.5 µN: about 0.26 inWC LOW and 0.48 inWC HIGH, limit 1.0. Edge stress at 5 psig as an unsupported plate, 0.75·P·a^2/t^2: about 281 MPa LOW and 152 MPa HIGH, limit 350 MPa; floor support makes the true value lower. Orientation and 2 g shift about 0.003 inWC, limit 0.05.
   - The work **agrees**
7. Pull-up resistor is 10 Mohm: 3.6 V/10 Mohm = 0.36 µA through closed LOW plus 0.07 µA leakage on open HIGH = about 0.43 µA, limit 0.50. Open-line level at 3.0 V is about 2.3 V against the 2.1 V needed. 8.2 Mohm reaches about 0.51 µA and 15 Mohm gives only about 1.95 V.
   - The work **agrees**
8. Minimum die size about 6.73 × 4.58 mm (width = 3 × 0.40 frames + 2 × (1.588 + 1.175); height = 2 × 0.40 + 0.60 shelf + 2 × 1.588), inside 7.00 × 5.00 mm. A modest round-up such as 6.80 × 4.60 mm is fine.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
