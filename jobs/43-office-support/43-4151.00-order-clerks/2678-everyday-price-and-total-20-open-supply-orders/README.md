# Price and total 20 open supply orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › everyday assignment for O\*NET task 2678

> **O\*NET task:** Compute total charges for merchandise or services and shipping charges.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out merchandise, shipping, tax and grand totals for 20 open orders at a ceramic supply company, with line pricing and freight detail. |
|:---|:---|
| Employer (invented) | Spring Grove Ceramic Supply, Cincinnati, OH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket #3318: Price out the open orders**  
> **From:** Joan Patterson, Order Desk  
> **To:** Order processing  
> **Opened:** Tuesday, March 10, 2026, 8:20 AM  
> **Due:** End of day today  
> **Copy:** Laura Jordan, Accounting
>
> Morning! We've got 20 orders sitting open from Friday through Monday and none of them have charges on them yet. Can you work them up so each one has its merchandise total, shipping and any extras, tax and a grand total?
>
> Carl has already checked stock and everything is here, so charge all of them as complete. It all goes out Thursday the 12th. The customer info and ship-to's are good too, no need to go back over those.
>
> What I need is one Excel workbook:
>
> - A sheet with one row per order that Laura can post from tomorrow morning. She enters merchandise, shipping/freight, small order charge, tax and total separately, so keep those in their own columns. A total at the bottom of each so she can tie out her batch.
> - The line pricing behind it, every line with the unit price we charged and the extension. People call and ask, and I like to be able to see why they got the price they did.
> - How the shipping came out on each order: weight, how it's going, and what makes up the charge.
>
> Everything is attached: the order export, price list, customer accounts, our charge guide, the freight chart, this week's fuel notice from Tri-Valley, and Minh's quote for Fairmont Glen (that one is order 26-0846).
>
> Call the file order_charges_2026-03-10.xlsx and attach it to this ticket when you're done. No rush before lunch. Thanks a bunch!
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customer\_accounts.csv](inputs/customer_accounts.csv) · CSV table, 4 KB
- [fuel\_surcharge\_notice.eml](inputs/fuel_surcharge_notice.eml) · email, 1 KB
- [open\_orders\_2026-03-10.xlsx](inputs/open_orders_2026-03-10.xlsx) · Excel workbook, 15 KB
- [order\_desk\_charge\_guide.docx](inputs/order_desk_charge_guide.docx) · Word document, 37 KB
- [price\_list\_2026-02.xlsx](inputs/price_list_2026-02.xlsx) · Excel workbook, 16 KB
- [quote\_Q-26-0118\_Fairmont\_Glen.pdf](inputs/quote_Q-26-0118_Fairmont_Glen.pdf) · PDF, 4 KB
- [shipping\_freight\_chart\_2026.pdf](inputs/shipping_freight_chart_2026.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [order\_charges\_2026-03-10.xlsx](output/order_charges_2026-03-10.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joan,
>
> All 20 orders are charged, and the workbook is ready: `order_charges_2026-03-10.xlsx`. I can't attach it to the ticket from here, so please do that from the output folder.
>
> **Batch totals for Laura**
>
> | Merchandise | Shipping/freight | Small order charge | Tax | Total |
> |---|---|---|---|---|
> | 24,486.11 | 5,269.25 | 7.50 | 186.13 | **29,948.99** |
>
> The three sheets are Order charges (for Laura to post from), Line pricing and Shipping. On Line pricing, every line says why it got its price. If you filter to one order, the bottom total shows just that order.
>
> **Charges people may ask about**
> - **26-0846 Fairmont Glen:** I used Minh's quoted prices and the flat 565.00 freight. The two added items came to 138.16 at school price, with no extra freight.
> - **26-0847, 26-0849 and 26-0854:** These move at the next freight weight break because it came out cheaper than their actual weight.
> - **26-0851 Virginia Webb:** The account is taxable, but it delivers to Tennessee, where we aren't registered. No tax charged.
> - **26-0848 Ryan Hall:** He lives in Kentucky but is picking up here, so he gets the 7.8% Ohio rate.
> - **26-0855 East Fork Co-op:** School prices, but taxed because there is no exemption certificate.
> - **26-0853 Blue Ash:** Merchandise is 767.89 after discounts, just over the 750.00 for a free truck stop. If anything comes off this order, check that again.
> - **26-0850 David Snyder:** This is the only small order charge, on 31.30 of merchandise.
>
> **Where I used judgment**
> - **26-0857 Huron Shore (freight collect):** I charged one pallet at 18.00, based on 363 lb.
> - **26-0858 St. Alban:** I read "Loading at gym doors" as where to unload, not a request for inside carry. If they do want it carried in, add 9.00 for 6 boxes of clay.
> - **26-0856 Camp Tall Timbers:** The kiln and vent carry factory freight of 383.00. I sent the furniture kit and the rest from here by ground for 101.00, since the kit is on the Kiln Furniture page and not the factory-direct list.
>
> Fuel is 28.5%, Tri-Valley's rate for a Thursday the 12th pickup. If any motor freight order slips to the next week, its fuel charge will need refiguring.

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

- **Nothing**. I recalculated all 20 orders from the price list, charge guide, freight chart, fuel notice and quote. Every charge and batch total matched to the cent. All three requested sheets are there, clearly laid out and explained.
- **Nothing** (counts). I recalculated all 20 orders from the price list, charge guide, freight chart and quote. Every merchandise, shipping, small order, tax and total figure matched. All three requested sheets are there, clearly explained and ready to post.
- **Nothing**. I recalculated all 20 orders from the price list, charge guide, freight chart, fuel notice and quote. Every price, shipping charge, tax and total matched. The columns and batch totals are ready for Laura to post.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 20 orders are charged correctly, from the 166 line prices through shipping, tax and the \$29,948.99 batch total. Accounting can post from it as it stands, and each line and shipping charge shows how it was worked out. No mistakes were found.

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
| What it does best | All 20 orders are charged correctly, including the tricky freight breaks, and every line and shipping charge carries a plain explanation. | All 20 orders are charged correctly to the cent, including the awkward freight, quote, will-call and tax cases, with a reason beside every price. | Every order is charged correctly, including the hard freight, quote and tax cases, with a plain reason beside each price and shipping charge. |
| What holds it back | The pricing and shipping sheets are very wide, so they print small, and quantity prices are typed in rather than looked up. | The line pricing and shipping sheets are wide and dense, and quantity prices are typed in, so a changed quantity needs a manual recheck. | The line pricing sheet is wide and dense, and quantity prices are typed in, so a changed quantity needs a manual recheck. |
| Why this grade | Most clerks would slip on at least one freight, tax or discount rule across 166 lines. This gets them all right, ties out for posting, and explains each price so Joan can answer callers. | I repriced every line, shipping charge and tax from the source files and everything matched. Accounting can post from it as is, and each price and freight charge is explained. Most clerks would slip somewhere on this batch. | Accounting can post straight from it and the totals tie. It catches traps many clerks would miss, such as cheaper freight weight breaks, the right fuel week and pickup tax, and explains each charge clearly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every line price, order weight and merchandise total matched when recalculated, and shipping and tax follow the company's own rules. The layout suits Laura's posting, totals tie out, and judgment calls are clearly flagged.
- **Nothing** (counts). I recalculated every line price and checked shipping and tax against the price list, charge guide, quote and fuel notice; all agree. Totals tie, accounting can post from it, and the few judgment calls are clearly flagged.
- **Nothing**. I recalculated the prices on all 20 orders and checked weights, shipping and tax against the company's rules; everything matched. Accounting can post from it, totals tie out, and each price and freight charge is explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 20 orders are charged correctly, and every line price, shipping charge, tax amount and batch total matches the price list, freight chart and charge guide. The workbook is ready to post from, explains each price clearly, and has no mistakes worth noting.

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
| What it does best | Every line price and charge follows the company's rules, including the easily missed freight breaks, quote prices and tax exceptions, with a reason beside each. | All 20 orders are charged correctly, including the freight-break, quote, tax and will-call traps, with a plain reason beside every line price. | All 20 orders are charged correctly, and every line and freight charge carries a plain reason that Joan can read to a caller. |
| What holds it back | The line pricing and shipping sheets are wide and dense, and quantity prices are typed in, so a changed quantity needs a manual recheck. | Quantity prices and ground rates are typed in rather than looked up, so a changed order needs rechecking by hand. | The line pricing and shipping sheets are wide and dense, and quantity price columns must be rechecked by hand if a quantity changes. |
| Why this grade | All 20 orders are charged correctly and the totals tie out, so accounting can post straight away. Most clerks would slip on at least one freight, discount or tax rule here, and few would explain each price so clearly. | Every charge I checked against the price list, guide and freight chart holds up. Accounting can post straight from it, and the notes explain the odd cases. Most clerks would miss at least one freight or tax rule. | Prices, freight breaks, fuel, quote terms and tax all follow the company's rules with no error found. Accounting can post straight from it, and judgment calls are flagged. Most clerks would slip on at least one order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Repriced all 166 lines from the price list, price classes, quantity columns and quote Q-26-0118: every item, quantity, unit price and extension matches
- Pounds-to-boxes conversion (26-0843) and old item number C6P (26-0852): both handled correctly
- Recomputed shipping weights, zones, ground rates, pallets, billed weight, next-break linehaul, 28.5% fuel and extras for all 20 orders: all match
- Our truck stop charge and free-stop threshold, inside carry, will call, freight collect and factory freight: all match the chart
- Quote 26-0846: the quoted lines and 565.00 freight match the PDF, and the two added items at school price come to 138.16, which is right
- Small order charge and tax by destination and exemption status, including will call at 7.8% and Tennessee untaxed: all match
- Batch totals 24,486.11 / 5,269.25 / 7.50 / 186.13 / 29,948.99: match my independent calculation
- Traced formulas across the three sheets: ranges cover all rows, and the filtered subtotal on Line pricing works as described
- Checked the figures and statements in the message against the inputs and workbook: all supported
- Viewed page images of all three sheets (pages 1, 2, 5 and 6): readable, with no cut-off or overlapping content
- Requested contents: posting sheet with separate columns and totals, line pricing, shipping breakdown and file name are all present

Inspector 2:

- Repriced all 166 order lines from the price list, account classes, guide rules and quote: every item number, quantity, unit price and extension matched the Line pricing sheet.
- Clay sold by the pound (26-0843: 1,000 lb = 20 boxes) and the old item number (26-0852: C6P = CL-230) were converted correctly.
- Checked quote Q-26-0118 for 26-0846: all ten quoted prices, flat 565.00 freight and the two added items at school price (138.16) are right, and the quote is still good.
- Rebuilt shipping for all 20 orders (zones, weights, pallets, next weight break, minimums, 28.5% fuel, liftgate, limited access, truck stops, inside carry, factory freight, freight collect): all matched.
- Recalculated tax by delivery place and exemption, including will call at 7.8%, Tennessee at no tax, and tax on shipping and the small order charge: all matched.
- Small order charge falls only on 26-0850 (merchandise 31.30): correct.
- Batch totals tie to my own figures: 24,486.11 / 5,269.25 / 7.50 / 186.13 / 29,948.99, and the message states the same.
- Traced formulas: order rows sum from the line and shipping sheets, the Line pricing total is a SUBTOTAL that follows the filter, and there are no hidden rows or columns.
- Compared accounts, customers, POs, dates and ship-to's with the order export and accounts file: no differences found.
- Checked the message's notes on individual orders (next break, 750.00 free stop, 9.00 possible inside carry, kiln and vent 383.00 plus 101.00 ground): all true.
- Looked at page images of all three sheets (pages 1, 2, 5 and 6): readable, with nothing cut off or overlapping. File name and the three requested sheets are as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch totals for the 20 orders (166 lines): merchandise \$24,486.11, shipping/freight with extras \$5,269.25, small order charge \$7.50, tax \$186.13, grand total \$29,948.99.
   - The work **agrees**
2. Merchandise / shipping / small order charge / tax / total by order: 26-0841 1069.42 / 0.00 / 0.00 / 0.00 / 1069.42; 26-0842 126.20 / 46.50 / 0.00 / 10.36 / 183.06; 26-0843 2000.37 / 758.03 / 0.00 / 0.00 / 2758.40; 26-0844 198.40 / 66.00 / 0.00 / 20.62 / 285.02; 26-0845 505.00 / 42.00 / 0.00 / 32.82 / 579.82; 26-0846 3191.66 / 565.00 / 0.00 / 0.00 / 3756.66; 26-0847 584.52 / 361.55 / 0.00 / 73.79 / 1019.86; 26-0848 187.10 / 0.00 / 0.00 / 14.59 / 201.69; 26-0849 1494.24 / 384.23 / 0.00 / 0.00 / 1878.47; 26-0850 31.30 / 10.50 / 7.50 / 2.96 / 52.26; 26-0851 324.44 / 58.50 / 0.00 / 0.00 / 382.94; 26-0852 357.67 / 108.00 / 0.00 / 0.00 / 465.67; 26-0853 767.89 / 0.00 / 0.00 / 0.00 / 767.89; 26-0854 2442.50 / 1059.33 / 0.00 / 0.00 / 3501.83; 26-0855 296.26 / 101.00 / 0.00 / 30.99 / 428.25; 26-0856 4516.88 / 484.00 / 0.00 / 0.00 / 5000.88; 26-0857 1878.32 / 18.00 / 0.00 / 0.00 / 1896.32; 26-0858 289.06 / 30.00 / 0.00 / 0.00 / 319.06; 26-0859 1032.78 / 475.34 / 0.00 / 0.00 / 1508.12; 26-0860 3192.10 / 701.27 / 0.00 / 0.00 / 3893.37.
   - The work **agrees**
3. Motor freight linehaul, fuel at 28.5% (pickup Mar 12): 26-0843 2,823 lb at 18.25 = 515.20 + fuel 146.83 + 2 pallets 36 + limited access 60 = 758.03; 26-0859 1,385 lb at 23.00 = 318.55 + fuel 90.79 + pallet 18 + liftgate 48 = 475.34; 26-0860 621 lb at 36.25 = 225.11 + fuel 64.16 + pallet 18 + liftgate 48, plus factory freight 346.00 on 2 wheels and 2 stools = 701.27.
   - The work **agrees**
4. Three motor shipments are cheaper at the next weight break: 26-0847 (899 lb as 1,000, linehaul 230.00, shipping 361.55), 26-0849 (816 lb as 1,000, linehaul 285.00, shipping 384.23), 26-0854 (4,273 lb as 5,000, linehaul 745.00, 3 pallets, shipping 1,059.33).
   - The work **agrees**
5. 26-0846 Fairmont Glen: quoted items 3,053.50 and quoted flat freight 565.00 per Q-26-0118; the two added items at school price (TL-110 6 x 10.84, TL-167 4 x 18.28 = 138.16); exempt; total 3,756.66.
   - The work **agrees**
6. Our truck: 26-0841 and 26-0853 are over \$750.00 merchandise so no stop charge; 26-0858 pays 30.00; 26-0845 pays 30.00 plus inside carry on 8 boxes of clay 12.00 = 42.00.
   - The work **agrees**
7. Tax applies to seven orders: 26-0842 KY 10.36, 26-0844 OH 20.62, 26-0845 KY 32.82, 26-0847 OH 73.79, 26-0848 will call at the Ohio rate 14.59, 26-0850 KY 2.96, 26-0855 OH 30.99, on merchandise plus shipping and small order charge. 26-0851 is a taxable account delivered to Tennessee, where no tax is collected.
   - The work **agrees**
8. 26-0857 freight collect is charged one pallet only, 18.00. 26-0856 carries factory freight 383.00 on the kiln and vent plus ground 101.00 on 250 lb = 484.00. 26-0850 is the only order with the 7.50 small order charge (merchandise 31.30).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
