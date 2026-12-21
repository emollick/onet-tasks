# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Acquisition\_and\_Processing\_Notes.docx

[Open the file](inputs/26-0417_Acquisition_and_Processing_Notes.docx) · Word document, 39 KB

#### Acquisition and Processing Notes

| **Matter**                    | 26-0417, Tidelands Valve & Instrument, Inc. / C. Espinoza |
|-------------------------------|-----------------------------------------------------------|
| **Counsel**                   | Carol Collins (outside counsel for Tidelands)             |
| **Examiner of record**        | Assigned per matter sheet                                 |
| **Acquired and processed by** | Keisha Patel, forensic technician                         |
| **Notes date**                | July 9, 2026                                              |

##### 1. Evidence item

| **Item 01**          | Dell Latitude 5450 laptop, asset TVI-LT-0147, service tag 7KQ4R54                                                                      |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Storage**          | Samsung PM9C1a NVMe, 512 GB, one Windows volume (C:, label OS, volume serial 84D1-A6F3), BitLocker on. Recovery key from Tidelands IT. |
| **Operating system** | Windows 11 Pro 24H2, build 26100, installed February 24, 2025. Time zone set to Central.                                               |
| **Regular user**     | Caleb Espinoza, senior estimator. Account TIDELANDS\cespinoza                                                                          |
| **Other account**    | TVI-LT-0147\tvi-admin, local admin used by Tidelands IT only                                                                           |
| **Clock check**      | BIOS clock 2 seconds slow against NIST at intake. No correction applied.                                                               |

##### 2. Custody

| **Date / time (Central)** | **From**     | **To**                     | **Remarks**                                                                                                                                                  |
|---------------------------|--------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 06/12/2026 3:40 PM        | C. Espinoza  | D. Abernathy, Tidelands HR | Last day. Laptop, charger, badge and company USB stick TVI-USB-014. Laptop was already shut down. Locked in HR cabinet.                                      |
| 06/15/2026 about 8:45 AM  | D. Abernathy | T. Sandoval, Tidelands IT  | Booted once as tvi-admin with his IT stick plugged in, to confirm BitLocker status. Shut down and returned the same morning after counsel asked him to stop. |
| 07/06/2026 10:15 AM       | D. Abernathy | K. Patel                   | Picked up at Tidelands, sealed bag 008812.                                                                                                                   |
| 07/06/2026 11:30 AM       | K. Patel     | Pinemont evidence locker 3 |                                                                                                                                                              |

##### 3. Acquisition

July 7, 2026, 9:05 AM to 10:22 AM Central. Drive removed and imaged through a Tableau TX1 to E01, whole disk. Verified. Laptop has not been powered on in our custody.

| **Image**   | 26-0417_Item01.E01 (and .E02 to .E58)                            |
|-------------|------------------------------------------------------------------|
| **MD5**     | 6ee66f899e2cd29ad69023f0f4e2adf1                                 |
| **SHA-256** | df7a062159679323b6a7144a4bc22bb3b39916c2d03bfd871cbc4fa0ffeff3b5 |

##### 4. Exports supplied

| **File**                            | **What it is**                                                                                                                                                                                                                                                                       |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LT0147_MFT.csv                      | 1,499 rows. MFTECmd output of \$MFT, kept to \Users, \\Recycle.Bin and \Windows\Prefetch. AppData caches trimmed. Deleted records kept (InUse = False).                                                                                                                              |
| LT0147_UsnJrnl_J.csv                | 3,285 rows. MFTECmd output of \$J, same folders. Journal starts June 2, 2026, 2:00 PM Central. ParentPath is resolved from the \$MFT, so it shows where the parent folder ended up, not where it was at the time.                                                                    |
| LT0147_LNK_JumpLists_Shellbags.xlsx | LECmd, JLECmd and SBECmd output for cespinoza, one tab each. Empty columns removed.                                                                                                                                                                                                  |
| LT0147_EventLogs.csv                | 549 rows. EvtxECmd, May 1 to June 15, 2026. Security, System, Partition/Diagnostic and Kernel-PnP only. I dropped the raw Payload column and added VBR0_VSN, the volume serial I decoded from the Vbr0 field of each 1006 event. No log-cleared events (1102 or 104) in any channel. |
| LT0147_RegRipper_USB.txt            | RegRipper plugins for USB, mounted devices, time zone and profiles. SYSTEM, SOFTWARE and both user hives.                                                                                                                                                                            |
| setupapi.dev.log                    | Straight copy from C:\Windows\INF.                                                                                                                                                                                                                                                   |

All tool output is in UTC. setupapi.dev.log is in local time, the way Windows writes it. Full, untrimmed exports are on the lab server under 26-0417\Processing.

Tidelands_Removable_Media_Register.xlsx came from Tuan Sandoval by email on July 8. It is the client's document, not ours.

##### 5. Background from the client

- Espinoza gave notice Monday, June 1, 2026. Last day was Friday, June 12.

- Margaret Moreno, his manager, asked him to put his handover files on his company stick. He did that on June 8 and she copied them to the server.

- His working files lived in Documents\Estimating on the laptop. The team share is \\TVI-FS01\Estimating.

- Nobody at Tidelands approved a personal USB drive for him.

##### 6. House style for exhibits that go to counsel

- Central time first (CDT or CST), UTC in the next column. 24-hour clock.

- Every row names its source file and the record, entry or key it came from.

- Say what an artifact shows and keep inference in its own column or wording.

## LT0147\_EventLogs.csv

[Open the file](inputs/LT0147_EventLogs.csv) · CSV table, 131 KB

| RecordNumber | EventRecordId | TimeCreated | EventId | Level | Provider | Channel | Computer | UserId | MapDescription | UserName | PayloadData1 | PayloadData2 | PayloadData3 | PayloadData4 | PayloadData5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40111 | 40111 | 2026-05-01 12:49:40.9933655 | 12 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | System started |   | StartTime: 2026-05-01 12:49:40 |   |   |   |   |
| 204 | 204 | 2026-05-01 12:49:42.9933657 | 1006 | Info | Microsoft-Windows-Partition | Microsoft-Windows-Partition/Diagnostic | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Partition diagnostic (disk arrival/removal) |   | Manufacturer: NVMe | Model: PM9C1a Samsung 512GB | Capacity: 512110190592 | SerialNumber: 0025\_38B5\_41C0\_7A1E. | ParentId: PCI\\VEN\_144D&amp;DEV\_A80D |
| 40112 | 40112 | 2026-05-01 12:49:49.9933654 | 6005 | Info | EventLog | System | TVI-LT-0147.tidelandsvalve.local |   | Event log service started |   |   |   |   |   |   |
| 118214 | 118214 | 2026-05-01 12:50:13.9933658 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 2 | LogonId: 0x2C076E |   |   |
| 118240 | 118240 | 2026-05-01 13:15:54.0887904 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118250 | 118250 | 2026-05-01 14:05:58.3120884 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118268 | 118268 | 2026-05-01 14:15:24.7808235 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118284 | 118284 | 2026-05-01 14:21:32.9259571 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118299 | 118299 | 2026-05-01 14:48:13.2668396 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118322 | 118322 | 2026-05-01 15:43:37.9017352 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118340 | 118340 | 2026-05-01 15:51:44.2424280 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40113 | 40113 | 2026-05-01 15:52:41.1692801 | 15 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | Registry hive access history cleared |   | Hive: \\??\\C:\\ProgramData\\Microsoft\\Windows\\AppRepository\\Packages\\MicrosoftWindows.Client.CBS\\ActivationStore.dat |   |   |   |   |
| 40114 | 40114 | 2026-05-01 17:07:36.1209382 | 42 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System entering sleep |   | Reason: Lid close |   |   |   |   |
| 40115 | 40115 | 2026-05-01 17:51:12.9900526 | 107 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System resumed from sleep |   |   |   |   |   |   |
| 118369 | 118369 | 2026-05-01 17:51:21.9900525 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 7 | LogonId: 0x1218B2 |   |   |
| 118399 | 118399 | 2026-05-01 19:20:20.6197217 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118422 | 118422 | 2026-05-01 19:33:59.3877985 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40116 | 40116 | 2026-05-01 21:54:20.8670024 | 1074 | Info | User32 | System | TVI-LT-0147.tidelandsvalve.local |   | Initiated shutdown/restart | TIDELANDS\\cespinoza | Reason: Other (Unplanned) | Action: power off |   |   |   |
| 118424 | 118424 | 2026-05-01 21:54:21.8670025 | 4647 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local |   | User initiated logoff | TIDELANDS\\cespinoza | LogonId: 0x3B10D2 |   |   |   |   |
| 40117 | 40117 | 2026-05-01 21:54:28.8670022 | 6006 | Info | EventLog | System | TVI-LT-0147.tidelandsvalve.local |   | Event log service stopped |   |   |   |   |   |   |
| 40118 | 40118 | 2026-05-01 21:54:32.8670026 | 13 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | System stopped |   | StopTime: 2026-05-01 21:54:32 |   |   |   |   |
| 40119 | 40119 | 2026-05-04 12:45:24.2928404 | 12 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | System started |   | StartTime: 2026-05-04 12:45:24 |   |   |   |   |
| 205 | 205 | 2026-05-04 12:45:26.2928406 | 1006 | Info | Microsoft-Windows-Partition | Microsoft-Windows-Partition/Diagnostic | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Partition diagnostic (disk arrival/removal) |   | Manufacturer: NVMe | Model: PM9C1a Samsung 512GB | Capacity: 512110190592 | SerialNumber: 0025\_38B5\_41C0\_7A1E. | ParentId: PCI\\VEN\_144D&amp;DEV\_A80D |
| 40120 | 40120 | 2026-05-04 12:45:33.2928403 | 6005 | Info | EventLog | System | TVI-LT-0147.tidelandsvalve.local |   | Event log service started |   |   |   |   |   |   |
| 118434 | 118434 | 2026-05-04 12:45:57.2928407 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 2 | LogonId: 0x6224E |   |   |
| 118438 | 118438 | 2026-05-04 13:53:24.6168659 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118468 | 118468 | 2026-05-04 14:27:26.0753920 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40121 | 40121 | 2026-05-04 15:29:30.2305279 | 15 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | Registry hive access history cleared |   | Hive: \\??\\C:\\ProgramData\\Microsoft\\Windows\\AppRepository\\Packages\\MicrosoftWindows.Client.CBS\\ActivationStore.dat |   |   |   |   |
| 118478 | 118478 | 2026-05-04 16:45:44.9736742 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118486 | 118486 | 2026-05-04 16:53:59.6123654 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40122 | 40122 | 2026-05-04 17:07:25.2269067 | 42 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System entering sleep |   | Reason: System idle |   |   |   |   |
| 40123 | 40123 | 2026-05-04 17:57:14.2636404 | 107 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System resumed from sleep |   |   |   |   |   |   |
| 118490 | 118490 | 2026-05-04 17:57:26.2636406 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 7 | LogonId: 0x2C2198 |   |   |
| 118498 | 118498 | 2026-05-04 18:07:36.9256113 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118504 | 118504 | 2026-05-04 19:05:32.9873326 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118522 | 118522 | 2026-05-04 19:24:46.7749982 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118544 | 118544 | 2026-05-04 19:49:48.7327108 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40124 | 40124 | 2026-05-04 22:13:13.9503310 | 42 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System entering sleep |   | Reason: Lid close |   |   |   |   |
| 40125 | 40125 | 2026-05-05 12:42:44.8148897 | 107 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System resumed from sleep |   |   |   |   |   |   |
| 118570 | 118570 | 2026-05-05 12:42:54.8148897 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 7 | LogonId: 0x395B6B |   |   |
| 118583 | 118583 | 2026-05-05 14:17:48.2738260 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118591 | 118591 | 2026-05-05 14:28:15.6128850 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40126 | 40126 | 2026-05-05 15:03:04.1930973 | 16 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | Registry hive access history cleared |   | Hive: \\??\\C:\\ProgramData\\Microsoft\\Windows\\AppRepository\\Packages\\MicrosoftWindows.Client.CBS\\ActivationStore.dat |   |   |   |   |
| 118611 | 118611 | 2026-05-05 15:26:11.1440525 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118638 | 118638 | 2026-05-05 15:27:46.4547944 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118659 | 118659 | 2026-05-05 15:58:48.6781591 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118681 | 118681 | 2026-05-05 16:13:33.1096765 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40127 | 40127 | 2026-05-05 16:53:53.1690972 | 15 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | Registry hive access history cleared |   | Hive: \\??\\C:\\ProgramData\\Microsoft\\Windows\\AppRepository\\Packages\\MicrosoftWindows.Client.CBS\\ActivationStore.dat |   |   |   |   |
| 40128 | 40128 | 2026-05-05 17:07:54.5538780 | 42 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System entering sleep |   | Reason: Lid close |   |   |   |   |
| 40129 | 40129 | 2026-05-05 17:56:54.8754004 | 107 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System resumed from sleep |   |   |   |   |   |   |
| 118711 | 118711 | 2026-05-05 17:57:03.8754003 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 7 | LogonId: 0x360318 |   |   |
| 118725 | 118725 | 2026-05-05 18:07:18.5079753 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118729 | 118729 | 2026-05-05 18:25:17.9091807 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40130 | 40130 | 2026-05-05 19:16:51.8798249 | 16 | Info | Microsoft-Windows-Kernel-General | System | TVI-LT-0147.tidelandsvalve.local |   | Registry hive access history cleared |   | Hive: \\??\\C:\\ProgramData\\Microsoft\\Windows\\AppRepository\\Packages\\MicrosoftWindows.Client.CBS\\ActivationStore.dat |   |   |   |   |
| 118758 | 118758 | 2026-05-05 19:30:22.8603119 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 118781 | 118781 | 2026-05-05 19:50:07.9924614 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | NT AUTHORITY\\SYSTEM | Target: NT AUTHORITY\\SYSTEM | LogonType 5 | LogonId: 0x3E7 |   |   |
| 40131 | 40131 | 2026-05-05 22:20:39.6375992 | 42 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System entering sleep |   | Reason: Lid close |   |   |   |   |
| 40132 | 40132 | 2026-05-06 12:42:36.7179906 | 107 | Info | Microsoft-Windows-Kernel-Power | System | TVI-LT-0147.tidelandsvalve.local |   | System resumed from sleep |   |   |   |   |   |   |
| 118809 | 118809 | 2026-05-06 12:42:41.7179901 | 4624 | Info | Microsoft-Windows-Security-Auditing | Security | TVI-LT-0147.tidelandsvalve.local | S-1-5-18 | Successful logon | TIDELANDS\\cespinoza | Target: TIDELANDS\\cespinoza | LogonType 7 | LogonId: 0xD80D6 |   |   |

