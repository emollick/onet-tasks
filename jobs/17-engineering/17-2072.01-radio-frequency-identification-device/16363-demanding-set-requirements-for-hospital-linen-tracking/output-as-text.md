# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Piece\_Tracking\_Figures.xlsx

[Open the file](output/Piece_Tracking_Figures.xlsx) · Excel workbook, 819 KB

**Sheet: Start here**

| Piece tracking: the figures behind the requirements |   |   |
|---|---|---|
| Brays Crossing Textile Services, Holmes Road. Working papers to the requirements document of April 17, 2026. INTERNAL: do not send to bidders. |   |   |
| Result | Value | Where it comes from |
| Goods on the list, product codes | 9 | Goods, column W |
| Share of Harbor Oaks Baseline Loss Value (at least 65% needed) | 0.6865 | Goods, row 29; alternatives on Options |
| Baseline Loss Value, all 23 codes \$ | 997977 | Goods, column N |
| Pieces to tag before October 1 | 204600 | Goods and Tagging |
| Pieces the presses can do | 212660 | Tagging |
| Fit-out cost \$ (limit \$200,000) | 188232 | Tagging |
| Annual recovery \$, memo method | 479560 | Goods, column R |
| Annual tag cost \$ | 229144 | Goods, column Q |
| Recovery over cost (hurdle 1.5) | 2.0928 | Goods, column S |
| Bath blankets alone, recovery over cost | 1.0785 | Goods, row 17: needs a written exception |
| Carts in the busiest hour, with Katy | 86 | Volumes |
| Designated pieces in the busiest hour, with Katy | 7832 | Volumes |
| Carts conforming at 99.5% piece accuracy | 0.9432 | Accuracy |
| Chance of passing a month at 99.5% | 0.2155 | Accuracy |
| Carts conforming at the required 99.9% | 0.9978 | Accuracy |
| Chance of passing a month at 99.9% | 0.9947 | Accuracy |
| 2023 portal carts that would have conformed | 14 | Portal trial |
| Longest outage, hours | 61.3333 | Outages |
| First day a charge can arise | 2026-12-30 | Dates |
| How to read it |   |   |
| Blue figures are typed in from a source. Black figures are formulas. Yellow cells are the ones the document quotes. |   |   |
| To try another goods list, change column W on Goods, or the 1s and 0s on Options. |   |   |
| The Carts sheet holds 3,187 rows with running-hour formulas. It can take a few seconds to recalculate. |   |   |
| The Trace sheet ties each requirement number in the document to the cell its figure comes from. |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue cells are typed in from the source named. Everything else in this workbook is a formula. Change a blue cell and the rest follows. |   |   |   |
| Input | Value | Unit | Source |
| Cost per piece tagged | 0.92 | \$ | Controller memo 1 Apr 2026, item 1 |
| Opening fit-out money | 200000 | \$ | Controller memo, item 2 |
| Years the fit-out cost is spread over | 3 | years | Controller memo, item 3 |
| Share of replacement cost we may charge | 0.7 |   | Amendment 3, art. 5.3; memo item 4 |
| Hurdle: annual recovery over annual tag cost | 1.5 | times | Controller memo, item 5 |
| Least share of Baseline Loss Value to be designated | 0.65 |   | Amendment 3, art. 2.1 |
| Share of each code tagged by the Effective Date | 0.98 |   | Amendment 3, art. 3.1 |
| Scrub tops already tagged (hospital cabinet program) | 8640 | pieces | Facility profiles, Scrub cabinets sheet |
| Scrub pants already tagged (hospital cabinet program) | 8640 | pieces | Facility profiles, Scrub cabinets sheet |
| Heat seal presses | 2 |   | Plant Manager email 2 Apr 2026 |
| Pieces per hour per press | 245 | pieces/h | Plant Manager email 2 Apr 2026 |
| Productive hours a shift | 7 | hours | Plant Manager email 2 Apr 2026 |
| First production day | 2026-07-06 |   | Plant Manager email 2 Apr 2026 |
| Last production day | 2026-09-30 |   | Plant Manager email 2 Apr 2026 |
| Closed, Labor Day | 2026-09-07 |   | Plant Manager email 2 Apr 2026 |
| Katy Regional, added clean volume | 0.22 |   | COO interview 23 Mar 2026 |
| Amendment Effective Date | 2026-10-01 |   | Amendment 3, preamble |
| Days before a piece is Unreturned | 90 | days | Amendment 3, art. 5.1 |
| Months records are kept after invoice | 36 | months | Amendment 3, art. 5.5 |
| Cart tolerance, share of actual count | 0.01 |   | Amendment 3, art. 4.2 |
| Carts counted jointly each month | 50 | carts | Amendment 3, art. 4.3 |
| Share of counted carts that must conform | 0.98 |   | Amendment 3, art. 4.3 |
| Reversals above which a code is refunded for the quarter | 0.02 |   | Amendment 3, art. 5.4 |
| Required piece accuracy at pack-out | 0.999 |   | Set in this document; see Accuracy sheet |
| Required share of tags working at 100 cycles | 0.99 |   | Set in this document; see Tag life sheet |
| Required capture at rag-out | 0.998 |   | Set in this document; see Tag life sheet |
| Longest time allowed per stack at pack-out | 3 | seconds | Plant Manager interview 23 Mar 2026 |
| Nightly posting starts | 02:00 |   | LinenTrac facts sheet |
| Nightly posting normally done | 03:15 |   | LinenTrac facts sheet |

**Sheet: Goods**

| Which goods: loss, cost, recovery and the choice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loss = opening + new - condemned - sold - closing (Schedule B.1). Share by clean deliveries (B.2). Put 1 or 0 in column W to change the list; totals, volumes and accuracy follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Description | Opening count | New pieces | Condemned | Sold or moved | Closing count | Pieces lost | Delivered to Harbor Oaks | Delivered, all | Harbor Oaks share | Replace-ment cost \$ | Harbor Oaks pieces lost | Harbor Oaks loss value \$ | Share of baseline | Fit-out cost \$, whole code |
| FS-66 | Flat sheet 66x104 T180 | 119400 | 66950 | 52300 | 400 | 117850 | 15800 | 1391040 | 3312000 | 0.42 | 4.35 | 6636 | 28866.6 | 0.0289 | 108422 |
| KF-36 | Fitted sheet, knit 36x84 | 82900 | 42150 | 31200 | 0 | 84150 | 9700 | 922780 | 2146000 | 0.43 | 5.6 | 4171 | 23357.6 | 0.0234 | 77418 |
| DS-54 | Draw sheet 54x72 | 61200 | 27000 | 21800 | 0 | 60300 | 6100 | 487080 | 1188000 | 0.41 | 3.3 | 2501 | 8253.3 | 0.0083 | 55476 |
| PC-42 | Pillowcase 42x34 | 128000 | 85700 | 44800 | 0 | 131400 | 37500 | 1520400 | 3620000 | 0.42 | 0.98 | 15750 | 15435 | 0.0155 | 120888 |
| BT-24 | Bath towel 24x48 | 149600 | 78900 | 36900 | 600 | 151200 | 39800 | 1316000 | 3290000 | 0.4 | 1.85 | 15920 | 29452 | 0.0295 | 139104 |
| HT-16 | Hand towel 16x27 | 88500 | 52700 | 21700 | 0 | 90100 | 29400 | 701100 | 1710000 | 0.41 | 0.82 | 12054 | 9884.28 | 0.0099 | 82892 |
| WC-12 | Washcloth 12x12 | 214000 | 241500 | 61000 | 0 | 208500 | 186000 | 1881600 | 4480000 | 0.42 | 0.31 | 78120 | 24217.2 | 0.0243 | 191820 |
| UP-34 | Underpad, reusable 34x36 | 26900 | 15850 | 11900 | 0 | 26150 | 4700 | 296800 | 742000 | 0.4 | 7.9 | 1880 | 14852 | 0.0149 | 24058 |
| PG-IV | Patient gown, IV snap sleeve | 86300 | 60450 | 30600 | 350 | 88400 | 27400 | 1074600 | 2388000 | 0.45 | 6.2 | 12330 | 76446 | 0.0766 | 81328 |
| PG-XB | Patient gown, bariatric | 8050 | 3990 | 1840 | 0 | 8240 | 1960 | 85500 | 171000 | 0.5 | 9.1 | 980 | 8918 | 0.0089 | 7580.8 |
| PG-PD | Patient gown, pediatric | 6900 | 3060 | 1700 | 0 | 7020 | 1240 | 44840 | 118000 | 0.38 | 5.4 | 471.2 | 2544.48 | 0.0025 | 6458.4 |
| PG-IM | Patient gown, imaging (tie, no snaps) | 5280 | 3110 | 1260 | 0 | 5410 | 1720 | 107420 | 131000 | 0.82 | 6.6 | 1410.4 | 9308.64 | 0.0093 | 4977.2 |
| BB-70 | Bath blanket 70x90 | 51100 | 41750 | 11900 | 0 | 52300 | 28650 | 653760 | 1362000 | 0.48 | 6.1 | 13752 | 83887.2 | 0.0841 | 48116 |
| TB-66 | Thermal blanket 66x90 | 35500 | 28400 | 6800 | 0 | 36200 | 20900 | 354760 | 724000 | 0.49 | 9.8 | 10241 | 100362 | 0.1006 | 33304 |
| SC-TP | Scrub top, ceil blue (all sizes) | 30600 | 28750 | 5900 | 0 | 31150 | 22300 | 523160 | 902000 | 0.58 | 10.4 | 12934 | 134514 | 0.1348 | 28658 |
| SC-PT | Scrub pant, ceil blue (all sizes) | 31000 | 29980 | 6100 | 0 | 31480 | 23400 | 520260 | 897000 | 0.58 | 10.9 | 13572 | 147935 | 0.1482 | 28961.6 |
| WJ-LS | Warm-up jacket, long sleeve | 9650 | 6820 | 1500 | 0 | 9820 | 5150 | 126880 | 208000 | 0.61 | 14.2 | 3141.5 | 44609.3 | 0.0447 | 9034.4 |
| LC-41 | Lab coat, staff 41 in | 6120 | 2550 | 960 | 0 | 6230 | 1480 | 42480 | 118000 | 0.36 | 19.25 | 532.8 | 10256.4 | 0.0103 | 5731.6 |
| IG-L2 | Isolation gown, reusable, Level 2 | 40200 | 31900 | 8900 | 0 | 41300 | 21900 | 659000 | 1318000 | 0.5 | 9.3 | 10950 | 101835 | 0.102 | 37996 |
| SG-L4 | Surgical gown, reusable, Level 4 | 7310 | 3330 | 1290 | 0 | 7420 | 1930 | 65076 | 98600 | 0.66 | 41 | 1273.8 | 52225.8 | 0.0523 | 6826.4 |
| SD-72 | Surgical drape, reusable 72x108 | 5900 | 1630 | 940 | 0 | 5980 | 610 | 47388 | 71800 | 0.66 | 23.5 | 402.6 | 9461.1 | 0.0095 | 5501.6 |
| OT-18 | OR towel, blue huck 18x27 | 38800 | 24800 | 14200 | 0 | 39600 | 9800 | 391680 | 612000 | 0.64 | 1.12 | 6272 | 7024.64 | 0.007 | 36432 |
| CC-PV | Privacy curtain, cubicle, mesh top | 5480 | 2455 | 420 | 0 | 5610 | 1905 | 7279 | 11740 | 0.62 | 46 | 1181.13 | 54332.1 | 0.0544 | 5161.2 |
| All 23 |   | 1238690 | 883725 | 375910 | 1350 | 1245810 | 499345 | 13220883 | 29619140 |   |   | 226476 | 997977 | 1 | 1,146,145.20 |
| On the list |   | 217380 | 175110 | 44290 | 0 | 221880 | 126320 | 2992764 | 5699400 |   |   | 66799.7 | 685085 | 0.6865 | 204130 |
| Green rows are on the list. Annual tag cost uses the whole code at \$0.92, including the scrubs that already have a tag, so the scrub ratios are slightly understated. Nothing turns on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condemned counts come from rag-bin weights, not from counting pieces. See the sensitivity at the foot of the Options sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days per turn is an average over the pool. It hides the slow pieces; the weekly tagging count by code is the real check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Options**

