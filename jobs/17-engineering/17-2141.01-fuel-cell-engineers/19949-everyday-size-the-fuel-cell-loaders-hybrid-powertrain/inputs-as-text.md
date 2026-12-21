# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CWL75H-ELE-014\_aux\_load\_list\_r5.xlsx

[Open the file](inputs/CWL75H-ELE-014_aux_load_list_r5.xlsx) · Excel workbook, 7 KB

**Sheet: Aux loads**

| CWL75H auxiliary load list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Doc CWL75H-ELE-014 rev 5, 9 Nov 2026, L. Armstrong |   |   |   |   |   |   |   |   |
| Item | Load | Circuit | Connected, kW at the load | Duty factor, hot day (+40 °C) | Duty factor, cold day (-20 °C) | Average hot, kW at load | Average cold, kW at load | Remarks |
| A01 | Cab HVAC compressor | HV | 2.2 | 0.7 | 0 | 1.54 | 0 | Electric scroll |
| A02 | Cab PTC heater | HV | 4 | 0 | 0.4 | 0 | 1.6 | Trim heat only; heater core on FC HT loop does the rest |
| A03 | FC radiator fans, HT loop (2 x 0.55) | HV | 1.1 | 0.85 | 0.15 | 0.935 | 0.165 | Curb side pack |
| A04 | FC HT coolant pump | HV | 0 | 0 | 0 | 0 | 0 | Inside FC module boundary, already in net rating. Carried at zero |
| A05 | ESS chiller | HV | 0.9 | 0.5 | 0 | 0.45 | 0 |   |
| A06 | ESS coolant heater | HV | 1.2 | 0 | 0.25 | 0 | 0.3 | Holds pack at 10 °C min |
| A07 | Engine cooling fan | 24V | 0 | 0 | 0 | 0 | 0 | DELETED, diesel only. Line kept for BOM cross reference |
| A08 | LT loop coolant pump (inverters, DC/DC) | 24V | 0.12 | 1 | 1 | 0.12 | 0.12 |   |
| A09 | LT loop fan | 24V | 0.22 | 0.8 | 0.2 | 0.176 | 0.044 |   |
| A10 | Hydraulic oil cooler fan | 24V | 0.3 | 0.6 | 0.1 | 0.18 | 0.03 |   |
| A11 | Cab blower | 24V | 0.16 | 0.8 | 0.8 | 0.128 | 0.128 |   |
| A12 | Work lights, LED (8) | 24V | 0.24 | 0.5 | 0.5 | 0.12 | 0.12 | Half shift lit, year average |
| A13 | Controllers, display, telematics | 24V | 0.18 | 1 | 1 | 0.18 | 0.18 |   |
| A14 | H2 solenoids, leak sensors, vent fan | 24V | 0.1 | 1 | 1 | 0.1 | 0.1 | Vent fan runs whenever key is on |
| A15 | Wiper, washer, beacon, horn | 24V | 0.12 | 0.2 | 0.5 | 0.024 | 0.06 |   |
| A16 | Seat compressor | 24V | 0.15 | 0.1 | 0.1 | 0.015 | 0.015 |   |
| A17 | Steering | HYD | 0 | 0 | 0 | 0 | 0 | Fed from main pump; already in the pump inverter channel |
| HV = fed straight from the 350 V bus. 24V = fed through the 24 V converter (2.5 kW, 90 % efficient), so divide by 0.90 to get bus power. |   |   |   |   |   |   |   |   |
| Treat the averages as constant whenever the key is on. |   |   |   |   |   |   |   |   |
| HYD = hydraulic, not an electrical load on this list. |   |   |   |   |   |   |   |   |

## CWL75H-SYS-003\_system\_requirements\_revC.docx

[Open the file](inputs/CWL75H-SYS-003_system_requirements_revC.docx) · Word document, 40 KB

**CWL75H hybrid powertrain: system requirements**

| **Rev** | **Date**    | **Change**                                                                                      | **By** |
|---------|-------------|-------------------------------------------------------------------------------------------------|--------|
| A       | 12 Jun 2026 | First issue                                                                                     | W. Day |
| B       | 28 Aug 2026 | Topology fixed at Gate 1. Plug-in charging removed                                              | W. Day |
| C       | 30 Oct 2026 | Shift schedule from customer visits. Mass allocation cut from 640 to 600 kg. FC trip case added | W. Day |

