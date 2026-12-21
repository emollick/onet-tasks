# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SSE-014\_ATM\_Performance\_Standard\_rev6.docx

[Open the file](inputs/SSE-014_ATM_Performance_Standard_rev6.docx) · Word document, 39 KB

#### SSE-014 ATM Performance Standard

Revision 6, effective 1 March 2026. Prepared by V. Barnes. Approved by D. Goldberg. Distribution: ATM Service (all depots), Cash Services (A. Pierce), Asset Protection (M. Cole), Northern Stores (D. Wagner).

##### 1. Scope

This standard sets the measures used to judge whether a company-owned ATM is performing. It applies to every terminal in every region, whatever its make, age or volume.

##### 2. Measures and limits

| **Measure**            | **How it is worked out**                                    | **Limit**     | **Judged on**                      |
|------------------------|-------------------------------------------------------------|---------------|------------------------------------|
| Reject rate            | Notes diverted to the purge bin, per 1,000 notes dispensed  | 10.0 or less  | Quarter, and last month of quarter |
| Pick failure rate      | Pick failures with no alternate, per 10,000 notes dispensed | 5.0 or less   | Quarter, and last month of quarter |
| Chip read failure rate | Chip reads failed, as percent of card inserts               | 3.0% or less  | Quarter, and last month of quarter |
| Unplanned restarts     | Starts after an unexpected stop (SYS-1010)                  | 3 or fewer    | Quarter                            |
| Device availability    | Percent of clock time not lost to device causes             | 98.5% or more | Quarter                            |
| Overall availability   | Percent of clock time not lost to any unplanned cause       | 97.0% or more | Quarter                            |

A terminal is Outside Standard if any one measure is past its limit. Otherwise it Meets Standard. The rating says that a terminal needs explaining. It does not say what is wrong with it.

##### 3. Outage time

Clock time is 24 hours a day. Device causes are HW-DISP, HW-CARD and HW-RESTART. COMM, CASH and SITE count against overall availability only. PM is planned and counts against neither. Where tickets for the same terminal overlap, the time is counted once. A ticket with no end time runs to the end of the period.

##### 4. Records

| **Record**          | **Field**                    | **Meaning**                                                                                        |
|---------------------|------------------------------|----------------------------------------------------------------------------------------------------|
| Dispenser counters  | NOTES_DISP                   | Notes delivered from that position on that business day                                            |
|                     | REJ                          | Dispenser reject counter as sent by the terminal                                                   |
|                     | PICK_FAIL                    | Pick retries used up and no other cassette of that denomination could supply the note              |
| Card reader daily   | INSERTS, CHIP_FAIL           | Cards inserted; chip reads failed                                                                  |
|                     | FALLBACK                     | Magnetic stripe read accepted after a failed chip read                                             |
|                     | JAM                          | Card jams                                                                                          |
| Terminal event log  | TERM_TS                      | Terminal clock. Terminals are set to store local time                                              |
|                     | SEV                          | I information, W warning, E error                                                                  |
| Host outage log     | START, END                   | Processor time, Eastern                                                                            |
|                     | SOURCE                       | AUTO raised by host; MAN raised by a person                                                        |
| Store power events  | TS                           | Building system, stamped at the Green Bay office server in Eastern                                 |
|                     | MIN_PCT_NOMINAL, DURATION_MS | Lowest voltage as percent of 120 V at the store panel; length in milliseconds                      |
| Load and settlement | Purge bin notes              | Notes counted out of the purge bin by Lakehead at each visit. Retracted notes go to a separate bin |

Tessaro and Arden dispensers have four positions. Positions 1 and 3 both hold \$20 notes and the dispenser draws on them evenly. If one cannot supply a note the dispenser tries the other and logs DSP-3104. Cassettes belong to the pool, not to the terminal. Lakehead loads whichever cassette of the right denomination is ready.

##### 5. Event codes

| **Code** | **Severity** | **Text**                               |
|----------|--------------|----------------------------------------|
| CAB-6003 | I            | Top cabinet open                       |
| CAB-6004 | I            | Top cabinet closed                     |
| COM-4001 | W            | Host link lost                         |
| COM-4002 | I            | Host link restored                     |
| CRD-2107 | I            | Card shutter slow to close, retried OK |
| CRD-2110 | W            | Card jam, cleared                      |
| DSP-3104 | I            | Alternate cassette selected            |
| DSP-3120 | E            | Pick failure, no alternate             |
| DSP-3130 | I            | Notes diverted to purge                |
| DSP-3140 | I            | Notes retracted, not taken             |
| DSP-3150 | W            | Cassette out of notes                  |
| DSP-3310 | E            | Transport jam                          |
| RCP-5001 | I            | Receipt paper low                      |
| SAF-6001 | I            | Safe door open                         |
| SAF-6002 | I            | Safe door closed                       |
| SYS-1001 | I            | Start-up complete                      |
| SYS-1002 | I            | Orderly shutdown                       |
| SYS-1010 | W            | Start after unexpected stop            |

## atm\_register\_UP.xlsx

[Open the file](inputs/atm_register_UP.xlsx) · Excel workbook, 8 KB

**Sheet: UP terminals**

| Halvorsen Fuel &amp; Food, Inc. - ATM register, Upper Peninsula (28 terminals)  \|  As of 1 Oct 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Terminal | Store | Town | County | Location | Route | Make / model | Software | Software date | Installed | Lifetime notes dispensed | Link | Pos 1 | Pos 2 | Pos 3 | Pos 4 |
| HFA-0611 | 611 | Ironwood | Gogebic | US-2 at Douglas Blvd | A | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2017 | 2311366 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0614 | 614 | Bessemer | Gogebic | E Lead St | A | Arden R-380 | A3.31 | 2023-10-03 | 2015 | 1422440 | NorthCell | \$20 | \$5 | \$20 | \$50 |
| HFA-0618 | 618 | Wakefield | Gogebic | M-28 &amp; US-2 | A | Tessaro 6800 | 5.10.2 | 2026-07-14 | 2018 | 1046181 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0623 | 623 | Watersmeet | Gogebic | US-45 N | A | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2019 | 292463 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0627 | 627 | Iron River | Iron | W Adams St | A | Tessaro 6800 | 5.10.2 | 2026-07-14 | 2017 | 2019750 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0631 | 631 | Crystal Falls | Iron | Crystal Ave | A | Arden R-380 | A3.31 | 2023-10-03 | 2014 | 1370122 | NorthCell | \$20 | \$5 | \$20 | \$50 |
| HFA-0636 | 636 | Ontonagon | Ontonagon | River St | B | Arden R-380 | A3.31 | 2023-10-03 | 2014 | 1261041 | SuperiorLink | \$20 | \$5 | \$20 | \$50 |
| HFA-0640 | 640 | L'Anse | Baraga | US-41 S | B | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2018 | 1388286 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0641 | 641 | Baraga | Baraga | US-41 &amp; M-38 | B | Tessaro 6800 | 5.10.2 | 2026-07-15 | 2018 | 1283836 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0645 | 645 | Houghton | Houghton | Razorback Dr | B | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2017 | 2736431 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0646 | 646 | Hancock | Houghton | Quincy St | B | Tessaro 6800 | 5.10.2 | 2026-07-15 | 2018 | 1628223 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0649 | 649 | Calumet | Houghton | US-41 &amp; Sixth | B | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2016 | 2119066 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0655 | 655 | Marquette | Marquette | US-41 W | C | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2019 | 4380569 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0656 | 656 | Marquette | Marquette | N Third St | C | Tessaro 6800 | 5.10.2 | 2026-07-15 | 2018 | 2269267 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0659 | 659 | Negaunee | Marquette | US-41 at Teal Lake | C | Tessaro 6800 | 5.10.2 | 2026-07-15 | 2018 | 1307048 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0660 | 660 | Ishpeming | Marquette | Palms Ave | C | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2017 | 2046361 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0664 | 664 | Gwinn | Marquette | M-35 | C | Arden R-380 | A3.31 | 2023-10-03 | 2015 | 1176008 | NorthCell | \$20 | \$5 | \$20 | \$50 |
| HFA-0668 | 668 | Munising | Alger | E Munising Ave | C | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2018 | 1766390 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0672 | 672 | Iron Mountain | Dickinson | S Stephenson Ave | D | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2018 | 3017190 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0673 | 673 | Kingsford | Dickinson | Carpenter Ave | D | Tessaro 6800 | 5.10.2 | 2026-07-16 | 2018 | 1713993 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0677 | 677 | Norway | Dickinson | US-2 &amp; Main | D | Arden R-380 | A3.31 | 2023-10-03 | 2015 | 1457527 | SuperiorLink | \$20 | \$5 | \$20 | \$50 |
| HFA-0681 | 681 | Menominee | Menominee | 10th St | D | Tessaro 6800 | 5.10.2 | 2026-07-16 | 2018 | 1581218 | SuperiorLink | \$20 | \$10 | \$20 | \$50 |
| HFA-0685 | 685 | Escanaba | Delta | N Lincoln Rd | D | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2016 | 2962002 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0688 | 688 | Gladstone | Delta | US-2 &amp; 4th Ave | D | Arden R-380 | A3.31 | 2023-10-03 | 2015 | 1517876 | NorthCell | \$20 | \$5 | \$20 | \$50 |
| HFA-0692 | 692 | Manistique | Schoolcraft | Lake Shore Dr | E | Arden R-380 | A3.31 | 2023-10-03 | 2012 | 3408257 | NorthCell | \$20 | \$5 | \$20 | \$50 |
| HFA-0695 | 695 | Newberry | Luce | M-123 S | E | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2017 | 1639479 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0698 | 698 | St. Ignace | Mackinac | N State St | E | Tessaro 6800 | 5.10.2 | 2026-07-16 | 2018 | 1928105 | NorthCell | \$20 | \$10 | \$20 | \$50 |
| HFA-0702 | 702 | Sault Ste. Marie | Chippewa | I-75 Business Spur | E | Tessaro 6800 | 4.8.7 | 2025-02-11 | 2017 | 3113793 | NorthCell | \$20 | \$10 | \$20 | \$50 |

