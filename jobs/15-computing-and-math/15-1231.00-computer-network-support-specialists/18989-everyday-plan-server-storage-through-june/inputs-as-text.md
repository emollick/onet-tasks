# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-STD-07\_Server\_Storage.docx

[Open the file](inputs/IT-STD-07_Server_Storage.docx) · Word document, 38 KB

Holston Label & Carton Co., Information Technology  
IT-STD-07, revision 3, effective September 2, 2025. Owner: Gary Montgomery

#### 1. Levels

| Level    | Free space on the volume |
|----------|--------------------------|
| OK       | 20% or more              |
| Warning  | 10% up to 20%            |
| Critical | Under 10%                |

All sizes in our exports are binary: 1 GB = 1,024 MB.

#### 2. Growth

Growth is the average daily change in used space over the last 90 days, weekends and holidays included. A fitted line or first-to-last are both fine. Leave out one-time events such as a migration, a restore or a disk being extended. If something temporary has pushed the rate up and it is being fixed in this round, use the rate from before it started.

#### 3. Volumes that fill and clear

Judge these on their peaks, both for the level today and for growth from peak to peak. Today’s reading may be at the bottom of the cycle.

- SQL backup volume: weekly cycle, clears Sunday morning.

- WSUS content: quarterly cycle. The clean-up is run in January, April, July and October and takes it back to about where the last one did.

- RIP spool: clears through the week.

#### 4. Pre-sized volumes

SQL log and tempdb volumes are filled on purpose with files of a fixed size. Show them in the review as “Pre-sized”. They need nothing unless the used figure starts to move.

#### 5. What to do, in this order

Clean up first, then archive, then extend. A volume needs action if it is below 20% free now, or will be before the planning date. The IT manager sets the planning date for each review.

#### 6. Clean-up IT may do without asking

- IIS log files older than 90 days.

- Application trace and debug logs, once the vendor case they were for is closed. Set logging back to normal first.

- The quarterly WSUS clean-up.

Anything else belongs to the department that owns the share. Do not delete it.

#### 7. Archiving job folders

- Job folders are moved one year folder at a time, whole. A year folder can go when its newest file is more than 24 months old on the date of the folder export.

- They go to \\HLC-ARC01\JobArchive, keeping the same path they had under E:\Jobs. Example: E:\Jobs\1000_Sample Co\2020 goes to \\HLC-ARC01\JobArchive\1000_Sample Co\2020.

- Prepress can ask for a customer to stay on E:.

- The source is removed once the copy has been compared and is clean.

- ARC01 must itself stay at 20% free or better.

#### 8. Extending a volume

- Projected used = used now, less clean-up and moves in this round, plus growth per day times the days from the last reading to the planning date.

- New size must leave at least 20% free at the planning date: projected used ÷ 0.80.

- Round the added space up to the next 50 GB for data volumes and the next 10 GB for C: drives.

- Extend the VM disk first, then the partition in Windows. Delete any snapshot on the VM before you start, because the disk cannot be extended while one exists.

- Our VM disks are all thick, so the whole extension comes off the datastore straight away.

#### 9. Datastores

Each production datastore must keep at least 15% of its capacity free after the round is done. DS-ISO is not counted.

## RVTools\_export\_2026-01-12.xlsx

[Open the file](inputs/RVTools_export_2026-01-12.xlsx) · Excel workbook, 10 KB

**Sheet: vInfo**

| VM | Powerstate | Template | Guest state | CPUs | Memory | Disks | Provisioned MiB | In Use MiB | Path | Host | OS according to the configuration file |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HLC-APP01 | poweredOn | FALSE | running | 2 | 8192 | 2 | 315604 | 315604 | \[DS-SILVER01\] HLC-APP01/HLC-APP01.vmx | hlc-esx01.hlc.local | Microsoft Windows Server 2019 (64-bit) |
| HLC-DC01 | poweredOn | FALSE | running | 2 | 8192 | 1 | 90324 | 90324 | \[DS-GOLD01\] HLC-DC01/HLC-DC01.vmx | hlc-esx02.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-DC02 | poweredOn | FALSE | running | 2 | 8192 | 1 | 90324 | 90324 | \[DS-GOLD01\] HLC-DC02/HLC-DC02.vmx | hlc-esx03.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-ERP01 | poweredOn | FALSE | running | 4 | 24576 | 2 | 454868 | 454868 | \[DS-GOLD01\] HLC-ERP01/HLC-ERP01.vmx | hlc-esx01.hlc.local | Microsoft Windows Server 2019 (64-bit) |
| HLC-FS01 | poweredOn | FALSE | running | 4 | 16384 | 3 | 10604756 | 10604756 | \[DS-SILVER01\] HLC-FS01/HLC-FS01.vmx | hlc-esx02.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-FS02 | poweredOn | FALSE | running | 2 | 12288 | 2 | 1687764 | 1687764 | \[DS-SILVER01\] HLC-FS02/HLC-FS02.vmx | hlc-esx03.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-MON01 | poweredOn | FALSE | running | 2 | 8192 | 2 | 325844 | 325844 | \[DS-SILVER01\] HLC-MON01/HLC-MON01.vmx | hlc-esx01.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-PRT01 | poweredOn | FALSE | running | 2 | 8192 | 1 | 90324 | 90324 | \[DS-SILVER01\] HLC-PRT01/HLC-PRT01.vmx | hlc-esx02.hlc.local | Microsoft Windows Server 2019 (64-bit) |
| HLC-RDS01 | poweredOn | FALSE | running | 8 | 49152 | 1 | 261576 | 261576 | \[DS-GOLD01\] HLC-RDS01/HLC-RDS01.vmx | hlc-esx03.hlc.local | Microsoft Windows Server 2019 (64-bit) |
| HLC-SQL01 | poweredOn | FALSE | running | 8 | 65536 | 5 | 2158804 | 2158804 | \[DS-GOLD01\] HLC-SQL01/HLC-SQL01.vmx | hlc-esx01.hlc.local | Microsoft Windows Server 2019 (64-bit) |
| HLC-WEB01 | poweredOn | FALSE | running | 4 | 16384 | 2 | 252116 | 252116 | \[DS-GOLD01\] HLC-WEB01/HLC-WEB01.vmx | hlc-esx02.hlc.local | Microsoft Windows Server 2022 (64-bit) |
| HLC-WSUS01 | poweredOn | FALSE | running | 2 | 12288 | 2 | 618708 | 618708 | \[DS-SILVER01\] HLC-WSUS01/HLC-WSUS01.vmx | hlc-esx03.hlc.local | Microsoft Windows Server 2019 (64-bit) |

