# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-SCAR-26-031\_analysis.xlsx

[Open the file](output/CR-SCAR-26-031_analysis.xlsx) · Excel workbook, 730 KB

**Sheet: Summary**

| CR-SCAR-26-031  Analysis workbook |   |   |   |
|---|---|---|---|
| Osage Bend Cooler Works. PO 41877, S/N 4471 to 4496, model OBC-4R28. Supports the completed SCAR form. |   |   |   |
| Finding | Number | What it says | Where |
| Wall reduction with a new roll set, % | 7.1783 | Well inside the drawing's 5 to 8%. | Wear 1 |
| Change per 1,000 joints rolled, points | -0.9491 | Root cause. The set wears and each joint comes out lighter. No life limit in WI-14. | Wear 1, 2 |
| Share of the variation explained by joint count | 0.7454 | p value is below 1E-90. Header averages give the same slope. | Wear 1 |
| Gain on fitting a new set, RM-1 / RM-2, points | 2.1 / 2.5 | Same motor, dial not touched, same tube heat. The motor and the tubes are not the problem. | Wear 4 |
| First leak, joint count on the set | 1882 | No leaks in the 4,522 joints rolled before that count. | Wear 3 |
| Gauged joints below 5%, all marked ACC | 46 | Root cause of escape. The ID range 0.798 to 0.818 in. accepts about 1.7 to 10.9% wall reduction. | Escape 1, 2 |
| Estimated joints below 5% on the order | 888.091 | 44 leaked. The rest are still in the headers. | Verify 1 |
| Evening shift effect, points | -0.1386 | Not significant (p = 0.15). Past the first-leak count evening leaks less than day. | Other causes 2, 3 |
| Hole size effect, points per 0.001 in | 0.0014 | None. All 312 holes are in tolerance. | Other causes 1, 5 |
| New roll set limit, joints | 800 | Average stays 3 sd above 5% to the last joint. | Limits 2 |
| New header average limit, % | 6 | Plus every gauged joint 5.0 to 8.0%. It would have held all 10 leaking headers. | Limits 3 |
| Sections released / held | 6 / 20 | Release 4471 to 4476. Hold 4477 to 4496. | Disposition |
| Headers to re-roll | 28 | On 20 sections, 10 of which had passed the run test. | Disposition |
| Joints in 5 to 8% after the fix | 0.9921 | Nearly all the rest sit just above 8%, on new sets. | Verify 1 |
| How to follow it |   |   |   |
| Green tabs are the answers, blue tabs the working, grey tabs the data. Data sheets show the records as received, with calculated columns under lighter blue-grey headings. |   |   |   |
| Every calculated number is a live formula. Yellow cells are the limits we chose. |   |   |   |
| To check one joint: take hole, OD, ID before and ID after from Gauge, and work 1 - (hole - ID after) / (OD - ID before). |   |   |   |
| Assumptions |   |   |   |
| Joints were rolled in the order WI-14 5.1 gives (row 1 to 4, tube 1 to 28), and the tool log is in the order rolled, as its heading says. That fixes each joint's count on the set. |   |   |   |
| Spread about the line is normal. It checks out for the 312 joints (Shapiro-Wilk p = 0.35, run outside this workbook). |   |   |   |
| The wall reduction formula takes the tube as tight in the hole and the hole as not stretched. Readings are to 0.0005 in., which is about 0.23 points on a single reading. |   |   |   |
| Wear is linear over 0 to 3,144 joints. The four sets do not differ significantly in start or slope (p = 0.23, run outside this workbook). |   |   |   |
| Estimated counts of joints below 5% come from the fitted line. Only 312 of 5,824 joints were measured. |   |   |   |
| Data checks |   |   |   |
| Check | Result | Expected |   |
| Leaks listed against leaks in the section table | 44 | 44 |   |
| Headers found in the tool log | 52 | 52 |   |
| Joints on the order per the tool log | 5824 | 5824 |   |
| Gauge records where motor, set, shift and operator agree with the tool log | 312 | 312 |   |

**Sheet: Disposition**

| Disposition of all 26 sections, header by header |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each header must clear three checks: no leak at run test, the new gauge rule, and the wear curve. Fail any one and the whole header is re-rolled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section S/N | Package | Header | Set | First joint count | Last joint count | Avg wall red. % | Lowest gauged % | Gauged below 5% | Est. joints below 5% | Leaks | Leak check | Gauge rule | Wear curve | Header | Section |
| 4471 | CRC-2207 | A | EX-07 | 193 | 304 | 6.7033 | 5.8957 | 0 | 0.0009 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4471 | CRC-2207 | B | EX-08 | 321 | 432 | 6.8771 | 6.6362 | 0 | 0.003 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4472 | CRC-2207 | A | EX-07 | 305 | 416 | 7.0123 | 6.6975 | 0 | 0.0026 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4472 | CRC-2207 | B | EX-08 | 433 | 544 | 6.7824 | 6.2356 | 0 | 0.0079 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4473 | CRC-2208 | A | EX-07 | 417 | 528 | 6.5602 | 5.9497 | 0 | 0.0069 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4473 | CRC-2208 | B | EX-08 | 633 | 744 | 6.3657 | 5.977 | 0 | 0.04 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4474 | CRC-2208 | A | EX-07 | 529 | 640 | 6.5911 | 6.1644 | 0 | 0.0176 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4474 | CRC-2208 | B | EX-08 | 745 | 856 | 6.5601 | 6.1224 | 0 | 0.0919 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4475 | CRC-2209 | A | EX-07 | 785 | 896 | 6.4433 | 6.2069 | 0 | 0.1223 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4475 | CRC-2209 | B | EX-08 | 857 | 968 | 6.0788 | 5.6948 | 0 | 0.2008 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4476 | CRC-2209 | A | EX-07 | 897 | 1008 | 6.609 | 6.2645 | 0 | 0.2621 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4476 | CRC-2209 | B | EX-08 | 969 | 1080 | 6.0056 | 5.492 | 0 | 0.4166 | 0 | Pass | Pass | Pass | Leave as is | RELEASE |
| 4477 | CRC-2210 | A | EX-08 | 1225 | 1336 | 6.0986 | 5.7604 | 0 | 1.8243 | 0 | Pass | Pass | Fail | RE-ROLL | HOLD |
| 4477 | CRC-2210 | B | EX-07 | 1009 | 1120 | 5.9548 | 5.5046 | 0 | 0.5339 | 0 | Pass | Fail | Pass | RE-ROLL | HOLD |
| 4478 | CRC-2210 | A | EX-07 | 1121 | 1232 | 5.7256 | 5.467 | 0 | 1.0335 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4478 | CRC-2210 | B | EX-08 | 1337 | 1448 | 6.0071 | 5.6818 | 0 | 3.2065 | 0 | Pass | Pass | Fail | RE-ROLL | HOLD |
| 4479 | CRC-2211 | A | EX-07 | 1233 | 1344 | 6.2947 | 5.9633 | 0 | 1.9024 | 0 | Pass | Pass | Fail | RE-ROLL | HOLD |
| 4479 | CRC-2211 | B | EX-08 | 1449 | 1560 | 5.5973 | 4.5767 | 1 | 5.3666 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4480 | CRC-2211 | A | EX-08 | 1561 | 1672 | 6.2337 | 5.9361 | 0 | 8.5605 | 0 | Pass | Pass | Fail | RE-ROLL | HOLD |
| 4480 | CRC-2211 | B | EX-07 | 1513 | 1624 | 5.5503 | 4.9774 | 1 | 7.0487 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4481 | CRC-2212 | A | EX-08 | 1673 | 1784 | 5.4451 | 5.1919 | 0 | 13.0285 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4481 | CRC-2212 | B | EX-07 | 1625 | 1736 | 5.4922 | 5.2752 | 0 | 10.9444 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4482 | CRC-2212 | A | EX-07 | 1737 | 1848 | 5.3737 | 4.8055 | 1 | 16.2241 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4482 | CRC-2212 | B | EX-08 | 1785 | 1896 | 5.1604 | 4.3779 | 1 | 18.9419 | 1 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4483 | CRC-2213 | A | EX-07 | 1921 | 2032 | 5.3345 | 4.5767 | 3 | 28.1189 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4483 | CRC-2213 | B | EX-08 | 2017 | 2128 | 5.5378 | 5.0343 | 0 | 35.7906 | 1 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4484 | CRC-2213 | A | EX-09 | 1 | 112 | 7.4046 | 7.0938 | 0 | 0.0001 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4484 | CRC-2213 | B | EX-08 | 2129 | 2240 | 4.9421 | 4.3182 | 3 | 45.6822 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4485 | CRC-2214 | A | EX-08 | 2241 | 2352 | 4.8564 | 4.3578 | 3 | 56.1302 | 2 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4485 | CRC-2214 | B | EX-09 | 113 | 224 | 7.1597 | 6.6667 | 0 | 0.0004 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4486 | CRC-2214 | A | EX-08 | 2353 | 2464 | 4.9845 | 4.1475 | 3 | 66.571 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4486 | CRC-2214 | B | EX-09 | 345 | 456 | 6.8162 | 6.422 | 0 | 0.0037 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4487 | CRC-2215 | A | EX-09 | 457 | 568 | 6.8968 | 6.3781 | 0 | 0.0097 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4487 | CRC-2215 | B | EX-08 | 2585 | 2696 | 4.6613 | 4.1379 | 4 | 85.8538 | 6 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4488 | CRC-2215 | A | EX-09 | 569 | 680 | 6.3495 | 5.9361 | 0 | 0.0242 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4488 | CRC-2215 | B | EX-08 | 2697 | 2808 | 4.273 | 3.8636 | 5 | 93.2223 | 8 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4489 | CRC-2216 | A | EX-09 | 849 | 960 | 6.2699 | 5.6689 | 0 | 0.1902 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4489 | CRC-2216 | B | EX-08 | 2809 | 2920 | 4.6465 | 4.0632 | 4 | 99.0988 | 5 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4490 | CRC-2216 | A | EX-09 | 961 | 1072 | 6.1908 | 5.9091 | 0 | 0.3961 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4490 | CRC-2216 | B | EX-08 | 2921 | 3032 | 4.5029 | 3.6613 | 4 | 103.533 | 7 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4491 | CRC-2217 | A | EX-08 | 3033 | 3144 | 4.6474 | 3.972 | 4 | 106.698 | 12 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4491 | CRC-2217 | B | EX-09 | 1241 | 1352 | 6.2402 | 5.4795 | 0 | 1.9834 | 0 | Pass | Pass | Fail | RE-ROLL | HOLD |
| 4492 | CRC-2217 | A | EX-10 | 1 | 112 | 7.1047 | 6.6975 | 0 | 0.0001 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4492 | CRC-2217 | B | EX-09 | 1353 | 1464 | 5.5583 | 4.8499 | 1 | 3.4616 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4493 | CRC-2218 | A | EX-10 | 205 | 316 | 7.0723 | 6.6667 | 0 | 0.001 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4493 | CRC-2218 | B | EX-09 | 1465 | 1576 | 5.6685 | 5.2752 | 0 | 5.7535 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4494 | CRC-2218 | A | EX-10 | 317 | 428 | 6.7971 | 5.9633 | 0 | 0.0029 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4494 | CRC-2218 | B | EX-09 | 1713 | 1824 | 5.2602 | 4.5977 | 3 | 14.9689 | 0 | Pass | Fail | Fail | RE-ROLL | HOLD |
| 4495 | CRC-2219 | A | EX-09 | 1825 | 1936 | 5.4675 | 4.9774 | 1 | 21.4177 | 1 | Fail | Fail | Fail | RE-ROLL | HOLD |
| 4495 | CRC-2219 | B | EX-10 | 521 | 632 | 6.7188 | 6.2212 | 0 | 0.0165 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4496 | CRC-2219 | A | EX-10 | 633 | 744 | 6.4544 | 5.5944 | 0 | 0.04 | 0 | Pass | Pass | Pass | Leave as is | HOLD |
| 4496 | CRC-2219 | B | EX-09 | 1937 | 2048 | 4.8406 | 4.388 | 4 | 29.3346 | 1 | Fail | Fail | Fail | RE-ROLL | HOLD |
| The three checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leak check: no leaking joint in the header at run test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gauge rule: all six gauged joints at 5.0% or more, and their average at 6.0% or more. This is the new WI-14 acceptance rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wear curve: fewer than one joint of the 112 expected below 5%, from the joint count on the set. Needed because six joints cannot vouch for 112: with none of six below 5%, up to 39% of the header still could be (95% confidence). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seven headers are left as is at counts between 801 and 1,080, past the new 800 limit. The limit has margin built in for future work. These headers were judged on their own gauging, leak test and count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Wear**

