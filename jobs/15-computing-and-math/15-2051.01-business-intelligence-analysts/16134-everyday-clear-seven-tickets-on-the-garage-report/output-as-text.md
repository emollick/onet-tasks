# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI\_Support\_Log\_2026-01-20.xlsx

[Open the file](output/BI_Support_Log_2026-01-20.xlsx) · Excel workbook, 14 KB

**Sheet: Open**

| Ticket | Opened | Requester | Title | Report | Priority | Subject | Description | Status | Assigned to | Cause | Fix | Reply to requester | Closed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BI-1186 | 2026-01-06 09:12 | Charles Kaplan | Chief Financial Officer | Weekly Garage Flash | High | Week ending 1/4 looks like half a week | The Flash for week ending 1/4/2026 shows company revenue of \$398,331, down 51% on the prior week and down 54% on the same week last year. The holiday week was soft but not that soft. I have taken the page out of the lender package until somebody explains it.<br>1/13 CK: The new one, week ending … | Closed | Otis Herrera | Week key combined the calendar year with the ISO week number. Dec 29 to 31, 2025 fall in week 1 of 2026 but were keyed 2025-01, so they dropped out of week ending 1/4/2026 and were added to week ending 1/5/2025. That also pushed up the prior-year figure and made week ending 1/11 look like an 87% … | Weeks are now keyed by their week-ending Sunday, on PARCS\_Data, Control and Trend. Week ending 1/4/2026 is \$821,257.45 and week ending 1/5/2025 is \$757,079.39. Both agree to the GL. | You were right. The page for week ending 1/4 was missing Monday to Wednesday, December 29 to 31, at nearly every garage. The report had filed those three days under January 2025. That also inflated the prior-year figure, and it is why the next week looked like an 87% jump.<br>The correct figures, … | 2026-01-20 17:00 |
| BI-1188 | 2026-01-06 10:40 | Nicole Austin | Regional Manager, Downtown | Weekly Garage Flash | High | Fulton &amp; Cliff and Water St showing zero | G110 and G112 are zeros across the board on the Flash: tickets, revenue, occupancy. Started with week ending 12/21. I was in both garages yesterday and they are busy. Both got the new LaneLogic equipment on 12/15 and the LaneLogic portal has all their transactions, so it isn't the lanes. | Closed | Otis Herrera | The LaneLogic file pads the garage code with three trailing spaces ("G110   "). The Flash looks for an exact match on "G110", so it skipped every G110 and G112 row from 12/15 on. The rows themselves were loaded and complete. | Added a Garage Key column (L) on PARCS\_Data that trims the code, and pointed the Flash at it. The loaded rows were not changed. G110 and G112 agree to the GL for every week since the switch. | Both garages are back on the Flash, for every week since the switch. You were right that it wasn't the lanes. LaneLogic writes the garage code with extra spaces after it, and our report didn't recognize it. We had all the data the whole time.<br>Net revenue and tickets:<br>W/E 12/21: Fulton &amp; … | 2026-01-20 17:00 |
| BI-1189 | 2026-01-07 14:05 | Gerald Petrov | Regional Manager, Brooklyn &amp; Queens | Weekly Garage Flash | Medium | Jackson Ave not on the Flash | We opened G124 Jackson Ave on December 1 and it still isn't on the Flash. My region subtotal is short by whatever it's doing. Please add it with the rest of Brooklyn &amp; Queens. There's no prior year for it obviously. | Closed | Otis Herrera | G124 was added to Garage\_List and Capacity in December (BI-1174), but it never got a row on the Flash, and the location lookup stopped one row above it. Its LaneLogic codes also carry the trailing spaces described in BI-1188. | Added a G124 row under Austin St and included it in the Brooklyn &amp; Queens subtotal and the company total. Extended the lookup range. G124 agrees to the GL for all seven weeks. | Jackson Ave is on the Flash now, under Austin St, and it counts in your subtotal. We set it up in the background lists in December but missed adding the row to the page. Sorry about that.<br>Week ending 1/18: \$15,841 net revenue, 624 tickets, 58% peak occupancy. Brooklyn &amp; Queens is \$114,670. … | 2026-01-20 17:00 |
| BI-1191 | 2026-01-13 08:55 | Beverly Evans | VP Operations | Weekly Garage Flash | Medium | Occupancy over 100% at Greenwich &amp; Vestry | G109 shows 119% peak occupancy for week ending 1/11 and it has been over 100% since before Thanksgiving. We put stackers in there in November and I sent the new licensed capacity over at the time. Can you see why it isn't being used? If any other garage has the same problem I'd like to know which, … | Closed | Otis Herrera | Spaces was looked up with a match that stops at the first row for a garage on the Capacity tab, so it always used the 2023 figure. The G109 increase (186 from 11/17/2025) and the G117 reduction (168 from 9/8/2025) were on the tab but never used. | Spaces now takes the latest Capacity row in effect on the week-ending date. Earlier weeks keep their old capacity, and the G104 change dated 2/2/2026 will not apply until week ending 2/8. | Greenwich &amp; Vestry now uses 186 spaces from 11/17. Peak occupancy is 80% for week ending 1/11, not 119%, and 79% for week ending 1/18. Since the stackers went in it has run between 79% and 90%. Your new capacity was on file. The report was still reading the old figure of 124.<br>One other … | 2026-01-20 17:00 |
| BI-1192 | 2026-01-13 09:30 | Jason Palmer | Garage Manager, G106 W 56th St | Weekly Garage Flash | Medium | My revenue is short on the Flash | PARCS weekly summary for my garage for 1/5 to 1/11 says \$40,879.00 transient. The Flash has me at \$34,533 transient for the same week. That is \$6,346 missing. My ticket count matches. PDF attached. Please fix, my bonus is off this report. | Closed | Otis Herrera | Not a report fault. The PARCS summary shows receipts at posted rates, which include the 18.375% parking tax. The Flash shows revenue net of that tax, as it does for every garage. \$40,879.00 less \$6,345.52 tax is \$34,533.48, which agrees to the GL. | None in the report for this ticket. PARCS\_Data matches the PDF on receipts and tickets for all seven days. | Nothing is missing. The two reports measure different things, and the \$6,346 is parking tax.<br>Your PARCS summary shows what customers paid at posted rates, and those rates include the 18.375% New York City parking tax (it says so at the bottom of the page). The Flash takes the tax out for every … | 2026-01-20 17:00 |
| BI-1194 | 2026-01-14 11:20 | Astrid James | Revenue Accounting Manager | Weekly Garage Flash | High | Flash total doesn't agree to the GL since early December | Company total on the Flash is under the GL every week since week ending 12/7. Tied to the penny before that. GL less Flash:<br>W/E 12/7: \$11,050<br>W/E 12/14: \$12,190<br>W/E 12/21: \$117,023<br>W/E 12/28: \$91,843<br>W/E 1/4: \$422,927<br>W/E 1/11: \$107,683<br>The Trend tab did agree to me for all … | Closed | Otis Herrera | Three faults added together. G124 had no row on the Flash (from W/E 12/7). G110 and G112 were skipped because of trailing spaces in their codes (from W/E 12/21). Dec 29 to 31 was keyed to January 2025 for the other 21 garages (W/E 1/4). Trend adds up by week without looking at the garage, so it did … | See BI-1186, BI-1188 and BI-1189. v3.5 agrees to the GL file run 1/20 for all 19 weeks in it, by garage, for 4010 and 4020 separately. Control now checks the Flash total against every row loaded for the week. | The Flash now agrees to the GL to the penny. This is what made up each week's difference (GL less Flash):<br>W/E 12/7: Jackson Ave \$11,050.38<br>W/E 12/14: Jackson Ave \$12,190.13<br>W/E 12/21: Jackson Ave \$13,384.25 + Fulton &amp; Cliff \$48,617.97 + Water St \$55,021.07 = \$117,023.29<br>W/E 12/28: … | 2026-01-20 17:00 |
| BI-1195 | 2026-01-14 15:48 | Beverly Evans | VP Operations | Weekly Garage Flash | Low | Chart at the bottom stops at Christmas | The 13 week chart under the Flash ends at 12/28 no matter which week I pick. Should run up to the week on the page. I think Jacob used to update it by hand, it would be better if nobody had to. | Closed | Otis Herrera | The 13 dates on Trend were typed in and last updated on 12/30, through 12/28. The chart only reads those rows. | Trend dates now count back from the week picked on the Flash, and the chart follows. Nothing to update by hand. | The chart now ends on whichever week you pick and shows the 13 weeks up to it. For week ending 1/18 it runs from 10/26 to 1/18. You were right that it was being updated by hand. Nobody has to do that anymore.<br>If you go back before week ending 3/30/2025 you'll see fewer than 13 bars, because our … | 2026-01-20 17:00 |

