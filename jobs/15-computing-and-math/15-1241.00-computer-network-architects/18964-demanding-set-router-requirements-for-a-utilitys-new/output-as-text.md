# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## South\_Ring\_WAN\_memo.docx

[Open the file](output/South_Ring_WAN_memo.docx) · Word document, 161 KB

**Neponset Electric & Gas Company**

**MEMO**

**To:** Judith Cooper, Director, Telecommunications Engineering

**From:** WAN requirements lead, Telecommunications Engineering

**Cc:** Gabriel Lee (Procurement), Ethan Harris (Protection Engineering)

**Date:** Friday, July 17, 2026

**Re:** South Ring packet WAN: what we need and what you are approving

**We need 21 routers, not sixteen. Brittany should carry 21.** The five extra go to the five stations rated as bulk power system (BPS). Each of those needs two routers, so that one fault cannot take both relay groups off a 345 kV line.

With your signature below, Gabriel can release on Monday. The workbook, South_Ring_WAN_requirements.xlsx, has the parts list and all the working.

##### What we need

| **Sites**                                                              | **Routers**   | **Model**                       |
|------------------------------------------------------------------------|---------------|---------------------------------|
| SOC and BCC                                                            | 4 (two each)  | SR-308                          |
| Cobbs Corner, Monponsett, Sampson Pond, Manomet, Whitmans Pond (BPS)   | 10 (two each) | SR-304                          |
| Satucket                                                               | 1             | SR-308, for the number of cards |
| Ponkapoag, Thatcher Street, Tihonet, Iyannough, Silver Lake, Assinippi | 6 (one each)  | SR-304                          |
| **Total**                                                              | **21**        | **16 SR-304 and 5 SR-308**      |

There are also sixteen SR-304s. That is a coincidence with the figure Finance has now, so please make sure nobody reads it as the total.

The ring runs at 10G except for two long spans at 1G. The cameras drive that: all 120 will stream to the SOC all the time, and if a span next to the SOC is cut, the span on the other side has to carry about 1,050 Mbps.

All 18 relay channels meet Ethan's delay limits with the reserve our standard asks for. I tested 62 single failures: none takes both relay groups off any 345 kV line.

(picture)

*Proposed ring. A and B are the two routers at a BPS station. Orange spans (S8, S9) run at 1G.*

##### What you are approving

1\. **The release: 21 routers and the parts on the Release list sheet.** NPCC Directory \#4 requires the two relay groups on a BPS line to have separate channels. One router carrying both would be a single point of failure, so the two sit on separate DC sources and send their channels opposite ways. No spares are included, because our standard does not call for them.

2\. **An exception to TES-210: spans S8 and S9 at 1G in a 10G ring.** S9, Iyannough to Manomet, is 63.8 km. With our repair allowance it loses 24.8 dB, and the strongest 10G optic in the Calder agreement handles 22.0. That optic could reach across S8, but it is rated for a 45 °C room and the Iyannough hut has reached 57 °C. At 1G, the worst failure fills S9 to 58% and S8 to 54%. The standard allows 60%. The written showing you need is the 1G exception sheet.

3\. **Calder Release 9.2 instead of the long-term release, 9.1.** Six of the 18 relay channels miss their delay limit on 9.1. The drawback is that 9.2 has only been out since May, and the catalog gives no date for the end of support. Gabriel should ask Calder for that date. He must also name 9.2 on the order, or we will be shipped 9.1.

4\. **Our MW-2 radio as a relay path into Monponsett.** Both fiber spans there hang on the same towers for 4.2 km (ROW 9). One tower failure would cut both, so a second router alone does not solve it. The radio shares nothing with the fiber and has room for the relay channels. TES-210 allows this use, but you will probably be asked about it.

##### What others have to do, or live with

[TABLE]

##### What I assumed

- **Directory \#4.** The document was not in the folder. I applied the usual reading: the two groups share no router, path, structure or DC source. A looser reading could bring the count down, which is why Ethan should speak up before Monday.

- **Traffic.** I used the May survey with no growth added. S9 has about 17 Mbps left before it reaches 60%.

- **Metering.** Thatcher Street, Sampson Pond and Iyannough have working revenue metering circuits that Baystate is retiring, but no metering port on the agreed list. Each has a free port, so the release does not change. Someone needs to settle this with Metering before June 30, 2027.

- **Parts from others.** The four core switch ports at the SOC and BCC need 10G optics from whoever owns the switches. They are not in this release.

The remaining assumptions are listed in the workbook with who can settle each one.

**Approved:** items 1 to 4 above

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Judith Cooper, Director, Telecommunications Engineering

## South\_Ring\_WAN\_requirements.xlsx

[Open the file](output/South_Ring_WAN_requirements.xlsx) · Excel workbook, 416 KB

**Sheet: Summary**

| South Ring packet WAN: site requirements for release under NEG-FA-2291 |   |   |
|---|---|---|
| 17 July 2026. For G. Lee (release) and E. Harris (check). Supports the memo to J. Cooper. Release is subject to her signature. |   |   |
| Result | Value | Where |
| Routers | 21 | Routers. 12 substations, 5 of them with two; 2 at the SOC; 2 at the BCC |
| SR-304 / SR-308 | 16 / 5 | Release list. SR-308 at SOC (2), BCC (2) and Satucket |
| Ring rate | 10G | Spans. S8 and S9 run at 1G and need the Director's exception |
| Software and licenses | 9.2, L-TE, L-SYNC | On all 21 routers. 9.2 must be named on the order |
| Highest load on a 10G span | 0.1053 | Spans, Span load |
| Highest load on a 1G span | 0.5828 | S9 with S1 cut. Limit 60% |
| Port and slot tests failed | 0 | Port count |
| Power tests failed | 0 | Power |
| Optical tests failed | 0 | Optical budget |
| Span load tests failed | 0 | Span load |
| Channel delay tests failed | 0 | Protection channels, 18 channels |
| Channel asymmetry tests failed | 0 | Protection channels, the 14 87L channels |
| Most 345 kV lines losing both groups in any failure | 0 | Failure check, 62 single failures |
| Sheets |   |   |
| Sheet | For | What it holds |
| Routers | Lee | Every router: chassis, cards, power, DC source, software |
| Release list | Lee | Quantities by part and by router |
| Optical ports | Lee | Every optic and attenuator, and where it goes |
| Port list | Lee, Harris | Every user port and the circuit it replaces |
| Port count | Check | Ports, spares, cards, slots |
| Power | Check | 48 V reserve and 125 V allowance |
| Spans | Lee, Harris | Rate, optic, loss and worst load per span |
| Optical budget | Check | Loss working and the optics turned down |
| Protection channels | Harris | Routes, settings, delay and asymmetry |
| Channel routes | Harris | Routers and spans crossed by each channel |
| Failure check | Harris | Each channel in each single failure |
| Traffic by site | Check | Demand by class |
| Span load | Check | Load on each span in each failure |
| 1G exception | Cooper | Showing for S8 and S9 |
| Microwave | Harris, Gilbert | MW-2 load and requirements |
| Forwarding | Config team | Class by class: method, queue, reason |
| Timing | Config team | Clock source for each router |
| Circuit disposition | All | What replaces each present circuit |
| Assumptions | All | What was assumed and who can settle it |
| Paths, Failure cases, Inputs | Check | Working data |
| Blue figures are inputs; black are formulas or text. Change an input and the tests recalculate. Paths are fixed: if a metric or route changes, the Paths and Channel routes sheets must be redone. |   |   |
| Router names: site code, then A or B at BPS stations (A carries Group A of the 345 kV lines, B carries Group B), 1 or 2 at the control centers. |   |   |

