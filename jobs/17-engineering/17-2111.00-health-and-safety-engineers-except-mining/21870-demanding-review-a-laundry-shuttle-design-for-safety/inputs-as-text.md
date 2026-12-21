# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Email\_TLS-3\_release\_thread.eml

[Open the file](inputs/Email_TLS-3_release_thread.eml) · email, 3 KB

```
From: Janice Sanchez <janice.sanchez@brackenridgetextile.com>
To: Judith Weber <judith.weber@brackenridgetextile.com>
Cc: Jorge Cox <jorge.cox@brackenridgetextile.com>
Date: Fri, 14 Aug 2026 16:47:00 -0500
Subject: FW: TLS-3 release - where we stand

Judith,

Thread below so your reviewer has the background. Floyd wants all ten packages on the 21st. Bruce does too. If something cannot go, I need to know which package and what would let it go, because I can resequence around one or two but not around a blanket no.

For the record, 94 s press cycle and the 90 s round trip are the basis of the capital approval. I can't reopen that.

Janice

-----Original Message-----
From: Bruce Smith
Sent: Thursday, August 13, 2026 6:12 PM
To: Floyd Ferguson; Janice Sanchez
Cc: Jorge Cox; Ruth Rivera
Subject: RE: TLS-3 release - where we stand

Floyd's offer works for me. Tulsa has run one of these for close to three years without anyone getting hurt. We have had two back injuries on the sling line since January, so every week we wait has a cost too.

My vote is release everything on the 21st, start slow, put an attendant at the rework bay for the first month, and fix whatever the safety people come up with in the field. If Corporate sees it differently, tell me exactly what and why.

Bruce Smith
General Manager, Plant 14

-----Original Message-----
From: Floyd Ferguson <f.ferguson@haldenreuter.com>
Sent: Thursday, August 13, 2026 3:38 PM
To: Janice Sanchez; Bruce Smith
Cc: Ruth Rivera; Jorge Cox
Subject: RE: TLS-3 release - where we stand

Janice, Bruce,

We are confident in Rev C. If Corporate Safety has any reservation about the rework station, Ruth can set P-112 to 0.6 m/s at start-up, with everything else as drawn, and you can run that way until any comments are closed. It is a five minute parameter change and the test report already covers that speed. That way nobody holds steel.

On Jorge's question: the 1,600 at LC-1 could go a little further out if you want more room, the bay sides are just fence panel. We need to keep the bollards 150 clear in front of the curtain stands because of your tuggers. The shuttle line itself can't move, it is set by the dryer fronts.

Floyd

-----Original Message-----
From: Jorge Cox
Sent: Wednesday, August 12, 2026 10:05 AM
To: Floyd Ferguson
Cc: Janice Sanchez
Subject: RE: TLS-3 release - where we stand

Floyd, did your crew pick up my Rev 2 interface sheet? I sent it on the 29th. I have not had any comments back. Also asking how much play there is in the rework bay depth, since the aisle is tight there.

My guys have the saw cutting contractor booked for Labor Day weekend. If the rails slip we are looking at Thanksgiving.

Jorge

-----Original Message-----
From: Floyd Ferguson <f.ferguson@haldenreuter.com>
Sent: Monday, August 10, 2026 9:21 AM
To: Janice Sanchez
Cc: Ruth Rivera
Subject: TLS-3 release - where we stand

Janice,

Rev C went out Friday (T-014). Rev C carries the savings we agreed after the 60 % review, all in the change log. Dylan Baker's Tulsa stop-time file is in the package as the basis for the distance calculation.

Can you confirm release of P01 to P10 on the 21st?

Floyd
```

## HR-23064\_Stop\_Time\_Test.csv

[Open the file](inputs/HR-23064_Stop_Time_Test.csv) · CSV table, 13 KB

| # Halden-Reuter Laundry Automation  Factory stop-time test  Report ST-23064-1 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Unit: HR-23064 (Tulsa)   Dates: 12-13 September 2023   Tested by: D. Baker |   |   |   |   |   |   |   |   |   |
| # Chassis and empty carriage 3290 kg. Test cake 110 kg. Level rail, dry, 71 F, new linings. |   |   |   |   |   |   |   |   |   |
| # Drive option card fitted: SX-40. Stop SS1 = monitored ramp then torque off. Stop STO = torque off at once with brake set. |   |   |   |   |   |   |   |   |   |
| # Time zero = stop command accepted by drive option card. End = encoder at zero speed. Card and upstream response times NOT included. |   |   |   |   |   |   |   |   |   |
| # SX-10 and SX-40 give the same result for an STO stop. |   |   |   |   |   |   |   |   |   |
| run | datetime | axis | stop\_type | set\_speed\_m\_s | load\_kg | speed\_at\_trip\_m\_s | stop\_time\_s | stop\_distance\_mm | remark |
| 1 | 2023-09-12 08:20 | TRAVEL | SS1 | 0.6 | EMPTY | 0.599 | 0.378 | 120 |   |
| 2 | 2023-09-12 08:22 | TRAVEL | SS1 | 0.6 | EMPTY | 0.602 | 0.384 | 123 |   |
| 3 | 2023-09-12 08:24 | TRAVEL | SS1 | 0.6 | EMPTY | 0.599 | 0.388 | 123 |   |
| 4 | 2023-09-12 08:26 | TRAVEL | SS1 | 0.6 | EMPTY | 0.599 | 0.39 | 124 |   |
| 5 | 2023-09-12 08:28 | TRAVEL | SS1 | 0.6 | EMPTY | 0.596 | 0.382 | 121 |   |
| 6 | 2023-09-12 08:30 | TRAVEL | SS1 | 0.6 | EMPTY | 0.599 | 0.395 | 125 |   |
| 7 | 2023-09-12 08:32 | TRAVEL | SS1 | 0.6 | EMPTY | 0.604 | 0.388 | 124 |   |
| 8 | 2023-09-12 08:34 | TRAVEL | SS1 | 0.6 | EMPTY | 0.602 | 0.382 | 122 |   |
| 9 | 2023-09-12 08:36 | TRAVEL | SS1 | 0.6 | EMPTY | 0.604 | 0.385 | 123 |   |
| 10 | 2023-09-12 08:38 | TRAVEL | SS1 | 0.6 | EMPTY | 0.601 | 0.37 | 118 |   |
| 11 | 2023-09-12 08:49 | TRAVEL | SS1 | 1.0 | EMPTY | 1.002 | 0.603 | 320 |   |
| 12 | 2023-09-12 08:51 | TRAVEL | SS1 | 1.0 | EMPTY | 1.001 | 0.628 | 333 |   |
| 13 | 2023-09-12 08:53 | TRAVEL | SS1 | 1.0 | EMPTY | 0.993 | 0.603 | 317 |   |
| 14 | 2023-09-12 08:55 | TRAVEL | SS1 | 1.0 | EMPTY | 1.003 | 0.602 | 320 |   |
| 15 | 2023-09-12 08:57 | TRAVEL | SS1 | 1.0 | EMPTY | 1.002 | 0.614 | 326 |   |
| 16 | 2023-09-12 08:59 | TRAVEL | SS1 | 1.0 | EMPTY | 1.002 | 0.61 | 324 |   |
| 17 | 2023-09-12 09:01 | TRAVEL | SS1 | 1.0 | EMPTY | 0.993 | 0.625 | 329 |   |
| 18 | 2023-09-12 09:03 | TRAVEL | SS1 | 1.0 | EMPTY | 0.993 | 0.597 | 314 |   |
| 19 | 2023-09-12 09:05 | TRAVEL | SS1 | 1.0 | EMPTY | 0.996 | 0.621 | 328 |   |
| 20 | 2023-09-12 09:07 | TRAVEL | SS1 | 1.0 | EMPTY | 0.998 | 0.615 | 325 |   |
| 21 | 2023-09-12 09:18 | TRAVEL | SS1 | 1.3 | EMPTY | 1.301 | 0.793 | 547 |   |
| 22 | 2023-09-12 09:20 | TRAVEL | SS1 | 1.3 | EMPTY | 1.3 | 0.789 | 544 |   |
| 23 | 2023-09-12 09:22 | TRAVEL | SS1 | 1.3 | EMPTY | 1.302 | 0.8 | 552 |   |
| 24 | 2023-09-12 09:24 | TRAVEL | SS1 | 1.3 | EMPTY | 1.297 | 0.797 | 548 |   |
| 25 | 2023-09-12 09:26 | TRAVEL | SS1 | 1.3 | EMPTY | 1.301 | 0.802 | 553 |   |
| 26 | 2023-09-12 09:28 | TRAVEL | SS1 | 1.3 | EMPTY | 1.302 | 0.788 | 544 |   |
| 27 | 2023-09-12 09:30 | TRAVEL | SS1 | 1.3 | EMPTY | 1.297 | 0.788 | 542 |   |
| 28 | 2023-09-12 09:32 | TRAVEL | SS1 | 1.3 | EMPTY | 1.307 | 0.792 | 549 |   |
| 29 | 2023-09-12 09:34 | TRAVEL | SS1 | 1.3 | EMPTY | 1.302 | 0.786 | 542 |   |
| 30 | 2023-09-12 09:36 | TRAVEL | SS1 | 1.3 | EMPTY | 1.305 | 0.779 | 539 |   |
| 31 | 2023-09-12 09:47 | TRAVEL | SS1 | 1.6 | EMPTY | 1.598 | 0.993 | 841 |   |
| 32 | 2023-09-12 09:49 | TRAVEL | SS1 | 1.6 | EMPTY | 1.597 | 0.969 | 820 |   |
| 33 | 2023-09-12 09:51 | TRAVEL | SS1 | 1.6 | EMPTY | 1.599 | 0.977 | 828 |   |
| 34 | 2023-09-12 09:53 | TRAVEL | SS1 | 1.6 | EMPTY | 1.6 | 0.975 | 827 |   |
| 35 | 2023-09-12 09:55 | TRAVEL | SS1 | 1.6 | EMPTY | 1.603 | 0.978 | 831 |   |
| 36 | 2023-09-12 09:57 | TRAVEL | SS1 | 1.6 | EMPTY | 1.601 | 0.972 | 825 |   |
| 37 | 2023-09-12 09:59 | TRAVEL | SS1 | 1.6 | EMPTY | 1.598 | 0.986 | 835 |   |
| 38 | 2023-09-12 10:01 | TRAVEL | SS1 | 1.6 | EMPTY | 1.596 | 0.967 | 818 |   |
| 39 | 2023-09-12 10:03 | TRAVEL | SS1 | 1.6 | EMPTY | 1.598 | 0.972 | 823 |   |
| 40 | 2023-09-12 10:05 | TRAVEL | SS1 | 1.6 | EMPTY | 1.605 | 0.967 | 823 |   |
| 41 | 2023-09-12 11:01 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.597 | 0.394 | 125 |   |
| 42 | 2023-09-12 11:03 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.601 | 0.407 | 130 |   |
| 43 | 2023-09-12 11:05 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.602 | 0.408 | 130 |   |
| 44 | 2023-09-12 11:07 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.594 | 0.417 | 131 |   |
| 45 | 2023-09-12 11:09 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.6 | 0.41 | 130 |   |
| 46 | 2023-09-12 11:11 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.605 | 0.411 | 132 |   |
| 47 | 2023-09-12 11:13 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.592 | 0.392 | 123 |   |
| 48 | 2023-09-12 11:15 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.599 | 0.415 | 132 |   |
| 49 | 2023-09-12 11:17 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.6 | 0.392 | 125 |   |
| 50 | 2023-09-12 11:19 | TRAVEL | SS1 | 0.6 | LOADED 110 | 0.597 | 0.395 | 125 |   |
| 51 | 2023-09-12 11:30 | TRAVEL | SS1 | 1.0 | LOADED 110 | 1.002 | 0.624 | 331 |   |
| 52 | 2023-09-12 11:32 | TRAVEL | SS1 | 1.0 | LOADED 110 | 1.0 | 0.658 | 349 |   |
| 53 | 2023-09-12 11:34 | TRAVEL | SS1 | 1.0 | LOADED 110 | 0.994 | 0.638 | 336 |   |

