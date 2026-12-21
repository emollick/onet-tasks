# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chip\_travellers.xlsx

[Open the file](inputs/Chip_travellers.xlsx) · Excel workbook, 14 KB

**Sheet: Chip A rev F**

| Chip A - piezoresistive, KOH - process traveller (wafer level) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Castle Island Instruments, controlled copy. Both fabs run to this recipe. sccm at 0 C, 101.3 kPa. |   |   |   |   |   |   |   |   |
| Step | Area | Operation | Tool | Wafers per run | Process gases at setpoint (sccm) | Cycle (s) | Gas-on time (min) | Remarks |
| 10 | Start | DSP Si (100), 150 mm, 400 um, n-type | - | 25 |   |   |   |   |
| 20 | Diff | RCA clean | Wet bench 1 | 25 |   |   |   |   |
| 30 | Diff | Thermal oxide 300 nm | Tube 2 | 25 | O2 4000 / H2 6500 |   | 48 |   |
| 40 | Litho | Mask 1 - resistors: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 50 | Litho | Mask 1 inspect, CD | Scope | 1 |   |   |   |   |
| 60 | Etch | Oxide etch, RIE | AOE-2 | 1 | CF4 60 / CHF3 30 / Ar 100 | continuous | 3.5 |   |
| 70 | Implant | Boron, 1e15, 60 keV | outside | 25 |   |   |   |   |
| 80 | Diff | Anneal 1000 C | Tube 4 | 25 | N2 8000 |   | 35 |   |
| 90 | CVD | LPCVD nitride 120 nm | Tube 6 | 25 | SiH2Cl2 40 / NH3 160 |   | 42 |   |
| 100 | Litho | Mask 2 - contacts: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 110 | Litho | Mask 2 inspect, CD | Scope | 1 |   |   |   |   |
| 120 | Etch | Nitride + oxide etch, RIE | AOE-2 | 1 | CF4 60 / CHF3 30 / Ar 100 | continuous | 3.5 |   |
| 130 | Metal | Ti/Pt 30/200 nm sputter | Sputter 1 | 4 | Ar 50 |   | 14 |   |
| 140 | Litho | Mask 3 - Pt: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 150 | Litho | Mask 3 inspect, CD | Scope | 1 |   |   |   |   |
| 160 | Etch | Ion mill Pt | Mill | 4 | Ar 22 |   | 26 |   |
| 170 | Strip | Resist strip | Asher | 1 | O2 500 |   | 4 |   |
| 180 | Litho | Mask 4 - cavity, back: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 190 | Litho | Mask 4 inspect, CD | Scope | 1 |   |   |   |   |
| 200 | Etch | Back nitride open | RIE-1 | 1 | SF6 45 / O2 5 | continuous | 2 |   |
| 210 | Wet | KOH 30%, 85 C, timed + etch stop | KOH bench | 25 |   |   |   | Holder protects front. 4 h 40. |
| 220 | Wet | Post-KOH RCA-2 | Wet bench 2 | 25 |   |   |   |   |
| 230 | CVD | PECVD TEOS oxide, 400 nm | PECVD-1 | 1 | TEOS/O2 |   | 2.4 |   |
| 240 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 3 | Remote plasma, after every wafer |
| 250 | CVD | PECVD SiN 300 nm | PECVD-1 | 1 | SiH4 35 / NH3 50 / N2 1800 |   | 2.1 |   |
| 260 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 2 | Remote plasma |
| 270 | Litho | Mask 5 - pads: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 280 | Litho | Mask 5 inspect, CD | Scope | 1 |   |   |   |   |
| 290 | Wet | BOE pads | Wet bench 3 | 25 |   |   |   |   |
| 300 | Bond | Screen print frit G-017, glaze 430 C | Printer | 1 |   |   |   | PbO-ZnO-B2O3 paste |
| 310 | Bond | Glass cap bond 445 C | SB-6 | 1 |   |   |   |   |
| 320 | Dice | Dice | DAD | 1 |   |   |   |   |
| 330 | Test | Wafer map, ship on tape | Prober | 1 |   |   |   |   |
| Steps with 1 wafer per run: gas time is per wafer. |   |   |   |   |   |   |   |   |

**Sheet: Chip B rev D**

| Chip B - capacitive SOI with electrode pads - process traveller (wafer level) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Castle Island Instruments, controlled copy. Both fabs run to this recipe. sccm at 0 C, 101.3 kPa. |   |   |   |   |   |   |   |   |
| Step | Area | Operation | Tool | Wafers per run | Process gases at setpoint (sccm) | Cycle (s) | Gas-on time (min) | Remarks |
| 10 | Start | SOI, 150 mm, 20 um / 1 um / 380 um | - | 25 |   |   |   | Purchased bonded |
| 20 | Wet | RCA clean | Wet bench 1 | 25 |   |   |   |   |
| 30 | CVD | PECVD TEOS hard mask, front, 1.5 um | PECVD-1 | 1 | TEOS/O2 |   | 8.5 |   |
| 40 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 3 | Remote plasma, after every wafer |
| 50 | Litho | Mask 1 - front trench: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 60 | Litho | Mask 1 inspect, CD | Scope | 1 |   |   |   |   |
| 70 | Etch | Hard mask open, front | AOE-2 | 1 | CF4 60 / CHF3 30 / Ar 100 | continuous | 4.5 |   |
| 80 | Etch | DRIE front, 20 um, stop on box | DRIE-1 | 1 | etch: SF6 320 / O2 30; passivate: C4F8 160 | 7 etch / 3 pass. | 8 | Time is total cycling time, incl. 25% overetch |
| 90 | Strip | Polymer + resist strip | Asher | 1 | O2 900 |   | 6 |   |
| 100 | Wet | Piranha, HF dip | Wet bench 2 | 25 |   |   |   |   |
| 110 | CVD | PECVD TEOS hard mask, back, 2 um | PECVD-1 | 1 | TEOS/O2 |   | 11 |   |
| 120 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 3 | Remote plasma |
| 130 | Litho | Mask 2 - electrodes: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 140 | Litho | Mask 2 inspect, CD | Scope | 1 |   |   |   |   |
| 150 | Metal | Ti/Pt 30/250 nm sputter | Sputter 1 | 4 | Ar 50 |   | 16 |   |
| 160 | Metal | Lift-off | Wet bench 3 | 4 |   |   |   |   |
| 170 | Litho | Mask 3 - Al-Ge ring: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 180 | Litho | Mask 3 inspect, CD | Scope | 1 |   |   |   |   |
| 190 | Metal | Al/Ge evap 1.2/0.6 um, lift-off | Evap 2 | 6 |   |   |   |   |
| 200 | Litho | Mask 4 - cavity, back: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 210 | Litho | Mask 4 inspect, CD | Scope | 1 |   |   |   |   |
| 220 | Etch | Hard mask open, back | AOE-2 | 1 | CF4 60 / CHF3 30 / Ar 100 | continuous | 2.5 |   |
| 230 | Etch | DRIE back, 380 um, stop on box | DRIE-1 | 1 | etch: SF6 320 / O2 30; passivate: C4F8 160 | 7 etch / 3 pass. | 62 | Time is total cycling time, incl. overetch |
| 240 | Strip | Polymer strip | Asher | 1 | O2 900 |   | 10 |   |
| 250 | Release | Vapor HF, box | VHF-1 | 8 | HF 310 / EtOH 350 |   | 38 |   |
| 260 | Bond | Al-Ge eutectic bond to Si cap, 435 C | SB-6 | 1 | N2H2 |   | 45 |   |
| 270 | CVD | PECVD SiN passivation 200 nm | PECVD-1 | 1 | SiH4 35 / NH3 50 / N2 1800 |   | 1.5 |   |
| 280 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 2.5 | Remote plasma |
| 290 | Litho | Mask 5 - pads: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 300 | Litho | Mask 5 inspect, CD | Scope | 1 |   |   |   |   |
| 310 | Wet | BOE pads | Wet bench 3 | 25 |   |   |   |   |
| 320 | Dice | Stealth dice | DFL | 1 |   |   |   |   |
| 330 | Test | C-V map, ship on tape | Prober | 1 |   |   |   |   |
| 340 | Coat | Parylene AF-4 8 um, after carrier assembly | in house (Boston) | 40 |   |   |   | Pads masked. Not done at the fab. |
| Steps with 1 wafer per run: gas time is per wafer. |   |   |   |   |   |   |   |   |

**Sheet: Chip C rev B**

