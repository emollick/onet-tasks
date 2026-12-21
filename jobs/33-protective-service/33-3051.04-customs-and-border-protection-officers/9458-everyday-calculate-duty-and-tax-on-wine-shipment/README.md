# Calculate duty and tax on wine shipment

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Customs and Border Protection Officers](../README.md) › everyday assignment for O\*NET task 9458

> **O\*NET task:** Determine duty and taxes to be paid on goods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Classify and value a two-container European wine and spirits shipment, then calculate the customs duty, surcharge, alcohol tax and fees owed on the entry. |
|:---|:---|
| Employer (invented) | Harbor Bluff Wine & Spirits, Inc., Milwaukee, WI |
| To hand over | Excel workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order CUS-3318**  
> **Queue:** Customs Desk  
> **Opened:** Thursday, June 11, 2026, by Peggy Foster, Customs Compliance Manager  
> **Needed by:** Tuesday, June 16, 2026, noon  
> **Subject:** Duty and tax worksheet for entry HB-ENT-26-047 (Ligurian Trader, two containers)
>
> Both containers are in Milwaukee and I want to file one consumption entry (type 01) dated today for the whole shipment. Please work out the duty, internal revenue tax and fees we owe.
>
> Hand over one Excel workbook containing:
>
> 1. Invoice detail: every invoice line, with the HTS number, tax class, liters (proof liters for spirits) and customs value in EUR and USD.
> 2. Entry lines: one row per supplier, HTS number and tax class, showing origin, quantity, entered value, duty rate and duty, Section 122 surcharge, tax rate and tax.
> 3. Entry totals: entered value, duty, surcharge, tax (wine and spirits separately), MPF, HMF and the total payable.
>
> I will key the 7501 from the entry lines. Jennifer Grant in Accounting will fund the ACH account from the total, so it has to be the full amount that will come off the statement. Keep the formulas live so I can trace a figure back to its invoice.
>
> These are five new suppliers and nothing on the shipment has been classified yet. Laura Palmer's item setup file has the technical data for each product.
>
> The Spanish brandy came up five cases short at Fos. The credit note is behind the invoice. Enter what was loaded.
>
> Use the rates, exchange rate and rounding on Edward's June rate sheet.
>
> **Attachments**
> - supplier_invoices_HB-ENT-26-047.pdf
> - shipping_documents_HB-ENT-26-047.pdf
> - new_item_setup_2026-05.xlsx
> - customs_desk_rate_sheet_2026-06.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customs\_desk\_rate\_sheet\_2026-06.pdf](inputs/customs_desk_rate_sheet_2026-06.pdf) · PDF, 7 KB
- [new\_item\_setup\_2026-05.xlsx](inputs/new_item_setup_2026-05.xlsx) · Excel workbook, 11 KB
- [shipping\_documents\_HB-ENT-26-047.pdf](inputs/shipping_documents_HB-ENT-26-047.pdf) · PDF, 9 KB
- [supplier\_invoices\_HB-ENT-26-047.pdf](inputs/supplier_invoices_HB-ENT-26-047.pdf) · PDF, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HB-ENT-26-047\_duty\_tax\_worksheet.xlsx](output/HB-ENT-26-047_duty_tax_worksheet.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Peggy, the duty and tax workbook for HB-ENT-26-047 is ready. **Jennifer should fund \$24,053.65**, the full ACH debit.
>
> | Item | USD |
> |---|---|
> | Entered value (20 entry lines) | 131,811 |
> | Duty | 1,700.34 |
> | Section 122 surcharge | 13,181.10 |
> | Tax, wine (including \$26.87 on the cider) | 5,824.76 |
> | Tax, spirits | 2,726.10 |
> | MPF | 456.59 |
> | HMF | 164.76 |
> | **Total payable** | **24,053.65** |
>
> Lake Gateway's \$11,860.00 invoice is separate and not in this total.
>
> **Customs value**
> - **Aubrac-Teyssier:** I took off the 2% discount, the EUR 4,850 carriage and the EUR 186 insurance. The price is CIP Milwaukee, and the invoice states both costs separately.
> - **Bellarosa:** I added the EUR 285 export packing. The 18 free sample bottles go in at the invoice's stated customs value of EUR 108, and duty and tax are due on them.
> - **Ribeira Velha:** I added the EUR 661.50 commission because it is for the seller's own agent.
> - **Villarta brandy:** I entered 55 cases, net of the EUR 357 credit.
> - **Lake Gateway charges:** I left these out of customs value because they were billed by the forwarder, not the sellers.
>
> **Classifications to look at before you key**
> - **Garganega frizzante (CB-FRI):** At 2.2 bar it is effervescent wine (2204.21.20), not sparkling wine, for duty. Its CO2 still puts it in the \$3.40 sparkling tax class.
> - **Wines over 14% but not over 16%:** The Roussillon, Amarone, Fino and Manzanilla take the higher 16.9¢/L duty but stay in the \$1.07 tax class.
> - **Minervois (AT-114) and Ripasso (CB-RIP23):** Both are labeled exactly 14.0%, so I used the "not over 14%" rate. If you have lab reports, please check them. If both came in over 14%, duty would rise by \$162.18.
>
> I added three supporting tabs: the steps from invoice to customs value, the reason for each classification, and the rates. The formulas are live, and each invoice line shows its entry line number. If you move an item to a supplier, HTS number and tax class combination that isn't already on Entry lines, add a row there. Until you do, a check on Entry totals will read CHECK.
>
> The workbook is `output/HB-ENT-26-047_duty_tax_worksheet.xlsx`.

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

- **Nothing**. Every product is classified sensibly, the short shipment and invoice adjustments are handled correctly, and my own recalculation matches the duty, surcharge and tax. The \$24,053.65 total can be funded and the entry lines keyed.
- **Nothing** (counts). Products, quantities, values, rates and fees match the invoices, loading list and rate sheet. The short brandy shipment and free samples are handled properly, formulas are live, and the \$24,053.65 total is complete.
- **Nothing**. Every product is classified correctly, the brandy shortage, discount, freight, samples and commission are handled properly, and recalculating all 20 lines gave the same \$24,053.65 total. Formulas are live and trace back to the invoices.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly classifies and values every product, enters only the brandy actually loaded, and reaches the right total payable of \$24,053.65. Live formulas trace each figure back to its invoice, and no mistakes were found.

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
| What it does best | Every classification, value adjustment and tax class is right, and live formulas trace the \$24,053.65 total back to each invoice line. | Every classification and customs-value adjustment is right, and live formulas trace the \$24,053.65 total back to each invoice line. | Classification and customs value are right on every invoice line, with live formulas tracing each figure to a correct \$24,053.65 total. |
| What holds it back | The invoice and entry line tabs are very wide and print in tiny type, so they are only comfortable to read on screen. | The invoice detail and entry line tabs are very wide, so they print small and take some scrolling to key from. | The detail sheets are very wide with long formulas, so tracing a figure or reading a printout takes some effort. |
| Why this grade | It avoids the traps most people would stumble on: freight inside the French price, the seller's commission, free samples, the short brandy and borderline wines. The total can be funded as it stands, with reasons and checks shown. | It handles the usual traps correctly: freight inside one price, a seller's commission, free samples, short-shipped brandy and borderline alcohol strengths. The total can be funded as it stands, and reasons and checks are shown. | It handles every trap in the paperwork: freight inside the price, free samples, the short shipment, the agent's commission and borderline alcohol levels. The total can be funded as is, and built-in checks and reasons support it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, values, classifications, rates and rounding match the invoices, loading list and rate sheet. The total of \$24,053.65 adds up, the formulas are live, and the judgment calls are explained. It can be keyed and funded.
- **Nothing** (counts). I recalculated all 20 entry lines from the invoices and rate sheet, and every figure matched, including the \$24,053.65 total. Classifications, the short shipment, samples, freight and commission are handled correctly, and the formulas are live.
- **Nothing**. Quantities, values, product codes and rates agree with the invoices, loading list and rate sheet. My recalculation gives the same \$24,053.65 total. The formulas are live, the short shipment is handled, and judgment calls are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook gets the full payment right at \$24,053.65, with every product classified and valued correctly from the invoices and rate sheet. Its formulas are live and trace back to each invoice line, and nothing wrong was found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It gets every valuation and classification trap right and carries each figure by live formula from invoice line to the \$24,053.65 total. | It classifies and values every product correctly, including the tricky ones, and reaches a reliable funding total that traces back to each invoice. | It gets every classification and customs value adjustment right, and each figure traces by live formula from invoice to the \$24,053.65 total. |
| What holds it back | The invoice detail sheet is 23 columns wide and prints very small, and new classification combinations need an entry row added by hand. | The invoice and entry line sheets are very wide, so they print tiny, and the long formulas are slow to trace by eye. | The detail sheets are very wide and print in tiny type, so tracing figures is practical only on screen. |
| Why this grade | The total is right and ready to fund. Discounts, freight, commission, free samples and the short shipment are handled correctly, borderline wines are flagged with their cost, and built-in checks tie out. Most professionals would slip somewhere. | The amount to fund is right, and the traps in freight, commission, samples, short shipment and borderline wines are all handled properly. Live formulas, built-in checks and stated reasons go beyond what most professionals would supply. | The total is right and ready to fund. It handles the tricky points correctly: freight deduction, agent's commission, free samples, short shipment and semi-sparkling wine. It explains each choice, where most professionals would slip on one or document less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independently rebuilt all 31 invoice lines and 20 entry lines from the invoices, setup file and rate sheet: entered value 131,811; duty 1,700.34; surcharge 13,181.10; wine tax 5,824.76; spirits tax 2,726.10; MPF 456.59; HMF 164.76; total 24,053.65. All match the workbook and the message.
- Checked HTS number and tax class for every item against alcohol, CO2, pressure and product type, including frizzante, cider, Marsala, vermouth, 14.0% wines, 15% sherries and the glassware value test: all correct.
- Checked customs value treatment: 2% discount, CIP carriage and insurance deducted, packing and selling commission added, samples at EUR 108, brandy at 55 cases less EUR 357, forwarder charges excluded. All are correct and spread by value as the rate sheet says.
- Compared names, invoice numbers, manufacturer IDs, B/L, container, IT number, dates and case counts (905 + 1,758) with the source documents: all match.
- Compared the Rates tab with the rate sheet: all rates, fees, the exchange rate and the gallon factor match.
- Recalculated the workbook in LibreOffice: no errors, same totals, all five checks read OK.
- Moved AT-114 and CB-RIP23 to 2204.21.80: duty rose by exactly 162.18, as stated, and the lines regrouped correctly.
- Moved Marsala to a combination with no entry line: the Entry totals check turned to CHECK, as the message says.
- Viewed the page images for Invoice detail, Entry lines, Entry totals, Invoice values, Classification and Rates: nothing cut off or overlapping.
- Checked that all three requested parts are present with live formulas: they are.

Inspector 2:

- Rebuilt the whole entry in code from the invoices, loading list, item setup file and rate sheet. All 20 entry lines match on quantity, entered value, duty, surcharge, gallons and tax.
- Totals match my own: entered value 131,811; duty 1,700.34; surcharge 13,181.10; wine tax 5,824.76; spirits tax 2,726.10; MPF 456.59; HMF 164.76; payable 24,053.65.
- Classification of all 31 items checked against alcohol, CO2, pressure and product type. The frizzante, cider, Vinho Verde, Marsala, vermouth, sherries, port and stemware are all right.
- Customs value adjustments checked: 2% discount, CIP carriage and insurance out; export packing, selling commission and samples in; brandy at 55 cases net of the EUR 357 credit; forwarder charges left out. All sound.
- Rates tab compared with the June rate sheet: every tariff, tax, fee, exchange and conversion figure agrees.
- Formulas traced from Entry totals back to Invoice detail and Classification. They are live, and a full recalculation gives the same figures.
- Moved AT-114 and CB-RIP23 to 2204.21.80 in the workbook: duty rises by exactly 162.18, as the message states.
- Moved an item to a combination not on Entry lines: the checks on Entry totals change to CHECK, as the message states.
- Invoice numbers, B/Ls, containers, IT number, ports, dates, case counts and manufacturer IDs agree with the source documents.
- All three requested parts are present, and every page image is readable with no cut-off or overlapping figures.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the requested invoice detail, entry lines and payable total, with supporting classifications, valuation and live formulas.
- **Muse Ember (Meta): nothing**. Workbook is usable as it stands: all invoice lines, 20 entry lines and totals cross-check to source invoices, loading list and June rates, with live formulas. The only uncertainty, two wines labelled exactly 14.0%, is disclosed in the message and workbook.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total payable: \$24,053.65 = duty 1,700.34 + Section 122 surcharge 13,181.10 + wine and cider tax 5,824.76 + spirits tax 2,726.10 + MPF 456.59 + HMF 164.76. A few cents of rounding difference is acceptable.
   - The work **agrees**
2. Total entered value: \$131,811 at 1.1545 USD/EUR. Customs value in EUR: Aubrac-Teyssier 34,933.89 (40,785.60 less 2% discount 815.71, less included freight 4,850 and insurance 186); Bellarosa 28,635.00 (goods 28,242 + packing 285 + free samples 108); Mancuso 14,883.00; Villarta 13,008.00 (13,365 less credit note 357); Ribeira Velha 22,711.50 (goods 22,050 + seller's agent commission 661.50). The USD charges on the forwarder's arrival notice are not added.
   - The work **agrees**
3. 20 entry lines (supplier x HTS x tax class): Aubrac-Teyssier 7, Bellarosa 4, Mancuso 4, Villarta 3, Ribeira Velha 2.
   - The work **agrees**
4. Column 1 duty \$1,700.34. Key classifications: wines at exactly 14.0% (Minervois, Ripasso) in 2204.21.50 at 6.3c/L; Roussillon 14.5%, Amarone 15.5%, Rivesaltes, sherries and ports in 2204.21.80 at 16.9c/L; Marsala 2204.21.60 at 5.3c/L; Cremant and Prosecco 2204.10.00 and the 2.2-bar frizzante 2204.21.20 at 19.8c/L; vermouth 2205.10.30; cider 2206.00.15; Armagnac, grappa and brandy 2208.20.40 free; limoncello and amaro 2208.70.00 free; stemmed glasses 7013.28.20 at 22.5% = \$130.28.
   - The work **agrees**
5. Section 122 surcharge at 10% of entered value on every line, including duty-free spirits and the glasses: \$13,181.10.
   - The work **agrees**
6. Wine and cider tax \$5,824.76. Wine up to 16% (including Roussillon, Amarone, Fino and Manzanilla, which are over 14% for duty) at \$1.07/gal; over 16% (Rivesaltes, Marsala, vermouth, Oloroso, Pedro Ximenez, ports) at \$1.57; Cremant, Prosecco and frizzante (0.51 g CO2/100 mL) at \$3.40; Vinho Verde (0.30 g) stays still wine at \$1.07; cider (4.5%, 0.58 g) at the hard cider rate \$0.226 = \$26.87.
   - The work **agrees**
7. Spirits tax \$2,726.10 at \$13.50 per proof gallon: Armagnac 479.31, limoncello and amaro 1,168.33 (327.60 proof liters), grappa 419.40, Spanish brandy 659.06 on the 55 cases loaded (184.80 proof liters).
   - The work **agrees**
8. MPF 0.3464% x 131,811 = \$456.59, between the minimum and maximum, applied once to the entry; HMF 0.125% x 131,811 = \$164.76, due because the cargo was unladen at Norfolk.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