… (more columns in the original file)

## card\_reader\_daily\_2026-04\_09.csv

[Open the file](inputs/card_reader_daily_2026-04_09.csv) · CSV table, 147 KB

| BUS\_DATE | TERMINAL | INSERTS | CHIP\_FAIL | FALLBACK | JAM |
|---|---|---|---|---|---|
| 2026-04-01 | HFA-0611 | 100 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0614 | 49 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0618 | 43 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0623 | 11 | 1 | 1 | 0 |
| 2026-04-01 | HFA-0627 | 57 | 1 | 1 | 0 |
| 2026-04-01 | HFA-0631 | 40 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0636 | 30 | 1 | 1 | 0 |
| 2026-04-01 | HFA-0640 | 68 | 3 | 0 | 0 |
| 2026-04-01 | HFA-0641 | 55 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0645 | 80 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0646 | 66 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0649 | 64 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0655 | 240 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0656 | 110 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0659 | 60 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0660 | 58 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0664 | 46 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0668 | 82 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0672 | 140 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0673 | 63 | 2 | 1 | 0 |
| 2026-04-01 | HFA-0677 | 49 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0681 | 82 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0685 | 126 | 4 | 1 | 0 |
| 2026-04-01 | HFA-0688 | 45 | 1 | 0 | 0 |
| 2026-04-01 | HFA-0692 | 77 | 2 | 0 | 0 |
| 2026-04-01 | HFA-0695 | 65 | 0 | 0 | 0 |
| 2026-04-01 | HFA-0698 | 97 | 1 | 1 | 0 |
| 2026-04-01 | HFA-0702 | 96 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0611 | 95 | 3 | 2 | 0 |
| 2026-04-02 | HFA-0614 | 67 | 3 | 1 | 0 |
| 2026-04-02 | HFA-0618 | 46 | 2 | 0 | 0 |
| 2026-04-02 | HFA-0623 | 16 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0627 | 94 | 2 | 0 | 0 |
| 2026-04-02 | HFA-0631 | 37 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0636 | 48 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0640 | 37 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0641 | 70 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0645 | 121 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0646 | 52 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0649 | 57 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0655 | 210 | 2 | 2 | 0 |
| 2026-04-02 | HFA-0656 | 90 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0659 | 60 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0660 | 71 | 3 | 1 | 0 |
| 2026-04-02 | HFA-0664 | 56 | 1 | 1 | 0 |
| 2026-04-02 | HFA-0668 | 93 | 1 | 1 | 0 |
| 2026-04-02 | HFA-0672 | 150 | 3 | 0 | 0 |
| 2026-04-02 | HFA-0673 | 81 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0677 | 46 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0681 | 97 | 2 | 0 | 0 |
| 2026-04-02 | HFA-0685 | 141 | 1 | 0 | 0 |
| 2026-04-02 | HFA-0688 | 55 | 2 | 0 | 0 |
| 2026-04-02 | HFA-0692 | 64 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0695 | 69 | 3 | 1 | 0 |
| 2026-04-02 | HFA-0698 | 110 | 0 | 0 | 0 |
| 2026-04-02 | HFA-0702 | 135 | 0 | 0 | 0 |
| 2026-04-03 | HFA-0611 | 158 | 0 | 0 | 0 |
| 2026-04-03 | HFA-0614 | 69 | 1 | 0 | 0 |
| 2026-04-03 | HFA-0618 | 60 | 0 | 0 | 0 |

… (5,065 more rows in the original file)

## depot\_parts\_and\_field\_days.xlsx

[Open the file](inputs/depot_parts_and_field_days.xlsx) · Excel workbook, 12 KB

**Sheet: Shelf**

| L'Anse depot - ATM parts on shelf, counted 9 Oct 2026, A. Santiago |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Part no. | Description | Fits | On hand | On order | Due | Remarks |
| TS-4410 | Pick module, any position | Tessaro 6800 | 2 | 4 | 2026-11-24 |   |
| TS-7120 | Power supply | Tessaro 6800 | 1 | 2 | 2026-12-01 |   |
| TS-2230 | Card reader, dip, EMV | Tessaro 6800 | 2 | 0 |   |   |
| TS-4402 | Suction cup kit | Tessaro 6800 | 9 | 0 |   |   |
| TS-3300 | Transport belt kit | Tessaro 6800 | 2 | 0 |   |   |
| TC-20 | Cassette, \$20 | Tessaro 6800 | 3 | 0 |   | New, serials TC-4602, 4603, 4604 |
| TC-10 | Cassette, \$10 | Tessaro 6800 | 1 | 0 |   | New, serial TC-4611 |
| AR-55 | Transport belt kit | Arden R-380 | 0 | 0 |   | Last one used Aug. Arden stopped parts 31 Dec 2025 |
| AR-90 | Dispenser assembly | Arden R-380 | 0 | 0 |   | Arden stopped parts 31 Dec 2025. No exchange units found |
| AR-31 | Card reader | Arden R-380 | 1 | 0 |   |   |
| UPS-15L | Line-interactive UPS, 1500 VA, sine wave | Any | 1 | 0 |   | Was for depot rack, not needed there |
| T6800-C | Tessaro 6800 complete, lobby, 4-position | - | 1 | 0 |   | Ex store 1188 Rhinelander, closed Aug. 1.12M notes. Bench test 22 Sep: 400 notes, 0 rejects, reader OK. Software 4.8.7 |
| RP-80 | Receipt paper, case | All | 14 | 0 |   |   |

**Sheet: Field days**

| Tech days free for fleet work before the deer season freeze |   |   |
|---|---|---|
| Date | Tech | Remarks |
| 2026-10-20 | Li |   |
| 2026-10-22 | Li | Both techs |
| 2026-10-22 | King | Both techs |
| 2026-10-28 | King |   |
| 2026-11-03 | Li |   |
| 2026-11-05 | King |   |
| No field work after Thu 12 Nov until 1 Dec. Season opens Sun 15 Nov. |   |   |
| Day limit is 10 hours, L'Anse back to L'Anse, driving included. No overnights this quarter. |   |   |
| Emergency calls are staffed separately and do not come out of these days. |   |   |

**Sheet: Job times**

| Job | Techs | Hours on site |
|---|---|---|
| Pick module, replace, one position | 1 | 2.5 |
| Pick module, remove and refit, each | 1 | 1 |
| Power supply, replace | 1 | 2 |
| Card reader, replace | 1 | 1.5 |
| UPS, set and test | 1 | 1 |
| Transport belts, replace | 1 | 2 |
| Terminal, swap out complete | 2 | 3.5 |
| Software load on site | 1 | 1 |
| Inspection, clean and test | 1 | 1.5 |

**Sheet: Drive times**

