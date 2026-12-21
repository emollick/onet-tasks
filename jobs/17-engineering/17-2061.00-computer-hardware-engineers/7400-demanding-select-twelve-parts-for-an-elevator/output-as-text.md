# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GC-7\_Change\_Board\_memo.docx

[Open the file](output/GC-7_Change_Board_memo.docx) · Word document, 41 KB

**Tremont & Vail Elevator Company \| Memorandum**

**To:** Rebecca Morris and the Change Board  
**From:** Controls Hardware Engineering  
**Copy:** Wanda Hunt, Adam Ellis, Mei Black, Joe Edwards  
**Date:** July 13, 2026  
**Subject: GC-7 CPU board: parts chosen, one cost approval needed**

We have chosen all twelve open parts. Together they cost **\$150.76 per board, which is \$4.76 over the \$146.00 ceiling**. They meet every Class 1 requirement, and cost is the only limit they miss. We ask the Board to approve the overrun **by Friday, July 31**. The production memory takes 26 weeks and has to be ordered by Monday, August 3 to be here for February 1.

#### What we are going with

| **Position**    | **Part (quantity if not one)** | **\$ / board** | **Why this one**                                                                       | **Backup**     |
|-----------------|--------------------------------|----------------|----------------------------------------------------------------------------------------|----------------|
| Processor       | Arrowmere AR5540-I             | 34.85          | Only one that is fast enough (236 ms against 250 ms), cool enough and the right height | None           |
| Memory          | Tessel TS4X64-I, 8 GB          | 28.60          | 7 GB left after error correction; maker supplies to 2035                               | TS4X64-A       |
| Storage         | Ostrand OS3-128H-I             | 39.60          | Finishes its writes on its own when power fails; uses 28% of its life in 12 years      | OS3-080S-I     |
| Hold-up caps    | Norikane NT35-272 (2)          | 7.10           | Last 14 years at our temperatures; 12 needed                                           | KTX35-182 (3)  |
| 5 V ceramics    | Kitamori KM1206X7R1A226K (6)   | 1.12           | Still 70.6 uF after 12 years; 60 needed                                                | SC1206X7R1A226 |
| Resistors       | Bramwell RAS0603 (214)         | 1.69           | Passed a sulfur test                                                                   | DSR0603        |
| Clock chip      | Larkfield LT3350               | 2.95           | Within 53 seconds in 90 days; 60 allowed                                               | None           |
| Field connector | Corwin CT508-24H-F-SN, tin     | 4.15           | Matches the tin plug on the harness                                                    | None           |
| Heat pad        | Marlowe MA-300-2.5             | 4.35           | Fits the gap; no silicone                                                              | None           |
| Laminate        | Ridgeway RW-175F               | 21.60          | Survives lead-free assembly; storage link loss within limit                            | SM-180P        |
| Finish          | ENIG (nickel and gold)         | 3.60           | Flat, long shelf life, no silver to corrode                                            | ENEPIG         |
| Coating         | Brightwater BW-AR20, acrylic   | 1.15           | No silicone; the depot can remove it                                                   | KP-AR3         |
| **Total**       |                                | **150.76**     |                                                                                        |                |

The clock chip, heat pad and finish each come from one source with no published supply date. Wanda should ask those three suppliers for a written commitment through 2033.

#### What we need signed: a deviation from PRS 7.1, the cost ceiling

The miss is \$4.76 per board (3.3%). Over 6,225 production boards, February 2027 through December 2033, it comes to about \$29,600. These are the options:

| **Option**                                | **\$ / board** | **Over the program, against the ceiling** | **What it means**                                                                                                                                    |
|-------------------------------------------|----------------|-------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Approve \$150.76 (recommended)**     | 150.76         | \$29,600 over                             | 8 GB of memory. Cost is the only miss.                                                                                                               |
| **B. Use 4 GB of memory instead**         | 137.36         | \$53,800 under                            | Deviates from PRS 4.3: software gets 3.5 GB; 4.0 is required. Software already peaks at 3.3 GB. The part has no backup and no published supply date. |
| C. Stock up on the discontinued 8 GB part | 146.06         | \$400 over                                | Still 6 cents over. SP-112 bars a part with an end-of-life notice.                                                                                   |
| D. Use the older AR5530-I processor       | 145.81         | \$1,200 under                             | No heat pad fits it (Class 1, not open to deviation). Supply ends June 2030.                                                                         |

**We recommend A.** B would save \$83,400 over the program compared with A. But the memory is soldered down, so a board that runs out has to be replaced in the field at about \$1,270 for the visit and a new board. Sixty-six of those, about 1 board in 100, would use up the whole saving. There is also a way to earn the overrun back: at today's quotes, buying parts for 1,000 boards at a time instead of 900 brings the board to \$143.97. SP-112 does not let us price it that way, but Wanda should pursue it.

Change Board decision: ☐ A, ceiling raised to \$150.76 ☐ B, memory requirement lowered to 3.5 GB ☐ Neither

Rebecca Morris, for the Change Board: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### What Wanda has to order, and by when

The other eleven parts are the same under A or B, so the pilot orders can go out today. Quantities do not include spares.

| **Order by**                              | **What**                                                                                                                                                                  | **Why that date**                                                                                                                                                                             |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Today, July 13**; July 17 at the latest | 40 AR5540-I processors for the pilot, factory order. The order must say date code 2628 or later.                                                                          | 11 weeks puts them here September 28; the pilot needs them October 2. Older ones are taller and would crush the heat pad, so do not take distributor stock unless the date code is confirmed. |
| **Today, July 13**                        | Reserve pilot stock: 40 each of OS3-128H-I, LT3350, connector and heat pad; 80 NT35-272; 240 ceramics; 40 Hanseo HL4-64G-I memory. Order 8,560 resistors and the coating. | Stock ships in a week. The Hanseo memory is a stand-in for the pilot only, because the Tessel part cannot arrive in time. It is discontinued but meets every Class 1 requirement.             |
| **August 3**, once signed                 | 900 TS4X64-I memory for production                                                                                                                                        | 26 weeks to February 1. If we miss it, the backup costs \$12.90 more per board.                                                                                                               |
| **August 28**                             | 40 bare boards, RW-175F with ENIG                                                                                                                                         | 5 weeks to October 2. Adam must release layout files by then.                                                                                                                                 |
| **September 28**                          | 1,800 NT35-272 caps for production                                                                                                                                        | 18 weeks to February 1.                                                                                                                                                                       |
| **September 30**                          | Everything else for the first 900 boards                                                                                                                                  | Quotes expire. First-year material, all twelve parts: about \$135,700.                                                                                                                        |

#### Joe's list from field service

| **Joe asked for**                 | **Answer**                            | **Why**                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Heavy gold on the field connector | **No, but we are fixing the problem** | The gold is not wearing through. The harness plug is tin, and tin rubbing on gold builds up black oxide. Thicker gold would do the same. GC-5 has a tin connector on the same harness: 3 connector returns in three years from 1,940 units, against 38 from 1,310 GC-6 units. We are going back to tin, which also costs \$2.75 less than the heavy gold. |
| Silicone coating against moisture | **Coating yes, silicone no**          | The dark crud is sulfur damage, not water. 31 of the 37 resistor returns came from rooms beside laundries or ejector pits. Sulfur gas gets through silicone, and silicone vapor can foul the unsealed relays on RIO-4. We chose an acrylic coating, sulfur-tested resistors and a finish without silver.                                                  |
| The biggest hold-up caps that fit | **Longer life, not bigger**           | Heat dries them out. The biggest one is 41.5 mm tall and we have 28. The ones we chose last 14 years; the GC-6 type would last 7 in this board.                                                                                                                                                                                                           |
| Leave the harness alone           | **Yes**                               | Nothing on the harness changes.                                                                                                                                                                                                                                                                                                                           |
| Count the cost of a visit         | **Yes, in the memory choice**         | His log averages \$1,136 a visit. That is why we advise against saving \$13.40 on memory.                                                                                                                                                                                                                                                                 |

**Still to prove on the pilot.** Dispatch speed was measured on a cool bench, and the memory has to refresh twice as often when hot. Mei should repeat the test hot. Adam should test the power-loss behavior and temperatures at 50 C. The calculations, backups and the reason each other part lost are in GCB-7_selection_record.xlsx.

## GCB-7\_selection\_record.xlsx

[Open the file](output/GCB-7_selection_record.xlsx) · Excel workbook, 266 KB

**Sheet: Selection**

