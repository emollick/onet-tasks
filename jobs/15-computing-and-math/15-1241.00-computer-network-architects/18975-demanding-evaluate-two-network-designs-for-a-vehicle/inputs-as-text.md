# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPR-26-07\_Owner\_Requirements\_RevC.docx

[Open the file](inputs/BPR-26-07_Owner_Requirements_RevC.docx) · Word document, 39 KB

Campus and wide area network replacement, RFP BPR-26-07  
Broward Point RoRo Services, Inc., Jacksonville, Florida  
Revision C, 31 July 2026. Issued to both bidders. Prepared by James Sanders, approved by Gerald Parker.

#### 1. The business

Broward Point RoRo Services receives, stores, processes and ships new vehicles. The terminal has five buildings: Administration (ADM), Gate Complex (GAT), Processing Shops (PRC), Wharf Office (WHF) and Rail Ramp Office (RMP). About 1,900 vehicles a day pass the gate in peak season. The terminal operating system is hosted off site, so a gate lane with no network is a closed lane.

Berth 2 takes pure car and truck carriers, four calls a week on average, 14 hours alongside per call. Berth 1 takes mixed ro-ro and general cargo, two calls a week. Cargo operations run day and night.

From 1 March 2027 we lease East Yard (EYD), across the Back River, for overflow storage. There is no carrier fiber at East Yard and no right to lay any. It is joined to the terminal by radio.

#### 2. Scope

Core, building and East Yard switches, WAN routers, two carrier services, the East Yard radio, copper drops, cabinets, batteries, configuration and five years of support. Firewalls, wireless LAN, servers, cameras and the recorder are by others or exist already.

#### 3. Definitions

| **Term**         | **Meaning**                                                                                                                                                                 |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Class 1          | Operations: gate, OCR, RFID, kiosks, handhelds, terminal operating system, voice.                                                                                           |
| Class 2          | Security video: every camera to the recorder, and the live streams to the port security desk and CBP.                                                                       |
| Class 3          | Office, software services, guest internet.                                                                                                                                  |
| Class 4          | Bulk: photo-survey sets and recorder export. Can be delayed.                                                                                                                |
| Load             | Year 5 busy-hour load in the Endpoint and Traffic Schedule, Rev 3, in the busier direction. Percentages are of the Ethernet layer 2 rate the link actually delivers.        |
| Link             | Every connection on the way from an access switch to the host or carrier that the traffic is for.                                                                           |
| Normal operation | All equipment and circuits up, clear air on the radio.                                                                                                                      |
| Single failure   | Any one cable, duct bank section, optic, switch, supply, router or carrier circuit out of service. East Yard is single-path and is tested only under M-06 to M-08 and M-10. |
| Award figure     | Base bid plus or minus the alternates taken, five-year total.                                                                                                               |

#### 4. Mandatory requirements

| **No.** | **Requirement**                                                                                                                                                                                           |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M-01    | In normal operation no link is loaded above 70% with all four classes.                                                                                                                                    |
| M-02    | After any single failure, class 1 and class 2 are carried in full and take no more than 85% of any link.                                                                                                  |
| M-03    | No single cable cut or duct bank cut separates any of the five terminal buildings from the rest.                                                                                                          |
| M-04    | After any single failure, class 1 traffic resumes in both directions within 2 seconds, without action by staff. Endpoints wired to the failed switch are excepted.                                        |
| M-05    | The two WAN services share no manhole, duct bank or building entrance on the property.                                                                                                                    |
| M-06    | The East Yard link delivers class 1 and class 2 at no more than 85% of its rate for 99.99% of an average year, at this site and in its normal working conditions. Radio equipment failure is not counted. |
| M-07    | With one power supply failed, every switch still powers all its Year 5 endpoints at their IEEE 802.3 class allocation.                                                                                    |
| M-08    | Every building and East Yard runs on battery for 30 minutes at Year 5 load.                                                                                                                               |
| M-09    | Every fiber link is within the IEEE 802.3 limits for its optic and for the fiber it runs on.                                                                                                              |
| M-10    | At Year 5 each building has at least 20% of its access ports spare.                                                                                                                                       |
| M-11    | Hardware support 24 hours, every day, with part and technician on site within 4 hours, for 60 months.                                                                                                     |
| M-12    | In service by Friday 26 February 2027. Award is planned for Monday 12 October 2026.                                                                                                                       |
| M-13    | The award figure is no more than \$730,000. The budget is \$750,000, of which \$20,000 is Owner contingency and is not available for award.                                                               |
| M-14    | Classes 1 and 2 are marked and queued ahead of classes 3 and 4 on every shared link, including the WAN and the radio.                                                                                     |

#### 5. Desirable features

Wanted if the award figure allows, in this order. They do not excuse a missed mandatory requirement.

| **No.** | **Feature**                                                                 |
|---------|-----------------------------------------------------------------------------|
| D-1     | Spares on site: one access switch, one WAN router or edge, one radio unit.  |
| D-2     | East Yard radio keeps working, at a lower rate, with one radio unit failed. |
| D-3     | Core and building links ready to run above 10 Gb/s.                         |

#### 6. Evaluation

A design that misses a mandatory requirement can be awarded only with alternates or written conditions that correct it. Of designs that meet all mandatory requirements, the Owner will award the one with the lowest award figure. Capacity beyond the requirements earns nothing.

#### 7. Revision record

| **Rev** | **Date**     | **Change**                                                    |
|---------|--------------|---------------------------------------------------------------|
| A       | 12 June 2026 | First issue                                                   |
| B       | 2 July 2026  | East Yard added. Spare ports raised from 15% to 20%.          |
| C       | 31 July 2026 | Board budget added. M-04 reduced from 5 seconds to 2 seconds. |

## Bid\_Price\_Forms.xlsx

[Open the file](inputs/Bid_Price_Forms.xlsx) · Excel workbook, 15 KB

**Sheet: Meridian base**

| First Coast Meridian Networks: price form, base bid |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Submitted 4 September 2026, S. Dominguez. US dollars, sales tax excluded (Owner holds an exemption). Valid to 30 October 2026. |   |   |   |   |   |   |
| Section | Part | Description | Qty | Unit | Unit price | Extended |
| Hardware | NX-9324R | Campus core switch, 24x1000BASE-T + 12xSFP+, dual PSU | 2 | ea | 12450 | 24900 |
| Hardware | NX-4448P | Access/ring switch 48x1G PoE++, 4xSFP+, stacking, 2x1100 W 208 V PSU | 14 | ea | 6385 | 89390 |
| Hardware | NX-RT620 | WAN edge router, 2xSFP+ 4x1G, dual PSU | 2 | ea | 10900 | 21800 |
| Hardware | NX-SFP-10G-SR | 10GBASE-SR transceiver | 2 | ea | 215 | 430 |
| Hardware | NX-SFP-10G-LR | 10GBASE-LR transceiver | 12 | ea | 395 | 4740 |
| Hardware | NX-STK-1M | Stacking cable, 1 m | 14 | ea | 95 | 1330 |
| Hardware | UPS-3000RT | UPS 3000 VA / 2700 W, 208 V, rack/tower | 7 | ea | 1985 | 13895 |
| Hardware | UPS-EBM | Extended battery module for UPS-3000RT | 16 | ea | 890 | 14240 |
| Radio | AV-18-2P | 18 GHz licensed radio, 2+0 cross-polar, 80 MHz, with 0.6 m antennas (GAT roof to EYD pole), installed and aligned | 1 | link | 46800 | 46800 |
| Radio | FCC-101 | Frequency coordination, Part 101 filing, 10-yr licence fees | 1 | lot | 3650 | 3650 |
| Services | INS-1 | Rack, stack, label, configure and cut over, 6 buildings | 1 | lot | 67900 | 67900 |
| Services | FIB-1 | Clean, terminate and test existing fiber, patching, 5 spans | 1 | lot | 8950 | 8950 |
| Services | CAT6A-1 | Copper horizontal cabling, new drops (terminated, tested) | 486 | drop | 196 | 95256 |
| Services | CAB-1 | Cabinets, PDUs, grounding and bonding | 9 | ea | 2740 | 24660 |
| Services | PM-1 | Project management, engineering, as-builts, training | 1 | lot | 31600 | 31600 |
| Five-year | LIC-ADV | Advanced software licence, 5-yr term, switches and routers | 18 | ea | 2050 | 36900 |
| Five-year | SUP-4H | Hardware support 24x7, 4-hour on site, 5 yr prepaid | 1 | lot | 54200 | 54200 |
| Five-year | WAN-C1-2G | Seminole Fiber Networks DIA/Ethernet 2 Gb/s, to ADM | 60 | month | 1590 | 95400 |
| Five-year | WAN-C2-2G | Palmetto Gulf Telecom Ethernet 2 Gb/s, to ADM | 60 | month | 1540 | 92400 |
|   |   | One-time subtotal |   |   |   | 449541 |
|   |   | Five-year recurring and term subtotal |   |   |   | 278900 |
|   |   | Base bid, five-year total |   |   |   | 728441 |

**Sheet: Meridian alternates**

