# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CELL2\_4600\_Backup\_20261016.zip

[Open the file](output/CELL2_4600_Backup_20261016.zip) · ZIP archive, 28 KB

```
CELL2_4600_Backup_20261016/system.xml  (465 bytes)
CELL2_4600_Backup_20261016/BACKINFO/backinfo.txt  (922 bytes)
CELL2_4600_Backup_20261016/BACKINFO/program.id  (39 bytes)
CELL2_4600_Backup_20261016/BACKINFO/system.guid  (40 bytes)
CELL2_4600_Backup_20261016/BACKINFO/version.xml  (181 bytes)
CELL2_4600_Backup_20261016/HOME/Lib/CellData.sys  (792 bytes)
CELL2_4600_Backup_20261016/HOME/Lib/SprayLib.sys  (4,598 bytes)
CELL2_4600_Backup_20261016/HOME/PartLog/readme.txt  (65 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/MainModule.mod  (2,016 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP2208_SEAL.mod  (3,537 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP2316_JOURNAL.mod  (3,301 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP3350_SLEEVE.mod  (3,186 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP4102_ROD.mod  (4,814 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP4471_HUB.mod  (2,801 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP5120_LINER.mod  (3,004 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP6340_FLANGE.mod  (12,235 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP7715_PANEL.mod  (11,001 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP8090_BUSH.mod  (2,796 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/PROGMOD/SP_COUPON.mod  (1,976 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/SYSMOD/CellData.sys  (792 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK1/SYSMOD/SprayLib.sys  (4,598 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK2/PROGMOD/BgMon.mod  (577 bytes)
CELL2_4600_Backup_20261016/RAPID/TASK2/SYSMOD/BASE.sys  (585 bytes)
CELL2_4600_Backup_20261016/SYSPAR/EIO.cfg  (5,749 bytes)
CELL2_4600_Backup_20261016/SYSPAR/MMC.cfg  (405 bytes)
CELL2_4600_Backup_20261016/SYSPAR/MOC.cfg  (9,717 bytes)
CELL2_4600_Backup_20261016/SYSPAR/PROC.cfg  (141 bytes)
CELL2_4600_Backup_20261016/SYSPAR/SIO.cfg  (559 bytes)
CELL2_4600_Backup_20261016/SYSPAR/SYS.cfg  (769 bytes)
```

## Cell2\_backup\_register\_2026-10-16.xlsx

[Open the file](output/Cell2_backup_register_2026-10-16.xlsx) · Excel workbook, 40 KB

**Sheet: Start here**

| Cell 2 backup register |   |   |
|---|---|---|
| Where every file in the rebuilt Cell 2 backup came from, what was changed in it and why. Robot IRB 4600-40/2.55, serial 4600-107733. Work order WO-26-1183. |   |   |
| Backup | CELL2\_4600\_Backup\_20261016.zip, one folder of the same name, 30 files |   |
| Zip fingerprint (SHA-256) | d00ef32d7b078e55fa305590a7b608e8fd81e10d5ab1b86534289d64a136b286 |   |
| What it is | A rebuilt backup, put together October 16, 2026. It is NOT a save off the running robot. Cell 2 was last saved on September 18 and that stick was damaged. |   |
| How it was built | Start from the September 18 USB recovery, because it is the newest. Where a file there is missing, empty, cut off or scrambled, fill it from the July 22 backup of Cell 2, or from Cell 1 where the maintenance log says both cells run the same code. Then bring it forward to October 14 with what the … |   |
| Two parts are on hold | 4471: the fixture offset measured on August 28 was lost. The one in the file is older than the new table top plate.<br>6340: approved rev F was only ever on the robot and is lost. The file is rev E. Its last 15 points are wrong for the new clamp ring.<br>Both menu lines are switched off in … |   |
| One value is back to approved | 3350: the USB copy turns the table at 115 rpm, 90 m/min. The customer approved 75 m/min, plus or minus 5 %. The file is back at 95 rpm. See the 3350 sheet. |   |
| Before any customer part | QF-114 rule 7: Quality checks every one of these programs first, because none was loaded from the running robot. The QF-114 check sheet is laid out for that. |   |
| Put together by |   |   |
| Checked by Quality, date |   |   |
| Source | What it was used for | SHA-256 of the file as received |
| Cell2\_USB\_recovered\_2026-09-18.zip | Main source. Newest Cell 2 save. 29 files came back: 24 whole, 2 empty (SIO.cfg, SP4471), 2 cut off (MOC.cfg at 8,192 bytes, SP4102 at 4,096), 1 scrambled (SP7715). version.xml missing. | 8a71cf2c2623b381b0f973a16a2402c69caa2571e26b83425bc56dc64cb878c5 |
| Cell2\_backup\_2026-07-22.zip | Last complete Cell 2 backup. Used for what the stick lost. Older than the axis 5 motor, gun mount, table drive, top plate and duct. | 15fe8d83e851003f3e2af1a8b07e371094b26e44257c75fa1600aff9e3f9db63 |
| Cell2\_backup\_2026-03-06.zip | Not used. Same as July 22 except the 8090 cycle count and the nozzle hours. Its option list is out of date. | dffd07c519af6ade11c378cbb8dbec49753b6a598253a69363726280227ba31a |
| Cell1\_backup\_2026-10-16.zip | Used for SprayLib 3.2 and the end of SP4102 only. No Cell 1 positions, offsets, calibration or addresses were taken. | ca255fbd6e8d07c81085f488e2c4ab9a696d1638aa2167b9dfcfd7048482f703 |
| 2026-09-24\_Lewis\_5120\_rev\_E.eml | The 5120 rev E program, attached to the email. Approved as PBA-26-058. | 2ae64a635e8313e092b812368c1f125b8733dfb3340acd2979f55294fa295898 |
| Cell2\_pendant\_wobjTable\_2026-10-05.png | Table frame as set on October 5. | ab0698496cf63d5c368716163787a21e99624b3050b6b8e578f93b8e4432534d |
| SR-26-0417\_Ocotillo\_axis5\_motor.pdf | Motor calibration offsets as left August 11. | 9438a65ffdf6d4633b7639d4933f4507a45958c98f0626ef5578cddaa53220e2 |
| Maintenance\_log\_Cells\_1-2\_2026.xlsx | What changed on the robot and when. | d113c43df00f6a1bfb84909192bd281caa4c5eae841a0c91ccbc762e031e1cc2 |
| Shift\_log\_Cells\_1-2\_Sep-Oct.csv | Cycles in use, arc hours since the last nozzle, 3350 history. | 620c99556305110c1afed3e508c149b3b052a526552788d5b6c103662540f8b1 |
| Fixed\_Process\_Register\_QF-114.xlsx | Approved revs and limits, issue 31. | 143adde99c0ed2ced5db3dfb0b0d2e40f8bdf600f7fb734a0c153eef28b2fb44 |
| 2026-10-16\_Reed\_replacement\_cabinet.eml | Options on the rebuilt cabinet. EtherNet/IP is not among them. | b9381be2cb6abb13ec9b16098f99e576561e2b2626ff20980f8b1537c29ca178 |
| Sheet | What is on it |   |
| Files | All 30 files, source of each, changed or not, fingerprint |   |
| Changes | Every value changed or pieced in: old, new, based on |   |
| Log to backup | Each controller change since July 22 and where it sits. Fixture offsets |   |
| QF-114 check | Each program worked out against the approved limits |   |
| Nozzle hours | How 33.5 hours was added up |   |
| 3350 | The speed change and the sleeves sprayed since |   |
| Open points | What could not be recovered, what was assumed, who can settle it |   |
| Line by line | Every line that differs from the file it was built on |   |