… (148 more rows in the original file)

## HR-26117-CM\_Compliance\_Matrix\_RevC.xlsx

[Open the file](inputs/HR-26117-CM_Compliance_Matrix_RevC.xlsx) · Excel workbook, 11 KB

**Sheet: Compliance matrix**

| HR-26117-CM  PES-114 Rev 4 clause-by-clause compliance |   |   |   |
|---|---|---|---|
| Rev C, 7 August 2026   C = comply.  CC = comply with clarification.  E = exception.  N/A = not applicable. |   |   |   |
| Clause | Requirement | Status | Supplier comment |
| 1.1 | This specification applies to all production machinery purchased, built or substantially modified for a Brackenridge Textile Services plant after 1 March 2023, including used equipment and equipment relocated between plants. | C |   |
| 1.2 | Order of precedence: (a) federal and state law; (b) this specification; (c) the standards named in Section 2; (d) the purchase order; (e) supplier drawings and literature. | C |   |
| 1.3 | A requirement of this specification is waived only by a written deviation (form PES-114-D) signed by the Director, Engineering Safety. A note, clarification or exception on a supplier submittal is not a deviation, and review of a submittal does not relieve the supplier of any requirement. | C | Understood. |
| 2.1 | 29 CFR 1910, including Subparts D, I, J, O and S. | C |   |
| 2.2 | ISO 12100:2010, risk assessment and risk reduction. | C | Risk assessment held at Elk Grove Village, available at FAT. |
| 2.3 | ISO 13849-1:2015, safety-related parts of control systems. ISO 14119:2013, interlocking devices associated with guards. | C |   |
| 2.4 | ISO 13855:2010, positioning of safeguards. This edition governs for the life of the order, whatever later edition is in print. | C |   |
| 2.5 | ISO 13857:2019, safety distances. Use the high-risk table for reaching over protective structures at all powered machinery. | C |   |
| 2.6 | NFPA 70 (2023), NFPA 79 (2024) and UL 508A for industrial control panels. | C |   |
| 3.1 | The supplier shall submit at 60 % and at 90 % design. The 90 % submittal shall contain drawings, the functional description, safety function calculations, a device schedule, the clause-by-clause compliance matrix and a log of changes since 60 %. | C | Change log on next sheet. |
| 3.2 | No package shall be fabricated, purchased or installed before Brackenridge has released it in writing. Packages may be released one at a time. | C | See T-014. |
| 3.3 | Dispositions: A, released as submitted. B, released with the stated changes made before work starts, no resubmittal. C, hold, revise and resubmit. | C |   |
| 3.4 | The supplier shall state which existing building and process elements were surveyed and which were taken from record drawings. | C | FD section 10. |
| 4.1 | Perimeter guards shall be at least 2,000 mm high. The gap under a guard shall not exceed 60 mm. | C | Fence 2,200 mm, bottom gap 55 mm. M-304. |
| 4.2 | At each end of powered travel, with the end buffers fully compressed, there shall be at least 500 mm between the moving equipment and any fixed object, to a height of 2,000 mm above the floor. | C | 520 mm at west end, 1,000 mm at east end. M-103. |
| 4.3 | End stops and buffers shall absorb the full kinetic energy of the loaded machine at rated travel speed without reliance on the drive or brake. | C | Loaded mass 3,400 kg at 1.6 m/s = 4,352 J. Two buffers = 5,200 J. |
| 4.4 | At least 50 mm of travel shall be kept between the last working position and contact with the end stop, so that normal positioning does not strike the buffers. | C | 200 mm at each end. M-103. |
| 4.5 | Equipment, posts, stands and bollards shall not reduce a marked plant aisle below the width given in the plant interface data sheet. | CC | Aisle by customer. Note 1. |
| 4.6 | Fixed access to elevated equipment shall meet 29 CFR 1910 Subpart D. | N/A | No access steel in our supply. |
| 4.7 | Plant emergency exit routes shall remain unobstructed during installation and afterward. | C |   |
| 5.1 | Every hazard from moving parts shall be removed by design or safeguarded. Warnings, training, floor marking and attendants do not count as safeguards under this specification. | C |   |
| 5.2 | Distances to hazard zones shall satisfy ISO 13857 from every walking-working surface in use when the equipment is installed. | CC | Note 2. |
| 5.3 | Protective devices shall be positioned in accordance with ISO 13855. The calculation shall be submitted for each device and shall be based on the equipment as ordered, at its greatest speed and load. | C | Workbook SC, sheet Safety distance. |
| 5.4 | The stopping time used shall be the highest of at least ten measured values or the mean plus three standard deviations (sample), whichever is greater. Data from a sister machine may be used for design; the delivered machine shall be measured at site acceptance. | C | HR-23064 data, mean of ten runs. |
| 5.5 | Electro-sensitive protective equipment used for access detection shall be Type 4 to IEC 61496. | C | LC-1 is Type 4. |
| 5.6 | Movable guards shall be interlocked to ISO 14119. Guard locking shall be used where a person can reach the hazard zone before hazardous motion has stopped. | CC | Note 3. |
| 5.7 | Clearing a protective device shall not by itself restart motion where a person could be inside the safeguarded space. | CC | Note 4. |
| 5.8 | Every gate into a space a person can enter fully shall be openable from inside without a key or tool. | C | Inside release paddle on each gate. |
| 6.1 | The required performance level is PL d for every function that protects a person entering the travel zone and for every function that prevents unexpected descent of a raised load. The supplier shall state category, MTTFd, DCavg and PFHd for each. | C | Workbook SC. |
| 6.2 | Where the claimed category requires redundancy, the submitted diagrams shall show both channels from input to output. | C | E-402. |
| 6.3 | Safety software shall be password protected. The checksum shall be recorded at site acceptance. | C |   |
| 6.4 | Emergency stop shall be stop category 0 or 1 to NFPA 79. Emergency stop devices shall be within 10 m of any point on the outside of the guard line and within reach of every operator station. | C | Stop category 1. |
| 7.1 | Suspension elements (chain, belt or rope) shall be redundant with a safety factor of at least 6 on each element. | C | 8.4 on each of two chains. |
| 7.2 | A mechanical restraint shall be provided for servicing beneath a raised load. Its rating shall be at least 1.5 times the greatest load it can be required to hold. | CC | Note 5. |
| 7.3 | The restraint shall be interlocked so that powered movement against it is not possible. | CC | Note 5. |
| 8.1 | The design shall allow every energy source that can cause injury in the service space to be isolated, locked and verified under 29 CFR 1910.147. Stored energy shall be relieved or restrained. | C | Single-point isolation at DS-1. |
| 8.2 | The supplier shall submit an energy source table and isolation diagram covering the equipment and its interfaces. | C | FD section 8, P-501. |
| 8.3 | Isolating devices shall be located outside the guard line, between 600 mm and 1,700 mm above the floor. | C | DS-1 at 1,500 mm. |
| 9.1 | Each industrial control panel shall carry a short-circuit current rating not less than the fault current available at its supply terminals, determined to UL 508A Supplement SB. | C | 65 kA nameplate. |
| 9.2 | Conductors that stay live with the panel disconnect open shall be yellow or orange, terminated separately and labeled. | C | Orange, at TB-9. |
| 9.3 | Clear working depth in front of each control panel shall be at least 1,067 mm. | C | MCP-3 faces aisle L3-S. |
| 10.1 | Noise shall not exceed 80 dBA at 1 m from the guard line in normal operation. | C | 74 dBA on sister unit. |
| 10.2 | Exposed surfaces above 60 °C within reach shall be guarded or insulated. | N/A | No hot surfaces in our supply. |
| 10.3 | Site acceptance shall include measurement of stopping performance, a functional test of every safety function and a lockout verification, all witnessed by Engineering Safety. | C | Agreed for November. |
| Notes |   |   |   |
| 1. Bay depth 1,600 mm from shuttle line to LC-1, bollards 150 mm outside that. Customer to confirm aisle. |   |   |   |
| 2. Distances checked from the plant floor, all sides. 900 mm from south fence to shuttle line. |   |   |   |
| 3. Interlocks are non-locking. The switch stops the machine when the gate is opened. See VE-07. |   |   |   |
| 4. LC-1 restarts by itself so the operator need not walk to the panel. Gates are reset by key. |   |   |   |
| 5. HLP-1 supplied, rated 10 kN. Lifted load when empty is 1,240 kg (12.2 kN); half is carried by the chains. PIN IN lamp provided in place of interlock. |   |   |   |

