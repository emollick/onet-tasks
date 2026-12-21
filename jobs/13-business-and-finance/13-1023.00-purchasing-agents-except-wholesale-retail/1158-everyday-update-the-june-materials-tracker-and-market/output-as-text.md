# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## material\_price\_tracker.xlsx

[Open the file](output/material_price_tracker.xlsx) · Excel workbook, 33 KB

**Sheet: Notes**

| Rillito Armature Works - Material Price Tracker |   |
|---|---|
| Kept by Purchasing. Updated once a month, after the BLS producer price release (mid-month). |   |
| HOW IT WORKS |   |
| Indexes | One row per month. The current month goes in as month-to-date (yellow) and gets overwritten with the full month at the next update. |
|   | COMEX = average of daily HG settlements, nearest active contract. LME = average of daily cash settlements, \$/tonne; converted at 2,204.62 lb. |
|   | PPI: BLS finalizes each month four months after it first comes out. Overwrite the old figure when the final one is published. |
| Wire calc | Gila Valley bills magnet wire at a metal base plus an adder by size. Metal base for a month = the PRIOR month's COMEX average, to the cent. |
|   | Lead wire: list is at a \$4.50 metal base. Add 3% for each full \$0.25 the base is above \$4.50. |
|   | Brazing rod: prior month's silver average x 2.1875 troy oz per lb + \$14.50. |
|   | Next-month estimate: take the settlements we have so far this month, carry the latest one through the settlement days that are left, and average. |
| Prices | What we pay (or will pay) in each month. Last column is always next month, estimated (yellow). Include any increase we have been notified of. |
|   | Basket = average monthly use x price, all items. Usage is the 12 months through December 2025; leave it alone until January so the basket is comparable. |
| HOUSE RULES (JG, Jan 2026) |   |
| Quote rates | Doug's rate sheet carries the higher of this month's price and next month's estimate, because our quotes are good for 30 days. |
|   | Only change a rate when that number is 3% or more away from what is on the sheet, up or down. Otherwise leave it, Doug hates reprinting. |
|   | Round up to the next nickel; per-foot items to the next cent. Bearings are quoted at actual cost and are not on the sheet. |
| Buying ahead | Don't go past about 60 days of use (2 x monthly), on hand plus on order, without asking Judith. Exception: one of the smallest package they sell is always fine. |
| Scrap | Log every load: date, pounds, price, that day's COMEX settlement. |

**Sheet: Indexes**