**Sheet: Files**

| Files in the backup |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 30 files. "As recovered" means byte for byte the same as the source. The numbers in Changes refer to the Changes sheet. |   |   |   |   |   |   |
| File | Source | State | What to know | Changes | Bytes | SHA-256 |
| BACKINFO/backinfo.txt | USB Sep 18 | As recovered | Lists option 841-1 and no 3017. File list matches the folder. |   | 922 | f2c0aa233dd0da4769f5ff0de98fa55deede48c47ad74324574bf13d2f3ac382 |
| BACKINFO/program.id | USB Sep 18 | As recovered | Same as July 22. |   | 39 | ba5f62a3a23e9f4dd1657766911cfd76711f99cf13b3d00d1c4785e56d8fc812 |
| BACKINFO/system.guid | USB Sep 18 | As recovered | Same as July 22. The rebuilt cabinet has its own ID, so expect a question at restore. |   | 40 | 3b55fadb4b3a5da593beac399774f68abd7f794186d9cb67c002105998ef3de3 |
| BACKINFO/version.xml | Cell 2, July 22 | As in source | Missing from the stick. RobotWare 6.08.01 then and now. |   | 181 | fe33a7c9aaec5a2c2912e6cf3d9761f64324436a0e3a8caae304de372a097975 |
| HOME/Lib/CellData.sys | USB Sep 18 running copy | Changed | Made the same as the running copy. The HOME copy on the stick still had the July gun and table values, and SYS.cfg loads from HOME. | 1, 2, 3, 4 | 792 | 8a954a2a7cc9edbe8b51690eb74a7e303fdea431d8fa08546f8370bf3d4b0e9d |
| HOME/Lib/SprayLib.sys | Cell 1, Oct 16 + USB Sep 18 | Pieced | Same as the running copy. Log 09/30 says both copies went to 3.2. | 5, 6, 7 | 4598 | bb4362019846255dddd125a36b40387e64628cf27155e7ea52e2b9dca4df18d3 |
| HOME/PartLog/readme.txt | USB Sep 18 | As recovered | Same as July 22. parts.txt starts new at the first part. |   | 65 | 784ba2a4e3dc1b222a30db4327de1cb4b743b3175e30f4b62fcc0faef8d61f28 |
| RAPID/TASK1/PROGMOD/MainModule.mod | USB Sep 18 | Changed | 3017 already gone. Lines 5 and 7 put on hold. | 33, 34 | 2016 | 672af6f1be027516a98ab12c9ae7f5ae87118f1757c6de0ce582cddb7d4883ae |
| RAPID/TASK1/PROGMOD/SP2208\_SEAL.mod | USB Sep 18 | Changed | Rev C. Table frame only. | 15 | 3537 | d48495e6936ef31e3256fda5c7fb481477d20a33ee4da8d387e8f91071aad2e6 |
| RAPID/TASK1/PROGMOD/SP2316\_JOURNAL.mod | USB Sep 18 | Changed | Rev D. Table frame only. | 16 | 3301 | 317544c6dade707745701e2eddc80736be31e1e5da729745f0e077850648faaf |
| RAPID/TASK1/PROGMOD/SP3350\_SLEEVE.mod | USB Sep 18 | Changed | Rev B. Speed, traverse and cycles put back. Table frame. | 17, 25, 26, 27 | 3186 | 9638f34ace0be428549b794a01aa9be915baf831f5c1522d1386ba7de2522f7c |
| RAPID/TASK1/PROGMOD/SP4102\_ROD.mod | USB Sep 18 + Cell 1, Oct 16 | Pieced | Rev C. Stick copy stops at line 69. Lines 69 to 90 from Cell 1. The 68 lines before that match Cell 1 apart from the fixture line. Cell 2 offset kept. | 18, 28 | 4814 | c599d744fe878366495423b7d681c312e2ab466b55352c886145d6e7583fed9b |
| RAPID/TASK1/PROGMOD/SP4471\_HUB.mod | Cell 2, July 22 | Changed | Rev B. Empty on the stick. ON HOLD: fixture offset is out of date. | 19, 29 | 2801 | 07b4a71a21adcaa8c3069a417e1a7b3b4fb9cfe60ea0e452419e47fb8dc34a0f |
| RAPID/TASK1/PROGMOD/SP5120\_LINER.mod | Email 09/24 + USB Sep 18 | Pieced | Rev E as approved. Offline gun, table and fixture values taken out, Cell 2 fixture offset put in. | 20, 30, 31, 32 | 3004 | a8c4d828f047560d58afc61731e7316cb1e5961da44c56a97433c20108b62499 |
| RAPID/TASK1/PROGMOD/SP6340\_FLANGE.mod | USB Sep 18 | Changed | Rev E, table frame only. ON HOLD: rev F is the approved one and it is lost. | 21 | 12235 | 7788cd897f144983b33e79a1e7ca87dbca11acad7b697ee4080b6334749b7b6d |
| RAPID/TASK1/PROGMOD/SP7715\_PANEL.mod | Cell 2, July 22 + USB Sep 18 | Pieced | Rev A. 4,096 bytes of the stick copy are a piece of 6340. Body from July, fixture line from the stick. Everything readable on the stick matches July. | 22, 35 | 11001 | 76488963efe0a5717b211c316752ee9ab11f63a36a39fa0df2bf89ffe7d51571 |
| RAPID/TASK1/PROGMOD/SP8090\_BUSH.mod | USB Sep 18 | Changed | Rev B. Table frame only. | 23 | 2796 | 53a3af9824a93a59d7b81d5b765a720683071b56b166b9a7d7a448b3f5f7d8f1 |
| RAPID/TASK1/PROGMOD/SP\_COUPON.mod | USB Sep 18 | Changed | Rev A. Table frame only. | 24 | 1976 | 99f722a8be263e0fe0c1c10d0c7e39a3f1e1b30b646817ce7c5795ade63bf883 |
| RAPID/TASK1/SYSMOD/BASE.sys | USB Sep 18 | As recovered | Same in all four backups. |   | 585 | 384d63eb7695ec173d59fa55ff957c682045a7636483e5390c4ea2220ab0ce66 |
| RAPID/TASK1/SYSMOD/CellData.sys | USB Sep 18 | Changed | Gun from the stick, table from the photo, nozzle hours added up. | 2, 3 | 792 | 8a954a2a7cc9edbe8b51690eb74a7e303fdea431d8fa08546f8370bf3d4b0e9d |
| RAPID/TASK1/SYSMOD/SprayLib.sys | Cell 1, Oct 16 + USB Sep 18 | Pieced | Rev 3.2 from Cell 1. The block marked "this cell" from Cell 2. | 5, 6 | 4598 | bb4362019846255dddd125a36b40387e64628cf27155e7ea52e2b9dca4df18d3 |
| RAPID/TASK2/PROGMOD/BgMon.mod | USB Sep 18 | As recovered | Same in all four backups. |   | 577 | 1bed462606a0509c4cf4b7e5127465fad4769f406056ad305e48bc286fbe1604 |
| RAPID/TASK2/SYSMOD/BASE.sys | USB Sep 18 | As recovered | Same in all four backups. |   | 585 | 384d63eb7695ec173d59fa55ff957c682045a7636483e5390c4ea2220ab0ce66 |
| SYSPAR/EIO.cfg | USB Sep 18 | Changed | Has the EtherNet/IP table drive. Hood flow input put back the right way. | 8 | 5749 | 8a42ca1229934663edc7bbf133ef2761cb39a50494b74387e33e596d537595b9 |
| SYSPAR/MMC.cfg | USB Sep 18 | As recovered | Same in all four backups. |   | 405 | 242c02af66c210300423ed9276d1bb43ccb369a84e1f25ec1e35156a23430bc8 |
| SYSPAR/MOC.cfg | USB Sep 18 + Cell 2, July 22 | Pieced | Stick copy stops at the axis 5 calibration line. Rest from July, axes 5 and 6 from the service report. | 9, 10, 11 | 9717 | 056157add05d8fbd8e3fc3425240dd7d92f92d797e95fb0d7a31562f3285ac70 |
| SYSPAR/PROC.cfg | USB Sep 18 | As recovered | Same in all four backups. |   | 141 | e952d0e1f463cb1e19637ac8847e976af2bce87c75a95317214bf2fb116785fb |
| SYSPAR/SIO.cfg | Cell 2, July 22 | Changed | Empty on the stick. Cell 2 shop network from July, WAN port for the table drive added. | 12, 13 | 559 | 0648aa09f12c5a7f92d2996f5687ee24b12cf82d058a895a152c3f8683943908 |
| SYSPAR/SYS.cfg | USB Sep 18 | As recovered | Same in all four backups. |   | 769 | 8f2315b0f26ccb83c7e8567458d1b3b63a74d84d6928e438580cf5ef5c9230f8 |
| system.xml | USB Sep 18 | As recovered | Seven options with 841-1 EtherNet/IP. |   | 465 | 6bcb1fa6752107298a2da4b35686d9c6e3dcaa81b437d1a0d23984b40ead349b |