**Sheet: vDisk**

| VM | Powerstate | Template | Disk | Capacity MiB | Raw | Disk Mode | Thin | Eagerly Scrub | Controller | SCSI Unit # | Path |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HLC-APP01 | poweredOn | FALSE | Hard disk 1 | 102400 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-APP01/HLC-APP01.vmdk |
| HLC-APP01 | poweredOn | FALSE | Hard disk 2 | 204800 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-SILVER01\] HLC-APP01/HLC-APP01\_1.vmdk |
| HLC-DC01 | poweredOn | FALSE | Hard disk 1 | 81920 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-DC01/HLC-DC01.vmdk |
| HLC-DC02 | poweredOn | FALSE | Hard disk 1 | 81920 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-DC02/HLC-DC02.vmdk |
| HLC-ERP01 | poweredOn | FALSE | Hard disk 1 | 122880 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-ERP01/HLC-ERP01.vmdk |
| HLC-ERP01 | poweredOn | FALSE | Hard disk 2 | 307200 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-GOLD01\] HLC-ERP01/HLC-ERP01\_1.vmdk |
| HLC-FS01 | poweredOn | FALSE | Hard disk 1 | 102400 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-FS01/HLC-FS01.vmdk |
| HLC-FS01 | poweredOn | FALSE | Hard disk 2 | 2097152 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-SILVER01\] HLC-FS01/HLC-FS01\_1.vmdk |
| HLC-FS01 | poweredOn | FALSE | Hard disk 3 | 8388608 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 2 | \[DS-SILVER01\] HLC-FS01/HLC-FS01\_2.vmdk |
| HLC-FS02 | poweredOn | FALSE | Hard disk 1 | 102400 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-FS02/HLC-FS02.vmdk |
| HLC-FS02 | poweredOn | FALSE | Hard disk 2 | 1572864 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-SILVER01\] HLC-FS02/HLC-FS02\_1.vmdk |
| HLC-MON01 | poweredOn | FALSE | Hard disk 1 | 61440 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-MON01/HLC-MON01.vmdk |
| HLC-MON01 | poweredOn | FALSE | Hard disk 2 | 256000 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-SILVER01\] HLC-MON01/HLC-MON01\_1.vmdk |
| HLC-PRT01 | poweredOn | FALSE | Hard disk 1 | 81920 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-PRT01/HLC-PRT01.vmdk |
| HLC-RDS01 | poweredOn | FALSE | Hard disk 1 | 204800 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-RDS01/HLC-RDS01.vmdk |
| HLC-SQL01 | poweredOn | FALSE | Hard disk 1 | 122880 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-SQL01/HLC-SQL01.vmdk |
| HLC-SQL01 | poweredOn | FALSE | Hard disk 2 | 614400 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-GOLD01\] HLC-SQL01/HLC-SQL01\_1.vmdk |
| HLC-SQL01 | poweredOn | FALSE | Hard disk 3 | 204800 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 2 | \[DS-GOLD01\] HLC-SQL01/HLC-SQL01\_2.vmdk |
| HLC-SQL01 | poweredOn | FALSE | Hard disk 4 | 102400 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 3 | \[DS-GOLD01\] HLC-SQL01/HLC-SQL01\_3.vmdk |
| HLC-SQL01 | poweredOn | FALSE | Hard disk 5 | 1048576 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 4 | \[DS-SILVER01\] HLC-SQL01/HLC-SQL01\_4.vmdk |
| HLC-WEB01 | poweredOn | FALSE | Hard disk 1 | 81920 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-GOLD01\] HLC-WEB01/HLC-WEB01.vmdk |
| HLC-WEB01 | poweredOn | FALSE | Hard disk 2 | 153600 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-GOLD01\] HLC-WEB01/HLC-WEB01\_1.vmdk |
| HLC-WSUS01 | poweredOn | FALSE | Hard disk 1 | 81920 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 0 | \[DS-SILVER01\] HLC-WSUS01/HLC-WSUS01.vmdk |
| HLC-WSUS01 | poweredOn | FALSE | Hard disk 2 | 524288 | FALSE | persistent | FALSE | FALSE | SCSI controller 0 | 1 | \[DS-SILVER01\] HLC-WSUS01/HLC-WSUS01\_1.vmdk |

