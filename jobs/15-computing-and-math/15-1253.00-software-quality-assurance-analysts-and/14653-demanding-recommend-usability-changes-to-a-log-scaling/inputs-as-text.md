# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 6.1\_estimates.xlsx

[Open the file](inputs/6.1_estimates.xlsx) · Excel workbook, 10 KB

**Sheet: Items**

| Item | Area | Change | Est. hours | Needs | Notes |
|---|---|---|---|---|---|
| E01 | Deduct | Cap any entry over 100 at 100 and continue; remove E-214 | 4 |   | Dev memo P1 |
| E02 | Deduct | Take deduct in board feet, convert to whole percent on the handheld for the host record, show net bf on the entry screen before Save. Keeps the figure as keyed in the local log | 26 | E03 | Not in memo. Raised by Peter in September |
| E03 | Deduct | Label and unit printed outside the field, always visible | 5 |   | Not in memo |
| E04 | Deduct | Switch beside the field to key either bf or percent; remembers last setting | 18 | E03 | Not in memo |
| E05 | Species | Dialog on every Save: "Species is DF. Correct?" Yes / No | 8 |   | Dev memo P2 |
| E06 | Species | Row of species keys on the entry screen, filled from the load's declared list plus OTHER; picker stays behind OTHER | 24 |   | Not in memo. Needs 48 dp or more of screen height |
| E07 | Species | Carry species forward only when the load declares one species; otherwise blank until chosen. Save refuses blank | 14 |   | Not in memo. Declared list is already on the handheld |
| E08 | Species | Remove carry-forward for all loads; picker for every log | 3 |   | Not in memo |
| E09 | Display | Dark theme, all screens, with setting | 40 |   | Dev memo P3 |
| E10 | Display | Accent color to #F58220 on Save and OK, white text | 6 |   | Dev memo P4 |
| E11 | Display | Revise color tokens for text, hints, borders and buttons; add text to the species dot | 8 |   | Not in memo. If done with E10 count once, 8 h |
| E12 | Layout | Bring back the 5.4 entry screen as a per-user setting; keep both | 44 |   | Dev memo P5. Both screens must then be maintained |
| E13 | Void | Dialog: "Void last log?" Yes / No | 5 |   | Dev memo P6 |
| E14 | Void | Move Void off the Save row to the last-log strip; after a void show the log with UNDO until the next Save | 14 |   | Not in memo |
| E15 | Layout | All keys 72 dp; keypad moves to its own page | 30 |   | Dev memo P7 |
| E16 | Close load | Close-load screen shows only exceptions: gaps in log numbers, count against ticket, species not declared. Will not close until each is cleared | 16 |   | Not in memo |
| E17 | Edit | Edit a saved log in place from the last-log strip or the load list | 28 | E14 | Dev memo P8 |
| E18 | Entry | Voice entry of length and diameter, trial | 80 |   | Ticket request |
| E19 | Messages | Rewrite entry messages to say what is wrong and what to key | 6 |   | Not in memo |
|   |   | Hours include coding and the developer's own tests. Code review and release work are on the Time sheet. Estimates by H. Olson, J. Garrett and P. Chavez, November 12. |   |   |   |

**Sheet: Time 6.1**

| 6.1 window: Monday November 30 to Friday December 18, 2026 (15 working days) |   |   |   |   |   |
|---|---|---|---|---|---|
| Developer | Days in window | Days away | Hours per day on RampBook | Hours | Remarks |
| H. Olson | 15 | 0 | 2 | 30 | Rest of day on host and management |
| J. Garrett | 15 | 2 | 6 | 78 | Away Dec 10 and 11 |
| P. Chavez | 15 | 5 | 6 | 60 | On the 5.4 ramps Nov 30 to Dec 4 |
| Total |   |   |   | 168 |   |
| Set aside before any item |   |   |   |   |   |
| Support rotation |   |   |   | 18 |   |
| Release build and regression fixes |   |   |   | 36 |   |
| Code review |   |   |   | 12 |   |

## check\_scale\_2026.xlsx

[Open the file](inputs/check_scale_2026.xlsx) · Excel workbook, 106 KB

**Sheet: Check loads**

| Load | Ramp | Check date | Check scaler | Reason | Logs on ground | Remarks |
|---|---|---|---|---|---|---|
| CRS-26-02123 | CRS | 2026-06-22 | CK-1 | R | 31 |   |
| NOT-26-03161 | NOT | 2026-06-24 | CK-1 | R | 24 |   |
| GOS-26-04464 | GOS | 2026-06-25 | CK-1 | R | 30 |   |
| MAP-26-05281 | MAP | 2026-06-26 | CK-2 | R | 31 |   |
| GOS-26-04508 | GOS | 2026-06-30 | CK-2 | R | 24 |   |
| NOT-26-03211 | NOT | 2026-06-30 | CK-2 | R | 27 |   |
| MAP-26-05325 | MAP | 2026-07-02 | CK-2 | R | 28 |   |
| CRS-26-02172 | CRS | 2026-07-03 | CK-1 | R | 38 |   |
| MAP-26-05370 | MAP | 2026-07-06 | CK-1 | R | 24 |   |
| GOS-26-04562 | GOS | 2026-07-07 | CK-2 | R | 35 |   |
| NOT-26-03259 | NOT | 2026-07-07 | CK-2 | R | 25 |   |
| CRS-26-02226 | CRS | 2026-07-09 | CK-1 | R | 30 |   |
| NOT-26-03256 | NOT | 2026-07-13 | CK-2 | Q | 35 | Mill query |
| NOT-26-03262 | NOT | 2026-07-13 | CK-2 | Q | 31 | Mill query |
| GOS-26-04612 | GOS | 2026-07-14 | CK-1 | R | 33 |   |
| CRS-26-02281 | CRS | 2026-07-16 | CK-1 | R | 30 |   |
| MAP-26-05418 | MAP | 2026-07-17 | CK-2 | R | 32 |   |
| NOT-26-03310 | NOT | 2026-07-17 | CK-2 | R | 29 |   |
| NOT-26-03359 | NOT | 2026-07-21 | CK-1 | R | 27 |   |
| MAP-26-05465 | MAP | 2026-07-22 | CK-2 | R | 22 |   |
| CRS-26-02331 | CRS | 2026-07-24 | CK-2 | R | 32 |   |
| CRS-26-02376 | CRS | 2026-07-27 | CK-1 | R | 26 |   |
| GOS-26-04662 | GOS | 2026-07-27 | CK-2 | R | 25 |   |
| NOT-26-03407 | NOT | 2026-07-27 | CK-2 | R | 34 |   |
| GOS-26-04709 | GOS | 2026-07-29 | CK-1 | R | 29 |   |
| MAP-26-05510 | MAP | 2026-07-31 | CK-1 | R | 25 |   |
| GOS-26-04756 | GOS | 2026-08-04 | CK-1 | R | 31 |   |
| NOT-26-03461 | NOT | 2026-08-05 | CK-1 | R | 24 |   |
| CRS-26-02423 | CRS | 2026-08-06 | CK-2 | R | 28 |   |
| MAP-26-05565 | MAP | 2026-08-06 | CK-2 | R | 32 |   |
| CRS-26-02466 | CRS | 2026-08-10 | CK-1 | R | 34 |   |
| MAP-26-05616 | MAP | 2026-08-11 | CK-1 | R | 29 |   |
| GOS-26-04799 | GOS | 2026-08-12 | CK-1 | R | 28 |   |
| NOT-26-03512 | NOT | 2026-08-12 | CK-2 | R | 24 |   |
| MAP-26-05665 | MAP | 2026-08-17 | CK-2 | R | 25 |   |
| CRS-26-02512 | CRS | 2026-08-20 | CK-2 | R | 31 |   |
| NOT-26-03558 | NOT | 2026-08-20 | CK-1 | R | 28 |   |
| GOS-26-04844 | GOS | 2026-08-21 | CK-1 | R | 25 |   |
| GOS-26-04888 | GOS | 2026-08-27 | CK-2 | R | 26 |   |
| CRS-26-02559 | CRS | 2026-08-31 | CK-1 | R | 35 |   |
| MAP-26-05713 | MAP | 2026-08-31 | CK-2 | R | 37 |   |
| NOT-26-03612 | NOT | 2026-08-31 | CK-1 | R | 28 |   |
| CRS-26-02610 | CRS | 2026-09-08 | CK-2 | R | 23 |   |
| NOT-26-03663 | NOT | 2026-09-08 | CK-2 | R | 31 |   |
| GOS-26-04938 | GOS | 2026-09-09 | CK-1 | R | 32 |   |
| MAP-26-05766 | MAP | 2026-09-11 | CK-1 | R | 26 |   |
| NOT-26-03666 | NOT | 2026-09-14 | CK-1 | Q | 29 | Mill query, net short of sort yard |
| CRS-26-02657 | CRS | 2026-09-16 | CK-2 | R | 27 |   |
| NOT-26-03706 | NOT | 2026-09-17 | CK-2 | R | 24 |   |
| GOS-26-04987 | GOS | 2026-09-18 | CK-2 | R | 20 |   |
| MAP-26-05817 | MAP | 2026-09-18 | CK-2 | R | 36 |   |
| CRS-26-02654 | CRS | 2026-09-21 | CK-1 | Q | 28 | Landowner asked about net |
| GOS-26-05040 | GOS | 2026-09-22 | CK-2 | R | 28 |   |
| CRS-26-02712 | CRS | 2026-09-23 | CK-2 | R | 33 |   |
| MAP-26-05869 | MAP | 2026-09-23 | CK-2 | R | 25 |   |
| NOT-26-03752 | NOT | 2026-09-25 | CK-2 | R | 35 |   |
| GOS-26-05038 | GOS | 2026-09-29 | CK-1 | Q | 27 | Landowner query |
| CRS-26-02759 | CRS | 2026-09-30 | CK-2 | R | 28 |   |
| GOS-26-05094 | GOS | 2026-10-01 | CK-1 | R | 41 |   |