… (490 more rows and more columns in the original file)

## LT0147\_LNK\_JumpLists\_Shellbags.xlsx

[Open the file](inputs/LT0147_LNK_JumpLists_Shellbags.xlsx) · Excel workbook, 46 KB

**Sheet: LNK**

| SourceFile | SourceCreated | SourceModified | TargetCreated | TargetModified | TargetAccessed | FileSize | FileAttributes | DriveType | VolumeSerialNumber | VolumeLabel | LocalPath | NetworkPath | WorkingDirectory | TargetMFTEntryNumber | TargetMFTSequenceNumber |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Torrance Cryogenic Globe Valves 2025.pdf.lnk | 2025-09-18 15:12:34 | 2025-09-18 15:12:34 | 2025-08-06 19:02:10 | 2025-07-30 14:15:44 | 2025-09-18 15:12:32 | 18220417 | FileAttributeArchive | Removable storage media (Floppy, USB) | 2C1908E4 | VENDOR | D:\\2025 Catalog\\Torrance Cryogenic Globe Valves 2025.pdf |   | D:\\2025 Catalog |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Torrance List Pricing Sept 2025.pdf.lnk | 2025-09-18 15:19:06 | 2025-09-18 15:19:06 | 2025-08-06 19:02:26 | 2025-08-01 16:40:02 | 2025-09-18 15:19:04 | 2104733 | FileAttributeArchive | Removable storage media (Floppy, USB) | 2C1908E4 | VENDOR | D:\\2025 Catalog\\Torrance List Pricing Sept 2025.pdf |   | D:\\2025 Catalog |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\CEspinoza Resume 2026.docx.lnk | 2026-03-15 01:41:30 | 2026-03-15 01:41:30 | 2026-03-15 01:41:10 | 2026-03-15 02:18:52 | 2026-03-15 01:41:30 | 44718 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Desktop\\CEspinoza Resume 2026.docx |   | C:\\Users\\cespinoza\\Desktop | 0x1C7C6 | 14 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-068 Proposal.docx.lnk | 2026-05-01 13:23:45 | 2026-05-01 13:23:45 | 2025-03-24 18:52:11 | 2025-03-24 19:39:54 | 2026-05-01 13:23:45 | 124998 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-068 Anahuac Storage - Ball Vlv Repl\\TVI-25-068 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-068 Anahuac Storage - Ball Vlv Repl | 0x171BB | 2 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Bowdry Seal quote 27449.pdf.lnk | 2026-05-01 13:56:42 | 2026-05-01 13:56:42 | 2026-04-24 19:33:16 | 2026-04-24 19:33:16 | 2026-04-24 19:33:16 | 151941 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\Bowdry Seal quote 27449.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Kestrel Valve quote 32682.pdf.lnk | 2026-05-01 16:54:33 | 2026-05-01 16:54:33 | 2026-04-14 15:34:45 | 2026-04-14 15:34:45 | 2026-05-01 16:54:32 | 801553 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-057 Brazos Fork Gas - Manifold Skid\\Kestrel Valve quote 32682.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-057 Brazos Fork Gas - Manifold Skid | 0x2A794 | 3 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Amberly Controls quote 98050.pdf.lnk | 2026-05-04 19:23:25 | 2026-05-04 19:23:25 | 2026-04-29 19:41:11 | 2026-04-29 19:41:11 | 2026-05-04 19:23:25 | 915940 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\Amberly Controls quote 98050.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 0x50024 | 6 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Kestrel Valve quote 97888.pdf.lnk | 2026-05-04 19:44:36 | 2026-05-04 19:44:36 | 2026-01-13 22:12:26 | 2026-01-13 22:12:26 | 2026-01-13 22:12:26 | 288158 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-002 Oyster Creek Chemical - Pump Sta Vlvs\\Kestrel Valve quote 97888.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-002 Oyster Creek Chemical - Pump Sta Vlvs |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-019 Proposal - SENT.pdf.lnk | 2026-05-05 13:15:46 | 2026-05-05 13:15:46 | 2026-02-13 17:19:43 | 2026-02-13 17:19:43 | 2026-05-05 13:15:45 | 1503533 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-019 San Jacinto Blending - Relief Vlv Swap\\TVI-26-019 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-019 San Jacinto Blending - Relief Vlv Swap | 0x1A8CA | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-023 Proposal.docx.lnk | 2026-05-05 13:47:39 | 2026-05-05 13:47:39 | 2026-02-16 15:14:07 | 2026-02-16 15:40:20 | 2026-05-05 13:47:39 | 620969 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-023 Lost Lake Processing - Gate Vlv Blanket\\TVI-26-023 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-023 Lost Lake Processing - Gate Vlv Blanket | 0x4BF29 | 14 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Kestrel Valve quote 42416.pdf.lnk | 2026-05-05 13:56:51 | 2026-05-05 13:56:51 | 2026-01-23 16:39:27 | 2026-01-23 16:39:27 | 2026-01-23 16:39:27 | 484301 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-005 Double Bayou Water Auth - Relief Vlv Swap\\Kestrel Valve quote 42416.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-005 Double Bayou Water Auth - Relief Vlv Swap |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-038 Bid bond.pdf.lnk | 2026-05-05 14:09:24 | 2026-05-05 14:09:24 | 2026-03-09 21:06:33 | 2026-03-09 21:06:33 | 2026-03-09 21:06:33 | 283639 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-038 Double Bayou Water Auth - MOV Pkg\\TVI-26-038 Bid bond.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-038 Double Bayou Water Auth - MOV Pkg |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Valve tag list Harrow Pt.xlsx.lnk | 2026-05-06 14:14:20 | 2026-05-06 14:14:20 | 2026-05-05 22:14:20 | 2026-05-05 20:14:20 | 2026-05-06 14:14:20 | 66120 | FileAttributeArchive | Removable storage media (Floppy, USB) | 9C4177B2 | TVI014 | D:\\Field\\Valve tag list Harrow Pt.xlsx |   | D:\\Field |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Torrance Flow quote 80728.pdf.lnk | 2026-05-06 15:07:47 | 2026-05-06 15:07:47 | 2025-05-21 21:55:03 | 2025-05-21 21:55:03 | 2026-05-06 15:07:46 | 289890 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-081 Cedar Bayou Olefins - Tank Farm Isolation\\Torrance Flow quote 80728.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-081 Cedar Bayou Olefins - Tank Farm Isolation | 0x172C7 | 9 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-075 Proposal - SENT.pdf.lnk | 2026-05-07 13:20:32 | 2026-05-07 13:20:32 | 2026-05-20 16:35:53 | 2026-05-20 16:35:53 | 2026-05-20 16:35:53 | 721967 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-075 Brazos Fork Gas - ESD Vlv Upgrade\\TVI-26-075 Proposal - SENT.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-075 Brazos Fork Gas - ESD Vlv Upgrade |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-038 RFQ.pdf.lnk | 2026-05-07 14:28:04 | 2026-05-07 14:28:04 | 2025-02-26 15:34:24 | 2025-02-21 10:58:20 | 2026-05-07 14:28:04 | 3315815 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-038 Port Neches Polymers - Gate Vlv Blanket\\TVI-25-038 RFQ.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-038 Port Neches Polymers - Gate Vlv Blanket | 0xE0C8 | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-070 Proposal.docx.lnk | 2026-05-07 15:35:24 | 2026-05-07 15:35:24 | 2026-05-07 12:46:38 | 2026-05-07 14:12:40 | 2026-05-07 15:35:23 | 301354 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg\\TVI-26-070 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg | 0x5E8E9 | 3 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-037 Takeoff Rev 2.xlsx.lnk | 2026-05-07 16:17:48 | 2026-05-07 16:17:48 | 2026-03-09 19:03:06 | 2026-03-09 19:59:44 | 2026-05-07 16:17:48 | 179890 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-037 Cedar Bayou Olefins - Relief Vlv Swap\\TVI-26-037 Takeoff Rev 2.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-037 Cedar Bayou Olefins - Relief Vlv Swap | 0x2D911 | 7 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-109 P&amp;ID markup.pdf.lnk | 2026-05-11 14:21:36 | 2026-05-11 14:21:36 | 2025-08-08 18:57:34 | 2025-08-08 18:57:34 | 2026-05-11 14:21:36 | 17510398 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-109 Brazos Fork Gas - ESD Vlv Upgrade\\TVI-25-109 P&amp;ID markup.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-109 Brazos Fork Gas - ESD Vlv Upgrade | 0x35D54 | 9 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Bowdry Seal quote 22071.pdf.lnk | 2026-05-12 14:55:50 | 2026-05-12 14:55:50 | 2026-05-07 21:20:15 | 2026-05-07 21:20:15 | 2026-05-07 21:20:15 | 107280 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\Bowdry Seal quote 22071.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-014 Proposal.docx.lnk | 2026-05-13 19:00:28 | 2026-05-13 19:00:28 | 2026-01-28 15:13:10 | 2026-01-28 15:52:23 | 2026-05-13 19:00:27 | 412065 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-014 Calder Bay Midstream - MOV Pkg\\TVI-26-014 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-014 Calder Bay Midstream - MOV Pkg | 0x375BD | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-068 Takeoff.xlsx.lnk | 2026-05-13 20:25:32 | 2026-05-13 20:25:32 | 2025-03-25 14:24:56 | 2025-03-25 15:09:20 | 2026-05-13 20:25:31 | 721850 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-068 Anahuac Storage - Ball Vlv Repl\\TVI-25-068 Takeoff.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-068 Anahuac Storage - Ball Vlv Repl | 0xAF5D | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26 turnaround walkdown.pdf.lnk | 2026-05-14 18:31:02 | 2026-05-14 18:31:02 | 2026-05-14 02:31:02 | 2026-05-14 00:31:02 | 2026-05-14 18:31:02 | 2290114 | FileAttributeArchive | Removable storage media (Floppy, USB) | 9C4177B2 | TVI014 | D:\\Field\\TVI-26 turnaround walkdown.pdf |   | D:\\Field |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-005 RFQ.pdf.lnk | 2026-05-14 19:35:00 | 2026-05-14 19:35:00 | 2026-01-26 17:39:10 | 2026-01-26 17:39:10 | 2026-05-14 19:34:59 | 1515322 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-005 Double Bayou Water Auth - Relief Vlv Swap\\TVI-26-005 RFQ.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-005 Double Bayou Water Auth - Relief Vlv Swap | 0x4200F | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-067 Takeoff.xlsx.lnk | 2026-05-01 16:18:57 | 2026-05-15 14:48:06 | 2026-04-28 17:48:07 | 2026-05-01 16:29:22 | 2026-05-15 14:48:06 | 753163 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\TVI-26-067 Takeoff.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs | 0x4F54A | 4 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-093 Proposal.docx.lnk | 2026-05-15 16:07:54 | 2026-05-15 16:07:54 | 2025-06-20 13:28:41 | 2025-06-20 15:22:50 | 2026-05-15 16:07:54 | 597066 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-093 Double Bayou Water Auth - Turnaround Spares\\TVI-25-093 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-093 Double Bayou Water Auth - Turnaround Spares | 0x17FCC | 12 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Hexley Fittings quote 35012.pdf.lnk | 2026-05-15 16:13:37 | 2026-05-15 16:13:37 | 2026-01-27 20:40:13 | 2026-01-27 20:40:13 | 2026-01-27 20:40:13 | 634864 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-014 Calder Bay Midstream - MOV Pkg\\Hexley Fittings quote 35012.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-014 Calder Bay Midstream - MOV Pkg |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-067 Proposal - SENT.pdf.lnk | 2026-05-07 20:22:18 | 2026-05-18 14:33:00 | 2026-04-24 21:16:54 | 2026-04-24 21:16:54 | 2026-05-18 14:33:00 | 1235027 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\TVI-26-067 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs | 0x4F2EF | 10 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-125 Proposal.docx.lnk | 2026-05-18 19:16:10 | 2026-05-18 19:16:10 | 2025-10-14 15:16:14 | 2025-10-14 16:43:39 | 2026-05-18 19:16:10 | 603775 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-125 Brazos Fork Gas - Cryo Globe Vlvs\\TVI-25-125 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-125 Brazos Fork Gas - Cryo Globe Vlvs | 0x49AD7 | 5 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Norland Actuation quote 92563.pdf.lnk | 2026-05-19 15:31:30 | 2026-05-19 15:31:30 | 2025-07-28 20:00:05 | 2025-07-28 20:00:05 | 2026-05-19 15:31:29 | 777030 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-103 San Jacinto Blending - Ball Vlv Repl\\Norland Actuation quote 92563.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-103 San Jacinto Blending - Ball Vlv Repl | 0x26804 | 11 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-042 Proposal - SENT.pdf.lnk | 2026-05-19 15:44:03 | 2026-05-19 15:44:03 | 2026-03-17 13:23:57 | 2026-03-17 13:23:57 | 2026-05-19 15:44:03 | 515031 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-042 Calder Bay Midstream - Control Vlv Pkg\\TVI-26-042 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-042 Calder Bay Midstream - Control Vlv Pkg | 0x2741C | 4 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-062 Proposal - SENT.pdf.lnk | 2026-05-18 16:47:09 | 2026-05-19 20:58:48 | 2026-04-20 21:32:29 | 2026-04-20 21:32:29 | 2026-05-19 20:58:48 | 1234300 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\TVI-26-062 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 0x5C045 | 14 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Hexley Fittings quote 76108.pdf.lnk | 2026-05-20 13:44:31 | 2026-05-20 13:44:31 | 2025-06-30 21:35:32 | 2025-06-30 21:35:32 | 2026-05-20 13:44:31 | 322622 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-096 Calder Bay Midstream - Gate Vlv Blanket\\Hexley Fittings quote 76108.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-096 Calder Bay Midstream - Gate Vlv Blanket | 0x33F49 | 9 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-127 Proposal - SENT.pdf.lnk | 2026-05-20 13:51:00 | 2026-05-20 13:51:00 | 2025-10-20 19:23:26 | 2025-10-20 19:23:26 | 2026-05-20 13:50:59 | 618801 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-127 Double Bayou Water Auth - Control Vlv Pkg\\TVI-25-127 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-127 Double Bayou Water Auth - Control Vlv Pkg | 0xC552 | 3 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Torrance Flow quote 57295.pdf.lnk | 2026-05-20 13:56:40 | 2026-05-20 13:56:40 | 2026-04-02 18:48:05 | 2026-04-02 18:48:05 | 2026-04-02 18:48:05 | 374926 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-049 Cedar Bayou Olefins - MOV Pkg\\Torrance Flow quote 57295.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-049 Cedar Bayou Olefins - MOV Pkg |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-038 Proposal.docx.lnk | 2026-05-20 14:44:50 | 2026-05-20 14:44:50 | 2026-03-10 13:03:18 | 2026-03-10 13:55:17 | 2026-05-20 14:44:49 | 479025 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-038 Double Bayou Water Auth - MOV Pkg\\TVI-26-038 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-038 Double Bayou Water Auth - MOV Pkg | 0x112DF | 10 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Bowdry Seal quote 27449.pdf (2).lnk | 2026-05-04 14:07:18 | 2026-05-20 15:22:16 | 2026-04-24 19:33:16 | 2026-04-24 19:33:16 | 2026-05-20 15:22:15 | 151941 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\Bowdry Seal quote 27449.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs | 0x43167 | 12 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-25-109 Proposal.docx.lnk | 2026-05-20 16:02:47 | 2026-05-20 16:02:47 | 2025-08-15 18:46:46 | 2025-08-15 20:27:44 | 2026-05-20 16:02:47 | 434835 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-109 Brazos Fork Gas - ESD Vlv Upgrade\\TVI-25-109 Proposal.docx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-109 Brazos Fork Gas - ESD Vlv Upgrade | 0x22CB0 | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Site photos index.xlsx.lnk | 2026-05-21 13:44:51 | 2026-05-21 13:44:51 | 2026-05-20 21:44:50 | 2026-05-20 19:44:50 | 2026-05-21 13:44:50 | 30981 | FileAttributeArchive | Removable storage media (Floppy, USB) | 9C4177B2 | TVI014 | D:\\Field\\Site photos index.xlsx |   | D:\\Field |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Actuator Cost Build-up.xlsx.lnk | 2026-05-21 16:05:31 | 2026-05-21 16:05:31 | 2026-02-03 19:08:12 | 2026-05-21 16:33:06 | 2026-05-21 16:05:30 | 1207559 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\Pricing\\Actuator Cost Build-up.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\Pricing | 0x574F7 | 6 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-071 Proposal - SENT.pdf.lnk | 2026-05-05 18:09:07 | 2026-05-21 18:15:12 | 2026-05-04 13:51:16 | 2026-05-04 13:51:16 | 2026-05-21 18:15:12 | 754700 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\TVI-26-071 Proposal - SENT.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade | 0xAA2B | 9 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Kestrel Valve quote 28763.pdf.lnk | 2026-05-21 19:53:51 | 2026-05-21 19:53:51 | 2026-02-17 19:01:56 | 2026-02-17 19:01:56 | 2026-02-17 19:01:56 | 617761 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-031 Brazos Fork Gas - Pump Sta Vlvs\\Kestrel Valve quote 28763.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-031 Brazos Fork Gas - Pump Sta Vlvs |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Amberly Controls quote 60499.pdf.lnk | 2026-05-04 19:37:21 | 2026-05-22 14:48:50 | 2026-04-24 18:31:23 | 2026-04-24 18:31:23 | 2026-05-22 14:48:50 | 771262 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\Amberly Controls quote 60499.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs | 0x144E8 | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Amberly Controls quote 75698.pdf.lnk | 2026-05-01 20:41:21 | 2026-05-22 19:51:45 | 2026-04-16 14:00:16 | 2026-04-16 14:00:16 | 2026-05-22 19:51:45 | 440441 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-058 Brazos Fork Gas - Gate Vlv Blanket\\Amberly Controls quote 75698.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-058 Brazos Fork Gas - Gate Vlv Blanket | 0x55DB5 | 14 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-071 Bid bond.pdf.lnk | 2026-05-22 20:54:18 | 2026-05-22 20:54:18 | 2026-05-13 13:40:31 | 2026-05-13 13:40:31 | 2026-05-22 20:54:17 | 186693 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\TVI-26-071 Bid bond.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade | 0x5C8B7 | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-034 Takeoff.xlsx.lnk | 2026-05-26 13:43:08 | 2026-05-26 13:43:08 | 2026-03-09 20:58:52 | 2026-03-09 21:36:12 | 2026-05-26 13:43:08 | 335329 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-034 Redfish Pipeline - Actuator Retrofit\\TVI-26-034 Takeoff.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-034 Redfish Pipeline - Actuator Retrofit | 0x4B56F | 7 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-071 RFQ.pdf.lnk | 2026-05-26 13:55:03 | 2026-05-26 13:55:03 | 2026-05-19 14:11:41 | 2026-05-19 14:11:41 | 2026-05-26 13:55:03 | 3111757 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\TVI-26-071 RFQ.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade | 0x43652 | 12 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Amberly Controls quote 34124.pdf.lnk | 2026-05-26 14:57:21 | 2026-05-26 14:57:21 | 2025-02-26 15:34:16 | 2025-02-05 16:08:05 | 2026-05-26 14:57:21 | 541628 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-022 Oyster Creek Chemical - Cryo Globe Vlvs\\Amberly Controls quote 34124.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-022 Oyster Creek Chemical - Cryo Globe Vlvs | 0x4A393 | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Torrance Flow quote 77651.pdf.lnk | 2026-05-14 14:34:37 | 2026-05-26 19:12:49 | 2026-04-23 20:06:09 | 2026-04-23 20:06:09 | 2026-05-26 19:12:48 | 869599 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\Torrance Flow quote 77651.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 0x4E33B | 6 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-067 P&amp;ID markup.pdf.lnk | 2026-05-08 16:15:40 | 2026-05-27 13:59:51 | 2026-04-27 18:07:34 | 2026-04-27 18:07:34 | 2026-05-27 13:59:51 | 10039642 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs\\TVI-26-067 P&amp;ID markup.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-067 Anahuac Storage - Pump Sta Vlvs | 0x33BAF | 7 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-083 RFQ.pdf.lnk | 2026-05-27 16:33:10 | 2026-05-27 16:33:10 | 2026-05-25 18:25:16 | 2026-05-25 18:25:16 | 2026-05-27 16:33:10 | 1871068 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-083 San Jacinto Blending - Ball Vlv Repl\\TVI-26-083 RFQ.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-083 San Jacinto Blending - Ball Vlv Repl | 0x53A1F | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Customer Contact Master.xlsx.lnk | 2026-05-27 20:40:11 | 2026-05-27 20:40:11 | 2026-01-06 15:51:14 | 2026-05-27 21:01:19 | 2026-05-27 20:40:10 | 742905 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\Customers\\Customer Contact Master.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\Customers | 0x3D884 | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-062 RFQ.pdf.lnk | 2026-05-07 18:48:28 | 2026-05-28 13:04:14 | 2026-04-22 18:23:04 | 2026-04-22 18:23:04 | 2026-05-28 13:04:14 | 1011976 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\TVI-26-062 RFQ.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 0x416E6 | 13 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Bowdry Seal quote 98151.pdf.lnk | 2026-05-15 18:43:41 | 2026-05-28 16:33:28 | 2026-05-07 20:43:22 | 2026-05-07 20:43:22 | 2026-05-28 16:33:28 | 842575 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg\\Bowdry Seal quote 98151.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg | 0x54243 | 7 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-042 Takeoff Rev 2.xlsx.lnk | 2026-05-28 18:37:52 | 2026-05-28 18:37:52 | 2026-03-16 20:22:45 | 2026-03-16 20:36:27 | 2026-05-28 18:37:51 | 83885 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-042 Calder Bay Midstream - Control Vlv Pkg\\TVI-26-042 Takeoff Rev 2.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-042 Calder Bay Midstream - Control Vlv Pkg | 0x2E6AB | 8 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-062 Takeoff Rev 2.xlsx.lnk | 2026-05-08 18:46:05 | 2026-05-28 18:59:45 | 2026-04-30 17:43:18 | 2026-05-08 19:06:06 | 2026-05-28 18:59:44 | 644507 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\TVI-26-062 Takeoff Rev 2.xlsx |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 0x57C8E | 11 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-010 Proposal - SENT.pdf.lnk | 2026-05-28 19:00:25 | 2026-05-28 19:00:25 | 2026-02-02 21:43:40 | 2026-02-02 21:43:40 | 2026-02-02 21:43:40 | 1421529 | FileAttributeArchive | Network storage media | D20F33C8 | Data |   | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-010 Cedar Bayou Olefins - Control Vlv Pkg\\TVI-26-010 Proposal - SENT.pdf | \\\\TVI-FS01\\Estimating\\2026 Bids\\TVI-26-010 Cedar Bayou Olefins - Control Vlv Pkg |   |   |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\TVI-26-070 P&amp;ID markup.pdf.lnk | 2026-05-12 18:34:19 | 2026-05-29 15:55:11 | 2026-04-30 18:27:23 | 2026-04-30 18:27:23 | 2026-05-29 15:55:10 | 17267502 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg\\TVI-26-070 P&amp;ID markup.pdf |   | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg | 0x34896 | 10 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\Offer Letter CEspinoza signed.pdf.lnk | 2026-05-29 17:34:31 | 2026-05-29 17:34:31 | 2026-05-29 17:34:07 | 2026-05-29 17:34:09 | 2026-05-29 17:34:31 | 318655 | FileAttributeArchive | Fixed storage media (Hard drive) | 84D1A6F3 | OS | C:\\Users\\cespinoza\\Downloads\\Offer Letter CEspinoza signed.pdf |   | C:\\Users\\cespinoza\\Downloads | 0x2702C | 4 |