| Root cause: wall reduction falls with the number of joints on the roll set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wall reduction % = 100 x \[1 - (hole dia - finished ID) / (tube OD - tube ID before)\]. Joint count = joints already rolled on that set plus this joint's place in the header. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Straight-line fit, 312 gauged joints |   |   |   |   |   |   |   |   |   | Chart data (copied from Gauge) |   |   |   |   |   |
| Quantity | Value |   |   |   |   |   |   |   |   | Count | EX-07 | EX-08 | EX-09 | EX-10 | Line x |
| Wall reduction with a new set, % | 7.1783 |   |   |   |   |   |   |   |   | 193 | 6.6667 |   |   |   | 0 |
| Change per 1,000 joints, points | -0.9491 |   |   |   |   |   |   |   |   | 229 | 7.5688 |   |   |   | 3200 |
| Spread of single joints about the line (sd), points | 0.4495 |   |   |   |   |   |   |   |   | 230 | 6.1785 |   |   |   |   |
| R squared | 0.7454 |   |   |   |   |   |   |   |   | 241 | 7.0136 |   |   |   |   |
| Joints in fit | 312 |   |   |   |   |   |   |   |   | 253 | 6.8966 |   |   |   |   |
| Std error of the slope | 0.0315 |   |   |   |   |   |   |   |   | 304 | 5.8957 |   |   |   |   |
| t value of the slope | -30.1255 |   |   |   |   |   |   |   |   | 321 |   | 7.1594 |   |   |   |
| p value | 0 |   |   |   |   |   |   |   |   | 343 |   | 6.865 |   |   |   |
| Upper 95% value for the spread, points | 0.4815 |   |   |   |   |   |   |   |   | 372 |   | 6.9767 |   |   |   |
| The six joints in a header share a set, shift and heat. So the fit was repeated on the 52 header averages: |   |   |   |   |   |   |   |   |   | 402 |   | 6.6362 |   |   |   |
| Change per 1,000 joints, header averages | -0.9496 |   |   |   |   |   |   |   |   | 422 |   | 6.8966 |   |   |   |
| R squared, header averages | 0.9294 |   |   |   |   |   |   |   |   | 432 |   | 6.7285 |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 305 | 6.7599 |   |   |   |   |
| 2. Each set fitted on its own |   |   |   |   |   |   |   |   |   | 340 | 7.3059 |   |   |   |   |
| Set | Gauged joints | New-set value % | Change per 1,000 | Last count in log | Leaks |   |   |   |   | 343 | 6.9284 |   |   |   |   |
| EX-07 | 78 | 7.1424 | -0.9425 | 2032 | 0 |   |   |   |   | 355 | 7.0258 |   |   |   |   |
| EX-08 | 126 | 7.1269 | -0.9039 | 3144 | 42 |   |   |   |   | 375 | 6.6975 |   |   |   |   |
| EX-09 | 78 | 7.3581 | -1.1465 | 2048 | 2 |   |   |   |   | 415 | 7.3563 |   |   |   |   |
| EX-10 | 30 | 7.1943 | -0.9291 | 744 | 0 |   |   |   |   | 434 |   | 6.4815 |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 463 |   | 6.6667 |   |   |   |
| 3. By joint count: gauging and leaks together |   |   |   |   |   |   |   |   |   | 467 |   | 7.2893 |   |   |   |
| Joint count on set | From | To | Gauged joints | Average % | Gauged below 5% | Share below 5% | Joints shipped | Leaks | Leaks per 100 joints | 480 |   | 6.2356 |   |   |   |
| 1 to 400 | 1 | 400 | 47 | 7.0207 | 0 | 0 | 876 | 0 | 0 | 488 |   | 6.682 |   |   |   |
| 401 to 800 | 401 | 800 | 60 | 6.6196 | 0 | 0 | 1100 | 0 | 0 | 544 |   | 7.3394 |   |   |   |
| 801 to 1,200 | 801 | 1200 | 48 | 6.1688 | 0 | 0 | 904 | 0 | 0 | 419 | 6.6362 |   |   |   |   |
| 1,201 to 1,600 | 1201 | 1600 | 50 | 5.9262 | 3 | 0.06 | 944 | 0 | 0 | 459 | 6.3529 |   |   |   |   |
| 1,601 to 1,881 | 1601 | 1881 | 36 | 5.4448 | 4 | 0.1111 | 698 | 0 | 0 | 464 | 5.9497 |   |   |   |   |
| 1,882 to 2,400 | 1882 | 2400 | 36 | 5.1319 | 15 | 0.4167 | 678 | 6 | 0.885 | 492 | 6.6667 |   |   |   |   |
| 2,401 to 2,800 | 2401 | 2800 | 16 | 4.6157 | 11 | 0.6875 | 280 | 14 | 5 | 502 | 6.4665 |   |   |   |   |
| 2,801 to 3,144 | 2801 | 3144 | 19 | 4.5737 | 13 | 0.6842 | 344 | 24 | 6.9767 | 528 | 7.2893 |   |   |   |   |
| Total |   |   | 312 |   | 46 |   | 5824 | 44 |   | 633 |   | 6.25 |   |   |   |
| First leaking joint is at count | 1882 | Band 5 stops one joint before it. |   |   |   |   |   |   |   | 675 |   | 5.977 |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 700 |   | 6.2356 |   |   |   |
| 4. New set fitted, same motor, dial not touched, same tube heat |   |   |   |   |   |   |   |   |   | 713 |   | 6.2791 |   |   |   |
| Change | Header before | Header after | Avg before % | Avg after % | Gain, points | t | p value |   |   | 723 |   | 6.4073 |   |   |   |
| RM-1, Sept 18: EX-07 to EX-09, heat K25093 | 4483-A | 4484-A | 5.3345 | 7.4046 | 2.0701 | 6.6731 | 0.0002 |   |   | 743 |   | 7.0455 |   |   |   |
| RM-2, Oct 13: EX-08 to EX-10, heat K25166, same operator and shift | 4491-A | 4492-A | 4.6474 | 7.1047 | 2.4572 | 9.5826 | 0 |   |   | 529 | 6.3084 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 552 | 6.5268 |   |   |   |   |
| 5. In every leaking section the leaks are all on the header with the higher joint count |   |   |   |   |   |   |   |   |   | 576 | 6.8966 |   |   |   |   |
| Section | Count A (last joint) | Count B (last joint) | Leaks A | Leaks B | Leaks on higher-count header only? |   |   |   |   | 585 | 6.1644 |   |   |   |   |
| 4482 | 1848 | 1896 | 0 | 1 | Yes |   |   |   |   | 630 | 6.4073 |   |   |   |   |
| 4483 | 2032 | 2128 | 0 | 1 | Yes |   |   |   |   | 640 | 7.243 |   |   |   |   |
| 4485 | 2352 | 224 | 2 | 0 | Yes |   |   |   |   | 746 |   | 6.422 |   |   |   |
| 4487 | 568 | 2696 | 0 | 6 | Yes |   |   |   |   | 780 |   | 7.0938 |   |   |   |
| 4488 | 680 | 2808 | 0 | 8 | Yes |   |   |   |   | 784 |   | 6.9606 |   |   |   |
| 4489 | 960 | 2920 | 0 | 5 | Yes |   |   |   |   | 805 |   | 6.5116 |   |   |   |
| 4490 | 1072 | 3032 | 0 | 7 | Yes |   |   |   |   | 825 |   | 6.1224 |   |   |   |
| 4491 | 3144 | 1352 | 12 | 0 | Yes |   |   |   |   | 855 |   | 6.25 |   |   |   |
| 4495 | 1936 | 632 | 1 | 0 | Yes |   |   |   |   | 785 | 6.2069 |   |   |   |   |
| 4496 | 744 | 2048 | 0 | 1 | Yes |   |   |   |   | 795 | 6.4665 |   |   |   |   |
| Sections where this holds | 10 | Chance of 10 out of 10 by luck: |   |   | 0.001 |   |   |   |   | 824 | 6.25 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 851 | 6.4516 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 864 | 6.4665 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 894 | 6.8182 |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 857 |   | 6.4965 |   |   |   |
|   |   |   |   |   |   |   |   |   |   | 882 |   | 5.7471 |   |   |   |

