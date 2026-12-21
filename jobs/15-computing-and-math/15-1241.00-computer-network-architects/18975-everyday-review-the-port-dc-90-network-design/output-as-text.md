# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Letter\_to\_BMT\_PortDC\_90pct\_Review.docx

[Open the file](output/Letter_to_BMT_PortDC_90pct_Review.docx) · Word document, 38 KB

**Pruitt-Delmar Foodservice, Inc.**

Little Rock, Arkansas

December 17, 2026

Josiah Kaplan, Senior Design Engineer  
Big Maumelle Technologies, LLC  
North Little Rock, Arkansas

**Port DC network: 90% design, Rev C (BMT-26-118), and quote Q26-1187**

Dear Josiah,

Thank you for the 90% package. We checked it against our requirements, PD-NET-026 version 1.3. Our decision is **C, revise and resubmit**. Of 29 requirements, 18 are met, 9 are partly met, 1 is not met and 1 is not addressed. The completed NA-104 is attached, with our calculations.

**Six items must change before the affected equipment or circuit is ordered:**

| 1   | Freezer APs: change all 12 to the TN-A670x. The TN-A650e is rated to -4 F and the freezer reaches -20 F.       | \$11,280               |
|-----|----------------------------------------------------------------------------------------------------------------|------------------------|
| 2   | IDF-4 switches: 1,900 W supplies, four in all. One 1,100 W supply cannot carry the PoE load plus 20%.          | \$1,640                |
| 3   | IDF-4 and IDF-5 UPS: add a battery module to each. Runtime must be at least 20 minutes with PoE load included. | \$2,240                |
| 4   | IDF-5: move it about 75 ft north. Six cable runs are over 295 ft.                                              | \$4,900                |
| 5   | Secondary circuit: 300/300 Mbps dedicated fiber (C-5), not 100/20 broadband.                                   | \$731 a month          |
| 6   | MDF console access that uses neither WAN circuit (A-09 and C-7).                                               | \$2,140 + \$45 a month |

**Four corrections cost nothing:** put one IDF-3 uplink in the south tray, cut WAN failover from 180 seconds to under 30, move the door access subnet inside our address block, and enlarge the RF handheld subnet.

**Three items are more than we need:** use the 1 Gbps primary circuit (C-2) instead of 2 Gbps, one switch in the fleet shop instead of two, and 8 APs on each office floor instead of 11, if your coverage model supports it. These save \$19,030 and \$1,330 a month.

With every change, the one-time cost is **\$808,925** against our cap of \$825,000, and the monthly cost is **\$3,255** against \$4,500. Without the savings, both would be over.

**Orders.** On December 21 we plan to release quote lines 1, 4 to 8, 11, 12, 15, 17 to 20, 22, 24, 25 and 27 to 34, and circuit C-2. Please hold lines 2, 3, 9, 10, 13, 14, 16, 21, 23 and 26, and circuits C-5 and C-7, until the changes are agreed. Do not order C-1 or C-3.

**What we need from you.** Please send the new IDF-5 position by **December 23**, because the enclosures must be ordered by **December 28** to arrive by March 1. Please send the revised package and quote, with your NA-104 responses, by **December 24**, so we can release the remaining lines by **January 4**. Include install dates for both circuits.

Thank you for your work on this. Please call me with any questions.

Sincerely,

Bernice Salazar  
Director of Infrastructure

Attachment: NA-104 with calculation tabs cc: Deepa Diaz, Kavita Sullivan

## NA-104\_PortDC\_90pct\_RevC.xlsx

[Open the file](output/NA-104_PortDC_90pct_RevC.xlsx) · Excel workbook, 117 KB

**Sheet: Cover**

| Pruitt-Delmar Foodservice, Inc. |   |
|---|---|
| NA-104  Network Design Review |   |
| Project | Port DC network, Pruitt-Delmar Foodservice. Big Maumelle project BMT-26-118 |
| Design package and revision | 90% design, Rev C, December 8, 2026: narrative BMT-26-118-ND-03 with drawing T-101, schedules S-1 to S-7, quote Q26-1187 |
| Submitted by | Josiah Kaplan, Big Maumelle Technologies, LLC |
| Requirements document and version | PD-NET-026, Port DC Network Requirements, version 1.3, November 12, 2026 |
| Reviewer |   |
| Review date | 2026-12-11 |
| Disposition (A, B, C or D) | C. Revise and resubmit. Lines not affected by a priority 1 comment may be ordered. |
| Basis for disposition | Most of the design meets v1.3, but six requirements are missed in ways that change what is ordered (priority 1): freezer AP rating, IDF-4 power supplies, UPS runtime, IDF-5 cable lengths, the secondary circuit and remote console access. Four more are fixed on drawings or in configuration at no cost … |
| Number met / partly met / not met / not addressed | 18 met  /  9 partly met  /  1 not met  /  1 not addressed  (29 requirements) |
| One-time cost: quoted / after review changes / cap | Quoted \$805,755  /  after changes \$808,925  /  cap \$825,000  (\$16,075 under) |
| Monthly cost: quoted / after review changes / cap | Quoted \$3,809  /  after changes \$3,255  /  cap \$4,500  (\$1,245 under) |
| Quote lines that may be released now | Yes, part of the PO can go on December 21: 24 of 34 lines, \$290,470.<br>Lines 1, 4 to 8, 11, 12, 15, 17 to 20, 22, 24, 25 and 27 to 34.<br>Circuits: C-2 (1 Gbps primary) can also go, in place of C-1. |
| Quote lines to hold, and what clears each | Ten lines, \$515,285 as quoted. The date is the latest release that still arrives by March 1.<br>Line 21, enclosures: December 28. Clears when the new IDF-5 position is agreed (comment 4). If that happens by December 21, it can go with the first release.<br>Line 10, warehouse APs: January 4. Clears … |
| NA-104 Rev 5, March 2025. Network Architecture. Add tabs for calculations as needed. |   |

**Sheet: Compliance**

