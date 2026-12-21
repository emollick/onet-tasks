# Estimate a container shop's welding cost savings

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products](../README.md) › everyday assignment for O\*NET task 11261

> **O\*NET task:** Compute customer's installation or production costs and estimate savings from new services, products, or equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what welding costs a container maker today, what new wire and piped gas would cost, the installed cost, and the payback. |
|:---|:---|
| Employer (invented) | Penn Treaty Industrial Gases, Philadelphia, PA |
| To hand over | Excel workbook with a one-page customer summary and live working sheets |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Richards, District Sales Manager <drichards@penntreatygases.com>  
> **To:** Minh Powell <mpowell@penntreatygases.com>  
> **Date:** Monday, June 15, 2026, 8:12 AM  
> **Subject:** FW: Metal-cored and microbulk, need the dollars
>
> Minh,
>
> This one is yours. Please build the savings estimate for Wissinoming as one Excel workbook, following SG-12. Make the first sheet a single printed page that Carlos can hand to Linda. Put the working sheets behind it, with live formulas, so their people can follow the numbers.
>
> Your survey, Vernon's trial report, Cheryl's price and installation sheet, twelve months of invoices and SG-12 are attached.
>
> I need it by end of day Wednesday, June 17. I'll look it over and send it to Carlos on Thursday.
>
> Donna
>
> ---
>
> **From:** Carlos Vega, Plant Manager, Wissinoming Container Works  
> **To:** Donna Richards  
> **Date:** Friday, June 12, 2026, 3:47 PM  
> **Subject:** Metal-cored and microbulk, need the dollars
>
> Donna,
>
> The trial went well and Ronald's crew wants the new wire. Before our capital meeting on the 23rd I need it in dollars for Linda Walker, our controller.
>
> What does welding cost us now, for the year and per unit on each of the five products? What would it cost with the metal-cored wire and the piped 90/10? What do we spend in total to get it installed, and when do we get that back?
>
> Linda wants wire and gas kept apart from labor, because hours only turn into cash if we cut Saturdays. Show payback and three-year net three ways: wire and gas only, with half the labor savings, and with all of it.
>
> Use \$43.75 an hour, loaded. Payroll shows 25,900 welder hours for June through May. Plan on the same volume next year.
>
> On our side, the mason wants \$7,850 for the pad and bollards, and the electrician wants \$900 for the outlet. All 13 welders would do four hours of training.
>
> Carlos

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MB-26-0388\_price\_and\_installation\_sheet.pdf](inputs/MB-26-0388_price_and_installation_sheet.pdf) · PDF, 7 KB
- [SG-12\_savings\_estimate\_guide.docx](inputs/SG-12_savings_estimate_guide.docx) · Word document, 38 KB
- [WT-26-0614\_weld\_trial\_report.pdf](inputs/WT-26-0614_weld_trial_report.pdf) · PDF, 6 KB
- [Wissinoming\_weld\_survey\_2026-06-03.xlsx](inputs/Wissinoming_weld_survey_2026-06-03.xlsx) · Excel workbook, 13 KB
- [acct\_418807\_purchases\_Jun25-May26.csv](inputs/acct_418807_purchases_Jun25-May26.csv) · CSV table, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Wissinoming\_savings\_estimate\_2026-06-17.xlsx](output/Wissinoming_savings_estimate_2026-06-17.xlsx) · Excel workbook, 66 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Donna,
>
> The Wissinoming workbook is ready, built to SG-12. The first sheet is the one-page printout for Linda. The working sheets behind it have live formulas, and the twelve months of invoices are included.
>
> **Cost for the year**
>
> | | Today | After | Change |
> |---|---|---|---|
> | Wire | \$74,400 | \$99,700 | +\$25,300 |
> | Gas | \$75,000 | \$31,200 | -\$43,800 |
> | Labor, if all 3,300 freed hours come off the payroll | \$1,096,900 | \$952,100 | -\$144,800 |
> | Total | \$1,246,300 | \$1,083,000 | -\$163,300 |
>
> **Payback on \$47,200 installed** (\$36,200 to us, \$11,000 on their side)
>
> | | Wire and gas only | Plus half the labor | Plus all the labor |
> |---|---|---|---|
> | Annual savings | \$18,500 | \$90,900 | \$163,300 |
> | Payback | 30.6 months | 6.2 months | 3.5 months |
> | Three-year net | \$8,300 | \$225,500 | \$442,700 |
>
> Cost per unit for all five products is on the same page. Against the records, modeled wire is 3% under what they bought and modeled hours are 3% under payroll. Gas bought runs 17% over the model, inside the usual 10% to 25%.
>
> **Settle before Thursday**
> - **Which stations weld the two 7 ga joints on the FL-6 (runner and pocket gusset)?** The survey puts the 12 ga front-load bodies at stations 13 and 14, which stay on solid wire, and everything else at 1 to 10. I read that as putting these two joints on metal-cored. Please have Ronald confirm.
> - **If they are welded at 13 or 14**, change the pick list on the Inputs sheet to "Solid" and every sheet updates. Wire and gas savings become \$21,300 with payback in 26.6 months. With all the labor, payback is 3.9 months. The Checks sheet shows both cases.
>
> **Where Linda may push**
> - **Cash only is thin.** Wire costs more, and the page shows it going up. Gas carries that case.
> - **Cleaning time rests on one comparison.** A little over half the freed hours come from one pair of floors and one welder. The footage matches the survey, but it is still a single test.
>
> I left the weekly cylinder truck's stop charge out of both sides because it doesn't change. Tips, nozzles, discs and anti-spatter are listed as possible extras with no dollars. Cheryl's prices expire July 31.
>
> The file is `output/Wissinoming_savings_estimate_2026-06-17.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reworked the yearly costs, savings and installed cost from the source files, and they match. The one-page summary answers every question asked. The "within 3%" wording (really 3.2%) changes no decision.
- **Nothing** (counts). The one-page summary answers every question the customer asked, and the figures trace back to the survey, trial, invoices and price sheet. Saying "within 3%" when the gap is 3.2% is a rounding slip that changes no decision.
- **Nothing**. The figures follow the company guide and match the survey, trial, price sheet and invoices. The one-page summary answers every question the customer asked. Calling a 3.2% gap "within 3%" is harmless rounding and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary page says the model comes "within 3%" of the 25,900 payroll hours. The actual gap is 3.2%, so it should say "about 3%" or "within 4%". No cost, saving or payback figure changes. *(wording)*

The verdict: The estimate answers every question asked, on one clear page backed by live working sheets, and its costs, savings and payback figures hold up when recalculated from the source files. The only flaw is a harmless \"within 3%\" where the gap is 3.2%.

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
| What it does best | Every cost, saving and payback figure follows the company guide and traces through live formulas to the survey, trial, invoices and price sheet. | Every cost, saving and payback figure follows the company guide correctly, traces through live formulas, and lands on one page a controller can use. | Correct figures built joint by joint in live formulas, checked against invoices and payroll, with cash savings kept clearly apart from labor on one page. |
| What holds it back | The one-page summary is dense with small type, and it says "within 3%" for an hours gap that is really 3.2%. | The one-page summary is dense with small print, and it rounds a 3.2% payroll-hours gap to "within 3%". | The one-page summary is dense, and it does not say that the station assumption for two FL-6 joints moves cash payback by four months. |
| Why this grade | It answers every question on one page, keeps cash apart from labor, shows wire cost rising, avoids the usual calculation traps and tests its one uncertain assumption. The only slip is a harmless rounding phrase. | It answers all of the plant manager's questions on one page, keeps cash apart from labor, and shows wire cost rising. It avoids the usual calculation traps and tests its one uncertain assumption. The only slip is trivial wording. | It answers every question the plant manager asked on one printable page, follows the company guide, and backs each number with traceable working sheets. The only confirmed error is a harmless rounding phrase. Most reps would slip somewhere that matters. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated costs, savings and payback from the survey, trial, invoices and price sheet, and they match. The first page answers the customer's questions on one sheet. The one open assumption is flagged and follows the survey.
- **Nothing** (counts). The figures follow the company guide and match the survey, trial, prices and invoices. The first page answers every question Carlos asked. The one open assumption follows the survey, and its alternative is already worked out.
- **Nothing**. I recalculated the main figures from the source files and they match. The front page answers every question Carlos asked, follows the company guide, and states its one assumption about two joints openly, with the alternative worked out.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook answers every question the plant asked, on one clear printed page backed by live formulas, and its figures match the survey, trial, invoices and price sheet. It keeps cash apart from labor and flags its one uncertain assumption. No mistakes were found.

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
| What it does best | Every headline figure recomputes from the source files, and live formulas carry it from weld survey to a one-page summary that shows wire cost rising. | Every figure follows the company guide, ties back to survey, trial and invoices through live formulas, and fits on one clear page. | Every figure follows the company guide and traces by live formula from survey, trial and invoices to a one-page summary that keeps cash apart from labor. |
| What holds it back | The summary page is dense with small notes, and the question of which stations weld two joints is left for Donna to settle. | The summary page is dense with small print, and the single-test basis for cleaning savings appears only in the message, not on Linda's page. | The summary page is dense with small notes, and the single-test basis for the cleaning savings is told to Donna but not to Linda. |
| Why this grade | I rebuilt the costs, installation price and paybacks from the source files and they matched. It follows the company guide, keeps cash apart from labor, and flags the one open question with its dollar effect. | It answers every question the plant asked with correct numbers, avoids the traps in the source files, shows wire cost rising honestly, and flags the one assumption to confirm. Most experienced reps would slip somewhere. | The costs, installed price and three payback cases are right and traceable. It shows wire cost rising, checks the model against records, and flags one unclear welding location with its dollar effect. Most professionals would slip somewhere here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent model from the survey, trial, price sheet, invoices and SG-12: wire \$74,430 to \$99,731, gas \$75,024 to \$31,213, labor \$1,096,872 to \$952,104. All match the workbook.
- Trial rates and efficiencies pooled over three runs (A 7.507 lb/hr and 91.94%, B 10.814 and 95.05%, C 4.766 and 92.80%): match.
- Operating factor 520/1,800 = 28.89%; hours saved 1,574 arc plus 1,735 cleaning = 3,309: match, and the new arc hours are not divided by the old operating factor.
- Invoices sheet compared with the CSV on all 329 lines: no differences. Net 1,236 spools, 1,060 cylinders and 1,104 rent months, credits included; current prices \$61.30 and \$9.10 used.
- All 44 weld schedule rows compared with the survey: no differences. Measured legs used, patterns and sides handled correctly, row formulas consistent.
- Installed cost checked against the rates and piping plan: 106 ft main including the 14 ft rise, 288 ft branch, 14 drops, 10 feeder kits, \$36,160 plus \$11,025 = \$47,185. Correct.
- Payback and three-year net for all three cases (30.6, 6.2 and 3.5 months; \$8,346, \$225,499 and \$442,652): match.
- Per-unit costs for all five products, today and after, with gas spread on each side's own arc hours: match to the dollar.
- Record checks: wire -2.9%, hours -3.2%, gas bought +16.7% over the model. Correct and shown in the workbook.
- Switched the FL-6 pick list to Solid and recalculated: every sheet followed, giving \$21,267, 26.6 months and 3.9 months, as the message and Checks sheet say.
- Summary checked against SG-12 section 8: cash kept apart from labor, wire shown going up, unmeasured extras listed without dollars, sources and expiry stated, called an estimate, rounding as required.
- Rendered the workbook and looked at the page images: the Summary fits one printed page, with no cut-off text, ### or error values.
- Figures and claims in the message checked against the workbook and inputs: all agree.

Inspector 2:

- Rebuilt the model in code from the survey, trial, price sheet and invoices. Wire \$74,430 to \$99,731, gas \$75,024 to \$31,213 and hours 25,071 less 3,309 saved all match the workbook.
- Pooled trial rates and efficiencies (A 7.507 lb/hr, 91.94%; B 10.814, 95.05%; C 4.766, 92.80%) match.
- Compared all 44 weld schedule rows with the survey and found no differences. Pattern, sides and thickness logic are correct.
- Compared all 329 invoice lines with the CSV and found no differences. The spool credit and the 4 returned cylinders are netted, and current prices (\$61.30, \$9.10, \$62.04) are used.
- Checked the pipe runs against the plan: 106 ft main including the 14 ft rise, and 288 ft branch. With 14 drops and 10 feeder kits, the installed cost of \$47,185 is right.
- Payback (30.6, 6.2 and 3.5 months) and three-year net (\$8,346, \$225,499 and \$442,652) follow SG-12 and recalculate correctly.
- Per-unit costs for all five products trace to the working sheets. Small rounding differences are disclosed on the page.
- Record checks are right: wire -2.9%, hours -3.2%, gas bought 16.7% over the model.
- Switched the FL-6 pick list to Solid and recalculated. The sheets update, and results match the message: \$21,300, 26.6 months and 3.9 months.
- Viewed the page images. The summary fits one page and is legible, and nothing overlaps or is cut off on the working sheets shown.
- Checked the message's claims against the workbook and found them all supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Annual welding cost today is about \$1,246,300: labor \$1,096,900 (25,071 hours at \$43.75), wire \$74,400 (52,787 lb at \$1.41), gas \$75,000 (1,060 net cylinders at \$61.30 plus 1,104 cylinder-months at \$9.10). Arc hours are 7,243 and the pooled operating factor is 520/1,800 = 28.9%.
   - The work **agrees**
2. Annual welding cost after the change is about \$1,083,000: labor \$952,100 (21,762 hours), wire \$99,700 (40,652 lb metal-cored at \$2.08 plus 10,762 lb solid at \$1.41), gas \$31,200 (208,327 cf of 90/10 including 5% loss, plus tank fee, CO2 cylinder rent and 12 stops).
   - The work **agrees**
3. Pooled trial rates are A 7.51 lb/h at 91.9% efficiency, B 10.81 lb/h at 95.1%, C 4.77 lb/h at 92.8%. Only flat and horizontal joints on 10 ga and heavier change wire: 38,640 of 48,627 lb deposited. Vertical and 12 ga joints stay on solid wire with no labor or wire change.
   - The work **agrees**
4. Annual savings are \$18,500 in cash (wire up \$25,300, gas down \$43,800) and \$144,800 in labor (3,309 hours: 1,574 arc and 1,735 cleaning), \$163,300 in all.
   - The work **agrees**
5. Installed cost is \$47,185: \$36,160 on the installation sheet (106 ft of main including the 14 ft rise, 288 ft of branch, 14 drops, 10 feeder kits, lump sums), \$8,750 for the customer's pad and outlet, and \$2,275 for 52 training hours.
   - The work **agrees**
6. Payback and three-year net: cash only 30.6 months and \$8,300; cash plus half the labor 6.2 months and \$225,500; cash plus all labor 3.5 months and \$442,700.
   - The work **agrees**
7. Cost per unit today and after: RO-20 \$857 and \$728; RO-30 \$989 and \$846; RO-40 \$1,121 and \$963; FL-6 \$381 and \$347; SDH-2 \$243 and \$209. Gas is spread by arc hours.
   - The work **agrees**
8. Checks against records: modeled wire 52,787 lb against 54,384 lb bought (2.9% under); modeled hours 25,071 against 25,900 on payroll (3.2% under); gas bought 355,100 cf against 304,199 cf modeled at 42 cfh (16.7% over, inside the usual range).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