| Hours, one way, dry road | L'Anse | Ironwood | Bessemer | Wakefield | Watersmeet | Iron River | Crystal Falls | Ontonagon | Baraga | Houghton | Hancock | Calumet | Marquette | Negaunee | Ishpeming |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L'Anse | 0 | 1.8 | 1.7 | 1.6 | 1.1 | 1.5 | 1.2 | 1 | 0.1 | 0.7 | 0.7 | 0.9 | 1.3 | 1.1 | 1.1 |
| Ironwood | 1.8 | 0 | 0.1 | 0.3 | 1 | 1.6 | 1.9 | 1.2 | 1.9 | 2.2 | 2.2 | 2.5 | 3.2 | 3 | 2.9 |
| Bessemer | 1.7 | 0.1 | 0 | 0.1 | 0.9 | 1.5 | 1.8 | 1.1 | 1.8 | 2.1 | 2.1 | 2.4 | 3.1 | 2.8 | 2.8 |
| Wakefield | 1.6 | 0.3 | 0.1 | 0 | 0.8 | 1.3 | 1.6 | 0.9 | 1.7 | 2 | 2 | 2.2 | 2.9 | 2.7 | 2.6 |
| Watersmeet | 1.1 | 1 | 0.9 | 0.8 | 0 | 0.5 | 0.9 | 1.7 | 1.2 | 1.8 | 1.8 | 2.1 | 2.4 | 2.2 | 2.2 |
| Iron River | 1.5 | 1.6 | 1.5 | 1.3 | 0.5 | 0 | 0.3 | 2.2 | 1.6 | 2.1 | 2.2 | 2.4 | 1.9 | 1.7 | 1.6 |
| Crystal Falls | 1.2 | 1.9 | 1.8 | 1.6 | 0.9 | 0.3 | 0 | 2.2 | 1.2 | 1.8 | 1.8 | 2.1 | 1.6 | 1.4 | 1.3 |
| Ontonagon | 1 | 1.2 | 1.1 | 0.9 | 1.7 | 2.2 | 2.2 | 0 | 0.9 | 1 | 1.1 | 1.3 | 2.3 | 2.1 | 2.1 |
| Baraga | 0.1 | 1.9 | 1.8 | 1.7 | 1.2 | 1.6 | 1.2 | 0.9 | 0 | 0.6 | 0.6 | 0.8 | 1.4 | 1.2 | 1.1 |
| Houghton | 0.7 | 2.2 | 2.1 | 2 | 1.8 | 2.1 | 1.8 | 1 | 0.6 | 0 | 0.1 | 0.3 | 2 | 1.8 | 1.7 |
| Hancock | 0.7 | 2.2 | 2.1 | 2 | 1.8 | 2.2 | 1.8 | 1.1 | 0.6 | 0.1 | 0 | 0.2 | 2 | 1.8 | 1.7 |
| Calumet | 0.9 | 2.5 | 2.4 | 2.2 | 2.1 | 2.4 | 2.1 | 1.3 | 0.8 | 0.3 | 0.2 | 0 | 2.3 | 2 | 2 |
| Marquette | 1.3 | 3.2 | 3.1 | 2.9 | 2.4 | 1.9 | 1.6 | 2.3 | 1.4 | 2 | 2 | 2.3 | 0 | 0.2 | 0.3 |
| Negaunee | 1.1 | 3 | 2.8 | 2.7 | 2.2 | 1.7 | 1.4 | 2.1 | 1.2 | 1.8 | 1.8 | 2 | 0.2 | 0 | 0.1 |
| Ishpeming | 1.1 | 2.9 | 2.8 | 2.6 | 2.2 | 1.6 | 1.3 | 2.1 | 1.1 | 1.7 | 1.7 | 2 | 0.3 | 0.1 | 0 |
| Gwinn | 1.5 | 3.4 | 3.3 | 3.1 | 2.6 | 2.1 | 1.8 | 2.5 | 1.6 | 2.2 | 2.2 | 2.5 | 0.4 | 0.5 | 0.5 |
| Munising | 2.2 | 4 | 3.9 | 3.8 | 3.3 | 2.8 | 2.4 | 3.2 | 2.3 | 2.9 | 2.9 | 3.1 | 0.9 | 1.1 | 1.1 |
| Iron Mountain | 1.8 | 2.5 | 2.4 | 2.2 | 1.5 | 0.9 | 0.6 | 2.8 | 1.8 | 2.4 | 2.4 | 2.7 | 1.8 | 1.6 | 1.6 |
| Kingsford | 1.8 | 2.5 | 2.4 | 2.3 | 1.5 | 1 | 0.6 | 2.8 | 1.9 | 2.5 | 2.5 | 2.7 | 1.9 | 1.7 | 1.6 |
| Norway | 1.9 | 2.7 | 2.6 | 2.4 | 1.6 | 1.1 | 0.8 | 2.9 | 2 | 2.6 | 2.6 | 2.9 | 2 | 1.8 | 1.7 |
| Menominee | 3.1 | 3.9 | 3.7 | 3.6 | 2.8 | 2.3 | 2 | 4.1 | 3.2 | 3.8 | 3.8 | 4 | 2.5 | 2.6 | 2.6 |
| Escanaba | 2.5 | 3.5 | 3.4 | 3.3 | 2.5 | 2 | 1.6 | 3.5 | 2.6 | 3.2 | 3.2 | 3.5 | 1.4 | 1.5 | 1.5 |
| Gladstone | 2.7 | 3.7 | 3.6 | 3.5 | 2.7 | 2.1 | 1.8 | 3.7 | 2.8 | 3.4 | 3.4 | 3.6 | 1.6 | 1.7 | 1.7 |
| Manistique | 3.1 | 4.6 | 4.5 | 4.4 | 3.6 | 3.1 | 2.7 | 4.1 | 3.1 | 3.7 | 3.7 | 4 | 1.7 | 1.9 | 2 |
| Newberry | 3.5 | 5.4 | 5.3 | 5.1 | 4.6 | 4.1 | 3.8 | 4.5 | 3.6 | 4.2 | 4.2 | 4.5 | 2.2 | 2.4 | 2.5 |
| St. Ignace | 4.8 | 6.4 | 6.3 | 6.1 | 5.4 | 4.8 | 4.5 | 5.8 | 4.9 | 5.5 | 5.5 | 5.7 | 3.5 | 3.7 | 3.8 |
| Sault Ste. Marie | 4.9 | 6.7 | 6.6 | 6.5 | 6 | 5.4 | 5.1 | 5.9 | 5 | 5.5 | 5.6 | 5.8 | 3.5 | 3.8 | 3.8 |

… (more columns in the original file)

## dispenser\_counters\_2026-04\_09.csv

[Open the file](inputs/dispenser_counters_2026-04_09.csv) · CSV table, 647 KB

| BUS\_DATE | TERMINAL | POS | DENOM | NOTES\_DISP | REJ | PICK\_FAIL |
|---|---|---|---|---|---|---|
| 2026-04-01 | HFA-0611 | 1 | 20 | 191 | 0 | 0 |
| 2026-04-01 | HFA-0611 | 2 | 10 | 61 | 0 | 0 |
| 2026-04-01 | HFA-0611 | 3 | 20 | 215 | 0 | 0 |
| 2026-04-01 | HFA-0611 | 4 | 50 | 20 | 0 | 0 |
| 2026-04-01 | HFA-0614 | 1 | 20 | 96 | 0 | 0 |
| 2026-04-01 | HFA-0614 | 2 | 5 | 27 | 0 | 0 |
| 2026-04-01 | HFA-0614 | 3 | 20 | 105 | 0 | 0 |
| 2026-04-01 | HFA-0614 | 4 | 50 | 16 | 0 | 0 |
| 2026-04-01 | HFA-0618 | 1 | 20 | 73 | 0 | 0 |
| 2026-04-01 | HFA-0618 | 2 | 10 | 25 | 0 | 0 |
| 2026-04-01 | HFA-0618 | 3 | 20 | 78 | 0 | 0 |
| 2026-04-01 | HFA-0618 | 4 | 50 | 14 | 0 | 0 |
| 2026-04-01 | HFA-0623 | 1 | 20 | 21 | 0 | 0 |
| 2026-04-01 | HFA-0623 | 2 | 10 | 7 | 0 | 0 |
| 2026-04-01 | HFA-0623 | 3 | 20 | 22 | 0 | 0 |
| 2026-04-01 | HFA-0623 | 4 | 50 | 3 | 0 | 0 |
| 2026-04-01 | HFA-0627 | 1 | 20 | 122 | 0 | 0 |
| 2026-04-01 | HFA-0627 | 2 | 10 | 29 | 0 | 0 |
| 2026-04-01 | HFA-0627 | 3 | 20 | 120 | 0 | 0 |
| 2026-04-01 | HFA-0627 | 4 | 50 | 10 | 0 | 0 |
| 2026-04-01 | HFA-0631 | 1 | 20 | 80 | 0 | 0 |
| 2026-04-01 | HFA-0631 | 2 | 5 | 30 | 0 | 0 |
| 2026-04-01 | HFA-0631 | 3 | 20 | 79 | 0 | 0 |
| 2026-04-01 | HFA-0631 | 4 | 50 | 11 | 0 | 0 |
| 2026-04-01 | HFA-0636 | 1 | 20 | 54 | 0 | 0 |
| 2026-04-01 | HFA-0636 | 2 | 5 | 17 | 0 | 0 |
| 2026-04-01 | HFA-0636 | 3 | 20 | 52 | 0 | 0 |
| 2026-04-01 | HFA-0636 | 4 | 50 | 6 | 0 | 0 |
| 2026-04-01 | HFA-0640 | 1 | 20 | 131 | 0 | 0 |
| 2026-04-01 | HFA-0640 | 2 | 10 | 40 | 0 | 0 |
| 2026-04-01 | HFA-0640 | 3 | 20 | 127 | 4 | 0 |
| 2026-04-01 | HFA-0640 | 4 | 50 | 16 | 0 | 0 |
| 2026-04-01 | HFA-0641 | 1 | 20 | 103 | 2 | 0 |
| 2026-04-01 | HFA-0641 | 2 | 10 | 33 | 0 | 0 |
| 2026-04-01 | HFA-0641 | 3 | 20 | 103 | 0 | 0 |
| 2026-04-01 | HFA-0641 | 4 | 50 | 12 | 0 | 0 |
| 2026-04-01 | HFA-0645 | 1 | 20 | 158 | 3 | 0 |
| 2026-04-01 | HFA-0645 | 2 | 10 | 59 | 0 | 0 |
| 2026-04-01 | HFA-0645 | 3 | 20 | 156 | 3 | 0 |
| 2026-04-01 | HFA-0645 | 4 | 50 | 16 | 0 | 0 |
| 2026-04-01 | HFA-0646 | 1 | 20 | 123 | 0 | 0 |
| 2026-04-01 | HFA-0646 | 2 | 10 | 46 | 0 | 0 |
| 2026-04-01 | HFA-0646 | 3 | 20 | 123 | 0 | 0 |
| 2026-04-01 | HFA-0646 | 4 | 50 | 15 | 0 | 0 |
| 2026-04-01 | HFA-0649 | 1 | 20 | 121 | 0 | 0 |
| 2026-04-01 | HFA-0649 | 2 | 10 | 33 | 1 | 0 |
| 2026-04-01 | HFA-0649 | 3 | 20 | 118 | 4 | 0 |
| 2026-04-01 | HFA-0649 | 4 | 50 | 16 | 0 | 0 |
| 2026-04-01 | HFA-0655 | 1 | 20 | 477 | 4 | 0 |
| 2026-04-01 | HFA-0655 | 2 | 10 | 122 | 0 | 0 |
| 2026-04-01 | HFA-0655 | 3 | 20 | 458 | 0 | 0 |
| 2026-04-01 | HFA-0655 | 4 | 50 | 52 | 0 | 0 |
| 2026-04-01 | HFA-0656 | 1 | 20 | 214 | 0 | 0 |
| 2026-04-01 | HFA-0656 | 2 | 10 | 64 | 0 | 0 |
| 2026-04-01 | HFA-0656 | 3 | 20 | 207 | 0 | 0 |
| 2026-04-01 | HFA-0656 | 4 | 50 | 28 | 0 | 0 |
| 2026-04-01 | HFA-0659 | 1 | 20 | 131 | 0 | 0 |
| 2026-04-01 | HFA-0659 | 2 | 10 | 38 | 0 | 0 |
| 2026-04-01 | HFA-0659 | 3 | 20 | 112 | 0 | 0 |

… (20,437 more rows in the original file)

## host\_outage\_log\_2026-04\_09.csv

[Open the file](inputs/host_outage_log_2026-04_09.csv) · CSV table, 27 KB

