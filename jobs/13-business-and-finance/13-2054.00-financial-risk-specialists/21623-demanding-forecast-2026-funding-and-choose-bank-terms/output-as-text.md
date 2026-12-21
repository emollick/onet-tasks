# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OFC\_2026\_line\_forecast.xlsx

[Open the file](output/OFC_2026_line_forecast.xlsx) · Excel workbook, 241 KB

**Sheet: Summary**

| Ossabaw Freight Capital: 2026 line forecast and the three decisions |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything on this page is live. Change the yellow cells on the Inputs sheet and it recalculates. |   |   |   |   |   |
|   | Low | Best estimate | High | Conference +4% | As requested (Best) |
| Loaded imports, 2026 vs 2025 | -0.1205 | -0.0639 | -0.0073 | 0.0404 | -0.0639 |
| Invoice purchases, 2026 | 211,829,748.27 | 227,887,489.39 | 244,065,982.02 | 247,753,604.42 | 230,905,687.32 |
| change from 2025 | -0.1643 | -0.1009 | -0.0371 | -0.0225 | -0.089 |
| Highest net funds employed, March on | 26,924,488.20 | 29,682,314.06 | 32,558,391.03 | 31,649,668.31 | 30,993,057.83 |
| Highest line balance, March on | 21,203,416.17 | 23,805,029.92 | 26,446,455.19 | 25,567,013.57 | 26,006,709.74 |
| month | 2026-10-01 | 2026-10-01 | 2026-11-01 | 2026-10-01 | 2026-10-01 |
| Lowest room, highest Friday (minimum \$750,000) | 1,246,053.21 | 1,017,316.98 | -1,520,585.74 | -3,041,117.66 | -919792 |
| month | 2027-02-01 | 2027-02-01 | 2027-02-01 | 2027-02-01 | 2026-11-01 |
| months below \$750,000 | 0 | 0 | 6 | 4 | 10 |
| Highest Senior Leverage (maximum 4.00) | 3.3238 | 3.6488 | 3.9646 | 4.0874 | 4.6892 |
| Distribution test | Pass | Pass | FAIL | FAIL | Pass |
| Every bank test met, all months? | Yes | Yes | NO | NO | NO |
| Net income, 2026 (2025: \$1,070,221) | 226466 | 478654 | 732199 | 792741 | 468220 |
| Room left in the tightest month after my safety margin | 246053 | 17317 | -2,520,585.74 | -4,041,117.66 | -1,919,792.28 |
| Charge-offs to average net funds employed, 2026 (maximum 2.0%) | 0.0073 | 0.0074 | 0.0074 | 0.0074 | 0.0073 |
| The plans being compared |   |   |   |   |   |
|   | Recommended | As requested |   |   |   |
| Bank option (A, B or C) | C | B |   |   |   |
| Overline start (Option C only; first of a month) | 2026-09-01 | 2026-09-01 |   |   |   |
| Halcyondale: 0 none, 1 all debtors, 2 leave out Calder Ridge, 3 leave out Calder Ridge and Bayline | 2 | 1 |   |   |   |
| Halcyondale advance rate | 0.9 | 0.9 |   |   |   |
| Halcyondale discount fee, % of invoice | 0.0155 | 0.0155 |   |   |   |
| Halcyondale start | 2026-09-01 | 2026-09-01 |   |   |   |
| Member distribution, first payment (\$) | 0 | 900000 |   |   |   |
| month paid | 2026-04-01 | 2026-04-01 |   |   |   |
| Member distribution, second payment (\$) | 750000 | 0 |   |   |   |
| month paid | 2027-01-01 | 2027-01-01 |   |   |   |
| Where to look |   |   |   |   |   |
| Inputs | change assumptions and the plan here |   |   |   |   |
| Forecast | the five measures, month by month, three cases, with charts |   |   |   |   |
| Options | cost and fit of A, B and C; which month the Overline should start |   |   |   |   |
| Plan combinations | Halcyondale and distribution choices, stress tests (snapshot) |   |   |   |   |
| Blue tabs | how each assumption was measured |   |   |   |   |
| Calc tabs | full monthly working, one per case |   |   |   |   |
| Notes and checks | my judgments and the reconciliations |   |   |   |   |
| High and Conference columns apply the plan with no corrective action. See Plan combinations, part 3, for what brings the High case back inside the terms. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue text on yellow = an input. Columns by plan (section A) and by case (section B). |   |   |   |   |   |
| A. Decisions |   |   |   |   |   |
|   | Recommended | As requested |   |   | Note |
| Bank option (A, B or C) | C | B |   |   | As requested = Dwight's note of January 12. |
| Overline start (Option C only; first of a month) | 2026-09-01 | 2026-09-01 |   |   | 120 days from this date. September 1 runs to December 29. |
| Halcyondale: 0 none, 1 all debtors, 2 leave out Calder Ridge, 3 leave out Calder Ridge and Bayline | 2 | 1 |   |   | Halcyondale has agreed to leave out up to two debtors if that holds the 90% advance. |
| Halcyondale advance rate | 0.9 | 0.9 |   |   | As proposed. |
| Halcyondale discount fee, % of invoice | 0.0155 | 0.0155 |   |   | As proposed. |
| Halcyondale start | 2026-09-01 | 2026-09-01 |   |   | Whole open book (90 days and under) is bought on day one. |
| Member distribution, first payment (\$) | 0 | 900000 |   |   | On top of tax distributions. |
| month paid | 2026-04-01 | 2026-04-01 |   |   |   |
| Member distribution, second payment (\$) | 750000 | 0 |   |   | The remaining \$150,000 is planned for March 2027, after this forecast ends. Use both payments to test a split. |
| month paid | 2027-01-01 | 2027-01-01 |   |   | Last Friday of the month assumed (January 29, 2027). |
| B. Business assumptions by case |   |   |   |   |   |
|   | Low | Best | High | Conference | Where it comes from |
| Use the Conference growth rates? (1 yes, 0 no) | 0 | 0 | 0 | 1 | 1 replaces my harbor forecast with the Conference quarterly growth rates in section C. |
| Loaded imports vs the Sep to Dec 2025 pace, once fully in effect | -0.075 | 0 | 0.075 | 0 | Builds in evenly over January to June. Best holds the late-2025 seasonally adjusted pace. +/-7.5% is about one-in-ten either side, given my method's misses since 2019 (Harbor sheet). |
| Unannounced loss of general-book clients, per year | 0.06 | 0.04 | 0.025 | 0.04 | General book lost 5.5% to 6% of volume a year in 2024 and 2025. Jesup (about 2%) is shown separately, so 4% remains. |
| Shrinkage of the Golden Isles accounts, per year | 0.16 | 0.12 | 0.08 | 0.12 | Four of eleven are gone and the remaining seven shrank about 6% a year after allowing for harbor volume. |
| Win rate on open deals (excluding Halcyondale) | 0.27 | 0.34 | 0.41 | 0.34 | 25 of 73 closed deals won = 34%. Rep probabilities averaged 65% over the same deals. |
| Volume achieved as % of volume at proposal | 0.53 | 0.58 | 0.63 | 0.58 | Sixth-month volume over proposed volume, 23 won deals: 58%. |
| Further new clients starting per month, from April | 0.5 | 0.67 | 0.85 | 0.67 | 8 starts a year in 2023, 2024 and 2025 = 0.67 a month. |
| Full monthly volume of a typical new client (\$) | 165000 | 165000 | 165000 | 165000 | Average sixth-month purchases of the 23 won deals. |
| Halcyondale volume vs its own 2024 and 2025 average | 0.95 | 1 | 1.05 | 1 | 100% is \$2.18 million a month before any debtor is left out. The \$2.6 million quoted was reached in one month of 24. |
| Calder Ridge days to pay | 51 | 51 | 51 | 51 | 50.8, 50.5 and 50.9 days in the last three months. Was 34 until July 2025. Keep between 31 and 58. |
| All other debtors, days to pay | 39.5 | 39.5 | 39.5 | 39.5 | Dollar-weighted average for 24 months; no drift. Keep between 31 and 58. |
| C. General assumptions |   |   |   |   |   |
|   | Value |   |   |   | Where it comes from |
| Purchases response to harbor volume (elasticity) | 0.8 |   |   |   | Same-client purchases against loaded imports, 36 months: 0.84 (standard error 0.06), and no separate trend. 0.80 rounds for the non-harbor accounts. |
| Effect of working days on gate volume (exponent) | 0.8 |   |   |   | Regression on 2018 to 2024, excluding 2020 and 2021: 0.78 to 0.80. |
| Extra monthly volume as newest accounts finish ramping (\$) | 30000 |   |   |   | Mainly Riceboro, due at full volume by February (account notes). |
| Share of January that Jesup still sells us | 0.5 |   |   |   | Last schedule in the week of January 12. |
| Average balance vs formula | 1.04 |   |   |   | Calibration sheet, 22 months. |
| Highest Friday vs formula | 1.091 |   |   |   | Calibration sheet, 22 months, standard deviation 2.6%. |
| Month-end balance vs formula | 1.014 |   |   |   | Calibration sheet. Month end is lower because the large debtors pay in the last business days. |
| Over-90-day share of net funds employed | 0.0105 |   |   |   | Weekly certificates ran 0.9% to 1.3% in 2025. |
| Operating expense per month (\$) | 247270 |   |   |   | 2025 total of \$2,880,814 plus 3%, spread evenly. |
| Late and other fees, % of discount fees | 0.034 |   |   |   | 3.4% in both years. |
| Provision for credit losses, % of discount fees | 0.037 |   |   |   | 2025 actual. 3.0% in 2024. |
| Tax distributions, % of net income | 0.4 |   |   |   | The most the term sheet allows. Paid April, June, September and January. |
| One-time credit loss, to test a shock (\$) | 0 |   |   |   | Zero in all cases. Enter a loss to see the effect on room and leverage. |
| month of the loss | 2026-09-01 |   |   |   |   |
| Tax distribution in January 2026 (\$) | 101000 |   |   |   | 40% of fourth-quarter 2025 net income. |
| All-in rate on the existing line to February 27 | 0.0664 |   |   |   | December 2025 interest over average line. |
| My safety margin above the bank's \$750,000 (\$) | 250000 |   |   |   | About one standard deviation of my forecast room in October and November, plus the gap between Fridays and the true daily peak. |
| Term SOFR (bank, January 8) | Q1 2026 | Q2 2026 | Q3 2026 | Q4 2026 |   |
| rate | 0.0367 | 0.036 | 0.0345 | 0.0332 |   |
| Q1 2027 | 0.0325 |   |   |   |   |
| Conference growth on same quarter of 2025 | 0.015 | 0.03 | 0.045 | 0.07 | Bulletin 26-01. January and February 2027 in this case: 4% above the same month of 2026. |
| D. Bank terms (term sheet LF-2026-0117) |   |   |   |   |   |
|   | A | B | C | Existing | Note |
| Commitment, or base (\$) | 23000000 | 30000000 | 22000000 | 27000000 |   |
| Seasonal Overline (\$) | 0 | 0 | 4500000 | 0 | One period of 120 consecutive days. |
| Margin over SOFR | 0.026 | 0.0235 | 0.026 |   |   |
| Unused fee | 0.0025 | 0.005 | 0.0025 |   |   |
| Minimum usage, % of commitment | 0 | 0.7 | 0 |   | Margin is charged on the shortfall each quarter. |
| Closing fee, % of commitment incl. Overline | 0.0025 | 0.0025 | 0.0025 |   |   |
| Overline reservation fee (\$) | 0 | 0 | 15000 |   |   |
| Debtor limit, % of net funds employed | 0.2 | 0.2 | 0.2 | 0.25 | Falls from 25% to 20% on February 27. |

… (6 more rows in the original file)

**Sheet: Forecast**