**Sheet: vDatastore**

| Name | Config status | Accessible | Type | # VMs | Capacity MiB | Provisioned MiB | In Use MiB | Free MiB | Free % | # Hosts | Major Version | Annotation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-GOLD01 | green | TRUE | VMFS | 6 | 3145472 | 2261382 | 2261382 | 884090 | 28 | 3 | 6 | SAN LUN, thick provisioned |
| DS-SILVER01 | green | TRUE | VMFS | 6 | 18874112 | 14693522 | 14693522 | 4180590 | 22 | 3 | 6 | SAN LUN, thick provisioned |
| DS-ISO | green | TRUE | NFS | 0 | 511744 | 188210 | 188210 | 323534 | 63 | 3 |   | ISOs only |

**Sheet: vSnapshot**

| VM | Powerstate | Name | Description | Date / time | Filename | Size MiB (total) | Quiesced | State |
|---|---|---|---|---|---|---|---|---|
| HLC-RDS01 | poweredOn | pre-patch 0108 | before patch re-run, PW | 2026-01-08 19:42 | \[DS-GOLD01\] HLC-RDS01/HLC-RDS01-000001.vmdk | 7412 | TRUE | poweredOn |

## jobs\_folder\_sizes\_2026-01-11.csv

[Open the file](inputs/jobs_folder_sizes_2026-01-11.csv) · CSV table, 25 KB