| OUTAGE\_ID | TERMINAL | START | END | REASON | SOURCE | NOTE |
|---|---|---|---|---|---|---|
| N61120 | HFA-0692 | 2026-04-02 18:31:20 | 2026-04-02 21:59:20 | HW-DISP | AUTO | Dispenser fault |
| N61121 | HFA-0688 | 2026-04-03 16:27:09 | 2026-04-03 17:27:55 | COMM | AUTO | Host link down |
| N61122 | HFA-0685 | 2026-04-04 13:11:09 | 2026-04-04 13:54:10 | COMM | AUTO | Host link down |
| N61123 | HFA-0627 | 2026-04-04 22:33:17 | 2026-04-04 23:04:42 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61124 | HFA-0640 | 2026-04-06 05:09:52 | 2026-04-06 08:43:52 | HW-CARD | AUTO | Card reader fault |
| N61125 | HFA-0645 | 2026-04-06 07:35:09 | 2026-04-06 09:41:09 | HW-CARD | AUTO | Card reader fault |
| N61126 | HFA-0636 | 2026-04-06 17:02:49 | 2026-04-06 19:14:49 | HW-DISP | AUTO | Dispenser fault |
| N61127 | HFA-0611 | 2026-04-07 10:26:00 | 2026-04-07 11:34:00 | PM | MAN | Scheduled PM |
| N61128 | HFA-0636 | 2026-04-07 18:07:49 | 2026-04-07 18:49:05 | COMM | AUTO | Host link down |
| N61129 | HFA-0640 | 2026-04-08 14:06:06 | 2026-04-08 14:33:04 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61130 | HFA-0614 | 2026-04-09 10:40:00 | 2026-04-09 11:45:00 | PM | MAN | Scheduled PM |
| N61131 | HFA-0692 | 2026-04-09 18:35:11 | 2026-04-09 20:37:11 | HW-CARD | AUTO | Card reader fault |
| N61132 | HFA-0623 | 2026-04-09 18:46:37 | 2026-04-09 19:52:48 | COMM | AUTO | Host link down |
| N61133 | HFA-0685 | 2026-04-10 16:51:11 | 2026-04-10 18:03:20 | COMM | AUTO | Host link down |
| N61134 | HFA-0688 | 2026-04-11 11:56:13 | 2026-04-11 12:57:59 | COMM | AUTO | Host link down |
| N61135 | HFA-0672 | 2026-04-11 12:46:27 | 2026-04-11 14:18:27 | HW-CARD | AUTO | Card reader fault |
| N61136 | HFA-0640 | 2026-04-11 20:54:51 | 2026-04-11 23:34:51 | HW-CARD | AUTO | Card reader fault |
| N61137 | HFA-0641 | 2026-04-12 18:47:38 | 2026-04-12 19:00:39 | COMM | AUTO | Host link down |
| N61138 | HFA-0685 | 2026-04-13 13:57:08 | 2026-04-13 14:21:28 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61139 | HFA-0618 | 2026-04-13 14:01:00 | 2026-04-13 15:17:00 | PM | MAN | Scheduled PM |
| N61140 | HFA-0698 | 2026-04-13 16:30:57 | 2026-04-13 17:50:57 | HW-DISP | AUTO | Dispenser fault |
| N61141 | HFA-0623 | 2026-04-15 12:29:00 | 2026-04-15 13:32:00 | PM | MAN | Scheduled PM |
| N61142 | HFA-0614 | 2026-04-15 13:00:52 | 2026-04-15 15:00:52 | HW-DISP | AUTO | Dispenser fault |
| N61143 | HFA-0611 | 2026-04-18 11:23:45 | 2026-04-18 12:07:52 | COMM | AUTO | Host link down |
| N61144 | HFA-0614 | 2026-04-18 16:57:24 | 2026-04-18 18:55:24 | HW-CARD | AUTO | Card reader fault |
| N61145 | HFA-0698 | 2026-04-18 17:03:49 | 2026-04-18 17:49:50 | COMM | AUTO | Host link down |
| N61146 | HFA-0664 | 2026-04-19 16:35:31 | 2026-04-19 20:50:31 | HW-DISP | AUTO | Dispenser fault |
| N61147 | HFA-0627 | 2026-04-20 10:30:00 | 2026-04-20 11:42:00 | PM | MAN | Scheduled PM |
| N61148 | HFA-0631 | 2026-04-21 14:29:00 | 2026-04-21 16:01:00 | PM | MAN | Scheduled PM |
| N61149 | HFA-0631 | 2026-04-21 17:02:36 | 2026-04-21 17:20:29 | COMM | AUTO | Host link down |
| N61150 | HFA-0614 | 2026-04-21 23:05:42 | 2026-04-21 23:18:54 | COMM | AUTO | Host link down |
| N61151 | HFA-0649 | 2026-04-22 09:03:06 | 2026-04-22 09:17:23 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61152 | HFA-0636 | 2026-04-24 12:31:00 | 2026-04-24 13:45:00 | PM | MAN | Scheduled PM |
| N61153 | HFA-0660 | 2026-04-27 06:13:38 | 2026-04-27 10:12:38 | HW-DISP | AUTO | Dispenser fault |
| N61154 | HFA-0640 | 2026-04-27 13:01:00 | 2026-04-27 14:26:00 | PM | MAN | Scheduled PM |
| N61155 | HFA-0698 | 2026-04-27 17:44:07 | 2026-04-27 18:01:28 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61156 | HFA-0614 | 2026-04-27 22:07:01 | 2026-04-28 01:59:01 | HW-CARD | AUTO | Card reader fault |
| N61157 | HFA-0656 | 2026-04-29 11:03:23 | 2026-04-29 11:49:04 | COMM | AUTO | Host link down |
| N61158 | HFA-0681 | 2026-04-30 10:09:50 | 2026-04-30 10:19:07 | COMM | AUTO | Host link down |
| N61159 | HFA-0641 | 2026-04-30 13:02:00 | 2026-04-30 14:22:00 | PM | MAN | Scheduled PM |
| N61160 | HFA-0627 | 2026-05-02 20:18:39 | 2026-05-02 21:24:53 | COMM | AUTO | Host link down |
| N61161 | HFA-0645 | 2026-05-04 09:46:00 | 2026-05-04 11:21:00 | PM | MAN | Scheduled PM |
| N61162 | HFA-0655 | 2026-05-04 18:02:07 | 2026-05-04 18:34:58 | COMM | AUTO | Host link down |
| N61163 | HFA-0681 | 2026-05-04 18:50:04 | 2026-05-04 19:39:57 | COMM | AUTO | Host link down |
| N61164 | HFA-0649 | 2026-05-05 07:39:29 | 2026-05-05 08:34:29 | HW-CARD | AUTO | Card reader fault |
| N61165 | HFA-0646 | 2026-05-06 12:01:00 | 2026-05-06 13:23:00 | PM | MAN | Scheduled PM |
| N61166 | HFA-0611 | 2026-05-06 14:20:48 | 2026-05-06 14:41:27 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61167 | HFA-0698 | 2026-05-07 14:13:42 | 2026-05-07 15:14:42 | HW-DISP | AUTO | Dispenser fault |
| N61168 | HFA-0664 | 2026-05-08 08:03:53 | 2026-05-08 09:01:00 | COMM | AUTO | Host link down |
| N61169 | HFA-0649 | 2026-05-08 12:31:00 | 2026-05-08 13:45:00 | PM | MAN | Scheduled PM |
| N61170 | HFA-0623 | 2026-05-08 18:58:34 | 2026-05-08 19:14:20 | HW-RESTART | AUTO | Terminal restarted, back in service |
| N61171 | HFA-0673 | 2026-05-09 09:44:55 | 2026-05-09 10:38:45 | COMM | AUTO | Host link down |
| N61172 | HFA-0698 | 2026-05-09 20:02:17 | 2026-05-09 21:02:28 | COMM | AUTO | Host link down |
| N61173 | HFA-0655 | 2026-05-11 11:54:00 | 2026-05-11 13:16:00 | PM | MAN | Scheduled PM |
| N61174 | HFA-0614 | 2026-05-11 14:09:21 | 2026-05-11 17:19:21 | HW-CARD | AUTO | Card reader fault |
| N61175 | HFA-0672 | 2026-05-12 08:11:49 | 2026-05-12 09:01:46 | COMM | AUTO | Host link down |
| N61176 | HFA-0646 | 2026-05-12 17:48:41 | 2026-05-12 19:54:41 | HW-CARD | AUTO | Card reader fault |
| N61177 | HFA-0668 | 2026-05-13 13:08:32 | 2026-05-13 14:20:11 | COMM | AUTO | Host link down |
| N61178 | HFA-0656 | 2026-05-14 10:36:00 | 2026-05-14 11:45:00 | PM | MAN | Scheduled PM |

… (249 more rows in the original file)

## lakehead\_load\_settlement\_2026.xlsx

[Open the file](inputs/lakehead_load_settlement_2026.xlsx) · Excel workbook, 101 KB

**Sheet: Settlements**

