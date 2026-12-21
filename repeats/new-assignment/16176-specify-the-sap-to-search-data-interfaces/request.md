**SAP interface for Search: notes from Thursday 12 November 2026**

Present: Carolyn Reid, Stephen Padilla, Priya Banks, Angela Medina, Tammy Dubois (Pricing), you

1. Angela uploads the Merchant Center file by hand each Monday. Prices are wrong by Wednesday. This stops.
2. Four data flows are in scope: item data, price and promo, stock by store and online, and closed equipment quotes back to Google Ads.
3. Stephen will not take new ABAP. The next release is April, and all four flows must be live by 26 February 2027.
4. Price on the site still runs through PI, so price goes first.
5. Stephen builds from what we give him. He wants one method per flow, not a list of options.

**Action item: you, due noon Wednesday 18 November**

Write the interface specification for the four flows. I take it to the Architecture Review Board on Friday the 20th. Hand over two files:

- **Specification, Word, eight pages at most.** Cover what section 8 of IT-STD-117 asks for, for each flow. Show the load arithmetic. Give the build order with dates.
- **Field map, Excel.** One row for every attribute in Angela's requirements, for all four destinations: source system, source field, interface, conversion rule, and what happens when the source is blank. On a second tab, run Stephen's 167 sample items through your map as of 10 November and show the primary product data that results. List the items left out on a third tab, with the reason. Stephen will test his build against these tabs, so the values must be exact.

Use the names and numbers in the attached files. If you assume something, say so where you assume it.

Attached:
- ERP interface register (Stephen)
- IT-STD-117, System Integration Standard
- Search channel data requirements, v3 (Angela)
- SAP sample extract and SAP plant list, 10 November
- Adobe Commerce catalog export, 10 November, and Priya's email on the web side

Carolyn Reid
Director, Digital Marketing
Tule Springs Restaurant Supply