| Market indexes by month |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of June 12, 2026. Yellow = month to date. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | PCU332991 332991 | PCU325211 325211 | PCU325510 325510 | PCU335312 335312 |   |
| Month | COMEX copper avg \$/lb | High | Low | Last settle in month | LME cash avg \$/tonne | LME \$/lb | COMEX over LME \$/lb | Silver avg \$/troy oz | PPI ball &amp; roller bearings | PPI plastic resins | PPI paints &amp; coatings | PPI motors &amp; generators | Status |
| Jan-25 | 4.3109 | 4.521 | 4.1425 | 4.521 | 8980 | 4.0733 | 0.2376 | 30.41 | 281.6 | 301.8 | 427.9 | 262.3 | final |
| Feb-25 | 4.6227 | 4.8645 | 4.4885 | 4.8645 | 9329.95 | 4.232 | 0.3907 | 32.19 | 282.3 | 303.9 | 428.4 | 263.4 | final |
| Mar-25 | 5.02 | 5.164 | 4.8655 | 4.912 | 9739.98 | 4.418 | 0.602 | 33.1 | 283 | 303.1 | 429.6 | 264 | final |
| Apr-25 | 4.73 | 4.9335 | 4.5955 | 4.687 | 9195.98 | 4.1712 | 0.5588 | 32.3 | 284.4 | 300.6 | 430.1 | 266.8 | final |
| May-25 | 4.71 | 4.7835 | 4.6015 | 4.7455 | 9534.35 | 4.3247 | 0.3853 | 32.8 | 285.9 | 299.7 | 430.8 | 268.1 | final |
| Jun-25 | 4.8623 | 5.131 | 4.7175 | 5.0985 | 9835.02 | 4.4611 | 0.4012 | 36.07 | 287.4 | 298.4 | 431.2 | 269.5 | final |
| Jul-25 | 5.5031 | 5.8085 | 4.4465 | 4.4465 | 9770 | 4.4316 | 1.0715 | 37.8 | 290.1 | 297.3 | 431.9 | 272.2 | final |
| Aug-25 | 4.49 | 4.604 | 4.426 | 4.5285 | 9647.6 | 4.3761 | 0.1139 | 38.1 | 290.8 | 296.1 | 432 | 274 | final |
| Sep-25 | 4.6336 | 4.7405 | 4.54 | 4.7405 | 9965.02 | 4.5201 | 0.1135 | 42.83 | 291.6 | 294.8 | 432.6 | 274.6 | final |
| Oct-25 | 4.98 | 5.1205 | 4.761 | 5.038 | 10690 | 4.8489 | 0.1311 | 49.2 | 292.5 | 293 | 433.1 | 275.9 | final |
| Nov-25 | 5.0675 | 5.208 | 4.961 | 5.1445 | 10800 | 4.8988 | 0.1687 | 50.41 | 292.9 | 291.9 | 433.3 | 276.3 | final |
| Dec-25 | 5.42 | 5.731 | 5.1205 | 5.725 | 11768.6 | 5.3382 | 0.0818 | 63.8 | 293.4 | 292.6 | 433.9 | 277 | final |
| Jan-26 | 5.8756 | 5.968 | 5.746 | 5.773 | 13010 | 5.9012 | -0.0256 | 89.29 | 296.7 | 294.9 | 435.8 | 280.4 | final |
| Feb-26 | 5.8292 | 5.9375 | 5.7405 | 5.7405 | 12890 | 5.8468 | -0.0176 | 80.23 | 297.6 | 296.4 | 436.6 | 281.1 | PPI prelim |
| Mar-26 | 5.62 | 5.7725 | 5.542 | 5.735 | 12360.1 | 5.6064 | 0.0136 | 77.4 | 298.5 | 298.8 | 437 | 282.5 | PPI prelim |
| Apr-26 | 5.71 | 5.8455 | 5.6195 | 5.8415 | 12459.3 | 5.6514 | 0.0586 | 75.1 | 299.6 | 300.7 | 437.9 | 283.7 | PPI prelim |
| May-26 | 5.962 | 6.039 | 5.7995 | 6.0285 | 12801.8 | 5.8068 | 0.1552 | 78.3 | 300.9 | 301.6 | 438.4 | 285.2 | PPI prelim |
| Jun-26 | 6.139 | 6.2385 | 6.045 | 6.2385 | 12999.2 | 5.8963 | 0.2427 | 81 |   |   |   |   | MTD thru 6/12 |

**Sheet: Wire calc**