| Requirements compliance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| NA-104 Rev 5 |   |   |   |   |   |   |
| Req. ID | Requirement (short form) | Required | Design provides | Status | Evidence (document, section, sheet) | Comment no. |
| R-01 | One core switch, uplink or power supply failure leaves every room on the network | No room lost | Each room has a 10G uplink to each core. Two supplies in every switch. IDF-4 at 697.5 W holds on one supply (740 W). | Met | Narrative 3.1; S-4; S-2; S-7 | None |
| R-02 | Warehouse room uplinks on separate pathways | IDF-2 to IDF-5, full length | IDF-2, IDF-4 and IDF-5: north and south trays. IDF-3: both in the north tray. | Partly met | S-4 F-3A, F-3B; T-101. Rooms and uplinks tab | 7 |
| R-03 | Recovery after core switch or uplink failure | 3 seconds or less | Under 1 second, measured in the integrator's lab. Figure 1 needs a correction or an explanation. | Met | Narrative 3.1; Figure 1 | 14 |
| R-04 | Loss of one access switch: warehouse zone APs lost | No more than half | Worst case 50% in the cooler and freezer, 27% dry, 25% cold dock. | Met | S-3. Wi-Fi tab | None |
| R-05 | UPS runtime at full load, every room | 20 minutes | Full load with PoE: IDF-4 15.8 min. Others 21.7 to 52.7 min. S-5 left PoE out. IDF-5 falls from 21.9 to 19.0 once comment 1 is made. | Partly met | S-5; S-7; S-2. UPS runtime tab | 3 |
| R-06 | Copper permanent links | 295 ft (90 m) or shorter | 543 of 549 pass. Six at IDF-5 are 309, 309, 327, 327, 360 and 360 ft. | Partly met | S-2. Copper links tab | 4 |
| R-07 | Unused access ports in each room | 20% or more | 20.8% (IDF-4) to 24.0% in six rooms; 72.9% at IDF-6. | Met | S-1; S-2. Rooms and uplinks tab | 12 |
| R-08 | PoE load + 20% on one power supply, each switch | Load x 1.20 within the supply | 14 of 16 switches pass. IDF-4: 837 W and 835 W against 740 W. | Partly met | S-2; S-7; narrative 3.2. Switch PoE tab | 2 |
| R-09 | Oversubscription with one uplink failed | 15:1 or better | 14.4:1 at MDF and IDF-1, 9.6:1 elsewhere. | Met | S-1; S-7. Rooms and uplinks tab | None |
| R-10 | Spare strands in each backbone cable | 50% or more | 83%: 2 of 12 used in all 12 cables. | Met | S-4. Rooms and uplinks tab | None |
| R-11 | Predicted 5 GHz coverage | -67 dBm over 95% of each zone; second AP at -70 dBm over 95% of warehouse zones | Best AP 95.7% to 100%. Second AP in warehouse zones 96.1% to 97.2%. Yard second AP is 71.3%, but none is required there. | Met | Narrative 4.2. Wi-Fi tab. Freezer and office to be re-run | 1, 13 |
| R-12 | Clients per AP at peak + 20% | 25 or fewer | 2.9 to 7.8 outside the office; 16.4 and 17.5 in the office. | Met | Narrative 4.1; S-3. Wi-Fi tab | 13 |
| R-13 | 5 GHz channel plan | 20 MHz in warehouse zones; no 120, 124, 128; no reuse within 150 ft | 20 MHz throughout. None of the three used. Closest reuse 176 ft. | Met | S-3; narrative 4.3. Channels tab | 16 |
| R-14 | Same IP address and session between warehouse zones | Kept while roaming | All client traffic tunnels to one controller pair with shared session state. 802.11r/k/v on. | Met | Narrative 4.4 | None |
| R-15 | Equipment rated for the zone temperature | Full zone range. Freezer -20 F | Freezer: TN-A650e rated to -4 F. Other zones covered. | Partly met | S-3 AP-073 to AP-084; S-7. Wi-Fi tab | 1, 18 |
| R-16 | Two circuits, two carriers, two entrances | Different carriers and entry points | Rock River Fiber, north wall. MidSouth Cable, south wall. | Met | Narrative 5.1; T-101 | None |
| R-17 | Primary circuit: all traffic + 30% | 80% or less, so 966 Mbps or more | 2 Gbps, 38.6% used. Larger than needed: 1 Gbps would be 77.2% used. | Met | Narrative 5.1; Circuits C-1. WAN tab | 11 |
| R-18 | Secondary circuit: critical traffic + 30% | 80% or less, so 218 Mbps or more each way | 100 Mbps down (174% used) and 20 Mbps up (871% used). | Not met | Narrative 5.1; Circuits C-3. WAN tab | 5, 15 |
| R-19 | Failover of critical traffic | 30 seconds or less, including failures with the link still up | Local link down: at once. Any other path failure: 180 seconds. | Partly met | Narrative 5.2 | 8 |
| R-20 | Round trip to the HQ data center | 25 ms or less on either circuit | Primary 5 ms (commitment). Secondary 18 ms (measured nearby, not a commitment). | Met | Narrative 5.1 | 5 |
| R-21 | Priority for voice, voice picking and warehouse system | Marked and prioritized on LAN, Wi-Fi and WAN | EF and AF31 marking, trusted through the core. Wi-Fi voice and video queues. WAN priority and 35% guarantee. | Met | Narrative 5.3 | 15 |
| R-22 | Subnets inside our block, no overlap | 10.48.0.0/20 | 14 of 15 inside. VLAN 160 is 10.48.16.0/26, outside the block and inside Springdale's range. | Partly met | S-6. Addressing tab | 9 |
| R-23 | Subnet size | Opening-day count + 40% + gateways | 13 of 14 device subnets pass. VLAN 60 needs 283 and holds 254. | Partly met | S-6. Addressing tab | 10 |
| R-24 | Separate routing domains | Corporate, voice, facilities, refrigeration controls, guest | Five VRFs, one for each. Traffic crosses only at the HQ firewalls. | Met | Narrative 6; S-6 | None |
| R-25 | Monitoring and administrator sign-on | SNMPv3, syslog, central sign-on | SNMPv3 and syslog to HQ, and sign-on through HQ TACACS+. | Met | Narrative 7 | None |
| R-26 | Remote console access to the MDF | A path using neither WAN circuit | Nothing stated. A-09 and C-7 are priced as options only. | Not addressed | Narrative 7; Adds and deducts A-09 | 6 |
| R-27 | Cost | One-time \$825,000; monthly \$4,500 | Quoted \$805,755 and \$3,809. After review changes \$808,925 and \$3,255. | Met | Quote; Circuits. Cost tab | 1 to 13 |
| R-28 | Equipment on site by March 1, 2027 | Order released December 21, 2026 | Longest lead is 9 weeks, arriving February 22. One week of float. | Met | Narrative 8; quote. PO release tab | 4, 17 |
| R-29 | Right-sizing | A reason given, or a smaller option offered | Three items exceed the need: primary circuit (C-2 is listed as an alternate, with no comment), IDF-6 switches and office APs (no operational reason). | Partly met | Narrative 2, 4.1, 5.1. Right-sizing tab | 11, 12, 13 |

**Sheet: Comments**

