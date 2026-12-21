# Prepare planned load manifests for charter trip

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airline Pilots, Copilots, and Flight Engineers](../README.md) › everyday assignment for O\*NET task 10570

> **O\*NET task:** Check passenger and cargo distributions and fuel amounts to ensure that weight and balance specifications are met.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A 737 captain checks passenger, baggage and fuel loads for a five-leg charter trip and completes a weight and balance manifest for each leg. |
|:---|:---|
| Employer (invented) | Peconic Atlantic Airlines, New York, NY |
| To hand over | Excel workbook of five completed load manifests |
| Time a person needs from scratch | **5 hours** (three estimates: 4, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order FO-26-02-1187**  
> **Queue:** Flight Operations, B737 Fleet, JFK  
> **Opened:** Tue 17 Feb 2026, 1320, by Monique Snyder, Charter Programs (monique.snyder@peconicatlantic.com)  
> **Assigned to:** Capt. Raymond Bergstrom  
> **Due:** Wed 18 Feb 2026, 1600  
> **Subject:** Planned load manifests, Trip C26-0219, N837PA, PQA8411 to PQA8415
>
> We have no load control at STL, MDW or SLC, so all five legs of this trip are on manual manifests. Please check the loads and fuel for each leg and prepare the planned manifests.
>
> Legs:
>
> - PQA8411 JFK-STL, Thu 19 Feb, hockey team
> - PQA8412 STL-MDW, Thu 19 Feb, ferry
> - PQA8413 MDW-SLC, Fri 20 Feb, ski group
> - PQA8414 SLC-STL, Sat 21 Feb, ski group
> - PQA8415 STL-JFK, Sun 22 Feb, hockey team return
>
> What I need back:
>
> - One Excel workbook with five completed FO-214 forms, one tab per leg, each tab named with the flight number. Use the blank form attached.
> - Every form marked within limits or not within limits. If a leg is out, put the limit and the amount in Remarks. Don't change the seating, bags or fuel. Benjamin Fisher in Load Planning will rework any leg that doesn't pass, and he'll be working from your form.
>
> Prepare the forms from the plan as it stands. The final manifests get signed at each station on the day, so leave the captain's acceptance block blank.
>
> Attached:
>
> - C26-0219_Passenger_Seating.xlsx
> - C26-0219_Compartment_Plan.xlsx
> - Trip_C26-0219_Planning_Sheet.pdf (schedule, fuel, runway limits)
> - N837PA_Weight_Record_WR-837-25C.pdf
> - WBCPM_Ch8_B737-800_Rev17.pdf
> - FO-214_Load_Manifest_Blank.xlsx
>
> The workbook goes in the trip folder for you and Ngozi Hart, with a copy to Benjamin.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C26-0219\_Compartment\_Plan.xlsx](inputs/C26-0219_Compartment_Plan.xlsx) · Excel workbook, 9 KB
- [C26-0219\_Passenger\_Seating.xlsx](inputs/C26-0219_Passenger_Seating.xlsx) · Excel workbook, 26 KB
- [FO-214\_Load\_Manifest\_Blank.xlsx](inputs/FO-214_Load_Manifest_Blank.xlsx) · Excel workbook, 7 KB
- [N837PA\_Weight\_Record\_WR-837-25C.pdf](inputs/N837PA_Weight_Record_WR-837-25C.pdf) · PDF, 5 KB
- [Trip\_C26-0219\_Planning\_Sheet.pdf](inputs/Trip_C26-0219_Planning_Sheet.pdf) · PDF, 4 KB
- [WBCPM\_Ch8\_B737-800\_Rev17.pdf](inputs/WBCPM_Ch8_B737-800_Rev17.pdf) · PDF, 120 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C26-0219\_Planned\_Load\_Manifests\_FO-214.xlsx](output/C26-0219_Planned_Load_Manifests_FO-214.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Work order FO-26-02-1187, Trip C26-0219, N837PA: planned manifests**
>
> Four legs are within limits. **PQA8415 STL-JFK is not within limits and needs a re-plan by Benjamin.** All five FO-214 forms are in one workbook, one tab per flight number.
>
> | Leg | Zero fuel wt, lb / CG, % MAC | Takeoff wt, lb / CG, % MAC | Landing wt, lb / CG, % MAC | Underload, lb | Trim | Result |
> |---|---|---|---|---|---|---|
> | PQA8411 | 117,805 / 26.0 | 138,105 / 24.8 | 126,705 / 25.2 | 19,595 | 4.75 | Within limits |
> | PQA8412 | 94,692 / 26.1 | 107,292 / 25.2 | 102,592 / 25.2 | 35,908 | 4.50 | Within limits |
> | PQA8413 | 133,727 / 21.8 | 158,427 / 20.2 | 140,527 / 21.4 | **473** | 5.75 | Within limits |
> | PQA8414 | 123,183 / 23.4 | 150,683 / 20.7 | 137,983 / 23.1 | 8,317 | 5.75 | Within limits |
> | PQA8415 | 109,116 / **6.0** | 125,916 / **8.3** | 116,216 / **6.5** | 29,184 | N/A | **Not within limits** |
>
> **PQA8415, for Benjamin**
> - **How far out:** CG is forward of the limit in all three conditions. All weight, compartment and hold limits are met.
>   - Zero fuel is out by 2.0% MAC (limit 8.0%).
>   - Takeoff is out by 0.7% MAC (limit 9.0%).
>   - Landing is out by 2.0% MAC (limit 8.5%).
> - **Cause:** The whole squad sits in rows 3 to 9, all bags and equipment are in compartments 1 and 2, and compartment 3 is empty.
> - **What it needs:** Landing governs, and needs an index change of at least +12.3. As a guide, moving about 800 lb from compartment 2 to 3 only just reaches the limit. I have not changed the plan.
>
> **PQA8413, for Monique and Ngozi**
> - This leg passes by only 473 lb against the Midway runway limit of 158,900 lb. Two extra adults with a standard bag each (478 lb) would put it out.
> - The runway limit is based on forecast conditions and will be rerun on the day, so a lower figure could also put it out.
>
> **Please check**
> - **Preparer line:** I entered R. Bergstrom / 40718, dated 17 Feb 2026, from the work order and planning sheet. Change the date if the forms are issued on the 18th. The captain's acceptance block is blank.
> - **Aircraft weight:** I used the current weight record, Issue C of 2 Feb (93,755 lb, index 57.1).
> - **Editing the forms:** Totals, CG, result and trim recalculate if a load figure changes. Remarks and the fuel index entries are typed and must be updated by hand.
>
> The workbook still needs to go in the trip folder, with a copy to Benjamin.
>
> Files are in output/:
> - C26-0219_Planned_Load_Manifests_FO-214.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five forms are complete. Passenger, bag, fuel and balance figures match the source files when recalculated. The one failing flight is correctly marked, with each limit and amount stated, and the captain's block is blank.
- **Nothing** (counts). All five forms are complete, and their weights, balance figures and trim settings match the source files. The one failing flight is correctly marked, with each limit and amount stated, so the load planner can start on it.
- **Nothing**. All five forms are complete. Passenger, bag, equipment and fuel figures match the source files when recalculated. The last leg is correctly failed as too nose-heavy, with limits and amounts stated for the re-planner.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All five load forms are complete and their weights, balance figures, limits and trim settings match the source files. The form correctly fails the last leg as nose-heavy, states by how much, and leaves the load unchanged. No mistakes were found.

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
| What it does best | All five manifests check out, and the failing return leg is caught with the exact limit and amount at zero fuel, takeoff and landing. | Every weight, balance and trim figure checks out on all five legs, and the one failing leg is caught with exact amounts. | All five forms are right, and the one failing leg is caught with each balance limit, the amount over, and the correction needed. |
| What holds it back | The trim and limit formulas are dense with typed-in numbers, so a colleague would find them hard to audit or reuse. | Remarks are dense in places, and nothing outside the failing leg's own tab alerts the reader to it. | Limits and trim tables are typed into long formulas with no source shown, so a reworked leg is harder to check. |
| Why this grade | Passenger, bag, fuel and balance figures match the source files. It flags the one unsafe leg, tells the load planner how far out it is, and warns of the 473 lb margin at Chicago Midway. | All five forms are complete and correct, including the athletes' special weights. The last flight is rightly failed as nose-heavy, with the exact shift needed to fix it. Most professionals would slip somewhere in this much hand calculation. | I recounted every passenger, bag and equipment weight and all matched. It correctly fails only the last leg for being nose-heavy, tells the planner exactly how much to fix, and warns of the 473 lb margin at Midway. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated passenger, bag and fuel entries from the source files and they match. The balance failure on the last flight is correctly flagged with amounts, and the captain's block is blank as asked.
- **Nothing** (counts). All five forms are complete. Passenger, baggage, fuel, balance and trim figures match the source files when recalculated. The one failing leg is correctly marked, with each limit and amount stated for the re-planner.
- **Nothing**. All five forms are complete, and their weights, balance figures and limits match the source files when recalculated. The one failing flight is correctly marked, with the amounts stated so the load planner can rework it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All five load forms are complete and correct. They pass four flights and rightly fail the last one as too nose-heavy, stating each limit and the amount. The tight margin leaving Midway is clearly flagged, and no mistakes were found.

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
| What it does best | All five forms are correct, and the one leg that fails balance limits is caught with exact exceedances at zero fuel, takeoff and landing. | Every weight, balance and trim figure checks out on all five legs, and the one failing leg is caught with exact limits and amounts. | Every weight, balance and limit figure checks out, and the failing return leg is caught with exact exceedances for the load planner. |
| What holds it back | The fix guide of about 800 lb is marginally short and appears only in the message, not on the form Benjamin will use. | Fuel index values and remarks are typed in, so they will not update when Load Planning reworks the failing leg. | Remarks and fuel index entries are typed in, so they will not update if Benjamin reworks the load in the form. |
| Why this grade | Passenger weights, fuel balance, limits and trim check out on every leg. It avoids the traps that catch busy pilots, flags the nose-heavy return flight precisely, and warns that the Midway leg passes by only 473 lb. | All five forms are complete and correct when recalculated from the source files. The nose-heavy return flight is properly failed with amounts, the very thin Midway margin is flagged, and the planner gets useful guidance without the plan being changed. | All five forms are complete and correct, including easily missed items like athlete weights and the current aircraft weight. It flags the one unsafe leg precisely, leaves the plan unchanged, and warns about a very thin margin elsewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt zone counts and weights from the seating lists for all five legs (ADT 205, CHD 95, INF 0, squad at roster weight + 21 lb): all match the forms.
- Rebuilt compartment pieces and weights from the plan and EQUIP tab, including equipment tag counts: all match.
- Recalculated zone and compartment indexes, zero fuel, takeoff and landing weights, indexes and CGs: all match to one decimal.
- Interpolated fuel indexes at takeoff and landing fuel from table 8.7: all match.
- Checked forward and aft CG limits by interpolation from 8.9: all match. PQA8415 is out by 2.0 / 0.7 / 2.0% MAC as stated.
- Checked allowable takeoff weight, limiting item and underload, including the STL-MDW landing limit of 138,500 lb and the MDW RTOW of 158,900 lb: correct.
- Compared the trim tables built into the formulas with 8.10 for both flap groups, and checked the trim for each leg: correct.
- Checked the weight record arithmetic and that current Issue C (93,755 lb / 57.1) and the catering adjustments were used: correct.
- Checked persons on board, dates, routes, runways, flaps and catering codes against the planning sheet: correct.
- Compared the form labels, arms and maximums with the blank FO-214: nothing altered; acceptance block left blank.
- Checked the index changes needed on PQA8415 (+11.5 / +4.8 / +12.3) and the 800 lb compartment 2 to 3 guide: correct, it just reaches 8.5% at landing.
- Checked the message figures against the workbook, including the 478 lb example for PQA8413: consistent.
- Viewed the page images for PQA8411, PQA8413 and PQA8415: remarks and figures are readable, nothing cut off.

Inspector 2:

- Cabin: rebuilt every zone count and weight from the seating lists (winter weights, squad at roster weight + 21 lb, lap infants 0 lb). All five legs match, including the squad total of 5,693 lb.
- Compartments: rebuilt pieces and weights from the compartment plan and EQUIP tab for both hockey legs. All pieces, weights and margins match.
- Operating weight: checked the weight record arithmetic to Issue C (93,755 lb, index 57.1) and the catering adjustments V, F and S. All correct.
- Fuel: the trip sheet fuel sums are correct, and the interpolated takeoff and landing fuel indexes match WBCPM 8.7 on all legs.
- Zero fuel, takeoff and landing weights and CGs: recalculated for all legs and matched to one decimal.
- CG envelope: the forward and aft limit formulas match the WBCPM 8.9 breakpoints.
- Allowable takeoff weight: limiting item and underload are correct on each leg, including 473 lb on PQA8413 and the 138,500 lb landing limit on PQA8412.
- Stabilizer trim: the embedded tables match WBCPM 8.10 cell for cell. 4.75, 4.50, 5.75 and 5.75 are right, and N/A is right for PQA8415.
- PQA8415: the exceedances of 2.0, 0.7 and 2.0% MAC and the index changes of +11.5, +4.8 and +12.3 check out. Moving 800 lb from compartment 2 to 3 gives 8.5% MAC at landing.
- Persons on board: totals of 89, 7, 173, 127 and 55 match the lists plus six crew.
- Form: all labels on the blank FO-214 are unchanged, there is one tab per flight number, headers match the trip sheet, and the captain's acceptance block is blank.
- Workbook recalculated in LibreOffice: no differences from the stored values. The page images are readable with no cut-off text.
- Message: its table and statements match the workbook and the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PQA8411 within limits: ZFW 117,805 lb at 26.0% MAC, TOW 138,105 lb at 24.8%, LDW 126,705 lb at 25.2%; allowable TOW 157,700 lb, underload 19,595 lb (limited by landing limit 146,300 + burn 11,400); trim 4.75. Build-up: BOW 93,755 (Issue C) + 460 catering V + cabin 17,173 + holds 6,417. The 27 squad members go at roster weight + 21 lb, others at 205 lb.
   - The work **agrees**
2. PQA8412 ferry within limits: ZFW 94,692 lb at 26.1% MAC, TOW 107,292 lb at 25.2%, LDW 102,592 lb at 25.2%; allowable TOW 143,200 lb, underload 35,908 lb (limited by the 138,500 lb MDW landing limit + burn 4,700); trim 4.50. Catering F is -540 lb; load is the flight mechanic, fly-away kit and COMAT; 7 persons on board.
   - The work **agrees**
3. PQA8413 within limits, the tightest on weight: ZFW 133,727 lb at 21.8% MAC, TOW 158,427 lb at 20.2%, LDW 140,527 lb at 21.4%; allowable TOW 158,900 lb, underload 473 lb (limited by MDW RTOW 158,900); trim 5.75 (flaps 15 table). 141 adults, 22 children at 95 lb, 3 lap infants at 0 lb, 1 ACM; 173 on board.
   - The work **agrees**
4. PQA8414 within limits: ZFW 123,183 lb at 23.4% MAC, TOW 150,683 lb at 20.7%, LDW 137,983 lb at 23.1%; allowable TOW 159,000 lb, underload 8,317 lb (limited by landing limit 146,300 + burn 12,700, with tanker fuel); trim 5.75; 127 on board.
   - The work **agrees**
5. PQA8415 NOT within limits, CG forward at all three conditions: ZFW 109,116 lb at 6.0% MAC, TOW 125,916 lb at 8.3%, LDW 116,216 lb at 6.5%. Forward limits are 8.0, 9.0 and 8.5%, so out by about 2.0, 0.7 and 2.0% MAC. Cause: 35 of 49 occupied seats are in zone A and all bags and equipment are in compartments 1 and 2. Trim is N/A.
   - The work **agrees**
6. PQA8415 weights are all within limits (allowable TOW 155,100 lb, underload 29,184 lb, limited by MZFW 138,300 + fuel 16,800); only balance fails. The preparer does not change the load.
   - The work **agrees**
7. Compartment loads (1/2/3/4), all under their limits: 8411 0/1,881/3,264/1,272; 8412 0/0/0/1,272; 8413 952/3,034/3,514/1,272; 8414 0/1,500/3,903/1,060; 8415 592/3,046/0/1,060 lb.
   - The work **agrees**
8. Remarks on 8411 and 8415 must identify the nonstandard weight group: 27 persons, athletic squad (hockey). Index and CG values may differ by about 0.1 from rounding.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