| Month-by-month forecast, January 2026 to February 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recommended plan as set on Inputs. Line and room are at the highest Friday of the month, because the covenant applies at all times. \$ unless stated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loaded imports at the harbor (boxes) | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2026 total |
| Low | 101803 | 92958.2 | 86450.1 | 98917.3 | 93275.1 | 99658.8 | 104258 | 100969 | 105011 | 116128 | 99276.1 | 93651.4 | 91709.5 | 88191.1 | 1,192,356.36 |
| Best estimate | 103092 | 95341.8 | 89818.3 | 104123 | 99493.4 | 107739 | 112712 | 109156 | 113525 | 125544 | 107326 | 101245 | 99145.4 | 95341.8 | 1,269,114.70 |
| High | 104380 | 97725.3 | 93186.4 | 109330 | 105712 | 115820 | 121165 | 117342 | 122040 | 134960 | 115375 | 108838 | 106581 | 102492 | 1,345,873.04 |
| Invoice purchases, gross | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2026 total |
| Low | 19,324,456.37 | 17,585,014.20 | 15,152,938.22 | 16,890,572.50 | 16,123,936.21 | 17,010,052.80 | 17,629,795.58 | 17,175,873.10 | 19,016,147.42 | 20,594,057.93 | 18,101,602.95 | 17,225,300.99 | 16,943,430.85 | 16,408,902.98 | 211,829,748.27 |
| Best estimate | 19,555,558.33 | 18,025,766.25 | 15,757,324.05 | 17,829,502.01 | 17,276,151.52 | 18,500,522.66 | 19,248,739.71 | 18,823,379.55 | 20,936,877.87 | 22,743,881.71 | 20,051,520.32 | 19,138,265.42 | 18,881,836.84 | 18,340,635.75 | 227,887,489.39 |
| High | 19,779,409.45 | 18,455,853.17 | 16,351,485.05 | 18,761,543.73 | 18,427,383.92 | 19,997,706.42 | 20,879,778.65 | 20,487,075.41 | 22,884,441.10 | 24,925,812.63 | 22,032,266.76 | 21,083,225.74 | 20,854,663.17 | 20,308,606.17 | 244,065,982.02 |
| Net funds employed, highest Friday | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Highest |
| Low | 26,416,050.21 | 26,052,816.07 | 22,496,837.54 | 21,607,579.61 | 22,544,704.89 | 22,405,748.34 | 23,468,958.36 | 23,396,699.19 | 25,532,394.40 | 26,924,488.20 | 26,850,160.47 | 24,697,922.57 | 23,239,597.31 | 23,468,756.59 | 26,924,488.20 |
| Best estimate | 26,532,103.96 | 26,461,194.41 | 23,155,286.62 | 22,584,407.55 | 23,907,353.63 | 24,125,281.81 | 25,542,016.81 | 25,575,420.09 | 28,056,241.69 | 29,678,069.69 | 29,682,314.06 | 27,384,572.54 | 25,846,527.58 | 26,177,789.99 | 29,682,314.06 |
| High | 26,644,526.52 | 26,858,336.04 | 23,799,309.57 | 23,548,939.60 | 25,263,290.65 | 25,846,909.82 | 27,626,332.35 | 27,772,054.05 | 30,614,423.04 | 32,471,876.12 | 32,558,391.03 | 30,115,273.31 | 28,498,662.77 | 28,936,418.43 | 32,558,391.03 |
| Net funds employed, month end | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Highest |
| Low | 24,389,748.63 | 22,012,381.38 | 19,713,111.09 | 20,946,841.15 | 20,502,971.64 | 21,392,988.88 | 21,943,332.66 | 21,537,484.27 | 24,242,956.27 | 25,559,966.02 | 24,172,250.09 | 22,117,207.27 | 21,367,473.33 | 22,306,939.01 | 25,559,966.02 |
| Best estimate | 24,605,474.58 | 22,479,742.16 | 20,418,623.52 | 22,029,172.59 | 21,880,874.79 | 23,177,605.68 | 23,935,100.10 | 23,580,648.27 | 26,673,500.96 | 28,210,510.65 | 26,755,245.30 | 24,555,618.30 | 23,794,878.91 | 24,910,692.81 | 28,210,510.65 |
| High | 24,814,450.70 | 22,934,402.36 | 21,110,954.38 | 23,101,566.58 | 23,255,621.66 | 24,968,131.95 | 25,940,308.88 | 25,642,688.53 | 29,138,146.22 | 30,900,840.45 | 29,379,273.14 | 27,034,954.96 | 26,265,388.06 | 27,563,103.34 | 30,900,840.45 |
| Line balance, highest Friday | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Highest |
| Low | 20,857,505.92 | 20,569,850.33 | 17,027,966.41 | 16,107,611.62 | 17,037,420.29 | 16,878,689.50 | 17,904,678.00 | 17,804,601.81 | 19,888,539.51 | 21,203,416.17 | 21,100,307.27 | 18,930,900.82 | 18,275,765.30 | 18,492,931.25 | 21,203,416.17 |
| Best estimate | 20,969,110.61 | 20,966,114.88 | 17,664,490.43 | 17,046,873.81 | 18,344,275.50 | 18,531,954.84 | 19,886,397.60 | 19,866,722.18 | 22,292,999.40 | 23,805,029.92 | 23,751,859.07 | 21,408,652.64 | 20,693,276.15 | 20,982,683.02 | 23,805,029.92 |
| High | 21,077,220.17 | 21,351,456.71 | 18,287,060.92 | 17,974,426.67 | 19,645,030.10 | 20,187,788.63 | 21,879,704.66 | 21,946,891.56 | 24,731,627.22 | 26,446,334.11 | 26,446,455.19 | 23,929,209.96 | 23,154,953.81 | 23,520,585.74 | 26,446,455.19 |
| Line balance, month end | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Highest |
| Low | 18,831,204.34 | 16,529,415.63 | 14,244,239.97 | 15,446,873.16 | 14,995,687.05 | 15,865,930.04 | 16,379,052.30 | 15,945,386.89 | 18,599,101.38 | 19,838,893.99 | 18,422,396.88 | 16,350,185.53 | 16,403,641.32 | 17,331,113.67 | 19,838,893.99 |
| Best estimate | 19,042,481.23 | 16,984,662.63 | 14,927,827.33 | 16,491,638.85 | 16,317,796.66 | 17,584,278.71 | 18,279,480.89 | 17,871,950.36 | 20,910,258.68 | 22,337,470.89 | 20,824,790.31 | 18,579,698.40 | 18,641,627.48 | 19,715,585.84 | 22,337,470.89 |
| High | 19,247,144.35 | 17,427,523.03 | 15,598,705.72 | 17,527,053.65 | 17,637,361.12 | 19,309,010.75 | 20,193,681.19 | 19,817,526.03 | 23,255,350.40 | 24,875,298.44 | 23,267,337.30 | 20,848,891.61 | 20,921,679.10 | 22,147,270.65 | 24,875,298.44 |
| Our room: Excess Availability, highest Friday (minimum \$750,000) | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Lowest |
| Low | 1,360,373.51 | 1,342,521.95 | 1,658,209.61 | 1,860,416.62 | 1,745,994.52 | 1,765,063.36 | 1,654,546.61 | 1,658,845.97 | 1,586,119.11 | 1,442,097.74 | 1,482,691.45 | 1,841,904.40 | 1,270,479.01 | 1,246,053.21 | 1,246,053.21 |
| Best estimate | 1,346,378.73 | 1,289,734.21 | 1,577,329.34 | 1,742,799.07 | 1,583,222.91 | 1,552,458.54 | 1,406,797.59 | 1,411,714.59 | 1,304,404.08 | 1,156,452.54 | 1,213,193.23 | 1,623,826.71 | 1,045,592.04 | 1,017,316.98 | 1,017,316.98 |
| High | 1,332,824.97 | 1,238,418.27 | 1,498,326.33 | 1,626,735.54 | 1,421,129.26 | 1,339,272.38 | 120295 | 53108.4 | 1,017,398.64 | 53665.9 | 53544.8 | 1,399,993.54 | -1,154,953.81 | -1,520,585.74 | -1,520,585.74 |
| Senior Leverage at month end (maximum 4.00 times) | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Highest |
| Low | 3.2296 | 2.8734 | 2.4834 | 2.6797 | 2.5993 | 2.742 | 2.8139 | 2.7275 | 3.1549 | 3.3232 | 3.0724 | 2.7202 | 3.1516 | 3.3238 | 3.3238 |
| Best estimate | 3.2634 | 2.9463 | 2.5926 | 2.8424 | 2.8014 | 3.0046 | 3.0918 | 2.9973 | 3.4766 | 3.6488 | 3.3715 | 2.9873 | 3.4558 | 3.6285 | 3.6488 |
| High | 3.296 | 3.017 | 2.6991 | 3.0018 | 2.9995 | 3.2626 | 3.3638 | 3.2599 | 3.7911 | 3.9646 | 3.6595 | 3.2426 | 3.7463 | 3.9169 | 3.9646 |
| January and February 2026 are under the existing \$27 million line (25% debtor limit), so Highest and Lowest cover March 2026 onward. Red = outside the bank's terms. September purchases leave out the open invoices bought from Halcyondale on day one; see Calc sheets. The High rows pay the January … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(4 charts on this sheet)

**Sheet: Options**