… (63 more rows and more columns in the original file)

**Sheet: JumpLists**

| SourceFile | AppId | AppIdDescription | DestListVersion | MRU | EntryNumber | CreationTime | LastModified | Hostname | Path | InteractionCount | PinStatus | TargetCreated | TargetModified | TargetAccessed | FileSize |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 0 | 26 | 2026-06-08 18:40:20 | 2026-06-12 13:45:28 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\Handover\\Open Bid Status 06-08-26.xlsx | 2 | FALSE | 2026-06-08 16:06:40 | 2026-06-08 18:52:27 | 2026-06-12 13:45:28 | 83551 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 1 | 35 | 2026-06-11 17:21:16 | 2026-06-11 17:21:16 | tvi-lt-0147 | D:\\TVI\\Open Quotes Log.xlsx | 1 | FALSE | 2026-06-11 17:20:02 | 2026-06-11 16:41:33 | 2026-06-11 17:21:16 | 174336 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 2 | 24 | 2026-06-04 23:11:25 | 2026-06-11 17:17:44 | tvi-lt-0147 | D:\\TVI\\Customers\\Customer Contact Master.xlsx | 2 | FALSE | 2026-06-04 22:58:10 | 2026-05-27 21:01:19 | 2026-06-11 17:17:44 | 742905 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 3 | 21 | 2026-06-04 23:02:19 | 2026-06-11 17:11:07 | tvi-lt-0147 | D:\\TVI\\Pricing\\TVI Price Book 2026 - Rev C.xlsx | 2 | FALSE | 2026-06-04 22:55:42 | 2026-06-10 02:17:26 | 2026-06-11 17:11:06 | 4815902 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 4 | 34 | 2026-06-11 16:30:12 | 2026-06-11 16:30:12 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\Open Quotes Log.xlsx | 1 | FALSE | 2026-01-05 14:52:17 | 2026-06-11 16:41:33 | 2026-06-11 16:30:12 | 174336 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 5 | 33 | 2026-06-11 01:56:12 | 2026-06-11 01:56:12 | tvi-lt-0147 | E:\\Caleb Backup\\TVI\\Pricing\\TVI Price Book 2026 - Rev C.xlsx | 1 | FALSE | 2026-06-11 01:51:08 | 2026-06-10 02:17:26 | 2026-06-11 01:56:12 | 4815902 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 6 | 32 | 2026-06-11 01:39:27 | 2026-06-11 01:39:27 | tvi-lt-0147 | C:\\Users\\cespinoza\\AppData\\Local\\Temp\\1cfd92c5-36e5-4653-8055-65bb4360d8e6\_2026 Bids.zip.d4c\\2026 Bids\\TVI-26-057 Brazos Fork Gas - Manifold Skid\\TVI-26-057 Takeoff.xlsx | 1 | FALSE | 2026-06-11 01:39:26 | 2026-04-13 21:37:30 | 2026-06-11 01:39:27 | 652540 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 7 | 8 | 2026-05-11 20:21:53 | 2026-06-10 20:40:36 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl\\TVI-26-062 Takeoff.xlsx | 6 | FALSE | 2026-04-24 15:43:59 | 2026-05-21 20:03:45 | 2026-06-10 20:40:36 | 474291 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 8 | 1 | 2026-05-01 13:47:55 | 2026-06-10 13:31:44 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-054 Anahuac Storage - Pump Sta Vlvs\\TVI-26-054 Takeoff.xlsx | 5 | FALSE | 2026-04-15 19:02:36 | 2026-05-22 14:50:57 | 2026-06-10 13:31:44 | 73528 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 9 | 31 | 2026-06-09 20:36:17 | 2026-06-09 20:36:17 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-075 Brazos Fork Gas - ESD Vlv Upgrade\\TVI-26-075 Takeoff.xlsx | 1 | FALSE | 2026-05-22 19:22:56 | 2026-05-22 20:05:43 | 2026-06-09 20:36:17 | 334448 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 10 | 28 | 2026-06-08 20:25:45 | 2026-06-09 19:46:20 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-075 Brazos Fork Gas - ESD Vlv Upgrade\\TVI-26-075 Takeoff Rev 2.xlsx | 2 | FALSE | 2026-05-12 14:59:09 | 2026-06-08 20:41:15 | 2026-06-09 19:46:20 | 581090 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 11 | 30 | 2026-06-09 13:25:44 | 2026-06-09 13:25:44 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-076 Oyster Creek Chemical - Control Vlv Pkg\\TVI-26-076 Takeoff.xlsx | 1 | FALSE | 2026-05-27 16:10:29 | 2026-05-27 18:02:08 | 2026-06-09 13:25:44 | 363199 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 12 | 29 | 2026-06-09 13:03:01 | 2026-06-09 13:03:01 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-070 Port Neches Polymers - Control Vlv Pkg\\TVI-26-070 Takeoff.xlsx | 1 | FALSE | 2026-05-04 18:12:10 | 2026-05-04 18:57:37 | 2026-06-09 13:03:01 | 413787 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 13 | 5 | 2026-05-07 13:13:56 | 2026-06-08 20:18:27 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\Copy of TVI-26-071 Takeoff.xlsx | 4 | FALSE | 2026-05-06 17:52:15 | 2026-05-07 13:48:01 | 2026-06-08 20:18:27 | 676420 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 14 | 27 | 2026-06-08 19:22:40 | 2026-06-08 19:22:40 | tvi-lt-0147 | D:\\Handover\\Open Bid Status 06-08-26.xlsx | 1 | FALSE | 2026-06-08 19:16:20 | 2026-06-08 18:52:27 | 2026-06-08 19:22:40 | 83551 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 15 | 13 | 2026-05-22 15:46:34 | 2026-06-08 16:02:38 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\2026 Bids\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade\\TVI-26-071 Takeoff Rev 2.xlsx | 2 | FALSE | 2026-05-07 19:49:14 | 2026-05-07 21:11:43 | 2026-06-08 16:02:38 | 94225 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 16 | 25 | 2026-06-05 15:24:00 | 2026-06-05 15:24:00 | tvi-lt-0147 | C:\\Users\\cespinoza\\Documents\\Estimating\\Handover\\Vendor contacts for handover.xlsx | 1 | FALSE | 2026-06-05 15:22:13 | 2026-06-05 15:49:56 | 2026-06-05 15:24:00 | 31870 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 17 | 23 | 2026-06-04 23:06:37 | 2026-06-04 23:06:37 | tvi-lt-0147 | D:\\TVI\\Pricing\\Actuator Cost Build-up.xlsx | 1 | FALSE | 2026-06-04 22:55:40 | 2026-05-21 16:33:06 | 2026-06-04 23:06:36 | 1207559 |
| C:\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent\\AutomaticDestinations\\b8ab77100df80ab2.automaticDestinations-ms | b8ab77100df80ab2 | Microsoft Excel Office 365 | 6 | 18 | 22 | 2026-06-04 23:04:08 | 2026-06-04 23:04:08 | tvi-lt-0147 | D:\\TVI\\Pricing\\Vendor Multipliers 2026.xlsx | 1 | FALSE | 2026-06-04 22:55:44 | 2026-04-30 20:47:22 | 2026-06-04 23:04:08 | 388214 |

