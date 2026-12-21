# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Warehouse system evaluation.xlsx

[Open the file](output/Warehouse%20system%20evaluation.xlsx) · Excel workbook, 54 KB

**Sheet: Summary**

| Warehouse system evaluation: Brevik, Corrigan, Larkspur |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Shiretown Provision Co.  \|  RFP 2026-07  \|  For the leadership meeting, October 29, 2026  \|  Every figure on this tab is a formula |   |   |   |   |   |   |   |
| Scores |   | Out of 100 |   |   | Counted in the total |   |   |
| Part | Share | Brevik | Corrigan | Larkspur | Brevik | Corrigan | Larkspur |
| Fit to requirements | 0.4 | 95.9052 | 82.1121 | 77.3707 | 38.3621 | 32.8448 | 30.9483 |
| Demo | 0.2 | 84 | 71 | 63.75 | 16.8 | 14.2 | 12.75 |
| Five-year cost | 0.2 | 49.8614 | 54.9186 | 100 | 9.9723 | 10.9837 | 20 |
| References | 0.1 | 85 | 71.25 | 68.75 | 8.5 | 7.125 | 6.875 |
| Implementation and support | 0.1 | 80 | 40 | 80 | 8 | 4 | 8 |
| Total score | 1 |   |   |   | 81.6344 | 69.1536 | 78.5733 |
| Place on points |   |   |   |   | 1 | 3 | 2 |
| Must-haves not available |   |   |   |   | 0 | 0 | 1 |
| Still in the running? |   |   |   |   | Yes | Yes | Knocked out |
| Recommended |   |   |   |   | Brevik, highest score still in the running |   |   |
| Money and dates |   |   |   |   |   |   |   |
|   |   | Brevik | Corrigan | Larkspur | Brevik, if June 7 | Corrigan, if late |   |
| First-year cost, 2027 |   | 307068 | 302540 | 215915 | 307068 | 302540 |   |
| Room left in the \$315,000 budget |   | 7932 | 12460 | 99085 | 7932 | 12460 |   |
| Cost in 2028 |   | 71119.4 | 60330 | 20564 | 71119.4 | 60330 |   |
| Cost in 2029 |   | 73253 | 60330 | 21098.6 | 73253 | 60330 |   |
| Cost in 2030 |   | 75450.6 | 62865 | 21654.5 | 75450.6 | 62865 |   |
| Cost in 2031 |   | 77714.1 | 62865 | 22232.7 | 77714.1 | 62865 |   |
| Five-year cost |   | 604605 | 548930 | 301465 | 604605 | 548930 |   |
| Go-live used here |   | 2027-09-13 | 2027-05-10 | 2027-04-12 | 2027-06-07 | 2027-09-13 |   |
| Weeks to spare before the next busy period |   | 8 | 5 | 9 | 1 | 8 |   |
| Savings a year at full rate |   | 193829 | 193829 | 193829 | 193829 | 193829 |   |
| Five-year savings |   | 799544 | 864153 | 880306 | 848001 | 799544 |   |
| Five-year savings less cost |   | 194939 | 315223 | 578841 | 243396 | 250614 |   |
| Payback year |   | 2030 | 2029 | 2028 | 2029 | 2030 |   |
| How to read this. Larkspur is cheapest and pays back first, and is about three points behind on score. It is out because its handhelds do not work without a signal (E02, a must-have) and Larkspur will not commit to a date. Brevik has the highest score, and all twelve must-haves. |   |   |   |   |   |   |   |
| The Brevik column uses a go-live of September 13, 2027, not the June 7 in its proposal, because June 7 leaves one week before the summer peak. The vendors' own dates are used for the other two. The two right-hand columns show Brevik on June 7, and Corrigan if it slipped seven weeks as it did at … |   |   |   |   |   |   |   |
| Blue figures on the other tabs are typed from the folder. Black figures are formulas. |   |   |   |   |   |   |   |

**Sheet: Fit**

