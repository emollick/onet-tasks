# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GKTC\_26-014\_Configuration\_Memo.docx

[Open the file](output/GKTC_26-014_Configuration_Memo.docx) · Word document, 39 KB

**Memo**

**To:** Yolanda Burke

**Copy:** Elizabeth Flores, Omar Herrera

**From:** Samir Stephens

**Date:** February 19, 2026

**Subject:** GKTC recorder bid (RFP 26-014): what we should offer

**Offer one recorder at each of the seven stations, for \$124,180 of hardware including spares.** Elizabeth’s numbers leave \$124,610, so we are \$430 inside. The offer meets every requirement and claims 28 desirable points. I ran every valid combination of parts, and 28 is the most the money will buy: the 29th point puts us \$130 over.

##### What we are offering

| **Station**    | **Recorder**                                                                                                         | **Points** | **What earns them**                                                  |
|----------------|----------------------------------------------------------------------------------------------------------------------|------------|----------------------------------------------------------------------|
| Moose Ledge    | Main unit in the 345 kV house, fiber to a small remote unit in the 115 kV house. Secure processor, mirrored storage. | 2          | Neutral current of all five 345 kV lines wired directly              |
| Hollow Brook   | One unit. Secure processor, mirrored storage.                                                                        | 11         | Phasor stream (5), double sampling rate (4), neutral currents (2)    |
| Stannard Gap   | One unit with its own satellite clock                                                                                | 6          | Double sampling rate (4), neutral currents (2)                       |
| Barnet Falls   | One unit on a cellular link                                                                                          | 2          | Neutral currents                                                     |
| Guildhall      | Main unit and fiber-linked remote, satellite clock                                                                   | 6          | Mirrored storage (3), neutral currents (2), all Class B contacts (1) |
| Victory        | One unit                                                                                                             | 0          | Requirements only                                                    |
| Lunenburg Road | One unit, 48 volt version of the contact card                                                                        | 1          | All Class B contacts                                                 |

##### Why it came out this way

- **Hollow Brook needs the high-security build, although GKTC’s schedule rates it Low.** The line added last week (3521) goes live August 14. That gives the station three 345 kV lines to three other stations, which makes it Medium Impact under the grid security standard (CIP-002) before our November 16 delivery. A bid that misses this can be set aside. The secure processor it needs also sends phasors, so the 5-point stream there costs nothing extra.

- **The drives on Harold’s shelf cannot be used.** Their encryption certificate is the older federal type, which goes inactive after September 21, two weeks before the first delivery. GKTC will not take delivery early. The newer drives add \$5,820.

- **Barnet Falls goes on cellular, but not with Harold’s modules.** The phasor stream needs 88 kbit/s and the leased line carries 64. The 14 modules in stock have Huawei radios, which federal award money may not buy. I used the Telit version.

- **It comes in below Omar’s estimate.** The monitoring standard (PRC-002) covers only lines and the larger transformers, and lets us calculate neutral current instead of wiring it. Remote units also replace second recorders. The bare minimum is \$120,420 and already earns 9 points; the next \$3,760 buys the other 19.

- **Stannard Gap and Barnet Falls get the secure processor without needing it.** GKTC wants a spare of every part number, so avoiding a third processor type saves \$1,200.

##### What we are leaving on the table

Another 24 points could be built, for \$20,140 together. Each figure below is for adding that item alone, spares included.

| **Desirable feature** | **Station**                                                                                        | **Points** | **Added cost** |
|-----------------------|----------------------------------------------------------------------------------------------------|------------|----------------|
| All Class B contacts  | Victory, Barnet Falls, Hollow Brook                                                                | 1 each     | \$560 each     |
|                       | Moose Ledge                                                                                        | 1          | \$1,120        |
|                       | Stannard Gap (needs the bigger chassis)                                                            | 1          | \$1,440        |
| Mirrored storage      | Victory, Barnet Falls, Lunenburg Road                                                              | 3 each     | \$1,270 each   |
|                       | Stannard Gap (needs the bigger chassis)                                                            | 3          | \$2,860        |
| Phasor stream         | Guildhall (needs a faster processor and cellular)                                                  | 5          | \$3,050        |
| Double sampling rate  | Moose Ledge (4 points, but we would lose the 2 for neutral currents: the processor cannot do both) | 2 net      | \$6,180        |

##### What worries me

1.  **Five points rest on something our guide does not confirm.** At Hollow Brook two lines arrive as two sets of current circuits each, and the recorder adds them. The guide does not say those sums can feed the phasor stream. It needs proving on the bench by February 27. If it fails we withdraw that feature and score 23; the rest of the offer stands.

2.  **The 1,920 GB drives take 18 weeks, and we have none.** We need six. Ordered on the April 24 award date, the one for Stannard Gap leaves 17 days for acceptance testing and freight before October 5. The last possible order date is May 11. Harold should get a firm price and date now.

3.  **\$430 is all the contingency there is.** This is a fixed price, and the configuration becomes part of the contract, so we cannot swap parts later to recover a cost increase.

4.  **28 points may not win.** If Tri-County has a cheaper route to the mirrored storage or contact points, they can pass us.

5.  **Lunenburg Road runs on a 48 volt battery, and our power supply is rated from 48 volts up.** The battery will sag below that in an outage. I need to confirm the supply rides through.

##### Decision for you and Elizabeth

The board next meets March 19 and the bid is due March 6, so going over the limit is not an option. There are two ways to use what we have:

- **Find \$130 in the fixed job costs** (under two of the 152 engineering hours). That buys all Class B contacts at Victory and takes us to 29 points. I would do this first.

- **If not, bid \$244,307 instead of \$245,000.** Ties go to the lower price, and that figure still holds the 34% margin.

##### Questions for GKTC

**None. Please do not send Marcus anything from us.** The documents answer everything the offer depends on. The questions we might be tempted to ask, about Hollow Brook’s rating, the encryption certificates or the cellular radios, would point every bidder to problems they may have missed. Omar should explain the Hollow Brook rating in the proposal, which only GKTC reads.

## GKTC\_26-014\_DR7\_Configuration.xlsx

[Open the file](output/GKTC_26-014_DR7_Configuration.xlsx) · Excel workbook, 133 KB

**Sheet: Summary INT**