**Sheet: Closed**

| Ticket | Opened | Requester | Title | Report | Priority | Subject | Description | Status | Assigned to | Cause | Fix | Reply to requester | Closed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BI-1158 | 2025-11-03 09:20 | Nicole Austin | Regional Manager, Downtown | Cashier Over/Short | Low | Can't open Over/Short dashboard | Getting 'no permission' since I got the new laptop. | Closed | Jacob Lane | Device not enrolled when the share permissions were copied over. | Re-added to the BI\_Regional group. | You should be able to open it now. Sign out and back in first. If it still refuses, send me a screenshot. | 2025-11-03 11:00 |
| BI-1161 | 2025-11-10 13:15 | Astrid James | Revenue Accounting Manager | Monthly Parker Aging | Medium | 90+ bucket includes cancelled accounts | About 40 cancelled parkers are sitting in 90+. They were written off in September. | Closed | Jacob Lane | Aging query filtered on account status 'C' only. Write-offs are status 'W'. | Filter now leaves out both C and W. Reran October. | The 90+ bucket no longer counts written-off accounts. October was 43 accounts too high and I've re-sent it. Earlier months weren't affected because nothing was written off before September. | 2025-11-12 10:30 |
| BI-1166 | 2025-11-17 10:05 | Beverly Evans | VP Operations | Weekly Garage Flash | Medium | New capacity for G109 | Stackers at Greenwich &amp; Vestry are live as of today. Licensed capacity goes from 124 to 186. | Closed | Jacob Lane | Data change, not a fault. | Moved capacities to their own tab so changes keep their history. Added G109 row effective 11/17, and G117 row effective 9/8. | G109 is in the capacity table at 186 from 11/17. I also put in the G117 reduction from September. | 2025-11-18 16:10 |
| BI-1170 | 2025-11-24 08:45 | Jason Palmer | Garage Manager, G106 W 56th St | Labor Hours by Garage | Low | Hours for last Sunday missing | Sunday 11/23 is blank for my garage. | Closed | Jacob Lane | Timeclock file for 11/23 arrived after the Monday 6 am load. | Reloaded 11/23. | Sunday is there now, 41.5 hours. The timeclock file came in late that day, nothing wrong on your end. | 2025-11-24 14:20 |
| BI-1174 | 2025-12-02 09:50 | Gerald Petrov | Regional Manager, Brooklyn &amp; Queens | Weekly Garage Flash | Medium | Set up Jackson Ave | G124 Jackson Ave opened yesterday, 180 spaces. Please set it up in the reports. | Closed | Jacob Lane | New location. | Added G124 to Garage\_List and Capacity, and to the Over/Short and Labor lists. | Jackson Ave is set up. First full week of data will be week ending 12/7. | 2025-12-03 09:15 |
| BI-1177 | 2025-12-09 15:30 | Charles Kaplan | Chief Financial Officer | Monthly P&amp;L by Garage | Medium | Insurance doubled at G118 | W 66th St shows two months of insurance in November. | Closed | Jacob Lane | Not a report fault. November and December premiums were both posted on 11/28. | None in the report. Passed to Accounting to reclass December. | The report matches the ledger. Both the November and December premiums were posted in November, so it will correct itself once Accounting moves the December one. | 2025-12-10 09:40 |
| BI-1180 | 2025-12-16 10:10 | Nicole Austin | Regional Manager, Downtown | Weekly Garage Flash | Medium | Will the LaneLogic switch affect my numbers | G110 and G112 went live on LaneLogic yesterday. Anything I need to do for reports? | Closed | Jacob Lane | Question. | None. LaneLogic sends the same columns as ParkTrak. | Nothing to do on your side. We get a weekly file from LaneLogic with the same columns and it goes in with everyone else's. | 2025-12-16 11:45 |
| BI-1183 | 2025-12-29 09:05 | Astrid James | Revenue Accounting Manager | Monthly Parker Aging | Low | Print cuts off last column | Balance column goes to a second page. | Closed | Jacob Lane | Print area widened when the email column was added. | Set to one page wide. | It prints on one page across now. | 2025-12-29 10:15 |

