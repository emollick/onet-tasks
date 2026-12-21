# Compare service garage energy to code baseline

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architects, Except Landscape and Naval](../README.md) › everyday assignment for O\*NET task 19590

> **O\*NET task:** Calculate potential energy savings by comparing estimated energy consumption of proposed design to baseline standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate a proposed village service garage's yearly energy use against a code-minimum version, and prepare a calculation workbook and a one-page council summary. |
|:---|:---|
| Employer (invented) | Kingsbury Run Design-Build Co., Cleveland, OH |
| To hand over | Excel calculation workbook and one-page council PDF |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 15) |
| Left for a person after the AI | **10 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **2614 Tinkers Grove Service Garage: DD coordination meeting**  
> Tuesday, August 11, 2026, 9:00 am, our office  
> Present: Bruce Stone, Jeanette Delgado, Dwight Gordon, Tyler Okafor, Emma Jensen, Nadia George. By phone: Ronald Herrera (Village)
> Notes typed by Nadia George, nadia.george@kingsburyrundb.com
>
> 1. The August 7 progress set is the design of record for pricing. Dwight and Tyler confirmed that their schedules are current.
> 2. Ronald confirmed his equipment list. Donna Washington has sent the last twelve utility bills.
> 3. Council votes on August 24 on authorizing construction documents. Donna closes the packet on August 19. Resolution 2026-14 requires our energy comparison to be in it.
> 4. Jeanette has to take cost out of the job and will look at the energy features first. Bruce will not discuss cuts until he knows what each one is worth and whether we still meet the resolution without it.
>
> **Action item, yours, due to me Friday, August 14, noon**
>
> Prepare the energy comparison for 2614: the proposed building against the 90.1-2019 baseline. Follow EP-07 Rev. 3. Take areas off the August 7 set yourself. Do not reuse SD numbers.
>
> Send me two files:
>
> - **The calculation workbook (.xlsx).** Live formulas throughout, with every input traced to its sheet or file. Include the EP-07 section 13 table for all five features. For each one, show the energy it saves, the building's percent savings without it, and whether we still meet the resolution.
> - **The Council page (.pdf).** One page, letter size, containing everything Section 3 of the resolution asks for, and nothing about possible cuts. It goes into the packet as you send it, so it must be finished. Council members are not engineers.
>
> I will check the takeoff and the totals line by line. The two files must agree to the digit.
>
> NG

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2614\_DD\_progress\_set\_2026-08-07.pdf](inputs/2614_DD_progress_set_2026-08-07.pdf) · PDF, 29 KB
- [EP-07\_energy\_comparison\_procedure\_rev3.docx](inputs/EP-07_energy_comparison_procedure_rev3.docx) · Word document, 41 KB
- [Tinkers\_Grove\_Resolution\_2026-14.pdf](inputs/Tinkers_Grove_Resolution_2026-14.pdf) · PDF, 31 KB
- [cleveland\_degree\_days.csv](inputs/cleveland_degree_days.csv) · CSV table, 1 KB
- [service\_garage\_utility\_bills\_2025-26.xlsx](inputs/service_garage_utility_bills_2025-26.xlsx) · Excel workbook, 6 KB
- [shop\_equipment\_list\_herrera.xlsx](inputs/shop_equipment_list_herrera.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2614\_council\_page.pdf](output/2614_council_page.pdf) · PDF, 36 KB
- [2614\_energy\_comparison\_workbook.xlsx](output/2614_energy_comparison_workbook.xlsx) · Excel workbook, 61 KB

