# Write the electric bucket truck specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 19636

> **O\*NET task:** Develop specifications for vehicles powered by alternative fuels or alternative power methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the build specification for three battery-electric bucket trucks for street-light crews, choosing the chassis options and backing them with load, energy and charging calculations. |
|:---|:---|
| Employer (invented) | Eckington Truck Body & Equipment Co., Washington, DC |
| To hand over | Vehicle specification (Word) and supporting calculation workbook (Excel) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **20 minutes**, so 98.6% of a person's time is saved (three judges: 10 minutes, 20 minutes, 30 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Terry Snyder <tsnyder@eckingtontruckbody.com>  
> **To:** Deepa Ray <dray@eckingtontruckbody.com>  
> **Date:** Tuesday, March 10, 2026, 8:52 AM  
> **Subject:** Tiber electric bucket trucks: need the spec
>
> Morning Deepa,
>
> Tiber said yes to the three electric bucket trucks (units 51 to 53, job 26-0318), so now we need a spec. Can you write it up? It'll be ETB-S-2604, Rev 0, for customer review.
>
> Omar's requirements sheet says what they want, and he sent last winter's shift log from the four diesels. The chassis is the Halstead E620, with the same Redfern boom as last time and a Kinsley electric PTO. Maker's data is attached for all three, and Donna's done the weight take-off.
>
> Use Michael's 2021 diesel spec as the pattern: same sections, same level of detail, same "shall" style. Plenty of it carries straight over. Obviously the engine and fuel stuff goes and the battery, charging and high-voltage stuff comes in, and the tests need to catch up too. It should stand on its own though, nobody should have to dig out the old one to build from it.
>
> You pick the wheelbase, battery, axles, PTO and the rest of the options. Put the Halstead order codes in, because Hector at the dealer is ordering chassis straight off your table. After that it goes to Omar to sign, and Dmitri's crew builds from it.
>
> Two things back from you:
>
> 1. The spec, in Word.
> 2. An Excel workbook with the numbers behind it: axle loads, energy for a night's work against the log, charging time, hydraulics, and so on. Live formulas please, since Donna's weights always move a bit once the body's built.
>
> If you have to assume anything, just say so in the spec where Omar will see it.
>
> Thursday end of day would be great. I'd like to read it Friday with a coffee before it goes over to Omar.
>
> Thanks!  
> Terry
>
> Terry Snyder  
> Engineering Manager, Eckington Truck Body & Equipment Co.  
> Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ETB-S-2109\_Rev1\_diesel\_bucket\_truck\_units41-44.docx](inputs/ETB-S-2109_Rev1_diesel_bucket_truck_units41-44.docx) · Word document, 45 KB
- [Halstead\_E620\_Body\_Builder\_Data\_RevC.pdf](inputs/Halstead_E620_Body_Builder_Data_RevC.pdf) · PDF, 13 KB
- [Job\_26-0318\_weight\_takeoff.xlsx](inputs/Job_26-0318_weight_takeoff.xlsx) · Excel workbook, 8 KB
- [Kinsley\_eWP\_Electric\_PTO\_Datasheet.pdf](inputs/Kinsley_eWP_Electric_PTO_Datasheet.pdf) · PDF, 4 KB
- [Redfern\_TL40i\_Product\_and\_Mounting\_Data.pdf](inputs/Redfern_TL40i_Product_and_Mounting_Data.pdf) · PDF, 7 KB
- [TSL\_units41-44\_shift\_log\_Nov25-Feb26.csv](inputs/TSL_units41-44_shift_log_Nov25-Feb26.csv) · CSV table, 22 KB
- [Tiber\_FR-26-03\_vehicle\_requirements\_units51-53.docx](inputs/Tiber_FR-26-03_vehicle_requirements_units51-53.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ETB-S-2604\_Rev0\_calculations.xlsx](output/ETB-S-2604_Rev0_calculations.xlsx) · Excel workbook, 147 KB
- [ETB-S-2604\_Rev0\_electric\_bucket\_truck\_units51-53.docx](output/ETB-S-2604_Rev0_electric_bucket_truck_units51-53.docx) · Word document, 210 KB