| Review comments |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| NA-104 Rev 5 |   |   |   |   |   |   |   |   |   |   |
| No. | Req. ID | Reference (section, sheet, item) | Comment | Action required | Priority (1, 2, 3) | Quote lines affected | One-time cost effect | Monthly cost effect | Integrator response | Closed (date) |
| 1 | R-15 | S-3 AP-073 to AP-084; S-7; narrative 4.1 | The 12 freezer APs are TN-A650e, rated to -4 F (-20 C). The freezer runs at -10 F and goes to -20 F in pull-down. One model for all zones does not work here. | Change AP-073 to AP-084 to TN-A670x (rated -40 F) with suitable antennas. Re-run the freezer prediction with the new antennas and show R-11 is still met. Reissue S-2, S-3 and the quote. | 1 | 10 (A-01 x 12), 31 | 11280 | 0 |   |   |
| 2 | R-08 | S-2 and S-7; narrative 3.2; IDF4-SW1 and SW2 | IDF-4 switches carry 697.5 W and 695.5 W. With 20% added that is 837 W and 835 W, and one 1,100 W supply gives 740 W. The narrative compares the load with 1,440 W, which needs both supplies running. | Furnish 1,900 W supplies in both positions of both IDF-4 switches (4 supplies, 1,440 W on one). Confirm the outlets and power strips suit them. | 1 | 2 (A-03 x 4) | 1640 | 0 |   |   |
| 3 | R-05 | S-5; S-7; narrative 3.5; IDF-4 and IDF-5 UPS | S-5 sizes the UPS units on switch base draw and leaves out PoE. At full load IDF-4 is 1,848 W and runs 15.8 minutes, not 109. IDF-5 passes today at 21.9 minutes but drops to 19.0 once comment 1 is made. | Add a VR-3000-EBM battery module at IDF-4 and IDF-5. Reissue S-5 at full load for every room. Confirm that the conditioning units in the enclosures run from building power, not the UPS. | 1 | 16 (A-02 x 2) | 2240 | 0 |   |   |
| 4 | R-06 | S-1 IDF-5; S-2; T-101 | Six IDF-5 links are over 295 ft: IDF5-CAM-01 and CAM-02 (360 ft), IDF5-RFC-01 and RFC-05 (327 ft), and IDF5-AP-13 and AP-16 (309 ft). | Move IDF-5 about 75 ft north, to around X 928, Y 145. The longest IDF-5 link is then 285 ft. Anywhere from Y 140 to Y 150 works. Send the agreed position and the revised IDF-5 drops first, by December 23, because the enclosures must be ordered by December 28. | 1 | 21 (A-07), 23, 26 | 4900 | 0 |   |   |
| 5 | R-18, R-20 | Narrative 5.1; quote Circuits C-3 | The secondary has to carry 174.2 Mbps of critical traffic at 80% or less, so it needs 218 Mbps each way. The broadband quoted is 100 down and 20 up. The 200/200 alternate (C-4) would run at 87% and is also short. | Replace C-3 with C-5, dedicated fiber 300/300 (58% used). Confirm in writing the south-wall entrance, a committed round trip of 25 ms or less, and the install date. | 1 | Circuits: C-3 out, C-5 in | 0 | 731 |   |   |
| 6 | R-26 | Narrative 7 (silent) | The package gives no way to reach the MDF console ports when both WAN circuits are down. | Add the cellular console server (A-09) and data plan (C-7). Show it on Figure 1 and list the ports it serves. | 1 | None of 1 to 34. New: A-09, C-7 | 2140 | 45 |   |   |
| 7 | R-02 | S-4 F-3A and F-3B | Both IDF-3 uplinks run in the north tray for their whole length. One tray failure takes IDF-3, half of the dry warehouse, off the network. | Route F-3B by the south tray (about 720 ft) and reissue S-4 and T-101. | 2 | 26 (A-10, route only) | 0 | 0 |   |   |
| 8 | R-19 | Narrative 5.2 | A failure that leaves the local link up is only detected when the BGP hold time runs out, at 180 seconds. The limit is 30. | Use BFD on both BGP sessions, or shorter timers (for example 5 s keepalive, 15 s hold). State the total failover time. Test it at acceptance by breaking the path upstream with the local link left up. | 2 | None | 0 | 0 |   |   |
| 9 | R-22 | S-6 VLAN 160 | Door access control is on 10.48.16.0/26. That is outside our block, which ends at 10.48.15.255, and inside the Springdale cross-dock's 10.48.16.0/21. | Move VLAN 160 to a free /26 inside 10.48.0.0/20, for example 10.48.13.64/26. | 2 | None. Clear before staging | 0 | 0 |   |   |
| 10 | R-23 | S-6 VLAN 60 | RF handhelds and mobile printers: 200 devices + 40% + 3 gateways = 283 addresses. The /24 holds 254. | Make VLAN 60 a /23. Neighboring subnets have to shift to make room. The Addressing tab shows one arrangement that works. | 2 | None. Clear before staging | 0 | 0 |   |   |
| 11 | R-29, R-17 | Narrative 5.1; quote Circuits C-1 | All traffic with growth is 772.2 Mbps, so 966 Mbps is enough. The 2 Gbps circuit would be 39% used. The narrative gives no reason for the larger size. | Change the primary to C-2, 1 Gbps (77% used). Give the install date. | 3 | Circuits: C-1 out, C-2 in | 0 | -1330 |   |   |
| 12 | R-29 | Narrative 2; S-1 IDF-6 | The fleet shop has 26 ports in use out of 96. "The same as the warehouse rooms" is not a need: R-04 covers warehouse zones only. One switch carries the ports (46% spare) and the PoE (672 W with margin, against 740 W). We accept that the shop and yard are down if that switch fails. | Delete one IDF-6 switch with its cable and support, and keep both uplinks. For this and comment 13, confirm that the full line prices come off, since nothing has been ordered (Cost tab, note). | 3 | 2, 3, 14 (A-05) | -8350 | 0 |   |   |
| 13 | R-29, R-12 | Narrative 4.1, 4.2; S-3 AP-001 to AP-022 | Each office floor has 11 APs for 16 to 18 clients each, with 100% coverage predicted. Eight per floor gives 23 to 24 clients each, inside the limit of 25. | Re-plan both floors at 8 APs and re-run the prediction. If 8 does not reach -67 dBm over 95%, use the smallest number that does. Each AP put back costs \$1,780. | 3 | 9, 13, 23 (A-06 x 6) | -10680 | 0 |   |   |
| 14 | R-03 | Figure 1; quote lines 4 to 8 | Figure 1 shows both wireless controllers on CORE-1 only. If that is literal, losing CORE-1 stops all Wi-Fi. The quote also shows no cables for router-to-core or controller-to-core links. | Confirm that each controller connects to both cores, and correct Figure 1. Confirm that these cables are included in the quoted price. | 3 | None | 0 | 0 |   |   |
| 15 | R-18, R-21 | Narrative 5.3 | EDI and label printing and refrigeration alarms are critical in Appendix A but fall in class 4 with guest and updates. On a failover, all traffic moves to the smaller circuit and these two compete with it. | Move both into class 3. Block or tightly limit guest, updates and other non-critical traffic while the secondary is in use. | 3 | None | 0 | 0 |   |   |
| 16 | R-13 | S-3 | The warehouse plan passes. Seven office APs share a channel with a dry warehouse AP 96 to 126 ft away, through the office wall (Channels tab). | When the office is re-planned for comment 13, choose channels that keep 150 ft from the dry warehouse APs. | 3 | None | 0 | 0 |   |   |
| 17 | R-28 | Narrative 8; quote Circuits | The package gives no install interval for any circuit. Acceptance testing starts April 12 and needs both. | Give install dates for C-2 and C-5, and add them to the schedule. | 3 | None | 0 | 0 |   |   |
| 18 | R-15 | S-7 | S-7 gives no operating temperature range for the switches or UPS units. They are in conditioned or heated rooms, so no problem is expected. | Add the manufacturer ranges to S-7 and state the winter low for the fleet shop parts room. | 3 | None | 0 | 0 |   |   |
|   |   |   | Total of all comments |   |   |   | 3170 | -554 |   |   |

**Sheet: Codes**

| Codes |   |   |
|---|---|---|
| NA-104 Rev 5 |   |   |
| Field | Code | Meaning |
| Status | Met | The design as submitted satisfies the requirement in full. |
| Status | Partly met | Satisfied for some of the rooms, zones or cases the requirement covers. |
| Status | Not met | The design as submitted does not satisfy the requirement. |
| Status | Not addressed | The package does not say. |
| Disposition | A | Approved. Order and build. |
| Disposition | B | Approved as noted. Order and build once the noted changes are made. No resubmittal. |
| Disposition | C | Revise and resubmit. Lines not affected by a priority 1 comment may be ordered. |
| Disposition | D | Rejected. Nothing may be ordered. |
| Priority | 1 | Requirement missed. Must be corrected before the affected equipment or circuit is ordered. |
| Priority | 2 | Requirement missed. Corrected on the drawings or in configuration; no order affected. |
| Priority | 3 | Saving or improvement. No performance requirement is missed. |

**Sheet: Cost**

| Cost after review changes against the cap (R-27) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Unit prices are from the quote's "Adds and deducts" and "Circuits" tabs. Figures are before sales tax. |   |   |   |   |   |   |   |
| Result: one-time \$808,925 against \$825,000, and monthly \$3,255 against \$4,500. The fixes alone would take the one-time cost to \$827,955, which is \$2,955 over the cap. The savings are what bring it back under. Monthly cost works the same way: the secondary circuit and console plan alone would make … |   |   |   |   |   |   |   |
| One-time cost |   |   |   |   |   |   |   |
| Item | Change | Comment | Qty | Unit price | One-time | Running total | Basis |
| Quote | Q26-1187 as submitted |   |   |   | 805755 | 805755 | Sum of 34 lines. Agrees with the quote and narrative section 8. |
| A-01 | Hardened TN-A670x in the freezer | 1 | 12 | 940 | 11280 | 817035 | 12 freezer APs, AP-073 to AP-084 |
| A-03 | 1,900 W supplies in both IDF-4 switches | 2 | 4 | 410 | 1640 | 818675 | 2 switches x 2 supplies |
| A-02 | Battery module at IDF-4 and IDF-5 | 3 | 2 | 1120 | 2240 | 820915 | 1 per room |
| A-07 | Move IDF-5 about 75 ft north | 4 | 1 | 4900 | 4900 | 825815 | Includes revised fiber and drop lengths |
| A-09 | Cellular console server in the MDF | 6 | 1 | 2140 | 2140 | 827955 | 9 devices with console ports, 16-port unit |
| A-10 | Route F-3B by the south tray | 7 | 1 | 0 | 0 | 827955 | No charge before installation |
|   | Subtotal, fixes |   |   |   | 22200 | 827955 | With no savings taken, this would be over the cap |
| A-05 | Delete one IDF-6 switch, cable and support | 12 | 1 | -8350 | -8350 | 819605 | 26 ports and 560 W fit on one switch |
| A-06 | Delete 3 office APs per floor | 13 | 6 | -1780 | -10680 | 808925 | 8 per floor. Depends on the coverage re-run |
|   | Subtotal, savings |   |   |   | -19030 | 808925 |   |
|   | One-time after review changes |   |   |   | 808925 |   |   |
|   | Cap (R-27) |   |   |   | 825000 |   |   |
|   | Under (over) the cap |   |   |   | 16075 |   |   |
| What if a saving does not happen? |   |   |   |   |   |   |   |
|   | Case |   |   |   | One-time | Under (over) cap |   |
|   | Fixes only, no savings |   |   |   | 827955 | -2955 |   |
|   | Fixes + IDF-6 switch deleted, all 22 office APs kept |   |   |   | 819605 | 5395 | The IDF-6 change alone is enough to stay under |
|   | Fixes + 6 office APs deleted, IDF-6 switch kept |   |   |   | 817275 | 7725 | The office change alone is enough too |
| Monthly cost |   |   |   |   |   |   |   |
| Item | Change | Comment | Old | New | Monthly | Running total | Basis |
| Quote | C-1 + C-3 as submitted |   | 3480 | 329 | 3809 | 3809 | 3,480 + 329 |
| C-3 to C-5 | Secondary: dedicated fiber 300/300 | 5 | 329 | 1060 | 731 | 4540 | 58% used with growth |
| C-7 | Cellular plan for the console server | 6 | 0 | 45 | 45 | 4585 |   |
| C-1 to C-2 | Primary: 1 Gbps instead of 2 Gbps | 11 | 3480 | 2150 | -1330 | 3255 | 77% used with growth. \$47,880 over 36 months |
|   | Monthly after review changes |   |   |   | 3255 |   |   |
|   | Cap (R-27) |   |   |   | 4500 |   |   |
|   | Under (over) the cap |   |   |   | 1245 |   |   |
|   | What if C-1 (2 Gbps) is kept? |   |   |   | 4585 | -85 | Over the cap. Right-hand figure is under (over) |
| The deducts are a little less than the quoted prices. A switch, cable and support are \$8,725 on lines 2, 3 and 14, and the deduct is \$8,350. An office AP, license and drop are \$1,868 on lines 9, 13 and 23, and the deduct is \$1,780. Nothing has been ordered, so it is fair to ask for the full line … |   |   |   |   |   |   |   |
| Possible extra cost, not counted: the quote shows no cables for the router-to-core or controller-to-core links (comment 14). At line 5's \$85 each, eight would be \$680. |   |   |   |   |   |   |   |

