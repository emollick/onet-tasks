# Recommend materials for a freezer-rated fork vehicle

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › everyday assignment for O\*NET task 9010

> **O\*NET task:** Review new product plans, and make recommendations for material selection, based on design objectives such as strength, weight, heat resistance, electrical conductivity, and cost.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the plan for a driverless freezer fork truck and recommend a material, with drawing callouts and supporting calculations, for each of six parts. |
|:---|:---|
| Employer (invented) | Burlingame Handling Systems, Grand Rapids, MI |
| To hand over | Word recommendation memo and Excel selection workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **GF-45F plan review: notes and action item**  
> Thursday, October 15, 2026  
> There: Bonnie Torres, Bryan Hunt, Diana Snyder, Harold Woods, Alan Murray, Ronald Drummond, Vikram Wheeler  
> To: Miguel Lawrence, Materials Engineering
>
> Hi Miguel,
>
> We missed you today and hope the lab move went well. The plan is in good shape and everyone is excited about this one.
>
> - Ronald has two customers waiting for a freezer truck. Pilot build stays at January 25.
> - Bryan and Diana walked through the plan (PP-2614 Rev B). Requirements for the six open parts are agreed.
> - The materials on the preliminary BOM for those six are mostly GF-45 carryovers, so treat them as placeholders.
> - Diana would love to keep the bus bar in aluminum. If it can't be, tell her why and she'll be fine with it.
> - Harold has quotes in for nearly everything in Beatriz's data table.
>
> **Action item, Miguel, by Friday, October 23:** review the plan and recommend the material for each of the six parts.
>
> Please send:
>
> 1. A materials recommendation memo to Vikram (Word, about three to five pages). For each part, give the material, the thickness where it's open, and a callout Bryan and Diana can put straight on the drawing. Say why it wins, what came second and what knocked out the placeholder. Include the six-part weight and material cost against the plan targets, and anything we need to order or settle early to make the pilot build.
> 2. The selection workbook behind it (Excel), with the candidates you compared for each part and the calculations, so Bryan can check them.
>
> Vikram will sign from the memo, and the callouts go on the drawings at design freeze on October 29.
>
> Everything we used today is attached: the plan, Bryan's sketches and BOM, the data table, Harold's prices, and Alan's notes from the freezer trial last winter.
>
> Thank you so much for this. It's a lot of small decisions in one go, and we're glad they're yours.
>
> Bonnie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-27\_GF-45\_freezer\_trial\_notes.eml](inputs/2026-03-27_GF-45_freezer_trial_notes.eml) · email, 2 KB
- [GF-45F\_Material\_Prices\_2026-10-13.xlsx](inputs/GF-45F_Material_Prices_2026-10-13.xlsx) · Excel workbook, 9 KB
- [GF-45F\_Prelim\_BOM\_P3.xlsx](inputs/GF-45F_Prelim_BOM_P3.xlsx) · Excel workbook, 10 KB
- [MDT-07\_Materials\_Data\_Table\_Rev14.xlsx](inputs/MDT-07_Materials_Data_Table_Rev14.xlsx) · Excel workbook, 15 KB
- [PP-2614\_RevB\_GF-45F\_Product\_Plan.pdf](inputs/PP-2614_RevB_GF-45F_Product_Plan.pdf) · PDF, 11 KB
- [SK-2614\_Part\_Sketches\_RevA.pdf](inputs/SK-2614_Part_Sketches_RevA.pdf) · PDF, 57 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GF-45F\_Materials\_Recommendation\_Memo.docx](output/GF-45F_Materials_Recommendation_Memo.docx) · Word document, 43 KB
- [GF-45F\_Materials\_Selection\_Workbook.xlsx](output/GF-45F_Materials_Selection_Workbook.xlsx) · Excel workbook, 55 KB

