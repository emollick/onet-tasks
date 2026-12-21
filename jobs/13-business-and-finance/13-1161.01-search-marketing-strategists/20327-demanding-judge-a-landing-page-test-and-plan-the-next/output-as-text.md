# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kits\_page\_test\_workbook.xlsx

[Open the file](output/Kits_page_test_workbook.xlsx) · Excel workbook, 817 KB

**Sheet: Read me**

| Kits page test LRG-MVT-26F: the numbers behind the memo |   |
|---|---|
| What this is | The working for the memo to Teresa Lindqvist and the January test spec. Everything is a live formula back to the raw tabs, apart from the blue cells and the regression cross-check on Checks. |
| Start here | Memo and spec numbers: each number in the two documents, in order, with the tab that works it out and the file it starts from. |
| The answer | Page 5 (K5: new headline, photo, seven fields, price shown, badge) is the candidate. It runs half and half against the current page (K1) from January 11. |
| What counts | Qualified requests per new visitor. Qualified = CRM status. Visitors = edge split log. This is the charter measure. |
| How pages are compared | Inside the same week, then the weeks are combined (Mantel-Haenszel). SmartSplit changed the split every Monday from October 19 and the fall event doubled request rates from November 9, so adding up eight weeks favors the pages that got late visitors. |
| Left out | 14 test entries, 200 duplicates, 23 requests with no page, and all visitors and requests from November 19 to 22, when 75 requests were still undecided on December 9. |
| Assumptions | 1. Fall visitors per click and requests per visitor hold from January to April.  2. Last winter's qualified rate is the best guide to this winter's.  3. The desk calls duplicates too.  4. K8 stands in for the Pagewright page, which never ran.  5. The \$595 from finance applies to every qualified … |
| Colors | Blue text = typed in from a file. Yellow = carried to the memo. Gray tabs = raw files, unchanged except the added columns on the right. |
| Tab | What it does |
| Memo and spec numbers | Index of every number |
| Inputs | Dates, limits, standards |
| Counts | Visitors, requests and qualified by week, page and device |
| Pages | Each page against the current page; the marked-down planning number |
| Elements | Effect of each element, and why the badge cannot be read on its own |
| Element calc | Week-by-week working for Elements |
| Pagewright check | Their +74% rebuilt, then corrected step by step |
| Past tests | Our own earlier tests of the same elements |
| Desk load | Requests a week against the desk limit, with and without the Google change |
| January test | Test size, dates and money |
| Checks | Totals that should agree, a second method, known limits |

**Sheet: Memo and spec numbers**

