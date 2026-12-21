# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IS-14\_antivirus\_update\_standard.docx

[Open the file](inputs/IS-14_antivirus_update_standard.docx) · Word document, 38 KB

Ludlow Bend Barge & Terminal Co. \| IS-14, revision 5 \| 2 March 2026 \| Owner: Joseph Brown, IT Manager

#### 1. Weekly review

Every Thursday the security analyst reads the week's malware reports (the Corvane bulletin, IWISG and the regional digest), compares them with what our computers are running, and decides what has to be updated and when. The result goes in the antivirus update log.

Office PCs, terminal PCs, Macs and Linux servers update their definitions by themselves. Windows servers, control PCs and boats away from our terminals wait for us to release a build. Engine versions change only when we release them, everywhere.

#### 2. Making the call

Make the call for each threat against each policy group. The Groups tab in the log shows how each group can be reached.

| **Call**      | **When it applies**                                                                                                                                                        |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **No action** | The threat does not run on anything in the group, or the build and engine already on the computers detect it.                                                              |
| **Routine**   | It runs on the group and is not detected yet, but it is not active, or its way in is closed for the group.                                                                 |
| **Expedited** | It runs on the group, is not detected yet, is active (confirmed infections in the last 30 days), and its way in is open for the group.                                     |
| **Emergency** | Everything under Expedited, and either it has hit a barge, terminal, rail or trucking company in the last 30 days, or it is known to end in ransomware or destroyed files. |

If only some computers in a group are behind, the call applies to those computers. Where a computer gets different calls for different threats, work to the most urgent.

#### 3. Timing

| **Call**      | **Definitions**                                                                                                                                          |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Emergency** | Start the same day. Finished by 17:00 the next business day.                                                                                             |
| **Expedited** | Finished within 3 business days after the review.                                                                                                        |
| **Routine**   | Next regular push. Windows servers: every Wednesday, 22:00. Control PCs: second Wednesday of the month, 20:00. Boats: next call at one of our terminals. |

A regular push that was held is not rerun. It joins the next regular push unless the weekly review calls for something sooner.

#### 4. Which build

For anything we release ourselves (Windows servers, control PCs and satellite pushes to boats), use the newest certified build that has been out at least 24 hours when the push starts. Groups that update by themselves, and boats on shore Wi-Fi, take the current certified build. Rapid release builds are for Emergency calls only, and only if no certified build has the detection.

Control PCs: send definitions to the computer tagged PILOT first, after the gates close. Leave it two hours and print a test ticket. Then send to the rest.

#### 5. Engine upgrades

Use the current engine version the computer's operating system supports. Every engine upgrade needs a restart, so:

- **Office and terminal PCs:** the help desk arranges it with the user. If the engine is what leaves the PC open to a threat, the call in section 2 sets the deadline.

- **Windows servers:** Sundays 01:00 to 05:00, with at least 3 business days' notice and the IT Manager's OK. No changes from the 28th to the 2nd (month-end close).

- **Control PCs:** only in the terminal's maintenance window.

- **Boats:** only at one of our terminals, with a technician aboard.

If a version has not run in a policy group before, put it on the PILOT computer first and give it two full business days before the rest of the group.

#### 6. Boats

The wheelhouse PC is the update relay for the boat. At one of our terminals the boat updates over shore Wi-Fi. Away from them, updates go by satellite, only when we release a build, between 22:00 and 04:00, and up to 50 MB per boat per night. Anything bigger waits for a terminal call.

#### 7. Computers that cannot make the deadline

- **Boats under way:** send the USB lock policy to every PC aboard that is open to a USB threat. Have external attachments held on the boat's mailbox if the threat comes by email. These are small policy changes and go over satellite. Lift them once the PC is updated.

- **Computers not reporting:** move them to the Update First network group, so that when they come back they reach only the update server until they are current.

- **Boats out of service:** update before the boat goes back to work.

#### 8. Who does what

| **Who**                           | **Does**                                                                                           |
|-----------------------------------|----------------------------------------------------------------------------------------------------|
| **Security analyst**              | Makes the calls, releases definition builds and policies from the console, keeps the log           |
| **Help desk (Aisha Peters)**      | Repairs, restarts and engine upgrades on PCs, Macs and servers; follows up computers not reporting |
| **Field tech (Miguel Sorensen)**  | Work aboard boats and on control PCs                                                               |
| **Terminals (George Riley)**      | Told before any work on control PCs or scale PCs                                                   |
| **Port captain (Gloria Ramirez)** | Told before any work aboard a boat or any change a crew will notice                                |

## IWISG\_flash\_2026-031.eml

[Open the file](inputs/IWISG_flash_2026-031.eml) · email, 2 KB