2614\_council\_page.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2614_council_page.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Nadia,
>
> The calculation workbook and the Council page are done. The proposed building uses 29.3% less energy than the 90.1-2019 baseline, so it meets the 25% requirement.
>
> | | Baseline | Proposed |
> |---|---|---|
> | Total site energy, MMBtu a year | 599.9 | 424.3 |
> | kBtu/SF-yr | 41.7 | 29.5 |
> | Energy cost a year | \$12,520 | \$9,920 |
>
> **What each feature is worth (for Bruce and Jeanette).** The dollar column is my addition.
>
> | Feature set back to baseline | Energy it saves, MMBtu | Savings without it | Meets 25%? | Added cost a year |
> |---|---|---|---|---|
> | A. Envelope insulation | 29.9 | 24.3% | No | \$360 |
> | B. Air barrier | 42.2 | 22.2% | No | \$510 |
> | C. Heat recovery | 30.6 | 24.2% | No | -\$30 |
> | D. Equipment efficiency | 40.6 | 22.5% | No | \$590 |
> | E. Lighting | 14.5 | 26.9% | Yes | \$930 |
>
> - **Only lighting can go back to baseline whole.** It is also the feature that saves the Village the most money. If it goes, no second feature can go with it.
> - **Room for partial cuts:** all cuts together can add at most 25.7 MMBtu a year. Add the rows with care, because the features act on each other.
> - **Heat recovery** is needed to meet the resolution, but it saves no money. Its extra fan power costs slightly more than the heating energy it saves.
> - **The air barrier** counts on the 0.25 cfm/SF test limit on A-601. With everything else as drawn, a test result above about 0.34 drops us below 25%.
>
> **When you check**
> - The garage wall above the wing roof is counted as garage wall: 773 SF, including the gable.
> - The Council page shows total cost only. Rounded to \$10, the baseline fuel costs (\$9,290 and \$3,240) add to \$12,530, not \$12,520. The split is on the Results tab.
> - I left out the waste-oil heater and the fuel island lights, which Ronald marked as not moving.
>
> **Questions**
> 1. Is Tyler comfortable with Bays 3-6 as vehicular maintenance for the lighting baseline? I used that because of E-601 note 3, but A-101 also shows truck parking there. A parking classification would lower our percentage.
> 2. Will any plow trucks park inside? Ronald lists nine block heaters at 480 hours each. Fewer hours would raise the percentage slightly.
>
> The Council page describes the August 7 design and says nothing about cuts. If any energy feature changes before Donna closes the packet on August 19, both files must be rerun.
>
> Files are in output/:
> - 2614_energy_comparison_workbook.xlsx
> - 2614_council_page.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The Council page is finished, covers everything the resolution asks for, and matches the workbook exactly. Measurements, totals and the five-feature table are right. The wrong item numbers in a note and the seven idle duplicate cells change no result.
- **Nothing** (counts). I recalculated every total and they all match, the two files agree, and the Council page covers everything the resolution asks. The idle duplicate cells and one wrong item number in a note change no result or decision.
- **Nothing**. The measurements, energy totals and costs are right, and both files agree to the digit. The Council page covers everything the resolution asks. The seven idle input cells and one wrong item number change no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Seven code-minimum inputs, such as airflows, fan hours and cooling capacity, are marked as cells to change, but changing them does nothing. They should link to the proposed values. Today's results are right because both columns match. *(does not work)*
2. The Read me tab says the pressure washer is Nos. 11 and 12 on the owner's equipment list. It is Nos. 6 and 7; 11 and 12 are bench tools and dispensing pumps. The energy figures use the right items. *(fact or figure)*

The verdict: The energy comparison is correct and complete: 29.3% savings, all five features priced, and a clear Council page that matches the workbook. The only faults are small workbook slips: seven input cells that do nothing and one wrong item reference.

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
| What it does best | The takeoff, totals and five-feature table are correct, traced to source sheets, and match the Council page to the digit. | Totals, feature worth and the pass or fail result are right, traceable to each drawing sheet, and match the finished Council page to the digit. | The takeoff, totals and five-feature table are correct and traceable, and the one-page Council sheet matches the workbook exactly in plain language. |
| What holds it back | Seven baseline input cells are marked as changeable but drive nothing, and one note cites the wrong equipment numbers. | Seven baseline cells marked as changeable inputs do nothing when changed, and one note cites the wrong equipment numbers. | Seven baseline input cells marked as changeable do nothing when changed, which could mislead someone testing the workbook later. |
| Why this grade | Every figure that matters is right and traceable, and the Council page is ready for the packet in plain language. It also shows how little room there is for cuts. The slips change no result. | Both files can be used as sent. The numbers hold up, the Council page is plain and complete, and the workbook shows which cuts would break the requirement. The only slips are small and change no result. | Every figure that matters is right and traced to its source. The Council page can go out as is, and the workbook also shows how much room is left for cuts. The two slips change no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures are right, both files agree, and the Council page covers everything the resolution asks for. The loose wording on doors and windows, the idle cells and the misnumbered note change no result or decision.
- **Nothing** (the middle answer). The areas, totals, costs and 29.3% result hold up, and the one-page summary covers everything the resolution asks for. The loose "same doors, windows" wording, wrong item numbers and unlinked cells change no result or decision.
- **10 minutes**. The measurements, calculations and totals are right, and the two files agree. But the public page goes out unchanged, and it wrongly tells Council the doors and windows are the same. The workbook's small faults can stay.
  - Correct the Council page sentence saying both buildings have the same doors and windows: only the sizes match, and the proposed ones insulate better. Then reissue the one-page PDF. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword "The two buildings" paragraph to say door and window sizes match but the proposed ones insulate better, then re-export the PDF and check it still fits one page.
