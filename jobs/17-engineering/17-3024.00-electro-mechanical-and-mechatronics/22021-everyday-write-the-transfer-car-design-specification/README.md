# Write the transfer car design specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22021

> **O\*NET task:** Translate electromechanical drawings into design specifications, applying principles of engineering, thermal or fluid sciences, mathematics, or statistics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a brick plant's drawings of an existing kiln transfer car into a design specification, with calculations, that fabricators can bid from for a new car. |
|:---|:---|
| Employer (invented) | Tobesofkee Brick Company, Macon, GA |
| To hand over | Word design specification and Excel calculation workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Graham, Plant Engineering Manager  
> **To:** Kavita Papadakis, Electromechanical Technician  
> **Date:** Tuesday, August 4, 2026  
> **Subject:** Design spec for new transfer car TC-3
>
> Kavita,
>
> We're buying a third kiln transfer car. It's a copy of TC-2, brought up to today's loads. I need the TC-2 drawings turned into a design specification the fabricators can bid from. Michelle Torres sends it to three shops Monday, so I need it by noon Friday.
>
> Attached:
> - TC-2 drawing set, Rev B, 5 sheets
> - Earl's walkdown notes from last week
> - July track scale weights
> - ES-102, our design basis
> - DS-00, the blank spec form
>
> The 1997 load rating on the drawings is too low now that we set heavier. Use the scale weights. Rework the travel drive, pusher hydraulics, electrical supply and panel cooling for that load, per ES-102. Where a TC-2 component still meets the standard, keep it. Where it doesn't, specify what does and list it in Section 8.
>
> Send me two files:
> 1. **DS-26-011, Rev 0 (Word)**, on the DS-00 form, all sections filled in. Every requirement needs a number, a unit and a limit. The shops get this one with the drawings.
> 2. **The calculations (Excel)**, live formulas, one line per result so I can trace any value in the spec. This stays in our file.
>
> Bibb Structural is checking the frame, axles and wheels on their own contract. They need the design weight and max wheel load from your spec, nothing else from you. Say in the scope that the structure is per their drawings. PLC program is ours too, so leave it out of the supplier's scope.
>
> Leave the approval line blank, I'll sign it.
>
> Delia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-00\_design\_spec\_form.docx](inputs/DS-00_design_spec_form.docx) · Word document, 38 KB
- [ES-102\_Design\_Basis\_Rev4.pdf](inputs/ES-102_Design_Basis_Rev4.pdf) · PDF, 10 KB
- [TC-2\_walkdown\_notes\_EDay.eml](inputs/TC-2_walkdown_notes_EDay.eml) · email, 2 KB
- [TC2\_drawing\_set\_RevB.pdf](inputs/TC2_drawing_set_RevB.pdf) · PDF, 45 KB
- [kiln\_car\_weights\_Jul2026.xlsx](inputs/kiln_car_weights_Jul2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DS-26-011\_Rev0\_Calculations.xlsx](output/DS-26-011_Rev0_Calculations.xlsx) · Excel workbook, 47 KB
- [DS-26-011\_Rev0\_Transfer\_Car\_TC-3.docx](output/DS-26-011_Rev0_Transfer_Car_TC-3.docx) · Word document, 47 KB