## Weekly\_Garage\_Flash\_v3.5.xlsx

[Open the file](output/Weekly_Garage_Flash_v3.5.xlsx) · Excel workbook, 742 KB

**Sheet: Flash**

| Weekly Garage Flash |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corlears Parking Corporation. All revenue is net of parking tax. Weeks run Monday to Sunday. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending |   | 2026-01-18 |   |   |   |   |   |   |   |   |   |   |   |
| Total net revenue |   |   | vs prior week |   | vs prior year |   | Transient tickets |   | Net \$ per ticket |   | Peak occupancy |   |   |
| 855356 |   |   | 0.0013 |   | 0.0898 |   | 18147 |   | 34.3035 |   | 0.7159 |   |   |
| Garage | Location | Spaces | Transient tickets | Transient net \$ | Monthly net \$ | Total net \$ | Prior week \$ | vs prior week | Prior year \$ | vs prior year | Net \$ per ticket | Avg peak cars | Peak occupancy |
| Midtown |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G101 | W 44th St | 210 | 1053 | 43387.5 | 8740.9 | 52128.4 | 53256.2 | -0.0212 | 49693 | 0.049 | 41.2037 | 157 | 0.7476 |
| G102 | E 39th St | 165 | 670 | 25064.4 | 9709.21 | 34773.6 | 34213.6 | 0.0164 | 32542.7 | 0.0686 | 37.4096 | 106.714 | 0.6468 |
| G103 | W 51st St | 280 | 1375 | 58288.5 | 10785.4 | 69073.9 | 69266.5 | -0.0028 | 68191 | 0.0129 | 42.3916 | 216.286 | 0.7724 |
| G104 | E 53rd St | 240 | 891 | 37151.4 | 16144.9 | 53296.3 | 53945.1 | -0.012 | 50174.1 | 0.0622 | 41.6963 | 152.429 | 0.6351 |
| G105 | W 33rd St | 190 | 1061 | 39764.3 | 5594.19 | 45358.5 | 44724.9 | 0.0142 | 43094.2 | 0.0525 | 37.4781 | 144.714 | 0.7617 |
| G106 | W 56th St | 175 | 878 | 35430.6 | 8761.06 | 44191.7 | 43294.5 | 0.0207 | 42503.3 | 0.0397 | 40.3538 | 131.857 | 0.7535 |
| G107 | E 47th St | 150 | 593 | 24066.7 | 9579.99 | 33646.7 | 32458.1 | 0.0366 | 29856.7 | 0.1269 | 40.5847 | 96 | 0.64 |
| G108 | W 38th St | 130 | 577 | 20947 | 4770.43 | 25717.4 | 25481.7 | 0.0092 | 24467.1 | 0.0511 | 36.3033 | 83.4286 | 0.6418 |
| Subtotal | Midtown | 1540 | 7098 | 284101 | 74086 | 358187 | 356641 | 0.0043 | 340522 | 0.0519 | 40.0254 | 1088.43 | 0.7068 |
| Downtown |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G109 | Greenwich &amp; Vestry | 186 | 682 | 24320.2 | 11946.9 | 36267.1 | 36462.2 | -0.0054 | 26066.2 | 0.3913 | 35.6601 | 146.857 | 0.7896 |
| G110 | Fulton &amp; Cliff | 220 | 882 | 30607.8 | 11423 | 42030.8 | 43248.2 | -0.0281 | 40186.3 | 0.0459 | 34.7027 | 144.143 | 0.6552 |
| G111 | Mercer St | 115 | 626 | 26122.1 | 6004.25 | 32126.3 | 32229.4 | -0.0032 | 28931.4 | 0.1104 | 41.7285 | 89 | 0.7739 |
| G112 | Water St | 260 | 967 | 33672.6 | 15232.3 | 48904.9 | 49204 | -0.0061 | 46171.6 | 0.0592 | 34.8218 | 169.571 | 0.6522 |
| G113 | E 12th St | 140 | 579 | 19811.6 | 10799.6 | 30611.2 | 30537.7 | 0.0024 | 29441.1 | 0.0397 | 34.217 | 110 | 0.7857 |
| G114 | Laight St | 105 | 418 | 15831.9 | 8885.52 | 24717.4 | 24489.3 | 0.0093 | 23276.3 | 0.0619 | 37.8753 | 82.1429 | 0.7823 |
| Subtotal | Downtown | 1026 | 4154 | 150366 | 64291.6 | 214658 | 216171 | -0.007 | 194073 | 0.1061 | 36.1979 | 741.714 | 0.7229 |
| Uptown |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G115 | E 72nd St | 155 | 549 | 17953.1 | 13866.9 | 31820 | 32687.6 | -0.0265 | 30033.8 | 0.0595 | 32.7015 | 122 | 0.7871 |
| G116 | W 83rd St | 135 | 492 | 15702.6 | 12288.2 | 27990.9 | 27824.4 | 0.006 | 25934.1 | 0.0793 | 31.916 | 104.714 | 0.7757 |
| G117 | E 96th St | 168 | 626 | 19160.3 | 12918.7 | 32079 | 30576.2 | 0.0492 | 31561.8 | 0.0164 | 30.6075 | 133.857 | 0.7968 |
| G118 | W 66th St | 245 | 1141 | 44371.7 | 13856.7 | 58228.4 | 59083.5 | -0.0145 | 53464.8 | 0.0891 | 38.8884 | 184.571 | 0.7534 |
| G119 | Lenox Ave | 120 | 464 | 11450 | 6273.26 | 17723.3 | 17279 | 0.0257 | 16274.4 | 0.089 | 24.6768 | 94.5714 | 0.7881 |
| Subtotal | Uptown | 823 | 3272 | 108638 | 59203.8 | 167842 | 167451 | 0.0023 | 157269 | 0.0672 | 33.2023 | 639.714 | 0.7773 |
| Brooklyn &amp; Queens |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G120 | Schermerhorn St | 230 | 828 | 20927.7 | 9621.5 | 30549.2 | 31171.7 | -0.02 | 28585.2 | 0.0687 | 25.275 | 145.714 | 0.6335 |
| G121 | Montague St | 125 | 474 | 11769 | 7926.66 | 19695.6 | 19544.3 | 0.0077 | 17922.5 | 0.0989 | 24.8291 | 97 | 0.776 |
| G122 | Queens Plaza South | 265 | 940 | 19344.1 | 10876.6 | 30220.7 | 29870.9 | 0.0117 | 29314 | 0.0309 | 20.5788 | 171.571 | 0.6474 |
| G123 | Austin St | 145 | 757 | 14027.6 | 4335.45 | 18363.1 | 18127.5 | 0.013 | 17174.5 | 0.0692 | 18.5305 | 114.857 | 0.7921 |
| G124 | Jackson Ave | 180 | 624 | 13331.8 | 2509.08 | 15840.9 | 15231.2 | 0.04 | 0 | n/a | 21.3651 | 103.571 | 0.5754 |
| Subtotal | Brooklyn &amp; Queens | 945 | 3623 | 79400.2 | 35269.3 | 114670 | 113946 | 0.0064 | 92996.1 | 0.2331 | 21.9156 | 632.714 | 0.6695 |
| Company total |   | 4334 | 18147 | 622505 | 232851 | 855356 | 854208 | 0.0013 | 784860 | 0.0898 | 34.3035 | 3102.57 | 0.7159 |