```
From: IWISG Alerts <alerts@iwisg-members.org>
To: IWISG Members <members@iwisg-members.org>
Date: Wed, 12 Aug 2026 15:22:08 -0500
Subject: [IWISG] Flash 2026-031: TowLine loader and USB worm at member sites

INLAND WATERWAYS INFORMATION SHARING GROUP
Flash 2026-031        Wednesday 12 August 2026
Share within your company. Do not post publicly.

Two things this week. Both are from members, both confirmed.

1) TOWLINE LOADER, BY EMAIL

Two member barge lines, one on the Upper Mississippi and one on the Ohio,
have had TowLine infections since Saturday 8 August. In both cases it came in
as a ZIP attached to an email about a barge release or a demurrage invoice.
The sender was a real customer whose mailbox had been taken over, so the
messages passed the usual sender checks.

The Ohio River member caught it on one office PC. The other did not. They
lost their dispatch and crewing servers to ransomware on Tuesday morning and
are running the boats by phone and radio.

One of the first PCs hit was a wheelhouse computer. The captain was expecting
a release for the tow he was building.

Subjects seen:
   Barge release - please confirm
   RE: Demurrage invoice, July
   Updated fleeting instructions

Attachment:  Barge_Release_0807.zip
SHA-256:     e21fe276df6518ca5171b92fde963484b56b97e9604cbacc4d8581b7d330b119

2) USB WORM AT A BULK TERMINAL

A Lower Mississippi bulk terminal reports a worm brought in on a conveyor
contractor's USB stick on Monday 3 August. Three days later the operator
screens on two conveyor PCs were blank and the project files had been
overwritten. The PCs had no internet or email. Their antivirus definitions
were about six weeks old. The terminal was down for 19 hours.

The member's vendor calls it Pallbind.

File:        drvmgr.exe
SHA-256:     181100f598c847ffd970694eb2e7d7f5d7c1d40ddb7bd3052a404845995ebeb7

Boats should watch for this too. The same contractor sticks and chart-update
sticks go from boat to boat.

If you have seen either one, reply to alerts@iwisg-members.org. We take names
off before we share anything.

IWISG Alerts Desk
```

## OVCW\_digest\_2026-08-12.txt

[Open the file](inputs/OVCW_digest_2026-08-12.txt) · text, 2 KB

```
OHIO VALLEY CYBER WATCH
Weekly digest no. 412                      Wednesday 12 August 2026
For IT and security staff in Ohio, Kentucky and Indiana
======================================================================

1. HARROW9 RANSOMWARE, NEW SAMPLES
   Reported by: a school district and a dental group, both in Indiana
   Systems:     Windows
   Way in:      VPN logins without a second factor
   The samples are new but behave like the ones from June. Check that
   your antivirus vendor covers the August files.

2. TOLLFISH ON ANDROID PHONES
   Reported by: three credit unions
   Systems:     Android
   Way in:      Text message about an unpaid road toll, with a link to
                an app outside the Play store
   Steals bank logins and text-message codes.

3. SIGNPOST PHISHING KIT
   Reported by: about 20 organizations in the region
   Systems:     Any browser
   Way in:      Email with a link to a fake document-signing page
   Collects Microsoft 365 logins. No file is dropped on the computer.

4. SQL SERVER BREAK-INS (TARNHOOK)
   Reported by: a web hosting company and a county office
   Systems:     Windows with Microsoft SQL Server
   Way in:      Port 1433 open to the internet, weak sa password
   Both victims found it because the server fans were running flat out.

5. DUNFELL IS BACK
   Reported by: two law firms and a property manager
   Systems:     Windows with Microsoft Office
   Way in:      Email with a Word document that asks for macros
   The documents appear to be the same ones used in late 2024.

6. FAKE MEETING APP ON MACS
   Reported by: a design studio and a university department
   Systems:     macOS
   Way in:      Calendar invitation linking to an app called MeetBridge
   Some vendors call this Quillsnare.

----------------------------------------------------------------------
NOTHING NEW THIS WEEK: card skimmers, router botnets
NEXT DIGEST: Wednesday 19 August
======================================================================
```

## av\_update\_log\_2026.xlsx

[Open the file](inputs/av_update_log_2026.xlsx) · Excel workbook, 12 KB

**Sheet: Threat review**

| Week | Reviewed | Threat | Also called | Source | Runs on | Way in | Detected from build | Active? | Our trade, or destructive? | Who is open to it | Call | Due | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W28 | 2026-07-09 | Vetchling |   | CTB-26-0288 | Windows | Email | 26.187.02 | Yes | No | OFF-WKS: 2 PCs with a failed update. BOAT-WHL: 3 boats | Expedited | 2026-07-14 | Desk repairs the 2 PCs. Boats by satellite. Everyone else already covered. | DR |
| W28 | 2026-07-09 | Rooklift |   | CTB-26-0289 | Linux | SSH from internet | 26.186.01 | Yes | No | None | No action |   | All 6 Linux servers past 26.186.01. | DR |
| W28 | 2026-07-09 | Marrowbyte |   | OVCW 407 | Windows | VPN login | 26.150.01 | Yes | Ransomware | None | No action |   | Detected since May. | DR |
| W29 | 2026-07-16 | Sandpiper | IISPipe | CTB-26-0296, OVCW 408 | Windows Server (IIS) | Web server open to internet | 26.194.02 | Yes | No | SRV-WIN covered by the 15 Jul push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. | DR |
| W29 | 2026-07-16 | Fennelbot |   | OVCW 408 | Android | App store link | n/a | Yes | No | None | No action |   | Phones are in MDM, not in Corvane. | DR |
| W30 | 2026-07-23 | Oxbowl |   | CTB-26-0304 | Windows with SQL Server | SQL open to internet | 26.201.02 | Yes | No | SRV-WIN covered by the 22 Jul push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. | DR |
| W30 | 2026-07-23 | Larkspit |   | OVCW 409 | Windows | Email, Word macro | 23.118.01 | Yes | No | None | No action |   | Old one. Detected since 2023. | DR |
| W31 | 2026-07-30 | Cinderlane |   | CTB-26-0311, OVCW 410 | macOS | Web | 26.208.02 | Yes | No | None | No action |   | All 5 Macs past 26.208.02. | DR |
| W31 | 2026-07-30 | Pumicebox |   | CTB-26-0313 | Linux | Web server open to internet | 26.206.01 | Yes | No | None | No action |   |   | DR |
| W32 | 2026-08-06 | Wickerjack |   | CTB-26-0320 | Windows Server (IIS) | Web server open to internet | 26.215.02 | Yes | No | SRV-WIN covered by the 5 Aug push. TRM-CTL not detected, no way in | Routine | 2026-08-12 | Goes with the August control PC push. | DR |
| W32 | 2026-08-06 | Pewterfin |   | OVCW 411 | Android | Text message link | n/a | Yes | No | None | No action |   |   | DR |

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
| P-26-081 | W33 | TRM-CTL, all 14 | 14 | Definitions | 26.223.02 | Routine | 2026-08-12 18:00 | 2026-08-12 21:00 | Console | Delia | Held | Held by Joseph, Corvane notice 12 Aug 11:35 |
| P-26-082 | W33 | SRV-WIN | 22 | Definitions | 26.223.02 | Routine | 2026-08-12 22:00 | 2026-08-12 23:00 | Console | Delia | Held | Held by Joseph, Corvane notice 12 Aug 11:35 |