DS-26-011\_Rev0\_Transfer\_Car\_TC-3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DS-26-011_Rev0_Transfer_Car_TC-3.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DS-26-011_Rev0_Transfer_Car_TC-3.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia,
>
> DS-26-011 Rev 0 is ready for your signature, and the calculation workbook is ready for our file. The approval line is blank. I dated the spec Friday, 08/07/2026.
>
> **Loads for Bibb**
>
> | Load | Value |
> |---|---|
> | Design weight, loaded kiln car | 48,500 lb |
> | Transfer car deadweight, with the 650 lb Earl weighed | 16,550 lb |
> | Total moving weight | 65,050 lb |
> | Maximum wheel load | 20,300 lb |
>
> The design weight uses 52 of the 55 scale tickets. I left out two empty tare checks and the voided KC-53 ticket. Leaving the void in would have raised the design weight to 53,500 lb.
>
> **What changes from TC-2**
>
> | Item | TC-2 drawing | TC-3 |
> |---|---|---|
> | Travel motor and drive | 5 hp | 7.5 hp |
> | Brake | 25 lb-ft | 33.8 lb-ft min. |
> | Pusher pump motor | 5 hp | 7.5 hp |
> | Relief setting | 1,050 psi | 1,250 psi |
> | Festoon cable | #8, 150 ft | #6, 165 ft |
> | Main disconnect | 30 A | 60 A |
> | Panel cooling | Filter fan | Sealed, 1,800 Btu/h air conditioner |
>
> - **Speed and encoder:** the 17-tooth sprocket (92.2 ft/min) and the 1024 PPR encoder follow Earl's notes.
> - **Kept from TC-2:** the cylinder, pump, hydraulic lines, reservoir and No. 100 chain all pass. No oil cooler is needed; the oil runs at 135 F against the 140 F limit.
> - **Why TC-2 stalls:** a five-car string needs 7,275 lb of push, and TC-2 has 7,093 lb at its relief setting. Don't turn its relief up to 1,250 psi. That takes 5.8 hp, and its pump motor is 5 hp.
>
> **To settle before Michelle sends it Monday**
> 1. **Bibb's drawings:** the spec calls for them, but I have no drawing numbers or issue date. If their frame adds weight, the wheel load goes up about 313 lb per 1,000 lb.
> 2. **Heat shield and skid plate:** neither is on any drawing. The shops need a sketch, or access to the spare set.
> 3. **PLC, operator terminal and network switch:** the spec says same models as TC-2, but the drawings don't give model numbers. Earl can read them off the panel.
> 4. **Wall box JB-1:** please have someone confirm its feeder can carry TC-3. The car needs 31.9 A minimum ampacity and a 60 A disconnect. I assumed the same 8.6 kA fault current as TC-2.
>
> **Assumptions to check**
> - We supply the operator screens along with the PLC program, and the festoon support track.
> - The shop supplies wheel bearings to fit Bibb's axle.
> - Running tests are done at our plant. Delivery and setting the car on the rail go in the purchase order.
> - I added a test of 10 pushes against a four-car string, because TC-2 fails about one in five.
> - The No. 100 chain strength (19,530 lb) is the ASME figure from general knowledge, not from our files. The shop's data sheet has to confirm it.
>
> Files are in output/:
> - DS-26-011_Rev0_Transfer_Car_TC-3.docx
> - DS-26-011_Rev0_Calculations.xlsx
>
> Kavita

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 65 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The engineering and calculations are sound and follow the plant standard. But outside shops are told to match parts on the existing car that neither the specification nor the drawings describe, so they cannot price them.
  - Measure the spare heat shield and skid plate in the shop, then add their size, thickness, material and mounting to the specification so shops can price them. (40 minutes)
  - Read the makes and model numbers of the controller, network switch and operator screen off the existing car and put them in the specification. (20 minutes)
- **65 minutes** (counts). The loads, sizing and calculations are sound and follow the plant standard. But three outside shops cannot price parts described only as \"same as on TC-2\" when neither the specification nor the drawings say what those parts are.
  - Measure the spare heat shield and skid plate, then add their size, material, thickness and mounting to the specification, or mark them as details to follow. (45 minutes)
  - Read the make and model of the controller, network switch and operator screen off the existing car and state them in the specification. (20 minutes)
- **65 minutes**. The load, drive, hydraulic, electrical and cooling figures follow the plant standard and can be traced. But outside shops cannot price parts described only as \"same as on TC-2\" when no drawing or model number shows them.
  - Read the makes and model numbers of the controller, network switch and operator screen off the existing car, and put them in the scope and control panel sections. (20 minutes)
  - Measure the spare heat shield and skid plate in the shop, then give bidders their size, material and mounting in a short description or sketch. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Bidders must supply a controller, network switch and operator screen of "the same models as on TC-2", but no make or model is given in the spec or drawings. The models should be stated, or the gap flagged to Delia before issue. *(missing)*
