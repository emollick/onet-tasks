# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Drill\_Debrief\_2026-05-14.docx

[Open the file](inputs/Drill_Debrief_2026-05-14.docx) · Word document, 38 KB

Talmadge Water District office, 9:00 to 10:10. Present: Deepa Franklin, Roy Roberts, Clyde Adams, Abebe Davis, Randy Kaplan, Justin Yoshida, Reggie Grant. Notes by Reggie.

#### What went well

- The offline disk worked. Image and database both restored first time.

- Tank never went below 24.4 ft. Chlorine stayed at 1.1 all day.

- Two-hour rounds were done and written down.

#### What we agreed for the procedure

- Rev 3 takes effect June 1, 2026. The actions below that change how things are done will be in place by then, so write it for how things will be on that date.

- Suspected malware: unplug the server and HMI-01 from the switch, leave the server powered on, pull the internet line, shut off the contractor VPN, unplug NAS-01. Keep the old server as it is until the insurer releases it.

- Suspected malware: always restore from the disk in the fire safe. Never from NAS-01 or the disk plugged into it. Plain hardware failure: restore from the latest good backup on NAS-01, it is fresher.

- First outside call is the Rice's Point 24-hour line, not a person at the District.

- Operators do the declaring, unplugging and hand operation. Only Rice's Point does the server restore. Operators should have hand operation finished before our technician gets there.

- The steps Justin added on the day stay in: read-only connection for the disk and integrity check, malware scan on the bench switch, new passwords before going on the network, license activation, scan of HMI-01.

- The 14 checks on the check sheet become the acceptance checks in the procedure. Roy signs for the District.

- Add a section on going back to the rebuilt server. In a real event the spare stays in service until SRV1 has been wiped, rebuilt and checked. Then do a planned changeover in daytime, pumps in hand, the way we did on Wednesday afternoon. Back up the historian on the spare first and load it on SRV1 so nothing is lost. VPN comes back on last, with Deepa's say-so.

- Paper log readings fill the hole in the historian. Roy enters them.

#### Actions

| **No.** | **Action**                                                                                                                                                                                        | **Who**                  | **Due**              |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|----------------------|
| 1       | New recovery stick for the T350 servers. Two copies, labeled with date and server model: one taped inside the spare, one in the fire safe. Remake after any server change. Old stick destroyed.   | Justin                   | Done 05/14           |
| 2       | Offline disk goes from weekly to daily. Copy job runs at 03:30 every night. Duty operator swaps A and B on morning rounds by 07:30, seven days a week, and takes the fresh disk to the fire safe. | Roy (swap), Justin (job) | 06/01/2026           |
| 3       | Two more Ridge Booster panel keys: one on the operator ring, one in the WTP key box.                                                                                                              | Clyde                    | 05/22/2026           |
| 4       | Password envelope moved to the fire safe, with a sign-out sheet.                                                                                                                                  | Abebe                    | Done 05/14           |
| 5       | Change the backup password, since the envelope was opened. New sealed envelope to Abebe.                                                                                                          | Justin                   | 05/22/2026           |
| 6       | SW-01 port 5: allow both SRV1 and the spare. Keep the clearing command in the procedure in case.                                                                                                  | Justin                   | 05/29/2026           |
| 7       | Label on the Well 4 drive: LOC/REM to LOC, 52 Hz, Start. Back to REM before AUTO.                                                                                                                 | Clyde                    | 05/22/2026           |
| 8       | NAS-01: own login that is not used anywhere else, and a firewall rule so the server can only reach the backup service.                                                                            | Justin                   | 06/30/2026           |
| 9       | Check the alarm roster with a test text to every on-call phone, first Monday of the month.                                                                                                        | Roy                      | First one 06/01/2026 |
| 10      | Repeat the hand operation part of the drill.                                                                                                                                                      | Deepa                    | By 09/30/2026        |
| 11      | Next full recovery drill.                                                                                                                                                                         | Deepa                    | May 2027             |

## SCADA\_Recovery\_Drill\_2026-05-13.xlsx

[Open the file](inputs/SCADA_Recovery_Drill_2026-05-13.xlsx) · Excel workbook, 13 KB

**Sheet: Log**