| First Coast Meridian Networks: priced alternates |   |   |   |
|---|---|---|---|
| Change to the five-year total. Negative = deduct. Weeks from award to ready for service, run in parallel with the base work. |   |   |   |
| Alt. | Description | Weeks | Change to total, \$ |
| M-1 | WHF-RMP span: 10GBASE-LRM transceivers in place of 10GBASE-SR, existing multimode cable F-04 | 2 | 640 |
| M-2 | WHF-RMP span: 1000BASE-SX transceivers in place of 10GBASE-SR, existing multimode cable F-04; span runs at 1 Gb/s | 2 | -310 |
| M-3 | WHF-RMP span: patch through ADM on spare single-mode strands of F-05 and F-07, 10GBASE-LR | 3 | 2900 |
| M-4 | WHF-RMP span: new 12-strand OS2 cable in spare innerduct of DB-D, 10GBASE-LR | 7 | 24900 |
| M-5 | Deliver Palmetto Gulf circuit to the PRC telecom room by owner duct DB-F; locate RTR-2 at PRC; includes carrier non-recurring charge | 15 | 17600 |
| M-6 | New duct bank and building entrance to ADM from Channel Road for the Palmetto Gulf circuit | 32 | 92000 |
| M-7 | Causeway Wireless 5G in place of the Palmetto Gulf circuit (60 months) | 4 | -68700 |
| M-8 | Seminole circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,280) | 0 | -18600 |
| M-9 | Palmetto Gulf circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,250) | 0 | -17400 |
| M-10 | Palmetto Gulf circuit at 500 Mb/s in place of 2 Gb/s (60 months at 1,010) | 0 | -31800 |
| M-11 | East Yard radio: 1+0 in place of 2+0, same antennas and channel (620 Mb/s maximum) | 0 | -13400 |
| M-12 | NX-4448P: two 1900 W supplies in place of two 1100 W, price per switch | 2 | 2180 |
| M-13 | Recorder attachment: 2x10GBASE-T, one per core switch, in place of 2x1000BASE-T | 1 | 1120 |
| M-14 | Essentials licence in place of Advanced, 18 devices | 0 | -21600 |
| M-15 | Support next business day in place of 24x7 4-hour | 0 | -29500 |
| M-16 | On-site spares kit: one NX-4448P, one NX-RT620, one radio ODU, optics | 6 | 23800 |
| M-17 | Core uplink and ring transceivers and modules at 25 Gb/s in place of 10 Gb/s | 8 | 19700 |
| Alternates may be taken in any combination unless two replace the same item. Base bid ready for service: week 15. |   |   |   |

**Sheet: Tidewater base**

| Tidewater Signal &amp; Data: price form, base bid |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Submitted 4 September 2026, K. Anderson. US dollars, sales tax excluded (Owner holds an exemption). Valid to 30 October 2026. |   |   |   |   |   |   |
| Section | Part | Description | Qty | Unit | Unit price | Extended |
| Hardware | KX-8100 | Campus core switch, 24x10G SFP+ + 8x100G, dual PSU, MLAG pair | 2 | ea | 27900 | 55800 |
| Hardware | KX-100G-LR4 | 100GBASE-LR4 transceiver for core peer-link | 4 | ea | 2350 | 9400 |
| Hardware | KX-3048U | Access switch 48x1G PoE++, 4xSFP+, 2x1900 W 208 V PSU | 14 | ea | 6840 | 95760 |
| Hardware | KX-SDW40 | SD-WAN edge, HA pair member, 4x10G, 1x5G modem slot | 2 | ea | 8950 | 17900 |
| Hardware | KX-SFP-10ER | 10GBASE-ER transceiver, building uplinks (both ends) | 20 | ea | 985 | 19700 |
| Hardware | UPS-3000RT | UPS 3000 VA / 2700 W, 208 V, rack/tower | 7 | ea | 1985 | 13895 |
| Hardware | UPS-EBM | Extended battery module for UPS-3000RT | 16 | ea | 890 | 14240 |
| Radio | MW-80-10G | 80 GHz radio link, 10 Gb/s, 0.6 m antennas (ADM roof to EYD pole), installed and aligned | 1 | link | 27400 | 27400 |
| Radio | FCC-70/80 | 70/80 GHz nationwide licence and link registration | 1 | lot | 450 | 450 |
| Cabling | OS2-24 | New 24-strand OS2 cable, ADM to GAT, PRC, WHF, RMP, one cable per building, pulled in existing owner duct, terminated, tested | 4 | run | 13900 | 55600 |
| Services | INS-1 | Install, configure, migrate and cut over, 6 buildings | 1 | lot | 54900 | 54900 |
| Services | CAT6A-1 | Copper horizontal cabling, new drops (terminated, tested) | 486 | drop | 196 | 95256 |
| Services | CAB-1 | Cabinets, PDUs, grounding and bonding | 9 | ea | 2740 | 24660 |
| Services | PM-1 | Project management, engineering, as-builts, training | 1 | lot | 24600 | 24600 |
| Five-year | LIC-SDW | SD-WAN Plus licence, 5-yr term, per edge | 2 | ea | 12600 | 25200 |
| Five-year | LIC-SW | Switch software subscription, 5-yr term | 16 | ea | 1150 | 18400 |
| Five-year | SUP-4H | Hardware support 24x7, 4-hour on site, 5 yr prepaid | 1 | lot | 56900 | 56900 |
| Five-year | WAN-C1-2G | Seminole Fiber Networks DIA/Ethernet 2 Gb/s, to ADM | 60 | month | 1590 | 95400 |
| Five-year | WAN-5G | Causeway Wireless 5G Business Internet, to ADM | 60 | month | 395 | 23700 |
|   |   | One-time subtotal |   |   |   | 509561 |
|   |   | Five-year recurring and term subtotal |   |   |   | 219600 |
|   |   | Base bid, five-year total |   |   |   | 729161 |

**Sheet: Tidewater alternates**

| Tidewater Signal &amp; Data: priced alternates |   |   |   |
|---|---|---|---|
| Change to the five-year total. Negative = deduct. Weeks from award to ready for service, run in parallel with the base work. |   |   |   |
| Alt. | Description | Weeks | Change to total, \$ |
| T-1 | East Yard 80 GHz link: high-power radio heads, +4 dB transmit power | 8 | 5200 |
| T-2 | East Yard 80 GHz link relocated to the GAT roof | 4 | 4300 |
| T-3 | ADM roof: guyed mast to bring the radio antenna to 40 m above sea level | 14 | 31500 |
| T-4 | East Yard: 18 GHz licensed 1+0 from the ADM roof in place of 80 GHz (620 Mb/s maximum), incl. coordination and filing | 12 | 9600 |
| T-5 | East Yard: 18 GHz licensed 1+0 from the GAT roof in place of 80 GHz (620 Mb/s maximum), incl. coordination and filing | 12 | 11900 |
| T-6 | East Yard: 18 GHz licensed 2+0 from the GAT roof in place of 80 GHz (1,240 Mb/s maximum), incl. coordination and filing | 12 | 25300 |
| T-7 | Second duct bank and second 24-strand cable to each of GAT, PRC, WHF, RMP | 34 | 236000 |
| T-8 | Close an inter-building ring: new OS2 cables GAT-PRC, PRC-WHF, WHF-RMP in owner ducts DB-B, DB-C, DB-D; each building uplinked two ways; G.8032 ring protection | 17 | 63900 |
| T-9 | 10GBASE-LR in place of 10GBASE-ER, 20 transceivers | 0 | -11400 |
| T-10 | 10 dB fixed attenuators on all 10GBASE-ER receivers | 1 | 1150 |
| T-11 | Palmetto Gulf 1 Gb/s circuit to the PRC telecom room by owner duct DB-F in place of 5G (60 months at 1,250 less 395); second edge at PRC; includes carrier non-recurring charge | 15 | 68900 |
| T-12 | 5G plan: Business Max in place of Business Internet (60 months at 520 less 395) | 1 | 7500 |
| T-13 | Seminole circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,280) | 0 | -18600 |
| T-14 | Core peer-link at 2x25 Gb/s in place of 2x100 Gb/s; KX-6100 core in place of KX-8100 | 0 | -26800 |
| T-15 | SD-WAN Standard licence in place of Plus, two edges | 0 | -12400 |
| T-16 | Support next business day in place of 24x7 4-hour | 0 | -30700 |
| T-17 | On-site spares kit: one KX-3048U, one KX-SDW40, one radio head, optics | 6 | 22600 |
| Alternates may be taken in any combination unless two replace the same item. Base bid ready for service: week 17. |   |   |   |

## C-101\_Site\_Plan\_Rev4.pdf

[Open the file](inputs/C-101_Site_Plan_Rev4.pdf) · PDF, 38 KB

```
0
200
400
600
800
1000
Terminal grid east, m
0
200
400
600
800
1000
Terminal grid north, m
BACK RIVER
QUAY LINE
BERTH 1
BERTH 2
TERMINAL ROAD
CHANNEL ROAD
FIRST POINT OF REST
VEHICLE STORAGE
OUTBOUND
STORAGE
RAIL SPUR
DB-A1
DB-A2
DB-B
DB-C
DB-C
DB-D
DB-E1
DB-E2
DB-G
DB-F
MH-1
MH-2
MH-5
MH-7
MH-9
N
ADM
GAT
PRC
WHF
RMP
0
500
1000
1500
2000
2500
3000
3500
4000
−500
−250
0
250
500
750
1000
1250
1500
TERMINAL
EAST YARD (EYD)
BACK RIVER
KEY MAP, terminal grid, m
Mark
Name
East
North
Highest mount, m AMSL
ADM
Administration Building roof
620
240
26
GAT
Gate Complex, canopy tower
410
980
27
PRC
Processing Shops
240
430
14
WHF
Wharf Office
930
330
15
RMP
Rail Ramp Office
760
420
12
EYD
East Yard, light pole 7
3990
640
28
Berth
Length
Design vessel
Top deck, m
Air draft, m
1
230 m
Ro-ro / general cargo, 190 × 32 m
22
38
2
230 m
Pure car and truck carrier, 200 × 36 m
32
46
BUILDING SCHEDULE
BERTH SCHEDULE
NOTES
1. Elevations are metres above mean sea level. Air draft is waterline to top of mast
    at mean high water. Top deck is waterline to top of the enclosed hull.
2. Dashed lines are owner duct banks. See record set OSP-3 for contents.
3. Depths and bollards on C-102. Lighting on E-101.
4. Ground elevation on the terminal 3 m, East Yard 2 m.
5. Berthed vessels lie against the quay line, port or starboard side to.
BROWARD POINT RORO SERVICES, INC.
Broward Point Terminal, Jacksonville, Florida
SITE PLAN: BUILDINGS, BERTHS AND DUCT BANKS
Drawing C-101   Rev 4   18 May 2026
Scale: as gridded. Do not scale from prints.
```