2. Bidders must supply a heat shield and skid plate "the same as on TC-2", which the spec admits are not on the drawings. Only their combined 650 lb weight is given. Size, material and mounting are needed, or the gap should be flagged as open. *(missing)*

The verdict: The loads, motors, hydraulics, wiring and panel cooling are correctly worked out, traceable and carried into a complete spec. But bidders cannot price two items, the control hardware and the heat shield with skid plate, because neither is identified and nobody is told.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Every reworked value follows the plant standard, traces to a live calculation line, and appears correctly in the departures list. | Every rework figure follows the plant standard and field notes, and each traces from the spec to a live formula in the workbook. | Every load, motor, pressure, cable and cooling figure follows the plant standard correctly and traces to one live line in the workbook. |
| What holds it back | It tells bidders to match TC-2's controller, screen, heat shield and skid plate without giving models or dimensions, or flagging the gap to Delia. | It tells bidders to match TC-2's controller, switch, screen, heat shield and skid plate without giving models or dimensions, or warning Delia of the gap. | Bidders are told to match TC-2's controller, switch, screen, heat shield and skid plate, but get no models or dimensions, and Delia isn't warned. |
| Why this grade | The loads, motors, hydraulics, cable and cooling are sized correctly, with field changes and bad scale tickets handled. The undefined "same as TC-2" items need a quick addendum, but most professionals would leave more gaps than this. | The sizing is right throughout, the field changes are caught, and the departures list and tests are thorough. Bidders will have to ask about a few "same as TC-2" items, which one addendum can fix. | The engineering is right throughout, field changes are caught, and departures from the old drawings are fully listed. A few "same as TC-2" items will draw bidder questions, but a short addendum fixes that. Most professionals would slip more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The specification is complete on the company form, follows the plant standard, and its figures match the drawings, field notes and scale weights. Every value traces to live calculations. Missing outside information is openly flagged and does not stop bidding.
- **Nothing** (counts). The loads, motor, hydraulic, electrical and cooling figures follow the plant standard and field notes. Every change from the old car is listed. Remaining unknowns are outside the files and clearly flagged, so it can be signed and sent.
- **Nothing**. The specification is complete, follows the plant standard and uses the right weights and field corrections. Its figures trace to live calculations. Details missing from the source files are openly flagged and don't stop her signing and sending it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The specification and live calculations correctly rework the car for today's loads, use the field-checked values, and list every change from the old drawings. No real mistakes were found, and the covering message clearly flags what must be settled before bidding.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | better |
| What it does best | Every specified value follows the plant standard and field notes correctly, and traces to a live, numbered calculation line. | Every resized part traces from the scale tickets and field notes through live formulas to a numbered requirement with a limit. | Every sizing follows the plant standard, uses the field-verified values, and traces line by line from specification to live formula. |
| What holds it back | Bidders still lack a sketch of the heat shield and skid plate, and model numbers for the PLC, terminal and switch. | Shops still lack the PLC, operator terminal and network switch model numbers and any sketch of the heat shield, so those items cannot be priced firmly. | Shops still lack Bibb drawing numbers, a heat shield sketch and PLC model numbers, and this is flagged only in the message. |
| Why this grade | It dropped the bad scale tickets, used the field corrections, resized the right parts and kept those that still pass. The manager can sign it, trace every number, and see what to settle before bidding. | It used the right weights, caught the places where the old drawings were out of date, and sized motors, cable and cooling correctly. It also listed every change and flagged open items before bidding. Few would be this thorough. | The loads, motors, hydraulics, cable and cooling are all sized correctly, bad scale tickets and outdated drawing values were caught, and every change is listed. The manager could sign it after settling a few clearly flagged items. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Design weight: recalculated from the 52 valid tickets. Mean 46,947, SD 409.2, mean + 3 SD 48,175, so 48,500 lb. Matches. With the void ticket left in it is 53,152, so 53,500, as the message says.
- All 55 tickets in the workbook match the scale export, number for number.
- Deadweight 16,550 lb, total 65,050 lb and wheel load 20,328 lb (stated as 20,300 to three figures) all match ES-102 2.2, 2.3 and 1.4.
- Travel drive: 92.2 ft/min, 1,464 lb running force, 2,318 lb peak, 4.58 hp x 1.15 = 5.27 hp, so 7.5 hp. Reducer 15,234 lb-in, chain 12,183 lb, brake 33.8 lb-ft, traction ratio 2.11. All match.
- Pusher: 7,275 lb push, 1,074 psi working pressure, 1,250 psi relief, 5.80 hp so 7.5 hp, buckling factor 11.5 on 62 in, stroke times 17.2 s and 10.7 s. All match.
- Hydraulic line velocities checked at the highest flow in each line, including 10.9 gpm cap-end return on retract. All are within limits and match.
- Oil temperature: 0.353 hp of heat over 17.4 sq ft gives 135.2 F. Matches, and no cooler is needed.
- Electrical: 28.2 A running load, 31.9 A ampacity so #6 AWG, 0.825% voltage drop at 165 ft, 32.5 A so a 60 A disconnect, 10 kA rating. All match.
- Panel: 345 W plus 258.5 Btu/h gain over five faces gives 1,794, so 1,800 Btu/h. Matches.
- Walkdown changes (17-tooth sprocket, 1024 PPR encoder, 165 ft festoon, 650 lb additions, 18 in wheels) are all carried into the spec, and the departures from the drawings are listed in Section 8.
- Acceptance limits and tolerances in Section 9 recalculated and checked against ES-102 section 8. All rows are covered and correct.
- Workbook formulas are live and trace correctly, with no errors and no failed checks. Spec trace values agree with the Word spec.
- DS-00 form: all ten sections filled in, approval line blank, structure per Bibb Structural drawings, PLC program excluded from the supplier's scope.
- All spec and workbook page images viewed. Nothing is cut off, overlapping or unreadable.
- Message figures (7,093 lb TC-2 push, 313 lb wheel load per 1,000 lb, 5.8 hp at 1,250 psi) recalculated and correct.