| Lakehead Armored Services - ATM load and settlement record, account Halvorsen Fuel &amp; Food / U.P.  (time is on-site time) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOADED = cassettes put in at this visit.  REMOVED = cassettes taken out at this visit, and bins emptied, counted at the vault. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Visit | Date | Time | Terminal | Crew | Vault | P1 cassette in | P1 loaded | P2 cassette in | P2 loaded | P3 cassette in | P3 loaded | P4 cassette in | P4 loaded | P1 removed | P2 removed |
| LA88311 | 2026-03-24 | 08:13 | HFA-0611 | W1 | MQT | TC-4373 | 2000 | TC-4385 | 800 | TC-4498 | 2000 | TC-4425 | 350 |   |   |
| LA88312 | 2026-03-24 | 08:42 | HFA-0672 | S1 | MQT | TC-4346 | 1700 | TC-4316 | 600 | TC-4424 | 1700 | TC-4455 | 300 |   |   |
| LA88313 | 2026-03-24 | 09:21 | HFA-0614 | W1 | MQT | AC-2179 | 1100 | AC-2127 | 400 | AC-2162 | 1100 | AC-2158 | 200 |   |   |
| LA88314 | 2026-03-24 | 09:30 | HFA-0673 | S1 | MQT | TC-4389 | 1700 | TC-4428 | 600 | TC-4313 | 1700 | TC-4489 | 300 |   |   |
| LA88315 | 2026-03-24 | 10:27 | HFA-0677 | S1 | MQT | AC-2174 | 1100 | AC-2149 | 400 | AC-2105 | 1100 | AC-2135 | 200 |   |   |
| LA88316 | 2026-03-24 | 10:37 | HFA-0618 | W1 | MQT | TC-4466 | 1100 | TC-4435 | 400 | TC-4500 | 1100 | 4386 | 200 |   |   |
| LA88317 | 2026-03-24 | 11:15 | HFA-0681 | S1 | MQT | TC-4365 | 1600 | TC4416 | 600 | TC-4384 | 1600 | 4378 | 300 |   |   |
| LA88318 | 2026-03-24 | 11:22 | HFA-0623 | W1 | MQT | TC-4468 | 700 | TC-4490 | 300 | TC-4302 | 700 | TC-4342 | 150 |   |   |
| LA88319 | 2026-03-24 | 12:20 | HFA-0685 | S1 | MQT | TC-4336 | 1300 | TC-4349 | 500 | TC-4320 | 1300 | TC-4446 | 250 |   |   |
| LA88320 | 2026-03-24 | 12:45 | HFA-0627 | W1 | MQT | TC-4518 | 1900 | TC-4392 | 700 | TC-4517 | 1900 | TC-4448 | 350 |   |   |
| LA88321 | 2026-03-24 | 13:09 | HFA-0688 | S1 | MQT | ac-2110 | 1200 | AC-2112 | 500 | AC-2132 | 1200 | AC-2117 | 200 |   |   |
| LA88322 | 2026-03-24 | 13:25 | HFA-0631 | W1 | MQT | AC-2102 | 1000 | AC-2119 | 400 | AC-2126 | 1000 | AC2116 | 200 |   |   |
| LA88323 | 2026-03-25 | 08:16 | HFA-0636 | W2 | MQT | AC-2101 | 1000 | AC-2111 | 400 | AC-2113 | 1000 | 2104 | 150 |   |   |
| LA88324 | 2026-03-25 | 08:41 | HFA-0692 | E1 | MQT | ac-2120 | 1900 | AC-2125 | 700 | AC-2109 | 1900 | AC-2165 | 300 |   |   |
| LA88325 | 2026-03-25 | 09:32 | HFA-0640 | W2 | MQT | TC-4399 | 1500 | TC-4408 | 500 | TC-4423 | 1500 | TC-4512 | 250 |   |   |
| LA88326 | 2026-03-25 | 09:35 | HFA-0695 | E1 | MQT | TC-4405 | 1700 | TC-4306 | 600 | TC-4398 | 1700 | TC-4494 | 300 |   |   |
| LA88327 | 2026-03-25 | 10:34 | HFA-0698 | R9 | MQT | TC-4496 | 1400 | TC-4370 | 400 | TC-4504 | 1400 | TC-4401 | 200 |   |   |
| LA88328 | 2026-03-25 | 10:35 | HFA-0641 | W2 | MQT | TC-4345 | 1300 | TC-4311 | 500 | TC-4460 | 1300 | TC-4360 | 250 |   |   |
| LA88329 | 2026-03-25 | 11:13 | HFA-0645 | W2 | MQT | TC-4419 | 1200 | TC-4367 | 500 | TC-4422 | 1200 | TC-4524 | 200 |   |   |
| LA88330 | 2026-03-25 | 11:35 | HFA-0702 | R9 | MQT | TC-4501 | 1500 | TC-4391 | 500 | TC-4529 | 1500 | TC-4355 | 250 |   |   |
| LA88331 | 2026-03-25 | 12:31 | HFA-0646 | W2 | MQT | TC-4411 | 1600 | TC-4519 | 600 | TC-4412 | 1600 | TC-4473 | 300 |   |   |
| LA88332 | 2026-03-25 | 12:58 | HFA-0649 | W2 | MQT | TC-4371 | 1800 | 4372 | 600 | TC-4467 | 1800 | TC-4450 | 300 |   |   |
| LA88333 | 2026-03-26 | 08:58 | HFA-0655 | M1 | MQT | TC-4383 | 2000 | TC-4312 | 900 | TC-4379 | 2000 | TC-4421 | 450 |   |   |
| LA88334 | 2026-03-26 | 09:39 | HFA-0656 | M1 | MQT | TC-4520 | 1100 | TC-4351 | 400 | TC-4358 | 1100 | TC-4497 | 200 |   |   |
| LA88335 | 2026-03-26 | 10:40 | HFA-0659 | M1 | MQT | TC-4516 | 1300 | TC-4479 | 500 | TC-4395 | 1300 | TC-4418 | 250 |   |   |
| LA88336 | 2026-03-26 | 11:23 | HFA-0660 | M1 | MQT | TC-4437 | 1800 | TC-4356 | 700 | TC-4530 | 1800 | TC-4502 | 300 |   |   |
| LA88337 | 2026-03-26 | 12:22 | HFA-0664 | M1 | MQT | AC-2128 | 900 | ac-2154 | 400 | AC-2124 | 900 | AC2114 | 150 |   |   |
| LA88338 | 2026-03-26 | 13:37 | HFA-0668 | M1 | MQT | TC-4402 | 2000 | TC-4426 | 800 | TC-4413 | 2000 | TC-4522 | 350 |   |   |
| LA88339 | 2026-03-27 | 07:58 | HFA-0672 | S1 | MQT | TC-4393 | 1700 | TC-4509 | 600 | TC-4318 | 1700 | TC-4329 | 300 | 918 | 328 |
| LA88340 | 2026-03-27 | 12:25 | HFA-0685 | S1 | MQT | TC-4439 | 1300 | TC-4447 | 500 | TC-4457 | 1300 | TC-4462 | 250 | 593 | 245 |
| LA88341 | 2026-03-28 | 10:31 | HFA-0698 | E1 | MQT | TC-4321 | 1400 | TC-4369 | 400 | 4400 | 1400 | TC-4513 | 200 | 819 | 205 |
| LA88342 | 2026-03-28 | 11:15 | HFA-0702 | R9 | MQT | TC-4375 | 1500 | TC-4388 | 500 | TC-4380 | 1500 | tc-4343 | 250 | 675 | 245 |
| LA88343 | 2026-03-28 | 11:32 | HFA-0645 | W2 | MQT | TC-4337 | 1200 | TC-4433 | 500 | TC-4420 | 1200 | TC-4381 | 200 | 464 | 267 |
| LA88344 | 2026-03-29 | 08:25 | HFA-0655 | M1 | MQT | TC-4347 | 2000 | TC-4491 | 900 | TC-4305 | 2000 | TC-4332 | 450 | 422 | 419 |
| LA88345 | 2026-03-29 | 09:16 | HFA-0656 | M1 | MQT | TC-4440 | 1100 | TC-4443 | 400 | TC-4463 | 1100 | TC-4526 | 200 | 457 | 152 |
| LA88346 | 2026-03-31 | 08:41 | HFA-0672 | R9 | MQT | TC-4469 | 1700 | TC-4488 | 600 | TC-4361 | 1700 | TC-4309 | 300 | 336 | 204 |
| LA88347 | 2026-03-31 | 08:44 | HFA-0611 | W1 | MQT | TC-4410 | 2000 | TC-4441 | 800 | TC4499 | 2000 | TC-4459 | 350 | 681 | 383 |
| LA88348 | 2026-03-31 | 09:15 | HFA-0673 | S1 | MQT | TC-4387 | 1700 | TC-4407 | 600 | TC-4363 | 1700 | TC-4310 | 300 | 544 | 266 |
| LA88349 | 2026-03-31 | 10:01 | HFA-0614 | W1 | MQT | 2148 | 1100 | AC-2178 | 400 | AC-2115 | 1100 | AC-2138 | 200 | 423 | 172 |
| LA88350 | 2026-03-31 | 10:24 | HFA-0618 | W1 | MQT | TC-4357 | 1100 | TC-4325 | 400 | TC-4528 | 1100 | TC-4458 | 200 | 407 | 186 |
| LA88351 | 2026-03-31 | 10:25 | HFA-0677 | S1 | MQT | AC-2169 | 1100 | AC-2177 | 400 | AC-2172 | 1100 | 2173 | 200 | 411 | 161 |
| LA88352 | 2026-03-31 | 11:27 | HFA-0681 | S1 | MQT | TC-4415 | 1600 | TC-4445 | 600 | TC-4523 | 1600 | TC-4414 | 300 | 634 | 292 |
| LA88353 | 2026-03-31 | 12:27 | HFA-0627 | W1 | MQT | TC-4449 | 1900 | TC-4444 | 700 | TC-4397 | 1900 | TC-4301 | 350 | 796 | 349 |
| LA88354 | 2026-03-31 | 12:32 | HFA-0685 | S1 | MQT | TC-4485 | 1300 | TC-4340 | 500 | TC-4483 | 1300 | TC-4353 | 250 | 299 | 162 |
| LA88355 | 2026-03-31 | 13:18 | HFA-0631 | R9 | MQT | AC2106 | 1000 | AC-2159 | 400 | AC-2175 | 1000 | AC-2145 | 200 | 416 | 213 |
| LA88356 | 2026-03-31 | 13:22 | HFA-0688 | S1 | MQT | AC-2163 | 1200 | AC-2160 | 500 | AC-2151 | 1200 | AC-2133 | 200 | 529 | 292 |
| LA88357 | 2026-04-01 | 08:45 | HFA-0692 | R9 | MQT | AC-2134 | 1900 | 2153 | 700 | AC-2170 | 1900 | AC-2137 | 300 | 865 | 361 |
| LA88358 | 2026-04-01 | 08:51 | HFA-0636 | W2 | MQT | AC-2152 | 1000 | AC-2141 | 400 | AC2103 | 1000 | AC-2142 | 150 | 408 | 207 |
| LA88359 | 2026-04-01 | 09:17 | HFA-0695 | E1 | MQT | TC-4480 | 1700 | tc-4465 | 600 | TC-4304 | 1700 | TC-4307 | 300 | 667 | 286 |
| LA88360 | 2026-04-01 | 09:37 | HFA-0640 | W2 | MQT | TC-4364 | 1500 | TC-4431 | 500 | TC-4484 | 1500 | TC-4377 | 250 | 635 | 214 |
| LA88361 | 2026-04-01 | 10:26 | HFA-0698 | E1 | MQT | TC-4314 | 1400 | TC-4354 | 400 | TC-4436 | 1400 | TC-4486 | 200 | 583 | 169 |
| LA88362 | 2026-04-01 | 10:42 | HFA-0641 | W2 | MQT | TC-4404 | 1300 | TC-4515 | 500 | TC-4474 | 1300 | TC-4328 | 250 | 562 | 270 |
| LA88363 | 2026-04-01 | 11:08 | HFA-0645 | W2 | MQT | TC-4429 | 1200 | TC-4508 | 500 | TC-4432 | 1200 | TC-4396 | 200 | 327 | 216 |
| LA88364 | 2026-04-01 | 11:22 | HFA-0702 | E1 | MQT | TC-4525 | 1500 | TC-4339 | 500 | TC-4424 | 1500 | TC-4409 | 250 | 635 | 239 |
| LA88365 | 2026-04-01 | 12:42 | HFA-0646 | W2 | MQT | TC-4352 | 1600 | TC4362 | 600 | TC-4505 | 1600 | TC-4442 | 300 | 554 | 267 |
| LA88366 | 2026-04-01 | 13:23 | HFA-0649 | W2 | MQT | TC-4341 | 1800 | TC-4476 | 600 | TC-4521 | 1800 | TC-4453 | 300 | 869 | 295 |
| LA88367 | 2026-04-02 | 08:40 | HFA-0655 | M1 | MQT | TC-4417 | 2000 | TC-4493 | 900 | TC-4464 | 2000 | TC-4326 | 450 | 374 | 424 |

