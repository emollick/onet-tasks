# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## av\_update\_log\_2026.xlsx

[Open the file](output/av_update_log_2026.xlsx) · Excel workbook, 22 KB

**Sheet: Threat review**

| Week | Reviewed | Threat | Also called | Source | Runs on | Way in | Detected from build | Active? | Our trade, or destructive? | Who is open to it | Call | Due | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W28 | 2026-07-09 | Vetchling |   | CTB-26-0288 | Windows | Email | 26.187.02 | Yes | No | OFF-WKS: 2 PCs with a failed update. BOAT-WHL: 3 boats | Expedited | 2026-07-14 | Desk repairs the 2 PCs. Boats by satellite. Everyone else already covered. | DR |
| W28 | 2026-07-09 | Rooklift |   | CTB-26-0289 | Linux | SSH from internet | 26.186.01 | Yes | No | None | No action |   | All 6 Linux servers past 26.186.01. | DR |
| W28 | 2026-07-09 | Marrowbyte |   | OVCW 407 | Windows | VPN login | 26.150.01 | Yes | Ransomware | None | No action |   | Detected since May. | DR |
| W29 | 2026-07-16 | Sandpiper | IISPipe | CTB-26-0296, OVCW 408 | Windows Server (IIS) | Web server open to internet | 26.194.02 | Yes | No | SRV-WIN covered by the 15 Jul push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. 12 Aug push held. Covered by P-26-089 and P-26-093 on 13 Aug. | DR |
| W29 | 2026-07-16 | Fennelbot |   | OVCW 408 | Android | App store link | n/a | Yes | No | None | No action |   | Phones are in MDM, not in Corvane. | DR |
| W30 | 2026-07-23 | Oxbowl |   | CTB-26-0304 | Windows with SQL Server | SQL open to internet | 26.201.02 | Yes | No | SRV-WIN covered by the 22 Jul push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. 12 Aug push held. Covered by P-26-089 and P-26-093 on 13 Aug. | DR |
| W30 | 2026-07-23 | Larkspit |   | OVCW 409 | Windows | Email, Word macro | 23.118.01 | Yes | No | None | No action |   | Old one. Detected since 2023. | DR |
| W31 | 2026-07-30 | Cinderlane |   | CTB-26-0311, OVCW 410 | macOS | Web | 26.208.02 | Yes | No | None | No action |   | All 5 Macs past 26.208.02. | DR |
| W31 | 2026-07-30 | Pumicebox |   | CTB-26-0313 | Linux | Web server open to internet | 26.206.01 | Yes | No | None | No action |   |   | DR |
| W32 | 2026-08-06 | Wickerjack |   | CTB-26-0320 | Windows Server (IIS) | Web server open to internet | 26.215.02 | Yes | No | SRV-WIN covered by the 5 Aug push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. 12 Aug push held. Covered by P-26-089 and P-26-093 on 13 Aug. | DR |
| W32 | 2026-08-06 | Pewterfin |   | OVCW 411 | Android | Text message link | n/a | Yes | No | None | No action |   |   | DR |
| W33 | 2026-08-13 | Grainlatch | TowLine | CTB-26-0331, IWISG 2026-031 | Windows | Email, ZIP or link | 26.223.02, engine 7.3 or later | Yes | Both. 2 barge lines, ransomware | OFF-WKS: 15 PCs. TRM-OPS: 6 PCs. BOAT-WHL: 10 boats, all but Four Mile. SRV-WIN: LB-RDS01, LB-RDS02 | Emergency | 2026-08-14 | OFF-WKS 15: 5 update errors, 7 not reporting (1 on 7.2.9), 3 on engine 7.2.9. TRM-OPS 6: 2 update errors, 2 not reporting, 2 on 7.2.9. A 7.2.9 PC shows a current build but does not detect this one, so it needs the engine. Rabbit Hash and Point Pleasant cannot make the date. | DR |
| W33 | 2026-08-13 | Grainlatch | TowLine | CTB-26-0331, IWISG 2026-031 | Windows | Email, ZIP or link | 26.223.02, engine 7.3 or later | Yes | Both. 2 barge lines, ransomware | SRV-WIN: other 20. No email | Routine | 2026-08-23 | 16 are covered by the Wed 19 Aug push. The 4 on engine 7.2.9 also need the Sun 23 Aug upgrade. | DR |
| W33 | 2026-08-13 | Grainlatch | TowLine | CTB-26-0331, IWISG 2026-031 | Windows | Email, ZIP or link | 26.223.02, engine 7.3 or later | Yes | Both. 2 barge lines, ransomware | TRM-CTL: all 14. No email | Routine | 2026-08-30 | All on engine 7.2.9. The 13 Aug definitions alone do not cover this one. Closed as each terminal gets the new engine, 16 to 30 Aug. | DR |
| W33 | 2026-08-13 | Grainlatch | TowLine | CTB-26-0331, IWISG 2026-031 | Windows | Email, ZIP or link | 26.223.02, engine 7.3 or later | Yes | Both. 2 barge lines, ransomware | BOAT-OPS: 21 PCs, all but MV-FMI-NAV. No email | Routine | 2026-08-28 | Definitions come with the wheelhouse PC. 4 engine room PCs on 7.2.9 also need the engine. Point Pleasant is last, 28 Aug. | DR |
| W33 | 2026-08-13 | Pallbind |   | CTB-26-0327, IWISG 2026-031 | Windows | USB drives | 26.219.01 | Yes | Both. Bulk terminal, files destroyed | TRM-CTL: all 14, on 26.188.02. TRM-OPS: NBD-PC11, SED-PC07, SED-PC16. BOAT-WHL and BOAT-OPS: 7 boats, 21 PCs | Emergency | 2026-08-14 | Corvane says Medium. Our call is higher: it hit a bulk terminal on 3 Aug and wipes files. Boats: Big Bone, Dry Ridge, Fern Bank, Laughery Creek, Little Miami, Rabbit Hash, Point Pleasant. Rabbit Hash and the Fern Bank chart PC cannot make the date, so USB is locked. Point Pleasant is powered off. | DR |
| W33 | 2026-08-13 | Pallbind |   | CTB-26-0327, IWISG 2026-031 | Windows | USB drives | 26.219.01 | Yes | Both. Bulk terminal, files destroyed | SRV-WIN: all 22. USB blocked | Routine | 2026-08-19 | Wed 19 Aug push. LB-RDS01 and 02 get it 13 Aug. | DR |
| W33 | 2026-08-13 | Pallbind |   | CTB-26-0327, IWISG 2026-031 | Windows | USB drives | 26.219.01 | Yes | Both. Bulk terminal, files destroyed | OFF-WKS: 7 PCs. USB blocked | Routine | 2026-08-14 | LB-LT-104, 112, 118, 131, 147, LB-WS-038, 061. Same PCs are Emergency for Grainlatch, so they work to that date. | DR |
| W33 | 2026-08-13 | Copperwren |   | CTB-26-0332 | Windows | Web, fake installers | 26.226.01 (due Fri 14 Aug 05:00) | Yes | No | OFF-WKS: 118. TRM-OPS: 46. BOAT-WHL: 11. SRV-WIN: LB-RDS01, LB-RDS02 | Expedited | 2026-08-18 | Nobody has it until 26.226.01. Not using 26.225.R1: rapid releases are for Emergency calls only. Office and terminal PCs take it by themselves from Friday. Point Pleasant is powered off until 28 Aug. | DR |
| W33 | 2026-08-13 | Copperwren |   | CTB-26-0332 | Windows | Web, fake installers | 26.226.01 (due Fri 14 Aug 05:00) | Yes | No | SRV-WIN: other 20. No web | Routine | 2026-08-19 | Wed 19 Aug push. | DR |
| W33 | 2026-08-13 | Copperwren |   | CTB-26-0332 | Windows | Web, fake installers | 26.226.01 (due Fri 14 Aug 05:00) | Yes | No | TRM-CTL: all 14. No web | Routine | 2026-09-09 | September control PC push. | DR |
| W33 | 2026-08-13 | Copperwren |   | CTB-26-0332 | Windows | Web, fake installers | 26.226.01 (due Fri 14 Aug 05:00) | Yes | No | BOAT-OPS: 22. No web | Routine | 2026-08-28 | Comes with the wheelhouse PC. Point Pleasant is last, 28 Aug. | DR |
| W33 | 2026-08-13 | Tarnhook |   | CTB-26-0328, OVCW 412 | Windows with SQL Server | SQL open to internet | 26.220.01 | Yes | No | SRV-WIN (SQL servers) and TRM-CTL not detected, no way in | Routine | 2026-08-19 | Corvane says Critical, but SQL here is not open to the internet. Control PCs covered by the 13 Aug push, servers by Wed 19 Aug. | DR |
| W33 | 2026-08-13 | Quillsnare | Fake MeetBridge app | CTB-26-0329, OVCW 412 | macOS | Web, calendar or chat link | 26.221.01 | Yes | No | MAC: LB-MAC-03 | Expedited | 2026-08-18 | Other 4 Macs already covered. LB-MAC-03 has not reported since 29 Jul. | DR |
| W33 | 2026-08-13 | Mossgate |   | CTB-26-0330 | Linux | SSH from internet | 26.222.01 | Yes | No | SRV-LNX: LB-SFTP01 | Expedited | 2026-08-18 | Stuck on 26.218.01 since 6 Aug and takes SSH from the internet, so repaired and checked 13 Aug. Other 5 covered. | DR |
| W33 | 2026-08-13 | Harrow9 |   | CTB W33 (older threats), OVCW 412 | Windows | VPN login | 26.171.01 | Yes | Ransomware | None | No action |   | June detection catches the August samples. Our oldest Windows build is 26.188.02. | DR |
| W33 | 2026-08-13 | Dunfell |   | CTB W33 (older threats), OVCW 412 | Windows with Office | Email, Word macro | 24.302.01 | Yes | No | None | No action |   | 2024 documents. Detected since 2024. | DR |
| W33 | 2026-08-13 | Tollfish |   | CTB W33 (older threats), OVCW 412 | Android | Text message link | n/a | Yes | No | None | No action |   | Phones are in MDM, not in Corvane. | DR |
| W33 | 2026-08-13 | SignPost | Signpost | CTB W33 (older threats), OVCW 412 | Any browser | Email link | n/a | Yes | No | None | No action |   | Web page that takes Microsoft 365 logins. No file, so no update helps. Report links to the mail filter provider. | DR |