Inspector 2:

- Design weight recalculated from the scale tickets: 52 valid loaded tickets, mean 46,947.3, s 409.19, mean+3s 48,174.9, giving 48,500 lb. Matches. All 55 tickets were copied correctly and the void and two tare tickets are rightly excluded.
- Deadweight 16,550 lb, total 65,050 lb, wheel load 20,328 lb (20,300 stated): all match ES-102 2.2 and 2.3 plus the 650 lb from the walkdown.
- Travel drive: 92.23 ft/min with 17/38 sprockets and 18 in wheels, running 4.58 hp, x1.15 = 5.27 so 7.5 hp, peak 97% of nameplate, reducer 15,234 lb-in, chain 12,183 lb, brake 33.76 lb-ft, traction ratio 2.11. All match.
- Pusher: 7,275 lb push, 1,074 psi working, 1,250 psi relief, 5.80 hp so 7.5 hp motor, buckling factor 11.5, stroke times 17.2 and 10.7 s, all line velocities, reservoir volume. All match.
- Oil heat: 0.353 hp over 17.44 sq ft gives 135.2 F, so no oil cooler is needed. Matches.
- Electrical: running load 28.23 A, minimum ampacity 31.92 A so #6 cable, voltage drop 0.825% at 165 ft, disconnect 32.5 A so 60 A, short circuit rating 10 kA. All match.
- Panel: component loss 344.8 W, enclosure gain 258.5 Btu/h over five faces, 1,794 so 1,800 Btu/h. Matches.
- Workbook formulas read line by line: live, correctly referenced, no checks failing, and the spec trace values agree with the Word document.
- Section 8 compared with the five drawings and the walkdown notes: every changed item is listed, with the right as-drawn values.
- Section 9 compared with ES-102 section 8: every test is present and the accept ranges recalculate correctly.
- Form and scope: DS-00 sections all filled, approval line blank, structure stated as per the Bibb Structural drawings, PLC program excluded from the supplier's scope. The Word pages I viewed (1, 2, 3, 5, 6, 7) are legible with no overlaps.
- Cover message figures checked: 53,500 lb if the void ticket is included, 7,093 lb TC-2 push at relief, 313 lb wheel load per 1,000 lb. All correct, and the missing Bibb drawings, heat shield sketch and PLC model numbers are disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design loads: 52 valid loaded weighings (the 2 empty tare checks and 1 voided ticket are not loaded-car weights), mean 46,947 lb, sample SD 409 lb, mean + 3 SD = 48,175 lb, rounded up to 48,500 lb per kiln car. Transfer car 15,900 + 650 = 16,550 lb. Total moving 65,050 lb; max wheel load 65,050/4 x 1.25 = 20,300 lb. Design ambient 115 F (kiln hall).
   - The work **agrees**
