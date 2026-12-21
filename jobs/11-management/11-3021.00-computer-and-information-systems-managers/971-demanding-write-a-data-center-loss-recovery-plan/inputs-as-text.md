# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## application\_inventory\_2026-07-08.xlsx

[Open the file](inputs/application_inventory_2026-07-08.xlsx) · Excel workbook, 22 KB

**Sheet: Applications**

| Bay Settlement Dairy Cooperative - application inventory |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-07-08 from ServicePoint. Tier is as entered by the owning department. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | System | What it does | Owning department | Hosted at | Product | Tier (owner) | Named users | Memory GB (production) | vCPU | Data TB | Sign-in | Protection |
| INF-01 | Active Directory / DNS | Directory, DNS, DHCP | Infrastructure | Ashwaubenon | Windows Server 2022 | 1 |   | 32 | 5 | 0.15 | Domain account | Nightly backup + copy to Madison |
| INF-02 | VaultKeeper | Privileged account and password vault | Information Security | Ashwaubenon | VaultKeeper 11.4 | 1 |   | 24 | 4 | 0.15 | Domain account | Nightly backup + copy to Madison |
| INF-03 | Sign-in services | Pass-through sign-in agents, directory sync, RADIUS/MFA for VPN | Infrastructure | Ashwaubenon | Entra Connect 2.4 / NPS | 1 |   | 24 | 4 | 0.1 | Domain account | Nightly backup + copy to Madison |
| INF-04 | Security logging and endpoint relay | Log collection, endpoint protection relay | Information Security | Ashwaubenon | LogHarbor 8 | 1 |   | 64 | 10 | 0.45 | Domain account | Nightly backup + copy to Madison |
| INF-05 | Backup management server | Job control and catalog for all backups | Infrastructure | Ashwaubenon | CopyForge 12.1 | 1 |   | 32 | 5 |   | Domain account | Configuration export, local |
| INF-06 | Certificate services | Internal certificates | Infrastructure | Ashwaubenon | AD CS | 1 |   | 16 | 4 | 0.05 | Domain account | Nightly backup + copy to Madison |
| APP-01 | ERP | Order to cash, purchasing, payables, GL, inventory value | Finance | Ashwaubenon | Meridian ERP 9.2 / Oracle 19c | 1 | 1450 | 1536 | 160 | 16.5 | Domain account | Array replication (ERP-CG) + nightly backup |
| APP-02 | DockMaster WMS | Cooler put-away, picking, loading at the three fluid plants | Distribution | Ashwaubenon | DockMaster 7.6 / SQL Server | 2 | 410 | 384 | 64 | 4.2 | Domain account | Nightly backup + copy to Madison |
| APP-03 | LabelPoint | Pallet labels, case labels, bills of lading | Distribution | Ashwaubenon | LabelPoint 5 | 3 | 410 | 48 | 8 | 0.3 | Domain account | Nightly backup + copy to Madison |
| APP-04 | TradeGate EDI | Customer orders, ship notices, invoices (AS2) | Customer Service | Ashwaubenon | TradeGate 6.3 | 1 | 35 | 96 | 16 | 0.8 | Domain account | Nightly backup + copy to Madison |
| APP-05 | BusLink | Messages between ERP, WMS, EDI, MES and LIMS | Enterprise Applications | Ashwaubenon | BusLink 4 | 2 |   | 128 | 21 | 0.4 | Domain account | Nightly backup + copy to Madison |
| APP-06 | LabLedger LIMS | Lab results, lot hold and release, producer component tests | Quality | Ashwaubenon | LabLedger 10 / SQL Server | 1 | 190 | 160 | 26 | 1.8 | Domain account | Nightly backup + copy to Madison |
| APP-07 | LineSight MES | Batch records, recipes, production schedule, all 11 plants | Operations | Ashwaubenon | LineSight 2023 / SQL Server | 1 | 880 | 320 | 72 | 3 | Domain account | Nightly backup + copy to Madison |
| APP-08 | ChronoBatch | Job scheduler | Enterprise Applications | Ashwaubenon | ChronoBatch 9 | 2 |   | 32 | 5 | 0.3 | Domain account | Nightly backup + copy to Madison |
| APP-09 | MilkLedger | Member milk payments and federal order reporting | Member Accounting | Ashwaubenon | In-house / Oracle 19c | 1 | 22 | 192 | 32 | 1.5 | Domain account | Nightly backup + copy to Madison |
| APP-10 | RouteWise TMS | Outbound loads and carrier tendering | Distribution | Ashwaubenon | RouteWise 8 / SQL Server | 2 | 48 | 160 | 26 | 1.2 | Domain account | Nightly backup + copy to Madison |
| APP-11 | TraceLot | Lot genealogy and recall reporting | Quality | Ashwaubenon | TraceLot 3 / SQL Server | 2 | 60 | 128 | 21 | 1.1 | Domain account | Nightly backup + copy to Madison |
| APP-12 | AssetKeeper | Maintenance work orders, parts | Operations | Ashwaubenon | AssetKeeper 12 / SQL Server | 3 | 320 | 96 | 16 | 0.8 | Domain account | Nightly backup + copy to Madison |
| APP-13 | ColdWatch | Company-wide view of refrigeration alarms | Operations | Ashwaubenon | ColdWatch 4 / SQL Server | 1 | 40 | 64 | 10 | 0.5 | Domain account | Nightly backup + copy to Madison |
| APP-14 | TimeGate | Time clock collection | Human Resources | Ashwaubenon | TimeGate 6 / SQL Server | 3 | 6400 | 96 | 16 | 0.7 | Domain account | Nightly backup + copy to Madison |
| APP-15 | File and print | Department shares, print queues | Infrastructure | Ashwaubenon | Windows Server 2022 | 2 | 3900 | 128 | 21 | 14 | Domain account | Array replication (FILES-CG) + nightly backup |
| APP-16 | Virtual desktops | Office desktops for Customer Service, AP and AR | Customer Service | Ashwaubenon | Session hosts, 260 seats | 1 | 260 | 640 | 208 | 2 | Domain account | Nightly backup + copy to Madison |
| APP-17 | InsightHub | Data warehouse and dashboards | Finance | Ashwaubenon | InsightHub / SQL Server | 1 | 540 | 768 | 96 | 22 | Domain account | Nightly backup + copy to Madison |
| APP-18 | DemandSight | Demand and supply planning | Supply Planning | Ashwaubenon | DemandSight 5 / Oracle 19c | 2 | 34 | 384 | 48 | 3.5 | Domain account | Nightly backup + copy to Madison |
| APP-19 | SpecBook | Product specifications and artwork | Research and Development | Ashwaubenon | SpecBook 7 / SQL Server | 3 | 85 | 128 | 21 | 2.6 | Domain account | Nightly backup + copy to Madison |
| APP-20 | DocuShelf | Contracts and document archive | Legal | Ashwaubenon | DocuShelf 11 / SQL Server | 3 | 120 | 128 | 21 | 6 | Domain account | Nightly backup + copy to Madison |
| APP-21 | Member Portal | Pickup weights, tests and statements for member farms | Member Services | Ashwaubenon | In-house / SQL Server | 2 | 1380 | 64 | 10 | 0.5 | Domain account | Nightly backup + copy to Madison |
| APP-22 | Intranet | Staff intranet | Communications | Ashwaubenon | In-house | 4 | 4100 | 48 | 8 | 0.4 | Domain account | Nightly backup + copy to Madison |
| APP-23 | Development and test | Non-production copies, ERP, WMS, MES, MilkLedger | Enterprise Applications | Ashwaubenon | Various | 4 | 70 | 1120 | 190 | 19.5 | Domain account | Not protected |
| SAS-01 | Microsoft 365 | Mail, Teams, SharePoint, Office | Infrastructure | Vendor (SaaS) | Microsoft | 1 | 5200 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-02 | HaulTrack | Farm pickup routes and tanker dispatch | Milk Procurement | Vendor (SaaS) | HaulTrack Inc. | 1 | 165 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-03 | PeopleBridge | HR records and payroll | Human Resources | Vendor (SaaS) | PeopleBridge | 2 | 6900 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-04 | ServicePoint | IT service desk and change records | Infrastructure | Vendor (SaaS) | ServicePoint | 2 | 95 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-05 | ClientLine | Customer accounts and complaint handling | Customer Service | Vendor (SaaS) | ClientLine | 2 | 130 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-06 | ReeferEye | Trailer temperature tracking | Distribution | Vendor (SaaS) | ReeferEye | 3 | 60 |   |   |   | Company sign-on (Entra ID) | By vendor |
| SAS-07 | BankPort | Bank portal, wires, positive pay | Treasury | Vendor (SaaS) | Fox Valley Commercial Bank | 1 | 18 |   |   |   | Bank-issued tokens | By vendor |
| PLT-01 | Pasteurizer and filler controls | Line controllers and chart recorders | Operations | Plants | Various | 1 |   |   |   |   | Local | At plant |
| PLT-02 | Refrigeration controls | Ammonia plant control and local alarms | Operations | Plants | Various | 1 |   |   |   |   | Local | At plant |
| PLT-03 | Truck scales | Scale house software | Operations | Plants | ScaleLine | 2 |   |   |   |   | Local | At plant |

**Sheet: Servers**