GF-45F\_Materials\_Recommendation\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GF-45F_Materials_Recommendation_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GF-45F_Materials_Recommendation_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Bonnie,
>
> The materials memo (four pages, ready for Vikram to sign) and the selection workbook are done. All six placeholders have to change. The new set weighs 199.2 lb against the 205 lb target and costs \$473.59 against \$500 per vehicle.
>
> | Part | Material | Thickness, in |
> |---|---|---|
> | Outrigger leg side plate | A572 Gr 50 steel, impact tested at -20F | 1/2 |
> | Drive wheel tread | MDI/PTMEG polyether urethane, 85A | 0.75 (fixed) |
> | Bus bar | C11000 copper, tin plated | 1/4 |
> | Charge contact plate | C18200 chromium copper | 3/8 (fixed) |
> | Brake resistor board | G-7 glass/silicone | 1/4 (fixed) |
> | Cover set | Flame-retardant PC/ABS | 0.187 |
>
> **For Diana:** the bus bar can't be aluminum. Even filling the tray, the best aluminum drops 27.1 mV against the 26 mV limit, and the current 6101 drops 29.6 mV.
>
> **The leg plate order sets the pilot date.** It takes nine weeks, so ordering on November 2 brings it in on January 4, two weeks before pilot parts are due. Please have Harold place it as soon as Vikram signs. The chassis uses the same tested plate, so he and Bryan should check that it's covered too.
>
> Supplier minimums make the first buy about \$20,000, mostly leg plate and cover sheet that carry into 2027 production.
>
> Questions to settle:
> 1. **Diana, by the October 29 freeze:** is the resistor board strength check fine with the bolt holes ignored, as the sketch says? That gives a factor of 4.7 against the required 4.0, but about 3.8 through the holes. If she wants 4.0 there too, bonded mica works for about \$15 more per vehicle plus bushings, with a five-week lead.
> 2. **Bryan and Ronald, by November 2:** are black covers right? I took black from the BOM. A second color means another \$8,200 minimum order.
>
> I added three supplier limits that aren't in the plan: tread hardness tolerance, contact plate hardness as supplied, and board strength at 400F. Harold should have the suppliers confirm them when he orders. I dated the memo October 23, its due date.
>
> Files are in output/:
> - GF-45F_Materials_Recommendation_Memo.docx
> - GF-45F_Materials_Selection_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 28 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six material choices are right, meet the plan and come in under the weight and cost targets. The drawing notes and order dates are usable. The gaps are small and would not change what gets approved or ordered.
- **Nothing** (the middle answer). All six material choices are right, meet the plan, and agree with the supplied data and prices. The drawing notes are usable and the urgent steel order is flagged. The remaining gaps wouldn't change what anyone approves or orders.
- **Nothing**. All six material choices are right and the sums check out against the plan. The notes can go on the drawings, and the urgent steel order is flagged. The remaining gaps are small and would not change any decision.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Add the plan's minimum load, friction, cold-stiffening and water-resistance limits to the tread drawing note, say how each is tested, and match the closing notes on supplier minimums. (12 minutes)
  - Add an item to the memo's settle-early list: cutting, welding and painting must fit between January 4 and 18, with named people to confirm durations by November 2. (6 minutes)
  - State in the memo's backup steel item that using it raises the six parts to about \$565, roughly \$65 over the \$500 limit, so Vikram would have to accept that. (4 minutes)
- **28 minutes** (counts)
  - Add to the tread drawing note: load rating at least 743 lb/in, stiffening at -30F or lower, wet-frost friction at least 0.45 and water-resistance rating A, citing the data table's test methods. (15 minutes)
  - Add to the memo's settle-early list that cutting, welding and painting the leg plates must fit between January 4 and 18, with Bryan and Harold to confirm durations by November 2. (8 minutes)
  - State beside the backup steel's \$92 that it raises the six parts to about \$565, \$65 over the \$500 limit, so Vikram would have to accept the overrun. (5 minutes)
- **32 minutes**
  - Add to the tread drawing note the minimum load rating (743 lb/in), wet-frost friction (0.45), stiffening at -30F or lower and water-resistance rating A, each with its test basis and supplier certification. (15 minutes)
  - Add a settle-early item to the memo: Bryan and Harold must confirm cutting, welding and painting times fit between January 4 and 18, and qualify the opening statement to match. (10 minutes)
  - State in the memo's backup-steel item that it raises the six parts to about \$565, \$65 over the \$500 limit, so Vikram must accept the overrun; add the total to the workbook. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says its drawing notes hold suppliers to minimum values, but the drive tread note gives only chemistry, hardness and size. It should also require the plan's load, wet-frost friction, cold stiffening and water-resistance limits. *(missing)*