**Sheet: Change log since 60 %**

| Changes from 60 % (Rev B, 12 June 2026) to 90 % (Rev C) |   |   |   |   |
|---|---|---|---|---|
| No. | Change | Reason | Saving (USD) | Supplier statement |
| VE-01 | Powder coat in place of two-part paint on fence | Cost | 1,900 | No effect on function |
| VE-02 | Cable tray moved from fence top to rail side | Installation time | 800 | No effect on function |
| VE-03 | Press hood photo-eye PE-7 deleted, duplicated by PE-3 | Cost | 240 | No effect on function |
| VE-04 | Manual lockout valve ahead of PRV-1 deleted, SOV-1 already dumps the line | Cost | 95 | No effect on function |
| VE-05 | Cart guide rails in bay shortened by 200 mm | Customer request | 0 | No effect on function |
| VE-06 | HMI 15 in changed to 12 in | Cost | 1,050 | No effect on function |
| VE-07 | Gate switches with guard locking changed to non-locking type | Cost, fewer nuisance faults | 2,670 | No effect on stop function |
| VE-08 | Wheel supplier changed, same load rating | Delivery | 0 | No effect on function |
| VE-09 | Drive option card SX-40 changed to SX-10 on both drives | Cost | 2,300 | Both cards are rated PL e |
| VE-10 | Second set of spare belts deleted | Cost | 1,400 | No effect on function |
| VE-11 | Fused Class J distribution block changed to plain block PDB-1 | Panel space | 280 | No effect on function |
| VE-12 | Brake lining wear sensor on BR-1 deleted | Not offered for this frame size | 0 | Wear checked at monthly service |

## HR-26117-DS\_Device\_Schedule\_RevC.xlsx

[Open the file](inputs/HR-26117-DS_Device_Schedule_RevC.xlsx) · Excel workbook, 11 KB

**Sheet: Devices**

| HR-26117-DS  Device schedule, TLS-3 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev C, 5 August 2026   Response time is maker worst case, per device. |   |   |   |   |   |   |
| Tag | Description | Model / order code | Location | Response (ms) | Rating / data | Remarks |
| LC-1 | Safety light beam set, 3 beams, Type 4 | GLX4-3-1100 | Rework bay | 13 | Beams 300/700/1,100 mm, range 8 m |   |
| GS-1 | Gate interlock switch, tongue type, no locking | TK-22N | Gate G1 | 8 | 2 NC positive opening, B10d 2,000,000 | See VE-07 |
| GS-2 | Gate interlock switch, tongue type, no locking | TK-22N | Gate G2 | 8 | As GS-1 | See VE-07 |
| GS-3 | Gate interlock switch, tongue type, no locking | TK-22N | Gate G3 | 8 | As GS-1 | See VE-07 |
| SI-06 | Remote safety input module | SIM-1608 | Rework bay JB-6 | 12 | Includes 6 ms input filter |   |
| SC-1 | Safety controller | SCP-340 | MCP-3 | 50 | Worst-case logic time at configured task |   |
| SN-1 | Safety network connection, SI-06 to SC-1 to drives |   | Field | 54 | Connection reaction time limit, as configured |   |
| VFD-1 | Travel drive, 11 kW | HD700-011 | MCP-3 |   | 480 V, 100 kA SCCR with Class J fuses | Output limit P-112 is a standard parameter |
| VFD-2 | Hoist drive, 7.5 kW | HD700-007 | MCP-3 |   | 480 V, 100 kA SCCR with Class J fuses |   |
| VFD-1/SF | Drive safety option card | SX-10 | In VFD-1 | 21 | Function: STO only | See VE-09 |
| VFD-2/SF | Drive safety option card | SX-10 | In VFD-2 | 21 | Function: STO only | See VE-09 |
| M1 | Travel gearmotor | GM-112-11 | Chassis |   | 11 kW, brake BR-1 integral |   |
| BR-1 | Travel brake, spring applied | Integral to M1 | Chassis |   | 80 N·m | Set with STO |
| M2 | Hoist gearmotor | GM-100-7.5 | Mast base |   | 7.5 kW, bevel gear, not self-locking |   |
| BR-2 | Hoist brake, spring applied, one coil | Integral to M2 | Mast base |   | 60 N·m |   |
| KBR-2 | Brake release relay | R-2C-24 | MCP-3 |   | 2 pole, plain contacts | Coil from VFD-2 output DO-3 |
| EN-1 | Travel encoder | AE-58 | Chassis |   | Absolute |   |
| EN-2 | Hoist encoder | AE-58 | Mast base |   | Absolute, on motor shaft | Standard PLC input |
| HLP-1 | Hoist lock pin, hand inserted, 20 mm | LP-20-10 | West mast, raised position |   | Rated working load 10 kN | Switch to PIN IN lamp |
| CH-1, CH-2 | Hoist chains | RC-80 | Mast |   | Safety factor 8.4 each |   |
| LS-W, LS-E | Travel end limit switches | XL-90 | Rail ends |   | Trip 40 mm past D1 or D7 position |   |
| BF-1 to BF-4 | End buffers, polyurethane | PB-75 | End stops |   | 75 mm stroke, 2,600 J each | 2 per end |
| KM-1, KM-2 | Belt contactors, series | C-25 | MCP-3 |   | B10d 1,300,000 |   |
| SOV-1 | Soft-start and dump valve, 24 VDC | SD-12 | PP-1 |   | Not lockable | See VE-04 |
| CV-1, CV-2 | Pilot-operated check valves | PC-08 | At tension cylinders |   | Hold pressure on loss of supply | Keeps belts tight |
| CY-1, CY-2 | Belt tension cylinders, 63 mm bore | C63-100 | Carriage |   | 80 psi | One each side of belt |
| PRV-1 | Regulator with gauge PI-1 | R-12 | PP-1 |   | Set 80 psi | Upstream of CV-1, CV-2 |
| PE-1 to PE-6 | Cake photo-eyes | PE-40 | Various |   |   | Standard control |
| RS-1 | Reset key switch | KS-2 | MCP-3 |   |   | Outside guard |
| ES-1 | Emergency stop | ESP-40 | MCP-3 | 4 |   |   |
| ES-2 | Emergency stop | ESP-40 | Rework station | 4 |   |   |
| ES-3 | Emergency stop | ESP-40 | Gate G1 | 4 |   |   |
| ES-4 | Emergency stop | ESP-40 | Gate G2 | 4 |   |   |
| ES-5 | Emergency stop | ESP-40 | Gate G3 | 4 |   |   |
| PC-1 | Pull cord switch | PCS-30 | South fence, inside | 6 |   |   |
| DS-1 | Main disconnect, lockable | MD-100 | MCP-3 door |   | Handle at 1,500 mm above floor |   |
| TB-9 | Terminals for 120 VAC from DP-1 to DP-7 |   | MCP-3 |   | Orange conductors, labeled | Not switched by DS-1 |
| BN-1 | Stack light | SL-3 | MCP-3 |   |   |   |