**Sheet: PO release**

| Purchase order release by quote line (R-28, form disposition C) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Need-by date March 1, 2027. Latest release = March 1 less the lead time, or January 29, 2027 (quote expiry) if that is earlier. A line released on its latest date arrives on March 1 with no float. "Lines may be released separately at the prices shown" (quote note). |   |   |   |   |   |   |   |   |   |   |   |   |
| Holds: lines touched by a priority 1 comment (required by the form), plus lines 3, 9, 13 and 14, whose quantities drop under the savings comments. Holding those four costs no time and avoids buying items we have asked to delete. |   |   |   |   |   |   |   |   |   |   |   |   |
| PO release |   | 2026-12-21 |   |   |   |   |   |   |   |   |   |   |
| Need by |   | 2027-03-01 |   |   |   |   |   |   |   |   |   |   |
| Quote valid to |   | 2027-01-29 |   |   |   |   |   |   |   |   |   |   |
| Line | Part | Description | Qty | Unit price | Extended | Lead (weeks) | Decision | Arrives if released Dec 21 | Latest by lead time | Latest release | Qty after review | Why |
| 1 | TN-C7024 | Core switch, 24 x 1/10/25G SFP28 + 4 x 100G, dual power supplies | 2 | 21400 | 42800 | 6 | RELEASE | 2027-02-01 | 2027-01-18 | 2027-01-18 | 2 | No open comment. |
| 2 | TN-S4548P | Access switch, 48 x 1/2.5G PoE, 2 x 10G uplink, two 1,100 W supplies | 16 | 7480 | 119680 | 6 | HOLD | 2027-02-01 | 2027-01-18 | 2027-01-18 | 15 | Comment 2 (P1): IDF-4 power supplies, A-03. Comment 12: 15 switches, not 16. |
| 3 | TN-STK-1M | Stacking cable, 1 m | 16 | 95 | 1520 | 6 | HOLD | 2027-02-01 | 2027-01-18 | 2027-01-18 | 15 | Goes with line 2. Comment 12: one cable fewer. |
| 4 | TN-SFP10-LR | 10GBASE-LR optic, single-mode | 24 | 285 | 6840 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 24 | 12 cables, 24 optics. No change. |
| 5 | TN-DAC10-3M | 10G direct-attach cable, MDF access stack to core | 2 | 85 | 170 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 2 | No open comment. |
| 6 | TN-DAC100-1M | 100G direct-attach cable, core peer link | 2 | 240 | 480 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 2 | No open comment. |
| 7 | TN-R2100 | WAN router, 4 x 10G, IPsec | 2 | 9850 | 19700 | 7 | RELEASE | 2027-02-08 | 2027-01-11 | 2027-01-11 | 2 | Router works at any of the circuit speeds. |
| 8 | TN-WC500 | Wireless controller, 250 AP | 2 | 12600 | 25200 | 6 | RELEASE | 2027-02-01 | 2027-01-18 | 2027-01-18 | 2 | No open comment. |
| 9 | TN-A650i | Indoor AP, internal antennas | 22 | 1290 | 28380 | 5 | HOLD | 2027-01-25 | 2027-01-25 | 2027-01-25 | 16 | Comment 13 (P3): 16 office APs, not 22. Held by choice; no priority 1 comment. |
| 10 | TN-A650e | Indoor AP, external antenna ports, with antenna set | 66 | 1465 | 96690 | 6 | HOLD | 2027-02-01 | 2027-01-04 | 2027-01-04 | 54 | Comment 1 (P1): 12 become TN-A670x (A-01, 8 weeks). The date shown is for those 12. The other 54 have until January 18. |
| 11 | TN-ANT-D30 | Narrow-beam antenna kit, dry aisles | 30 | 210 | 6300 | 6 | RELEASE | 2027-02-01 | 2027-01-18 | 2027-01-18 | 30 | Dry aisles only. No change. |
| 12 | TN-A670x | Hardened AP, with antenna set | 5 | 2405 | 12025 | 8 | RELEASE | 2027-02-15 | 2027-01-04 | 2027-01-04 | 5 | Yard APs. 8 weeks, so do not delay. |
| 13 | TN-LIC-AP5 | AP license and support, 5 year | 93 | 310 | 28830 | 1 | HOLD | 2026-12-28 | 2027-02-22 | 2027-01-29 | 87 | Quantity follows line 9: 87 licenses. Held by choice. |
| 14 | TN-SUP5-S45 | Access switch support, 5 year, next business day | 16 | 1150 | 18400 | 1 | HOLD | 2026-12-28 | 2027-02-22 | 2027-01-29 | 15 | Goes with line 2: 15 switches. |
| 15 | TN-SUP5-CORE | Core, router and controller support, 5 year, 4 hour | 1 | 21600 | 21600 | 1 | RELEASE | 2026-12-28 | 2027-02-22 | 2027-01-29 | 1 | Ask when the 5-year term starts. |
| 16 | VR-3000 | Rack UPS, 3,000 VA / 2,700 W | 6 | 2350 | 14100 | 4 | HOLD | 2027-01-18 | 2027-02-01 | 2027-01-29 | 6 | Comment 3 (P1): battery modules at IDF-4 and IDF-5, A-02. |
| 17 | VR-5000 | Rack UPS, 5,000 VA / 4,500 W | 2 | 4380 | 8760 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 2 | MDF UPS. No change. |
| 18 | VR-5000-EBM | Battery module for VR-5000 | 2 | 1480 | 2960 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 2 | MDF UPS. No change. |
| 19 | VR-SNMP | UPS network card | 8 | 265 | 2120 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 8 | 8 UPS units. No change. |
| 20 | RK-42U | Four-post rack, 42U, with PDU | 3 | 1450 | 4350 | 3 | RELEASE | 2027-01-11 | 2027-02-08 | 2027-01-29 | 3 | No open comment. |
| 21 | EN-COND-24 | Conditioned telecom enclosure, 24U, IDF-2 to IDF-5 | 4 | 6900 | 27600 | 9 | HOLD | 2027-02-22 | 2026-12-28 | 2026-12-28 | 4 | Comment 4 (P1): IDF-5 position, A-07 (9 weeks). One week of float. |
| 22 | CB-WALL-12 | Wall cabinet, 12U, IDF-6 | 1 | 1180 | 1180 | 3 | RELEASE | 2027-01-11 | 2027-02-08 | 2027-01-29 | 1 | One switch or two, the cabinet is the same. |
| 23 | CAB-6A-DROP | Category 6A drop, installed, tested and labeled | 549 | 268 | 147132 | 3 | HOLD | 2027-01-11 | 2027-02-08 | 2027-01-29 | 543 | Comment 4 (P1): IDF-5 drop lengths. Comment 13: 6 fewer. Needed by January 11 to be here for the February 1 installation start. |
| 24 | PP-6A-48 | Patch panel, 48 port | 15 | 410 | 6150 | 3 | RELEASE | 2027-01-11 | 2027-02-08 | 2027-01-29 | 15 | 15 panels still needed. |
| 25 | PC-6A | Patch cord, Category 6A | 1098 | 7.5 | 8235 | 3 | RELEASE | 2027-01-11 | 2027-02-08 | 2027-01-29 | 1098 | 12 cords over after comment 13 (\$90). Keep as spares. |
| 26 | FO-OS2-12 | 12-strand OS2 fiber, installed | 10630 | 3.1 | 32953 | 4 | HOLD | 2027-01-18 | 2027-02-01 | 2027-01-29 | TBC | Comment 4 (P1) and comment 7: new lengths for F-5A, F-5B and F-3B. Needed by January 4 to be here for the February 1 installation start. |
| 27 | FO-TERM | Fiber termination and test, per cable, both ends | 12 | 620 | 7440 | 4 | RELEASE | 2027-01-18 | 2027-02-01 | 2027-01-29 | 12 | No open comment. |
| 28 | SP-OUT | Outdoor Ethernet surge protector, light poles | 5 | 145 | 725 | 3 | RELEASE | 2027-01-11 | 2027-02-08 | 2027-01-29 | 5 | No open comment. |
| 29 | SV-APMT | AP mounting, warehouse and yard, with lift | 71 | 185 | 13135 | n/a | RELEASE | n/a | n/a | n/a | 71 | 71 APs either way. |
| 30 | SV-CONF | Staging and configuration | 1 | 38400 | 38400 | n/a | RELEASE | n/a | n/a | n/a | 1 | No staging until the address plan is accepted (comments 9 and 10). |
| 31 | SV-SURV | Predictive design and post-install validation survey | 1 | 16800 | 16800 | n/a | RELEASE | n/a | n/a | n/a | 1 | Includes re-running the freezer and office predictions (comments 1 and 13). |
| 32 | SV-CUT | Cutover and acceptance testing | 1 | 14200 | 14200 | n/a | RELEASE | n/a | n/a | n/a | 1 | No open comment. |
| 33 | SV-PM | Project management | 1 | 24500 | 24500 | n/a | RELEASE | n/a | n/a | n/a | 1 | No open comment. |
| 34 | SV-DOC | As-built drawings and handover | 1 | 6400 | 6400 | n/a | RELEASE | n/a | n/a | n/a | 1 | No open comment. |
|   |   | One-time total |   |   | 805755 |   |   |   |   |   |   |   |
|   |   | Release December 21 |   |   | 290470 |   |   |   |   |   |   |   |
|   |   | Hold, at quoted price |   |   | 515285 |   |   |   |   |   |   |   |
| New items and changes from the adds and deducts tab |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Goes with | Change | Qty |   |   | Lead (weeks) | Decision |   | Latest by lead time | Latest release |   | Why |
| A-01 | Line 10 | TN-A670x in place of TN-A650e, freezer | 12 |   |   | 8 | HOLD |   | 2027-01-04 | 2027-01-04 |   | Comment 1 |
| A-02 | Line 16 | Battery module for VR-3000, IDF-4 and IDF-5 | 2 |   |   | 4 | HOLD |   | 2027-02-01 | 2027-01-29 |   | Comment 3 |
| A-03 | Line 2 | 1,900 W supplies, IDF-4 switches | 4 |   |   | 6 | HOLD |   | 2027-01-18 | 2027-01-18 |   | Comment 2 |
| A-07 | Line 21 | Relocate IDF-5 | 1 |   |   | 9 | HOLD |   | 2026-12-28 | 2026-12-28 |   | Comment 4 |
| A-09 | New | Cellular console server | 1 |   |   | 4 | HOLD |   | 2027-02-01 | 2027-01-29 |   | Comment 6. Can go as soon as Big Maumelle adds it to the quote. |
| Circuits |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Role | Circuit |   |   | Monthly |   | Decision |   |   |   |   | Why |
| C-1 | Primary | Rock River 2 Gbps |   |   | 3480 |   | DO NOT ORDER |   |   |   |   | Comment 11 (P3). Replaced by C-2. |
| C-2 | Primary | Rock River 1 Gbps |   |   | 2150 |   | RELEASE |   |   |   |   | Meets R-16, R-17 and R-20. Ask for the install date with the order. |
| C-3 | Secondary | MidSouth broadband 100/20 |   |   | 329 |   | DO NOT ORDER |   |   |   |   | Comment 5 (P1). Replaced by C-5. |
| C-5 | Secondary | MidSouth dedicated fiber 300/300 |   |   | 1060 |   | HOLD |   |   |   |   | Comment 5 (P1). Needs written confirmation of south-wall entrance, round trip of 25 ms or less, and install date. |
| C-7 | Out of band | Cellular data plan |   |   | 45 |   | HOLD |   |   |   |   | Comment 6 (P1). Goes with A-09. |
| The quote gives no install interval for any circuit, so there is no latest date to calculate. They are not "equipment on site by March 1", but acceptance testing starts April 12 and needs both. Treat C-5 as urgent: new fiber service often takes longer than the equipment. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Right-sizing**