2. The memo says the leg plate arrives two weeks before pilot parts are due, but not that cutting, welding and painting must fit in that gap with no known durations. Only the workbook warns of this; the memo should list it to settle early. *(missing)*
3. The backup steel for the leg plate is described as adding \$92 a vehicle. The memo does not say this lifts the six parts to about \$565, some \$65 over the plan's \$500 limit. *(missing)*

Slips that would do no harm:

1. The workbook says all inputs sit on one sheet and that changing any of them updates everything. Changing the contact plate thickness leaves its weight and cost unchanged, and the fatigue limits are typed in elsewhere. Current results are still correct. *(does not work)*

The verdict: All six material choices, the thicknesses, and the weight and cost totals are right and well supported. Before signing, the drive tread drawing note needs its performance limits, and the memo should admit the tight fabrication window and the backup steel's cost overrun.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All six material choices are correct, proven against every plan requirement, and backed by a checkable workbook and a dated ordering plan. | All six material choices are correct, backed by checkable calculations, and tied to order dates, supplier minimums and the trial failures. | All six materials are correct, backed by checkable calculations, with drawing-ready notes and a clear warning about the nine-week leg plate order. |
| What holds it back | The drive tread drawing note leaves out the load, friction, cold and water-resistance limits that the memo says its notes impose. | The drive tread drawing note omits the performance limits, and the memo underplays how tight leg plate fabrication time is after the steel arrives. | The tread drawing note omits required performance limits, and the memo does not say the backup leg steel would break the \$500 cost target. |
| Why this grade | Every material pick is right, both targets are met, and the order that controls the pilot date is flagged up front. The tread note and backup-steel cost need small additions, but the director could sign from this. | Every part choice, weight and cost checks out, and the director could sign from it. It also spots risks many would miss, such as shared chassis plate. The gaps are short additions, not wrong answers. | Every material choice is right, and both weight and cost targets are met. The director could sign from the memo. The gaps are a thin tread note, an unstated backup cost overrun and unflagged fabrication time, all quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six choices meet the plan, the sums check out, and the drawing notes are usable. The tread note omits performance limits, but it fixes the exact compound and hardness quoted, so the right tread still gets ordered.
- **Nothing** (the middle answer). All six choices, weights, costs and order dates check out against the plan. The tread note is brief, but it fixes the exact compound and hardness the supplier quoted, so the right tread gets ordered.
- **Nothing**. The material choices, weights, costs and order dates match the plan and quotes. The tread note names the one compound that passed, with its hardness and size, so the quoted supplier would make the right part.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add the plan's four limits to the memo's tread drawing note: 743 lb per inch load, stiffening at -30F or lower, wet-frost friction 0.45 minimum, water-resistance rating A, with test conditions.
- **15 minutes** (counts). Add to the memo's tread drawing note: carries at least 743 lb per inch of width, stiffens only at -30F or colder, wet-frost friction at least 0.45, water-resistance rating A, with test conditions.
- **15 minutes**. Add the plan's four limits to the memo's tread drawing note: 743 lb per inch load, stiffening at -30F or lower, 0.45 wet-frost friction, water-resistance rating A, with supplier certification.

### Confirmed mistakes

Mistakes that matter:

1. The drive tread drawing note gives only chemistry, hardness and size, though the memo says its notes ask suppliers for minimums. It should state the plan's load, cold, wet-grip and water-resistance limits; a tread could match the drawing and still fail them. *(missing)*

