# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-09-24\_Lewis\_5120\_rev\_E.eml

[Open the file](inputs/2026-09-24_Lewis_5120_rev_E.eml) · email, 6 KB

```
From: Nathan Lewis <nathan@lewisrobotprogramming.com>
To: Emma Olson <eolson@estrellathermalspray.com>
Cc: Wei Smith <wsmith@estrellathermalspray.com>, Earl Sanchez <esanchez@estrellathermalspray.com>
Date: Thu, 24 Sep 2026 20:41:00 -0700
Subject: 5120 rev E program for your approval package

Hi Emma,

Rev E of the 5120 collar is attached, straight out of my RobotStudio station. What changed from D:

- collar A runs 47.5 long instead of 44, start point up 1.5
- 12 mm ramp at the zone ends so the overlap feathers
- 9 cycles instead of 8, because the ramp thins the ends

Speed, pitch and standoff are the same as D. It calls the ramp in SprayLib 3.2, which I will bring with me. Once the customer has signed I can load both robots in a morning, the 30th suits me.

Wei, I ran the collision check with the gun at 115 and it clears the heat shield by 18 mm.

Thanks,
Nathan

Nathan Lewis
Lewis Robot Programming, Mesa AZ

[Attachments: SP5120_LINER.mod]
```

## 2026-10-16\_Reed\_replacement\_cabinet.eml

[Open the file](inputs/2026-10-16_Reed_replacement_cabinet.eml) · email, 2 KB

```
From: Daniel Reed <dreed@ocotillorobot.com>
To: Julie Vega <jvega@estrellathermalspray.com>
Cc: Earl Sanchez <esanchez@estrellathermalspray.com>
Date: Fri, 16 Oct 2026 10:52:00 -0700
Subject: Cell 2 rebuilt cabinet for Monday

Julie, Earl,

You are booked. I will be at your dock at 6:30 Monday the 19th with a rebuilt IRC5 single cabinet, tested here this week with a 4600 on the end of it. The whole cabinet changes over. Arm, floor cables and everything bolted to the arm stay as they are.

What is on it:

  RobotWare 6.08.01
  608-1  World Zones
  613-1  Collision Detection
  616-1  PC Interface
  617-1  FlexPendant Interface
  623-1  Multitasking
  709-1  DeviceNet Master/Slave

That is the option list out of the March backup you emailed me yesterday, so it should be a match for yours. The system is already built. Both of your I/O boards and the gun console gateway plug straight in, and the table drive goes to the WAN port like it does today.

Please have one backup folder ready for me, in the normal layout, so I can put it on my stick and restore it in one go. I know the robot but not your parts, so write down anything you want done in a certain order. I figure cabinet in and powered by 10, your backup on by 10:30.

My bench is open Saturday until 3 if anything on that list has to change. After that the cabinet is on the truck.

Quote OQ-26-212 attached to the last email still stands.

Daniel Reed
Ocotillo Robot Service LLC, Tempe
```

## Cell1\_backup\_2026-10-16.zip

[Open the file](inputs/Cell1_backup_2026-10-16.zip) · ZIP archive, 19 KB

```
CELL1_4600_Backup_20261016/BACKINFO/backinfo.txt  (736 bytes)
CELL1_4600_Backup_20261016/BACKINFO/system.guid  (40 bytes)
CELL1_4600_Backup_20261016/BACKINFO/program.id  (39 bytes)
CELL1_4600_Backup_20261016/BACKINFO/version.xml  (181 bytes)
CELL1_4600_Backup_20261016/system.xml  (406 bytes)
CELL1_4600_Backup_20261016/HOME/Lib/CellData.sys  (789 bytes)
CELL1_4600_Backup_20261016/HOME/Lib/SprayLib.sys  (4,597 bytes)
CELL1_4600_Backup_20261016/HOME/PartLog/readme.txt  (65 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/MainModule.mod  (1,078 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP1140_SLINGER.mod  (2,749 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP1875_SPACER.mod  (1,945 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP2950_DRUM.mod  (2,783 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP4102_ROD.mod  (4,820 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP_COUPON.mod  (1,975 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/SYSMOD/BASE.sys  (585 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/SYSMOD/CellData.sys  (792 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK1/SYSMOD/SprayLib.sys  (4,597 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK2/PROGMOD/BgMon.mod  (577 bytes)
CELL1_4600_Backup_20261016/RAPID/TASK2/SYSMOD/BASE.sys  (585 bytes)
CELL1_4600_Backup_20261016/SYSPAR/EIO.cfg  (5,115 bytes)
CELL1_4600_Backup_20261016/SYSPAR/MMC.cfg  (405 bytes)
CELL1_4600_Backup_20261016/SYSPAR/MOC.cfg  (9,718 bytes)
CELL1_4600_Backup_20261016/SYSPAR/PROC.cfg  (141 bytes)
CELL1_4600_Backup_20261016/SYSPAR/SIO.cfg  (459 bytes)
CELL1_4600_Backup_20261016/SYSPAR/SYS.cfg  (769 bytes)
```

