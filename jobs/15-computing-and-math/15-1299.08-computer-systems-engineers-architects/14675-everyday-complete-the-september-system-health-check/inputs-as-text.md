# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HealthCheck\_2026-08.xlsx

[Open the file](inputs/HealthCheck_2026-08.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| Monthly system health check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |
| Prepared by | Ethan Fox |   |   |   |   |   |   |
| Date | 2026-09-02 |   |   |   |   |   |   |
| Overall | Amber |   |   |   |   |   |   |
| For Karen |   |   |   |   |   |   |   |
| Everything ran normally in August. No outages, no lost data, and all backups completed. |   |   |   |   |   |   |   |
| The new SEM-2 camera went in on August 18 and its files are much bigger than before. The drive that holds SEM images is filling faster. There is room for now. I will look again at the end of September. |   |   |   |   |   |   |   |
| The backup copy drive is also getting full. The extra disks you approved in July are here and go in on September 10. |   |   |   |   |   |   |   |
| Nothing needs your approval this month. |   |   |   |   |   |   |   |
| System | CPU | Memory | Disk space | Disk latency | Events | Overall | Note |
| WMT-HV01 | Green | Green | Green | Green | Green | Green |   |
| WMT-HV02 | Green | Green | Green | Green | Green | Green |   |
| WMT-DC01 | Green | Green | Amber | Green | Green | Amber | C: is small but not growing. IT-1391 |
| WMT-DC02 | Green | Green | Green | Green | Green | Green |   |
| WMT-FS01 | Green | Green | Amber | Green | Green | Amber | E: growing faster since the SEM-2 camera. IT-1395 |
| WMT-SQL01 | Green | Green | Green | Green | Green | Green |   |
| WMT-APP01 | Green | Green | Green | Green | Green | Green |   |
| WMT-INST01 | Green | Green | Green | Green | Green | Green |   |
| WMT-BK01 | Green | Green | Green | Green | Green | Green |   |
| WMT-NAS01 | n/a | n/a | Amber | n/a | Green | Amber | Disks go in 9/10. IT-1388 |
| WMT-FW01 | n/a | n/a | n/a | n/a | Green | Green |   |
| WMT-SW02 | n/a | n/a | n/a | n/a | Green | Green |   |
| WMT-UPS01 | n/a | n/a | n/a | n/a | Green | Green |   |
| Backups | n/a | n/a | n/a | n/a | n/a | Green | All five jobs good |

**Sheet: Disk space**

| Disk space |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Volume | Label | Size GB | Used GB, start of month | Used GB, end of month | Change GB | Free % | Growth now, GB/day | Days to 10% free | Date at 10% free | Rating | Note |
| WMT-HV01 | C: | System | 446 | 118.3 | 118.8 | 0.5 | 0.734 | 0.02 | over 2 years / flat |   | Green |   |
| WMT-HV01 | D: | VMStore1 | 8940 | 6598 | 6598 | 0 | 0.262 | 0 | over 2 years / flat |   | Green | Fixed-size VM disks |
| WMT-HV02 | C: | System | 446 | 121.4 | 121.6 | 0.2 | 0.727 | 0.01 | over 2 years / flat |   | Green |   |
| WMT-HV02 | D: | VMStore2 | 6705 | 1846 | 1846 | 0 | 0.725 | 0 | over 2 years / flat |   | Green | Fixed-size VM disks |
| WMT-DC01 | C: | System | 80 | 67.5 | 67.6 | 0.1 | 0.154 | 0 | over 2 years / flat |   | Amber | Under 20% but flat since spring. Make the disk bigger when there is time. IT-1391 |
| WMT-DC02 | C: | System | 100 | 52.1 | 53.1 | 1 | 0.469 | 0.03 | over 2 years / flat |   | Green |   |
| WMT-FS01 | C: | System | 120 | 61.5 | 62.4 | 0.9 | 0.48 | 0.03 | over 2 years / flat |   | Green |   |
| WMT-FS01 | D: | Shared | 2048 | 1307 | 1349 | 42 | 0.341 | 1.35 | 365 | 2027-08-31 | Green |   |
| WMT-FS01 | E: | SEM\_Images | 4096 | 2999.9 | 3178.6 | 178.7 | 0.224 | 5.76 | 88 | 2026-11-27 | Amber | SEM-2 camera since 8/18. Rate is the whole-month average, the second half was faster. IT-1395 |
| WMT-SQL01 | C: | System | 120 | 66.5 | 67.9 | 1.4 | 0.434 | 0.05 | over 2 years / flat |   | Green |   |
| WMT-SQL01 | D: | SQLData | 600 | 341 | 349.8 | 8.8 | 0.417 | 0.28 | 670 | 2028-07-01 | Green |   |
| WMT-SQL01 | L: | SQLLogs | 200 | 31 | 43.9 | 12.9 | 0.781 | 0.42 | 327 | 2027-07-24 | Green |   |
| WMT-SQL01 | T: | TempDB | 100 | 23.5 | 26.3 | 2.8 | 0.737 | 0.09 | 705 | 2028-08-05 | Green |   |
| WMT-APP01 | C: | System | 150 | 83.3 | 85 | 1.7 | 0.433 | 0.05 | over 2 years / flat |   | Green |   |
| WMT-INST01 | C: | System | 120 | 58.4 | 59.4 | 1 | 0.505 | 0.03 | over 2 years / flat |   | Green |   |
| WMT-INST01 | D: | RawData | 500 | 298.6 | 309.5 | 10.9 | 0.381 | 0.35 | 400 | 2027-10-05 | Green |   |
| WMT-BK01 | C: | System | 223 | 75 | 75.7 | 0.7 | 0.66 | 0.02 | over 2 years / flat |   | Green |   |
| WMT-BK01 | R: | VeeamRepo | 14900 | 11074.9 | 11393.7 | 318.8 | 0.235 | 10.28 | 196 | 2027-03-15 | Green |   |
| WMT-NAS01 | vol1 | BackupCopy | 14300 | 11439.5 | 11808.3 | 368.8 | 0.174 | 11.9 | 89 | 2026-11-28 | Amber | Expansion booked 9/10. IT-1388 |

**Sheet: Performance**

| CPU, memory and disk latency |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |   |   |   |   |
| System | CPU % avg, business hours | CPU % busiest hour | Memory % avg, month | Memory % worst day | Worst day | Latency ms avg, business hours | Latency ms worst business day | CPU | Memory | Latency | Note |
| WMT-HV01 | 17.8 | 24.9 | 71.7 | 72.1 | 2026-08-21 | 2.4 | 2.6 | Green | Green | Green |   |
| WMT-HV02 | 21.2 | 28.3 | 64.7 | 65.3 | 2026-08-19 | 7 | 7.2 | Green | Green | Green |   |
| WMT-DC01 | 7.8 | 15 | 52.6 | 53.1 | 2026-08-21 | 2.7 | 2.9 | Green | Green | Green |   |
| WMT-DC02 | 6.6 | 13 | 49.7 | 50.3 | 2026-08-27 | 7.6 | 7.9 | Green | Green | Green |   |
| WMT-FS01 | 24.5 | 32.2 | 58.7 | 59.2 | 2026-08-10 | 3.6 | 3.8 | Green | Green | Green |   |
| WMT-SQL01 | 46.4 | 94.6 | 88 | 88.1 | 2026-08-02 | 8.9 | 9.5 | Green | Green | Green | Memory is set that way. CPU peak is the Sunday index rebuild |
| WMT-APP01 | 36.8 | 44.7 | 43.5 | 46.4 | 2026-08-31 | 3.3 | 3.5 | Green | Green | Green | LIMS upgrade 8/29 |
| WMT-INST01 | 20.2 | 26.3 | 55.6 | 56.2 | 2026-08-31 | 7.9 | 8.2 | Green | Green | Green |   |
| WMT-BK01 | 6.5 | 75 | 50.8 | 51.3 | 2026-08-21 | 8.6 | 8.9 | Green | Green | Green | Busy at night only, backups |

**Sheet: Backups**

| Backups |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |   |
| Job | Runs | Success | Warning | Failed | Longest run, min | Newest good restore point (job end) | Rating | Note |
| VM-Core | 31 | 31 | 0 | 0 | 75 | 2026-08-31 20:29 | Green |   |
| VM-SQL | 31 | 31 | 0 | 0 | 92 | 2026-08-31 22:03 | Green |   |
| VM-FS01 | 31 | 30 | 1 | 0 | 207 | 2026-08-31 23:24 | Green | One indexing warning 8/6, backup itself is good |
| Copy-NAS01 | 31 | 31 | 0 | 0 | 88 | 2026-08-31 04:49 | Green |   |
| Offsite-Cloud | 31 | 31 | 0 | 0 | 92 | 2026-08-31 06:23 | Green |   |

**Sheet: Events**

| Events worth knowing about |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |   |
| System | Source | Event ID | Count | First | Last | What it is | What we do about it | Ticket |
| WMT-APP01 | Schannel | 36874 | 51 | 2026-08-01 | 2026-08-31 | Old clients and internet scanners trying TLS ciphers we do not allow | Nothing. Normal, same count as July |   |
| All Windows | DistributedCOM | 10016 | 498 | 2026-08-01 | 2026-08-31 | Windows permission noise | Nothing. See SOP |   |
| All Windows | DNS Client Events | 1014 | 39 | 2026-08-01 | 2026-08-31 | Single lookups of Microsoft addresses timing out | Nothing, spread across all servers |   |
| WMT-FS01 | srv2 | 2012 | 14 | 2026-08-02 | 2026-08-30 | Laptops dropping off the share | Nothing. About the usual number |   |
| WMT-INST01 | InstGateway | 3101 | 4 | 2026-08-04 | 2026-08-27 | Four different instruments lost contact once each, when switched off | Nothing. Files arrived later |   |
| WMT-FW01 | sslvpn | auth | 29 | 2026-08-01 | 2026-08-31 | Mistyped VPN passwords, our own users | Nothing |   |
| WMT-UPS01 | UPS | selftest | 5 | 2026-08-02 | 2026-08-30 | Weekly self-test, all passed. Runtime 23 to 25 min | Nothing |   |

**Sheet: Tickets**

| Tickets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   August 2026 |   |   |   |   |   |   |   |
| New tickets to open |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | What we saw | What to do | Owner | Do by |
| IT-1395 | SEM image drive filling faster since new camera | WMT-FS01 | P3 | E: gained 178.7 GB in August against about 50 GB in July. The change starts 8/18, the day the SEM-2 camera went in (CHG-26-121). 22.4% free on 8/31. | Ask Ben what file sizes to expect and for how long. Measure again at the end of September with a full month of the new camera. | Ethan Fox | 2026-09-30 |
| Carried over from earlier months |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | Status | Next step | Owner | Do by |
| IT-1388 | Expand backup copy volume | WMT-NAS01 | P2 | Open. 4 disks arrived 8/27 | Install and expand 9/10 | Ethan Fox | 2026-09-10 |
| IT-1391 | Make DC01 system disk bigger | WMT-DC01 | P3 | Open. No change in free space | Extend C: from 80 to 120 GB in a patch window | Ethan Fox | 2026-10-21 |

## HealthCheck\_2026-09.xlsx

[Open the file](inputs/HealthCheck_2026-09.xlsx) · Excel workbook, 13 KB

**Sheet: Summary**

| Monthly system health check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |
| Overall |   |   |   |   |   |   |   |
| For Karen |   |   |   |   |   |   |   |
| System | CPU | Memory | Disk space | Disk latency | Events | Overall | Note |
| WMT-HV01 |   |   |   |   |   |   |   |
| WMT-HV02 |   |   |   |   |   |   |   |
| WMT-DC01 |   |   |   |   |   |   |   |
| WMT-DC02 |   |   |   |   |   |   |   |
| WMT-FS01 |   |   |   |   |   |   |   |
| WMT-SQL01 |   |   |   |   |   |   |   |
| WMT-APP01 |   |   |   |   |   |   |   |
| WMT-INST01 |   |   |   |   |   |   |   |
| WMT-BK01 |   |   |   |   |   |   |   |
| WMT-NAS01 | n/a | n/a |   | n/a |   |   |   |
| WMT-FW01 | n/a | n/a | n/a | n/a |   |   |   |
| WMT-SW02 | n/a | n/a | n/a | n/a |   |   |   |
| WMT-UPS01 | n/a | n/a | n/a | n/a |   |   |   |
| Backups | n/a | n/a | n/a | n/a | n/a |   |   |

**Sheet: Disk space**

| Disk space |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Volume | Label | Size GB | Used GB, start of month | Used GB, end of month | Change GB | Free % | Growth now, GB/day | Days to 10% free | Date at 10% free | Rating | Note |
| WMT-HV01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-HV01 | D: | VMStore1 |   |   |   |   |   |   |   |   |   |   |
| WMT-HV02 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-HV02 | D: | VMStore2 |   |   |   |   |   |   |   |   |   |   |
| WMT-DC01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-DC02 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-FS01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-FS01 | D: | Shared |   |   |   |   |   |   |   |   |   |   |
| WMT-FS01 | E: | SEM\_Images |   |   |   |   |   |   |   |   |   |   |
| WMT-SQL01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-SQL01 | D: | SQLData |   |   |   |   |   |   |   |   |   |   |
| WMT-SQL01 | L: | SQLLogs |   |   |   |   |   |   |   |   |   |   |
| WMT-SQL01 | T: | TempDB |   |   |   |   |   |   |   |   |   |   |
| WMT-APP01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-INST01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-INST01 | D: | RawData |   |   |   |   |   |   |   |   |   |   |
| WMT-BK01 | C: | System |   |   |   |   |   |   |   |   |   |   |
| WMT-BK01 | R: | VeeamRepo |   |   |   |   |   |   |   |   |   |   |
| WMT-NAS01 | vol1 | BackupCopy |   |   |   |   |   |   |   |   |   |   |

**Sheet: Performance**

| CPU, memory and disk latency |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |   |   |   |
| System | CPU % avg, business hours | CPU % busiest hour | Memory % avg, month | Memory % worst day | Worst day | Latency ms avg, business hours | Latency ms worst business day | CPU | Memory | Latency | Note |
| WMT-HV01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-HV02 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-DC01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-DC02 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-FS01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-SQL01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-APP01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-INST01 |   |   |   |   |   |   |   |   |   |   |   |
| WMT-BK01 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Backups**

| Backups |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |
| Job | Runs | Success | Warning | Failed | Longest run, min | Newest good restore point (job end) | Rating | Note |
| VM-Core |   |   |   |   |   |   |   |   |
| VM-SQL |   |   |   |   |   |   |   |   |
| VM-FS01 |   |   |   |   |   |   |   |   |
| Copy-NAS01 |   |   |   |   |   |   |   |   |
| Offsite-Cloud |   |   |   |   |   |   |   |   |

**Sheet: Events**

| Events worth knowing about |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |
| System | Source | Event ID | Count | First | Last | What it is | What we do about it | Ticket |

**Sheet: Tickets**

| Tickets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |
| New tickets to open |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | What we saw | What to do | Owner | Do by |
| Carried over from earlier months |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | Status | Next step | Owner | Do by |
| IT-1388 | Expand backup copy volume | WMT-NAS01 | P2 |   |   |   |   |
| IT-1391 | Make DC01 system disk bigger | WMT-DC01 | P3 |   |   |   |   |
| IT-1395 | SEM image drive filling faster since new camera | WMT-FS01 | P3 |   |   |   |   |

## SOP-IT-07\_Monthly\_Health\_Check.docx

[Open the file](inputs/SOP-IT-07_Monthly_Health_Check.docx) · Word document, 39 KB

#### SOP-IT-07: Monthly system health check

Revision 4. Effective July 6, 2026. Owner: Luz Banks

##### 1. Purpose

Once a month we go through the monitoring data for every server and network device, so that we find trouble before the lab does. The result is one workbook, HealthCheck_YYYY-MM.xlsx. The Summary tab goes to the general manager. The Tickets tab is copied into the ticket queue.

##### 2. Data

| **File**        | **From**           | **Contents**                                                                                                                              |
|-----------------|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| perf_hourly     | PRTG               | Hourly averages per server. cpu_max_pct is the highest one-minute reading in the hour. Latency is for the main data volume on that server |
| disk_daily      | PRTG               | Used and free space per volume at 23:55, three months back                                                                                |
| backup_sessions | Veeam              | One row per job run                                                                                                                       |
| events          | PRTG log collector | Windows warnings and errors, restarts, hardware log, syslog and traps from network devices                                                |
| change_log      | SharePoint list    | Planned work for the quarter                                                                                                              |

Times are local. Business hours are Monday to Friday 07:00 to 18:00, without lab holidays (Labor Day, September 7, is the only one in the third quarter besides July 3). No data is collected while the building power is off.

##### 3. Ratings

| **Check**    | **Amber**                                                                        | **Red**                                                                          |
|--------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| CPU          | Business-hours average over 70%                                                  | Business-hours average over 85%                                                  |
| Memory       | Any day averaging over 80%                                                       | Any day averaging over 90%, or on the way to 90% before the next monthly check   |
| Disk space   | Under 20% free, or will be down to 10% free within 90 days at the present growth | Under 10% free, or will be down to 10% free within 30 days at the present growth |
| Disk latency | Any business day averaging over 20 ms                                            | Any business day averaging over 50 ms                                            |
| Backup job   | One failed run, or three or more warnings                                        | Two failed runs in a row, or newest good restore point older than 48 hours       |
| Events       | Something is wrong that needs a ticket                                           | Hardware has failed or says it is going to, or a service is down now             |

Days to 10% free are counted from the last day of the month. A failed run does not count if the retry worked or if the system was down for planned work at that hour. A system’s overall rating is its worst single rating.

##### 4. Systems

| **System**            | **What it does**                                                    | **Runs on**                                         | **Notes**                                                                       |
|-----------------------|---------------------------------------------------------------------|-----------------------------------------------------|---------------------------------------------------------------------------------|
| WMT-HV01              | Hyper-V host                                                        | Dell R650, 6 x 1.92 TB SSD, RAID 5                  | Hosts DC01, FS01, APP01. Warranty to 5/2029                                     |
| WMT-HV02              | Hyper-V host                                                        | Dell R540, 4 x 2.4 TB 10K SAS, RAID 5, no hot spare | Hosts DC02, SQL01, INST01. ProSupport next business day to 3/14/2027            |
| WMT-DC01, DC02        | Active Directory, DNS, DHCP                                         | VM                                                  |                                                                                 |
| WMT-FS01              | File server. D: shared files, E: SEM images                         | VM, 3 fixed disks on HV01 D:                        | Test records and images are kept 7 years (QP-11)                                |
| WMT-SQL01             | SQL Server 2019, Ferrolog database                                  | VM                                                  | Memory sits near 88% by design                                                  |
| WMT-APP01             | Ferrolog LIMS web site and report service, prints test certificates | VM, 16 GB memory                                    | Customers log in at lims.walworthmtl.com. Public TLS certificate, bought yearly |
| WMT-INST01            | Instrument gateway. Picks up result files from frames, XRF, OES     | VM                                                  |                                                                                 |
| WMT-BK01              | Veeam and PRTG                                                      | Dell R450, R: 14.9 TB                               | 30 days of restore points                                                       |
| WMT-NAS01             | Second backup copy                                                  | NAS, server closet B                                |                                                                                 |
| WMT-FW01, SW02, UPS01 | Firewall, mechanical lab switch, server room UPS                    |                                                     | UPS self-test Sundays 03:00                                                     |

##### 5. Normal on our systems

- SQL01 CPU over 90% on Sundays 01:00 to 04:00: index rebuild.

- BK01 busy from 20:00 to 03:00: backups. The Saturday run is a synthetic full and takes longer.

- DistributedCOM 10016 on every Windows server.

- Patches go on the Wednesday after the week of Patch Tuesday, from 22:00. Rest of 2026: 7/22, 8/19, 9/16, 10/21, 11/18, 12/16.

##### 6. Tickets

Open one ticket per cause, even when it shows up on more than one system. Put in the dates and numbers that show the problem, the first things to do, one owner and a date. Do not open tickets for noise.

| **Priority** | **Meaning**                                                          |
|--------------|----------------------------------------------------------------------|
| P1           | Data or a service is at risk now. Start the same day                 |
| P2           | Will become a problem within the month. Finish within 5 working days |
| P3           | Finish before the next monthly check                                 |

| **Who**                              | **For**                                                            |
|--------------------------------------|--------------------------------------------------------------------|
| Systems engineer                     | Servers, storage, backups, LIMS server                             |
| Charles Ivanova, IT technician       | Cabling, switches, workstations, hands-on hardware and Dell visits |
| Luz Banks, IT and facilities manager | Spending, vendors, downtime the lab will notice                    |
| Sean Armstrong, Ferrolog Software    | LIMS support, through our support case portal                      |
| Benjamin Fuller, SEM lab             | SEM-1, SEM-2, image files                                          |
| Adam George, mechanical lab          | Tensile frames TF-01 to TF-04                                      |
| Julie Sullivan, quality manager      | Record retention, anything touching test results                   |
| Douglas Lane, facilities             | Power, server room                                                 |

## backup\_sessions\_2026-09.csv

[Open the file](inputs/backup_sessions_2026-09.csv) · CSV table, 15 KB

| job | type | start | end | duration\_min | transferred\_gb | result | target | details |
|---|---|---|---|---|---|---|---|---|
| Copy-NAS01 | Copy | 2026-09-01 04:00 | 2026-09-01 05:16 | 76 | 56.8 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-01 05:31 | 2026-09-01 07:07 | 96 | 54.9 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-01 20:01 | 2026-09-01 20:27 | 26 | 10.6 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-01 21:30 | 2026-09-01 22:03 | 33 | 17.4 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-01 22:31 | 2026-09-01 23:29 | 58 | 23.6 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-02 04:00 | 2026-09-02 05:10 | 70 | 51.4 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-02 05:30 | 2026-09-02 07:01 | 91 | 57.0 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-02 20:01 | 2026-09-02 20:29 | 28 | 11.7 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-02 21:30 | 2026-09-02 22:02 | 32 | 18.4 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-02 22:30 | 2026-09-02 23:24 | 54 | 23.1 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-03 04:00 | 2026-09-03 05:17 | 77 | 55.2 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-03 05:31 | 2026-09-03 07:01 | 90 | 53.3 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-03 20:00 | 2026-09-03 20:26 | 26 | 10.6 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-03 21:30 | 2026-09-03 22:02 | 32 | 21.4 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-03 22:30 | 2026-09-03 23:23 | 53 | 22.3 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-04 04:00 | 2026-09-04 05:18 | 78 | 53.2 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-04 05:31 | 2026-09-04 06:50 | 79 | 54.7 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-04 20:01 | 2026-09-04 20:29 | 28 | 11.6 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-04 21:31 | 2026-09-04 22:06 | 35 | 20.5 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-04 22:31 | 2026-09-04 23:25 | 54 | 23.3 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-05 04:00 | 2026-09-05 05:25 | 85 | 53.7 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-05 05:30 | 2026-09-05 06:57 | 87 | 55.4 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Synthetic Full | 2026-09-05 20:00 | 2026-09-05 21:02 | 62 | 5.5 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Synthetic Full | 2026-09-05 21:31 | 2026-09-05 22:46 | 75 | 8.8 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Synthetic Full | 2026-09-05 22:30 | 2026-09-06 01:33 | 183 | 3.7 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-06 04:01 | 2026-09-06 04:52 | 51 | 17.1 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-06 05:31 | 2026-09-06 06:27 | 56 | 17.7 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-06 20:00 | 2026-09-06 20:20 | 20 | 5.1 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-06 21:30 | 2026-09-06 21:56 | 26 | 9.0 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-06 22:31 | 2026-09-06 23:02 | 31 | 4.6 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-07 04:00 | 2026-09-07 04:48 | 48 | 15.9 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-07 05:31 | 2026-09-07 06:35 | 64 | 16.6 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-07 20:01 | 2026-09-07 20:22 | 21 | 5.3 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-07 21:30 | 2026-09-07 21:59 | 29 | 8.8 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-07 22:31 | 2026-09-07 23:01 | 30 | 3.9 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-08 04:01 | 2026-09-08 04:53 | 52 | 18.3 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-08 05:31 | 2026-09-08 06:29 | 58 | 19.2 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-08 20:01 | 2026-09-08 20:26 | 25 | 10.5 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-08 21:31 | 2026-09-08 22:04 | 33 | 20.5 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-08 22:30 | 2026-09-08 23:28 | 58 | 23.0 | Warning | Repo-BK01 (R:) | WMT-FS01: guest file system indexing did not finish within the timeout. VM processed. |
| Copy-NAS01 | Copy | 2026-09-09 04:00 | 2026-09-09 05:18 | 78 | 52.0 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-09 05:30 | 2026-09-09 07:07 | 97 | 50.2 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-09 20:00 | 2026-09-09 20:25 | 25 | 10.8 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-09 21:30 | 2026-09-09 21:59 | 29 | 16.8 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-09 22:31 | 2026-09-09 23:22 | 51 | 22.4 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-10 04:00 | 2026-09-10 05:21 | 81 | 54.8 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-10 05:30 | 2026-09-10 06:56 | 86 | 57.2 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-10 20:01 | 2026-09-10 20:25 | 24 | 10.8 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-10 21:30 | 2026-09-10 22:01 | 31 | 19.7 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-10 22:30 | 2026-09-10 23:23 | 53 | 23.9 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-11 04:01 | 2026-09-11 04:17 | 16 | 0.0 | Failed | NAS01 vol1 | Backup repository NAS01 is unavailable. Volume is not mounted. |
| Offsite-Cloud | Copy | 2026-09-11 05:30 | 2026-09-11 06:58 | 88 | 54.1 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Incremental | 2026-09-11 20:01 | 2026-09-11 20:27 | 26 | 10.1 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Incremental | 2026-09-11 21:31 | 2026-09-11 22:03 | 32 | 20.7 | Success | Repo-BK01 (R:) |   |
| VM-FS01 | Incremental | 2026-09-11 22:30 | 2026-09-11 23:25 | 55 | 22.7 | Success | Repo-BK01 (R:) |   |
| Copy-NAS01 | Copy | 2026-09-12 04:00 | 2026-09-12 06:09 | 129 | 101.2 | Success | NAS01 vol1 |   |
| Offsite-Cloud | Copy | 2026-09-12 05:31 | 2026-09-12 06:52 | 81 | 48.9 | Success | Cloud bucket wmt-offsite |   |
| VM-Core | Synthetic Full | 2026-09-12 20:01 | 2026-09-12 21:03 | 62 | 4.3 | Success | Repo-BK01 (R:) |   |
| VM-SQL | Synthetic Full | 2026-09-12 21:30 | 2026-09-12 22:41 | 71 | 8.8 | Success | Repo-BK01 (R:) |   |

… (92 more rows in the original file)

## change\_log\_2026-Q3.csv

[Open the file](inputs/change_log_2026-Q3.csv) · CSV table, 2 KB

| change | date | start | end | system | what | who | notes |
|---|---|---|---|---|---|---|---|
| CHG-26-117 | 2026-07-08 | 17:30 | 18:15 | WMT-SW02 | Firmware update, mechanical lab switch | E. Fox | OK |
| CHG-26-118 | 2026-07-22 | 22:00 | 01:30 | All Windows servers | July patches and restarts | E. Fox | OK |
| CHG-26-119 | 2026-07-29 | 12:00 | 12:20 | WMT-FW01 | VPN accounts for two summer interns | C. Ivanova | Remove 8/28 |
| CHG-26-120 | 2026-08-05 | 17:00 | 18:00 | WMT-FS01 | New quality share S:\\Nadcap\_2026 for audit prep | C. Ivanova | OK |
| CHG-26-121 | 2026-08-18 | 08:00 | 16:00 | SEM-2 | New camera and EDS mapping detector installed by vendor. Saves full-resolution TIFF and map files to WMT-FS01 E: | B. Fuller | In service same day |
| CHG-26-122 | 2026-08-19 | 22:00 | 01:40 | All Windows servers | August patches and restarts | E. Fox | OK |
| CHG-26-123 | 2026-08-28 | 16:00 | 16:10 | WMT-FW01 | Intern VPN accounts removed | C. Ivanova | OK |
| CHG-26-124 | 2026-08-29 | 09:00 | 14:00 | WMT-APP01 | Ferrolog LIMS upgrade 8.4 to 8.5, vendor remote | E. Fox / S. Armstrong | Test certs printed OK |
| CHG-26-125 | 2026-09-10 | 09:30 | 04:41 (+1) | WMT-NAS01 | 4 disks added, vol1 expanded 14,300 to 21,450 GB. IT-1388 | E. Fox | Finished overnight, vol1 was offline for the last step |
| CHG-26-126 | 2026-09-12 | 08:00 | 13:00 | Whole building | Planned power shutdown, electrician replacing main panel. All servers shut down from 07:30, back by 13:15 | D. Lane / E. Fox | OK |
| CHG-26-127 | 2026-09-12 | 08:00 | 13:00 | TF-02, TF-03 | While power was off, frames moved 6 ft to clear the new panel. Re-cabled to WMT-SW02 ports Gi1/0/16 (TF-02) and Gi1/0/17 (TF-03) | D. Lane / A. George | Both online Saturday afternoon |
| CHG-26-128 | 2026-09-16 | 22:00 | 02:00 | All Windows servers | September patches and restarts | E. Fox | FS01 backup retried after restart |
| CHG-26-129 | 2026-09-18 | 14:30 | 15:00 | Cloud storage | Yearly access key rotation for bucket wmt-offsite. New key is in the password vault, old key deleted | E. Fox | OK |
| CHG-26-130 | 2026-09-24 | 12:00 | 12:15 | Workstations | Laptop set up for new technician, machining | C. Ivanova | OK |

## disk\_daily\_2026-07\_to\_09.csv

[Open the file](inputs/disk_daily_2026-07_to_09.csv) · CSV table, 90 KB

| date | host | volume | label | size\_gb | used\_gb | free\_gb | free\_pct |
|---|---|---|---|---|---|---|---|
| 2026-07-01 | WMT-HV01 | C: | System | 446 | 118.4 | 327.6 | 73.4 |
| 2026-07-01 | WMT-HV01 | D: | VMStore1 | 8940 | 6598.0 | 2342.0 | 26.2 |
| 2026-07-01 | WMT-HV02 | C: | System | 446 | 120.3 | 325.7 | 73.0 |
| 2026-07-01 | WMT-HV02 | D: | VMStore2 | 6705 | 1846.0 | 4859.0 | 72.5 |
| 2026-07-01 | WMT-DC01 | C: | System | 80 | 67.4 | 12.6 | 15.8 |
| 2026-07-01 | WMT-DC02 | C: | System | 100 | 51.9 | 48.1 | 48.1 |
| 2026-07-01 | WMT-FS01 | C: | System | 120 | 60.9 | 59.1 | 49.2 |
| 2026-07-01 | WMT-FS01 | D: | Shared | 2048 | 1263.9 | 784.1 | 38.3 |
| 2026-07-01 | WMT-FS01 | E: | SEM\_Images | 4096 | 2951.9 | 1144.1 | 27.9 |
| 2026-07-01 | WMT-SQL01 | C: | System | 120 | 66.5 | 53.5 | 44.6 |
| 2026-07-01 | WMT-SQL01 | D: | SQLData | 600 | 331.4 | 268.6 | 44.8 |
| 2026-07-01 | WMT-SQL01 | L: | SQLLogs | 200 | 38.4 | 161.6 | 80.8 |
| 2026-07-01 | WMT-SQL01 | T: | TempDB | 100 | 24.3 | 75.7 | 75.7 |
| 2026-07-01 | WMT-APP01 | C: | System | 150 | 82.7 | 67.3 | 44.9 |
| 2026-07-01 | WMT-INST01 | C: | System | 120 | 57.7 | 62.3 | 51.9 |
| 2026-07-01 | WMT-INST01 | D: | RawData | 500 | 287.6 | 212.4 | 42.5 |
| 2026-07-01 | WMT-BK01 | C: | System | 223 | 73.2 | 149.8 | 67.2 |
| 2026-07-01 | WMT-BK01 | R: | VeeamRepo | 14900 | 10902.2 | 3997.8 | 26.8 |
| 2026-07-01 | WMT-NAS01 | vol1 | BackupCopy | 14300 | 11292.4 | 3007.6 | 21.0 |
| 2026-07-02 | WMT-HV01 | C: | System | 446 | 118.1 | 327.9 | 73.5 |
| 2026-07-02 | WMT-HV01 | D: | VMStore1 | 8940 | 6598.0 | 2342.0 | 26.2 |
| 2026-07-02 | WMT-HV02 | C: | System | 446 | 121.1 | 324.9 | 72.9 |
| 2026-07-02 | WMT-HV02 | D: | VMStore2 | 6705 | 1846.0 | 4859.0 | 72.5 |
| 2026-07-02 | WMT-DC01 | C: | System | 80 | 67.6 | 12.4 | 15.6 |
| 2026-07-02 | WMT-DC02 | C: | System | 100 | 52.6 | 47.4 | 47.4 |
| 2026-07-02 | WMT-FS01 | C: | System | 120 | 61.3 | 58.7 | 48.9 |
| 2026-07-02 | WMT-FS01 | D: | Shared | 2048 | 1264.8 | 783.2 | 38.2 |
| 2026-07-02 | WMT-FS01 | E: | SEM\_Images | 4096 | 2954.5 | 1141.5 | 27.9 |
| 2026-07-02 | WMT-SQL01 | C: | System | 120 | 66.3 | 53.7 | 44.8 |
| 2026-07-02 | WMT-SQL01 | D: | SQLData | 600 | 331.9 | 268.1 | 44.7 |
| 2026-07-02 | WMT-SQL01 | L: | SQLLogs | 200 | 39.2 | 160.8 | 80.4 |
| 2026-07-02 | WMT-SQL01 | T: | TempDB | 100 | 26.2 | 73.8 | 73.8 |
| 2026-07-02 | WMT-APP01 | C: | System | 150 | 82.5 | 67.5 | 45.0 |
| 2026-07-02 | WMT-INST01 | C: | System | 120 | 58.5 | 61.5 | 51.3 |
| 2026-07-02 | WMT-INST01 | D: | RawData | 500 | 288.0 | 212.0 | 42.4 |
| 2026-07-02 | WMT-BK01 | C: | System | 223 | 74.2 | 148.8 | 66.7 |
| 2026-07-02 | WMT-BK01 | R: | VeeamRepo | 14900 | 10915.1 | 3984.9 | 26.7 |
| 2026-07-02 | WMT-NAS01 | vol1 | BackupCopy | 14300 | 11296.9 | 3003.1 | 21.0 |
| 2026-07-03 | WMT-HV01 | C: | System | 446 | 117.6 | 328.4 | 73.6 |
| 2026-07-03 | WMT-HV01 | D: | VMStore1 | 8940 | 6598.0 | 2342.0 | 26.2 |
| 2026-07-03 | WMT-HV02 | C: | System | 446 | 120.7 | 325.3 | 72.9 |
| 2026-07-03 | WMT-HV02 | D: | VMStore2 | 6705 | 1846.0 | 4859.0 | 72.5 |
| 2026-07-03 | WMT-DC01 | C: | System | 80 | 67.8 | 12.2 | 15.3 |
| 2026-07-03 | WMT-DC02 | C: | System | 100 | 52.2 | 47.8 | 47.8 |
| 2026-07-03 | WMT-FS01 | C: | System | 120 | 61.0 | 59.0 | 49.1 |
| 2026-07-03 | WMT-FS01 | D: | Shared | 2048 | 1264.8 | 783.2 | 38.2 |
| 2026-07-03 | WMT-FS01 | E: | SEM\_Images | 4096 | 2954.6 | 1141.4 | 27.9 |
| 2026-07-03 | WMT-SQL01 | C: | System | 120 | 66.9 | 53.1 | 44.3 |
| 2026-07-03 | WMT-SQL01 | D: | SQLData | 600 | 331.9 | 268.1 | 44.7 |
| 2026-07-03 | WMT-SQL01 | L: | SQLLogs | 200 | 49.9 | 150.1 | 75.0 |
| 2026-07-03 | WMT-SQL01 | T: | TempDB | 100 | 23.5 | 76.5 | 76.5 |
| 2026-07-03 | WMT-APP01 | C: | System | 150 | 82.7 | 67.3 | 44.9 |
| 2026-07-03 | WMT-INST01 | C: | System | 120 | 57.9 | 62.1 | 51.7 |
| 2026-07-03 | WMT-INST01 | D: | RawData | 500 | 288.0 | 212.0 | 42.4 |
| 2026-07-03 | WMT-BK01 | C: | System | 223 | 74.0 | 149.0 | 66.8 |
| 2026-07-03 | WMT-BK01 | R: | VeeamRepo | 14900 | 10925.0 | 3975.0 | 26.7 |
| 2026-07-03 | WMT-NAS01 | vol1 | BackupCopy | 14300 | 11301.2 | 2998.8 | 21.0 |
| 2026-07-04 | WMT-HV01 | C: | System | 446 | 117.7 | 328.3 | 73.6 |
| 2026-07-04 | WMT-HV01 | D: | VMStore1 | 8940 | 6598.0 | 2342.0 | 26.2 |

… (1,689 more rows in the original file)

## events\_2026-09.csv

[Open the file](inputs/events_2026-09.csv) · CSV table, 247 KB

| time | host | log | level | source | event\_id | message |
|---|---|---|---|---|---|---|
| 2026-09-01 01:31:51 | WMT-INST01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 01:44:45 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 02:14:04 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 02:36:01 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 02:53:23 | WMT-APP01 | System | Error | Schannel | 36874 | An TLS 1.2 connection request was received from a remote client application, but none of the cipher suites supported by the client application are supported by the server. The TLS connection request has failed. |
| 2026-09-01 02:55:17 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 03:00:16 | WMT-FS01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 06:06:42 | WMT-HV01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 07:35:26 | WMT-FS01 | System | Warning | srv2 | 2012 | While transmitting or receiving data, the server encountered a network error. Occasional errors are expected, but large amounts of these indicate a possible error in your network configuration. |
| 2026-09-01 07:43:07 | WMT-SQL01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 08:45:31 | WMT-SQL01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 09:03:19 | WMT-APP01 | System | Error | Schannel | 36874 | An TLS 1.2 connection request was received from a remote client application, but none of the cipher suites supported by the client application are supported by the server. The TLS connection request has failed. |
| 2026-09-01 09:16:40 | WMT-APP01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 09:32:56 | WMT-SQL01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 10:30:15 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 10:44:22 | WMT-FS01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 12:39:16 | WMT-FS01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 12:48:45 | WMT-FW01 | Syslog | Warning | sslvpn | auth | SSL VPN login failed for user lbanks: invalid credentials |
| 2026-09-01 14:20:14 | WMT-SQL01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 17:37:13 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 19:50:40 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 20:11:33 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 20:42:26 | WMT-APP01 | System | Error | Schannel | 36874 | An TLS 1.2 connection request was received from a remote client application, but none of the cipher suites supported by the client application are supported by the server. The TLS connection request has failed. |
| 2026-09-01 21:13:59 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 21:54:16 | WMT-HV01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 22:14:48 | WMT-INST01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 22:25:56 | WMT-INST01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 22:52:15 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-01 23:57:39 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 00:30:04 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 00:58:12 | WMT-DC01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 01:13:51 | WMT-APP01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 01:14:53 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 02:49:11 | WMT-BK01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 03:20:27 | WMT-DC01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 03:29:15 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 06:35:25 | WMT-HV01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 06:45:48 | WMT-FS01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 07:56:00 | WMT-APP01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 08:30:56 | WMT-FS01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 10:47:52 | WMT-DC01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 11:01:46 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 11:14:22 | WMT-FW01 | Syslog | Warning | sslvpn | auth | SSL VPN login failed for user ageorge: invalid credentials |
| 2026-09-02 12:59:07 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 15:04:29 | WMT-FS01 | System | Warning | srv2 | 2012 | While transmitting or receiving data, the server encountered a network error. Occasional errors are expected, but large amounts of these indicate a possible error in your network configuration. |
| 2026-09-02 16:04:29 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 16:08:33 | WMT-INST01 | Application | Warning | InstGateway | 3101 | Device TF-01 (10.20.30.41) stopped responding. Transfer paused, retry in 60 s. |
| 2026-09-02 16:32:16 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 17:30:37 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 18:19:05 | WMT-APP01 | System | Error | Schannel | 36874 | An TLS 1.2 connection request was received from a remote client application, but none of the cipher suites supported by the client application are supported by the server. The TLS connection request has failed. |
| 2026-09-02 18:27:14 | WMT-FW01 | Syslog | Warning | sslvpn | auth | SSL VPN login failed for user khernandez: invalid credentials |
| 2026-09-02 19:53:27 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-02 23:11:41 | WMT-HV02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {2593F8B9-4EAF-457C-B68A-50F6B8EA6B54} and APPID {15C20B67-12E7-4BB6-92BB-7AFF07997402} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-03 00:41:03 | WMT-INST01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-03 03:09:57 | WMT-DC02 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |
| 2026-09-03 06:08:11 | WMT-HV01 | System | Warning | DistributedCOM | 10016 | The application-specific permission settings do not grant Local Activation permission for the COM Server application with CLSID {6B3B8D23-FA8D-40B9-8DBD-B950333E2C52} and APPID {4839DDB7-58C2-48F5-8283-E1D1807D0D7D} to the user NT AUTHORITY\\SYSTEM SID (S-1-5-18) from address LocalHost (Using LRPC). |

… (the rest is in the original file)

## perf\_hourly\_2026-09.csv

[Open the file](inputs/perf_hourly_2026-09.csv) · CSV table, 282 KB

| hour | host | cpu\_avg\_pct | cpu\_max\_pct | mem\_used\_pct | disk\_latency\_ms |
|---|---|---|---|---|---|
| 2026-09-01 00:00 | WMT-HV01 | 2.8 | 9.4 | 71.0 | 1.7 |
| 2026-09-01 00:00 | WMT-HV02 | 4.8 | 16.5 | 64.2 | 5.5 |
| 2026-09-01 00:00 | WMT-DC01 | 3.0 | 19.6 | 52.5 | 1.8 |
| 2026-09-01 00:00 | WMT-DC02 | 2.1 | 14.6 | 49.2 | 5.6 |
| 2026-09-01 00:00 | WMT-FS01 | 4.1 | 19.7 | 58.5 | 2.1 |
| 2026-09-01 00:00 | WMT-SQL01 | 13.4 | 33.1 | 87.8 | 5.9 |
| 2026-09-01 00:00 | WMT-APP01 | 6.9 | 15.6 | 47.7 | 2.1 |
| 2026-09-01 00:00 | WMT-INST01 | 3.9 | 12.9 | 55.2 | 4.7 |
| 2026-09-01 00:00 | WMT-BK01 | 62.4 | 63.1 | 59.2 | 11.2 |
| 2026-09-01 01:00 | WMT-HV01 | 6.6 | 16.3 | 71.0 | 1.4 |
| 2026-09-01 01:00 | WMT-HV02 | 6.0 | 23.2 | 63.7 | 4.4 |
| 2026-09-01 01:00 | WMT-DC01 | 4.0 | 15.5 | 52.3 | 1.6 |
| 2026-09-01 01:00 | WMT-DC02 | 4.7 | 8.4 | 49.0 | 5.0 |
| 2026-09-01 01:00 | WMT-FS01 | 9.4 | 23.0 | 57.6 | 2.2 |
| 2026-09-01 01:00 | WMT-SQL01 | 5.9 | 17.0 | 88.2 | 5.2 |
| 2026-09-01 01:00 | WMT-APP01 | 6.8 | 14.5 | 47.9 | 2.3 |
| 2026-09-01 01:00 | WMT-INST01 | 6.6 | 12.3 | 55.6 | 5.5 |
| 2026-09-01 01:00 | WMT-BK01 | 54.8 | 65.7 | 59.6 | 13.6 |
| 2026-09-01 02:00 | WMT-HV01 | 3.8 | 9.4 | 71.0 | 1.7 |
| 2026-09-01 02:00 | WMT-HV02 | 5.1 | 6.0 | 63.7 | 3.7 |
| 2026-09-01 02:00 | WMT-DC01 | 7.7 | 17.6 | 51.7 | 1.7 |
| 2026-09-01 02:00 | WMT-DC02 | 6.2 | 7.5 | 49.0 | 4.7 |
| 2026-09-01 02:00 | WMT-FS01 | 12.4 | 25.3 | 57.8 | 2.2 |
| 2026-09-01 02:00 | WMT-SQL01 | 13.4 | 19.5 | 88.1 | 6.0 |
| 2026-09-01 02:00 | WMT-APP01 | 7.5 | 9.0 | 46.2 | 2.1 |
| 2026-09-01 02:00 | WMT-INST01 | 2.5 | 9.3 | 55.3 | 5.6 |
| 2026-09-01 02:00 | WMT-BK01 | 65.8 | 87.0 | 59.8 | 10.7 |
| 2026-09-01 03:00 | WMT-HV01 | 7.8 | 8.3 | 71.5 | 1.5 |
| 2026-09-01 03:00 | WMT-HV02 | 7.4 | 8.9 | 63.7 | 4.2 |
| 2026-09-01 03:00 | WMT-DC01 | 5.1 | 15.0 | 51.6 | 1.5 |
| 2026-09-01 03:00 | WMT-DC02 | 2.2 | 16.2 | 49.8 | 5.4 |
| 2026-09-01 03:00 | WMT-FS01 | 8.8 | 22.6 | 56.8 | 2.6 |
| 2026-09-01 03:00 | WMT-SQL01 | 5.1 | 14.1 | 87.9 | 5.4 |
| 2026-09-01 03:00 | WMT-APP01 | 8.5 | 15.2 | 47.3 | 2.1 |
| 2026-09-01 03:00 | WMT-INST01 | 4.2 | 34.0 | 55.3 | 5.4 |
| 2026-09-01 03:00 | WMT-BK01 | 4.8 | 15.1 | 46.5 | 5.9 |
| 2026-09-01 04:00 | WMT-HV01 | 1.8 | 31.1 | 70.3 | 1.7 |
| 2026-09-01 04:00 | WMT-HV02 | 4.2 | 18.1 | 63.7 | 5.2 |
| 2026-09-01 04:00 | WMT-DC01 | 3.8 | 19.1 | 52.7 | 1.8 |
| 2026-09-01 04:00 | WMT-DC02 | 2.4 | 22.4 | 47.8 | 4.5 |
| 2026-09-01 04:00 | WMT-FS01 | 9.0 | 31.3 | 58.7 | 2.7 |
| 2026-09-01 04:00 | WMT-SQL01 | 8.4 | 29.0 | 88.0 | 5.6 |
| 2026-09-01 04:00 | WMT-APP01 | 9.3 | 14.0 | 47.5 | 2.3 |
| 2026-09-01 04:00 | WMT-INST01 | 7.1 | 34.6 | 54.1 | 5.3 |
| 2026-09-01 04:00 | WMT-BK01 | 7.8 | 19.3 | 45.9 | 6.1 |
| 2026-09-01 05:00 | WMT-HV01 | 4.5 | 5.7 | 71.1 | 1.4 |
| 2026-09-01 05:00 | WMT-HV02 | 6.1 | 33.4 | 63.1 | 4.9 |
| 2026-09-01 05:00 | WMT-DC01 | 3.2 | 13.6 | 51.7 | 1.7 |
| 2026-09-01 05:00 | WMT-DC02 | 7.8 | 27.3 | 50.2 | 5.6 |
| 2026-09-01 05:00 | WMT-FS01 | 2.3 | 13.8 | 58.1 | 2.5 |
| 2026-09-01 05:00 | WMT-SQL01 | 9.0 | 24.2 | 87.8 | 5.0 |
| 2026-09-01 05:00 | WMT-APP01 | 4.0 | 23.2 | 47.6 | 2.3 |
| 2026-09-01 05:00 | WMT-INST01 | 13.0 | 37.9 | 55.9 | 4.6 |
| 2026-09-01 05:00 | WMT-BK01 | 4.1 | 17.5 | 46.0 | 4.5 |
| 2026-09-01 06:00 | WMT-HV01 | 6.8 | 24.3 | 70.9 | 1.6 |
| 2026-09-01 06:00 | WMT-HV02 | 6.6 | 15.2 | 63.7 | 4.4 |
| 2026-09-01 06:00 | WMT-DC01 | 5.9 | 18.7 | 52.7 | 1.5 |
| 2026-09-01 06:00 | WMT-DC02 | 1.5 | 20.8 | 48.5 | 5.0 |
| 2026-09-01 06:00 | WMT-FS01 | 6.3 | 7.1 | 57.5 | 2.3 |

… (6,376 more rows in the original file)