| GKTC RFP 26-014: DR7 recorder configuration |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Summary for Malletts Bay Instruments only. Prepared for the 6 March 2026 proposal. Prices are Q1 2026 standard cost. |   |   |   |   |   |   |   |   |   |   |   |
| Hardware total |   | 124180 |   |   |   |   |   |   |   |   |   |
| Hardware limit |   | 124610 |   |   |   |   |   |   |   |   |   |
| Headroom |   | 430 |   |   |   |   |   |   |   |   |   |
| Section 5 points claimed |   | 28 |   |   |   |   |   |   |   |   |   |
| All compliance checks |   | OK |   |   |   |   |   |   |   |   |   |
| Within the hardware limit |   | OK |   |   |   |   |   |   |   |   |   |
| Station | Name | Chassis | Remote | Processor | Storage GB | Mirrored | Samples per cycle | Analog / status inputs | Points | Features | Hardware cost |
| MOL | Moose Ledge | DR7-C12 | DR7-R5 | DR7-P5S | 1920 | Yes | 64 | 50 / 42 | 2 | D2 | 22440 |
| HBK | Hollow Brook | DR7-C12 | - | DR7-P5S | 1920 | Yes | 128 | 39 / 28 | 11 | D1 D2 D4 | 17880 |
| STG | Stannard Gap | DR7-C6 | - | DR7-P5S | 1920 | No | 128 | 21 / 16 | 6 | D1 D2 | 14240 |
| BNF | Barnet Falls | DR7-C12 | - | DR7-P5S | 960 | No | 64 | 29 / 22 | 2 | D2 | 15250 |
| GLD | Guildhall | DR7-C12 | DR7-R5 | DR7-P3 | 960 | Yes | 64 | 29 / 48 | 6 | D2 D3 D5 | 18560 |
| VIC | Victory | DR7-C6 | - | DR7-P3 | 960 | No | 64 | 21 / 18 | 0 | - | 8970 |
| LUN | Lunenburg Road | DR7-C6 | - | DR7-P3 | 960 | No | 64 | 12 / 20 | 1 | D3 | 8880 |
| Spares | One of each plug-in part number |   |   |   |   |   |   |   |   |   | 17960 |
| Total |   |   |   |   |   |   |   |   | 28 |   | 124180 |
| What is in this workbook |   |   |   |   |   |   |   |   |   |   |   |
| Blue tabs |   |   | Can go to GKTC. They hold no cost data and do not refer to the red tabs, so the red tabs can be deleted from the proposal copy without breaking anything. |   |   |   |   |   |   |   |   |
| Red tabs (INT) |   |   | Internal: cost, margin, stock and what we left out. Do not send outside MBI. |   |   |   |   |   |   |   |   |
| MOL to LUN |   |   | Build sheets for the shop: module by slot, then every analog and status input. The part numbers in blue drive everything else. |   |   |   |   |   |   |   |   |
| Scope, Impact rating |   |   | What must be monitored and why; why Hollow Brook is treated as Medium Impact. |   |   |   |   |   |   |   |   |
| Storage &amp; throughput, Communications, Time |   |   | The calculations RFP section 9 asks for, with time accuracy. |   |   |   |   |   |   |   |   |
| Encryption, Section 5 features |   |   | Certificates; features claimed, each with a live test. |   |   |   |   |   |   |   |   |
| Module list, Compliance |   |   | Quantities with spares; live checks and RFP cross-reference. |   |   |   |   |   |   |   |   |
| Parts cost, Budget, Not offered, Schedule, Notes |   |   | Roll-up against the limit; features left out; lead times; assumptions and items to close. |   |   |   |   |   |   |   |   |

**Sheet: MOL**

| Moose Ledge (MOL): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 2, 16 November 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 345 kV house 16U; 115 kV house 10U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc in each house. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | Station clock B002 output to the processor panel IRIG-B input (345 kV house) |   |   |   |   |   |   |   |   |   |
| Circuit |   | Panel copper Ethernet to the station router, 10 Mbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | One port of the DR7-RL2 to the DR7-R5 in the 115 kV house on one of the two reserved multimode pairs (910 ft). Second pair stays dark as a standby. |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C12 | Main chassis, 12 slot, 8U |   |   |   | In the 345 kV control house |   |   |   |   |
| Main | 1 | DR7-P5S | Processor, performance, secure platform |   |   |   | Processor. Panel Ethernet and IRIG-B inputs used as noted above. |   |   |   |   |
| Main | 2 | DR7-ST1920-F3 | Encrypted storage, 1,920 GB |   |   |   | Storage, mirrored pair: module A |   |   |   |   |
| Main | 3 | DR7-ST1920-F3 | Encrypted storage, 1,920 GB |   |   |   | Storage, mirrored pair: module B |   |   |   |   |
| Main | 4 | DR7-RL2 | Remote link module, two fiber ports |   |   |   | Port 1 to the remote chassis. Port 2 free. |   |   |   |   |
| Main | 5 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 6 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 7 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 8 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 9 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 10 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 11 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 12 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Remote | - | DR7-R5 | Remote acquisition chassis, 5 slot, 3U |   |   |   | In the 115 kV control house |   |   |   |   |
| Remote | 1 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Remote | 2 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Remote | 3 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Remote | 4 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Remote | 5 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 5 | DR7-AM12 | 1 | 1 | Voltage | 345-A VA | 345-A | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 2 | Voltage | 345-A VB | 345-A | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 3 | Voltage | 345-A VC | 345-A | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 2 | 4 | Voltage | 345-B VA | 345-B | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 2 | 5 | Voltage | 345-B VB | 345-B | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 2 | 6 | Voltage | 345-B VC | 345-B | Voltage | 345 kV control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 3 | 7 | Current | 3410 IA | 3410 | Current | 345 kV control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 8 | Current | 3410 IB | 3410 | Current | 345 kV control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 9 | Current | 3410 IC | 3410 | Current | 345 kV control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 10 | Current | 3411 IA | 3411 | Current | 345 kV control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 11 | Current | 3411 IB | 3411 | Current | 345 kV control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 12 | Current | 3411 IC | 3411 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 1 | Current | 3420 IA | 3420 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 2 | Current | 3420 IB | 3420 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 3 | Current | 3420 IC | 3420 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 4 | Current | 3430 IA | 3430 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 5 | Current | 3430 IB | 3430 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 6 | Current | 3430 IC | 3430 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 3 | 7 | Current | 3521 IA | 3521 | Current | 345 kV control house, TB-14 | Required, Addendum 1 | OK |
| Main | 6 | DR7-AC12 | 3 | 8 | Current | 3521 IB | 3521 | Current | 345 kV control house, TB-14 | Required, Addendum 1 | OK |
| Main | 6 | DR7-AC12 | 3 | 9 | Current | 3521 IC | 3521 | Current | 345 kV control house, TB-14 | Required, Addendum 1 | OK |
| Main | 6 | DR7-AC12 | 4 | 10 | Current | T1 IA | T1 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 4 | 11 | Current | T1 IB | T1 | Current | 345 kV control house | Required | OK |
| Main | 6 | DR7-AC12 | 4 | 12 | Current | T1 IC | T1 | Current | 345 kV control house | Required | OK |
| Main | 7 | DR7-AC12 | 1 | 1 | Current | T2 IA | T2 | Current | 345 kV control house | Required | OK |
| Main | 7 | DR7-AC12 | 1 | 2 | Current | T2 IB | T2 | Current | 345 kV control house | Required | OK |
| Main | 7 | DR7-AC12 | 1 | 3 | Current | T2 IC | T2 | Current | 345 kV control house | Required | OK |
| Main | 7 | DR7-AC12 | 2 | 4 | Current | 3410 IN | 3410 | Residual | 345 kV control house | Desirable D2 | OK |
| Main | 7 | DR7-AC12 | 2 | 5 | Current | 3411 IN | 3411 | Residual | 345 kV control house | Desirable D2 | OK |

… (97 more rows in the original file)