## Cell2\_USB\_recovered\_2026-09-18.zip

[Open the file](inputs/Cell2_USB_recovered_2026-09-18.zip) · ZIP archive, 26 KB

```
CELL2_4600_Backup_20260918/BACKINFO/backinfo.txt  (922 bytes)
CELL2_4600_Backup_20260918/BACKINFO/system.guid  (40 bytes)
CELL2_4600_Backup_20260918/BACKINFO/program.id  (39 bytes)
CELL2_4600_Backup_20260918/system.xml  (465 bytes)
CELL2_4600_Backup_20260918/HOME/Lib/CellData.sys  (789 bytes)
CELL2_4600_Backup_20260918/HOME/Lib/SprayLib.sys  (4,275 bytes)
CELL2_4600_Backup_20260918/HOME/PartLog/readme.txt  (65 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/MainModule.mod  (1,474 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP2208_SEAL.mod  (3,537 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP2316_JOURNAL.mod  (3,301 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP3350_SLEEVE.mod  (3,187 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP4102_ROD.mod  (4,096 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP4471_HUB.mod  (0 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP5120_LINER.mod  (2,851 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP6340_FLANGE.mod  (12,235 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP7715_PANEL.mod  (11,001 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP8090_BUSH.mod  (2,796 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/PROGMOD/SP_COUPON.mod  (1,976 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/SYSMOD/CellData.sys  (791 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK1/SYSMOD/SprayLib.sys  (4,276 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK2/PROGMOD/BgMon.mod  (577 bytes)
CELL2_4600_Backup_20260918/RAPID/TASK2/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260918/SYSPAR/EIO.cfg  (5,765 bytes)
CELL2_4600_Backup_20260918/SYSPAR/MMC.cfg  (405 bytes)
CELL2_4600_Backup_20260918/SYSPAR/MOC.cfg  (8,192 bytes)
CELL2_4600_Backup_20260918/SYSPAR/PROC.cfg  (141 bytes)
CELL2_4600_Backup_20260918/SYSPAR/SIO.cfg  (0 bytes)
CELL2_4600_Backup_20260918/SYSPAR/SYS.cfg  (769 bytes)
```

## Cell2\_backup\_2026-03-06.zip

[Open the file](inputs/Cell2_backup_2026-03-06.zip) · ZIP archive, 29 KB

```
CELL2_4600_Backup_20260306/BACKINFO/backinfo.txt  (911 bytes)
CELL2_4600_Backup_20260306/BACKINFO/system.guid  (40 bytes)
CELL2_4600_Backup_20260306/BACKINFO/program.id  (39 bytes)
CELL2_4600_Backup_20260306/BACKINFO/version.xml  (181 bytes)
CELL2_4600_Backup_20260306/system.xml  (406 bytes)
CELL2_4600_Backup_20260306/HOME/Lib/CellData.sys  (789 bytes)
CELL2_4600_Backup_20260306/HOME/Lib/SprayLib.sys  (4,275 bytes)
CELL2_4600_Backup_20260306/HOME/PartLog/readme.txt  (65 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/MainModule.mod  (1,557 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP2208_SEAL.mod  (3,536 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP2316_JOURNAL.mod  (3,229 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP3017_IMPELLER.mod  (2,339 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP3350_SLEEVE.mod  (3,186 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP4102_ROD.mod  (4,410 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP4471_HUB.mod  (2,801 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP5120_LINER.mod  (2,849 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP6340_FLANGE.mod  (12,237 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP7715_PANEL.mod  (11,001 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP8090_BUSH.mod  (2,795 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/PROGMOD/SP_COUPON.mod  (1,955 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/SYSMOD/CellData.sys  (792 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK1/SYSMOD/SprayLib.sys  (4,275 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK2/PROGMOD/BgMon.mod  (577 bytes)
CELL2_4600_Backup_20260306/RAPID/TASK2/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260306/SYSPAR/EIO.cfg  (5,115 bytes)
CELL2_4600_Backup_20260306/SYSPAR/MMC.cfg  (405 bytes)
CELL2_4600_Backup_20260306/SYSPAR/MOC.cfg  (9,717 bytes)
CELL2_4600_Backup_20260306/SYSPAR/PROC.cfg  (141 bytes)
CELL2_4600_Backup_20260306/SYSPAR/SIO.cfg  (459 bytes)
CELL2_4600_Backup_20260306/SYSPAR/SYS.cfg  (769 bytes)
```