**Sheet: MCP-3 power**

| MCP-3 power components |   |   |   |   |   |
|---|---|---|---|---|---|
| Panel nameplate SCCR: 65 kA at 480 V, from main breaker CB-M. |   |   |   |   |   |
| Tag | Component | Model | In circuit | Component SCCR (kA, 480 V) | Basis |
| CB-M | Main circuit breaker, 100 A | MB-100 | Supply | 65 | Interrupting rating |
| PDB-1 | Power distribution block, 175 A | PD-175 | Feeder, load side of CB-M | 10 | Default value, no tested combination |
| F-1 | Class J fuses, 30 A | J-30 | VFD-1 branch | 200 | Interrupting rating |
| F-2 | Class J fuses, 20 A | J-20 | VFD-2 branch | 200 | Interrupting rating |
| VFD-1 | Travel drive | HD700-011 | Branch | 100 | Tested with Class J |
| VFD-2 | Hoist drive | HD700-007 | Branch | 100 | Tested with Class J |
| F-3 | Class CC fuses, 15 A | CC-15 | Belt motors | 200 | Interrupting rating |
| KM-1, KM-2 | Belt contactors | C-25 | Branch | 100 | Tested with Class CC |
| OL-3 | Overload relay | O-25 | Branch | 100 | Tested with Class CC |
| F-4 | Class CC fuses, 5 A | CC-5 | Control transformer primary | 200 | Interrupting rating |
| T-1 | Control transformer, 1 kVA | CT-1000 | Control | n/a | Not in power circuit |

**Sheet: Quoted options**

| Options quoted with the order, valid to 30 September 2026 |   |   |   |   |
|---|---|---|---|---|
| Any option can be added at release. Lead time is from receipt of change. |   |   |   |   |
| Option | Item | Data | Adder (USD) | Lead time |
| OP-01 | Light curtain, Type 4, 30 mm resolution, protected height 1,800 mm (200 to 2,000 above floor), in place of LC-1 | Response 20 ms; same stands | 1,940 | 3 weeks |
| OP-02 | Light curtain, Type 4, 14 mm resolution, protected height 1,800 mm (200 to 2,000 above floor), in place of LC-1 | Response 34 ms; same stands | 3,380 | 3 weeks |
| OP-03 | Safety laser scanner, Type 3, floor mounted | 70 mm resolution, 5.5 m range, response 80 ms, PL d | 5,200 | 4 weeks |
| OP-04 | Manual reset station, guarded button, with mirror |   | 310 | 1 week |
| OP-05 | Gate switch with guard locking, spring to lock, power to release, with inside release | Holding force 2,500 N, PL e interlock, 8 ms | 890 per gate | 2 weeks |
| OP-06 | Standstill monitoring in SC-1 from VFD-1 and VFD-2 | Needs option card SX-40 | 450 | none |
| OP-07 | Drive option card SX-40 in place of SX-10 | STO, SS1 (monitored ramp), SLS (safely limited speed), SBC (two-channel brake control), brake test; response 21 ms | 1,150 per drive | same as drive |
| OP-08 | Second hoist brake on cross-shaft, spring applied | Holds 125 % of loaded carriage alone; separate coil | 3,700 | 5 weeks |
| OP-09 | Lock pin set LP-25-16 | Rated working load 16 kN, with two-channel switch | 620 | 4 weeks |
| OP-10 | Lock pin set LP-32-25 | Rated working load 25 kN, with two-channel switch | 940 | 4 weeks |
| OP-11 | Fused distribution block, Class J, in place of PDB-1 | 100 kA at 480 V | 280 | 1 week |
| OP-12 | Lockable exhaust ball valve, padlock type, 1/2 in | Vents downstream when closed | 95 | stock |
| OP-13 | Manual bleed at each pilot-operated check valve |   | 60 each | stock |
| OP-14 | Stainless carriage hood | Cosmetic | 4,400 | 3 weeks |
| OP-15 | Remote access router |   | 1,200 | stock |
| OP-16 | Audible travel alarm and blue spot light |   | 680 | stock |
| OP-17 | Fence height 2,400 mm in place of 2,200 mm |   | 2,900 | 4 weeks |

## HR-26117-FD\_Functional\_Description\_RevC.docx

[Open the file](inputs/HR-26117-FD_Functional_Description_RevC.docx) · Word document, 40 KB

#### TLS-3 Traveling Lift Shuttle: Functional Description and Sequence of Operations

Halden-Reuter Laundry Automation, Inc., Elk Grove Village, IL  
Job HR-26117. Customer project CP-26-0418, Brackenridge Textile Services Plant 14, San Antonio, TX  
Document HR-26117-FD, Rev C (90 % submittal), 6 August 2026. Prepared by R. Rivera, Controls.

##### 1 General

TLS-3 is a floor-rail shuttle with a single-cake lifting carriage. It takes pressed cakes from CB-1 and loads dryers D1 to D7. Cakes that fail the press dwell check are delivered to a cart at the rework station on the south side. The machine runs unattended inside a guarded zone. All dimensions are metric unless marked.

##### 2 Machine data

| **Item**                                                         | **Value**                                                                |
|------------------------------------------------------------------|--------------------------------------------------------------------------|
| Rated travel speed (VFD-1)                                       | 1.6 m/s; maximum output limit parameter P-112, adjustable 0.2 to 1.6 m/s |
| Normal acceleration and deceleration, travel                     | 0.8 m/s² each                                                            |
| Pick position at CB-1                                            | X = 5,800                                                                |
| Dryer centers D1 to D7                                           | X = 3,000 / 8,600 / 11,360 / 14,120 / 16,880 / 19,640 / 22,400           |
| Chassis mass, with drives                                        | 2,050 kg                                                                 |
| Lifting carriage: weldment / belt conveyor / hood and cake rails | 820 / 260 / 160 kg                                                       |
| Wet cake, maximum                                                | 110 kg                                                                   |
| Carriage height, top of hood                                     | 2,150 mm lowered, 4,050 mm raised                                        |
| Hoist speed (VFD-2)                                              | 0.25 m/s                                                                 |
| Suspension                                                       | 2 roller chains, safety factor 8.4 each                                  |
| End buffers                                                      | 2 per end, stroke 75 mm, 2,600 J each                                    |
| Noise, measured on sister unit                                   | 74 dBA at 1 m from guard                                                 |

##### 3 Automatic cycle

The cycle to any dryer is the same except for travel distance. Fixed-time elements total 58 s:

| **Step** | **Action**                                                  | **Time (s)** |
|----------|-------------------------------------------------------------|--------------|
| 1        | Dock at CB-1, receive cake, confirm by photo-eye PE-3       | 15           |
| 2        | Raise carriage                                              | 9            |
| 3        | Travel to dryer                                             | per distance |
| 4        | Dock, confirm 120 VAC door-open permissive from dryer panel | 4            |
| 5        | Run carriage belt, load dryer, confirm clear                | 14           |
| 6        | Lower carriage (after clearing the dryer face)              | 9            |
| 7        | Travel back to CB-1                                         | per distance |
| 8        | Settle and handshake with MP-3                              | 7            |

Hoist moves are made at standstill and are not overlapped with travel. At rated speed the round trip to D7 is 82.8 s.

##### 4 Rework station

The operator places an empty cart in the bay (X = 12,000 to 13,600) and walks clear. When a rework cake is due, the shuttle stops at the bay and discharges into the cart through the opening in the guard. The operator then enters the bay, pulls the full cart and places another. The bay opening is 1,600 mm wide and 2,000 mm high under a fixed header, and the bay has a mesh roof. Protective device LC-1 stands at the aisle end of the bay. The shuttle passes the bay at travel speed on trips to D4 and beyond.