| Goods lists compared |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1 = on the list. Tests: at least 65% of baseline, no more than \$200,000, and no more pieces than the presses can do by September 30. |   |   |   |   |   |   |   |
| Code | Description | A. Eight codes that pass and can be charged | B. A plus bath blankets (recommended) | C. A plus curtains | D. A plus IV gowns | E. B plus imaging gowns | F. Every piece we own |
| FS-66 | Flat sheet 66x104 T180 | 0 | 0 | 0 | 0 | 0 | 1 |
| KF-36 | Fitted sheet, knit 36x84 | 0 | 0 | 0 | 0 | 0 | 1 |
| DS-54 | Draw sheet 54x72 | 0 | 0 | 0 | 0 | 0 | 1 |
| PC-42 | Pillowcase 42x34 | 0 | 0 | 0 | 0 | 0 | 1 |
| BT-24 | Bath towel 24x48 | 0 | 0 | 0 | 0 | 0 | 1 |
| HT-16 | Hand towel 16x27 | 0 | 0 | 0 | 0 | 0 | 1 |
| WC-12 | Washcloth 12x12 | 0 | 0 | 0 | 0 | 0 | 1 |
| UP-34 | Underpad, reusable 34x36 | 0 | 0 | 0 | 0 | 0 | 1 |
| PG-IV | Patient gown, IV snap sleeve | 0 | 0 | 0 | 1 | 0 | 1 |
| PG-XB | Patient gown, bariatric | 0 | 0 | 0 | 0 | 0 | 1 |
| PG-PD | Patient gown, pediatric | 0 | 0 | 0 | 0 | 0 | 1 |
| PG-IM | Patient gown, imaging (tie, no snaps) | 0 | 0 | 0 | 0 | 1 | 1 |
| BB-70 | Bath blanket 70x90 | 0 | 1 | 0 | 0 | 1 | 1 |
| TB-66 | Thermal blanket 66x90 | 1 | 1 | 1 | 1 | 1 | 1 |
| SC-TP | Scrub top, ceil blue (all sizes) | 1 | 1 | 1 | 1 | 1 | 1 |
| SC-PT | Scrub pant, ceil blue (all sizes) | 1 | 1 | 1 | 1 | 1 | 1 |
| WJ-LS | Warm-up jacket, long sleeve | 1 | 1 | 1 | 1 | 1 | 1 |
| LC-41 | Lab coat, staff 41 in | 1 | 1 | 1 | 1 | 1 | 1 |
| IG-L2 | Isolation gown, reusable, Level 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| SG-L4 | Surgical gown, reusable, Level 4 | 1 | 1 | 1 | 1 | 1 | 1 |
| SD-72 | Surgical drape, reusable 72x108 | 1 | 1 | 1 | 1 | 1 | 1 |
| OT-18 | OR towel, blue huck 18x27 | 0 | 0 | 0 | 0 | 0 | 1 |
| CC-PV | Privacy curtain, cubicle, mesh top | 0 | 0 | 1 | 0 | 0 | 1 |
| Share of baseline |   | 0.6024 | 0.6865 | 0.6569 | 0.679 | 0.6958 | 1 |
| Pieces to tag |   | 152300 | 204600 | 157910 | 240700 | 210010 | 1228530 |
| Fit-out cost \$ |   | 140116 | 188232 | 145277 | 221444 | 193209 | 1,130,247.60 |
| Annual recovery \$, memo method |   | 420838 | 479560 | 458871 | 474351 | 486076 | 698584 |
| Annual tag cost \$ |   | 174696 | 229144 | 178675 | 257419 | 233665 | 1,195,075.40 |
| Recovery over cost |   | 2.409 | 2.0928 | 2.5682 | 1.8427 | 2.0802 | 0.5846 |
| Recovery less cost \$ |   | 246143 | 250415 | 280196 | 216932 | 252411 | -496492 |
| 65% met? |   | NO | yes | yes | yes | yes | yes |
| Within the money? |   | yes | yes | yes | NO | yes | NO |
| Within press capacity? |   | yes | yes | yes | NO | yes | NO |
| Working days on two presses |   | 44.4023 | 59.6501 | 46.0379 | 70.1749 | 61.2274 | 358.172 |
| Room over 65%, points of baseline |   | -4.7583 | 3.6474 | 0.6859 | 2.9018 | 4.5801 | 35 |
| Why C does not work: the recovery shown for curtains (\$38,032) would be charged and then refunded, because most curtains hang longer than 90 days. Without it, C recovers the same as A, and clears 65% by 0.69 points only. |   |   |   |   |   |   |   |
| Is there any list without bath blankets or curtains? |   |   |   |   |   |   |   |
| Points still needed after list A |   |   |   |   | 4.7583 |   |   |
| Press capacity left after list A, pieces |   |   |   |   | 60360 |   |   |
| IV gowns, pieces (a code cannot be designated in part, art. 2.2) |   |   |   |   | 88400 | does not fit |   |
| Best four of the rest by points per piece: imaging, bariatric, pediatric gowns, underpads; pieces |   |   |   |   | 46820 |   |   |
| Points those four add |   |   |   |   | 3.5695 |   |   |
| Capacity then left, filled with fitted sheets at their points per piece (best case) |   |   |   |   | 0.3766 |   |   |
| Most that can be added |   |   |   |   | 3.9461 | short of what is needed |   |
| Every combination of the 22 codes other than curtains was also tried by computer (4.2 million lists). 31 meet 65%, the money and the presses. All 31 include bath blankets. |   |   |   |   |   |   |   |
| If the condemned count is wrong (rag bins are weighed, not counted) |   |   |   |   |   |   |   |
| True condemned as a share of recorded |   | Share of baseline on the recommended list | 65% met? |   |   |   |   |
| 0.75 |   | 0.6409 | NO |   |   |   |   |
| 0.8 |   | 0.6489 | NO |   |   |   |   |
| 0.85 |   | 0.6575 | yes |   |   |   |   |
| 0.9 |   | 0.6665 | yes |   |   |   |   |
| 1 |   | 0.6865 | yes |   |   |   |   |
| 1.1 |   | 0.7093 | yes |   |   |   |   |
| 1.2 |   | 0.7358 | yes |   |   |   |   |
| The list holds unless the true condemned count is about a fifth lower than recorded, across every code at once. |   |   |   |   |   |   |   |

**Sheet: Tagging**

