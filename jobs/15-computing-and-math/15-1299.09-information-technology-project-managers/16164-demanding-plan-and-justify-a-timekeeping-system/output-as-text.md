# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Timekeeping\_Business\_Case\_Model.xlsx

[Open the file](output/Timekeeping_Business_Case_Model.xlsx) · Excel workbook, 216 KB

**Sheet: Summary**

| Timekeeping replacement: results and FP-14 tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All figures are live. Change a value on Inputs or a date on Go-live list and this page moves. Dollars are nominal, before tax, measured against carrying on with TempoTrak. |   |   |   |   |   |   |
| FP-14 tests by option, base case |   |   |   |   |   |   |
| Option | Five-year net cash flow | NPV at 8.5% | Payback (months) | ROI | FP-14 3.1 / 3.2 | Verdict |
| A. Carry on with TempoTrak, upgrade to version 9 | - | - | - | - | - | The yardstick. Costs the total shown below. |
| B. Halyard Core, all 148 accounts | 1,208,135.42 | 301682 | 47.1316 | 0.1586 | Pass / Miss | Recommended. Passes NPV, misses payback. |
| C. Core plus Advanced Scheduling, all 148 | 192153 | -572911 | 57.4891 | 0.0194 | Fail / Miss | The module costs more than it saves. |
| D. Core at non-union accounts only | -1,746,917.63 | -1,794,963.42 | None in 5 years | -0.3717 | Fail / Miss | Pays for two systems; higher price per head. |
| E. Core everywhere except Local 88 | -3,069,338.95 | -2,973,661.20 | None in 5 years | -0.4853 | Fail / Miss | Highest loss: nearly all of Halyard's cost and all of TempoTrak's. |
| Five-year cost of carrying on (option A) | 7,544,478.68 |   |   |   |   |   |
| Recommended option: low, base and high |   |   |   |   |   |   |
|   | Low | Base | High |   |   |   |
| Net present value | -2,042,991.65 | 301682 | 1,900,422.03 |   |   |   |
| Payback (months) | None in 5 years | 47.1316 | 37.8847 |   |   |   |
| ROI | -0.1891 | 0.1586 | 0.4304 |   |   |   |
| Five-year net cash flow | -1,599,166.24 | 1,208,135.42 | 3,279,940.18 |   |   |   |
| Fewer paid hours, non-union | 0.006 | 0.012 | 0.015 | Pilot 95% range, against comparable accounts |   |   |
| Savings kept after renewal | 0 | 0.5 | 1 | No evidence in the folder; the full possible range |   |   |
| TempoTrak extension (months) | 3 | 0 | 0 | Local 88 ratifies late, or on time |   |   |
| Overrun beyond contingency | 0.1 | 0 | 0 | Estimates overrun, or hold |   |   |
| Amount requested |   |   |   |   |   |   |
|   | Total | Capital | Expense |   |   |   |
| One-time costs with contingency, FY27 | 3,713,508.25 | 2,305,229.68 | 1,408,278.57 |   |   |   |
| Halyard Core subscription, FY27 to FY31 (cannot be cancelled) | 3,842,986.30 | 0 | 3,842,986.30 |   |   |   |
| Punch history archive, FY28 to FY31 | 63358.8 | 0 | 63358.8 |   |   |   |
| Total requested | 7,619,853.39 | 2,305,229.68 | 5,314,623.70 |   |   |   |
| of which paid in FY27 | 4,424,954.65 |   |   |   |   |   |
| Standby authority, drawn only if Local 88 is late (not in the total) | 500365 |   |   |   |   |   |
| Recommended option, base case, by year |   |   |   |   |   |   |
|   | FY27 | FY28 | FY29 | FY30 | FY31 | Five years |
| Benefits | 288955 | 2,566,755.13 | 2,041,536.36 | 1,959,916.72 | 1,970,825.35 | 8,827,988.81 |
| Project cost | -4,424,954.65 | -754604 | -781592 | -813010 | -845692 | -7,619,853.39 |
| Net cash flow | -4,135,999.40 | 1,812,150.88 | 1,259,944.37 | 1,146,906.70 | 1,125,132.87 | 1,208,135.42 |
| Cumulative | -4,135,999.40 | -2,323,848.52 | -1,063,904.15 | 83002.6 | 1,208,135.42 |   |
| Present value | -3,970,686.48 | 1,603,429.04 | 1,027,488.63 | 862033 | 779417 | 301682 |
| Model checks |   |   |   |   |   |   |
| Every moving account has a date | OK |   |   |   |   |   |
| Every date passes every rule | OK |   |   |   |   |   |
| No wave is over the account or employee limit | OK |   |   |   |   |   |
| Sensitivity base equals Options | OK |   |   |   |   |   |
| Halyard bridge closes to Options | OK |   |   |   |   |   |
| Monthly table closes to Options | OK |   |   |   |   |   |
| Payback month with invoices in their own months | 48 |   |   |   |   |   |
| Halyard total reproduced (their workbook: 45,506,143) | 45,506,143.01 |   |   |   |   |   |

**Sheet: Go-live list**

| Site-by-site go-live list: 148 accounts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field Services and Payroll work from this list. Change only the blue dates; everything else on the row follows, and "Date check" tests the new date against every rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wave | Go-live (Sunday) | Acct No. | Client / site | City | State | Region | CBA | Sector | Hourly employees | Punch method | Wall clocks to install | Survey, install and training start | Last day on TempoTrak | Last lawful day for union notice | First full Halyard pay period ends |
| 1 | 2027-03-14 | 11011 | Bancroft Institute | Boston | MA | 1 | Local 88 | Higher Ed | 91 | Wall clock | 6 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11019 | Bancroft Labs | Boston | MA | 1 | Local 88 | Life Science | 137 | Wall clock | 7 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11035 | Cardigan Labs | Boston | MA | 1 | Local 88 | Life Science | 100 | Wall clock | 5 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11087 | Graniteview Corporate Park | Boston | MA | 1 | Local 88 | Office | 67 | Wall clock | 5 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11100 | Harborgate Institute | Cambridge | MA | 1 | Local 88 | Higher Ed | 73 | Wall clock | 4 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11121 | Hollis Corporate Park | Boston | MA | 1 | Local 88 | Office | 125 | Wall clock | 7 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11127 | Hollis Tower | Boston | MA | 1 | Local 88 | Office | 71 | Wall clock | 4 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11137 | Jessup Health Pavilion | Boston | MA | 1 | Local 88 | Healthcare | 46 | Wall clock | 3 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11158 | Longmeadow Hospital | Boston | MA | 1 | Local 88 | Healthcare | 64 | Wall clock | 3 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11173 | Ravenel Corporate Park | Cambridge | MA | 1 | Local 88 | Office | 52 | Wall clock | 3 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 1 | 2027-03-14 | 11197 | Wainwright Hospital | Cambridge | MA | 1 | Local 88 | Healthcare | 46 | Wall clock | 2 | 2027-02-28 | 2027-03-13 | 2026-12-14 | 2027-03-27 |
| 2 | 2027-03-28 | 11002 | Ashmont Hill Office Park | Boston | MA | 1 | Local 88 | Office | 93 | Wall clock | 5 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11021 | Brackett Office Park | Boston | MA | 1 | Local 88 | Office | 59 | Wall clock | 4 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11029 | Calloway Tower | Cambridge | MA | 1 | Local 88 | Office | 63 | Wall clock | 3 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11043 | Chadbourne Labs | Boston | MA | 1 | Local 88 | Life Science | 44 | Wall clock | 2 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11058 | Fernald Institute | Boston | MA | 1 | Local 88 | Higher Ed | 125 | Wall clock | 7 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11067 | Fernald Office Park | Boston | MA | 1 | Local 88 | Office | 58 | Wall clock | 4 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11105 | Harborgate Tower | Boston | MA | 1 | Local 88 | Office | 34 | Wall clock | 2 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11149 | Lathrop Hospital | Cambridge | MA | 1 | Local 88 | Healthcare | 114 | Wall clock | 6 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11176 | Ravenel University | Boston | MA | 1 | Local 88 | Higher Ed | 75 | Wall clock | 4 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11191 | Ridgeline Plaza | Cambridge | MA | 1 | Local 88 | Office | 126 | Wall clock | 8 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 11221 | Wyndham Center | Boston | MA | 1 | Local 88 | Office | 62 | Wall clock | 4 | 2027-03-14 | 2027-03-27 | 2026-12-28 | 2027-04-10 |
| 2 | 2027-03-28 | 21348 | Pickering Plaza | Somerville | MA | 2 | Non-union | Office | 22 | Mobile app | 0 | 2027-03-14 | 2027-03-27 | None needed | 2027-04-10 |
| 3 | 2027-04-11 | 21242 | Blackfern Mills | Braintree | MA | 2 | Non-union | Industrial | 196 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21246 | Brackett Regional School District | Boston | MA | 2 | Non-union | K-12 | 30 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21269 | Eastlight Municipal Complex | Plymouth | MA | 2 | Non-union | Public | 68 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21309 | Jessup Marketplace | New Bedford | MA | 2 | Non-union | Retail | 45 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21327 | Lockwood Marketplace | Brockton | MA | 2 | Non-union | Retail | 76 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21395 | Sawyer Regional School District | Plymouth | MA | 2 | Non-union | K-12 | 87 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21411 | Sewall Mills | Boston | MA | 2 | Non-union | Industrial | 59 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 21423 | Upland Public Schools | Quincy | MA | 2 | Non-union | K-12 | 106 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 51924 | Goodspeed College | Cranston | RI | 5 | Non-union | Higher Ed | 65 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 51933 | Hathorne Medical Center | Warwick | RI | 5 | Local 1140 | Healthcare | 39 | Wall clock | 2 | 2027-03-28 | 2027-04-10 | 2027-01-11 | 2027-04-24 |
| 3 | 2027-04-11 | 51961 | Pilgrim Public Schools | Cranston | RI | 5 | Non-union | K-12 | 64 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 3 | 2027-04-11 | 51966 | Quimby Health Pavilion | Warwick | RI | 5 | Non-union | Healthcare | 34 | Mobile app | 0 | 2027-03-28 | 2027-04-10 | None needed | 2027-04-24 |
| 4 | 2027-04-25 | 31557 | Hathorne University | Framingham | MA | 3 | Non-union | Higher Ed | 47 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 31572 | Lanternside Plaza | Billerica | MA | 3 | Non-union | Office | 110 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 31595 | Merriam University | Lexington | MA | 3 | Non-union | Higher Ed | 36 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 31648 | Saltmarsh Corporate Park | Waltham | MA | 3 | Non-union | Office | 89 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 31668 | Sewall Labs | Burlington | MA | 3 | Non-union | Life Science | 203 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 31697 | Varnum Distribution Center | Lexington | MA | 3 | Non-union | Industrial | 89 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 61988 | Aldergate Public Schools | Lewiston | ME | 6 | Non-union | K-12 | 61 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 61997 | Ashmont Hill Distribution Center | Portsmouth | NH | 6 | Non-union | Industrial | 28 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 62038 | Kittredge College | Nashua | NH | 6 | Non-union | Higher Ed | 33 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 62060 | Pemberly Galleria | Manchester | NH | 6 | Non-union | Retail | 41 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 62066 | Ridgeline Public Schools | Portsmouth | NH | 6 | Non-union | K-12 | 40 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 4 | 2027-04-25 | 62080 | Weatherbee Transportation Center | Manchester | NH | 6 | Non-union | Public | 98 | Mobile app | 0 | 2027-04-11 | 2027-04-24 | None needed | 2027-05-08 |
| 5 | 2027-05-09 | 31455 | Beckwith Mills | Billerica | MA | 3 | Local 1140 | Industrial | 132 | Wall clock | 7 | 2027-04-25 | 2027-05-08 | 2027-02-08 | 2027-05-22 |
| 5 | 2027-05-09 | 31465 | Blackfern Marketplace | Billerica | MA | 3 | Non-union | Retail | 63 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31471 | Brackett Place | Framingham | MA | 3 | Local 1140 | Office | 45 | Wall clock | 2 | 2027-04-25 | 2027-05-08 | 2027-02-08 | 2027-05-22 |
| 5 | 2027-05-09 | 31494 | Coldbrook Office Park | Burlington | MA | 3 | Non-union | Office | 99 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31522 | Fosdick Hospital | Billerica | MA | 3 | Non-union | Healthcare | 77 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31562 | Ironworks Marketplace | Andover | MA | 3 | Non-union | Retail | 42 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31607 | Millrace Place | Framingham | MA | 3 | Non-union | Office | 68 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31617 | Pemberly Mills | Andover | MA | 3 | Local 1140 | Industrial | 94 | Wall clock | 6 | 2027-04-25 | 2027-05-08 | 2027-02-08 | 2027-05-22 |
| 5 | 2027-05-09 | 31642 | Ridgeline Galleria | Lexington | MA | 3 | Non-union | Retail | 28 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |
| 5 | 2027-05-09 | 31653 | Seabury Place | Waltham | MA | 3 | Non-union | Office | 95 | Mobile app | 0 | 2027-04-25 | 2027-05-08 | None needed | 2027-05-22 |

