# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-12\_Vega\_GN-40\_listing\_limits.eml

[Open the file](inputs/2026-01-12_Vega_GN-40_listing_limits.eml) · email, 1 KB

```
From: Linda Vega <lvega@redbedcontrols.com>
To: Jeffrey Pierce <jpierce@redbedcontrols.com>
Date: Mon, 12 Jan 2026 10:42:00 -0600
Subject: RE: Turkey Creek - what can we touch on a GN-40

Jeffrey,

Short version for the GN-40, report 40-LR-0917, Class II Div 1 Groups F
and G.

Fixed by the report (cannot change value, type, or leave off): F1, D2, D7,
C33, R11, R12, R31, R32, HTR1, TH1, housing, gasket, hubs.

C12 is on the alternates list. Any 220 uF aluminum electrolytic, 35 V or
higher, rated 105 C, in the same 10 mm can. RC-112 is already on there.
RC-085 stays listed too because of the Rev D build.

Anything off that list is a report revision. Last one took 24 weeks and
$18,500, and that was a simple one.

Component work happens at our shop in Enid and nowhere else. Customer can
open a node to land wires, set the address and move J3. If he solders on
it, the label comes off. Same for drilling a housing.

GN-40i is on the same report, suitable for the same locations, and goes on
the same conduit hubs.

BR-1 and PS-5 are ordinary location equipment. I get asked twice a year
about putting one inside somebody's dust-ignitionproof box. We have not
evaluated that and I won't sign for it.

Two conductors per J1 terminal is fine, up to 12 AWG each. The control
drawing already shows a doubled power pair.

Linda Vega
Product Compliance
```

## 2026-01-13\_White\_bench\_notes\_TCPC.eml

[Open the file](inputs/2026-01-13_White_bench_notes_TCPC.eml) · email, 1 KB

```
From: Yuki White <ywhite@redbedcontrols.com>
To: Jeffrey Pierce <jpierce@redbedcontrols.com>
Date: Tue, 13 Jan 2026 15:17:00 -0600
Subject: Turkey Creek returns - bench notes

Hi Jeffrey,

Repair history is in the folder. A few things that don't fit in the
columns:

- The code list is old. SURGE is whatever I use when D7 is bad. There is
  no code for a D7 by itself.

- When D7 goes it goes to a dead short, so the trunk is pulled to the
  housing and nobody on that trunk can talk. They find the bad box by
  unplugging one at a time.

- On a D7 repair we change D7 and nothing else. C12 only gets changed when
  it fails the ESR check. So most of those boxes went back out with the
  C12 they were built with. I kept the power-on hours at each pull so you
  can work it out.

- C12 changed before March 2025 got RC-085, same as it came with. After
  that RC-112. The new-build units shipped before March 2025 have RC-085
  too.

- I have never had a Rev C back for C12.

- The NFF ones run forever on my bench supply. I have cold soaked them,
  shaken them, left them over a weekend. Some serials I have seen three or
  four times.

- The five I scrapped were a different animal, burnt traces and parts
  missing.

Nothing from Turkey Creek is on the bench today.

Yuki
```

## FSR\_25-3382\_TurkeyCreek\_site\_survey.docx

[Open the file](inputs/FSR_25-3382_TurkeyCreek_site_survey.docx) · Word document, 38 KB

**Redbed Controls, Inc. Field Service Report**

FSR 25-3382 Customer: Turkey Creek Producers Cooperative, Enid Terminal On site: 12/04/2025 and 12/05/2025  
Tech: Otis Abernathy With: Tyler Tidwell (coop electrician) Contact: Martha Castillo

##### 1. What I was asked to do

Look over the HMU-24 trunks after the run of dead boxes this fall. Check supply volts at the far ends, check grounds between buildings, check shields and terminators. I also swapped the batteries in the three temperature loggers and pulled the 2025 data.

##### 2. Supply volts at the node terminals (J1)

Fluke 87V. Supplies in the HMU cabinet all read 24.0 to 24.1. Cold readings 12/04 between 6:20 and 7:30 AM, site station said -8 C. Warm readings 12/05 about 2 PM, 12 C.

| **Trunk** | **First node, cold (V)** | **Last node** | **Last node, cold (V)** | **Trunk amps, cold** | **Last node, warm (V)** | **Trunk amps, warm** |
|-----------|--------------------------|---------------|-------------------------|----------------------|-------------------------|----------------------|
| T1        | 23.1                     | T1-14         | 20.6                    | 4.2                  | 22.3                    | 2.0                  |
| T2        | 23.0                     | T2-12         | 21.4                    | 2.3                  | 22.2                    | 1.7                  |
| T3        | 20.0                     | T3-12         | 19.0                    | 3.6                  | 21.4                    | 1.8                  |
| T4        | 16.6                     | T4-07         | 15.7                    | 2.1                  | 19.3                    | 1.2                  |
| T5        | 17.3                     | T5-08         | 16.3                    | 2.3                  | 19.6                    | 1.3                  |
| T6        | 17.8                     | T6-11         | 15.4                    | 3.2                  | 19.0                    | 1.8                  |

T4-07 and T6-11 each restarted once while I was standing there with the cover off, T4-07 at 6:44 and T6-11 at 7:21. Both came back in about 15 seconds. Splices looked good, nothing warm, lugs tight.

##### 3. Ground bus to ground bus

Headhouse main ground bus to the ground bus in each area, 2 AWG test lead run through the tunnels. Tyler started the big motor in each area across the line like they always do.

| **Trunk** | **Area bus** | **Motor started** | **During start**       | **Running** | **How measured**                      |
|-----------|--------------|-------------------|------------------------|-------------|---------------------------------------|
| T1        | same bus     | M-101             | 0.2 V peak             | nil         | scope                                 |
| T2        | Workhouse    | M-201             | 1.3 V peak             | 0.2 V peak  | scope                                 |
| T3        | Annex A      | M-301             | 21.4 V peak, about 5 s | 1.9 V peak  | scope, 60 Hz sine                     |
| T4        | Annex B      | M-401             | 26.8 V peak, about 6 s | 2.6 V peak  | scope, 60 Hz sine                     |
| T5        | Loadout      | M-501             | 9.2 VAC, about 6 s     | 1.1 VAC     | Fluke 87V min/max, scope battery quit |
| T6        | Dryer        | M-601             | 1.5 V peak             | 0.3 V peak  | Fluke borrowed battery, scope         |

T2 and T6 areas are tied back to the headhouse bus with 4/0 in the duct bank. Annex A, Annex B and the loadout each have their own ground ring and only the conduit and the feeder ground back to the headhouse. Conduit coupling outside Annex B is rusted through and the bonding jumper around it is gone.

Tried a temporary jumper, 2/0 welding lead from the Annex A bus to the headhouse bus. Same motor start came down to 11.6 V peak on the scope. Took the lead back out when we were done. Tyler asked if we could just put in a permanent one.

##### 4. Shields, terminators, spares

- Shields: T3 and T4 are landed on the ground bus at the HMU and also tied to the building ground bus where they pass through the annex MCC rooms. T1, T2, T5, T6 land at the HMU only.

- Terminators: 120 ohm in the HMU on every trunk, J3 fitted on the last node of every trunk. No others found.

- Spare 14 AWG pair on T5 and T6 is continuous from the HMU cabinet to the last node, coiled up in every housing. Rang it out and meggered it, all good. Nothing landed on it. T1 to T4 have no spare.

- T3 and T4 trunk cables come up inside the annex MCC rooms in a pull box before they go out to the first node. Cable from that box to the first node is 35 ft at Annex A and 40 ft at Annex B.

##### 5. Temperature loggers

