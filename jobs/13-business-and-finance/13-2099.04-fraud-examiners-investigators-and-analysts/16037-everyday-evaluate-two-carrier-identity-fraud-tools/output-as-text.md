# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## carrier\_tool\_backtest\_workbook.xlsx

[Open the file](output/carrier_tool_backtest_workbook.xlsx) · Excel workbook, 461 KB

**Sheet: Summary**

| Carrier identity tool: results against the pass marks |   |   |   |
|---|---|---|---|
| First-half 2026 back-test. Everything here is a formula. Change the yellow cells on Inputs and this page moves. |   |   |   |
|   | Dockmark Verify | Pellam CarrierScore | Pass mark |
| Cut-off used | 71 | 700 | Set on Inputs |
| 1. Must requirements not met | 0 | 1 | None |
| 2. New catches, of 42 | 25 | 14 | 21 |
| 3. New holds per business day | 10.685 | 11.1654 | 12 |
| 4a. Share of tenders scored | 0.9957 | 0.9655 | 0.95 |
| 4b. Responses back within 5 seconds | 0.9793 | 1 | 95% |
| 5. Year one net, after vendor cost | 213208 | 18421.6 | Above zero |
| Result | Passes all five | Does not pass |   |
| Cut-offs that meet marks 2, 3 and 5 together | 4 | 0 | See Cut-offs, green rows |
| Vendor cost, year one | 56697 | 46008 |   |
| Vendor cost, three years | 158952 | 135933 |   |
| Net over three years | 650763 | 57355.4 |   |
| Where to look |   |   |   |
| Inputs | Cut-offs, assumptions and prices. Start here to change anything. |   |   |
| Cut-offs | Both tools at every cut-off around the vendor suggestion, with a chart. |   |   |
| Fraud types | Caught and missed by type. |   |   |
| Who gets held | Clean loads held, by authority age and fleet size. |   |   |
| First-load split | Whether regular carriers need the same cut-off. |   |   |
| Cost and return | Three-year prices, savings and net. |   |   |
| What if | How the answer holds up when the assumptions move. |   |   |
| Fraud cases, Open loads | Every fraud with both scores, and the nine loads still open. |   |   |
| Pellam report dates | Which customer-report points came off, and why. |   |   |
| Requirements | Each vendor answer and how we read it. |   |   |
| Method and checks | Counting rules and data checks. |   |   |
| Loads | All 1,909 loads. The other tabs count from here. |   |   |

**Sheet: Inputs**

| Inputs you can change |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Source is in the last column. |   |   |   |
| Cut-off and test settings | Dockmark | Pellam | Where it comes from |
| Hold at this score and above | 71 | 700 | Dockmark: recommended. Pellam: lowest round cut-off that stays inside the desk limit. Vendors suggest 75 and 650. |
| Pass marks and volumes | Value |   | Where it comes from |
| Frauds the checklist did not hold | 42 |   | Counted from Loads |
| New catches needed (half of those) | 21 |   | Plan, mark 2 |
| Most new holds per business day | 12 |   | Plan, mark 3 |
| Lowest share of tenders scored | 0.95 |   | Plan, mark 4 |
| Response time limit (ms), for 95% of responses | 5000 |   | Plan, mark 4 |
| Business days in the first half | 127 |   | Plan, section 2 |
| First halves in a year | 2 |   | Plan, section 2 (44,210 tenders a year) |
| Loads each clean load in the file stands for | 12 |   | Plan, section 3. Sample was 1 in 12 |
| Tenders in the first half | 22105 |   | Plan, section 2 |
| Dollar assumptions | Value |   | Where it comes from |
| Share of flagged fraud we actually stop | 0.9 |   | Plan, section 5. Checklist held 22, 20 were stopped |
| Desk minutes per new hold | 15 |   | Plan, section 5. May time study |
| Desk cost per hour | 38 |   | Plan, section 5. Finance, loaded |
| Good carriers who walk when held | 0.08 |   | Plan, section 5. Checklist holds, first half |
| Extra cost to re-cover a load | 185 |   | Plan, section 5. Average, first half |
| Dockmark prices (Q-20418, September 4, 2026) | Value |   | Note |
| Platform, per year | 21600 |   | Includes the first 15,000 checks |
| Checks included | 15000 |   |   |
| Per check, 15,001 to 40,000 | 0.85 |   |   |
| Per check, over 40,000 | 0.7 |   |   |
| Upper end of the first price band | 40000 |   |   |
| Single sign-on, per year | 2400 |   | Needed for Must R04 |
| BrokerDeck connector, one time | 8500 |   | Needed for Musts R01 and R02 |
| Rise at each renewal | 0.04 |   | All recurring and per-check prices |
| Checks per year | 44210 |   | Every tender counted as a billed check. Timeouts and unscored loads are not billed, so this is slightly high |
| Extra checks for remit changes, per year | 0 |   | R11: each remit re-check is a billed check. Volume not in the folder. See What if |
| Pellam prices (PC-2026-0873, September 2, 2026) | Value |   | Note |
| CarrierScore Tier 3, per year | 38400 |   | Up to 50,000 loads a year |
| Private Data option, per year | 4608 |   | Needed for Must R16 |
| Implementation, one time | 3000 |   |   |
| Rise at each anniversary | 0.03 |   | 36-month term |

**Sheet: Cut-offs**