(1 chart on this sheet)

**Sheet: Trend**

| Trend: company total by week |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Feeds the chart on the Flash. Thirteen weeks ending with the week picked on the Flash. Revenue net of parking tax. |   |   |   |   |   |   |
| Week ending | Rows loaded | Transient net | Monthly net | Total net | Tickets | vs prior week |
| 2025-10-26 | 161 | 707512 | 219618 | 927130 | 20465 |   |
| 2025-11-02 | 161 | 698621 | 219642 | 918263 | 20070 | -0.0096 |
| 2025-11-09 | 161 | 697899 | 219923 | 917822 | 20219 | -0.0005 |
| 2025-11-16 | 161 | 697233 | 219949 | 917182 | 20128 | -0.0007 |
| 2025-11-23 | 161 | 705238 | 222337 | 927574 | 20340 | 0.0113 |
| 2025-11-30 | 161 | 678679 | 222471 | 901150 | 19386 | -0.0285 |
| 2025-12-07 | 168 | 744388 | 224091 | 968479 | 21558 | 0.0747 |
| 2025-12-14 | 168 | 747818 | 224358 | 972176 | 21680 | 0.0038 |
| 2025-12-21 | 168 | 750977 | 224536 | 975514 | 21803 | 0.0034 |
| 2025-12-28 | 168 | 676205 | 224580 | 900785 | 19247 | -0.0766 |
| 2026-01-04 | 168 | 591990 | 229267 | 821257 | 17022 | -0.0883 |
| 2026-01-11 | 168 | 621511 | 232696 | 854208 | 17961 | 0.0401 |
| 2026-01-18 | 168 | 622505 | 232851 | 855356 | 18147 | 0.0013 |

**Sheet: PARCS\_Data**