| Chip C - SOI with PZT film - process traveller (wafer level) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Castle Island Instruments, controlled copy. Both fabs run to this recipe. sccm at 0 C, 101.3 kPa. |   |   |   |   |   |   |   |   |
| Step | Area | Operation | Tool | Wafers per run | Process gases at setpoint (sccm) | Cycle (s) | Gas-on time (min) | Remarks |
| 10 | Start | SOI, 150 mm, 20 um / 1 um / 380 um | - | 25 |   |   |   |   |
| 20 | Wet | RCA clean | Wet bench 1 | 25 |   |   |   |   |
| 30 | Diff | Thermal oxide 500 nm | Tube 2 | 25 | O2 4000 / H2 6500 |   | 80 |   |
| 40 | Litho | Mask 1 - resistors: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 50 | Litho | Mask 1 inspect, CD | Scope | 1 |   |   |   |   |
| 60 | Implant | Boron + anneal | outside | 25 |   |   |   |   |
| 70 | Metal | TiO2/Pt bottom electrode | Sputter 2 | 4 | Ar 50 / O2 5 |   | 22 |   |
| 80 | PZT | Sol-gel PZT 52/48, 12 coats, RTA 650 C | Coater 3 | 1 | O2 2000 |   |   | 10% Pb excess sol. Spin-off and rinse to Pb waste drum. |
| 90 | Metal | Pt top electrode | Sputter 2 | 4 | Ar 50 |   | 12 |   |
| 100 | Litho | Mask 2 - PZT stack: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 110 | Litho | Mask 2 inspect, CD | Scope | 1 |   |   |   |   |
| 120 | Etch | Pt/PZT etch | ICP-3 | 1 | Cl2 40 / CF4 35 / Ar 20 | continuous | 11 | Residue to Pb drum |
| 130 | CVD | PECVD TEOS hard mask | PECVD-1 | 1 | TEOS/O2 |   | 8.5 |   |
| 140 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 3 | Remote plasma |
| 150 | Litho | Mask 3 - front trench: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 160 | Litho | Mask 3 inspect, CD | Scope | 1 |   |   |   |   |
| 170 | Etch | Hard mask open | AOE-2 | 1 | CF4 60 / CHF3 30 / Ar 100 | continuous | 5 |   |
| 180 | Etch | DRIE front, 20 um | DRIE-1 | 1 | etch: SF6 320 / O2 30; passivate: C4F8 160 | 7 etch / 3 pass. | 9 | Time is total cycling time |
| 190 | Litho | Mask 4 - electrodes: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 200 | Litho | Mask 4 inspect, CD | Scope | 1 |   |   |   |   |
| 210 | Metal | Ti/Pt lift-off | Sputter 1 | 4 | Ar 50 |   | 16 |   |
| 220 | Litho | Mask 5 - cavity, back: prime, coat, expose, develop | MA-150 | 1 |   |   |   |   |
| 230 | Litho | Mask 5 inspect, CD | Scope | 1 |   |   |   |   |
| 240 | Etch | DRIE back, 380 um, resist mask | DRIE-1 | 1 | etch: SF6 320 / O2 30; passivate: C4F8 160 | 7 etch / 3 pass. | 64 | Time is total cycling time |
| 250 | Strip | Polymer strip | Asher | 1 | O2 900 |   | 10 |   |
| 260 | CVD | PECVD SiN 300 nm | PECVD-1 | 1 | SiH4 35 / NH3 50 / N2 1800 |   | 2.1 |   |
| 270 | CVD | PECVD chamber clean | PECVD-1 | 1 | NF3 800 / Ar 600 | continuous | 2.5 | Remote plasma |
| 280 | Bond | Al-Ge bond to Si cap | SB-6 | 1 | N2H2 |   | 45 |   |
| 290 | Poling | Pole PZT, 150 C, 20 V | Prober | 1 |   |   |   |   |
| 300 | Dice | Stealth dice | DFL | 1 |   |   |   |   |
| 310 | Test | Map, ship on tape | Prober | 1 |   |   |   |   |
| Steps with 1 wafer per run: gas time is per wafer. |   |   |   |   |   |   |   |   |

**Sheet: Gas usage notes**

| What comes out of the chamber, before any abatement |   |   |
|---|---|---|
| Measured by FTIR on the DRIE and oxide etch tools, Merrimack Valley Microfab, Aug 2024. Kvarnholm say theirs match within a few percent. |   |   |
| Gas | Share of gas fed that leaves the chamber unreacted | CF4 formed (kg per kg of gas fed) |
| SF6 | 0.2 | 0 |
| C4F8 | 0.1 | 0.02 |
| CF4 | 0.7 | 0 |
| CHF3 | 0.4 | 0 |
| NF3 (remote plasma) | 0.02 | 0 |

## Coop\_data\_pack\_2023-25.xlsx

[Open the file](inputs/Coop_data_pack_2023-25.xlsx) · Excel workbook, 17 KB

**Sheet: Stations**

| Gulf of Maine Shellfish Monitoring Cooperative - stations |   |   |   |   |   |
|---|---|---|---|---|---|
| Node hangs about 1 m off bottom or 2 m under the raft |   |   |   |   |   |
| Station | Site | Lease | Depth MLLW (m) | Mean current at node (cm/s) | Mean salinity (psu) |
| DR-1 | Damariscotta River, upper | oyster | 4 | 9 | 27.5 |
| DR-2 | Damariscotta River, mouth | oyster | 7 | 14 | 30.1 |
| CB-1 | Casco Bay, Falmouth | oyster | 5 | 8 | 29.8 |
| CB-2 | Casco Bay, Long I. | mussel raft | 14 | 11 | 30.9 |
| CB-3 | Casco Bay, Bangs I. | mussel raft | 15 | 12 | 31 |
| CB-4 | Casco Bay, Harpswell | oyster / kelp | 9 | 10 | 30.6 |
| CB-5 | Casco Bay, New Meadows | oyster | 4 | 7 | 28.9 |
| ES-1 | Essex / Plum I. Sound | clam flat | 3 | 13 | 28.4 |
| ES-2 | Ipswich Bay | clam / open | 12 | 15 | 31.2 |
| ES-3 | Gloucester, outer hbr | mussel longline | 22 | 16 | 31.4 |
| DX-1 | Duxbury Bay, N lease | oyster | 3 | 8 | 30.4 |
| DX-2 | Duxbury Bay, S lease | oyster | 3 | 7 | 30.5 |
| DX-3 | Duxbury Bay, flats edge | oyster | 3 | 5 | 30.3 |
| PL-1 | Plymouth, outer | mussel longline | 11 | 12 | 31 |

**Sheet: Water temp**

| Monthly mean water temperature at the node (C), 2023-2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the nodes themselves. Blank = node down that month. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| DR-1 | 2023 | 2.4 | 1.5 | 3.2 | 5.8 | 9.8 | 14.5 | 17 | 18 | 16.2 | 12.1 | 8.4 | 4.7 |
| DR-1 | 2024 | 2.4 | 2.4 | 3.4 | 6.1 | 10.3 | 14.7 | 18.1 | 18.4 | 16.7 | 12.8 | 8.8 |   |
| DR-1 | 2025 | 2.7 | 2.2 | 3.3 | 6 | 10.5 | 14.4 | 17.6 | 18.2 | 15.8 | 11.9 | 8.7 | 5 |
| DR-2 | 2023 | 2.3 | 1.1 | 3.1 | 5.5 | 9.7 | 13.9 | 17 | 17.4 | 15.7 | 11.9 | 8.3 | 4.5 |
| DR-2 | 2024 | 2.8 | 2 | 3.4 | 5.8 | 10.1 | 14.3 | 17.6 | 18.2 | 16.1 | 12.2 | 9.1 | 5 |
| DR-2 | 2025 | 2.3 | 1.8 | 3.1 | 6 | 9.9 | 14.2 | 17.4 | 18 | 15.9 | 12 | 8.5 | 4.8 |
| CB-1 | 2023 | 2.3 | 1.8 | 3.3 | 6.3 | 10.4 | 14.8 | 17.9 | 18.4 | 16.2 | 12.2 | 8.5 | 4.8 |
| CB-1 | 2024 | 3.1 | 2.5 | 3.4 | 6.6 | 10.8 | 15.3 | 18.2 | 18.7 | 16.9 | 13 | 9.2 | 5.4 |
| CB-1 | 2025 | 2.6 | 2 | 3.5 | 6.5 | 10.5 | 14.8 | 18.2 | 18.7 | 16.4 | 12.4 | 9 | 5 |
| CB-2 | 2023 | 2.3 |   |   | 5.9 | 10.2 | 13.8 | 17.3 | 18 | 16.2 | 12 | 8.4 | 5.2 |
| CB-2 | 2024 | 3.1 | 2.2 | 3.6 | 6.2 | 10.3 | 14.8 | 17.9 | 18.3 | 16.2 | 12.2 | 9 | 5.2 |
| CB-2 | 2025 | 2.4 | 2.1 | 3.1 | 5.9 | 9.9 | 14.1 | 17.6 | 18.3 | 16.5 | 12.3 | 8.6 | 4.8 |
| CB-3 | 2023 | 2.4 | 1.7 | 3 | 5.6 | 9.8 | 14.1 | 16.9 | 17.8 | 15.9 | 12.3 | 8.4 | 4.5 |
| CB-3 | 2024 | 3 | 2.3 | 3.5 | 6.4 | 10.5 | 14.5 | 17.8 | 18.8 | 16.7 | 12.5 | 8.8 | 5.2 |
| CB-3 | 2025 | 2.5 | 1.8 | 3.2 | 5.9 | 10 | 14.3 | 17.2 | 17.9 | 16.4 | 11.8 | 8.9 | 5.1 |
| CB-4 | 2023 | 2.6 | 1.8 | 2.8 | 6.3 | 10.1 | 14.3 | 17.9 | 18.4 | 16.3 | 12.2 | 8.5 | 4.8 |
| CB-4 | 2024 | 3.2 | 2.1 | 3.5 | 6.5 | 10.5 | 14.9 | 18.2 | 18.7 | 16.7 | 12.7 | 9.2 | 5.1 |
| CB-4 | 2025 | 2.6 | 2.1 | 3.3 | 6.5 | 10.1 | 14.5 | 18.1 | 18.3 | 16.2 | 12.3 | 8.7 | 5 |
| CB-5 | 2023 | 2.4 | 1.8 | 3.5 | 6.1 | 10.7 | 14.9 | 18 | 18.7 | 16.9 | 12.8 | 8.9 | 5.5 |
| CB-5 | 2024 | 3.3 | 2.1 | 3.7 | 6.8 | 11.4 | 15.6 | 18.8 | 19.3 | 17.1 | 13.2 | 9.3 | 5.5 |
| CB-5 | 2025 | 2.8 | 2.1 | 3.2 | 6.8 | 11.1 | 15.2 | 18.6 | 18.8 | 16.9 | 12.8 | 8.7 | 5.2 |
| ES-1 | 2023 | 3.2 | 2.4 | 3.3 | 7.2 | 11.4 | 15.8 | 18.9 | 19.5 | 17.7 | 13.2 | 9.1 | 5.3 |
| ES-1 | 2024 | 3.4 | 2.9 | 4.2 | 8 | 12 | 16.1 | 19.9 | 20.2 | 17.9 | 14.2 | 9.7 | 5.9 |
| ES-1 | 2025 |   | 2.6 | 3.9 | 7.5 | 11.8 | 15.8 | 19.1 | 19.7 | 17.7 | 13.7 | 9.3 | 5.5 |
| ES-2 | 2023 | 2.4 | 1.7 | 2.9 | 6.3 | 10.6 | 14.8 | 18.1 | 18.9 | 16.9 | 12.9 | 8.9 | 5.1 |
| ES-2 | 2024 | 3.3 |   |   |   | 11.1 | 15.6 | 18.7 | 19.1 | 17.1 | 13.6 | 9.2 | 5.3 |
| ES-2 | 2025 | 2.7 | 2.2 | 3.2 | 6.5 | 10.9 | 14.9 | 18.3 | 19 | 16.8 | 13.2 | 8.7 | 5.5 |
| ES-3 | 2023 | 2.9 | 1.8 | 3 | 6.1 | 10.4 | 15 | 17.8 | 18.8 | 16.7 | 12.6 | 8.8 | 4.9 |
| ES-3 | 2024 | 2.8 | 2.6 | 3.8 | 6.5 | 11.1 | 15.4 | 18.8 | 18.9 | 17.2 | 12.8 | 9.3 | 5.6 |
| ES-3 | 2025 | 2.6 | 1.9 | 3.3 | 6.9 | 11 | 15.1 | 18 | 18.7 | 16.9 | 12.6 | 8.9 | 5.4 |
| DX-1 | 2023 | 3 | 2.6 | 3.6 | 7.7 | 12 | 16.2 | 19.2 | 20 | 17.6 | 13.8 | 9.3 | 5.6 |
| DX-1 | 2024 | 3.7 | 2.8 | 4.2 | 8.2 | 12.6 | 16.9 | 20.3 | 20.5 | 18.6 | 14.5 | 9.9 | 5.7 |
| DX-1 | 2025 | 3.4 | 2.5 | 4 | 8 | 12.2 | 16.6 | 19.4 | 20.2 | 17.9 | 14.2 | 9.4 |   |
| DX-2 | 2023 | 3.2 | 2.8 | 3.6 | 7.8 | 12.2 | 16.5 | 19.3 | 20 | 17.9 | 14.2 | 9.1 | 5.4 |
| DX-2 | 2024 | 3.6 | 2.4 | 4.5 | 8.7 | 12.7 | 16.9 | 20.6 | 20.8 | 19 | 14.7 | 10.1 | 6.1 |
| DX-2 | 2025 | 3.5 | 2.8 | 4.2 | 8.2 | 12.3 | 16.9 | 20 | 20.5 | 18.5 | 14.3 | 9.5 | 5.7 |
| DX-3 | 2023 | 3.3 | 2.8 | 3.9 | 8.8 | 12.9 | 16.9 | 20.4 | 20.8 | 18.7 | 14.9 | 9.5 | 5.7 |
| DX-3 | 2024 | 4 | 3 | 4.7 | 8.9 | 12.9 | 17.6 | 20.8 | 21.3 | 19.1 | 15.5 | 10.2 | 6.3 |
| DX-3 | 2025 | 3.4 | 2.9 | 4 | 8.4 | 12.8 | 17.3 | 20.2 | 20.9 | 19 | 15.1 | 9.5 | 6.1 |
| PL-1 | 2023 | 2.6 | 2.3 | 3.6 | 7.4 | 11.8 | 15.5 | 19.3 | 19.3 | 17.6 | 13.8 | 8.6 | 5.5 |
| PL-1 | 2024 | 3.6 | 2.9 | 4.3 | 7.7 | 11.9 | 16.1 | 19.8 | 20 | 18.1 | 14.3 | 9.5 | 5.8 |
| PL-1 | 2025 | 2.9 | 2.2 |   |   | 11.6 | 16 | 18.7 | 19.8 | 17.7 | 13.5 | 9.2 | 5.3 |