| Magnet wire, lead wire and brazing rod - price build-up |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy build, 200C inverter duty round wire. \$/lb on 80-lb pails, delivered Tucson. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Size | Avg use lb/mo | Adder eff. 1/1/25 | Adder eff. 7/1/26 |   | Next-month estimate | Copper \$/lb | Silver \$/oz |   | Lead wire list | \$/ft at \$4.50 |   |   |
| MW-14 | 14 AWG | 160 | 2.3 | 2.44 |   | Settlements so far | 10 | 10 |   | LW-08 | 0.98 |   |   |
| MW-16 | 16 AWG | 210 | 2.42 | 2.57 |   | Average so far | 6.139 | 81 |   | LW-02 | 2.65 |   |   |
| MW-17 | 17 AWG | 170 | 2.5 | 2.65 |   | Latest settle (6/12) | 6.2385 | 82.655 |   |   |   |   |   |
| MW-18 | 18 AWG | 240 | 2.58 | 2.73 |   | Settlement days left | 11 | 11 |   |   |   |   |   |
| MW-20 | 20 AWG | 120 | 2.86 | 3.03 |   | Estimate | 6.19 | 81.87 |   |   |   |   |   |
|   |   |   |   |   |   | Days left = June 15-30 less Juneteenth (no COMEX settlement). |   |   |   |   |   |   |   |
| Price month | Metal base \$/lb | Base from | 14 AWG | 16 AWG | 17 AWG | 18 AWG | 20 AWG | Blended \$/lb | Lead wire steps | 8 AWG lead \$/ft | 2 AWG lead \$/ft | Silver base \$/oz | 15% rod \$/lb |
| Feb-25 | 4.31 | Jan-25 avg | 6.61 | 6.73 | 6.81 | 6.89 | 7.17 | 6.8251 | 0 | 0.98 | 2.65 | 30.41 | 81.02 |
| Mar-25 | 4.62 | Feb-25 avg | 6.92 | 7.04 | 7.12 | 7.2 | 7.48 | 7.1351 | 0 | 0.98 | 2.65 | 32.19 | 84.92 |
| Apr-25 | 5.02 | Mar-25 avg | 7.32 | 7.44 | 7.52 | 7.6 | 7.88 | 7.5351 | 2 | 1.039 | 2.809 | 33.1 | 86.91 |
| May-25 | 4.73 | Apr-25 avg | 7.03 | 7.15 | 7.23 | 7.31 | 7.59 | 7.2451 | 0 | 0.98 | 2.65 | 32.3 | 85.16 |
| Jun-25 | 4.71 | May-25 avg | 7.01 | 7.13 | 7.21 | 7.29 | 7.57 | 7.2251 | 0 | 0.98 | 2.65 | 32.8 | 86.25 |
| Jul-25 | 4.86 | Jun-25 avg | 7.16 | 7.28 | 7.36 | 7.44 | 7.72 | 7.3751 | 1 | 1.009 | 2.73 | 36.07 | 93.4 |
| Aug-25 | 5.5 | Jul-25 avg | 7.8 | 7.92 | 8 | 8.08 | 8.36 | 8.0151 | 4 | 1.098 | 2.968 | 37.8 | 97.19 |
| Sep-25 | 4.49 | Aug-25 avg | 6.79 | 6.91 | 6.99 | 7.07 | 7.35 | 7.0051 | 0 | 0.98 | 2.65 | 38.1 | 97.84 |
| Oct-25 | 4.63 | Sep-25 avg | 6.93 | 7.05 | 7.13 | 7.21 | 7.49 | 7.1451 | 0 | 0.98 | 2.65 | 42.83 | 108.19 |
| Nov-25 | 4.98 | Oct-25 avg | 7.28 | 7.4 | 7.48 | 7.56 | 7.84 | 7.4951 | 1 | 1.009 | 2.73 | 49.2 | 122.13 |
| Dec-25 | 5.07 | Nov-25 avg | 7.37 | 7.49 | 7.57 | 7.65 | 7.93 | 7.5851 | 2 | 1.039 | 2.809 | 50.41 | 124.77 |
| Jan-26 | 5.42 | Dec-25 avg | 7.72 | 7.84 | 7.92 | 8 | 8.28 | 7.9351 | 3 | 1.068 | 2.889 | 63.8 | 154.06 |
| Feb-26 | 5.88 | Jan-26 avg | 8.18 | 8.3 | 8.38 | 8.46 | 8.74 | 8.3951 | 5 | 1.127 | 3.048 | 89.29 | 209.82 |
| Mar-26 | 5.83 | Feb-26 avg | 8.13 | 8.25 | 8.33 | 8.41 | 8.69 | 8.3451 | 5 | 1.127 | 3.048 | 80.23 | 190 |
| Apr-26 | 5.62 | Mar-26 avg | 7.92 | 8.04 | 8.12 | 8.2 | 8.48 | 8.1351 | 4 | 1.098 | 2.968 | 77.4 | 183.81 |
| May-26 | 5.71 | Apr-26 avg | 8.01 | 8.13 | 8.21 | 8.29 | 8.57 | 8.2251 | 4 | 1.098 | 2.968 | 75.1 | 178.78 |
| Jun-26 | 5.96 | May-26 avg | 8.26 | 8.38 | 8.46 | 8.54 | 8.82 | 8.4751 | 5 | 1.127 | 3.048 | 78.3 | 185.78 |
| Jul-26 est | 6.19 | Jun-26 est | 8.63 | 8.76 | 8.84 | 8.92 | 9.22 | 8.856 | 6 | 1.156 | 3.127 | 81.87 | 193.59 |

**Sheet: Prices**