**Sheet: PC follow-up**

| Week opened | PC | Group | Where | Build | Engine | Last check-in | What is wrong | What to do | Who | Due | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W28 | LB-WS-014 | OFF-WKS | Cincinnati office | 26.183.01 | 7.4.2 | 2026-07-09 06:12 | Update error UPD-118 | Reset definitions, force update | Aisha | 2026-07-14 | Closed 10 Jul |
| W28 | LB-LT-143 | OFF-WKS | Cincinnati office | 26.180.02 | 7.4.0 | 2026-07-09 05:58 | Update error UPD-118 | Reset definitions, force update | Aisha | 2026-07-14 | Closed 10 Jul |
| W29 | LB-LT-104 | OFF-WKS | Cincinnati office | 26.195.02 | 7.4.2 | 2026-07-14 16:32 | Not reporting | Move to Update First. Find out who has it | Aisha |   | Open. Moved 17 Jul. Spare, not found yet |
| W30 | NBD-PC09 | TRM-OPS | North Bend | 26.198.01 | 7.4.2 | 2026-07-17 15:20 | Not reporting | Move to Update First | Aisha |   | Closed 27 Jul. Back and current |
| W30 | MV-PTP (3 PCs) | BOAT | M/V Point Pleasant | 26.200.01 | Mixed | 2026-07-20 09:39 | Not reporting | Boat in dry dock, power off | Miguel |   | Open |
| W31 | LB-LT-118 | OFF-WKS | Cincinnati office | 26.203.01 | 7.2.9 | 2026-07-22 07:54 | Not reporting | Move to Update First. Ask the department | Aisha |   | Open. Moved 30 Jul |
| W31 | LB-WS-061 | OFF-WKS | Cincinnati office | 26.205.02 | 7.4.2 | 2026-07-24 14:53 | Not reporting | Move to Update First. Ask the department | Aisha |   | Open. Moved 30 Jul |
| W31 | NBD-PC11 | TRM-OPS | North Bend | 26.208.01 | 7.4.2 | 2026-07-27 07:19 | Not reporting | Move to Update First. Ask the shift lead | Aisha |   | Open. Moved 30 Jul |
| W32 | LB-LT-112 | OFF-WKS | Cincinnati office | 26.212.02 | 7.4.2 | 2026-08-06 06:11 | Update error UPD-118 | Force update | Aisha | 2026-08-12 | Open. Forced 7 Aug, still on 26.212.02 |
| W32 | LB-LT-131 | OFF-WKS | Cincinnati office | 26.215.02 | 7.4.2 | 2026-08-03 16:39 | Not reporting | Move to Update First. Ask the department | Aisha |   | Open. Moved 6 Aug |
| W32 | LB-LT-147 | OFF-WKS | Cincinnati office | 26.210.02 | 7.4.2 | 2026-07-29 16:43 | Not reporting | Move to Update First. Ask the department | Aisha |   | Open. Moved 6 Aug |
| W32 | LB-MAC-03 | MAC | Cincinnati office | 26.210.02 | 7.4.2 | 2026-07-29 17:16 | Not reporting | Move to Update First. Ask Marketing | Aisha |   | Open. Moved 6 Aug |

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

## boat\_and\_terminal\_lineup\_2026-08-13.xlsx

[Open the file](inputs/boat_and_terminal_lineup_2026-08-13.xlsx) · Excel workbook, 7 KB

**Sheet: Boats**

