# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_beacon\_tickets.eml

[Open the file](inputs/RE_beacon_tickets.eml) · email, 2 KB

```
From: Ruth Hart <ruth.hart@marrowstonepacific.com>
To: Pedro Castro <pedro.castro@marrowstonepacific.com>
Cc: Kelly Le <kelly.le@marrowstonepacific.com>
Date: Wed, 11 Mar 2026 08:52:17 -0700
Subject: RE: beacon tickets

Pedro, Kelly,

Fine, but my ask hasn't changed. There are two of us on the desk before 10 and
neither is a network person. Whatever replaces the script, I need a ticket to
tell me which machine (a name, not an address), what's odd about it in a
sentence, and the first thing to check. The last lot were bare numbers. We
closed every one unread after day two.

Three new ones in a morning is about what we can work properly. A dozen in a
fortnight, tops.

And if you decide not to bother us with something, write down that you decided
it and why. I had the insurer ask me last year and I had nothing to show.

Ruth

-----Original Message-----
From: Pedro Castro
Sent: Tuesday, March 10, 2026 7:06 AM
To: Ruth Hart
Cc: Kelly Le
Subject: RE: beacon tickets

Understood, it stays off.

For whoever picks this up: Point Wilson was holding its log uploads from the
5th to free the link for catch reporting. They cleared the backlog this morning,
so those days are at the collector now. Expect that again, the ships do it
whenever fishing is good. Admiralty Head is usually fine.

The delivery log shows what landed when.

Pedro

-----Original Message-----
From: Ruth Hart
Sent: Friday, February 27, 2026 4:31 PM
To: Pedro Castro
Cc: Kelly Le
Subject: beacon tickets

Please switch it off. 61 tickets since Monday and as far as I can tell they're
printers, cameras and somebody's music.

Ruth Hart
Service Desk Manager
Marrowstone Pacific Seafoods
```

## allowlist\_current.txt

[Open the file](inputs/allowlist_current.txt) · text, 1 KB

```
# Marrowstone Pacific Seafoods - outbound allowlist
# Shared by the firewall reputation filter and beacon_check.py
# One entry per line: domain, *.domain, address or range. Comment after #.
# Last edit 2026-02-17 PC

# Microsoft
*.microsoft.com
*.office.com
*.office365.com
*.office.net
*.microsoftonline.com
*.windowsupdate.com
time.windows.com
*.azureedge.net
# Security tools
*.sophos.com
*.sophosxl.net
zen.spamhaus.org
# Support
*.screenconnect.com            # 2024-08 service desk
# Infrastructure
ntp.ubuntu.com
*.wasabisys.com                # backup
*.marrowstonepacific.com
# Business systems
*.netsuite.com
*.concursolutions.com
*.docusign.net
*.adobe.com
*.adobe.io
zoom.us
*.zoom.us
licensing.red-gate.com
# Facilities
api.brivo.com
*.verkada.com
*.hpeprint.com                 # printers
*.cloudfront.net               # 2026-02-17 signage, CHG-26-0085
# Fleet and plants
*.alaska.gov
*.noaa.gov
*.weather.gov
*.frostlinecontrols.com
185.243.71.0/24                # Frostline reefer telemetry, 2023-04 PC
api.telegram.org               # CHG-26-0052, to 2026-02-28
# General
*.google.com
*.gstatic.com
*.googleapis.com
*.google-analytics.com
*.linkedin.com
*.licdn.com
*.akamaized.net
*.fedex.com
*.ups.com
```

## asset\_inventory.xlsx

