# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Maintenance\_Review\_Workbook.xlsx

[Open the file](output/Maintenance_Review_Workbook.xlsx) · Excel workbook, 224 KB

**Sheet: Read me**

| Maintenance review workbook, January–May 2026 |   |
|---|---|
| Rivard Elevator Company. Supports the operating review for the June 18, 2026 board meeting. |   |
| How to trace a number | Every figure in the review comes from a cell here, and nearly every cell is a formula. Start at Action value or Scorecard and follow the formulas back to Contract margins, then to Tickets. |
| Colors | Blue numbers are typed in from Samuel's files or are assumptions. Black numbers are calculated. |
| Scorecard | The six objectives: target, result, status. Also the six weakest buildings compared with everyone else. |
| P&amp;L | Maintenance line by line against plan, the other departments, and the steps from plan margin to actual margin. |
| Contract margins | All 77 contracts, weakest first, on the board's definition of contract margin. Ties to the P&amp;L at the bottom. |
| Missed after-hours | The 43 billable after-hours calls that were never invoiced, with the last day each can be invoiced. |
| Missed adjustments | The 23 contracts whose January price adjustments were not applied, and what applying them now is worth. |
| Repairs | The five repairs Will proposed: calls behind each one, savings, payback and decision. |
| Renewals | The price each of five weak contracts needs to reach the 35% floor, and the price proposed. |
| Action value | What each change is worth for the rest of 2026 and in a full year, with owner and date. |
| Outlook | Where maintenance and the company finish 2026 with and without the changes. |
| Assumptions | Rates, dates and judgments used throughout. Change one and the workbook recalculates. |
| Hours | Paid maintenance hours by month. |
| Tickets | The full January–May ticket log with cost and billing tests added on the right. |
| Sources | Financials\_May\_2026.xlsx; Maintenance\_Contracts\_2026-05-31.xlsx; Service\_Tickets\_2026-01-01\_to\_2026-05-31.csv; 2026\_Board\_Objectives.docx; Will Long's route notes of June 11, 2026. |
| Contract margin | Contract billing plus after-hours callbacks invoiced, less ticket hours at the cost rates and parts. Vehicles, paid time off, training and time not on a ticket stay at department level (board guidelines, January 22, 2026). |
| Full-year figures | January–May ticket activity × 12/5. Five months is a short record for any one building, so treat single-building figures as estimates. |
| Left out on purpose | Mechanics' names. They are in the source files and are not needed to trace any figure here. |

**Sheet: Scorecard**

| The six 2026 objectives at May 31 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Targets and measures as adopted by the board January 22, 2026. |   |   |   |   |   |   |
| # | Objective | Target for 2026 | 2025 | Jan–May 2026 | Status | How it is figured |
| 1 | Company operating income | \$681,500 for the year | — | 277893 | At risk | Plan to date 272,600. Over plan by 5,293, all from Modernization. See Outlook for the year. |
| 2 | Maintenance gross margin | 32% | 0.289 | 0.2792 | Behind | Maintenance gross margin ÷ maintenance revenue |
| 3 | Callbacks per unit per year | 2.4 or fewer | 2.7 | 2.8607 | Behind | All callbacks except voids, whatever the cause, ÷ average units, annualized |
| 4 | PM completion in the month due | 95% | 0.941 | 0.9322 | Behind; on target since April | PM visits with a work date in the due month ÷ PM visits due |
| 5 | Overtime share of hours paid | 6% or less | 0.063 | 0.0803 | Behind | Overtime hours paid ÷ regular plus overtime hours paid |
| 6 | Units under contract | 299 at December 31 | 287 | 286 | Behind | Units on active contracts at May 31 |
|   | PM visits due in April and May, share on time |   | 0.9795 |   |   |   |
|   | Late or missed PM visits |   | 33 |   |   |   |
|   | of those, on Route 3 |   | 19 |   |   |   |
|   | Units on active contracts |   |   |   |   |   |
|   | At May 31 |   | 286 |   |   |   |
|   | Average January–May |   | 288.6 |   |   |   |
|   | Still needed to reach 299 |   | 13 |   |   |   |
|   | The six weakest buildings against the rest |   |   |   |   |   |
|   | January–May | The six | All others | All contracts |   |   |
|   | Contracts | 6 | 71 | 77 |   |   |
|   | Revenue \$ | 41541.2 | 546735 | 588276 |   |   |
|   | Contract margin \$ | -7878.1 | 288352 | 280473 |   |   |
|   | Contract margin % | -0.1896 | 0.5274 | 0.4768 |   |   |
|   | Callbacks | 88 | 256 | 344 |   |   |
|   | Callbacks per unit per year | 8.8 | 2.322 | 2.8607 |   |   |
|   | Units (average) | 24 | 264.6 | 288.6 |   |   |
|   | Margin \$ the six would earn at 35% | 14539.4 |   |   |   |   |
|   | Shortfall \$ | 22417.5 |   |   |   |   |
|   | A full year with the changes |   |   |   |   |   |
|   | Callbacks per unit per year | 2.634 | Less the calls the three repairs prevent and the two Port Huron buildings |   |   |   |
|   | Overtime hours | 573.5 | Same adjustments, and no Saturday visits to cover a leave |   |   |   |
|   | Overtime share of hours paid | 0.0643 | Planned regular hours for a full crew |   |   |   |
|   | PM completion for calendar 2026 | 0.9596 | If June–December holds the April–May rate |   |   |   |

**Sheet: P&amp;L**