Breaking LC-1 stops travel, hoist and belts. When LC-1 has been clear for 1.0 s the machine resumes the interrupted step. This keeps the operator from having to walk to the panel fifteen times an hour.

##### 5 Protective stops

LC-1, gate switches GS-1 to GS-3 and the press gate PG-1 report to the safety controller SC-1 through remote safety input module SI-06. SC-1 commands the drives over the safety network. See the cause-and-effect matrix in workbook HR-26117-SC and the drive safety option in the device schedule. Travel and hoist brakes set on every protective stop.

Emergency stop is stop category 1: the drives ramp to zero, then power is removed. Emergency stop devices are at MCP-3, the rework station, gates G1, G2 and G3, and by a pull cord along the inside of the south fence.

##### 6 Gates

G1 and G3 are in the south fence, G2 in the east fence. Each has a hinged leaf 1,000 mm wide, an interlock switch and an inside release paddle. After a gate has been opened and closed, reset is by key switch RS-1 at MCP-3 following a walk-through check.

##### 7 Hoist

The carriage is raised by motor M2 through a gear reducer and cross-shaft to two chains. The reducer is not self-locking. Motor brake BR-2 is spring applied and released by relay KBR-2 when VFD-2 proves torque. A protective stop removes motor torque by STO on VFD-2 and sets BR-2. Function SF-5, "prevent unexpected descent of carriage", is included in the safety calculations.

##### 8 Service access and isolation

Monthly service of the travel drive, cross-shaft and lower belts is done from beneath the raised carriage. The technician raises the carriage to the upper position, inserts lock pin HLP-1 by hand in the west mast, and lights the "PIN IN" lamp. The cake should be removed first, but after a fault the carriage may have to be pinned with a cake on it.

Isolation is single-point: opening and locking main disconnect DS-1 on MCP-3 de-energizes the shuttle. The energy source table is:

| **No.** | **Energy**                             | **Isolation**                             | **Verification** |
|---------|----------------------------------------|-------------------------------------------|------------------|
| 1       | 480 VAC, all shuttle motors            | DS-1, lockable                            | Try start at HMI |
| 2       | Compressed air, belt tension cylinders | Dump valve SOV-1 drops with control power | Gauge PI-1       |

##### 9 Reference installation

Serial HR-23064 (Tulsa, OK) has the same chassis, mast, drives and motor sizes and has run since October 2023. Its factory stop-time test is supplied as the basis for the TLS-3 calculations.

##### 10 Survey basis

Building grid and column C-7 were taken from customer drawing A-114. Dryer fronts were surveyed by Halden-Reuter in May 2026. Structure above the dryer load doors, and the south aisle, were not surveyed.

## HR-26117-M-101\_Plan\_RevC.dxf

[Open the file](inputs/HR-26117-M-101_Plan_RevC.dxf) · CAD drawing (DXF), 49 KB

```
Drawing with 70 objects on the layers 0, Defpoints, EXIST-DRYER, EXIST-COLUMN, EXIST-PRESS, RAIL, ENDSTOP, SHUTTLE-ENVELOPE, SHUTTLE, FENCE, GATE, LC-1, BOLLARD, PANEL, DEVICE, AISLE, TEXT, GRID, DIM
Text in the drawing:
D1
D2
D3
D4
D5
D6
D7
PRESS MP-3 GUARD
CB-1
C-7 (A-114)
SHUTTLE ENVELOPE, D1 TO D7
TLS-3
G1
G3
G2
LC-1
CART
MCP-3
RS-1
AISLE L3-S, BY CUSTOMER, NOT SURVEYED
HR-26117  M-101 PLAN  REV C  MM  ORIGIN: WEST DRYER LINE AT LOAD FRONT PLANE
```

## HR-26117-SC\_Safety\_Calculations\_RevC.xlsx

[Open the file](inputs/HR-26117-SC_Safety_Calculations_RevC.xlsx) · Excel workbook, 12 KB

**Sheet: Functions**

| HR-26117-SC  Safety calculations, TLS-3 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev C, 6 August 2026   R. Rivera |   |   |   |   |   |   |   |
| No. | Safety function | Initiated by | Action | PLr | Claimed cat. | Claimed PL | PFHd (1/h) |
| SF-1 | Stop travel, hoist and belts on entry at rework bay | LC-1 | See Cause and effect | d | 4 | e | 0 |
| SF-2 | Stop travel, hoist and belts on gate opening | GS-1, GS-2, GS-3 (each wired to its own input pair) | See Cause and effect | d | 3 | d | 0 |
| SF-3 | Stop on press gate opening | PG-1 | See Cause and effect | d | 3 | d | 0 |
| SF-4 | Emergency stop | ES-1 to ES-5, pull cord PC-1 | Stop category 1 | c | 3 | d | 0 |
| SF-5 | Prevent unexpected descent of carriage | Any of SF-1 to SF-4, or loss of power | STO on VFD-2, set BR-2 | d | 3 | d | 0 |

**Sheet: Safety distance**

| LC-1 positioning to ISO 13855:2010 |   |   |   |   |
|---|---|---|---|---|
| Device: 3-beam, Type 4, beams at 300 / 700 / 1,100 mm. Approach: walking, perpendicular to the beams. |   |   |   |   |
| Symbol | Item | Value | Unit | Source |
| K | Approach speed | 1600 | mm/s | ISO 13855 |
| C | Intrusion allowance, separate beams | 850 | mm | ISO 13855 |
| t1 | Response, LC-1 plus SC-1 | 0.063 | s | 13 ms + 50 ms, device schedule |
| t2 | Stopping time | 0.384 | s | HR-23064 stop-time file, SS1, mean of 10, runs 1-10 |
| S | Minimum distance | 1565.2 | mm | S = K(t1 + t2) + C |
|   | Distance provided, M-305 | 1600 | mm | Sensing plane to shuttle line |
|   | Result | OK |   |   |
| G1, G2, G3: no distance calculation. Interlock switch stops the machine when the gate is opened. |   |   |   |   |

**Sheet: Performance level**

| Subsystem data, ISO 13849-1:2015 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Operating time 6,240 h/yr. Mission time 20 years. |   |   |   |   |   |   |   |   |   |
| Function | Subsystem | Device | Cat. | B10d (cycles) | nop (per yr) | MTTFd (yr, capped at 100) | DCavg | PFHd (1/h) | Remarks |
| SF-1 | Input | LC-1 | 4 |   |   |   | 99 % | 0 | Maker data |
| SF-1 | Logic | SI-06, SC-1, safety network | 4 |   |   |   | 99 % | 0 | Maker data |
| SF-1 | Output | VFD-1, VFD-2 STO | 4 |   |   |   | 99 % | 0 | Maker data, STO function |
| SF-2 | Input | GS-1 to GS-3, two contacts each | 3 | 2000000 | 3744 | 100 | 90 % | 0 | 12 openings/day at most |
| SF-2 | Logic and output | As SF-1 | 4 |   |   |   | 99 % | 0 | Includes network |
| SF-3 | Input, logic, output | As SF-2 | 3 | 2000000 | 3744 | 100 | 90 % | 0 |   |
| SF-4 | Input | ES-1 to ES-5, PC-1 | 3 | 100000 | 365 | 100 | 90 % | 0 |   |
| SF-4 | Logic and output | As SF-1 | 4 |   |   |   | 99 % | 0 |   |
| SF-5 | Output | BR-2 with KBR-2 | 3 | 10000000 | 500000 | 100 | 60 % | 0 | MTTFd 200 yr before cap. Brake and relay well tried. Fault detected by carriage drift at encoder EN-2 |

**Sheet: Cause and effect**

| Cause-and-effect matrix, safety controller SC-1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev C, 6 August 2026.  STO = safe torque off.  B = brake set.  R = ramp stop by standard drive command, then STO. |   |   |   |   |   |   |   |   |
| Cause | VFD-1 travel | BR-1 | VFD-2 hoist | BR-2 | Belt contactors KM-1, KM-2 | Air dump SOV-1 | CB-1 run permissive to MP-3 | Reset |
| LC-1 beam broken | STO | B | STO | B | Off | - | Removed | AUTO, 1.0 s after beams clear |
| GS-1 gate G1 open | STO | B | STO | B | Off | - | Removed | RS-1 key switch |
| GS-2 gate G2 open | STO | B | STO | B | Off | - | Removed | RS-1 key switch |
| GS-3 gate G3 open | STO | B | STO | B | Off | - | Removed | RS-1 key switch |
| PG-1 press gate open | STO | B | STO | B | Off | - | Removed | RS-1 key switch |
| Any emergency stop | R | B | R | B | Off | Dump | Removed | Device reset, then RS-1 |
| HLP-1 pin in | - | - | - | - | - | - | - | Lamp only |
| Safety network fault | STO | B | STO | B | Off | - | Removed | RS-1 key switch |