| The three bank options compared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same funding need (Best case, plan on Inputs) run through each option. Live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost over the Facility Year (Best case usage) | A | B | C |   | Total, by case |   | A | B | C | B less C |   |   |   |   |
| Interest margin over SOFR | 504361 | 455865 | 504361 |   | Low |   | 526902 | 639969 | 551930 | 88039.1 |   |   |   |   |
| Unused fee | 9802.33 | 55090.8 | 11080.1 |   | Best |   | 571664 | 634649 | 596691 | 37957.3 |   |   |   |   |
| Minimum usage charge | 0 | 48692.9 | 0 |   | High |   | 617844 | 646636 | 641966 | 4669.03 |   |   |   |   |
| Closing fee | 57500 | 75000 | 66250 |   |   |   |   |   |   |   |   |   |   |   |
| Overline reservation fee | 0 | 0 | 15000 |   |   |   |   |   |   |   |   |   |   |   |
| Total above SOFR | 571664 | 634649 | 596691 |   |   |   |   |   |   |   |   |   |   |   |
| More (less) than Option C | -25027.8 | 37957.3 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| SOFR itself and the \$28,000 of bank expenses are the same under every option. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Does it fit? (Best case) | A | B | C |   |   |   |   |   |   |   |   |   |   |   |
| Highest line in the year | 23,805,029.92 | 23,805,029.92 | 23,805,029.92 |   |   |   |   |   |   |   |   |   |   |   |
| Most the commitment lets us use (\$750,000 kept free) | 22250000 | 29250000 | 25750000 |   |   |   |   |   |   |   |   |   |   |   |
| Months the commitment is too small | 3 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest room, commitment and Borrowing Base together | -805030 | 1,034,801.69 | 1,017,316.98 |   |   |   |   |   |   |   |   |   |   |   |
| Borrowing Base at that peak, the same under every option | 24,961,482.46 | 24,961,482.46 | 24,961,482.46 |   |   |   |   |   |   |   |   |   |   |   |
| Uses the Best case line from the plan on Inputs. Columns B and C apply the A and B commitments to that same line. Row 17 column D reads the Overline table below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option C: room under the commitment above \$750,000, by Overline start (Best) | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Worst | Ends |
| 2026-06-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 7,218,045.16 | 5,863,602.40 | 5,883,277.82 | 184238 | -2,555,029.92 | -2,501,859.07 | -158653 | 556724 | 267317 | -2,555,029.92 | 2026-09-28 |
| 2026-07-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 2,718,045.16 | 5,863,602.40 | 5,883,277.82 | 3,457,000.60 | -1,277,493.25 | -2,501,859.07 | -158653 | 556724 | 267317 | -2,501,859.07 | 2026-10-28 |
| 2026-08-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 2,718,045.16 | 1,363,602.40 | 5,883,277.82 | 3,457,000.60 | 1,944,970.08 | -1,171,741.74 | -158653 | 556724 | 267317 | -1,171,741.74 | 2026-11-28 |
| 2026-09-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 2,718,045.16 | 1,363,602.40 | 1,383,277.82 | 3,457,000.60 | 1,944,970.08 | 1,998,140.93 | 1,076,004.54 | 556724 | 267317 | 267317 | 2026-12-29 |
| 2026-10-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 2,718,045.16 | 1,363,602.40 | 1,383,277.82 | -1,042,999.40 | 1,944,970.08 | 1,998,140.93 | 4,341,347.36 | 2,152,716.99 | 267317 | -1,042,999.40 | 2027-01-28 |
| 2026-11-01 | 3,585,509.57 | 4,203,126.19 | 2,905,724.50 | 2,718,045.16 | 1,363,602.40 | 1,383,277.82 | -1,042,999.40 | -2,555,029.92 | 1,998,140.93 | 4,341,347.36 | 5,056,723.85 | 4,767,316.98 | -2,555,029.92 | 2027-02-28 |
| In the month the Overline ends, the figure is the lower of the peak test and the days left uncovered (base commitment less the average line). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same test, High case | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Worst | Ends |
| 2026-06-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 5,562,211.37 | 3,870,295.34 | 3,803,108.44 | -2,152,848.86 | -5,196,334.11 | -5,196,455.19 | -2,679,209.96 | -1,904,953.81 | -2,270,585.74 | -5,196,455.19 | 2026-09-28 |
| 2026-07-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 1,062,211.37 | 3,870,295.34 | 3,803,108.44 | 1,018,372.78 | -3,821,146.59 | -5,196,455.19 | -2,679,209.96 | -1,904,953.81 | -2,270,585.74 | -5,196,455.19 | 2026-10-28 |
| 2026-08-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 1,062,211.37 | -629705 | 3,803,108.44 | 1,018,372.78 | -696334 | -3,760,871.07 | -2,679,209.96 | -1,904,953.81 | -2,270,585.74 | -3,760,871.07 | 2026-11-28 |
| 2026-09-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 1,062,211.37 | -629705 | -696892 | 1,018,372.78 | -696334 | -696455 | -1,345,565.76 | -1,904,953.81 | -2,270,585.74 | -2,270,585.74 | 2026-12-29 |
| 2026-10-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 1,062,211.37 | -629705 | -696892 | -3,481,627.22 | -696334 | -696455 | 1,820,790.04 | -190015 | -2,270,585.74 | -3,481,627.22 | 2027-01-28 |
| 2026-11-01 | 2,962,939.08 | 3,275,573.33 | 1,604,969.90 | 1,062,211.37 | -629705 | -696892 | -3,481,627.22 | -5,196,334.11 | -696455 | 1,820,790.04 | 2,595,046.19 | 2,229,414.26 | -5,196,334.11 | 2027-02-28 |
| Working: monthly usage and fees, Best case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 |   |   |
| Average line | 16,577,787.64 | 16,037,878.29 | 17,252,244.24 | 17,446,177.13 | 18,754,700.05 | 18,724,249.62 | 21,065,762.29 | 22,527,493.25 | 22,421,741.74 | 20,173,995.46 | 19,097,283.01 | 19,800,828.85 |   |   |
| Days in Facility Year | 33 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 31 | 31 | 26 |   |   |
| SOFR | 0.0367 | 0.036 | 0.036 | 0.036 | 0.0345 | 0.0345 | 0.0345 | 0.0332 | 0.0332 | 0.0332 | 0.0325 | 0.0325 |   |   |
| Interest margin, A | 39510.4 | 34748.7 | 38625.9 | 37800.1 | 41989.7 | 41921.5 | 45642.5 | 50436.6 | 48580.4 | 45167.3 | 42756.7 | 37181.6 |   |   |
| Interest margin, B | 35711.3 | 31407.5 | 34911.8 | 34165.4 | 37952.2 | 37890.6 | 41253.8 | 45586.9 | 43909.2 | 40824.3 | 38645.5 | 33606.4 |   |   |
| Interest margin, C | 39510.4 | 34748.7 | 38625.9 | 37800.1 | 41989.7 | 41921.5 | 45642.5 | 50436.6 | 48580.4 | 45167.3 | 42756.7 | 37181.6 |   |   |
| Unused fee, A | 1471.76 | 1450.44 | 1237.36 | 1157.05 | 913.919 | 920.474 | 402.966 | 101.72 | 120.471 | 608.376 | 840.168 | 577.628 |   |   |
| Unused fee, B | 6151.85 | 5817.55 | 5488.62 | 5230.76 | 4841.73 | 4854.84 | 3722.6 | 3217.33 | 3157.61 | 4230.64 | 4694.23 | 3683.03 |   |   |
| Unused fee, C | 1242.59 | 1242.11 | 1022.09 | 948.713 | 698.641 | 705.196 | 1132.13 | 855.192 | 849.637 | 1361.85 | 624.89 | 397.073 |   |   |
| Minimum usage charge, B (quarterly) | 9526.18 |   |   | 24261.1 |   |   | 9020.06 |   |   | 0 |   | 5885.62 |   |   |
| Line, highest Friday | 17,664,490.43 | 17,046,873.81 | 18,344,275.50 | 18,531,954.84 | 19,886,397.60 | 19,866,722.18 | 22,292,999.40 | 23,805,029.92 | 23,751,859.07 | 21,408,652.64 | 20,693,276.15 | 20,982,683.02 |   |   |
| Borrowing Base | 19,241,819.78 | 18,789,672.88 | 19,927,498.41 | 20,084,413.37 | 21,293,195.19 | 21,278,436.77 | 23,597,403.48 | 24,961,482.46 | 24,965,052.30 | 23,032,479.35 | 21,738,868.19 | 22,017,484.71 |   |   |
| Room under the Borrowing Base alone | 1,577,329.34 | 1,742,799.07 | 1,583,222.91 | 1,552,458.54 | 1,406,797.59 | 1,411,714.59 | 1,304,404.08 | 1,156,452.54 | 1,213,193.23 | 1,623,826.71 | 1,045,592.04 | 1,034,801.69 |   |   |
| Working: monthly usage and fees, Low case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 |   |   |
| Average line | 15,962,232.28 | 15,128,638.31 | 15,990,859.76 | 15,856,044.99 | 16,844,817.14 | 16,738,714.29 | 18,761,624.67 | 20,022,018.37 | 19,873,948.03 | 17,793,537.69 | 16,796,706.84 | 17,407,851.64 |   |   |
| Days in Facility Year | 33 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 31 | 31 | 26 |   |   |
| SOFR | 0.0367 | 0.036 | 0.036 | 0.036 | 0.0345 | 0.0345 | 0.0345 | 0.0332 | 0.0332 | 0.0332 | 0.0325 | 0.0325 |   |   |
| Interest margin, A | 38043.3 | 32778.7 | 35801.8 | 34354.8 | 37713.7 | 37476.1 | 40650.2 | 44827.1 | 43060.2 | 39837.8 | 37606 | 32688.1 |   |   |
| Interest margin, B | 34385.3 | 29626.9 | 32359.3 | 31051.4 | 34087.4 | 33872.6 | 36741.5 | 40516.8 | 38919.8 | 36007.2 | 33990 | 29545 |   |   |
| Interest margin, C | 38043.3 | 32778.7 | 35801.8 | 34354.8 | 37713.7 | 37476.1 | 40650.2 | 44827.1 | 43060.2 | 39837.8 | 37606 | 32688.1 |   |   |
| Unused fee, A | 1612.82 | 1639.87 | 1508.91 | 1488.32 | 1325.07 | 1347.92 | 882.995 | 641.093 | 651.261 | 1120.84 | 1335.43 | 1009.69 |   |   |
| Unused fee, B | 6433.98 | 6196.4 | 6031.71 | 5893.31 | 5664.04 | 5709.72 | 4682.66 | 4296.08 | 4219.19 | 5255.56 | 5684.75 | 4547.16 |   |   |
| Unused fee, C | 1383.66 | 1431.53 | 1293.63 | 1279.99 | 1109.8 | 1132.64 | 1612.16 | 1394.57 | 1380.43 | 1874.31 | 1120.15 | 829.138 |   |   |
| Minimum usage charge, B (quarterly) | 10852.2 |   |   | 31708.2 |   |   | 21415.1 |   |   | 10672.9 |   | 14602.5 |   |   |

… (18 more rows in the original file)

**Sheet: Plan combinations**

| What fits: Halcyondale, the distribution and stress tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SNAPSHOT, not live. Each row is this workbook recalculated with only the inputs named changed, as handed over on January 21, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Room at the highest Friday of each month (\$) |   |   |   |   |   |   |
| Plan or test | Highest line, March on | Month | Lowest room (min \$750,000) | Month | Months below | Highest leverage (max 4.00) | All bank tests met? | Net income 2026 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 |
| 1. Choices, Best case. Option C with the Overline from September 1 unless stated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RECOMMENDED: Halcyondale without Calder Ridge; \$750,000 in January 2027 | 23805030 | 2026-10-01 | 1017317 | 2027-02-01 | 0 | 3.65 | Yes | 478654 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1304404 |
| No Halcyondale, no distribution | 21544905 | 2026-10-01 | 1257112 | 2026-11-01 | 0 | 3.33 | Yes | 396141 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1386269 |
| No Halcyondale, \$900,000 in April | 22466069 | 2026-10-01 | 331596 | 2026-11-01 | 8 | 4.11 | NO | 357929 | 1577329 | 840568 | 676369 | 643856 | 493658 | 494014 | 469581 |
| Halcyondale without Calder Ridge, no distribution | 23805030 | 2026-10-01 | 1156453 | 2026-10-01 | 0 | 3.65 | Yes | 478654 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1304404 |
| Halcyondale without Calder Ridge, \$900,000 in April | 24726193 | 2026-10-01 | 235289 | 2026-10-01 | 8 | 4.47 | NO | 440442 | 1577329 | 840568 | 676369 | 643856 | 493658 | 494014 | 387716 |
| Halcyondale without Calder Ridge or Bayline, \$900,000 in April | 24229408 | 2026-10-01 | 302977 | 2026-10-01 | 8 | 4.39 | NO | 422305 | 1577329 | 840568 | 676369 | 643856 | 493658 | 494014 | 453566 |
| Halcyondale without Calder Ridge, \$150,000 in April and \$750,000 in January | 23958557 | 2026-10-01 | 862078 | 2027-02-01 | 0 | 3.77 | Yes | 472285 | 1577329 | 1592427 | 1432081 | 1401025 | 1254608 | 1258764 | 1151623 |
| Halcyondale without Calder Ridge, all \$900,000 in January | 23805030 | 2026-10-01 | 866300 | 2027-02-01 | 0 | 3.76 | Yes | 478654 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1304404 |
| Halcyondale with all debtors, no distribution | 25073339 | 2026-10-01 | 14263 | 2026-10-01 | 5 | 3.83 | NO | 521600 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 214479 |
| AS REQUESTED: Option B, all debtors, \$900,000 in April | 26006710 | 2026-10-01 | -919792 | 2026-11-01 | 10 | 4.69 | NO | 468220 | 1573027 | 835199 | 670611 | 618635 | 468606 | 469123 | -717753 |
| Recommended plan under Option A | 23779943 | 2026-10-01 | -779943 | 2026-10-01 | 3 | 3.63 | NO | 505279 | 1600987 | 1766366 | 1606695 | 1575913 | 1430154 | 1434973 | 731216 |
| Recommended plan under Option B | 23830595 | 2026-10-01 | 1007746 | 2027-02-01 | 0 | 3.67 | Yes | 445736 | 1573027 | 1737242 | 1576888 | 1522032 | 1376127 | 1380785 | 1276476 |
| Option A, no Halcyondale, \$750,000 in January | 21519819 | 2026-10-01 | 1077689 | 2027-01-01 | 0 | 3.32 | Yes | 422766 | 1600987 | 1766366 | 1606695 | 1575913 | 1430154 | 1434973 | 1410484 |
| 2. Stress tests on the recommended plan, Best case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calder Ridge slows from 51 to 58 days | 24581984 | 2026-10-01 | 282233 | 2027-02-01 | 4 | 3.79 | NO | 434252 | 990487 | 1151330 | 1034297 | 942335 | 809944 | 762891 | 808470 |
| Calder Ridge goes back to 34 days | 21871537 | 2026-10-01 | 1393916 | 2027-02-01 | 0 | 3.31 | Yes | 586667 | 2112303 | 2237990 | 2071018 | 2073988 | 1929623 | 1998818 | 1654202 |
| Invoices over 90 days double, to 2.1% | 23805030 | 2026-10-01 | 801165 | 2027-02-01 | 0 | 3.65 | Yes | 478654 | 1414917 | 1584155 | 1414891 | 1382855 | 1226923 | 1232057 | 1054002 |
| One credit loss of \$250,000 in September | 24056251 | 2026-10-01 | 863487 | 2027-02-01 | 0 | 3.85 | Yes | 225014 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1054404 |
| One credit loss of \$500,000 in September | 24307471 | 2026-10-01 | 625982 | 2027-02-01 | 4 | 4.06 | NO | -28626 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 804404 |
| Halcyondale bills the \$2.6 million a month quoted | 24235037 | 2026-10-01 | 652266 | 2027-02-01 | 1 | 3.71 | NO | 494352 | 1577329 | 1742799 | 1583223 | 1552459 | 1406798 | 1411715 | 1247406 |
| 3. High case, and what brings it back inside the terms. Each line adds to the one above unless stated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended plan with no corrective action | 26446455 | 2026-11-01 | -1520586 | 2027-02-01 | 6 | 3.96 | NO | 732199 | 1498326 | 1626736 | 1421129 | 1339272 | 120295 | 53108 | 1017399 |
| hold back the January distribution | 26446455 | 2026-11-01 | -765456 | 2027-02-01 | 6 | 3.96 | NO | 732199 | 1498326 | 1626736 | 1421129 | 1339272 | 120295 | 53108 | 1017399 |
| also take no new clients from April on | 25457922 | 2026-10-01 | 488183 | 2026-07-01 | 2 | 3.82 | NO | 660122 | 1498326 | 1628809 | 1431745 | 1366111 | 488183 | 592464 | 1117031 |
| also leave out Bayline | 24905228 | 2026-10-01 | 488183 | 2026-07-01 | 2 | 3.75 | NO | 639944 | 1498326 | 1628809 | 1431745 | 1366111 | 488183 | 592464 | 1190291 |
| Instead: hold back the distribution and do not start Halcyondale | 23937184 | 2026-11-01 | 53108 | 2026-08-01 | 2 | 3.62 | NO | 640400 | 1498326 | 1626736 | 1421129 | 1339272 | 120295 | 53108 | 1115860 |
| Instead: hold back the distribution, under Option B | 26452825 | 2026-10-01 | 858458 | 2026-10-01 | 0 | 3.97 | Yes | 724968 | 1495580 | 1623116 | 1417281 | 1319042 | 1137467 | 1142657 | 1007369 |
| To repeat a row, change the inputs it names on the Inputs sheet and read the Summary sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest April payment, nothing in January, that passes every test in the Best case: about \$397,000. With my \$250,000 safety margin: about \$150,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Harbor**