ETB-S-2604\_Rev0\_electric\_bucket\_truck\_units51-53.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ETB-S-2604_Rev0_electric_bucket_truck_units51-53.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ETB-S-2604_Rev0_electric_bucket_truck_units51-53.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Terry,
>
> The spec (ETB-S-2604 Rev 0, 10 pages) and the calculation workbook are ready for your Friday read. One build in the Halstead book meets everything Omar asked for.
>
> **Chassis order for Hector, three alike:** E620, WB159, BP3, FA10, RA17, TR25, EL2, CHA, HV1, CHD, W1. The PTO is the Kinsley eWP-12.
>
> | Check | Result | Limit |
> |---|---|---|
> | Loaded weight | 22,937 lb | 25,950 lb GVWR |
> | Front / rear axle margin | 15% / 17% | 5% house rule |
> | Working shifts covered, end of battery warranty | 282 of 288 (97.9%) | 95% |
> | Charge from 15% at 208 V | 9.6 h, plus 1 h allowance | 13 h |
> | Turning radius | 25.5 ft | 27 ft |
> | Height, boom stowed | 11 ft 5 in. maximum | 11 ft 6 in. |
>
> - **Battery:** The bigger BP4 needs a longer wheelbase that turns in 28 ft. The smaller BP2 covers only 58% of shifts.
> - **PTO:** The eWP-7 gives 5.0 gpm at boom pressure, and the boom needs 6.0.
> - **Storm callouts:** The six shifts missed are all storm callouts. A new battery covers those too.
>
> **To settle before Omar signs or Hector orders**
> 1. **Frame mounting.** Halstead wants the spring mounts ahead of the battery zone, but that zone starts under the cab. Our front mounts and pedestal ties land inside it. We need Halstead's written agreement before anyone drills, and ideally before the chassis order goes in.
> 2. **Delivery dates.** The spec commits to October 16 and November 13, but I have no chassis lead time. Please get one from Hector.
> 3. **Cab items with no order code.** The camera, heated mirrors, radio, tow hooks and a few others aren't coded in Halstead's book. Hector should confirm each one in writing.
> 4. **PTO fit.** Donna's sheet gives no inside depth for the streetside front compartment. The unit also needs 6 in. clear at its grille.
> 5. **Quality sign-off.** I left that name blank.
>
> **What Omar's crews will notice:** the front compartments lose their bottom 14 in., and the streetside one goes to the PTO. Its shelves move to curbside rear, the bay steps fold, and the chocks move to the tailshelf. This is in the assumptions table on pages 1 and 2, with everything else I assumed.
>
> I had no internet access, so have someone check the new electric and high-voltage standards in Section 2, FMVSS 305a especially.
>
> Donna can type new weights into the blue cells and every check updates. The spec doesn't update itself, so the Summary sheet lists the main figures it quotes.
>
> Files are in output/:
> - ETB-S-2604_Rev0_electric_bucket_truck_units51-53.docx
> - ETB-S-2604_Rev0_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 0 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The order codes, weights, range and charging figures hold up against the makers' data. One binding dimension puts the pump unit through a compartment wall, and the shop may not change dimensions itself, so correct that first.
  - Settle one position for the electric pump unit that fits its compartment, then make the written spec, the drawing and the weight figures agree. (15 minutes)
- **15 minutes** (counts). The order codes, weights, range and charging figures hold up, and open points are declared. But the shop builds from this document, and one stated mounting position puts a unit through a compartment wall.
  - Correct the electric pump unit's stated position so it fits inside its compartment and matches the drawing, then carry the small shift through the weight figures. (15 minutes)
