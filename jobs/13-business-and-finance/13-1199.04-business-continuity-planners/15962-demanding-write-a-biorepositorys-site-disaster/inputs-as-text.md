# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT\_systems\_and\_backups.xlsx

[Open the file](inputs/IT_systems_and_backups.xlsx) · Excel workbook, 10 KB

**Sheet: Systems**

| Server room systems, B. Romero, June 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| System | Runs on | What it does | Size (GB) | Needs | Recovery time target | Notes |
| DC01 | Host A | Sign-on and name lookup for everything else | 90 |   | see BIA |   |
| SQL01 | Host A | Databases for the LIMS and for temperature history | 780 | DC01 | see BIA | Temperature history is 500 GB of this, same database files |
| LIMS01 | Host A | LIMS application. Box positions are only held here | 140 | DC01, SQL01 | 8 h | After a restore, allow 1 h for checks before anyone uses it |
| MON01 | Host B | Temperature and power alarms, texts to the on-call phone | 60 | DC01 | 1 h | Loggers keep their own readings for 30 days |
| KEY01 | Host B | Password vault | 40 | DC01 | see BIA |   |
| PRT01 | Host B | Label printing | 50 | DC01, LIMS01 | 72 h | USB license key is plugged into Host B |
| FS01 | Host B | File shares, SOPs, scanned consents | 2900 | DC01 | 72 h |   |
| TEST01, ARC01 | Host C | Test LIMS and old archive | 1600 | DC01 | None | Can be off for weeks |
| Email and phones | Outside provider |   |   | Internet |   | Not in the building |

**Sheet: Power**

| Server room power, on UPS-1 |   |   |
|---|---|---|
| Item | kW | Notes |
| Host A | 1.4 |   |
| Host B | 1.4 |   |
| Host C | 1.1 |   |
| NAS-1 (backup storage) | 0.7 |   |
| Switches, firewall, internet | 0.5 |   |
| UPS losses | 0.5 |   |
| Total | 5.6 | UPS-1 tested April 2026: 20 min at this load |
| CRAC-1 | 4.2 | Not on the UPS. On the generator |

**Sheet: Backup log**

| Backup log, all systems, last 30 nights |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The local backup goes to NAS-1 in the server room. The offsite copy then goes to Ridgeline Backup. A copy can be restored only once it has finished. |   |   |   |   |   |   |   |
| Night of | Local backup start | Local backup end | Local result | Offsite copy start | Offsite copy end | Offsite result | Changed data (GB) |
| 2026-05-16 | 22:00 | 2026-05-17 00:37 | Success | 2026-05-17 01:00 | 2026-05-17 11:41 | Success | 257 |
| 2026-05-17 | 22:00 | 2026-05-18 00:34 | Success | 2026-05-18 01:00 | 2026-05-18 10:44 | Success | 248 |
| 2026-05-18 | 22:00 | 2026-05-19 00:50 | Success | 2026-05-19 01:00 | 2026-05-19 11:38 | Success | 196 |
| 2026-05-19 | 22:00 | 2026-05-20 00:49 | Success | 2026-05-20 01:00 | 2026-05-20 09:13 | Success | 248 |
| 2026-05-20 | 22:00 | 2026-05-21 00:38 | Success | 2026-05-21 01:00 | 2026-05-21 11:31 | Success | 217 |
| 2026-05-21 | 22:00 | 2026-05-22 00:36 | Success | 2026-05-22 01:00 | 2026-05-22 12:13 | Success | 248 |
| 2026-05-22 | 22:00 | 2026-05-23 00:47 | Success | 2026-05-23 01:00 | 2026-05-23 11:30 | Success | 248 |
| 2026-05-23 | 22:00 | 2026-05-24 00:42 | Success | 2026-05-24 01:00 | 2026-05-24 11:53 | Success | 207 |
| 2026-05-24 | 22:00 | 2026-05-25 00:37 | Success | 2026-05-25 01:00 | 2026-05-25 11:52 | Success | 207 |
| 2026-05-25 | 22:00 | 2026-05-26 00:57 | Success | 2026-05-26 01:00 | 2026-05-26 11:23 | Success | 237 |
| 2026-05-26 | 22:00 | 2026-05-27 00:53 | Success | 2026-05-27 01:00 | 2026-05-27 09:13 | Success | 196 |
| 2026-05-27 | 22:00 | 2026-05-28 00:35 | Success | 2026-05-28 01:00 | 2026-05-28 11:41 | Success | 193 |
| 2026-05-28 | 22:00 | 2026-05-29 00:39 | Success | 2026-05-29 01:00 | 2026-05-29 09:17 | Success | 222 |
| 2026-05-29 | 22:00 | 2026-05-30 00:45 | Success | 2026-05-30 01:00 | 2026-05-30 11:42 | Success | 237 |
| 2026-05-30 | 22:00 | 2026-05-31 00:52 | Success | 2026-05-31 01:00 | 2026-05-31 10:59 | Success | 238 |
| 2026-05-31 | 22:00 | 2026-06-01 00:53 | Success | 2026-06-01 01:00 | 2026-06-01 11:37 | Success | 244 |
| 2026-06-01 | 22:00 | 2026-06-02 00:34 | Success | 2026-06-02 01:00 | 2026-06-02 10:43 | Success | 200 |
| 2026-06-02 | 22:00 | 2026-06-03 00:31 | Success | 2026-06-03 01:00 | 2026-06-03 12:40 | Success | 317 |
| 2026-06-03 | 22:00 | 2026-06-04 00:45 | Success | 2026-06-04 01:00 | 2026-06-04 10:05 | Success | 221 |
| 2026-06-04 | 22:00 | 2026-06-05 00:51 | Success | 2026-06-05 01:00 | 2026-06-05 11:01 | Success | 226 |
| 2026-06-05 | 22:00 | 2026-06-06 00:43 | Success | 2026-06-06 01:00 | 2026-06-06 11:19 | Success | 237 |
| 2026-06-06 | 22:00 | 2026-06-07 00:48 | Success | 2026-06-07 01:00 | 2026-06-07 10:39 | Success | 256 |
| 2026-06-07 | 22:00 | 2026-06-08 00:48 | Success | 2026-06-08 01:00 | 2026-06-08 10:54 | Success | 262 |
| 2026-06-08 | 22:00 | 2026-06-09 00:37 | Success | 2026-06-09 01:00 | 2026-06-09 10:36 | Success | 191 |
| 2026-06-09 | 22:00 | 2026-06-10 00:57 | Success | 2026-06-10 01:00 | 2026-06-10 10:21 | Success | 208 |
| 2026-06-10 | 22:00 | 2026-06-11 00:52 | Success | 2026-06-11 01:00 | 2026-06-11 10:33 | Success | 257 |
| 2026-06-11 | 22:00 | 2026-06-12 00:58 | Success | 2026-06-12 01:00 | 2026-06-12 11:36 | Success | 260 |
| 2026-06-12 | 22:00 | 2026-06-13 00:33 | Success | 2026-06-13 01:00 | 2026-06-13 12:12 | Success | 215 |
| 2026-06-13 | 22:00 | 2026-06-14 00:50 | Success | 2026-06-14 01:00 | 2026-06-14 11:36 | Success | 222 |
| 2026-06-14 | 22:00 | 2026-06-15 00:39 | Success | 2026-06-15 01:00 | 2026-06-15 09:41 | Success | 196 |

**Sheet: Offsite restore**

| Ridgeline Backup, what the contract gives us |   |
|---|---|
| Item | Detail |
| Where it restores to | Ridgeline's own hosted servers in Indiana. Staff connect over the internet |
| Who can ask for it | Bryan Romero or Marvin Nguyen, by phone, 24 hours a day |
| Time to get ready | Hosted servers ready 2 hours after the call |
| Restore speed | About 160 GB an hour. One system restores at a time, in the order we give them |
| Encryption | Copies are encrypted with our passphrase. Ridgeline does not have it and cannot reset it |
| Where the passphrase is | KEY01, entry "Ridgeline". Printed copy in the fire safe, Room 104 |
| Last full restore test | None. One file restored 11/2025 |

## business\_impact\_analysis\_2026.docx