## Carrier\_Quotes\_Aug-Sep\_2026.pdf

[Open the file](inputs/Carrier_Quotes_Aug-Sep_2026.pdf) · PDF, 5 KB

```
--- page 1 of 3 ---
RFP BPR-26-07, carrier quotations as received
Page 1
Seminole Fiber Networks
Service quotation SFN-Q-88140, 27 August 2026
For: Broward Point RoRo Services, Inc. Copy to bidders under RFP BPR-26-07
Dedicated Ethernet with BGP, 60-month term
Monthly
1 Gb/s, 1000BASE-LX handoff
$1,280
2 Gb/s, 10GBASE-LR handoff
$1,590
Delivery point. ADM telecom room. Non-recurring charge waived on a 60-month term. Interval 45 days.
Route. We are already in the building. Our cable leaves handhole SF-2207 on Terminal Road, enters Owner
manhole MH-1 and follows the Owner duct past the gate to ADM. The new service uses spare strands in that
cable.
Handoff. Our Ethernet network terminating unit is in the ADM telecom room. The customer port stays up on local
power whether or not the upstream path is in service.
Routing. Private or public AS. Keepalive and hold timers no lower than 10 and 30 seconds. BFD on request at no
charge, 300 ms by 3. Prefixes /24 or shorter.
Service level. 99.95% monthly. Symmetric and unmetered.

--- page 2 of 3 ---
RFP BPR-26-07, carrier quotations as received
Page 2
Palmetto Gulf Telecom
Quote PG-26-30517-B, September 1, 2026
Peter Fisher, Enterprise Accounts
Ethernet Internet / private interconnect, BGP, 60 months
Monthly
500 Mb/s, 1000BASE-LX handoff
$1,010
1 Gb/s, 1000BASE-LX handoff
$1,250
2 Gb/s, 10GBASE-LR handoff
$1,540
How we get to you. For the ADM address we build 40 feet from our Terminal Road handhole PG-118 into your
MH-1, then pull a 12-strand cable through your spare innerduct to the Administration Building. No excavation on
your property and no charge to you. Interval 60 days.
If you would rather have us at the Processing Shops, we come from HH-44 on Channel Road into your MH-9 and
your conduit to the shop telecom room. That build needs a county right-of-way permit. Allow 14 weeks.
Construction is quoted through your contractor. The monthly rate is the same.
Technical. Symmetric. Network terminating equipment on your premises, customer port remains up if our
upstream fails. BGP timers 10/30 minimum. BFD supported, 300 ms x 3, ask for it on the order. We buy no loops
from other carriers in this ring. HH-44 and PG-118 are fed from opposite sides of our metro ring.

--- page 3 of 3 ---
RFP BPR-26-07, carrier quotations as received
Page 3
Causeway Wireless Business
5G Business Internet, offer 7731-JAX, 28 August 2026
Plan
Monthly, 60-month price lock
Typical download at this
address
Typical upload at this
address
Business Internet 400
$395
260 to 400 Mb/s
25 to 45 Mb/s
Business Max
$520
500 to 900 Mb/s
45 to 80 Mb/s
Outdoor antenna included. One static address. Speeds vary with sector load and weather and are not guaranteed.
Best-effort service. Streaming video may be managed during congestion. No BGP or BFD on this product.
Available in 10 business days. No construction.
```

## Endpoint\_Traffic\_Schedule\_Rev3.xlsx

[Open the file](inputs/Endpoint_Traffic_Schedule_Rev3.xlsx) · Excel workbook, 14 KB

**Sheet: Endpoint types**

| Broward Point RoRo Services: endpoint and traffic schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| BPR-IT-014 Rev 3, 24 August 2026, J. Sanders. Owner data for both bidders. |   |   |   |   |   |
| Type | Description | Traffic class | Busy-hour rate per unit, Mb/s | Power at the switch | Sends to |
| CAM-F | Fixed 4K camera (H.265) | Class 2 | 8 | 802.3af Class 3 | Recorder, ADM |
| CAM-Z | PTZ camera, IR illuminator | Class 2 | 10 | 802.3bt Class 6 | Recorder, ADM |
| OCR | Plate/VIN OCR camera head | Class 1 | 24 | 802.3at Class 4 | Application hosts, ADM |
| RDR | RFID portal reader | Class 1 | 0.5 | 802.3at Class 4 | Application hosts, ADM |
| KSK | Driver kiosk | Class 1 | 2 | local 120 V | Application hosts, ADM |
| AP | Wi-Fi access point (Owner-furnished), handheld traffic | Class 1 | 4 | 802.3bt Class 5 | Application hosts, ADM |
| PHN | IP phone (G.711) | Class 1 | 0.1 | 802.3af Class 2 | Application hosts, ADM |
| WKS | Workstation | Class 3 | 2 | none | WAN |
| PHS | Vehicle photo-survey station | Class 4 | 15 | local 120 V | Image cache, ADM |
| Rates are Ethernet layer 2, headers included, in the busier direction (toward ADM). They are sustained busy-hour figures and all units run at once. |   |   |   |   |   |
| Class 1 operational; Class 2 security video; Class 3 office and internet; Class 4 bulk. See the Owner Requirements, section 3. |   |   |   |   |   |
| Bidders size PoE by the class allocation at the switch port, not by the measured draw. |   |   |   |   |   |
| Wireless LAN is under a separate contract. Access points are Owner-furnished, cabled to the switches in this contract. |   |   |   |   |   |

**Sheet: Counts Year 1**

| Wired endpoint counts by building, Year 1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Year 1 = 2027. Year 5 = 2031. One switch port each. |   |   |   |   |   |   |   |   |   |   |   |
| Building | Name | CAM-F | CAM-Z | OCR | RDR | KSK | AP | PHN | WKS | PHS | Total ports |
| ADM | Administration Building | 18 | 2 | 0 | 0 | 0 | 8 | 34 | 30 | 0 | 92 |
| GAT | Gate Complex | 16 | 8 | 8 | 6 | 6 | 4 | 8 | 5 | 0 | 61 |
| PRC | Processing Shops | 24 | 2 | 0 | 4 | 0 | 10 | 20 | 22 | 7 | 89 |
| WHF | Wharf Office | 20 | 6 | 0 | 4 | 0 | 6 | 5 | 5 | 2 | 48 |
| RMP | Rail Ramp Office | 14 | 3 | 2 | 6 | 0 | 5 | 6 | 6 | 0 | 42 |
| EYD | East Yard (off-terminal) | 16 | 4 | 0 | 4 | 2 | 6 | 3 | 4 | 2 | 41 |
| Total |   | 108 | 25 | 10 | 24 | 8 | 39 | 76 | 72 | 11 | 373 |

**Sheet: Counts Year 5**

| Wired endpoint counts by building, Year 5 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Year 1 = 2027. Year 5 = 2031. One switch port each. |   |   |   |   |   |   |   |   |   |   |   |
| Building | Name | CAM-F | CAM-Z | OCR | RDR | KSK | AP | PHN | WKS | PHS | Total ports |
| ADM | Administration Building | 22 | 2 | 0 | 0 | 0 | 10 | 40 | 36 | 0 | 110 |
| GAT | Gate Complex | 20 | 10 | 10 | 8 | 8 | 5 | 10 | 5 | 0 | 76 |
| PRC | Processing Shops | 30 | 2 | 0 | 4 | 0 | 12 | 24 | 26 | 10 | 108 |
| WHF | Wharf Office | 26 | 8 | 0 | 6 | 0 | 8 | 6 | 6 | 2 | 62 |
| RMP | Rail Ramp Office | 18 | 4 | 4 | 8 | 0 | 6 | 8 | 8 | 0 | 56 |
| EYD | East Yard (off-terminal) | 28 | 8 | 0 | 6 | 4 | 10 | 4 | 6 | 3 | 69 |
| Total |   | 144 | 34 | 14 | 32 | 12 | 51 | 92 | 87 | 15 | 481 |

**Sheet: WAN flows**

| Busy-hour WAN flows, Mb/s (Ethernet layer 2) |   |   |   |   |   |
|---|---|---|---|---|---|
| Outbound = terminal to carrier. All flows coincide in the 14:00 to 17:00 busy period. |   |   |   |   |   |
| Flow | Traffic class | Year 1 out | Year 1 in | Year 5 out | Year 5 in |
| TOS transactions and gate release messages | Class 1 | 38 | 52 | 62 | 84 |
| OCR / VIN image sets to hosted TOS | Class 1 | 118 | 4 | 176 | 6 |
| Voice trunks (SIP) | Class 1 | 6 | 6 | 10 | 10 |
| Live camera streams to port security desk and CBP (24 streams at 8.0) | Class 2 | 128 | 0 | 192 | 0 |
| Office, SaaS and guest internet | Class 3 | 34 | 190 | 60 | 310 |
| Photo-survey sets to OEM portals | Class 4 | 160 | 0 | 250 | 0 |
| Recorder export to cloud archive | Class 4 | 80 | 0 | 130 | 0 |
| The terminal operating system (TOS) is hosted off site. Nothing at the gate releases without it. |   |   |   |   |   |
| Camera streams to the port security desk and CBP are a condition of the facility security plan. |   |   |   |   |   |
| Photo sets are queued by the image cache and can wait. The recorder export can also wait. |   |   |   |   |   |

**Sheet: ADM hosts**

