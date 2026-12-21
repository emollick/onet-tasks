# Write design criteria for a medical rack

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › everyday assignment for O\*NET task 20726

> **O\*NET task:** Develop design criteria for aeronautical or aerospace products or systems, including testing methods, production costs, quality standards, environmental standards, or completion dates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set the structural loads, safety factors, weight limits, material and environmental standards, and test loads for a new helicopter medical equipment rack before detail design starts. |
|:---|:---|
| Employer (invented) | Rubidoux Aeromedical, Inc., Riverside, CA |
| To hand over | Design criteria document (Word) and loads workbook (Excel) |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **85 minutes**, so 94.9% of a person's time is saved (three judges: nothing, nothing, 60 minutes; three more on the confirmed mistakes: 70 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Marshall <kathryn.marshall@rubidouxaeromedical.com>  
> **To:** Alejandra Patel <alejandra.patel@rubidouxaeromedical.com>  
> **Cc:** Caleb Stewart, Leticia Dunn  
> **Date:** Monday, June 8, 2026, 8:20 AM  
> **Subject:** Design criteria for the 4710 rack
>
> Good morning Alejandra,
>
> I hope you got some rest after the 4650 push. That one went out beautifully, and the crews are already saying nice things about it.
>
> The next one is the 4710 medical equipment rack for San Gorgonio Air Rescue's AW139s. Caleb starts detail design next Monday, the 15th, and he needs the structural design criteria in hand before then. Would you please write it?
>
> I need the two usual pieces, per EP-210:
>
> - **DC-4710-01 Rev A**, the criteria document, in Word
> - **DC-4710-01L**, the loads workbook behind it, in Excel
>
> Please cover all three mission configurations. Caleb will design every device mount and the floor feet straight from your tables, so give him a load for each item in each direction. He has also asked how heavy the rack structure can get before the floor becomes a problem. Please answer that in the document.
>
> Earl will build his static test plan from the same document, so the test loads need to be in there by direction. Tell him, too, whether his 5,000 lb actuators will do the job.
>
> Everything you need is attached: the customer requirement, Evelyn's equipment list, Caleb's layout and his note from Friday, the floor ICD, Leticia's regulation extracts and EP-210. Evelyn's weights are current, and the layout is good enough to work from.
>
> If I could have both files by end of day Thursday, Leticia can check them Friday morning and I'll sign in the afternoon. The document then goes to Miguel Haddad at San Gorgonio for information, so please write it with him in mind as a reader too.
>
> Thank you so much. I'm really glad this one is with you.
>
> Kathryn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [14CFR29\_Extracts\_Cabin\_Installations.pdf](inputs/14CFR29_Extracts_Cabin_Installations.pdf) · PDF, 7 KB
- [4710-LAY-01\_RevB.pdf](inputs/4710-LAY-01_RevB.pdf) · PDF, 47 KB
- [4710\_Equipment\_List\_RevC.xlsx](inputs/4710_Equipment_List_RevC.xlsx) · Excel workbook, 9 KB
- [EP-210\_RevF\_Structural\_Design\_Criteria.docx](inputs/EP-210_RevF_Structural_Design_Criteria.docx) · Word document, 40 KB
- [ICD-2200-04\_RevC\_LH\_Aft\_Hardpoints.pdf](inputs/ICD-2200-04_RevC_LH_Aft_Hardpoints.pdf) · PDF, 6 KB
- [SGAR-ER-026\_RevB\_Rack\_Requirements.pdf](inputs/SGAR-ER-026_RevB_Rack_Requirements.pdf) · PDF, 6 KB
- [Stewart\_4710\_status\_2026-06-05.eml](inputs/Stewart_4710_status_2026-06-05.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DC-4710-01\_RevA\_Structural\_Design\_Criteria.docx](output/DC-4710-01_RevA_Structural_Design_Criteria.docx) · Word document, 240 KB
- [DC-4710-01L\_RevA\_Loads\_Workbook.xlsx](output/DC-4710-01L_RevA_Loads_Workbook.xlsx) · Excel workbook, 257 KB