| GCB-7 CPU board: selection record for the twelve open positions |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Against PRS-GC7-014 rev D and SP-112 issue 7. Release date 13 July 2026. Yellow cells with blue type are inputs: change a candidate or quantity here and every sheet recalculates. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Position | Pick | Maker | Part number | Qty | Unit (USD) | Per board (USD) | Key numbers against the PRS | Meets PRS? | Backup | Backup part | If the first choice dries up |
| U1 | Processor | U1-05 | Arrowmere Semiconductor | AR5540-I | 1 | 34.85 | 34.85 | Dispatch 236 ms against 250 ms, ECC on. Junction 86.2 C against 100 C. Supply to Jan 2036. | MEETS | none | none | None on the list passes. The board is tied to this processor. Maker promises supply to January 2036. |
| U2 | DRAM | U2-06 | Tessel Semiconductor | TS4X64-I | 1 | 28.6 | 28.6 | 7.0 GB after ECC against 4.0 GB. Case 87.6 C against 90 C. Maker supplies to at least 2035. | MEETS | U2-05 | TS4X64-A | Same maker, so a Tessel-wide shortage hits both. No other approved 64 Gb LPDDR4 is left. |
| U3 | Main storage | U3-06 | Ostrand Storage | OS3-128H-I | 1 | 39.6 | 39.6 | 108 TB of wear against 384 TB. Case 78.0 C against 80 C. Shutdown flush needs 0 ms of board power. | MEETS | U3-07 | OS3-080S-I | Same maker and ballout. A drop-in, but not a second source. |
| C201-C203 | Hold-up bank | C2-05 | Norikane | NT35-272 | 2 | 3.55 | 7.1 | 3,180 uF at end of life against 2,852 uF. Life 14.0 years against 12. Height 26.5 mm against 28.0 mm. | MEETS | C2-06 | KTX35-182 | Different maker. Fit all three slots. Adam: keep all three lands. |
| C310-C315 | 5 V bulk ceramic | C3-04 | Kitamori Capacitor | KM1206X7R1A226K | 6 | 0.187 | 1.122 | 70.6 uF effective after 12 years against 60 uF. Rated 125 C in 83.2 C air. | MEETS | C3-07 | SC1206X7R1A226 | Different maker, same land. Drop-in. |
| R | Chip resistors, 0603 | R-04 | Bramwell Resistive | RAS0603 series | 214 | 0.0079 | 1.6906 | Sealed high-palladium terminations. Passed the ASTM B809 sulfur test, under 1 % change. | MEETS | R-06 | DSR0603 series | Different maker. Drop-in. |
| U7 | Real-time clock | U7-04 | Larkfield Timing | LT3350 | 1 | 2.95 | 2.95 | 52.9 s in 90 days against 60 s, worst case after 12 years. | MEETS | none | none | None drops in. LT3350 is single-sourced with no published supply date. A maker change means a layout change. |
| J1 | Field wiring header | J1-06 | Corwin Interconnect | CT508-24H-F-SN | 1 | 4.15 | 4.15 | Tin on the harness's tin, screw flange, V-0. 3 J1 returns in three years from 1,940 GC-5 units with this header. | MEETS | none | none | None. Every other header fails a Class 1 requirement. Corwin publishes supply to 2035. |
| TP1 | Processor heat-path pad | TP-04 | Marlowe Materials | MA-300-2.5 | 1 | 4.35 | 4.35 | Compression 10.6% to 47.2% against 10 to 50 %. Force 128 N against 150 N. No silicone. | MEETS | none | none | None. Single-sourced with no published supply date. It is a cut pad, so stock can be held. |
| PCB | Bare board laminate | PL-04 | Ridgeway Circuit Materials | RW-175F | 1 | 21.6 | 21.6 | Tg 176 C, Td 345 C, 20 min at 288 C. PCIe loss 5.52 dB against 6.0 dB. | MEETS | PL-05 | SM-180P | Different maker. Meets loss and IPC limits. |
| FIN | Surface finish | SF-03 | Maspeth Circuits (fab) | ENIG | 1 | 3.6 | 3.6 | Flat to under 3 um against 10 um. 12 months or more bare storage, five lead-free exposures. No silver. | MEETS | SF-06 | ENEPIG | Same fab and no published date. It covers a process problem, not loss of the fab. |
| COAT | Conformal coating | CC-03 | Brightwater Coatings | BW-AR20 | 1 | 1.15 | 1.15 | No silicone. Comes off with mild solvent. UL 746E recognized. | MEETS | CC-06 | KP-AR3 | Different maker, same type. Drop-in. |
| Total |   |   |   |   |   |   | 150.76 | Ceiling \$146.00. Over by \$4.76. Class 2: needs the Change Board. | DEVIATION |   |   |   |
| Pilot substitute (SP-112 section 6) |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Position | Pick | Maker | Part number | Qty | Boards |   | Why it is allowed | Meets Class 1? |   |   |   |
| U2 | DRAM, pilot only | U2-02 | Hanseo Memory | HL4-64G-I | 40 | All 40 |   | The chosen part takes 26 weeks and cannot make the pilot. This one shares its footprint, capacity, power and temperature rating. Case 87.6 C against 90 C, ECC over all of it. Its end-of-life notice bars it from production, not from the pilot. | PASS | Board serials: | (to be entered when assigned) | SP-112 asks for the serials in this record. None are assigned in the folder. These boards stay in service, so keep the list for spares. |
| Where to look next: Evidence (value against limit), Candidates (why each lost), Cost (roll-up and options), Orders (dates), Assumptions (what was assumed and what is still open). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Evidence**

| Value against limit, position by position |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Values and limits are live links to the calculation sheets. "Margin" is always in the safe direction: positive is good. |   |   |   |   |   |   |   |   |   |
| Position | Requirement | Value | Limit | Unit | Sense | Margin | PRS | Source of the numbers | Result |
| U1 | Dispatch cycle, 99.9th percentile, ECC on | 236 | 250 | ms | at most | 13.9998 | 4.1 | Bench CSV, run R3109 (AR5540-I, in-line ECC, 8 cars, 60 landings); Processor sheet | PASS |
| U1 | Junction temperature at 50 C cabinet | 86.2474 | 100 | C | at most | 13.7526 | 5.2 | Extract 1 (6.8 W, 0.90 K/W, 105 C); TR-0388 section 4; Thermal sheet | PASS |
| U1 | Force on lid, worst case | 128.208 | 150 | N | at most | 21.7924 | 6.7 | Extracts 1 and 10; ME-7-011 sheet 2; PCN 26-0417 for height | PASS |
| U1 | Supply promised to | 2036-01-31 | 2033-12-31 |   | at least | 761 | 7.3 | Extract 1, longevity program | PASS |
| U2 | Memory left after ECC | 7 | 4 | GB | at least | 3 | 4.3 | Extracts 1 and 3; Memory sheet | PASS |
| U2 | Case temperature | 87.5765 | 90 | C | at most | 2.4235 | 5.2 | Extract 3 (1.1 W, 4.0 K/W, 95 C); TR-0388 Zone A | PASS |
| U2 | Supply promised to | 2035-12-31 | 2033-12-31 |   | at least | 730 | 7.3 | Extract 3, Tessel longevity program ("at least 2035", read as year end) | PASS |
| U3 | User storage | 128 | 40 | GB | at least | 88 | 4.4 | Extract 4 | PASS |
| U3 | NAND writes over 12 years | 107.691 | 384 | TB | at most | 276.31 | 4.5 | GC-6 write log, June 2026, scaled to 8 cars and 10 Hz; extract 4; Storage sheet | PASS |
| U3 | Board power needed to finish a flush | 0 | 25 | ms | at most | 25 | 4.7 | Extract 4 note d. Limit is what is left of the 40 ms ride-through after 15 ms detection | PASS |
| U3 | Case temperature | 77.9793 | 80 | C | at most | 2.0207 | 5.2 | Extract 4 (1.7 W, 3.5 K/W, 85 C); TR-0388 Zone C | PASS |
| U3 | Supply promised to | 2034-12-31 | 2033-12-31 |   | at least | 365 | 7.3 | Extract 4, I-suffix longevity (2034, read as year end) | PASS |
| C201-C203 | Bank at end of life, cold, low tolerance | 3179.52 | 2852.07 | uF | at least | 327.451 | 4.6, 4.7 | Extract 5; PRS Appendix A (21.6 V, 10.0 V, 88 %); HoldUp sheet | PASS |
| C201-C203 | Ride-through at end of life | 44.5925 | 40 | ms | at least | 4.5925 | 4.6 | HoldUp sheet | PASS |
| C201-C203 | Life over the temperature profile | 13.9682 | 12 | years | at least | 1.9682 | 5.1 | Extract 5 (2,500 h at 125 C); PRS 3.2; TR-0388 Zone B; 10-degree rule | PASS |
| C201-C203 | Height | 26.5 | 28 | mm | at most | 1.5 | 6.1 | Extract 5 | PASS |
| C310-C315 | Effective capacitance after 12 years | 70.6416 | 60 | uF | at least | 10.6416 | 4.9 | Extracts 1 and 6; Ceramics sheet | PASS |
| C310-C315 | Air at the part | 83.1765 | 120 | C | at most | 36.8235 | 5.2 | Extract 6 (X7R, 125 C); TR-0388 Zone A | PASS |
| R | Change after 1,000 h in sulfur, 105 C | 0.01 | n/a |   |   |   | 3.4 | Extract 7: ASTM B809, "under 1 %". The PRS sets no number. The requirement is no corrosion failures in service | info |
| R | Air at the part | 83.1765 | 150 | C | at most | 66.8235 | 5.2 | BL-7-03 (155 C); TR-0388 Zone A | PASS |
| U7 | Clock error in 90 days | 52.8768 | 60 | s | at most | 7.1232 | 4.8 | Extract 8; Clock sheet | PASS |
| U7 | Air at the part | 72.0293 | 80 | C | at most | 7.9707 | 5.2 | Extract 8 (85 C); TR-0388 Zone C | PASS |
| J1 | Contact resistance as delivered | 6 | 20 | mohm | at most | 14 | 5.3 | Extract 9. That it stays there for 12 years rests on the GC-5 field record (Returns sheet), not on a test | PASS |
| J1 | J1 returns per 1,000 unit-years, tin header | 0.5155 | 12.612 |   | at most | 12.0966 | 5.3 | Returns log. "Limit" here is the GC-6 gold-flash rate, for comparison | PASS |
| J1 | Supply promised to | 2035-12-31 | 2033-12-31 |   | at least | 730 | 7.3 | Extract 9 (2035, read as year end) | PASS |
| TP1 | Least compression | 0.1064 | 0.1 | % | at least | 0.0064 | 6.7 | ME-7-011 sheet 2; extract 10; PCN 26-0417; HeatPad sheet | PASS |
| TP1 | Most compression | 0.4717 | 0.5 | % | at most | 0.0283 | 6.7 | As above | PASS |
| PCB | Glass transition | 176 | 170 | C | at least | 6 | 6.4 | Extract 11; IPC-4101/126 | PASS |
| PCB | Decomposition temperature | 345 | 340 | C | at least | 5 | 6.4 | As above | PASS |
| PCB | Z expansion, 50 to 260 C | 0.027 | 0.03 | % | at most | 0.003 | 6.4 | As above | PASS |
| PCB | Time at 288 C | 20 | 15 | min | at least | 5 | 6.4 | As above | PASS |
| PCB | PCIe trace and via loss | 5.524 | 6 | dB | at most | 0.476 | 6.8 | Extract 11; ME-7-011 note 5 (7.8 in, four vias) | PASS |
| FIN | Co-planarity | 3 | 10 | um | at most | 7 | 6.5 | Extract 12 | PASS |
| FIN | Bare-board storage | 12 | 12 | months | at least | 0 | 6.5 | Extract 12 | PASS |
| FIN | Lead-free exposures | 5 | 3 |   | at least | 2 | 6.5 | Extract 12; PRS Appendix A | PASS |
| COAT | Coating service temperature, worst spot | 86.2474 | 120 | C | at most | 33.7526 | 5.2 | Extract 12 (125 C). Board at U1 taken as hot as the junction | PASS |
| All | Material cost of the twelve positions | 150.76 | 146 | USD | at most | -4.76 | 7.1 | BL-7-03 quotes; SP-112 section 4; Cost sheet. Class 2, deviation requested | DEVIATION |
| Yes/no properties (sulfur test, silicone, flange, V-0, rework, probe access) are on the Materials sheet. |   |   |   |   |   |   |   |   |   |

