# Recommend materials for a freezer-rated fork vehicle

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 9010 of [Materials Engineers](../../../jobs/17-engineering/17-2131.00-materials-engineers/README.md)

> **O\*NET task:** Review new product plans, and make recommendations for material selection, based on design objectives such as strength, weight, heat resistance, electrical conductivity, and cost.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-2131.00-materials-engineers/9010-everyday-recommend-materials-for-a-freezer-rated-fork/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Review the plan for a driverless freezer fork truck and recommend a material, with drawing callouts and supporting calculations, for each of six parts. |
|:---|:---|
| Employer (invented) | Burlingame Handling Systems, Grand Rapids, MI |
| To hand over | Word recommendation memo and Excel selection workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **25 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 20 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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
- [GF-45F\_Materials\_Selection\_Workbook.xlsx](output/GF-45F_Materials_Selection_Workbook.xlsx) · Excel workbook, 60 KB

GF-45F\_Materials\_Recommendation\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GF-45F_Materials_Recommendation_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GF-45F_Materials_Recommendation_Memo.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Hi Bonnie,
>
> The materials memo for Vikram (four pages, with drawing callouts) and the selection workbook for Bryan are ready. All six placeholders change, and the new set meets both plan targets.
>
> | Part | Material |
> |---|---|
> | Outrigger leg side plate | A572 Gr 50 with Charpy impact testing at -20F, 1/2 in |
> | Drive wheel tread | MDI/PTMEG polyether urethane, 85A |
> | Bus bar | C11000 copper, 1/4 x 1-1/2 in, tin plated |
> | Charge contact plate | C18200 chromium copper |
> | Brake resistor board | G-7 glass/silicone |
> | Cover set | Flame-retardant PC/ABS, 0.187 in |
>
> - **Weight:** the six parts come to 199.2 lb against the 205 lb target.
> - **Cost:** they come to \$473.59 per vehicle against \$500. That is about \$143 more than the placeholders.
>
> **For Diana:** the bus bar can't stay aluminum. At 70C, the thickest aluminum bar the tray accepts drops 29.6 mV, and the limit is 26. Tin plating would fix the corrosion from the trial, but not the voltage drop.
>
> **To hold January 25:**
> - **Leg plate:** Harold needs to order by November 2. It takes 9 weeks and arrives January 4, two weeks before pilot parts are due. The minimum order is \$9,100. The memo gives a fallback plate, to be decided by November 23.
> - **Cover sheet:** this also needs ordering by November 2, with an \$8,200 minimum per color.
>
> **Questions to settle by October 29:**
> - **Ronald:** what color are the covers? The plan doesn't say, so I used black from the BOM. A second color means a second minimum order.
> - **Diana:** is the 5 g shock on the resistor bank the total load? I assumed it is. If the bank's own weight comes on top, G-7 falls just short and the board becomes mica.
> - **Diana and Bryan:** how will the 1/4 in bar be held in a slot sized for up to 3/8 in?
>
> I added a few callout details the plan doesn't ask for, such as plate rolling direction and square bus bar corners. The Checks tab lists them. Some callout minimums rest on typical values in our data table, so Harold should have suppliers confirm them with the orders.
>
> The memo is dated October 23, and Vikram's signature line is blank.
>
> Files are in output/:
> - GF-45F_Materials_Recommendation_Memo.docx
> - GF-45F_Materials_Selection_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six material choices are right, meet the plan, and come in under the weight and cost targets. The drawing notes name each material exactly and bar wrong substitutes. The remaining gaps would not change what anyone orders or builds.
- **Nothing** (the middle answer). All six material choices, weights and costs agree with the plan and price sheet. The drawing notes name each material exactly and bar the wrong substitutes. The gaps are small and would not change what anyone orders, draws or signs.
- **Nothing**. The material choices, weights, costs and order dates hold up against the plan. Each drawing note names one specific material and bars the wrong substitutes. The remaining gaps are small and would not change what anyone buys, draws or signs.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Add the plan's three limits (stiffening at -30F or lower, wet frost friction at least 0.45, water resistance rating A) to the tread note in memo and workbook, and to the supplier certification item. (12 minutes)
  - Say the first four order items can delay the build, and move the hub deadline at least a week before December 14 so late treads do not miss January 18. (8 minutes)
- **25 minutes** (counts)
  - Add the three missing limits (stiffening at -30F or lower, wet-frost grip 0.45 minimum, water resistance A) to the tread note in memo and workbook, and to the supplier certification item. (15 minutes)
  - Say the first four order items can delay the build, state that the hubs have no spare days, and set an earlier hub delivery date, matching the page-one summary. (10 minutes)
- **30 minutes**
  - Add the limits (stiffening at -30F or lower, wet frost friction 0.45 minimum, water resistance rating A), with their test basis, to the tread note in memo and workbook, and to the supplier certification row. (15 minutes)
  - Name the hubs among the items that can delay the build, set an earlier hub delivery date that leaves slack, and match the memo's opening summary and the workbook's order sheet. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drive tread drawing note leaves out the plan's limits for cold stiffening, grip on wet frost and water resistance, though the workbook says the notes carry them. The supplier is not held to the properties that failed in the freezer trial. *(missing)*
