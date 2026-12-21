Rosa, the protocol (14 pages, bench checklist included), the lot workbook and a one-page deviation request are done. There's no TBD in them. I left "Written by" and the "By" column in the revision history blank for you to fill in.

**Read this before it goes to Olga**
- **E02 was not clean.** You told Arjun 12 for 12 on the 7-day hold. Selam's shelf log shows two of those twelve lost their vacuum later, at about four and seven months. Nitrogen and air holds miss this because the getter absorbs the leak. The deviation request corrects your note to Arjun, so you may want to call him first.
- **We may lose more die than usual.** P01 to P10 never had a test that could find these leakers. If P11 has many, 13 or more on one wafer holds that wafer.

**What I decided**
- **Leak test:** I replaced helium Method 1014 with an 82-hour argon hold in PV-1, with Q read before and after. A part at ORI's leak limit would read 7E-21 on helium, and LD-1 stops at 5E-11. Argon should catch 98.5 % of limit parts and wrongly reject about 0.1 % of good die. With everything against us at the lowest allowed Q, the catch rate is 89.5 %.
- **Schedule:** the hold uses all 84 hours of slack, so there is no room for a late step. The plan has P11 at ORI on Thursday 07/02, a day early, because Friday is the July 4 holiday.
- **Soak:** the limit is 320 C, not the bonder's 316 alarm. Below 320 the getter's rated life drops by almost half.
- **Bond-line chart:** limits are 3.22 to 4.25 um, from 34 wafers. I left out P08 because the MX-2 lamp was failing when it was measured.
- **Ppk:** it is 1.18, under ORI's 1.33, and the protocol says so. With P08 left in, it is 0.97.
- **Shear:** 45 die per lot, electrical rejects first, then at most 24 good ones.

**What I need from you**
1. Keep the argon line to PV-1 up from 06/26 to 06/30. It shares the supply with your sputter tool.
2. Ask Arjun for the known-fault map with the wafers, and each die's Q in vacuum if he'll share it. Without that Q, we can only judge as-sealed pressure by wafer, not by die.
3. Confirm PO 26-0418 covers P11. I took it from the run log. I also made up the numbers F-31 and DR-031-01.

**Still open**
- Nothing ships until Keisha accepts the deviation.
- MX-2 has no gauge study for alignment, so Selam does one on P11 before release.
- ST-1 calibration runs out 08/21, in the middle of the weekly lots.

I tested the workbook with made-up lots, good and bad, then cleared them out. I checked it in LibreOffice, not Excel. It assumes QP-2 files have the same columns as the June gauge study, so have Selam paste one in before 06/25.

Files are in output/:
- QCP-031_RevA_TR-40_cap_seal.docx
- TR-40_lot_workbook_T40-P11.xlsx
- DR-031-01_Deviation_request_SQR-07_5.3.1.docx
