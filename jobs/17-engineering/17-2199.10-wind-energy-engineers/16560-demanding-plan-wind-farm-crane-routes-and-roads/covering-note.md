Julia, I've put together the Excel model, a three-page memo to Richard with the map on its last page, and the route search script.

**The plan:** we truck C-61 past the 138 kV line in July and don't book the outage. Roads and crane together cost **$9,126,760** on Ama's price book, and the last pick is about October 17, 2027. There is about a 1 in 11 chance of running past the owner's October 29 date.

| Option | Price book | Average over 20,000 simulated seasons |
|---|---|---|
| **Truck past the line (recommended)** | **$9,126,760** | **$9,140,782** |
| Outage, walk under with the boom off | $9,074,902 | $9,252,837 |
| Recommended plan plus Bowman easement, before paying him | $9,044,063 | $9,057,996 |

- **This is not the cheapest plan on paper.** The outage is $51,857 less if nothing slips. But it leaves about one day to spare after 14 turbines, and we'd miss the slot about 4 times in 10. A miss adds about $289,000, and the $86,000 charge isn't refunded.
- **Nathan's idea of walking under the live line doesn't work.** His 13 ft of air comes from a cool April reading. With the line hot it is 7.4 ft, and the federal rule is 10 ft.
- **The south has to run east to west.** Starting at T15 reaches the trout stream about September 20, and that crossing must be out by September 15.
- **Mr. Bowman's easement is worth $82,696 to us, not $105,000.** I suggest Stephanie opens at $60,000 and stops at $82,000. The opening figure is my judgment.

**What I assumed**
- Each turbine takes 3.2 days, the Stony Rise average.
- Days the crane sits waiting cost the full day rate. They count in the season averages but not in the price-book totals.
- The rest are on the Assumptions sheet.

**Please check before this goes to Richard**
- **Clearance rule:** the 10 ft is from my own knowledge of 29 CFR 1926.1411, not your files. Safety should confirm it.
- **Truck route:** the hauler and the county haven't confirmed it.
- **Memo header:** it reads "From: Preconstruction, for Julia Espinoza" and is dated September 25, the due date. Change either as you like.

**Using the model:** change a blue cell on the Prices sheet and the plan and every option re-price. The road and crane picks stay fixed, and so do the grey figures, which came from the script. After a big price change, save the workbook and run the line below with the folder of input files alongside. It tells you whether the picks still hold, and needs Python with numpy, pandas, scipy, networkx and openpyxl.

`python trw_route_model.py --inputs inputs --workbook Truman_Ridge_road_and_crane_model.xlsx`

When I moved the main prices by 15 to 25%, only a few segments changed. The truck move, stream crossing and crane order held. If the truck-move price drops 20%, the truck plan becomes the cheapest on paper too.

Files are in output/:
- Truman_Ridge_road_and_crane_model.xlsx
- Truman_Ridge_crane_memo.docx
- trw_route_model.py
