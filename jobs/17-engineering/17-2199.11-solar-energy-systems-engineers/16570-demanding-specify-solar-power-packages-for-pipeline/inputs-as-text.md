# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Component\_Survey\_2026-07.xlsx

[Open the file](inputs/Component_Survey_2026-07.xlsx) · Excel workbook, 8 KB

**Sheet: PV modules**

| Component survey, July 2026 - what distributors in Houston and Dallas will quote today |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Representative of at least three makes in each row. STC values. For checking that a requirement can be met, not for naming products. |   |   |   |   |   |   |   |   |   |   |   |
| Format | Pmax, W | Voc, V | Vmp, V | Isc, A | Voc coeff, %/C | Pmax coeff, %/C | NOCT, C | Length, mm | Width, mm | Weight, kg | Connector |
| 108 half-cell | 430 | 38.9 | 32.4 | 14.02 | -0.25 | -0.29 | 44 | 1722 | 1134 | 21.5 | MC4 type |
| 120 half-cell | 480 | 42.6 | 35.6 | 14.18 | -0.25 | -0.29 | 44 | 1903 | 1134 | 24 | MC4 type |
| 132 half-cell | 530 | 46.9 | 39.1 | 14.3 | -0.25 | -0.29 | 44 | 2094 | 1134 | 26.8 | MC4 type |
| 144 half-cell | 590 | 51.2 | 42.8 | 14.5 | -0.25 | -0.29 | 44 | 2278 | 1134 | 28.6 | MC4 type |

**Sheet: Batteries**

| Type | Block | Rated, kWh (C/100, 25 C) | Weight, lb | Max depth of discharge | End-of-life capacity | Capacity at 0 C | Capacity at -10 C | Capacity at -20 C | Charge temperature, C | Discharge temperature, C | Charge (absorption), V on 24 V bank | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VRLA AGM, front terminal | 12 V 190 Ah | 2.28 | 132 | 80% | 80% | 0.86 | 0.76 | 0.62 | -20 to 50 | -40 to 50 | 28.8 at 25 C, temperature compensated | Float life 12 yr at 25 C |
| Lithium iron phosphate with BMS | 25.6 V 100 Ah | 2.56 | 50 | 90% | 80% | 0.95 | 0.88 | 0.75 | 0 to 55 | -20 to 60 | 28.4, not compensated | Heater mat option 120 W per block, fed from the block unless ordered otherwise. BMS opens at 20.0 V |
| Nickel-cadmium, pocket plate | 1.2 V 200 Ah x 20 | 4.8 | 480 | 100% | 80% | 0.92 | 0.85 | 0.75 | -40 to 50 | -50 to 60 | 30.0 at 20 C | Vented. Water yearly. 30 week delivery |

**Sheet: Charge controllers**

| Type | PV input max, V | Output, A | Topology | Remarks |
|---|---|---|---|---|
| MPPT, class A | 100 | 40-60 | Buck | Needs PV at least 1.0 V above battery to charge. Div 2 listed version from two makers |
| MPPT, class B | 80 | 30 | Buck-boost | Charges with PV above or below battery. Three makers; one Div 2 listed |
| PWM, telecom grade | 60 | 45 | Series switch | Div 2 listed. Array clamped to battery voltage |

## DS-IGR-010\_Equipment\_Data\_Sheets.pdf