| Every cut-off tested, both tools |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Every mark" = new catches, holds per day and year-one payback all met at the same cut-off (marks 2, 3 and 5). Clean loads count 12 each. Open loads are out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dockmark Verify (vendor suggests 75). Green rows meet every mark. Bold row is the cut-off on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut-off | All frauds flagged (of 64) | New catches (of 42) | Net loss on new catches | Clean loads newly held | All new holds | New holds per day | False alarm rate, all clean loads | Return per year before vendor cost | Year one net | Catches: at least half | Desk limit | Pays in year one | Every mark |
| 60 | 46 | 29 | 196975 | 2436 | 2465 | 19.4094 | 0.1182 | 235614 | 178917 | Yes | No | Yes | - |
| 61 | 46 | 29 | 196975 | 2328 | 2357 | 18.5591 | 0.1122 | 240863 | 184166 | Yes | No | Yes | - |
| 62 | 45 | 28 | 196300 | 2232 | 2260 | 17.7953 | 0.1073 | 244333 | 187636 | Yes | No | Yes | - |
| 63 | 45 | 28 | 196300 | 2148 | 2176 | 17.1339 | 0.1029 | 248415 | 191718 | Yes | No | Yes | - |
| 64 | 44 | 28 | 196300 | 2040 | 2068 | 16.2835 | 0.098 | 253664 | 196967 | Yes | No | Yes | - |
| 65 | 44 | 28 | 196300 | 1956 | 1984 | 15.622 | 0.0942 | 257746 | 201049 | Yes | No | Yes | - |
| 66 | 44 | 28 | 196300 | 1836 | 1864 | 14.6772 | 0.0888 | 263578 | 206881 | Yes | No | Yes | - |
| 67 | 42 | 26 | 188425 | 1728 | 1754 | 13.811 | 0.0833 | 254690 | 197993 | Yes | No | Yes | - |
| 68 | 42 | 26 | 188425 | 1632 | 1658 | 13.0551 | 0.0784 | 259356 | 202659 | Yes | No | Yes | - |
| 69 | 41 | 25 | 186175 | 1524 | 1549 | 12.1969 | 0.073 | 260574 | 203877 | Yes | No | Yes | - |
| 70 | 40 | 25 | 186175 | 1416 | 1441 | 11.3465 | 0.0681 | 265822 | 209125 | Yes | Yes | Yes | PASS |
| 71 | 39 | 25 | 186175 | 1332 | 1357 | 10.685 | 0.0637 | 269905 | 213208 | Yes | Yes | Yes | PASS |
| 72 | 36 | 23 | 182050 | 1248 | 1271 | 10.0079 | 0.0594 | 266600 | 209903 | Yes | Yes | Yes | PASS |
| 73 | 34 | 21 | 168750 | 1152 | 1173 | 9.2362 | 0.055 | 247364 | 190667 | Yes | Yes | Yes | PASS |
| 74 | 31 | 19 | 161200 | 1068 | 1087 | 8.5591 | 0.0507 | 237894 | 181197 | No | Yes | Yes | - |
| 75 | 30 | 19 | 161200 | 960 | 979 | 7.7087 | 0.0458 | 243143 | 186446 | No | Yes | Yes | - |
| 76 | 30 | 19 | 161200 | 888 | 907 | 7.1417 | 0.0425 | 246642 | 189945 | No | Yes | Yes | - |
| 77 | 28 | 18 | 158500 | 816 | 834 | 6.5669 | 0.0392 | 245300 | 188603 | No | Yes | Yes | - |
| 78 | 24 | 15 | 136350 | 744 | 759 | 5.9764 | 0.0359 | 208987 | 152290 | No | Yes | Yes | - |
| 79 | 22 | 13 | 130950 | 672 | 685 | 5.3937 | 0.0327 | 202804 | 146107 | No | Yes | Yes | - |
| 80 | 19 | 11 | 120350 | 636 | 647 | 5.0945 | 0.03 | 185511 | 128814 | No | Yes | Yes | - |
| 81 | 17 | 10 | 115450 | 564 | 574 | 4.5197 | 0.0267 | 180210 | 123513 | No | Yes | Yes | - |
| 82 | 15 | 9 | 110250 | 492 | 501 | 3.9449 | 0.0234 | 174368 | 117671 | No | Yes | Yes | - |
| 83 | 13 | 8 | 106800 | 432 | 440 | 3.4646 | 0.0202 | 171093 | 114396 | No | Yes | Yes | - |
| 84 | 11 | 7 | 100400 | 360 | 367 | 2.8898 | 0.0169 | 163091 | 106394 | No | Yes | Yes | - |
| 85 | 9 | 6 | 87650 | 312 | 318 | 2.5039 | 0.0142 | 142493 | 85795.8 | No | Yes | Yes | - |
| Pellam CarrierScore, points from later-dated reports taken off (vendor suggests 650). This is the version that counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut-off | All frauds flagged (of 64) | New catches (of 42) | Net loss on new catches | Clean loads newly held | All new holds | New holds per day | False alarm rate, all clean loads | Return per year before vendor cost | Year one net | Catches: at least half | Desk limit | Pays in year one | Every mark |
| 600 | 39 | 25 | 139575 | 2628 | 2653 | 20.8898 | 0.1253 | 123039 | 77031.2 | Yes | No | Yes | - |
| 610 | 38 | 24 | 136700 | 2520 | 2544 | 20.0315 | 0.1204 | 123132 | 77124 | Yes | No | Yes | - |
| 620 | 34 | 23 | 118200 | 2400 | 2423 | 19.0787 | 0.1149 | 95683 | 49675 | Yes | No | Yes | - |
| 630 | 33 | 22 | 114400 | 2292 | 2314 | 18.2205 | 0.11 | 94110.8 | 48102.8 | Yes | No | Yes | - |
| 640 | 33 | 22 | 114400 | 2184 | 2206 | 17.3701 | 0.1046 | 99359.6 | 53351.6 | Yes | No | Yes | - |
| 650 | 31 | 21 | 110450 | 2076 | 2097 | 16.5118 | 0.0997 | 97517.4 | 51509.4 | Yes | No | Yes | - |
| 660 | 28 | 19 | 95450 | 1944 | 1963 | 15.4567 | 0.0931 | 76970.6 | 30962.6 | No | No | Yes | - |
| 670 | 25 | 16 | 75050 | 1824 | 1840 | 14.4882 | 0.0871 | 46139.6 | 131.6 | No | No | Yes | - |
| 680 | 24 | 15 | 75050 | 1680 | 1695 | 13.3465 | 0.0801 | 53157 | 7149 | No | No | Yes | - |
| 690 | 23 | 15 | 75050 | 1536 | 1551 | 12.2126 | 0.0735 | 60155.4 | 14147.4 | No | No | Yes | - |
| 700 | 20 | 14 | 73850 | 1404 | 1418 | 11.1654 | 0.0675 | 64429.6 | 18421.6 | No | Yes | Yes | - |
| 710 | 14 | 10 | 38600 | 1308 | 1318 | 10.378 | 0.0626 | 5721.2 | -40286.8 | No | Yes | No | - |
| 720 | 11 | 8 | 30200 | 1224 | 1232 | 9.7008 | 0.0583 | -5278.4 | -51286.4 | No | Yes | No | - |
| 730 | 8 | 6 | 24725 | 1128 | 1134 | 8.9291 | 0.0539 | -10429.8 | -56437.8 | No | Yes | No | - |
| 740 | 5 | 4 | 12675 | 1056 | 1060 | 8.3465 | 0.0501 | -28582.6 | -74590.6 | No | Yes | No | - |
| 750 | 3 | 3 | 8525 | 960 | 963 | 7.5827 | 0.0458 | -31368 | -77376 | No | Yes | No | - |
| Pellam CarrierScore exactly as sent, later-dated reports left in. NOT a fair reading. Shown so you can see what the dates do. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut-off | All frauds flagged (of 64) | New catches (of 42) | Net loss on new catches | Clean loads newly held | All new holds | New holds per day | False alarm rate, all clean loads | Return per year before vendor cost | Year one net | Catches: at least half | Desk limit | Pays in year one | Every mark |
| 600 | 51 | 35 | 199500 | 2676 | 2711 | 21.3465 | 0.1275 | 228381 | 182373 | Yes | No | Yes | - |
| 610 | 51 | 35 | 199500 | 2556 | 2591 | 20.4016 | 0.122 | 234213 | 188205 | Yes | No | Yes | - |
| 620 | 49 | 35 | 199500 | 2436 | 2471 | 19.4567 | 0.1166 | 240045 | 194037 | Yes | No | Yes | - |
| 630 | 48 | 34 | 195650 | 2328 | 2362 | 18.5984 | 0.1117 | 238383 | 192375 | Yes | No | Yes | - |
| 640 | 47 | 34 | 195650 | 2220 | 2254 | 17.748 | 0.1062 | 243632 | 197624 | Yes | No | Yes | - |
| 650 | 46 | 34 | 195650 | 2112 | 2146 | 16.8976 | 0.1013 | 248881 | 202873 | Yes | No | Yes | - |
| 660 | 44 | 33 | 193400 | 1980 | 2013 | 15.8504 | 0.0948 | 251265 | 205257 | Yes | No | Yes | - |
| 670 | 42 | 31 | 189250 | 1860 | 1891 | 14.8898 | 0.0888 | 249665 | 203657 | Yes | No | Yes | - |
| 680 | 41 | 30 | 189250 | 1728 | 1758 | 13.8425 | 0.0822 | 256099 | 210091 | Yes | No | Yes | - |
| 690 | 40 | 30 | 189250 | 1572 | 1602 | 12.6142 | 0.0752 | 263681 | 217673 | Yes | No | Yes | - |

… (6 more rows in the original file)

(1 chart on this sheet)

**Sheet: Fraud types**

| What each tool catches and misses, by type of fraud |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| At the cut-offs set on Inputs. 64 confirmed frauds. "New catch" = tool flagged it and our checklist had not held it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Today |   |   |   | Dockmark |   |   |   |   | Pellam, date-corrected |   |   |   |   |
| Type of fraud | Confirmed | Checklist held | Not held | Net loss, not held | New catches | Net loss on new catches | Missed by both checklist and tool | Net loss missed | Share of unheld loss caught | New catches | Net loss on new catches | Missed by both checklist and tool | Net loss missed | Share of unheld loss caught |
| Double brokering | 27 | 8 | 19 | 59525 | 8 | 33525 | 11 | 26000 | 0.5632 | 9 | 31300 | 10 | 28225 | 0.5258 |
| Fictitious pickup | 14 | 5 | 9 | 153450 | 7 | 122250 | 2 | 31200 | 0.7967 | 2 | 33900 | 7 | 119550 | 0.2209 |
| Payment redirect | 11 | 4 | 7 | 30150 | 6 | 26050 | 1 | 4100 | 0.864 | 1 | 2950 | 6 | 27200 | 0.0978 |
| Fuel advance | 9 | 4 | 5 | 5450 | 4 | 4350 | 1 | 1100 | 0.7982 | 1 | 900 | 4 | 4550 | 0.1651 |
| Hostage load | 3 | 1 | 2 | 8300 | 0 | 0 | 2 | 8300 | 0 | 1 | 4800 | 1 | 3500 | 0.5783 |
| Total | 64 | 22 | 42 | 256875 | 25 | 186175 | 17 | 70700 | 0.7248 | 14 | 73850 | 28 | 183025 | 0.2875 |
| The checklist held 22. Two of those were released and still cost us \$19,350 (WF26-112271 and WF26-114184). That loss is not credited to either tool. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If we ran both tools together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New catches | 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New holds per day | 21.2362 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net loss on new catches | 216250 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Who gets held**