| Boat lineup, Thursday 13 August 2026, 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| G. Ramirez, Port Captain. Times are Eastern and are estimates except where a boat is alongside. River miles are Ohio River. |   |   |   |   |   |   |
| Boat (M/V) | Where now | Satellite | Next call at our terminals | Arrives | Leaves | Remarks |
| Dry Ridge | Up, 12 loads, mile 934 | OK | North Bend | 2026-08-22 07:00 | 2026-08-22 19:00 |   |
| Big Bone | Up, 6 loads, mile 538 | OK | North Bend | 2026-08-14 05:30 | 2026-08-14 13:00 | Crew change |
| Rabbit Hash | Up, 15 loads, mile 918 | OK | Silver Grove | 2026-08-18 09:00 | 2026-08-18 20:00 |   |
| Fern Bank | Up, 9 loads, mile 655 | OK | North Bend | 2026-08-15 10:00 | 2026-08-15 17:00 |   |
| Four Mile | Alongside at Sedamsville since Tue 11 Aug | OK | Sedamsville, there now | 2026-08-11 16:00 | 2026-08-14 06:00 | Then down to Paducah. Back about 26 Aug |
| Laughery Creek | Down, 12 empties, mile 792 | OK | Sedamsville | 2026-08-24 08:00 | 2026-08-24 18:00 |   |
| Little Miami | Up, 10 loads, mile 336 | OK | Silver Grove | 2026-08-21 14:00 | 2026-08-22 06:00 |   |
| Moscow Landing | Up, 8 loads, mile 311 | OK | Sedamsville | 2026-08-20 07:00 | 2026-08-20 16:00 |   |
| Queens Bend | Down, 14 empties, mile 202 | OK | North Bend | 2026-08-17 11:00 | 2026-08-17 18:00 | Fuel and groceries only |
| Sayler Park | Down, light boat, mile 428 | Down since Sun 9 Aug | Sedamsville | 2026-08-13 21:00 | 2026-08-15 14:00 | Antenna being replaced Fri 14 Aug |
| Point Pleasant | Dry dock, Louisville. Power off since 20 Jul | Off | Sedamsville | 2026-08-28 08:00 | 2026-08-29 12:00 | Being towed up. Back to work Sat 29 Aug |

**Sheet: Terminals**

| Terminal hours and maintenance windows, August 2026 |   |   |   |   |
|---|---|---|---|---|
| G. Riley, Terminals |   |   |   |   |
| Terminal | Truck gates open | Maintenance windows | Control PCs | Terminal lead |
| Sedamsville | Mon to Fri, 06:00 to 18:00 | Sun 16 Aug 06:00 to 10:00<br>Sun 30 Aug 06:00 to 10:00 | 2 scales, 3 conveyor PCs | Layla Carroll |
| North Bend | Mon to Fri, 06:00 to 18:00 | Sat 22 Aug 07:00 to 11:00 | 2 scales, 2 conveyor PCs, barge loader | Caleb Burton |
| Silver Grove | Mon to Fri, 06:00 to 18:00 | Sun 23 Aug 06:00 to 10:00 | 2 scales, 1 conveyor PC, barge loader | Jacob Henry |

## corvane\_console\_export\_2026-08-13.csv

[Open the file](inputs/corvane_console_export_2026-08-13.csv) · CSV table, 31 KB