| Owner-furnished hosts in the ADM server room |   |   |   |
|---|---|---|---|
| Existing unless noted |   |   |   |
| Host | Purpose | Network ports on the host | Note |
| NVR cluster | Records every camera on the terminal and East Yard, continuous | 2 x 10GBASE-T (also links at 1000BASE-T) | Delivered July 2026. Presents as one logical host. |
| APP-1 / APP-2 | Gate application, OCR matching | 2 x 10GBASE-T each | Active pair |
| IMG-1 | Photo-survey image cache | 2 x 10GBASE-T | Holds 72 h of sets |
| PBX-1 | IP telephone system | 2 x 1000BASE-T |   |

## Meridian\_Configs\_FCM-2231.txt

[Open the file](inputs/Meridian_Configs_FCM-2231.txt) · text, 15 KB

```
! First Coast Meridian Networks   FCM-2231   proposed configurations, Rev 1, 3 Sep 2026
! Extract for design review: RTR-1, RTR-2, CORE stack, GAT stack, RMP stack.
! PRC and WHF follow the GAT and RMP pattern. AAA, SNMP and banner lines left out.
! Address plan 10.40.0.0/13. Carrier addresses are placeholders until order.

!========================================================================
! RTR-1  NX-RT620  ADM
!========================================================================
hostname BPR-ADM-RTR1
license level advanced
!
class-map match-any CM-C1
 match dscp ef af41
class-map match-any CM-C2
 match dscp af31
class-map match-any CM-C4
 match dscp cs1
policy-map PM-UPLINK
 class CM-C1
  priority percent 35
 class CM-C2
  bandwidth percent 30
 class CM-C4
  bandwidth percent 5
  random-detect dscp-based
 class class-default
  bandwidth percent 20
!
interface Loopback0
 ip address 10.40.255.11 255.255.255.255
 ip ospf 10 area 0
!
interface TenGigabitEthernet0/0/0
 description LAN to CORE-A Te1/1/5
 ip address 10.40.254.21 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 service-policy output PM-UPLINK
!
interface TenGigabitEthernet0/0/1
 description Seminole Fiber Networks 2G handoff, NTU in ADM telecom room
 bandwidth 2000000
 ip address 198.51.100.2 255.255.255.252
 service-policy output PM-WAN-2G
!
policy-map PM-WAN-2G
 class class-default
  shape average 2000000000
  service-policy PM-UPLINK
!
router ospf 10
 router-id 10.40.255.11
 timers throttle spf 50 100 5000
 passive-interface default
 no passive-interface TenGigabitEthernet0/0/0
 default-information originate metric 10 metric-type 1
!
router bgp 64620
 bgp router-id 10.40.255.11
 bgp log-neighbor-changes
 neighbor 198.51.100.1 remote-as 64701
 neighbor 198.51.100.1 description Seminole Fiber Networks
 neighbor 198.51.100.1 password 7 <removed>
 !
 address-family ipv4
  network 192.0.2.0 mask 255.255.255.0
  neighbor 198.51.100.1 activate
  neighbor 198.51.100.1 soft-reconfiguration inbound
  neighbor 198.51.100.1 prefix-list PL-DEFAULT-IN in
  neighbor 198.51.100.1 prefix-list PL-BPR-OUT out
 exit-address-family
!
ip prefix-list PL-DEFAULT-IN seq 5 permit 0.0.0.0/0
ip prefix-list PL-BPR-OUT seq 5 permit 192.0.2.0/24
!
ip route 0.0.0.0 0.0.0.0 198.51.100.1
ip route 192.0.2.0 255.255.255.0 10.40.255.1
!
ntp server 10.40.20.10
logging host 10.40.20.15
end

!========================================================================
! RTR-2  NX-RT620  ADM
!========================================================================
hostname BPR-ADM-RTR2
license level advanced
!
class-map match-any CM-C1
 match dscp ef af41
class-map match-any CM-C2
 match dscp af31
class-map match-any CM-C4
 match dscp cs1
policy-map PM-UPLINK
 class CM-C1
  priority percent 35
 class CM-C2
  bandwidth percent 30
 class CM-C4
  bandwidth percent 5
  random-detect dscp-based
 class class-default
  bandwidth percent 20
!
interface Loopback0
 ip address 10.40.255.12 255.255.255.255
 ip ospf 10 area 0
!
interface TenGigabitEthernet0/0/0
 description LAN to CORE-B Te2/1/5
 ip address 10.40.254.23 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 service-policy output PM-UPLINK
!
interface TenGigabitEthernet0/0/1
 description Palmetto Gulf Telecom 2G handoff, NTU in ADM telecom room
 bandwidth 2000000
 ip address 203.0.113.2 255.255.255.252
 service-policy output PM-WAN-2G
!
policy-map PM-WAN-2G
 class class-default
  shape average 2000000000
  service-policy PM-UPLINK
!
router ospf 10
 router-id 10.40.255.12
 timers throttle spf 50 100 5000
 passive-interface default
 no passive-interface TenGigabitEthernet0/0/0
 default-information originate metric 100 metric-type 1
!
router bgp 64620
 bgp router-id 10.40.255.12
 bgp log-neighbor-changes
 neighbor 203.0.113.1 remote-as 64822
 neighbor 203.0.113.1 description Palmetto Gulf Telecom
 neighbor 203.0.113.1 password 7 <removed>
 !
 address-family ipv4
  network 192.0.2.0 mask 255.255.255.0
  neighbor 203.0.113.1 activate
  neighbor 203.0.113.1 soft-reconfiguration inbound
  neighbor 203.0.113.1 prefix-list PL-DEFAULT-IN in
  neighbor 203.0.113.1 route-map RM-PREPEND out
  neighbor 203.0.113.1 prefix-list PL-BPR-OUT out
 exit-address-family
!
ip prefix-list PL-DEFAULT-IN seq 5 permit 0.0.0.0/0
ip prefix-list PL-BPR-OUT seq 5 permit 192.0.2.0/24
route-map RM-PREPEND permit 10
 set as-path prepend 64620 64620 64620
!
ip route 0.0.0.0 0.0.0.0 203.0.113.1
ip route 192.0.2.0 255.255.255.0 10.40.255.1
!
ntp server 10.40.20.10
logging host 10.40.20.15
end

!========================================================================
! CORE-A / CORE-B virtual stack  2 x NX-9324R  ADM
!========================================================================
hostname BPR-ADM-CORE
license level advanced
stack-member 1 priority 15
stack-member 2 priority 10
stack-mac persistent timer 0
!
class-map match-any CM-C1
 match dscp ef af41
class-map match-any CM-C2
 match dscp af31
class-map match-any CM-C4
 match dscp cs1
policy-map PM-UPLINK
 class CM-C1
  priority percent 35
 class CM-C2
  bandwidth percent 30
 class CM-C4
  bandwidth percent 5
  random-detect dscp-based
 class class-default
  bandwidth percent 20
!
interface Loopback0
 ip address 10.40.255.1 255.255.255.255
 ip ospf 10 area 0
!
interface TenGigabitEthernet1/1/1
 description RING to GAT-SW1, cable F-01
 no switchport
 mtu 9100
 ip address 10.40.254.0 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface TenGigabitEthernet2/1/1
 description RING to RMP-SW2, cable F-05
 no switchport
 mtu 9100
 ip address 10.40.254.9 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface range TenGigabitEthernet1/1/3 , TenGigabitEthernet2/1/3
 description ADM access stack, 10GBASE-LR riser
 switchport mode trunk
 channel-group 10 mode active
!
interface TenGigabitEthernet1/1/5
 description RTR-1
 no switchport
 ip address 10.40.254.20 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
!
interface TenGigabitEthernet2/1/5
 description RTR-2
 no switchport
 ip address 10.40.254.22 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
!
interface range TenGigabitEthernet1/1/7 , TenGigabitEthernet2/1/7
 description APP-1
 switchport access vlan 20
 channel-group 21 mode active
!
interface range TenGigabitEthernet1/1/8 , TenGigabitEthernet2/1/8
 description APP-2
 switchport access vlan 20
 channel-group 22 mode active
!
interface range TenGigabitEthernet1/1/9 , TenGigabitEthernet2/1/9
 description IMG-1
 switchport access vlan 25
 channel-group 23 mode active
!
interface range GigabitEthernet1/0/11 , GigabitEthernet2/0/11
 description NVR cluster
 switchport access vlan 30
 channel-group 20 mode active
 spanning-tree portfast
!
interface range GigabitEthernet1/0/13 , GigabitEthernet2/0/13
 description PBX-1
 switchport access vlan 35
 channel-group 24 mode active
!
interface Port-channel20
 description NVR cluster LACP
 switchport access vlan 30
 load-balance src-dst-ip-port
!
interface Vlan20
 description application hosts
 ip address 10.40.20.1 255.255.255.0
 ip ospf 10 area 0
!
interface Vlan25
 description image cache
 ip address 10.40.25.1 255.255.255.0
 ip ospf 10 area 0
!
interface Vlan30
 description recorder
 ip address 10.40.30.1 255.255.255.0
 ip ospf 10 area 0
!
interface Vlan35
 description voice servers
 ip address 10.40.35.1 255.255.255.0
 ip ospf 10 area 0
!
interface Vlan110
 description ADM cameras
 ip address 10.40.110.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan120
 description ADM gate and yard devices
 ip address 10.40.120.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan130
 description ADM voice
 ip address 10.40.130.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan140
 description ADM office
 ip address 10.40.140.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan160
 description ADM access points
 ip address 10.40.160.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
router ospf 10
 router-id 10.40.255.1
 timers throttle spf 50 100 5000
 timers throttle lsa 0 50 5000
 passive-interface default
 no passive-interface TenGigabitEthernet1/1/1
 no passive-interface TenGigabitEthernet2/1/1
 no passive-interface TenGigabitEthernet1/1/5
 no passive-interface TenGigabitEthernet2/1/5
!
end

!========================================================================
! GAT stack  2 x NX-4448P
!========================================================================
hostname BPR-GAT-STK
license level advanced
power supply mode combined
!
class-map match-any CM-C1
 match dscp ef af41
class-map match-any CM-C2
 match dscp af31
class-map match-any CM-C4
 match dscp cs1
policy-map PM-UPLINK
 class CM-C1
  priority percent 35
 class CM-C2
  bandwidth percent 30
 class CM-C4
  bandwidth percent 5
  random-detect dscp-based
 class class-default
  bandwidth percent 20
!
interface Loopback0
 ip address 10.41.255.1 255.255.255.255
 ip ospf 10 area 0
!
interface TenGigabitEthernet1/1/1
 description RING to CORE-A, cable F-01
 no switchport
 mtu 9100
 ip address 10.40.254.1 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface TenGigabitEthernet2/1/1
 description RING to PRC-SW1, cable F-02
 no switchport
 mtu 9100
 ip address 10.40.254.2 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface TenGigabitEthernet1/1/4
 description EYD radio, GAT tower ODU
 no switchport
 mtu 9100
 ip address 10.40.254.30 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 service-policy output PM-UPLINK
!
interface range GigabitEthernet1/0/1-10
 description gate PTZ cameras
 switchport access vlan 110
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C2
 spanning-tree portfast
!
interface range GigabitEthernet1/0/11-20
 description OCR heads, lanes 1 to 10
 switchport access vlan 120
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C1
 spanning-tree portfast
!
interface range GigabitEthernet1/0/21-28
 description RFID readers
 switchport access vlan 120
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C1
 spanning-tree portfast
!
interface range GigabitEthernet1/0/29-36
 description kiosks
 switchport access vlan 120
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C1
 spanning-tree portfast
!
interface range GigabitEthernet2/0/1-20
 description fixed cameras
 switchport access vlan 110
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C2
 spanning-tree portfast
!
interface range GigabitEthernet2/0/21-25
 description access points
 switchport access vlan 160
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C1
 spanning-tree portfast
!
interface range GigabitEthernet2/0/26-35
 description phones
 switchport access vlan 130
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C1
 spanning-tree portfast
!
interface range GigabitEthernet2/0/36-40
 description office
 switchport access vlan 140
 switchport mode access
 power inline auto max 60000
 service-policy input PM-MARK-C3
 spanning-tree portfast
!
interface Vlan110
 description GAT cameras
 ip address 10.41.110.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan120
 description GAT gate and yard devices
 ip address 10.41.120.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan130
 description GAT voice
 ip address 10.41.130.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan140
 description GAT office
 ip address 10.41.140.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan150
 description GAT photo stations
 ip address 10.41.150.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan160
 description GAT access points
 ip address 10.41.160.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
router ospf 10
 router-id 10.41.255.1
 timers throttle spf 50 100 5000
 timers throttle lsa 0 50 5000
 passive-interface default
 no passive-interface TenGigabitEthernet1/1/1
 no passive-interface TenGigabitEthernet2/1/1
 no passive-interface TenGigabitEthernet1/1/4
!
end

!========================================================================
! RMP stack  2 x NX-4448P
!========================================================================
hostname BPR-RMP-STK
license level advanced
power supply mode combined
!
class-map match-any CM-C1
 match dscp ef af41
class-map match-any CM-C2
 match dscp af31
class-map match-any CM-C4
 match dscp cs1
policy-map PM-UPLINK
 class CM-C1
  priority percent 35
 class CM-C2
  bandwidth percent 30
 class CM-C4
  bandwidth percent 5
  random-detect dscp-based
 class class-default
  bandwidth percent 20
!
interface Loopback0
 ip address 10.44.255.1 255.255.255.255
 ip ospf 10 area 0
!
interface TenGigabitEthernet1/1/1
 description RING to WHF-SW2, cable F-04, 10GBASE-SR
 no switchport
 mtu 9100
 ip address 10.40.254.7 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface TenGigabitEthernet2/1/1
 description RING to CORE-B, cable F-05
 no switchport
 mtu 9100
 ip address 10.40.254.8 255.255.255.254
 ip ospf network point-to-point
 ip ospf 10 area 0
 carrier-delay msec 0
 service-policy output PM-UPLINK
 no shutdown
!
interface Vlan110
 description RMP cameras
 ip address 10.44.110.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan120
 description RMP gate and yard devices
 ip address 10.44.120.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan130
 description RMP voice
 ip address 10.44.130.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan140
 description RMP office
 ip address 10.44.140.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan150
 description RMP photo stations
 ip address 10.44.150.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
interface Vlan160
 description RMP access points
 ip address 10.44.160.1 255.255.255.0
 ip helper-address 10.40.20.10
 ip ospf 10 area 0
!
router ospf 10
 router-id 10.44.255.1
 timers throttle spf 50 100 5000
 timers throttle lsa 0 50 5000
 passive-interface default
 no passive-interface TenGigabitEthernet1/1/1
 no passive-interface TenGigabitEthernet2/1/1
!
end
```