## Cell2\_backup\_2026-07-22.zip

[Open the file](inputs/Cell2_backup_2026-07-22.zip) · ZIP archive, 29 KB

```
CELL2_4600_Backup_20260722/BACKINFO/backinfo.txt  (911 bytes)
CELL2_4600_Backup_20260722/BACKINFO/system.guid  (40 bytes)
CELL2_4600_Backup_20260722/BACKINFO/program.id  (39 bytes)
CELL2_4600_Backup_20260722/BACKINFO/version.xml  (181 bytes)
CELL2_4600_Backup_20260722/system.xml  (406 bytes)
CELL2_4600_Backup_20260722/HOME/Lib/CellData.sys  (789 bytes)
CELL2_4600_Backup_20260722/HOME/Lib/SprayLib.sys  (4,275 bytes)
CELL2_4600_Backup_20260722/HOME/PartLog/readme.txt  (65 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/MainModule.mod  (1,557 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP2208_SEAL.mod  (3,536 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP2316_JOURNAL.mod  (3,229 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP3017_IMPELLER.mod  (2,339 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP3350_SLEEVE.mod  (3,186 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP4102_ROD.mod  (4,410 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP4471_HUB.mod  (2,801 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP5120_LINER.mod  (2,849 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP6340_FLANGE.mod  (12,237 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP7715_PANEL.mod  (11,001 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP8090_BUSH.mod  (2,795 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/PROGMOD/SP_COUPON.mod  (1,955 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/SYSMOD/CellData.sys  (792 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK1/SYSMOD/SprayLib.sys  (4,275 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK2/PROGMOD/BgMon.mod  (577 bytes)
CELL2_4600_Backup_20260722/RAPID/TASK2/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20260722/SYSPAR/EIO.cfg  (5,115 bytes)
CELL2_4600_Backup_20260722/SYSPAR/MMC.cfg  (405 bytes)
CELL2_4600_Backup_20260722/SYSPAR/MOC.cfg  (9,717 bytes)
CELL2_4600_Backup_20260722/SYSPAR/PROC.cfg  (141 bytes)
CELL2_4600_Backup_20260722/SYSPAR/SIO.cfg  (459 bytes)
CELL2_4600_Backup_20260722/SYSPAR/SYS.cfg  (769 bytes)
```

## Cell2\_pendant\_wobjTable\_2026-10-05.png

[Open the file](inputs/Cell2_pendant_wobjTable_2026-10-05.png) · picture, 775 KB

Picture, 1240 x 960 pixels (775 KB).

## Fixed\_Process\_Register\_QF-114.xlsx

[Open the file](inputs/Fixed_Process_Register_QF-114.xlsx) · Excel workbook, 9 KB

**Sheet: Register**