| Server | App ID | System | Role | Location | OS | Memory GB | vCPU | Note |
|---|---|---|---|---|---|---|---|---|
| ASH-DC01 | INF-01 | Active Directory / DNS | Domain controller; holds all five FSMO roles; DNS | Ashwaubenon | Windows Server 2022 | 16 | 4 |   |
| ASH-DC02 | INF-01 | Active Directory / DNS | Domain controller; DNS; DHCP | Ashwaubenon | Windows Server 2022 | 16 | 4 |   |
| MSN-DC03 | INF-01 | Active Directory / DNS | Domain controller (RODC); DNS | Madison cage | Windows Server 2022 | 16 | 4 | Physical, 1U. Rebuilt 2026-01-24. Password cache: default group only |
| ASH-VLT01 | INF-02 | VaultKeeper | Vault application | Ashwaubenon | Windows Server 2022 | 12 | 4 |   |
| ASH-VLT02 | INF-02 | VaultKeeper | Vault database | Ashwaubenon | Windows Server 2022 | 12 | 4 |   |
| ASH-SYNC01 | INF-03 | Sign-in services | Directory sync; sign-in agent 1 | Ashwaubenon | Windows Server 2022 | 12 | 4 |   |
| ASH-PTA02 | INF-03 | Sign-in services | Sign-in agent 2 | Ashwaubenon | Windows Server 2022 | 4 | 2 |   |
| ASH-PTA03 | INF-03 | Sign-in services | Sign-in agent 3 | Ashwaubenon | Windows Server 2022 | 4 | 2 |   |
| ASH-NPS01 | INF-03 | Sign-in services | RADIUS, MFA for VPN | Ashwaubenon | Windows Server 2022 | 4 | 2 |   |
| ASH-LOG01 | INF-04 | Security logging and endpoint relay | Log collector | Ashwaubenon | RHEL 8.10 | 32 | 8 |   |
| ASH-LOG02 | INF-04 | Security logging and endpoint relay | Log store | Ashwaubenon | RHEL 8.10 | 24 | 8 |   |
| ASH-EDR01 | INF-04 | Security logging and endpoint relay | Endpoint protection relay | Ashwaubenon | Windows Server 2022 | 8 | 4 |   |
| ASH-BKP01 | INF-05 | Backup management server | Backup management server | Ashwaubenon | Windows Server 2022 | 32 | 8 | Job control, catalog, configuration database |
| ASH-CA01 | INF-06 | Certificate services | Issuing CA | Ashwaubenon | Windows Server 2022 | 16 | 4 |   |
| ASH-ERPDB01 | APP-01 | ERP | ERP database (Oracle 19c) | Ashwaubenon | RHEL 8.10 | 768 | 64 |   |
| ASH-ERPAPP01 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP02 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP03 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP04 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP05 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP06 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP07 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPAPP08 | APP-01 | ERP | ERP application | Ashwaubenon | RHEL 8.10 | 80 | 10 |   |
| ASH-ERPWEB01 | APP-01 | ERP | ERP web and browser client | Ashwaubenon | RHEL 8.10 | 32 | 4 |   |
| ASH-ERPWEB02 | APP-01 | ERP | ERP web and browser client | Ashwaubenon | RHEL 8.10 | 32 | 4 |   |
| ASH-ERPWEB03 | APP-01 | ERP | ERP web and browser client | Ashwaubenon | RHEL 8.10 | 32 | 4 |   |
| ASH-ERPWEB04 | APP-01 | ERP | ERP web and browser client | Ashwaubenon | RHEL 8.10 | 32 | 4 |   |
| ASH-WMSDB01 | APP-02 | DockMaster WMS | WMS database | Ashwaubenon | Windows Server 2022 | 192 | 24 |   |
| ASH-WMSAPP01 | APP-02 | DockMaster WMS | WMS application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-WMSAPP02 | APP-02 | DockMaster WMS | WMS application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-WMSAPP03 | APP-02 | DockMaster WMS | WMS application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-WMSAPP04 | APP-02 | DockMaster WMS | WMS application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-WMSRF01 | APP-02 | DockMaster WMS | Handheld gateway | Ashwaubenon | Windows Server 2022 | 16 | 2 |   |
| ASH-WMSRF02 | APP-02 | DockMaster WMS | Handheld gateway | Ashwaubenon | Windows Server 2022 | 16 | 2 |   |
| ASH-WMSRF03 | APP-02 | DockMaster WMS | Handheld gateway | Ashwaubenon | Windows Server 2022 | 16 | 2 |   |
| ASH-WMSRF04 | APP-02 | DockMaster WMS | Handheld gateway | Ashwaubenon | Windows Server 2022 | 16 | 2 |   |
| ASH-LBL01 | APP-03 | LabelPoint | Label and BOL print | Ashwaubenon | Windows Server 2022 | 24 | 4 |   |
| ASH-LBL02 | APP-03 | LabelPoint | Label and BOL print | Ashwaubenon | Windows Server 2022 | 24 | 4 |   |
| ASH-EDI01 | APP-04 | TradeGate EDI | AS2 gateway and translator | Ashwaubenon | Windows Server 2022 | 32 | 5 |   |
| ASH-EDI02 | APP-04 | TradeGate EDI | AS2 gateway and translator | Ashwaubenon | Windows Server 2022 | 32 | 5 |   |
| ASH-EDI03 | APP-04 | TradeGate EDI | AS2 gateway and translator | Ashwaubenon | Windows Server 2022 | 32 | 5 |   |
| ASH-BUS01 | APP-05 | BusLink | Message broker | Ashwaubenon | RHEL 8.10 | 32 | 5 |   |
| ASH-BUS02 | APP-05 | BusLink | Message broker | Ashwaubenon | RHEL 8.10 | 32 | 5 |   |
| ASH-BUS03 | APP-05 | BusLink | Message broker | Ashwaubenon | RHEL 8.10 | 32 | 5 |   |
| ASH-BUS04 | APP-05 | BusLink | Message broker | Ashwaubenon | RHEL 8.10 | 32 | 5 |   |
| ASH-LIMDB01 | APP-06 | LabLedger LIMS | LIMS database | Ashwaubenon | Windows Server 2022 | 96 | 14 |   |
| ASH-LIMAPP01 | APP-06 | LabLedger LIMS | LIMS application | Ashwaubenon | Windows Server 2022 | 32 | 6 |   |
| ASH-LIMAPP02 | APP-06 | LabLedger LIMS | LIMS application | Ashwaubenon | Windows Server 2022 | 32 | 6 |   |
| ASH-MESDB01 | APP-07 | LineSight MES | MES database | Ashwaubenon | Windows Server 2022 | 160 | 32 |   |
| ASH-MESAPP01 | APP-07 | LineSight MES | MES application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-MESAPP02 | APP-07 | LineSight MES | MES application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-MESAPP03 | APP-07 | LineSight MES | MES application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-MESAPP04 | APP-07 | LineSight MES | MES application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-MESAPP05 | APP-07 | LineSight MES | MES application | Ashwaubenon | Windows Server 2022 | 32 | 8 |   |
| ASH-JOB01 | APP-08 | ChronoBatch | Scheduler | Ashwaubenon | Windows Server 2022 | 32 | 5 |   |
| ASH-MLKDB01 | APP-09 | MilkLedger | Milk payment database (Oracle 19c) | Ashwaubenon | RHEL 8.10 | 128 | 20 |   |
| ASH-MLKAPP01 | APP-09 | MilkLedger | Milk payment application | Ashwaubenon | RHEL 8.10 | 32 | 6 |   |
| ASH-MLKAPP02 | APP-09 | MilkLedger | Milk payment application | Ashwaubenon | RHEL 8.10 | 32 | 6 |   |
| ASH-TMSDB01 | APP-10 | RouteWise TMS | TMS database | Ashwaubenon | Windows Server 2022 | 96 | 14 |   |

… (62 more rows in the original file)

**Sheet: Volumes**

| Volume | App ID | System | Pool | Provisioned TB | Used TB | Daily change GB | Created | Contents |
|---|---|---|---|---|---|---|---|---|
| ERP-DATA01 | APP-01 | ERP | SAS-1 | 3 | 2.6 | 61 | 2021-08-14 | Oracle data files |
| ERP-DATA02 | APP-01 | ERP | SAS-1 | 3 | 2.5 | 58 | 2021-08-14 | Oracle data files |
| ERP-DATA03 | APP-01 | ERP | SAS-1 | 3 | 2.4 | 44 | 2021-08-14 | Oracle data files |
| ERP-DATA04 | APP-01 | ERP | SAS-1 | 3 | 2.3 | 39 | 2021-08-14 | Oracle data files |
| ERP-DATA05 | APP-01 | ERP | SAS-1 | 3 | 2.1 | 22 | 2021-08-14 | Oracle data files |
| ERP-DATA06 | APP-01 | ERP | SAS-1 | 3 | 1.9 | 18 | 2021-08-14 | Oracle data files |
| ERP-APP01 | APP-01 | ERP | SAS-1 | 1.5 | 1.1 | 9 | 2021-08-14 | Application binaries, interface files |
| ERP-REDO01 | APP-01 | ERP | FLASH-2 | 1 | 0.8 | 148 | 2026-02-21 | Online redo, control file, archive logs |
| ERP-REDO02 | APP-01 | ERP | FLASH-2 | 1 | 0.8 | 148 | 2026-02-21 | Online redo, control file, archive logs |
| FS-DATA01 | APP-15 | File and print | SAS-2 | 5 | 4.1 | 31 | 2020-05-09 | Department shares |
| FS-DATA02 | APP-15 | File and print | SAS-2 | 5 | 3.8 | 22 | 2020-05-09 | Department shares |
| FS-DATA03 | APP-15 | File and print | SAS-2 | 5 | 3.4 | 17 | 2020-05-09 | Department shares |
| FS-DATA04 | APP-15 | File and print | SAS-2 | 5 | 2.7 | 12 | 2020-05-09 | Department shares |
| WMS-DB01 | APP-02 | DockMaster WMS | FLASH-1 | 4.1 | 2.9 | 118 | 2022-03-12 |   |
| WMS-LOG01 | APP-02 | DockMaster WMS | FLASH-1 | 0.7 | 0.4 | 130 | 2022-03-12 |   |
| WMS-APP01 | APP-02 | DockMaster WMS | SAS-2 | 1.4 | 0.9 | 6 | 2022-03-12 |   |
| MES-DB01 | APP-07 | LineSight MES | FLASH-1 | 3 | 2.1 | 74 | 2024-01-20 |   |
| MES-LOG01 | APP-07 | LineSight MES | FLASH-1 | 0.6 | 0.3 | 80 | 2022-03-12 |   |
| MES-APP01 | APP-07 | LineSight MES | SAS-2 | 1 | 0.6 | 4 | 2021-08-21 |   |
| LIM-DB01 | APP-06 | LabLedger LIMS | FLASH-1 | 2.1 | 1.4 | 21 | 2021-08-21 |   |
| LIM-APP01 | APP-06 | LabLedger LIMS | SAS-2 | 0.7 | 0.4 | 3 | 2023-06-03 |   |
| MLK-DB01 | APP-09 | MilkLedger | FLASH-1 | 1.7 | 1.1 | 12 | 2021-08-21 |   |
| MLK-APP01 | APP-09 | MilkLedger | SAS-2 | 0.7 | 0.4 | 2 | 2023-06-03 |   |
| DW-DB01 | APP-17 | InsightHub | FLASH-1 | 15.3 | 11.2 | 310 | 2024-01-20 |   |
| DW-DB02 | APP-17 | InsightHub | FLASH-1 | 13.2 | 9.6 | 280 | 2021-08-21 |   |
| DW-APP01 | APP-17 | InsightHub | SAS-2 | 1.8 | 1.2 | 15 | 2023-06-03 |   |
| PLN-DB01 | APP-18 | DemandSight | FLASH-1 | 4 | 2.8 | 40 | 2024-01-20 |   |
| PLN-APP01 | APP-18 | DemandSight | SAS-2 | 1.1 | 0.7 | 3 | 2022-03-12 |   |
| VDI-SYS01 | APP-16 | Virtual desktops | SAS-2 | 2.9 | 2 | 60 | 2023-06-03 |   |
| SPC-01 | APP-19 | SpecBook | SAS-2 | 3.7 | 2.6 | 8 | 2024-01-20 |   |
| DOC-01 | APP-20 | DocuShelf | SAS-2 | 4.8 | 3.4 | 9 | 2024-01-20 |   |
| DOC-02 | APP-20 | DocuShelf | SAS-2 | 3.7 | 2.6 | 5 | 2021-08-21 |   |
| TMS-01 | APP-10 | RouteWise TMS | SAS-2 | 1.8 | 1.2 | 14 | 2024-01-20 |   |
| TRC-01 | APP-11 | TraceLot | SAS-2 | 1.7 | 1.1 | 18 | 2022-03-12 |   |
| DEV-01 | APP-23 | Development and test | SAS-2 | 13 | 9.5 | 90 | 2021-08-21 |   |
| DEV-02 | APP-23 | Development and test | SAS-2 | 13.7 | 10 | 70 | 2022-03-12 |   |
| GEN-VM01 | Shared | Infrastructure and small applications | SAS-2 | 4 | 3.08 | 36 | 2022-03-12 | Shared virtual machine store, small systems |
| GEN-VM02 | Shared | Infrastructure and small applications | SAS-2 | 4 | 2.52 | 41 | 2022-03-12 | Shared virtual machine store, small systems |