| Folder | SizeGB | Files | NewestFile |
|---|---|---|---|
| E:\\Jobs\\1007\_Clinch Valley Honey\\2021 | 4.75 | 249 | 2021-09-14 13:29 |
| E:\\Jobs\\1007\_Clinch Valley Honey\\2022 | 9.13 | 512 | 2024-04-09 15:50 |
| E:\\Jobs\\1007\_Clinch Valley Honey\\2023 | 11.80 | 623 | 2023-10-26 12:26 |
| E:\\Jobs\\1007\_Clinch Valley Honey\\2024 | 27.83 | 989 | 2025-05-21 09:29 |
| E:\\Jobs\\1007\_Clinch Valley Honey\\2025 | 52.67 | 2496 | 2025-11-24 17:45 |
| E:\\Jobs\\1007\_Clinch Valley Honey\\2026 | 1.28 | 34 | 2026-01-06 12:06 |
| E:\\Jobs\\1009\_Walland Wool\\2021 | 17.54 | 995 | 2021-11-30 13:19 |
| E:\\Jobs\\1009\_Walland Wool\\2022 | 37.28 | 1145 | 2022-10-03 12:49 |
| E:\\Jobs\\1009\_Walland Wool\\2023 | 25.52 | 1151 | 2023-10-04 11:56 |
| E:\\Jobs\\1009\_Walland Wool\\2024 | 118.40 | 3273 | 2024-09-14 16:45 |
| E:\\Jobs\\1009\_Walland Wool\\2025 | 64.11 | 3538 | 2026-01-06 09:10 |
| E:\\Jobs\\1010\_Watts Bar Bait\\2021 | 5.63 | 219 | 2021-09-22 17:54 |
| E:\\Jobs\\1010\_Watts Bar Bait\\2022 | 3.87 | 95 | 2022-10-07 17:30 |
| E:\\Jobs\\1010\_Watts Bar Bait\\2023 | 13.23 | 663 | 2023-09-26 11:25 |
| E:\\Jobs\\1012\_Friendsville Fudge\\2021 | 3.00 | 92 | 2022-01-18 14:57 |
| E:\\Jobs\\1012\_Friendsville Fudge\\2022 | 7.88 | 457 | 2023-11-09 10:42 |
| E:\\Jobs\\1012\_Friendsville Fudge\\2023 | 16.26 | 573 | 2023-12-27 13:48 |
| E:\\Jobs\\1012\_Friendsville Fudge\\2024 | 36.14 | 1607 | 2024-10-23 09:38 |
| E:\\Jobs\\1012\_Friendsville Fudge\\2025 | 77.80 | 2599 | 2025-11-26 11:47 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2021 | 5.14 | 178 | 2021-12-03 12:23 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2022 | 6.91 | 215 | 2022-10-22 07:04 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2023 | 12.65 | 510 | 2023-10-21 10:40 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2024 | 51.82 | 2307 | 2024-09-11 16:41 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2025 | 14.49 | 683 | 2026-01-06 10:42 |
| E:\\Jobs\\1019\_Gap Creek Apothecary\\2026 | 0.89 | 50 | 2026-01-09 12:49 |
| E:\\Jobs\\1030\_Sunbright Cleaners\\2022 | 2.99 | 97 | 2022-08-26 08:57 |
| E:\\Jobs\\1030\_Sunbright Cleaners\\2023 | 10.06 | 351 | 2024-05-07 13:52 |
| E:\\Jobs\\1030\_Sunbright Cleaners\\2024 | 17.48 | 820 | 2025-10-01 16:08 |
| E:\\Jobs\\1032\_Halls Crossroads BBQ\\2021 | 8.57 | 476 | 2021-10-27 16:48 |
| E:\\Jobs\\1032\_Halls Crossroads BBQ\\2022 | 7.95 | 198 | 2022-12-01 14:37 |
| E:\\Jobs\\1032\_Halls Crossroads BBQ\\2023 | 26.33 | 870 | 2025-08-28 11:58 |
| E:\\Jobs\\1032\_Halls Crossroads BBQ\\2024 | 59.73 | 2829 | 2025-05-22 14:09 |
| E:\\Jobs\\1032\_Halls Crossroads BBQ\\2025 | 35.33 | 1017 | 2025-10-24 09:46 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2021 | 1.44 | 76 | 2021-08-27 14:51 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2022 | 3.27 | 98 | 2023-12-06 15:30 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2023 | 4.08 | 169 | 2023-11-04 16:10 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2024 | 12.28 | 454 | 2024-11-28 13:23 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2025 | 6.31 | 352 | 2025-09-13 14:27 |
| E:\\Jobs\\1035\_Rutledge Tomato\\2026 | 0.91 | 29 | 2026-01-10 08:31 |
| E:\\Jobs\\1043\_Copper Ridge Distilling\\2021 | 17.24 | 791 | 2022-02-01 13:26 |
| E:\\Jobs\\1043\_Copper Ridge Distilling\\2022 | 7.05 | 217 | 2022-11-25 16:42 |
| E:\\Jobs\\1043\_Copper Ridge Distilling\\2023 | 10.04 | 537 | 2023-12-02 17:10 |
| E:\\Jobs\\1043\_Copper Ridge Distilling\\2024 | 37.93 | 996 | 2025-09-10 08:02 |
| E:\\Jobs\\1043\_Copper Ridge Distilling\\2025 | 94.82 | 2276 | 2025-10-17 11:44 |
| E:\\Jobs\\1046\_Dandridge Water\\2022 | 4.31 | 189 | 2022-08-27 13:15 |
| E:\\Jobs\\1046\_Dandridge Water\\2023 | 12.49 | 325 | 2025-05-07 17:36 |
| E:\\Jobs\\1046\_Dandridge Water\\2024 | 17.35 | 994 | 2025-03-05 08:00 |
| E:\\Jobs\\1046\_Dandridge Water\\2025 | 17.04 | 629 | 2025-12-27 11:24 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2021 | 4.49 | 132 | 2021-09-13 13:20 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2022 | 2.59 | 96 | 2022-09-15 16:19 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2023 | 3.50 | 210 | 2023-10-09 08:39 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2024 | 32.95 | 1535 | 2024-10-05 13:30 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2025 | 15.02 | 656 | 2025-12-20 14:52 |
| E:\\Jobs\\1047\_Bearden Skin Care\\2026 | 0.72 | 23 | 2026-01-07 09:57 |
| E:\\Jobs\\1073\_Philadelphia Pepper\\2021 | 15.90 | 754 | 2025-01-20 15:48 |
| E:\\Jobs\\1073\_Philadelphia Pepper\\2022 | 8.12 | 247 | 2022-12-13 10:25 |
| E:\\Jobs\\1073\_Philadelphia Pepper\\2023 | 12.71 | 493 | 2023-08-31 10:41 |
| E:\\Jobs\\1073\_Philadelphia Pepper\\2024 | 25.44 | 1239 | 2024-10-12 16:15 |
| E:\\Jobs\\1073\_Philadelphia Pepper\\2025 | 35.99 | 1109 | 2025-05-08 10:01 |

… (291 more rows in the original file)

## server\_changes\_Q4.csv

[Open the file](inputs/server_changes_Q4.csv) · CSV table, 2 KB