[Open the file](inputs/business_impact_analysis_2026.docx) · Word document, 37 KB

#### Business impact analysis 2026

Stillwater Biorepository, 1870 Stanley Avenue, Dayton. SBR-QA-060. Approved by Marvin Nguyen and the board operations committee, 18 March 2026. Prepared by Christian Ray.

##### What we do and what we hold

We store human specimens for hospitals, research groups and diagnostic companies. We have 31 staff and one building. On 1 March we held about 11,800 boxes in ultra-low freezers and five liquid nitrogen vessels.

The loss that matters most is specimens warming past the temperature their depositor allows. Most Class A material was collected once, from people who have since died or finished treatment. It cannot be collected again.

##### Planning basis

The committee asked that the building be able to ride out loss of the electric utility for 72 hours, in summer, during a regional emergency. It also asked for a way through a generator failure during that outage, and through loss of the building.

##### Recovery classes for stored material

| **Class** | **What it is**                                                                  | **Objective**                                                                           |
|-----------|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| A         | Cannot be replaced. Trial specimens, legacy tumor tissue, rare disease material | No excursion past the depositor's limit                                                 |
| B         | Could be collected or made again, at high cost and delay                        | No excursion past the depositor's limit. Class A goes first if both cannot be protected |
| C         | In-house reagents, kits and material awaiting destruction                       | Best effort. Replaceable within two weeks                                               |

##### Recovery objectives for systems

Recovery time runs from the start of the disruption. Recovery point is the most data we accept losing.

| **System**                     | **Recovery time**     | **Recovery point** | **If it is down**                                        |
|--------------------------------|-----------------------|--------------------|----------------------------------------------------------|
| Temperature monitoring (MON01) | 1 hour                | 24 hours           | Read the freezer displays by hand every 30 minutes       |
| LIMS (with its database)       | 8 hours               | 24 hours           | No pulls, no receipts. Box positions cannot be looked up |
| Sign-on (DC01)                 | As needed by the LIMS | 24 hours           | Nobody can sign in                                       |
| File shares (FS01)             | 72 hours              | 24 hours           | Use printed SOPs                                         |
| Label printing                 | 72 hours              | 24 hours           | Handwritten labels, two initials                         |
| Email and phones               | Outside provider      | Outside provider   | Use mobile phones                                        |

##### People

Two people per shift can run the building in an emergency for the first 24 hours. The eight people on the on-call roster are the ones we can count on at night. The other 23 staff are not on call, and may be asked to come in during the day.

##### Loss tolerance

The committee accepts the loss of all Class C material in an event if that protects Class A and Class B. It accepts up to four weeks without new receipts.

## cold\_storage\_register\_2026-06.xlsx

[Open the file](inputs/cold_storage_register_2026-06.xlsx) · Excel workbook, 12 KB

**Sheet: ULT freezers**

| Cold storage register: ultra-low freezers |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stillwater Biorepository, 1870 Stanley Avenue. Updated 12 June 2026, O. White |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average kW is the 30-day branch meter average, May 2026. Running kW is with both compressors on. 480 boxes per unit, both models. Maker's maximum room temperature for both models is 90 F. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Model | Insulation | Serial | Installed | Location | Setpoint (C) | Fill | Boxes | Collection | Panel and circuit | Average kW | Running kW | Notes |
| ULT-01 | Keldane VX-700 | Vacuum panel | KX62445 | 11/2020 | Freezer hall, row A | -70 | 0.84 | 403 | C-04 | EP-1-1 | 0.38 | 1 |   |
| ULT-02 | Borea 86-F | Foam | B86-7468 | 08/2009 | Freezer hall, row A | -70 | 0.71 | 341 | C-02 | EP-1-2 | 0.81 | 1.51 |   |
| ULT-03 | Borea 86-F | Foam | B86-2186 | 07/2016 | Freezer hall, row A | -70 | 0.88 | 422 | C-01 | EP-1-3 | 0.75 | 1.49 |   |
| ULT-04 | Keldane VX-700 | Vacuum panel | KX32337 | 06/2021 | Freezer hall, row A | -70 | 0.46 | 221 | C-04 | EP-1-4 | 0.36 | 0.96 |   |
| ULT-05 | Borea 86-F | Foam | B86-1950 | 07/2016 | Freezer hall, row A | -70 | 0.29 | 139 | C-06 | EP-1-5 | 0.75 | 1.55 |   |
| ULT-06 | Keldane VX-700 | Vacuum panel | KX48140 | 03/2019 | Freezer hall, row A | -80 | 0.93 | 446 | C-02 | EP-1-6 | 0.53 | 1.02 |   |
| ULT-07 | Borea 86-F | Foam | B86-2408 | 05/2014 | Freezer hall, row A | -70 | 0.34 | 163 | C-01 | EP-1-7 | 0.77 | 1.54 | PBMC pellets, trial 0417, still receiving |
| ULT-08 | Borea 86-F | Foam | B86-7851 | 08/2009 | Freezer hall, row A | -80 | 0.82 | 394 | C-05 | EP-1-8 | 1.07 | 1.53 |   |
| ULT-09 | Borea 86-F | Foam | B86-4943 | 08/2009 | Freezer hall, row A | -70 | 0.38 | 182 | C-04 | EP-1-9 | 0.74 | 1.59 | Gasket replaced 02/2026 |
| ULT-10 | Keldane VX-700 | Vacuum panel | KX75642 | 03/2019 | Freezer hall, row A | -80 | 0 | 0 | C-99 | EP-1-10 | 0.51 | 0.97 | Keep empty, keep cold |
| ULT-11 | Borea 86-F | Foam | B86-3028 | 04/2011 | Freezer hall, row A | -70 | 0.67 | 322 | C-04 | EP-1-11 | 0.74 | 1.5 |   |
| ULT-12 | Keldane VX-700 | Vacuum panel | KX28108 | 09/2023 | Freezer hall, row B | -80 | 0.91 | 437 | C-01 | EP-1-12 | 0.53 | 0.97 | Display reads 1 C warm |
| ULT-13 | Borea 86-F | Foam | B86-7499 | 08/2009 | Freezer hall, row B | -70 | 0.55 | 264 | C-90 | EP-1-13 | 0.79 | 1.61 |   |
| ULT-14 | Borea 86-F | Foam | B86-4622 | 08/2009 | Freezer hall, row B | -80 | 0.44 | 211 | C-06 | EP-1-14 | 0.99 | 1.54 | Penhallow asked for -80 to stay. OW |
| ULT-15 | Keldane VX-700 | Vacuum panel | KX37455 | 06/2021 | Freezer hall, row B | -70 | 0.64 | 307 | C-04 | EP-1-15 | 0.38 | 1.03 |   |
| ULT-16 | Borea 86-F | Foam | B86-7867 | 04/2011 | Freezer hall, row B | -80 | 0.76 | 365 | C-02 | EP-1-16 | 1.01 | 1.52 |   |
| ULT-17 | Borea 86-F | Foam | B86-9858 | 08/2009 | Freezer hall, row B | -70 | 0.31 | 149 | C-02 | EP-1-17 | 0.76 | 1.49 |   |
| ULT-18 | Borea 86-F | Foam | B86-6054 | 07/2016 | Freezer hall, row B | -70 | 0.62 | 298 | C-91 | EP-1-18 | 0.8 | 1.59 | Destruction approved, waiting on hauler |
| ULT-19 | Keldane VX-700 | Vacuum panel | KX43688 | 03/2019 | Freezer hall, row B | -70 | 0.72 | 346 | C-01 | EP-1-19 | 0.38 | 0.96 |   |
| ULT-20 | Keldane VX-700 | Vacuum panel | KX44624 | 06/2021 | Freezer hall, row B | -70 | 0.35 | 168 | C-06 | EP-1-20 | 0.39 | 1.02 |   |
| ULT-21 | Borea 86-F | Foam | B86-2596 | 07/2016 | Freezer hall, row B | -70 | 0.9 | 432 | C-04 | EP-1-21 | 0.79 | 1.53 | Door heater replaced 11/2025 |
| ULT-22 | Borea 86-F | Foam | B86-2028 | 07/2016 | Freezer hall, row B | -70 | 0.48 | 230 | C-91 | EP-1-22 | 0.81 | 1.57 | Certificates of destruction pending, 3 depositors |
| ULT-23 | Keldane VX-700 | Vacuum panel | KX27812 | 09/2023 | Freezer hall, row C | -70 | 0.79 | 379 | C-03 | EP-2-1 | 0.38 | 1 |   |
| ULT-24 | Borea 86-F | Foam | B86-4374 | 05/2014 | Freezer hall, row C | -70 | 0.69 | 331 | C-05 | EP-2-2 | 0.76 | 1.54 |   |
| ULT-25 | Keldane VX-700 | Vacuum panel | KX89693 | 02/2022 | Freezer hall, row C | -80 | 0.88 | 422 | C-04 | EP-2-3 | 0.52 | 1.01 |   |
| ULT-26 | Borea 86-F | Foam | B86-6146 | 05/2014 | Freezer hall, row C | -70 | 0.41 | 197 | C-01 | EP-2-4 | 0.77 | 1.59 | Trial 0388 plasma |
| ULT-27 | Borea 86-F | Foam | B86-8424 | 10/2012 | Freezer hall, row C | -70 | 0.33 | 158 | C-04 | EP-2-5 | 0.81 | 1.49 | Wave 2 overflow |
| ULT-28 | Keldane VX-700 | Vacuum panel | KX59291 | 11/2020 | Freezer hall, row C | -70 | 0.52 | 250 | C-02 | EP-2-6 | 0.36 | 0.98 |   |
| ULT-29 | Borea 86-F | Foam | B86-3945 | 04/2011 | Freezer hall, row C | -80 | 0.74 | 355 | C-06 | EP-2-7 | 0.99 | 1.58 |   |
| ULT-30 | Keldane VX-700 | Vacuum panel | KX30728 | 09/2023 | Freezer hall, row C | -70 | 0.4 | 192 | C-90 | EP-2-8 | 0.39 | 1 |   |
| ULT-31 | Borea 86-F | Foam | B86-5919 | 07/2016 | Freezer hall, row C | -70 | 0.26 | 125 | C-04 | EP-2-9 | 0.83 | 1.53 | Wave 6, still receiving |
| ULT-32 | Keldane VX-700 | Vacuum panel | KX84895 | 06/2021 | Freezer hall, row C | -80 | 0.37 | 178 | C-03 | EP-2-10 | 0.48 | 0.97 |   |
| ULT-33 | Keldane VX-700 | Vacuum panel | KX78829 | 06/2021 | Freezer hall, row C | -70 | 0.38 | 182 | C-01 | EP-2-11 | 0.37 | 1.03 | Trial 0417 plasma |
| ULT-34 | Borea 86-F | Foam | B86-2199 | 08/2009 | Freezer hall, row D | -70 | 0.63 | 302 | C-04 | EP-2-12 | 0.79 | 1.5 |   |
| ULT-35 | Borea 86-F | Foam | B86-9387 | 05/2014 | Freezer hall, row D | -70 | 0.27 | 130 | C-91 | EP-2-13 | 0.77 | 1.49 | Destruction approved, waiting on hauler |
| ULT-36 | Keldane VX-700 | Vacuum panel | KX41621 | 06/2021 | Freezer hall, row D | -70 | 0.47 | 226 | C-06 | EP-2-14 | 0.39 | 0.97 |   |
| ULT-37 | Borea 86-F | Foam | B86-3490 | 05/2014 | Freezer hall, row D | -70 | 0.87 | 418 | C-03 | EP-2-15 | 0.75 | 1.57 |   |
| ULT-38 | Borea 86-F | Foam | B86-7909 | 08/2009 | Freezer hall, row D | -80 | 0.93 | 446 | C-01 | EP-2-16 | 1.09 | 1.56 | Rack 4 slide sticks |
| ULT-39 | Borea 86-F | Foam | B86-2271 | 07/2016 | Freezer hall, row D | -80 | 0.36 | 173 | C-05 | EP-2-17 | 1.02 | 1.57 | Biohazard label renewed 03/2026 |
| ULT-40 | Keldane VX-700 | Vacuum panel | KX61123 | 06/2021 | Freezer hall, row D | -70 | 0.66 | 317 | C-04 | EP-2-18 | 0.37 | 0.96 |   |
| ULT-41 | Borea 86-F | Foam | B86-6737 | 07/2016 | Freezer hall, row D | -80 | 0 | 0 | C-99 | EP-2-19 | 1.02 | 1.57 | Keep empty, keep cold |
| ULT-42 | Keldane VX-700 | Vacuum panel | KX85100 | 09/2023 | Freezer hall, row D | -70 | 0.45 | 216 | C-06 | EP-2-20 | 0.39 | 0.98 |   |
| ULT-43 | Borea 86-F | Foam | B86-8474 | 08/2009 | Freezer hall, row D | -70 | 0.58 | 278 | C-90 | EP-2-21 | 0.81 | 1.59 |   |
| ULT-44 | Keldane VX-700 | Vacuum panel | KX32267 | 06/2021 | Freezer hall, row D | -70 | 0.68 | 326 | C-02 | EP-2-22 | 0.37 | 1.04 |   |