The verdict: All six material choices, the thicknesses, the weight and cost totals and the order dates check out, and the reasons are clear. The one real gap is the drive tread drawing note, which leaves out the performance limits the supplier must meet.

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
| What it does best | Picks the right material for all six parts with checkable numbers, and flags the nine-week leg plate order that sets the pilot date. | All six choices are right, backed by calculations that check out, with the nine-week leg plate order flagged as what sets the pilot date. | All six material choices are correct and checkable, and it flags the nine-week leg plate order that decides the pilot date. |
| What holds it back | The drive tread drawing note omits the load, cold, wet-grip and water-resistance limits, so a poor tread could still match the drawing. | The drive tread drawing note leaves out the load, cold, wet-grip and water-resistance limits, so a tread could match the drawing and still fail. | The drive tread drawing note omits the load, cold, wet-grip and water-resistance limits, so a poor compound could still match the drawing. |
| Why this grade | Every choice meets the plan, the totals are right, and ordering risks and open questions are spelled out for named people. One drawing note needs a few added limits, a quick fix before the freeze. | Every material choice is sound and the weight, cost and strength figures I rechecked hold up. It catches ordering and bolt-hole issues many would miss. One drawing note needs a few added lines before release. | Every part gets the right material, with sound sums, clear reasons and weight and cost under target. It catches order timing and a bolt-hole strength concern many would miss. One drawing note needs a few added lines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Leg plate reworked by hand: strength needs 0.386 in, fatigue 0.459 in, stiffness 0.469 in. At 1/2 in: 12.85 ksi, 0.0309 in, factor 2.59. A572 with CVN is the cheapest steel that passes. Matches.
- Tread: 743 lb/in needed, and T-04 is the only compound passing all four limits. 5.84 lb and \$57.26. Matches.
- Bus bar at 70C: C11000 1/4 in drops 24.7 mV, 1350 drops 27.1 mV and 6101 drops 29.6 mV at full tray size. 6 mm bar drops 26.1 mV. Cost with tin is \$55.31. Matches.
- Contact plate: C18200 is the cheapest alloy with at least 75% IACS and at least 65 HRB after soak. C15000 misses at 59 HRB. \$47.67. Matches.
- Resistor board: 55 lb per board, 2.64 ksi, G-7 factor 4.73 gross and 3.76 through the holes, mica 5.1 through the holes. G-7 is cheapest after the weight credit. Matches.
- Cover: PC/ABS 0.187 in has 1.156 times the stiffness of the GF-45 cover, 0.156 in has 0.67 times. It is the only sheet that passes everything. 39.36 lb and \$161.39. Matches.
- Totals 199.24 lb and \$473.59, BOM total 5,493.12 lb and new vehicle weight 5,464.8 lb all confirmed.
- Compared the key MDT-07 properties and all price entries in the workbook with the source files: no transcription errors. Substituted entries such as 6061 at 15 ksi near welds and 'Soft (&lt;10)' entered as 10 are explained in its notes. No error cells.
- Lead times, arrival dates, minimum buys (about \$19,985), vehicles covered and the A514 fallback date and cost all recalculated and correct.
- Memo page images checked: four pages, all six parts covered, callouts readable, nothing clipped or overlapping.
- Compared each drawing callout with the plan requirements and with the memo's statement about what the callouts ask for: the tread callout falls short.

Inspector 2:

- Leg plate: recalculated strength 0.386 in, fatigue 0.459 in and stiffness 0.469 in, so 1/2 in stock. Only A572+S5, A656 and A514 meet ES-114 and the 5/8 in limit; A572+S5 is cheapest. Agrees.
- Tread: 743 lb/in needed. Only T-04 passes load, cold, friction and hydrolysis. Weight 5.84 lb and cost \$57.26 agree.
- Bus bar at 70C: C11000 1/4 in drops 24.69 mV, 1350 at 3/8 in drops 27.10 mV, 6101 at 3/8 in drops 29.55 mV. A 6 mm bar drops 26.13 mV and fails. The case against aluminum is right.
- Contact plate: C18200 and C18150 are the only alloys that pass 75% IACS and 65 HRB after soak. C18200 is \$9.53 cheaper. Agrees.
- Resistor board: 2.64 ksi gross stress. G-7 factor is 4.73 gross and 3.76 through the holes; mica is 5.11 through the holes. Passing boards are G-7, mica and PEEK, with G-7 cheapest. Agrees.
- Covers: PC/ABS at 0.187 in is 1.156 times the GF-45 stiffness, and 0.156 in is only 0.67 times. It is the only sheet that meets every requirement. Agrees.
- Totals: 199.24 lb and \$473.59. Placeholders come to 227.56 lb and \$330.85. BOM total is 5,493.12 lb, giving 5,464.8 lb with the new parts. All agree.
- Order dates, minimum buys, vehicles covered, the \$19,985 first buy and the A514 fallback figures were recalculated from the quotes and plan dates. All agree.
- Compared the workbook's property and price entries with MDT-07 Rev 14 and the price sheet: no transcription errors found.
- Recalculated the whole workbook in LibreOffice: no formula errors and no differences from the stored values.
- Checked the six callouts against the plan, sketches and ES-114 wording, including A6 S5, B187 and B545 references. No errors found.
- Viewed all four memo pages and the Summary, Leg plate, Orders and Checks sheets as images: readable, with no overlaps or cut-off text. Every item requested in the brief is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2614-110 outrigger plate: ASTM A572 Gr 50 plate, 1/2 in, ordered with CVN 20 ft-lb avg at -20F longitudinal (A6 S5), ES-207 finish. M = 1,350 x 24 = 32,400 lb-in, S = 5.042t. Thickness needed: static 0.386 in, fatigue 0.459 in, stiffness 0.469 in. A36 needs 5/8 in for strength, has no CVN guarantee and weighs 44.8 lb against 35.9 lb. Grade 80 and A514 still need 1/2 in because fatigue and stiffness govern, so they cost more for nothing (\$38.75 and \$55.61 against \$32.65 each; A656 Gr 80 is second). A709 50T2 and plain A572 miss the toughness rule; 304L needs 0.771 in and 6061-T6 about 1.36 in, both over the 5/8 in limit.
   - The work **agrees**