| Can the pool be tagged by October 1? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Capacity from the Plant Manager's email of April 2. Surgical gowns and drapes go through Mending inside the same daily count. |   |   |   |   |   |   |   |
| Pieces on the list, March 2026 count | 221880 |   |   |   |   |   |   |
| Less scrubs already tagged | 17280 |   |   |   |   |   |   |
| Pieces to tag | 204600 |   |   |   |   |   |   |
| Fit-out cost \$ | 188232 |   |   |   |   |   |   |
| Left from the fit-out money \$ | 11768 |   |   |   |   |   |   |
| Production days, Mon to Fri less Labor Day | 62 |   |   |   |   |   |   |
| Pieces a day, both presses | 3430 |   |   |   |   |   |   |
| Pieces by September 30 | 212660 |   |   |   |   |   |   |
| Spare, pieces | 8060 |   |   |   |   |   |   |
| Spare, working days, if every piece is tagged | 2.3499 |   |   |   |   |   |   |
| Fewest pieces to tag for 98% of every code | 200165 |   |   |   |   |   |   |
| Spare, working days, at 98% | 3.6429 |   |   |   |   |   |   |
| Calendar days, first to last press day | 87 |   |   |   |   |   |   |
| Code on the list | March count | Already tagged | To tag | 98% of count | Fewest to tag | Days per turn | Turns seen before 1 Oct |
| BB-70  Bath blanket 70x90 | 52300 | 0 | 52300 | 51254 | 51254 | 13.855 | 6.2793 |
| TB-66  Thermal blanket 66x90 | 36200 | 0 | 36200 | 35476 | 35476 | 18.0735 | 4.8137 |
| SC-TP  Scrub top, ceil blue (all sizes) | 31150 | 8640 | 22510 | 30527 | 21887 | 12.4938 | 6.9635 |
| SC-PT  Scrub pant, ceil blue (all sizes) | 31480 | 8640 | 22840 | 30851 | 22211 | 12.7119 | 6.844 |
| WJ-LS  Warm-up jacket, long sleeve | 9820 | 0 | 9820 | 9624 | 9624 | 17.0831 | 5.0928 |
| LC-41  Lab coat, staff 41 in | 6230 | 0 | 6230 | 6106 | 6106 | 19.1006 | 4.5548 |
| IG-L2  Isolation gown, reusable, Level 2 | 41300 | 0 | 41300 | 40474 | 40474 | 11.2851 | 7.7093 |
| SG-L4  Surgical gown, reusable, Level 4 | 7420 | 0 | 7420 | 7272 | 7272 | 27.2639 | 3.191 |
| SD-72  Surgical drape, reusable 72x108 | 5980 | 0 | 5980 | 5861 | 5861 | 30.1964 | 2.8811 |
| Total | 221880 | 17280 | 204600 | 217445 | 200165 |   |   |
| (This table shows the nine recommended codes; it does not follow the switches on Goods.) |   |   |   |   |   |   |   |
| Privacy curtains, for comparison |   |   |   |   |   |   |   |
| Days per turn | 172.396 |   |   |   |   |   |   |
| Share of curtains that would come through the plant by September 30, at most | 0.5047 |   |   |   |   |   |   |
| Scrubs already tagged: the 17,280 are from the February 2026 site visit. Some will have been lost or ragged by October. If more than this many are gone, the presses cannot tag every piece: | 8060 |   |   |   |   |   |   |
| If more than this many are gone, 98% is out of reach without mill-tagged goods: | 12495 |   |   |   |   |   |   |
| New scrubs arriving tagged from the mill, July to September, at the FY26 rate | 14682.5 |   |   |   |   |   |   |
| Costs outside the \$200,000 |   |   |   |   |   |   |   |
| Pieces to fill the Katy pool, at 22% of the list | 48813.6 |   |   |   |   |   |   |
| Tags for them at \$0.92 | 44908.5 |   |   |   |   |   |   |
| Mill-fitted tags on new goods, a full year at the FY26 rate | 161101 |   |   |   |   |   |   |
| Of which July 2026 to March 2027, nine months | 120826 |   |   |   |   |   |   |
| Untagged blankets for the MR suite, if no tag passes at 7 T |   |   |   |   |   |   |   |
| Bath blankets a day, Medical Center MR holding | 90 |   |   |   |   |   |   |
| Days per turn, bath blankets | 13.855 |   |   |   |   |   |   |
| Pieces needed | 1250 |   |   |   |   |   |   |
| Cost at the mill price \$ | 7625 |   |   |   |   |   |   |

**Sheet: Volumes**

| How many, how fast |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Busiest 60 minutes in the two weeks, any start time, then plus 22% for Katy on the same lanes and hours. Two weeks in March may not hold the busiest night of the year. |   |   |   |   |   |   |
| Busiest 60 minutes | Whole plant | Lane 1 | Lane 2 | Lane 3 | Lane 4 | Surgical packs |
| Carts closed, March 2026 | 70 | 27 | 28 | 13 | 25 | 6 |
| Designated pieces, March 2026 | 6419 | 1552 | 1155 | 3351 | 1813 | 195 |
| Designated stacks, March 2026 | 738 | 177 | 139 | 356 | 183 | 195 |
| Carts closed, with Katy | 86 | 33 | 35 | 16 | 31 | 8 |
| Designated pieces, with Katy | 7832 | 1894 | 1410 | 4089 | 2212 | 238 |
| Designated stacks, with Katy | 901 | 216 | 170 | 435 | 224 | 238 |
| Read time in that hour at 3 s a stack, minutes |   | 10.8 | 8.5 | 21.75 | 11.2 | 11.9 |
| The 25 carts an hour quoted in interview is the average over the night. The busiest hour is nearly three times that. |   |   |   |   |   |   |
| Night (ship date) | Carts closed | Carts shipped | Designated pieces | Designated stacks | All pieces | Carts an hour, 19:00 to 04:30 |
| 2026-03-02 | 281 | 280 | 19482 | 2652 | 100409 | 29.5789 |
| 2026-03-03 | 230 | 226 | 15920 | 2170 | 83051 | 24.2105 |
| 2026-03-04 | 230 | 224 | 15780 | 2153 | 83239 | 24.2105 |
| 2026-03-05 | 235 | 233 | 16125 | 2175 | 83262 | 24.7368 |
| 2026-03-06 | 266 | 264 | 18215 | 2461 | 93546 | 28 |
| 2026-03-07 | 193 | 192 | 13072 | 1789 | 68199 | 20.3158 |
| 2026-03-08 | 159 | 159 | 11120 | 1507 | 57625 | 16.7368 |
| 2026-03-09 | 288 | 282 | 19505 | 2656 | 101942 | 30.3158 |
| 2026-03-10 | 230 | 227 | 16160 | 2194 | 82951 | 24.2105 |
| 2026-03-11 | 224 | 222 | 15692 | 2136 | 81133 | 23.5789 |
| 2026-03-12 | 228 | 228 | 15892 | 2145 | 82679 | 24 |
| 2026-03-13 | 267 | 265 | 18088 | 2456 | 94867 | 28.1053 |
| 2026-03-14 | 192 | 191 | 13075 | 1774 | 68146 | 20.2105 |
| 2026-03-15 | 164 | 160 | 11595 | 1574 | 59141 | 17.2632 |
| Average night | 227.643 | 225.214 | 15694.4 | 2131.57 | 81442.1 | 23.9624 |
| Busiest night | 288 | 282 | 19505 | 2656 | 101942 | 30.3158 |
| Busiest night, with Katy | 352 | 345 | 23797 | 3241 | 124370 |   |
| Manifests in the two weeks | 3187 |   |   |   |   |   |
| Void (reopened and repacked) | 34 |   |   |   |   |   |
| Shipped | 3153 |   |   |   |   |   |
| Harbor Oaks carts shipped | 1462 |   |   |   |   |   |
| Of those, with at least one designated piece | 1165 |   |   |   |   |   |
| Average designated pieces on them | 98.0953 |   |   |   |   |   |
| Shipped carts closed while LinenTrac is read-only (02:00 to 03:15) | 770 |   |   |   |   |   |
| As a share of shipped carts | 0.2442 |   |   |   |   |   |
| Shortest gap from pack close to load scan, minutes | 21.2667 |   |   |   |   |   |
| Most carts loaded at one door inside 60 seconds | 6 |   |   |   |   |   |
| Route R02 carts, Monday March 2 | 45 |   |   |   |   |   |
| Loading time for them, minutes | 14.0167 |   |   |   |   |   |
| The same, carts with Katy volume | 55 |   |   |   |   |   |
| Records to hold |   |   |   |   |   |   |
| Designated pieces delivered a year, FY26, all customers | 5699400 |   |   |   |   |   |
| Pack-out lines over the retention period, with Katy | 24336438 |   |   |   |   |   |
| Tagged pieces in the pool, with Katy | 270694 |   |   |   |   |   |
| Whole pool, all 23 codes, with Katy | 1519889 |   |   |   |   |   |

**Sheet: Accuracy**