| Maintenance and company results, January–May 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the May financials. May is closed. |   |   |   |   |   |   |   |   |   |   |
| \$ | Jan | Feb | Mar | Apr | May | YTD actual | YTD plan | Over / (under) plan | YTD 2025 | Full-year plan |
| MAINTENANCE |   |   |   |   |   |   |   |   |   |   |
| Contract billing | 111924 | 112914 | 112914 | 113041 | 111833 | 562626 | 576500 | -13874 | 538000 | 1398700 |
| After-hours callbacks invoiced | 6911.25 | 3491.25 | 5557.5 | 3990 | 5700 | 25650 | 41500 | -15850 | 37900 | 99600 |
| Maintenance revenue | 118835 | 116405 | 118472 | 117031 | 117533 | 588276 | 618000 | -29724 | 575900 | 1498300 |
| Mechanic labor, regular | 67936 | 52496 | 58672 | 67936 | 64848 | 311888 | 330400 | -18512 | 319900 | 806000 |
| Mechanic labor, overtime | 7544.5 | 8453 | 12008 | 5688 | 10862.5 | 44556 | 31600 | 12956 | 32700 | 75800 |
| Parts | 6254.6 | 6026.19 | 14499 | 9744.83 | 8680.19 | 45204.8 | 36000 | 9204.79 | 37450 | 86400 |
| Vehicles and fuel | 4410 | 4385 | 4530 | 4475 | 4560 | 22360 | 22000 | 360 | 21700 | 52800 |
| Maintenance direct cost | 86145.1 | 71360.2 | 89709 | 87843.8 | 88950.7 | 424009 | 420000 | 4008.79 | 411750 | 1021000 |
| Maintenance gross margin | 32690.2 | 45045.1 | 28762.5 | 29187.2 | 28582.3 | 164267 | 198000 | -33732.8 | 164150 | 477300 |
| Gross margin % | 0.2751 | 0.387 | 0.2428 | 0.2494 | 0.2432 | 0.2792 | 0.3204 |   | 0.285 | 0.3186 |
| REPAIR |   |   |   |   |   |   |   |   |   |   |
| Revenue | 152300 | 139850 | 171420 | 166900 | 158240 | 788710 | 790000 | -1290 | 741200 | 1920000 |
| Mechanic labor | 101904 | 92640 | 101904 | 101904 | 97272 | 495624 | 498000 | -2376 | 478300 | 1205000 |
| Materials and subcontract | 17850 | 15230 | 21940 | 20610 | 18470 | 94100 | 95000 | -900 | 90150 | 231000 |
| Repair gross margin | 32546 | 31980 | 47576 | 44386 | 42498 | 198986 | 197000 | 1986 | 172750 | 484000 |
| Gross margin % | 0.2137 | 0.2287 | 0.2775 | 0.2659 | 0.2686 | 0.2523 | 0.2494 |   | 0.2331 | 0.2521 |
| MODERNIZATION |   |   |   |   |   |   |   |   |   |   |
| Revenue | 371400 | 402650 | 418900 | 396300 | 409750 | 1999000 | 1960000 | 39000 | 1812600 | 4750000 |
| Mechanic labor | 200720 | 185280 | 207504 | 212652 | 202044 | 1008200 | 1005000 | 3200 | 948700 | 2430000 |
| Materials and subcontract | 104850 | 121300 | 127940 | 113600 | 122380 | 590070 | 590000 | 70 | 541900 | 1430000 |
| Modernization gross margin | 65830 | 96070 | 83456 | 70048 | 85326 | 400730 | 365000 | 35730 | 322000 | 890000 |
| Gross margin % | 0.1772 | 0.2386 | 0.1992 | 0.1768 | 0.2082 | 0.2005 | 0.1862 |   | 0.1776 | 0.1874 |
| OVERHEAD |   |   |   |   |   |   |   |   |   |   |
| Management and office payroll | 58200 | 58200 | 58200 | 59450 | 59450 | 293500 | 294000 | -500 | 279600 | 705600 |
| Rent, utilities, shop | 14350 | 14620 | 14180 | 13760 | 13490 | 70400 | 71000 | -600 | 69300 | 170400 |
| Insurance | 12875 | 12875 | 12875 | 12875 | 12875 | 64375 | 64400 | -25 | 60900 | 154600 |
| Professional fees and IT | 4100 | 9650 | 4325 | 4280 | 3990 | 26345 | 25000 | 1345 | 24150 | 60000 |
| Sales, training, other | 5240 | 6115 | 7480 | 5930 | 6705 | 31470 | 33000 | -1530 | 30420 | 79200 |
| Total overhead | 94765 | 101460 | 97060 | 96295 | 96510 | 486090 | 487400 | -1310 | 464370 | 1169800 |
| TOTAL REVENUE | 642535 | 658905 | 708792 | 680231 | 685523 | 3375986 | 3368000 | 7986 | 3129700 | 8168300 |
| OPERATING INCOME | 36301.2 | 71635.1 | 62734.5 | 47326.2 | 59896.3 | 277893 | 272600 | 5293.21 | 194530 | 681500 |
| From plan margin to actual margin |   |   |   |   |   |   |   |   |   |   |
| Planned maintenance gross margin | 198000 |   |   |   |   |   |   |   |   |   |
| Contract billing under plan | -13874 |   |   |   |   |   |   |   |   |   |
| After-hours invoices under plan | -15850 |   |   |   |   |   |   |   |   |   |
| Overtime over plan | -12956 |   |   |   |   |   |   |   |   |   |
| Parts over plan | -9204.79 |   |   |   |   |   |   |   |   |   |
| Vehicles over plan | -360 |   |   |   |   |   |   |   |   |   |
| Regular payroll under plan (a mechanic's leave) | 18512 |   |   |   |   |   |   |   |   |   |
| Actual maintenance gross margin | 164267 |   |   |   |   |   |   |   |   |   |
| Difference from P&amp;L (should be zero) | 0 |   |   |   |   |   |   |   |   |   |
| If the two billing misses had not happened |   |   |   |   |   |   |   |   |   |   |
| After-hours calls never invoiced | 27146.2 |   |   |   |   |   |   |   |   |   |
| January adjustments not applied, Jan–May | 10524.6 |   |   |   |   |   |   |   |   |   |
| Gross margin | 201938 |   |   |   |   |   |   |   |   |   |
| Gross margin % | 0.3226 |   |   |   |   |   |   |   |   |   |
| Payroll saved by the leave, net of Saturday visits | 15944.5 |   |   |   |   |   |   |   |   |   |
| Gross margin % without that saving | 0.2971 |   |   |   |   |   |   |   |   |   |
| Actual gross margin % without that saving | 0.2521 |   |   |   |   |   |   |   |   |   |

**Sheet: Contract margins**

| Contract margins, January–May 2026, weakest first |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Board definition: contract billing plus after-hours invoiced, less ticket hours at cost and parts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract | Building | Location | Route | Units | Equipment | Coverage | Term ends | Monthly billing \$ | Months billed | Contract billing \$ | After-hours invoiced \$ | Revenue \$ | Regular hrs | Overtime hrs | Parts \$ |
| M-1155 | Jefferson Shores Condominiums | E Jefferson Ave, Detroit | 2 | 4 | Geared traction | FM24 | 2026-10-31 | 2081 | 5 | 10405 | 0 | 10405 | 77.25 | 33.25 | 3056.84 |
| M-1166 | Blue Water Bank Building | Huron Ave, Port Huron | 2 | 2 | Hydraulic | FM | 2026-12-31 | 537 | 5 | 2685 | 0 | 2685 | 31.5 | 4.25 | 278.29 |
| M-1160 | Islandview Senior Apartments | E Grand Blvd, Detroit | 2 | 3 | Hydraulic | FM | 2026-09-30 | 942 | 5 | 4710 | 0 | 4710 | 48.25 | 5.5 | 1266.23 |
| M-1093 | Crocker Landing Apartments | Crocker Blvd, Mount Clemens | 2 | 4 | Hydraulic | FM | 2029-03-31 | 1319 | 5 | 6595 | 0 | 6595 | 28 | 0 | 5569.65 |
| M-1183 | Pine Grove Assisted Living | Pine Grove Ave, Port Huron | 2 | 2 | Hydraulic | FM | 2026-12-31 | 574 | 5 | 2870 | 0 | 2870 | 26 | 3.75 | 98.17 |
| M-1081 | Bagley Street Hotel | Bagley St, Detroit | 1 | 4 | Geared traction | FM24 | 2026-11-30 | 1451 | 5 | 7255 | 0 | 7255 | 44.25 | 9.5 | 1769.2 |
| M-1248 | Downriver Consolidated Schools | Eureka Rd, Taylor (3 schools) | 3 | 9 | Hydraulic | FM | 2028-06-30 | 2310 | 5 | 11550 | 2066.25 | 13616.2 | 81.25 | 13.25 | 2199.37 |
| M-1140 | Gratiot Cold Storage | Gratiot Ave, Detroit | 2 | 4 | Freight | EL | 2027-03-31 | 1129 | 5 | 5645 | 1211.25 | 6856.25 | 43.75 | 5.75 | 0 |
| M-1019 | Evergreen Medical Arts | Evergreen Rd, Southfield | 4 | 5 | Hydraulic | FM24 | 2027-06-30 | 1793 | 5 | 8965 | 0 | 8965 | 38 | 7 | 1767.72 |
| M-1253 | Hoover Road Business Park | Hoover Rd, Warren | 2 | 5 | Hydraulic | FM | 2027-02-28 | 1423 | 5 | 7115 | 712.5 | 7827.5 | 36.25 | 8.5 | 441.34 |
| M-1102 | Oak Park Community Homes | Coolidge Hwy, Oak Park | 4 | 4 | Hydraulic | FM | 2028-07-31 | 1177 | 5 | 5885 | 0 | 5885 | 37 | 0 | 385.72 |
| M-1075 | Nine Mack Medical Offices | E Nine Mile Rd, St. Clair Shores | 2 | 3 | Hydraulic | FM | 2027-02-28 | 888 | 5 | 4440 | 0 | 4440 | 22 | 4.25 | 140.97 |
| M-1031 | Hazel Crest Apartments | John R Rd, Hazel Park | 4 | 2 | Hydraulic | EL | 2028-08-31 | 435 | 5 | 2175 | 0 | 2175 | 9.75 | 3 | 0 |
| M-1053 | Inkster Gardens Co-op | Inkster Rd, Inkster | 3 | 2 | Hydraulic | EL | 2029-03-31 | 426 | 5 | 2130 | 641.25 | 2771.25 | 7.75 | 6.25 | 0 |
| M-1192 | Parkview Towers East | E Jefferson Ave, Detroit | 2 | 6 | Geared traction | FM24 | 2028-03-31 | 3359 | 5 | 16795 | 0 | 16795 | 55.75 | 5.5 | 4144.06 |
| M-1006 | Harper Woods Civic Annex | Harper Ave, Harper Woods | 2 | 2 | Hydraulic | EL | 2028-02-29 | 447 | 5 | 2235 | 0 | 2235 | 14 | 0 | 0 |
| M-1217 | Fourth Street Terrace | S Fourth St, Royal Oak | 4 | 3 | Hydraulic | FM | 2028-06-30 | 1001 | 5 | 5005 | 0 | 5005 | 28.5 | 0 | 234.01 |
| M-1037 | Grandmont Community Clinic | Grand River Ave, Detroit | 3 | 2 | Hydraulic | FM | 2028-07-31 | 648 | 5 | 3240 | 0 | 3240 | 16.25 | 1.75 | 56.79 |
| M-1078 | Big Beaver Financial Center | W Big Beaver Rd, Troy | 4 | 8 | Geared traction | FM | 2028-02-29 | 3604 | 5 | 18020 | 712.5 | 18732.5 | 73.5 | 9 | 2318.62 |
| M-1263 | Warren Municipal Services Bldg | E Twelve Mile Rd, Warren | 2 | 3 | Hydraulic | FM | 2027-06-30 | 942 | 5 | 4710 | 570 | 5280 | 23.25 | 2 | 434.26 |
| M-1214 | Schoenherr Senior Village | Schoenherr Rd, Sterling Heights | 2 | 6 | Hydraulic | FM | 2027-06-30 | 1853 | 5 | 9265 | 641.25 | 9906.25 | 45.5 | 5 | 418.72 |
| M-1135 | Maple Row Offices | E Maple Rd, Birmingham | 4 | 3 | Hydraulic | FM | 2028-01-31 | 986 | 5 | 4930 | 0 | 4930 | 25.5 | 0 | 323.04 |
| M-1250 | St. Casimir Parish Center | Junction St, Detroit | 1 | 1 | LULA / lift | EL | 2027-02-28 | 152 | 5 | 760 | 783.75 | 1543.75 | 4.5 | 2.75 | 0 |
| M-1226 | Van Dyke Technical Campus | Van Dyke Ave, Warren | 2 | 9 | Hydraulic | FM | 2027-08-31 | 2686 | 5 | 13430 | 997.5 | 14427.5 | 61.75 | 5.75 | 1226.58 |
| M-1047 | Trenton Harbor House | W Jefferson Ave, Trenton | 3 | 3 | Hydraulic | FM | 2029-02-28 | 896 | 5 | 4480 | 0 | 4480 | 16.5 | 5.25 | 38.3 |
| M-1097 | Biddle Avenue Apartments | Biddle Ave, Wyandotte | 3 | 3 | Hydraulic | FM | 2028-06-30 | 998 | 5 | 4990 | 0 | 4990 | 23.25 | 0 | 411.86 |
| M-1090 | Clawson Manor | W Fourteen Mile Rd, Clawson | 4 | 3 | Hydraulic | FM | 2029-02-28 | 896 | 5 | 4480 | 498.75 | 4978.75 | 23.5 | 1.75 | 95.41 |
| M-1149 | Westland Commons | Ford Rd, Westland | 3 | 5 | Hydraulic | FM | 2028-07-31 | 1728 | 5 | 8640 | 570 | 9210 | 29.75 | 2 | 1627.6 |
| M-1041 | Redford Towers | Beech Daly Rd, Redford | 3 | 4 | Geared traction | FM | 2026-10-31 | 1893 | 5 | 9465 | 1353.75 | 10818.8 | 27.5 | 8.75 | 1580.82 |
| M-1141 | Plymouth Road Warehouse | Plymouth Rd, Livonia | 3 | 3 | Freight | EL | 2027-05-31 | 908 | 5 | 4540 | 783.75 | 5323.75 | 24 | 2.75 | 0 |
| M-1116 | Woodward Pointe Hotel | Woodward Ave, Bloomfield Twp | 4 | 4 | Geared traction | FM24 | 2027-12-31 | 2317 | 5 | 11585 | 0 | 11585 | 39.75 | 5 | 1266.88 |
| M-1194 | Kercheval Professional Building | Kercheval Ave, Grosse Pointe | 2 | 2 | Hydraulic | FM | 2028-05-31 | 605 | 5 | 3025 | 641.25 | 3666.25 | 14.75 | 2.25 | 77.05 |
| M-1085 | Piquette Commerce Building | Piquette Ave, Detroit | 1 | 3 | Freight | FM | 2027-02-28 | 1219 | 5 | 6095 | 641.25 | 6736.25 | 21.25 | 7 | 229.23 |
| M-1245 | Farmington Road Offices | Farmington Rd, Livonia | 3 | 5 | Hydraulic | FM | 2027-05-31 | 1587 | 5 | 7935 | 712.5 | 8647.5 | 28.5 | 8.75 | 178.15 |
| M-1167 | Royal Oak Garage No. 2 | S Lafayette Ave, Royal Oak | 4 | 3 | Hydraulic | EL | 2029-05-31 | 669 | 5 | 3345 | 0 | 3345 | 17.25 | 0 | 0 |
| M-1190 | Harmonie Flats | Randolph St, Detroit | 1 | 2 | Geared traction | FM | 2027-02-28 | 924 | 5 | 4620 | 0 | 4620 | 18.5 | 2.75 | 59.9 |
| M-1224 | Brush Street Lofts | Brush St, Detroit | 1 | 2 | Geared traction | FM | 2028-08-31 | 928 | 5 | 4640 | 498.75 | 5138.75 | 16 | 3.25 | 444.82 |
| M-1100 | Saginaw Street Center | N Saginaw St, Pontiac | 4 | 3 | Hydraulic | EL | 2027-06-30 | 609 | 5 | 3045 | 0 | 3045 | 15.25 | 0 | 0 |
| M-1073 | Ferndale Lofts on Nine | W Nine Mile Rd, Ferndale | 4 | 2 | Hydraulic | FM | 2028-11-30 | 589 | 5 | 2945 | 0 | 2945 | 9.5 | 1.5 | 267.24 |
| M-1249 | Halsted Offices | Halsted Rd, Farmington Hills | 4 | 5 | Hydraulic | FM | 2027-10-31 | 1518 | 5 | 7590 | 498.75 | 8088.75 | 34.25 | 1.75 | 299.33 |
| M-1145 | Outer Drive Medical Building | W Outer Dr, Dearborn | 3 | 5 | Geared traction | FM24 | 2027-12-31 | 2789 | 5 | 13945 | 0 | 13945 | 43.75 | 12.25 | 528.15 |
| M-1159 | Merriman Airport Inn | Merriman Rd, Romulus | 3 | 4 | Hydraulic | FM24 | 2026-12-31 | 1377 | 3 | 4131 | 0 | 4131 | 14.25 | 2.25 | 215.9 |
| M-1126 | Orchard Lake Surgery Center | Orchard Lake Rd, Farmington Hills | 4 | 3 | Hydraulic | FM24 | 2028-04-30 | 1058 | 5 | 5290 | 0 | 5290 | 20.25 | 1.5 | 268.88 |
| M-1062 | Ten Mile Executive Offices | W Ten Mile Rd, Southfield | 4 | 6 | Geared traction | FM | 2028-07-31 | 2961 | 5 | 14805 | 1710 | 16515 | 55.75 | 11.75 | 402.1 |
| M-1023 | Fairlane Office Park I &amp; II | Hubbard Dr, Dearborn | 3 | 8 | Geared traction | FM | 2028-07-31 | 3807 | 5 | 19035 | 1995 | 21030 | 70 | 7 | 1801.54 |
| M-1203 | Crooks Road Tech Center | Crooks Rd, Troy | 4 | 4 | Hydraulic | FM | 2026-12-31 | 1208 | 4 | 4832 | 0 | 4832 | 18 | 2.75 | 37.9 |
| M-1202 | Wayne Guild Hall | Second Ave, Detroit | 1 | 2 | Hydraulic | EL | 2026-10-31 | 421 | 5 | 2105 | 712.5 | 2817.5 | 9.25 | 2.5 | 0 |
| M-1036 | Riopelle Market Lofts | Riopelle St, Detroit | 2 | 2 | Freight | FM | 2026-10-31 | 911 | 5 | 4555 | 0 | 4555 | 19.75 | 0 | 161.25 |
| M-1227 | Conner Creek Logistics | Conner St, Detroit | 2 | 4 | Freight | EL | 2028-09-30 | 1115 | 5 | 5575 | 0 | 5575 | 23.25 | 1.75 | 0 |
| M-1072 | Schaefer Plaza | Schaefer Rd, Dearborn | 3 | 4 | Hydraulic | FM | 2028-08-31 | 1159 | 5 | 5795 | 0 | 5795 | 23.5 | 1.5 | 86.36 |
| M-1238 | Selden Medical Pavilion | Selden St, Detroit | 1 | 6 | Geared traction | FM24 | 2027-05-31 | 3498 | 5 | 17490 | 0 | 17490 | 55.75 | 6.75 | 1316.17 |
| M-1258 | Allen Park Elder Homes | Allen Rd, Allen Park | 3 | 4 | Hydraulic | FM | 2029-04-30 | 1189 | 5 | 5945 | 0 | 5945 | 24 | 0 | 314.01 |
| M-1205 | Third Avenue Student Housing | Third Ave, Detroit | 1 | 4 | Hydraulic | FM | 2028-01-31 | 1181 | 5 | 5905 | 1282.5 | 7187.5 | 24.75 | 4.5 | 51.9 |
| M-1119 | Trumbull Row Condominiums | Trumbull Ave, Detroit | 1 | 2 | Hydraulic | FM | 2029-01-31 | 597 | 5 | 2985 | 712.5 | 3697.5 | 11.75 | 2.5 | 51 |
| M-1079 | Milwaukee Junction Studios | E Milwaukee St, Detroit | 1 | 2 | Freight | EL | 2028-03-31 | 570 | 5 | 2850 | 0 | 2850 | 9.75 | 1.75 | 0 |
| M-1148 | New Center Professional Plaza | W Grand Blvd, Detroit | 1 | 7 | Geared traction | FM | 2028-02-29 | 3141 | 5 | 15705 | 498.75 | 16203.8 | 58.5 | 6.25 | 246.34 |
| M-1011 | Macomb Orthopedic Center | Garfield Rd, Clinton Twp | 2 | 4 | Hydraulic | FM24 | 2027-03-31 | 1432 | 5 | 7160 | 0 | 7160 | 29.25 | 0 | 172.36 |

… (29 more rows and more columns in the original file)

**Sheet: Missed after-hours**

| After-hours callbacks that were billable and never invoiced |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FM and EL contracts, weekday calls before 7:00 am or from 4:30 pm, weekends and holidays, coded C (covered) instead of B (billable). |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Contract | Building | Coverage | Call date | Call time | Hours | Amount to invoice \$ | Last day to invoice | Cause | Remark | Note |
| 26-0001 | M-1248 | Downriver Consolidated Schools | FM | 2026-01-02 | 21:55 | 1.5 | 427.5 | 2026-07-01 | CT | Board fault, reseated |   |
| 26-0002 | M-1080 | Northland Corporate Center | FM | 2026-01-03 | 08:51 | 2.75 | 783.75 | 2026-07-02 | NF | Running on arrival | No fault found; may be questioned |
| 26-0017 | M-1148 | New Center Professional Plaza | FM | 2026-01-06 | 23:16 | 2.25 | 641.25 | 2026-07-05 | BR | Brake adj |   |
| 26-0041 | M-1075 | Nine Mack Medical Offices | FM | 2026-01-11 | 13:59 | 1.75 | 498.75 | 2026-07-10 | HY | Oil overheating, reset |   |
| 26-0152 | M-1226 | Van Dyke Technical Campus | FM | 2026-01-31 | 14:24 | 2.25 | 641.25 | 2026-07-30 | DO | Reopening device dirty, cleaned |   |
| 26-0199 | M-1072 | Schaefer Plaza | FM | 2026-02-08 | 11:19 | 1.5 | 427.5 | 2026-08-07 | DO | Doors not closing 1st fl |   |
| 26-0228 | M-1079 | Milwaukee Junction Studios | EL | 2026-02-12 | 21:39 | 1.75 | 498.75 | 2026-08-11 | NF | Running on arrival | No fault found; may be questioned |
| 26-0276 | M-1160 | Islandview Senior Apartments | FM | 2026-02-22 | 10:45 | 1.75 | 498.75 | 2026-08-21 | DO | Replaced door rollers |   |
| 26-0285 | M-1031 | Hazel Crest Apartments | EL | 2026-02-23 | 16:48 | 3 | 855 | 2026-08-22 | CM | Phone battery replaced |   |
| 26-0286 | M-1253 | Hoover Road Business Park | FM | 2026-02-23 | 20:50 | 2.5 | 712.5 | 2026-08-22 | HY | Valve sticking, cleaned |   |
| 26-0305 | M-1245 | Farmington Road Offices | FM | 2026-02-26 | 18:26 | 3 | 855 | 2026-08-25 | DO | Adj door operator, rtn to svc |   |
| 26-0342 | M-1160 | Islandview Senior Apartments | FM | 2026-03-04 | 22:58 | 2.25 | 641.25 | 2026-08-31 | DO | Reopening device dirty, cleaned |   |
| 26-0350 | M-1148 | New Center Professional Plaza | FM | 2026-03-05 | 20:23 | 2.25 | 641.25 | 2026-09-01 | NF | Running on arrival | No fault found; may be questioned |
| 26-0377 | M-1253 | Hoover Road Business Park | FM | 2026-03-10 | 19:55 | 2 | 570 | 2026-09-06 | NF | Running on arrival | No fault found; may be questioned |
| 26-0388 | M-1190 | Harmonie Flats | FM | 2026-03-12 | 22:49 | 2.75 | 783.75 | 2026-09-08 | CT | Intermittent fault, could not repeat |   |
| 26-0395 | M-1095 | Griswold Exchange Building | FM | 2026-03-13 | 16:31 | 2.75 | 783.75 | 2026-09-09 | PW | Bldg power out, reset |   |
| 26-0396 | M-1053 | Inkster Gardens Co-op | EL | 2026-03-13 | 21:52 | 2 | 570 | 2026-09-09 | CM | Phone battery replaced |   |
| 26-0397 | M-1085 | Piquette Commerce Building | FM | 2026-03-15 | 14:26 | 3 | 855 | 2026-09-11 | DO | Gibs worn, replaced |   |
| 26-0413 | M-1214 | Schoenherr Senior Village | FM | 2026-03-17 | 17:44 | 2.75 | 783.75 | 2026-09-13 | LV | Misleveling 2nd fl, adj |   |
| 26-0435 | M-1078 | Big Beaver Financial Center | FM | 2026-03-21 | 15:53 | 3 | 855 | 2026-09-17 | DO | Doors not closing 1st fl |   |
| 26-0436 | M-1140 | Gratiot Cold Storage | EL | 2026-03-23 | 06:58 | 1.5 | 427.5 | 2026-09-19 | DO | Doors not closing 1st fl |   |
| 26-0445 | M-1253 | Hoover Road Business Park | FM | 2026-03-23 | 17:40 | 1.5 | 427.5 | 2026-09-19 | HY | Oil overheating, reset |   |
| 26-0472 | M-1062 | Ten Mile Executive Offices | FM | 2026-03-26 | 17:44 | 2.75 | 783.75 | 2026-09-22 | NF | Running on arrival | No fault found; may be questioned |
| 26-0480 | M-1078 | Big Beaver Financial Center | FM | 2026-03-27 | 17:33 | 1.75 | 498.75 | 2026-09-23 | NF | Running on arrival | No fault found; may be questioned |
| 26-0492 | M-1085 | Piquette Commerce Building | FM | 2026-03-30 | 16:44 | 1.75 | 498.75 | 2026-09-26 | CM | Car phone line dead, advised owner |   |
| 26-0493 | M-1181 | Fort &amp; Third Offices | FM | 2026-03-30 | 18:06 | 1.5 | 427.5 | 2026-09-26 | NF | Running on arrival | No fault found; may be questioned |
| 26-0510 | M-1248 | Downriver Consolidated Schools | FM | 2026-04-01 | 06:21 | 1.5 | 427.5 | 2026-09-28 | HY | Valve sticking, cleaned |   |
| 26-0524 | M-1047 | Trenton Harbor House | FM | 2026-04-03 | 22:24 | 2 | 570 | 2026-09-30 | HY | Low oil, added |   |
| 26-0534 | M-1224 | Brush Street Lofts | FM | 2026-04-06 | 18:25 | 1.5 | 427.5 | 2026-10-03 | DO | Door clutch out of adj |   |
| 26-0555 | M-1203 | Crooks Road Tech Center | FM | 2026-04-10 | 06:17 | 2.75 | 783.75 | 2026-10-07 | PW | Bldg power out, reset | Customer left April 30 |
| 26-0604 | M-1041 | Redford Towers | FM | 2026-04-18 | 22:56 | 2 | 570 | 2026-10-15 | CM | Phone battery replaced |   |
| 26-0650 | M-1037 | Grandmont Community Clinic | FM | 2026-04-27 | 21:59 | 1.75 | 498.75 | 2026-10-24 | LV | Leveling switch replaced |   |
| 26-0665 | M-1041 | Redford Towers | FM | 2026-04-29 | 18:56 | 2 | 570 | 2026-10-26 | CT | Board fault, reseated |   |
| 26-0683 | M-1160 | Islandview Senior Apartments | FM | 2026-05-02 | 11:57 | 1.5 | 427.5 | 2026-10-29 | NF | Running on arrival, no fault found | No fault found; may be questioned |
| 26-0693 | M-1166 | Blue Water Bank Building | FM | 2026-05-04 | 21:15 | 4.25 | 1211.25 | 2026-10-31 | CM | Car phone line dead, advised owner |   |
| 26-0694 | M-1078 | Big Beaver Financial Center | FM | 2026-05-04 | 22:15 | 1.75 | 498.75 | 2026-10-31 | CT | Board fault, reseated |   |
| 26-0762 | M-1075 | Nine Mack Medical Offices | FM | 2026-05-15 | 05:09 | 2.5 | 712.5 | 2026-11-11 | CT | Intermittent fault, could not repeat |   |
| 26-0806 | M-1227 | Conner Creek Logistics | EL | 2026-05-21 | 20:02 | 1.75 | 498.75 | 2026-11-17 | NF | Running on arrival, no fault found | No fault found; may be questioned |
| 26-0812 | M-1181 | Fort &amp; Third Offices | FM | 2026-05-23 | 10:28 | 2 | 570 | 2026-11-19 | LV | Misleveling 2nd fl, adj |   |
| 26-0813 | M-1131 | Southgate Professional Center | FM | 2026-05-23 | 12:39 | 2.25 | 641.25 | 2026-11-19 | DO | Door clutch out of adj |   |
| 26-0816 | M-1183 | Pine Grove Assisted Living | FM | 2026-05-24 | 16:45 | 3.75 | 1068.75 | 2026-11-20 | DO | Replaced door rollers |   |
| 26-0823 | M-1062 | Ten Mile Executive Offices | FM | 2026-05-26 | 19:17 | 3 | 855 | 2026-11-22 | DO | Adj door operator, rtn to svc |   |
| 26-0843 | M-1073 | Ferndale Lofts on Nine | FM | 2026-05-28 | 19:03 | 1.5 | 427.5 | 2026-11-24 | DO | Gibs worn, replaced |   |
| 43 calls |   |   |   |   |   | 95.25 | 27146.2 |   |   |   |   |
|   |   | Missed amount found by the test on the Tickets tab |   |   |   |   | 27146.2 |   |   |   |   |
|   |   | Difference (should be zero) |   |   |   |   | 0 |   |   |   |   |
|   |   | Billable calls that were invoiced |   |   |   |   | 40 |   |   |   |   |
|   |   | Share of billable calls missed |   |   |   |   | 0.5181 |   |   |   |   |
|   |   | No-fault calls in the list \$ |   |   |   |   | 5130 |   |   |   |   |
|   |   | Calls at Crooks Road, which has left \$ |   |   |   |   | 783.75 |   |   |   |   |
|   |   | Calls at the two Port Huron buildings \$ |   |   |   |   | 2280 |   |   |   |   |

**Sheet: Missed adjustments**

| January price adjustments that were not applied |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Active contracts marked Jan 1 whose last adjustment was January 2024 or January 2025. |   |   |   |   |   |   |   |   |   |   |   |
| Contract | Building | Monthly billing \$ | Last adjusted | Contract start | Catch-up % | New monthly \$ | Increase per month \$ | Aug–Dec 2026 \$ | Full year \$ | Not collected Jan–May 2026 \$ | Note |
| M-1019 | Evergreen Medical Arts | 1793 | 2024-01-01 | 2009-07-01 | 0.0764 | 1929.99 | 136.985 | 684.926 | 1643.82 | 684.926 |   |
| M-1081 | Bagley Street Hotel | 1451 | 2024-01-01 | 2012-12-01 | 0.0764 | 1561.86 | 110.856 | 554.282 | 1330.28 | 554.282 | Renewal price follows Dec 1. |
| M-1146 | Shelby &amp; Lafayette Garage | 1393 | 2024-01-01 | 2016-07-01 | 0.0764 | 1499.43 | 106.425 | 532.126 | 1277.1 | 532.126 |   |
| M-1166 | Blue Water Bank Building | 537 | 2024-01-01 | 2019-01-01 | 0.0764 | 578.027 | 41.0268 | 205.134 | 492.322 | 205.134 | Full-year value drops out if the contract ends Dec 31. |
| M-1214 | Schoenherr Senior Village | 1853 | 2024-01-01 | 2022-07-01 | 0.0764 | 1994.57 | 141.569 | 707.846 | 1698.83 | 707.846 |   |
| M-1011 | Macomb Orthopedic Center | 1432 | 2025-01-01 | 2009-04-01 | 0.04 | 1489.28 | 57.28 | 286.4 | 687.36 | 286.4 |   |
| M-1022 | Auburn Hills Training Institute | 1607 | 2025-01-01 | 2009-07-01 | 0.04 | 1671.28 | 64.28 | 321.4 | 771.36 | 321.4 |   |
| M-1023 | Fairlane Office Park I &amp; II | 3807 | 2025-01-01 | 2009-08-01 | 0.04 | 3959.28 | 152.28 | 761.4 | 1827.36 | 761.4 |   |
| M-1041 | Redford Towers | 1893 | 2025-01-01 | 2010-11-01 | 0.04 | 1968.72 | 75.72 | 378.6 | 908.64 | 378.6 | Renews Nov 1 at the adjusted price. 48% margin. |
| M-1062 | Ten Mile Executive Offices | 2961 | 2025-01-01 | 2011-08-01 | 0.04 | 3079.44 | 118.44 | 592.2 | 1421.28 | 592.2 |   |
| M-1072 | Schaefer Plaza | 1159 | 2025-01-01 | 2011-09-01 | 0.04 | 1205.36 | 46.36 | 231.8 | 556.32 | 231.8 |   |
| M-1078 | Big Beaver Financial Center | 3604 | 2025-01-01 | 2012-03-01 | 0.04 | 3748.16 | 144.16 | 720.8 | 1729.92 | 720.8 |   |
| M-1095 | Griswold Exchange Building | 3705 | 2025-01-01 | 2013-05-01 | 0.04 | 3853.2 | 148.2 | 741 | 1778.4 | 741 |   |
| M-1140 | Gratiot Cold Storage | 1129 | 2025-01-01 | 2015-04-01 | 0.04 | 1174.16 | 45.16 | 225.8 | 541.92 | 225.8 |   |
| M-1148 | New Center Professional Plaza | 3141 | 2025-01-01 | 2017-03-01 | 0.04 | 3266.64 | 125.64 | 628.2 | 1507.68 | 628.2 |   |
| M-1155 | Jefferson Shores Condominiums | 2081 | 2025-01-01 | 2017-11-01 | 0.04 | 2164.24 | 83.24 | 416.2 | 998.88 | 416.2 | Same letter as the renewal offer, if the board approves it. |
| M-1167 | Royal Oak Garage No. 2 | 669 | 2025-01-01 | 2019-06-01 | 0.04 | 695.76 | 26.76 | 133.8 | 321.12 | 133.8 |   |
| M-1183 | Pine Grove Assisted Living | 574 | 2025-01-01 | 2020-01-01 | 0.04 | 596.96 | 22.96 | 114.8 | 275.52 | 114.8 | Full-year value drops out if the contract ends Dec 31. |
| M-1192 | Parkview Towers East | 3359 | 2025-01-01 | 2020-04-01 | 0.04 | 3493.36 | 134.36 | 671.8 | 1612.32 | 671.8 |   |
| M-1200 | Larned Street Garage | 1760 | 2025-01-01 | 2020-08-01 | 0.04 | 1830.4 | 70.4 | 352 | 844.8 | 352 |   |
| M-1245 | Farmington Road Offices | 1587 | 2025-01-01 | 2023-06-01 | 0.04 | 1650.48 | 63.48 | 317.4 | 761.76 | 317.4 |   |
| M-1249 | Halsted Offices | 1518 | 2025-01-01 | 2023-11-01 | 0.04 | 1578.72 | 60.72 | 303.6 | 728.64 | 303.6 |   |
| M-1253 | Hoover Road Business Park | 1423 | 2025-01-01 | 2024-03-01 | 0.04 | 1479.92 | 56.92 | 284.6 | 683.04 | 284.6 | The list shows an adjustment in Jan 2025, before the first was due (Jan 2026). Samuel to check before the notice goes. |
| 23 contracts |   | 44436 |   |   |   | 46469.2 | 2033.22 | 10166.1 | 24398.7 | 10166.1 |   |
|   | Merriman Airport Inn, Jan–Mar (ended) |   |   |   |   |   |   |   |   | 165.24 |   |
|   | Crooks Road Tech Center, Jan–Apr (ended) |   |   |   |   |   |   |   |   | 193.28 |   |
|   | Not collected January–May, all contracts |   |   |   |   |   |   |   |   | 10524.6 |   |
| The contracts allow a late adjustment only going forward, so the January–May amount cannot be recovered. Notices must arrive by July 2 to take effect August 1. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Repairs**

| Repairs proposed in Will's June 11 notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Savings are ticket hours at cost plus parts on the calls the repair should prevent. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Repair | Calls it targets | Calls Jan–May | Cost of those calls \$ | Share prevented | Calls prevented per year | Saved in a full year \$ | Saved Aug–Dec 2026 \$ | Repair cost \$ | Net 2026 \$ | Payback, years | Regular hours freed per year | After-hours invoices no longer raised, full year \$ | Contract | Decision |
| Jefferson Shores: door operators, cars 1 and 2 | Door | 22 | 6661.26 | 0.6667 | 35.2 | 10658 | 4440.84 | 18800 | -14359.2 | 1.7639 | 42 | 0 | M-1155 | Do. Needs the board's vote: over \$15,000 on one building. |
| Islandview: detectors, rollers, gibs, all 3 cars | Door | 11 | 2939.2 | 0.6667 | 17.6 | 4702.71 | 1959.46 | 6450 | -4490.54 | 1.3715 | 30 | 1824 | M-1160 | Do, once they accept the renewal price. President's approval. |
| Downriver Schools: valve rebuilds, units 3 and 7 | Hydraulic | 10 | 2263.57 | 0.75 | 18 | 4074.42 | 1697.67 | 7900 | -6202.33 | 1.9389 | 30.15 | 769.5 | M-1248 | Do. President's approval. Unit 7 had new seals April 15 and one hydraulic call since, so Will confirms unit 7 before ordering it. |
| The three repairs recommended |   | 43 | 11864 |   | 70.8 | 19435.1 | 8097.97 | 33150 | -25052 | 1.7057 | 102.15 | 2593.5 |   |   |
| Not recommended as our spending |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outer Drive Medical: controller boards, cars 2 and 4 | Controller | 6 | 1485.74 | 0.5 | 7.2 | 1782.89 | 742.87 | 14500 | -13757.1 | 8.1329 | 12.6 | 0 | M-1145 | Don't do. Payback is about eight years on a building already earning 52%. |
| Gratiot Cold Storage: freight doors | Door | 10 | 2211.25 | 0.6667 | 16 | 3538 | 1474.17 | 11200 | -9725.83 | 3.1656 | 21.6 | 2622 | M-1140 | Quote to the customer. EL contract, so repairs are theirs to buy. Not our spending. |
| Gratiot quote |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price at the Repair department's margin this year |   |   | 15000 |   |   |   |   |   |   |   |   |   |   |   |
| Margin to the Repair department if they buy |   |   | 3800 |   |   |   |   |   |   |   |   |   |   |   |
| Savings are at cost rates, so they include regular mechanic hours. Column M is subtracted in Action value so it is not counted twice. Outer Drive and Gratiot are shown for completeness and are in no total. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overtime hours prevented, January–May basis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jefferson, Islandview and Downriver |   |   |   |   |   |   |   | 18.7917 |   |   |   |   |   |   |

**Sheet: Renewals**

| What the weak contracts need to charge |   |   |   |   |   |
|---|---|---|---|---|---|
| Forward cost is this year's visits and callbacks annualized, less repair savings, plus an allowance for large covered repairs. |   |   |   |   |   |
| \$ a year unless stated | Jefferson Shores | Islandview | Bagley Street Hotel | Blue Water Bank | Pine Grove |
| Units | 4 | 3 | 4 | 2 | 2 |
| Coverage | FM24 | FM | FM24 | FM | FM |
| Monthly price now | 2081 | 942 | 1451 | 537 | 574 |
| Monthly price after the August 1 adjustment | 2164.24 | 942 | 1561.86 | 578.027 | 596.96 |
| Visits and callbacks at this year's pace | 30188.3 | 13836.9 | 14034.8 | 9574.9 | 7679.21 |
| Less repair savings | -10658 | -4702.71 | 0 | 0 | 0 |
| Plus allowance for large covered repairs | 1508.35 | 1131.26 | 1508.35 | 754.173 | 754.173 |
| Forward cost | 21038.7 | 10265.4 | 15543.1 | 10329.1 | 8433.38 |
| After-hours invoices expected | 0 | 1938 | 0 | 2907 | 2565 |
| Monthly price that reaches the 35% floor | 2697.26 | 1154.58 | 1992.71 | 1081.99 | 867.453 |
| What similar buildings pay, per unit per month | 569.792 | 311.202 | 569.792 | 311.202 | 311.202 |
| Same, for this building | 2279.17 | 933.606 | 2279.17 | 622.404 | 622.404 |
| PROPOSED MONTHLY PRICE | 2300 | 1155 | 2000 | 1085 | 870 |
| Proposed price per unit | 575 | 385 | 500 | 542.5 | 435 |
| Increase over the price now | 0.1052 | 0.2261 | 0.3784 | 1.0205 | 0.5157 |
| Contract margin % at the proposed price | 0.2377 | 0.3502 | 0.3524 | 0.3515 | 0.3515 |
| Contract margin % at the August 1 price | 0.1899 | 0.2248 | 0.1707 | -0.0493 | 0.1331 |
| Annual billing at the proposed price | 27600 | 13860 | 24000 | 13020 | 10440 |
| Annual billing now | 24972 | 11304 | 17412 | 6444 | 6888 |
| Full-year value over the August 1 price | 1629.12 | 2556 | 5257.72 | 6083.68 | 3276.48 |
| Months at the new price in 2026 | 2 | 3 | 1 | 0 | 0 |
| Value in 2026 | 271.52 | 639 | 438.144 | 0 | 0 |
| Term ends | 2026-10-31 | 2026-09-30 | 2026-11-30 | 2026-12-31 | 2026-12-31 |
| Last day for our notice | 2026-08-02 | 2026-07-02 | 2026-09-01 | 2026-10-02 | 2026-10-02 |
| Who decides | Board (over \$20,000) | President | President | President | President |
| •  Jefferson Shores: \$2,300 matches what similar buildings pay but stays under the 35% floor, so it needs the board's exception. The floor price is in row 14. |   |   |   |   |   |
| •  Islandview: \$1,155 reaches the floor but is above what similar buildings pay, so they may leave. Nothing is spent on repairs there until they accept. |   |   |   |   |   |
| •  Bagley Street Hotel: \$2,000 reaches the floor and is still below what similar buildings pay. |   |   |   |   |   |
| •  Port Huron: the proposed prices reach the floor. I expect both to leave for the local company, so Action value counts the exit and not the new price. |   |   |   |   |   |
| •  Similar buildings means the same equipment type and coverage, with the six weakest buildings left out. |   |   |   |   |   |
| Jefferson Shores: what rides on it |   |   |   |   |   |
| Modernization proposal | 612000 |   |   |   |   |
| Modernization margin % this year | 0.2005 |   |   |   |   |
| Margin on the proposal at that rate | 122685 |   |   |   |   |
| Door operators, cars 1 and 2 | 18800 |   |   |   |   |
| Saved August–October | -2664.5 |   |   |   |   |
| Not yet earned back if they leave October 31 | 16135.5 |   |   |   |   |
| Annual billing lost if they leave | 24972 |   |   |   |   |
| This year's contract margin % before large repairs | -0.2089 |   |   |   |   |
| Contract margin % at the floor price, rounded to \$2,700 | 0.3507 |   |   |   |   |
| Increase at \$2,700 | 0.2975 |   |   |   |   |

**Sheet: Action value**

| What each change is worth |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Valued at the board's cost rates. The two right-hand columns show how much reaches the P&amp;L, because we are not cutting mechanic hours. |   |   |   |   |   |   |   |   |   |   |   |
| Change | One-time cost \$ | Rest of 2026 before cost \$ | Rest of 2026 net \$ | Full year \$ | Regular hours freed, full year | Value of those hours \$ | Rest of 2026 reaching the P&amp;L \$ | Full year reaching the P&amp;L \$ | Who | By | How it is figured |
| 1. Invoice the 43 missed after-hours calls | 0 | 27146.2 | 27146.2 | 0 | 0 | 0 | 27146.2 | 0 | Samuel Aguilar | June 26 | One time. 95.25 hours × \$285 |
| 2. Invoice every after-hours call from now on | 0 | 35826.9 | 35826.9 | 55204.5 | 0 | 0 | 35826.9 | 55204.5 | Samuel Aguilar | June 22 | Jan–May pace of missed calls. Leaves out Crooks Road, calls the repairs prevent and, in the full year, Port Huron |
| 3. Apply the missed January adjustments | 0 | 10166.1 | 10166.1 | 23630.8 | 0 | 0 | 10166.1 | 23630.8 | Samuel Aguilar | Notices June 30; effective Aug 1 | 23 contracts. Full year leaves out Port Huron |
| 4. Jefferson Shores door operators | 18800 | 4440.84 | -14359.2 | 10658 | 42 | 4053 | -16047.9 | 6605.01 | Will Long | July 31 | Repairs tab. Board vote |
| 5. Islandview door repairs | 6450 | 1959.46 | -4490.54 | 4702.71 | 30 | 2895 | -5696.79 | 1807.71 | Will Long | July 31, if they accept | Repairs tab |
| 6. Downriver Schools valve rebuilds | 7900 | 1697.67 | -6202.33 | 4074.42 | 30.15 | 2909.47 | -7414.61 | 1164.94 | Will Long | July 31 | Repairs tab |
| 7. Jefferson Shores renewal at \$2,300 | 0 | 271.52 | 271.52 | 1629.12 | 0 | 0 | 271.52 | 1629.12 | Vikram Rahman, Melissa | Offer by July 10; starts Nov 1 | Over the August 1 price. Board vote |
| 8. Islandview renewal at \$1,155 | 0 | 639 | 639 | 2556 | 0 | 0 | 639 | 2556 | Vikram Rahman, Melissa | Notice by June 26; starts Oct 1 | If they accept |
| 9. Bagley Street Hotel renewal at \$2,000 | 0 | 438.144 | 438.144 | 5257.72 | 0 | 0 | 438.144 | 5257.72 | Vikram Rahman, Melissa | Notice by Aug 14; starts Dec 1 | Over the August 1 price, if they accept |
| 10. Port Huron: floor price or a clean exit | 0 | 0 | 0 | 3922.1 | 138 | 13317 | 0 | -9394.9 | Melissa | Notice by Aug 31; ends Dec 31 | Assumes both leave: today's contract loss stops. The P&amp;L loses until the hours are reused |
| Total | 33150 | 82585.9 | 49435.9 | 111635 | 240.15 | 23174.5 | 45328.6 | 88460.9 |   |   |   |
| Not counted: a Gratiot Cold Storage freight door sale, new contracts, the January 2027 adjustment, or any recovery from the two customers who left before their terms ended. |   |   |   |   |   |   |   |   |   |   |   |
| Port Huron detail |   |   |   |   |   |   |   |   |   |   |   |
| Annual billing given up |   |   |   | 13332 |   |   |   |   |   |   |   |
| Hours per unit per year across all contracts |   |   |   | 18.79 |   |   |   |   |   |   |   |
| Hours the 7 unsigned units would need |   |   |   | 131.53 |   |   |   |   |   |   |   |
| Billing those 7 units would bring at our average price |   |   |   | 32846.1 |   |   |   |   |   |   |   |

**Sheet: Outlook**

| Where 2026 finishes |   |   |   |   |
|---|---|---|---|---|
| January–May actual plus June–December estimates. |   |   |   |   |
| \$ | January–May actual | June–December | Full year 2026 | How June–December is figured |
| Contract billing | 562626 | 782831 | 1345457 | May billing, no new contracts |
| After-hours invoiced | 25650 | 35910 | 61560 | January–May pace |
| Maintenance revenue | 588276 | 818741 | 1407017 |   |
| Regular mechanic labor | 311888 | 475600 | 787488 | Plan for the rest of the year, full crew |
| Overtime | 44556 | 58783.9 | 103340 | January–May pace without the Saturday visits that covered the leave |
| Parts | 45204.8 | 63286.7 | 108491 | January–May pace |
| Vehicles and fuel | 22360 | 31304 | 53664 | January–May pace |
| Maintenance gross margin, nothing changed | 164267 | 189766 | 354034 |   |
| Gross margin % | 0.2792 | 0.2318 | 0.2516 |   |
| Changes: new revenue | 0 | 74487.9 | 74487.9 | Action value lines 1–3 and 7–9 |
| Changes: cost saved, less repair spending | 0 | -29159.3 | -29159.3 | Action value lines 4–6, without regular hours |
| Maintenance gross margin with the changes | 164267 | 235095 | 399362 |   |
| Gross margin % | 0.2792 | 0.2632 | 0.2696 |   |
| Repair gross margin | 198986 | 287000 | 485986 | Plan |
| Modernization gross margin | 400730 | 525000 | 925730 | Plan |
| Overhead | 486090 | 682400 | 1168490 | Plan |
| Operating income, nothing changed | 277893 | 319366 | 597260 |   |
| Operating income with the changes | 277893 | 364695 | 642588 |   |
| Plan for the year |   |   | 681500 |   |
| With the changes, over / (under) plan |   |   | -38911.8 |   |
| If Modernization keeps beating plan at its January–May pace |   |   | 692610 | Adds 7/5 of the January–May amount over plan |
| A full year at this pace, full crew | Nothing changed | With the changes |   |   |
| Maintenance revenue | 1403556 | 1,478,502.18 |   |   |
| Maintenance gross margin | 325314 | 413775 |   |   |
| Gross margin % | 0.2318 | 0.2799 |   |   |
| Margin needed for 32% | 449138 | 473121 |   |   |
| Still short of 32% | 123824 | 59345.9 |   |   |

**Sheet: Assumptions**

| Rates, dates and judgments |   |   |   |
|---|---|---|---|
| Blue cells can be changed. |   |   |   |
| Name used in formulas | Value | What it is | Source or reason |
| Rate\_Regular | 96.5 | Mechanic, regular hour (\$) | Cost rates tab, May financials |
| Rate\_Overtime | 158 | Mechanic, overtime hour (\$) | Cost rates tab, May financials |
| Rate\_Billable | 285 | Billable after-hours callback, per ticket hour (\$) | Contract terms |
| Day\_Start | 07:00 | Regular hours begin (Monday–Friday) | Contract terms |
| Day\_End | 16:30 | Regular hours end | Contract terms |
| Holiday\_1 | 2026-05-25 | Memorial Day, treated as after-hours | Contract terms: evenings, weekends and holidays. No other weekday holiday affects the test |
| Invoice\_Window | 180 | Days allowed to invoice an after-hours call | Contract terms |
| Notice\_Days | 90 | Days' notice before a term ends | Contract terms |
| Adj\_2025 | 0.035 | January 2025 adjustment | Contract terms |
| Adj\_2026 | 0.04 | January 2026 adjustment | Contract terms |
| Margin\_Floor | 0.35 | Contract margin floor at renewal | Board guidelines |
| Months\_YTD | 5 | Months in the record (January–May) |   |
| Months\_JunDec | 7 | Months June–December | Used for after-hours billing. June calls are still inside the 180 days |
| Months\_AugDec | 5 | Months August–December | Adjustments start August 1 (30 days' notice, first of a month); repairs finish by July 31 |
| Repair\_Allowance | 377.087 | Allowance for large covered repairs, per unit per year (\$) | This year's covered repairs (type CR) averaged over all full-maintenance units. Used only to set renewal prices |
| Pipeline\_Units | 7 | Units in Melissa's two unsigned prospects | Will's notes |
| Judgments |   |   |   |
| •  Repair call reductions are Will's estimates: two-thirds of door calls, three-quarters of hydraulic calls, half of controller calls. |   |   |   |
| •  Repair costs are charged to Maintenance in 2026. Will's prices are all in: parts and our own repair crew. |   |   |   |
| •  Missed calls are counted at full contract value. No discount is taken for customers who dispute or don't pay. |   |   |   |
| •  Customers on new renewal prices are assumed to accept, except Port Huron, where the value shown assumes both leave on December 31. |   |   |   |
| •  Regular mechanic hours saved do not reduce payroll, because we hold four route mechanics. They are shown apart from money that reaches the P&amp;L. |   |   |   |

**Sheet: Hours**

| Paid maintenance hours, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From payroll. Regular hours include holiday, PTO and training. |   |   |   |   |   |   |
| Month | Route mechanics and loan crew | Regular hours paid | of which holiday / PTO | of which training / safety | Overtime hours paid | Regular hours not on a ticket |
| Jan | All | 704 | 64 | 24 | 47.75 | 195 |
| Feb | All | 544 | 16 | 8 | 53.5 | 84.5 |
| Mar | All | 608 | 0 | 18 | 76 | 127.75 |
| Apr | All | 704 | 32 | 8 | 36 | 181 |
| May | All | 672 | 64 | 24 | 68.75 | 126.25 |
| Total |   | 3232 | 176 | 82 | 282 | 714.5 |
| One route mechanic was on leave February 9 – March 20, not paid from this payroll. Modernization lent 48 hours. Payroll by mechanic is in Samuel's file. |   |   |   |   |   |   |

… (1 more sheets in the original file: Tickets)

## Operating\_Review\_Jan-May\_2026.docx

[Open the file](output/Operating_Review_Jan-May_2026.docx) · Word document, 85 KB

**To:** Board of Directors **From:** Vikram Rahman, President **For:** Board meeting, Thursday, June 18, 2026

The company is \$5,293 ahead of plan on operating income through May, but only because Modernization is \$35,730 ahead. **Maintenance is \$33,733 behind.** It earned 27.9% of revenue against your 32% target.

**Two things explain most of it.** First, we did not charge what our contracts allow: 43 after-hours calls were never invoiced (\$27,146), and January price adjustments were missed (\$10,525 through May). Second, six buildings with 24 of our 286 units lost \$7,878 between them and made a quarter of all callbacks.

I propose ten changes. They are worth about \$49,400 over the rest of 2026, after \$33,150 of repairs, and about \$111,600 in a full year. They will not get maintenance to 32% this year. I expect about 27%.

**I need two votes, both on Jefferson Shores (last section):** \$18,800 for new door operators, and a renewal offer at \$2,300 a month, which is below your 35% margin floor.

#### The six objectives

| **Objective**                   | **2026 target** | **Jan–May**                        | **Status** | **Where it is heading**                                                                                               |
|---------------------------------|-----------------|------------------------------------|------------|-----------------------------------------------------------------------------------------------------------------------|
| 1\. Operating income            | \$681,500       | \$277,893 (plan to date \$272,600) | At risk    | About \$643,000 with these changes if the other departments hit plan; about \$693,000 if Modernization keeps its pace |
| 2\. Maintenance gross margin    | 32%             | 27.9%                              | Behind     | About 27% for 2026; 25% if we change nothing                                                                          |
| 3\. Callbacks per unit per year | 2.4 or fewer    | 2.9                                | Behind     | About 2.6 in a full year with the changes. Without the six buildings it is already 2.3                                |
| 4\. PM visits done in month due | 95%             | 93.2%                              | Behind     | 97.9% in April and May. About 96% for the year at that rate                                                           |
| 5\. Overtime share of hours     | 6% or less      | 8.0%                               | Behind     | About 6.4% in a full year with the changes                                                                            |
| 6\. Units under contract        | 299 at Dec 31   | 286                                | Behind     | Two unsigned prospects would add 7. The four Port Huron units may leave December 31                                   |

19 of the 33 late or missed PM visits were on Route 3, where a mechanic was on leave from February 9 to March 20. We protected callbacks and let visits slide. The route has been at full strength since March 23. On units, we added 7 and lost 8: Merriman Airport Inn and Crooks Road Tech Center went to a national company on price. Both left before their December 31 term dates, so I will check whether they owe us anything. I have counted nothing for it.

#### Why maintenance isn’t earning what we hoped

**Maintenance gross margin, January–May: plan to actual**

(picture: Waterfall chart from planned maintenance gross margin of \$198,000 to actual of \$164,267.)

- **After-hours calls.** On most contracts, calls on evenings, weekends and holidays are billable at \$285 an hour. We had 83 of them and invoiced 40. The office sets the billing code the next day, and nobody checks it against the contract and the time of the call. We have 180 days to invoice, so the oldest call expires July 1.

- **Price adjustments.** Twenty-three active contracts did not get their January 2026 increase, and five of those missed 2025 as well. We can apply them from now on but cannot go back for what we missed.

- **Overtime and parts.** Nearly all overtime is after-hours callbacks, and Jefferson Shores alone took 33 of the 282 hours. Parts include two large one-time repairs, at Crocker Landing (\$5,480) and Parkview Towers East (\$3,860).

- **The leave made us look better than we are.** It saved \$18,512 of payroll. Without it the margin would have been about 25%, which is close to where April and May came in.

With both billing misses corrected, January–May would have shown 32.3%, or about 30% without help from the leave.

#### Which buildings are behind it

| **Building**               | **Units** | **Revenue**   | **Contract margin** | **Margin %** | **Callbacks per unit/yr** | **What is behind it**                                                        |
|----------------------------|-----------|---------------|---------------------|--------------|---------------------------|------------------------------------------------------------------------------|
| Jefferson Shores           | 4         | \$10,405      | –\$5,360            | –52%         | 20.4                      | 22 of 34 callbacks are doors on cars 1 and 2, covered around the clock       |
| Islandview Senior Apts     | 3         | \$4,710       | –\$2,081            | –44%         | 12.8                      | 11 of 16 callbacks are doors                                                 |
| Blue Water Bank            | 2         | \$2,685       | –\$1,305            | –49%         | 3.6                       | Over an hour’s drive each way for two units                                  |
| Pine Grove Assisted Living | 2         | \$2,870       | –\$330              | –11%         | 2.4                       | Same drive, two units                                                        |
| Bagley Street Hotel        | 4         | \$7,255       | –\$285              | –4%          | 6.0                       | \$363 a unit; similar buildings pay \$558 to \$583                           |
| Downriver Schools          | 9         | \$13,616      | \$1,483             | 11%          | 6.1                       | Fixed price to June 2028; 10 of 23 callbacks are hydraulic, on units 3 and 7 |
| **The six together**       | **24**    | **\$41,541**  | **–\$7,878**        | **–19%**     | **8.8**                   |                                                                              |
| **All other contracts**    | **262**   | **\$546,735** | **\$288,352**       | **53%**      | **2.3**                   | **Dollars include the two that left**                                        |

This is contract margin as your guidelines define it, before vehicles, paid time off, training and time not on a ticket. **Crocker Landing also shows a loss (–25%), but leave it alone.** We rebuilt a pump motor in March, and it has had no callbacks all year. Six more contracts sit under 35%. Three clear it once their missed calls are invoiced, and Evergreen Medical was at 51% before a single repair. That leaves Gratiot Cold Storage (25%), where the doors are the customer’s to fix, and Oak Park Community Homes (33%), which I am watching. All 77 are in the workbook.

#### What I want to change

| **Change**                                        | **One-time cost** | **Rest of 2026, after cost** | **Full year** | **Who**         | **By when**                      |
|---------------------------------------------------|-------------------|------------------------------|---------------|-----------------|----------------------------------|
| 1\. Invoice the 43 missed calls                   | –                 | \$27,146                     | –             | Samuel          | All out by June 26               |
| 2\. Invoice every after-hours call from now on    | –                 | \$35,827                     | \$55,205      | Samuel          | June 22                          |
| 3\. Apply the missed price adjustments            | –                 | \$10,166                     | \$23,631      | Samuel          | Notices June 30; effective Aug 1 |
| 4\. Jefferson Shores: door operators **(vote)**   | \$18,800          | –\$14,359                    | \$10,658      | Will            | July 31                          |
| 5\. Islandview: door repairs, 3 cars              | \$6,450           | –\$4,491                     | \$4,703       | Will            | July 31, if they accept          |
| 6\. Downriver Schools: valves, units 3 and 7      | \$7,900           | –\$6,202                     | \$4,074       | Will            | July 31                          |
| 7\. Jefferson Shores: renew at \$2,300 **(vote)** | –                 | \$272                        | \$1,629       | Vikram, Melissa | Offer by July 10; starts Nov 1   |
| 8\. Islandview: renew at \$1,155, from \$942      | –                 | \$639                        | \$2,556       | Vikram, Melissa | Notice by June 26; starts Oct 1  |
| 9\. Bagley: renew at \$2,000, from \$1,451        | –                 | \$438                        | \$5,258       | Vikram, Melissa | Notice by Aug 14; starts Dec 1   |
| 10\. Port Huron: full price or a friendly exit    | –                 | –                            | \$3,922       | Melissa         | Notice by Aug 31; ends Dec 31    |
| **Total**                                         | **\$33,150**      | **\$49,436**                 | **\$111,635** |                 |                                  |

**How much reaches the P&L.** These values use your cost rates, so they count mechanic time saved. We are not cutting mechanics, so about \$23,200 of the full-year figure (240 hours) becomes money only when we put those hours to other work. The rest, about \$88,500 in a full year and \$45,300 in 2026, goes straight to operating income. I have assumed customers pay the late invoices and accept the new prices.

##### Prices and contracts

- **Adjustments (3).** The contracts allow these with 30 days’ notice. Most are 4.0%, and the five that missed two years are 7.6%. Samuel will check Hoover Road Business Park before its notice goes, because the list shows its first increase a year early.

- **Islandview (8).** Our notice is due by July 2, so this one cannot wait. \$1,155 reaches your 35% floor once the doors are fixed, but it is more than similar buildings pay and they may leave. Will starts the repairs only when they accept.

- **Bagley (9).** The old price was a favor that never caught up. \$2,000 reaches the floor and is still below what similar buildings pay. The contract bills \$17,412 a year, so it is within my authority.

- **Port Huron (10).** I will offer the price that reaches the floor: \$1,085 a month at Blue Water (now \$537) and \$870 at Pine Grove (now \$574). I expect both to choose the local company, and we will help them move. The values above assume they leave. That costs the P&L about \$9,400 a year until the 138 hours are reused, which is about what the 7 units in our two unsigned prospects would need.

- **Downriver Schools.** The price is fixed until June 2028. Until then, fixing the valves and keeping up the visits is what we can do.

##### Repairs

None of this is in the 2026 plan. Islandview (\$6,450) and the schools (\$7,900) are within my \$15,000 limit and I will approve them. Jefferson Shores is yours. Each pays back in under two years at your cost rates. School unit 7 had new seals in April and has had one hydraulic call since, so Will is to confirm it still needs the rebuild before we order.

**Two of Will’s ideas I would not fund.** Controller boards at Outer Drive Medical (\$14,500) would take about 8 years to pay back on a building earning 52%. The freight doors at Gratiot Cold Storage are the customer’s expense, so Melissa will quote them by July 17 at about \$15,000.

##### How we run things

- **Billing check.** From June 22, Samuel checks every after-hours ticket each week against the contract and the call time. Will reviews the list monthly.

- **January increases.** By December 1 each year, Samuel gives me the list of every contract due an adjustment. I sign it before January billing goes out.

- **Renewals.** From July 1, Melissa brings me each contract’s margin 120 days before its term ends, ahead of the 90-day notice date.

- **PM visits.** Will reports missed visits to me monthly, starting with June. School units 7 to 9 missed two of five this year and come first.

##### Where this leaves us

Even with all ten changes in place, a full year runs at about 28%, roughly \$59,000 short of 32%. The rest has to come from adding units with the hours we free up, and from fewer callbacks. I will bring you a plan for that gap in December.

#### Two votes: Jefferson Shores Condominiums

Jefferson Shores bills \$24,972 a year and cost us \$15,765 in five months. The term ends October 31. The association is also weighing our \$612,000 modernization of all four cars and will decide in the fall. At this year’s Modernization margin, that job would earn about \$122,700. The manager likes us, but she says the association is watching its budget.

| **Renewal choice**                           | **Monthly price** | **Margin after the door repair** | **What I think of it**                                                                                 |
|----------------------------------------------|-------------------|----------------------------------|--------------------------------------------------------------------------------------------------------|
| **A. Match similar buildings (recommended)** | \$2,300 (+11%)    | 24%                              | A fair price they can check. Below your floor for a year, and it protects the modernization            |
| B. Reach the 35% floor now                   | \$2,700 (+30%)    | 35%                              | Well above what similar buildings pay. A real chance of losing both the contract and the modernization |
| C. Do not renew                              | –                 | –                                | Ends the losses, and probably the modernization too                                                    |

| **Vote 1.** Approve up to \$18,800 of unbudgeted spending for new door operators on cars 1 and 2 at Jefferson Shores, to be finished by July 31, 2026. **I recommend yes.** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

It should prevent two-thirds of the door calls, worth \$10,658 a year. I would not wait for the renewal: we owe them working doors today, and the same operators carry over into the modernization. If they leave on October 31 anyway, we will have about \$16,100 we have not earned back.

| **Vote 2.** Authorize a one-year renewal offer to Jefferson Shores at \$2,300 a month (\$27,600 a year) from November 1, 2026, as an exception to the 35% margin floor. **I recommend yes.** |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

It needs you because the contract is over \$20,000 a year, the offer could lose it, and the price is under the floor. Notice must reach them by August 2. One letter will cover this and the 4% adjustment due August 1. If they turn down the modernization, I will bring the contract back to you before the 2027 notice date, priced at the floor or with a recommendation to let it go.

*Full-year figures take January–May activity times 12/5, which is a short record for a single building. Repair results are Will’s estimates. Workings are in Maintenance_Review_Workbook.xlsx; start at the “Action value” tab.*