**Sheet: Boat log**

| Boat log, 2023-2025, all trips |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per day. R. Gonzalez. Diesel, off the pump or the slip. |   |   |   |   |   |   |   |
| Date | Boat | Purpose | Stations | Fuel | Unit | Engine hrs | Remarks |
| 2023-04-08 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 50 | gal | 4124.3 | State red tide run |
| 2023-05-09 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 168 | gal | 4139 | Lease inspection, chains and anchors, all 14. Swapped node batteries and plugs same stop. |
| 2023-05-10 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 181 | gal | 4154.7 |   |
| 2023-05-11 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 160 | gal | 4168.6 |   |
| 2023-05-18 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 46 | gal | 4172.6 | State red tide run |
| 2023-06-04 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 52 | gal | 4177.1 | State red tide run |
| 2023-06-05 | Edith G. | Spat collectors | CB-2, CB-3 | 65 | gal | 4182.8 | set |
| 2023-06-11 | Edith G. | Gear recovery | - | 107 | gal | 4192.1 | Lost longline |
| 2023-07-02 | Edith G. | Crew / students | CB-1 | 19 | gal | 4193.7 | UNE class day |
| 2023-07-06 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 33 | gal | 4196.6 | State red tide run |
| 2023-07-22 | Edith G. | Spat collectors | CB-2, CB-3 | 67 | gal | 4202.4 | set |
| 2023-07-22 | Edith G. | Gear recovery | - | 77 | gal | 4209.1 | Lost longline |
| 2023-08-05 | Edith G. | Spat collectors | DR-1, DR-2 | 69 | gal | 4215.1 | haul |
| 2023-08-07 | Edith G. | Tow | - | 54 | gal | 4219.8 | Barge, not ours |
| 2023-08-10 | Edith G. | Spat collectors | DR-1, DR-2 | 66 | gal | 4225.6 | haul |
| 2023-08-12 | Edith G. | Tow | - | 72 | gal | 4231.8 | Barge, not ours |
| 2023-08-23 | Edith G. | Spat collectors | CB-2, CB-3 | 60 | gal | 4237 | set |
| 2023-09-01 | Edith G. | Crew / students | CB-1 | 30 | gal | 4239.7 | UNE class day |
| 2023-09-06 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 44 | gal | 4243.5 | State red tide run |
| 2023-09-13 | Edith G. | Gear recovery | - | 80 | gal | 4250.4 | Lost longline |
| 2023-10-01 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 46 | gal | 4254.4 | State red tide run |
| 2023-10-24 | Edith G. | Nodes | DR-1, DR-2, CB-5, CB-4 | 118 | gal | 4264.7 | Batteries and plugs, all 14. Nothing else on this trip. |
| 2023-10-25 | Edith G. | Nodes | CB-1, CB-2, CB-3, ES-1, ES-2 | 131 | gal | 4276.1 |   |
| 2023-10-26 | Edith G. | Nodes | ES-3, DX-1, DX-2, DX-3, PL-1 | 122 | gal | 4286.7 |   |
| 2023-11-28 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 89 | gal | 4294.4 | State red tide run |
| 2024-04-24 | Edith G. | Gear recovery | - | 82 | gal | 4301.6 | Lost longline |
| 2024-05-14 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 172 | gal | 4316.5 | All 14. Node swap same stop. DX-2 chain replaced. |
| 2024-05-15 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 188 | gal | 4332.9 |   |
| 2024-05-16 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 165 | gal | 4347.2 |   |
| 2024-05-18 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 91 | gal | 4355.1 | State red tide run |
| 2024-06-02 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 110 | gal | 4364.7 | State red tide run |
| 2024-06-09 | Edith G. | Crew / students | CB-1 | 15 | gal | 4366 | UNE class day |
| 2024-06-17 | Edith G. | Raft repair | CB-2 | 42 | gal | 4369.7 |   |
| 2024-07-02 | Edith G. | Gear recovery | - | 53 | gal | 4374.3 | Lost longline |
| 2024-07-06 | Edith G. | Spat collectors | CB-2, CB-3 | 50 | gal | 4378.6 | set |
| 2024-07-10 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 51 | gal | 4383 | State red tide run |
| 2024-08-16 | Edith G. | Raft repair | CB-2 | 29 | gal | 4385.6 |   |
| 2024-08-16 | Edith G. | Spat collectors | CB-2, CB-3 | 46 | gal | 4389.6 | set |
| 2024-08-26 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 102 | gal | 4398.4 | State red tide run |
| 2024-09-20 | Edith G. | Raft repair | CB-2 | 40 | gal | 4401.9 |   |
| 2024-09-24 | Edith G. | Crew / students | CB-1 | 27 | gal | 4404.3 | UNE class day |
| 2024-09-25 | Edith G. | Gear recovery | - | 86 | gal | 4411.7 | Lost longline |
| 2024-09-25 | Edith G. | Gear recovery | - | 61 | gal | 4417 | Lost longline |
| 2024-10-08 | Edith G. | Tow | - | 87 | gal | 4424.6 | Barge, not ours |
| 2024-10-20 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 106 | gal | 4433.8 | State red tide run |
| 2024-11-05 | Northern Tern (charter) | Nodes | DR-1, DR-2, CB-5, CB-4 | 455 | L |   | Edith G. hauled for shaft seal, so chartered. Fuel off their slip. Batteries and plugs, all 14. |
| 2024-11-06 | Northern Tern (charter) | Nodes | CB-1, CB-2, CB-3, ES-1, ES-2 | 521 | L |   |   |
| 2024-11-07 | Northern Tern (charter) | Nodes | ES-3, DX-1, DX-2, DX-3, PL-1 | 490 | L |   |   |
| 2024-11-10 | Edith G. | Spat collectors | DR-1, DR-2 | 78 | gal | 4440.6 | haul |
| 2024-11-25 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 45 | gal | 4444.5 | State red tide run |
| 2025-05-10 | Edith G. | Spat collectors | CB-2, CB-3 | 48 | gal | 4448.7 | set |
| 2025-05-13 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 170 | gal | 4463.5 | All 14 plus new pennants. Node swap same stop. |
| 2025-05-14 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 179 | gal | 4479 |   |
| 2025-05-15 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 171 | gal | 4493.9 |   |
| 2025-06-01 | Edith G. | Gear recovery | - | 102 | gal | 4502.8 | Lost longline |
| 2025-06-01 | Edith G. | Raft repair | CB-2 | 33 | gal | 4505.7 |   |
| 2025-06-11 | Edith G. | Spat collectors | DR-1, DR-2 | 80 | gal | 4512.6 | haul |