**Sheet: HBK**

| Hollow Brook (HBK): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 2, 16 November 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 12U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | Station clock B002 output to the processor panel IRIG-B input |   |   |   |   |   |   |   |   |   |
| Circuit |   | Panel copper Ethernet to the station router, 10 Mbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | None |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C12 | Main chassis, 12 slot, 8U |   |   |   | In the control house |   |   |   |   |
| Main | 1 | DR7-P5S | Processor, performance, secure platform |   |   |   | Processor. Panel Ethernet and IRIG-B inputs used as noted above. |   |   |   |   |
| Main | 2 | DR7-ST1920-F3 | Encrypted storage, 1,920 GB |   |   |   | Storage, mirrored pair: module A |   |   |   |   |
| Main | 3 | DR7-ST1920-F3 | Encrypted storage, 1,920 GB |   |   |   | Storage, mirrored pair: module B |   |   |   |   |
| Main | 4 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 5 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 6 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 7 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 8 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 9 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 10 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 11 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 12 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 4 | DR7-AM12 | 1 | 1 | Voltage | 345-1 VA | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 2 | Voltage | 345-1 VB | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 3 | Voltage | 345-1 VC | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 4 | Voltage | 345-2 VA | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 5 | Voltage | 345-2 VB | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 6 | Voltage | 345-2 VC | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 3 | 7 | Current | 3470 IA set 1 | 3470 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 8 | Current | 3470 IB set 1 | 3470 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 9 | Current | 3470 IC set 1 | 3470 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 10 | Current | 3470 IA set 2 | 3470 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 11 | Current | 3470 IB set 2 | 3470 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 12 | Current | 3470 IC set 2 | 3470 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 1 | 1 | Voltage | 115-1 VA | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 2 | Voltage | 115-1 VB | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 3 | Voltage | 115-1 VC | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 3 | 7 | Current | 3480 IA set 1 | 3480 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 8 | Current | 3480 IB set 1 | 3480 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 9 | Current | 3480 IC set 1 | 3480 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 10 | Current | 3480 IA set 2 | 3480 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 11 | Current | 3480 IB set 2 | 3480 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 12 | Current | 3480 IC set 2 | 3480 | Current | Control house | Required | OK |
| Main | 6 | DR7-AM12 | 1 | 1 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 1 | 2 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 1 | 3 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AM12 | 3 | 7 | Current | 3521 IA | 3521 | Current | Control house | Required, Addendum 1 | OK |
| Main | 6 | DR7-AM12 | 3 | 8 | Current | 3521 IB | 3521 | Current | Control house | Required, Addendum 1 | OK |
| Main | 6 | DR7-AM12 | 3 | 9 | Current | 3521 IC | 3521 | Current | Control house | Required, Addendum 1 | OK |
| Main | 6 | DR7-AM12 | 4 | 10 | Current | T1 IA | T1 | Current | Control house | Required | OK |
| Main | 6 | DR7-AM12 | 4 | 11 | Current | T1 IB | T1 | Current | Control house | Required | OK |

… (47 more rows in the original file)

**Sheet: STG**

| Stannard Gap (STG): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 1, 5 October 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 12U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | DR7-TS-GNSS, antenna on the east parapet (about 70 ft of the 100 ft cable supplied). B122 left unused: too coarse for phasors. |   |   |   |   |   |   |   |   |   |
| Circuit |   | Panel copper Ethernet to the station router, 10 Mbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | None |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C6 | Main chassis, 6 slot, 4U |   |   |   | In the control house |   |   |   |   |
| Main | 1 | DR7-P5S | Processor, performance, secure platform |   |   |   | Processor |   |   |   |   |
| Main | 2 | DR7-ST1920-F3 | Encrypted storage, 1,920 GB |   |   |   | All records (no mirror) |   |   |   |   |
| Main | 3 | DR7-TS-GNSS | Satellite (GNSS) time module with antenna |   |   |   | Time source for the recorder |   |   |   |   |
| Main | 4 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 5 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 6 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 4 | DR7-AM12 | 1 | 1 | Voltage | 345-1 VA | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 2 | Voltage | 345-1 VB | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 3 | Voltage | 345-1 VC | 345-1 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 4 | Voltage | 345-2 VA | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 5 | Voltage | 345-2 VB | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 6 | Voltage | 345-2 VC | 345-2 | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 3 | 7 | Current | 3410 IA | 3410 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 8 | Current | 3410 IB | 3410 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 9 | Current | 3410 IC | 3410 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 10 | Current | 3411 IA | 3411 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 11 | Current | 3411 IB | 3411 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 12 | Current | 3411 IC | 3411 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 1 | 1 | Current | 3450 IA | 3450 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 1 | 2 | Current | 3450 IB | 3450 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 1 | 3 | Current | 3450 IC | 3450 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 2 | 4 | Current | T1 IA | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 2 | 5 | Current | T1 IB | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 2 | 6 | Current | T1 IC | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AC12 | 3 | 7 | Current | 3410 IN | 3410 | Residual | Control house | Desirable D2 | OK |
| Main | 5 | DR7-AC12 | 3 | 8 | Current | 3411 IN | 3411 | Residual | Control house | Desirable D2 | OK |
| Main | 5 | DR7-AC12 | 3 | 9 | Current | 3450 IN | 3450 | Residual | Control house | Desirable D2 | OK |
| Main | 5 | DR7-AC12 | 4 | 10 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AC12 | 4 | 11 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AC12 | 4 | 12 | Current | Not assigned | - | - | - | Free, not sampled | - |
| 3. Status inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Class | Input | Wetting | Contact | Device | Source | Terminals | Control house | Check |
| Main | 6 | DR7-DI32-125 | A | 1 | 125 Vdc | Breaker position 52a | 11 | Att. A | TB21-1/2 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 2 | 125 Vdc | Breaker position 52a | 12 | Att. A | TB21-7/8 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 3 | 125 Vdc | Breaker position 52a | 21 | Att. A | TB21-13/14 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 4 | 125 Vdc | Breaker position 52a | 22 | Att. A | TB21-19/20 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 5 | 125 Vdc | Breaker position 52a | 31 | Att. A | TB21-25/26 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 6 | 125 Vdc | Breaker position 52a | 32 | Att. A | TB21-31/32 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 7 | 125 Vdc | Breaker position 52a | 33 | Att. A | TB21-37/38 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 8 | 125 Vdc | Primary relay trip 21P | 3410 | Att. A | TB21-43/44 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 9 | 125 Vdc | Secondary relay trip 21S | 3410 | Att. A | TB21-45/46 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 10 | 125 Vdc | Primary relay trip 21P | 3411 | Att. A | TB22-1/2 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 11 | 125 Vdc | Secondary relay trip 21S | 3411 | Att. A | TB22-3/4 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 12 | 125 Vdc | Primary relay trip 21P | 3450 | Att. A | TB22-7/8 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 13 | 125 Vdc | Secondary relay trip 21S | 3450 | Att. A | TB22-9/10 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 14 | 125 Vdc | Differential trip 87T | T1 | Att. A | TB22-13/14 | Control house | OK |
| Main | 6 | DR7-DI32-125 | A | 15 | 125 Vdc | Bus differential trip 87B | 345-1 | Att. A | TB22-25/26 | Control house | OK |