… (91 more rows and more columns in the original file)

**Sheet: Waves**

| Go-live waves and capacity |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counts come from Go-live list. Limits come from Inputs. |   |   |   |   |   |   |   |   |   |   |
| Wave | Go-live (Sunday) | Accounts | Employees | Local 88 employees | Local 1140 employees | Non-union employees | Wall clocks | Account limit | Employee limit | What is in it |
| 1 | 2027-03-14 | 11 | 872 | 872 | 0 | 0 | 49 | OK | OK | Local 88, Boston and Cambridge. Must land before April 1. |
| 2 | 2027-03-28 | 12 | 875 | 853 | 0 | 22 | 49 | OK | OK | Local 88 again; Region 2 fills the twelfth place. |
| 3 | 2027-04-11 | 12 | 869 | 0 | 39 | 830 | 2 | OK | OK | Non-exterior sites in Regions 2 and 5. |
| 4 | 2027-04-25 | 12 | 875 | 0 | 0 | 875 | 0 | OK | OK | Snow season over. Regions 3 and 6, non-union. |
| 5 | 2027-05-09 | 12 | 873 | 0 | 271 | 602 | 15 | OK | OK | Region 3. |
| 6 | 2027-05-23 | 12 | 809 | 0 | 453 | 356 | 27 | OK | OK | Regions 4 and 5. Decide on the TempoTrak notice this week. |
| 7 | 2027-06-06 | 12 | 872 | 0 | 650 | 222 | 38 | OK | OK | Region 2. |
| 8 | 2027-06-20 | 12 | 874 | 0 | 478 | 396 | 27 | OK | OK | Region 3. |
| 9 | 2027-07-04 | 12 | 870 | 0 | 725 | 145 | 38 | OK | OK | Region 3. Holiday weekend: crews confirm site access. |
| 10 | 2027-07-18 | 12 | 869 | 0 | 605 | 264 | 35 | OK | OK | Region 4. |
| 11 | 2027-08-01 | 12 | 874 | 558 | 209 | 107 | 41 | OK | OK | Local 88 resumes, with Region 2. |
| 12 | 2027-08-15 | 12 | 873 | 556 | 0 | 317 | 32 | OK | OK | Local 88 finishes, with Region 6. |
| 13 | 2027-08-29 | 5 | 182 | 0 | 116 | 66 | 6 | OK | OK | Five sites. Space kept for Local 88 sites if ratification slips. |
|   | Total | 148 | 10587 | 2839 | 3546 | 4202 | 359 |   |   |   |
| Checks |   |   |   |   |   |   |   |   |   |   |
| Every moving account has a date |   |   |   |   | OK |   |   |   |   |   |
| Every date passes every rule |   |   |   |   | OK |   |   |   |   |   |
| Fewest pay periods the account limit allows |   |   |   |   | 13 |   |   |   |   |   |
| Pay periods between handover and the last safe switch |   |   |   |   | 13 |   |   |   |   |   |

**Sheet: Not moving**

| Accounts on the register that do not move to Halyard |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each contract ends before the first go-live. They stay on TempoTrak until their last day and are not on Schedule A. |   |   |   |   |   |   |   |
| Acct No. | Client / site | City | CBA | Employees | Contract ends | Register note | Why it does not move |
| 51974 | Upland Logistics Park | Cranston | Non-union | 35 | 2026-09-30 | Property sold | Contract ends before the first go-live |
| 62005 | Cardigan Plaza | Portsmouth | Non-union | 60 | 2026-10-31 | Lost at rebid | Contract ends before the first go-live |
| 41752 | Calloway Place | New Haven | Non-union | 62 | 2026-11-30 | Property sold | Contract ends before the first go-live |
| 21259 | Chadbourne Plaza | New Bedford | Local 1140 | 44 | 2026-12-31 | We declined to rebid | Contract ends before the first go-live |
| 41869 | Tarbell Hospital | Hartford | Local 1140 | 63 | 2026-12-31 | Client insourcing | Contract ends before the first go-live |
| 11095 | Greystone Place | Boston | Local 88 | 38 | 2027-01-31 | Property sold | Contract ends before the first go-live |
| 21301 | Hollis Courthouse | Fall River | Local 1140 | 68 | 2027-02-28 | Lost at rebid | Contract ends before the first go-live |
|   |   | 7 | Total | 370 |   |   |   |
| Jessup Health Pavilion (11137) is also marked Not renewing, but its crew works through December 31, 2027, after TempoTrak closes. It moves. |   |   |   |   |   |   |   |

**Sheet: Key dates**