| How accurate does pack-out have to be? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each Harbor Oaks cart in the two weeks is tested against the contract tolerance at eight levels of piece accuracy (binomial, pieces independent). Errors bunched on one cart would make it worse. |   |   |   |   |   |   |   |   |   |   |
| Piece accuracy | 0.98 | 0.9853 | 0.99 | 0.995 | 0.998 | 0.999 | 0.9995 | 0.9999 |   |   |
| Carts that conform | 0.586 | 0.6961 | 0.8155 | 0.9432 | 0.991 | 0.9978 | 0.9995 | 1 |   |   |
| Chance a month passes (at most 1 of 50 fails) | 0 | 0 | 0.0005 | 0.2155 | 0.9246 | 0.9947 | 0.9997 | 1 |   |   |
| Chance of 12 clean months | 0 | 0 | 0 | 0 | 0.3906 | 0.9382 | 0.9961 | 1 |   |   |
| Expected charges lost a year \$ | 479560 | 479559 | 479339 | 376237 | 36137.2 | 2543.62 | 155.131 | 0.2332 |   |   |
| 98.53% is what the 2023 portal read. 99.5% is the figure the COO was given in Dallas. 99.9% is the figure required. |   |   |   |   |   |   |   |   |   |   |
| 98.0% is also what happens if 2% of pieces have no tag and nobody notices them. An untagged piece still counts as a piece in the cart (art. 4.4). |   |   |   |   |   |   |   |   |   |   |
| Harbor Oaks carts with a designated piece | 1165 |   | Ten-piece stacks holding an untagged piece, if 98% of pieces are tagged |   |   |   |   |   | 0.1829 |   |
| One month of charges, if a month is failed \$ | 39963.3 |   |   |   |   |   |   |   |   |   |
| Working table: for each cart size, the chance the cart conforms |   |   |   |   |   |   |   |   |   |   |
| Designated pieces on the cart | 0.98 | 0.9853 | 0.99 | 0.995 | 0.998 | 0.999 | 0.9995 | 0.9999 | Allowed | Carts this size |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 2 | 0.9996 | 0.9998 | 0.9999 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 3 | 0.9988 | 0.9994 | 0.9997 | 0.9999 | 1 | 1 | 1 | 1 | 1 | 0 |
| 4 | 0.9977 | 0.9987 | 0.9994 | 0.9999 | 1 | 1 | 1 | 1 | 1 | 0 |
| 5 | 0.9962 | 0.9979 | 0.999 | 0.9998 | 1 | 1 | 1 | 1 | 1 | 0 |
| 6 | 0.9943 | 0.9969 | 0.9985 | 0.9996 | 0.9999 | 1 | 1 | 1 | 1 | 0 |
| 7 | 0.9921 | 0.9957 | 0.998 | 0.9995 | 0.9999 | 1 | 1 | 1 | 1 | 0 |
| 8 | 0.9897 | 0.9943 | 0.9973 | 0.9993 | 0.9999 | 1 | 1 | 1 | 1 | 0 |
| 9 | 0.9869 | 0.9927 | 0.9966 | 0.9991 | 0.9999 | 1 | 1 | 1 | 1 | 0 |
| 10 | 0.9838 | 0.991 | 0.9957 | 0.9989 | 0.9998 | 1 | 1 | 1 | 1 | 0 |
| 11 | 0.9805 | 0.9891 | 0.9948 | 0.9987 | 0.9998 | 0.9999 | 1 | 1 | 1 | 0 |
| 12 | 0.9769 | 0.9871 | 0.9938 | 0.9984 | 0.9997 | 0.9999 | 1 | 1 | 1 | 1 |
| 13 | 0.973 | 0.9849 | 0.9928 | 0.9981 | 0.9997 | 0.9999 | 1 | 1 | 1 | 0 |
| 14 | 0.969 | 0.9825 | 0.9916 | 0.9978 | 0.9996 | 0.9999 | 1 | 1 | 1 | 1 |
| 15 | 0.9647 | 0.98 | 0.9904 | 0.9975 | 0.9996 | 0.9999 | 1 | 1 | 1 | 0 |
| 16 | 0.9601 | 0.9774 | 0.9891 | 0.9971 | 0.9995 | 0.9999 | 1 | 1 | 1 | 0 |
| 17 | 0.9554 | 0.9746 | 0.9877 | 0.9968 | 0.9995 | 0.9999 | 1 | 1 | 1 | 2 |
| 18 | 0.9505 | 0.9717 | 0.9862 | 0.9964 | 0.9994 | 0.9998 | 1 | 1 | 1 | 0 |
| 19 | 0.9454 | 0.9687 | 0.9847 | 0.996 | 0.9993 | 0.9998 | 1 | 1 | 1 | 1 |
| 20 | 0.9401 | 0.9655 | 0.9831 | 0.9955 | 0.9993 | 0.9998 | 1 | 1 | 1 | 7 |
| 21 | 0.9347 | 0.9623 | 0.9815 | 0.9951 | 0.9992 | 0.9998 | 0.9999 | 1 | 1 | 3 |
| 22 | 0.929 | 0.9589 | 0.9798 | 0.9946 | 0.9991 | 0.9998 | 0.9999 | 1 | 1 | 6 |
| 23 | 0.9233 | 0.9554 | 0.978 | 0.9941 | 0.999 | 0.9998 | 0.9999 | 1 | 1 | 4 |
| 24 | 0.9174 | 0.9518 | 0.9761 | 0.9936 | 0.9989 | 0.9997 | 0.9999 | 1 | 1 | 7 |
| 25 | 0.9114 | 0.9482 | 0.9742 | 0.9931 | 0.9988 | 0.9997 | 0.9999 | 1 | 1 | 10 |
| 26 | 0.9052 | 0.9444 | 0.9723 | 0.9925 | 0.9987 | 0.9997 | 0.9999 | 1 | 1 | 4 |
| 27 | 0.8989 | 0.9405 | 0.9703 | 0.9919 | 0.9986 | 0.9997 | 0.9999 | 1 | 1 | 2 |
| 28 | 0.8925 | 0.9365 | 0.9682 | 0.9913 | 0.9985 | 0.9996 | 0.9999 | 1 | 1 | 5 |
| 29 | 0.886 | 0.9325 | 0.966 | 0.9907 | 0.9984 | 0.9996 | 0.9999 | 1 | 1 | 6 |
| 30 | 0.8795 | 0.9283 | 0.9639 | 0.9901 | 0.9983 | 0.9996 | 0.9999 | 1 | 1 | 38 |
| 31 | 0.8728 | 0.9241 | 0.9616 | 0.9894 | 0.9982 | 0.9995 | 0.9999 | 1 | 1 | 13 |
| 32 | 0.866 | 0.9198 | 0.9593 | 0.9888 | 0.9981 | 0.9995 | 0.9999 | 1 | 1 | 4 |
| 33 | 0.8592 | 0.9154 | 0.957 | 0.9881 | 0.998 | 0.9995 | 0.9999 | 1 | 1 | 8 |
| 34 | 0.8523 | 0.911 | 0.9546 | 0.9874 | 0.9978 | 0.9995 | 0.9999 | 1 | 1 | 6 |
| 35 | 0.8453 | 0.9065 | 0.9521 | 0.9867 | 0.9977 | 0.9994 | 0.9999 | 1 | 1 | 52 |
| 36 | 0.8382 | 0.9019 | 0.9497 | 0.9859 | 0.9976 | 0.9994 | 0.9998 | 1 | 1 | 9 |
| 37 | 0.8311 | 0.8973 | 0.9471 | 0.9852 | 0.9975 | 0.9993 | 0.9998 | 1 | 1 | 7 |
| 38 | 0.824 | 0.8926 | 0.9445 | 0.9844 | 0.9973 | 0.9993 | 0.9998 | 1 | 1 | 7 |
| 39 | 0.8168 | 0.8878 | 0.9419 | 0.9836 | 0.9972 | 0.9993 | 0.9998 | 1 | 1 | 8 |
| 40 | 0.8095 | 0.883 | 0.9393 | 0.9828 | 0.997 | 0.9992 | 0.9998 | 1 | 1 | 91 |
| 41 | 0.8023 | 0.8782 | 0.9366 | 0.982 | 0.9969 | 0.9992 | 0.9998 | 1 | 1 | 7 |
| 42 | 0.795 | 0.8733 | 0.9338 | 0.9811 | 0.9967 | 0.9992 | 0.9998 | 1 | 1 | 8 |
| 43 | 0.7876 | 0.8683 | 0.931 | 0.9803 | 0.9966 | 0.9991 | 0.9998 | 1 | 1 | 7 |
| 44 | 0.7803 | 0.8634 | 0.9282 | 0.9794 | 0.9964 | 0.9991 | 0.9998 | 1 | 1 | 4 |
| 45 | 0.7729 | 0.8583 | 0.9254 | 0.9785 | 0.9963 | 0.999 | 0.9998 | 1 | 1 | 83 |
| 46 | 0.7655 | 0.8533 | 0.9225 | 0.9776 | 0.9961 | 0.999 | 0.9997 | 1 | 1 | 10 |
| 47 | 0.7581 | 0.8482 | 0.9195 | 0.9767 | 0.9959 | 0.999 | 0.9997 | 1 | 1 | 2 |

… (453 more rows in the original file)

**Sheet: Portal trial**

| The 2023 dock door portal trial, re-scored by the contract rule |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Report AA-23-118. A cart conforms if the count is out by no more than one piece, or 1% of the actual count rounded down, whichever is greater (art. 4.2). |   |   |   |   |   |   |   |   |   |   |
| Cart | Staging | Hand count | Matched | Other | Portal count | Allowed | Count out by | Conforms | Missed | Missed plus wrongly read |
| 1 | Occupied | 156 | 154 | 2 | 156 | 1 | 0 | 1 | 2 | 4 |
| 2 | Occupied | 79 | 78 | 4 | 82 | 1 | 3 | 0 | 1 | 5 |
| 3 | Occupied | 127 | 126 | 4 | 130 | 1 | 3 | 0 | 1 | 5 |
| 4 | Occupied | 232 | 230 | 5 | 235 | 2 | 3 | 0 | 2 | 7 |
| 5 | Occupied | 197 | 192 | 7 | 199 | 1 | 2 | 0 | 5 | 12 |
| 6 | Occupied | 251 | 249 | 5 | 254 | 2 | 3 | 0 | 2 | 7 |
| 7 | Occupied | 239 | 237 | 2 | 239 | 2 | 0 | 1 | 2 | 4 |
| 8 | Occupied | 233 | 228 | 2 | 230 | 2 | 3 | 0 | 5 | 7 |
| 9 | Occupied | 87 | 85 | 2 | 87 | 1 | 0 | 1 | 2 | 4 |
| 10 | Occupied | 196 | 189 | 3 | 192 | 1 | 4 | 0 | 7 | 10 |
| 11 | Occupied | 166 | 164 | 3 | 167 | 1 | 1 | 1 | 2 | 5 |
| 12 | Occupied | 123 | 122 | 3 | 125 | 1 | 2 | 0 | 1 | 4 |
| 13 | Occupied | 129 | 124 | 3 | 127 | 1 | 2 | 0 | 5 | 8 |
| 14 | Occupied | 170 | 168 | 4 | 172 | 1 | 2 | 0 | 2 | 6 |
| 15 | Occupied | 133 | 132 | 3 | 135 | 1 | 2 | 0 | 1 | 4 |
| 16 | Occupied | 195 | 194 | 4 | 198 | 1 | 3 | 0 | 1 | 5 |
| 17 | Occupied | 260 | 256 | 2 | 258 | 2 | 2 | 1 | 4 | 6 |
| 18 | Occupied | 242 | 239 | 2 | 241 | 2 | 1 | 1 | 3 | 5 |
| 19 | Occupied | 240 | 236 | 0 | 236 | 2 | 4 | 0 | 4 | 4 |
| 20 | Occupied | 224 | 223 | 1 | 224 | 2 | 0 | 1 | 1 | 2 |
| 21 | Occupied | 190 | 186 | 3 | 189 | 1 | 1 | 1 | 4 | 7 |
| 22 | Occupied | 229 | 224 | 2 | 226 | 2 | 3 | 0 | 5 | 7 |
| 23 | Occupied | 62 | 61 | 2 | 63 | 1 | 1 | 1 | 1 | 3 |
| 24 | Occupied | 122 | 121 | 3 | 124 | 1 | 2 | 0 | 1 | 4 |
| 25 | Occupied | 84 | 81 | 1 | 82 | 1 | 2 | 0 | 3 | 4 |
| 26 | Occupied | 92 | 90 | 4 | 94 | 1 | 2 | 0 | 2 | 6 |
| 27 | Occupied | 168 | 165 | 3 | 168 | 1 | 0 | 1 | 3 | 6 |
| 28 | Occupied | 64 | 64 | 5 | 69 | 1 | 5 | 0 | 0 | 5 |
| 29 | Occupied | 140 | 137 | 5 | 142 | 1 | 2 | 0 | 3 | 8 |
| 30 | Occupied | 76 | 75 | 5 | 80 | 1 | 4 | 0 | 1 | 6 |
| 31 | Clear | 221 | 221 | 0 | 221 | 2 | 0 | 1 | 0 | 0 |
| 32 | Clear | 128 | 127 | 0 | 127 | 1 | 1 | 1 | 1 | 1 |
| 33 | Clear | 84 | 83 | 0 | 83 | 1 | 1 | 1 | 1 | 1 |
| 34 | Clear | 110 | 107 | 0 | 107 | 1 | 3 | 0 | 3 | 3 |
| 35 | Clear | 228 | 223 | 0 | 223 | 2 | 5 | 0 | 5 | 5 |
| 36 | Clear | 111 | 109 | 0 | 109 | 1 | 2 | 0 | 2 | 2 |
| 37 | Clear | 87 | 85 | 0 | 85 | 1 | 2 | 0 | 2 | 2 |
| 38 | Clear | 246 | 243 | 0 | 243 | 2 | 3 | 0 | 3 | 3 |
| 39 | Clear | 257 | 254 | 0 | 254 | 2 | 3 | 0 | 3 | 3 |
| 40 | Clear | 206 | 205 | 0 | 205 | 2 | 1 | 1 | 1 | 1 |
| All | 40 | 6584 | 6487 | 94 | 6581 |   |   | 14 | 97 | 191 |
| Occupied | 30 | 4906 | 4830 | 94 | 4924 |   |   | 10 | 76 | 170 |
| Clear | 10 | 1678 | 1657 | 0 | 1657 |   |   | 4 | 21 | 21 |
| Overall count accuracy, as the report states it |   |   |   |   | 0.9995 |   |   |   |   |   |
| Tagged pieces really read |   |   |   |   | 0.9853 |   |   |   |   |   |
| Portal reads that were not on the cart, staging occupied |   |   |   |   | 0.0191 |   |   |   |   |   |
| Carts that conform |   |   |   |   | 0.35 |   |   |   |   |   |
| The contract needs |   |   |   |   | 0.98 |   |   |   |   |   |
| Soil dock: tagged pieces pushed through |   |   |   |   | 1486 |   |   |   |   |   |
| Soil dock: read |   |   |   |   | 1061 |   |   |   |   |   |
| Soil dock: share read |   |   |   |   | 0.714 |   |   |   |   |   |
| Soil dock: best and worst cart |   |   |   |   | 88% and 49% |   |   |   |   |   |
| The 99.95% is misses and stray reads cancelling out. 97 pieces were missed and 94 read that were not there. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Test sizes**