| What we pay, by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = estimate for next month. Basket is \$ per month at average use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Supplier | Unit | Avg use / mo | Feb-25 | Mar-25 | Apr-25 | May-25 | Jun-25 | Jul-25 | Aug-25 | Sep-25 | Oct-25 | Nov-25 | Dec-25 |
| MW-14 | Magnet wire, hvy, 14 AWG | Gila Valley Magnet Wire | lb | 160 | 6.61 | 6.92 | 7.32 | 7.03 | 7.01 | 7.16 | 7.8 | 6.79 | 6.93 | 7.28 | 7.37 |
| MW-16 | Magnet wire, hvy, 16 AWG | Gila Valley Magnet Wire | lb | 210 | 6.73 | 7.04 | 7.44 | 7.15 | 7.13 | 7.28 | 7.92 | 6.91 | 7.05 | 7.4 | 7.49 |
| MW-17 | Magnet wire, hvy, 17 AWG | Gila Valley Magnet Wire | lb | 170 | 6.81 | 7.12 | 7.52 | 7.23 | 7.21 | 7.36 | 8 | 6.99 | 7.13 | 7.48 | 7.57 |
| MW-18 | Magnet wire, hvy, 18 AWG | Gila Valley Magnet Wire | lb | 240 | 6.89 | 7.2 | 7.6 | 7.31 | 7.29 | 7.44 | 8.08 | 7.07 | 7.21 | 7.56 | 7.65 |
| MW-20 | Magnet wire, hvy, 20 AWG | Gila Valley Magnet Wire | lb | 120 | 7.17 | 7.48 | 7.88 | 7.59 | 7.57 | 7.72 | 8.36 | 7.35 | 7.49 | 7.84 | 7.93 |
| LW-08 | Motor lead wire, EPDM 5 kV, 8 AWG | Gila Valley Magnet Wire | ft | 420 | 0.98 | 0.98 | 1.039 | 0.98 | 0.98 | 1.009 | 1.098 | 0.98 | 0.98 | 1.009 | 1.039 |
| LW-02 | Motor lead wire, EPDM 5 kV, 2 AWG | Gila Valley Magnet Wire | ft | 260 | 2.65 | 2.65 | 2.809 | 2.65 | 2.65 | 2.73 | 2.968 | 2.65 | 2.65 | 2.73 | 2.809 |
| NMN-13 | Slot liner, NMN laminate .013 x 36" | Gila Valley Magnet Wire | lb | 45 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 | 19.35 |
| VAR-H | Dip &amp; bake varnish, polyester, class H | Kessler-Mohave Coatings | gal | 22 | 43.8 | 43.8 | 43.8 | 43.8 | 43.8 | 46 | 46 | 46 | 46 | 46 | 46 |
| ENR-12 | Red insulating enamel, aerosol | Kessler-Mohave Coatings | can | 24 | 10.6 | 10.6 | 10.6 | 10.6 | 10.6 | 11.15 | 11.15 | 11.15 | 11.15 | 11.15 | 11.15 |
| BRG-6309 | Bearing 6309-2Z C3 | Catalina Bearing &amp; Drive | ea | 10 | 46.2 | 46.2 | 46.2 | 46.2 | 46.2 | 48.05 | 48.05 | 48.05 | 48.05 | 48.05 | 48.05 |
| BRG-6313 | Bearing 6313 C3 | Catalina Bearing &amp; Drive | ea | 8 | 88.5 | 88.5 | 88.5 | 88.5 | 88.5 | 92.04 | 92.04 | 92.04 | 92.04 | 92.04 | 92.04 |
| BRG-6316 | Bearing 6316 C3 | Catalina Bearing &amp; Drive | ea | 5 | 161 | 161 | 161 | 161 | 161 | 167.44 | 167.44 | 167.44 | 167.44 | 167.44 | 167.44 |
| BRG-7322 | Thrust bearing 7322 BM (vert. pump mtrs) | Catalina Bearing &amp; Drive | ea | 2 | 742 | 742 | 742 | 742 | 742 | 771.68 | 771.68 | 771.68 | 771.68 | 771.68 | 771.68 |
| ROD-15 | Brazing rod BCuP-5, 15% silver | Speedway Welding &amp; Gas | lb | 3 | 81.02 | 84.92 | 86.91 | 85.16 | 86.25 | 93.4 | 97.19 | 97.84 | 108.19 | 122.13 | 124.77 |
|   | Magnet wire subtotal |   |   |   | 6142.6 | 6421.6 | 6781.6 | 6520.6 | 6502.6 | 6637.6 | 7213.6 | 6304.6 | 6430.6 | 6745.6 | 6826.6 |
|   | Monthly basket |   |   |   | 13034 | 13324.7 | 13756.8 | 13424.4 | 13409.7 | 13799.1 | 14485.7 | 13446.5 | 13603.5 | 13993.3 | 14115.4 |
|   | Varnish and enamel: about 5% increase 7/1/25. Bearings: 4% increase 7/1/25. NMN: 3.1% increase 1/1/26. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026 notices: magnet wire adders up about 6% 7/1/26. Varnish and enamel: 7.5% 7/1/26. Bearings: 4.8% 6/29/26. NMN: no price change, 9 weeks lead time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Quote rates**