| Garage | Business Date | Transient Tickets | Transient Gross | Parking Tax | Monthly Accts | Monthly Revenue (net) | Peak Cars | Source | Transient Net | Week Ending | Garage Key |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G101 | 2024-12-30 | 170 | 7782 | 1207.98 | 59 | 1212.33 | 166 | PTK | 6574.02 | 2025-01-05 | G101 |
| G102 | 2024-12-30 | 80 | 3521 | 546.55 | 63 | 1325.59 | 95 | PTK | 2974.45 | 2025-01-05 | G102 |
| G103 | 2024-12-30 | 216 | 10380 | 1611.26 | 64 | 1367.67 | 224 | PTK | 8768.74 | 2025-01-05 | G103 |
| G104 | 2024-12-30 | 110 | 5288 | 820.84 | 91 | 2079.29 | 140 | PTK | 4467.16 | 2025-01-05 | G104 |
| G105 | 2024-12-30 | 178 | 7926 | 1230.33 | 40 | 775.89 | 152 | PTK | 6695.67 | 2025-01-05 | G105 |
| G106 | 2024-12-30 | 145 | 6783 | 1052.9 | 56 | 1215.12 | 135 | PTK | 5730.1 | 2025-01-05 | G106 |
| G107 | 2024-12-30 | 72 | 3217 | 499.37 | 59 | 1328.71 | 89 | PTK | 2717.63 | 2025-01-05 | G107 |
| G108 | 2024-12-30 | 66 | 2616 | 406.07 | 31 | 586.03 | 78 | PTK | 2209.93 | 2025-01-05 | G108 |
| G109 | 2024-12-30 | 63 | 2699 | 418.96 | 51 | 1207.23 | 93 | PTK | 2280.04 | 2025-01-05 | G109 |
| G110 | 2024-12-30 | 119 | 4694 | 728.64 | 78 | 1564.27 | 126 | PTK | 3965.36 | 2025-01-05 | G110 |
| G111 | 2024-12-30 | 101 | 5088 | 789.8 | 35 | 857.26 | 94 | PTK | 4298.2 | 2025-01-05 | G111 |
| G112 | 2024-12-30 | 126 | 5120 | 794.76 | 106 | 2073.53 | 150 | PTK | 4325.24 | 2025-01-05 | G112 |
| G113 | 2024-12-30 | 90 | 3466 | 538.02 | 61 | 1363.73 | 104 | PTK | 2927.98 | 2025-01-05 | G113 |
| G114 | 2024-12-30 | 60 | 2457 | 381.39 | 46 | 1111.56 | 82 | PTK | 2075.61 | 2025-01-05 | G114 |
| G115 | 2024-12-30 | 70 | 2566 | 398.31 | 88 | 1880.55 | 122 | PTK | 2167.69 | 2025-01-05 | G115 |
| G116 | 2024-12-30 | 70 | 2630 | 408.25 | 80 | 1683.29 | 99 | PTK | 2221.75 | 2025-01-05 | G116 |
| G117 | 2024-12-30 | 84 | 2934 | 455.44 | 98 | 1755.95 | 159 | PTK | 2478.56 | 2025-01-05 | G117 |
| G118 | 2024-12-30 | 176 | 7966 | 1236.54 | 82 | 1779.29 | 194 | PTK | 6729.46 | 2025-01-05 | G118 |
| G119 | 2024-12-30 | 63 | 1859 | 288.57 | 61 | 792.16 | 92 | PTK | 1570.43 | 2025-01-05 | G119 |
| G120 | 2024-12-30 | 98 | 2818 | 264.89 | 97 | 1307.51 | 138 | PTK | 2553.11 | 2025-01-05 | G120 |
| G121 | 2024-12-30 | 66 | 1619 | 152.18 | 75 | 1084.93 | 96 | PTK | 1466.82 | 2025-01-05 | G121 |
| G122 | 2024-12-30 | 121 | 2733 | 256.9 | 130 | 1474.52 | 158 | PTK | 2476.1 | 2025-01-05 | G122 |
| G123 | 2024-12-30 | 109 | 2255 | 211.96 | 54 | 550.36 | 112 | PTK | 2043.04 | 2025-01-05 | G123 |
| G101 | 2024-12-31 | 182 | 8083 | 1254.7 | 59 | 1212.33 | 170 | PTK | 6828.3 | 2025-01-05 | G101 |
| G102 | 2024-12-31 | 84 | 3663 | 568.6 | 63 | 1325.59 | 100 | PTK | 3094.4 | 2025-01-05 | G102 |
| G103 | 2024-12-31 | 206 | 10199 | 1583.16 | 64 | 1367.67 | 228 | PTK | 8615.84 | 2025-01-05 | G103 |
| G104 | 2024-12-31 | 120 | 5828 | 904.66 | 91 | 2079.29 | 147 | PTK | 4923.34 | 2025-01-05 | G104 |
| G105 | 2024-12-31 | 163 | 6926 | 1075.1 | 40 | 775.89 | 167 | PTK | 5850.9 | 2025-01-05 | G105 |
| G106 | 2024-12-31 | 152 | 7176 | 1113.91 | 56 | 1215.12 | 146 | PTK | 6062.09 | 2025-01-05 | G106 |
| G107 | 2024-12-31 | 74 | 3407 | 528.86 | 59 | 1328.71 | 96 | PTK | 2878.14 | 2025-01-05 | G107 |
| G108 | 2024-12-31 | 66 | 2651 | 411.51 | 31 | 586.03 | 81 | PTK | 2239.49 | 2025-01-05 | G108 |
| G109 | 2024-12-31 | 66 | 2734 | 424.39 | 51 | 1207.23 | 102 | PTK | 2309.61 | 2025-01-05 | G109 |
| G110 | 2024-12-31 | 120 | 4861 | 754.56 | 78 | 1564.27 | 139 | PTK | 4106.44 | 2025-01-05 | G110 |
| G111 | 2024-12-31 | 96 | 4468 | 693.55 | 35 | 857.26 | 93 | PTK | 3774.45 | 2025-01-05 | G111 |
| G112 | 2024-12-31 | 132 | 4874 | 756.58 | 106 | 2073.53 | 158 | PTK | 4117.42 | 2025-01-05 | G112 |
| G113 | 2024-12-31 | 80 | 3123 | 484.77 | 61 | 1363.73 | 109 | PTK | 2638.23 | 2025-01-05 | G113 |
| G114 | 2024-12-31 | 60 | 2631 | 408.4 | 46 | 1111.56 | 81 | PTK | 2222.6 | 2025-01-05 | G114 |
| G115 | 2024-12-31 | 74 | 2784 | 432.15 | 88 | 1880.55 | 120 | PTK | 2351.85 | 2025-01-05 | G115 |
| G116 | 2024-12-31 | 68 | 2501 | 388.22 | 80 | 1683.29 | 104 | PTK | 2112.78 | 2025-01-05 | G116 |
| G117 | 2024-12-31 | 85 | 2984 | 463.2 | 98 | 1755.95 | 164 | PTK | 2520.8 | 2025-01-05 | G117 |
| G118 | 2024-12-31 | 173 | 7472 | 1159.86 | 82 | 1779.29 | 204 | PTK | 6312.14 | 2025-01-05 | G118 |
| G119 | 2024-12-31 | 55 | 1526 | 236.88 | 61 | 792.16 | 89 | PTK | 1289.12 | 2025-01-05 | G119 |
| G120 | 2024-12-31 | 112 | 3039 | 285.66 | 97 | 1307.51 | 147 | PTK | 2753.34 | 2025-01-05 | G120 |
| G121 | 2024-12-31 | 67 | 1822 | 171.26 | 75 | 1084.93 | 99 | PTK | 1650.74 | 2025-01-05 | G121 |
| G122 | 2024-12-31 | 105 | 2355 | 221.36 | 130 | 1474.52 | 177 | PTK | 2133.64 | 2025-01-05 | G122 |
| G123 | 2024-12-31 | 101 | 1948 | 183.11 | 54 | 550.36 | 114 | PTK | 1764.89 | 2025-01-05 | G123 |
| G101 | 2025-01-01 | 149 | 6889 | 1069.36 | 57 | 1171.23 | 167 | PTK | 5819.64 | 2025-01-05 | G101 |
| G102 | 2025-01-01 | 40 | 1743 | 270.56 | 61 | 1283.51 | 70 | PTK | 1472.44 | 2025-01-05 | G102 |
| G103 | 2025-01-01 | 203 | 9728 | 1510.05 | 67 | 1431.78 | 206 | PTK | 8217.95 | 2025-01-05 | G103 |
| G104 | 2025-01-01 | 62 | 2915 | 452.49 | 94 | 2147.84 | 110 | PTK | 2462.51 | 2025-01-05 | G104 |
| G105 | 2025-01-01 | 152 | 6685 | 1037.69 | 38 | 737.1 | 144 | PTK | 5647.31 | 2025-01-05 | G105 |
| G106 | 2025-01-01 | 132 | 5969 | 926.55 | 54 | 1171.73 | 140 | PTK | 5042.45 | 2025-01-05 | G106 |
| G107 | 2025-01-01 | 32 | 1444 | 224.15 | 57 | 1283.67 | 67 | PTK | 1219.85 | 2025-01-05 | G107 |
| G108 | 2025-01-01 | 34 | 1368 | 212.35 | 34 | 642.74 | 62 | PTK | 1155.65 | 2025-01-05 | G108 |
| G109 | 2025-01-01 | 58 | 2460 | 381.86 | 54 | 1278.25 | 83 | PTK | 2078.14 | 2025-01-05 | G109 |
| G110 | 2025-01-01 | 56 | 2255 | 350.04 | 76 | 1524.16 | 98 | PTK | 1904.96 | 2025-01-05 | G110 |
| G111 | 2025-01-01 | 83 | 4036 | 626.5 | 33 | 808.27 | 88 | PTK | 3409.5 | 2025-01-05 | G111 |
| G112 | 2025-01-01 | 63 | 2553 | 396.29 | 104 | 2034.41 | 124 | PTK | 2156.71 | 2025-01-05 | G112 |
| G113 | 2025-01-01 | 66 | 2592 | 402.35 | 64 | 1430.79 | 93 | PTK | 2189.65 | 2025-01-05 | G113 |

