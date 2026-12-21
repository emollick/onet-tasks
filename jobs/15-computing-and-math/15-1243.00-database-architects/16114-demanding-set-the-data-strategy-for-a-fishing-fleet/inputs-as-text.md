# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_business\_requirements\_v3.docx

[Open the file](inputs/01_business_requirements_v3.docx) · Word document, 39 KB

#### LotLine data: what the business needs

Version 3, 12 March 2026. Collected by Tamika Moretti from one meeting with each owner. The wording is the owner's.

LotLine runs our six catcher-processors, the plants at Dutch Harbor, Kodiak and Naknek, and the cold store and reprocessing lines in Bellingham. It records hauls, production lots, holds, inventory, transfers and quota. Every site has its own copy of the database, and SQL Server merge replication keeps the copies and Central in Seattle in step.

| **No.** | **Owner**                               | **Rank** | **Requirement**                                                                                                                                                                                           |
|---------|-----------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-01   | Igor Marshall, Fleet Operations         | Must     | Every ship and plant keeps recording hauls, lots, checks, packing and transfers with no link to shore, for as long as the link is down. Factory and bridge never wait for Seattle.                        |
| BR-02   | Tyrone Padilla, Quota and Compliance    | Must     | We never exceed a company allocation, pollock or Chinook. The bridge sees the live company balance at all times. LotLine refuses any haul that would take us over.                                        |
| BR-03   | Glenda Salazar, Quality and Food Safety | Must     | When my team places a hold it takes effect at every site within 15 minutes. No lot leaves our custody while it is on hold.                                                                                |
| BR-04   | Glenda Salazar, Quality and Food Safety | Must     | Given any lot or haul, we can list everything it came from, everything it went into, where it is now and who received it. Complete within 4 hours, including product still aboard.                        |
| BR-05   | Gregory Mason, Controller               | Must     | Month-end inventory for every site as it stood at midnight Seattle time on the last day of the month. On my desk by noon Seattle time on the second business day. Once closed the figure does not change. |
| BR-06   | Glenda Salazar, Quality and Food Safety | Must     | Product specifications and label rules are set in Seattle only. Ships and plants use them, they do not change them.                                                                                       |
| BR-07   | Glenda Salazar, Quality and Food Safety | Must     | Freezer and other critical control point readings are kept in full for two years from production. Every reading, not averages.                                                                            |
| BR-08   | Igor Marshall, Fleet Operations         | Must     | No one touches a ship's systems while she is at sea. Change rules are on the fleet schedule.                                                                                                              |
| BR-09   | Tamika Moretti, Information Systems     | Must     | SQL Server stays. 2026 has no money for database licenses, servers or satellite service beyond what is already in service.                                                                                |
| BR-10   | Tamika Moretti, Information Systems     | Must     | Every site is on the new arrangement before the pollock B season opens on 10 June.                                                                                                                        |
| BR-11   | Glenda Salazar, Quality and Food Safety | Must     | The lot code printed on the case does not change, in format or in content. It is on export health certificates and in customers' systems. Product from last year is still in the market.                  |
| BR-12   | Igor Marshall, Fleet Operations         | Should   | Transfers to a tramper at sea start within 4 hours of the tramper coming alongside. After that we pay demurrage of \$2,600 an hour. About half our trampers come alongside when we have no link.          |
| BR-13   | Gregory Mason, Controller               | Must     | Nothing in LotLine or Central changes during a close freeze.                                                                                                                                              |
| BR-14   | Igor Marshall, Fleet Operations         | Should   | Crew, maintenance and task lists visible ashore the same day when there is a link.                                                                                                                        |

#### Notes from the meetings

- Igor: the ships are paid for by the day. A ship that stops fishing costs about \$110,000 a day. A ship told to wait for a computer will find a way round the computer.

- Tyrone: going over on pollock means a co-op transfer if someone has fish to sell, and a conversation with the agency if not. Going over on Chinook has no such fix. The company has to stop pollock fishing.

- Glenda: the paper copy of the hold list goes aboard at each port call. At sea the ship's quality lead can reach the Seattle duty desk by satellite voice at any hour. The desk is staffed round the clock.

- Glenda: around four lots in five that go on hold are released in the end. The rest are rejected or reworked.

- Gregory: small late corrections posted in the next month are normal in any inventory ledger. Restating a closed month goes to the lenders.

- Gregory: midnight in Seattle is 11 at night on the ships' clocks, except on Northern Tern.

## 02\_lotline\_sites\_and\_tables.xlsx