| Clean loads held by mistake |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| At the cut-offs set on Inputs. Each clean load in the sample stands for 12. No pass mark on this. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Clean loads |   |   | Dockmark |   |   |   |   | Pellam, date-corrected |   |   |   |
| Carrier group | In the half (est.) | Checklist holds today | Checklist rate | False alarm rate (all flagged) | New holds in the half | New holds, share of group | Held by checklist or tool | New holds, per year | False alarm rate (all flagged) | New holds in the half | New holds, share of group | Held by checklist or tool |
| All clean loads | 22032 | 708 | 0.0321 | 0.0637 | 1332 | 0.0605 | 0.0926 | 2664 | 0.0675 | 1404 | 0.0637 | 0.0959 |
| Authority under 365 days | 1980 | 180 | 0.0909 | 0.2424 | 444 | 0.2242 | 0.3152 | 888 | 0.2121 | 372 | 0.1879 | 0.2788 |
| Authority 365 days or more | 20052 | 528 | 0.0263 | 0.0461 | 888 | 0.0443 | 0.0706 | 1776 | 0.0533 | 1032 | 0.0515 | 0.0778 |
| 1 to 5 trucks | 11028 | 444 | 0.0403 | 0.0925 | 948 | 0.086 | 0.1262 | 1896 | 0.1164 | 1200 | 0.1088 | 0.1491 |
| 6 or more trucks | 11004 | 264 | 0.024 | 0.0349 | 384 | 0.0349 | 0.0589 | 768 | 0.0185 | 204 | 0.0185 | 0.0425 |
| Under 365 days and 1 to 5 trucks | 1884 | 144 | 0.0764 | 0.2357 | 408 | 0.2166 | 0.293 | 816 | 0.2229 | 372 | 0.1975 | 0.2739 |
| First load with us | 1032 | 156 | 0.1512 | 0.1395 | 108 | 0.1047 | 0.2558 | 216 | 0.093 | 72 | 0.0698 | 0.2209 |
| Has run for us before | 21000 | 552 | 0.0263 | 0.06 | 1224 | 0.0583 | 0.0846 | 2448 | 0.0663 | 1332 | 0.0634 | 0.0897 |
| No score from Pellam (THIN FILE) |   |   |   |   |   |   |   |   |   |   |   |   |
| Authority under 365 days | 0.1818 |   |   |   |   |   |   |   |   |   |   |   |
| Authority 365 days or more | 0.0197 |   |   |   |   |   |   |   |   |   |   |   |
| 1 to 5 trucks | 0.0457 |   |   |   |   |   |   |   |   |   |   |   |
| 6 or more trucks | 0.0229 |   |   |   |   |   |   |   |   |   |   |   |
| Under 365 days and 1 to 5 trucks | 0.172 |   |   |   |   |   |   |   |   |   |   |   |
| One carrier, one complaint: C47732 on Pellam |   |   |   |   |   |   |   |   |   |   |   |   |
| Three trucks, about nine years of authority, 11 clean loads in the sample (about 130 in the half). Another Pellam customer reported it on March 19, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Tender date | Outcome | Pellam as sent | Report points | Report was live? | Score that counts | Score without the report | Dockmark score |   |   |   |   |
| WF26-100610 | 2026-01-05 | CLEAN | 769 | 200 | No | 569 | 569 | 27 |   |   |   |   |
| WF26-100954 | 2026-01-07 | CLEAN | 604 | 200 | No | 404 | 404 | 28 |   |   |   |   |
| WF26-101130 | 2026-01-08 | CLEAN | 738 | 200 | No | 538 | 538 | 59 |   |   |   |   |
| WF26-101302 | 2026-01-09 | CLEAN | 959 | 200 | No | 759 | 759 | 3 |   |   |   |   |
| WF26-102873 | 2026-01-22 | CLEAN | 985 | 200 | No | 785 | 785 | 26 |   |   |   |   |
| WF26-104948 | 2026-02-09 | CLEAN | 875 | 200 | No | 675 | 675 | 32 |   |   |   |   |
| WF26-108256 | 2026-03-06 | CLEAN | 949 | 200 | No | 749 | 749 | 22 |   |   |   |   |
| WF26-115566 | 2026-05-05 | CLEAN | 672 | 200 | Yes | 672 | 472 | 31 |   |   |   |   |
| WF26-118886 | 2026-06-02 | CLEAN | 725 | 200 | Yes | 725 | 525 | 21 |   |   |   |   |
| WF26-119914 | 2026-06-10 | CLEAN | 754 | 200 | Yes | 754 | 554 | 28 |   |   |   |   |
| WF26-122367 | 2026-06-30 | CLEAN | 863 | 200 | Yes | 863 | 663 | 21 |   |   |   |   |

**Sheet: First-load split**

| Could we hold fewer of our regular carriers? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A different cut-off for a carrier's first load with us and for carriers who have already run for us. Dockmark scores. Found after the fact, so test it live before relying on it. |   |   |   |   |   |   |   |   |
| Where the new Dockmark holds land | New catches | Net loss on new catches | Clean loads newly held | New holds per fraud caught |   |   |   |   |
| First load with us | 14 | 149225 | 108 | 8.7143 |   |   |   |   |
| Has run for us before | 11 | 36950 | 1224 | 112.273 |   |   |   |   |
| Total | 25 | 186175 | 1332 | 54.28 |   |   |   |   |
| Option | Cut-off, first load | Cut-off, has run before | New catches | Net loss on new catches | Clean loads newly held | New holds per day | Return per year before vendor cost | Every mark? |
| One cut-off for everyone (recommended now) | 71 | 71 | 25 | 186175 | 1332 | 10.685 | 269905 | PASS |
| Raise regulars to 75 | 71 | 75 | 21 | 176400 | 984 | 7.9134 | 269299 | PASS |
| Raise regulars to 80 | 71 | 80 | 18 | 169625 | 696 | 5.622 | 271157 | No |
| Hold first loads only | 71 | 101 | 14 | 149225 | 108 | 0.9606 | 263090 | No |
| Your own | 71 | 78 | 19 | 170825 | 792 | 6.3858 | 268633 | No |
| 101 means never hold. Dockmark's answer on R07 lists rule sets by lane, commodity and cargo value. It does not list first load, so ask before counting on this. |   |   |   |   |   |   |   |   |
| The splits were chosen by looking at the same loads they are measured on, so live results will probably be a little worse. |   |   |   |   |   |   |   |   |

**Sheet: Cost and return**

| Cost, return and three-year view |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices from quotes Q-20418 and PC-2026-0873. Before tax. Savings held flat at first-half volume x 2. |   |   |   |   |   |
| Vendor cost | Year 1 | Year 2 | Year 3 | Three years | Not in these figures |
| Dockmark Verify |   |   |   |   | Sales tax |
| Platform | 21600 | 22464 | 23362.6 | 67426.6 | Our own IT time to connect and test (Terry to size) |
| Checks over the 15,000 included | 24197 | 25164.9 | 26171.5 | 75533.4 | Remit-change re-checks, billed per check |
| Single sign-on | 2400 | 2496 | 2595.84 | 7491.84 | Lasting loss of a carrier's capacity. The \$185 covers one re-cover only |
| BrokerDeck connector | 8500 | 0 | 0 | 8500 |   |
| Dockmark total | 56697 | 50124.9 | 52129.9 | 158952 |   |
| Pellam CarrierScore |   |   |   |   |   |
| Tier 3 | 38400 | 39552 | 40738.6 | 118691 |   |
| Private Data option | 4608 | 4746.24 | 4888.63 | 14242.9 |   |
| Implementation | 3000 | 0 | 0 | 3000 |   |
| Pellam total | 46008 | 44298.2 | 45627.2 | 135933 |   |
| What we get back, per year, at the chosen cut-offs | Dockmark | Pellam |   |   |   |
| Cut-off | 71 | 700 |   |   |   |
| New catches in the half | 25 | 14 |   |   |   |
| Net loss on those loads in the half | 186175 | 73850 |   |   |   |
| Clean loads newly held in the half | 1332 | 1404 |   |   |   |
| All new holds in the half | 1357 | 1418 |   |   |   |
| Loss avoided (net loss x share stopped x 2) | 335115 | 132930 |   |   |   |
| Desk time on new holds | -25783 | -26942 |   |   |   |
| Re-covering loads when a good carrier walks | -39427.2 | -41558.4 |   |   |   |
| Return before vendor cost | 269905 | 64429.6 |   |   |   |
| Net of vendor cost | Dockmark | Pellam |   |   |   |
| Year one | 213208 | 18421.6 |   |   |   |
| Year two | 219780 | 20131.4 |   |   |   |
| Year three | 217775 | 18802.4 |   |   |   |
| Three years | 650763 | 57355.4 |   |   |   |
| Year one if we ramp up as the rollout plan says | 199581 |   |   |   |   |
| Two weeks watching only, two weeks holding at 80, then the chosen cut-off |   |   |   |   |   |
| Good carriers who walk, per year | 213.12 | 224.64 |   |   |   |
| Desk hours per business day on new holds | 2.6713 | 2.7913 |   |   |   |
| Pellam Tier 4 price, if we pass 50,000 loads |   | 61000 |   |   |   |

**Sheet: What if**

| How far off could we be and still come out ahead? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dockmark, year one, at the cut-off on Inputs. Each row changes only what it says. |   |   |   |   |   |   |   |   |   |   |   |
| Case | New catches | Net loss on catches, half | Clean loads held, half | Share stopped | Walk rate | Re-cover cost | Desk minutes | Vendor cost, year 1 | Year one net | Catches still half? | Desk limit met? |
| As recommended | 25 | 186175 | 1332 | 0.9 | 0.08 | 185 | 15 | 56697 | 213208 | Yes | Yes |
| Every payment-redirect catch that used a bank-change flag is struck out | 20 | 162825 | 1332 | 0.9 | 0.08 | 185 | 15 | 56697 | 171273 | No | Yes |
| The single largest catch had not happened | 24 | 154975 | 1332 | 0.9 | 0.08 | 185 | 15 | 56697 | 157067 | Yes | Yes |
| Fraud losses run at half the first-half level | 25 | 93087.5 | 1332 | 0.9 | 0.08 | 185 | 15 | 56697 | 45650.3 | Yes | Yes |
| We stop only 60% of what is flagged | 25 | 186175 | 1332 | 0.6 | 0.08 | 185 | 15 | 56697 | 101503 | Yes | Yes |
| Twice as many good carriers walk | 25 | 186175 | 1332 | 0.9 | 0.16 | 185 | 15 | 56697 | 173781 | Yes | Yes |
| Clean holds at the high end of the sampling range | 25 | 186175 | 1561.97 | 0.9 | 0.08 | 185 | 15 | 56697 | 202031 | Yes | No |
| Remit re-checks add 10% more billed checks | 25 | 186175 | 1332 | 0.9 | 0.08 | 185 | 15 | 59791.7 | 210113 | Yes | Yes |
| Half the losses, twice the walk rate and high-end holds, all at once | 25 | 93087.5 | 1561.97 | 0.9 | 0.16 | 185 | 15 | 56697 | -11760.2 | Yes | No |
| Break-even points |   |   |   |   |   |   |   |   |   |   |   |
| Share of flagged fraud we must stop to cover year one | 0.3274 |   |   |   |   |   |   |   |   |   |   |
| Walk rate at which year one nets to zero | 0.5126 |   |   |   |   |   |   |   |   |   |   |
| Sampling range on new holds per day (95%) |   |   |   |   |   |   |   |   |   |   |   |
| Low | 8.8743 |   |   |   |   |   |   |   |   |   |   |
| High | 12.4958 |   |   |   |   |   |   |   |   |   |   |
| We only have 1 clean load in 12, so the daily average is an estimate. This is the range for the average, not for a busy day. |   |   |   |   |   |   |   |   |   |   |   |
| If every open load the checklist did not hold turns out to be fraud |   |   |   |   |   |   |   |   |   |   |   |
|   | Dockmark | Pellam |   |   |   |   |   |   |   |   |   |
| New catches | 27 | 15 |   |   |   |   |   |   |   |   |   |
| Frauds not held by the checklist | 49 | 49 |   |   |   |   |   |   |   |   |   |
| Share caught | 0.551 | 0.3061 |   |   |   |   |   |   |   |   |   |