… (17 more rows in the original file)

**Sheet: BNF**

| Barnet Falls (BNF): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 1, 5 October 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 10U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | Station clock B002 output to the processor panel IRIG-B input |   |   |   |   |   |   |   |   |   |
| Circuit |   | DR7-NM-LTE-T cellular on the GKTC private APN, in place of the DS0 (RFP 4.4) |   |   |   |   |   |   |   |   |   |
| Fiber |   | None |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C12 | Main chassis, 12 slot, 8U |   |   |   | In the control house |   |   |   |   |
| Main | 1 | DR7-P5S | Processor, performance, secure platform |   |   |   | Processor |   |   |   |   |
| Main | 2 | DR7-ST960-F3 | Encrypted storage, 960 GB |   |   |   | All records (no mirror) |   |   |   |   |
| Main | 3 | DR7-NM-LTE-T | LTE cellular module, Telit radio |   |   |   | Phasor stream and file downloads |   |   |   |   |
| Main | 4 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 5 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 6 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 7 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 8 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 9 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 10 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 11 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 12 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 4 | DR7-AM12 | 1 | 1 | Voltage | 230-N VA | 230-N | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 2 | Voltage | 230-N VB | 230-N | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 1 | 3 | Voltage | 230-N VC | 230-N | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 4 | Voltage | 230-S VA | 230-S | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 5 | Voltage | 230-S VB | 230-S | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 2 | 6 | Voltage | 230-S VC | 230-S | Voltage | Control house | Identified bus | OK |
| Main | 4 | DR7-AM12 | 3 | 7 | Current | 2301 IA | 2301 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 8 | Current | 2301 IB | 2301 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 9 | Current | 2301 IC | 2301 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 10 | Current | 2302 IA | 2302 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 11 | Current | 2302 IB | 2302 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 12 | Current | 2302 IC | 2302 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 1 | 1 | Voltage | 115-1 VA | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 2 | Voltage | 115-1 VB | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 1 | 3 | Voltage | 115-1 VC | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 5 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 5 | DR7-AM12 | 3 | 7 | Current | T1 IA | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 8 | Current | T1 IB | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 3 | 9 | Current | T1 IC | T1 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 10 | Current | T2 IA | T2 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 11 | Current | T2 IB | T2 | Current | Control house | Required | OK |
| Main | 5 | DR7-AM12 | 4 | 12 | Current | T2 IC | T2 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 1 | Current | B401 IA | B401 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 2 | Current | B401 IB | B401 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 1 | 3 | Current | B401 IC | B401 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 4 | Current | B402 IA | B402 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 5 | Current | B402 IB | B402 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 2 | 6 | Current | B402 IC | B402 | Current | Control house | Required | OK |
| Main | 6 | DR7-AC12 | 3 | 7 | Current | 2301 IN | 2301 | Residual | Control house | Desirable D2 | OK |
| Main | 6 | DR7-AC12 | 3 | 8 | Current | 2302 IN | 2302 | Residual | Control house | Desirable D2 | OK |
| Main | 6 | DR7-AC12 | 3 | 9 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AC12 | 4 | 10 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 6 | DR7-AC12 | 4 | 11 | Current | Not assigned | - | - | - | Free, not sampled | - |

… (35 more rows in the original file)

**Sheet: GLD**

| Guildhall (GLD): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 2, 16 November 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 230 kV house 10U; 115 kV house 5U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc in each house. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | DR7-TS-GNSS in the 230 kV house, antenna on the unused roof mast (about 60 ft of the 100 ft cable supplied) |   |   |   |   |   |   |   |   |   |
| Circuit |   | DR7-NM-V35 to the existing DS0 CSU/DSU, 64 kbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | One port of the DR7-RL2 to the DR7-R5 in the 115 kV house on the spare multimode pair (640 ft) |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C12 | Main chassis, 12 slot, 8U |   |   |   | In the 230 kV control house |   |   |   |   |
| Main | 1 | DR7-P3 | Processor, standard |   |   |   | Processor |   |   |   |   |
| Main | 2 | DR7-ST960-F3 | Encrypted storage, 960 GB |   |   |   | Storage, mirrored pair: module A |   |   |   |   |
| Main | 3 | DR7-ST960-F3 | Encrypted storage, 960 GB |   |   |   | Storage, mirrored pair: module B |   |   |   |   |
| Main | 4 | DR7-NM-V35 | Synchronous serial module, V.35 |   |   |   | File downloads (no phasor stream here) |   |   |   |   |
| Main | 5 | DR7-TS-GNSS | Satellite (GNSS) time module with antenna |   |   |   | Time source for the recorder |   |   |   |   |
| Main | 6 | DR7-RL2 | Remote link module, two fiber ports |   |   |   | Port 1 to the remote chassis. Port 2 free. |   |   |   |   |
| Main | 7 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 8 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 9 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 10 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 11 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Main | 12 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Remote | - | DR7-R5 | Remote acquisition chassis, 5 slot, 3U |   |   |   | In the 115 kV control house |   |   |   |   |
| Remote | 1 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Remote | 2 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Remote | 3 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Remote | 4 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| Remote | 5 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 7 | DR7-AM12 | 1 | 1 | Voltage | 230-1 VA | 230-1 | Voltage | 230 kV control house | Identified bus | OK |
| Main | 7 | DR7-AM12 | 1 | 2 | Voltage | 230-1 VB | 230-1 | Voltage | 230 kV control house | Identified bus | OK |
| Main | 7 | DR7-AM12 | 1 | 3 | Voltage | 230-1 VC | 230-1 | Voltage | 230 kV control house | Identified bus | OK |
| Main | 7 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 7 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 7 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 7 | DR7-AM12 | 3 | 7 | Current | 2302 IA | 2302 | Current | 230 kV control house | Required | OK |
| Main | 7 | DR7-AM12 | 3 | 8 | Current | 2302 IB | 2302 | Current | 230 kV control house | Required | OK |
| Main | 7 | DR7-AM12 | 3 | 9 | Current | 2302 IC | 2302 | Current | 230 kV control house | Required | OK |
| Main | 7 | DR7-AM12 | 4 | 10 | Current | 2303 IA | 2303 | Current | 230 kV control house | Required | OK |
| Main | 7 | DR7-AM12 | 4 | 11 | Current | 2303 IB | 2303 | Current | 230 kV control house | Required | OK |
| Main | 7 | DR7-AM12 | 4 | 12 | Current | 2303 IC | 2303 | Current | 230 kV control house | Required | OK |
| Main | 8 | DR7-AM12 | 1 | 1 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 1 | 2 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 1 | 3 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 8 | DR7-AM12 | 3 | 7 | Current | T1 IA | T1 | Current | 230 kV control house | Required | OK |
| Main | 8 | DR7-AM12 | 3 | 8 | Current | T1 IB | T1 | Current | 230 kV control house | Required | OK |
| Main | 8 | DR7-AM12 | 3 | 9 | Current | T1 IC | T1 | Current | 230 kV control house | Required | OK |
| Main | 8 | DR7-AM12 | 4 | 10 | Current | 2302 IN | 2302 | Residual | 230 kV control house | Desirable D2 | OK |
| Main | 8 | DR7-AM12 | 4 | 11 | Current | 2303 IN | 2303 | Residual | 230 kV control house | Desirable D2 | OK |
| Main | 8 | DR7-AM12 | 4 | 12 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Remote | 1 | DR7-AM12 | 1 | 1 | Voltage | 115-1 VA | 115-1 | Voltage | 115 kV control house | Identified bus | OK |
| Remote | 1 | DR7-AM12 | 1 | 2 | Voltage | 115-1 VB | 115-1 | Voltage | 115 kV control house | Identified bus | OK |
| Remote | 1 | DR7-AM12 | 1 | 3 | Voltage | 115-1 VC | 115-1 | Voltage | 115 kV control house | Identified bus | OK |
| Remote | 1 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Remote | 1 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |

