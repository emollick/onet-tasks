# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## data\_room\_questions\_answers.docx

[Open the file](inputs/data_room_questions_answers.docx) · Word document, 38 KB

#### Data room questions and answers

Hearthwick Stove Parts, file UBB-2026-0417. Kept by Russell Patterson, Uwharrie Business Brokers. Answers are from Arthur Bowman (AB), Sergio Hanson (SH) and Cheryl Powell, bookkeeper (CP). Last updated November 12, 2026.

| No. | Question                                                  | Answer                                                                                                                                                                                                                                                                           | By  |
|-----|-----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| 1   | What time zone are the exports in?                        | Store, Analytics, Google Ads and Microsoft are all Eastern. Search Console is Pacific, which we cannot change.                                                                                                                                                                   | SH  |
| 2   | How was the Analytics export made?                        | Free-form report by day, default channel group, session source/medium and country. All visits, no filters or segments. One property since 2022.                                                                                                                                  | SH  |
| 3   | How were the Search Console files made?                   | Pulled through the API, search type Web. Three pulls: by day and device for the whole site, by month and page, by week and query. Weeks start Monday, so the first and last weeks are part weeks. Google leaves some rare searches out of the query pull.                        | SH  |
| 4   | What do the sales channel codes in the order export mean? | web is the website checkout. amazon and ebay come in through the connector. shopify_draft_order is an order we key ourselves, phone or counter.                                                                                                                                  | SH  |
| 5   | Where do the "Visit" columns on an order come from?       | The store platform writes them on its own server when the order is placed. They show the visit in which the customer bought. They do not come from Analytics or from the ad tags. They are blank for Amazon, eBay and phone orders, and blank when someone types the address in. | SH  |
| 6   | What is "First-time" and "Returning"?                     | Set by the store from the customer record, going back to 2016.                                                                                                                                                                                                                   | SH  |
| 7   | How are refunds shown?                                    | Goods refunds only, against the original order. The books do the same, so a refund in March for a January order reduces January.                                                                                                                                                 | CP  |
| 8   | Do the monthly books agree with the order export?         | Yes, by channel and month, after cancelled and test orders are taken out.                                                                                                                                                                                                        | CP  |
| 9   | Has the Amazon business changed?                          | We listed another 60 items in late 2025. It sells more but Amazon takes its cut.                                                                                                                                                                                                 | AB  |
| 10  | Any limits on advertising spend?                          | No. Daily budgets are set well above what Google spends. The return target is the same one we have had since spring 2024.                                                                                                                                                        | SH  |
| 11  | Is there anyone else running ads or SEO for you?          | No. Just Sergio, on his monthly rate. No other ad platforms.                                                                                                                                                                                                                     | AB  |
| 12  | Do you sell on a subscription or service plan?            | No. People come back when the next part wears out.                                                                                                                                                                                                                               | AB  |
| 13  | Can Buyer have direct logins before closing?              | View-only logins can be given after the purchase agreement is signed. Until then please work from the files.                                                                                                                                                                     | AB  |
| 14  | What are the largest supplier terms?                      | Net 30 with Norvik and Alderbrook. Kestrel is prepaid. See supplier folder.                                                                                                                                                                                                      | CP  |
| 15  | Any price changes in the past two years?                  | Small ones, under 3% overall. Free shipping has been at \$149 throughout.                                                                                                                                                                                                        | AB  |

## ga4\_sessions\_daily.csv

[Open the file](inputs/ga4_sessions_daily.csv) · CSV table, 883 KB

| # ---------------------------------------- |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Hearthwick Stove Parts - GA4 (web) |   |   |   |   |   |   |   |   |   |
| # Free form export: sessions by source | daily |   |   |   |   |   |   |   |   |
| # 20241101-20261031 |   |   |   |   |   |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |   |   |   |   |   |
| Date | Session default channel group | Session source / medium | Country | Sessions | Engaged sessions | User engagement (seconds) | Views | Ecommerce purchases | Purchase revenue |
| 20241101 | Cross-network | google / cpc | United States | 113 | 60 | 6155 | 331 | 4 | 1001.88 |
| 20241101 | Direct | (direct) / (none) | Canada | 7 | 2 | 404 | 24 | 0 | 0.0 |
| 20241101 | Direct | (direct) / (none) | United States | 220 | 105 | 15600 | 713 | 3 | 169.38 |
| 20241101 | Email | klaviyo / email | United States | 77 | 44 | 5409 | 269 | 3 | 354.51 |
| 20241101 | Organic Search | bing / organic | United States | 38 | 21 | 2958 | 149 | 0 | 0.0 |
| 20241101 | Organic Search | duckduckgo / organic | United States | 10 | 7 | 588 | 27 | 0 | 0.0 |
| 20241101 | Organic Search | google / organic | Canada | 28 | 17 | 2065 | 76 | 0 | 0.0 |
| 20241101 | Organic Search | google / organic | United States | 700 | 415 | 53225 | 2072 | 10 | 1630.8 |
| 20241101 | Organic Social | facebook.com / referral | United States | 51 | 19 | 1903 | 80 | 0 | 0.0 |
| 20241101 | Organic Social | pinterest.com / referral | United States | 19 | 8 | 624 | 33 | 0 | 0.0 |
| 20241101 | Paid Search | bing / cpc | United States | 23 | 12 | 1156 | 58 | 0 | 0.0 |
| 20241101 | Paid Search | google / cpc | United States | 75 | 37 | 4710 | 244 | 4 | 354.6 |
| 20241101 | Referral | hearth-talk-forum.com / referral | United States | 22 | 13 | 1515 | 69 | 2 | 231.3 |
| 20241101 | Referral | norvikstoves.com / referral | United States | 21 | 8 | 1417 | 60 | 0 | 0.0 |
| 20241102 | Cross-network | google / cpc | United States | 120 | 69 | 6349 | 344 | 2 | 66.78 |
| 20241102 | Direct | (direct) / (none) | Canada | 10 | 7 | 792 | 32 | 0 | 0.0 |
| 20241102 | Direct | (direct) / (none) | United States | 243 | 130 | 16612 | 814 | 2 | 187.2 |
| 20241102 | Email | klaviyo / email | United States | 66 | 40 | 5148 | 227 | 2 | 248.22 |
| 20241102 | Organic Search | bing / organic | United States | 44 | 26 | 3658 | 148 | 2 | 92.34 |
| 20241102 | Organic Search | duckduckgo / organic | United States | 14 | 9 | 929 | 40 | 0 | 0.0 |
| 20241102 | Organic Search | google / organic | Canada | 26 | 10 | 1869 | 77 | 0 | 0.0 |
| 20241102 | Organic Search | google / organic | United States | 670 | 393 | 49825 | 2010 | 10 | 1018.44 |
| 20241102 | Organic Social | facebook.com / referral | United States | 47 | 15 | 1628 | 86 | 1 | 86.4 |
| 20241102 | Organic Social | pinterest.com / referral | United States | 26 | 11 | 671 | 49 | 1 | 26.1 |
| 20241102 | Paid Search | bing / cpc | United States | 20 | 8 | 949 | 63 | 0 | 0.0 |
| 20241102 | Paid Search | google / cpc | United States | 66 | 35 | 3935 | 181 | 1 | 150.3 |
| 20241102 | Referral | hearth-talk-forum.com / referral | United States | 21 | 11 | 1405 | 63 | 0 | 0.0 |
| 20241102 | Referral | norvikstoves.com / referral | United States | 21 | 17 | 1346 | 67 | 2 | 436.5 |
| 20241103 | Cross-network | google / cpc | United States | 106 | 60 | 6273 | 317 | 1 | 116.1 |
| 20241103 | Direct | (direct) / (none) | Canada | 10 | 5 | 657 | 25 | 0 | 0.0 |
| 20241103 | Direct | (direct) / (none) | United States | 265 | 149 | 18921 | 824 | 10 | 1356.3 |
| 20241103 | Email | klaviyo / email | United States | 71 | 41 | 5399 | 269 | 2 | 140.67 |
| 20241103 | Organic Search | bing / organic | United States | 34 | 23 | 2027 | 112 | 0 | 0.0 |
| 20241103 | Organic Search | duckduckgo / organic | United States | 8 | 7 | 556 | 33 | 0 | 0.0 |
| 20241103 | Organic Search | google / organic | Canada | 31 | 19 | 2172 | 109 | 0 | 0.0 |
| 20241103 | Organic Search | google / organic | United States | 657 | 391 | 53606 | 1990 | 11 | 1358.91 |
| 20241103 | Organic Social | facebook.com / referral | United States | 54 | 20 | 1857 | 97 | 0 | 0.0 |
| 20241103 | Organic Social | pinterest.com / referral | United States | 31 | 12 | 1093 | 57 | 0 | 0.0 |
| 20241103 | Paid Search | bing / cpc | United States | 21 | 10 | 1204 | 56 | 0 | 0.0 |
| 20241103 | Paid Search | google / cpc | United States | 79 | 40 | 4606 | 249 | 1 | 241.2 |
| 20241103 | Referral | hearth-talk-forum.com / referral | United States | 23 | 12 | 1376 | 60 | 0 | 0.0 |
| 20241103 | Referral | norvikstoves.com / referral | United States | 30 | 18 | 2161 | 76 | 0 | 0.0 |
| 20241104 | Cross-network | google / cpc | United States | 128 | 75 | 7827 | 395 | 0 | 0.0 |
| 20241104 | Direct | (direct) / (none) | Canada | 9 | 6 | 605 | 23 | 0 | 0.0 |
| 20241104 | Direct | (direct) / (none) | Singapore | 1 | 0 | 0 | 1 | 0 | 0.0 |
| 20241104 | Direct | (direct) / (none) | United States | 291 | 158 | 21107 | 976 | 10 | 1257.3 |
| 20241104 | Email | klaviyo / email | United States | 78 | 47 | 5561 | 251 | 1 | 221.94 |
| 20241104 | Organic Search | bing / organic | United States | 47 | 31 | 3338 | 157 | 0 | 0.0 |
| 20241104 | Organic Search | duckduckgo / organic | United States | 15 | 9 | 1164 | 57 | 0 | 0.0 |
| 20241104 | Organic Search | google / organic | Canada | 24 | 11 | 1942 | 65 | 0 | 0.0 |
| 20241104 | Organic Search | google / organic | United States | 775 | 459 | 55579 | 2164 | 18 | 2737.26 |
| 20241104 | Organic Social | facebook.com / referral | United States | 52 | 24 | 1659 | 82 | 1 | 71.1 |
| 20241104 | Organic Social | pinterest.com / referral | United States | 33 | 12 | 1009 | 62 | 0 | 0.0 |
| 20241104 | Paid Search | bing / cpc | United States | 24 | 16 | 1162 | 61 | 0 | 0.0 |

… (12,454 more rows in the original file)

## google\_ads\_report.xlsx

