# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QF-07\_UM-210-03\_RevF.xlsx

[Open the file](output/QF-07_UM-210-03_RevF.xlsx) · Excel workbook, 21 KB

**Sheet: Record**

| Cabresto Telemetry, Inc. |   |
|---|---|
| Documentation Review Record |   |
| Form QF-07, Rev C. Complete as described in procedure QP-07. |   |
| Document |   |
| Document number | UM-210-03 |
| Title | CT-210 Ditch Station, Configuration and Modbus Reference Guide |
| Revision under review | Rev F (draft of April 15, 2026) |
| Product and firmware | CT-210 Ditch Station, firmware 4.2 (checked against build 4.2.0-rc3) |
| Author | Zachary Reed, Technical Writer |
| Review |   |
| Reviewer | Ama Wilson, QA Analyst |
| Review started | 2026-04-16 |
| Review completed | 2026-04-16 |
| Sources used (file and version) | UM-210-03\_RevF\_draft.docx (Rev F draft)<br>CT210\_4.2.0-rc3\_interface\_export.xlsx (build 4.2.0-rc3, 2026-04-08)<br>CT210\_4.2\_change\_requests.xlsx (list closed 10 April 2026)<br>CT210\_rc3\_bench\_session.txt (G. Johnston, 4.2.0-rc3, 10 and 13 April 2026)<br>210-0417\_20260413.csv (log export from unit … |
| Findings by severity |   |
| Critical | 5 |
| Major | 27 |
| Minor | 4 |
| Confirm with Firmware | 4 |
| Disposition |   |
| Disposition | Revise and resubmit |
| Reason | 5 Critical, 27 Major and 4 Minor findings. QP-07, Section 8 requires a second review when there is any Critical or Major finding. Do not print this draft.<br>The Critical findings:<br>- 5: the battery fuse warning comes after the wiring steps.<br>- 19: the 9 in. flume factor is wrong and gives flow … |
| Release approval (Operations) |   |
| Name |   |
| Decision |   |
| Date |   |

**Sheet: Checklist**

| Checklist: requirements of QP-07, Section 5 |   |   |   |   |
|---|---|---|---|---|
| Item | Requirement | Result | Finding Nos. | Remarks |
| 5.1 | The cover, header, footer and revision history agree on document number, revision and firmware version. The revision history has an entry for the revision under review. | Fail | 1, 2 | The cover and header are correct. |
| 5.2 | Every setting in the build is listed with its range or options, default, units and access level, and all of these match the build. No setting is listed or described that is not in the build. | Fail | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 21, 24 | 57 settings in the build: 46 match, 7 differ, 4 are missing. CEL.FTP\_PASV and four ALM.SMS settings are not in the build. |
| 5.3 | Every Modbus register and every status and alarm bit is listed. Number, type, scale, units and meaning match the build. | Fail | 17, 27, 28, 29 | 30 registers: 27 match, 3 differ. 13 bits: 11 match, 2 are exchanged. |
| 5.4 | Every message a user can see is listed. Text, meaning and action match the build. | Fail | 10, 31, 32, 33 | 19 messages: 15 match, E11 differs, E12, E14 and W05 are missing. UPDATE FILE NEEDED (10.3) is not in the export; left to Mr. Stone. |
| 5.5 | Every user-visible change closed for the release is described in each place it affects. Nothing is described that was deferred or is not in the release. | Fail | 4, 8, 9, 10, 11, 12, 13, 14, 16, 17, 21, 22, 23, 27, 31, 32, 33, 34 | See the CR coverage sheet. |
| 5.6 | Each procedure can be followed as written on the release build. Steps are complete and in order, and conditions that must be met first are stated. | Fail | 6, 7, 8, 13, 17, 24, 31, 32, 33, 34, 35 | These statements have no source in QP-07, Section 4, and are left to Mr. Stone: battery use of a push (4.3), 2 s wake-up (4.8), 0.2 V low battery reset (6.1), 3 s key press (6.3), 6 minutes for a full export (7.3), 60-register limit (8.1), recovery mode (10.3). |
| 5.7 | A warning or caution stands before the step it applies to. A step that erases data has a caution. | Fail | 5, 33 | log clear is listed only as a command in Table 4; no procedure in the guide uses it. |
| 5.8 | Worked examples give the right result from the equations and data in the document. | Fail | 17, 18, 19, 30 | The V-notch, flume, LEVEL and BATT examples are correct. The flume example agrees only with the corrected K in Table 15. |
| 5.9 | No default or actual PIN, password or key is printed. | Fail | 8 | 1000 and 2100 are printed in Section 3.2 and Table 13. |
| 5.10 | Tables and figures are numbered and mentioned in the text. Cross-references lead to the right place. | Fail | 20, 25 | All 26 tables and both figures are numbered and mentioned. Update the Contents after the changes are accepted. |
| 5.11 | The regulatory statements in Appendix A appear word for word. | Fail | 36 | Statement A.1 matches word for word. Statement A.2 is missing. |
| 5.12 | Spelling and grammar are correct. Names of settings and commands are written exactly as in the build. | Fail | 3, 24, 26 | - |

**Sheet: CR coverage**

| Coverage of user-visible change requests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CR | Title | Status | Guide sections affected | Covered in draft | Finding Nos. | Remarks |
| CR-0385 | Modbus TCP over the cellular link | Closed | 2.1, 4.2, 8.1 | Partly | 4 | Table 6 and 8.1 describe it. 2.1 leaves it out, and 8.1 does not say that CEL.EN must be ON. |
| CR-0388 | Replace FTP push with SFTP | Closed | 4.3, 7.4, 10.2 | No | 14, 34 | The draft still describes FTP. |
| CR-0391 | RS-485 default baud rate 19200 | Closed | 4.2, 8.1, 10.2 | Partly | 12, 34 | 8.1 is correct. Table 6 still gives 9600. |
| CR-0394 | Spanish on the front display | Closed | 3.4, 4.1 | No | 11 | SYS.LANG is missing. |
| CR-0396 | Custom rating table to 50 points | Closed | 4.5, 5.4 | No | 16 | The draft still gives 20 points. |
| CR-0398 | Conditions for firmware update | Closed | 9, 10.1, 10.3 | No | 31, 32 | The old voltage limit is given. The version condition and E12 are missing. |
| CR-0399 | Daily volumes on Modbus | Closed | 5.5, 8.3 | Yes | - | Registers 30021 to 30024 match the build. |
| CR-0401 | Alarm delay in seconds | Closed | 4.7, 6.2, 8.4, 8.6, 10.2 | No | 17, 34 | The draft still gives minutes everywhere. |
| CR-0403 | Longer display timeout | Closed | 3.4, 4.1 | Yes | - | Table 5 gives 10 to 600 s. |
| CR-0405 | PIN rules and lockout | Closed | 3.1, 3.2, 3.3, 4.9, 9, 10.2 | No | 8, 9, 10, 34 | The draft still gives the factory PINs and 4 to 8 digits. The lockout is missing. |
| CR-0407 | Modbus writes off by default | Closed | 4.2, 6.3, 8.4, 10.2 | No | 13, 34 | The draft says that a write is accepted at any time. |
| CR-0409 | Alarm text messages | Deferred to 4.3 | 6.4, Contents | Yes | 21 | Deferred, so it must not be in the guide. Delete Section 6.4. |
| CR-0410 | Running total register as integer | Closed | 8.3, 10.2 | No | 27, 34 | The draft still gives float32, scale 1. |
| CR-0412 | Log format version 3 | Closed | 7.1, 7.2, 9, 10, 11 | No | 22, 23, 33, 34 | Export columns, capacity, log erase and W05 are all missing or wrong. |
| CR-0415 | Shutdown voltage default | Closed | 4.8, 11 | Yes | - | Table 12 gives 10.80 V. Does an updated station keep its old value? See the question to Mr. Stone in comment 34, Section 10.2. |
| CR-0418 | Export part of the log | Closed | 3.3, 7.3 | Yes | - | Table 4 and Section 7.3, step 2 describe the dates. |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One entry for each cause. List every place it appears. |   |   |   |   |   |   |   |   |   |
| No. | Section | Page | Table or figure | Draft says | Correction (exact text or value) | Source | Severity | CR | Confirm with Firmware |
| 1 | Footer | 2 to 20 | - | Footer: "UM-210-03 Rev E   \|   Firmware 4.1". The cover says Rev F and firmware 4.2. | UM-210-03 Rev F   \|   Firmware 4.2 | QP-07, 5.1; draft cover page | Major | - | N |
| 2 | 1.3 | 4 | Table 1 | The last entry is Rev E, August 2024. There is no entry for Rev F. | Add a row: Rev "F"; Date "May 2026"; Firmware "4.2"; Changes "Modbus TCP, SFTP push, Spanish display, daily volumes and export by date added; FTP push removed; user-set PINs and PIN lockout; Modbus writes off by default; alarm delay in seconds; running total register changed to uint32; log format … | QP-07, 5.1; CT210\_4.2\_change\_requests.xlsx | Major | - | N |
| 3 | 2.1 | 4 | - | "from the the service port" | from the service port | QP-07, 5.12 | Minor | - | N |
| 4 | 2.1, 8.1 | 4, 15 | - | 2.1 lists the ways to read results and leaves out Modbus TCP. 8.1 says Modbus TCP works "When COM.TCP\_EN is ON" and does not say that the modem must be on. | 2.1: "over RS-485 with Modbus RTU, over the cellular link with Modbus TCP, or from a server".<br>8.1: "When CEL.EN and COM.TCP\_EN are both ON, the same registers". | CT210\_4.2\_change\_requests.xlsx, CR-0385; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, CEL.EN and COM.TCP\_EN | Major | CR-0385 | N |
| 5 | 2.3 | 5 | - | The WARNING to remove the battery fuse stands after step 6, when the wires are already connected. | Move the WARNING, wording unchanged, to stand before step 1. | QP-07, 5.7 | Critical | - | N |
| 6 | 2.3 | 5 | - | Step 6 goes from "Tighten the gland" straight to checking a reading. No step puts back the battery fuse that the WARNING has the reader remove. | "Tighten the gland and refit the battery fuse, then ..." | QP-07, 5.6; WARNING in Section 2.3 | Major | - | N |
| 7 | 2.3, 10.2 | 5, 19 | - | 2.3 step 6: "enter show LVL to confirm a reading". 10.2 step 7: "Enter show LVL and calc flow ... to confirm that level and flow are correct." Show followed by a group name lists the settings of the group, not the level. | 2.3 step 6: "then wake the display and check that it shows the level."<br>10.2 step 7: "Check the level on the front display, then enter calc flow with a known head to confirm that level and flow are correct." | QP-07, 5.6; draft Table 4 (show &lt;group&gt;) and Section 3.4; CT210\_rc3\_bench\_session.txt, output of show ALM, show FLW and show COM | Major | - | N |
| 8 | 3.1, 3.2, 3.3, 4.9 | 6, 10 | Tables 3, 4, 13 | 3.2: "Stations leave the factory with the Operate PIN set to 1000 and the Configure PIN set to 2100." Example: "login 2100". Table 13 gives defaults 1000 and 2100. The build has no factory PINs, and the first-connection prompt is not described. | 3.1 step 4, add: "If no Configure PIN is set, the station asks for one first (Section 3.2)."<br>3.2, replace the first sentence after Table 3 with: "Stations leave the factory with no PINs. The first time you connect, the station asks you to set a Configure PIN: enter 6 to 8 digits, then enter them … | QP-07, 5.9; CT210\_4.2\_change\_requests.xlsx, CR-0405; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, SEC.PIN\_OPER and SEC.PIN\_CONF; CT210\_rc3\_bench\_session.txt, Unit B | Major | CR-0405 | N |
| 9 | 3.2, 4.9 | 6, 10 | Table 13 | "A PIN can be 4 to 8 digits." Table 13: range 4 to 8 for both PINs. | 3.2: "A PIN can be 6 to 8 digits."<br>Table 13, SEC.PIN\_OPER and SEC.PIN\_CONF, range: "6 to 8". | CT210\_4.2\_change\_requests.xlsx, CR-0405; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, SEC.PIN\_OPER and SEC.PIN\_CONF; CT210\_rc3\_bench\_session.txt, Unit B | Major | CR-0405 | N |
| 10 | 3.2, 4.9, 9 | 6, 10, 18 | Tables 13, 25 | The lockout after wrong PINs is not described. SEC.LOCK\_N, SEC.LOCK\_T and message E14 are missing. | 3.2, add: "After 5 wrong PINs in a row (SEC.LOCK\_N) the station shows E14 and refuses a login for 15 minutes (SEC.LOCK\_T)."<br>Table 13, add before SEC.TMO: "SEC.LOCK\_N \| Wrong PIN entries before lockout \| 3 to 10 \| 5 \| entries \| Configure" and "SEC.LOCK\_T \| Length of a lockout \| 1 to 60 \| 15 \| min … | CT210\_4.2\_change\_requests.xlsx, CR-0405; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, SEC.LOCK\_N and SEC.LOCK\_T; CT210\_4.2.0-rc3\_interface\_export.xlsx, Messages, E14; CT210\_rc3\_bench\_session.txt, Unit B | Major | CR-0405 | N |
| 11 | 3.4, 4.1 | 7, 8 | Table 5 | SYS.LANG is not listed, and Spanish on the display is not mentioned. | Table 5, add after SYS.UNITS: "SYS.LANG \| Language of the front display \| EN, ES \| EN \| - \| Operate".<br>3.4, add: "SYS.LANG sets the language of the front display to English (EN) or Spanish (ES). The console is always in English." | CT210\_4.2\_change\_requests.xlsx, CR-0394; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, SYS.LANG | Major | CR-0394 | N |
| 12 | 4.2 | 8 | Table 6 | COM.BAUD default: 9600. Section 8.1 already says 19200. | COM.BAUD default: 19200 | CT210\_4.2\_change\_requests.xlsx, CR-0391; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, COM.BAUD; CT210\_rc3\_bench\_session.txt, Unit B | Major | CR-0391 | N |
| 13 | 4.2, 6.3, 8.4 | 8, 13, 16 | Table 6 | COM.MB\_WRITE is not listed. 8.4: "The station accepts a write at any time, with no PIN". 6.3 tells the reader to write registers 40016 and 40015 without this condition. In the build, writes are refused until COM.MB\_WRITE is ON. | Table 6, add after COM.RSP\_DLY: "COM.MB\_WRITE \| Accept Modbus writes to holding registers \| OFF, ON \| OFF \| - \| Configure".<br>8.4: "The station refuses writes with exception 01 unless COM.MB\_WRITE is ON. The default is OFF. This applies to RS-485 and to Modbus TCP. When COM.MB\_WRITE is ON, a write … | CT210\_4.2\_change\_requests.xlsx, CR-0407; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, COM.MB\_WRITE; CT210\_rc3\_bench\_session.txt, Unit A, 13 April | Major | CR-0407 | N |
| 14 | 4.3, 7.4 | 8, 14 | Table 7 | CEL.PROTO options "FTP, HTTPS". CEL.FTP\_PASV is listed. 7.4: "by FTP or HTTPS". The build has no FTP and no CEL.FTP\_PASV. | Table 7, CEL.PROTO options: "HTTPS, SFTP". Delete the CEL.FTP\_PASV row.<br>7.4: "by HTTPS or SFTP". | CT210\_4.2\_change\_requests.xlsx, CR-0388; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, CEL.PROTO; CT210\_rc3\_bench\_session.txt, Unit A, 13 April | Major | CR-0388 | N |
| 15 | 4.4 | 9 | Table 8 | LVL.WARMUP default: 5 | LVL.WARMUP default: 3 | CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, LVL.WARMUP. No change request, and the export does not mark it as changed in 4.2. | Major | - | Y |
| 16 | 4.5, 5.4 | 9, 12 | Table 9 | FLW.TABLE\_N range "2 to 20". 5.4: "The table holds up to 20 points." | Table 9: "2 to 50".<br>5.4: "The table holds up to 50 points." | CT210\_4.2\_change\_requests.xlsx, CR-0396; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, FLW.TABLE\_N | Major | CR-0396 | N |
| 17 | 4.7, 6.2, 8.4, 8.6 | 10, 13, 16, 17 | Tables 11, 21 | ALM.DELAY is given in minutes everywhere: Table 11 "0 to 60, 2, min"; 6.2 "set ALM.DELAY 10" for 10 minutes; Table 21 "min"; 8.6 "The value 2 means a delay of 2 minutes." On this build, 10 gives a delay of 10 seconds. | Table 11, ALM.DELAY: range "0 to 3600", default "120", units "s".<br>6.2: "The default is 120 seconds (2 minutes)." "try 600 seconds (10 minutes):" "set ALM.DELAY 600".<br>Table 21, 40010, units: "s".<br>8.6, response: "01 03 02 00 78 B8 66". Last line: "The value 120 (0x0078) means a delay of 120 … | CT210\_4.2\_change\_requests.xlsx, CR-0401; CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, ALM.DELAY; Registers, 40010; CT210\_rc3\_bench\_session.txt, read of 40010 | Major | CR-0401 | N |
| 18 | 5.2 | 11 | - | Rectangular weir example: "= 3.02 cfs" | "= 2.93 cfs" (3.33 x 2.91 x 0.3019 = 2.925) | QP-07, 5.8; calculated from the equation in Table 14 | Major | - | N |
| 19 | 5.3 | 11 | Table 15 | 9 in. flume, K = 3.70. The example below the table uses 3.07. With 3.70, calculated flow is 21% too high. | K = 3.07 | CT210\_4.2.0-rc3\_interface\_export.xlsx, Ratings, PARSHALL 0.75. CT210\_rc3\_bench\_session.txt: calc flow 0.62 gives 1.477 cfs. All 281 flows in 210-0417\_20260413.csv agree with 3.07. No change request. | Critical | - | Y |
| 20 | 6.1 | 13 | - | "the alarm word on Modbus (Table 22)". Table 22 is the status word. | "(Table 23)" | QP-07, 5.10 | Minor | - | N |
| 21 | 6.4, Contents | 13, 2 | - | Section 6.4 describes text message alerts and the settings ALM.SMS\_EN, ALM.SMS\_1, ALM.SMS\_2 and ALM.SMS\_3. None of these is in the build. | Delete Section 6.4 (heading and paragraph) and its line in the Contents. | CT210\_4.2\_change\_requests.xlsx, CR-0409 (Deferred to 4.3); CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings | Major | CR-0409 | N |
| 22 | 7.1 | 14 | Table 17 | Eight columns. DayTotal\_AF and Qual are missing, so Batt\_V, Temp\_F, Status and Alarm have the wrong column numbers. | Add "5 \| DayTotal\_AF \| Volume since midnight, station time \| AF". Renumber Batt\_V 6, Temp\_F 7, Status 8, Alarm 9. Add "10 \| Qual \| Quality flag: 0 = good, 1 = fewer than half of readings valid, 2 = held from last scan, 3 = no valid reading \| -". | CT210\_4.2\_change\_requests.xlsx, CR-0412; CT210\_4.2.0-rc3\_interface\_export.xlsx, LogFields; 210-0417\_20260413.csv, heading line | Major | CR-0412 | N |
| 23 | 7.2, 11 | 14, 20 | Tables 18, 26 | "The log holds 163,840 records." Days to fill: 113, 568, 1,706, 3,413, 6,826. Table 26: 163,840 records. The log fills in three quarters of the time stated, and with LOG.WRAP ON a reader who exports on this schedule loses records. | 7.2: "The log holds 122,880 records."<br>Table 18, days to fill: 85, 426, 1,280, 2,560, 5,120 (rounded down, as in the draft).<br>Table 26, log memory: "122,880 records". | CT210\_4.2\_change\_requests.xlsx, CR-0412; CT210\_rc3\_bench\_session.txt, log status; CT210\_4.2.0-rc3\_interface\_export.xlsx, LogFields (32 bytes in each record) | Critical | CR-0412 | N |
| 24 | 7.2 | 14 | - | "set LOG.INTERVAL 5". There is no such setting. | set LOG.INT 5 | CT210\_4.2.0-rc3\_interface\_export.xlsx, Settings, LOG.INT; QP-07, 5.6 and 5.12 | Major | - | N |
| 25 | 7.4 | 14 | - | "The settings are in Section 4.4." Section 4.4 is the level sensor. | "The settings are in Section 4.3." | QP-07, 5.10 | Minor | - | N |
| 26 | 7.4 | 14 | - | "recieve" | receive | QP-07, 5.12 | Minor | - | N |
| 27 | 8.3 | 15 | Table 20 | TOTAL (30005-30006): type float32, scale 1. A system set up this way reads a wrong running total. | TOTAL: type "uint32", scale "0.001" | CT210\_4.2\_change\_requests.xlsx, CR-0410; CT210\_4.2.0-rc3\_interface\_export.xlsx, Registers, 30005; CT210\_rc3\_bench\_session.txt: 00 00 2A CB = 10955 = 10.955 AF, the same as the last line of 210-0417\_20260413.csv | Critical | CR-0410 | N |
| 28 | 8.3 | 15 | Table 20 | BATT (30007): scale 0.1. The example in 8.6 uses 0.01. | BATT: scale "0.01" | CT210\_4.2.0-rc3\_interface\_export.xlsx, Registers, 30007; CT210\_rc3\_bench\_session.txt: 1310 = 13.10 V. No change request. | Major | - | Y |
| 29 | 8.5 | 16 | Table 23 | Bit 2 = Low battery, bit 3 = Rate of rise | Bit 2: "Rate of rise"<br>Bit 3: "Low battery" | CT210\_4.2.0-rc3\_interface\_export.xlsx, Bits, 30011; CT210\_rc3\_bench\_session.txt: low supply sets bit 3 (W01); 210-0417\_20260413.csv: the fast rise at 14:00 on 12 April gives Alarm = 4 (bit 2). No change request. | Major | - | Y |
| 30 | 8.6 | 17 | - | ALM.DELAY (40010) is read at "address 0x000A", request "01 03 00 0A 00 01 A4 08". By the rule in 8.2 that address is 40011, ALM.LATCH. | "address 0x0009"<br>Request: "01 03 00 09 00 01 54 08" | QP-07, 5.8; draft Section 8.2; CT210\_rc3\_bench\_session.txt, read of 40010 | Major | - | N |
| 31 | 9, 10.1 | 18, 19 | Table 25 | Minimum supply for an update: 11.5 V (E11 in Table 25, and 10.1) | Table 25, E11: "Supply is below 12.0 V and the update was refused."<br>10.1: "check that the supply is at least 12.0 V". | CT210\_4.2\_change\_requests.xlsx, CR-0398; CT210\_4.2.0-rc3\_interface\_export.xlsx, Messages, E11; CT210\_rc3\_bench\_session.txt: refused at 11.7 V | Major | CR-0398 | N |
| 32 | 9, 10.1, 10.3 | 18, 19 | Table 25 | The guide does not say that a station must have firmware 4.0.0 or later. Message E12 is missing. | Table 25, add after E11: "E12 \| UPDATE VERSION \| Installed firmware is older than 4.0.0 and the update was refused. \| Update to 4.0.3 first."<br>10.1, add after the first item: "Enter show version and check that the installed firmware is 4.0.0 or later. Update a station that has firmware 3.x to … | CT210\_4.2\_change\_requests.xlsx, CR-0398; CT210\_4.2.0-rc3\_interface\_export.xlsx, Messages, E12 | Major | CR-0398 | N |
| 33 | 9, 10, 10.1, 10.2 | 18, 19 | Table 25 | "Stored records and settings are kept." In fact the update erases the log. There is no caution, no step to export the log, no ERASE step, and message W05 is missing. | 10: replace the sentence with "An update from firmware 4.1 or earlier erases the data log and changes some settings (Section 10.2)."<br>10.1, add after the config save item: "Enter log export and copy the file from the CT210 drive to your computer (Section 7.3)."<br>10.2, add before draft step 4: … | CT210\_4.2\_change\_requests.xlsx, CR-0412; QP-07, 5.7; CT210\_4.2.0-rc3\_interface\_export.xlsx, Messages, W05; CT210\_rc3\_bench\_session.txt, Unit A, 10 April | Critical | CR-0412 | N |
| 34 | 10.2 | 19 | - | The steps stop at the restart. They leave out the new Configure PIN that the station requires, and nothing tells the reader which settings and data change on an updated station. | Add after draft step 5: "On an update from firmware 4.1 or earlier, the console then asks for a Configure PIN. Enter 6 to 8 digits, then enter them again."<br>Add after draft step 7: "An update from firmware 4.1 or earlier also makes these changes:" and this list:<br>- Both PINs are cleared. … | CT210\_4.2\_change\_requests.xlsx, CRs listed; CT210\_rc3\_bench\_session.txt, Unit A, 10 April; QP-07, 5.5 and 5.6 | Major | CR-0388, CR-0391, CR-0401, CR-0405, CR-0407, CR-0410, CR-0412 | N |
| 35 | 10.1, 10.2 | 19 | - | 10.1: "Save the settings with config save." The command needs a file name and Configure access, but the reader connects and logs in later, at 10.2 steps 1 and 3. | 10.1, add before the first item: "Connect a laptop to the service port (Section 3.1) and log in with Configure access."<br>10.1: "Save the settings with config save &lt;file&gt;."<br>10.2: delete draft step 1. Draft step 3: "Log in with Configure access again if the session has closed." | QP-07, 5.6; draft Table 4; CT210\_rc3\_bench\_session.txt, Unit A, 10 April | Major | - | N |
| 36 | 12 | 20 | - | The statement on changes and modifications is missing. | Add after the first paragraph: "Changes or modifications not expressly approved by Cabresto Telemetry, Inc. could void the user's authority to operate the equipment." | QP-07, 5.11 and Appendix A.2 | Major | - | N |

## UM-210-03\_RevF\_draft\_QA\_review.docx

[Open the file](output/UM-210-03_RevF_draft_QA_review.docx) · Word document, 173 KB

**Cabresto Telemetry, Inc.**

CT-210 Ditch Station

Configuration and Modbus Reference Guide

1. Major. The footer on every page still says Rev E and Firmware 4.1. I corrected it in the footer as a tracked change (Word does not allow a comment there). Please also remove "(DRAFT)" from this line when the guide goes to the printer.Document UM-210-03, Rev F (DRAFT)

For CT-210 firmware 4.2

May 2026

Cabresto Telemetry, Inc.  
P.O. Box 1180, Questa, New Mexico 87556  
support@cabrestotelemetry.com 575-555-0142

**Contents**

1 About this guide 4

1.1 Firmware covered 4

1.2 Conventions 4

1.3 Revision history 4

2 Station overview 4

2.1 What the station does 4

2.2 Terminals 4

2.3 Wiring an SDI-12 level sensor 5

3 Connecting to the station 6

3.1 Service port 6

3.2 Access levels and PINs 6

3.3 Console commands 6

3.4 Front display 7

4 Settings 8

4.1 Station (SYS) 8

4.2 Communications (COM) 8

4.3 Cellular (CEL) 8

4.4 Level sensor (LVL) 9

4.5 Flow (FLW) 9

4.6 Log (LOG) 9

4.7 Alarms (ALM) 10

4.8 Power (PWR) 10

4.9 Security (SEC) 10

5 Flow calculation 11

5.1 Method 11

5.2 Weirs 11

5.3 Parshall flumes 11

5.4 Custom rating table 12

5.5 Volume 12

6 Alarms 13

6.1 Alarm types 13

6.2 Delay and hysteresis 13

6.3 Acknowledging alarms and using the relay 13

21. Same finding. Section 6.4 is deleted.6.4 Text message alerts 13

7 Data log 14

7.1 What is recorded 14

7.2 Capacity 14

7.3 Exporting the log 14

7.4 Pushing data by cellular modem 14

8 Modbus 15

8.1 Connection 15

8.2 Register numbers and addresses 15

8.3 Input registers 15

8.4 Holding registers 16

8.5 Status and alarm words 16

8.6 Examples 17

8.7 Exception codes 17

9 Messages 18

10 Updating the firmware 19

10.1 Before you start 19

10.2 Update steps 19

10.3 If the update fails 19

11 Specifications 20

12 Regulatory notice 20

#### 1 About this guide

This guide explains how to set up, read and maintain the CT-210 Ditch Station through its service port and over Modbus. It is written for ditch riders, district technicians and the integrators who connect stations to a SCADA system. Mounting, antenna placement and solar panel sizing are covered in the CT-210 Installation Guide, UM-210-01.

##### 1.1 Firmware covered

This guide describes firmware 4.2. To see which firmware is installed, connect to the service port (Section 3.1) and enter show version.

##### 1.2 Conventions

- Commands and setting names are printed in a fixed-width typeface: show power, LVL.OFFSET.

- Words in angle brackets stand for something you supply: show \<setting\>.

- Flow is in cubic feet per second (cfs) and volume in acre-feet (AF) unless stated otherwise.

- Level is the sensor reading after averaging and offset. Head is level minus FLW.ZERO.

##### 1.3 Revision history

Table 1 lists the releases of this guide.

Table 1. Revision history

| **Rev**                                                                                                                                                                   | **Date**      | **Firmware** | **Changes**                                                                                                                                                                                                                                                                                                                                                                    |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A                                                                                                                                                                         | March 2019    | 3.0          | First release                                                                                                                                                                                                                                                                                                                                                                  |
| B                                                                                                                                                                         | June 2020     | 3.2          | Cellular modem, relay command and alarm acknowledge added                                                                                                                                                                                                                                                                                                                      |
| C                                                                                                                                                                         | November 2021 | 3.6          | Rate-of-rise alarm and word order setting added                                                                                                                                                                                                                                                                                                                                |
| D                                                                                                                                                                         | February 2023 | 4.0          | New service port and console; all command examples rewritten                                                                                                                                                                                                                                                                                                                   |
| E                                                                                                                                                                         | August 2024   | 4.1          | Flume table extended to 4 ft; corrections                                                                                                                                                                                                                                                                                                                                      |
| 2. Major. QP-07, 5.1 requires an entry for the revision under review. Shorten the list of changes if you prefer, but keep the changed defaults, units and register type.F | May 2026      | 4.2          | Modbus TCP, SFTP push, Spanish display, daily volumes and export by date added; FTP push removed; user-set PINs and PIN lockout; Modbus writes off by default; alarm delay in seconds; running total register changed to uint32; log format 3; rating table extended to 50 points; display timeout to 600 s; new default baud rate and shutdown voltage; new update conditions |

#### 2 Station overview

##### 2.1 What the station does

The CT-210 reads a level sensor in a ditch, flume or weir box, calculates flow from a rating, adds up volume, and stores the results. It runs from a 12 V battery that is kept charged by a solar panel and charge controller. Results can be read on the front display, from 3. Minor. Repeated word.the thethe service port, over RS-485 with Modbus RTU,4. Major. CR-0385. Modbus TCP is a way to read results in 4.2. See also 8.1. over the cellular link with Modbus TCP, or from a server that the station reports to by cellular modem.

##### 2.2 Terminals

All field wiring lands on terminal strip TB1, shown in Figure 1 and described in Table 2.

(picture: Terminal strip TB1)

Figure 1. Terminal strip TB1

Table 2. TB1 terminals

| **No.** | **Label** | **Use**                                                                    |
|---------|-----------|----------------------------------------------------------------------------|
| 1       | PWR+      | Supply positive, 12 V nominal, from the load side of the charge controller |
| 2       | PWR-      | Supply negative                                                            |
| 3       | EARTH     | Earth ground, to the ground rod                                            |
| 4       | SNS+      | Switched 12 V supply to the sensor, 250 mA maximum                         |
| 5       | SNS-      | Sensor supply negative                                                     |
| 6       | SDI       | SDI-12 data                                                                |
| 7       | MA+       | 4-20 mA input                                                              |
| 8       | MA-       | 4-20 mA return                                                             |
| 9       | 485 D1    | RS-485 D1 (+)                                                              |
| 10      | 485 D0    | RS-485 D0 (-)                                                              |
| 11      | 485 COM   | RS-485 common                                                              |
| 12      | RLY NO    | Relay contact, normally open, 2 A at 30 V DC                               |
| 13      | RLY C     | Relay common                                                               |

##### 2.3 Wiring an SDI-12 level sensor

> 5. Critical. QP-07, 5.7. Moved from below step 6, wording unchanged. The reader must see it before touching TB1.**WARNING.** Remove the battery fuse before you connect or remove any wire on TB1. A battery can deliver enough current to burn you, and a short from terminal 4 to terminal 5 will damage the station.

1.  Bring the sensor cable in through the left gland and strip 1/4 in. from each wire.

2.  Connect the sensor supply wire to terminal 4 (SNS+).

3.  Connect the sensor ground wire to terminal 5 (SNS-).

4.  Connect the data wire to terminal 6 (SDI).

5.  Connect the cable shield to terminal 3 (EARTH) at this end only.

6.  Tighten the gland6. Major. The WARNING has the reader remove the fuse, but no step puts it back. Mr. Arnold may wish to confirm the wording, since this section is his. and refit the battery fuse, then 7. Major. By Table 4, show \<group\> lists settings, not the live level. Mr. Johnston did not run show LVL, but show ALM, show FLW and show COM give settings only. The front display shows the level (Section 3.4).connect to the service port and enter show LVL to confirm a readingwake the display and check that it shows the level.

> 5. Same finding. Moved to stand before step 1.**WARNING.** Remove the battery fuse before you connect or remove any wire on TB1. A battery can deliver enough current to burn you, and a short from terminal 4 to terminal 5 will damage the station.

#### 3 Connecting to the station

##### 3.1 Service port

The service port is the USB-C connector below the display. When you plug in a laptop the station appears twice: as a serial port for the console, and as a small removable drive named CT210. The drive is used for export files, saved configurations and firmware update files. No driver is needed on Windows 10 or later.

1.  Open the enclosure and wake the display by pressing any key.

2.  Connect the laptop with a USB-C data cable.

3.  Open the new serial port in a terminal program. Baud rate does not matter on the service port.

4.  Press Enter. The station answers with its name and the prompt CT210\>.8. Major. CR-0405. A new station shows this prompt at the first connection (bench session, Unit B). See 3.2. If no Configure PIN is set, the station asks for one first (Section 3.2).

##### 3.2 Access levels and PINs

The station has three access levels, listed in Table 3. The tables in Section 4 show the level needed to change each setting.

Table 3. Access levels

| **Level** | **Needs**                                                  | **Allows**                                                              |
|-----------|------------------------------------------------------------|-------------------------------------------------------------------------|
| View      | No PIN                                                     | Reading values, settings and messages; exporting the log                |
| Operate   | 8. Same finding.Operate PIN; access is off until it is set | Setpoints, sensor offset, display settings and alarm acknowledge        |
| Configure | Configure PIN                                              | All settings, clock, log clear, configuration files and firmware update |

8. Major. QP-07, 5.9 and CR-0405. The build has no factory PINs, and no PIN may be printed. The reader sets the Configure PIN at the first connection.Stations leave the factory with the Operate PIN set to 1000 and the Configure PIN set to 2100. Stations leave the factory with no PINs. The first time you connect, the station asks you to set a Configure PIN: enter 6 to 8 digits, then enter them again. If you press Enter instead, you have View access only; enter login later to set the PIN. Operate access stays off until you log in with Configure access, set SEC.PIN_OPER and enter save. To log in, enter login followed by the PIN:your PIN:

CT210\> login 8. Same finding. Do not print a PIN.2100\<PIN\>  
Configure access granted.

A PIN can be 9. Major. CR-0405. PINs are 6 to 8 digits. The bench station refused a 4-digit PIN.46 to 8 digits. To change one, log in with Configure access, set SEC.PIN_OPER or SEC.PIN_CONF, and enter save. The session closes after 10 minutes without a keystroke (SEC.TMO), or when you enter logout.10. Major. CR-0405. The lockout is new in 4.2. The two settings are added to Table 13 and E14 to Table 25. After 5 wrong PINs in a row (SEC.LOCK_N) the station shows E14 and refuses a login for 15 minutes (SEC.LOCK_T).

##### 3.3 Console commands

Table 4 lists the console commands. Commands are not case sensitive.

Table 4. Console commands

| **Command**                    | **Access**    | **What it does**                                                                                                        |
|--------------------------------|---------------|-------------------------------------------------------------------------------------------------------------------------|
| show version                   | View          | Model, serial number, firmware version and build date                                                                   |
| show power                     | View          | Supply voltage and sensor supply state                                                                                  |
| show \<group\>                 | View          | All settings in a group, with current and default values                                                                |
| show \<setting\>               | View          | One setting                                                                                                             |
| login \<PIN\>                  | \-            | Opens an Operate or Configure session8. Same finding (bench session, Unit B).; login alone sets the first Configure PIN |
| logout                         | \-            | Closes the session                                                                                                      |
| set \<setting\> \<value\>      | See Section 4 | Changes a setting; takes effect at once but is lost on restart unless saved                                             |
| save                           | Operate       | Saves changed settings                                                                                                  |
| set clock \<date\> \<time\>    | Configure     | Sets station time, for example set clock 2026-04-01 08:00:00                                                            |
| calc flow \<head\>             | View          | Flow for a head in feet, using the current FLW settings                                                                 |
| ack                            | Operate       | Acknowledges latched alarms                                                                                             |
| log status                     | View          | Records stored, capacity and date of the oldest record                                                                  |
| log export \[\<from\> \<to\>\] | View          | Writes the log, or the part between two dates, to the CT210 drive as a CSV file                                         |
| log clear                      | Configure     | Erases all stored records                                                                                               |
| config save \<file\>           | Configure     | Writes all settings except PINs and passwords to the CT210 drive                                                        |
| config load \<file\>           | Configure     | Loads settings from a file on the CT210 drive                                                                           |
| update \<file\>                | Configure     | Installs firmware from a file on the CT210 drive (Section 10)                                                           |

##### 3.4 Front display

The front display shows level, flow, running total and supply voltage in turn. A bell symbol means an alarm is active. Press the right arrow key to move to the next screen. The display turns off after SYS.LCD_TMO seconds to save power.11. Major. CR-0394. New in 4.2. SYS.LANG sets the language of the front display to English (EN) or Spanish (ES). The console is always in English.

#### 4 Settings

This section lists every setting by group. Use set to change a setting and save to keep it after a restart. Settings that also have a Modbus register are listed again in Section 8.4.

##### 4.1 Station (SYS)

Table 5 lists the general station settings. Station time is UTC plus SYS.TZ. The default of -420 minutes is Mountain Standard Time. Leave SYS.DST OFF if your water records are kept on standard time all year.

Table 5. Station settings

| **Setting**                                                    | **Description**                                       | **Range or options** | **Default** | **Units**  | **Access** |
|----------------------------------------------------------------|-------------------------------------------------------|----------------------|-------------|------------|------------|
| SYS.NAME                                                       | Station name shown on the display and in export files | 1 to 24              | CT210       | characters | Configure  |
| SYS.TZ                                                         | Offset of station time from UTC                       | -720 to 840          | -420        | min        | Configure  |
| SYS.DST                                                        | Daylight saving time rule                             | OFF, US              | OFF         | \-         | Configure  |
| SYS.UNITS                                                      | Units on the display                                  | US, SI               | US          | \-         | Configure  |
| 11. Same finding. Row added from the interface export.SYS.LANG | Language of the front display                         | EN, ES               | EN          | -          | Operate    |
| SYS.LCD_TMO                                                    | Time before the display turns off                     | 10 to 600            | 60          | s          | Operate    |

##### 4.2 Communications (COM)

Table 6 lists the settings for RS-485 and Modbus TCP. All stations on one RS-485 line need the same baud rate, parity and stop bits, and each needs its own address.

Table 6. Communications settings

| **Setting**                                                                                                                       | **Description**                            | **Range or options**              | **Default**                                                   | **Units** | **Access** |
|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-----------------------------------|---------------------------------------------------------------|-----------|------------|
| COM.MB_ADDR                                                                                                                       | Modbus station address                     | 1 to 247                          | 1                                                             | \-        | Configure  |
| COM.BAUD                                                                                                                          | RS-485 baud rate                           | 9600, 19200, 38400, 57600, 115200 | 12. Major. CR-0391. Section 8.1 already gives 19200.960019200 | bit/s     | Configure  |
| COM.PARITY                                                                                                                        | RS-485 parity                              | NONE, EVEN, ODD                   | EVEN                                                          | \-        | Configure  |
| COM.STOP                                                                                                                          | RS-485 stop bits                           | 1 to 2                            | 1                                                             | \-        | Configure  |
| COM.WORD_ORD                                                                                                                      | Word order for 32-bit values               | HI_FIRST, LO_FIRST                | HI_FIRST                                                      | \-        | Configure  |
| COM.RSP_DLY                                                                                                                       | Delay before the station answers a request | 0 to 500                          | 10                                                            | ms        | Configure  |
| 13. Major. CR-0407. New setting. With the default, every Modbus write is refused. 6.3 and 8.4 are corrected to agree.COM.MB_WRITE | Accept Modbus writes to holding registers  | OFF, ON                           | OFF                                                           | -         | Configure  |
| COM.TCP_EN                                                                                                                        | Modbus TCP over the cellular link          | OFF, ON                           | OFF                                                           | \-        | Configure  |
| COM.TCP_PORT                                                                                                                      | Modbus TCP port                            | 1 to 65535                        | 502                                                           | \-        | Configure  |

##### 4.3 Cellular (CEL)

Table 7 lists the settings for the cellular modem. Get the access point name from your carrier. Each push uses about as much battery power as 40 sensor scans, so use the longest push interval that meets your needs.

Table 7. Cellular settings

| **Setting**                                                     | **Description**                    | **Range or options**                                                                                                                          | **Default** | **Units**  | **Access** |
|-----------------------------------------------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------|------------|------------|
| CEL.EN                                                          | Cellular modem                     | OFF, ON                                                                                                                                       | OFF         | \-         | Configure  |
| CEL.APN                                                         | Access point name from the carrier | 0 to 63                                                                                                                                       | (blank)     | characters | Configure  |
| CEL.PROTO                                                       | Protocol for pushing data          | 14. Major. CR-0388. Plain FTP is removed and SFTP is added. The bench station answered "Not an option. Use HTTPS, SFTP."FTP, HTTPSHTTPS, SFTP | HTTPS       | \-         | Configure  |
| 14. Same finding. CEL.FTP_PASV is not in the build.CEL.FTP_PASV | Passive mode for FTP               | OFF, ON                                                                                                                                       | ON          | -          | Configure  |
| CEL.HOST                                                        | Address of the receiving server    | 0 to 127                                                                                                                                      | (blank)     | characters | Configure  |
| CEL.USER                                                        | User name on the receiving server  | 0 to 31                                                                                                                                       | (blank)     | characters | Configure  |
| CEL.PASS                                                        | Password on the receiving server   | 0 to 63                                                                                                                                       | (blank)     | characters | Configure  |
| CEL.PUSH_INT                                                    | Time between pushes                | 5 to 1440                                                                                                                                     | 60          | min        | Configure  |
| CEL.RETRY                                                       | Retries after a failed push        | 0 to 10                                                                                                                                       | 3           | \-         | Configure  |
| CEL.RETRY_INT                                                   | Time between retries               | 1 to 60                                                                                                                                       | 5           | min        | Configure  |

##### 4.4 Level sensor (LVL)

Table 8 lists the sensor settings. LVL.SPAN_LO and LVL.SPAN_HI apply only to a 4-20 mA sensor. To match the station to a staff gauge, read the gauge, then set LVL.OFFSET to the gauge reading minus the level shown with the offset at zero.

Table 8. Level sensor settings

| **Setting**  | **Description**                        | **Range or options** | **Default**                                                                                                                                                                                                 | **Units** | **Access** |
|--------------|----------------------------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|------------|
| LVL.TYPE     | Level sensor input                     | SDI12, MA420         | SDI12                                                                                                                                                                                                       | \-        | Configure  |
| LVL.SDI_ADDR | SDI-12 sensor address                  | 0 to 9               | 0                                                                                                                                                                                                           | \-        | Configure  |
| LVL.SPAN_LO  | Level at 4 mA                          | -10.00 to 100.00     | 0.00                                                                                                                                                                                                        | ft        | Configure  |
| LVL.SPAN_HI  | Level at 20 mA                         | -10.00 to 100.00     | 10.00                                                                                                                                                                                                       | ft        | Configure  |
| LVL.OFFSET   | Correction added to the sensor reading | -10.00 to 10.00      | 0.00                                                                                                                                                                                                        | ft        | Operate    |
| LVL.WARMUP   | Sensor power-on time before a reading  | 0 to 60              | 15. Major. CONFIRM WITH FIRMWARE. The build has 3 s. No change request covers this, and the export does not mark it as changed in 4.2. Mr. Stone: is 3 s intended? Some sensors may need longer to start.53 | s         | Configure  |
| LVL.AVG_N    | Readings averaged for each scan        | 1 to 60              | 10                                                                                                                                                                                                          | readings  | Configure  |
| LVL.SCAN     | Time between scans                     | 1 to 3600            | 60                                                                                                                                                                                                          | s         | Configure  |

##### 4.5 Flow (FLW)

Table 9 lists the flow settings. Section 5 explains how they are used.

Table 9. Flow settings

| **Setting**  | **Description**                                | **Range or options**                    | **Default** | **Units** | **Access** |
|--------------|------------------------------------------------|-----------------------------------------|-------------|-----------|------------|
| FLW.DEVICE   | Type of measuring device                       | NONE, VN90, VN60, RECT, PARSHALL, TABLE | NONE        | \-        | Configure  |
| FLW.WIDTH    | Crest length (RECT) or throat width (PARSHALL) | 0.25 to 50.00                           | 1.00        | ft        | Configure  |
| FLW.ZERO     | Level at which head is zero                    | -5.00 to 5.00                           | 0.00        | ft        | Configure  |
| FLW.MIN_HEAD | Head below which flow is recorded as zero      | 0.00 to 1.00                            | 0.05        | ft        | Configure  |
| FLW.TABLE_N  | Number of points in the custom rating table    | 2 to 16. Major. CR-0396.2050            | 2           | points    | Configure  |
| FLW.TOT_UNIT | Volume units on the display                    | AF, CF, GAL                             | AF          | \-        | Operate    |

##### 4.6 Log (LOG)

Table 10 lists the log settings. Section 7 describes the log.

Table 10. Log settings

| **Setting** | **Description**                                  | **Range or options** | **Default** | **Units** | **Access** |
|-------------|--------------------------------------------------|----------------------|-------------|-----------|------------|
| LOG.INT     | Time between records                             | 1 to 1440            | 15          | min       | Configure  |
| LOG.WRAP    | Overwrite the oldest record when the log is full | OFF, ON              | ON          | \-        | Configure  |
| LOG.HDR     | Write a heading line in export files             | OFF, ON              | ON          | \-        | Configure  |

##### 4.7 Alarms (ALM)

Table 11 lists the alarm settings. Section 6 explains how they work together.

Table 11. Alarm settings

| **Setting** | **Description**                                       | **Range or options**                                                                                                                | **Default** | **Units** | **Access** |
|-------------|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-------------|-----------|------------|
| ALM.HI_SP   | High level setpoint                                   | -10.00 to 100.00                                                                                                                    | 8.00        | ft        | Operate    |
| ALM.LO_SP   | Low level setpoint                                    | -10.00 to 100.00                                                                                                                    | 0.20        | ft        | Operate    |
| ALM.HYST    | Hysteresis on the level setpoints                     | 0.00 to 2.00                                                                                                                        | 0.10        | ft        | Operate    |
| ALM.DELAY   | Time a condition must last before the alarm is raised | 0 to 17. Major. CR-0401. Seconds, not minutes: range, default and units change. 6.2, Table 21 and 8.6 are corrected to agree.603600 | 2120        | mins      | Operate    |
| ALM.RATE_SP | Rate-of-rise setpoint                                 | 0.10 to 10.00                                                                                                                       | 1.00        | ft/h      | Operate    |
| ALM.BATT_SP | Low battery setpoint                                  | 10.50 to 12.80                                                                                                                      | 11.60       | V         | Operate    |
| ALM.LATCH   | Hold an alarm until it is acknowledged                | OFF, ON                                                                                                                             | OFF         | \-        | Operate    |
| ALM.RELAY   | Alarm that operates the relay                         | NONE, HIGH, LOW, ANY                                                                                                                | NONE        | \-        | Configure  |

##### 4.8 Power (PWR)

Table 12 lists the power settings. Turn PWR.SLEEP OFF only when the station runs from a mains supply; a sleeping station answers Modbus requests but may take up to 2 seconds to answer the first one.

Table 12. Power settings

| **Setting** | **Description**                                | **Range or options** | **Default** | **Units** | **Access** |
|-------------|------------------------------------------------|----------------------|-------------|-----------|------------|
| PWR.SLEEP   | Low-power sleep between scans                  | OFF, ON              | ON          | \-        | Configure  |
| PWR.CUTOFF  | Supply voltage at which the station shuts down | 10.00 to 12.00       | 10.80       | V         | Configure  |
| PWR.SNS_V   | Sensor supply output                           | OFF, 12V             | 12V         | \-        | Configure  |

##### 4.9 Security (SEC)

Table 13 lists the PIN and session settings. Section 3.2 describes the access levels.

Table 13. Security settings

| **Setting**                                             | **Description**                      | **Range or options**                  | **Default**                                       | **Units** | **Access** |
|---------------------------------------------------------|--------------------------------------|---------------------------------------|---------------------------------------------------|-----------|------------|
| SEC.PIN_OPER                                            | Operate PIN                          | 9. Same finding, both PINs.4 to6 to 8 | 8. Same finding, both PINs. QP-07, 5.9.1000(none) | digits    | Configure  |
| SEC.PIN_CONF                                            | Configure PIN                        | 4 to6 to 8                            | 2100(none)                                        | digits    | Configure  |
| 10. Same finding as in 3.2. Two new settings.SEC.LOCK_N | Wrong PIN entries before lockout     | 3 to 10                               | 5                                                 | entries   | Configure  |
| SEC.LOCK_T                                              | Length of a lockout                  | 1 to 60                               | 15                                                | min       | Configure  |
| SEC.TMO                                                 | Idle time before a session is closed | 1 to 60                               | 10                                                | min       | Configure  |

#### 5 Flow calculation

##### 5.1 Method

At each scan the station averages the sensor readings, adds LVL.OFFSET, and subtracts FLW.ZERO to get head. It then applies the rating chosen by FLW.DEVICE. Head below FLW.MIN_HEAD is recorded as zero flow. In the equations below, Q is flow in cfs, H is head in feet and L is crest length in feet. You can check any rating from the console with calc flow \<head\>.

##### 5.2 Weirs

Table 14 gives the equations for the built-in weir ratings. The rectangular weir equation is for a sharp-crested weir with contractions at both ends.

Table 14. Weir ratings

| **FLW.DEVICE** | **Weir**               | **Equation**                     |
|----------------|------------------------|----------------------------------|
| VN90           | 90-degree V-notch      | Q = 2.49 × H^2.48                |
| VN60           | 60-degree V-notch      | Q = 1.443 × H^2.5                |
| RECT           | Contracted rectangular | Q = 3.33 × (L - 0.2 × H) × H^1.5 |

**Example, V-notch.** A 90-degree V-notch weir has a head of 0.52 ft:

Q = 2.49 x 0.52^2.48 = 0.492 cfs, or 221 gallons per minute

**Example, rectangular.** A contracted rectangular weir with a 3.00 ft crest has a head of 0.45 ft:

Q = 3.33 x (3.00 - 0.2 x 0.45) x 0.45^1.5 = 18. Major. QP-07, 5.8. The equation gives 2.925. The 3.02 leaves out the term 0.2 x 0.45.3.022.93 cfs

##### 5.3 Parshall flumes

Set FLW.DEVICE to PARSHALL and FLW.WIDTH to the throat width. The station uses the equation Q = K × H^n with the values in Table 15, where H is the head at the upstream gauge. FLW.WIDTH must match one of the widths in the table. The ratings are for free flow; the station does not correct for a submerged flume.

Table 15. Parshall flume ratings

| **Throat width** | **FLW.WIDTH (ft)** | **K**                                                                                                                                                                                                                       | **n** |

… (the rest is in the original file)