| Fit to requirements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor answers from the tables in the proposals. "Scored" switches to what we saw wherever the Demo tab lists a difference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Brevik |   |   |   | Corrigan |   |   |   | Larkspur |   |   |
| ID | Area | Requirement | M / W | Weight | Proposal | Scored | Points | Points x weight | Proposal | Scored | Points | Points x weight | Proposal | Scored | Points |
| R01 | Receiving and putaway | Scan a GS1-128 case label at receipt and fill item, lot and use-by or pack date from the one scan | M | 5 | S | S | 4 | 20 | S | C | 3 | 15 | C | C | 3 |
| R02 | Receiving and putaway | Catch weights recorded at receipt, scanned from the label or keyed | M | 5 | S | S | 4 | 20 | C | C | 3 | 15 | S | S | 4 |
| R03 | Receiving and putaway | Receive against the Larkspur PO with over, short and damage reasons | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| R04 | Receiving and putaway | Print a pallet license-plate label at the dock | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | C | C | 3 |
| R05 | Receiving and putaway | Directed putaway by temperature zone (dry, cooler, freezer) | W | 3 | S | S | 4 | 12 | C | C | 3 | 9 | C | C | 3 |
| R06 | Receiving and putaway | Trailer and product temperature recorded against the receipt | W | 2 | S | S | 4 | 8 | N | N | 0 | 0 | N | N | 0 |
| I01 | Inventory control | Live on-hand by bin, lot and date | M | 5 | S | S | 4 | 20 | S | S | 4 | 20 | S | S | 4 |
| I02 | Inventory control | First-expired-first-out allocation, with minimum days left by customer (schools, nursing homes) | M | 5 | S | S | 4 | 20 | C | C | 3 | 15 | C | C | 3 |
| I03 | Inventory control | Cycle counts by ABC class and zone without shutting the building | M | 4 | S | S | 4 | 16 | S | S | 4 | 16 | S | S | 4 |
| I04 | Inventory control | Put a lot on hold and release it, with reason and name | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| I05 | Inventory control | Short-dated product list, days set by category | W | 4 | S | S | 4 | 16 | S | S | 4 | 16 | C | C | 3 |
| I06 | Inventory control | Allergen storage rules (no nuts above open produce, etc.) | W | 2 | C | C | 3 | 6 | N | N | 0 | 0 | N | N | 0 |
| I07 | Inventory control | Two sites with in-transit stock, Houlton to Fort Kent | W | 3 | C | C | 3 | 9 | S | S | 4 | 12 | S | S | 4 |
| P01 | Picking and loading | Scan-checked case picking that blocks a wrong item or wrong lot | M | 5 | S | S | 4 | 20 | S | S | 4 | 20 | S | S | 4 |
| P02 | Picking and loading | Catch weight taken by the case at pick and passed to the invoice | M | 5 | S | S | 4 | 20 | X | X | 2 | 10 | S | S | 4 |
| P03 | Picking and loading | Pick path by zone, with one order split across zones and brought back together at the dock | W | 4 | S | S | 4 | 16 | C | C | 3 | 12 | N | N | 0 |
| P04 | Picking and loading | Broken-case picking (eaches) | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| P05 | Picking and loading | Scan to truck in reverse stop order | W | 4 | S | S | 4 | 16 | X | X | 2 | 8 | N | N | 0 |
| P06 | Picking and loading | Shorts and substitutions recorded at the shelf | W | 3 | S | C | 3 | 9 | S | S | 4 | 12 | S | S | 4 |
| T01 | Tracing and reporting | Lot trace both ways, supplier receipt to customer invoice, in one query | M | 5 | S | S | 4 | 20 | S | C | 3 | 15 | S | S | 4 |
| T02 | Tracing and reporting | Trace records exported to a sortable spreadsheet (FDA requests) | M | 4 | S | S | 4 | 16 | C | C | 3 | 12 | S | S | 4 |
| T03 | Tracing and reporting | Standard reports: inventory accuracy, fill rate, pick rate by person | W | 4 | S | S | 4 | 16 | S | S | 4 | 16 | S | C | 3 |
| T04 | Tracing and reporting | Reports e-mailed on a schedule | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | C | C | 3 |
| T05 | Tracing and reporting | We can build and change our own reports | W | 2 | C | C | 3 | 6 | S | S | 4 | 8 | X | X | 2 |
| E01 | Systems | Two-way interface with Larkspur ERP 9: items, POs, sales orders, receipts, shipments, adjustments | M | 5 | C | C | 3 | 15 | X | X | 2 | 10 | S | S | 4 |
| E02 | Systems | Handhelds keep working when the connection drops and catch up after (freezer aisles 14-16, Fort Kent) | M | 4 | S | S | 4 | 16 | S | S | 4 | 16 | N | N | 0 |
| E03 | Systems | Runs on standard Android devices we own | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| E04 | Systems | Single sign-on with Microsoft 365 | W | 2 | X | X | 2 | 4 | S | S | 4 | 8 | C | C | 3 |
| E05 | Systems | Permissions by role, and a log of who adjusted what | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| E06 | Systems | Daily backup, and all our data back in a usable format if we leave | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| V01 | Vendor support | Phone support during night shift (4:00 pm to 12:30 am Eastern) | M | 4 | S | S | 4 | 16 | X | X | 2 | 8 | X | X | 2 |
| V02 | Vendor support | Vendor on site for go-live, at least five days | W | 3 | S | S | 4 | 12 | S | S | 4 | 12 | S | S | 4 |
| Total weight, and points x weight |   |   |   | 116 | 445 |   |   |   | 381 |   |   |   | 359 |   |   |
| Most possible (4 x total weight) |   |   |   | 464 | 464 |   |   |   | 464 |   |   |   | 464 |   |   |
| Fit score out of 100 |   |   |   |   | 95.9052 |   |   |   | 82.1121 |   |   |   | 77.3707 |   |   |
| Must-haves answered N |   |   |   |   | 0 |   |   |   | 0 |   |   |   | 1 |   |   |
| Committed in writing to deliver before our go-live? |   |   |   |   | n/a |   |   |   | n/a |   |   |   | No |   |   |
| Meets the must-have rule? |   |   |   |   | Yes |   |   |   | Yes |   |   |   | No, knocked out |   |   |
| Answers scored S / C / X / N |   |   |   |   | 26 / 5 / 1 / 0 |   |   |   | 19 / 7 / 4 / 2 |   |   |   | 17 / 8 / 2 / 5 |   |   |
| Fit score if we had taken the proposals at their word |   |   |   |   | 96.5517 |   |   |   | 84.2672 |   |   |   | 78.2328 |   |   |
| Larkspur E02, from their proposal: "Store-and-forward is planned for Release 10, now targeted for late 2027. This is a plan and not a commitment to deliver." Under the August rule, a must-have answered N with no written commitment knocks the vendor out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fit by area, share of possible points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Area |   |   |   | Weight | Brevik |   |   |   | Corrigan |   |   |   | Larkspur |   |   |
| Receiving and putaway |   |   |   | 21 | 1 |   |   |   | 0.75 |   |   |   | 0.7738 |   |   |
| Inventory control |   |   |   | 26 | 0.9519 |   |   |   | 0.875 |   |   |   | 0.8365 |   |   |
| Picking and loading |   |   |   | 24 | 0.9688 |   |   |   | 0.7708 |   |   |   | 0.6667 |   |   |
| Tracing and reporting |   |   |   | 18 | 0.9722 |   |   |   | 0.875 |   |   |   | 0.8472 |   |   |
| Systems |   |   |   | 20 | 0.8875 |   |   |   | 0.875 |   |   |   | 0.775 |   |   |
| Vendor support |   |   |   | 7 | 1 |   |   |   | 0.7143 |   |   |   | 0.7143 |   |   |
| Shading in the Scored columns: red = must-have not available, pink = want not available, yellow = changed from the proposal by what we saw in the demo. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Demo**