[Open the file](inputs/google_ads_report.xlsx) · Excel workbook, 125 KB

**Sheet: Campaign by day**

| Campaign report - Hearthwick Stove Parts (418-226-9037) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| November 1, 2024 - October 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Day | Campaign ID | Campaign | Campaign type | Impr. | Clicks | CTR | Avg. CPC | Cost (USD) | Conversions | Cost / conv. | Conv. value |
| 2024-11-01 | 20418837126 | HW \| PMax \| All products | Performance Max | 11532 | 121 | 0.0105 | 0.75 | 90.16 | 4.04 | 22.32 | 1031.94 |
| 2024-11-01 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2127 | 79 | 0.0371 | 0.85 | 67.07 | 5.12 | 13.1 | 484.82 |
| 2024-11-02 | 20418837126 | HW \| PMax \| All products | Performance Max | 12896 | 135 | 0.0105 | 0.75 | 101.6 | 3.03 | 33.53 | 317.22 |
| 2024-11-02 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1638 | 67 | 0.0409 | 0.86 | 57.68 | 1.08 | 53.41 | 154.81 |
| 2024-11-03 | 20418837126 | HW \| PMax \| All products | Performance Max | 11001 | 119 | 0.0108 | 0.73 | 86.49 | 1.01 | 85.63 | 119.58 |
| 2024-11-03 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2181 | 90 | 0.0413 | 0.84 | 75.56 | 1.01 | 74.81 | 248.44 |
| 2024-11-04 | 20418837126 | HW \| PMax \| All products | Performance Max | 12855 | 136 | 0.0106 | 0.71 | 96.27 | 1.01 | 95.32 | 73.23 |
| 2024-11-04 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1701 | 75 | 0.0441 | 0.9 | 67.66 | 0 | 0 | 0 |
| 2024-11-05 | 20418837126 | HW \| PMax \| All products | Performance Max | 12042 | 138 | 0.0115 | 0.8 | 110.39 | 0 | 0 | 0 |
| 2024-11-05 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2273 | 84 | 0.037 | 0.83 | 69.93 | 1.04 | 67.24 | 162.22 |
| 2024-11-06 | 20418837126 | HW \| PMax \| All products | Performance Max | 12424 | 127 | 0.0102 | 0.71 | 90.02 | 3.16 | 28.49 | 311.47 |
| 2024-11-06 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2088 | 80 | 0.0383 | 0.86 | 68.48 | 7.19 | 9.52 | 839.86 |
| 2024-11-07 | 20418837126 | HW \| PMax \| All products | Performance Max | 12407 | 126 | 0.0102 | 0.68 | 85.21 | 4.12 | 20.68 | 458.68 |
| 2024-11-07 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1866 | 76 | 0.0407 | 0.9 | 68.75 | 2.2 | 31.25 | 43.57 |
| 2024-11-08 | 20418837126 | HW \| PMax \| All products | Performance Max | 11539 | 124 | 0.0107 | 0.74 | 91.86 | 2.07 | 44.38 | 454.23 |
| 2024-11-08 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1703 | 75 | 0.044 | 0.95 | 71.5 | 1.05 | 68.1 | 166.86 |
| 2024-11-09 | 20418837126 | HW \| PMax \| All products | Performance Max | 12721 | 126 | 0.0099 | 0.77 | 96.7 | 4.12 | 23.47 | 589.57 |
| 2024-11-09 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1499 | 64 | 0.0427 | 0.94 | 60.37 | 0.97 | 62.24 | 112.17 |
| 2024-11-10 | 20418837126 | HW \| PMax \| All products | Performance Max | 12814 | 143 | 0.0112 | 0.72 | 102.95 | 1.07 | 96.21 | 248.44 |
| 2024-11-10 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1933 | 82 | 0.0424 | 0.92 | 75.35 | 1.06 | 71.08 | 218.77 |
| 2024-11-11 | 20418837126 | HW \| PMax \| All products | Performance Max | 12250 | 148 | 0.0121 | 0.66 | 97.31 | 4.99 | 19.5 | 548.97 |
| 2024-11-11 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2254 | 95 | 0.0421 | 0.89 | 84.13 | 0 | 0 | 0 |
| 2024-11-12 | 20418837126 | HW \| PMax \| All products | Performance Max | 13737 | 142 | 0.0103 | 0.74 | 104.73 | 3.26 | 32.13 | 214.14 |
| 2024-11-12 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1791 | 70 | 0.0391 | 0.86 | 60.23 | 0 | 0 | 0 |
| 2024-11-13 | 20418837126 | HW \| PMax \| All products | Performance Max | 12040 | 133 | 0.011 | 0.77 | 102.33 | 1.04 | 98.39 | 81.58 |
| 2024-11-13 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2372 | 90 | 0.0379 | 0.94 | 84.39 | 1.08 | 78.14 | 35.23 |
| 2024-11-14 | 20418837126 | HW \| PMax \| All products | Performance Max | 14152 | 140 | 0.0099 | 0.69 | 97.04 | 4.11 | 23.61 | 888.99 |
| 2024-11-14 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1821 | 76 | 0.0417 | 0.84 | 64.07 | 1.07 | 59.88 | 211.91 |
| 2024-11-15 | 20418837126 | HW \| PMax \| All products | Performance Max | 13715 | 136 | 0.0099 | 0.73 | 99.69 | 3.02 | 33.01 | 406.95 |
| 2024-11-15 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2011 | 83 | 0.0413 | 0.89 | 73.72 | 1.07 | 68.9 | 331.22 |
| 2024-11-16 | 20418837126 | HW \| PMax \| All products | Performance Max | 10932 | 112 | 0.0102 | 0.77 | 85.72 | 2.88 | 29.76 | 358.47 |
| 2024-11-16 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1763 | 69 | 0.0391 | 0.88 | 60.74 | 2.11 | 28.79 | 58.59 |
| 2024-11-17 | 20418837126 | HW \| PMax \| All products | Performance Max | 12899 | 120 | 0.0093 | 0.72 | 85.9 | 4 | 21.48 | 351.33 |
| 2024-11-17 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1699 | 75 | 0.0441 | 0.86 | 64.49 | 6.09 | 10.59 | 710.08 |
| 2024-11-18 | 20418837126 | HW \| PMax \| All products | Performance Max | 12237 | 122 | 0.01 | 0.7 | 85.92 | 3.04 | 28.26 | 409.73 |
| 2024-11-18 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2117 | 86 | 0.0406 | 0.87 | 74.89 | 1.04 | 72.01 | 228.97 |
| 2024-11-19 | 20418837126 | HW \| PMax \| All products | Performance Max | 13637 | 154 | 0.0113 | 0.79 | 122.19 | 7.05 | 17.33 | 1060.86 |
| 2024-11-19 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2013 | 79 | 0.0392 | 0.86 | 68.26 | 4.22 | 16.18 | 476.48 |
| 2024-11-20 | 20418837126 | HW \| PMax \| All products | Performance Max | 13927 | 156 | 0.0112 | 0.7 | 109.6 | 3.14 | 34.9 | 266.05 |
| 2024-11-20 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1756 | 65 | 0.037 | 0.84 | 54.78 | 3.09 | 17.73 | 423.64 |
| 2024-11-21 | 20418837126 | HW \| PMax \| All products | Performance Max | 12645 | 134 | 0.0106 | 0.78 | 104.47 | 2.97 | 35.18 | 355.97 |
| 2024-11-21 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1858 | 73 | 0.0393 | 0.87 | 63.36 | 2.09 | 30.32 | 62.11 |
| 2024-11-22 | 20418837126 | HW \| PMax \| All products | Performance Max | 13661 | 148 | 0.0108 | 0.74 | 109.65 | 3.15 | 34.81 | 379.79 |
| 2024-11-22 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2066 | 74 | 0.0358 | 0.9 | 66.46 | 3.05 | 21.79 | 390.27 |
| 2024-11-23 | 20418837126 | HW \| PMax \| All products | Performance Max | 10752 | 123 | 0.0114 | 0.67 | 81.83 | 3.12 | 26.23 | 393.98 |
| 2024-11-23 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1895 | 76 | 0.0401 | 0.84 | 64.05 | 1.03 | 62.18 | 218.77 |
| 2024-11-24 | 20418837126 | HW \| PMax \| All products | Performance Max | 15169 | 145 | 0.0096 | 0.69 | 99.54 | 2.03 | 49.03 | 395.83 |
| 2024-11-24 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1944 | 77 | 0.0396 | 0.88 | 67.92 | 5.06 | 13.42 | 783.69 |
| 2024-11-25 | 20418837126 | HW \| PMax \| All products | Performance Max | 12336 | 136 | 0.011 | 0.73 | 99.01 | 1.01 | 98.03 | 130.71 |
| 2024-11-25 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1504 | 65 | 0.0432 | 0.87 | 56.67 | 2.03 | 27.92 | 207.65 |
| 2024-11-26 | 20418837126 | HW \| PMax \| All products | Performance Max | 11697 | 139 | 0.0119 | 0.7 | 96.69 | 1.99 | 48.59 | 244.73 |
| 2024-11-26 | 19860275541 | HW \| Search \| Parts non-brand | Search | 2235 | 83 | 0.0371 | 0.92 | 76.47 | 2.07 | 36.94 | 360.6 |
| 2024-11-27 | 20418837126 | HW \| PMax \| All products | Performance Max | 11790 | 126 | 0.0107 | 0.7 | 87.62 | 1.03 | 85.07 | 155.74 |
| 2024-11-27 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1969 | 84 | 0.0427 | 0.96 | 80.91 | 2.11 | 38.35 | 279.03 |
| 2024-11-28 | 20418837126 | HW \| PMax \| All products | Performance Max | 12617 | 129 | 0.0102 | 0.77 | 98.89 | 3 | 32.96 | 422.71 |
| 2024-11-28 | 19860275541 | HW \| Search \| Parts non-brand | Search | 1658 | 63 | 0.038 | 0.91 | 57.31 | 1.06 | 54.07 | 338.36 |
| 2024-11-29 | 20418837126 | HW \| PMax \| All products | Performance Max | 10394 | 114 | 0.011 | 0.69 | 79.02 | 2.22 | 35.59 | 193.37 |

… (1,807 more rows in the original file)

**Sheet: Conversion actions**