| ChangeNo | Date | Server | DoneBy | Description |
|---|---|---|---|---|
| CHG-2211 | 2025-10-02 | HLC-PRT01 | Patrick Welch | Added queue for new Zebra ZT411 in shipping. |
| CHG-2215 | 2025-10-11 | HLC-WSUS01 | Alexis Esposito | Quarterly WSUS clean-up. Declined superseded updates, ran content purge on D:. |
| CHG-2217 | 2025-10-16 | All Windows | Patrick Welch | October patches. |
| CHG-2221 | 2025-10-29 | HLC-APP01 | Alexis Esposito | Time clock client updated to 8.4. No disk change. |
| CHG-2223 | 2025-11-13 | All Windows | Patrick Welch | November patches. |
| CHG-2227 | 2025-11-15 | HLC-FS02 | Patrick Welch | Extended D: (Users) by 256 GB, 1,280 to 1,536. |
| CHG-2229 | 2025-11-18 | HLC-FS01 | Patrick Welch | Started copy of Tri-Cities Tag &amp; Label job files to E:\\Jobs\\\_TriCities. Runs overnight 11/18 to 11/20. Original file dates kept. |
| CHG-2233 | 2025-11-21 | HLC-FS01 | Patrick Welch | Tri-Cities copy finished and checked. 638 GB total. One-time, their old server is off. |
| CHG-2235 | 2025-11-29 | HLC-MON01 | Alexis Esposito | Collector service stopped after power blip. No free space readings 11/29 and 11/30. Restarted 11/30 in the afternoon. |
| CHG-2239 | 2025-12-03 | HLC-ARC01 | Patrick Welch | Copied FS00 D: (310 GB) to volume1\\OldDept ahead of retiring FS00. |
| CHG-2241 | 2025-12-05 | HLC-FS00 | Patrick Welch | Retired. Powered off after the morning readings, VM and disks deleted. |
| CHG-2245 | 2025-12-09 | HLC-ERP01 | Alexis Esposito | PressTrack upgraded to 11.2 with vendor on the line. Vendor had us set trace logging to Verbose for case 48127 (label queue hangs). Writes to D:\\PressTrack\\Logs\\Trace. |
| CHG-2247 | 2025-12-11 | All Windows | Patrick Welch | December patches. |
| CHG-2251 | 2025-12-19 | HLC-ERP01 | Alexis Esposito | Vendor closed case 48127. Label queue fix confirmed by Christine West. |
| CHG-2253 | 2025-12-22 | HLC-RIP01 | Alexis Esposito | Replaced failed fan. No disk change. |
| CHG-2257 | 2026-01-08 | Several | Patrick Welch | Re-ran the December patch on the few servers where it had failed. Snapshot taken on RDS01 first because of the profile issue last time. |

## server\_inventory.xlsx

[Open the file](inputs/server_inventory.xlsx) · Excel workbook, 8 KB

**Sheet: Servers**

| Server | Role | Type | OS | vCPU / cores | RAM GB | Status |
|---|---|---|---|---|---|---|
| HLC-DC01 | Domain controller, DNS, DHCP | VM | Windows Server 2022 | 2 | 8 | In service |
| HLC-DC02 | Domain controller, DNS | VM | Windows Server 2022 | 2 | 8 | In service |
| HLC-FS00 | Old file server | VM | Windows Server 2012 R2 | 2 | 8 | Retired 12/5/25 |
| HLC-FS01 | File server: department shares and job files | VM | Windows Server 2022 | 4 | 16 | In service |
| HLC-FS02 | File server: home folders | VM | Windows Server 2022 | 2 | 12 | In service |
| HLC-SQL01 | SQL Server 2019 | VM | Windows Server 2019 | 8 | 64 | In service |
| HLC-ERP01 | PressTrack MIS application | VM | Windows Server 2019 | 4 | 24 | In service |
| HLC-RDS01 | Remote desktop host | VM | Windows Server 2019 | 8 | 48 | In service |
| HLC-WEB01 | Customer proof portal (IIS) | VM | Windows Server 2022 | 4 | 16 | In service |
| HLC-WSUS01 | Windows updates | VM | Windows Server 2019 | 2 | 12 | In service |
| HLC-PRT01 | Print server | VM | Windows Server 2019 | 2 | 8 | In service |
| HLC-APP01 | Time clock, door badges | VM | Windows Server 2019 | 2 | 8 | In service |
| HLC-MON01 | Monitoring | VM | Windows Server 2022 | 2 | 8 | In service |
| HLC-RIP01 | Prepress RIP | Physical | Windows Server 2019 | 16 | 64 | In service |
| HLC-BKP01 | Backup server | Physical | Windows Server 2022 | 12 | 64 | In service |
| HLC-ARC01 | Archive NAS | Physical | NAS firmware | 4 | 16 | In service |

**Sheet: Volumes**