| Estrella Thermal Spray, Inc.   Fixed Process Register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QF-114 issue 31   kept by E. Olson, Quality   printed 10/15/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Process | Part number | Program | Approved rev | Approved on | Approval ref | Cells approved | Status | Coated dia, mm | Surface speed, m/min (+/-5%) | Pitch, mm/rev (+/-5%) | Standoff, mm (+/-5) | Gun angle, deg | Cycles allowed | Powder lot spec | Notes |
| FP-1140 | 1140-01 | SP1140\_SLINGER | B | 2024-05-17 | VH-24-052 | 1 | Active | 168 | 60 | 5 | 110 | 90 | 8 to 11 | WC-12Co / PM-31 |   |
| FP-1875 | 1875-10 | SP1875\_SPACER | A | 2024-08-29 | VH-24-090 | 1 | Active | 140 | 65 | 4.5 | 115 | 90 | 10 to 14 | Cr3C2-NiCr / PM-08 |   |
| FP-2208 | 2208-03 | SP2208\_SEAL | C | 2025-02-20 | PBA-25-011 | 2 | Active | 182 | 60 | 5 | 100 | 90 | 9 to 12 | NiCrAlY / PM-17 |   |
| FP-2316 | 2316-01 | SP2316\_JOURNAL | D | 2026-08-26 | PBA-26-047 | 2 | Active | 127 | 70 | 4.5 | 115 | 90 | 14 to 18 | Mo / PM-22 | Rev D raised standoff after the microsection work in August |
| FP-2950 | 2950-03 | SP2950\_DRUM | D | 2026-02-02 | CTR-26-004 | 1 | Active | 360 | 65 | 5 | 120 | 90 | 10 to 14 | FeCrAl / PM-12 |   |
| FP-3017 | 3017-08 | SP3017\_IMPELLER | B | 2023-12-14 | VH-23-118 | none | Withdrawn 08/04/2026 | 236 | 60 | 5 | 100 | 90 | 8 to 10 | WC-12Co / PM-31 | Customer moved this part to HVOF elsewhere. Do not spray |
| FP-3350 | 3350-14 | SP3350\_SLEEVE | B | 2025-06-30 | CTR-25-019 | 2 | Active | 250 | 75 | 4 | 120 | 90 | 10 to 16 | Cr2O3 / PM-40 | Customer holds the bond data for this one |
| FP-4102 | 4102-22 | SP4102\_ROD | C | 2026-08-21 | VH-26-061 | 1, 2 | Active | 88.9 | 65 | 4 | 125 | 90 | 12 to 16 | WC-10Co-4Cr / PM-33 | Same program on both cells |
| FP-4471 | 4471-02 | SP4471\_HUB | B | 2024-09-24 | PBA-24-083 | 2 | Active | 310 | 68 | 6 | 110 | 90 | 9 to 13 | Al-Si / PM-05 |   |
| FP-5120 | 5120-06 | SP5120\_LINER | E | 2026-09-29 | PBA-26-058 | 2 | Active | 205 | 72 | 5 | 115 | 90 | 7 to 10 | CoNiCrAlY / PM-19 | Program of 09/24/2026. 12 mm ramp at zone ends |
| FP-6340 | 6340-11 | SP6340\_FLANGE | F | 2026-10-09 | PBA-26-063 | 2 | Active | 415 | 62 | 5 | 105 | 85 at fillet | 9 to 12 | CoNiCrAlY / PM-19 | Rev F for new clamp ring, contour retaught. Coupon set 26-311 |
| FP-7715 | 7715-01 | SP7715\_PANEL | A | 2025-08-19 | CTR-25-027 | 2 | Active | flat | 750 mm/s | 5 mm step | 130 | 90 | 5 to 7 | Cr3C2-NiCr / PM-08 | Panel held still, gun moves |
| FP-8090 | 8090-05 | SP8090\_BUSH | B | 2025-05-06 | VH-25-033 | 2 | Active | 152 | 66 | 4 | 115 | 90 | 7 to 10 | WC-10Co-4Cr / PM-33 |   |

**Sheet: Rules**

| How we use this register |   |
|---|---|
| 1 | Only the approved rev may be sprayed on a customer part, and only on the cells listed. |
| 2 | Surface speed, pitch, standoff and gun angle are the values the customer approved. They stay inside the tolerance unless the customer approves a change in writing. |
| 3 | Cycles may move inside the allowed range to hit thickness. Write the number used on the traveler. |
| 4 | Taught path points are part of the approved program. |
| 5 | Tool centre point, table frame and fixture offsets are calibration. Maintenance may reset them and writes it in the maintenance log. This is not a process change. |
| 6 | Nozzle and electrode come out at 40 arc hours or sooner. |
| 7 | A program loaded from anywhere but the running robot is checked against this register by Quality before a customer part goes under the gun. |
| 8 | Coupon programs are not held on this register. |

**Sheet: Changes 2026**

| Date | Process | Rev | What changed | Approval ref |
|---|---|---|---|---|
| 2026-02-02 | FP-2950 | C to D | Second land added | CTR-26-004 |
| 2026-08-04 | FP-3017 | withdrawn | Customer letter 07/30. Program off the robot, traveler pulled | QN-26-031 |
| 2026-08-21 | FP-4102 | B to C | Eyelet end zone, overlap 2 to 4 mm. Qualified on both cells | VH-26-061 |
| 2026-08-26 | FP-2316 | C to D | Standoff 110 to 115, relief length | PBA-26-047 |
| 2026-09-29 | FP-5120 | D to E | Collar A longer, feathered ends. Approved on the program N. Lewis sent 09/24 | PBA-26-058 |
| 2026-10-09 | FP-6340 | E to F | Rim end of contour retaught for new clamp ring | PBA-26-063 |