… (256 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Escape**

| Why the gauging passed these headers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WI-14 Rev D accepts on finished ID, 0.798 to 0.818 in. That number alone does not tell you wall reduction. |   |   |   |   |   |   |   |   |   |
| 1. What the WI-14 range means in wall reduction |   |   |   |   |   |   |   |   |   |
| Average joint on this order | Value |   |   |   |   |   |   |   |   |
| Hole dia, in | 1.0124 |   |   |   |   |   |   |   |   |
| OD minus ID before (two walls), in | 0.2182 |   |   |   |   |   |   |   |   |
| WI-14 low limit, ID in | 0.798 |   |   |   |   |   |   |   |   |
| WI-14 high limit, ID in | 0.818 |   |   |   |   |   |   |   |   |
| Wall reduction at 0.798, % | 1.7459 |   |   |   |   |   |   |   |   |
| Wall reduction at 0.818, % | 10.9127 |   |   |   |   |   |   |   |   |
| ID for 5%, average joint, in | 0.8051 |   |   |   |   |   |   |   |   |
| ID for 8%, average joint, in | 0.8116 |   |   |   |   |   |   |   |   |
| 2. What the gauging did on this order |   |   |   |   |   |   |   |   |   |
| Joints gauged | 312 |   |   |   |   |   |   |   |   |
| Joints marked ACC | 312 |   |   |   |   |   |   |   |   |
| Joints that were below 5% | 46 |   |   |   |   |   |   |   |   |
| Share below 5% | 0.1474 |   |   |   |   |   |   |   |   |
| Headers with at least one gauged joint below 5% | 17 |   |   |   |   |   |   |   |   |
| Joints above 8% | 1 |   |   |   |   |   |   |   |   |
| Lowest finished ID recorded, in | 0.7995 |   |   |   |   |   |   |   |   |
| Joints where the tube would pass 0.798 before or just as it touched the hole | 13 | Contact ID = ID before + hole - OD. |   |   |   |   |   |   |   |
| 3. Leaking joints that were gauged, and passed |   |   |   |   |   |   |   |   |   |
| Joint | Hole | OD | ID before | ID after | WI-14 range | WI-14 result | Wall red. % | Lowest ID for 5% | Leak |
| 4482-B, joint 4-14 (record 143) | 1.013 | 1.001 | 0.784 | 0.8055 | 0.798-0.818 | ACC | 4.3779 | 0.8068 | Slow weep |
| 4488-B, joint 4-11 (record 215) | 1.0135 | 1.0005 | 0.7805 | 0.802 | 0.798-0.818 | ACC | 3.8636 | 0.8045 | Steady bubbles |
| 4489-B, joint 3-3 (record 226) | 1.013 | 0.998 | 0.7805 | 0.805 | 0.798-0.818 | ACC | 4.3678 | 0.8064 | Slow weep |
| 4490-B, joint 1-1 (record 235) | 1.0125 | 1 | 0.7815 | 0.802 | 0.798-0.818 | ACC | 3.6613 | 0.8049 | Slow weep |
| 4. Would a tighter ID range have been enough? No |   |   |   |   |   |   |   |   |   |
| Lowest ID accepted, in | Below 5% but accepted | 5% or more but rejected |   |   |   |   |   |   |   |
| 0.798 | 46 | 0 |   |   |   |   |   |   |   |
| 0.804 | 25 | 17 |   |   |   |   |   |   |   |
| 0.805 | 16 | 40 |   |   |   |   |   |   |   |
| 0.806 | 7 | 70 |   |   |   |   |   |   |   |
| 0.807 | 2 | 94 |   |   |   |   |   |   |   |
| Hole size, OD and tube ID vary joint to joint, so the same finished ID can be 4% on one joint and 6% on the next. Every joint needs its own limit. Form F-14A already records the three sizes needed. |   |   |   |   |   |   |   |   |   |
| 5. Other gaps that let it through |   |   |   |   |   |   |   |   |   |
| WI-14 4.2: no trial joint if tube size and dial stay the same. A worn set, or a new one, is never checked. |   |   |   |   |   |   |   |   |   |
| WI-14 5.4: rolls are changed only when chipped, cracked, galled or stuck. There is no life limit, and Form F-14B has no running count. |   |   |   |   |   |   |   |   |   |
| WI-14 6.3: a low joint is re-rolled on its own. Nothing says to look at the rest of the header or stop the set. |   |   |   |   |   |   |   |   |   |
| Tool log, Sept 30, 4488-B: "Motor kicking out quick, OK on gauge". The sign was seen and the ID range overruled it. 8 joints leaked there. |   |   |   |   |   |   |   |   |   |
| Hydro: 845 psig for 30 minutes, water, ambient. All 44 leaks passed it and showed only after a 4 hour loaded run and cool down. |   |   |   |   |   |   |   |   |   |
| 6. Other tube sizes in the same WI-14 table |   |   |   |   |   |   |   |   |   |
| 1 in. x 14 BWG (0.083 wall), range 0.848 to 0.868. In a 1.014 hole the tube touches at 0.834 + 0.014 = 0.848, so the low limit accepts a joint with no wall reduction at all. Assumes nominal tube and the same hole size as 4R28-H1. The 3/4 in. range could not be checked: no 3/4 in. hole drawing in … |   |   |   |   |   |   |   |   |   |

**Sheet: Other causes**

| Other causes, each tested against the gauge records and leak log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Effects are in points of wall reduction, with the other factors held equal. p below 0.05 means unlikely to be chance. |   |   |   |   |   |   |   |   |
| 1. All factors in one model, 312 gauged joints |   |   |   |   |   |   |   |   |
| Factor | Effect, points | Std error | t | p value | Reading |   |   |   |
| Joint count on set, per 1,000 | -0.9347 | 0.0359 | -26.0225 | 0 | Cause |   |   |   |
| Evening shift instead of day | -0.1385 | 0.081 | -1.7087 | 0.0885 | Not a cause |   |   |   |
| Heat K25093 instead of K24817 | 0.0262 | 0.0709 | 0.3703 | 0.7114 | Not a cause |   |   |   |
| Heat K25166 instead of K24817 | 0.0598 | 0.0792 | 0.7551 | 0.4508 | Not a cause |   |   |   |
| Motor RM-2 instead of RM-1 | 0.1348 | 0.0626 | 2.154 | 0.032 | RM-2 rolls slightly heavier, wrong direction |   |   |   |
| Header B instead of A | -0.1663 | 0.0583 | -2.8513 | 0.0047 | Real but small, see note |   |   |   |
| Hole size, per 0.001 in larger | 0.0014 | 0.0249 | 0.0566 | 0.9549 | Not a cause |   |   |   |
| 2. Same model on the 52 header averages (the stricter test for shift, heat and motor) |   |   |   |   |   |   |   |   |
| Factor | Effect, points | Std error | t | p value |   |   |   |   |
| Joint count on set, per 1,000 | -0.9352 | 0.0415 | -22.5456 | 0 |   |   |   |   |
| Evening shift instead of day | -0.1386 | 0.0934 | -1.4835 | 0.1449 |   |   |   |   |
| Heat K25093 instead of K24817 | 0.0261 | 0.0812 | 0.321 | 0.7497 |   |   |   |   |
| Heat K25166 instead of K24817 | 0.0622 | 0.0915 | 0.6799 | 0.5 |   |   |   |   |
| Motor RM-2 instead of RM-1 | 0.1339 | 0.0722 | 1.8541 | 0.0703 |   |   |   |   |
| Header B instead of A | -0.1652 | 0.0672 | -2.4567 | 0.0179 |   |   |   |   |
| Header B comes out about 0.17 points lighter than A at the same joint count. Nothing in the records explains it. EX-08 lost about 2.8 points over its life, so this does not cause the leaks, and the new gauge rule covers both headers. |   |   |   |   |   |   |   |   |
| 3. Shift: why the yard sees evening, and what happens when the joint count is matched |   |   |   |   |   |   |   |   |
| Joint count on set | From | To | Day: joints | Day: leaks | Day: per 100 | Evening: joints | Evening: leaks | Evening: per 100 |
| All joints (what the yard sees) | 1 | 3200 | 4144 | 17 | 0.4102 | 1680 | 27 | 1.6071 |
| Set limit or less | 1 | 800 | 1304 | 0 | 0 | 672 | 0 | 0 |
| From limit to before the first leak | 801 | 1881 | 2434 | 0 | 0 | 112 | 0 | 0 |
| First leak and beyond | 1882 | 3200 | 406 | 17 | 4.1872 | 896 | 27 | 3.0134 |
| Gauged wall reduction, % | From | To | Day: gauged | Day: avg % | Day: avg count | Evening: gauged | Evening: avg % | Evening: avg count |
| Set limit or less | 1 | 800 | 71 | 6.8192 | 423 | 36 | 6.7495 | 430.944 |
| 1,601 to 2,400 | 1601 | 2400 | 41 | 5.4318 | 1810.59 | 31 | 5.0986 | 2044.84 |
| 2,401 and over | 2401 | 3200 | 12 | 4.4671 | 2705.42 | 23 | 4.6585 | 2857.96 |
| Evening headers rolled on sets past 1,600 joints | 9 | of | 15 | Day: | 8 | of | 37 |   |
| 4. Tube heat: gauged wall reduction at matched joint count |   |   |   |   |   |   |   |   |
| Heat | Set limit or less: gauged | Avg % | 1,601 to 2,400: gauged | Avg % | 2,401 and over: gauged | Avg % | Leaks | Cert yield psi / HRB |
| K24817 | 47 | 6.6915 | 5 | 5.7909 | 0 | none rolled | 0 | 33,400 / 61 |
| K25093 | 30 | 6.9254 | 49 | 5.2734 | 23 | 4.6021 | 23 | 34,900 / 64 |
| K25166 | 30 | 6.8295 | 18 | 5.1894 | 12 | 4.5752 | 21 | 34,200 / 63 |
| K24817 never leaked because no header in it was rolled past 1,672 joints on the set. All three certs meet SA-179 (26,000 psi yield min, HRB 72 max). |   |   |   |   |   |   |   |   |
| 5. Hole size |   |   |   |   |   |   |   |   |
| Hole dia, in | From | To | Gauged joints | Avg wall red. % | Avg joint count | Avg residual, points |   |   |
| 1.0100 to 1.0115 | 1.01 | 1.0115 | 85 | 6.0713 | 1201.09 | 0.0329 |   |   |
| 1.0120 to 1.0125 | 1.012 | 1.0125 | 116 | 5.9253 | 1308.86 | -0.0107 |   |   |
| 1.0130 to 1.0135 | 1.013 | 1.0135 | 85 | 5.8739 | 1333.65 | -0.0387 |   |   |
| 1.0140 to 1.0150 | 1.014 | 1.015 | 26 | 6.0924 | 1214.31 | 0.0666 |   |   |
| Smallest hole recorded, in | 1.01 |   |   |   |   |   |   |   |
| Largest hole recorded, in | 1.015 |   |   |   |   |   |   |   |
| Drawing limits, in | 1.010 to 1.016 |   |   |   |   |   |   |   |
| Correlation, hole size with wall reduction | -0.0157 |   |   |   |   |   |   |   |
| Average hole, headers that leaked, in | 1.0125 |   |   |   |   |   |   |   |
| Average hole, headers that did not leak, in | 1.0124 |   |   |   |   |   |   |   |
| 6. Gauge, rolling position, lubrication |   |   |   |   |   |   |   |   |
| Check | Average residual, points | Compared with | Difference | p value |   |   |   |   |
| Bore gauge anvils renewed Sept 11 (record 134): after, before | -0.0008 | 0.0011 | -0.0019 | 0.9706 |   |   |   |   |
| Header row 1 | -0.0023 | 0 | -0.0023 |   |   |   |   |   |
| Header row 2 | -0.0329 | 0 | -0.0329 |   |   |   |   |   |
| Header row 3 | 0.0167 | 0 | 0.0167 |   |   |   |   |   |
| Header row 4 | 0.0142 | 0 | 0.0142 |   |   |   |   |   |
| Place in the 10-joint lubrication cycle, change per joint | -0.0038 |   |   |   |   |   |   |   |
| Assumes the expander was dipped at joints 1, 11, 21 and so on, as WI-14 5.2 asks. |   |   |   |   |   |   |   |   |
| 7. Not recorded, so not tested directly |   |   |   |   |   |   |   |   |
| Hole finish, groove depth, tube-end cleaning and roll depth were not recorded. Against them: wall reduction came back on the first header after each new set, on both motors, with hole preparation unchanged (Wear, section 4). |   |   |   |   |   |   |   |   |

**Sheet: Limits**

| Limits for WI-14 Rev E, and where each one comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are the chosen limits. Change one and every sheet that uses it follows. |   |   |   |   |   |   |   |
| 1. What we start from |   |   |   |   |   |   |   |
| Quantity | Value | Source |   |   |   |   |   |
| Lowest wall reduction allowed, % | 5 | Drawing 4R28-H1 Rev B, note 4 |   |   |   |   |   |
| Highest wall reduction allowed, % | 8 | Drawing 4R28-H1 Rev B, note 4 |   |   |   |   |   |
| New-set wall reduction, % | 7.1783 | Wear, section 1 |   |   |   |   |   |
| Change per 1,000 joints, points | -0.9491 | Wear, section 1 |   |   |   |   |   |
| Spread of single joints (sd), points | 0.4495 | Wear, section 1 |   |   |   |   |   |
| 2. Roll set life |   |   |   |   |   |   |   |
| Average needed for 3 sd above 5% | 6.3485 |   |   |   |   |   |   |
| Joint count where the line reaches that | 874.237 |   |   |   |   |   |   |
| CHOSEN LIMIT, joints per set | 800 | Rounded down from the line above to a number the bench can work to. Seven headers = 784 joints. |   |   |   |   |   |
| Whole headers of this model inside the limit | 7 | Do not start a header that would take the set past the limit. |   |   |   |   |   |
| Average at the last joint allowed, % | 6.419 |   |   |   |   |   |   |
| sd above 5% at that joint | 3.1567 |   |   |   |   |   |   |
| Same, using the upper 95% spread | 2.9472 |   |   |   |   |   |   |
| What each life limit would give |   |   |   |   |   |   |   |
| Joints per set | Average at last joint % | sd above 5% | Below 5% at last joint | Below 5%, average over life | Above 8%, average over life | Est. joints below 5% in 2,688 | Headers per set |
| 0 | 7.1783 | 4.8458 | 0 | 0 | 0.0338 | 0.0017 | 0 |
| 200 | 6.9885 | 4.4236 | 0 | 0 | 0.0214 | 0.0057 | 1 |
| 400 | 6.7986 | 4.0013 | 0 | 0 | 0.0143 | 0.0223 | 3 |
| 600 | 6.6088 | 3.579 | 0.0002 | 0 | 0.0103 | 0.0905 | 5 |
| 800 | 6.419 | 3.1567 | 0.0008 | 0.0001 | 0.0078 | 0.347 | 7 |
| 1000 | 6.2292 | 2.7345 | 0.0031 | 0.0004 | 0.0063 | 1.2092 | 8 |
| 1200 | 6.0394 | 2.3122 | 0.0104 | 0.0014 | 0.0052 | 3.7596 | 10 |
| 1400 | 5.8495 | 1.8899 | 0.0294 | 0.0038 | 0.0045 | 10.3468 | 12 |
| 1600 | 5.6597 | 1.4676 | 0.0711 | 0.0094 | 0.0039 | 25.1535 | 14 |
| 2000 | 5.2801 | 0.6231 | 0.2666 | 0.0385 | 0.0031 | 103.572 | 17 |
| 2400 | 4.9005 | -0.2214 | 0.5876 | 0.1026 | 0.0026 | 275.855 | 21 |
| 2800 | 4.5208 | -1.066 | 0.8568 | 0.1929 | 0.0022 | 518.455 | 25 |
| 3200 | 4.1412 | -1.9105 | 0.972 | 0.2845 | 0.002 | 764.789 | 28 |
| "Average over life" takes the chance for each joint count from 1 to the limit, then averages them. |   |   |   |   |   |   |   |
| 3. Header average of six gauged joints |   |   |   |   |   |   |   |
| CHOSEN LIMIT, average of six, % | 6 | Each of the six must also be 5.0 to 8.0%. |   |   |   |   |   |
| sd of a six-joint average | 0.1835 |   |   |   |   |   |   |
| Good header (set at its limit) wrongly held | 0.0112 |   |   |   |   |   |   |
| Header averaging 5.5% wrongly passed | 0.0032 |   |   |   |   |   |   |
| Headers on this order the rule would have held | 23 |   |   |   |   |   |   |
| of those, headers that leaked (10 leaked) | 10 |   |   |   |   |   |   |
| headers within the set limit wrongly held as low | 0 |   |   |   |   |   |   |
| Headers held for a joint above 8% (4484-A) | 1 |   |   |   |   |   |   |
| 4. Trial joints after a new set, motor, dial or tube size |   |   |   |   |   |   |   |
| Trial joints | 5 | Measure hole, OD and ID before, ID after. The test block has to be drilled and grooved to 4R28-H1. |   |   |   |   |   |
| 3 sd for that average | 0.6031 |   |   |   |   |   |   |
| Calculated low limit for the average, % | 6.5752 |   |   |   |   |   |   |
| Calculated high limit for the average, % | 7.7814 |   |   |   |   |   |   |
| CHOSEN low limit, new set, % | 6.6 |   |   |   |   |   |   |
| CHOSEN high limit, % | 7.8 |   |   |   |   |   |   |
| Low limit when a part-used set goes back on, % | 6 |   |   |   |   |   |   |
| 5. Finished ID limits at the bench, worked for each joint |   |   |   |   |   |   |   |
| Lowest finished ID = hole dia - 0.95 x (OD - ID before).   Highest finished ID = hole dia - 0.92 x (OD - ID before). |   |   |   |   |   |   |   |
| Example: gauge record 1 (4471-A, joint 1-1) | Hole | OD | ID before | Lowest ID | Highest ID | ID found | Wall red. % |
| Read off Gauge row 6 | 1.0125 | 1 | 0.7825 | 0.8059 | 0.8124 | 0.8095 | 6.6667 |
| 6. Roll sets needed |   |   |   |   |   |   |   |
| Headers in the 12-section release | 24 |   |   |   |   |   |   |
| Sets for the release | 4 |   |   |   |   |   |   |
| Headers to re-roll at Cimarron Ridge | 28 |   |   |   |   |   |   |
| Sets for the re-roll | 4 |   |   |   |   |   |   |
| EX-09 count at Oct 23 (over the limit) | 2048 |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Verify**

| Expected quality, and how the 12-section release verifies the fix |   |   |   |
|---|---|---|---|
| 12 sections = 24 headers = 2,688 joints, starting December 1. |   |   |   |
| 1. Joint quality expected after the fix (set limit 800) |   |   |   |
| Measure | This order | After the fix | How it was worked out |
| Average wall reduction, % | 5.9654 | 6.7986 | Fitted line, averaged over the joints rolled |
| Joints below 5%, share | 0.1525 | 0.0001 | Normal spread about the line |
| Joints above 8%, share | 0.0022 | 0.0078 | Same. These are new-set joints. |
| Joints in 5 to 8%, share | 0.8453 | 0.9921 |   |
| Joints below 5%, number | 888.091 | 0.347 | 5,824 joints shipped; 2,688 in the next release |
| Joints above 8%, number | 12.7794 | 21.0208 | Highest expected about 8.6% (see below) |
| Leaks at run test | 44 | 0 | No joint leaked below count 1,882 |
| Joints on this order at a count of 800 or less | 1976 |   |   |
| leaks among them | 0 |   |   |
| upper 95% leak rate (zero found) | 0.0015 |   |   |
| New-set joint, 1 in 1,000 high value, % | 8.5674 |   |   |
| 2. Why zero leaks on the 12 sections would not prove the fix by itself |   |   |   |
| Joints in the release | 2688 |   |   |
| Joints per motor, if each ran one new set for the whole job | 1344 |   |   |
| Count at the first leak on this order | 1882 |   |   |
| So one new set per motor with no other change would also give | zero leaks | The proof has to come from wall reduction. |   |
| 3. Sample size |   |   |   |
| Share below 5% we want to rule out | 0.01 |   |   |
| Joints needed with none below 5%, 95% confidence | 299 |   |   |
| Headers | 24 |   |   |
| Joints per header | 13 |   |   |
| Total joints gauged | 312 |   |   |
| Upper 95% share below 5% if none found | 0.0096 |   |   |
| Chance a sound process still shows one below 5% | 0.0395 |   |   |
| Joints above 8% to expect in the sample | 2.4399 |   |   |
| 4. The SCAR closes when all of these are met on the 12 sections |   |   |   |
| 1. Tool log shows no roll set past 800 joints, and five passing trial joints for every set. |   |   |   |
| 2. 312 joints gauged, 13 per header: one in the first three, one in the last three, 11 spread between. None below 5.0%. |   |   |   |
| 3. Every header averages 6.0% or more, including the last header on each set. |   |   |   |
| 4. Joints above 8.0% are listed, and each one is dispositioned with Cimarron Ridge Engineering. |   |   |   |
| 5. Zero leaks on all 2,688 joints at 600 psig nitrogen, after the 4 hour loaded run and cool down. |   |   |   |

**Sheet: Rework targets**

| Rework gauge sheet: finished ID to accept at the joints with known starting sizes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Only these six joints per header had hole, OD and ID recorded before rolling, so only these give a direct wall reduction after re-roll. |   |   |   |   |   |   |   |   |   |   |   |   |
| Enter the new ID in the yellow column. Accept the header when all six are 5.0 to 8.0% and their average is 6.0% or more. |   |   |   |   |   |   |   |   |   |   |   |   |
| Section S/N | Header | Row | Tube | Hole (in) | OD minus ID before (in) | ID now (in) | Wall red. now % | Lowest ID, 5% (in) | Highest ID, 8% (in) | Gauge as, lowest to highest | ID after re-roll (in) | Wall red. after % |
| 4477 | A | 1 | 2 | 1.0125 | 0.217 | 0.808 | 5.7604 | 0.8064 | 0.8129 | 0.8065 - 0.8125 |   |   |
| 4477 | A | 1 | 22 | 1.0135 | 0.218 | 0.809 | 6.1927 | 0.8064 | 0.8129 | 0.8065 - 0.8125 |   |   |
| 4477 | A | 2 | 24 | 1.0135 | 0.2165 | 0.8095 | 5.7737 | 0.8078 | 0.8143 | 0.8080 - 0.8140 |   |   |
| 4477 | A | 4 | 1 | 1.0125 | 0.2175 | 0.809 | 6.4368 | 0.8059 | 0.8124 | 0.8060 - 0.8120 |   |   |
| 4477 | A | 4 | 6 | 1.0135 | 0.218 | 0.809 | 6.1927 | 0.8064 | 0.8129 | 0.8065 - 0.8125 |   |   |
| 4477 | A | 4 | 26 | 1.013 | 0.2165 | 0.81 | 6.2356 | 0.8073 | 0.8138 | 0.8075 - 0.8135 |   |   |
| 4477 | B | 1 | 2 | 1.0115 | 0.217 | 0.809 | 6.682 | 0.8054 | 0.8119 | 0.8055 - 0.8115 |   |   |
| 4477 | B | 2 | 10 | 1.0105 | 0.217 | 0.8055 | 5.53 | 0.8044 | 0.8109 | 0.8045 - 0.8105 |   |   |
| 4477 | B | 3 | 17 | 1.014 | 0.216 | 0.8105 | 5.787 | 0.8088 | 0.8153 | 0.8090 - 0.8150 |   |   |
| 4477 | B | 3 | 26 | 1.014 | 0.2175 | 0.81 | 6.2069 | 0.8074 | 0.8139 | 0.8075 - 0.8135 |   |   |
| 4477 | B | 4 | 12 | 1.013 | 0.216 | 0.81 | 6.0185 | 0.8078 | 0.8143 | 0.8080 - 0.8140 |   |   |
| 4477 | B | 4 | 27 | 1.012 | 0.218 | 0.806 | 5.5046 | 0.8049 | 0.8114 | 0.8050 - 0.8110 |   |   |
| 4478 | A | 1 | 3 | 1.013 | 0.218 | 0.8085 | 6.1927 | 0.8059 | 0.8124 | 0.8060 - 0.8120 |   |   |
| 4478 | A | 2 | 7 | 1.0145 | 0.219 | 0.808 | 5.7078 | 0.8065 | 0.813 | 0.8065 - 0.8130 |   |   |
| 4478 | A | 2 | 8 | 1.01 | 0.2185 | 0.804 | 5.7208 | 0.8024 | 0.809 | 0.8025 - 0.8085 |   |   |
| 4478 | A | 2 | 18 | 1.0125 | 0.2185 | 0.806 | 5.492 | 0.8049 | 0.8115 | 0.8050 - 0.8110 |   |   |
| 4478 | A | 3 | 13 | 1.0135 | 0.2195 | 0.806 | 5.467 | 0.805 | 0.8116 | 0.8050 - 0.8115 |   |   |
| 4478 | A | 4 | 26 | 1.0125 | 0.2165 | 0.8085 | 5.7737 | 0.8068 | 0.8133 | 0.8070 - 0.8130 |   |   |
| 4478 | B | 1 | 1 | 1.0125 | 0.217 | 0.808 | 5.7604 | 0.8064 | 0.8129 | 0.8065 - 0.8125 |   |   |
| 4478 | B | 1 | 27 | 1.013 | 0.22 | 0.8055 | 5.6818 | 0.804 | 0.8106 | 0.8040 - 0.8105 |   |   |
| 4478 | B | 3 | 4 | 1.0125 | 0.219 | 0.8075 | 6.3927 | 0.8044 | 0.811 | 0.8045 - 0.8110 |   |   |
| 4478 | B | 3 | 20 | 1.0115 | 0.212 | 0.8135 | 6.6038 | 0.8101 | 0.8165 | 0.8105 - 0.8160 |   |   |
| 4478 | B | 4 | 14 | 1.0125 | 0.2195 | 0.8055 | 5.6948 | 0.804 | 0.8106 | 0.8040 - 0.8105 |   |   |
| 4478 | B | 4 | 27 | 1.0115 | 0.22 | 0.8045 | 5.9091 | 0.8025 | 0.8091 | 0.8025 - 0.8090 |   |   |
| 4479 | A | 1 | 1 | 1.013 | 0.218 | 0.809 | 6.422 | 0.8059 | 0.8124 | 0.8060 - 0.8120 |   |   |
| 4479 | A | 1 | 8 | 1.0115 | 0.22 | 0.8065 | 6.8182 | 0.8025 | 0.8091 | 0.8025 - 0.8090 |   |   |
| 4479 | A | 1 | 18 | 1.012 | 0.218 | 0.807 | 5.9633 | 0.8049 | 0.8114 | 0.8050 - 0.8110 |   |   |
| 4479 | A | 3 | 11 | 1.0115 | 0.217 | 0.8075 | 5.9908 | 0.8054 | 0.8119 | 0.8055 - 0.8115 |   |   |
| 4479 | A | 4 | 21 | 1.0125 | 0.2205 | 0.8055 | 6.1224 | 0.803 | 0.8096 | 0.8035 - 0.8095 |   |   |
| 4479 | A | 4 | 27 | 1.012 | 0.217 | 0.809 | 6.4516 | 0.8058 | 0.8124 | 0.8060 - 0.8120 |   |   |
| 4479 | B | 1 | 3 | 1.0115 | 0.2145 | 0.8085 | 5.3613 | 0.8077 | 0.8142 | 0.8080 - 0.8140 |   |   |
| 4479 | B | 1 | 23 | 1.0115 | 0.219 | 0.806 | 6.1644 | 0.8034 | 0.81 | 0.8035 - 0.8100 |   |   |
| 4479 | B | 1 | 26 | 1.0125 | 0.2195 | 0.8055 | 5.6948 | 0.804 | 0.8106 | 0.8040 - 0.8105 |   |   |
| 4479 | B | 3 | 3 | 1.011 | 0.2155 | 0.8065 | 5.1044 | 0.8063 | 0.8127 | 0.8065 - 0.8125 |   |   |
| 4479 | B | 3 | 20 | 1.0125 | 0.2185 | 0.804 | 4.5767 | 0.8049 | 0.8115 | 0.8050 - 0.8110 |   |   |
| 4479 | B | 4 | 26 | 1.0125 | 0.217 | 0.81 | 6.682 | 0.8064 | 0.8129 | 0.8065 - 0.8125 |   |   |
| 4480 | A | 1 | 3 | 1.01 | 0.22 | 0.8035 | 6.1364 | 0.801 | 0.8076 | 0.8010 - 0.8075 |   |   |
| 4480 | A | 1 | 7 | 1.0115 | 0.221 | 0.805 | 6.5611 | 0.8015 | 0.8082 | 0.8020 - 0.8080 |   |   |
| 4480 | A | 1 | 17 | 1.014 | 0.2165 | 0.8115 | 6.4665 | 0.8083 | 0.8148 | 0.8085 - 0.8145 |   |   |
| 4480 | A | 2 | 22 | 1.0115 | 0.217 | 0.808 | 6.2212 | 0.8054 | 0.8119 | 0.8055 - 0.8115 |   |   |
| 4480 | A | 3 | 26 | 1.013 | 0.219 | 0.807 | 5.9361 | 0.805 | 0.8115 | 0.8050 - 0.8115 |   |   |
| 4480 | A | 4 | 26 | 1.012 | 0.222 | 0.8035 | 6.0811 | 0.8011 | 0.8078 | 0.8015 - 0.8075 |   |   |
| 4480 | B | 1 | 3 | 1.011 | 0.2185 | 0.805 | 5.7208 | 0.8034 | 0.81 | 0.8035 - 0.8095 |   |   |
| 4480 | B | 1 | 28 | 1.012 | 0.221 | 0.802 | 4.9774 | 0.8021 | 0.8087 | 0.8025 - 0.8085 |   |   |
| 4480 | B | 3 | 20 | 1.0125 | 0.2195 | 0.8055 | 5.6948 | 0.804 | 0.8106 | 0.8040 - 0.8105 |   |   |
| 4480 | B | 4 | 3 | 1.013 | 0.218 | 0.8085 | 6.1927 | 0.8059 | 0.8124 | 0.8060 - 0.8120 |   |   |
| 4480 | B | 4 | 14 | 1.0135 | 0.2185 | 0.806 | 5.0343 | 0.8059 | 0.8125 | 0.8060 - 0.8120 |   |   |
| 4480 | B | 4 | 28 | 1.0115 | 0.22 | 0.804 | 5.6818 | 0.8025 | 0.8091 | 0.8025 - 0.8090 |   |   |
| 4481 | A | 1 | 1 | 1.0125 | 0.221 | 0.803 | 5.2036 | 0.8025 | 0.8092 | 0.8030 - 0.8090 |   |   |
| 4481 | A | 1 | 20 | 1.012 | 0.22 | 0.805 | 5.9091 | 0.803 | 0.8096 | 0.8030 - 0.8095 |   |   |
| 4481 | A | 2 | 9 | 1.0125 | 0.2185 | 0.8055 | 5.2632 | 0.8049 | 0.8115 | 0.8050 - 0.8110 |   |   |
| 4481 | A | 3 | 6 | 1.012 | 0.218 | 0.8065 | 5.7339 | 0.8049 | 0.8114 | 0.8050 - 0.8110 |   |   |
| 4481 | A | 3 | 26 | 1.012 | 0.2235 | 0.8005 | 5.3691 | 0.7997 | 0.8064 | 0.8000 - 0.8060 |   |   |
| 4481 | A | 4 | 27 | 1.012 | 0.2215 | 0.802 | 5.1919 | 0.8016 | 0.8082 | 0.8020 - 0.8080 |   |   |
| 4481 | B | 1 | 1 | 1.012 | 0.2205 | 0.8035 | 5.4422 | 0.8025 | 0.8091 | 0.8030 - 0.8090 |   |   |
| 4481 | B | 1 | 8 | 1.011 | 0.2205 | 0.8025 | 5.4422 | 0.8015 | 0.8081 | 0.8020 - 0.8080 |   |   |

… (124 more rows in the original file)

**Sheet: Headers**

| All 52 headers: how each was rolled, gauged and tested |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Built from the gauge records, tool log and leak log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Header key | Section S/N | Header | Package | Date rolled | Shift | Operator | Motor | Expander set | Tube heat | First joint count | Last joint count | Avg wall red. % | Lowest % | Highest % | Gauged below 5% |
| 4471-A | 4471 | A | CRC-2207 | 2026-08-10 | D | L. Sullivan | RM-1 | EX-07 | K24817 | 193 | 304 | 6.7033 | 5.8957 | 7.5688 | 0 |
| 4471-B | 4471 | B | CRC-2207 | 2026-08-10 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 321 | 432 | 6.8771 | 6.6362 | 7.1594 | 0 |
| 4472-A | 4472 | A | CRC-2207 | 2026-08-12 | D | C. Andrews | RM-1 | EX-07 | K24817 | 305 | 416 | 7.0123 | 6.6975 | 7.3563 | 0 |
| 4472-B | 4472 | B | CRC-2207 | 2026-08-12 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 433 | 544 | 6.7824 | 6.2356 | 7.3394 | 0 |
| 4473-A | 4473 | A | CRC-2208 | 2026-08-14 | D | C. Andrews | RM-1 | EX-07 | K24817 | 417 | 528 | 6.5602 | 5.9497 | 7.2893 | 0 |
| 4473-B | 4473 | B | CRC-2208 | 2026-08-14 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 633 | 744 | 6.3657 | 5.977 | 7.0455 | 0 |
| 4474-A | 4474 | A | CRC-2208 | 2026-08-18 | D | L. Sullivan | RM-1 | EX-07 | K24817 | 529 | 640 | 6.5911 | 6.1644 | 7.243 | 0 |
| 4474-B | 4474 | B | CRC-2208 | 2026-08-18 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 745 | 856 | 6.5601 | 6.1224 | 7.0938 | 0 |
| 4475-A | 4475 | A | CRC-2209 | 2026-08-20 | D | C. Andrews | RM-1 | EX-07 | K24817 | 785 | 896 | 6.4433 | 6.2069 | 6.8182 | 0 |
| 4475-B | 4475 | B | CRC-2209 | 2026-08-20 | D | C. Andrews | RM-2 | EX-08 | K24817 | 857 | 968 | 6.0788 | 5.6948 | 6.4965 | 0 |
| 4476-A | 4476 | A | CRC-2209 | 2026-08-25 | D | L. Sullivan | RM-1 | EX-07 | K24817 | 897 | 1008 | 6.609 | 6.2645 | 6.9124 | 0 |
| 4476-B | 4476 | B | CRC-2209 | 2026-08-25 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 969 | 1080 | 6.0056 | 5.492 | 6.6059 | 0 |
| 4477-A | 4477 | A | CRC-2210 | 2026-08-27 | D | C. Andrews | RM-2 | EX-08 | K24817 | 1225 | 1336 | 6.0986 | 5.7604 | 6.4368 | 0 |
| 4477-B | 4477 | B | CRC-2210 | 2026-08-27 | D | L. Sullivan | RM-1 | EX-07 | K24817 | 1009 | 1120 | 5.9548 | 5.5046 | 6.682 | 0 |
| 4478-A | 4478 | A | CRC-2210 | 2026-08-31 | D | C. Andrews | RM-1 | EX-07 | K24817 | 1121 | 1232 | 5.7256 | 5.467 | 6.1927 | 0 |
| 4478-B | 4478 | B | CRC-2210 | 2026-08-31 | D | L. Sullivan | RM-2 | EX-08 | K24817 | 1337 | 1448 | 6.0071 | 5.6818 | 6.6038 | 0 |
| 4479-A | 4479 | A | CRC-2211 | 2026-09-02 | D | L. Sullivan | RM-1 | EX-07 | K24817 | 1233 | 1344 | 6.2947 | 5.9633 | 6.8182 | 0 |
| 4479-B | 4479 | B | CRC-2211 | 2026-09-02 | D | C. Andrews | RM-2 | EX-08 | K24817 | 1449 | 1560 | 5.5973 | 4.5767 | 6.682 | 1 |
| 4480-A | 4480 | A | CRC-2211 | 2026-09-04 | D | C. Andrews | RM-2 | EX-08 | K24817 | 1561 | 1672 | 6.2337 | 5.9361 | 6.5611 | 0 |
| 4480-B | 4480 | B | CRC-2211 | 2026-09-04 | D | C. Andrews | RM-1 | EX-07 | K24817 | 1513 | 1624 | 5.5503 | 4.9774 | 6.1927 | 1 |
| 4481-A | 4481 | A | CRC-2212 | 2026-09-09 | E | P. Mitchell | RM-2 | EX-08 | K25093 | 1673 | 1784 | 5.4451 | 5.1919 | 5.9091 | 0 |
| 4481-B | 4481 | B | CRC-2212 | 2026-09-09 | D | L. Sullivan | RM-1 | EX-07 | K25093 | 1625 | 1736 | 5.4922 | 5.2752 | 5.8957 | 0 |
| 4482-A | 4482 | A | CRC-2212 | 2026-09-11 | D | L. Sullivan | RM-1 | EX-07 | K25093 | 1737 | 1848 | 5.3737 | 4.8055 | 6.0948 | 1 |
| 4482-B | 4482 | B | CRC-2212 | 2026-09-11 | D | C. Andrews | RM-2 | EX-08 | K25093 | 1785 | 1896 | 5.1604 | 4.3779 | 5.5814 | 1 |
| 4483-A | 4483 | A | CRC-2213 | 2026-09-15 | E | P. Mitchell | RM-1 | EX-07 | K25093 | 1921 | 2032 | 5.3345 | 4.5767 | 6.1927 | 3 |
| 4483-B | 4483 | B | CRC-2213 | 2026-09-15 | D | L. Sullivan | RM-2 | EX-08 | K25093 | 2017 | 2128 | 5.5378 | 5.0343 | 6.2791 | 0 |
| 4484-A | 4484 | A | CRC-2213 | 2026-09-18 | D | L. Sullivan | RM-1 | EX-09 | K25093 | 1 | 112 | 7.4046 | 7.0938 | 8.0275 | 0 |
| 4484-B | 4484 | B | CRC-2213 | 2026-09-18 | E | P. Mitchell | RM-2 | EX-08 | K25093 | 2129 | 2240 | 4.9421 | 4.3182 | 5.7208 | 3 |
| 4485-A | 4485 | A | CRC-2214 | 2026-09-22 | E | P. Mitchell | RM-2 | EX-08 | K25093 | 2241 | 2352 | 4.8564 | 4.3578 | 5.2632 | 3 |
| 4485-B | 4485 | B | CRC-2214 | 2026-09-22 | D | L. Sullivan | RM-1 | EX-09 | K25093 | 113 | 224 | 7.1597 | 6.6667 | 7.5688 | 0 |
| 4486-A | 4486 | A | CRC-2214 | 2026-09-24 | E | P. Mitchell | RM-2 | EX-08 | K25093 | 2353 | 2464 | 4.9845 | 4.1475 | 5.6818 | 3 |
| 4486-B | 4486 | B | CRC-2214 | 2026-09-24 | D | C. Andrews | RM-1 | EX-09 | K25093 | 345 | 456 | 6.8162 | 6.422 | 7.1101 | 0 |
| 4487-A | 4487 | A | CRC-2215 | 2026-09-28 | D | C. Andrews | RM-1 | EX-09 | K25093 | 457 | 568 | 6.8968 | 6.3781 | 7.4246 | 0 |
| 4487-B | 4487 | B | CRC-2215 | 2026-09-28 | D | L. Sullivan | RM-2 | EX-08 | K25093 | 2585 | 2696 | 4.6613 | 4.1379 | 5.0343 | 4 |
| 4488-A | 4488 | A | CRC-2215 | 2026-09-30 | E | P. Mitchell | RM-1 | EX-09 | K25093 | 569 | 680 | 6.3495 | 5.9361 | 7.0615 | 0 |
| 4488-B | 4488 | B | CRC-2215 | 2026-09-30 | D | C. Andrews | RM-2 | EX-08 | K25093 | 2697 | 2808 | 4.273 | 3.8636 | 5.0808 | 5 |
| 4489-A | 4489 | A | CRC-2216 | 2026-10-02 | D | C. Andrews | RM-1 | EX-09 | K25093 | 849 | 960 | 6.2699 | 5.6689 | 6.7873 | 0 |
| 4489-B | 4489 | B | CRC-2216 | 2026-10-02 | E | P. Mitchell | RM-2 | EX-08 | K25093 | 2809 | 2920 | 4.6465 | 4.0632 | 5.0575 | 4 |
| 4490-A | 4490 | A | CRC-2216 | 2026-10-06 | D | C. Andrews | RM-1 | EX-09 | K25166 | 961 | 1072 | 6.1908 | 5.9091 | 6.4665 | 0 |
| 4490-B | 4490 | B | CRC-2216 | 2026-10-06 | E | P. Mitchell | RM-2 | EX-08 | K25166 | 2921 | 3032 | 4.5029 | 3.6613 | 5.0343 | 4 |
| 4491-A | 4491 | A | CRC-2217 | 2026-10-08 | E | P. Mitchell | RM-2 | EX-08 | K25166 | 3033 | 3144 | 4.6474 | 3.972 | 5.2036 | 4 |
| 4491-B | 4491 | B | CRC-2217 | 2026-10-08 | D | L. Sullivan | RM-1 | EX-09 | K25166 | 1241 | 1352 | 6.2402 | 5.4795 | 7.0455 | 0 |
| 4492-A | 4492 | A | CRC-2217 | 2026-10-13 | E | P. Mitchell | RM-2 | EX-10 | K25166 | 1 | 112 | 7.1047 | 6.6975 | 7.8341 | 0 |
| 4492-B | 4492 | B | CRC-2217 | 2026-10-13 | D | C. Andrews | RM-1 | EX-09 | K25166 | 1353 | 1464 | 5.5583 | 4.8499 | 6.0465 | 1 |
| 4493-A | 4493 | A | CRC-2218 | 2026-10-15 | E | P. Mitchell | RM-2 | EX-10 | K25166 | 205 | 316 | 7.0723 | 6.6667 | 7.4074 | 0 |
| 4493-B | 4493 | B | CRC-2218 | 2026-10-15 | D | C. Andrews | RM-1 | EX-09 | K25166 | 1465 | 1576 | 5.6685 | 5.2752 | 5.9091 | 0 |
| 4494-A | 4494 | A | CRC-2218 | 2026-10-19 | E | P. Mitchell | RM-2 | EX-10 | K25166 | 317 | 428 | 6.7971 | 5.9633 | 7.9365 | 0 |
| 4494-B | 4494 | B | CRC-2218 | 2026-10-19 | D | L. Sullivan | RM-1 | EX-09 | K25166 | 1713 | 1824 | 5.2602 | 4.5977 | 5.9361 | 3 |
| 4495-A | 4495 | A | CRC-2219 | 2026-10-21 | D | C. Andrews | RM-1 | EX-09 | K25166 | 1825 | 1936 | 5.4675 | 4.9774 | 5.9361 | 1 |
| 4495-B | 4495 | B | CRC-2219 | 2026-10-21 | E | P. Mitchell | RM-2 | EX-10 | K25166 | 521 | 632 | 6.7188 | 6.2212 | 7.7449 | 0 |
| 4496-A | 4496 | A | CRC-2219 | 2026-10-23 | E | P. Mitchell | RM-2 | EX-10 | K25166 | 633 | 744 | 6.4544 | 5.5944 | 7.0938 | 0 |
| 4496-B | 4496 | B | CRC-2219 | 2026-10-23 | E | P. Mitchell | RM-1 | EX-09 | K25166 | 1937 | 2048 | 4.8406 | 4.388 | 5.2273 | 4 |

… (more columns in the original file)

**Sheet: Gauge**

| Gauge records as received (A to S), with calculated columns (T onward) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form F-14A, SO-6120, 312 joints. Nothing in A to S has been changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rec | Date rolled | Section S/N | Header | Row | Tube | Shift | Operator | Motor | Expander set | Torque dial | Tube heat | Hole dia (in) | Tube OD (in) | Tube ID before (in) | ID after rolling (in) |
| 1 | 2026-08-10 | 4471 | A | 1 | 1 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.0125 | 1 | 0.7825 | 0.8095 |
| 2 | 2026-08-10 | 4471 | A | 2 | 9 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.011 | 0.999 | 0.781 | 0.8095 |
| 3 | 2026-08-10 | 4471 | A | 2 | 10 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.0115 | 1.0005 | 0.782 | 0.8065 |
| 4 | 2026-08-10 | 4471 | A | 2 | 21 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.011 | 0.9995 | 0.7785 | 0.8055 |
| 5 | 2026-08-10 | 4471 | A | 3 | 5 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.0135 | 1.002 | 0.7845 | 0.811 |
| 6 | 2026-08-10 | 4471 | A | 4 | 28 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 1.0005 | 0.78 | 0.8045 |
| 7 | 2026-08-10 | 4471 | B | 1 | 1 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0135 | 1 | 0.7835 | 0.8125 |
| 8 | 2026-08-10 | 4471 | B | 1 | 23 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0115 | 1.0025 | 0.784 | 0.808 |
| 9 | 2026-08-10 | 4471 | B | 2 | 24 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.01 | 1 | 0.785 | 0.81 |
| 10 | 2026-08-10 | 4471 | B | 3 | 26 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 1 | 0.7815 | 0.8085 |
| 11 | 2026-08-10 | 4471 | B | 4 | 18 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 1 | 0.7825 | 0.81 |
| 12 | 2026-08-10 | 4471 | B | 4 | 28 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 1.0005 | 0.785 | 0.8115 |
| 13 | 2026-08-12 | 4472 | A | 1 | 1 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0105 | 0.999 | 0.7845 | 0.8105 |
| 14 | 2026-08-12 | 4472 | A | 2 | 8 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0125 | 1.0015 | 0.7825 | 0.8095 |
| 15 | 2026-08-12 | 4472 | A | 2 | 11 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 1.0005 | 0.784 | 0.8115 |
| 16 | 2026-08-12 | 4472 | A | 2 | 23 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.011 | 1.001 | 0.7875 | 0.8125 |
| 17 | 2026-08-12 | 4472 | A | 3 | 15 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 0.9995 | 0.783 | 0.811 |
| 18 | 2026-08-12 | 4472 | A | 4 | 27 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 1 | 0.7825 | 0.8115 |
| 19 | 2026-08-12 | 4472 | B | 1 | 2 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 0.9995 | 0.7835 | 0.8105 |
| 20 | 2026-08-12 | 4472 | B | 2 | 3 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0105 | 1 | 0.7825 | 0.8075 |
| 21 | 2026-08-12 | 4472 | B | 2 | 7 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.015 | 1 | 0.7805 | 0.8115 |
| 22 | 2026-08-12 | 4472 | B | 2 | 20 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.014 | 0.9995 | 0.783 | 0.811 |
| 23 | 2026-08-12 | 4472 | B | 2 | 28 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.013 | 0.9995 | 0.7825 | 0.8105 |
| 24 | 2026-08-12 | 4472 | B | 4 | 28 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 0.9995 | 0.7815 | 0.8105 |
| 25 | 2026-08-14 | 4473 | A | 1 | 3 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0125 | 1 | 0.7815 | 0.8085 |
| 26 | 2026-08-14 | 4473 | A | 2 | 15 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 1 | 0.7875 | 0.813 |
| 27 | 2026-08-14 | 4473 | A | 2 | 20 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0125 | 1.0015 | 0.783 | 0.807 |
| 28 | 2026-08-14 | 4473 | A | 3 | 20 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0115 | 0.9995 | 0.782 | 0.8085 |
| 29 | 2026-08-14 | 4473 | A | 4 | 2 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0135 | 1.0015 | 0.785 | 0.811 |
| 30 | 2026-08-14 | 4473 | A | 4 | 28 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 1.0005 | 0.781 | 0.8085 |
| 31 | 2026-08-14 | 4473 | B | 1 | 1 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0115 | 1.0015 | 0.7855 | 0.809 |
| 32 | 2026-08-14 | 4473 | B | 2 | 15 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0135 | 1 | 0.7825 | 0.809 |
| 33 | 2026-08-14 | 4473 | B | 3 | 12 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.012 | 1.001 | 0.7845 | 0.809 |
| 34 | 2026-08-14 | 4473 | B | 3 | 25 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.011 | 1.0005 | 0.7855 | 0.8095 |
| 35 | 2026-08-14 | 4473 | B | 4 | 7 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0115 | 1.0005 | 0.782 | 0.807 |
| 36 | 2026-08-14 | 4473 | B | 4 | 27 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0135 | 1.0005 | 0.7805 | 0.809 |
| 37 | 2026-08-18 | 4474 | A | 1 | 1 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 0.9995 | 0.7855 | 0.8125 |
| 38 | 2026-08-18 | 4474 | A | 1 | 24 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 1 | 0.7855 | 0.8125 |
| 39 | 2026-08-18 | 4474 | A | 2 | 20 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 1.001 | 0.7835 | 0.8095 |
| 40 | 2026-08-18 | 4474 | A | 3 | 1 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.013 | 1.001 | 0.782 | 0.8075 |
| 41 | 2026-08-18 | 4474 | A | 4 | 18 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.0115 | 1.0005 | 0.782 | 0.807 |
| 42 | 2026-08-18 | 4474 | A | 4 | 28 | D | L. Sullivan | RM-1 | EX-07 | 4.5 | K24817 | 1.011 | 0.9995 | 0.7855 | 0.8125 |
| 43 | 2026-08-18 | 4474 | B | 1 | 2 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.013 | 0.9995 | 0.7815 | 0.809 |
| 44 | 2026-08-18 | 4474 | B | 2 | 8 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0115 | 1.0005 | 0.782 | 0.8085 |
| 45 | 2026-08-18 | 4474 | B | 2 | 12 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.012 | 1 | 0.7845 | 0.8115 |
| 46 | 2026-08-18 | 4474 | B | 3 | 5 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.012 | 0.9995 | 0.7845 | 0.811 |
| 47 | 2026-08-18 | 4474 | B | 3 | 25 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.01 | 1.002 | 0.7815 | 0.803 |
| 48 | 2026-08-18 | 4474 | B | 4 | 27 | D | L. Sullivan | RM-2 | EX-08 | 4.5 | K24817 | 1.0125 | 0.999 | 0.783 | 0.81 |
| 49 | 2026-08-20 | 4475 | A | 1 | 1 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0115 | 1.001 | 0.7835 | 0.8075 |
| 50 | 2026-08-20 | 4475 | A | 1 | 11 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 1.001 | 0.7845 | 0.8095 |
| 51 | 2026-08-20 | 4475 | A | 2 | 12 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.011 | 1.0005 | 0.7845 | 0.8085 |
| 52 | 2026-08-20 | 4475 | A | 3 | 11 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0125 | 1.0005 | 0.7835 | 0.8095 |
| 53 | 2026-08-20 | 4475 | A | 3 | 24 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.0115 | 1.001 | 0.7845 | 0.809 |
| 54 | 2026-08-20 | 4475 | A | 4 | 26 | D | C. Andrews | RM-1 | EX-07 | 4.5 | K24817 | 1.012 | 0.999 | 0.779 | 0.807 |
| 55 | 2026-08-20 | 4475 | B | 1 | 1 | D | C. Andrews | RM-2 | EX-08 | 4.5 | K24817 | 1.015 | 0.9995 | 0.784 | 0.8135 |
| 56 | 2026-08-20 | 4475 | B | 1 | 26 | D | C. Andrews | RM-2 | EX-08 | 4.5 | K24817 | 1.012 | 1.0005 | 0.783 | 0.807 |
| 57 | 2026-08-20 | 4475 | B | 3 | 1 | D | C. Andrews | RM-2 | EX-08 | 4.5 | K24817 | 1.012 | 1 | 0.78 | 0.806 |

… (255 more rows and more columns in the original file)

**Sheet: Tool log**

| Expander tool log as received (A to K), with running joint count per set (L onward) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form F-14B, July 1 to October 23, 2026, in the order rolled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EX-07 to EX-11 went on new inside this log, so their counts start at zero. EX-03, EX-05 and EX-06 were in use before July 1; their true counts are higher than shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Operator | Motor | Expander set | Tube size | Torque dial | Job | Header | Joints rolled | Remarks | Count on set before | Count on set after | Header key | Joints past limit |
| 2026-07-01 | D | L. Sullivan | RM-1 | EX-05 | 1 x 12 BWG | 4.5 | SO-6091 |   | 144 |   | 0 | 144 |   | 0 |
| 2026-07-06 | D | L. Sullivan | RM-2 | EX-06 | 1 x 12 BWG | 4.5 | SO-6091 |   | 144 |   | 0 | 144 |   | 0 |
| 2026-07-09 | D | C. Andrews | RM-1 | EX-05 | 1 x 12 BWG | 4.5 | SO-6094 |   | 120 |   | 144 | 264 |   | 0 |
| 2026-07-14 | D | L. Sullivan | RM-3 | EX-03 | 3/4 x 14 BWG | 2.5 | SO-6097 |   | 232 |   | 0 | 232 |   | 0 |
| 2026-07-16 | D | C. Andrews | RM-2 | EX-06 | 1 x 12 BWG | 4.5 | SO-6094 |   | 120 | EX-06 mandrel galled, pulled from service | 144 | 264 |   | 0 |
| 2026-07-23 | D | L. Sullivan | RM-1 | EX-05 | 1 x 12 BWG | 4.5 | SO-6099 |   | 168 | EX-05 roll chipped, pulled from service | 264 | 432 |   | 0 |
| 2026-07-28 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6102 |   | 160 | New rolls and mandrel, set EX-08 | 0 | 160 |   | 0 |
| 2026-07-30 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6102 |   | 160 |   | 160 | 320 |   | 0 |
| 2026-08-06 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | SO-6108 |   | 96 | New rolls and mandrel, set EX-07 | 0 | 96 |   | 0 |
| 2026-08-07 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | SO-6108 |   | 96 |   | 96 | 192 |   | 0 |
| 2026-08-10 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4471 | A | 112 |   | 192 | 304 | 4471-A | 0 |
| 2026-08-10 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4471 | B | 112 |   | 320 | 432 | 4471-B | 0 |
| 2026-08-11 | D | L. Sullivan | RM-3 | EX-03 | 3/4 x 14 BWG | 2.5 | SO-6112 |   | 186 |   | 232 | 418 |   | 0 |
| 2026-08-12 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4472 | A | 112 |   | 304 | 416 | 4472-A | 0 |
| 2026-08-12 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4472 | B | 112 |   | 432 | 544 | 4472-B | 0 |
| 2026-08-13 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6115 |   | 88 |   | 544 | 632 |   | 0 |
| 2026-08-14 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4473 | A | 112 |   | 416 | 528 | 4473-A | 0 |
| 2026-08-14 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4473 | B | 112 |   | 632 | 744 | 4473-B | 0 |
| 2026-08-18 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4474 | A | 112 |   | 528 | 640 | 4474-A | 0 |
| 2026-08-18 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4474 | B | 112 |   | 744 | 856 | 4474-B | 56 |
| 2026-08-19 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | SO-6127 |   | 144 |   | 640 | 784 |   | 0 |
| 2026-08-20 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4475 | A | 112 |   | 784 | 896 | 4475-A | 96 |
| 2026-08-20 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4475 | B | 112 |   | 856 | 968 | 4475-B | 112 |
| 2026-08-25 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4476 | A | 112 |   | 896 | 1008 | 4476-A | 112 |
| 2026-08-25 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4476 | B | 112 |   | 968 | 1080 | 4476-B | 112 |
| 2026-08-26 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6130 |   | 144 |   | 1080 | 1224 |   | 144 |
| 2026-08-27 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4477 | B | 112 |   | 1008 | 1120 | 4477-B | 112 |
| 2026-08-27 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4477 | A | 112 |   | 1224 | 1336 | 4477-A | 112 |
| 2026-08-31 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4478 | A | 112 |   | 1120 | 1232 | 4478-A | 112 |
| 2026-08-31 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4478 | B | 112 |   | 1336 | 1448 | 4478-B | 112 |
| 2026-09-02 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4479 | A | 112 |   | 1232 | 1344 | 4479-A | 112 |
| 2026-09-02 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | SO-6133 |   | 168 |   | 1344 | 1512 |   | 168 |
| 2026-09-02 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4479 | B | 112 |   | 1448 | 1560 | 4479-B | 112 |
| 2026-09-03 | D | C. Andrews | RM-3 | EX-03 | 3/4 x 14 BWG | 2.5 | SO-6134 |   | 186 |   | 418 | 604 |   | 0 |
| 2026-09-04 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4480 | B | 112 |   | 1512 | 1624 | 4480-B | 112 |
| 2026-09-04 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4480 | A | 112 |   | 1560 | 1672 | 4480-A | 112 |
| 2026-09-09 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4481 | B | 112 |   | 1624 | 1736 | 4481-B | 112 |
| 2026-09-09 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4481 | A | 112 |   | 1672 | 1784 | 4481-A | 112 |
| 2026-09-11 | D | L. Sullivan | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4482 | A | 112 |   | 1736 | 1848 | 4482-A | 112 |
| 2026-09-11 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4482 | B | 112 |   | 1784 | 1896 | 4482-B | 112 |
| 2026-09-11 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6136 |   | 120 |   | 1896 | 2016 |   | 120 |
| 2026-09-14 | D | C. Andrews | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | SO-6127 bal. |   | 72 |   | 1848 | 1920 |   | 72 |
| 2026-09-15 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4483 | B | 112 |   | 2016 | 2128 | 4483-B | 112 |
| 2026-09-15 | E | P. Mitchell | RM-1 | EX-07 | 1 x 12 BWG | 4.5 | S/N 4483 | A | 112 |   | 1920 | 2032 | 4483-A | 112 |
| 2026-09-18 | D | L. Sullivan | RM-1 | EX-09 | 1 x 12 BWG | 4.5 | S/N 4484 | A | 112 | New rolls and mandrel, set EX-09. EX-07 cage cracked. Same motor, dial not touched | 0 | 112 | 4484-A | 0 |
| 2026-09-18 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4484 | B | 112 |   | 2128 | 2240 | 4484-B | 112 |
| 2026-09-22 | D | L. Sullivan | RM-1 | EX-09 | 1 x 12 BWG | 4.5 | S/N 4485 | B | 112 |   | 112 | 224 | 4485-B | 0 |
| 2026-09-22 | D | L. Sullivan | RM-1 | EX-09 | 1 x 12 BWG | 4.5 | SO-6139 |   | 120 |   | 224 | 344 |   | 0 |
| 2026-09-22 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4485 | A | 112 |   | 2240 | 2352 | 4485-A | 112 |
| 2026-09-23 | D | L. Sullivan | RM-3 | EX-11 | 3/4 x 14 BWG | 2.5 | SO-6140 |   | 232 | New rolls and mandrel, set EX-11 | 0 | 232 |   | 0 |
| 2026-09-24 | D | C. Andrews | RM-1 | EX-09 | 1 x 12 BWG | 4.5 | S/N 4486 | B | 112 |   | 344 | 456 | 4486-B | 0 |
| 2026-09-24 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4486 | A | 112 |   | 2352 | 2464 | 4486-A | 112 |
| 2026-09-25 | E | P. Mitchell | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | SO-6139 |   | 120 |   | 2464 | 2584 |   | 120 |
| 2026-09-28 | D | C. Andrews | RM-1 | EX-09 | 1 x 12 BWG | 4.5 | S/N 4487 | A | 112 |   | 456 | 568 | 4487-A | 0 |
| 2026-09-28 | D | L. Sullivan | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4487 | B | 112 |   | 2584 | 2696 | 4487-B | 112 |
| 2026-09-30 | D | C. Andrews | RM-2 | EX-08 | 1 x 12 BWG | 4.5 | S/N 4488 | B | 112 | Motor kicking out quick, OK on gauge | 2696 | 2808 | 4488-B | 112 |

… (23 more rows in the original file)

**Sheet: Leaks**

| 44 leaking joints as received (A to H), placed on the roll-set count (I onward) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cimarron Ridge run test log. Joint place in the header follows WI-14 5.1: row 1 to 4, tube 1 to 28. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Section S/N | Run test | Header | Row | Tube | Leak | Tech | Header key | Place in header | Joint count on set | Expander set | Shift | Tube heat | Gauged? Wall red. % | Gauged ID (in) |
| 1 | 4482 | 2026-09-21 | B | 4 | 14 | Slow weep | AP | 4482-B | 98 | 1882 | EX-08 | D | K25093 | 4.3779 | 0.8055 |
| 2 | 4483 | 2026-09-25 | B | 1 | 20 | Slow weep | AP | 4483-B | 20 | 2036 | EX-08 | D | K25093 |   |   |
| 3 | 4485 | 2026-10-01 | A | 1 | 1 | Slow weep | AP | 4485-A | 1 | 2241 | EX-08 | E | K25093 |   |   |
| 4 | 4485 | 2026-10-01 | A | 3 | 18 | Slow weep | AP | 4485-A | 74 | 2314 | EX-08 | E | K25093 |   |   |
| 5 | 4487 | 2026-10-08 | B | 1 | 14 | Slow weep | AP | 4487-B | 14 | 2598 | EX-08 | D | K25093 |   |   |
| 6 | 4487 | 2026-10-08 | B | 2 | 11 | Slow weep | AP | 4487-B | 39 | 2623 | EX-08 | D | K25093 |   |   |
| 7 | 4487 | 2026-10-08 | B | 2 | 19 | Slow weep | AP | 4487-B | 47 | 2631 | EX-08 | D | K25093 |   |   |
| 8 | 4487 | 2026-10-08 | B | 3 | 5 | Slow weep | AP | 4487-B | 61 | 2645 | EX-08 | D | K25093 |   |   |
| 9 | 4487 | 2026-10-08 | B | 3 | 14 | Slow weep | AP | 4487-B | 70 | 2654 | EX-08 | D | K25093 |   |   |
| 10 | 4487 | 2026-10-08 | B | 4 | 21 | Slow weep | AP | 4487-B | 105 | 2689 | EX-08 | D | K25093 |   |   |
| 11 | 4488 | 2026-10-12 | B | 1 | 11 | Slow weep | AP | 4488-B | 11 | 2707 | EX-08 | D | K25093 |   |   |
| 12 | 4488 | 2026-10-12 | B | 1 | 14 | Slow weep | AP | 4488-B | 14 | 2710 | EX-08 | D | K25093 |   |   |
| 13 | 4488 | 2026-10-12 | B | 2 | 21 | Slow weep | AP | 4488-B | 49 | 2745 | EX-08 | D | K25093 |   |   |
| 14 | 4488 | 2026-10-12 | B | 3 | 18 | Steady bubbles | AP | 4488-B | 74 | 2770 | EX-08 | D | K25093 |   |   |
| 15 | 4488 | 2026-10-12 | B | 3 | 21 | Slow weep | AP | 4488-B | 77 | 2773 | EX-08 | D | K25093 |   |   |
| 16 | 4488 | 2026-10-12 | B | 3 | 26 | Slow weep | AP | 4488-B | 82 | 2778 | EX-08 | D | K25093 |   |   |
| 17 | 4488 | 2026-10-12 | B | 4 | 11 | Steady bubbles | AP | 4488-B | 95 | 2791 | EX-08 | D | K25093 | 3.8636 | 0.802 |
| 18 | 4488 | 2026-10-12 | B | 4 | 20 | Slow weep | AP | 4488-B | 104 | 2800 | EX-08 | D | K25093 |   |   |
| 19 | 4489 | 2026-10-09 | B | 1 | 27 | Slow weep | AP | 4489-B | 27 | 2835 | EX-08 | E | K25093 |   |   |
| 20 | 4489 | 2026-10-09 | B | 3 | 3 | Slow weep | AP | 4489-B | 59 | 2867 | EX-08 | E | K25093 | 4.3678 | 0.805 |
| 21 | 4489 | 2026-10-09 | B | 3 | 16 | Slow weep | AP | 4489-B | 72 | 2880 | EX-08 | E | K25093 |   |   |
| 22 | 4489 | 2026-10-09 | B | 4 | 10 | Slow weep | AP | 4489-B | 94 | 2902 | EX-08 | E | K25093 |   |   |
| 23 | 4489 | 2026-10-09 | B | 4 | 14 | Slow weep | AP | 4489-B | 98 | 2906 | EX-08 | E | K25093 |   |   |
| 24 | 4490 | 2026-10-19 | B | 1 | 1 | Slow weep | AP | 4490-B | 1 | 2921 | EX-08 | E | K25166 | 3.6613 | 0.802 |
| 25 | 4490 | 2026-10-19 | B | 1 | 3 | Slow weep | AP | 4490-B | 3 | 2923 | EX-08 | E | K25166 |   |   |
| 26 | 4490 | 2026-10-19 | B | 2 | 8 | Slow weep | AP | 4490-B | 36 | 2956 | EX-08 | E | K25166 |   |   |
| 27 | 4490 | 2026-10-19 | B | 2 | 11 | Slow weep | AP | 4490-B | 39 | 2959 | EX-08 | E | K25166 |   |   |
| 28 | 4490 | 2026-10-19 | B | 2 | 16 | Steady bubbles | AP | 4490-B | 44 | 2964 | EX-08 | E | K25166 |   |   |
| 29 | 4490 | 2026-10-19 | B | 2 | 22 | Slow weep | AP | 4490-B | 50 | 2970 | EX-08 | E | K25166 |   |   |
| 30 | 4490 | 2026-10-19 | B | 3 | 17 | Steady bubbles | AP | 4490-B | 73 | 2993 | EX-08 | E | K25166 |   |   |
| 31 | 4491 | 2026-10-19 | A | 1 | 5 | Steady bubbles | AP | 4491-A | 5 | 3037 | EX-08 | E | K25166 |   |   |
| 32 | 4491 | 2026-10-19 | A | 1 | 7 | Slow weep | AP | 4491-A | 7 | 3039 | EX-08 | E | K25166 |   |   |
| 33 | 4491 | 2026-10-19 | A | 1 | 27 | Steady bubbles | AP | 4491-A | 27 | 3059 | EX-08 | E | K25166 |   |   |
| 34 | 4491 | 2026-10-19 | A | 2 | 3 | Slow weep | AP | 4491-A | 31 | 3063 | EX-08 | E | K25166 |   |   |
| 35 | 4491 | 2026-10-19 | A | 2 | 6 | Slow weep | AP | 4491-A | 34 | 3066 | EX-08 | E | K25166 |   |   |
| 36 | 4491 | 2026-10-19 | A | 2 | 9 | Steady bubbles | AP | 4491-A | 37 | 3069 | EX-08 | E | K25166 |   |   |
| 37 | 4491 | 2026-10-19 | A | 2 | 11 | Slow weep | AP | 4491-A | 39 | 3071 | EX-08 | E | K25166 |   |   |
| 38 | 4491 | 2026-10-19 | A | 3 | 1 | Slow weep | AP | 4491-A | 57 | 3089 | EX-08 | E | K25166 |   |   |
| 39 | 4491 | 2026-10-19 | A | 3 | 21 | Slow weep | AP | 4491-A | 77 | 3109 | EX-08 | E | K25166 |   |   |
| 40 | 4491 | 2026-10-19 | A | 3 | 24 | Steady bubbles | AP | 4491-A | 80 | 3112 | EX-08 | E | K25166 |   |   |
| 41 | 4491 | 2026-10-19 | A | 3 | 25 | Slow weep | AP | 4491-A | 81 | 3113 | EX-08 | E | K25166 |   |   |
| 42 | 4491 | 2026-10-19 | A | 4 | 5 | Slow weep | AP | 4491-A | 89 | 3121 | EX-08 | E | K25166 |   |   |
| 43 | 4495 | 2026-10-29 | A | 4 | 10 | Slow weep | AP | 4495-A | 94 | 1918 | EX-09 | D | K25166 |   |   |
| 44 | 4496 | 2026-11-03 | B | 3 | 12 | Slow weep | AP | 4496-B | 68 | 2004 | EX-09 | E | K25166 |   |   |

… (1 more sheets in the original file: Joint map)

## CR-SCAR-26-031\_response.docx

[Open the file](output/CR-SCAR-26-031_response.docx) · Word document, 151 KB

**CIMARRON RIDGE COMPRESSION**

Supplier Corrective Action Request

| **SCAR no.**       | CR-SCAR-26-031                         | **Issued**       | 11/09/2026               |
|--------------------|----------------------------------------|------------------|--------------------------|
| **Supplier**       | Osage Bend Cooler Works, Tulsa, OK     | **Response due** | 11/20/2026               |
| **Part**           | OBC-4R28 interstage gas cooler section | **PO / line**    | 41877 / 1                |
| **Serial numbers** | 4471 to 4496                           | **Quantity**     | 26 received, 10 rejected |
| **Issued by**      | Michelle Henderson, Supplier Quality   | **Reviewer**     | Adam Rahman, Engineering |
| **Found by**       | Aisha Powell, Test                     | **Severity**     | Major                    |

##### 1. Nonconformance (completed by Cimarron Ridge)

Gas leakage at rolled tube-to-header joints, found on the nitrogen hold after a 4 hour loaded run. 44 joints leaked on 10 of 26 sections. Positions are in the run test log. Requirement: no leakage at any tube joint at 600 psig. All 26 sections shipped with a passing shop hydrotest. All 26 are in the Cimarron Ridge yard.

**Supplier completes sections 2 to 8 and the supplier line in section 9.**

##### 2. Response team

| **Name**      | **Role**                                        |
|---------------|-------------------------------------------------|
| Keisha Rogers | Response lead. Checked drawing 4R28-H1.         |
| Beverly Lee   | Quality. Approves WI-14. Supplier sign-off.     |
| Otis Ray      | Shop Foreman. Owns WI-14 and the rolling bench. |

##### 3. Containment

*Disposition of every section at Cimarron Ridge, by serial number and header, with the basis for it. State how any rework will be done and accepted.*

[TABLE]

**Disposition by section and header**

| **S/N** | **Package** | **Header** | **Joint count on roll set** | **Avg wall red. %** | **Lowest gauged %** | **Est. joints below 5%** | **Leaks** | **Header**  | **Section** |
|---------|-------------|------------|-----------------------------|---------------------|---------------------|--------------------------|-----------|-------------|-------------|
| 4471    | CRC-2207    | A          | 193 to 304                  | 6.70                | 5.90                | under 0.1                | 0         | Leave as is | **RELEASE** |
|         |             | B          | 321 to 432                  | 6.88                | 6.64                | under 0.1                | 0         | Leave as is |             |
| 4472    | CRC-2207    | A          | 305 to 416                  | 7.01                | 6.70                | under 0.1                | 0         | Leave as is | **RELEASE** |
|         |             | B          | 433 to 544                  | 6.78                | 6.24                | under 0.1                | 0         | Leave as is |             |
| 4473    | CRC-2208    | A          | 417 to 528                  | 6.56                | 5.95                | under 0.1                | 0         | Leave as is | **RELEASE** |
|         |             | B          | 633 to 744                  | 6.37                | 5.98                | under 0.1                | 0         | Leave as is |             |
| 4474    | CRC-2208    | A          | 529 to 640                  | 6.59                | 6.16                | under 0.1                | 0         | Leave as is | **RELEASE** |
|         |             | B          | 745 to 856                  | 6.56                | 6.12                | 0.1                      | 0         | Leave as is |             |
| 4475    | CRC-2209    | A          | 785 to 896                  | 6.44                | 6.21                | 0.1                      | 0         | Leave as is | **RELEASE** |
|         |             | B          | 857 to 968                  | 6.08                | 5.69                | 0.2                      | 0         | Leave as is |             |
| 4476    | CRC-2209    | A          | 897 to 1,008                | 6.61                | 6.26                | 0.3                      | 0         | Leave as is | **RELEASE** |
|         |             | B          | 969 to 1,080                | 6.01                | 5.49                | 0.4                      | 0         | Leave as is |             |
| 4477    | CRC-2210    | A          | 1,225 to 1,336              | 6.10                | 5.76                | 1.8                      | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,009 to 1,120              | 5.95                | 5.50                | 0.5                      | 0         | **RE-ROLL** |             |
| 4478    | CRC-2210    | A          | 1,121 to 1,232              | 5.73                | 5.47                | 1.0                      | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,337 to 1,448              | 6.01                | 5.68                | 3.2                      | 0         | **RE-ROLL** |             |
| 4479    | CRC-2211    | A          | 1,233 to 1,344              | 6.29                | 5.96                | 1.9                      | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,449 to 1,560              | 5.60                | 4.58                | 5.4                      | 0         | **RE-ROLL** |             |
| 4480    | CRC-2211    | A          | 1,561 to 1,672              | 6.23                | 5.94                | 8.6                      | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,513 to 1,624              | 5.55                | 4.98                | 7.0                      | 0         | **RE-ROLL** |             |
| 4481    | CRC-2212    | A          | 1,673 to 1,784              | 5.45                | 5.19                | 13                       | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,625 to 1,736              | 5.49                | 5.28                | 11                       | 0         | **RE-ROLL** |             |
| 4482    | CRC-2212    | A          | 1,737 to 1,848              | 5.37                | 4.81                | 16                       | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,785 to 1,896              | 5.16                | 4.38                | 19                       | 1         | **RE-ROLL** |             |
| 4483    | CRC-2213    | A          | 1,921 to 2,032              | 5.33                | 4.58                | 28                       | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 2,017 to 2,128              | 5.54                | 5.03                | 36                       | 1         | **RE-ROLL** |             |
| 4484    | CRC-2213    | A          | 1 to 112                    | 7.40                | 7.09                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 2,129 to 2,240              | 4.94                | 4.32                | 46                       | 0         | **RE-ROLL** |             |
| 4485    | CRC-2214    | A          | 2,241 to 2,352              | 4.86                | 4.36                | 56                       | 2         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 113 to 224                  | 7.16                | 6.67                | under 0.1                | 0         | Leave as is |             |
| 4486    | CRC-2214    | A          | 2,353 to 2,464              | 4.98                | 4.15                | 67                       | 0         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 345 to 456                  | 6.82                | 6.42                | under 0.1                | 0         | Leave as is |             |
| 4487    | CRC-2215    | A          | 457 to 568                  | 6.90                | 6.38                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 2,585 to 2,696              | 4.66                | 4.14                | 86                       | 6         | **RE-ROLL** |             |
| 4488    | CRC-2215    | A          | 569 to 680                  | 6.35                | 5.94                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 2,697 to 2,808              | 4.27                | 3.86                | 93                       | 8         | **RE-ROLL** |             |
| 4489    | CRC-2216    | A          | 849 to 960                  | 6.27                | 5.67                | 0.2                      | 0         | Leave as is | **HOLD**    |
|         |             | B          | 2,809 to 2,920              | 4.65                | 4.06                | 99                       | 5         | **RE-ROLL** |             |
| 4490    | CRC-2216    | A          | 961 to 1,072                | 6.19                | 5.91                | 0.4                      | 0         | Leave as is | **HOLD**    |
|         |             | B          | 2,921 to 3,032              | 4.50                | 3.66                | 104                      | 7         | **RE-ROLL** |             |
| 4491    | CRC-2217    | A          | 3,033 to 3,144              | 4.65                | 3.97                | 107                      | 12        | **RE-ROLL** | **HOLD**    |
|         |             | B          | 1,241 to 1,352              | 6.24                | 5.48                | 2.0                      | 0         | **RE-ROLL** |             |
| 4492    | CRC-2217    | A          | 1 to 112                    | 7.10                | 6.70                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 1,353 to 1,464              | 5.56                | 4.85                | 3.5                      | 0         | **RE-ROLL** |             |
| 4493    | CRC-2218    | A          | 205 to 316                  | 7.07                | 6.67                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 1,465 to 1,576              | 5.67                | 5.28                | 5.8                      | 0         | **RE-ROLL** |             |
| 4494    | CRC-2218    | A          | 317 to 428                  | 6.80                | 5.96                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 1,713 to 1,824              | 5.26                | 4.60                | 15                       | 0         | **RE-ROLL** |             |
| 4495    | CRC-2219    | A          | 1,825 to 1,936              | 5.47                | 4.98                | 21                       | 1         | **RE-ROLL** | **HOLD**    |
|         |             | B          | 521 to 632                  | 6.72                | 6.22                | under 0.1                | 0         | Leave as is |             |
| 4496    | CRC-2219    | A          | 633 to 744                  | 6.45                | 5.59                | under 0.1                | 0         | Leave as is | **HOLD**    |
|         |             | B          | 1,937 to 2,048              | 4.84                | 4.39                | 29                       | 1         | **RE-ROLL** |             |

##### 4. Root cause of occurrence

*Why the joints leaked. Give the statistical evidence.*

[TABLE]

##### 5. Root cause of escape

*Why supplier inspection did not find it.*

[TABLE]

##### 6. Other causes considered

*One line for each. State the comparison or test, the result and whether the cause is ruled in or out.*

| **Possible cause**                                  | **Comparison or test used**                                       | **Result**                                                                                                                                                                                                                                                                               | **In / out**         |
|-----------------------------------------------------|-------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| **Roll set wear**                                   | Wall reduction against joints made on the set, 312 joints         | Loses 0.95 points per 1,000 joints. Returns to 7.1 to 7.4% on a new set.                                                                                                                                                                                                                 | **IN**               |
| **Evening shift**                                   | Evening against day at the same joint count; 52 header averages   | Evening leaks more overall (1.6 against 0.4 per 100) because 9 of its 15 headers were on sets past 1,600 joints. Day had 8 of 37. Past 1,882 joints, evening leaked less: 3.0 against 4.2. Shift effect 0.14 points, p = 0.15. On sets at 800 or less evening averaged 6.75%, day 6.82%. | **Out**              |
| **Tube heats**                                      | Three heats at the same joint count; mill certs                   | Effects 0.03 and 0.06 points, p = 0.75 and 0.50. On new sets all three average 6.7 to 6.9%. K24817 never leaked because it never saw a set past 1,672 joints. All certs meet SA-179.                                                                                                     | **Out**              |
| **Oversize holes**                                  | 312 holes against the drawing and against wall reduction          | Holes 1.010 to 1.015 in.; drawing allows 1.010 to 1.016. Effect 0.001 points per 0.001 in., p = 0.95. Average hole is the same on headers that leaked and did not, within 0.0001 in.                                                                                                     | **Out**              |
| **Motor or torque dial**                            | RM-1 against RM-2; before and after each set change               | All joints at dial 4.5. Both motors recovered with a new set and no adjustment. RM-2 made 42 of the 44 leaks but rolls 0.13 points heavier at the same count (p = 0.07).                                                                                                                 | **Out**              |
| **Bore gauge**                                      | Before and after new anvils on Sept 11                            | Shift of 0.002 points, p = 0.97.                                                                                                                                                                                                                                                         | **Out**              |
| **Header, row, lubrication**                        | A against B; rows 1 to 4; place in the 10-joint lubrication cycle | Rows within 0.03 points; no lubrication pattern. B is 0.17 points lighter than A (p = 0.02). We cannot explain it, but EX-08 lost about 2.8 points over its life.                                                                                                                        | **Out** as the cause |
| **Run test**                                        | Conditions on all 26 sections                                     | Same 4 hours, 600 psig and technician on every section. Leaks follow the roll set, not the test.                                                                                                                                                                                         | **Out**              |
| **Hole finish, grooves, tube cleaning, roll depth** | Not recorded, so judged from the set changes                      | Wall reduction recovered on the first header after each new set. Nothing in the log shows any other change.                                                                                                                                                                              | **Out**, indirect    |

##### 7. Permanent corrective action

*State exact limits, settings, intervals or tolerances, and the document each one goes in.*

[TABLE]

Basis for the limits chosen:

[TABLE]

##### 8. Expected result and verification

*Joint quality expected after the change, how it will be checked, sample size, and what result closes the SCAR.*

[TABLE]

##### 9. Sign-off

|                | **Name**    | **Title** | **Date** |
|----------------|-------------|-----------|----------|
| Supplier       | Beverly Lee | Quality   |          |
| Cimarron Ridge |             |           |          |
