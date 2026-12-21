# Calculate duties on six July wine shipments

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Customs Brokers](../README.md) › everyday assignment for O\*NET task 15942

> **O\*NET task:** Calculate duty and tariff payments owed on shipments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the duty, tariffs, excise tax and customs fees a Connecticut wine importer owes on six July shipments, down to the cost per case. |
|:---|:---|
| Employer (invented) | Trumbull & Rowe Bonded Warehouse Co., Hartford, CT |
| To hand over | Excel workbook with a funding summary and six shipment tabs |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Palmer, Director of Import Operations, Nepaug Wine & Spirits Imports  
> **To:** Matthew Padilla, Customs Desk, Trumbull & Rowe Bonded Warehouse Co., Hartford  
> **Cc:** Kelly Herrera; Gary Cooper  
> **Date:** Monday, July 6, 2026, 8:14 AM  
> **Subject:** Duty, tax and fees on our six July entries
>
> Matthew,
>
> Six shipments entered or entering July 2 to 9. I need to know exactly what we owe Customs on each one.
>
> Please send one Excel workbook:
>
> - Front page: one row per shipment, with entered value, regular duty, Section 122, excise on spirits, excise on wine, MPF, HMF and total owed, then a grand total. Gary funds from this page, so it has to print on one sheet.
> - One tab per shipment: every SKU on the invoices, showing how you got from invoice price to entered value, the rate and quantity behind each charge, and the total for the line. Leave the formulas live.
> - On those same lines, duty, tax and fees per case. Kelly loads that number into our item costs.
>
> Attached: the supplier invoices, and Kelly's workbook with the arrivals list and item master. The HTS numbers in the item master are the ones your desk confirmed in January, so use them as they stand. I've also attached the rate sheet Angela Gordon sent me this morning so we are all on the same numbers.
>
> Two things so you don't have to ask. We are not on excise deferral, so tax is due with the entry. Work it at the full rates; we claim the craft beverage credits from TTB ourselves afterwards. The free Toscana Rosso samples on the Italian load are coming in with everything else and need a line too.
>
> I need it by noon Tuesday. Gary moves the money Wednesday.
>
> Christine
>
> Christine Palmer  
> Nepaug Wine & Spirits Imports, LLC  
> 48 Old Mill Lane, Canton, CT 06019  
> cpalmer@nepaugimports.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NWS-2631\_Strathallan\_SKD-70416.pdf](inputs/NWS-2631_Strathallan_SKD-70416.pdf) · PDF, 42 KB
- [NWS-2632\_AltosDeQuilmo\_000418.pdf](inputs/NWS-2632_AltosDeQuilmo_000418.pdf) · PDF, 36 KB
- [NWS-2633\_Corvoisier\_2026-0229.pdf](inputs/NWS-2633_Corvoisier_2026-0229.pdf) · PDF, 45 KB
- [NWS-2634\_Valdibranca\_FE-0487.pdf](inputs/NWS-2634_Valdibranca_FE-0487.pdf) · PDF, 33 KB
- [NWS-2635\_Arreal\_EXP26-338.pdf](inputs/NWS-2635_Arreal_EXP26-338.pdf) · PDF, 32 KB
- [NWS-2636\_Aubrivet\_26-1193\_and\_Fonremy\_0612.pdf](inputs/NWS-2636_Aubrivet_26-1193_and_Fonremy_0612.pdf) · PDF, 81 KB
- [Nepaug\_July\_arrivals\_and\_item\_master.xlsx](inputs/Nepaug_July_arrivals_and_item_master.xlsx) · Excel workbook, 12 KB
- [TrumbullRowe\_beverage\_rate\_sheet\_Jul2026.xlsx](inputs/TrumbullRowe_beverage_rate_sheet_Jul2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Nepaug\_July\_2026\_duty\_tax\_fees.xlsx](output/Nepaug_July_2026_duty_tax_fees.xlsx) · Excel workbook, 53 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christine,
>
> The workbook is ready. **The six entries come to \$77,257.70 owed to Customs.** The front page prints on one sheet for Gary.
>
> | Shipment | Entered value | Total owed |
> |---|---|---|
> | NWS-2631 Strathallan | \$76,571 | \$17,939.19 |
> | NWS-2632 Altos de Quilmo | \$37,200 | \$6,524.18 |
> | NWS-2633 Corvoisier | \$34,386 | \$3,716.80 |
> | NWS-2634 Valdibranca | \$88,897 | \$15,078.92 |
> | NWS-2635 Arreal | \$48,402 | \$7,326.38 |
> | NWS-2636 Aubrivet / Fonrémy | \$196,226 | \$26,672.23 |
> | **Total** | **\$481,682** | **\$77,257.70** |
>
> **Please watch or confirm**
> - **NWS-2636 must be entered by Friday, July 10.** Its entry date is the 9th, and the Section 301 suspension on EU wine and spirits covers entries only through the 10th. If the vessel slips, more duty could apply. The rate sheet gives no rate for it, so I have not priced it.
> - **NWS-2631 depends on its July 2 entry date.** The UK suspension ended July 3.
> - **Corvoisier air freight:** I took the €2,960 shown on the invoice out of the entered value. That is allowed only if it is the actual freight cost, so please have them confirm it. If it can't come out, you would owe about \$360 more.
>
> **How I treated the less obvious items**
> - **Exchange rates:** These follow the date the goods left the country of export. Corvoisier flew July 2, so it takes the third-quarter euro rate. The other euro invoices and the sterling invoice take second-quarter rates.
> - **Entered value:** Arreal's ocean freight and insurance come out. Valdibranca's pallets and packing and Fonrémy's wooden cases go in. Fonrémy's 3% discount comes off because it was earned before shipment.
> - **Chile:** There is no regular duty or MPF under the free trade agreement. Section 122, excise and HMF still apply.
> - **Fees:** Corvoisier pays no HMF because it came by air. MPF on NWS-2636 is capped at \$651.50 for the whole entry.
> - **Toscana Rosso samples:** The four cases owe \$30.04, or \$7.51 a case, based on the €36 per case customs value on the invoice.
>
> **For Kelly:** The number to load is the shaded last column on each shipment tab. It has four decimals so that cases times the rate comes back to the line total within two cents. It covers Customs charges only and is before any craft beverage credit.
>
> Invoice totals and case counts match the invoices and the arrivals list. I added a Rates tab, copied from Angela's sheet, which the formulas read from. The totals don't include brokerage, freight, trucking or storage.
>
> The file is `output/Nepaug_July_2026_duty_tax_fees.xlsx`.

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

