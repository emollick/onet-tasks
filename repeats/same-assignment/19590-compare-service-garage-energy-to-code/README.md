# Compare service garage energy to code baseline

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 19590 of [Architects, Except Landscape and Naval](../../../jobs/17-engineering/17-1011.00-architects-except-landscape-and-naval/README.md)

> **O\*NET task:** Calculate potential energy savings by comparing estimated energy consumption of proposed design to baseline standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-1011.00-architects-except-landscape-and-naval/19590-everyday-compare-service-garage-energy-to-code/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Calculate a proposed village service garage's yearly energy use against a code-minimum version, and prepare a calculation workbook and a one-page council summary. |
|:---|:---|
| Employer (invented) | Kingsbury Run Design-Build Co., Cleveland, OH |
| To hand over | Excel calculation workbook and one-page council PDF |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [2614\_council\_energy\_comparison.pdf](output/2614_council_energy_comparison.pdf) · PDF, 56 KB
- [2614\_energy\_comparison\_EP-07.xlsx](output/2614_energy_comparison_EP-07.xlsx) · Excel workbook, 47 KB

2614\_council\_energy\_comparison.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2614_council_energy_comparison.pdf, page 1" width="300"></a>

Covering note. The graders did not see it.

> Nadia,
>
> The calculation workbook and the Council page for 2614 are ready. **The proposed building uses 29.3% less energy than the 90.1-2019 baseline, so it meets the resolution's 25%.**
>
> | | Code minimum | Proposed |
> |---|---|---|
> | Total energy, MMBtu/yr | 599.9 | 424.3 |
> | EUI, kBtu/SF-yr | 41.7 | 29.5 |
> | Energy cost per year | \$12,520 | \$9,920 |
>
> **For Bruce and Jeanette: lighting is the only one of the five features that can go back to code minimum and still leave us at 25%.**
>
> | Set back to baseline | Energy it saves, MMBtu/yr | Building savings without it | Still meets 25%? | Cost it saves per year |
> |---|---|---|---|---|
> | A. Envelope insulation | 29.9 | 24.3% | No | \$360 |
> | B. Air barrier | 42.2 | 22.2% | No | \$510 |
> | C. Heat recovery | 30.6 | 24.2% | No | -\$30 |
> | D. Equipment efficiency | 40.6 | 22.5% | No | \$590 |
> | E. Lighting | 14.5 | 26.9% | Yes | \$930 |
>
> - **Room to cut:** the design is 25.7 MMBtu under the 25% limit. Envelope and heat recovery each miss by less than 5 MMBtu, so a partial cut to one of them might pass. It would need its own run.
> - **Combined cuts:** the five results do not add up to the total savings, so two cuts cannot be judged by adding rows. The switches at the top of the Calc tab will run a combination.
> - **Lighting:** it saves the least energy but the most money. Cutting it keeps us compliant and costs the Village about \$930 a year.
> - **Heat recovery:** it saves energy but not money, because the added fan electricity costs slightly more than the heating it saves.
> - **Air barrier:** the 29.3% depends on the finished building passing its 0.25 cfm/SF leakage test. At 0.40 we would be at 22.2%.
>
> **Please check these two calls:**
> - **Bays 3-6 lighting:** I used the vehicular maintenance allowance (0.60 W/SF). A-101 also shows truck parking there, but E-601 note 3 says the bays are lit for service work.
> - **Equipment left out:** I excluded the waste-oil heater and the fuel island canopy lights, both marked as not moving on Ronald's list.
>
> The Council page says nothing about cuts or margin. It describes the August 7 design, so if any energy feature changes before Donna closes the packet on August 19, the page has to be reissued. I checked the totals with a separate calculation outside the workbook, and the figures on the page come straight from the Results tab.
>
> Files are in output/:
> - 2614_energy_comparison_EP-07.xlsx
> - 2614_council_energy_comparison.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The areas, inputs and totals agree with the drawings, equipment list, bills and office procedure. The Council page covers everything the resolution asks for, matches the workbook exactly and mentions no cuts. Both files can go out as they are.
- **Nothing** (counts). The measurements, inputs and totals match the drawings, bills and office procedure. The one-page Council sheet covers everything the resolution asks for in plain words, agrees with the workbook, and does not mention cuts.
- **Nothing**. The measurements, inputs and totals match the drawings, equipment list and office procedure. The one-page Council sheet covers everything the resolution asks for in plain words, mentions no cuts, and agrees with the workbook.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook and Council page are correct and match each other to the digit: 29.3% less energy than code minimum, so the 25% rule is met. Areas, totals, costs and all five feature results held up when recalculated from the drawings. No mistakes found.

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
| What it does best | Every area, input and total traces correctly to its source, and the Council page matches the live-formula workbook to the digit. | Every area, input and total traces to its source, and the workbook and Council page agree to the digit. | Every takeoff, input and total checks out against the drawings and procedure, and the workbook and Council page agree to the digit. |
| What holds it back | The Council page is dense with small explanatory text, and no short note flags the key findings for the manager. | The Council page is fairly dense for lay readers, with a full table and several small explanatory notes on one sheet. | The Council page is somewhat dense for lay readers, with small explanatory notes filling its lower third. |
| Why this grade | The takeoff, loads, rates and savings check out against the drawings and office procedure. The one-page Council sheet is plain and ready to file. The workbook shows clearly which features the project cannot lose. | The takeoff, energy totals and five-feature table are correct, live and easy to check. The Council page covers everything the resolution asks for in plain words, leaves out possible cuts, and can go straight into the packet. | The numbers are right, traceable and live, and the table shows which features the building cannot lose and still comply. The one-page Council sheet is ready to publish. Most professionals would slip somewhere in this much detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I took areas off A-101, A-201 and A-601 myself before opening the work. My figures: garage wall 8,506.7 SF gross and 6,555.7 net, wing wall 1,680 gross and 1,356 net, slab edge 380 ft and 140 ft, leakage areas 32,506.7 and 6,480 SF. All match the Takeoff tab.
- I built a separate EP-07 model in Python. It gives a baseline of 599.94 MMBtu, a proposed total of 424.30 and savings of 29.28%. The workbook agrees at full precision on every end use.
- I checked every baseline and proposed value against EP-07 sections 4, 5 and 9 and sheets A-601, M-601 and E-601. This covered the WA-2 and RF-2 layer build-ups, the fan power notes and the EF-2 hours. All are correct.
- I reran the section 13 table independently. Energy saved is A 29.9, B 42.2, C 30.6, D 40.6 and E 14.5 MMBtu. Savings without each are 24.3, 22.2, 24.2, 22.5 and 26.9%. The yes/no results match, and only lighting can go and still meet 25%.
- I re-added the equipment list without the two N items and got 27,230 kWh and 27.0 MMBtu of gas. This matches.
- I re-added the twelve bills and got \$0.13762 per kWh and \$9.1013 per Mcf, for annual costs of \$12,520 and \$9,920. This matches.
- I recalculated the workbook in LibreOffice. There were no changed values and no errors.
- I changed the leakage, heater efficiency and a bill value. The changes carried through to Results and Feature worth.
- I compared the Council page with the Results tab line by line. Every figure agrees to the digit, and the printed columns add up.
- I checked the Council page against resolution Section 3(a) to (d). All items are present on one letter-size page. The bars and the 25% line are to scale, nothing overlaps, and it does not mention cuts.
- I traced the source citations, the judgment notes and the live checks to the files. They are accurate.