**Sheet: Dependencies**

| Dependencies between systems |   |   |   |   |   |
|---|---|---|---|---|---|
| Hard: will not start or cannot be used without it. Soft: runs, with the limits noted. |   |   |   |   |   |
| System ID | System | Needs (ID) | Needs | Type | Note |
| APP-01 | ERP | INF-01 | Active Directory / DNS | Hard | Service accounts, DNS |
| APP-01 | ERP | INF-02 | VaultKeeper | Hard | Service account passwords checked out at start-up |
| APP-01 | ERP | APP-08 | ChronoBatch | Hard | Posting and interface jobs |
| APP-01 | ERP | APP-05 | BusLink | Soft | Queues hold until BusLink is up |
| APP-01 | ERP | APP-15 | File and print | Soft | Report output folders |
| APP-02 | DockMaster WMS | INF-01 | Active Directory / DNS | Hard | Handheld and user sign-on |
| APP-02 | DockMaster WMS | INF-02 | VaultKeeper | Hard | Service account passwords |
| APP-02 | DockMaster WMS | APP-03 | LabelPoint | Hard | Nothing leaves the dock without a label and bill of lading |
| APP-02 | DockMaster WMS | APP-01 | ERP | Soft | Orders and item master. Two to three days of orders are normally dropped ahead; a supervisor can key orders in WMS |
| APP-02 | DockMaster WMS | APP-05 | BusLink | Soft | Carries the ERP feed |
| APP-03 | LabelPoint | INF-01 | Active Directory / DNS | Hard | DNS, print queues |
| APP-04 | TradeGate EDI | APP-05 | BusLink | Hard | All EDI traffic passes through BusLink |
| APP-04 | TradeGate EDI | INF-06 | Certificate services | Hard | AS2 signing certificates |
| APP-04 | TradeGate EDI | APP-01 | ERP | Soft | Inbound orders queue until ERP is up |
| APP-05 | BusLink | INF-01 | Active Directory / DNS | Hard | Service accounts |
| APP-05 | BusLink | INF-02 | VaultKeeper | Hard | Service account passwords |
| APP-06 | LabLedger LIMS | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-06 | LabLedger LIMS | INF-02 | VaultKeeper | Hard | Service account passwords |
| APP-06 | LabLedger LIMS | APP-05 | BusLink | Soft | Hold and release messages to WMS |
| APP-07 | LineSight MES | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-07 | LineSight MES | INF-02 | VaultKeeper | Hard | Service account passwords |
| APP-07 | LineSight MES | APP-01 | ERP | Soft | Production orders |
| APP-07 | LineSight MES | APP-06 | LabLedger LIMS | Soft | Component results |
| APP-08 | ChronoBatch | INF-01 | Active Directory / DNS | Hard | Service accounts |
| APP-09 | MilkLedger | APP-01 | ERP | Hard | Payables and GL posting |
| APP-09 | MilkLedger | APP-06 | LabLedger LIMS | Hard | Butterfat, protein and cell count results |
| APP-09 | MilkLedger | APP-08 | ChronoBatch | Hard | Payment runs |
| APP-10 | RouteWise TMS | APP-02 | DockMaster WMS | Hard | Load contents |
| APP-10 | RouteWise TMS | APP-05 | BusLink | Hard | Load messages |
| APP-11 | TraceLot | APP-02 | DockMaster WMS | Hard | Shipment lots |
| APP-11 | TraceLot | APP-07 | LineSight MES | Hard | Batch lots |
| APP-12 | AssetKeeper | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-13 | ColdWatch | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-14 | TimeGate | INF-01 | Active Directory / DNS | Hard | Service accounts |
| APP-14 | TimeGate | SAS-03 | PeopleBridge | Soft | Hours feed for payroll |
| APP-15 | File and print | INF-01 | Active Directory / DNS | Hard | Permissions |
| APP-16 | Virtual desktops | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-16 | Virtual desktops | APP-15 | File and print | Hard | Profiles |
| APP-16 | Virtual desktops | APP-01 | ERP | Soft | ERP desktop client. ERP, WMS and LIMS also run in a browser |
| APP-17 | InsightHub | APP-01 | ERP | Hard | Nightly extract |
| APP-17 | InsightHub | APP-02 | DockMaster WMS | Soft | Nightly extract |
| APP-18 | DemandSight | APP-17 | InsightHub | Hard | Sales history |
| APP-18 | DemandSight | APP-01 | ERP | Hard | Forecast return |
| APP-19 | SpecBook | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-20 | DocuShelf | INF-01 | Active Directory / DNS | Hard | User sign-on |
| APP-21 | Member Portal | APP-09 | MilkLedger | Hard | Statements |
| APP-21 | Member Portal | APP-06 | LabLedger LIMS | Hard | Test results |
| APP-22 | Intranet | INF-01 | Active Directory / DNS | Hard | User sign-on |
| INF-02 | VaultKeeper | INF-01 | Active Directory / DNS | Hard | Vault users sign in with domain accounts |
| INF-03 | Sign-in services | INF-01 | Active Directory / DNS | Hard | Checks passwords against the domain |
| INF-03 | Sign-in services | INF-02 | VaultKeeper | Hard | Agent registration account |
| INF-04 | Security logging and endpoint relay | INF-01 | Active Directory / DNS | Hard | Service accounts |
| INF-04 | Security logging and endpoint relay | INF-02 | VaultKeeper | Hard | Service account passwords |
| INF-06 | Certificate services | INF-01 | Active Directory / DNS | Hard | Enterprise CA |

## backup\_job\_history\_2026-06.csv

[Open the file](inputs/backup_job_history_2026-06.csv) · CSV table, 187 KB