| Where the design provides more than the requirements call for (R-29) |   |   |   |   |   |
|---|---|---|---|---|---|
| Growth allowances in the requirements are already counted in the "need" column. The first three rows are the changes asked for. The rest were checked and left alone, with the reason. |   |   |   |   |   |
| Item | Need, growth included | Design provides | One-time saving | Monthly saving | Decision |
| Primary circuit | 966 Mbps (594 x 1.30 / 0.80) | 2 Gbps, 39% used |   | 1330 | Comment 11: take C-2, 1 Gbps, 77% used. |
| Fleet shop switches (IDF-6) | 26 ports, 560 W PoE. With 20% spare: 33 ports, 672 W | 2 switches, 96 ports. Narrative reason: "the same as the warehouse rooms" | 8350 |   | Comment 12: one switch. 46% of ports spare, 672 W against 740 W on one supply. R-04 covers warehouse zones only. The trade: if that switch fails, shop and yard are down until it is replaced. |
| Office APs | 8 per floor at 25 clients each | 11 per floor, 16 to 18 clients each, 100% coverage | 10680 |   | Comment 13: 8 per floor, if the re-run prediction shows 95% at -67 dBm. |
| MDF UPS | 20 minutes | 2 x VR-5000 with modules, 53 minutes |   |   | Keep. The MDF load is about 3,240 W, so either UPS (4,500 W) can carry it alone. A pair of VR-3000 units (2,700 W) could not. |
| Wireless controllers | 93 APs | 2 x 250 APs |   |   | Keep. The second is the standby. No smaller model is quoted. |
| Warehouse APs | 3 to 9 per zone by client count | 8 to 30 per zone |   |   | Keep. Coverage sets the count: second AP at -70 dBm passes by 1 to 2 points. |
| Fleet shop APs | 1 by client count | 4, at 99.6% coverage |   |   | Keep. 3,500 sq ft per AP, the same as the cold dock. No deduct price given; one AP is worth about \$2,200. |
| Backbone fiber | 4 strands (2 used, half spare) | 12 strands per cable |   |   | Keep. Pulling more later costs far more than the strands. No smaller cable is quoted. |
| Guest subnet | 255 addresses | /23, 510 usable |   |   | Keep. A /24 holds 254 and would be one short. |
| Secondary circuit | 218 Mbps | C-6, 500 Mbps, also on offer |   |   | Not needed. C-5 at 300 Mbps is enough. |
| 5-year support and licenses | Not covered by the requirements | Lines 13 to 15, \$68,830 |   |   | Not scored. A business choice. |

**Sheet: Switch PoE**