| Every number in the memo and the spec |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| In reading order. Value = live link to the tab that works it out. Source = the file it started from. |   |   |   |   |   |   |
| Document | Where | Statement | Value | Second value | Worked out on | Starts from |
| Memo | What to expect | Page 5 against current page, qualified requests per visitor (about a third more) | 0.3268 |   | Pages | CRM, edge log |
| Memo | What to expect | Range around that (fall result as measured) | 0.0733 | 0.6402 | Pages | CRM, edge log |
| Memo | What to expect | Gain to plan on | 0.1483 |   | Pages, marked down | CRM, edge log |
| Memo | What to expect | Likely range after marking down | -0.0098 | 0.3316 | Pages, marked down | CRM, edge log |
| Memo | What to expect | Qualified requests a week from the current page | 278.361 |   | January test | Forecast, test log T-26-01, paid search, edge log |
| Memo | What to expect | Extra qualified requests a week, Page 5 for everyone; half of that in the trial | 41.2708 | 20.6354 | January test | As above |
| Memo | What to expect | Gross margin a week, Page 5 for everyone; half of that in the trial | 24556.1 | 12278.1 | January test | As above, \$595 from charter |
| Memo | +74% table | Pagewright prediction | 0.7378 |   | Pagewright check | Pagewright export |
| Memo | +74% table | Closest page that ran (K8) | 0.7149 |   | Pagewright check | Pagewright export |
| Memo | +74% table | Count every visitor; drop repeats and our own tests | 0.5605 |   | Pagewright check | CRM, edge log |
| Memo | +74% table | Compare same week with same week | 0.3022 |   | Pagewright check | CRM, edge log |
| Memo | +74% table | Count only qualified requests | 0.045 |   | Pagewright check | CRM, edge log |
| Memo | +74% table | Range on that last line | -0.1444 | 0.2765 | Pages | CRM, edge log |
| Memo | +74% text | March 2025: fall in the share the desk qualified when it ran over its limit (about a fifth) | -0.2 |   | Not calculated here | Samantha's note, Dec 8 |
| Spec | Build | Share of phone visitors Pagewright counted: video pages (so 16% missed), photo pages | 0.8384 | 0.9592 | Pagewright check | Pagewright export, edge log |
| Memo | Chart | Closest page to Pagewright's: first week over the desk limit (week of Jan 25), requests | 1011.97 |   | Desk load | Forecast, CRM, edge log, Samantha's note |
| Memo | Chart | Closest page to Pagewright's: requests in the two event weeks | 1811.41 | 1820.12 | Desk load | As above |
| Memo | Chart | Page 5 for everyone: highest event week; highest March week | 1576.46 | 1006.76 | Desk load | As above |
| Memo | Element table | Headline: change in forms sent | 0.0462 |   | Elements | CRM, edge log |
| Memo | Element table | Headline: qualified requests a week, best estimate | 5.9137 |   | January test | CRM, edge log |
| Memo | Element table | Headline: qualified requests a week, range | -22.0104 | 33.8378 | January test | CRM, edge log |
| Memo | Element table | Video: change in forms sent | -0.057 |   | Elements | CRM, edge log |
| Memo | Element table | Video: qualified requests a week, best estimate | -16.6784 |   | January test | CRM, edge log |
| Memo | Element table | Video: qualified requests a week, range | -43.4813 | 10.1244 | January test | CRM, edge log |
| Memo | Element table | Three-field form: change in forms sent | 0.2373 |   | Elements | CRM, edge log |
| Memo | Element table | Three-field form: qualified requests a week, best estimate | 5.8341 |   | January test | CRM, edge log |
| Memo | Element table | Three-field form: qualified requests a week, range | -22.086 | 33.7543 | January test | CRM, edge log |
| Memo | Element table | Price shown: change in forms sent | -0.1081 |   | Elements | CRM, edge log |
| Memo | Element table | Price shown: qualified requests a week, best estimate | 20.4657 |   | January test | CRM, edge log |
| Memo | Element table | Price shown: qualified requests a week, range | -8.1806 | 49.1121 | January test | CRM, edge log |
| Memo | Element table | Badge: change in forms sent | 0.0731 |   | Elements | CRM, edge log |
| Memo | Element table | Badge: qualified requests a week, best estimate | 44.9335 |   | January test | CRM, edge log |
| Memo | Element table | Badge: qualified requests a week, range | 15.0728 | 74.7942 | January test | CRM, edge log |
| Memo | Element table | Badge on its own, 2025 test: qualified requests a week | -2.9861 |   | January test, Past tests | Test log T-25-01 |
| Memo | Element table | Badge on its own, 2025 test: range | -24.8305 | 20.7405 | January test, Past tests | Test log T-25-01 |
| Memo | Element table | Visitors in the 2025 badge test | 90572 |   | Past tests | Test log T-25-01 |
| Memo, spec | Video | Qualified requests on phones with the video | -0.1432 |   | Elements | CRM, edge log |
| Memo, spec | Form, price | 2024 tests, forms sent: short form; price shown | 0.2421 | -0.1372 | Past tests | Test log T-24-02, T-24-09 |
| Memo, spec | Google change | Current page for everyone, 15% more Google clicks: week of Feb 15, first event week | 1017.41 | 1639.41 | Desk load | Calendar, forecast |
| Memo, spec | Google change | Half and half: week of Feb 15 at 15% more, week of Feb 8 at 25% more | 1043.96 | 1056.98 | Desk load | Calendar, forecast |
| Spec | Size | Visitors expected per page, Jan 11 to Feb 21 | 35921.5 |   | January test | Forecast, edge log, paid search |
| Spec | Size | Visitors needed per page: last winter's rate, fall's rate | 31451.6 | 34034.8 | January test | Test log T-26-01, fall test |
| Spec | Size | Visitors per page if we ran three; four | 23947.6 | 17960.7 | January test | As above |
| Spec | Size | Smallest change seen with two pages; with four (last winter's rate) | 0.14 | 0.2008 | January test | As above |
| Spec | Dates | Last desk decision on a counted request; papers due | 2027-03-14 | 2027-03-18 | January test | Calendar, charter |
| Spec | Video | Video, qualified, all visitors | -0.0599 |   | Elements | CRM, edge log |
| Spec | Video | Range | -0.1562 | 0.0364 | Elements | CRM, edge log |
| Spec | Badge | Badge in fall; badge alone in 2025 | 0.1614 | -0.0107 | Elements, Past tests | CRM, test log |
| Spec | Badge | Range on the 2025 test | -0.0892 | 0.0745 | Past tests | Test log |
| Spec | Badge test after | Visitors per page in six weeks from Mar 22 | 43226.8 |   | January test | Forecast |
| Spec | Weekly table | Week of Jan 11: new visitors per page; requests on the desk | 5004.79 | 748.5 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Jan 18: new visitors per page; requests on the desk | 5368.04 | 785.407 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Jan 25: new visitors per page; requests on the desk | 5771.65 | 826.415 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Feb 1: new visitors per page; requests on the desk | 6134.9 | 863.322 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Feb 8: new visitors per page; requests on the desk | 6619.24 | 912.532 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Feb 15: new visitors per page; requests on the desk | 7022.85 | 953.54 | Desk load | Forecast, CRM, edge log |
| Spec | Weekly table | Week of Feb 22: new visitors per page; requests on the desk | 7184.29 | 1525.49 | Desk load | Forecast, CRM, edge log |

… (3 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Blue = typed in from a file. Change one here and everything that uses it moves. |   |   |
| Input | Value | Where it comes from |
| Test start | 2026-09-28 | Charter, page 1 |
| Pagewright SmartSplit switched on (week starting) | 2026-10-19 | Pagewright readout, log, Oct 19 |
| Fall event banner goes up (week starting) | 2026-11-09 | Pagewright readout, log, Nov 9 |
| Test end | 2026-11-22 | Charter, page 1 |
| CRM pull date | 2026-12-09 | CRM file, Status codes tab |
| Days the desk has to decide | 21 | Charter, What we count |
| Last request day with every decision in | 2026-11-18 | Pull date less 21 days. Requests from Nov 19 to 22 are left out because 75 are still open |
| Confidence (two-sided) | 0.95 | Charter, Standards |
| Power | 0.8 | Charter, Standards |
| Smallest change worth acting on | 0.15 | Charter, Standards |
| z for confidence | 1.96 | Calculated |
| z for power | 0.8416 | Calculated |
| Gross margin per qualified request | 595 | Charter, What we count (12% x \$14,600 x 34%) |
| Desk: other requests a week, normal | 240 | Samantha's note, Dec 8 |
| Desk: other requests a week, event weeks | 260 | Samantha's note, Dec 8 |
| Desk: capacity a week, normal | 1000 | Samantha's note, Dec 8 |
| Desk: capacity a week, event weeks | 1600 | Samantha's note, Dec 8 |
| January test start | 2027-01-11 | Calendar, kits page release |
| Spring event opens | 2027-02-22 | Calendar |
| Spring event closes | 2027-03-07 | Calendar |
| Google switch to broad match | 2027-01-25 | Calendar |
| Budget papers due (noon) | 2027-03-18 | Calendar, Mar 19 note: noon the day before |

**Sheet: Counts**

| Counts by week, page and device |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number is a SUMIFS on the raw tabs. Visitors are new visitors assigned at our edge, not Pagewright tag loads. |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Page | Device | New visitors, all days | New visitors, to last decided day | Landed on desk, all days (with duplicates) | Real requests, all days | Real requests, to last decided day | Qualified, all days so far | Qualified, to last decided day | Pagewright tracked visitors | Pagewright quote requests |
| 2026-09-28 | K1 | desktop | 423 | 423 | 23 | 23 | 23 | 12 | 12 | 411 | 23 |
| 2026-09-28 | K1 | mobile | 745 | 745 | 36 | 35 | 35 | 13 | 13 | 715 | 37 |
| 2026-09-28 | K2 | desktop | 465 | 465 | 40 | 38 | 38 | 15 | 15 | 453 | 41 |
| 2026-09-28 | K2 | mobile | 697 | 697 | 47 | 45 | 45 | 15 | 15 | 667 | 48 |
| 2026-09-28 | K3 | desktop | 448 | 448 | 22 | 21 | 21 | 14 | 14 | 434 | 22 |
| 2026-09-28 | K3 | mobile | 770 | 770 | 29 | 29 | 29 | 14 | 14 | 658 | 29 |
| 2026-09-28 | K4 | desktop | 414 | 414 | 25 | 25 | 25 | 13 | 13 | 400 | 26 |
| 2026-09-28 | K4 | mobile | 684 | 684 | 30 | 30 | 30 | 14 | 14 | 571 | 30 |
| 2026-09-28 | K5 | desktop | 420 | 420 | 26 | 24 | 24 | 14 | 14 | 400 | 27 |
| 2026-09-28 | K5 | mobile | 747 | 747 | 39 | 36 | 36 | 21 | 21 | 711 | 39 |
| 2026-09-28 | K6 | desktop | 444 | 444 | 29 | 27 | 27 | 13 | 13 | 432 | 29 |
| 2026-09-28 | K6 | mobile | 730 | 730 | 41 | 39 | 39 | 13 | 13 | 708 | 41 |
| 2026-09-28 | K7 | desktop | 486 | 486 | 32 | 32 | 32 | 14 | 14 | 465 | 32 |
| 2026-09-28 | K7 | mobile | 753 | 753 | 32 | 31 | 31 | 13 | 13 | 635 | 33 |
| 2026-09-28 | K8 | desktop | 490 | 490 | 41 | 39 | 39 | 16 | 16 | 464 | 41 |
| 2026-09-28 | K8 | mobile | 729 | 729 | 41 | 39 | 39 | 11 | 11 | 609 | 41 |
| 2026-10-05 | K1 | desktop | 437 | 437 | 22 | 22 | 22 | 11 | 11 | 425 | 22 |
| 2026-10-05 | K1 | mobile | 709 | 709 | 35 | 34 | 34 | 14 | 14 | 690 | 35 |
| 2026-10-05 | K2 | desktop | 459 | 459 | 41 | 38 | 38 | 18 | 18 | 453 | 41 |
| 2026-10-05 | K2 | mobile | 729 | 729 | 49 | 46 | 46 | 17 | 17 | 703 | 49 |
| 2026-10-05 | K3 | desktop | 448 | 448 | 21 | 21 | 21 | 9 | 9 | 430 | 21 |
| 2026-10-05 | K3 | mobile | 745 | 745 | 31 | 30 | 30 | 11 | 11 | 624 | 31 |
| 2026-10-05 | K4 | desktop | 460 | 460 | 35 | 34 | 34 | 16 | 16 | 442 | 35 |
| 2026-10-05 | K4 | mobile | 792 | 792 | 38 | 37 | 37 | 14 | 14 | 667 | 38 |
| 2026-10-05 | K5 | desktop | 467 | 467 | 30 | 30 | 30 | 18 | 18 | 455 | 30 |
| 2026-10-05 | K5 | mobile | 766 | 766 | 39 | 38 | 38 | 19 | 19 | 734 | 39 |
| 2026-10-05 | K6 | desktop | 440 | 440 | 37 | 33 | 33 | 14 | 14 | 430 | 37 |
| 2026-10-05 | K6 | mobile | 726 | 726 | 42 | 41 | 41 | 14 | 14 | 698 | 42 |
| 2026-10-05 | K7 | desktop | 460 | 460 | 34 | 32 | 32 | 15 | 15 | 451 | 34 |
| 2026-10-05 | K7 | mobile | 687 | 687 | 37 | 37 | 37 | 13 | 13 | 572 | 37 |
| 2026-10-05 | K8 | desktop | 454 | 454 | 38 | 38 | 38 | 14 | 14 | 434 | 38 |
| 2026-10-05 | K8 | mobile | 788 | 788 | 45 | 41 | 41 | 9 | 9 | 660 | 45 |
| 2026-10-12 | K1 | desktop | 461 | 461 | 24 | 24 | 24 | 11 | 11 | 446 | 24 |
| 2026-10-12 | K1 | mobile | 751 | 751 | 35 | 33 | 33 | 14 | 14 | 715 | 35 |
| 2026-10-12 | K2 | desktop | 456 | 456 | 30 | 30 | 30 | 11 | 11 | 438 | 30 |
| 2026-10-12 | K2 | mobile | 728 | 728 | 46 | 43 | 43 | 16 | 16 | 708 | 46 |
| 2026-10-12 | K3 | desktop | 429 | 429 | 19 | 19 | 19 | 11 | 11 | 410 | 19 |
| 2026-10-12 | K3 | mobile | 760 | 760 | 27 | 27 | 27 | 10 | 10 | 648 | 27 |
| 2026-10-12 | K4 | desktop | 442 | 442 | 27 | 27 | 27 | 15 | 15 | 423 | 27 |
| 2026-10-12 | K4 | mobile | 747 | 747 | 35 | 35 | 35 | 14 | 14 | 644 | 35 |
| 2026-10-12 | K5 | desktop | 404 | 404 | 20 | 20 | 20 | 12 | 12 | 390 | 20 |
| 2026-10-12 | K5 | mobile | 727 | 727 | 32 | 31 | 31 | 14 | 14 | 686 | 32 |
| 2026-10-12 | K6 | desktop | 429 | 429 | 25 | 25 | 25 | 9 | 9 | 415 | 25 |
| 2026-10-12 | K6 | mobile | 734 | 734 | 34 | 34 | 34 | 13 | 13 | 713 | 34 |
| 2026-10-12 | K7 | desktop | 434 | 434 | 26 | 25 | 25 | 13 | 13 | 416 | 26 |
| 2026-10-12 | K7 | mobile | 758 | 758 | 40 | 39 | 39 | 15 | 15 | 635 | 40 |
| 2026-10-12 | K8 | desktop | 439 | 439 | 27 | 27 | 27 | 12 | 12 | 425 | 27 |
| 2026-10-12 | K8 | mobile | 703 | 703 | 32 | 31 | 31 | 14 | 14 | 593 | 32 |
| 2026-10-19 | K1 | desktop | 375 | 375 | 21 | 21 | 21 | 11 | 11 | 365 | 21 |
| 2026-10-19 | K1 | mobile | 575 | 575 | 29 | 29 | 29 | 13 | 13 | 555 | 30 |
| 2026-10-19 | K2 | desktop | 653 | 653 | 50 | 48 | 48 | 22 | 22 | 632 | 50 |
| 2026-10-19 | K2 | mobile | 1046 | 1046 | 72 | 71 | 71 | 25 | 25 | 1008 | 72 |
| 2026-10-19 | K3 | desktop | 272 | 272 | 19 | 19 | 19 | 12 | 12 | 259 | 19 |
| 2026-10-19 | K3 | mobile | 392 | 392 | 20 | 17 | 17 | 8 | 8 | 326 | 20 |
| 2026-10-19 | K4 | desktop | 497 | 497 | 29 | 29 | 29 | 15 | 15 | 477 | 29 |
| 2026-10-19 | K4 | mobile | 852 | 852 | 41 | 37 | 37 | 19 | 19 | 726 | 41 |
| 2026-10-19 | K5 | desktop | 329 | 329 | 22 | 22 | 22 | 14 | 14 | 319 | 23 |

… (72 more rows in the original file)

**Sheet: Pages**

| Page results, compared week by week |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SmartSplit moved visitors to some pages just as the event doubled everyone's request rate. So pages are only compared inside the same week, then the weeks are combined. |   |   |   |   |   |   |   |   |   |
| Page | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |   |
| New settings switched on | Current page | Form 3, badge | Video, price | Video, form 3, price, badge | New headline, price, badge | New headline, form 3, price | New headline, video, badge | New headline, video, form 3 |   |
| New visitors, to last decided day |   |   |   |   |   |   |   |   |   |
| Week starting | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | All |
| 2026-09-28 | 1168 | 1162 | 1218 | 1098 | 1167 | 1174 | 1239 | 1219 | 9445 |
| 2026-10-05 | 1146 | 1188 | 1193 | 1252 | 1233 | 1166 | 1147 | 1242 | 9567 |
| 2026-10-12 | 1212 | 1184 | 1189 | 1189 | 1131 | 1163 | 1192 | 1142 | 9402 |
| 2026-10-19 | 950 | 1699 | 664 | 1349 | 927 | 1330 | 1038 | 1577 | 9534 |
| 2026-10-26 | 719 | 1830 | 396 | 1238 | 627 | 1338 | 812 | 1982 | 8942 |
| 2026-11-02 | 566 | 2148 | 375 | 1360 | 441 | 1176 | 626 | 2378 | 9070 |
| 2026-11-09 | 557 | 3538 | 390 | 1712 | 542 | 1753 | 662 | 3897 | 13051 |
| 2026-11-16 | 170 | 1731 | 116 | 723 | 182 | 743 | 235 | 1979 | 5879 |
| Total | 6488 | 14480 | 5541 | 9921 | 6250 | 9843 | 6951 | 15416 | 74890 |
| Real quote requests, to last decided day |   |   |   |   |   |   |   |   |   |
| Week starting | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | All |
| 2026-09-28 | 58 | 83 | 50 | 55 | 60 | 66 | 63 | 78 | 513 |
| 2026-10-05 | 56 | 84 | 51 | 71 | 68 | 74 | 69 | 79 | 552 |
| 2026-10-12 | 57 | 73 | 46 | 62 | 51 | 59 | 64 | 58 | 470 |
| 2026-10-19 | 50 | 119 | 36 | 66 | 50 | 78 | 57 | 98 | 554 |
| 2026-10-26 | 33 | 134 | 17 | 69 | 32 | 81 | 35 | 133 | 534 |
| 2026-11-02 | 23 | 158 | 18 | 85 | 22 | 77 | 30 | 162 | 575 |
| 2026-11-09 | 46 | 377 | 24 | 162 | 46 | 166 | 59 | 404 | 1284 |
| 2026-11-16 | 13 | 178 | 10 | 69 | 16 | 66 | 27 | 215 | 594 |
| Total | 336 | 1206 | 252 | 639 | 345 | 667 | 404 | 1227 | 5076 |
| Qualified requests, to last decided day |   |   |   |   |   |   |   |   |   |
| Week starting | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | All |
| 2026-09-28 | 25 | 30 | 28 | 27 | 35 | 26 | 27 | 27 | 225 |
| 2026-10-05 | 25 | 35 | 20 | 30 | 37 | 28 | 28 | 23 | 226 |
| 2026-10-12 | 25 | 27 | 21 | 29 | 26 | 22 | 28 | 26 | 204 |
| 2026-10-19 | 24 | 47 | 20 | 34 | 31 | 33 | 31 | 37 | 257 |
| 2026-10-26 | 15 | 50 | 9 | 35 | 16 | 38 | 15 | 45 | 223 |
| 2026-11-02 | 10 | 55 | 10 | 40 | 14 | 32 | 14 | 54 | 229 |
| 2026-11-09 | 19 | 151 | 14 | 71 | 25 | 76 | 25 | 146 | 527 |
| 2026-11-16 | 5 | 80 | 6 | 31 | 6 | 23 | 11 | 66 | 228 |
| Total | 148 | 475 | 128 | 297 | 190 | 278 | 179 | 424 | 2119 |
| Qualified share of requests | 0.4405 | 0.3939 | 0.5079 | 0.4648 | 0.5507 | 0.4168 | 0.4431 | 0.3456 | 0.4175 |
| Raw qualified rate (week mix differs, do not compare) | 0.0228 | 0.0328 | 0.0231 | 0.0299 | 0.0304 | 0.0282 | 0.0258 | 0.0275 | 0.0283 |
| QUALIFIED REQUESTS per visitor. All eight weeks to the last decided day. This is the result used in the memo |   |   |   |   |   |   |   |   |   |
| Against the current page (K1), same weeks | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |   |
| Difference |   | 0.2529 | 0.0383 | 0.2117 | 0.3268 | 0.1358 | 0.1177 | 0.045 |   |
| Standard error (log scale) |   | 0.0994 | 0.1191 | 0.1028 | 0.1082 | 0.1043 | 0.1099 | 0.1021 |   |
| Range, low |   | 0.0311 | -0.1778 | -0.0095 | 0.0733 | -0.0741 | -0.0989 | -0.1444 |   |
| Range, high |   | 0.5222 | 0.3112 | 0.4822 | 0.6402 | 0.3933 | 0.3863 | 0.2765 |   |
| p value |   | 0.0233 | 0.7521 | 0.0618 | 0.0089 | 0.2219 | 0.3112 | 0.666 |   |
| Quote requests per visitor. All eight weeks to the last decided day |   |   |   |   |   |   |   |   |   |
| Against the current page (K1), same weeks | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |   |
| Difference |   | 0.4227 | -0.1075 | 0.136 | 0.0599 | 0.2081 | 0.1101 | 0.3022 |   |
| Standard error (log scale) |   | 0.0633 | 0.0814 | 0.0677 | 0.0745 | 0.0668 | 0.0718 | 0.0642 |   |
| Range, low |   | 0.2568 | -0.2392 | -0.0052 | -0.0842 | 0.0598 | -0.0356 | 0.1482 |   |
| Range, high |   | 0.6106 | 0.047 | 0.2972 | 0.2266 | 0.3772 | 0.2777 | 0.4768 |   |
| p value |   | 0 | 0.1626 | 0.0597 | 0.4352 | 0.0047 | 0.1456 | 0 |   |
| Check: qualified, weeks 1 to 6 only (before the event; desk under its limit) |   |   |   |   |   |   |   |   |   |
| Against the current page (K1), same weeks | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |   |
| Difference |   | 0.233 | 0.0108 | 0.1962 | 0.3317 | 0.1121 | 0.0978 | 0.027 |   |
| Standard error (log scale) |   | 0.1125 | 0.13 | 0.1158 | 0.1184 | 0.1179 | 0.1213 | 0.1164 |   |
| Range, low |   | -0.011 | -0.2166 | -0.0466 | 0.056 | -0.1173 | -0.1345 | -0.1825 |   |
| Range, high |   | 0.5372 | 0.3042 | 0.5009 | 0.6794 | 0.4012 | 0.3924 | 0.2903 |   |
| p value |   | 0.0627 | 0.9341 | 0.1218 | 0.0155 | 0.3674 | 0.4419 | 0.8187 |   |

… (27 more rows in the original file)

**Sheet: Elements**

| What each element is worth |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each effect = average rate of the four pages with the new setting less the average of the four with the current one, inside each week, then weeks combined by how much information each holds. |   |   |   |   |   |   |   |   |   |
| Array (-1 current, +1 new) | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | Always moves together with |
| A. Headline: Built for Snow, Wind and Altitude | -1 | -1 | -1 | -1 | 1 | 1 | 1 | 1 | video x price pairing, and form x badge pairing |
| B. Hero: build video | -1 | -1 | 1 | 1 | -1 | -1 | 1 | 1 | headline x price pairing |
| C. Form: three fields | -1 | 1 | -1 | 1 | -1 | 1 | -1 | 1 | headline x badge pairing |
| D. Price: Kits from \$7,950 | -1 | -1 | 1 | 1 | 1 | 1 | -1 | -1 | headline x video pairing |
| E. Proof: engineer-stamped load badge | -1 | 1 | -1 | 1 | 1 | -1 | 1 | -1 | headline x form pairing |
| Proof: headline x form, sign reversed | -1 | 1 | -1 | 1 | 1 | -1 | 1 | -1 |   |
| Price: headline x hero, sign reversed | -1 | -1 | 1 | 1 | 1 | 1 | -1 | -1 |   |
| Row 10 equals row 9 and row 11 equals row 8 on every page. Eight pages cannot tell the badge apart from the headline and form working together, or the price from the headline and hero working together. |   |   |   |   |   |   |   |   |   |
| Qualified requests, all visitors  (used in the memo) |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.0005 | 0.0255 | 0.0212 | -0.0791 | 0.1216 | 0.6781 |   |   |   |
| Hero: build video | -0.0016 | 0.0265 | -0.0599 | -0.1562 | 0.0364 | 0.2226 |   |   |   |
| Form: three fields | 0.0005 | 0.0255 | 0.021 | -0.0793 | 0.1213 | 0.6821 |   |   |   |
| Price: Kits from \$7,950 | 0.0018 | 0.0248 | 0.0735 | -0.0294 | 0.1764 | 0.1614 |   |   |   |
| Proof: engineer-stamped load badge | 0.0038 | 0.0238 | 0.1614 | 0.0541 | 0.2687 | 0.0032 |   |   |   |
| Qualified requests, desktop |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.0018 | 0.0322 | 0.0546 | -0.0914 | 0.2006 | 0.4637 |   |   |   |
| Hero: build video | 0.0012 | 0.0325 | 0.038 | -0.1069 | 0.1828 | 0.6075 |   |   |   |
| Form: three fields | 0.0016 | 0.0323 | 0.0482 | -0.0973 | 0.1938 | 0.5161 |   |   |   |
| Price: Kits from \$7,950 | 0.003 | 0.0316 | 0.0958 | -0.0532 | 0.2448 | 0.2075 |   |   |   |
| Proof: engineer-stamped load badge | 0.0041 | 0.031 | 0.1314 | -0.0201 | 0.2829 | 0.0892 |   |   |   |
| Qualified requests, phone  (used in the memo) |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | -0.0002 | 0.0214 | -0.0109 | -0.1489 | 0.127 | 0.8764 |   |   |   |
| Hero: build video | -0.0033 | 0.0229 | -0.1432 | -0.272 | -0.0144 | 0.0293 |   |   |   |
| Form: three fields | -0.0002 | 0.0213 | -0.0079 | -0.1461 | 0.1302 | 0.9104 |   |   |   |
| Price: Kits from \$7,950 | 0.0013 | 0.0206 | 0.0619 | -0.0811 | 0.2049 | 0.396 |   |   |   |
| Proof: engineer-stamped load badge | 0.0037 | 0.0194 | 0.1898 | 0.038 | 0.3417 | 0.0143 |   |   |   |
| Quote requests, all visitors  (used in the memo) |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.0026 | 0.0571 | 0.0462 | -0.0211 | 0.1135 | 0.1788 |   |   |   |
| Hero: build video | -0.0034 | 0.0601 | -0.057 | -0.121 | 0.0069 | 0.0803 |   |   |   |
| Form: three fields | 0.0124 | 0.0522 | 0.2373 | 0.1637 | 0.3109 | 0 |   |   |   |
| Price: Kits from \$7,950 | -0.0067 | 0.0617 | -0.1081 | -0.1703 | -0.0458 | 0.0007 |   |   |   |
| Proof: engineer-stamped load badge | 0.0041 | 0.0563 | 0.0731 | 0.0049 | 0.1413 | 0.0357 |   |   |   |
| Quote requests, desktop |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.0052 | 0.0653 | 0.0795 | -0.0232 | 0.1822 | 0.1291 |   |   |   |
| Hero: build video | 0.0022 | 0.0668 | 0.0332 | -0.0672 | 0.1336 | 0.517 |   |   |   |
| Form: three fields | 0.0145 | 0.0606 | 0.2395 | 0.1289 | 0.35 | 0 |   |   |   |
| Price: Kits from \$7,950 | -0.0066 | 0.0712 | -0.0926 | -0.1867 | 0.0016 | 0.054 |   |   |   |
| Proof: engineer-stamped load badge | 0.0049 | 0.0655 | 0.0743 | -0.0281 | 0.1767 | 0.1552 |   |   |   |
| Quote requests, phone |   |   |   |   |   |   |   |   |   |
| New setting | Effect, points | Current-setting average | Effect, % | Range, low | Range, high | p value |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.001 | 0.052 | 0.0198 | -0.0695 | 0.109 | 0.6637 |   |   |   |
| Hero: build video | -0.0069 | 0.056 | -0.123 | -0.2059 | -0.04 | 0.0037 |   |   |   |
| Form: three fields | 0.0111 | 0.047 | 0.2352 | 0.1365 | 0.334 | 0 |   |   |   |
| Price: Kits from \$7,950 | -0.0065 | 0.0558 | -0.1159 | -0.1991 | -0.0326 | 0.0064 |   |   |   |
| Proof: engineer-stamped load badge | 0.0037 | 0.0507 | 0.072 | -0.0196 | 0.1636 | 0.1232 |   |   |   |
| What the fall headline result looks like split by form (qualified, all visitors) |   |   |   |   |   |   |   |   |   |
| If the badge itself does nothing, as the 2025 test found, the "badge" figure is really this: the new headline helps with the seven-field form and hurts with the three-field form. |   |   |   |   |   |   |   |   |   |
| New headline with seven fields (headline + "badge" effect) |   |   | 0.1722 |   |   |   |   |   |   |
| New headline with three fields (headline - "badge" effect) |   |   | -0.1297 |   |   |   |   |   |   |
| That second pairing is the one on the Pagewright page. Approximate: both divided by the old-headline average. |   |   |   |   |   |   |   |   |   |

**Sheet: Element calc**

| Element calculation, week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six blocks: all visitors, desktop, phone; qualified and quote requests. Days to the last decided day. Rates pulled from Counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Qualified requests, all |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 1168 | 1162 | 1218 | 1098 | 1167 | 1174 | 1239 | 1219 | 25 | 30 | 28 | 27 | 35 | 26 | 27 |
| 2026-10-05 | 1146 | 1188 | 1193 | 1252 | 1233 | 1166 | 1147 | 1242 | 25 | 35 | 20 | 30 | 37 | 28 | 28 |
| 2026-10-12 | 1212 | 1184 | 1189 | 1189 | 1131 | 1163 | 1192 | 1142 | 25 | 27 | 21 | 29 | 26 | 22 | 28 |
| 2026-10-19 | 950 | 1699 | 664 | 1349 | 927 | 1330 | 1038 | 1577 | 24 | 47 | 20 | 34 | 31 | 33 | 31 |
| 2026-10-26 | 719 | 1830 | 396 | 1238 | 627 | 1338 | 812 | 1982 | 15 | 50 | 9 | 35 | 16 | 38 | 15 |
| 2026-11-02 | 566 | 2148 | 375 | 1360 | 441 | 1176 | 626 | 2378 | 10 | 55 | 10 | 40 | 14 | 32 | 14 |
| 2026-11-09 | 557 | 3538 | 390 | 1712 | 542 | 1753 | 662 | 3897 | 19 | 151 | 14 | 71 | 25 | 76 | 25 |
| 2026-11-16 | 170 | 1731 | 116 | 723 | 182 | 743 | 235 | 1979 | 5 | 80 | 6 | 31 | 6 | 23 | 11 |
| Qualified requests, desktop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 423 | 465 | 448 | 414 | 420 | 444 | 486 | 490 | 12 | 15 | 14 | 13 | 14 | 13 | 14 |
| 2026-10-05 | 437 | 459 | 448 | 460 | 467 | 440 | 460 | 454 | 11 | 18 | 9 | 16 | 18 | 14 | 15 |
| 2026-10-12 | 461 | 456 | 429 | 442 | 404 | 429 | 434 | 439 | 11 | 11 | 11 | 15 | 12 | 9 | 13 |
| 2026-10-19 | 375 | 653 | 272 | 497 | 329 | 488 | 398 | 558 | 11 | 22 | 12 | 15 | 14 | 16 | 16 |
| 2026-10-26 | 297 | 669 | 146 | 464 | 248 | 523 | 311 | 769 | 6 | 21 | 4 | 16 | 8 | 21 | 8 |
| 2026-11-02 | 227 | 813 | 136 | 508 | 166 | 424 | 225 | 890 | 4 | 27 | 5 | 20 | 6 | 15 | 6 |
| 2026-11-09 | 219 | 1362 | 155 | 656 | 193 | 642 | 228 | 1541 | 9 | 72 | 7 | 38 | 10 | 35 | 13 |
| 2026-11-16 | 63 | 637 | 32 | 270 | 70 | 304 | 106 | 763 | 2 | 33 | 3 | 13 | 4 | 12 | 6 |
| Qualified requests, mobile |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 745 | 697 | 770 | 684 | 747 | 730 | 753 | 729 | 13 | 15 | 14 | 14 | 21 | 13 | 13 |
| 2026-10-05 | 709 | 729 | 745 | 792 | 766 | 726 | 687 | 788 | 14 | 17 | 11 | 14 | 19 | 14 | 13 |
| 2026-10-12 | 751 | 728 | 760 | 747 | 727 | 734 | 758 | 703 | 14 | 16 | 10 | 14 | 14 | 13 | 15 |
| 2026-10-19 | 575 | 1046 | 392 | 852 | 598 | 842 | 640 | 1019 | 13 | 25 | 8 | 19 | 17 | 17 | 15 |
| 2026-10-26 | 422 | 1161 | 250 | 774 | 379 | 815 | 501 | 1213 | 9 | 29 | 5 | 19 | 8 | 17 | 7 |
| 2026-11-02 | 339 | 1335 | 239 | 852 | 275 | 752 | 401 | 1488 | 6 | 28 | 5 | 20 | 8 | 17 | 8 |
| 2026-11-09 | 338 | 2176 | 235 | 1056 | 349 | 1111 | 434 | 2356 | 10 | 79 | 7 | 33 | 15 | 41 | 12 |
| 2026-11-16 | 107 | 1094 | 84 | 453 | 112 | 439 | 129 | 1216 | 3 | 47 | 3 | 18 | 2 | 11 | 5 |
| Quote requests, all |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 1168 | 1162 | 1218 | 1098 | 1167 | 1174 | 1239 | 1219 | 58 | 83 | 50 | 55 | 60 | 66 | 63 |
| 2026-10-05 | 1146 | 1188 | 1193 | 1252 | 1233 | 1166 | 1147 | 1242 | 56 | 84 | 51 | 71 | 68 | 74 | 69 |
| 2026-10-12 | 1212 | 1184 | 1189 | 1189 | 1131 | 1163 | 1192 | 1142 | 57 | 73 | 46 | 62 | 51 | 59 | 64 |
| 2026-10-19 | 950 | 1699 | 664 | 1349 | 927 | 1330 | 1038 | 1577 | 50 | 119 | 36 | 66 | 50 | 78 | 57 |
| 2026-10-26 | 719 | 1830 | 396 | 1238 | 627 | 1338 | 812 | 1982 | 33 | 134 | 17 | 69 | 32 | 81 | 35 |
| 2026-11-02 | 566 | 2148 | 375 | 1360 | 441 | 1176 | 626 | 2378 | 23 | 158 | 18 | 85 | 22 | 77 | 30 |
| 2026-11-09 | 557 | 3538 | 390 | 1712 | 542 | 1753 | 662 | 3897 | 46 | 377 | 24 | 162 | 46 | 166 | 59 |
| 2026-11-16 | 170 | 1731 | 116 | 723 | 182 | 743 | 235 | 1979 | 13 | 178 | 10 | 69 | 16 | 66 | 27 |
| Quote requests, desktop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 423 | 465 | 448 | 414 | 420 | 444 | 486 | 490 | 23 | 38 | 21 | 25 | 24 | 27 | 32 |
| 2026-10-05 | 437 | 459 | 448 | 460 | 467 | 440 | 460 | 454 | 22 | 38 | 21 | 34 | 30 | 33 | 32 |
| 2026-10-12 | 461 | 456 | 429 | 442 | 404 | 429 | 434 | 439 | 24 | 30 | 19 | 27 | 20 | 25 | 25 |
| 2026-10-19 | 375 | 653 | 272 | 497 | 329 | 488 | 398 | 558 | 21 | 48 | 19 | 29 | 22 | 30 | 25 |
| 2026-10-26 | 297 | 669 | 146 | 464 | 248 | 523 | 311 | 769 | 15 | 53 | 8 | 29 | 16 | 40 | 18 |
| 2026-11-02 | 227 | 813 | 136 | 508 | 166 | 424 | 225 | 890 | 10 | 64 | 8 | 39 | 9 | 29 | 15 |
| 2026-11-09 | 219 | 1362 | 155 | 656 | 193 | 642 | 228 | 1541 | 20 | 164 | 13 | 78 | 18 | 69 | 25 |
| 2026-11-16 | 63 | 637 | 32 | 270 | 70 | 304 | 106 | 763 | 3 | 66 | 4 | 29 | 7 | 29 | 16 |
| Quote requests, mobile |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Visitors K1 | Visitors K2 | Visitors K3 | Visitors K4 | Visitors K5 | Visitors K6 | Visitors K7 | Visitors K8 | Count K1 | Count K2 | Count K3 | Count K4 | Count K5 | Count K6 | Count K7 |
| 2026-09-28 | 745 | 697 | 770 | 684 | 747 | 730 | 753 | 729 | 35 | 45 | 29 | 30 | 36 | 39 | 31 |
| 2026-10-05 | 709 | 729 | 745 | 792 | 766 | 726 | 687 | 788 | 34 | 46 | 30 | 37 | 38 | 41 | 37 |
| 2026-10-12 | 751 | 728 | 760 | 747 | 727 | 734 | 758 | 703 | 33 | 43 | 27 | 35 | 31 | 34 | 39 |
| 2026-10-19 | 575 | 1046 | 392 | 852 | 598 | 842 | 640 | 1019 | 29 | 71 | 17 | 37 | 28 | 48 | 32 |
| 2026-10-26 | 422 | 1161 | 250 | 774 | 379 | 815 | 501 | 1213 | 18 | 81 | 9 | 40 | 16 | 41 | 17 |
| 2026-11-02 | 339 | 1335 | 239 | 852 | 275 | 752 | 401 | 1488 | 13 | 94 | 10 | 46 | 13 | 48 | 15 |

… (20 more rows and more columns in the original file)

**Sheet: Pagewright check**

| Pagewright's +74%, rebuilt and corrected |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Their arithmetic is right. What it counts is not what we decide on, and the page it describes did not run. |   |   |   |   |   |   |   |   |   |   |
| From Pagewright's export | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | All |   |
| Tracked visitors (tag loads) | 6458 | 15909 | 5007 | 9494 | 6173 | 10253 | 6385 | 15651 | 75330 |   |
| Quote requests (every form) | 365 | 1471 | 267 | 743 | 375 | 786 | 441 | 1517 | 5965 |   |
| Rate | 0.0565 | 0.0925 | 0.0533 | 0.0783 | 0.0607 | 0.0767 | 0.0691 | 0.0969 | 0.0792 |   |
| Their element effects | Difference, points | Half |   |   |   |   |   |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 0.0057 | 0.0029 |   |   |   |   |   |   |   |   |
| Hero: build video | 0.0028 | 0.0014 |   |   |   |   |   |   |   |   |
| Form: three fields | 0.0262 | 0.0131 |   |   |   |   |   |   |   |   |
| Price: Kits from \$7,950 | -0.0115 | 0.0057 |   |   |   |   |   |   |   |   |
| Proof: engineer-stamped load badge | 0.0043 | 0.0021 |   |   |   |   |   |   |   |   |
| Predicted rate: average of eight + five halves | 0.0982 |   |   |   |   |   |   |   |   |   |
| Against the current page | 0.7378 |   |   |   |   |   |   |   |   |   |
| The page: new headline, video, three fields, price on request, badge. Not one of K1 to K8. Nearest page that ran is K8 (same, with star reviews in place of the badge). |   |   |   |   |   |   |   |   |   |   |
| Where the +74% goes (K8 stands in from step 2) |   |   |   |   |   |   |   |   |   |   |
| Step | Against current page | What changed |   |   |   |   |   |   |   |   |
| 1. Pagewright prediction | 0.7378 | A page that never ran, all forms, tag loads |   |   |   |   |   |   |   |   |
| 2. Nearest page that ran (K8) | 0.7149 | Same counting, a real page |   |   |   |   |   |   |   |   |
| 3. Count every visitor we sent | 0.5726 | Edge log in place of tag loads. The tag misses visitors on the slow video pages (below) |   |   |   |   |   |   |   |   |
| 4. Drop duplicates and our own tests | 0.5605 | CRM status |   |   |   |   |   |   |   |   |
| 5. Compare inside the same week | 0.3022 | SmartSplit sent K8 almost half its visitors in the two event weeks, when every page did better. K1 got 14% of its visitors then |   |   |   |   |   |   |   |   |
| 6. Count only qualified requests | 0.045 | The measure in the charter |   |   |   |   |   |   |   |   |
| Share of our visitors that the Pagewright tag counted |   |   |   |   |   |   |   |   |   |   |
| Device | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | Video pages | Photo pages |
| desktop | 0.9721 | 0.9734 | 0.9622 | 0.9596 | 0.9621 | 0.9736 | 0.9642 | 0.962 | 0.9618 | 0.9714 |
| mobile | 0.9611 | 0.9577 | 0.8367 | 0.8422 | 0.9572 | 0.9617 | 0.8371 | 0.8371 | 0.8384 | 0.9592 |
| On phones the video file is 7.1 MB and plays on load. Visitors who leave or stall before the tag fires vanish from Pagewright's count, which flatters the video pages. |   |   |   |   |   |   |   |   |   |   |
| Share of each week's visitors sent to each page |   |   |   |   |   |   |   |   |   |   |
| Week starting | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | All visitors | Qualified rate, all pages (to last decided day) |
| 2026-09-28 | 0.1237 | 0.123 | 0.129 | 0.1163 | 0.1236 | 0.1243 | 0.1312 | 0.1291 | 9445 | 0.0238 |
| 2026-10-05 | 0.1198 | 0.1242 | 0.1247 | 0.1309 | 0.1289 | 0.1219 | 0.1199 | 0.1298 | 9567 | 0.0236 |
| 2026-10-12 | 0.1289 | 0.1259 | 0.1265 | 0.1265 | 0.1203 | 0.1237 | 0.1268 | 0.1215 | 9402 | 0.0217 |
| 2026-10-19 | 0.0996 | 0.1782 | 0.0696 | 0.1415 | 0.0972 | 0.1395 | 0.1089 | 0.1654 | 9534 | 0.027 |
| 2026-10-26 | 0.0804 | 0.2047 | 0.0443 | 0.1384 | 0.0701 | 0.1496 | 0.0908 | 0.2217 | 8942 | 0.0249 |
| 2026-11-02 | 0.0624 | 0.2368 | 0.0413 | 0.1499 | 0.0486 | 0.1297 | 0.069 | 0.2622 | 9070 | 0.0252 |
| 2026-11-09 | 0.0427 | 0.2711 | 0.0299 | 0.1312 | 0.0415 | 0.1343 | 0.0507 | 0.2986 | 13051 | 0.0404 |
| 2026-11-16 | 0.0297 | 0.3006 | 0.0193 | 0.1212 | 0.0295 | 0.1209 | 0.0396 | 0.3392 | 12510 | 0.0388 |
| Why short forms did not turn into buyers (CRM, all eight weeks) |   |   |   |   |   |   |   |   |   |   |
| Form | Real requests | Qualified so far | No site details supplied | 21-day close | Ordered so far (deposit) |   |   |   |   |   |
| 7-field | 1402 | 677 | 43 | 66 | 34 |   |   |   |   |   |
| 3-field | 4349 | 1681 | 718 | 300 | 71 |   |   |   |   |   |
| Deposits are too few and too recent to compare pages. They do not suggest short-form buyers are better. |   |   |   |   |   |   |   |   |   |   |
| Other points |   |   |   |   |   |   |   |   |   |   |
| Their 99% compares the highest of eight pages with K1 on forms received. It is not a confidence for the recommended page. |   |   |   |   |   |   |   |   |   |   |
| Their "390 more a week": (9.82% - 5.65%) x average tracked visitors a week |   |   |   |   |   |   |   |   | 392.64 |   |

**Sheet: Past tests**

| What our own past tests say about the same elements |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From test\_log\_2023-2026.xlsx. Two pages, even split, kits page. |   |   |   |   |   |   |   |   |   |   |
| Test | What changed (A to B) | Visitors A | Visitors B | Count A | Count B | Counted | Difference | Low | High | Agrees with fall? |
| T-25-01 | Star reviews to load badge (Feb 10 to Mar 23, 2025) | 45310 | 45262 | 1104 | 1091 | Qualified | -0.0107 | -0.0892 | 0.0745 | No. Fall shows a gain. Direct test found none |
| T-25-01 | Same test | 45310 | 45262 | 2143 | 2129 | Quote requests | -0.0055 | -0.062 | 0.0545 |   |
| T-24-02 | Seven fields to three fields (2024, old site) | 27240 | 27118 | 1171 | 1448 | Quote requests | 0.2421 | 0.1522 | 0.3391 | Yes. Same size of gain in forms |
| T-24-09 | No price to price range table (2024, old site) | 15480 | 15533 | 648 | 561 | Quote requests | -0.1372 | -0.2277 | -0.0361 | Yes. Fewer forms when a price shows |
| T-26-01 | Page order, no real change (Jan 19 to Mar 1, 2026) | 40120 | 40233 | 951 | 917 | Qualified | -0.0385 | -0.1209 | 0.0517 | Used as the winter baseline |
| Visitors in T-25-01, both pages |   | 90572 |   |   |   |   |   |   |   |   |
| T-25-05 (2025, home page, desktop only): video against photo header, kit page visits 31.0% against 30.4%, kept photo. No sign that video helps there either. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Desk load**

| Quote desk load by week, January to April |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Requests = other sources + kits clicks x visitors per click x requests per visitor (with duplicates, because the desk has to call to find out). |   |   |   |   |   |   |   |   |   |   |   |
| Rates from the fall test | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 |   |   |   |
| Requests per visitor, weeks 1 to 6 (no event) | 0.0491 | 0.0734 | 0.0443 | 0.0565 | 0.0525 | 0.0617 | 0.0543 | 0.0669 |   |   |   |
| Requests per visitor, weeks 7 and 8 (event) | 0.085 | 0.1084 | 0.0696 | 0.0985 | 0.0911 | 0.102 | 0.0942 | 0.108 |   |   |   |
| New visitors per paid kits click, weeks 1 to 6 | 0.8072 |   |   |   |   |   |   |   |   |   |   |
| Clyde's forecast as it stands |   |   |   |   |   |   | Extra Google clicks | 0 |   |   |   |
| Week starting | Google kits clicks | Microsoft kits clicks | New visitors | Desk limit | K1 current page for all | K5 for all | Half K1, half K5 | K2 for all | K8 for all (nearest to Pagewright's page) | K5 room left | K8 room left |
| 2027-01-04 | 9060 | 1540 | 8556.57 | 1000 | 660.328 | 689.042 | 674.685 | 867.971 | 812.232 | 310.958 | 187.768 |
| 2027-01-11 | 10690 | 1710 | 10009.6 | 1000 | 731.705 | 765.294 | 748.5 | 974.608 | 909.404 | 234.706 | 90.5963 |
| 2027-01-18 | 11280 | 2020 | 10736.1 | 1000 | 767.393 | 803.421 | 785.407 | 1027.93 | 957.989 | 196.579 | 42.0106 |
| 2027-01-25 | 12230 | 2070 | 11543.3 | 1000 | 807.047 | 845.783 | 826.415 | 1087.17 | 1011.97 | 154.217 | -11.9736 |
| 2027-02-01 | 12900 | 2300 | 12269.8 | 1000 | 842.735 | 883.909 | 863.322 | 1140.49 | 1060.56 | 116.091 | -60.5593 |
| 2027-02-08 | 14090 | 2310 | 13238.5 | 1000 | 890.319 | 934.744 | 912.532 | 1211.58 | 1125.34 | 65.2556 | -125.34 |
| 2027-02-15 | 14700 | 2700 | 14045.7 | 1000 | 929.973 | 977.107 | 953.54 | 1270.82 | 1179.32 | 22.8931 | -179.325 |
| 2027-02-22 | 15300 | 2500 | 14368.6 | 1600 | 1481.87 | 1569.1 | 1525.49 | 1817.35 | 1811.41 | 30.897 | -211.405 |
| 2027-03-01 | 15290 | 2610 | 14449.3 | 1600 | 1488.74 | 1576.46 | 1532.6 | 1826.1 | 1820.12 | 23.5425 | -220.121 |
| 2027-03-08 | 15360 | 2340 | 14287.9 | 1000 | 941.869 | 989.816 | 965.842 | 1288.59 | 1195.52 | 10.1844 | -195.52 |
| 2027-03-15 | 15550 | 2450 | 14530 | 1000 | 953.765 | 1002.52 | 978.145 | 1306.37 | 1211.71 | -2.5243 | -211.715 |
| 2027-03-22 | 15570 | 2530 | 14610.8 | 1000 | 957.73 | 1006.76 | 982.245 | 1312.29 | 1217.11 | -6.7606 | -217.113 |
| 2027-03-29 | 15040 | 2560 | 14207.1 | 1000 | 937.903 | 985.579 | 961.741 | 1282.67 | 1190.12 | 14.4206 | -190.121 |
| With 15% more Google kits clicks from January 25 (broad match) |   |   |   |   |   |   | Extra Google clicks | 0.15 |   |   |   |
| Week starting | Google kits clicks | Microsoft kits clicks | New visitors | Desk limit | K1 current page for all | K5 for all | Half K1, half K5 | K2 for all | K8 for all (nearest to Pagewright's page) | K5 room left | K8 room left |
| 2027-01-04 | 9060 | 1540 | 8556.57 | 1000 | 660.328 | 689.042 | 674.685 | 867.971 | 812.232 | 310.958 | 187.768 |
| 2027-01-11 | 10690 | 1710 | 10009.6 | 1000 | 731.705 | 765.294 | 748.5 | 974.608 | 909.404 | 234.706 | 90.5963 |
| 2027-01-18 | 11280 | 2020 | 10736.1 | 1000 | 767.393 | 803.421 | 785.407 | 1027.93 | 957.989 | 196.579 | 42.0106 |
| 2027-01-25 | 14064.5 | 2070 | 13024.2 | 1000 | 879.791 | 923.497 | 901.644 | 1195.85 | 1111.01 | 76.5028 | -111.007 |
| 2027-02-01 | 14835 | 2300 | 13831.8 | 1000 | 919.465 | 965.881 | 942.673 | 1255.12 | 1165.02 | 34.1192 | -165.019 |
| 2027-02-08 | 16203.5 | 2310 | 14944.5 | 1000 | 974.127 | 1024.28 | 999.202 | 1336.79 | 1239.44 | -24.2775 | -239.436 |
| 2027-02-15 | 16905 | 2700 | 15825.6 | 1000 | 1017.41 | 1070.52 | 1043.96 | 1401.45 | 1298.36 | -70.5161 | -298.36 |
| 2027-02-22 | 17595 | 2500 | 16221.2 | 1600 | 1639.41 | 1737.89 | 1688.65 | 2018.15 | 2011.43 | -137.889 | -411.432 |
| 2027-03-01 | 17583.5 | 2610 | 16300.7 | 1600 | 1646.17 | 1745.13 | 1695.65 | 2026.76 | 2020.02 | -145.133 | -420.017 |
| 2027-03-08 | 17664 | 2340 | 16147.7 | 1000 | 1033.23 | 1087.42 | 1060.32 | 1425.09 | 1319.9 | -87.4187 | -319.899 |
| 2027-03-15 | 17882.5 | 2450 | 16412.9 | 1000 | 1046.26 | 1101.33 | 1073.8 | 1444.55 | 1337.63 | -101.335 | -337.633 |
| 2027-03-22 | 17905.5 | 2530 | 16496 | 1000 | 1050.34 | 1105.7 | 1078.02 | 1450.65 | 1343.19 | -105.698 | -343.193 |
| 2027-03-29 | 17296 | 2560 | 16028.2 | 1000 | 1027.36 | 1081.15 | 1054.26 | 1416.32 | 1311.91 | -81.1491 | -311.91 |
| With 25% more Google kits clicks from January 25 (broad match) |   |   |   |   |   |   | Extra Google clicks | 0.25 |   |   |   |
| Week starting | Google kits clicks | Microsoft kits clicks | New visitors | Desk limit | K1 current page for all | K5 for all | Half K1, half K5 | K2 for all | K8 for all (nearest to Pagewright's page) | K5 room left | K8 room left |
| 2027-01-04 | 9060 | 1540 | 8556.57 | 1000 | 660.328 | 689.042 | 674.685 | 867.971 | 812.232 | 310.958 | 187.768 |
| 2027-01-11 | 10690 | 1710 | 10009.6 | 1000 | 731.705 | 765.294 | 748.5 | 974.608 | 909.404 | 234.706 | 90.5963 |
| 2027-01-18 | 11280 | 2020 | 10736.1 | 1000 | 767.393 | 803.421 | 785.407 | 1027.93 | 957.989 | 196.579 | 42.0106 |
| 2027-01-25 | 15287.5 | 2070 | 14011.4 | 1000 | 928.287 | 975.307 | 951.797 | 1268.3 | 1177.03 | 24.6935 | -177.03 |
| 2027-02-01 | 16125 | 2300 | 14873.1 | 1000 | 970.618 | 1020.53 | 995.573 | 1331.54 | 1234.66 | -20.5284 | -234.658 |
| 2027-02-08 | 17612.5 | 2310 | 16081.9 | 1000 | 1030 | 1083.97 | 1056.98 | 1420.26 | 1315.5 | -83.9662 | -315.5 |
| 2027-02-15 | 18375 | 2700 | 17012.2 | 1000 | 1075.7 | 1132.79 | 1104.24 | 1488.54 | 1377.72 | -132.789 | -377.716 |
| 2027-02-22 | 19125 | 2500 | 17456.2 | 1600 | 1744.44 | 1850.41 | 1797.42 | 2152.01 | 2144.78 | -250.413 | -544.783 |
| 2027-03-01 | 19112.5 | 2610 | 17534.9 | 1600 | 1751.13 | 1857.58 | 1804.36 | 2160.54 | 2153.28 | -257.584 | -553.281 |
| 2027-03-08 | 19200 | 2340 | 17387.6 | 1000 | 1094.14 | 1152.49 | 1123.31 | 1516.09 | 1402.82 | -152.488 | -402.819 |
| 2027-03-15 | 19437.5 | 2450 | 17668.1 | 1000 | 1107.92 | 1167.21 | 1137.56 | 1536.67 | 1421.58 | -167.208 | -421.578 |
| 2027-03-22 | 19462.5 | 2530 | 17752.9 | 1000 | 1112.08 | 1171.66 | 1141.87 | 1542.89 | 1427.25 | -171.656 | -427.247 |
| 2027-03-29 | 18800 | 2560 | 17242.3 | 1000 | 1087 | 1144.86 | 1115.93 | 1505.42 | 1393.1 | -144.862 | -393.102 |
| Red = over the limit. Page 5 for everyone sits right on the limit in March (up to 7 requests over in the weeks of March 15 and 22). No page fits the broad match forecast, not even the current one. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: January test**

| January test: does it fit? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Charter standard: 95% confidence, 80% power, 15% change in qualified requests per visitor. |   |   |   |   |   |   |
| Counted days: first | 2027-01-11 |   |   |   |   |   |
| Counted days: last (day before the spring event) | 2027-02-21 |   |   |   |   |   |
| Last desk decision on a counted request | 2027-03-14 |   |   |   |   |   |
| Budget papers due | 2027-03-18 |   |   |   |   |   |
| Days to spare | 4 |   |   |   |   |   |
| Kits clicks in the six weeks, forecast as it stands | 89000 |   |   |   |   |   |
| New visitors in the six weeks | 71842.9 |   |   |   |   |   |
| New visitors a week, average | 11973.8 |   |   |   |   |   |
| Current page qualified rate | Rate | Visitors needed per page to see 15% | Smallest change seen with 2 pages | with 3 pages | with 4 pages | Where the rate comes from |
| Last winter (used) | 0.0232 | 31451.6 | 0.14 | 0.1728 | 0.2008 | T-26-01, both pages, Jan 19 to Mar 1, 2026 |
| Winter 2025 | 0.0244 | 29971.2 | 0.1366 | 0.1685 | 0.1958 | T-25-01, current page |
| Fall, weeks 1 to 6 (low end) | 0.0215 | 34034.8 | 0.1459 | 0.18 | 0.2092 | K1 before the event |
| Visitors per page | 2 pages | 3 pages | 4 pages |   |   |   |
| Expected | 35921.5 | 23947.6 | 17960.7 |   |   |   |
| Against the highest need above | 0.0554 | -0.2964 | -0.4723 |   |   |   |
| Meets the charter? | Fits | Does not fit | Does not fit |   |   |   |
| Three or four pages would also need a stricter line for each extra comparison, which makes the gap wider. Video and badge each need a page of their own, so they do not fit beside the confirmation. |   |   |   |   |   |   |
| Extending past February 21 does not help: the event changes the mix, and a request after February 25 cannot be decided by noon on March 18. |   |   |   |   |   |   |
| What Page 5 is worth if it holds, at January to February traffic |   |   |   |   |   |   |
| Qualified requests a week, current page for all | 278.361 |   |   |   |   |   |
| Planning gain (marked down, Pages tab) | 0.1483 |   |   |   |   |   |
| Extra qualified requests a week, Page 5 for all | 41.2708 |   |   |   |   |   |
| Gross margin a week, Page 5 for all | 24556.1 |   |   |   |   |   |
| Extra qualified requests a week during the test (half) | 20.6354 |   |   |   |   |   |
| Gross margin a week during the test (half) | 12278.1 |   |   |   |   |   |
| Each element in qualified requests a week (effect % x current page a week) |   |   |   |   |   |   |
| New setting | Best estimate | Low | High |   |   |   |
| Headline: Built for Snow, Wind and Altitude | 5.9137 | -22.0104 | 33.8378 |   |   |   |
| Hero: build video | -16.6784 | -43.4813 | 10.1244 |   |   |   |
| Form: three fields | 5.8341 | -22.086 | 33.7543 |   |   |   |
| Price: Kits from \$7,950 | 20.4657 | -8.1806 | 49.1121 |   |   |   |
| Proof: engineer-stamped load badge | 44.9335 | 15.0728 | 74.7942 |   |   |   |
| Badge, 2025 direct test | -2.9861 | -24.8305 | 20.7405 |   |   |   |
| Next test: badge against reviews on the page that wins |   |   |   |   |   |   |
| First clean Monday after the March 18 answer | 2027-03-22 |   |   |   |   |   |
| Visitors in six weeks, if April holds at the late March forecast | 86453.7 |   |   |   |   |   |
| Visitors per page | 43226.8 |   |   |   |   |   |
| Meets the charter? | Fits |   |   |   |   |   |
| Last counted day | 2027-05-02 |   |   |   |   |   |
| Last desk decision | 2027-05-23 |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Each line compares two sources that should agree. |   |   |   |   |
| Check | This workbook | Should be | Result | Note |
| CRM rows | 5988 | 5988 | OK | CRM export row count |
| CRM rows with a page = Pagewright quote requests | 5965 | 5965 | OK | Same forms in both systems |
| Rows with no page (visitor blocked the cookie), left out | 23 | 23 | OK | All saw the current page with seven fields |
| Tracked visitors in readout | 75330 | 75330 | OK | Pagewright readout, page 2 |
| New visitors in edge log | 81521 | 81521 | OK | Nothing lost in the SUMIFS |
| Real requests + duplicates + tests + no page = all rows | 5988 | 5988 | OK |   |
| Requests still open on or before the last decided day | 0 | 0 | OK | Why the cut is Nov 18 |
| Requests still open after it | 75 | 75 | OK | Nov 19 to 22 |
| Pagewright predicted rate | 0.0982 | 0.0982 | OK | Their number rebuilt |
| Pagewright rise | 0.74 | 0.74 | OK | Their number rebuilt |
| Even split in weeks 1 to 3: p value (above 0.01 is fine) | 0.9113 |   | OK | Edge assignment was fair until SmartSplit |
| Clicks routed at the edge / paid kits clicks | 0.979 |   | OK | Close. The gap is normal loss between ad platform and server |
| Same answer by a different method (Poisson regression with a term for each week, run outside Excel, typed in) |   |   |   |   |
| Result | This workbook | Regression | Result |   |
| K5 against K1, qualified | 0.3268 | 0.331 | OK |   |
| K8 against K1, qualified | 0.045 | 0.027 | OK |   |
| Headline | 0.0212 | 0.03 | OK |   |
| Video | -0.0599 | -0.065 | OK |   |
| Form | 0.021 | 0.032 | OK |   |
| Price | 0.0735 | 0.06 | OK |   |
| Badge | 0.1614 | 0.165 | OK |   |
| Known limits |   |   |   |   |
| A visitor is counted once, in the week of the first click. A request from someone who came back later counts in the later week. SmartSplit cut new visitors to K1 and K5 alike, so it should not favor one over the other. Weeks 1 to 3 alone, before SmartSplit, give the same top three. |   |   |   |   |
| Four requests came in between 06:58 and 07:51 on September 28, before the 08:00 start in the Pagewright log. They carry a page, so they are kept. |   |   |   |   |
| In the two event weeks the desk took more than 1,000 requests a week. Weeks 1 to 6 alone, under the limit, give the same answer for K5 and K8. |   |   |   |   |
| The fall test was not sized to the charter standard for eight pages. It can pick a candidate. It cannot confirm one. |   |   |   |   |

… (5 more sheets in the original file: Raw CRM, Raw Edge log, Raw Pagewright, Raw Paid search, Raw Forecast)

## Memo\_Teresa\_kits\_page.docx

[Open the file](output/Memo_Teresa_kits_page.docx) · Word document, 215 KB

**To:** Teresa Lindqvist **From:** Austin Garza **Copy:** Judith Welch **Date:** December 12, 2026

[TABLE]

#### The +74% is not coming

Pagewright's 74% is a forecast for a page that never ran. It also counts every form sent in, whether or not the person can buy. Corrected one step at a time:

| **Against the current page**                                                                                           | **Gain** |
|------------------------------------------------------------------------------------------------------------------------|----------|
| Pagewright's forecast for the page it recommends                                                                       | +74%     |
| The closest page that really ran (it has star reviews instead of the badge)                                            | +71%     |
| Count every visitor we sent, and drop repeats and our own test entries                                                 | +56%     |
| Compare the same weeks. Their system sent this page more visitors during the November sale, when every page did better | +30%     |
| **Count only qualified requests**                                                                                      | **+5%**  |

That last 5% is too small to tell from zero. The short form on that page brings in more names, not more buyers. The desk still has to call every one, and that page would put them over their limit from the week of January 25. When that happened in March 2025, the share they qualified fell by about a fifth. Page 5 fits, but only just: in late March it sits right on the limit of 1,000.

**Quote requests a week if every paid visitor saw the page, against what the desk can handle**

(picture: Line chart of weekly quote requests against desk limit, January 11 to March 29)

#### What each element is worth

Qualified requests are per week, against about 280 from the current page. Each is worth \$595 in gross margin. The range in brackets is where the true figure very likely sits.

[TABLE]

Do not add these up. They overlap, which is why we are choosing a page that ran and not the five best parts.

#### What I need from you

**1. A yes to Page 5 for half of paid visitors from January 11.** If everyone saw it from day one, we might gain another 20 qualified requests a week until March. We would then never know whether the page or the season did it.

**2. A yes to holding the Google ads change planned for January 25 until May.** It brings 15% to 25% more Google clicks on kits. The desk would go over its limit from mid-February at the latest, even on the current page. The two new hires are not ready to work alone until May.

## Test\_spec\_kits\_page\_January\_2027.docx

[Open the file](output/Test_spec_kits_page_January_2027.docx) · Word document, 147 KB

**To:** Floyd Wang **Copy:** Clyde Holmes, Samantha Carroll **From:** Austin Garza **Date:** December 12, 2026 **Test:** T-27-01

**The question: does Page 5 (K5 from the fall) bring in more qualified quote requests per visitor than the current page (K1)?** Two pages, half the paid visitors each, from Monday, January 11. Floyd, if anything here is unclear, ask me before you leave on the 18th.

| **Date**             | **What happens**                                                                  | **Who**           |
|----------------------|-----------------------------------------------------------------------------------|-------------------|
| Jan 4 to 8           | Build and check both pages and the split. Finished Friday, January 8              | Floyd             |
| Mon Jan 11, 08:00 MT | Live. Counting starts                                                             | Floyd             |
| Mon Feb 1, 00:00 MT  | Page 5 price line changes to **Kits from \$8,290** (new price list). Log the time | Floyd             |
| Sun Feb 21, 23:59 MT | Counting stops. **The split stays on**, 50/50, until the decision                 | Nobody touches it |
| Feb 22 to Mar 7      | Spring event banner, the same on both pages. These visitors are not counted       | Floyd             |
| Sun Mar 14           | Desk has decided every counted request (21 days)                                  | Samantha          |
| Mon Mar 15           | CRM pull. Result written up March 16 and 17                                       | Isabella, Austin  |
| Thu Mar 18, noon     | Answer goes in with the budget papers                                             | Austin            |
| Mon Mar 22           | Winning page goes to everyone                                                     | Floyd             |

#### 1. Build (Floyd)

[TABLE]

- **Fix the weights at 50/50 in our own config.** Disconnect Pagewright's SmartSplit from the edge server. In the fall it turned itself on after 21 days and moved the traffic, which cost us a clean read.

- **Take the Pagewright tag off both pages.** It missed 16% of phone visitors on the video pages. We count from our own log.

- **Labels and log.** Write K1 or K5 to the CRM Page field. Keep the fall log format: date, page, device, campaign, clicks_routed, new_visitors.

##### Check before you call it done, January 8

- Both pages load on desktop and phone, and take about the same time.

- 200 new test visits split roughly evenly (80 to 120 each is fine). A repeat visit gets the same page. A fall cookie is ignored.

- A test form from each page reaches the CRM with the right Page label and all seven fields. Mark these as Test.

- Organic, brand and email visitors get the current page.

- The February 1 price change is ready, and you can send everyone to the current page in one step.

#### 2. Leave alone from January 11 to March 22

- **Floyd:** nothing on /kits except the February 1 price and the event banner. The March 10 menu change is on /store only, so it can go ahead.

- **Clyde:** hold the January 25 move to broad match and Maximize conversions until May, then agree the date with Samantha. It brings in different visitors halfway through the test. With it, the desk goes over its limit between February 8 and 15, even at 50/50. Keep bids, match types and landing page as they are. **Teresa has been asked to approve this.** If she says no, the test is still fair because both pages get the same visitors. Log the date, and warn Samantha.

- **Samantha:** work requests from both pages the same way and in the order they arrive. Decide each within 21 days. Both pages use the seven-field form, so this test brings no extra second calls.

- **Everyone:** no early winner. I will not share results by page before March 15.

#### 3. What we expect each week

| **Week of**                       | **Jan 11** | **Jan 18** | **Jan 25** | **Feb 1** | **Feb 8** | **Feb 15** | **Feb 22** | **Mar 1** | **Mar 8** | **Mar 15** |
|-----------------------------------|------------|------------|------------|-----------|-----------|------------|------------|-----------|-----------|------------|
| New visitors, each page           | 5,000      | 5,400      | 5,800      | 6,100     | 6,600     | 7,000      | 7,200      | 7,200     | 7,100     | 7,300      |
| Requests on the desk, all sources | 750        | 790        | 830        | 860       | 910       | 950        | 1,530      | 1,530     | 970       | 980        |
| Desk limit                        | 1,000      | 1,000      | 1,000      | 1,000     | 1,000     | 1,000      | 1,600      | 1,600     | 1,000     | 1,000      |

Every Monday I check three things:

- **The split.** Each page should get between 48.5% and 51.5% of the week's new visitors. Outside that, something is broken. Floyd and I find it before anything else happens.

- **The visitor count.** If the running total on February 1 is more than 5% under plan, Clyde and I look at adding budget inside the same campaigns.

- **The desk.** If requests pass the limit two weeks running, Samantha, Clyde and I cut clicks. We do not touch the split.

If a page breaks, send everyone to the current page, log the time and call me.

#### 4. How we count and decide

**Measure:** qualified requests divided by new visitors, January 11 to February 21. Visitors come from our edge log and Qualified from the CRM. Duplicates, our own tests and requests with no page are left out. The February 1 price change touches Page 5 only, so I will also show the result before and after it.

**Size:** we expect about 35,900 visitors per page. To see a 15% change at the charter standard (95% confidence, 80% power) we need 31,500 at last winter's qualified rate, or 34,000 at this fall's. It fits with little to spare. We cannot run longer: the event starts February 22, and requests after February 25 cannot be decided in time.

| **Result**                                             | **What we do on March 22**                                                                                                                  |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Page 5 is ahead, and the whole 95% range is above zero | Page 5 goes to everyone. If the gain is under the charter's 15%, I still recommend it, since it is built and adds few calls. Judith decides |
| Anything else                                          | The current page goes to everyone. Page 5 comes down                                                                                        |

#### 5. Why video and the badge are not in this round

Each would need a page of its own. Four pages would get about 18,000 visitors each, which could only show a change of 20% or more. The charter does not allow that test.

- **Video: closed.** The fall result was 6% fewer qualified requests (range -16% to +4%), and 14% fewer on phones. A 15% gain is ruled out. The photo stays.

- **Badge: next.** It did nothing when tested alone in 2025 (-1%, range -9% to +7%) but looked good in the fall, where it cannot be separated from the headline and form working together. If Page 5 wins, test it with the badge against it with star reviews, March 22 to May 2, about 43,000 visitors each. If Page 5 loses, the 2025 result stands and the reviews stay.