| run\_id | app\_id | job\_name | type | start | end | protected\_tb | result | copy\_to\_madison | copy\_start | copy\_end | copy\_result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 884101 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 00:10 | 2026-06-01 00:12 | 0.005 | Success | No |   |   |   |
| 884104 | APP-16 | NIGHTLY-VIRTUAL-DESKTOPS | Full (synthetic) | 2026-06-01 01:00 | 2026-06-01 02:18 | 1.936 | Success | Yes | 2026-06-01 02:21 | 2026-06-01 05:02 | Success |
| 884105 | APP-19 | NIGHTLY-SPECBOOK | Full (synthetic) | 2026-06-01 01:03 | 2026-06-01 02:32 | 2.517 | Success | Yes | 2026-06-01 02:37 | 2026-06-01 06:44 | Success |
| 884108 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 01:10 | 2026-06-01 01:14 | 0.007 | Success | No |   |   |   |
| 884109 | APP-20 | NIGHTLY-DOCUSHELF | Full (synthetic) | 2026-06-01 02:01 | 2026-06-01 04:44 | 5.809 | Success | Yes | 2026-06-01 04:49 | 2026-06-01 11:30 | Success |
| 884112 | APP-15 | NIGHTLY-FILE-AND-PRINT | Full (synthetic) | 2026-06-01 02:02 | 2026-06-01 05:40 | 13.553 | Success | Yes | 2026-06-01 05:43 | 2026-06-01 10:38 | Success |
| 884114 | APP-18 | NIGHTLY-DEMANDSIGHT | Full (synthetic) | 2026-06-01 02:02 | 2026-06-01 04:05 | 3.388 | Success | Yes | 2026-06-01 04:08 | 2026-06-01 08:59 | Success |
| 884116 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 02:10 | 2026-06-01 02:16 | 0.007 | Success | No |   |   |   |
| 884117 | APP-17 | NIGHTLY-INSIGHTHUB | Full (synthetic) | 2026-06-01 03:03 | 2026-06-01 11:43 | 21.298 | Success | Yes | 2026-06-01 11:49 | 2026-06-01 21:38 | Success |
| 884120 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 03:10 | 2026-06-01 03:14 | 0.008 | Success | No |   |   |   |
| 884121 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 04:10 | 2026-06-01 04:12 | 0.005 | Success | No |   |   |   |
| 884124 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 05:11 | 2026-06-01 05:16 | 0.003 | Success | No |   |   |   |
| 884125 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 06:10 | 2026-06-01 06:16 | 0.009 | Success | No |   |   |   |
| 884127 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 07:11 | 2026-06-01 07:13 | 0.005 | Success | No |   |   |   |
| 884129 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 08:11 | 2026-06-01 08:16 | 0.009 | Success | No |   |   |   |
| 884131 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 09:11 | 2026-06-01 09:15 | 0.005 | Success | No |   |   |   |
| 884134 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 10:10 | 2026-06-01 10:15 | 0.004 | Success | No |   |   |   |
| 884137 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 11:10 | 2026-06-01 11:12 | 0.004 | Success | No |   |   |   |
| 884140 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 12:11 | 2026-06-01 12:14 | 0.005 | Success | No |   |   |   |
| 884141 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 13:11 | 2026-06-01 13:17 | 0.003 | Success | No |   |   |   |
| 884142 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 14:10 | 2026-06-01 14:14 | 0.007 | Success | No |   |   |   |
| 884144 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 15:10 | 2026-06-01 15:15 | 0.005 | Success | No |   |   |   |
| 884145 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 16:11 | 2026-06-01 16:17 | 0.005 | Success | No |   |   |   |
| 884147 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 17:11 | 2026-06-01 17:17 | 0.005 | Success | No |   |   |   |
| 884150 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 18:10 | 2026-06-01 18:12 | 0.006 | Success | No |   |   |   |
| 884153 | INF-01 | NIGHTLY-ACTIVE-DIRECTORY-DNS | Full (synthetic) | 2026-06-01 19:00 | 2026-06-01 19:18 | 0.145 | Success | Yes | 2026-06-01 19:20 | 2026-06-01 19:52 | Success |
| 884156 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 19:10 | 2026-06-01 19:16 | 0.006 | Success | No |   |   |   |
| 884158 | INF-02 | NIGHTLY-VAULTKEEPER | Full (synthetic) | 2026-06-01 19:16 | 2026-06-01 19:34 | 0.145 | Success | Yes | 2026-06-01 19:38 | 2026-06-01 20:13 | Success |
| 884159 | INF-03 | NIGHTLY-SIGN-IN-SERVICES | Full (synthetic) | 2026-06-01 19:31 | 2026-06-01 19:42 | 0.097 | Success | Yes | 2026-06-01 19:44 | 2026-06-01 20:15 | Success |
| 884161 | INF-04 | NIGHTLY-SECURITY-LOGGING-AND-ENDPOINT-RELAY | Full (synthetic) | 2026-06-01 19:33 | 2026-06-01 20:10 | 0.436 | Success | Yes | 2026-06-01 20:14 | 2026-06-01 21:13 | Success |
| 884163 | INF-06 | NIGHTLY-CERTIFICATE-SERVICES | Full (synthetic) | 2026-06-01 19:45 | 2026-06-01 19:50 | 0.048 | Success | Yes | 2026-06-01 19:52 | 2026-06-01 20:14 | Success |
| 884164 | APP-07 | NIGHTLY-LINESIGHT-MES | Full (synthetic) | 2026-06-01 20:03 | 2026-06-01 22:09 | 2.904 | Success | Yes | 2026-06-01 22:15 | 2026-06-02 01:25 | Success |
| 884167 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 20:10 | 2026-06-01 20:14 | 0.004 | Success | No |   |   |   |
| 884168 | APP-06 | NIGHTLY-LABLEDGER-LIMS | Full (synthetic) | 2026-06-01 20:30 | 2026-06-01 21:43 | 1.743 | Success | Yes | 2026-06-01 21:46 | 2026-06-02 00:48 | Success |
| 884170 | APP-02 | NIGHTLY-DOCKMASTER-WMS | Full (synthetic) | 2026-06-01 21:00 | 2026-06-01 23:47 | 4.066 | Success | Yes | 2026-06-01 23:49 | 2026-06-02 02:39 | Success |
| 884173 | APP-03 | NIGHTLY-LABELPOINT | Full (synthetic) | 2026-06-01 21:02 | 2026-06-01 21:27 | 0.290 | Success | Yes | 2026-06-01 21:31 | 2026-06-01 22:18 | Success |
| 884174 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 21:10 | 2026-06-01 21:15 | 0.004 | Success | No |   |   |   |
| 884176 | APP-09 | NIGHTLY-MILKLEDGER | Full (synthetic) | 2026-06-01 21:31 | 2026-06-01 22:42 | 1.452 | Success | Yes | 2026-06-01 22:48 | 2026-06-02 01:42 | Success |
| 884179 | APP-08 | NIGHTLY-CHRONOBATCH | Full (synthetic) | 2026-06-01 21:33 | 2026-06-01 21:52 | 0.290 | Success | Yes | 2026-06-01 21:56 | 2026-06-01 22:15 | Success |
| 884182 | APP-01 | NIGHTLY-ERP | Full (synthetic) | 2026-06-01 22:02 | 2026-06-02 03:48 | 15.974 | Success | Yes | 2026-06-02 03:52 | 2026-06-02 08:52 | Success |
| 884184 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 22:10 | 2026-06-01 22:16 | 0.008 | Success | No |   |   |   |
| 884186 | APP-11 | NIGHTLY-TRACELOT | Full (synthetic) | 2026-06-01 22:30 | 2026-06-01 23:17 | 1.065 | Success | Yes | 2026-06-01 23:23 | 2026-06-02 01:27 | Success |
| 884187 | APP-10 | NIGHTLY-ROUTEWISE-TMS | Full (synthetic) | 2026-06-01 22:33 | 2026-06-01 23:28 | 1.162 | Success | Yes | 2026-06-01 23:34 | 2026-06-02 01:43 | Success |
| 884190 | APP-04 | NIGHTLY-TRADEGATE-EDI | Full (synthetic) | 2026-06-01 23:02 | 2026-06-01 23:35 | 0.774 | Success | Yes | 2026-06-01 23:37 | 2026-06-02 00:08 | Success |
| 884193 | APP-05 | NIGHTLY-BUSLINK | Full (synthetic) | 2026-06-01 23:02 | 2026-06-01 23:21 | 0.387 | Success | Yes | 2026-06-01 23:24 | 2026-06-01 23:54 | Success |
| 884194 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-01 23:11 | 2026-06-01 23:16 | 0.005 | Success | No |   |   |   |
| 884197 | APP-12 | NIGHTLY-ASSETKEEPER | Full (synthetic) | 2026-06-01 23:30 | 2026-06-02 00:07 | 0.774 | Success | Yes | 2026-06-02 00:10 | 2026-06-02 01:37 | Success |
| 884198 | APP-13 | NIGHTLY-COLDWATCH | Full (synthetic) | 2026-06-01 23:30 | 2026-06-01 23:55 | 0.484 | Success | Yes | 2026-06-01 23:57 | 2026-06-02 00:58 | Success |
| 884200 | APP-14 | NIGHTLY-TIMEGATE | Full (synthetic) | 2026-06-01 23:30 | 2026-06-02 00:07 | 0.678 | Success | Yes | 2026-06-02 00:13 | 2026-06-02 01:46 | Success |
| 884202 | APP-21 | NIGHTLY-MEMBER-PORTAL | Full (synthetic) | 2026-06-01 23:33 | 2026-06-01 23:55 | 0.484 | Success | Yes | 2026-06-02 00:00 | 2026-06-02 01:09 | Success |
| 884203 | APP-22 | NIGHTLY-INTRANET | Full (synthetic) | 2026-06-01 23:45 | 2026-06-02 00:04 | 0.387 | Success | Yes | 2026-06-02 00:09 | 2026-06-02 00:55 | Success |
| 884206 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-02 00:10 | 2026-06-02 00:14 | 0.007 | Success | No |   |   |   |
| 884207 | APP-16 | NIGHTLY-VIRTUAL-DESKTOPS | Full (synthetic) | 2026-06-02 01:00 | 2026-06-02 02:09 | 1.938 | Success | Yes | 2026-06-02 02:11 | 2026-06-02 04:59 | Success |
| 884210 | APP-19 | NIGHTLY-SPECBOOK | Full (synthetic) | 2026-06-02 01:02 | 2026-06-02 02:43 | 2.520 | Success | Yes | 2026-06-02 02:45 | 2026-06-02 06:34 | Success |
| 884213 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-02 01:11 | 2026-06-02 01:14 | 0.004 | Success | No |   |   |   |
| 884216 | APP-15 | NIGHTLY-FILE-AND-PRINT | Full (synthetic) | 2026-06-02 02:01 | 2026-06-02 05:23 | 13.569 | Success | Yes | 2026-06-02 05:28 | 2026-06-02 10:02 | Success |
| 884218 | APP-18 | NIGHTLY-DEMANDSIGHT | Full (synthetic) | 2026-06-02 02:01 | 2026-06-02 04:10 | 3.392 | Success | Yes | 2026-06-02 04:15 | 2026-06-02 08:59 | Success |
| 884219 | APP-20 | NIGHTLY-DOCUSHELF | Full (synthetic) | 2026-06-02 02:02 | 2026-06-02 04:47 | 5.815 | Success | Yes | 2026-06-02 04:49 | 2026-06-02 11:25 | Success |
| 884221 | APP-02 | WMS-LOG-HOURLY | Transaction log | 2026-06-02 02:11 | 2026-06-02 02:15 | 0.007 | Success | No |   |   |   |

… (1,471 more rows in the original file)

## business\_impact\_survey\_spring\_2026.xlsx