… (85 more rows in the original file)

**Sheet: VIC**

| Victory (VIC): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 1, 5 October 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 9U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 125 Vdc. Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | Station clock B122 output to the processor panel IRIG-B input |   |   |   |   |   |   |   |   |   |
| Circuit |   | Panel copper Ethernet to the station router, 2 Mbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | None |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C6 | Main chassis, 6 slot, 4U |   |   |   | In the control house |   |   |   |   |
| Main | 1 | DR7-P3 | Processor, standard |   |   |   | Processor |   |   |   |   |
| Main | 2 | DR7-ST960-F3 | Encrypted storage, 960 GB |   |   |   | All records (no mirror) |   |   |   |   |
| Main | 3 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 4 | DR7-AC12 | Analog card, 12 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 5 | DR7-DI32-125 | Status card, 32 inputs, 125 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 6 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 3 | DR7-AM12 | 1 | 1 | Voltage | 115-1 VA | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 1 | 2 | Voltage | 115-1 VB | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 1 | 3 | Voltage | 115-1 VC | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 2 | 4 | Voltage | 115-2 VA | 115-2 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 2 | 5 | Voltage | 115-2 VB | 115-2 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 2 | 6 | Voltage | 115-2 VC | 115-2 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 3 | 7 | Current | K102 IA | K102 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 3 | 8 | Current | K102 IB | K102 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 3 | 9 | Current | K102 IC | K102 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 10 | Current | V601 IA | V601 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 11 | Current | V601 IB | V601 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 12 | Current | V601 IC | V601 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 1 | 1 | Current | V602 IA | V602 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 1 | 2 | Current | V602 IB | V602 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 1 | 3 | Current | V602 IC | V602 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 2 | 4 | Current | V603 IA | V603 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 2 | 5 | Current | V603 IB | V603 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 2 | 6 | Current | V603 IC | V603 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 3 | 7 | Current | V604 IA | V604 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 3 | 8 | Current | V604 IB | V604 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 3 | 9 | Current | V604 IC | V604 | Current | Control house | Required | OK |
| Main | 4 | DR7-AC12 | 4 | 10 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AC12 | 4 | 11 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AC12 | 4 | 12 | Current | Not assigned | - | - | - | Free, not sampled | - |
| 3. Status inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Class | Input | Wetting | Contact | Device | Source | Terminals | Control house | Check |
| Main | 5 | DR7-DI32-125 | A | 1 | 125 Vdc | Breaker position 52a | K102 | Att. A | TB21-1/2 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 2 | 125 Vdc | Breaker position 52a | V601 | Att. A | TB21-7/8 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 3 | 125 Vdc | Breaker position 52a | V602 | Att. A | TB21-13/14 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 4 | 125 Vdc | Breaker position 52a | V603 | Att. A | TB21-19/20 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 5 | 125 Vdc | Breaker position 52a | V604 | Att. A | TB21-25/26 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 6 | 125 Vdc | Breaker position 52a | BT12 | Att. A | TB21-31/32 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 7 | 125 Vdc | Primary relay trip 21P | K102 | Att. A | TB21-37/38 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 8 | 125 Vdc | Secondary relay trip 21S | K102 | Att. A | TB21-39/40 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 9 | 125 Vdc | Primary relay trip 21P | V601 | Att. A | TB21-43/44 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 10 | 125 Vdc | Secondary relay trip 21S | V601 | Att. A | TB21-45/46 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 11 | 125 Vdc | Primary relay trip 21P | V602 | Att. A | TB22-1/2 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 12 | 125 Vdc | Secondary relay trip 21S | V602 | Att. A | TB22-3/4 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 13 | 125 Vdc | Primary relay trip 21P | V603 | Att. A | TB22-7/8 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 14 | 125 Vdc | Secondary relay trip 21S | V603 | Att. A | TB22-9/10 | Control house | OK |
| Main | 5 | DR7-DI32-125 | A | 15 | 125 Vdc | Primary relay trip 21P | V604 | Att. A | TB22-13/14 | Control house | OK |

… (17 more rows in the original file)

**Sheet: LUN**