| Key dates, worked out from the contracts |   |   |   |
|---|---|---|---|
| Dates in black are formulas. |   |   |   |
| Event | Date | Owner | Basis |
| Committee papers due | 2026-09-17 | Debra Reyes | FP-14 s.1 |
| Capital Committee meets | 2026-09-24 | Committee | FP-14 s.1 |
| Last day to sign at the quoted price | 2026-09-30 | Lars Kim | Order form; keeps the Effective Date at October 1 |
| Halyard Effective Date; first invoice | 2026-10-01 | Halyard | s.1.3 |
| Design decisions complete | 2026-10-28 | Amanda Mejia, HRIS | s.4.1, weeks 1 to 4. Each day late moves handover a day (s.4.3). |
| Union notices sent (plan) | 2026-11-20 | Joe Allen | Covers every union site with its own date. 100 days before the first crew is on site. |
| Last lawful day to give notice for wave 1 | 2026-12-14 | Joe Allen | Local 88 art. 22.1 |
| Production handover | 2027-03-04 | Halyard | s.4.1, 22 weeks |
| First go-live | 2027-03-14 | All | First pay-period start after handover |
| Days of slack between handover and first go-live | 10 |   |   |
| Local 88 go-lives stop | 2027-04-01 | Joe Allen | Allen, August 13 |
| TempoTrak notice sent by courier (plan) | 2027-05-26 | Marcus Morgan | One week before the deadline |
| Last day for TempoTrak notice | 2027-06-02 | Debra Reyes | Corvane s.9.2: 120 days before the term ends; courier or certified mail, not email. Cannot be withdrawn (s.9.3). |
| Local 88 ratification expected | 2027-07-16 | Joe Allen |   |
| Local 88 go-lives resume | 2027-08-01 | All | Two weeks after ratification, so no clocks go up before it |
| Last go-live | 2027-08-29 | All | Go-live list |
| Decide on a TempoTrak extension | 2027-09-03 | Lars Kim |   |
| Last day to ask Corvane for month-to-month | 2027-09-15 | Marcus Morgan | Corvane s.9.4. Corvane must have received the request. |
| TempoTrak run-off ends | 2027-09-25 | Amanda Mejia | Mejia 4: 28 days |
| TempoTrak closed; all access ends | 2027-09-30 | Arjun Henry | Corvane s.9.5 |
| Four coordinator positions leave the budget | 2028-01-01 | Amanda Mejia | One full quarter after TempoTrak closes |
| Finance benefits check | 2028-08-29 | Lars Kim | FP-14 s.5 |
| Last day to add Advanced Scheduling at the quoted price | 2028-09-30 | Terrence Wheeler | Order form s.1.4 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = a number typed in from a source document or an assumption. Everything else in the workbook is a formula. |   |   |   |
| Finance rules (FP-14) | Value | Unit | Source or reason |
| Discount rate, mid-year | 0.085 |   | FP-14 2.3 |
| Contingency on one-time costs | 0.1 |   | FP-14 2.5. Not applied to subscriptions. |
| Payback limit | 36 | months | FP-14 3.2, from October 1, 2026 |
| Dates | Value | Unit | Source or reason |
| Halyard Effective Date | 2026-10-01 |   | Order form s.1, if signed by September 30, 2026 |
| Weeks from Effective Date to production handover | 22 | weeks | Order form s.4.1 |
| First go-live: first pay-period start after handover | 2027-03-14 |   | Pay periods start January 3, 2027 and every 14 days (Mejia 1). Order form s.4.2. |
| First pay period of 2027 | 2027-01-03 |   | Mejia 1 |
| Days after go-live before savings count | 14 | days | Pilot: edits were down to a handful a day by week three |
| Union notice, calendar days before first use | 90 | days | Local 88 art. 22.1; Local 1140 art. 19.1 |
| TempoTrak run-off after the last account switches | 28 | days | Mejia 4: two full pay periods |
| Local 88: go-lives stop from | 2027-04-01 |   | Allen, August 13 |
| Local 88: expected ratification | 2027-07-16 |   | Allen: "I expect it, I do not promise it" |
| Local 88: first go-live after ratification | 2027-08-01 |   | Crews install in the two weeks before go-live (Henry). No clocks go up at a Local 88 site until the agreement is ratified. |
| Payroll year-end freeze starts | 2027-12-13 |   | Mejia 3. Runs to January 31. |
| Last day install crews are available | 2027-09-30 |   | Henry: both crews move to access control on October 1, 2027 |
| Capacity limits | Value | Unit | Source or reason |
| Employees switching in one pay period | 900 |   | Mejia 2 |
| Accounts per pay period | 12 |   | Henry, any size |
| Savings in paid hours | Value | Unit | Source or reason |
| Reduction in paid hours, non-union accounts: base | 0.012 |   | Measured on tab Pilot: pilot accounts against comparable Region 3 accounts in the same weeks |
| Reduction in paid hours: low | 0.006 |   | Bottom of the 95% range on tab Pilot |
| Reduction in paid hours: high | 0.015 |   | Top of the 95% range on tab Pilot |
| Reduction in paid hours, union accounts | 0 |   | Both agreements pay the posted shift (Local 88 art. 11.4; Local 1140 art. 9.1). The pilot shows no measurable effect at Local 1140 sites. |
| Share of savings kept after a fixed-price or GMP contract renews: base | 0.5 |   | ASSUMPTION. The register says fixed prices are re-set at renewal. Nothing in the folder shows how much is given back. Half is the midpoint. |
| Share kept after renewal: low | 0 |   | Client takes all of it at renewal |
| Share kept after renewal: high | 1 |   | Client takes none of it |
| Share of savings kept, fixed-price (FP) | 1 |   | Register codes |
| Share of savings kept, guaranteed maximum (GMP) | 0.5 |   | Register codes: amounts under the maximum are shared 50/50. Assumes accounts run under the maximum. |
| Share of savings kept, cost-plus (CPP, CPF) | 0 |   | Register codes: payroll is billed at actual cost. On CPP we also lose the percentage fee on the saved cost. |
| Overtime reduction with Advanced Scheduling | 0.15 |   | Pilot: five sites with the module against accounts not in the pilot. Generous: 10% against pilot sites without it. |
| Part of overtime pay saved when the shift is filled at straight time | 0.5 | x rate | The hours are still worked; only the extra half of time-and-a-half is saved |
| Pay rates and burden (Corporate Finance, July 31, 2026) | Value | Unit | Source or reason |
| Hourly wage escalator, each October 1 from 2026 | 0.03 |   | Register rates are FY26 |
| Salaried merit, each October 1 from 2027 | 0.03 |   | FY27 salaried costs are already at FY27 level |
| FICA, employer | 0.0765 |   | All wages |
| Unemployment, PFML and similar | 0.021 |   | All wages |
| Workers' compensation | 0.042 |   | Straight-time value only |
| Burden that moves with a non-union hour | 0.1395 |   | Medical and PTO are paid per employee whatever hours are worked, so the 34% blended rate overstates the saving |
| Burden that moves with the overtime premium | 0.0975 |   | Workers' compensation and union funds exclude the premium |
| Local 88 funds | 5.35 | \$/hour | Used for training time |
| Local 1140 funds | 3.6 | \$/hour | Used for training time |
| TempoTrak, FY27 cost | Value | Unit | Source or reason |
| Corvane license and support | 618000 | \$ | Henry. Enterprise fee. FY27 is committed. |
| Database license and hosting | 142000 | \$ | Henry. Ends September 30, 2027 if every site is off. |
| Wall clock maintenance | 189000 | \$ | Henry. At renewal we pay for clocks still in use. |
| Growth a year on each line | 0.05 |   | Henry; Corvane agreement s.3.2 |
| Not counted: data center allocation | 176000 | \$ | A corporate charge on rack count. The company still pays for the data center. |
| Not counted: system administrator | 131000 | \$ | Same person, same workload, will run Halyard |
| Version 9 upgrade, FY28 | 520000 | \$ | Henry: needed by March 31, 2028 if TempoTrak is still running. 10% contingency added, same as our own one-time costs. |
| Month-to-month charge after the term | 1.5 | x 1/12 fee | Corvane s.9.4, up to three months |
| Payroll coordinators | Value | Unit | Source or reason |
| Positions removed | 4 |   | Mejia 5: agreed retirements. The other five of the nine are kept on other work, so no cash. |
| Loaded cost each, FY27 | 81400 | \$ | Mejia 5 |
| Months of saving in FY28 | 9 | months | TempoTrak off by September 30, 2027; positions leave one full quarter later, January 1, 2028 |
| Halyard prices (order form HW-20418) | Value | Unit | Source or reason |
| Core, 10,000 or more employees | 5.6 | \$/emp/month | Order form s.1. One price for every employee on Schedule A. |

… (28 more rows in the original file)

**Sheet: Options**

| Options and cases: five-year cash flows |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Incremental to carrying on with TempoTrak (FP-14 2.2). Benefits positive, costs negative. |   |   |   |   |   |   |   |
| Option B, Halyard Core at all 148 accounts: BASE CASE (recommended) | FY27 | FY28 | FY29 | FY30 | FY31 | Five years | Notes |
| Reduction in paid hours, non-union | 0.012 |   |   |   |   |   |   |
| Share kept after renewal | 0.5 |   |   |   |   |   |   |
| Overtime reduction | 0 |   |   |   |   |   |   |
| Advanced Scheduling (1 = yes) | 0 |   |   |   |   |   |   |
| Months TempoTrak runs past September 2027 | 0 |   |   |   |   |   |   |
| Overrun beyond contingency | 0 |   |   |   |   |   |   |
| Fewer paid hours, net of lost fees | 288955 | 746779 | 649835 | 505539 | 450844 | 2,641,952.13 |   |
| Less overtime premium, net of lost fees | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Corvane fee avoided | 0 | 648900 | 681345 | 715412 | 751183 | 2,796,840.11 | From FY28: the FY27 invoice is due October 1, 2026 |
| Database and hosting avoided | 0 | 149100 | 156555 | 164383 | 172602 | 642640 |   |
| Clock maintenance avoided | 0 | 198450 | 208372 | 218791 | 229731 | 855344 |   |
| Version 9 upgrade avoided, with contingency | 0 | 572000 | 0 | 0 | 0 | 572000 | Only if TempoTrak is fully off by March 31, 2028 |
| Four payroll coordinator positions | 0 | 251526 | 345429 | 355792 | 366466 | 1,319,212.62 | From January 1, 2028; needs every site off TempoTrak |
| Total benefits | 288955 | 2,566,755.13 | 2,041,536.36 | 1,959,916.72 | 1,970,825.35 | 8,827,988.81 |   |
| One-time costs | -3,375,916.59 | 0 | 0 | 0 | 0 | -3,375,916.59 | Tab Costs |
| Contingency, 10% | -337592 | 0 | 0 | 0 | 0 | -337592 |   |
| Overrun beyond contingency | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Halyard Core subscription | -711446 | -739904 | -766157 | -796803 | -828675 | -3,842,986.30 | All Schedule A employees from October 1, 2026 |
| Advanced Scheduling subscription | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Punch history archive | 0 | -14700 | -15435 | -16206.8 | -17017.1 | -63358.8 |   |
| TempoTrak extension and extra staff | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Total project cost | -4,424,954.65 | -754604 | -781592 | -813010 | -845692 | -7,619,853.39 |   |
| Net cash flow | -4,135,999.40 | 1,812,150.88 | 1,259,944.37 | 1,146,906.70 | 1,125,132.87 | 1,208,135.42 |   |
| Cumulative | -4,135,999.40 | -2,323,848.52 | -1,063,904.15 | 83002.6 | 1,208,135.42 |   |   |
| Discount factor, mid-year | 0.96 | 0.8848 | 0.8155 | 0.7516 | 0.6927 |   |   |
| Present value | -3,970,686.48 | 1,603,429.04 | 1,027,488.63 | 862033 | 779417 | 301682 |   |
| Payback month (working) | 0 | 0 | 0 | 47.1316 | 0 |   |   |
| Net present value at 8.5% | 301682 |   |   |   |   |   |   |
| Payback, months from October 1, 2026 | 47.1316 |   |   |   |   |   |   |
| ROI, five-year net cash flow / project cost | 0.1586 |   |   |   |   |   |   |
| Option B: LOW CASE | FY27 | FY28 | FY29 | FY30 | FY31 | Five years | Notes |
| Reduction in paid hours, non-union | 0.006 |   |   |   |   |   |   |
| Share kept after renewal | 0 |   |   |   |   |   |   |
| Overtime reduction | 0 |   |   |   |   |   |   |
| Advanced Scheduling (1 = yes) | 0 |   |   |   |   |   |   |
| Months TempoTrak runs past September 2027 | 3 |   |   |   |   |   |   |
| Overrun beyond contingency | 0.1 |   |   |   |   |   |   |
| Fewer paid hours, net of lost fees | 142609 | 331074 | 221658 | 64516.7 | -3408.38 | 756449 |   |
| Less overtime premium, net of lost fees | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Corvane fee avoided | 0 | 648900 | 681345 | 715412 | 751183 | 2,796,840.11 | From FY28: the FY27 invoice is due October 1, 2026 |
| Database and hosting avoided | 0 | 149100 | 156555 | 164383 | 172602 | 642640 |   |
| Clock maintenance avoided | 0 | 198450 | 208372 | 218791 | 229731 | 855344 |   |
| Version 9 upgrade avoided, with contingency | 0 | 572000 | 0 | 0 | 0 | 572000 | Only if TempoTrak is fully off by March 31, 2028 |
| Four payroll coordinator positions | 0 | 167684 | 345429 | 355792 | 366466 | 1,235,370.62 | From January 1, 2028; needs every site off TempoTrak |
| Total benefits | 142609 | 2,067,207.63 | 1,613,359.69 | 1,518,894.75 | 1,516,572.72 | 6,858,644.05 |   |
| One-time costs | -3,375,916.59 | 0 | 0 | 0 | 0 | -3,375,916.59 | Tab Costs |
| Contingency, 10% | -337592 | 0 | 0 | 0 | 0 | -337592 |   |
| Overrun beyond contingency | -337592 | 0 | 0 | 0 | 0 | -337592 |   |
| Halyard Core subscription | -711446 | -739904 | -766157 | -796803 | -828675 | -3,842,986.30 | All Schedule A employees from October 1, 2026 |
| Advanced Scheduling subscription | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Punch history archive | 0 | -14700 | -15435 | -16206.8 | -17017.1 | -63358.8 |   |
| TempoTrak extension and extra staff | 0 | -500365 | 0 | 0 | 0 | -500365 |   |
| Total project cost | -4,762,546.31 | -1,254,969.51 | -781592 | -813010 | -845692 | -8,457,810.29 |   |
| Net cash flow | -4,619,937.05 | 812238 | 831768 | 705885 | 670880 | -1,599,166.24 |   |
| Cumulative | -4,619,937.05 | -3,807,698.92 | -2,975,931.22 | -2,270,046.48 | -1,599,166.24 |   |   |
| Discount factor, mid-year | 0.96 | 0.8848 | 0.8155 | 0.7516 | 0.6927 |   |   |
| Present value | -4,435,281.50 | 718685 | 678309 | 530554 | 464741 | -2,042,991.65 |   |