… (the rest is in the original file)

## LT0147\_MFT.csv

[Open the file](inputs/LT0147_MFT.csv) · CSV table, 509 KB

| EntryNumber | SequenceNumber | InUse | ParentEntryNumber | ParentSequenceNumber | ParentPath | FileName | Extension | FileSize | ReferenceCount | ReparseTarget | IsDirectory | HasAds | IsAds | SI&lt;FN | uSecZeros |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41004 | 9 | False | 85185 | 10 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade | TVI-26-071 Takeoff.xlsx | .xlsx | 565595 | 1 |   | False | False | False | False | False |
| 41359 | 8 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | RFQ\_679368.zip | .zip | 3481464 | 1 |   | False | True | False | False | False |
| 41592 | 10 | False | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | acrord\_sbx\_4579.tmp | .tmp | 74715 | 1 |   | False | False | False | False | False |
| 42133 | 7 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | TeamsMeeting\_559.ics | .ics | 237048 | 1 |   | False | True | False | False | False |
| 42296 | 10 | False | 281885 | 6 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-019 San Jacinto Blending - Relief Vlv Swap | IMG\_5736.jpg | .jpg | 5241244 | 1 |   | False | False | False | False | False |
| 42481 | 13 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | CEspinoza Resume 2026.docx (2).lnk | .lnk | 1600 | 1 |   | False | False | False | False | False |
| 42524 | 14 | False | 101099 | 2 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-042 Calder Bay Midstream - Control Vlv Pkg | Hexley Fittings quote 96760.pdf | .pdf | 757805 | 1 |   | False | False | False | False | False |
| 42664 | 10 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | RFQ\_492919.zip | .zip | 1821896 | 1 |   | False | True | False | False | False |
| 42945 | 13 | False | 346690 | 3 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-076 Oyster Creek Chemical - Control Vlv Pkg | TVI-26-076 Takeoff Rev 2.xlsx | .xlsx | 160172 | 1 |   | False | False | False | False | False |
| 42961 | 5 | False | 369798 | 9 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R16QIF3\\Kids | IMG\_2714.jpg | .jpg | 2988873 | 1 |   | False | False | False | False | False |
| 43399 | 11 | True | 140322 | 12 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids\\TVI-24-081 Double Bayou Water Auth - Gate Vlv Blanket | TVI-24-081 RFQ.pdf | .pdf | 2026623 | 1 |   | False | False | False | False | False |
| 43449 | 6 | True | 111270 | 2 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids\\TVI-24-046 Galveston Dock Svcs - Manifold Skid | TVI-24-046 Bid bond.pdf | .pdf | 102346 | 1 |   | False | False | False | False | False |
| 43491 | 9 | True | 112112 | 8 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-109 Brazos Fork Gas - ESD Vlv Upgrade | Norland Actuation quote 74629.pdf | .pdf | 365324 | 1 |   | False | False | False | False | False |
| 43563 | 9 | False | 85185 | 10 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-071 Harrow Point Terminals - ESD Vlv Upgrade | TVI-26-071 Proposal - SENT.pdf | .pdf | 754700 | 1 |   | False | False | False | False | False |
| 43939 | 12 | True | 114302 | 12 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-077 Cedar Bayou Olefins - MOV Pkg | IMG\_2699.jpg | .jpg | 4488431 | 1 |   | False | False | False | False | False |
| 44160 | 8 | False | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | msedge\_url\_fetcher\_14349 |   | 68550 | 1 |   | False | False | False | False | False |
| 44659 | 11 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | Amberly Controls quote 75698.pdf.lnk | .lnk | 2370 | 1 |   | False | False | False | False | False |
| 44893 | 13 | True | 209962 | 6 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-068 Anahuac Storage - Ball Vlv Repl | TVI-25-068 Takeoff.xlsx | .xlsx | 721850 | 1 |   | False | False | False | False | False |
| 44932 | 4 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | Torrance Flow quote 45288.pdf | .pdf | 521755 | 1 |   | False | True | False | False | False |
| 45203 | 8 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | Valve weights chart.pdf.lnk | .lnk | 2364 | 1 |   | False | False | False | False | False |
| 45226 | 7 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | TVI-25-068 Proposal.docx.lnk | .lnk | 1790 | 1 |   | False | False | False | False | False |
| 45617 | 13 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | mso8C14.tmp | .tmp | 52179 | 1 |   | False | False | False | False | False |
| 45928 | 6 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | TVI-25-109 Proposal.docx.lnk | .lnk | 1038 | 1 |   | False | False | False | False | False |
| 46264 | 9 | True | 68570 | 9 | .\\Windows\\Prefetch | BACKGROUNDTASKHOST.EXE-E25A25C9.pf | .pf | 78056 | 1 |   | False | False | False | False | False |
| 46969 | 3 | True | 263131 | 6 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-070 Galveston Dock Svcs - Control Vlv Pkg | TVI-25-070 Proposal - SENT.pdf | .pdf | 885824 | 1 |   | False | False | False | False | False |
| 46986 | 13 | True | 146593 | 9 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-022 Oyster Creek Chemical - Cryo Globe Vlvs | TVI-25-022 RFQ.pdf | .pdf | 4234616 | 1 |   | False | False | False | False | False |
| 47335 | 4 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | acrord\_sbx\_4432.tmp | .tmp | 50447 | 1 |   | False | False | False | False | False |
| 47593 | 11 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | Open Quotes Log.xlsx (2).lnk | .lnk | 2062 | 1 |   | False | False | False | False | False |
| 47732 | 9 | True | 336617 | 10 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-063 Oyster Creek Chemical - Actuator Retrofit | TVI-25-063 Cover email.msg | .msg | 42109 | 1 |   | False | False | False | False | False |
| 47748 | 13 | True | 292008 | 8 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-135 Oyster Creek Chemical - Pump Sta Vlvs | TVI-25-135 RFQ.pdf | .pdf | 4273140 | 1 |   | False | False | False | False | False |
| 47825 | 9 | False | 263675 | 10 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-075 Brazos Fork Gas - ESD Vlv Upgrade | TVI-26-075 Takeoff.xlsx | .xlsx | 335472 | 1 |   | False | False | False | False | False |
| 47960 | 6 | True | 84692 | 2 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids | TVI-24-051 Oyster Creek Chemical - Gate Vlv Blanket |   | 0 | 1 |   | True | False | False | False | False |
| 49042 | 8 | False | 382817 | 13 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH | TVI-26-047 Brazos Fork Gas - Ball Vlv Repl |   | 0 | 1 |   | True | False | False | False | False |
| 49797 | 11 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | mso0776.tmp | .tmp | 82237 | 1 |   | False | False | False | False | False |
| 50060 | 6 | True | 365573 | 8 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids\\TVI-24-073 Double Bayou Water Auth - Turnaround Spares | TVI-24-073 Proposal - SENT.pdf | .pdf | 256727 | 1 |   | False | False | False | False | False |
| 50514 | 3 | True | 295598 | 6 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-127 Double Bayou Water Auth - Control Vlv Pkg | TVI-25-127 Proposal - SENT.pdf | .pdf | 618801 | 1 |   | False | False | False | False | False |
| 51125 | 7 | False | 281885 | 6 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-019 San Jacinto Blending - Relief Vlv Swap | TVI-26-019 Proposal.docx | .docx | 285770 | 1 |   | False | False | False | False | False |
| 51401 | 10 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | acrord\_sbx\_8291.tmp | .tmp | 38350 | 1 |   | False | False | False | False | False |
| 51668 | 5 | False | 116235 | 9 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147 | \$IR1MN6A.pdf | .pdf | 144 | 1 |   | False | False | False | False | False |
| 51696 | 14 | True | 371084 | 14 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids\\TVI-24-021 Anahuac Storage - Manifold Skid | TVI-24-021 RFQ.pdf | .pdf | 2753627 | 1 |   | False | False | False | False | False |
| 52047 | 6 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | msoCB41.tmp | .tmp | 13318 | 1 |   | False | False | False | False | False |
| 52121 | 5 | False | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | wct35D9.tmp | .tmp | 51628 | 1 |   | False | False | False | False | False |
| 52316 | 12 | False | 116963 | 14 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-041 Anahuac Storage - Pump Sta Vlvs | TVI-26-041 Proposal.docx | .docx | 236153 | 1 |   | False | False | False | False | False |
| 52582 | 12 | False | 156206 | 8 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-034 Redfish Pipeline - Actuator Retrofit | Kestrel Valve quote 37147.pdf | .pdf | 920566 | 1 |   | False | False | False | False | False |
| 52622 | 14 | False | 326982 | 8 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | TVI-26-062 Proposal.docx | .docx | 579072 | 1 |   | False | False | False | False | False |
| 53071 | 5 | True | 333804 | 2 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-016 San Jacinto Blending - ESD Vlv Upgrade | Bowdry Seal quote 31725.pdf | .pdf | 916119 | 1 |   | False | False | False | False | False |
| 53232 | 7 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | Hexley Fittings datasheet 130.pdf | .pdf | 2452957 | 1 |   | False | True | False | False | False |
| 53270 | 7 | True | 368194 | 8 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-038 Port Neches Polymers - Gate Vlv Blanket | Torrance Flow quote 78087.pdf | .pdf | 495071 | 1 |   | False | False | False | False | False |
| 53468 | 7 | True | 85118 | 7 | .\\Users\\cespinoza\\Documents\\Estimating\\2024 Bids\\TVI-24-024 Galveston Dock Svcs - Actuator Retrofit | Norland Actuation quote 12545.pdf | .pdf | 427014 | 1 |   | False | False | False | False | False |
| 53473 | 8 | False | 382817 | 13 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH | TVI-26-057 Brazos Fork Gas - Manifold Skid |   | 0 | 1 |   | True | False | False | False | False |
| 53713 | 2 | True | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | msedge\_url\_fetcher\_3635 |   | 1970 | 1 |   | False | False | False | False | False |
| 54303 | 7 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | Kestrel Valve quote 42416.pdf.lnk | .lnk | 1231 | 1 |   | False | False | False | False | False |
| 54561 | 14 | True | 358139 | 7 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids | TVI-25-075 Redfish Pipeline - Ball Vlv Repl |   | 0 | 1 |   | True | False | False | False | False |
| 54740 | 10 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | Bowdry Seal quote 30867.pdf | .pdf | 3519972 | 1 |   | False | True | False | False | False |
| 54953 | 9 | True | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | Site photos index.xlsx.lnk | .lnk | 2360 | 1 |   | False | False | False | False | False |
| 55357 | 9 | False | 382817 | 13 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH | TVI-26-078 Lost Lake Processing - MOV Pkg |   | 0 | 1 |   | True | False | False | False | False |
| 55659 | 8 | True | 202437 | 11 | .\\Users\\cespinoza\\Downloads | PO 46340.pdf | .pdf | 1668472 | 1 |   | False | True | False | False | False |
| 55751 | 12 | True | 390003 | 11 | .\\Users\\cespinoza\\Documents\\Estimating\\2025 Bids\\TVI-25-122 Redfish Pipeline - Manifold Skid | IMG\_2099.jpg | .jpg | 5101743 | 1 |   | False | False | False | False | False |
| 56154 | 3 | True | 68570 | 9 | .\\Windows\\Prefetch | CTFMON.EXE-4CCFD490.pf | .pf | 69451 | 1 |   | False | False | False | False | False |