**Sheet: Update schedule**

| Push no. | Week | Group, site or boat | PCs | What | Target version | Call | Start | Finish by | How | Who | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-26-071 | W28 | TRM-CTL pilot (SED-SCL02) | 1 | Definitions | 26.188.02 | Routine | 2026-07-08 18:00 | 2026-07-08 20:00 | Console | Delia | Done | Test ticket OK |
| P-26-072 | W28 | TRM-CTL, other 13 | 13 | Definitions | 26.188.02 | Routine | 2026-07-08 20:00 | 2026-07-08 21:00 | Console | Delia | Done | 13 of 13 |
| P-26-073 | W28 | SRV-WIN | 22 | Definitions | 26.188.02 | Routine | 2026-07-08 22:00 | 2026-07-08 23:00 | Console | Delia | Done | 22 of 22 |
| P-26-074 | W28 | OFF-WKS, 2 PCs | 2 | Definitions, repair | Current | Expedited | 2026-07-09 14:00 | 2026-07-14 17:00 | At the desk | Aisha | Done | Both done 10 Jul |
| P-26-075 | W28 | Queens Bend, Fern Bank, Moscow Landing | 3 | Definitions | 26.193.01 | Expedited | 2026-07-13 22:00 | 2026-07-14 04:00 | Satellite | Delia | Done | 14 MB each |
| P-26-076 | W29 | SRV-WIN | 22 | Definitions | 26.195.02 | Routine | 2026-07-15 22:00 | 2026-07-15 23:00 | Console | Delia | Done | 22 of 22 |
| P-26-077 | W30 | SRV-WIN | 22 | Definitions | 26.202.02 | Routine | 2026-07-22 22:00 | 2026-07-22 23:00 | Console | Delia | Done | 22 of 22 |
| P-26-078 | W30 | LB-APP01, LB-EDI01 | 2 | Engine | 7.3.5 | Routine | 2026-07-26 01:00 | 2026-07-26 05:00 | Console | Aisha | Done | App vendor wants the long-term version on these two |
| P-26-079 | W31 | SRV-WIN | 22 | Definitions | 26.209.02 | Routine | 2026-07-29 22:00 | 2026-07-29 23:00 | Console | Delia | Done | 22 of 22 |
| P-26-080 | W32 | SRV-WIN | 22 | Definitions | 26.216.02 | Routine | 2026-08-05 22:00 | 2026-08-05 23:00 | Console | Delia | Done | 22 of 22 |
| P-26-081 | W33 | TRM-CTL, all 14 | 14 | Definitions | 26.223.02 | Routine | 2026-08-12 18:00 | 2026-08-12 21:00 | Console | Delia | Cancelled | Held by Joseph, Corvane notice 12 Aug 11:35. Not rerun. Replaced by P-26-089 and P-26-093 on 13 Aug, newer build |
| P-26-082 | W33 | SRV-WIN | 22 | Definitions | 26.223.02 | Routine | 2026-08-12 22:00 | 2026-08-12 23:00 | Console | Delia | Cancelled | Held by Joseph, Corvane notice 12 Aug 11:35. Not rerun. LB-RDS01 and 02 go 13 Aug (P-26-088), the other 20 join Wed 19 Aug (P-26-109) |
| P-26-083 | W33 | OFF-WKS, 5 PCs with UPD-118 | 5 | Definitions, repair | Current | Emergency | 2026-08-13 13:00 | 2026-08-14 17:00 | At the desk | Aisha | Planned | LB-LT-112, LB-LT-139, LB-WS-017, 038, 052. Reset definitions, then force update. Full package, no restart |
| P-26-084 | W33 | SED-PC07, SLG-PC05 | 2 | Definitions, repair | Current | Emergency | 2026-08-13 13:00 | 2026-08-14 17:00 | Remote | Aisha | Planned | UPD-118. Same repair |
| P-26-085 | W33 | LB-LT-121, LB-WS-023, LB-WS-058 | 3 | Engine | 7.4.2 | Emergency | 2026-08-13 13:00 | 2026-08-14 17:00 | At the desk | Aisha | Planned | 7.2.9 now. One restart, about 15 min. Agree the time with the user |
| P-26-086 | W33 | NBD-PC06, SLG-PC02 | 2 | Engine | 7.4.2 | Emergency | 2026-08-13 13:00 | 2026-08-14 17:00 | Remote | Aisha | Planned | 7.2.9 now. North Bend gate office and Silver Grove lab. One restart, about 15 min |
| P-26-087 | W33 | LB-SFTP01 | 1 | Definitions, repair | Current | Expedited | 2026-08-13 13:00 | 2026-08-13 17:00 | Remote | Aisha | Planned | UPD-118. Limit is Tue 18 Aug, done 13 Aug because it faces the internet. Delia checks for break-in, see PC follow-up |
| P-26-088 | W33 | LB-RDS01, LB-RDS02 | 2 | Definitions | 26.224.03 | Emergency | 2026-08-13 18:00 | 2026-08-13 19:00 | Console | Delia | Planned | Dispatchers read email here. No restart |
| P-26-089 | W33 | TRM-CTL pilot (SED-SCL02) | 1 | Definitions | 26.224.03 | Emergency | 2026-08-13 18:00 | 2026-08-13 20:00 | Console | Delia | Planned | After gates close. Miguel prints a test ticket at 20:00. If it fails, stop and send the USB lock to all 14 instead |
| P-26-090 | W33 | Rabbit Hash | 3 | Policy: USB lock, hold outside attachments | n/a | Emergency | 2026-08-13 18:00 | 2026-08-13 19:00 | Satellite | Delia | Planned | 28 days behind, so 412 MB: too big for satellite. Wheelhouse also on 7.2.9. Locked until Silver Grove, Tue 18 Aug. Tell Gloria first |
| P-26-091 | W33 | Fern Bank, chart PC | 1 | Policy: USB lock | n/a | Emergency | 2026-08-13 18:00 | 2026-08-13 19:00 | Satellite | Delia | Planned | 17 days behind, so 412 MB. Locked until North Bend, Sat 15 Aug. Tell Gloria first |
| P-26-092 | W33 | Four Mile, engine room PC | 1 | Engine | 7.4.2 | Routine | 2026-08-13 18:30 | 2026-08-13 19:30 | Aboard, Sedamsville | Miguel | Planned | Leaves Fri 06:00, back about 26 Aug, so 13 Aug is the safe chance. Definitions already current |
| P-26-093 | W33 | TRM-CTL, other 13 | 13 | Definitions | 26.224.03 | Emergency | 2026-08-13 20:00 | 2026-08-13 22:00 | Console | Delia | Planned | Only after the test ticket is OK. 412 MB full package per terminal |
| P-26-094 | W33 | Sayler Park | 3 | Definitions | 26.225.01 | Emergency | 2026-08-13 21:00 | 2026-08-14 08:00 | Shore Wi-Fi, Sedamsville | Delia | Planned | Satellite down since 9 Aug. In Update First, so no email until current. 14 MB. If not in by 08:00, Miguel goes aboard Friday afternoon |
| P-26-095 | W33 | Dry Ridge | 3 | Definitions | 26.224.03 | Emergency | 2026-08-13 22:00 | 2026-08-14 04:00 | Satellite | Delia | Planned | 11 days behind, 36 MB |
| P-26-096 | W33 | Fern Bank, wheelhouse and engine room | 2 | Definitions | 26.224.03 | Emergency | 2026-08-13 22:00 | 2026-08-14 04:00 | Satellite | Delia | Planned | 8 days behind, 36 MB. Leave MV-FNB-NAV out of this release or it pulls 412 MB |
| P-26-097 | W33 | Laughery Creek, Little Miami, Moscow Landing, Queens Bend | 12 | Definitions | 26.224.03 | Emergency | 2026-08-13 22:00 | 2026-08-14 04:00 | Satellite | Delia | Planned | 14 MB each |
| P-26-098 | W33 | OFF-WKS and TRM-OPS, all | 164 | Definitions | 26.226.01 | Expedited | 2026-08-14 05:00 | 2026-08-18 17:00 | Automatic | Delia | Planned | They take it by themselves. Delia checks the console Friday noon and Tuesday. LB-WS-020, LB-WS-039 and SLG-PC10 last seen Tue 11 Aug: chase if still off Friday |
| P-26-099 | W33 | Big Bone | 3 | Definitions | 26.226.01 (26.225.01 if it is late) | Emergency | 2026-08-14 05:30 | 2026-08-14 13:00 | Shore Wi-Fi, North Bend | Delia | Planned | 20 days behind, 412 MB. If she is not alongside by noon, send the USB lock and attachment hold. If she leaves on 26.225.01, add her to P-26-104 |
| P-26-100 | W33 | Sayler Park | 3 | Definitions | 26.226.01 | Expedited | 2026-08-14 05:30 | 2026-08-15 14:00 | Shore Wi-Fi, Sedamsville | Delia | Planned | Second update while alongside |
| P-26-101 | W33 | Big Bone, engine room PC | 1 | Engine | 7.4.2 | Routine | 2026-08-14 09:00 | 2026-08-14 11:00 | Aboard, North Bend | Miguel | Planned | 7.2.9 now. No later call in the lineup |
| P-26-102 | W33 | Fern Bank | 3 | Definitions | Current, 26.226.01 or later | Emergency | 2026-08-15 10:00 | 2026-08-15 17:00 | Shore Wi-Fi, North Bend | Delia | Planned | Chart PC is past the Emergency date, locked until now. Lift the USB lock once it is current |
| P-26-103 | W33 | TRM-CTL pilot (SED-SCL02) | 1 | Engine | 7.4.2 | Routine | 2026-08-16 06:00 | 2026-08-16 10:00 | At the terminal | Miguel | Planned | First 7.4.2 on a control PC. Restart, test ticket, then watch it Mon 17 and Tue 18 |
| P-26-104 | W33 | Dry Ridge, Four Mile, Laughery Creek, Little Miami, Moscow Landing | 15 | Definitions | 26.226.01 or later | Expedited | 2026-08-16 22:00 | 2026-08-17 04:00 | Satellite | Delia | Planned | Newest certified build 24 h old. 14 MB each. Mon night is spare if a boat misses it |
| P-26-105 | W33 | LB-RDS01, LB-RDS02 | 2 | Definitions | 26.226.01 or later | Expedited | 2026-08-16 22:00 | 2026-08-16 23:00 | Console | Delia | Planned | Newest certified build 24 h old |
| P-26-106 | W33 | Queens Bend | 3 | Definitions | Current, 26.226.01 or later | Expedited | 2026-08-17 11:00 | 2026-08-17 18:00 | Shore Wi-Fi, North Bend | Delia | Planned | Nobody needs to go aboard |
| P-26-107 | W33 | Rabbit Hash | 3 | Definitions | Current, 26.226.01 or later | Emergency | 2026-08-18 09:00 | 2026-08-18 17:00 | Shore Wi-Fi, Silver Grove | Delia | Planned | 412 MB. Past the Emergency date, locked until now |
| P-26-108 | W33 | Rabbit Hash, wheelhouse PC | 1 | Engine | 7.4.2 | Emergency | 2026-08-18 09:00 | 2026-08-18 17:00 | Aboard, Silver Grove | Miguel | Planned | 7.2.9 now. Definitions first, then engine. Lift the USB lock and attachment hold only when both are done |
| P-26-109 | W33 | SRV-WIN | 22 | Definitions | 26.226.01 or later | Routine | 2026-08-19 22:00 | 2026-08-19 23:00 | Console | Delia | Planned | Regular Wednesday push. Newest certified build 24 h old |
| P-26-110 | W33 | Moscow Landing, engine room PC | 1 | Engine | 7.4.2 | Routine | 2026-08-20 08:00 | 2026-08-20 10:00 | Aboard, Sedamsville | Miguel | Planned | 7.2.9 now. Alongside 07:00 to 16:00 |
| P-26-111 | W33 | TRM-CTL, North Bend | 5 | Engine | 7.4.2 | Routine | 2026-08-22 07:00 | 2026-08-22 11:00 | At the terminal | Miguel | Planned | Only if the pilot ran clean. NBD-CNV01 first: the pilot is LTSC 2021, the conveyor and loader PCs are LTSC 2019. Then CNV02, LDR01, SCL01, SCL02 |
| P-26-112 | W33 | LB-SCALEDB | 1 | Engine | 7.3.5 | Routine | 2026-08-23 01:00 | 2026-08-23 05:00 | Console | Aisha | Planned | Server 2012 R2 cannot take 7.4.2. First in the window. Joseph OK 13 Aug. Notice to users Fri 14 Aug |
| P-26-113 | W33 | LB-CAM01, LB-PRT01, LB-TIME01 | 3 | Engine | 7.4.2 | Routine | 2026-08-23 01:00 | 2026-08-23 05:00 | Console | Aisha | Planned | One at a time, after LB-SCALEDB. Not 16 Aug (under 3 business days' notice) or 30 Aug (month-end) |
| P-26-114 | W33 | TRM-CTL, Silver Grove | 4 | Engine | 7.4.2 | Routine | 2026-08-23 06:00 | 2026-08-23 10:00 | At the terminal | Miguel | Planned | SLG-CNV01, LDR01, SCL01, SCL02 |
| P-26-115 | W33 | Point Pleasant | 3 | Definitions | Current | Emergency | 2026-08-28 08:00 | 2026-08-28 17:00 | Shore Wi-Fi, Sedamsville | Delia | Planned | Out of service since 20 Jul. Must be current before work on Sat 29 Aug. 412 MB |
| P-26-116 | W33 | Point Pleasant, engine room PC | 1 | Engine | 7.4.2 | Routine | 2026-08-28 10:00 | 2026-08-28 17:00 | Aboard, Sedamsville | Miguel | Planned | 7.2.9 now |
| P-26-117 | W33 | TRM-CTL, Sedamsville, other 4 | 4 | Engine | 7.4.2 | Routine | 2026-08-30 06:00 | 2026-08-30 10:00 | At the terminal | Miguel | Planned | SED-CNV01, 02, 03, SED-SCL01. Last window before support ends on 31 Aug |
| P-26-118 | W33 | LB-LT-118 | 1 | Engine | 7.4.2 | Emergency |   | 2026-08-31 17:00 | At the desk | Aisha | Planned | 7.2.9, not reporting since 22 Jul. Starts when it is found. Stays in Update First until the engine is done |
| P-26-119 | W33 | Other PCs not reporting | 9 | Definitions | Current | Emergency |   | 2026-08-14 17:00 | Automatic | Aisha | Planned | Start when each comes back. 6 OFF-WKS, 2 TRM-OPS, LB-MAC-03 (Expedited, 18 Aug). Update First until current, see PC follow-up |
| P-26-120 | W33 | TRM-CTL pilot (SED-SCL02) | 1 | Definitions | Newest certified, 24 h old | Routine | 2026-09-09 18:00 | 2026-09-09 20:00 | Console | Delia | Planned | Regular September push. Test ticket at 20:00 |
| P-26-121 | W33 | TRM-CTL, other 13 | 13 | Definitions | Same as pilot | Routine | 2026-09-09 20:00 | 2026-09-09 22:00 | Console | Delia | Planned | Closes Copperwren on the control PCs |

**Sheet: PC follow-up**

| Week opened | PC | Group | Where | Build | Engine | Last check-in | What is wrong | What to do | Who | Due | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W28 | LB-WS-014 | OFF-WKS | Cincinnati office | 26.183.01 | 7.4.2 | 2026-07-09 06:12 | Update error UPD-118 | Reset definitions, force update | Aisha | 2026-07-14 | Closed 10 Jul |
| W28 | LB-LT-143 | OFF-WKS | Cincinnati office | 26.180.02 | 7.4.0 | 2026-07-09 05:58 | Update error UPD-118 | Reset definitions, force update | Aisha | 2026-07-14 | Closed 10 Jul |
| W29 | LB-LT-104 | OFF-WKS | Cincinnati office | 26.195.02 | 7.4.2 | 2026-07-14 16:32 | Not reporting | In Update First. Keep looking. If not found by 21 Aug, ask Joseph whether to treat it as lost | Aisha | 2026-08-14 | Open. Moved 17 Jul. Spare, not found yet. 13 Aug: still not reporting, 30 days. Open to Grainlatch |
| W30 | NBD-PC09 | TRM-OPS | North Bend | 26.198.01 | 7.4.2 | 2026-07-17 15:20 | Not reporting | Move to Update First | Aisha |   | Closed 27 Jul. Back and current |
| W30 | MV-PTP (3 PCs) | BOAT | M/V Point Pleasant | 26.200.01 | Mixed | 2026-07-20 09:39 | Not reporting | Move to Update First. Definitions on all 3 and engine on MV-PTP-ENG at Sedamsville before she works | Miguel | 2026-08-28 | Open. 13 Aug: still powered off. Due in Fri 28 Aug 08:00, back to work Sat 29 Aug |
| W31 | LB-LT-118 | OFF-WKS | Cincinnati office | 26.203.01 | 7.2.9 | 2026-07-22 07:54 | Not reporting | In Update First. Find it, then definitions and engine 7.4.2. Keep it in Update First until the engine is done | Aisha | 2026-08-14 | Open. Moved 30 Jul. 13 Aug: still not reporting. Engine 7.2.9, no new definitions from 1 Sep |
| W31 | LB-WS-061 | OFF-WKS | Cincinnati office | 26.205.02 | 7.4.2 | 2026-07-24 14:53 | Not reporting | In Update First. Ask Engineering again | Aisha | 2026-08-14 | Open. Moved 30 Jul. 13 Aug: still not reporting. Open to Grainlatch |
| W31 | NBD-PC11 | TRM-OPS | North Bend | 26.208.01 | 7.4.2 | 2026-07-27 07:19 | Not reporting | In Update First. Ask the shift lead or Caleb Burton. No USB sticks until current | Aisha | 2026-08-14 | Open. Moved 30 Jul. 13 Aug: still not reporting. Open to Grainlatch and Pallbind |
| W32 | LB-LT-112 | OFF-WKS | Cincinnati office | 26.212.02 | 7.4.2 | 2026-08-06 06:11 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. Forced 7 Aug, still on 26.212.02. 13 Aug: checked in 05:35, still 26.212.02. Forcing alone does not fix UPD-118 |
| W32 | LB-LT-131 | OFF-WKS | Cincinnati office | 26.215.02 | 7.4.2 | 2026-08-03 16:39 | Not reporting | In Update First. Ask Engineering again | Aisha | 2026-08-14 | Open. Moved 6 Aug. 13 Aug: still not reporting. Open to Grainlatch |
| W32 | LB-LT-147 | OFF-WKS | Cincinnati office | 26.210.02 | 7.4.2 | 2026-07-29 16:43 | Not reporting | In Update First. Ask Crewing again | Aisha | 2026-08-14 | Open. Moved 6 Aug. 13 Aug: still not reporting. Open to Grainlatch |
| W32 | LB-MAC-03 | MAC | Cincinnati office | 26.210.02 | 7.4.2 | 2026-07-29 17:16 | Not reporting | In Update First. Ask Marketing again | Aisha | 2026-08-18 | Open. Moved 6 Aug. 13 Aug: still not reporting. Open to Quillsnare |
| W33 | LB-SFTP01 | SRV-LNX | Cincinnati office | 26.218.01 | 7.4.2 | 2026-08-13 06:10 | Update error UPD-118 | Run sudo cvctl defs reset, then force update. Delia: check authorized\_keys on every account and the pam\_unix.so hash against CTB-26-0330 | Aisha | 2026-08-18 | Open. New. Doing it 13 Aug. If the check finds anything, take it off the internet and call Joseph |
| W33 | LB-LT-139 | OFF-WKS | Cincinnati office | 26.223.01 | 7.4.2 | 2026-08-13 05:58 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | LB-WS-017 | OFF-WKS | Cincinnati office | 26.221.01 | 7.4.2 | 2026-08-13 05:53 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | LB-WS-038 | OFF-WKS | Cincinnati office | 26.216.02 | 7.4.2 | 2026-08-13 06:07 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | LB-WS-052 | OFF-WKS | Cincinnati office | 26.222.02 | 7.4.2 | 2026-08-13 05:43 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | SED-PC07 | TRM-OPS | Sedamsville | 26.217.02 | 7.4.2 | 2026-08-13 06:08 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update. No USB sticks until current | Aisha | 2026-08-14 | Open. New. Open to Grainlatch and Pallbind |
| W33 | SLG-PC05 | TRM-OPS | Silver Grove | 26.222.01 | 7.3.5 | 2026-08-13 06:10 | Update error UPD-118 | Run cvctl defs reset as administrator, then force update | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | LB-LT-121 | OFF-WKS | Cincinnati office | 26.224.03 | 7.2.9 | 2026-08-13 04:17 | Engine 7.2.9. Build is current but misses Grainlatch | Upgrade to 7.4.2, agree the restart with Sales | Aisha | 2026-08-14 | Open. New |
| W33 | LB-WS-023 | OFF-WKS | Cincinnati office | 26.224.03 | 7.2.9 | 2026-08-13 04:10 | Engine 7.2.9. Build is current but misses Grainlatch | Upgrade to 7.4.2, agree the restart with Billing | Aisha | 2026-08-14 | Open. New |
| W33 | LB-WS-058 | OFF-WKS | Cincinnati office | 26.224.03 | 7.2.9 | 2026-08-13 04:02 | Engine 7.2.9. Build is current but misses Grainlatch | Upgrade to 7.4.2, agree the restart with Crewing | Aisha | 2026-08-14 | Open. New |
| W33 | NBD-PC06 | TRM-OPS | North Bend | 26.224.03 | 7.2.9 | 2026-08-13 04:14 | Engine 7.2.9. Build is current but misses Grainlatch | Upgrade to 7.4.2, agree the restart with the gate office | Aisha | 2026-08-14 | Open. New |
| W33 | SLG-PC02 | TRM-OPS | Silver Grove | 26.224.03 | 7.2.9 | 2026-08-13 04:33 | Engine 7.2.9. Build is current but misses Grainlatch | Upgrade to 7.4.2, agree the restart with the lab | Aisha | 2026-08-14 | Open. New |
| W33 | LB-LT-109 | OFF-WKS | Cincinnati office | 26.222.01 | 7.4.2 | 2026-08-10 07:17 | Not reporting | Move to Update First. Ask Billing | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | LB-LT-126 | OFF-WKS | Cincinnati office | 26.219.02 | 7.4.2 | 2026-08-07 16:39 | Not reporting | Move to Update First. Ask Customer Service | Aisha | 2026-08-14 | Open. New. Open to Grainlatch |
| W33 | SED-PC16 | TRM-OPS | Sedamsville | 26.218.02 | 7.4.0 | 2026-08-06 14:42 | Not reporting | Move to Update First. Ask the shift lead or Layla Carroll. No USB sticks until current | Aisha | 2026-08-14 | Open. New. Open to Grainlatch and Pallbind |
| W33 | MV-SYP (3 PCs) | BOAT | M/V Sayler Park | 26.219.02 | 7.4.2 | 2026-08-09 01:47 | Not reporting | Satellite down. Move to Update First. Updates over shore Wi-Fi at Sedamsville 13 Aug | Miguel | 2026-08-14 | Open. New. Arrives about 21:00. Wheelhouse open to Grainlatch |
| W33 | MV-RBH (3 PCs) | BOAT | M/V Rabbit Hash | 26.196.01 | Mixed | 2026-08-13 06:13 | 28 days behind, too big for satellite. Wheelhouse on engine 7.2.9 | USB lock and attachment hold 13 Aug. Update all 3 and the wheelhouse engine at Silver Grove, then lift both | Miguel | 2026-08-14 | Open. New. Will miss the date. Fixed Tue 18 Aug |
| W33 | MV-FNB-NAV | BOAT-OPS | M/V Fern Bank | 26.207.01 | 7.4.2 | 2026-08-13 04:34 | 17 days behind, too big for satellite | USB lock 13 Aug. Update at North Bend, then lift it | Delia | 2026-08-14 | Open. New. Will miss the date. Fixed Sat 15 Aug |
| W33 | NBD-PC02 | TRM-OPS | North Bend | 26.224.01 | 7.4.2 | 2026-08-12 10:58 | Withdrawn build 26.224.01, 1 item in quarantine | Switch it on and let it update. wtprint.dll should release itself in 15 min. If not, release it in the console and restart the print spooler. Print a ticket | Aisha | 2026-08-14 | Open. New |
| W33 | SED-PC03 | TRM-OPS | Sedamsville | 26.224.01 | 7.3.5 | 2026-08-12 09:33 | Withdrawn build 26.224.01, 1 item in quarantine | Switch it on and let it update. wtprint.dll should release itself in 15 min. If not, release it in the console and restart the print spooler. Print a ticket | Aisha | 2026-08-14 | Open. New |
| W33 | SED-PC12 | TRM-OPS | Sedamsville | 26.224.01 | 7.3.5 | 2026-08-12 09:59 | Withdrawn build 26.224.01, off since Wed morning | Get it switched on. Check it moves to 26.224.02 or later | Aisha | 2026-08-14 | Open. New |
| W33 | SLG-PC09 | TRM-OPS | Silver Grove | 26.224.01 | 7.4.2 | 2026-08-12 10:00 | Withdrawn build 26.224.01, off since Wed morning | Get it switched on. Check it moves to 26.224.02 or later | Aisha | 2026-08-14 | Open. New |
| W33 | LB-LT-133 | OFF-WKS | Cincinnati office | 26.224.01 | 7.4.0 | 2026-08-12 10:17 | Withdrawn build 26.224.01, off since Wed morning | Get it switched on. Check it moves to 26.224.02 or later | Aisha | 2026-08-14 | Open. New |
| W33 | LB-WS-009 | OFF-WKS | Cincinnati office | 26.224.01 | 7.4.2 | 2026-08-12 11:04 | Withdrawn build 26.224.01, off since Wed morning | Get it switched on. Check it moves to 26.224.02 or later | Aisha | 2026-08-14 | Open. New |
| W33 | LB-WS-044 | OFF-WKS | Cincinnati office | 26.224.01 | 7.4.0 | 2026-08-12 10:10 | Withdrawn build 26.224.01, off since Wed morning | Get it switched on. Check it moves to 26.224.02 or later | Aisha | 2026-08-14 | Open. New |

**Sheet: Groups**

| Group | What it is | PCs | Email | Web | USB drives | Open to internet | Definitions | Notes |
|---|---|---|---|---|---|---|---|---|
| OFF-WKS | Office PCs and laptops | 118 | Yes | Yes | Blocked | No | Automatic, every 4 hours |   |
| TRM-OPS | Terminal office, gate and yard PCs | 46 | Yes | Yes | Yes | No | Automatic, every 4 hours | Contractors hand over survey and inspection files on USB |
| TRM-CTL | Truck scale, conveyor and barge loader control PCs | 14 | No | No | Yes | No | Held. Second Wednesday of the month | Contractors load project files from USB |
| BOAT-WHL | Wheelhouse PCs | 11 | Yes | Yes | Yes | No | Shore Wi-Fi, or satellite when released | Update relay for the boat |
| BOAT-OPS | Chart and engine room PCs on the boats | 22 | No | No | Yes | No | From the wheelhouse PC | Chart updates come on USB |
| SRV-WIN | Windows servers | 22 | No | No | Blocked | No | Held. Every Wednesday | Exception: LB-RDS01 and LB-RDS02. Dispatchers read email and browse on these two, so treat them like OFF-WKS |
| SRV-LNX | Linux servers | 6 | No | No | Blocked | No | Automatic, every 4 hours | Exception: LB-SFTP01 takes SSH from the internet for customer file drops |
| MAC | Marketing and executive Macs | 5 | Yes | Yes | Blocked | No | Automatic, every 4 hours |   |

## note\_to\_George\_and\_Gloria\_2026-08-13.docx

[Open the file](output/note_to_George_and_Gloria_2026-08-13.docx) · Word document, 38 KB

**To:** George Riley, Terminals; Gloria Ramirez, Port Captain **From:** Delia Ryan, IT **Date:** Thursday, August 13, 2026

**Subject:** Virus updates on the control PCs and boats, starting 18:00 tonight

Two viruses are hitting companies like ours. One spreads on USB sticks; it blanked the conveyor screens at a bulk terminal and shut it down for 19 hours. The other comes by email as a ZIP file that looks like barge release or demurrage paperwork, sometimes from a real customer’s address. It has hit two barge lines. We start updating tonight.

#### George: control PCs (scales, conveyors, barge loaders)

| **When**                       | **Where**                               | **What happens**                                                                                                                       |
|--------------------------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Tonight**, 18:00 to 22:00    | All 14 control PCs, all three terminals | Virus update, no restart. One Sedamsville scale PC goes first. Miguel prints a test ticket at 20:00, then we do the rest.              |
| **Sun Aug 16**, 06:00 to 10:00 | Sedamsville, that same scale PC         | New version of the antivirus program, with one restart. Miguel is on site. We watch it for two working days before doing the others.   |
| **Sat Aug 22**, 07:00 to 11:00 | North Bend, all 5 control PCs           | Same, with Miguel on site.                                                                                                             |
| **Sun Aug 23**, 06:00 to 10:00 | Silver Grove, all 4 control PCs         | Same, with Miguel on site. Earlier, between 01:00 and 05:00, the scale ticket, time clock, camera and print servers each restart once. |
| **Sun Aug 30**, 06:00 to 10:00 | Sedamsville, the other 4 control PCs    | Same, with Miguel on site.                                                                                                             |

**Please:**

- Leave every control PC switched on tonight.

- Keep all USB sticks, contractors’ included, out of the control PCs until I confirm Friday morning that they are done.

- Have each terminal print a test ticket on both scales before the first truck on Friday. Call the help desk if one fails.

- On the weekend dates, keep the equipment stopped while Miguel works on its PC. Each one restarts once and takes about 15 minutes.

#### Gloria: boats

| **Boat**                        | **When and where**                           | **What happens**                                                                                                                                                                                 |
|---------------------------------|----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Rabbit Hash**                 | Tonight 18:00 until Tue Aug 18, Silver Grove | USB ports are off on all three PCs and email attachments from outside are held. On Tuesday from 09:00 Miguel comes aboard, updates the PCs and restarts the wheelhouse PC. Then both are lifted. |
| **Fern Bank**                   | Tonight 18:00 until Sat Aug 15, North Bend   | USB ports are off on the chart PC until it updates at the dock. The other two PCs update tonight by satellite.                                                                                   |
| **Four Mile**                   | Tonight 18:30, Sedamsville                   | Miguel aboard for an hour. Engine room PC restarts once.                                                                                                                                         |
| **Sayler Park**                 | Tonight on arrival, about 21:00, Sedamsville | Updates at the dock. No email or internet on her PCs until that finishes.                                                                                                                        |
| **Big Bone**                    | Fri Aug 14, 05:30 to 13:00, North Bend       | All three PCs update at the dock. Miguel aboard at 09:00; engine room PC restarts once.                                                                                                          |
| **Moscow Landing**              | Thu Aug 20, 08:00, Sedamsville               | Miguel aboard. Engine room PC restarts once.                                                                                                                                                     |
| **Point Pleasant**              | Fri Aug 28, Sedamsville                      | All three PCs update, Miguel aboard. Must be done before she works on Saturday.                                                                                                                  |
| **By satellite**, nothing to do | 22:00 to 04:00, tonight and Sunday night     | Tonight: Dry Ridge, Fern Bank, Laughery Creek, Little Miami, Moscow Landing, Queens Bend. Sunday: the same without Fern Bank and Queens Bend (they update at the dock), plus Four Mile.          |

**Please:**

- Tell Rabbit Hash and Fern Bank before 18:00 tonight. If either needs a chart update from a USB stick before she docks, call me first.

- Ask all crews to leave their PCs on overnight. The wheelhouse PC passes the update to the other two.

- Ask captains not to open ZIP files or links about releases, demurrage or fleeting, even from customers they know. Phone the customer or Dispatch to check.

- Tell me if Big Bone, Rabbit Hash or Point Pleasant will be late, or will leave early.

**If a screen goes blank, folders turn into shortcuts, or someone opened one of those emails:** stop using that PC, unplug its network cable if you can reach it, and call the help desk right away.