**Sheet: Candidates**

| All 77 candidates: verdict and reason |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices, lead times and stock from BL-7-03 (22 May 2026). Verdict is live. Reasons carry live numbers, but the argument is the one made at release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | ID | Maker | Part number | Description | Qty / board | AVL | USD @500 | USD @1k | USD @10k | Pieces / year | Price applied | USD / board | Against chosen | Lead (wk) | Stock |
| U1 | U1-01 | Calder Micro | CM-1450E | SoC, x86-64 quad, 1.8 GHz | 1 | Approved | 61 | 58.5 | 55 | 900 | 61 | 61 | 26.15 | 12 | 0 |
| U1 | U1-02 | Nexford Semiconductor | NX-6480-I | SoC, 2x A76 + 4x A55, 2.2/1.8 GHz | 1 | Approved | 31.4 | 29.9 | 27.2 | 900 | 31.4 | 31.4 | -3.45 | 10 | 220 |
| U1 | U1-03 | Arrowmere Semiconductor | AR5530-I | SoC, quad A55, 1.8 GHz | 1 | Approved | 29.9 | 28.4 | 26.1 | 900 | 29.9 | 29.9 | -4.95 | 9 | 400 |
| U1 | U1-04 | Pellworth Devices | P8M-Q72-I | SoC, quad A72, 1.6 GHz | 1 | Approved | 33.2 | 31.6 | 29.5 | 900 | 33.2 | 33.2 | -1.65 | 11 | 90 |
| U1 | U1-05 | Arrowmere Semiconductor | AR5540-I | SoC, quad A55, 2.0 GHz | 1 | Approved | 34.85 | 33.1 | 30.4 | 900 | 34.85 | 34.85 | 0 | 11 | 130 |
| U1 | U1-06 | Calder Micro | LX-322-I | SoC, dual A55, 1.8 GHz | 1 | Approved | 22.6 | 21.35 | 19.8 | 900 | 22.6 | 22.6 | -12.25 | 8 | 600 |
| U2 | U2-01 | Hanseo Memory | HL4-32G-I | LPDDR4-3200 32 Gb (4 GB) x32, 200-ball | 1 | Approved | 15.2 | 14.45 | 13.3 | 900 | 15.2 | 15.2 | -13.4 | 9 | 2100 |
| U2 | U2-02 | Hanseo Memory | HL4-64G-I | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 1 | Approved | 23.9 | 22.8 | 21.2 | 900 | 23.9 | 23.9 | -4.7 | 8 | 1400 |
| U2 | U2-03 | Winmark Memory | WM4L48-IT | LPDDR4-3200 48 Gb (6 GB) x32, 200-ball | 1 | Approved | 20.4 | 19.5 | 18.1 | 900 | 20.4 | 20.4 | -8.2 | 8 | 950 |
| U2 | U2-04 | Hanseo Memory | HL4-64G-C | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 1 | Approved | 21.9 | 20.9 | 19.4 | 900 | 21.9 | 21.9 | -6.7 | 6 | 3800 |
| U2 | U2-05 | Tessel Semiconductor | TS4X64-A | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball, automotive | 1 | Approved | 41.5 | 39.8 | 37.5 | 900 | 41.5 | 41.5 | 12.9 | 16 | 12 |
| U2 | U2-06 | Tessel Semiconductor | TS4X64-I | LPDDR4-3200 64 Gb (8 GB) x32, 200-ball | 1 | Approved | 28.6 | 27.3 | 25.6 | 900 | 28.6 | 28.6 | 0 | 26 | 0 |
| U2 | U2-07 | Winmark Memory | WM4D72-IT (set of 5) | DDR4-2666 x72 set, 8 GB + ECC | 1 | Approved | 36 | 34.4 | 32 | 900 | 36 | 36 | 7.4 | 10 | 500 |
| U3 | U3-01 | Corvid Flash | CE-64T-I | eMMC 5.1, 64 GB, 3D TLC | 1 | Approved | 17.9 | 17 | 15.9 | 900 | 17.9 | 17.9 | -21.7 | 8 | 700 |
| U3 | U3-02 | Veldt Storage | VQ-256 | NVMe BGA SSD, 256 GB, QLC | 1 | Approved | 27 | 25.8 | 24.2 | 900 | 27 | 27 | -12.6 | 6 | 1500 |
| U3 | U3-03 | Ostrand Storage | OS3-128F-I | NVMe BGA SSD, 128 GB, 3D TLC | 1 | Approved | 30.8 | 29.4 | 27.6 | 900 | 30.8 | 30.8 | -8.8 | 9 | 310 |
| U3 | U3-04 | Corvid Flash | CE-64P-I | eMMC 5.1, 64 GB, pSLC | 1 | Approved | 31.5 | 30.1 | 28.4 | 900 | 31.5 | 31.5 | -8.1 | 10 | 160 |
| U3 | U3-05 | Corvid Flash | CN-128H-C | NVMe BGA SSD, 128 GB, 3D TLC | 1 | Approved | 33.9 | 32.4 | 30.5 | 900 | 33.9 | 33.9 | -5.7 | 8 | 420 |
| U3 | U3-06 | Ostrand Storage | OS3-128H-I | NVMe BGA SSD, 128 GB, 3D TLC | 1 | Approved | 39.6 | 37.9 | 35.8 | 900 | 39.6 | 39.6 | 0 | 10 | 85 |
| U3 | U3-07 | Ostrand Storage | OS3-080S-I | NVMe BGA SSD, 80 GB, pSLC | 1 | Approved | 57 | 54.6 | 51.9 | 900 | 57 | 57 | 17.4 | 12 | 40 |
| C201-C203 | C2-01 | Kitamori Capacitor | KLH35-332 | Al electrolytic, snap-in, 3,300 uF 35 V | 2 | Approved | 1.84 | 1.72 | 1.49 | 1800 | 1.72 | 3.44 | -3.66 | 8 | 5200 |
| C201-C203 | C2-02 | Kitamori Capacitor | KLX35-222 | Al electrolytic, snap-in, 2,200 uF 35 V | 3 | Approved | 2.3 | 2.15 | 1.88 | 2700 | 2.15 | 6.45 | -0.65 | 9 | 2400 |
| C201-C203 | C2-03 | Elbatron | ELR35-332 | Al electrolytic, snap-in, 3,300 uF 35 V | 2 | Not on AVL | 2.1 | 1.95 | 1.71 | 1800 | 1.95 | 3.9 | -3.2 | 5 | 9000 |
| C201-C203 | C2-04 | Norikane | NHL35-472 | Al electrolytic, snap-in, 4,700 uF 35 V | 2 | Approved | 3.45 | 3.2 | 2.85 | 1800 | 3.2 | 6.4 | -0.7 | 10 | 800 |
| C201-C203 | C2-05 | Norikane | NT35-272 | Al electrolytic, snap-in, 2,700 uF 35 V | 2 | Approved | 3.8 | 3.55 | 3.12 | 1800 | 3.55 | 7.1 | 0 | 18 | 160 |
| C201-C203 | C2-06 | Kitamori Capacitor | KTX35-182 | Al electrolytic, snap-in, 1,800 uF 35 V | 3 | Approved | 2.95 | 2.75 | 2.44 | 2700 | 2.75 | 8.25 | 1.15 | 14 | 600 |
| C201-C203 | C2-07 | Norikane | NPA35-561 | Conductive polymer, SMD, 560 uF 35 V | 3 | Approved | 1.5 | 1.38 | 1.2 | 2700 | 1.38 | 4.14 | -2.96 | 8 | 12000 |
| C310-C315 | C3-01 | Kitamori Capacitor | KM1206X7R0J226M | MLCC 22 uF 6.3 V 1206 +/-10% | 6 | Approved | 0.108 | 0.098 | 0.081 | 5400 | 0.098 | 0.588 | -0.534 | 10 | 60000 |
| C310-C315 | C3-02 | Sollis Ceramics | SC0805X5R1A226 | MLCC 22 uF 10 V 0805 +/-20% | 6 | Approved | 0.068 | 0.061 | 0.048 | 5400 | 0.061 | 0.366 | -0.756 | 8 | 120000 |
| C310-C315 | C3-03 | Sollis Ceramics | SC1206X5R0J476 | MLCC 47 uF 6.3 V 1206 +/-20% | 6 | Approved | 0.155 | 0.142 | 0.119 | 5400 | 0.142 | 0.852 | -0.27 | 8 | 44000 |
| C310-C315 | C3-04 | Kitamori Capacitor | KM1206X7R1A226K | MLCC 22 uF 10 V 1206 +/-10% | 6 | Approved | 0.204 | 0.187 | 0.158 | 5400 | 0.187 | 1.122 | 0 | 11 | 8000 |
| C310-C315 | C3-05 | Kitamori Capacitor | KM1210X7R1C226K | MLCC 22 uF 16 V 1210 +/-10% | 6 | Approved | 0.335 | 0.31 | 0.262 | 5400 | 0.31 | 1.86 | 0.738 | 11 | 15000 |
| C310-C315 | C3-06 | Sollis Ceramics | SC1206X7R1E106 | MLCC 10 uF 25 V 1206 +/-10% | 6 | Approved | 0.128 | 0.117 | 0.096 | 5400 | 0.117 | 0.702 | -0.42 | 8 | 90000 |
| C310-C315 | C3-07 | Sollis Ceramics | SC1206X7R1A226 | MLCC 22 uF 10 V 1206 +/-10% | 6 | Approved | 0.224 | 0.205 | 0.173 | 5400 | 0.205 | 1.23 | 0.108 | 11 | 20000 |
| R | R-01 | Bramwell Resistive | RC0603 series | Thick film chip 0603 1% | 214 | Approved | 0.0031 | 0.0025 | 0.0014 | 192600 | 0.0014 | 0.2996 | -1.391 | 6 | reels |
| R | R-02 | Bramwell Resistive | RCQ0603 series | Thick film chip 0603 1% | 214 | Approved | 0.0048 | 0.004 | 0.0026 | 192600 | 0.0026 | 0.5564 | -1.1342 | 6 | reels |
| R | R-03 | Dunmore Components | DTF0603 series | Thin film chip 0603 0.5% | 214 | Approved | 0.052 | 0.044 | 0.031 | 192600 | 0.031 | 6.634 | 4.9434 | 12 | reels |
| R | R-04 | Bramwell Resistive | RAS0603 series | Thick film chip 0603 1% | 214 | Approved | 0.014 | 0.0118 | 0.0079 | 192600 | 0.0079 | 1.6906 | 0 | 8 | reels |
| R | R-05 | Dunmore Components | DHV0603 series | Thick film chip 0603 1%, double glass overcoat | 214 | Approved | 0.0066 | 0.0055 | 0.0035 | 192600 | 0.0035 | 0.749 | -0.9416 | 8 | reels |
| R | R-06 | Dunmore Components | DSR0603 series | Thick film chip 0603 1% | 214 | Approved | 0.0158 | 0.0132 | 0.0091 | 192600 | 0.0091 | 1.9474 | 0.2568 | 9 | reels |
| U7 | U7-01 | Larkfield Timing | LT1302 | RTC with integrated 32.768 kHz crystal | 1 | Approved | 0.92 | 0.86 | 0.74 | 900 | 0.92 | 0.92 | -2.03 | 6 | 11000 |
| U7 | U7-02 | Larkfield Timing | LT1302S | RTC with integrated crystal, selected | 1 | Approved | 1.35 | 1.27 | 1.1 | 900 | 1.35 | 1.35 | -1.6 | 8 | 3000 |
| U7 | U7-03 | Osprey MEMS | OM810 | RTC with MEMS resonator | 1 | Approved | 2.35 | 2.2 | 1.95 | 900 | 2.35 | 2.35 | -0.6 | 8 | 2600 |
| U7 | U7-04 | Larkfield Timing | LT3350 | RTC with temperature-compensated crystal | 1 | Approved | 2.95 | 2.8 | 2.45 | 900 | 2.95 | 2.95 | 0 | 9 | 1900 |
| U7 | U7-05 | Osprey MEMS | OT-32T + OM800 | TCXO module plus RTC | 1 | Approved | 6.4 | 6.05 | 5.5 | 900 | 6.4 | 6.4 | 3.45 | 10 | 700 |
| J1 | J1-01 | Corwin Interconnect | CT508-24H-F-G30 | Header, 24 pos, 5.08 mm, screw flange | 1 | Approved | 6.9 | 6.55 | 5.9 | 900 | 6.9 | 6.9 | 2.75 | 9 | 340 |
| J1 | J1-02 | Corwin Interconnect | CT508-24H-F-GF | Header, 24 pos, 5.08 mm, screw flange | 1 | Approved | 5.2 | 4.9 | 4.4 | 900 | 5.2 | 5.2 | 1.05 | 7 | 1500 |
| J1 | J1-03 | Corwin Interconnect | CT508-24H-F-AG | Header, 24 pos, 5.08 mm, screw flange | 1 | Approved | 4.9 | 4.65 | 4.2 | 900 | 4.9 | 4.9 | 0.75 | 10 | 200 |
| J1 | J1-04 | Corwin Interconnect | CT508-24H-N-SN | Header, 24 pos, 5.08 mm, no flange | 1 | Approved | 3.4 | 3.2 | 2.85 | 900 | 3.4 | 3.4 | -0.75 | 6 | 2600 |
| J1 | J1-05 | Corwin Interconnect | CT508-24H-F-SN2 | Header, 24 pos, 5.08 mm, screw flange, economy body | 1 | Approved | 3.55 | 3.35 | 2.95 | 900 | 3.55 | 3.55 | -0.6 | 6 | 1900 |
| J1 | J1-06 | Corwin Interconnect | CT508-24H-F-SN | Header, 24 pos, 5.08 mm, screw flange | 1 | Approved | 4.15 | 3.9 | 3.5 | 900 | 4.15 | 4.15 | 0 | 8 | 900 |
| TP1 | TP-01 | Halvorsen Thermal | HT-600S-2.5 | Gap pad 2.5 mm, silicone | 1 | Approved | 2.1 | 1.95 | 1.7 | 900 | 2.1 | 2.1 | -2.25 | 5 | 4000 |
| TP1 | TP-02 | Halvorsen Thermal | HT-350S-2.0 | Gap pad 2.0 mm, silicone | 1 | Approved | 1.55 | 1.42 | 1.25 | 900 | 1.55 | 1.55 | -2.8 | 5 | 6000 |
| TP1 | TP-03 | Marlowe Materials | MA-300-2.0 | Gap pad 2.0 mm, acrylic elastomer | 1 | Approved | 3.7 | 3.45 | 3.05 | 900 | 3.7 | 3.7 | -0.65 | 8 | 900 |
| TP1 | TP-04 | Marlowe Materials | MA-300-2.5 | Gap pad 2.5 mm, acrylic elastomer | 1 | Approved | 4.35 | 4.05 | 3.6 | 900 | 4.35 | 4.35 | 0 | 9 | 350 |
| TP1 | TP-05 | Marlowe Materials | MA-300-3.0 | Gap pad 3.0 mm, acrylic elastomer | 1 | Approved | 4.95 | 4.6 | 4.1 | 900 | 4.95 | 4.95 | 0.6 | 9 | 300 |
| TP1 | TP-06 | Halvorsen Thermal | HT-400LV-2.5 | Gap pad 2.5 mm, low-outgassing silicone | 1 | Approved | 2.9 | 2.7 | 2.35 | 900 | 2.9 | 2.9 | -1.45 | 6 | 1800 |