… (142 more rows in the original file)

**Sheet: Costs**

| One-time costs, GAAP split and the amount requested |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| FY27 dollars, all paid before September 30, 2027. Halyard fees are from order form HW-20418. |   |   |   |   |   |   |   |   |   |   |
| Scope of each option |   |   |   |   |   |   |   |   |   |   |
|   |   |   | B: Core, all 148 (recommended) | C: Core + Advanced Scheduling | D: Core, non-union only | E: Core, all but Local 88 |   |   |   |   |
| Non-union in scope (1 = yes) |   |   | 1 | 1 | 1 | 1 |   |   |   |   |
| Local 1140 in scope |   |   | 1 | 1 | 0 | 1 |   |   |   |   |
| Local 88 in scope |   |   | 1 | 1 | 0 | 0 |   |   |   |   |
| Accounts |   |   | 148 | 148 | 68 | 117 |   |   |   |   |
| Employees at signature |   |   | 10587 | 10587 | 4202 | 7748 |   |   |   |   |
| Employees from FY29, after Jessup Health Pavilion ends |   |   | 10541 | 10541 | 4202 | 7748 |   |   |   |   |
| Wall clocks to buy (union sites) |   |   | 359 | 359 | 0 | 199 |   |   |   |   |
| TempoTrak clocks retired, share of all |   |   | 1 | 1 | 0.3635 | 0.7163 |   |   |   |   |
| Core price, \$ per employee per month |   |   | 5.6 | 5.6 | 7.95 | 6.3 |   |   |   |   |
| One-time costs |   |   |   |   |   |   |   |   |   |   |
|   | Quantity (B) | Unit cost | B: Core, all 148 (recommended) | C: Core + Advanced Scheduling | D: Core, non-union only | E: Core, all but Local 88 | Capital share (B) | B: capital | B: expense | How the Controller is likely to book it (ASC 350-40, ASC 360) |
| 3a Configuration |   |   | 568000 | 568000 | 568000 | 568000 | 1 | 568000 | 0 | Capital: configuration of hosted software |
| 3b Interfaces: payroll, billing, HR |   |   | 392000 | 392000 | 392000 | 392000 | 1 | 392000 | 0 | Capital: interface coding |
| 3c Testing, with parallel payroll |   |   | 164000 | 164000 | 164000 | 164000 | 1 | 164000 | 0 | Capital: testing before go-live |
| 3d Data conversion |   |   | 186000 | 186000 | 186000 | 186000 | 0 | 0 | 186000 | Expense: data conversion |
| 3e Change management |   |   | 118000 | 118000 | 118000 | 118000 | 0 | 0 | 118000 | Expense: training and communications |
| 3f Halyard project management |   |   | 212000 | 212000 | 212000 | 212000 | 0.7871 | 166868 | 45131.7 | Split in proportion to 3a to 3e |
| 3g Site training visits | 148 | 1450 | 214600 | 214600 | 98600 | 169650 | 0 | 0 | 214600 | Expense: training |
| Wall clocks and installation | 359 | 1805 | 647995 | 647995 | 0 | 359195 | 1 | 647995 | 0 | Capital: equipment |
| Advanced Scheduling services |   |   | 0 | 286000 | 0 | 0 | 1 | 0 | 0 | Not bought |
| Integration analyst, contractor |   |   | 156800 | 156800 | 156800 | 156800 | 1 | 156800 | 0 | Capital: interface work by a contractor |
| Payroll analysts, agency |   |   | 250240 | 250240 | 250240 | 250240 | 0 | 0 | 250240 | Expense: backfill |
| Field technicians, agency |   |   | 131040 | 131040 | 60207.6 | 103592 | 0 | 0 | 131040 | Expense. The part spent hanging clocks could be capital. |
| Hourly employees' training pay | 10587 |   | 222842 | 222842 | 72407.5 | 150314 | 0 | 0 | 222842 | Expense: training |
| Trainer travel | 148 | 300 | 44400 | 44400 | 20400 | 35100 | 0 | 0 | 44400 | Expense: training |
| Punch history export |   |   | 68000 | 68000 | 0 | 0 | 0 | 0 | 68000 | Expense: data conversion |
| One-time costs before contingency |   |   | 3,375,916.59 | 3,661,916.59 | 2,298,655.11 | 2,864,890.98 |   | 2,095,663.35 | 1,280,253.24 |   |
| Contingency, 10% |   |   | 337592 | 366192 | 229866 | 286489 |   | 209566 | 128025 |   |
| One-time costs requested |   |   | 3,713,508.25 | 4,028,108.25 | 2,528,520.63 | 3,151,380.08 |   | 2,305,229.68 | 1,408,278.57 |   |
| Amount requested, recommended option |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Total | Capital | Expense |   |   |   |   |   |
| One-time costs with contingency, FY27 |   |   | 3,713,508.25 | 2,305,229.68 | 1,408,278.57 |   |   |   |   |   |
| Halyard Core subscription, FY27 to FY31 (cannot be cancelled) |   |   | 3,842,986.30 | 0 | 3,842,986.30 |   |   |   |   |   |
| Punch history archive, FY28 to FY31 |   |   | 63358.8 | 0 | 63358.8 |   |   |   |   |   |
| Total requested |   |   | 7,619,853.39 | 2,305,229.68 | 5,314,623.70 |   |   |   |   |   |
| of which paid in FY27 |   |   | 4,424,954.65 |   |   |   |   |   |   |   |
| Standby authority, drawn only if Local 88 is late (not in the total) |   |   | 500365 |   | 500365 |   |   |   |   |   |
| Notes required by FP-14 |   |   |   |   |   |   |   |   |   |   |
| Existing salaried staff time, not in the cash flows (2.4) |   |   | 447316 |   |   |   |   |   |   |   |
| Pilot cost to June 2026, already spent, not in the cash flows (2.2) |   |   | 386400 |   |   |   |   |   |   |   |
| Capital costs of hosted software go on the balance sheet and are written off over the five-year term as operating expense. The Controller has not yet confirmed this split. |   |   |   |   |   |   |   |   |   |   |
| If the rollout runs past September 30, 2027 |   |   |   |   |   |   |   |   |   |   |
| Corvane month-to-month, per month |   |   | 77250 |   |   |   |   |   |   |   |
| Database and clock maintenance, per month at FY28 rates |   |   | 28962.5 |   |   |   |   |   |   |   |
| Cost of each month, with contingency |   |   | 116834 |   |   |   |   |   |   |   |
| Three months, with extra staff and contingency |   |   | 500365 |   |   |   |   |   |   |   |
| One more quarter of four coordinators, FY28 |   |   | 83842 |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| What moves the answer |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One change at a time to the recommended option, base case. NPV over FY27 to FY31. |   |   |   |   |   |   |   |   |   |   |
| Present values used below |   |   |   |   |   |   |   |   |   |   |
| Hours: our share in current term, per 100% | 114,837,045.28 |   |   |   |   |   |   |   |   |   |
| Hours: our share after renewal, per 100% | 141,152,057.62 |   |   |   |   |   |   |   |   |   |
| Hours: fee lost, per 100% | 5,379,751.71 |   |   |   |   |   |   |   |   |   |
| TempoTrak running costs avoided | 3,359,711.85 |   |   |   |   |   |   |   |   |   |
| Version 9 avoided | 506118 |   |   |   |   |   |   |   |   |   |
| Coordinators | 1,025,535.82 |   |   |   |   |   |   |   |   |   |
| One-time costs before contingency | -3,240,983.64 |   |   |   |   |   |   |   |   |   |
| Subscription | -3,135,437.77 |   |   |   |   |   |   |   |   |   |
| Archive | -49563.7 |   |   |   |   |   |   |   |   |   |
| Change | Hours reduction | Kept after renewal | Contingency + overrun | Months past Sept 2027 | Positions | Upgrade avoided (1/0) | Price step (\$) | NPV | Change from base | Comment |
| Base case | 0.012 | 0.5 | 0.1 | 0 | 4 | 1 | 0 | 301682 | 0 |   |
| Hours fall 0.6%, not 1.2% | 0.006 | 0.5 | 0.1 | 0 | 4 | 1 | 0 | -778518 | -1,080,199.93 | Bottom of the pilot range |
| Hours fall 1.5% | 0.015 | 0.5 | 0.1 | 0 | 4 | 1 | 0 | 841782 | 540100 | Top of the pilot range |
| No hours saved at all | 0 | 0.5 | 0.1 | 0 | 4 | 1 | 0 | -1,858,718.24 | -2,160,399.87 | Avoided costs alone do not repay the project in five years |
| Clients take all the savings at renewal | 0.012 | 0 | 0.1 | 0 | 4 | 1 | 0 | -545231 | -846912 | The largest assumption in the case |
| Clients take none at renewal | 0.012 | 1 | 0.1 | 0 | 4 | 1 | 0 | 1,148,593.97 | 846912 |   |
| One-time costs run 10% over, beyond contingency | 0.012 | 0.5 | 0.2 | 0 | 4 | 1 | 0 | -22416.7 | -324098 |   |
| Local 88 late: TempoTrak runs to December 31, 2027 | 0.012 | 0.5 | 0.1 | 3 | 4 | 1 | 0 | -215237 | -516919 | Uses all three months under Corvane s.9.4 |
| Coordinator positions are not removed | 0.012 | 0.5 | 0.1 | 0 | 0 | 1 | 0 | -723854 | -1,025,535.82 | Also what happens if a few sites stay on TempoTrak |
| Head count slips to 9,999 from FY28 | 0.012 | 0.5 | 0.1 | 0 | 4 | 1 | 0.7 | 140026 | -161656 | Price goes from \$5.60 to \$6.30 for everyone |
| TempoTrak notice missed on June 2, 2027: FY28 is renewed |   |   |   |   |   |   |   | -802554 | -1,104,235.30 | A full year of TempoTrak fees, and coordinators stay to the end of FY28 |
| Break-even points |   |   |   |   |   |   |   |   |   |   |
| Share kept after renewal at which NPV is zero |   |   |   |   |   |   |   | 0.3219 |   |   |
| Reduction in paid hours at which NPV is zero |   |   |   |   |   |   |   | 0.0103 |   |   |
| Overtime reduction at which Advanced Scheduling pays for itself |   |   |   |   |   |   |   | 0.2782 |   | The pilot measured 15% |
| Advanced Scheduling: change in NPV |   |   |   |   |   |   |   | -874593 |   |   |
| The same, if we kept every dollar past renewal |   |   |   |   |   |   |   | -440524 |   |   |
| Yearly saving in FY29 with no hours saved (avoided costs less subscription and archive) |   |   |   |   |   |   |   | 610110 |   |   |
| Check: base NPV here equals tab Options |   |   |   |   |   |   |   | OK |   |   |