… (1,440 more rows and more columns in the original file)

## LT0147\_RegRipper\_USB.txt

[Open the file](inputs/LT0147_RegRipper_USB.txt) · text, 10 KB

```
RegRipper 4.0 - output collected per plugin, K. Patel 2026-07-09
Matter 26-0417 / Item 01 (TVI-LT-0147)
Hives from E01 image: SYSTEM, SOFTWARE, NTUSER.DAT (cespinoza), NTUSER.DAT (tvi-admin)
Transaction logs replayed before parsing. All times UTC.

==============================================================================
  HIVE: SYSTEM   (ControlSet001 current)
==============================================================================

compname v.20090727
(System) Gets ComputerName and Hostname values from System hive

ComputerName    = TVI-LT-0147
TCP/IP Hostname = TVI-LT-0147

----------------------------------------
timezone v.20200518
(System) Get TimeZoneInformation key contents

TimeZoneInformation key
ControlSet001\Control\TimeZoneInformation
LastWrite Time 2026-03-08 08:00:01Z
  DaylightName   -> @tzres.dll,-161
  StandardName   -> @tzres.dll,-162
  Bias           -> 360 (6 hours)
  ActiveTimeBias -> 300 (5 hours)
  TimeZoneKeyName-> Central Standard Time

----------------------------------------
disablelastaccess v.20200517
(System) Get NTFSDisableLastAccessUpdate value

ControlSet001\Control\FileSystem
NtfsDisableLastAccessUpdate = 0x80000003  (System Managed, Last Access Updates Disabled)

----------------------------------------
shutdown v.20200518
(System) Gets ShutdownTime value from System hive

ControlSet001\Control\Windows key, ShutdownTime value
ShutdownTime  : 2026-06-15 14:03:17Z

----------------------------------------
usbstor v.20200515
(System) Get USBStor key info

USBStor
ControlSet001\Enum\USBStor

Disk&Ven_Apricorn&Prod_Secure_Key_3.0&Rev_0506 [2025-03-10 14:41:27Z]
  S/N: 112250904017638&0 [2026-06-08 19:05:12Z]
    Device Parameters LastWrite: [2025-03-10 14:41:27Z]
    Properties LastWrite       : [2026-06-08 19:38:50Z]
      FriendlyName          : Apricorn Secure Key 3.0 USB Device
      First InstallDate     : 2025-03-10 14:41:27Z
      InstallDate           : 2025-03-10 14:41:27Z
      Last Arrival          : 2026-06-08 19:05:12Z
      Last Removal          : 2026-06-08 19:38:50Z

Disk&Ven_General&Prod_UDisk&Rev_5.00 [2025-09-18 15:07:44Z]
  S/N: 7&2c61f0ab&0&_&0 [2025-09-18 15:07:49Z]
    Device Parameters LastWrite: [2025-09-18 15:07:44Z]
    Properties LastWrite       : [2025-09-18 15:31:20Z]
      FriendlyName          : General UDisk USB Device
      First InstallDate     : 2025-09-18 15:07:44Z
      InstallDate           : 2025-09-18 15:07:44Z
      Last Arrival          : 2025-09-18 15:07:49Z
      Last Removal          : 2025-09-18 15:31:20Z

Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_PMAP [2025-02-24 19:20:08Z]
  S/N: E0D55EA573DCF450F8A8043B&0 [2026-06-15 13:52:30Z]
    Device Parameters LastWrite: [2025-02-24 19:20:08Z]
    Properties LastWrite       : [2026-06-15 13:58:04Z]
      FriendlyName          : Kingston DataTraveler 3.0 USB Device
      First InstallDate     : 2025-02-24 19:20:08Z
      InstallDate           : 2025-02-24 19:20:08Z
      Last Arrival          : 2026-06-15 13:52:30Z
      Last Removal          : 2026-06-15 13:58:04Z

Disk&Ven_SanDisk&Prod_Ultra&Rev_1.00 [2026-06-04 22:52:11Z]
  S/N: 4C530001230714117482&0 [2026-06-11 17:08:21Z]
    Device Parameters LastWrite: [2026-06-04 22:52:11Z]
    Properties LastWrite       : [2026-06-11 17:31:47Z]
      FriendlyName          : SanDisk Ultra USB Device
      First InstallDate     : 2026-06-04 22:52:11Z
      InstallDate           : 2026-06-04 22:52:11Z
      Last Arrival          : 2026-06-11 17:08:21Z
      Last Removal          : 2026-06-11 17:31:47Z

Disk&Ven_WD&Prod_My_Passport_2626&Rev_1034 [2026-06-11 01:12:31Z]
  S/N: 575846314139384B37343231&0 [2026-06-11 01:12:36Z]
    Device Parameters LastWrite: [2026-06-11 01:12:31Z]
    Properties LastWrite       : [2026-06-11 02:44:09Z]
      FriendlyName          : WD My Passport 2626 USB Device
      First InstallDate     : 2026-06-11 01:12:31Z
      InstallDate           : 2026-06-11 01:12:31Z
      Last Arrival          : 2026-06-11 01:12:36Z
      Last Removal          : 2026-06-11 02:44:09Z

Other&Ven_WD&Prod_SES_Device&Rev_1034 [2026-06-11 01:12:31Z]
  S/N: 575846314139384B37343231&1 [2026-06-11 01:12:36Z]
    Device Parameters LastWrite: [2026-06-11 01:12:31Z]
    Properties LastWrite       : [2026-06-11 02:44:09Z]
      FriendlyName          : WD SES Device USB Device
      First InstallDate     : 2026-06-11 01:12:31Z
      InstallDate           : 2026-06-11 01:12:31Z
      Last Arrival          : 2026-06-11 01:12:36Z
      Last Removal          : 2026-06-11 02:44:09Z

----------------------------------------
usb v.20200515
(System) Get USB key info

ControlSet001\Enum\USB

ROOT_HUB30 [2025-02-24 17:20:05Z]
  S/N: 5&2a8c1f4&0&0 [2026-06-15 13:47:20Z]
    Service : USBHUB3
    Desc    : USB Root Hub (USB 3.0)

VID_0BDA&PID_5532 [2025-02-24 17:20:15Z]
  S/N: 0x0001 [2026-06-15 13:47:21Z]
    Service : usbccgp
    Desc    : Integrated_Webcam_FHD

VID_413C&PID_B06E [2025-03-03 14:40:12Z]
  S/N: 5&1f0e0c2a&0&4 [2026-06-12 12:48:10Z]
    Service : USBHUB3
    Desc    : Dell WD19S dock hub

VID_046D&PID_C548 [2025-03-03 14:40:30Z]
  S/N: 5&2a8c1f4&0&3 [2026-06-12 12:48:11Z]
    Service : usbccgp
    Desc    : Logi Bolt Receiver

VID_05AC&PID_12A8 [2025-04-02 17:11:40Z]
  S/N: 00008120001A34C90E8B401E [2026-06-09 18:02:55Z]
    Service : usbccgp
    Desc    : Apple iPhone (Apple Mobile Device USB Composite / MTP-PTP)

VID_04F9&PID_0041 [2025-07-08 19:31:02Z]
  S/N: 000K2J918273 [2025-07-08 19:31:02Z]
    Service : usbprint
    Desc    : Brother HL-L2370DW series

VID_0984&PID_1407 [2025-03-10 14:41:27Z]
  S/N: 112250904017638 [2026-06-08 19:05:12Z]
    Service : USBSTOR
    Desc    : USB Mass Storage Device

VID_ABCD&PID_1234 [2025-09-18 15:07:44Z]
  S/N: 6&19d0b7e2&0&2 [2025-09-18 15:07:49Z]
    Service : USBSTOR
    Desc    : USB Mass Storage Device

VID_0951&PID_1666 [2025-02-24 19:20:08Z]
  S/N: E0D55EA573DCF450F8A8043B [2026-06-15 13:52:30Z]
    Service : USBSTOR
    Desc    : USB Mass Storage Device

VID_0781&PID_5581 [2026-06-04 22:52:11Z]
  S/N: 4C530001230714117482 [2026-06-11 17:08:21Z]
    Service : USBSTOR
    Desc    : USB Mass Storage Device

VID_1058&PID_2626 [2026-06-11 01:12:31Z]
  S/N: 575846314139384B37343231 [2026-06-11 01:12:36Z]
    Service : USBSTOR
    Desc    : USB Mass Storage Device

----------------------------------------
mountdev v.20200517
(System) Return contents of System hive MountedDevices key

MountedDevices
LastWrite Time = 2026-06-15 13:52:30Z

\DosDevices\C:
  DMIO:ID: 9f2c41d7-30ee-4b59-a2c6-7d1b50e8c3a4

Device: _??_USBSTOR#Disk&Ven_Apricorn&Prod_Secure_Key_3.0&Rev_0506#112250904017638&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}
  \??\Volume{1f6c83d2-fdb8-11ef-9c12-c84bd61e70a9}

Device: _??_USBSTOR#Disk&Ven_General&Prod_UDisk&Rev_5.00#7&2c61f0ab&0&_&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}
  \??\Volume{8d32e6b5-94a2-11f0-9c27-c84bd61e70a9}

Device: _??_USBSTOR#Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_PMAP#E0D55EA573DCF450F8A8043B&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}
  \DosDevices\D:
  \??\Volume{77a0b1c4-f2e1-11ef-9c0f-c84bd61e70a9}

Device: _??_USBSTOR#Disk&Ven_SanDisk&Prod_Ultra&Rev_1.00#4C530001230714117482&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}
  \??\Volume{5b1e2f07-605f-11f1-9c3a-c84bd61e70a9}

Device: _??_USBSTOR#Disk&Ven_WD&Prod_My_Passport_2626&Rev_1034#575846314139384B37343231&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}
  \DosDevices\E:
  \??\Volume{c04d9a16-6528-11f1-9c3b-c84bd61e70a9}


==============================================================================
  HIVE: SOFTWARE
==============================================================================

winver v.20200525
(Software) Get Windows version & build info

ProductName               Windows 11 Pro
DisplayVersion            24H2
CurrentBuild              26100
InstallDate               2025-02-24 17:02:10Z
RegisteredOwner           Tidelands Valve & Instrument

----------------------------------------
profilelist v.20200518
(Software) Get content of ProfileList key

Path      : C:\Users\tvi-admin
SID       : S-1-5-21-701552318-2046613909-1387745210-1001
LastWrite : 2026-06-15 14:03:02Z

Path      : C:\Users\cespinoza
SID       : S-1-5-21-2894017735-1163920458-3370158842-1147
LastWrite : 2026-06-12 20:21:40Z

----------------------------------------
portdev v.20200525
(Software) Parses Windows Portable Devices key contents

Microsoft\Windows Portable Devices\Devices

Device    : DISK&VEN_APRICORN&PROD_SECURE_KEY_3.0&REV_0506
SN        : 112250904017638&0
LastWrite : 2026-06-08 19:05:12Z
Friendly  : TVI014

Device    : DISK&VEN_GENERAL&PROD_UDISK&REV_5.00
SN        : 7&2C61F0AB&0&_&0
LastWrite : 2025-09-18 15:07:49Z
Friendly  : VENDOR

Device    : DISK&VEN_KINGSTON&PROD_DATATRAVELER_3.0&REV_PMAP
SN        : E0D55EA573DCF450F8A8043B&0
LastWrite : 2026-06-15 13:52:30Z
Friendly  : TVI_TOOLS

Device    : DISK&VEN_SANDISK&PROD_ULTRA&REV_1.00
SN        : 4C530001230714117482&0
LastWrite : 2026-06-11 17:08:21Z
Friendly  : CE_USB

Device    : DISK&VEN_WD&PROD_MY_PASSPORT_2626&REV_1034
SN        : 575846314139384B37343231&0
LastWrite : 2026-06-11 01:12:36Z
Friendly  : My Passport

Device    : USB#VID_05AC&PID_12A8&MI_00
SN        : 00008120001A34C90E8B401E
LastWrite : 2025-04-02 17:11:52Z
Friendly  : Apple iPhone


==============================================================================
  HIVE: NTUSER.DAT   user profile: cespinoza
==============================================================================

mp2 v.20200526
(NTUSER.DAT) Gets user's MountPoints2 key contents

MountPoints2
Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2
LastWrite Time 2026-06-11 17:08:21Z

Remote Drives:
2026-06-08 13:02:14Z
  ##TVI-FS01#Estimating

Volumes:
2026-06-11 17:08:23Z
  {5b1e2f07-605f-11f1-9c3a-c84bd61e70a9}
2026-06-11 01:12:38Z
  {c04d9a16-6528-11f1-9c3b-c84bd61e70a9}
2026-06-08 19:05:14Z
  {1f6c83d2-fdb8-11ef-9c12-c84bd61e70a9}
2025-09-18 15:07:51Z
  {8d32e6b5-94a2-11f0-9c27-c84bd61e70a9}


==============================================================================
  HIVE: NTUSER.DAT   user profile: tvi-admin
==============================================================================

mp2 v.20200526
(NTUSER.DAT) Gets user's MountPoints2 key contents

MountPoints2
Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2
LastWrite Time 2026-06-15 13:52:30Z

Volumes:
2026-06-15 13:52:32Z
  {77a0b1c4-f2e1-11ef-9c0f-c84bd61e70a9}

```

