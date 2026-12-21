# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW8-SRD-012\_Power\_and\_Thermal\_r0.7.pdf

[Open the file](inputs/DW8-SRD-012_Power_and_Thermal_r0.7.pdf) · PDF, 152 KB

```
--- page 1 of 3 ---
DW8-SRD-012 r0.7   Power and Thermal
Page 1
Shilshole Marine Data, Inc.   Seattle, WA
DW8 System Requirements, Part 3: Power and Thermal
DW8-SRD-012, r0.7, 8 January 2026. Owner: Emma Perry, systems engineering
1. The product
DeckWatch 8 (DW8) is the catch-monitoring control box that replaces DW4. It sits in the wheelhouse or a dry
locker, records video from the deck cameras, logs hydraulic pressure and drum rotation, and sends trip data
ashore. It runs unattended for whole trips, so a box that reboots on its own is a gap in somebody's fishing
record.
There is one hardware set, sold in two builds. Both use the same PSU part number, with no jumpers or
settings.
Build
Vessel bus
Cameras
Share of forecast
DW8-8
24 V boats only
6 fixed + 2 stereo
65 %
DW8-4
12 V boats only
3 fixed + 1 stereo
35 %
Figure 1. Power and control connections. The PSU is one module, stored energy included.
2. Vessel power
No.
Requirement
PWR-01
Full output over the steady voltages found in the 2025 vessel survey, and over -10 % to +30 % of nominal
per IEC 60945, whichever is wider. Round outward to whole volts. The low end is taken separately for 12 V
and 24 V boats.

--- page 2 of 3 ---
DW8-SRD-012 r0.7   Power and Thermal
Page 2
Shilshole Marine Data, Inc.   Seattle, WA
No.
Requirement
PWR-02
Survive without damage: 36 V continuous, 50 V for 400 ms, and reverse polarity at 36 V for as long as it
lasts. Resume normal work afterward without anyone touching the box.
PWR-03
Ride through a complete loss of input for the longest dip in the survey plus 25 %, at full load, with no
camera dropping out.
PWR-04
If input is still missing after that, the supervisor turns off the cameras and modems and shuts the box
down cleanly. Allow 45 s from that point. (Anita's ten bench runs: worst 38 s.) The load in this state is the
Shutdown column in the load list.
PWR-05
The energy for PWR-03 and PWR-04 is stored in supercapacitors inside the PSU. No lithium and no
lead-acid. Boxes ship by air to Dutch Harbor.
PWR-06
Storage goes from empty to ready in 10 minutes or less. The box must start without waiting for it.
PWR-07
If input comes back during a shutdown, the shutdown finishes and the supervisor restarts the box. The
PSU keeps its outputs up until PS_ON# is released or the storage is exhausted, then drops them cleanly.
PWR-08
With PS_ON# released and the boat breaker on, the box draws no more than 1.5 W from the vessel with
storage full. 5V_SB is live and loaded in this state.
PWR-09
Inrush at breaker closing: 40 A peak or less, ignoring the first 100 us.
PWR-10
Neither input pole may be tied to the chassis. Many of our steel boats float the DC system to control
corrosion.
3. Isolation
Between
Requirement
Input and chassis; input and all outputs; any output and chassis
(12V/5V return is bonded to chassis at one point on the supervisor
board, not in the PSU)
500 V DC, 10 Mohm or more
54V and everything else
1500 V AC for 60 s (IEEE 802.3)
24V and the 12V/5V/5V_SB group
500 V DC, 10 Mohm or more. The sensor wiring
is on a wet deck.
4. Control signals
All 3.3 V logic, referred to the 12V/5V return.
Signal
Direction
Meaning
PS_ON#
To PSU
Low = outputs on. Supervisor drives it, open drain, pull-up in the PSU. 5V_SB
ignores it.
POE_EN
To PSU
High = 54V on
PWR_OK
From PSU
High = 12V and 5V in regulation
PWR_FAIL#
From PSU
Low = running on stored energy. Assert within 5 ms of changeover, and release
once input has been good for 1 s.
STOR_OK
From PSU
High = enough stored energy for PWR-03 plus PWR-04
From PS_ON# low to PWR_OK high: 2 s or less. Order and timing of the rails are in the load list, Sequencing
sheet.

--- page 3 of 3 ---
DW8-SRD-012 r0.7   Power and Thermal
Page 3
Shilshole Marine Data, Inc.   Seattle, WA
5. Thermal
No.
Requirement
THM-01
Outside air at the box: -15 to +55 C. Air inside the box reaches 70 C at +55 C outside. Full output over the
whole range with no fan.
THM-02
The box can shed 95 W at +55 C. That covers everything that turns to heat inside it, PSU losses included.
Power that goes out to cameras, display, sensors and so on doesn't count. The load list says which is
which. Both builds have to meet it at the lowest steady input voltage for their bus, with no recharging
going on.
THM-03
The PSU is cooled through its base plate, bolted to the back wall of the box. Base plate reaches 70 C.
6. Mechanical and connectors
No.
Requirement
MEC-01
Envelope 260 x 180 x 60 mm including connectors. Mass 2.6 kg or less. Four M4 clearance holes on 245 x
165 mm.
MEC-02
J1, vessel input: two M5 studs with a cover, plus an M4 chassis stud.
MEC-03
J2, logic side: 16-position, 4.2 mm pitch, two-row latching header. Carries 12V, 5V, 5V_SB, their returns
and the control signals. The harness housing is already tooled.
MEC-04
J3, isolated outputs: 6-position, same series. Carries 54V and 24V with their own returns. Leave an empty
position between the two.
MEC-05
Conformal coat both sides of every board.
7. Standards and life
No.
Requirement
STD-01
IEC 60945, protected equipment: vibration, dry heat, damp heat, cold, conducted and radiated emissions,
immunity.
STD-02
IEC 62368-1 for safety. FCC Part 15 Class A.
STD-03
Seven years in service, powered year-round. MTBF 200,000 h at 40 C base plate. Storage capacitors sized
so they still do the job at year seven.
STD-04
Output overcurrent, short-circuit, overvoltage and overtemperature protection. A short on 54V or 24V
must not disturb 12V or 5V. Recovers on its own when the fault clears.
```