| Material rates on Doug's estimating sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| See Notes for when a rate changes. Bearings quoted at actual cost. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | June 2026 check |   |   |   |   |   |   |
| Material | Unit | Rate on sheet | In effect since | Previous rate | Jun-26 price | Jul-26 estimate | Higher of the two | Sheet before 6/16 | Higher vs sheet | Change? (3% or more) | New rate |
| Magnet wire, round, all sizes (blended) | lb | 8.9 | 2026-06-16 | 8.45 | 8.4751 | 8.856 | 8.856 | 8.45 | 0.048 | Yes | 8.9 |
| Lead wire, 8 AWG | ft | 1.13 | 2026-01-20 | 1.07 | 1.127 | 1.156 | 1.156 | 1.13 | 0.023 | No | 1.13 |
| Lead wire, 2 AWG | ft | 3.05 | 2026-01-20 | 2.89 | 3.048 | 3.127 | 3.127 | 3.05 | 0.0252 | No | 3.05 |
| Slot liner, NMN | lb | 19.95 | 2026-01-20 | 19.35 | 19.95 | 19.95 | 19.95 | 19.95 | 0 | No | 19.95 |
| Dip &amp; bake varnish | gal | 49.45 | 2026-06-16 | 46 | 46 | 49.45 | 49.45 | 46 | 0.075 | Yes | 49.45 |
| Red insulating enamel | can | 12 | 2026-06-16 | 11.15 | 11.15 | 11.99 | 11.99 | 11.15 | 0.0753 | Yes | 12 |
| Brazing rod, 15% silver | lb | 193.6 | 2026-06-16 | 183.85 | 185.78 | 193.59 | 193.59 | 183.85 | 0.053 | Yes | 193.6 |

**Sheet: Stock**

| On hand and on order |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counted Friday June 12, 2026 - Clyde |   |   |   |   |   |   |
| Item | Description | Unit | On hand | On order | Smallest package we can buy | Remarks |
| MW-14 | Magnet wire, hvy, 14 AWG | lb | 95 | 0 | 80 lb pail |   |
| MW-16 | Magnet wire, hvy, 16 AWG | lb | 120 | 0 | 80 lb pail |   |
| MW-17 | Magnet wire, hvy, 17 AWG | lb | 60 | 0 | 80 lb pail | one open pail |
| MW-18 | Magnet wire, hvy, 18 AWG | lb | 150 | 0 | 80 lb pail |   |
| MW-20 | Magnet wire, hvy, 20 AWG | lb | 115 | 0 | 80 lb pail |   |
| LW-08 | Motor lead wire, EPDM 5 kV, 8 AWG | ft | 300 | 0 | 500 ft reel |   |
| LW-02 | Motor lead wire, EPDM 5 kV, 2 AWG | ft | 210 | 0 | 250 ft reel |   |
| NMN-13 | Slot liner, NMN laminate .013 x 36" | lb | 75 | 0 | 50 lb roll | 1 full roll + part |
| VAR-H | Dip &amp; bake varnish, polyester, class H | gal | 18 | 0 | 55 gal drum | in tank topped up 6/10, not counted |
| ENR-12 | Red insulating enamel, aerosol | can | 20 | 0 | case of 12 |   |
| BRG-6309 | Bearing 6309-2Z C3 | ea | 14 | 0 | 1 |   |
| BRG-6313 | Bearing 6313 C3 | ea | 9 | 0 | 1 |   |
| BRG-6316 | Bearing 6316 C3 | ea | 6 | 0 | 1 |   |
| BRG-7322 | Thrust bearing 7322 BM (vert. pump mtrs) | ea | 3 | 0 | 1 |   |
| ROD-15 | Brazing rod BCuP-5, 15% silver | lb | 4 | 0 | 1 lb tube |   |
|   | Scrap: burnt-out winding copper, 4 gaylords, about 1,900 lb on the floor scale (gaylords tared). |   |   |   |   |   |

**Sheet: Buy ahead**