… (20 more rows in the original file)

**Sheet: Anode weights**

| Node 3 zinc anodes, weighed at the May service |   |   |   |   |   |
|---|---|---|---|---|---|
| Same housing and hardware as Node 4. Scraped clean, dry. Year is the year the anode went in. |   |   |   |   |   |
| Station | Year in | Days in | New (kg) | Out (kg) | Remarks |
| DR-1 | 2023 | 372 | 1.1 | 0.62 |   |
| DR-2 | 2023 | 366 | 1.1 | 0.63 |   |
| CB-1 | 2023 | 371 | 1.1 | 0.64 |   |
| CB-2 | 2023 | 363 | 1.1 | 0.68 |   |
| CB-3 | 2023 | 369 | 1.1 | 0.72 |   |
| CB-4 | 2023 | 373 | 1.1 | 0.65 |   |
| CB-5 | 2023 | 362 | 1.1 | 0.73 |   |
| ES-1 | 2023 | 366 | 1.1 | 0.62 |   |
| ES-2 | 2023 | 368 | 1.1 |   | Node not recovered |
| ES-3 | 2023 | 362 | 1.1 | 0.65 |   |
| DX-1 | 2023 | 373 | 1.1 | 0.64 |   |
| DX-2 | 2023 | 368 | 1.1 | 0.56 |   |
| DX-3 | 2023 | 364 | 1.1 | 0.65 |   |
| PL-1 | 2023 | 372 | 1.1 | 0.63 |   |
| DR-1 | 2024 | 373 | 1.1 | 0.64 |   |
| DR-2 | 2024 | 368 | 1.1 | 0.64 |   |
| CB-1 | 2024 | 370 | 1.1 | 0.58 |   |
| CB-2 | 2024 | 365 | 1.1 | 0.68 |   |
| CB-3 | 2024 | 368 | 1.1 | 0.61 |   |
| CB-4 | 2024 | 369 | 1.1 | 0.65 |   |
| CB-5 | 2024 | 369 | 1.1 | 0.69 |   |
| ES-1 | 2024 | 364 | 1.1 | 0.67 |   |
| ES-2 | 2024 | 367 | 1.1 | 0.63 |   |
| ES-3 | 2024 | 373 | 1.1 | 0.61 |   |
| DX-1 | 2024 | 363 | 1.1 | 0.59 |   |
| DX-2 | 2024 | 370 | 1.1 | 0.55 |   |
| DX-3 | 2024 | 366 | 1.1 | 0.64 |   |
| PL-1 | 2024 | 366 | 1.1 |   | Node not recovered |
| DR-1 | 2025 | 366 | 1.1 | 0.62 |   |
| DR-2 | 2025 | 367 | 1.1 | 0.67 |   |
| CB-1 | 2025 | 365 | 1.1 | 0.64 |   |
| CB-2 | 2025 | 370 | 1.1 | 0.73 |   |
| CB-3 | 2025 | 370 | 1.1 | 0.7 |   |
| CB-4 | 2025 | 366 | 1.1 | 0.65 |   |
| CB-5 | 2025 | 374 | 1.1 | 0.55 |   |
| ES-1 | 2025 | 373 | 1.1 | 0.65 |   |
| ES-2 | 2025 | 362 | 1.1 | 0.61 |   |
| ES-3 | 2025 | 372 | 1.1 | 0.64 |   |
| DX-1 | 2025 | 371 | 1.1 |   | Node not recovered |
| DX-2 | 2025 | 366 | 1.1 | 0.59 |   |
| DX-3 | 2025 | 364 | 1.1 | 0.61 |   |
| PL-1 | 2025 | 372 | 1.1 | 0.69 |   |

**Sheet: Lost gear**

| Lost and found, 2023-2025 |   |   |   |   |
|---|---|---|---|---|
| Date | Station | What | Outcome | Remarks |
| 2023-08-17 | CB-2 | Raft corner float | Recovered |   |
| 2024-01-12 | ES-2 | Node 3 + pennant | Not recovered | January storm. Dragged area twice. |
| 2024-09-03 | DR-2 | Marker buoy | Not recovered | Prop cut |
| 2025-02-20 | PL-1 | Node 3 | Not recovered | Clamp found, node gone |
| 2025-08-12 | CB-3 | Node 3 | Recovered | Adrift, dragger called it in |
| 2025-12-09 | DX-1 | Node 3 | Not recovered | Ice or a scallop dredge, nobody saying |
| 2025-11-19 | ES-3 | Anchor + 20 m chain | Not recovered |   |
| 14 nodes in the water all three years. |   |   |   |   |

## EP-07\_Design\_for\_environment\_iss5.docx

[Open the file](inputs/EP-07_Design_for_environment_iss5.docx) · Word document, 38 KB

Castle Island Instruments, Inc. \| 27 Drydock Avenue, Boston \| Procedure EP-07

#### EP-07 Design for environment

Issue 5, 8 December 2025. Owner: Albert Pruitt, Quality and Compliance. Applies to every new product at concept review and again at design freeze.

##### 1. Purpose

We put instruments in the sea and some do not come back. This procedure sets how we compare designs on environmental grounds, and the rules a design has to meet before review.

##### 2. Who does what

The lead engineer on the sensor prepares the environmental case. Quality checks it. The concept review board (Product Development, Operations, Finance, Quality) decides. Not everyone on the board is an engineer.

##### 3. Design rules

3.1 One build. We sell the same hardware in every market. No regional variants.

3.2 Exemptions. A new design may not rely on a RoHS exemption that ends before, or less than three years after, first shipment. Compliance note, December 2025: the Annex III entries for lead in glass and lead in ceramic all carry end dates in 2027. Renewal may come, but plan as if it will not.

3.3 Batteries. Use a rechargeable pack where one will carry the duty for the planned service interval. Primary lithium needs a written reason.

3.4 Tested options only. A concept may mix modules, but each module runs at a setting we have data for.

3.5 Substances. Supplier statements are a starting point. The lead engineer reads them against the material itself.

##### 4. Comparing designs

4.1 Compare on the job done: one monitored station, five years, data in spec all the way through. Not one unit.

4.2 Count what our choice causes to happen: what gets made, what gets run, what gets thrown away. Leave out what would happen anyway, but say that you have.

4.3 Losses count. A lost node has to be replaced, and it stays where it fell.

4.4 Show climate results in kg CO2e, 100-year. Show releases to water separately, in mass per day. Do not add the two together.

4.5 Say how sure you are. Library figures in Annex A are good to about 30%. A ranking that turns on less than that is not a ranking.

##### 5. Records

File the workbook with the concept review papers. Calculations are to be live, with inputs on their own sheet.

##### Annex A. House factor library (2024 compilation)

| **Material or process**                   | **kg CO2e per kg** |
|-------------------------------------------|--------------------|
| Aluminium 6061, machined, hard anodised   | 11.5               |
| Acetal (POM), machined                    | 4.4                |
| PEEK, machined                            | 19                 |
| Stainless 316                             | 6.2                |
| Titanium Gr 2                             | 38                 |
| Zinc anode, cast                          | 3.4                |
| Aluminium anode (Al-Zn-In), cast          | 9.8                |
| Copper alloy C706 / C110                  | 4.6                |
| Elastomer, general (EPDM, NBR, HNBR)      | 4.1                |
| Elastomer, fluorinated (FKM)              | 26                 |
| Wire, fluoropolymer insulated             | 14                 |
| Wire, polyolefin insulated                | 6.5                |
| Epoxy / urethane potting                  | 6.0                |
| PCB assembly, populated, conformal coated | 165                |
| Ferrite + copper winding                  | 5.8                |
| Connector, copper alloy + rubber          | 9.0                |
| ABS / ASA moulded                         | 3.9                |
| Silicone grease / gel                     | 6.6                |
| PFPE grease                               | 45                 |
| Silica gel                                | 2.1                |
| PET / PP film and label                   | 3.0                |
| Corrugated carton                         | 0.9                |

| **Electricity**  | **kg CO2e per kWh** |
|------------------|---------------------|
| New England grid | 0.27                |
| Sweden grid      | 0.03                |
| Ireland grid     | 0.3                 |
| Norway grid      | 0.02                |

Material figures are cradle to gate with typical machining scrap. Packs and antifouling modules are listed per item in the project module data. Fuels and process gases are not in the library. Use the standard published factors and say which.

##### Change record

| **Issue** | **Date**    | **Change**                                                             |
|-----------|-------------|------------------------------------------------------------------------|
| 3         | 12 Mar 2021 | Batteries rule added                                                   |
| 4         | 30 Jan 2024 | Annex A rebuilt                                                        |
| 5         | 8 Dec 2025  | 3.2 rewritten after the 2025 exemption decisions. 4.2 and 4.3 reworded |

## GMSMC-S-014\_node\_spec\_revB.pdf