2. The memo says only the first three order items can delay the January 25 build. Wheel hubs reaching the tread maker on December 14, plus five weeks, land exactly on the January 18 due date, so they can delay it too. *(reasoning or advice)*

Slips that would do no harm:

1. The backup steel for the leg plate is said to meet every requirement at \$565 per vehicle. The memo does not point out that this is about \$65 over the plan's \$500 maximum. *(missing)*
2. The memo says rounded edges on the copper bar would use up the voltage margin. By the workbook's own figures the bar still passes, 25.6 against 26 millivolts, and fails only if the copper also conducts slightly worse than assumed. *(reasoning or advice)*
3. The cover drawing note omits the plan's floor cleaner rating of A or B, although it states the impact, heat and flame limits. *(missing)*

The verdict: All six material choices are right, the calculations hold up, and the weight and cost targets are met. Before release, the drive tread drawing note needs its missing performance limits, and the wheel hub delivery should be treated as critical to the schedule.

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
| What it does best | All six materials and thicknesses are right, backed by checkable calculations, and it shows plainly why the aluminum bar fails when hot. | All six materials and thicknesses are right, each backed by live calculations, a clear reason, a runner-up and a drawing note ready to paste. | All six material choices are right, meet the weight and cost targets, and rest on live calculations Bryan can check line by line. |
| What holds it back | The drive tread drawing note omits the cold, frost grip and water limits that matter most in a freezer. | The drive tread drawing note omits the cold, frost-grip and water limits, so the supplier is not formally held to what failed in the trial. | The drive tread drawing note omits the cold, frost grip and water resistance limits, the very properties that failed in the freezer trial. |
| Why this grade | Every material choice is correct and meets the weight and cost targets. The director can sign from it, and long-lead orders are flagged with a fallback. The thin tread note and understated hub timing are quick fixes. | Every choice meets the plan, weight and cost targets hold, and long-lead orders and a fallback are spelled out. The tread note and wheel hub timing need quick fixes, but the director could sign from this. | Vikram could sign from this. Every part choice is correct, the aluminum question is answered plainly, and the nine-week steel order is caught. The tread note needs one added line, but it already names the exact compound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Leg plate reworked: 0.469 in governs on deflection, so 1/2 in. FS 2.59, 12.85 ksi, 0.0309 in, 143.5 lb, \$130.59. All match; A572 with S5 is the cheapest grade that passes.
- Tread: 743 lb/in needed, and only T-04 passes all four limits. 5.84 lb and \$57.26 match.
- Bus bar at 70C: C11000 1/4 in gives 24.69 mV, 6101 at 3/8 in gives 29.55 mV, 1350 gives 27.10 mV. Copper choice and \$55.31 are right.
- Contact plate, resistor board and cover: C18200, G-7 (2.64 ksi, FS 4.73) and PC/ABS 0.187 in (0.178 in needed) all confirmed as lowest-cost passes.
- Totals: 199.24 lb, \$473.59 and vehicle weight 5,464.8 lb all match. Both six-part targets are met.
- Workbook Prices tab compared by script with Harold's sheet: every price, minimum order and lead time matches.
- Workbook formulas traced on Summary, part tabs, Orders and Checks: no broken references or wrong ranges found.
- Order dates, minimum-order costs and vehicles covered recalculated: all match. Tread latest-order date is Dec 14, with zero float to Jan 18.
- Each callout compared with the plan section 5 limits: the tread callout omits three of four limits, and the cover callout omits the cleaner rating.
- Full-round edge claim recalculated: 25.61 mV, still under the 26 mV limit.
- All memo pages and workbook page images viewed: no clipped or overlapping content that affects use.

Inspector 2:

- Independently sized all six parts from PP-2614 and MDT-07: same materials and thicknesses as submitted (A572 S5 1/2, T-04, C11000 1/4, C18200, G-7, PC/ABS 0.187)
- Leg plate: required T 0.386 static, 0.459 fatigue, 0.469 deflection; at 1/2 in FS 2.59, 12.9 ksi, 0.031 in. All match
- Bus bar at 70C: copper 24.7 mV, 6101 29.6 mV, 1350 27.1 mV. All match
- Resistor board: 2.64 ksi, factor 4.73, and 3.95 at 6 g. All match
- Cover stiffness: 0.178 in needed, 16% stiffer at 0.187. Match
- Totals 199.2 lb and \$473.59, BOM P3 placeholders 227.5 lb and \$330.68, vehicle 5,465 lb. All reproduce
- Runner-up cost differences (\$24.40, \$11.74, \$9.53, \$14.87) reproduce
- Workbook property and price inputs compared with MDT-07 and the price sheet: no transcription errors found, no error cells
- Lead times, minimum orders, vehicles covered, arrival dates, A514 fallback (\$565) and \$11/lb copper break-even reproduce
- Memo callouts compared with the workbook Callouts tab: same text
- Callouts compared with section 5 requirements: the tread callout omits three of its four performance limits
- Page images checked: legible, no overlaps that hide content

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