- **20 minutes**. The chassis order codes, weights, battery range and charging figures hold up and the open points are declared. But one mandatory mounting position cannot be built as drawn, and the shop may not change dimensions itself.
  - Settle where the electric pump unit sits in its compartment, then make the written position, the drawing and the weight table agree, because as drawn it would hit the front wall. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The spec orders the electric pump unit centered 45 in. behind the cab, but its drawing shows about 48 in. Placed lengthwise as drawn, the 45 in. position pushes the unit 1 in. through the compartment's front wall. The text and drawing should give one workable position. *(fact or figure)*

Slips that would do no harm:

1. Five clause references on the workbook's Summary sheet are wrong. For example, charging power and time are tagged 5.3 but sit in 5.4, and the hill-climbing figures are tagged 4.4 but sit in assumption A6. *(fact or figure)*
2. The scope says crews make 8 to 17 stops a shift, without calling that typical. The customer's log shows 5 to 20 boom uses per working shift; 8 to 17 covers only about the middle 90%. *(fact or figure)*

The verdict: A thorough, buildable spec with sound choices of chassis, battery and pump unit, backed by a live workbook whose main figures check out. One fault needs fixing before the build: the text and drawing put the electric pump unit in different places.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It picks the right chassis, battery and pump options and proves them shift by shift against the customer's log in a live workbook. | Every chassis option is correctly chosen and proven by live calculations, including the customer's shift log run against an aged battery. | Every chassis option is chosen correctly and proven against the customer's own shift log, with live formulas and openly stated assumptions. |
| What holds it back | The electric pump unit's stated 45 in. position does not fit its compartment lengthwise and disagrees with the drawing. | The electric pump unit's stated 45 in. position conflicts with the drawing and would not fit the compartment lengthwise. | The electric pump unit's stated position pushes it an inch through the compartment wall and disagrees with the drawing. |
| Why this grade | The dealer can order from it, the customer can sign it and the shop can nearly build from it. It spots conflicts most would miss. The pump position needs a 3-inch correction, in a fit already flagged for checking. | The dealer can order from it and the customer can review it. Choices are sound, tests are updated and open issues are flagged. The pump position needs one correction, but the spec already requires a fit check. | The dealer can order from it and the customer can sign it. It catches battery-aging, mounting and height traps many would miss. The pump position is a one-line fix, and the spec already requires a fit check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The chassis order, weights, range and charging figures hold up, and open questions are stated plainly. One binding dimension cannot be built as written and should be corrected before the customer signs. The workbook's list errors can stay.
  - Correct the electric pump unit's position in clause 6.7 from 45 to about 48 inches behind the cab, so it fits its compartment, and check the weight table still holds. (10 minutes)
- **20 minutes** (counts). The truck choices, order codes, calculations and tests hold up, and open points are clearly flagged. But one mounting dimension the shop must follow puts the pump unit through a compartment wall, so correct it before issue.
  - Move the electric pump unit's stated position from 45 to about 48 inches behind the cab, so it fits its compartment, and update the small weight changes that follow. (20 minutes)
- **30 minutes**. The truck choices, order codes and main calculations hold up, and open questions are clearly flagged. But one mounting dimension the shop would build to does not fit, and the update list would leave old weights in the spec.
  - Change the electric pump unit's position from 45 to about 48 inches behind the cab, so it fits its compartment, and carry the small weight shift through both files. (15 minutes)
  - Correct the five wrong clause numbers in the workbook's update list, and add the weight table, test weights and energy-per-mile figures it leaves out. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec tells the shop to center the electric pump unit 45 in. behind the cab. Placed lengthwise as drawn, it would stick 1 in. through the compartment wall into space that must stay clear. The drawing shows about 48 in., which fits. *(fact or figure)*
2. The workbook's list of figures to update in the spec gives the wrong clause for five of ten entries: battery health, wall power, charge time and two hill-climbing figures. They are actually in assumption A2, clause 5.4 and assumption A6. *(fact or figure)*
3. The same update list leaves out the figures that change when body weights change: the Section 11 weight table, the test weights in T2 and T8, and energy per mile in 5.3. Someone following it would leave old weights in the spec. *(missing)*