**Sheet: Monthly payback**

| Recommended option, base case, month by month |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Checks payback with invoices in the month they fall due. Month 1 is October 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Payback month |   |   | 48 | Subscription and Corvane fall in October; version 9 in March 2028; coordinators from January 2028; FY27 hours savings from April; the rest evenly. |   |   |   |   |   |   |   |   |
| Month |   | FY | Subscription | One-time | Archive | Corvane avoided | Database, clocks | Version 9 | Coordinators | Paid hours | Net | Cumulative |
| 1 | 2026-10-01 | FY27 | -711446 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -1,020,905.42 | -1,020,905.42 |
| 2 | 2026-11-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -309459 | -1,330,364.44 |
| 3 | 2026-12-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -309459 | -1,639,823.46 |
| 4 | 2027-01-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -309459 | -1,949,282.48 |
| 5 | 2027-02-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -309459 | -2,258,741.50 |
| 6 | 2027-03-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 0 | -309459 | -2,568,200.52 |
| 7 | 2027-04-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -2,829,500.34 |
| 8 | 2027-05-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -3,090,800.15 |
| 9 | 2027-06-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -3,352,099.96 |
| 10 | 2027-07-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -3,613,399.77 |
| 11 | 2027-08-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -3,874,699.58 |
| 12 | 2027-09-01 | FY27 | 0 | -309459 | 0 | 0 | 0 | 0 | 0 | 48159.2 | -261300 | -4,135,999.40 |
| 13 | 2027-10-01 | FY28 | -739904 | 0 | -1225 | 648900 | 28962.5 | 0 | 0 | 62231.6 | -1035.16 | -4,137,034.56 |
| 14 | 2027-11-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 0 | 62231.6 | 89969.1 | -4,047,065.46 |
| 15 | 2027-12-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 0 | 62231.6 | 89969.1 | -3,957,096.37 |
| 16 | 2028-01-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -3,839,179.94 |
| 17 | 2028-02-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -3,721,263.51 |
| 18 | 2028-03-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 572000 | 27947.3 | 62231.6 | 689916 | -3,031,347.09 |
| 19 | 2028-04-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,913,430.66 |
| 20 | 2028-05-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,795,514.23 |
| 21 | 2028-06-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,677,597.80 |
| 22 | 2028-07-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,559,681.38 |
| 23 | 2028-08-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,441,764.95 |
| 24 | 2028-09-01 | FY28 | 0 | 0 | -1225 | 0 | 28962.5 | 0 | 27947.3 | 62231.6 | 117916 | -2,323,848.52 |
| 25 | 2028-10-01 | FY29 | -766157 | 0 | -1286.25 | 681345 | 30410.6 | 0 | 28785.8 | 54152.9 | 27251 | -2,296,597.48 |
| 26 | 2028-11-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -2,184,534.45 |
| 27 | 2028-12-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -2,072,471.42 |
| 28 | 2029-01-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,960,408.39 |
| 29 | 2029-02-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,848,345.36 |
| 30 | 2029-03-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,736,282.33 |
| 31 | 2029-04-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,624,219.30 |
| 32 | 2029-05-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,512,156.27 |
| 33 | 2029-06-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,400,093.24 |
| 34 | 2029-07-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,288,030.21 |
| 35 | 2029-08-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,175,967.18 |
| 36 | 2029-09-01 | FY29 | 0 | 0 | -1286.25 | 0 | 30410.6 | 0 | 28785.8 | 54152.9 | 112063 | -1,063,904.15 |
| 37 | 2029-10-01 | FY30 | -796803 | 0 | -1350.56 | 715412 | 31931.2 | 0 | 29649.3 | 42128.2 | 20967.1 | -1,042,937.02 |
| 38 | 2029-11-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -940579 |
| 39 | 2029-12-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -838221 |
| 40 | 2030-01-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -735863 |
| 41 | 2030-02-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -633504 |
| 42 | 2030-03-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -531146 |
| 43 | 2030-04-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -428788 |
| 44 | 2030-05-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -326430 |
| 45 | 2030-06-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -224072 |
| 46 | 2030-07-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -121714 |
| 47 | 2030-08-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | -19355.6 |
| 48 | 2030-09-01 | FY30 | 0 | 0 | -1350.56 | 0 | 31931.2 | 0 | 29649.3 | 42128.2 | 102358 | 83002.6 |
| 49 | 2030-10-01 | FY31 | -828675 | 0 | -1418.09 | 751183 | 33527.7 | 0 | 30538.8 | 37570.4 | 22726.3 | 105729 |
| 50 | 2030-11-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 205948 |
| 51 | 2030-12-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 306166 |
| 52 | 2031-01-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 406385 |
| 53 | 2031-02-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 506604 |
| 54 | 2031-03-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 606823 |
| 55 | 2031-04-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 707042 |
| 56 | 2031-05-01 | FY31 | 0 | 0 | -1418.09 | 0 | 33527.7 | 0 | 30538.8 | 37570.4 | 100219 | 807260 |

… (5 more rows in the original file)

**Sheet: Halyard bridge**

| From Halyard's \$45.5 million to our number |   |   |   |   |
|---|---|---|---|---|
| Halyard inputs (value workbook, July 22, 2026) |   |   |   |   |
| Hourly employees | 10957 |   |   |   |
| Annual paid hours | 14823440 |   |   |   |
| Average hourly rate | 21.76 |   |   |   |
| Burden | 0.34 |   |   |   |
| Annual overtime hours | 478240 |   |   |   |
| Paid-hours reduction | 0.01 |   |   |   |
| Overtime reduction | 0.15 |   |   |   |
| Supervisors | 212 |   |   |   |
| Supervisor hours a week | 2.5 |   |   |   |
| Supervisor hourly cost | 46 |   |   |   |
| Payroll positions | 9 |   |   |   |
| Cost per position | 81400 |   |   |   |
| Legacy cost, all lines | 1256000 |   |   |   |
| Wall clocks | 210 |   |   |   |
| Core price | 5.6 |   |   |   |
| Advanced Scheduling price | 2.85 |   |   |   |
| SOW services | 2140600 |   |   |   |
| Five years, \$ | Halyard | This plan, base | Difference | Why |
| Fewer paid hours | 21,611,389.64 | 2,641,952.13 | -18,969,437.51 | Savings happen at non-union sites only, and on many of those the client gets them. Steps below. |
| Less overtime | 15,687,802.37 | 0 | -15,687,802.37 | Needs Advanced Scheduling, which does not pay. The shift still has to be worked, so only the extra half of time-and-a-half is saved, not all of it. |
| Supervisor time | 6338800 | 0 | -6338800 | Supervisors spend it on inspections and client visits. Useful, but no one is paid less. |
| Payroll positions | 3663000 | 1,319,212.62 | -2,343,787.38 | Four positions leave, from January 2028. The other five are kept for garnishments, certified payroll and retro pay. |
| TempoTrak costs retired | 6280000 | 4,294,824.06 | -1,985,175.94 | FY27 is already committed. The data center charge and the administrator stay. |
| Version 9 upgrade avoided | 0 | 572000 | 572000 | Halyard left this out. |
| Subscription | -5555199 | -3,842,986.30 | 1,712,212.70 | Core only. Includes the 4% increase each year, which Halyard left out. |
| One-time costs | -2519650 | -3,713,508.25 | -1,193,858.25 | 359 clocks, not 210: union members cannot be asked to use their own phones. Adds temporary staff, training pay and contingency. |
| Punch history archive | 0 | -63358.8 | -63358.8 | Records have to be kept after TempoTrak closes. |
| Net value, undiscounted | 45,506,143.01 | 1,208,135.42 | -44,298,007.59 |   |
| Check: equals net cash flow on tab Options |   | OK |   |   |
| Paid hours, step by step |   |   |   |   |
| Step |   | Five-year value | Change | Explanation |
| As Halyard shows it |   | 21,611,389.64 |   | 1.0% of every paid hour at 34% burden |
| Non-union accounts that are moving |   | 6,851,496.31 | -14,759,893.34 | Union agreements pay the posted shift. Seven contracts end before go-live. |
| Only burden that moves with hours |   | 5,826,328.39 | -1,025,167.92 | Medical and PTO do not fall when hours do |
| Our measured 1.2%, with 3% wage growth |   | 7,646,580.42 | 1,820,252.03 | Pilot against comparable accounts |
| Our share under each contract type |   | 4,285,508.68 | -3,361,071.74 | Cost-plus clients get the saving; GMP is split 50/50 |
| From each site's own go-live date |   | 3,771,005.51 | -514503 | Savings start two weeks after go-live |
| After renewals re-set prices |   | 2,641,952.13 | -1,129,053.38 | Half kept once a contract renews |