[Open the file](inputs/02_lotline_sites_and_tables.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| LotLine sites, pulled 16 March 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site | Name | Kind | On LotLine since | Engine | Server clock | Link | LotLine data file, used MB (14 Mar) | Growth, MB per operating day | Remarks |
| HQ | Seattle HQ (Central) | office |   | SQL Server 2019 Standard | Pacific | fiber | 612000 | 410 | Merge publisher and distributor. Subscription retention 14 days. |
| AM | Arctic Meridian | catcher-processor | 2009 | SQL Server 2019 Standard | Alaska | VSAT Ku 1.2m | 41200 | 118 |   |
| UD | Unimak Dawn | catcher-processor | 2012 | SQL Server 2019 Standard | Alaska | VSAT Ku 1.2m | 39800 | 116 | Server replaced Aug 2025, see INC-2025-031. |
| PH | Pacific Halcyon | catcher-processor | 2010 | SQL Server 2019 Standard | Alaska | VSAT Ku 1.2m | 43900 | 121 | Antenna has a known blind arc off the port quarter. |
| BS | Bristol Sentinel | catcher-processor | 2014 | SQL Server 2016 Express SP3 | Alaska | VSAT Ku 1.2m | 5480 | 24 | No grading camera fitted. |
| AC | Aleutian Crest | catcher-processor | 2016 | SQL Server 2019 Standard | Alaska | LEO trial, since Jan 2026 | 37600 | 112 | Trial terminal on loan, goes back at the end of June unless we buy. |
| NT | Northern Tern | catcher-processor | 2026 | SQL Server 2019 Express | Pacific (ship keeps Seattle time) | VSAT Ku 1.2m | 8612 | 22 | Joined Jan 2026 with the Tern Fisheries purchase. Came with site code 07 in LotLine. No grading camera fitted. |
| DH | Dutch Harbor plant | shore plant | 2009 | SQL Server 2019 Standard | Alaska | fiber, since 2023 | 88300 | 140 |   |
| KO | Kodiak plant | shore plant | 2011 | SQL Server 2016 Standard SP3 | Alaska | fiber | 71600 | 95 | Site code 07. |
| NK | Naknek plant | shore plant, summer only | 2013 | SQL Server 2019 Standard | Alaska | microwave | 22100 | 60 | Server powered down outside the season. |
| BL | Bellingham cold store and reprocessing | shore plant | 2015 | SQL Server 2019 Standard | Pacific | fiber | 54100 | 70 | Breading, retail fillet and surimi stick lines. |
| LotLine runs as a full copy at every site. Application code and stored procedures are ours and are the same build everywhere. |   |   |   |   |   |   |   |   |   |
| Growth figures are after the roll-off job has run. Vessels and plants keep 21 days of FreezerProbeReading, FlowScaleReading and GradeImage. Central keeps everything. |   |   |   |   |   |   |   |   |   |
| All \*Local columns are datetime, server clock, no offset stored. |   |   |   |   |   |   |   |   |   |
| Every bridge has a satellite voice handset. It is voice only and is not part of the LotLine network. |   |   |   |   |   |   |   |   |   |
| Free disk on every vessel server is above 400 GB. |   |   |   |   |   |   |   |   |   |

**Sheet: Tables**

| LotLine tables in the merge publication |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Schema | Table | What it holds | Written by (design doc, build 4.0) | Rows per day, one catcher-processor fishing | Bytes per row on the wire (measured, merge traffic) | Bytes per row stored, with indexes | Replicated today |
| fish | Haul | One row per haul: gear times, position, tonnage, bycatch count | Vessel | 4.6 | 2100 | 900 | both ways |
| fish | HaulSpecies | Species composition per haul | Vessel | 41 | 420 | 160 | both ways |
| fish | HaulSampleLength | Length frequency samples | Vessel | 900 | 180 | 60 | both ways |
| fish | QuotaBalance | One row per allocation. Remaining is reduced as hauls post | Vessel, HQ | 4.6 | 600 | 180 | both ways |
| fish | QuotaAccount | Allocations, seasons, co-op transfers | HQ | 0.1 | 700 | 300 | both ways |
| fish | PlanningLimit | Daily and season limits used by the haul pre-check | HQ | 0.5 | 400 | 160 | both ways |
| fish | GearSet | Net and door configuration per tow | Vessel | 4.6 | 900 | 400 | both ways |
| fish | GearItem | Nets, doors, sensors | HQ | 0.2 | 500 | 240 | both ways |
| fish | FishTicketExport | Staging for agency landing reports | Vessel, Plant | 6 | 3800 | 2100 | both ways |
| lot | LotMaster | One row per lot: code, product, weight, cases, location, grade, market, hold status | Vessel, Plant, HQ | 58 | 1450 | 620 | both ways |
| lot | LotInput | Which hauls or lots went into which lot | Vessel, Plant | 96 | 320 | 110 | both ways |
| lot | LotNote | Free text remarks on a lot | Vessel, Plant, HQ | 5 | 900 | 400 | both ways |
| lot | PalletTag | Pallet to lot | Vessel, Plant | 410 | 260 | 90 | both ways |
| lot | CaseScan | One row per case at palletizing | Vessel, Plant | 7900 | 210 | 64 | both ways |
| lot | InventoryOnHand | Running kg and cases per site, product, hold | Vessel, Plant, HQ | 140 | 480 | 140 | both ways |
| lot | InventoryCount | Physical counts | Vessel, Plant | 3 | 380 | 150 | both ways |
| lot | StowPlan | Planned stow by hold | Vessel | 6 | 1200 | 700 | both ways |
| lot | LotCodeCounter | Next sequence by line and day | Vessel, Plant | 60 | 220 | 60 | both ways |
| ship | TransferHeader | One row per movement off a site: parties, times, seals, receipt status | Vessel, Plant, HQ | 0.4 | 1900 | 800 | both ways |
| ship | TransferLine | Lots on a transfer | Vessel, Plant | 26 | 420 | 140 | both ways |
| ship | ReeferUnit | Containers | HQ | 0.2 | 380 | 160 | both ways |
| ship | HealthCertificate | Export certificates and the lot codes on them | HQ | 1.1 | 5200 | 3900 | both ways |
| ship | Carrier | Trampers and truckers | HQ | 0 | 600 | 260 | both ways |
| sales | CustomerOrder | Orders | HQ | 2 | 1500 | 700 | both ways |
| sales | CustomerOrderLine | Order lines and lot allocation | HQ | 14 | 620 | 260 | both ways |
| sales | Customer | Customers | HQ | 0.1 | 900 | 500 | both ways |
| sales | CustomerContact | Contacts | HQ | 0.1 | 500 | 240 | both ways |
| sales | PriceList | Prices by product and market | HQ | 3 | 260 | 100 | both ways |
| sales | SalesForecast | Weekly forecast | HQ | 9 | 300 | 110 | both ways |
| spec | Product | Product master | HQ | 0 | 1100 | 500 | both ways |
| spec | ProductSpec | Moisture, glaze, tare and size targets per product | HQ | 0.6 | 2400 | 1300 | both ways |
| spec | LabelRule | Label template and allergen text by market | HQ | 0.3 | 3100 | 1900 | both ways |
| spec | PackBom | Cartons, liners, straps per product | HQ | 0.1 | 700 | 300 | both ways |
| spec | MarketCode | Code list | HQ | 0 | 200 | 60 | both ways |
| spec | GradeCode | Code list | HQ | 0 | 200 | 60 | both ways |
| spec | SpeciesCode | Code list | HQ | 0 | 200 | 60 | both ways |
| qa | CcpLimit | Critical limits by step and product | HQ | 0 | 600 | 220 | both ways |
| qa | CcpCheck | Operator checks at each critical control point | Vessel, Plant | 260 | 380 | 130 | both ways |
| qa | CcpDeviation | Deviation and corrective action | Vessel, Plant | 0.7 | 2600 | 1500 | both ways |
| qa | FreezerProbeReading | 84 probes, one reading each every 5 seconds | Vessel, Plant | 1451520 | 118 | 46 | both ways |
| qa | FlowScaleReading | In-line scale readings | Vessel, Plant | 620000 | 120 | 52 | both ways |
| qa | GradeImage | Grading camera stills, varbinary | Vessel | 2700 | 296000 | 291000 | both ways |
| qa | LabSample | Samples taken | Vessel, Plant | 11 | 520 | 210 | both ways |
| qa | LabResult | Results from the Seattle lab | HQ | 30 | 460 | 190 | both ways |
| qa | HoldHistory | Unused since build 4.2, zero rows since 2021 | none | 0 | 0 | 0 | both ways |
| qa | SanitationLog | Pre-op and wash-down checks | Vessel, Plant | 48 | 420 | 160 | both ways |
| maint | Equipment | Equipment register | HQ | 0.2 | 800 | 380 | both ways |
| maint | WorkOrder | Maintenance jobs | Vessel, Plant, HQ | 7 | 1400 | 650 | both ways |
| maint | MeterReading | Engine and compressor hours | Vessel, Plant | 96 | 160 | 52 | both ways |
| maint | SparePartStock | Running count of spares by site | Vessel, Plant, HQ | 8 | 320 | 120 | both ways |
| crew | CrewMember | Crew master from payroll | HQ | 0.4 | 900 | 420 | both ways |
| crew | CrewAssignment | Who is on which vessel or line | HQ | 3 | 320 | 120 | both ways |
| crew | CrewTask | Task list | Vessel, Plant, HQ | 130 | 420 | 170 | both ways |
| crew | ShiftHours | Hours by person | Vessel, Plant | 262 | 240 | 80 | both ways |
| sys | Site | Site codes, names | HQ | 0 | 300 | 120 | both ways |
| sys | AppUser | Logins and roles | HQ | 0.5 | 420 | 200 | both ways |
| sys | AuditTrail | Every screen save, before and after | Vessel, Plant, HQ | 5200 | 940 | 610 | both ways |
| sys | ReportCache | Rendered report pages, rebuilt on demand | Vessel, Plant, HQ | 220 | 61000 | 60000 | both ways |

… (4 more rows in the original file)

## 03\_fleet\_and\_plant\_schedule\_2026.xlsx

[Open the file](inputs/03_fleet_and_plant_schedule_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Port calls**

| Port calls, April to September 2026, rev 7 (local time) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Vessel | Call | Port | All fast | Sails | Hours alongside | Why | Remarks |
| AM | 1 | Dutch Harbor | 2026-04-12 10:00 | 2026-04-13 20:00 | 34 | End of A season offload |   |
| AM | 2 | Seattle, Lake Union yard | 2026-04-19 09:00 | 2026-06-02 12:00 | 1059 | Yard period | Main switchboard renewal. Ship is dark from arrival and the servers come ashore. Power and server room handed back Fri 22 May 07:00. |
| AM | 3 | Dutch Harbor | 2026-06-08 06:00 | 2026-06-09 16:00 | 34 | Bunkers, observers |   |
| AM | 4 | Dutch Harbor | 2026-07-11 06:00 | 2026-07-12 14:00 | 32 | Offload |   |
| AM | 5 | Dutch Harbor | 2026-08-06 06:00 | 2026-08-07 16:00 | 34 | Offload |   |
| UD | 6 | Dutch Harbor | 2026-04-09 07:00 | 2026-04-10 14:00 | 31 | End of A season offload |   |
| UD | 7 | Seattle, Pier 91 | 2026-04-16 08:00 | 2026-05-29 12:00 | 1036 | Lay-up | Shore power throughout. |
| UD | 8 | Dutch Harbor | 2026-06-08 18:00 | 2026-06-09 20:00 | 26 | Bunkers, observers |   |
| UD | 9 | Dutch Harbor | 2026-07-14 06:00 | 2026-07-15 14:00 | 32 | Offload |   |
| PH | 10 | Dutch Harbor | 2026-04-13 06:00 | 2026-04-15 12:00 | 54 | Offload, then flatfish |   |
| PH | 11 | Dutch Harbor | 2026-05-19 06:00 | 2026-05-22 06:00 | 72 | Flatfish offload, freezer survey | Shore power booked. |
| PH | 12 | Dutch Harbor | 2026-06-08 20:00 | 2026-06-10 06:00 | 34 | Bunkers, observers |   |
| PH | 13 | Dutch Harbor | 2026-07-17 06:00 | 2026-07-18 12:00 | 30 | Offload |   |
| BS | 14 | Dutch Harbor | 2026-04-17 06:00 | 2026-04-18 12:00 | 30 | Offload, then flatfish |   |
| BS | 15 | Dutch Harbor | 2026-05-20 18:00 | 2026-05-22 06:00 | 36 | Flatfish offload |   |
| BS | 16 | Dutch Harbor | 2026-06-01 06:00 | 2026-06-04 06:00 | 72 | Crew change, stores | Last call before the B season. Sails for the grounds direct. |
| BS | 17 | Dutch Harbor | 2026-07-09 06:00 | 2026-07-10 12:00 | 30 | Offload |   |
| BS | 18 | Dutch Harbor | 2026-08-10 06:00 | 2026-08-13 06:00 | 72 | Offload, class survey | Shore power booked. |
| AC | 19 | Dutch Harbor | 2026-04-11 12:00 | 2026-04-12 20:00 | 32 | End of A season offload |   |
| AC | 20 | Bellingham, Fairhaven yard | 2026-04-20 08:00 | 2026-05-14 16:00 | 584 | Yard period | Shafts and tail seals. On generator hire for lighting only until shore power Thu 7 May 07:00. Sails for Alaska from the yard. |
| AC | 21 | Dutch Harbor | 2026-06-09 04:00 | 2026-06-10 04:00 | 24 | Bunkers, observers |   |
| AC | 22 | Dutch Harbor | 2026-07-20 06:00 | 2026-07-21 14:00 | 32 | Offload |   |
| NT | 23 | Seattle, Pier 91 | 2026-04-08 08:00 | 2026-04-10 10:00 | 50 | End of A season offload | Then at anchor off Port Angeles, crew off, generators down. |
| NT | 24 | Seattle, Pier 91 | 2026-05-08 08:00 | 2026-05-11 10:00 | 74 | Crew up, stores | Sails for the whiting grounds. Whiting opens 15 May. |
| NT | 25 | Westport, WA | 2026-07-12 06:00 | 2026-07-13 10:00 | 28 | Offload |   |
| NT | 26 | Dutch Harbor | 2026-09-08 06:00 | 2026-09-11 12:00 | 78 | Offload, change to pollock gear | Starts on pollock Sat 12 September. |
| Vessels are fishing or on passage between calls. Dates after June move with the fish, the length of call does not. |   |   |   |   |   |   |   |
| NT stays on A-season pollock until Sunday 5 April. She does not fish between then and 15 May. |   |   |   |   |   |   |   |

**Sheet: Plants**

| Plant calendar 2026 |   |   |   |   |
|---|---|---|---|---|
| Site | Plant | Calendar | When systems can be changed | Travel for a tech |
| BL | Bellingham | In production Mon to Sat all year. Lines idle Sundays. | Any Sunday | Drive from Seattle |
| KO | Kodiak | In production to Fri 24 April. Shut 25 April to 3 June. In production again from Thu 4 June. | While shut | 1 day each way from Seattle |
| DH | Dutch Harbor | In production to Sat 18 April. Shut 19 April to 7 June. In production again from Mon 8 June. | While shut | 2 days each way from Seattle, weather |
| NK | Naknek | Power back on Tue 26 May. Salmon lock from Mon 1 June to Sat 8 August: nothing is touched. | Power on, outside the lock | 2 days each way from Seattle or Dutch Harbor |

**Sheet: Change rules**

| Change rules in force |   |
|---|---|
| Rule | Text |
| CHG-1 | Vessel systems are changed only when the ship is alongside with ship or shore power on the server room and a qualified field tech aboard. |
| CHG-2 | A vessel changeover takes 36 hours of work, then 12 hours of watching with the tech still aboard. The ship does not sail inside those 48 hours. |
| CHG-3 | A plant changeover takes 24 hours with the lines stopped, tech on site. |
| CHG-4 | A new LotLine build goes to one site first. It runs there for 14 calendar days, with at least 10 days of real production in them, before any other site gets it. |
| CHG-5 | Nothing is changed at any site or on Central during a finance close freeze. No waivers. Lenders' auditors test this control. |
| CHG-6 | One build at a time goes to the ships. Igor Marshall has agreed to one new build per ship before the B season, not two. |
| CHG-7 | Qualified field techs are Jack Diaz and Raymond Cook. Both are based in Seattle. One tech per changeover. Samuel Jensen's developers support from Seattle and do not travel. |

**Sheet: Close freezes**

| Finance close freezes 2026 (both days included) |   |   |
|---|---|---|
| Close | First day frozen | Last day frozen |
| April close | 2026-04-29 | 2026-05-05 |
| May close | 2026-05-28 | 2026-06-03 |
| June close | 2026-06-29 | 2026-07-06 |
| July close | 2026-07-30 | 2026-08-05 |
| August close | 2026-08-28 | 2026-09-03 |
| September close | 2026-09-29 | 2026-10-05 |

**Sheet: Field techs**

| Field tech availability, April to September 2026 |   |   |
|---|---|---|
| Tech | Availability | Remarks |
| Jack Diaz | Available all period |   |
| Raymond Cook | On leave Sat 16 May to Sun 31 May, both days included | Booked, family wedding |
| Travel: Seattle to Bellingham same day. Seattle to Kodiak 1 day. Seattle to Dutch Harbor 2 days. Dutch Harbor to Kodiak 2 days via Anchorage. |   |   |

## 04\_vessel\_link\_log\_2026A.csv

[Open the file](inputs/04_vessel_link_log_2026A.csv) · CSV table, 129 KB

| session | vessel | terminal | start\_utc | end\_utc | modem\_state | lotline\_class\_up\_kbps | bytes\_up | bytes\_down | modem\_reason |
|---|---|---|---|---|---|---|---|---|---|
| AM-00001 | AM | VSAT Ku 1.2m | 2026-01-18T00:28:00Z | 2026-01-18T01:31:55Z | UP | 181.9 | 87198312 | 13230675 |   |
| AM-00002 | AM | VSAT Ku 1.2m | 2026-01-18T01:31:55Z | 2026-01-18T02:11:02Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00003 | AM | VSAT Ku 1.2m | 2026-01-18T02:11:02Z | 2026-01-18T21:22:52Z | UP | 152.9 | 1320864875 | 117304680 |   |
| AM-00004 | AM | VSAT Ku 1.2m | 2026-01-18T21:22:52Z | 2026-01-19T05:06:53Z | DOWN | 0.0 | 0 | 0 | rain/ice fade |
| AM-00005 | AM | VSAT Ku 1.2m | 2026-01-19T05:06:53Z | 2026-01-20T01:04:08Z | UP | 144.2 | 1294825875 | 165549977 |   |
| AM-00006 | AM | VSAT Ku 1.2m | 2026-01-20T01:04:08Z | 2026-01-20T01:47:36Z | DOWN | 0.0 | 0 | 0 | rain/ice fade |
| AM-00007 | AM | VSAT Ku 1.2m | 2026-01-20T01:47:36Z | 2026-01-21T01:48:42Z | UP | 143.0 | 1545579750 | 207464141 |   |
| AM-00008 | AM | VSAT Ku 1.2m | 2026-01-21T01:48:42Z | 2026-01-21T05:49:02Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00009 | AM | VSAT Ku 1.2m | 2026-01-21T05:49:02Z | 2026-01-21T16:00:39Z | UP | 131.7 | 604124362 | 90011739 |   |
| AM-00010 | AM | VSAT Ku 1.2m | 2026-01-21T16:00:39Z | 2026-01-21T19:02:13Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00011 | AM | VSAT Ku 1.2m | 2026-01-21T19:02:13Z | 2026-01-22T04:09:49Z | UP | 132.0 | 542124000 | 60342098 |   |
| AM-00012 | AM | VSAT Ku 1.2m | 2026-01-22T04:09:49Z | 2026-01-22T05:01:50Z | DOWN | 0.0 | 0 | 0 | rain/ice fade |
| AM-00013 | AM | VSAT Ku 1.2m | 2026-01-22T05:01:50Z | 2026-01-22T17:35:14Z | UP | 128.4 | 725524200 | 68432754 |   |
| AM-00014 | AM | VSAT Ku 1.2m | 2026-01-22T17:35:14Z | 2026-01-22T18:31:49Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00015 | AM | VSAT Ku 1.2m | 2026-01-22T18:31:49Z | 2026-01-22T20:18:05Z | UP | 141.0 | 112377000 | 16674215 |   |
| AM-00016 | AM | VSAT Ku 1.2m | 2026-01-22T20:18:05Z | 2026-01-22T21:39:08Z | DOWN | 0.0 | 0 | 0 | blockage - heading |
| AM-00017 | AM | VSAT Ku 1.2m | 2026-01-22T21:39:08Z | 2026-01-23T05:31:35Z | UP | 172.6 | 611586525 | 62237135 |   |
| AM-00018 | AM | VSAT Ku 1.2m | 2026-01-23T05:31:35Z | 2026-01-23T05:48:11Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00019 | AM | VSAT Ku 1.2m | 2026-01-23T05:48:11Z | 2026-01-23T15:59:31Z | UP | 145.3 | 666200500 | 78355288 |   |
| AM-00020 | AM | VSAT Ku 1.2m | 2026-01-23T15:59:31Z | 2026-01-23T16:58:18Z | DOWN | 0.0 | 0 | 0 | rain/ice fade |
| AM-00021 | AM | VSAT Ku 1.2m | 2026-01-23T16:58:18Z | 2026-01-24T00:54:41Z | UP | 154.5 | 552009187 | 61719828 |   |
| AM-00022 | AM | VSAT Ku 1.2m | 2026-01-24T00:54:41Z | 2026-01-24T01:06:45Z | DOWN | 0.0 | 0 | 0 | beam handover |
| AM-00023 | AM | VSAT Ku 1.2m | 2026-01-24T01:06:45Z | 2026-01-24T02:28:04Z | UP | 154.7 | 94347662 | 13333687 |   |
| AM-00024 | AM | VSAT Ku 1.2m | 2026-01-24T02:28:04Z | 2026-01-24T03:33:31Z | DOWN | 0.0 | 0 | 0 | beam handover |
| AM-00025 | AM | VSAT Ku 1.2m | 2026-01-24T03:33:31Z | 2026-01-24T17:19:35Z | UP | 127.3 | 788687150 | 93728311 |   |
| AM-00026 | AM | VSAT Ku 1.2m | 2026-01-24T17:19:35Z | 2026-01-24T18:22:49Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00027 | AM | VSAT Ku 1.2m | 2026-01-24T18:22:49Z | 2026-01-25T02:57:32Z | UP | 142.8 | 551261550 | 52584982 |   |
| AM-00028 | AM | VSAT Ku 1.2m | 2026-01-25T02:57:32Z | 2026-01-25T05:06:19Z | DOWN | 0.0 | 0 | 0 | beam handover |
| AM-00029 | AM | VSAT Ku 1.2m | 2026-01-25T05:06:19Z | 2026-01-25T13:02:24Z | UP | 101.6 | 362775500 | 33337367 |   |
| AM-00030 | AM | VSAT Ku 1.2m | 2026-01-25T13:02:24Z | 2026-01-25T14:09:57Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00031 | AM | VSAT Ku 1.2m | 2026-01-25T14:09:57Z | 2026-01-25T18:57:00Z | UP | 177.4 | 381920025 | 58075779 |   |
| AM-00032 | AM | VSAT Ku 1.2m | 2026-01-25T18:57:00Z | 2026-01-25T19:22:14Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00033 | AM | VSAT Ku 1.2m | 2026-01-25T19:22:14Z | 2026-01-26T03:07:13Z | UP | 151.0 | 526593625 | 53055864 |   |
| AM-00034 | AM | VSAT Ku 1.2m | 2026-01-26T03:07:13Z | 2026-01-26T07:06:46Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00035 | AM | VSAT Ku 1.2m | 2026-01-26T07:06:46Z | 2026-01-26T18:51:25Z | UP | 185.4 | 979815825 | 154204060 |   |
| AM-00036 | AM | VSAT Ku 1.2m | 2026-01-26T18:51:25Z | 2026-01-26T20:41:57Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00037 | AM | VSAT Ku 1.2m | 2026-01-26T20:41:57Z | 2026-01-26T21:59:45Z | UP | 125.3 | 73112550 | 7515126 |   |
| AM-00038 | AM | VSAT Ku 1.2m | 2026-01-26T21:59:45Z | 2026-01-27T00:04:15Z | DOWN | 0.0 | 0 | 0 | beam handover |
| AM-00039 | AM | VSAT Ku 1.2m | 2026-01-27T00:04:15Z | 2026-01-27T13:33:08Z | UP | 143.6 | 871167350 | 114256746 |   |
| AM-00040 | AM | VSAT Ku 1.2m | 2026-01-27T13:33:08Z | 2026-01-27T17:23:49Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00041 | AM | VSAT Ku 1.2m | 2026-01-27T17:23:49Z | 2026-01-27T18:29:28Z | UP | 159.9 | 78730762 | 10072700 |   |
| AM-00042 | AM | VSAT Ku 1.2m | 2026-01-27T18:29:28Z | 2026-01-28T06:59:28Z | DOWN | 0.0 | 0 | 0 | rain/ice fade |
| AM-00043 | AM | VSAT Ku 1.2m | 2026-01-28T06:59:28Z | 2026-01-29T05:29:22Z | UP | 121.6 | 1231108800 | 190075415 |   |
| AM-00044 | AM | VSAT Ku 1.2m | 2026-01-29T05:29:22Z | 2026-01-29T10:35:08Z | DOWN | 0.0 | 0 | 0 | blockage - heading |
| AM-00045 | AM | VSAT Ku 1.2m | 2026-01-29T10:35:08Z | 2026-01-30T07:31:25Z | UP | 172.8 | 1628143200 | 142889140 |   |
| AM-00046 | AM | VSAT Ku 1.2m | 2026-01-30T07:31:25Z | 2026-01-30T07:54:24Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00047 | AM | VSAT Ku 1.2m | 2026-01-30T07:54:24Z | 2026-01-31T07:39:21Z | UP | 142.7 | 1525052737 | 146464656 |   |
| AM-00048 | AM | VSAT Ku 1.2m | 2026-01-31T07:39:21Z | 2026-01-31T09:07:56Z | DOWN | 0.0 | 0 | 0 | blockage - heading |
| AM-00049 | AM | VSAT Ku 1.2m | 2026-01-31T09:07:56Z | 2026-02-01T11:15:31Z | UP | 117.0 | 1375554375 | 134277473 |   |
| AM-00050 | AM | VSAT Ku 1.2m | 2026-02-01T11:15:31Z | 2026-02-01T12:19:30Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00051 | AM | VSAT Ku 1.2m | 2026-02-01T12:19:30Z | 2026-02-01T21:24:05Z | UP | 173.7 | 709455937 | 59802551 |   |
| AM-00052 | AM | VSAT Ku 1.2m | 2026-02-01T21:24:05Z | 2026-02-02T00:35:59Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00053 | AM | VSAT Ku 1.2m | 2026-02-02T00:35:59Z | 2026-02-02T13:01:12Z | UP | 170.1 | 950710162 | 88717104 |   |
| AM-00054 | AM | VSAT Ku 1.2m | 2026-02-02T13:01:12Z | 2026-02-02T13:31:12Z | DOWN | 0.0 | 0 | 0 | blockage - heading |
| AM-00055 | AM | VSAT Ku 1.2m | 2026-02-02T13:31:12Z | 2026-02-02T15:15:25Z | UP | 159.6 | 124747350 | 11893938 |   |
| AM-00056 | AM | VSAT Ku 1.2m | 2026-02-02T15:15:25Z | 2026-02-02T17:55:53Z | DOWN | 0.0 | 0 | 0 | antenna stow |
| AM-00057 | AM | VSAT Ku 1.2m | 2026-02-02T17:55:53Z | 2026-02-02T18:52:47Z | UP | 151.4 | 64609950 | 5663536 |   |
| AM-00058 | AM | VSAT Ku 1.2m | 2026-02-02T18:52:47Z | 2026-02-02T19:07:43Z | DOWN | 0.0 | 0 | 0 | unknown |
| AM-00059 | AM | VSAT Ku 1.2m | 2026-02-02T19:07:43Z | 2026-02-02T23:48:19Z | UP | 114.9 | 241807050 | 25196756 |   |

… (1,350 more rows in the original file)

## 05\_haul\_log\_2026A.csv

[Open the file](inputs/05_haul_log_2026A.csv) · CSV table, 131 KB

| haul\_no | vessel | gear\_set\_local | haulback\_local | lat | lon | pollock\_t | chinook\_n | recorded\_local | entry |
|---|---|---|---|---|---|---|---|---|---|
| AM-26A-0001 | AM | 2026-01-20 14:30 | 2026-01-20 17:49 | 55.49 | -169.28 | 77.1 | 0 | 2026-01-20 18:43 | BRIDGE |
| AM-26A-0002 | AM | 2026-01-20 19:32 | 2026-01-20 21:21 | 56.25 | -165.63 | 44.8 | 0 | 2026-01-20 21:40 | BRIDGE |
| AM-26A-0003 | AM | 2026-01-20 23:28 | 2026-01-21 01:46 | 55.53 | -165.47 | 83.5 | 0 | 2026-01-21 02:27 | BRIDGE |
| AM-26A-0004 | AM | 2026-01-21 04:13 | 2026-01-21 08:27 | 57.18 | -167.91 | 78.9 | 0 | 2026-01-21 09:16 | BRIDGE |
| AM-26A-0005 | AM | 2026-01-21 10:39 | 2026-01-21 13:31 | 54.68 | -170.19 | 64.4 | 0 | 2026-01-21 13:54 | BRIDGE |
| AM-26A-0006 | AM | 2026-01-21 14:33 | 2026-01-21 17:48 | 57.09 | -167.19 | 88.4 | 1 | 2026-01-21 18:23 | BRIDGE |
| AM-26A-0007 | AM | 2026-01-21 19:49 | 2026-01-21 23:21 | 55.18 | -167.32 | 69.9 | 0 | 2026-01-21 23:43 | BRIDGE |
| AM-26A-0008 | AM | 2026-01-22 01:28 | 2026-01-22 04:13 | 55.99 | -165.8 | 41.8 | 0 | 2026-01-22 05:07 | BRIDGE |
| AM-26A-0009 | AM | 2026-01-22 06:46 | 2026-01-22 08:21 | 56.04 | -170.05 | 57.6 | 0 | 2026-01-22 09:12 | BRIDGE |
| AM-26A-0010 | AM | 2026-01-22 10:23 | 2026-01-22 12:22 | 55.68 | -165.77 | 75.7 | 0 | 2026-01-22 13:05 | BRIDGE |
| AM-26A-0011 | AM | 2026-01-22 15:06 | 2026-01-22 17:33 | 56.27 | -167.33 | 55.7 | 1 | 2026-01-22 17:50 | BRIDGE |
| AM-26A-0012 | AM | 2026-01-22 18:13 | 2026-01-22 21:50 | 55.61 | -170.78 | 38.4 | 3 | 2026-01-22 22:16 | BRIDGE |
| AM-26A-0013 | AM | 2026-01-22 22:58 | 2026-01-23 01:49 | 56.09 | -166.93 | 111.8 | 8 | 2026-01-23 02:14 | BRIDGE |
| AM-26A-0014 | AM | 2026-01-23 03:53 | 2026-01-23 07:23 | 56.72 | -166.72 | 43.7 | 6 | 2026-01-23 08:02 | BRIDGE |
| AM-26A-0015 | AM | 2026-01-23 08:07 | 2026-01-23 10:13 | 57.01 | -165.08 | 103.5 | 6 | 2026-01-23 10:33 | BRIDGE |
| AM-26A-0016 | AM | 2026-01-23 10:56 | 2026-01-23 14:28 | 55.19 | -167.57 | 43.2 | 6 | 2026-01-23 15:15 | BRIDGE |
| AM-26A-0017 | AM | 2026-01-23 15:39 | 2026-01-23 18:26 | 54.69 | -170.86 | 77.1 | 2 | 2026-01-23 19:14 | BRIDGE |
| AM-26A-0018 | AM | 2026-01-23 20:45 | 2026-01-23 23:27 | 57.12 | -166.58 | 44.8 | 2 | 2026-01-24 00:13 | BRIDGE |
| AM-26A-0019 | AM | 2026-01-24 01:38 | 2026-01-24 04:23 | 56.11 | -168.51 | 63.0 | 6 | 2026-01-24 05:02 | BRIDGE |
| AM-26A-0020 | AM | 2026-01-24 07:11 | 2026-01-24 09:51 | 55.74 | -166.68 | 40.6 | 3 | 2026-01-24 10:39 | BRIDGE |
| AM-26A-0021 | AM | 2026-01-24 10:42 | 2026-01-24 13:35 | 55.21 | -168.25 | 61.7 | 2 | 2026-01-24 14:04 | BRIDGE |
| AM-26A-0022 | AM | 2026-01-24 14:41 | 2026-01-24 17:41 | 57.34 | -167.32 | 63.1 | 1 | 2026-01-24 18:29 | BRIDGE |
| AM-26A-0023 | AM | 2026-01-24 18:33 | 2026-01-24 20:29 | 55.89 | -168.83 | 48.4 | 0 | 2026-01-24 21:16 | BRIDGE |
| AM-26A-0024 | AM | 2026-01-24 22:53 | 2026-01-25 01:53 | 57.28 | -168.86 | 54.7 | 1 | 2026-01-25 02:39 | BRIDGE |
| AM-26A-0025 | AM | 2026-01-25 03:32 | 2026-01-25 05:07 | 56.35 | -165.32 | 51.4 | 0 | 2026-01-25 05:43 | BRIDGE |
| AM-26A-0026 | AM | 2026-01-25 05:53 | 2026-01-25 08:13 | 56.66 | -170.43 | 50.9 | 0 | 2026-01-25 08:35 | BRIDGE |
| AM-26A-0027 | AM | 2026-01-25 10:47 | 2026-01-25 12:31 | 56.49 | -167.15 | 44.1 | 1 | 2026-01-25 13:14 | BRIDGE |
| AM-26A-0028 | AM | 2026-01-25 14:30 | 2026-01-25 18:32 | 55.03 | -166.03 | 124.1 | 0 | 2026-01-25 18:51 | BRIDGE |
| AM-26A-0029 | AM | 2026-01-25 19:49 | 2026-01-25 23:34 | 55.38 | -168.85 | 42.1 | 0 | 2026-01-25 23:47 | BRIDGE |
| AM-26A-0030 | AM | 2026-01-26 01:21 | 2026-01-26 03:17 | 56.62 | -170.49 | 84.4 | 0 | 2026-01-26 03:48 | BRIDGE |
| AM-26A-0031 | AM | 2026-01-26 05:00 | 2026-01-26 07:48 | 56.01 | -166.87 | 71.1 | 0 | 2026-01-26 08:33 | BRIDGE |
| AM-26A-0032 | AM | 2026-01-26 08:30 | 2026-01-26 12:31 | 54.66 | -170.75 | 103.6 | 0 | 2026-01-26 13:12 | BRIDGE |
| AM-26A-0033 | AM | 2026-01-26 13:27 | 2026-01-26 17:45 | 57.37 | -169.41 | 64.6 | 0 | 2026-01-26 17:58 | BRIDGE |
| AM-26A-0034 | AM | 2026-01-26 18:44 | 2026-01-26 20:32 | 55.31 | -166.27 | 53.3 | 0 | 2026-01-26 21:24 | BRIDGE |
| AM-26A-0035 | AM | 2026-01-26 22:12 | 2026-01-27 00:32 | 57.25 | -168.04 | 68.1 | 0 | 2026-01-27 01:07 | BRIDGE |
| AM-26A-0036 | AM | 2026-01-27 01:35 | 2026-01-27 04:09 | 55.53 | -168.57 | 88.1 | 0 | 2026-01-27 04:52 | BRIDGE |
| AM-26A-0037 | AM | 2026-01-27 05:05 | 2026-01-27 08:52 | 54.98 | -169.24 | 47.8 | 0 | 2026-01-27 09:35 | BRIDGE |
| AM-26A-0038 | AM | 2026-01-27 11:31 | 2026-01-27 13:56 | 56.07 | -168.67 | 80.7 | 0 | 2026-01-27 14:27 | BRIDGE |
| AM-26A-0039 | AM | 2026-01-27 16:10 | 2026-01-27 18:10 | 57.08 | -169.53 | 85.8 | 3 | 2026-01-27 18:54 | BRIDGE |
| AM-26A-0040 | AM | 2026-01-27 19:29 | 2026-01-27 22:03 | 55.97 | -167.32 | 38.5 | 2 | 2026-01-27 22:45 | BRIDGE |
| AM-26A-0041 | AM | 2026-01-27 23:26 | 2026-01-28 03:14 | 56.1 | -168.24 | 49.6 | 1 | 2026-01-28 03:34 | BRIDGE |
| AM-26A-0042 | AM | 2026-01-28 05:52 | 2026-01-28 08:17 | 54.74 | -166.87 | 36.9 | 1 | 2026-01-28 08:51 | BRIDGE |
| AM-26A-0043 | AM | 2026-01-28 10:57 | 2026-01-28 13:04 | 55.77 | -164.26 | 42.5 | 1 | 2026-01-28 13:27 | BRIDGE |
| AM-26A-0044 | AM | 2026-01-28 15:21 | 2026-01-28 17:15 | 56.07 | -168.88 | 69.4 | 0 | 2026-01-28 17:48 | BRIDGE |
| AM-26A-0045 | AM | 2026-01-28 18:51 | 2026-01-28 21:47 | 56.0 | -167.0 | 64.5 | 0 | 2026-01-28 22:01 | BRIDGE |
| AM-26A-0046 | AM | 2026-01-29 00:00 | 2026-01-29 03:06 | 54.61 | -166.25 | 65.8 | 0 | 2026-01-29 03:38 | BRIDGE |
| AM-26A-0047 | AM | 2026-01-29 04:02 | 2026-01-29 07:11 | 56.92 | -168.18 | 94.3 | 0 | 2026-01-29 07:31 | BRIDGE |
| AM-26A-0048 | AM | 2026-01-29 09:45 | 2026-01-29 13:14 | 55.5 | -170.67 | 47.8 | 0 | 2026-01-29 13:27 | BRIDGE |
| AM-26A-0049 | AM | 2026-01-29 14:47 | 2026-01-29 17:27 | 55.47 | -170.21 | 51.4 | 1 | 2026-01-29 17:53 | BRIDGE |
| AM-26A-0050 | AM | 2026-01-29 18:47 | 2026-01-29 22:47 | 55.71 | -170.73 | 128.0 | 1 | 2026-01-29 23:02 | BRIDGE |
| AM-26A-0051 | AM | 2026-01-29 23:58 | 2026-01-30 01:51 | 55.52 | -165.38 | 85.8 | 0 | 2026-01-30 02:26 | BRIDGE |
| AM-26A-0052 | AM | 2026-01-30 02:49 | 2026-01-30 06:17 | 56.12 | -164.78 | 61.5 | 1 | 2026-01-30 06:50 | BRIDGE |
| AM-26A-0053 | AM | 2026-01-30 08:53 | 2026-01-30 11:01 | 56.13 | -168.62 | 75.1 | 0 | 2026-01-30 11:41 | BRIDGE |
| AM-26A-0054 | AM | 2026-01-30 13:49 | 2026-01-30 15:31 | 55.06 | -167.83 | 83.8 | 0 | 2026-01-30 15:56 | BRIDGE |
| AM-26A-0055 | AM | 2026-01-30 17:02 | 2026-01-30 19:39 | 54.88 | -166.77 | 45.5 | 0 | 2026-01-30 19:55 | BRIDGE |
| AM-26A-0056 | AM | 2026-01-30 21:52 | 2026-01-31 01:36 | 56.22 | -166.91 | 68.7 | 0 | 2026-01-31 02:27 | BRIDGE |
| AM-26A-0057 | AM | 2026-01-31 04:04 | 2026-01-31 07:47 | 57.39 | -168.44 | 117.9 | 0 | 2026-01-31 08:22 | BRIDGE |
| AM-26A-0058 | AM | 2026-01-31 10:18 | 2026-01-31 13:30 | 57.25 | -164.78 | 72.6 | 0 | 2026-01-31 14:20 | BRIDGE |
| AM-26A-0059 | AM | 2026-01-31 14:53 | 2026-01-31 17:19 | 56.1 | -168.72 | 34.5 | 0 | 2026-01-31 17:51 | BRIDGE |

… (1,364 more rows in the original file)

## 06\_merge\_conflict\_log.csv

[Open the file](inputs/06_merge_conflict_log.csv) · CSV table, 235 KB

| conflict\_id | logged\_utc | table\_name | row\_key | lot\_code | winner\_site | winner\_modified\_local | winner\_columns | winner\_value | loser\_site | loser\_modified\_local | loser\_columns | loser\_value | last\_common\_value | loser\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MC310044 | 2025-08-01T01:53Z | CrewTask | CT-31802 |   | DH | 2025-07-31 17:20 | Status | DONE | HQ | 2025-07-31 12:58 | AssignedTo,DueLocal | reassigned |   |   |
| MC310047 | 2025-08-01T02:44Z | InventoryOnHand | BS/SUR-A/H2 |   | BS | 2025-07-31 18:01 | OnHandKg | 373358.1 | HQ | 2025-07-31 16:39 | OnHandKg | 354283.5 | 366758.7 |   |
| MC310050 | 2025-08-01T13:12Z | InventoryOnHand | UD/FLT-DS/H2 |   | HQ | 2025-08-01 05:49 | OnHandKg | 113562.3 | UD | 2025-08-01 04:27 | OnHandKg | 131781.1 | 121189.7 |   |
| MC310053 | 2025-08-01T15:26Z | CrewTask | CT-23206 |   | AC | 2025-08-01 07:16 | Status | DONE | HQ | 2025-07-31 14:21 | AssignedTo,DueLocal | reassigned |   |   |
| MC310056 | 2025-08-01T23:23Z | CrewTask | CT-23209 |   | HQ | 2025-08-01 16:04 | AssignedTo,DueLocal | reassigned | UD | 2025-08-01 10:46 | Status | DONE |   |   |
| MC310059 | 2025-08-02T12:19Z | QuotaBalance | POL-B-2025 |   | PH | 2025-08-02 04:05 | Remaining | 58695.2 | BS | 2025-08-02 03:32 | Remaining | 58744.5 | 58785.6 | BS-25B-0339 |
| MC310062 | 2025-08-02T12:43Z | LotMaster | 8152386 | 08-5212-2-001 | NK | 2025-08-02 04:33 | PalletCount | PalletCount=19 | HQ | 2025-08-01 23:59 | CustomerAlloc | CustomerAlloc=C1317 |   |   |
| MC310065 | 2025-08-02T19:57Z | LotMaster | 8152406 | 08-5214-2-001 | NK | 2025-08-02 11:15 | PalletCount | PalletCount=25 | HQ | 2025-08-02 11:05 | MarketCode | MarketCode=JP |   |   |
| MC310068 | 2025-08-02T23:39Z | CrewTask | CT-51831 |   | HQ | 2025-08-02 16:05 | AssignedTo,DueLocal | reassigned | AM | 2025-08-02 07:00 | Status | DONE |   |   |
| MC310071 | 2025-08-03T19:13Z | LotMaster | 2121578 | 02-5213-2-001 | UD | 2025-08-03 10:20 | Location | Location=H2-22 | HQ | 2025-08-03 06:07 | CustomerAlloc | CustomerAlloc=C1135 |   |   |
| MC310074 | 2025-08-03T23:44Z | LotMaster | 2121588 | 02-5215-2-002 | UD | 2025-08-03 15:15 | Cases | Cases=838 | HQ | 2025-08-03 15:02 | Grade,MarketCode | Grade=FA; MarketCode=KR |   |   |
| MC310077 | 2025-08-03T23:44Z | LotMaster | 1104273 | 01-5215-2-002 | HQ | 2025-08-03 15:59 | MarketCode | MarketCode=KR | AM | 2025-08-03 13:07 | Cases | Cases=937 |   |   |
| MC310080 | 2025-08-04T00:38Z | InventoryOnHand | UD/SUR-FA/H3 |   | UD | 2025-08-03 15:53 | OnHandKg | 755569.0 | HQ | 2025-08-03 15:32 | OnHandKg | 721304.0 | 739833.7 |   |
| MC310083 | 2025-08-04T01:42Z | CrewTask | CT-56319 |   | PH | 2025-08-03 17:29 | Status | DONE | HQ | 2025-08-02 15:11 | AssignedTo,DueLocal | reassigned |   |   |
| MC310086 | 2025-08-04T05:42Z | LabelRule | LR-114 |   | BS | 2025-08-03 20:53 | TemplateId | local edit | HQ | 2025-08-02 11:33 | TemplateId,AllergenText | HQ revision |   |   |
| MC310089 | 2025-08-04T09:17Z | LotMaster | 6113147 | 06-5215-2-001 | DH | 2025-08-04 00:34 | Cases | Cases=1073 | HQ | 2025-08-03 11:48 | MarketCode | MarketCode=KR |   |   |
| MC310092 | 2025-08-04T10:30Z | LabelRule | LR-157 |   | AC | 2025-08-04 02:09 | TemplateId | local edit | HQ | 2025-08-03 10:35 | TemplateId,AllergenText | HQ revision |   |   |
| MC310095 | 2025-08-04T11:58Z | CrewTask | CT-37417 |   | HQ | 2025-08-04 04:19 | AssignedTo,DueLocal | reassigned | PH | 2025-08-03 22:54 | Status | DONE |   |   |
| MC310098 | 2025-08-04T14:35Z | CrewTask | CT-48794 |   | BS | 2025-08-04 06:01 | Status | DONE | HQ | 2025-08-03 22:02 | AssignedTo,DueLocal | reassigned |   |   |
| MC310101 | 2025-08-04T16:45Z | LotMaster | 6113143 | 06-5214-1-002 | HQ | 2025-08-04 08:39 | MarketCode | MarketCode=US | DH | 2025-08-04 08:26 | Cases | Cases=318 |   |   |
| MC310104 | 2025-08-04T19:07Z | LotMaster | 6113151 | 06-5215-2-003 | DH | 2025-08-04 10:30 | Location | Location=H1-60 | HQ | 2025-08-04 08:26 | MarketCode | MarketCode=US |   |   |
| MC310107 | 2025-08-04T22:14Z | InventoryOnHand | BS/SUR-FA/H1 |   | BS | 2025-08-04 14:00 | OnHandKg | 859032.4 | HQ | 2025-08-04 13:55 | OnHandKg | 837284.1 | 852197.3 |   |
| MC310110 | 2025-08-04T23:09Z | LotMaster | 6113145 | 06-5214-3-003 | HQ | 2025-08-04 15:42 | MarketCode | MarketCode=US | DH | 2025-08-04 14:40 | NetKg,Cases | NetKg=12974.4; Cases=650 |   |   |
| MC310113 | 2025-08-05T00:48Z | LotMaster | 6113148 | 06-5215-3-001 | HQ | 2025-08-04 16:37 | MarketCode | MarketCode=JP | DH | 2025-08-04 16:16 | NetKg,Cases | NetKg=10751.9; Cases=1436 |   |   |
| MC310116 | 2025-08-05T01:53Z | InventoryOnHand | AC/HNG-L/H1 |   | BL | 2025-08-04 17:33 | OnHandKg | 322043.8 | AC | 2025-08-04 17:28 | OnHandKg | 341259.6 | 333918.3 |   |
| MC310119 | 2025-08-05T02:13Z | LotMaster | 8152413 | 08-5214-1-005 | HQ | 2025-08-04 18:54 | Grade | Grade=FA | NK | 2025-08-04 17:45 | PalletCount | PalletCount=28 |   |   |
| MC310122 | 2025-08-05T04:33Z | InventoryOnHand | UD/FLT-DS/H3 |   | UD | 2025-08-04 19:45 | OnHandKg | 329208.7 | HQ | 2025-08-04 16:28 | OnHandKg | 312511.7 | 322392.1 |   |
| MC310125 | 2025-08-05T06:05Z | LotMaster | 8152432 | 08-5216-1-001 | HQ | 2025-08-04 22:37 | Grade | Grade=KA | NK | 2025-08-04 17:46 | PalletCount | PalletCount=12 |   |   |
| MC310128 | 2025-08-05T06:18Z | LotMaster | 4151347 | 04-5215-1-001 | BS | 2025-08-04 22:01 | NetKg,Cases | NetKg=10943.2; Cases=1096 | HQ | 2025-08-04 13:48 | MarketCode | MarketCode=KR |   |   |
| MC310131 | 2025-08-05T11:49Z | CrewTask | CT-41162 |   | HQ | 2025-08-05 04:30 | AssignedTo,DueLocal | reassigned | UD | 2025-08-05 02:06 | Status | DONE |   |   |
| MC310134 | 2025-08-05T12:24Z | InventoryOnHand | UD/PBO-15/H3 |   | HQ | 2025-08-05 04:42 | OnHandKg | 718587.0 | UD | 2025-08-05 00:24 | OnHandKg | 747569.5 | 735700.5 |   |
| MC310137 | 2025-08-05T16:39Z | LotMaster | 2121590 | 02-5215-1-002 | HQ | 2025-08-05 09:31 | CustomerAlloc | CustomerAlloc=C1252 | UD | 2025-08-05 05:21 | Cases | Cases=1018 |   |   |
| MC310140 | 2025-08-05T17:27Z | LotMaster | 1104279 | 01-5215-2-007 | AM | 2025-08-05 09:24 | PalletCount | PalletCount=6 | HQ | 2025-08-05 09:07 | Grade | Grade=A |   |   |
| MC310143 | 2025-08-06T02:02Z | LotMaster | 3152571 | 03-5215-1-002 | HQ | 2025-08-05 18:28 | Grade | Grade=KA | PH | 2025-08-05 03:03 | Cases | Cases=868 |   |   |
| MC310146 | 2025-08-06T06:23Z | LotMaster | 9102830 | 09-5217-1-003 | HQ | 2025-08-05 23:07 | Grade,MarketCode | Grade=A; MarketCode=US | BL | 2025-08-05 17:34 | PalletCount | PalletCount=23 |   |   |
| MC310149 | 2025-08-06T08:01Z | ProductSpec | MIN-7.5 |   | HQ | 2025-08-06 00:20 | SpecRev | spec revision | DH | 2025-08-04 07:28 | TargetMoisture | local edit |   |   |
| MC310152 | 2025-08-06T08:40Z | InventoryOnHand | AM/SUR-FA/H3 |   | HQ | 2025-08-06 01:32 | OnHandKg | 621333.7 | AM | 2025-08-05 18:46 | OnHandKg | 646824.5 | 634772.1 |   |
| MC310155 | 2025-08-06T23:26Z | LotMaster | 1104285 | 01-5216-2-001 | AM | 2025-08-06 14:46 | PalletCount | PalletCount=8 | HQ | 2025-08-06 11:44 | Grade,MarketCode | Grade=FA; MarketCode=KR |   |   |
| MC310158 | 2025-08-07T01:38Z | LotMaster | 1104296 | 01-5218-2-004 | AM | 2025-08-06 17:27 | Location | Location=H1-48 | HQ | 2025-08-06 16:41 | Grade | Grade=A |   |   |
| MC310161 | 2025-08-07T03:16Z | LotMaster | 6113159 | 06-5217-1-001 | DH | 2025-08-06 18:58 | Cases | Cases=1470 | HQ | 2025-08-06 17:38 | MarketCode | MarketCode=US |   |   |
| MC310164 | 2025-08-07T04:00Z | QuotaBalance | POL-B-2025 |   | BS | 2025-08-06 19:34 | Remaining | 55469.3 | AM | 2025-08-06 19:32 | Remaining | 55455.4 | 55520.5 | AM-25B-0289 |
| MC310167 | 2025-08-07T04:36Z | InventoryOnHand | PH/PBO-15/H3 |   | PH | 2025-08-06 20:00 | OnHandKg | 905605.8 | HQ | 2025-08-06 14:22 | OnHandKg | 877179.2 | 894295.7 |   |
| MC310170 | 2025-08-07T05:15Z | InventoryOnHand | KO/ROE-1/H1 |   | HQ | 2025-08-06 21:12 | OnHandKg | 888427.2 | KO | 2025-08-06 20:37 | OnHandKg | 912933.3 | 895991.5 |   |
| MC310173 | 2025-08-07T08:09Z | InventoryOnHand | UD/MIN-7.5/H2 |   | UD | 2025-08-06 23:16 | OnHandKg | 608526.5 | BL | 2025-08-06 21:38 | OnHandKg | 591286.6 | 599875.2 |   |
| MC310176 | 2025-08-07T08:25Z | LotMaster | 3152581 | 03-5216-1-005 | HQ | 2025-08-07 00:40 | CustomerAlloc | CustomerAlloc=C1302 | PH | 2025-08-06 23:45 | Cases | Cases=412 |   |   |
| MC310179 | 2025-08-07T13:28Z | LotMaster | 5152461 | 05-5217-2-002 | AC | 2025-08-07 04:47 | Grade | Grade=A | HQ | 2025-08-07 03:02 | MarketCode | MarketCode=JP |   |   |
| MC310182 | 2025-08-07T15:34Z | LotMaster | 4151375 | 04-5218-1-005 | BS | 2025-08-07 07:02 | PalletCount | PalletCount=20 | HQ | 2025-08-07 03:13 | Grade,MarketCode | Grade=FA; MarketCode=KR |   |   |
| MC310185 | 2025-08-07T16:03Z | LotMaster | 2121599 | 02-5216-2-004 | UD | 2025-08-07 07:53 | Location | Location=H2-39 | HQ | 2025-08-07 05:42 | CustomerAlloc | CustomerAlloc=C1134 |   |   |
| MC310188 | 2025-08-07T17:59Z | LotMaster | 2121613 | 02-5218-2-003 | UD | 2025-08-07 09:54 | Location | Location=H1-71 | HQ | 2025-08-07 04:59 | Grade | Grade=KA |   |   |
| MC310191 | 2025-08-08T00:20Z | InventoryOnHand | KO/MIN-7.5/H3 |   | KO | 2025-08-07 15:47 | OnHandKg | 281201.4 | HQ | 2025-08-07 13:33 | OnHandKg | 253552.9 | 272249.3 |   |
| MC310194 | 2025-08-08T06:05Z | LotMaster | 1104300 | 01-5218-1-001 | HQ | 2025-08-07 22:29 | Grade,MarketCode | Grade=KA; MarketCode=EU | AM | 2025-08-07 20:29 | Cases | Cases=929 |   |   |
| MC310197 | 2025-08-08T10:20Z | LotMaster | 9102837 | 09-5218-1-005 | BL | 2025-08-08 02:46 | Location | Location=H3-42 | HQ | 2025-08-07 02:34 | Grade | Grade=FA |   |   |
| MC310200 | 2025-08-08T10:59Z | CrewTask | CT-45637 |   | AM | 2025-08-08 02:15 | Status | DONE | HQ | 2025-08-07 11:53 | AssignedTo,DueLocal | reassigned |   |   |
| MC310203 | 2025-08-08T18:58Z | LotMaster | 3152585 | 03-5217-2-003 | PH | 2025-08-08 10:17 | NetKg,Cases | NetKg=10194.5; Cases=1365 | HQ | 2025-08-08 03:03 | CustomerAlloc | CustomerAlloc=C1229 |   |   |
| MC310206 | 2025-08-09T07:31Z | InventoryOnHand | PH/PBO-15/H2 |   | HQ | 2025-08-08 23:46 | OnHandKg | 713951.6 | PH | 2025-08-08 20:03 | OnHandKg | 740425.2 | 724895.2 |   |
| MC310209 | 2025-08-09T07:59Z | LotMaster | 5152467 | 05-5218-2-004 | HQ | 2025-08-09 00:22 | MarketCode | MarketCode=KR | AC | 2025-08-08 13:08 | PalletCount | PalletCount=12 |   |   |
| MC310212 | 2025-08-09T17:01Z | LotMaster | 9102838 | 09-5219-1-001 | HQ | 2025-08-09 09:20 | MarketCode | MarketCode=EU | BL | 2025-08-09 04:16 | Cases | Cases=591 |   |   |
| MC310215 | 2025-08-09T22:12Z | LotMaster | 4151382 | 04-5219-1-002 | HQ | 2025-08-09 14:35 | MarketCode | MarketCode=EU | BS | 2025-08-09 07:58 | Cases | Cases=507 |   |   |
| MC310218 | 2025-08-10T00:29Z | InventoryOnHand | AM/HNG-L/H1 |   | AM | 2025-08-09 15:41 | OnHandKg | 488222.1 | HQ | 2025-08-09 08:38 | OnHandKg | 473397.8 | 482890.6 |   |

… (1,535 more rows in the original file)

## 07\_lot\_register\_extract.csv

[Open the file](inputs/07_lot_register_extract.csv) · CSV table, 494 KB

| held\_in | site | lot\_id | lot\_code | product | packed\_local | cases | net\_kg |
|---|---|---|---|---|---|---|---|
| SITE DB | AC | 5152437 | 05-5213-2-001 | SUR-A | 2025-08-01 22:00 | 957 | 9507.5 |
| SITE DB | AC | 5152438 | 05-5214-2-001 | PBO-15 | 2025-08-02 02:02 | 382 | 2853.5 |
| SITE DB | AC | 5152439 | 05-5214-2-002 | SUR-FA | 2025-08-02 06:15 | 1230 | 12274.3 |
| SITE DB | AC | 5152440 | 05-5214-1-001 | PBO-15 | 2025-08-02 10:02 | 1323 | 9917.4 |
| SITE DB | AC | 5152441 | 05-5214-2-003 | ROE-1 | 2025-08-02 12:46 | 1127 | 12367.1 |
| SITE DB | AC | 5152442 | 05-5214-2-004 | SUR-A | 2025-08-02 16:01 | 1000 | 10007.7 |
| SITE DB | AC | 5152443 | 05-5214-2-005 | PBO-IQF | 2025-08-02 18:20 | 1135 | 8439.7 |
| SITE DB | AC | 5152444 | 05-5214-2-006 | SUR-FA | 2025-08-02 21:51 | 463 | 4633.3 |
| SITE DB | AC | 5152445 | 05-5215-2-001 | HNG-L | 2025-08-03 00:55 | 1125 | 20111.9 |
| SITE DB | AC | 5152446 | 05-5215-1-001 | HNG-L | 2025-08-03 05:05 | 453 | 8124.8 |
| SITE DB | AC | 5152447 | 05-5215-2-002 | PBO-15 | 2025-08-03 09:10 | 1324 | 9903.2 |
| SITE DB | AC | 5152448 | 05-5215-1-002 | SUR-A | 2025-08-03 13:55 | 335 | 3363.1 |
| SITE DB | AC | 5152449 | 05-5215-1-003 | PBO-IQF | 2025-08-03 16:17 | 440 | 3298.2 |
| SITE DB | AC | 5152450 | 05-5215-2-003 | PBO-IQF | 2025-08-03 20:51 | 1233 | 9185.5 |
| SITE DB | AC | 5152451 | 05-5216-1-001 | SUR-A | 2025-08-04 01:25 | 1033 | 10369.5 |
| SITE DB | AC | 5152452 | 05-5216-1-002 | PBO-IQF | 2025-08-04 05:52 | 335 | 2508.1 |
| SITE DB | AC | 5152453 | 05-5216-1-003 | SUR-FA | 2025-08-04 10:31 | 615 | 6122.8 |
| SITE DB | AC | 5152454 | 05-5216-2-001 | PBO-15 | 2025-08-04 14:58 | 625 | 4664.7 |
| SITE DB | AC | 5152455 | 05-5216-2-002 | HNG-L | 2025-08-04 19:11 | 1304 | 23540.7 |
| SITE DB | AC | 5152456 | 05-5216-2-003 | PBO-15 | 2025-08-04 22:09 | 426 | 3176.5 |
| SITE DB | AC | 5152457 | 05-5217-1-001 | PBO-15 | 2025-08-05 01:57 | 511 | 3832.7 |
| SITE DB | AC | 5152458 | 05-5217-1-002 | PBO-IQF | 2025-08-05 05:48 | 1322 | 9856.6 |
| SITE DB | AC | 5152459 | 05-5217-1-003 | PBO-15 | 2025-08-05 10:28 | 854 | 6398.3 |
| SITE DB | AC | 5152460 | 05-5217-2-001 | PBO-IQF | 2025-08-05 13:26 | 1197 | 8907.5 |
| SITE DB | AC | 5152461 | 05-5217-2-002 | SUR-FA | 2025-08-05 18:04 | 1465 | 14626.8 |
| SITE DB | AC | 5152462 | 05-5217-1-004 | SUR-A | 2025-08-05 20:43 | 586 | 5865.8 |
| SITE DB | AC | 5152463 | 05-5218-2-001 | SUR-FA | 2025-08-06 01:13 | 270 | 2705.3 |
| SITE DB | AC | 5152464 | 05-5218-2-002 | PBO-15 | 2025-08-06 03:46 | 1451 | 10866.1 |
| SITE DB | AC | 5152465 | 05-5218-1-001 | PBO-15 | 2025-08-06 07:35 | 349 | 2600.5 |
| SITE DB | AC | 5152466 | 05-5218-2-003 | SUR-A | 2025-08-06 09:50 | 1412 | 14037.8 |
| SITE DB | AC | 5152467 | 05-5218-2-004 | PBO-IQF | 2025-08-06 14:31 | 607 | 4523.5 |
| SITE DB | AC | 5152468 | 05-5218-2-005 | PBO-15 | 2025-08-06 18:20 | 1364 | 10141.5 |
| SITE DB | AC | 5152469 | 05-5218-1-002 | SUR-A | 2025-08-06 20:55 | 1191 | 11938.8 |
| SITE DB | AC | 5152470 | 05-5218-2-006 | SUR-FA | 2025-08-06 23:37 | 1306 | 13082.8 |
| SITE DB | AC | 5152471 | 05-5219-2-001 | SUR-A | 2025-08-07 02:38 | 338 | 3371.7 |
| SITE DB | AC | 5152472 | 05-5219-1-001 | SUR-A | 2025-08-07 06:20 | 731 | 7318.2 |
| SITE DB | AC | 5152473 | 05-5219-2-002 | FLT-DS | 2025-08-07 10:09 | 526 | 4261.3 |
| SITE DB | AC | 5152474 | 05-5219-2-003 | PBO-15 | 2025-08-07 14:16 | 1456 | 10888.3 |
| SITE DB | AC | 5152475 | 05-5219-2-004 | SUR-FA | 2025-08-07 16:49 | 1023 | 10182.9 |
| SITE DB | AC | 5152476 | 05-5219-1-002 | PBO-15 | 2025-08-07 19:47 | 435 | 3260.3 |
| SITE DB | AC | 5152477 | 05-5219-2-005 | PBO-15 | 2025-08-07 22:05 | 1387 | 10397.7 |
| SITE DB | AC | 5152478 | 05-5220-2-001 | SUR-A | 2025-08-08 00:28 | 925 | 9200.2 |
| SITE DB | AC | 5152479 | 05-5220-1-001 | SUR-A | 2025-08-08 03:53 | 1104 | 11038.2 |
| SITE DB | AC | 5152480 | 05-5220-1-002 | SUR-A | 2025-08-08 06:23 | 1068 | 10671.6 |
| SITE DB | AC | 5152481 | 05-5220-1-003 | HNG-L | 2025-08-08 10:44 | 1029 | 18522.9 |
| SITE DB | AC | 5152482 | 05-5220-1-004 | PBO-15 | 2025-08-08 13:24 | 914 | 6817.5 |
| SITE DB | AC | 5152483 | 05-5220-1-005 | PBO-15 | 2025-08-08 17:24 | 318 | 2382.2 |
| SITE DB | AC | 5152484 | 05-5220-1-006 | MIN-7.5 | 2025-08-08 20:45 | 792 | 5946.0 |
| SITE DB | AC | 5152485 | 05-5220-2-002 | SUR-A | 2025-08-08 23:27 | 1009 | 10099.0 |
| SITE DB | AC | 5152486 | 05-5221-1-001 | SUR-FA | 2025-08-09 03:51 | 438 | 4370.6 |
| SITE DB | AC | 5152487 | 05-5221-1-002 | SUR-FA | 2025-08-09 06:58 | 1210 | 12038.5 |
| SITE DB | AC | 5152488 | 05-5221-2-001 | PBO-15 | 2025-08-09 10:27 | 434 | 3250.9 |
| SITE DB | AC | 5152489 | 05-5221-1-003 | MIN-7.5 | 2025-08-09 14:20 | 661 | 4942.1 |
| SITE DB | AC | 5152490 | 05-5221-2-002 | SUR-A | 2025-08-09 18:52 | 1398 | 13989.1 |
| SITE DB | AC | 5152491 | 05-5221-1-004 | ROE-1 | 2025-08-09 22:56 | 523 | 5743.0 |
| SITE DB | AC | 5152492 | 05-5222-1-001 | SUR-FA | 2025-08-10 03:19 | 954 | 9506.5 |
| SITE DB | AC | 5152493 | 05-5222-2-001 | FLT-DS | 2025-08-10 07:22 | 531 | 4276.5 |
| SITE DB | AC | 5152494 | 05-5222-2-002 | MIN-7.5 | 2025-08-10 09:35 | 1262 | 9493.5 |
| SITE DB | AC | 5152495 | 05-5224-1-001 | PBO-IQF | 2025-08-12 22:00 | 243 | 1818.3 |

… (7,295 more rows in the original file)

## 08\_transfer\_lines.csv

[Open the file](inputs/08_transfer_lines.csv) · CSV table, 715 KB

| transfer\_no | from\_site | mode | to\_party | start\_local | end\_local | lot\_id | lot\_code | cases | net\_kg |
|---|---|---|---|---|---|---|---|---|---|
| TR-70210 | BL | OUT | BL cold store | 2025-08-06 11:00 | 2025-08-07 03:49 | 9102825 | 09-5216-1-001 | 288 | 1300.5 |
| TR-70210 | BL | OUT | BL cold store | 2025-08-06 11:00 | 2025-08-07 03:49 | 9102826 | 09-5216-1-002 | 1337 | 6015.4 |
| TR-70210 | BL | OUT | BL cold store | 2025-08-06 11:00 | 2025-08-07 03:49 | 9102827 | 09-5216-1-003 | 1029 | 8301.3 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113138 | 06-5213-1-001 | 1179 | 8838.2 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113136 | 06-5213-2-001 | 682 | 13561.0 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113137 | 06-5213-3-001 | 731 | 5456.8 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113142 | 06-5214-1-001 | 287 | 2154.2 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113143 | 06-5214-1-002 | 318 | 2384.1 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113140 | 06-5214-2-001 | 1119 | 8333.9 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113144 | 06-5214-2-002 | 1006 | 19990.6 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113139 | 06-5214-3-001 | 528 | 4253.6 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113141 | 06-5214-3-002 | 879 | 17524.9 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113145 | 06-5214-3-003 | 650 | 12974.4 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113147 | 06-5215-2-001 | 1073 | 8029.1 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113150 | 06-5215-2-002 | 1250 | 9346.0 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113151 | 06-5215-2-003 | 334 | 2501.8 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113148 | 06-5215-3-001 | 1436 | 10751.9 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113149 | 06-5215-3-002 | 1090 | 8125.8 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113152 | 06-5215-3-003 | 1131 | 8408.7 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113153 | 06-5216-1-001 | 819 | 16412.0 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113157 | 06-5216-1-002 | 895 | 17906.8 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113154 | 06-5216-2-001 | 1189 | 9585.8 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113155 | 06-5216-2-002 | 793 | 5953.9 |
| TR-70211 | DH | OUT | Harbor Table Foodservice | 2025-08-06 10:00 | 2025-08-06 15:36 | 6113156 | 06-5216-2-003 | 534 | 10618.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152385 | 08-5212-1-001 | 1420 | 31081.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152387 | 08-5212-1-002 | 832 | 18266.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152386 | 08-5212-2-001 | 1012 | 22284.8 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152388 | 08-5212-2-002 | 680 | 14948.9 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152389 | 08-5213-1-001 | 479 | 10522.0 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152393 | 08-5213-1-002 | 1318 | 29099.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152394 | 08-5213-1-003 | 726 | 16028.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152395 | 08-5213-1-004 | 1420 | 31284.7 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152398 | 08-5213-1-005 | 1434 | 31625.1 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152401 | 08-5213-1-006 | 1018 | 22330.4 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152390 | 08-5213-2-001 | 1042 | 22860.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152391 | 08-5213-2-002 | 594 | 13041.6 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152392 | 08-5213-2-003 | 961 | 21187.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152396 | 08-5213-2-004 | 344 | 7562.7 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152397 | 08-5213-2-005 | 1353 | 29624.8 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152399 | 08-5213-2-006 | 977 | 21475.3 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152400 | 08-5213-2-007 | 1181 | 25926.4 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152402 | 08-5213-2-008 | 1316 | 28944.3 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152403 | 08-5213-2-009 | 974 | 21317.1 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152404 | 08-5214-1-001 | 1111 | 24391.1 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152405 | 08-5214-1-002 | 440 | 9694.8 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152407 | 08-5214-1-003 | 849 | 18585.2 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152409 | 08-5214-1-004 | 992 | 21739.6 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152413 | 08-5214-1-005 | 1468 | 32421.0 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152414 | 08-5214-1-006 | 411 | 9062.9 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152416 | 08-5214-1-007 | 1245 | 27431.0 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152417 | 08-5214-1-008 | 652 | 14292.2 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152406 | 08-5214-2-001 | 1341 | 29561.2 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152408 | 08-5214-2-002 | 391 | 8619.1 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152410 | 08-5214-2-003 | 759 | 16647.8 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152411 | 08-5214-2-004 | 1394 | 30623.0 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152412 | 08-5214-2-005 | 999 | 21975.6 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152415 | 08-5214-2-006 | 1313 | 28950.5 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152418 | 08-5215-1-001 | 984 | 21529.9 |
| TR-70212 | NK | OUT | Kanto Suisan (export) | 2025-08-06 10:00 | 2025-08-07 04:59 | 8152420 | 08-5215-1-002 | 341 | 7523.5 |

… (6,847 more rows in the original file)

## 09\_quota\_accounts.xlsx

[Open the file](inputs/09_quota_accounts.xlsx) · Excel workbook, 7 KB

**Sheet: Accounts 2026**

| Allocations and balances |   |   |   |   |   |
|---|---|---|---|---|---|
| Account | What | Unit | Company allocation | Remaining per Central, end of 14 March | Season |
| POL-A-2026 | Pollock, A season | t | 97650 | 10536.8 | 20 Jan to 10 Jun (we expect to be done in April) |
| CHK-A-2026 | Chinook bycatch, A season | fish | 2940 | 730 | Same |
| POL-B-2026 | Pollock, B season | t | 119350 |   | Opens 10 Jun |
| CHK-B-2026 | Chinook bycatch, B season | fish | 640 |   | Opens 10 Jun |
| Central figures read from QuotaBalance at 08:00Z on 15 March. Every vessel had finished sending to Central when we pulled them. |   |   |   |   |   |
| Company means the six vessels together. There is no per-vessel allocation. |   |   |   |   |   |
| An allocation may not be exceeded by any amount. Every fish counts once it is on deck, whatever we meant to catch. |   |   |   |   |   |
| A co-op transfer takes two working days to clear and there is no promise anyone has fish to sell late in a season. |   |   |   |   |   |

**Sheet: B season 2025**

| How 2025 finished |   |   |   |   |
|---|---|---|---|---|
| Account | Company allocation, t | Remaining per Central at season close, t | Remaining per landed and reported catch, t | Remarks |
| POL-B-2025 | 118400 | 312.5 | -702 | Over. Covered by a late co-op transfer at a price nobody enjoyed. See INC-2025-044. |

**Sheet: B season plan 2026**

| Who fishes pollock when |   |   |
|---|---|---|
| Vessel | On pollock from | Plan |
| AM | 2026-06-10 | Pollock to season end |
| UD | 2026-06-10 | Pollock to season end |
| PH | 2026-06-10 | Pollock to season end |
| BS | 2026-06-10 | Pollock to season end |
| AC | 2026-06-10 | Pollock to season end |
| NT | 2026-09-12 | Whiting until the September call, then pollock. Whiting quota is run by the whiting co-op, not in LotLine. |

## 10\_qa\_hold\_register.xlsx

[Open the file](inputs/10_qa_hold_register.xlsx) · Excel workbook, 14 KB

**Sheet: Holds**

| Hold no | Lot code | Site | Product | Placed (Seattle time) | Reason | Closed (Seattle time) | Outcome |
|---|---|---|---|---|---|---|---|
| QH-2292 | 01-5214-2-002 | AM | SUR-FA | 2025-08-02 20:12 | Foreign material | 2025-08-11 19:32 | Released |
| QH-2293 | 06-5214-2-003 | DH | COD-HG | 2025-08-04 08:11 | Foreign material | 2025-08-13 19:26 | Released |
| QH-2294 | 04-5217-1-001 | BS | PBO-IQF | 2025-08-06 09:07 | Temp dev - plate freezer | 2025-08-08 15:30 | Released |
| QH-2295 | 01-5217-2-005 | AM | SUR-FA | 2025-08-06 17:04 | Parasite count | 2025-08-14 19:49 | Released |
| QH-2296 | 01-5218-2-002 | AM | SUR-FA | 2025-08-07 20:51 | Foreign material | 2025-08-10 07:14 | Released |
| QH-2297 | 09-5218-1-002 | BL | SUR-STK | 2025-08-08 04:13 | Moisture spec | 2025-08-15 18:34 | Released |
| QH-2298 | 02-5219-2-003 | UD | PBO-IQF | 2025-08-08 14:11 | Parasite count | 2025-08-15 19:49 | Reject/rework |
| QH-2299 | 05-5219-2-004 | AC | SUR-FA | 2025-08-08 14:56 | Metal detect reject rate | 2025-08-10 23:20 | Released |
| QH-2300 | 02-5220-2-003 | UD | PBO-15 | 2025-08-09 01:29 | Moisture spec | 2025-08-18 19:55 | Reject/rework |
| QH-2301 | 01-5219-2-003 | AM | SUR-FA | 2025-08-09 05:17 | Parasite count | 2025-08-16 14:15 | Released |
| QH-2302 | 01-5220-2-004 | AM | PBO-15 | 2025-08-09 06:51 | Foreign material | 2025-08-13 00:23 | Reject/rework |
| QH-2303 | 03-5220-2-002 | PH | SUR-A | 2025-08-09 20:43 | Metal detect reject rate | 2025-08-15 19:27 | Released |
| QH-2304 | 02-5225-2-007 | UD | SUR-FA | 2025-08-14 23:59 | Temp dev - plate freezer | 2025-08-25 11:51 | Reject/rework |
| QH-2305 | 03-5228-1-003 | PH | PBO-IQF | 2025-08-17 15:41 | Label/allergen mismatch | 2025-08-22 13:03 | Reject/rework |
| QH-2306 | 06-5233-1-002 | DH | COD-HG | 2025-08-22 07:51 | Temp dev - plate freezer | 2025-08-29 04:25 | Released |
| QH-2307 | 05-5233-1-001 | AC | HNG-L | 2025-08-22 09:40 | Parasite count | 2025-08-25 17:21 | Released |
| QH-2308 | 05-5234-1-003 | AC | PBO-IQF | 2025-08-23 15:12 | Metal detect reject rate | 2025-08-25 08:15 | Released |
| QH-2309 | 05-5232-1-002 | AC | PBO-15 | 2025-08-23 15:30 | Foreign material | 2025-08-26 23:24 | Reject/rework |
| QH-2310 | 01-5235-2-005 | AM | PBO-15 | 2025-08-24 16:42 | Label/allergen mismatch | 2025-08-27 08:41 | Released |
| QH-2311 | 04-5234-2-001 | BS | PBO-15 | 2025-08-24 20:12 | Metal detect reject rate | 2025-08-29 07:49 | Released |
| QH-2312 | 09-5237-1-005 | BL | SUR-STK | 2025-08-28 04:23 | Foreign material | 2025-08-31 13:44 | Reject/rework |
| QH-2313 | 07-5242-1-001 | KO | MIN-7.5 | 2025-08-30 18:50 | Temp dev - plate freezer | 2025-09-07 09:19 | Reject/rework |
| QH-2314 | 06-5244-3-002 | DH | PBO-15 | 2025-09-02 07:45 | Micro pending | 2025-09-06 07:55 | Reject/rework |
| QH-2315 | 03-5243-2-003 | PH | PBO-IQF | 2025-09-02 11:22 | Label/allergen mismatch | 2025-09-08 08:48 | Released |
| QH-2316 | 01-5246-1-001 | AM | FLT-DS | 2025-09-03 23:37 | Foreign material | 2025-09-12 19:41 | Released |
| QH-2317 | 02-5242-2-001 | UD | SUR-A | 2025-09-04 06:02 | Temp dev - plate freezer | 2025-09-09 05:03 | Released |
| QH-2318 | 05-5245-2-002 | AC | PBO-15 | 2025-09-04 06:24 | Temp dev - plate freezer | 2025-09-12 05:23 | Released |
| QH-2319 | 05-5246-1-002 | AC | FLT-DS | 2025-09-05 09:44 | Micro pending | 2025-09-15 08:13 | Released |
| QH-2320 | 02-5243-2-002 | UD | SUR-A | 2025-09-05 15:59 | Parasite count | 2025-09-16 07:10 | Released |
| QH-2321 | 04-5244-1-002 | BS | MIN-7.5 | 2025-09-05 18:17 | Metal detect reject rate | 2025-09-08 18:43 | Released |
| QH-2322 | 01-5245-1-002 | AM | PBO-15 | 2025-09-06 11:15 | Temp dev - plate freezer | 2025-09-15 17:15 | Released |
| QH-2323 | 03-5247-1-001 | PH | FLT-DS | 2025-09-06 14:17 | Label/allergen mismatch | 2025-09-09 02:58 | Released |
| QH-2324 | 02-5249-1-003 | UD | SUR-A | 2025-09-08 15:54 | Metal detect reject rate | 2025-09-12 01:36 | Released |
| QH-2325 | 01-5251-1-004 | AM | PBO-15 | 2025-09-08 22:42 | Foreign material | 2025-09-11 18:59 | Released |
| QH-2326 | 02-5251-2-003 | UD | SUR-FA | 2025-09-09 11:26 | Metal detect reject rate | 2025-09-15 10:19 | Released |
| QH-2327 | 02-5251-2-001 | UD | HNG-L | 2025-09-09 14:12 | Metal detect reject rate | 2025-09-18 07:53 | Released |
| QH-2328 | 02-5252-1-001 | UD | SUR-A | 2025-09-10 05:34 | Micro pending | 2025-09-17 18:41 | Released |
| QH-2329 | 03-5253-2-002 | PH | SUR-FA | 2025-09-11 01:48 | Micro pending | 2025-09-17 22:37 | Released |
| QH-2330 | 01-5253-2-004 | AM | SUR-FA | 2025-09-11 04:35 | Foreign material | 2025-09-19 05:46 | Released |
| QH-2331 | 06-5254-1-002 | DH | COD-HG | 2025-09-13 09:46 | Foreign material | 2025-09-16 08:55 | Released |
| QH-2332 | 02-5259-2-001 | UD | SUR-FA | 2025-09-17 11:51 | Moisture spec | 2025-09-30 21:42 | Released |
| QH-2333 | 07-5259-1-002 | KO | PBO-15 | 2025-09-18 01:39 | Moisture spec | 2025-09-24 00:06 | Released |
| QH-2334 | 03-5259-2-002 | PH | FLT-DS | 2025-09-18 19:34 | Parasite count | 2025-09-27 04:24 | Released |
| QH-2335 | 04-5260-1-003 | BS | FLT-DS | 2025-09-20 10:28 | Label/allergen mismatch | 2025-09-29 19:32 | Reject/rework |
| QH-2336 | 02-5260-2-002 | UD | SUR-A | 2025-09-21 04:13 | Parasite count | 2025-09-24 03:38 | Reject/rework |
| QH-2337 | 07-5264-1-003 | KO | COD-FL | 2025-09-22 03:39 | Metal detect reject rate | 2025-09-25 23:32 | Released |
| QH-2338 | 03-5264-2-002 | PH | PBO-15 | 2025-09-22 07:49 | Temp dev - plate freezer | 2025-09-29 22:21 | Released |
| QH-2339 | 05-5259-1-003 | AC | MIN-7.5 | 2025-09-22 08:05 | Label/allergen mismatch | 2025-09-29 06:39 | Released |
| QH-2340 | 09-5265-1-003 | BL | BRD-PRT | 2025-09-23 07:16 | Label/allergen mismatch | 2025-09-28 22:44 | Reject/rework |
| QH-2341 | 02-5264-2-004 | UD | SUR-FA | 2025-09-23 23:00 | Parasite count | 2025-09-30 11:55 | Released |
| QH-2342 | 05-5268-2-001 | AC | MIN-7.5 | 2025-09-25 09:44 | Temp dev - plate freezer | 2025-09-28 05:33 | Released |
| QH-2343 | 04-5268-1-001 | BS | MIN-7.5 | 2025-09-25 23:06 | Metal detect reject rate | 2025-09-28 08:19 | Reject/rework |
| QH-2344 | 06-5270-1-003 | DH | PBO-15 | 2025-09-27 23:50 | Micro pending | 2025-09-30 20:12 | Released |
| QH-2345 | 07-5275-1-002 | KO | COD-FL | 2025-10-04 00:19 | Temp dev - plate freezer | 2025-10-12 05:22 | Reject/rework |
| QH-2346 | 02-5277-1-002 | UD | SUR-A | 2025-10-05 21:06 | Moisture spec | 2025-10-10 22:09 | Released |
| QH-2347 | 02-5273-2-001 | UD | PBO-15 | 2025-10-06 00:50 | Micro pending | 2025-10-11 06:09 | Released |
| QH-2348 | 06-5278-2-002 | DH | FLT-DS | 2025-10-06 13:07 | Moisture spec | 2025-10-08 17:22 | Released |
| QH-2349 | 03-5279-1-001 | PH | SUR-A | 2025-10-07 17:04 | Label/allergen mismatch | 2025-10-14 23:58 | Reject/rework |
| QH-2350 | 01-5278-1-002 | AM | PBO-IQF | 2025-10-07 21:33 | Label/allergen mismatch | 2025-10-13 06:41 | Reject/rework |

… (114 more rows in the original file)

## 11\_incident\_reviews.pdf

[Open the file](inputs/11_incident_reviews.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Sarichef Pacific Seafoods, Inc.  Information Systems incident reviews, August 2025 to March 2026
Page 1
INC-2025-031 Unimak Dawn database server failure
Date
19 August 2025
Written by
Jack Diaz
Status
Closed 2 September 2025
What happened
The database server on Unimak Dawn failed at about 14:00 ship's time on 19 August. Both system disks were
lost. The spare server was brought up from the nightly backup taken at 02:00 on Saturday 16 August. The
backups of the 17th and 18th were on the failed machine. LotLine was running again at 19:30. The ship kept
packing during the outage, with case labels written by hand.
What we did
Restored, checked that the application opened, checked that merge replication started without errors. The
sub-contractor's log shows 41 insert conflicts in the first merge after the restore. These were acknowledged and
cleared.
Finding
Hardware failure. No data lost: lots packed between the backup and the failure had already reached Central.
Action
Nightly backup now also copied to a second machine on the ship. Done.
INC-2025-044 Pollock B season 2025 finished over allocation
Date
27 October 2025
Written by
Roger Powell, with Tyrone Padilla
Status
Closed 14 November 2025
What happened
On the day we stopped fishing, Central showed 312.5 tonnes of pollock left. When Quota and Compliance added
up the haul reports there was a shortfall of 702.0 tonnes. A co-op transfer was bought to cover it.
How quota is posted
With a link, LotLine posts each haul straight to the QuotaBalance row on Central and takes the tonnage off
Remaining. With no link it posts to the ship's own copy. When the link returns LotLine replays the ship's unsent
hauls to Central one at a time while merge catches up the other tables. If two sites change the row in the same
merge cycle, the resolver keeps the row with the later ModifiedLocal and the other goes to the conflict log.
Finding
Late data. Ships were out of contact for long periods in September and October and their hauls reached Central
after decisions had been made ashore.
Action
Ask for better satellite service in the 2026 budget. Run merge every 5 minutes instead of every 30. Done 1
December 2025.

--- page 2 of 3 ---
Sarichef Pacific Seafoods, Inc.  Information Systems incident reviews, August 2025 to March 2026
Page 2
INC-2025-052 Mock recall took 31 hours
Date
18 November 2025
Written by
Glenda Salazar
Status
Open
What happened
The exercise started from LotID 2121676, chosen at random from a Kanto Suisan order. LotLine returned pollock
block packed on 16 August and headed and gutted product packed on 19 August, under the same LotID. The
team spent most of a day deciding which was real. Both were.
What else
Inputs to reprocessed lots in Bellingham had to be read out over the phone from the dry-store clipboard because
the source lots could not be told apart on the screen. The exercise could not say what was aboard Pacific
Halcyon. She had been out of contact since the night before.
Finding
Staff are not practised at recalls.
Action
Second exercise to be held after training. Not yet scheduled.
INC-2026-006 Pacific Halcyon hauls entered from paper
Date
4 March 2026
Written by
Igor Marshall
Status
Closed 6 March 2026
What happened
Pacific Halcyon lost her link at 05:10 ship's time on Friday 27 February. On Saturday the daily planning limit was
raised in Seattle. The new limit did not reach the ship. On Sunday 1 March the ship's haul pre-check compared
her hauls with the old limit and refused three of them. The fish was already in the tanks. The mate wrote the hauls
in the deck book and the factory ran them. They were typed in on Wednesday 4 March.
Finding
The limit was out of date on the ship.
Action
Seattle to phone the bridge whenever a limit changes.

--- page 3 of 3 ---
Sarichef Pacific Seafoods, Inc.  Information Systems incident reviews, August 2025 to March 2026
Page 3
INC-2026-009 February close restated, held product transferred
Date
5 March 2026
Written by
Gregory Mason and Glenda Salazar
Status
Open
What happened
Inventory for the February close was due at noon on Tuesday 3 March. Pacific Halcyon was still out of contact, so
Finance used her last known figures. Her link came back that afternoon. Her month-end stock turned out to be
120.5 tonnes higher than the figure used, being 14 lots packed after the link went. February was restated on
Thursday 5 March.
Held product
On Monday 2 March she transferred product to the tramper Frio Kamenka. Three of the lots had been placed on
hold in Seattle on Saturday 28 February. The ship's screen showed no hold. The tramper was met at discharge
and the lots were set aside.
Finding
Both follow from the same loss of link. Quality believes these three are the only held lots ever to have left our
custody.
Action
To be taken up in the LotLine data strategy.
```

## 12\_options\_and\_effort.eml

[Open the file](inputs/12_options_and_effort.eml) · email, 4 KB

```
From: Roger Powell <roger.powell@sarichefpacific.com>
To: Tamika Moretti <tamika.moretti@sarichefpacific.com>
Cc: Samuel Jensen <samuel.jensen@sarichefpacific.com>, Igor Marshall <igor.marshall@sarichefpacific.com>
Date: Mon, 16 Mar 2026 08:47:12 -0700
Subject: LotLine: options so far, effort, and what is in the exports

Tamika,

Samuel's numbers are below, pasted in so it is all in one place. This is what has been put forward so far.

Option A, keep merge and tune it (mine). Run it continuously, set column-level tracking instead of row-level, and write a resolver for each table that gives trouble. LotMaster is 62% of the conflicts, so start there and most of the pain goes away. Nothing on the ships changes except settings.

Option B, one database (Samuel). Everything lives on Central. The ships get LotLine screens over the link and a small local store to ride out short drops. One copy, so no conflicts and nothing to keep in step. The short drops are most of them: the median is under two hours.

Option C, fix the link (Igor). Put the low-orbit terminal on all six ships. Aleutian Crest has had it since January and her longest gap is 19 hours against days for the others. Then run A or B on top of it.

Nobody has written up anything else. If you want each site to own its data, or something in between, somebody needs to say exactly how.

Facts to hold us to:
- The application is ours. All writes go through stored procedures in the local database, so we can change what they do.
- The log exports: 04 is the modem log, UTC. "UP" means the modem has carrier. bytes_up and bytes_down are LotLine's own traffic. The kbps column is what LotLine's traffic class achieved, and the ships always have LotLine data waiting to go. 05 and 08 are straight from the site databases, server clock. 06 is our resolver's log from 1 August. It writes the last common value where the column is a number. For quota rows loser_ref is the haul whose posting lost.
- 07 is every lot in the site databases from August, plus lots that Central has and the site does not ("CENTRAL ONLY"). 10 is Glenda's own register, kept outside LotLine.

Roger


---------- Forwarded message ----------
From: Samuel Jensen <samuel.jensen@sarichefpacific.com>
Date: Fri, 13 Mar 2026 14:22 -0700
To: Roger Powell <roger.powell@sarichefpacific.com>
Subject: Effort for the LotLine data work

Roger, effort in developer-weeks for the pieces people keep asking about. "Site" is code that has to be installed at each site. "Central" is code that runs only in Seattle.

  Piece                                                        Site   Central
  Our own sending and receiving, in place of merge              2.0     1.5
  New internal keys for lots and hauls, old rows mapped         1.0     0.5
  Quota rework                                                  1.0     0.5
  Hold and release rework                                       1.0     0.5
  Sensor data and images off the satellite link                 0.5     0.5
  Offset and recorded-at columns on every event table           0.5     0.0
  Month-end inventory as of a date                              0.0     2.5
  Trace across all sites                                        0.0     2.0
  Central taking old merge sites and new sites together         0.0     1.5
  Continuous merge plus a resolver per table (option A)         0.5     2.0
  Screens over the link with a local store (option B)           6.0     3.0

I have four developers. Scope has to be fixed on Friday 20 March. We build Monday 23 March to Friday 10 April and the build is ready to install at the end of Monday 13 April. That is 12 developer-weeks and I am keeping one back for testing, so 11. After that the same four people are free for Central work from 20 April, which I can release any day outside a freeze.

A second build for the ships before June is not on. Igor was clear about that.

Samuel
```