2. 2614-310 bus bar: C11000 H02 copper, 1/4 x 1-1/2 in, tin plated (ASTM B545). At 70C and 400 A the drop is 24.7 mV against the 26 mV limit. At the 3/8 in maximum, 6101-T6 aluminum drops 29.6 mV and 1350 aluminum 27.1 mV, so aluminum does not fit the envelope; it would need 1/2 in stock. C10200 also passes at 24.5 mV but costs more and is second. 3.45 lb and \$24.85 plus \$2.80 plating each.
   - The work **agrees**
3. 2614-325 charge contact plate: C18200 chromium copper, TH04, 0.375 in. 80% IACS and 76 HRB after heat soak against 75% and 65 HRB. C11000 H04 softens to under 10 HRB; C15000 reaches only 59 HRB; C17510 has only 50% IACS. C18150 also passes but costs \$28.60 against \$23.83 each, so it is second.
   - The work **agrees**
4. 2614-220 drive tread: MDI/PTMEG polyether urethane, 85A. Load needed is 2,600/3.5 = 743 lb/in against a rating of 820; stiffening -58F, hydrolysis A, friction 0.50. It is the only compound that meets all four requirements. The 95A polyester placeholder fails on cold stiffening (-5F), friction (0.36) and hydrolysis (D). 2.92 lb and \$28.63 each.
   - The work **agrees**
5. 2614-345 brake resistor board: G-7 glass/silicone, 0.250 in. Stress is 55 lb x 6/4 / 0.03125 = 2,640 psi, times 4.0 = 10.56 ksi needed at 400F; G-7 has 12.5 ksi, temperature index 220C and V-0. G-10/FR-4 fails on index (130C) and hot strength (8.0 ksi); G-11 fails on index (180C). Mica (\$18.12) and PEEK GF30 (\$25.53) pass but cost more than G-7 (\$10.69 each); mica is second.
   - The work **agrees**
6. 2614-510 cover set: flame retardant PC/ABS sheet, 0.187 in. Equal stiffness to 0.187 in ABS needs 0.178 in. Cold Izod 4.2 ft-lb/in, V-0, HDT 185F, cleaner B. ABS fails on cold impact (1.2) and UL 94 (HB); FR ABS and PVC/acrylic fail cold impact (0.9); polycarbonate fails the cleaner (D); TPO is HB with HDT 120F; FRP cannot be thermoformed. 39.4 lb and \$161.38 per set.
   - The work **agrees**
7. Six-part total: about 199.2 lb against 205 lb and about \$474 per vehicle including bus bar plating against \$500, so both targets are met. The placeholders come to about 227.5 lb and \$331, so the change is about -28 lb and +\$143 per vehicle (about \$21,400 a year at 150 vehicles).
   - The work **agrees**
8. Order early: the CVN plate has a 9-week lead and 10,000 lb minimum against 574 lb for four pilots and about 21,500 lb a year. Ordered 2026-11-02 it arrives about 2027-01-04, two weeks before the 2027-01-18 pilot-parts date. PC/ABS sheet takes 6 weeks with a 2,000 lb minimum per color and thickness, before forming; tread takes 5 weeks.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/9010-recommend-materials-for-a-freezer-rated-fork/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/9010-select-materials-for-a-scooter-charging-dock/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