**Sheet: Pilot**

| Pilot result against the Region 3 accounts that were not in the pilot |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average weekly hours. Before = weeks of Jan 4 to Mar 1. After = weeks of Mar 22 to May 24. Same periods as the June 18 memo. |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct No. | Account | CBA | In pilot | Adv. Sched. | Counted | Paid hours before | Paid hours after | Change | OT hours before | OT hours after | Change | Note |
| 31446 | Bancroft Office Park | Local 1140 | Yes | Off | Yes | 1705.67 | 1602.33 | -0.0606 | 78.0833 | 40.725 | -0.4784 |   |
| 31455 | Beckwith Mills | Local 1140 | Yes | Off | Yes | 3660.03 | 3462.32 | -0.054 | 146.028 | 72.2 | -0.5056 |   |
| 31471 | Brackett Place | Local 1140 | Yes | Off | Yes | 1260.67 | 1199.97 | -0.0481 | 62.25 | 27.975 | -0.5506 |   |
| 31672 | Thornbury Medical Center | Local 1140 | Yes | On | Yes | 1689.78 | 1586.85 | -0.0609 | 54.0833 | 24.75 | -0.5424 |   |
| 31724 | Wickham Mills | Local 1140 | Yes | On | Yes | 2516.75 | 2364.53 | -0.0605 | 110.917 | 51.6 | -0.5348 |   |
| 31465 | Blackfern Marketplace | Non-union | Yes | On | Yes | 1741.64 | 1640.65 | -0.058 | 81.1389 | 34.75 | -0.5717 |   |
| 31557 | Hathorne University | Non-union | Yes | Off | Yes | 1070.72 | 1006 | -0.0604 | 33.4167 | 17.975 | -0.4621 |   |
| 31579 | Larkspur Labs | Non-union | Yes | On | Yes | 922.361 | 873.05 | -0.0535 | 37.5278 | 17 | -0.547 |   |
| 31595 | Merriam University | Non-union | Yes | Off | Yes | 978.889 | 926 | -0.054 | 60.4444 | 31.3 | -0.4822 |   |
| 31607 | Millrace Place | Non-union | Yes | Off | No | 1750.28 | 1204.55 | -0.3118 | 91.0556 | 26.575 | -0.7081 | Left out: lost Buildings 4-5 on April 6 |
| 31648 | Saltmarsh Corporate Park | Non-union | Yes | On | Yes | 2301.44 | 2169.12 | -0.0575 | 120.667 | 54.15 | -0.5512 |   |
| 31680 | Trowbridge Medical Center | Non-union | Yes | Off | Yes | 1825.97 | 1719.22 | -0.0585 | 104.472 | 51.425 | -0.5078 |   |
| 31702 | Varnum Marketplace | Non-union | Yes | Off | Yes | 2066.14 | 1958.08 | -0.0523 | 80.0556 | 37.925 | -0.5263 |   |
| 31707 | Waverly Tower | Non-union | Yes | Off | Yes | 1349.03 | 1260.42 | -0.0657 | 45.6111 | 24.85 | -0.4552 |   |
| 31483 | Canterfield Tower | Local 1140 | No | - | Yes | 1235.25 | 1164.72 | -0.0571 | 43.9444 | 23.2 | -0.4721 |   |
| 31502 | Copperline Health Pavilion | Local 1140 | No | - | Yes | 5716.39 | 5389.75 | -0.0571 | 300.111 | 157.35 | -0.4757 |   |
| 31516 | Fosdick Corporate Park | Local 1140 | No | - | Yes | 2676.89 | 2527.68 | -0.0557 | 116.083 | 63.175 | -0.4558 |   |
| 31527 | Gaylord Mills | Local 1140 | No | - | Yes | 1858.67 | 1762.65 | -0.0517 | 81.4167 | 44.4 | -0.4547 |   |
| 31534 | Graniteview Hospital | Local 1140 | No | - | Yes | 1304.03 | 1240.22 | -0.0489 | 61.6944 | 29.325 | -0.5247 |   |
| 31583 | Lathrop Institute | Local 1140 | No | - | Yes | 2942.72 | 2794.93 | -0.0502 | 149.861 | 76.925 | -0.4867 |   |
| 31590 | Merriam College | Local 1140 | No | - | Yes | 1907 | 1821.05 | -0.0451 | 102.083 | 53.975 | -0.4713 |   |
| 31617 | Pemberly Mills | Local 1140 | No | - | Yes | 2684.36 | 2546.8 | -0.0512 | 142.5 | 74.175 | -0.4795 |   |
| 31628 | Pickering Labs | Local 1140 | No | - | Yes | 1252.75 | 1189.62 | -0.0504 | 62.6111 | 31.6 | -0.4953 |   |
| 31634 | Pilgrim Tower | Local 1140 | No | - | Yes | 2553.92 | 2399.65 | -0.0604 | 103.056 | 57.25 | -0.4445 |   |
| 31689 | Upland Labs | Local 1140 | No | - | Yes | 1050.11 | 995.1 | -0.0524 | 51.2222 | 25.75 | -0.4973 |   |
| 31714 | Weatherbee Plaza | Local 1140 | No | - | Yes | 3731.44 | 3543.9 | -0.0503 | 183.889 | 98.025 | -0.4669 |   |
| 31728 | Winslow Corporate Park | Local 1140 | No | - | Yes | 1732.5 | 1640.78 | -0.0529 | 76.5556 | 41.025 | -0.4641 |   |
| 31450 | Beckwith College | Non-union | No | - | Yes | 1864.39 | 1775.42 | -0.0477 | 88.9444 | 46.35 | -0.4789 |   |
| 31477 | Bramhall Tower | Non-union | No | - | Yes | 1557.81 | 1487.05 | -0.0454 | 59.2778 | 33.3 | -0.4382 |   |
| 31494 | Coldbrook Office Park | Non-union | No | - | Yes | 2201.97 | 2097.72 | -0.0473 | 114.222 | 60.75 | -0.4681 |   |
| 31505 | Ellery Center | Non-union | No | - | Yes | 601.5 | 573.35 | -0.0468 | 23.0278 | 11.7 | -0.4919 |   |
| 31522 | Fosdick Hospital | Non-union | No | - | Yes | 1823.25 | 1750.62 | -0.0398 | 85.3889 | 45.6 | -0.466 |   |
| 31544 | Halloran Research Center | Non-union | No | - | Yes | 954.75 | 903.375 | -0.0538 | 41.6944 | 21.725 | -0.4789 |   |
| 31550 | Harborgate Corporate Park | Non-union | No | - | Yes | 1606.28 | 1516.15 | -0.0561 | 66.5556 | 37.575 | -0.4354 |   |
| 31562 | Ironworks Marketplace | Non-union | No | - | Yes | 1046.53 | 993.675 | -0.0505 | 66.8889 | 35.6 | -0.4678 |   |
| 31572 | Lanternside Plaza | Non-union | No | - | Yes | 2407.75 | 2301.03 | -0.0443 | 106.667 | 57.675 | -0.4593 |   |
| 31611 | Oakhurst Distribution Center | Non-union | No | - | Yes | 1325.08 | 1270.72 | -0.041 | 52.1111 | 27.125 | -0.4795 |   |
| 31642 | Ridgeline Galleria | Non-union | No | - | Yes | 615.944 | 585.425 | -0.0495 | 27.3333 | 14.625 | -0.4649 |   |
| 31653 | Seabury Place | Non-union | No | - | Yes | 2282.75 | 2180.93 | -0.0446 | 83.3056 | 45.5 | -0.4538 |   |
| 31663 | Seabury Tower | Non-union | No | - | Yes | 2491.56 | 2374.88 | -0.0468 | 138.222 | 69.625 | -0.4963 |   |
| 31668 | Sewall Labs | Non-union | No | - | Yes | 5325.92 | 5095.25 | -0.0433 | 229.139 | 126.75 | -0.4468 |   |
| 31697 | Varnum Distribution Center | Non-union | No | - | No | 1970.64 | 2072.22 | 0.0515 | 74.6389 | 46.7 | -0.3743 | Left out: gained Building C on April 13 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Comparison |   |   |   | Accounts | Pilot change | Others, same weeks | Difference in points |   |   | Effect of Halyard | Reading |
|   | Paid hours, all 14 as reported |   |   |   | 14 | -0.0751 | -0.0464 | -0.0287 |   |   | -0.0301 | The memo's 7.5%. Includes the Millrace scope cut and the end of winter. |
|   | Paid hours, scope changes removed |   |   |   | 13 | -0.0572 | -0.0498 | -0.0073 |   |   | -0.0077 |   |
|   | Paid hours, Local 1140 |   |   |   | 5 | -0.0569 | -0.0532 | -0.0038 |   |   | -0.004 | Too small to tell from zero |
|   | Paid hours, non-union |   |   |   | 8 | -0.0574 | -0.046 | -0.0114 |   |   | -0.012 | The usable result |
|   | Reduction used in the model (non-union) |   |   |   |   |   |   |   |   |   | 0.012 |   |
|   | Overtime, Advanced Scheduling on |   |   |   | 5 | -0.5493 | -0.4695 | -0.0798 |   |   | -0.1504 | Overtime halved everywhere when winter ended |
|   | Overtime, Advanced Scheduling off |   |   |   | 8 | -0.5013 | -0.4695 | -0.0319 |   |   | -0.0601 | Not clearly different from zero. Not counted. |
| 95% range for the non-union result (each account weighted equally) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Pilot | Others |   |   |   |   |   |
|   | Accounts |   |   |   |   | 8 | 14 |   |   |   |   |   |
|   | Average change |   |   |   |   | -0.0575 | -0.0469 |   |   |   |   |   |
|   | Variance of the average |   |   |   |   | 0 | 0 |   |   |   |   |   |
|   | Average difference |   |   |   |   | 0.0105 |   |   |   |   |   |   |

… (4 more rows in the original file)

… (5 more sheets in the original file: Site value, Value pool, Register, Pilot data, Assumptions)

## Timekeeping\_Plan\_and\_Business\_Case.docx

[Open the file](output/Timekeeping_Plan_and_Business_Case.docx) · Word document, 234 KB