**Sheet: Routers**

| Routers: 21 nodes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per router. Every router takes Release 9.2 (name it on the order; 9.1 ships by default), L-TE and L-SYNC. Both power modules in a router run from the same source on separately fused circuits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Router | Site | Station | BPS? | Chassis | Slot 1 | Slot 2 | Slot 3 | Slot 4 | Slot 5 | Slots 6-8 | Power module | Modules | DC source | Optics (details: Optical ports) | Software |
| SOC-1 | SOC Westwood | SOC | n/a | SR-308 | SER-8 | EM-6 |   |   |   |   | PS-48 | 2 | 48 V plant A | 10G-ER (S1), 10G-SR (link), 10G-SR (core) | Release 9.2 |
| SOC-2 | SOC Westwood | SOC | n/a | SR-308 | SER-8 | EM-6 |   |   |   |   | PS-48 | 2 | 48 V plant B | 10G-ZR (S14), 10G-SR (link), 10G-SR (core) | Release 9.2 |
| PKP | Ponkapoag | 312 | No | SR-304 | C94-4 | EM-6 | GE-8 |   |   |   | PS-48 | 2 | 48 V plant | 1G-SX (MW-2), 10G-ER (S1), 10G-ER (S2) | Release 9.2 |
| COB-A | Cobbs Corner | 318 | BPS | SR-304 | C94-4 | GE-8 |   |   |   |   | PS-48 | 2 | 48 V plant | 10G-ER (S2), 10G-SR (link) | Release 9.2 |
| COB-B | Cobbs Corner | 318 | BPS | SR-304 | C94-4 | SER-8 | GE-8 |   |   |   | PS-125 | 2 | Battery 2 | 10G-SR (link), 10G-ER (S3) | Release 9.2 |
| BRK | Thatcher Street | 326 | No | SR-304 | C94-4 | SER-8 | GE-8 | GE-8 |   |   | PS-48 | 2 | 48 V plant | 10G-ER (S3), 10G-ER (S4) | Release 9.2 |
| EBW | Satucket | 331 | No | SR-308 | C94-4 | SER-8 | EM-6 | GE-8 | GE-8 |   | PS-125 | 2 | Battery 1 | 10G-ER (S4), 10G-ER (S5) | Release 9.2 |
| HFX-A | Monponsett | 340 | BPS | SR-304 | C94-4 | EM-6 | GE-8 |   |   |   | PS-48 | 2 | 48 V plant | 1G-SX (link), 1G-SX (MW-2) | Release 9.2 |
| HFX-B | Monponsett | 340 | BPS | SR-304 | C94-4 | G703-4 | GE-8 |   |   |   | PS-125 | 2 | Battery 2 | 1G-SX (link), 10G-ER (S5), 10G-ER (S6) | Release 9.2 |
| CVR-A | Sampson Pond | 347 | BPS | SR-304 | C94-4 | EM-6 | GE-8 |   |   |   | PS-125 | 2 | Battery 1 | 10G-SR (link), 10G-ER (S7) | Release 9.2 |
| CVR-B | Sampson Pond | 347 | BPS | SR-304 | G703-4 | GE-8 |   |   |   |   | PS-125 | 2 | Battery 2 | 10G-ER (S6), 10G-SR (link) | Release 9.2 |
| WRH | Tihonet | 352 | No | SR-304 | SER-8 | GE-8 |   |   |   |   | PS-125 | 2 | Battery 1 | 10G-ER (S7), 1G-ZX (S8) | Release 9.2 |
| OAK | Iyannough | 358 | No | SR-304 | C94-4 | SER-8 | EM-6 | GE-8 |   |   | PS-48 | 2 | 48 V plant | 1G-ZX (S8), 1G-EZX (S9) | Release 9.2 |
| PLY-A | Manomet | 360 | BPS | SR-304 | C94-4 | GE-8 |   |   |   |   | PS-48 | 2 | 48 V plant | 1G-EZX (S9), 10G-SR (link) | Release 9.2 |
| PLY-B | Manomet | 360 | BPS | SR-304 | C94-4 | G703-4 | GE-8 |   |   |   | PS-125 | 2 | Battery 2 | 10G-SR (link), 10G-ER (S10) | Release 9.2 |
| KNG | Silver Lake | 366 | No | SR-304 | C94-4 | G703-4 | GE-8 | GE-8 |   |   | PS-125 | 2 | Battery 1 | 10G-ER (S10), 10G-LR (S11) | Release 9.2 |
| BCC-1 | BCC Pembroke | BCC | n/a | SR-308 | SER-8 | EM-6 |   |   |   |   | PS-48 | 2 | 48 V plant A | 10G-LR (S11), 10G-SR (link), 10G-SR (core) | Release 9.2 |
| BCC-2 | BCC Pembroke | BCC | n/a | SR-308 | SER-8 | EM-6 |   |   |   |   | PS-48 | 2 | 48 V plant B | 10G-SR (link), 10G-ER (S12), 10G-SR (core) | Release 9.2 |
| NWL | Assinippi | 371 | No | SR-304 | G703-4 | GE-8 |   |   |   |   | PS-48 | 2 | 48 V plant | 10G-ER (S12), 10G-ER (S13) | Release 9.2 |
| WEY-A | Whitmans Pond | 379 | BPS | SR-304 | C94-4 | EM-6 | GE-8 |   |   |   | PS-125 | 2 | Battery 1 | 10G-SR (link), 10G-ZR (S14) | Release 9.2 |
| WEY-B | Whitmans Pond | 379 | BPS | SR-304 | C94-4 | SER-8 | GE-8 |   |   |   | PS-125 | 2 | Battery 2 | 10G-ER (S13), 10G-SR (link) | Release 9.2 |
| Total | 21 | routers |   | 16 x SR-304, 5 x SR-308 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Release list**

| Release list by router |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities count the Routers and Optical ports sheets. If either changes, this changes. Nothing here is outside Schedule 2, issue 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not on this list: L-MCAST, T1-8, SR-302 and SR-312 (nothing needs them); far-end optics for the MW-2 radio terminals and the four core switch ports (their owners supply them); spares. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Part | Description | Total | SOC-1 | SOC-2 | PKP | COB-A | COB-B | BRK | EBW | HFX-A | HFX-B | CVR-A | CVR-B | WRH |
| Chassis | SR-304 | Router, 4 slots, 2 SFP+ | 16 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| Chassis | SR-308 | Router, 8 slots, 4 SFP+, redundant control | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Power | PS-48 | Power module, 24/48 VDC | 22 | 2 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| Power | PS-125 | Power module, 125/250 VDC | 20 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 2 | 2 | 2 | 2 |
| Card | C94-4 | 4 x C37.94 | 14 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| Card | G703-4 | 4 x G.703 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| Card | SER-8 | 8 x RS-232 | 10 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| Card | EM-6 | 6 x 4-wire E&amp;M | 10 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| Card | GE-8 | 6 x RJ45 and 2 x SFP | 20 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 |
| Optic | 10G-SR | 850 nm multimode | 16 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| Optic | 10G-LR | 1310 nm | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Optic | 10G-ER | 1550 nm | 20 | 1 | 0 | 2 | 1 | 1 | 2 | 2 | 0 | 2 | 1 | 1 | 1 |
| Optic | 10G-ZR | 1550 nm, commercial temperature | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Optic | 1G-SX | 850 nm multimode | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 |
| Optic | 1G-ZX | 1550 nm | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Optic | 1G-EZX | 1550 nm | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Attenuator | ATT-3 | 3 dB LC. Fit at the receiver | 10 | 0 | 1 | 1 | 1 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| Attenuator | ATT-5 | 5 dB LC. Fit at the receiver | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Attenuator | ATT-3 (held) | 3 dB LC for S5, S6, S12. Fit only if the light reading calls for it | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 1 | 0 |
| Software | Release 9.2 | No charge only if named on the order | 21 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| License | L-TE | Per node | 21 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| License | L-SYNC | Per node | 21 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Check: power modules = 2 per router |   |   | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: optics = optical ports listed |   |   | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: total ATT-3 to ship (fitted + held) |   |   | 16 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Optical ports**