| Switch PoE load with one power supply failed (R-08) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rule: connected PoE load x 1.20 must fit within the PoE available with one supply failed. Load is the sum of the S-2 port reservations. Available power is from S-7: 740 W on one 1,100 W supply, 1,440 W on one 1,900 W supply. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: 14 of 16 switches pass. Both IDF-4 switches fail. Narrative 3.2 compares the load with 1,440 W, which is only available while both supplies run. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| After changes: freezer APs go from 27 W to 38 W (comment 1), both IDF-4 switches get two 1,900 W supplies each (comment 2), and one IDF-6 switch is deleted (comment 12). Office AP deletions are left out, so the MDF and IDF-1 figures are on the high side. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin |   | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 1,100 W |   | 740 |   |   |   |   |   |   |   |   |   |   |   |
| 1,900 W |   | 1440 |   |   |   |   |   |   |   |   |   |   |   |
| AP rise | W | 11 |   |   |   |   |   |   |   |   |   |   |   |
| Room | Switch | Ports used | PoE load (W) | Load x 1.20 (W) | Available, one supply (W) | Margin (W) | Passes? | Freezer APs on switch | Load after changes (W) | Load x 1.20 (W) | Available after changes (W) | Margin (W) | Passes? |
| MDF | MDF-SW1 | 38 | 294 | 352.8 | 740 | 387.2 | Yes | 0 | 294 | 352.8 | 740 | 387.2 | Yes |
| MDF | MDF-SW2 | 38 | 307 | 368.4 | 740 | 371.6 | Yes | 0 | 307 | 368.4 | 740 | 371.6 | Yes |
| MDF | MDF-SW3 | 37 | 282 | 338.4 | 740 | 401.6 | Yes | 0 | 282 | 338.4 | 740 | 401.6 | Yes |
| IDF-1 | IDF1-SW1 | 37 | 261 | 313.2 | 740 | 426.8 | Yes | 0 | 261 | 313.2 | 740 | 426.8 | Yes |
| IDF-1 | IDF1-SW2 | 37 | 267 | 320.4 | 740 | 419.6 | Yes | 0 | 267 | 320.4 | 740 | 419.6 | Yes |
| IDF-1 | IDF1-SW3 | 37 | 251 | 301.2 | 740 | 438.8 | Yes | 0 | 251 | 301.2 | 740 | 438.8 | Yes |
| IDF-2 | IDF2-SW1 | 38 | 567.5 | 681 | 740 | 59 | Yes | 0 | 567.5 | 681 | 740 | 59 | Yes |
| IDF-2 | IDF2-SW2 | 37 | 525.5 | 630.6 | 740 | 109.4 | Yes | 0 | 525.5 | 630.6 | 740 | 109.4 | Yes |
| IDF-3 | IDF3-SW1 | 38 | 567.5 | 681 | 740 | 59 | Yes | 0 | 567.5 | 681 | 740 | 59 | Yes |
| IDF-3 | IDF3-SW2 | 37 | 525.5 | 630.6 | 740 | 109.4 | Yes | 0 | 525.5 | 630.6 | 740 | 109.4 | Yes |
| IDF-4 | IDF4-SW1 | 38 | 697.5 | 837 | 740 | -97 | No | 0 | 697.5 | 837 | 1440 | 603 | Yes |
| IDF-4 | IDF4-SW2 | 38 | 695.5 | 834.6 | 740 | -94.6 | No | 0 | 695.5 | 834.6 | 1440 | 605.4 | Yes |
| IDF-5 | IDF5-SW1 | 37 | 541.5 | 649.8 | 740 | 90.2 | Yes | 6 | 607.5 | 729 | 740 | 11 | Yes |
| IDF-5 | IDF5-SW2 | 36 | 541.5 | 649.8 | 740 | 90.2 | Yes | 6 | 607.5 | 729 | 740 | 11 | Yes |
| IDF-6 | IDF6-SW1 | 13 | 289 | 346.8 | 740 | 393.2 | Yes | 0 | 560 | 672 | 740 | 68 | Yes |
| IDF-6 | IDF6-SW2 | 13 | 271 | 325.2 | 740 | 414.8 | Yes | 0 | Deleted |   |   |   |   |
| IDF-5 passes after the freezer AP change, but with only 11 W to spare. Any further PoE device on IDF-5 needs 1,900 W supplies there too (A-03, \$410 each, four supplies, \$1,640). Not priced in this review. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Four supplies are needed at IDF-4, not two: each switch has two supplies, and whichever one is left running must be a 1,900 W unit. Adding a third switch instead (A-04) would cost \$9,610 against \$1,640. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: UPS runtime**