[Open the file](inputs/business_impact_survey_spring_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Responses**

| Business impact survey, spring 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One answer per system, as returned by the owning department. Figures have not been edited. |   |   |   |   |   |   |   |   |   |   |   |
| ID | System | Answered by | Date | Wanted back within (hours) | Longest we could stand (hours) | Most data we could lose (hours) | Loss per hour down (\$) | How the loss was figured | How we would work without it | Busiest times | Comments |
| APP-01 | ERP | Jonathan Carlson, CFO | 2026-04-14 | 8 | 72 | 0.5 | 411000 | Annual sales of \$3.6 billion divided by 8,760 hours | Hold invoices and vendor payments. Receiving and shipping carry on from paper | Month end; first three business days | The credit line covers about six days with no new invoices going out. Vendors are on 30-day terms. |
| APP-02 | DockMaster WMS | Distribution Manager, Fluid | 2026-04-22 | 24 | 36 | 1 | 38000 | Margin on orders cut, plus retailer fines for short shipments, all three plants, from the February outage | Pick and load from paper, slowly | Sunday evening to Tuesday | Paper gets us through about a day. Retailers do not reorder what we cut. They buy it from somebody else that day. |
| APP-03 | LabelPoint | Distribution Manager, Fluid | 2026-04-22 | 24 | 36 | 24 |   | Counted with DockMaster | Hand-written tags |   | Same people answered for both systems. |
| APP-04 | TradeGate EDI | Customer Service Manager | 2026-04-16 | 8 | 48 | 4 | 21000 | Orders per hour times average order margin | Take orders by phone and e-mail, about 40 an hour | Sunday, Monday | Two of the big three accounts charge us when the ship notice is late. |
| APP-05 | BusLink | Enterprise Applications | 2026-04-29 | 8 | 48 | 4 |   | No direct loss | Key entries twice |   |   |
| APP-06 | LabLedger LIMS | Quality Director | 2026-04-20 | 12 | 48 | 4 | 9500 | Cost of product on hold | Paper bench sheets and paper release forms |   | Two technicians a plant can keep up on paper for about a day. After that released product falls behind. |
| APP-07 | LineSight MES | Adaeze Jordan, VP Operations | 2026-04-21 | 12 | 72 | 4 | 14000 | Slower changeovers, all 11 plants | Line controllers keep their recipes. Schedule written by hand |   | First day is an annoyance. After 24 hours the hand-written batch records start to slow changeovers. |
| APP-08 | ChronoBatch | Enterprise Applications | 2026-04-29 | 8 | 72 | 24 |   | Needed by ERP | Run jobs by hand | Month end |   |
| APP-09 | MilkLedger | Member Accounting Manager | 2026-04-15 | 48 | 120 | 24 |   | No hourly figure. 1,380 member farms are waiting on a check | Pay an advance based on last month's check | Two days before the 17th and the 26th | Final payment goes out by the 17th, advance by the 26th. |
| APP-10 | RouteWise TMS | Distribution Manager, Fluid | 2026-04-22 | 24 | 72 | 24 | 4000 | Spot freight | Tender loads by phone |   |   |
| APP-11 | TraceLot | Quality Director | 2026-04-20 | 24 | 72 | 24 |   | Only if there is a recall | Pull lot records from plant paper |   | Would want it back first if a recall were open. |
| APP-12 | AssetKeeper | Maintenance Planning | 2026-05-04 | 48 | 168 | 24 |   | Not estimated | Paper work orders |   |   |
| APP-13 | ColdWatch | Refrigeration Manager | 2026-05-04 | 4 | 48 | 24 |   | Loss of a full cooler is \$2 million or more | Local alarms sound at each plant and page the plant's own engineer | Hot weather | I put 4 hours because ammonia is serious. The plant alarms do not need it. |
| APP-14 | TimeGate | Human Resources Operations | 2026-05-06 | 72 | 168 | 24 |   | Not estimated | Clocks hold seven days of punches | Payroll weeks |   |
| APP-15 | File and print | Infrastructure | 2026-04-29 | 24 | 96 | 4 |   | Not estimated | None |   |   |
| APP-16 | Virtual desktops | Customer Service Manager | 2026-04-16 | 4 | 24 | 24 | 26000 | Order entry staff idle, 260 seats | ERP, WMS and LIMS open in a browser on any company laptop. 71 of the 260 people have no laptop | Sunday, Monday | Everyone in my area works in a virtual desktop all day. |
| APP-17 | InsightHub | Financial Planning Manager | 2026-04-14 | 8 | 96 | 24 | 55000 | Share of margin influenced by daily dashboards | Plants send the daily sheet by e-mail | Month end | The executive team opens this every morning. |
| APP-18 | DemandSight | Supply Planning Manager | 2026-04-17 | 24 | 120 | 24 | 18000 | Forecast error if a weekly cycle is missed | Reuse last week's plan | Wednesday |   |
| APP-19 | SpecBook | Research and Development | 2026-05-06 | 72 | 240 | 24 |   | Not estimated | PDF copies at each plant |   |   |
| APP-20 | DocuShelf | Legal | 2026-05-07 | 72 | 336 | 24 |   | Not estimated | None |   |   |
| APP-21 | Member Portal | Member Services | 2026-05-05 | 48 | 168 | 24 |   | Not estimated | Field staff phone results to farms |   |   |
| APP-22 | Intranet | Communications | 2026-05-06 | 120 |   | 72 |   | None | E-mail |   |   |
| SAS-01 | Microsoft 365 | Infrastructure | 2026-04-29 | 4 | 24 | 4 |   | Not estimated | Phones |   | Vendor runs it. No action on our side in a data center loss. |
| SAS-02 | HaulTrack | Milk Procurement Manager | 2026-04-23 | 4 | 24 | 4 |   | 1,380 farms picked up every other day; most farm tanks hold 48 hours | Drivers keep the route sheets already printed, good to the next morning | Holiday weekends | Vendor runs it. |
| SAS-03 | PeopleBridge | Human Resources Operations | 2026-05-06 | 48 | 120 | 24 |   | Not estimated | Repeat the last payroll file at the bank | Every second Thursday | Vendor runs it. |
| SAS-04 | ServicePoint | Infrastructure | 2026-04-29 | 8 | 72 | 24 |   | Not estimated | Phone and paper |   | Vendor runs it. |
| SAS-05 | ClientLine | Customer Service Manager | 2026-04-16 | 8 | 72 | 24 |   | Not estimated | Phone log |   | Vendor runs it. |
| SAS-06 | ReeferEye | Distribution Manager, Fluid | 2026-04-22 | 24 | 96 | 24 |   | Not estimated | Driver checks at each stop |   |   |
| SAS-07 | BankPort | Treasury Manager | 2026-04-14 | 4 | 24 | 0 |   | Wires and payroll funding | Call the bank | Payroll weeks | Vendor runs it. |

## change\_log\_2025-10\_to\_2026-07.csv

[Open the file](inputs/change_log_2025-10_to_2026-07.csv) · CSV table, 12 KB

| change\_no | start | area | description | done\_by | risk | approved | outcome |
|---|---|---|---|---|---|---|---|
| CHG0041183 | 2025-10-23 18:30 | Network | Carrier maintenance, second circuit, Marinette | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041191 | 2025-10-23 22:00 | MilkLedger | Load federal order prices for the month | APP-ENG-2 | Moderate | Change board | Completed |
| CHG0041194 | 2025-10-28 07:15 | WMS | Add 60 pick slots, Wausau cooler | APP-ENG-3 | Low | Standard | Completed |
| CHG0041199 | 2025-10-30 13:30 | EDI | New map for Value Barn Stores purchase orders | APP-ENG-6 | Moderate | Change board | Completed |
| CHG0041208 | 2025-11-10 07:00 | WMS | Change wave release time, Fond du Lac, to 14:30 | APP-ENG-3 | Low | Standard | Completed |
| CHG0041216 | 2025-11-14 19:00 | WMS | Change wave release time, Green Bay, to 14:30 | APP-ENG-3 | Low | Standard | Completed |
| CHG0041222 | 2025-11-15 20:00 | Sign-in | Retire AD FS. Microsoft 365 and all company sign-on systems move to pass-through authentication. Agents on ASH-SYNC01, ASH-PTA02, ASH-PTA03 | Kelly Vandenberg | Moderate | Change board | Completed |
| CHG0041227 | 2025-11-15 21:00 | Patching | Monthly Windows updates, production group A | SYS-ENG-4 | Moderate | Change board | Completed |
| CHG0041229 | 2025-11-16 21:00 | Patching | Monthly Windows updates, production group B | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041233 | 2025-11-25 21:15 | Security | Endpoint agent update, ring 3 | SEC-ENG-2 | Low | Standard | Completed |
| CHG0041240 | 2025-11-29 22:15 | LIMS | Connect replacement butterfat analyzer, Fond du Lac | APP-ENG-5 | Moderate | Change board | Completed |
| CHG0041245 | 2025-11-30 19:00 | ERP | Transport set 794: price list load for NorthStar Grocers | Ama Valdez | Low | Standard | Completed |
| CHG0041250 | 2025-12-04 09:15 | Network | Replace access switch, Green Bay plant, dock | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041252 | 2025-12-04 20:30 | ERP | Transport set 858: freight accrual correction | Ama Valdez | Low | Standard | Completed |
| CHG0041256 | 2025-12-04 22:00 | Network | Firewall rule: allow Marinette plant camera recorder to vendor support, 30 days | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041261 | 2025-12-06 21:00 | Backup | Move Madison copy of APP-17 to after business hours | Ethan Stallworth | Low | Standard | Completed |
| CHG0041270 | 2025-12-07 20:30 | EDI | New map for NorthStar Grocers purchase orders | APP-ENG-6 | Moderate | Change board | Completed |
| CHG0041278 | 2025-12-08 18:00 | Network | Carrier maintenance, second circuit, Antigo | NET-ENG-2 | Moderate | Change board | Completed |
| CHG0041286 | 2025-12-13 21:00 | Patching | Monthly Windows updates, production group A | SYS-ENG-4 | Moderate | Change board | Completed |
| CHG0041291 | 2025-12-14 21:00 | Patching | Monthly Windows updates, production group B | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041295 | 2025-12-19 13:00 | ERP | Add approver to purchasing workflow, maintenance | Ama Valdez | Low | Standard | Completed |
| CHG0041301 | 2025-12-19 20:00 | MES | Batch record form: add culture lot field | APP-ENG-5 | Low | Standard | Completed |
| CHG0041307 | 2025-12-23 20:30 | EDI | Renew AS2 certificate with NorthStar Grocers | APP-ENG-6 | Low | Standard | Completed |
| CHG0041312 | 2025-12-24 09:00 | VDI | Refresh session host image 935 | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041314 | 2025-12-24 20:15 | InsightHub | New dashboard: Green Bay fill rate | DBA-2 | Moderate | Change board | Completed |
| CHG0041319 | 2025-12-25 22:15 | WMS | Add 60 pick slots, Green Bay cooler | APP-ENG-3 | Low | Standard | Completed |
| CHG0041322 | 2025-12-26 21:30 | Security | Quarterly service account password change, group 1 | SEC-ENG-2 | Moderate | Change board | Completed |
| CHG0041327 | 2026-01-12 22:15 | LIMS | Connect replacement butterfat analyzer, Wausau | APP-ENG-5 | Low | Standard | Completed |
| CHG0041331 | 2026-01-14 20:15 | Storage | Extend volume DW-DB01 by 1 TB | SYS-ENG-4 | Low | Standard | Completed |
| CHG0041340 | 2026-01-17 21:00 | Patching | Monthly Windows updates, production group A | SYS-ENG-4 | Moderate | Change board | Completed, ran over |
| CHG0041343 | 2026-01-17 22:00 | Network | Madison internet circuit moved from Badger Fiber to Lake Ring Networks. New public range 203.0.113.80/28 | Kelly Vandenberg | Moderate | Change board | Completed |
| CHG0041351 | 2026-01-18 21:00 | Patching | Monthly Windows updates, production group B | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041358 | 2026-01-24 19:00 | Directory | Rebuild MSN-DC03 as read-only domain controller. Closes finding PT-2025-07 | Kelly Vandenberg | Moderate | Change board | Completed |
| CHG0041365 | 2026-01-25 13:00 | LIMS | Update component test limits | APP-ENG-5 | Low | Standard | Completed |
| CHG0041368 | 2026-01-27 18:30 | Network | Replace access switch, Plymouth plant, lab | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041375 | 2026-01-28 07:30 | Network | Carrier maintenance, second circuit, Plymouth | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041384 | 2026-02-04 07:30 | Network | Renew certificate on the wireless controller, Chilton | NET-ENG-2 | Low | Standard | Completed |
| CHG0041389 | 2026-02-04 21:15 | Network | Firewall rule: allow Antigo plant camera recorder to vendor support, 30 days | NET-ENG-2 | Low | Standard | Completed |
| CHG0041397 | 2026-02-05 06:00 | Network | Replace access switch, Green Bay plant, lab | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041406 | 2026-02-05 12:30 | Network | Plant network: raise failover timers after the February 3 outage | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041414 | 2026-02-08 19:30 | WMS | Handheld gateway version 7.6.1 | APP-ENG-3 | Moderate | Change board | Completed |
| CHG0041420 | 2026-02-12 14:00 | EDI | Paper Valley Grocers Co-op: new Madison address exchanged, tested | APP-ENG-6 | Low | Standard | Completed |
| CHG0041423 | 2026-02-14 21:00 | Patching | Monthly Windows updates, production group A | SYS-ENG-4 | Moderate | Change board | Completed |
| CHG0041426 | 2026-02-15 13:00 | Storage | Replace failed disk, SAS-2, slot 3 | SYS-ENG-4 | Low | Standard | Completed |
| CHG0041430 | 2026-02-15 21:00 | Patching | Monthly Windows updates, production group B | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041437 | 2026-02-16 19:15 | Security | Quarterly service account password change, group 3 | SEC-ENG-2 | Low | Standard | Completed |
| CHG0041444 | 2026-02-20 13:15 | Storage | Firmware, SAS-1 shelf 3 | SYS-ENG-4 | Low | Standard | Completed |
| CHG0041446 | 2026-02-21 21:00 | ERP | Transport set 946: payables aging report fix | Ama Valdez | Low | Standard | Completed |
| CHG0041450 | 2026-02-21 23:00 | ERP | Month-end speed. Move Oracle redo, control file and archive logs from ERP-LOG01 to new flash volumes ERP-REDO01 and ERP-REDO02. Retire ERP-LOG01 | Igor Moore | High | Change board | Completed |
| CHG0041455 | 2026-02-23 06:00 | Database | Rebuild indexes, RouteWise | DBA-2 | Low | Standard | Completed |
| CHG0041457 | 2026-02-28 06:00 | VDI | Refresh session host image 495 | SYS-ENG-5 | Low | Standard | Completed |
| CHG0041465 | 2026-03-01 07:00 | Security | Block list refresh, web filter | SEC-ENG-2 | Low | Standard | Completed |
| CHG0041474 | 2026-03-14 21:00 | Patching | Monthly Windows updates, production group A | SYS-ENG-4 | Moderate | Change board | Completed |
| CHG0041479 | 2026-03-15 21:00 | Patching | Monthly Windows updates, production group B | SYS-ENG-5 | Moderate | Change board | Completed |
| CHG0041485 | 2026-03-16 19:00 | Database | Rebuild indexes, InsightHub | DBA-2 | Low | Standard | Completed |
| CHG0041487 | 2026-03-19 06:15 | TMS | Carrier rate table, quarter 2 | APP-ENG-3 | Moderate | Change board | Completed |
| CHG0041492 | 2026-03-19 18:30 | Backup | Change repository passphrase (exercise item 1). New value in VaultKeeper only. Paper copies shredded, including envelope 22-03, per audit item IA-25-19 | Ethan Stallworth | Moderate | Change board | Completed |
| CHG0041501 | 2026-03-25 13:00 | Network | Replace access switch, Denmark plant, office | Kelly Vandenberg | Low | Standard | Completed |
| CHG0041508 | 2026-03-28 09:00 | Storage | Replace failed disk, SAS-2, slot 17 | SYS-ENG-4 | Low | Standard | Completed |

… (44 more rows in the original file)

## data\_center\_recovery\_plan\_2022.docx

[Open the file](inputs/data_center_recovery_plan_2022.docx) · Word document, 38 KB

Version 3.1, June 14, 2022. Approved by the Audit and Risk Committee, June 28, 2022. Owner: Director, Infrastructure and Operations.

#### 1. Purpose

This plan covers the loss of the Ashwaubenon data center and the return of critical systems at Yahara Recovery Services in Madison. It does not cover the plants.

#### 2. Declaring

The VP Information Systems or the Director, Infrastructure and Operations, calls Yahara and declares. Recovery times below are measured from the moment Yahara hands over its hosts.

#### 3. Order of recovery

| **Order** | **System**           | **Method**     | **Back within** |
|-----------|----------------------|----------------|-----------------|
| 1         | Network and firewall | Cage equipment | 2 hours         |
| 2         | ERP                  | Replica        | 4 hours         |
| 3         | TradeGate EDI        | Restore        | 6 hours         |
| 4         | LabLedger LIMS       | Restore        | 8 hours         |
| 5         | InsightHub           | Restore        | 12 hours        |
| 6         | DockMaster WMS       | Restore        | 12 hours        |
| 7         | LineSight MES        | Restore        | 12 hours        |
| 8         | MilkLedger           | Restore        | 24 hours        |
| 9         | All others           | Restore        | 48 hours        |

Most data that could be lost: 15 minutes for ERP, 24 hours for everything else.

#### 4. Directory

MSN-DC03 in the Madison cage is a full domain controller and is always on. If Ashwaubenon is lost, seize the five roles onto it and carry on. No restore is needed.

#### 5. Passwords

The backup repository passphrase, the restore-mode password and the Madison firewall password are in a sealed envelope in the headquarters fire safe, Ashwaubenon, first floor. Envelope 22-03, sealed May 10, 2022, signed by E. Stallworth.

#### 6. Keeping people informed

The on-duty manager opens the Teams channel "Recovery" and posts every hour. Plant managers are members of the channel. The service desk answers questions through ServicePoint. The plan and roster are on the Infrastructure SharePoint site.

#### 7. People

The whole team reports to Madison at once and stays until recovery is complete.

#### 8. Going back

To be written.

#### Revision history

| **Version** | **Date**   | **Change**                                                 |
|-------------|------------|------------------------------------------------------------|
| 2.0         | 2018-03-02 | Moved from tape to Yahara                                  |
| 3.0         | 2021-09-20 | ERP 9.2, replica added                                     |
| 3.1         | 2022-06-14 | Envelope 22-03; InsightHub added at the request of Finance |

## fluid\_plants\_without\_the\_data\_center.docx

[Open the file](inputs/fluid_plants_without_the_data_center.docx) · Word document, 38 KB

From Adaeze Jordan, VP Operations. For Graciela Miller and the recovery plan. I had the three plant managers pull these from the plant systems and from what happened on February 3, when the plants lost the data center link for nine hours.

#### What keeps running

Pasteurizers, fillers, refrigeration and truck scales are controlled in the plant and do not care whether the data center is there. Milk keeps arriving. Tankers are tested for antibiotics on a bench reader at the receiving bay and the result goes on a paper form.

#### What slows down

Loading. Without DockMaster nobody knows which slot a pallet is in, and the crew picks from paper and walks the aisles. On February 3 each plant got out a bit more than a quarter of its normal pallets. Everything that does not ship goes into the cooler.

When the cooler is full the fillers stop, because there is nowhere to put product. Once the fillers stop, the plant stops drawing milk from the raw silos, and what arrives has to fit in them. When the silos are full we turn tankers away.

#### Cooler

| **Plant**   | **Pallet slots we can use** | **Full at the worst point of a July week (Sunday 9 p.m.)** | **Pallets filled per hour** | **Pallets shipped per hour, paper only** |
|-------------|-----------------------------|------------------------------------------------------------|-----------------------------|------------------------------------------|
| Green Bay   | 8,400                       | 6,050                                                      | 240                         | 66                                       |
| Fond du Lac | 6,200                       | 4,100                                                      | 150                         | 40                                       |
| Wausau      | 5,000                       | 3,650                                                      | 118                         | 38                                       |

#### Raw milk

| **Plant**   | **Silo space we can use (lb)** | **On hand, same Sunday (lb)** | **Arriving per hour (lb)** |
|-------------|--------------------------------|-------------------------------|----------------------------|
| Green Bay   | 2,400,000                      | 1,650,000                     | 94,000                     |
| Fond du Lac | 1,800,000                      | 1,150,000                     | 62,000                     |
| Wausau      | 1,500,000                      | 980,000                       | 47,000                     |

Silo space leaves out the silo that is always down for washing. A tanker carries about 50,000 pounds. Milk is \$19.60 a hundredweight this month, and the co-op pays the member whether we use it or dump it.

#### Other places to send it

From September to March the cheese plants can take some of it. April through July they are running full and can take none. Plants outside the co-op are in the same position in July.

#### Cheese and whey

These eight plants have at least nine days of warehouse space. They can make and store without DockMaster, which they do not use. They use LineSight for batch records and can write those by hand.

#### What I hear from the plants

All three managers say they can go about a day. Nobody has had to find out.

## network\_and\_signin\_reference.docx

[Open the file](inputs/network_and_signin_reference.docx) · Word document, 39 KB

Kept by Kelly Vandenberg. Revision 14. Changes since revision 13 are in sections 2 and 4.

#### 1. Sites and circuits

| **Site**                 | **Role**                                                                    | **Circuit**                         | **Plant network**                              |
|--------------------------|-----------------------------------------------------------------------------|-------------------------------------|------------------------------------------------|
| Ashwaubenon headquarters | Data center; 1,140 office staff                                             | 2 × 10 Gbps internet, Badger Fiber  | Primary hub                                    |
| Yahara, Madison          | Our cage: firewall, replica array, backup repository, one domain controller | 1 Gbps internet, Lake Ring Networks | Second hub; takes over when brought up by hand |
| Ashwaubenon to Madison   | Replication and backup copies                                               | 1 Gbps private line                 | —                                              |
| 11 plants                | Green Bay, Fond du Lac, Wausau (fluid); 6 cheese; 2 whey and powder         | Two carriers each                   | Branch                                         |

Plants stay on the internet if headquarters is gone. They reach our own systems only through a hub. Desk phones are hosted by the carrier and sign in with the handset, so they stay up.

#### 2. Public addresses

| **Site**         | **Range**        | **EDI (AS2) address** | **In use since**             |
|------------------|------------------|-----------------------|------------------------------|
| Ashwaubenon      | 192.0.2.32/28    | 192.0.2.36            | 2019                         |
| Madison, old     | 198.51.100.64/28 | 198.51.100.68         | 2019, ended January 17, 2026 |
| Madison, current | 203.0.113.80/28  | 203.0.113.84          | January 17, 2026             |

Outside DNS is hosted by the registrar. Records have a one-hour life. The registrar sign-in is in VaultKeeper.

#### 3. EDI trading partners

Some partners accept EDI only from addresses on their own list. Share is percent of fluid orders, trailing 12 months.

| **Partner**                              | **Share** | **Addresses on their list for us** | **Time they ask for a change** |
|------------------------------------------|-----------|------------------------------------|--------------------------------|
| Lakeland Fresh Markets                   | 27%       | 192.0.2.36, 198.51.100.68          | 2 business days                |
| NorthStar Grocers                        | 19%       | 192.0.2.36, 198.51.100.68          | 3 business days                |
| Value Barn Stores                        | 15%       | 192.0.2.36                         | 2 business days                |
| Midcoast Foodservice                     | 11%       | No list. Certificate only          | None                           |
| Paper Valley Grocers Co-op               | 8%        | 192.0.2.36, 203.0.113.84           | 1 business day                 |
| Schools, hospitals and 11 small accounts | 9%        | Through an EDI mailbox service     | None                           |
| Phone and e-mail orders                  | 11%       | Not EDI                            | —                              |

#### 4. Sign-in

Company sign-on is Entra ID. On November 15, 2025 we retired AD FS and moved to pass-through authentication. Entra sends each password to an agent in our network, and the agent checks it with a domain controller. There are three agents, ASH-SYNC01, ASH-PTA02 and ASH-PTA03, so one can be patched without anyone noticing.

Directory sync runs on ASH-SYNC01. Password hash sync is off. Security standard IS-14 (2021) says password hashes, in any form, do not leave our premises. Svetlana Mason owns the standard.

Everything in the application inventory marked "Company sign-on" uses this path, with MFA in Entra after the password. People already signed in stay signed in until their session needs a fresh password check.

There are two cloud-only emergency administrator accounts that skip the agents. Their passwords and security keys are kept in VaultKeeper and the Ashwaubenon network room.

#### 5. Directory

One forest, one domain, baysettlement.coop. Two domain controllers at Ashwaubenon and one in the Madison cage. MSN-DC03 was rebuilt on January 24, 2026 after the 2025 penetration test. The testers showed that anyone with a key to the shared floor could pull a disk. It now runs as a read-only domain controller with the default password replication policy. It is healthy and in sync.

Passwords held in VaultKeeper: directory restore mode, Madison firewall, replica array, registrar, all service accounts, the backup repository. VaultKeeper opens with a domain account and a hardware token. Its own recovery key was printed at installation and is in the Ashwaubenon fire safe.

#### 6. Remote access

The Ashwaubenon gateway takes 4,000 people. The one at Madison is licensed for 300 and is off until the firewall is brought up. Both check MFA through ASH-NPS01.

## recovery\_exercise\_report\_2025-10.docx

[Open the file](inputs/recovery_exercise_report_2025-10.docx) · Word document, 39 KB

Held at Yahara Recovery Services, Madison, under the annual test allowance (48 hours). Prepared by Ethan Stallworth for Graciela Miller.

#### What we set out to do

Bring up ERP, DockMaster WMS, LabLedger LIMS and TradeGate EDI at Madison, one at a time, and have each owner sign off. The four were chosen by the steering group as the systems the business asks about most. Each was timed from its own start, and no two restores ran together.

#### Results

| **System** | **How**                         | **Data moved** | **Disks ready**        | **Started and configured** | **Owner sign-off** | **Total from start** | **Owner result**        |
|------------|---------------------------------|----------------|------------------------|----------------------------|--------------------|----------------------|-------------------------|
| ERP        | Replica (ERP-CG) opened         | None           | 1 h 00 (database open) | 1 h 55                     | 1 h 50             | 4 h 45               | Pass                    |
| LIMS       | Restore from Madison repository | 1.6 TB         | 1 h 04                 | 1 h 55                     | 1 h 00             | 3 h 59               | Pass                    |
| WMS        | Restore from Madison repository | 3.7 TB         | 2 h 28                 | 2 h 55                     | 1 h 05             | 6 h 28               | Pass                    |
| EDI        | Restore from Madison repository | 0.7 TB         | 0 h 28                 | 1 h 30                     | 0 h 30             | 2 h 28               | Pass, test partner only |

"Started and configured" includes database recovery for the three restored systems. All four came in under the hours the owners had asked for, measured from the time each one was started.

The ERP database ran at 480 GB, the largest virtual machine Yahara allows, and the application and web servers at 544 GB. That is 1,024 GB in all against 1,536 GB in production. Ama Valdez had 380 people sign in through the browser from three plants on Sunday morning. Posting and order entry were normal. Month-end close was not tried at this size.

#### Exercise log

| **Time**  | **Entry**                                                                                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sat 06:05 | Team on site. Cage opened. Yahara began assigning hosts.                                                                                                                                     |
| Sat 09:15 | Seven hosts handed over, 3 h 10 min after the request.                                                                                                                                       |
| Sat 09:20 | Firewall, plant network hub and test addresses up. Took until 10:50. Link between Ashwaubenon and Madison left in service for the weekend so that nightly replication would not fall behind. |
| Sat 10:52 | Signed on to the cage console with normal domain accounts. MSN-DC03 answered.                                                                                                                |
| Sat 10:58 | Opened the backup console on ASH-BKP01 from the cage workstation.                                                                                                                            |
| Sat 11:04 | Repository asked for its passphrase on first mount at Madison. E. Stallworth pulled it from VaultKeeper. Accepted 11:07.                                                                     |
| Sat 11:10 | ERP-CG replica opened on the recovery hosts. Database open 12:10. Service account passwords checked out of VaultKeeper by A. Valdez.                                                         |
| Sat 15:55 | ERP owner sign-off. Left running overnight for the browser test.                                                                                                                             |
| Sat 16:10 | LIMS restore started. One stream. 1.6 TB in 1 h 04 min, 1.50 TB an hour.                                                                                                                     |
| Sat 20:09 | LIMS sign-off.                                                                                                                                                                               |
| Sat 20:20 | Tried starting the WMS database straight from the repository to save the restore. 47 minutes to boot and the pick screen timed out. Abandoned. The repository is built for space, not speed. |
| Sat 21:30 | WMS restore started. One stream. 3.7 TB in 2 h 28 min, 1.50 TB an hour.                                                                                                                      |
| Sun 03:58 | WMS sign-off by the night supervisor, Green Bay plant.                                                                                                                                       |
| Sun 07:30 | ERP browser test, 380 people.                                                                                                                                                                |
| Sun 09:05 | Repository rate check with scratch copies. One stream 1.51 TB an hour. Two streams 0.76 and 0.75. Three streams 0.51, 0.50 and 0.49. Network between repository and hosts under 30 percent.  |
| Sun 10:20 | EDI restore started. Sign-off 12:48 with the test partner.                                                                                                                                   |
| Sun 13:30 | All recovery copies erased. Hosts handed back 15:10.                                                                                                                                         |

#### Follow-up items

| **No.** | **Item**                                                          | **Owner**     | **Status on November 3** |
|---------|-------------------------------------------------------------------|---------------|--------------------------|
| 1       | Change the repository passphrase. Last changed 2022.              | E. Stallworth | Open                     |
| 2       | Add ChronoBatch to the next exercise. Jobs were released by hand. | A. Valdez     | Open                     |
| 3       | Replace the cage console keyboard.                                | Yahara        | Closed                   |
| 4       | Madison internet circuit is at end of term in January.            | K. Vandenberg | Open                     |
| 5       | Update the 2022 plan with the times above.                        | G. Miller     | Open                     |

## recovery\_task\_times.xlsx

[Open the file](inputs/recovery_task_times.xlsx) · Excel workbook, 9 KB

**Sheet: Foundation**

| Recovery task times - foundation |   |   |   |   |   |
|---|---|---|---|---|---|
| Hours of work once the step can start. Kept by Infrastructure and Operations, last updated 2026-06-26 |   |   |   |   |   |
| Step | Task | Who | Hours | Needs first | Where the time comes from |
| F1 | Assess, call the team, declare | Service continuity lead | 2 | Loss of site | Tabletop, 2026-03-11 (1 h 50 min) |
| F2 | Yahara makes contracted compute available | Yahara | See agreement | F1 | 2025 exercise: 3 h 10 min |
| F3 | Firewall, plant network hub and public addresses up at Madison | Network engineer | 1.5 | F2; someone in the cage | 2025 exercise |
| F4 | Install a backup management server from media | Backup engineer | 1 | F2 | Lab, 2024-11-19 |
| F5 | Attach the Madison repository and read its catalog | Backup engineer | 0.5 | F4; repository passphrase | Lab, 2024-11-19 |
| F6 | Directory: restore one domain controller from backup, seize roles, remove the lost controllers, repair DNS | Directory engineer | 2.5 | F5; restore-mode password | Lab, 2024-11-20. Includes the restore. Not needed where a writable domain controller is already running at Madison |
| F7 | VaultKeeper back in service | Directory engineer | 0.5 | F6; restore | Lab, 2024-11-20 |
| F8 | Sign-in agents, directory sync, RADIUS/MFA | Directory engineer | 0.5 | F7; restore | Engineer's estimate, 2026-06 |
| F9 | Log collection and endpoint protection relay | Information Security | 0.5 | F7; restore | Engineer's estimate, 2026-06 |

**Sheet: Applications**

| Recovery task times - applications |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Restore time is separate. See the notes sheet |   |   |   |   |   |   |   |   |
| ID | System | Data TB | Database work by | Database recovery after a restore (hours) | Start and configure (hours) | Owner checks, then release to users (hours) | Memory needed to run (GB) | Where the time comes from |
| APP-01 | ERP | 16.5 | Oracle DBA | 3 | 2 | 2 | 1024 | 2025 exercise, 2024 restore test |
| APP-02 | DockMaster WMS | 4.2 | SQL Server DBA | 1.5 | 1.5 | 1 | 384 | 2025 exercise |
| APP-03 | LabelPoint | 0.3 | SQL Server DBA |   | 0.5 | 0.5 | 48 | Engineer's estimate, 2026-06 |
| APP-04 | TradeGate EDI | 0.8 | SQL Server DBA | 0.5 | 1 | 0.5 | 96 | 2025 exercise |
| APP-05 | BusLink | 0.4 | System administrator |   | 0.5 | 0.5 | 128 | Engineer's estimate, 2026-06 |
| APP-06 | LabLedger LIMS | 1.8 | SQL Server DBA | 1 | 1 | 1 | 160 | 2025 exercise |
| APP-07 | LineSight MES | 3 | SQL Server DBA | 1 | 1 | 1 | 320 | Engineer's estimate, 2026-06 |
| APP-08 | ChronoBatch | 0.3 | SQL Server DBA |   | 0.5 | 0.5 | 32 | Engineer's estimate, 2026-06 |
| APP-09 | MilkLedger | 1.5 | Oracle DBA | 1 | 1 | 1.5 | 192 | Engineer's estimate, 2026-06 |
| APP-10 | RouteWise TMS | 1.2 | SQL Server DBA | 0.5 | 1 | 0.5 | 160 | Engineer's estimate, 2026-06 |
| APP-11 | TraceLot | 1.1 | SQL Server DBA | 0.5 | 0.5 | 1 | 128 | Engineer's estimate, 2026-06 |
| APP-12 | AssetKeeper | 0.8 | SQL Server DBA | 0.5 | 0.5 | 0.5 | 96 | Engineer's estimate, 2026-06 |
| APP-13 | ColdWatch | 0.5 | SQL Server DBA | 0.5 | 0.5 | 0.5 | 64 | Engineer's estimate, 2026-06 |
| APP-14 | TimeGate | 0.7 | SQL Server DBA | 0.5 | 0.5 | 0.5 | 96 | Engineer's estimate, 2026-06 |
| APP-15 | File and print | 14 | System administrator |   | 0.5 | 0.5 | 128 | Engineer's estimate, 2026-06 |
| APP-16 | Virtual desktops | 2 | System administrator |   | 3 | 1 | 640 | Engineer's estimate, 2026-06 |
| APP-17 | InsightHub | 22 | SQL Server DBA | 3 | 2 | 2 | 768 | Engineer's estimate, 2026-06 |
| APP-18 | DemandSight | 3.5 | Oracle DBA | 1 | 1.5 | 1 | 384 | Engineer's estimate, 2026-06 |
| APP-19 | SpecBook | 2.6 | SQL Server DBA | 0.5 | 1 | 0.5 | 128 | Engineer's estimate, 2026-06 |
| APP-20 | DocuShelf | 6 | SQL Server DBA | 0.5 | 1 | 0.5 | 128 | Engineer's estimate, 2026-06 |
| APP-21 | Member Portal | 0.5 | SQL Server DBA | 0.5 | 0.5 | 0.5 | 64 | Engineer's estimate, 2026-06 |
| APP-22 | Intranet | 0.4 | SQL Server DBA |   | 0.5 | 0.5 | 48 | Engineer's estimate, 2026-06 |

**Sheet: Notes**

- Notes
- Restore time is data TB divided by the restore rate from the Madison repository. The rate is in the October 2025 exercise report.
- A restore only writes disks. It needs the backup management server and somewhere to write. It does not need the directory.
- An application is started after its hard dependencies are running. Database recovery is done on the recovered database server, so it needs the directory and VaultKeeper too.
- ERP brought up from the replica: allow 1.0 hour for the Oracle DBA to open the database in place of restore and the 3.0 hours of database recovery. Start, configure and checks are the same.
- File and print is brought up from the FILES-CG replica. No restore.
- ERP memory is the size run in the October 2025 exercise. Production is 1,536 GB. All other systems are at production size; none has been tried smaller.
- Development and test has no recovery times. It has never been in scope.

## recovery\_team\_roster.xlsx

[Open the file](inputs/recovery_team_roster.xlsx) · Excel workbook, 8 KB

**Sheet: Team**

| Recovery team roster |   |   |   |   |   |
|---|---|---|---|---|---|
| Kept on the Infrastructure SharePoint site. Checked 2026-07-01 |   |   |   |   |   |
| Name or position | Title | Recovery job | Lives in | Mobile | Note |
| Beverly Stone | VP Information Systems | Declares; speaks to the executive team | Green Bay | 920-555-0110 | May declare |
| Graciela Miller | Director, Infrastructure and Operations | Runs the recovery; may declare | De Pere | 920-555-0114 | May declare |
| Svetlana Mason | Director, Information Security | Security sign-off; VaultKeeper owner | Appleton | 920-555-0121 |   |
| Ethan Stallworth | Senior Storage and Backup Engineer | Backup server, restores, replicas | Green Bay | 920-555-0132 | First at Madison |
| SYS-ENG-4 | Systems Engineer | Restores, virtual machines | Howard | 920-555-0135 | Second for restores |
| SYS-ENG-5 | Systems Engineer | Virtual machines, Windows | Oshkosh | 920-555-0136 |   |
| Kelly Vandenberg | Network and Directory Engineer | Firewall, plant network hub, directory, sign-in | Green Bay | 920-555-0138 | Only person trained on the directory restore |
| NET-ENG-2 | Network Engineer | Firewall, plant network hub | Kaukauna | 920-555-0139 |   |
| Igor Moore | Senior Database Administrator | Oracle (ERP, MilkLedger, DemandSight) | Suamico | 920-555-0143 | Only Oracle DBA |
| DBA-2 | Database Administrator | SQL Server | Bellevue | 920-555-0144 |   |
| DBA-3 | Database Administrator (contract) | SQL Server | Madison | 608-555-0171 | 40 minutes from Yahara |
| Ama Valdez | Manager, Enterprise Applications | ERP, BusLink, ChronoBatch start and configure | Green Bay | 920-555-0150 |   |
| APP-ENG-2 | Application Engineer | ERP, MilkLedger | Green Bay | 920-555-0151 |   |
| APP-ENG-3 | Application Engineer | WMS, LabelPoint, TMS | De Pere | 920-555-0152 |   |
| APP-ENG-5 | Application Engineer | MES, LIMS, TraceLot | Fond du Lac | 920-555-0154 |   |
| APP-ENG-6 | Application Engineer | EDI, portals | Green Bay | 920-555-0155 |   |
| SEC-ENG-2 | Security Engineer | Logging, endpoint protection | Green Bay | 920-555-0123 |   |
| Adaeze Jordan | VP Operations | Plant decisions | Green Bay | 920-555-0160 | Business contact |
| Jonathan Carlson | Chief Financial Officer | ERP release to users | Allouez | 920-555-0164 | Business contact |
| Distribution Manager, Fluid | Distribution | WMS release to users | Green Bay | 920-555-0168 | Business contact |

**Sheet: Hours and travel**

- Rule
- Emergency work, HR-207: nobody works more than 12 hours in a row. At least 10 hours off before the next shift.
- Green Bay to Yahara, Madison: 2 hours 15 minutes by car. Travel counts as work.
- Yahara gives us 14 seats. Everyone else works from home or a plant once remote access is up.
- Remote access at Madison: 300 people at a time.
- First call goes out by Teams group call from the on-duty manager. Mobiles are the backup.

## storage\_protection\_report\_2026-07-10.pdf

[Open the file](inputs/storage_protection_report_2026-07-10.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Storage protection report · 2026-07-10 · Internal
Page 1
Storage protection report
Bay Settlement Dairy Cooperative. Printed 2026-07-10 07:12 from CopyForge and the array manager. Printed by
E. Stallworth.
1. Summary
Item
State
Last checked
Replication groups
2 of 2 healthy
2026-07-10 07:10
Nightly backup jobs, last run
27 of 27 succeeded
2026-07-10 06:55
Copies to Madison, night of July 8
27 of 27 succeeded
2026-07-10 06:55
Madison repository
238 TB used of 320 TB
2026-07-10 07:00
Madison replica array
28.9 TB used of 42.0 TB
2026-07-10 07:00
2. Replication group ERP-CG
Source SAS-1, Ashwaubenon. Target MSN-ARRAY, Madison. Mode: asynchronous, one consistent point for all
members. The target keeps the current image only. State: Healthy.
Member
Size (TB)
Used (TB)
State
Joined group
ERP-DATA01
3.0
2.6
In sync
2021-09-18
ERP-DATA02
3.0
2.5
In sync
2021-09-18
ERP-DATA03
3.0
2.4
In sync
2021-09-18
ERP-DATA04
3.0
2.3
In sync
2021-09-18
ERP-DATA05
3.0
2.1
In sync
2021-09-18
ERP-DATA06
3.0
1.9
In sync
2021-09-18
ERP-APP01
1.5
1.1
In sync
2021-09-18
Delay, last 30 days
Minutes
Average
11
Longest (2026-06-30, 23:40, month end)
38
3. Replication group FILES-CG
Source SAS-2, Ashwaubenon. Target MSN-ARRAY, Madison. Same mode. State: Healthy.
Member
Size (TB)
Used (TB)
State
Joined group
FS-DATA01
5.0
4.1
In sync
2021-10-02
FS-DATA02
5.0
3.8
In sync
2021-10-02
FS-DATA03
5.0
3.4
In sync
2021-10-02
FS-DATA04
5.0
2.7
In sync
2021-10-02
Delay, last 30 days
Minutes
Average
16
Longest (2026-06-12, 02:15)
52

--- page 2 of 2 ---
Storage protection report · 2026-07-10 · Internal
Page 2
4. Replication events, last 12 months
Time
Group
Event
2025-08-09 03:12
FILES-CG
Link slow. Delay 71 minutes. Cleared 05:40
2025-10-18 11:09
ERP-CG
Target image opened for exercise. Delay grew while open
2025-10-19 14:20
ERP-CG
Target image closed. Resynchronized 18:55
2025-12-14 01:05
FILES-CG
Array firmware. Paused 22 minutes
2026-02-21 23:46
ERP-CG
Member ERP-LOG01 removed by ethan.stallworth. Volume retired
2026-02-22 00:31
ERP-CG
Resynchronized. 7 of 7 members healthy
2026-05-03 02:10
Both
Private line maintenance. Paused 40 minutes
5. Madison private line
Measure, June 2026
Value
Capacity
1,000 Mbps
Average use
41%
Busiest hour (nightly copies, 23:00 to 09:00)
83%
09:30 to 19:00 average
14%
6. Backup settings
Setting
Value
Management server
ASH-BKP01, Ashwaubenon. Configuration export nightly to the same server
First copy
Ashwaubenon repository ASH-REPO, 30 days
Second copy
Madison repository MSN-REPO. Starts when the first copy ends. A restore point can be used
at Madison once its copy has finished. 30 days, then deleted by schedule. Deletion runs daily
at 12:00 from the repository itself
Other copies
None
Encryption
AES-256, both repositories. Passphrase last changed 2026-03-19. Stored: VaultKeeper, entry
BKP-REPO
Repository type
Deduplicating
Restore-point lock
None
ERP job
All ERP volumes, database-consistent, with redo and archive logs. Nightly at 22:00
MilkLedger and DemandSight jobs
Database-consistent, with archive logs
SQL Server jobs
Database-consistent
WMS-LOG-HOURLY
ASH-REPO only, seven days
7. Open tickets
SP-77120: enlarge GEN-VM01, low priority. SP-77204: replace fan tray, SAS-2 shelf 3, part on order. SP-77231:
MSN-REPO deletion job left two expired chains, cleared July 6.
```

## yahara\_recovery\_services\_agreement.pdf

[Open the file](inputs/yahara_recovery_services_agreement.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Agreement YRS-2023-0418
Page 1
RECOVERY SERVICES AGREEMENT
Agreement No. YRS-2023-0418. This Agreement is between Yahara Recovery Services, LLC, 4410 Femrite
Court, Madison, Wisconsin ("Yahara"), and Bay Settlement Dairy Cooperative, Ashwaubenon, Wisconsin
("Subscriber"). It takes effect October 1, 2023 and runs through September 30, 2028.
1. Definitions
1.1 "Disaster" means an unplanned event that leaves Subscriber unable to use its Primary Site. 1.2 "Primary Site"
means the data center at Subscriber's headquarters, Ashwaubenon. 1.3 "Recovery Floor" means the shared
computing area at Yahara's Madison facility. 1.4 "Cage" means the locked space assigned to Subscriber alone,
where Subscriber keeps its own equipment in continuous operation. 1.5 "Declaration" means notice of a Disaster
given under Section 3.
2. Services
2.1 Yahara will keep available the Contracted Configuration in Exhibit A. 2.2 The Contracted Configuration is
drawn from equipment shared among subscribers. The Cage and the equipment in it are not shared. 2.3 Yahara
supplies hosts with a hypervisor installed and storage attached. Subscriber supplies everything above the
hypervisor. 2.4 If a host fails while in Subscriber's use, Yahara will replace it within thirty minutes from its
reserve. Subscriber need not hold a host idle for that purpose.
3. Declaration
3.1 A Declaration may be made only by a person named in Exhibit B, by telephone to Yahara's operations desk,
which is staffed at all hours. 3.2 Yahara will hand over the Contracted Configuration within four (4) hours after it
receives the Declaration. 3.3 Where more than one subscriber declares, Yahara will serve them in the order their
Declarations are received. Yahara may not assign more than its total capacity, and a later subscriber may be
offered equipment at another Yahara facility. 3.4 A Declaration made in good faith and withdrawn within six
hours incurs half of the Declaration fee.
4. Occupancy
4.1 The Declaration fee covers forty-two (42) days of use. 4.2 Subscriber may extend to a total of ninety (90) days
by notice before day 30, unless another subscriber has declared and needs the equipment. 4.3 At the end of
occupancy Subscriber must remove or erase its data. Yahara will wipe all storage assigned to Subscriber within 24
hours after that. Equipment in the Cage is not affected.
5. Testing
5.1 Subscriber may use the Contracted Configuration for one test of up to 48 hours in each contract year. The
contract year begins October 1. 5.2 Tests are booked at least 45 days ahead. Open weekends are listed in Exhibit
C. 5.3 A test is ended without liability if another subscriber declares. 5.4 A Cage network may be isolated from
the Primary Site for a test on request.
6. Subscriber responsibilities
6.1 Subscriber is responsible for its data, its software licenses, its passwords and keys, and the compatibility of its
systems with the Contracted Configuration. Yahara holds no Subscriber password or key unless Subscriber asks
for the sealed-item service in 6.2. 6.2 On request, and at no charge, Yahara will keep up to ten sealed items for
Subscriber in its vault, released only to a person named in Exhibit B with photo identification. No sealed items are
on deposit as of the effective date.

--- page 2 of 3 ---
Agreement YRS-2023-0418
Page 2
7. Security
7.1 The Recovery Floor is entered by badge and escort. Subscribers may be present at the same time. 7.2
Subscriber's networks on the Recovery Floor are separated from those of other subscribers by Yahara. 7.3
Protecting Subscriber's systems within that separation is Subscriber's responsibility.
8. Fees
8.1 Monthly fee: $31,400. 8.2 Declaration fee: $85,000. 8.3 Use after day 42: $9,200 a day. 8.4 Fees rise by three
percent each October 1.
9. Limits
9.1 Yahara's liability is limited to twelve months of fees, except for willful misconduct. 9.2 Yahara is not liable
for loss of milk, product or profit. 9.3 Neither party is liable for delay caused by an event beyond its control,
except that an event at the Primary Site does not excuse Yahara.
10. General
10.1 Wisconsin law governs. 10.2 Changes must be in writing and signed by both parties. 10.3 Notices go to the
addresses above.

--- page 3 of 3 ---
Agreement YRS-2023-0418
Page 3
EXHIBIT A: CONTRACTED CONFIGURATION
Item
Quantity
Hosts
7, each with 48 cores and 512 GB of memory
Memory kept by the hypervisor on each host
6 percent. Not available to Subscriber
Processor sharing
Up to five virtual processors per core
Memory sharing
None. Memory may not be assigned beyond what is installed
Storage
60 TB usable
Largest single virtual machine
480 GB of memory
Network
2 × 10 Gbps from the Recovery Floor to the Cage
Work area
14 seats with telephones
Additional hosts
By amendment at prevailing rates
EXHIBIT B: PERSONS WHO MAY DECLARE
Name
Title
Beverly Stone
VP Information Systems
Graciela Miller
Director, Infrastructure and Operations
Updated by letter February 9, 2025.
EXHIBIT C: OPEN TEST WEEKENDS, 2026
Weekend
State on July 6, 2026
August 22–23
Taken
September 12–13
Open
September 26–27
Open
October 17–18
Open (next contract year)
November 7–8
Open (next contract year)
For Yahara Recovery Services, LLC: signed, Operations Director, September 12, 2023
For Bay Settlement Dairy Cooperative: signed, Beverly Stone, VP Information Systems, September 14, 2023
```