**Sheet: Other cold storage**

| Walk-in rooms and liquid nitrogen vessels |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Description | Setpoint | Collection | Contents | Power | Measured kW | Holdover | Notes |
| WIF-1 | Walk-in freezer | -20 C | C-04 | Extracted DNA, 6 wheeled carts. Must stay at or below -15 C | EP-2-25 | 5.8 average, 7.9 running | 11 h from -20 C to -15 C with the door shut (alarm test, 09/2021) | Two compressors |
| WIC-1 | Walk-in cooler | 4 C | C-90 | Collection kits, buffers, media. Replaceable | EP-2-27 | 3.4 | Not tested | Kit stock is about \$6,000 |
| LN-1 | Vapor-phase LN2 vessel | -190 C | C-03 | Cell lines | Controller EP-1-30 | under 0.1 | 9 days from the low-fill mark with no refill | Manual fill valve, rear left |
| LN-2 | Vapor-phase LN2 vessel | -190 C | C-03 | Cell lines | Controller EP-1-30 | under 0.1 | 9 days from the low-fill mark with no refill | Manual fill valve, rear left |
| LN-3 | Vapor-phase LN2 vessel | -190 C | C-01 | Viable PBMC, trials 0388 and 0417 | Controller EP-1-30 | under 0.1 | 8 days from the low-fill mark with no refill | Level 17.5 in. on 10 June |
| LN-4 | Vapor-phase LN2 vessel | -190 C | C-03 | Cell lines, rare disease | Controller EP-1-30 | under 0.1 | 8 days from the low-fill mark with no refill |   |
| LN-5 | Vapor-phase LN2 vessel | -190 C | C-02 | Viable tumor cells | Controller EP-1-30 | under 0.1 | 6 days from the low-fill mark with no refill | Oldest vessel, 2008 |
| BT-1 | Bulk LN2 tank, 1,500 gal, outdoor pad |   |   | Feeds LN-1 to LN-5 at tank pressure | None | 0 |   | Fill solenoids close when the controllers lose power |
| DI-1 | Dry ice bin, loading dock |   |   | Pellet dry ice for shipping | None | 0 |   | 300 lb after each delivery (Tuesday and Friday). Usually about 100 lb left by the next one |

**Sheet: Collections**

| Collections |   |   |   |   |
|---|---|---|---|---|
| Code | Depositor | Material | Recovery class | Agreement file |
| C-01 | Miami Valley Oncology Trials Network | Trial plasma, PBMC pellets and frozen tissue | A | SBR-AGR-0388 |
| C-02 | Dunmore Health System | Legacy fresh-frozen tumor tissue 1998-2014 | A | SBR-AGR-0112 |
| C-03 | Carillon Children's Research Institute | Rare disease tissue and cell lines | A | SBR-AGR-0240 |
| C-04 | Upper Valley Cohort Study | Serum and buffy coat, waves 1-6 | B | SBR-AGR-0197 |
| C-05 | Larch Diagnostics, Inc. | Reactive serum panels (HIV, HBV, HCV positive) | B | SBR-AGR-0331 |
| C-06 | Penhallow Biologics | Stability retains | B | SBR-AGR-0302 |
| C-90 | SBR (in house) | Reagents, kits, controls | C |   |
| C-91 | SBR (in house) | Released material awaiting destruction | C |   |
| C-99 | SBR (in house) | Empty, cold standby | C |   |