| SCADA recovery drill, Talmadge Water District, Wednesday 05/13/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Kept by Reggie Grant, Rice's Point Controls. Times are from the recorder's phone. Entries from the field by radio or phone. |   |   |   |   |   |
| Step = step number in SCP-07 Rev 2. Blank = no such step. |   |   |   |   |   |
| No. | Time | Who | Step | Entry | Result |
| 1 | 07:45 | All |   | Pre-brief, WTP control room. Scenario read out: ransomware on the SCADA server, found at start of shift. Tank 26.8 ft. | Info |
| 2 | 08:05 | Justin |   | Took an extra manual gateway backup of SRV1 to my laptop as a safety net. Not to be used in the restore. | Info |
| 3 | 08:20 | Deepa |   | Stop rule agreed: call off the drill if tank drops below 20 ft or chlorine leaves 0.8 to 1.5 mg/L. | Info |
| 4 | 08:38 | Reggie |   | Inject: printed ransom note taped to SRV1 console. HMI-01 shows stale data. | Info |
| 5 | 08:40 | Roy | 4.1 | Loss of SCADA declared. CLOCK STARTS. | OK |
| 6 | 08:42 | Roy |   | Phoned Deepa at District office. | OK |
| 7 | 08:44 | Justin | 4.3 | Unplugged SRV1 and HMI-01 from SW-01. Left SRV1 powered on. Procedure says power it off, but that wipes memory an investigator would want. | Changed |
| 8 | 08:46 | Justin | 4.4 | Internet line pulled at FW-01. Contractor VPN disabled. | OK |
| 9 | 08:49 | Roy | 4.2 | Called D. Coleman, number not in service. Tried again. | Problem |
| 10 | 08:53 | Roy | 4.2 | Called Rice's Point service desk instead. Reggie answered. | OK |
| 11 | 08:57 | Roy | 5.1 | WTP: HSP-1 and HSP-2 proved in HAND, then OFF. CF-1 in HAND for the proving run, then OFF. Fluoride OFF. | OK |
| 12 | 09:02 | Deepa, Reggie | 6.4 | Decision by phone: NAS-01 can be reached from SRV1 so treat it as infected, along with disk A, which is plugged into it. Restore from the offline disk. | Changed |
| 13 | 09:03 | Justin |   | NAS-01 unplugged from SW-01. | OK |
| 14 | 09:04 | Clyde |   | Left WTP for the wells. | Info |
| 15 | 09:10 | Justin | 6.1 | Left for District office. | Info |
| 16 | 09:12 | Clyde | 5.3 | Well 3 in HAND, 312 gpm. | OK |
| 17 | 09:19 | Clyde | 5.4 | Well 4 H-O-A in HAND, pump does not start. Drive keypad says REM. | Problem |
| 18 | 09:24 | Clyde | 5.4 | Pressed LOC/REM on the drive, set 52 Hz, pressed Start. 348 gpm. | OK |
| 19 | 09:24 | Justin | 6.1 | At District office. Abebe opened the fire safe. Disk B, label 05/11/26. | OK |
| 20 | 09:31 | Justin | 6.2 | Spare loaded. Password envelope not in the safe. Procedure says ask D. Coleman. | Problem |
| 21 | 09:33 | Clyde | 5.5 | At Ridge Booster. Panel padlocked, key not on the operator ring. Called Deepa. | Problem |
| 22 | 09:43 | Deepa | 5.5 | Arrived at Ridge Booster with the office key. | OK |
| 23 | 09:46 | Clyde | 5.5 | BP-1 in HAND, BP-2 proved then OFF. Discharge 66 psi. All pump sites now under local control. | OK |
| 24 | 09:47 | Abebe | 6.2 | Found password envelope in the General Manager's filing cabinet. Seal intact, opened and signed for. | OK |
| 25 | 10:04 | Justin |   | Back at WTP with spare, disk B and password. | Info |
| 26 | 10:12 | Justin | 6.3 | Spare in rack, powered, on the bench switch (not connected to anything else). | OK |
| 27 | 10:18 | Justin | 6.3 | Recovery stick from the desk drawer starts but finds no disks. Label says 06/2021. It was made for the old server and has no driver for this RAID card. | Problem |
| 28 | 10:45 | Roy | 5.6 | Round: tank gauge 49.3 psi (25.9 ft), clearwell 8.4 ft, chlorine 1.1 mg/L, wells 3 and 4 and BP-1 running. | OK |
| 29 | 11:06 | Justin | 6.3 | New stick made on my laptop with the T350 storage and network drivers. Spare starts and sees its disks. | OK |
| 30 | 11:09 | Justin | 6.4 | Disk B connected through a USB write blocker. Backup file integrity check run. | OK |
| 31 | 11:21 | Justin | 6.4 | Integrity check passed. | OK |
| 32 | 11:22 | Justin | 6.4 | Image restore started. Restore point 05/11/2026 01:30. | OK |
| 33 | 12:31 | Justin | 6.4 | Image restore complete. | OK |
| 34 | 12:38 | Justin |   | First start good. Server clock 7 min slow, set by hand. Will follow FW-01 for time once on the network. | OK |
| 35 | 12:45 | Roy | 5.6 | Round: tank gauge 49.0 psi (25.2 ft), clearwell 10.0 ft so both wells OFF, chlorine 1.1 mg/L, BP-1 running. | OK |
| 36 | 12:46 | Justin |   | Malware scan of the restored server started, still on the bench switch, definitions loaded from a stick. | Added |
| 37 | 13:08 | Justin |   | Scan clean. | OK |
| 38 | 13:10 | Justin |   | Changed passwords on the local admin and Ignition service accounts before going on the network. | Added |
| 39 | 13:19 | Justin | 6.5 | Procedure has the old address. Set 10.40.10.11 / 255.255.255.0, gateway 10.40.10.1 from the asset list. | Changed |
| 40 | 13:24 | Justin | 6.6 | Plugged into SW-01 port 5. Port shut itself down (err-disabled): port security is locked to SRV1's MAC address. | Problem |
| 41 | 13:37 | Justin | 6.6 | Cleared it: clear port-security sticky interface gi1/0/5, then shutdown / no shutdown on the port. Port up. | OK |
| 42 | 13:41 | Justin | 6.7 | Gateway running but in 2-hour trial. The license does not come across to different hardware. | Problem |
| 43 | 13:43 | Justin |   | PLC-01, RTU-02, RTU-03, RTU-04 all connected. | OK |
| 44 | 13:52 | Justin |   | Tag check, 412 of 412 good. | OK |
| 45 | 13:58 | Justin | 6.7 | Offline activation: request file to a stick, uploaded from an office PC, license file back to the server. | Added |
| 46 | 14:05 | Justin |   | HMI-01 scanned clean and put back on SW-01. | Added |
| 47 | 14:16 | Justin | 6.7 | License activated. | OK |
| 48 | 14:20 | Roy | 7.1 | Screens open on HMI-01. Tank on screen 25.0 ft, gauge 48.9 psi. Started and stopped HSP-2 from the screen (H-O-A put to AUTO for this). | OK |
| 49 | 14:34 | Roy, Justin | 7.1 | Checks 1 to 11 done. SCADA monitoring and control accepted. | OK |
| 50 | 14:41 | Roy | 7.2 | Test alarm (high clearwell). Text reached Roy and Deepa, not Clyde. His number changed in March. | Problem |
| 51 | 14:52 | Clyde | 7.3 | All pump sites back in AUTO, drive on Well 4 back to REM, fluoride back on. | OK |
| 52 | 14:53 | Justin | 7.2 | Clyde's number corrected in the alarm roster. | OK |
| 53 | 14:57 | Roy | 7.2 | Second test alarm. All three phones got it. Alarm texting accepted. | OK |
| 54 | 15:02 | Justin | 6.8 | Historian database restore started from disk B, backup of 05/11/2026 02:15. | OK |
| 55 | 15:29 | Justin | 6.8 | Database restore complete. | OK |
| 56 | 15:41 | Justin | 6.8 | Trends show data to 05/11 02:14, then a gap, then new data logging. Historian accepted. | OK |