- **10 minutes** (counts). Reword the Council page's "The two buildings" paragraph: door and window sizes match, but the proposed ones insulate better. Then re-export the PDF and check it still fits one page.
- **10 minutes**. Reword "The two buildings" to say door and window sizes match but the proposed ones insulate better, then re-export the PDF and check it still fits one page.

### Confirmed mistakes

Mistakes that matter:

1. The Council page says both buildings have the same doors and windows. Only the sizes match: the proposed ones insulate better and supply about 15 million Btu of the claimed saving. The page should say so, since it goes into the public packet unchanged. *(fact or figure)*

Slips that would do no harm:

1. Seven baseline cells on the Inputs tab (cooling capacity, airflows, run hours, one fan's power) look like live inputs, but changing them changes nothing and gives no warning. They should be linked to the proposed values. Today's results are still right. *(does not work)*
2. The workbook's Read me note calls the pressure washer Nos. 11 and 12. On the owner's equipment list it is Nos. 6 and 7; 11 and 12 are bench tools and fluid pumps. The calculation itself uses the right items. *(fact or figure)*

The verdict: The energy figures are right, the two files agree, and the value of each feature is clearly shown. The public page needs one correction before it goes out: it wrongly says both buildings have the same doors and windows.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The takeoff, energy totals and five-feature table are correct, fully traced, and match the one-page Council sheet to the digit. | The takeoff, energy totals and five-feature table are correct, traceable to their sheets, and match the Council page to the digit. | The takeoff, energy totals and five-feature table are correct, traceable to their sources, and match the Council page to the digit. |
| What holds it back | The Council page wrongly says both buildings have the same doors and windows, when only their sizes match and the proposed ones insulate better. | The Council page says both buildings have the same doors and windows, though the proposed ones insulate better and supply part of the saving. | The public Council page wrongly says both buildings have the same doors and windows, when only their sizes match. |
| Why this grade | Every number that matters is right and traceable, and the public page is clear and complete. It also shows how much room remains for cuts. One loose sentence about doors and windows needs fixing, but no figure changes. | The numbers are right and checkable, the public page is clear and complete, and the cover note shows which cuts would break the requirement. One loosely worded sentence on the public page needs a quick fix. | The numbers are right, every input is sourced, and the cover note tells the team which features can be cut. One misleading sentence on the public page needs a quick fix; most professionals would leave more to correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief, EP-07, resolution, drawings, bills, equipment list and degree days, then built an independent model in code: baseline 599.94 and proposed 424.30 MMBtu, 29.28% savings. These match the workbook and the Council page.
- Takeoff against A-101, A-201 and A-601 (walls, gables, wall above wing roof, openings by face, slab edge, leakage area, rooms): all correct.
- Every EP-07 baseline value, drawing value, degree day, bill and equipment line compared with its source: all values correct.
- Section 13 table, features A to E: 29.9, 42.2, 30.6, 40.6 and 14.5 MMBtu, with savings without each of 24.3, 22.2, 24.2, 22.5 and 26.9%. All match my run, and so does the added cost column.
- Message claims tested: 25.7 MMBtu of room, the 0.34 cfm/SF break-even, no second feature can go with lighting, and the \$10 rounding note. All true.
- Rates and cost: \$0.1376/kWh, \$9.10/Mcf, \$12,520 and \$9,920. All correct.
- Council page: one letter page, all Section 3 items present, columns add, chart bars and 25% line to scale, nothing about cuts, figures agree with the workbook. One sentence about doors and windows is wrong.
- Recalculated the workbook in LibreOffice with changed inputs: most inputs carry through, but seven baseline ventilation and cooling input cells have no effect.
- Read me notes checked against the source files: one wrong item reference found (pressure washer).

Inspector 2:

- Took off areas myself from A-101, A-201 and A-601: garage wall 8,506.67 SF gross and 6,555.67 net, wing wall 1,680 gross and 1,356 net, slab edge 380 + 140 ft, leakage area 38,986.67 SF. All match.
- Counted doors and windows on the plan, elevations and schedules. All marks and counts match the Takeoff tab.
- Rebuilt the EP-07 calculation in separate code: baseline 599.94 MMBtu, proposed 424.30, savings 29.28%, EUI 41.7 / 29.5, cost \$12,522 / \$9,922. All match.
- Reran the five section 13 cases: 29.9, 42.2, 30.6, 40.6 and 14.5 MMBtu, with savings without each of 24.3, 22.2, 24.2, 22.5 and 26.9%. Pass/fail and dollar columns match.
- Ran every pair of features set back: all fall below 25%, so the claim that no second feature can go with lighting is right.
- Checked the air leakage break-even: 0.341 cfm/SF, matching the message and Results tab.
- Checked U-factor build-ups: WA-2 0.04575 and RF-2 0.02624. Correct.
- Checked all typed inputs against EP-07, the drawings, degree days, equipment list and twelve bills. No transcription errors; lines 13 and 18 rightly excluded.
- Recalculated the workbook in LibreOffice: same results, no error values, all checks OK. Changing proposed inputs carried through to Results.
- Changed the baseline-column typed inputs in Inputs: seven of them do nothing.
- Compared the Council page with the workbook: every printed figure agrees, subtotals add, and the chart's 25% line is placed correctly.
- Checked the Council page against Resolution Section 3(a) to (d): all present, one letter page, no mention of cuts, nothing overlapping or cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Takeoff from A-101, A-201 and A-601. Garage: gross exterior wall 8,506.7 SF (includes two gable triangles of 133.3 SF and the west wall above the wing roof), overhead doors 1,568, windows 320, swing doors 63, net opaque wall 6,555.7, roof 12,000, slab edge 380 ft, air leakage area 32,506.7 SF. Crew wing: gross wall 1,680, W2 180, W3 60, D1 42, D2/D3 42, net opaque wall 1,356, roof 2,400, slab edge 140 ft, air leakage area 6,480 SF.
   - The work **agrees**
2. Built-up U-factors: crew wing wall WA-2 R-21.86, U-0.0457 (R-21 batt counted at effective R-7.4, 3 in. mineral wool R-12.6); crew wing roof RF-2 R-38.11, U-0.0262.
   - The work **agrees**
3. Baseline total 599.9 MMBtu/yr (369.7 MMBtu gas + 67,480 kWh), EUI 41.7 kBtu/SF-yr. End uses: garage heating 321.9 MMBtu gas; wing heating 11,054 kWh (37.7 MMBtu); cooling 2,937 kWh (10.0); fans 4,680 kWh (16.0); lighting 21,580 kWh (73.6); hot water 20.8 MMBtu gas; shop equipment and plugs 27,230 kWh (92.9) plus 27.0 MMBtu gas.
   - The work **agrees**
4. Proposed total 424.3 MMBtu/yr (227.7 MMBtu gas + 57,618 kWh), EUI 29.5 kBtu/SF-yr. End uses: garage heating 183.3 MMBtu gas; wing heating 5,839 kWh (19.9 MMBtu); cooling 2,333 kWh (8.0); fans 8,268 kWh (28.2, higher than baseline because of the recovery units); lighting 13,948 kWh (47.6); hot water 17.4 MMBtu gas; shop equipment and plugs same as baseline.
   - The work **agrees**
5. Savings 175.6 MMBtu/yr, 29.3% of total site energy including process. The 25% requirement of Resolution 2026-14 is met, with 4.3 points to spare.
   - The work **agrees**
6. Average rates from the bills: \$7,068.27 / 51,360 kWh = \$0.1376/kWh and \$6,623.95 / 727.8 Mcf = \$9.10/Mcf (1.04 MMBtu/Mcf). Annual cost: baseline about \$12,520, proposed about \$9,920, saving about \$2,600.
   - The work **agrees**
7. Worth of each feature (set back to baseline alone) and percent savings left: A envelope insulation 29.9 MMBtu, 24.3%; B air barrier 42.2, 22.2%; C heat recovery 30.6, 24.2%; D equipment efficiency 40.6, 22.5%; E lighting 14.5, 26.9%. Only lighting can be dropped with the 25% still met; dropping any other single feature fails it. The five add to 157.8 MMBtu, not 175.6, because the features interact.
   - The work **agrees**
8. Shop equipment total excludes the two items marked as not moving (waste-oil heater, fuel island canopy lights): 27,230 kWh and 27.0 MMBtu gas. A useful observation beyond the request: heat recovery saves energy but about nothing in dollars, since its added fan electricity costs slightly more than the gas and heat pump energy it saves.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/19590-compare-service-garage-energy-to-code/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/19590-compare-hotel-design-energy-use-to-baseline/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