… (20 more rows and more columns in the original file)

**Sheet: Cost**

| Cost roll-up and the options for the deviation |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| SP-112 section 4: price break reached by 900 boards a year times quantity per board. No pilot quantities, attrition or freight. |   |   |   |   |   |   |   |   |
| Ref | Position | Part number | Qty | Pieces / year | Break used | Unit (USD) | Per board (USD) | Note |
| U1 | Processor | AR5540-I | 1 | 900 | 500 | 34.85 | 34.85 | 900 a year stays at the 500 price, as do the other one-per-board parts |
| U2 | DRAM | TS4X64-I | 1 | 900 | 500 | 28.6 | 28.6 |   |
| U3 | Main storage | OS3-128H-I | 1 | 900 | 500 | 39.6 | 39.6 |   |
| C201-C203 | Hold-up bank | NT35-272 | 2 | 1800 | 1k | 3.55 | 7.1 | 1,800 a year reaches the 1,000 break |
| C310-C315 | 5 V bulk ceramic | KM1206X7R1A226K | 6 | 5400 | 1k | 0.187 | 1.122 | 5,400 a year reaches the 1,000 break |
| R | Chip resistors, 0603 | RAS0603 series | 214 | 192600 | 10k | 0.0079 | 1.6906 | 192,600 a year reaches the 10,000 break |
| U7 | Real-time clock | LT3350 | 1 | 900 | 500 | 2.95 | 2.95 |   |
| J1 | Field wiring header | CT508-24H-F-SN | 1 | 900 | 500 | 4.15 | 4.15 |   |
| TP1 | Processor heat-path pad | MA-300-2.5 | 1 | 900 | 500 | 4.35 | 4.35 |   |
| PCB | Bare board laminate | RW-175F | 1 | 900 | 500 | 21.6 | 21.6 |   |
| FIN | Surface finish | ENIG | 1 | 900 | 500 | 3.6 | 3.6 |   |
| COAT | Conformal coating | BW-AR20 | 1 | 900 | 500 | 1.15 | 1.15 |   |
|   | Total per board, rounded once |   |   |   |   |   | 150.76 |   |
|   | Ceiling, PRS 7.1 |   |   |   |   |   | 146 |   |
|   | Over (+) or under (-) |   |   |   |   |   | 4.76 | 3.3% of the ceiling |
|   | Over the program |   |   |   |   |   | 29631 | 6,225 boards: 83 months at 900 a year |
| Options for the deviation |   |   |   |   |   |   |   |   |
| Option | What changes | Misses | Program cost against ceiling | Per board (USD) | Against ceiling | Program cost against A | Open to deviation? | What follows |
| A | As selected | 7.1 cost (Class 2) | 29631 | 150.76 | 4.76 | 0 | yes | Recommended. Every Class 1 requirement is met and cost is the only miss. Supply dates for U7, TP1 and the finish still to be confirmed. |
| B | HL4-32G-I (4 GB) memory | 4.3 memory (Class 2) | -53784 | 137.36 | -8.64 | -83415 | yes | 3.5 GB for software against 4.0 GB. That is 0.2 GB over today's measured peak of 3.3 GB. Memory is soldered. No other 32 Gb part is listed and no supply date is published, so 7.3 is weak as well. |
| C | Last-time buy of HL4-64G-I (8 GB) memory | 7.1 cost (Class 2); SP-112 section 2 | 373.5 | 146.06 | 0.06 | -29257.5 | no, by SP-112 | Still over the ceiling. SP-112 bars a part with a last-time-buy notice in force. Would mean a non-cancellable order for the whole program by 30 November 2026 and parts stored for seven years. |
| D | AR5530-I processor | 6.7 pad fit (Class 1); 7.3 supply (Class 2) | -1182.75 | 145.81 | -0.19 | -30813.8 | no, Class 1 | Gets under the ceiling, but no listed pad fits its height and supply ends June 2030. |
| What option B would have to avoid |   |   |   |   |   |   |   |   |
|   | One later field swap: visit plus a new board (USD) |   |   |   |   | 1273.74 |   |   |
|   | Saving over the program with option B (USD) |   |   |   |   | 83415 |   |   |
|   | Field swaps that wipe the saving out |   |   |   |   | 66 |   |   |
|   | As a share of the boards built |   |   |   |   | 0.0106 |   |   |
| A way back under the ceiling: same quotes, 1,000 pieces a time |   |   |   |   |   |   |   |   |
|   | Per board if every one-per-board part were bought at the 1,000 break (USD) |   |   |   |   | 143.97 |   |   |
|   | This does not count under SP-112 section 4, which prices on one year's use (900). It shows that buying 13 months at a time, or a blanket order, would recover the overrun. |   |   |   |   |   |   |   |
| If every backup were used at once |   |   |   |   |   |   |   |   |
|   | Per board, backups where they exist (USD) |   |   |   |   | 187.33 |   |   |