## Meridian\_Design\_Submission\_FCM-2231.pdf

[Open the file](inputs/Meridian_Design_Submission_FCM-2231.pdf) · PDF, 90 KB

```
--- page 1 of 5 ---
First Coast Meridian Networks, FCM-2231 Rev 1, RFP BPR-26-07
Page 1
First Coast Meridian Networks
Design submission for Broward Point RoRo Services, Inc. Campus and wide area network replacement, RFP
BPR-26-07
Submitted 4 September 2026 by Samir Dominguez, Design Manager. Submission FCM-2231 Rev 1
1. Summary
Meridian offers a 10 Gb/s routed fiber ring around the five terminal buildings, a licensed 18 GHz radio to East Yard,
and two 2 Gb/s carrier circuits on two routers. We reuse the Owner's existing fiber wherever we can. That holds
down cost and excavation and lets us finish in 15 weeks.
2. Topology
Each building has a stack of NX-4448P switches running layer 3. One ring port is on switch 1 and the other on
switch 2, so a stack member can fail without opening the ring. The core is two NX-9324R switches in a virtual
stack at ADM. The ring closes ADM, GAT, PRC, WHF, RMP, ADM.
Ring span
Cable
Optic at both ends
Speed
ADM-GAT
F-01
10GBASE-LR
10 Gb/s
GAT-PRC
F-02
10GBASE-LR
10 Gb/s
PRC-WHF
F-03
10GBASE-LR
10 Gb/s
WHF-RMP
F-04
10GBASE-SR
10 Gb/s
RMP-ADM
F-05
10GBASE-LR
10 Gb/s
ADM access switches connect to the core with 10GBASE-LR over the in-building single-mode riser. Servers and
recorder connect to the core with one link to each core switch.
3. Wide area network
Two carriers, Seminole Fiber Networks and Palmetto Gulf Telecom, each deliver 2 Gb/s to the ADM telecom room.
RTR-1 serves Seminole and is preferred. RTR-2 serves Palmetto Gulf and stands by. Two carriers, two circuits
and two routers give full path diversity. Both circuits exchange routes by BGP. OSPF carries the default route into
the ring.

--- page 2 of 5 ---
First Coast Meridian Networks, FCM-2231 Rev 1, RFP BPR-26-07
Page 2
4. Resilience
Ring spans are point-to-point fiber between routed ports. A cut is seen as loss of light and OSPF converges in well
under one second. The WAN pair fails over automatically by BGP and OSPF. The routers and switches support
BFD under the Advanced licence, which is included.
5. East Yard radio
18 GHz licensed link, GAT canopy tower to light pole 7, two cross-polar carriers (2+0), 80 MHz channel, 1,240
Mb/s in clear air. Adaptive modulation lowers the rate in rain without dropping the link. The radio keeps DSCP
order in eight queues. See path calculation FCM-2231-P1.
6. Quality of service
Endpoints are marked at the access port: class 1 EF or AF41, class 2 AF31, class 3 default, class 4 CS1. Class 1
has a priority queue with a 35% limit on every uplink and WAN port. Class 2 is guaranteed 30%, class 3 20%.
Class 4 takes the remainder and drops first.
7. Switch schedule at Year 5
Switch
Connected endpoints
Ports
used
Ports
spare
PoE available
ADM-SW1
22 fixed camera, 2 PTZ
24
24
1,600 W
ADM-SW2
5 AP, 20 phone, 18 PC
43
5
1,600 W
ADM-SW3
5 AP, 20 phone, 18 PC
43
5
1,600 W
GAT-SW1
10 PTZ, 10 OCR head, 8 RFID, 8 kiosk
36
12
1,600 W
GAT-SW2
20 fixed camera, 5 AP, 10 phone, 5 PC
40
8
1,600 W
PRC-SW1
10 fixed camera, 1 PTZ, 2 RFID, 4 AP, 8 phone, 8 PC, 3 photo stn
36
12
1,600 W
PRC-SW2
10 fixed camera, 1 PTZ, 2 RFID, 4 AP, 8 phone, 9 PC, 3 photo stn
37
11
1,600 W
PRC-SW3
10 fixed camera, 4 AP, 8 phone, 9 PC, 4 photo stn
35
13
1,600 W
WHF-SW1
13 fixed camera, 4 PTZ, 3 RFID, 4 AP, 3 phone, 3 PC, 1 photo stn
31
17
1,600 W
WHF-SW2
13 fixed camera, 4 PTZ, 3 RFID, 4 AP, 3 phone, 3 PC, 1 photo stn
31
17
1,600 W
RMP-SW1
9 fixed camera, 2 PTZ, 2 OCR head, 4 RFID, 3 AP, 4 phone, 4 PC
28
20
1,600 W
RMP-SW2
9 fixed camera, 2 PTZ, 2 OCR head, 4 RFID, 3 AP, 4 phone, 4 PC
28
20
1,600 W
EYD-SW1
14 fixed camera, 4 PTZ, 3 RFID, 2 kiosk, 5 AP, 2 phone, 3 PC, 2 photo
stn
35
13
1,600 W
EYD-SW2
14 fixed camera, 4 PTZ, 3 RFID, 2 kiosk, 5 AP, 2 phone, 3 PC, 1 photo
stn
34
14
1,600 W
NX-4448P data
2 supplies installed, both working
1 supply working
PoE available, 2 x 1100 W supplies
1,600 W
800 W
PoE available, 2 x 1900 W supplies
2,880 W (port limit 48 x 60 W)
1,520 W
Supply input
200 to 240 V
200 to 240 V
Base draw without PoE
120 W
120 W

--- page 3 of 5 ---
First Coast Meridian Networks, FCM-2231 Rev 1, RFP BPR-26-07
Page 3
8. Battery backup
Building
UPS
EBM per UPS
PoE at class
maximum, W
Switches at 120
W
Other load, W
Load per UPS after
92% efficiency, W
ADM
2
2
1189
3
840
1,298
GAT
1
3
1743
2
110
2,275
PRC
1
2
1410
3
0
1,924
WHF
1
2
1462
2
0
1,850
RMP
1
2
1203
2
0
1,569
EYD
1
3
1569
2
110
2,086
UPS-3000RT (208 V, 2,700 W) runtime, minutes
1,000 W
1,500 W
2,000 W
2,500 W
None
11
6
4
3
1 EBM
38
24
17
12
2 EBM
68
45
33
25
3 EBM
98
66
48
37
9. Software licences
Function
Essentials
Advanced
Static routes, OSPF, BGP, VRRP, object tracking
Yes
Yes
BFD for OSPF, BGP and static routes
No
Yes
Class-based QoS
Yes
Yes
Policy-based routing, unequal WAN load sharing
No
Yes
Streaming telemetry
No
Yes
10. Schedule
Fifteen weeks from award to ready for service. Radio coordination and filing start at award and take eight weeks
inside that period. Support is 24x7 with a technician and part on site within four hours, for five years.

--- page 4 of 5 ---
First Coast Meridian Networks, FCM-2231 Rev 1, RFP BPR-26-07
Page 4
11. Compliance statement
Req.
Response
Remark
M-01
Comply
10 Gb/s ring, peak load under 20%. WAN 44% on the preferred circuit.
M-02
Comply
Ring carries all traffic either way round. Either circuit carries the whole WAN load.
M-03
Comply
Closed ring.
M-04
Comply
Sub-second on the ring. Automatic on the WAN.
M-05
Comply
Two carriers, two routers.
M-06
Comply
See path calculation.
M-07
Comply
Dual supplies in every switch, 1,600 W PoE.
M-08
Comply
See section 8.
M-09
Comply
Existing fiber tested by others June 2026.
M-10
Comply
See section 7.
M-11
Comply
Included.
M-12
Comply
15 weeks.
M-13
Comply
$728,441
M-14
Comply
See section 6.
D-1
Not included
Priced, M-16.
D-2
Included
2+0 radio keeps one carrier if one radio fails.
D-3
Not included
Priced, M-17.

--- page 5 of 5 ---
FCM-2231-P1
Page 1
Path calculation FCM-2231-P1
First Coast Meridian Networks. Broward Point GAT to East Yard. 2 September 2026. Prepared with LinkPath 8.2
Geometry
Site A
Site B
Site
GAT, canopy tower
EYD, light pole 7
Terminal grid E, N (m)
410, 980
3990, 640
Antenna height, m AMSL
27
28
Path length
3.60 km
Terrain model
Bare-earth DEM, 1 m, plus site survey of 26 August
2026
Line of sight walked and photographed from both ends on 26 August. First Fresnel zone clear over yard lighting,
quay and river.
Link budget
Item
Value
Frequency, polarization
18.7 GHz. V figures shown. 2+0 adds H on the same channel.
Channel
80 MHz
Antennas
0.6 m, 38.6 dBi each end
Free space loss
129.0 dB
Gas absorption
0.3 dB
Branching and feeder loss
2.0 dB total
Rain rate, 0.01% of an average year
63 mm/h (rain region M)
k, alpha (V)
0.0836, 0.9957
Specific attenuation
5.17 dB/km
Effective path factor
0.831
Rain attenuation at 0.01%
15.5 dB
Result by modulation
Modulation
Mb/s, one
carrier (1+0)
Mb/s, 2+0
Tx, dBm
Rx clear air,
dBm
Threshold,
dBm
Fade margin,
dB
Annual
availability, %
QPSK
116
232
23
-31.1
-82.0
50.9
> 99.999
16QAM
235
470
22
-32.1
-76.0
43.9
> 99.999
64QAM
362
724
21
-33.1
-69.5
36.4
> 99.999
128QAM
430
860
20
-34.1
-66.5
32.4
> 99.999
256QAM
495
990
19
-35.1
-63.5
28.4
99.9988
512QAM
556
1112
18
-36.1
-60.0
23.9
99.9975
1024QAM
620
1240
17
-37.1
-57.0
19.9
99.9953
Throughput is Ethernet layer 2. Attenuation: specific = k R^alpha; effective path factor and scaling to other
percentages per ITU-R P.530-17; k and alpha per P.838-3.
```