| Harbor: loaded imports, seasonal pattern and forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: SRDC gate statistics file of January 7, 2026. The forecast block starts at column L. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Loaded imports | Working days | 12-month centered avg | Ratio, day-adjusted | Use in pattern | Seasonally adjusted | Calendar month | Seasonal index | Month | Working days | My adjustment | Low | Best | High | Conference |
| 2018-01-01 | 98675 | 22 |   |   |   | 96363 | January | 0.9866 | 2026-01-01 | 21 | 0 | 101803 | 103092 | 104380 | 118060 |
| 2018-02-01 | 85170 | 20 |   |   |   | 93345.5 | February | 0.9487 | 2026-02-01 | 20 | 0 | 92958.2 | 95341.8 | 97725.3 | 109270 |
| 2018-03-01 | 89274 | 22 |   |   |   | 103861 | March | 0.8282 | 2026-03-01 | 22 | 0 | 86450.1 | 89818.3 | 93186.4 | 96728.5 |
| 2018-04-01 | 84606 | 21 |   |   |   | 88126.3 | April | 0.9601 | 2026-04-01 | 22 | 0 | 98917.3 | 104123 | 109330 | 121897 |
| 2018-05-01 | 96782 | 22 |   |   |   | 94183.8 | May | 0.99 | 2026-05-01 | 20 | 0 | 93275.1 | 99493.4 | 105712 | 110783 |
| 2018-06-01 | 94756 | 21 |   |   |   | 95386.2 | June | 0.9934 | 2026-06-01 | 22 | 0 | 99658.8 | 107739 | 115820 | 112767 |
| 2018-07-01 | 95874 | 21 | 97828.9 | 0.98 | 1 | 95593.6 | July | 1.0029 | 2026-07-01 | 23 | 0 | 104258 | 112712 | 121165 | 136448 |
| 2018-08-01 | 107771 | 23 | 98263.2 | 1.0198 | 1 | 95926.6 | August | 1.0446 | 2026-08-01 | 21 | 0 | 100969 | 109156 | 117342 | 127729 |
| 2018-09-01 | 97588 | 19 | 98050.6 | 1.0782 | 1 | 97312.1 | September | 1.0864 | 2026-09-01 | 21 | 0 | 105011 | 113525 | 122040 | 118963 |
| 2018-10-01 | 123766 | 23 | 98191.8 | 1.172 | 1 | 99414.9 | October | 1.1576 | 2026-10-01 | 22 | 0 | 116128 | 125544 | 134960 | 141054 |
| 2018-11-01 | 108167 | 21 | 98945.5 | 1.0932 | 1 | 101282 | November | 1.068 | 2026-11-01 | 20 | 0 | 99276.1 | 107326 | 115375 | 107935 |
| 2018-12-01 | 89000 | 20 | 99088.3 | 0.9339 | 1 | 99133.8 | December | 0.9335 | 2026-12-01 | 22 | 0 | 93651.4 | 101245 | 108838 | 108832 |
| 2019-01-01 | 103710 | 22 | 99322.3 | 1.006 | 1 | 101280 |   |   | 2027-01-01 | 20 | 0 | 91709.5 | 99145.4 | 106581 | 122782 |
| 2019-02-01 | 90560 | 20 | 99624.9 | 0.9452 | 1 | 99252.9 | Scale (mean of 12) | 0.9902 | 2027-02-01 | 20 | 0 | 88191.1 | 95341.8 | 102492 | 113641 |
| 2019-03-01 | 78781 | 21 | 99889.7 | 0.7887 | 1 | 95128.3 |   |   |   |   |   |   |   |   |   |
| 2019-04-01 | 98487 | 22 | 100054 | 0.9484 | 1 | 98837.2 | Sep to Dec 2025 pace | 104494 | Year 2026 |   |   | 1,192,356.36 | 1,269,114.70 | 1,345,873.04 | 1,410,466.30 |
| 2019-05-01 | 100991 | 22 | 99673.3 | 0.9762 | 1 | 98279.8 | 2025 average pace | 112057 | vs 2025 |   |   | -0.1205 | -0.0639 | -0.0073 | 0.0404 |
| 2019-06-01 | 93974 | 20 | 99470.7 | 0.9823 | 1 | 98364.4 | Change | -0.0675 |   |   |   |   |   |   |   |
| 2019-07-01 | 102271 | 22 | 99402 | 0.9913 | 1 | 98246.7 |   |   | Working days 2026 and 2027: weekdays less the six gate holidays. The same rule reproduces all 96 months in the file. |   |   |   |   |   |   |
| 2019-08-01 | 108637 | 22 | 99222.9 | 1.0549 | 1 | 100198 | 2020, 2021 and 2025 are left out of the pattern: the pandemic and the tariff rush moved cargo between months. July 2025 (+16%) is a pull-forward, not a new season. |   |   |   |   |   |   |   |   |
| 2019-09-01 | 103077 | 20 | 99320.9 | 1.0791 | 1 | 98653.2 |   |   | How each January forecast would have done |   |   |   |   |   |   |
| 2019-10-01 | 122209 | 23 | 99059.1 | 1.1471 | 1 | 98164.2 |   |   | Year | Actual change | Conference January call | Conference miss | Late-year pace method | Method miss |   |
| 2019-11-01 | 100598 | 20 | 97793.8 | 1.0696 | 1 | 97943.6 |   |   | 2019 | 0.0201 | 0.065 | 0.044 | 0.0272 | 0.0069 |   |
| 2019-12-01 | 91706 | 21 | 96506.8 | 0.9503 | 1 | 98237.7 |   |   | 2020 | -0.0196 | 0.05 | 0.071 | 0.0016 | 0.0216 |   |
| 2020-01-01 | 99356 | 22 | 95935.4 | 0.9978 | 0 | 97028.1 |   |   | 2021 | 0.1969 | 0.035 | -0.1353 | 0.0912 | -0.0884 |   |
| 2020-02-01 | 90616 | 20 | 95351.4 | 0.9882 | 0 | 99314.3 |   |   | 2022 | 0.0186 | 0.045 | 0.0259 | 0.0209 | 0.0022 |   |
| 2020-03-01 | 81076 | 22 | 95239.2 | 0.8202 | 0 | 94323 |   |   | 2023 | -0.1328 | 0.015 | 0.1704 | -0.0728 | 0.0692 |   |
| 2020-04-01 | 89909 | 22 | 95734.9 | 0.9048 | 0 | 90228.7 |   |   | 2024 | 0.0751 | 0.09 | 0.0138 | 0.028 | -0.0438 |   |
| 2020-05-01 | 79203 | 20 | 96257.5 | 0.8556 | 0 | 83183.6 |   |   | 2025 | 0.0178 | 0.05 | 0.0316 | 0.0037 | -0.0139 |   |
| 2020-06-01 | 84872 | 22 | 97099 | 0.8421 | 0 | 82315.3 |   |   | Typical miss |   |   | 0.0896 |   | 0.0466 |   |
| 2020-07-01 | 97660 | 23 | 97836 | 0.9281 | 0 | 90539.5 |   |   | Typical miss = root mean square. The seasonal pattern uses the whole history, so the method has a small advantage here it would not have had at the time. |   |   |   |   |   |   |
| 2020-08-01 | 99233 | 21 | 98489 | 1.0076 | 0 | 94994.8 |   |   |   |   |   |   |   |   |   |
| 2020-09-01 | 109789 | 21 | 99935 | 1.0986 | 0 | 101055 |   |   | Signs I weighed (bulletin 26-01): blank sailings 17 of 78 against 11 of 80; member bookings for February and March -19 against +14; warehouse vacancy 10.4% against 6.9%; inventories 1.52 months against 1.36. |   |   |   |   |   |   |
| 2020-10-01 | 127393 | 22 | 101749 | 1.2063 | 0 | 106033 |   |   | All point down, so I allow no rebound in the Best case. I did not cut below the late-2025 pace, because that pace already reflects much of it. Use column N to add your own monthly view. |   |   |   |   |   |   |
| 2020-11-01 | 107956 | 20 | 103855 | 1.0809 | 0 | 105107 |   |   |   |   |   |   |   |   |   |
| 2020-12-01 | 104544 | 22 | 106525 | 0.9455 | 0 | 107899 |   |   |   |   |   |   |   |   |   |
| 2021-01-01 | 104205 | 20 | 108851 | 0.9954 | 0 | 109826 |   |   |   |   |   |   |   |   |   |
| 2021-02-01 | 101439 | 20 | 110858 | 0.9515 | 0 | 111176 |   |   |   |   |   |   |   |   |   |
| 2021-03-01 | 104959 | 23 | 112650 | 0.8663 | 0 | 117842 |   |   |   |   |   |   |   |   |   |
| 2021-04-01 | 109571 | 22 | 113776 | 0.9279 | 0 | 109961 |   |   |   |   |   |   |   |   |   |
| 2021-05-01 | 110064 | 20 | 114891 | 0.9961 | 0 | 115596 |   |   |   |   |   |   |   |   |   |
| 2021-06-01 | 118107 | 22 | 116233 | 0.979 | 0 | 114549 |   |   |   |   |   |   |   |   |   |
| 2021-07-01 | 120249 | 22 | 117454 | 0.9864 | 0 | 115517 |   |   |   |   |   |   |   |   |   |
| 2021-08-01 | 124810 | 22 | 118567 | 1.0142 | 0 | 115115 |   |   |   |   |   |   |   |   |   |
| 2021-09-01 | 127213 | 21 | 119307 | 1.0663 | 0 | 117093 |   |   |   |   |   |   |   |   |   |
| 2021-10-01 | 137008 | 21 | 119925 | 1.1425 | 0 | 118359 |   |   |   |   |   |   |   |   |   |
| 2021-11-01 | 125080 | 21 | 120832 | 1.0352 | 0 | 117118 |   |   |   |   |   |   |   |   |   |
| 2021-12-01 | 119634 | 23 | 121660 | 0.9143 | 0 | 119159 |   |   |   |   |   |   |   |   |   |
| 2022-01-01 | 118414 | 21 | 121859 | 0.9717 | 1 | 120024 |   |   |   |   |   |   |   |   |   |
| 2022-02-01 | 113940 | 20 | 122066 | 0.9706 | 1 | 124877 |   |   |   |   |   |   |   |   |   |
| 2022-03-01 | 110231 | 23 | 122310 | 0.838 | 1 | 123761 |   |   |   |   |   |   |   |   |   |
| 2022-04-01 | 119119 | 21 | 121829 | 0.9778 | 1 | 124075 |   |   |   |   |   |   |   |   |   |
| 2022-05-01 | 122294 | 21 | 120917 | 1.0114 | 1 | 123523 |   |   |   |   |   |   |   |   |   |
| 2022-06-01 | 125756 | 22 | 119722 | 1.012 | 1 | 121968 |   |   |   |   |   |   |   |   |   |
| 2022-07-01 | 117374 | 20 | 118471 | 1.0302 | 1 | 121689 |   |   |   |   |   |   |   |   |   |
| 2022-08-01 | 132657 | 23 | 116875 | 1.0554 | 1 | 118077 |   |   |   |   |   |   |   |   |   |
| 2022-09-01 | 125206 | 21 | 115068 | 1.0881 | 1 | 115245 |   |   |   |   |   |   |   |   |   |

… (39 more rows and more columns in the original file)

**Sheet: Client base**