#### 1 Machine and topology

CWL75H is a fuel cell and battery hybrid version of the CWL75 compact wheel loader (55 kW diesel). It works a two-block shift in aggregate yards and refuels from a 350 bar mobile dispenser.

Topology was fixed at Gate 1 and is not open:

- 350 V class HV DC bus. The battery pack (ESS) sits directly on the bus through its own contactors and fuse, with no converter.

- One fuel cell module feeds the bus through a unidirectional boost DC/DC converter.

- Two drives on the bus: traction inverter and motor, main hydraulic pump inverter and motor. Both are carried over from EM-2 and locked.

- HV auxiliaries and the 24 V converter (2.5 kW) hang on the bus.

- Hydrogen is stored at 350 bar in a transverse bay behind the cab.

| **Locked drive** | **Motor and inverter** | **Continuous, kW DC** | **Peak 30 s, kW DC** | **Bus range at full rating, V** |
|------------------|------------------------|-----------------------|----------------------|---------------------------------|
| Traction         | PMSM, TD-62            | 35                    | 62                   | 280 to 420                      |
| Hydraulic pump   | PMSM, HD-48            | 28                    | 48                   | 280 to 420                      |

#### 2 Shift schedule

Two 240 minute blocks with a 30 minute lunch. The machine is keyed off and refuelled at lunch and at the end of the day. Segments run in the order shown. Cycle codes match the EM-2 duty cycle tabs. ID is key-on idle: no traction or pump load, auxiliaries on, fuel cell running.

| **Step** | **Morning block**    | **min** | **Afternoon block**  | **min** |
|----------|----------------------|---------|----------------------|---------|
| 1        | ID Key-on idle       | 10      | RD Roading and ramp  | 5       |
| 2        | RD Roading and ramp  | 10      | TL Truck loading     | 90      |
| 3        | TL Truck loading     | 75      | ID Key-on idle       | 15      |
| 4        | GR Grading, backdrag | 20      | LC Load and carry    | 50      |
| 5        | ID Key-on idle       | 15      | GR Grading, backdrag | 40      |
| 6        | LC Load and carry    | 60      | TL Truck loading     | 15      |
| 7        | TL Truck loading     | 30      | RD Roading and ramp  | 5       |
| 8        | RD Roading and ramp  | 10      | ID Key-on idle       | 20      |
| 9        | ID Key-on idle       | 10      |                      |         |
|          | Total                | 240     | Total                | 240     |

#### 3 Requirements

| **No.** | **Subject**       | **Requirement**                                                                                                                                                                              |
|---------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Bus voltage       | Pack minimum to maximum voltage stays inside 280 to 420 V.                                                                                                                                   |
| R2      | Environment       | Full performance from -20 to +40 °C ambient and up to 1,500 m. Use the worse of the hot-day and cold-day auxiliary loads.                                                                    |
| R3      | Life              | Sizing closes at end of life: fuel cell at 10,000 h, ESS at 80 % of nameplate energy.                                                                                                        |
| R4      | Charge sustaining | No plug-in. In each block the SOC at the end is no lower than at the start, and SOC stays inside the supplier window throughout.                                                             |
| R5      | ESS energy        | Usable energy in the SOC window, at end of life, is at least 1.10 x the deepest draw on the pack in either block. The fuel cell may run anywhere up to its available output under R2 and R3. |
| R6      | Fuel cell trip    | If the fuel cell trips, the ESS alone carries the highest bus load in the duty cycles, auxiliaries included, for 10 s. Margin 10 %.                                                          |
| R7      | Regen             | The ESS accepts full regen with the fuel cell holding its full available output, because the fuel cell cannot ramp down in time. Margin 10 %.                                                |
| R8      | ESS continuous    | RMS pack power over the worst duty cycle stays inside the continuous discharge rating.                                                                                                       |
| R9      | DC/DC             | Covers the module voltage from no load to rated load at end of life. Continuous power and input current each at least 1.10 x the module at rated power, new or aged, whichever is higher.    |
| R10     | Retrieval         | With the fuel cell off and SOC at the bottom of the window, the machine travels to the shop for 8 min at 9 kW traction plus auxiliaries without passing the absolute minimum SOC.            |
| R11     | Hydrogen          | One fill covers the thirstier block with 10 % of the usable hydrogen left.                                                                                                                   |
| R12     | Powertrain mass   | Fuel cell, DC/DC, ESS, cylinders and the fixed items in section 4 total no more than 600 kg dry.                                                                                             |