… (36 more rows in the original file)

**Sheet: Check logs**

| Load | Log no | Species | Length ft | Diam in | Gross bf | Deduct bf | Net bf | Grade |
|---|---|---|---|---|---|---|---|---|
| CRS-26-02123 | 1 | DF | 32 | 10 | 110 | 0 | 110 | 3S |
| CRS-26-02123 | 2 | DF | 40 | 15 | 360 | 0 | 360 | 2S |
| CRS-26-02123 | 3 | DF | 32 | 9 | 80 | 0 | 80 | 3S |
| CRS-26-02123 | 4 | DF | 40 | 12 | 210 | 0 | 210 | 2S |
| CRS-26-02123 | 5 | DF | 24 | 8 | 50 | 0 | 50 | 3S |
| CRS-26-02123 | 6 | DF | 26 | 13 | 170 | 0 | 170 | 2S |
| CRS-26-02123 | 7 | DF | 16 | 10 | 60 | 0 | 60 | 3S |
| CRS-26-02123 | 8 | DF | 32 | 12 | 170 | 0 | 170 | 2S |
| CRS-26-02123 | 9 | DF | 40 | 8 | 80 | 10 | 70 | 3S |
| CRS-26-02123 | 10 | DF | 40 | 17 | 480 | 70 | 410 | 2S |
| CRS-26-02123 | 11 | DF | 40 | 8 | 80 | 0 | 80 | 3S |
| CRS-26-02123 | 12 | DF | 36 | 11 | 160 | 0 | 160 | 3S |
| CRS-26-02123 | 13 | DF | 32 | 8 | 60 | 0 | 60 | 3S |
| CRS-26-02123 | 14 | DF | 40 | 7 | 50 | 0 | 50 | 3S |
| CRS-26-02123 | 15 | DF | 40 | 8 | 80 | 0 | 80 | 3S |
| CRS-26-02123 | 16 | DF | 24 | 12 | 130 | 0 | 130 | 2S |
| CRS-26-02123 | 17 | DF | 32 | 10 | 110 | 0 | 110 | 3S |
| CRS-26-02123 | 18 | DF | 32 | 11 | 140 | 0 | 140 | 3S |
| CRS-26-02123 | 19 | DF | 26 | 12 | 140 | 40 | 100 | 2S |
| CRS-26-02123 | 20 | DF | 32 | 7 | 40 | 0 | 40 | 3S |
| CRS-26-02123 | 21 | DF | 40 | 14 | 310 | 0 | 310 | 2S |
| CRS-26-02123 | 22 | DF | 32 | 8 | 60 | 0 | 60 | 3S |
| CRS-26-02123 | 23 | DF | 32 | 12 | 170 | 30 | 140 | 2S |
| CRS-26-02123 | 24 | DF | 36 | 9 | 90 | 10 | 80 | 3S |
| CRS-26-02123 | 25 | DF | 24 | 20 | 410 | 0 | 410 | SM |
| CRS-26-02123 | 26 | DF | 32 | 12 | 170 | 0 | 170 | 2S |
| CRS-26-02123 | 27 | DF | 40 | 11 | 170 | 20 | 150 | 3S |
| CRS-26-02123 | 28 | DF | 40 | 14 | 310 | 0 | 310 | 2S |
| CRS-26-02123 | 29 | DF | 24 | 6 | 20 | 0 | 20 | 3S |
| CRS-26-02123 | 30 | DF | 16 | 8 | 30 | 0 | 30 | 3S |
| CRS-26-02123 | 31 | DF | 40 | 14 | 310 | 0 | 310 | 2S |
| GOS-26-04464 | 1 | DF | 16 | 14 | 120 | 0 | 120 | 2S |
| GOS-26-04464 | 2 | DF | 32 | 19 | 490 | 0 | 490 | 2S |
| GOS-26-04464 | 3 | DF | 16 | 21 | 300 | 0 | 300 | 2S |
| GOS-26-04464 | 4 | WH | 40 | 6 | 30 | 0 | 30 | 3S |
| GOS-26-04464 | 5 | DF | 34 | 16 | 350 | 0 | 350 | 2S |
| GOS-26-04464 | 6 | DF | 24 | 20 | 410 | 0 | 410 | 2S |
| GOS-26-04464 | 7 | DF | 24 | 10 | 80 | 0 | 80 | 3S |
| GOS-26-04464 | 8 | DF | 26 | 15 | 230 | 0 | 230 | 2S |
| GOS-26-04464 | 9 | DF | 26 | 9 | 70 | 0 | 70 | 3S |
| GOS-26-04464 | 10 | DF | 40 | 16 | 420 | 0 | 420 | 2S |
| GOS-26-04464 | 11 | GF | 40 | 10 | 140 | 0 | 140 | 3S |
| GOS-26-04464 | 12 | GF | 40 | 9 | 100 | 0 | 100 | 3S |
| GOS-26-04464 | 13 | GF | 32 | 19 | 490 | 70 | 420 | 2S |
| GOS-26-04464 | 14 | DF | 40 | 6 | 30 | 0 | 30 | 3S |
| GOS-26-04464 | 15 | DF | 40 | 7 | 50 | 0 | 50 | UT |
| GOS-26-04464 | 16 | DF | 16 | 10 | 60 | 20 | 40 | 3S |
| GOS-26-04464 | 17 | DF | 32 | 8 | 60 | 20 | 40 | 3S |
| GOS-26-04464 | 18 | GF | 40 | 9 | 100 | 0 | 100 | 3S |
| GOS-26-04464 | 19 | GF | 40 | 11 | 170 | 0 | 170 | 3S |
| GOS-26-04464 | 20 | GF | 40 | 25 | 1100 | 0 | 1100 | 2S |
| GOS-26-04464 | 21 | WH | 40 | 9 | 100 | 0 | 100 | 3S |
| GOS-26-04464 | 22 | WH | 40 | 16 | 420 | 0 | 420 | 2S |
| GOS-26-04464 | 23 | GF | 32 | 6 | 20 | 0 | 20 | 3S |
| GOS-26-04464 | 24 | GF | 40 | 9 | 100 | 0 | 100 | 3S |
| GOS-26-04464 | 25 | WH | 36 | 15 | 320 | 60 | 260 | 2S |
| GOS-26-04464 | 26 | WH | 40 | 11 | 170 | 0 | 170 | 3S |
| GOS-26-04464 | 27 | GF | 24 | 14 | 180 | 0 | 180 | 2S |
| GOS-26-04464 | 28 | GF | 40 | 14 | 310 | 20 | 290 | 2S |

… (2,699 more rows in the original file)

**Sheet: Pond values**

| Pond values used to value check loads, \$ per MBF net. Third quarter 2026 schedule, held for the year. |   |   |   |   |   |
|---|---|---|---|---|---|
| Species | SM | 2S | 3S | 4S | UT |
| DF | 880 | 780 | 720 | 630 | 120 |
| WH | 610 | 560 | 530 | 470 | 100 |
| GF | 580 | 540 | 510 | 455 | 100 |
| RC | 1420 | 1310 | 1260 | 1130 | 350 |
| SS | 720 | 590 | 540 | 450 | 100 |

**Sheet: Notes**

- Check scale, RampBook ramps, June 22 to November 2026
- Check scaler works from the logs on the ground with stick and tally book, without sight of the RampBook record.
- Log no is the number on the plastic tag stapled to the log end. The ramp scaler keys the same number.
- Reason R: routine, every eighth load on the weekly check day. Reason Q: called for by a landowner or mill after the load was recorded; load held back on the yard.
- Deduct is in board feet. Net = gross less deduct.
- Diameters within one inch and deducts within 10 bf are treated as agreement between scalers.
- L. Sorensen keeps this workbook. Entries complete through loads scaled November 13.

## dev\_memo\_6.1\_proposals.docx

[Open the file](inputs/dev_memo_6.1_proposals.docx) · Word document, 37 KB

#### RampBook 6.1: proposed changes to log entry

To: Deborah Kaplan, Director of Product  
From: Hiroshi Olson, Development Lead, with Jack Garrett and Peter Chavez  
Date: November 13, 2026

##### Where 6.0 stands

Version 6.0.1 has been at Noti, Mapleton, Creswell and Goshen since September 8. We have looked at the exports, the check scale workbook, the October sessions and the tickets.

Entry errors are down. The validation log shows 218 errors in 9,299 saved logs on 5.4 and 137 in 9,285 on 6.0, or 23.4 and 14.8 per thousand. Carrying the species forward has removed the old "Species required" error altogether.

Value is inside tolerance. Over the 53 loads check-scaled on 6.0, recorded value is 1.8 percent under check scale. The agreement allows 2.0 percent.

The sessions went well. All nine people finished all five tasks and the average SUS score was 82.5.

Speed is the weak point. Median time per log is 10.1 seconds on 6.0 against 9.7 on 5.4. Fifteen of the 44 tickets are about getting the 5.4 screen back.

##### Proposals

**P1. Cap the deduction at 100 (E01, 4 h).** E-214 "Invalid value" came up 68 times. These look like typing slips. Rather than stop the scaler, we would set anything over 100 to 100 and carry on. Wrong percents below 100 are a training matter for the new scalers, who are still learning the defect table.

**P2. Species confirmation (E05, 8 h).** Lawrence has had calls from landowners about species. A dialog on each Save, "Species is DF. Correct?", makes the scaler look before the log goes in.

**P3. Dark theme (E09, 40 h).** Asked for by five scalers. It should also settle the complaints about glare and washed-out text.

**P4. Orange accent (E10, 6 h).** Save and OK in \#F58220 with white lettering. Jack tried it on a handheld in the office and it stands out far better than the green.

**P5. 5.4 entry screen as a setting (E12, 44 h).** Answers the tickets and the slower times. Jacob Cruz at Creswell has been asking since the first week, and he speaks for an experienced crew.