[Open the file](inputs/asset_inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Phase 1 machines**

| Hostname | Site | Role | User or team | Operating system | Addressing | IP at last scan (20 Feb 2026) | Wired MAC | Asset tag | In service | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| SEA-DC-01 | Seattle HQ | Domain controller, DNS, DHCP |   | Windows Server 2022 | Static | 10.20.10.10 | 8C:47:BE:8B:80:82 | MP-25415 | 2022-07-21 |   |
| SEA-FS-01 | Seattle HQ | File server |   | Windows Server 2022 | Static | 10.20.10.15 | 8C:47:BE:96:21:3C | MP-20901 | 2021-09-04 |   |
| SEA-MX-01 | Seattle HQ | Mail gateway |   | Ubuntu 22.04 LTS | Static | 10.20.10.20 | 6C:2B:59:9E:E5:4B | MP-26101 | 2025-01-17 |   |
| SEA-SQL-01 | Seattle HQ | SQL Server (production planning) |   | Windows Server 2022 | Static | 10.20.10.24 | D0:94:66:09:D5:55 | MP-23627 | 2021-02-14 |   |
| SEA-MON-01 | Seattle HQ | Monitoring |   | Ubuntu 22.04 LTS | Static | 10.20.10.30 | 6C:2B:59:C3:93:92 | MP-26961 | 2021-04-03 |   |
| SEA-BKP-01 | Seattle HQ | Backup server |   | Windows Server 2022 | Static | 10.20.10.35 | D0:94:66:68:49:42 | MP-27065 | 2021-02-08 |   |
| SEA-COL-01 | Seattle HQ | Log collector |   | Ubuntu 22.04 LTS | Static | 10.20.10.40 | 6C:2B:59:3A:59:37 | MP-21123 | 2025-07-02 |   |
| SEA-BADGE-01 | Seattle HQ | Door access control server, HQ |   | Windows Server 2022 | Static | 10.20.80.10 | B0:4F:13:E7:E6:54 | MP-23732 | 2021-09-05 | Owner Albert Spencer, Facilities. Headless, no interactive users. |
| SEA-SIGN-01 | Seattle HQ | Lobby and galley signage player |   | Vendor firmware | Static | 10.20.80.21 | D0:94:66:79:29:DE | MP-24854 | 2024-03-18 |   |
| SEA-CAM-01 | Seattle HQ | Camera gateway, dock side |   | Vendor firmware | Static | 10.20.80.31 | 8C:47:BE:E5:4E:27 | MP-22039 | 2025-05-18 | Verkada |
| SEA-CAM-02 | Seattle HQ | Camera gateway, lobby |   | Vendor firmware | Static | 10.20.80.32 | 8C:47:BE:1F:3D:B3 | MP-23071 | 2021-04-12 |   |
| SEA-PRN-02 | Seattle HQ | Multifunction printer, 2nd floor |   | Vendor firmware | Static | 10.20.80.42 | D0:94:66:D2:5B:AA | MP-21706 | 2025-02-19 | HP, leased |
| SEA-PRN-05 | Seattle HQ | Multifunction printer, 5th floor |   | Vendor firmware | Static | 10.20.80.45 | B0:4F:13:63:56:7E | MP-21086 | 2025-04-16 | HP |
| SEA-CONF-03 | Seattle HQ | Conference room unit, Shilshole room |   | Vendor firmware | Static | 10.20.80.53 | D0:94:66:88:F3:EE | MP-28821 | 2024-06-15 | Zoom Rooms |
| SEA-OPS-01 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.64.44 | B0:4F:13:37:EA:78 | MP-25021 | 2022-03-23 |   |
| SEA-OPS-02 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.30.26 | 6C:2B:59:C5:33:2F | MP-25029 | 2025-08-11 |   |
| SEA-OPS-03 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.64.39 | A4:BB:6D:2F:31:D8 | MP-21309 | 2021-09-14 |   |
| SEA-OPS-04 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.30.69 | 6C:2B:59:DD:C5:5C | MP-25714 | 2022-08-14 |   |
| SEA-OPS-05 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.30.63 | B0:4F:13:C8:F6:6E | MP-21381 | 2025-06-11 |   |
| SEA-OPS-06 | Seattle HQ | Operations desk PC | Fleet Operations | Windows 11 Pro | DHCP | 10.20.64.59 | 6C:2B:59:F5:01:A1 | MP-28247 | 2025-08-03 |   |
| LT-FIN-0398 | Seattle HQ | Laptop | Finance | Windows 11 Pro | DHCP | 10.20.30.38 | 8C:47:BE:06:4B:9C | MP-27877 | 2021-01-24 |   |
| LT-FIN-0405 | Seattle HQ | Laptop | Finance | Windows 11 Pro | DHCP | 10.20.64.62 | D0:94:66:00:A5:DD | MP-27411 | 2023-07-22 |   |
| LT-FIN-0412 | Seattle HQ | Laptop | Aisha Park, Finance | Windows 11 Pro | DHCP | 10.20.64.22 | D0:94:66:D1:CF:84 | MP-27674 | 2023-03-20 |   |
| LT-FIN-0419 | Seattle HQ | Laptop | Finance | Windows 11 Pro | DHCP | 10.20.30.52 | 6C:2B:59:75:3C:B7 | MP-21075 | 2022-05-05 |   |
| LT-HR-0341 | Seattle HQ | Laptop | People | Windows 11 Pro | DHCP | 10.20.30.46 | 8C:47:BE:20:7B:1D | MP-26515 | 2024-02-06 |   |
| LT-HR-0356 | Seattle HQ | Laptop | People | Windows 11 Pro | DHCP | 10.20.64.46 | 8C:47:BE:49:CA:40 | MP-24662 | 2022-07-18 |   |
| LT-MKT-0388 | Seattle HQ | Laptop | Marketing | Windows 11 Pro | DHCP | 10.20.64.66 | B0:4F:13:EC:8C:73 | MP-26914 | 2023-07-08 |   |
| LT-MKT-0391 | Seattle HQ | Laptop | Marketing | Windows 11 Pro | DHCP | 10.20.30.30 | A4:BB:6D:F6:B1:1B | MP-23910 | 2022-01-16 |   |
| LT-SAL-0402 | Seattle HQ | Laptop | Sales | Windows 11 Pro | DHCP | 10.20.30.37 | D0:94:66:1F:68:A6 | MP-24729 | 2021-03-14 |   |
| LT-SAL-0407 | Seattle HQ | Laptop | Sales | Windows 11 Pro | DHCP | 10.20.64.60 | 8C:47:BE:77:B7:ED | MP-25330 | 2022-09-20 |   |
| LT-SAL-0416 | Seattle HQ | Laptop | Sales | Windows 11 Pro | DHCP | 10.20.30.50 | D0:94:66:AF:6A:5D | MP-26538 | 2024-07-13 |   |
| LT-SAL-0423 | Seattle HQ | Laptop | Sales | Windows 11 Pro | DHCP | 10.20.30.51 | A4:BB:6D:46:01:9A | MP-26670 | 2021-04-03 |   |
| LT-LEG-0379 | Seattle HQ | Laptop | Legal | Windows 11 Pro | DHCP | 10.20.30.49 | 6C:2B:59:D1:F6:8E | MP-22769 | 2021-06-20 |   |
| LT-ENG-0430 | Seattle HQ | Laptop | Engineering | Windows 11 Pro | DHCP | 10.20.30.27 | 8C:47:BE:11:E1:42 | MP-20113 | 2025-03-18 |   |
| LT-ENG-0433 | Seattle HQ | Laptop | Engineering | Windows 11 Pro | DHCP | 10.20.30.44 | A4:BB:6D:17:D2:BB | MP-20527 | 2021-04-20 |   |
| LT-PUR-0367 | Seattle HQ | Laptop | Purchasing | Windows 11 Pro | DHCP | 10.20.64.30 | B0:4F:13:AC:C1:93 | MP-24242 | 2023-06-16 |   |
| LT-FIN-0403 | Seattle HQ | Laptop | Finance | Windows 11 Pro | DHCP | 10.20.30.28 | A4:BB:6D:13:8D:B6 | MP-28106 | 2024-08-16 |   |
| LT-PUR-0371 | Seattle HQ | Laptop | Purchasing | Windows 11 Pro | DHCP | 10.20.64.26 | B0:4F:13:4A:52:2B | MP-22471 | 2021-06-24 |   |
| LT-ENG-0428 | Seattle HQ | Laptop | Engineering | Windows 11 Pro | DHCP | 10.20.64.51 | A4:BB:6D:5E:B1:29 | MP-22755 | 2025-01-07 |   |
| LT-LOG-0361 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.30.65 | B0:4F:13:5A:5E:68 | MP-24388 | 2025-06-06 |   |
| LT-LOG-0364 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.64.35 | 6C:2B:59:BC:C6:A8 | MP-28835 | 2025-09-11 |   |
| LT-LOG-0372 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.30.60 | 8C:47:BE:92:C1:48 | MP-23307 | 2022-07-24 |   |
| LT-LOG-0385 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.30.33 | 8C:47:BE:70:67:A2 | MP-28590 | 2024-06-24 |   |
| LT-LOG-0390 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.30.22 | B0:4F:13:05:C5:A6 | MP-24687 | 2024-05-07 |   |
| LT-LOG-0395 | Seattle HQ | Laptop | Logistics (evening desk) | Windows 11 Pro | DHCP | 10.20.64.49 | 8C:47:BE:86:7C:C8 | MP-25836 | 2023-02-08 |   |
| DUT-DC-01 | Dutch Harbor plant | Domain controller, DNS, DHCP |   | Windows Server 2019 | Static | 10.31.10.10 | A4:BB:6D:FC:4D:1D | MP-21783 | 2022-08-07 |   |
| DUT-LBL-01 | Dutch Harbor plant | Carton label server |   | Windows Server 2019 | Static | 10.31.10.25 | 6C:2B:59:F9:30:9E | MP-25643 | 2022-08-20 | Local admin shared with line supervisors, see audit action 25-31 |
| DUT-FS-01 | Dutch Harbor plant | File server |   | Windows Server 2019 | Static | 10.31.10.15 | 8C:47:BE:9B:CD:2E | MP-20141 | 2024-06-26 |   |
| DUT-REF-01 | Dutch Harbor plant | Refrigeration telemetry gateway |   | Vendor firmware | Static | 10.31.50.11 | A4:BB:6D:3D:02:28 | MP-21499 | 2021-07-26 |   |
| DUT-REF-02 | Dutch Harbor plant | Compressor room supervisory PC |   | Windows 10 IoT LTSC | Static | 10.31.50.12 | B0:4F:13:83:F8:8E | MP-23375 | 2024-03-14 |   |
| DUT-KIOSK-01 | Dutch Harbor plant | Tide and weather display, dock office |   | Vendor firmware | Static | 10.31.50.60 | D0:94:66:1A:3D:41 | MP-25557 | 2021-07-15 |   |
| DUT-PRN-01 | Dutch Harbor plant | Multifunction printer, plant office |   | Vendor firmware | Static | 10.31.50.71 | B0:4F:13:1A:01:18 | MP-26686 | 2021-03-06 | HP |
| DUT-PKG-01 | Dutch Harbor plant | Packaging line PC, line 1 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.111 | A4:BB:6D:F3:1E:D2 | MP-22586 | 2025-08-26 |   |
| DUT-PKG-02 | Dutch Harbor plant | Packaging line PC, line 2 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.120 | 6C:2B:59:5C:C9:E7 | MP-27881 | 2023-03-18 |   |
| DUT-PKG-03 | Dutch Harbor plant | Packaging line PC, line 3 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.123 | D0:94:66:0C:17:65 | MP-21793 | 2025-03-14 |   |
| DUT-PKG-04 | Dutch Harbor plant | Packaging line PC, line 4 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.114 | 6C:2B:59:C3:FB:4B | MP-20568 | 2023-04-10 | Mainboard replaced Aug 2025 |
| DUT-PKG-05 | Dutch Harbor plant | Packaging line PC, line 5 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.115 | B0:4F:13:B2:F4:48 | MP-26975 | 2022-01-24 |   |
| DUT-PKG-06 | Dutch Harbor plant | Packaging line PC, line 6 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.118 | 8C:47:BE:1C:14:76 | MP-28576 | 2024-09-05 |   |
| DUT-PKG-07 | Dutch Harbor plant | Packaging line PC, line 7 | Production | Windows 10 IoT LTSC | DHCP | 10.31.30.119 | A4:BB:6D:E5:8E:15 | MP-28474 | 2021-08-25 |   |

… (30 more rows in the original file)

## beacon\_check.py

[Open the file](inputs/beacon_check.py) · Python code, 1 KB

```
#!/usr/bin/env python3
"""beacon_check.py - look for regular connections in yesterday's conn.log
P. Castro, Feb 2026. Usage: beacon_check.py conn.log [conn.log ...] > tickets.txt
"""
import sys, gzip, ipaddress, statistics
from collections import defaultdict

ALLOW = "allowlist_current.txt"
MIN_CONNS = 20
MAX_CV = 0.25          # stdev / mean of the gaps

nets = []
for line in open(ALLOW):
    line = line.split("#")[0].strip()
    try:
        nets.append(ipaddress.ip_network(line))
    except ValueError:
        pass           # TODO names

def allowed(ip):
    a = ipaddress.ip_address(ip)
    return any(a in n for n in nets)

pairs = defaultdict(list)
for path in sys.argv[1:]:
    fh = gzip.open(path, "rt") if path.endswith(".gz") else open(path)
    for line in fh:
        if line.startswith("#"):
            continue
        f = line.rstrip("\n").split("\t")
        ts, src, dst, dport, state = float(f[0]), f[2], f[4], f[5], f[11]
        if state != "SF" or ipaddress.ip_address(dst).is_private:
            continue
        if not allowed(dst):
            pairs[(src, dst, dport)].append(ts)

n = 0
for (src, dst, dport), times in sorted(pairs.items()):
    if len(times) < MIN_CONNS:
        continue
    times.sort()
    gaps = [b - a for a, b in zip(times, times[1:])]
    mean = statistics.mean(gaps)
    if mean and statistics.pstdev(gaps) / mean < MAX_CV:
        n += 1
        print(f"TICKET {n}: {src} -> {dst}:{dport}  {len(times)} connections, every {mean:.0f}s")
```

## beacon\_detection\_requirements.docx

[Open the file](inputs/beacon_detection_requirements.docx) · Word document, 37 KB

#### Beacon detection: requirements

Marrowstone Pacific Seafoods, Information Security  
Owner: Kelly Le Version 1.3, 13 March 2026

##### 1. Purpose

Find machines on our networks that keep in touch with someone who has no business instructing them. It covers every route our sensors can see, and it reports to the Service Desk each morning. It is a detection tool only. Blocking, packet capture and incident response are somebody else's job.

##### 2. Where it runs

SEA-COL-01, the log collector. Python 3.10, standard library only, no internet access, 8 GB of memory. One unattended run a day at 06:00 Pacific. A run must finish within 10 minutes. It reads the logs as they are delivered; nobody prepares files for it.

##### 3. What it must do

1.  Raise an alert within 24 hours of a machine's first contact.

2.  Raise no more than three new alerts in one run and no more than twelve in a fortnight.

3.  Raise a given machine and channel once. Later runs may update it but not raise it again.

4.  Name the machine as the asset inventory does.

5.  Give the same result if a run is repeated.

6.  Keep thresholds and exceptions in a settings file, not in the code. The current allowlist may be used as a starting point.

7.  Come with tests another engineer can run without the live logs.

##### 4. What it must write

Three CSV files, UTF-8, times in UTC.

alerts.csv, one row for each machine and channel raised:

| Column                | Content                                                                                                                                 |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| alert_id              | Your numbering                                                                                                                          |
| raised_on             | Date of the 06:00 run that first raised it                                                                                              |
| machine               | Inventory hostname                                                                                                                      |
| addresses             | Every address the machine used for this contact                                                                                         |
| destination           | Name if there is one, otherwise address, with port or protocol                                                                          |
| first_seen, last_seen | First and last contact                                                                                                                  |
| contacts              | How many times the machine made contact over the period. For standing sessions, the number of sessions. For DNS, the number of lookups. |
| interval_s            | Typical seconds between contacts                                                                                                        |
| severity              | high, medium or low                                                                                                                     |
| why                   | One or two sentences the Service Desk can follow                                                                                        |
| check_first           | The first thing to check, and with whom                                                                                                 |

held_back.csv, one row for each channel the tool found to be repeated or standing and did not raise: machine or machines, destination, contacts, interval_s, reason, and where the reason comes from.

coverage.csv, one row for each stretch when the tool was working without logs it should have had: source, log type, from, to, and what could have been missed.

##### 5. Replay

Before we switch it on I want to see what it would have done. Replay the fourteen morning runs from 3 March to 16 March 2026 in order, each using only what had reached the collector when that run started. The delivery log has the arrival times. The three CSV files handed over are the state after the 16 March run.

## dhcp\_logs.zip

[Open the file](inputs/dhcp_logs.zip) · ZIP archive, 102 KB

```
DUT-DC-01/DhcpSrvLog-2026-03-01.log  (11,889 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-02.log  (11,886 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-03.log  (12,251 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-04.log  (11,881 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-05.log  (11,883 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-06.log  (11,888 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-07.log  (11,885 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-08.log  (11,317 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-09.log  (11,883 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-10.log  (12,139 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-11.log  (12,642 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-12.log  (12,130 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-13.log  (11,889 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-14.log  (11,886 bytes)
DUT-DC-01/DhcpSrvLog-2026-03-15.log  (11,883 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-01.log  (10,161 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-02.log  (10,164 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-03.log  (10,417 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-04.log  (10,416 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-05.log  (10,167 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-06.log  (10,164 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-07.log  (10,167 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-08.log  (9,453 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-09.log  (10,162 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-10.log  (10,166 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-11.log  (10,274 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-12.log  (10,161 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-13.log  (10,420 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-14.log  (10,275 bytes)
KOD-DC-01/DhcpSrvLog-2026-03-15.log  (10,421 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-01.log  (9,049 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-02.log  (22,392 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-03.log  (25,748 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-04.log  (23,217 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-05.log  (23,990 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-06.log  (25,813 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-07.log  (7,780 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-08.log  (7,532 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-09.log  (26,525 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-10.log  (26,148 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-11.log  (25,112 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-12.log  (25,080 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-13.log  (22,758 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-14.log  (9,760 bytes)
SEA-DC-01/DhcpSrvLog-2026-03-15.log  (8,488 bytes)
```

## log\_delivery.csv

[Open the file](inputs/log_delivery.csv) · CSV table, 16 KB

| received\_utc | source | file | bytes |
|---|---|---|---|
| 2026-03-02T09:45:13Z | SEA-DC-01 | SEA-DC-01/DhcpSrvLog-2026-03-01.log | 9049 |
| 2026-03-02T10:30:17Z | DUT-DC-01 | DUT-DC-01/DhcpSrvLog-2026-03-01.log | 11889 |
| 2026-03-02T10:43:17Z | KOD-DC-01 | KOD-DC-01/DhcpSrvLog-2026-03-01.log | 10161 |
| 2026-03-03T00:02:44Z | sea-core | sea-core/2026-03-02/ssl.log.gz | 57414 |
| 2026-03-03T00:04:18Z | dut-01 | dut-01/2026-03-02/ssl.log.gz | 11043 |
| 2026-03-03T00:04:42Z | dut-01 | dut-01/2026-03-02/conn.log.gz | 20255 |
| 2026-03-03T00:06:41Z | kod-01 | kod-01/2026-03-02/dns.log.gz | 9945 |
| 2026-03-03T00:11:01Z | sea-core | sea-core/2026-03-02/conn.log.gz | 80684 |
| 2026-03-03T00:11:38Z | dut-01 | dut-01/2026-03-02/dns.log.gz | 11252 |
| 2026-03-03T00:13:42Z | kod-01 | kod-01/2026-03-02/conn.log.gz | 14394 |
| 2026-03-03T00:14:07Z | kod-01 | kod-01/2026-03-02/ssl.log.gz | 9700 |
| 2026-03-03T00:14:12Z | sea-core | sea-core/2026-03-02/dns.log.gz | 47727 |
| 2026-03-03T00:16:40Z | fpw-01 | fpw-01/2026-03-02/ssl.log.gz | 6314 |
| 2026-03-03T00:26:58Z | fpw-01 | fpw-01/2026-03-02/conn.log.gz | 9681 |
| 2026-03-03T00:27:04Z | fah-01 | fah-01/2026-03-02/dns.log.gz | 5910 |
| 2026-03-03T00:30:31Z | fpw-01 | fpw-01/2026-03-02/dns.log.gz | 6146 |
| 2026-03-03T00:38:16Z | fah-01 | fah-01/2026-03-02/ssl.log.gz | 6182 |
| 2026-03-03T00:44:27Z | fah-01 | fah-01/2026-03-02/conn.log.gz | 9312 |
| 2026-03-03T09:37:41Z | SEA-DC-01 | SEA-DC-01/DhcpSrvLog-2026-03-02.log | 22392 |
| 2026-03-03T10:37:03Z | KOD-DC-01 | KOD-DC-01/DhcpSrvLog-2026-03-02.log | 10164 |
| 2026-03-03T10:43:47Z | DUT-DC-01 | DUT-DC-01/DhcpSrvLog-2026-03-02.log | 11886 |
| 2026-03-04T00:05:50Z | sea-core | sea-core/2026-03-03/conn.log.gz | 97185 |
| 2026-03-04T00:06:28Z | dut-01 | dut-01/2026-03-03/dns.log.gz | 12417 |
| 2026-03-04T00:08:48Z | kod-01 | kod-01/2026-03-03/ssl.log.gz | 10488 |
| 2026-03-04T00:09:23Z | sea-core | sea-core/2026-03-03/dns.log.gz | 57816 |
| 2026-03-04T00:09:50Z | dut-01 | dut-01/2026-03-03/ssl.log.gz | 11376 |
| 2026-03-04T00:10:38Z | sea-core | sea-core/2026-03-03/ssl.log.gz | 70671 |
| 2026-03-04T00:11:01Z | kod-01 | kod-01/2026-03-03/dns.log.gz | 10316 |
| 2026-03-04T00:11:34Z | kod-01 | kod-01/2026-03-03/conn.log.gz | 15668 |
| 2026-03-04T00:13:42Z | dut-01 | dut-01/2026-03-03/conn.log.gz | 20329 |
| 2026-03-04T00:14:33Z | fah-01 | fah-01/2026-03-03/dns.log.gz | 6387 |
| 2026-03-04T00:20:00Z | fpw-01 | fpw-01/2026-03-03/ssl.log.gz | 6489 |
| 2026-03-04T00:21:26Z | fah-01 | fah-01/2026-03-03/ssl.log.gz | 6239 |
| 2026-03-04T00:40:55Z | fah-01 | fah-01/2026-03-03/conn.log.gz | 9415 |
| 2026-03-04T00:41:40Z | fpw-01 | fpw-01/2026-03-03/conn.log.gz | 9487 |
| 2026-03-04T00:49:22Z | fpw-01 | fpw-01/2026-03-03/dns.log.gz | 6087 |
| 2026-03-04T09:43:27Z | SEA-DC-01 | SEA-DC-01/DhcpSrvLog-2026-03-03.log | 25748 |
| 2026-03-04T10:40:10Z | KOD-DC-01 | KOD-DC-01/DhcpSrvLog-2026-03-03.log | 10417 |
| 2026-03-04T10:42:15Z | DUT-DC-01 | DUT-DC-01/DhcpSrvLog-2026-03-03.log | 12251 |
| 2026-03-05T00:03:19Z | dut-01 | dut-01/2026-03-04/conn.log.gz | 21466 |
| 2026-03-05T00:03:24Z | kod-01 | kod-01/2026-03-04/dns.log.gz | 11266 |
| 2026-03-05T00:05:19Z | dut-01 | dut-01/2026-03-04/dns.log.gz | 13089 |
| 2026-03-05T00:09:48Z | dut-01 | dut-01/2026-03-04/ssl.log.gz | 11702 |
| 2026-03-05T00:09:56Z | sea-core | sea-core/2026-03-04/ssl.log.gz | 68818 |
| 2026-03-05T00:10:25Z | kod-01 | kod-01/2026-03-04/ssl.log.gz | 10882 |
| 2026-03-05T00:11:10Z | sea-core | sea-core/2026-03-04/conn.log.gz | 96415 |
| 2026-03-05T00:11:26Z | sea-core | sea-core/2026-03-04/dns.log.gz | 57073 |
| 2026-03-05T00:14:26Z | kod-01 | kod-01/2026-03-04/conn.log.gz | 15875 |
| 2026-03-05T00:21:45Z | fah-01 | fah-01/2026-03-04/ssl.log.gz | 6661 |
| 2026-03-05T00:21:52Z | fpw-01 | fpw-01/2026-03-04/ssl.log.gz | 5587 |
| 2026-03-05T00:22:05Z | fah-01 | fah-01/2026-03-04/conn.log.gz | 9427 |
| 2026-03-05T00:38:36Z | fpw-01 | fpw-01/2026-03-04/dns.log.gz | 5615 |
| 2026-03-05T00:40:45Z | fpw-01 | fpw-01/2026-03-04/conn.log.gz | 8356 |
| 2026-03-05T00:53:46Z | fah-01 | fah-01/2026-03-04/dns.log.gz | 6547 |
| 2026-03-05T09:46:24Z | SEA-DC-01 | SEA-DC-01/DhcpSrvLog-2026-03-04.log | 23217 |
| 2026-03-05T10:33:03Z | KOD-DC-01 | KOD-DC-01/DhcpSrvLog-2026-03-04.log | 10416 |
| 2026-03-05T10:38:38Z | DUT-DC-01 | DUT-DC-01/DhcpSrvLog-2026-03-04.log | 11881 |
| 2026-03-06T00:03:32Z | dut-01 | dut-01/2026-03-05/dns.log.gz | 11529 |
| 2026-03-06T00:09:30Z | sea-core | sea-core/2026-03-05/conn.log.gz | 93669 |

… (193 more rows in the original file)

## network\_and\_sensor\_notes.pdf

[Open the file](inputs/network_and_sensor_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Network and sensor notes, phase 1
Pedro Castro, Network Engineering. Revised 12 March 2026. Covers the machines and segments now behind a Zeek
sensor: 89 machines at five sites. The rest of the company follows in phase 2.
1. Layout
Dutch Harbor plant
10.31.0.0/16
sensor dut-01
Kodiak plant
10.32.0.0/16
sensor kod-01
Seattle HQ core
10.20.0.0/16
sensor sea-core
(inside the firewall)
HQ firewall
address translation
internet exit
SD-WAN
SD-WAN
F/T Admiralty Head
10.41.0.0/16
sensor fah-01
F/T Point Wilson
10.42.0.0/16
sensor fpw-01
Ship's satellite link
own internet exit
Ship's satellite link
own internet exit
2. Sites and sensors
Site
Segments
Sensor
What the sensor sees
Seattle HQ
10.20.10.0/24 servers; 10.20.30.0/24 wired
staff; 10.20.64.0/24 staff Wi-Fi;
10.20.80.0/24 facilities
sea-core
Core switch, inside the firewall: HQ traffic between
segments and to the internet, and plant traffic on its way
to HQ servers or the internet
Dutch Harbor plant
10.31.10.0/24 servers; 10.31.30.0/24 office
and packaging; 10.31.50.0/24 plant
systems
dut-01
Plant gateway: traffic between segments and off site
Kodiak plant
10.32.10.0/24 servers; 10.32.30.0/24
office, lab, packaging; 10.32.50.0/24 plant
systems
kod-01
Plant gateway: traffic between segments and off site
F/T Admiralty
Head
10.41.10.0/24, 10.41.20.0/24,
10.41.50.0/24
fah-01
Ship's gateway: between segments and to the internet
F/T Point Wilson
10.42.10.0/24, 10.42.20.0/24,
10.42.50.0/24
fpw-01
Ship's gateway: between segments and to the internet
The plants have no internet exit of their own. Everything off site goes over the SD-WAN to Seattle and out through the
HQ firewall, which does the address translation. Nothing is translated before that. The ships go straight out over their
own satellite links. Crew Wi-Fi is on a separate link with no sensor.
3. Names and addresses
Machines use the DNS server at their own site: SEA-DC-01, DUT-DC-01, KOD-DC-01, or the ship's server
(AH-SRV-01, PW-SRV-01). Those servers forward what they cannot answer to an outside resolver. Direct DNS to the
internet is blocked for everything else.

--- page 2 of 2 ---
Servers, plant systems, facilities equipment and everything aboard the ships have fixed addresses. Staff and packaging
PCs at HQ and the plants get theirs from DHCP on the site's domain controller (Windows Server). Staff laptops have a
wired and a Wi-Fi adapter. Each DHCP server's daily audit log is copied to the collector overnight, unchanged.
4. Logs at the collector
Sensors run Zeek 6.0 with the JA3 package. Each sensor closes its logs at 00:00 UTC, compresses them and sends
them in, one file a day for each of conn, ssl and dns. The path is sensor/date/log. Sensor clocks are on GPS or network
time and agree to within a few milliseconds.
To save satellite bandwidth the exporter drops some fields. The #fields line in each file is the reference. Port 53 traffic is
left out of conn.log because it is in dns.log. The other Zeek logs are not exported in phase 1.
Log
Fields kept
conn
ts, uid, id.orig_h, id.orig_p, id.resp_h, id.resp_p, proto, service, duration, orig_bytes, resp_bytes, conn_state, missed_bytes
ssl
ts, uid, version, server_name, established, ja3, validation_status
dns
ts, id.orig_h, id.orig_p, id.resp_h, id.resp_p, proto, query, qtype_name, rcode_name, answers, TTLs
log_delivery.csv is the collector's own receipt log, in UTC. If a ship holds its uploads the files arrive later under their
original dates.
```

## sensor\_logs.zip

[Open the file](inputs/sensor_logs.zip) · ZIP archive, 4.2 MB

```
dut-01/2026-03-02/conn.log.gz  (20,255 bytes)
dut-01/2026-03-02/dns.log.gz  (11,252 bytes)
dut-01/2026-03-02/ssl.log.gz  (11,043 bytes)
dut-01/2026-03-03/conn.log.gz  (20,329 bytes)
dut-01/2026-03-03/dns.log.gz  (12,417 bytes)
dut-01/2026-03-03/ssl.log.gz  (11,376 bytes)
dut-01/2026-03-04/conn.log.gz  (21,466 bytes)
dut-01/2026-03-04/dns.log.gz  (13,089 bytes)
dut-01/2026-03-04/ssl.log.gz  (11,702 bytes)
dut-01/2026-03-05/conn.log.gz  (19,820 bytes)
dut-01/2026-03-05/dns.log.gz  (11,529 bytes)
dut-01/2026-03-05/ssl.log.gz  (11,219 bytes)
dut-01/2026-03-06/conn.log.gz  (22,081 bytes)
dut-01/2026-03-06/dns.log.gz  (13,028 bytes)
dut-01/2026-03-06/ssl.log.gz  (12,443 bytes)
dut-01/2026-03-07/conn.log.gz  (19,002 bytes)
dut-01/2026-03-07/dns.log.gz  (10,225 bytes)
dut-01/2026-03-07/ssl.log.gz  (9,754 bytes)
dut-01/2026-03-08/conn.log.gz  (18,402 bytes)
dut-01/2026-03-08/dns.log.gz  (9,225 bytes)
dut-01/2026-03-08/ssl.log.gz  (8,546 bytes)
dut-01/2026-03-09/conn.log.gz  (19,634 bytes)
dut-01/2026-03-09/dns.log.gz  (11,292 bytes)
dut-01/2026-03-09/ssl.log.gz  (10,251 bytes)
dut-01/2026-03-10/conn.log.gz  (22,367 bytes)
dut-01/2026-03-10/dns.log.gz  (12,219 bytes)
dut-01/2026-03-10/ssl.log.gz  (12,583 bytes)
dut-01/2026-03-11/conn.log.gz  (23,711 bytes)
dut-01/2026-03-11/dns.log.gz  (12,296 bytes)
dut-01/2026-03-11/ssl.log.gz  (12,291 bytes)
dut-01/2026-03-12/conn.log.gz  (23,138 bytes)
dut-01/2026-03-12/dns.log.gz  (12,797 bytes)
dut-01/2026-03-12/ssl.log.gz  (12,774 bytes)
dut-01/2026-03-13/conn.log.gz  (21,067 bytes)
dut-01/2026-03-13/dns.log.gz  (12,522 bytes)
dut-01/2026-03-13/ssl.log.gz  (12,397 bytes)
dut-01/2026-03-14/conn.log.gz  (19,707 bytes)
dut-01/2026-03-14/dns.log.gz  (10,245 bytes)
dut-01/2026-03-14/ssl.log.gz  (9,133 bytes)
dut-01/2026-03-15/conn.log.gz  (19,071 bytes)
dut-01/2026-03-15/dns.log.gz  (9,137 bytes)
dut-01/2026-03-15/ssl.log.gz  (9,283 bytes)
fah-01/2026-03-02/conn.log.gz  (9,312 bytes)
fah-01/2026-03-02/dns.log.gz  (5,910 bytes)
fah-01/2026-03-02/ssl.log.gz  (6,182 bytes)
fah-01/2026-03-03/conn.log.gz  (9,415 bytes)
fah-01/2026-03-03/dns.log.gz  (6,387 bytes)
fah-01/2026-03-03/ssl.log.gz  (6,239 bytes)
fah-01/2026-03-04/conn.log.gz  (9,427 bytes)
fah-01/2026-03-04/dns.log.gz  (6,547 bytes)
fah-01/2026-03-04/ssl.log.gz  (6,661 bytes)
fah-01/2026-03-05/conn.log.gz  (8,551 bytes)
fah-01/2026-03-05/dns.log.gz  (5,629 bytes)
fah-01/2026-03-05/ssl.log.gz  (6,060 bytes)
fah-01/2026-03-06/conn.log.gz  (9,449 bytes)
fah-01/2026-03-06/dns.log.gz  (6,405 bytes)
fah-01/2026-03-06/ssl.log.gz  (6,514 bytes)
fah-01/2026-03-07/conn.log.gz  (8,524 bytes)
fah-01/2026-03-07/dns.log.gz  (5,083 bytes)
fah-01/2026-03-07/ssl.log.gz  (5,790 bytes)
fah-01/2026-03-08/conn.log.gz  (8,644 bytes)
fah-01/2026-03-08/dns.log.gz  (5,676 bytes)
fah-01/2026-03-08/ssl.log.gz  (5,734 bytes)
fah-01/2026-03-09/conn.log.gz  (8,881 bytes)
fah-01/2026-03-09/dns.log.gz  (5,807 bytes)
fah-01/2026-03-09/ssl.log.gz  (6,221 bytes)
fah-01/2026-03-10/conn.log.gz  (9,407 bytes)
fah-01/2026-03-10/dns.log.gz  (5,823 bytes)
fah-01/2026-03-10/ssl.log.gz  (6,351 bytes)
fah-01/2026-03-11/conn.log.gz  (11,898 bytes)
fah-01/2026-03-11/dns.log.gz  (7,992 bytes)
fah-01/2026-03-11/ssl.log.gz  (7,879 bytes)
fah-01/2026-03-12/conn.log.gz  (10,585 bytes)
fah-01/2026-03-12/dns.log.gz  (6,841 bytes)
fah-01/2026-03-12/ssl.log.gz  (7,079 bytes)
fah-01/2026-03-14/conn.log.gz  (11,333 bytes)
fah-01/2026-03-14/dns.log.gz  (7,493 bytes)
fah-01/2026-03-14/ssl.log.gz  (8,008 bytes)
fah-01/2026-03-15/conn.log.gz  (12,439 bytes)
fah-01/2026-03-15/dns.log.gz  (8,391 bytes)
fah-01/2026-03-15/ssl.log.gz  (8,803 bytes)
fpw-01/2026-03-02/conn.log.gz  (9,681 bytes)
fpw-01/2026-03-02/dns.log.gz  (6,146 bytes)
fpw-01/2026-03-02/ssl.log.gz  (6,314 bytes)
fpw-01/2026-03-03/conn.log.gz  (9,487 bytes)
fpw-01/2026-03-03/dns.log.gz  (6,087 bytes)
fpw-01/2026-03-03/ssl.log.gz  (6,489 bytes)
fpw-01/2026-03-04/conn.log.gz  (8,356 bytes)
fpw-01/2026-03-04/dns.log.gz  (5,615 bytes)
fpw-01/2026-03-04/ssl.log.gz  (5,587 bytes)
fpw-01/2026-03-05/conn.log.gz  (8,795 bytes)
fpw-01/2026-03-05/dns.log.gz  (9,453 bytes)
fpw-01/2026-03-05/ssl.log.gz  (6,194 bytes)
fpw-01/2026-03-06/conn.log.gz  (8,501 bytes)
fpw-01/2026-03-06/dns.log.gz  (10,816 bytes)
fpw-01/2026-03-06/ssl.log.gz  (5,690 bytes)
fpw-01/2026-03-07/conn.log.gz  (9,094 bytes)
fpw-01/2026-03-07/dns.log.gz  (11,228 bytes)
fpw-01/2026-03-07/ssl.log.gz  (6,242 bytes)
fpw-01/2026-03-08/conn.log.gz  (8,596 bytes)
fpw-01/2026-03-08/dns.log.gz  (11,225 bytes)
fpw-01/2026-03-08/ssl.log.gz  (5,851 bytes)
fpw-01/2026-03-09/conn.log.gz  (8,390 bytes)
fpw-01/2026-03-09/dns.log.gz  (11,746 bytes)
fpw-01/2026-03-09/ssl.log.gz  (5,849 bytes)
fpw-01/2026-03-10/conn.log.gz  (9,443 bytes)
fpw-01/2026-03-10/dns.log.gz  (11,703 bytes)
fpw-01/2026-03-10/ssl.log.gz  (6,494 bytes)
fpw-01/2026-03-11/conn.log.gz  (8,408 bytes)
fpw-01/2026-03-11/dns.log.gz  (11,016 bytes)
fpw-01/2026-03-11/ssl.log.gz  (5,907 bytes)
fpw-01/2026-03-12/conn.log.gz  (8,951 bytes)
fpw-01/2026-03-12/dns.log.gz  (11,116 bytes)
fpw-01/2026-03-12/ssl.log.gz  (5,977 bytes)
fpw-01/2026-03-13/conn.log.gz  (8,568 bytes)
fpw-01/2026-03-13/dns.log.gz  (11,283 bytes)
fpw-01/2026-03-13/ssl.log.gz  (6,111 bytes)
fpw-01/2026-03-14/conn.log.gz  (8,929 bytes)
fpw-01/2026-03-14/dns.log.gz  (11,115 bytes)
fpw-01/2026-03-14/ssl.log.gz  (6,512 bytes)
fpw-01/2026-03-15/conn.log.gz  (8,665 bytes)
fpw-01/2026-03-15/dns.log.gz  (10,968 bytes)
fpw-01/2026-03-15/ssl.log.gz  (5,984 bytes)
kod-01/2026-03-02/conn.log.gz  (14,394 bytes)
kod-01/2026-03-02/dns.log.gz  (9,945 bytes)
kod-01/2026-03-02/ssl.log.gz  (9,700 bytes)
kod-01/2026-03-03/conn.log.gz  (15,668 bytes)
kod-01/2026-03-03/dns.log.gz  (10,316 bytes)
kod-01/2026-03-03/ssl.log.gz  (10,488 bytes)
kod-01/2026-03-04/conn.log.gz  (15,875 bytes)
kod-01/2026-03-04/dns.log.gz  (11,266 bytes)
kod-01/2026-03-04/ssl.log.gz  (10,882 bytes)
kod-01/2026-03-05/conn.log.gz  (15,674 bytes)
kod-01/2026-03-05/dns.log.gz  (10,641 bytes)
kod-01/2026-03-05/ssl.log.gz  (10,782 bytes)
kod-01/2026-03-06/conn.log.gz  (14,007 bytes)
kod-01/2026-03-06/dns.log.gz  (9,893 bytes)
kod-01/2026-03-06/ssl.log.gz  (9,660 bytes)
kod-01/2026-03-07/conn.log.gz  (11,853 bytes)
kod-01/2026-03-07/dns.log.gz  (7,875 bytes)
kod-01/2026-03-07/ssl.log.gz  (6,684 bytes)
kod-01/2026-03-08/conn.log.gz  (10,349 bytes)
kod-01/2026-03-08/dns.log.gz  (6,873 bytes)
kod-01/2026-03-08/ssl.log.gz  (5,154 bytes)
kod-01/2026-03-09/conn.log.gz  (15,350 bytes)
kod-01/2026-03-09/dns.log.gz  (10,062 bytes)
kod-01/2026-03-09/ssl.log.gz  (10,646 bytes)
kod-01/2026-03-10/conn.log.gz  (15,626 bytes)
kod-01/2026-03-10/dns.log.gz  (11,022 bytes)
kod-01/2026-03-10/ssl.log.gz  (11,112 bytes)
kod-01/2026-03-11/conn.log.gz  (15,707 bytes)
kod-01/2026-03-11/dns.log.gz  (10,662 bytes)
kod-01/2026-03-11/ssl.log.gz  (10,093 bytes)
kod-01/2026-03-12/conn.log.gz  (14,758 bytes)
kod-01/2026-03-12/dns.log.gz  (10,760 bytes)
kod-01/2026-03-12/ssl.log.gz  (10,444 bytes)
kod-01/2026-03-13/conn.log.gz  (15,540 bytes)
kod-01/2026-03-13/dns.log.gz  (10,512 bytes)
kod-01/2026-03-13/ssl.log.gz  (10,152 bytes)
kod-01/2026-03-14/conn.log.gz  (10,940 bytes)
kod-01/2026-03-14/dns.log.gz  (6,212 bytes)
kod-01/2026-03-14/ssl.log.gz  (5,732 bytes)
kod-01/2026-03-15/conn.log.gz  (11,312 bytes)
kod-01/2026-03-15/dns.log.gz  (6,625 bytes)
kod-01/2026-03-15/ssl.log.gz  (5,377 bytes)
sea-core/2026-03-02/conn.log.gz  (80,684 bytes)
sea-core/2026-03-02/dns.log.gz  (47,727 bytes)
sea-core/2026-03-02/ssl.log.gz  (57,414 bytes)
sea-core/2026-03-03/conn.log.gz  (97,185 bytes)
sea-core/2026-03-03/dns.log.gz  (57,816 bytes)
sea-core/2026-03-03/ssl.log.gz  (70,671 bytes)
sea-core/2026-03-04/conn.log.gz  (96,415 bytes)
sea-core/2026-03-04/dns.log.gz  (57,073 bytes)
sea-core/2026-03-04/ssl.log.gz  (68,818 bytes)
sea-core/2026-03-05/conn.log.gz  (93,669 bytes)
sea-core/2026-03-05/dns.log.gz  (55,474 bytes)
sea-core/2026-03-05/ssl.log.gz  (66,550 bytes)

… (the rest is in the original file)
```

## service\_register.xlsx

[Open the file](inputs/service_register.xlsx) · Excel workbook, 11 KB

**Sheet: Services**

| Ref | Service | Owner | Machines | Destination | Port | Status | Last reviewed | Notes |
|---|---|---|---|---|---|---|---|---|
| SVC-003 | Microsoft 365 | IT Operations | All staff machines | \*.office.com, \*.office365.com, \*.microsoft.com | 443 | Live | 2025-10-14 |   |
| SVC-004 | Windows Update and telemetry | IT Operations | All Windows machines | \*.windowsupdate.com, \*.data.microsoft.com | 443 | Live | 2025-10-14 |   |
| SVC-006 | Network time | Network | SEA-DC-01, vessel servers, Linux servers | time.windows.com, ntp.ubuntu.com | 123/udp | Live | 2025-06-02 | Everything else takes time from its domain controller |
| SVC-007 | Sophos endpoint protection | Information Security | All Windows machines | \*.sophos.com, \*.sophosxl.net | 443, 53 | Live | 2025-11-20 |   |
| SVC-009 | Remote support (ScreenConnect cloud) | Service Desk | All Windows machines | instance h7q2mz | 443 | Live | 2025-09-08 | Unattended agent on every Windows machine. Outside vendors come in through our instance by invitation. |
| SVC-011 | Refrigeration telemetry (Frostline Controls) | Plant Engineering | DUT-REF-01, KOD-REF-02, AH-REF-01, PW-REF-01 | ingest.frostlinecontrols.com | 8883 | Live | 2025-11-18 | Moved to this address 17 Nov 2025 (CHG-25-1102). Before that 185.243.71.12. Frostline handed the old address block back to its hosting company at the move. |
| SVC-012 | Crew welfare Wi-Fi | Fleet Operations | Personal devices | Any | Any | Live | 2025-12-30 | Separate link. Not on these sensors. |
| SVC-014 | Carton label printing | Production | DUT-LBL-01, DUT-PKG-01 to -08 | Internal | 9100 | Live | 2025-04-22 | Line PCs send label jobs to DUT-LBL-01. Templates come from DUT-FS-01. |
| SVC-016 | Door access control (Brivo) | Facilities | SEA-BADGE-01 | api.brivo.com | 443 | Live | 2025-08-11 | Contact Albert Spencer |
| SVC-017 | Cameras (Verkada) | Facilities | SEA-CAM-01, SEA-CAM-02 | \*.verkada.com | 443 | Live | 2025-08-11 |   |
| SVC-018 | Signage | Communications | SEA-SIGN-01 | d2p9q1r7w5ys3c.cloudfront.net | 443 | Live | 2026-02-19 | Supplier publishes content from this one distribution |
| SVC-019 | Meeting rooms (Zoom Rooms) | IT Operations | SEA-CONF-03 | zrc.zoom.us | 443 | Live | 2025-07-01 |   |
| SVC-021 | Offsite backup | IT Operations | SEA-BKP-01 | s3.us-west-1.wasabisys.com | 443 | Live | 2025-12-03 | Nightly, 22:30 |
| SVC-022 | Monitoring | IT Operations | SEA-MON-01 | www and vpn.marrowstonepacific.com, status.netsuite.com, HQ servers on 5986 | 443, 5986 | Live | 2025-12-03 |   |
| SVC-024 | Mail filtering | Information Security | SEA-MX-01 | zen.spamhaus.org | 53 | Live | 2025-11-20 |   |
| SVC-026 | State catch reporting (eLandings) | Fleet Operations | AH-BRG-01, PW-BRG-01 | elandings.alaska.gov | 443 | Live | 2026-01-12 | Sends hourly in season |
| SVC-028 | SQL Monitor licence | IT Operations | SEA-SQL-01 | licensing.red-gate.com | 443 | Live | 2025-05-19 |   |
| SVC-029 | Tide display | Dock office | DUT-KIOSK-01 | api.tidesandcurrents.noaa.gov | 443 | Live | 2024-09-30 |   |
| SVC-031 | NetSuite | Finance | All staff machines | \*.netsuite.com | 443 | Live | 2025-10-14 |   |
| SVC-032 | Expenses (Concur) | Finance | All staff machines | \*.concursolutions.com | 443 | Live | 2025-10-14 |   |
| SVC-033 | DocuSign | Legal | All staff machines | \*.docusign.net | 443 | Live | 2025-10-14 |   |
| SVC-035 | Adobe Creative Cloud | Marketing | Marketing laptops |   | 443 | Live | 2024-11-05 | Four named licences |
| SVC-038 | Lab system (Tarn Bay LIMS) | Quality | KOD-QA-02, KOD-QA-03 | Internal, KOD-DC-01 | 445 | Live | 2025-03-17 | Vendor patches twice a year. Contact Lorraine Wagner |
| SVC-040 | Plant SMS gateway | Plant Engineering | DUT-FS-01 | Serial modem |   | Live | 2026-02-25 | Back in service 24 Feb 2026 |

**Sheet: Changes since Nov 2025**

| Ref | Raised | Change | Machines | Requested by | Status | Closed | Notes |
|---|---|---|---|---|---|---|---|
| CHG-25-1088 | 2025-11-03 | Replace UPS batteries, HQ server room | SEA server room | Albert Spencer | Closed | 2025-11-06 |   |
| CHG-25-1102 | 2025-11-10 | Move Frostline telemetry to new ingest address; fit KOD-REF-02 | DUT-REF-01, KOD-REF-01, KOD-REF-02, AH-REF-01, PW-REF-01 | Joe Sanchez | Closed | 2025-11-18 | KOD-REF-01 not reconfigured, replaced |
| CHG-25-1117 | 2025-11-19 | Remove old Frostline entries from firewall and allowlist | Firewall, allowlist | Pedro Castro | Deferred |   | Pick up after A season |
| CHG-25-1131 | 2025-11-24 | Upgrade Zeek on all sensors to 6.0 LTS | Sensors | Pedro Castro | Closed | 2025-12-02 |   |
| CHG-25-1146 | 2025-12-01 | Rotate Wasabi backup keys | SEA-BKP-01 | IT Operations | Closed | 2025-12-03 |   |
| CHG-25-1160 | 2025-12-09 | New SD-WAN boxes, Kodiak | KOD network | Pedro Castro | Closed | 2025-12-11 |   |
| CHG-25-1177 | 2025-12-17 | Crew Wi-Fi onto separate satellite plan | AH, PW | Pedro Castro | Closed | 2025-12-30 |   |
| CHG-26-0009 | 2026-01-05 | A season readiness: image vessel PCs | AH-\*, PW-\* | IT Operations | Closed | 2026-01-14 |   |
| CHG-26-0021 | 2026-01-08 | Add packaging line 8 | DUT-PKG-08 | Angela Meyer | Closed | 2026-01-13 |   |
| CHG-26-0034 | 2026-01-13 | eLandings client update on bridge PCs | AH-BRG-01, PW-BRG-01 | Fleet Operations | Closed | 2026-01-15 |   |
| CHG-26-0052 | 2026-01-22 | Temporary: send compressor alarms from DUT-REF-02 to the on-call phone by Telegram bot while the SMS gateway is down | DUT-REF-02 | Joe Sanchez | Expired |   | Approved by Angela Meyer to 28 Feb 2026. Closing check not recorded. |
| CHG-26-0060 | 2026-01-26 | Replace core switch fans | SEA core | Pedro Castro | Closed | 2026-01-28 |   |
| CHG-26-0071 | 2026-02-02 | Finance laptops: BIOS update | LT-FIN-\* | IT Operations | Closed | 2026-02-09 |   |
| CHG-26-0078 | 2026-02-04 | Door controller firmware, HQ floors 2 to 5 | SEA-BADGE-01 | Albert Spencer | Closed | 2026-02-06 | Done on site by supplier |
| CHG-26-0085 | 2026-02-10 | Signage: allow content delivery network | SEA-SIGN-01, allowlist | Communications | Closed | 2026-02-17 | Wildcard used to save time |
| CHG-26-0093 | 2026-02-12 | Printer lease swap, 2nd floor | SEA-PRN-02 | IT Operations | Closed | 2026-02-13 |   |
| CHG-26-0101 | 2026-02-17 | SMS gateway: replace modem | DUT-FS-01 | Angela Meyer | Closed | 2026-02-24 | Alarm texts tested to on-call phone |
| CHG-26-0108 | 2026-02-18 | DHCP scopes: shorten Wi-Fi lease | SEA-DC-01 | Pedro Castro | Closed | 2026-02-19 |   |
| CHG-26-0114 | 2026-02-23 | Beacon script onto monitoring server, daily run | SEA-MON-01 | Pedro Castro | Backed out | 2026-02-27 | Switched off at Service Desk request |
| CHG-26-0122 | 2026-02-25 | SQL Server cumulative update | SEA-SQL-01 | IT Operations | Closed | 2026-03-01 |   |
| CHG-26-0130 | 2026-02-27 | LIMS patch by Tarn Bay, remote, by invitation to our ScreenConnect | KOD-QA-02, KOD-QA-03 | Lorraine Wagner | Closed | 2026-03-05 | Window 5 Mar, 13:00 to 15:00 Kodiak time. Vendor confirmed finished 14:20. |
| CHG-26-0137 | 2026-03-03 | Fuel and hull performance pilot (Hullwise agent) | AH-BRG-01, SEA-OPS-03 | Fleet Operations | In progress |   | Agents on 10 Mar, telemetry.hullwise.io, every 20 minutes. Runs to 30 Apr. |
| CHG-26-0141 | 2026-03-09 | Swap packaging PCs between lines 4 and 7 stands | DUT-PKG-04, DUT-PKG-07 | Angela Meyer | Closed | 2026-03-11 | Names unchanged |
| CHG-26-0146 | 2026-03-11 | Sensor disk clean-up, HQ | Sea-core sensor | Pedro Castro | Closed | 2026-03-12 | Disk reached 100 per cent on 11 Mar |
| CHG-26-0149 | 2026-03-13 | Move Finance to new VLAN | LT-FIN-\* | Pedro Castro | Planned |   | April |