#### 4 Space and fixed items

| **Bay**   | **L x W x H available, mm** | **Note**                                                                                               |
|-----------|-----------------------------|--------------------------------------------------------------------------------------------------------|
| Fuel cell | 1,060 x 600 x 480           | DC/DC mounts outside this bay, no limit                                                                |
| ESS       | 1,100 x 620 x 420           |                                                                                                        |
| Hydrogen  | 1,560 x 950 x 490           | Cylinders lie along the 1,560 side. 25 mm clear between cylinders and to each wall, valve end included |

| **Fixed item**                                                 | **Mass, kg** |
|----------------------------------------------------------------|--------------|
| Hydrogen regulator, lines, receptacle, vent and cylinder frame | 46           |
| ESS mounts and HV junction box                                 | 28           |

#### 5 Branch currents

Branch currents for fuse and cable selection are quoted at the minimum voltage of the selected pack. Peak is the highest 1 s value from the duty cycles, or the R6 and R7 cases for the ESS branch. RMS is over the worst single duty cycle. The DC/DC input is quoted at module voltage.

## EM2\_duty\_cycles\_2026-11-04.xlsx

[Open the file](inputs/EM2_duty_cycles_2026-11-04.xlsx) · Excel workbook, 57 KB

**Sheet: Log info**

| EM-2 duty cycle set for CWL75H |   |   |   |
|---|---|---|---|
| Machine | EM-2, CWL75 battery-electric mule, s/n X75-0002. Ballasted to CWL75H target mass, 5,720 kg empty |   |   |
| Site | Flint Ridge Aggregates, El Dorado yard. 3/4 in crushed limestone, 14 % haul ramp |   |   |
| Logged | 12 to 15 Oct 2026, two operators, 9 to 21 °C |   |   |
| Logger | CAN, 10 Hz, averaged to 1 Hz. Raw set EM2-1012 to EM2-1015 |   |   |
| trac\_inv\_dc\_kW | Traction inverter power at its DC terminals. Positive = drawn from bus, negative = regen to bus |   |   |
| pump\_inv\_dc\_kW | Main hydraulic pump inverter power at its DC terminals, steering included |   |   |
| Not logged | Cab, cooling and 24 V loads. The mule has no fuel cell cooling, so its aux load is not representative. Use the CWL75H aux load list |   |   |
| Use | Each tab is one repeating cycle. Start and end states match, so run it end to end to fill the time in the shift schedule |   |   |
| Prepared by | Emeka Tran, Field Test, 4 Nov 2026 |   |   |
| Tab | Cycle | Length, s | Source run |
| TL | Truck loading | 900 | EM2-1013 run 4 |
| LC | Load and carry | 600 | EM2-1014 run 2 |
| RD | Roading and ramp | 300 | EM2-1015 run 1 |
| GR | Grading, backdrag | 600 | EM2-1014 run 7 |

**Sheet: TL**