| UPS runtime at full load (R-05) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rule: at least 20 minutes at full load. Full load = base draw of all equipment in the room + connected PoE / 0.90 (S-7 input power formula). Runtime is read from the S-7 table by straight-line interpolation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: 6 of 7 rooms pass as submitted. IDF-4 fails. Schedule S-5 sized every room on base draw only, so its runtimes leave out the PoE load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| After changes: IDF-5 passes today, but the hardened freezer APs (comment 1) take it below 20 minutes, so it needs a battery module as well as IDF-4 (comment 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S-7 runtime table, minutes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load per UPS (W) | VR-3000 | VR-3000 + 1 module | VR-5000 + 1 module |   |   |   |   |   |   |   |   |   |   |   |
| 250 | 120 | - | - |   |   |   |   |   |   |   |   |   |   |   |
| 500 | 66 | 172 | 190 |   |   |   |   |   |   |   |   |   |   |   |
| 750 | 44 | 121 | 124 |   |   |   |   |   |   |   |   |   |   |   |
| 1000 | 33 | 92 | 90 |   |   |   |   |   |   |   |   |   |   |   |
| 1250 | 27 | 74 | 70 |   |   |   |   |   |   |   |   |   |   |   |
| 1500 | 22 | 62 | 57 |   |   |   |   |   |   |   |   |   |   |   |
| 1750 | 17 | 52 | 48 |   |   |   |   |   |   |   |   |   |   |   |
| 2000 | 14 | 44 | 41 |   |   |   |   |   |   |   |   |   |   |   |
| 2250 | 12 | 38 | 35 |   |   |   |   |   |   |   |   |   |   |   |
| 2500 | 10 | 33 | 31 |   |   |   |   |   |   |   |   |   |   |   |
| 2700 | 9 | 30 | 28 |   |   |   |   |   |   |   |   |   |   |   |
| PoE eff. |   | 0.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum | min | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Base draw (W) | PoE load (W) | Full load (W) | UPS qty | Load per UPS (W) | S-5 runtime (min) | Runtime at full load (min) | Passes? | Base after (W) | PoE after (W) | Load per UPS after (W) | Modules after | Runtime after (min) | Passes? |
| MDF | 2260 | 883 | 3241.11 | 2 | 1620.56 | 79 | 52.66 | Yes | 2260 | 883 | 1620.56 | 1 | 52.66 | Yes |
| IDF-1 | 450 | 779 | 1315.56 | 1 | 1315.56 | 77 | 25.6889 | Yes | 450 | 779 | 1315.56 | 0 | 25.6889 | Yes |
| IDF-2 | 300 | 1093 | 1514.44 | 1 | 1514.44 | 109 | 21.7111 | Yes | 300 | 1093 | 1514.44 | 0 | 21.7111 | Yes |
| IDF-3 | 300 | 1093 | 1514.44 | 1 | 1514.44 | 109 | 21.7111 | Yes | 300 | 1093 | 1514.44 | 0 | 21.7111 | Yes |
| IDF-4 | 300 | 1393 | 1847.78 | 1 | 1847.78 | 109 | 15.8267 | No | 300 | 1393 | 1847.78 | 1 | 48.8711 | Yes |
| IDF-5 | 300 | 1083 | 1503.33 | 1 | 1503.33 | 109 | 21.9333 | Yes | 300 | 1215 | 1650 | 1 | 56 | Yes |
| IDF-6 | 300 | 560 | 922.222 | 1 | 922.222 | 109 | 36.4222 | Yes | 150 | 560 | 772.222 | 0 | 43.0222 | Yes |
| IDF-5 | Hardened freezer APs, no module added |   |   |   |   |   |   |   |   |   | 1650 | 0 | 19 | No |
| MDF base draw: 3 access switches x 150 W, 2 cores x 320 W, 2 routers x 110 W, 2 controllers x 95 W, 2 recorders x 380 W (S-5, S-7). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IDF-2 and IDF-3 pass with under 2 minutes to spare. Batteries lose capacity with age, so test their runtime yearly. Any added PoE load there should be checked again. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not covered by the package: whether the conditioning unit in each EN-COND-24 enclosure runs from building power or from the UPS. These figures assume building power. Comment 3 asks Big Maumelle to confirm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rooms and uplinks**

| Spare ports, oversubscription, pathways and strands (R-01, R-02, R-07, R-09, R-10) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-07: at least 20% of access ports unused. R-09: access-to-uplink ratio no worse than 15:1 with one 10G uplink failed, at 1 Gbps per port. R-10: at least half the strands spare. R-02: the two uplinks of each warehouse room (IDF-2 to IDF-5) on separate pathways. |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: R-07, R-09 and R-10 pass in every room. R-02 fails at IDF-3 only, where both cables are in the north tray. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ports and oversubscription |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Switches | Ports (48 each) | Ports used (S-2) | Unused | R-07 passes? | Ratio, both uplinks (n:1) | Ratio, one uplink failed (n:1) | R-09 passes? | Switches after changes | Ports used after | Unused after | Ratio after (n:1) |
| MDF | 3 | 144 | 113 | 0.2153 | Yes | 7.2 | 14.4 | Yes | 3 | 110 | 0.2361 | 14.4 |
| IDF-1 | 3 | 144 | 111 | 0.2292 | Yes | 7.2 | 14.4 | Yes | 3 | 108 | 0.25 | 14.4 |
| IDF-2 | 2 | 96 | 75 | 0.2188 | Yes | 4.8 | 9.6 | Yes | 2 | 75 | 0.2188 | 9.6 |
| IDF-3 | 2 | 96 | 75 | 0.2188 | Yes | 4.8 | 9.6 | Yes | 2 | 75 | 0.2188 | 9.6 |
| IDF-4 | 2 | 96 | 76 | 0.2083 | Yes | 4.8 | 9.6 | Yes | 2 | 76 | 0.2083 | 9.6 |
| IDF-5 | 2 | 96 | 73 | 0.2396 | Yes | 4.8 | 9.6 | Yes | 2 | 73 | 0.2396 | 9.6 |
| IDF-6 | 2 | 96 | 26 | 0.7292 | Yes | 4.8 | 9.6 | Yes | 1 | 26 | 0.4583 | 4.8 |
| After changes: 3 fewer office APs per floor and one IDF-6 switch. |   |   |   |   |   |   |   |   |   |   |   |   |
| Backbone fiber, from S-4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | A cable | A pathway | B cable | B pathway | Separate? | A length (ft) | B length (ft) | R-02 applies? | Strands | Used | Spare | R-10 passes? |
| IDF-1 | F-1A | Riser 1 | F-1B | Riser 2 | Yes | 65 | 80 | Outside rule | 12 | 2 | 0.8333 | Yes |
| IDF-2 | F-2A | North tray | F-2B | South tray | Yes | 545 | 440 | Applies | 12 | 2 | 0.8333 | Yes |
| IDF-3 | F-3A | North tray | F-3B | North tray | No | 825 | 840 | Applies | 12 | 2 | 0.8333 | Yes |
| IDF-4 | F-4A | North tray | F-4B | South tray | Yes | 1115 | 970 | Applies | 12 | 2 | 0.8333 | Yes |
| IDF-5 | F-5A | North tray | F-5B | South tray | Yes | 1415 | 1150 | Applies | 12 | 2 | 0.8333 | Yes |
| IDF-6 | F-6A | North tray, duct bank DB-1 | F-6B | South tray, duct bank DB-1 | Yes | 1645 | 1540 | Outside rule | 12 | 2 | 0.8333 | Yes |
| F-3B by the south tray would be about 720 ft (IDF-2 south cable 440 ft + 280 ft further east), against 840 ft as drawn. |   |   |   |   |   |   |   |   |   |   |   |   |
| IDF-6: the A and B cables share duct bank DB-1 between the buildings. R-02 covers the warehouse rooms inside the warehouse only, so this is not a miss. One dig-up would still cut off the shop and yard. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Copper links**

| Copper permanent link length (R-06) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rule: 295 ft (90 m) or shorter. Length = X run + Y run + 35 ft, the method Big Maumelle states on S-2. We recalculated all 549 drops from the coordinates and every S-2 length matches. |   |   |   |   |   |   |   |   |
| Result: 6 of 549 links are too long, all from IDF-5 to the north end of the freezer. Moving IDF-5 about 75 ft north fixes all six and keeps the cold dock drops within the limit. |   |   |   |   |   |   |   |   |
| Room | Drops | Longest (ft) | Over 295 | Passes? |   |   |   |   |
| MDF | 113 | 130 | 0 | Yes |   |   |   |   |
| IDF-1 | 111 | 123 | 0 | Yes |   |   |   |   |
| IDF-2 | 75 | 289 | 0 | Yes |   |   |   |   |
| IDF-3 | 75 | 289 | 0 | Yes |   |   |   |   |
| IDF-4 | 76 | 277 | 0 | Yes |   |   |   |   |
| IDF-5 | 73 | 360 | 6 | No |   |   |   |   |
| IDF-6 | 26 | 255 | 0 | Yes |   |   |   |   |
| Total | 549 | 360 | 6 |   |   |   |   |   |
| Where can IDF-5 go? (A-07 allows a move of up to 80 ft) |   |   |   |   |   |   |   |   |
| Position | X, Y (ft) | X (ft) | Y (ft) | Move (ft) | Longest link (ft) | Over 295 | Result |   |
| As drawn | 928, 70 | 928 | 70 | 0 | 360 | 6 | No |   |
| North | 928, 130 | 928 | 130 | 60 | 300 | 2 | No |   |
| North | 928, 135 | 928 | 135 | 65 | 295 | 0 | Yes |   |
| North | 928, 140 | 928 | 140 | 70 | 290 | 0 | Yes |   |
| Suggested | 928, 145 | 928 | 145 | 75 | 285 | 0 | Yes |   |
| North, limit | 928, 150 | 928 | 150 | 80 | 280 | 0 | Yes |   |
| Anywhere from Y = 140 to Y = 150 at X = 928 works with some margin. Facilities should confirm the spot above the freezer is clear of refrigeration equipment. You can change the blue figures to test another spot. |   |   |   |   |   |   |   |   |
| Other option checked: a remote hardened switch (A-08) costs \$6,850 against \$4,900 for the move (A-07), and adds another active device in the cold. Serving the long drops from IDF-4 does not work: AP-081 would be 321 ft and camera 01 would be 334 ft. |   |   |   |   |   |   |   |   |
| All 73 IDF-5 drops, longest first |   |   |   |   |   |   |   |   |
| Drop ID | Device | Zone | X (ft) | Y (ft) | As drawn (ft) | Within 295? | At suggested spot (ft) | Within 295? |
| IDF5-CAM-01 | Camera, heated housing | Freezer | 825 | 292 | 360 | No | 285 | Yes |
| IDF5-CAM-02 | Camera, heated housing | Freezer | 1031 | 292 | 360 | No | 285 | Yes |
| IDF5-RFC-01 | Refrigeration controller | Freezer | 850 | 284 | 327 | No | 252 | Yes |
| IDF5-RFC-05 | Refrigeration controller | Freezer | 1006 | 284 | 327 | No | 252 | Yes |
| IDF5-AP-13 | AP (A650e) | Freezer | 844 | 260 | 309 | No | 234 | Yes |
| IDF5-AP-16 | AP (A650e) | Freezer | 1012 | 260 | 309 | No | 234 | Yes |
| IDF5-RFC-02 | Refrigeration controller | Freezer | 888 | 284 | 289 | Yes | 214 | Yes |
| IDF5-RFC-04 | Refrigeration controller | Freezer | 968 | 284 | 289 | Yes | 214 | Yes |
| IDF5-CAM-03 | Camera, heated housing | Freezer | 892 | 280 | 281 | Yes | 206 | Yes |
| IDF5-CAM-04 | Camera, heated housing | Freezer | 964 | 280 | 281 | Yes | 206 | Yes |
| IDF5-AP-14 | AP (A650e) | Freezer | 900 | 260 | 253 | Yes | 178 | Yes |
| IDF5-AP-15 | AP (A650e) | Freezer | 956 | 260 | 253 | Yes | 178 | Yes |
| IDF5-RFC-03 | Refrigeration controller | Freezer | 928 | 284 | 249 | Yes | 174 | Yes |
| IDF5-AP-09 | AP (A650e) | Freezer | 844 | 180 | 229 | Yes | 154 | Yes |
| IDF5-AP-12 | AP (A650e) | Freezer | 1012 | 180 | 229 | Yes | 154 | Yes |
| IDF5-CAM-09 | Camera, heated housing | Freezer | 900 | 210 | 203 | Yes | 128 | Yes |
| IDF5-CAM-10 | Camera, heated housing | Freezer | 956 | 210 | 203 | Yes | 128 | Yes |
| IDF5-TRM-01 | Dock/door terminal | Cold dock | 832 | 4 | 197 | Yes | 272 | Yes |
| IDF5-TRM-08 | Dock/door terminal | Cold dock | 1014 | 4 | 187 | Yes | 262 | Yes |
| IDF5-CAM-07 | Camera, heated housing | Freezer | 860 | 150 | 183 | Yes | 108 | Yes |
| IDF5-CAM-08 | Camera, heated housing | Freezer | 996 | 150 | 183 | Yes | 108 | Yes |
| IDF5-AP-01 | AP (A650e) | Cold dock | 830 | 28 | 175 | Yes | 250 | Yes |
| IDF5-ACS-01 | Door controller | Cold dock | 848 | 11 | 174 | Yes | 249 | Yes |
| IDF5-AP-10 | AP (A650e) | Freezer | 900 | 180 | 173 | Yes | 98 | Yes |
| IDF5-AP-11 | AP (A650e) | Freezer | 956 | 180 | 173 | Yes | 98 | Yes |
| IDF5-TRM-02 | Dock/door terminal | Cold dock | 858 | 4 | 171 | Yes | 246 | Yes |
| IDF5-ACS-02 | Door controller | Cold dock | 1002 | 12 | 167 | Yes | 242 | Yes |
| IDF5-RFC-20 | Refrigeration controller | Freezer | 1018 | 110 | 165 | Yes | 160 | Yes |
| IDF5-CAM-16 | Camera, fixed | Cold dock | 999 | 12 | 164 | Yes | 239 | Yes |
| IDF5-TRM-07 | Dock/door terminal | Cold dock | 988 | 4 | 161 | Yes | 236 | Yes |
| IDF5-AP-04 | AP (A650e) | Cold dock | 1010 | 28 | 159 | Yes | 234 | Yes |
| IDF5-AP-05 | AP (A650e) | Freezer | 844 | 100 | 149 | Yes | 164 | Yes |
| IDF5-AP-08 | AP (A650e) | Freezer | 1012 | 100 | 149 | Yes | 164 | Yes |
| IDF5-TRM-03 | Dock/door terminal | Cold dock | 884 | 4 | 145 | Yes | 220 | Yes |
| IDF5-CAM-05 | Camera, heated housing | Freezer | 822 | 70 | 141 | Yes | 216 | Yes |
| IDF5-CAM-06 | Camera, heated housing | Freezer | 1034 | 70 | 141 | Yes | 216 | Yes |

… (37 more rows in the original file)

**Sheet: Wi-Fi**

| Wi-Fi: clients per AP, coverage, switch loss and temperature (R-04, R-11, R-12, R-15) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-12: clients per AP at peak + 20% must be 25 or fewer. R-11: -67 dBm over 95% of every zone; second AP at -70 dBm over 95% of the warehouse zones. R-15: rated range must cover the zone. R-04: one switch carries no more than half of a warehouse zone's APs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: R-04, R-11 and R-12 pass in every zone. R-15 fails in the freezer: the TN-A650e is rated to -4 F and the freezer runs at -10 F, down to -20 F in pull-down. The yard's 71.3% second-AP figure is not a miss, because R-11 asks for a second AP in the warehouse zones only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capacity and coverage (R-11, R-12) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone | Model | APs (S-3) | Floor area (sq ft) | Sq ft per AP | Peak clients | Peak + 20% | Clients per AP | R-12 passes? | Fewest APs for 25 each | Best AP, -67 dBm | Second AP, -70 dBm | Second AP required? | R-11 passes? |
| Dry | TN-A650e | 30 | 168000 | 5600 | 183 | 219.6 | 7.32 | Yes | 9 | 0.978 | 0.961 | Required | Yes |
| Cooler | TN-A650e | 12 | 62000 | 5166.67 | 70 | 84 | 7 | Yes | 4 | 0.984 | 0.969 | Required | Yes |
| Freezer | TN-A650e | 12 | 54000 | 4500 | 58 | 69.6 | 5.8 | Yes | 3 | 0.981 | 0.964 | Required | Yes |
| Cold dock | TN-A650e | 8 | 28000 | 3500 | 52 | 62.4 | 7.8 | Yes | 3 | 0.99 | 0.972 | Required | Yes |
| Office 1F | TN-A650i | 11 | 11000 | 1000 | 150 | 180 | 16.3636 | Yes | 8 | 1 | 1 | Not required | Yes |
| Office 2F | TN-A650i | 11 | 11000 | 1000 | 160 | 192 | 17.4545 | Yes | 8 | 1 | 1 | Not required | Yes |
| Fleet shop | TN-A650e | 4 | 14000 | 3500 | 18 | 21.6 | 5.4 | Yes | 1 | 0.996 | 0.958 | Not required | Yes |
| Yard | TN-A670x | 5 | 11 acres | 2.2 acres | 12 | 14.4 | 2.88 | Yes | 1 | 0.957 | 0.713 | Not required | Yes |
| "Dry" covers the dry warehouse and dry dock. The warehouse zones have far more APs than client count needs. That is coverage-driven (second AP at 95%, where the predictions pass by 1 to 2 points), so no reduction is asked for there. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Office APs at the smaller count (comment 13) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone |   | APs after | Floor area (sq ft) | Sq ft per AP | Peak clients | Peak + 20% | Clients per AP | R-12 passes? |   |   |   |   |   |
| Office 1F |   | 8 | 11000 | 1375 | 150 | 180 | 22.5 | Yes |   |   |   |   |   |
| Office 2F |   | 8 | 11000 | 1375 | 160 | 192 | 24 | Yes |   |   |   |   |   |
| Eight APs per floor meets the client limit. The coverage prediction has to be re-run at eight to show 95% at -67 dBm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature rating (R-15) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone | Model | Zone low (F) | Zone high (F) | Rated low (F) | Rated high (F) | Covers zone? |   |   |   |   |   |   |   |
| Dry | TN-A650e | 50 | 90 | -4 | 122 | Yes |   |   |   |   |   |   |   |
| Cooler | TN-A650e | 34 | 38 | -4 | 122 | Yes |   |   |   |   |   |   |   |
| Freezer | TN-A650e | -20 | -10 | -4 | 122 | No |   |   |   |   |   |   |   |
| Freezer, changed | TN-A670x | -20 | -10 | -40 | 149 | Yes |   |   |   |   |   |   |   |
| Cold dock | TN-A650e | 38 | 38 | -4 | 122 | Yes |   |   |   |   |   |   |   |
| IDF-4, IDF-5 | EN-COND-24 | -20 | 38 | -20 | 110 | Yes |   |   |   |   |   |   |   |
| The requirements give no figures for the offices ("conditioned"), fleet shop ("heated") or yard ("outdoor"). The models there suit those conditions. S-7 gives no operating range for the switches or the UPS units (comment 18). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| APs per switch in each warehouse zone (R-04) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone | IDF2-SW1 | IDF2-SW2 | IDF3-SW1 | IDF3-SW2 | IDF4-SW1 | IDF4-SW2 | IDF5-SW1 | IDF5-SW2 | Total | Largest share | Passes? |   |   |
| Dry | 8 | 7 | 8 | 7 | 0 | 0 | 0 | 0 | 30 | 0.2667 | Yes |   |   |
| Cooler | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 12 | 0.5 | Yes |   |   |
| Freezer | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 12 | 0.5 | Yes |   |   |
| Cold dock | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 8 | 0.25 | Yes |   |   |

… (5 more sheets in the original file: Channels, WAN, Addressing, Data S-2, Data S-3)