**Sheet: Fraud cases**

| All 64 confirmed frauds with both scores |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pellam score is after taking off customer reports dated after the tender. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Tender date | Type | Net loss | Authority (days) | Trucks | First load | Checklist hold | Dockmark score | Dockmark new catch | Dockmark reasons | Pellam as sent | Report points off | Pellam score | Pellam reasons | Our note |
| WF26-111749 | 2026-04-03 | Double brokering | 6400 | 190 | 1 | Y | N | 83 | Yes | D-NEWAUTH, D-GEO, D-VOIP | 706 | 0 | 706 | P-REBROKER; P-INSPECT; P-FLEET | Reefer, temp claim on top of 2nd pmt |
| WF26-103212 | 2026-01-26 | Double brokering | 5200 | 220 | 1 | Y | N | 81 | Yes | D-NEWAUTH, D-VOIP, D-GEO | 781 | 0 | 781 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Rebrokered twice. Paid both |
| WF26-109669 | 2026-03-18 | Double brokering | 4600 | 335 | 1 | Y | N | 73 | Yes | D-NEWAUTH, D-GEO | 718 | 220 | 498 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Second carrier had signed BOL + our rate con w/ rate changed |
| WF26-114707 | 2026-04-28 | Double brokering | 4475 | 305 | 2 | Y | N | 77 | Yes | D-NEWAUTH, D-VOIP | 788 | 200 | 588 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET |   |
| WF26-122201 | 2026-06-29 | Double brokering | 4150 | 640 | 4 | N | N | 22 | Missed |   | 742 | 0 | 742 | P-REBROKER; P-INSPECT; P-FLEET | Third-party carrier called for pmt, never heard of our guy |
| WF26-113655 | 2026-04-20 | Double brokering | 3950 | 275 | 2 | Y | N | 78 | Yes | D-NEWAUTH, D-VOIP | 785 | 145 | 640 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Hauling carrier filed on our bond, settled |
| WF26-115578 | 2026-05-05 | Double brokering | 3800 | 560 | 2 | N | N | 38 | Missed |   | 787 | 165 | 622 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Fleet size 2, was running 9 loads for us that wk |
| WF26-108096 | 2026-03-05 | Double brokering | 3600 | 385 | 2 | N | N | 35 | Missed |   | 715 | 0 | 715 | P-REBROKER; P-INSPECT; P-FLEET | Driver at receiver had different MC on door |
| WF26-115220 | 2026-05-01 | Double brokering | 3325 | 610 | 2 | N | N | 71 | Yes | D-VOIP, D-GEO | 767 | 0 | 767 | P-REBROKER; P-INSPECT; P-FLEET | Same group as the March ones |
| WF26-114021 | 2026-04-22 | Double brokering | 3150 | 455 | 3 | N | N | 44 | Missed | D-VOIP | 735 | 0 | 735 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Same group as the March ones |
| WF26-109826 | 2026-03-19 | Double brokering | 3075 | 740 | 3 | N | N | 66 | Missed | D-VOIP, D-GEO | 725 | 0 | 725 | P-REBROKER; P-INSPECT; P-FLEET | March group, 2 of 2 |
| WF26-112271 | 2026-04-08 | Double brokering | 2950 | 260 | 2 | Y | Y | 54 | Already held | D-NEWAUTH | 705 | 0 | 705 | P-REBROKER; P-INSPECT; P-FLEET | Held, released same day, shouldn't have been |
| WF26-103045 | 2026-01-23 | Double brokering | 2900 | 980 | 4 | N | N | 57 | Missed | D-VOIP | 794 | 130 | 664 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Carrier admits it, says 'truck broke down' |
| WF26-101815 | 2026-01-14 | Double brokering | 2875 | 1120 | 6 | N | N | 77 | Yes | D-GEO, D-VOIP | 779 | 175 | 604 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET |   |
| WF26-112966 | 2026-04-14 | Double brokering | 2700 | 290 | 2 | N | N | 72 | Yes | D-NEWAUTH, D-VOIP | No score |   | No score |   | Authority granted &lt;1 yr, no inspections |
| WF26-109317 | 2026-03-16 | Double brokering | 2400 | 820 | 5 | N | N | 51 | Missed | D-VOIP | 720 | 0 | 720 | P-REBROKER; P-INSPECT; P-FLEET | March group, 1 of 2 |
| WF26-108952 | 2026-03-12 | Double brokering | 2250 | 1015 | 5 | N | N | 68 | Missed | D-VOIP, D-GEO | 655 | 0 | 655 | P-REBROKER; P-INSPECT | Split the 2nd pmt w/ hauler |
| WF26-103209 | 2026-01-26 | Double brokering | 675 | 1745 | 11 | N | N | 61 | Missed | D-VOIP, D-GEO | 430 | 0 | 430 | P-REBROKER | Drayage, short haul |
| WF26-106698 | 2026-02-23 | Double brokering | 0 | 510 | 3 | N | N | 48 | Missed | D-VOIP | 758 | 0 | 758 | P-REBROKER; P-INSPECT; P-FLEET | Found out at delivery, we paid the truck that hauled it and not the other one |
| WF26-110886 | 2026-03-27 | Double brokering | 0 | 1360 | 8 | N | N | 29 | Missed |   | 672 | 0 | 672 | P-REBROKER; P-INSPECT | Customer spotted it, no 2nd invoice ever came |
| WF26-115058 | 2026-04-30 | Double brokering | 0 | 95 | 1 | Y | Y | 76 | Already held | D-NEWAUTH, D-VOIP | 810 | 120 | 690 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | New authority hold, asked for rate con in another name |
| WF26-115573 | 2026-05-05 | Double brokering | 0 | 1480 | 7 | N | Y | 40 | Already held | D-VOIP | 738 | 0 | 738 | P-NETWORK; P-REBROKER; P-INSPECT; P-FLEET | Insurance lapse hold, rebroker came out on callback |
| WF26-115929 | 2026-05-07 | Double brokering | 0 | 340 | 1 | Y | Y | 73 | Already held | D-NEWAUTH, D-GEO | 612 | 0 | 612 | P-REBROKER; P-INSPECT |   |
| WF26-116966 | 2026-05-15 | Double brokering | 0 | 165 | 1 | Y | Y | 82 | Already held | D-NEWAUTH, D-GEO, D-VOIP | 748 | 0 | 748 | P-REBROKER; P-INSPECT; P-FLEET | New authority hold. Couldn't name driver |
| WF26-118880 | 2026-06-02 | Double brokering | 0 | 150 | 1 | Y | Y | 79 | Already held | D-NEWAUTH, D-VOIP | No score |   | No score |   | New authority hold |
| WF26-120443 | 2026-06-15 | Double brokering | 0 | 175 | 2 | Y | Y | 63 | Already held | D-NEWAUTH, D-GEO | 701 | 0 | 701 | P-REBROKER; P-INSPECT; P-FLEET | New authority hold |
| WF26-122002 | 2026-06-26 | Double brokering | 0 | 310 | 2 | Y | Y | 71 | Already held | D-NEWAUTH, D-GEO | 722 | 0 | 722 | P-REBROKER; P-INSPECT; P-FLEET |   |
| WF26-111922 | 2026-04-06 | Fictitious pickup | 31200 | 4105 | 41 | Y | N | 93 | Yes | D-GEO, D-EMAILDOM, D-CONTACTCHG | No score |   | No score |   | Laptops/docking stations, Chesapeake whse. Two policies, two deductibles |
| WF26-122200 | 2026-06-29 | Fictitious pickup | 25000 | 1975 | 6 | Y | N | 91 | Yes | D-GEO, D-EMAILDOM, D-CONTACTCHG | 702 | 0 | 702 | P-LANE; P-CONTACT; P-INS | Copper cathode out of PMT. Driver/plates didn't match rate con. Full deductible |
| WF26-103044 | 2026-01-23 | Fictitious pickup | 22300 | 1260 | 5 | Y | N | 41 | Missed | D-GEO | 785 | 195 | 590 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Cosmetics. Real carrier, real truck. Driver diverted, carrier shut down following wk |
| WF26-110869 | 2026-03-27 | Fictitious pickup | 18500 | 2890 | 14 | Y | N | 88 | Yes | D-COI, D-EMAILDOM, D-VOIP | 795 | 185 | 610 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Frozen chicken, picked up Suffolk, never delivered. Real MC, caller was not the carrier. Insurer paid less deductible + salvage |
| WF26-114184 | 2026-04-23 | Fictitious pickup | 16400 | 1530 | 5 | Y | Y | 81 | Already held | D-COI, D-GEO, D-VOIP | 640 | 0 | 640 | P-LANE; P-CONTACT | Held, released after caller sent 'corrected' COI. Coffee, 40 bags recovered |
| WF26-114188 | 2026-04-23 | Fictitious pickup | 14800 | 2240 | 9 | Y | N | 77 | Yes | D-VOIP, D-CONTACTCHG | 818 | 150 | 668 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Seafood, reefer. Phone on rate con was VoIP, real carrier had no idea |
| WF26-120807 | 2026-06-17 | Fictitious pickup | 12750 | 3320 | 22 | Y | N | 84 | Yes | D-CONTACTCHG, D-GEO, D-EMAILDOM | 815 | 160 | 655 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Energy drinks, 2 trucks same day, this is the one that went missing. Recovered 11 pallets in NJ |
| WF26-101482 | 2026-01-12 | Fictitious pickup | 10600 | 910 | 4 | Y | N | 72 | Yes | D-CONTACTCHG, D-COI | 690 | 210 | 480 | P-NETWORK; P-LANE; P-CONTACT | Beer. Contact info on FMCSA changed 9 days before tender |
| WF26-112270 | 2026-04-08 | Fictitious pickup | 9400 | 1410 | 3 | Y | N | 79 | Yes | D-EMAILDOM, D-COI | 540 | 0 | 540 | P-LANE; P-CONTACT | Tires. Email was one letter off the carrier's real domain |
| WF26-111752 | 2026-04-03 | Fictitious pickup | 8900 | 700 | 2 | Y | N | 58 | Missed | D-COI | 731 | 0 | 731 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Peanuts in totes, partial recovery Rocky Mount |
| WF26-101820 | 2026-01-14 | Fictitious pickup | 0 | 2760 | 12 | Y | Y | 69 | Already held | D-EMAILDOM, D-CONTACTCHG | 505 | 0 | 505 | P-LANE; P-CONTACT | Callback mismatch |
| WF26-108259 | 2026-03-06 | Fictitious pickup | 0 | 2105 | 7 | N | Y | 86 | Already held | D-COI, D-CONTACTCHG, D-GEO | 770 | 190 | 580 | P-NETWORK; P-LANE; P-CONTACT; P-INS | COI agent said policy never issued |
| WF26-111920 | 2026-04-06 | Fictitious pickup | 0 | 3010 | 18 | Y | Y | 90 | Already held | D-VOIP, D-EMAILDOM, D-GEO | 785 | 170 | 615 | P-NETWORK; P-LANE; P-CONTACT; P-INS | Caught at callback, number on file went to the real carrier |
| WF26-113130 | 2026-04-15 | Fictitious pickup | 0 | 460 | 1 | Y | Y | 74 | Already held | D-EMAILDOM, D-CONTACTCHG | 710 | 0 | 710 | P-LANE; P-CONTACT; P-INS | Wouldn't give truck/trailer no. Backed out |
| WF26-115055 | 2026-04-30 | Payment redirect | 8200 | 5120 | 60 | N | N | 90 | Yes | D-EMAILDOM, D-GEO, D-REMIT | 340 | 0 | 340 | P-CONTACT | 3 invoices batched. Carrier's mailbox was hacked |
| WF26-107569 | 2026-03-02 | Payment redirect | 4900 | 2650 | 13 | N | N | 80 | Yes | D-GEO, D-REMIT, D-EMAILDOM | 712 | 200 | 512 | P-NETWORK; P-CONTACT; P-LANE | Paid wrong bank, factor still wanted theirs |
| WF26-121666 | 2026-06-24 | Payment redirect | 4100 | 4460 | 35 | N | N | 47 | Missed | D-EMAILDOM | 290 | 0 | 290 |   | Inside job at carrier per their owner |
| WF26-106002 | 2026-02-17 | Payment redirect | 3850 | 3875 | 27 | N | N | 86 | Yes | D-GEO, D-EMAILDOM, D-REMIT | 625 | 230 | 395 | P-NETWORK; P-CONTACT; P-LANE | Remit change email day after tender, fake NOA from factor |
| WF26-117838 | 2026-05-22 | Payment redirect | 3450 | 2310 | 10 | N | N | 82 | Yes | D-REMIT, D-EMAILDOM, D-GEO | 785 | 210 | 575 | P-NETWORK; P-CONTACT; P-LANE |   |
| WF26-104785 | 2026-02-06 | Payment redirect | 2950 | 1430 | 4 | N | N | 73 | Yes | D-EMAILDOM, D-REMIT | 708 | 0 | 708 | P-CONTACT; P-LANE | Bank details changed on portal, not by carrier |
| WF26-109475 | 2026-03-17 | Payment redirect | 2700 | 1890 | 8 | N | N | 76 | Yes | D-GEO, D-EMAILDOM | 661 | 0 | 661 | P-CONTACT; P-LANE | Fake NOA |
| WF26-101472 | 2026-01-12 | Payment redirect | 0 | 1675 | 6 | N | Y | 70 | Already held | D-REMIT, D-EMAILDOM | 615 | 0 | 615 | P-CONTACT; P-LANE | Remit didn't match W-9, held |
| WF26-102003 | 2026-01-15 | Payment redirect | 0 | 2215 | 9 | N | Y | 84 | Already held | D-REMIT, D-EMAILDOM, D-GEO | 530 | 0 | 530 | P-CONTACT; P-LANE | AP callback |
| WF26-111930 | 2026-04-06 | Payment redirect | 0 | 3140 | 16 | N | Y | 88 | Already held | D-GEO, D-EMAILDOM, D-REMIT | 635 | 190 | 445 | P-NETWORK; P-CONTACT; P-LANE | Remit didn't match W-9, held |
| WF26-114183 | 2026-04-23 | Payment redirect | 0 | 3590 | 21 | N | Y | 59 | Already held | D-GEO | 380 | 0 | 380 | P-CONTACT | AP callback |
| WF26-106869 | 2026-02-24 | Fuel advance | 1450 | 2440 | 12 | Y | N | 78 | Yes | D-EMAILDOM, D-VOIP | 660 | 240 | 420 | P-NETWORK; P-CONTACT; P-INSPECT | Comchek cashed 600 mi from shipper |
| WF26-118020 | 2026-05-26 | Fuel advance | 1200 | 240 | 1 | N | N | 79 | Yes | D-NEWAUTH, D-EMAILDOM | 690 | 0 | 690 | P-CONTACT; P-INSPECT | Comchek cashed, truck never showed |
| WF26-105659 | 2026-02-13 | Fuel advance | 1100 | 188 | 1 | Y | N | 52 | Missed | D-NEWAUTH | No score |   | No score |   | New carrier, override on first-load advance rule |
| WF26-107926 | 2026-03-04 | Fuel advance | 900 | 1980 | 5 | Y | N | 85 | Yes | D-GEO, D-EMAILDOM, D-VOIP | 705 | 0 | 705 | P-CONTACT; P-INSPECT | Used real carrier's MC to get advance |
| WF26-100965 | 2026-01-07 | Fuel advance | 800 | 420 | 2 | N | N | 71 | Yes | D-VOIP, D-GEO | 715 | 205 | 510 | P-NETWORK; P-CONTACT; P-INSPECT |   |