DC-4710-01\_RevA\_Structural\_Design\_Criteria.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DC-4710-01_RevA_Structural_Design_Criteria.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DC-4710-01_RevA_Structural_Design_Criteria.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn,
>
> DC-4710-01 Rev A (Word, 13 pages) and the loads workbook DC-4710-01L are ready for Leticia's check on Friday.
>
> **Decide before you sign:** the rack cannot meet EP-210's vibration frequency rule on this floor. The rule requires 28.9 Hz. Even a perfectly rigid rack would reach only 28.7 Hz with the balloon pump, and a real frame will be lower. Section 9.1 sends this to Structures, so I have left it open and set out the options in section 11.1. Until Leticia decides, the document tells Caleb to size the frame for strength and deflection, and not to add metal for stiffness. Miguel will see this open item.
>
> **Main results**
>
> | | Adult | Balloon pump | Neonatal |
> |---|---|---|---|
> | Design weight, lb | 183 | 219 | 204 |
> | Highest floor hardpoint use (our limit is 0.90) | 0.754 | 0.875 | 0.833 |
>
> - **Rack weight limit:** 225 lb installed. This is 5 lb below San Gorgonio's 230 lb, because the floor runs out first. Miguel should hear this from us before he reads it.
> - **Structure weight for Caleb:** his estimate can go from 46 lb to 51.9 lb, or 59.7 lb once weighed. The limit drops if the structure's center of gravity rises.
> - **Actuators for Earl:**
>   - **Down:** one is not enough. The floor fitting test needs 5,825 lb.
>   - **Forward:** 4,660 lb is within one actuator, but with almost no room. I recommend two for both directions.
>   - **Other directions:** one is enough.
>
> **Other points to follow up**
> - **Balloon pump weight:** it is still a data sheet figure until San Gorgonio releases a unit in July. Rerun the workbook when it is weighed.
> - **Latch clearance:** the layout's lowest shelf is 3.0 in above the floor, but the inboard floor latches need 4.0 in clear. Caleb should settle this first.
> - **Fatigue:** EP-210 gives no fatigue loads for the 10-year life. I set 9,000 flight hours and 4,000 mission changes, reading San Gorgonio's figures as per year. The load spectrum is open with Leticia.
>
> I assumed the rack-side mounting parts are included in the 46 lb, and Evelyn should confirm that. All assumptions and open items, with owners, are in section 17. Signature and date blocks are blank. Under EP-210, only the document goes to Miguel, not the workbook.
>
> Files are in output/:
> - DC-4710-01_RevA_Structural_Design_Criteria.docx
> - DC-4710-01L_RevA_Loads_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 85 minutes | 2 | 1 |
| Without it | 65 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The loads, test forces and weight answers are sound and complete, and the vibration problem is raised honestly. But the feet, which have no backup, could be designed slightly weak, and the workbook misleads once the rack is weighed.
  - Raise the design loads for the rack's feet to cover every weight and balance the document allows, about 2,034 lb pull and 1,689 lb push, in document and workbook. (25 minutes)
  - Correct the workbook so entering a scale weight for the rack structure adds no growth allowance, shows the right weight left and triggers no false warnings. (20 minutes)
- **65 minutes** (counts). The loads, limits and test answers are sound and complete. But the designer sizes safety-critical feet straight from a table that falls slightly short of the document's own limits, and the workbook misreports once the rack is weighed.
  - Raise the design loads for the rack's feet to cover every weight and balance point the document allows, in both the document and the workbook. (35 minutes)
  - Correct the workbook so a scale weight for the rack structure gets no growth allowance, then test that its checks and remaining-weight figure come out right. (30 minutes)
- **70 minutes**. The loads, test answers and main weight limits are sound. But the floor feet are sized directly from a table that does not cover everything the document permits, and the workbook misleads once the rack is weighed.
  - Raise the foot design loads to cover every weight and balance point the document allows, or tighten those limits to match, in both the document and the workbook. (40 minutes)
  - Correct the workbook so a weighed rack structure gets no 15% growth, the false check failures disappear and the remaining weight shown is right; then retest it. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The designer is told to size the rack's feet for 1,892 lb of pull and 1,621 lb of push. The weight and balance limits in the same document allow up to 2,034 lb and 1,689 lb, so feet could be about 7% under strength. *(reasoning or advice)*