| Server | Drive | Label | Size GB | VM disk | Datastore | Owner | Notes |
|---|---|---|---|---|---|---|---|
| HLC-DC01 | C: | System | 80 | Hard disk 1 | DS-GOLD01 | IT (Patrick Welch) |   |
| HLC-DC02 | C: | System | 80 | Hard disk 1 | DS-GOLD01 | IT (Patrick Welch) |   |
| HLC-FS00 | C: | System | 60 |   |   | IT (Patrick Welch) | Retired 12/5/25 |
| HLC-FS00 | D: | OldDept | 500 |   |   | IT (Patrick Welch) | Retired 12/5/25. Contents copied to ARC01 first |
| HLC-FS01 | C: | System | 100 | Hard disk 1 | DS-SILVER01 | IT (Patrick Welch) |   |
| HLC-FS01 | D: | Dept | 2048 | Hard disk 2 | DS-SILVER01 | All depts (Leticia Weber) | Department shares |
| HLC-FS01 | E: | Jobs | 8192 | Hard disk 3 | DS-SILVER01 | Prepress (Cheryl Perez) | Job art, proofs, plates-ready files |
| HLC-FS02 | C: | System | 100 | Hard disk 1 | DS-SILVER01 | IT (Patrick Welch) |   |
| HLC-FS02 | D: | Users | 1536 | Hard disk 2 | DS-SILVER01 | All staff (Silvia Wallace) | Home folders, redirected desktops |
| HLC-SQL01 | C: | System | 120 | Hard disk 1 | DS-GOLD01 | IT (Patrick Welch) |   |
| HLC-SQL01 | D: | SQLData | 600 | Hard disk 2 | DS-GOLD01 | Accounting / MIS (Christine West) | Data files autogrow in 1 GB steps |
| HLC-SQL01 | L: | SQLLogs | 200 | Hard disk 3 | DS-GOLD01 | IT (Patrick Welch) | Pre-sized log files |
| HLC-SQL01 | T: | TempDB | 100 | Hard disk 4 | DS-GOLD01 | IT (Patrick Welch) | Pre-sized tempdb, 8 files |
| HLC-SQL01 | B: | SQLBackup | 1024 | Hard disk 5 | DS-SILVER01 | IT (Patrick Welch) | Nightly fulls. Old sets clear Sunday 3 AM |
| HLC-ERP01 | C: | System | 120 | Hard disk 1 | DS-GOLD01 | IT (Patrick Welch) |   |
| HLC-ERP01 | D: | PressTrack | 300 | Hard disk 2 | DS-GOLD01 | Accounting / MIS (Christine West) | PressTrack MIS app server |
| HLC-RDS01 | C: | System | 200 | Hard disk 1 | DS-GOLD01 | Customer Service (Leticia Weber) | Remote desktop host, local profiles |
| HLC-WEB01 | C: | System | 80 | Hard disk 1 | DS-GOLD01 | Customer Service (Leticia Weber) | Customer proof portal |
| HLC-WEB01 | D: | Portal | 150 | Hard disk 2 | DS-GOLD01 | Customer Service (Leticia Weber) |   |
| HLC-WSUS01 | C: | System | 80 | Hard disk 1 | DS-SILVER01 | IT (Patrick Welch) |   |
| HLC-WSUS01 | D: | WSUS | 512 | Hard disk 2 | DS-SILVER01 | IT (Patrick Welch) | Update content. Quarterly clean-up |
| HLC-PRT01 | C: | System | 80 | Hard disk 1 | DS-SILVER01 | Production (Melissa Guzman) | Office and shop-floor print queues |
| HLC-APP01 | C: | System | 100 | Hard disk 1 | DS-SILVER01 | HR (Silvia Wallace) |   |
| HLC-APP01 | D: | Apps | 200 | Hard disk 2 | DS-SILVER01 | HR (Silvia Wallace) | Time clock, door badges |
| HLC-MON01 | C: | System | 60 | Hard disk 1 | DS-SILVER01 | IT (Patrick Welch) |   |
| HLC-MON01 | D: | MonData | 250 | Hard disk 2 | DS-SILVER01 | IT (Patrick Welch) | Monitoring history, collector scripts |
| HLC-RIP01 | C: | System | 240 |   | Local | Production (Melissa Guzman) | Physical, 2x 240 GB mirror |
| HLC-RIP01 | D: | RIPSpool | 1788 |   | Local | Production (Melissa Guzman) | Physical, local SSD. Spool clears as plates go out |
| HLC-BKP01 | C: | System | 240 |   | Local | IT (Patrick Welch) | Physical |
| HLC-BKP01 | E: | Repo01 | 16384 |   | Local | IT (Patrick Welch) | Physical, local disk. Backup repository |
| HLC-ARC01 | volume1 | Archive | 22344 |   | Local | IT (Patrick Welch) | NAS, RAID 6. JobArchive share |

## top\_folders\_2026-01-11.csv

[Open the file](inputs/top_folders_2026-01-11.csv) · CSV table, 2 KB