Implementation plan and business case for the Capital Committee, September 24, 2026. Prepared by the Enterprise PMO, August 28, 2026.

**Recommendation: approve Halyard Core for 148 accounts and 10,587 hourly employees, at \$7.62M over five years. Do not buy Advanced Scheduling.** Sites go live from March 14 to August 29, 2027, and TempoTrak closes on September 30, 2027.

| **You are approving** |                                                                                                                                                                                                        |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sites**             | 148 accounts: every account on the contract register except seven whose contracts end before the first go-live.                                                                                        |
| **Modules**           | Halyard Core: time, attendance, exceptions and the payroll interface. Not Advanced Scheduling, which costs more than it saves. We can add it at the same price until September 30, 2028.               |
| **Money**             | **\$7.62M**: \$3.71M one-time, including 10% contingency; \$3.84M for the five-year subscription; \$0.06M to keep old punch records. \$2.31M is capital and \$5.31M is expense. \$4.42M falls in FY27. |
| **Standby**           | Up to \$0.50M more, released by the CFO only if the Local 88 contract settles late.                                                                                                                    |
| **Authority**         | The CFO signs the Halyard order by September 30, when the price expires, after the check described below. The CFO decides on ending TempoTrak in time for Corvane to have notice by June 2, 2027.      |
| **What you get**      | \$8.83M of benefit over five years: \$4.87M of TempoTrak costs we stop paying, \$2.64M from fewer paid hours at non-union sites, and \$1.32M from four payroll positions that will not be refilled.    |

| **FP-14 test**               | **Result**            | **Low case**    | **High case** |
|------------------------------|-----------------------|-----------------|---------------|
| Net present value above zero | **\$0.30M: passes**   | −\$2.04M        | \$1.90M       |
| Payback within 36 months     | **47 months: misses** | None in 5 years | 38 months     |
| ROI (reported)               | 16%                   | −19%            | 43%           |

**This is a narrow pass.** It assumes we keep half of the hours savings when a fixed-price contract renews. No one has measured that. If we keep less than about a third, net present value (NPV) falls below zero. Contract Administration will check past renewals by September 11. If the answer is below a third, we should not sign.

**Why approve it.** Carrying on costs \$7.54M over five years, including a forced \$0.57M upgrade that adds nothing we would use. Halyard comes to \$6.34M on the same basis. About 70% of the Halyard benefit is cost we stop paying, not a forecast of how people will behave.

**Can every account be live by January 1? No.** Halyard does not hand over a working system until March 4, 2027. The first possible go-live is March 14 and the last is August 29.

**Is it worth \$45.5 million? No.** On the same five-year, undiscounted basis it is worth \$1.2M. Halyard counted savings that go to clients, time that no one is paid less for, and costs we will still pay.

#### 1. The two claims you will hear

##### Every account live by January 1

Halyard's build date rules it out on its own. The other four limits mean that even a finished system could not be everywhere by then.

| **Limit**        | **Effect**                                                                                                                                      | **Source**                           |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| System build     | Halyard hands over production 22 weeks after October 1, which is March 4, 2027. No site may go live before that.                                | Order form s.4                       |
| Payroll calendar | Nothing goes live from December 13 to January 31. An account can switch only on the first day of a pay period, and January 1 is not one.        | Mejia                                |
| Union notice     | 80 of the 148 sites need 90 days' written notice. Notice sent the day after the Committee meets runs to December 24, inside the payroll freeze. | Local 88 art. 22; Local 1140 art. 19 |
| Capacity         | Install crews can do 12 accounts a pay period and Payroll can take 900 employees. 148 accounts need 13 pay periods, which is six months.        | Henry; Mejia                         |
| Snow season      | 83 accounts have exterior or snow work and cannot switch from November 15 to April 15.                                                          | Choi                                 |

August 29 is the earliest finish, because 13 pay periods are needed. It is also the latest safe one. Payroll needs TempoTrak for 28 days after the last switch, and our TempoTrak term ends on September 30. There is no spare pay period in between.

##### \$45.5 million over five years

That is the net value in Halyard's own workbook. We rebuilt it and get the same total. The table shows where our figure differs.

| **Five years, \$ thousands** | **Halyard** | **This plan** | **Why they differ**                                                                                                                              |
|------------------------------|-------------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Fewer paid hours             | 21,611      | 2,642         | Union contracts pay the posted shift, so hours fall only at non-union sites. On cost-plus contracts the client gets the saving.                  |
| Less overtime                | 15,688      | \-            | Needs Advanced Scheduling. The shift still has to be worked, so we save only the extra half of time-and-a-half.                                  |
| Supervisor time              | 6,339       | \-            | Supervisors use it for inspections and client visits. Good, but no one is paid less.                                                             |
| Payroll positions            | 3,663       | 1,319         | Nine positions' worth of time is freed. Amanda Mejia needs five of them elsewhere. Four leave.                                                   |
| TempoTrak costs              | 6,280       | 4,295         | FY27 is already committed. The data center charge and the administrator stay.                                                                    |
| Version 9 upgrade avoided    | \-          | 572           | Halyard left this out.                                                                                                                           |
| Subscription                 | (5,555)     | (3,843)       | Core only. Halyard left out its own 4% yearly increase.                                                                                          |
| One-time costs               | (2,520)     | (3,714)       | We need 359 wall clocks, not 210: union employees cannot be asked to use their own phones. We add temporary staff, training pay and contingency. |
| Punch record archive         | \-          | \(63\)        | Our access to TempoTrak ends when the agreement does.                                                                                            |
| **Net value**                | **45,506**  | **1,208**     |                                                                                                                                                  |

#### 2. What the pilot showed

**Halyard cut paid hours by 1.2% at non-union sites, not 7.5%.** The June 18 memo compared winter with spring. Hours fell at almost every Region 3 account over those weeks, because the snow stopped. One pilot site, Millrace Place, also lost two buildings on April 6. We compared the pilot accounts with similar accounts that stayed on TempoTrak, and left out the two accounts whose scope changed.

(picture: Line chart of weekly paid hours at non-union Region 3 accounts. Both groups fall in March; pilot accounts end about 1.2 percent lower.)

- **Non-union sites: 1.2%.** The 95% range is 0.6% to 1.5%. We use 1.2% in the base case and the ends of the range in the low and high cases.

- **Local 1140 sites: no measurable change.** The contract pays the posted shift, so we count nothing at any union site. Local 88's contract says the same.

- **Overtime: winter explains most of the 54% drop.** It fell 47% at accounts with no Halyard at all. At the five sites with Advanced Scheduling it fell about 15% more than at those accounts.

#### 3. The alternatives

| **Option (base case)**                              | **Project cost** | **All-in cost, five years** | **NPV against A** | **Payback**     | **ROI** |
|-----------------------------------------------------|------------------|-----------------------------|-------------------|-----------------|---------|
| A. Carry on with TempoTrak, upgrade to version 9    | \-               | \$7.54M                     | Baseline          | \-              | \-      |
| **B. Halyard Core, all 148 accounts (recommended)** | **\$7.62M**      | **\$6.34M**                 | **\$0.30M**       | **47 months**   | **16%** |
| C. Core plus Advanced Scheduling, all 148           | \$9.89M          | \$7.35M                     | −\$0.57M          | 57 months       | 2%      |
| D. Core at the 68 non-union accounts only           | \$4.70M          | \$9.29M                     | −\$1.79M          | None in 5 years | −37%    |
| E. Core everywhere except Local 88 (117 accounts)   | \$6.32M          | \$10.61M                    | −\$2.97M          | None in 5 years | −49%    |

All-in cost is everything we would spend on timekeeping and the four payroll positions, less the hours and overtime saved. It leaves out the data center charge and the administrator, which are the same in every option.

**A, carry on.** Corvane stops supporting version 8 on March 31, 2028. Staying means \$0.57M for version 9, which does the same job, on top of fees that rise 5% a year.

**C, add Advanced Scheduling.** It lowers NPV by \$0.87M. The license covers every employee, but much of the overtime saving goes to cost-plus clients. Overtime would have to fall 28% to cover the cost, and the pilot showed 15%. It still loses \$0.44M if we keep every dollar of savings past renewal.

**D and E, leave some sites out.** These look safer and are worse. The Corvane fee is the same for one site or all of them. Any site left behind also keeps the version 9 upgrade and all four payroll positions, and a smaller head count raises Halyard's price from \$5.60 to as much as \$7.95.

##### Why B

- It is the only option that beats carrying on.

- Once TempoTrak is gone, Halyard is cheaper to run. With no hours saved at all, we would still be \$0.6M better off in FY29 and in each year after it.

- Waiting costs more. The price expires on September 30, 2026, and both install crews leave for the access control program on October 1, 2027. If we decide a year from now we cannot finish before version 8 support ends, so we would pay for version 9 as well.

#### 4. The numbers

**Recommended option, base case, \$ thousands**

|                                  | **FY27**    | **FY28**  | **FY29**  | **FY30**  | **FY31**  | **Total** |
|----------------------------------|-------------|-----------|-----------|-----------|-----------|-----------|
| TempoTrak running costs avoided  | \-          | 996       | 1,046     | 1,099     | 1,154     | 4,295     |
| Version 9 upgrade avoided        | \-          | 572       | \-        | \-        | \-        | 572       |
| Fewer paid hours                 | 289         | 747       | 650       | 506       | 451       | 2,642     |
| Four payroll positions           | \-          | 252       | 345       | 356       | 366       | 1,319     |
| One-time costs, with contingency | (3,714)     | \-        | \-        | \-        | \-        | (3,714)   |
| Subscription and archive         | \(711\)     | \(755\)   | \(782\)   | \(813\)   | \(846\)   | (3,906)   |
| **Net cash flow**                | **(4,136)** | **1,812** | **1,260** | **1,147** | **1,125** | **1,208** |
| Cumulative                       | (4,136)     | (2,324)   | (1,064)   | 83        | 1,208     |           |
| Present value at 8.5%            | (3,971)     | 1,603     | 1,027     | 862       | 779       | 302       |

**Low, base and high**

| **What changes**                     | **Low**      | **Base**    | **High**    | **Reason for the range**                         |
|--------------------------------------|--------------|-------------|-------------|--------------------------------------------------|
| Cut in paid hours, non-union         | 0.6%         | 1.2%        | 1.5%        | 95% range from the pilot comparison              |
| Savings kept after a contract renews | 0%           | 50%         | 100%        | No data, so the full possible range              |
| TempoTrak runs past September 2027   | 3 months     | 0           | 0           | Local 88 settles late, or on time                |
| One-time overrun beyond contingency  | 10%          | 0%          | 0%          | Clocks, staff and training are estimates         |
| **NPV**                              | **−\$2.04M** | **\$0.30M** | **\$1.90M** | **The low case has everything go wrong at once** |