| Client base: what existing clients sell us |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: client ledger 2023 to 2025 (invoices purchased, gross). Segment codes drive the sums. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segments: EST = general book, full volume before 2025. GI = Golden Isles. N25 = started in 2025. TYB = Tybee Roads (leaves February 27). JES = Jesup (winding down). GONE = closed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment |   |   | 2025 fees | 2023-01-01 | 2023-02-01 | 2023-03-01 | 2023-04-01 | 2023-05-01 | 2023-06-01 | 2023-07-01 | 2023-08-01 | 2023-09-01 | 2023-10-01 | 2023-11-01 | 2023-12-01 |
| EST |   |   | 3893286 | 12330027 | 11146492 | 10949558 | 11182352 | 12220378 | 12078047 | 11461121 | 13695063 | 11938341 | 15330913 | 13599612 | 11773230 |
| GI |   |   | 688382 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| N25 |   |   | 190335 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TYB |   |   | 580524 | 1935418 | 1646941 | 1424285 | 1512951 | 1708253 | 1704361 | 1520163 | 1750546 | 1724983 | 2175445 | 1941592 | 1492373 |
| JES |   |   | 126833 | 462686 | 391481 | 377001 | 391600 | 411080 | 393042 | 405144 | 502813 | 431580 | 519375 | 520174 | 360933 |
| GONE |   |   | 136723 | 2570502 | 2331990 | 2380678 | 2187591 | 2318464 | 2091815 | 1941684 | 2330091 | 1971877 | 2369308 | 2161442 | 1748033 |
| Total |   |   | 5616083 | 17298633 | 15516904 | 15131522 | 15274494 | 16658175 | 16267265 | 15328112 | 18278513 | 16066781 | 20395041 | 18222820 | 15374569 |
| Harbor index^elasticity |   |   |   | 0.9615 | 0.8465 | 0.863 | 0.8846 | 0.9525 | 0.9462 | 0.9155 | 1.0236 | 0.9911 | 1.1007 | 1.0266 | 0.886 |
| Base level (column AP) = purchases per month when the harbor moves 110,000 loaded imports. Second half of 2025; the newest accounts use November and December because they were still ramping. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change in total purchases, fourth quarter 2025 on 2024: |   |   |   |   |   |   | -0.0802 |   |   |   |   |   |   |   |   |
| Client | Name | Segment | 2025 fees | 2023-01-01 | 2023-02-01 | 2023-03-01 | 2023-04-01 | 2023-05-01 | 2023-06-01 | 2023-07-01 | 2023-08-01 | 2023-09-01 | 2023-10-01 | 2023-11-01 | 2023-12-01 |
| 1001 | Midway Transport LLC | EST | 166650 | 576703 | 570762 | 587629 | 488400 | 587649 | 569159 | 478806 | 644341 | 643616 | 723916 | 613677 | 528972 |
| 1002 | Meldrim Drayage Inc | EST | 90279 | 417826 | 337454 | 296256 | 320476 | 353188 | 377404 | 355076 | 434892 | 356325 | 458263 | 420103 | 335285 |
| 1003 | Moon River Trucking LLC | EST | 62076 | 170306 | 147293 | 146130 | 155850 | 168437 | 153734 | 171078 | 180449 | 176675 | 199046 | 193463 | 149779 |
| 1004 | Ludowici Intermodal LLC | GONE | 0 | 310377 | 276829 | 239792 | 157672 | 142862 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1005 | Tremont Carriers Inc | EST | 39828 | 158546 | 153768 | 170684 | 146984 | 159885 | 161938 | 155290 | 180685 | 150694 | 174370 | 162459 | 148212 |
| 1006 | Clyo Hauling LLC | EST | 67673 | 253566 | 207353 | 189177 | 193483 | 225073 | 197994 | 212648 | 246491 | 213146 | 300823 | 234290 | 205002 |
| 1007 | Salt Creek Drayage Inc | EST | 25996 | 103804 | 92416 | 90701 | 96222 | 101933 | 114835 | 102509 | 124387 | 104960 | 102622 | 96903 | 91371 |
| 1008 | Waycross Freight LLC | EST | 153352 | 754117 | 614955 | 656915 | 661574 | 673660 | 577274 | 631510 | 777076 | 601444 | 742959 | 824824 | 664147 |
| 1009 | Eulonia Intermodal LLC | EST | 111143 | 459970 | 420519 | 458408 | 469927 | 449848 | 476453 | 427179 | 515636 | 486841 | 554645 | 460184 | 409659 |
| 1010 | Baxley Intermodal LLC | GONE | 0 | 175713 | 162483 | 186157 | 151322 | 153727 | 140649 | 103853 | 87744 | 0 | 0 | 0 | 0 |
| 1011 | Reidsville Trucking LLC | EST | 55937 | 159081 | 152728 | 142815 | 133368 | 147433 | 151758 | 137836 | 168013 | 146956 | 190570 | 175209 | 159454 |
| 1012 | Crossgate Drayage Inc | EST | 104700 | 471638 | 443004 | 373832 | 429907 | 474509 | 436265 | 414081 | 446571 | 425689 | 585647 | 452608 | 386703 |
| 1013 | Thunderbolt Logistics LLC | EST | 17351 | 59204 | 52589 | 60895 | 57532 | 63230 | 63035 | 60135 | 68193 | 64566 | 72063 | 73280 | 62248 |
| 1014 | Tybee Roads Drayage, Inc. | TYB | 580524 | 1935418 | 1646941 | 1424285 | 1512951 | 1708253 | 1704361 | 1520163 | 1750546 | 1724983 | 2175445 | 1941592 | 1492373 |
| 1015 | Alfred Street Hauling LLC | EST | 35814 | 105025 | 94481 | 92682 | 93223 | 109135 | 109351 | 92277 | 117089 | 101048 | 149101 | 110959 | 111465 |
| 1016 | Townsend Transport LLC | GONE | 0 | 297828 | 291224 | 260784 | 264999 | 291820 | 294591 | 266811 | 316746 | 220216 | 229287 | 161178 | 0 |
| 1017 | Hutchinson Drayage Inc | EST | 67624 | 209390 | 185827 | 175970 | 207523 | 211191 | 234687 | 190243 | 226163 | 215502 | 235148 | 233726 | 191870 |
| 1018 | Metter Hauling LLC | EST | 88702 | 267011 | 222418 | 225327 | 242507 | 289029 | 292064 | 236581 | 312165 | 277339 | 340245 | 312791 | 242624 |
| 1019 | Old River Express Inc | EST | 101146 | 353989 | 311205 | 321277 | 296118 | 344711 | 355863 | 340235 | 406157 | 322927 | 424548 | 363229 | 366170 |
| 1020 | Darien Carriers Inc | EST | 34958 | 132629 | 120504 | 99683 | 128819 | 119056 | 115633 | 122125 | 150067 | 119502 | 149642 | 127061 | 124938 |
| 1021 | Yemassee Express Inc | GONE | 0 | 313974 | 309810 | 287305 | 276560 | 334332 | 322008 | 281201 | 357115 | 290991 | 400030 | 368767 | 305735 |
| 1022 | Daisy Intermodal LLC | EST | 248780 | 745818 | 742139 | 708211 | 742104 | 744414 | 835565 | 725960 | 916816 | 679772 | 1049290 | 926990 | 785753 |
| 1023 | Hinesville Hauling LLC | EST | 52471 | 196882 | 193996 | 156129 | 172764 | 213707 | 206770 | 195811 | 228282 | 184748 | 264646 | 219931 | 192734 |
| 1024 | Crescent Hauling LLC | EST | 188365 | 765506 | 660282 | 607925 | 718222 | 726597 | 655117 | 636434 | 795700 | 701276 | 829934 | 753668 | 578521 |
| 1025 | Bull River Hauling LLC | EST | 60745 | 222063 | 195737 | 199059 | 205589 | 224647 | 210610 | 214942 | 254870 | 211804 | 287133 | 253719 | 196019 |
| 1026 | Sapelo Drayage Inc | EST | 48510 | 211114 | 185113 | 186052 | 198087 | 194766 | 193872 | 178160 | 204832 | 194303 | 251464 | 220138 | 204827 |
| 1027 | Black Creek Transport LLC | GONE | 0 | 341511 | 308911 | 424053 | 331989 | 362268 | 350506 | 357747 | 369527 | 337476 | 372130 | 325666 | 318726 |
| 1028 | Jesup Drayage Inc | JES | 126833 | 462686 | 391481 | 377001 | 391600 | 411080 | 393042 | 405144 | 502813 | 431580 | 519375 | 520174 | 360933 |
| 1029 | Port Wentworth Trucking LLC | EST | 160284 | 544796 | 517862 | 544599 | 457766 | 561617 | 638652 | 477896 | 595265 | 460794 | 583538 | 568259 | 467359 |
| 1030 | Lazaretto Trucking LLC | EST | 180078 | 647871 | 620149 | 604947 | 600348 | 688529 | 613807 | 567617 | 739705 | 621532 | 818130 | 757745 | 559129 |
| 1031 | Pooler Express Inc | EST | 63484 | 261003 | 233082 | 218604 | 237956 | 260077 | 251182 | 253330 | 255079 | 244248 | 336777 | 299147 | 277302 |
| 1032 | Laurel View Container Services | GONE | 0 | 262280 | 241279 | 233326 | 250417 | 270716 | 264512 | 223135 | 288913 | 255965 | 326084 | 291325 | 235855 |
| 1033 | Okatie Trucking LLC | EST | 107986 | 394271 | 355825 | 352111 | 385190 | 403613 | 351243 | 354810 | 423734 | 426630 | 539048 | 412750 | 409604 |
| 1034 | Guyton Drayage Inc | EST | 177924 | 706838 | 630002 | 613835 | 612552 | 687855 | 763563 | 712869 | 781749 | 727542 | 996039 | 703434 | 697490 |
| 1035 | Swainsboro Logistics LLC | GONE | 0 | 100735 | 85697 | 83131 | 78657 | 84218 | 87165 | 81897 | 102889 | 81210 | 101930 | 98303 | 85756 |
| 1036 | Chatham Container Services | EST | 104972 | 321977 | 267576 | 270068 | 304286 | 308230 | 312702 | 294946 | 343424 | 303175 | 364441 | 346117 | 285862 |
| 1037 | Turner Creek Hauling LLC | EST | 256662 | 959966 | 834105 | 873282 | 835773 | 901196 | 820405 | 918644 | 950815 | 810844 | 1117443 | 934654 | 918318 |
| 1038 | Feeley Carriers Inc | GONE | 11967 | 377619 | 338406 | 317931 | 364126 | 335833 | 305120 | 301100 | 386014 | 340331 | 386176 | 343012 | 269661 |
| 1039 | Magnolia Park Hauling LLC | EST | 46682 | 191551 | 182929 | 175989 | 173764 | 169298 | 186467 | 176868 | 204143 | 177877 | 228193 | 186341 | 176164 |
| 1040 | Sea Island Road Intermodal LLC | GONE | 24143 | 235260 | 181113 | 212062 | 184163 | 192555 | 194532 | 209125 | 243585 | 201629 | 240376 | 238507 | 214144 |
| 1041 | Garden City Trucking LLC | EST | 68406 | 237178 | 263787 | 227822 | 227524 | 280814 | 221339 | 226482 | 254591 | 232868 | 334644 | 250383 | 222943 |
| 1042 | Meridian Freight LLC | GONE | 32453 | 155205 | 136238 | 136137 | 127686 | 150133 | 132732 | 116815 | 177558 | 162718 | 170278 | 160804 | 153016 |
| 1043 | Skidaway Logistics LLC | EST | 104846 | 489521 | 404772 | 375386 | 410837 | 430225 | 460868 | 375660 | 487090 | 417271 | 515623 | 528964 | 398246 |
| 1044 | Effingham Trucking LLC | EST | 187322 | 780867 | 673499 | 631609 | 604487 | 685857 | 607140 | 646527 | 760871 | 673032 | 740830 | 712627 | 572979 |
| 1101 | Pipemakers Drayage Inc | EST | 37217 | 0 | 58361 | 72324 | 101019 | 128916 | 151573 | 132962 | 151262 | 139438 | 170999 | 160393 | 145283 |

… (44 more rows and more columns in the original file)

**Sheet: New business**