## Maintenance\_log\_Cells\_1-2\_2026.xlsx

[Open the file](inputs/Maintenance_log_Cells_1-2_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Log 2026**

| Maintenance log   Cells 1 and 2   2026 |   |   |   |   |
|---|---|---|---|---|
| Date | Cell | Who | What was done | Ref |
| 2026-01-08 | 1 | Earl Sanchez | Greased table bearing, new belt on collector fan. |   |
| 2026-01-14 | 2 | Earl Sanchez | Hose pack rubbing on the upper arm. New saddle and clamps. |   |
| 2026-01-22 | 1 | Nathan Lewis | 2950 rev D program loaded. | FP-2950 |
| 2026-02-03 | 2 | Earl Sanchez | Powder hose changed, both lines. |   |
| 2026-02-11 | 1 | Earl Sanchez | E-stop button on the door post replaced, both channels checked. |   |
| 2026-02-19 | 2 | Earl Sanchez | Cooling air regulator drifting, replaced. | PO 8841 |
| 2026-03-04 | 2 | Earl Sanchez | Annual service. Oil samples off all six axes, belts looked at, brakes checked. |   |
| 2026-03-05 | 2 | Earl Sanchez | SMB battery changed with controller on. Counters kept. | battery pack 3HAC044075 |
| 2026-03-06 | 2 | Nathan Lewis | Full backup to the share after the service. | Cell2\_backup\_2026-03-06 |
| 2026-03-12 | 1 | Earl Sanchez | Annual service, same list as Cell 2. |   |
| 2026-03-26 | 1 | Earl Sanchez | Collector filters, 24 off. | PO 8902 |
| 2026-04-09 | 2 | Earl Sanchez | Door switch loose on its bracket. Threadlocker. |   |
| 2026-04-21 | 1 | Earl Sanchez | Chiller flow low. Strainer full of scale. |   |
| 2026-05-06 | 2 | Earl Sanchez | Argon hose leak at the console, new fitting. |   |
| 2026-05-19 | 1 | Earl Sanchez | Table VFD trip on Cell 1, reset, watched it for a day. OK. |   |
| 2026-06-02 | 2 | Earl Sanchez | Gun body O-rings, water jacket flushed. |   |
| 2026-06-17 | 1 | Earl Sanchez | New bulbs and lens on both cell beacons. |   |
| 2026-06-30 | 2 | Earl Sanchez | Collector filters, 24 off. | PO 9077 |
| 2026-07-14 | 1 | Earl Sanchez | Pendant cable jacket split, taped. Cable on order. |   |
| 2026-07-21 | 1 | Earl Sanchez | Pendant cable replaced. | PO 9120 |
| 2026-07-22 | 2 | Nathan Lewis | Full backup to the share before my holiday. | Cell2\_backup\_2026-07-22 |
| 2026-08-05 | 2 | Nathan Lewis | 3017 taken off the robot and off the menu. | QN-26-031 |
| 2026-08-10 | 2 | Earl Sanchez | Axis 5 noisy, then motion supervision stops all through days. Called Ocotillo. |   |
| 2026-08-11 | 2 | Daniel Reed, Ocotillo | Axis 5 motor replaced. Axes 5 and 6 calibrated. Report left with Earl. | SR-26-0417 |
| 2026-08-18 | 2 | Nathan Lewis | 4102 rev C loaded, both cells. | FP-4102 |
| 2026-08-19 | 2 | Earl Sanchez | Gun hit a masking clamp on nights. Mount bent. Spare mount ordered up from the crib, fitted. |   |
| 2026-08-20 | 2 | Nathan Lewis | TCP retaught on the new mount, 4 point, mean error 0.4. |   |
| 2026-08-24 | 2 | Nathan Lewis | 2316 rev D loaded for the coupon run. | FP-2316 |
| 2026-08-26 | 2 | Earl Sanchez | Old table drive failed. New gearmotor and drive on EtherNet/IP ordered in from Ocotillo stock, day rate agreed. | PO 9188 |
| 2026-08-27 | 2 | Daniel Reed, Ocotillo | New table gearmotor, top plate and drive in. Runs the other way round from the old one, put right in the spray library. EtherNet/IP option key added to the controller. Robot WAN port 192.168.10.12, mask 255.255.255.0, drive 192.168.10.42. Speed checked with a tach at 50, 100, 200. | SR-26-0433 |
| 2026-08-28 | 2 | Nathan Lewis | Table frame reset for the new top plate. Every Cell 2 fixture re-indicated on it and the offsets put in the programs. |   |
| 2026-09-02 | 2 | Earl Sanchez | New extraction duct on the right of the cell. Robot parks on the left now, park and nozzle change spots moved over. Axis 1 upper limit pulled in so the arm cannot reach the duct. Tested at creep. |   |
| 2026-09-09 | 1 | Earl Sanchez | Table bearing greased. |   |
| 2026-09-17 | 2 | Earl Sanchez | Hood flow switch stuck. Flipped the input in the config so nights could finish the rods. Fan was running, I put my hand on the duct. New switch on order. | PO 9214 |
| 2026-09-18 | 2 | Earl Sanchez | Saved Cell 2 to the stick before the weekend. |   |
| 2026-09-23 | 2 | Earl Sanchez | New flow switch in, same type as the old one. Input flipped back. Shut the damper with the arc off and it dropped out like it should. | PO 9214 |
| 2026-09-24 | 1 | Earl Sanchez | Collector filters, 24 off. | PO 9233 |
| 2026-09-30 | 1, 2 | Nathan Lewis | SprayLib 3.2 on both robots, running copy and the copy in HOME. 5120 rev E on Cell 2 off my emailed file, first piece signed. Same fixture as rev D. | FP-5120 |
| 2026-10-05 | 2 | Earl Sanchez | Table rim out 0.4 after the top plate settled. Shimmed it and reset wobjTable with the pointer. Photo of the pendant screen is with the backups. TCP checked while I was there, inside 0.5, left alone. Fixture offsets sit on the table, not touched. |   |
| 2026-10-07 | 1 | Earl Sanchez | Chiller topped up. |   |
| 2026-10-08 | 2 | Nathan Lewis | 6340 new clamp ring, old one cut up for scrap. Ring stands 22 mm prouder at the rim so I walked p300 to p440 out on the robot and respaced them. That is rev F. Coupons to Wei. | FP-6340 |
| 2026-10-13 | 1 | Earl Sanchez | Door seal glued back on. |   |
| 2026-10-15 | 2 | Earl Sanchez | 0520 Cell 2 dead. No boot, main computer gone. SD card will not read on my laptop or the office PC, so nothing to get off it. Arm is undamaged and sitting at park. Ocotillo can do a rebuilt cabinet Monday. |   |
| 2026-10-15 | 2 | Earl Sanchez | Found my stick from September. It has been through the wash. Recovery program got most of the files back, copied as they came out. Nobody has saved Cell 2 since that one. | Cell2\_USB\_recovered\_2026-09-18 |
| 2026-10-16 | 1 | Earl Sanchez | Full backup of Cell 1 while we are at it. | Cell1\_backup\_2026-10-16 |

## SR-26-0417\_Ocotillo\_axis5\_motor.pdf

[Open the file](inputs/SR-26-0417_Ocotillo_axis5_motor.pdf) · PDF, 4 KB

```
Ocotillo Robot Service LLC
1840 W Fairmont Dr, Tempe, AZ 85282
FIELD SERVICE REPORT SR-26-0417
Customer
Estrella Thermal Spray, Inc., Phoenix
Date on site
August 11, 2026
Robot
IRB 4600-40/2.55, serial 4600-107733
Controller
IRC5 single cabinet, RobotWare 6.08.01
Location
Cell 2, plasma
Engineer
Daniel Reed
Customer PO
9141
Hours
07:10 to 14:45
Reported fault
Grinding from the wrist, then repeated motion supervision stops on axis 5.
Work done
1. Axis 5 moved by hand with the brake released. Rough at two places per motor turn. Motor bearing failed.
2. Axis 5 motor with pinion replaced, gear play set, oil topped up. No metal on the plug.
3. Axes 5 and 6 calibrated with the Axis Calibration routine. Axes 1 to 4 not disturbed, reference run only, all inside
limits.
4. Revolution counters updated with all axes on their sync marks.
5. Values below read off the pendant calibration page at the end of the job and written on the label on the robot base.
Motor calibration offset, radians
Axis
As found
As left
Remark
1
1.2846
1.2846
reference run only
2
3.9021
3.9021
reference run only
3
0.5517
0.5517
reference run only
4
5.1183
5.1183
reference run only
5
2.2874
5.7316
new motor, calibrated
6
4.6609
4.6652
calibrated after axis 5
Parts
Qty
Part
Number
1
AC motor with pinion, axis 5
3HAC057542-003
1
O-ring, motor flange
3HAB3772-110
0.4 l
Gear oil, wrist
3HAC032140-001
Check and hand-over
Twenty minute warm-up at 25, 50 and 100 percent speed, motor temperatures even. Pointer check against the
customer's fixed tip, 0.6 mm. Customer ran one masked scrap sleeve without powder. Cell handed back 14:30.
We suggest another look at the axis 5 gear at the next annual service.
Engineer: D. Reed
Accepted for customer: E. Sanchez
Date: 08/11/2026
```

## Shift\_log\_Cells\_1-2\_Sep-Oct.csv

[Open the file](inputs/Shift_log_Cells_1-2_Sep-Oct.csv) · CSV table, 5 KB

| date | shift | cell | operator | program | job | qty | cycles | arc\_hrs | notes |
|---|---|---|---|---|---|---|---|---|---|
| 09/14/2026 | D | 2 | G. Pruitt | SP3350 | J26-4400 | 4 | 12 | 1.3 |   |
| 09/14/2026 | D | 2 | G. Pruitt | SP8090 | J26-4398 | 3 | 9 | 0.4 |   |
| 09/14/2026 | D | 1 | Cell 1 crew | SP1140 | J26-4301 | 8 | 9 | 1.7 |   |
| 09/14/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 5 | 12 | 1.6 |   |
| 09/15/2026 | D | 2 | G. Pruitt | SP2208 | J26-4210 | 6 | 11 | 1.4 |   |
| 09/15/2026 | D | 2 | G. Pruitt | SP4471 | J26-4391 | 2 | 11 | 0.4 |   |
| 09/15/2026 | D | 1 | Cell 1 crew | SP1875 | J26-4312 | 8 | 12 | 2.2 |   |
| 09/15/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 5 | 12 | 1.7 |   |
| 09/16/2026 | D | 2 | G. Pruitt | SP6340 | J26-4412 | 3 | 10 | 1.5 |   |
| 09/16/2026 | D | 2 | G. Pruitt | SP8090 | J26-4398 | 4 | 9 | 0.6 |   |
| 09/16/2026 | D | 1 | Cell 1 crew | SP2950 | J26-4366 | 6 | 12 | 1.9 |   |
| 09/16/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 7 | 14 | 2.4 | 3350 not stopping on the part hot light any more, two more a shift than we were getting |
| 09/17/2026 | D | 2 | G. Pruitt | SP4102 | J26-4377 | 3 | 14 | 1.9 | New nozzle and electrode at start, counter zeroed |
| 09/17/2026 | D | 1 | Cell 1 crew | SP1140 | J26-4301 | 4 | 9 | 0.8 |   |
| 09/17/2026 | N | 2 | D. Wang | SP4102 | J26-4377 | 2 | 14 | 1.3 | Hood flow light stuck on red. Earl sorted it so we could finish the rods |
| 09/17/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 3 | 14 | 1.1 |   |
| 09/18/2026 | D | 2 | G. Pruitt | SP2316 | J26-4233 | 4 | 16 | 1.3 |   |
| 09/18/2026 | D | 2 | G. Pruitt | SP8090 | J26-4398 | 4 | 9 | 0.6 |   |
| 09/18/2026 | D | 1 | Cell 1 crew | SP4102 | J26-4377 | 4 | 14 | 2.5 |   |
| 09/18/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.0 |   |
| 09/21/2026 | D | 2 | G. Pruitt | SP5120 | J26-4405 | 6 | 8 | 1.1 |   |
| 09/21/2026 | D | 2 | G. Pruitt | SP2208 | J26-4210 | 3 | 11 | 0.7 |   |
| 09/21/2026 | D | 1 | Cell 1 crew | SP4102 | J26-4377 | 3 | 14 | 1.9 | New nozzle and electrode |
| 09/21/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.0 |   |
| 09/22/2026 | D | 2 | G. Pruitt | SP4471 | J26-4391 | 4 | 11 | 0.9 |   |
| 09/22/2026 | D | 2 | G. Pruitt | SP2316 | J26-4233 | 3 | 16 | 1.0 |   |
| 09/22/2026 | D | 1 | Cell 1 crew | SP1140 | J26-4301 | 5 | 9 | 1.0 |   |
| 09/22/2026 | N | 2 | D. Wang | SP6340 | J26-4412 | 4 | 10 | 1.8 |   |
| 09/23/2026 | D | 2 | G. Pruitt | SP4102 | J26-4377 | 2 | 14 | 1.3 | Down 2 h for flow switch |
| 09/23/2026 | D | 1 | Cell 1 crew | SP2950 | J26-4366 | 6 | 12 | 1.9 |   |
| 09/23/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 5 | 14 | 1.6 |   |
| 09/24/2026 | D | 2 | G. Pruitt | SP7715 | J26-4350 | 4 | 6 | 2.1 |   |
| 09/24/2026 | D | 1 | Cell 1 crew | SP1875 | J26-4312 | 8 | 12 | 2.3 |   |
| 09/24/2026 | N | 2 | D. Wang | SP8090 | J26-4398 | 8 | 9 | 1.3 |   |
| 09/24/2026 | N | 2 | D. Wang | SP2208 | J26-4210 | 3 | 11 | 0.6 |   |
| 09/25/2026 | D | 2 | G. Pruitt | SP3350 | J26-4400 | 4 | 14 | 1.4 | Nozzle spitting. New nozzle and electrode at start, counter zeroed |
| 09/25/2026 | D | 2 | G. Pruitt | SP2316 | J26-4233 | 2 | 16 | 0.7 |   |
| 09/25/2026 | D | 1 | Cell 1 crew | SP1140 | J26-4301 | 3 | 9 | 0.6 |   |
| 09/25/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.0 |   |
| 09/28/2026 | D | 2 | G. Pruitt | SP6340 | J26-4412 | 4 | 10 | 2.0 |   |
| 09/28/2026 | D | 1 | Cell 1 crew | SP1140 | J26-4301 | 3 | 9 | 0.6 |   |
| 09/28/2026 | N | 2 | D. Wang | SP4102 | J26-4377 | 3 | 14 | 1.8 |   |
| 09/29/2026 | D | 2 | G. Pruitt | SP5120 | J26-4405 | 5 | 8 | 1.0 |   |
| 09/29/2026 | D | 2 | G. Pruitt | SP8090 | J26-4398 | 4 | 9 | 0.6 |   |
| 09/29/2026 | D | 1 | Cell 1 crew | SP2950 | J26-4366 | 4 | 12 | 1.2 |   |
| 09/29/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.2 |   |
| 09/30/2026 | D | 2 | G. Pruitt | SP5120 | J26-4405 | 1 | 9 | 0.1 | 5120 rev E first piece with Emma and Wei. Good |
| 09/30/2026 | D | 2 | G. Pruitt | SP2208 | J26-4210 | 5 | 11 | 1.1 |   |
| 09/30/2026 | D | 1 | Cell 1 crew | SP1875 | J26-4312 | 8 | 12 | 2.3 |   |
| 09/30/2026 | N | 2 | D. Wang | SP2316 | J26-4233 | 5 | 16 | 1.6 |   |
| 10/01/2026 | D | 2 | G. Pruitt | SP5120 | J26-4405 | 7 | 9 | 1.4 |   |
| 10/01/2026 | D | 1 | Cell 1 crew | SP1875 | J26-4312 | 7 | 12 | 1.9 |   |
| 10/01/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.0 |   |
| 10/02/2026 | D | 2 | G. Pruitt | SP5120 | J26-4405 | 6 | 9 | 1.2 | New nozzle and electrode at start, counter zeroed |
| 10/02/2026 | D | 2 | G. Pruitt | SP2316 | J26-4233 | 2 | 16 | 0.7 |   |
| 10/02/2026 | D | 1 | Cell 1 crew | SP1875 | J26-4312 | 6 | 12 | 1.8 |   |
| 10/02/2026 | N | 2 | D. Wang | SP3350 | J26-4400 | 6 | 14 | 2.0 |   |
| 10/03/2026 | D | 2 | G. Pruitt | SP4102 | J26-4377 | 2 | 14 | 1.2 | Saturday half shift |
| 10/05/2026 | D | 2 | G. Pruitt | SP8090 | J26-4398 | 5 | 9 | 0.8 | Down till 11 for table shimming |

… (28 more rows in the original file)