Three loggers inside node housings since 12/30/2024, probe in the air about an inch off C12: T4-05 (gallery position), T1-06 (interior), T2-03 (pit). Hourly. Data sent over with this report.

##### 6. Parts left

None. Four loaners on the coop shelf.

O. Abernathy 12/08/2025

## GN-40\_BOM\_RevC\_RevD.xlsx

[Open the file](inputs/GN-40_BOM_RevC_RevD.xlsx) · Excel workbook, 7 KB

**Sheet: BOM**

| GN-40 Field Node - Bill of material 40-1200 - Rev C and Rev D |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Ref des | Rev C description | Rev D description | Qty C | Qty D |
| 1 | C1 | 0.1 uF 50 V X7R 0603 | same | 1 | 1 |
| 2 | C2, C3 | 10 uF 50 V X7R 1210 | same | 2 | 2 |
| 3 | C12 | 220 uF 35 V 105 C 5000 h, 10x12.5 radial (RC-112) | 220 uF 35 V 85 C 2000 h, 10x12.5 radial (RC-085) | 1 | 1 |
| 4 | C13, C14 | 22 uF 10 V X5R 0805 | same | 2 | 2 |
| 5 | C15-C22 | 10 nF 50 V X7R 0603 | same | 8 | 8 |
| 6 | C33 | 4.7 nF 2 kV X7R 1812 | same | 1 | 1 |
| 7 | D1 | SS36 Schottky 60 V 3 A | same | 1 | 1 |
| 8 | D2 | SMBJ24A TVS 600 W | same | 1 | 1 |
| 9 | D3-D6 | BAT54S | same | 4 | 4 |
| 10 | D7 | SM712 TVS array SOT-23 | same | 1 | 1 |
| 11 | D8 | LED green 0805 | same | 1 | 1 |
| 12 | D9 | LED yellow 0805 | same | 1 | 1 |
| 13 | F1 | Fuse 2 A SMD fast | same | 1 | 1 |
| 14 | HTR1 | Heater 144 ohm, chassis mount 10 W | same | 1 | 1 |
| 15 | J1 | Terminal 2 pos 12 AWG dual entry | same | 1 | 1 |
| 16 | J2 | Terminal 3 pos | same | 1 | 1 |
| 17 | J3 | Jumper, 120 ohm term | same | 1 | 1 |
| 18 | J4 | Terminal block RTD 24 pos | same | 1 | 1 |
| 19 | J5 | Terminal block discrete 10 pos | same | 1 | 1 |
| 20 | L1 | 33 uH 2.1 A shielded | same | 1 | 1 |
| 21 | Q1-Q4 | 2N7002 | same | 4 | 4 |
| 22 | R11 | 130 k 1% 0603 | same | 1 | 1 |
| 23 | R12 | 10 k 1% 0603 | same | 1 | 1 |
| 24 | R13 | 16.2 k 1% 0603 | same | 1 | 1 |
| 25 | R14 | 3.09 k 1% 0603 | same | 1 | 1 |
| 26 | R15-R22 | 2.00 k 0.1% 0603 | same | 8 | 8 |
| 27 | R31, R32 | 10 ohm 1% 1206 pulse rated | same | 2 | 2 |
| 28 | R33 | 120 ohm 1% 1210 | same | 1 | 1 |
| 29 | R40-R47 | 10 k 5% 0603 | same | 8 | 8 |
| 30 | TH1 | Thermostat, close 4 C / open 10 C | same | 1 | 1 |
| 31 | U1 | MCU 32 bit LQFP48 | same | 1 | 1 |
| 32 | U2 | 24 bit ADC TSSOP20 | same | 1 | 1 |
| 33 | U3 | Buck regulator 5 V, 42 V max VIN, adj. EN | same | 1 | 1 |
| 34 | U4 | 3.3 V LDO | same | 1 | 1 |
| 35 | U5 | 16 ch analog mux | same | 1 | 1 |
| 36 | U6 | FRAM 64 kb | same | 1 | 1 |
| 37 | U7 | RS-485 transceiver 5 V half duplex SOIC8, 1/8 load | same | 1 | 1 |
| 38 | X1 | 8.000 MHz crystal | same | 1 | 1 |
| 39 | PCB | 40-1180-03, 4 layer | 40-1180-04, 4 layer | 1 | 1 |
| 40 | MECH1 | Housing, cast aluminum, dust-ignitionproof | same | 1 | 1 |
| 41 | MECH2 | Cover, bolted, 8 x 1/4-20 | same | 1 | 1 |
| 42 | MECH3 | Cover gasket silicone | same | 1 | 1 |
| 43 | MECH4 | Conduit hub 3/4 NPT | same | 2 | 2 |
| 44 | LBL1 | Listing label | same | 1 | 1 |
| Rev D released 01/2022 (ECN 21-118, cost reduction and PCB relay-out). |   |   |   |   |   |
| ECN 25-031, 03/2025: RC-112 is the service part for C12 on all revs. New builds from same date. |   |   |   |   |   |

## GN-40\_schematic\_40-1190\_sht1.pdf

[Open the file](inputs/GN-40_schematic_40-1190_sht1.pdf) · PDF, 36 KB

```
1
2
3
4
5
6
7
8
24 V INPUT AND 5 V SUPPLY
F1
2 A
V_IN
RTN
D2
SMBJ24A
TH1
close 4 C
open 10 C
HTR1
144 ohm
D1  SS36
VF 0.5 V
V_SW
+
C12
220 uF
35 V
R11
130 k
R12
10 k
L1 33 uH
+5 V
R13/R14 divider
C13, C14
2x 22 uF
RTN
RTN
C33
4.7 nF 2 kV
CHASSIS
RS-485 TRUNK PORT
n/c, loops
through only
D7
SM712
CHASSIS
R31
10 ohm
R32
10 ohm
R33
120 ohm
via J3 (TERM jumper)
UART_RX  U1
TX_EN    U1
UART_TX  U1
RTN
+5 V
NOTES
1. U3 EN rising 1.20 V typ (1.15 to 1.25).  EN falling 1.10 V typ (1.05 to 1.15).
2. J1 terminals take two conductors each. J1, J2 loop through to next node.
3. J3 fitted on last node of trunk only.
4. RTD, discrete and MCU circuits on sheets 2 to 4, all referenced to RTN.
REDBED CONTROLS, INC.   ENID, OK
GN-40 FIELD NODE, POWER AND TRUNK PORT
DWG 40-1190   SHT 1 OF 4
REV D   01/11/2022   SAME CIRCUIT AS REV C
U3 BUCK
U7 RS-485
J1
24+
24-
VIN
EN
SW
FB
GND
J2
A
B
SHLD
A
B
RO
DE/RE
DI
GND
```

## HMU-24\_engineering\_data\_sec7.pdf