**Sheet: Changes**

| What was changed or pieced in |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Old value is what the starting file had. Positions are in mm, rotations are quaternions, calibration offsets are radians. |   |   |   |   |   |   |
| No. | File | What | Old value | New value | Based on | July 22 value, for reference |
| 1 | HOME/Lib/CellData.sys | Gun tool centre point tGunF4 | \[-2.4,0.9,312.6\] | \[-1.7,1.6,318.2\] | Log 08/20 Nathan: retaught on the new mount. Value from the running copy on the stick. Log 10/05 Earl: checked inside 0.5, left alone. | \[-2.4,0.9,312.6\] |
| 2 | CellData.sys, running copy and HOME | Table frame wobjTable | Running: \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\]<br>HOME: \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Photo of the pendant, 10/05. Log 10/05 Earl: table reset after shimming. Read off the photo at full size, position and rotation. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 3 | CellData.sys, running copy and HOME | Nozzle hours nNozzleHrs | Running: 6.2<br>HOME: 0 | 33.5 | Shift log: new nozzle and counter zeroed 10/02 days. Cell 2 arc hours added from there to 10/14 nights. Sheet Nozzle hours. | 14.2 running, 0 HOME |
| 4 | HOME/Lib/CellData.sys | Whole file | Gun and table values from before August | Same as the running copy | SYS.cfg loads CellData and SprayLib from HOME/Lib. With the old copy there, a RAPID reset would put the gun 5.7 mm and the table 11 mm out. Cell 1 keeps its two copies alike apart from the hour counter. Here the counter matches too, so the hours cannot drop to 0. | Same as old |
| 5 | SprayLib.sys, running copy and HOME | Library version and body | 3.1 | 3.2 | Log 09/30 Nathan: 3.2 on both robots, running copy and HOME. Taken from Cell 1. 5120 rev E needs it. | 3.1 |
| 6 | SprayLib.sys, running copy and HOME | "This cell" block: table direction, park, nozzle change | Cell 1 file: 1 / axis 1 at 118 / axis 1 at 106 | -1 / axis 1 at -62 / axis 1 at -88 | Log 08/27: new table motor runs the other way. Log 09/02: park and nozzle spots moved to the left, clear of the duct. Values from the running copy on the stick. | 1 / 112 / 104 |
| 7 | HOME/Lib/SprayLib.sys | Same block in the HOME copy | 1 / axis 1 at 112 / axis 1 at 104 | -1 / -62 / -88 | Same as 6. The HOME copy on the stick still had the old block and would have parked the arm toward the duct. | 1 / 112 / 104 |
| 8 | SYSPAR/EIO.cfg | Hood flow input diHoodFlowOK | -Invert set | No -Invert | Log 09/17 Earl: flipped to finish the rods. Log 09/23: new switch, same type, flipped back. The stick was saved between the two. BgMon says 1 means air moving. | No -Invert |
| 9 | SYSPAR/MOC.cfg | Axis 5 motor calibration offset | Cut off on the stick. July: 2.2874 | 5.7316 | SR-26-0417, as left. New motor 08/11. | 2.2874 |
| 10 | SYSPAR/MOC.cfg | Axis 6 motor calibration offset | Cut off on the stick. July: 4.6609 | 4.6652 | SR-26-0417, as left. Calibrated after axis 5. | 4.6609 |
| 11 | SYSPAR/MOC.cfg | End of the file: axes 5 and 6, ROBOT, serial number, SUPERVISION | Missing on the stick | From July 22 | No log entry touches these. Axes 1 to 4 read the same on the stick, in July and in the service report. The axis 1 upper limit of 1.65806 rad (95 degrees) is in the part that survived. | 3.14159 rad on axis 1 |
| 12 | SYSPAR/SIO.cfg | Whole file | Empty on the stick | From July 22: Cell 2 share, shop address 192.168.20.12 | No log entry changes the shop network. Cell 1 has its own address and was not used. | Same as new |
| 13 | SYSPAR/SIO.cfg | WAN port for the table drive | Not in July, drive came later | TABLE\_NET, WAN, 192.168.10.12, 255.255.255.0 | Log 08/27 Daniel. The address is from the log. The entry name TABLE\_NET was picked for this backup. Read it back on the controller after restore. | None |
| 14 | BACKINFO/version.xml | Whole file | Missing on the stick | From July 22 | RobotWare 6.08.01 on both the July and the September lists. | Same as new |
| 15 | SP2208\_SEAL.mod | Table frame inside wo2208 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo2208 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 16 | SP2316\_JOURNAL.mod | Table frame inside wo2316 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo2316 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 17 | SP3350\_SLEEVE.mod | Table frame inside wo3350 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo3350 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 18 | SP4102\_ROD.mod | Table frame inside wo4102 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo4102 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 19 | SP4471\_HUB.mod | Table frame inside wo4471 | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] (July) | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo4471 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 20 | SP5120\_LINER.mod | Table frame inside wo5120 | \[1480,0,640\] \[1,0,0,0\] (offline station) | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo5120 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 21 | SP6340\_FLANGE.mod | Table frame inside wo6340 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo6340 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 22 | SP7715\_PANEL.mod | Table frame inside wo7715 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo7715 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 23 | SP8090\_BUSH.mod | Table frame inside wo8090 | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in wo8090 right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 24 | SP\_COUPON.mod | Table frame inside woCOUP | \[1480.42,-37.65,652.31\] \[0.999998,0.000655,-0.001207,0.001695\] | \[1480.97,-37.21,651.88\] \[0.999998,0.000214,-0.000391,0.001688\] | Same photo as 2. Each program copies wobjTable into this at its first line, so it does not change how the part runs. It keeps jogging in woCOUP right before the first run. | \[1479.86,-38.12,640.55\] \[0.999996,0.000812,-0.001934,0.001702\] |
| 25 | SP3350\_SLEEVE.mod | Table speed nRpm | 115 (90.3 m/min) | 95 (74.6 m/min) | QF-114: 75 m/min, plus or minus 5 %, so 71.3 to 78.8. No approval and no log entry for 115. Rule 2. | 95 |
| 26 | SP3350\_SLEEVE.mod | Traverse nTrav | 7.7 | 6.3 | Goes with 95 rpm to keep the 4 mm/rev pitch. 6.3 is the July value. | 6.3 |
| 27 | SP3350\_SLEEVE.mod | Cycles nCycles | 14 | 12 | 12 was in use with 95 rpm up to 09/15. 14 came in with the faster speed. At 95 rpm, 14 cycles would lay about 17 % more than 12. Allowed range is 10 to 16, so the operator may move it after a thickness check. | 12 |
| 28 | SP4102\_ROD.mod | Lines 69 to 90: end of the eyelet pass, gun off, cool down, park, touch-up routine | Cut off on the stick after line 69 starts | From Cell 1, rev C | QF-114: same program on both cells. Log 08/18: rev C loaded on both. Cell 1 fixture offset was not taken. | Rev B, no eyelet pass |
| 29 | SP4471\_HUB.mod | Whole program | Empty on the stick | From July 22, rev B | QF-114: rev B approved 09/24/2024. No log entry for a later change. Fixture offset \[0.53,0.11,76.2\] is from before the top plate. The August 28 value is lost, so the part is on hold. | Same as new |
| 30 | SP5120\_LINER.mod | Fixture offset wo5120 | \[0,0,187\] (offline station) | \[0.44,-0.16,186.4\] \[1,-0.00006,0.00008,-0.0002\] | Log 08/28: indicated on the new top plate. Log 09/30: same fixture as rev D. Value from rev D on the stick. Log 10/05: offsets not touched. | \[0.15,0.22,187.1\] |
| 31 | SP5120\_LINER.mod | Second copies of tGunF4 and wobjTable | In the file with offline values: gun \[0,0,310\], table \[1480,0,640\] | Taken out | They belong in CellData. Two copies of one name give a load error, and the offline gun is 8 mm short. | Not in the file |
| 32 | SP5120\_LINER.mod | Test routine main() | In the file | Taken out | MainModule has the main(). A second one clashes. No path point, speed or cycle in rev E was touched. Cycles 9 as in the shift log. | Not in the file |
| 33 | MainModule.mod | Menu 5, 4471 fan hub | Runs rSP4471 | Shows ON HOLD and goes back to the menu | Decided for this backup. Stops a night shift spraying with an offset nobody has measured. To free it: indicate the fixture, type the offset into wo4471, delete the TPWrite and WaitTime lines, take the ! off rSP4471. | Runs rSP4471 |
| 34 | MainModule.mod | Menu 7, 6340 flange | Runs rSP6340 | Shows ON HOLD and goes back to the menu | Decided for this backup. Rev E is not approved and its rim points leave the gun about 22 mm too close to the new ring. To free it: load approved rev F, then as in 33. | Runs rSP6340 |
| 35 | SP7715\_PANEL.mod | Fixture offset wo7715 | July body: \[-412.6,-305.2,58.4\] | \[-411.9,-306.1,57.7\] \[0.999998,0.00057,-0.00076,0.0019\] | Log 08/28: indicated on the new top plate. That line is readable on the stick. | \[-412.6,-305.2,58.4\] |

