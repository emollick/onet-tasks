# Screen charger options for a laptop cart

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 19621

> **O\*NET task:** Investigate green consumer electronics applications for consumer electronic devices, power saving devices for computers or televisions, or energy efficient power chargers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work up bench data on five charger setups for a school laptop charging cart, then recommend one with its yearly energy savings, outlet current and cost. |
|:---|:---|
| Employer (invented) | Fourche Creek Mobile Products, Little Rock, AR |
| To hand over | Word screening report and Excel calculation workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **35 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Kaplan  
> **To:** James Scott  
> **Date:** Monday, April 13, 2026  
> **Subject:** Charger options for the greener CT-30
>
> Hi James,
>
> Edward wrapped up the bench work on the charger options for the CT-30 last week, so this one's ready for you to pick up. We need to settle which charger setup goes in the energy-saving version of the cart. Five options: the adapter we ship today, two 65 W adapters, a 6-port GaN charger, and the 48 V bus idea.
>
> Could you work up his data and write the screening report? It goes to Peggy for product review on the 23rd, and her note says what she's hoping to get out of it. Samuel and Ronald will be reading it too, so keep the first page friendly. After that go as technical as you need to.
>
> Two things to hand over:
>
> 1. The report, in Word. Follow ES-014 for the method, the limits and what goes in it. Charts welcome. Somewhere around five to eight pages feels right.
> 2. The calculation workbook, in Excel, with live formulas where you can, so I can follow a number in the report back to Edward's readings.
>
> Everything's in the folder:
>
> - Edward's bench data (sweeps, cabinet temps, his notes)
> - The dock log from CB07, which is what we're using for every bay
> - Peggy's usage figures, with Henry's quotes on the second tab
> - ES-014 rev C
> - Peggy's note
>
> Pick one and say so. If the answer is that the savings are small, that's fine, I'd rather we say it than have a customer work it out. No need to run anything more on the bench for this. If there's something you'd want tested before we go to production, put it in the report.
>
> End of day Friday would be great, so I have the weekend to read it.
>
> Thanks!  
> Sandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CT30\_charger\_bench\_data.xlsx](inputs/CT30_charger_bench_data.xlsx) · Excel workbook, 16 KB
- [CT30\_usage\_and\_costs.xlsx](inputs/CT30_usage_and_costs.xlsx) · Excel workbook, 7 KB
- [ES-014\_rev\_C\_Energy\_Screening.pdf](inputs/ES-014_rev_C_Energy_Screening.pdf) · PDF, 6 KB
- [Perkins\_greener\_CT-30.eml](inputs/Perkins_greener_CT-30.eml) · email, 1 KB
- [dock\_log\_CB07\_2026-03-24.csv](inputs/dock_log_CB07_2026-03-24.csv) · CSV table, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CT-30\_charger\_calculations.xlsx](output/CT-30_charger_calculations.xlsx) · Excel workbook, 280 KB
- [CT-30\_Charger\_Screening\_Report.docx](output/CT-30_Charger_Screening_Report.docx) · Word document, 378 KB