| How big the acceptance tests are, and what passing proves |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each test is sized so that a system no better than the floor has at most a 1 in 20 chance of getting through. |   |   |   |   |   |   |
| Test | Sample | Most failures allowed | Floor being tested | Chance a system at the floor passes | True rate of a good system | Chance a good system passes |
| Carts conforming to the contract count | 300 | 1 | 0.98 | 0.0166 | 0.998 | 0.8782 |
| Pieces listed right, both ways | 20000 | 12 | 0.999 | 0.0389 | 0.9997 | 0.9912 |
| Short stacks flagged | 300 | 0 | 0.99 | 0.049 | 0.9999 | 0.9704 |
| Condemned pieces recorded at rag-out | 3150 | 2 | 0.998 | 0.0497 | 0.9998 | 0.9738 |
| Tags working after 100 cycles | 800 | 3 | 0.99 | 0.0417 | 0.998 | 0.9214 |
| Surgical tags working after 75 cycles | 300 | 0 | 0.99 | 0.049 | 0.9995 | 0.8607 |
| The cart test alone proves 98%, the contract line. The 99.7% cart figure in the requirements rests on the piece test beside it: 99.9% of pieces gives 99.8% of carts (Accuracy sheet). |   |   |   |   |   |   |
| Carts to count over 14 nights: sample divided by 14, against Harbor Oaks carts a night with a designated piece. |   |   |   |   |   |   |
| Carts to count a night | 21.4286 |   |   |   |   |   |
| Harbor Oaks carts a night with a designated piece | 83.2143 |   |   |   |   |   |

**Sheet: Tag life**

| How long tags must last, and what false charges cost |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| If more than 2% of the charges for a code are reversed in a quarter, the whole quarter is refunded (art. 5.4). A dead tag or an unrecorded rag-out looks exactly like a lost piece. |   |   |   |   |   |   |   |   |   |
| Code | Turns a year | Cycles in 3 years | Deliveries per piece condemned | Pieces lost a year | Dead tags a year at the required life | As a share of charges | Dead tags at the 2023 trial rate | Condemned pieces missed at required capture | Total false share |
| BB-70  Bath blanket 70x90 | 26.3443 | 79.0329 | 114.454 | 28650 | 136.2 | 0.0048 | 0.0101 | 0.0008 | 0.0056 |
| TB-66  Thermal blanket 66x90 | 20.1953 | 60.5858 | 106.471 | 20900 | 72.4 | 0.0035 | 0.0074 | 0.0007 | 0.0041 |
| SC-TP  Scrub top, ceil blue (all sizes) | 29.2146 | 87.6437 | 152.881 | 22300 | 90.2 | 0.004 | 0.0086 | 0.0005 | 0.0046 |
| SC-PT  Scrub pant, ceil blue (all sizes) | 28.7132 | 86.1396 | 147.049 | 23400 | 89.7 | 0.0038 | 0.0081 | 0.0005 | 0.0044 |
| WJ-LS  Warm-up jacket, long sleeve | 21.3662 | 64.0986 | 138.667 | 5150 | 20.8 | 0.004 | 0.0086 | 0.0006 | 0.0046 |
| LC-41  Lab coat, staff 41 in | 19.1093 | 57.3279 | 122.917 | 1480 | 11.8 | 0.008 | 0.0169 | 0.0013 | 0.0093 |
| IG-L2  Isolation gown, reusable, Level 2 | 32.3436 | 97.0307 | 148.09 | 21900 | 131.8 | 0.006 | 0.0128 | 0.0008 | 0.0068 |
| SG-L4  Surgical gown, reusable, Level 4 | 13.3876 | 40.1629 | 76.4341 | 1930 | 9.86 | 0.0051 | 0.0109 | 0.0013 | 0.0064 |
| SD-72  Surgical drape, reusable 72x108 | 12.0875 | 36.2626 | 76.383 | 610 | 7.18 | 0.0118 | 0.025 | 0.0031 | 0.0149 |
| Worst code |   | 97.0307 |   |   |   | 0.0118 | 0.025 | 0.0031 | 0.0149 |
| Limit |   |   |   |   |   |   |   |   | 0.02 |
| The code tables on this sheet show the nine recommended codes; they do not follow the switches on Goods. |   |   |   |   |   |   |   |   |   |
| What happens if rag-out is not recorded at all |   |   |   |   |   |   |   |   |   |
| Code | Condemned a year | Lost a year | False share of charges |   |   |   |   |   |   |
| BB-70 | 11900 | 28650 | 0.2935 |   |   |   |   |   |   |
| TB-66 | 6800 | 20900 | 0.2455 |   |   |   |   |   |   |
| SC-TP | 5900 | 22300 | 0.2092 |   |   |   |   |   |   |
| SC-PT | 6100 | 23400 | 0.2068 |   |   |   |   |   |   |
| WJ-LS | 1500 | 5150 | 0.2256 |   |   |   |   |   |   |
| LC-41 | 960 | 1480 | 0.3934 |   |   |   |   |   |   |
| IG-L2 | 8900 | 21900 | 0.289 |   |   |   |   |   |   |
| SG-L4 | 1290 | 1930 | 0.4006 |   |   |   |   |   |   |
| SD-72 | 940 | 610 | 0.6065 |   |   |   |   |   |   |
| All nine | 44290 | 126320 | 0.2596 |   |   |   |   |   |   |
| Condemned a week, nine codes | 851.731 |   |   |   |   |   |   |   |   |
| Dead-tag figures assume failures spread evenly over 100 cycles, as the 2023 trial found, and that a piece with a dead tag is never matched back to its number. Printed numbers on the tag bring them down. |   |   |   |   |   |   |   |   |   |
| Conditions the tags meet, by code (PC-07 rev 7) |   |   |   |   |   |   |   |   |   |
| Codes | Route | Wash | Extraction | Hottest step |   |   | Heat, C |   |   |
| TB-66, BB-70, IG-L2 | F2 | 165 F, pH 11.6 | 40 bar now, 56 bar from Nov 2026 | Dryer air 240 F, goods 200 F |   |   | 115.556 |   |   |
| SC-TP, SC-PT, WJ-LS, LC-41 | F3 | 165 F, pH 11.6 | 40 bar now, 56 bar from Nov 2026 | Steam tunnel 310 F, 3.5 min |   |   | 154.444 |   |   |
| SG-L4, SD-72 | F4 | 160 F, pH 10.5, no chlorine | 350 G spin | Prevacuum steam 270 F, 4 min, 30 psig, 3 pulses |   |   | 132.222 |   |   |
| All but SG-L4, SD-72 | Press |   |   | Heat seal press 400 F, 12 s, 45 psi |   |   | 204.444 |   |   |
| No code on the list goes through the ironers, so the 365 F ironer chest is not a tag requirement. |   |   |   |   |   |   |   |   |   |

**Sheet: Outages**