**Sheet: Log to backup**

| From July 22 to October 15 |   |   |   |   |
|---|---|---|---|---|
| Every Cell 2 log entry since the last complete backup that changed what is in the controller, and where it now sits. |   |   |   |   |
| Log date | What was done | Where it is in the backup | Source or remark | Result |
| 2026-08-05 | 3017 off the robot and the menu | No SP3017 file, no menu line | On the stick already. QF-114: withdrawn 08/04 | In |
| 2026-08-11 | Axis 5 motor replaced, axes 5 and 6 calibrated | MOC.cfg, axis 5 5.7316, axis 6 4.6652 | SR-26-0417. Check against the label on the robot base | In |
| 2026-08-18 | 4102 rev C loaded, both cells | SP4102\_ROD.mod rev C | Stick plus Cell 1 | In |
| 2026-08-20 | Gun point retaught on the new mount | CellData tGunF4 \[-1.7,1.6,318.2\] | Stick. The mount itself was changed 08/19 | In |
| 2026-08-24 | 2316 rev D loaded | SP2316\_JOURNAL.mod rev D, standoff 115, relief 11 | Stick. Approved 08/26 | In |
| 2026-08-27 | New table motor, plate and EtherNet/IP drive. Option key added | EIO.cfg TABLE\_VFD 192.168.10.42. SIO.cfg WAN 192.168.10.12. SprayLib direction -1. Option 841-1 in backinfo and system.xml | Stick, plus the log for the WAN address. SR-26-0433 was not among the files received | In |
| 2026-08-28 | Table frame reset, every fixture indicated | Fixture offsets in eight part programs and the coupon ring | Stick. The table frame was replaced again 10/05 | In, 4471 lost |
| 2026-09-02 | New duct. Park and nozzle spots moved, axis 1 upper limit pulled in | SprayLib jtPark -62, jtNozzle -88. MOC.cfg axis 1 upper 1.65806 rad, 95 degrees | Stick | In |
| 2026-09-17 | Hood flow input flipped | Not carried | Was on the stick. Undone 09/23 | Left out |
| 2026-09-23 | New flow switch, input flipped back | EIO.cfg, no -Invert | Test it with the damper, see the restore sheet | In |
| 2026-09-30 | SprayLib 3.2, both copies. 5120 rev E | SprayLib.sys twice, SP5120\_LINER.mod | Cell 1 and the 09/24 email | In |
| 2026-10-05 | Table shimmed, wobjTable reset. Gun checked | CellData wobjTable | Pendant photo | In |
| 2026-10-08 | 6340 new clamp ring, p300 to p440 walked out, rev F | Not in the backup | Only copy was on the robot. File is rev E, on hold | LOST |
|   | Not in the log: 3350 table speed 95 to 115, traverse 6.3 to 7.7, cycles 12 to 14 | Put back to 95, 6.3 and 12 | On the stick. Outside the approved speed | Put back |
|   | Not in the log: 8090 table speed 138 to 141, traverse 9.2 to 9.4 | Kept at 141 and 9.4 | On the stick. 67.3 m/min and 4.0 mm/rev are inside QF-114 | Kept |
|   | Not in the log: cycles, 2208 from 10 to 11 and 8090 from 8 to 9 | Kept at 11 and 9 | Stick and shift log agree. Inside QF-114 | Kept |
| Fixture offsets, before and after they were indicated on the new top plate 08/28 |   |   |   |   |
| Part | July 22 | In this backup | Source | Result |
| 2208 | \[\[0.12,-0.31,84.6\],\[1,0.00012,-0.00016,0.0004\]\] | \[\[0.27,-0.08,84.2\],\[1,-0.00009,0.00012,-0.0003\]\] | Stick | In |
| 2316 | \[\[-0.22,0.18,142.3\],\[1,-0.00006,0.00008,-0.0002\]\] | \[\[-0.05,0.33,141.7\],\[1,0.00015,-0.0002,0.0005\]\] | Stick | In |
| 3350 | \[\[0.36,-0.14,118.5\],\[1,0.00021,-0.00028,0.0007\]\] | \[\[-0.19,0.42,117.9\],\[1,0.00006,-0.00008,0.0002\]\] | Stick | In |
| 4102 | \[\[-0.08,0.25,203.4\],\[1,0.00003,-0.00004,0.0001\]\] | \[\[0.31,-0.27,202.8\],\[1,-0.00018,0.00024,-0.0006\]\] | Stick | In |
| 4471 | \[\[0.53,0.11,76.2\],\[1,-0.00015,0.0002,-0.0005\]\] | \[\[0.53,0.11,76.2\],\[1,-0.00015,0.0002,-0.0005\]\] | July. The 08/28 value is lost. On hold | Lost |
| 5120 | \[\[0.15,0.22,187.1\],\[1,0.00018,-0.00024,0.0006\]\] | \[\[0.44,-0.16,186.4\],\[1,-0.00006,0.00008,-0.0002\]\] | Stick | In |
| 6340 | \[\[-0.34,-0.12,131.7\],\[1,0.00006,-0.00008,0.0002\]\] | \[\[0.09,0.38,131.2\],\[1,0.00024,-0.00032,0.0008\]\] | Stick | In |
| 7715 | \[\[-412.6,-305.2,58.4\],\[0.999999,0.00033,-0.00044,0.0011\]\] | \[\[-411.9,-306.1,57.7\],\[0.999998,0.00057,-0.00076,0.0019\]\] | Stick | In |
| 8090 | \[\[0.06,0.19,91.8\],\[1,-0.00012,0.00016,-0.0004\]\] | \[\[-0.28,-0.21,91.1\],\[1,0.00009,-0.00012,0.0003\]\] | Stick | In |
| Coupon | \[\[0.2,0.1,110\],\[1,0,0,0\]\] | \[\[0.1,-0.3,109.3\],\[1,0.00003,-0.00004,0.0001\]\] | Stick | In |