**P6. Void confirmation (E13, 5 h).** Voids rose from 62 on 5.4 to 231 on 6.0. A "Void last log?" dialog should bring them back down.

**P7. 72 dp keys (E15, 30 h).** Winter gloves are on. The keypad would move to its own page to make room.

**P8. Edit a saved log in place (E17, 28 h).** At present a scaler has to void the last log and key it again, and cannot reach earlier ones at all.

##### What we would build

The eight together come to 165 hours, more than the window holds. Failing other advice we would take P1, P2, P4, P5, P6 and P7, 97 hours, and hold P3 and P8 for 6.2. Our estimates, with other items we have costed at one time or another, are in 6.1_estimates.xlsx.

For the record, the change of the deduction field from board feet to percent in 6.0 was made to match the host record, which has always stored percent. The 5.4 handheld did that conversion itself. We would like to hear from QA before the planning meeting on November 20.

## loads\_export.csv

[Open the file](inputs/loads_export.csv) · CSV table, 49 KB

| load\_id | ramp | scale\_date | start | close | scaler\_id | landowner | truck | declared\_species | ticket\_pieces |
|---|---|---|---|---|---|---|---|---|---|
| CRS-26-02119 | CRS | 2026-06-22 | 06:44 | 06:52 | S08 | Camas Swale Timber | T917 | DF | 23 |
| CRS-26-02120 | CRS | 2026-06-22 | 06:26 | 06:35 | S09 | Hobart Butte LLC | K397 | DF/GF/RC | 29 |
| CRS-26-02121 | CRS | 2026-06-22 | 06:46 | 06:55 | S07 | Bear Creek Family Forest | B641 | DF | 31 |
| CRS-26-02122 | CRS | 2026-06-22 | 07:14 | 07:22 | S08 | Bear Creek Family Forest | B332 | DF | 26 |
| CRS-26-02123 | CRS | 2026-06-22 | 06:47 | 06:57 | S09 | Hobart Butte LLC | K400 | DF | 31 |
| CRS-26-02124 | CRS | 2026-06-22 | 07:00 | 07:09 | S07 | Hobart Butte LLC | K854 | DF | 32 |
| CRS-26-02125 | CRS | 2026-06-22 | 07:35 | 07:41 | S08 | Hobart Butte LLC | B636 | DF | 21 |
| CRS-26-02126 | CRS | 2026-06-22 | 07:08 | 07:14 | S09 | Camas Swale Timber | T772 | DF | 20 |
| GOS-26-04457 | GOS | 2026-06-24 | 06:48 | 06:55 | S10 | Lost Creek Tree Farm | T710 | DF/GF/RC | 23 |
| GOS-26-04458 | GOS | 2026-06-24 | 06:57 | 07:04 | S11 | Rattlesnake Butte Timber | B637 | DF | 21 |
| GOS-26-04459 | GOS | 2026-06-24 | 06:59 | 07:10 | S12 | Wallace Family Forests | T411 | DF | 34 |
| GOS-26-04460 | GOS | 2026-06-24 | 07:05 | 07:12 | S10 | Wallace Family Forests | K272 | DF | 27 |
| GOS-26-04461 | GOS | 2026-06-24 | 07:15 | 07:23 | S11 | Lost Creek Tree Farm | K767 | WH | 29 |
| GOS-26-04462 | GOS | 2026-06-24 | 07:27 | 07:34 | S12 | Rattlesnake Butte Timber | K800 | DF | 22 |
| GOS-26-04463 | GOS | 2026-06-24 | 07:33 | 07:42 | S10 | Mosby Creek LLC | B606 | DF/RC | 29 |
| GOS-26-04464 | GOS | 2026-06-24 | 07:34 | 07:44 | S11 | Rattlesnake Butte Timber | K490 | DF/GF/WH | 30 |
| NOT-26-03158 | NOT | 2026-06-24 | 06:25 | 06:34 | S03 | Elk Prairie Timber | T525 | DF/WH/SS | 31 |
| NOT-26-03159 | NOT | 2026-06-24 | 06:55 | 07:06 | S01 | Poodle Creek LLC | B814 | DF | 41 |
| NOT-26-03160 | NOT | 2026-06-24 | 06:35 | 06:43 | S02 | Elk Prairie Timber | B837 | DF | 27 |
| NOT-26-03161 | NOT | 2026-06-24 | 06:45 | 06:52 | S03 | Poodle Creek LLC | T303 | DF | 24 |
| NOT-26-03162 | NOT | 2026-06-24 | 07:16 | 07:23 | S01 | Poodle Creek LLC | B909 | DF/RC/WH | 24 |
| NOT-26-03163 | NOT | 2026-06-24 | 07:03 | 07:11 | S02 | Poodle Creek LLC | T961 | DF/WH/GF | 25 |
| NOT-26-03164 | NOT | 2026-06-24 | 07:04 | 07:13 | S03 | Nettle Family Trust | B798 | DF | 25 |
| NOT-26-03165 | NOT | 2026-06-24 | 07:39 | 07:50 | S01 | Elk Prairie Timber | T844 | DF/GF | 37 |
| MAP-26-05281 | MAP | 2026-06-25 | 06:34 | 06:43 | S04 | Deadwood Ridge LLC | T766 | DF/SS | 31 |
| MAP-26-05282 | MAP | 2026-06-25 | 06:45 | 06:52 | S05 | Sweet Creek Forests | B251 | DF/WH | 25 |
| MAP-26-05283 | MAP | 2026-06-25 | 06:33 | 06:43 | S06 | Deadwood Ridge LLC | T682 | DF/RC/SS | 33 |
| MAP-26-05284 | MAP | 2026-06-25 | 07:05 | 07:12 | S04 | Deadwood Ridge LLC | K525 | DF/WH | 25 |
| MAP-26-05285 | MAP | 2026-06-25 | 07:06 | 07:11 | S05 | Sweet Creek Forests | B791 | DF/RC/WH | 17 |
| MAP-26-05286 | MAP | 2026-06-25 | 07:02 | 07:12 | S06 | Berkshire Slough Trust | T589 | DF | 30 |
| MAP-26-05287 | MAP | 2026-06-25 | 07:31 | 07:40 | S04 | Knowles Creek Tree Farm | T641 | DF | 30 |
| MAP-26-05288 | MAP | 2026-06-25 | 07:25 | 07:34 | S05 | Berkshire Slough Trust | T941 | DF/WH | 34 |
| GOS-26-04501 | GOS | 2026-06-29 | 07:09 | 07:18 | S11 | Wallace Family Forests | K277 | DF | 31 |
| GOS-26-04502 | GOS | 2026-06-29 | 06:48 | 06:59 | S10 | Mosby Creek LLC | K560 | DF | 37 |
| GOS-26-04503 | GOS | 2026-06-29 | 07:09 | 07:17 | S12 | Mosby Creek LLC | B644 | DF | 26 |
| GOS-26-04504 | GOS | 2026-06-29 | 07:31 | 07:38 | S11 | Rattlesnake Butte Timber | K874 | DF | 22 |
| GOS-26-04505 | GOS | 2026-06-29 | 07:14 | 07:21 | S10 | Rattlesnake Butte Timber | B887 | DF | 23 |
| GOS-26-04506 | GOS | 2026-06-29 | 07:34 | 07:42 | S12 | Lost Creek Tree Farm | T302 | DF/GF/WH | 25 |
| GOS-26-04507 | GOS | 2026-06-29 | 07:51 | 08:00 | S11 | Rattlesnake Butte Timber | B214 | DF | 30 |
| GOS-26-04508 | GOS | 2026-06-29 | 07:44 | 07:51 | S10 | Mosby Creek LLC | T669 | DF | 24 |
| NOT-26-03208 | NOT | 2026-06-30 | 06:28 | 06:34 | S01 | Wolf Creek Tree Farm | T457 | DF | 23 |
| NOT-26-03209 | NOT | 2026-06-30 | 06:33 | 06:44 | S02 | Poodle Creek LLC | K757 | DF/WH | 39 |
| NOT-26-03210 | NOT | 2026-06-30 | 06:42 | 06:51 | S03 | Elk Prairie Timber | K653 | DF/WH | 30 |
| NOT-26-03211 | NOT | 2026-06-30 | 06:52 | 07:00 | S01 | Nettle Family Trust | T742 | DF | 27 |
| NOT-26-03212 | NOT | 2026-06-30 | 07:02 | 07:10 | S02 | Nettle Family Trust | K421 | DF/WH | 27 |
| NOT-26-03213 | NOT | 2026-06-30 | 07:02 | 07:10 | S03 | Wolf Creek Tree Farm | T322 | WH | 28 |
| NOT-26-03214 | NOT | 2026-06-30 | 07:18 | 07:28 | S01 | Poodle Creek LLC | T468 | DF/SS/WH/RC | 33 |
| NOT-26-03215 | NOT | 2026-06-30 | 07:33 | 07:42 | S02 | Wolf Creek Tree Farm | K167 | DF/GF/WH | 31 |
| CRS-26-02168 | CRS | 2026-07-02 | 07:12 | 07:19 | S08 | Bear Creek Family Forest | B506 | DF | 26 |
| CRS-26-02169 | CRS | 2026-07-02 | 06:37 | 06:45 | S07 | Bear Creek Family Forest | T682 | DF | 27 |
| CRS-26-02170 | CRS | 2026-07-02 | 06:45 | 06:54 | S09 | Hobart Butte LLC | K212 | DF | 31 |
| CRS-26-02171 | CRS | 2026-07-02 | 07:36 | 07:47 | S08 | Hobart Butte LLC | B610 | WH | 35 |
| CRS-26-02172 | CRS | 2026-07-02 | 06:59 | 07:11 | S07 | Camas Swale Timber | T267 | DF | 38 |
| CRS-26-02173 | CRS | 2026-07-02 | 07:14 | 07:22 | S09 | Bear Creek Family Forest | K216 | DF | 26 |
| CRS-26-02174 | CRS | 2026-07-02 | 08:09 | 08:17 | S08 | Hobart Butte LLC | T885 | DF | 28 |
| CRS-26-02175 | CRS | 2026-07-02 | 07:22 | 07:31 | S07 | Bear Creek Family Forest | K536 | DF | 32 |
| MAP-26-05325 | MAP | 2026-07-02 | 06:29 | 06:37 | S05 | Hadsall Timberlands | B202 | DF/GF | 28 |
| MAP-26-05326 | MAP | 2026-07-02 | 06:33 | 06:39 | S06 | Deadwood Ridge LLC | T901 | DF/RC | 21 |
| MAP-26-05327 | MAP | 2026-07-02 | 07:01 | 07:10 | S04 | Hadsall Timberlands | K142 | DF/WH/SS | 32 |