| New business: what the pipeline has really delivered |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: new business pipeline file. The closed-deal record is used to discount the open deals. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open deals at January 9, 2026 |   |   |   |   |   |   |   |   |   |   | The record |   |   |
| Deal | Opened | Prospect | Source | Rep | Expected monthly (\$) | Rep probability | Status |   |   |   | Closed deals | 73 |   |
| 26-001 | 2025-10-21 | Halcyondale Intermodal, Inc. | CPA referral | H. Vasquez | 2600000 | 85 | Application and aging in hand. Current factor agreement ends Aug 31, 2026. Would move the whole book Sep 1. |   |   |   | Won | 25 |   |
| 26-002 | 2025-11-04 | Burnt Church Trucking LLC | Broker referral | H. Vasquez | 480000 | 70 | Proposal out |   |   |   | Win rate | 0.3425 |   |
| 26-003 | 2025-11-12 | Colonels Island Drayage Inc | Existing client referral | N. Guerrero | 355000 | 75 | Verbal yes, waiting on tax returns |   |   |   | Average rep probability | 0.6473 |   |
| 26-004 | 2025-11-18 | Harris Neck Carriers | Fuel card partner | N. Guerrero | 290000 | 60 | Proposal out |   |   |   | Proposed volume, won deals with six months of history | 6510000 |   |
| 26-005 | 2025-12-02 | Pine Island Transport LLC | Broker referral | H. Vasquez | 615000 | 60 | Also talking to a bank |   |   |   | Actual sixth-month volume, same deals | 3790180 |   |
| 26-006 | 2025-12-03 | Cedar Hammock Freight LLC | Insurance agent | N. Guerrero | 185000 | 80 | Docs out for signature |   |   |   | Volume achieved | 0.5822 |   |
| 26-007 | 2025-12-11 | Retreat Plantation Road Hauling | Cold call | H. Vasquez | 240000 | 50 | First meeting held |   |   |   | Average sixth-month volume per client | 164790 |   |
| 26-008 | 2025-12-17 | Kilkenny Intermodal LLC | CPA referral | H. Vasquez | 540000 | 65 | Credit reviewing; tax lien to clear |   |   |   | Open deals excluding Halcyondale, proposed volume | 2980000 |   |
| 26-009 | 2026-01-06 | Belfast Siding Express Inc | Existing client referral | N. Guerrero | 275000 | 60 | Proposal next week |   |   |   | as the reps weight it | 1929250 |   |
|   |   |   |   |   |   |   |   |   |   |   | discounted by the record (Best) | 587656 |   |
| Closed deals, 2023 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deal | Opened | Prospect | Source | Rep | Expected monthly (\$) | Rep probability | Outcome | Outcome date | Client ID | Actual, sixth month (\$) | Ramp to full volume, month since start |   |   |
| 22-001 | 2022-11-04 | Pipemakers Drayage Inc | Existing client referral | H. Vasquez | 245000 | 70 | Won | 2023-02-01 | 1101 | 132962 | Month 1 | 0.3 | Average of the 20 clients started since 2023 with nine months of history, adjusted for harbor volume. |
| 23-002 | 2023-01-08 | Estill Transport | Insurance agent | N. Guerrero | 330000 | 80 | Withdrew | 2023-04-16 |   |   | Month 2 | 0.56 |   |
| 23-003 | 2023-01-11 | Louisville Road Intermodal LLC | CPA referral | H. Vasquez | 150000 | 50 | Won | 2023-03-01 | 1102 | 104691 | Month 3 | 0.74 |   |
| 23-004 | 2023-01-25 | Brunswick Transport LLC | CPA referral | N. Guerrero | 175000 | 75 | Won | 2023-04-15 | 1103 | 90393 | Month 4 | 0.85 |   |
| 23-005 | 2023-02-09 | Pine Barren Express | CPA referral | H. Vasquez | 410000 | 40 | No response after proposal | 2023-03-02 |   |   | Month 5 and after | 1 |   |
| 23-006 | 2023-03-12 | Satilla Freight | Trade show | H. Vasquez | 165000 | 60 | Withdrew | 2023-04-06 |   |   |   |   |   |
| 23-007 | 2023-04-01 | Rocky Ford Carriers LLC | Broker referral | H. Vasquez | 450000 | 70 | Withdrew | 2023-05-09 |   |   | Open deals are assumed to start in equal thirds in February, March and April (won deals took 56 days on average). |   |   |
| 23-008 | 2023-04-17 | Grove Point Carriers LLC | Trade show | N. Guerrero | 250000 | 80 | No response after proposal | 2023-06-28 |   |   |   |   |   |
| 23-009 | 2023-04-18 | Fort Argyle Trucking LLC | CPA referral | N. Guerrero | 315000 | 80 | Declined by credit | 2023-06-25 |   |   |   |   |   |
| 23-010 | 2023-04-23 | Ogeechee Carriers Inc | Trade show | N. Guerrero | 185000 | 70 | Won | 2023-06-01 | 1104 | 106803 |   |   |   |
| 23-011 | 2023-05-14 | Oliver Transport LLC | Trade show | N. Guerrero | 300000 | 80 | Lost - other factor | 2023-06-24 |   |   |   |   |   |
| 23-012 | 2023-05-28 | Little Neck Hauling Inc | Cold call | H. Vasquez | 120000 | 60 | Lost - price | 2023-09-19 |   |   |   |   |   |
| 23-013 | 2023-06-04 | Savannah Quarters Transport LLC | Existing client referral | N. Guerrero | 180000 | 80 | Lost - price | 2023-07-13 |   |   |   |   |   |
| 23-014 | 2023-06-20 | Isle of Hope Express Inc | Fuel card partner | H. Vasquez | 105000 | 50 | Won | 2023-07-15 | 1105 | 61398 |   |   |   |
| 23-015 | 2023-06-28 | Early Branch Trucking LLC | Existing client referral | H. Vasquez | 155000 | 80 | Declined by credit | 2023-10-15 |   |   |   |   |   |
| 23-016 | 2023-07-20 | Valona Trucking LLC | Broker referral | H. Vasquez | 310000 | 60 | Won | 2023-09-01 | 1106 | 202925 |   |   |   |
| 23-017 | 2023-07-23 | Varnville Carriers Inc | CPA referral | H. Vasquez | 250000 | 60 | Declined by credit | 2023-10-18 |   |   |   |   |   |
| 23-018 | 2023-07-26 | Manassas Drayage Inc | Fuel card partner | H. Vasquez | 225000 | 70 | Won | 2023-10-01 | 1107 | 121213 |   |   |   |
| 23-019 | 2023-07-26 | Wiregrass Carriers LLC | CPA referral | H. Vasquez | 1100000 | 70 | Lost - price | 2023-10-29 |   |   |   |   |   |
| 23-020 | 2023-08-09 | Scarboro Drayage | CPA referral | H. Vasquez | 210000 | 75 | Lost - price | 2023-09-07 |   |   |   |   |   |
| 23-021 | 2023-08-11 | Perkins Hauling LLC | Insurance agent | H. Vasquez | 135000 | 60 | Declined by credit | 2023-11-11 |   |   |   |   |   |
| 23-022 | 2023-09-06 | Big Ferry Logistics LLC | CPA referral | N. Guerrero | 290000 | 40 | Withdrew | 2023-11-02 |   |   |   |   |   |
| 23-023 | 2023-09-28 | Brooklet Hauling LLC | CPA referral | H. Vasquez | 150000 | 80 | Lost - bank line | 2023-12-26 |   |   |   |   |   |
| 23-024 | 2023-10-02 | Statesboro Carriers Inc | Trade show | N. Guerrero | 235000 | 70 | Won | 2023-11-15 | 1108 | 120248 |   |   |   |
| 23-025 | 2023-10-11 | Portal Intermodal | Insurance agent | H. Vasquez | 370000 | 60 | Declined by credit | 2023-12-22 |   |   |   |   |   |
| 23-026 | 2023-10-17 | Eden Freight LLC | CPA referral | H. Vasquez | 215000 | 80 | Won | 2024-01-15 | 1109 | 118601 |   |   |   |
| 23-027 | 2023-10-21 | Monteith Intermodal LLC | Cold call | H. Vasquez | 270000 | 80 | Declined by credit | 2024-01-07 |   |   |   |   |   |
| 23-028 | 2023-10-29 | Newington Trucking Inc | CPA referral | N. Guerrero | 330000 | 75 | No response after proposal | 2023-12-06 |   |   |   |   |   |
| 23-029 | 2023-12-15 | Gillisonville Freight LLC | Trade show | H. Vasquez | 565000 | 40 | Declined by credit | 2024-01-19 |   |   |   |   |   |
| 23-030 | 2023-12-23 | Glennville Carriers Inc | Existing client referral | N. Guerrero | 225000 | 50 | Won | 2024-02-15 | 1110 | 180758 |   |   |   |
| 24-031 | 2024-01-04 | Red Gate Carriers LLC | Broker referral | N. Guerrero | 250000 | 60 | Lost - other factor | 2024-04-11 |   |   |   |   |   |
| 24-032 | 2024-01-11 | Excelsior Transport | Trade show | H. Vasquez | 130000 | 40 | Lost - bank line | 2024-02-29 |   |   |   |   |   |
| 24-033 | 2024-01-15 | Pembroke Logistics LLC | CPA referral | H. Vasquez | 440000 | 75 | Won | 2024-03-15 | 1111 | 171349 |   |   |   |
| 24-034 | 2024-01-30 | Beaulieu Intermodal LLC | Broker referral | H. Vasquez | 80000 | 90 | Won | 2024-04-15 | 1112 | 56801 |   |   |   |
| 24-035 | 2024-02-17 | Register Freight Inc | Cold call | N. Guerrero | 260000 | 40 | Lost - bank line | 2024-04-29 |   |   |   |   |   |
| 24-036 | 2024-02-21 | Two Rivers Drayage Inc | Broker referral | N. Guerrero | 725000 | 80 | Lost - price | 2024-05-12 |   |   |   |   |   |
| 24-037 | 2024-03-01 | Leefield Carriers LLC | Broker referral | H. Vasquez | 210000 | 70 | Lost - bank line | 2024-04-08 |   |   |   |   |   |
| 24-038 | 2024-03-25 | Dover Road Hauling Inc | Broker referral | N. Guerrero | 355000 | 75 | No response after proposal | 2024-05-30 |   |   |   |   |   |
| 24-039 | 2024-04-14 | Bellville Freight LLC | Broker referral | H. Vasquez | 405000 | 80 | Won | 2024-06-15 | 1113 | 247594 |   |   |   |
| 24-040 | 2024-06-10 | Altama Connector Trucking Inc | Insurance agent | N. Guerrero | 310000 | 60 | Withdrew | 2024-08-20 |   |   |   |   |   |
| 24-041 | 2024-06-11 | Claxton Carriers Inc | Cold call | H. Vasquez | 175000 | 70 | Won | 2024-08-01 | 1114 | 118167 |   |   |   |
| 24-042 | 2024-06-17 | Montgomery Drayage Inc | Fuel card partner | H. Vasquez | 210000 | 75 | Won | 2024-09-01 | 1115 | 128490 |   |   |   |
| 24-043 | 2024-06-24 | Ohoopee Transport LLC | CPA referral | H. Vasquez | 225000 | 50 | Withdrew | 2024-08-27 |   |   |   |   |   |
| 24-044 | 2024-07-04 | Harbor Pine Hauling LLC | Trade show | H. Vasquez | 180000 | 40 | Withdrew | 2024-09-03 |   |   |   |   |   |

… (29 more rows in the original file)

**Sheet: Halcyondale**

| Halcyondale Intermodal: size, speed of payment and overlap |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: client application, December 15, 2025. |   |   |   |   |   |   |
| Month | 2024 sales (\$) | 2025 sales (\$) | Average | Harbor 2024/25 average |   |   |
| January | 2171333 | 2230446 | 2,200,889.50 | 113683 |   |   |
| February | 2073135 | 2128444 | 2,100,789.50 | 106320 |   |   |
| March | 1777248 | 1898043 | 1,837,645.50 | 93479 |   |   |
| April | 2101374 | 2291691 | 2,196,532.50 | 112302 |   |   |
| May | 2156124 | 2124407 | 2,140,265.50 | 109562 |   |   |
| June | 2091263 | 2090240 | 2,090,751.50 | 107188 |   |   |
| July | 2206758 | 2528246 | 2367502 | 121528 |   |   |
| August | 2327171 | 2317066 | 2,322,118.50 | 120934 |   |   |
| September | 2288926 | 2224501 | 2,256,713.50 | 113752 |   |   |
| October | 2725610 | 2519370 | 2622490 | 135752 |   |   |
| November | 2254637 | 1948357 | 2101497 | 107120 |   |   |
| December | 1962260 | 1988532 | 1975396 | 102202 |   |   |
| Average month | 2,177,986.58 | 2,190,778.58 | 2,184,382.58 |   |   |   |
| Months at or above \$2.6 million | 1 |   |   |   |   |   |
| Account debtor (aging, December 31, 2025) | 0-30 | 31-60 | 61-90 | Over 90 | 90 days and under | Share |
| Calder Ridge Logistics | 579232 | 506767 | 45231 | 11498 | 1131230 | 0.3601 |
| Bayline Container Line (US agency) | 273129 | 157604 | 11085 | 2214 | 441818 | 0.1406 |
| Dunmore Home Centers | 220722 | 146627 | 11451 | 3812 | 378800 | 0.1206 |
| Unity Retail Group | 188177 | 140307 | 13781 | 3528 | 342265 | 0.109 |
| Nordhavn Shipping Agencies | 172048 | 105762 | 5724 | 2829 | 283534 | 0.0903 |
| Brightwell Appliance | 133169 | 78918 | 6662 | 2196 | 218749 | 0.0696 |
| Harrow &amp; Finch Imports | 107841 | 72375 | 7559 | 1908 | 187775 | 0.0598 |
| Maplewood Brands | 96821 | 57085 | 3202 | 1557 | 157108 | 0.05 |
| Total | 1771139 | 1265445 | 104695 | 29542 | 3141279 |   |
| Sales per day, November and December 2025 | 64539.2 |   |   |   |   |   |
| Days to pay, whole book | 48.6724 |   |   |   |   |   |
| Calder Ridge share of sales (at 51 days) | 0.3437 |   |   |   |   |   |
| Days to pay, all other debtors | 47.4536 |   |   |   |   |   |
| Bayline share of sales (at the same days) | 0.1443 |   |   |   |   |   |
| Share of sales we would buy | Calder Ridge | Others |   |   |   |   |
| 0 none | 0 | 0 |   |   |   |   |
| 1 all debtors | 0.3437 | 0.6563 |   |   |   |   |
| 2 leave out Calder Ridge | 0 | 0.6563 |   |   |   |   |
| 3 leave out Calder Ridge and Bayline | 0 | 0.5121 |   |   |   |   |
| Our own experience with the same debtors is faster (Bayline 43 days, Dunmore 46, Nordhavn 45). I use Halcyondale's own record because it is the safer figure. |   |   |   |   |   |   |