… (8 more rows in the original file)

**Sheet: Checks**

| Acceptance checks, 05/13/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Done by Justin Yoshida and Roy Roberts. A service is accepted when all of its checks have passed. |   |   |   |   |   |   |   |
| Check | Service | What was checked | First try | Time | Retest | Time | Note |
| 1 | Monitoring and control | Server starts, clock within 1 minute | Pass | 12:38 |   |   |   |
| 2 | Monitoring and control | SW-01 port up, no port security fault | Fail | 13:24 | Pass | 13:37 | Port locked to SRV1 MAC address |
| 3 | Monitoring and control | Malware scan of restored server clean | Pass | 13:08 |   |   |   |
| 4 | Monitoring and control | Admin and service passwords changed | Pass | 13:10 |   |   |   |
| 5 | Monitoring and control | Gateway running and licensed | Fail | 13:41 | Pass | 14:16 | Running in 2-hour trial until activated |
| 6 | Monitoring and control | All 4 controllers connected | Pass | 13:43 |   |   |   |
| 7 | Monitoring and control | All 412 tags reading good | Pass | 13:52 |   |   |   |
| 8 | Monitoring and control | Tank level on screen within 0.5 ft of gauge | Pass | 14:20 |   |   | Screen 25.0 ft, gauge 48.9 psi |
| 9 | Monitoring and control | Pump starts and stops from HMI-01 | Pass | 14:22 |   |   | HSP-2 |
| 10 | Monitoring and control | Chlorine on screen within 0.1 mg/L of grab sample | Pass | 14:27 |   |   | Screen 1.12, sample 1.1 |
| 11 | Monitoring and control | Setpoints match setpoint sheet dated 04/22/2026 | Pass | 14:33 |   |   |   |
| 12 | Alarm texting | Test alarm reaches every on-call phone | Fail | 14:41 | Pass | 14:57 | 2 of 3 on first try, then 3 of 3 |
| 13 | Historian | Old data can be read up to the recovery point | Pass | 15:38 |   |   |   |
| 14 | Historian | New data is being logged | Pass | 15:40 |   |   |   |

**Sheet: People**