**Sheet: Orders**

| What to order and by when |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lead time counts from the PO date on Inputs. Distributor stock ships in one week. Quantities are net: no attrition or spares added. |   |   |   |   |   |   |   |   |   |   |   |
| Pilot: 40 boards |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Position | Part number | Pieces | Est. value (USD) | Lead (wk) | Stock | Buy from | On dock if ordered on PO date | Days to spare | Last safe order date | Note |
| U1 | Processor | AR5540-I | 40 | 1394 | 11 | 130 | factory | 2026-09-28 | 4 | 2026-07-17 | Factory order only, date code 2628 or later. Distributor stock on the May list is likely old-lid parts (2.85 mm), which crush the pad. Four days to spare: order Monday. If it slips, stock will do only with the date code confirmed in writing. |
| U2 | DRAM (pilot substitute) | HL4-64G-I | 40 | 956 | 8 | 1400 | stock | 2026-07-20 | 74 | 2026-09-25 | Pilot substitute HL4-64G-I. The chosen memory takes 26 weeks. |
| U3 | Main storage | OS3-128H-I | 40 | 1584 | 10 | 85 | stock | 2026-07-20 | 74 | 2026-09-25 | Stock likely predates firmware 4.2.1 and reads 3 C low (PCN 2026-11). Add 3 C when logging temperature. |
| C201-C203 | Hold-up bank | NT35-272 | 80 | 304 | 18 | 160 | stock | 2026-07-20 | 74 | 2026-09-25 | Must come from stock. 18 weeks misses the pilot. |
| C310-C315 | 5 V bulk ceramic | KM1206X7R1A226K | 240 | 48.96 | 11 | 8000 | stock | 2026-07-20 | 74 | 2026-09-25 |   |
| R | Chip resistors, 0603 | RAS0603 series | 8560 | 119.84 | 8 | reels | factory | 2026-09-07 | 25 | 2026-08-07 | Sold by the reel across all values. 8,560 is the count on 40 boards. |
| U7 | Real-time clock | LT3350 | 40 | 118 | 9 | 1900 | stock | 2026-07-20 | 74 | 2026-09-25 |   |
| J1 | Field wiring header | CT508-24H-F-SN | 40 | 166 | 8 | 900 | stock | 2026-07-20 | 74 | 2026-09-25 |   |
| TP1 | Processor heat-path pad | MA-300-2.5 | 40 | 174 | 9 | 350 | stock | 2026-07-20 | 74 | 2026-09-25 |   |
| PCB | Bare board laminate | RW-175F | 40 | 864 | 5 | n/a | factory | 2026-08-17 | 46 | 2026-08-28 | Cannot be ordered until layout is released, so ignore the two columns to the left of the last safe date. Adam: fabrication files by that date. |
| FIN | Surface finish | ENIG | 40 | 144 | 5 | n/a | with PCB | 2026-08-17 | 46 | 2026-08-28 | Ordered as part of the bare board. |
| COAT | Conformal coating | BW-AR20 | 40 | 46 | 3 | n/a | factory | 2026-08-03 | 60 | 2026-09-11 |   |
|   | Pilot material at the 500-piece price |   |   | 5918.8 |   |   |   |   |   |   |   |
| Production: first year, 900 boards |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Position | Part number | Pieces | Est. value (USD) | Lead (wk) | Stock | Last date on lead time | On dock if ordered on PO date | Days to spare | Order by (lead time or quote expiry) | Note |
| U1 | Processor | AR5540-I | 900 | 31365 | 11 | 130 | 2026-11-16 | 2026-09-28 | 126 | 2026-09-30 | State date code 2628 or later and 2.45 +/-0.15 mm height on the order. |
| U2 | DRAM | TS4X64-I | 900 | 25740 | 26 | 0 | 2026-08-03 | 2027-01-11 | 21 | 2026-08-03 | The critical order. 26 weeks, on allocation. Needs the cost deviation signed first. After this date, TS4X64-A (16 weeks) is the fallback at the backup price. |
| U3 | Main storage | OS3-128H-I | 900 | 35640 | 10 | 85 | 2026-11-23 | 2026-09-21 | 133 | 2026-09-30 |   |
| C201-C203 | Hold-up bank | NT35-272 | 1800 | 6390 | 18 | 160 | 2026-09-28 | 2026-11-16 | 77 | 2026-09-28 | On the lead time alone the last date is two days before the quotes expire. |
| C310-C315 | 5 V bulk ceramic | KM1206X7R1A226K | 5400 | 1009.8 | 11 | 8000 | 2026-11-16 | 2026-09-28 | 126 | 2026-09-30 |   |
| R | Chip resistors, 0603 | RAS0603 series | 192600 | 1521.54 | 8 | reels | 2026-12-07 | 2026-09-07 | 147 | 2026-09-30 |   |
| U7 | Real-time clock | LT3350 | 900 | 2655 | 9 | 1900 | 2026-11-30 | 2026-09-14 | 140 | 2026-09-30 | Ask Larkfield for a written supply date. Single source. |
| J1 | Field wiring header | CT508-24H-F-SN | 900 | 3735 | 8 | 900 | 2026-12-07 | 2026-09-07 | 147 | 2026-09-30 |   |
| TP1 | Processor heat-path pad | MA-300-2.5 | 900 | 3915 | 9 | 350 | 2026-11-30 | 2026-09-14 | 140 | 2026-09-30 | Ask Marlowe for a written supply date. Single source. |
| PCB | Bare board laminate | RW-175F | 900 | 19440 | 5 | n/a | 2026-12-28 | 2026-08-17 | 168 | 2026-09-30 | After pilot results if there is time, but hold the price before the quote expires. |
| FIN | Surface finish | ENIG | 900 | 3240 | 5 | n/a | 2026-12-28 | 2026-08-17 | 168 | 2026-09-30 | With the bare board. |
| COAT | Conformal coating | BW-AR20 | 900 | 1035 | 3 | n/a | 2027-01-11 | 2026-08-03 | 182 | 2026-09-30 |   |
|   | First-year material |   |   | 135686 |   |   |   |   |   |   |   |
|   | Fallback memory TS4X64-A, last date on lead time |   |   |   |   |   | 2026-10-12 |   |   | 2026-09-30 |   |

**Sheet: PRS\_check**