**Sheet: QF-114 check**

| Each program against QF-114 issue 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out from the values in the backup files. White cells are read from the files or the register, the rest are formulas. This is to help Quality with the rule 7 check. It does not replace it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program | Rev in file | Rev approved | Dia, mm | Table, rpm | Trav, mm/s | Speed, m/min | Speed approved | Speed OK | Pitch, mm/rev | Pitch approved | Pitch OK | Stand-off | Stand-off approved | Stand-off OK | Cycles in file |
| SP2208\_SEAL | C | C | 182 | 105 | 8.7 | 60 | 60 | yes | 4.97 | 5 | yes | 100 | 100 | yes | 11 |
| SP2316\_JOURNAL | D | D | 127 | 175 | 13.1 | 69.8 | 70 | yes | 4.49 | 4.5 | yes | 115 | 115 | yes | 16 |
| SP3350\_SLEEVE | B | B | 250 | 95 | 6.3 | 74.6 | 75 | yes | 3.98 | 4 | yes | 120 | 120 | yes | 12 |
| SP4102\_ROD | C | C | 88.9 | 233 | 15.5 | 65.1 | 65 | yes | 3.99 | 4 | yes | 125 | 125 | yes | 14 |
| SP4471\_HUB | B | B | 310 | 70 | 7 | 68.2 | 68 | yes | 6 | 6 | yes | 110 | 110 | yes | 11 |
| SP5120\_LINER | E | E | 205 | 112 | 9.3 | 72.1 | 72 | yes | 4.98 | 5 | yes | 115 | 115 | yes | 9 |
| SP6340\_FLANGE | E | F | 415 | 48 | 4 | 62.6 | 62 | yes | 5 | 5 | yes | 105 | 105 | yes | 10 |
| SP7715\_PANEL | A | A | flat | still | 750 | 750 | 750 | yes | 5 | 5 | yes | 130 | 130 | yes | 6 |
| SP8090\_BUSH | B | B | 152 | 141 | 9.4 | 67.3 | 66 | yes | 4 | 4 | yes | 115 | 115 | yes | 9 |
| SP3350 as found on the stick | B | B | 250 | 115 | 7.7 | 90.3 | 75 | NO | 4.02 | 4 | yes | 120 | 120 | yes | 14 |
| Gun angle: turned parts spray square to the surface, the taught points are unchanged from the approved revs. 6340 runs 85 degrees at the fillet in rev E and was not judged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The coupon ring is not held on QF-114 (rule 8). 3017 is withdrawn and is not in the backup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checked by Quality, date: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Nozzle hours**

| Arc hours on the nozzle and electrode in the gun |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cell 2 lines of the shift log from October 2 days, when the new set went in and the counter was zeroed, to the stop on October 15 at 05:20. |   |   |   |   |   |   |
| Date | Shift | Program | Parts | Cycles | Arc hours | Shift note |
| 2026-10-02 | D | SP5120 | 6 | 9 | 1.2 | New nozzle and electrode at start, counter zeroed |
| 2026-10-02 | D | SP2316 | 2 | 16 | 0.7 |   |
| 2026-10-02 | N | SP3350 | 6 | 14 | 2 |   |
| 2026-10-03 | D | SP4102 | 2 | 14 | 1.2 | Saturday half shift |
| 2026-10-05 | D | SP8090 | 5 | 9 | 0.8 | Down till 11 for table shimming |
| 2026-10-05 | N | SP3350 | 6 | 14 | 2 |   |
| 2026-10-06 | D | SP4471 | 5 | 11 | 1.1 |   |
| 2026-10-06 | D | SP2316 | 3 | 16 | 0.9 |   |
| 2026-10-06 | N | SP3350 | 5 | 14 | 1.7 |   |
| 2026-10-07 | D | SP7715 | 4 | 6 | 1.9 |   |
| 2026-10-07 | N | SP4102 | 4 | 14 | 2.4 |   |
| 2026-10-08 | D | SP8090 | 3 | 9 | 0.4 | Nathan on the robot most of the day with 6340 |
| 2026-10-08 | N | SP5120 | 9 | 9 | 1.8 |   |
| 2026-10-09 | D | SP2208 | 7 | 11 | 1.5 |   |
| 2026-10-09 | N | SP3350 | 7 | 14 | 2.4 |   |
| 2026-10-12 | D | SP6340 | 4 | 10 | 1.9 | 6340 first run on rev F, new clamp ring |
| 2026-10-12 | N | SP6340 | 4 | 10 | 2 |   |
| 2026-10-13 | D | SP2316 | 4 | 16 | 1.3 |   |
| 2026-10-13 | D | SP8090 | 4 | 9 | 0.6 |   |
| 2026-10-13 | N | SP3350 | 5 | 14 | 1.6 |   |
| 2026-10-13 | N | SP2208 | 3 | 11 | 0.6 |   |
| 2026-10-14 | D | SP5120 | 8 | 9 | 1.4 |   |
| 2026-10-14 | N | SP3350 | 6 | 14 | 2.1 | Cell quit 0520 between parts, robot parked. Pendant blank. Called Earl |
| Total, put in nNozzleHrs |   |   |   |   | 33.5 |   |
| Change at (QF-114 rule 6) |   |   |   |   | 40 |   |
| Left |   |   |   |   | 6.5 |   |
| Arc hours for one 4102 rod, from 16 rods since 09/17 |   |   |   |   | 0.62 |   |
| Rods left before 40 hours |   |   |   |   | 10 |   |
| Check on the method: from the new nozzle on 09/17 to the save on 09/18, the log gives 1.9 + 1.3 + 1.1 + 1.3 + 0.6 = 6.2. The counter on the stick reads 6.2. |   |   |   |   |   |   |
| Treat 33.5 as the least it can be. Spraying for the 6340 rev F coupons on 10/08 is not a line in the shift log. |   |   |   |   |   |   |
| The last two sets came out at about 22.6 hours (09/25, nozzle spitting) and 17.9 hours (10/02). |   |   |   |   |   |   |