| Month | Campaign | Conversion action | Goal | Conversions | Conv. value |
|---|---|---|---|---|---|
| 2024-11 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 81.73 | 10944.4 |
| 2024-11 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 64.1 | 8260.05 |
| 2024-12 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 102.12 | 11025.2 |
| 2024-12 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 52.35 | 5577.11 |
| 2025-01 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 76.06 | 8460.16 |
| 2025-01 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 40.23 | 4489.46 |
| 2025-02 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 51.95 | 8308.73 |
| 2025-02 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 46.41 | 5719.04 |
| 2025-03 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 52.94 | 5119.99 |
| 2025-03 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 28.05 | 3682.81 |
| 2025-04 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 38.22 | 4925.83 |
| 2025-04 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 15.31 | 1728.86 |
| 2025-05 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 34.69 | 4309.61 |
| 2025-05 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 18.53 | 2315.94 |
| 2025-06 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 39.72 | 6230.74 |
| 2025-06 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 17.44 | 2316.31 |
| 2025-07 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 44.19 | 5082.31 |
| 2025-07 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 27.94 | 3937.72 |
| 2025-08 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 57.37 | 8431.04 |
| 2025-08 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 27.79 | 3630.33 |
| 2025-09 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 63.51 | 8076.95 |
| 2025-09 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 70.91 | 9812.46 |
| 2025-09 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 35.25 | 4042.47 |
| 2025-10 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 80.63 | 11103.6 |
| 2025-10 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 94.89 | 10598.8 |
| 2025-10 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 52.43 | 5790.03 |
| 2025-11 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 94.55 | 12883.5 |
| 2025-11 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 94.36 | 11945.6 |
| 2025-11 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 52.93 | 7436.59 |
| 2025-12 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 93.23 | 12809 |
| 2025-12 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 83.64 | 10371.5 |
| 2025-12 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 49.38 | 6834.83 |
| 2026-01 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 99.84 | 11772.2 |
| 2026-01 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 37.95 | 3515.74 |
| 2026-01 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 38.98 | 5372.71 |
| 2026-02 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 63.72 | 7891.28 |
| 2026-02 | HW \| PMax \| All products | Google Shopping App Purchase | Purchase | 24.79 | 2435.48 |
| 2026-02 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 67.72 | 9602.67 |
| 2026-02 | HW \| Search \| Brand | Google Shopping App Purchase | Purchase | 27.77 | 3618.48 |
| 2026-02 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 33.95 | 3609.93 |
| 2026-02 | HW \| Search \| Parts non-brand | Google Shopping App Purchase | Purchase | 13.54 | 1500.89 |
| 2026-03 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 60.46 | 8549.07 |
| 2026-03 | HW \| PMax \| All products | Google Shopping App Purchase | Purchase | 60.86 | 8582.46 |
| 2026-03 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 51.73 | 5533.08 |
| 2026-03 | HW \| Search \| Brand | Google Shopping App Purchase | Purchase | 51.65 | 5549.95 |
| 2026-03 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 28.55 | 4077.6 |
| 2026-03 | HW \| Search \| Parts non-brand | Google Shopping App Purchase | Purchase | 28.85 | 4063.56 |
| 2026-04 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 48.64 | 7705.78 |
| 2026-04 | HW \| PMax \| All products | Google Shopping App Purchase | Purchase | 48.71 | 7744.9 |
| 2026-04 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 43.7 | 4728.18 |
| 2026-04 | HW \| Search \| Brand | Google Shopping App Purchase | Purchase | 43.5 | 4789.2 |
| 2026-04 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 18.52 | 2262.44 |
| 2026-04 | HW \| Search \| Parts non-brand | Google Shopping App Purchase | Purchase | 18.54 | 2247.69 |
| 2026-05 | HW \| PMax \| All products | HW Purchase (GTM) | Purchase | 50.31 | 6736.67 |
| 2026-05 | HW \| PMax \| All products | Google Shopping App Purchase | Purchase | 50.65 | 6747.71 |
| 2026-05 | HW \| Search \| Brand | HW Purchase (GTM) | Purchase | 24.62 | 3142.25 |
| 2026-05 | HW \| Search \| Brand | Google Shopping App Purchase | Purchase | 24.76 | 3148.4 |
| 2026-05 | HW \| Search \| Parts non-brand | HW Purchase (GTM) | Purchase | 17.67 | 2637.06 |
| 2026-05 | HW \| Search \| Parts non-brand | Google Shopping App Purchase | Purchase | 17.49 | 2642.98 |

… (30 more rows in the original file)

**Sheet: Settings**

| Campaign settings, as at 2026-11-04 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Campaign ID | Campaign | Status | Bid strategy | Target ROAS | Daily budget | Started | Conversion goals |
| 19860275541 | HW \| Search \| Parts non-brand | Enabled | Maximize conversion value | 350% | 400 | 2023-03-06 | Account default |
| 20418837126 | HW \| PMax \| All products | Enabled | Maximize conversion value | 350% | 600 | 2023-09-18 | Account default |
| 22716409583 | HW \| Search \| Brand | Enabled | Manual CPC | -- | 60 | 2025-09-02 | Account default |
| Conversion action | Source | Category | Action optimization | Count | Click window | Attribution | Include in "Conversions" |
| HW Purchase (GTM) | Website | Purchase | Primary | Every | 30 days | Data-driven | Yes |
| Google Shopping App Purchase | Website | Purchase | Primary | Every | 30 days | Data-driven | Yes |
| Google Shopping App Add To Cart | Website | Add to cart | Secondary | Every | 30 days | Data-driven | No |
| Google Shopping App Page View | Website | Page view | Secondary | Every | 30 days | Data-driven | No |

## hearthwick\_profit\_and\_loss.xlsx

[Open the file](inputs/hearthwick_profit_and_loss.xlsx) · Excel workbook, 12 KB

**Sheet: P&amp;L by month**

| Bowman Hearth Supply LLC dba Hearthwick Stove Parts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Profit and loss by month, Nov 2024 - Oct 2026. Prepared by C. Powell, bookkeeper, 11/06/2026. Unaudited. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Nov 2024 | Dec 2024 | Jan 2025 | Feb 2025 | Mar 2025 | Apr 2025 | May 2025 | Jun 2025 | Jul 2025 | Aug 2025 | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 |
| Net sales - Online store | 99122.5 | 99899.6 | 95701.8 | 76661.1 | 55339.4 | 45381.3 | 37605.1 | 40481.5 | 42918.7 | 60395.1 | 78939.6 | 102453 | 100133 | 103066 | 86161.5 |
| Net sales - Amazon | 13355.6 | 15813.5 | 13318.1 | 9439.73 | 6561.27 | 5569.29 | 6214.84 | 5366.95 | 4941.39 | 7023.14 | 10130.5 | 14784.1 | 20235.7 | 20901.3 | 19606.8 |
| Net sales - eBay | 4907.6 | 6908.76 | 3770.37 | 2260.8 | 2983.53 | 1771.8 | 2538.22 | 1469.52 | 1856.88 | 2157.12 | 4589.28 | 4245.73 | 4664.88 | 4961.52 | 5140.08 |
| Net sales - Phone / counter | 9249.3 | 12130.6 | 11915.8 | 8629.39 | 6082.68 | 3260.86 | 3718.8 | 2782.55 | 8970.31 | 5567.4 | 6570.9 | 12687.5 | 15221.7 | 9711.9 | 9661.95 |
| Shipping charged to customers | 5243.65 | 5761.05 | 5601.85 | 3970.05 | 3402.9 | 2388 | 2298.45 | 2149.2 | 2457.65 | 3094.45 | 4656.6 | 5701.35 | 5402.85 | 5044.65 | 5263.55 |
| Total income | 131879 | 140513 | 130308 | 100961 | 74369.8 | 58371.3 | 52375.4 | 52249.7 | 61144.9 | 78237.2 | 104887 | 139872 | 145658 | 143686 | 125834 |
| Cost of goods sold | 65453.1 | 68354.7 | 63631.3 | 49847.3 | 36576.8 | 28641.6 | 25410.6 | 25689.6 | 29873.7 | 38636.3 | 51229.5 | 68535.4 | 71577.3 | 71844.6 | 61601.2 |
| Outbound freight | 14098.8 | 15100.2 | 14319.8 | 10523.3 | 8349.18 | 6168.83 | 5750.91 | 5794.96 | 6502.44 | 8280.9 | 11654.7 | 15045.9 | 15160.8 | 14625.6 | 13800.4 |
| Packaging | 1432.78 | 1536.44 | 1434.2 | 1077.78 | 846.32 | 623.38 | 587.88 | 582.2 | 643.26 | 826.44 | 1167.24 | 1523.66 | 1554.9 | 1519.4 | 1428.52 |
| Card and marketplace fees | 6582.09 | 7322.09 | 6404.13 | 4795.83 | 3667.22 | 2845.51 | 2764.08 | 2612.15 | 2842.93 | 3666.22 | 5199.29 | 7074.24 | 7874.3 | 7825.68 | 7325.4 |
| Gross profit | 44311.9 | 48200 | 44518.5 | 34716.9 | 24930.3 | 20092 | 17861.9 | 17570.8 | 21282.6 | 26827.4 | 35636.2 | 47692.8 | 49491 | 47870.6 | 41678.4 |
| Advertising - Google Ads | 4894.71 | 5018.7 | 4735.81 | 3533.86 | 2869.29 | 2042.6 | 1810.79 | 1690.46 | 2013.5 | 2694.52 | 4371.88 | 5930.5 | 6022.74 | 5860.86 | 5259.05 |
| Advertising - Microsoft | 443.07 | 435.8 | 412.4 | 307.82 | 251.25 | 174 | 161.09 | 122.79 | 166.32 | 249.64 | 355.73 | 468.93 | 513.73 | 540.21 | 528.07 |
| Wages and payroll tax (2 part-time packers, 1 customer service) | 6886.54 | 7537.85 | 7380.99 | 7068.65 | 6942.6 | 6990.17 | 6977.95 | 7271.71 | 7205.71 | 7339.51 | 7101.61 | 7254.98 | 7191.07 | 7147.09 | 7795.6 |
| Owner salary | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 |
| Rent - 2,400 sq ft, Hickory | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2150 | 2225 | 2225 | 2225 |
| Website contractor (S. Hanson) | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1400 | 1500 | 1500 | 1500 |
| Software and apps | 892.03 | 904.33 | 916.93 | 917 | 911.03 | 887.39 | 882.04 | 873.49 | 871.9 | 842.88 | 800.01 | 796.3 | 1039.65 | 997.5 | 1000.82 |
| Insurance | 471.7 | 442.51 | 457.51 | 469.51 | 452.32 | 442.75 | 462.17 | 488.15 | 421.8 | 436.54 | 440.42 | 438.74 | 466.31 | 495.17 | 492.25 |
| Accounting and legal | 409.77 | 401.77 | 407.75 | 417.99 | 372.21 | 416.53 | 427.84 | 429.04 | 428.23 | 430.83 | 427.81 | 418.93 | 434.93 | 426.29 | 425.13 |
| Utilities, phone, internet | 546.11 | 505.74 | 495.51 | 523.94 | 518.46 | 503.03 | 490.87 | 485.95 | 571.48 | 546.71 | 538.12 | 496.97 | 515.94 | 545.57 | 539.71 |
| Office, repairs, other | 568.36 | 594.05 | 573.61 | 655.34 | 616.38 | 622.88 | 551.89 | 574.49 | 613.53 | 645.9 | 608.71 | 676.01 | 685.22 | 621.87 | 633.48 |
| Total operating expenses | 22162.3 | 22890.8 | 22430.5 | 20944.1 | 19983.5 | 19129.3 | 18814.6 | 18986.1 | 19342.5 | 20236.5 | 21694.3 | 23531.4 | 24094.6 | 23859.6 | 23899.1 |
| Net income | 22149.6 | 25309.2 | 22088 | 13772.8 | 4946.75 | 962.62 | -952.7 | -1415.31 | 1940.11 | 6590.85 | 13941.9 | 24161.4 | 25396.4 | 24011 | 17779.3 |
| Add back: owner salary | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 |
| Seller's discretionary earnings | 25649.6 | 28809.2 | 25588 | 17272.8 | 8446.75 | 4462.62 | 2547.3 | 2084.69 | 5440.11 | 10090.9 | 17441.9 | 27661.4 | 28896.4 | 27511 | 21279.3 |