| PRS-GC7-014 rev D, clause by clause |   |   |   |   |
|---|---|---|---|---|
| Every numbered requirement, so nothing is skipped. |   |   |   |   |
| Clause | Requirement | Class | Result | How it is met, and where |
| 3.1 | Cabinet air -10 to +50 C | 1 | PASS | Every part is rated to -40 C or lower. Hot side on Thermal. |
| 3.2 | Wear-out on the 25/40/50 C profile | 1 | PASS | Used for the hold-up capacitors. HoldUp sheet. |
| 3.3 | Gasketed, no fan, no vents | 1 | PASS | No fan is assumed anywhere. TR-0388 was run with the box shut. |
| 3.4 | No corrosion failures in our machine rooms | 1 | PASS | Sulfur-tested resistors, no exposed silver in the finish, coated board. Materials and Returns sheets. |
| 3.5 | Nothing degrades another assembly | 1 | PASS | No silicone in the pad or coating. RIO-4 relays are unsealed. |
| 4.1 | Dispatch 99.9th percentile | 1 | PASS | Processor sheet. Re-run hot on the pilot with 2x refresh. |
| 4.2 | ECC over all of memory | 1 | PASS | In-line SEC-DED over all of memory. Software must turn it on for every region. |
| 4.3 | 4.0 GB for software | 2 | PASS | Memory sheet. |
| 4.4 | 40 GB user storage | 2 | PASS | Storage sheet. |
| 4.5 | Storage endurance | 1 | PASS | Storage sheet. |
| 4.6 | 40 ms ride-through | 1 | PASS | HoldUp sheet. To be tested on the pilot. |
| 4.7 | Committed records survive power loss | 1 | PASS | The drive's own capacitors finish the write. To be tested on the pilot. |
| 4.8 | 60 s in 90 days | 2 | PASS | Clock sheet. |
| 4.9 | 5 V bulk capacitance | 1 | PASS | Ceramics sheet. |
| 5.1 | 12 years, nothing replaced | 1 | PASS | Capacitors and flash are the parts that wear out. |
| 5.2 | 5 C below every rating | 1 | PASS | Thermal sheet, lower table. |
| 5.3 | J1 contacts under 20 milliohm for 12 years | 1 | PASS | 6 milliohm as delivered. The 12 years rests on GC-5 field data. See Assumptions, open item on measuring returned boards. |
| 6.1 | 28.0 mm on the top side | 1 | PASS | Capacitors 26.5 mm, J1 12.2 mm. |
| 6.2 | J1 mates with the harness | 1 | PASS | CT508 header with screw flange. HD-2217 unchanged. |
| 6.3 | Plastics V-0 | 1 | PASS | J1 body, pad and laminate are all V-0 in the extracts. |
| 6.4 | RoHS; IPC-4101/126 or /129 | 1 | PASS | Laminate sheet. The extracts do not print RoHS statements. Wanda to collect certificates with the orders. |
| 6.5 | Surface finish | 1 | PASS | Materials sheet. |
| 6.6 | Coating, reworkable, UL 746E | 1 | PASS | Materials sheet. |
| 6.7 | Heat-path pad | 1 | PASS | HeatPad sheet. Holds only with new-lid processors, date code 2628 or later. |
| 6.8 | NVMe link loss | 2 | PASS | Laminate sheet. |
| 7.1 | Cost ceiling | 2 | DEVIATION | Cost sheet. Deviation requested in the memo. |
| 7.2 | Pilot and production dates | 2 | PASS | Orders sheet. Pilot memory is a substitute. |
| 7.3 | Supply through December 2033 | 2 | OPEN | Nine positions have a published date past 2033 or a second maker. U7, TP1 and the finish come from one source with no published date. SP-112 section 2 allows this if it is stated in the record, and this is the statement. Written supply dates to be requested. |

**Sheet: Assumptions**

| Assumptions and open items |   |   |
|---|---|---|
| Read this before relying on a number. |   |   |
| Assumptions |   |   |
| No. | Subject | What was assumed and why |
| 1 | Release date | 13 July 2026, the day orders can go out (SP-112 section 5). |
| 2 | AR5540-I height | 2.45 mm, from PCN 26-0417, for every part we buy. The register overrides the data sheet (SP-112 section 2). The 130 pieces on the May list may be old-lid parts, so the pilot is planned on a factory order. |
| 3 | Enclosure temperatures | TR-0388 section 4, in the cabinet. Straight-line interpolation. The 1.1 K of test uncertainty is not added to the base case. Enter 1.1 on Inputs to check: every requirement still passes. |
| 4 | Capacitor life | Extract 5 says to follow normal practice. Aluminum electrolytics: life doubles for each 10 C cooler. Polymer: ten times for each 20 C. No credit for running below rated voltage. |
| 5 | Bus voltage at the bank | 21.6 V, taken from PRS Appendix A as the voltage at the bank. If the isolation diode drop is extra, see HoldUp row 23 for how low it can go. |
| 6 | Hold-up time | The drive has its own capacitors, so 4.7 needs no board power and the 40 ms ride-through sets the bank. |
| 7 | Hours in 12 years | 105,192 (365.25 days). |
| 8 | Program quantity | 900 a year for 83 months, February 2027 to December 2033: 6,225 boards. Forty pilot boards are left out, as SP-112 prices production use. |
| 9 | Laminate limits | IPC-4101/126: Tg 170 C, Td 340 C, Z expansion 3.0 %, T260 30 min, T288 15 min. Typed from the standard because the folder has no copy. Check against the controlled copy. |
| 10 | Silicone and relays | The RIO-4 relays are flux-protected, so not gas tight, and switch 10 to 80 mA. Silicone vapor is known to leave an insulating film on contacts like these. This is an engineering judgment: our log shows no silicone fault, and the folder does not say whether GC-5 or GC-6 has silicone in the box. |
| 11 | Years given without a month | "2035" and the like are read as December of that year. |
| 12 | Quantities | Net. The PRS ignores attrition in the cost. Wanda should add her usual attrition and spares to the orders. |
| Open items |   |   |
| No. | Who | What |
| 1 | Change Board | Sign the PRS 7.1 cost deviation. Needed before the TS4X64-I order, which must go out by 3 August 2026. |
| 2 | Wanda Hunt | Put "date code 2628 or later, height 2.45 +/-0.15 mm" on every AR5540-I order. Receiving to measure a sample. |
| 3 | Wanda Hunt | Ask Larkfield (LT3350), Marlowe (MA-300-2.5) and Maspeth Circuits (finish) for written supply dates. Each is the only source and none is published. |
| 4 | Wanda Hunt | Collect RoHS certificates with the orders. The extracts do not print them. |
| 5 | Mei Black | Turn on in-line ECC for all of memory. Handle the 2x refresh above 85 C case: the memory crosses that at 50 C cabinet air. Re-run the 8-car, 60-landing bench hot. The margin at 25 C ambient is 14 ms. |
| 6 | Mei Black | The pilot runs Hanseo memory and production runs Tessel. Repeat memory training and the bench on the first Tessel parts, before production boards ship. |
| 7 | Adam Ellis | Lay out all three capacitor lands and all six 1206 lands. Keep the PCIe pair under 8.3 in with four vias, so that the backup laminate also works. Release fabrication files by 28 August 2026. |
| 8 | Adam Ellis | Test on the pilot: 40 ms ride-through, power-loss write test, temperatures at 50 C. |
| 9 | Joe Edwards | Measure J1 contact resistance on GC-5 boards as they come back, before anyone unplugs them twice. That would turn the 12-year field argument into numbers. |
| 10 | Maspeth | Enter the 40 pilot board serials on the Selection sheet. |

**Sheet: Inputs**

| Inputs used by the calculation sheets |   |   |   |
|---|---|---|---|
| Change a value here and it flows through. Source is given for each. |   |   |   |
| Environment and life |   |   |   |
| Input | Value | Unit | Source |
| Cabinet air, maximum | 50 | C | PRS 3.1 |
| Cabinet air, minimum | -10 | C | PRS 3.1 |
| Life profile, temperature 1 | 25 | C | PRS 3.2 |
| Life profile, share of time 1 | 0.3 |   | PRS 3.2 |
| Life profile, temperature 2 | 40 | C | PRS 3.2 |
| Life profile, share of time 2 | 0.45 |   | PRS 3.2 |
| Life profile, temperature 3 | 50 | C | PRS 3.2 |
| Life profile, share of time 3 | 0.25 |   | PRS 3.2 |
| Service life | 12 | years | PRS 5.1 |
| Hours in a year | 8766 | h | 365.25 days x 24 h |
| Service life in hours | 105192 | h | Calculated |
| Margin below maximum rated temperature | 5 | C | PRS 5.2 |
| Extra rise added to every zone (try 1.1) | 0 | K | Set at 0. TR-0388 note 6: thermocouples 0.8 K, interpolation 0.3 K. Enter 1.1 to see the case where both go against us |
| Power |   |   |   |
| Input | Value | Unit | Source |
| Everything on GCB-7 outside the open positions | 1.9 | W | PRS Appendix A |
| Conversion efficiency, 24 V to loads | 0.88 |   | PRS Appendix A |
| RIO-4 heat | 5.6 | W | TR-0388 section 2 |
| COM-2 heat | 2.2 | W | TR-0388 section 2 |
| 24 V bus, lowest steady value at the board | 21.6 | V | PRS Appendix A |
| Regulator drop-out voltage | 10 | V | PRS Appendix A |
| Function |   |   |   |
| Input | Value | Unit | Source |
| Dispatch cycle, 99.9th percentile limit | 250 | ms | PRS 4.1 |
| Memory for software, minimum | 4 | GB | PRS 4.3 |
| Share of memory used by in-line ECC | 0.125 |   | Extracts 1 and 2: one eighth of each protected region |
| User storage, minimum | 40 | GB | PRS 4.4 |
| Cars on the logged GC-6 | 6 |   | Write log header |
| Trace rate on the logged GC-6 | 2 | Hz | Write log header |
| Cars, design case | 8 |   | PRS 4.5 |
| Trace rate, design case | 10 | Hz | PRS 4.5 |
| Ride-through time | 40 | ms | PRS 4.6 |
| Power-loss detection time | 15 | ms | PRS 4.7 |
| Clock error allowed | 60 | s | PRS 4.8 |
| Over a period of | 90 | days | PRS 4.8 |
| Clock error allowed | 7.716 | ppm | Calculated |
| Mechanical |   |   |   |
| Input | Value | Unit | Source |
| Top side height limit | 28 | mm | PRS 6.1, ME-7-011 note 2 |
| Boss face to PCB, nominal | 4.2 | mm | ME-7-011 sheet 2 |
| Boss face to PCB, tolerance +/- | 0.2 | mm | ME-7-011 sheet 2 |
| Pad compression, minimum | 0.1 |   | PRS 6.7 |
| Pad compression, maximum | 0.5 |   | PRS 6.7 |
| Pad side | 23 | mm | ME-7-011 sheet 2, note 3 |
| PCIe routed length | 7.8 | in | ME-7-011 note 5 |
| PCIe vias | 4 |   | ME-7-011 note 5 |
| Loss per via | 0.25 | dB | Extract 11 footnote |
| Cost and dates |   |   |   |
| Input | Value | Unit | Source |
| Material cost ceiling, twelve positions | 146 | USD | PRS 7.1 |
| Production boards a year | 900 |   | PRS section 1 |
| Pilot boards | 40 |   | PRS section 1 |
| First production | 2027-02-01 |   | PRS section 1 |
| Last production | 2033-12-31 |   | PRS section 1 |
| Production months | 83 |   | Calculated |
| Production boards over the program | 6225 |   | Calculated |