| Lunenburg Road (LUN): build sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Module by slot, then every analog and status input. Change a part number here and the module list, storage and checks follow. |   |   |   |   |   |   |   |   |   |   |   |
| Delivery |   | Lot 1, 5 October 2026 |   |   |   |   |   |   |   |   |   |
| Free rack space |   | 4U |   |   |   |   |   |   |   |   |   |
| Station battery |   | 48 Vdc (no 125 Vdc on site). Two feeds to the dual supply. |   |   |   |   |   |   |   |   |   |
| Time |   | Station clock B122 output to the processor panel IRIG-B input |   |   |   |   |   |   |   |   |   |
| Circuit |   | Panel copper Ethernet to the station router, 2 Mbit/s |   |   |   |   |   |   |   |   |   |
| Fiber |   | None |   |   |   |   |   |   |   |   |   |
| 1. Modules by slot |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Part number | Description |   |   |   | What it does here |   |   |   |   |
| Main | - | DR7-C6 | Main chassis, 6 slot, 4U |   |   |   | In the control house |   |   |   |   |
| Main | 1 | DR7-P3 | Processor, standard |   |   |   | Processor |   |   |   |   |
| Main | 2 | DR7-ST960-F3 | Encrypted storage, 960 GB |   |   |   | All records (no mirror) |   |   |   |   |
| Main | 3 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 4 | DR7-AM12 | Analog card, 6 voltage + 6 current inputs, 5 A |   |   |   | See analog inputs below |   |   |   |   |
| Main | 5 | DR7-DI32-048 | Status card, 32 inputs, 48 Vdc |   |   |   | See status inputs below |   |   |   |   |
| Main | 6 | (empty) | Filler plate |   |   |   | Free |   |   |   |   |
| 2. Analog inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Bank | Input | Bank type | Signal | Line, bus or transformer | Quantity | Where it terminates | Basis | Check |
| Main | 3 | DR7-AM12 | 1 | 1 | Voltage | 115-1 VA | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 1 | 2 | Voltage | 115-1 VB | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 1 | 3 | Voltage | 115-1 VC | 115-1 | Voltage | Control house | Identified bus | OK |
| Main | 3 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 3 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 3 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 3 | DR7-AM12 | 3 | 7 | Current | K104 IA | K104 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 3 | 8 | Current | K104 IB | K104 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 3 | 9 | Current | K104 IC | K104 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 10 | Current | N701 IA | N701 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 11 | Current | N701 IB | N701 | Current | Control house | Required | OK |
| Main | 3 | DR7-AM12 | 4 | 12 | Current | N701 IC | N701 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 1 | 1 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 1 | 2 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 1 | 3 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 2 | 4 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 2 | 5 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 2 | 6 | Voltage | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 3 | 7 | Current | N702 IA | N702 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 8 | Current | N702 IB | N702 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 3 | 9 | Current | N702 IC | N702 | Current | Control house | Required | OK |
| Main | 4 | DR7-AM12 | 4 | 10 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 4 | 11 | Current | Not assigned | - | - | - | Free, not sampled | - |
| Main | 4 | DR7-AM12 | 4 | 12 | Current | Not assigned | - | - | - | Free, not sampled | - |
| 3. Status inputs |   |   |   |   |   |   |   |   |   |   |   |
| Chassis | Slot | Card | Class | Input | Wetting | Contact | Device | Source | Terminals | Control house | Check |
| Main | 5 | DR7-DI32-048 | A | 1 | 48 Vdc | Breaker position 52a | K104 | Att. A | TB21-1/2 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 2 | 48 Vdc | Breaker position 52a | N701 | Att. A | TB21-7/8 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 3 | 48 Vdc | Breaker position 52a | N702 | Att. A | TB21-13/14 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 4 | 48 Vdc | Primary relay trip 21P | K104 | Att. A | TB21-19/20 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 5 | 48 Vdc | Secondary relay trip 21S | K104 | Att. A | TB21-21/22 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 6 | 48 Vdc | Primary relay trip 21P | N701 | Att. A | TB21-25/26 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 7 | 48 Vdc | Secondary relay trip 21S | N701 | Att. A | TB21-27/28 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 8 | 48 Vdc | Primary relay trip 21P | N702 | Att. A | TB21-31/32 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 9 | 48 Vdc | Secondary relay trip 21S | N702 | Att. A | TB21-33/34 | Control house | OK |
| Main | 5 | DR7-DI32-048 | A | 10 | 48 Vdc | Bus differential trip 87B | 115-1 | Att. A | TB22-1/2 | Control house | OK |
| Main | 5 | DR7-DI32-048 | B | 11 | 48 Vdc | Breaker failure lockout 86BF | K104 | Att. A | TB21-3/4 | Control house | OK |
| Main | 5 | DR7-DI32-048 | B | 12 | 48 Vdc | Trip coil 1 monitor | K104 | Att. A | TB21-5/6 | Control house | OK |
| Main | 5 | DR7-DI32-048 | B | 13 | 48 Vdc | Breaker failure lockout 86BF | N701 | Att. A | TB21-9/10 | Control house | OK |
| Main | 5 | DR7-DI32-048 | B | 14 | 48 Vdc | Trip coil 1 monitor | N701 | Att. A | TB21-11/12 | Control house | OK |
| Main | 5 | DR7-DI32-048 | B | 15 | 48 Vdc | Breaker failure lockout 86BF | N702 | Att. A | TB21-15/16 | Control house | OK |

… (17 more rows in the original file)

**Sheet: Scope**