| Who took part |   |   |   |   |
|---|---|---|---|---|
| Name | Organization | Job | Part in the drill | Present |
| Roy Roberts | Talmadge Water District | Lead Operator | Declared the loss, ran the WTP by hand, accepted the screens | 07:45 to 17:10 |
| Clyde Adams | Talmadge Water District | Operator | Wells and booster by hand | 07:45 to 17:10 |
| Deepa Franklin | Talmadge Water District | Operations Superintendent | Incident lead, from the District office | 07:45 to 08:30 at WTP, then office and field |
| Abebe Davis | Talmadge Water District | Office Manager | Fire safe, spare server, password envelope | 09:20 to 17:05 (District office) |
| Randy Kaplan | Talmadge Water District | General Manager | Observer | 07:45 to 10:00 |
| Justin Yoshida | Rice's Point Controls | Controls Technician | Isolation and server restore | 07:45 to 17:10 |
| Reggie Grant | Rice's Point Controls | Service Manager | Ran the drill, kept the log | 07:45 to 17:10 |

## SCP-07\_SCADA\_Recovery\_Procedure\_Rev2.docx

[Open the file](inputs/SCP-07_SCADA_Recovery_Procedure_Rev2.docx) · Word document, 40 KB

| **Document** | **Revision** | **Effective** | **Owner**                 | **Prepared by** | **Approved by** |
|--------------|--------------|---------------|---------------------------|-----------------|-----------------|
| SCP-07       | 2            | 09/18/2023    | Operations Superintendent | D. Coleman      | R. Kaplan       |

#### 1. Purpose

To keep water service going and bring the SCADA system back when the SCADA server is lost for any reason, including hardware failure and computer virus.

#### 2. Scope

Covers the SCADA server at the Water Treatment Plant (WTP), the operator screens, alarm texting and the historian. The PLC and the RTUs keep their own programs when the server is lost. The start and stop calls between the tank, the high service pumps and the wells pass through the server, so pumps must be run by hand until it is back.

#### 3. Contacts

| **Name**              | **Role**                       | **Phone**    |
|-----------------------|--------------------------------|--------------|
| Daniel Coleman        | District IT (first call)       | 218-555-0142 |
| Deepa Franklin        | Operations Superintendent      | 218-555-0117 |
| Roy Roberts           | Lead Operator                  | 218-555-0121 |
| Clyde Adams           | Operator                       | 218-555-0126 |
| Rice's Point Controls | SCADA contractor, office hours | 218-555-0180 |

#### 4. Declare and isolate

**4.1** Lead operator declares loss of SCADA and writes down the time.

**4.2** Call District IT (D. Coleman).

**4.3** Power off SCADA-SRV1 with the front button.

**4.4** If a virus is suspected, unplug the internet line from the firewall.

#### 5. Run the system by hand

All pump switches are Hand-Off-Auto (H-O-A). HAND runs the pump. OFF stops it. A site is under local control when every pump switch is out of AUTO and the pump has been proved to run in HAND.

**5.1** WTP: move HSP-1 and HSP-2 out of AUTO at MCC-1. Prove each pump in HAND, then set to OFF until the tank calls for water (see table). Run one high service pump at a time.

**5.2** WTP: set hypochlorite pump CF-1 to HAND at 40% stroke whenever a high service pump runs, and OFF when it stops. Set the fluoride pump to OFF and leave it off during hand operation.

**5.3** Well 3: move H-O-A to HAND. Check the flow meter reads about 310 gpm.

**5.4** Well 4: move H-O-A to HAND. Check the flow meter reads about 350 gpm.

**5.5** Ridge Booster Station: move BP-1 to HAND and BP-2 to OFF. Discharge gauge should read 62 to 70 psi.

**5.6** Every 2 hours, make a round and write on the paper log: tank gauge, clearwell sight gauge, free chlorine at the WTP tap, pumps running.

Operating points for hand control. The North Tank gauge is on the main in the WTP pump room, 88 ft below the bottom of the tank bowl. It reads a little high while a high service pump runs, so stop the pump for a true reading.

| **Reading**               | **Level** | **Gauge or sight glass** | **Action**                                                            |
|---------------------------|-----------|--------------------------|-----------------------------------------------------------------------|
| North Tank, high          | 29 ft     | 50.6 psi                 | Stop high service pump                                                |
| North Tank, low           | 22 ft     | 47.6 psi                 | Start one high service pump                                           |
| North Tank, emergency low | 18 ft     | 45.9 psi                 | Start second high service pump, call Superintendent                   |
| Clearwell, high           | 10 ft     | 10 ft on sight gauge     | Stop wells                                                            |
| Clearwell, low            | 6 ft      | 6 ft on sight gauge      | Start wells                                                           |
| Free chlorine, WTP tap    |           | 0.8 to 1.5 mg/L          | Outside range: adjust CF-1, retest in 15 minutes, call Superintendent |

#### 6. Restore the server

**6.1** Bring the spare server from the storage room at the District office.

**6.2** Get the backup password from D. Coleman.

**6.3** Start the spare from the recovery USB stick (control room desk, top drawer).