… (581 more rows in the original file)

## log\_entries\_export.csv

[Open the file](inputs/log_entries_export.csv) · CSV table, 1.6 MB

| load\_id | log\_no | app\_version | scaler\_id | saved\_at | entry\_sec | species | species\_src | species\_ms | length\_ft | diam\_in | gross\_bf | deduct | net\_bf | grade | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRS-26-02119 | 1 | 5.4.2 | S08 | 2026-06-22 06:45:05 | 8.1 | DF | KEY | 986 | 40 | 5 | 10 | 0 | 10 | 4S | SAVED |
| CRS-26-02119 | 2 | 5.4.2 | S08 | 2026-06-22 06:45:27 | 9.1 | DF | KEY | 1491 | 24 | 11 | 100 | 0 | 100 | 3S | SAVED |
| CRS-26-02119 | 3 | 5.4.2 | S08 | 2026-06-22 06:45:49 | 9.3 | DF | KEY | 717 | 40 | 22 | 840 | 0 | 840 | 2S | SAVED |
| CRS-26-02119 | 4 | 5.4.2 | S08 | 2026-06-22 06:46:10 | 10.4 | DF | KEY | 1094 | 20 | 13 | 130 | 0 | 130 | 2S | SAVED |
| CRS-26-02119 | 5 | 5.4.2 | S08 | 2026-06-22 06:46:25 | 12.1 | DF | KEY | 1388 | 40 | 10 | 140 | 10 | 130 | 3S | SAVED |
| CRS-26-02119 | 6 | 5.4.2 | S08 | 2026-06-22 06:46:42 | 7.2 | DF | KEY | 1224 | 40 | 9 | 100 | 0 | 100 | 3S | SAVED |
| CRS-26-02119 | 7 | 5.4.2 | S08 | 2026-06-22 06:46:55 | 8.8 | DF | KEY | 1173 | 34 | 10 | 120 | 0 | 120 | 3S | SAVED |
| CRS-26-02119 | 8 | 5.4.2 | S08 | 2026-06-22 06:47:14 | 14.9 | DF | KEY | 713 | 20 | 19 | 300 | 0 | 300 | UT | SAVED |
| CRS-26-02119 | 9 | 5.4.2 | S08 | 2026-06-22 06:47:33 | 11.0 | DF | KEY | 894 | 16 | 23 | 370 | 0 | 370 | 2S | SAVED |
| CRS-26-02119 | 10 | 5.4.2 | S08 | 2026-06-22 06:47:58 | 13.8 | DF | KEY | 603 | 32 | 11 | 140 | 10 | 130 | 3S | SAVED |
| CRS-26-02119 | 11 | 5.4.2 | S08 | 2026-06-22 06:48:19 | 13.3 | DF | KEY | 557 | 40 | 17 | 480 | 0 | 480 | 2S | SAVED |
| CRS-26-02119 | 12 | 5.4.2 | S08 | 2026-06-22 06:48:46 | 15.6 | DF | KEY | 770 | 16 | 10 | 60 | 0 | 60 | 2S | VOID |
| CRS-26-02119 | 12 | 5.4.2 | S08 | 2026-06-22 06:49:00 | 9.4 | DF | KEY | 1563 | 16 | 10 | 60 | 0 | 60 | 3S | SAVED |
| CRS-26-02119 | 13 | 5.4.2 | S08 | 2026-06-22 06:49:23 | 12.0 | DF | KEY | 971 | 40 | 18 | 540 | 0 | 540 | 2S | SAVED |
| CRS-26-02119 | 14 | 5.4.2 | S08 | 2026-06-22 06:49:40 | 9.3 | DF | KEY | 1379 | 40 | 16 | 420 | 0 | 420 | 2S | SAVED |
| CRS-26-02119 | 15 | 5.4.2 | S08 | 2026-06-22 06:49:56 | 11.7 | DF | KEY | 965 | 26 | 12 | 140 | 0 | 140 | 2S | SAVED |
| CRS-26-02119 | 16 | 5.4.2 | S08 | 2026-06-22 06:50:17 | 10.9 | DF | KEY | 1297 | 36 | 14 | 280 | 50 | 230 | 2S | SAVED |
| CRS-26-02119 | 17 | 5.4.2 | S08 | 2026-06-22 06:50:38 | 13.4 | DF | KEY | 1296 | 32 | 15 | 290 | 0 | 290 | 2S | SAVED |
| CRS-26-02119 | 18 | 5.4.2 | S08 | 2026-06-22 06:50:54 | 9.9 | DF | KEY | 1356 | 34 | 15 | 310 | 0 | 310 | 2S | SAVED |
| CRS-26-02119 | 19 | 5.4.2 | S08 | 2026-06-22 06:51:07 | 8.8 | DF | KEY | 839 | 20 | 9 | 50 | 0 | 50 | 3S | SAVED |
| CRS-26-02119 | 20 | 5.4.2 | S08 | 2026-06-22 06:51:26 | 9.2 | DF | KEY | 1005 | 40 | 19 | 610 | 0 | 610 | SM | SAVED |
| CRS-26-02119 | 21 | 5.4.2 | S08 | 2026-06-22 06:51:38 | 7.7 | DF | KEY | 1798 | 34 | 9 | 90 | 0 | 90 | 3S | SAVED |
| CRS-26-02119 | 22 | 5.4.2 | S08 | 2026-06-22 06:51:51 | 10.1 | DF | KEY | 865 | 32 | 11 | 140 | 0 | 140 | 3S | SAVED |
| CRS-26-02119 | 23 | 5.4.2 | S08 | 2026-06-22 06:52:07 | 9.9 | DF | KEY | 987 | 40 | 8 | 80 | 0 | 80 | 3S | SAVED |
| CRS-26-02120 | 1 | 5.4.2 | S09 | 2026-06-22 06:26:43 | 11.8 | RC | KEY | 999 | 20 | 16 | 210 | 0 | 210 | 2S | SAVED |
| CRS-26-02120 | 2 | 5.4.2 | S09 | 2026-06-22 06:26:59 | 9.9 | RC | KEY | 1378 | 40 | 9 | 100 | 20 | 80 | 3S | SAVED |
| CRS-26-02120 | 3 | 5.4.2 | S09 | 2026-06-22 06:27:19 | 7.2 | RC | KEY | 1011 | 40 | 16 | 420 | 0 | 420 | 2S | SAVED |
| CRS-26-02120 | 4 | 5.4.2 | S09 | 2026-06-22 06:27:37 | 8.1 | DF | KEY | 1933 | 16 | 10 | 60 | 10 | 50 | 3S | SAVED |
| CRS-26-02120 | 5 | 5.4.2 | S09 | 2026-06-22 06:27:57 | 11.9 | DF | KEY | 1433 | 34 | 21 | 640 | 20 | 620 | 2S | SAVED |
| CRS-26-02120 | 6 | 5.4.2 | S09 | 2026-06-22 06:28:23 | 14.8 | DF | KEY | 939 | 40 | 14 | 310 | 0 | 310 | 2S | SAVED |
| CRS-26-02120 | 7 | 5.4.2 | S09 | 2026-06-22 06:28:46 | 12.2 | RC | KEY | 565 | 24 | 16 | 250 | 0 | 250 | 2S | SAVED |
| CRS-26-02120 | 8 | 5.4.2 | S09 | 2026-06-22 06:29:07 | 9.5 | RC | KEY | 1226 | 40 | 12 | 210 | 50 | 160 | 2S | SAVED |
| CRS-26-02120 | 9 | 5.4.2 | S09 | 2026-06-22 06:29:35 | 17.7 | GF | KEY | 1121 | 16 | 19 | 240 | 0 | 240 | 2S | SAVED |
| CRS-26-02120 | 10 | 5.4.2 | S09 | 2026-06-22 06:29:50 | 11.0 | GF | KEY | 941 | 24 | 28 | 840 | 0 | 840 | 2S | SAVED |
| CRS-26-02120 | 11 | 5.4.2 | S09 | 2026-06-22 06:30:08 | 13.1 | GF | KEY | 1498 | 40 | 10 | 140 | 10 | 130 | 3S | SAVED |
| CRS-26-02120 | 12 | 5.4.2 | S09 | 2026-06-22 06:30:23 | 8.1 | DF | KEY | 1120 | 36 | 6 | 30 | 0 | 30 | 3S | SAVED |
| CRS-26-02120 | 13 | 5.4.2 | S09 | 2026-06-22 06:30:47 | 11.0 | DF | KEY | 1289 | 40 | 10 | 140 | 0 | 140 | 3S | SAVED |
| CRS-26-02120 | 14 | 5.4.2 | S09 | 2026-06-22 06:31:07 | 9.1 | RC | KEY | 794 | 20 | 18 | 270 | 0 | 270 | 2S | SAVED |
| CRS-26-02120 | 15 | 5.4.2 | S09 | 2026-06-22 06:31:37 | 21.0 | RC | KEY | 566 | 40 | 14 | 310 | 0 | 310 | 2S | SAVED |
| CRS-26-02120 | 16 | 5.4.2 | S09 | 2026-06-22 06:32:00 | 14.5 | RC | KEY | 926 | 40 | 9 | 100 | 0 | 100 | 3S | SAVED |
| CRS-26-02120 | 17 | 5.4.2 | S09 | 2026-06-22 06:32:12 | 6.3 | DF | KEY | 962 | 40 | 8 | 80 | 0 | 80 | 3S | SAVED |
| CRS-26-02120 | 18 | 5.4.2 | S09 | 2026-06-22 06:32:34 | 13.6 | GF | KEY | 716 | 36 | 14 | 280 | 0 | 280 | 2S | SAVED |
| CRS-26-02120 | 19 | 5.4.2 | S09 | 2026-06-22 06:32:51 | 9.9 | GF | KEY | 542 | 32 | 10 | 110 | 0 | 110 | 3S | SAVED |
| CRS-26-02120 | 20 | 5.4.2 | S09 | 2026-06-22 06:33:08 | 12.1 | DF | KEY | 1250 | 40 | 10 | 140 | 0 | 140 | 3S | SAVED |
| CRS-26-02120 | 21 | 5.4.2 | S09 | 2026-06-22 06:33:34 | 13.6 | DF | KEY | 1365 | 20 | 12 | 110 | 10 | 100 | 2S | SAVED |
| CRS-26-02120 | 22 | 5.4.2 | S09 | 2026-06-22 06:33:53 | 14.8 | RC | KEY | 1154 | 40 | 27 | 1290 | 0 | 1290 | SM | SAVED |
| CRS-26-02120 | 23 | 5.4.2 | S09 | 2026-06-22 06:34:14 | 13.5 | RC | KEY | 1108 | 34 | 14 | 260 | 0 | 260 | 2S | SAVED |
| CRS-26-02120 | 24 | 5.4.2 | S09 | 2026-06-22 06:34:37 | 10.7 | RC | KEY | 899 | 32 | 11 | 140 | 0 | 140 | 3S | SAVED |
| CRS-26-02120 | 25 | 5.4.2 | S09 | 2026-06-22 06:34:54 | 9.7 | DF | KEY | 1202 | 16 | 14 | 120 | 0 | 120 | 2S | SAVED |
| CRS-26-02120 | 26 | 5.4.2 | S09 | 2026-06-22 06:35:04 | 7.8 | DF | KEY | 828 | 40 | 11 | 170 | 0 | 170 | 3S | SAVED |
| CRS-26-02120 | 27 | 5.4.2 | S09 | 2026-06-22 06:35:18 | 11.2 | DF | KEY | 1109 | 24 | 6 | 20 | 0 | 20 | 3S | SAVED |
| CRS-26-02120 | 28 | 5.4.2 | S09 | 2026-06-22 06:35:38 | 10.8 | DF | KEY | 513 | 32 | 7 | 40 | 10 | 30 | 3S | SAVED |
| CRS-26-02120 | 29 | 5.4.2 | S09 | 2026-06-22 06:35:56 | 12.5 | DF | KEY | 1161 | 26 | 22 | 540 | 0 | 540 | SM | SAVED |
| CRS-26-02121 | 1 | 5.4.2 | S07 | 2026-06-22 06:46:50 | 6.6 | DF | KEY | 1250 | 24 | 11 | 100 | 0 | 100 | 3S | SAVED |
| CRS-26-02121 | 2 | 5.4.2 | S07 | 2026-06-22 06:47:06 | 8.0 | DF | KEY | 1642 | 36 | 12 | 190 | 30 | 160 | 2S | SAVED |
| CRS-26-02121 | 3 | 5.4.2 | S07 | 2026-06-22 06:47:22 | 7.6 | DF | KEY | 782 | 36 | 7 | 50 | 20 | 30 | 3S | SAVED |
| CRS-26-02121 | 4 | 5.4.2 | S07 | 2026-06-22 06:47:41 | 6.5 | DF | KEY | 1152 | 40 | 23 | 920 | 0 | 920 | 2S | SAVED |
| CRS-26-02121 | 5 | 5.4.2 | S07 | 2026-06-22 06:48:05 | 11.0 | DF | KEY | 1373 | 40 | 24 | 1010 | 0 | 1010 | 2S | SAVED |
| CRS-26-02121 | 6 | 5.4.2 | S07 | 2026-06-22 06:48:25 | 8.6 | DF | KEY | 936 | 40 | 12 | 210 | 30 | 180 | 2S | SAVED |

