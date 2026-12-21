# Compare energy investment scenarios for laundry plant

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 19964

> **O\*NET task:** Develop alternative energy investment scenarios to compare economic and environmental costs and benefits.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel model comparing five energy investments with a plain boiler replacement on cost and emissions, and recommend one to the Capital Committee. |
|:---|:---|
| Employer (invented) | Coral Reach Linen Service, Miami, FL |
| To hand over | Excel workbook with one-page summary sheet |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **15 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Whoever has the energy desk from Monday  
> **From:** Abigail Mitchell, Sustainability & Energy  
> **Date:** Wednesday, 14 October 2026  
> **Re:** Miami plant energy scenarios, yours to finish
>
> I move to the healthcare accounts team on Monday. This one is open and it's yours.
>
> The plant boiler has to be replaced in FY27. Before we spend that money, the Capital Committee wants to see what else we could invest in at the same time: rooftop solar, wastewater heat recovery, a heat pump, or a mix. Marcus and I settled six scenarios, A to F, with A as the plain boiler swap. Inputs are collected. The model isn't built.
>
> **What I need from you:** one Excel workbook (.xlsx) comparing the five alternatives with A, on cost and on emissions.
>
> - A front sheet that prints on one landscape page: the comparison table, one chart, and your recommendation in a few lines. Denise Patel puts this page straight into the committee pack, so it has to make sense on its own.
> - Behind it: inputs with sources, energy and emissions by scenario, year-by-year cash flows for FY27 to FY47, and Denise's tests.
> - Live formulas throughout. Kwame Tesfaye will change the discount rate and the prices and expects everything to follow, tests included.
>
> Denise's note sets the financial rules and lists what the committee wants to see. The scenario notes have Marcus's engineering numbers. The savings tables in the vendor quotes use the vendors' own prices and volumes, so work from our bills instead.
>
> Due to Denise by Tuesday, 27 October. The committee meets on 5 November.
>
> **Files, in `inputs/`:**
>
> - `Finance_evaluation_basis_2026-10-09.docx`
> - `Scenario_definitions_2026-09-30.docx`
> - `Miami_plant_utility_data_FY25-FY26.xlsx`
> - `Emission_factors_Miami_plant.xlsx`
> - `Quote_boiler_Dunmore_Q26-3318.pdf`
> - `Proposal_solar_Keystrand_KS-2609-114.pdf`
> - `Quote_heat_recovery_Hollis-Brandt_HB-7742.pdf`
>
> Abigail  
> amitchell@coralreachlinen.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Emission\_factors\_Miami\_plant.xlsx](inputs/Emission_factors_Miami_plant.xlsx) · Excel workbook, 10 KB
- [Finance\_evaluation\_basis\_2026-10-09.docx](inputs/Finance_evaluation_basis_2026-10-09.docx) · Word document, 38 KB
- [Miami\_plant\_utility\_data\_FY25-FY26.xlsx](inputs/Miami_plant_utility_data_FY25-FY26.xlsx) · Excel workbook, 17 KB
- [Proposal\_solar\_Keystrand\_KS-2609-114.pdf](inputs/Proposal_solar_Keystrand_KS-2609-114.pdf) · PDF, 6 KB
- [Quote\_boiler\_Dunmore\_Q26-3318.pdf](inputs/Quote_boiler_Dunmore_Q26-3318.pdf) · PDF, 4 KB
- [Quote\_heat\_recovery\_Hollis-Brandt\_HB-7742.pdf](inputs/Quote_heat_recovery_Hollis-Brandt_HB-7742.pdf) · PDF, 5 KB
- [Scenario\_definitions\_2026-09-30.docx](inputs/Scenario_definitions_2026-09-30.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Miami\_plant\_energy\_scenarios.xlsx](output/Miami_plant_energy_scenarios.xlsx) · Excel workbook, 176 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Abigail,
>
> The workbook is done. The Summary sheet prints on one landscape page, ready for Denise. I recommend E: the boiler, the heat exchanger and rooftop solar, at \$2,204,000 in FY27.
>
> E is the only option that reaches the FY31 emissions target within Denise's \$2.3 million. It does not pay for itself. On money alone, C (heat recovery) is the best choice and stays positive in every one of Denise's tests.
>
> | Change from A | B Solar | C Heat recovery | D Heat recovery + heat pump | E Heat recovery + solar | F All three |
> |---|---|---|---|---|---|
> | Total capital, with boiler | \$1,917,600 | \$699,000 | \$1,259,000 | \$2,204,000 | \$2,764,000 |
> | After-tax NPV | -\$327,000 | \$91,000 | -\$277,000 | -\$236,000 | -\$604,000 |
> | Scope 1+2 avoided, 20 years (t) | 5,470 | 4,039 | 7,590 | 9,509 | 13,059 |
> | Reaches FY31 target | No | No | No | Yes | Yes |
>
> **The choice for the committee:** E costs \$327,000 more than C in today's money. That is worth paying if reaching the target protects about \$45,000 a year of customer margin. If the committee does not hold the plant to the target, it should choose C.
>
> **E has little room:**
> - **Budget:** it leaves \$96,000 of the FY27 money. Going more than about 5% over quote on the added equipment means borrowing, so Denise's 15% capital test breaks the limit.
> - **Target:** it clears the target by only 33 t. It misses if the grid factor stays at the FY26 level, or if plant volumes return to FY25 levels.
> - **Tax credit:** missing the 31 December 2027 solar date costs \$365,000.
>
> **Still open:**
> - **Rental boiler:** Dunmore's quote leaves out a rental boiler for the September outage. If one is needed, it comes out of the same \$96,000. Please ask Marcus.
> - **Solar contract:** I found no structural letter in the files, and Keystrand's proposal does not guarantee a finish date. The Summary makes both a condition of signing by 15 January 2027, with C as the fallback.
>
> **For Kwame:** the yellow cells on the Inputs sheet drive everything. FY26 prices come from the bills, with a cell beside each to type in another price. I changed the discount rate, prices and growth rates, and every result, tests included, matched a separate calculation. If a change undercuts the reasons for E, a red warning appears on the Summary. The recommendation itself does not rewrite itself.
>
> I checked the workbook and its printed pages in LibreOffice, not Excel, so look at the Summary print preview before it goes to Denise. My assumptions, and why the vendors' paybacks look so much better than ours, are on the Notes & checks sheet.
>
> The workbook is `output/Miami_plant_energy_scenarios.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation matched the main cost results, and the finance rules are followed. The front page gives a clear, honest recommendation. The wording only misfires if inputs change a lot, and a red warning then appears.
- **Nothing** (counts). An independent rebuild matched the main costs, savings, emissions and test results. The front page gives a clear, honest recommendation. Its fixed wording only misreads under changed assumptions, and a red warning then appears.
- **Nothing**. An independent rebuild matched the main money and emissions figures. The front page is clear and everything Denise asked for is there. The one awkward sentence appears only at much lower discount rates, where a red warning already shows.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The front-page explanation has fixed wording around live numbers. At a 5% discount rate, option E earns about \$11,000, yet the page still says savings do not cover the investment and E is "-\$11,000 worse". A red warning does appear, and the base case reads correctly. *(does not work)*

The verdict: The costs, returns, emissions and tests are all correct and update when inputs change, and the one-page recommendation states its trade-off honestly. The only flaw is that some front-page sentences turn false under changed inputs, though a red warning then appears.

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
| What it does best | A correct, fully live model backs a frank recommendation that admits option E loses money and says when to choose C instead. | It recommends the only option that meets the emissions target within budget, while saying plainly that it loses money and when to choose heat recovery instead. | Correct, fully live model behind a one-page recommendation that openly says the chosen option loses money and explains when to choose the cheaper one instead. |
| What holds it back | Front-page wording is partly fixed, so it can contradict the numbers when the discount rate changes, though a red warning appears. | Some front-page wording is fixed around live numbers, so it reads wrongly if the discount rate drops a lot, though a red warning appears. | The front page is dense, and its fixed wording can read wrongly when the discount rate changes, although a red warning appears. |
| Why this grade | Every figure and test the finance chief asked for is there, correct and live. The one-page summary gives a clear, honest choice with its costs, risks and deadlines. The only slip is wording that lags under changed inputs. | Every figure the finance chief asked for is there, correct and live. The one-page front sheet gives an honest, usable recommendation with risks and deadlines. Extra checks go beyond what most professionals would hand in. | My independent recalculation matched every option's value. Everything finance asked for is there, the tests follow the inputs, and the recommendation is honest about cost, thin budget room and what could go wrong. Few professionals would deliver this much. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the savings and returns independently and they match. The finance rules are followed, the tests update with the inputs, and the front page is clear and candid. The wording gaps would not change the committee's choice.
- **Nothing** (the middle answer). The numbers follow the finance rules and bills, everything recalculates, and the front page gives a clear, honest recommendation with its risks. The 20-year basis is stated behind the front page, and a warning covers changed inputs.
- **Nothing**. I recalculated the savings, returns, emissions and price, capital and tax-credit tests from the bills and quotes, and they matched. The front page stands alone, gives a clear recommendation and admits its costs. The known wording gaps would not change its use.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. State beside the \$45,000, on the front page and in the message, that it must last all 20 years, and add a live-calculated five-year figure of about \$110,000.
- **15 minutes** (counts). Say on the front page and in the message that \$45,000 must be protected every year for 20 years, adding a live-calculated five-year figure of about \$110,000.
- **20 minutes**. State on the front page and in the message that \$45,000 must last all 20 years, add a live five-year figure (about \$110,000), and recheck the one-page print.

### Confirmed mistakes

Mistakes that matter:

1. The front page and message say E beats C if it protects about \$45,000 a year of customer margin, but omit that this must hold for all 20 years. If protection lasted five years, it would need about \$110,000 a year. *(missing)*

Slips that would do no harm:

1. When changed prices or discount rate turn E's return positive, the front page reads "E is -\$212,000 worse than the plain boiler swap" and still says savings do not cover the investment. A red warning does appear, but the sentence should adapt. *(does not work)*

The verdict: The figures are right, the workbook updates when inputs change, and the recommendation states its trade-offs openly. The main flaw is the front page's \$45,000-a-year test for choosing E, which omits that the benefit must last 20 years.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | A correct, fully live model feeds a one-page summary that states plainly what the recommended option costs, gains and risks. | Every return and stress test I recalculated matched, and the one-page summary gives a clear choice with its costs, risks and fallback. | A fully live, correctly built model that gives every measure and test the CFO listed and recommends one option with its costs and risks stated openly. |
| What holds it back | The \$45,000-a-year margin break-even does not say it must hold for all 20 years, which makes option E look easier to justify. | The front page says E needs about \$45,000 a year of protected customer margin but omits that this must last twenty years. | The \$45,000 a year break-even for choosing E never says the margin must be protected for all 20 years, which flatters the recommendation. |
| Why this grade | My independent recalculation matched its savings, returns and tonnes for every option. The front page is committee-ready and honest that the recommended option loses money. The break-even figure needs one added phrase, but the choice remains well explained. | The model follows the finance rules, avoids the vendors' inflated savings and updates when inputs change. It says openly that the recommended option loses money. The missing twenty-year condition needs one added phrase; the results stand. | The numbers follow the finance rules and the company's own bills, the tests update live, and the front page admits E loses money. The unstated 20-year condition needs one added phrase; most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a separate Python model from inputs/ before comparing. Capital, Year 1 savings, payback, NPV, IRR, tonnes, life-cycle, cost per tonne, carbon NPV, NOx and FY31 tonnes all match for B to F.
- Re-ran all of Denise's tests (gas and electricity growth, capital +15%, no credit, flat grid factor). Every NPV, tonnage and FY31 result matches.
- Compared the Bills sheet with the utility file for all 24 months. No differences. The FY26 unit prices with taxes also match.
- Checked the Inputs sheet against the finance note, scenario notes, three quotes and emission factors. No wrong values found.
- Changed the discount rate, price overrides and growth rates and recalculated in LibreOffice. Results and tests followed and matched my separate run.
- Pushed inputs so that the reasons for E fail (4% discount rate, high electricity price, larger budget). The red warning appeared each time.
- Checked the headroom claims: 5.4% overrun, 1.9% a year grid decline, 2,820 t at FY25 volumes, \$365,000 for losing the credit. All correct. Adding the heat pump does close the gap in either case.
- Checked the \$45,000 break-even margin. The arithmetic is right only if the margin is protected every year for 20 years from FY28.
- Printed the workbook to PDF. The Summary fits one landscape page, with nothing clipped or overlapping.

Inspector 2:

- Rebuilt the whole model independently in Python from inputs/: capital, Year 1 savings, payback, NPV, IRR, tonnes, life-cycle, cost per tonne, carbon NPV, NOx and FY31 position all match for B to F.
- Re-ran all seven of Denise's tests: NPV, IRR, 20-year tonnes and FY31 tonnes match the Tests sheet for every alternative.
- Compared all 24 months of electric, gas and hot-water data on the Bills sheet with the source file: no differences. The tax-loaded unit prices are right.
- Checked inputs against the finance note, scenario notes, quotes and emission factors: the values agree.
- Changed the discount rate (3%, 10%), electricity price and gas price and recalculated in LibreOffice: results follow and match my model. There were no error cells, and the warning line appeared when E's NPV turned positive.
- Checked the front-page claims (5% overrun room, \$365,000 credit loss, 1.9% grid threshold, FY25-volume miss, 305 t gap): all reproduce.
- Rendered the Summary: one landscape page, legible, and the chart agrees with the table.
- Checked the \$45,000-a-year break-even: the arithmetic is right only for a level amount over all 20 years, and the page does not say so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FY26 marginal unit charges from the bills, taxes included and fixed charges excluded: electricity \$0.0653/kWh, demand \$21.86/kW-month, gas \$1.0137/therm. (The blended electric cost of about \$0.120/kWh overstates solar savings.)
   - The work **agrees**
2. Capital. Added capital before credit / after the 30% solar credit / total including the \$412,600 boiler: B \$1,505,000 / \$1,053,500 / \$1,917,600; C \$286,400 / \$286,400 / \$699,000; D \$846,400 / \$846,400 / \$1,259,000; E \$1,791,400 / \$1,339,900 / \$2,204,000; F \$2,351,400 / \$1,899,900 / \$2,764,000. Only F exceeds the \$2.3 million uncommitted in FY27; E fits with about \$96,000 to spare, but not with capital 15% higher.
   - The work **agrees**
3. Energy: heat recovery saves about 39,703 therms a year (14,317.3 kgal x 8.34 x 28 F x 95% / 80%); the heat pump adds 46,688 therms saved and uses 260,637 kWh; solar makes 1,080,600 kWh in Year 1. Year 1 net savings before tax and simple payback: B \$57,073, 18.5 years; C \$33,530, 8.5 years; D \$40,074, 21.1 years; E \$90,604, 14.8 years; F \$97,147, 19.6 years.
   - The work **agrees**
4. After-tax 20-year NPV at 8% and IRR: B -\$326,972, 2.5%; C \$90,672, 12.4%; D -\$277,441, 2.3%; E -\$236,300, 5.1%; F -\$604,413, 2.4%. C is the only alternative with a positive NPV. NPV including \$75/t carbon value: B -\$107,827; C \$238,894; D -\$2,335; E \$131,068; F -\$110,161.
   - The work **agrees**
5. Scope 1+2 tonnes CO2e avoided in Year 1 / over 20 years, then life-cycle over 20 years: B 375 / 5,470, 5,884; C 199 / 4,039, 4,859; D 355 / 7,590, 9,117; E 574 / 9,509, 10,744; F 730 / 13,059, 15,001. Net cost per tonne: B \$60; C -\$22; D \$37; E \$25; F \$46. Year 1 NOx cut, lb: B 367; C 131; D 211; E 499; F 578.
   - The work **agrees**
6. FY31 target is 25% below FY25 (3,674 t), so at most 2,755 t. FY31 emissions: A 3,260 t (11.3% down); B 2,923 t (20.4% down); C 3,060 t (16.7% down); D 2,896 t (21.2% down); E 2,723 t (25.9% down); F 2,559 t (30.3% down). Only E and F reach it, and E by under one point. If the grid factor stays at the FY26 level, E falls to 23.3% and misses; F still passes at 27.4%.
   - The work **agrees**
7. NPV under the tests. Gas growth 1%: B -\$326,972; C \$23,384; D -\$423,856; E -\$303,588; F -\$750,828. Gas 5%: B -\$326,972; C \$175,859; D -\$92,080; E -\$151,113; F -\$419,052. Electricity 1%: B -\$408,336; C \$95,264; D -\$233,631; E -\$313,072; F -\$641,967. Electricity 4.5%: B -\$193,919; C \$83,144; D -\$349,255; E -\$110,775; F -\$543,175. Capital +15%: B -\$445,062; C \$57,776; D -\$374,660; E -\$387,287; F -\$819,722. No solar credit: B -\$692,144; C \$90,672; D -\$277,441; E -\$601,472; F -\$969,585. C stays positive in every test and the others stay negative in every test.
   - The work **agrees**
8. Recommendation is a judgement. C is best on money alone. E is the cheapest route to the FY31 target, costing about \$327,000 of NPV more than C, and depends on solar being in service by 31 December 2027. Either can be defended if the trade-off is stated; D and F are hard to support now, and the heat pump can be added later without another outage.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