**6.4** Restore the latest SCADA-SRV1 image from the NAS (\\192.168.1.20\backup). If the NAS is not available, use the USB disk.

**6.5** Set the server address to 192.168.1.10.

**6.6** Plug the spare into the switch at the same port as the old server.

**6.7** Start the Ignition gateway and check that it is running.

**6.8** Restore the historian database from the latest SQL backup.

#### 7. Check and return to automatic

**7.1** Open the operator screens on HMI-01 and check that values look right.

**7.2** Send a test alarm.

**7.3** Return pumps to AUTO.

#### 8. Backups and testing

**8.1** Nightly to the NAS: Ignition gateway backup 00:30, SCADA-SRV1 system image (C: drive) 01:30, historian database 02:15.

**8.2** Mondays 03:30: the latest set is copied from the NAS to the USB disk. Operator swaps disks A and B at 07:30 and takes the fresh one to the fire safe at the District office.

**8.3** Test this procedure once a year.

#### 9. Revision history

| **Rev** | **Date**   | **By**     | **Change**                                                   |
|---------|------------|------------|--------------------------------------------------------------|
| 0       | 05/02/2017 | D. Coleman | First issue                                                  |
| 1       | 07/12/2021 | D. Coleman | Ignition replaces old HMI package. Recovery USB stick added. |
| 2       | 09/18/2023 | D. Coleman | Nightly historian backup and weekly USB disk added           |

## TWD\_Policy\_6.4\_Cybersecurity\_and\_Recovery.pdf