## DW8\_EVT2\_PowerOn\_Capture\_2026-01-07.csv

[Open the file](inputs/DW8_EVT2_PowerOn_Capture_2026-01-07.csv) · CSV table, 134 KB

| # DW8 EVT unit 2 power-on capture | P. Le | 2026-01-07 |   |   |
|---|---|---|---|---|
| # Bench supplies | not the DW4 PSU. Cold start at 5 C | both removable drives fitted |   |   |
| # I12\_CM\_A = compute module feed (L01) only. I5\_DRV\_A = drive backplane feed (L07) | both drives together |   |   |   |
| # 200 S/s | 5 ms averaging. t = 0 at 12 V on |   |   |   |
| t\_s | V12\_V | I12\_CM\_A | V5\_V | I5\_DRV\_A |
| -1.000 | 0.005 | -0.001 | 0.002 | 0.001 |
| -0.995 | 0.003 | -0.000 | 0.000 | 0.001 |
| -0.990 | 0.008 | -0.003 | 0.004 | 0.004 |
| -0.985 | -0.001 | 0.007 | -0.003 | 0.001 |
| -0.980 | 0.003 | 0.003 | 0.002 | 0.002 |
| -0.975 | -0.007 | 0.002 | -0.003 | 0.002 |
| -0.970 | 0.006 | -0.004 | -0.005 | -0.002 |
| -0.965 | 0.001 | 0.002 | -0.004 | 0.003 |
| -0.960 | 0.001 | 0.006 | -0.002 | -0.001 |
| -0.955 | 0.005 | 0.005 | -0.003 | 0.005 |
| -0.950 | -0.007 | 0.003 | 0.003 | 0.007 |
| -0.945 | -0.004 | 0.004 | -0.002 | -0.000 |
| -0.940 | 0.004 | 0.009 | 0.003 | 0.009 |
| -0.935 | -0.006 | 0.001 | 0.000 | 0.007 |
| -0.930 | -0.002 | 0.004 | -0.000 | 0.004 |
| -0.925 | 0.002 | -0.001 | 0.010 | 0.008 |
| -0.920 | -0.002 | 0.006 | 0.000 | 0.000 |
| -0.915 | -0.001 | 0.001 | -0.001 | 0.002 |
| -0.910 | 0.011 | -0.007 | 0.000 | -0.001 |
| -0.905 | 0.007 | -0.005 | -0.003 | -0.002 |
| -0.900 | -0.002 | -0.000 | 0.003 | 0.004 |
| -0.895 | -0.004 | 0.000 | 0.001 | 0.007 |
| -0.890 | 0.008 | -0.008 | 0.004 | 0.000 |
| -0.885 | -0.002 | 0.002 | -0.001 | -0.005 |
| -0.880 | -0.004 | -0.006 | 0.000 | -0.001 |
| -0.875 | 0.001 | 0.001 | 0.002 | 0.001 |
| -0.870 | -0.002 | -0.004 | -0.000 | 0.001 |
| -0.865 | -0.005 | 0.004 | 0.000 | -0.003 |
| -0.860 | -0.005 | 0.003 | 0.001 | 0.001 |
| -0.855 | -0.004 | 0.003 | -0.003 | -0.001 |
| -0.850 | 0.006 | -0.002 | 0.005 | 0.003 |
| -0.845 | 0.004 | 0.004 | 0.003 | -0.001 |
| -0.840 | 0.003 | -0.001 | 0.002 | 0.007 |
| -0.835 | 0.000 | -0.001 | -0.000 | 0.005 |
| -0.830 | 0.004 | -0.006 | 0.001 | -0.002 |
| -0.825 | -0.009 | 0.001 | -0.001 | -0.001 |
| -0.820 | -0.001 | 0.003 | -0.002 | -0.002 |
| -0.815 | 0.004 | 0.001 | 0.004 | -0.002 |
| -0.810 | 0.000 | 0.002 | 0.001 | -0.004 |
| -0.805 | 0.003 | 0.003 | -0.002 | -0.004 |
| -0.800 | 0.001 | -0.002 | -0.002 | 0.006 |
| -0.795 | -0.007 | 0.008 | 0.007 | 0.006 |
| -0.790 | -0.002 | 0.005 | -0.000 | -0.002 |
| -0.785 | 0.005 | 0.002 | 0.002 | -0.001 |
| -0.780 | 0.006 | 0.001 | 0.004 | 0.002 |
| -0.775 | -0.004 | 0.002 | -0.001 | 0.005 |
| -0.770 | -0.004 | -0.005 | 0.004 | 0.004 |
| -0.765 | 0.005 | -0.005 | 0.001 | 0.004 |
| -0.760 | 0.006 | -0.003 | -0.000 | 0.002 |
| -0.755 | -0.004 | -0.004 | 0.005 | -0.003 |
| -0.750 | 0.005 | -0.003 | -0.006 | 0.007 |
| -0.745 | -0.003 | -0.006 | 0.003 | 0.004 |
| -0.740 | -0.001 | 0.002 | 0.006 | -0.005 |
| -0.735 | 0.003 | 0.005 | 0.005 | -0.004 |
| -0.730 | -0.007 | 0.003 | -0.001 | 0.003 |