| Outages, April 2024 to March 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| From the IT outage log. |   |   |   |   |   |
| Start | End | What was down | Cause | Hours | Touches 19:00 to 06:30 |
| 2024-04-18 02:10 | 2024-04-18 03:05 | WAN | Carrier maintenance | 0.9167 | yes |
| 2024-05-16 19:20 | 2024-05-17 06:45 | WAN + utility power | Derecho, downtown and northwest grid down | 11.4167 | yes |
| 2024-07-08 04:15 | 2024-07-10 17:35 | WAN + utility power | Hurricane Beryl. Fiber cut on feeder road, carrier restored Wed afternoon | 61.3333 | yes |
| 2024-09-11 22:40 | 2024-09-12 00:15 | LinenTrac host | Vendor database failover | 1.5833 | yes |
| 2024-11-02 03:30 | 2024-11-02 04:20 | LAN | Core switch reboot | 0.8333 | yes |
| 2025-01-21 05:10 | 2025-01-21 15:55 | WAN | Ice storm, carrier node | 10.75 | yes |
| 2025-03-06 01:15 | 2025-03-06 02:35 | LinenTrac host | Vendor patch overran | 1.3333 | yes |
| 2025-05-29 23:05 | 2025-05-30 01:50 | WAN | Carrier | 2.75 | yes |
| 2025-08-14 02:00 | 2025-08-14 05:40 | LinenTrac host | Nightly posting job hung | 3.6667 | yes |
| 2025-10-09 13:00 | 2025-10-09 13:25 | LAN | Planned, AP firmware | 0.4167 | no |
| 2025-12-17 00:20 | 2025-12-17 04:10 | WAN | Contractor cut conduit at gate | 3.8333 | yes |
| 2026-02-24 02:00 | 2026-02-24 04:05 | LinenTrac host | Nightly posting job overran | 2.0833 | yes |
| Longest, hours |   |   |   | 61.3333 |   |
| How many in two years |   |   |   | 12 |   |
| How many touched pack-out or loading |   |   |   | 11 |   |
| Generator fuel at full load, hours (PC-07) |   |   |   | 96 |   |
| Required stand-alone running, hours |   |   |   | 96 |   |
| Margin over the longest outage |   |   |   | 0.5652 |   |

**Sheet: Dates**

| Dates that drive the program |   |   |
|---|---|---|
| Item | Value | Basis |
| Press order: lead time, days | 77 | Chief Engineer, 1 Apr: 11 weeks |
| Press order: install and prove, days | 10 | Chief Engineer: "a week and a half" |
| Latest day to release the press order for July 6 | 2026-04-10 | If later, every working day lost is the number of pieces below |
| Pieces lost for each working day late | 3430 |   |
| First press day if the order goes on April 21 | 2026-07-17 | Order released after the steering meeting |
| Working days lost in that case | 9 |   |
| Pieces that could then be tagged | 181790 | Against the fewest needed for 98%, below |
| Fewest pieces to tag for 98% | 200165 |   |
| First day a Harbor Oaks charge can arise | 2026-12-30 | A piece on the first October 1 manifest, 90 days on |
| Longest wait from day 90 to the monthly invoice, months | 1 | Invoiced monthly, art. 5.3 |
| Margin, months | 2 | Room for a hold before invoicing, and month ends |
| Keep every record this many months from delivery | 42 | 3 months clock + wait + margin + 36 months from invoice |
| LinenTrac keeps manifests now, months | 18 | LinenTrac facts |
| LinenTrac change request: longest lead time, days | 56 | 6 to 8 weeks |
| Latest day to place it for July 6 | 2026-05-11 |   |
| Recovery in FY27, if charges run at the FY26 loss rate \$ | 120875 | Deliveries from October 1 to late December reach day 90 by March 31, 2027 |

… (2 more sheets in the original file: Trace, Carts)

## Piece\_Tracking\_Requirements.docx

[Open the file](output/Piece_Tracking_Requirements.docx) · Word document, 221 KB

For Kathryn Gardner, steering meeting of Tuesday, April 21, 2026. Requested by Arjun Myers. Dated April 17, 2026.

##### What we are asking for

Approve a system that tags nine of our 23 product codes by October 1, reads every stack of those goods as it goes on a cart, and keeps the record we need to charge Harbor Oaks for what does not come back.

The nine codes carry 68.6% of Harbor Oaks’ baseline loss; the amendment needs at least 65%. There are 204,600 pieces to tag, at a cost of \$188,232 against the \$200,000 Winona has set aside. By her method the charges recover \$479,560 a year, and tags cost \$229,144 a year.

##### Where this differs from what you asked for

- **Not a chip in every piece.** That is 1.23 million pieces, \$1.13 million and 358 working days on the presses. It recovers 58 cents for each dollar of tags.

- **Not counted at the dock door.** The 2023 report’s 99.95% came from misses and stray reads cancelling out: the door missed 97 of 6,584 pieces and read 94 that were not on the cart. Only 14 of 40 carts would have met the Harbor Oaks tolerance. Goods are read one step earlier, at pack-out.

- **Not 99.5%.** At 99.5% we would pass Harbor Oaks’ monthly 50-cart count about one month in five, and a failed month costs that month’s charges, about \$40,000. The requirement is 99.9%, which passes 99 months in 100.

- **The clock starts October 1; the money does not.** A piece can be charged 90 days after delivery, so the first charge arises December 30 and the first real invoice goes out in January 2027. At last year’s loss rate, about \$121,000 becomes chargeable by March 31.

Katy is built in. Every volume is today’s busiest hour or night plus 22%, on the same lanes and shift.

##### What you have to decide

|       | **Decision**                                                                                      | **Recommendation and reason**                                                                                                           | **By**                                   |
|-------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| **1** | Accept the nine-code list in place of every piece                                                 | **Yes.** It meets the 65%, the money and the press time. Tagging everything misses the last two.                                        | April 21                                 |
| **2** | Buy in two lots: tags and the tagging benches first, reading equipment second                     | **Yes.** The mill fits our tag from July 1 and the presses start July 6. One award at the end of a full bid would be too late for both. | April 21; Lot 1 award June 5             |
| **3** | Send tagged surgical packs to Bayport’s ethylene oxide room, not its cobalt room                  | **Yes.** Radiation at their dose can wipe an ordinary tag. It costs a day, and about 15% more a pack.                                   | April 21; in force July 6                |
| **4** | If no tag is proven safe at 7 tesla, buy untagged bath blankets for the Medical Center’s MR suite | **Yes, in principle.** About 1,250 blankets, \$7,600, under a new code that is not on the list.                                         | April 21; used only if needed, by June 5 |

Two more decisions are not yours but stop everything if they slip. **Winona** has to allow bath blankets as an exception to her hurdle by May 15. **Adaeze** has to send the goods notice by June 1; we suggest May 22. Both are on the next page.

**One thing cannot wait for the 21st.** The heat seal presses take 11 weeks to arrive. For tagging to start July 6 their order had to go by April 10. If it waits for the meeting we start July 17 and cannot tag enough on the presses by October 1 (A5).

#### Part A. Goods list, decisions and what was settled (internal)

##### A1. The goods list for the Harbor Oaks notice

| **Code**       | **Goods**                   | **Pieces, March 2026** | **To tag**  | **Harbor Oaks loss, \$ a year** | **Share of baseline** | **Recovered, \$ a year** | **Recovery over tag cost** |
|----------------|-----------------------------|------------------------|-------------|---------------------------------|-----------------------|--------------------------|----------------------------|
| **SC-PT**      | Scrub pant, ceil blue       | 31,480                 | 22,840      | 147,935                         | 14.82%                | 103,554                  | 2.78                       |
| **SC-TP**      | Scrub top, ceil blue        | 31,150                 | 22,510      | 134,514                         | 13.48%                | 94,160                   | 2.62                       |
| **IG-L2**      | Isolation gown, Level 2     | 41,300                 | 41,300      | 101,835                         | 10.20%                | 71,284                   | 1.70                       |
| **TB-66**      | Thermal blanket 66x90       | 36,200                 | 36,200      | 100,362                         | 10.06%                | 70,253                   | 1.89                       |
| **BB-70**      | Bath blanket 70x90          | 52,300                 | 52,300      | 83,887                          | 8.41%                 | 58,721                   | 1.08                       |
| **SG-L4**      | Surgical gown, Level 4      | 7,420                  | 7,420       | 52,226                          | 5.23%                 | 36,558                   | 6.85                       |
| **WJ-LS**      | Warm-up jacket, long sleeve | 9,820                  | 9,820       | 44,609                          | 4.47%                 | 31,227                   | 3.36                       |
| **LC-41**      | Lab coat, staff 41 in       | 6,230                  | 6,230       | 10,256                          | 1.03%                 | 7,179                    | 1.69                       |
| **SD-72**      | Surgical drape 72x108       | 5,980                  | 5,980       | 9,461                           | 0.95%                 | 6,623                    | 1.99                       |
| **Nine codes** |                             | **221,880**            | **204,600** | **685,085**                     | **68.65%**            | **479,560**              | **2.09**                   |

Worked as Schedule B sets out: loss from the physical counts, Harbor Oaks’ share by clean deliveries, at replacement cost. The baseline for all 23 codes is \$997,977. Winona’s hurdle is 1.5. The 17,280 scrubs in the hospital’s cabinet program already have a tag that meets the contract definition, so they are not tagged again.

**Left off.** Privacy curtains pass the hurdle at 9.56 on paper, but hang about 180 days. At day 90 we would charge for curtains still on the rail, reverse the charges when they came back, pass the 2% reversal limit and refund the lot. At most half would come through the plant in time to be tagged. IV gowns recover 0.65 of their tag cost, and at 88,400 pieces fit neither the money nor the presses. Imaging gowns miss the hurdle at 1.44 and go into the MR bore. The other 11 codes recover between 0.06 and 1.01 of their tag cost.

##### A2. Decisions for Winona and Adaeze