## depositor\_storage\_terms.docx

[Open the file](inputs/depositor_storage_terms.docx) · Word document, 37 KB

#### Depositor storage terms

SBR-QA-044. Wording copied from the signed agreements by Christian Ray, 29 May 2026. Only the clauses on storage, moves and notice are here.

##### C-01 Miami Valley Oncology Trials Network (MVOTN)

SBR-AGR-0388, signed 8 January 2024, through 31 December 2028

**4.2** Frozen specimens shall be held at or below -65 C at all times, measured at the warmest shelf. Any reading above -65 C is an excursion, whatever its length.

**4.3** Specimens in liquid nitrogen vapor shall be held at or below -150 C.

**4.5** Specimens shall not share a freezer with the material of any other depositor.

**6.1** Specimens shall be held only at the locations in Exhibit B. Exhibit B lists the Stanley Avenue building and Bellbrook Tissue Services. Any other location needs written authorization from MVOTN Quality before the move. MVOTN answers requests within one business day.

**6.4** The Repository shall tell MVOTN Quality by phone within 4 hours of any excursion, any move of specimens between buildings, or any loss of utility power lasting more than 2 hours.

**7.1** A box-level list with positions shall be made before specimens leave the building and shall travel with them.

##### C-02 Dunmore Health System

SBR-AGR-0112, signed 14 June 2012, renewed 2022

**3.1** Tissue shall be held at or below -60 C.

**3.4** Moves in an emergency may be made to any accredited biorepository. Notice within 24 hours.

**3.6** Tissue may share a freezer with other Class A material if racks are labeled.

##### C-03 Carillon Children's Research Institute

SBR-AGR-0240, signed 2 March 2018, renewed 2023

**5.1** Frozen tissue at or below -60 C. Cell lines at or below -150 C.

**5.3** Emergency moves to any accredited biorepository. Notice within 24 hours.

##### C-04 Upper Valley Cohort Study

SBR-AGR-0197, signed 30 September 2015, renewed 2025

**2.2** Serum and buffy coat at or below -60 C. Extracted DNA at or below -15 C.

**2.5** Emergency moves to any accredited biorepository. Notice within 48 hours.

##### C-05 Larch Diagnostics, Inc.

SBR-AGR-0331, signed 19 May 2021, through 18 May 2027

**3.2** Panels at or below -60 C.

**3.5** Panels are reactive for HIV, HBV or HCV. They shall be handled as Biosafety Level 2 and held only where that level is in place.

**8.1** The Repository shall not tell any third party, including its other depositors, that it stores Larch material, what that material is, or where it is held. Emergency responders and the carriers and sites that handle it are excepted.

**8.2** Notice of an emergency move or excursion within 24 hours.

##### C-06 Penhallow Biologics

SBR-AGR-0302, signed 11 November 2019, renewed yearly

**4.1** Stability retains at or below -60 C.

**4.4** Emergency moves to any accredited biorepository. Notice within 24 hours. Material stays on quality hold until Penhallow releases it.

## electrical\_one-line\_and\_panels\_SBR-FAC-014.pdf

