# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Haul\_Rate\_Release\_2027-02-01.xlsx

[Open the file](output/Haul_Rate_Release_2027-02-01.xlsx) · Excel workbook, 1.1 MB

**Sheet: Summary**

| Haul rates effective February 1, 2027 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Central Texas region. Rate release, cost support and twelve-month recovery. Figures link to the tabs behind. |   |   |   |   |   |   |
| Recovery, twelve months | 12 months to Oct 2026, as booked | Today's rates, 2027 cost | 1. This release | 2. Release + W1 stopped | 3. ...+ lowboy 4402 returned | 4. ...+ swaps and transfers charged to Fleet |
| Haul charges billed | 1210057 | 1210057 | 1380414 | 1470934 | 1470934 | 1470934 |
| Total cost, cost center 640 | 2214593 | 2,326,605.91 | 2,326,605.91 | 2,326,605.91 | 2,230,625.42 | 1,943,431.14 |
| Recovery (FIN-212 7.1) | 0.5464 | 0.5201 | 0.5933 | 0.6322 | 0.6594 | 0.7569 |
| All billings, with surcharge, dry run and permits | 1,287,362.08 | 1,289,920.76 | 1,592,223.02 | 1,686,128.47 | 1,686,128.47 | 1,686,128.47 |
| All billings / total cost | 0.5813 | 0.5544 | 0.6844 | 0.7247 | 0.7559 | 0.8676 |
| Columns 2 to 4 need decisions on the W1 waiver code, lowboy 4402 and who carries swaps and transfers. 100% is out of reach on this measure: list at full cost, with no limit, contract or waiver, gives the figure below. Column 3 also needs driver D128 moved to an open job outside cost center 640. |   |   |   |   |   |   |
| Ceiling: customer hauls at full cost / total cost | 0.7616 |   |   |   |   |   |
| List rates: current to new, dollars per haul |   |   |   |   |   |   |
| Class | Zone 1 (0-10 mi) | Zone 2 (11-25) | Zone 3 (26-50) | Zone 4 (51-75) | Zone 5 (76+) |   |
| H1 trailer, current | 55 | 90 | 165 | 285 | 420 |   |
| cost | 72.4179 | 113.778 | 173.566 | 256.244 | 355.488 |   |
| NEW | 70 | 115 | 175 | 255 | 355 |   |
| change | 0.2727 | 0.2778 | 0.0606 | -0.1053 | -0.1548 |   |
| H2 rollback, current | 75 | 125 | 215 | 360 | 510 |   |
| cost | 106.62 | 161.533 | 235.15 | 337.312 | 443.256 |   |
| NEW | 95 | 160 | 235 | 335 | 445 |   |
| change | 0.2667 | 0.28 | 0.093 | -0.0694 | -0.1275 |   |
| H3 hydraulic tail, current | 130 | 185 | 300 | 450 | 620 |   |
| cost | 191.201 | 236.662 | 320.974 | 445.576 | 562.322 |   |
| NEW | 165 | 235 | 320 | 445 | 560 |   |
| change | 0.2692 | 0.2703 | 0.0667 | -0.0111 | -0.0968 |   |
| H4 lowboy, current | 325 | 415 | 510 | 700 | 900 |   |
| cost | 683.594 | 823.674 | 873.552 | 1179.09 | 1439.48 |   |
| NEW | 420 | 535 | 660 | 910 | 1170 |   |
| change | 0.2923 | 0.2892 | 0.2941 | 0.3 | 0.3 |   |
| Orange: held below cost by the 30% limit. Green: comes down because it bills more than it costs. |   |   |   |   |   |   |
| What is in this file |   |   |   |   |   |   |
| HAUL\_LIST, HAUL\_ACCT, HAUL\_ACC, HAUL\_FSC | Load tables in the ERP layout |   |   |   |   |   |
| Load\_Notes | Row counts, reasons, notice dates, spec checks |   |   |   |   |   |
| Cost\_by\_Cell | Cost, current rate and new rate for each class and zone |   |   |   |   |   |
| Recovery | Forecast, and where the rest of the cost goes |   |   |   |   |   |
| Recovery\_Lines | Forecast by account, class, zone and period |   |   |   |   |   |
| Cost\_Build | Ledger cost to \$ per trip hour and per mile |   |   |   |   |   |
| Charges\_Fuel | Dry run, permits, surcharge step |   |   |   |   |   |
| Lowboy | Two lowboys, one lowboy or the outside hauler |   |   |   |   |   |
| Stillwater | Cost of the flat-rate request |   |   |   |   |   |
| Waivers | Waivers by yard and quarter |   |   |   |   |   |
| Assumptions | Calls made and what changes if they are wrong |   |   |   |   |   |
| Haul\_Data | One row per stop from the haul log, with billing joined |   |   |   |   |   |

**Sheet: HAUL\_LIST**

| HC | ZONE | RATE | EFF\_DATE | END\_DATE |
|---|---|---|---|---|
| H1 | Z1 | 55 | 2025-03-01 | 2027-01-31 |
| H1 | Z1 | 70 | 2027-02-01 | 2099-12-31 |
| H1 | Z2 | 90 | 2025-03-01 | 2027-01-31 |
| H1 | Z2 | 115 | 2027-02-01 | 2099-12-31 |
| H1 | Z3 | 165 | 2025-03-01 | 2027-01-31 |
| H1 | Z3 | 175 | 2027-02-01 | 2099-12-31 |
| H1 | Z4 | 285 | 2025-03-01 | 2027-01-31 |
| H1 | Z4 | 255 | 2027-02-01 | 2099-12-31 |
| H1 | Z5 | 420 | 2025-03-01 | 2027-01-31 |
| H1 | Z5 | 355 | 2027-02-01 | 2099-12-31 |
| H2 | Z1 | 75 | 2025-03-01 | 2027-01-31 |
| H2 | Z1 | 95 | 2027-02-01 | 2099-12-31 |
| H2 | Z2 | 125 | 2025-03-01 | 2027-01-31 |
| H2 | Z2 | 160 | 2027-02-01 | 2099-12-31 |
| H2 | Z3 | 215 | 2025-03-01 | 2027-01-31 |
| H2 | Z3 | 235 | 2027-02-01 | 2099-12-31 |
| H2 | Z4 | 360 | 2025-03-01 | 2027-01-31 |
| H2 | Z4 | 335 | 2027-02-01 | 2099-12-31 |
| H2 | Z5 | 510 | 2025-03-01 | 2027-01-31 |
| H2 | Z5 | 445 | 2027-02-01 | 2099-12-31 |
| H3 | Z1 | 130 | 2025-03-01 | 2027-01-31 |
| H3 | Z1 | 165 | 2027-02-01 | 2099-12-31 |
| H3 | Z2 | 185 | 2025-03-01 | 2027-01-31 |
| H3 | Z2 | 235 | 2027-02-01 | 2099-12-31 |
| H3 | Z3 | 300 | 2025-03-01 | 2027-01-31 |
| H3 | Z3 | 320 | 2027-02-01 | 2099-12-31 |
| H3 | Z4 | 450 | 2025-03-01 | 2027-01-31 |
| H3 | Z4 | 445 | 2027-02-01 | 2099-12-31 |
| H3 | Z5 | 620 | 2025-03-01 | 2027-01-31 |
| H3 | Z5 | 560 | 2027-02-01 | 2099-12-31 |
| H4 | Z1 | 325 | 2025-03-01 | 2027-01-31 |
| H4 | Z1 | 420 | 2027-02-01 | 2099-12-31 |
| H4 | Z2 | 415 | 2025-03-01 | 2027-01-31 |
| H4 | Z2 | 535 | 2027-02-01 | 2099-12-31 |
| H4 | Z3 | 510 | 2025-03-01 | 2027-01-31 |
| H4 | Z3 | 660 | 2027-02-01 | 2099-12-31 |
| H4 | Z4 | 700 | 2025-03-01 | 2027-01-31 |
| H4 | Z4 | 910 | 2027-02-01 | 2099-12-31 |
| H4 | Z5 | 900 | 2025-03-01 | 2027-01-31 |
| H4 | Z5 | 1170 | 2027-02-01 | 2099-12-31 |

**Sheet: HAUL\_ACCT**