[Open the file](inputs/HMU-24_engineering_data_sec7.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Redbed Controls, Inc.   Enid, Oklahoma   Engineering Data Book, Section 7, 10/2025
7-1
HMU-24 Hazard Monitoring System: engineering data
The HMU-24 polls up to 32 field nodes on each trunk and stops the associated leg or conveyor on a hot bearing, belt
rub, belt misalignment, low speed, or loss of communication. Each trunk carries one RS-485 pair and one 24 VDC
pair.
7.1 HMU-24 head unit
Trunk cards
8 max. One RS-485 port each, half duplex, 19.2 kb/s. Port is referenced to the 24 V
negative of the same trunk.
Trunk supplies
One PS-5 per trunk, mounted in the HMU cabinet. 24 V negative of every trunk
supply is bonded to the HMU ground bar.
Termination
120 ohm and fail-safe bias on the trunk card.
Comm-loss timer
5 to 300 s, per trunk, menu 6.3. Factory setting 30 s. Trips the associated
equipment.
Location
Ordinary (unclassified) locations.
7.2 PS-5 supply
Input
100 to 240 VAC, 1.6 A
Output
24.0 V, 5 A continuous to 50 C. Front panel adjust 24.0 to 28.0 V. Output floating,
bond at installation.
Overload
Hiccup above 5.5 A
Location
Ordinary (unclassified) locations.
7.3 GN-40 field node (Rev C, Rev D)
Supply
24 VDC nominal at J1. Undervoltage lockout per drawing 40-1190.
Electronics load
3.2 W, all channels active. Switching regulator input.
Heater
144 ohm across the 24 V input, thermostat closes at 4 C, opens at 10 C, housing
air.
Trunk port
RS-485, 1/8 unit load, not isolated. Surge clamp per drawing 40-1190.
Restart time
8 to 24 s from power-up to first good poll
Inputs
8 RTD (element insulated from sheath), 5 discrete, 1 speed. No input is grounded at
the machine.
Housing air temperature
-40 to +80 C
Location
Class II, Division 1, Groups F and G. Also Division 2.
Grounding
Housing bonded to local building ground through the conduit and the internal ground
screw.

--- page 2 of 2 ---
Redbed Controls, Inc.   Enid, Oklahoma   Engineering Data Book, Section 7, 10/2025
7-2
7.4 GN-40i field node, isolated
Same housing, footprint, terminals, inputs and register map as the GN-40. Trunk port and 24 V input are both isolated
from the electronics and the housing.
Supply
18 to 36 VDC at J1, isolated converter. Shuts off below 18 V.
Electronics load
4.6 W, all channels active. Switching converter input.
Heater
Same as GN-40
Isolation
1500 VAC, trunk port and supply input to housing. Trunk port is referenced to the 24
V negative on J1.
Surge
Gas tube, 90 V, trunk port and supply to housing
Restart time
8 to 24 s
Location
Class II, Division 1, Groups F and G. Also Division 2.
Mixing
GN-40 and GN-40i may share a trunk. Address and termination settings are
identical.
7.5 BR-1 boundary repeater
Two-port RS-485 repeater in a NEMA 1 wall box, with a small supply for downstream nodes. Transparent to the
HMU, no address.
Isolation
2500 VAC between port 1 and port 2. Port 1 clamps to the ground stud at 90 V (gas
tube). Port 2 clamps to the ground stud with the same part used in the GN-40.
Power, option A
120 VAC in. Internal supply gives 24 VDC at TB3, 2.5 A continuous, for nodes on
port 2.
Power, option B
24 VDC in at TB4, from a PS-5 or from the trunk. Passes through to TB3, 5 A max.
BR-1 itself draws 3 W.
Port references
Port 1 to TB1-COM (24 V negative of the incoming trunk). Port 2 to TB3 negative.
Link LK1
Bonds TB3 negative to the ground stud. Shipped fitted.
Ground stud
Land on the ground bus that serves the nodes on port 2, 6 AWG, 10 ft or less.
Switches
SW1 and SW2: 120 ohm on port 1 and port 2. Shipped OFF. SW3: bias on port 2.
Shipped ON.
Delay
1 character. Up to three in series at 19.2 kb/s.
Ambient
-20 to +60 C
Location
Ordinary (unclassified) locations only.
7.6 SP-2 surge protector
Use
RS-485 trunk pair at a node, potted, conduit hub mount, Class II Division 1
Stages
Gas tube 10 kA (8/20 us), 4.7 ohm series, silicon clamp to housing
Working voltage, line to housing
-7 to +12 V
Capacitance
750 pF per line
7.7 C12 service data (GN-40, all revisions)
Function
Input bulk capacitor for U3
Case temperature
8 C above housing air, measured, U3 fully loaded
Ripple current
Under 35% of part rating in either revision
End of life
ESR over 2 ohm or capacitance under 60% of nominal. U3 output dips during
transmit and the node restarts.
```

## HMU24\_event\_log\_2025.csv

[Open the file](inputs/HMU24_event_log_2025.csv) · CSV table, 254 KB

| timestamp | trunk | source | event | detail |
|---|---|---|---|---|
| 2025-01-01 02:58:11 | T3 | M-304 | MOTOR\_START | Gallery belt A-1 60HP |
| 2025-01-01 03:33:00 | T5 | T5-06 | NODE\_RESET | POR |
| 2025-01-01 03:33:31 | T5 | LOADOUT | TRIP | comm loss &gt; 30 s |
| 2025-01-01 03:33:53 | T5 | T5-06 | COMM\_RESTORE | 53 s |
| 2025-01-01 04:57:00 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-01 04:57:12 | T4 | T4-07 | COMM\_RESTORE | 12 s |
| 2025-01-01 05:05:49 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-01 05:06:10 | T4 | T4-07 | COMM\_RESTORE | 21 s |
| 2025-01-01 06:16:00 | T5 | T5-08 | NODE\_RESET | POR |
| 2025-01-01 06:16:15 | T5 | T5-08 | COMM\_RESTORE | 15 s |
| 2025-01-01 06:17:25 | T5 | T5-08 | NODE\_RESET | POR |
| 2025-01-01 06:17:38 | T5 | T5-08 | COMM\_RESTORE | 13 s |
| 2025-01-01 10:42:02 | T1 | M-101 | MOTOR\_START | Leg 1 125HP |
| 2025-01-01 14:20:55 | T2 | M-201 | MOTOR\_START | Workhouse leg 75HP |
| 2025-01-01 15:40:28 | T1 | M-102 | MOTOR\_START | Leg 2 125HP |
| 2025-01-02 06:12:00 | T4 | T4-06 | NODE\_RESET | POR |
| 2025-01-02 06:12:16 | T4 | T4-06 | COMM\_RESTORE | 16 s |
| 2025-01-02 06:44:00 | T5 | T5-08 | NODE\_RESET | POR |
| 2025-01-02 06:44:19 | T5 | T5-08 | COMM\_RESTORE | 19 s |
| 2025-01-02 06:51:03 | T5 | T5-08 | NODE\_RESET | POR |
| 2025-01-02 06:51:26 | T5 | T5-08 | COMM\_RESTORE | 23 s |
| 2025-01-02 09:00:00 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:00:00 | T6 | T6-11 | NODE\_RESET | POR |
| 2025-01-02 09:00:16 | T4 | T4-07 | COMM\_RESTORE | 16 s |
| 2025-01-02 09:00:19 | T6 | T6-11 | COMM\_RESTORE | 19 s |
| 2025-01-02 09:12:10 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:12:20 | T4 | T4-07 | COMM\_RESTORE | 10 s |
| 2025-01-02 09:15:24 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:15:43 | T4 | T4-07 | COMM\_RESTORE | 19 s |
| 2025-01-02 09:18:38 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:18:56 | T4 | T4-07 | COMM\_RESTORE | 18 s |
| 2025-01-02 09:26:27 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:26:46 | T4 | T4-07 | COMM\_RESTORE | 19 s |
| 2025-01-02 09:37:31 | T4 | T4-07 | NODE\_RESET | POR |
| 2025-01-02 09:37:41 | T4 | T4-07 | COMM\_RESTORE | 10 s |
| 2025-01-02 12:00:10 | T3 | M-301 | MOTOR\_START | Leg A 150HP |
| 2025-01-02 12:00:13 | T3 | T3-01 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:13 | T3 | T3-02 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:13 | T3 | T3-03 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:13 | T3 | T3-04 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:13 | T3 | T3-05 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:13 | T3 | T3-06 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-07 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-08 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-09 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-10 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-11 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:14 | T3 | T3-12 | COMM\_LOSS | no reply |
| 2025-01-02 12:00:43 | T3 | LEG A | TRIP | comm loss &gt; 30 s |
| 2025-01-02 13:08:13 | T3 | T3-01 | COMM\_RESTORE |   |
| 2025-01-02 13:08:13 | T3 | T3-02 | COMM\_RESTORE |   |
| 2025-01-02 13:08:13 | T3 | T3-03 | COMM\_RESTORE |   |
| 2025-01-02 13:08:13 | T3 | T3-04 | COMM\_RESTORE |   |
| 2025-01-02 13:08:13 | T3 | T3-05 | COMM\_RESTORE |   |
| 2025-01-02 13:08:13 | T3 | T3-06 | COMM\_RESTORE |   |
| 2025-01-02 13:08:14 | T3 | T3-08 | COMM\_RESTORE |   |
| 2025-01-02 13:08:14 | T3 | T3-09 | COMM\_RESTORE |   |
| 2025-01-02 13:08:14 | T3 | T3-10 | COMM\_RESTORE |   |
| 2025-01-02 13:08:14 | T3 | T3-11 | COMM\_RESTORE |   |

… (4,692 more rows in the original file)

## TCPC\_node\_register\_and\_trunks.xlsx

[Open the file](inputs/TCPC_node_register_and_trunks.xlsx) · Excel workbook, 12 KB

**Sheet: Nodes**

| Turkey Creek Producers Cooperative - Enid Terminal - GN-40 node register |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tag | Device / equipment | Position | Run from previous device (ft) | Serial | Rev | Unit first energized | Power-on hours |
| T1-01 | Leg 1 boot hazard | INT | 45 | 40C-18-0314 | C | 2018-05-23 | 66229 |
| T1-02 | Leg 1 knee | INT | 22 | 40C-18-0316 | C | 2018-05-23 | 65551 |
| T1-03 | Leg 1 mid casing | INT | 20 | 40C-18-0319 | C | 2018-05-24 | 66205 |
| T1-04 | Leg 1 head bearing lower | INT | 22 | 40C-18-0321 | C | 2018-05-20 | 66301 |
| T1-05 | Leg 2 boot | INT | 18 | 40C-18-0323 | C | 2018-05-20 | 66301 |
| T1-06 | Leg 2 knee | INT | 18 | 40C-18-0325 | C | 2018-05-15 | 66420 |
| T1-07 | Leg 2 mid casing | INT | 14 | 40C-18-0327 | C | 2018-05-21 | 66277 |
| T1-08 | Leg 2 head drive | INT | 14 | 40C-18-0329 | C | 2018-05-17 | 66372 |
| T1-09 | Distributor floor N | GAL | 20 | 40C-18-0331 | C | 2018-05-21 | 65767 |
| T1-10 | Distributor floor S | INT | 14 | 40C-18-0332 | C | 2018-05-19 | 66324 |
| T1-11 | Scale floor | INT | 20 | 40C-18-0334 | C | 2018-05-24 | 66205 |
| T1-12 | Gallery transfer HG-1 | GAL | 20 | 40D-24-1210 | D | 2024-03-18 | 15562 |
| T1-13 | Gallery transfer HG-2 | GAL | 22 | 40D-24-1211 | D | 2024-03-19 | 15538 |
| T1-14 | Gallery tail HG-2 | GAL | 10 | 40D-24-1212 | D | 2024-03-19 | 15538 |
| T2-01 | Pit 1 drag tail | PIT | 90 | 40C-18-0337 | C | 2018-07-23 | 64775 |
| T2-02 | Pit 1 drag head | PIT | 20 | 40C-18-0338 | C | 2018-08-02 | 64537 |
| T2-03 | Pit 2 drag tail | PIT | 28 | 40C-18-0339 | C | 2018-07-28 | 64656 |
| T2-04 | Pit 2 drag head | PIT | 26 | 40C-18-0341 | C | 2018-07-29 | 64632 |
| T2-05 | Tunnel belt R-1 tail | PIT | 16 | 40C-18-0343 | C | 2018-08-03 | 63808 |
| T2-06 | Tunnel belt R-1 takeup | PIT | 22 | 40C-18-0346 | C | 2018-07-23 | 64775 |
| T2-07 | Workhouse leg 3 boot | INT | 18 | 40C-18-0349 | C | 2018-07-24 | 64752 |
| T2-08 | Workhouse leg 3 mid | INT | 24 | 40C-18-0351 | C | 2018-07-23 | 64360 |
| T2-09 | Workhouse leg 3 head | INT | 18 | 40D-25-1450 | D | 2025-10-12 | 1907 |
| T2-10 | Tunnel belt R-2 tail | PIT | 14 | 40C-18-0355 | C | 2018-07-27 | 64680 |
| T2-11 | Tunnel belt R-2 takeup | PIT | 14 | 40C-18-0356 | C | 2018-08-02 | 63929 |
| T2-12 | Dust house fan | INT | 20 | 40C-18-0357 | C | 2018-07-24 | 64752 |
| T3-01 | Annex A tunnel head | INT | 360 | 40C-22-0358 | C | 2022-03-16 | 33031 |
| T3-02 | Gallery belt A-1 tail | GAL | 20 | 40D-22-1215 | D | 2022-03-16 | 32275 |
| T3-03 | Gallery belt A-1 brg 2 | GAL | 22 | 40D-22-1218 | D | 2022-03-08 | 31250 |
| T3-04 | Gallery belt A-1 brg 3 | GAL | 10 | 40D-22-1219 | D | 2022-03-17 | 31325 |
| T3-05 | Gallery belt A-1 tripper | GAL | 16 | 40D-24-1394 | D | 2024-04-03 | 14109 |
| T3-06 | Gallery belt A-1 head | GAL | 12 | 40D-22-1221 | D | 2022-03-11 | 32393 |
| T3-07 | Gallery belt A-2 tail | GAL | 16 | 40D-22-1223 | D | 2022-03-13 | 32099 |
| T3-08 | Gallery belt A-2 brg 2 | GAL | 16 | 40D-22-1226 | D | 2022-03-13 | 31835 |
| T3-09 | Gallery belt A-2 tripper | GAL | 14 | 40D-22-1229 | D | 2022-03-14 | 32615 |
| T3-10 | Leg A boot | INT | 22 | 40C-22-0361 | C | 2022-03-17 | 31048 |
| T3-11 | Gallery belt A-2 head | GAL | 24 | 40D-22-1230 | D | 2022-03-09 | 32656 |
| T3-12 | Leg A mid casing | INT | 26 | 40D-22-1233 | D | 2022-03-12 | 31911 |
| T4-01 | Annex B tunnel belt tail | PIT | 730 | 40C-22-0363 | C | 2022-06-24 | 29556 |
| T4-02 | Catwalk drag B-1 tail | GAL | 16 | 40D-22-1236 | D | 2022-06-14 | 29798 |
| T4-03 | Leg B mid casing | INT | 24 | 40D-22-1237 | D | 2022-06-14 | 29906 |
| T4-04 | Catwalk drag B-1 head | GAL | 38 | 40D-23-1306 | D | 2023-06-29 | 21830 |
| T4-05 | Catwalk drag B-2 tail | GAL | 36 | 40D-22-1240 | D | 2022-06-18 | 28980 |
| T4-06 | Catwalk drag B-2 head | GAL | 36 | 40D-22-1242 | D | 2022-06-23 | 28175 |
| T4-07 | Leg B head enclosure | INT | 30 | 40D-22-1245 | D | 2022-06-22 | 25647 |
| T5-01 | Loadout pit drag | PIT | 580 | 40D-22-1246 | D | 2022-10-26 | 26239 |
| T5-02 | Loadout leg knee | INT | 24 | 40C-22-0365 | C | 2022-10-18 | 27883 |
| T5-03 | Loadout leg head | GAL | 28 | 40D-22-1248 | D | 2022-10-23 | 26623 |
| T5-04 | Surge bin gate deck | GAL | 20 | 40D-24-1416 | D | 2024-10-13 | 9834 |
| T5-05 | Catwalk drag L-1 tail | GAL | 22 | 40D-22-1252 | D | 2022-10-17 | 27490 |
| T5-06 | Bulk weigher | INT | 31 | 40D-22-1254 | D | 2022-10-23 | 27080 |
| T5-07 | Catwalk drag L-1 head | GAL | 32 | 40D-22-1256 | D | 2022-10-25 | 26219 |
| T5-08 | Spout tower | INT | 18 | 40D-22-1257 | D | 2022-10-27 | 25380 |
| T6-01 | Dryer pit drag tail | PIT | 400 | 40D-22-1259 | D | 2022-08-26 | 29147 |
| T6-02 | Dryer pit drag head | PIT | 22 | 40D-22-1262 | D | 2022-08-23 | 29218 |
| T6-03 | Wet leg boot | INT | 26 | 40C-22-0366 | C | 2022-08-26 | 29147 |
| T6-04 | Dry leg boot | INT | 38 | 40C-22-0369 | C | 2022-08-19 | 29313 |
| T6-05 | Wet leg head | GAL | 38 | 40D-22-1263 | D | 2022-08-19 | 29313 |

… (10 more rows in the original file)

**Sheet: Trunks**

| HMU-24 trunks as built |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trunk | Area | Fed from | Nodes | HMU to first node (ft) | First to last node (ft) | Power AWG | Cable | Spare pair | Installed |
| T1 | Headhouse | Headhouse MCC | 14 | 45 | 234 | 14 | 1 pr 14 AWG power + 1 pr 24 AWG shielded data | None | 2018 |
| T2 | Pits 1-2, tunnel, workhouse | Headhouse MCC | 12 | 90 | 220 | 14 | 1 pr 14 AWG power + 1 pr 24 AWG shielded data | None | 2018 |
| T3 | Annex A (concrete, north) | Headhouse MCC | 12 | 360 | 198 | 12 | 1 pr 12 AWG power + 1 pr 24 AWG shielded data | None | 2022 |
| T4 | Annex B (steel bins, east) | Headhouse MCC | 7 | 730 | 180 | 14 | 1 pr 14 AWG power + 1 pr 24 AWG shielded data | None | 2022 |
| T5 | Shuttle loadout | Headhouse MCC | 8 | 580 | 175 | 14 | 2 pr 14 AWG + 1 pr 24 AWG shielded data | 1 pr 14 AWG | 2022 |
| T6 | Dryer and wet leg | Headhouse MCC | 11 | 400 | 280 | 14 | 2 pr 14 AWG + 1 pr 24 AWG shielded data | 1 pr 14 AWG | 2022 |
| Each trunk has its own PS-5 (24.0 V) in the HMU-24 cabinet. Daisy chain, one data pair per trunk, 19.2 kb/s. |   |   |   |   |   |   |   |   |   |
| Copper, stranded, in rigid conduit between buildings. |   |   |   |   |   |   |   |   |   |

**Sheet: Locations**

| Area classification and power by location (from insurance drawing TC-E-011, rev 4) |   |   |   |   |   |
|---|---|---|---|---|---|
| Location | Trunk | Classification | 120 VAC available | Ground bus | Remarks |
| Headhouse MCC | T1, T2, HMU-24 | Unclassified | Yes, HMU on UPS | Headhouse main ground bus | Pressurized, heated |
| Headhouse interior, distributor floor, gallery | T1 | Class II Div 1 Group G |   | Headhouse main ground bus |   |
| Pits, tunnel, workhouse | T2 | Class II Div 1 Group G |   | Tied to headhouse bus, 4/0 in duct bank |   |
| Annex A MCC room | none (T3 cable passes through) | Unclassified | Yes, LP-3, 4 open spaces | Annex A ground bus | Block room, gasketed door to outside only. Heated to 40 F |
| Annex A tunnel and gallery | T3 | Class II Div 1 Group G |   | Annex A ground bus |   |
| Annex B MCC building | none (T4 cable passes through) | Unclassified | Yes, LP-4, 2 open spaces | Annex B ground bus | Prefab, 15 ft off the bins. Window AC, small heater |
| Annex B tunnel, leg and catwalks | T4 | Class II Div 1 Group G |   | Annex B ground bus |   |
| Loadout tower, all levels | T5 | Class II Div 1 Group G | LP-5 is a dust-ignitionproof panel | Loadout ground bus |   |
| Loadout lean-to and under deck | none (T5 cable passes through) | Class II Div 2 Group G |   | Loadout ground bus | No enclosed room on this side |
| Rail office | none | Unclassified | Yes | Own utility service, own ground rod | 310 ft from tower |
| Dryer control room | none (T6 cable passes through) | Unclassified | Yes | Tied to headhouse bus, 4/0 in duct bank |   |
| Dryer pits, wet and dry legs, catwalks | T6 | Class II Div 1 Group G |   | Tied to headhouse bus, 4/0 in duct bank |   |

## enclosure\_temps\_2025\_hourly.csv

[Open the file](inputs/enclosure_temps_2025_hourly.csv) · CSV table, 271 KB

| timestamp | GAL\_T4-05\_C | INT\_T1-06\_C | PIT\_T2-03\_C |
|---|---|---|---|
| 2025-01-01 00:00 | 5.1 | 8.9 | 18.0 |
| 2025-01-01 01:00 | 5.3 | 6.6 | 18.2 |
| 2025-01-01 02:00 | 5.1 | 7.1 | 17.7 |
| 2025-01-01 03:00 | 5.0 | 6.8 | 18.1 |
| 2025-01-01 04:00 | 6.4 | 8.5 | 18.3 |
| 2025-01-01 05:00 | 5.3 | 7.3 | 17.3 |
| 2025-01-01 06:00 | 6.6 | 5.9 | 17.7 |
| 2025-01-01 07:00 | 7.0 | 5.1 | 18.0 |
| 2025-01-01 08:00 | 7.8 | 7.9 | 18.1 |
| 2025-01-01 09:00 | 4.5 | 7.0 | 17.6 |
| 2025-01-01 10:00 | 9.1 | 8.8 | 17.9 |
| 2025-01-01 11:00 | 9.6 | 5.3 | 18.1 |
| 2025-01-01 12:00 | 14.4 | 5.6 | 17.7 |
| 2025-01-01 13:00 | 17.3 | 6.2 | 17.8 |
| 2025-01-01 14:00 | 19.4 | 8.3 | 17.6 |
| 2025-01-01 15:00 | 18.5 | 7.6 | 18.0 |
| 2025-01-01 16:00 | 16.1 | 8.5 | 18.2 |
| 2025-01-01 17:00 | 12.0 | 8.3 | 17.8 |
| 2025-01-01 18:00 | 6.6 | 8.6 | 17.8 |
| 2025-01-01 19:00 | 9.0 | 8.7 | 17.8 |
| 2025-01-01 20:00 | 5.7 | 8.4 | 18.3 |
| 2025-01-01 21:00 | 7.3 | 7.4 | 17.9 |
| 2025-01-01 22:00 | 8.4 | 8.1 | 17.8 |
| 2025-01-01 23:00 | 7.8 | 8.1 | 17.8 |
| 2025-01-02 00:00 | 8.9 | 4.6 | 17.6 |
| 2025-01-02 01:00 | 7.2 | 5.5 | 17.9 |
| 2025-01-02 02:00 | 4.5 | 6.2 | 18.1 |
| 2025-01-02 03:00 | 8.2 | 4.9 | 18.0 |
| 2025-01-02 04:00 | 4.6 | 7.6 | 17.8 |
| 2025-01-02 05:00 | 8.2 | 5.1 | 17.9 |
| 2025-01-02 06:00 | 8.2 | 7.5 | 17.5 |
| 2025-01-02 07:00 | 5.8 | 4.2 | 18.0 |
| 2025-01-02 08:00 | 6.1 | 7.1 | 17.7 |
| 2025-01-02 09:00 | 6.9 | 6.5 | 17.8 |
| 2025-01-02 10:00 | 9.2 | 8.8 | 17.8 |
| 2025-01-02 11:00 | 8.3 | 6.3 | 17.6 |
| 2025-01-02 12:00 | 13.0 | 4.1 | 17.6 |
| 2025-01-02 13:00 | 16.4 | 5.6 | 17.7 |
| 2025-01-02 14:00 | 18.4 | 6.4 | 17.6 |
| 2025-01-02 15:00 | 17.1 | 7.5 | 17.6 |
| 2025-01-02 16:00 | 15.3 | 8.0 | 17.9 |
| 2025-01-02 17:00 | 10.9 | 8.1 | 17.8 |
| 2025-01-02 18:00 | 5.4 | 8.5 | 17.8 |
| 2025-01-02 19:00 | 8.7 | 9.0 | 17.8 |
| 2025-01-02 20:00 | 7.7 | 8.1 | 17.5 |
| 2025-01-02 21:00 | 8.8 | 8.9 | 17.8 |
| 2025-01-02 22:00 | 4.0 | 6.4 | 18.0 |
| 2025-01-02 23:00 | 8.0 | 7.0 | 17.9 |
| 2025-01-03 00:00 | 5.9 | 8.2 | 17.8 |
| 2025-01-03 01:00 | 5.9 | 6.6 | 17.7 |
| 2025-01-03 02:00 | 5.8 | 6.4 | 17.6 |
| 2025-01-03 03:00 | 6.9 | 6.8 | 17.7 |
| 2025-01-03 04:00 | 5.1 | 4.5 | 17.5 |
| 2025-01-03 05:00 | 5.3 | 7.5 | 17.9 |
| 2025-01-03 06:00 | 4.0 | 6.1 | 17.4 |
| 2025-01-03 07:00 | 6.5 | 8.3 | 18.0 |
| 2025-01-03 08:00 | 4.5 | 7.7 | 18.0 |
| 2025-01-03 09:00 | 6.9 | 8.0 | 17.9 |
| 2025-01-03 10:00 | 7.1 | 5.7 | 18.1 |

… (8,701 more rows in the original file)

## price\_and\_lead\_TurkeyCreek\_2026-01.xlsx

[Open the file](inputs/price_and_lead_TurkeyCreek_2026-01.xlsx) · Excel workbook, 7 KB

**Sheet: Prices**

| Turkey Creek - budget prices, good through 03/31/2026 |   |   |   |   |
|---|---|---|---|---|
| Part | Description | Each \$ | Availability | Remarks |
| GN-40 | Field node, standard (Rev D, current build) | 1120 | Stock, 6 on hand |   |
| GN-40i | Field node, isolated power and comms | 1980 | 15 weeks ARO | Min build 8. Nothing on the shelf, next slot opens when the PO lands |
| BR-1 | Boundary repeater, isolated | 1420 | Stock, 2 weeks | 3 on hand |
| PS-5 | 24 VDC 5 A supply, DIN rail, with 12x12 NEMA 1 box | 385 | Stock, 2 weeks |   |
| SP-2 | RS-485 surge protector, 3-stage, hub mount | 148 | Stock, 2 weeks | Quote Q-26-0107 to T. Creek: 64 pcs |
| RX-C12 | Depot exchange of C12, per node, in shop at Enid | 165 | 10 business days | Up to 6 nodes per batch. Pickup and drop included |
| SVC-DAY | Field service, one tech, per day, Garfield County | 1480 | 2 weeks notice | No mileage inside county |
| Prepared by Olivia Vargas, inside sales, 01/13/2026. No tax (coop exemption on file). |   |   |   |   |

**Sheet: Field days**

| Service day allowances for budgeting |   |
|---|---|
| Work | Days |
| BR-1 cutover at a building (set box, land trunk, commission, check all nodes), with or without a PS-5 | 1 |
| GN-40 to GN-40i swap, per 8 nodes | 1 |
| Land a spare pair in parallel, per trunk, all nodes | 0.5 |
| SP-2 install, per 10 nodes | 1 |
| 120 VAC circuit, conduit and mounting by customer electrician, not in these numbers. |   |
| Nodes going to the depot are pulled and reset by the customer with loaners. |   |

## repair\_history\_acct20418.xlsx

[Open the file](inputs/repair_history_acct20418.xlsx) · Excel workbook, 13 KB

**Sheet: Repairs**

| Redbed Controls - Repair Bench - customer history: TURKEY CREEK (acct 20418) - 01/2023 to 12/2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RMA | Date pulled | Tag | Serial | Rev | POH at pull | Customer complaint | Bench finding | Code | Disposition | Back in service | Billed \$ | Notes |
| R23-23022 | 2023-01-25 | T5-08 | 40D-22-1257 | D | 2151 | offline at 6 am, back by itself | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.30, D7 OK. | NFF | RETURNED | 2023-02-24 | 95 |   |
| R23-23027 | 2023-02-03 | T5-07 | 40D-22-1256 | D | 2413 | intermittent, tripped leg at start of shift | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.31, D7 OK. | NFF | RETURNED | 2023-02-28 | 95 |   |
| R23-23037 | 2023-02-04 | T4-07 | 40D-22-1245 | D | 5416 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.33, D7 OK. | NFF | RETURNED | 2023-02-26 | 95 |   |
| R23-23044 | 2023-02-10 | T6-11 | 40D-22-1272 | D | 4222 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.38. Returned as is. | NFF | RETURNED | 2023-03-02 | 95 |   |
| R23-23051 | 2023-02-11 | T4-06 | 40D-22-1242 | D | 5559 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.38. Returned as is. | NFF | RETURNED | 2023-03-14 | 95 |   |
| R23-23056 | 2023-04-01 | T4-03 | 40D-22-1237 | D | 6946 | comms down, trip | D7 short A to chassis 0.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2023-04-25 | 185 |   |
| R23-23060 | 2023-04-09 | T5-01 | 40D-22-1246 | D | 3945 | lost comms on every box on the trunk | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 2023-05-11 | 185 |   |
| R23-23070 | 2023-05-18 | T2-05 | 40C-18-0343 | C | 41692 | water in box | Water in housing thru conduit hub, corrosion at J1. Cleaned, new gasket. | MECH | REPAIRED | 2023-06-17 | 210 |   |
| R23-23078 | 2023-06-07 | T5-01 | 40D-22-1246 | D | 4600 | lost comms on every box on the trunk | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2023-07-07 | 185 |   |
| R23-23082 | 2023-06-27 | T4-04 | 40D-22-1239 | D | 8840 | storm last night, box dead | U7 and micro dead, D7 fragmented, R31 open, carbon on cover. Scrapped. | SURGE | SCRAP - NEW UNIT | 2023-06-29 | 1120 | Repl s/n 40D-23-1306 |
| R23-23088 | 2023-07-14 | T4-07 | 40D-22-1245 | D | 8718 | HMU shows all nodes offline | D7 shorted both legs to chassis (0.4 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 2023-08-14 | 185 |   |
| R23-23097 | 2023-08-04 | T4-06 | 40D-22-1242 | D | 8977 | comms down, trip | D7 short A to chassis 0.6 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2023-08-25 | 185 |   |
| R23-23107 | 2023-08-22 | T3-07 | 40D-22-1223 | D | 12569 | whole trunk down, pulled this one and it came back | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2023-09-09 | 185 |   |
| R23-23116 | 2023-09-05 | T4-01 | 40C-22-0363 | C | 10452 | HMU shows all nodes offline | A-chassis 1.0 ohm, D7. U7, U3 OK. No tracking or pitting anywhere. | SURGE | REPAIRED - D7 | 2023-09-26 | 185 |   |
| R23-23124 | 2023-09-13 | T3-10 | 40C-22-0361 | C | 13000 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2023-10-10 | 185 |   |
| R23-23127 | 2023-09-26 | T1-09 | 40C-18-0331 | C | 46583 | RTD ch 3 reads -200 | Ch 3 input open, RTD terminal block cracked. Replaced TB. | SENSOR | REPAIRED | 2023-10-18 | 210 |   |
| R23-23137 | 2023-10-08 | T6-10 | 40D-22-1271 | D | 10004 | storm, box dead, smells burnt | D7 blown open (half the pkg missing), U7 dead all pins, trace to J2-A vaporized. F1 open, D2 short. Scrap. | SURGE | SCRAP - NEW UNIT | 2023-10-10 | 1120 | Repl s/n 40D-23-1359 |
| R23-23145 | 2023-10-11 | T4-07 | 40D-22-1245 | D | 10113 | comm fail, trunk dead | D7 short A to chassis 0.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2023-11-09 | 185 |   |
| R23-23149 | 2023-11-13 | T4-02 | 40D-22-1236 | D | 12323 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2023-12-11 | 185 |   |
| R23-23155 | 2023-11-22 | T5-03 | 40D-22-1248 | D | 9428 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2023-12-23 | 185 |   |
| R23-23163 | 2023-12-12 | T6-11 | 40D-22-1272 | D | 11020 | intermittent, tripped leg at start of shift | NFF, all tests pass. C12 0.30 ohm. | NFF | RETURNED | 2024-01-06 | 95 |   |
| R23-23173 | 2023-12-15 | T4-07 | 40D-22-1245 | D | 10978 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.38. Returned. | NFF | RETURNED | 2024-01-06 | 95 |   |
| R23-23182 | 2023-12-30 | T3-04 | 40D-22-1219 | D | 15570 | comms down, trip | A-chassis 1.2 ohm, D7. U7, U3 OK. No tracking or pitting anywhere. | SURGE | REPAIRED - D7 | 2024-01-20 | 185 |   |
| R24-23192 | 2024-01-02 | T5-08 | 40D-22-1257 | D | 9591 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.29, D7 OK. | NFF | RETURNED | 2024-01-21 | 95 |   |
| R24-23201 | 2024-01-21 | T6-10 | 40D-23-1359 | D | 2460 | intermittent, tripped leg at start of shift | NFF, all tests pass. C12 0.36 ohm. | NFF | RETURNED | 2024-02-15 | 95 |   |
| R24-23205 | 2024-01-22 | T5-06 | 40D-22-1254 | D | 10875 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.33. Returned. | NFF | RETURNED | 2024-02-20 | 95 |   |
| R24-23210 | 2024-01-22 | T5-03 | 40D-22-1248 | D | 10155 | comm fail, trunk dead | D7 shorted both legs to chassis (1.2 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 2024-02-09 | 185 |   |
| R24-23218 | 2024-02-07 | T2-08 | 40C-18-0351 | C | 48273 | hit by skid steer | Housing cracked at hub. New housing. | MECH | REPAIRED | 2024-02-25 | 210 |   |
| R24-23227 | 2024-02-09 | T4-07 | 40D-22-1245 | D | 11798 | HMU shows all nodes offline | D7 short A to chassis 0.4 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2024-02-28 | 185 |   |
| R24-23235 | 2024-02-10 | T6-08 | 40D-22-1267 | D | 12827 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.33, D7 OK. | NFF | RETURNED | 2024-03-12 | 95 |   |
| R24-23245 | 2024-02-13 | T6-09 | 40D-22-1268 | D | 13042 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.33. Returned as is. | NFF | RETURNED | 2024-03-10 | 95 |   |
| R24-23251 | 2024-03-02 | T6-11 | 40D-22-1272 | D | 12359 | offline at 6 am, back by itself | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.35, D7 OK. | NFF | RETURNED | 2024-03-31 | 95 |   |
| R24-23259 | 2024-03-23 | T3-03 | 40D-22-1218 | D | 17795 | lost comms on every box on the trunk | D7 short A to chassis 1.2 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2024-04-13 | 185 |   |
| R24-23264 | 2024-04-01 | T3-05 | 40D-22-1220 | D | 18031 | dead after lightning, no LEDs | D7 blown open (half the pkg missing), U7 dead all pins, trace to J2-A vaporized. F1 open, D2 short. Scrap. | SURGE | SCRAP - NEW UNIT | 2024-04-03 | 1120 | Repl s/n 40D-24-1394 |
| R24-23268 | 2024-06-05 | T5-07 | 40D-22-1256 | D | 13458 | dead trunk again - found by unplugging one at a time | D7 short A to chassis 1.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2024-06-23 | 185 |   |
| R24-23278 | 2024-06-06 | T3-03 | 40D-22-1218 | D | 19090 | whole trunk down, pulled this one and it came back | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 2024-07-07 | 185 |   |
| R24-23283 | 2024-06-11 | T4-07 | 40D-22-1245 | D | 14288 | comms down, trip | D7 short A to chassis 1.2 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2024-06-29 | 185 |   |
| R24-23287 | 2024-06-27 | T3-05 | 40D-24-1394 | D | 2040 | whole trunk down, pulled this one and it came back | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2024-07-15 | 185 |   |
| R24-23293 | 2024-07-21 | T3-12 | 40D-22-1233 | D | 20553 | comms down, trip | D7 short A to chassis 0.8 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 2024-08-15 | 185 |   |
| R24-23302 | 2024-08-08 | T5-05 | 40D-22-1252 | D | 15764 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2024-08-26 | 185 |   |
| R24-23310 | 2024-10-02 | T6-07 | 40C-22-0370 | C | 18362 | RTD channels jumping | Mux U5 bad. Replaced. | SENSOR | REPAIRED | 2024-11-03 | 210 |   |
| R24-23320 | 2024-10-05 | T3-10 | 40C-22-0361 | C | 21620 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2024-10-30 | 185 |   |
| R24-23328 | 2024-10-11 | T5-04 | 40D-22-1251 | D | 17054 | storm, box dead, smells burnt | Arc tracks J2 to chassis, U7 cracked, D2 short, F1 open. BER. | SURGE | SCRAP - NEW UNIT | 2024-10-13 | 1120 | Repl s/n 40D-24-1416 |
| R24-23331 | 2024-10-28 | T3-06 | 40D-22-1221 | D | 22932 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2024-11-29 | 185 |   |
| R24-23336 | 2024-11-02 | T6-11 | 40D-22-1272 | D | 17512 | goes in and out when its cold | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.26. Returned as is. | NFF | RETURNED | 2024-11-29 | 95 |   |
| R24-23340 | 2024-11-07 | T4-07 | 40D-22-1245 | D | 17415 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.33. Returned as is. | NFF | RETURNED | 2024-12-09 | 95 |   |
| R24-23349 | 2024-11-15 | T3-04 | 40D-22-1219 | D | 22727 | wont stay up | C12 vent raised, ESR 5.5 ohm, 103 uF. D7/U7 OK. | PWR | REPAIRED - C12 | 2024-12-13 | 165 |   |
| R24-23359 | 2024-11-20 | T3-10 | 40C-22-0361 | C | 22135 | box full of dust, cover was loose | Cover bolts missing, dust on board. Cleaned, tested good. Remind customer re: cover bolts. | MECH | REPAIRED | 2024-12-22 | 210 |   |
| R24-23369 | 2024-12-13 | T5-08 | 40D-22-1257 | D | 17389 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.35. Returned. | NFF | RETURNED | 2025-01-03 | 95 |   |
| R25-23378 | 2025-01-02 | T3-07 | 40D-22-1223 | D | 24044 | HMU shows all nodes offline | D7 shorted both legs to chassis (1.1 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 2025-01-27 | 185 |   |
| R25-23381 | 2025-01-20 | T4-06 | 40D-22-1242 | D | 21232 | goes in and out when its cold | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.34. Returned. | NFF | RETURNED | 2025-02-19 | 95 |   |
| R25-23390 | 2025-01-27 | T3-05 | 40D-24-1394 | D | 6721 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 2025-02-24 | 185 |   |
| R25-23395 | 2025-01-29 | T6-11 | 40D-22-1272 | D | 18971 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.30, D7 OK. | NFF | RETURNED | 2025-02-27 | 95 |   |
| R25-23405 | 2025-02-03 | T4-07 | 40D-22-1245 | D | 18755 | offline at 6 am, back by itself | NFF, all tests pass. C12 0.26 ohm. | NFF | RETURNED | 2025-02-21 | 95 |   |
| R25-23415 | 2025-02-16 | T6-10 | 40D-23-1359 | D | 11214 | drops out early morning, fine by lunch | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.35. Returned as is. | NFF | RETURNED | 2025-03-16 | 95 |   |
| R25-23425 | 2025-02-16 | T4-05 | 40D-22-1240 | D | 23220 | offline at 6 am, back by itself | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.27. Returned as is. | NFF | RETURNED | 2025-03-19 | 95 |   |
| R25-23429 | 2025-04-09 | T3-08 | 40D-22-1226 | D | 26776 | dead trunk again - found by unplugging one at a time | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 2025-05-02 | 185 |   |
| R25-23435 | 2025-04-15 | T1-02 | 40C-18-0316 | C | 60046 | no speed signal | Prox input Q4 short. Replaced. | SENSOR | REPAIRED | 2025-05-14 | 210 |   |

… (24 more rows in the original file)

## site\_weather\_daily\_2023-2025.csv

[Open the file](inputs/site_weather_daily_2023-2025.csv) · CSV table, 29 KB

| date | tmin\_c | tmax\_c | rain\_mm | lightning\_5mi |
|---|---|---|---|---|
| 2023-01-01 | -2.9 | 9.9 | 0.0 | 0 |
| 2023-01-02 | -6.9 | 3.1 | 0.0 | 0 |
| 2023-01-03 | -10.9 | 1.4 | 3.0 | 0 |
| 2023-01-04 | -1.4 | 9.2 | 0.0 | 0 |
| 2023-01-05 | 1.7 | 12.6 | 0.0 | 0 |
| 2023-01-06 | -3.4 | 4.8 | 0.0 | 0 |
| 2023-01-07 | -1.0 | 9.1 | 0.0 | 0 |
| 2023-01-08 | -1.8 | 13.3 | 0.0 | 0 |
| 2023-01-09 | 10.3 | 21.6 | 0.0 | 0 |
| 2023-01-10 | 1.4 | 16.7 | 3.6 | 28 |
| 2023-01-11 | 10.9 | 19.7 | 0.0 | 0 |
| 2023-01-12 | 15.5 | 21.4 | 0.0 | 0 |
| 2023-01-13 | 7.4 | 20.0 | 0.0 | 0 |
| 2023-01-14 | 8.2 | 19.2 | 0.0 | 0 |
| 2023-01-15 | 0.3 | 16.8 | 0.0 | 0 |
| 2023-01-16 | 0.4 | 6.4 | 1.7 | 0 |
| 2023-01-17 | 2.5 | 21.8 | 0.0 | 0 |
| 2023-01-18 | 1.9 | 11.6 | 0.0 | 0 |
| 2023-01-19 | -11.3 | 1.4 | 0.0 | 0 |
| 2023-01-20 | -5.8 | 7.9 | 0.0 | 0 |
| 2023-01-21 | -3.6 | 10.0 | 0.0 | 0 |
| 2023-01-22 | -5.8 | 3.2 | 0.0 | 0 |
| 2023-01-23 | -3.6 | 7.0 | 0.0 | 0 |
| 2023-01-24 | -6.3 | 7.7 | 0.0 | 0 |
| 2023-01-25 | -5.8 | 12.1 | 0.0 | 0 |
| 2023-01-26 | -4.0 | 3.8 | 0.0 | 0 |
| 2023-01-27 | 1.7 | 14.7 | 0.0 | 0 |
| 2023-01-28 | 3.8 | 19.2 | 1.3 | 0 |
| 2023-01-29 | 2.0 | 17.0 | 0.0 | 0 |
| 2023-01-30 | 2.4 | 13.6 | 0.0 | 0 |
| 2023-01-31 | -5.1 | 5.2 | 0.0 | 0 |
| 2023-02-01 | -8.8 | 4.1 | 10.9 | 12 |
| 2023-02-02 | -9.3 | -0.2 | 0.0 | 0 |
| 2023-02-03 | -8.8 | 8.8 | 0.0 | 0 |
| 2023-02-04 | -9.4 | 4.4 | 0.0 | 0 |
| 2023-02-05 | -15.6 | -1.8 | 0.0 | 0 |
| 2023-02-06 | -3.2 | 9.0 | 0.0 | 0 |
| 2023-02-07 | -3.9 | 4.1 | 0.8 | 0 |
| 2023-02-08 | -6.8 | 5.7 | 0.0 | 0 |
| 2023-02-09 | -10.0 | 5.5 | 0.0 | 0 |
| 2023-02-10 | -17.4 | -3.5 | 0.0 | 0 |
| 2023-02-11 | -7.2 | 6.1 | 0.0 | 0 |
| 2023-02-12 | -8.0 | 5.8 | 0.0 | 0 |
| 2023-02-13 | -1.4 | 14.5 | 0.0 | 0 |
| 2023-02-14 | 1.1 | 12.7 | 0.0 | 0 |
| 2023-02-15 | 0.8 | 12.4 | 0.0 | 0 |
| 2023-02-16 | 3.0 | 13.2 | 0.0 | 0 |
| 2023-02-17 | 2.6 | 15.6 | 0.0 | 0 |
| 2023-02-18 | -4.5 | 14.1 | 0.0 | 0 |
| 2023-02-19 | -3.5 | 6.5 | 0.0 | 0 |
| 2023-02-20 | -1.1 | 16.2 | 0.0 | 0 |
| 2023-02-21 | 1.1 | 12.7 | 0.0 | 0 |
| 2023-02-22 | 4.7 | 21.0 | 0.0 | 0 |
| 2023-02-23 | -2.5 | 16.4 | 0.0 | 0 |
| 2023-02-24 | -0.9 | 12.2 | 0.0 | 0 |
| 2023-02-25 | 1.9 | 17.2 | 1.9 | 0 |
| 2023-02-26 | 6.0 | 20.7 | 0.0 | 0 |
| 2023-02-27 | 8.4 | 24.6 | 0.0 | 0 |
| 2023-02-28 | 4.5 | 16.0 | 0.0 | 0 |

… (1,037 more rows in the original file)