Inspector 2:

- Built an independent EP-07 model from the drawings, equipment list, bills and degree-day file before opening the work: baseline 599.9 and proposed 424.3 MMBtu, 29.3% savings. The submission matches.
- Takeoff against A-101, A-201 and A-601: garage walls 8,506.67 gross / 6,555.67 net SF, wing walls 1,680 / 1,356 SF, slab edge 380 / 140 ft, leakage area 32,506.67 / 6,480 SF, and all opening counts. All match.
- U-factor build-ups: WA-2 sum of R 21.86 and RF-2 sum of R 38.11 are correct, using the effective stud R and the right air films.
- Every baseline and proposed performance value, degree day, airflow, run hour and fan kW checked against EP-07 s.5 to s.12 and sheets A-601, M-601 and E-601. All match.
- Lighting room by room (areas, space types, fixture counts, watts, hours): 21,579.82 kWh baseline and 13,947.6 kWh proposed. Both correct.
- Equipment tab compared cell by cell with the owner's list: identical, the two N items are excluded, 27,230 kWh and 27.0 MMBtu gas are correct.
- Utility bills compared month by month: identical. Rates of \$0.13762/kWh and \$9.1013/Mcf are correct, and costs of \$12,520 and \$9,920 are correct.
- Section 13 table rerun independently: A 29.9 / 24.3% / No, B 42.2 / 22.2% / No, C 30.6 / 24.2% / No, D 40.6 / 22.5% / No, E 14.5 / 26.9% / Yes. All match, including the -\$30 cost for heat recovery.
- Full recalculation in LibreOffice: no errors and no cell differs from its stored value. Results are live formulas traced through Calc to Inputs and Takeoff, and all built-in checks read OK.
- Council page against the Results tab: every figure agrees to the digit, and the printed columns add up as rounded.
- Council page against Resolution Section 3 (a) to (d): all present for both buildings, one letter-size page, plain language, no mention of cuts. The bar chart and the 25% line are drawn to scale.
- Viewed the Council page and all 12 printed workbook pages: no clipped, overlapping or unreadable content.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