## OSP-3\_Fiber\_AsBuilt.xlsx

[Open the file](inputs/OSP-3_Fiber_AsBuilt.xlsx) · Excel workbook, 13 KB

**Sheet: Cables**

| Outside plant fiber as-built, Broward Point terminal |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Record set OSP-3, tested and issued by H. Bishop, 11 June 2026 |   |   |   |   |   |   |   |   |
| Cable | From | To | Fiber | Strands | Sheath length, m | Installed | Duct sections | Terminations |
| F-01 | ADM | GAT | OS2 single-mode | 24 | 862 | 2014 | DB-A2 | LC/UPC |
| F-02 | GAT | PRC | OS2 single-mode | 12 | 668 | 2014 | DB-B | LC/UPC |
| F-03 | PRC | WHF | OS2 single-mode | 12 | 948 | 2016 | DB-C | LC/UPC |
| F-04 | WHF | RMP | 62.5/125 multimode, 200/500 MHz-km | 6 | 238 | 1998 | DB-D | ST |
| F-05 | RMP | ADM | OS2 single-mode | 12 | 286 | 2016 | DB-E1, DB-E2 | LC/UPC |
| F-06 | ADM | Old guardhouse | 62.5/125 multimode | 6 | 540 | 1998 | DB-A2 | ST, abandoned, cut at guardhouse |
| F-07 | ADM | WHF | OS2 single-mode | 12 | 418 | 2016 | DB-E1, DB-G | LC/UPC |
| Strand detail and test results on the next sheet. Duct sections on the third. Plan view: drawing C-101. |   |   |   |   |   |   |   |   |

**Sheet: Strands**

| Strand assignment and insertion loss, end to end, connectors included (dB) |   |   |   |   |   |
|---|---|---|---|---|---|
| OLTS, both directions averaged. Single-mode 1310/1550 nm, multimode 850/1300 nm. |   |   |   |   |   |
| Cable | Strand | Assignment | Short wavelength | Long wavelength | Remark |
| F-01 | 1 | Existing gate LAN (to be retired) | 0.94 | 0.81 |   |
| F-01 | 2 | Existing gate LAN (to be retired) | 0.83 | 0.65 |   |
| F-01 | 3 | Existing gate LAN (to be retired) | 1.04 | 0.87 |   |
| F-01 | 4 | Existing gate LAN (to be retired) | 1.03 | 0.89 |   |
| F-01 | 5 | CCTV fiber converters (to be retired) | 1.12 | 0.96 |   |
| F-01 | 6 | CCTV fiber converters (to be retired) | 1.14 | 0.98 |   |
| F-01 | 7 | CCTV fiber converters (to be retired) | 1.17 | 1.02 |   |
| F-01 | 8 | CCTV fiber converters (to be retired) | 0.83 | 0.71 |   |
| F-01 | 9 | CCTV fiber converters (to be retired) | 1.11 | 0.99 |   |
| F-01 | 10 | CCTV fiber converters (to be retired) | 1.08 | 0.92 |   |
| F-01 | 11 | Spare | 0.78 | 0.61 |   |
| F-01 | 12 | Spare | 0.77 | 0.59 |   |
| F-01 | 13 | Spare | 1.17 | 1.04 |   |
| F-01 | 14 | Spare | 1.11 | 0.94 |   |
| F-01 | 15 | Spare | 0.81 | 0.65 |   |
| F-01 | 16 | Spare | 0.81 | 0.63 |   |
| F-01 | 17 | Spare | open | open | Break at 611 m |
| F-01 | 18 | Spare | 0.78 | 0.64 |   |
| F-01 | 19 | Spare | 1.06 | 0.9 |   |
| F-01 | 20 | Spare | 0.84 | 0.66 |   |
| F-01 | 21 | Spare | 1.17 | 1.04 |   |
| F-01 | 22 | Spare | 0.82 | 0.66 |   |
| F-01 | 23 | Spare | 0.96 | 0.79 |   |
| F-01 | 24 | Spare | 1 | 0.85 |   |
| F-02 | 1 | Existing shop LAN (to be retired) | 0.69 | 0.6 |   |
| F-02 | 2 | Existing shop LAN (to be retired) | 0.91 | 0.77 |   |
| F-02 | 3 | Spare | 0.9 | 0.75 |   |
| F-02 | 4 | Spare | 0.95 | 0.8 |   |
| F-02 | 5 | Spare | 1.01 | 0.9 |   |
| F-02 | 6 | Spare | 0.75 | 0.66 |   |
| F-02 | 7 | Spare | 0.7 | 0.55 |   |
| F-02 | 8 | Spare | 1.12 | 0.97 |   |
| F-02 | 9 | Spare | 0.74 | 0.6 |   |
| F-02 | 10 | Spare | 0.75 | 0.59 |   |
| F-02 | 11 | Spare | 1.01 | 0.86 |   |
| F-02 | 12 | Spare | 0.99 | 0.87 |   |
| F-03 | 1 | Existing wharf LAN (to be retired) | 1.21 | 1.01 |   |
| F-03 | 2 | Existing wharf LAN (to be retired) | 0.9 | 0.74 |   |
| F-03 | 3 | Spare | 1.15 | 0.97 |   |
| F-03 | 4 | Spare | 0.99 | 0.83 |   |
| F-03 | 5 | Spare | 1.27 | 1.12 |   |
| F-03 | 6 | Spare | 0.89 | 0.71 |   |
| F-03 | 7 | Spare | 0.92 | 0.73 |   |
| F-03 | 8 | Spare | 0.94 | 0.75 |   |
| F-03 | 9 | Spare | 3.41 | 3.12 | Poor splice suspected at MH-7 |
| F-03 | 10 | Spare | 1.16 | 0.98 |   |
| F-03 | 11 | Spare | 0.89 | 0.75 |   |
| F-03 | 12 | Spare | 0.8 | 0.66 |   |
| F-04 | 1 | Fire alarm loop, retained | 1.89 | 1.37 |   |
| F-04 | 2 | Fire alarm loop, retained | 1.68 | 1.11 |   |
| F-04 | 3 | Berth fuel and gas detection, retained | 1.64 | 1.09 |   |
| F-04 | 4 | Berth fuel and gas detection, retained | 1.68 | 1.1 |   |
| F-04 | 5 | Spare | 1.62 | 1.02 |   |
| F-04 | 6 | Spare | 1.86 | 1.28 |   |
| F-05 | 1 | Existing ramp LAN (to be retired) | 0.83 | 0.75 |   |
| F-05 | 2 | Existing ramp LAN (to be retired) | 1.04 | 0.93 |   |
| F-05 | 3 | Spare | 0.96 | 0.92 |   |

