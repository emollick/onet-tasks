# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halvorsen\_EAM\_9.2\_System\_Requirements\_RevC.pdf

[Open the file](inputs/Halvorsen_EAM_9.2_System_Requirements_RevC.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Halvorsen Systems, Inc.   HS-EAM92-SRG Rev C   February 2026
Page 1
Halvorsen EAM 9.2
System Requirements and Sizing Guide
Document
Revision
Applies to
Date
HS-EAM92-SRG
C
EAM 9.2.0 to 9.2.4, customer hosted
February 16, 2026
This guide lists the hardware and software needed to run Halvorsen EAM 9.2 on servers you host. Customers
moving from 8.1 should read section 9 first. The Windows handheld client and the 8.1 desktop client are not
part of 9.2.
1. Components
Component
What it does
Runs on
Application server
Web client, mobile sync, label service
Windows Server, IIS
Report and integration server
Scheduled reports, interfaces, document store
Windows Server, IIS
Database server
All EAM data
Windows Server, SQL Server
Web client
Work orders, parts, purchasing, shop terminals
Browser on Windows 11
Schedule Board
Drag and drop planning for planners and reliability
staff
Installed application on
Windows 11
EAM Mobile
Field work orders, parts issue, counts
Android handheld
2. Server software
Item
Supported
Not supported
Operating system
Windows Server 2022 or 2025, Standard or Datacenter
Windows Server 2019 and earlier
Database
SQL Server 2019 or 2022, Standard or Enterprise.
Developer Edition for test only
SQL Server 2017 and earlier.
Express
Runtime
ASP.NET Core 8 hosting bundle, installed by EAM setup
Sign-in
SAML 2.0 or OpenID Connect. Microsoft Entra ID is tested
Local EAM passwords, except the
admin account
Certificate
TLS 1.2 or 1.3, public or internal CA
Self-signed in production
Load balancer
Needed with two or more application servers. Cookie
persistence, HTTPS health check at /health
DNS round robin
Physical and virtual servers are both supported. Do not place the database and application roles on the same
production server. License SQL Server for every virtual core given to the production database server.

--- page 2 of 4 ---
Halvorsen Systems, Inc.   HS-EAM92-SRG Rev C   February 2026
Page 2
3. Server sizing
3.1 Count peak sessions
Count the sessions open at the same time on the busiest shift, using the table below. Spare handhelds and
classroom PCs used with the test system are not counted.
Open on the busiest shift
Sessions each
Schedule Board user
2
Web client user at an office PC
1
Shop terminal
1
Handheld in use
1
3.2 Pick a size
Size
Peak sessions
Application servers
Report and integration
server
Database server
Small
up to 75
1 x 4 vCPU, 16 GB
1 x 2 vCPU, 8 GB
4 vCPU, 32 GB
Medium
76 to 200
2 x 4 vCPU, 16 GB
1 x 4 vCPU, 16 GB
8 vCPU, 64 GB
Large
201 to 400
3 x 8 vCPU, 32 GB
1 x 8 vCPU, 32 GB
16 vCPU, 128 GB
Over 400
Contact Halvorsen
One test system is recommended at every size: a single server with all roles, 4 vCPU and 32 GB.
3.3 Disk
Disk
Size
System disk, every server
120 GB
Database data volume
Current 8.1 database x 1.35 for the 9.2 conversion, plus three years of growth
at your present yearly rate in GB. Round up to the next 50 GB
Database log volume
25% of the data volume. Round up to the next 50 GB
Database tempdb volume
15% of the data volume. Round up to the next 50 GB
Document store, on the report and
integration server
Current document folder plus three years of growth. Round up to the next 50
GB
Test server
System disk plus a second disk the size of the production data volume. Test
log and tempdb share that disk

--- page 3 of 4 ---
Halvorsen Systems, Inc.   HS-EAM92-SRG Rev C   February 2026
Page 3
4. PCs
Web client and shop terminals
Schedule Board
Windows
Windows 11 version 24H2 or later, 64-bit
Windows 11 version 24H2 or later, 64-bit
Processor
Any on the Microsoft list for Windows 11
Same, 4 cores or more
Memory
8 GB
16 GB
Free disk
2 GB
20 GB
Display
One, 1920x1080
Two, 1920x1080
Browser
Edge or Chrome, current version
Edge WebView2, included in Windows 11
Windows 10 is not supported, with or without Extended Security Updates. PCs that run only the web client
need no EAM software installed.
5. Handhelds
Item
Requirement
Operating system
Android 13 or later
Memory and storage
4 GB and 32 GB
Scanner
Built-in 2D imager. Camera scanning is for occasional use only
Management
Any MDM that can push an APK and a managed configuration
Tested models
Zebra TC53, TC58, TC73, TC78, MC9400. Honeywell CT47, CK67
Not supported
Windows Mobile, Windows CE and Windows Embedded Handheld devices. Zebra TC70,
TC70x, TC75 and TC75x, which cannot be updated to Android 13
6. Label printers
The 9.2 label service sends ZPL II straight to the printer over the network on TCP port 9100. Each printer
needs ZPL II and its own wired or Wi-Fi network connection. EPL printers, and printers cabled to a PC by USB,
serial or parallel, do not work with 9.2. A printer that understands ZPL II can be kept if a network card can be
fitted. 203 and 300 dpi are supported.
7. User licenses
All licenses are for named users. Every person who signs in on any shift needs one. Each person needs only
the highest type they use. Test systems and devices need no license.
Type
Covers
Converts from 8.1
Planner
Schedule Board and everything below
Professional, one for one
Standard
Web client at an office PC: supervisors, clerks, buyers, leads,
analysts, managers
Standard, one for one
Shop
Shop terminals, counter terminals and EAM Mobile
Shop, one for one. Added in packs
of 10

--- page 4 of 4 ---
Halvorsen Systems, Inc.   HS-EAM92-SRG Rev C   February 2026
Page 4
8. Network ports
From
To
Port
PCs and handhelds
Load balancer, application servers
TCP 443
Application and report servers
Database server
TCP 1433
Application servers
Label printers
TCP 9100
Application servers
Entra ID, outbound
TCP 443
Schedule Board
Application servers
TCP 443
9. Moving from 8.1
Direct upgrade is supported from 8.1 SP2 or later. Build 9.2 on new servers and restore a copy of the 8.1
database to them. An in-place upgrade of 8.1 servers is not supported. The 8.1 servers can be kept for lookup
after go-live.
8.1 item
In 9.2
Desktop client
Replaced by the web client. Remove after go-live
Windows handheld client
Replaced by EAM Mobile on Android
Label templates, EPL
Must be redrawn in ZPL. Halvorsen supplies standard part, bin and
component tags
Reports
Carried over. Custom reports should be tested
```

## IT\_catalog\_and\_license\_position\_2026-04.xlsx

[Open the file](inputs/IT_catalog_and_license_position_2026-04.xlsx) · Excel workbook, 9 KB

**Sheet: Catalog**

| Tortolita Copper IT catalog and price list |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Effective April 1, 2026. Purchasing, R. Simpson. Prices before tax and freight. |   |   |   |   |   |   |
| Item no. | Description | Category | Unit price | Lead time, weeks | On hand, Tucson (not allocated) | Notes |
| IT-1010 | Standard desktop: Dell Pro Slim, Core Ultra 5, 16 GB, 512 GB SSD, Windows 11 | PC | 985 | 6 | 3 | Keyboard and mouse included. No monitor |
| IT-1020 | Shop micro PC: Dell Pro Micro, Core Ultra 5, 16 GB, 256 GB SSD, Windows 11 | PC | 870 | 6 | 4 | For shop terminals. Fits existing and new enclosures |
| IT-1030 | Performance workstation: Dell Pro Max Tower, Core Ultra 9, 64 GB, 1 TB, 8 GB GPU | PC | 3140 | 8 | 1 | Geology and survey |
| IT-1110 | Standard laptop: Dell Pro 14 Plus, Core Ultra 5, 16 GB, 512 GB SSD, Windows 11 | PC | 1395 | 6 | 0 | Works with the docks already issued |
| IT-1120 | Rugged laptop: Dell Pro Rugged 14, 16 GB, 512 GB SSD | PC | 2980 | 9 | 0 |   |
| IT-1210 | Monitor, 24 inch, 1920x1080, with cables | PC accessory | 158 | 3 | 6 |   |
| IT-1220 | Monitor, 27 inch, 2560x1440, with cables | PC accessory | 264 | 3 | 2 | Engineering only |
| IT-1230 | USB-C dock | PC accessory | 189 | 3 | 5 |   |
| IT-1310 | Memory, 8 GB DDR4-3200 DIMM | PC part | 74 | 2 | 0 | Desktop SFF and tower |
| IT-1311 | Memory, 8 GB DDR4-3200 SODIMM | PC part | 76 | 2 | 0 | Laptop and Micro |
| IT-1312 | Memory, 16 GB DDR5-5600 DIMM | PC part | 162 | 2 | 0 | Desktop SFF and tower |
| IT-1410 | Shop enclosure kit: sealed cabinet, 24 inch monitor, sealed keyboard, badge reader | PC accessory | 1260 | 5 | 0 | PC not included |
| IT-2010 | Zebra TC73 handheld, Android 13, 4 GB / 64 GB, 2D imager, battery, Wi-Fi | Handheld | 1485 | 8 | 5 |   |
| IT-2011 | Zebra TC78 handheld, Android 13, 8 GB / 128 GB, 2D imager, battery, cellular | Handheld | 1790 | 8 | 0 | Needs a data plan |
| IT-2012 | Zebra MC9400 handheld, Android 13, pistol grip, long range imager | Handheld | 2360 | 10 | 0 |   |
| IT-2020 | 5-slot charge cradle for TC73 / TC78, with power supply | Handheld accessory | 465 | 6 | 0 |   |
| IT-2021 | Spare battery for TC73 / TC78 | Handheld accessory | 88 | 4 | 10 |   |
| IT-3010 | Zebra ZT411 label printer, 203 dpi, Ethernet, ZPL II | Label printer | 1680 | 5 | 0 | Warehouse volume |
| IT-3020 | Zebra ZD621t desktop label printer, 203 dpi, Ethernet, ZPL II | Label printer | 715 | 4 | 1 | Shop tags, up to 4 inch |
| IT-3030 | Internal Ethernet card for Zebra ZT230 | Label printer part | 298 | 4 | 0 | User installed |
| IT-3040 | Zebra ZQ630 belt printer, Wi-Fi, ZPL II | Label printer | 1140 | 6 | 0 |   |
| IT-4010 | Server memory kit for R650: 16 x 32 GB DDR4-3200 RDIMM (512 GB) | Server part | 5480 | 4 | 0 | One kit per host |
| IT-4020 | Server: PowerEdge R660, 2 x 16 core, 1 TB, matched to site clusters | Server | 27900 | 10 | 0 | VMware and Windows Server cores not included |
| IT-4030 | PowerStore 500T expansion, 6 x 3.84 TB NVMe | Storage | 31200 | 10 | 0 | About 15 TB usable |
| IT-5010 | SQL Server 2022 Standard, 2-core license pack with Software Assurance | Software | 4950 | 1 | 0 |   |
| IT-5020 | Windows Server 2025 Datacenter, 16-core license with Software Assurance | Software | 7850 | 1 | 0 |   |
| IT-5030 | VMware vSphere Foundation, per core, 1 year | Software | 190 | 2 | 0 | 16 core minimum per CPU |
| IT-5110 | Halvorsen EAM 9.2 Planner user | Software | 2400 | 2 | 0 | First year support included |
| IT-5120 | Halvorsen EAM 9.2 Standard user | Software | 1150 | 2 | 0 | First year support included |
| IT-5130 | Halvorsen EAM 9.2 Shop user, pack of 10 | Software | 3200 | 2 | 0 | First year support included. Sold in packs only |

**Sheet: License position**

| Software license position |   |   |   |   |   |
|---|---|---|---|---|---|
| As of April 1, 2026 |   |   |   |   |   |
| Product | Held for | Counted by | Owned | Assigned | Notes |
| Halvorsen EAM 8.1 Professional user | Mescal Ridge | named user | 9 | 9 | On support. Converts to 9.2 |
| Halvorsen EAM 8.1 Standard user | Mescal Ridge | named user | 34 | 34 | On support. Converts to 9.2 |
| Halvorsen EAM 8.1 Shop user | Mescal Ridge | named user | 215 | 209 | On support. Converts to 9.2 |
| SQL Server 2022 Standard with Software Assurance | Company | core | 64 | 60 | Includes 4 cores on MRM-EAMDB. These stay assigned while 8.1 is kept |
| Windows Server Datacenter with Software Assurance | Mescal Ridge | core | 96 | 96 | All cores in MRM-CL01. Unlimited Windows VMs on those hosts, any version |
| VMware vSphere Foundation | Mescal Ridge | core | 96 | 96 | All cores in MRM-CL01 |
| Veeam Data Platform | Company | VM | 420 | 396 | One per VM backed up |
| SOTI MobiControl | Company | device | 1500 | 1212 | Android handhelds |
| Microsoft 365 E3 | Company | user | 3350 | 3192 | All office staff. Includes Windows 11 Enterprise, Entra ID P1, Windows Server CAL rights |
| Microsoft 365 F3 | Company | user | 3900 | 3644 | All shop, field and warehouse staff. Includes Windows 11 Enterprise on shared PCs, Entra ID P1, Windows Server CAL rights |
| F5 BIG-IP load balancer | Mescal Ridge | appliance pair | 1 | 1 | Room for new services |
| Internal certificate authority | Company |   |   |   | Server certificates at no charge |

## MRM\_EAM\_headcount\_by\_crew.xlsx

[Open the file](inputs/MRM_EAM_headcount_by_crew.xlsx) · Excel workbook, 8 KB

**Sheet: Headcount**

| Mescal Ridge EAM users by area, role and crew |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Approved positions from HR, April 1, 2026. W. Williamson |   |   |   |   |   |   |   |   |   |
| Area | Role | How they will use EAM 9.2 | Day staff | A crew | B crew | C crew | D crew | Total people | Comment |
| Planning &amp; Reliability | Planner | Schedule Board | 9 | 0 | 0 | 0 | 0 | 9 | Includes 2 new positions starting June 15 |
| Planning &amp; Reliability | Reliability engineer | Schedule Board | 4 | 0 | 0 | 0 | 0 | 4 |   |
| Planning &amp; Reliability | Maintenance clerk | Web, own PC | 3 | 0 | 0 | 0 | 0 | 3 |   |
| Planning &amp; Reliability | Superintendent | Web, own PC | 3 | 0 | 0 | 0 | 0 | 3 |   |
| Truck Shop | Supervisor | Web, office PC | 2 | 1 | 1 | 1 | 1 | 6 |   |
| Truck Shop | Mechanic | Shop terminal | 12 | 16 | 15 | 17 | 16 | 76 |   |
| Shovel &amp; Drill | Supervisor | Web, office PC | 1 | 1 | 1 | 1 | 1 | 5 |   |
| Shovel &amp; Drill | Field mechanic | Handheld | 4 | 9 | 8 | 9 | 10 | 40 |   |
| Crusher &amp; Conveyor | Supervisor | Web, office PC | 1 | 1 | 1 | 1 | 1 | 5 |   |
| Crusher &amp; Conveyor | Mechanic | Shop terminal | 8 | 7 | 8 | 7 | 7 | 37 |   |
| Electrical Shop | Supervisor | Web, office PC | 1 | 1 | 1 | 1 | 1 | 5 |   |
| Electrical Shop | Electrician, shop | Shop terminal | 6 | 5 | 5 | 6 | 5 | 27 |   |
| Electrical Shop | Electrician, field | Handheld | 2 | 3 | 3 | 3 | 3 | 14 |   |
| Light Vehicle &amp; Tire | Supervisor | Web, office PC | 1 | 0 | 0 | 0 | 0 | 1 |   |
| Light Vehicle &amp; Tire | Mechanic / tire tech | Shop terminal | 10 | 3 | 3 | 3 | 3 | 22 | Crews are tire techs |
| Main Warehouse | Warehouse lead | Web, office PC | 2 | 1 | 1 | 1 | 1 | 6 |   |
| Main Warehouse | Buyer / expediter | Web, own PC | 4 | 0 | 0 | 0 | 0 | 4 |   |
| Main Warehouse | Inventory analyst | Web, own PC | 3 | 0 | 0 | 0 | 0 | 3 |   |
| Main Warehouse | Storeroom attendant | Handheld | 8 | 5 | 4 | 5 | 5 | 27 | Also use counter terminals |
| Reagent Yard | Yard attendant | Handheld | 4 | 1 | 1 | 1 | 1 | 8 |   |
| Total |   |   | 88 | 54 | 52 | 56 | 55 | 305 |   |
| Day staff work days Monday to Thursday. A to D crews rotate on 12-hour shifts, one crew on days and one on nights. |   |   |   |   |   |   |   |   |   |

## MRM\_PC\_inventory\_2026-04-06.csv

[Open the file](inputs/MRM_PC_inventory_2026-04-06.csv) · CSV table, 14 KB

| Asset Tag | Hostname | Area | Use | Model | Processor | RAM GB | RAM Type | RAM Slots Free | TPM | Disk GB | Disk Free GB | OS | Purchase Date | Monitors | Last Check-in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC23321 | MRM-PL-PC01 | Planning &amp; Reliability | Planner | OptiPlex 7010 SFF Plus | Intel Core i5-13500 | 16 | DDR5 DIMM | 1 | 2.0 | 512 | 188 | Windows 11 Enterprise 24H2 | 2023-09-18 | 2 x 1920x1080 | 2026-04-06 |
| TC23718 | MRM-PL-PC02 | Planning &amp; Reliability | Planner | OptiPlex 7010 SFF Plus | Intel Core i5-13500 | 16 | DDR5 DIMM | 1 | 2.0 | 512 | 218 | Windows 11 Enterprise 24H2 | 2023-09-18 | 2 x 1920x1080 | 2026-04-06 |
| TC21512 | MRM-PL-PC03 | Planning &amp; Reliability | Planner | OptiPlex 5090 SFF | Intel Core i5-11500 | 8 | DDR4 DIMM | 1 | 2.0 | 512 | 356 | Windows 10 Enterprise 22H2 | 2021-12-06 | 2 x 1920x1080 | 2026-04-02 |
| TC21111 | MRM-PL-PC04 | Planning &amp; Reliability | Planner | OptiPlex 5090 SFF | Intel Core i5-11500 | 8 | DDR4 DIMM | 1 | 2.0 | 512 | 312 | Windows 10 Enterprise 22H2 | 2021-12-06 | 1 x 1920x1080 | 2026-04-03 |
| TC20638 | MRM-PL-PC05 | Planning &amp; Reliability | Planner | OptiPlex 5080 SFF | Intel Core i5-10500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 160 | Windows 10 Enterprise 22H2 | 2020-10-12 | 1 x 1920x1080 | 2026-04-02 |
| TC18225 | MRM-PL-PC06 | Planning &amp; Reliability | Planner | OptiPlex 7060 SFF | Intel Core i7-8700 | 16 | DDR4 DIMM | 2 | 2.0 | 512 | 310 | Windows 10 Enterprise 22H2 | 2018-11-05 | 2 x 1920x1080 | 2026-04-06 |
| TC17179 | MRM-PL-PC07 | Planning &amp; Reliability | Planner | OptiPlex 5050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 169 | Windows 10 Enterprise 22H2 | 2017-08-21 | 1 x 1920x1080 | 2026-04-05 |
| TC23646 | MRM-PL-PC08 | Planning &amp; Reliability | Reliability engineer | Latitude 5440 | Intel Core i5-1345U | 16 | DDR4 SODIMM | 0 | 2.0 | 512 | 306 | Windows 11 Enterprise 23H2 | 2023-10-30 | Dock, 2 x 1920x1080 | 2026-04-03 |
| TC22390 | MRM-PL-PC09 | Planning &amp; Reliability | Reliability engineer | Latitude 5420 | Intel Core i5-1145G7 | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 157 | Windows 10 Enterprise 22H2 | 2022-02-14 | Dock, 2 x 1920x1080 | 2026-04-05 |
| TC21145 | MRM-PL-PC10 | Planning &amp; Reliability | Reliability engineer | Latitude 7420 | Intel Core i5-1145G7 | 8 | LPDDR4x soldered | 0 | 2.0 | 256 | 96 | Windows 10 Enterprise 22H2 | 2021-12-13 | Dock, 2 x 1920x1080 | 2026-04-02 |
| TC18704 | MRM-PL-PC11 | Planning &amp; Reliability | Reliability engineer | Latitude 5490 | Intel Core i5-8350U | 16 | DDR4 SODIMM | 0 | 2.0 | 256 | 129 | Windows 10 Enterprise 22H2 | 2018-09-24 | Dock, 2 x 1920x1080 | 2026-04-06 |
| TC19660 | MRM-PL-PC12 | Planning &amp; Reliability | Maintenance clerk | OptiPlex 3060 SFF | Intel Core i5-8500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 104 | Windows 10 Enterprise 22H2 | 2019-02-11 | 1 x 1920x1080 | 2026-04-06 |
| TC17202 | MRM-PL-PC13 | Planning &amp; Reliability | Maintenance clerk | OptiPlex 5050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 154 | Windows 10 Enterprise 22H2 | 2017-08-21 | 1 x 1920x1080 | 2026-04-02 |
| TC23634 | MRM-PL-PC14 | Planning &amp; Reliability | Maintenance clerk | OptiPlex 7010 SFF Plus | Intel Core i5-13500 | 16 | DDR5 DIMM | 1 | 2.0 | 512 | 210 | Windows 11 Enterprise 24H2 | 2023-09-18 | 1 x 1920x1080 | 2026-04-05 |
| TC23361 | MRM-PL-PC15 | Planning &amp; Reliability | Superintendent | Latitude 5440 | Intel Core i5-1345U | 16 | DDR4 SODIMM | 0 | 2.0 | 512 | 202 | Windows 11 Enterprise 24H2 | 2023-10-30 | Dock, 2 x 1920x1080 | 2026-04-06 |
| TC22348 | MRM-PL-PC16 | Planning &amp; Reliability | Superintendent | Latitude 7430 | Intel Core i5-1245U | 16 | LPDDR4x soldered | 0 | 2.0 | 512 | 230 | Windows 11 Enterprise 24H2 | 2022-11-07 | Dock, 2 x 1920x1080 | 2026-04-03 |
| TC17744 | MRM-PL-PC17 | Planning &amp; Reliability | Superintendent | Latitude 5480 | Intel Core i5-7300U | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 118 | Windows 10 Enterprise 22H2 | 2017-10-16 | Dock, 1 x 1920x1080 | 2026-04-02 |
| TC19686 | MRM-TS-PC01 | Truck Shop | Supervisor | OptiPlex 3060 SFF | Intel Core i5-8500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 133 | Windows 10 Enterprise 22H2 | 2019-02-11 | 1 x 1280x1024 | 2026-04-06 |
| TC18835 | MRM-TS-PC02 | Truck Shop | Supervisor | OptiPlex 3050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 169 | Windows 10 Enterprise 22H2 | 2018-01-22 | 1 x 1920x1080 | 2026-04-03 |
| TC23430 | MRM-TS-PC03 | Truck Shop | Supervisor | OptiPlex 7010 SFF Plus | Intel Core i5-13500 | 16 | DDR5 DIMM | 1 | 2.0 | 512 | 206 | Windows 11 Enterprise 24H2 | 2023-09-18 | 1 x 1920x1080 | 2026-04-06 |
| TC18169 | MRM-SD-PC01 | Shovel &amp; Drill | Supervisor | OptiPlex 3050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 137 | Windows 10 Enterprise 22H2 | 2018-01-22 | 1 x 1280x1024 | 2026-04-06 |
| TC19821 | MRM-SD-PC02 | Shovel &amp; Drill | Supervisor | OptiPlex 3070 SFF | Intel Core i5-9500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 139 | Windows 10 Enterprise 22H2 | 2019-12-09 | 1 x 1920x1080 | 2026-04-02 |
| TC19331 | MRM-CC-PC01 | Crusher &amp; Conveyor | Supervisor | OptiPlex 3060 SFF | Intel Core i5-8500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 126 | Windows 10 Enterprise 22H2 | 2019-02-11 | 1 x 1920x1080 | 2026-04-06 |
| TC16783 | MRM-CC-PC02 | Crusher &amp; Conveyor | Supervisor | OptiPlex 3040 SFF | Intel Core i5-6500 | 8 | DDR3L DIMM | 0 | 1.2 | 256 | 158 | Windows 10 Enterprise 22H2 | 2016-06-13 | 1 x 1280x1024 | 2026-04-06 |
| TC19136 | MRM-EL-PC01 | Electrical Shop | Supervisor | OptiPlex 3070 SFF | Intel Core i5-9500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 153 | Windows 11 Enterprise 23H2 | 2019-12-09 | 1 x 1920x1080 | 2026-04-06 |
| TC18157 | MRM-EL-PC02 | Electrical Shop | Supervisor | OptiPlex 3050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 103 | Windows 10 Enterprise 22H2 | 2018-01-22 | 1 x 1920x1080 | 2026-04-06 |
| TC19190 | MRM-LV-PC01 | Light Vehicle &amp; Tire | Supervisor | OptiPlex 3060 SFF | Intel Core i5-8500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 94 | Windows 10 Enterprise 22H2 | 2019-02-11 | 1 x 1920x1080 | 2026-04-06 |
| TC20709 | MRM-WH-PC01 | Main Warehouse | Warehouse lead | OptiPlex 5080 SFF | Intel Core i5-10500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 176 | Windows 10 Enterprise 22H2 | 2020-10-12 | 1 x 1920x1080 | 2026-04-05 |
| TC16843 | MRM-WH-PC02 | Main Warehouse | Warehouse lead | OptiPlex 3040 SFF | Intel Core i5-6500 | 8 | DDR3L DIMM | 0 | 1.2 | 256 | 105 | Windows 10 Enterprise 22H2 | 2016-06-13 | 1 x 1280x1024 | 2026-04-05 |
| TC19883 | MRM-WH-PC03 | Main Warehouse | Warehouse lead | Latitude 5400 | Intel Core i5-8365U | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 104 | Windows 10 Enterprise 22H2 | 2019-11-04 | Dock, 1 x 1920x1080 | 2026-04-02 |
| TC17287 | MRM-WH-PC04 | Main Warehouse | Buyer / expediter | OptiPlex 5050 SFF | Intel Core i5-7500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 176 | Windows 10 Enterprise 22H2 | 2017-08-21 | 1 x 1920x1080 | 2026-04-05 |
| TC19756 | MRM-WH-PC05 | Main Warehouse | Buyer / expediter | OptiPlex 3060 SFF | Intel Core i5-8500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 113 | Windows 10 Enterprise 22H2 | 2019-02-11 | 1 x 1920x1080 | 2026-04-05 |
| TC19404 | MRM-WH-PC06 | Main Warehouse | Buyer / expediter | OptiPlex 3070 SFF | Intel Core i5-9500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 123 | Windows 11 Enterprise 23H2 | 2019-12-09 | 2 x 1920x1080 | 2026-04-06 |
| TC20822 | MRM-WH-PC07 | Main Warehouse | Buyer / expediter | OptiPlex 5080 SFF | Intel Core i5-10500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 102 | Windows 10 Enterprise 22H2 | 2020-10-12 | 1 x 1920x1080 | 2026-04-06 |
| TC21563 | MRM-WH-PC08 | Main Warehouse | Inventory analyst | OptiPlex 5090 SFF | Intel Core i5-11500 | 8 | DDR4 DIMM | 1 | 2.0 | 512 | 186 | Windows 10 Enterprise 22H2 | 2021-12-06 | 1 x 1920x1080 | 2026-04-06 |
| TC19882 | MRM-WH-PC09 | Main Warehouse | Inventory analyst | OptiPlex 3070 SFF | Intel Core i5-9500 | 8 | DDR4 DIMM | 1 | 2.0 | 256 | 159 | Windows 10 Enterprise 22H2 | 2019-12-09 | 1 x 1920x1080 | 2026-04-02 |
| TC23853 | MRM-WH-PC10 | Main Warehouse | Inventory analyst | OptiPlex 7010 SFF Plus | Intel Core i5-13500 | 16 | DDR5 DIMM | 1 | 2.0 | 512 | 317 | Windows 11 Enterprise 24H2 | 2023-09-18 | 2 x 1920x1080 | 2026-04-06 |
| TC21612 | MRM-TR-PC01 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 178 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21753 | MRM-TR-PC02 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 137 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-02 |
| TC21195 | MRM-TR-PC03 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 151 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21808 | MRM-TR-PC04 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 137 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21523 | MRM-TR-PC05 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 118 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-02 |
| TC21404 | MRM-TR-PC06 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 125 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21446 | MRM-TR-PC07 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 170 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-03 |
| TC21754 | MRM-TR-PC08 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 151 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21880 | MRM-TR-PC09 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 133 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-06 |
| TC21536 | MRM-TR-PC10 | Training Room | Training PC | OptiPlex 3080 SFF | Intel Core i3-10105 | 4 | DDR4 DIMM | 1 | 2.0 | 256 | 110 | Windows 10 Enterprise 22H2 | 2021-11-15 | 1 x 1920x1080 | 2026-04-02 |
| TC24273 | MRM-TS-SH01 | Truck Shop | Shop terminal | OptiPlex 7010 Micro | Intel Core i3-13100T | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 172 | Windows 11 Enterprise 24H2 | 2024-02-19 | 1 x 1920x1080 | 2026-04-03 |
| TC24669 | MRM-TS-SH02 | Truck Shop | Shop terminal | OptiPlex 7010 Micro | Intel Core i3-13100T | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 94 | Windows 11 Enterprise 24H2 | 2024-02-19 | 1 x 1920x1080 | 2026-04-06 |
| TC19631 | MRM-TS-SH03 | Truck Shop | Shop terminal | OptiPlex 3060 Micro | Intel Core i3-8100T | 8 | DDR4 SODIMM | 0 | 2.0 | 128 | 86 | Windows 10 Enterprise 22H2 | 2019-03-18 | 1 x 1920x1080 | 2026-04-06 |
| TC17790 | MRM-TS-SH04 | Truck Shop | Shop terminal | OptiPlex 3050 Micro | Intel Core i3-7100T | 4 | DDR4 SODIMM | 1 | 2.0 | 128 | 50 | Windows 10 Enterprise 22H2 | 2017-11-13 | 1 x 1920x1080 | 2026-04-06 |
| TC17348 | MRM-TS-SH05 | Truck Shop | Shop terminal | OptiPlex 3050 Micro | Intel Core i3-7100T | 4 | DDR4 SODIMM | 1 | 2.0 | 128 | 85 | Windows 10 Enterprise 22H2 | 2017-11-13 | 1 x 1920x1080 | 2026-04-06 |
| TC16714 | MRM-TS-SH06 | Truck Shop | Shop terminal | OptiPlex 3040 Micro | Intel Core i3-6100T | 4 | DDR3L SODIMM | 1 | 1.2 | 128 | 52 | Windows 10 Enterprise 22H2 | 2016-07-25 | 1 x 1920x1080 | 2026-04-06 |
| TC20105 | MRM-CC-SH01 | Crusher &amp; Conveyor | Shop terminal | OptiPlex 3070 Micro | Intel Core i3-9100T | 8 | DDR4 SODIMM | 0 | 2.0 | 128 | 83 | Windows 10 Enterprise 22H2 | 2020-01-27 | 1 x 1920x1080 | 2026-04-06 |
| TC17262 | MRM-CC-SH02 | Crusher &amp; Conveyor | Shop terminal | OptiPlex 3050 Micro | Intel Core i3-7100T | 8 | DDR4 SODIMM | 0 | 2.0 | 128 | 62 | Windows 10 Enterprise 22H2 | 2017-11-13 | 1 x 1920x1080 | 2026-04-03 |
| TC20539 | MRM-CC-SH03 | Crusher &amp; Conveyor | Shop terminal | OptiPlex 3070 Micro | Intel Core i3-9100T | 4 | DDR4 SODIMM | 1 | 2.0 | 128 | 64 | Windows 10 Enterprise 22H2 | 2020-01-27 | 1 x 1920x1080 | 2026-04-03 |
| TC23366 | MRM-EL-SH01 | Electrical Shop | Shop terminal | OptiPlex 7010 Micro | Intel Core i3-13100T | 8 | DDR4 SODIMM | 1 | 2.0 | 256 | 109 | Windows 11 Enterprise 23H2 | 2023-08-14 | 1 x 1920x1080 | 2026-04-05 |
| TC22230 | MRM-EL-SH02 | Electrical Shop | Shop terminal | OptiPlex 3080 Micro | Intel Core i3-10105T | 4 | DDR4 SODIMM | 1 | 2.0 | 256 | 148 | Windows 10 Enterprise 22H2 | 2022-01-31 | 1 x 1920x1080 | 2026-04-05 |
| TC16796 | MRM-EL-SH03 | Electrical Shop | Shop terminal | OptiPlex 3040 Micro | Intel Core i3-6100T | 4 | DDR3L SODIMM | 1 | 1.2 | 128 | 59 | Windows 10 Enterprise 22H2 | 2016-07-25 | 1 x 1920x1080 | 2026-04-05 |

… (14 more rows and more columns in the original file)

## MRM\_handhelds\_and\_label\_printers.xlsx

[Open the file](inputs/MRM_handhelds_and_label_printers.xlsx) · Excel workbook, 10 KB

**Sheet: Handhelds**

| Mescal Ridge handhelds |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| SOTI export plus shop walk-down, T. Tidwell, April 6, 2026 |   |   |   |   |   |   |   |   |
| Device ID | Model | Area | OS | RAM GB | Serial No. | Purchased | Status | Comment |
| MRM-HH001 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13156526552608 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH002 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13104525993381 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH003 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13169528156833 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH004 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13352528476251 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH005 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13317521964519 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH006 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13235527000879 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH007 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13296522076286 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH008 | Motorola MC9190-G | Main Warehouse | Windows Embedded Handheld 6.5 | 0.25 | 13317527855120 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH009 | Motorola MC9190-G | Reagent Yard | Windows Embedded Handheld 6.5 | 0.25 | 13348529199672 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH010 | Motorola MC9190-G | Reagent Yard | Windows Embedded Handheld 6.5 | 0.25 | 13244521272486 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH011 | Motorola MC9190-G | Reagent Yard | Windows Embedded Handheld 6.5 | 0.25 | 13278524243353 | 2013-05-20 | In service | Not in SOTI, set up by hand |
| MRM-HH012 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18135521950048 | 2018-04-16 | In service |   |
| MRM-HH013 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18330529752772 | 2018-04-16 | In service |   |
| MRM-HH014 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18300526236910 | 2018-04-16 | In service |   |
| MRM-HH015 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18268528838089 | 2018-04-16 | In service |   |
| MRM-HH016 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18265525403133 | 2018-04-16 | In service |   |
| MRM-HH017 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18106523836158 | 2018-04-16 | In service |   |
| MRM-HH018 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18231527271826 | 2018-04-16 | In service |   |
| MRM-HH019 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18304526297806 | 2018-04-16 | In service |   |
| MRM-HH020 | Zebra TC70x | Shovel &amp; Drill | Android 8.1 | 4 | 18144524597999 | 2018-04-16 | In service |   |
| MRM-HH021 | Zebra TC70x | Electrical Shop | Android 8.1 | 4 | 18190521039883 | 2018-04-16 | In service |   |
| MRM-HH022 | Zebra TC70x | Electrical Shop | Android 8.1 | 4 | 18307522155400 | 2018-04-16 | In service |   |
| MRM-HH023 | Zebra TC70x | Electrical Shop | Android 8.1 | 4 | 18305528096786 | 2018-04-16 | In service |   |
| MRM-HH024 | Zebra TC73 | Main Warehouse | Android 13 | 4 | 24302527499595 | 2024-03-11 | In service |   |
| MRM-HH025 | Zebra TC73 | Main Warehouse | Android 13 | 4 | 24251527382835 | 2024-03-11 | In service |   |
| MRM-HH026 | Zebra TC73 | Main Warehouse | Android 13 | 4 | 24222524976466 | 2024-03-11 | In service |   |
| MRM-HH027 | Zebra TC73 | Main Warehouse | Android 13 | 4 | 24271523214615 | 2024-03-11 | In service |   |
| MRM-HH028 | Zebra TC73 | Main Warehouse | Android 13 | 4 | 24106523641220 | 2024-03-11 | In service |   |
| MRM-HH029 | Zebra TC73 | Shovel &amp; Drill | Android 13 | 4 | 24135529654723 | 2024-03-11 | In service |   |
| MRM-HH030 | Zebra TC73 | Shovel &amp; Drill | Android 13 | 4 | 24291523745140 | 2024-03-11 | In service |   |
| MRM-HH031 | Zebra TC73 | Shovel &amp; Drill | Android 13 | 4 | 24104524564720 | 2024-03-11 | In service |   |
| MRM-HH032 | Zebra TC73 | Shovel &amp; Drill | Android 11 | 4 | 23288529434938 | 2023-06-05 | In service | Android 13 update available in SOTI, not pushed |
| MRM-HH033 | Zebra TC73 | Shovel &amp; Drill | Android 11 | 4 | 23357527289679 | 2023-06-05 | In service | Android 13 update available in SOTI, not pushed |
| MRM-HH034 | Zebra TC73 | Electrical Shop | Android 13 | 4 | 24197526991577 | 2024-03-11 | In service |   |
| MRM-HH035 | Zebra TC73 | Electrical Shop | Android 13 | 4 | 24355526025931 | 2024-03-11 | In service |   |
| MRM-HH036 | Zebra TC73 | Electrical Shop | Android 13 | 4 | 24243529122345 | 2024-03-11 | Lost | Reported lost Nov 2025, INC0084417. Remote wiped. |

**Sheet: Charging cradles**

| Charging cradles on site |   |   |   |   |
|---|---|---|---|---|
| Walk-down, April 6, 2026 |   |   |   |   |
| Cradle | Fits | Area | Qty | Comment |
| 4-slot charge cradle | MC9190-G | Main Warehouse | 2 |   |
| 4-slot charge cradle | MC9190-G | Reagent Yard | 1 |   |
| 5-slot charge cradle | TC70 / TC75 series only | Shovel &amp; Drill | 2 |   |
| 5-slot charge cradle | TC70 / TC75 series only | Electrical Shop | 1 |   |
| 5-slot charge cradle | TC73 / TC78 | Main Warehouse | 1 |   |
| 5-slot charge cradle | TC73 / TC78 | Shovel &amp; Drill | 1 |   |
| 5-slot charge cradle | TC73 / TC78 | Electrical Shop | 1 |   |

**Sheet: Label printers**

| Mescal Ridge label printers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Print server list plus walk-down, April 6, 2026 |   |   |   |   |   |   |   |   |
| Printer | Area | Location | Model | Language | DPI | Connection | IP address | Use / comment |
| MRM-LP01 | Main Warehouse | Issue counter 1 | Zebra ZT230 | ZPL II | 203 | Ethernet | 10.44.18.21 | Issue tickets |
| MRM-LP02 | Main Warehouse | Issue counter 2 | Zebra ZT230 | ZPL II | 203 | Ethernet | 10.44.18.22 | Issue tickets |
| MRM-LP03 | Main Warehouse | Receiving | Zebra ZT230 | ZPL II | 203 | Ethernet | 10.44.18.23 | Bin and part labels |
| MRM-LP04 | Main Warehouse | Shipping | Zebra ZT230 | ZPL II | 203 | USB / serial only |   | Return labels. Cabled to MRM-WH-SH04 |
| MRM-LP05 | Main Warehouse | Receiving | Zebra QLn420 | ZPL II | 203 | Wi-Fi | 10.44.22.40 | Belt printer for putaway |
| MRM-LP06 | Truck Shop | Tool crib | Eltron LP2844 | EPL2 | 203 | USB |   | Component tags |
| MRM-LP07 | Truck Shop | Bay 4 | Zebra ZT230 | ZPL II | 203 | USB / serial only |   | Component tags |
| MRM-LP08 | Crusher &amp; Conveyor | Belt shop | Eltron LP2844 | EPL2 | 203 | USB |   | Component tags |
| MRM-LP09 | Electrical Shop | Bench 1 | Eltron LP2844 | EPL2 | 203 | USB |   | Motor tags |
| MRM-LP10 | Light Vehicle &amp; Tire | Tire pad | Zebra GK420t | ZPL II / EPL2 | 203 | USB |   | Tire tags. USB model, no network option |
| MRM-LP11 | Reagent Yard | Yard trailer | Zebra ZT230 | ZPL II | 203 | Ethernet | 10.44.31.12 | Tote labels |
| MRM-LP12 | Planning &amp; Reliability | Storage cabinet | Eltron LP2844 | EPL2 | 203 | USB |   | Not in use. Old spare |

## MRM\_server\_cluster\_2026-04-07.xlsx

[Open the file](inputs/MRM_server_cluster_2026-04-07.xlsx) · Excel workbook, 12 KB

**Sheet: Hosts**

| Mescal Ridge VMware cluster MRM-CL01 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| vCenter export, W. Vega, April 7, 2026 |   |   |   |   |   |   |   |   |
| Host | Model | Processors | Cores | Memory GB | Memory fitted | DIMM slots free | Service tag | Support to |
| mrm-esx01 | Dell PowerEdge R650 | 2 x Xeon Gold 6326, 16 cores | 32 | 512 | 16 x 32 GB DDR4-3200 RDIMM | 16 | 7KQ4LT3 | 2028-09-30 |
| mrm-esx02 | Dell PowerEdge R650 | 2 x Xeon Gold 6326, 16 cores | 32 | 512 | 16 x 32 GB DDR4-3200 RDIMM | 16 | 7KQ5LT3 | 2028-09-30 |
| mrm-esx03 | Dell PowerEdge R650 | 2 x Xeon Gold 6326, 16 cores | 32 | 512 | 16 x 32 GB DDR4-3200 RDIMM | 16 | 7KQ6LT3 | 2028-09-30 |
| Cluster rules: |   |   |   |   |   |   |   |   |
| 1. Must run everything with one host down. Memory given to VMs stays at or under 90% of the physical memory in the hosts still up. No memory overcommit. |   |   |   |   |   |   |   |   |
| 2. No more than 4 vCPU per physical core, counted with one host down. |   |   |   |   |   |   |   |   |
| 3. Hosts in a cluster are kept the same, CPU and memory. |   |   |   |   |   |   |   |   |
| 4. Storage stays at or under 80% full. VM disks count at full size. |   |   |   |   |   |   |   |   |

**Sheet: VMs**

| Virtual machines on MRM-CL01 |   |   |   |   |   |
|---|---|---|---|---|---|
| VM | Purpose | vCPU | Memory GB | Disk GB | OS |
| MRM-DC01 | Domain controller | 4 | 16 | 120 | Windows Server 2022 |
| MRM-DC02 | Domain controller | 4 | 16 | 120 | Windows Server 2022 |
| MRM-FS01 | File server | 4 | 32 | 4200 | Windows Server 2022 |
| MRM-PRT01 | Print server | 4 | 16 | 150 | Windows Server 2019 |
| MRM-EAMAPP | Halvorsen EAM 8.1 application | 4 | 16 | 200 | Windows Server 2016 |
| MRM-EAMRPT | Halvorsen EAM 8.1 reports and document folder | 4 | 8 | 410 | Windows Server 2016 |
| MRM-EAMDB | Halvorsen EAM 8.1 database, SQL Server 2016 Standard | 4 | 32 | 640 | Windows Server 2016 |
| MRM-DISP01 | Fleet dispatch application | 8 | 64 | 500 | Windows Server 2022 |
| MRM-DISPDB | Fleet dispatch database | 8 | 96 | 1900 | Windows Server 2022 |
| MRM-HIST01 | Plant historian | 8 | 64 | 3200 | Windows Server 2019 |
| MRM-HIST02 | Plant historian, web | 4 | 32 | 300 | Windows Server 2019 |
| MRM-LIMS01 | Assay lab system | 4 | 32 | 600 | Windows Server 2022 |
| MRM-GEO01 | Blast design and survey | 8 | 64 | 1800 | Windows Server 2022 |
| MRM-GEO02 | Survey license server | 2 | 8 | 100 | Windows Server 2022 |
| MRM-SLOPE01 | Slope radar data | 8 | 48 | 1600 | Windows Server 2022 |
| MRM-CCTV01 | Camera management | 8 | 32 | 900 | Windows Server 2022 |
| MRM-BADGE01 | Badge access | 4 | 16 | 200 | Windows Server 2019 |
| MRM-SCCM01 | Endpoint distribution point | 4 | 16 | 1100 | Windows Server 2022 |
| MRM-VPROXY | Backup proxy | 8 | 32 | 200 | Windows Server 2022 |
| MRM-MON01 | Network monitoring | 4 | 24 | 400 | RHEL 9 |
| MRM-SYSLOG | Log collector | 4 | 16 | 700 | RHEL 9 |
| MRM-WLC01 | Pit mesh controller | 4 | 16 | 100 | Appliance |
| MRM-TERM01 | Remote desktop host | 8 | 64 | 250 | Windows Server 2022 |
| MRM-TERM02 | Remote desktop host | 8 | 64 | 250 | Windows Server 2022 |
| MRM-SAFE01 | Safety and training records | 4 | 16 | 250 | Windows Server 2019 |
| MRM-ENV01 | Environmental monitoring | 4 | 16 | 180 | Windows Server 2022 |
| Total |   | 138 | 856 | 20370 |   |

**Sheet: Storage**

| Datastores, Dell PowerStore 500T |   |   |   |   |
|---|---|---|---|---|
| Datastore | Usable GB | VM disks GB | Other GB | Comment |
| MRM-DS01 | 12000 | 8120 | 0 |   |
| MRM-DS02 | 12000 | 7460 | 0 |   |
| MRM-DS03 | 8000 | 4790 | 320 | ISO images and templates |
| Total | 32000 | 20370 | 320 |   |

**Sheet: EAM 8.1 sizes**

| Halvorsen EAM 8.1 at Mescal Ridge, size on April 1 each year |   |   |
|---|---|---|
| Year | SQL database, used GB | Document folder GB |
| 2023 | 298 | 150 |
| 2024 | 336 | 195 |
| 2025 | 374 | 240 |
| 2026 | 412 | 285 |

## Scope\_meeting\_notes\_2026-03-31.docx

[Open the file](inputs/Scope_meeting_notes_2026-03-31.docx) · Word document, 37 KB

#### EAM 9.2 scope meeting, Mescal Ridge

Tuesday March 31, 2026, 1:00 pm, Mescal Ridge admin building, room 114  
Present: Floyd Nichols (maintenance), Jessica Yazzie (warehouse), Wayne Williamson (planning), William Vega (servers), Minh Reyes (network), Tunde Tidwell (desktop support), Opal Stallworth (IT applications)  
Notes by Floyd Nichols

##### Dates

- Go-live is Monday August 17, 2026.

- Classroom training starts Monday July 13 in the training room, on the test system. Planners train at their own desks.

- Server memory and SQL licenses on hand by Friday May 22. William builds the new servers the week after.

- PCs, PC parts, handhelds, chargers and printers on hand by Friday July 10.

- Halvorsen user licenses on hand by Friday July 31.

##### Scope

- Mescal Ridge has its own EAM system, and this covers Mescal Ridge only. The other mines follow next year on their own budgets.

- 8.1 stays up for lookup on its present servers until October 31.

- We will have a test system.

- The four dealer diagnostic laptops in the truck shop do not use EAM. Leave them out.

- Minh has the network side: wall jacks, switch ports, Wi-Fi and the pit mesh. All covered under his own work order.

##### How many devices

- "Biggest shift" below means day staff plus the largest of the four crews.

- Shop terminals: one for every 4 mechanics, electricians or tire techs who use them, on the biggest shift. Work it out by area and round up.

- Main Warehouse keeps four counter terminals: two issue counters, receiving and shipping. Reagent Yard keeps one.

- Handhelds: one for each field mechanic, field electrician, storeroom attendant and yard attendant on the biggest shift, plus 10% spares on the site total, rounded up. Spares are kept at the Main Warehouse.

- One handheld model for the site, the TC73. Keep the TC73s we have.

- Chargers: enough five-slot cradles in each area to dock every handheld kept there, spares included.

- Label printers: same number and same spots as now. Shop tags go on the desktop model.

- Office PCs: one for one. The two new planners each need a desktop and two monitors.

##### Keep, upgrade or replace

- If a PC meets the Halvorsen requirements for the person using it, keep it. Age by itself is not a reason to replace it on this project.

- If it only needs a newer Windows 11, or the move from Windows 10, and the processor is supported, we upgrade Windows. Tunde pushes our 24H2 image. No charge.

- If it is short of memory, add memory only if it has a free slot and will be under five years old at go-live. Otherwise replace it.

- Desktops get replaced with the standard desktop, laptops with the standard laptop, shop terminals with the shop micro PC.

- Replaced shop terminals keep their enclosure, monitor and keyboard. An added terminal needs an enclosure kit.

- If an area has more shop terminals than it needs, keep the good ones and do not replace the rest.

- Office monitors that are not 1920x1080 get replaced. Good ones stay with the desk.

##### Ordering

- Use stock on hand in Tucson first. Opal has cleared it for this project.

- Opal raises the requisitions. She needs the date each item has to be ordered by, from the lead times in the catalog.