… (4,145 more rows in the original file)

## DW8\_Load\_List\_r5.xlsx

[Open the file](inputs/DW8_Load_List_r5.xlsx) · Excel workbook, 12 KB

**Sheet: DC loads**

| DW8 load list, r5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Currents are amps per unit at nominal rail voltage, before any contingency. Voltage limits and ripple are at the load's own connector. Basis codes per HDG-07: M measured, D datasheet, E estimate, L hardware current limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Assembly | Supplier / part | Rail | Qty, 8-camera build | Qty, 4-camera build | Typical (A) | Max continuous (A) | Surge peak (A) | Surge duration | Shutdown mode (A) | Basis | V min at load | V max at load | Ripple max (mVpp) | Input capacitance (uF) |
| L01 | Compute module (video + detection) | Kestrel Compute KC-7740 | 12V | 1 | 1 | 1.75 | 2.9 | see capture | see capture | 2.1 | M | 11.4 | 12.6 | 120 | 470 |
| L02 | PoE switch board, logic side | Norvane NS-810P | 12V | 1 | 1 | 0.35 | 0.5 |   |   | 0 | D | 11 | 13 | 150 | 220 |
| L03 | PoE switch board, PSE bias | Norvane NS-810P | 54V | 1 | 1 | 0.04 | 0.06 |   |   | 0 | D | 50.5 | 57 | 150 | 100 |
| L04 | Wheelhouse touch display, 10 in | Arden Marine AM-10T | 12V | 1 | 1 | 0.8 | 1.25 |   |   | 0.8 | D | 10.8 | 13.2 | 200 | 330 |
| L05 | Satellite terminal | Polaris SatLink 220 | 12V | 1 | 1 | 0.35 | 0.9 | 2.6 | 1.5 s max, 15 % duty | 0 | D | 10.5 | 16 | 200 | 680 |
| L06 | Alarm beacon / sounder | TBD, Omar picking | 12V | 1 | 1 | 0 | 0.35 |   |   | 0.35 | E | 10 | 15 | 250 | 10 |
| L07 | Removable drive, 2.5 in 4 TB HDD | Halden HD25-4T in SMD caddy | 5V | 2 | 2 | 0.45 | 0.75 | see capture | see capture | 0.75 | D | 4.75 | 5.25 | 100 | 100 |
| L08 | LTE modem | Teralink TL-M14 | 5V | 1 | 1 | 0.25 | 0.7 | 1.5 | 10 ms | 0 | D | 4.75 | 5.5 | 50 | 330 |
| L09 | GNSS receiver | Novaris N9 | 5V | 1 | 1 | 0.09 | 0.12 |   |   | 0.12 | D | 4.5 | 5.5 | 50 | 22 |
| L10 | Sensor I/O board | SMD 210-0663 (new) | 5V | 1 | 1 | 0.25 | 0.35 |   |   | 0.35 | E | 4.7 | 5.3 | 100 | 47 |
| L11 | USB 3 port, front panel | SMD 210-0660 | 5V | 2 | 2 | 0.05 | 0.9 |   |   | 0 | L | 4.6 | 5.25 | 120 | 150 |
| L12 | Hydraulic pressure transducer | Brandt P40, 4-20 mA | 24V | 3 | 2 | 0.018 | 0.025 |   |   | 0 | D | 12 | 30 | 250 | 0 |
| L13 | Drum rotation sensor | Brandt R12 | 24V | 2 | 1 | 0.03 | 0.04 |   |   | 0 | D | 15 | 30 | 250 | 1 |
| L14 | Hatch / door prox switch | M18 PNP | 24V | 4 | 2 | 0.01 | 0.015 |   |   | 0 | D | 10 | 30 | 500 | 0 |
| L15 | Spare sensor channel | - | 24V | 4 | 4 | 0 | 0.02 |   |   | 0 | E | 12 | 30 | 250 | 0 |
| L16 | Supervisor MCU | on SMD 210-0658 | 5V\_SB | 1 | 1 | 0.04 | 0.06 |   |   | 0.06 | M | 4.5 | 5.5 | 100 | 22 |
| L17 | RTC, ignition sense, wake logic | on SMD 210-0658 | 5V\_SB | 1 | 1 | 0.015 | 0.02 |   |   | 0.02 | D | 4.5 | 5.5 | 100 | 4.7 |
| L18 | Tamper / lid switch radio tag | TBD | 5V\_SB | 1 | 1 | 0.01 | 0.03 |   |   | 0.03 | E | 4.5 | 5.5 | 100 | 4.7 |
| L19 | AIS receiver | - | 5V | 0 | 0 | 0.18 | 0.25 |   |   | 0 | D | 4.75 | 5.25 | 100 | 47 |