… (7 more rows in the original file)

**Sheet: Open loads**

| Nine loads still being worked |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Left out of every count. Listed so we can come back to them. Outcomes as of August 31, 2026. |   |   |   |   |   |   |   |   |   |   |
| Load no. | Tender date | Cargo value | Authority (days) | Trucks | Checklist hold | Dockmark score | Dockmark flags it | Pellam score | Pellam flags it | Our note |
| WF26-107049 | 2026-02-25 | 29800 | 520 | 3 | N | 55 | No | 640 | No | Cargo claim open, theft vs shortage not settled |
| WF26-109316 | 2026-03-16 | 206600 | 1890 | 9 | N | 74 | Yes | 410 | No | Carrier says not them. Police rpt pending |
| WF26-110871 | 2026-03-27 | 54000 | 170 | 1 | Y | 68 | No | 733 | Yes | 2nd carrier invoice rec'd, checking |
| WF26-113845 | 2026-04-21 | 24800 | 2300 | 15 | N | 31 | No | 295 | No | Shortage, 4 plt |
| WF26-115056 | 2026-04-30 | 60000 | 610 | 2 | N | 47 | No | 718 | Yes | 2nd carrier invoice rec'd, checking |
| WF26-117139 | 2026-05-18 | 73200 | 1440 | 6 | N | 82 | Yes | 566 | No | Remit change disputed |
| WF26-118361 | 2026-05-28 | 315200 | 330 | 2 | N | 61 | No | No score | No | Late + no contact, turned up after 6 days |
| WF26-119922 | 2026-06-10 | 90100 | 980 | 4 | N | 39 | No | 684 | No | Waiting on BOL from receiver |
| WF26-121492 | 2026-06-23 | 116300 | 145 | 1 | Y | 77 | Yes | 650 | No | Carrier &amp; hauler share an address |