**Sheet: 3350**

| 3350 sleeves sprayed since the speed change |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The stick, saved September 18, has 3350 at 115 rpm. That is 90 m/min on a 250 mm sleeve. CTR-25-019 approves 75, plus or minus 5 %. Nobody logged the change. |   |   |   |   |   |   |   |   |
| Date | Shift | Cell | Job | Parts | Cycles | Arc hours | Speed change | Shift note |
| 2026-09-14 | D | Cell 2 | J26-4400 | 4 | 12 | 1.3 | Before, 12 cycles |   |
| 2026-09-14 | N | Cell 2 | J26-4400 | 5 | 12 | 1.6 | Before, 12 cycles |   |
| 2026-09-15 | N | Cell 2 | J26-4400 | 5 | 12 | 1.7 | Before, 12 cycles |   |
| 2026-09-16 | N | Cell 2 | J26-4400 | 7 | 14 | 2.4 | After, 14 cycles | 3350 not stopping on the part hot light any more, two more a shift than we were getting |
| 2026-09-17 | N | Cell 2 | J26-4400 | 3 | 14 | 1.1 | After, 14 cycles |   |
| 2026-09-18 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-09-21 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-09-23 | N | Cell 2 | J26-4400 | 5 | 14 | 1.6 | After, 14 cycles |   |
| 2026-09-25 | D | Cell 2 | J26-4400 | 4 | 14 | 1.4 | After, 14 cycles | Nozzle spitting. New nozzle and electrode at start, counter zeroed |
| 2026-09-25 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-09-29 | N | Cell 2 | J26-4400 | 6 | 14 | 2.2 | After, 14 cycles |   |
| 2026-10-01 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-10-02 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-10-05 | N | Cell 2 | J26-4400 | 6 | 14 | 2 | After, 14 cycles |   |
| 2026-10-06 | N | Cell 2 | J26-4400 | 5 | 14 | 1.7 | After, 14 cycles |   |
| 2026-10-09 | N | Cell 2 | J26-4400 | 7 | 14 | 2.4 | After, 14 cycles |   |
| 2026-10-13 | N | Cell 2 | J26-4400 | 5 | 14 | 1.6 | After, 14 cycles |   |
| 2026-10-14 | N | Cell 2 | J26-4400 | 6 | 14 | 2.1 | After, 14 cycles | Cell quit 0520 between parts, robot parked. Pendant blank. Called Earl |
| Sleeves since the change |   |   |   | 84 |   |   |   |   |
| When it changed: between 07/22 and 09/18. Most likely nights on 09/16, when the cycles went from 12 to 14 and the note says the part hot light had stopped holding it up. |   |   |   |   |   |   |   |   |
| Whether it stayed at 115 to 10/14 cannot be proved. Cycles stayed at 14 and no log entry puts it back, so count all of them until Quality says otherwise. |   |   |   |   |   |   |   |   |
| QF-114 says the customer holds the bond data for this part. Whether these sleeves are good is for Quality and the customer to settle. |   |   |   |   |   |   |   |   |
| At 95 rpm the table turns slower under the gun, so expect the part hot pauses back and about 5 sleeves a shift instead of 6 or 7. |   |   |   |   |   |   |   |   |

**Sheet: Open points**

| What is not known, what was assumed |   |   |   |   |
|---|---|---|---|---|
| No lost value was guessed. Where one is missing, the part is on hold or the check is on the restore sheet. |   |   |   |   |
| No. | Point | What is known | What settles it | Who |
| 1 | Option 841-1 EtherNet/IP | Not on the rebuilt cabinet. Daniel took the list from the March backup. Without it the table drive does not come up and the spray programs cannot run. | Add it before the cabinet leaves Tempe, Saturday 3 PM. | Julie, Daniel |
| 2 | 6340 rev F points p300 to p440 | Lost with the controller. They cannot be worked out from rev E: the log says walked out and respaced, not shifted. | Ask Nathan and Emma for any copy: laptop, printout, the PBA-26-063 package. If none, reteach, coupons, approval. | Nathan, Emma |
| 3 | 4471 fixture offset after 08/28 | Lost. July value is in the file. The other fixtures moved up to 0.9 mm sideways and 0.4 to 0.7 mm down that day, so the July value is close but not measured. | Ask Nathan if he wrote it down on 08/28. If not, Earl indicates the fixture and logs it (QF-114 rule 5). | Earl, Nathan |
| 4 | 3350 sleeves since 09/16 | See the 3350 sheet. | Quality decides, and what to tell the customer. | Emma |
| 5 | WAN port entry in SIO.cfg | Address from the log. How it was stored on the old controller is not known. The stick copy of SIO.cfg is empty. | Read it back after restore. Type it in if it is not there. | Daniel |
| 6 | End of MOC.cfg | From July for everything after axis 4 calibration. No log entry suggests a change. | The offset table and the park position check on the restore sheet cover axes 5 and 6. | Daniel |
| 7 | SprayLib 3.2 on Cell 2 | Taken from Cell 1. Assumes Nathan put the same library on both and kept the Cell 2 block, which 5120 rev E running here since 09/30 supports. | Nathan can confirm in a minute. | Nathan |
| 8 | Changes after 09/18 that nobody logged | Cannot be ruled out. Cycle counts in the shift log match the files for every part up to 10/14, except the 3350 change made on purpose. | First piece check on each part. | Earl, Emma |
| 9 | Nozzle hours | 33.5 is the least it can be. See Nozzle hours. | Fit a new set Monday while the gun is cold and zero the counter. | Earl |
| 10 | parts.txt for the week of 10/12 | Lost. It was cleared every Monday. | Shift log and travelers cover those days. | None |
| 11 | Testing | The files were checked here for layout, matching names, balanced routines, single declarations, device references and line endings. They were not loaded on a controller or in RobotStudio. | Monday, on the cabinet. | Daniel |

**Sheet: Line by line**