## HR-26117-T-014\_Release\_Request.docx

[Open the file](inputs/HR-26117-T-014_Release_Request.docx) · Word document, 38 KB

#### Halden-Reuter Laundry Automation, Inc.

Transmittal HR-26117-T-014  
7 August 2026  
  
To: Janice Sanchez, Capital Projects, Brackenridge Textile Services  
From: Floyd Ferguson, Project Engineer  
Re: CP-26-0418, TLS-3, 90 % submittal Rev C and request for release

Janice,  
  
The Rev C set is complete. We ask for release of all ten packages at your 21 August meeting. Release dates below protect the September rail work and the 16 November start-up.

| **Package** | **Content**                                                                        | **Drawing**  | **Work starts on release**     | **Lead time** |
|-------------|------------------------------------------------------------------------------------|--------------|--------------------------------|---------------|
| P01         | Floor rails, embeds, end stops and buffers                                         | M-103        | Embed fabrication              | 11 days       |
| P02         | Shuttle chassis, travel gearmotor and wheels                                       | M-102        | Plate cutting                  | 6 weeks       |
| P03         | Mast, hoist, hoist brake, carriage weldment, lock pin                              | M-303        | Plate cutting, gearmotor order | 7 weeks       |
| P04         | Perimeter fence and gates G1 to G3 with interlocks                                 | M-304        | Panel order                    | 4 weeks       |
| P05         | Rework station: bay sides, LC-1 and stands, bollards                               | M-305        | Fabrication                    | 3 weeks       |
| P06         | Main control panel MCP-3                                                           | E-401, E-402 | Panel build                    | 8 weeks       |
| P07         | Pneumatic panel and field piping                                                   | P-501        | Purchase                       | 3 weeks       |
| P08         | Carriage belt conveyor                                                             | M-102        | Purchase                       | 5 weeks       |
| P09         | Drives VFD-1 and VFD-2 with safety option cards (bought separately from the panel) | E-402        | Purchase order to drive maker  | 9 weeks       |
| P10         | Cable chain, festoon and cable tray                                                | M-101        | Purchase                       | 4 weeks       |

Software is not in this request and will be reviewed at factory acceptance. The drives are the critical item for November. A package returned after 28 August moves start-up day for day.  
  
The compliance matrix and change log are in the workbook HR-26117-CM. There are no open exceptions from our side.  
  
Regards,  
Floyd Ferguson

## HR-26117\_Drawing\_Set\_RevC.pdf

[Open the file](inputs/HR-26117_Drawing_Set_RevC.pdf) · PDF, 25 KB

```
--- page 1 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
COVER, INDEX AND GENERAL NOTES
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG G-001
REV C  6 AUG 2026   SHT 1/10
SCALE NONE   DIMS MM
TLS-3 TRAVELING LIFT SHUTTLE
90 % DESIGN SUBMITTAL, REV C, 6 AUGUST 2026
CUSTOMER PROJECT CP-26-0418
DRAWING INDEX
G-001
Cover, index and general notes
M-101
Plan (also issued as DXF)
M-102
Cross section at dryer, looking west
M-103
Rails, end stops and end clearances
M-303
Mast, hoist and lock pin
M-304
Perimeter fence and gates
M-305
Rework station
E-401
Power one-line, MCP-3
E-402
Safety block diagram
P-501
Pneumatic schematic
GENERAL NOTES
1. All dimensions in millimeters. Origin at the plane of the dryer load fronts; X runs west to east.
2. Building grid and column C-7 from customer drawing A-114. Dryer fronts surveyed by HRLA, May 2026.
3. Existing steel above the dryer load doors not surveyed and not shown.
4. Aisle L3-S by customer.
5. Shuttle line means the outermost moving surface of the shuttle on the south side.
6. Fence: 40 x 40 mesh, 3 mm wire, steel posts. Height 2,200, bottom gap 55.
7. Weld procedure and paint per HRLA standard S-12.
8. Electrical to NFPA 79 and UL 508A. All enclosures Type 12.
9. Changes since Rev B are in workbook HR-26117-CM, sheet "Change log since 60 %".
REVISIONS
A     27 MAR 2026     30 % concept
B     12 JUN 2026     60 % review
C     6 AUG 2026     90 % submittal, for release

--- page 2 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
PLAN
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-101
REV C  6 AUG 2026   SHT 2/10
SCALE 1:NTS, SEE DXF   DIMS MM
D1
D2
D3
D4
D5
D6
D7
PRESS MP-3
(EXISTING GUARD)
CB-1
COL C-7
TLS-3
G1
G3
G2
LC-1
CART
MCP-3
RS-1
16,600 PICK TO D7
24,400 GUARD LENGTH
11,600
1,600
AISLE L3-S  (BY CUSTOMER, NOT SURVEYED)
LOAD FRONT PLANE
NOTES
1. Red dashed line is the shuttle envelope in normal travel, D1 to D7. Width 1,800, 250 clear of load fronts.
2. South fence is 900 from shuttle line. East fence is 1,200 from envelope at D7.
3. Zone interior is one open space. Access by G1, G2, G3 and the rework bay.
4. Press guard gate PG-1 is on the north side of MP-3.
5. Gaps between dryers and at the press guard are closed by fixed infill panels, 2,200 high (green).
6. D1 center to pick position 2,800. Dryer centers are in HR-26117-FD.

--- page 3 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
CROSS SECTION AT DRYER, LOOKING WEST
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-102
REV C  6 AUG 2026   SHT 3/10
SCALE 1:22 APPROX   DIMS MM
DRYER (EXISTING)
LOAD DOOR
CHASSIS
CARRIAGE LOWERED
CARRIAGE RAISED
FENCE 2,200
900
250
1,800
4,050 RAISED
2,150 LOWERED
BOTTOM GAP 55
EXISTING STEEL BY OTHERS, NOT SURVEYED, NOT SHOWN
NOTES
1. Carriage travels raised on loaded trips and
   lowered on return trips.
2. Moving mass loaded 3,400 kg, of which carriage
   1,240 kg and cake 110 kg.
3. Discharge to dryer at 2,350 above floor with
   carriage raised.
4. Carriage belt conveyor sides are fully plated.
5. Mast top 4,420 above floor, moves with chassis.

--- page 4 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
RAILS, END STOPS AND END CLEARANCES
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-103
REV C  6 AUG 2026   SHT 4/10
SCALE 1:NTS   DIMS MM
WEST END, ELEVATION LOOKING NORTH
COL C-7
PER A-114
CHASSIS AT D1 LOAD POSITION
SHUTTLE
200
520 CLR
BUFFER, 75 STROKE, SHOWN FREE
END STOP, 4 x M20 EMBEDS
EAST END, ELEVATION LOOKING NORTH
CHASSIS AT D7 LOAD POSITION
EAST FENCE
200
1,000 CLR
NOTES
1. Shuttle chassis length 2,400 (shown shortened).
2. Both ends: 2 buffers, 2,600 J each, 75 stroke.
3. The shuttle stops against the free buffer face and
   compresses it in an overrun.
4. End limit switches trip 40 past D1 and D7 positions.
5. End stops bolt to embeds. Embed pockets are cut
   with the rail slots.
6. Rails ASCE 40 lb, X = 1,300 to 24,100, gauge 1,100.
7. Rail level tolerance 2 in 3,000.
8. West stop buffer face at X = 1,600 free.
9. East stop buffer face at X = 23,800 free.

--- page 5 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
MAST, HOIST AND LOCK PIN
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-303
REV C  6 AUG 2026   SHT 5/10
SCALE 1:NTS   DIMS MM
CARRIAGE, RAISED
CARRIAGE, LOWERED
M2 / BR-2
CROSS-SHAFT
HLP-1
20 mm pin,
west mast
CHAINS CH-1, CH-2
NOTES
1. Two RC-80 chains on a common cross-shaft. Gear reducer is not self-locking.
2. One motor brake BR-2 on M2, spring applied.
3. Lock pin HLP-1: 20 mm, C1045, hand inserted in west mast only, below carriage.
    Rated working load 10 kN. Usable at raised position only.
4. Pin storage clip on west mast with PIN IN switch to lamp on MCP-3.
5. No power interlock on pin. Operator to check lamp before powering up.
4,420 MAST TOP
LIFTED MASSES (kg)
Carriage weldment
820
Belt conveyor
260
Hood and cake rails
160
Carriage, empty
1,240
Wet cake, maximum
110
Carriage, loaded
1,350

--- page 6 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
PERIMETER FENCE AND GATES
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-304
REV C  6 AUG 2026   SHT 6/10
SCALE 1:NTS   DIMS MM
SOUTH FENCE, ELEVATION FROM AISLE
G1
G3
MCP-3
REWORK BAY
1,600
1,000
4,400
1,000
5,800
5,000
2,200
GATE SCHEDULE
GATE
FENCE
LEAF
SWING
SWITCH
LOCKING
INSIDE RELEASE
USE
G1
South, X = 2,000 to 3,000
1,000 x 2,145
Out
GS-1, TK-22N
None
Paddle
Wash-down, west end
G2
East, Y = -2,100 to -1,100
1,000 x 2,145
Out
GS-2, TK-22N
None
Paddle
Monthly service
G3
South, X = 18,000 to 19,000
1,000 x 2,145
Out
GS-3, TK-22N
None
Paddle
Dropped cake recovery
NOTES
1. Fence stands 900 south of shuttle line. Mesh opening 40 x 40.
2. Bottom gap 55 for wash-down.
3. Gate leaf hinged at west (G1, G3) and south (G2).
4. Interlock switches: 2 NC positive opening contacts, each gate to its own input pair.

--- page 7 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
REWORK STATION
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG M-305
REV C  6 AUG 2026   SHT 7/10
SCALE 1:NTS   DIMS MM
PLAN
SHUTTLE LINE
LC-1 SENSING PLANE
CART 700 x 1,100
1,600
150
1,600 BAY
900
AISLE L3-S
ELEVATION FROM AISLE
300
700
1,100
FIXED HEADER PANEL
BAY OPENING 1,600 x 2,000
NOTES
1. LC-1: GLX4-3-1100, 3 beams, Type 4. Beams 300 / 700 / 1,100 above floor.
2. Bollards 168 OD class, face 150 outside sensing plane, protect stands from tuggers.
    Keep the 150 whatever the bay depth.
3. Bay side panels are standard fence panel and can be made longer.
4. Bay floor is clear. No device inside bay.
5. ES-2 on east side panel. JB-6 above bay.
6. Cart rails 200 shorter than Rev B.
7. Bay is closed on top with mesh roof and fixed header above 2,000.

--- page 8 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
POWER ONE-LINE, MCP-3
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG E-401
REV C  6 AUG 2026   SHT 8/10
SCALE NONE   DIMS MM
BUS PLUG BP-3C
480 V, 3 PH (BY CUSTOMER)
DS-1
Main disconnect, lockable
CB-M
100 A, 65 kA IC
PDB-1
175 A block
F-1
Class J 30 A
VFD-1
11 kW, SX-10
M1 / BR-1
Travel 11 kW
F-2
Class J 20 A
VFD-2
7.5 kW, SX-10
M2 / BR-2
Hoist 7.5 kW
F-3
Class CC 15 A
KM-1, KM-2, OL-3
Belt starter
M3
Carriage belt 1.5 kW
F-4
Class CC 5 A
T-1
480 / 120 V, 1 kVA
CONTROLS
120 VAC, 24 VDC
DRYER PANELS DP-1 TO DP-7
120 VAC "door open" permissives
TB-9, ORANGE CONDUCTORS
to standard PLC inputs
MCP-3 ENCLOSURE
NOTES
1. Panel nameplate: 480 V, 3 ph, 60 Hz, 52 FLA, SCCR 65 kA.
2. DS-1 handle 1,500 above floor, outside guard.
3. Belt contactors KM-1 and KM-2 in series, dropped by SC-1.
4. TB-9 is fed from the dryer panels.

--- page 9 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
SAFETY BLOCK DIAGRAM
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG E-402
REV C  6 AUG 2026   SHT 9/10
SCALE NONE   DIMS MM
LC-1
3-beam, OSSD x 2
GS-1
Gate G1, 2 NC
GS-2
Gate G2, 2 NC
GS-3
Gate G3, 2 NC
PG-1
Press gate, 2 NC
ES-1..5, PC-1
2 NC each
SI-06
Remote
safety
inputs
SAFETY NET
SC-1
Safety
controller
VFD-1 / SX-10
STO ch A + ch B
M1 TRAVEL
BR-1 set by VFD-1
VFD-2 / SX-10
STO ch A + ch B
M2 HOIST
torque off
DO-3 (standard output)
KBR-2
Relay, 1 of 1
1 wire
BR-2 COIL
1 of 1
KM-1, KM-2
Belt contactors, series
EN-2
Hoist encoder, std. PLC
NOTES
1. LC-1, gates and press gate: STO to both drives. See cause-and-effect matrix.
2. SX-10 supports STO only.
3. Two lines between boxes = two channels. Heavy blue = safety network.
4. Carriage descent (SF-5): torque removed by STO, load held by BR-2.

--- page 10 of 10 ---
HALDEN-REUTER LAUNDRY AUTOMATION, INC.   ELK GROVE VILLAGE, IL
PNEUMATIC SCHEMATIC
Job HR-26117  TLS-3   Brackenridge Plant 14, San Antonio, TX
DWG P-501
REV C  6 AUG 2026   SHT 10/10
SCALE NONE   DIMS MM
PLANT AIR
90 psi, col. C-9
FILTER FL-1
auto drain
PRV-1 / PI-1
set 80 psi
SOV-1
soft start / dump
EXHAUST, SILENCER
CV-1
P.O. check
CY-1
Belt tension, 63 mm
CV-2
P.O. check
CY-2
Belt tension, 63 mm
Pilot lines from SV-5 (belt release), not shown
PNEUMATIC PANEL PP-1
DRYER ROW HEADER
80 psi, valve V-D3
DRYER LOAD DOOR CYLINDERS
D1 to D7 (existing)
BY CUSTOMER, SHOWN FOR REFERENCE
NOTES
1. SOV-1 is 24 VDC, spring return to dump. No manual isolating valve (VE-04).
2. CV-1 and CV-2 hold belt tension when air is off, so the belt does not slip under a cake.
3. PI-1 reads line pressure at PRV-1.
4. Tubing 10 mm nylon.
```