- **Nothing**. Every line was recalculated from the invoices and rate sheet, and the amounts agree. The funding page fits one sheet, formulas are live, per-case costs are there, and the free samples have their own line.
- **Nothing** (counts). Every invoice line is there, and prices, exchange rates, deductions, tax rates and fee limits match the supplied papers. Totals agree with the invoices, the front page prints on one sheet, and per-case costs are ready to load.
- **Nothing**. Every product line is there, the amounts agree with the invoices and rate sheet, and the one-page summary adds up. Freight, discounts, samples, exchange dates and fee limits are handled correctly, so money can be moved from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly shows \$77,257.70 owed on the six entries, with a one-page funding summary, live formulas and a per-case cost for every product. Values, rates and fees match the invoices and rate sheet, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every shipment's charges are right, with live formulas tracing each line from invoice price to entered value, charges and cost per case. | Every charge on all six entries is right, with live formulas tracing each invoice price through to entered value, tax and cost per case. | Every charge on all 55 lines recomputes to the cent, with the right exchange quarter, freight deductions, discount and packing spreads for each shipment. |
| What holds it back | Shipment tabs are 32 columns wide and print small across two pages, so the line workings are tiring to follow on paper. | Shipment tabs are very wide, and the front page does not mention judgment calls such as the different exchange rate on the air shipment. | The shipment tabs are 32 columns wide and split across printed pages, and the summary says little about the valuation choices behind the figures. |
| Why this grade | The \$77,257.70 total holds up. It handles exchange dates, included freight, the discount, free samples, olive oil weight and fee limits correctly, where many working brokers would slip on at least one. The funding page prints on one sheet. | It avoids the usual traps: freight inside prices, exchange-rate quarter, fee cap, Chile exemptions, olive oil weight and free samples. Totals tie to the invoices, and the one-page summary can be funded from directly. | I recalculated all six entries independently and every total matched, including the \$77,257.70 to fund. It avoids the traps most people would slip on, keeps formulas live, reconciles to each invoice, and prints the summary on one page. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every shipment from the invoices and rate sheet, and all six totals and the \$77,257.70 grand total match. The front page prints on one sheet, formulas are live, and per-case figures are ready to load.
- **Nothing** (counts). I recalculated all 55 product lines from the invoices and rate sheet, and every charge and the \$77,257.70 total matched. The front page prints on one sheet, formulas are live, and per-case figures are ready to load.
- **Nothing**. Every product, price, rate and quantity matches the invoices and rate sheet, the totals add up, the formulas are live, and the front page prints on one sheet. The message clearly flags the few date and freight points to watch.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly works out what is owed on all six shipments, \$77,257.70 in total, with live formulas, a one-page summary and a usable cost per case. The figures match the invoices and rate sheet, and no mistakes were found.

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
| What it does best | Every line, fee and total recalculates to the cent from the invoices and rate sheet, with live formulas and built-in checks against the invoices. | Every less obvious item is handled correctly: exchange quarter, freight deductions, packing, discount, samples, fee cap and Chile exemption, all with live formulas and checks. | Every charge on all 55 product lines recomputes correctly, including the tricky exchange-rate quarter, freight deductions, samples and fee cap. |
| What holds it back | The shipment tabs are very wide, so each charge sits far from its item and prints small across two pages. | Shipment tabs are very wide at 32 columns, so they are small in print and take some scrolling to follow. | The shipment tabs are very wide, with 32 columns in small type, so tracing one line across two printed pages takes effort. |
| Why this grade | An independent recalculation matched all six totals and the \$77,257.70. It handles the traps correctly: exchange quarter, freight, discount, samples and fee cap. It also warns about deadlines that could raise the bill. | The amounts owed are right on all six entries, every line can be traced to its invoice, and the one-page summary is ready to fund from. The message also flags deadline and freight risks many brokers would miss. | I recalculated all six shipments and matched every total to the cent. The funding page prints on one sheet, formulas are live, per-case costs are ready to load, and the message flags the real deadline and freight risks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all six entries independently from the invoices, item master and rate sheet: entered value, duty, Section 122, excise, MPF, HMF and totals all match to the cent, including the \$77,257.70 grand total
- Compared every SKU line for cases, pack, ml, ABV, HTS, entered value, duty, Section 122, excise, line total and per-case figure: no differences and no SKU missing
- Exchange rates by date of export: Corvoisier (left July 2) at Q3 1.1712, the other euro invoices and the sterling invoice at Q2: correct
- Freight and insurance deductions, pallets and packing, 3% discount and wooden cases spread by value within the right invoice: correct
- Olive oil duty on filled bottle weight, 982.8 kg at 5 cents = \$49.14: correct
- Vermouth Rosso (16.5%) and the ports and Madeira taxed at \$1.57, Vermouth Bianco (15%) at \$1.07: correct
- Chile entry has no duty or MPF but carries Section 122 and HMF, the air shipment has no HMF, and MPF on NWS-2636 is capped at \$651.50: correct
- Toscana Rosso samples: \$30.04 for four cases, \$7.51 a case: correct
- Message claims checked: about \$360 extra if the Corvoisier freight stays in (I get \$358.70), July 10 is a Friday, and per-case figures multiply back within two cents: all true
- Recalculated the workbook in LibreOffice: every stored value matches, no formula errors, and line formulas are live
- Summary print setup and page image: landscape, one page, all requested columns and the grand total readable