| t\_s | speed\_kph | trac\_inv\_dc\_kW | pump\_inv\_dc\_kW |
|---|---|---|---|
| 0 | 3 | 18.8 | 1.6 |
| 1 | 4.8 | 19.2 | 1.5 |
| 2 | 6.5 | 18.6 | 3.3 |
| 3 | 7.8 | 16.5 | 2.1 |
| 4 | 5.9 | 30.4 | 12.9 |
| 5 | 3.8 | 33.4 | 20.9 |
| 6 | 1.7 | 37 | 27.8 |
| 7 | 1 | 38.2 | 30.2 |
| 8 | 0.7 | 35.7 | 33.7 |
| 9 | 0.4 | 31.1 | 33.5 |
| 10 | 0.4 | 23.9 | 34.2 |
| 11 | 1 | 14.6 | 16 |
| 12 | 3.3 | 19.2 | 14.8 |
| 13 | 5.7 | 22.5 | 11.6 |
| 14 | 8 | 25.8 | 8.6 |
| 15 | 7.1 | -15.6 | 9.5 |
| 16 | 0.8 | -9.1 | 12.6 |
| 17 | 0.9 | 17.5 | 25.7 |
| 18 | 2.6 | 19.6 | 26.7 |
| 19 | 3.9 | 20.9 | 28.3 |
| 20 | 5.4 | 22.3 | 27.8 |
| 21 | 7 | 27.9 | 31.9 |
| 22 | 5.2 | -9.9 | 27.2 |
| 23 | 0.5 | -4.2 | 17.7 |
| 24 | 0 | 0.2 | 10 |
| 25 | 0.2 | 2.5 | 9.5 |
| 26 | 0.4 | 1.4 | 4.7 |
| 27 | 1.1 | 11.9 | 5.4 |
| 28 | 4.5 | 16.5 | 1.2 |
| 29 | 7.9 | 17.7 | 3.2 |
| 30 | 6.7 | -11.1 | 2.1 |
| 31 | 1.1 | -8.3 | 3.1 |
| 32 | 3.1 | 22.3 | 0.4 |
| 33 | 4.7 | 20.9 | 2.1 |
| 34 | 6.1 | 19.6 | 1.4 |
| 35 | 7.8 | 17.5 | 2.8 |
| 36 | 5.9 | 30.8 | 12.5 |
| 37 | 3.6 | 34.7 | 21.2 |
| 38 | 1.6 | 39.3 | 30.3 |
| 39 | 0.9 | 39.5 | 31.9 |
| 40 | 0.8 | 35 | 32.6 |
| 41 | 0.5 | 32.2 | 34.4 |
| 42 | 0.2 | 26.8 | 35.2 |
| 43 | 1.1 | 14.9 | 16.5 |
| 44 | 3.4 | 19.1 | 14.4 |
| 45 | 5.6 | 21.5 | 13.1 |
| 46 | 8 | 26.7 | 9.6 |
| 47 | 6.7 | -12.8 | 9.6 |
| 48 | 1.2 | -10.3 | 11.4 |
| 49 | 0.9 | 15.7 | 22.3 |
| 50 | 2.3 | 18.4 | 25.4 |
| 51 | 3.9 | 19.4 | 25.8 |
| 52 | 5.5 | 22.4 | 26.3 |
| 53 | 7 | 23.2 | 28.2 |
| 54 | 5.1 | -7.8 | 29.2 |
| 55 | 0.6 | -4.5 | 19.3 |
| 56 | 0 | -0.5 | 14.3 |
| 57 | 0.2 | 2.2 | 9.8 |
| 58 | 0.2 | 1.7 | 5.7 |

… (841 more rows in the original file)

**Sheet: LC**