CT-30\_Charger\_Screening\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CT-30_Charger_Screening_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CT-30_Charger_Screening_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Sandra,
>
> The CT-30 screening report (Word, 7 pages) and the calculation workbook (Excel) are ready.
>
> **My pick is option D, the Harwick 6-port GaN charger, five per cart.** It meets every ES-014 limit and uses the least energy. It also charges all 30 laptops at once from one 15 A outlet, drawing 10.4 A against the 12 A limit. Today's adapter and both 65 W adapters draw 18 to 19 A, so they still need two banks.
>
> **The savings are small, and the report says so.**
>
> | Option D against today's cart | Result |
> |---|---|
> | Energy saved per year | 33.6 kWh (8.7%) |
> | Saved on the electric bill | \$3.63 a year |
> | Our cost per cart | \$77.50 more |
> | Payback | about 21 years, against the 8-year life we quote |
>
> Nearly half the energy saving comes from dropping the sequencer. The case for D is ending the two-bank wait, not the electric bill.
>
> **Brochure:** "Up to 40% less" won't hold. About 80% of the electricity goes into the laptops, so even a perfect charger could save only 20%. We can stand behind "about 8% less electricity than our current CT-30 over a typical school year."
>
> **Before you read it:**
> - **The single-outlet result is calculated.** No full cart has been run. It holds for laptops like CB07, which charge at 36 W, but the cart passes 12 A at about 42 W per laptop. I'd hold the "charges all at once" claim until a full cart is tested; the test list is in section 8.
> - **Option B misses our Required efficiency** (87.3% against 88.0%), even though its label carries the VI mark. Harwick's competitor may ask about that. The report explains how the cable could account for it.
> - **The 48 V bus uses about 9% more energy than today's cart**, because the big supply idles poorly.
>
> **Please confirm:**
> 1. Does every CT-30 we ship have the CC-2 sequencer? I assumed so from Peggy's note and the 18.5 A draw. Without it, the saving drops to 4.8% and the brochure line changes.
> 2. Can Henry requote Harwick at our real volume? His quotes assume 5,000 bays a year, and we shipped about 34,200 in 2025. At about \$99 a charger instead of \$109, D would pay back in 8 years.
>
> Files are in output/:
> - CT-30_Charger_Screening_Report.docx
> - CT-30_charger_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 3 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It picks one charger, admits the saving is small, and its figures trace back to the bench readings. The known slips are in side remarks and a later test; they change neither the choice nor the brochure wording.
- **Nothing** (the middle answer). It picks one charger, answers every question asked, and its figures trace back to the bench readings. The slips are in side remarks and a later test's target; none changes the choice, the costs or the brochure claim.
- **Nothing**. It picks one charger, answers every question the product manager asked, and its figures trace back to the bench readings. The known slips are in side remarks and a later test suggestion; none changes the choice, costs or brochure wording.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In the section 8 test table, change the expected overnight saving to about 6% (roughly 0.1 kWh), and explain that this one-night result supports the 8% yearly claim.
- **15 minutes** (counts). In the Table 7 full-cart test, change the expected one-night saving to about 6% (roughly 1.67 against 1.57 kWh), and explain how that supports the 8% yearly claim.
- **15 minutes**. In the section 8 test table, change the expected overnight saving to about 6%, worked from the workbook's one-night figures, and say it checks the model behind the yearly 8% claim.

**Confirmed mistakes**

Mistakes that matter:

1. The full-cart test tells staff to look for a saving near 8% in one overnight run. That is a whole-year figure; the report's own model predicts about 6% for one night, so a sound cart would seem to fail. *(reasoning or advice)*

Slips that would do no harm:

1. The report says the saving ranges from 7.5% to 9.9% as battery level, weekends and summer storage change. Those limits change one factor at a time, which it does not say; changed together, the range is about 7% to 12%. *(fact or figure)*
2. The brochure table says laptops take 80% of the electricity whatever the charger. That share is true only of today's cart; it is 87% with the recommended charger. The fixed part is the 307 kWh, not the percentage. *(wording)*

The verdict: The report picks the right charger, is honest that the savings are small, and its main figures trace back to the bench readings. Its one significant fault is a proposed overnight test with the wrong target, which could make a good cart look like a failure.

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
| What it does best | Gives a clear pick on a plain first page, admits the saving is small, and backs every number with a traceable live workbook. | The first page picks one charger, admits the saving is small, and gives the real reason to buy: all 30 laptops charge at once. | Page one gives a clear pick, admits the saving never pays back, and answers the outlet and brochure questions with figures traceable to bench readings. |
| What holds it back | The overnight full-cart test uses the yearly 8% saving as its target, when about 6% is what one night should show. | The full-cart test looks for a saving near 8% in one night, when the report's own model predicts about 6%. | The proposed overnight full-cart test uses the yearly 8% saving as its target, when one night should show about 6%. |
| Why this grade | It answers every question the product manager asked, correctly and plainly, and warns where the single-outlet promise could fail. The wrong overnight test target needs a one-line fix and does not affect the choice of charger. | It answers every question asked, in plain language up front, and a live workbook traces the figures to bench readings. The wrong one-night test target needs a quick fix but leaves the choice, costs and brochure claim unchanged. | It picks the right charger, gets the main numbers right, and is frank about the small saving. The live workbook backs it up. The wrong overnight test target needs one line fixed and changes no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It picks one charger, answers every question asked, and its main figures trace back to the bench readings. The slips are small. The single-outlet claim is held until a full cart is tested, and the company limit applies at 115 volts.
- **Nothing** (the middle answer). The pick, savings, costs and outlet current are right and trace to the bench data. The 40-watt wording meets the company's 115-volt rule and is held back until a full cart is tested. Other slips change no decision.
- **Nothing**. The pick, savings, costs and outlet current hold up against the bench data. The faults are small side remarks. The single-outlet claim is already held back until a full cart is tested, so the review can go ahead.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Work out the laptop limit at 108 V (about 39 W), lower the advertised 40 W and related 42 W warnings to suit, and test the cart at that limit.
- **35 minutes** (counts). Work out the safe laptop wattage at 108 V (about 39 W), lower the 40 W claim and related limits throughout, and test the full cart at that load and voltage.
- **35 minutes**. Recalculate the per-laptop limit at 108 V (about 39 W), lower the advertised wattage to fit, test at that wattage and 108 V, and update report, workbook and message.