| Buying ahead of the July increases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Clyde's June 12 count, June price against July estimate. Limit is 2 x monthly use, on hand plus on order; one smallest package is always allowed. Proposed, not ordered yet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Unit | Avg use / mo | On hand | On order | 60-day limit | Room | Package size | Packages that fit | Packages to order | Quantity | On hand + order after | Days of use after | June price | July estimate |
| MW-14 | Magnet wire, hvy, 14 AWG | lb | 160 | 95 | 0 | 320 | 225 | 80 | 2 | 2 | 160 | 255 | 47.8125 | 8.26 | 8.63 |
| MW-16 | Magnet wire, hvy, 16 AWG | lb | 210 | 120 | 0 | 420 | 300 | 80 | 3 | 3 | 240 | 360 | 51.4286 | 8.38 | 8.76 |
| MW-17 | Magnet wire, hvy, 17 AWG | lb | 170 | 60 | 0 | 340 | 280 | 80 | 3 | 3 | 240 | 300 | 52.9412 | 8.46 | 8.84 |
| MW-18 | Magnet wire, hvy, 18 AWG | lb | 240 | 150 | 0 | 480 | 330 | 80 | 4 | 4 | 320 | 470 | 58.75 | 8.54 | 8.92 |
| MW-20 | Magnet wire, hvy, 20 AWG | lb | 120 | 115 | 0 | 240 | 125 | 80 | 1 | 1 | 80 | 195 | 48.75 | 8.82 | 9.22 |
| LW-08 | Motor lead wire, EPDM 5 kV, 8 AWG | ft | 420 | 300 | 0 | 840 | 540 | 500 | 1 | 1 | 500 | 800 | 57.1429 | 1.127 | 1.156 |
| LW-02 | Motor lead wire, EPDM 5 kV, 2 AWG | ft | 260 | 210 | 0 | 520 | 310 | 250 | 1 | 1 | 250 | 460 | 53.0769 | 3.048 | 3.127 |
| NMN-13 | Slot liner, NMN laminate .013 x 36" | lb | 45 | 75 | 0 | 90 | 15 | 50 | 0 | 1 | 50 | 125 | 83.3333 | 19.95 | 19.95 |
| VAR-H | Dip &amp; bake varnish, polyester, class H | gal | 22 | 18 | 0 | 44 | 26 | 55 | 0 | 1 | 55 | 73 | 99.5455 | 46 | 49.45 |
| ENR-12 | Red insulating enamel, aerosol | can | 24 | 20 | 0 | 48 | 28 | 12 | 2 | 2 | 24 | 44 | 55 | 11.15 | 11.99 |
| BRG-6309 | Bearing 6309-2Z C3 | ea | 10 | 14 | 0 | 20 | 6 | 1 | 6 | 6 | 6 | 20 | 60 | 48.05 | 50.36 |
| BRG-6313 | Bearing 6313 C3 | ea | 8 | 9 | 0 | 16 | 7 | 1 | 7 | 7 | 7 | 16 | 60 | 92.04 | 96.46 |
| BRG-6316 | Bearing 6316 C3 | ea | 5 | 6 | 0 | 10 | 4 | 1 | 4 | 4 | 4 | 10 | 60 | 167.44 | 175.48 |
| BRG-7322 | Thrust bearing 7322 BM (vert. pump mtrs) | ea | 2 | 3 | 0 | 4 | 1 | 1 | 1 | 1 | 1 | 4 | 60 | 771.68 | 808.72 |
| ROD-15 | Brazing rod BCuP-5, 15% silver | lb | 3 | 4 | 0 | 6 | 2 | 1 | 2 | 0 | 0 | 4 | 40 | 185.78 | 193.59 |
|   | Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | of which the price-increase orders (without NMN) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Gila Valley June limit: 150% of average month, lb |   |   |   |   | 1350 | Counts everything shipped in June. Confirm with Gabriel what we have already taken. |   |   |   |   |   |   |   |   |
|   | Magnet wire in this order, lb |   |   |   |   | 1040 |   |   |   |   |   |   |   |   |   |
|   | Room left under the Gila limit, lb |   |   |   |   | 310 |   |   |   |   |   |   |   |   |   |
|   | NMN second roll - needs Judith's OK (past 60 days) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Days of NMN on hand, no order |   |   |   |   | 50 | Runs out about August 1. A roll ordered June 16 at 9 weeks lands about August 18. |   |   |   |   |   |   |   |   |
|   | On hand + on order with two rolls, lb |   |   |   |   | 175 |   |   |   |   |   |   |   |   |   |
|   | Days of use with two rolls |   |   |   |   | 116.667 |   |   |   |   |   |   |   |   |   |
|   | Cost of two rolls, \$ |   |   |   |   | 1995 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scrap log**

| Burnt winding copper sold (No. 2) |   |   |   |   |   |
|---|---|---|---|---|---|
| All loads to Barrio Libre Metals |   |   |   |   |   |
| Date | Pounds | Price \$/lb | Proceeds | COMEX settle that day | Price as % of COMEX |
| 2025-02-20 | 1220 | 3.7 | 4514 | 4.6475 | 0.7961 |
| 2025-05-08 | 1310 | 3.65 | 4781.5 | 4.6875 | 0.7787 |
| 2025-07-24 | 1640 | 3.85 | 6314 | 5.6765 | 0.6782 |
| 2025-10-15 | 1180 | 4 | 4720 | 5.035 | 0.7944 |
| 2025-12-18 | 1350 | 4.3 | 5805 | 5.495 | 0.7825 |
| 2026-02-26 | 1275 | 4.55 | 5801.25 | 5.825 | 0.7811 |
| 2026-04-16 | 1450 | 4.5 | 6525 | 5.7165 | 0.7872 |