**Sheet: Pellam report dates**

| Loads where a customer report added points to the Pellam score |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Where the report is dated after the tender we could not have known about it, so the points come off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Tender date | Carrier ref | Outcome | Checklist hold | As sent | Report points | Report date | Filed after tender? | Score that counts | 700+ as sent | 700+ corrected | Count | Fraud | Clean |
| WF26-100610 | 2026-01-05 | C47732 | CLEAN | N | 769 | 200 | 2026-03-19 | Yes | 569 | Yes | No | Report filed after tender (points off) | 21 | 22 |
| WF26-100612 | 2026-01-05 | C97275 | CLEAN | N | 560 | 160 | 2026-06-09 | Yes | 400 | No | No | Report already live (points stay) | 5 | 44 |
| WF26-100954 | 2026-01-07 | C47732 | CLEAN | N | 604 | 200 | 2026-03-19 | Yes | 404 | No | No |   |   |   |
| WF26-100965 | 2026-01-07 | C65255 | FRAUD | N | 715 | 205 | 2026-02-22 | Yes | 510 | Yes | No |   |   |   |
| WF26-101130 | 2026-01-08 | C47732 | CLEAN | N | 738 | 200 | 2026-03-19 | Yes | 538 | Yes | No |   |   |   |
| WF26-101302 | 2026-01-09 | C47732 | CLEAN | N | 959 | 200 | 2026-03-19 | Yes | 759 | Yes | Yes |   |   |   |
| WF26-101482 | 2026-01-12 | C14990 | FRAUD | N | 690 | 210 | 2026-01-16 | Yes | 480 | No | No |   |   |   |
| WF26-101815 | 2026-01-14 | C55233 | FRAUD | N | 779 | 175 | 2026-01-20 | Yes | 604 | Yes | No |   |   |   |
| WF26-102689 | 2026-01-21 | C25610 | CLEAN | N | 335 | 100 | 2026-07-14 | Yes | 235 | No | No |   |   |   |
| WF26-102873 | 2026-01-22 | C47732 | CLEAN | N | 985 | 200 | 2026-03-19 | Yes | 785 | Yes | Yes |   |   |   |
| WF26-103044 | 2026-01-23 | C79649 | FRAUD | N | 785 | 195 | 2026-02-23 | Yes | 590 | Yes | No |   |   |   |
| WF26-103045 | 2026-01-23 | C34114 | FRAUD | N | 794 | 130 | 2026-02-01 | Yes | 664 | Yes | No |   |   |   |
| WF26-104948 | 2026-02-09 | C47732 | CLEAN | N | 875 | 200 | 2026-03-19 | Yes | 675 | Yes | No |   |   |   |
| WF26-106002 | 2026-02-17 | C48576 | FRAUD | N | 625 | 230 | 2026-04-09 | Yes | 395 | No | No |   |   |   |
| WF26-106869 | 2026-02-24 | C61497 | FRAUD | N | 660 | 240 | 2026-04-07 | Yes | 420 | No | No |   |   |   |
| WF26-106874 | 2026-02-24 | C97725 | CLEAN | N | 333 | 120 | 2026-03-30 | Yes | 213 | No | No |   |   |   |
| WF26-107211 | 2026-02-26 | C94834 | CLEAN | N | 346 | 140 | 2026-03-23 | Yes | 206 | No | No |   |   |   |
| WF26-107569 | 2026-03-02 | C65634 | FRAUD | N | 712 | 200 | 2026-03-13 | Yes | 512 | Yes | No |   |   |   |
| WF26-107572 | 2026-03-02 | C25610 | CLEAN | N | 373 | 100 | 2026-07-14 | Yes | 273 | No | No |   |   |   |
| WF26-108256 | 2026-03-06 | C47732 | CLEAN | N | 949 | 200 | 2026-03-19 | Yes | 749 | Yes | Yes |   |   |   |
| WF26-108259 | 2026-03-06 | C96145 | FRAUD | Y | 770 | 190 | 2026-04-24 | Yes | 580 | Yes | No |   |   |   |
| WF26-108439 | 2026-03-09 | C50097 | CLEAN | N | 395 | 140 | 2026-03-20 | Yes | 255 | No | No |   |   |   |
| WF26-109472 | 2026-03-17 | C23544 | CLEAN | N | 577 | 160 | 2026-07-19 | Yes | 417 | No | No |   |   |   |
| WF26-109669 | 2026-03-18 | C44375 | FRAUD | N | 718 | 220 | 2026-04-28 | Yes | 498 | Yes | No |   |   |   |
| WF26-110869 | 2026-03-27 | C72873 | FRAUD | N | 795 | 185 | 2026-05-03 | Yes | 610 | Yes | No |   |   |   |
| WF26-111741 | 2026-04-03 | C75828 | CLEAN | N | 590 | 150 | 2026-04-04 | Yes | 440 | No | No |   |   |   |
| WF26-111751 | 2026-04-03 | C56015 | CLEAN | N | 358 | 200 | 2026-04-07 | Yes | 158 | No | No |   |   |   |
| WF26-111920 | 2026-04-06 | C14527 | FRAUD | Y | 785 | 170 | 2026-05-20 | Yes | 615 | Yes | No |   |   |   |
| WF26-111923 | 2026-04-06 | C16819 | CLEAN | N | 577 | 140 | 2026-06-22 | Yes | 437 | No | No |   |   |   |
| WF26-111930 | 2026-04-06 | C42610 | FRAUD | Y | 635 | 190 | 2026-05-21 | Yes | 445 | No | No |   |   |   |
| WF26-112794 | 2026-04-13 | C25610 | CLEAN | Y | 276 | 100 | 2026-07-14 | Yes | 176 | No | No |   |   |   |
| WF26-113487 | 2026-04-17 | C97275 | CLEAN | N | 448 | 160 | 2026-06-09 | Yes | 288 | No | No |   |   |   |
| WF26-113655 | 2026-04-20 | C39139 | FRAUD | N | 785 | 145 | 2026-04-26 | Yes | 640 | Yes | No |   |   |   |
| WF26-113839 | 2026-04-21 | C10161 | CLEAN | N | 351 | 180 | 2026-06-04 | Yes | 171 | No | No |   |   |   |
| WF26-114188 | 2026-04-23 | C15638 | FRAUD | N | 818 | 150 | 2026-05-08 | Yes | 668 | Yes | No |   |   |   |
| WF26-114707 | 2026-04-28 | C70515 | FRAUD | N | 788 | 200 | 2026-06-12 | Yes | 588 | Yes | No |   |   |   |
| WF26-115058 | 2026-04-30 | C36223 | FRAUD | Y | 810 | 120 | 2026-06-20 | Yes | 690 | Yes | No |   |   |   |
| WF26-115217 | 2026-05-01 | C23544 | CLEAN | N | 686 | 160 | 2026-07-19 | Yes | 526 | No | No |   |   |   |
| WF26-115578 | 2026-05-05 | C10029 | FRAUD | N | 787 | 165 | 2026-05-21 | Yes | 622 | Yes | No |   |   |   |
| WF26-117309 | 2026-05-19 | C40191 | CLEAN | N | 518 | 140 | 2026-07-10 | Yes | 378 | No | No |   |   |   |
| WF26-117838 | 2026-05-22 | C61053 | FRAUD | N | 785 | 210 | 2026-06-16 | Yes | 575 | Yes | No |   |   |   |
| WF26-120807 | 2026-06-17 | C60098 | FRAUD | N | 815 | 160 | 2026-06-21 | Yes | 655 | Yes | No |   |   |   |
| WF26-121672 | 2026-06-24 | C63674 | FRAUD | N | 730 | 170 | 2026-07-28 | Yes | 560 | Yes | No |   |   |   |
| WF26-100425 | 2026-01-02 | C49415 | CLEAN | N | 308 | 110 | 2025-11-22 | No | 308 | No | No |   |   |   |
| WF26-100783 | 2026-01-06 | C86100 | CLEAN | N | 268 | 130 | 2025-10-28 | No | 268 | No | No |   |   |   |
| WF26-101131 | 2026-01-08 | C49415 | CLEAN | N | 247 | 110 | 2025-11-22 | No | 247 | No | No |   |   |   |
| WF26-102170 | 2026-01-16 | C52993 | FRAUD | N | 712 | 60 | 2025-09-26 | No | 712 | Yes | Yes |   |   |   |
| WF26-102181 | 2026-01-16 | C99069 | CLEAN | N | 240 | 200 | 2025-11-25 | No | 240 | No | No |   |   |   |
| WF26-102186 | 2026-01-16 | C99069 | CLEAN | N | 271 | 200 | 2025-11-25 | No | 271 | No | No |   |   |   |
| WF26-102858 | 2026-01-22 | C84720 | CLEAN | N | 205 | 100 | 2026-01-05 | No | 205 | No | No |   |   |   |
| WF26-103212 | 2026-01-26 | C46042 | FRAUD | N | 781 | 140 | 2025-11-13 | No | 781 | Yes | Yes |   |   |   |
| WF26-104262 | 2026-02-03 | C84720 | CLEAN | N | 285 | 100 | 2026-01-05 | No | 285 | No | No |   |   |   |
| WF26-104267 | 2026-02-03 | C20302 | CLEAN | N | 361 | 190 | 2025-09-03 | No | 361 | No | No |   |   |   |
| WF26-104946 | 2026-02-09 | C53477 | CLEAN | N | 230 | 190 | 2026-01-28 | No | 230 | No | No |   |   |   |
| WF26-105475 | 2026-02-12 | C35428 | CLEAN | N | 868 | 160 | 2026-02-05 | No | 868 | Yes | Yes |   |   |   |
| WF26-107050 | 2026-02-25 | C69299 | CLEAN | N | 605 | 190 | 2025-12-28 | No | 605 | No | No |   |   |   |
| WF26-107916 | 2026-03-04 | C70420 | CLEAN | N | 560 | 130 | 2025-10-13 | No | 560 | No | No |   |   |   |