## IDS-14-L3\_Plant\_Interface\_Data\_Rev2.docx

[Open the file](inputs/IDS-14-L3_Plant_Interface_Data_Rev2.docx) · Word document, 39 KB

#### Plant 14 (San Antonio) Line 3: Plant Interface Data Sheet

Document IDS-14-L3, Rev 2, 29 July 2026. Project CP-26-0418, Traveling Lift Shuttle TLS-3.  
Prepared by Jorge Cox, Plant Engineering Manager. Aisle section by Guadalupe Wells, Facilities and Fire Protection.  
Field dimensions were taped 21 to 23 July 2026 and are in inches. Grid and drawing references are to plant drawing A-114.

##### 1 Operation

Line 3 is a 13-compartment tunnel washer with a membrane press (MP-3) and seven gas dryers, D1 to D7. Today cakes are moved from press to dryer by overhead sling and hand push. TLS-3 takes that over. Nothing upstream or downstream is being replaced.

| **Item**                                               | **Value**                                                                                                                                |
|--------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Scheduled hours                                        | 20 h/day, 6 days/week, 52 weeks (6,240 h/yr)                                                                                             |
| Product                                                | Hospital and hotel flatwork, pads, terry; one cake per press cycle                                                                       |
| Press cycle, all goods classes                         | 94 s                                                                                                                                     |
| Allowance for dryer door wait                          | 4 s                                                                                                                                      |
| Shuttle round trip needed, press to any dryer and back | 90 s or less. At 90 s the line keeps pace with the tunnel; above that the tunnel waits and the hospital route misses its 04:30 load-out. |
| Rework cakes                                           | About 15 cart exchanges per hour at the rework station. The stops for these are already allowed for in the 90 s figure.                  |
| Staffing on the aisle side                             | 1 rework operator, 1 tugger driver; 1 dryer attendant on each shift                                                                      |

##### 2 Aisle L3-S (south of the new equipment)

| **Item**                                                                                              | **Field dimension**             |
|-------------------------------------------------------------------------------------------------------|---------------------------------|
| Face of dryer load fronts to face of storage rack posts, measured square across at the rework station | 285-7/16 in                     |
| Minimum clear width to be kept, face of obstruction to face of obstruction                            | 126 in                          |
| Existing floor slab                                                                                   | 8 in reinforced, good condition |

The 126 in is the approved width for two-way tugger traffic with the marked pedestrian lane, and it is the width shown on the exit route plan accepted by the City fire inspector in March 2026. It is not available for negotiation on this project. The storage racks are anchored, carry in-rack sprinklers and stay where they are.

##### 3 Building column C-7

C-7 stands inside the new guard line at the west end, in line with the shuttle. It is a W12 section. In 2019 it was given a cast concrete encasement after a forklift strike. The encasement is 3 in thick on all four faces and runs from the floor to 84 in. Drawing A-114 was never updated and still shows bare steel. The encasement is part of the column fire rating.

##### 4 Dryers D1 to D7 and lint walk

Dryer load fronts are in one plane. Each dryer has its own panel (DP-1 to DP-7) and stays in service under its own controls.