## materials\_market\_update\_2026-06.docx

[Open the file](output/materials_market_update_2026-06.docx) · Word document, 139 KB

To: Judith Gonzales, Doug McDonald, Clyde Nunez  
From: Selam Thibodeaux, Purchasing  
Date: Monday, June 15, 2026 (prices through Friday, June 12)

#### Judith: one decision for you

**Slot liner: OK to order two 50 lb rolls instead of one? It goes past your 60 days.** I recommend two (\$1,995). That makes 175 lb on hand and on order, about 117 days of use. New NMN is nine weeks out and Gila has none to spare. Our 75 lb runs out about August 1, and a roll ordered June 16 lands about August 18. One roll is inside your rules and should go in now either way. The price is not going up, so this saves nothing; it keeps jobs moving, because 60 days of stock cannot cover a nine week wait.

#### Short version

- **The market backs every increase except Kessler-Mohave’s.** Yes to buying ahead on all of them, inside your 60-day rules: about \$15,300 of material we will use anyway, saving \$753.

- **Do not fill the shop with wire.** Buy July’s wire now at June’s price and stop there.

- **Doug: four rates go up tomorrow, June 16.** Magnet wire, varnish, red enamel and brazing rod.

- **Clyde: haul the burnt copper this week.** About \$9,120, and the price is only good through Friday.

- **The monthly basket is \$15,225 in June, +1.9% from May.** I expect about \$15,893 in July (+4.4%).

#### The supplier letters

| **Letter**                                                   | **Does the market back it?**                                                                                                                         | **Buy ahead?**                                                                        | **Order by**      | **Saves** |
|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|-------------------|-----------|
| **Gila Valley, magnet wire.** Adders up about 6% July 1      | **Yes.** Most mills have announced the same and none has backed off. First change since January 2025. Their \$5.96 June copper base also checks out. | **Yes.** 13 pails, 1,040 lb, \$8,802: 2 of 14 AWG, 3 of 16, 3 of 17, 4 of 18, 1 of 20 | Wed June 24, noon | \$395     |
| **Gila Valley, lead wire.** No list change; July copper step | **Yes.** It follows COMEX.                                                                                                                           | **Yes.** One 500 ft reel of 8 AWG, one 250 ft reel of 2 AWG, \$1,326                  | Wed June 24, noon | \$34      |
| **Gila Valley, NMN.** Price held; nine weeks                 | **The shortage is real.** The paper mills are on allocation until about September.                                                                   | **Yes, for supply.** One roll now, two if you approve                                 | Now               | \$0       |
| **Kessler-Mohave.** Varnish and enamel up 7.5% July 1        | **No.** Over a year, resins are up 0.6% and coatings 1.8%. Styrene is down 4% since January.                                                         | **Yes, and push back.** One drum, two cases of red enamel, \$2,798                    | Mon June 22       | \$210     |
| **Catalina.** Bearings up 4.8% June 29                       | **Yes.** Bearing producer prices are up 5.2% in a year and bearing steel rose again in May.                                                          | **Yes.** 6 of 6309, 7 of 6313, 4 of 6316, 1 of 7322, \$2,374                          | Fri June 26, 5 pm | \$114     |

- Savings are against my July estimate. The drum takes us to 100 days of varnish, allowed as the smallest package. It needs to be kept between 50 and 80 degrees, Clyde.

- I will ask Kessler-Mohave to hold the increase to 2%. On varnish alone that is worth about \$670 a year.

- Gila caps June magnet wire at 1,350 lb in total. I will confirm that what we have already taken this month leaves room for 1,040.

#### June 30 and copper, in plain English

**What it is.** June 30 is the due date for a government report on the copper market. The White House will use it to decide on a tariff on refined copper, 15% from 2027 and 30% from 2028. The report is due; the decision has no deadline. June 30 could bring news or nothing.

**Why it matters to us.** We pay the New York price, and buyers rushing metal in ahead of a tariff have pushed it above London’s. The gap was a penny in March and \$0.32 on Friday. Last July it was \$1.40, and it vanished in a day when refined copper was left out.

**What could happen.** If the tariff is dropped, losing the gap takes New York from \$6.24 to about \$5.92, maybe lower, since U.S. stocks have tripled in a year. If it is confirmed at 15%, New York could go to about \$6.80. Nobody knows which: the newsletter’s 11 forecasters run from \$5.20 to \$6.90 for the summer quarter, with the middle at \$6.00.