[Open the file](inputs/DS-IGR-010_Equipment_Data_Sheets.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Palmetto Bend Gas Transmission Company
DS-IGR-010
Page 1
Equipment data sheets, remote site DC loads
Compiled from purchase orders for the Instrument Gas Replacement Program. Data extracted from
manufacturer documents. Compiled by M. Ellis, 17 July 2026. Doc. DS-IGR-010.
RTU-1 Remote terminal unit
Supply
9 to 30 V DC. Resets above 30.2 V
Power
7.2 W typical with 12 I/O points, 14 W at start
Ports
2 x RS-485 (Modbus RTU), 1 x Ethernet (Modbus TCP, DNP3)
Ambient
-40 to 70 C
Area
Class I, Division 2, Groups A-D
CM-1 Cellular modem
Supply
9 to 36 V DC
Power
4.8 W average, 11 W peak transmit
Ambient
-30 to 70 C
ST-1 Satellite terminal
Supply
12 to 32 V DC
Power
21 W average at 1-minute poll, 48 W peak transmit
Ambient
-40 to 60 C
XMT Multivariable transmitter
Supply
10.5 to 30 V DC
Power
0.8 W
Ambient
-40 to 80 C
FC-1 Flow computer with ultrasonic meter
Supply
18 to 30 V DC
Power
17 W per run
Ambient
-40 to 60 C
MM-1 Methane point monitor, open path laser
Supply
18 to 32 V DC
Power
9.5 W
Ambient
-40 to 55 C

--- page 2 of 2 ---
Palmetto Bend Gas Transmission Company
DS-IGR-010
Page 2
CV Electric control valve actuator, modulating
Supply
24 V DC, -15% / +15% (20.4 to 27.6 V)
Power
12 W average at typical duty, 60 W while moving
On loss of supply
Stays put
Ambient
-40 to 70 C
VA-1 Mainline valve actuator, quarter turn, for 12 to 20 inch ball valves
Supply at the actuator terminals
21.6 to 31.2 V DC, including during start
Running current
16 A
Starting and seating current
38 A for up to 1.5 s
Stroke time
90 s at 20 C
Electronics, standing by
5.5 W
Space heater
40 W, on its own thermostat in the gear housing. Must remain energized
in service. Stroke time is not assured below 0 C housing temperature
without it
On loss of supply
Stays put. Contacts fail open
Under-voltage
Contactor drops out below 21.6 V. Stroke must be commanded again
Terminals
14 to 2 AWG
Ambient
-30 to 60 C with heater
Area
Class I, Division 1, Group D
CIP-1 Methanol injection pump
Supply
22 to 31 V DC
Power
62 W running, 35% duty at 4 gal/day
Ambient
-40 to 60 C
Area
Class I, Division 2, Group D
GC-1 Gas chromatograph
Supply
24 V DC, 21 to 27 V. Trips at 27.5 V
Power
48 W steady, 130 W for 25 min at warm-up
After power loss
2 hours to first valid analysis. Recalibration if off more than 24 hours
CP-1 Cathodic protection DC converter
Supply
20 to 32 V DC
Power
72 W at 12 V, 5 A
Ambient
-40 to 60 C
```

## ES-E-310\_Rev4\_DC\_Power\_Remote\_Facilities.pdf

[Open the file](inputs/ES-E-310_Rev4_DC_Power_Remote_Facilities.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Palmetto Bend Gas Transmission Company
ES-E-310 Rev 4
Page 1
ES-E-310
DC Power Systems for Remote Facilities
Revision
Date
Prepared
Approved
Description
0
2009-05-11
A. Yang
R. Castille
First issue
2
2012-02-20
A. Yang
J. Lindqvist
Sizing method replaced
3
2014-09-03
A. Yang
J. Lindqvist
Array derate table by region
4
2016-03-14
A. Yang
J. Lindqvist
Panhandle district added; 50 V limit added
1. Scope
1.1 This standard covers stand-alone and float-charged DC power for telemetry, measurement and control at
unattended sites. It applies to new sites and to replacement of existing systems.
1.2 Departures from this standard require approval by the Director of Engineering before a purchase document
is issued. The request states the clause, the departure, the reason and the consequence.
2. References
NFPA 70 National Electrical Code; API RP 500; ASCE 7; IEEE 1013 and IEEE 1562; PBGT ES-S-120
Foundations; PBGT ES-E-105 Area Classification; PBGT SP-000 Preparation of Specifications. Latest edition
applies.
3. Sizing
3.1 Priorities. Priority 1 loads are those needed to see and control the pipeline. Priority 2 loads are all others.
3.2 Design load. Average daily energy of each load in each month, at the load terminals. Add 20% for future
electronics: telemetry, communications, instruments, analyzers and actuator electronics. Heaters, pumps and
cathodic protection are sized for the purpose and receive no addition. Where a load is fed through a DC/DC
converter, divide by 0.94.
3.3 Design month. The month with the lowest ratio of array output to load. Array output is the long-term mean
plane-of-array irradiation for the month, times array STC rating, times the derate in Table 1.
Table 1. District
Soiling
Temperature
(winter)
Mismatch,
wiring
Controller
Aging,
year 20
Product
Matagorda Coast, Piney
Woods
0.95
0.97
0.94
0.95
0.86
0.71
Brush Country, Panhandle
0.93
0.965
0.94
0.95
0.86
0.69
Trans-Pecos
0.90
0.97
0.94
0.95
0.86
0.67
3.4 Array. Array output in the design month shall be not less than 1.2 times the design load, all priorities.
3.5 Battery. Usable energy shall be not less than five days of Priority 1 design load plus three days of Priority 2
design load, taken at the January daily average.
3.6 Usable energy is what the battery delivers to the load at the end of its service life, at the lowest battery
temperature, down to the permitted depth of discharge. Rated capacity = usable energy / (depth of discharge x
end-of-life fraction x temperature factor). Charge efficiency for energy balance is 0.90.
3.7 Recovery. From the permitted depth of discharge, the array shall return the battery to 90% of usable energy
within 15 days of design-month mean irradiation while carrying the design load.

--- page 2 of 2 ---
Palmetto Bend Gas Transmission Company
ES-E-310 Rev 4
Page 2
3.8 Tilt. Fixed, facing due south, latitude plus 15 degrees to the nearest 5 degrees. One tilt may be used for a
group of sites if the result is checked at each.
4. Battery
4.1 Valve-regulated lead-acid, absorbed glass mat, front terminal. Permitted depth of discharge 80%. End-of-life
fraction 0.80.
Table 2. Battery temperature, C
25
10
0
-10
-20
Capacity factor, lead-acid, C/100
1.00
0.93
0.86
0.76
0.62
4.2 Absorption voltage 2.40 V per cell at 25 C, with temperature compensation from a sensor on the battery.
4.3 Battery compartment separate from electronics, ventilated to outdoors. In the Panhandle the battery may be
placed in a buried insulated box.
4.4 Service life five years. Battery replaceable by two people without lifting equipment.
5. Voltage
5.1 System voltage is 24 V DC nominal, negative grounded. Loads connect to the battery bus through fused
terminals. DC/DC converters are used only where a load requires one, and are redundant where they serve
Priority 1 loads.
5.2 No conductor or terminal in the power system, array included, shall exceed 50 V DC to ground or between
conductors under any condition. Field technicians work on these systems without an energized-work permit.
5.3 One low-voltage disconnect opens all loads at 23.0 V and recloses at 25.5 V, to protect the battery.
6. Wiring
6.1 The power system supplier wires to a terminal box on the package. PBGT installs cable from the terminal
box to field devices.
6.2 Field cable is sized for not more than 5% voltage drop at steady running current. Copper, stranded, XHHW-2
in rigid conduit. Largest size landed on a device terminal is 2 AWG.
Table 3. AWG
6
4
2
1
1/0
2/0
DC resistance at 20 C, ohm per 1,000 ft
0.49
0.31
0.19
0.15
0.12
0.10
7. Array and structure
7.1 One pole-mounted array per site on the PBGT standard drilled pier (ES-S-120). Tamper-resistant hardware.
Modules certified to UL 61730.
7.2 Surge protection on array and load circuits. Package grounded to the site grid at one point.
8. Records
8.1 Supplier provides sizing calculations, drawings, battery test certificates, and operating manual for each
package size.
```

## Load\_List\_LL-IGR-001\_RevC.xlsx

[Open the file](inputs/Load_List_LL-IGR-001_RevC.xlsx) · Excel workbook, 13 KB

**Sheet: Devices**

| Load List - Instrument Gas Replacement Program, remote sites |   |   |   |   |   |
|---|---|---|---|---|---|
| LL-IGR-001 Rev C, 22 Jul 2026. SCADA &amp; Automation. 24 VDC. Average watts at the device terminals. |   |   |   |   |   |
| Tag | Device | Average, W | Basis | Priority | Remarks |
| RTU-1 | Remote terminal unit | 7.2 | Vendor typical | 1 |   |
| CM-1 | Cellular modem | 4.8 | Vendor typical | 1 |   |
| ST-1 | Satellite terminal | 21 | Vendor typical, 1-minute poll | 1 | Where there is no cellular |
| XMT | Pressure / temperature transmitter | 0.8 | Vendor typical | 1 |   |
| FC-1 | Flow computer with ultrasonic meter | 17 | Vendor typical, per run | 1 |   |
| MM-1 | Methane point monitor | 9.5 | Vendor typical | 1 |   |
| CV | Electric control valve actuator, modulating | 12 | Pilot estimate | 1 |   |
| VA-1 | Mainline valve actuator, electronics | 5.5 | Vendor quiescent | 1 | Stroke energy neglected: 2 strokes a month |
| VA-1H | Mainline valve actuator, space heater | 4 | 40 W at 10% duty, Nov-Mar | 1 | One per actuator |
| CIP-1 | Methanol injection pump | 21.7 | 62 W at 35% duty, Nov-Mar | 2 | Off Apr-Oct |
| GC-1 | Gas chromatograph | 48 | Vendor, steady after warm-up | 2 |   |
| CP-1 | Cathodic protection DC converter | 72 | Corrosion dept, 12 V / 5 A output | 2 |   |

**Sheet: Site loads**

| Site loads, winter (Nov-Mar) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantity of each device by site. Spare capacity in cell B3 is applied to every row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spare | 0.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | RTU-1 | CM-1 | ST-1 | XMT | FC-1 | MM-1 | CV | VA-1 | VA-1H | CIP-1 | GC-1 | CP-1 | Average, W | Design, W | Design, kWh/day |
| MLV-003 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MLV-007 | 1 | 1 |   | 3 |   | 1 |   | 1 | 1 |   |   |   | 33.4 | 40.08 | 0.9619 |
| MLV-011 | 1 |   | 1 | 3 |   | 1 |   | 1 | 1 | 1 |   |   | 71.3 | 85.56 | 2.0534 |
| MLV-012 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MS-104 | 1 | 1 |   | 4 | 1 | 1 | 1 |   |   | 1 |   |   | 75.4 | 90.48 | 2.1715 |
| MS-109 | 1 |   | 1 | 6 | 3 | 1 | 2 |   |   | 1 | 1 | 1 | 259.2 | 311.04 | 7.465 |
| MLV-021 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MLV-024 | 1 | 1 |   | 3 |   | 1 |   | 1 | 1 |   |   |   | 33.4 | 40.08 | 0.9619 |
| MLV-026 | 1 | 1 |   | 3 |   | 1 |   | 2 | 2 | 1 |   |   | 64.6 | 77.52 | 1.8605 |
| MS-118 | 1 | 1 |   | 5 | 1 | 1 | 1 |   |   | 1 |   |   | 76.2 | 91.44 | 2.1946 |
| MLV-033 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MLV-036 | 1 |   | 1 | 3 |   | 1 |   | 1 | 1 | 1 |   |   | 71.3 | 85.56 | 2.0534 |
| MLV-038 | 1 | 1 |   | 3 |   | 1 |   | 2 | 2 |   |   |   | 42.9 | 51.48 | 1.2355 |
| MS-125 | 1 | 1 |   | 4 | 1 | 1 | 1 |   |   | 1 |   | 1 | 147.4 | 176.88 | 4.2451 |
| MLV-052 | 1 |   | 1 | 3 |   |   |   | 1 | 1 |   |   |   | 40.1 | 48.12 | 1.1549 |
| MLV-055 | 1 |   | 1 | 3 |   | 1 |   | 2 | 2 | 1 |   |   | 80.8 | 96.96 | 2.327 |
| MS-141 | 1 | 1 |   | 5 | 1 | 1 | 2 |   |   | 1 | 1 |   | 136.2 | 163.44 | 3.9226 |
| MLV-058 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MLV-071 | 1 | 1 |   | 3 |   |   |   | 1 | 1 |   |   |   | 23.9 | 28.68 | 0.6883 |
| MLV-074 | 1 |   | 1 | 3 |   | 1 |   | 2 | 2 | 1 |   |   | 80.8 | 96.96 | 2.327 |
| MLV-077 | 1 | 1 |   | 3 |   | 1 |   | 1 | 1 | 1 |   |   | 55.1 | 66.12 | 1.5869 |
| MS-152 | 1 | 1 |   | 4 | 1 | 1 | 1 | 1 | 1 | 1 |   |   | 84.9 | 101.88 | 2.4451 |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| A | 2026-04-14 | M. Ellis | First issue, 19 sites |
| B | 2026-06-03 | M. Ellis | MLV-058, MLV-077, MS-152 added. Methane monitor removed from MLV-003, -012, -021, -033, -052, -058, -071 |
| C | 2026-07-22 | M. Ellis | Third run added at MS-109. GC moved to this package at MS-141. Spare capacity column added at request of Operations |

## MLV-022\_Pilot\_Hourly\_Log\_Nov25-Mar26.csv

[Open the file](inputs/MLV-022_Pilot_Hourly_Log_Nov25-Mar26.csv) · CSV table, 144 KB

| # MLV-022 Cut and Shoot (Montgomery Co.) - pilot electric conversion | historian export 2026-04-07 |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Installed: RTU-1 | CM-1 | XMT x3 | MM-1 | VA-1 | CIP-1. load\_a = total load | hourly mean at the battery. Power from temporary generator trailer. |
| timestamp | bus\_v | load\_a | ambient\_f | pump\_run\_min | valve\_strokes |   |
| 2025-11-01 00:00 | 26.39 | 1.938 | 59.9 | 21.1 | 0 |   |
| 2025-11-01 01:00 | 26.31 | 1.974 | 58.8 | 21.5 | 0 |   |
| 2025-11-01 02:00 | 26.17 | 1.891 | 56.4 | 19.4 | 0 |   |
| 2025-11-01 03:00 | 26.35 | 1.89 | 57.9 | 19.8 | 0 |   |
| 2025-11-01 04:00 | 26.38 | 2.0 | 57.2 | 22.7 | 0 |   |
| 2025-11-01 05:00 | 26.27 | 2.0 | 58.1 | 21.8 | 0 |   |
| 2025-11-01 06:00 | 26.33 | 1.954 | 58.8 | 21.3 | 0 |   |
| 2025-11-01 07:00 | 26.22 | 1.961 | 61.8 | 21.3 | 0 |   |
| 2025-11-01 08:00 | 26.79 | 1.95 | 63.0 | 21.8 | 0 |   |
| 2025-11-01 09:00 | 27.29 | 1.766 | 63.9 | 18.5 | 0 |   |
| 2025-11-01 10:00 | 27.6 | 1.803 | 66.6 | 20.1 | 0 |   |
| 2025-11-01 11:00 | 27.9 | 1.906 | 67.7 | 23.3 | 0 |   |
| 2025-11-01 12:00 | 27.86 | 1.911 | 70.0 | 22.9 | 0 |   |
| 2025-11-01 13:00 | 27.79 | 1.858 | 69.5 | 21.4 | 0 |   |
| 2025-11-01 14:00 | 27.55 | 1.755 | 70.6 | 18.2 | 0 |   |
| 2025-11-01 15:00 | 27.24 | 1.834 | 71.9 | 20.0 | 0 |   |
| 2025-11-01 16:00 | 26.78 | 1.982 | 70.4 | 22.7 | 0 |   |
| 2025-11-01 17:00 | 26.25 | 1.963 | 70.5 | 21.1 | 0 |   |
| 2025-11-01 18:00 | 26.35 | 1.949 | 69.0 | 21.2 | 0 |   |
| 2025-11-01 19:00 | 26.31 | 1.959 | 67.4 | 21.7 | 0 |   |
| 2025-11-01 20:00 | 26.25 | 2.045 | 65.7 | 22.9 | 0 |   |
| 2025-11-01 21:00 | 26.37 | 2.023 | 62.8 | 22.8 | 0 |   |
| 2025-11-01 22:00 | 26.3 | 2.008 | 62.4 | 22.1 | 0 |   |
| 2025-11-01 23:00 | 26.35 | 1.973 | 60.1 | 21.8 | 0 |   |
| 2025-11-02 00:00 | 26.29 | 2.017 | 51.9 | 22.7 | 0 |   |
| 2025-11-02 01:00 | 26.27 | 1.984 | 49.4 | 21.7 | 0 |   |
| 2025-11-02 02:00 | 26.37 | 1.937 | 48.1 | 21.3 | 0 |   |
| 2025-11-02 03:00 | 26.32 | 1.987 | 48.4 | 21.6 | 0 |   |
| 2025-11-02 04:00 | 26.38 | 1.998 | 48.1 | 22.2 | 0 |   |
| 2025-11-02 05:00 | 26.34 | 1.951 | 49.2 | 21.0 | 0 |   |
| 2025-11-02 06:00 | 26.29 | 1.896 | 52.0 | 20.9 | 0 |   |
| 2025-11-02 07:00 | 26.33 | 1.941 | 53.4 | 20.6 | 0 |   |
| 2025-11-02 08:00 | 26.52 | 1.91 | 56.6 | 20.5 | 0 |   |
| 2025-11-02 09:00 | 26.82 | 1.907 | 59.3 | 21.0 | 0 |   |
| 2025-11-02 10:00 | 27.0 | 1.914 | 61.7 | 21.1 | 0 |   |
| 2025-11-02 11:00 | 27.12 | 1.882 | 64.7 | 20.9 | 0 |   |
| 2025-11-02 12:00 | 27.1 | 1.901 | 67.3 | 21.3 | 0 |   |
| 2025-11-02 13:00 | 27.12 | 1.838 | 69.0 | 19.4 | 0 |   |
| 2025-11-02 14:00 | 27.0 | 1.964 | 70.9 | 22.8 | 0 |   |
| 2025-11-02 15:00 | 26.78 | 1.878 | 70.9 | 19.8 | 0 |   |
| 2025-11-02 16:00 | 26.47 | 1.933 | 70.4 | 20.3 | 0 |   |
| 2025-11-02 17:00 | 26.35 | 1.969 | 71.0 | 21.4 | 0 |   |
| 2025-11-02 18:00 | 26.22 | 1.918 | 68.2 | 19.8 | 0 |   |
| 2025-11-02 19:00 | 26.29 | 1.88 | 64.8 | 18.7 | 0 |   |
| 2025-11-02 20:00 | 26.23 | 1.879 | 63.0 | 20.0 | 0 |   |
| 2025-11-02 21:00 | 26.19 | 2.008 | 59.6 | 22.5 | 0 |   |
| 2025-11-02 22:00 | 26.28 | 1.954 | 55.4 | 21.0 | 0 |   |
| 2025-11-02 23:00 | 26.25 | 2.009 | 53.1 | 21.8 | 0 |   |
| 2025-11-03 00:00 | 26.23 | 1.928 | 52.0 | 20.3 | 0 |   |
| 2025-11-03 01:00 | 26.31 | 1.888 | 50.7 | 19.5 | 0 |   |
| 2025-11-03 02:00 | 26.18 | 1.97 | 50.2 | 22.2 | 0 |   |
| 2025-11-03 03:00 | 26.37 | 1.969 | 51.0 | 21.6 | 0 |   |
| 2025-11-03 04:00 | 26.3 | 1.881 | 51.0 | 19.8 | 0 |   |
| 2025-11-03 05:00 | 26.27 | 1.963 | 52.8 | 21.3 | 0 |   |
| 2025-11-03 06:00 | 26.22 | 1.93 | 51.8 | 20.8 | 0 |   |
| 2025-11-03 07:00 | 26.3 | 1.899 | 53.8 | 19.9 | 0 |   |
| 2025-11-03 08:00 | 26.8 | 1.854 | 55.4 | 19.4 | 0 |   |

… (3,547 more rows in the original file)

## PS-2026-118\_Siting\_Memo\_2026-07-30.pdf

[Open the file](inputs/PS-2026-118_Siting_Memo_2026-07-30.pdf) · PDF, 4 KB

```
Palmetto Bend Gas Transmission Company
PS-2026-118
Page 1
Memorandum
To
Judith Wang, Manager, Electrical & Controls Engineering
From
Pamela West, Process Safety; Sandra Nunez, P.E., Civil & Structural
Date
July 30, 2026
Subject
Remote PV packages: area classification, wind and flood limits
Reference
PS-2026-118
You asked us for one document covering where the power packages can sit and what the standard foundation
will carry. Section 1 is Pamela's. Section 2 is Sandra's.
1. Area classification
The gas is Class I, Group D. The extents below are from ES-E-105, horizontal, measured from the release
source. All are outdoors with free air movement. Inside the Division 2 extent, everything in the package must be
suitable for Division 2, with no allowance for equipment that is "normally off".
Release source
Division 1 extent
Division 2 extent
Valves, flanges, threaded fittings
None
15 ft
Relief or blowdown vent outlet
5 ft
25 ft
Pig launcher or receiver closure
5 ft
25 ft
Gas chromatograph sample vent
18 in
5 ft
Pad-to-source distances were taped by Operations and are in the site register. There is no plan to move vents or
closures.
A package that creates its own hazard is treated like any other source. A battery that gives off hydrogen needs
its compartment ventilated and kept separate from anything that can spark. Lithium batteries have not been
used on our right-of-way before. I have no objection in principle for an unattended outdoor site. I would expect a
listed battery, a listed management system and a word with the county fire marshal where one has jurisdiction.
2. Wind, foundation and flood
The standard drilled pier and 8-inch pole (drawing C-2207) were checked for a single array at tilts up to 50
degrees, using the wind speeds in the register. Module area is gross area, length times width.
Design wind speed
Maximum module area on one pole
140 mph and above
90 sq ft
Below 140 mph
180 sq ft
There is room on each pad for one pole. A second pole, or a ballasted ground rack, does not fit with the required
truck clearance.
In Zone A and AE, the underside of the battery and of any electronics goes no lower than two feet above base
flood elevation. Where no elevation is published, use three feet above pad grade. The standard elevated
platform (C-2214) carries a maximum of 1,500 lb, including the enclosure. A typical empty aluminum enclosure
of this size weighs about 350 lb. Larger platforms mean a new pier design, a soil boring and about 14 weeks.
The pier design covers the weight of the array and pole only. Battery enclosures sit on the pad or the platform.
Pamela West, CSP
Process Safety
Sandra Nunez, P.E.
Civil & Structural
```

## RE\_Remote\_PV\_power\_packages\_input.eml

[Open the file](inputs/RE_Remote_PV_power_packages_input.eml) · email, 4 KB

```
From: Bryan Walsh <bryan.walsh@palmettobendgas.com>
To: Judith Wang <judith.wang@palmettobendgas.com>
Cc: Terry Johnson <terry.johnson@palmettobendgas.com>, Ashley Boyd <ashley.boyd@palmettobendgas.com>, Maxine Ellis <maxine.ellis@palmettobendgas.com>
Date: Wed, 12 Aug 2026 16:48:09 -0500
Subject: RE: RE: Remote PV power packages - input for the specification

Judith,

From Supply Chain:

- Four integrators are prequalified: two in Houston, one in Midland, one in Tulsa. All four build to order. None makes its own batteries or modules.
- One lump-sum price per package size, plus a unit price for each option. I can manage three sizes at most. A fourth would put us below the volume break on every size.
- No brand names. I need at least three makes available for every major component or I have to file a sole source justification.
- I do not want a bidder question period longer than one week. On the last skid package we answered 61 questions, and most were about who supplies what and how it will be tested.
- First four units at site by 26 February 2027. The rest by 30 June 2027.

Bryan Walsh
Category Manager, Electrical & Instrumentation
Palmetto Bend Gas Transmission Company


From: Terry Johnson
Sent: Tuesday, August 11, 2026 7:12 AM
To: Judith Wang
Cc: Ashley Boyd; Bryan Walsh; Maxine Ellis
Subject: RE: Remote PV power packages - input for the specification

Judith,

Field Operations input.

1. The furthest sites are three hours from a yard. In the wet season some of the coast sites cannot be reached for a week. I have 11 technicians for all of this.
2. Scheduled visits are twice a year. Please do not give me anything that needs filters changed monthly.
3. Two technicians and a service truck. No crane. Anything we have to replace has to come off by hand.
4. We have lost arrays to theft three times in the Brush Country.
5. The same spare parts on every site, as far as you can.
6. The outage log is attached to the work request. The Gulf and Piney Woods sites go down most winters. My people have load-tested those batteries and they are good.

Terry Johnson
Superintendent, Remote Operations


From: Ashley Boyd
Sent: Monday, August 10, 2026 2:36 PM
To: Judith Wang
Cc: Terry Johnson; Bryan Walsh; Maxine Ellis
Subject: RE: Remote PV power packages - input for the specification

Judith,

For corrosion and flow assurance:

Cathodic protection. MS-109 and MS-125 need 5 A each. The pipe holds its polarization for some time after the current stops. We have had rectifiers out for two weeks waiting on parts and the readings were back to normal within days. I would not want them out longer than 14 days at a stretch.

Methanol. The rates in the load list hold down to 25 F ambient at current water content. The gas cools through the regulators, so the runs form hydrates when it is cold, not only when it is freezing. In February 2021 the pump at MS-131 was off for a little under six days. The run was plugged on the second morning. We shut in a producer for four days and it took a hot oil truck to clear. From April through October the pumps are locked out.

Ashley Boyd
Corrosion & Flow Assurance


From: Judith Wang
Sent: Friday, August 7, 2026 10:05 AM
To: Ashley Boyd; Terry Johnson; Bryan Walsh; Maxine Ellis
Subject: Remote PV power packages - input for the specification

All,

Engineering will shortly prepare the specification for the stand-alone PV packages at the 22 remote sites. Please send me by Wednesday whatever your group needs the specification to reflect. Pamela and Sandra have already sent theirs.

Judith Wang
Manager, Electrical & Controls Engineering
```

## Remote\_Power\_Outage\_Log.xlsx

[Open the file](inputs/Remote_Power_Outage_Log.xlsx) · Excel workbook, 8 KB

**Sheet: Outages**

| Remote Power Outage Log, stand-alone PV sites in service |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Work management export, 10 Aug 2026. 14 existing PV-powered RTU and meter sites, built 2012-2020 to ES-E-310. |   |   |   |   |   |   |   |
| Date | Site | Region | Hours without load | Bus voltage at fault | Technician remarks | Cause code | Cost, \$ |
| 2017-08-28 | MS-129 | Matagorda Coast |   | 22.1 | Battery box under water. Bank and charger replaced. | Flood | 1840 |
| 2017-11-25 | MLV-014 | Matagorda Coast | 71 | 22.9 | LVD open. Reset itself when sun returned. | Low battery | 0 |
| 2017-11-18 | MLV-027 | Piney Woods | 88 | 23 | LVD open. Battery load-tested good. | Low battery | 350 |
| 2018-07-19 | MS-133 | Brush Country |   | 24 | Bank at 38% of rated. In service 3.5 yr. Replaced. | Battery end of life | 4120 |
| 2018-11-22 | MLV-014 | Matagorda Coast | 52 | 22.9 | LVD open. Nothing wrong found. | Low battery | 0 |
| 2018-12-30 | MLV-072 | Panhandle |   | 30.9 | RTU resetting repeatedly from 06:40. Cleared by itself about 09:30. 11 F overnight, clear. | No cause found | 410 |
| 2019-01-26 | MS-129 | Matagorda Coast | 84 | 23 | LVD open. Array clean, charger OK. | Low battery | 380 |
| 2019-03-08 | MS-142 | Trans-Pecos |   | 26.8 | Array 20% down on last visit. Washed. | Dust | 260 |
| 2019-08-06 | MS-133 | Brush Country |   | 26.4 | Charger shut down on temperature, 118 F in shade. Door facing west. | Charger | 690 |
| 2019-12-13 | MLV-014 | Matagorda Coast | 40 | 22.9 | LVD open. | Low battery | 0 |
| 2020-01-16 | MS-129 | Matagorda Coast | 113 | 22.9 | LVD open. Trailer genset sent. | Low battery | 2350 |
| 2020-01-16 | MLV-014 | Matagorda Coast | 96 | 23 | LVD open. Could not see valve position from control room. | Low battery | 420 |
| 2020-05-11 | MS-142 | Trans-Pecos |   | 27 | Hail. Two modules cracked, still producing. | Weather | 980 |
| 2020-07-02 | MLV-034 | Brush Country |   | 0 | Both modules and 60 ft of cable stolen. | Theft | 2760 |
| 2020-12-29 | MS-129 | Matagorda Coast | 101 | 22.8 | LVD open. Same as January. | Low battery | 380 |
| 2021-02-14 | MLV-014 | Matagorda Coast | 126 | 22.7 | LVD open. | Low battery | 0 |
| 2021-02-15 | MS-131 | Piney Woods | 139 | 22.8 | LVD open, methanol pump off with everything else. Run plugged at the orifice fitting. | Low battery | 31400 |
| 2021-02-15 | MLV-027 | Piney Woods | 131 | 22.8 | LVD open. | Low battery | 0 |
| 2021-02-16 | MLV-034 | Brush Country | 118 | 22.9 | LVD open. | Low battery | 0 |
| 2021-02-17 | MLV-072 | Panhandle | 160 | 11.4 | Bank split, four of four cases. Had been at LVD two days. | Battery failure | 5210 |
| 2021-02-19 | MS-131 | Piney Woods |   |   | Charger would not restart on full sun with bank at 9 V. Jumped from truck. | Charger | 540 |
| 2021-06-24 | MS-133 | Brush Country |   | 24.2 | Bank at 45% of rated. In service 3 yr. Replaced. | Battery end of life | 4380 |
| 2021-11-27 | MLV-027 | Piney Woods | 93 | 22.9 | LVD open. | Low battery | 0 |
| 2021-12-26 | MS-129 | Matagorda Coast | 77 | 23 | LVD open. | Low battery | 390 |
| 2022-01-12 | MLV-014 | Matagorda Coast | 108 | 22.9 | LVD open. Second site visit this winter. | Low battery | 430 |
| 2022-01-22 | MS-151 | Panhandle |   | 30.7 | Meter transmitter bus fault 07:05 to 09:10. 9 F. | No cause found | 390 |
| 2022-07-15 | MLV-034 | Brush Country |   | 26.6 | Grackle nest behind array. Two strings whitewashed. | Birds | 240 |
| 2022-12-13 | MS-131 | Piney Woods | 121 | 22.8 | LVD open. Trailer genset sent. | Low battery | 2410 |
| 2023-01-11 | MS-129 | Matagorda Coast | 166 | 22.8 | LVD open. Trailer genset sent. | Low battery | 2390 |
| 2023-01-13 | MLV-014 | Matagorda Coast | 139 | 22.9 | LVD open. | Low battery | 0 |
| 2023-05-30 | MLV-034 | Brush Country |   | 0 | Array stolen again. | Theft | 2910 |
| 2023-08-21 | MS-133 | Brush Country |   | 26.9 | New bank never reaches absorption in afternoons since June. Charger in bulk all day. Modules swapped 2022 for 60-cell, Vmp 30.6 V. | No cause found | 610 |
| 2023-12-23 | MLV-072 | Panhandle | 44 | 23 | LVD open. Snow on array. | Low battery | 450 |
| 2024-01-17 | MLV-027 | Piney Woods | 76 | 22.9 | LVD open. | Low battery | 0 |
| 2024-01-22 | MS-131 | Piney Woods | 171 | 22.8 | LVD open. Trailer genset sent. | Low battery | 2480 |
| 2024-07-08 | MS-129 | Matagorda Coast |   |   | Beryl. Pole standing, one module gone. | Weather | 1620 |
| 2025-01-21 | MS-131 | Piney Woods | 64 | 22.9 | LVD open. Snow on array. | Low battery | 410 |
| 2025-08-14 | MS-142 | Trans-Pecos |   | 26.9 | Enclosure filter blocked with dust. 136 F inside. | Charger | 300 |
| 2026-01-26 | MLV-072 | Panhandle |   | 30.8 | RTU resetting, 06:55 to 09:00. 6 F. | No cause found | 400 |

## Remote\_Site\_Register\_Rev6.xlsx

[Open the file](inputs/Remote_Site_Register_Rev6.xlsx) · Excel workbook, 10 KB

**Sheet: Site register**

| Remote Site Register - Instrument Gas Replacement Program |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 6, 5 Aug 2026. Field Operations / Electrical &amp; Controls. 22 sites without utility service. Distances taped or wheeled on site, Jan-Apr 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | County | Lat | Long | Weather station | Site type | RMV | Package pad, ft | Nearest release source to pad | Pad edge to that source, ft | Cable route, pad to farthest actuator or instrument, ft | Design wind, mph (ASCE 7-22, RC III) | Exposure | FEMA zone | BFE, ft NAVD88 |
| MLV-003 | Tres Palacios East | Matagorda | 28.842 | -96.061 | PSX | Mainline valve | N | 12 x 20 | Valve / flanges | 26 | 48 | 152 | D | AE | 12 |
| MLV-007 | Caney Creek | Matagorda | 28.905 | -95.842 | PSX | Mainline valve | Y | 12 x 20 | Valve / flanges | 31 | 62 | 150 | C | X |   |
| MLV-011 | Linnville Bayou | Brazoria | 29.021 | -95.688 | PSX | Mainline valve | Y | 14 x 24 | Relief / blowdown vent | 44 | 210 | 150 | C | AE | 17 |
| MLV-012 | Jones Creek | Brazoria | 28.968 | -95.47 | PSX | Mainline valve | N | 12 x 20 | Valve / flanges | 22 | 40 | 155 | D | AE | 13 |
| MS-104 | Markham Interconnect | Matagorda | 28.951 | -96.066 | PSX | Meter station | - | 16 x 24 | Pig launcher closure | 38 | 70 | 148 | C | AE | 31 |
| MS-109 | Old Ocean Delivery | Brazoria | 29.082 | -95.75 | PSX | Meter station | - | 16 x 24 | Relief / blowdown vent | 41 | 85 | 148 | C | X |   |
| MLV-021 | Peach Creek | Montgomery | 30.281 | -95.17 | CXO | Mainline valve | N | 12 x 20 | Valve / flanges | 24 | 44 | 130 | B | AE | 71 |
| MLV-024 | Dacus | Montgomery | 30.436 | -95.802 | CXO | Mainline valve | Y | 12 x 20 | Valve / flanges | 28 | 55 | 124 | C | X |   |
| MLV-026 | Big Creek | San Jacinto | 30.502 | -95.092 | CXO | Mainline valve (dual) | N | 14 x 20 | Valve / flanges | 22 | 50 | 126 | B | X |   |
| MS-118 | Roans Prairie Receipt | Grimes | 30.588 | -95.948 | CXO | Meter station | - | 14 x 20 | Relief / blowdown vent | 17 | 36 | 122 | C | X |   |
| MLV-033 | Fowlerton | La Salle | 28.463 | -98.812 | COT | Mainline valve | N | 12 x 20 | Valve / flanges | 25 | 45 | 118 | C | X |   |
| MLV-036 | San Miguel Creek | McMullen | 28.602 | -98.611 | COT | Mainline valve | Y | 14 x 20 | Pig launcher closure | 19 | 58 | 118 | C | A |   |
| MLV-038 | Derby | Frio | 28.768 | -99.134 | COT | Mainline valve (dual) | Y | 14 x 20 | Valve / flanges | 27 | 74 | 115 | C | X |   |
| MS-125 | Three Rivers Receipt | Live Oak | 28.467 | -98.19 | COT | Meter station | - | 16 x 30 | Relief / blowdown vent | 52 | 90 | 121 | C | X |   |
| MLV-052 | Coyanosa Draw | Pecos | 31.208 | -103.06 | FST | Mainline valve | N | 12 x 20 | Valve / flanges | 30 | 52 | 112 | C | X |   |
| MLV-055 | Tunas Creek | Pecos | 30.902 | -102.282 | FST | Mainline valve (dual) | Y | 14 x 24 | Relief / blowdown vent | 36 | 165 | 112 | C | X |   |
| MS-141 | Gomez Plant Tailgate | Pecos | 30.978 | -103.011 | FST | Meter station | - | 16 x 30 | Relief / blowdown vent | 60 | 95 | 112 | C | X |   |
| MLV-058 | Hovey Road | Pecos | 30.611 | -103.142 | FST | Mainline valve | N | 12 x 20 | Valve / flanges | 24 | 41 | 112 | C | X |   |
| MLV-071 | Wolf Creek | Ochiltree | 36.241 | -100.702 | PYX | Mainline valve | N | 12 x 20 | Valve / flanges | 26 | 47 | 114 | C | X |   |
| MLV-074 | Kiowa Creek | Lipscomb | 36.318 | -100.251 | PYX | Mainline valve (dual) | Y | 14 x 24 | Valve / flanges | 29 | 80 | 114 | C | X |   |
| MLV-077 | Higgins | Lipscomb | 36.14 | -100.048 | PYX | Mainline valve | N | 12 x 20 | Valve / flanges | 23 | 46 | 114 | C | X |   |
| MS-152 | Perryton South Receipt | Ochiltree | 36.332 | -100.798 | PYX | Meter station | - | 14 x 20 | Valve / flanges | 11 | 38 | 114 | C | X |   |

… (more columns in the original file)

**Sheet: Notes**

- Station codes: PSX = Matagorda Coast; CXO = Piney Woods; COT = Brush Country; FST = Trans-Pecos; PYX = Panhandle
- RMV = rupture-mitigation valve. N = other mainline valve. Dual = two valves, two actuators.
- BFE = base flood elevation from current panels, or from the county where the panel is preliminary.
- All pad-to-source and route distances are horizontal. Pad is the ground set aside for the power package. Its center is where the pole would go.
- Utility distance is to the nearest energized single-phase line. No service quotes have been requested.
- Salt water = nearest bay, tidal bayou or Gulf shore.
- MLV-022 (Cut and Shoot) is the pilot and is not in this program. It went to utility service in April 2026.

## SA-2026-077\_Functional\_Needs.docx

[Open the file](inputs/SA-2026-077_Functional_Needs.docx) · Word document, 37 KB

To: Judith Wang, Manager, Electrical & Controls Engineering  
From: Maxine Ellis, Lead, SCADA & Automation  
Date: August 4, 2026  
Reference: SA-2026-077

This sets out what SCADA & Automation needs from the power packages at the 22 remote sites. The load list is LL-IGR-001 Rev C. Equipment data sheets are in DS-IGR-010.

#### 1. What changes at these sites

Today the mainline valves are stroked by gas-hydraulic operators and the meter run valves by gas. Both vent. The program replaces them with electric actuators. After the change, nothing at the site works without the DC supply.

The gas-hydraulic operators carry stored pressure for two full strokes with the line down and no outside power. The electric actuator has no stored energy of its own. The seven rupture-mitigation valves marked in the site register must be able to close within 30 minutes of a rupture being identified. Operations will not accept less than they have now.

#### 2. Availability

| **Loads**  | **Availability of power at the terminal box**      |
|------------|----------------------------------------------------|
| Priority 1 | 99.95%, averaged over the 2013-2024 weather record |
| Priority 2 | 97%, averaged over the same record                 |

This is the share of hours in which the load has power within its voltage range. Planned maintenance is excluded. The figure applies at each site, not to the program as a whole. Priority 1 matches what the control room is held to for communications with remote valves.

#### 3. Data to the control room

The RTU has spare capacity for up to 24 registers from the package. Modbus RTU over RS-485 is preferred. We have two spare dry-contact inputs at each site. Please say what you think should be on them. The controller in use today gives us bus voltage only, and by the time the voltage moves there is little left to do about it.

#### 4. Loads

Priorities are in the load list. The gas chromatograph at MS-141 and MS-109 produces billing data. If it is out, Measurement uses the last good analysis for up to 48 hours.

The pilot at MLV-022 ran from November through March on a generator trailer. The hourly record has been exported for your use. All five monthly stroke tests passed.

Maxine Ellis

## SP-000\_Rev7\_Preparation\_of\_Specifications.docx

[Open the file](inputs/SP-000_Rev7_Preparation_of_Specifications.docx) · Word document, 37 KB

Palmetto Bend Gas Transmission Company, Engineering. Revision 7, February 9, 2023. Owner: A. Yang.

#### 1. Purpose

This procedure governs specifications issued with a request for quotation. A specification tells bidders what must be supplied and how PBGT will decide that it has been supplied. It does not tell bidders how to design it unless PBGT has a reason to fix the design.

#### 2. Numbering

Specifications are numbered SP-\[discipline\]-\[number\]. The number for stand-alone PV power packages is SP-E-3420. First issue for quotation is Revision A. Each requirement has its own number so that bidders can answer it line by line.

#### 3. Wording

"Shall" is a requirement on the supplier. "Will" states what PBGT does. "Should" is a preference and is not scored.

One requirement to a numbered item. Give the value, the unit and the condition at which it applies.

Makes and models are not named. Where an existing PBGT device sets an interface, state the interface.

A referenced code or standard is cited by number, with the part that applies. A blanket list of codes is not a requirement.

#### 4. Contents

Scope and supply limits; site and service conditions; performance requirements; component requirements; interfaces; verification; documentation; information required with the quotation; schedule of package sizes and sites. The order may be changed to suit.

#### 5. Verification

Each requirement is verified by inspection, analysis, test or demonstration, at the supplier's works or at site. The specification says which, and gives the acceptance value.

#### 6. Departures from PBGT standards

A specification does not depart from a PBGT standard silently. The department asks for approval first, in a note to the Director of Engineering. The specification then states the approved requirement only. It does not argue the case.

#### 7. Checking

Calculations that support a value in the specification are kept in a design basis workbook, cross-referenced to the requirement number, with the inputs visible. Another engineer must be able to change an input and see the result.

## Weather\_Daily\_2013-2024.csv

[Open the file](inputs/Weather_Daily_2013-2024.csv) · CSV table, 949 KB

| # Palmetto Bend Gas Transmission Company - Electrical &amp; Controls Engineering |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Daily weather record for stand-alone PV work | 1 Jan 2013 - 31 Dec 2024 | 5 stations |   |   |   |   |   |
| # Satellite-derived irradiation and station temperature | compiled 6/2026. Daily totals kWh/m2-day; temperatures deg C | air. |   |   |   |   |   |
| # ghi = global horizontal. poa30 / poa45 / poa60 = plane of array | facing due south | at that tilt; isotropic sky | ground reflectance 0.20. |   |   |   |   |
| # Open horizon. Clean | snow-free surface. |   |   |   |   |   |   |
| # Stations: PSX Matagorda Coast \| CXO Piney Woods \| COT Brush Country \| FST Trans-Pecos \| PYX Panhandle |   |   |   |   |   |   |   |
| station | date | tmin\_c | tmax\_c | ghi | poa30 | poa45 | poa60 |
| PSX | 2013-01-01 | 9.2 | 16.8 | 2.73 | 3.38 | 3.48 | 3.42 |
| PSX | 2013-01-02 | 11.6 | 20.9 | 3.92 | 6.09 | 6.67 | 6.85 |
| PSX | 2013-01-03 | 15.4 | 24.6 | 3.91 | 6.06 | 6.62 | 6.79 |
| PSX | 2013-01-04 | 12.0 | 19.5 | 2.71 | 3.31 | 3.39 | 3.32 |
| PSX | 2013-01-05 | 14.9 | 23.3 | 3.33 | 4.62 | 4.92 | 4.95 |
| PSX | 2013-01-06 | 12.7 | 19.9 | 2.43 | 2.79 | 2.81 | 2.71 |
| PSX | 2013-01-07 | 11.2 | 18.2 | 2.35 | 2.65 | 2.65 | 2.54 |
| PSX | 2013-01-08 | 8.9 | 14.7 | 1.43 | 1.42 | 1.35 | 1.24 |
| PSX | 2013-01-09 | 8.5 | 18.1 | 4.25 | 6.71 | 7.36 | 7.56 |
| PSX | 2013-01-10 | 6.4 | 14.6 | 3.24 | 4.33 | 4.56 | 4.55 |
| PSX | 2013-01-11 | 11.0 | 18.2 | 2.51 | 2.89 | 2.9 | 2.8 |
| PSX | 2013-01-12 | 10.1 | 19.6 | 4.24 | 6.61 | 7.23 | 7.41 |
| PSX | 2013-01-13 | 11.9 | 19.9 | 3.11 | 4.0 | 4.16 | 4.12 |
| PSX | 2013-01-14 | 12.1 | 20.3 | 3.24 | 4.25 | 4.44 | 4.41 |
| PSX | 2013-01-15 | 6.5 | 15.2 | 3.72 | 5.31 | 5.68 | 5.73 |
| PSX | 2013-01-16 | 10.0 | 19.4 | 4.27 | 6.55 | 7.14 | 7.29 |
| PSX | 2013-01-17 | 8.7 | 17.0 | 3.41 | 4.55 | 4.78 | 4.76 |
| PSX | 2013-01-18 | 9.0 | 15.7 | 2.21 | 2.37 | 2.32 | 2.19 |
| PSX | 2013-01-19 | 9.4 | 15.5 | 1.69 | 1.7 | 1.62 | 1.5 |
| PSX | 2013-01-20 | 9.1 | 16.1 | 2.42 | 2.66 | 2.63 | 2.5 |
| PSX | 2013-01-21 | 3.5 | 9.7 | 1.76 | 1.78 | 1.7 | 1.58 |
| PSX | 2013-01-22 | 6.1 | 11.1 | 0.87 | 0.83 | 0.78 | 0.71 |
| PSX | 2013-01-23 | 13.0 | 19.2 | 1.76 | 1.77 | 1.7 | 1.57 |
| PSX | 2013-01-24 | 10.7 | 16.4 | 1.39 | 1.36 | 1.29 | 1.18 |
| PSX | 2013-01-25 | 6.6 | 14.5 | 3.24 | 4.0 | 4.11 | 4.02 |
| PSX | 2013-01-26 | 4.0 | 10.4 | 1.95 | 1.99 | 1.91 | 1.77 |
| PSX | 2013-01-27 | 3.5 | 10.1 | 2.25 | 2.36 | 2.29 | 2.15 |
| PSX | 2013-01-28 | 5.6 | 12.9 | 2.76 | 3.1 | 3.08 | 2.94 |
| PSX | 2013-01-29 | 2.3 | 8.2 | 1.64 | 1.62 | 1.54 | 1.41 |
| PSX | 2013-01-30 | 0.6 | 9.0 | 3.78 | 4.93 | 5.14 | 5.07 |
| PSX | 2013-01-31 | 0.5 | 6.7 | 1.93 | 1.95 | 1.86 | 1.72 |
| PSX | 2013-02-01 | -0.3 | 5.7 | 1.75 | 1.74 | 1.65 | 1.52 |
| PSX | 2013-02-02 | 0.4 | 8.9 | 3.92 | 5.12 | 5.33 | 5.25 |
| PSX | 2013-02-03 | 6.2 | 13.3 | 2.73 | 2.98 | 2.93 | 2.77 |
| PSX | 2013-02-04 | 2.2 | 11.2 | 4.46 | 6.16 | 6.5 | 6.47 |
| PSX | 2013-02-05 | 4.8 | 12.5 | 3.29 | 3.83 | 3.85 | 3.7 |
| PSX | 2013-02-06 | 9.8 | 16.4 | 2.32 | 2.39 | 2.31 | 2.15 |
| PSX | 2013-02-07 | 13.6 | 20.8 | 2.93 | 3.21 | 3.17 | 3.0 |
| PSX | 2013-02-08 | 16.7 | 23.7 | 2.73 | 2.91 | 2.85 | 2.68 |
| PSX | 2013-02-09 | 14.6 | 19.4 | 0.8 | 0.75 | 0.7 | 0.64 |
| PSX | 2013-02-10 | 15.3 | 21.7 | 2.22 | 2.26 | 2.16 | 2.01 |
| PSX | 2013-02-11 | 18.6 | 24.8 | 2.06 | 2.07 | 1.97 | 1.82 |
| PSX | 2013-02-12 | 12.1 | 21.0 | 4.53 | 5.71 | 5.87 | 5.72 |
| PSX | 2013-02-13 | 17.6 | 27.3 | 5.4 | 7.33 | 7.67 | 7.56 |
| PSX | 2013-02-14 | 14.4 | 23.7 | 5.05 | 6.64 | 6.9 | 6.76 |
| PSX | 2013-02-15 | 13.2 | 21.7 | 4.3 | 5.19 | 5.26 | 5.07 |
| PSX | 2013-02-16 | 7.9 | 16.5 | 4.42 | 5.37 | 5.45 | 5.25 |
| PSX | 2013-02-17 | 7.8 | 14.5 | 2.56 | 2.63 | 2.52 | 2.34 |
| PSX | 2013-02-18 | 7.3 | 14.5 | 3.11 | 3.31 | 3.22 | 3.02 |
| PSX | 2013-02-19 | 9.0 | 17.4 | 4.28 | 5.03 | 5.05 | 4.83 |
| PSX | 2013-02-20 | 7.2 | 14.8 | 3.55 | 3.89 | 3.82 | 3.59 |
| PSX | 2013-02-21 | 2.1 | 10.7 | 4.55 | 5.4 | 5.43 | 5.2 |
| PSX | 2013-02-22 | 3.4 | 11.0 | 3.6 | 3.93 | 3.85 | 3.62 |

… (21,862 more rows in the original file)