… (more columns in the original file)

**Sheet: Cameras**

| PoE cameras (54V rail) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Watts are at the camera end of the cable, per camera. Cable: outdoor Cat5e, up to 60 m run, 12.5 ohm loop per 100 m for the powered pairs. No surge above max. Cameras are off in shutdown mode. |   |   |   |   |   |   |   |   |
| Ref | Camera | Supplier / part | Qty, 8-camera build | Qty, 4-camera build | Typical (W) | Max continuous (W) | Basis | Notes |
| C1 | Fixed deck camera, IR + window heater | Orvane D340-H | 6 | 3 | 6.2 | 11.4 | D | 802.3af, class 3. Max = IR on and heater on (winter night) |
| C2 | Stereo measuring camera | Orvane S2 (pre-production) | 2 | 1 | 14 | 21.5 | E | 802.3at, class 4. Supplier's preliminary figure, heater included |

**Sheet: Sequencing**

| What each assembly wants from power-up and power-down |   |
|---|---|
| Assembly | Requirement |
| Supervisor MCU | 5V\_SB up before anything else, and present whenever vessel power or stored energy is. Supervisor pulls PS\_ON# low to start the box. |
| Compute module | 12V must rise monotonically, 2 to 20 ms from 10 % to 90 %. 5V must not lead 12V (back-feeds the USB hub). Start 5V 5 to 50 ms after 12V is in regulation. |
| Compute module | Wants PWR\_OK 100 to 500 ms after both 12V and 5V are in regulation. |
| Removable drives | 5V only. Heads are parked by the host before PS\_ON# is released. At power-down 5V goes away before 12V, or with it. |
| PoE switch board | 54V only with 12V in regulation and POE\_EN high. 54V must drop below 10 V within 500 ms of POE\_EN going low. The board staggers the ports itself. |
| Sensor I/O board / 24V sensors | 24V any time after 12V is good, no later than 500 ms after. |
| Satellite terminal, LTE modem | Have their own load switches, run by firmware. Nothing needed from the PSU. |

**Sheet: Harness**

| Drop from PSU connector to load, at max current, feed plus return |   |   |
|---|---|---|
| Rail | Worst drop (mV) | Where |
| 12V | 150 | Display cable pigtail and satellite terminal branch. 110 mV to the compute module |
| 5V | 120 | Drive backplane, through the caddy contacts. 80 mV to the LTE modem |
| 54V | 200 | To the PoE switch board input |
| 24V | 300 | Sensor terminal strip |
| 5V\_SB | 50 | Supervisor board |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| r1 | 2025-10-28 | E. Perry | First list, mostly carried over from DW4 |
| r2 | 2025-11-19 | E. Perry | Stereo cameras added, second drive added |
| r3 | 2025-12-11 | E. Perry | AIS receiver dropped. Display now powered from the box |
| r4 | 2025-12-19 | P. Le | KC-7740 measured figures in, replaces datasheet 3.6 A |
| r5 | 2026-01-09 | E. Perry | Shutdown column, capacitance and harness drops filled in |

## HDG-07\_Power\_Budgets\_and\_PSU\_Ratings\_iss4.pdf