| t\_s | speed\_kph | trac\_inv\_dc\_kW | pump\_inv\_dc\_kW |
|---|---|---|---|
| 0 | 2.9 | 20.3 | 1.9 |
| 1 | 4.6 | 18.7 | 1.9 |
| 2 | 6.4 | 16.9 | 0.9 |
| 3 | 7.9 | 17.6 | 3.7 |
| 4 | 5.9 | 31.6 | 11.8 |
| 5 | 3.7 | 35.2 | 20.4 |
| 6 | 1.5 | 38.3 | 27.8 |
| 7 | 0.8 | 35.7 | 27.2 |
| 8 | 0.7 | 30.4 | 29.5 |
| 9 | 0.8 | 26 | 30.3 |
| 10 | 0.7 | 23.2 | 30.8 |
| 11 | 1.2 | 12.6 | 10.9 |
| 12 | 2.9 | 15.6 | 8.8 |
| 13 | 5 | 18.4 | 9.4 |
| 14 | 6.8 | 18.6 | 7.1 |
| 15 | 7.2 | -12.8 | 5.8 |
| 16 | 1.1 | -8.4 | 4.3 |
| 17 | 1 | 25.1 | 5.9 |
| 18 | 2.9 | 26.7 | 3.4 |
| 19 | 5 | 29.6 | 5.2 |
| 20 | 6.8 | 31.5 | 5.8 |
| 21 | 8.9 | 33.7 | 4.3 |
| 22 | 10.7 | 35.9 | 5.3 |
| 23 | 12.7 | 37.6 | 3.2 |
| 24 | 15.2 | 38.5 | 4 |
| 25 | 17 | 39.8 | 3.3 |
| 26 | 17.1 | 15.5 | 3.7 |
| 27 | 17.1 | 15.9 | 1.9 |
| 28 | 17 | 16.7 | 2.7 |
| 29 | 17.2 | 16.5 | 2.4 |
| 30 | 17 | 17 | 2.2 |
| 31 | 17.1 | 15.7 | 2.3 |
| 32 | 17 | 15.8 | 2 |
| 33 | 17 | 15.6 | 1.4 |
| 34 | 17 | 16.3 | 2.9 |
| 35 | 17.3 | 15 | 3.7 |
| 36 | 17.1 | 15.8 | 2.7 |
| 37 | 17.3 | 16.9 | 3.1 |
| 38 | 17.1 | 17.5 | 3.1 |
| 39 | 17.2 | 16.6 | 2.2 |
| 40 | 17.4 | 17.6 | 2.9 |
| 41 | 17.3 | 15.7 | 2.9 |
| 42 | 17.6 | 17 | 2 |
| 43 | 17.2 | 16.1 | 2.6 |
| 44 | 17.5 | 17.1 | 3.3 |
| 45 | 17.4 | 17.8 | 1.8 |
| 46 | 17.3 | 16.8 | 2.7 |
| 47 | 17.5 | 16.3 | 4.1 |
| 48 | 17 | -26.6 | 4.4 |
| 49 | 12.1 | -21.7 | 3.9 |
| 50 | 7.1 | -16.6 | 5 |
| 51 | 2 | -11 | 4.8 |
| 52 | 1.1 | 7.7 | 23.6 |
| 53 | 1.5 | 8 | 24.7 |
| 54 | 1.6 | 5.8 | 25.7 |
| 55 | 2.1 | 6.1 | 24.6 |
| 56 | 2.6 | 8.9 | 25 |
| 57 | 2.9 | 8.1 | 26 |
| 58 | 0 | 2.6 | 12.4 |

… (541 more rows in the original file)

**Sheet: RD**

| t\_s | speed\_kph | trac\_inv\_dc\_kW | pump\_inv\_dc\_kW |
|---|---|---|---|
| 0 | 0 | 23.2 | 2.8 |
| 1 | 3.1 | 25.6 | 1.6 |
| 2 | 6.2 | 29.3 | 3.2 |
| 3 | 8.9 | 32.5 | 2.2 |
| 4 | 12.1 | 34.1 | 1.4 |
| 5 | 15.2 | 37.9 | 2.3 |
| 6 | 17.7 | 41.1 | 2.7 |
| 7 | 21 | 43.5 | 2 |
| 8 | 24 | 45.1 | 2.5 |
| 9 | 24.1 | 15.9 | 0.8 |
| 10 | 23.9 | 16.2 | 1.1 |
| 11 | 24.2 | 15.5 | 1.7 |
| 12 | 24 | 16.8 | 3.3 |
| 13 | 24 | 16.5 | 1.8 |
| 14 | 24.1 | 15.3 | 2.6 |
| 15 | 23.9 | 13.9 | 3.2 |
| 16 | 23.9 | 16.1 | 2.1 |
| 17 | 24.3 | 15.8 | 1.7 |
| 18 | 24.1 | 17 | 2.1 |
| 19 | 24.2 | 16.1 | 1.4 |
| 20 | 24.3 | 16 | 1.5 |
| 21 | 23.9 | 17.6 | 3.2 |
| 22 | 23.9 | 16.5 | 2 |
| 23 | 24.4 | 15.5 | 2.4 |
| 24 | 24.4 | 16.3 | 2.6 |
| 25 | 24.1 | 16.5 | 1.9 |
| 26 | 24.2 | 15.3 | 2.9 |
| 27 | 24.3 | 16.5 | 0.5 |
| 28 | 24.4 | 17.2 | 1.8 |
| 29 | 24 | 17 | 1.3 |
| 30 | 24.3 | 16.4 | 1.8 |
| 31 | 24.3 | 15.7 | 2.2 |
| 32 | 24.3 | 15.6 | 1.9 |
| 33 | 24.4 | 15.6 | 1.3 |
| 34 | 24.3 | 17.8 | 3.4 |
| 35 | 24.3 | 17.4 | 2.3 |
| 36 | 24.2 | 15.8 | 3.1 |
| 37 | 24.3 | 14.4 | 2.2 |
| 38 | 24.3 | 16.3 | 1.8 |
| 39 | 24.4 | 16.1 | 2.5 |
| 40 | 24.3 | 15.8 | 1.4 |
| 41 | 24.2 | 16.9 | 2.1 |
| 42 | 24.2 | 16.9 | 1.4 |
| 43 | 24.2 | 15.8 | 2.7 |
| 44 | 24.3 | 16.3 | 1.9 |
| 45 | 24.4 | 16.7 | 1.3 |
| 46 | 24.4 | 14.9 | 2.6 |
| 47 | 24.4 | 17.4 | 2.1 |
| 48 | 24.4 | 17.9 | 2.5 |
| 49 | 24.6 | 15.5 | 1.1 |
| 50 | 24.5 | 17.1 | 2.2 |
| 51 | 24.3 | 17.7 | 3 |
| 52 | 24.4 | 16.1 | 2.1 |
| 53 | 24.4 | 17.1 | 2.2 |
| 54 | 24.6 | 15.6 | 1.3 |
| 55 | 24.4 | 15.8 | 1.8 |
| 56 | 24.4 | 17.6 | 2.4 |
| 57 | 24.6 | 18.2 | 0.7 |
| 58 | 24.6 | 16.7 | 2.7 |