**Sheet: Calibration**

| Calibration: does the balance formula reproduce 2024 and 2025? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Balances are worked out from purchases and days to pay, then compared with the weekly certificates and the ledger. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Calder purchases | Other purchases | Calder days to pay | Other days to pay | Formula: average | Formula: month end | Average of Fridays | Highest Friday | Month end (debtor file) | Average / formula | Highest / formula | Month end / formula | P&amp;L average line | Average of Friday lines |
| 2024-01-01 | 31 | 3029553 | 13301823 | 34.9 | 40.52 |   |   | 19775027 | 21113231 | 20080462 |   |   |   | 13466372 | 13580000 |
| 2024-02-01 | 29 | 3184638 | 13940327 | 33.9 | 39.45 |   |   | 22165097 | 23643226 | 22601528 |   |   |   | 15759970 | 15780000 |
| 2024-03-01 | 31 | 2878414 | 12711640 | 33.7 | 39.37 | 21,174,170.85 | 19,910,021.57 | 22650266 | 23323813 | 21053755 | 1.0697 | 1.1015 | 1.0574 | 16200399 | 16228000 |
| 2024-04-01 | 30 | 3081008 | 13525794 | 34.2 | 39.79 | 20,345,243.07 | 21,011,198.59 | 20621090 | 21688065 | 20094710 | 1.0136 | 1.066 | 0.9564 | 14140896 | 14360000 |
| 2024-05-01 | 31 | 3818758 | 16756285 | 33.4 | 39.11 | 22,714,196.55 | 24,477,996.62 | 23524935 | 26006913 | 24618825 | 1.0357 | 1.145 | 1.0058 | 16804786 | 16978000 |
| 2024-06-01 | 30 | 3661403 | 16201764 | 33.6 | 38.92 | 25,056,156.06 | 25,128,121.55 | 26137328 | 27145071 | 26510532 | 1.0431 | 1.0834 | 1.055 | 18980064 | 19300000 |
| 2024-07-01 | 31 | 4194336 | 18297704 | 33.7 | 39.31 | 26,326,974.87 | 27,309,454.90 | 27357837 | 28997312 | 27037794 | 1.0392 | 1.1014 | 0.9901 | 20192886 | 20362500 |
| 2024-08-01 | 31 | 4168643 | 18694771 | 33.6 | 39.28 | 27,859,823.76 | 28,102,454.73 | 28758157 | 30236135 | 28989958 | 1.0322 | 1.0853 | 1.0316 | 21511824 | 21544000 |
| 2024-09-01 | 30 | 3766675 | 17084085 | 34.1 | 39.6 | 27,813,351.35 | 27,191,445.09 | 28403836 | 29930764 | 27180399 | 1.0212 | 1.0761 | 0.9996 | 20838248 | 21185000 |
| 2024-10-01 | 31 | 4874184 | 21689594 | 33.5 | 39.26 | 29,120,703.61 | 31,581,485.65 | 30635411 | 33142100 | 31798197 | 1.052 | 1.1381 | 1.0069 | 23105198 | 23172500 |
| 2024-11-01 | 30 | 4192925 | 18462300 | 33.6 | 39.15 | 31,001,316.38 | 29,623,187.82 | 32344229 | 33567302 | 30703507 | 1.0433 | 1.0828 | 1.0365 | 24736963 | 24600000 |
| 2024-12-01 | 31 | 3731480 | 16279267 | 34.2 | 39.94 | 27,798,821.86 | 25,959,757.73 | 28950073 | 29620348 | 25211243 | 1.0414 | 1.0655 | 0.9712 | 21208800 | 21395000 |
| 2025-01-01 | 31 | 3910363 | 17184717 | 34.9 | 40.63 | 26,219,216.49 | 26,621,599.78 | 25390334 | 26780261 | 26495630 | 0.9684 | 1.0214 | 0.9953 | 17897935 | 18132000 |
| 2025-02-01 | 28 | 3938879 | 17224826 | 33.9 | 39.43 | 27,151,132.56 | 28,244,106.84 | 28998200 | 30146240 | 29409968 | 1.068 | 1.1103 | 1.0413 | 21022966 | 21407500 |
| 2025-03-01 | 31 | 3557374 | 15160702 | 33.9 | 39.64 | 26,656,619.59 | 24,441,120.49 | 28346041 | 29056004 | 24914619 | 1.0634 | 1.09 | 1.0194 | 20549501 | 20750000 |
| 2025-04-01 | 30 | 4221992 | 17945745 | 34 | 39.93 | 25,627,841.67 | 27,483,068.19 | 26700558 | 28487803 | 27037312 | 1.0419 | 1.1116 | 0.9838 | 18997283 | 19365000 |
| 2025-05-01 | 31 | 3846155 | 16219820 | 33.7 | 39.16 | 26,594,107.54 | 25,327,196.92 | 27920752 | 29186750 | 26116746 | 1.0499 | 1.0975 | 1.0312 | 20685100 | 20606000 |
| 2025-06-01 | 30 | 3811688 | 16221842 | 34.2 | 39.9 | 25,528,896.50 | 25,734,499.97 | 26028180 | 27409386 | 24955329 | 1.0196 | 1.0737 | 0.9697 | 18491104 | 18832500 |
| 2025-07-01 | 31 | 4343562 | 18335266 | 33.7 | 39.41 | 26,554,981.70 | 27,569,402.96 | 26811369 | 28608593 | 27583529 | 1.0097 | 1.0773 | 1.0005 | 19412940 | 19492500 |
| 2025-08-01 | 31 | 4438720 | 18226713 | 34 | 39.01 | 27,775,676.10 | 27,823,373.86 | 29513690 | 31073716 | 30007243 | 1.0626 | 1.1187 | 1.0785 | 21865245 | 21860000 |
| 2025-09-01 | 30 | 4114071 | 17085959 | 44.3 | 39.57 | 29,236,697.92 | 28,874,331.27 | 30230420 | 31739467 | 29312440 | 1.034 | 1.0856 | 1.0152 | 22134303 | 22490000 |
| 2025-10-01 | 31 | 4774348 | 19844920 | 50.8 | 39.44 | 30,853,813.25 | 32,141,404.66 | 31466578 | 33065889 | 32182129 | 1.0199 | 1.0717 | 1.0013 | 23458667 | 23568000 |
| 2025-11-01 | 30 | 3743392 | 15716683 | 50.5 | 39.13 | 30,459,713.56 | 28,461,954.15 | 32085306 | 32994494 | 30319872 | 1.0534 | 1.0832 | 1.0653 | 24082016 | 24027500 |
| 2025-12-01 | 31 | 3822131 | 15776017 | 50.9 | 39.9 | 27,388,923.25 | 26,743,880.65 | 28972673 | 29523414 | 25771821 | 1.0578 | 1.0779 | 0.9637 | 20888199 | 21117500 |
| Average |   |   |   | 36.6545 | 39.4945 |   |   |   |   |   | 1.0382 | 1.0893 | 1.0125 |   |   |
| Std dev |   |   |   | 6.1473 | 0.4007 |   |   |   |   |   | 0.0234 | 0.0263 | 0.0341 |   |   |
| Average formula: balance = purchases per day x days to pay, spread over this month and the two before it. The extra 4% is mostly items over 90 days. The last three columns set the factors on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc Low**

| Calculation: Low case, recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas on all five Calc sheets. No inputs here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumptions in use |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bank option (A, B or C) | C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline start (Option C only; first of a month) | 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: 0 none, 1 all debtors, 2 leave out Calder Ridge | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale advance rate | 0.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale discount fee, % of invoice | 0.0155 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale start | 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member distribution, first payment (\$) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| month paid | 2026-04-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member distribution, second payment (\$) | 750000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| month paid | 2027-01-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use the Conference growth rates? (1 yes, 0 no) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loaded imports vs the Sep to Dec 2025 pace, once fully in ef | -0.075 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unannounced loss of general-book clients, per year | 0.06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shrinkage of the Golden Isles accounts, per year | 0.16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Win rate on open deals (excluding Halcyondale) | 0.27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume achieved as % of volume at proposal | 0.53 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Further new clients starting per month, from April | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full monthly volume of a typical new client (\$) | 165000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale volume vs its own 2024 and 2025 average | 0.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calder Ridge days to pay | 51 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All other debtors, days to pay | 39.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Commitment, or base (\$) | 22000000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seasonal Overline (\$) | 4500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin over SOFR | 0.026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unused fee | 0.0025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum usage, % of commitment | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closing fee, % of commitment incl. Overline | 0.0025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline reservation fee (\$) | 15000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline last day (120 days) | 2026-12-29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: Calder share bought | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: other share bought | 0.6563 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open deals, discounted full volume (\$) | 426438 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \$ unless stated | Basis | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days in month |   | 30 | 31 | 31 | 28 | 31 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 31 |
| Loaded imports (boxes) |   | 100874 | 101712 | 101803 | 92958.2 | 86450.1 | 98917.3 | 93275.1 | 99658.8 | 104258 | 100969 | 105011 | 116128 | 99276.1 | 93651.4 |
| Harbor index ^ elasticity |   | 0.9331 | 0.9393 | 0.9399 | 0.874 | 0.8247 | 0.9186 | 0.8764 | 0.9241 | 0.958 | 0.9338 | 0.9635 | 1.0443 | 0.9212 | 0.8792 |
| General book |   | 13770147 | 13872045 | 13,748,089.88 | 12,718,160.14 | 11,938,973.31 | 13,229,184.38 | 12,557,073.04 | 13,171,923.14 | 13,585,814.51 | 13,173,719.25 | 13,524,020.09 | 14,582,410.19 | 12,797,226.23 | 12,150,999.12 |
| Golden Isles accounts |   | 2294975 | 2190280 | 2,251,079.33 | 2,063,013.22 | 1,918,553.83 | 2,106,053.33 | 1,980,404.94 | 2,057,993.77 | 2,102,857.45 | 2,020,048.71 | 2,054,416.68 | 2,194,528.99 | 1,907,906.75 | 1,794,661.61 |
| Accounts started in 2025 |   | 1255050 | 1450162 | 1,375,611.99 | 1,272,558.86 | 1,194,594.66 | 1,323,691.13 | 1,256,440.74 | 1,317,961.66 | 1,359,374.97 | 1,318,141.38 | 1,353,191.92 | 1,459,092.75 | 1,280,470.09 | 1,215,809.63 |
| New clients starting, full volume |   |   |   | 0 | 142146 | 142146 | 224646 | 82500 | 82500 | 82500 | 82500 | 82500 | 82500 | 82500 | 82500 |
| New clients (ramped) |   |   |   | 0 | 37271.1 | 100816 | 231644 | 330017 | 462174 | 581749 | 663964 | 764635 | 914895 | 883044 | 915323 |
| Continuing and new clients |   | 17320172 | 17512487 | 17,374,781.20 | 16,091,003.31 | 15,152,938.22 | 16,890,572.50 | 16,123,936.21 | 17,010,052.80 | 17,629,795.58 | 17,175,873.10 | 17,696,264.19 | 19,150,926.88 | 16,868,647.26 | 16,076,793.15 |
| Tybee Roads (to February 27) |   | 1659129 | 1684104 | 1,730,283.14 | 1,494,010.89 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jesup (winding down) |   | 480775 | 401559 | 219392 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Halcyondale total billings (all debtors) |   | 1,902,746.55 | 1,869,417.55 | 1,914,143.12 | 1,792,432.42 | 1,639,934.07 | 1,885,243.39 | 1,787,622.12 | 1,873,800.05 | 1,989,572.76 | 1,909,493.82 | 2,011,043.75 | 2,198,830.63 | 1,878,596.35 | 1,749,927.16 |
| Halcyondale funded? (1 yes) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| Halcyondale, invoices we buy as billed |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1,319,883.23 | 1,443,131.05 | 1,232,955.69 | 1,148,507.84 |
| Invoice purchases, gross |   | 19460076 | 19598150 | 19,324,456.37 | 17,585,014.20 | 15,152,938.22 | 16,890,572.50 | 16,123,936.21 | 17,010,052.80 | 17,629,795.58 | 17,175,873.10 | 19,016,147.42 | 20,594,057.93 | 18,101,602.95 | 17,225,300.99 |
| Balances, before calibration factors (net of client reserves) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Continuing and new, other debtors, average |   |   |   | 16,895,452.46 | 16,958,809.13 | 16,196,061.38 | 15,578,182.12 | 16,293,162.62 | 16,166,704.77 | 16,967,397.65 | 16,876,408.54 | 17,032,321.42 | 17,973,564.10 | 17,864,115.87 | 16,405,255.07 |
| Continuing and new, Calder Ridge, average |   |   |   | 4,577,708.29 | 4,576,553.70 | 4,424,321.33 | 4,227,115.41 | 4,371,094.83 | 4,370,186.47 | 4,544,021.56 | 4,568,778.62 | 4,588,791.55 | 4,806,283.03 | 4,842,311.17 | 4,509,752.31 |
| Tybee, other debtors, average |   |   |   | 1,169,501.17 | 1,085,103.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Tybee, Calder Ridge, average |   |   |   | 1,151,048.53 | 1,069,410.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jesup, other debtors, average |   |   |   | 361791 | 160398 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jesup, Calder Ridge, average |   |   |   | 57193.1 | 29484 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Halcyondale, other debtors, average |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1,781,631.66 | 1,898,877.16 | 1,904,169.17 | 1,722,868.48 |

