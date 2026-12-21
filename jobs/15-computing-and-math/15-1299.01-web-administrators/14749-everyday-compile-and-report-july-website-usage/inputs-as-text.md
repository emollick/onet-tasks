# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Email\_Promo\_Calendar\_Jun-Jul\_2026.xlsx

[Open the file](inputs/Email_Promo_Calendar_Jun-Jul_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Emails**

| Sent | Time (PT) | Subject line | List | Delivered | Button goes to | utm\_campaign | Notes |
|---|---|---|---|---|---|---|---|
| 2026-06-09 | 9:00 AM | Summer classes: grab a seat | Contractor accounts | 3851 | /training/ and class pages | classes-2026-06 |   |
| 2026-06-16 | 8:00 AM | Pallet pricing through June 30 | Contractor accounts | 3846 | /promotions/pallet-pricing/ | pallet-pricing-june |   |
| 2026-07-08 | 9:00 AM | August classes are open | Contractor accounts | 3870 | /training/ and class pages | classes-2026-07 | Wanda wrote this one |
| 2026-07-14 | 7:30 AM | The 2026 drip catalog is here | Contractor accounts | 3866 | /promotions/drip-catalog-2026/ | drip-catalog-2026-launch | Big button has the campaign name in capitals (Drip-Catalog-2026-Launch), my typo. Same email. |
| 2026-07-20 | 8:00 AM | Temecula has moved | Temecula-area accounts | 412 | /branches/temecula/ | temecula-move |   |
| 2026-07-23 | 4:00 PM | Planning a drip conversion? Start here | Homeowner and walk-in list | 5216 | /promotions/drip-catalog-2026/ | drip-catalog-2026-reminder | First time we have mailed this list since April |

**Sheet: Other dates**

| Date | What | Where | Notes |
|---|---|---|---|
| 2026-06-19 | Juneteenth, counters open regular hours | All branches |   |
| 2026-07-03 | Closed Friday and Saturday for the Fourth | All branches | Back open Monday 7/6 |
| 2026-07-14 | Drip catalog page live, 7:00 AM | /promotions/drip-catalog-2026/ | PDF is /docs/catalogs/drip-catalog-2026.pdf. People who want paper use the print-copy form; they land on print-copy/thanks/ when it goes through. |
| 2026-07-14 | Counter cards with QR code | All branches, by the register | utm\_medium=qr, utm\_campaign=drip-catalog-2026-counter. First time we have used QR. |
| 2026-07-14 | Drip catalog banner on home page | / | Up through August |
| 2026-07-17 | Backflow refresher full | /training/backflow-tester-refresher/ | Filled about 11:00 AM. Sign-up form says "class full" from then on, page stays up. |
| 2026-07-20 | Temecula opens at the new yard | /branches/temecula/ | New address and map went on the page at 6:00 AM |

**Sheet: August classes**

| Class | Page / code | Date | Branch | Seats | Notes |
|---|---|---|---|---|---|
| Smart Controllers Hands-On | smart-controllers | 2026-08-06 | Riverside | 30 |   |
| Drip Design Basics | drip-design-basics | 2026-08-12 | Corona | 24 |   |
| Backflow Tester Refresher | backflow-tester-refresher | 2026-08-14 | Riverside | 24 | Full 7/17. Seats include phone and counter sign-ups. |
| Hydraulics and Pipe Sizing | hydraulics-and-pipe-sizing | 2026-08-20 | San Bernardino | 24 |   |
| Valve Troubleshooting | valve-troubleshooting | 2026-08-27 | Riverside | 30 |   |

## How\_We\_Count\_Web\_Traffic.docx

[Open the file](inputs/How_We_Count_Web_Traffic.docx) · Word document, 38 KB

Gage Canal Irrigation Supply, IT. First written by Terrence Johnston, January 2025. Last revised by Omar Oliver, July 14, 2026 (added Counter QR as a source).

We took the third-party analytics tag off www in January 2025 on legal's advice, so every number we report comes from the web server's own access log. These are the rules that keep one month comparable with the next.

#### The log

nginx, combined format, www.gagecanalsupply.com only. Ordering runs on orders.gagecanalsupply.com and images, CSS and scripts come from static.gagecanalsupply.com; neither is in this log. The log rotates early every Sunday (UTC) and the file name carries the rotation date, so a month is spread over five or six files. The server stamps lines in UTC. We report in Pacific time, so a month runs from midnight to midnight in Riverside.

#### What we take out, in this order

1.  **Other months:** anything outside the month, Pacific time. Do this before building visits.

2.  **Our own offices:** every line from the addresses in the table below. Counter kiosks sit on the same lines. Guest Wi-Fi is on a separate line and stays in.

3.  **Declared robots:** every line where the browser string is blank ("-") or contains any of: bot, crawl, spider, slurp, externalagent, externalhit, chatgpt-user, python-requests, go-http-client, curl, wget, headless. Ignore upper and lower case. The uptime monitor goes out here too.

4.  **Undeclared robots:** any visitor with more than 300 page views in one day. Nobody shops like that. Drop everything that visitor did in the month, not only the busy day.

"Automated log lines dropped" on the Trend tab is all lines removed in steps 3 and 4, whatever the status code.

| Office                                  | Address          |
|-----------------------------------------|------------------|
| Riverside head office and branch        | 198.51.100.32/27 |
| Corona                                  | 203.0.113.10     |
| Fontana                                 | 203.0.113.18     |
| Hemet                                   | 203.0.113.26     |
| Moreno Valley                           | 203.0.113.34     |
| Palm Desert                             | 203.0.113.42     |
| San Bernardino                          | 203.0.113.50     |
| Temecula (kept its address in the move) | 203.0.113.58     |
| Yucaipa                                 | 203.0.113.66     |

#### What we count

- **Page view:** a GET with status 200 or 304 for a path that ends in / (or in index.html), except anything under /api/. Redirects, errors and form posts are not page views. Before grouping, drop the query string, make the path lower case and treat /index.html as /.

- **PDF download:** a GET for a .pdf under /docs/ with status 200, 206 or 304, counted once per file per visit. Browsers fetch a big PDF in pieces, so one reader can leave several 206 lines.

- **Visitor:** one IP address plus one browser string.

- **Visit:** page views and PDF requests from one visitor with no gap over 30 minutes. A longer gap starts a new visit. People do land straight on a PDF from a search, and that is a visit.

- **Mobile visit:** a visit whose browser string contains "Mobi".

- **Site search:** page views of /search/, grouped by the q= term. Lower case, plus signs and %20 read as spaces, ends trimmed.

- **Class sign-ups:** /training/register/?class=CODE is the form. /training/register/thank-you/?class=CODE shows only when a sign-up goes through. Count visits, not views, since people reload.

#### Where a visit came from

Look at the first counted request of the visit (page view or PDF) and take the first line that fits. Read utm values in lower case.

| Source        | Test on the first request                                                                                                                |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Email         | utm_medium=email                                                                                                                         |
| Counter QR    | utm_medium=qr                                                                                                                            |
| Direct        | No referrer, or any gagecanalsupply.com address (people coming back from orders. count here)                                             |
| AI assistants | chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai                                                          |
| Search        | google.com, bing.com, duckduckgo.com, search.yahoo.com, ecosia.org, and the Android Google app (com.google.android.googlequicksearchbox) |
| Social        | facebook.com, instagram.com, linkedin.com, nextdoor.com, youtube.com                                                                     |
| Other sites   | Everything else                                                                                                                          |

A visit belongs to an email if its first request carries that email's utm_campaign.

#### Sections

| Section     | Path starts with                      |
|-------------|---------------------------------------|
| Home        | / only                                |
| Products    | /products/                            |
| Branches    | /branches/                            |
| Resources   | /resources/                           |
| Training    | /training/                            |
| Promotions  | /promotions/                          |
| Account     | /account/                             |
| Site search | /search/                              |
| Company     | /about/, /contact/, /careers/, /news/ |

#### Reading the numbers

- A visitor is a browser at an address, not a person. Phones change address often, so visitors runs high.

- Log files hold customer IP addresses. Keep them, and anything listing addresses, inside IT. Reports carry totals only.

## Web\_Usage\_2026.xlsx

[Open the file](inputs/Web_Usage_2026.xlsx) · Excel workbook, 20 KB

**Sheet: Trend**

| Gage Canal Irrigation Supply: www usage by month |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| www.gagecanalsupply.com, from server logs, Pacific time. Counting rules: see "How we count web traffic". |   |   |   |   |   |   |   |   |   |   |
| Month | Page views | Visits | Visitors | Pages per visit | PDF downloads | Mobile visits | Mobile share of visits | Automated log lines dropped | Visits vs. same month last year | Notes |
| 2025-01-01 | 17756 | 6187 | 4180 | 2.8699 | 1431 | 2816 | 0.4551 | 9684 |   | First month counted from server logs. Nothing comparable before this. |
| 2025-02-01 | 18417 | 6421 | 4358 | 2.8682 | 1402 | 2903 | 0.4521 | 9211 |   |   |
| 2025-03-01 | 21821 | 7594 | 5119 | 2.8735 | 1785 | 3423 | 0.4508 | 10873 |   |   |
| 2025-04-01 | 24579 | 8702 | 5806 | 2.8245 | 1997 | 4010 | 0.4608 | 11240 |   |   |
| 2025-05-01 | 26515 | 9548 | 6366 | 2.777 | 2154 | 4480 | 0.4692 | 12905 |   |   |
| 2025-06-01 | 27904 | 9873 | 6573 | 2.8263 | 2329 | 4561 | 0.462 | 12418 |   |   |
| 2025-07-01 | 27647 | 9862 | 6560 | 2.8034 | 2194 | 4692 | 0.4758 | 13377 |   | New /resources/rebates/ page went up 7/9. |
| 2025-08-01 | 26645 | 9655 | 6437 | 2.7597 | 2327 | 4629 | 0.4794 | 14102 |   |   |
| 2025-09-01 | 24229 | 8794 | 5974 | 2.7552 | 2057 | 4224 | 0.4803 | 15866 |   |   |
| 2025-10-01 | 21122 | 7716 | 5239 | 2.7374 | 1833 | 3765 | 0.4879 | 16240 |   | Search engines re-crawled after the /catalog/ to /products/ move. |
| 2025-11-01 | 17546 | 6308 | 4214 | 2.7815 | 1467 | 3030 | 0.4803 | 17093 |   |   |
| 2025-12-01 | 14711 | 5427 | 3604 | 2.7107 | 1261 | 2659 | 0.49 | 18415 |   |   |
| 2026-01-01 | 17855 | 6642 | 4480 | 2.6882 | 1553 | 3252 | 0.4896 | 19922 | 0.0735 |   |
| 2026-02-01 | 19019 | 6935 | 4655 | 2.7425 | 1625 | 3437 | 0.4956 | 19378 | 0.08 | Pallet pricing page replaced the old specials page. |
| 2026-03-01 | 22843 | 8391 | 5571 | 2.7223 | 2074 | 4134 | 0.4927 | 22741 | 0.105 | Site down about 6 hrs overnight 3/12 (hosting). |
| 2026-04-01 | 25458 | 9377 | 6352 | 2.7149 | 2164 | 4754 | 0.507 | 24106 | 0.0776 |   |
| 2026-05-01 | 27834 | 10412 | 7006 | 2.6733 | 2411 | 5209 | 0.5003 | 26530 | 0.0905 | Friction loss and runtime calculators added. |
| 2026-06-01 | 28208 | 10634 | 7063 | 2.6526 | 2565 | 5450 | 0.5125 | 28876 | 0.0771 | One scraper dropped under the 300-a-day rule (6/11). |
| 2026-07-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sections**

| Page views by section, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Section = first part of the path. The map is in the counting rules. |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Oct 2026 | Nov 2026 | Dec 2026 |
| Home | 2300 | 2646 | 3041 | 3233 | 3706 | 3728 |   |   |   |   |   |   |
| Products | 7325 | 7089 | 9152 | 10021 | 11058 | 10818 |   |   |   |   |   |   |
| Branches | 3005 | 3441 | 3839 | 4664 | 4755 | 4862 |   |   |   |   |   |   |
| Resources | 1153 | 1362 | 1905 | 2199 | 2658 | 2814 |   |   |   |   |   |   |
| Training | 1330 | 1466 | 1419 | 1251 | 1291 | 1461 |   |   |   |   |   |   |
| Promotions | 113 | 169 | 264 | 375 | 327 | 373 |   |   |   |   |   |   |
| Account | 984 | 1132 | 1231 | 1421 | 1451 | 1564 |   |   |   |   |   |   |
| Site search | 914 | 948 | 1123 | 1298 | 1425 | 1451 |   |   |   |   |   |   |
| Company | 731 | 766 | 869 | 996 | 1163 | 1137 |   |   |   |   |   |   |
| All page views | 17855 | 19019 | 22843 | 25458 | 27834 | 28208 |   |   |   |   |   |   |

**Sheet: Sources**

| Visits by source, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source is set by the first counted request of the visit. |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Oct 2026 | Nov 2026 | Dec 2026 |
| Direct | 1964 | 2058 | 2462 | 2739 | 3068 | 3142 |   |   |   |   |   |   |
| Search | 3951 | 4003 | 4755 | 5224 | 5725 | 5712 |   |   |   |   |   |   |
| AI assistants | 124 | 156 | 236 | 336 | 449 | 546 |   |   |   |   |   |   |
| Email | 138 | 199 | 291 | 300 | 307 | 336 |   |   |   |   |   |   |
| Social | 189 | 209 | 267 | 321 | 345 | 373 |   |   |   |   |   |   |
| Counter QR | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| Other sites | 276 | 310 | 380 | 457 | 518 | 525 |   |   |   |   |   |   |
| All visits | 6642 | 6935 | 8391 | 9377 | 10412 | 10634 |   |   |   |   |   |   |

**Sheet: Branches**

| Page views of each branch page, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Individual branch pages only. The /branches/ list page is left out here, so this is less than the Branches line on Sections. |   |   |   |   |   |   |   |   |   |   |   |   |
| Branch page | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Oct 2026 | Nov 2026 | Dec 2026 |
| Riverside | 355 | 427 | 454 | 577 | 578 | 587 |   |   |   |   |   |   |
| Corona | 210 | 234 | 266 | 314 | 323 | 330 |   |   |   |   |   |   |
| Fontana | 188 | 221 | 241 | 297 | 269 | 300 |   |   |   |   |   |   |
| Hemet | 144 | 154 | 194 | 212 | 236 | 243 |   |   |   |   |   |   |
| Moreno Valley | 163 | 180 | 203 | 239 | 247 | 258 |   |   |   |   |   |   |
| Palm Desert | 139 | 154 | 179 | 216 | 207 | 222 |   |   |   |   |   |   |
| San Bernardino | 208 | 218 | 257 | 325 | 321 | 327 |   |   |   |   |   |   |
| Temecula | 168 | 190 | 202 | 250 | 267 | 270 |   |   |   |   |   |   |
| Yucaipa | 85 | 96 | 109 | 144 | 141 | 146 |   |   |   |   |   |   |
| All branch pages | 1660 | 1874 | 2105 | 2574 | 2589 | 2683 |   |   |   |   |   |   |

**Sheet: Daily**

| Visits and page views by day |   |   |   |
|---|---|---|---|
| Started June 2026. A visit goes on the day it starts. Keep adding below. |   |   |   |
| Date | Day | Visits | Page views |
| 2026-06-01 | Mon | 374 | 1037 |
| 2026-06-02 | Tue | 404 | 1097 |
| 2026-06-03 | Wed | 381 | 1048 |
| 2026-06-04 | Thu | 390 | 1088 |
| 2026-06-05 | Fri | 345 | 887 |
| 2026-06-06 | Sat | 273 | 647 |
| 2026-06-07 | Sun | 237 | 602 |
| 2026-06-08 | Mon | 374 | 1022 |
| 2026-06-09 | Tue | 501 | 1336 |
| 2026-06-10 | Wed | 406 | 1028 |
| 2026-06-11 | Thu | 373 | 902 |
| 2026-06-12 | Fri | 348 | 870 |
| 2026-06-13 | Sat | 254 | 583 |
| 2026-06-14 | Sun | 234 | 599 |
| 2026-06-15 | Mon | 397 | 1076 |
| 2026-06-16 | Tue | 560 | 1339 |
| 2026-06-17 | Wed | 421 | 1152 |
| 2026-06-18 | Thu | 394 | 1120 |
| 2026-06-19 | Fri | 325 | 878 |
| 2026-06-20 | Sat | 265 | 693 |
| 2026-06-21 | Sun | 215 | 550 |
| 2026-06-22 | Mon | 403 | 1131 |
| 2026-06-23 | Tue | 372 | 963 |
| 2026-06-24 | Wed | 369 | 1036 |
| 2026-06-25 | Thu | 375 | 1054 |
| 2026-06-26 | Fri | 338 | 977 |
| 2026-06-27 | Sat | 269 | 759 |
| 2026-06-28 | Sun | 228 | 476 |
| 2026-06-29 | Mon | 398 | 1088 |
| 2026-06-30 | Tue | 411 | 1170 |

**Sheet: Jun lists**

| June 2026: top pages, PDFs and site searches |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| New tab each month. |   |   |   |   |   |   |   |   |
| Top 25 pages |   |   | Top 20 PDF downloads |   |   | Top 15 site searches |   |   |
| # | Page | Page views | # | File | Downloads | # | Term | Searches |
| 1 | / | 3728 | 1 | /docs/guides/inland-empire-eto-watering-chart.pdf | 152 | 1 | solenoid | 281 |
| 2 | /branches/ | 2179 | 2 | /docs/guides/valve-troubleshooting-chart.pdf | 118 | 2 | rain bird | 152 |
| 3 | /search/ | 1451 | 3 | /docs/guides/wifi-controller-quick-start.pdf | 84 | 3 | hunter nodes | 130 |
| 4 | /account/login/ | 1425 | 4 | /docs/guides/pvc-friction-loss-table.pdf | 82 | 4 | drip line | 80 |
| 5 | /resources/watering-schedule/ | 1266 | 5 | /docs/spec/valves/valve-diaphragm-kit-1in.pdf | 81 | 5 | valve box | 64 |
| 6 | /resources/rebates/ | 881 | 6 | /docs/spec/controllers/12-station-wifi-controller.pdf | 70 | 6 | backflow | 60 |
| 7 | /products/controllers/ | 868 | 7 | /docs/spec/backflow/rp-repair-kit-3-4-1in.pdf | 65 | 7 | wifi controller | 60 |
| 8 | /products/valves/ | 769 | 8 | /docs/spec/controllers/soil-moisture-sensor-kit.pdf | 64 | 8 | pgp rotor | 58 |
| 9 | /products/sprinklers-rotors/ | 748 | 9 | /docs/guides/drip-zone-layout-guide.pdf | 60 | 9 | nozzle | 46 |
| 10 | /products/drip/ | 693 | 10 | /docs/spec/drip/25psi-pressure-regulator.pdf | 60 | 10 | diaphragm | 46 |
| 11 | /branches/riverside/ | 587 | 11 | /docs/spec/valves/1-1-2in-inline-valve-flow-control.pdf | 59 | 11 | 1 inch valve | 33 |
| 12 | /products/ | 583 | 12 | /docs/spec/backflow/2in-reduced-pressure-assembly.pdf | 58 | 12 | pvc cutter | 32 |
| 13 | /training/ | 565 | 13 | /docs/spec/sprinklers-rotors/rotary-nozzle-17-24ft.pdf | 57 | 13 | pressure regulator | 30 |
| 14 | /products/pipe-fittings/ | 419 | 14 | /docs/spec/controllers/battery-single-station-timer.pdf | 56 | 14 | mp rotator | 29 |
| 15 | /careers/ | 385 | 15 | /docs/spec/sprinklers-rotors/12in-popup-spray-body.pdf | 55 | 15 | funny pipe | 28 |
| 16 | /products/backflow/ | 376 | 16 | /docs/spec/lighting/300w-low-voltage-transformer.pdf | 52 |   |   |   |
| 17 | /products/controllers/12-station-wifi-controller/ | 361 | 17 | /docs/spec/sprinklers-rotors/3-4in-gear-drive-rotor.pdf | 52 |   |   |   |
| 18 | /branches/corona/ | 330 | 18 | /docs/spec/controllers/wireless-rain-sensor.pdf | 51 |   |   |   |
| 19 | /branches/san-bernardino/ | 327 | 19 | /docs/spec/drip/y-filter-150-mesh-3-4in.pdf | 50 |   |   |   |
| 20 | /resources/spec-sheets/ | 312 | 20 | /docs/spec/pipe-fittings/3-4in-sch40-pvc-20ft.pdf | 50 |   |   |   |
| 21 | /products/valves/1-1-2in-inline-valve-flow-control/ | 309 |   |   |   |   |   |   |
| 22 | /branches/fontana/ | 300 |   |   |   |   |   |   |
| 23 | /branches/temecula/ | 270 |   |   |   |   |   |   |
| 24 | /products/sprinklers-rotors/12in-popup-spray-body/ | 264 |   |   |   |   |   |   |
| 25 | /products/drip/y-filter-150-mesh-3-4in/ | 262 |   |   |   |   |   |   |

## www\_access.log-20260705.gz

[Open the file](inputs/www_access.log-20260705.gz) · GZ file, 260 KB

GZ file (260 KB).

## www\_access.log-20260712.gz

[Open the file](inputs/www_access.log-20260712.gz) · GZ file, 298 KB

GZ file (298 KB).

## www\_access.log-20260719.gz

[Open the file](inputs/www_access.log-20260719.gz) · GZ file, 363 KB

GZ file (363 KB).

## www\_access.log-20260726.gz

[Open the file](inputs/www_access.log-20260726.gz) · GZ file, 320 KB

GZ file (320 KB).

## www\_access.log-20260802.gz

[Open the file](inputs/www_access.log-20260802.gz) · GZ file, 311 KB

GZ file (311 KB).