… (21 more rows in the original file)

**Sheet: Duct sections**

| Owner duct bank sections |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All 4-inch PVC, concrete encased, unless noted |   |   |   |   |   |   |
| Section | From | To | Ducts | Cables present | Spare innerduct | Remark |
| DB-A1 | MH-1, Terminal Road entrance | MH-2, at GAT | 4 | Seminole Fiber Networks 12-strand (existing 200 Mb/s service) | 3 | Property-line manhole for the north side. Carriers use it by agreement with the port authority. |
| DB-A2 | MH-2, at GAT | ADM telecom room | 4 | F-01, F-06, Seminole Fiber Networks 12-strand | 4 | Only duct entrance to ADM on the north face |
| DB-B | MH-2, at GAT | PRC telecom room | 2 | F-02 | 2 |   |
| DB-C | PRC telecom room | WHF, via MH-7 | 2 | F-03 | 2 | South loop road |
| DB-D | WHF | RMP | 1 | F-04 | 1 (1-inch, mandrelled 9 June 2026, clear) | Crosses rail spur. No new excavation inside the rail clearance line without a railroad permit. |
| DB-E1 | ADM telecom room | MH-5 | 2 | F-05, F-07 | 2 |   |
| DB-E2 | MH-5 | RMP | 2 | F-05 | 2 |   |
| DB-G | MH-5 | WHF | 2 | F-07 | 1 |   |
| DB-F | MH-9, Channel Road entrance | PRC telecom room | 2 | None | 2 | Built with the 2016 shop expansion for a second utility entrance. Never used. |

## RE\_BPR-26-07\_clarifications.eml

[Open the file](inputs/RE_BPR-26-07_clarifications.eml) · email, 3 KB

```
From: Ama Luna <aluna@browardpointroro.com>
To: Leilani Coleman <lcoleman@pottsburgreview.com>
Cc: Gerald Parker <gparker@browardpointroro.com>, James Sanders <jsanders@browardpointroro.com>
Date: Thu, 10 Sep 2026 16:42:18 -0400
Subject: RE: BPR-26-07 clarifications, both bidders

Leilani,

The board number has not moved. $750,000 over five years, and $20,000 of that
stays with me as contingency. I sign for nothing above $730,000. If neither of
them gets there I need to know that before the 12th of October, not after.

Please send one recommendation I can take to the board. I do not want a scorecard
with two winners.

Ama Luna
Chief Financial Officer

________________________________
From: Gerald Parker
Sent: Wednesday, September 9, 2026 7:55 AM
To: Leilani Coleman; James Sanders
Cc: Ama Luna
Subject: RE: BPR-26-07 clarifications, both bidders

I will say where I am. I like Tidewater. All new fiber, ten gig to the East Yard,
and the price is the same within a thousand dollars. Meridian wants to run us on
fiber from 1998. Unless you find something serious I would sign Tidewater.

East Yard is the one I care about most. 4,100 units go over there from March and
the OEM audits the cameras. It cannot be down every time it rains or every time
we have a ship in.

Gerald

________________________________
From: Leilani Coleman
Sent: Tuesday, September 8, 2026 5:20 PM
To: Gerald Parker; Ama Luna; James Sanders
Subject: BPR-26-07 clarifications, both bidders

All, replies from both bidders to our questions of the 4th. Pasted as received.

Q1. Are configuration changes asked for in design review chargeable?
  Meridian (S. Dominguez): No. Routing, timers, QoS and load sharing between the
  two circuits are ours to set to your liking inside the base price, up to cutover.
  That holds for any mix of alternates.
  Tidewater (K. Anderson): No charge.

Q2. May alternates be combined?
  Both: Yes, in any combination, unless two replace the same item. Prices stand
  on their own. Lead times run side by side with the base job.

Q3. Can the Owner take an alternate offered by one bidder and give it to the other?
  Both: No. Each price is for our own scope.

Q4. Do the WAN prices include carrier charges, taxes and fees?
  Both: Yes, at the 60-month rates in the carrier quotes. Any carrier
  non-recurring charge is in the alternate where it applies.

Q5. Radio at East Yard, who gets the pole rights?
  Owner. Light pole 7 is ours under the yard lease. Gate tower and ADM roof are ours.

Q6. Meridian: what happens to the 1998 fiber you are not using?
  Stays. Fire alarm and gas detection remain on it.

James, your question on the recorder: it is in your Rev 3 schedule, both bidders
have it.

Leilani Coleman
Pottsburg Design Review, LLC
```

## Tidewater\_Configs\_TSD-0926-14.txt

[Open the file](inputs/Tidewater_Configs_TSD-0926-14.txt) · text, 3 KB

```
# Tidewater Signal & Data   TSD-0926-14   configuration extract   2 Sep 2026
# CORE-1, GAT access stack, EDGE pair policy. CORE-2 mirrors CORE-1.

[CORE-1]
set system host-name bpr-core-1
set mlag domain 1 local 10.60.0.1 peer 10.60.0.2 priority 100
set mlag domain 1 peer-link ae0
set mlag domain 1 keepalive interface mgmt0 interval 200ms hold 600ms
set interfaces ae0 description "peer-link 2x100G" member et-0/1/0 member et-0/1/1 lacp fast
set interfaces ae11 description "GAT stack" mlag-id 11 member xe-0/0/1 lacp fast
set interfaces ae12 description "PRC stack" mlag-id 12 member xe-0/0/2 lacp fast
set interfaces ae13 description "WHF stack" mlag-id 13 member xe-0/0/3 lacp fast
set interfaces ae14 description "RMP stack" mlag-id 14 member xe-0/0/4 lacp fast
set interfaces ae15 description "ADM access stack" mlag-id 15 member xe-0/0/5 lacp fast
set interfaces ae20 description "NVR cluster" mlag-id 20 member xe-0/0/10 speed 10g lacp fast
set interfaces ae21 description "APP-1" mlag-id 21 member xe-0/0/11 speed 10g lacp fast
set interfaces ae22 description "APP-2" mlag-id 22 member xe-0/0/12 speed 10g lacp fast
set interfaces ae23 description "IMG-1" mlag-id 23 member xe-0/0/13 speed 10g lacp fast
set interfaces xe-0/0/8 description "EYD 80 GHz radio, ADM roof" speed 10g
set interfaces xe-0/0/9 description "EDGE-1 lan1" speed 10g
set interfaces xe-0/0/1 optic 10gbase-er
set interfaces xe-0/0/2 optic 10gbase-er
set interfaces xe-0/0/3 optic 10gbase-er
set interfaces xe-0/0/4 optic 10gbase-er
set interfaces xe-0/0/5 optic 10gbase-er
set vlans cameras vlan-id 110 l3-interface irb.110
set vlans yard vlan-id 120 l3-interface irb.120
set vlans voice vlan-id 130 l3-interface irb.130
set vlans office vlan-id 140 l3-interface irb.140
set vlans photo vlan-id 150 l3-interface irb.150
set vlans ap vlan-id 160 l3-interface irb.160
set vlans servers vlan-id 20 l3-interface irb.20
set interfaces irb virtual-gateway all active-active
set protocols rstp bridge-priority 4096 edge-default bpdu-guard
set qos scheduler C1 strict-high limit 35
set qos scheduler C2 guaranteed 35
set qos scheduler C3 guaranteed 20
set qos scheduler C4 remainder low
set qos classify dscp ef,af41 C1 af31 C2 default C3 cs1 C4
set qos apply scheduler-map BPR interfaces all

[GAT-STACK]
set system host-name bpr-gat-stk
set interfaces ae1 description "CORE-1 and CORE-2" member xe-0/1/0 member xe-1/1/0 lacp fast
set interfaces ae1 optic 10gbase-er
set interfaces ge-0/0/0-9 vlan cameras poe class 6 mark C2
set interfaces ge-0/0/10-27 vlan yard poe class 4 mark C1
set interfaces ge-0/0/28-35 vlan yard poe off mark C1
set interfaces ge-1/0/0-19 vlan cameras poe class 3 mark C2
set interfaces ge-1/0/20-24 vlan ap poe class 5 mark C1
set interfaces ge-1/0/25-34 vlan voice poe class 2 mark C1
set interfaces ge-1/0/35-39 vlan office poe off mark C3
set power redundancy n+1

[EDGE-PAIR]
set ha group 1 members edge-1 edge-2 heartbeat 100ms dead 400ms
set wan seminole interface edge-1/wan1 bandwidth up 2000m down 2000m
set wan causeway interface edge-2/cell0 bandwidth up 400m down 400m
set sla-probe P1 target provider-gateway-a,provider-gateway-b interval 250ms fail 3 recover 20
set path-policy C1 prefer seminole then causeway sla P1 session-preserve on
set path-policy C2 prefer seminole then causeway sla P1 session-preserve on
set path-policy C3 prefer seminole then causeway sla P1
set path-policy C4 prefer seminole then none
set qos wan scheduler-map BPR shape to-bandwidth
```