| Optical ports: every fiber port on every router |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All ports here are optical because SyncE does not pass over copper ports. Attenuators sit at the receiver of the router named in the row. |   |   |   |   |   |   |   |   |
| Router | Site | Port | Connects to | Use | Optic | Attenuator | Held attenuator | Note |
| SOC-1 | SOC Westwood | SFP+ 1 | PKP | Ring span S1 | 10G-ER | ATT-5 |   |   |
| SOC-1 | SOC Westwood | SFP+ 2 | SOC-2 | In-building link | 10G-SR |   |   |   |
| SOC-1 | SOC Westwood | SFP+ 3 | CORE-SOC-1 | Core hand-off | 10G-SR |   |   | Core switch optic is supplied by the switch owner |
| SOC-2 | SOC Westwood | SFP+ 1 | WEY-A | Ring span S14 | 10G-ZR | ATT-3 |   | Commercial grade. Room 24 °C, limit 45 °C |
| SOC-2 | SOC Westwood | SFP+ 2 | SOC-1 | In-building link | 10G-SR |   |   |   |
| SOC-2 | SOC Westwood | SFP+ 3 | CORE-SOC-2 | Core hand-off | 10G-SR |   |   | Core switch optic is supplied by the switch owner |
| PKP | Ponkapoag | GE-8 SFP 1 | MW-2 indoor unit, Blue Hill | Radio | 1G-SX |   |   | Radio terminal optic at the far end is supplied by Field Telecom |
| PKP | Ponkapoag | SFP+ 1 | SOC-1 | Ring span S1 | 10G-ER | ATT-5 |   |   |
| PKP | Ponkapoag | SFP+ 2 | COB-A | Ring span S2 | 10G-ER | ATT-3 |   |   |
| COB-A | Cobbs Corner | SFP+ 1 | PKP | Ring span S2 | 10G-ER | ATT-3 |   |   |
| COB-A | Cobbs Corner | SFP+ 2 | COB-B | In-building link | 10G-SR |   |   |   |
| COB-B | Cobbs Corner | SFP+ 1 | COB-A | In-building link | 10G-SR |   |   |   |
| COB-B | Cobbs Corner | SFP+ 2 | BRK | Ring span S3 | 10G-ER | ATT-3 |   |   |
| BRK | Thatcher Street | SFP+ 1 | COB-B | Ring span S3 | 10G-ER | ATT-3 |   |   |
| BRK | Thatcher Street | SFP+ 2 | EBW | Ring span S4 | 10G-ER | ATT-3 |   |   |
| EBW | Satucket | SFP+ 1 | BRK | Ring span S4 | 10G-ER | ATT-3 |   |   |
| EBW | Satucket | SFP+ 2 | HFX-B | Ring span S5 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| HFX-A | Monponsett | SFP+ 1 | HFX-B | In-building link | 1G-SX |   |   | SFP+ port run at 1G (catalog note 1) |
| HFX-A | Monponsett | SFP+ 2 | MW-2 indoor unit, Monponsett | Radio | 1G-SX |   |   | Radio terminal optic at the far end is supplied by Field Telecom |
| HFX-B | Monponsett | GE-8 SFP 1 | HFX-A | In-building link | 1G-SX |   |   | 1G; both SFP+ ports carry the ring |
| HFX-B | Monponsett | SFP+ 1 | EBW | Ring span S5 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| HFX-B | Monponsett | SFP+ 2 | CVR-B | Ring span S6 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| CVR-A | Sampson Pond | SFP+ 1 | CVR-B | In-building link | 10G-SR |   |   |   |
| CVR-A | Sampson Pond | SFP+ 2 | WRH | Ring span S7 | 10G-ER |   |   |   |
| CVR-B | Sampson Pond | SFP+ 1 | HFX-B | Ring span S6 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| CVR-B | Sampson Pond | SFP+ 2 | CVR-A | In-building link | 10G-SR |   |   |   |
| WRH | Tihonet | SFP+ 1 | CVR-A | Ring span S7 | 10G-ER |   |   |   |
| WRH | Tihonet | SFP+ 2 | OAK | Ring span S8 | 1G-ZX |   |   |   |
| OAK | Iyannough | SFP+ 1 | WRH | Ring span S8 | 1G-ZX |   |   |   |
| OAK | Iyannough | SFP+ 2 | PLY-A | Ring span S9 | 1G-EZX |   |   |   |
| PLY-A | Manomet | SFP+ 1 | OAK | Ring span S9 | 1G-EZX |   |   |   |
| PLY-A | Manomet | SFP+ 2 | PLY-B | In-building link | 10G-SR |   |   |   |
| PLY-B | Manomet | SFP+ 1 | PLY-A | In-building link | 10G-SR |   |   |   |
| PLY-B | Manomet | SFP+ 2 | KNG | Ring span S10 | 10G-ER |   |   |   |
| KNG | Silver Lake | SFP+ 1 | PLY-B | Ring span S10 | 10G-ER |   |   |   |
| KNG | Silver Lake | SFP+ 2 | BCC-1 | Ring span S11 | 10G-LR |   |   |   |
| BCC-1 | BCC Pembroke | SFP+ 1 | KNG | Ring span S11 | 10G-LR |   |   |   |
| BCC-1 | BCC Pembroke | SFP+ 2 | BCC-2 | In-building link | 10G-SR |   |   |   |
| BCC-1 | BCC Pembroke | SFP+ 3 | CORE-BCC-1 | Core hand-off | 10G-SR |   |   | Core switch optic is supplied by the switch owner |
| BCC-2 | BCC Pembroke | SFP+ 1 | BCC-1 | In-building link | 10G-SR |   |   |   |
| BCC-2 | BCC Pembroke | SFP+ 2 | NWL | Ring span S12 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| BCC-2 | BCC Pembroke | SFP+ 3 | CORE-BCC-2 | Core hand-off | 10G-SR |   |   | Core switch optic is supplied by the switch owner |
| NWL | Assinippi | SFP+ 1 | BCC-2 | Ring span S12 | 10G-ER |   | ATT-3 | Fit only if the measured loss, ODF to ODF with jumpers, is under 5.0 dB |
| NWL | Assinippi | SFP+ 2 | WEY-B | Ring span S13 | 10G-ER | ATT-3 |   |   |
| WEY-A | Whitmans Pond | SFP+ 1 | WEY-B | In-building link | 10G-SR |   |   |   |
| WEY-A | Whitmans Pond | SFP+ 2 | SOC-2 | Ring span S14 | 10G-ZR | ATT-3 |   | Commercial grade. Room 29 °C, limit 45 °C |
| WEY-B | Whitmans Pond | SFP+ 1 | NWL | Ring span S13 | 10G-ER | ATT-3 |   |   |
| WEY-B | Whitmans Pond | SFP+ 2 | WEY-A | In-building link | 10G-SR |   |   |   |

**Sheet: Port list**

