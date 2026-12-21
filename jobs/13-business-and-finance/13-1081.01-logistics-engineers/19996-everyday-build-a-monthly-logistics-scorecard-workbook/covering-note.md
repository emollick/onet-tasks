Denise, the workbook is ready and set to August. It has the Scorecard, Trend, Miss list, Definitions and Loading steps you asked for. I added a Checks tab that flags a bad load.

**What August shows (95.2% means percent of orders, lines or shipments unless noted)**

| Measure | Clinic | Feedlot & Dairy | Retail |
|---|---|---|---|
| Shipped on schedule | 91.2 Red | 90.8 Red | 93.2 Yellow |
| Delivered on time | 87.2 Red | 90.1 Yellow | 90.0 Yellow |
| Line fill | 94.2 Yellow | 91.6 Red | 94.4 Yellow |
| OTIF | 73.4 Red | 70.6 Red | 71.8 Yellow |
| Cold chain pass | 94.8 Red | 97.5 Yellow | 93.4 Red |
| Logger capture | 92.5 Yellow | 91.5 Yellow | 90.0 Yellow |
| Freight, % of net sales | 6.03 Yellow | 2.31 Green | 5.26 Yellow |
| Claims per 1,000 lines | 7.5 Red | 10.8 Red | 10.1 Red |

- **August is the first month with any red.** It has 11 reds; June and July have none.
- **Short lines are the main cause of OTIF misses.** Of 1,174 orders promised in August, 326 missed. Of those, 225 were short, 97 left the DC late and 35 were late in transit. 31 were both late and short.

**To confirm before 29 September**
1. **Did orders 518844 (Feedlot & Dairy) and 520450 (Clinic) really never ship?** They are still open with no shipment on file, so they count as misses.
2. **Can the carrier give delivery dates for orders 519649 (Clinic) and 520466 (Retail)?** They shipped on time, but with no delivery date they count as late.
3. **Will any open August claims be denied?** Six of the 38 counted are still open. If both Clinic ones are denied, Clinic claims go from red to yellow.
4. **Should sample shipments count in cold chain and logger capture?** The Targets sheet says so only for freight. I included them because OPS-014 puts a logger on every refrigerated shipment. Leaving them out changes one status: Clinic's June cold chain goes from yellow to green.

**Late orders:** if an order left late, I put the lateness on the DC, whatever the carrier did afterward.

**For Opal**
- She pastes nine sheets into the yellow tabs, picks the month and reads Checks. The other tabs are protected, without a password.
- Earlier months can move a little with each load, as late claims and delivery dates come in.
- It holds 12,000 orders and 40,000 lines. December needs about 9,300 and 31,600 at current volume.

**Testing:** every Trend figure and all 326 August misses match a separate calculation from the raw files. A made-up full load through December also matched. I tested in LibreOffice, not Excel, so please open it once in Microsoft 365 and print the Scorecard before it goes out.

The workbook is `output/Logistics_Scorecard_2026.xlsx`.