| HostName | PolicyGroup | Site | UsedBy | OS | EngineVersion | DefBuild | LastCheckIn | LastDefUpdate | DefUpdateMode | RealTimeProtection | Tags | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MV-BGB-ENG | BOAT-OPS | M/V Big Bone | Engine room | Windows 10 IoT LTSC 2021 | 7.2.9 | 26.204.01 | 2026-08-13 04:36 | 2026-07-23 07:38 | Shore/relay | On |   | OK |
| MV-BGB-NAV | BOAT-OPS | M/V Big Bone | Charts | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.204.01 | 2026-08-13 05:09 | 2026-07-23 06:35 | Shore/relay | On |   | OK |
| MV-DRG-ENG | BOAT-OPS | M/V Dry Ridge | Engine room | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.213.01 | 2026-08-13 05:21 | 2026-08-01 06:23 | Shore/relay | On |   | OK |
| MV-DRG-NAV | BOAT-OPS | M/V Dry Ridge | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.213.01 | 2026-08-13 05:41 | 2026-08-01 06:18 | Shore/relay | On |   | OK |
| MV-FMI-ENG | BOAT-OPS | M/V Four Mile | Engine room | Windows 10 IoT LTSC 2021 | 7.2.9 | 26.224.03 | 2026-08-13 06:04 | 2026-08-12 18:37 | Shore/relay | On |   | OK |
| MV-FMI-NAV | BOAT-OPS | M/V Four Mile | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.224.03 | 2026-08-13 06:06 | 2026-08-12 16:01 | Shore/relay | On |   | OK |
| MV-FNB-ENG | BOAT-OPS | M/V Fern Bank | Engine room | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.216.02 | 2026-08-13 05:31 | 2026-08-04 15:49 | Shore/relay | On |   | OK |
| MV-FNB-NAV | BOAT-OPS | M/V Fern Bank | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.207.01 | 2026-08-13 04:34 | 2026-07-26 06:31 | Shore/relay | On |   | OK |
| MV-LGC-ENG | BOAT-OPS | M/V Laughery Creek | Engine room | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.218.02 | 2026-08-13 05:07 | 2026-08-06 15:48 | Shore/relay | On |   | OK |
| MV-LGC-NAV | BOAT-OPS | M/V Laughery Creek | Charts | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.218.02 | 2026-08-13 05:52 | 2026-08-06 15:41 | Shore/relay | On |   | OK |
| MV-LMI-ENG | BOAT-OPS | M/V Little Miami | Engine room | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.217.02 | 2026-08-13 06:02 | 2026-08-05 14:53 | Shore/relay | On |   | OK |
| MV-LMI-NAV | BOAT-OPS | M/V Little Miami | Charts | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.217.02 | 2026-08-13 05:40 | 2026-08-05 16:27 | Shore/relay | On |   | OK |
| MV-MSL-ENG | BOAT-OPS | M/V Moscow Landing | Engine room | Windows 10 IoT LTSC 2021 | 7.2.9 | 26.219.01 | 2026-08-13 05:56 | 2026-08-07 07:20 | Shore/relay | On |   | OK |
| MV-MSL-NAV | BOAT-OPS | M/V Moscow Landing | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.219.01 | 2026-08-13 04:46 | 2026-08-07 05:31 | Shore/relay | On |   | OK |
| MV-PTP-ENG | BOAT-OPS | M/V Point Pleasant | Engine room | Windows 10 IoT LTSC 2021 | 7.2.9 | 26.200.01 | 2026-07-20 09:45 | 2026-07-19 06:47 | Shore/relay | On |   | Not reporting |
| MV-PTP-NAV | BOAT-OPS | M/V Point Pleasant | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.200.01 | 2026-07-20 09:45 | 2026-07-19 07:23 | Shore/relay | On |   | Not reporting |
| MV-QNB-ENG | BOAT-OPS | M/V Queens Bend | Engine room | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.222.01 | 2026-08-13 04:55 | 2026-08-10 05:28 | Shore/relay | On |   | OK |
| MV-QNB-NAV | BOAT-OPS | M/V Queens Bend | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.222.01 | 2026-08-13 06:29 | 2026-08-10 06:27 | Shore/relay | On |   | OK |
| MV-RBH-ENG | BOAT-OPS | M/V Rabbit Hash | Engine room | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.196.01 | 2026-08-13 06:13 | 2026-07-15 07:35 | Shore/relay | On |   | OK |
| MV-RBH-NAV | BOAT-OPS | M/V Rabbit Hash | Charts | Windows 10 IoT LTSC 2021 | 7.4.0 | 26.196.01 | 2026-08-13 04:46 | 2026-07-15 07:36 | Shore/relay | On |   | OK |
| MV-SYP-ENG | BOAT-OPS | M/V Sayler Park | Engine room | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.219.02 | 2026-08-09 01:34 | 2026-08-07 16:28 | Shore/relay | On |   | Not reporting |
| MV-SYP-NAV | BOAT-OPS | M/V Sayler Park | Charts | Windows 10 IoT LTSC 2021 | 7.4.2 | 26.219.02 | 2026-08-09 01:47 | 2026-08-07 17:02 | Shore/relay | On |   | Not reporting |
| MV-BGB-WHL | BOAT-WHL | M/V Big Bone | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.204.01 | 2026-08-13 05:28 | 2026-07-23 07:01 | Shore/relay | On |   | OK |
| MV-DRG-WHL | BOAT-WHL | M/V Dry Ridge | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.213.01 | 2026-08-13 04:59 | 2026-08-01 05:25 | Shore/relay | On |   | OK |
| MV-FMI-WHL | BOAT-WHL | M/V Four Mile | Wheelhouse | Windows 11 23H2 | 7.4.0 | 26.224.03 | 2026-08-13 04:33 | 2026-08-12 16:01 | Shore/relay | On |   | OK |
| MV-FNB-WHL | BOAT-WHL | M/V Fern Bank | Wheelhouse | Windows 11 23H2 | 7.4.0 | 26.216.02 | 2026-08-13 05:20 | 2026-08-04 15:19 | Shore/relay | On |   | OK |
| MV-LGC-WHL | BOAT-WHL | M/V Laughery Creek | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.218.02 | 2026-08-13 05:50 | 2026-08-06 14:40 | Shore/relay | On |   | OK |
| MV-LMI-WHL | BOAT-WHL | M/V Little Miami | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.217.02 | 2026-08-13 04:58 | 2026-08-05 15:00 | Shore/relay | On |   | OK |
| MV-MSL-WHL | BOAT-WHL | M/V Moscow Landing | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.219.01 | 2026-08-13 05:17 | 2026-08-07 05:21 | Shore/relay | On |   | OK |
| MV-PTP-WHL | BOAT-WHL | M/V Point Pleasant | Wheelhouse | Windows 11 23H2 | 7.4.0 | 26.200.01 | 2026-07-20 09:39 | 2026-07-19 07:00 | Shore/relay | On |   | Not reporting |
| MV-QNB-WHL | BOAT-WHL | M/V Queens Bend | Wheelhouse | Windows 11 23H2 | 7.4.0 | 26.222.01 | 2026-08-13 04:52 | 2026-08-10 05:49 | Shore/relay | On |   | OK |
| MV-RBH-WHL | BOAT-WHL | M/V Rabbit Hash | Wheelhouse | Windows 11 23H2 | 7.2.9 | 26.196.01 | 2026-08-13 04:50 | 2026-07-15 06:41 | Shore/relay | On |   | OK |
| MV-SYP-WHL | BOAT-WHL | M/V Sayler Park | Wheelhouse | Windows 11 23H2 | 7.4.2 | 26.219.02 | 2026-08-09 01:41 | 2026-08-07 16:40 | Shore/relay | On |   | Not reporting |
| LB-MAC-01 | MAC | Cincinnati office | Marketing | macOS 15.6 | 7.4.2 | 26.225.01 | 2026-08-13 05:44 | 2026-08-13 05:26 | Auto | On |   | OK |
| LB-MAC-02 | MAC | Cincinnati office | Marketing | macOS 15.6 | 7.4.2 | 26.225.01 | 2026-08-13 06:18 | 2026-08-13 06:10 | Auto | On |   | OK |
| LB-MAC-03 | MAC | Cincinnati office | Marketing | macOS 15.6 | 7.4.2 | 26.210.02 | 2026-07-29 17:16 | 2026-07-29 15:19 | Auto | On |   | Not reporting |
| LB-MAC-04 | MAC | Cincinnati office | Executive | macOS 15.6 | 7.4.2 | 26.224.03 | 2026-08-12 19:50 | 2026-08-12 18:23 | Auto | On |   | OK |
| LB-MAC-05 | MAC | Cincinnati office | Executive | macOS 26.1 | 7.4.2 | 26.224.03 | 2026-08-13 04:07 | 2026-08-12 17:27 | Auto | On |   | OK |
| LB-LT-101 | OFF-WKS | Cincinnati office | Billing | Windows 11 24H2 | 7.4.2 | 26.224.03 | 2026-08-13 04:38 | 2026-08-12 18:45 | Auto | On |   | OK |
| LB-LT-102 | OFF-WKS | Cincinnati office | Accounting | Windows 11 23H2 | 7.4.2 | 26.224.03 | 2026-08-12 19:35 | 2026-08-12 16:54 | Auto | On |   | OK |
| LB-LT-103 | OFF-WKS | Cincinnati office | IT | Windows 11 24H2 | 7.4.0 | 26.225.01 | 2026-08-13 05:47 | 2026-08-13 05:43 | Auto | On |   | OK |
| LB-LT-104 | OFF-WKS | Cincinnati office | Customer Service | Windows 11 23H2 | 7.4.2 | 26.195.02 | 2026-07-14 16:32 | 2026-07-14 15:50 | Auto | On |   | Not reporting |
| LB-LT-105 | OFF-WKS | Cincinnati office | Safety | Windows 11 23H2 | 7.4.2 | 26.224.03 | 2026-08-13 04:38 | 2026-08-12 17:56 | Auto | On |   | OK |
| LB-LT-106 | OFF-WKS | Cincinnati office | Sales | Windows 11 24H2 | 7.4.2 | 26.224.03 | 2026-08-12 20:59 | 2026-08-12 16:28 | Auto | On |   | OK |
| LB-LT-107 | OFF-WKS | Cincinnati office | Crewing | Windows 11 24H2 | 7.4.2 | 26.224.03 | 2026-08-12 20:24 | 2026-08-12 19:12 | Auto | On |   | OK |
| LB-LT-108 | OFF-WKS | Cincinnati office | Executive | Windows 11 24H2 | 7.4.2 | 26.224.03 | 2026-08-13 04:59 | 2026-08-12 16:32 | Auto | On |   | OK |
| LB-LT-109 | OFF-WKS | Cincinnati office | Billing | Windows 11 24H2 | 7.4.2 | 26.222.01 | 2026-08-10 07:17 | 2026-08-10 05:53 | Auto | On |   | Not reporting |
| LB-LT-110 | OFF-WKS | Cincinnati office | Accounting | Windows 11 24H2 | 7.4.2 | 26.225.01 | 2026-08-13 05:54 | 2026-08-13 05:20 | Auto | On |   | OK |
| LB-LT-111 | OFF-WKS | Cincinnati office | Dispatch | Windows 11 24H2 | 7.4.2 | 26.225.01 | 2026-08-13 06:15 | 2026-08-13 06:12 | Auto | On |   | OK |
| LB-LT-112 | OFF-WKS | Cincinnati office | Sales | Windows 11 24H2 | 7.4.2 | 26.212.02 | 2026-08-13 05:35 | 2026-07-31 17:26 | Auto | On |   | Update error UPD-118 |
| LB-LT-113 | OFF-WKS | Cincinnati office | Crewing | Windows 11 23H2 | 7.4.0 | 26.224.03 | 2026-08-12 21:07 | 2026-08-12 18:17 | Auto | On |   | OK |
| LB-LT-114 | OFF-WKS | Cincinnati office | Accounting | Windows 11 24H2 | 7.4.0 | 26.224.03 | 2026-08-12 18:33 | 2026-08-12 16:29 | Auto | On |   | OK |
| LB-LT-115 | OFF-WKS | Cincinnati office | Dispatch | Windows 11 23H2 | 7.4.2 | 26.224.03 | 2026-08-12 21:53 | 2026-08-12 18:53 | Auto | On |   | OK |
| LB-LT-116 | OFF-WKS | Cincinnati office | Customer Service | Windows 11 23H2 | 7.4.2 | 26.224.03 | 2026-08-13 04:55 | 2026-08-12 17:27 | Auto | On |   | OK |
| LB-LT-117 | OFF-WKS | Cincinnati office | Purchasing | Windows 10 22H2 | 7.4.2 | 26.224.03 | 2026-08-12 21:44 | 2026-08-12 16:58 | Auto | On |   | OK |
| LB-LT-118 | OFF-WKS | Cincinnati office | Customer Service | Windows 10 22H2 | 7.2.9 | 26.203.01 | 2026-07-22 07:54 | 2026-07-22 07:05 | Auto | On |   | Not reporting |
| LB-LT-119 | OFF-WKS | Cincinnati office | IT | Windows 10 22H2 | 7.4.2 | 26.224.03 | 2026-08-12 20:30 | 2026-08-12 18:39 | Auto | On |   | OK |
| LB-LT-120 | OFF-WKS | Cincinnati office | HR | Windows 10 22H2 | 7.4.2 | 26.224.03 | 2026-08-12 19:31 | 2026-08-12 18:56 | Auto | On |   | OK |
| LB-LT-121 | OFF-WKS | Cincinnati office | Sales | Windows 10 22H2 | 7.2.9 | 26.224.03 | 2026-08-13 04:17 | 2026-08-12 16:22 | Auto | On |   | OK |