… (8,845 more rows in the original file)

**Sheet: Garage\_List**

| Garage List |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One row per location. GL dept is the Intacct department. |   |   |   |   |   |   |   |
| Garage | Location | Region | Borough | GL Dept | Parking tax rate | PARCS system | Opened |
| G101 | W 44th St | Midtown | Manhattan | 4101 | 0.1837 | ParkTrak | 2001-05-01 |
| G102 | E 39th St | Midtown | Manhattan | 4102 | 0.1837 | ParkTrak | 1997-12-01 |
| G103 | W 51st St | Midtown | Manhattan | 4103 | 0.1837 | ParkTrak | 2006-08-01 |
| G104 | E 53rd St | Midtown | Manhattan | 4104 | 0.1837 | ParkTrak | 1998-02-01 |
| G105 | W 33rd St | Midtown | Manhattan | 4105 | 0.1837 | ParkTrak | 1996-01-01 |
| G106 | W 56th St | Midtown | Manhattan | 4106 | 0.1837 | ParkTrak | 2006-09-01 |
| G107 | E 47th St | Midtown | Manhattan | 4107 | 0.1837 | ParkTrak | 2003-01-01 |
| G108 | W 38th St | Midtown | Manhattan | 4108 | 0.1837 | ParkTrak | 2001-09-01 |
| G109 | Greenwich &amp; Vestry | Downtown | Manhattan | 4109 | 0.1837 | ParkTrak | 2011-06-01 |
| G110 | Fulton &amp; Cliff | Downtown | Manhattan | 4110 | 0.1837 | LaneLogic Cloud (from 12/15/2025) | 2002-03-01 |
| G111 | Mercer St | Downtown | Manhattan | 4111 | 0.1837 | ParkTrak | 2020-02-01 |
| G112 | Water St | Downtown | Manhattan | 4112 | 0.1837 | LaneLogic Cloud (from 12/15/2025) | 2002-04-01 |
| G113 | E 12th St | Downtown | Manhattan | 4113 | 0.1837 | ParkTrak | 1994-11-01 |
| G114 | Laight St | Downtown | Manhattan | 4114 | 0.1837 | ParkTrak | 2019-05-01 |
| G115 | E 72nd St | Uptown | Manhattan | 4115 | 0.1837 | ParkTrak | 2019-05-01 |
| G116 | W 83rd St | Uptown | Manhattan | 4116 | 0.1837 | ParkTrak | 2000-03-01 |
| G117 | E 96th St | Uptown | Manhattan | 4117 | 0.1837 | ParkTrak | 2003-05-01 |
| G118 | W 66th St | Uptown | Manhattan | 4118 | 0.1837 | ParkTrak | 2014-12-01 |
| G119 | Lenox Ave | Uptown | Manhattan | 4119 | 0.1837 | ParkTrak | 2021-06-01 |
| G120 | Schermerhorn St | Brooklyn &amp; Queens | Brooklyn | 4120 | 0.1037 | ParkTrak | 1996-10-01 |
| G121 | Montague St | Brooklyn &amp; Queens | Brooklyn | 4121 | 0.1037 | ParkTrak | 2004-11-01 |
| G122 | Queens Plaza South | Brooklyn &amp; Queens | Queens | 4122 | 0.1037 | ParkTrak | 2006-09-01 |
| G123 | Austin St | Brooklyn &amp; Queens | Queens | 4123 | 0.1037 | ParkTrak | 2001-03-01 |
| G124 | Jackson Ave | Brooklyn &amp; Queens | Queens | 4124 | 0.1037 | LaneLogic Cloud (from 12/1/2025) | 2025-12-01 |