The verdict: A thorough, buildable specification with sound choices of chassis, battery and pump, backed by a live workbook and openly stated assumptions. Two fixes are needed: the pump unit's mounting position does not fit its compartment, and the workbook's spec-update list is partly wrong and incomplete.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | It picks the one chassis, battery and PTO build that meets every customer limit, and proves it shift by shift with live formulas. | It picks the one chassis build that meets every customer limit, proves it shift by shift, and flags the frame-mounting conflict before anyone drills. | It picks the one chassis build that meets every customer limit and proves it shift by shift against the log with live formulas. |
| What holds it back | The pump unit position conflicts with the compartment wall, and the list of spec figures to update has wrong and missing clause references. | The pump unit position puts it 1 in. through a compartment wall, and the workbook's list of spec figures to update is partly wrong and incomplete. | The workbook's list of spec figures to update cites wrong clauses and omits the weight figures, so later weight changes could leave stale numbers. |
| Why this grade | The order codes are right, the spec stands alone, and the numbers update live. It also catches a real frame-mounting conflict before ordering. The pump position and update-list errors are quick fixes at Friday's review. | The order codes, weights, range and charging figures hold up, and the spec stands alone in the house style. The pump position and update list need quick fixes, but most engineers would leave more gaps than this. | The order codes, weights, range and charging all check out, and real mounting conflicts are flagged before ordering. The 1-inch pump position error and faulty update list are quick fixes that a drawing check would catch. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The spec gives service as "8 to 17 stops a shift". The log it is based on shows 5 to 20 PTO uses a shift, so the range is not the real spread and is not marked as a typical range.
  - Dropped: The log does run 5 to 20, but 8 to 17 covers 94% of shifts. It reads as typical service, like "8 to 9 hour shifts".
- The clause gives service as "8 to 17 stops a shift" with no qualifier. Last winter's log shows a wider range, 5 to 20 on working shifts.
  - Dropped: Same as report 3. A typical range in a service description, same style as the 2021 spec; 272 of 288 shifts fall inside it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated axle loads from Halstead, Redfern, Kinsley and the take-off: 22,937 lb total, 8,455 front, 14,482 rear. They match the spec.
- Rebuilt shift energy from the raw log in separate code: 288 working shifts, 282 covered at 80% battery health, all 6 misses are storm callouts. This matches.
- Checked every wheelbase and battery pair against turning radius, range, axle margin and charge time. WB159 with BP3 is the only one that passes, so the order codes are right.
- AC charging at 208 V x 80 A x 0.90: 14.98 kW and 9.65 h from 15%. This matches.
- PTO choice: the eWP-7 gives 5.0 gpm against 6.0 needed; the eWP-12 passes on flow, current and the 60 A fuse.
- Grade torque 6,691 lb-ft, 119 hp at 55 mph, length 296 in., height 137 in., 12 V load 86 A and 137 A: all confirmed.
- Recalculated the workbook with changed weights, battery, wheelbase, PTO, tires and 12 V codes. Checks updated and failed where they should, with no error cells.
- Compared Omar's 14 items and the 2021 spec's sections with the new spec: all are covered.
- Checked the clause numbers on the Summary sheet against the spec: 5 of 10 are wrong.
- Scaled Figure 1 against its own dimensions: the PTO position does not agree with clause 6.7.
- Looked at all 10 spec pages and the figure: readable, with no damaging overlaps.

Inspector 2:

- Read the brief, all inputs and the 2021 diesel spec, then worked out the build independently: WB159, BP3, FA10, RA17, TR25, EL2, CHA, HV1 and eWP-12. This matches the spec.
- Axle loads recalculated by moments about the front axle: 22,937 lb total, 8,455 front, 14,482 rear, 19,877 empty. All agree.
- Energy re-run in separate code on all 294 log rows: 288 working shifts, 282 covered at 80% battery health, 6 storm misses. Agrees.
- Log rows in the workbook compared with the CSV: no differences.
- Charging: 80 A x 208 V x 0.90 = 14.98 kW; 144.5 kWh takes 9.65 h. Agrees and fits the 13 h window.
- Grade torque, 55 mph power, PTO flow and current, isolation resistance, 12 V load, length and height checked. All agree.
- Halstead, Redfern and Kinsley figures in the Maker data sheet checked against the PDFs. No errors found.
- Workbook recalculated in LibreOffice with a heavier body, then with eWP-7, EL1 and TR11. Checks updated and failed where they should, with no formula errors.
- All 14 requirement items traced to spec clauses. All are addressed.
- All page images viewed and Figure 1 scaled. The PTO position in the figure does not match clause 6.7.
- Summary sheet clause references checked against the spec. Several point to the wrong clause.
- Clause 1.2 service figures checked against the log. The stop range is too narrow.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Battery BP3 (189 kWh gross, 170 usable). At warranty end, 170 x 0.80 x 0.85 (15% reserve) = 115.6 kWh, before cold loss. Using each working shift's miles, key-on hours, PTO hours and low temperature, the 95th-percentile need is about 92 kWh, or 97 kWh after the cold-weather share. BP3 covers about 98% of 288 working shifts (shop moves excluded); the few misses are storm callouts. BP2 gives 76.8 kWh at warranty end and covers only about 57%.
   - The work **agrees**
2. Wheelbase WB159 (84 in. CA): fits the 132 in. body with about 51 in. behind the axle before the tailshelf, and turns in 25.5 ft against a 27 ft limit. BP4 needs WB177 or longer, which turns in 28.0 ft, so it is ruled out; it would also load the front axle to about 9,740 lb, over the 9,500 lb house limit.
   - The work **agrees**
3. Loaded weight with WB159, BP3, CHA, HV1, EL2 and eWP-12: about 22,940 lb, front about 8,455 lb and rear about 14,480 lb. Moments are taken about the front axle, with 75 in. added to Donna's back-of-cab positions. Standard FA10, RA17 and TR25 are enough: 15% margin front, 17% rear, about 3,010 lb under the 25,950 lb GVWR.
   - The work **agrees**
4. Without crew, tools and work-zone kit the truck weighs about 19,880 lb (about 8,000 front, 11,880 rear), above the aerial maker's 6,000 lb front and 9,500 lb rear minimums.
   - The work **agrees**
5. Electric PTO eWP-12: 6.0 gpm at 2,500 psi is 8.75 hp or 6.5 kW hydraulic; at 0.78 efficiency about 8.4 kW electrical. That exceeds the 7 kW eWP-7 (5.0 gpm at 2,500 psi) and is within the eWP-12 (12 kW, 8.5 gpm). It needs HV1, 60 A fuse.
   - The work **agrees**
6. Charging needs option CHA. At 208 V and 80 A the wall supplies 16.6 kW, not 19.2; at 0.90 efficiency about 15.0 kW reaches the battery. Refilling 15% to 100% of a new BP3 (144.5 kWh) takes about 9.6 hours, inside the 13 hours from 06:00 to 19:00. CHD (CCS1) stays for fast charging away from the yard.
   - The work **agrees**
7. 12 V body supply EL2: connected body loads total 86 A, over the 60 A of EL1 and under the 160 A of EL2. Average while the PTO is on is about 62 A, or 0.85 kW.
   - The work **agrees**
8. Dimensions and grade: stowed length 37 + 93 + 166 = 296 in. (24 ft 8 in.) against 25 ft 0 in.; unladen height 38 + 4 + 94 = 136 in. (11 ft 4 in.) against 11 ft 6 in.; starting on a 20% grade at GVWR needs about 7,600 lb-ft at the wheels against 11,200 available.
   - The work **differs, and the work is right**: Work adds 1 in. isolator (137 in.) and uses actual loaded weight (6,700 lb-ft); workbook also shows 7,570 at GVWR.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