| ACCT\_NO | ACCT\_NAME | HC | ZONE | RATE | EFF\_DATE | END\_DATE |
|---|---|---|---|---|---|---|
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 51 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 63 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 83 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 104 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 152 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 158 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H1 | Z4 | 262 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H1 | Z4 | 230 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H1 | Z5 | 386 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H1 | Z5 | 320 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 69 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 86 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 115 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 144 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 198 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 212 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 331 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 302 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H2 | Z5 | 469 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H2 | Z5 | 401 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 120 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 149 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 170 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 212 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 276 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 288 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 414 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 401 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H3 | Z5 | 570 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H3 | Z5 | 504 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H4 | Z1 | 299 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H4 | Z1 | 378 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H4 | Z2 | 382 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H4 | Z2 | 482 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H4 | Z3 | 469 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H4 | Z3 | 594 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H4 | Z4 | 644 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H4 | Z4 | 819 | 2027-07-01 | 2099-12-31 |
| 10442 | Colton-Reyes Constructors | H4 | Z5 | 828 | 2024-06-01 | 2027-06-30 |
| 10442 | Colton-Reyes Constructors | H4 | Z5 | 1053 | 2027-07-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H1 | Z1 | 47 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H1 | Z1 | 60 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H1 | Z2 | 77 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H1 | Z2 | 98 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H1 | Z3 | 140 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H1 | Z3 | 149 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H1 | Z4 | 242 | 2025-03-01 | 2027-01-31 |
| 10817 | Lakeline Mechanical | H1 | Z4 | 217 | 2027-02-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H1 | Z5 | 357 | 2025-03-01 | 2027-01-31 |
| 10817 | Lakeline Mechanical | H1 | Z5 | 302 | 2027-02-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H2 | Z1 | 64 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H2 | Z1 | 81 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H2 | Z2 | 106 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H2 | Z2 | 136 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H2 | Z3 | 183 | 2025-03-01 | 2027-02-28 |
| 10817 | Lakeline Mechanical | H2 | Z3 | 200 | 2027-03-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H2 | Z4 | 306 | 2025-03-01 | 2027-01-31 |
| 10817 | Lakeline Mechanical | H2 | Z4 | 285 | 2027-02-01 | 2099-12-31 |
| 10817 | Lakeline Mechanical | H2 | Z5 | 434 | 2025-03-01 | 2027-01-31 |

… (149 more rows in the original file)

**Sheet: HAUL\_ACC**

| CODE | DESCRIPTION | HC | AMOUNT | STATUS | EXCL\_ACCT | EFF\_DATE | END\_DATE |
|---|---|---|---|---|---|---|---|
| DRYRUN | Dry run | H1 | 0 | INACTIVE |   | 2025-03-01 | 2027-01-31 |
| DRYRUN | Dry run | H2 | 0 | INACTIVE |   | 2025-03-01 | 2027-01-31 |
| DRYRUN | Dry run | H3 | 0 | INACTIVE |   | 2025-03-01 | 2027-01-31 |
| DRYRUN | Dry run | H4 | 0 | INACTIVE |   | 2025-03-01 | 2027-01-31 |
| OSPERMIT | Oversize or overweight permit | ALL | 0 | INACTIVE |   | 2025-03-01 | 2027-01-31 |
| DRYRUN | Dry run | H1 | 148.5 | ACTIVE | 10442,11203 | 2027-02-01 | 2027-06-30 |
| DRYRUN | Dry run | H2 | 218.5 | ACTIVE | 10442,11203 | 2027-02-01 | 2027-06-30 |
| DRYRUN | Dry run | H3 | 324.77 | ACTIVE | 10442,11203 | 2027-02-01 | 2027-06-30 |
| DRYRUN | Dry run | H4 | 1033.62 | ACTIVE | 10442,11203 | 2027-02-01 | 2027-06-30 |
| OSPERMIT | Oversize permit, state fee | ALL | 60 | ACTIVE | 10442 | 2027-02-01 | 2027-06-30 |
| OWPERMIT | Overweight or oversize/overweight permit, state fee | ALL | 210 | ACTIVE | 10442 | 2027-02-01 | 2027-06-30 |
| PRMTAGT | Permit agent fee, per permit | ALL | 18 | ACTIVE | 10442,11203 | 2027-02-01 | 2027-06-30 |
| DRYRUN | Dry run | H1 | 148.5 | ACTIVE | 11203 | 2027-07-01 | 2099-12-31 |
| DRYRUN | Dry run | H2 | 218.5 | ACTIVE | 11203 | 2027-07-01 | 2099-12-31 |
| DRYRUN | Dry run | H3 | 324.77 | ACTIVE | 11203 | 2027-07-01 | 2099-12-31 |
| DRYRUN | Dry run | H4 | 1033.62 | ACTIVE | 11203 | 2027-07-01 | 2099-12-31 |
| OSPERMIT | Oversize permit, state fee | ALL | 60 | ACTIVE |   | 2027-07-01 | 2099-12-31 |
| OWPERMIT | Overweight or oversize/overweight permit, state fee | ALL | 210 | ACTIVE |   | 2027-07-01 | 2099-12-31 |
| PRMTAGT | Permit agent fee, per permit | ALL | 18 | ACTIVE | 11203 | 2027-07-01 | 2099-12-31 |

**Sheet: HAUL\_FSC**

| PEG | STEP\_SIZE | STEP\_PCT | EFF\_DATE | END\_DATE |
|---|---|---|---|---|
| 2.5 | 0.1 | 0.6 | 2025-03-01 | 2027-01-31 |
| 2.5 | 0.1 | 0.34 | 2027-02-01 | 2099-12-31 |

**Sheet: Load\_Notes**

| Load notes for Pricing Systems |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The four tabs HAUL\_LIST, HAUL\_ACCT, HAUL\_ACC and HAUL\_FSC are the full tables as they should stand after the load, in the ERP column layout: old rows with their new END\_DATE, then the new rows. Values only, no formulas. |   |   |   |   |   |   |
| Table / account | Effective | Rows closed | Rows added | Rates up | Rates down | Why |
| HAUL\_LIST | 2027-02-01 | 20 | 20 | 14 | 6 | All 20 cells |
| 10442 Colton-Reyes Constructors | 2027-07-01 | 0 | 20 | 14 | 6 | Exhibit B is firm, up or down, to June 30. List less 10% from July 1. Without these rows the account would fall to full list. Rows already end June 30. |
| 10817 Lakeline Mechanical | 2027-02-01 | 6 | 6 | 0 | 6 | List less 15%. Reductions take effect with the list. |
| 10817 Lakeline Mechanical | 2027-03-01 | 14 | 14 | 14 | 0 | 60 days from a December 18 e-mail is February 16; first of a month makes it March 1. |
| 11203 Central TX Public Purch. Network | 2027-02-01 | 6 | 6 | 0 | 6 | List less 5%. Reductions pass through with the list. |
| 11203 Central TX Public Purch. Network | 2027-04-01 | 14 | 14 | 14 | 0 | Increases once a year on April 1: list less 5% or 4% over the March 31 charge, whichever is lower. |
| 11688 Slaughter Creek Paving | 2027-02-01 | 3 | 3 | 0 | 3 | 5.2: never above list, so 3 long-zone rates come down. |
| 11688 Slaughter Creek Paving | 2027-09-01 | 17 | 17 | 17 | 0 | One increase in twelve months, last one September 1, 2026. 5% at most, never above list. |
| 11350 Meridian Fab Constructors JV | no change | 0 | 0 | 0 | 0 | Zones 1 and 2 stay at \$0. Zones 3 to 5 follow HAUL\_LIST. |
| 12277 Stillwater Site Services | no change | 0 | 0 | 0 | 0 | Rows already end January 31, 2027. With no signed renewal the account falls to HAUL\_LIST February 1. Add rows only from a signed agreement. |
| 12015 Brushy Fork and 198 others | no rows | 0 | 0 | 0 | 0 | HAUL\_LIST applies. |
| HAUL\_ACC | 2027-02-01 | 5 | 7 |   |   | DRYRUN, OSPERMIT, OWPERMIT and PRMTAGT turned on. Excluded: Colton-Reyes from all; the purchasing network from DRYRUN and PRMTAGT. Two new codes, because the state fee is \$60 or \$210 and the network pays the state fee but not the agent fee. |
| HAUL\_ACC | 2027-07-01 | 7 | 7 |   |   | Same amounts; Colton-Reyes comes off the exclusion list. |
| HAUL\_FSC | 2027-02-01 | 1 | 1 | 0 | 1 | STEP\_PCT 0.60 to 0.34; peg and step size unchanged. |
| Customer notices |   |   |   |   |   |   |
| Who | Notice needed | First rate change | Last day to send | Planned |   | What the notice says |
| Standard terms accounts | 30 days | 2027-02-01 | 2027-01-02 | Dec 18 |   | New list, dry run and permit charges, new surcharge step. |
| 12015 Brushy Fork | 30 days | 2027-02-01 | 2027-01-02 | Dec 18 |   | Same as standard terms. |
| 11350 Meridian | none stated; send 30 days | 2027-02-01 | 2027-01-02 | Dec 18 |   | New list for Zones 3 to 5. Zones 1 and 2 stay free. Dry run and permit charges apply in all zones. |
| 12277 Stillwater | 30 days (standard terms) | 2027-02-01 | 2027-01-02 | Dec 18, after Sales calls |   | Haul at published list from February 1 unless a renewal is signed. |
| 10817 Lakeline | 60 days, e-mail counts same day | 2027-03-01 | 2026-12-31 | Dec 18 |   | Reductions February 1, increases March 1, dry run and permit charges February 1. |
| 11203 Purchasing network | 60 days | 2027-04-01 | 2027-01-31 | Dec 18 |   | Reductions February 1. April 1 increases of up to 4%. State permit fees at cost. No dry run or agent fee. |
| 11688 Slaughter Creek | 30 days | 2027-09-01 | 2027-08-02 | Dec 18 |   | Reductions and new charges February 1. September 1 increase of up to 5%. If you would rather send the September notice later, the last day is August 2. |
| 10442 Colton-Reyes | none | 2027-07-01 |   | Courtesy, June |   | Nothing changes before July 1 except the lower surcharge step. |
| Checks against LOAD\_SPEC |   |   |   |   |   |   |
| • List rates are multiples of \$5 and never fall as the zone rises within a class. |   |   |   |   |   |   |
| • Account rates are whole dollars. Percent-off rates round to the nearest dollar (half up, as the current rows do); rates held by a 4% or 5% limit round down. |   |   |   |   |   |   |
| • Every EFF\_DATE is the first of a month. Each replaced row ends the day before the new row starts, with no gaps or overlaps. |   |   |   |   |   |   |
| • No list rate rises more than 30%. |   |   |   |   |   |   |
| • Load is due to Pricing Systems by January 20, 2027. The March, April, July and September rows are in the same load. |   |   |   |   |   |   |
| • ACCT\_NO is text, as in the December 10 export. |   |   |   |   |   |   |
| • Billing has to pick the right permit code from the permit register and bill DRYRUN only on driver reasons SITE LOCKED, NOT READY and NO CONTACT. |   |   |   |   |   |   |
| • The surcharge bills on the haul charge only, not on DRYRUN or permits. |   |   |   |   |   |   |