## LT0147\_UsnJrnl\_J.csv

[Open the file](inputs/LT0147_UsnJrnl_J.csv) · CSV table, 554 KB

| Name | Extension | EntryNumber | SequenceNumber | ParentEntryNumber | ParentSequenceNumber | ParentPath | UpdateSequenceNumber | UpdateTimestamp | UpdateReasons | FileAttributes | OffsetToData |
|---|---|---|---|---|---|---|---|---|---|---|---|
| aed4918d-b17b-43e1-9b57-3a770ab7b19e.tmp | .tmp | 311627 | 7 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382080 | 2026-06-02 19:05:38.4108684 | FileCreate | Archive | 0 |
| aed4918d-b17b-43e1-9b57-3a770ab7b19e.tmp | .tmp | 311627 | 7 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382224 | 2026-06-02 19:05:38.4408684 | DataExtend\|FileCreate | Archive | 144 |
| aed4918d-b17b-43e1-9b57-3a770ab7b19e.tmp | .tmp | 311627 | 7 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382368 | 2026-06-02 19:05:38.4688684 | DataExtend\|FileCreate\|Close | Archive | 288 |
| aed4918d-b17b-43e1-9b57-3a770ab7b19e.tmp | .tmp | 311627 | 7 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382512 | 2026-06-02 19:05:44.4108680 | FileDelete\|Close | Archive | 432 |
| cd78eb7a-21fc-4a9c-9b71-dd156ce4a737.tmp | .tmp | 45408 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382840 | 2026-06-02 19:15:13.9437958 | FileCreate | Archive | 760 |
| cd78eb7a-21fc-4a9c-9b71-dd156ce4a737.tmp | .tmp | 45408 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318382984 | 2026-06-02 19:15:13.9797958 | DataExtend\|FileCreate | Archive | 904 |
| cd78eb7a-21fc-4a9c-9b71-dd156ce4a737.tmp | .tmp | 45408 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318383128 | 2026-06-02 19:15:14.0097959 | DataExtend\|FileCreate\|Close | Archive | 1048 |
| cd78eb7a-21fc-4a9c-9b71-dd156ce4a737.tmp | .tmp | 45408 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318383272 | 2026-06-02 19:15:45.9437950 | FileDelete\|Close | Archive | 1192 |
| \~DFBED55C5BAD73C026.TMP | .TMP | 66712 | 14 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318384624 | 2026-06-02 19:17:43.4902541 | FileCreate | Archive | 2544 |
| \~DFBED55C5BAD73C026.TMP | .TMP | 66712 | 14 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318384736 | 2026-06-02 19:17:43.5162541 | DataExtend\|FileCreate | Archive | 2656 |
| \~DFBED55C5BAD73C026.TMP | .TMP | 66712 | 14 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318384848 | 2026-06-02 19:17:43.5592541 | DataExtend\|FileCreate\|Close | Archive | 2768 |
| \~DFBED55C5BAD73C026.TMP | .TMP | 66712 | 14 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318386168 | 2026-06-02 19:19:13.4902541 | FileDelete\|Close | Archive | 4088 |
| msedge\_url\_fetcher\_23454 |   | 178622 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318386280 | 2026-06-02 19:20:28.7187277 | FileCreate | Archive | 4200 |
| msedge\_url\_fetcher\_23454 |   | 178622 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318386392 | 2026-06-02 19:20:28.7497277 | DataExtend\|FileCreate | Archive | 4312 |
| msedge\_url\_fetcher\_23454 |   | 178622 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318386504 | 2026-06-02 19:20:28.7597277 | DataExtend\|FileCreate\|Close | Archive | 4424 |
| Bowdry Seal quote 28705.pdf.lnk | .lnk | 182850 | 3 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318386712 | 2026-06-02 19:24:27.2641414 | FileCreate | Archive | 4632 |
| Bowdry Seal quote 28705.pdf.lnk | .lnk | 182850 | 3 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318387024 | 2026-06-02 19:24:27.2741414 | DataExtend\|FileCreate | Archive | 4944 |
| Bowdry Seal quote 28705.pdf.lnk | .lnk | 182850 | 3 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318387152 | 2026-06-02 19:24:27.3071414 | DataExtend\|FileCreate\|Close | Archive | 5072 |
| mso8F2A.tmp | .tmp | 170181 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318387464 | 2026-06-02 19:28:34.6917366 | FileCreate | Archive | 5384 |
| mso8F2A.tmp | .tmp | 170181 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318388760 | 2026-06-02 19:28:34.7307366 | DataExtend\|FileCreate | Archive | 6680 |
| mso8F2A.tmp | .tmp | 170181 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318388944 | 2026-06-02 19:28:34.7677366 | DataExtend\|FileCreate\|Close | Archive | 6864 |
| mso8F2A.tmp | .tmp | 170181 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389216 | 2026-06-02 19:28:45.6917367 | FileDelete\|Close | Archive | 7136 |
| mso5AFA.tmp | .tmp | 226468 | 10 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389304 | 2026-06-02 19:35:08.8315577 | FileCreate | Archive | 7224 |
| mso5AFA.tmp | .tmp | 226468 | 10 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389392 | 2026-06-02 19:35:08.8695577 | DataExtend\|FileCreate | Archive | 7312 |
| mso5AFA.tmp | .tmp | 226468 | 10 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389576 | 2026-06-02 19:35:08.9115577 | DataExtend\|FileCreate\|Close | Archive | 7496 |
| mso5AFA.tmp | .tmp | 226468 | 10 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389664 | 2026-06-02 19:36:25.8315574 | FileDelete\|Close | Archive | 7584 |
| 03de918a-898f-461b-8c03-a6fa40e22727.tmp | .tmp | 215496 | 13 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389752 | 2026-06-02 19:40:21.6568149 | FileCreate | Archive | 7672 |
| 03de918a-898f-461b-8c03-a6fa40e22727.tmp | .tmp | 215496 | 13 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318389896 | 2026-06-02 19:40:21.6698149 | DataExtend\|FileCreate | Archive | 7816 |
| 03de918a-898f-461b-8c03-a6fa40e22727.tmp | .tmp | 215496 | 13 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318390136 | 2026-06-02 19:40:21.7248149 | DataExtend\|FileCreate\|Close | Archive | 8056 |
| 03de918a-898f-461b-8c03-a6fa40e22727.tmp | .tmp | 215496 | 13 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318390280 | 2026-06-02 19:41:19.6568147 | FileDelete\|Close | Archive | 8200 |
| wct1A1C.tmp | .tmp | 68647 | 3 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318390520 | 2026-06-02 19:43:33.1695441 | FileCreate | Archive | 8440 |
| wct1A1C.tmp | .tmp | 68647 | 3 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318390792 | 2026-06-02 19:43:33.2035441 | DataExtend\|FileCreate | Archive | 8712 |
| wct1A1C.tmp | .tmp | 68647 | 3 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318390880 | 2026-06-02 19:43:33.2285441 | DataExtend\|FileCreate\|Close | Archive | 8800 |
| wct1A1C.tmp | .tmp | 68647 | 3 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318391152 | 2026-06-02 19:43:38.1695446 | FileDelete\|Close | Archive | 9072 |
| eaa3a01f-8a59-44bb-961e-a2276b29ad0f.tmp | .tmp | 353055 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318391424 | 2026-06-02 19:46:00.5518031 | FileCreate | Archive | 9344 |
| eaa3a01f-8a59-44bb-961e-a2276b29ad0f.tmp | .tmp | 353055 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318391752 | 2026-06-02 19:46:00.5548031 | DataExtend\|FileCreate | Archive | 9672 |
| eaa3a01f-8a59-44bb-961e-a2276b29ad0f.tmp | .tmp | 353055 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318391896 | 2026-06-02 19:46:00.5568031 | DataExtend\|FileCreate\|Close | Archive | 9816 |
| eaa3a01f-8a59-44bb-961e-a2276b29ad0f.tmp | .tmp | 353055 | 8 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318392040 | 2026-06-02 19:47:22.5518033 | FileDelete\|Close | Archive | 9960 |
| msedge\_url\_fetcher\_26258 |   | 53610 | 4 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318392368 | 2026-06-02 19:48:00.4896131 | FileCreate | Archive | 10288 |
| msedge\_url\_fetcher\_26258 |   | 53610 | 4 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318392576 | 2026-06-02 19:48:00.5096131 | DataExtend\|FileCreate | Archive | 10496 |
| msedge\_url\_fetcher\_26258 |   | 53610 | 4 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318392784 | 2026-06-02 19:48:00.5276131 | DataExtend\|FileCreate\|Close | Archive | 10704 |
| msedge\_url\_fetcher\_26258 |   | 53610 | 4 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318393080 | 2026-06-02 19:48:58.4896139 | FileDelete\|Close | Archive | 11000 |
| msedge\_url\_fetcher\_18655 |   | 206024 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318394400 | 2026-06-02 19:49:50.4093093 | FileCreate | Archive | 12320 |
| msedge\_url\_fetcher\_18655 |   | 206024 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318394512 | 2026-06-02 19:49:50.4473093 | DataExtend\|FileCreate | Archive | 12432 |
| msedge\_url\_fetcher\_18655 |   | 206024 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318395832 | 2026-06-02 19:49:50.4813093 | DataExtend\|FileCreate\|Close | Archive | 13752 |
| msedge\_url\_fetcher\_18655 |   | 206024 | 5 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318395944 | 2026-06-02 19:49:58.4093091 | FileDelete\|Close | Archive | 13864 |
| \~\$I-26-062 Proposal.docx | .docx | 231830 | 3 | 326982 | 8 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 48318397264 | 2026-06-02 19:51:58.2256015 | FileCreate | Hidden\|Archive | 15184 |
| \~\$I-26-062 Proposal.docx | .docx | 231830 | 3 | 326982 | 8 | .\\\$Recycle.Bin\\S-1-5-21-2894017735-1163920458-3370158842-1147\\\$R7EDCGH\\TVI-26-062 Galveston Dock Svcs - Ball Vlv Repl | 48318397376 | 2026-06-02 19:51:58.2356015 | DataExtend\|FileCreate\|Close | Hidden\|Archive | 15296 |
| TVI-26-062 Proposal.docx.lnk | .lnk | 192494 | 14 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318398696 | 2026-06-02 19:51:58.3256015 | DataOverwrite | Archive | 16616 |
| TVI-26-062 Proposal.docx.lnk | .lnk | 192494 | 14 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318398816 | 2026-06-02 19:51:58.3456015 | DataOverwrite\|Close | Archive | 16736 |
| wct0D19.tmp | .tmp | 342703 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318398936 | 2026-06-02 19:54:34.1694697 | FileCreate | Archive | 16856 |
| wct0D19.tmp | .tmp | 342703 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318399024 | 2026-06-02 19:54:34.1944697 | DataExtend\|FileCreate | Archive | 16944 |
| wct0D19.tmp | .tmp | 342703 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318399112 | 2026-06-02 19:54:34.2374697 | DataExtend\|FileCreate\|Close | Archive | 17032 |
| wct0D19.tmp | .tmp | 342703 | 9 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318400408 | 2026-06-02 19:54:51.1694694 | FileDelete\|Close | Archive | 18328 |
| TVI-26-067 RFQ.pdf.lnk | .lnk | 225359 | 13 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318401704 | 2026-06-02 20:00:17.9217245 | DataOverwrite | Archive | 19624 |
| TVI-26-067 RFQ.pdf.lnk | .lnk | 225359 | 13 | 89376 | 3 | .\\Users\\cespinoza\\AppData\\Roaming\\Microsoft\\Windows\\Recent | 48318401808 | 2026-06-02 20:00:17.9417245 | DataOverwrite\|Close | Archive | 19728 |
| mso1FD0.tmp | .tmp | 131876 | 6 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318401912 | 2026-06-02 20:05:24.6217004 | FileCreate | Archive | 19832 |
| mso1FD0.tmp | .tmp | 131876 | 6 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318402184 | 2026-06-02 20:05:24.6347004 | DataExtend\|FileCreate | Archive | 20104 |
| mso1FD0.tmp | .tmp | 131876 | 6 | 169162 | 9 | .\\Users\\cespinoza\\AppData\\Local\\Temp | 48318402272 | 2026-06-02 20:05:24.6647004 | DataExtend\|FileCreate\|Close | Archive | 20192 |

