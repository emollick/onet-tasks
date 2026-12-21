# Analyze ten summer trade promotions

[All jobs](../../../README.md) › [Management](../../README.md) › [Advertising and Promotions Managers](../README.md) › everyday assignment for O\*NET task 3233

> **O\*NET task:** Monitor and analyze sales promotion results to determine cost effectiveness of promotion campaigns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of ten summer grocery promotions made money, recommend repeating, changing or dropping each, and list billings the company did not owe. |
|:---|:---|
| Employer (invented) | Ahtanum Creek Foods, Yakima, WA |
| To hand over | Excel workbook: one-page scorecard, deal workings and billing disputes list |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Trade promo meeting, Tues Nov 10, 2026**
>
> **Ahtanum Creek Foods, Yakima**  
> Present: Wayne Parker, Steven Pruitt, Abebe Alexander, Tiffany Morris. Notes: Grace Reid
>
> - Ten summer deals, five accounts. All billed and closed.
> - Wayne: accounts keep sending us lift numbers. Wants to know which deals made money.
> - Otis Guzman (broker) is here Thurs Nov 19 to book the 2027 calendar. Steven needs a position on every deal before then.
>
> **ACTION: Tiffany, by Mon Nov 16**
>
> Post-event analysis of the ten deals. One Excel workbook.
>
> 1. **Scorecard**, first tab, prints on one page. One line per deal, ranked by ROI, plus a total. Give each a call (repeat, change or drop) and a one-line reason. Where the call is change, give the new terms and the lift it would need to break even. Wayne and Steven will work from this page with Otis.
> 2. **Workings** for each deal behind it, live formulas, so Abebe can trace any number.
> 3. **Disputes** tab: anything an account billed that we didn't owe, with document number, amount and why. Abebe files these by Nov 30.
>
> Rules agreed in the room:
>
> - Base = average of the last 8 clean weeks before the deal, item by item. Clean means that item wasn't on deal or in the 4 weeks after one.
> - Count the 4 weeks after the deal too, up or down.
> - Take off any drop in our other chips (or other salsas) at that account during the deal.
> - Cost = what we were actually billed or gave up on invoices, not what we planned. Disputed amounts stay in until we get them back.
> - ROI = net gain divided by deal cost.
>
> Files in the folder: promo calendar as booked, weekly scan data, invoice lines, deductions and trade bills, 2026 price and cost sheet, Otis's store notes.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Otis\_Guzman\_summer\_deal\_store\_notes.eml](inputs/Otis_Guzman_summer_deal_store_notes.eml) · email, 2 KB
- [deductions\_trade\_bills\_Apr-Oct2026.xlsx](inputs/deductions_trade_bills_Apr-Oct2026.xlsx) · Excel workbook, 8 KB
- [invoice\_lines\_5accts\_Mar-Oct2026.csv](inputs/invoice_lines_5accts_Mar-Oct2026.csv) · CSV table, 114 KB
- [price\_cost\_2026.xlsx](inputs/price_cost_2026.xlsx) · Excel workbook, 6 KB
- [promo\_calendar\_summer2026.xlsx](inputs/promo_calendar_summer2026.xlsx) · Excel workbook, 7 KB
- [scan\_weekly\_5accts\_Apr-Nov2026.csv](inputs/scan_weekly_5accts_Apr-Nov2026.csv) · CSV table, 105 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Summer\_2026\_Deal\_Scorecard.xlsx](output/Summer_2026_Deal_Scorecard.xlsx) · Excel workbook, 222 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tiffany, the workbook is done. Three of the ten deals made money. Together they cost \$30,151 and earned back \$21,419, a loss of \$8,732 (-29% ROI).
>
> | Call | Deal | ROI | Break-even lift on new terms |
> |---|---|---|---|
> | **Repeat** | La Cosecha June chips | 95% | |
> | | Valley Pantry July 4 ad | 25% | |
> | | La Cosecha Fiestas Patrias | 21% | |
> | **Change** | Orchard Street Labor Day ad | -18% | 177% (got 255%) |
> | | Inland Fresh Labor Day endcap | -33% | 75% (got 102%) |
> | | Columbia Bargain BOGO | -48% | 191% (2 for \$8 is untested) |
> | | Inland Fresh June chips | -52% | 41% (got 71%) |
> | **Drop** | Valley Pantry August salsa | -56% | |
> | | Orchard Street Verde demos | -84% | |
> | | Valley Pantry digital coupon | -85% | |
>
> **Before you meet Otis**
> - **The new terms are my proposals.** Wayne and Steven should agree them first. The rates are on the New terms tab; change one and the break-even lift updates on the scorecard.
> - **The BOGO is the hard one.** The buyer wants it twice next year, but we paid \$1.90 on bags that make us \$1.64. If Columbia Bargain won't take 2 for \$8, I'd drop it.
> - **Keep the New terms tab in-house.** It shows the most we could pay and estimates what each account makes. The scorecard also shows our margins and the La Cosecha deals, which aren't Otis's.
>
> **Disputes for Abebe: \$1,604**
> - **Valley Pantry, DM 91377, \$343:** they billed a third week of salsa on a two-week deal.
> - **Inland Fresh, CB-449509, \$875:** they billed endcaps at seven stores that never built one. Get the photos of the 17 built stores from Otis.
> - **Orchard Street, OSG 2391, \$350:** they billed for the 9/2 ad, which never ran.
> - **Inland Fresh, CB-446017, \$36:** this is a shortage taken at full list on cases we appear to have invoiced at \$7.20 off. It isn't a deal cost. Ask for the receiving report first.
>
> **What I assumed**
> - Orchard Street's Labor Day ad is measured on 9/9 to 9/15, when it ran.
> - Two bills had no deal number. I charged DM 90119 (\$750) to the July 4 ad and LC-926 (\$400) to Fiestas Patrias.
> - Margin is list price less variable cost, freight and broker commission, with plant overhead left out.
>
> I couldn't check the late-delivery fines, the coupon redemption count, or most of the unsaleables from the files in the folder.
>
> The workbook is `output/Summer_2026_Deal_Scorecard.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rankings, calls, new terms and disputed bills are right and trace to the records. The known slips are a mislabelled date, a backwards note and a typed-in price; none changes a figure or decision.
- **Nothing** (counts). The rankings, costs, calls and disputed bills follow the agreed rules and match the source files. The known faults are a mislabelled date, a clumsy note and typed-in shelf prices; none changes a figure or decision.
- **Nothing**. All ten deals are costed by the agreed rules, ranked and given clear calls, and the three overbillings on them are caught with evidence. The remaining faults are small wording slips in the back-up tabs that change no figure or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The New terms tab says changing any blue figure updates the break-even lift and the scorecard. Changing the blue shelf price does neither: the scorecard keeps the old price, such as 2 for \$6, because it is typed in. *(does not work)*
2. On the Verde demo tab, the follow-up sales average is labelled 9/8 to 11/3 but also includes the week ending 9/1. The label should start at 9/1. The figure barely changes (89.7 against 89.2 a week) and is not in ROI. *(wording)*
3. A note on the buy-one-get-one tab says Columbia Bargain "was billed" on paid and free bags. It is the other way round: Columbia Bargain billed Ahtanum Creek. The amounts are right. *(wording)*

The verdict: The ranking, profit figures, deal costs and disputed bills all check out against the source files, and the one-page scorecard gives clear calls and new terms. The only faults are two wording slips and a shelf-price input that does not update the scorecard as promised.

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
| What it does best | It ranks all ten deals on correct, traceable numbers and catches every wrong bill, including a \$36 shortage overcharge most people would miss. | It follows every agreed rule, catches the hidden billing errors, and turns the results into clear calls with costed new terms for each deal. | It gets the true profit on all ten deals right, catches every wrongly billed charge, and puts clear calls and terms on one page. |
| What holds it back | Changing the shelf price on the New terms tab does not update the scorecard, though the tab says it will. | Shelf prices in the scorecard's new terms are typed in, so changing them on the New terms tab does not update the page. | Changing the shelf price on the New terms tab does not update the break-even or the scorecard wording, though the tab says it does. |
| Why this grade | The one-page scorecard can go straight into the broker meeting. Costs, baselines and disputes are right, and the new terms are tested from both sides. The known slips are small labels and notes that change no decision. | The profit figures are right and traceable, the one-page summary is ready for the broker meeting, and the disputes are ready to file. It also tests whether new terms suit the retailer. The slips found are trivial. | The figures follow the agreed rules and trace back to the bills. It caught the late-running ad, the unbuilt displays and the extra billed week. The new terms are tested from both sides, and the slips are trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The deal costs, returns, calls, break-even lifts and disputed bills follow the agreed rules and hold up against the source files. The known faults are small labels and a price note; they change no result or decision.
- **Nothing** (counts). I recalculated the margin gained on all ten deals and it matched. Costs tie to the bills, disputes are well supported, and the one-page scorecard answers the question. The known faults are small wording points that change no decision.
- **Nothing**. I recalculated all ten deals from the sales and billing files and every result matched. The calls, new terms and disputes are clear and supported. The known faults are small wording slips that change no figure or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The New terms tab says changing any blue figure updates the break-even lift and the scorecard. Changing the blue shelf price does neither: break-even ignores it, and the scorecard's offer wording is typed in, so it would still show the old price. *(does not work)*
2. On the Verde demo tab, the later-sales average is labelled 9/8 to 11/3, but it covers ten weeks starting with the week ending 9/1. The label should say 9/1 to 11/3. The result barely changes and ROI is unaffected. *(wording)*
3. A note on the buy-one-get-one tab says Columbia Bargain 'was billed' for paid and free bags. It is the other way round: Columbia Bargain billed Ahtanum Creek. The cost itself is counted correctly. *(wording)*

The verdict: The workbook correctly ranks all ten deals, traces every cost to a bill or invoice, catches the overcharges, and gives usable new terms with break-even lifts. Its only faults are two mislabelled notes and a shelf-price input that does not update the scorecard as promised.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It applies every agreed rule with traceable live formulas, catching the slipped ad, the unbuilt endcaps, the over-billed week and the off-invoice overbuy. | It charges each deal its true billed cost, catches every wrong bill, and turns the results into specific terms ready to negotiate. | It catches every billing trap, follows the agreed rules with traceable formulas, and turns the results into clear calls with workable new terms. |
| What holds it back | Changing the shelf price on the New terms tab does not update the break-even lift or scorecard wording, despite the note saying it does. | The one-page scorecard prints in small type, and a few notes and labels on the back tabs are slightly wrong. | The scorecard's text is small and dense when printed, and changing a shelf price does not update the scorecard as the note claims. |
| Why this grade | The profit ranking is right, each deal has a clear call, and the wrong bills are found with evidence. New terms are tested from both sides. The remaining slips are labels and notes that change no decision. | The figures follow the agreed rules and trace back through live formulas. It spots the ad that slipped a week, the unbuilt displays and the overbilled week. The remaining slips change no decision, and few professionals would be this thorough. | The profit figures are sound, the wrongly billed amounts are found with evidence, and each deal has a practical recommendation. The remaining slips are small labels and notes that change no decision. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all ten deals in code from the raw scan, cost sheet, invoice and deduction files (8 clean base weeks by item, 4 weeks after, loss on other chips and salsas, billed cost). Lift, margin, cost, net and ROI match the scorecard. The one gap is \$12 on SU26-04, because the workbook does not net a small gain in party chips against drops in other items. That is a fair reading of the rule.
- Totals: cost \$30,150.85, margin \$21,419, net -\$8,732, ROI -29%. These agree with my figures apart from the same \$12.
- SU26-03 off-invoice: 1,007 cases x \$7.20 = \$7,250.40 on five shipments from 5/29 to 6/26, all inside the booked window. Agrees.
- Disputes: DM 91377 \$343 (686 units in the third week), CB-449509 \$875 (7 stores), OSG 2391 \$350 (ad never ran) and CB-446017 \$36 (5 cases at list against net of off-invoice) all trace to the inputs.
- Looked for missed disputes: every scan-back unit count matches the scan, broker commissions equal 5% of monthly list, and Columbia Bargain Q2 and Q3 unsaleables equal 2% of invoices. Found none.
- Break-even lifts on the new terms recalculated at 177%, 75%, 191% and 41%. They agree with the scorecard, the New terms tab and the message.
- Recalculated the whole workbook in LibreOffice: no cell changed and there were no error values. The Scan, Invoices and Deductions tabs match the input files cell for cell.
- Rendered the pages: the scorecard fits one landscape page and is readable, with nothing cut off or overlapping.
- Checked the message and the notes against Otis's email and the promo calendar. Store lists, dates, slipped ad week and deal terms are right.

Inspector 2:

- Rebuilt all ten deals from the raw scan, invoice, price and deduction files (8 clean base weeks by item, 4 weeks after, drop in other items, billed cost): lift, margin gained, cost, net and ROI all match the scorecard, total -\$8,731.71 on \$30,150.85 (-29.0%)
- Compared the Scan and Invoices tabs cell by cell with the input CSVs: no differences
- Off-invoice cost for SU26-03: 1,007 cases at \$7.20 = \$7,250.40, all shipped 5/29 to 6/26 inside the booked window: correct
- Disputes: DM 91377 \$343, CB-449509 \$875, OSG 2391 \$350 and CB-446017 \$36 all supported by the calendar, scan, invoices and Otis's email; no missed over-billing found
- Commission bills checked at 5% of monthly list, and Columbia Bargain Q2 and Q3 unsaleables at 2%: the 'agrees' notes are true
- Break-even lifts on new terms re-derived: 177%, 75%, 191% and 41% are correct; August salsa 105% and \$0.29 are correct
- Changed inputs and recalculated: recoveries typed on Disputes flow to the deal sheets and scorecard, and a new scan-back rate flows to the terms text and break-even; no formula errors. A changed shelf price does not flow through
- Checked Orchard Street's ad slip against scan retail: \$3.00 only in week ending 9/15, so measuring on 9/9 to 9/15 is right
- Scorecard page image: fits one landscape page, with no cut-off or overlapping text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROI ranking as billed, following the stated rules: SU26-07 about +95%, SU26-01 +25%, SU26-08 +21%, SU26-10 -18%, SU26-04 -33%, SU26-06 -48%, SU26-03 -52%, SU26-02 -56%, SU26-05 -84%, SU26-09 -85%. Method: scan units in deal weeks less 8-clean-week base, plus 4-week after effect, less drop in sister items, times variable margin per unit (list - variable cost - freight - 5% commission, no commission at La Cosecha), against billed cost. The last two are near enough to swap with small method choices.
   - The work **agrees**
2. Net gain by deal, approx.: 01 +\$707; 02 -\$782; 03 -\$3,796; 04 -\$1,725; 05 -\$1,868; 06 -\$2,057; 07 +\$1,380; 08 +\$579; 09 -\$886; 10 -\$284.
   - The work **agrees**
3. Total billed or allowed deal cost \$30,150.85, incremental margin about \$21,419, net about -\$8,732, ROI about -29%. Only three of ten deals paid back.
   - The work **agrees**
4. SU26-03 cost is \$7,250.40, found only on the invoices: 1,007 cases shipped 5/29-6/26 at \$7.20 off-invoice, against 679 cases scanned on deal. About a third was forward buy, so the natural change is to pay on scan. A \$0.40 scan-back would break even near 1.65x base (actual 1.71x); at \$0.60 it would need about 2.26x.
   - The work **agrees**
5. Disputes total \$1,568.00: DM 91377, \$343.00 (686 salsa units for week 8/26-9/1, after the deal ended 8/25); CB-449509, \$875.00 (7 endcaps never built at \$125); OSG 2391, \$350.00 (ad for week of 9/2 that did not run).
   - The work **agrees**
6. SU26-10 ran 9/9-9/15, not 9/2-9/8 as booked, per the broker's notes and scan retail. Recovering the duplicate \$350 ad bill moves ROI from about -18% to about +5%. SU26-04 improves from -33% to about -19% after recovery, still a loss.
   - The work **agrees**
7. SU26-06 BOGO has the highest lift (about 6.6x), but the \$1.90 per unit scan-back exceeds the \$1.64 variable margin on a party bag, so no lift can break even. It also had a deep four-week dip and took sales from 13 oz chips.
   - The work **agrees**
8. Two bills without deal numbers belong in deal cost: DM 90119 (\$750 front-page ad) to SU26-01, and LC-926 (\$400 flyer and radio share) to SU26-08. Commissions, unsaleables, shortages, slotting and spring deals stay out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