| Port list: every user port at cutover |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 148 ports. Ethernet from the agreed hand-off list; TDM from the circuit inventory, in-service circuits only, with TES-210 section 8 applied. At two-router stations, SCADA, phasor, relay access and metering go on A; cameras, LAN, access control and AMI go on B. |   |   |   |   |   |   |
| Router | Site | Port type | Service | Present circuit | Far end | Interface |
| SOC-1 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1472 | PKP | 4W E&amp;M Type I |
| SOC-1 | SOC Westwood | SER-8 | SCADA RTU (channel 1) | BT-XHGS.1236 | BRK | RS-232 |
| SOC-1 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1494 | HFX-A | 4W E&amp;M Type I |
| SOC-1 | SOC Westwood | SER-8 | SCADA RTU (channel 1) | BT-XHGS.1322 | WRH | RS-232 |
| SOC-1 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1532 | OAK | 4W E&amp;M Type I |
| SOC-2 | SOC Westwood | SER-8 | SCADA RTU (channel 1) | BT-XHGS.1260 | EBW | RS-232 |
| SOC-2 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1479 | EBW | 4W E&amp;M Type I |
| SOC-2 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1520 | CVR-A | 4W E&amp;M Type I |
| SOC-2 | SOC Westwood | EM-6 | Radio dispatch audio and keying | NEG-S.1551 | WEY-A | 4W E&amp;M Type I |
| PKP | Ponkapoag | RJ45 | SCADA LAN |   | Service owner | 1000BASE-T |
| PKP | Ponkapoag | RJ45 | CCTV switch |   | Service owner | 1000BASE-T |
| PKP | Ponkapoag | RJ45 | Corporate LAN / Wi-Fi |   | Service owner | 1000BASE-T |
| PKP | Ponkapoag | RJ45 | Access control |   | Service owner | 1000BASE-T |
| PKP | Ponkapoag | RJ45 | AMI / DA collector |   | Service owner | 1000BASE-T |
| PKP | Ponkapoag | C94-4 | Line 1204 Group A | NEG-S.1103 | COB-A | C37.94 |
| PKP | Ponkapoag | EM-6 | Radio dispatch audio and keying | NEG-S.1472 | SOC-1 | 4W E&amp;M Type I |
| PKP | Ponkapoag | EM-6 | Radio dispatch audio and keying | NEG-S.1475 | BCC-1 | 4W E&amp;M Type I |
| COB-A | Cobbs Corner | RJ45 | SCADA LAN |   | Service owner | 1000BASE-T |
| COB-A | Cobbs Corner | RJ45 | Relay engineering access LAN |   | Service owner | 1000BASE-T |
| COB-A | Cobbs Corner | RJ45 | PMU / phasor gateway |   | Service owner | 1000BASE-T |
| COB-A | Cobbs Corner | RJ45 | Revenue metering gateway |   | Service owner | 1000BASE-T |
| COB-A | Cobbs Corner | C94-4 | Line 3107 Group A | NEG-S.1014 | HFX-A | C37.94 |
| COB-A | Cobbs Corner | C94-4 | Line 3131 Group A | NEG-S.1088 | WEY-A | C37.94 |
| COB-A | Cobbs Corner | C94-4 | Line 1204 Group A | NEG-S.1103 | PKP | C37.94 |
| COB-B | Cobbs Corner | RJ45 | CCTV switch |   | Service owner | 1000BASE-T |
| COB-B | Cobbs Corner | RJ45 | Corporate LAN / Wi-Fi |   | Service owner | 1000BASE-T |
| COB-B | Cobbs Corner | RJ45 | Access control |   | Service owner | 1000BASE-T |
| COB-B | Cobbs Corner | RJ45 | AMI / DA collector |   | Service owner | 1000BASE-T |
| COB-B | Cobbs Corner | C94-4 | Line 3107 Group B | BT-XHGS.1025 | HFX-B | C37.94 |
| COB-B | Cobbs Corner | SER-8 | Line 3131 Group B | BT-XHGS.1099 | WEY-B | RS-232 |
| COB-B | Cobbs Corner | C94-4 | Line 1207 Group A | NEG-S.1106 | BRK | C37.94 |
| BRK | Thatcher Street | RJ45 | SCADA LAN |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | RJ45 | CCTV switch |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | RJ45 | Corporate LAN / Wi-Fi |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | RJ45 | Access control |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | RJ45 | AMI / DA collector |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | RJ45 | Relay engineering access LAN |   | Service owner | 1000BASE-T |
| BRK | Thatcher Street | C94-4 | Line 1207 Group A | NEG-S.1106 | COB-B | C37.94 |
| BRK | Thatcher Street | C94-4 | Line 1211 Group A | NEG-S.1123 | EBW | C37.94 |
| BRK | Thatcher Street | SER-8 | SCADA RTU (channel 1) | BT-XHGS.1236 | SOC-1 | RS-232 |
| BRK | Thatcher Street | SER-8 | SCADA RTU (channel 2) | BT-XHGS.1244 | BCC-1 | RS-232 |
| EBW | Satucket | RJ45 | SCADA LAN |   | Service owner | 1000BASE-T |
| EBW | Satucket | RJ45 | CCTV switch |   | Service owner | 1000BASE-T |
| EBW | Satucket | RJ45 | Corporate LAN / Wi-Fi |   | Service owner | 1000BASE-T |
| EBW | Satucket | RJ45 | Access control |   | Service owner | 1000BASE-T |
| EBW | Satucket | RJ45 | AMI / DA collector |   | Service owner | 1000BASE-T |
| EBW | Satucket | RJ45 | Relay engineering access LAN |   | Service owner | 1000BASE-T |
| EBW | Satucket | C94-4 | Line 1211 Group A | NEG-S.1123 | BRK | C37.94 |
| EBW | Satucket | C94-4 | Line 1216 Group A | NEG-S.1131 | HFX-B | C37.94 |
| EBW | Satucket | EM-6 | Radio dispatch audio and keying | NEG-S.1482 | BCC-2 | 4W E&amp;M Type I |
| EBW | Satucket | SER-8 | SCADA RTU (channel 1) | BT-XHGS.1260 | SOC-2 | RS-232 |
| EBW | Satucket | SER-8 | SCADA RTU (channel 2) | BT-XHGS.1269 | BCC-2 | RS-232 |
| EBW | Satucket | EM-6 | Radio dispatch audio and keying | NEG-S.1479 | SOC-2 | 4W E&amp;M Type I |
| HFX-A | Monponsett | RJ45 | SCADA LAN |   | Service owner | 1000BASE-T |
| HFX-A | Monponsett | RJ45 | Relay engineering access LAN |   | Service owner | 1000BASE-T |
| HFX-A | Monponsett | RJ45 | PMU / phasor gateway |   | Service owner | 1000BASE-T |
| HFX-A | Monponsett | RJ45 | Revenue metering gateway |   | Service owner | 1000BASE-T |

… (91 more rows in the original file)

**Sheet: Port count**