… (896 more rows and more columns in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| MQT | Marquette vault |
| GRB | Green Bay vault |
| W1 W2 M1 S1 E1 | Regular route crews |
| R9 | Relief crew |
| TC- | Tessaro cassette |
| AC- | Arden cassette |

## pikeline\_scorecard\_2026Q3.pdf

[Open the file](inputs/pikeline_scorecard_2026Q3.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
Pikeline Monitoring Services  |  PK-26-Q3-0417
Page 1
ATM Fleet Scorecard, Q3 2026
Prepared for Halvorsen Fuel & Food, Inc., Upper Peninsula group, 28 terminals
Pikeline Monitoring Services. Analyst: Sanjay Pruitt. Report PK-26-Q3-0417. Issued 6 October 2026
Ranking
Terminals are ranked by fault points for 1 July to 30 September. Fault points = reject count / 10 + pick failures + 2 x
restarts + jams. Higher is worse.
Rank
Terminal
Town
Model
Reject
count
Pick
failures
Restarts
Jams
Fault
points
1
HFA-0692
Manistique
Arden R-380
792
31
0
27
137
2
HFA-0685
Escanaba
Tessaro 6800
713
52
1
1
126
3
HFA-0645
Houghton
Tessaro 6800
706
19
1
0
92
4
HFA-0611
Ironwood
Tessaro 6800
225
1
18
0
60
5
HFA-0672
Iron Mountain
Tessaro 6800
465
3
1
0
52
6
HFA-0655
Marquette (US-41)
Tessaro 6800
363
13
1
0
51
7
HFA-0649
Calumet
Tessaro 6800
160
4
13
0
46
8
HFA-0656
Marquette (Third St)
Tessaro 6800
210
13
0
1
35
9
HFA-0640
L'Anse
Tessaro 6800
233
8
1
2
35
10
HFA-0627
Iron River
Tessaro 6800
290
2
1
1
34
11
HFA-0702
Sault Ste. Marie
Tessaro 6800
275
7
0
0
34
12
HFA-0660
Ishpeming
Tessaro 6800
158
9
1
3
30
13
HFA-0695
Newberry
Tessaro 6800
139
12
0
1
27
14
HFA-0677
Norway
Arden R-380
190
3
1
2
26
15
HFA-0668
Munising
Tessaro 6800
132
3
1
4
22
16
HFA-0688
Gladstone
Arden R-380
149
4
1
0
21
17
HFA-0698
St. Ignace
Tessaro 6800
95
5
2
0
18
18
HFA-0673
Kingsford
Tessaro 6800
88
5
1
0
16
19
HFA-0614
Bessemer
Arden R-380
84
2
1
4
16
20
HFA-0664
Gwinn
Arden R-380
58
4
1
2
14
21
HFA-0681
Menominee
Tessaro 6800
109
1
0
2
14
22
HFA-0646
Hancock
Tessaro 6800
64
2
1
2
12
23
HFA-0631
Crystal Falls
Arden R-380
62
3
0
3
12
24
HFA-0636
Ontonagon
Arden R-380
53
5
0
0
10
25
HFA-0641
Baraga
Tessaro 6800
74
2
0
1
10
26
HFA-0618
Wakefield
Tessaro 6800
44
4
0
1
9
27
HFA-0659
Negaunee
Tessaro 6800
44
3
0
1
8
28
HFA-0623
Watersmeet
Tessaro 6800
24
4
0
0
6

--- page 2 of 2 ---
Pikeline Monitoring Services  |  PK-26-Q3-0417
Page 2
Terminals recommended for replacement
1. Manistique (HFA-0692). Highest points in the group. Jams and rejects on every position. Replace.
2. Escanaba (HFA-0685). Rejects and pick failures both high. Dispenser worn out. Replace.
3. Houghton (HFA-0645). Four dispenser calls in the quarter and one pick module already fitted without result.
Replace.
4. Ironwood (HFA-0611). 18 restarts. We compared each restart time with the store power log and found no power
event within 15 minutes of any of them. The fault is inside the terminal. Replace.
5. Iron Mountain (HFA-0672). Rejects climbed sharply in September. Cleaning made no difference. Replace.
6. Marquette (HFA-0655). Reject and pick failure counts among the highest in the group, under heavy use. Replace
before it fails.
Terminals ranked 7 to 28 need no action beyond scheduled PM.
Software 5.10.2
Nine Tessaro terminals took release 5.10.2 on 14 to 16 July. Their combined reject count fell 21% (average month in
Q2 against average of August and September). The twelve Tessaro terminals still on 4.8.7 rose 97% on the same
comparison. We recommend loading 5.10.2 on the remaining twelve.
Cash outages
Newberry (HFA-0695) was closed for lack of $20 notes nine times since mid July. Hardware is healthy: few faults,
device availability above 99.9%. One load a week no longer covers demand. We recommend a second weekly load.
```

## service\_calls\_2026-04\_09.xlsx

[Open the file](inputs/service_calls_2026-04_09.xlsx) · Excel workbook, 10 KB

**Sheet: Calls**

| WO | Date | Terminal | Town | Tech | Type | Notes |
|---|---|---|---|---|---|---|
| WO-263121 | 2026-04-06 | HFA-0636 | Ontonagon | King | Call | Jammed note removed. Test OK. |
| WO-263124 | 2026-04-07 | HFA-0611 | Ironwood | Li | PM | PM done. 100-note test, 1 reject. |
| WO-263127 | 2026-04-09 | HFA-0614 | Bessemer | Li | PM | PM done. Reader, pick heads, rollers cleaned. 100-note test, 0 rejects. |
| WO-263130 | 2026-04-13 | HFA-0618 | Wakefield | Li | PM | PM done. 100-note test, 1 reject. |
| WO-263132 | 2026-04-13 | HFA-0698 | St. Ignace | King | Call | Reset on arrival. Test OK. |
| WO-263136 | 2026-04-15 | HFA-0623 | Watersmeet | Li | PM | PM done. 100-note test, 1 reject. |
| WO-263138 | 2026-04-15 | HFA-0614 | Bessemer | Li | Call | Reset on arrival. Test OK. |
| WO-263141 | 2026-04-18 | HFA-0614 | Bessemer | Li | Call | Card removed from reader. Test OK. |
| WO-263145 | 2026-04-20 | HFA-0627 | Iron River | Li | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263148 | 2026-04-21 | HFA-0631 | Crystal Falls | Li | PM | PM done. Reader, pick heads, rollers cleaned. 100-note test, 0 rejects. |
| WO-263150 | 2026-04-24 | HFA-0636 | Ontonagon | King | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263154 | 2026-04-27 | HFA-0660 | Ishpeming | King | Call | Reset on arrival. Test OK. |
| WO-263156 | 2026-04-27 | HFA-0640 | L'Anse | King | PM | PM done. Test OK. |
| WO-263160 | 2026-04-30 | HFA-0641 | Baraga | King | PM | PM done. Test OK. |
| WO-263163 | 2026-05-04 | HFA-0645 | Houghton | King | PM | PM done. Replaced receipt cutter blade. Test OK. |
| WO-263165 | 2026-05-05 | HFA-0649 | Calumet | King | Phone | Store pulled stuck card. Reads OK. |
| WO-263169 | 2026-05-06 | HFA-0646 | Hancock | King | PM | PM done. Replaced receipt cutter blade. Test OK. |
| WO-263171 | 2026-05-07 | HFA-0698 | St. Ignace | King | Phone | Jam cleared by store with phone help. OK. |
| WO-263174 | 2026-05-08 | HFA-0649 | Calumet | King | PM | PM done. 100-note test, 1 reject. |
| WO-263178 | 2026-05-11 | HFA-0655 | Marquette | King | PM | PM done. Reader, pick heads, rollers cleaned. 100-note test, 0 rejects. |
| WO-263181 | 2026-05-11 | HFA-0614 | Bessemer | Li | Call | Reader reset. OK. |
| WO-263183 | 2026-05-12 | HFA-0646 | Hancock | King | Call | Card removed from reader. Test OK. |
| WO-263186 | 2026-05-14 | HFA-0656 | Marquette | King | PM | PM done. Test OK. |
| WO-263189 | 2026-05-18 | HFA-0659 | Negaunee | King | PM | PM done. 100-note test, 1 reject. |
| WO-263192 | 2026-05-20 | HFA-0660 | Ishpeming | King | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263196 | 2026-05-20 | HFA-0681 | Menominee | Li | Call | Reset on arrival. Test OK. |
| WO-263198 | 2026-05-23 | HFA-0695 | Newberry | King | Call | Card removed from reader. Test OK. |
| WO-263202 | 2026-05-25 | HFA-0664 | Gwinn | King | PM | PM done. 100-note test, 1 reject. |
| WO-263204 | 2026-05-26 | HFA-0668 | Munising | King | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263208 | 2026-05-29 | HFA-0672 | Iron Mountain | Li | PM | PM done. Test OK. |
| WO-263211 | 2026-06-01 | HFA-0673 | Kingsford | Li | PM | PM done. Reader, pick heads, rollers cleaned. 100-note test, 0 rejects. |
| WO-263213 | 2026-06-04 | HFA-0677 | Norway | Li | PM | PM done. Test OK. |
| WO-263216 | 2026-06-08 | HFA-0681 | Menominee | Li | PM | PM done. Replaced receipt cutter blade. Test OK. |
| WO-263219 | 2026-06-09 | HFA-0685 | Escanaba | Li | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263222 | 2026-06-10 | HFA-0688 | Gladstone | Li | Phone | Jam cleared by store with phone help. OK. |
| WO-263226 | 2026-06-12 | HFA-0688 | Gladstone | Li | PM | PM done. Reader, pick heads, rollers cleaned. 100-note test, 0 rejects. |
| WO-263229 | 2026-06-12 | HFA-0660 | Ishpeming | King | Phone | Store pulled stuck card. Reads OK. |
| WO-263232 | 2026-06-12 | HFA-0641 | Baraga | King | Phone | Jam cleared by store with phone help. OK. |
| WO-263234 | 2026-06-15 | HFA-0692 | Manistique | King | PM | PM done. Fans cleared of dust. Test OK. |
| WO-263238 | 2026-06-16 | HFA-0677 | Norway | Li | Call | Jammed note removed. Test OK. |
| WO-263241 | 2026-06-18 | HFA-0673 | Kingsford | Li | Call | Jammed note removed. Test OK. |
| WO-263244 | 2026-06-18 | HFA-0695 | Newberry | King | PM | PM done. Replaced receipt cutter blade. Test OK. |
| WO-263247 | 2026-06-19 | HFA-0641 | Baraga | King | Phone | Store pulled stuck card. Reads OK. |
| WO-263249 | 2026-06-22 | HFA-0698 | St. Ignace | King | PM | PM done. 100-note test, 1 reject. |
| WO-263253 | 2026-06-22 | HFA-0631 | Crystal Falls | Li | Phone | Jam cleared by store with phone help. OK. |
| WO-263256 | 2026-06-24 | HFA-0627 | Iron River | Li | Call | Store says machine is slow counting 20s. Cleaned pick heads. Test OK. |
| WO-263258 | 2026-06-24 | HFA-0702 | Sault Ste. Marie | King | PM | PM done. 100-note test, 1 reject. |
| WO-263262 | 2026-06-25 | HFA-0611 | Ironwood | Li | Call | Reset on arrival. Test OK. |
| WO-263265 | 2026-06-29 | HFA-0611 | Ironwood | Li | Install | Moved terminal 12 ft to east wall for bakery remodel. New outlet by store's contractor, off the bakery panel. Levelled, anchored, tested. |
| WO-263268 | 2026-06-29 | HFA-0702 | Sault Ste. Marie | King | Call | Reset on arrival. Test OK. |
| WO-263271 | 2026-07-04 | HFA-0681 | Menominee | Li | Phone | Jam cleared by store with phone help. OK. |
| WO-263274 | 2026-07-04 | HFA-0631 | Crystal Falls | Li | Call | Jammed note removed. Test OK. |
| WO-263277 | 2026-07-04 | HFA-0631 | Crystal Falls | Li | Call | Jammed note removed. Test OK. |
| WO-263279 | 2026-07-06 | HFA-0614 | Bessemer | Li | Phone | Jam cleared by store with phone help. OK. |
| WO-263283 | 2026-07-12 | HFA-0692 | Manistique | King | Call | Transport jams. Cleaned transport, removed note fragment. Test OK. |
| WO-263285 | 2026-07-12 | HFA-0659 | Negaunee | King | Phone | Store pulled stuck card. Reads OK. |
| WO-263288 | 2026-07-14 | HFA-0618 | Wakefield | Barnes | Remote | Software 5.10.2 loaded. Release items: EMV kernel update, dispenser status reporting aligned to event model, receipt font. Test transaction OK. |
| WO-263292 | 2026-07-14 | HFA-0627 | Iron River | Barnes | Remote | Software 5.10.2 loaded. Release items: EMV kernel update, dispenser status reporting aligned to event model, receipt font. Test transaction OK. |
| WO-263294 | 2026-07-15 | HFA-0641 | Baraga | Barnes | Remote | Software 5.10.2 loaded. Release items: EMV kernel update, dispenser status reporting aligned to event model, receipt font. Test transaction OK. |

… (39 more rows in the original file)

## store\_power\_events\_2026-04\_09.csv

[Open the file](inputs/store_power_events_2026-04_09.csv) · CSV table, 11 KB

| EVT | STORE | TS | EVENT | MIN\_PCT\_NOMINAL | DURATION\_MS |
|---|---|---|---|---|---|
| BM20417 | 688 | 2026-04-02 13:00:14 | SAG | 83 | 60 |
| BM20418 | 646 | 2026-04-03 18:18:14 | SAG | 81 | 160 |
| BM20419 | 659 | 2026-04-04 10:41:16 | SAG | 88 | 80 |
| BM20420 | 688 | 2026-04-04 15:43:25 | SAG | 84 | 310 |
| BM20421 | 673 | 2026-04-04 21:10:02 | SAG | 84 | 380 |
| BM20422 | 623 | 2026-04-05 07:14:34 | SAG | 85 | 80 |
| BM20423 | 641 | 2026-04-05 17:32:31 | SAG | 89 | 550 |
| BM20424 | 698 | 2026-04-06 17:08:18 | SAG | 84 | 370 |
| BM20425 | 668 | 2026-04-07 14:41:01 | SAG | 87 | 360 |
| BM20426 | 627 | 2026-04-08 08:44:33 | SAG | 86 | 410 |
| BM20427 | 627 | 2026-04-08 12:11:08 | SAG | 87 | 490 |
| BM20428 | 673 | 2026-04-08 12:26:03 | SAG | 83 | 470 |
| BM20429 | 640 | 2026-04-09 13:03:50 | SAG | 88 | 520 |
| BM20430 | 627 | 2026-04-12 11:33:11 | SAG | 84 | 530 |
| BM20431 | 673 | 2026-04-12 12:31:20 | SAG | 86 | 590 |
| BM20432 | 668 | 2026-04-12 19:09:44 | SAG | 87 | 570 |
| BM20433 | 640 | 2026-04-13 08:24:05 | SAG | 83 | 330 |
| BM20434 | 681 | 2026-04-14 11:47:15 | SAG | 82 | 240 |
| BM20435 | 656 | 2026-04-15 08:19:47 | SAG | 88 | 320 |
| BM20436 | 655 | 2026-04-15 19:33:56 | SAG | 89 | 170 |
| BM20437 | 664 | 2026-04-17 18:12:19 | SAG | 81 | 160 |
| BM20438 | 695 | 2026-04-19 16:21:39 | SAG | 82 | 310 |
| BM20439 | 695 | 2026-04-20 10:46:04 | SAG | 81 | 430 |
| BM20440 | 702 | 2026-04-21 13:27:15 | SAG | 86 | 80 |
| BM20441 | 611 | 2026-04-22 17:27:57 | SAG | 87 | 310 |
| BM20442 | 668 | 2026-04-23 18:02:38 | SAG | 88 | 140 |
| BM20443 | 646 | 2026-04-25 19:00:04 | SAG | 88 | 470 |
| BM20444 | 681 | 2026-04-26 15:50:54 | SAG | 82 | 110 |
| BM20445 | 656 | 2026-04-28 12:06:10 | SAG | 89 | 100 |
| BM20446 | 688 | 2026-04-28 15:14:51 | SAG | 87 | 120 |
| BM20447 | 656 | 2026-04-29 08:12:02 | SAG | 86 | 500 |
| BM20448 | 656 | 2026-04-30 19:10:31 | SAG | 85 | 520 |
| BM20449 | 698 | 2026-05-01 20:28:47 | SAG | 84 | 210 |
| BM20450 | 664 | 2026-05-02 18:48:41 | SAG | 88 | 320 |
| BM20451 | 688 | 2026-05-03 21:54:48 | SAG | 88 | 480 |
| BM20452 | 631 | 2026-05-05 21:31:58 | SAG | 85 | 210 |
| BM20453 | 618 | 2026-05-06 19:51:09 | SAG | 86 | 120 |
| BM20454 | 685 | 2026-05-08 13:51:27 | SAG | 83 | 340 |
| BM20455 | 695 | 2026-05-09 17:23:46 | SAG | 85 | 320 |
| BM20456 | 640 | 2026-05-10 03:38:55 | SAG | 87 | 180 |
| BM20457 | 688 | 2026-05-10 09:04:56 | SAG | 87 | 430 |
| BM20458 | 692 | 2026-05-10 17:04:35 | SAG | 87 | 290 |
| BM20459 | 618 | 2026-05-10 19:05:09 | SAG | 88 | 210 |
| BM20460 | 672 | 2026-05-11 15:32:48 | SAG | 87 | 210 |
| BM20461 | 664 | 2026-05-11 18:30:19 | SAG | 86 | 230 |
| BM20462 | 623 | 2026-05-12 08:26:52 | SAG | 83 | 240 |
| BM20463 | 659 | 2026-05-12 13:25:07 | SAG | 86 | 480 |
| BM20464 | 623 | 2026-05-12 14:05:29 | SAG | 89 | 150 |
| BM20465 | 677 | 2026-05-12 20:44:02 | SAG | 87 | 110 |
| BM20466 | 636 | 2026-05-13 18:32:56 | SAG | 84 | 120 |
| BM20467 | 627 | 2026-05-14 16:09:37 | SAG | 88 | 350 |
| BM20468 | 645 | 2026-05-15 05:24:43 | SAG | 81 | 230 |
| BM20469 | 636 | 2026-05-16 06:28:37 | SAG | 86 | 440 |
| BM20470 | 640 | 2026-05-16 13:29:09 | SAG | 86 | 220 |
| BM20471 | 640 | 2026-05-17 08:17:54 | SAG | 84 | 490 |
| BM20472 | 641 | 2026-05-18 16:42:00 | INTERRUPTION | 0 | 2045000 |
| BM20473 | 636 | 2026-05-18 16:42:01 | INTERRUPTION | 0 | 2956000 |
| BM20474 | 640 | 2026-05-18 16:42:04 | INTERRUPTION | 0 | 2981000 |
| BM20475 | 649 | 2026-05-20 08:03:52 | SAG | 82 | 360 |

… (189 more rows in the original file)

## terminal\_event\_log\_2026-04\_09.csv

[Open the file](inputs/terminal_event_log_2026-04_09.csv) · CSV table, 695 KB

| SEQ | TERMINAL | TERM\_TS | CODE | SEV | TEXT | DETAIL |
|---|---|---|---|---|---|---|
| 700311 | HFA-0677 | 2026-04-01 05:04:12 | DSP-3140 | I | Notes retracted, not taken |   |
| 700312 | HFA-0692 | 2026-04-01 06:29:55 | DSP-3130 | I | Notes diverted to purge | POS2 |
| 700313 | HFA-0649 | 2026-04-01 07:40:03 | DSP-3130 | I | Notes diverted to purge | POS2 |
| 700314 | HFA-0692 | 2026-04-01 08:36:55 | SAF-6001 | I | Safe door open |   |
| 700315 | HFA-0636 | 2026-04-01 08:42:48 | SAF-6001 | I | Safe door open |   |
| 700316 | HFA-0692 | 2026-04-01 08:48:57 | SAF-6002 | I | Safe door closed |   |
| 700317 | HFA-0636 | 2026-04-01 08:59:49 | SAF-6002 | I | Safe door closed |   |
| 700318 | HFA-0695 | 2026-04-01 09:08:19 | SAF-6001 | I | Safe door open |   |
| 700319 | HFA-0695 | 2026-04-01 09:21:31 | SAF-6002 | I | Safe door closed |   |
| 700320 | HFA-0640 | 2026-04-01 09:25:30 | SAF-6001 | I | Safe door open |   |
| 700321 | HFA-0640 | 2026-04-01 09:40:37 | SAF-6002 | I | Safe door closed |   |
| 700322 | HFA-0645 | 2026-04-01 09:55:33 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700323 | HFA-0698 | 2026-04-01 10:15:33 | SAF-6001 | I | Safe door open |   |
| 700324 | HFA-0673 | 2026-04-01 10:16:32 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700325 | HFA-0688 | 2026-04-01 10:32:30 | DSP-3104 | I | Alternate cassette selected | POS1 |
| 700326 | HFA-0698 | 2026-04-01 10:34:09 | SAF-6002 | I | Safe door closed |   |
| 700327 | HFA-0641 | 2026-04-01 10:34:59 | SAF-6001 | I | Safe door open |   |
| 700328 | HFA-0641 | 2026-04-01 10:50:03 | SAF-6002 | I | Safe door closed |   |
| 700329 | HFA-0645 | 2026-04-01 10:56:01 | SAF-6001 | I | Safe door open |   |
| 700330 | HFA-0702 | 2026-04-01 11:11:53 | SAF-6001 | I | Safe door open |   |
| 700331 | HFA-0645 | 2026-04-01 11:12:33 | SAF-6002 | I | Safe door closed |   |
| 700332 | HFA-0702 | 2026-04-01 11:26:11 | SAF-6002 | I | Safe door closed |   |
| 700333 | HFA-0695 | 2026-04-01 12:07:10 | DSP-3140 | I | Notes retracted, not taken |   |
| 700334 | HFA-0655 | 2026-04-01 12:28:20 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700335 | HFA-0646 | 2026-04-01 12:29:13 | SAF-6001 | I | Safe door open |   |
| 700336 | HFA-0640 | 2026-04-01 12:31:06 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700337 | HFA-0646 | 2026-04-01 12:48:12 | SAF-6002 | I | Safe door closed |   |
| 700338 | HFA-0649 | 2026-04-01 13:01:48 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700339 | HFA-0649 | 2026-04-01 13:14:33 | SAF-6001 | I | Safe door open |   |
| 700340 | HFA-0649 | 2026-04-01 13:29:32 | SAF-6002 | I | Safe door closed |   |
| 700341 | HFA-0685 | 2026-04-01 15:18:07 | DSP-3140 | I | Notes retracted, not taken |   |
| 700342 | HFA-0681 | 2026-04-01 15:25:41 | DSP-3140 | I | Notes retracted, not taken |   |
| 700343 | HFA-0692 | 2026-04-01 15:42:26 | DSP-3130 | I | Notes diverted to purge | POS2 |
| 700344 | HFA-0677 | 2026-04-01 15:49:02 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700345 | HFA-0649 | 2026-04-01 16:54:33 | DSP-3104 | I | Alternate cassette selected | POS1 |
| 700346 | HFA-0641 | 2026-04-01 18:08:22 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700347 | HFA-0655 | 2026-04-01 18:26:57 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700348 | HFA-0645 | 2026-04-01 20:39:48 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700349 | HFA-0698 | 2026-04-01 22:13:11 | DSP-3140 | I | Notes retracted, not taken |   |
| 700350 | HFA-0673 | 2026-04-01 22:47:47 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700351 | HFA-0611 | 2026-04-02 05:45:06 | RCP-5001 | I | Receipt paper low |   |
| 700352 | HFA-0672 | 2026-04-02 08:20:40 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700353 | HFA-0698 | 2026-04-02 08:32:36 | RCP-5001 | I | Receipt paper low |   |
| 700354 | HFA-0655 | 2026-04-02 08:33:15 | SAF-6001 | I | Safe door open |   |
| 700355 | HFA-0655 | 2026-04-02 08:47:47 | SAF-6002 | I | Safe door closed |   |
| 700356 | HFA-0692 | 2026-04-02 08:50:39 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700357 | HFA-0673 | 2026-04-02 09:05:22 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700358 | HFA-0656 | 2026-04-02 09:14:01 | SAF-6001 | I | Safe door open |   |
| 700359 | HFA-0656 | 2026-04-02 09:31:41 | SAF-6002 | I | Safe door closed |   |
| 700360 | HFA-0655 | 2026-04-02 09:36:41 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700361 | HFA-0677 | 2026-04-02 09:54:53 | DSP-3130 | I | Notes diverted to purge | POS1 |
| 700362 | HFA-0659 | 2026-04-02 10:26:23 | SAF-6001 | I | Safe door open |   |
| 700363 | HFA-0692 | 2026-04-02 10:37:35 | RCP-5001 | I | Receipt paper low |   |
| 700364 | HFA-0659 | 2026-04-02 10:44:06 | SAF-6002 | I | Safe door closed |   |
| 700365 | HFA-0660 | 2026-04-02 11:28:28 | SAF-6001 | I | Safe door open |   |
| 700366 | HFA-0660 | 2026-04-02 11:40:09 | SAF-6002 | I | Safe door closed |   |
| 700367 | HFA-0664 | 2026-04-02 11:51:59 | SAF-6001 | I | Safe door open |   |
| 700368 | HFA-0673 | 2026-04-02 12:04:51 | DSP-3130 | I | Notes diverted to purge | POS3 |
| 700369 | HFA-0664 | 2026-04-02 12:11:29 | SAF-6002 | I | Safe door closed |   |

… (9,596 more rows in the original file)

## wagner\_request\_2026-10-09.eml

[Open the file](inputs/wagner_request_2026-10-09.eml) · email, 2 KB

```
From: Donald Wagner <d.wagner@halvorsenfuelfood.com>
To: Debra Goldberg <d.goldberg@halvorsenfuelfood.com>
Cc: Ama Pierce <a.pierce@halvorsenfuelfood.com>
Date: Fri, 09 Oct 2026 16:12:08 -0400
Subject: ATM money before deer season - three items for your signature

Debra,

Pikeline's third quarter scorecard came in Tuesday and it says what my store managers have been saying all summer. I want three things approved so they are moving before the opener on November 15. Capital closes for the year on the 23rd.

1. Replace the six terminals at the bottom of the scorecard.
   HFA-0692  Manistique
   HFA-0685  Escanaba
   HFA-0645  Houghton
   HFA-0611  Ironwood
   HFA-0672  Iron Mountain
   HFA-0655  Marquette, US-41 W
   New Tessaro 6800s at $17,900 each installed, $107,400 for the six. Tessaro quotes nine weeks from order, so they will not all be in for opening day, but the order has to go now.

2. Load software 5.10.2 on the other twelve Tessaro machines. $340 each, $4,080. The nine that have it dropped their rejects by 21 percent. I do not see why we would wait.

3. A second cash run every week at Newberry. Lakehead charges $195 a stop. It has run out of twenties nine times since July and that store is the only machine for a long way in any direction. I would like it from now through March, 24 weeks, $4,680.

Ama has the Lakehead side ready if you approve item 3.

I know your people like to fix things. Houghton has been fixed four times. At some point it is cheaper to stop.

Donald

Donald Wagner
Regional Director, Northern Stores
Halvorsen Fuel & Food, Inc.
```