2. Entering a scale weight for the rack structure, as the workbook instructs, makes three checks fail falsely and shows the wrong weight left. The limit scan still adds 15% growth to a weighed structure; it should add none. *(does not work)*

Slips that would do no harm:

1. The structure weight limits quoted for a higher centre of gravity (49.3 lb and 45.8 lb) slightly break the document's own height table, for example 22.67 in against 22.65 in allowed. They should be a touch lower. *(fact or figure)*

The verdict: The weights, loads, test forces and floor limits are correct, and it rightly warns that the vibration rule cannot be met. But the foot design loads do not cover every rack it permits, and the workbook gives false failures once the structure is weighed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gives correct loads for every mount and foot, and discovers that the vibration rule cannot be met on this floor before design starts. | It answers every question with checkable numbers and catches that the company's vibration rule cannot be met on this floor, sending that to Structures. | It answers every question with checked numbers and spots that the vibration rule cannot be met on this floor, even with a perfectly rigid rack. |
| What holds it back | Foot design loads do not cover the full weight and balance range the document permits, and the workbook misbehaves once the structure is weighed. | Foot design loads cover today's three configurations but not the full weight and height envelope, and the workbook misbehaves once the structure is weighed. | Foot design loads do not cover the full weight and balance range the document allows, and the workbook misbehaves once a weighed structure is entered. |
| Why this grade | It answers every question asked, with correct main loads, clear weight limits and a frank actuator answer. It also catches a vibration problem many would miss. The foot-load gap affects only layouts far from the three planned ones. | The loads for all three real missions, the weight limit and the actuator answer are right and easy to find. It also spots a vibration problem many would miss. The two errors affect later cases and are quickly fixed. | Loads for all three real configurations are right, and the designer, test lab and customer get clear answers. The foot-load gap affects only hypothetical loadings, and the workbook fault appears later. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Loads, limits and test figures are sound and complete for all three missions, and open issues are flagged. The foot-load gap is under about 2% for realistic racks; the workbook quirk only gives a cautious false alarm later.
- **Nothing** (the middle answer). Loads, weight limits and test forces are sound for all three real missions, with room for growth. The confirmed faults affect only unusually tall, light racks or a later re-weighing, where the workbook errs on the safe side.
- **60 minutes**. The loads, weight limits, test forces and open vibration problem are sound and clearly set out. But the designer sizes safety-critical feet straight from a table that misses some permitted racks, and the workbook misreports once the structure is weighed.
  - Raise the floor-foot design loads in the document and workbook to cover every weight and height the document allows, up to about 2,034 lb pull instead of 1,892 lb. (35 minutes)
  - Correct the workbook's structure-limit sheet so that marking the rack structure as weighed removes the 15% allowance and compares it with the right limit. (25 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Recalculate the foot loads across every permitted weight and balance-point height, then put the worst cases in the workbook, the foot load table and its sizing instruction. (50 minutes)
  - Make the structure-limit sheet use the growth allowance for how the structure's weight is known, correct its labels, then test it with a weighed 55 lb structure. (20 minutes)
- **85 minutes** (counts)
  - Recalculate the foot loads for the worst rack the weight and balance limits allow, then correct the workbook's foot table and the document's matching table and sizing instructions. (60 minutes)
  - Make the structure-limit sheet use the rack structure's actual weight allowance instead of a fixed 15%, correct labels that say "estimate", and retest with a weighed 55 lb structure. (25 minutes)
- **85 minutes**
  - Recalculate the foot loads as the worst case across every weight and balance position the limits allow, then update the workbook's foot table, document Table 8-4 and its sizing instructions. (60 minutes)
  - Make the structure-limit sheet use the growth that matches how the structure's weight is known, correct its labels and displayed limit, then test with a weighed 55 lb structure. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The document tells the designer to size the rack's feet to loads worked out at one center of gravity. Lighter, taller racks that its own limits allow load a foot up to about 7% more (2,034 lb against 1,892 lb), so feet could be undersized. *(reasoning or advice)*