… (6 more rows in the original file)

**Sheet: Processor**

| Processor checks (U1) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each processor is checked in the board it would produce: its own heat, its own height, and the rest of the selected parts. |   |   |   |   |   |   |   |
| Data-sheet facts | U1-01 | U1-02 | U1-03 | U1-04 | U1-05 | U1-06 | Source |
| Part | CM-1450E | NX-6480-I | AR5530-I | P8M-Q72-I | AR5540-I | LX-322-I | BL-7-03 |
| Power, maximum sustained (W) | 10 | 11 | 7.1 | 8.4 | 6.8 | 4.9 | Extracts 1 and 2 |
| Maximum junction temperature (C) | 105 | 105 | 105 | 105 | 105 | 105 | Extracts 1 and 2 |
| Junction to lid or die top (K/W) | 0.6 | 0.8 | 0.95 | 0.85 | 0.9 | 1.2 | Extracts 1 and 2 |
| Height after reflow, nominal (mm) | 1.6 | 2.65 | 2.85 | 2.6 | 2.45 | 2.45 | Extracts 1 and 2. AR5540-I is 2.45 mm by PCN 26-0417 (was 2.85). AR5530-I is not in the notice and stays at 2.85 |
| Height tolerance, +/- (mm) | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | Extracts 1 and 2; PCN 26-0417 |
| Contact face (mm2) | 168 | 529 | 529 | 529 | 529 | 529 | Extracts 1 and 2. CM-1450E is a bare 12 x 14 mm die |
| Static force limit (N) | 110 | 180 | 150 | 150 | 150 | 150 | Extracts 1 and 2 |
| DRAM type | DDR4 x72 | LPDDR4 x32 | LPDDR4 x32 | LPDDR4 x32 | LPDDR4 x32 | LPDDR4 x32 | Extracts 1 and 2 |
| DRAM ECC | side-band | in-line | in-line | none | in-line | in-line | Extracts 1 and 2 |
| VDD\_IN ceramic needed, effective (uF) | 0 | 80 | 60 | 70 | 60 | 60 | Extracts 1 and 2. CM-1450E has a 12 V core and gives no figure |
| PCIe loss budget at 4 GHz (dB) | 6.5 | 6 | 6 | 6 | 6 | 6 | Extracts 1 and 2 |
| Supply promised to | 2035-12-31 | 2037-12-31 | 2030-06-30 | 2035-12-31 | 2036-01-31 | 2036-12-31 | Extracts 1 and 2. Year only is read as year end |
| Checks |   |   |   |   |   |   |   |
| Dispatch, 99.9th percentile at 8 cars, 60 landings (ms) | 171.005 | 158.007 | 241.001 | 205.004 | 236 | 283.001 | PRS 4.1, 250 ms. D\_bench, with the ECC mode each part would ship with. P8M-Q72 has none |
| Dispatch with ECC off, for comparison (ms) | 166.005 | 144.001 | 212.002 | 205.004 | 207.002 | 241.002 | Not how we ship. PRS 4.2 needs ECC on |
| Dispatch within limit | PASS | PASS | PASS | PASS | PASS | FAIL |   |
| ECC over all of memory | PASS | PASS | PASS | FAIL | PASS | PASS | PRS 4.2 |
| A listed pad fits the gap | FAIL | FAIL | FAIL | FAIL | PASS | PASS | PRS 6.7, HeatPad sheet |
| Junction, DRAM and storage temperature | FAIL | FAIL | PASS | PASS | PASS | PASS | PRS 5.2, Thermal sheet. With the selected memory and storage |
| Selected 5 V ceramics are enough | PASS | FAIL | PASS | PASS | PASS | PASS | PRS 4.9, Ceramics sheet |
| Selected hold-up can: life with this processor (years) | 9.6674 | 9.8986 | 13.6034 | 12.1482 | 13.9682 | 16.4581 | PRS 5.1, HoldUp sheet |
| Selected bank, up to three cans, holds up and lasts | FAIL | FAIL | PASS | PASS | PASS | PASS | PRS 4.6, 4.7 and 5.1 |
| Supply through December 2033 | PASS | PASS | FAIL | PASS | PASS | PASS | PRS 7.3 |
| All checks | FAIL | FAIL | FAIL | FAIL | PASS | FAIL |   |
| Dispatch was measured at 25 C ambient with bench heatsinks. The 2x memory refresh above 85 C is not in these numbers, so the chosen part should be re-run hot on the pilot boards. |   |   |   |   |   |   |   |

**Sheet: Thermal**

| Heat and temperature |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| TR-0388 section 4 (in the cabinet, door shut) is used. Section 5 (open bench) reads about 8 K lower in Zone A and is not how units are installed. |   |   |   |   |   |   |   |   |
| TR-0388 section 4: rise above cabinet air (K) |   |   |   |   |   |   |   |   |
| Total heat (W) | Zone A | Zone B | Zone C | Boss |   |   |   |   |
| 10 | 18.5 | 15.6 | 12.2 | 11.7 |   |   |   |   |
| 12.5 | 22 | 18.7 | 14.6 | 14 |   |   |   |   |
| 15 | 25.5 | 21.5 | 17 | 16.2 |   |   |   |   |
| 17.5 | 28.7 | 24.4 | 19.2 | 18.5 |   |   |   |   |
| 20 | 32.1 | 27.1 | 21.3 | 20.4 |   |   |   |   |
| 22.5 | 35.2 | 29.9 | 23.4 | 22.5 |   |   |   |   |
| 25 | 38.4 | 32.4 | 25.4 | 24.4 |   |   |   |   |
| 27.5 | 41.4 | 34.9 | 27.5 | 26.3 |   |   |   |   |
| 30 | 44.4 | 37.5 | 29.6 | 28.3 |   |   |   |   |
| Heat and air temperature, selected set and each processor in its place |   |   |   |   |   |   |   |   |
|   | SELECTED | U1-01 | U1-02 | U1-03 | U1-04 | U1-05 | U1-06 | Basis |
| Processor (W) | 6.8 | 10 | 11 | 7.1 | 8.4 | 6.8 | 4.9 | Maximum sustained, PRS section 8 |
| DRAM (W) | 1.1 | 2.4 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | Selected part. CM-1450E takes the DDR4 set |
| Storage (W) | 1.7 | 1.7 | 1.7 | 1.7 | 1.7 | 1.7 | 1.7 | Selected part |
| Rest of GCB-7 (W) | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | PRS Appendix A |
| Load power on GCB-7 (W) | 11.5 | 16 | 15.7 | 11.8 | 13.1 | 11.5 | 9.6 | Sum |
| GCB-7 heat with conversion loss (W) | 13.0682 | 18.1818 | 17.8409 | 13.4091 | 14.8864 | 13.0682 | 10.9091 | Load / 88 %. This is also the hold-up load |
| RIO-4 and COM-2 (W) | 7.8 | 7.8 | 7.8 | 7.8 | 7.8 | 7.8 | 7.8 | TR-0388 section 2 |
| Total heat in enclosure (W) | 20.8682 | 25.9818 | 25.6409 | 21.2091 | 22.6864 | 20.8682 | 18.7091 | Enters the table above |
| Row of the table used | 5 | 7 | 7 | 5 | 6 | 5 | 4 | Straight-line interpolation |
| Zone A rise (K) | 33.1765 | 39.5782 | 39.1691 | 33.5993 | 35.4385 | 33.1765 | 30.3444 |   |
| Zone B rise (K) | 28.0724 | 33.3818 | 33.0409 | 28.4542 | 30.0864 | 28.0724 | 25.7058 |   |
| Zone C rise (K) | 22.0293 | 26.2247 | 25.9384 | 22.3156 | 23.5491 | 22.0293 | 20.2156 |   |
| Boss rise (K) | 21.1293 | 25.1462 | 24.8871 | 21.4156 | 22.6416 | 21.1293 | 19.4189 |   |
| Air and boss at maximum cabinet air (C) |   |   |   |   |   |   |   |   |
| Zone A air (U1, U2, ceramics) (C) | 83.1765 | 89.5782 | 89.1691 | 83.5993 | 85.4385 | 83.1765 | 80.3444 | Cabinet 50 C plus rise |
| Zone B air (hold-up caps) (C) | 78.0724 | 83.3818 | 83.0409 | 78.4542 | 80.0864 | 78.0724 | 75.7058 |   |
| Zone C air (U3, U7, J1) (C) | 72.0293 | 76.2247 | 75.9384 | 72.3156 | 73.5491 | 72.0293 | 70.2156 |   |
| Rear-plate boss (C) | 71.1293 | 75.1462 | 74.8871 | 71.4156 | 72.6416 | 71.1293 | 69.4189 |   |
| DRAM case (C) | 87.5765 | 96.7782 | 93.5691 | 87.9993 | 89.8385 | 87.5765 | 84.7444 | Zone A air plus power x 4.0 K/W (3.0 for the set) |
| DRAM limit with 5 C margin (C) | 90 | 90 | 90 | 90 | 90 | 90 | 90 |   |
| Storage case (C) | 77.9793 | 82.1747 | 81.8884 | 78.2656 | 79.4991 | 77.9793 | 76.1656 | Zone C air plus power x 3.5 K/W |
| Storage limit with 5 C margin (C) | 80 | 80 | 80 | 80 | 80 | 80 | 80 |   |
| Widest pad gap (mm) | 2.1 | 2.95 | 1.9 | 1.7 | 1.95 | 2.1 | 2.1 | HeatPad sheet |
| Pad resistance at widest gap (K/W) | 1.3233 | 5.8532 | 1.1972 | 1.0712 | 1.2287 | 1.3233 | 1.3233 | Gap / (k x contact area), selected pad |
| Junction temperature (C) | 86.2474 | 139.678 | 96.8566 | 85.7662 | 90.103 | 86.2474 | 81.7828 | Boss + power x (junction to lid + pad) |
| Junction limit with 5 C margin (C) | 100 | 100 | 100 | 100 | 100 | 100 | 100 |   |
| PRS 5.2: every chosen part at least 5 C below its rating, at 50 C cabinet air and maximum sustained power |   |   |   |   |   |   |   |   |
| Part | Where rated | At (C) | Rated (C) | Limit (C) | Margin (C) | Result |   |   |
| U1 processor | junction | 86.2474 | 105 | 100 | 13.7526 | PASS |   |   |
| U2 DRAM | case | 87.5765 | 95 | 90 | 2.4235 | PASS |   |   |
| U3 storage | case | 77.9793 | 85 | 80 | 2.0207 | PASS |   |   |
| C201-C203 hold-up | ambient | 78.0724 | 125 | 120 | 41.9276 | PASS |   |   |
| C310-C315 ceramic | ambient | 83.1765 | 125 | 120 | 36.8235 | PASS |   |   |
| Resistors | ambient, hottest zone | 83.1765 | 155 | 150 | 66.8235 | PASS |   |   |
| U7 clock | ambient | 72.0293 | 85 | 80 | 7.9707 | PASS |   |   |
| J1 header | ambient | 72.0293 | 105 | 100 | 27.9707 | PASS |   |   |
| TP1 pad | lid side | 80.1274 | 125 | 120 | 39.8726 | PASS |   |   |
| Bare board | at U1, taken as junction | 86.2474 | 130 | 125 | 38.7526 | PASS |   |   |
| Coating | at U1, taken as junction | 86.2474 | 125 | 120 | 33.7526 | PASS |   |   |
| Ratings typed here for resistors, clock, J1, pad and board are from BL-7-03 column G. Lead-time and price data do not enter this sheet. |   |   |   |   |   |   |   |   |
| The makers rate processor power at Tj = 100 C (AR55xx). The calculated junction is cooler, so the power figure is on the safe side. |   |   |   |   |   |   |   |   |