| Every line that differs from the file it was built on |   |   |   |   |
|---|---|---|---|---|
| Made by comparing the files. For 4102, 7715 and MOC.cfg the starting file is the one most lines came from. HOME/Lib copies are the same as the SYSMOD copies and are not repeated. |   |   |   |   |
| File | Starting file | Line in backup | In the starting file | In the backup |
| SprayLib.sys | Cell 1, Oct 16 | 11 | CONST num nTableDir:=1; | CONST num nTableDir:=-1; |
| SprayLib.sys | Cell 1, Oct 16 | 12 | CONST jointtarget jtPark:=\[\[118,-35,22,0,48,0\],\[9E9,9E9,9E9,9E9,9E9,9E9\]\]; | CONST jointtarget jtPark:=\[\[-62,-35,22,0,48,0\],\[9E9,9E9,9E9,9E9,9E9,9E9\]\]; |
| SprayLib.sys | Cell 1, Oct 16 | 13 | CONST jointtarget jtNozzle:=\[\[106,12,15,0,60,0\],\[9E9,9E9,9E9,9E9,9E9,9E9\]\]; | CONST jointtarget jtNozzle:=\[\[-88,12,15,0,60,0\],\[9E9,9E9,9E9,9E9,9E9,9E9\]\]; |
| CellData.sys | USB Sep 18 | 10 | PERS wobjdata wobjTable:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[0,0,0\],\[1,0,0,0\]\]\]; | PERS wobjdata wobjTable:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0,0,0\],\[1,0,0,0\]\]\]; |
| CellData.sys | USB Sep 18 | 12 | PERS num nNozzleHrs:=6.2; | PERS num nNozzleHrs:=33.5; |
| MainModule.mod | USB Sep 18 | 23 | TPWrite " 5  4471 fan hub"; | TPWrite " 5  4471 fan hub         ON HOLD"; |
| MainModule.mod | USB Sep 18 | 25 | TPWrite " 7  6340 exhaust flange"; | TPWrite " 7  6340 exhaust flange  ON HOLD"; |
| MainModule.mod | USB Sep 18 | 40 | rSP4471; | ! HOLD 2026-10-16. Offset in wo4471 is from before the new top plate. |
| MainModule.mod | USB Sep 18 | 41 | (no line) | ! Indicate the fixture, then delete the two lines below and free the call |
| MainModule.mod | USB Sep 18 | 42 | (no line) | TPWrite "4471 ON HOLD. Indicate fixture first"; |
| MainModule.mod | USB Sep 18 | 43 | (no line) | WaitTime 5; |
| MainModule.mod | USB Sep 18 | 44 | (no line) | !rSP4471; |
| MainModule.mod | USB Sep 18 | 48 | rSP6340; | ! HOLD 2026-10-16. This is rev E, rev F is approved. Rim points wrong for |
| MainModule.mod | USB Sep 18 | 49 | (no line) | ! new clamp ring. Load rev F, then delete the two lines below, free the call |
| MainModule.mod | USB Sep 18 | 50 | (no line) | TPWrite "6340 ON HOLD. Rev E, needs rev F"; |
| MainModule.mod | USB Sep 18 | 51 | (no line) | WaitTime 5; |
| MainModule.mod | USB Sep 18 | 52 | (no line) | !rSP6340; |
| SP2208\_SEAL.mod | USB Sep 18 | 12 | PERS wobjdata wo2208:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[0.27,-0.08,84.2\],\[1,-0.00009,0.00012,-0.0003\]\]\]; | PERS wobjdata wo2208:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0.27,-0.08,84.2\],\[1,-0.00009,0.00012,-0.0003\]\]\]; |
| SP2316\_JOURNAL.mod | USB Sep 18 | 13 | PERS wobjdata wo2316:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[-0.05,0.33,141.7\],\[1,0.00015,-0.0002,0.0005\]\]\]; | PERS wobjdata wo2316:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[-0.05,0.33,141.7\],\[1,0.00015,-0.0002,0.0005\]\]\]; |
| SP3350\_SLEEVE.mod | USB Sep 18 | 11 | PERS wobjdata wo3350:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[-0.19,0.42,117.9\],\[1,0.00006,-0.00008,0.0002\]\]\]; | PERS wobjdata wo3350:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[-0.19,0.42,117.9\],\[1,0.00006,-0.00008,0.0002\]\]\]; |
| SP3350\_SLEEVE.mod | USB Sep 18 | 13 | LOCAL PERS num nRpm:=115; | LOCAL PERS num nRpm:=95; |
| SP3350\_SLEEVE.mod | USB Sep 18 | 14 | LOCAL PERS num nTrav:=7.7; | LOCAL PERS num nTrav:=6.3; |
| SP3350\_SLEEVE.mod | USB Sep 18 | 16 | LOCAL PERS num nCycles:=14; | LOCAL PERS num nCycles:=12; |
| SP4102\_ROD.mod | USB Sep 18 | 12 | PERS wobjdata wo4102:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[0.31,-0.27,202.8\],\[1,-0.00018,0.00024,-0.0006\]\]\]; | PERS wobjdata wo4102:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0.31,-0.27,202.8\],\[1,-0.00018,0.00024,-0.0006\]\]\]; |
| SP4102\_ROD.mod | USB Sep 18 | 69 | rSprayCyl pEye,nLenEye,nCycles,nRpm,nTrav,nSta | rSprayCyl pEye,nLenEye,nCycles,nRpm,nTrav,nStandoff,wo4102; |
| SP4102\_ROD.mod | USB Sep 18 | 70 | (no line) | rGunOff; |
| SP4102\_ROD.mod | USB Sep 18 | 71 | (no line) | MoveL pAir3,vAir,z50,tGunF4\\WObj:=wo4102; |
| SP4102\_ROD.mod | USB Sep 18 | 72 | (no line) | rCoolDown 180; |
| SP4102\_ROD.mod | USB Sep 18 | 73 | (no line) | MoveJ pAir1,vAir,z50,tGunF4\\WObj:=wo4102; |
| SP4102\_ROD.mod | USB Sep 18 | 74 | (no line) | MoveAbsJ jtPark,vAir,fine,tGunF4; |
| SP4102\_ROD.mod | USB Sep 18 | 75 | (no line) | rTableOff; |
| SP4102\_ROD.mod | USB Sep 18 | 76 | (no line) | rLogPart "SP4102",nCycles; |
| SP4102\_ROD.mod | USB Sep 18 | 77 | (no line) | ENDPROC |
| SP4102\_ROD.mod | USB Sep 18 | 78 | (no line) | (blank) |
| SP4102\_ROD.mod | USB Sep 18 | 79 | (no line) | ! extra passes on one land after a thickness check, operator picks count |
| SP4102\_ROD.mod | USB Sep 18 | 80 | (no line) | PROC rSP4102\_Touch(num nExtra) |
| SP4102\_ROD.mod | USB Sep 18 | 81 | (no line) | rCheckStart "SP4102","C",nPreheatC; |
| SP4102\_ROD.mod | USB Sep 18 | 82 | (no line) | wo4102.uframe:=wobjTable.uframe; |
| SP4102\_ROD.mod | USB Sep 18 | 83 | (no line) | MoveJ pAir1,vAir,z50,tGunF4\\WObj:=wo4102; |
| SP4102\_ROD.mod | USB Sep 18 | 84 | (no line) | rGunOn nRpm; |
| SP4102\_ROD.mod | USB Sep 18 | 85 | (no line) | rSprayCyl pZ1,nLenZ1,nExtra,nRpm,nTrav,nStandoff,wo4102; |
| SP4102\_ROD.mod | USB Sep 18 | 86 | (no line) | rGunOff; |
| SP4102\_ROD.mod | USB Sep 18 | 87 | (no line) | MoveAbsJ jtPark,vAir,fine,tGunF4; |
| SP4102\_ROD.mod | USB Sep 18 | 88 | (no line) | rTableOff; |
| SP4102\_ROD.mod | USB Sep 18 | 89 | (no line) | ENDPROC |
| SP4102\_ROD.mod | USB Sep 18 | 90 | (no line) | ENDMODULE |
| SP4471\_HUB.mod | Cell 2, July 22 | 11 | PERS wobjdata wo4471:=\[FALSE,TRUE,"",\[\[1479.86,-38.12,640.55\],\[0.999996,0.000812,-0.001934,0.001702\]\],\[\[0.53,0.11,76.2\],\[1,-0.00015,0.0002,-0.0005\]\]\]; | PERS wobjdata wo4471:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0.53,0.11,76.2\],\[1,-0.00015,0.0002,-0.0005\]\]\]; |
| SP5120\_LINER.mod | Email 09/24 | 13 | PERS tooldata tGunF4:=\[TRUE,\[\[0,0,310\],\[0.707107,0,0.707107,0\]\],\[6.8,\[12,-4,141\],\[1,0,0,0\],0.061,0.058,0.022\]\]; | PERS wobjdata wo5120:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0.44,-0.16,186.4\],\[1,-0.00006,0.00008,-0.0002\]\]\]; |
| SP5120\_LINER.mod | Email 09/24 |   | PERS wobjdata wobjTable:=\[FALSE,TRUE,"",\[\[1480,0,640\],\[1,0,0,0\]\],\[\[0,0,0\],\[1,0,0,0\]\]\]; | (no line) |
| SP5120\_LINER.mod | Email 09/24 |   | PERS wobjdata wo5120:=\[FALSE,TRUE,"",\[\[1480,0,640\],\[1,0,0,0\]\],\[\[0,0,187\],\[1,0,0,0\]\]\]; | (no line) |
| SP5120\_LINER.mod | Email 09/24 |   | (blank) | (no line) |
| SP5120\_LINER.mod | Email 09/24 |   | PROC main() | (no line) |
| SP5120\_LINER.mod | Email 09/24 |   | rSP5120; | (no line) |
| SP5120\_LINER.mod | Email 09/24 |   | ENDPROC | (no line) |
| SP6340\_FLANGE.mod | USB Sep 18 | 12 | PERS wobjdata wo6340:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[0.09,0.38,131.2\],\[1,0.00024,-0.00032,0.0008\]\]\]; | PERS wobjdata wo6340:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[0.09,0.38,131.2\],\[1,0.00024,-0.00032,0.0008\]\]\]; |
| SP7715\_PANEL.mod | Cell 2, July 22 | 10 | PERS wobjdata wo7715:=\[FALSE,TRUE,"",\[\[1479.86,-38.12,640.55\],\[0.999996,0.000812,-0.001934,0.001702\]\],\[\[-412.6,-305.2,58.4\],\[0.999999,0.00033,-0.00044,0.0011\]\]\]; | PERS wobjdata wo7715:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[-411.9,-306.1,57.7\],\[0.999998,0.00057,-0.00076,0.0019\]\]\]; |
| SP8090\_BUSH.mod | USB Sep 18 | 11 | PERS wobjdata wo8090:=\[FALSE,TRUE,"",\[\[1480.42,-37.65,652.31\],\[0.999998,0.000655,-0.001207,0.001695\]\],\[\[-0.28,-0.21,91.1\],\[1,0.00009,-0.00012,0.0003\]\]\]; | PERS wobjdata wo8090:=\[FALSE,TRUE,"",\[\[1480.97,-37.21,651.88\],\[0.999998,0.000214,-0.000391,0.001688\]\],\[\[-0.28,-0.21,91.1\],\[1,0.00009,-0.00012,0.0003\]\]\]; |