… (3,226 more rows in the original file)

## Tidelands\_Removable\_Media\_Register.xlsx

[Open the file](inputs/Tidelands_Removable_Media_Register.xlsx) · Excel workbook, 7 KB

**Sheet: USB Register**

| Tidelands Valve &amp; Instrument, Inc. - Removable Media Register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kept by IT (T. Sandoval). Last updated 06/29/2026. Company data goes on registered sticks only - IT Policy 7.2 |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Make / model | Size | Serial no. | Encrypted | Assigned to | Dept | Issued | Returned | Status | Notes |
| TVI-USB-001 | Kingston DataTraveler 3.0 | 32 GB | E0D55EA573DCF450F8A7F11C | N | IT | IT | 2024-01-09 |   | In use | Win install media |
| TVI-USB-002 | Kingston DataTraveler 3.0 | 32 GB | E0D55EA573DCF450F8A8043B | N | T. Sandoval | IT | 2024-01-09 |   | In use | IT toolkit. Label TVI\_TOOLS |
| TVI-USB-003 | SanDisk Ultra | 64 GB | 4C530000190822110364 | N | Shop floor kiosk | Shop | 2024-02-20 |   | In use | CNC program transfer |
| TVI-USB-004 | SanDisk Ultra | 64 GB | 4C530000190822110397 | N | Shop floor kiosk | Shop | 2024-02-20 |   | Lost | Reported 08/2025, nothing on it but G-code |
| TVI-USB-005 | SanDisk Ultra | 64 GB | 4C530000260822114015 | N | QA lab | QA | 2024-02-20 |   | In use | Hydrotest charts |
| TVI-USB-006 | Seagate Expansion | 2 TB | NAB7X4QK | N | Accounting | Acctg | 2024-03-11 |   | In use | Monthly close backup, in safe |
| TVI-USB-007 | Apricorn Secure Key 3.0 | 16 GB | 112250904017211 | Y | S. Crabtree | Sales | 2024-05-02 |   | In use |   |
| TVI-USB-008 | Apricorn Secure Key 3.0 | 16 GB | 112250904017215 | Y | M. Moreno | Estimating | 2024-05-02 |   | In use | PIN reset 11/2025 |
| TVI-USB-009 | Apricorn Secure Key 3.0 | 16 GB | 112250904017220 | Y | Field svc pool | Service | 2024-05-02 |   | In use | Check out w/ dispatcher |
| TVI-USB-010 | Apricorn Secure Key 3.0 | 16 GB | 112250904017222 | Y | Field svc pool | Service | 2024-05-02 |   | In use |   |
| TVI-USB-011 | SanDisk Ultra | 64 GB | 4C530000260822114102 | N | Trade show | Sales | 2024-09-16 | 2025-01-13 | Retired | Destroyed 01/2025 |
| TVI-USB-012 | WD My Passport | 1 TB | WX71A88H2KTN | N | QA lab | QA | 2024-10-07 |   | In use | RT film scans. S/N is off the sticker |
| TVI-USB-013 | Apricorn Secure Key 3.0 | 16 GB | 112250904017629 | Y | D. Abernathy | HR | 2025-03-10 |   | In use |   |
| TVI-USB-014 | Apricorn Secure Key 3.0 | 16 GB | 112250904017638 | Y | C. Espinoza | Estimating | 2025-03-10 | 2026-06-12 | Returned | Handed to HR w/ laptop, in Denise's cabinet. Volume label TVI014 |
| TVI-USB-015 | Apricorn Secure Key 3.0 | 16 GB | 112250904017644 | Y | Spare | IT | 2025-03-10 |   | In stock |   |
| TVI-USB-016 | Apricorn Secure Key 3.0 | 16 GB | 112250904017651 | Y | Spare | IT | 2025-03-10 |   | In stock |   |