… (241 more rows in the original file)

**Sheet: GR**

| t\_s | speed\_kph | trac\_inv\_dc\_kW | pump\_inv\_dc\_kW |
|---|---|---|---|
| 0 | 4 | 19.3 | 6.4 |
| 1 | 4.1 | 20.1 | 7.7 |
| 2 | 4.2 | 20.7 | 8.1 |
| 3 | 4.2 | 19.8 | 7.9 |
| 4 | 4.2 | 20.2 | 4.9 |
| 5 | 4.3 | 21.1 | 8.8 |
| 6 | 4.3 | 22.2 | 6.2 |
| 7 | 4.2 | 21.9 | 6.2 |
| 8 | 4.3 | 21 | 7 |
| 9 | 4.4 | 22.5 | 6.3 |
| 10 | 4.6 | 22.4 | 6.4 |
| 11 | 4.4 | 23 | 6.5 |
| 12 | 4.4 | 22.2 | 5.7 |
| 13 | 4.7 | 23.6 | 5.9 |
| 14 | 4.8 | 23.5 | 7 |
| 15 | 4.8 | 24.1 | 6.2 |
| 16 | 4.8 | 24.1 | 5.4 |
| 17 | 4.9 | 25.8 | 5.2 |
| 18 | 5.1 | 24.9 | 5 |
| 19 | 5.2 | 24.8 | 4.2 |
| 20 | 5.1 | 24.4 | 6.4 |
| 21 | 3.9 | -5.1 | 4.9 |
| 22 | 0.4 | -1.9 | 3.7 |
| 23 | 0 | 1.7 | 8.4 |
| 24 | 0.2 | 2.6 | 7.8 |
| 25 | 0.3 | 1.6 | 4.1 |
| 26 | 4.9 | 10.6 | 5.2 |
| 27 | 5.1 | 9.8 | 3.2 |
| 28 | 4.9 | 9.2 | 3.7 |
| 29 | 5.1 | 10 | 4 |
| 30 | 5.2 | 11.3 | 4.4 |
| 31 | 5.1 | 9 | 2.8 |
| 32 | 5.3 | 9.8 | 3.4 |
| 33 | 5.7 | 10.5 | 3.9 |
| 34 | 5.5 | 10.1 | 2.9 |
| 35 | 5.6 | 10.6 | 3.1 |
| 36 | 5.7 | 12.4 | 4.1 |
| 37 | 5.6 | 10.3 | 3.4 |
| 38 | 5.6 | 10.5 | 3.2 |
| 39 | 5.7 | 10 | 4.1 |
| 40 | 5.8 | 10.6 | 2.5 |
| 41 | 5.8 | 10.2 | 3.9 |
| 42 | 6 | 11.7 | 4.2 |
| 43 | 5.9 | 12.6 | 4 |
| 44 | 6 | -7 | 3 |
| 45 | 0.4 | -4.5 | 4.5 |
| 46 | 0 | 0.6 | 4.2 |
| 47 | 0.1 | 0.4 | 3.5 |
| 48 | 0.1 | 0.5 | 2.8 |
| 49 | 0.2 | 1.3 | 2.2 |
| 50 | 3.9 | 18.3 | 5.8 |
| 51 | 4.1 | 17.2 | 8 |
| 52 | 4.1 | 18.9 | 5.3 |
| 53 | 4.2 | 19.1 | 7.8 |
| 54 | 3.9 | 20.1 | 6.2 |
| 55 | 4.1 | 19.8 | 6.2 |
| 56 | 4.2 | 18.8 | 5.9 |
| 57 | 4.5 | 20.1 | 8.4 |
| 58 | 4.4 | 19.5 | 6.4 |