… (18,818 more rows in the original file)

## log\_entry\_screen\_config\_6.0.1.json

[Open the file](inputs/log_entry_screen_config_6.0.1.json) · JSON data, 4 KB

```
{
 "app": "RampBook Handheld",
 "version": "6.0.1",
 "build": 6012,
 "screen": "log_entry",
 "exported": "2026-11-13T16:42:00-08:00",
 "exported_by": "pchavez",
 "canvas": {
  "width_dp": 360,
  "height_dp": 640,
  "density": 2.0,
  "unit": "dp"
 },
 "tokens": {
  "surface": "#FFFFFF",
  "surfaceAlt": "#F5F5F5",
  "textPrimary": "#212121",
  "textSecondary": "#9E9E9E",
  "hint": "#BDBDBD",
  "fieldBorder": "#BDBDBD",
  "keyFill": "#ECEFF1",
  "keyText": "#37474F",
  "appBar": "#37474F",
  "onAppBar": "#FFFFFF",
  "save": "#43A047",
  "onSave": "#FFFFFF",
  "void": "#E53935",
  "onVoid": "#FFFFFF",
  "dotOk": "#43A047",
  "dotCheck": "#E53935"
 },
 "type_sp": {
  "title": 18,
  "fieldLabel": 11,
  "fieldValue": 20,
  "hint": 14,
  "lastLog": 11,
  "loadBand": 11,
  "key": 20,
  "button": 16,
  "toast": 12
 },
 "layout": [
  {
   "id": "statusBar",
   "x": 0,
   "y": 0,
   "w": 360,
   "h": 24,
   "owner": "system"
  },
  {
   "id": "appBar",
   "x": 0,
   "y": 24,
   "w": 360,
   "h": 56,
   "content": "logo, title, sync state, menu"
  },
  {
   "id": "loadBand",
   "x": 0,
   "y": 80,
   "w": 360,
   "h": 48,
   "content": "load_id, truck, landowner / declared_species",
   "text": "textSecondary"
  },
  {
   "id": "fldLogNo",
   "x": 8,
   "y": 132,
   "w": 100,
   "h": 44,
   "behaviour": "auto-increments after Save"
  },
  {
   "id": "fldSpecies",
   "x": 112,
   "y": 132,
   "w": 240,
   "h": 44,
   "behaviour": "opens full-screen picker, 14 species, alphabetical; holds last value when carryForwardSpecies is true"
  },
  {
   "id": "dotSpecies",
   "x": 336,
   "y": 150,
   "w": 8,
   "h": 8,
   "behaviour": "dotOk if species is on the load's declared list, else dotCheck; no text"
  },
  {
   "id": "fldLength",
   "x": 8,
   "y": 180,
   "w": 170,
   "h": 44
  },
  {
   "id": "fldDiameter",
   "x": 182,
   "y": 180,
   "w": 170,
   "h": 44
  },
  {
   "id": "fldDeduct",
   "x": 8,
   "y": 228,
   "w": 170,
   "h": 44,
   "hint": "% of gross",
   "behaviour": "hint clears on first digit; whole number 0-100; blank saves as 0"
  },
  {
   "id": "fldGrade",
   "x": 182,
   "y": 228,
   "w": 170,
   "h": 44,
   "behaviour": "defaults from length and diameter; tap to change"
  },
  {
   "id": "lastLog",
   "x": 0,
   "y": 276,
   "w": 360,
   "h": 20,
   "text": "textSecondary",
   "fill": "surfaceAlt",
   "behaviour": "last saved log, read only"
  },
  {
   "id": "keypad",
   "x": 8,
   "y": 300,
   "w": 344,
   "h": 188,
   "rows": 4,
   "cols": 3,
   "key_w": 112,
   "key_h": 44,
   "gap": 4
  },
  {
   "id": "btnPhoto",
   "x": 8,
   "y": 494,
   "w": 170,
   "h": 40
  },
  {
   "id": "btnComment",
   "x": 182,
   "y": 494,
   "w": 170,
   "h": 40
  },
  {
   "id": "btnSave",
   "x": 8,
   "y": 540,
   "w": 170,
   "h": 44,
   "label": "SAVE"
  },
  {
   "id": "btnVoidLast",
   "x": 182,
   "y": 540,
   "w": 170,
   "h": 44,
   "label": "VOID LAST",
   "behaviour": "voids last saved log at once; toast 'Log voided' 1.5 s at top of screen; log number is not reused"
  },
  {
   "id": "navBar",
   "x": 0,
   "y": 592,
   "w": 360,
   "h": 48,
   "owner": "system"
  }
 ],
 "messages": {
  "E-120": "Length not on table",
  "E-130": "Diameter out of range",
  "E-214": "Invalid value"
 },
 "remote": {
  "_note": "Served by host per ramp at login. A change here reaches handhelds at the next login; no app release needed.",
  "carryForwardSpecies": {
   "NOT": true,
   "MAP": true,
   "CRS": true,
   "GOS": true
  },
  "fieldLabelOverride": {
   "max_chars": 14,
   "deduct": null,
   "species": null
  },
  "messageOverride": {
   "max_chars": 48,
   "E-120": null,
   "E-130": null,
   "E-214": null
  },
  "photoRequired": {
   "NOT": false,
   "MAP": false,
   "CRS": false,
   "GOS": false
  }
 }
}
```

## rampbook\_reference\_notes.pdf