2. The workbook says to mark an item as weighed once it has been on the scale. Doing that for the rack structure still adds 15% and uses the wrong limit, so an acceptable 55 lb structure shows as 3.1 lb over and three checks fail. *(does not work)*

Slips that would do no harm:

1. The reduced structure weights given for a higher center of gravity (49.3 lb and 45.8 lb) put the rack slightly above the document's own height limits. At 49.3 lb it is 22.67 in against 22.65 in allowed, though the floor strength limit is still met. *(fact or figure)*

The verdict: The weights, item loads, floor loads and test loads are correct, and it rightly flags that the vibration rule cannot be met. But the foot design loads miss some racks its limits allow, and the workbook gives false failures once the structure is weighed.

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
| What it does best | It gets every item, foot and test load right, and shows that the in-house vibration rule cannot be met on this floor. | It gives the designer and test lab correct loads by direction, and shows early that the vibration rule cannot be met on this floor. | It finds that the rack cannot meet the vibration rule on this floor, and sends that to Structures with options before metal is wasted. |
| What holds it back | Foot design loads do not cover the lighter, taller racks its own limits allow, and the workbook mishandles a weighed rack structure. | Foot design loads do not cover every weight and height its own limits allow, and the workbook mishandles a weighed rack structure. | Foot design loads are fixed at one center of gravity, so a lighter, taller rack within the stated limits could load a foot about 7% more. |
| Why this grade | The designer, test lab and customer all get correct, usable answers, including a serious vibration problem many would miss. The two real mistakes do not affect the three planned configurations and are quick to fix at Friday's check. | Every question asked gets a clear, usable answer, and the main loads for all three planned setups are right. It also catches problems many engineers would miss. The two real mistakes affect later changes and are easily fixed. | It answers every question with correct loads for all three real setups and a live workbook, and flags a serious vibration conflict. The foot-load gap and weighed-structure fault need fixing but affect later or unusual cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 18 grown weights, the three configuration totals and the CGs from Equipment List Rev C: 183 / 219 / 204 lb and all CGs match.
- Recomputed the attachment loads for items 02 to 18 in all six directions, plus the no-fitting-factor loads: all match to the pound, and the 1.15 / 1.33 factors are assigned correctly.
- Recomputed all 72 hardpoint loads by the ICD-2200-04 section 4 method: all match; peak utilization is 0.754 / 0.875 / 0.833.
- Recomputed the CG height limits, the 225 lb not-to-exceed weight and the 51.9 / 59.7 lb structure limits: confirmed at structure CG Z = 20.5 in.
- Checked the structure limits quoted for a raised structure CG against the document's own Table 9-1: the 22.5 in and 24.5 in points fall just outside it.
- Compared the Table 8-4 foot loads with the corners of the permitted weight and CG box: the box gives slightly higher loads.
- Built an independent six-degree-of-freedom rigid-rack frequency model: 30.01 / 28.69 / 28.82 Hz against 28.93 Hz required, so the open finding is right.
- Recomputed the static test loads, actuator conclusions, hand-load utilization (0.32) and floor-spring deflections (0.09 / 0.16 in): all match.
- Recalculated the whole workbook: no difference from the stored values and no formula errors.
- Reran the workbook with changed inputs: balloon pump reweighed works; structure changed to basis W breaks the StructureLimit sheet and three checks.
- Compared regulation, EP-210, ICD and SGAR quotations, and the flammability and DO-160 categories, with inputs/: no errors found.
- Viewed document pages 1 to 12 and a sample of the workbook page images: legible, no overlaps that hide content.

Inspector 2:

- Rebuilt weights, growth, design totals and CGs for A, B and C from Equipment List Rev C: 183 / 219 / 204 lb and all CGs match
- Recalculated all hardpoint loads by the ICD-2200-04 section 4 method: Tables 8-1 to 8-3 and utilizations 0.754 / 0.875 / 0.833 match
- Checked item attachment loads, fitting factors and shared mounts (Tables 7-1 to 7-3): match
- Recalculated the not-to-exceed weight, the Table 9-1 CG heights, and the structure limits 51.9 / 59.7 / 49.3 / 45.8 / 53.9 lb: match
- Solved the rigid rack on floor springs in six degrees of freedom: 30.01 / 28.69 / 28.82 Hz against the 28.93 Hz required, so the open frequency finding is right
- Checked static test loads, +5% values, the actuator answer, hand loads and floor-spring deflections: match
- Compared load factors, flammability rules, DO-160G categories and customer requirements with inputs/: match
- Reran the workbook in LibreOffice with the balloon pump weighed: works, gives 53.9 lb and no failed checks
- Reran the workbook with the rack structure changed to a weighed value, as the Cover instructs: three checks fail and the room-left figure is wrong
- Compared the foot design loads in Table 8-4 with the structure weight and CG trades allowed in sections 9.1 and 9.2: not fully covered
- Looked at all document pages, Figure 3-1 and most workbook pages: readable and consistent with the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design weight and CG (X, Y, Z in): A 183 lb at 17.6, 8.7, 23.3; B 219 lb at 16.5, 8.9, 22.2; C 204 lb at 17.0, 8.8, 22.9. From Equipment List Rev C with growth W/P 0%, V 5%, E 15%, item by item, kg converted; unrounded totals 182.5, 218.1, 203.4 lb. All are under the customer's 230 lb.
   - The work **agrees**
2. Ultimate emergency landing factors, 29.561(b)(3): forward 16, aft 1.5, sideward 8 both ways, up 4, down 20 g, with no extra 1.5 factor. Flight limit 3.5 g down, 1.0 g up, 1.0 g fore/aft/side; x1.5 gives 5.25 down and 1.5 in the others. Emergency landing governs or equals every direction. The 12/6/12 g set in 29.561(c) does not apply.
   - The work **agrees**
3. Attachment factor is 1.33 on everything released in service, including the floor feet, and 1.15 on items 02, 03 and 16; never multiplied together. Item load = grown weight x g x factor. Example: balloon pump (48.8 lb) about 1,039 lb forward, 519 side, 260 up, 1,299 down, 97 aft; inverter (11.4 lb) about 211 lb forward and 263 down.
   - The work **agrees**
4. Critical hardpoint case is config B forward 16 g at the aft inboard foot F4/H4: tension about 1,846 lb, shear about 1,177 lb (1.33 included), utilization 0.875, inside the 0.90 limit. Forward utilization for A is about 0.75 and for C about 0.83. Config B sideward is about 0.76 and down about 1,583 lb compression per foot (0.38 of 4,200 lb).
   - The work **agrees**
5. Weight at 0.90 utilization depends on CG height: about 225 lb at config B's CG (Z 22.2), 220 lb at C's (Z 22.9), 218 lb at A's (Z 23.3); with plan CG near centre roughly 240 lb at Z 20, 226 at Z 22, 213 at Z 24, 201 at Z 26. The floor therefore governs below the customer's 230 lb at the present CG heights. Any stated weight and CG box is acceptable if its worst corner is at or under 0.90.
   - The work **agrees**
6. Rack structure allowance: config B governs. With other items at grown weight and the structure CG where it is, structure may reach about 60 lb total, equal to an estimate of about 52 lb before 15% growth, against 46 lb now (52.9 lb with growth). So roughly 6 to 7 lb is left.
   - The work **agrees**
7. Static test loads, config B, rack body / floor fittings (x1.33): forward 3,504 / 4,660 lb; aft 329 / 437; each side 1,752 / 2,330; up 876 / 1,165; down 4,380 / 5,825. Apply at the config B CG, hold at least 3 s. The 5,000 lb actuators cover everything except the downward fitting case at 5,825 lb (6,116 lb at +5%), which needs a second actuator, a larger one, or another agreed method.
   - The work **agrees**
8. First natural frequency at least 28.9 Hz: 5 blades x 296 rpm x 1.02 / 60 = 25.2 Hz, plus 15%. Flammability: honeycomb panels, shelves and doors 60 s vertical (6 in, 15 s, 3 s drip); nylon pouch and foam liners 12 s vertical (8 in, 15 s, 5 s); silicone trim 2.5 in/min horizontal; wire 60-degree test.
   - The work **differs, and the work is right**: Only silicone trim differs; the rule names edge covering, so the stricter 12-second vertical test is sound.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [20726-everyday](../../../../grader-tests/20726-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