**Sheet: Capacity**

| Licensed Capacity |   |   |   |
|---|---|---|---|
| Operations adds a row whenever a garage's licensed or usable capacity changes. Do not overwrite old rows. |   |   |   |
| Garage | Effective | Spaces | Note |
| G101 | 2023-01-01 | 210 | Licensed capacity at conversion |
| G102 | 2023-01-01 | 165 | Licensed capacity at conversion |
| G103 | 2023-01-01 | 280 | Licensed capacity at conversion |
| G104 | 2023-01-01 | 240 | Licensed capacity at conversion |
| G105 | 2023-01-01 | 190 | Licensed capacity at conversion |
| G106 | 2023-01-01 | 175 | Licensed capacity at conversion |
| G107 | 2023-01-01 | 150 | Licensed capacity at conversion |
| G108 | 2023-01-01 | 130 | Licensed capacity at conversion |
| G109 | 2023-01-01 | 124 | Licensed capacity at conversion |
| G110 | 2023-01-01 | 220 | Licensed capacity at conversion |
| G111 | 2023-01-01 | 115 | Licensed capacity at conversion |
| G112 | 2023-01-01 | 260 | Licensed capacity at conversion |
| G113 | 2023-01-01 | 140 | Licensed capacity at conversion |
| G114 | 2023-01-01 | 105 | Licensed capacity at conversion |
| G115 | 2023-01-01 | 155 | Licensed capacity at conversion |
| G116 | 2023-01-01 | 135 | Licensed capacity at conversion |
| G117 | 2023-01-01 | 210 | Licensed capacity at conversion |
| G118 | 2023-01-01 | 245 | Licensed capacity at conversion |
| G119 | 2023-01-01 | 120 | Licensed capacity at conversion |
| G120 | 2023-01-01 | 230 | Licensed capacity at conversion |
| G121 | 2023-01-01 | 125 | Licensed capacity at conversion |
| G122 | 2023-01-01 | 265 | Licensed capacity at conversion |
| G123 | 2023-01-01 | 145 | Licensed capacity at conversion |
| G117 | 2025-09-08 | 168 | Roof level closed, waterproofing. Reduced until further notice |
| G109 | 2025-11-17 | 186 | Stackers in service, amended license posted |
| G124 | 2025-12-01 | 180 | New location |
| G104 | 2026-02-02 | 180 | LL126 repairs, cellar level out of service from this date |

**Sheet: Control**

| Control |   |   |
|---|---|---|
| Week endings | Week used on Flash | Week ending |
| 2025-01-05 | This week | 2026-01-18 |
| 2025-01-12 | Prior week | 2026-01-11 |
| 2025-01-19 | Prior year (52 wks) | 2025-01-19 |
| 2025-01-26 |   |   |
| 2025-02-02 | Check on the Flash | This week |
| 2025-02-09 | PARCS rows loaded | 168 |
| 2025-02-16 | Net \$ in those rows | 855356 |
| 2025-02-23 | Less Flash total (0 = OK) | 0 |
| 2025-03-02 |   |   |
| 2025-03-09 |   |   |
| 2025-03-16 |   |   |
| 2025-03-23 |   |   |
| 2025-03-30 |   |   |
| 2025-04-06 |   |   |
| 2025-04-13 |   |   |
| 2025-04-20 |   |   |
| 2025-04-27 |   |   |
| 2025-05-04 |   |   |
| 2025-05-11 |   |   |
| 2025-05-18 |   |   |
| 2025-05-25 |   |   |
| 2025-06-01 |   |   |
| 2025-06-08 |   |   |
| 2025-06-15 |   |   |
| 2025-06-22 |   |   |
| 2025-06-29 |   |   |
| 2025-07-06 |   |   |
| 2025-07-13 |   |   |
| 2025-07-20 |   |   |
| 2025-07-27 |   |   |
| 2025-08-03 |   |   |
| 2025-08-10 |   |   |
| 2025-08-17 |   |   |
| 2025-08-24 |   |   |
| 2025-08-31 |   |   |
| 2025-09-07 |   |   |
| 2025-09-14 |   |   |
| 2025-09-21 |   |   |
| 2025-09-28 |   |   |
| 2025-10-05 |   |   |
| 2025-10-12 |   |   |
| 2025-10-19 |   |   |
| 2025-10-26 |   |   |
| 2025-11-02 |   |   |
| 2025-11-09 |   |   |
| 2025-11-16 |   |   |
| 2025-11-23 |   |   |
| 2025-11-30 |   |   |
| 2025-12-07 |   |   |
| 2025-12-14 |   |   |
| 2025-12-21 |   |   |
| 2025-12-28 |   |   |
| 2026-01-04 |   |   |
| 2026-01-11 |   |   |
| 2026-01-18 |   |   |
| 2026-01-25 |   |   |
| 2026-02-01 |   |   |
| 2026-02-08 |   |   |