| Server | Drive | Folder | SizeGB | Files | OlderThan90DaysGB | NewestFile |
|---|---|---|---|---|---|---|
| HLC-ERP01 | D: | D:\\PressTrack\\Data | 88.42 | 41877 | 71.90 | 2026-01-11 |
| HLC-ERP01 | D: | D:\\PressTrack\\Logs\\Trace | 79.18 | 1586 | 0.00 | 2026-01-11 |
| HLC-ERP01 | D: | D:\\PressTrack\\Attachments | 54.35 | 96210 | 48.02 | 2026-01-10 |
| HLC-ERP01 | D: | D:\\PressTrack\\Logs\\App | 3.61 | 402 | 0.00 | 2026-01-11 |
| HLC-ERP01 | D: | D:\\PressTrack\\bin | 4.90 | 3318 | 2.20 | 2025-12-09 |
| HLC-ERP01 | D: | D:\\PressTrack\\Install\_11.2 | 12.44 | 1204 | 0.00 | 2025-12-09 |
| HLC-ERP01 | D: | D:\\Reports | 5.17 | 8841 | 3.96 | 2026-01-09 |
| HLC-FS01 | D: | D:\\Dept\\Accounting | 220.56 | 89891 | 201.29 | 2026-01-10 |
| HLC-FS01 | D: | D:\\Dept\\CustomerService | 173.25 | 50090 | 145.77 | 2026-01-10 |
| HLC-FS01 | D: | D:\\Dept\\Estimating | 188.97 | 94489 | 170.38 | 2026-01-09 |
| HLC-FS01 | D: | D:\\Dept\\HR | 62.90 | 22139 | 55.87 | 2026-01-09 |
| HLC-FS01 | D: | D:\\Dept\\Maintenance | 94.36 | 35898 | 85.47 | 2026-01-08 |
| HLC-FS01 | D: | D:\\Dept\\Marketing | 267.62 | 150035 | 244.54 | 2026-01-09 |
| HLC-FS01 | D: | D:\\Dept\\Production | 251.82 | 102282 | 229.68 | 2026-01-10 |
| HLC-FS01 | D: | D:\\Dept\\Quality | 204.52 | 59996 | 169.85 | 2026-01-10 |
| HLC-FS01 | D: | D:\\Dept\\Sales | 109.96 | 51421 | 88.98 | 2026-01-09 |
| HLC-FS01 | E: | (see jobs\_folder\_sizes\_2026-01-11.csv) |   |   |   |   |
| HLC-RDS01 | C: | C:\\Users | 98.66 | 412906 | 61.30 | 2026-01-11 |
| HLC-RDS01 | C: | C:\\Windows | 27.31 | 201553 | 22.80 | 2026-01-11 |
| HLC-RDS01 | C: | C:\\Program Files | 11.84 | 38114 | 10.10 | 2026-01-08 |
| HLC-RDS01 | C: | C:\\Program Files (x86) | 8.90 | 29871 | 8.20 | 2026-01-08 |
| HLC-RDS01 | C: | C:\\ProgramData | 2.95 | 9902 | 1.10 | 2026-01-11 |
| HLC-SQL01 | L: | L:\\SQLLogs | 155.40 | 11 | 0.00 | 2026-01-11 |
| HLC-SQL01 | T: | T:\\TempDB | 88.10 | 9 | 0.00 | 2026-01-11 |
| HLC-WEB01 | C: | C:\\inetpub\\logs\\LogFiles\\W3SVC2 | 26.74 | 1391 | 22.63 | 2026-01-11 |
| HLC-WEB01 | C: | C:\\Windows | 25.12 | 188204 | 21.40 | 2026-01-11 |
| HLC-WEB01 | C: | C:\\Program Files | 4.71 | 17220 | 4.50 | 2026-01-08 |
| HLC-WEB01 | C: | C:\\ProgramData | 4.03 | 7754 | 1.90 | 2026-01-11 |
| HLC-WEB01 | C: | C:\\Program Files (x86) | 2.20 | 9420 | 2.10 | 2025-12-11 |
| HLC-WEB01 | C: | C:\\inetpub\\temp | 0.64 | 318 | 0.10 | 2026-01-11 |

## volume\_free\_space\_2025-10-01\_to\_2026-01-11.csv

[Open the file](inputs/volume_free_space_2025-10-01_to_2026-01-11.csv) · CSV table, 190 KB