| Demo scores |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Houlton training room, September 22, 24 and 29, 2026. 1 = poor, 5 = excellent. Blank = not there, left out of the average. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Brevik |   |   |   |   |   | Corrigan |   |   |   |   | Larkspur |   |   |   |
| Scenario | Opal | Logan | Julia | Christine | Roy |   | Opal | Logan | Julia | Christine | Roy | Opal | Logan | Julia | Christine |
| 1  Receive a mixed pallet (GS1-128 labels, two catch-weight items) | 5 | 4 | 4 | 5 | 5 |   | 3 | 3 | 3 | 3 | 2 | 3 |   | 4 | 3 |
| 2  Put away and move between bins | 4 | 4 | 4 | 4 | 4 |   | 4 | 4 | 4 | 4 | 4 | 4 |   | 3 | 4 |
| 3  Pick a three-stop route across dry, cooler and freezer | 5 | 5 | 4 | 4 | 4 |   | 4 | 3 | 4 | 4 | 4 | 2 |   | 3 | 3 |
| 4  Catch-weight pick through to the invoice | 5 | 4 | 4 | 4 | 5 |   | 3 | 2 | 3 | 3 | 3 | 4 |   | 4 | 4 |
| 5  Switch the connection off in the middle of a pick, then back on | 5 | 5 | 5 | 4 | 4 |   | 4 | 4 | 4 | 4 | 4 | 1 |   | 1 | 1 |
| 6  Recall: supplier lot to customer list | 4 | 4 | 4 | 5 | 4 |   | 3 | 3 | 3 | 2 | 3 | 4 |   | 4 | 4 |
| 7  Cycle count and adjustment | 4 | 4 | 4 | 4 | 3 |   | 4 | 4 | 4 | 4 | 4 | 3 |   | 4 | 4 |
| 8  Short-dated list and daily reports | 3 | 4 | 3 | 4 | 4 |   | 4 | 4 | 5 | 4 | 4 | 3 |   | 3 | 3 |
| Sum of scores | 168 |   |   |   |   |   | 142 |   |   |   |   | 102 |   |   |   |
| Number of scores | 40 |   |   |   |   |   | 40 |   |   |   |   | 32 |   |   |   |
| Average, 1 to 5 | 4.2 |   |   |   |   |   | 3.55 |   |   |   |   | 3.1875 |   |   |   |
| Score out of 100 | 84 |   |   |   |   |   | 71 |   |   |   |   | 63.75 |   |   |   |
| Where the demo differed from the proposal (Opal's list) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What happened | Vendor |   | Req. | They said | We saw | Key |   |   |   |   |   |   |   |   |   |
| Use-by date didn't fill from the scan. They need to set up a parsing rule for each supplier's label. | Corrigan |   | R01 | S | C | CorriganR01 |   |   |   |   |   |   |   |   |   |
| Two reports, not one query. They can set up a combined one in the report designer. | Corrigan |   | T01 | S | C | CorriganT01 |   |   |   |   |   |   |   |   |   |
| Shorts were fine. Substitutes needed a supervisor release at the desktop, which they can switch off by role. | Brevik |   | P06 | S | C | BrevikP06 |   |   |   |   |   |   |   |   |   |
| Accuracy and fill rate are standard. Pick rate by person has to be set up. | Larkspur |   | T03 | S | C | LarkspurT03 |   |   |   |   |   |   |   |   |   |
| What we noted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Brevik |   |   |   |   |   | Corrigan |   |   |   |   | Larkspur |   |   |   |
| 1  Receive a mixed pallet (GS1-128 labels, two catch-weight items) | One scan filled item, lot and use-by. Roy tried one of our own chicken labels and it read. |   |   |   |   |   | Item and lot came in from the scan, the use-by date didn't. Roy had to key it. |   |   |   |   | Read our labels once the supplier rule was switched on. Feels like the desktop squeezed onto a phone. |   |   |   |
| 2  Put away and move between bins | Fine. Screen text is small for gloves but the buttons are big. |   |   |   |   |   | Clean and quick. |   |   |   |   | Fine, and everyone knows the bin codes already. |   |   |   |
| 3  Pick a three-stop route across dry, cooler and freezer | Zones merged at the lane the way we'd want. Logan: "I could teach this in a night." |   |   |   |   |   | Works. A few more screens per stop than Brevik's. |   |   |   |   | One order at a time, bin order. No zone split, so freezer cases would sit while dry is picked. |   |   |   |
| 4  Catch-weight pick through to the invoice | Weights were on the test invoice within a minute. |   |   |   |   |   | They showed the catch-weight pack on slides and a mock-up, since it's built per customer. |   |   |   |   | Best of the three here. Straight to a real invoice. |   |   |   |
| 5  Switch the connection off in the middle of a pick, then back on | Kept picking with no signal, caught up in about 20 seconds. |   |   |   |   |   | Offline worked for pick and move. |   |   |   |   | Stopped at "Reconnecting". The open pick line was lost and had to be started again. |   |   |   |
| 6  Recall: supplier lot to customer list | Supplier lot to customer list in one search, under a minute. Christine asked for it twice. |   |   |   |   |   | Two reports, receipts by lot and then orders by lot, matched up in Excel. About six minutes. |   |   |   |   | Good. Lot Inquiry is what Christine uses now, only with better data in it. |   |   |   |
| 7  Cycle count and adjustment | Good. Roy would like the last count shown. |   |   |   |   |   | Good. |   |   |   |   | Fine. |   |   |   |
| 8  Short-dated list and daily reports | Reports are all there, but there are a lot of them and the menu is busy. |   |   |   |   |   | Best looking reports of the three. Julia built one herself in the session. |   |   |   |   | Pick rate by person wasn't in the list. They said it can be set up from the user log. |   |   |   |

… (more columns in the original file)

**Sheet: References**

| Reference calls |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Julia Lindqvist and Opal Pierce, October 6 to 9, 2026. Ratings out of 10. |   |   |   |   |   |   |   |
| Vendor | Reference | On time, on budget | Support when needed | Easy to learn | Would buy again | Average | What matters to us |
| Brevik | Kestrel Foodservice, Glens Falls, NY | 7 | 9 | 9 | 9 | 8.5 | Foodservice, Larkspur 9. Three weeks late because about 600 items lacked good case GTINs. Travel about \$1,900 over. Accuracy 93% to 98.9% in five months. |
| Brevik | Tarrant Lake Provision, Wausau, WI | 8 | 9 | 8 | 9 | 8.5 | Meat and foodservice, two sites, Larkspur 9. On time. About 900 catch-weight items, no trouble. Wishes more night crew had been trained. |
| Corrigan | Pemigewasset Paper &amp; Janitorial, Plymouth, NH | 8 | 7 | 8 | 8 | 7.75 | No food, no lots or dates, different ERP. On time, about 9% over on hours. |
| Corrigan | Dunmore Dairy &amp; Deli, Scranton, PA | 5 | 6 | 8 | 7 | 6.5 | Closest to us: Larkspur 9 and the Catch Weight Pack. Seven weeks late, 14% over on hours. Evening support is one person on call. |
| Larkspur | Ossipee Grocers Supply, Rochester, NH | 9 | 7 | 7 | 7 | 7.5 | Dry goods only. Easiest project they have done. Pickers find the screens slow. |
| Larkspur | Beaudry Frozen Foods, Barre, VT | 8 | 6 | 6 | 5 | 6.25 | Frozen. Handhelds drop out a few times a night and the line is redone. More access points helped but did not cure it. |
| Vendor |   | Average of all 8 | Score out of 100 |   |   |   |   |
| Brevik |   | 8.5 | 85 |   |   |   |   |
| Corrigan |   | 7.125 | 71.25 |   |   |   |   |
| Larkspur |   | 6.875 | 68.75 |   |   |   |   |

**Sheet: Implementation**

| Implementation and support |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Scored 1 to 5 from the proposals and the calls, using the August scale. These three scores are judgments. Change them in column F and everything follows. |   |   |   |   |   |   |
| Vendor | Dates | Price basis | Night shift support | References | Score (1 to 5) | Why this score |
| Brevik | 22 weeks, June 7, 2027. One week before the summer peak, so short of the month we asked for. Planned for September 13 instead. | Fixed price, \$142,000. Travel is an estimate. | 24-hour line, 7 days, own staff, in the subscription. References rate it 9 and 9. | One on time, one three weeks late on its own item data. Both would buy again (9 and 9). | 4 | Fixed price, night support included and good references would be a 5. The June date is one real concern, so it comes down to 4. |
| Corrigan | 18 weeks, May 10, 2027. Five weeks to spare, but Dunmore ran seven weeks late on the same interface. | 460 hours at \$185, by the hour. References ran 9% and 14% over. Modifications are fixed. | Extra, \$6,600 a year. One person on call, call back usually within half an hour. | Closest reference gives 5 for on time and on budget, and 6 for support. | 2 | Real concerns on all three of dates, price and support. That is worse than the "one or two" of a 3. Not a 1, because both references are live and running well. |
| Larkspur | 14 weeks, April 12, 2027. Nine weeks to spare. | Fixed price, \$46,500. Travel is an estimate. | Extra, \$4,800 a year, on call from 8 pm. References rate support 7 and 6. | Both on time and on budget. Beaudry gives 5 for would buy again, because of freezer dropouts. | 4 | Best on dates and price. Support is on call at extra cost and one reference is not clean, so not a 5. The missing offline mode is dealt with under the must-have rule and is not counted again here. |
| Vendor | Score out of 100 |   |   |   |   |   |
| Brevik | 80 |   |   |   |   |   |
| Corrigan | 40 |   |   |   |   |   |
| Larkspur | 80 |   |   |   |   |   |
| Scale agreed August 12 |   |   |   |   |   |   |
| 5 | Go-live fits between busy periods with a month or more to spare, fixed price, night shift support included, references clean |   |   |   |   |   |
| 3 | Workable, with one or two real concerns on dates, price basis or support |   |   |   |   |   |
| 1 | Dates, price or support would put the go-live at risk |   |   |   |   |   |
| 2 or 4 | In between |   |   |   |   |   |

**Sheet: Prices**

| Prices taken from the proposals |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed from the proposal. Quantities link to Rules and facts. "Quoted" is the vendor's own extension, so the Agrees? column proves our arithmetic against theirs. |   |   |   |   |   |   |
| Brevik: Frostline WMS, quote BRV-26-0418, September 10, 2026 (prices hold to November 30, 2026) |   |   |   |   |   |   |
| Item | Qty | Unit price | Amount | Quoted | Agrees? | Basis and where it comes from |
| Frostline platform, first site | 1 | 2900 | 34800 | 34800 | OK | Per month, x 12. Quoted monthly, shown here for the year |
| Additional site under 15,000 sq ft | 1 | 650 | 7800 | 7800 | OK | Per month, x 12. Quoted monthly, shown here for the year |
| Named user, scanning | 34 | 46 | 18768 | 18768 | OK | Per month, x 12. Quoted monthly, shown here for the year |
| Named user, office | 7 | 70 | 5880 | 5880 | OK | Per month, x 12. Quoted monthly, shown here for the year |
| Subscription, first year |   |   | 67248 | 67248 | OK | \$5,604 a month in the proposal |
| Single sign-on add-on (E04) | 1 | 1800 | 1800 | 1800 | OK | Per year. Answered X, so included (rule 4) |
| Increase each January 1 after the first year |   | 0.03 |   |   |   | All annual charges, including the add-on |
| Implementation, all phases, connector and training | 1 | 142000 | 142000 | 142000 | OK | Fixed price. Nothing added (rule 5) |
| Travel | 1 | 12600 | 12600 | 12600 | OK | Estimate, billed at cost (rule 6) |
| Handheld, standard | 15 | 1545 | 23175 | 23175 | OK | Bought outright in 2027 (rule 7) |
| Handheld, freezer rated | 7 | 2310 | 16170 | 16170 | OK | Bought outright in 2027 (rule 7) |
| Truck-mounted unit | 3 | 3420 | 10260 | 10260 | OK | Bought outright in 2027 (rule 7) |
| Label printer | 4 | 1380 | 5520 | 5520 | OK | Bought outright in 2027 (rule 7) |
| Cradles, batteries, holsters (lot) | 1 | 2950 | 2950 | 2950 | OK | Bought outright in 2027 (rule 7) |
| Five-year repair cover, per device | 25 | 265 | 6625 | 6625 | OK | Bought outright in 2027 (rule 7) |
| Equipment |   |   | 64700 | 64700 | OK |   |
| Our hours: design | 90 | 36 | 3240 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: set-up and connector | 150 | 36 | 5400 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: data and bins | 130 | 36 | 4680 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: training and trial nights | 125 | 36 | 4500 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: go-live | 25 | 36 | 900 |   |   | Hours from the proposal at our rate (rule 8) |
| Our own people's time | 520 |   | 18720 |   |   |   |
| Corrigan: Tallyhouse WMS, proposal 2026-1177, September 11, 2026 (prices good to December 31, 2026) |   |   |   |   |   |   |
| Item | Qty | Unit price | Amount | Quoted | Agrees? | Basis and where it comes from |
| Tallyhouse WMS, main warehouse | 1 | 14400 | 14400 | 14400 | OK | Per year |
| Second site | 1 | 4800 | 4800 | 4800 | OK | Per year |
| Concurrent users, pack of five | 5 | 3900 | 19500 | 19500 | OK | Per year |
| Route Loading module (P05) | 1 | 5400 | 5400 | 5400 | OK | Per year. P05 and V01 were answered X, so included (rule 4) |
| Evening Support, to 1 am Eastern (V01) | 1 | 6600 | 6600 | 6600 | OK | Per year. P05 and V01 were answered X, so included (rule 4) |
| Subscription, years 1 to 3 |   |   | 50700 | 50700 | OK |   |
| One increase, at the start of year 4 |   | 0.05 |   |   |   | Held years 1 to 3, up once, then held through year 5 |
| Larkspur 9 two-way interface (E01) | 1 | 31500 | 31500 | 31500 | OK | Fixed price. Answered X (rule 4) |
| Catch Weight Pack (P02) | 1 | 22000 | 22000 | 22000 | OK | Fixed price. Answered X (rule 4) |
| Modifications |   |   | 53500 | 53500 | OK |   |
| Upkeep on modifications, share of price per year |   | 0.18 |   |   |   | From year 2 (first year is under warranty). Does not increase |
| Implementation, 460 hours at \$185 | 460 | 185 | 85100 | 85100 | OK | By the hour, estimate. 15% added on the cost tab (rule 5) |
| Travel | 1 | 8700 | 8700 | 8700 | OK | Estimate, billed at cost (rule 6) |
| Handheld, standard | 15 | 1495 | 22425 | 22425 | OK | Bought outright in 2027 (rule 7) |
| Handheld, freezer rated | 7 | 2260 | 15820 | 15820 | OK | Bought outright in 2027 (rule 7) |
| Truck-mounted unit | 3 | 3350 | 10050 | 10050 | OK | Bought outright in 2027 (rule 7) |
| Label printer | 4 | 1325 | 5300 | 5300 | OK | Bought outright in 2027 (rule 7) |
| Cradles, batteries (lot) | 1 | 3100 | 3100 | 3100 | OK | Bought outright in 2027 (rule 7) |
| Five-year repair cover, per device | 25 | 280 | 7000 | 7000 | OK | Bought outright in 2027 (rule 7) |
| Equipment |   |   | 63695 | 63695 | OK |   |
| Our hours: kick-off and process review | 110 | 36 | 3960 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: configuration | 140 | 36 | 5040 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: interface and Catch Weight Pack | 210 | 36 | 7560 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: testing with our data | 190 | 36 | 6840 |   |   | Hours from the proposal at our rate (rule 8) |
| Our hours: training and go-live | 130 | 36 | 4680 |   |   | Hours from the proposal at our rate (rule 8) |
| Our own people's time | 780 |   | 28080 |   |   |   |
| Larkspur: Warehouse Mobile, quotation LBS-Q-60733, September 9, 2026 (valid to December 31, 2026) |   |   |   |   |   |   |
| Item | Qty | Unit price | Amount | Quoted | Agrees? | Basis and where it comes from |
| Warehouse Mobile license, up to three branches | 1 | 48000 | 48000 | 48000 | OK | One time |
| Device license | 25 | 650 | 16250 | 16250 | OK | One time |
| Licenses |   |   | 64250 | 64250 | OK |   |
| Maintenance, share of license price per year |   | 0.2 |   |   |   | Charged from year 1. \$12,850 in the quotation |

… (17 more rows in the original file)

**Sheet: Five-year cost**

| Five-year cost, year by year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hassan's costing rules of October 13, 2026. No discounting, no sales tax, no freezer Wi-Fi. |   |   |   |   |   |   |   |
| Brevik: Frostline WMS |   |   |   |   |   |   |   |
| Cost line | 2027 | 2028 | 2029 | 2030 | 2031 | Five years | How it is worked out |
| Subscription | 67248 | 69265.4 | 71343.4 | 73483.7 | 75688.2 | 357029 | Up 3% each January from 2028 |
| Single sign-on add-on (E04) | 1800 | 1854 | 1909.62 | 1966.91 | 2025.92 | 9556.44 | Up 3% each January from 2028 |
| Implementation | 142000 | 0 | 0 | 0 | 0 | 142000 | Fixed price |
| Travel | 12600 | 0 | 0 | 0 | 0 | 12600 | Vendor's estimate |
| Equipment with five-year repair cover | 64700 | 0 | 0 | 0 | 0 | 64700 | Vendor's price list |
| Our own people's time | 18720 | 0 | 0 | 0 | 0 | 18720 | 520 hours at \$36.00 |
| Brevik total | 307068 | 71119.4 | 73253 | 75450.6 | 77714.1 | 604605 |   |
| Cost to date | 307068 | 378187 | 451440 | 526891 | 604605 |   |   |
| First year against the draft budget | 7932 |   |   |   |   |   | Positive = room left in the \$315,000 |
| Corrigan: Tallyhouse WMS |   |   |   |   |   |   |   |
| Cost line | 2027 | 2028 | 2029 | 2030 | 2031 | Five years | How it is worked out |
| Subscription, with Route Loading and Evening Support | 50700 | 50700 | 50700 | 53235 | 53235 | 258570 | Up 5% once, in 2030 |
| Upkeep on modifications | 0 | 9630 | 9630 | 9630 | 9630 | 38520 | 18% of \$53,500 from year 2, no increase |
| Interface and Catch Weight Pack (E01, P02) | 53500 | 0 | 0 | 0 | 0 | 53500 | Fixed price |
| Implementation labor | 85100 | 0 | 0 | 0 | 0 | 85100 | 460 hours at \$185, estimate |
| 15% added to hourly labor | 12765 | 0 | 0 | 0 | 0 | 12765 | Rule 5 |
| Travel | 8700 | 0 | 0 | 0 | 0 | 8700 | Vendor's estimate |
| Equipment with five-year repair cover | 63695 | 0 | 0 | 0 | 0 | 63695 | Vendor's price list |
| Our own people's time | 28080 | 0 | 0 | 0 | 0 | 28080 | 780 hours at \$36.00 |
| Corrigan total | 302540 | 60330 | 60330 | 62865 | 62865 | 548930 |   |
| Cost to date | 302540 | 362870 | 423200 | 486065 | 548930 |   |   |
| First year against the draft budget | 12460 |   |   |   |   |   | Positive = room left in the \$315,000 |
| Larkspur: Warehouse Mobile |   |   |   |   |   |   |   |
| Cost line | 2027 | 2028 | 2029 | 2030 | 2031 | Five years | How it is worked out |
| Licenses | 64250 | 0 | 0 | 0 | 0 | 64250 | One time |
| Maintenance | 12850 | 13364 | 13898.6 | 14454.5 | 15032.7 | 69599.7 | 20% of licenses, up 4% a year from 2028 |
| Report Writer (T05) | 2400 | 2400 | 2400 | 2400 | 2400 | 12000 | Fixed for five years |
| After-Hours On-Call (V01) | 4800 | 4800 | 4800 | 4800 | 4800 | 24000 | Fixed for five years |
| Installation, settings and training | 46500 | 0 | 0 | 0 | 0 | 46500 | Fixed price |
| Travel | 5200 | 0 | 0 | 0 | 0 | 5200 | Vendor's estimate |
| Equipment with five-year repair cover | 67675 | 0 | 0 | 0 | 0 | 67675 | Vendor's price list |
| Our own people's time | 12240 | 0 | 0 | 0 | 0 | 12240 | 340 hours at \$36.00 |
| Larkspur total | 215915 | 20564 | 21098.6 | 21654.5 | 22232.7 | 301465 |   |
| Cost to date | 215915 | 236479 | 257578 | 279232 | 301465 |   |   |
| First year against the draft budget | 99085 |   |   |   |   |   | Positive = room left in the \$315,000 |
| Cost score |   |   |   |   |   |   |   |
| Vendor | Five years | Score / 100 |   |   |   |   |   |
| Brevik | 604605 | 49.8614 |   |   |   |   | Lowest of the three divided by this vendor. Larkspur sets the low even though knocked out, as agreed. |
| Corrigan | 548930 | 54.9186 |   |   |   |   |   |
| Larkspur | 301465 | 100 |   |   |   |   |   |

**Sheet: Savings and payback**

| Savings and payback |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Savings lines agreed by Hassan and Opal, the same for all three vendors. No savings until the first full month after go-live, half rate for three months, then full. |   |   |   |   |   |   |   |
| Savings we agreed to count |   |   |   |   |   |   |   |
| Line | Volume | Rate | FY2026 cost | Reduction | Saving a year |   | Source |
| Credits for mispicks and shorts |   |   | 168400 | 0.45 | 75780 |   | Credit memo register, reason codes 11, 12 and 14. 4,587 credits |
| Redelivery runs after a mispick | 412 | 64 | 26368 | 0.45 | 11865.6 |   | Dispatch log |
| Out-of-date product written off |   |   | 96700 | 0.3 | 29010 |   | Larkspur adjustment code OD |
| Paper receiving log and lot keying | 2392 | 28.5 | 68172 | 0.6 | 40903.2 |   | 46 hours a week, 52 weeks |
| Quarterly full counts | 1240 | 39 | 48360 | 0.75 | 36270 |   | 4 counts, 310 hours each, weekend overtime rate |
| Total, at full rate |   |   | 408000 |   | 193829 |   |   |
| One month at full rate |   |   |   |   | 16152.4 |   |   |
| Go-live dates against the calendar |   |   |   |   |   |   |   |
| Plan | Weeks from kick-off | Go-live | In a no-go-live period? | Next busy period starts | Weeks to spare | Used | Where the date comes from |
| Brevik, planned | 36 | 2027-09-13 | No | 2027-11-08 | 8 | Base | Recommended plan: first open Monday after summer |
| Brevik, as proposed | 22 | 2027-06-07 | No | 2027-06-14 | 1 | Compare | Proposal: Monday, June 7, 2027 |
| Corrigan, as proposed | 18 | 2027-05-10 | No | 2027-06-14 | 5 | Base | Proposal: Monday, May 10, 2027 |
| Corrigan, seven weeks late | 25 | 2027-09-13 | No | 2027-11-08 | 8 | Compare | May 10 plus the seven weeks Dunmore slipped, then the next open Monday |
| Larkspur, as proposed | 14 | 2027-04-12 | No | 2027-06-14 | 9 | Base | Proposal: Monday, April 12, 2027 |
| Results by plan |   |   |   |   |   |   |   |
| Plan | Go-live | Five-year cost | Five-year savings | Savings less cost | Payback year | Share of savings needed to break even |   |
| Brevik, planned | 2027-09-13 | 604605 | 799544 | 194939 | 2030 | 0.7562 | Payback = calendar year when savings to date pass cost to date |
| Brevik, as proposed | 2027-06-07 | 604605 | 848001 | 243396 | 2029 | 0.713 | June 7 would be worth the extra savings shown, but leaves one week before summer |
| Corrigan, as proposed | 2027-05-10 | 548930 | 864153 | 315223 | 2029 | 0.6352 |   |
| Corrigan, seven weeks late | 2027-09-13 | 548930 | 799544 | 250614 | 2030 | 0.6866 |   |
| Larkspur, as proposed | 2027-04-12 | 301465 | 880306 | 578841 | 2028 | 0.3425 |   |
| Brevik, planned |   |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | Five years |   |
| First month that counts | 2027-10-01 |   |   |   |   |   |   |
| Months at half rate | 3 | 0 | 0 | 0 | 0 |   |   |
| Months at full rate | 0 | 12 | 12 | 12 | 12 |   |   |
| Savings | 24228.6 | 193829 | 193829 | 193829 | 193829 | 799544 |   |
| Cost | 307068 | 71119.4 | 73253 | 75450.6 | 77714.1 | 604605 |   |
| Savings to date | 24228.6 | 218057 | 411886 | 605715 | 799544 |   |   |
| Cost to date | 307068 | 378187 | 451440 | 526891 | 604605 |   |   |
| Net to date | -282839 | -160130 | -39554.3 | 78823.9 | 194939 |   |   |
| Paid back? (1 = yes) | 0 | 0 | 0 | 1 | 1 |   |   |
| Brevik, as proposed |   |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | Five years |   |
| First month that counts | 2027-07-01 |   |   |   |   |   |   |
| Months at half rate | 3 | 0 | 0 | 0 | 0 |   |   |
| Months at full rate | 3 | 12 | 12 | 12 | 12 |   |   |
| Savings | 72685.8 | 193829 | 193829 | 193829 | 193829 | 848001 |   |
| Cost | 307068 | 71119.4 | 73253 | 75450.6 | 77714.1 | 604605 |   |
| Savings to date | 72685.8 | 266515 | 460343 | 654172 | 848001 |   |   |
| Cost to date | 307068 | 378187 | 451440 | 526891 | 604605 |   |   |
| Net to date | -234382 | -111673 | 8902.94 | 127281 | 243396 |   |   |
| Paid back? (1 = yes) | 0 | 0 | 1 | 1 | 1 |   |   |
| Corrigan, as proposed |   |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | Five years |   |
| First month that counts | 2027-06-01 |   |   |   |   |   |   |
| Months at half rate | 3 | 0 | 0 | 0 | 0 |   |   |
| Months at full rate | 4 | 12 | 12 | 12 | 12 |   |   |
| Savings | 88838.2 | 193829 | 193829 | 193829 | 193829 | 864153 |   |
| Cost | 302540 | 60330 | 60330 | 62865 | 62865 | 548930 |   |
| Savings to date | 88838.2 | 282667 | 476496 | 670325 | 864153 |   |   |
| Cost to date | 302540 | 362870 | 423200 | 486065 | 548930 |   |   |
| Net to date | -213702 | -80203 | 53295.8 | 184260 | 315223 |   |   |
| Paid back? (1 = yes) | 0 | 0 | 1 | 1 | 1 |   |   |
| Corrigan, seven weeks late |   |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | Five years |   |

… (20 more rows in the original file)

**Sheet: What-if**

| How firm is the result? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tests on the scores, the savings and the first-year budget. Blue cells can be changed. |   |   |   |   |   |   |   |   |
| 1. What if cost counted for more? |   |   |   |   |   |   |   |   |
| The other four parts keep their proportions to each other. |   |   |   |   |   |   |   |   |
| Cost share of total | Brevik | Corrigan | Larkspur | Ahead on points |   |   |   |   |
| 0.1 | 85.606 | 70.9329 | 75.8949 | Brevik |   |   |   |   |
| 0.2 | 81.6344 | 69.1536 | 78.5733 | Brevik |   |   |   |   |
| 0.25 | 79.6485 | 68.2639 | 79.9124 | Larkspur |   |   |   |   |
| 0.3 | 77.6627 | 67.3742 | 81.2516 | Larkspur |   |   |   |   |
| 0.4 | 73.6911 | 65.5948 | 83.93 | Larkspur |   |   |   |   |
| Cost share at which Brevik and Larkspur tie | 0.246 |   |   |   |   |   |   |   |
| 2. What if the implementation scores were different? |   |   |   |   |   |   |   |   |
| Scores for Brevik / Corrigan / Larkspur | Brevik | Corrigan | Larkspur | Ahead on points | Scores used | Brevik | Corrigan | Larkspur |
| As scored | 81.6344 | 69.1536 | 78.5733 | Brevik | 4 / 2 / 4 |   |   |   |
| Brevik one lower | 79.6344 | 69.1536 | 78.5733 | Brevik | 3 / 2 / 4 | 3 | 2 | 4 |
| Larkspur one higher | 81.6344 | 69.1536 | 80.5733 | Brevik | 4 / 2 / 5 | 4 | 2 | 5 |
| Both at once | 79.6344 | 69.1536 | 80.5733 | Larkspur | 3 / 2 / 5 | 3 | 2 | 5 |
| Corrigan one higher | 81.6344 | 71.1536 | 78.5733 | Brevik | 4 / 3 / 4 | 4 | 3 | 4 |
| Either way Larkspur stays knocked out: the must-have rule does not depend on points. |   |   |   |   |   |   |   |   |
| 3. What if we had scored the proposals as written, ignoring the demo differences? |   |   |   |   |   |   |   |   |
|   | Brevik | Corrigan | Larkspur | Ahead on points |   |   |   |   |
| Total score | 81.893 | 70.0156 | 78.9181 | Brevik |   |   |   |   |
| 4. How much could the savings fall short? (five-year savings less cost) |   |   |   |   |   |   |   |   |
| Share of agreed savings we actually get | Brevik, Sept 13 | Corrigan, May 10 | Larkspur, April 12 |   |   |   |   |   |
| 1 | 194939 | 315223 | 578841 |   |   |   |   |   |
| 0.9 | 114984 | 228808 | 490810 |   |   |   |   |   |
| 0.8 | 35029.8 | 142393 | 402780 |   |   |   |   |   |
| 0.7 | -44924.5 | 55977.4 | 314749 |   |   |   |   |   |
| Break-even share | 0.7562 | 0.6352 | 0.3425 |   |   |   |   |   |
| 5. First-year budget: how much room does Brevik really have? |   |   |   |   |   |   |   |   |
| 2027 | Amount |   |   |   | Basis |   |   |   |
| Room left in the \$315,000 | 7932 |   |   |   | Five-year cost tab |   |   |   |
| Less: travel overrun like Kestrel's | -1900 |   |   |   | About \$1,900 over the estimate |   |   |   |
| Less: repeat of the training phase before September | -4500 |   |   |   | 125 hours at \$36.00, if we did all of it twice. Assumption |   |   |   |
| Room left if both happen | 1532 |   |   |   |   |   |   |   |
| 6. Subscription starting at go-live instead of January (not in any figure, to be negotiated) |   |   |   |   |   |   |   |   |
|   | Amount |   |   |   | Basis |   |   |   |
| One month of Brevik's 2027 annual charges | 5754 |   |   |   | Subscription and sign-on, 12ths of the year |   |   |   |
| Full months from January to the planned go-live | 8 |   |   |   | January to August |   |   |   |
| Worth, if Brevik agrees | 46032 |   |   |   |   |   |   |   |

**Sheet: Rules and facts**

| Scoring guide, costing rules and warehouse facts |   |   |   |   |
|---|---|---|---|---|
| Copied from the scoring guide (August 12, 2026) and the warehouse facts and costing basis (October 12 and 13, 2026). |   |   |   |   |
| Scoring: share of total |   |   |   |   |
| Part | Share |   |   |   |
| Fit to requirements | 0.4 |   |   |   |
| Demo | 0.2 |   |   |   |
| Five-year cost | 0.2 |   |   |   |
| References | 0.1 |   |   |   |
| Implementation and support | 0.1 |   |   |   |
| Total | 1 |   |   |   |
| Points for each answer |   |   |   |   |
| Answer | Points |   |   | Meaning |
| S | 4 |   |   | Standard. In the product today |
| C | 3 |   |   | Configuration, no programming |
| X | 2 |   |   | Extra, at a price |
| N | 0 |   |   | Not available |
| Costing and savings rules |   |   |   |   |
| Rule | Value |   |   | Source |
| First year of five | 2027 |   |   | Rule 1: calendar 2027 to 2031 |
| Added to implementation labor quoted by the hour | 0.15 |   |   | Rule 5: hourly labor only. Nothing on fixed prices |
| Our own people's time, per hour | 36 |   |   | Rule 8: all in 2027 |
| Draft 2027 budget | 315000 |   |   | Rule 10: everything above included |
| Months at half rate after go-live | 3 |   |   | Savings tab: half rate for the first three months |
| Rate in those months | 0.5 |   |   | Savings tab |
| Counts to price |   |   |   |   |
| Item | Count |   |   | Note |
| Named users, scanning | 34 |   |   | 22 night, 9 day, 3 Fort Kent |
| Named users, office | 7 |   |   |   |
| Most logged in at once | 25 |   |   | 21 scanning and 4 office |
| Handhelds, standard | 15 |   |   |   |
| Handhelds, freezer rated | 7 |   |   |   |
| Truck-mounted units | 3 |   |   | Reach trucks |
| Label printers | 4 |   |   | 3 Houlton, 1 Fort Kent |
| Devices (handhelds and truck units) | 25 |   |   | For device licenses and repair cover |
| Calendar |   |   |   |   |
| No go-live during | From | To | First open Monday | Note |
| Snowmobile season | 2027-02-08 | 2027-03-07 | 2027-03-08 |   |
| Summer camps and lodges | 2027-06-14 | 2027-09-06 | 2027-09-13 | September 13 is given in the warehouse facts |
| Holidays | 2027-11-08 | 2028-01-03 | 2028-01-10 | First open Monday worked out from the calendar |
| Project kick-off, any vendor | 2027-01-04 |   |   |   |

**Sheet: Notes**

| Assumptions and points to know |   |
|---|---|
| 1 | Go-live. Brevik proposes June 7, 2027. The summer no-go-live period starts June 14, so a slip of even one week runs into it, and the next open Monday is September 13. The evaluation plans on September 13. Corrigan and Larkspur are shown on the dates they proposed, which is the kindest treatment for … |
| 2 | Subscriptions and maintenance are charged for all of 2027 whatever the go-live date (rule 1). Corrigan's upkeep on modifications starts in year 2 because its proposal says the first year is under warranty. |
| 3 | Savings are the same for all three vendors, as agreed. That is generous to Larkspur, which has no zone-split picking (P03) and no scan to truck (P05), two of the functions meant to cut mispicks. We have not guessed at a lower figure. |
| 4 | Cost score. The lowest of the three is Larkspur, which is knocked out. The guide says "lowest of the three", so Larkspur still sets the bar. Using the lower of the two left in would raise both Brevik and Corrigan and would not change the order between them. |
| 5 | Demo changes. Four answers were scored on what we saw, not what was written: Brevik P06, Corrigan R01 and T01, Larkspur T03. All moved from S to C. None adds a price, because the vendors said each can be set up. |
| 6 | Implementation scores (4, 2, 4) are judgments against the August scale. The reasons are on that tab, and the What-if tab shows what happens if they move. |
| 7 | Brevik's prices hold until November 30, 2026. Corrigan's and Larkspur's run to December 31, 2026. |
| 8 | Brevik bills 30% of implementation at signature (\$42,600). If we sign in November, that falls in 2026, before the 2027 budget opens. The cost tab shows all of it in 2027, under Hassan's rules. |
| 9 | Item file. We do not have a count of items with missing or wrong case GTINs. Brevik needs them for all active items (4,860) by week 8, which on a January 4 kick-off is the week of February 22, inside the snowmobile peak. Any clean-up time beyond Brevik's 520 hours is not in the cost. |
| 10 | Sales tax is left out (rule 9), and so is freezer Wi-Fi. No dollar value is placed on faster recalls. |
| 11 | Vendor arithmetic was re-worked line by line on the Prices tab. All extensions and totals agree with the proposals. |

## Warehouse system memo.docx

[Open the file](output/Warehouse%20system%20memo.docx) · Word document, 40 KB

**Memo**

**To:** Alexander, Hassan and Leticia

**From:** Sanjay Alvarado

**Date:** October 26, 2026

**Subject:** Warehouse system: buy Frostline from Brevik

I recommend we buy Frostline from Brevik Software and go live on **Monday, September 13, 2027**. It costs **\$307,068 in 2027**, inside the \$315,000 draft budget, and **\$604,605 over five years**. It pays for itself in 2030. It is the most expensive of the three, but it scored highest and has every must-have. On Thursday I need your go-ahead to settle terms and sign by November 30, when Brevik's prices expire.

|                              | **Brevik**       | **Corrigan** | **Larkspur**   |
|------------------------------|------------------|--------------|----------------|
| **Total score, out of 100**  | **81.6**         | **69.2**     | **78.6**       |
| Must-haves missing (of 12)   | **None**         | None         | 1: knocked out |
| Demo average, out of 5       | **4.20**         | 3.55         | 3.19           |
| Reference average, out of 10 | **8.50**         | 7.13         | 6.88           |
| First-year cost, 2027        | **\$307,068**    | \$302,540    | \$215,915      |
| Five-year cost               | **\$604,605**    | \$548,930    | \$301,465      |
| Five-year savings less cost  | **\$194,939**    | \$315,223    | \$578,841      |
| Go-live used for the savings | **September 13** | May 10       | April 12       |
| Payback year                 | **2030**         | 2029         | 2028           |

#### Why Brevik

It fits how we work. All 32 requirements are covered, and only Microsoft sign-on costs extra (\$1,800 a year, included above). In the demo we cut the signal in the middle of a pick. The handheld kept going and caught up in about 20 seconds. It traced a supplier lot to the customer list in under a minute. Our June mock recall took three people 6 hours 40 minutes.

Both references distribute food on Larkspur 9, as we do. Kestrel went from 93% inventory accuracy to 98.9% in five months. We are at 94.1%.

Corrigan is \$55,675 cheaper over five years and is the runner-up. But its Larkspur interface and catch-weight pack would be built for us, and its labor is billed by the hour. Dunmore, the reference with the same setup, went live seven weeks late and 14% over on hours. The same slip would move us from May to September anyway.

#### What Brevik costs

The first year is \$142,000 for implementation at a fixed price, \$69,048 for the subscription and sign-on, \$64,700 for equipment, \$18,720 for our own people's time and \$12,600 for travel. After that we pay only the annual charges, which rise 3% each January.

|                 | **2027**       | **2028**       | **2029**      | **2030**     | **2031**      | **Five years** |
|-----------------|----------------|----------------|---------------|--------------|---------------|----------------|
| Cost            | \$307,068      | \$71,119       | \$73,253      | \$75,451     | \$77,714      | \$604,605      |
| Savings         | \$24,229       | \$193,829      | \$193,829     | \$193,829    | \$193,829     | \$799,544      |
| **Net to date** | **-\$282,839** | **-\$160,130** | **-\$39,554** | **\$78,824** | **\$194,939** |                |

#### Why not the Larkspur module?

Alexander, on money alone Larkspur wins. It costs \$303,140 less over five years and pays back in 2028. It was the best of the three on catch weights, and there is no interface to look after. I would still not buy it, for one main reason: **its handhelds stop when the signal drops.**

We made working without a signal a must-have because of freezer aisles 14 to 16 and Fort Kent. In the demo the Larkspur handheld stopped and lost the open pick line. Beaudry Frozen Foods has this happen a few times a night. More access points helped there but did not cure it, so I would not count on our new ones to. Larkspur plans a fix for late 2027 but calls it "a plan and not a commitment to deliver." Beaudry was told in 2025 that it was coming in the next release. Under the rule we agreed in August, that knocks Larkspur out.

It also can't split an order by zone or load trucks by scan in reverse stop order. The points are close: if cost counted for 25% of the score instead of 20%, Larkspur would edge ahead. The must-have rule decides this, not the points. If Larkspur committed in writing to deliver offline working before our go-live, I would look again.

#### When we would go live

Brevik proposes June 7. That is one week before the summer no-go-live period, and Kestrel ran three weeks late. Any slip puts us at September 13, and even on time the crew would be learning the system as the camps open. I would plan on September 13 from the start. We then have eight weeks before the holiday period. The wait costs \$48,457 in savings and moves payback from 2029 to 2030. We would still start January 4, finish building and testing before summer, and repeat training and a trial night just before go-live.

#### What could go wrong

- **Our item file may not be ready.** This is what delayed Kestrel. Brevik needs case GTINs on all 4,860 active items by late February, during the snowmobile peak. We don't yet know how many are missing, so I want that count done in November. With a September go-live we can also ask Brevik for a later date.

- **The first-year budget is tight.** We have \$7,932 to spare. A travel overrun like Kestrel's (\$1,900) and repeating all the training (\$4,500) would leave about \$1,500. Item clean-up beyond Brevik's 520 hours and sales tax are not in the figures.

- **The savings fall short.** We count \$193,829 a year at full rate. Brevik needs about 76% of the five-year savings to break even. Opal and Hassan should track credits and write-offs monthly from go-live.

- **The Larkspur connection or the night crew's training slips.** Tarrant Lake spent the most effort on units of measure, and wished more of its night crew had been trained. We should test units early and train the whole night crew.

#### What to settle with Brevik before we sign

1.  **Go-live date.** September 13 in the contract, with the one free move on four weeks' notice still available to us.

2.  **First payment.** Brevik bills 30% (\$42,600) at signature, which would fall in 2026, before the new budget. Ask to pay in January. Otherwise Hassan would need to approve it this year.

3.  **Subscription start.** Ask for it to start at go-live, not January. That could save about \$46,000 in 2027. I have not counted it.

4.  **Final payment.** The last 30% due only after offline picking works in aisles 14 to 16 and at Fort Kent, with a way out of the five-year term if it doesn't.

5.  **Substitutions.** The demo needed a supervisor at a desktop to release them. Brevik to switch that off for us, in writing.

6.  **Travel and upgrades.** A cap on travel at \$12,600, and the connector kept working when we move to Larkspur Release 10, at no charge.

#### Next steps

If you agree on Thursday, I will open terms with Brevik on October 30 and aim to have a contract for signature by November 20. If we can't agree by November 30, Corrigan's quote is good until December 31. The scoring, costs and tests behind this memo are in the workbook, Warehouse system evaluation.xlsx.