… (46 more rows in the original file)

**Sheet: Load\_Log**

| Load Log |   |   |   |   |
|---|---|---|---|---|
| Loaded | Dates covered | Rows | Loaded by | Note |
| 2025-10-06 | 12/30/2024 to 10/5/2025 | 6440 | JL | Opening load for v3.0, all from ParkTrak export |
| 2025-10-13 | 10/6/2025 to 10/12/2025 | 161 | JL |   |
| 2025-10-20 | 10/13/2025 to 10/19/2025 | 161 | JL |   |
| 2025-10-27 | 10/20/2025 to 10/26/2025 | 161 | JL | G115 exit lane reader down 2 hrs on 10/22, tickets keyed by hand |
| 2025-11-03 | 10/27/2025 to 11/2/2025 | 161 | JL |   |
| 2025-11-10 | 11/3/2025 to 11/9/2025 | 161 | JL |   |
| 2025-11-17 | 11/10/2025 to 11/16/2025 | 161 | JL |   |
| 2025-11-24 | 11/17/2025 to 11/23/2025 | 161 | JL | G109 stackers in service this week |
| 2025-12-01 | 11/24/2025 to 11/30/2025 | 161 | JL |   |
| 2025-12-08 | 12/1/2025 to 12/7/2025 | 168 | JL | First week with G124, LaneLogic Cloud export |
| 2025-12-15 | 12/8/2025 to 12/14/2025 | 168 | JL |   |
| 2025-12-22 | 12/15/2025 to 12/21/2025 | 168 | JL | G110 and G112 cut over to LaneLogic Cloud 12/15. Cloud file pasted under ParkTrak file, then sorted by date |
| 2025-12-29 | 12/22/2025 to 12/28/2025 | 168 | JL |   |
| 2026-01-05 | 12/29/2025 to 1/4/2026 | 168 | JL | Refreshed Garage\_List. No G113 file on Monday, re-sent by Operations 1/5 pm |
| 2026-01-12 | 1/5/2026 to 1/11/2026 | 168 | JL |   |
| 2026-01-20 | 1/12/2026 to 1/18/2026 | 168 | RV |   |

**Sheet: Read\_Me**

| Weekly Garage Flash |   |
|---|---|
| Owner | Business Intelligence (Ruth Vargas) |
| Audience | CFO, VP Operations, regional managers, garage managers, Revenue Accounting. Reviewed at the Wednesday operations meeting. |
| DEFINITIONS |   |
| Week | Monday through Sunday, named by the Sunday it ends on. |
| Transient net | PARCS transient receipts less New York parking tax (18.375% Manhattan, 10.375% Brooklyn and Queens). Posted rates include the tax. |
| Monthly net | Monthly parker billing before tax, spread evenly by day. |
| Prior year | Same week 52 weeks earlier, so weekdays line up. |
| Net \$ per ticket | Transient net divided by transient tickets. |
| Spaces | Licensed capacity in effect on the Sunday the week ends, from the Capacity tab. |
| Peak occupancy | Average of the daily peak car counts for the week, divided by Spaces. |
| Coverage | Every open garage, grouped by region. The Flash should agree to Revenue Accounting's net revenue by garage. |
| WEEKLY REFRESH |   |
| 1 | Paste the new PARCS rows into PARCS\_Data columns A to I, under the last row. |
| 2 | Fill the three formula columns to the right of Source (J, K and L) down to the new last row. |
| 3 | Pick the week ending on the Flash. Trend and the chart follow it. A red note beside the date means the page does not match the rows loaded: either step 2 was missed or a garage in the load has no row on the Flash. |
| 4 | Add a line to Load\_Log. Save and send. |
| VERSIONS |   |
| v3.0  10/7/2025 | Rebuilt on daily PARCS export, with prior year back to 12/30/2024. JL |
| v3.1  10/14/2025 | Added Net \$ per ticket. JL |
| v3.2  10/28/2025 | Added Trend tab and chart. JL |
| v3.3  11/18/2025 | Capacity moved out of Garage\_List to its own tab with effective dates. JL |
| v3.4  12/30/2025 | Trend weeks brought up to 12/28. JL |
| v3.5  1/20/2026 | G124 Jackson Ave added. G110 and G112 restored (LaneLogic garage codes trimmed in new column L). Weeks keyed by week-ending date, so a week that crosses New Year stays whole. Spaces follow the effective dates on Capacity. Trend and chart end on the week picked. Formulas no longer stop at row 12000. … |