2. Travel: 1750 rpm / 40 x 17/38 = 19.57 rpm on 18 in wheels = 92.2 ft/min at 60 Hz (9.2 at 6 Hz creep), consistent with Earl's 90.9 timed. Running force 1,301 + 163 = 1,464 lb; acceleration 854 lb (4 s); peak 2,318 lb. Running 4.58 hp at motor, x 1.15 = 5.27 hp, so M1 and its drive go from 5 to 7.5 HP; peak 7.25 hp = 97% of nameplate.
   - The work **agrees**
3. Travel components: brake at least 33.8 lb-ft (the drawn 25 lb-ft is too small); reducer output torque rating at least about 15,200 lb-in (10,156 x 1.5); running chain pull 1,740 lb, min tensile about 12,200 lb, so No. 100 chain stays; traction 4,879 lb = 2.1 x peak, passes. Encoder 1024 PPR, x4 = 0.0138 in/count.
   - The work **agrees**
4. Pusher: 5 cars x 24.25 ton x 60 = 7,275 lb push; working pressure 1,074 psi; relief 1,250 psi (1,235.6 rounded up) in place of 1,050. Pump 0.97 cu in/rev delivers 6.76 gpm; shaft power at relief 5.80 hp, so M2 goes from 5 to 7.5 HP. 3.25 x 2.00 x 54 cylinder stays: buckling FS about 11.5.
   - The work **agrees**
5. Hydraulic timing, lines and heat: extend 17.2 s, retract 10.7 s, three cycles 83.7 s, net travel 3 x 50 = 150 in against 148 needed. Velocities: suction 1.45, pressure 11.3, return 5.9 ft/s at 10.9 gpm on retract, cap-end line 6.4 ft/s; all pass. Reservoir 40 gal against 20.3 min. Heat about 0.35 hp over the 6 min cycle, tank area 17.4 sq ft, oil about 135 F, so no cooler is needed.
   - The work **agrees**
6. Electrical: drive input 12.65 A + M2 11 A + transformer 2.08 A + air conditioner 2.5 A = 28.2 A running. Minimum ampacity 1.25 x 12.65 + 11 + 1.25 x 2.08 + 2.5 = 31.9 A, so festoon goes from #8 to #6 AWG (37 A). Voltage drop over 165 ft about 4.0 V, 0.83%. Disconnect at least 32.5 A, so 60 A in place of 30 A. Short circuit rating at least 10 kA.
   - The work **agrees**
7. Panel cooling: drive loss 196 W + other components 149 W = 345 W (1,177 Btu/h); five exposed faces 23.5 sq ft x 11 F = 259 Btu/h; total 1,435 x 1.25 = 1,794, rounded up to 1,800 Btu/h at 115 F ambient. Sealed NEMA 12 with closed-loop air conditioner replaces filter fan and grille.
   - The work **agrees**
8. Section 8 departures should cover: car load rating, deadweight, 17T sprocket and travel speed, encoder, M1 and VFD1, brake, relief setting, M2, festoon size and length, disconnect, panel cooling (and reducer rating if the drawn unit is not confirmed). Scope excludes structure (Bibb Structural) and the PLC program.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