… (185 more rows in the original file)

## corvane\_release\_notes\_2026-08-13.pdf

[Open the file](inputs/corvane_release_notes_2026-08-13.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corvane Security  |  Endpoint Security release notes, 13 August 2026
Page 1
Corvane Endpoint Security
Definition and engine release notes  |  Updated Thursday 13 August 2026, 05:30 ET
1. Definition builds, 3 to 13 August
Build numbers are year, day of the year and release that day. 26.225.01 is the first build of 13 August 2026. Definition
updates do not need a restart.
Build
Released (ET)
Status
Notable additions
26.215.01
Mon 03 Aug 05:05
Certified
Routine additions
26.215.02
Mon 03 Aug 14:15
Certified
Wickerjack
26.216.01
Tue 04 Aug 05:12
Certified
Routine additions
26.216.02
Tue 04 Aug 14:00
Certified
Routine additions
26.217.01
Wed 05 Aug 05:04
Certified
Routine additions
26.217.02
Wed 05 Aug 14:05
Certified
Routine additions
26.218.01
Thu 06 Aug 05:11
Certified
Routine additions
26.218.02
Thu 06 Aug 14:10
Certified
Routine additions
26.219.01
Fri 07 Aug 05:03
Certified
Pallbind
26.219.02
Fri 07 Aug 14:15
Certified
Routine additions
26.220.01
Sat 08 Aug 05:10
Certified
Tarnhook
26.221.01
Sun 09 Aug 05:02
Certified
Quillsnare
26.222.01
Mon 10 Aug 05:09
Certified
Mossgate
26.222.02
Mon 10 Aug 14:10
Certified
Routine additions
26.223.01
Tue 11 Aug 05:01
Certified
Routine additions
26.223.02
Tue 11 Aug 14:15
Certified
Grainlatch
26.224.01
Wed 12 Aug 05:10
WITHDRAWN Wed 12 Aug 11:35
Routine additions
26.224.02
Wed 12 Aug 12:20
Certified
Reissue of .01 with the false positive removed
26.224.03
Wed 12 Aug 15:40
Certified
Routine additions
26.225.01
Thu 13 Aug 05:05
Certified
Routine additions
26.225.R1
Thu 13 Aug 05:05
Rapid release
Copperwren
2. Withdrawn build 26.224.01
Build 26.224.01 wrongly flags wtprint.dll, a ticket-printing component shipped with several truck-scale packages, as
Gen.Susp.1180 and quarantines it. Tickets stop printing; weighing is not affected. Our first notice (12 August, 11:35)
asked customers to pause updates while we checked. On 12 August at 17:45 we confirmed that 26.224.01 is the only
build affected.
A machine that moves to 26.224.02 or later releases the file from quarantine by itself within 15 minutes. If it does not,
use Quarantine > Release in the console and restart the print spooler.
3. Package sizes
How far behind the target build
Package
Size
0 to 7 days
Short delta
14 MB
8 to 14 days
Long delta
36 MB
15 days or more
Full package
412 MB
Engine 7.3.5 or 7.4.2, any starting version
Engine installer
96 MB

--- page 2 of 2 ---
Corvane Security  |  Endpoint Security release notes, 13 August 2026
Page 2
Count days by the middle number of the build. An update relay downloads each package once and hands it to the
machines behind it.
4. Engine versions
Engine
Status
Supported on
7.4.2
Current
Windows 10 22H2, Windows 10 IoT LTSC 2019 and 2021, Windows 11,
Windows Server 2016 and later, macOS 14 and later, Ubuntu 22.04 and
later
7.4.0
Supported
Same as 7.4.2
7.3.5 (long-term)
Supported to 30 June 2027
Windows 10 1809 and later including IoT LTSC, Windows Server 2012
R2 and later
7.2.9
Support ends 31 August 2026
Windows only
From 1 September 2026 new definition builds will not load on engine 7.2.x. Machines can go straight from 7.2.9 to
7.3.5 or 7.4.2. An engine upgrade needs one restart and takes about 15 minutes. Real-time protection is off for the last
two or three minutes, until the restart is complete.
5. Known issues
UPD-118, update error. The local definition store is damaged, so the machine checks in but stays on its old build.
Retrying will not fix it. Run cvctl defs reset as administrator (or sudo cvctl defs reset on Linux), then
force an update. The machine downloads the full package. No restart needed.
Not reporting. The console shows this after 48 hours without a check-in. Nothing pushed from the console reaches
the machine until it is back online.
```

## corvane\_threat\_bulletin\_2026-W33.pdf

[Open the file](inputs/corvane_threat_bulletin_2026-W33.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Corvane Security  |  Threat Bulletin 2026-W33  |  For customers
Page 1
Corvane Threat Bulletin
Week 33, 2026  |  Issued Thursday 13 August 2026, 06:00 ET  |  Covers 6 to 13 August
Severity is our worldwide rating and reflects how many customers could be affected. It does not take account of your
own environment. Detection builds are certified definition builds unless marked otherwise; every later certified build
includes them.
This week at a glance
Ref
Threat
Type
Runs on
Severity
Detected from
CTB-26-0331
Grainlatch
Loader
Windows
High
26.223.02, with engine 7.3 or later
CTB-26-0332
Copperwren
Infostealer
Windows
High
26.225.R1 (rapid release). Certified
in 26.226.01
CTB-26-0327
Pallbind
Removable-drive
worm, wiper
Windows
Medium
26.219.01
CTB-26-0328
Tarnhook
Coin miner, backdoor
Windows with
Microsoft SQL
Server
Critical
26.220.01
CTB-26-0329
Quillsnare
Infostealer
macOS
Medium
26.221.01
CTB-26-0330
Mossgate
SSH backdoor, coin
miner
Linux
Critical
26.222.01
CTB-26-0331   Grainlatch
Also reported as
TowLine
Way in
Email. ZIP attachment, or a link to one, holding a shortcut file (.lnk)
Activity
Active. 61 confirmed infections at customers since 7 August, 48 of them in the US
Detected from
26.223.02 (11 August), engine 7.3 or later
Grainlatch arrives as a fake shipping document. Opening the shortcut runs PowerShell, which fetches a DLL and
starts it through rundll32. The loader waits between two and nine hours, then brings in a remote-access tool. In 9 of
the 61 cases we worked, file encryption followed within three days.
The detection uses the script-inspection format introduced with engine 7.3. Engine 7.2.x will download build
26.223.02 and later and report itself current, but it skips this detection. Machines on 7.2.x need an engine
upgrade to be protected from Grainlatch.
If you find it: isolate the machine, reset the passwords of anyone logged on, and look for a scheduled task named
OneSyncHelper.
Barge_Release_0807.zip
SHA-256 e21fe276df6518ca5171b92fde963484b56b97e9604cbacc4d8581b7d330b119
cabinet32.dll
SHA-256 ce33a585866fc392771e890cf16065006467bf5fe6047c66cce53f2353dec83c
CTB-26-0332   Copperwren
Way in
Web. Search adverts leading to fake installers for PDF tools and remote-support software
Activity
Active. 214 confirmed infections since 10 August, mostly home users, schools and small retailers
Detected from
26.225.R1 (rapid release, 13 August). Due in certified build 26.226.01, Friday 14 August, about 05:00 ET
Copperwren copies saved browser passwords and session cookies, uploads them and deletes itself. We have not
seen it used to bring in other malware. The fake installers carry a valid code-signing certificate, which is due to be
revoked this week.

--- page 2 of 3 ---
Corvane Security  |  Threat Bulletin 2026-W33  |  For customers
Page 2
The rapid release build has had limited false-positive testing. Use it where you are dealing with an infection or cannot
wait for the certified build.
PDFJoinSetup.exe
SHA-256 8aab661534f3010a5b439e16bb4ed694390accef8caf5d1a9652575256d963a3
CTB-26-0327   Pallbind
Way in
USB drives and other removable media
Activity
Active. 17 confirmed infections since 20 July at ports, mines and bulk plants
Detected from
26.219.01 (7 August). Engine 7.2 or later
Pallbind copies itself to every removable drive it sees and hides the original folders behind shortcuts. It needs no
network connection. On machines with operator-panel or PLC programming software it overwrites the project files 72
hours after infection. Two sites lost their conveyor screens until the projects were reloaded from backup.
We rate it Medium because the number of infections is small.
drvmgr.exe
SHA-256 181100f598c847ffd970694eb2e7d7f5d7c1d40ddb7bd3052a404845995ebeb7
CTB-26-0328   Tarnhook
Way in
Microsoft SQL Server reachable from the internet (TCP 1433) with a weak or default sa password
Activity
Active. More than 3,000 servers since 4 August
Detected from
26.220.01 (8 August). Engine 7.2 or later
Tarnhook guesses SQL logins from a list of hosts found by internet scanning, then turns on xp_cmdshell to install a
coin miner and a backdoor. It does not spread inside a network. Servers that cannot be reached from the internet have
not been affected in any case we know of.
sqlagentx.exe
SHA-256 9963faa90f96a6d83b16417676ebd30e0a26abfbcd14b1603b31e72cc8c0626e
CTB-26-0329   Quillsnare
Way in
Web. Fake video-meeting app offered from a calendar invitation or chat link
Activity
Active. 38 confirmed infections since 1 August
Detected from
26.221.01 (9 August)
Quillsnare asks for the user's password in a false system prompt, then copies the keychain, browser data and
cryptocurrency wallets. Intel and Apple silicon Macs are both affected. Windows machines are not.
MeetBridge.dmg
SHA-256 b17171cac6d92406a0563a698a3a6d5262cc3b382510c7b091e0b8bcd1b07e13
CTB-26-0330   Mossgate
Way in
SSH open to the internet, by password guessing
Activity
Active. About 900 servers since 2 August
Detected from
26.222.01 (10 August)
Mossgate adds its own SSH key to every account it can write to and replaces pam_unix.so to collect passwords. It
then installs a coin miner. Check authorized_keys on any internet-facing Linux server that was running an earlier build
this month.
pam_unix.so (altered)
SHA-256 25129fe4ef6ca24289ed327d3af0b104dff7d4c096be7769e70a2e779c0216bd

--- page 3 of 3 ---
Corvane Security  |  Threat Bulletin 2026-W33  |  For customers
Page 3
Older threats customers asked about this week
Threat
Type
Detected from
Comment
Harrow9
Ransomware, Windows
26.171.01
The August samples are repacked. The June detection
catches all of them.
Dunfell
Macro downloader, Windows
24.302.01
A new mailing run using 2024 documents.
Tollfish
Banking trojan, Android
Not in endpoint definitions
Covered by Corvane Mobile only.
SignPost
Phishing kit
None
A web page with no file. Report the links to your mail
filter provider.
```