… (35 more rows in the original file)

**Sheet: Requirements**

| Requirements list and how each vendor did |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Vendor answers are in their own words, received July 29 (Dockmark) and July 31 (Pellam), 2026. "Reading" is ours. |   |   |   |   |   |   |   |   |
| ID | Area | Requirement | Priority | Asked for by | Dockmark: reading | Dockmark: answer | Pellam: reading | Pellam: answer |
| R01 | Connection | Called from BrokerDeck at tender through an API, no re-keying | Must | Terry Brown | Meets with add-on | Yes. REST API and a packaged BrokerDeck connector (one-time fee, see quote). | Meets | Yes. REST API. We have 11 customers live on BrokerDeck. Implementation fee covers setup. |
| R02 | Connection | Holds and reasons write back to the load in BrokerDeck | Must | Terry Brown | Meets with add-on | Yes, through the connector. | Meets | Yes. |
| R03 | Connection | Defined behavior if the call times out or is down | Must | Terry Brown | Meets | Returns TIMEOUT at 10 seconds. Customer sets whether the load passes or holds. 99.9% monthly uptime commitment. | Meets | Last known score is returned with a STALE marker. 99.5% monthly uptime commitment. |
| R04 | Connection | Single sign-on (SAML) for desk users | Must | Terry Brown | Meets with add-on | Yes, as an add-on. Listed on the quote. | Meets | Yes, included. |
| R05 | Connection | Test environment we can use before go-live | Should | Terry Brown | Meets | Yes, included. | Meets | Yes, for 60 days from contract start. |
| R06 | Scoring | We can set and change the hold cut-off ourselves | Must | Sara Nguyen | Meets | Yes. Admin screen, takes effect right away, change is logged. | Meets | Yes. Admin screen, takes effect overnight. |
| R07 | Scoring | Different cut-offs by lane, commodity or cargo value | Should | Sara Nguyen | Meets | Yes, up to 10 rule sets. | Does not meet | One cut-off per account. Commodity rules are planned for 2027. |
| R08 | Scoring | Every flag comes with reasons a desk rep can act on | Must | Kelly Rahman | Meets | Yes. Up to three reason codes plus the detail behind each one. | Meets | Yes. Reason codes with a link to the carrier page. |
| R09 | Scoring | Checks identity of the person we are dealing with (phone, email, login, location) | Must | Sara Nguyen | Meets | Yes. This is the core of the product. | Partly | Yes. Phone and email are matched to registration and to our network. No device or location check. |
| R10 | Scoring | Spots rebrokering patterns across loads | Should | Sara Nguyen | Does not meet | Not today. On the roadmap for Q2 2027. | Meets | Yes. Uses load, inspection and fleet data from the network. |
| R11 | Scoring | Checks remit-to and bank changes after tender | Should | Sara Nguyen | Meets | Yes, when BrokerDeck sends a remit change. Counts as a check. | Does not meet | Contact changes only. Bank details are not checked. |
| R12 | Scoring | Explains how the score is built and tells us before it changes | Should | Sara Nguyen | Meets | Factor list supplied. 30 days' notice of model changes. | Partly | Factor list supplied. Release notes are posted after changes. |
| R13 | Carriers | A carrier who disputes a result gets a review by the vendor within 2 business days | Must | Latoya Goldberg | Meets | Yes. Disputes go to a staffed queue, 1 business day target, 2 business day commitment. | DOES NOT MEET | Disputes go to our network integrity team. Standard turnaround is 7 business days. We do not offer an expedited queue at this time. |
| R14 | Carriers | No fee to the carrier | Must | Latoya Goldberg | Meets | Yes, no fee. | Meets | Yes, no fee. |
| R15 | Carriers | Works for carriers without a smartphone app | Should | Latoya Goldberg | Meets | Text message link, or a call with our support line. No app. | Meets | Nothing is asked of the carrier. |
| R16 | Data | Our load and rate data is not shared with other customers | Must | Lawrence Davis | Meets | Yes. Customer data is not pooled. | Meets with add-on | Available with the Private Data option. On the standard plan, load data is contributed to the network. |
| R17 | Data | SOC 2 Type II report with a period ending in the last 12 months | Must | Terry Brown | Meets | Yes. Period April 1, 2025 to March 31, 2026, no exceptions noted. | Meets | Yes. Period July 1, 2025 to June 30, 2026, one exception (late access review, corrected). |
| R18 | Data | Data stored in the United States | Must | Terry Brown | Meets | Yes. | Meets | Yes. |
| R19 | Data | Full history of scores, holds and overrides kept 24 months and exportable | Must | Sara Nguyen | Meets | Yes. 36 months, CSV export. | Meets | Yes. 24 months, CSV export. |
| R20 | Data | Our data returned and deleted when we leave | Should | Terry Brown | Meets | Yes, within 30 days. | Meets | Yes, within 90 days. With the Private Data option nothing is left in the network. |
| R21 | Commercial | Term of 12 months or less to start | Should | Lawrence Davis | Meets | 12 months. | Does not meet | 36 months. |
| R22 | Commercial | Named support contact during our desk hours (6 am to 7 pm Eastern) | Should | Kelly Rahman | Partly | Named contact 8 am to 6 pm Eastern, phone line outside that. | Partly | Named contact 7 am to 7 pm Central. Email outside that. |
| Musts not met |   |   |   |   | 0 |   | 1 |   |
| R09 for Pellam: matches phone and email but has no login, device or location check. Read as partly met. It does not change the result, because R13 already fails. |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Method and checks, Loads)

## carrier\_tool\_evaluation.docx

[Open the file](output/carrier_tool_evaluation.docx) · Word document, 156 KB

To: Lawrence Davis, Latoya Goldberg, Terry Brown. From: Carrier Risk.  
For decision Thursday, September 24, 2026. The numbers behind this are in carrier_tool_backtest_workbook.xlsx.

#### Recommendation

**Buy Dockmark Verify on its 12-month term and hold any load that scores 71 or higher. Do not buy Pellam CarrierScore.**

In the first-half back-test, Dockmark at 71 caught 25 of the 42 frauds our checklist let through, at a cost of about 11 extra holds per business day. We estimate it returns \$213,000 in year one after its own \$56,700 price, or about \$200,000 with the gradual start we propose. Dockmark suggests holding at 75. That setting misses our catch mark by two, so we should not use it.

**One condition before we sign.** Dockmark has to show in writing that its bank-change flags used only what was known on the tender date. Five of the 25 catches carry that flag. If all five were struck out, Dockmark would have 20 catches, one short of the mark. It would still pay for itself.

**What we need on Thursday:** a yes or no on Dockmark at \$56,697 for year one before tax, on the cut-off of 71, and on the rollout dates at the end.

Table 1. Results against the five pass marks agreed July 14

| **Pass mark**                                                             | **Dockmark at 71**                     | **Pellam at 700**                                           |
|---------------------------------------------------------------------------|----------------------------------------|-------------------------------------------------------------|
| 1\. Meets every Must                                                      | Yes, with two paid add-ons (priced in) | **No. Carrier disputes take 7 business days, we require 2** |
| 2\. At least 21 new catches                                               | 25                                     | **14**                                                      |
| 3\. No more than 12 new holds a business day                              | 10.7                                   | 11.2                                                        |
| 4\. Scores at least 95% of tenders, and 95% of responses within 5 seconds | 99.6% scored, 97.9% in time            | 96.6% scored, 100% in time                                  |
| 5\. Pays for itself in year one                                           | Yes, +\$213,208                        | Yes, +\$18,422                                              |

A “new hold” is a load the tool flags that our checklist had not already held. A “new catch” is a new hold that turned out to be fraud. Both tools run on top of the checklist. Pellam is shown at 700 because that is the lowest round cut-off that stays inside the desk limit.

#### Why 71, and why not Pellam

**Dockmark passes at 70, 71, 72 and 73.** At 71 it catches the same 25 frauds as at 70, with 84 fewer holds in the half. At 73 it catches 21, with no room to spare. If the desk gets overloaded, 73 is the fallback, and we can change the cut-off ourselves with immediate effect.

Table 2. The cut-offs side by side

| **Tool and cut-off**          | **New catches (need 21)** | **New holds a day (limit 12)** | **Wrong holds a year** | **New carriers: good loads newly held** | **Net, year one** |
|-------------------------------|---------------------------|--------------------------------|------------------------|-----------------------------------------|-------------------|
| Dockmark 70                   | 25                        | 11.3                           | 2,832                  | 24.8%                                   | \$209,125         |
| **Dockmark 71 (recommended)** | **25**                    | **10.7**                       | **2,664**              | **22.4%**                               | **\$213,208**     |
| Dockmark 72                   | 23                        | 10.0                           | 2,496                  | 21.8%                                   | \$209,903         |
| Dockmark 73 (fallback)        | 21                        | 9.2                            | 2,304                  | 21.2%                                   | \$190,667         |
| Dockmark 75 (vendor suggests) | **19**                    | 7.7                            | 1,920                  | 18.8%                                   | \$186,446         |
| Pellam 650 (vendor suggests)  | 21                        | **16.5**                       | 4,152                  | 25.5%                                   | \$51,509          |
| Pellam 700                    | **14**                    | 11.2                           | 2,808                  | 18.8%                                   | \$18,422          |