Inspector 2:

- Rebuilt all six entries in code from the PDFs, item master and rate sheet before comparing: every charge column and entry total matched, and the grand total matched at \$77,257.70.
- Checked all 55 SKU lines for cases, pack, ml, ABV, HTS and price against invoices and item master: no differences. The invoice extensions also tie.
- Exchange rates: Q2 applies to June departures and Q3 (1.1712) to Corvoisier, which left on 2 July. Correct.
- Entered value: Arreal freight and insurance and Corvoisier air freight are deducted, Valdibranca and Fonrémy packing added, Fonrémy 3% discount taken. All are spread by value within the right invoice.
- Excise classes: proof gallons for spirits, ports and Madeira at \$1.57, Vermouth Rosso (16.5%) at \$1.57, Bianco (15%) at \$1.07, sparkling at \$3.40, oil none. Correct.
- Olive oil duty: 90 x 12 x 0.91 kg = 982.8 kg x 5 cents = \$49.14. Correct.
- Fees: no MPF on the Chile FTA entry, no HMF on the air shipment, and one \$651.50 MPF cap on NWS-2636. Correct.
- Line shares of MPF and HMF add back exactly to the entry fee. They differ from simple rounding by a cent at most.
- Traced formulas: they are live, read from the Rates tab, and the Rates tab matches the supplied rate sheet. The Summary links point to the right total cells.
- Message claims: the \$360 air freight effect works out at \$358.69, samples at \$30.04, 10 July 2026 is a Friday, and per-case rates return line totals within two cents. All hold.
- Rendered the workbook: the Summary prints on one landscape page, the other pages are readable, and there are no clipped or ### cells.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grand total owed on all six entries: \$77,257.70 on entered value of \$481,682 (regular duty 2,741.15; Section 122 48,168.20; spirits excise 11,338.07; wine excise 12,939.72; MPF 1,511.45; HMF 559.11). Differences of a few dollars from rounding choices are immaterial.
   - The work **agrees**