[Open the file](inputs/GMSMC-S-014_node_spec_revB.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
GMSMC-S-014 rev B, 19 February 2026
Page 1
Gulf of Maine Shellfish Monitoring Cooperative
Moored salinity, temperature and depth node
Purchase specification GMSMC-S-014, revision B, 19 February 2026. Prepared by Patricia Rojas,
Environmental Programs. Portland, Maine.
1. Use
Fourteen fixed stations on shellfish leases from Damariscotta to Plymouth. Data go to growers daily and to the
state closure models. Programme length is five years from first deployment. The co-op expects to replace all
fourteen nodes in spring 2028.
2. Measurement
Item
Requirement
Salinity
Within 0.050 psu at every station on every day up to the next service
How the 0.050 is made up
Calibration 0.008, plus electronics drift, plus fouling. Straight sum, not root sum square
Temperature
Within 0.02 C
Depth
Within 0.1% of 60 m full scale
Reading interval
15 minutes
Design case
Warmest station and warmest year in the co-op record for fouling. All stations get the
same node and the same settings
3. Service
3.1 All work on the water is done between 1 April and 30 November. The boat does not go out for nodes from
December to March.
3.2 Every mooring is inspected once a year, in the second week of May. This is a condition of the state leases
and happens whether or not a node needs attention. Node service can share that trip.
3.3 Nodes are serviced as a round, all fourteen together. A service is: lift, clean, check against a bottle sample,
new or recharged pack, new consumables, back in.
3.4 Shortest acceptable service interval is five months.
4. Energy
4.1 Pack capacity is taken at 4 C, at the end of the pack's service life, with self-discharge counted.
4.2 The pack shall then hold 1.2 times the energy used between services.
4.3 Where a load depends on season, use the station and year that make it largest.
5. Physical
Item
Limit
Mass in air, ready to deploy
16 kg
Working depth
45 m; proof 0.6 MPa
Envelope
Fits existing clamp, 130 mm OD
Housing life
Five years with anode changes
6. Environment
6.1 The supplier shall state what each node releases to the water in normal use, by substance, in mass per
day. Include everything, not only antifouling.

--- page 2 of 2 ---
GMSMC-S-014 rev B, 19 February 2026
Page 2
6.2 PFAS means any substance with at least one fully fluorinated methyl or methylene carbon atom (the OECD
2021 definition). No part shall contain intentionally added PFAS where the supplier has a tested alternative.
Anything left shall be declared.
6.3 The supplier shall state what remains on the seabed if a node is lost and not recovered.
6.4 The design shall be lawful to sell and use in all the supplier's markets on the day of delivery and for the life
of the programme.
7. Acceptance
First article at Duxbury Bay, station DX-3, for one full service interval.
Revision record
Rev
Date
Change
A
3 Nov 2025
First issue
B
19 Feb 2026
Section 6 added. Clause 2 design case added after the 2024 warm year
```

## Kvarnholm\_quote\_KM-2291.pdf

[Open the file](inputs/Kvarnholm_quote_KM-2291.pdf) · PDF, 3 KB

```
Kvarnholm MEMS AB   Järfälla, Sweden   KM-2291   Valid until 30 June 2026
Page 1
Kvarnholm MEMS AB
Järfälla, Sweden
Offer KM-2291, 24 March 2026
Castle Island Instruments, attn. Patrick Kelley
Small-series foundry for sensors. Offer for Chip B rev D and Chip C rev B, to customer travellers.
Chip B rev D
Chip C rev B
Wafer
150 mm SOI
150 mm SOI
Gross die per wafer
312
312
Expected good die
58%
45%
Minimum lot, wafers delivered
6
6
Set-up wafers started with each lot, scrapped
1
1
Price per delivered wafer
EUR 4,150
EUR 5,020
NRE and masks
EUR 58,000
EUR 74,000
Delivery
22 weeks
26 weeks
Repeat lots on the same terms. Larger lots on request.
Environmental data
Item
Figure
Abatement on DRIE, RIE and PECVD
exhaust
None today. A point-of-use burner for the DRIE is budgeted, no date set.
We have not calculated emissions per die.
Electricity per wafer start
Chip B 365 kWh, Chip C 371 kWh
Upstream materials per wafer start
Chip B 64 kg CO2e, Chip C 69 kg CO2e
Process water per wafer start
2.4 m3
Lead (Chip C)
PZT line residues go out as hazardous waste, 0.11 kg per lot
Certificates
ISO 14001, ISO 9001
Gas consumption and utilisation follow your traveller notes within a few percent.
Sales desk, Kvarnholm MEMS AB
```

## MVM\_quote\_26-0318.pdf

[Open the file](inputs/MVM_quote_26-0318.pdf) · PDF, 4 KB

```
Merrimack Valley Microfab, Inc.  Lowell, MA   Quote 26-0318   Valid 90 days
Page 1
Merrimack Valley Microfab, Inc.
600 Suffolk Street annex, Lowell, Massachusetts
Quotation 26-0318
18 March 2026
To: Patrick Kelley, Castle Island Instruments, Boston
Thank you for the enquiry. We are pleased to quote wafer fabrication to your travellers for Chip A rev F and
Chip B rev D.
Chip A rev F
Chip B rev D
Wafer
150 mm DSP Si
150 mm SOI
Gross die per wafer
430
312
Expected good die, at wafer map
78%
66%
Minimum lot, wafers delivered
25
25
Set-up wafers started with each lot, scrapped
2
2
Price per delivered wafer
$1,140
$2,385
NRE and masks
none (existing)
$61,500
Lead time
14 weeks
20 weeks
The lot size is fixed by our furnace and wet bench loading. We do not split lots or share them with other
customers. Delivered die are stored in nitrogen for up to ten years at no charge.
Environmental statement
We fitted a plasma-wet scrubber to all DRIE, RIE and PECVD exhausts in 2021. For Chip B we estimate
process gas emissions of 0.13 kg CO2e per good die, based on your recipe, AR5 100-year values and the
rated destruction efficiency. This is among the lowest in the region.
Item
Figure
Basis
Destruction efficiency, SF6, CF4, C4F8, CHF3, NF3
95%
Vendor rating, checked by FTIR Aug
2024
Scrubber availability, 2025
88% of tool run hours
Maintenance log. Exhaust bypasses
to roof when down; lots are not held
Electricity per wafer start, whole line
390 kWh
2025 site total over wafer starts
Upstream materials per wafer start (substrate,
chemicals, targets)
62 kg CO2e
2024 inventory
Process water per wafer start
3.1 m3
2025 meter. Treated on site before
discharge
Richard Amory, Customer Engineering
```

## Node4\_concept\_pitches\_d3.docx

[Open the file](inputs/Node4_concept_pitches_d3.docx) · Word document, 38 KB

#### Node 4 concept pitches

Collected by Otis Wood, 7 April 2026. Draft 3. One page each from Otis, Sean and Joshua, plus where we are now. Electrical, battery and parts numbers are in Node4_module_data_r6.xlsx.

##### Where we are: Node 3

Node 3 is a moored salinity, temperature and depth node. Chip A, antifoulant plugs at each end of the conductivity cell, alkaline pack. It went on sale in 2017 and about 900 have shipped, nearly all to US buyers. The co-op runs 14 and swaps batteries and plugs every May and every fall. At 4 C, with the 20% reserve, the alkaline pack runs about 255 days, so two services a year is all it will do.

What customers like: it is simple, and the plugs work. The plugs are an EPA-registered antifoulant, so nobody has had to ask for a permit. Keeping the plugs in Node 4 is the do-nothing option, and on paper there is room for a better pack behind them.

##### Concept 1: Clear Light (Otis Wood)

Chip A, UV-C ring, lithium thionyl chloride pack.

- Nothing goes in the water. Light only. That is the story I want to tell growers.

- Chip A is our only chip made without deep plasma etching. KOH cuts the diaphragm, so there is almost no SF6 in it. SF6 has a warming potential over twenty thousand times CO2. I think it is hard to call a product green with a chip that depends on it.

- UV had the lowest fouling of anything at the dock. It beat even the plugs.

- The load is heavy, 2.8 Wh a day all in. 820 Wh over 2.8 is 293 days, call it nine to ten months. That covers both halves of a two-service year with room to spare.

- Chip A is qualified and in production. No new mask set.

Against: the ring adds cost, and the quartz has to be kept free of scratches.

##### Concept 2: Salt (Sean Peters)

Chip B, EC electrodes at 15 minutes an hour, pack to be decided.

- Two small electrodes in the guard make a little chlorine out of the seawater itself. No biocide on board, nothing to buy, nothing to register. It is just salt water and electricity.

- Chip B draws a third of what Chip A does and drifts about half as much. No oil, no diaphragm, no frit.

- Dock trial: 0.015 psu after 16 weeks. Run that rate forward, add chip drift and the calibration allowance, and it reaches the 0.05 psu limit at about eight months. So two services a year, same as the others. I tried 5 minutes an hour as well and it fouls about twice as fast.

- On a constant 15 minutes an hour it uses 1.01 Wh a day.

Against: Chip B is DRIE through the full wafer, so it is the heaviest SF6 user we have. New masks. I know how that looks next to Concept 1.

##### Concept 3: Shaker (Joshua Ford)

Chip C, ultrasonic plate, rechargeable pack.

- A 2 um PZT film on the die shakes a thin steel plate around the cell for 36 seconds an hour. Larvae do not settle on it. No chemistry, no light, no window.

- 0.89 Wh a day. The rechargeable carries that for over a year, even cold and old. I have checked it against the co-op spec.

- Fouling sits right next to EC in the trial data. So about eight months by the same sum Sean did.

- There is lead in PZT. It is 0.26 mg per die. The foundry statement says RoHS compliant because that is far under 0.1% of the product. A lead fishing sinker is a hundred thousand times more.

- AlN in place of PZT was tried in 2024. It did not move the plate enough to keep anything off.

Against: only Kvarnholm will run it, and yield is the lowest of the three.

##### Copper guard (nobody is sponsoring it)

Swap the acetal guard for C706 copper-nickel. No power. Works with any chip. It fouls at nearly twice the rate of EC at 15 minutes. Listed so it is not forgotten.

##### First-pass footprint (Patrick Kelley)

| **Build**                             | **Common parts** | **Chip, process gas** | **Antifouling** | **Pack** | **Total, kg CO2e per node** |
|---------------------------------------|------------------|-----------------------|-----------------|----------|-----------------------------|
| Node 3 parts (A, plugs, alkaline)     | 100              | 0.0                   | 0.4             | 11.3     | 112                         |
| 1 Clear Light                         | 100              | 0.0                   | 14.2            | 21.9     | 136                         |
| 2 Salt, chip from Merrimack, Li-SOCl2 | 100              | 0.1                   | 1.9             | 21.9     | 124                         |
| 2 Salt, chip from Kvarnholm, Li-SOCl2 | 100              | 2.9                   | 1.9             | 21.9     | 127                         |
| 3 Shaker, Li-ion                      | 100              | 3.9                   | 1.1             | 58.8     | 164                         |

Cradle to gate, one node as it leaves the dock. Chip figures are process gas per good die: Merrimack from their statement, with the same 95% cut applied to our Chip A recipe; Kvarnholm is my own sum from our recipe because they do not publish one. I have not counted boats because every concept comes out at two services a year, so they cancel. Of the three, Salt with the Merrimack chip comes out lowest, Clear Light is about a dozen kilos behind, and Shaker carries its big pack. Kvarnholm is about twenty times worse per die than Merrimack, so if we go with Chip B I would send it to Lowell.

## Node4\_module\_data\_r6.xlsx

[Open the file](inputs/Node4_module_data_r6.xlsx) · Excel workbook, 15 KB

**Sheet: Loads**

| Node 4 - measured electrical loads, bench, 12 C water, at the pack terminals |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev 6, S. Peters, 27 Mar 2026. All figures include converter losses. |   |   |   |   |   |
| Load | Belongs to | Power while on (mW) | On-time (s) | Times per day | Notes |
| Controller, logger, standby | Common | 2.6 | 86400 | 1 |   |
| Leak detect + RTC | Common | 1.4 | 86400 | 1 |   |
| Inductive modem, transmit | Common | 950 | 12 | 48 |   |
| Chip A - bridge, RTD, cond. cell read | Chip A | 1250 | 10.5 | 96 | Bridge needs warm-up, hence the power |
| Chip B - cap. front end, RTD, cond. cell read | Chip B | 430 | 10.5 | 96 |   |
| Chip C - bridge, RTD, cond. cell read | Chip C | 640 | 11 | 96 |   |
| UV-C ring, 6 LEDs, driver incl. | UV | 1835 | 180 | 24 | 3 min in every hour. Only setting trialed. |
| EC electrodes, 5 min/h | EC5 | 107.4 | 300 | 24 | Same electrodes, shorter on-time |
| EC electrodes, 15 min/h | EC15 | 107.4 | 900 | 24 | 24 mA cell current at 3.8 V, constant current, polarity swaps each hour |
| US plate drive, 36 s/h | US | 1875 | 36 | 24 | 40 kHz sweep |
| Duty settings live in firmware. Any load can be switched on the node clock or on its own temperature channel. |   |   |   |   |   |
| UV, EC and US are never fitted together. One drive site on the main board. |   |   |   |   |   |

**Sheet: Packs**

| Battery packs that fit the bay (one pack per node - the bay takes one) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From vendor sheets plus our own cold soak, Jan 2026 |   |   |   |   |   |   |   |   |   |
| Pack | Part | Type | Rated Wh at 20 C | Fraction of rated at 4 C | Fraction left after 5 yr service | Factor for 12-month self-discharge and protection board | Mass (kg) | kg CO2e per pack, cradle to gate | Notes |
| Alkaline 18D | BP-18D-ALK | Primary | 270 | 0.7 |   | 0.97 | 2.5 | 11.3 | Current Node 3 pack. Rated Wh is at our pulse load, not the can label. |
| Li-SOCl2 12D | BP-12D-LTC | Primary | 820 | 0.88 |   | 0.985 | 1.15 | 21.9 | Ships UN 3090, class 9. Swapped every service, whatever is left in it. |
| Li-ion 600 | BP-LI-600 | Rechargeable | 600 | 0.88 | 0.8 | 0.95 | 2.9 | 58.8 | Recharged on deck (2.5 h). Plan 1.25 packs per station to keep the boat moving. Good for the 5 years at one to three charges a year. |

**Sheet: Chips**

| Sensor chip options |   |   |   |
|---|---|---|---|
|   | Chip A | Chip B | Chip C |
| Pressure sensing | Piezoresistive, KOH diaphragm | Capacitive, SOI, DRIE cavity | Piezoresistive, SOI, DRIE cavity |
| Temperature / conductivity | Pt RTD, 4-electrode Pt | Pt RTD, 4-electrode Pt | Pt RTD, 4-electrode Pt |
| On-chip extra | none | Drive pads for EC electrodes | 2.0 um PZT film actuator, sol-gel, 28 mm2 |
| Die size (mm) | 5.5 x 6.5 x 0.40 | 6 x 8 x 0.40 | 6 x 8 x 0.40 |
| Cap / seal | Glass cap, screen-printed frit, G-017 | Si cap, Al-Ge eutectic | Si cap, Al-Ge eutectic |
| Media isolation | Oil-filled header, 316 diaphragm, PFPE fill | Direct, Parylene AF-4, 8 um | Direct, Parylene AF-4, 8 um |
| Salinity drift, electronics only (psu per 30 days) | 0.0018 | 0.001 | 0.001 |
| Pressure accuracy, 0-60 m (% FS) | 0.08 | 0.05 | 0.07 |
| Works with | UV, copper guard, plugs | EC, UV, copper guard, plugs | US, UV, copper guard, plugs |
| Sourcing | Merrimack Valley Microfab | Quoted by both fabs | Kvarnholm only - Merrimack will not take lead in the line |
| Assembly and test yield | 0.9 | 0.9 | 0.9 |
| Drift from 9-month tank run, sealed cells, n = 8 each. |   |   |   |

**Sheet: Antifouling**

| Antifouling options - what each one is |   |   |   |   |   |
|---|---|---|---|---|---|
| Option | Part | Mass (kg) | kg CO2e each | How it works | What we know about releases |
| UV | CI-41-3001 | 0.31 | 14.2 | 275 nm ring lights the cell and guard | Nothing dosed |
| EC | CI-41-3010 | 0.028 | 1.9 | Anodic IrO2 electrode in seawater, in the guard, ahead of the cell | 65% of the charge goes to free chlorine at 30 psu (DPD, bench, S.P. Nov 2025). Rest is oxygen. Cell reads start 5 min after EC stops. |
| US | CI-41-3020 | 0.052 | 1.1 | Plate shaken by the PZT film | Nothing dosed |
| Copper guard | CI-41-3030 | 0.43 | 2 | C706 guard in place of acetal | 380 cm2 wetted, 14 ug Cu/cm2/day after week 3 |
| Plugs | CI-29-0440 | 0.026 | 0.4 | TBTO in a porous plug, each end of the cell (as Node 3) | About 95 ug TBT per node per day, by plug weight |

**Sheet: Parts list**

| Node 4 common parts, rev C draft |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything except chip, antifouling option and pack. Same for every concept. |   |   |   |   |   |
| Item | Part | Description | Material (DfE library name) | Qty | Each (kg) |
| 1 | CI-40-1010 | Housing tube, 130 OD x 410, 6061-T6 | Aluminium 6061, machined, hard anodised | 1 | 2.35 |
| 2 | CI-40-1021 | End cap, sensor end | Aluminium 6061, machined, hard anodised | 1 | 0.72 |
| 3 | CI-40-1022 | End cap, battery end | Aluminium 6061, machined, hard anodised | 1 | 0.61 |
| 4 | CI-40-1105 | Sensor guard, 4 post | Acetal (POM), machined | 1 | 0.22 |
| 5 | CI-40-1112 | Conductivity cell carrier | PEEK, machined | 1 | 0.064 |
| 6 | 9452K-240 | O-ring 2-240, FKM 75A black | Elastomer, fluorinated (FKM) | 4 | 0.0031 |
| 7 | 9452K-014 | O-ring 2-014, FKM 75A black | Elastomer, fluorinated (FKM) | 6 | 0.0002 |
| 8 | CI-40-1201 | Anode, zinc, MIL-A-18001K, bolt-on, 2 stud | Zinc anode, cast | 1 | 1.1 |
| 9 | CI-40-1210 | Lifting bail | Stainless 316 | 1 | 0.32 |
| 10 | HW-316-KIT7 | Fastener kit, M5/M6, 316 | Stainless 316 | 1 | 0.14 |
| 11 | CI-40-1301 | Mooring clamp halves | Acetal (POM), machined | 2 | 0.43 |
| 12 | CI-40-1305 | Clamp bolts M8 x 60 | Stainless 316 | 4 | 0.034 |
| 13 | CI-40-1402 | Pressure relief valve, 316 / FKM seat | Stainless 316 | 1 | 0.041 |
| 14 | CI-40-2001 | Main board assy (logger, power, EC/UV/US drive site) | PCB assembly, populated, conformal coated | 1 | 0.145 |
| 15 | CI-40-2010 | Sensor daughterboard assy | PCB assembly, populated, conformal coated | 1 | 0.022 |
| 16 | CI-40-2020 | Inductive modem board assy | PCB assembly, populated, conformal coated | 1 | 0.048 |
| 17 | CI-40-2031 | Modem coupler, split ferrite | Ferrite + copper winding | 1 | 0.48 |
| 18 | CI-40-2101 | Harness set, 26 AWG FEP insulated | Wire, fluoropolymer insulated | 1 | 0.036 |
| 19 | MC-BH4M | Bulkhead connector, 4 pin | Connector, copper alloy + rubber | 1 | 0.092 |
| 20 | MC-DC4F | Dummy plug + lock sleeve | Connector, copper alloy + rubber | 1 | 0.041 |
| 21 | CI-40-2110 | Potting, sensor end | Epoxy / urethane potting | 1 | 0.18 |
| 22 | CI-40-2115 | Pack carrier | ABS / ASA moulded | 1 | 0.29 |
| 23 | LUB-PF-05 | O-ring lubricant, PFPE/PTFE grease | PFPE grease | 1 | 0.005 |
| 24 | DES-30G | Desiccant bag 30 g | Silica gel | 2 | 0.03 |
| 25 | CI-40-9001 | Label set, serial + warnings | PET / PP film and label | 1 | 0.006 |
| 26 | CI-40-9010 | Shipping carton + inserts | Corrugated carton | 1 | 1.15 |
| Anode sized for the 6061 housing plus the 316 hardware. Copper guard would want a bigger one, not worked out. |   |   |   |   |   |

**Sheet: Tested swaps**

| Parts and finishes we have already tested as alternates |   |   |   |
|---|---|---|---|
| Standard | Alternate | Result | Report |
| O-rings, FKM 75A | EPDM 70A, same sizes | 0.6 MPa, 1,000 h, 3 C and 30 C, no leaks. Not for use with hydrocarbon grease. | QTR-311 |
| O-ring lubricant, PFPE/PTFE grease | Silicone grease DC-111 type | Fine with EPDM, 0.6 MPa, 1,000 h | QTR-311 |
| Harness, FEP insulated | XLPE insulated, 26 AWG | Passes insulation resistance wet, 0.4 mm fatter bundle, fits | QTR-298 |
| Parylene AF-4, 8 um | Parylene C, 8 um | Six Chip B units (B-07 to B-12) with EC at 15 min/h, 16 weeks at the dock. No lifting, drift 0.0009 psu per 30 days. AF-4 was standard only because it was what the coater had loaded. | QTR-322 |
| Chip A fill, PFPE | Silicone oil | OK to 2 MPa | QTR-274 |
| Anode, zinc, 1.10 kg | Al-Zn-In, MIL-DTL-24779, 0.40 kg, same studs | Holds housing at -1.05 V vs Ag/AgCl, 90 days dock | QTR-305 |
| Housing, 6061 | Acetal, 130 OD | Leaked at 0.45 MPa after creep. Dropped. | QTR-290 |

**Sheet: Build forecast**

| Node 4 build forecast, A. Pruitt / P. Kelley, 6 Apr 2026 |   |   |   |   |
|---|---|---|---|---|
| Includes replacements for losses. First shipments Q1 2028. Chip goes in Node 4 only; nothing else on the roadmap uses it. |   |   |   |   |
| Year | US | Ireland | Norway | Total |
| 2028 | 64 | 12 | 0 | 76 |
| 2029 | 92 | 28 | 10 | 130 |
| 2030 | 96 | 34 | 18 | 148 |
| 2031 | 92 | 34 | 20 | 146 |
| 2032 | 84 | 34 | 22 | 140 |
| 2028-32 | 428 | 142 | 70 | 640 |

## Rojas\_questions\_2026-04-09.eml

[Open the file](inputs/Rojas_questions_2026-04-09.eml) · email, 2 KB

```
From: Patricia Rojas <p.rojas@gomshellfishmonitoring.org>
To: Carol Burns <cburns@castleislandinstruments.com>
Cc: Richard Gonzalez <r.gonzalez@gomshellfishmonitoring.org>, Albert Pruitt <apruitt@castleislandinstruments.com>
Date: Thu, 09 Apr 2026 10:47:00 -0400
Subject: Node 4 - questions from our side before your review

Carol,

Thanks for the look at the three concepts. Our board meets in May and they will ask me the following, so I would like answers in the paper rather than in a phone call afterwards.

1. The fall trip. Richard's log and the station records are attached (Coop_data_pack_2023-25.xlsx). The May trip is a lease condition and will happen regardless. The fall one is only for your nodes. Is there a version of Node 4 that does not need it, in every year and at every station including DX-3? If so, what does that save in fuel and CO2 over the five years? If not, please just say so.

2. What goes in the water. These hang a few feet from oysters that people eat raw. I want to know everything each node gives off, how much per day, and whether it matters. "Nothing" has been offered to me before and was not right.

3. PFAS. Maine is phasing it out of products and my board has two members who worked on that bill. Please go by the definition in our spec. Tell us what you have found, what you can take out, and what you cannot.

4. Lost nodes. We lose some. What is sitting on the bottom afterwards, for the design you pick?

5. Chip gases. One grower read that sensor chips are made with a gas twenty thousand times worse than CO2 and asked why a shellfish co-op is buying them. It is a reasonable question. How big is it really, next to everything else?

Our growers are sharp and not engineers. Please write it so they can follow it.

Regards,
Patricia

Patricia Rojas
Environmental Programs
Gulf of Maine Shellfish Monitoring Cooperative
Portland, Maine
```

## Supplier\_declarations\_log.xlsx

[Open the file](inputs/Supplier_declarations_log.xlsx) · Excel workbook, 8 KB

**Sheet: Declarations**

| Node 4 supplier material declarations - as received |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Log kept by A. Pruitt. Copied from supplier statements, not yet reviewed. Last added 26 Feb 2026. |   |   |   |   |   |   |   |
| Part | Item | Supplier | RoHS statement | Composition notes given | REACH SVHC statement | PFAS statement | Dated |
| CI-40-1010 / 1021 / 1022 | Housing parts, 6061-T6 | Bay State Precision | Compliant | Pb &lt; 0.01% | SVHC none | No PFAS | 2025-11-04 |
| CI-40-1105 / 1301 | Acetal guard, clamps | Ryder Plastics | Compliant |   | SVHC none | No PFAS | 2025-10-21 |
| CI-40-1112 | PEEK carrier | Ryder Plastics | Compliant |   | SVHC none | No PFAS | 2025-10-21 |
| 9452K-240 / -014 | O-rings, FKM 75A | Seaboard Seal | Compliant |   | SVHC none | Not assessed | 2025-07-30 |
| CI-40-1201 | Anode, zinc | Tideline Cathodic | n/a - raw metal casting | Conforms to MIL-A-18001K | Not assessed | No PFAS | 2023-02-14 |
| alt to 1201 | Anode, Al-Zn-In | Tideline Cathodic | n/a - raw metal casting | Conforms to MIL-DTL-24779 | Not assessed | No PFAS | 2025-09-09 |
| CI-40-1210 / 1305, HW-316-KIT7 | 316 hardware | Atlantic Fastener | Compliant |   | SVHC none | No PFAS | 2025-11-12 |
| CI-40-1402 | Relief valve, 316 | Deepwell Valve | Compliant |   | SVHC none | Seat: FKM | 2025-08-02 |
| CI-40-2001 / 2010 / 2020 | Board assemblies | Waltham Circuit Assembly | Compliant, SAC305 | BOM-level files held, 212 lines, all green | SVHC: none above 0.1% of an article | Acrylic conformal coat, none declared | 2026-01-15 |
| CI-40-2031 | Split ferrite coupler | Ferrox Components | Compliant |   | SVHC none | No PFAS | 2025-06-11 |
| CI-40-2101 | Harness, 26 AWG FEP | Quincy Wire | Compliant, halogen statement on request |   | SVHC none | No PFOA or PFOS | 2025-09-23 |
| alt to 2101 | Harness, 26 AWG XLPE | Quincy Wire | Compliant |   | SVHC none | No PFAS | 2025-09-23 |
| MC-BH4M / DC4F | Wet-mate connectors | Marblehead Connector | Compliant, no exemption used | Pins and shell C706, lead &lt; 0.05% | SVHC none | No PFAS | 2025-12-01 |
| CI-40-2110 | Potting, polyurethane | Essex Resins | Compliant |   | SVHC none | No PFAS | 2025-05-19 |
| CI-40-2115 | Pack carrier | Ryder Plastics | Compliant |   | SVHC none | No PFAS | 2025-10-21 |
| LUB-PF-05 | O-ring lubricant | Seaboard Seal | n/a |   | SVHC none | SDS: perfluoropolyether oil, PTFE thickener | 2025-07-30 |
| alt to LUB | Silicone grease | Seaboard Seal | n/a |   | D4/D5/D6 &lt; 0.1% | No PFAS | 2025-07-30 |
| DES-30G | Desiccant, silica, orange | Drypak NE | Compliant |   | Cobalt free | No PFAS | 2025-03-03 |
| Chip A | Piezoresistive die | Merrimack Valley Microfab | Compliant with exemption 7(c)-I | Frit G-017: 68% PbO in the glass, 1.8 mg per die | Lead in glass, see RoHS | Header fill: perfluoropolyether | 2025-12-10 |
| Chip B | Capacitive die | Merrimack Valley Microfab / Kvarnholm | Compliant | No lead. Al-Ge seal | SVHC none | None added in the die | 2026-02-20 |
| Chip C | PZT die | Kvarnholm MEMS | Compliant. No exemption claimed | Pb content 0.26 mg per die. That is 0.58% of the die and under 0.1 ppm of a finished node, far below the 0.1% limit | Lead titanium zirconium oxide, not reported, below 0.1% of product | None added in the die | 2026-02-26 |
| Coating AF-4 | Parylene AF-4 dimer, 8 um film | Coatline | Compliant |   | SVHC none | No PFOA, PFOS or PFHxS used or present | 2025-10-02 |
| Coating C | Parylene C dimer, 8 um film | Coatline | Compliant |   | SVHC none | No PFAS | 2025-10-02 |
| CI-41-3001 | UV-C ring | Lumenor Photonics | Compliant, mercury free |   | SVHC none | Window gasket: silicone | 2026-01-28 |
| CI-41-3010 | EC electrodes, IrO2 on Ti | Tideline Cathodic | Compliant | Coating: IrO2/Ta2O5 | SVHC none | No PFAS | 2026-01-19 |
| CI-41-3020 | US plate | in house | Compliant | Less chip |   | No PFAS | 2026-02-03 |
| CI-41-3030 | Copper guard C706 | Bay State Precision | Compliant | Pb 0.02% | SVHC none | No PFAS | 2025-11-04 |
| CI-29-0440 | Antifoulant plugs | Hullgard Specialties | n/a | Active: bis(tributyltin) oxide. US EPA-registered antifoulant | Bis(tributyltin) oxide: Candidate List | No PFAS | 2024-04-16 |
| BP-18D-ALK | Alkaline pack | Cellworks | Compliant, 0% Hg/Cd |   |   | Not stated | 2025-04-08 |
| BP-12D-LTC | Li-SOCl2 pack | Cellworks | Compliant | Li metal 4.9 g/cell, SOCl2, AlCl3, carbon/PTFE cathode |   | See composition | 2025-04-08 |
| BP-LI-600 | Li-ion pack | Cellworks | Compliant | NMC 811 / PVDF binder / graphite; LiPF6 in EC:DMC; UN 38.3 on file |   | See composition | 2025-12-18 |
| CI-40-9001 / 9010 | Labels, carton | Hub Packaging | Compliant |   | SVHC none | Carton: no PFAS added | 2025-02-27 |

## TN-0388\_dock\_trial\_note.pdf

[Open the file](inputs/TN-0388_dock_trial_note.pdf) · PDF, 87 KB

```
--- page 1 of 2 ---
Castle Island Instruments   TN-0388   A. West   20 March 2026
Page 1
Technical note TN-0388
Dock fouling trial, summer 2025 and winter 2025-26
Alice West, Field Test. 20 March 2026. Data: dock_trial_2025-26.csv
1. What was done
Conductivity cells hung 1.5 m down off the end of the Drydock Avenue pier, three of each option, plus three
bare. In on 2 June 2025, out on 22 September. Read weekly against a clean reference cell lowered next to
them. Electronics drift has been taken out, so the numbers in the file are fouling alone. Salinity 28 to 31 psu.
Cells were not cleaned at any point.
A second set went in on 15 December 2025 and came out on 16 March 2026: two bare, two EC cells with the
EC left off, two US plates with the drive left off.
2. Result
Figure 1. Mean of the replicates, summer set. Bare cells are off the scale.
Option
Mean error at 16 weeks (psu)
Bare
0.3321
EC 5 min/h
0.0321
Copper guard
0.0285
US plate
0.0162
EC 15 min/h
0.0149
Plugs
0.0095
UV-C
0.0073
3. Remarks
Copper b: cable chewed through, week 11, pulled. UV c: LED driver died, week 12, withdrawn. Means after that
are of two.
It was slow in June and picked up as the harbor warmed. If I plot error against degree-days above 6 C (weekly
mean temperature less 6, times seven, added up) the lines come out straight for every option. Against plain
days they bend. 5 C and 7 C also look fine, 6 C was a touch the best.

--- page 2 of 2 ---
Castle Island Instruments   TN-0388   A. West   20 March 2026
Page 2
The winter set did next to nothing. Harbor was 2.4 to 5.4 C the whole time. All six cells, bare and switched off
alike, stayed within the noise of the reference, which is about 0.0005 psu. They looked clean coming out.
EC cells had a faint chlorine smell in the guard when lifted straight after a pulse. Gone in a minute or so. No
pitting on the titanium. Barnacles on the acetal frame 15 cm away were alive and well.
Nothing ran longer than 16 weeks in warm water, so a full year in one piece has not been shown for any option.
4. Not covered
UV at any shorter on-time. EC together with the copper guard. Any site other than the pier.
```

## dock\_trial\_2025-26.csv

[Open the file](inputs/dock_trial_2025-26.csv) · CSV table, 16 KB

| date | set | option | rep | mean\_water\_temp\_prev\_week\_C | fouling\_error\_psu | note |
|---|---|---|---|---|---|---|
| 2025-06-02 | SUMMER | BARE | a |   | -0.0004 |   |
| 2025-06-02 | SUMMER | BARE | b |   | 0.0010 |   |
| 2025-06-02 | SUMMER | BARE | c |   | 0.0024 |   |
| 2025-06-02 | SUMMER | CU | a |   | 0.0004 |   |
| 2025-06-02 | SUMMER | CU | b |   | -0.0003 |   |
| 2025-06-02 | SUMMER | CU | c |   | 0.0007 |   |
| 2025-06-02 | SUMMER | TBT | a |   | -0.0004 |   |
| 2025-06-02 | SUMMER | TBT | b |   | 0.0007 |   |
| 2025-06-02 | SUMMER | TBT | c |   | -0.0002 |   |
| 2025-06-02 | SUMMER | UV | a |   | -0.0002 |   |
| 2025-06-02 | SUMMER | UV | b |   | 0.0000 |   |
| 2025-06-02 | SUMMER | UV | c |   | -0.0004 |   |
| 2025-06-02 | SUMMER | EC5 | a |   | -0.0004 |   |
| 2025-06-02 | SUMMER | EC5 | b |   | 0.0003 |   |
| 2025-06-02 | SUMMER | EC5 | c |   | -0.0004 |   |
| 2025-06-02 | SUMMER | EC15 | a |   | -0.0004 |   |
| 2025-06-02 | SUMMER | EC15 | b |   | -0.0002 |   |
| 2025-06-02 | SUMMER | EC15 | c |   | -0.0002 |   |
| 2025-06-02 | SUMMER | US | a |   | 0.0000 |   |
| 2025-06-02 | SUMMER | US | b |   | -0.0001 |   |
| 2025-06-02 | SUMMER | US | c |   | 0.0000 |   |
| 2025-06-09 | SUMMER | BARE | a | 12.9 | 0.0143 |   |
| 2025-06-09 | SUMMER | BARE | b | 12.9 | 0.0143 |   |
| 2025-06-09 | SUMMER | BARE | c | 12.9 | 0.0135 |   |
| 2025-06-09 | SUMMER | CU | a | 12.9 | 0.0006 |   |
| 2025-06-09 | SUMMER | CU | b | 12.9 | 0.0002 |   |
| 2025-06-09 | SUMMER | CU | c | 12.9 | 0.0003 |   |
| 2025-06-09 | SUMMER | TBT | a | 12.9 | 0.0004 |   |
| 2025-06-09 | SUMMER | TBT | b | 12.9 | 0.0005 |   |
| 2025-06-09 | SUMMER | TBT | c | 12.9 | 0.0006 |   |
| 2025-06-09 | SUMMER | UV | a | 12.9 | 0.0002 |   |
| 2025-06-09 | SUMMER | UV | b | 12.9 | 0.0001 |   |
| 2025-06-09 | SUMMER | UV | c | 12.9 | -0.0000 |   |
| 2025-06-09 | SUMMER | EC5 | a | 12.9 | 0.0020 |   |
| 2025-06-09 | SUMMER | EC5 | b | 12.9 | 0.0007 |   |
| 2025-06-09 | SUMMER | EC5 | c | 12.9 | 0.0010 |   |
| 2025-06-09 | SUMMER | EC15 | a | 12.9 | 0.0006 |   |
| 2025-06-09 | SUMMER | EC15 | b | 12.9 | 0.0004 |   |
| 2025-06-09 | SUMMER | EC15 | c | 12.9 | 0.0006 |   |
| 2025-06-09 | SUMMER | US | a | 12.9 | -0.0000 |   |
| 2025-06-09 | SUMMER | US | b | 12.9 | -0.0004 |   |
| 2025-06-09 | SUMMER | US | c | 12.9 | 0.0010 |   |
| 2025-06-16 | SUMMER | BARE | a | 14.2 | 0.0254 |   |
| 2025-06-16 | SUMMER | BARE | b | 14.2 | 0.0240 |   |
| 2025-06-16 | SUMMER | BARE | c | 14.2 | 0.0253 |   |
| 2025-06-16 | SUMMER | CU | a | 14.2 | 0.0024 |   |
| 2025-06-16 | SUMMER | CU | b | 14.2 | 0.0018 |   |
| 2025-06-16 | SUMMER | CU | c | 14.2 | 0.0023 |   |
| 2025-06-16 | SUMMER | TBT | a | 14.2 | 0.0006 |   |
| 2025-06-16 | SUMMER | TBT | b | 14.2 | 0.0014 |   |
| 2025-06-16 | SUMMER | TBT | c | 14.2 | 0.0010 |   |
| 2025-06-16 | SUMMER | UV | a | 14.2 | 0.0006 |   |
| 2025-06-16 | SUMMER | UV | b | 14.2 | 0.0012 |   |
| 2025-06-16 | SUMMER | UV | c | 14.2 | 0.0002 |   |
| 2025-06-16 | SUMMER | EC5 | a | 14.2 | 0.0017 |   |
| 2025-06-16 | SUMMER | EC5 | b | 14.2 | 0.0024 |   |
| 2025-06-16 | SUMMER | EC5 | c | 14.2 | 0.0034 |   |
| 2025-06-16 | SUMMER | EC15 | a | 14.2 | 0.0011 |   |
| 2025-06-16 | SUMMER | EC15 | b | 14.2 | 0.0011 |   |

… (382 more rows in the original file)