**One change at a time, from the base NPV of \$0.30M**

| **If this happens**                     | **NPV**  | **If this happens**                                 | **NPV**  |
|-----------------------------------------|----------|-----------------------------------------------------|----------|
| Clients take all the savings at renewal | −\$0.55M | Payroll positions are not removed                   | −\$0.72M |
| Hours fall 0.6%, not 1.2%               | −\$0.78M | We miss the June 2 TempoTrak notice                 | −\$0.80M |
| One-time costs overrun by another 10%   | −\$0.02M | Local 88 settles late and we use three extra months | −\$0.22M |
| Head count drops below 10,000 from FY28 | \$0.14M  | No hours are saved at all                           | −\$1.86M |

##### Why it misses the 36-month payback, and what limits the exposure (FP-14 3.4)

We pay \$4.42M in FY27 and save almost nothing that year, because the FY27 TempoTrak bills are already committed. Payback comes in September 2030. Even the high case takes 38 months.

**What limits it.** \$1.64M of the one-time cost is fixed-price. We have decision points before each large step (section 7). **What does not.** The five-year subscription, \$3.84M, cannot be cancelled once we sign. The real decision is therefore the signature, which is why the renewal check comes first.

##### Amount requested

| **\$ thousands**                                                            | **Capital** | **Expense** | **Total** |
|-----------------------------------------------------------------------------|-------------|-------------|-----------|
| Halyard configuration, interfaces, testing, and share of project management | 1,291       | 45          | 1,336     |
| Halyard data conversion, change management and site training                | \-          | 519         | 519       |
| 359 wall clocks, installed                                                  | 648         | \-          | 648       |
| Temporary staff: integration analyst, payroll analysts, field technicians   | 157         | 381         | 538       |
| Training pay, trainer travel, punch record export                           | \-          | 335         | 335       |
| Contingency, 10%                                                            | 210         | 128         | 338       |
| Subscription, five years, and archive                                       | \-          | 3,906       | 3,906     |
| **Total**                                                                   | **2,305**   | **5,315**   | **7,620** |

The split follows GAAP for hosted software (ASC 350-40). The Controller has not confirmed it yet. Two items are left out of the cash flows, as FP-14 requires: \$447,316 of existing salaried staff time, and the \$386,400 pilot, which is spent whatever we decide.

#### 5. How we roll it out

(picture: Timeline from October 2026 to December 2027 showing Halyard build, union notice, go-live windows and TempoTrak closing.)

| **Wave** | **2027** | **Sites / staff** | **Where**                      | **Wave** | **2027** | **Sites / staff** | **Where**                     |
|----------|----------|-------------------|--------------------------------|----------|----------|-------------------|-------------------------------|
| 1        | Mar 14   | 11 / 872          | Local 88                       | 8        | Jun 20   | 12 / 874          | Region 3                      |
| 2        | Mar 28   | 12 / 875          | Local 88 and one Region 2 site | 9        | Jul 4    | 12 / 870          | Region 3                      |
| 3        | Apr 11   | 12 / 869          | Regions 2 and 5                | 10       | Jul 18   | 12 / 869          | Region 4                      |
| 4        | Apr 25   | 12 / 875          | Regions 3 and 6, non-union     | 11       | Aug 1    | 12 / 874          | Local 88 and Region 2         |
| 5        | May 9    | 12 / 873          | Region 3                       | 12       | Aug 15   | 12 / 873          | Local 88 and Region 6         |
| 6        | May 23   | 12 / 809          | Regions 4 and 5                | 13       | Aug 29   | 5 / 182           | Region 4; room for late sites |
| 7        | Jun 6    | 12 / 872          | Region 2                       |          | Total    | 148 / 10,587      |                               |

The workbook has a date for every account, with its clock count, crew start, union notice deadline and site notes. We chose the order by these rules:

- **As many Local 88 sites as possible go first.** Joe Allen will allow no go-lives from April 1 until that contract is ratified, which he expects around July 16. The two March dates take 22 of the 31 sites. The other nine wait until August 1, so that no clocks go up before ratification.

- **No site before its renewal is known**, if its contract ends by June 30, 2027. The one exception is Ravenel University. It goes in March so that the first August Local 88 group can move if it has to.

- **Jessup Health Pavilion moves even though it is not renewing.** Its crew works until December 31, 2027, three months after TempoTrak closes.

- **Seven accounts stay on TempoTrak until their contracts end**, all by February 28, 2027: Upland Logistics Park, Cardigan Plaza, Calloway Place, Chadbourne Plaza, Tarbell Hospital, Greystone Place and Hollis Courthouse.

- **Every wave stays under both limits**: 12 accounts and 900 employees. The largest wave is 875.

##### At each site

The crew arrives 14 days ahead. Every union site gets wall clocks; non-union sites use the mobile app. Each employee has one 45-minute training session in paid time. **No site goes live unless every employee is enrolled by the Thursday before.** In the pilot, one site that skipped this needed over 300 manual corrections in its first week. The crew stays on call for the first week.

Supervisors get one page of rules: no one is asked to use their own phone at a union site, location data is never the only basis for discipline, and Local 1140 employees and stewards see punch records before they are used.

#### 6. Who does what by when

| **By**           | **Who**                   | **What**                                                                                                                                                                                                                               |
|------------------|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sep 11, 2026     | Contract Administration   | Report how much of past labor savings we kept at fixed-price renewals. Below a third means do not sign.                                                                                                                                |
| Sep 11           | Marcus Morgan             | Ask Halyard in writing for three terms: an exit if handover is over 60 days late; sites can come off Schedule A when contracts end; the \$5.60 price holds if head count drops below 10,000. The case does not depend on getting them. |
| Sep 17           | Debra Reyes               | Papers to the Committee.                                                                                                                                                                                                               |
| Sep 30           | Lars Kim                  | Sign the order with 148 accounts on Schedule A. A later signature moves every date.                                                                                                                                                    |
| Oct 28           | Amanda Mejia, HRIS        | Settle pay rules and approval flows. Each day late moves handover by a day.                                                                                                                                                            |
| Nov 9            | Amanda Mejia              | Two temporary payroll analysts start. The integration contractor starts in early October.                                                                                                                                              |
| **Nov 20**       | **Joe Allen**             | **Send notice to both locals, listing every union site and its date.** The last lawful day for the first wave is December 14.                                                                                                          |
| Jan 15, 2027     | Arjun Henry               | Order 359 clocks. The first 98 arrive by February 26.                                                                                                                                                                                  |
| Jan 17 to Feb 13 | Amanda Mejia              | Run payroll in both systems for two full pay periods and match the results.                                                                                                                                                            |
| Feb 28           | Arjun Henry               | Crews and temporary technicians start at the first 11 sites.                                                                                                                                                                           |
| Mar 4            | Halyard                   | Hand over the production system.                                                                                                                                                                                                       |
| From Mar 11      | Regional operations leads | Confirm enrollment at each site, the Thursday before each go-live.                                                                                                                                                                     |
| **May 26**       | **Marcus Morgan**         | **Send Corvane the non-renewal notice by courier.** It must be given by June 2. Email does not count, and it cannot be withdrawn.                                                                                                      |
| Jul 16           | Joe Allen                 | Confirm whether Local 88 has ratified.                                                                                                                                                                                                 |
| Sep 15           | Marcus Morgan             | Last day for Corvane to receive a request for extra months, if we need them.                                                                                                                                                           |
| Sep 25           | Arjun Henry               | Finish and test the punch record export. All access to TempoTrak ends September 30.                                                                                                                                                    |
| Sep 30           | Arjun Henry               | Close TempoTrak and let the database and clock contracts end.                                                                                                                                                                          |
| Jan 1, 2028      | Amanda Mejia              | Four positions come out of the payroll budget.                                                                                                                                                                                         |

#### 7. Where we can stop or change course

[TABLE]

**The May 26 decision is the hard one.** Once notice is given, TempoTrak is gone by December 31, 2027 at the latest, and we will not yet know whether Local 88 has ratified. If it has not by early November, up to 1,114 people at nine sites would go onto paper timesheets unless Joe Allen agrees to go live. He and Amanda Mejia should settle that fallback before May 26.

#### 8. Who owns each benefit

| **Benefit**                 | **Five years** | **Owner**                                     | **How Finance checks it in August 2028**                                                                                                  |
|-----------------------------|----------------|-----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| TempoTrak costs and upgrade | \$4.87M        | Arjun Henry                                   | Corvane, database and clock contracts closed. Version 9 out of the FY28 capital plan.                                                     |
| Fewer paid hours            | \$2.64M        | Terrence Wheeler, through regional operations | Paid hours against posted hours at the 68 non-union accounts, compared with the same weeks a year earlier and adjusted for scope changes. |
| Four payroll positions      | \$1.32M        | Amanda Mejia                                  | Positions closed in the budget from January 2028.                                                                                         |

The first reading on hours will be June 25, 2027, once three waves of non-union sites have settled. We will compare them with sites that have not switched yet.

#### 9. Main risks and what we assumed

The workbook lists every assumption, what happens if it is wrong, and who can confirm it. These matter most.

- **The rollout has no slack.** There are 10 days between handover and the first go-live, and no spare pay period after that. September 12 and 26 are the fallback dates. Using them costs about \$0.12M for each extra month of TempoTrak.

- **Using the standby money turns the case negative.** If Local 88 is three months late, NPV is −\$0.22M.

- **Savings kept at renewal (50%) is our assumption**, and the largest one in the case. If the records cannot settle it by September 11, the Committee should decide knowing that the sign of the NPV depends on it.

- **Training time is counted as extra pay** (\$0.22M). Cost-plus clients are not billed for company training.

- **Punch records are exported before TempoTrak closes** (\$68,000, then \$14,000 a year, rising 5%). No one had asked for this, but wage-and-hour rules require time records to be kept. Legal should confirm for how long.

- **Sales tax is not included.** The order form does not mention it. At the Massachusetts rate it could add about \$45,000 a year. Corporate Tax should confirm before we sign.

- **Contract volume stays flat**, as Finance asks. 26 of the 148 accounts are due to renew before 2028.