| Collected | Server | Drive | Label | SizeGB | FreeGB |
|---|---|---|---|---|---|
| 2025-10-01 06:00 | HLC-DC01 | C: | System | 79.38 | 49.37 |
| 2025-10-01 06:00 | HLC-DC02 | C: | System | 79.38 | 50.77 |
| 2025-10-01 06:00 | HLC-FS00 | C: | System | 59.38 | 21.41 |
| 2025-10-01 06:00 | HLC-FS00 | D: | OldDept | 499.98 | 190.39 |
| 2025-10-01 06:00 | HLC-FS01 | C: | System | 99.38 | 54.15 |
| 2025-10-01 06:00 | HLC-FS01 | D: | Dept | 2047.98 | 661.48 |
| 2025-10-01 06:00 | HLC-FS01 | E: | Jobs | 8191.98 | 2071.72 |
| 2025-10-01 06:00 | HLC-FS02 | C: | System | 99.38 | 56.51 |
| 2025-10-01 06:00 | HLC-FS02 | D: | Users | 1279.98 | 229.47 |
| 2025-10-01 06:00 | HLC-SQL01 | C: | System | 119.38 | 62.97 |
| 2025-10-01 06:00 | HLC-SQL01 | D: | SQLData | 599.98 | 195.38 |
| 2025-10-01 06:00 | HLC-SQL01 | L: | SQLLogs | 199.98 | 44.58 |
| 2025-10-01 06:00 | HLC-SQL01 | T: | TempDB | 99.98 | 11.88 |
| 2025-10-01 06:00 | HLC-SQL01 | B: | SQLBackup | 1023.98 | 501.41 |
| 2025-10-01 06:00 | HLC-ERP01 | C: | System | 119.38 | 61.00 |
| 2025-10-01 06:00 | HLC-ERP01 | D: | PressTrack | 299.98 | 151.53 |
| 2025-10-01 06:00 | HLC-RDS01 | C: | System | 199.38 | 71.49 |
| 2025-10-01 06:00 | HLC-WEB01 | C: | System | 79.38 | 21.50 |
| 2025-10-01 06:00 | HLC-WEB01 | D: | Portal | 149.98 | 89.81 |
| 2025-10-01 06:00 | HLC-WSUS01 | C: | System | 79.38 | 41.86 |
| 2025-10-01 06:00 | HLC-WSUS01 | D: | WSUS | 511.98 | 127.57 |
| 2025-10-01 06:00 | HLC-PRT01 | C: | System | 79.38 | 46.45 |
| 2025-10-01 06:00 | HLC-APP01 | C: | System | 99.38 | 53.21 |
| 2025-10-01 06:00 | HLC-APP01 | D: | Apps | 199.98 | 141.34 |
| 2025-10-01 06:00 | HLC-MON01 | C: | System | 59.38 | 30.10 |
| 2025-10-01 06:00 | HLC-MON01 | D: | MonData | 249.98 | 118.97 |
| 2025-10-01 06:00 | HLC-RIP01 | C: | System | 239.38 | 158.20 |
| 2025-10-01 06:00 | HLC-RIP01 | D: | RIPSpool | 1788.40 | 1211.74 |
| 2025-10-01 06:00 | HLC-BKP01 | C: | System | 239.38 | 171.26 |
| 2025-10-01 06:00 | HLC-BKP01 | E: | Repo01 | 16383.90 | 4862.86 |
| 2025-10-01 06:00 | HLC-ARC01 | volume1 | Archive | 22344.50 | 8472.85 |
| 2025-10-02 06:00 | HLC-DC01 | C: | System | 79.38 | 49.42 |
| 2025-10-02 06:00 | HLC-DC02 | C: | System | 79.38 | 50.76 |
| 2025-10-02 06:00 | HLC-FS00 | C: | System | 59.38 | 21.31 |
| 2025-10-02 06:00 | HLC-FS00 | D: | OldDept | 499.98 | 190.39 |
| 2025-10-02 06:00 | HLC-FS01 | C: | System | 99.38 | 54.16 |
| 2025-10-02 06:00 | HLC-FS01 | D: | Dept | 2047.98 | 658.38 |
| 2025-10-02 06:00 | HLC-FS01 | E: | Jobs | 8191.98 | 2065.53 |
| 2025-10-02 06:00 | HLC-FS02 | C: | System | 99.38 | 56.59 |
| 2025-10-02 06:00 | HLC-FS02 | D: | Users | 1279.98 | 228.12 |
| 2025-10-02 06:00 | HLC-SQL01 | C: | System | 119.38 | 62.89 |
| 2025-10-02 06:00 | HLC-SQL01 | D: | SQLData | 599.98 | 195.38 |
| 2025-10-02 06:00 | HLC-SQL01 | L: | SQLLogs | 199.98 | 44.59 |
| 2025-10-02 06:00 | HLC-SQL01 | T: | TempDB | 99.98 | 11.88 |
| 2025-10-02 06:00 | HLC-SQL01 | B: | SQLBackup | 1023.98 | 447.20 |
| 2025-10-02 06:00 | HLC-ERP01 | C: | System | 119.38 | 60.80 |
| 2025-10-02 06:00 | HLC-ERP01 | D: | PressTrack | 299.98 | 151.15 |
| 2025-10-02 06:00 | HLC-RDS01 | C: | System | 199.38 | 71.00 |
| 2025-10-02 06:00 | HLC-WEB01 | C: | System | 79.38 | 21.52 |
| 2025-10-02 06:00 | HLC-WEB01 | D: | Portal | 149.98 | 89.68 |
| 2025-10-02 06:00 | HLC-WSUS01 | C: | System | 79.38 | 41.85 |
| 2025-10-02 06:00 | HLC-WSUS01 | D: | WSUS | 511.98 | 126.09 |
| 2025-10-02 06:00 | HLC-PRT01 | C: | System | 79.38 | 46.24 |
| 2025-10-02 06:00 | HLC-APP01 | C: | System | 99.38 | 53.22 |
| 2025-10-02 06:00 | HLC-APP01 | D: | Apps | 199.98 | 141.38 |
| 2025-10-02 06:00 | HLC-MON01 | C: | System | 59.38 | 29.92 |
| 2025-10-02 06:00 | HLC-MON01 | D: | MonData | 249.98 | 118.85 |
| 2025-10-02 06:00 | HLC-RIP01 | C: | System | 239.38 | 158.34 |
| 2025-10-02 06:00 | HLC-RIP01 | D: | RIPSpool | 1788.40 | 1186.42 |

… (2,998 more rows in the original file)