[Open the file](inputs/electrical_one-line_and_panels_SBR-FAC-014.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
SBR-FAC-014 Rev D   Electrical one-line and panel schedules   14 July 2021, measured kW updated May 2026
Page 1
Electrical one-line, 1870 Stanley Avenue, Dayton
UTILITY
Pad transformer 225 kVA
208Y/120 V, 3 phase
MSB  Main switchboard, 800 A
lower level electrical room
GENERATOR G-1
100 kW standby diesel
208Y/120 V, 347 A
250 gal base tank
ATS-L
100 A automatic
ATS-E
400 A automatic
utility side
utility side
generator side
PANEL LS
life safety, 3.2 kW
PANEL EP-1
225 A
PANEL EP-2
225 A
PANEL NP-1
lighting, offices
MTS-1
manual transfer switch, 100 A
Normal position: UTILITY
from MSB
100 A breaker
EP-2 circuit 31/33/35, 100 A breaker
PANEL MP-2
mechanical, 125 A
Notes
1. All gear shown is in the lower level electrical room except G-1 and the transformer.
2. Generator starts and ATS-L and ATS-E transfer by themselves, about 10 s after utility loss.
    They return 30 min after utility is steady.
3. MTS-1 is a padlocked hand switch. Key in the electrical room key box.
4. No outside connection point for a portable generator is installed.

--- page 2 of 4 ---
SBR-FAC-014 Rev D   Electrical one-line and panel schedules   14 July 2021, measured kW updated May 2026
Page 2
Panel EP-1, 208Y/120 V, 225 A, fed from ATS-E
Circuit
Load
Breaker
Average kW
1
ULT-01
20 A 1P
0.38
2
ULT-02
20 A 2P
0.81
3
ULT-03
20 A 2P
0.75
4
ULT-04
20 A 1P
0.36
5
ULT-05
20 A 2P
0.75
6
ULT-06
20 A 1P
0.53
7
ULT-07
20 A 2P
0.77
8
ULT-08
20 A 2P
1.07
9
ULT-09
20 A 2P
0.74
10
ULT-10
20 A 1P
0.51
11
ULT-11
20 A 2P
0.74
12
ULT-12
20 A 1P
0.53
13
ULT-13
20 A 2P
0.79
14
ULT-14
20 A 2P
0.99
Circuit
Load
Breaker
Average kW
15
ULT-15
20 A 1P
0.38
16
ULT-16
20 A 2P
1.01
17
ULT-17
20 A 2P
0.76
18
ULT-18
20 A 2P
0.80
19
ULT-19
20 A 1P
0.38
20
ULT-20
20 A 1P
0.39
21
ULT-21
20 A 2P
0.79
22
ULT-22
20 A 2P
0.81
25/27
UPS-1, server room
60 A 2P
5.6
26/28
CRAC-1, server room cooling
40 A 2P
4.2
30
LN2 fill controllers LN-1 to LN-5
20 A 1P
under 0.1
32 to 42
Spare

--- page 3 of 4 ---
SBR-FAC-014 Rev D   Electrical one-line and panel schedules   14 July 2021, measured kW updated May 2026
Page 3
Panel EP-2, 208Y/120 V, 225 A, fed from ATS-E
Circuit
Load
Breaker
Average kW
1
ULT-23
20 A 1P
0.38
2
ULT-24
20 A 2P
0.76
3
ULT-25
20 A 1P
0.52
4
ULT-26
20 A 2P
0.77
5
ULT-27
20 A 2P
0.81
6
ULT-28
20 A 1P
0.36
7
ULT-29
20 A 2P
0.99
8
ULT-30
20 A 1P
0.39
9
ULT-31
20 A 2P
0.83
10
ULT-32
20 A 1P
0.48
11
ULT-33
20 A 1P
0.37
12
ULT-34
20 A 2P
0.79
13
ULT-35
20 A 2P
0.77
14
ULT-36
20 A 1P
0.39
Circuit
Load
Breaker
Average kW
15
ULT-37
20 A 2P
0.75
16
ULT-38
20 A 2P
1.09
17
ULT-39
20 A 2P
1.02
18
ULT-40
20 A 1P
0.37
19
ULT-41
20 A 2P
1.02
20
ULT-42
20 A 1P
0.39
21
ULT-43
20 A 2P
0.81
22
ULT-44
20 A 1P
0.37
25/26/28
WIF-1 walk-in freezer
40 A 3P
5.8
27/29
WIC-1 walk-in cooler
30 A 2P
3.4
30/32/34
Sample lab outlets, two safety cabinets,
centrifuges
30 A 3P
3.0
31/33/35
MTS-1, generator side
100 A 3P
0 (switch on
utility)
36 to 42
Spare

--- page 4 of 4 ---
SBR-FAC-014 Rev D   Electrical one-line and panel schedules   14 July 2021, measured kW updated May 2026
Page 4
Panel MP-2, 208Y/120 V, 125 A, fed from MTS-1
Circuit
Load
Breaker
Measured kW running
Serves
1/3/5
RTU-3
80 A 3P
19.4
Freezer hall, 25 ton rooftop unit
7/9/11
RTU-2
60 A 3P
13.2
Offices, sample lab, conference
2/4
WH-1
30 A 2P
4.5
Water heater
6
EF-4
20 A 1P
1.5
LN2 room exhaust fan, runs all the time
8
OM-1
15 A 1P
0.1
LN2 room fixed oxygen alarm
10
SP-1
20 A 1P
1.1
Sump pump, electrical room, on float switch
12
Dock door and dock lights
20 A 1P
1.2
Loading dock
13 to 24
Spare
Panel LS, 208Y/120 V, 100 A, fed from ATS-L. Total 3.2 kW measured
Circuit
Load
1
Exit and egress lighting, main level
2
Exit and egress lighting, lower level
3
Fire alarm panel
4
Door access and intrusion panel
5
Freezer hall and electrical room work lights
6
Generator battery charger and block heater
7 to 12
Spare
Panel NP-1 (not on the generator)
Office lighting and outlets, Room 104, lobby, rest rooms, conference room, RTU-1 (corridor and dock), sign.
```

## facility\_event\_log.xlsx

[Open the file](inputs/facility_event_log.xlsx) · Excel workbook, 8 KB

**Sheet: Events**

| Facility event log, 1870 Stanley Avenue |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Time | Type | What happened | Follow-up | Status |
| 2019-05-27 | 23:05 | Utility | Memorial Day tornadoes. Utility out 41 h. Old 60 kW generator carried the hall. Fuel ordered 23:50 on the 27th, truck arrived 10:15 on the 29th. | Account moved to Twin Creek 2020 | Closed |
| 2019-06-03 | 09:00 | Facility | Roof flashing over dock repaired after storm. |   | Closed |
| 2019-11-12 | 06:40 | Equipment | ULT (old unit, since retired) compressor failed. Contents moved to standby unit in 35 min. | Two standby units to stay cold | Closed |
| 2020-03-17 | 08:00 | Facility | Front entrance restricted. Badge access only. |   | Closed |
| 2020-08-28 | 14:20 | Facility | Dock door spring failed. | Replaced | Closed |
| 2021-02-16 | 05:50 | Facility | Frozen condensate line on RTU-2. Offices cold, lab unaffected. | Heat trace added | Closed |
| 2021-05-10 | 10:00 | Facility | RTU-3 replaced (freezer hall). MTS-1 and panel MP-2 went in with it. | Drawings updated | Closed |
| 2021-07-01 | 09:00 | Equipment | New 100 kW generator and ATS-E commissioned. |   | Closed |
| 2021-09-14 | 08:30 | Test | Walk-in freezer WIF-1 alarm test. -20 C to -15 C in 11 h. |   | Closed |
| 2022-04-06 | 16:10 | Equipment | ULT-13 door left ajar 20 min. High alarm. | Reminder to staff | Closed |
| 2022-06-13 | 21:30 | Utility | Storm. Utility out 1 h 05 min. Generator carried. No alarms. |   | Closed |
| 2022-12-23 | 07:15 | Utility | Winter storm. Utility out 5 h 20 min. Outdoor temperature -6 F. Generator carried. Hall reached 79 F. |   | Closed |
| 2023-01-09 | 09:00 | Facility | Two ceiling tiles down in Room 104. Condensate. |   | Closed |
| 2023-03-22 | 13:45 | Equipment | LN-5 low level alarm. Fill solenoid stuck. Filled by hand. | Solenoid replaced | Closed |
| 2023-08-02 | 11:00 | IT | Internet out 3 h. Temperature alarms did not go out by text during that time. Local displays fine. | Asked carrier for credit | Closed |
| 2023-10-18 | 15:30 | Facility | Forklift struck dock bollard. |   | Closed |
| 2024-04-02 | 17:20 | Facility | Heavy rain, 3.1 in. Sump pump ran steadily. Electrical room dry. |   | Closed |
| 2024-08-03 | 14:05 | Utility | Saturday. Transformer fault on Stanley Ave. Utility out 2 h 45 min. Generator picked up in 9 s, 61 kW on the display. Hall temperature from the wall logger: 14:05 70 F, 14:20 75, 14:35 81, 14:50 86, 15:05 90, 15:20 94, 15:35 97, 15:50 99. Nine units in condenser high-temperature alarm from 15:15. … | Condenser filters found dusty and replaced on all 26 Borea units. Filter change now quarterly | Closed |
| 2024-08-06 | 10:00 | Client | Excursion letters sent to two depositors for the 3 August event. |   | Closed |
| 2024-11-19 | 09:10 | Equipment | CRAC-1 high head pressure. Coil cleaned. |   | Closed |
| 2025-01-21 | 06:30 | Equipment | Generator block heater breaker found off. | Added to weekly check | Closed |
| 2025-03-03 | 08:00 | Test | Holdover study started. See SBR-CS-2025-02. |   | Closed |
| 2025-04-05 | 02:15 | Utility | Storm. Utility out 2 h 10 min, generator carried. Electrical room (lower level) had 1.5 in. of water on the floor at 06:30. Bottom of ATS-E enclosure is at 5 in. Wet-vacuumed. | Sump pump tested the same day, worked normally | Closed |
| 2025-07-15 | 13:00 | Facility | Fire alarm, burnt popcorn. Building empty 25 min. |   | Closed |
| 2025-10-06 | 09:00 | Energy | Setpoint program. 32 freezers moved from -80 C to -70 C between 6 and 24 October. Branch meters show the Borea units down from 1.05 to 0.78 kW on average and the Keldanes from 0.50 to 0.38 kW. | Utility rebate received 12/2025 | Closed |
| 2025-12-11 | 10:30 | Equipment | ULT-22 gasket frost. Cleared. |   | Closed |
| 2026-02-19 | 18:40 | Utility | Ice on lines. Utility out 1 h 50 min. Generator carried. Hall reached 74 F, outdoor temperature 24 F. |   | Closed |
| 2026-04-14 | 08:45 | IT | SQL01 patched and restarted. LIMS offline 40 min, so the lab could not look up box positions and held all pulls. |   | Closed |
| 2026-05-12 | 09:00 | Test | Annual generator load test, Hollis Generator Service. | See report | Closed |
| 2026-06-04 | 11:20 | Equipment | ULT-30 fan noise. | Part on order | Open |

## floor\_plan\_SBR-FAC-010.png

[Open the file](inputs/floor_plan_SBR-FAC-010.png) · picture, 154 KB

Picture, 1436 x 864 pixels (154 KB).

## generator\_load\_test\_2026-05-12.pdf

[Open the file](inputs/generator_load_test_2026-05-12.pdf) · PDF, 4 KB

```
Hollis Generator Service   WO H-26-0517
Page 1
Hollis Generator Service
Annual load test and service report. Work order H-26-0517. 12 May 2026. Customer: Stillwater
Biorepository, 1870 Stanley Avenue, Dayton. Site contact: Roy Rios.
Unit
Generator
100 kW / 125 kVA standby, diesel, 208Y/120 V, 2021
Hours before test
118.4
Fuel tank
Base tank, 250 gal. Delivery trucks stop at 90% on the gauge. The engine shuts down on low fuel
at 10%
Fuel sample
Clear and bright, no water
Battery
Replaced March 2026, 13.4 V
Oil and filters
Changed at this visit. Next due at 250 running hours
Load bank test
Load (kW)
Time held
Fuel used (gal/h)
Coolant (F)
Voltage (V)
Frequency (Hz)
25
30 min
2.6
171
208
60.2
50
30 min
4.2
178
208
60.1
75
60 min
5.8
186
207
60.0
100
30 min
7.4
197
206
59.8
Fuel use between these points runs close to a straight line.
Step test
Block added from no load
Voltage dip
Recovery
Result
30 kW
9%
1.6 s
Good
60 kW
18%
3.1 s
Good
75 kW
27%
6.4 s
Contactors chattered. Do not repeat
Building transfer test
Feeder breakers from the main switchboard to ATS-L and ATS-E opened 11:10, main breaker left closed.
Generator at voltage in 7 s. ATS-L transferred at 9 s, ATS-E at 10 s. Building load on the generator display
54 to 56 kW over 40 minutes. MTS-1 was not operated and stayed on utility. Both automatic switches
returned to utility without trouble.
What we advise
1. Plan to hold no more than 80 kW on any run over an hour.
2. Add no more than 60 kW in one block.
3. On runs over 24 hours, check oil level and coolant every 12 hours. Oil can be checked with the engine
running on this model, coolant by the sight glass.
4. Keep 1 gal of 15W-40 on site. There is none in the enclosure now.
5. Tank gauge read 73% when we left.
Technician: field crew 4. Next test due May 2027.
```

## generator\_weekly\_log.csv

[Open the file](inputs/generator_weekly_log.csv) · CSV table, 2 KB

| date | by | started | run\_min | oil\_psi | coolant\_F | battery\_V | tank\_gauge\_pct | notes |
|---|---|---|---|---|---|---|---|---|
| 2025-06-02 | RR | Y | 20 | 56 | 171 | 13.4 | 84 |   |
| 2025-06-09 | RR | Y | 20 | 55 | 170 | 13.4 | 83 |   |
| 2025-06-16 | RR | Y | 20 | 54 | 176 | 13.2 | 83 |   |
| 2025-06-23 | RR | Y | 20 | 58 | 177 | 13.2 | 83 |   |
| 2025-06-30 | RR | Y | 20 | 55 | 174 | 13.5 | 83 |   |
| 2025-07-07 | RR | Y | 20 | 54 | 168 | 13.4 | 82 |   |
| 2025-07-14 | RR | Y | 20 | 53 | 178 | 13.4 | 82 |   |
| 2025-07-21 | RR | Y | 20 | 52 | 172 | 13.6 | 82 |   |
| 2025-07-28 | RR | Y | 20 | 55 | 172 | 13.6 | 81 |   |
| 2025-08-04 | RR | Y | 20 | 53 | 168 | 13.4 | 81 |   |
| 2025-08-11 | RR | Y | 20 | 56 | 175 | 13.1 | 81 |   |
| 2025-08-18 | OW | Y | 20 | 58 | 175 | 13.7 | 80 |   |
| 2025-08-25 | RR | Y | 20 | 53 | 170 | 13.2 | 80 |   |
| 2025-09-01 | RR | Y | 20 | 58 | 179 | 13.5 | 80 | Labor Day, done Tues |
| 2025-09-08 | RR | Y | 20 | 52 | 176 | 13.6 | 79 |   |
| 2025-09-15 | RR | Y | 20 | 53 | 177 | 13.7 | 79 |   |
| 2025-09-22 | RR | Y | 20 | 53 | 178 | 13.3 | 79 |   |
| 2025-09-29 | RR | Y | 20 | 52 | 169 | 13.3 | 78 |   |
| 2025-10-06 | RR | Y | 20 | 55 | 172 | 13.2 | 78 |   |
| 2025-10-13 | RR | Y | 20 | 56 | 172 | 13.7 | 77 |   |
| 2025-10-20 | RR | Y | 20 | 57 | 171 | 13.4 | 77 |   |
| 2025-10-27 | RR | Y | 20 | 52 | 174 | 13.5 | 77 |   |
| 2025-11-03 | RR | Y | 20 | 53 | 175 | 13.6 | 77 |   |
| 2025-11-10 | RR | Y | 20 | 54 | 171 | 13.5 | 76 |   |
| 2025-11-17 | RR | Y | 20 | 55 | 168 | 13.5 | 76 |   |
| 2025-11-24 | RR | Y | 20 | 57 | 174 | 13.2 | 76 |   |
| 2025-12-01 | OW | Y | 20 | 52 | 171 | 13.4 | 90 | Topped off by Twin Creek 11/26 |
| 2025-12-08 | RR | Y | 20 | 53 | 175 | 13.2 | 90 |   |
| 2025-12-15 | RR | Y | 20 | 52 | 177 | 13.4 | 89 |   |
| 2025-12-22 | RR | Y | 20 | 55 | 174 | 13.6 | 89 |   |
| 2025-12-29 | OW | Y | 20 | 53 | 174 | 13.1 | 89 |   |
| 2026-01-05 | OW | Y | 20 | 53 | 174 | 13.1 | 88 |   |
| 2026-01-12 | RR | Y | 20 | 55 | 179 | 13.6 | 88 |   |
| 2026-01-19 | RR | Y | 20 | 53 | 173 | 13.2 | 88 |   |
| 2026-01-26 | OW | Y | 20 | 57 | 175 | 13.1 | 87 | Block heater on. Slow crank |
| 2026-02-02 | RR | Y | 20 | 58 | 173 | 13.7 | 87 |   |
| 2026-02-09 | RR | Y | 20 | 52 | 169 | 13.3 | 86 |   |
| 2026-02-16 | RR | Y | 20 | 56 | 171 | 13.3 | 86 |   |
| 2026-02-23 | RR | Y | 20 | 58 | 174 | 13.2 | 82 | Includes 2/19 outage run |
| 2026-03-02 | RR | Y | 20 | 54 | 176 | 13.7 | 82 |   |
| 2026-03-09 | RR | Y | 20 | 57 | 175 | 13.1 | 82 | Battery swapped |
| 2026-03-16 | RR | Y | 20 | 52 | 174 | 13.1 | 81 |   |
| 2026-03-23 | RR | Y | 20 | 54 | 171 | 13.5 | 81 |   |
| 2026-03-30 | RR | Y | 20 | 54 | 172 | 13.3 | 81 |   |
| 2026-04-06 | RR | Y | 20 | 54 | 179 | 13.5 | 80 |   |
| 2026-04-13 | RR | Y | 20 | 54 | 168 | 13.5 | 80 |   |
| 2026-04-20 | RR | Y | 20 | 52 | 171 | 13.2 | 79 |   |
| 2026-04-27 | RR | Y | 20 | 58 | 174 | 13.6 | 79 |   |
| 2026-05-04 | RR | Y | 20 | 53 | 175 | 13.2 | 78 |   |
| 2026-05-11 | RR | Y | 20 | 58 | 179 | 13.6 | 78 |   |
| 2026-05-18 | RR | Y | 20 | 58 | 173 | 13.4 | 73 | After Hollis load test 5/12 |
| 2026-05-25 | OW | Y | 20 | 52 | 176 | 13.2 | 72 |   |
| 2026-06-01 | RR | Y | 20 | 55 | 169 | 13.5 | 72 |   |
| 2026-06-08 | OW | Y | 20 | 54 | 170 | 13.7 | 71 |   |
| 2026-06-15 | RR | Y | 20 | 54 | 177 | 13.2 | 71 |   |

## holdover\_study\_2025.xlsx

[Open the file](inputs/holdover_study_2025.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| Holdover study, ultra-low freezers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run 3 to 21 March 2025 by O. White and D. Lindqvist. Report SBR-CS-2025-02 |   |   |   |   |   |   |   |
| Door shut and taped, power off at the breaker, room held at 70 F. Temperature is the warmest-shelf probe, in glycol, every 5 minutes. |   |   |   |   |   |   |   |
| Run | Model | Fill | Start (C) | What was done | Time to -60 C | Time to -50 C | Remarks |
| Run 1 | Keldane VX-700 | 84% | -80 | Power off | 8 h 50 min | 14 h 10 min |   |
| Run 2 | Borea 86-F | 85% | -80 | Power off | 5 h 45 min | 9 h 10 min |   |
| Run 3 | Keldane VX-700 | 30% | -80 | Power off | 4 h 55 min | 7 h 45 min |   |
| Run 4 | Borea 86-F | 31% | -80 | Power off | 2 h 55 min | 4 h 35 min | Repeated 20 March, within 5 minutes |
| Run 5 | Borea 86-F | 85% | -80 | Power off, 75 lb of dry ice across the top three shelves at the start | 15 h 30 min | Not reached | Two people took about 10 minutes to charge the unit |
| Run 6 | Borea 86-F | 85% | -60 | Power back on at -60 C, left to recover |   |   | Both compressors ran without a break until the unit was back at -80 C. Meter readings in the log |
| How to use it |   |   |   |   |   |   |   |
| Take units 60% full or more as full (Runs 1 and 2). Take units under 60% as part loaded (Runs 3 and 4). |   |   |   |   |   |   |   |
| Dry ice was only tried as a 75 lb charge. Charge the unit again by 14 hours. Dry ice holds a cold unit cold. It did not pull a warm one down. |   |   |   |   |   |   |   |
| Opening the door for one minute cost 20 to 40 minutes of holdover in a side test, so keep doors shut. |   |   |   |   |   |   |   |

**Sheet: Log**

| Minutes | Run 1 (C) | Run 2 (C) | Run 3 (C) | Run 4 (C) | Run 5 (C) | Run 6 (C) | Run 6 meter (kW) |
|---|---|---|---|---|---|---|---|
| 0 | -80 | -80 | -80 | -80 | -80 | -60 | 1.55 |
| 5 | -79.8 | -79.6 | -79.6 | -79.3 | -79.8 | -60.6 | 1.55 |
| 10 | -79.6 | -79.4 | -79.2 | -78.8 | -79.7 | -61.2 | 1.55 |
| 15 | -79.3 | -79 | -78.8 | -78.1 | -79.5 | -61.7 | 1.53 |
| 20 | -79.1 | -78.7 | -78.5 | -77.4 | -79.4 | -62.3 | 1.57 |
| 25 | -78.9 | -78.3 | -78.1 | -76.8 | -79.2 | -62.8 | 1.53 |
| 30 | -78.7 | -78.1 | -77.7 | -76.2 | -79.1 | -63.3 | 1.58 |
| 35 | -78.6 | -77.7 | -77.4 | -75.5 | -79 | -63.8 | 1.58 |
| 40 | -78.3 | -77.4 | -77 | -74.9 | -78.8 | -64.3 | 1.52 |
| 45 | -78.1 | -77.1 | -76.7 | -74.3 | -78.7 | -64.8 | 1.55 |
| 50 | -78 | -76.8 | -76.3 | -73.7 | -78.6 | -65.3 | 1.57 |
| 55 | -77.7 | -76.6 | -75.9 | -73.1 | -78.5 | -65.7 | 1.58 |
| 60 | -77.5 | -76.2 | -75.5 | -72.6 | -78.4 | -66.1 | 1.55 |
| 65 | -77.3 | -75.9 | -75.2 | -72 | -78.3 | -66.6 | 1.54 |
| 70 | -77.1 | -75.6 | -74.8 | -71.4 | -78.1 | -67 | 1.53 |
| 75 | -76.9 | -75.2 | -74.4 | -70.8 | -78 | -67.4 | 1.58 |
| 80 | -76.7 | -75 | -74.1 | -70.2 | -78 | -67.8 | 1.53 |
| 85 | -76.5 | -74.6 | -73.7 | -69.5 | -77.9 | -68.2 | 1.55 |
| 90 | -76.3 | -74.3 | -73.4 | -69 | -77.8 | -68.6 | 1.53 |
| 95 | -76 | -74 | -73 | -68.4 | -77.7 | -68.9 | 1.55 |
| 100 | -75.9 | -73.7 | -72.7 | -67.8 | -77.6 | -69.3 | 1.58 |
| 105 | -75.7 | -73.4 | -72.3 | -67.3 | -77.5 | -69.7 | 1.53 |
| 110 | -75.5 | -73.1 | -71.9 | -66.7 | -77.5 | -70 | 1.57 |
| 115 | -75.2 | -72.8 | -71.6 | -66.2 | -77.4 | -70.3 | 1.55 |
| 120 | -75 | -72.6 | -71.3 | -65.6 | -77.3 | -70.6 | 1.57 |
| 125 | -74.8 | -72.2 | -70.9 | -65 | -77.2 | -71 | 1.56 |
| 130 | -74.7 | -72 | -70.5 | -64.5 | -77.2 | -71.3 | 1.53 |
| 135 | -74.5 | -71.7 | -70.2 | -63.9 | -77.1 | -71.6 | 1.57 |
| 140 | -74.3 | -71.3 | -69.8 | -63.4 | -77.1 | -71.9 | 1.55 |
| 145 | -74 | -71 | -69.5 | -62.9 | -77 | -72.1 | 1.52 |
| 150 | -73.8 | -70.7 | -69.2 | -62.3 | -76.9 | -72.4 | 1.52 |
| 155 | -73.7 | -70.4 | -68.8 | -61.8 | -76.9 | -72.7 | 1.55 |
| 160 | -73.5 | -70.1 | -68.5 | -61.3 | -76.8 | -73 | 1.55 |
| 165 | -73.3 | -69.9 | -68.1 | -60.8 | -76.8 | -73.2 | 1.54 |
| 170 | -73.1 | -69.6 | -67.8 | -60.2 | -76.7 | -73.5 | 1.53 |
| 175 | -72.9 | -69.3 | -67.4 | -59.7 | -76.7 | -73.7 | 1.54 |
| 180 | -72.7 | -69 | -67.1 | -59.2 | -76.7 | -73.9 | 1.54 |
| 185 | -72.5 | -68.7 | -66.8 | -58.6 | -76.6 | -74.2 | 1.57 |
| 190 | -72.4 | -68.4 | -66.4 | -58.2 | -76.6 | -74.4 | 1.52 |
| 195 | -72.1 | -68.1 | -66.1 | -57.7 | -76.5 | -74.6 | 1.57 |
| 200 | -71.9 | -67.8 | -65.8 | -57.2 | -76.5 | -74.8 | 1.57 |
| 205 | -71.7 | -67.5 | -65.5 | -56.6 | -76.5 | -75 | 1.53 |
| 210 | -71.5 | -67.3 | -65.2 | -56.1 | -76.4 | -75.2 | 1.58 |
| 215 | -71.3 | -67 | -64.9 | -55.7 | -76.4 | -75.4 | 1.56 |
| 220 | -71.2 | -66.7 | -64.5 | -55.2 | -76.3 | -75.6 | 1.57 |
| 225 | -70.9 | -66.5 | -64.1 | -54.7 | -76.3 | -75.8 | 1.54 |
| 230 | -70.7 | -66.1 | -63.9 | -54.2 | -76.3 | -76 | 1.54 |
| 235 | -70.6 | -65.8 | -63.6 | -53.8 | -76.3 | -76.2 | 1.54 |
| 240 | -70.3 | -65.6 | -63.3 | -53.2 | -76.2 | -76.3 | 1.58 |
| 245 | -70.2 | -65.4 | -62.8 | -52.8 | -76.2 | -76.5 | 1.56 |
| 250 | -70 | -65.1 | -62.5 | -52.3 | -76.2 | -76.7 | 1.54 |
| 255 | -69.8 | -64.8 | -62.2 | -51.9 | -76.2 | -76.8 | 1.55 |
| 260 | -69.6 | -64.5 | -62 | -51.4 | -76.1 | -77 | 1.54 |
| 265 | -69.5 | -64.3 | -61.7 | -50.9 | -76.1 | -77.1 | 1.52 |
| 270 | -69.3 | -64 | -61.3 | -50.4 | -76.1 | -77.3 | 1.53 |
| 275 | -69 | -63.7 | -61 | -50 | -76.1 | -77.4 | 1.57 |
| 280 | -68.9 | -63.4 | -60.7 | -49.5 | -76 | -77.6 | 1.54 |
| 285 | -68.7 | -63.1 | -60.4 | -49.1 | -76 | -77.7 | 1.58 |
| 290 | -68.5 | -62.9 | -60.1 |   | -76 | -77.9 | 1.53 |

… (146 more rows in the original file)

## on\_call\_roster\_and\_training.xlsx

[Open the file](inputs/on_call_roster_and_training.xlsx) · Excel workbook, 9 KB

**Sheet: On-call roster**

| On-call roster and training, June to August 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Arrival is door to building, tested in spring 2026. Work phones only. |   |   |   |   |   |   |
| Name | Job | Work phone | Arrival (min) | Weekly on-call rota | Time away | Can act for SBR with |
| Marvin Nguyen | Director of Operations | 937-555-0141 | 40 | No | 3 to 7 August | All vendors, clients, Ridgeline, Tri-State |
| Roy Rios | Facilities Manager | 937-555-0142 | 35 | No, called as needed | 27 June to 12 July | Twin Creek, Linden, Hollis, Valley Pike |
| Omar White | Cold Storage Supervisor | 937-555-0143 | 25 | Yes | None booked | Edgemont, Moraine, Bellbrook, Tri-State |
| Bryan Romero | IT Administrator | 937-555-0144 | 45 | No, called as needed | None booked | Ridgeline |
| Dwight Lindqvist | Cold Storage Technician | 937-555-0145 | 15 | Yes | 20 to 24 July | Edgemont |
| Douglas Williams | Sample Management Lead | 937-555-0146 | 30 | Yes | None booked | Edgemont, Bellbrook |
| Henry Martinez | Courier and Dock Lead | 937-555-0147 | 30 | Yes | 13 to 17 July | Edgemont, Twin Creek |
| Christian Ray | Quality Manager | 937-555-0148 | 50 | No, called as needed | None booked | Clients |

**Sheet: Training**

| Training matrix. Dates are expiry dates. |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Electrical switching (ATS, MTS-1, panels) | Liquid nitrogen handling | Dry ice handling and shipping | Infectious material | Driving the van |
| Marvin Nguyen |   |   |   |   |   |
| Roy Rios | 04/2027 |   |   |   |   |
| Omar White |   | 09/2026 | 02/2027 | 01/2027 | Yes |
| Bryan Romero |   |   |   |   |   |
| Dwight Lindqvist | 11/2025 | 03/2027 | 02/2027 | 01/2027 | Yes |
| Douglas Williams |   |   | 02/2027 | 01/2027 |   |
| Henry Martinez |   |   | 02/2027 | 01/2027 | Yes |
| Christian Ray |   |   |   | 01/2027 |   |

**Sheet: Rota**

| Who carries the on-call phone, 937-555-0140. Changes Monday 08:00 |   |   |
|---|---|---|
| Week of | Primary | Backup |
| 2026-06-15 | Douglas Williams | Omar White |
| 2026-06-22 | Dwight Lindqvist | Henry Martinez |
| 2026-06-29 | Omar White | Douglas Williams |
| 2026-07-06 | Henry Martinez | Dwight Lindqvist |
| 2026-07-13 | Omar White | Douglas Williams |
| 2026-07-20 | Douglas Williams | Henry Martinez |
| 2026-07-27 | Henry Martinez | Omar White |
| 2026-08-03 | Dwight Lindqvist | Douglas Williams |

**Sheet: Equipment**

| Equipment for moving material |   |
|---|---|
| Item | Detail |
| Van | One. Takes 480 boxes a trip in insulated shippers. Cab and cargo area are separate, cargo area has a roof vent |
| Insulated shippers | 40 |
| Cryo gloves and face shields | 6 sets, LN2 room door |
| Portable oxygen meter | 1, calibrated 04/2026, hook in Room 104 |
| Portable CO2 meter | None |
| Hand trucks | 3 |
| Flashlights and headlamps | 8, dock cabinet |

## vendor\_and\_mutual\_aid\_agreements.pdf

[Open the file](inputs/vendor_and_mutual_aid_agreements.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
SBR-FAC-031   Vendor and mutual aid agreements, service terms
Page 1
Vendor and mutual aid agreements
Working file kept by R. Rios. These pages hold the service terms copied from each signed agreement.
Pricing pages are in the finance folder. Last checked 2 March 2026.
1. Twin Creek Fuel Service, diesel
Agreement TC-2207, renewed 1 January 2026. Dispatch 937-555-0171, 24 hours
1.1 Normal service. Orders placed by 14:00 on a business day are delivered the next business day. Small
top-offs carry a $45 trip charge.
1.2 Emergency service. When a county or regional power emergency is in effect, deliveries go by
customer group. Group 1 is hospitals, public safety and water. Group 2 is all other contract customers.
Customer is in Group 2. Group 2 deliveries arrive within 36 hours of the order.
1.3 One open order per customer during an emergency. A new order may be placed as soon as the last
one is delivered. Orders may be canceled at no charge until the truck is loaded.
1.4 Driver fills to 90% on the gauge. Someone from the customer must unlock the fill cap.
2. Edgemont Carbonic, dry ice
Agreement EC-0419, through 31 December 2027. Night desk 937-555-0172, 24 hours
2.1 Standing order. Pellets to fill the customer's 300 lb bin, Tuesday and Friday before noon.
2.2 Emergency order. Edgemont will hold 2,000 lb for the customer at all times and deliver it to the
customer's dock within 3 hours of the call, any hour, in any weather in which roads are open. A further
2,000 lb will follow every 12 hours if asked for with the first order.
2.3 An emergency order may be canceled without charge up to 60 minutes after the call. After that it is
billed in full.
2.4 Orders are taken from the people on the customer's call list. Customer receives and handles the
product with its own trained staff.
3. Moraine Cryogenics, liquid nitrogen
Agreement MC-118, through 30 June 2028. Orders 937-555-0173, after hours 937-555-0174
3.1 Bulk tank filled every second Wednesday. Last fill 10 June 2026, tank at 92%.
3.2 Emergency fill within 48 hours of the call.
4. Valley Pike Power Rental, portable generator
Reservation VP-6620, calendar 2026. Desk 937-555-0175, 24 hours
4.1 One 125 kW towable unit delivered within 24 hours of the call. In a regional emergency units go out in
the order calls come in and no delivery time is promised.
4.2 Customer supplies the connection point and a licensed electrician. Valley Pike does not make the final
connection.

--- page 2 of 3 ---
SBR-FAC-031   Vendor and mutual aid agreements, service terms
Page 2
5. Linden Electric, electrician on call
Service agreement LE-3301. 937-555-0176, 24 hours
5.1 Licensed electrician on site within 4 hours of the call. Hookup of a portable generator at a site with no
connection point is estimated at 6 to 8 hours.
6. Hollis Generator Service
Service agreement H-2021-77. 937-555-0177, 24 hours
6.1 Technician on site within 4 hours of the call for a generator that will not start or will not hold load.
Common parts are on the truck. Other parts are usually next day.

--- page 3 of 3 ---
SBR-FAC-031   Vendor and mutual aid agreements, service terms
Page 3
7. Bellbrook Tissue Services, mutual aid
Memorandum of 9 September 2024, renewed yearly. Accredited biorepository, 11 miles, about 25 minutes
by van. On-call line 937-555-0178
7.1 Each party will make room for the other's frozen material after an event that puts its building or its cold
storage out of use, for up to 30 days.
7.2 Bellbrook sets aside six ultra-low freezers for SBR, 480 boxes each. Two are kept running and empty.
The other four are kept switched off and take 10 hours from start to reach temperature. Bellbrook will start
them when SBR calls.
7.3 Bellbrook will also take up to 8 wheeled carts in its -20 C walk-in freezer.
7.4 Bellbrook does not accept material known to be reactive for HIV, HBV or HCV.
7.5 A receiving technician will be at the Bellbrook dock within 1 hour of the call. SBR brings a box list with
every load. Boxes without one are not accepted.
7.6 The set-aside freezers are on Bellbrook's own generator.
8. Tri-State Specimen Storage, Blue Ash
Agreement TS-1043, through 31 December 2026. Accredited biorepository, 58 miles. Activation line
513-555-0179, 24 hours
8.1 Tri-State reserves 16 ultra-low freezers for the customer, 480 boxes each, all kept at temperature.
8.2 On activation a -80 C truck will be at the customer's dock within 12 hours. The truck holds 3,840 boxes.
It can return for a second load 8 hours after the first.
8.3 Tri-State accepts Biosafety Level 2 material packed and labeled as UN3373, Category B.
8.4 Activation is by the customer's Director of Operations or Cold Storage Supervisor. The activation fee is
due whether or not the truck is loaded.
8.5 A box list goes with every load.
9. Dayton Fire Department, courtesy note
Pre-plan visit 14 October 2025. Emergencies 911
9.1 Crew walked the LN2 room, the bulk tank and the generator. Knox box at the lobby door holds a
master key.
```