… (more columns in the original file)

**Sheet: By sales channel**

| Direct costs by sales channel, 12 months to October 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Freight allocated from carrier invoices by order. Advertising and overheads are not allocated to channels. |   |   |   |   |   |
|   | Online store | Amazon | eBay | Phone / counter | Total |
| Orders (excl. cancelled) | 6677 | 1480 | 366 | 411 | 8934 |
| Net sales | 821122 | 167839 | 37759.7 | 88900.1 | 1,115,620.85 |
| Shipping charged to customers | 43750.2 | 0 | 0 | 1373.1 | 45123.2 |
| Cost of goods sold | 418403 | 87256.3 | 20772.8 | 45636.9 | 572069 |
| Outbound freight | 94981.7 | 18757.8 | 4448.87 | 6577.73 | 124766 |
| Packaging | 9481.34 | 2101.6 | 519.72 | 583.62 | 12686.3 |
| Card and marketplace fees | 29359.6 | 25941.3 | 5193.01 | 2991.84 | 63485.7 |

## letter\_of\_intent\_signed.pdf

[Open the file](inputs/letter_of_intent_signed.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
LOI - Hearthwick Stove Parts - UBB-2026-0417
Page 1
LETTER OF INTENT
Purchase of the assets of Bowman Hearth Supply LLC (dba Hearthwick Stove Parts)
Dated November 9, 2026   |   Broker file UBB-2026-0417
Between Briar Creek Holdings LLC, Charlotte, North Carolina ("Buyer"), by Ruth Anderson and Samuel
Padilla, and Bowman Hearth Supply LLC, Hickory, North Carolina ("Seller"), by Arthur Bowman.
1. Assets
Buyer intends to buy substantially all assets of the business, including the website hearthwickparts.com, its
customer list, supplier accounts, inventory up to $118,000 at cost, the Amazon and eBay seller accounts where
transferable, and all advertising, analytics and search accounts with their history.
2. Price
(a) Base Price: $390,600, being 3.0 times Seller's discretionary earnings for the Current Period as shown in
Seller's books. The Base Price will be restated only if those books are shown to be wrong.
(b) Growth Premium: up to $120,000, being the total of the amounts set against the six Representations in
Schedule B. The Growth Premium reflects the condition of the website's traffic and advertising and is
separate from the Base Price.
3. Inspection of traffic and sales records
(a) Seller has given Buyer the records listed in the data room. Seller will not be asked to alter or re-run them.
(b) Buyer may object to any Representation by written notice to Seller's broker, received by 5:00 p.m.
Eastern on Friday, November 20, 2026. The notice must name the Representation, state the figure Buyer
says is correct, and say in brief how it was reached from the records.
(c) If a Representation named in the notice is inaccurate, the amount set against it is not payable. If a
Representation named in the notice proves accurate, the amount stays payable and Buyer bears the fees of
any independent reviewer engaged on that item.
(d) A Representation not named in the notice is taken as accepted.
4. Closing
Target closing January 15, 2027. Seller will deal only with Buyer until December 31, 2026.
5. Training and handover
Arthur Bowman will give 60 days of handover support, up to 15 hours a week. The website contractor, Sergio
Hanson, has said he will stay on at his present monthly rate if asked.
6. Not binding
Except for Sections 3, 4 and this Section, this letter is a statement of intent and binds neither party until a purchase
agreement is signed. North Carolina law applies.
Briar Creek Holdings LLC
Bowman Hearth Supply LLC
/s/ Ruth Anderson
/s/ Arthur Bowman
/s/ Samuel Padilla
November 9, 2026
November 9, 2026

--- page 2 of 2 ---
LOI - Hearthwick Stove Parts - UBB-2026-0417
Page 2
SCHEDULE B
Traffic and Sales Representations
Definitions
Current Period means the twelve months from November 1, 2025 to October 31, 2026. Prior Period
means the twelve months before it.
Online Store Order means an order placed by a customer through the checkout at hearthwickparts.com. It
does not include orders placed on Amazon or eBay, orders keyed by staff, test orders, or cancelled orders.
Net Sales means the price of goods sold after discounts and refunds, before shipping charges and sales tax.
A refund counts against the order it relates to.
Session means one visit to hearthwickparts.com by a person. Sessions are to be counted on one consistent
basis across the Current Period and the Prior Period.
Organic Search means visits from unpaid listings on a search engine, including free product listings. An
order belongs to the channel of the visit recorded on it.
Paid Search Advertising means Google Ads and Microsoft Advertising. Its cost is the amount those
companies charged.
Representations
No.
Seller represents that:
Amount
B-1
Net Sales from Online Store Orders in the Current Period were not less than $800,000.
$30,000
B-2
Sessions in the Current Period were not more than 5% below Sessions in the Prior Period.
$15,000
B-3
The conversion rate in the Current Period, being Online Store Orders divided by
Sessions, was not less than 2.0%.
$25,000
B-4
Neither pages viewed per Session nor average engagement time per Session in the
Current Period was more than 5% below the Prior Period.
$10,000
B-5
Organic Search produced not less than 42% of Net Sales from Online Store Orders in the
Current Period.
$25,000
B-6
Paid Search Advertising cost not more than $30.00 for each Online Store Order won by it
in the Current Period, each order being counted once.
$15,000
Total Growth Premium
$120,000
```

## microsoft\_ads\_daily.csv

[Open the file](inputs/microsoft_ads_daily.csv) · CSV table, 44 KB

| TimePeriod | CampaignName | Impressions | Clicks | Ctr | AverageCpc | Spend | Conversions | Revenue |
|---|---|---|---|---|---|---|---|---|
| 11/01/2024 | MS \| Shopping \| All | 1964 | 24 | 1.22% | 0.65 | 15.55 | 0 | 0.0 |
| 11/02/2024 | MS \| Shopping \| All | 2080 | 22 | 1.06% | 0.66 | 14.57 | 0 | 0.0 |
| 11/03/2024 | MS \| Shopping \| All | 1729 | 22 | 1.27% | 0.6 | 13.2 | 0 | 0.0 |
| 11/04/2024 | MS \| Shopping \| All | 2173 | 25 | 1.15% | 0.57 | 14.36 | 0 | 0.0 |
| 11/05/2024 | MS \| Shopping \| All | 1870 | 21 | 1.12% | 0.64 | 13.51 | 1 | 95.4 |
| 11/06/2024 | MS \| Shopping \| All | 2024 | 25 | 1.24% | 0.58 | 14.43 | 0 | 0.0 |
| 11/07/2024 | MS \| Shopping \| All | 2354 | 26 | 1.1% | 0.6 | 15.5 | 0 | 0.0 |
| 11/08/2024 | MS \| Shopping \| All | 1774 | 25 | 1.41% | 0.62 | 15.38 | 1 | 34.2 |
| 11/09/2024 | MS \| Shopping \| All | 1964 | 23 | 1.17% | 0.63 | 14.59 | 1 | 151.2 |
| 11/10/2024 | MS \| Shopping \| All | 1626 | 20 | 1.23% | 0.61 | 12.12 | 1 | 79.2 |
| 11/11/2024 | MS \| Shopping \| All | 2524 | 35 | 1.39% | 0.65 | 22.64 | 0 | 0.0 |
| 11/12/2024 | MS \| Shopping \| All | 1488 | 19 | 1.28% | 0.63 | 11.89 | 0 | 0.0 |
| 11/13/2024 | MS \| Shopping \| All | 2674 | 30 | 1.12% | 0.59 | 17.63 | 0 | 0.0 |
| 11/14/2024 | MS \| Shopping \| All | 2037 | 24 | 1.18% | 0.58 | 13.86 | 1 | 29.7 |
| 11/15/2024 | MS \| Shopping \| All | 1754 | 26 | 1.48% | 0.6 | 15.48 | 1 | 16.2 |
| 11/16/2024 | MS \| Shopping \| All | 1769 | 25 | 1.41% | 0.54 | 13.6 | 1 | 30.6 |
| 11/17/2024 | MS \| Shopping \| All | 1478 | 19 | 1.29% | 0.58 | 11.06 | 0 | 0.0 |
| 11/18/2024 | MS \| Shopping \| All | 1975 | 25 | 1.27% | 0.64 | 15.99 | 2 | 108.54 |
| 11/19/2024 | MS \| Shopping \| All | 2563 | 32 | 1.25% | 0.55 | 17.75 | 0 | 0.0 |
| 11/20/2024 | MS \| Shopping \| All | 1147 | 13 | 1.13% | 0.57 | 7.43 | 0 | 0.0 |
| 11/21/2024 | MS \| Shopping \| All | 1352 | 17 | 1.26% | 0.69 | 11.74 | 0 | 0.0 |
| 11/22/2024 | MS \| Shopping \| All | 2203 | 25 | 1.13% | 0.6 | 15.09 | 0 | 0.0 |
| 11/23/2024 | MS \| Shopping \| All | 2582 | 31 | 1.2% | 0.58 | 17.87 | 3 | 577.08 |
| 11/24/2024 | MS \| Shopping \| All | 1959 | 24 | 1.23% | 0.65 | 15.71 | 1 | 36.9 |
| 11/25/2024 | MS \| Shopping \| All | 2042 | 30 | 1.47% | 0.67 | 19.98 | 0 | 0.0 |
| 11/26/2024 | MS \| Shopping \| All | 2469 | 26 | 1.05% | 0.61 | 15.97 | 1 | 16.2 |
| 11/27/2024 | MS \| Shopping \| All | 1540 | 19 | 1.23% | 0.58 | 11.05 | 0 | 0.0 |
| 11/28/2024 | MS \| Shopping \| All | 2510 | 30 | 1.2% | 0.63 | 18.82 | 0 | 0.0 |
| 11/29/2024 | MS \| Shopping \| All | 2102 | 26 | 1.24% | 0.56 | 14.48 | 2 | 145.8 |
| 11/30/2024 | MS \| Shopping \| All | 1513 | 19 | 1.26% | 0.62 | 11.82 | 1 | 64.8 |
| 12/01/2024 | MS \| Shopping \| All | 2147 | 27 | 1.26% | 0.67 | 18.0 | 0 | 0.0 |
| 12/02/2024 | MS \| Shopping \| All | 2375 | 30 | 1.26% | 0.65 | 19.38 | 0 | 0.0 |
| 12/03/2024 | MS \| Shopping \| All | 1682 | 21 | 1.25% | 0.66 | 13.9 | 0 | 0.0 |
| 12/04/2024 | MS \| Shopping \| All | 1479 | 18 | 1.22% | 0.6 | 10.86 | 3 | 295.38 |
| 12/05/2024 | MS \| Shopping \| All | 1233 | 17 | 1.38% | 0.61 | 10.4 | 0 | 0.0 |
| 12/06/2024 | MS \| Shopping \| All | 2021 | 25 | 1.24% | 0.57 | 14.29 | 0 | 0.0 |
| 12/07/2024 | MS \| Shopping \| All | 2411 | 33 | 1.37% | 0.65 | 21.51 | 1 | 202.5 |
| 12/08/2024 | MS \| Shopping \| All | 1896 | 26 | 1.37% | 0.54 | 14.06 | 0 | 0.0 |
| 12/09/2024 | MS \| Shopping \| All | 1207 | 17 | 1.41% | 0.6 | 10.13 | 0 | 0.0 |
| 12/10/2024 | MS \| Shopping \| All | 2222 | 23 | 1.04% | 0.62 | 14.2 | 0 | 0.0 |
| 12/11/2024 | MS \| Shopping \| All | 1419 | 18 | 1.27% | 0.55 | 9.81 | 0 | 0.0 |
| 12/12/2024 | MS \| Shopping \| All | 1829 | 22 | 1.2% | 0.57 | 12.58 | 0 | 0.0 |
| 12/13/2024 | MS \| Shopping \| All | 1789 | 22 | 1.23% | 0.62 | 13.53 | 0 | 0.0 |
| 12/14/2024 | MS \| Shopping \| All | 1751 | 25 | 1.43% | 0.59 | 14.83 | 1 | 217.08 |
| 12/15/2024 | MS \| Shopping \| All | 2137 | 26 | 1.22% | 0.57 | 14.72 | 0 | 0.0 |
| 12/16/2024 | MS \| Shopping \| All | 2071 | 24 | 1.16% | 0.61 | 14.54 | 1 | 48.6 |
| 12/17/2024 | MS \| Shopping \| All | 2126 | 23 | 1.08% | 0.64 | 14.69 | 0 | 0.0 |
| 12/18/2024 | MS \| Shopping \| All | 1724 | 18 | 1.04% | 0.58 | 10.37 | 0 | 0.0 |
| 12/19/2024 | MS \| Shopping \| All | 1592 | 20 | 1.26% | 0.58 | 11.53 | 0 | 0.0 |
| 12/20/2024 | MS \| Shopping \| All | 2155 | 27 | 1.25% | 0.59 | 15.87 | 0 | 0.0 |
| 12/21/2024 | MS \| Shopping \| All | 1421 | 17 | 1.2% | 0.61 | 10.34 | 0 | 0.0 |
| 12/22/2024 | MS \| Shopping \| All | 2210 | 29 | 1.31% | 0.61 | 17.79 | 0 | 0.0 |
| 12/23/2024 | MS \| Shopping \| All | 1314 | 18 | 1.37% | 0.65 | 11.74 | 0 | 0.0 |
| 12/24/2024 | MS \| Shopping \| All | 1614 | 20 | 1.24% | 0.61 | 12.13 | 0 | 0.0 |
| 12/25/2024 | MS \| Shopping \| All | 1304 | 17 | 1.3% | 0.59 | 10.11 | 1 | 55.8 |
| 12/26/2024 | MS \| Shopping \| All | 2011 | 26 | 1.29% | 0.66 | 17.21 | 0 | 0.0 |
| 12/27/2024 | MS \| Shopping \| All | 1812 | 23 | 1.27% | 0.65 | 15.03 | 2 | 428.4 |
| 12/28/2024 | MS \| Shopping \| All | 2209 | 28 | 1.27% | 0.53 | 14.88 | 0 | 0.0 |
| 12/29/2024 | MS \| Shopping \| All | 2022 | 24 | 1.19% | 0.63 | 15.07 | 0 | 0.0 |

… (671 more rows in the original file)

## search\_console\_daily\_by\_device.csv

[Open the file](inputs/search_console_daily_by_device.csv) · CSV table, 82 KB

| date | device | clicks | impressions | ctr | position |
|---|---|---|---|---|---|
| 2024-11-01 | DESKTOP | 323 | 28834 | 0.0112 | 36.7 |
| 2024-11-01 | MOBILE | 421 | 11223 | 0.0375 | 9.4 |
| 2024-11-01 | TABLET | 34 | 845 | 0.0402 | 9.4 |
| 2024-11-02 | DESKTOP | 298 | 31110 | 0.0096 | 37.2 |
| 2024-11-02 | MOBILE | 423 | 12054 | 0.0351 | 9.5 |
| 2024-11-02 | TABLET | 25 | 907 | 0.0276 | 9.4 |
| 2024-11-03 | DESKTOP | 323 | 30424 | 0.0106 | 35.7 |
| 2024-11-03 | MOBILE | 398 | 11801 | 0.0337 | 9.5 |
| 2024-11-03 | TABLET | 28 | 888 | 0.0315 | 9.5 |
| 2024-11-04 | DESKTOP | 366 | 34678 | 0.0106 | 36.7 |
| 2024-11-04 | MOBILE | 463 | 13536 | 0.0342 | 9.3 |
| 2024-11-04 | TABLET | 40 | 1019 | 0.0393 | 9.3 |
| 2024-11-05 | DESKTOP | 347 | 33682 | 0.0103 | 36.4 |
| 2024-11-05 | MOBILE | 435 | 13142 | 0.0331 | 9.4 |
| 2024-11-05 | TABLET | 37 | 989 | 0.0374 | 9.3 |
| 2024-11-06 | DESKTOP | 342 | 31743 | 0.0108 | 37.3 |
| 2024-11-06 | MOBILE | 420 | 12372 | 0.0339 | 9.3 |
| 2024-11-06 | TABLET | 24 | 931 | 0.0258 | 9.6 |
| 2024-11-07 | DESKTOP | 337 | 29905 | 0.0113 | 36.7 |
| 2024-11-07 | MOBILE | 395 | 11630 | 0.034 | 9.9 |
| 2024-11-07 | TABLET | 30 | 875 | 0.0343 | 9.4 |
| 2024-11-08 | DESKTOP | 258 | 27486 | 0.0094 | 36.9 |
| 2024-11-08 | MOBILE | 406 | 10667 | 0.0381 | 9.6 |
| 2024-11-08 | TABLET | 29 | 803 | 0.0361 | 9.5 |
| 2024-11-09 | DESKTOP | 303 | 29269 | 0.0104 | 37.8 |
| 2024-11-09 | MOBILE | 419 | 11354 | 0.0369 | 9.4 |
| 2024-11-09 | TABLET | 29 | 855 | 0.0339 | 9.8 |
| 2024-11-10 | DESKTOP | 349 | 31834 | 0.011 | 35.7 |
| 2024-11-10 | MOBILE | 461 | 12433 | 0.0371 | 9.6 |
| 2024-11-10 | TABLET | 38 | 936 | 0.0406 | 9.3 |
| 2024-11-11 | DESKTOP | 353 | 35730 | 0.0099 | 36.9 |
| 2024-11-11 | MOBILE | 511 | 13915 | 0.0367 | 9.5 |
| 2024-11-11 | TABLET | 42 | 1047 | 0.0401 | 9.6 |
| 2024-11-12 | DESKTOP | 364 | 36308 | 0.01 | 36.1 |
| 2024-11-12 | MOBILE | 525 | 14124 | 0.0372 | 9.6 |
| 2024-11-12 | TABLET | 36 | 1063 | 0.0339 | 9.6 |
| 2024-11-13 | DESKTOP | 404 | 36275 | 0.0111 | 37.0 |
| 2024-11-13 | MOBILE | 491 | 14088 | 0.0349 | 9.6 |
| 2024-11-13 | TABLET | 35 | 1060 | 0.033 | 9.6 |
| 2024-11-14 | DESKTOP | 359 | 31737 | 0.0113 | 36.9 |
| 2024-11-14 | MOBILE | 436 | 12364 | 0.0353 | 9.5 |
| 2024-11-14 | TABLET | 31 | 931 | 0.0333 | 9.5 |
| 2024-11-15 | DESKTOP | 333 | 29609 | 0.0112 | 36.5 |
| 2024-11-15 | MOBILE | 435 | 11482 | 0.0379 | 9.8 |
| 2024-11-15 | TABLET | 32 | 864 | 0.037 | 9.5 |
| 2024-11-16 | DESKTOP | 324 | 28933 | 0.0112 | 37.1 |
| 2024-11-16 | MOBILE | 400 | 11212 | 0.0357 | 9.5 |
| 2024-11-16 | TABLET | 29 | 844 | 0.0344 | 9.8 |
| 2024-11-17 | DESKTOP | 340 | 32206 | 0.0106 | 36.5 |
| 2024-11-17 | MOBILE | 484 | 12562 | 0.0385 | 9.3 |
| 2024-11-17 | TABLET | 38 | 946 | 0.0402 | 9.6 |
| 2024-11-18 | DESKTOP | 356 | 35012 | 0.0102 | 37.1 |
| 2024-11-18 | MOBILE | 489 | 13607 | 0.0359 | 9.6 |
| 2024-11-18 | TABLET | 36 | 1024 | 0.0352 | 9.3 |
| 2024-11-19 | DESKTOP | 351 | 33784 | 0.0104 | 36.7 |
| 2024-11-19 | MOBILE | 465 | 13086 | 0.0355 | 9.7 |
| 2024-11-19 | TABLET | 33 | 985 | 0.0335 | 9.5 |
| 2024-11-20 | DESKTOP | 323 | 31351 | 0.0103 | 37.4 |
| 2024-11-20 | MOBILE | 445 | 12196 | 0.0365 | 9.4 |

… (2,131 more rows in the original file)

## search\_console\_pages\_monthly.csv

[Open the file](inputs/search_console_pages_monthly.csv) · CSV table, 288 KB

| month | page | clicks | impressions | ctr | position |
|---|---|---|---|---|---|
| 2024-11 | https://www.hearthwickparts.com/ | 5017 | 8082 | 0.6208 | 1.4 |
| 2024-11 | https://www.hearthwickparts.com/pages/contact | 167 | 299 | 0.5585 | 1.4 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-to-replace-a-stove-door-gasket | 51 | 3513 | 0.0145 | 27.9 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/why-does-my-pellet-stove-keep-going-out | 80 | 3223 | 0.0248 | 27.5 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/pellet-stove-error-codes | 2420 | 124114 | 0.0195 | 27.8 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-to-clean-a-catalytic-combustor | 116 | 6087 | 0.0191 | 27.8 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/what-size-rope-gasket-do-i-need | 55 | 3785 | 0.0145 | 27.0 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/gas-fireplace-pilot-wont-stay-lit | 61 | 3971 | 0.0154 | 27.1 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-to-test-a-thermopile | 2259 | 137704 | 0.0164 | 26.9 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-to-test-a-thermocouple | 33 | 5803 | 0.0057 | 26.2 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/cracked-firebrick-is-it-safe | 106 | 5742 | 0.0185 | 27.7 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/stove-glass-vs-tempered-glass | 39 | 3006 | 0.013 | 28.4 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-to-clean-stove-glass | 56 | 3112 | 0.018 | 28.1 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/pellet-stove-auger-not-turning | 128 | 10458 | 0.0122 | 27.3 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/combustion-blower-noise | 197 | 8654 | 0.0228 | 27.6 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/how-often-to-sweep-a-chimney | 560 | 29729 | 0.0188 | 27.9 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/dollar-bill-test-stove-door | 505 | 51091 | 0.0099 | 26.0 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/when-to-replace-a-baffle-board | 227 | 17800 | 0.0128 | 26.3 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/reading-a-stove-data-plate | 47 | 3057 | 0.0154 | 27.6 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/convection-blower-not-working | 81 | 3879 | 0.0209 | 27.8 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/pellet-stove-igniter-test | 98 | 7027 | 0.0139 | 27.1 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/creosote-stages | 266 | 10346 | 0.0257 | 29.5 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/gas-valve-troubleshooting | 45 | 3920 | 0.0115 | 26.6 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/storing-pellets-over-summer | 112 | 6586 | 0.017 | 27.3 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/end-of-season-stove-shutdown | 77 | 6084 | 0.0127 | 27.1 |
| 2024-11 | https://www.hearthwickparts.com/blogs/guides/first-fire-of-the-season-checklist | 386 | 19089 | 0.0202 | 28.3 |
| 2024-11 | https://www.hearthwickparts.com/collections/door-gaskets | 76 | 4138 | 0.0184 | 31.1 |
| 2024-11 | https://www.hearthwickparts.com/collections/stove-glass | 420 | 23538 | 0.0178 | 30.9 |
| 2024-11 | https://www.hearthwickparts.com/collections/firebrick | 1484 | 118807 | 0.0125 | 28.7 |
| 2024-11 | https://www.hearthwickparts.com/collections/blowers-and-fans | 107 | 9972 | 0.0107 | 28.5 |
| 2024-11 | https://www.hearthwickparts.com/collections/pellet-stove-parts | 175 | 23327 | 0.0075 | 28.5 |
| 2024-11 | https://www.hearthwickparts.com/collections/gas-fireplace-parts | 52 | 4484 | 0.0116 | 29.8 |
| 2024-11 | https://www.hearthwickparts.com/collections/igniters | 208 | 25868 | 0.008 | 28.6 |
| 2024-11 | https://www.hearthwickparts.com/collections/catalytic-combustors | 95 | 3904 | 0.0243 | 32.3 |
| 2024-11 | https://www.hearthwickparts.com/collections/thermocouples-and-thermopiles | 1043 | 62593 | 0.0167 | 30.9 |
| 2024-11 | https://www.hearthwickparts.com/collections/norvik-parts | 528 | 33498 | 0.0158 | 31.4 |
| 2024-11 | https://www.hearthwickparts.com/collections/alderbrook-parts | 166 | 13162 | 0.0126 | 29.6 |
| 2024-11 | https://www.hearthwickparts.com/collections/harrow-ridge-parts | 134 | 9321 | 0.0144 | 30.8 |
| 2024-11 | https://www.hearthwickparts.com/collections/kestrel-parts | 95 | 8646 | 0.011 | 29.3 |
| 2024-11 | https://www.hearthwickparts.com/products/kestrel-p43-door-gasket-kit | 41 | 2052 | 0.02 | 32.0 |
| 2024-11 | https://www.hearthwickparts.com/products/alderbrook-ab35-auger-motor | 16 | 1872 | 0.0085 | 28.4 |
| 2024-11 | https://www.hearthwickparts.com/products/alderbrook-ab20-grate | 164 | 14043 | 0.0117 | 30.2 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-control-board | 21 | 2007 | 0.0105 | 30.0 |
| 2024-11 | https://www.hearthwickparts.com/products/alderbrook-ab20-exhaust-gasket | 79 | 5427 | 0.0146 | 30.6 |
| 2024-11 | https://www.hearthwickparts.com/products/kestrel-p61-auger-motor | 24 | 2052 | 0.0117 | 28.7 |
| 2024-11 | https://www.hearthwickparts.com/products/alderbrook-ab20-firebrick-set-6 | 18 | 1611 | 0.0112 | 29.4 |
| 2024-11 | https://www.hearthwickparts.com/products/alderbrook-ab20-ceramic-glass | 107 | 8209 | 0.013 | 30.4 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-remote-receiver | 16 | 2537 | 0.0063 | 29.4 |
| 2024-11 | https://www.hearthwickparts.com/products/norvik-620-ash-pan | 24 | 1680 | 0.0143 | 30.9 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-vacuum-switch | 20 | 1320 | 0.0152 | 29.1 |
| 2024-11 | https://www.hearthwickparts.com/products/kestrel-p61-flue-collar | 251 | 12568 | 0.02 | 32.7 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-door-handle | 82 | 7826 | 0.0105 | 29.8 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr9-baffle-board | 27 | 2769 | 0.0098 | 29.5 |
| 2024-11 | https://www.hearthwickparts.com/products/norvik-620-baffle-board | 19 | 2178 | 0.0087 | 29.0 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr9-door-handle | 330 | 27785 | 0.0119 | 29.4 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-ash-pan | 122 | 8309 | 0.0147 | 31.6 |
| 2024-11 | https://www.hearthwickparts.com/products/norvik-400-baffle-board | 57 | 4219 | 0.0135 | 29.5 |
| 2024-11 | https://www.hearthwickparts.com/products/kestrel-p61-thermopile | 29 | 3003 | 0.0097 | 30.1 |
| 2024-11 | https://www.hearthwickparts.com/products/harrow-ridge-hr7-door-gasket-kit | 31 | 2958 | 0.0105 | 29.1 |

… (3,013 more rows in the original file)

## search\_console\_queries\_weekly.csv

[Open the file](inputs/search_console_queries_weekly.csv) · CSV table, 829 KB

| week\_starting | query | clicks | impressions | ctr | position |
|---|---|---|---|---|---|
| 2024-10-28 | hearthwick | 156 | 270 | 0.5778 | 1.4 |
| 2024-10-28 | hearthwick stove parts | 105 | 168 | 0.625 | 1.3 |
| 2024-10-28 | hearthwick parts | 60 | 105 | 0.5714 | 1.3 |
| 2024-10-28 | hearth wick stove parts | 35 | 59 | 0.5932 | 1.4 |
| 2024-10-28 | hearthwick.com | 22 | 36 | 0.6111 | 1.5 |
| 2024-10-28 | hearthwickparts.com | 26 | 39 | 0.6667 | 1.4 |
| 2024-10-28 | hearthwick coupon | 10 | 30 | 0.3333 | 1.4 |
| 2024-10-28 | hearthwick phone number | 18 | 18 | 1.0 | 1.4 |
| 2024-10-28 | hearthwick hickory nc | 7 | 14 | 0.5 | 1.4 |
| 2024-10-28 | herthwick | 11 | 13 | 0.8462 | 1.4 |
| 2024-10-28 | hearthwick reviews | 4 | 4 | 1.0 | 1.4 |
| 2024-10-28 | hearthwick gasket | 5 | 8 | 0.625 | 1.4 |
| 2024-10-28 | how to replace a stove door gasket | 0 | 94 | 0.0 | 27.1 |
| 2024-10-28 | why does my pellet stove keep going out | 2 | 94 | 0.0213 | 27.6 |
| 2024-10-28 | pellet stove error codes | 11 | 511 | 0.0215 | 27.0 |
| 2024-10-28 | how to clean a catalytic combustor | 4 | 414 | 0.0097 | 28.6 |
| 2024-10-28 | what size rope gasket do i need | 3 | 177 | 0.0169 | 26.3 |
| 2024-10-28 | gas fireplace pilot wont stay lit | 2 | 108 | 0.0185 | 26.8 |
| 2024-10-28 | how to test a thermopile | 24 | 1525 | 0.0157 | 26.3 |
| 2024-10-28 | how to test a thermocouple | 4 | 203 | 0.0197 | 26.5 |
| 2024-10-28 | cracked firebrick is it safe | 23 | 1442 | 0.016 | 27.3 |
| 2024-10-28 | stove glass vs tempered glass | 2 | 335 | 0.006 | 26.9 |
| 2024-10-28 | how to clean stove glass | 0 | 121 | 0.0 | 26.4 |
| 2024-10-28 | pellet stove auger not turning | 2 | 147 | 0.0136 | 27.7 |
| 2024-10-28 | combustion blower noise | 3 | 145 | 0.0207 | 25.9 |
| 2024-10-28 | how often to sweep a chimney | 25 | 1225 | 0.0204 | 27.7 |
| 2024-10-28 | dollar bill test stove door | 5 | 199 | 0.0251 | 24.9 |
| 2024-10-28 | when to replace a baffle board | 1 | 139 | 0.0072 | 27.8 |
| 2024-10-28 | reading a stove data plate | 3 | 89 | 0.0337 | 27.4 |
| 2024-10-28 | convection blower not working | 16 | 1107 | 0.0145 | 26.9 |
| 2024-10-28 | pellet stove igniter test | 2 | 187 | 0.0107 | 26.3 |
| 2024-10-28 | creosote stages | 4 | 152 | 0.0263 | 25.9 |
| 2024-10-28 | gas valve troubleshooting | 4 | 161 | 0.0248 | 27.7 |
| 2024-10-28 | storing pellets over summer | 5 | 317 | 0.0158 | 27.1 |
| 2024-10-28 | end of season stove shutdown | 75 | 4312 | 0.0174 | 26.7 |
| 2024-10-28 | first fire of the season checklist | 11 | 697 | 0.0158 | 28.3 |
| 2024-10-28 | pellet stove keeps going out | 1 | 46 | 0.0217 | 28.8 |
| 2024-10-28 | pellet stove wont light | 2 | 218 | 0.0092 | 26.2 |
| 2024-10-28 | e1 code pellet stove | 2 | 68 | 0.0294 | 26.5 |
| 2024-10-28 | e3 code pellet stove | 8 | 641 | 0.0125 | 28.4 |
| 2024-10-28 | rope gasket size chart | 1 | 190 | 0.0053 | 27.2 |
| 2024-10-28 | wood stove gasket cement how long to dry | 7 | 383 | 0.0183 | 26.9 |
| 2024-10-28 | catalytic combustor cleaning vinegar | 3 | 73 | 0.0411 | 27.2 |
| 2024-10-28 | thermopile voltage | 9 | 666 | 0.0135 | 26.4 |
| 2024-10-28 | thermocouple vs thermopile | 2 | 97 | 0.0206 | 28.4 |
| 2024-10-28 | pilot light goes out gas fireplace | 4 | 90 | 0.0444 | 29.2 |
| 2024-10-28 | can you burn with cracked firebrick | 13 | 223 | 0.0583 | 27.4 |
| 2024-10-28 | stove glass turning black | 0 | 88 | 0.0 | 26.9 |
| 2024-10-28 | auger motor not turning | 2 | 76 | 0.0263 | 27.9 |
| 2024-10-28 | loud pellet stove fan | 12 | 663 | 0.0181 | 28.4 |
| 2024-10-28 | chimney sweep how often | 5 | 300 | 0.0167 | 26.5 |
| 2024-10-28 | creosote stage 3 | 5 | 105 | 0.0476 | 26.7 |
| 2024-10-28 | how to store wood pellets | 9 | 612 | 0.0147 | 28.7 |
| 2024-10-28 | first fire of the season | 4 | 294 | 0.0136 | 26.9 |
| 2024-10-28 | dollar bill test wood stove | 2 | 91 | 0.022 | 27.6 |
| 2024-10-28 | baffle board replacement wood stove | 1 | 159 | 0.0063 | 26.3 |
| 2024-10-28 | pellet stove ignitor not glowing | 3 | 122 | 0.0246 | 27.3 |
| 2024-10-28 | how to shut down a pellet stove for summer | 18 | 1404 | 0.0128 | 26.9 |
| 2024-10-28 | norvik 400 door gasket | 6 | 449 | 0.0134 | 29.3 |

… (15,691 more rows in the original file)

## seller\_traffic\_summary.pdf

[Open the file](inputs/seller_traffic_summary.pdf) · PDF, 157 KB

```
--- page 1 of 4 ---
Hearthwick Stove Parts - confidential
Page 1
Hearthwick Stove Parts
Traffic and Marketing Summary for Prospective Buyers
Prepared by Arthur Bowman, owner, with Sergio Hanson. November 6, 2026. Presented by Russell Patterson, Uwharrie
Business Brokers. File UBB-2026-0417.
Hearthwick has sold replacement parts for wood, pellet and gas stoves since 2013. We stock about 160
fast-moving parts in Hickory and ship same day. Customers find us when something has broken and
the house is cold, which makes ours a search business through and through. The last twelve months
were our best yet online.
12 mo to Oct 2025
12 mo to Oct 2026
Change
Sales, all channels
$1,116,690
$1,155,171
+3%
Website visits
374,216
464,044
+24%
Conversion rate (1)
1.83%
2.15%
+18%
Pages per visit
3.00
3.45
+15%
Engagement rate
57%
82%
+44%
Online store sales from Google (2)
62%
63%
+2 pts
Average position in Google (3)
26.7
11.1
better
Google click-through rate (3)
1.88%
2.68%
+42%
Google Ads return (4)
3.9x
4.9x
+25%
Google Ads cost per sale (4)
$31.65
$26.42
-17%
(1) Online store orders divided by Google Analytics visits. We took out visits from China and Singapore here, since nobody there
is buying stove gaskets. (2) Orders whose referrer was Google. (3) Google Search Console, whole property. (4) As shown in
Google Ads.

--- page 2 of 4 ---
Hearthwick Stove Parts - confidential
Page 2
More people are coming, and they are staying
Visits reached 464,044, up 24%, with the strongest finish to a year we have seen. August through
October was about double the year before.
The new theme went live in April. Pages per visit jumped straight away and the engagement rate rose
from 57% to 82%. Shoppers are looking at more parts on every visit.

--- page 3 of 4 ---
Hearthwick Stove Parts - confidential
Page 3
Sales and conversion
Sales were $1,155,171 before refunds, up 3%. Winter is the peak: November through January brings in
more than a third of the year. Conversion rose from 1.83% to 2.15%, which we put down to the new
theme and to Shop Pay and PayPal at checkout.

--- page 4 of 4 ---
Hearthwick Stove Parts - confidential
Page 4
Google: the engine of the business
Our average position improved from 26.7 to 11.1 and the share of searchers who click us went from
1.88% to 2.68%. That is the payoff from years of work on guides and part pages. Google brings in 63%
of online store sales.
Google Ads brings back $4.93 for every dollar, and each sale costs us $26.42. We have never hit a
ceiling. A buyer with capital could double the budget on day one and sales should follow.
Figures are drawn from the systems named above and have not been audited.
```

## site\_notebook\_sergio.txt

[Open the file](inputs/site_notebook_sergio.txt) · text, 3 KB

```
HEARTHWICK - SITE NOTEBOOK
Sergio Hanson. Newest at the bottom. Started this file fresh Nov 2024, older one is on the dead laptop.

11/04/24  Winter banner up. Free ship over $149 unchanged.
11/19/24  Fixed broken image on Norvik 620 door gasket page.
12/03/24  Test order for new tax rates (Burke + Catawba Co). OK.
12/16/24  Holiday cutoff notice in header. Remove 12/26.
01/08/25  Added 11 Kestrel P61 parts from supplier sheet.
01/22/25  Klaviyo: winback flow on, 180 days.
02/11/25  Rewrote 4 guides (thermopile, thermocouple, pilot light, gas valve). Same URLs.
03/19/25  Shipping table updated for FedEx increase. Test order fine.
04/02/25  Season-end email went out twice, sorry Arthur.
05/14/25  Compressed product images, home page about 1.1s faster on phone.
06/05/25  Alderbrook changed part numbers on AB35 gaskets, redirects done (9).
07/21/25  Arthur asked for "parts finder" page. Live, basic.
08/12/25  Reworded all product titles to Make + Model + Part. Feed picked it up.
09/02/25  Ads: new Brand campaign. Another parts shop was showing up on our name, Arthur saw it. Manual CPC, exact + phrase. Test order.
09/24/25  Reviews app renewed.
10/14/25  Ads: brand exclusion list on PMax so it leaves our name to the Brand campaign.
10/30/25  Season opener email. 41% opens.
11/12/25  Replaced 2 dead supplier PDFs on Harrow Ridge pages.
12/01/25  Cyber Monday 10% code SOOT10.
12/18/25  Holiday cutoff notice again.
01/14/26  Out of stock on Norvik 400 igniter, back ~1/29. Waitlist on.
02/05/26  Guide: first-fire checklist refreshed with new photos.
02/17/26  Installed the Google & YouTube app on the store. It takes over free listings and the PMax product feed from the old feed app (cancelled, saves $39/mo). Ran through the setup wizard, accepted what it suggested, linked Ads + Analytics + Merchant Center. Did not touch Tag Manager. 2 test orders, both came through.
02/26/26  Merchant Center: 3 items disapproved, missing GTIN. Fixed.
03/18/26  Arthur asked why Ads is spending more. Sales value in Ads is up more than spend so left it alone. Targets unchanged.
04/14/26  New theme live 6:10am. Search, filters, product pages all rebuilt. Pasted the Analytics ID into the theme's settings box as their guide says. Checkout buttons for Shop Pay and PayPal now on the cart page too. Test orders x3 over two days.
04/16/26  Fixed sticky header covering the menu on iPhone.
05/07/26  Took the old pop-up off mobile.
05/20/26  Summer slow. Pruned 60 old redirects.
06/09/26  Cookie banner live for US, Canada, UK, EU visitors - Arthur's insurance renewal asked for it. Analytics waits until they press Accept. Ads tags load either way in the limited mode so Ads can model what it misses. Looks tidy. Test order.
06/23/26  Banner moved from center to bottom bar, less in the way.
07/15/26  Updated privacy page wording from insurer.
08/06/26  Added Kestrel P43 convection blower (2 versions, check serial).
08/27/26  Arthur happy with traffic this month!
09/10/26  Pre-season stock check with Matthew in the warehouse. 14 SKUs low.
09/29/26  Guides: added author box and date reviewed to all 24.
10/08/26  Season opener email, split in 2 sends.
10/22/26  Pulled logins together for the broker.
11/04/26  Ran all the exports for the data room. Nothing edited.
```

## store\_orders\_export.xlsx

[Open the file](inputs/store_orders_export.xlsx) · Excel workbook, 1.5 MB

**Sheet: Orders**

| Order | Created at | Sales channel | Financial status | Cancelled at | Customer ID | Customer type | Items | Gross sales | Discounts | Shipping | Taxes | Total | Refunded (goods) | Payment method | Visit: Referrer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HW-31207 | 2024-11-01 00:45 | web | paid |   | 7352027491 | First-time | 1 | 79.2 | 0 | 9.95 | 5.35 | 94.5 | 0 | PayPal | https://www.google.com/ |
| HW-31208 | 2024-11-01 07:14 | web | paid |   | 7327649823 | Returning | 1 | 71.1 | 7.11 | 9.95 | 4.32 | 78.26 | 0 | Card |   |
| HW-31209 | 2024-11-01 07:59 | web | paid |   | 7352039246 | First-time | 1 | 34.2 | 3.42 | 9.95 | 0 | 40.73 | 0 | Card |   |
| HW-31210 | 2024-11-01 08:21 | web | paid |   | 7312412493 | Returning | 2 | 232.2 | 0 | 0 | 16.25 | 248.45 | 0 | Card |   |
| HW-31211 | 2024-11-01 08:30 | web | paid |   | 7352019726 | First-time | 2 | 293.4 | 0 | 0 | 0 | 293.4 | 0 | PayPal | https://www.google.com/ |
| HW-31212 | 2024-11-01 09:13 | web | paid |   | 7352003371 | First-time | 1 | 241.2 | 0 | 0 | 14.47 | 255.67 | 0 | Card | https://www.google.com/ |
| HW-31213 | 2024-11-01 09:39 | web | paid |   | 7352030218 | First-time | 1 | 116.1 | 0 | 9.95 | 7.84 | 133.89 | 0 | PayPal | https://www.google.com/ |
| HW-31214 | 2024-11-01 10:07 | amazon | paid |   | 7352044151 | First-time | 1 | 45.2 | 0 | 0 | 0 | 45.2 | 0 | Amazon |   |
| HW-31215 | 2024-11-01 11:04 | web | paid |   | 7352010399 | First-time | 2 | 293.4 | 0 | 0 | 13.94 | 307.34 | 0 | Card | https://www.google.com/ |
| HW-31216 | 2024-11-01 12:18 | web | paid |   | 7352038345 | First-time | 1 | 86.4 | 0 | 9.95 | 6.05 | 102.4 | 0 | Card |   |
| HW-31217 | 2024-11-01 13:12 | web | paid |   | 7334265517 | Returning | 2 | 67.5 | 0 | 9.95 | 4.56 | 82.01 | 0 | Card | https://www.hearth-talk-forum.com/ |
| HW-31218 | 2024-11-01 13:33 | web | paid |   | 7352036419 | First-time | 1 | 52.2 | 0 | 9.95 | 2.48 | 64.63 | 0 | PayPal |   |
| HW-31219 | 2024-11-01 14:01 | web | paid |   | 7352028024 | First-time | 1 | 34.2 | 0 | 9.95 | 2.39 | 46.54 | 0 | Card | https://www.google.com/ |
| HW-31220 | 2024-11-01 14:03 | web | paid |   | 7352001055 | First-time | 1 | 86.4 | 0 | 9.95 | 5.83 | 102.18 | 0 | Shop Pay | https://www.google.com/ |
| HW-31221 | 2024-11-01 14:14 | web | paid |   | 7352023262 | First-time | 2 | 424.8 | 0 | 0 | 29.74 | 454.54 | 0 | PayPal | https://www.google.com/ |
| HW-31222 | 2024-11-01 14:37 | web | refunded |   | 7352013975 | First-time | 3 | 250.2 | 0 | 0 | 16.89 | 267.09 | 250.2 | Card | https://www.google.com/ |
| HW-31223 | 2024-11-01 15:06 | ebay | paid |   | 7352046602 | First-time | 1 | 69.12 | 0 | 0 | 0 | 69.12 | 0 | eBay |   |
| HW-31224 | 2024-11-01 15:13 | web | paid |   | 7352007711 | First-time | 2 | 129.6 | 0 | 9.95 | 7.78 | 147.33 | 0 | Shop Pay | https://www.google.com/ |
| HW-31225 | 2024-11-01 16:02 | web | paid |   | 7317187220 | Returning | 1 | 36.9 | 0 | 9.95 | 2.95 | 49.8 | 0 | Shop Pay | https://www.google.com/ |
| HW-31226 | 2024-11-01 16:14 | web | paid |   | 7352042347 | First-time | 1 | 163.8 | 0 | 0 | 11.47 | 175.27 | 0 | Card | https://www.hearth-talk-forum.com/ |
| HW-31227 | 2024-11-01 16:35 | web | paid |   | 7301270697 | Returning | 1 | 86.4 | 0 | 9.95 | 6.91 | 103.26 | 0 | Card | https://www.google.com/ |
| HW-31228 | 2024-11-01 17:27 | shopify\_draft\_order | paid |   | 7352049696 | First-time | 3 | 338.4 | 0 | 0 | 27.07 | 365.47 | 0 | Card |   |
| HW-31229 | 2024-11-01 18:17 | amazon | paid |   | 7352043174 | First-time | 1 | 31.81 | 0 | 0 | 0 | 31.81 | 0 | Amazon |   |
| HW-31230 | 2024-11-01 19:30 | web | paid |   | 7335758994 | Returning | 2 | 117 | 11.7 | 9.95 | 6.32 | 121.57 | 0 | Card |   |
| HW-31231 | 2024-11-01 19:43 | web | paid |   | 7331936313 | Returning | 1 | 64.8 | 6.48 | 9.95 | 3.5 | 71.77 | 0 | Card |   |
| HW-31232 | 2024-11-01 20:05 | web | paid |   | 7302184245 | Returning | 3 | 192.6 | 0 | 0 | 13.48 | 206.08 | 0 | PayPal | https://www.google.com/ |
| HW-31233 | 2024-11-01 20:08 | web | paid |   | 7352025437 | First-time | 1 | 241.2 | 24.12 | 0 | 14.65 | 231.73 | 0 | Card | https://www.youtube.com/ |
| HW-31234 | 2024-11-01 20:11 | web | paid |   | 7352005239 | First-time | 1 | 64.8 | 0 | 9.95 | 3.89 | 78.64 | 0 | Card | https://www.google.com/ |
| HW-31235 | 2024-11-01 20:33 | web | paid |   | 7306678888 | Returning | 2 | 249.3 | 0 | 0 | 0 | 249.3 | 0 | Card | https://www.google.com/ |
| HW-31236 | 2024-11-01 21:17 | web | paid |   | 7326212125 | Returning | 1 | 192.6 | 0 | 0 | 11.56 | 204.16 | 0 | PayPal | https://www.google.com/ |
| HW-31237 | 2024-11-01 21:36 | web | partially\_refunded |   | 7352033228 | First-time | 1 | 48.6 | 0 | 9.95 | 3.28 | 61.83 | 24.55 | Card | https://www.google.com/ |
| HW-31238 | 2024-11-01 23:14 | web | paid |   | 7352017265 | First-time | 2 | 66.6 | 0 | 9.95 | 4.66 | 81.21 | 0 | Card | https://www.google.com/ |
| HW-31239 | 2024-11-02 02:23 | web | paid |   | 7352084137 | First-time | 1 | 79.2 | 0 | 9.95 | 5.35 | 94.5 | 0 | Card | https://www.norvikstoves.com/ |
| HW-31240 | 2024-11-02 02:26 | web | paid |   | 7330772911 | Returning | 2 | 243 | 0 | 0 | 19.44 | 262.44 | 0 | Card | android-app://com.google.android.googlequicksearchbox/ |
| HW-31241 | 2024-11-02 07:33 | web | paid |   | 7352056803 | First-time | 1 | 48.6 | 4.86 | 9.95 | 2.62 | 56.31 | 0 | Card | https://www.google.com/ |
| HW-31242 | 2024-11-02 07:39 | web | paid |   | 7316649864 | Returning | 2 | 150.3 | 0 | 0 | 10.52 | 160.82 | 0 | Shop Pay | https://www.google.com/ |
| HW-31243 | 2024-11-02 08:50 | web | paid |   | 7315901526 | Returning | 1 | 100.8 | 0 | 9.95 | 7.06 | 117.81 | 0 | Shop Pay | https://www.google.com/ |
| HW-31244 | 2024-11-02 09:02 | web | paid |   | 7352075133 | First-time | 1 | 241.2 | 0 | 0 | 16.28 | 257.48 | 0 | Shop Pay | https://www.google.com/ |
| HW-31245 | 2024-11-02 09:13 | web | paid |   | 7352060152 | First-time | 1 | 48.6 | 0 | 9.95 | 3.28 | 61.83 | 0 | Card | https://www.bing.com/ |
| HW-31246 | 2024-11-02 09:20 | web | paid |   | 7352054679 | First-time | 1 | 116.1 | 0 | 9.95 | 6.97 | 133.02 | 0 | Card | https://www.google.com/ |
| HW-31247 | 2024-11-02 09:48 | web | paid |   | 7352078989 | First-time | 1 | 16.2 | 1.62 | 9.95 | 1.17 | 25.7 | 0 | PayPal | https://www.google.com/ |
| HW-31248 | 2024-11-02 09:48 | web | paid |   | 7352050639 | First-time | 1 | 30.6 | 0 | 9.95 | 1.45 | 42 | 0 | Card | https://www.google.com/ |
| HW-31249 | 2024-11-02 10:01 | ebay | paid |   | 7352099770 | First-time | 2 | 81.36 | 0 | 0 | 0 | 81.36 | 0 | eBay |   |
| HW-31250 | 2024-11-02 10:48 | web | paid |   | 7352069973 | First-time | 1 | 48.6 | 4.86 | 9.95 | 2.62 | 56.31 | 0 | Card | https://www.bing.com/ |
| HW-31251 | 2024-11-02 11:06 | web | paid |   | 7352082239 | First-time | 2 | 357.3 | 0 | 0 | 25.01 | 382.31 | 0 | Shop Pay | https://www.norvikstoves.com/ |
| HW-31252 | 2024-11-02 11:40 | web | paid |   | 7334830022 | Returning | 1 | 151.2 | 0 | 0 | 9.07 | 160.27 | 0 | Shop Pay | https://www.google.com/ |
| HW-31253 | 2024-11-02 12:46 | web | paid |   | 7312465654 | Returning | 1 | 71.1 | 0 | 9.95 | 4.27 | 85.32 | 0 | Card |   |
| HW-31254 | 2024-11-02 12:52 | web | paid |   | 7352073825 | First-time | 1 | 52.2 | 0 | 9.95 | 4.18 | 66.33 | 0 | Card | https://www.google.com/ |
| HW-31255 | 2024-11-02 15:24 | web | paid |   | 7352066963 | First-time | 1 | 30.6 | 0 | 9.95 | 2.45 | 43 | 0 | PayPal | https://www.google.com/ |
| HW-31256 | 2024-11-02 15:58 | web | paid |   | 7352052136 | First-time | 2 | 135.9 | 0 | 9.95 | 8.15 | 154 | 0 | Shop Pay | https://www.google.com/ |
| HW-31257 | 2024-11-02 17:35 | ebay | paid |   | 7352096009 | First-time | 2 | 97.2 | 0 | 0 | 0 | 97.2 | 0 | eBay |   |
| HW-31258 | 2024-11-02 17:39 | web | refunded |   | 7352063479 | First-time | 2 | 87.3 | 0 | 9.95 | 5.89 | 103.14 | 87.3 | PayPal | https://www.google.com/ |
| HW-31259 | 2024-11-02 18:45 | web | paid |   | 7324328694 | Returning | 1 | 163.8 | 16.38 | 9.95 | 8.85 | 166.22 | 0 | Card |   |
| HW-31260 | 2024-11-02 19:02 | web | paid |   | 7313132663 | Returning | 1 | 79.2 | 0 | 9.95 | 4.75 | 93.9 | 0 | Card | https://www.google.com/ |
| HW-31261 | 2024-11-02 19:55 | web | paid |   | 7333874193 | Returning | 1 | 26.1 | 0 | 9.95 | 1.57 | 37.62 | 0 | Card | https://www.pinterest.com/ |
| HW-31262 | 2024-11-02 20:20 | web | paid |   | 7352087568 | First-time | 1 | 86.4 | 0 | 9.95 | 5.18 | 101.53 | 0 | Card | https://www.youtube.com/ |
| HW-31263 | 2024-11-02 20:23 | amazon | paid |   | 7352094964 | First-time | 2 | 90.4 | 0 | 0 | 0 | 90.4 | 0 | Amazon |   |
| HW-31264 | 2024-11-02 20:39 | amazon | paid |   | 7352091345 | First-time | 1 | 93.74 | 0 | 0 | 0 | 93.74 | 0 | Amazon |   |
| HW-31265 | 2024-11-02 20:49 | web | paid |   | 7308320173 | Returning | 1 | 100.8 | 0 | 9.95 | 6.8 | 117.55 | 0 | Shop Pay |   |

… (17,731 more rows and more columns in the original file)