| Port count and cards |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In use is counted from the Port list. With spares = in use x 1.2, rounded up (TES-210 4.3). Cards = with spares / ports per card, rounded up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GE-8 carries 6 RJ45 ports. Its 2 SFP positions are counted apart (4.3), so 1G-T copper modules are not used to make up the RJ45 count. Ring, in-building and core ports take no spares. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Router | C94-4 |   |   |   | G703-4 |   |   |   | SER-8 |   |   |   | EM-6 |   |   |
|   | In use | With spares | Cards needed | Cards fitted | In use | With spares | Cards needed | Cards fitted | In use | With spares | Cards needed | Cards fitted | In use | With spares | Cards needed |
| SOC-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 1 | 3 | 4 | 1 |
| SOC-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 3 | 4 | 1 |
| PKP | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 |
| COB-A | 3 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| COB-B | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| BRK | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 1 | 0 | 0 | 0 |
| EBW | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 1 | 2 | 3 | 1 |
| HFX-A | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 |
| HFX-B | 2 | 3 | 1 | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CVR-A | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 |
| CVR-B | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WRH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 1 | 0 | 0 | 0 |
| OAK | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 2 | 3 | 1 |
| PLY-A | 3 | 4 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PLY-B | 2 | 3 | 1 | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KNG | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCC-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 1 | 3 | 4 | 1 |
| BCC-2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 3 | 4 | 1 |
| NWL | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WEY-A | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 |
| WEY-B | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| Total | 26 | 40 | 14 | 14 | 6 | 11 | 5 | 5 | 16 | 26 | 10 | 10 | 24 | 34 | 10 |

… (more columns in the original file)

**Sheet: Power**