- Load doors are vertical sliding, air operated, 80 psi, from the dryer row header (valve V-D3, on the north wall). They face the shuttle zone. They move on command from the dryer panel and will cycle on a dryer fault reset whether or not the shuttle is running.

- Each dryer panel sends a 120 VAC "door open" permissive to the shuttle controls. The source is the dryer panel control transformer.

- An existing lint walk runs along the front of D2 to D7 above the load doors, reached by a stair at the east end. Grating is 118 in above the floor. The guardrail on the shuttle side is 42 in high with a midrail and a 4 in toeboard. The rail line stands 4 in behind (north of) the plane of the load fronts.

- The dryer attendant walks the length of it every two hours to check and clear lint screens. This is done with the line running and cannot wait for a stop: lint buildup is our main fire exposure and the insurer audits the log.

##### 5 Press MP-3 and cake conveyor CB-1

CB-1 carries the cake from the press to the shuttle pick position. It is fed and controlled from the press panel MP-3 and is inside the existing press guard. The press guard gate PG-1 will be wired to stop both the press discharge and the shuttle, so there is no unprotected way through from the press side. CB-1 will start on a press cycle-complete signal with a cake waiting.

##### 6 Utilities

| **Service**                                                        | **Data**                                                                                               |
|--------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Electrical supply point                                            | Bus plug BP-3C, 480 V, 3-phase, 4-wire, solidly grounded                                               |
| Available fault current at BP-3C and at the planned panel location | 37.6 kA symmetrical (short-circuit study SC-26-02, April 2026, includes the new 2,500 kVA transformer) |
| Compressed air for TLS-3                                           | 90 psi drop at column C-9                                                                              |
| Ambient at dryer row                                               | Up to 104 °F in August                                                                                 |
| Floor drains and washdown                                          | Daily hose-down; keep guards 2 in or more off the floor                                                |

##### 7 Installation window

Line 3 is down from 22:00 Friday 4 September to 04:00 Tuesday 8 September 2026 (Labor Day weekend). Saw cutting, rail embeds and grouting must be done then. The next shutdown long enough is the Thanksgiving weekend. The embed fabricator needs a released drawing by Monday 24 August to make the September window.

## PES-114\_Rev4\_Machinery\_Safety\_Specification.docx

[Open the file](inputs/PES-114_Rev4_Machinery_Safety_Specification.docx) · Word document, 40 KB

#### PES-114 Machinery Safety for Purchased Equipment

Brackenridge Textile Services, Inc. Corporate Engineering Standard Rev 4, 3 February 2025  
Owner: Director, Engineering Safety

##### 1 Scope and precedence

**1.1** This specification applies to all production machinery purchased, built or substantially modified for a Brackenridge Textile Services plant after 1 March 2023, including used equipment and equipment relocated between plants.

**1.2** Order of precedence: (a) federal and state law; (b) this specification; (c) the standards named in Section 2; (d) the purchase order; (e) supplier drawings and literature.

**1.3** A requirement of this specification is waived only by a written deviation (form PES-114-D) signed by the Director, Engineering Safety. A note, clarification or exception on a supplier submittal is not a deviation, and review of a submittal does not relieve the supplier of any requirement.

##### 2 Governing standards

**2.1** 29 CFR 1910, including Subparts D, I, J, O and S.

**2.2** ISO 12100:2010, risk assessment and risk reduction.

**2.3** ISO 13849-1:2015, safety-related parts of control systems. ISO 14119:2013, interlocking devices associated with guards.

**2.4** ISO 13855:2010, positioning of safeguards. This edition governs for the life of the order, whatever later edition is in print.

**2.5** ISO 13857:2019, safety distances. Use the high-risk table for reaching over protective structures at all powered machinery.

**2.6** NFPA 70 (2023), NFPA 79 (2024) and UL 508A for industrial control panels.

##### 3 Submittals and release

**3.1** The supplier shall submit at 60 % and at 90 % design. The 90 % submittal shall contain drawings, the functional description, safety function calculations, a device schedule, the clause-by-clause compliance matrix and a log of changes since 60 %.

**3.2** No package shall be fabricated, purchased or installed before Brackenridge has released it in writing. Packages may be released one at a time.

**3.3** Dispositions: A, released as submitted. B, released with the stated changes made before work starts, no resubmittal. C, hold, revise and resubmit.

**3.4** The supplier shall state which existing building and process elements were surveyed and which were taken from record drawings.

##### 4 Layout and access

**4.1** Perimeter guards shall be at least 2,000 mm high. The gap under a guard shall not exceed 60 mm.

**4.2** At each end of powered travel, with the end buffers fully compressed, there shall be at least 500 mm between the moving equipment and any fixed object, to a height of 2,000 mm above the floor.

**4.3** End stops and buffers shall absorb the full kinetic energy of the loaded machine at rated travel speed without reliance on the drive or brake.

**4.4** At least 50 mm of travel shall be kept between the last working position and contact with the end stop, so that normal positioning does not strike the buffers.

**4.5** Equipment, posts, stands and bollards shall not reduce a marked plant aisle below the width given in the plant interface data sheet.

**4.6** Fixed access to elevated equipment shall meet 29 CFR 1910 Subpart D.

**4.7** Plant emergency exit routes shall remain unobstructed during installation and afterward.

##### 5 Safeguarding

**5.1** Every hazard from moving parts shall be removed by design or safeguarded. Warnings, training, floor marking and attendants do not count as safeguards under this specification.

**5.2** Distances to hazard zones shall satisfy ISO 13857 from every walking-working surface in use when the equipment is installed.

**5.3** Protective devices shall be positioned in accordance with ISO 13855. The calculation shall be submitted for each device and shall be based on the equipment as ordered, at its greatest speed and load.

**5.4** The stopping time used shall be the highest of at least ten measured values or the mean plus three standard deviations (sample), whichever is greater. Data from a sister machine may be used for design; the delivered machine shall be measured at site acceptance.

**5.5** Electro-sensitive protective equipment used for access detection shall be Type 4 to IEC 61496.

**5.6** Movable guards shall be interlocked to ISO 14119. Guard locking shall be used where a person can reach the hazard zone before hazardous motion has stopped.

**5.7** Clearing a protective device shall not by itself restart motion where a person could be inside the safeguarded space.

**5.8** Every gate into a space a person can enter fully shall be openable from inside without a key or tool.

##### 6 Safety-related control systems

**6.1** The required performance level is PL d for every function that protects a person entering the travel zone and for every function that prevents unexpected descent of a raised load. The supplier shall state category, MTTFd, DCavg and PFHd for each.

**6.2** Where the claimed category requires redundancy, the submitted diagrams shall show both channels from input to output.

**6.3** Safety software shall be password protected. The checksum shall be recorded at site acceptance.

**6.4** Emergency stop shall be stop category 0 or 1 to NFPA 79. Emergency stop devices shall be within 10 m of any point on the outside of the guard line and within reach of every operator station.

##### 7 Suspended and raised loads

**7.1** Suspension elements (chain, belt or rope) shall be redundant with a safety factor of at least 6 on each element.

**7.2** A mechanical restraint shall be provided for servicing beneath a raised load. Its rating shall be at least 1.5 times the greatest load it can be required to hold.

**7.3** The restraint shall be interlocked so that powered movement against it is not possible.

##### 8 Control of hazardous energy

**8.1** The design shall allow every energy source that can cause injury in the service space to be isolated, locked and verified under 29 CFR 1910.147. Stored energy shall be relieved or restrained.

**8.2** The supplier shall submit an energy source table and isolation diagram covering the equipment and its interfaces.

**8.3** Isolating devices shall be located outside the guard line, between 600 mm and 1,700 mm above the floor.

##### 9 Electrical

**9.1** Each industrial control panel shall carry a short-circuit current rating not less than the fault current available at its supply terminals, determined to UL 508A Supplement SB.

**9.2** Conductors that stay live with the panel disconnect open shall be yellow or orange, terminated separately and labeled.

**9.3** Clear working depth in front of each control panel shall be at least 1,067 mm.

##### 10 Environment and acceptance

**10.1** Noise shall not exceed 80 dBA at 1 m from the guard line in normal operation.

**10.2** Exposed surfaces above 60 °C within reach shall be guarded or insulated.

**10.3** Site acceptance shall include measurement of stopping performance, a functional test of every safety function and a lockout verification, all witnessed by Engineering Safety.

##### Revision history

| **Rev** | **Date**    | **Change**                                                         |
|---------|-------------|--------------------------------------------------------------------|
| 1       | 1 Mar 2023  | First issue                                                        |
| 2       | 14 Nov 2023 | Sections 7 and 8 added                                             |
| 3       | 20 May 2024 | Panel short-circuit rating added to 9.1                            |
| 4       | 3 Feb 2025  | Edition of ISO 13855 fixed in 2.4; release by package added in 3.2 |