| **Who**    | **Decision**                                                                                                                                                                 | **Recommendation and reason**                                                                                                                                                        | **By**                                    |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| **Winona** | Allow bath blankets (BB-70) below the 1.5 hurdle                                                                                                                             | **Yes.** Request in A3.                                                                                                                                                              | May 15                                    |
| **Winona** | Find money for tags outside the \$200,000: about \$120,800 for mill-fitted tags on new goods, July to March, and \$44,900 for Katy’s added pieces                            | **Yes.** The memo counts mill tags as an annual cost but names no budget line. Katy’s goods join the same pool, and an untagged piece on a Harbor Oaks cart still counts against us. | May 15; Katy before its goods are ordered |
| **Adaeze** | Designate the nine codes, and give the same list to the mill                                                                                                                 | **Send May 22.** No partial codes. Dropping any one of seven of the nine later (all but lab coats and drapes) takes us under 65% and stops every charge.                             | June 1 at the latest                      |
| **Adaeze** | Get the MR safety officer at Harbor Oaks to accept the tag in writing                                                                                                        | **Yes.** Bath blankets go into the magnet room with the patient, and we carry the cost of any harm (art. 3.2).                                                                       | June 5                                    |
| **Adaeze** | Agree two counting rules by letter: the manifest may show pieces with a dead or missing tag as a number only, and sealed sterile packs are counted by their list, not opened | **Yes.** The amendment is silent on both. We read the first as allowed (arts. 4.2, 4.4). These are working rules, not a reopened term.                                               | September 1                               |
| **Adaeze** | The one term worth reopening: a longer clock for curtains                                                                                                                    | **Ask in early 2027, after a clean quarter.** About 270 days would fit a 180-day change. Curtains could then join on 90 days’ notice and add about \$38,000 a year.                  | Not before January                        |

##### A3. Exception request to Winona Mills, for Arjun to send

We ask you to allow tagging of bath blankets, code BB-70, below the 1.5 hurdle in item 5 of your April 1 memo.

**Reason.** Curtains cannot be charged under a 90-day clock. Without them, the eight codes that pass your hurdle come to 60.24% of baseline, 4.76 points short, and Article 5 is suspended for every code. Bath blankets add 8.41 points. No other code or group of codes closes the gap inside \$200,000 and the press time. We tried every combination.

**Effect.** Bath blankets recover \$58,721 a year against \$54,449 in tags, a ratio of 1.08, so they pay for themselves. Fit-out rises from \$140,116 to \$188,232. The whole program stands at 2.09. Refused, the program recovers nothing; allowed, it recovers \$479,560.

##### A4. Where people wanted different things

| **Who wanted what**                                                                                                 | **Settled**                                                                                                 | **Why**                                                                                                                                                                                                                                    |
|---------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Kathryn: the door counts, nobody touches anything. Robert: loaders push two carts at once and will not slow down    | Pieces are read at pack-out. The door checks only that the cart is at the right truck and hospital (R5, V6) | Staging is full when trucks load, and all 94 stray reads in 2023 came with it full. At the lane a fault is fixed before the cart closes                                                                                                    |
| Robert: a soil dock count by hospital, at 99.5%                                                                     | No soil reader. He gets a monthly report by hospital of what went out, came back and is still out (D7)      | Wet, bagged soil read 71% in 2023; the worst cart read 49%. A missed read would look like a lost piece. The contract does not need it: any later plant record ends the clock, and Harbor Oaks gets no credit for returns we did not record |
| Adaeze: curtains first, and IV gowns because nurses complain                                                        | Neither, for now                                                                                            | See A1. IV gowns are our largest purchase, not our largest loss                                                                                                                                                                            |
| Beverly: about 3 seconds a stack, no added people, no opened stacks. Harbor Oaks: every piece counts, tagged or not | 3 seconds a stack. A stack short of a tag is flagged and counted as it stands, not opened (A3, V1)          | With 98% of pieces tagged, nearly one ten-piece stack in five holds an untagged piece. Stopping for each would stop the lane                                                                                                               |
| Beverly: 25 carts an hour                                                                                           | 86 an hour (V2)                                                                                             | 25 is the average over the night. The busiest hour in the manifests is 70, before Katy                                                                                                                                                     |
| Crystal: Bayport’s cobalt room, and a tag that counts processings                                                   | Ethylene oxide, and the count is kept in our records (T6, D6)                                               | Bayport has run 28 to 41 kGy. A bidder may offer a tag proven at that dose. The room is new to us: Crystal and Bayport must qualify our packs in it before July 6                                                                          |
| Brian: the rail never stops. Everyone else: readers beside it                                                       | Zero rail stops, tested before the lanes go live (E1)                                                       | The rail shares the readers’ band, and stopped twice in 2023 with a reader at full power by the lanes                                                                                                                                      |
| Kathryn: the 2023 report said the tags were fine                                                                    | Tags are tested again, harder (T1 to T6)                                                                    | 2023 ran at 40 bar, with no steam tunnel or sterilizer; the new press runs at 56. At its failure rate, drapes alone would see 2.5% false charges, over the 2% limit                                                                        |
| Tunde: LinenTrac stays hosted. He would also like the plant to run on its own                                       | Both (S1 to S4)                                                                                             | 12 outages in two years, the longest 61 hours. LinenTrac is also locked from 02:00, when a quarter of carts close                                                                                                                          |

##### A5. What could still stop October 1

- **The press order.** At 11 weeks’ lead and about 10 days to prove out, it had to be released by April 10 for a July 6 start. We could not see whether it was. Released April 21, the first press day is July 17 and we tag 181,790 pieces. 98% of every code needs 200,165. Only tagged goods from the mill would be left to close the gap.

- **Thin tagging time.** If every piece is tagged, the presses have 2.3 working days to spare in 62.

- **The cabinet scrubs.** 17,280 were in use in February. Some will be lost by October. We need the program’s list by May 15; if more than 8,060 are gone, the presses cannot tag every piece.

- **LinenTrac.** Its piece number holds 12 characters and the tags need 24. Tunde should place the change request by May 11 (8 weeks).

- **The condemned count** is worked out from bin weights. The list stays over 65% unless the true count is about a fifth lower than recorded across all codes.

- **Slow returns.** Nobody knows how many pieces come back after day 90. The system can hold a charge for up to 60 more days (D3). Set the hold in December from three months of our own reads.

- **Supplier lead times** for tags and readers are not known. The dates in B5 are ours and the bids must confirm them.

##### A6. Who does what next

| **By**                   | **Who** | **What**                                                                                                                                  |
|--------------------------|---------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **Now**                  | Brian   | Confirm the press order is out, and the delivery week                                                                                     |
| **April 21**             | Kathryn | Decide the four items on page 1                                                                                                           |
| **April 22**             | Arjun   | Send Winona the request in A3                                                                                                             |
| **May 1**                | Arjun   | Issue Part B to bidders, both lots                                                                                                        |
| **May 11**               | Tunde   | Place the LinenTrac change: piece number to at least 24 characters, history to 42 months                                                  |
| **May 15**               | Adaeze  | Get the cabinet program’s list of numbers, codes and sizes                                                                                |
| **May 22**               | Adaeze  | Send the notice to Harbor Oaks and the same nine codes to the mill                                                                        |
| **June 30**              | Crystal | Qualify our packs in Bayport’s ethylene oxide room. Rule on gowns whose hem grid cannot be read: we suggest they are retired, not guessed |
| **July 10, then weekly** | Beverly | Report tagged share by code. Any code behind its share of the 62 days moves to the front of the presses                                   |

##### A7. What we assumed

- Katy adds 22% to every lane and every hour alike, and uses the same product codes.

- The two weeks of manifests in March are typical. Their daily average, 80,516 pieces, matches the FY26 average of 81,148. They may not hold the busiest night of the year.

- Cart Manifests count toward the 90 days only from October 1, the Effective Date.

- FY26 losses repeat. They should fall once pieces are billed, as Winona’s memo says, and recovery would fall with them.

- The untagged MR blankets would be a new code with its own pieces, so no listed code is split (art. 2.2). Adaeze should confirm that reading.

#### Part B. Requirements for bidders

##### B1. What this is for

Brays Crossing owns, washes and rents linen and surgical textiles to hospitals from one plant at 8840 Holmes Road, Houston. From October 1, 2026 one customer, Harbor Oaks, pays for listed pieces that do not come back within 90 days. The system must show, piece by piece, what went out on each cart and what has been seen since. It must keep doing so with 22% more volume from January 11, 2027, with nothing replaced.

We state what the system must do. How is yours to propose. Answer every number below: met or not met, with your evidence. All are mandatory unless marked optional. Lot 1 is tags and the tagging benches (G1 to G6, R1, T1 to T9, D1). Lot 2 is everything else.

**Table 1. Listed goods**

| **Code**  | **Goods**                   | **Material**                     | **Finish**           | **Stack** | **Pieces, Mar. 2026** | **Already tagged** |
|-----------|-----------------------------|----------------------------------|----------------------|-----------|-----------------------|--------------------|
| **SC-PT** | Scrub pant, ceil blue       | 55/45 cotton/poly, drawstring    | Steam tunnel, fold   | 10        | 31,480                | 8,640              |
| **SC-TP** | Scrub top, ceil blue        | 55/45 cotton/poly                | Steam tunnel, fold   | 10        | 31,150                | 8,640              |
| **IG-L2** | Isolation gown, Level 2     | Polyester, carbon grid fiber     | Dry, fold            | 10        | 41,300                | 0                  |
| **TB-66** | Thermal blanket 66x90       | Cotton waffle, 2.4 lb, banded    | Dry, fold            | 10        | 36,200                | 0                  |
| **BB-70** | Bath blanket 70x90          | Cotton leno, 1.5 lb, banded      | Dry, fold            | 10        | 52,300                | 0                  |
| **SG-L4** | Surgical gown, Level 4      | PB70 Level 4, 75 processings max | Dry, wrap, sterilize | 1         | 7,420                 | 0                  |
| **WJ-LS** | Warm-up jacket, long sleeve | Apparel                          | Steam tunnel, fold   | 10        | 9,820                 | 0                  |
| **LC-41** | Lab coat, staff 41 in       | Apparel                          | Steam tunnel, fold   | 5         | 6,230                 | 0                  |
| **SD-72** | Surgical drape 72x108       | 75 processings max               | Dry, wrap, sterilize | 1         | 5,980                 | 0                  |
| **Total** |                             |                                  |                      |           | **221,880**           | **17,280**         |