**Sheet: Cost\_by\_Cell**

| Cost of a haul by class and zone, against the rate in force and the new rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost support for the February 1, 2027 release (FIN-212 7.2). New rate = cost to the nearest \$5, or the highest multiple of \$5 within 30% of the current rate if that is lower. Dollars per haul, one way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HC | Zone | Hauls | Hours per haul | Miles per haul | Actual cost, 12 mo to Oct 2026 | Crew | Truck lease / depr. | Insurance | Dispatch | Diesel at \$2.50 | Maint. + tires | 2027 cost (list basis) | Current rate | Current rate / cost | Cost to nearest \$5 |
| H1 | Z1 | 966 | 1.1077 | 11.2417 | 71.2532 | 43.5367 | 8.4035 | 5.6587 | 9.6598 | 2.7063 | 2.453 | 72.4179 | 55 | 0.7595 | 70 |
| H1 | Z2 | 1638 | 1.6299 | 32.2857 | 113.615 | 64.0576 | 12.3644 | 8.3259 | 14.2128 | 7.7723 | 7.045 | 113.778 | 90 | 0.791 | 115 |
| H1 | Z3 | 707 | 2.3635 | 65.4959 | 175.168 | 92.8925 | 17.9302 | 12.0737 | 20.6106 | 15.7672 | 14.2917 | 173.566 | 165 | 0.9506 | 175 |
| H1 | Z4 | 134 | 3.3465 | 115.597 | 260.764 | 131.527 | 25.3874 | 17.0951 | 29.1826 | 27.8284 | 25.2243 | 256.244 | 285 | 1.1122 | 255 |
| H1 | Z5 | 18 | 4.5056 | 178.5 | 363.825 | 177.081 | 34.1802 | 23.016 | 39.2899 | 42.9714 | 38.9501 | 355.488 | 420 | 1.1815 | 355 |
| H2 | Z1 | 659 | 1.2976 | 12.148 | 105.029 | 57.5847 | 19.2932 | 10.1447 | 11.3159 | 3.9998 | 4.2817 | 106.62 | 75 | 0.7034 | 105 |
| H2 | Z2 | 1192 | 1.8322 | 33.276 | 161.429 | 81.3062 | 27.2408 | 14.3237 | 15.9773 | 10.9563 | 11.7286 | 161.533 | 125 | 0.7738 | 160 |
| H2 | Z3 | 755 | 2.5158 | 65.2693 | 237.609 | 111.643 | 37.4047 | 19.6681 | 21.9387 | 21.4903 | 23.0051 | 235.15 | 215 | 0.9143 | 235 |
| H2 | Z4 | 181 | 3.4503 | 111.249 | 343.575 | 153.111 | 51.2983 | 26.9736 | 30.0876 | 36.6296 | 39.2115 | 337.312 | 360 | 1.0673 | 335 |
| H2 | Z5 | 25 | 4.368 | 164.64 | 454.348 | 193.836 | 64.9427 | 34.1481 | 38.0904 | 54.2088 | 58.0298 | 443.256 | 510 | 1.1506 | 445 |
| H3 | Z1 | 340 | 1.8749 | 17.9276 | 188.762 | 99.1023 | 41.6758 | 17.861 | 16.3501 | 7.5459 | 8.6655 | 191.201 | 130 | 0.6799 | 190 |
| H3 | Z2 | 715 | 2.2228 | 32.303 | 235.635 | 117.487 | 49.4071 | 21.1744 | 19.3833 | 13.5967 | 15.614 | 236.662 | 185 | 0.7817 | 235 |
| H3 | Z3 | 521 | 2.843 | 61.5249 | 323.069 | 150.27 | 63.1937 | 27.083 | 24.792 | 25.8966 | 29.7388 | 320.974 | 300 | 0.9347 | 320 |
| H3 | Z4 | 174 | 3.7539 | 105.304 | 452.402 | 198.416 | 83.4406 | 35.7602 | 32.7352 | 44.3237 | 50.8998 | 445.576 | 450 | 1.0099 | 445 |
| H3 | Z5 | 18 | 4.6058 | 146.478 | 573.611 | 243.447 | 102.378 | 43.876 | 40.1645 | 61.6545 | 70.8019 | 562.322 | 620 | 1.1026 | 560 |
| H4 | Z1 | 51 | 2.9542 | 35.2233 | 671.712 | 339.966 | 202.372 | 73.8394 | 25.7616 | 18.1177 | 23.5369 | 683.594 | 325 | 0.4754 | 685 |
| H4 | Z2 | 168 | 3.4912 | 55.0041 | 812.34 | 401.763 | 239.159 | 87.2616 | 30.4444 | 28.2923 | 36.7548 | 823.674 | 415 | 0.5038 | 825 |
| H4 | Z3 | 144 | 3.6679 | 64.7136 | 863.046 | 422.097 | 251.263 | 91.678 | 31.9852 | 33.2865 | 43.2429 | 873.552 | 510 | 0.5838 | 875 |
| H4 | Z4 | 34 | 4.7982 | 115.387 | 1171.57 | 552.172 | 328.693 | 119.93 | 41.8419 | 59.3515 | 77.1041 | 1179.09 | 700 | 0.5937 | 1180 |
| H4 | Z5 | 8 | 5.7313 | 164.125 | 1435.81 | 659.546 | 392.61 | 143.251 | 49.9784 | 84.4205 | 109.671 | 1439.48 | 900 | 0.6252 | 1440 |
| Total |   | 8448 |   |   | 1,771,193.69 |   |   |   |   |   |   |   |   |   |   |
| The F total is hauls x actual cost. Column F uses wages, insurance and diesel as booked. Column M uses 2027 planning costs with diesel at the \$2.50 peg; diesel above the peg goes through the fuel surcharge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A trip with a delivery and a pickup earns two charges, so its hours and miles are shared between the two hauls in proportion to what each takes when run alone in its class and zone. An even split moves no rate by more than \$5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not in these costs: swaps, yard transfers and dry runs (not billable hauls), and permits (charged separately at cost). Discounts, waivers and contract holds are not loaded (FIN-212 2.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone 5 and lowboy Zone 1 and Zone 4 cells rest on few hauls (8 to 51 a year). Treat those costs as less certain than the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside quote: Hays County Heavy Haul 26-1187, per load by loaded road miles, fuel included to a \$4.25 index. Zone 5 shown at the 76 to 110 mile rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Recovery**

| What haul recovers in the twelve months from February 1, 2027 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Last year's volumes and mix. FIN-212 7.1 measure: haul charges billed (4410) divided by total cost of cost center 640. |   |   |   |   |   |   |
|   | 12 months to Oct 2026, as booked | Today's rates, 2027 cost | 1. This release | 2. Release + W1 stopped | 3. ...+ lowboy 4402 returned | 4. ...+ swaps and transfers charged to Fleet |
| Haul charges billed (4410) | 1210057 | 1210057 | 1380414 | 1470934 | 1470934 | 1470934 |
| Total cost of cost center 640 | 2214593 | 2,326,605.91 | 2,326,605.91 | 2,326,605.91 | 2,230,625.42 | 1,943,431.14 |
| Recovery, FIN-212 measure | 0.5464 | 0.5201 | 0.5933 | 0.6322 | 0.6594 | 0.7569 |
| Fuel surcharge (4450) | 77305.1 | 79863.8 | 51627.5 | 55012.9 | 55012.9 | 55012.9 |
| Dry run charges | 0 | 0 | 55451.5 | 55451.5 | 55451.5 | 55451.5 |
| Permit charges | 0 | 0 | 104730 | 104730 | 104730 | 104730 |
| All haul billings | 1,287,362.08 | 1,289,920.76 | 1,592,223.02 | 1,686,128.47 | 1,686,128.47 | 1,686,128.47 |
| All billings / total cost | 0.5813 | 0.5544 | 0.6844 | 0.7247 | 0.7559 | 0.8676 |
| Shortfall after all billings | 927231 | 1,036,685.15 | 734383 | 640477 | 544497 | 257303 |
| Column 1 takes waivers at last year's count and both lowboys. Column 2 bills every W1 haul at the new rate; W2 waivers continue. Columns 3 and 4 need decisions that are not made. |   |   |   |   |   |   |
| Column 3 counts ten months (April 1 to January 31) and needs driver D128 moved to an open job outside cost center 640. Without that the cost barely moves; see Lowboy. |   |   |   |   |   |   |
| Column 4 moves cost to another cost center. It makes haul easier to read but saves the company nothing. |   |   |   |   |   |   |
| 2027 cost includes permits for every load that needs one. Last year 364 loads ran without; see Charges\_Fuel. |   |   |   |   |   |   |
| Where the money goes: from total cost to haul charges billed, this release (column 1) |   |   |   |   |   |   |
|   | Amount | Share of total cost | What it is |   |   |   |
| Total cost of cost center 640 | 2,326,605.91 | 1 | Twelve months from February 1, 2027 |   |   |   |
| Swaps for broken machines | -134302 | -0.0577 | 470 trips, never billable |   |   |   |
| Yard transfers for Fleet | -148786 | -0.0639 | 449 trips, never billable |   |   |   |
| Dry runs | -90090.3 | -0.0387 | 352 trips; 258 caused by customers, now charged separately |   |   |   |
| Permits | -129222 | -0.0555 | Charged separately at cost, outside 4410 |   |   |   |
| Diesel above the \$2.50 peg, customer hauls | -52213.3 | -0.0224 | Goes through the fuel surcharge, 4450 |   |   |   |
| Cost of customer hauls, list basis | 1,771,992.16 | 0.7616 | What list rates would bring in with no 30% limit and no contracts |   |   |   |
| Rounding to \$5 | -4587.16 | -0.002 |   |   |   |   |
| 30% limit, rollback and hydraulic-tail Zone 1 | -15090 | -0.0065 | H2 Z1 and H3 Z1 |   |   |   |
| 30% limit, lowboys | -104535 | -0.0449 | All five zones; most of the gap is idle truck and driver time |   |   |   |
| Every haul at the new list rate | 1647780 | 0.7082 |   |   |   |   |
| Meridian Fab Constructors JV | -81295 | -0.0349 | Free delivery and pickup in Zones 1 and 2 to end of project, 2028 |   |   |   |
| Central Texas Public Purchasing Network | -31448 | -0.0135 | Less 5%, and no more than 4% up, April 1 only |   |   |   |
| Colton-Reyes Constructors | -21818 | -0.0094 | Table firm to June 30, then list less 10% |   |   |   |
| Slaughter Creek Paving | -18442 | -0.0079 | No increase before September 1, then 5% at most |   |   |   |
| Lakeline Mechanical | -13098 | -0.0056 | List less 15%; 60 days' notice puts increases at March 1 |   |   |   |
| Waivers by sales reps (W1) | -90520 | -0.0389 | 474 hauls |   |   |   |
| Waivers by branch managers (W2) | -10745 | -0.0046 | 52 hauls |   |   |   |
| Haul charges billed | 1380414 | 0.5933 |   |   |   |   |
| Check against column 1 | 0 |   |   |   |   |   |
| Permits on swaps and transfers (used in column 4) | 11280 |   |   |   |   |   |
| By account |   |   |   |   |   |   |
|   | Billed, 12 months to Oct 2026 | At new list | Billed, this release | Change | Below list | Hauls |
| 10442  Colton-Reyes Constructors | 110994 | 141620 | 119802 | 8808 | 21818 | 739 |
| 10817  Lakeline Mechanical | 60379 | 82830 | 69732 | 9353 | 13098 | 425 |
| 11203  Central Texas Public Purchasing Network | 165414 | 199165 | 167717 | 2303 | 31448 | 1004 |
| 11350  Meridian Fab Constructors JV | 0 | 81295 | 0 | 0 | 81295 | 472 |
| 11688  Slaughter Creek Paving | 64238 | 86390 | 67948 | 3710 | 18442 | 392 |
| 12015  Brushy Fork Utilities | 59330 | 68230 | 68230 | 8900 | 0 | 355 |
| 12277  Stillwater Site Services | 108052 | 141815 | 141815 | 33763 | 0 | 711 |
| Standard terms (198 accounts) | 641650 | 846435 | 745170 | 103520 | 101265 | 4350 |
| Total | 1210057 | 1647780 | 1380414 | 170357 | 267366 | 8448 |
| By rate period |   |   |   |   |   |   |
|   | Hauls | At new list | Billed | Billed / list |   |   |
| February 1, 2027 to February 28, 2027 | 712 | 140885 | 116526 | 0.8271 |   |   |
| March 1, 2027 to March 31, 2027 | 700 | 136130 | 111988 | 0.8227 |   |   |
| April 1, 2027 to June 30, 2027 | 2214 | 425775 | 352978 | 0.829 |   |   |
| July 1, 2027 to August 31, 2027 | 1477 | 293315 | 245989 | 0.8387 |   |   |
| September 1, 2027 to January 31, 2028 | 3345 | 651675 | 552933 | 0.8485 |   |   |

**Sheet: Recovery\_Lines**

| Forecast by account, class, zone and rate period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Last year's hauls, each placed in the same calendar month of the forecast year. Each line takes its rate from the HAUL\_ACCT and HAUL\_LIST tabs on the first day of the period. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Name | HC | Zone | From | To | Hauls | W1 waived | W2 waived | New list | Account rows live | Account rate | Rate applied | At new list | At rate applied | Lost to W1 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 2027-02-01 | 2027-02-28 | 9 | 0 | 0 | 70 | 1 | 51 | 51 | 630 | 459 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 2027-03-01 | 2027-03-31 | 9 | 0 | 0 | 70 | 1 | 51 | 51 | 630 | 459 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 2027-04-01 | 2027-06-30 | 24 | 0 | 0 | 70 | 1 | 51 | 51 | 1680 | 1224 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 2027-07-01 | 2027-08-31 | 13 | 0 | 0 | 70 | 1 | 63 | 63 | 910 | 819 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z1 | 2027-09-01 | 2028-01-31 | 38 | 0 | 0 | 70 | 1 | 63 | 63 | 2660 | 2394 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 2027-02-01 | 2027-02-28 | 15 | 0 | 0 | 115 | 1 | 83 | 83 | 1725 | 1245 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 2027-03-01 | 2027-03-31 | 8 | 0 | 0 | 115 | 1 | 83 | 83 | 920 | 664 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 2027-04-01 | 2027-06-30 | 24 | 0 | 0 | 115 | 1 | 83 | 83 | 2760 | 1992 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 2027-07-01 | 2027-08-31 | 25 | 0 | 0 | 115 | 1 | 104 | 104 | 2875 | 2600 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z2 | 2027-09-01 | 2028-01-31 | 51 | 0 | 0 | 115 | 1 | 104 | 104 | 5865 | 5304 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 2027-02-01 | 2027-02-28 | 9 | 0 | 0 | 175 | 1 | 152 | 152 | 1575 | 1368 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 2027-03-01 | 2027-03-31 | 2 | 0 | 0 | 175 | 1 | 152 | 152 | 350 | 304 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 2027-04-01 | 2027-06-30 | 19 | 0 | 0 | 175 | 1 | 152 | 152 | 3325 | 2888 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 2027-07-01 | 2027-08-31 | 10 | 0 | 0 | 175 | 1 | 158 | 158 | 1750 | 1580 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z3 | 2027-09-01 | 2028-01-31 | 23 | 0 | 0 | 175 | 1 | 158 | 158 | 4025 | 3634 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z4 | 2027-04-01 | 2027-06-30 | 4 | 0 | 0 | 255 | 1 | 262 | 262 | 1020 | 1048 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z4 | 2027-07-01 | 2027-08-31 | 3 | 0 | 0 | 255 | 1 | 230 | 230 | 765 | 690 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z4 | 2027-09-01 | 2028-01-31 | 6 | 0 | 0 | 255 | 1 | 230 | 230 | 1530 | 1380 | 0 |
| 10442 | Colton-Reyes Constructors | H1 | Z5 | 2027-09-01 | 2028-01-31 | 1 | 0 | 0 | 355 | 1 | 320 | 320 | 355 | 320 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 2027-02-01 | 2027-02-28 | 8 | 0 | 0 | 95 | 1 | 69 | 69 | 760 | 552 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 2027-03-01 | 2027-03-31 | 4 | 0 | 0 | 95 | 1 | 69 | 69 | 380 | 276 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 2027-04-01 | 2027-06-30 | 23 | 0 | 0 | 95 | 1 | 69 | 69 | 2185 | 1587 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 2027-07-01 | 2027-08-31 | 8 | 0 | 0 | 95 | 1 | 86 | 86 | 760 | 688 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z1 | 2027-09-01 | 2028-01-31 | 30 | 0 | 0 | 95 | 1 | 86 | 86 | 2850 | 2580 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 2027-02-01 | 2027-02-28 | 5 | 0 | 0 | 160 | 1 | 115 | 115 | 800 | 575 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 2027-03-01 | 2027-03-31 | 8 | 0 | 0 | 160 | 1 | 115 | 115 | 1280 | 920 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 2027-04-01 | 2027-06-30 | 36 | 0 | 0 | 160 | 1 | 115 | 115 | 5760 | 4140 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 2027-07-01 | 2027-08-31 | 22 | 0 | 0 | 160 | 1 | 144 | 144 | 3520 | 3168 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z2 | 2027-09-01 | 2028-01-31 | 32 | 0 | 0 | 160 | 1 | 144 | 144 | 5120 | 4608 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 2027-02-01 | 2027-02-28 | 6 | 0 | 0 | 235 | 1 | 198 | 198 | 1410 | 1188 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 2027-03-01 | 2027-03-31 | 7 | 0 | 0 | 235 | 1 | 198 | 198 | 1645 | 1386 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 2027-04-01 | 2027-06-30 | 12 | 0 | 0 | 235 | 1 | 198 | 198 | 2820 | 2376 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 2027-07-01 | 2027-08-31 | 13 | 0 | 0 | 235 | 1 | 212 | 212 | 3055 | 2756 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z3 | 2027-09-01 | 2028-01-31 | 28 | 0 | 0 | 235 | 1 | 212 | 212 | 6580 | 5936 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 2027-02-01 | 2027-02-28 | 1 | 0 | 0 | 335 | 1 | 331 | 331 | 335 | 331 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 2027-04-01 | 2027-06-30 | 6 | 0 | 0 | 335 | 1 | 331 | 331 | 2010 | 1986 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 2027-07-01 | 2027-08-31 | 5 | 0 | 0 | 335 | 1 | 302 | 302 | 1675 | 1510 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z4 | 2027-09-01 | 2028-01-31 | 4 | 0 | 0 | 335 | 1 | 302 | 302 | 1340 | 1208 | 0 |
| 10442 | Colton-Reyes Constructors | H2 | Z5 | 2027-04-01 | 2027-06-30 | 2 | 0 | 0 | 445 | 1 | 469 | 469 | 890 | 938 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 2027-02-01 | 2027-02-28 | 1 | 0 | 0 | 165 | 1 | 120 | 120 | 165 | 120 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 2027-03-01 | 2027-03-31 | 6 | 0 | 0 | 165 | 1 | 120 | 120 | 990 | 720 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 2027-04-01 | 2027-06-30 | 10 | 0 | 0 | 165 | 1 | 120 | 120 | 1650 | 1200 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 2027-07-01 | 2027-08-31 | 3 | 0 | 0 | 165 | 1 | 149 | 149 | 495 | 447 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z1 | 2027-09-01 | 2028-01-31 | 10 | 0 | 0 | 165 | 1 | 149 | 149 | 1650 | 1490 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 2027-02-01 | 2027-02-28 | 6 | 0 | 0 | 235 | 1 | 170 | 170 | 1410 | 1020 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 2027-03-01 | 2027-03-31 | 4 | 0 | 0 | 235 | 1 | 170 | 170 | 940 | 680 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 2027-04-01 | 2027-06-30 | 18 | 0 | 0 | 235 | 1 | 170 | 170 | 4230 | 3060 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 2027-07-01 | 2027-08-31 | 19 | 0 | 0 | 235 | 1 | 212 | 212 | 4465 | 4028 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z2 | 2027-09-01 | 2028-01-31 | 25 | 0 | 0 | 235 | 1 | 212 | 212 | 5875 | 5300 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 2027-03-01 | 2027-03-31 | 2 | 0 | 0 | 320 | 1 | 276 | 276 | 640 | 552 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 2027-04-01 | 2027-06-30 | 11 | 0 | 0 | 320 | 1 | 276 | 276 | 3520 | 3036 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 2027-07-01 | 2027-08-31 | 10 | 0 | 0 | 320 | 1 | 288 | 288 | 3200 | 2880 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z3 | 2027-09-01 | 2028-01-31 | 14 | 0 | 0 | 320 | 1 | 288 | 288 | 4480 | 4032 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 2027-02-01 | 2027-02-28 | 1 | 0 | 0 | 445 | 1 | 414 | 414 | 445 | 414 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 2027-03-01 | 2027-03-31 | 3 | 0 | 0 | 445 | 1 | 414 | 414 | 1335 | 1242 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 2027-04-01 | 2027-06-30 | 2 | 0 | 0 | 445 | 1 | 414 | 414 | 890 | 828 | 0 |
| 10442 | Colton-Reyes Constructors | H3 | Z4 | 2027-09-01 | 2028-01-31 | 4 | 0 | 0 | 445 | 1 | 401 | 401 | 1780 | 1604 | 0 |

… (475 more rows and more columns in the original file)

**Sheet: Cost\_Build**

| Cost build: cost center 640 to a cost per trip hour and per mile |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the cost center workbook. Black = formula. H = trip hours from the haul log, each trip counted once. |   |   |   |   |   |   |   |   |   |   |   |
| Planning factors for the twelve months February 1, 2027 to January 31, 2028 |   |   |   |   |   |   |   |   |   |   |   |
| Driver wages | 1.035 | +3.5% January 1, 2027 (approved) |   |   |   |   |   |   |   |   |   |
| Taxes and benefits, share of wages | 0.318 | Held at 31.8% (approved) |   |   |   |   |   |   |   |   |   |
| Dispatch and yard supervision | 1.03 | +3.0% January 1, 2027 (approved) |   |   |   |   |   |   |   |   |   |
| Insurance and registration, increase at March 1 | 0.11 | Broker indication, not final |   |   |   |   |   |   |   |   |   |
| Months of the year at the new insurance cost | 11 | March 2027 to January 2028 |   |   |   |   |   |   |   |   |   |
| Leases and depreciation | 1 | No change |   |   |   |   |   |   |   |   |   |
| Maintenance and tires, per mile | 1.04 | +4.0% (approved) |   |   |   |   |   |   |   |   |   |
| Diesel at the peg (\$/gal): used for list rates | 2.5 | FIN-212 3.1 |   |   |   |   |   |   |   |   |   |
| Diesel planning price (\$/gal) | 3.6 | Treasury |   |   |   |   |   |   |   |   |   |
| Ledger diesel, last 12 months (\$) | 207135 | 6410 |   |   |   |   |   |   |   |   |   |
| By truck and driver, twelve months to October 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Class | Driver | Regular wages | Overtime wages | Taxes + benefits | Lease / depreciation | Insurance + registration | Miles | Gallons | Diesel | Maintenance + tires |
| 2101 | H1 | D117 | 45507 | 1386 | 14912 | 12780 | 7880 | 31990 | 3053 | 11023 | 6558 |
| 2104 | H1 | D122 | 47176 | 3575 | 16139 | 12240 | 7790 | 38092 | 3749 | 13516 | 8533 |
| 2106 | H1 | D131 | 44870 | 3591 | 15411 | 13680 | 7990 | 35904 | 3378 | 12226 | 6929 |
| 2107 | H1 | D140 | 46082 | 4011 | 15930 | 12960 | 7940 | 41925 | 4063 | 14649 | 9014 |
| 3203 | H2 | D109 | 53580 | 3090 | 18021 | 26280 | 12350 | 31860 | 4127 | 14937 | 10259 |
| 3205 | H2 | D126 | 52592 | 6499 | 18791 | 25320 | 12280 | 39833 | 5302 | 19125 | 13981 |
| 3206 | H2 | D133 | 52188 | 2253 | 17312 | 27180 | 12610 | 34568 | 4480 | 16183 | 10543 |
| 3209 | H2 | D142 | 52826 | 3168 | 17806 | 24600 | 12140 | 42263 | 5652 | 20413 | 15553 |
| 4301 | H3 | D104 | 61169 | 12118 | 23305 | 41760 | 16220 | 32872 | 5558 | 20088 | 15187 |
| 4303 | H3 | D111 | 59448 | 12236 | 22796 | 40740 | 16050 | 32197 | 5526 | 19993 | 15744 |
| 4304 | H3 | D124 | 59562 | 13749 | 23313 | 42720 | 16480 | 38765 | 6398 | 23071 | 17328 |
| 4401 | H4 | D102 | 69205 | 4810 | 23537 | 57480 | 19420 | 19468 | 3983 | 14382 | 12323 |
| 4402 | H4 | D128 | 67547 | 2152 | 22164 | 59220 | 19260 | 10044 | 2089 | 7529 | 6639 |
| Total |   |   | 711752 | 72638 | 249437 | 396960 | 168410 | 429781 | 57358 | 207135 | 148591 |
| Ledger (CC640 P&amp;L) |   |   | 711752 | 72638 | 249437 | 396960 | 168410 |   |   | 207135 | 148591 |
| Difference |   |   | 0 | 0 | 0 | 0 | 0 |   |   | 0 | 0 |
| Pools by class |   |   |   |   |   |   |   |   |   |   |   |
|   | H1 | H2 | H3 | H4 | Total | Basis |   |   |   |   |   |
| Trip hours (each trip once) | 6809.7 | 6953.27 | 5633.5 | 1703.57 | 21100 | Haul log |   |   |   |   |   |
| Trip miles (each trip once) | 147911 | 148524 | 103834 | 29512 | 429781 | Haul log; agrees with the fleet odometer miles |   |   |   |   |   |
| Driver hours paid | 8280 | 8415 | 6781 | 4284 | 27760 | Drivers sheet |   |   |   |   |   |
| Trip hours as share of hours paid | 0.8224 | 0.8263 | 0.8308 | 0.3977 | 0.7601 |   |   |   |   |   |   |
| Last twelve months, as booked |   |   |   |   |   |   |   |   |   |   |   |
| Wages, taxes and benefits | 258590 | 298126 | 287696 | 189415 | 1033827 |   |   |   |   |   |   |
| Leases and depreciation | 51660 | 103380 | 125220 | 116700 | 396960 |   |   |   |   |   |   |
| Insurance and registration | 31600 | 49380 | 48750 | 38680 | 168410 |   |   |   |   |   |   |
| Diesel | 51414 | 70658 | 63152 | 21911 | 207135 |   |   |   |   |   |   |
| Maintenance and tires | 31034 | 50336 | 48259 | 18962 | 148591 |   |   |   |   |   |   |
| Dispatch and yard supervision | 57653.2 | 58868.7 | 47695.1 | 14423 | 178640 | Spread on trip hours, all classes alike (FIN-212 2.4) |   |   |   |   |   |
| Permits | 0 | 0 | 15366 | 65664 | 81030 | Permit register; agrees with ledger 6510 |   |   |   |   |   |
| Total | 481951 | 630749 | 636138 | 465755 | 2214593 | Ledger total 2,214,593 |   |   |   |   |   |
| \$ per trip hour | 58.6668 | 73.3115 | 90.4165 | 210.862 |   |   |   |   |   |   |   |
| \$ per mile, diesel as paid | 0.5574 | 0.8146 | 1.073 | 1.385 |   |   |   |   |   |   |   |
| Twelve months from February 1, 2027, same volume |   |   |   |   |   |   |   |   |   |   |   |
| Wages, taxes and benefits | 267640 | 308561 | 297765 | 196045 | 1,070,009.93 |   |   |   |   |   |   |
| Leases and depreciation | 51660 | 103380 | 125220 | 116700 | 396960 |   |   |   |   |   |   |
| Insurance and registration | 34786.3 | 54359.2 | 53665.6 | 42580.2 | 185391 |   |   |   |   |   |   |
| Dispatch and yard supervision | 59382.8 | 60634.8 | 49126 | 14855.7 | 183999 |   |   |   |   |   |   |
| Diesel at the peg | 35607.5 | 48902.5 | 43705 | 15180 | 143395 |   |   |   |   |   |   |
| Diesel above the peg | 15667.3 | 21517.1 | 19230.2 | 6679.2 | 63093.8 | Recovered by the fuel surcharge, not the list rate |   |   |   |   |   |
| Maintenance and tires | 32275.4 | 52349.4 | 50189.4 | 19720.5 | 154535 |   |   |   |   |   |   |
| Permits, every load that needs one | 0 | 0 | 33462 | 95760 | 129222 | See Charges\_Fuel: more than the 81,030 bought last year |   |   |   |   |   |
| Total | 497019 | 649704 | 672363 | 507520 | 2,326,605.91 |   |   |   |   |   |   |
| \$ per trip hour | 60.7176 | 75.7823 | 93.3304 | 217.297 |   | Time costs: crew, truck, insurance, dispatch |   |   |   |   |   |
| \$ per mile, diesel at the peg | 0.4589 | 0.6817 | 0.9043 | 1.1826 |   | Used for list rates |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Charges\_Fuel**

| Dry run charge, permit charges and fuel surcharge step |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| A. Dry run: cost of a trip that customers caused (SITE LOCKED, NOT READY, NO CONTACT) |   |   |   |   |   |   |   |   |   |   |
|   | H1 | H2 | H3 | H4 | Total | Note |   |   |   |   |
| Dry runs the customer caused | 98 | 89 | 57 | 14 | 258 |   |   |   |   |   |
| Dry runs we caused (not chargeable) | 34 | 42 | 15 | 3 | 94 | WRONG UNIT, DISPATCH ERR, TRK BRKDN |   |   |   |   |
| Hours per customer dry run | 2.0308 | 2.3434 | 2.9143 | 4.3107 |   |   |   |   |   |   |
| Miles per customer dry run | 44.602 | 49.4944 | 48.4386 | 68.7857 |   |   |   |   |   |   |
| DRYRUN amount = average cost, diesel at \$3.60 | 148.5 | 218.5 | 324.77 | 1033.62 |   | Full diesel price: the surcharge does not bill on this code |   |   |   |   |
| In HAUL\_ACC? | OK | OK | OK | OK |   |   |   |   |   |   |
| Share chargeable, February to June | 0.7855 | 0.8106 | 0.8008 | 0.7719 |   | The log does not link a dry run to an account, so the share of billed hauls is used |   |   |   |   |
| Share chargeable, July to January | 0.8846 | 0.8784 | 0.856 | 0.8932 |   | Colton-Reyes comes in July 1; the purchasing network never does |   |   |   |   |
| Dry run charges, twelve months | 12152.9 | 16444.2 | 15308.2 | 11546.3 | 55451.5 | If every chargeable dry run is billed and none is forgiven |   |   |   |   |
| Cost of trips that are not billable hauls (2027 cost, diesel \$3.60, before permits) |   |   |   |   |   |   |   |   |   |   |
| Swaps (470) | 26115.9 | 50338.9 | 45633.2 | 12213.9 | 134302 | Our machine failed; we replace it at no charge |   |   |   |   |
| Yard transfers (449) | 18070.3 | 39948.6 | 65048 | 25719.3 | 148786 | Moves for Fleet |   |   |   |   |
| Dry runs, customer caused (258) | 14552.9 | 19446.8 | 18511.8 | 14470.7 | 66982.1 |   |   |   |   |   |
| Dry runs, our cause (94) | 4871.13 | 9927.91 | 5382.02 | 2927.17 | 23108.2 |   |   |   |   |   |
| B. Permits: which machines need one, and what was bought |   |   |   |   |   |   |   |   |   |   |
| Machine | HC | Weight (lb) | Width (in) | Gross weight, loaded (lb) | Height, loaded (in) | Loads | Permits bought | Loads without a permit | Cost per permit | Why a permit is needed |
| 022-0160 Excavator 16 t | H3 | 38300 | 110 | 72200 | 162 | 259 | 121 | 138 | 78 | wider than 102 in |
| 024-0700 Crawler dozer 130 hp, 6-way blade | H3 | 30600 | 124 | 64500 | 155 | 170 | 76 | 94 | 78 | wider than 102 in |
| 022-0220 Excavator 22 t | H4 | 50700 | 118 | 90000 | 141 | 119 | 115 | 4 | 228 | wider than 102 in; over 80,000 lb gross |
| 022-0360 Excavator 36 t | H4 | 79800 | 126 | 119100 | 158 | 58 | 57 | 1 | 228 | wider than 102 in; over 80,000 lb gross |
| 024-0850 Crawler dozer 215 hp | H4 | 48500 | 129 | 87800 | 150 | 76 | 73 | 3 | 228 | wider than 102 in; over 80,000 lb gross |
| 042-0030 Articulated dump 30 t | H4 | 51000 | 114 | 90300 | 162 | 45 | 43 | 2 | 228 | wider than 102 in; over 80,000 lb gross |
| 040-0040 Wheel loader 4.0 yd | H4 | 43200 | 101 | 82500 | 160 | 64 | 0 | 64 | 228 | over 80,000 lb gross |
| 041-0140 Motor grader 14 ft | H4 | 42600 | 98 | 81900 | 155 | 58 | 0 | 58 | 228 | over 80,000 lb gross |
| Total |   |   |   |   |   | 849 | 485 | 364 | 48192 | Dollar figure at left: cost of the permits not bought |
| Limits used are the general Texas legal limits: 102 in wide, 14 ft (168 in) high, 80,000 lb gross. They are not in the folder; confirm them with the permit agent. Gross uses the lightest tractor and trailer in the class. No H3 or H4 load is over 168 in. The register total equals ledger 6510 to the … |   |   |   |   |   |   |   |   |   |   |
| Permit charges, twelve months | State fee | Agent fee | Total |   |   |   |   |   |   |   |
| Needed on deliveries and pickups, all accounts | 99690 | 13032 | 112722 |   |   |   |   |   |   |   |
| Less Colton-Reyes, February to June | -5760 | -738 | -6498 |   |   |   |   |   |   |   |
| Less purchasing network, agent fee | 0 | -1494 | -1494 |   |   |   |   |   |   |   |
| Permit charges billed | 93930 | 10800 | 104730 |   |   |   |   |   |   |   |
| C. Fuel surcharge step |   |   |   |   |   |   |   |   |   |   |
|   | H1 | H2 | H3 | H4 | Total | Note |   |   |   |   |
| Miles on customer hauls | 128752 | 121201 | 82206 | 25592 | 357751 |   |   |   |   |   |
| Gallons on customer hauls | 12398.1 | 15962.5 | 13840.6 | 5265.47 | 47466.7 |   |   |   |   |   |
| Cost of one \$0.10 step |   |   |   |   | 4746.67 |   |   |   |   |   |
| Haul charges billed, new rates |   |   |   |   | 1380414 | Surcharge bills on the billed haul charge, so free and waived hauls bring none |   |   |   |   |
| STEP\_PCT |   |   |   |   | 0.34 | Two decimals. In force today: 0.60 |   |   |   |   |
| In HAUL\_FSC? |   |   |   |   | OK |   |   |   |   |   |
| Steps at the \$3.60 planning index |   |   |   |   | 11 |   |   |   |   |   |
| Surcharge at \$3.60 (%) |   |   |   |   | 3.74 | 6.60 under the step in force |   |   |   |   |
| Surcharge billed, twelve months |   |   |   |   | 51627.5 |   |   |   |   |   |
| Diesel above the peg on customer hauls |   |   |   |   | 52213.3 |   |   |   |   |   |
| Last 12 months: surcharge billed |   |   |   |   | 77305.1 | Ledger 4450 |   |   |   |   |
| Last 12 months: diesel above the peg on customer hauls |   |   |   |   | 52748.1 | Average price paid \$3.61 |   |   |   |   |
| Last 12 months: collected above cost |   |   |   |   | 24557 | FIN-212 3.2: the surcharge is not a source of margin |   |   |   |   |
| Surcharge if 0.60 were left in place |   |   |   |   | 91107.3 |   |   |   |   |   |

**Sheet: Lowboy**

| Lowboys: two trucks do the work of one |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Units 4401 (owned) and 4402 (lease ends March 31, 2027). Outside price: Hays County Heavy Haul quotation 26-1187, firm for 2027, open to January 29, 2027, no minimum. |   |   |   |   |   |   |
| Use of the lowboys, twelve months to October 2026 |   |   |   |   |   |   |
| Driver hours paid, D102 and D128 | 4284 |   |   |   |   |   |
| Trip hours, both lowboys | 1703.57 |   |   |   |   |   |
| Trip hours / hours paid | 0.3977 | Other three classes: 81% to 83% |   |   |   |   |
| Trip hours / one driver's paid hours | 0.7858 | One truck would run at about the same rate as the rest of the fleet |   |   |   |   |
| Days with a lowboy trip (259 working days in the log) | 194 |   |   |   |   |   |
| Days with more than 10 trip hours in total | 70 | These days need the outside hauler, or the haul moves a day |   |   |   |   |
| One-lowboy test: last year's trips on one truck, 10 trip hours a day at most, nothing moved to another day, the rest to HCHH |   |   |   |   |   |   |
|   | Full year | April 1 to January 31 |   |   |   |   |
| Trips sent to HCHH | 97 | 78 |   |   |   |   |
| HCHH charges (\$) | 72177.9 | 55897.9 |   |   |   |   |
| Miles no longer run on our truck | 7534 | 6170 |   |   |   |   |
| Extra overtime hours for D102 | 57 | 47 |   |   |   |   |
| Cost of each way of running lowboys, a full year at 2027 cost (before dispatch and permits, which do not change) |   |   |   |   |   |   |
|   | A. Keep both | B. Return 4402, overflow to HCHH | C. Everything to HCHH | B saves against A, full year | B saves, Apr 1 to Jan 31 |   |
| Drivers | 196045 | 100966 | 0 | 95078.5 | 79232.1 |   |
| Lease and depreciation | 116700 | 57480 | 57480 | 59220 | 49350 |   |
| Insurance and registration | 42934.8 | 21556.2 | 0 | 21378.6 | 17815.5 |   |
| Extra overtime | 0 | 3895.55 | 0 | -3895.55 | -3212.12 |   |
| Diesel, maintenance and tires | 41579.7 | 30965 | 0 | 10614.7 | 8692.96 |   |
| HCHH charges | 0 | 72177.9 | 301616 | -72177.9 | -55897.9 |   |
| Total | 397259 | 287041 | 359096 | 110218 | 95980.5 |   |
| Saving if D128 stays in cost center 640 without a truck |   |   |   | 15139.8 | 16748.4 |   |
| C still carries 4401's depreciation until that truck is sold. Even with it gone, C costs more than B. |   |   |   |   |   |   |
| HCHH charges: zone miles set the rate for customer hauls; half the trip miles for transfers and dry runs; swaps count as two loads plus \$150 same-day; \$125 per hour past one hour at the site. Permits are billed at cost either way. |   |   |   |   |   |   |
| The test is cautious: it moves no haul to a quieter day. Moving even some of them cuts the HCHH charges. The 120 ft boom (012-1200, 37 trips) would ride legally on a hydraulic-tail trailer by weight, width and height; Fleet Engineering should confirm, which would free more lowboy time. |   |   |   |   |   |   |
| Lowboy cost per haul against the new rate and the outside quote (diesel at the peg for our trucks) |   |   |   |   |   |   |
|   | Cost today, two lowboys | Cost on 4401 alone | HCHH quote | Current rate | New rate Feb 1 | Hauls |
| H4 Z1 | 683.594 | 492.671 | 540 | 325 | 420 | 51 |
| H4 Z2 | 823.674 | 598.047 | 540 | 415 | 535 | 168 |
| H4 Z3 | 873.552 | 636.505 | 675 | 510 | 660 | 144 |
| H4 Z4 | 1179.09 | 868.997 | 860 | 700 | 910 | 34 |
| H4 Z5 | 1439.48 | 1069.08 | 1060 | 900 | 1170 | 8 |
| With 4402 gone, cost per haul falls by more than a quarter and lands near the new rates: above them in Zones 1 and 2, a little below in Zones 3 to 5. Under FIN-212 2.2 the lowboy rates and the H4 dry run charge should be re-cut at the next release once the truck is back with the lessor. |   |   |   |   |   |   |
| Dates |   |   |   |   |   |   |
| Lessor must have written notice on 4402 (90 days before March 31, 2027) | December 31, 2026 |   |   |   |   |   |
| If no notice: lease renews 12 months at the same payment (\$) | 59220 |   |   |   |   |   |
| HCHH offer closes | January 29, 2027 |   |   |   |   |   |
| Read the lease for return condition and mileage terms before notice goes out. The folder has only the remark on the Fleet sheet. |   |   |   |   |   |   |

… (4 more sheets in the original file: Stillwater, Waivers, Assumptions, Haul\_Data)

## Memo\_Haul\_Rates\_February\_1.docx

[Open the file](output/Memo_Haul_Rates_February_1.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Christina Hall, Vice President, Operations  
**From:** Logistics Analyst, Central Texas, through Aisha Lane, Director of Logistics  
**Date:** December 18, 2026  
**Subject:** Haul rates for February 1: what they recover and what you need to decide

**Haul will not pay for itself from February 1.** The new rates raise recovery from 55% of cost to about 59%. Stopping sales-rep waivers and returning one lowboy would take it to about 66%. I recommend you sign the rates, make those two decisions, and correct the 100% figure with the executive committee.

##### What you can say to the executive committee

> *“From February 1, haul rates are built from the cost of each class and zone. Over the next twelve months, haul charges should cover about 59% of haul cost, up from 55%. Two further steps, on waivers and on an underused lowboy, can take that to about 66%. With the fuel surcharge and new dry run and permit charges, billings would cover about 76%. Pricing alone cannot reach 100%.”*

| **Twelve months, last year’s volumes**     | **To Oct 2026** | **This release** | **+ no sales-rep waivers** | **+ lowboy returned\*** |
|--------------------------------------------|-----------------|------------------|----------------------------|-------------------------|
| Haul charges billed                        | \$1,210,057     | \$1,380,414      | \$1,470,934                | \$1,470,934             |
| Cost center 640                            | \$2,214,593     | \$2,326,606      | \$2,326,606                | \$2,230,625             |
| **Recovery (FIN-212)**                     | **54.6%**       | **59.3%**        | **63.2%**                  | **65.9%**               |
| With surcharge, dry run and permit charges | 58.1%           | 68.4%            | 72.5%                      | 75.6%                   |

\*Ten months of savings from April 1, if driver D128 moves to an open job outside cost center 640.

**Why not 100%.** If every customer haul were billed at full cost, with no 30% limit, contract or waiver, haul charges would still cover only 76%. The other \$555,000 is swaps for broken machines (\$134,000), yard transfers (\$149,000), dry runs (\$90,000), and permits and above-peg diesel that are charged separately (\$181,000). Contract terms then take \$166,000, the 30% limit \$120,000, waivers \$101,000 and rounding \$5,000.

**Cost is rising too.** It goes up \$112,000 in the forecast: \$64,000 mainly for 2027 wages and insurance, and \$48,000 for permits we should already be buying. At today’s rates, recovery would slip to 52%.

##### The new list rates

| **Current → new** | **Zone 1**    | **Zone 2**    | **Zone 3**    | **Zone 4**    | **Zone 5**      |
|-------------------|---------------|---------------|---------------|---------------|-----------------|
| H1 trailer        | 55 → **70**   | 90 → **115**  | 165 → **175** | 285 → **255** | 420 → **355**   |
| H2 rollback       | 75 → **95**   | 125 → **160** | 215 → **235** | 360 → **335** | 510 → **445**   |
| H3 hydraulic tail | 130 → **165** | 185 → **235** | 300 → **320** | 450 → **445** | 620 → **560**   |
| H4 lowboy         | 325 → **420** | 415 → **535** | 510 → **660** | 700 → **910** | 900 → **1,170** |

Short hauls were billed below cost and long hauls above it, so fourteen rates rise and six fall (green). The 30% limit holds seven below cost (orange). Contract accounts move on their own dates, from February to September.

Customer-caused dry runs will be charged at average cost, \$148.50 to \$1,033.62 by class, and permits at what we pay. The fuel surcharge step drops from 0.60 to 0.34, because last year it collected about \$25,000 more than the fuel cost it covers and FIN-212 does not allow that.

##### What you need to decide

| **Decision**                       | **I recommend**                                                                       | **What it is worth**                                                                                             | **By**                                                                                                                                             |
|------------------------------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Sign the rate release**       | Yes                                                                                   | \$170,000 more in haul charges, \$160,000 in dry run and permit charges, \$26,000 less in surcharge              | **Today**, before notices go. After December 31, Lakeline slips past March 1; after January 2, the other increases slip past February 1            |
| **2. Lowboy 4402**                 | Give notice and return it March 31. Run 4401; send overflow to Hays County Heavy Haul | \$96,000 in the first ten months, \$110,000 a full year. If its driver stays in 640, about \$17,000 and \$15,000 | Lessor must **have** notice by **December 31**, or the lease renews for a year at \$59,220. Send it by December 22. Accept the quote by January 29 |
| **3. Sales-rep waivers (code W1)** | Block the code February 1. FIN-212 already bars it on new contracts                   | Up to \$91,000. All four yards are over the 3% waiver limit; Georgetown is at 9.8%                               | **January 20**, with the rate load                                                                                                                 |
| **4. Stillwater**                  | **No** to flat haul                                                                   | Avoids losing \$49,000                                                                                           | **Today**, before their notice goes                                                                                                                |
| **5. Swaps and transfers**         | Charge them to Fleet                                                                  | Moves \$287,000 out of 640 and lifts recovery to about 76%. Saves the company nothing                            | Before you give the committee a new target                                                                                                         |

**Lowboys.** The two trucks were on trips 40% of the hours we paid their drivers; the other classes run above 80%. One truck can carry most of the work. In a day-by-day test on last year’s trips, 97 of 374 went outside, at about \$72,000 a year. With 4402 gone, cost per lowboy haul falls by more than a quarter, to near the new rates. They should be re-cut to that cost at the next release.

##### Stillwater and Zone 1 and 2 rates: no to both

**Stillwater.** Holding today’s rates would cost \$33,800 on Stillwater. It would also cost \$15,100 on the public purchasing network, whose contract (clause 8.5) gives its 61 members any lower haul rate we sign with someone else. Repeating today’s 12% discount triggers the same clause and costs \$20,700. The release puts Stillwater at list from February 1, which raises its haul bill about 31%, so Zachary should call them before the notice arrives. If he needs a concession, it should be on machine rates, which the clause does not reach. If it must be haul, 5% off list is the deepest flat discount that does not trigger it (\$7,100).

**Zones.** Zachary also asked to hold Zones 1 and 2 and load Zones 4, 5 and the lowboys. FIN-212 does not let one zone carry another, Zones 4 and 5 on the other three classes already bill at or above cost, and the lowboys are at your 30% limit.

##### One problem that should not wait for February

By machine width and weight, 849 loads last year needed a state permit. The register shows none for **364** of them: 232 wide loads on hydraulic-tail trailers, 122 wheel loaders and motor graders on lowboys, and 10 others. The register matches the ledger, so they were not booked elsewhere. I used the general Texas limits; our permit agent should confirm them. Until then, Ebony should hold these loads unless a permit is in hand. The forecast includes the missing \$48,000.

**What could move these numbers.** They assume last year’s volumes, no customers lost to higher short-haul rates, every chargeable dry run and permit billed, and an 11% insurance increase that is still a broker’s estimate. The workbook lists each call I made.

Rate release effective February 1, 2027 approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