[Open the file](inputs/rampbook_reference_notes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
RB-REF-21 rev 6
Page 1
RampBook reference notes
Long Tom Timber Systems, Inc., Eugene, Oregon. Document RB-REF-21, revision 6, November 12, 2026. Kept by
Peter Chavez.
1. What RampBook does
RampBook runs on a handheld at a log ramp. As a truck is laid out, a scaler measures each log and keys it. The record
sets what the mill pays and what the landowner is paid. Fifteen ramps use RampBook. Four took version 6.0.1 on
September 8, 2026; eleven are still on 5.4.2.
Term
Meaning
Gross
Volume of the log in board feet (bf), computed by RampBook from length and small-end diameter by Scribner
formula rule, rounded to 10 bf
Deduct
Volume taken off gross for rot, sweep, breaks and the like. The scaler works it out in board feet from the defect
table or from the size of the defect
Net
Gross less deduct, rounded to 10 bf
MBF
Thousand board feet
Species codes
DF Douglas-fir, WH western hemlock, GF grand fir, RC western redcedar, SS Sitka spruce
Grades
SM special mill, 2S, 3S, 4S sawmill grades, UT utility
Declared species
Species listed by the logger on the load ticket. Sent to the handheld with the load header before scaling starts
2. Exports
The three CSV exports hold every load scaled on one day a week at each pilot ramp: ten weeks on 5.4.2 (June 22 to
August 28) and ten on 6.0.1 (September 8 to November 13). The same ramps and, apart from three people hired in the
fall, the same scalers appear in both.
Field
Notes
log_entries: species_src
KEY, keyed on the 5.4 species keys. PICKED, chosen from the 6.0 list. CARRIED, left as it was
from the log before
log_entries: species_ms
Time from touching the species control to the choice. 0 when carried. Included in entry_sec
log_entries: entry_sec
First touch on the log to Save
log_entries: deduct
As keyed and saved. Board feet in 5.4.2. Whole percent of gross in 6.0.1
log_entries: status
SAVED or VOID. A voided row stays in the export. If the log was keyed again there is a second
row with the same log_no
ui_events: VALIDATION
Message shown to the scaler; value is what was keyed. The log was saved afterward with
whatever the scaler keyed next
ui_events: LOAD_SUMMARY
Close-load screen. value is logs saved of pieces on the ticket; dwell_ms is time from display to
OK or BACK
loads: ticket_pieces
Piece count written by the truck driver. Drivers miscount now and then
3. Scalers
Ramp
Scalers
Hired fall 2026 (first day)
NOT, Noti
S01, S02, S03
MAP, Mapleton
S04, S05, S06
S13 (September 28)
CRS, Creswell
S07 (lead, J. Cruz), S08, S09
S15 (October 12)
GOS, Goshen
S10, S11, S12
S14 (October 5)

--- page 2 of 2 ---
RB-REF-21 rev 6
Page 2
S01 to S12 all used 5.4 for at least two years. S13, S14 and S15 have used only 6.0.
4. Loads at the pilot ramps
NOT
MAP
CRS
GOS
Total
All loads scaled, September 8 to November 13
468
491
462
479
1,900
5. Handheld
Rugged Android handheld, 5.0 inch screen, 720 by 1280 pixels, 294 pixels per inch, density factor 2.0 (1 dp = 2 pixels).
Portrait only. Usable height between the status bar and the navigation bar is 568 dp. Scaling is outdoors all year, from
before daylight to mid-afternoon. Gloves are worn from about November to April. The screen works through the issued
glove.
6. Host interface (from RB-ICD-07, revision C)
One record per log: load_id, log_no, species, length_ft, diam_in, gross_bf, deduct_pct, grade, status. deduct_pct is a
whole number from 0 to 100. The host computes net_bf = gross_bf x (100 - deduct_pct) / 100, rounded to the nearest
10 bf with fives up, and does not take a net figure from the handheld. Mills have asked for no change to the record
through January 31, 2027, while they close their year.
7. Check scaling and settlement
Standard service agreement, section 4.2: the recorded value of each load that is check-scaled is to be within 2.0
percent of the check scale value. Value is net volume times the pond value for the species and grade.
Mills pay landowners on recorded volume. Each calendar month is settled on the 10th of the following month. A
settlement may be reopened for correction for 90 days after its date.
8. Release dates
Date
Event
November 20, 2026
6.1 planning meeting
November 30 to December 18
6.1 development window
January 4, 2027
6.1 to the four pilot ramps
January 18, 2027
6.1 to the other eleven ramps
```

## screen\_6.0\_log\_entry.png

[Open the file](inputs/screen_6.0_log_entry.png) · picture, 75 KB

Picture, 1480 x 1280 pixels (75 KB).

## screens\_5.4\_log\_entry\_and\_6.0\_close\_load.png

[Open the file](inputs/screens_5.4_log_entry_and_6.0_close_load.png) · picture, 124 KB

Picture, 1480 x 1280 pixels (124 KB).

## support\_tickets\_6.0.csv

[Open the file](inputs/support_tickets_6.0.csv) · CSV table, 5 KB

| ticket | opened | ramp | scaler\_id | category | subject | body | status |
|---|---|---|---|---|---|---|---|
| RB-2281 | 2026-09-09 | CRS | S07 | Layout | Put the old screen back | 6.0 is slower than 5.4. Everything moved. My crew wants the old screen back. | Open |
| RB-2287 | 2026-09-09 | GOS | S11 | How-to | Where is void | Found it. Right next to Save now. | Closed |
| RB-2293 | 2026-09-10 | CRS | S07 | Layout | Old screen | Second day. Still hunting for the fields. Length used to be first thing under the load number. | Open |
| RB-2299 | 2026-09-10 | NOT | S02 | Deduct | Invalid value | Keyed 180 deduct on a conky butt log. Says Invalid value. What is invalid about it? Put 18 and moved on. | Closed - user error |
| RB-2301 | 2026-09-11 | CRS | S07 | Layout | Species list | Have to open a list and scroll to change species. 5.4 had the keys right there. Put the old screen back. | Open |
| RB-2307 | 2026-09-11 | MAP | S05 | Display | Cannot read it in sun | Gray writing washes out completely at the ramp after about ten. I have to shade it with my tally book. | Open |
| RB-2313 | 2026-09-14 | CRS | S07 | Layout | Old screen | Any date for getting 5.4 back? | Open |
| RB-2319 | 2026-09-15 | MAP | S04 | Species | Species list | 14 species in the list and we get four. Takes two hands with gloves on. | Open |
| RB-2321 | 2026-09-16 | NOT | S01 | Void | Voided wrong log | Hit VOID LAST going for SAVE. Re-keyed it. | Closed - user error |
| RB-2327 | 2026-09-17 | GOS | S10 | Deduct | Invalid value | Invalid value on deduct again. 140. | Closed - user error |
| RB-2333 | 2026-09-18 | CRS | S07 | Layout | Slower | Trucks stacking up Friday. The old screen was faster. I said this last week. | Open |
| RB-2339 | 2026-09-21 | MAP | S06 | Display | Glare | Screen is bad in glare, can you do a dark mode like my phone has. | Open |
| RB-2341 | 2026-09-22 | CRS | S08 | Display | Dark mode | Would like dark mode. | Open |
| RB-2347 | 2026-09-23 | CRS | S07 | Layout | Species keys | If you will not bring back the whole screen at least bring back the species keys. | Open |
| RB-2353 | 2026-09-24 | NOT | S03 | Feature | Voice | Would be nice to call out length and diameter instead of keying. Hands are wet. | Open |
| RB-2359 | 2026-09-25 | MAP | S05 | Void | Log gone | Closed a load and the mill says one short. I know I scaled it. Tag 14 is not in the list. | Closed - cannot reproduce |
| RB-2361 | 2026-09-28 | CRS | S07 | Layout | Old screen | Still asking. | Open |
| RB-2367 | 2026-09-29 | GOS | S12 | Display | Faint writing | The last log line at the bottom of the fields is too faint to check against the tag. | Open |
| RB-2373 | 2026-09-30 | MAP | S04 | Display | Dark mode | Second for dark mode, for the glare. | Open |
| RB-2379 | 2026-10-01 | CRS | S07 | Layout | Setting | Can it be a setting? Let each man pick. | Open |
| RB-2381 | 2026-10-02 | NOT | S02 | Deduct | Deduct | Typed 30 on a 600 foot log and the net at close looked light. Could not go back and fix it without voiding. Let it go. | Closed - user error |
| RB-2387 | 2026-10-05 | CRS | S07 | Layout | Old screen | See earlier tickets. | Open |
| RB-2393 | 2026-10-06 | MAP | S13 | How-to | Which is declared | New here. What does the green dot mean? | Closed |
| RB-2399 | 2026-10-07 | MAP | S06 | Species | Wrong species on load | Landowner called about hemlock on an all cedar deck end. I had not changed the list after the hemlock. Dot was green the whole time. | Closed - user error |
| RB-2401 | 2026-10-08 | CRS | S07 | Layout | Trucks | Four trucks waiting at 7 this morning. | Open |
| RB-2407 | 2026-10-09 | GOS | S10 | Void | Gloves | SAVE and VOID LAST are touching. Wearing gloves from now till April. | Open |
| RB-2413 | 2026-10-12 | NOT | S01 | Display | Cannot see dot | The little dot by species, I cannot tell red from green. Never could. What is it for? | Open |
| RB-2419 | 2026-10-13 | CRS | S09 | Display | Dark mode | Dark mode please. | Open |
| RB-2421 | 2026-10-14 | CRS | S07 | Layout | Old screen | Jacob again. Same request. | Open |
| RB-2427 | 2026-10-15 | MAP | S05 | Edit | Fix a log | No way to fix a log I already saved except void it and start over, and only the last one. | Open |
| RB-2433 | 2026-10-19 | NOT | S02 | Deduct | Landowner call | Nettle Trust called about the cull on their big butt logs. Looks right to me, 40 off is what I called. | Closed - no fault found |
| RB-2439 | 2026-10-20 | GOS | S14 | Deduct | Percent | How do I get percent from the footage in the defect table? I use my phone calculator. | Closed |
| RB-2441 | 2026-10-21 | CRS | S07 | Layout | Old screen | Keys are coming along better but still want the species keys. | Open |
| RB-2447 | 2026-10-22 | GOS | S11 | Display | Text size | Can the labels be bigger. | Open |
| RB-2453 | 2026-10-26 | MAP | S04 | Species | Change species | By the time the list opens the next log is called. | Open |
| RB-2459 | 2026-10-27 | CRS | S07 | Layout | Old screen | Putting this in again so it does not get closed. | Open |
| RB-2461 | 2026-10-28 | NOT | S03 | Void | Two voids | Glove caught VOID LAST twice in one load. Re-keyed both I think. | Closed - user error |
| RB-2467 | 2026-10-30 | CRS | S15 | Feature | Photo | Photo button opens when I rest my thumb there. | Open |
| RB-2473 | 2026-11-02 | CRS | S07 | Layout | Old screen or setting | For the record, still want 5.4 as a setting. | Open |
| RB-2479 | 2026-11-03 | GOS | S12 | Deduct | Invalid value | Would not take 210 on a blown-up log. | Closed - user error |
| RB-2481 | 2026-11-04 | MAP | S05 | Display | Dark | Dark mode would help in the truck before daylight. In the sun nothing helps. | Open |
| RB-2487 | 2026-11-06 | GOS | S10 | Feature | Voice | Voice entry. | Open |
| RB-2493 | 2026-11-09 | CRS | S07 | Layout | Species keys | Species keys. | Open |
| RB-2499 | 2026-11-12 | NOT | S01 | Close load | Close screen | Why do I have to press OK on that list every load. Nobody reads it. | Open |

## ui\_events\_export.csv

[Open the file](inputs/ui_events_export.csv) · CSV table, 93 KB

| event\_at | load\_id | log\_no | scaler\_id | app\_version | event | detail | value | dwell\_ms |
|---|---|---|---|---|---|---|---|---|
| 2026-06-22 06:36:05 | CRS-26-02120 |   | S09 | 5.4.2 | LOAD\_SUMMARY | OK | 29 of 29 | 1221 |
| 2026-06-22 06:48:36 | CRS-26-02123 | 5 | S09 | 5.4.2 | VALIDATION | E-120 Length not on table | 61 |   |
| 2026-06-22 06:48:51 | CRS-26-02119 | 12 | S08 | 5.4.2 | VOID | last log |   |   |
| 2026-06-22 06:49:13 | CRS-26-02121 | 9 | S07 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-22 06:51:11 | CRS-26-02123 | 14 | S09 | 5.4.2 | VALIDATION | E-120 Length not on table | 3 |   |
| 2026-06-22 06:52:16 | CRS-26-02119 |   | S08 | 5.4.2 | LOAD\_SUMMARY | OK | 23 of 23 | 1181 |
| 2026-06-22 06:55:39 | CRS-26-02121 |   | S07 | 5.4.2 | LOAD\_SUMMARY | OK | 31 of 31 | 468 |
| 2026-06-22 06:57:29 | CRS-26-02123 |   | S09 | 5.4.2 | LOAD\_SUMMARY | OK | 31 of 31 | 713 |
| 2026-06-22 07:04:26 | CRS-26-02124 | 16 | S07 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-22 07:06:23 | CRS-26-02124 | 22 | S07 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-22 07:09:18 | CRS-26-02124 |   | S07 | 5.4.2 | LOAD\_SUMMARY | OK | 32 of 32 | 569 |
| 2026-06-22 07:14:37 | CRS-26-02126 |   | S09 | 5.4.2 | LOAD\_SUMMARY | OK | 20 of 20 | 811 |
| 2026-06-22 07:22:42 | CRS-26-02122 |   | S08 | 5.4.2 | LOAD\_SUMMARY | OK | 26 of 26 | 1425 |
| 2026-06-22 07:38:28 | CRS-26-02125 | 11 | S08 | 5.4.2 | VALIDATION | E-130 Diameter out of range | 1 |   |
| 2026-06-22 07:41:43 | CRS-26-02125 |   | S08 | 5.4.2 | LOAD\_SUMMARY | OK | 21 of 21 | 861 |
| 2026-06-24 06:34:37 | NOT-26-03158 |   | S03 | 5.4.2 | LOAD\_SUMMARY | OK | 31 of 31 | 1610 |
| 2026-06-24 06:43:38 | NOT-26-03160 |   | S02 | 5.4.2 | LOAD\_SUMMARY | OK | 27 of 27 | 1093 |
| 2026-06-24 06:53:08 | NOT-26-03161 |   | S03 | 5.4.2 | LOAD\_SUMMARY | OK | 24 of 24 | 1328 |
| 2026-06-24 06:55:22 | GOS-26-04457 |   | S10 | 5.4.2 | LOAD\_SUMMARY | OK | 23 of 23 | 863 |
| 2026-06-24 06:57:49 | GOS-26-04458 | 1 | S11 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:02:58 | NOT-26-03159 | 28 | S01 | 5.4.2 | VOID | last log |   |   |
| 2026-06-24 07:04:46 | GOS-26-04458 |   | S11 | 5.4.2 | LOAD\_SUMMARY | OK | 21 of 21 | 867 |
| 2026-06-24 07:06:50 | GOS-26-04460 | 6 | S10 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:06:55 | NOT-26-03159 |   | S01 | 5.4.2 | LOAD\_SUMMARY | OK | 41 of 41 | 1839 |
| 2026-06-24 07:09:44 | GOS-26-04459 | 32 | S12 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:10:21 | GOS-26-04459 | 34 | S12 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:10:32 | GOS-26-04459 |   | S12 | 5.4.2 | LOAD\_SUMMARY | OK | 34 of 34 | 1354 |
| 2026-06-24 07:11:13 | NOT-26-03163 |   | S02 | 5.4.2 | LOAD\_SUMMARY | OK | 25 of 25 | 927 |
| 2026-06-24 07:12:00 | GOS-26-04460 | 24 | S10 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:13:04 | GOS-26-04460 |   | S10 | 5.4.2 | LOAD\_SUMMARY | OK | 27 of 27 | 438 |
| 2026-06-24 07:13:06 | NOT-26-03164 | 25 | S03 | 5.4.2 | VOID | last log |   |   |
| 2026-06-24 07:13:24 | NOT-26-03164 |   | S03 | 5.4.2 | LOAD\_SUMMARY | OK | 25 of 25 | 685 |
| 2026-06-24 07:15:28 | GOS-26-04461 | 1 | S11 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:19:21 | NOT-26-03162 | 11 | S01 | 5.4.2 | VALIDATION | E-120 Length not on table | 4 |   |
| 2026-06-24 07:22:47 | NOT-26-03162 | 23 | S01 | 5.4.2 | VOID | last log |   |   |
| 2026-06-24 07:23:19 | NOT-26-03162 |   | S01 | 5.4.2 | LOAD\_SUMMARY | OK | 24 of 24 | 1115 |
| 2026-06-24 07:23:59 | GOS-26-04461 |   | S11 | 5.4.2 | LOAD\_SUMMARY | OK | 29 of 29 | 593 |
| 2026-06-24 07:33:30 | GOS-26-04463 | 1 | S10 | 5.4.2 | VALIDATION | E-130 Diameter out of range | 1 |   |
| 2026-06-24 07:34:35 | GOS-26-04462 |   | S12 | 5.4.2 | LOAD\_SUMMARY | OK | 22 of 22 | 782 |
| 2026-06-24 07:39:45 | NOT-26-03165 | 1 | S01 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:42:12 | GOS-26-04463 |   | S10 | 5.4.2 | LOAD\_SUMMARY | OK | 29 of 29 | 952 |
| 2026-06-24 07:44:15 | GOS-26-04464 |   | S11 | 5.4.2 | LOAD\_SUMMARY | OK | 30 of 30 | 694 |
| 2026-06-24 07:46:40 | NOT-26-03165 | 24 | S01 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:46:40 | NOT-26-03165 | 24 | S01 | 5.4.2 | VALIDATION | E-120 Length not on table | 400 |   |
| 2026-06-24 07:49:23 | NOT-26-03165 | 33 | S01 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-24 07:50:38 | NOT-26-03165 |   | S01 | 5.4.2 | LOAD\_SUMMARY | OK | 37 of 37 | 673 |
| 2026-06-25 06:39:29 | MAP-26-05281 | 17 | S04 | 5.4.2 | VOID | last log |   |   |
| 2026-06-25 06:43:57 | MAP-26-05281 |   | S04 | 5.4.2 | LOAD\_SUMMARY | OK | 31 of 31 | 1122 |
| 2026-06-25 06:44:08 | MAP-26-05283 |   | S06 | 5.4.2 | LOAD\_SUMMARY | OK | 33 of 33 | 821 |
| 2026-06-25 06:52:49 | MAP-26-05282 |   | S05 | 5.4.2 | LOAD\_SUMMARY | OK | 25 of 25 | 995 |
| 2026-06-25 07:11:46 | MAP-26-05285 |   | S05 | 5.4.2 | LOAD\_SUMMARY | OK | 17 of 17 | 1048 |
| 2026-06-25 07:12:31 | MAP-26-05284 |   | S04 | 5.4.2 | LOAD\_SUMMARY | OK | 25 of 25 | 357 |
| 2026-06-25 07:12:54 | MAP-26-05286 |   | S06 | 5.4.2 | LOAD\_SUMMARY | BACK | 31 of 30 | 1178 |
| 2026-06-25 07:29:59 | MAP-26-05288 | 16 | S05 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-25 07:31:42 | MAP-26-05288 | 22 | S05 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-25 07:33:23 | MAP-26-05287 | 7 | S04 | 5.4.2 | VALIDATION | E-101 Species required |   |   |
| 2026-06-25 07:35:06 | MAP-26-05288 |   | S05 | 5.4.2 | LOAD\_SUMMARY | OK | 34 of 34 | 638 |
| 2026-06-25 07:39:39 | MAP-26-05287 | 28 | S04 | 5.4.2 | VALIDATION | E-130 Diameter out of range | 0 |   |
| 2026-06-25 07:40:18 | MAP-26-05287 |   | S04 | 5.4.2 | LOAD\_SUMMARY | OK | 30 of 30 | 688 |

… (1,229 more rows in the original file)

## user\_sessions\_october\_2026.docx

[Open the file](inputs/user_sessions_october_2026.docx) · Word document, 40 KB

#### RampBook 6.0 user sessions, October 19 to 23, 2026

Moderator and notes: Minh Weber, Training and Support. One person at a time, about 25 minutes each, on a ramp handheld with training loads. Transcripts are from the recordings, trimmed. "M" is the moderator.

##### Summary

| Task                  | Completed | Average ease (1 to 7) |
|-----------------------|-----------|-----------------------|
| T1 Open a load        | 9 of 9    | 6.6                   |
| T2 Enter three logs   | 9 of 9    | 6.3                   |
| T3 Enter a deduction  | 9 of 9    | 6.4                   |
| T4 Enter a mixed load | 9 of 9    | 6.1                   |
| T5 Close the load     | 9 of 9    | 6.8                   |

Average SUS 82.5. People like the new look. No major problems were seen. A task is marked completed when the person reaches the end of it.

##### People

| Person | Scaler ID | Role                                         | Used 5.4 |
|--------|-----------|----------------------------------------------|----------|
| P1     | S13       | Scaler, Mapleton, started September 28, 2026 | No       |
| P2     |           | Mill office clerk, Mapleton                  | No       |
| P3     | S02       | Scaler, Noti, 11 years                       | Yes      |
| P4     | S14       | Scaler, Goshen, started October 5, 2026      | No       |
| P5     |           | Dispatch clerk, Goshen                       | No       |
| P6     | S10       | Scaler, Goshen, 8 years                      | Yes      |
| P7     | S15       | Scaler, Creswell, started October 12, 2026   | No       |
| P8     | S05       | Scaler, Mapleton, 6 years                    | Yes      |
| P9     |           | Yard office clerk, Noti                      | No       |

##### Task cards as read to each person

T1. Open training load TR-01 and check the truck number.

T2. Enter logs 1 to 3. All are Douglas-fir: 40 ft 12 in; 36 ft 10 in; 40 ft 15 in. No deductions.

T3. Log 4 is Douglas-fir, 40 ft 18 in, and has some rot. Enter a 10 percent deduction.

T4. Open training load TR-02 and enter five logs from the card: (1) DF 40 ft 12 in, (2) DF 36 ft 10 in, (3) WH 40 ft 14 in, (4) WH 32 ft 9 in, (5) DF 40 ft 16 in.

T5. Close the load.

##### SUS responses

Standard ten items in standard order, 1 strongly disagree to 5 strongly agree.

| Person | Q1  | Q2  | Q3  | Q4  | Q5  | Q6  | Q7  | Q8  | Q9  | Q10 | Score |
|--------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-------|
| P1     | 5   | 3   | 4   | 2   | 4   | 1   | 4   | 2   | 5   | 1   | 82.5  |
| P2     | 3   | 2   | 5   | 2   | 4   | 2   | 4   | 1   | 3   | 1   | 77.5  |
| P3     | 5   | 2   | 4   | 1   | 3   | 1   | 5   | 1   | 5   | 1   | 90    |
| P4     | 4   | 1   | 4   | 3   | 3   | 1   | 5   | 1   | 5   | 1   | 85    |
| P5     | 5   | 2   | 4   | 3   | 3   | 3   | 4   | 1   | 4   | 2   | 72.5  |
| P6     | 5   | 2   | 5   | 1   | 4   | 1   | 5   | 2   | 5   | 1   | 92.5  |
| P7     | 4   | 1   | 5   | 2   | 3   | 1   | 4   | 1   | 3   | 2   | 80    |
| P8     | 5   | 1   | 5   | 1   | 4   | 1   | 3   | 2   | 5   | 2   | 87.5  |
| P9     | 3   | 2   | 4   | 2   | 3   | 1   | 5   | 2   | 3   | 1   | 75    |

##### P1: Scaler, Mapleton, started September 28, 2026

00:40 **M:** Open TR-01 for me.

00:52 **P1:** Okay. Truck T101. Matches.

01:30 **P1:** Forty, twelve, next, next. Save. It fills the fir in for me, that is nice.

03:05 **M:** Log 4. Ten percent deduction.

03:14 **P1:** One, zero. Save.

04:20 **P1:** (TR-02) DF forty twelve. Save. DF thirty-six ten. Save. Log three, forty, fourteen.

04:41 **M:** And what is log three on the card?

04:44 **P1:** Oh, hemlock. Let me get the list. Scroll, scroll. There.

05:30 **P1:** Nine inch. Save. Last one forty sixteen.

05:38 **M:** Species?

05:40 **P1:** Right, back to fir.

06:15 **P1:** Close. OK. Done.

06:20 **M:** Did you look at the list?

06:22 **P1:** It is just the list of what I did.

##### P2: Mill office clerk, Mapleton

00:35 **P2:** TR-01, truck T101. Yes.

01:20 **P2:** I do not scale, so I am just going to type what is on the card.

02:55 **P2:** Ten for the deduction. The box said percent so that is easy.

04:05 **P2:** Log one, two. Log three says WH. I tap here? W, W, western hemlock. Save.

04:50 **P2:** Four is the same, good, it remembers. Save. Five, forty, sixteen. Save. Done.

05:02 **M:** Great.

05:06 **P2:** Close the load. OK.

05:10 **Note:** Log 5 is in the load as WH. Task completed, did not raise it.

05:40 **P2:** Very clear. I would give it a six.

##### P3: Scaler, Noti, 11 years

00:30 **P3:** T101. Got it.

01:10 **P3:** Forty, twelve. I can do this with my eyes shut. Save.

02:20 **M:** Log 4, ten percent deduction.

02:26 **P3:** Ten percent. I would never call it that way, I would have so many feet off from the table. But ten. Save.

03:30 **P3:** (TR-02) One. Two. Three is forty, fourteen. Save.

03:42 **M:** Was that fir?

03:45 **P3:** No. Shoot. Void. Where, next to Save, okay. Voided. Now I need number three again.

04:20 **P3:** Hemlock. On the old one that was one key.

04:48 **P3:** Four hemlock. Five fir, changing it. Save.

05:20 **P3:** Close, OK.

05:24 **M:** You went through that quickly.

05:27 **P3:** A dozen loads a week. You learn where the button is.

06:10 **P3:** I like it. Cleaner. Got faster on it about the fourth week.

##### P4: Scaler, Goshen, started October 5, 2026

00:38 **P4:** Open. T101.

01:25 **P4:** Forty twelve. Thirty-six ten. Forty fifteen.

02:40 **P4:** Ten percent, so ten.

03:50 **P4:** Three is hemlock, so species first. I do species first every time because they told me it sticks.

04:45 **P4:** Four hemlock stays. Five, species, fir. Save.

05:15 **P4:** Close. OK.

05:22 **M:** Anything you would change?

05:25 **P4:** At work I have to turn footage into percent. I do it on my phone. Nobody showed me another way.

##### P5: Dispatch clerk, Goshen

00:50 **P5:** Is this the truck number, this gray one? T101.

02:10 **P5:** I am slow. Forty. Next. Twelve.

03:40 **P5:** Ten. It went in. The gray word is gone now but I know it was percent.

05:20 **P5:** Third log forty fourteen, Save.

05:27 **M:** Have another look at the card for that one.

05:33 **P5:** W H. How do I take it back?

05:36 **M:** Void Last, the red one.

06:30 **P5:** Okay, hemlock. Four. And five, DF. I remembered that time.

07:05 **P5:** Close load. OK.

##### P6: Scaler, Goshen, 8 years

00:25 **P6:** Yep, T101.

00:58 **P6:** Fir, fir, fir. Done.

01:50 **M:** Ten percent deduction on log 4.

01:53 **P6:** Ten. Save.

02:30 **P6:** (TR-02) Forty twelve. Thirty-six ten. Forty fourteen. Hemlock now, thirty-two nine. Back to fir, forty sixteen. Done.

03:10 **P6:** Close. OK. That is how it ought to work. Quick.

03:18 **Note:** Log 3 is in the load as DF. Task completed, did not raise it.

03:50 **M:** How sure are you the load is right?

03:53 **P6:** A hundred percent.

04:30 **P6:** Save and Void could stand a bit of daylight between them.

##### P7: Scaler, Creswell, started October 12, 2026

00:42 **P7:** T101.

01:30 **P7:** Forty twelve, thirty-six ten, forty fifteen.

02:45 **P7:** Ten. It says percent in the box.

03:55 **P7:** DF, DF. Now WH, list, all the way down. Save. WH. Then DF, list. Save.

05:00 **P7:** Close, OK. It asks you every time?

05:04 **M:** Every load.

05:06 **P7:** Huh.

##### P8: Scaler, Mapleton, 6 years

00:28 **P8:** T101.

01:05 **P8:** Save, save, save.

02:00 **M:** Ten percent on log 4.

02:04 **P8:** Ten. Same key I would hit for ten feet, is it not. Save.

02:50 **P8:** (TR-02) One, two. Three, forty fourteen.

03:01 **M:** Check your species before you save.

03:04 **P8:** Hemlock. It had fir sitting there.

03:40 **P8:** Four. Five, forty sixteen, that is fir.

04:10 **P8:** Close, OK. I never read that one.

04:40 **P8:** It is a good machine. The gray print is no use outdoors.

##### P9: Yard office clerk, Noti

00:45 **P9:** T101, yes.

01:40 **P9:** Reading off the card. Forty, twelve.

03:00 **P9:** One zero percent.

04:15 **P9:** I am checking each line against the card. Three, WH. Find it. Four, WH. Five, DF.

05:35 **P9:** Close. It shows the list. OK.

05:45 **P9:** Easy enough once you know which box is which.