### Confirmed mistakes

Mistakes that matter:

1. The report suggests advertising single-outlet charging for laptops drawing up to 40 W. At the low 108 V wiring voltage it wants tested, that load draws about 12.2 A, over the 12 A limit. The planned test uses 36 W laptops, so it would not reveal this. *(reasoning or advice)*

Slips that would do no harm:

1. The report says the 8.7% saving ranges from 7.5% to 9.9% as usage changes, without saying only one condition was changed at a time. When conditions change together, the workbook's own formulas give about 7.0% to 11.8%. *(reasoning or advice)*
2. The brochure table says laptops take 80% of the electricity "whatever the charger." That share is true only of today's cart; it is 87% with the recommended charger and 73% with the 48 V system. The energy amount stays fixed, not the share. *(wording)*
3. The workbook says everything except the source figures is a formula, but the what-if cases have the electric rate and weekend days typed in. Changing either on the Inputs tab updates only the base case and leaves the others on old values. *(layout or craft)*

The verdict: The report picks the right charger, with sound figures that trace to the bench data, and says plainly that savings are small. Its main fault is suggesting a 40 W laptop limit for the single-outlet claim, which would overload the outlet limit on low-voltage wiring.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Picks one charger on page one, admits the electric saving is tiny, and explains that single-outlet charging is the real reason to choose it. | It picks one charger on a plain first page, admits the savings are tiny, and backs every figure with a traceable live workbook. | It picks one charger, admits the savings are small, and explains the real benefit in plain language backed by traceable calculations. |
| What holds it back | The suggested "up to 40 W" laptop wording would exceed the 12 A limit at low school voltage, and the planned test would miss it. | The suggested "up to 40 W" laptop wording would exceed the 12 A limit on low-voltage school wiring, and the planned test would miss it. | The suggested "up to 40 W" laptop wording would exceed the outlet limit at low school voltage, and the planned 108 V test would miss it. |
| Why this grade | It answers every question the product manager asked, with sound figures, a traceable workbook and a plain first page. The 40 W wording needs fixing, but that claim is already held until a full cart is tested. | It answers every question asked, gets the main numbers right, rejects the false 40% claim and explains the real benefit. The one notable mistake is in a suggested sales line already held back until testing. | It answers every question the product review has, follows the company standard and gives honest numbers. The 40 W wording needs fixing, but it was held back until a full cart is tested, so little harm follows. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the sweep averages from Edward's good runs (run 3 excluded): average active, 10% and no-load figures for A to E all match the report
- Recomputed the ES-014 4.1, 4.2 and 4.3 limits, including the 45 W formulas: pass and miss verdicts are right, including B failing Required at 87.3% against 88.0%
- Interpolated cart current at the log peak of 36.225 W: 18.5, 19.0, 18.4, 10.4 and 10.6 A all match; D reaches 12 A at 42.0 W a bay
- Ran the 960-minute dock log through each curve independently and scaled it to the year: 385.0, 406.3, 370.2, 351.4 and 418.3 kWh all match; D saves 33.6 kWh, 8.7%
- Rechecked costs, payback, the \$99.31 and \$93.50 price targets, the \$0.29 rate and the \$88,350 figure: all correct
- Compared the Bench data and Dock log tabs cell by cell with the input files: no differences
- Recalculated the whole workbook in LibreOffice: no changed values and no formula errors
- Changed the What-if tab to combine cases: the saving goes outside the 7.5% to 9.9% range the report gives
- Viewed all seven report pages and the workbook page images: charts and tables are readable, captions sit with the right tables, and chart labels match the figures
- Checked coverage against the brief, Peggy's note and ES-014 section 7: pick, reasons against the others, savings, cost, outlet answer, brochure wording and untested items are all there