2. NWS-2631 Scotland: entered value \$76,571 (GBP 57,592.80 at Q2 rate 1.3295); regular duty free; Section 122 7,657.10; spirits excise 9,921.14 at \$13.50 per proof gallon (liters / 3.785412 x ABV x 2); MPF 265.24; HMF 95.71; total \$17,939.19.
   - The work **agrees**
3. NWS-2632 Chile: entered value \$37,200; regular duty free and no MPF under SPI CL, but Section 122 3,720.00 still applies; wine excise 2,757.68; HMF 46.50; total \$6,524.18.
   - The work **agrees**
4. NWS-2633 Burgundy by air: CPT price less EUR 2,960 air freight, converted at the Q3 rate 1.1712 because the goods left France on 2 July; entered value \$34,386; duty 29.97; Section 122 3,438.60; wine excise 129.12; MPF 119.11; no HMF on air cargo; total \$3,716.80.
   - The work **agrees**
5. NWS-2634 Italy: goods EUR 76,263.60 plus 640.00 packing plus 144.00 free samples at 1.1538; entered value \$88,897; duty 1,094.71 (olive oil 49.14 on 982.8 kg including bottles); Section 122 8,889.70; spirits excise on grappa 404.42; wine excise 4,271.03 (16.5% vermouth at \$1.57, 15% vermouth at \$1.07); MPF 307.94; HMF 111.12; total \$15,078.92.
   - The work **agrees**
6. NWS-2635 Portugal: CIF EUR 47,212.80 less freight 4,850 and insurance 412 = 41,950.80 at 1.1538; entered value \$48,402; duty 608.48; Section 122 4,840.20; wine excise 1,649.54 (port and Madeira at \$1.57); MPF 167.66; HMF 60.50; total \$7,326.38.
   - The work **agrees**
7. NWS-2636 France, two invoices on one entry: EUR 88,335.00 plus 81,734.13 (after 3% discount and 310 packing) at the Q2 rate; entered value \$196,226; duty 1,007.99; Section 122 19,622.60; spirits excise 1,012.51; wine excise 4,132.35; MPF capped at 651.50 for the entry; HMF 245.28; total \$26,672.23.
   - The work **agrees**
8. Per-case charge examples: Champagne Brut Reserve NV (FR-2001) about \$38.53; Chianti Classico (IT-1042) \$10.71; Highland Single Malt 12 YO (GB-4010) \$31.32; Cabernet Maule (CL-6001) \$5.70; free sample Toscana Rosso (IT-1095) \$7.51.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