Figure 1. Each line is one tool at a range of cut-offs. Pellam reaches the green area only with reports we could not have seen.

(picture: Line chart of new catches against new holds per business day. Dockmark at 71 gives 25 catches at 10.7 holds a day, inside the area that meets both marks. Pellam with corrected dates never enters that area.)

**Pellam’s file looks better than the tool would have done.** Its scores include reports from other Pellam customers, and 43 of those reports were filed after we had tendered the load. Douglas Yazzie at Pellam told us this and gave us the dates. As sent, Pellam at 700 shows 28 new catches. Without the points we could not have had, it shows 14. To reach 21 it has to run at 655 or lower, which means 16 new holds a day. No Pellam cut-off meets both marks.

Pellam would fail even on the scores as sent, because of mark 1. It also wants a 36-month term with no early exit, where Dockmark asks for 12 months.

#### What each one catches and misses

Table 3. The 64 confirmed frauds, first half 2026

| **Type of fraud** | **Confirmed** | **Checklist held** | **Dockmark adds** | **Still missed (net loss)** | **Pellam adds** | **Still missed (net loss)** |
|-------------------|---------------|--------------------|-------------------|-----------------------------|-----------------|-----------------------------|
| Double brokering  | 27            | 8                  | 8                 | 11 (\$26,000)               | 9               | 10 (\$28,225)               |
| Fictitious pickup | 14            | 5                  | 7                 | 2 (\$31,200)                | 2               | 7 (\$119,550)               |
| Payment redirect  | 11            | 4                  | 6                 | 1 (\$4,100)                 | 1               | 6 (\$27,200)                |
| Fuel advance      | 9             | 4                  | 4                 | 1 (\$1,100)                 | 1               | 4 (\$4,550)                 |
| Hostage load      | 3             | 1                  | 0                 | 2 (\$8,300)                 | 1               | 1 (\$3,500)                 |
| **Total**         | **64**        | **22**             | **25**            | **17 (\$70,700)**           | **14**          | **28 (\$183,025)**          |

**Dockmark is strong where someone pretends to be a real carrier.** It caught seven of the nine fictitious pickups the checklist let through. Those seven cost us \$122,250, two-thirds of the loss it would have flagged.

**Its weak spot is double brokering.** It misses 11 of the 19 the checklist let through. It does not look for rebrokering patterns, and that feature is only on its roadmap for Q2 2027. It also missed both hostage loads. Its costliest miss was a \$22,300 cosmetics load where the carrier and truck were real and the driver diverted. Dockmark scored it 41.

**Pellam is the reverse.** It is slightly better on double brokering and poor on the expensive types. It returned no score at all on our largest loss, the \$31,200 laptop load. Running both tools would catch 33, but with 21 new holds a day.

#### Who gets held that shouldn’t

Table 4. Good loads held by mistake, as a share of each group’s good loads

| **Carrier group**          | **Checklist today** | **Dockmark at 71 adds** | **Total with Dockmark** | **Dockmark adds, loads a year** | **Pellam at 700 adds** |
|----------------------------|---------------------|-------------------------|-------------------------|---------------------------------|------------------------|
| Authority under 365 days   | 9.1%                | 22.4%                   | 31.5%                   | 888                             | 18.8%                  |
| Authority 365 days or more | 2.6%                | 4.4%                    | 7.1%                    | 1,776                           | 5.1%                   |
| 1 to 5 trucks              | 4.0%                | 8.6%                    | 12.6%                   | 1,896                           | 10.9%                  |
| 6 or more trucks           | 2.4%                | 3.5%                    | 5.9%                    | 768                             | 1.9%                   |
| **All good loads**         | **3.2%**            | **6.0%**                | **9.3%**                | **2,664**                       | **6.4%**               |

**New carriers take the hardest hit.** Nearly a third of their good loads would be held, up from 9% today. Overall, about 53 of every 54 new holds will be a good load. If 8% of those carriers walk, as they do now, we lose a good carrier off a load about 213 times a year. Moving to 73 barely helps new carriers (21.2% instead of 22.4%) and costs four catches.

**The better lever is our regulars.** Of the wrong holds, 92% fall on carriers who have already run for us. On a first load, Dockmark makes about 9 holds for each fraud it finds. On a repeat carrier it makes about 112. Holding first loads at 71 and repeat carriers at 75 would still catch 21, cut wrong holds by 26% and return about the same money. We found this split after seeing the results, and Dockmark has not said it can set cut-offs that way, so it is something to test and not part of today’s case.

**Pellam’s risk to small carriers is different: one complaint can stick.** Carrier C47732 has three trucks, nine years of authority and 11 clean loads in our sample. Another Pellam customer reported it on March 19. Three of its four sampled loads since then would be held at 700, and none would be without the report. A dispute would take 7 business days.

#### The money

Table 5. Cost and return, before tax

|                                                       | **Dockmark at 71** | **Pellam at 700** |
|-------------------------------------------------------|--------------------|-------------------|
| Fraud loss avoided, per year                          | \$335,115          | \$132,930         |
| Desk time on new holds, per year                      | –\$25,783          | –\$26,942         |
| Re-covering loads when a good carrier walks, per year | –\$39,427          | –\$41,558         |
| **Return per year before vendor cost**                | **\$269,905**      | **\$64,430**      |
| Vendor cost, year one                                 | \$56,697           | \$46,008          |
| **Net, year one**                                     | **\$213,208**      | **\$18,422**      |
| Vendor cost, three years                              | \$158,952          | \$135,933         |
| **Net, three years**                                  | **\$650,763**      | **\$57,355**      |

Dockmark’s price covers all 44,210 tenders a year, the connector and single sign-on, with 4% rises at renewal. Pellam’s includes the Private Data option we need to keep our load data out of its network, with 3% annual rises. About \$30,100 of Dockmark’s cost is invoiced at signing. Savings use the plan’s assumptions and are held flat for three years. With the gradual start below, year one comes to about \$200,000. Our own IT time is not included.

#### What could change the answer

- **Bank-change timing (the condition above).** On load WF26-106002 our notes say the bank-change email came the day after tender, yet Dockmark’s tender-day score cites a bank change. With all five such catches struck out, year one still nets about \$171,000. We would then need to agree to accept 20 catches against a mark of 21. We would still lean toward buying, because Dockmark can re-check a load when a remit change comes in later, if BrokerDeck sends it.

- **Small numbers.** Savings rest on 25 cases in one half. If losses ran at half that level, year one would still net about \$46,000. It breaks even if we stop only 33% of what it flags, against the 90% we assume. If losses halved, walk-offs doubled and holds ran high all at once, we would lose about \$12,000.

- **Desk load.** We tested 1 good load in 12, so 10.7 holds a day is an estimate. The likely range for the average is 8.9 to 12.5, and some days will be busier.

- **Open loads.** Nine loads are still being worked and are left out. Even if the seven our checklist did not hold all turn out to be fraud, Dockmark still catches more than half and Pellam does not.

- **Vendor answers.** The requirements are scored on what the vendors told us. We have not seen Dockmark’s SOC 2 report.

#### Rollout

Table 6. Proposed plan. Owners are suggestions

| **When**           | **What**                                                                                                                                                                                                                                                                               | **Owner**            |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| By Oct 2           | Get Dockmark’s written answer on bank-change dates, its SOC 2 report and its connector lead time. Ask whether it can set a separate cut-off for first loads. Confirm BrokerDeck can send remit changes. If the dates do not hold up, this comes back to the group before anyone signs. | Malia, Terry         |
| By Oct 9           | Sign for 12 months, with the 2-business-day dispute commitment in the contract. The quote runs out October 30.                                                                                                                                                                         | Sara, Lawrence       |
| Oct 12 to 30       | Connect and test. If a call times out, re-send once. If there is still no score, the checklist decides. Train the desk and tell carriers what a hold means and how to clear it.                                                                                                        | Terry, Kelly, Latoya |
| Nov 2              | Go live, watching only. Compare daily flags with the back-test. No holds.                                                                                                                                                                                                              | Malia                |
| Nov 16             | Hold at 80, about 5 new holds a day.                                                                                                                                                                                                                                                   | Kelly                |
| Nov 30             | Hold at 71. If new holds average over 12 a day for two weeks, go to 73.                                                                                                                                                                                                                | Kelly, Sara          |
| Weekly from Nov 16 | Report holds, catches, time to clear and walk-offs, split by authority age and fleet size. The desk clears new and small carriers first.                                                                                                                                               | Malia, Latoya        |
| Early March 2027   | 90-day review. Decide whether to raise the cut-off for repeat carriers.                                                                                                                                                                                                                | Sara                 |
| End of Aug 2027    | Renew or leave. Notice is due 60 days before the November renewal.                                                                                                                                                                                                                     | Sara, Lawrence       |

The dates assume Dockmark can set up the connector in three weeks. Its quote gives no lead time. The checklist stays in place throughout, and it remains our main defense against double brokering until we have something better.