##### B2. Where pieces are read, and why there

(picture: Plant floor plan A-101 with read points R2 to R6 marked and the soil side crossed out)

*Figure 1. Read points on floor plan A-101 Rev F. Green: pieces are read. Blue: carts are checked. Amber: monthly stock sweep. Red: no equipment. The R1 tagging benches are on the clean side, location to be confirmed with the plant.*

| **Place**                    | **Why there**                                                                                                                                                                                           | **Why not somewhere else**                                                                                                                                                                        |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pack-out (R2)**            | The last place goods are dry, stacked, counted and in one person’s hands. The packer can fix a fault before the cart closes, and this read is also the proof that a piece came back from its last trip. | At the dock doors, staging lanes are about three feet apart and full by 03:00. In 2023 a door reader missed 1.5% of tagged pieces, and with staging full 1.9% of its reads were from other carts. |
| **Surgical pack room (R3)**  | Each gown and drape is already handled singly at the light table. It is the last chance before the pack is sealed.                                                                                      | A sterile pack is never opened in the plant.                                                                                                                                                      |
| **Mending and rag-out (R4)** | About 850 listed pieces a week are condemned here. Unrecorded, about one charge in four would be for a piece we scrapped ourselves.                                                                     | Today bins are weighed, and nobody notes which piece.                                                                                                                                             |
| **Stock sweep (R6)**         | Finds pieces back in the plant but not yet packed out, before anyone is charged for them.                                                                                                               | A fixed reader on racks beside the lanes would add stray reads at the lanes.                                                                                                                      |
| **Soil side: none (R7)**     | Not needed: any later record at the plant shows the piece came back.                                                                                                                                    | Bagged wet soil read 71% in 2023, 49% at worst. The area is foamed and hosed every night.                                                                                                         |

##### B3. Requirements

Sources: “Am. 3” is Amendment 3 to the Harbor Oaks agreement, March 20, 2026. “PC-07” is Plant Process Conditions rev 7. “A-101” is the floor plan. “Trial report” is AA-23-118 of October 2023. “Cart manifests” are the 3,187 for March 2 to 15, 2026. Interviews are March 23 to 27, 2026. “With Katy” means plus 22%. “Our judgment” means no document sets the figure; “our calculation” is available on request. B4 says when each check is done.

**Goods and numbers**

| **No.** | **Requirement**                                                                                                                                                                  | **Figure**                                                                  | **Source**                                           | **How we check**                                                                                                     |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| **G1**  | Track every piece of the nine codes in Table 1, whichever customer it goes to. Pieces are pooled: one that comes back from Harbor Oaks may go out next to anyone.                | 9 codes. 221,880 pieces now, 270,694 with Katy                              | Am. 3 art. 5.2; roll-forward                         | Live register by code against the pool count                                                                         |
| **G2**  | By October 1 each code is tagged and registered. Progress is reported by code every week from July 6.                                                                            | At least 98% of the March 2026 count of each code                           | Am. 3 art. 3.1                                       | Register count by code divided by the March count in Table 1                                                         |
| **G3**  | Read and register the scrubs already tagged by Harbor Oaks’ cabinet program. Use that tag. Do not write to it, lock it, cover it or add a second one.                            | 17,280 garments. EPC Gen2 (ISO/IEC 18000-63), 860 to 960 MHz, 96-bit number | Facility profiles; Am. 3 art. 1.4                    | Load the program’s list. Read 200 garments: all 200 show the right code and size, and the cabinets still accept them |
| **G4**  | One number belongs to one piece for good, across our tags, the mill’s and the cabinet program’s. Mill-fitted tags are registered from the mill’s file before the goods are used. | 0 duplicates                                                                | Am. 3 art. 1.4                                       | Offer 50 duplicate numbers: all 50 refused                                                                           |
| **G5**  | The number carries nothing about a patient or employee. It is also printed on the tag, so a piece with a dead tag can be matched to its record.                                  | 100% of new tags, legible after 100 cycles                                  | Am. 3 art. 3.3; our calculation                      | Read by eye on the T1 test tags                                                                                      |
| **G6**  | Our own staff can add a code. The register is sized for the whole pool, so later contracts need no replacement.                                                                  | 1 working day a code; 1,519,889 pieces                                      | Am. 3 art. 2.4; COO interview; our judgment on 1 day | Add a test code. Load 1.52 million test records and repeat V1 and V3                                                 |

**Read points**

| **No.** | **Requirement**                                                                                                                                                          | **Figure**                                                       | **Source**                                   | **How we check**                                                        |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|----------------------------------------------|-------------------------------------------------------------------------|
| **R1**  | Tagging benches (two presses, and Mending for surgical goods): test and register each piece as its tag goes on. Enter the opening processing count for gowns and drapes. | 245 pieces an hour a press; 100% registered. In use July 6       | Plant Manager email, Apr 2                   | One 7-hour shift: 1,715 pieces a press; 200 re-read, 0 unregistered     |
| **R2**  | Pack-out lanes L1 to L4: read every stack of a listed code as it goes on the cart, for every customer, before the cart closes.                                           | 4 lanes, 100% of carts                                           | Am. 3 arts. 4.1, 5.2; drawing A-101          | Covered by A1 and A2, with lanes sampled as in B4                       |
| **R3**  | Surgical pack room: read each gown and drape at the light table, tie it to its pack before wrapping, then ship the pack by its outside label.                            | 100% of pieces recorded before wrapping; 0 sterile packs opened  | Pack Room interview; PC-07 s. 5              | 60 packs: recorded list against a second person’s count before wrapping |
| **R4**  | Mending and rag-out: record each repair, and retire each condemned piece by number with a reason.                                                                        | About 850 condemned pieces a week, nine codes                    | Am. 3 art. 1.5; roll-forward                 | See A5                                                                  |
| **R5**  | Dock doors D1 to D6: check the cart, not the pieces. Warn if it is at the wrong door or is not for the hospital being loaded.                                            | 6 doors                                                          | Transportation interview; trial report s. 3  | See A7 and V6                                                           |
| **R6**  | Stock sweep with a portable reader, before each monthly charge run: racks, overflow racks to 12 ft, sterile store, Mending.                                              | One person, one 7-hour shift, at least 98% of working tags found | Am. 3 art. 5.4; our judgment                 | 500 known pieces spread over the racks: at least 490 found              |
| **R7**  | Put nothing at the soil dock, on the soil side or in a hospital, and do not rely on reads there.                                                                         | 0 devices                                                        | Am. 3 arts. 5.2, 6.1, 6.2; trial report s. 5 | Bidder’s layout drawing                                                 |

**Accuracy**

| **No.** | **Requirement**                                                                                                                               | **Figure**                                                                            | **Source**                                             | **How we check**                                                                        |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------|
| **A1**  | The total on the Cart Manifest matches the cart. The total includes pieces with no working tag.                                               | Within 1 piece or 1% (rounded down), whichever is greater, on at least 99.7% of carts | Am. 3 arts. 4.2 to 4.4; our calculation                | 300 Harbor Oaks carts hand-counted: at most 1 outside                                   |
| **A2**  | The numbers on the manifest are the pieces on the cart. A missed piece and a piece wrongly listed are two errors; they never cancel.          | At least 99.9% right                                                                  | Am. 3 art. 5.3; trial report s. 3                      | At least 20,000 pieces on those carts and 50 from Lane 2, tag by tag: at most 12 errors |
| **A3**  | A full stack that holds a piece with no working tag is flagged to the packer. If it ships, the manifest counts that piece as “no identifier”. | At least 99% of such stacks                                                           | Am. 3 art. 4.4; Plant Manager interview                | 300 stacks with one untagged piece put in: 0 missed                                     |
| **A4**  | Nothing is listed from the next lane, the racks or a passing cart.                                                                            | 0 pieces. Lanes are 4 ft apart; racks are about 4 ft behind                           | A-101; trial report ss. 3, 6                           | An empty cart stands 30 minutes in each lane at peak: 0 pieces listed                   |
| **A5**  | Every condemned piece is recorded before it goes in the rag bin.                                                                              | At least 99.8%                                                                        | Am. 3 art. 5.4; our calculation                        | 3,150 pieces through rag-out, bins re-read: at most 2 missed                            |
| **A6**  | Each trip through the plant adds one, and only one, to the processing count of a gown or drape.                                               | 0 errors                                                                              | Product master (maker’s limit 75); Pack Room interview | 100 pieces, 3 trips each, read twice a trip: all 300 counts right                       |
| **A7**  | A cart at the wrong door, or for the wrong hospital, is caught before it is on the truck.                                                     | 100% of wrong carts; at most 1 false alarm in 200                                     | Transportation interview (one wrong cart a week)       | 50 wrong carts mixed into 250: all 50 caught, at most 1 false alarm                     |

**Speed and volume**

| **No.** | **Requirement**                                                                                                                                    | **Figure**                                                                             | **Source**                                                         | **How we check**                                                    |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------------------------------------------------------|
| **V1**  | Reading a stack, and telling the packer it is good, is quick. No stack is opened, nothing is scanned piece by piece, nobody is added.              | 3.0 seconds or less on at least 99% of stacks                                          | Plant Manager interview                                            | Time 100 stacks on each lane at peak                                |
| **V2**  | Carts closed in the busiest 60 minutes, with Katy.                                                                                                 | 86 in the plant; 35 on one lane                                                        | Cart manifests (70 and 28 now), plus 22%                           | One-hour drill at this rate, all four lanes at once                 |
| **V3**  | Listed pieces and stacks read in the busiest 60 minutes, with Katy.                                                                                | Plant 7,832 pieces, 901 stacks. Lane 3 alone 4,089 pieces, 435 stacks                  | Cart manifests (6,419 and 3,351 pieces now), plus 22%              | Same drill                                                          |

… (the rest is in the original file)