| What has to be monitored |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| RFP 3.1 to 3.4, Attachment A and Addendum 1, tested against PRC-002 Requirement R3 |   |   |   |   |   |   |   |   |   |   |
| 1. Lines, transformers and other elements |   |   |   |   |   |   |   |   |   |   |
| Station | Element | Type | kV | Bus or position | Remote terminal | Low side kV | At an identified bus? | CT sets | Monitor? | Reason |
| MOL | 3410 | Transmission line | 345 | Bay 1 | Stannard Gap (STG) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | 3411 | Transmission line | 345 | Bay 1 | Stannard Gap (STG) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | 3420 | Transmission line | 345 | Bay 2 | Deerfield Notch (Tri-River Electric) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | 3430 | Transmission line | 345 | Bay 3 | Upper Ammo (White Hills Power) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | T1 | Transformer | 345 | Bay 2 | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 345 kV side. |
| MOL | T2 | Transformer | 345 | Bay 3 | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 345 kV side. |
| MOL | Bay 4 | Spare position | 345 | Bay 4, breakers 45 and 46 | - | - | Yes | 1 | No | Position is taken by line 3521 (next row). |
| MOL | 3521 | Transmission line | 345 | Bay 4, breakers 45 and 46 | Hollow Brook (HBK) | - | Yes | 1 | Yes | Added by Addendum 1. Energization planned 14 August 2026. 345 kV line: required. |
| MOL | R1 | Shunt reactor | 345 | Bay 1, on 3410 | - | - | Yes | 1 | No | Shunt reactors are not in PRC-002 R3, which lists lines and transformers only. |
| MOL | K101 | Transmission line | 115 | 115-1 | Granby | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | K102 | Transmission line | 115 | 115-1 | Victory (VIC) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | K103 | Transmission line | 115 | 115-2 | East Haven | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | K104 | Transmission line | 115 | 115-2 | Lunenburg Road (LUN) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| MOL | T3 | Transformer | 115 | 115-2 | - | 34.5 | Yes | 1 | No | Low side 34.5 kV is below 100 kV. Not in PRC-002 R3. |
| MOL | C1 | Capacitor bank | 115 | 115-1 | - | - | Yes | 1 | No | Capacitor banks are not in PRC-002 R3, which lists lines and transformers only. |
| MOL | BT-12 | Bus tie | 115 | 115-1 to 115-2 | - | - | Yes | 1 | No | Bus ties are not in PRC-002 R3, which lists lines and transformers only. |
| MOL | 34G1 | Distribution feeder | 34.5 | 34.5-1 | Concord village | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| MOL | 34G2 | Distribution feeder | 34.5 | 34.5-1 | Kirby | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| HBK | 3470 | Transmission line | 345 | Bay 1 | Crescent Range (White Hills Power) | - | Yes | 2 | Yes | Line at an identified bus: required. Both CT sets taken in (RFP 3.3). |
| HBK | 3480 | Transmission line | 345 | Bay 2 | Pontook (Tri-River Electric) | - | Yes | 2 | Yes | Line at an identified bus: required. Both CT sets taken in (RFP 3.3). |
| HBK | 3521 | Transmission line | 345 | Bay 3, breakers 31 and 32 | Moose Ledge (MOL) | - | Yes | 1 | Yes | Added by Addendum 1. Energization planned 14 August 2026. 345 kV line: required. |
| HBK | T1 | Transformer | 345 | Bay 2 | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 345 kV side. |
| HBK | H201 | Transmission line | 115 | 115-1 | Guildhall (GLD) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| HBK | H202 | Transmission line | 115 | 115-1 | Gilman Mill | - | Yes | 1 | Yes | Line at an identified bus: required. |
| HBK | H203 | Transmission line | 115 | 115-1 | Dalton | - | Yes | 1 | Yes | Line at an identified bus: required. |
| HBK | T2 | Transformer | 115 | 115-1 | - | 12.47 | Yes | 1 | No | Low side 12.47 kV is below 100 kV. Not in PRC-002 R3. |
| HBK | 12H1 | Distribution feeder | 12.47 | 12.5-1 | Lunenburg village | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| STG | 3410 | Transmission line | 345 | Bay 1 | Moose Ledge (MOL) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| STG | 3411 | Transmission line | 345 | Bay 2 | Moose Ledge (MOL) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| STG | 3450 | Transmission line | 345 | Bay 3 | Orange Heights (Central Vermont Grid) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| STG | T1 | Transformer | 345 | Bay 3 | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 345 kV side. |
| STG | S301 | Transmission line | 115 | 115-1 | Hardwick Lake | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| STG | S302 | Transmission line | 115 | 115-1 | Danville | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| STG | S303 | Transmission line | 115 | 115-1 | Cabot Plains | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| STG | C1 | Capacitor bank | 115 | 115-1 | - | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| BNF | 2301 | Transmission line | 230 | 230-N | Monroe Dam (Tri-River Electric) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| BNF | 2302 | Transmission line | 230 | 230-S | Guildhall (GLD) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| BNF | T1 | Transformer | 230 | 230-N | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 230 kV side. |
| BNF | T2 | Transformer | 230 | 230-S | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 230 kV side. |
| BNF | B401 | Transmission line | 115 | 115-1 | Ryegate | - | Yes | 1 | Yes | Line at an identified bus: required. |
| BNF | B402 | Transmission line | 115 | 115-1 | McIndoe | - | Yes | 1 | Yes | Line at an identified bus: required. |
| BNF | T3 | Transformer | 115 | 115-1 | - | 46 | Yes | 1 | No | Low side 46 kV is below 100 kV. Not in PRC-002 R3. |
| BNF | 230-BT | Bus tie | 230 | 230-N to 230-S | - | - | Yes | 1 | No | Bus ties are not in PRC-002 R3, which lists lines and transformers only. |
| BNF | 46B1 | Distribution feeder | 46 | 46-1 | Barnet Center | - | No | 1 | No | Its bus is not an identified bus. Outside RFP 3.1. |
| GLD | 2302 | Transmission line | 230 | 230-1 | Barnet Falls (BNF) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | 2303 | Transmission line | 230 | 230-1 | Northumberland (White Hills Power) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | T1 | Transformer | 230 | 230-1 | - | 115 | Yes | 1 | Yes | Low side 115 kV is 100 kV or above: required. CTs on the 230 kV side. |
| GLD | H201 | Transmission line | 115 | 115-1 | Hollow Brook (HBK) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | G501 | Transmission line | 115 | 115-1 | Maidstone | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | G502 | Transmission line | 115 | 115-1 | Granby | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | G503 | Transmission line | 115 | 115-1 | Stratford Bog | - | Yes | 1 | Yes | Line at an identified bus: required. |
| GLD | T2 | Transformer | 115 | 115-1 | - | 34.5 | Yes | 1 | No | Low side 34.5 kV is below 100 kV. Not in PRC-002 R3. |
| GLD | C1 | Capacitor bank | 115 | 115-1 | - | - | Yes | 1 | No | Capacitor banks are not in PRC-002 R3, which lists lines and transformers only. |
| VIC | K102 | Transmission line | 115 | 115-1 | Moose Ledge (MOL) | - | Yes | 1 | Yes | Line at an identified bus: required. |
| VIC | V601 | Transmission line | 115 | 115-1 | Burke Hollow | - | Yes | 1 | Yes | Line at an identified bus: required. |
| VIC | V602 | Transmission line | 115 | 115-1 | Granby | - | Yes | 1 | Yes | Line at an identified bus: required. |

… (47 more rows in the original file)

**Sheet: Impact rating**

| Station impact rating on the delivery date (RFP 4.2) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| NERC CIP-002 Attachment 1, criterion 2.5: 200 to 499 kV stations connected to three or more other stations with a line weight above 3,000 |   |   |   |   |   |   |   |   |
| Item | Unit | MOL | HBK | STG | BNF | GLD | VIC | LUN |
| Rating in Attachment A (reviewed 18 Nov 2024) |   | Medium | Low | Low | Low | Low | Low | Low |
| Lines at 300 to 499 kV on the delivery date | lines | 5 | 3 | 3 | 0 | 0 | 0 | 0 |
| Lines at 200 to 299 kV on the delivery date | lines | 0 | 0 | 0 | 2 | 2 | 0 | 0 |
| Total line weight |   | 6500 | 3900 | 3900 | 1400 | 1400 | 0 | 0 |
| Other stations connected at 200 kV or higher | stations | 4 | 3 | 2 | 2 | 2 | 0 | 0 |
| Rating on the delivery date |   | Medium | Medium | Low | Low | Low | Low | Low |
| Changed from Attachment A? |   | same | CHANGED | same | same | same | same | same |
| Before line 3521: total line weight |   | 5200 | 2600 | 3900 | 1400 | 1400 | 0 | 0 |
| Before line 3521: other stations connected | stations | 3 | 2 | 2 | 2 | 2 | 0 | 0 |
| Neighboring stations counted (Attachments A and C, Addendum 1) |   |   |   |   |   |   |   |   |
| MOL | Stannard Gap (two lines, one station), Deerfield Notch, Upper Ammo, and Hollow Brook from 14 August 2026. |   |   |   |   |   |   |   |
| HBK | Crescent Range, Pontook, and Moose Ledge from 14 August 2026. Three 345 kV lines to three stations: 3,900, above 3,000. Delivery is 16 November 2026, so RFP 4.2 applies: secure platform and mirrored storage are furnished. |   |   |   |   |   |   |   |
| STG | Moose Ledge (two lines, one station) and Orange Heights. Weight 3,900, but only two other stations, so it stays Low. |   |   |   |   |   |   |   |
| BNF | Monroe Dam and Guildhall. Weight 1,400. |   |   |   |   |   |   |   |
| GLD | Barnet Falls and Northumberland. Weight 1,400. |   |   |   |   |   |   |   |
| VIC, LUN | Nothing at 200 kV or above. |   |   |   |   |   |   |   |
| RFP 4.3 rules out the other routes to a Medium rating (generation, IROL, nuclear interface, remedial action scheme, load shedding, control center). No station operates at 500 kV. The rating of Moose Ledge does not change. |   |   |   |   |   |   |   |   |

**Sheet: Computed channels**