| Power: load of each router against its DC source |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Required Ah = (existing A + router W / 48) x 8 x 1.25 x 1.10 (TES-210 7.2). 125 V batteries are held to the Substation Engineering allowance, per battery. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 48 V test is shown for every router at a site that has a 48 V plant, including those not put on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Router | Chassis, W | Cards, W | Optics, W | Total, W | DC source | 48 V existing, A | Router, A at 48 V | Ah needed | Ah there | 48 V test | Allowance, W | 125 V test | On | Result | Note |
| SOC-1 | 130 | 22 | 6 | 158 | 48 V plant A | 31 | 3.2917 | 377.208 | 600 | PASS | n/a | n/a | 48 V | PASS |   |
| SOC-2 | 130 | 22 | 6 | 158 | 48 V plant B | 28 | 3.2917 | 344.208 | 600 | PASS | n/a | n/a | 48 V | PASS |   |
| PKP | 48 | 48 | 6 | 102 | 48 V plant | 7.1 | 2.125 | 101.475 | 150 | PASS | n/a | n/a | 48 V | PASS | Same plant feeds the MW-2 terminal. No 125 V allowance here. |
| COB-A | 48 | 34 | 4 | 86 | 48 V plant | 8.2 | 1.7917 | 109.908 | 200 | PASS | n/a | n/a | 48 V | PASS |   |
| COB-B | 48 | 42 | 4 | 94 | Battery 2 | 8.2 | 1.9583 | 111.742 | 200 | PASS | 200 | PASS | 125 V | PASS | Passes on 48 V alone, but may not share a source with COB-A (Directory #4). |
| BRK | 48 | 64 | 4 | 116 | 48 V plant | 5.8 | 2.4167 | 90.3833 | 150 | PASS | n/a | n/a | 48 V | PASS |   |
| EBW | 130 | 78 | 4 | 212 | Battery 1 | 5.6 | 4.4167 | 110.183 | 100 | FAIL | 300 | PASS | 125 V | PASS | 48 V fails, so Battery 1 (300 W). |
| HFX-A | 48 | 48 | 4 | 100 | 48 V plant | 9.4 | 2.0833 | 126.317 | 150 | PASS | n/a | n/a | 48 V | PASS | Existing 9.4 A already includes the radio terminal and radio base. |
| HFX-B | 48 | 43 | 6 | 97 | Battery 2 | 9.4 | 2.0208 | 125.629 | 150 | PASS | 200 | PASS | 125 V | PASS | May not share a source with HFX-A or the radio. |
| CVR-A | 48 | 48 | 4 | 100 | Battery 1 | n/a | n/a | n/a | n/a | n/a | 200 | PASS | 125 V | PASS |   |
| CVR-B | 48 | 31 | 4 | 83 | Battery 2 | n/a | n/a | n/a | n/a | n/a | 200 | PASS | 125 V | PASS |   |
| WRH | 48 | 30 | 4 | 82 | Battery 1 | n/a | n/a | n/a | n/a | n/a | 250 | PASS | 125 V | PASS |   |
| OAK | 48 | 56 | 4 | 108 | 48 V plant | 6.3 | 2.25 | 94.05 | 150 | PASS | n/a | n/a | 48 V | PASS | No air conditioning; 57 °C logged. |
| PLY-A | 48 | 34 | 4 | 86 | 48 V plant | 7.7 | 1.7917 | 104.408 | 200 | PASS | n/a | n/a | 48 V | PASS |   |
| PLY-B | 48 | 43 | 4 | 95 | Battery 2 | 7.7 | 1.9792 | 106.471 | 200 | PASS | 200 | PASS | 125 V | PASS | May not share a source with PLY-A. |
| KNG | 48 | 65 | 4 | 117 | Battery 1 | n/a | n/a | n/a | n/a | n/a | 250 | PASS | 125 V | PASS |   |
| BCC-1 | 130 | 22 | 6 | 158 | 48 V plant A | 19 | 3.2917 | 245.208 | 400 | PASS | n/a | n/a | 48 V | PASS |   |
| BCC-2 | 130 | 22 | 6 | 158 | 48 V plant B | 17 | 3.2917 | 223.208 | 400 | PASS | n/a | n/a | 48 V | PASS |   |
| NWL | 48 | 31 | 4 | 83 | 48 V plant | 4.9 | 1.7292 | 72.9208 | 150 | PASS | n/a | n/a | 48 V | PASS |   |
| WEY-A | 48 | 48 | 4 | 100 | Battery 1 | n/a | n/a | n/a | n/a | n/a | 200 | PASS | 125 V | PASS | DC-DC converters on Battery 1 have no string behind them, so there is nothing to test. Fed direct from Battery 1. |
| WEY-B | 48 | 42 | 4 | 94 | Battery 2 | n/a | n/a | n/a | n/a | n/a | 200 | PASS | 125 V | PASS |   |
| DC sources kept apart at the BPS stations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Router A |   | Router B |   | Separate? |   |   |   |   |   |   |   |   |   |   |
| COB | 48 V plant |   | Battery 2 |   | PASS |   |   |   |   |   |   |   |   |   |   |
| HFX | 48 V plant |   | Battery 2 |   | PASS |   |   |   |   |   |   |   |   |   |   |
| CVR | Battery 1 |   | Battery 2 |   | PASS |   |   |   |   |   |   |   |   |   |   |
| PLY | 48 V plant |   | Battery 2 |   | PASS |   |   |   |   |   |   |   |   |   |   |
| WEY | Battery 1 |   | Battery 2 |   | PASS |   |   |   |   |   |   |   |   |   |   |

**Sheet: Spans**

| Spans: rate, optic, loss and worst load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per span. "Out" is From to To. Working: Optical budget, Span load, Paths. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | From (router) | To (router) | km | Line rate, G | Optic, both ends | Attenuator, both ends | Design loss, dB | Optic budget, dB | Margin, dB | Optical tests | Worst load out, Mbps | In this failure | Worst load back, Mbps | In this failure | Highest share of rate |
| S1 | SOC Westwood (SOC-1) | Ponkapoag (PKP) | 6.9 | 10 | 10G-ER | ATT-5 | 10.9 | 11.1 | 0.2 | PASS | 439.375 | Span S14 | 1053.05 | Span S14 | 0.1053 |
| S2 | Ponkapoag (PKP) | Cobbs Corner (COB-A) | 8.4 | 10 | 10G-ER | ATT-3 | 9.3 | 11.1 | 1.8 | PASS | 422.074 | Span S14 | 993.518 | Span S14 | 0.0994 |
| S3 | Cobbs Corner (COB-B) | Thatcher Street (BRK) | 9.1 | 10 | 10G-ER | ATT-3 | 9.5 | 11.1 | 1.6 | PASS | 396.148 | Span S14 | 905.113 | Span S14 | 0.0905 |
| S4 | Thatcher Street (BRK) | Satucket (EBW) | 10.8 | 10 | 10G-ER | ATT-3 | 10.1 | 11.1 | 1 | PASS | 371.377 | Span S14 | 829.047 | Span S14 | 0.0829 |
| S5 | Satucket (EBW) | Monponsett (HFX-B) | 14.2 | 10 | 10G-ER | none | 8.3 | 11.1 | 2.8 | PASS | 355.669 | Span S14 | 770.389 | Span S14 | 0.077 |
| S6 | Monponsett (HFX-B) | Sampson Pond (CVR-B) | 17.6 | 10 | 10G-ER | none | 8.7 | 11.1 | 2.4 | PASS | 375.168 | Span S1 | 683.887 | Span S14 | 0.0684 |
| S7 | Sampson Pond (CVR-A) | Tihonet (WRH) | 18.9 | 10 | 10G-ER | none | 9.3 | 11.1 | 1.8 | PASS | 460.685 | Span S1 | 599.293 | Span S14 | 0.0599 |
| S8 | Tihonet (WRH) | Iyannough (OAK) | 47.3 | 1 | 1G-ZX | none | 16.6 | 23 | 6.4 | PASS | 520.506 | Span S1 | 541.306 | Span S14 | 0.5413 |
| S9 | Iyannough (OAK) | Manomet (PLY-A) | 63.8 | 1 | 1G-EZX | none | 24.8 | 32 | 7.2 | PASS | 582.848 | Span S1 | 479.455 | Span S14 | 0.5828 |
| S10 | Manomet (PLY-B) | Silver Lake (KNG) | 22.4 | 10 | 10G-ER | none | 10.4 | 11.1 | 0.7 | PASS | 683.17 | Span S1 | 379.72 | Span S14 | 0.0683 |
| S11 | Silver Lake (KNG) | BCC Pembroke (BCC-1) | 4.2 | 10 | 10G-LR | none | 5.9 | 6.2 | 0.3 | PASS | 741.983 | Span S1 | 321.061 | Span S14 | 0.0742 |
| S12 | BCC Pembroke (BCC-2) | Assinippi (NWL) | 15.5 | 10 | 10G-ER | none | 8.4 | 11.1 | 2.7 | PASS | 905.113 | Span S1 | 397.899 | Span S1 | 0.0905 |
| S13 | Assinippi (NWL) | Whitmans Pond (WEY-B) | 13.7 | 10 | 10G-ER | ATT-3 | 10.6 | 11.1 | 0.5 | PASS | 963.614 | Span S1 | 413.141 | Span S1 | 0.0964 |
| S14 | Whitmans Pond (WEY-A) | SOC Westwood (SOC-2) | 29.6 | 10 | 10G-ZR | ATT-3 | 16.1 | 22 | 5.9 | PASS | 1053.05 | Span S1 | 439.375 | Span S1 | 0.1053 |
| Why the ring is 10G: cut S1 and the load on S14 passes 1,000 Mbps, with 600 the most a 1G span may carry. S7 alone, at 599, would just pass at 1G; it stays at the ring rate because nothing prevents it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Optical budget**

| Optical budget |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design loss = worse strand + 0.5 dB connector at each ODF + 3.0 dB repairs and aging + attenuator. Budget = Tx min - Rx sensitivity - stated penalty (TES-210 6.1, 6.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day-one level = Tx max - (better strand + connectors + attenuator). It must not exceed the receiver overload (6.3). The connectors are in the path on day one; repairs and aging are not. The "bare" column drops the connector allowance as a check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | km | Optic | Wave-length | Worse strand, dB | Better strand, dB | Attenuator, dB | Design loss, dB | Budget, dB | Margin, dB | Budget test | Day-one level, dBm | Overload, dBm | Margin, dB | Day-one test | Bare margin, dB |
| S1 | 6.9 | 10G-ER | 1550 | 1.9 | 1.6 | 5 | 10.9 | 11.1 | 0.2 | PASS | -3.6 | -1 | 2.6 | PASS | 1.6 |
| S2 | 8.4 | 10G-ER | 1550 | 2.3 | 2.1 | 3 | 9.3 | 11.1 | 1.8 | PASS | -2.1 | -1 | 1.1 | PASS | 0.1 |
| S3 | 9.1 | 10G-ER | 1550 | 2.5 | 2.2 | 3 | 9.5 | 11.1 | 1.6 | PASS | -2.2 | -1 | 1.2 | PASS | 0.2 |
| S4 | 10.8 | 10G-ER | 1550 | 3.1 | 2.8 | 3 | 10.1 | 11.1 | 1 | PASS | -2.8 | -1 | 1.8 | PASS | 0.8 |
| S5 | 14.2 | 10G-ER | 1550 | 4.3 | 4.2 | 0 | 8.3 | 11.1 | 2.8 | PASS | -1.2 | -1 | 0.2 | PASS | -0.8 |
| S6 | 17.6 | 10G-ER | 1550 | 4.7 | 4.4 | 0 | 8.7 | 11.1 | 2.4 | PASS | -1.4 | -1 | 0.4 | PASS | -0.6 |
| S7 | 18.9 | 10G-ER | 1550 | 5.3 | 5.2 | 0 | 9.3 | 11.1 | 1.8 | PASS | -2.2 | -1 | 1.2 | PASS | 0.2 |
| S8 | 47.3 | 1G-ZX | 1550 | 12.6 | 12.5 | 0 | 16.6 | 23 | 6.4 | PASS | -8.5 | -3 | 5.5 | PASS | 4.5 |
| S9 | 63.8 | 1G-EZX | 1550 | 20.8 | 20.6 | 0 | 24.8 | 32 | 7.2 | PASS | -16.6 | -9 | 7.6 | PASS | 6.6 |
| S10 | 22.4 | 10G-ER | 1550 | 6.4 | 6.3 | 0 | 10.4 | 11.1 | 0.7 | PASS | -3.3 | -1 | 2.3 | PASS | 1.3 |
| S11 | 4.2 | 10G-LR | 1310 | 1.9 | 1.7 | 0 | 5.9 | 6.2 | 0.3 | PASS | -2.2 | 0.5 | 2.7 | PASS | 1.7 |
| S12 | 15.5 | 10G-ER | 1550 | 4.4 | 4.1 | 0 | 8.4 | 11.1 | 2.7 | PASS | -1.1 | -1 | 0.1 | PASS | -0.9 |
| S13 | 13.7 | 10G-ER | 1550 | 3.6 | 3.5 | 3 | 10.6 | 11.1 | 0.5 | PASS | -3.5 | -1 | 2.5 | PASS | 1.5 |
| S14 | 29.6 | 10G-ZR | 1550 | 9.1 | 9 | 3 | 16.1 | 22 | 5.9 | PASS | -9 | -7 | 2 | PASS | 1 |
| Why each optic was chosen: every candidate against the design loss without attenuator |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin in dB, shortest reach first. Negative = does not reach. TES-210 6.2 takes the first that passes. Room limit is applied after. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | km | 10G-LR | 10G-ER | 10G-ZR | 1G-LX | 1G-EX | 1G-ZX | 1G-EZX | Hottest room, °C | 10G-ZR room? | Chosen | 10G possible? |   |   |   |
| S1 | 6.9 | -0.7 | 5.2 | 16.1 | 2.6 | 12.1 | 17.1 | 26.1 | 33 | yes | 10G-ER | yes |   |   |   |
| S2 | 8.4 | -1.3 | 4.8 | 15.7 | 2 | 11.5 | 16.7 | 25.7 | 33 | yes | 10G-ER | yes |   |   |   |
| S3 | 9.1 | -1.5 | 4.6 | 15.5 | 1.8 | 11.3 | 16.5 | 25.5 | 34 | yes | 10G-ER | yes |   |   |   |
| S4 | 10.8 | -2.4 | 4 | 14.9 | 0.9 | 10.4 | 15.9 | 24.9 | 36 | yes | 10G-ER | yes |   |   |   |
| S5 | 14.2 | -3.9 | 2.8 | 13.7 | -0.6 | 8.9 | 14.7 | 23.7 | 36 | yes | 10G-ER | yes |   |   |   |
| S6 | 17.6 | -4.9 | 2.4 | 13.3 | -1.6 | 7.9 | 14.3 | 23.3 | 35 | yes | 10G-ER | yes |   |   |   |
| S7 | 18.9 | -5.7 | 1.8 | 12.7 | -2.4 | 7.1 | 13.7 | 22.7 | 35 | yes | 10G-ER | yes |   |   |   |
| S8 | 47.3 | -16.2 | -5.5 | 5.4 | -12.9 | -3.4 | 6.4 | 15.4 | 57 | too hot | 1G-ZX | NO |   |   |   |
| S9 | 63.8 | -24.7 | -13.7 | -2.8 | -21.4 | -11.9 | -1.8 | 7.2 | 57 | too hot | 1G-EZX | NO |   |   |   |
| S10 | 22.4 | -7.1 | 0.7 | 11.6 | -3.8 | 5.7 | 12.6 | 21.6 | 37 | yes | 10G-ER | yes |   |   |   |
| S11 | 4.2 | 0.3 | 5.8 | 16.7 | 3.6 | 13.1 | 17.7 | 26.7 | 37 | yes | 10G-LR | yes |   |   |   |
| S12 | 15.5 | -4.4 | 2.7 | 13.6 | -1.1 | 8.4 | 14.6 | 23.6 | 33 | yes | 10G-ER | yes |   |   |   |
| S13 | 13.7 | -3.4 | 3.5 | 14.4 | -0.1 | 9.4 | 15.4 | 24.4 | 33 | yes | 10G-ER | yes |   |   |   |
| S14 | 29.6 | -10 | -2 | 8.9 | -6.7 | 2.8 | 9.9 | 18.9 | 29 | yes | 10G-ZR | yes |   |   |   |
| Rule for the held attenuators on S5, S6 and S12, per strand: meter ODF to ODF with jumpers before connecting the receiver. Under 5.0 dB, fit ATT-3. At 5.0 dB or more, fit nothing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It always works: overload needs at least 5.0 dB of loss (4.0 - (-1.0)), and with ATT-3 plus 3.0 dB aging the budget holds for any measured loss up to 5.1 dB (11.1 - 6.0). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Short multimode links in the building: 10G-SR and 1G-SX transmit maxima (-1.0 and -3.0 dBm) are below their overload points (+0.5 and 0.0), so no attenuator. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Protection channels**

| Protection channels: route, settings and delay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 18 channels: pseudowire with control word on an MPLS-TP static, bidirectional, co-routed path (L-TE). No protection switching and no fast reroute: a channel that loses its path stays down until repaired. Clock from the node clock (L-SYNC), never adaptive. Strict-priority queue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delay = payload fill + half the jitter buffer + card 0.25 ms x 2 + 0.05 ms x nodes + 0.005 ms x km + radio. Relay port to relay port. Test: not more than 80% of the PE-0417 Rev C limit (TES-210 8.1). Radio counted at its slowest, QPSK. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asymmetry = worst difference between the two directions: radio on different modulation each way, plus one largest frame ahead in every queue one way and none the other. Both ends must have identical payload and buffer settings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | kV | Group | Scheme | Relay | Port | From | To | DC at From | DC at To | Route | Payload, octets | Buffer, ms | Fiber, km | Nodes | Fill, ms |
| 3107 | 345 | A | 87L | Hartwell L7 | C37.94 | COB-A | HFX-A | 48 V plant | 48 V plant | S2 MW-2 | 8 | 4 | 8.4 | 3 | 1 |
| 3107 | 345 | B | 87L | Merrow 421 | C37.94 | COB-B | HFX-B | Battery 2 | Battery 2 | S3 S4 S5 | 8 | 4 | 34.1 | 4 | 1 |
| 3112 | 345 | A | 87L | Hartwell L7 | C37.94 | HFX-A | CVR-A | 48 V plant | Battery 1 | MW-2 S1 S14 S13 S12 S11 S10 S9 S8 S7 | 8 | 4 | 222.3 | 15 | 1 |
| 3112 | 345 | B | POTT | Merrow D21 | G.703 | HFX-B | CVR-B | Battery 2 | Battery 2 | S6 | 8 | 4 | 17.6 | 2 | 1 |
| 3118 | 345 | A | 87L | Hartwell L7 | C37.94 | CVR-A | PLY-A | Battery 1 | 48 V plant | S7 S8 S9 | 8 | 4 | 130 | 4 | 1 |
| 3118 | 345 | B | 87L | Merrow 421 | G.703 | CVR-B | PLY-B | Battery 2 | Battery 2 | S6 S5 S4 S3 S2 S1 S14 S13 S12 S11 S10 | 8 | 4 | 152.4 | 16 | 1 |
| 3124 | 345 | A | 87L | Hartwell L7 | C37.94 | PLY-A | WEY-A | 48 V plant | Battery 1 | S9 S8 S7 S6 S5 S4 S3 S2 S1 S14 | 8 | 4 | 226.6 | 14 | 1 |
| 3124 | 345 | B | 87L | Merrow 421 | C37.94 | PLY-B | WEY-B | Battery 2 | Battery 2 | S10 S11 S12 S13 | 8 | 4 | 55.8 | 6 | 1 |
| 3131 | 345 | A | 87L | Hartwell L7 | C37.94 | WEY-A | COB-A | Battery 1 | 48 V plant | S14 S1 S2 | 8 | 4 | 44.9 | 5 | 1 |
| 3131 | 345 | B | POTT | Merrow D21 | RS-232 | WEY-B | COB-B | Battery 2 | Battery 2 | S13 S12 S11 S10 S9 S8 S7 S6 S5 S4 S3 | 8 | 4 | 237.5 | 15 | 1 |
| 1204 | 115 | A | 87L | Hartwell L7 | C37.94 | PKP | COB-A | 48 V plant | 48 V plant | S2 | 8 | 4 | 8.4 | 2 | 1 |
| 1207 | 115 | A | 87L | Hartwell L7 | C37.94 | COB-B | BRK | Battery 2 | 48 V plant | S3 | 8 | 4 | 9.1 | 2 | 1 |
| 1211 | 115 | A | 87L | Hartwell L7 | C37.94 | BRK | EBW | 48 V plant | Battery 1 | S4 | 8 | 4 | 10.8 | 2 | 1 |
| 1216 | 115 | A | 87L | Hartwell L7 | C37.94 | EBW | HFX-B | Battery 1 | Battery 2 | S5 | 8 | 4 | 14.2 | 2 | 1 |
| 1222 | 115 | A | POTT | Merrow D21 | RS-232 | WRH | OAK | Battery 1 | 48 V plant | S8 | 8 | 4 | 47.3 | 2 | 1 |
| 1225 | 115 | A | 87L | Hartwell L7 | C37.94 | OAK | PLY-A | 48 V plant | 48 V plant | S9 | 8 | 4 | 63.8 | 2 | 1 |
| 1230 | 115 | A | 87L | Hartwell L7 | C37.94 | PLY-B | KNG | Battery 2 | Battery 1 | S10 | 8 | 4 | 22.4 | 2 | 1 |
| 1238 | 115 | A | POTT | Merrow D21 | G.703 | KNG | NWL | Battery 1 | 48 V plant | S11 S12 | 8 | 4 | 19.7 | 4 | 1 |
| Reading the table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 octets, last two columns: the smallest payload on Release 9.1. The failures there are why every router takes Release 9.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3112 B: 5.0 ms limit allows 4.0 ms. Only the direct fiber S6 meets it, which fixes the direction every other Group A and B channel must leave each station. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3107 A and 3112 A use radio MW-2 between Ponkapoag and Monponsett. S5 and S6 share 4.2 km of double-circuit structures (ROW 9, Str. 9-118 to 9-140), so fiber alone cannot keep one group up at Monponsett. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3112 A then goes round the ring the long way, through both control centers. It still has more than 3 ms to spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 115 kV lines have one channel each. 1207, 1216 and 1230 use the B router at Cobbs Corner, Monponsett and Manomet because it faces their fiber. The Group A relay is on Battery 1 and that router on Battery 2. Losing Battery 2 costs the channel; the relay stays up on its distance elements. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Packet rate per channel on the wire: see Traffic by site. Relay to rack is within 60 m, under 0.001 ms, and is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each relay must take its clock from the channel port. Protection Engineering to confirm the in-service setting does this. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Channel routes**

| Channel routes: which routers and spans each channel crosses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = crossed. Both directions use the same path. Kilometers, node count and the A/B separation test on the Protection channels sheet come from here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns headed L- are in-building links between the two routers at a site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| km |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate, G |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Group | From | To | SOC-1 | PKP | COB-A | COB-B | BRK | EBW | HFX-B | CVR-B | CVR-A | WRH | OAK | PLY-A |
| 3107 | A | COB-A | HFX-A | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3107 | B | COB-B | HFX-B | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3112 | A | HFX-A | CVR-A | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 3112 | B | HFX-B | CVR-B | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3118 | A | CVR-A | PLY-A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 3118 | B | CVR-B | PLY-B | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3124 | A | PLY-A | WEY-A | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3124 | B | PLY-B | WEY-B | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3131 | A | WEY-A | COB-A | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3131 | B | WEY-B | COB-B | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1204 | A | PKP | COB-A | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1207 | A | COB-B | BRK | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1211 | A | BRK | EBW | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1216 | A | EBW | HFX-B | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 1222 | A | WRH | OAK | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 1225 | A | OAK | PLY-A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 1230 | A | PLY-B | KNG | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1238 | A | KNG | NWL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Channels on it |   |   |   | 4 | 6 | 5 | 5 | 6 | 6 | 6 | 4 | 4 | 5 | 6 | 5 |

… (more columns in the original file)

**Sheet: Failure check**

| Failure check: every channel against every single failure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOST = the route crosses something the failure takes out. Last column: 345 kV lines with both groups lost. It must be 0 in every row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumes the routes on Channel routes and the DC sources on Routers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Failure | Kind | 3107 A | 3107 B | 3112 A | 3112 B | 3118 A | 3118 B | 3124 A | 3124 B | 3131 A | 3131 B | 1204 A | 1207 A | 1211 A |
| 1 | Span S1 | Span | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 2 | Span S2 | Span | LOST | up | up | up | up | LOST | LOST | up | LOST | up | LOST | up | up |
| 3 | Span S3 | Span | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | LOST | up |
| 4 | Span S4 | Span | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | up | LOST |
| 5 | Span S5 | Span | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | up | up |
| 6 | Span S6 | Span | up | up | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 7 | Span S7 | Span | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 8 | Span S8 | Span | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 9 | Span S9 | Span | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 10 | Span S10 | Span | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 11 | Span S11 | Span | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 12 | Span S12 | Span | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 13 | Span S13 | Span | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 14 | Span S14 | Span | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 15 | Duct bank WW-2 (S1 and S14) | Duct bank | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 16 | ROW 9 double-circuit structure (S5 and S6) | Structure | up | LOST | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 17 | Control center SOC | Control center | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 18 | Control center BCC | Control center | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 19 | Node SOC-1 | Node | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 20 | Node PKP | Node | LOST | up | LOST | up | up | LOST | LOST | up | LOST | up | LOST | up | up |
| 21 | Node COB-A | Node | LOST | up | up | up | up | LOST | LOST | up | LOST | up | LOST | up | up |
| 22 | Node COB-B | Node | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | LOST | up |
| 23 | Node BRK | Node | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | LOST | LOST |
| 24 | Node EBW | Node | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | up | LOST |
| 25 | Node HFX-B | Node | up | LOST | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 26 | Node CVR-B | Node | up | up | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 27 | Node CVR-A | Node | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 28 | Node WRH | Node | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 29 | Node OAK | Node | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 30 | Node PLY-A | Node | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 31 | Node PLY-B | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 32 | Node KNG | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 33 | Node BCC-1 | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 34 | Node BCC-2 | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 35 | Node NWL | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 36 | Node WEY-B | Node | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 37 | Node WEY-A | Node | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 38 | Node SOC-2 | Node | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 39 | Node HFX-A | Node | LOST | up | LOST | up | up | up | up | up | up | up | up | up | up |
| 40 | Radio MW-2 | Radio | LOST | up | LOST | up | up | up | up | up | up | up | up | up | up |
| 41 | In-building link SOC | Link | up | up | LOST | up | up | LOST | LOST | up | LOST | up | up | up | up |
| 42 | In-building link COB | Link | up | up | up | up | up | LOST | LOST | up | up | up | up | up | up |
| 43 | In-building link HFX | Link | up | up | up | up | up | up | up | up | up | up | up | up | up |
| 44 | In-building link CVR | Link | up | up | up | up | up | up | LOST | up | up | LOST | up | up | up |
| 45 | In-building link PLY | Link | up | up | LOST | up | up | up | up | up | up | LOST | up | up | up |
| 46 | In-building link BCC | Link | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |
| 47 | In-building link WEY | Link | up | up | LOST | up | up | LOST | up | up | up | up | up | up | up |
| 48 | COB 48 V plant lost | DC source | LOST | up | up | up | up | LOST | LOST | up | LOST | up | LOST | up | up |
| 49 | COB Battery 2 lost | DC source | up | LOST | up | up | up | LOST | LOST | up | up | LOST | up | LOST | up |
| 50 | HFX 48 V plant (HFX-A and the MW-2 terminal) lost | DC source | LOST | up | LOST | up | up | up | up | up | up | up | up | up | up |
| 51 | HFX Battery 2 lost | DC source | up | LOST | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 52 | PKP 48 V plant (PKP and the MW-2 terminal) lost | DC source | LOST | up | LOST | up | up | LOST | LOST | up | LOST | up | LOST | up | up |
| 53 | CVR Battery 1 lost | DC source | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 54 | CVR Battery 2 lost | DC source | up | up | up | LOST | up | LOST | LOST | up | up | LOST | up | up | up |
| 55 | PLY 48 V plant lost | DC source | up | up | LOST | up | LOST | up | LOST | up | up | LOST | up | up | up |
| 56 | PLY Battery 2 lost | DC source | up | up | LOST | up | up | LOST | up | LOST | up | LOST | up | up | up |

… (7 more rows and more columns in the original file)

… (11 more sheets in the original file: Traffic by site, Span load, 1G exception, Microwave, Forwarding, Timing, Circuit disposition, Assumptions, Paths, Failure cases, Inputs)