… (541 more rows in the original file)

## FC\_hybrid\_component\_candidates\_iss6.xlsx

[Open the file](inputs/FC_hybrid_component_candidates_iss6.xlsx) · Excel workbook, 11 KB

**Sheet: FC modules**

| Fuel cell modules |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Component candidates, FC hybrid compact, issue 6, 12 Nov 2026, T. Mensah |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Supplier model | Rated net power, kW BOL | Loss of rated power at 10,000 h | Altitude derate, % per 100 m above 500 m | Minimum running power, kW net | Voltage, no load, V | Voltage at rated, BOL, V | Voltage at rated, EOL, V | Dry mass, kg | L x W x H, mm | Status |
| FC-20L | Ostrava Hydrogen Power | PM-20 | 20 | 0.1 | 0.006 | 4 | 158 | 96 | 86 | 86 | 760 x 520 x 430 | Approved |
| FC-25A | Northlake Fuel Cell | NL25-G3 | 25 | 0.1 | 0.006 | 5 | 170 | 108 | 97 | 101 | 820 x 560 x 450 | Approved |
| FC-32A | Northlake Fuel Cell | NL32-G3 | 32 | 0.1 | 0.006 | 6.4 | 188 | 120 | 108 | 118 | 900 x 560 x 450 | Approved |
| FC-45A | Northlake Fuel Cell | NL45-G3 | 45 | 0.1 | 0.006 | 9 | 258 | 165 | 149 | 156 | 1040 x 580 x 470 | Approved |
| FC-60V | Vantreight Energy | VX60 | 60 | 0.08 | 0.005 | 12 | 360 | 228 | 210 | 214 | 1180 x 640 x 520 | Approved |
| Net power is at the module terminals with compressor, HT pump and controller already deducted. It is a continuous rating. |   |   |   |   |   |   |   |   |   |   |   |   |
| No ambient derate up to +40 °C. Derates multiply. |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum load change in normal running 1 kW/s, for stack life. Emergency shutdown is immediate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Module efficiency, net, LHV, at end of life |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N |   |   | 20 % load | 40 % | 60 % | 80 % | 100 % |   |   |   |   |   |
| FC-20L |   |   | 0.505 | 0.535 | 0.515 | 0.485 | 0.45 |   |   |   |   |   |
| FC-25A |   |   | 0.515 | 0.545 | 0.525 | 0.498 | 0.463 |   |   |   |   |   |
| FC-32A |   |   | 0.515 | 0.545 | 0.527 | 0.5 | 0.465 |   |   |   |   |   |
| FC-45A |   |   | 0.515 | 0.545 | 0.527 | 0.5 | 0.465 |   |   |   |   |   |
| FC-60V |   |   | 0.51 | 0.54 | 0.525 | 0.5 | 0.47 |   |   |   |   |   |
| Load is % of BOL rated net power. Interpolate between points. Hydrogen LHV 33.33 kWh/kg. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: DC-DC**