… (59 more rows and more columns in the original file)

**Sheet: Calc Best**

| Calculation: Best estimate, recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas on all five Calc sheets. No inputs here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumptions in use |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bank option (A, B or C) | C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline start (Option C only; first of a month) | 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: 0 none, 1 all debtors, 2 leave out Calder Ridge | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale advance rate | 0.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale discount fee, % of invoice | 0.0155 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale start | 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member distribution, first payment (\$) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| month paid | 2026-04-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member distribution, second payment (\$) | 750000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| month paid | 2027-01-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use the Conference growth rates? (1 yes, 0 no) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loaded imports vs the Sep to Dec 2025 pace, once fully in ef | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unannounced loss of general-book clients, per year | 0.04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shrinkage of the Golden Isles accounts, per year | 0.12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Win rate on open deals (excluding Halcyondale) | 0.34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume achieved as % of volume at proposal | 0.58 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Further new clients starting per month, from April | 0.67 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full monthly volume of a typical new client (\$) | 165000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale volume vs its own 2024 and 2025 average | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calder Ridge days to pay | 51 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All other debtors, days to pay | 39.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Commitment, or base (\$) | 22000000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seasonal Overline (\$) | 4500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin over SOFR | 0.026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unused fee | 0.0025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum usage, % of commitment | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closing fee, % of commitment incl. Overline | 0.0025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline reservation fee (\$) | 15000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overline last day (120 days) | 2026-12-29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: Calder share bought | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halcyondale: other share bought | 0.6563 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (the rest is in the original file)

## OFC\_memo\_bank\_renewal.docx

[Open the file](output/OFC_memo_bank_renewal.docx) · Word document, 109 KB

**To:** Dwight Luna and the members, Ossabaw Freight Capital, LLC

**From:** Linh Ramos, Risk Analyst

**Through:** Judith Tanaka, Chief Financial Officer

**Date:** January 21, 2026

**Subject:** The bank renewal, Halcyondale and the member distribution

**We can renew the line and bring on Halcyondale on September 1. We cannot also pay \$900,000 to members in April.** The distribution is the piece to move. I recommend:

1.  **Bank: Option C, with the overline starting September 1, 2026.** Vernon River needs our answer by January 30.

2.  **Halcyondale: yes, at the 90% advance and 1.55% fee proposed, but without its Calder Ridge invoices.**

3.  **Distribution: nothing in April. Pay \$750,000 on January 29, 2027 and the last \$150,000 in March 2027.**

The plan as first proposed (Option B, all of Halcyondale, \$900,000 in April) would take us outside the bank’s terms from May 2026 on. The bank requires us to keep at least \$750,000 of unused borrowing room at all times. By October we would be \$920,000 over what the bank will lend. Our debt would also reach 4.69 times our capital, against a limit of 4.00. Either one is an immediate default.

**Borrowing room at the highest point of each month, March 2026 to February 2027, best estimate**

(picture: Line chart of borrowing room by month. Recommended plan stays above \$1.0 million. Plan as requested falls below \$0.75 million from May and to minus \$0.92 million in October.)

#### How much business we will be funding

I expect to buy about 10% fewer invoices in 2026 than in 2025, even with Halcyondale. There are three reasons.

- **Tybee Roads leaves on February 27.** It was our largest client, with 8.6% of purchases and \$580,000 of fees last year. Jesup is also closing.

- **The harbor has slowed.** From September to December, loaded imports ran 7% below the 2025 average after allowing for season. If that pace holds, 2026 ends 6.4% down. The Conference expects growth of 4%, but its January forecast has been too high in six of the last seven years. Its own survey shows weak bookings for February and March.

- **New clients will not fill the gap by fall.** We win about a third of the deals we open, and those clients bring 58% of the volume first discussed. By October I expect about \$2.9 million a month from new clients, including Halcyondale. Hector hopes for more than \$4 million.

December’s record was real, but it did not come from more business. Purchases in the fourth quarter were 8% lower than a year before. We had more money out because Calder Ridge now takes 51 days to pay instead of 34.

| **Recommended plan**                               | **Low**          | **Best estimate** | **High**        |
|----------------------------------------------------|------------------|-------------------|-----------------|
| Loaded imports in 2026 (change from 2025)          | 1,192,000 (−12%) | 1,269,000 (−6%)   | 1,346,000 (−1%) |
| Invoice purchases in 2026, \$ million (change)     | 212 (−16%)       | 228 (−10%)        | 244 (−4%)       |
| Most money out to clients, net, \$ million         | 26.9             | 29.7              | 32.6            |
| **Highest line balance, \$ million**               | **21.2**         | **23.8**          | **26.4**        |
| **Least room, March to December 2026, \$ million** | **1.44**         | **1.16**          | **0.05**        |

Low and High are each about a one-in-ten outcome. The peak is October and November in every case.

#### 1. The bank: Option C, overline from September 1

Option B’s extra room is mostly out of reach. The bank lends 85 cents on each eligible dollar we have out, under every option. At our October peak that comes to \$25.0 million, whatever the size of the line. A bigger book uses up room, because we fund the other 15 cents ourselves.

| **Facility year, best estimate**             | **Option A**                    | **Option B** | **Option C**                  |
|----------------------------------------------|---------------------------------|--------------|-------------------------------|
| Line size, \$ million                        | 23.0                            | 30.0         | 22.0, or 26.5 in the overline |
| Highest balance we could carry, \$ million\* | 22.3                            | 24.2         | 24.2                          |
| Highest balance we expect, \$ million        | 23.8                            | 23.8         | 23.8                          |
| Cost above SOFR                              | \$572,000                       | \$635,000    | \$597,000                     |
| Does it fit?                                 | No: short September to November | Yes          | Yes                           |

\* After keeping \$750,000 free, at the October peak.

Option B has the lowest margin but costs about \$38,000 more in total. It charges us when the average balance is under \$21 million, and we will be under that in most months. Its one advantage is in a strong year. It would spare us from having to slow new business, as described under “What could change this.” If that matters more to you than the cost, B is a reasonable second choice. It does not make the April distribution or Halcyondale’s Calder Ridge invoices fit.

**Why September 1.** The overline lasts 120 days and cannot be moved. From September 1 it runs to December 29 and covers the whole peak. An August start would end on November 28, with the balance still about \$1.2 million too high. An October start would leave us \$1.0 million short in September, when Halcyondale arrives.

#### 2. Halcyondale: yes, without Calder Ridge

Halcyondale bills \$2.2 million a month on average, not \$2.6 million. About a third of that is to Calder Ridge, which was already 24% of our book at year end. The bank’s new terms lend nothing on any one debtor above 20%. With Calder Ridge included, our room in October falls to about \$14,000 even with no distribution. Without it, the room is \$1.16 million. Halcyondale has already said it will leave out up to two debtors to keep the 90% advance.

On these terms we would buy about \$1.4 million a month and earn roughly \$11,000 a month after interest and losses. I would put four conditions in the agreement: a first term of 12 months with a fee for leaving early; a funding cap of \$2.5 million; our right to leave out Bayline as the second debtor; and our own check of its invoices before September 1.

#### 3. The distribution: January, not April

April looks safe because the line is at its lowest. We would pass the bank’s test on the day, with \$840,000 of room left. But the money does not come back by fall. With Option C and Halcyondale on my terms, paying \$900,000 in April leaves \$235,000 of room in October. **Turning down Halcyondale would not rescue it:** room would still fall to \$330,000 in November.

If members need something in April, \$150,000 is the most I could support. It would use up my safety margin in October, and the January payment would then take February’s room below that margin. The absolute limit is just under \$400,000, with nothing in January and no cushion at all. Tax distributions continue as usual and are in these figures. For scale, I expect net income of about \$480,000 this year, against \$1.07 million in 2025.

The January payment should be confirmed in mid-January on actual figures. The March payment depends on the next renewal, because this facility ends on February 26, 2027. I have kept \$250,000 above the bank’s minimum in every month.

#### What could change this

- **A strong year (High case).** We would fall about \$0.7 million short of the minimum in July and August, before the overline starts, and again in October and November. If the highest April balance is above \$17.5 million (I expect \$17.0 million), we should pause new clients from May. We would also leave out Bayline and hold back the January payment. That still leaves about \$0.4 million to find in July and August, by buying fewer invoices.

- **Calder Ridge.** It owed us \$5.8 million net at year end, more than our \$4.6 million of equity. If it slowed to 58 days, we would be below the minimum in October. I suggest cutting its credit limit from \$9.0 million to \$6.5 million and reviewing its 2025 statements as soon as they arrive in April.

- **A large credit loss.** A \$500,000 loss in September would put us below the minimum in October and over the debt limit. A \$250,000 loss would not.

#### What we need from you

By **Friday, January 30**: your agreement to Option C with a September 1 overline start, so that Judith can return the bank’s form. By the end of February: your agreement to the new distribution dates, and to Hector offering Halcyondale the terms above.

#### The forecast month by month, recommended plan

|              | **Loaded imports** | **Invoices bought** | **Money out, net** | **Line balance** | **Line, low to high** | **Room** |
|--------------|--------------------|---------------------|--------------------|------------------|-----------------------|----------|
| January 2026 | 103,100            | 19.6                | 26.5               | 21.0             | 20.9 to 21.1          | 1.35     |
| February     | 95,300             | 18.0                | 26.5               | 21.0             | 20.6 to 21.4          | 1.29     |
| March        | 89,800             | 15.8                | 23.2               | 17.7             | 17.0 to 18.3          | 1.58     |
| April        | 104,100            | 17.8                | 22.6               | 17.0             | 16.1 to 18.0          | 1.74     |
| May          | 99,500             | 17.3                | 23.9               | 18.3             | 17.0 to 19.6          | 1.58     |
| June         | 107,700            | 18.5                | 24.1               | 18.5             | 16.9 to 20.2          | 1.55     |
| July         | 112,700            | 19.2                | 25.5               | 19.9             | 17.9 to 21.9          | 1.41     |
| August       | 109,200            | 18.8                | 25.6               | 19.9             | 17.8 to 21.9          | 1.41     |
| September    | 113,500            | 20.9                | 28.1               | 22.3             | 19.9 to 24.7          | 1.30     |
| **October**  | **125,500**        | **22.7**            | **29.7**           | **23.8**         | **21.2 to 26.4**      | **1.16** |
| November     | 107,300            | 20.1                | 29.7               | 23.8             | 21.1 to 26.4          | 1.21     |
| December     | 101,200            | 19.1                | 27.4               | 21.4             | 18.9 to 23.9          | 1.62     |
| January 2027 | 99,100             | 18.9                | 25.8               | 20.7             | 18.3 to 23.2          | 1.05     |
| February     | 95,300             | 18.3                | 26.2               | 21.0             | 18.5 to 23.5          | 1.02     |

Best estimate except where marked. Dollars in millions. Money out, line and room are at the highest Friday of the month. January and February 2026 are under the existing line.