## Tidewater\_Proposal\_TSD-0926-14.pdf

[Open the file](inputs/Tidewater_Proposal_TSD-0926-14.pdf) · PDF, 113 KB

```
--- page 1 of 4 ---
Tidewater Signal & Data    TSD-0926-14
Page 1
Tidewater Signal & Data
Technical proposal, Broward Point RoRo Services, Inc., RFP BPR-26-07
4 September 2026. Kavita Anderson, Senior Solutions Engineer. Proposal TSD-0926-14
A. Our approach
Tidewater proposes a new star network built on new fiber. Each terminal building gets a new 24-strand
single-mode cable and two 10 Gb/s uplinks, one to each of two core switches. The core peer-link is 2 x 100 Gb/s.
East Yard is joined at 10 Gb/s by an 80 GHz radio. None of the Owner's 1998 fiber is used.
B. Topology
CORE-1 and CORE-2 run as an MLAG pair. Every building stack and every server has one link to each core.
Uplinks are active together. If a core switch, optic or uplink port fails, the other carries on with no reconvergence.
New cable
Route
Length
Strands used
ADM to GAT
DB-A2
870 m
4 of 24
ADM to PRC
DB-A2, DB-B
1,560 m
4 of 24
ADM to RMP
DB-E1, DB-E2
295 m
4 of 24
ADM to WHF
DB-E1, DB-G
425 m
4 of 24
Uplinks use 10GBASE-ER optics throughout, rated to 40 km, so the Owner has generous margin on every span
and one spare type to stock. Design loss is 0.5 dB/km at 1310 nm and 0.35 dB/km at 1550 nm, plus 0.5 dB for
each of two mated connectors. No span exceeds 1.6 dB at 1550 nm.
C. Wide area network
EDGE-1 takes a 2 Gb/s Seminole Fiber circuit. EDGE-2 takes Causeway Wireless 5G Business Internet, 400 Mb/s
service, by antenna on the ADM roof. The wireless path shares nothing with the fiber path. The two edges are a
high-availability pair. SD-WAN Plus probes each path every 250 ms and declares it down after three losses.
Sessions move in under one second and keep their addresses through the provider gateway.

--- page 2 of 4 ---
Tidewater Signal & Data    TSD-0926-14
Page 2
D. East Yard radio
80 GHz, full duplex, 10 Gb/s, ADM roof to light pole 7. The band is light-licensed and registration takes days. The
link drops to QPSK in a 500 MHz channel in heavy rain and still delivers 800 Mb/s. See path report
TSD-0926-14-R.
E. Traffic handling
Four queues on every switch and edge. Class 1 strict priority, class 2 guaranteed 35%, class 3 guaranteed 20%,
class 4 scavenger. Marking is applied at the access port and trusted end to end.
F. Access switches at Year 5
Switch
Connected endpoints
Ports
used
Ports
spare
PoE, one
supply
ADM-SW1
22 fixed camera, 2 PTZ
24
24
1,520 W
ADM-SW2
5 AP, 20 phone, 18 PC
43
5
1,520 W
ADM-SW3
5 AP, 20 phone, 18 PC
43
5
1,520 W
GAT-SW1
10 PTZ, 10 OCR head, 8 RFID, 8 kiosk
36
12
1,520 W
GAT-SW2
20 fixed camera, 5 AP, 10 phone, 5 PC
40
8
1,520 W
PRC-SW1
10 fixed camera, 1 PTZ, 2 RFID, 4 AP, 8 phone, 8 PC, 3 photo stn
36
12
1,520 W
PRC-SW2
10 fixed camera, 1 PTZ, 2 RFID, 4 AP, 8 phone, 9 PC, 3 photo stn
37
11
1,520 W
PRC-SW3
10 fixed camera, 4 AP, 8 phone, 9 PC, 4 photo stn
35
13
1,520 W
WHF-SW1
13 fixed camera, 4 PTZ, 3 RFID, 4 AP, 3 phone, 3 PC, 1 photo stn
31
17
1,520 W
WHF-SW2
13 fixed camera, 4 PTZ, 3 RFID, 4 AP, 3 phone, 3 PC, 1 photo stn
31
17
1,520 W
RMP-SW1
9 fixed camera, 2 PTZ, 2 OCR head, 4 RFID, 3 AP, 4 phone, 4 PC
28
20
1,520 W
RMP-SW2
9 fixed camera, 2 PTZ, 2 OCR head, 4 RFID, 3 AP, 4 phone, 4 PC
28
20
1,520 W
EYD-SW1
14 fixed camera, 4 PTZ, 3 RFID, 2 kiosk, 5 AP, 2 phone, 3 PC, 2 photo
stn
35
13
1,520 W
EYD-SW2
14 fixed camera, 4 PTZ, 3 RFID, 2 kiosk, 5 AP, 2 phone, 3 PC, 1 photo
stn
34
14
1,520 W
KX-3048U has two 1900 W, 200 to 240 V supplies. Either one supports 1,520 W of PoE. Base draw is 120 W.
G. Battery backup
Building
UPS
EBM per UPS
PoE at class
maximum, W
Switches at 120
W
Other load, W
Load per UPS after
92% efficiency, W
ADM
2
2
1189
3
840
1,298
GAT
1
3
1743
2
110
2,275
PRC
1
2
1410
3
0
1,924
WHF
1
2
1462
2
0
1,850
RMP
1
2
1203
2
0
1,569
EYD
1
3
1569
2
110
2,086
UPS-3000RT (208 V, 2,700 W) runtime, minutes
1,000 W
1,500 W
2,000 W
2,500 W
None
11
6
4
3
1 EBM
38
24
17
12
2 EBM
68
45
33
25
3 EBM
98
66
48
37

--- page 3 of 4 ---
Tidewater Signal & Data    TSD-0926-14
Page 3
H. SD-WAN licence tiers
Function
Standard
Plus
Path probe interval
30 s
250 ms
Session-preserving failover
No
Yes
Application-based path selection
Yes
Yes
I. Delivery and support
Seventeen weeks from award to ready for service. Support is 24x7 with parts and a technician on site within four
hours for five years.
J. Response to requirements
Req.
Response
Remark
M-01
Compliant
No link above 20%. WAN at 44%.
M-02
Compliant
Dual uplinks, dual cores, dual WAN. 5G at 400 Mb/s backs up the fiber circuit.
M-03
Compliant
Two uplinks to every building.
M-04
Compliant
Under one second everywhere.
M-05
Compliant
Fiber and wireless.
M-06
Compliant
99.99%. See path report.
M-07
Compliant
1,520 W on one supply.
M-08
Compliant
See section G.
M-09
Compliant
All new OS2, 40 km optics.
M-10
Compliant
See section F.
M-11
Compliant
M-12
Compliant
17 weeks.
M-13
Compliant
$729,161
M-14
Compliant
See section E.
D-1
Option
T-17.
D-2
Not offered
Single radio.
D-3
Compliant
Core ports take 100 Gb/s modules.

--- page 4 of 4 ---
TSD-0926-14-R
Page 1
Radio path report TSD-0926-14-R
Tidewater Signal & Data. ADM to East Yard, 80 GHz. Run 1 September 2026, desk study. Planner Pro 5
Path
Near end
Far end
Site
ADM roof
EYD, light pole 7
Terminal grid E, N (m)
620, 240
3990, 640
Antenna height, m AMSL
26
28
Path length
3.39 km
Terrain source
USGS bare-earth DEM, 2018 lidar
Obstructions found
None. Minimum clearance 21.6 m over terrain and
water
Budget
Item
Value
Frequency, polarization
83.5 GHz, V
Antennas
0.6 m, 50.9 dBi each end
Free space loss
141.5 dB
Gas absorption
1.4 dB
Other losses
1.0 dB
Rain rate, 0.01% of an average year
42 mm/h (rain region K)
k, alpha
1.2093, 0.6965
Specific attenuation
16.3 dB/km
Effective path factor
0.754
Rain attenuation at 0.01%
41.8 dB
Performance
Modulation
Channel,
MHz
Mb/s
Tx, dBm
Rx clear air,
dBm
Threshold, dBm
Fade margin,
dB
Annual
availability, %
QPSK
500
800
18
-24.1
-69.1
45.0
99.9921
QPSK
2000
3,200
16
-26.1
-63.0
36.9
99.9859
16QAM
2000
6,400
14
-28.1
-56.5
28.4
99.9724
64QAM
2000
8,500
12
-30.1
-51.0
20.9
99.9450
128QAM
2000
10,000
11
-31.1
-47.5
16.4
99.9099
Method: ITU-R P.530-17 and P.838-3. Throughput is Ethernet layer 2, each direction.
18 GHz alternates
Alternates T-4, T-5 and T-6 use an 18.7 GHz, 80 MHz radio with 0.6 m antennas (38.6 dBi): 128QAM 430 Mb/s,
256QAM 495 Mb/s, 512QAM 556 Mb/s, 1024QAM 620 Mb/s on one carrier, with fade margins of 32, 28, 24 and 20
dB on the 3.6 km path from GAT.
```