| Computed channels |   |   |   |
|---|---|---|---|
| Sums the processor makes from sampled inputs. They trigger and appear in fault and dynamic records, use no throughput and are not in the continuous record (guide section 3). |   |   |   |
| Station | Channel | Kind | Sum of |
| MOL | T1 IN (computed) | Residual | T1 IA + T1 IB + T1 IC |
| MOL | T2 IN (computed) | Residual | T2 IA + T2 IB + T2 IC |
| MOL | K101 IN (computed) | Residual | K101 IA + K101 IB + K101 IC |
| MOL | K102 IN (computed) | Residual | K102 IA + K102 IB + K102 IC |
| MOL | K103 IN (computed) | Residual | K103 IA + K103 IB + K103 IC |
| MOL | K104 IN (computed) | Residual | K104 IA + K104 IB + K104 IC |
| HBK | 3470 IA total | Line phase current | 3470 IA set 1 + 3470 IA set 2 |
| HBK | 3470 IB total | Line phase current | 3470 IB set 1 + 3470 IB set 2 |
| HBK | 3470 IC total | Line phase current | 3470 IC set 1 + 3470 IC set 2 |
| HBK | 3480 IA total | Line phase current | 3480 IA set 1 + 3480 IA set 2 |
| HBK | 3480 IB total | Line phase current | 3480 IB set 1 + 3480 IB set 2 |
| HBK | 3480 IC total | Line phase current | 3480 IC set 1 + 3480 IC set 2 |
| HBK | T1 IN (computed) | Residual | T1 IA + T1 IB + T1 IC |
| HBK | H201 IN (computed) | Residual | H201 IA + H201 IB + H201 IC |
| HBK | H202 IN (computed) | Residual | H202 IA + H202 IB + H202 IC |
| HBK | H203 IN (computed) | Residual | H203 IA + H203 IB + H203 IC |
| STG | T1 IN (computed) | Residual | T1 IA + T1 IB + T1 IC |
| BNF | T1 IN (computed) | Residual | T1 IA + T1 IB + T1 IC |
| BNF | T2 IN (computed) | Residual | T2 IA + T2 IB + T2 IC |
| BNF | B401 IN (computed) | Residual | B401 IA + B401 IB + B401 IC |
| BNF | B402 IN (computed) | Residual | B402 IA + B402 IB + B402 IC |
| GLD | T1 IN (computed) | Residual | T1 IA + T1 IB + T1 IC |
| GLD | H201 IN (computed) | Residual | H201 IA + H201 IB + H201 IC |
| GLD | G501 IN (computed) | Residual | G501 IA + G501 IB + G501 IC |
| GLD | G502 IN (computed) | Residual | G502 IA + G502 IB + G502 IC |
| GLD | G503 IN (computed) | Residual | G503 IA + G503 IB + G503 IC |
| VIC | K102 IN (computed) | Residual | K102 IA + K102 IB + K102 IC |
| VIC | V601 IN (computed) | Residual | V601 IA + V601 IB + V601 IC |
| VIC | V602 IN (computed) | Residual | V602 IA + V602 IB + V602 IC |
| VIC | V603 IN (computed) | Residual | V603 IA + V603 IB + V603 IC |
| VIC | V604 IN (computed) | Residual | V604 IA + V604 IB + V604 IC |
| LUN | K104 IN (computed) | Residual | K104 IA + K104 IB + K104 IC |
| LUN | N701 IN (computed) | Residual | N701 IA + N701 IB + N701 IC |
| LUN | N702 IN (computed) | Residual | N702 IA + N702 IB + N702 IC |
| Lines with a wired residual (desirable D2) need no computed residual. At Hollow Brook the two breaker CT sets of lines 3470 and 3480 are wired separately and summed here; the summed phase currents also feed the line phasors in the Hollow Brook synchrophasor stream. |   |   |   |

**Sheet: Storage &amp; throughput**

| Storage and throughput |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Continuous record kept as FLOAT32 COMTRADE files, uncompressed, all assigned inputs, 14 days (RFP 3.5) |   |   |   |   |   |   |   |   |
| Item | Unit | MOL | HBK | STG | BNF | GLD | VIC | LUN |
| Analog inputs assigned | inputs | 50 | 39 | 21 | 29 | 29 | 21 | 12 |
| Status inputs assigned | inputs | 42 | 28 | 16 | 22 | 48 | 18 | 20 |
| Samples per cycle |   | 64 | 128 | 128 | 64 | 64 | 64 | 64 |
| Sampling rate | samples/s | 3840 | 7680 | 7680 | 3840 | 3840 | 3840 | 3840 |
| Processor |   | DR7-P5S | DR7-P5S | DR7-P5S | DR7-P5S | DR7-P3 | DR7-P3 | DR7-P3 |
| Throughput used | samples/s | 192000 | 299520 | 161280 | 111360 | 111360 | 80640 | 46080 |
| Throughput limit | samples/s | 368640 | 368640 | 368640 | 368640 | 184320 | 184320 | 184320 |
| Throughput used | % | 0.5208 | 0.8125 | 0.4375 | 0.3021 | 0.6042 | 0.4375 | 0.25 |
| Throughput result |   | OK | OK | OK | OK | OK | OK | OK |
| Computed channels used (48 maximum) | channels | 6 | 10 | 1 | 4 | 5 | 5 | 3 |
| Bytes per sample | bytes | 214 | 168 | 94 | 128 | 130 | 96 | 60 |
| Continuous record per day | GB/day | 71.0001 | 111.477 | 62.3739 | 42.4673 | 43.1309 | 31.8505 | 19.9066 |
| Continuous record for 14 days | GB | 994.001 | 1560.67 | 873.234 | 594.543 | 603.832 | 445.907 | 278.692 |
| Storage module |   | DR7-ST1920-F3 | DR7-ST1920-F3 | DR7-ST1920-F3 | DR7-ST960-F3 | DR7-ST960-F3 | DR7-ST960-F3 | DR7-ST960-F3 |
| Label capacity | GB | 1920 | 1920 | 1920 | 960 | 960 | 960 | 960 |
| Usable, 90 percent | GB | 1728 | 1728 | 1728 | 864 | 864 | 864 | 864 |
| Left for the continuous record after 120 GB | GB | 1608 | 1608 | 1608 | 744 | 744 | 744 | 744 |
| Share of that used | % | 0.6182 | 0.9706 | 0.5431 | 0.7991 | 0.8116 | 0.5993 | 0.3746 |
| Days held | days | 22.6479 | 14.4245 | 25.78 | 17.5194 | 17.2498 | 23.3591 | 37.3746 |
| Storage result |   | OK | OK | OK | OK | OK | OK | OK |
| Storage modules fitted | modules | 2 | 2 | 1 | 1 | 2 | 1 | 1 |
| Arrangement |   | Mirrored | Mirrored | Single | Single | Mirrored | Single | Single |
| Formula: (8 + 4 x analog inputs + 2 x status words of 16) bytes x sampling rate x 86,400 s x 14 days. Guide Table 5-1 is for BINARY files at 2 bytes per analog sample, so it is not used directly; the same formula with 2 bytes reproduces it (Rules sheet). |   |   |   |   |   |   |   |   |
| Hollow Brook holds about 14.4 days at 128 samples per cycle. Its continuous record is to be kept in short files (one hour or less), so that only time older than 14 days is overwritten. |   |   |   |   |   |   |   |   |

… (12 more sheets in the original file: Communications, Time, Encryption, Section 5 features, Module list, Compliance, Rules, Parts cost INT, Budget INT, Not offered INT, Schedule INT, Notes INT)