[Open the file](inputs/TWD_Policy_6.4_Cybersecurity_and_Recovery.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Talmadge Water District Policy Manual, Policy 6.4
Page 1
Policy 6.4: Cybersecurity and Emergency Recovery
Talmadge Water District, Board of Managers. Adopted January 22, 2025. Next review January 2028.
6.4.1 Purpose
The District must be able to supply safe water when its control computers fail or are attacked, and must
be able to show that it has planned and practiced for this.
6.4.2 Responsibility
The General Manager approves recovery procedures and test records. The Operations Superintendent
owns them and leads the response to an incident. The Office Manager controls the fire safe.
6.4.3 Recovery objectives
Recovery time runs from the declaration of loss to the acceptance of the service. It is clock time, with
nothing taken out for breaks or travel.
Service
Time to recover
Data loss allowed
Hand operation: every pump site under local control
60 minutes
Not applicable
SCADA monitoring and control
8 hours
7 days (server image)
Alarm texting
8 hours
Same server image
Historian
24 hours
48 hours (historian database)
Data loss runs from the start time of the backup that was restored to the declaration of loss.
6.4.4 Reporting an attack
If an attack is suspected, the General Manager calls the cyber insurer the same day and reports the
incident to the State within 72 hours, as Minn. Stat. 16E.36 requires, using the State's online cyber
incident form. Loss of pressure or doubt about water safety goes to the Minnesota Duty Officer at once.
6.4.5 Recovery procedures
Each procedure has:
(a)  a title block with number, revision, effective date, owner and approver, with the number,
revision and page on every page
(b)  purpose, scope and when to use it
(c)  who does what, and a contact list with telephone numbers
(d)  numbered steps, each showing who does it
(e)  instructions for running by hand while systems are down
(f)  acceptance checks before a service is put back into use
(g)  return to normal
(h)  backup and test schedule
(i)  a revision history saying what changed and why

--- page 2 of 2 ---
Talmadge Water District Policy Manual, Policy 6.4
Page 2
(j)  a signature line for the General Manager
Procedures hold security information and are nonpublic under Minn. Stat. 13.37. They are marked so
on every page. Printed copies are kept in the WTP control room and the District fire safe only.
Passwords and license keys are never written in a procedure. It says where they are kept.
6.4.6 Testing
Each recovery procedure is tested every year. At least every second test is a real restore. The other may
be a tabletop.
6.4.7 Test records
Each test has a record, numbered TR-year-sequence, with:
(a)  the date, place, procedure and revision tested, and type of test
(b)  the scenario and what was and was not included
(c)  who took part and in what role
(d)  each recovery objective in 6.4.3, the result, and whether it was met
(e)  a timeline of the main events
(f)  departures from the procedure and problems found, with their effect
(g)  results of the acceptance checks
(h)  the backup job results for the 30 days ending the day before the test, by job
(i)  corrective actions, each with an owner and a due date
(j)  a conclusion on whether the procedure works, and a signature line for the General Manager
Test records go to the Board in its public packet. They therefore leave out network addresses, product
names and versions, switch and firewall settings, where passwords and backup disks are kept, and
anything else that would help an intruder.
```

## TWD\_SCADA\_Assets\_and\_Contacts\_2026-05.xlsx

[Open the file](inputs/TWD_SCADA_Assets_and_Contacts_2026-05.xlsx) · Excel workbook, 8 KB

**Sheet: Assets**

| Talmadge Water District: SCADA assets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by Rice's Point Controls. Checked on site 05/14/2026. Addresses changed from 192.168.1.x in 02/2024. |   |   |   |   |   |   |
| Tag | What it is | Make and system | Address | Connection | Where | Notes |
| SCADA-SRV1 | SCADA server: Ignition 8.1 gateway, alarm texting, SQL Server historian (D: drive) | Dell PowerEdge T350, Windows Server 2022 | 10.40.10.11 | SW-01 port 5 | WTP control room rack | In service 02/2024, replaced T340 |
| SCADA-SPARE | Cold spare for SCADA-SRV1 | Dell PowerEdge T350, no OS | Takes 10.40.10.11 when used |   | District office storage room | Bought with SRV1, 02/2024. 72 lb, use the cart. |
| HMI-01 | Operator workstation | Dell OptiPlex, Windows 11 | 10.40.10.21 | SW-01 port 7 | WTP control room |   |
| NAS-01 | Nightly backup storage. Offline disk plugs in here. | Synology DS923+ | 10.40.30.20 | SW-01 port 11 | WTP electrical room cabinet | Share: \\\\10.40.30.20\\backup |
| DISK-A | Offline backup disk A | 4 TB USB, encrypted backups |   |   | NAS-01 or fire safe | In NAS-01 since 05/11/2026 |
| DISK-B | Offline backup disk B | 4 TB USB, encrypted backups |   |   | NAS-01 or fire safe | In fire safe, written 05/11/2026 |
| SW-01 | Control network switch | Cisco Catalyst 1000 | 10.40.10.2 |   | WTP control room rack | Port security on ports 1 to 12 |
| FW-01 | Firewall, contractor VPN, time source (NTP) | FortiGate 60F | 10.40.10.1 / 10.40.20.1 / 10.40.30.1 | SW-01 port 1 | WTP control room rack | Internet line is port WAN1, blue cable |
| MDM-01 | Cellular modem for alarm texts | Sierra Wireless RV50X | 10.40.10.30 | SW-01 port 8 | WTP control room rack |   |
| PLC-01 | WTP: HSP-1, HSP-2, chemical feed, clearwell | Allen-Bradley CompactLogix | 10.40.20.11 | SW-01 port 3 | WTP, MCC-1 | Program copy held by contractor |
| RTU-02 | Ridge Booster Station: BP-1, BP-2 | Allen-Bradley MicroLogix 1400 | 10.40.20.12 | Radio | Ridge Booster | Panel padlocked |
| RTU-03 | North Tank level | Allen-Bradley MicroLogix 1400 | 10.40.20.13 | Radio | North Tank |   |
| RTU-04 | Wells 3 and 4 | Allen-Bradley MicroLogix 1400 | 10.40.20.14 | Radio | Wellfield building | Well 4 drive replaced 10/2024 (ABB ACS580). Wells 1 and 2 sealed 2012. |

**Sheet: Contacts**

| Contacts, checked 05/14/2026 |   |   |   |   |
|---|---|---|---|---|
| Daniel Coleman left the District 08/2025. The contractor has covered his duties since. |   |   |   |   |
| Name | With | Job | Phone | Notes |
| Roy Roberts | District | Lead Operator | 218-555-0121 | On-call rotation. Gets alarm texts. |
| Clyde Adams | District | Operator | 218-555-0168 | On-call rotation. Gets alarm texts. New number 03/2026. |
| Deepa Franklin | District | Operations Superintendent | 218-555-0117 | Incident lead. Gets alarm texts. |
| Abebe Davis | District | Office Manager | 218-555-0133 | Opens the fire safe and storage room. After hours: call this number. |
| Randy Kaplan | District | General Manager | 218-555-0110 | Second person with the fire safe combination. Incident lead if Deepa is away. |
| Rice's Point Controls service desk | Contractor | 24-hour line | 218-555-0190 | On site within 2 hours, day or night (service agreement) |
| Justin Yoshida | Contractor | Controls Technician | 218-555-0184 | Reach through the service desk first |
| Reggie Grant | Contractor | Service Manager | 218-555-0181 | If the service desk does not answer in 15 minutes |
| Ashley Jordan | Contractor | Information Security Analyst | 218-555-0187 | Malware questions, evidence |
| Lakes Municipal Insurance Pool | Insurer | Cyber claims line, 24-hour | 218-555-0155 | Call the same day. Member no. is on the card in the fire safe. |
| Minnesota Duty Officer | State | 24-hour emergency line | 800-422-0798 | Loss of pressure or unsafe water |

## TWD\_SCADA\_Network\_Diagram.png

[Open the file](inputs/TWD_SCADA_Network_Diagram.png) · picture, 158 KB

Picture, 1235 x 786 pixels (158 KB).

## backup\_job\_history\_2026-04-13\_to\_2026-05-13.csv

[Open the file](inputs/backup_job_history_2026-04-13_to_2026-05-13.csv) · CSV table, 8 KB

| job\_run\_id | job\_name | target | start\_time | end\_time | size\_gb | result | message |
|---|---|---|---|---|---|---|---|
| 48212 | SRV1-Gateway | NAS-01 | 2026-04-13 00:30:00 | 2026-04-13 00:31:09 | 0.21 | Success |   |
| 48213 | SRV1-Image | NAS-01 | 2026-04-13 01:30:00 | 2026-04-13 01:55:04 | 62.2 | Success |   |
| 48214 | Historian-SQL | NAS-01 | 2026-04-13 02:15:00 | 2026-04-13 02:36:06 | 38.2 | Success |   |
| 48215 | Offline-Copy | DISK-B | 2026-04-13 03:30:00 | 2026-04-13 04:43:37 | 100.2 | Success |   |
| 48216 | SRV1-Gateway | NAS-01 | 2026-04-14 00:30:00 | 2026-04-14 00:31:32 | 0.21 | Success |   |
| 48217 | SRV1-Image | NAS-01 | 2026-04-14 01:30:00 | 2026-04-14 01:52:27 | 61.6 | Success |   |
| 48218 | Historian-SQL | NAS-01 | 2026-04-14 02:15:00 | 2026-04-14 02:35:04 | 38.2 | Success |   |
| 48219 | SRV1-Gateway | NAS-01 | 2026-04-15 00:30:00 | 2026-04-15 00:31:35 | 0.21 | Success |   |
| 48220 | SRV1-Image | NAS-01 | 2026-04-15 01:30:00 | 2026-04-15 01:55:36 | 61.7 | Success |   |
| 48221 | Historian-SQL | NAS-01 | 2026-04-15 02:15:00 | 2026-04-15 02:32:14 | 38.3 | Success |   |
| 48222 | SRV1-Gateway | NAS-01 | 2026-04-16 00:30:00 | 2026-04-16 00:31:37 | 0.22 | Success |   |
| 48223 | SRV1-Image | NAS-01 | 2026-04-16 01:30:00 | 2026-04-16 01:49:25 | 62.2 | Success |   |
| 48224 | Historian-SQL | NAS-01 | 2026-04-16 02:15:00 | 2026-04-16 02:32:14 | 38.3 | Success |   |
| 48225 | SRV1-Gateway | NAS-01 | 2026-04-17 00:30:00 | 2026-04-17 00:31:54 | 0.21 | Success |   |
| 48226 | SRV1-Image | NAS-01 | 2026-04-17 01:30:00 | 2026-04-17 01:51:09 | 62.0 | Success |   |
| 48227 | Historian-SQL | NAS-01 | 2026-04-17 02:15:00 | 2026-04-17 02:36:07 | 38.3 | Success |   |
| 48228 | SRV1-Gateway | NAS-01 | 2026-04-18 00:30:00 | 2026-04-18 00:31:35 | 0.22 | Success |   |
| 48229 | SRV1-Image | NAS-01 | 2026-04-18 01:30:00 | 2026-04-18 01:51:36 | 61.9 | Success |   |
| 48230 | Historian-SQL | NAS-01 | 2026-04-18 02:15:00 | 2026-04-18 02:33:23 | 38.4 | Success |   |
| 48231 | SRV1-Gateway | NAS-01 | 2026-04-19 00:30:00 | 2026-04-19 00:33:06 | 0 | Failed | Repository unreachable: NAS-01 (power outage) |
| 48232 | SRV1-Image | NAS-01 | 2026-04-19 01:30:00 | 2026-04-19 01:33:35 | 0 | Failed | Repository unreachable: NAS-01 (power outage) |
| 48233 | Historian-SQL | NAS-01 | 2026-04-19 02:15:00 | 2026-04-19 02:18:45 | 0 | Failed | Repository unreachable: NAS-01 (power outage) |
| 48234 | SRV1-Gateway | NAS-01 | 2026-04-20 00:30:00 | 2026-04-20 00:31:03 | 0.21 | Success |   |
| 48235 | SRV1-Image | NAS-01 | 2026-04-20 01:30:00 | 2026-04-20 01:52:34 | 62.3 | Success |   |
| 48236 | Historian-SQL | NAS-01 | 2026-04-20 02:15:00 | 2026-04-20 02:35:49 | 38.4 | Success |   |
| 48237 | Offline-Copy | DISK-A | 2026-04-20 03:30:00 | 2026-04-20 04:43:29 | 100.8 | Success |   |
| 48238 | SRV1-Gateway | NAS-01 | 2026-04-21 00:30:00 | 2026-04-21 00:31:29 | 0.22 | Success |   |
| 48239 | SRV1-Image | NAS-01 | 2026-04-21 01:30:00 | 2026-04-21 01:54:50 | 62.2 | Success |   |
| 48240 | Historian-SQL | NAS-01 | 2026-04-21 02:15:00 | 2026-04-21 02:33:44 | 38.4 | Success |   |
| 48241 | SRV1-Gateway | NAS-01 | 2026-04-22 00:30:00 | 2026-04-22 00:31:05 | 0.22 | Success |   |
| 48242 | SRV1-Image | NAS-01 | 2026-04-22 01:30:00 | 2026-04-22 01:53:56 | 62.5 | Success |   |
| 48243 | Historian-SQL | NAS-01 | 2026-04-22 02:15:00 | 2026-04-22 02:34:46 | 38.5 | Success |   |
| 48244 | SRV1-Gateway | NAS-01 | 2026-04-23 00:30:00 | 2026-04-23 00:31:38 | 0.21 | Success |   |
| 48245 | SRV1-Image | NAS-01 | 2026-04-23 01:30:00 | 2026-04-23 01:50:26 | 62.1 | Success |   |
| 48246 | Historian-SQL | NAS-01 | 2026-04-23 02:15:00 | 2026-04-23 02:33:48 | 38.5 | Success |   |
| 48247 | SRV1-Gateway | NAS-01 | 2026-04-24 00:30:00 | 2026-04-24 00:31:59 | 0.21 | Success |   |
| 48248 | SRV1-Image | NAS-01 | 2026-04-24 01:30:00 | 2026-04-24 01:56:42 | 62.5 | Success |   |
| 48249 | Historian-SQL | NAS-01 | 2026-04-24 02:15:00 | 2026-04-24 02:32:48 | 38.5 | Success |   |
| 48250 | SRV1-Gateway | NAS-01 | 2026-04-25 00:30:00 | 2026-04-25 00:31:50 | 0.22 | Success |   |
| 48251 | SRV1-Image | NAS-01 | 2026-04-25 01:30:00 | 2026-04-25 01:54:22 | 62.4 | Success |   |
| 48252 | Historian-SQL | NAS-01 | 2026-04-25 02:15:00 | 2026-04-25 02:36:31 | 38.6 | Success |   |
| 48253 | SRV1-Gateway | NAS-01 | 2026-04-26 00:30:00 | 2026-04-26 00:31:29 | 0.22 | Success |   |
| 48254 | SRV1-Image | NAS-01 | 2026-04-26 01:30:00 | 2026-04-26 01:50:17 | 63.0 | Success |   |
| 48255 | Historian-SQL | NAS-01 | 2026-04-26 02:15:00 | 2026-04-26 02:35:44 | 38.6 | Success |   |
| 48256 | SRV1-Gateway | NAS-01 | 2026-04-27 00:30:00 | 2026-04-27 00:31:03 | 0.22 | Success |   |
| 48257 | SRV1-Image | NAS-01 | 2026-04-27 01:30:00 | 2026-04-27 01:53:43 | 62.8 | Success |   |
| 48258 | Historian-SQL | NAS-01 | 2026-04-27 02:15:00 | 2026-04-27 02:35:18 | 38.6 | Success |   |
| 48259 | Offline-Copy | DISK-B | 2026-04-27 03:30:00 | 2026-04-27 04:49:24 | 101.3 | Success |   |
| 48260 | SRV1-Gateway | NAS-01 | 2026-04-28 00:30:00 | 2026-04-28 00:31:22 | 0.22 | Success |   |
| 48261 | SRV1-Image | NAS-01 | 2026-04-28 01:30:00 | 2026-04-28 01:49:22 | 63.2 | Success |   |
| 48262 | Historian-SQL | NAS-01 | 2026-04-28 02:15:00 | 2026-04-28 02:33:39 | 38.7 | Success |   |
| 48263 | SRV1-Gateway | NAS-01 | 2026-04-29 00:30:00 | 2026-04-29 00:31:03 | 0.21 | Success |   |
| 48264 | SRV1-Image | NAS-01 | 2026-04-29 01:30:00 | 2026-04-29 01:52:08 | 63.1 | Success |   |
| 48265 | Historian-SQL | NAS-01 | 2026-04-29 02:15:00 | 2026-04-29 02:33:25 | 38.7 | Success |   |
| 48266 | SRV1-Gateway | NAS-01 | 2026-04-30 00:30:00 | 2026-04-30 00:31:55 | 0.21 | Success |   |
| 48267 | SRV1-Image | NAS-01 | 2026-04-30 01:30:00 | 2026-04-30 01:56:28 | 62.4 | Success |   |
| 48268 | Historian-SQL | NAS-01 | 2026-04-30 02:15:00 | 2026-04-30 02:21:25 | 0 | Failed | Operating system error 112: not enough space on disk |
| 48269 | SRV1-Gateway | NAS-01 | 2026-05-01 00:30:00 | 2026-05-01 00:31:56 | 0.22 | Success |   |
| 48270 | SRV1-Image | NAS-01 | 2026-05-01 01:30:00 | 2026-05-01 01:51:55 | 63.2 | Success |   |

… (39 more rows in the original file)