| Fuel cell DC/DC converters |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Component candidates, FC hybrid compact, issue 6, 12 Nov 2026, T. Mensah |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Supplier model | Type | Continuous power, kW in | Input V min | Input V max | Input current max continuous, A | Output V min | Output V max | Efficiency | Mass, kg | L x W x H, mm | Status |
| DC-30B | Corrigan Power Conversion | CB30-200 | Unidirectional boost | 30 | 80 | 200 | 240 | 250 | 450 | 0.97 | 16.5 | 410 x 280 x 120 | Approved |
| DC-40B | Corrigan Power Conversion | CB40-200 | Unidirectional boost | 40 | 80 | 200 | 340 | 250 | 450 | 0.97 | 21 | 460 x 300 x 130 | Approved |
| DC-40H | Saltmarsh Drives | SD-4040 | Unidirectional boost | 40 | 210 | 420 | 200 | 260 | 460 | 0.975 | 17.8 | 430 x 290 x 120 | Approved |
| DC-60B | Corrigan Power Conversion | CB60-260 | Unidirectional boost | 60 | 90 | 260 | 500 | 250 | 450 | 0.97 | 31.5 | 560 x 340 x 140 | Approved |
| Ratings at 65 °C coolant. One converter per module, no paralleling. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: ESS packs**

| Energy storage packs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Component candidates, FC hybrid compact, issue 6, 12 Nov 2026, T. Mensah |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Chemistry | Series cells | Nameplate energy, kWh BOL | V min | V nominal | V max | SOC window low | SOC window high | Absolute min SOC | Discharge 10 s, kW | Charge 10 s, kW | Discharge continuous, kW | Charge continuous, kW | One-way efficiency |
| ES-12T | Halden Cell Systems | LTO | 150s | 12.4 | 285 | 345 | 405 | 0.1 | 0.9 | 0.05 | 110 | 96 | 62 | 62 | 0.98 |
| ES-17P | Teviot Battery | NMC power | 96s | 16.8 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 76 | 51 | 38 | 27 | 0.97 |
| ES-25P | Teviot Battery | NMC power | 96s | 24.6 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 108 | 74 | 56 | 40 | 0.97 |
| ES-31P | Teviot Battery | NMC power | 96s | 30.8 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 134 | 92 | 70 | 50 | 0.97 |
| ES-31E | Teviot Battery | NMC energy | 96s | 31 | 288 | 350 | 403 | 0.2 | 0.9 | 0.1 | 86 | 31 | 40 | 15 | 0.96 |
| ES-30F | Halden Cell Systems | LFP | 108s | 30.1 | 281 | 346 | 389 | 0.2 | 0.9 | 0.1 | 58 | 45 | 40 | 30 | 0.97 |
| ES-25H | Teviot Battery | NMC power | 180s | 24.6 | 540 | 657 | 756 | 0.25 | 0.85 | 0.1 | 108 | 74 | 56 | 40 | 0.97 |
| Power figures are supplier guaranteed values at end of life, 10 °C cell temperature, anywhere in the SOC window. No further derate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| End of life is 80 % of nameplate energy. SOC is on actual (aged) capacity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One-way efficiency applies once on discharge and once on charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One pack per machine. The BMS does not support paralleling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: H2 cylinders**

| Hydrogen cylinders, 350 bar |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Component candidates, FC hybrid compact, issue 6, 12 Nov 2026, T. Mensah |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Type | Water volume, L | Outside diameter, mm | Length with valve, mm | Mass with valve, kg empty | H2 full, kg, 350 bar 15 °C | H2 usable, kg, down to 15 bar | Status |
| HT-098 | Ridgemoor Composites | IV | 98 | 330 | 1580 | 43 | 2.35 | 2.23 | Approved |
| HT-122 | Ridgemoor Composites | IV | 122 | 385 | 1430 | 51 | 2.93 | 2.78 | Approved |
| HT-155 | Ridgemoor Composites | IV | 155 | 430 | 1480 | 61 | 3.72 | 3.53 | Approved |
| HT-205 | Bellweather Cylinder | III | 205 | 480 | 1560 | 118 | 4.92 | 4.67 | Approved |
| HT-244 | Ridgemoor Composites | IV | 244 | 535 | 1540 | 92 | 5.86 | 5.56 | Approved |
| Multiple cylinders on one machine must be the same P/N. |   |   |   |   |   |   |   |   |   |