**Why July’s wire, and no more.** Gila bills us last month’s average: \$5.96 for June and, I estimate, \$6.19 for July. Nearly half of July’s number is already set, so copper would have to average under about \$5.50 for the rest of June before buying now lost money. What I want to order, plus what we have, is used up by early August. Anything beyond that is August wire, and June 30 could move August’s price either way. We can wait: if copper jumps, we can still order in July at July’s base, unless Gila caps us again. If it drops, we buy as little as we can until August. Last August we paid a \$5.50 base while copper traded near \$4.50.

(picture: Line chart of monthly average COMEX and LME copper, May 2025 to June 12, 2026. COMEX spiked above LME in July 2025, fell back in August, and has pulled ahead again since April 2026.)

#### The markets

|                         | **May-26** | **Apr-26** | **Change** | **3 months ago** | **Year ago** | **Year change** | **June to date** |
|-------------------------|------------|------------|------------|------------------|--------------|-----------------|------------------|
| COMEX copper, \$/lb     | 5.96       | 5.71       | +4.4%      | 5.83             | 4.71         | +26.6%          | 6.14             |
| LME copper, \$/lb       | 5.81       | 5.65       | +2.7%      | 5.85             | 4.32         | +34.3%          | 5.90             |
| Silver, \$/oz           | 78.30      | 75.10      | +4.3%      | 80.23            | 32.80        | +138.7%         | 81.00            |
| PPI bearings            | 300.9      | 299.6      | +0.4%      | 297.6            | 285.9        | +5.2%           |                  |
| PPI plastic resins      | 301.6      | 300.7      | +0.3%      | 296.4            | 299.7        | +0.6%           |                  |
| PPI paints & coatings   | 438.4      | 437.9      | +0.1%      | 436.6            | 430.8        | +1.8%           |                  |
| PPI motors & generators | 285.2      | 283.7      | +0.5%      | 281.1            | 268.1        | +6.4%           |                  |

#### What we pay, and Doug’s rates

|                             | **May-26** | **Jun-26** | **Jul-26 est.** | **Jul vs Jun** | **Rate on sheet** | **From June 16** |
|-----------------------------|------------|------------|-----------------|----------------|-------------------|------------------|
| Magnet wire, blended, \$/lb | 8.23       | 8.48       | 8.86            | +4.5%          | 8.45              | **8.90**         |
| Lead wire, 8 AWG, \$/ft     | 1.10       | 1.13       | 1.16            | +2.6%          | 1.13              | stays            |
| Lead wire, 2 AWG, \$/ft     | 2.97       | 3.05       | 3.13            | +2.6%          | 3.05              | stays            |
| NMN slot liner, \$/lb       | 19.95      | 19.95      | 19.95           | no change      | 19.95             | stays            |
| Varnish, \$/gal             | 46.00      | 46.00      | 49.45           | +7.5%          | 46.00             | **49.45**        |
| Red enamel, \$/can          | 11.15      | 11.15      | 11.99           | +7.5%          | 11.15             | **12.00**        |
| 15% silver rod, \$/lb       | 178.78     | 185.78     | 193.59          | +4.2%          | 183.85            | **193.60**       |
| Bearing 6316 C3, each       | 167.44     | 167.44     | 175.48          | +4.8%          | at cost           | at cost          |
| Monthly basket              | \$14,947   | \$15,225   | \$15,893        | +4.4%          |                   |                  |

Lead wire is 2.3% and 2.5% over the sheet, under our 3% line. Doug, bearings are not on your sheet, but quotes are good for 30 days. Unless we hold the bearing for the job, use the June 29 prices: 6309 \$50.36, 6313 \$96.46, 6316 \$175.48, 7322 \$808.72.

#### Scrap

Haul all four gaylords in one load. Barrio Libre pays \$4.80 a pound at 1,000 lb and up: about \$9,120 for 1,900 lb, the best price in our log. It is 76.9% of COMEX, a little under our usual 78 to 79%, because they price off the world market. Against London it is 81%; the last three loads were 80%. So waiting for New York to climb would not bring us much; last July we got only 68% of COMEX. Friday is Juneteenth, so aim for Wednesday or Thursday. It must be clean, with no slot liner or steel.

#### Watching for July

- **Slot liner gap:** even ordering now, we are about 25 lb short in the first half of August. I will call around for a roll. DMD liner is available in two weeks but usually carries a lower temperature rating, so Doug would have to say which jobs can take it.

- **July 1, Gila’s July base:** at \$6.25 or more, lead wire steps up again and both lead wire rates would change.