## setupapi.dev.log

[Open the file](inputs/setupapi.dev.log) · log, 52 KB

```
[Device Install Log]
     OS Version = 10.0.26100
     Service Pack = 0.0
     Suite = 0x0100
     ProductType = 1
     Architecture = amd64

[BeginLog]

>>>  [Device Install (Hardware initiated) - PCI\VEN_8086&DEV_7D55&SUBSYS_0CB01028&REV_08\3&11583659&0&10]
>>>  Section start 2025/02/24 11:19:50.973
     dvi: {Build Driver List} 11:19:51.037
     dvi:      Searching for hardware ID(s):
     dvi:           pci\ven_8086&dev_7d55&subsys_0cb01028&rev_08
     dvi:      Created Driver Node:
     dvi:           HardwareID   - PCI\VEN_8086&DEV_7D55&SUBSYS_0CB01028&REV_08
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\iigd_dch.inf_amd64_8c0b8e29f94baf19\iigd_dch.inf
     dvi:           DrvVersion   - 31.0.101.5592
     dvi:           Class        - Display
     dvi: {Build Driver List - exit(0x00000000)} 11:19:51.303
     dvi: {Core Device Install} 11:19:51.303
     dvi:      Installed device 'PCI\VEN_8086&DEV_7D55&SUBSYS_0CB01028&REV_08\3&11583659&0&10'.
     dvi: {Core Device Install - exit(0x00000000)} 11:19:51.857
<<<  Section end 2025/02/24 11:19:51.857
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USB\ROOT_HUB30\5&2a8c1f4&0&0]
>>>  Section start 2025/02/24 11:20:05.608
     dvi: {Build Driver List} 11:20:05.681
     dvi:      Searching for hardware ID(s):
     dvi:           usb\root_hub30
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\ROOT_HUB30
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usbhub3.inf_amd64_78cc5d9bd59ea116\usbhub3.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 11:20:05.902
     dvi: {Core Device Install} 11:20:05.902
     dvi:      Installed device 'USB\ROOT_HUB30\5&2a8c1f4&0&0'.
     dvi: {Core Device Install - exit(0x00000000)} 11:20:07.196
<<<  Section end 2025/02/24 11:20:07.196
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USB\VID_0BDA&PID_5532\0x0001]
>>>  Section start 2025/02/24 11:20:15.870
     dvi: {Build Driver List} 11:20:15.936
     dvi:      Searching for hardware ID(s):
     dvi:           usb\vid_0bda&pid_5532
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\VID_0BDA&PID_5532
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usb.inf_amd64_ee40b7efee863715\usb.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 11:20:16.309
     dvi: {Core Device Install} 11:20:16.309
     dvi:      Installed device 'USB\VID_0BDA&PID_5532\0x0001'.
     dvi: {Core Device Install - exit(0x00000000)} 11:20:17.093
<<<  Section end 2025/02/24 11:20:17.093
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - PCI\VEN_8086&DEV_7E40&SUBSYS_00908086\3&11583659&0&A3]
>>>  Section start 2025/02/24 11:21:40.496
     dvi: {Build Driver List} 11:21:40.530
     dvi:      Searching for hardware ID(s):
     dvi:           pci\ven_8086&dev_7e40&subsys_00908086
     dvi:      Created Driver Node:
     dvi:           HardwareID   - PCI\VEN_8086&DEV_7E40&SUBSYS_00908086
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\netwtw14.inf_amd64_76cdf18706cef48d\netwtw14.inf
     dvi:           DrvVersion   - 23.60.0.10
     dvi:           Class        - Net
     dvi: {Build Driver List - exit(0x00000000)} 11:21:40.930
     dvi: {Core Device Install} 11:21:40.930
     dvi:      Installed device 'PCI\VEN_8086&DEV_7E40&SUBSYS_00908086\3&11583659&0&A3'.
     dvi: {Core Device Install - exit(0x00000000)} 11:21:41.579
<<<  Section end 2025/02/24 11:21:41.579
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - HDAUDIO\FUNC_01&VEN_10EC&DEV_0236&SUBSYS_10280CB0\4&2f1a6b8e&0&0001]
>>>  Section start 2025/02/24 11:22:12.295
     dvi: {Build Driver List} 11:22:12.366
     dvi:      Searching for hardware ID(s):
     dvi:           hdaudio\func_01&ven_10ec&dev_0236&subsys_10280cb0
     dvi:      Created Driver Node:
     dvi:           HardwareID   - HDAUDIO\FUNC_01&VEN_10EC&DEV_0236&SUBSYS_10280CB0
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\hdxdellcsmb.inf_amd64_ee62309da3eb3ce0\hdxdellcsmb.inf
     dvi:           DrvVersion   - 6.0.9618.1
     dvi:           Class        - MEDIA
     dvi: {Build Driver List - exit(0x00000000)} 11:22:12.462
     dvi: {Core Device Install} 11:22:12.462
     dvi:      Installed device 'HDAUDIO\FUNC_01&VEN_10EC&DEV_0236&SUBSYS_10280CB0\4&2f1a6b8e&0&0001'.
     dvi: {Core Device Install - exit(0x00000000)} 11:22:12.729
<<<  Section end 2025/02/24 11:22:12.729
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USB\VID_0951&PID_1666\E0D55EA573DCF450F8A8043B]
>>>  Section start 2025/02/24 13:20:07.035
     dvi: {Build Driver List} 13:20:07.097
     dvi:      Searching for hardware ID(s):
     dvi:           usb\vid_0951&pid_1666
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\VID_0951&PID_1666
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usbstor.inf_amd64_c4c8a9c4361e2b97\usbstor.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 13:20:07.666
     dvi: {Core Device Install} 13:20:07.666
     dvi:      Installed device 'USB\VID_0951&PID_1666\E0D55EA573DCF450F8A8043B'.
     dvi: {Core Device Install - exit(0x00000000)} 13:20:08.114
<<<  Section end 2025/02/24 13:20:08.114
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_PMAP\E0D55EA573DCF450F8A8043B&0]
>>>  Section start 2025/02/24 13:20:08.235
     dvi: {Build Driver List} 13:20:08.307
     dvi:      Searching for hardware ID(s):
     dvi:           usbstor\disk&ven_kingston&prod_datatraveler_3.0&rev_pmap
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_PMAP
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\disk.inf_amd64_69c519502b3fbd56\disk.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - DiskDrive
     dvi: {Build Driver List - exit(0x00000000)} 13:20:08.569
     dvi: {Core Device Install} 13:20:08.569
     dvi:      Installed device 'USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_PMAP\E0D55EA573DCF450F8A8043B&0'.
     dvi: {Core Device Install - exit(0x00000000)} 13:20:09.597
<<<  Section end 2025/02/24 13:20:09.597
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - SWD\WPDBUSENUM\_??_USBSTOR#DISK&VEN_KINGSTON&PROD_DATATRAVELER_3.0&REV_PMAP#E0D55EA573DCF450F8A8043B&0#{53F56307-B6BF-11D0-94F2-00A0C91EFB8B}]
>>>  Section start 2025/02/24 13:20:10.135
     dvi: {Build Driver List} 13:20:10.191
     dvi:      Searching for hardware ID(s):
     dvi:           swd\wpdbusenum
     dvi:      Created Driver Node:
     dvi:           HardwareID   - SWD\WPDBUSENUM
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\wpdfs.inf_amd64_8a670dbd976814af\wpdfs.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - WPD
     dvi: {Build Driver List - exit(0x00000000)} 13:20:10.775
     dvi: {Core Device Install} 13:20:10.775
     dvi:      Installed device 'SWD\WPDBUSENUM\_??_USBSTOR#DISK&VEN_KINGSTON&PROD_DATATRAVELER_3.0&REV_PMAP#E0D55EA573DCF450F8A8043B&0#{53F56307-B6BF-11D0-94F2-00A0C91EFB8B}'.
     dvi: {Core Device Install - exit(0x00000000)} 13:20:11.062
<<<  Section end 2025/02/24 13:20:11.062
<<<  [Exit status: SUCCESS]


[Boot Session: 2025/03/03 07:41:12.500]

>>>  [Device Install (Hardware initiated) - USB\VID_413C&PID_B06E\5&1f0e0c2a&0&4]
>>>  Section start 2025/03/03 08:40:12.833
     dvi: {Build Driver List} 08:40:12.885
     dvi:      Searching for hardware ID(s):
     dvi:           usb\vid_413c&pid_b06e
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\VID_413C&PID_B06E
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usbhub3.inf_amd64_3d578df3d44e9820\usbhub3.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 08:40:13.084
     dvi: {Core Device Install} 08:40:13.084
     dvi:      Installed device 'USB\VID_413C&PID_B06E\5&1f0e0c2a&0&4'.
     dvi: {Core Device Install - exit(0x00000000)} 08:40:14.455
<<<  Section end 2025/03/03 08:40:14.455
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USB\VID_046D&PID_C548\5&2a8c1f4&0&3]
>>>  Section start 2025/03/03 08:40:30.013
     dvi: {Build Driver List} 08:40:30.039
     dvi:      Searching for hardware ID(s):
     dvi:           usb\vid_046d&pid_c548
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\VID_046D&PID_C548
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usb.inf_amd64_2891dd554e0464b3\usb.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 08:40:30.190
     dvi: {Core Device Install} 08:40:30.190
     dvi:      Installed device 'USB\VID_046D&PID_C548\5&2a8c1f4&0&3'.
     dvi: {Core Device Install - exit(0x00000000)} 08:40:30.749
<<<  Section end 2025/03/03 08:40:30.749
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - DISPLAY\DEL4231\5&3a1b7c22&0&UID4355]
>>>  Section start 2025/03/03 08:40:44.843
     dvi: {Build Driver List} 08:40:44.881
     dvi:      Searching for hardware ID(s):
     dvi:           display\del4231
     dvi:      Created Driver Node:
     dvi:           HardwareID   - DISPLAY\DEL4231
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\monitor.inf_amd64_d44d7194f0904183\monitor.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - Monitor
     dvi: {Build Driver List - exit(0x00000000)} 08:40:45.425
     dvi: {Core Device Install} 08:40:45.425
     dvi:      Installed device 'DISPLAY\DEL4231\5&3a1b7c22&0&UID4355'.
     dvi: {Core Device Install - exit(0x00000000)} 08:40:45.632
<<<  Section end 2025/03/03 08:40:45.632
<<<  [Exit status: SUCCESS]


[Boot Session: 2025/03/10 07:41:12.500]

>>>  [Device Install (Hardware initiated) - USB\VID_0984&PID_1407\112250904017638]
>>>  Section start 2025/03/10 09:41:26.601
     dvi: {Build Driver List} 09:41:26.689
     dvi:      Searching for hardware ID(s):
     dvi:           usb\vid_0984&pid_1407
     dvi:      Created Driver Node:
     dvi:           HardwareID   - USB\VID_0984&PID_1407
     dvi:           InfName      - C:\WINDOWS\System32\DriverStore\FileRepository\usbstor.inf_amd64_ec50e90a99de34fd\usbstor.inf
     dvi:           DrvVersion   - 10.0.26100.1
     dvi:           Class        - USB
     dvi: {Build Driver List - exit(0x00000000)} 09:41:26.793
     dvi: {Core Device Install} 09:41:26.793
     dvi:      Installed device 'USB\VID_0984&PID_1407\112250904017638'.
     dvi: {Core Device Install - exit(0x00000000)} 09:41:27.606
<<<  Section end 2025/03/10 09:41:27.606
<<<  [Exit status: SUCCESS]


>>>  [Device Install (Hardware initiated) - USBSTOR\Disk&Ven_Apricorn&Prod_Secure_Key_3.0&Rev_0506\112250904017638&0]
>>>  Section start 2025/03/10 09:41:27.801
     dvi: {Build Driver List} 09:41:27.883
     dvi:      Searching for hardware ID(s):
     dvi:           usbstor\disk&ven_apricorn&prod_secure_key_3.0&rev_0506
     dvi:      Created Driver Node:

… (the rest is in the original file)
```