**Sheet: Memory**

| Memory checks (U2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Needs: ECC over all of memory (4.2), 4.0 GB left for software (4.3), case temperature (5.2), no end-of-life notice (SP-112 section 2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidates, checked with the selected processor and storage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Part | Density (Gb) | Die (Gb) | Processor can address it | Capacity (GB) | Left after ECC (GB) | Power (W) | Rise (K/W) | Case at 50 C cabinet (C) | Rated case (C) | Limit with 5 C margin | End-of-life notice | Arrives if ordered on PO date | By production date | Result |
| U2-01 | HL4-32G-I | 32 | 16 | yes | 4 | 3.5 | 0.8 | 4 | 86.3765 | 95 | 90 | no | 2026-09-14 | yes | FAIL |
| U2-02 | HL4-64G-I | 64 | 16 | yes | 8 | 7 | 1.1 | 4 | 87.5765 | 95 | 90 | yes | 2026-09-07 | yes | FAIL |
| U2-03 | WM4L48-IT | 48 | 24 | no | 6 | 5.25 | 1 | 4 | 87.1765 | 95 | 90 | no | 2026-09-07 | yes | FAIL |
| U2-04 | HL4-64G-C | 64 | 16 | yes | 8 | 7 | 1.1 | 4 | 87.5765 | 85 | 80 | yes | 2026-08-24 | yes | FAIL |
| U2-05 | TS4X64-A | 64 | 16 | yes | 8 | 7 | 1.1 | 4 | 87.5765 | 105 | 100 | no | 2026-11-02 | yes | PASS |
| U2-06 | TS4X64-I | 64 | 16 | yes | 8 | 7 | 1.1 | 4 | 87.5765 | 95 | 90 | no | 2027-01-11 | yes | PASS |
| U2-07 | WM4D72-IT (set of 5) | 64 | 16 | no | 8 | 8 | 2.4 | 3 | 90.3765 | 95 | 90 | no | 2026-09-21 | yes | FAIL |
| Source: extract 3; PCN register, Hanseo EOL 26-08. Case temperature uses the Zone A air of the selected set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WM4L48-IT uses 24 Gb die. The address decoder on every LPDDR4 processor listed handles binary die only (extracts 1 and 2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Above 85 C case the refresh interval must be halved (extract 3, note 1). The selected part crosses 85 C at 50 C cabinet air, so software must read MR4 or fix the 2x rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U2-07 is a five-chip DDR4 set with side-band ECC. It works only with CM-1450E. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak memory measured on 7.0.0-rc2 is 3.3 GB (PRS 4.3). HL4-32G-I would leave 0.2 GB over that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Storage**

| Storage endurance and power loss (U3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Writes are measured on GC-6 and scaled per PRS 4.5. The NAND budget includes write amplification. The host TBW headline does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Write volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream |   | GC-6 log (MB/h) | Scale | GC-7 design (MB/h) |   |   |   |   |   |   |   |   |   |   |   |
| Trace |   | 62.5001 | 6.6667 | 416.668 |   | Check on the maker's write amplification: the GC-6 eMMC measured |   |   |   |   |   | 5.4064 |   |   |   |
| Event |   | 17.5 | 1.3333 | 23.3333 |   | against 5.5 on the data sheet for the same family. The data-sheet figure is believable. |   |   |   |   |   |   |   |   |   |
| System |   | 47.5 | 1 | 47.5 |   | Scaling rules are PRS 4.5: trace by rate and cars, events by cars, system unchanged. |   |   |   |   |   |   |   |   |   |
| Total |   | 127.5 |   | 487.501 |   |   |   |   |   |   |   |   |   |   |   |
| Host writes over life (TB) |   |   |   | 51.2812 |   |   |   |   |   |   |   |   |   |   |   |
| Candidates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Part | User (GB) | Rated P/E | NAND budget (TB) | WAF | NAND writes over life (TB) | Share of budget | Flush (ms) | Hold-up time needed (ms) | Board input (W) | Bank needed at end of life (uF) | Best bank on the list (uF) | Case at 50 C cabinet (C) | Rated case (C) | Limit with 5 C margin |
| U3-01 | CE-64T-I | 64 | 3000 | 192 | 5.5 | 282.047 | 1.469 | 120 | 135 | 12.1591 | 8956.12 | 4769.28 | 75.1793 | 85 | 80 |
| U3-02 | VQ-256 | 256 | 1000 | 256 | 5.2 | 266.662 | 1.0416 | 160 | 175 | 13.1818 | 12586.3 | 4769.28 | 78.3293 | 70 | 65 |
| U3-03 | OS3-128F-I | 128 | 3000 | 384 | 4.8 | 246.15 | 0.641 | 140 | 155 | 12.9545 | 10955.7 | 4769.28 | 77.6293 | 85 | 80 |
| U3-04 | CE-64P-I | 64 | 20000 | 1280 | 5.5 | 282.047 | 0.2203 | 90 | 105 | 12.1591 | 6965.87 | 4769.28 | 75.1793 | 85 | 80 |
| U3-05 | CN-128H-C | 128 | 3000 | 384 | 2.2 | 112.819 | 0.2938 | 0 | 40 | 13.0682 | 2852.07 | 4769.28 | 77.9793 | 70 | 65 |
| U3-06 | OS3-128H-I | 128 | 3000 | 384 | 2.1 | 107.691 | 0.2804 | 0 | 40 | 13.0682 | 2852.07 | 4769.28 | 77.9793 | 85 | 80 |
| U3-07 | OS3-080S-I | 80 | 30000 | 2400 | 2.1 | 107.691 | 0.0449 | 0 | 40 | 13.0682 | 2852.07 | 4769.28 | 77.9793 | 85 | 80 |
| Source: extract 4. NAND budget is user capacity times rated P/E (note a). WAF is the figure for 4 KB records each followed by a flush (note b), which is how committed records are written. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case rise is 3.5 K/W over Zone C air for every device (extract 4). Case temperature uses the Zone C air of the selected set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hold-up time is the longer of 40 ms ride-through and 15 ms detection plus flush, since PRS 4.6 and 4.7 run at the same time. H and S drives carry their own capacitors and need no board power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Best bank on the list" is three of the largest approved can that meets height and life (HoldUp sheet). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-suffix drives: "power-loss protection" is firmware only. Writes still in the buffer are outside its scope (extract 4), so a committed record can be lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (10 more sheets in the original file: HoldUp, Ceramics, Clock, HeatPad, Laminate, Materials, Returns, D\_bench, D\_writelog, D\_returns)