[Open the file](inputs/HDG-07_Power_Budgets_and_PSU_Ratings_iss4.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
HDG-07 issue 4
Page 1
Shilshole Marine Data, Inc.   Seattle, WA
HDG-07: Power Budgets and PSU Ratings
Hardware design guide, issue 4, 2 June 2025. Owner: Joe Woods
Use this whenever we size a supply, so that two people working from the same load list get the same
numbers.
1. Contingency on each load
Multiply each load by the factor for its basis. Use maximum continuous current.
Basis
Where the number came from
Factor
M
Measured on our bench
1.05
D
Supplier datasheet maximum
1.10
E
Estimate, or preliminary supplier figure
1.25
L
Held by a current limit in our own hardware
1.00
2. Continuous rating of each rail
Add up the loads with contingency at the fullest build, then multiply by 1.20 for growth. Round up to the next
0.5 A, or to the next 0.1 A if the result is under 1 A.
3. Surge rating of each rail
For each load that surges, the increment is surge peak less maximum continuous, each with its own factor.
Surge figures taken from a scope or logger capture are basis M. Add the largest increment to the continuous
rating. If two surges can happen at the same time, add both. Round up to the next 0.5 A and state how long it
lasts.
4. Total output power
Sum of all rails with contingency, at nominal voltage, times 1.20. Round up to the next 10 W. It comes out less
than the sum of the rail ratings, so give both and say that the total governs.
5. PoE
Our switch boards budget by measured draw, not by 802.3 class. Work from the watts at the camera, then add
what the cable drops at the longest run. Nominal 54 V at the port is close enough. Put the contingency on the
resulting current.
6. Input current and breaker
For each build and bus voltage: that build's output power with contingency and growth, divided by the
minimum efficiency being specified, plus the storage charger, all at the lowest steady input voltage. Load the
breaker to no more than 80 %. Breaker sizes our installers carry: 10, 15, 20, 25, 30, 40 and 50 A.

--- page 2 of 2 ---
HDG-07 issue 4
Page 2
Shilshole Marine Data, Inc.   Seattle, WA
7. Heat
Use loads with contingency but without the growth factor. PSU loss is output power times (1/efficiency - 1).
Round a required efficiency up to the next whole percent.
8. Stored energy
Use loads with contingency but without growth, and leave surges out. Take 90 % for the path from the storage
to the outputs. Supercapacitors are counted at end of life with 70 % of their original capacitance, so a new one
holds 1/0.70 of what is needed. State both figures as usable joules, between full voltage and the cutoff of the
converter. The choice of cells belongs to the supplier.
9. Output voltage, ripple and connectors
Set each output so that every load stays inside its own limits after harness drop at full load, and at no load.
Ripple takes the tightest load on the rail, 20 MHz bandwidth. Regulation figures cover line, load, temperature
and setting error together.
Contacts in the 4.2 mm series: 5 A each, continuous, at 85 C. Give every feed contact a matching return.
```

## SMD-PS-0041\_revC\_DW4\_Power\_Supply\_Spec.docx

[Open the file](inputs/SMD-PS-0041_revC_DW4_Power_Supply_Spec.docx) · Word document, 71 KB

| **Document** | **Revision** | **Date**      | **Prepared** | **Approved** |
|--------------|--------------|---------------|--------------|--------------|
| SMD-PS-0041  | C            | 14 March 2022 | E. Perry     | J. Woods     |

#### 1. Scope

This specification covers the internal DC-DC power supply for the DeckWatch 4 control box, SMD part number 310-0041. The supply takes vessel DC and makes three outputs. Backup power is a separate external UPS and is not part of this unit.

#### 2. Reference documents

IEC 60945, Maritime navigation and radiocommunication equipment. IEC 62368-1. FCC 47 CFR Part 15. IEEE 802.3. SMD outline drawing 310-0041-OD.

#### 3. Configuration

One wide-range input for 12 V and 24 V vessels, with no jumpers. Separate converters feed each output, so a fault on the camera rail does not take down the computer.

(picture)

Figure 1. Supply configuration

#### 4. Input

| **Parameter**              | **Min** | **Nominal** | **Max** | **Unit** | **Notes**                   |
|----------------------------|---------|-------------|---------|----------|-----------------------------|
| Operating voltage          | 10      | 12 / 24     | 32      | V        | Full output over the range  |
| Survival voltage           | -36     |             | 36      | V        | Continuous, no damage       |
| Transient                  |         |             | 50      | V        | 400 ms                      |
| Input current, 12 V vessel |         |             | 15.5    | A        | At 10 V, full load          |
| Input current, 24 V vessel |         |             | 7.8     | A        | At 20 V, full load          |
| Inrush                     |         |             | 40      | A        | Peak, ignoring first 100 us |
| Off-state input power      |         |             | 2.0     | W        | PS_ON# released             |

Vessel breaker: 20 A for 12 V boats, 10 A for 24 V boats.

#### 5. Outputs

| **Output** | **Set point** | **Regulation** | **Min load** | **Continuous** | **Surge**  | **Ripple** |
|------------|---------------|----------------|--------------|----------------|------------|------------|
| 12V        | 12.1 V        | +/-3 %         | 0.2 A        | 6.0 A          | 7.5 A, 2 s | 120 mVpp   |
| 5V         | 5.05 V        | +/-3 %         | 0 A          | 4.0 A          | 5.0 A, 3 s | 50 mVpp    |
| 54V_POE    | 54 V          | +/-3 %         | 0 A          | 1.5 A          | None       | 150 mVpp   |

Total output power is 130 W continuous. The total governs. Regulation covers line, load, temperature and setting error together. Ripple is measured at the connector with 20 MHz bandwidth, 10 uF and 0.1 uF across the probe.

The supply starts into 1,200 uF on 12V, 600 uF on 5V and 100 uF on 54V_POE. A 1 A step at 1 A/us on 12V stays within 4 % and settles in 1 ms.

#### 6. Hold-up

20 ms at full load from 12 V input. Longer outages are handled by the external UPS.

#### 7. Protection

| **Fault**          | **Response**                                                                               |
|--------------------|--------------------------------------------------------------------------------------------|
| Output overcurrent | Limit at 120 to 150 % of surge rating, hiccup, recovers by itself                          |
| Output short       | No damage for any duration. A short on 54V_POE does not disturb 12V or 5V                  |
| Output overvoltage | Shut down the affected output at 115 to 125 % of set point. Latched until PS_ON# is cycled |
| Overtemperature    | Shut down above 90 C base plate, restart below 80 C                                        |
| Input undervoltage | Turn off at 9.0 V, turn on at 9.8 V                                                        |
| Reverse input      | No damage, no fuse replacement                                                             |

#### 8. Control and sequencing

| **Signal** | **Type**            | **Function**                                                |
|------------|---------------------|-------------------------------------------------------------|
| PS_ON#     | Input, 3.3 V logic  | Low turns the outputs on                                    |
| PWR_OK     | Output, 3.3 V logic | High when 12V and 5V are in regulation. 100 to 500 ms delay |

12V rises first, 2 to 20 ms, monotonic. 5V follows 5 to 50 ms after 12V is in regulation. 54V_POE starts after PWR_OK. At turn-off 5V falls before or with 12V.

#### 9. Efficiency and cooling

84 % minimum at 130 W output over the whole input range. No fan. The supply is cooled through its base plate and gives full output up to 70 C base plate.

#### 10. Isolation

Input to chassis and outputs to chassis: 500 V DC, 10 Mohm. 54V_POE to everything else: 1500 V AC for 60 s.

#### 11. Environment, EMC and safety

| **Item**               | **Requirement**                                                           |
|------------------------|---------------------------------------------------------------------------|
| Operating temperature  | -15 to +70 C base plate                                                   |
| Storage temperature    | -40 to +85 C                                                              |
| Damp heat              | IEC 60945, 40 C, 93 % RH                                                  |
| Vibration              | IEC 60945, 2 to 13.2 Hz at +/-1 mm, 13.2 to 100 Hz at 7 m/s2              |
| Emissions and immunity | IEC 60945 protected equipment, FCC Part 15 Class A, tested in the DW4 box |
| Safety                 | IEC 62368-1                                                               |
| Reliability            | 150,000 h MTBF at 40 C base plate                                         |
| Coating                | Conformal coat, both sides                                                |

#### 12. Mechanical and connectors

Envelope 200 x 130 x 45 mm, 1.3 kg maximum. Four M4 clearance holes on 185 x 115 mm. J1 input is two M5 studs, positive on the left seen from the connector side, with an M4 chassis stud. J2 is a 14-position, 4.2 mm two-row header.

| **J2 position** | **Signal** | **J2 position** | **Signal**     |
|-----------------|------------|-----------------|----------------|
| 1, 2            | 12V        | 8, 9            | 12V/5V return  |
| 3               | 5V         | 10              | 12V/5V return  |
| 4               | PS_ON#     | 11              | Signal return  |
| 5               | PWR_OK     | 12              | No connection  |
| 6               | Not fitted | 13              | Not fitted     |
| 7               | 54V_POE    | 14              | 54V_POE return |

#### 13. Verification

| **Requirement**                    | **Method**                                          | **When**      |
|------------------------------------|-----------------------------------------------------|---------------|
| Output voltage, regulation, ripple | Test at 10, 24 and 32 V input, min and full load    | Every unit    |
| Surge load                         | Test at 10 V input                                  | First article |
| Efficiency                         | Test at 10, 20 and 28 V, full load, 70 C base plate | First article |
| Sequencing and signals             | Scope capture supplied                              | First article |
| Isolation                          | Hipot and insulation resistance                     | Every unit    |
| Protection                         | Test each fault                                     | First article |
| Burn-in                            | 8 h at 50 C, full load                              | Every unit    |
| IEC 60945                          | SMD tests in the box. Supplier supports             | Qualification |

#### 14. Revision history

| **Rev** | **Date**        | **Change**                                                                   |
|---------|-----------------|------------------------------------------------------------------------------|
| A       | 9 May 2019      | First release                                                                |
| B       | 20 January 2020 | 54V_POE raised from 1.0 to 1.5 A for heated camera windows                   |
| C       | 14 March 2022   | Reverse polarity made continuous after the Petersburg returns. Burn-in added |

## Vessel\_Power\_Survey\_2025.xlsx

[Open the file](inputs/Vessel_Power_Survey_2025.xlsx) · Excel workbook, 11 KB

**Sheet: Boats**

| Vessel power survey, 2025 season |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Logger clipped on at the control box terminals, existing box or a 150 W dummy load running. 3 to 4 weeks per boat. |   |   |   |   |   |   |   |   |   |
| Steady figures are the lowest and highest 1-minute averages with the engine or generator running or on battery. Spike is the highest single sample at 10 kHz. |   |   |   |   |   |   |   |   |   |
| Dips (next sheet) = time below 10 V on 12 V boats, below 20 V on 24 V boats. R. Murphy |   |   |   |   |   |   |   |   |   |
| Vessel | Gear, length | Home port | Nominal bus (V) | DC negative bonded to hull? | Steady min (V) | Steady max (V) | Highest spike (V) | Dips logged | Notes |
| F/V Kari Lynne | Longline, 58 ft | Seattle | 12 | Yes | 11.2 | 14.4 | 22.6 | 7 |   |
| F/V Northern Tern | Longline, 56 ft | Kodiak | 12 | Yes | 10.9 | 14.6 | 24.1 | 9 |   |
| F/V Mary Ostrem | Pot cod, 58 ft | Sand Point | 12 | Yes | 11.4 | 14.2 | 19.8 | 4 |   |
| F/V Sea Pilgrim | Longline, 48 ft | Homer | 12 | No | 10.4 | 14.8 | 27.3 | 11 | Batteries near end of life, skipper knows and isn't in a hurry. Plenty of boats like this |
| F/V Two Brothers | Trawl, 62 ft | Newport | 12 | Yes | 11.1 | 14.5 | 23 | 8 |   |
| F/V Lady Corinne | Trawl, 65 ft | Newport | 12 | Yes | 11.6 | 14.3 | 20.5 | 3 | Logger came loose week 3, 17 days only |
| F/V Halvor | Longline, 54 ft | Petersburg | 12 | No | 11 | 14.4 | 21.7 | 6 |   |
| F/V Aleutian Crest | Trawl, 98 ft | Dutch Harbor | 24 | No | 22.8 | 28.9 | 38.4 | 6 |   |
| F/V Pacific Harrier | Trawl, 124 ft | Dutch Harbor | 24 | No | 20.9 | 29.4 | 46.2 | 12 | 46.2 V when the hydraulic clutch lets go, repeats |
| F/V Norse Maiden | Trawl, 110 ft | Seattle | 24 | Yes | 23.1 | 28.6 | 35 | 4 |   |
| F/V Cape Ommaney | Longline, 92 ft | Seattle | 24 | No | 22.4 | 28.8 | 36.9 | 5 |   |
| F/V Bering Lark | Trawl, 118 ft | Akutan | 24 | No | 21.7 | 29.7 | 41.5 | 10 | Old break-before-make transfer switch |
| F/V Gladys Marie | Pot crab, 105 ft | Dutch Harbor | 24 | No | 22 | 28.7 | 39.2 | 7 |   |
| F/V Westward Star | Trawl, 86 ft | Kodiak | 24 | Yes | 22.9 | 28.4 | 33.8 | 3 |   |

**Sheet: Dip events**

| Vessel | Nominal bus (V) | Start (logger time) | Likely cause | Lowest voltage (V) | Duration (s) |
|---|---|---|---|---|---|
| F/V Norse Maiden | 24 | 2025-05-01 14:00 | Generator transfer | 0 | 0.54 |
| F/V Aleutian Crest | 24 | 2025-05-04 06:15 | Generator transfer | 0 | 1.02 |
| F/V Aleutian Crest | 24 | 2025-05-04 17:22 | Generator transfer | 0 | 0.56 |
| F/V Aleutian Crest | 24 | 2025-05-06 19:39 | Engine start | 12.6 | 0.15 |
| F/V Bering Lark | 24 | 2025-05-09 11:20 | Generator transfer | 0 | 0.83 |
| F/V Aleutian Crest | 24 | 2025-05-10 09:28 | Hydraulic pump start | 12.6 | 0.41 |
| F/V Bering Lark | 24 | 2025-05-11 23:53 | Hydraulic pump start | 15.5 | 0.6 |
| F/V Bering Lark | 24 | 2025-05-12 07:05 | Engine start | 13.6 | 0.1 |
| F/V Bering Lark | 24 | 2025-05-13 09:33 | Generator transfer | 0 | 0.96 |
| F/V Norse Maiden | 24 | 2025-05-13 19:04 | Generator transfer | 0 | 0.73 |
| F/V Norse Maiden | 24 | 2025-05-13 23:46 | Engine start | 18.3 | 1.02 |
| F/V Lady Corinne | 12 | 2025-05-14 15:34 | Hydraulic pump start | 8.6 | 0.64 |
| F/V Bering Lark | 24 | 2025-05-15 09:42 | Generator transfer | 0 | 1.14 |
| F/V Norse Maiden | 24 | 2025-05-18 00:08 | Engine start | 17.3 | 0.17 |
| F/V Aleutian Crest | 24 | 2025-05-23 09:32 | Hydraulic pump start | 13.7 | 0.43 |
| F/V Lady Corinne | 12 | 2025-05-23 14:43 | Engine start | 8.5 | 0.66 |
| F/V Bering Lark | 24 | 2025-05-23 18:46 | Engine start | 16.4 | 0.16 |
| F/V Aleutian Crest | 24 | 2025-05-24 12:18 | Bow thruster | 14.5 | 1.06 |
| F/V Bering Lark | 24 | 2025-05-26 03:39 | Generator transfer | 0 | 1.6 |
| F/V Bering Lark | 24 | 2025-05-27 09:27 | Hydraulic pump start | 13.1 | 0.74 |
| F/V Bering Lark | 24 | 2025-05-28 15:10 | Bow thruster | 16.6 | 0.25 |
| F/V Bering Lark | 24 | 2025-05-28 16:12 | Hydraulic pump start | 13 | 0.33 |
| F/V Lady Corinne | 12 | 2025-06-03 19:43 | Engine start | 8.8 | 0.26 |
| F/V Gladys Marie | 24 | 2025-06-08 03:23 | Generator transfer | 0 | 0.93 |
| F/V Gladys Marie | 24 | 2025-06-10 03:10 | Engine start | 14.6 | 0.19 |
| F/V Two Brothers | 12 | 2025-06-13 15:24 | Anchor winch | 9.3 | 0.63 |
| F/V Westward Star | 24 | 2025-06-13 19:26 | Hydraulic pump start | 15 | 0.28 |
| F/V Gladys Marie | 24 | 2025-06-14 06:06 | Bow thruster | 14 | 1.08 |
| F/V Gladys Marie | 24 | 2025-06-16 04:42 | Generator transfer | 0 | 0.81 |
| F/V Gladys Marie | 24 | 2025-06-17 17:58 | Bow thruster | 13.2 | 0.64 |
| F/V Two Brothers | 12 | 2025-06-19 16:13 | Anchor winch | 7.7 | 0.69 |
| F/V Two Brothers | 12 | 2025-06-19 21:37 | Anchor winch | 8.1 | 0.39 |
| F/V Two Brothers | 12 | 2025-06-21 09:09 | Engine start | 8.4 | 0.33 |
| F/V Two Brothers | 12 | 2025-06-22 00:04 | Anchor winch | 7.6 | 0.31 |
| F/V Two Brothers | 12 | 2025-06-23 15:52 | Anchor winch | 9.3 | 0.17 |
| F/V Northern Tern | 12 | 2025-06-25 09:03 | Anchor winch | 8.9 | 0.24 |
| F/V Northern Tern | 12 | 2025-06-26 01:27 | Engine start | 9.1 | 0.5 |
| F/V Gladys Marie | 24 | 2025-06-26 17:55 | Bow thruster | 19.3 | 0.28 |
| F/V Two Brothers | 12 | 2025-06-27 04:40 | Engine start | 8.8 | 0.75 |
| F/V Gladys Marie | 24 | 2025-06-30 04:26 | Generator transfer | 0 | 0.79 |
| F/V Two Brothers | 12 | 2025-06-30 20:30 | Hydraulic pump start | 8.2 | 0.64 |
| F/V Westward Star | 24 | 2025-07-03 01:16 | Generator transfer | 0 | 0.44 |
| F/V Westward Star | 24 | 2025-07-03 07:14 | Bow thruster | 14.8 | 0.11 |
| F/V Northern Tern | 12 | 2025-07-03 18:32 | Anchor winch | 7.7 | 0.83 |
| F/V Northern Tern | 12 | 2025-07-04 05:10 | Hydraulic pump start | 9.5 | 0.57 |
| F/V Northern Tern | 12 | 2025-07-05 09:42 | Engine start | 9.6 | 0.22 |
| F/V Northern Tern | 12 | 2025-07-08 21:03 | Engine start | 9.3 | 0.48 |
| F/V Northern Tern | 12 | 2025-07-09 17:20 | Hydraulic pump start | 9.3 | 0.27 |
| F/V Northern Tern | 12 | 2025-07-10 12:46 | Engine start | 8 | 0.16 |
| F/V Northern Tern | 12 | 2025-07-11 04:31 | Engine start | 9 | 0.94 |
| F/V Kari Lynne | 12 | 2025-07-16 12:53 | Engine start | 8.1 | 0.87 |
| F/V Kari Lynne | 12 | 2025-07-21 09:10 | Hydraulic pump start | 7.7 | 0.82 |
| F/V Sea Pilgrim | 12 | 2025-07-23 17:52 | Engine start | 6.8 | 1.24 |
| F/V Pacific Harrier | 24 | 2025-07-25 12:13 | Generator transfer | 0 | 0.91 |
| F/V Kari Lynne | 12 | 2025-07-25 21:33 | Engine start | 8.7 | 0.22 |
| F/V Kari Lynne | 12 | 2025-07-28 13:24 | Engine start | 8.9 | 0.77 |
| F/V Pacific Harrier | 24 | 2025-07-29 15:19 | Hydraulic pump start | 14.3 | 0.37 |
| F/V Pacific Harrier | 24 | 2025-07-30 07:24 | Bow thruster | 16.8 | 0.14 |
| F/V Sea Pilgrim | 12 | 2025-07-30 19:37 | Anchor winch | 7.9 | 0.77 |

… (36 more rows in the original file)