… (9 more rows in the original file)

## Cell2\_restore\_sheet\_2026-10-19.docx

[Open the file](output/Cell2_restore_sheet_2026-10-19.docx) · Word document, 40 KB

For Daniel Reed and Earl Sanchez. Robot IRB 4600-40/2.55, serial 4600-107733. Restore folder **CELL2_4600_Backup_20261016**. It was rebuilt from older saves and paperwork, so every check below counts. Daniel plans cabinet in by 10:00 and restore by 10:30. Emma is needed at the cell from about noon.

| **Stop if:** option 841-1 is not on the cabinet (2), the motor offsets are wrong (4), or hood flow reads backwards (8). Do not spray **6340** or **4471** on Monday. Both are locked out in the menu. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### What to do, in this order

[TABLE]

##### Where each Cell 2 part number stands

| **Part**              | **Rev here** | **Approved** | **Status**                 | **What it needs**                                                                                                        | **Cycles (range)** |
|-----------------------|--------------|--------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------|
| **4102-22 rod**       | C            | C            | Ready after checks         | First up Monday. Also approved on Cell 1 if Cell 2 runs late.                                                            | 14 (12 to 16)      |
| **2208-03 seal ring** | C            | C            | Ready after checks         |                                                                                                                          | 11 (9 to 12)       |
| **2316-01 journal**   | D            | D            | Ready after checks         |                                                                                                                          | 16 (14 to 18)      |
| **5120-06 collar**    | E            | E            | Ready after checks         |                                                                                                                          | 9 (7 to 10)        |
| **7715-01 panel**     | A            | A            | Ready after checks         | Panel stands still, gun moves.                                                                                           | 6 (5 to 7)         |
| **8090-05 bushing**   | B            | B            | Ready after checks         |                                                                                                                          | 9 (7 to 10)        |
| **3350-14 sleeve**    | B            | B            | Ready after checks, slower | Back at the approved speed: 95 rpm, 6.3 mm/s. The robot had been at 115. Plan about 5 a shift. **Do not turn it up.**    | 12 (10 to 16)      |
| **4471-02 fan hub**   | B            | B            | Hold: fixture              | The offset measured August 28 is lost. Earl indicates the fixture, enters it in wo4471 and logs it. Can be back Tuesday. | 11 (9 to 13)       |
| **6340-11 flange**    | E            | F            | Hold: program lost         | Rev F was only on the robot. Needs Nathan to reteach p300 to p440, coupons and approval. **Not by Wednesday.**           | 10 (9 to 12)       |
| **3017-08 impeller**  | none         | none         | Withdrawn                  | Not in the backup, not on the menu.                                                                                      |                    |

The coupon ring (menu 20) is ready after the same checks.

##### Getting 4471 back

1.  Earl indicates the 4471 fixture on the table and types the result into the oframe of wo4471. The value in there now, \[0.53,0.11,76.2\], is from before the new top plate. Log it as calibration.

2.  Emma checks the program. Then take the hold off and spray a first piece.

##### Getting 6340 back

- First ask Nathan and Emma whether any copy of rev F exists. If one turns up, load it, check that its fixture offset and table frame match the ones here, and have Emma compare it with what was approved.

- If not, Nathan reteaches p300 to p440 on the new clamp ring. Points p10 to p290 in the file were not changed by rev F. Then coupons, then approval. Last time he taught it October 8, it was approved October 9 and first sprayed October 12.

- Rev E is in the folder only as his starting point. Its rim points are about 22 mm too close to the new ring.

##### Taking a hold off the menu

In MainModule, rMenu, go to CASE 5 (4471) or CASE 7 (6340). Delete the TPWrite and WaitTime lines and take the ! off the call below them. Take ON HOLD out of the menu line. Then save Cell 2 again.