Inspector 2:

- Rebuilt the sweep means from Edward's data without void run 3. Average active efficiency came to A 88.4%, B 87.3%, C 91.6%, D 92.3%, E chain 89.6%. The 10% and no-load figures also match the report.
- Recomputed the ES-014 4.1, 4.2 and 4.3 limits. The pass, miss and no-limit verdicts are all correct.
- Ran the CB07 log minute by minute through each curve and scaled it to the 178/97/90-day year. Totals are 385.0, 406.3, 370.2, 351.4 and 418.3 kWh, with 306.9 kWh delivered; all match.
- Recomputed cart current at 36.225 W a bay: 18.5, 19.0, 18.4, 10.4 and 10.6 A. Option D reaches 12 A at 42.0 W and draws 14.2 A at full load; all match.
- Recomputed costs, payback (21 and 79 years), the \$99.31 and \$93.50 price points, the \$0.29 rate, \$88,350 and the 4.8% no-sequencer case. All are correct.
- Compared the workbook's Bench data and Dock log tabs with the source files cell by cell. No differences.
- Traced the workbook formulas, named ranges, chart ranges and Checks tab. No broken references or wrong ranges, and the stored results agree with my own calculation.
- Viewed all 7 report pages and the 14 workbook page images. Charts and tables are readable and match the text.
- Checked the deliverables against the brief, Peggy's four questions and ES-014 section 7. Everything asked for is present.
- Tested the brochure range and the 40 W wording outside the cases the report used. Found the small slips listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Average active efficiency (mean of 25/50/75/100% points, good samples, void run 3 excluded): A 0.884, B 0.873, C 0.916, D 0.922-0.923, E whole chain (bulk x module, 30 bays equal load) about 0.896.
   - The work **agrees**
2. ES-014 limits: B fails Required (0.873 &lt; 0.880). A (45 W) passes Required 0.877 but misses Target 0.8885. C and D meet Required and Target on every measure. E meets efficiency targets but fails the no-load target: about 8.2 W per cart against 4.5 W (0.150 W x 30). All pass 75 C (B closest at 73 C).
   - The work **agrees**
3. Cart input current with all 30 bays at the steady 36 W charging load (115 V, 12 A limit): A 18.4 A, B 18.9 A, C 18.3 A, so these need the CC-2 sequencer (about 9.2-9.5 A per bank); D 10.3 A and E 10.5 A can charge all bays at once. The cause is power factor near 0.56 without PFC against about 0.98-0.99 with it.
   - The work **agrees**
4. Yearly cart energy (178 charging sessions of 16 h, 97 full-battery days, 3,584 empty hours, plus 1.8 W sequencer all year = 15.8 kWh for A, B, C): A 385, B 406, C 370, D 351, E 418 kWh. Delivered to laptops is about 307 kWh in every case, so losses are A 78, B 99, C 63, D 44, E 111 kWh.
   - The work **agrees**
5. Recommended option: D, the 6-port GaN charger. It meets all limits, uses the least energy and removes the two-bank wait. C is the runner-up but still needs the sequencer; E uses more energy than today's cart because of standing losses.
   - The work **agrees**
6. Savings of D against today's cart: about 34 kWh and \$3.60 a year at \$0.108/kWh.
   - The work **agrees**
7. Charger cost per cart including the \$41.50 sequencer where needed: A \$467.50, B \$397.00, C \$593.50, D \$545.00, E \$640.00. D adds \$77.50, a payback of about 21 years against an 8-year service life, so it does not pay back on electricity.
   - The work **agrees**
8. Brochure claim: total energy from the wall falls about 8-9% (8.7%), so 'up to 40% less energy' is not supported. Charging-system losses fall about 43%, which may be stated only if worded as losses or wasted energy.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
