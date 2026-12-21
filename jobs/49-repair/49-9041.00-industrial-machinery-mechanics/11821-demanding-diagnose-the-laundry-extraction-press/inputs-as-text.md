# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brandtner\_PMX40\_manual\_extract.pdf

[Open the file](inputs/Brandtner_PMX40_manual_extract.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
BRANDTNER Waeschereimaschinen   PMX 40 / operating and service instructions   BA-PMX40-en-07
extract p. 1
PMX 40 Extraction Press
Operating and service instructions (extract for customer file: sections 2, 5, 6, 7, 8, 11)
Machine no.
PMX40-0417
Year
2014
Customer
Longfellow Linen, Minneapolis MN
Control
PMC-3 with operator panel
Document
BA-PMX40-en-07, 03/2014
2 Technical data
Item
Value
Cake, dry weight
50 kg (max. 60 kg)
Membrane diameter
1000 mm
Membrane pressure at 250 bar hydraulic
40 bar
Membrane pressure, max. permissible in continuous operation
43 bar
Main cylinder CYL1, bore
400 mm
Hydraulic working pressure, max. permissible
270 bar
Main pump P1
axial piston, variable, with pressure compensator; 56 cm3/rev
Main motor
45 kW, 460 V 60 Hz, 1770 rpm, with power measurement in
the soft starter
Oil
ISO VG 46, 700 L, required cleanliness ISO 4406 18/16/13 or
better
Oil temperature, normal operation
40 ... 50 C
Oil cooler HX1
shell and tube, copper tube bundle, thermostatic water valve
Supply voltage, control
24 V DC
Shock loads and residual pressure: before any work on the hydraulic system switch off and lock the main switch,
set the ram on the safety props and release the pressure in CYL1 by hand at V5. Check at M1.

--- page 2 of 5 ---
BRANDTNER Waeschereimaschinen   PMX 40 / operating and service instructions   BA-PMX40-en-07
extract p. 2
5 Hydraulic diagram
TK2 overhead tank (prefill oil)
PV1 prefill valve
pilot-opened (Y6)
X pilot
CYL1
400 mm bore
ram + piston seal
A
B
membrane / basket
PT1
G1
M1
4-20 mA
panel gauge
test point
V5 decompression valve
2/2 seat valve, Y5, NC
orifice 2.0 mm
T2
CV1
check valve
Y1
Y2
DV1
4/3 directional
valve
A
B
ram-up line
P1
PC compensator
45 kW
M
case drain
RV1 pressure relief
T1
HX1
oil cooler, city water
F1
return filter 10 um, bypass 3 bar
TK1  700 L  ISO VG 46
Solenoids
Y1  press (P to A)
Y2  ram up (P to B)
Y5  decompression valve V5
Y6  pilot, prefill valve PV1
DV1 centre position: P to T, A and B closed
Drg. 40-7712-03  Rev. c

--- page 3 of 5 ---
BRANDTNER Waeschereimaschinen   PMX 40 / operating and service instructions   BA-PMX40-en-07
extract p. 3
6 Function of the press
The cycle starts when the cake has been taken over from the washer tunnel and the basket is closed.
6.1 Approach
The ram falls by its own weight. PV1 is open and CYL1 fills from the overhead tank TK2. Messages B7 and cake
height are evaluated in this step.
6.2 Pressing
At contact with the cake PV1 closes. DV1 goes to position P-A (Y1) and P1 delivers through CV1 into CYL1. The
time t_press starts. The step ends when PT1 has reached the pressing pressure of the program less the tolerance
P-021. If this is not the case after the time P-022, message E-214 is given and the control goes on to 6.3 with the
pressure present.
6.3 Holding
DV1 goes to the centre position. The pump circulates without pressure, the pressure in CYL1 is closed in. When
PT1 has fallen to the pressing pressure less the band P-023 the pump is loaded again (top-up) until 6.2 is fulfilled
or for the time P-024 at most. No top-up takes place in the last second. The number of top-ups is stored with the
cycle. Some top-ups are normal because the cake goes on giving water.
6.4 Decompression
Y5 opens V5 and the oil in CYL1 is released through the orifice. When PT1 shows less than P-031, or after the
time P-032 at the latest, the control opens PV1 (Y6). In the second case message E-219 is given.
6.5 Ram up
DV1 goes to position P-B (Y2). The oil from the A side flows through PV1 to TK2. Y5 closes. At B7 the cake is
discharged to the shuttle.
6.6 Data recorded per cycle
Field
Meaning
t_press_s
time of step 6.2
p_max_bar / p_end_bar
PT1, highest value of the cycle / value at end of holding
topups
number of top-ups in step 6.3
decomp_s
time of step 6.4
resid_pct
residual moisture from discharge scale: (pressed weight - dry weight) / dry weight
rinse_C
water temperature in last rinse compartment
oil_C
oil temperature TK1 at start of cycle

--- page 4 of 5 ---
BRANDTNER Waeschereimaschinen   PMX 40 / operating and service instructions   BA-PMX40-en-07
extract p. 4
7 Parameters, settings and messages
7.1 Pressing programs (P-010 group, level: supervisor)
Program
Pressing pressure
Holding time
1 Terry
250 bar
50 s
2 Flat cotton
250 bar
40 s
3 Polycotton
180 bar
35 s
4 Gown / blanket
180 bar
40 s
5 Microfibre
120 bar
30 s
7.2 Other parameters
No.
Parameter
Value
Level
P-021
Tolerance pressing pressure reached
2 bar
service
P-022
Time limit pressing
25 s
service
P-023
Top-up band
12 bar
service
P-024
Top-up time limit
6 s
service
P-031
End of decompression
15 bar
service
P-032
Time limit decompression
4.0 s
service
P-041
PT1 upper range value (at 20 mA)
350 bar
service
P-042
PT1 lower range value (at 4 mA)
0 bar
service
P-051 / P-052
Oil temperature warning / stop
60 / 66 C
service
P-060
Clock
set by hand
supervisor
7.3 Hydraulic settings
Element
Setting
Remark
PC, compensator of P1
265 bar
adjusting screw, clockwise = higher, about 45 bar per
turn. Locknut.
RV1, pressure relief valve
280 bar, start of opening
lead seal
F1, differential pressure switch
2 bar
bypass opens at 3 bar

--- page 5 of 5 ---
BRANDTNER Waeschereimaschinen   PMX 40 / operating and service instructions   BA-PMX40-en-07
extract p. 5
7.4 Messages (extract)
Code
Text
Reaction
Possible cause
E-118
Transfer not ready
waits
washer, chute
E-203
PT1 signal below 3.6 mA
press stops
wire break, plug, transducer
E-207
Ram upper position not seen
waits
B7 dirty or out of adjustment
E-214
Pressing pressure not reached in
time
message, acknowledge
pump, compensator, relief valve, valves
DV1 / CV1 / V5 / PV1, cylinder seal, lack
of oil, pressure measurement
E-219
Decompression time exceeded
message
V5, orifice, coil Y5
E-226
Return filter differential pressure
message
oil cold, element dirty
E-231 / E-232
Oil temperature high / too high
message / press stops
cooler, water quantity, internal losses
E-302
Shuttle conveyor not in position
waits
E-305
Discharge door limit switch
waits
E-311
Cake height out of range
waits
loading
E-410
Light curtain interrupted
stop
8 Tests
8.1 Holding test
Insert test block 40-9010 in the basket. Oil 45 ... 50 C. In the service menu select HOLD TEST and run up to 200
bar. The control closes the pressure in and does not top up. Permissible pressure drop: 10 bar in 60 s.
8.2 Leakage oil of the main pump P1
Measure at the case drain, pump loaded, oil 50 C. Exchange the pump when the leakage oil is above the value in
the table. Interpolate between values.
Pressure at pump, bar
100
150
200
250
280
300
Max. leakage oil, L/min
2.2
3.2
4.3
5.4
6.1
6.5
8.3 Pressure settings
Settings of PC and RV1 are checked with a test gauge class 0.6 at M1 with test block inserted.
11 Parts and intervals, hydraulic (extract)
Pos.
Designation
Order no.
Check / replace
P1
Axial piston pump 56 cm3
40-2201
leakage oil yearly
RV1
Relief valve cartridge
40-2230
check yearly
CV1
Check valve NG16
40-2241
V5
Decompression valve, seat type, with coil Y5 and
orifice
40-2256
clean when required
PV1
Prefill valve NG100
40-2270
PT1
Pressure transducer 4-20 mA, G1/4
KTX-41-350-A2
check yearly
G1
Panel gauge 0-400 bar, glycerine
40-2290
F1
Filter element 10 um
40-2318
1000 h
CYL1
Seal set, ram and piston
40-2105
when required
Membrane
40-1001
visual check monthly
```

## Longfellow\_shift\_book\_and\_readings.xlsx

[Open the file](inputs/Longfellow_shift_book_and_readings.xlsx) · Excel workbook, 13 KB

**Sheet: Shift book**

| Longfellow Linen - Tunnel &amp; press shift book (typed up from the paper book, NB office) |   |   |   |
|---|---|---|---|
| Date | Time | By | Entry |
| 2026-09-28 | 13:05 | SW | Good day. 2 sheets stuck on ironer 1 feed, cleared. |
| 2026-09-28 | 18:55 | WS | Press fine. Shuttle had to be jogged twice. |
| 2026-09-29 | 12:50 | SW | Ran clinic gowns most of morning. B7 ram-up switch message x2, wiped it off, ok. |
| 2026-09-30 | 18:40 | WS | Light curtain tripping, cart parked too close. Moved cart. |
| 2026-10-01 | 12:45 | SW | Softener salt delivered. Washer chute not ready a few times, Sven looked at it. |
| 2026-10-02 | 10:30 | SD | Greased shuttle bearings. Box from Minnehaha came (filter element for the press). On my bench. |
| 2026-10-03 | 11:50 | SW | Short Saturday. All caught up. |
| 2026-10-05 | 13:00 | SW | Lots of towels today. Filter light on the press comes on at 5 am and goes out by itself once she warms up, same as always. |
| 2026-10-05 | 18:50 | WS | Quiet. Dryer 3 lint door gasket loose. |
| 2026-10-06 | 13:10 | SD | Saved a press trend for the insurance guy, he wanted to see one. Nothing wrong with it. |
| 2026-10-07 | 18:45 | WS | Cake height message on mop loads. Reweighed, ok. |
| 2026-10-08 | 12:40 | SW | Big towel day. No trouble. |
| 2026-10-09 | 12:55 | SW | Discharge door switch again. Sven bent the bracket back. |
| 2026-10-12 | 18:35 | WS | Filter light came on after supper, not at startup. Pushed reset, went out. |
| 2026-10-13 | 12:50 | SW | Filter light at half past six, reset. |
| 2026-10-14 | 12:50 | NM | Dryer 2 belt replaced, back on line 11:00. |
| 2026-10-15 | 18:40 | WS | Filter light mid afternoon. Reset. |
| 2026-10-16 | 12:45 | SW | All good. Boiler guy here for annual. |
| 2026-10-19 | 13:00 | SW | New one on the screen, decompression time exceeded. Reset and it went on. |
| 2026-10-19 | 18:50 | WS | Same message 4 times. Doesn't stop the press. |
| 2026-10-20 | 18:45 | WS | Ram lets go with a bang now and then when it starts up. Makes you jump. |
| 2026-10-22 | 13:05 | SW | Bang on the ram twice this shift, Wayne had it too. Not every load. Can't see a pattern, towels, sheets, anything. |
| 2026-10-22 | 14:20 | SD | Tightened press frame anchor bolts thinking that was the bang. Did not help. |
| 2026-10-23 | 12:40 | SW | Filter light is most days now. We just hit reset. |
| 2026-10-26 | 13:10 | NM | Towels taking a bit longer in the dryers than last month. Checked burner on dryer 1, fine. |
| 2026-10-27 | 18:50 | WS | Press pump kicks in over and over while it is squeezing on some loads. Next load normal. |
| 2026-10-29 | 13:00 | SW | Same as Wayne. You can hear it load, load, load. Then 3 or 4 good ones. |
| 2026-10-30 | 12:45 | SW | Halloween candy in the break room. Press ok. |
| 2026-11-02 | 13:05 | SW | Clocks went back. Nobody likes it. Press ok, 1 bang. |
| 2026-11-03 | 18:40 | WS | Short on carts. |
| 2026-11-04 | 12:50 | NM | Dryer times creeping up again. Polycotton too, not only towels. |
| 2026-11-06 | 13:00 | SW | Bang x5 this morning. Told Sven. |
| 2026-11-07 | 11:45 | SD | Looked the ram over with a light. No oil on the rod, no oil on the floor, guide shoes ok. Will watch it. |
| 2026-11-09 | 12:55 | SW | First loads from the Nordhaven hotel. Heavy towels, lots of them. |
| 2026-11-09 | 18:50 | WS | Hotel towels going through. Press handled it. |
| 2026-11-10 | 10:20 | SD | 9:14 press down, pressure sensor signal lost 4 times. Wire broken right at the plug, no good. Fitted the spare from the crib, KTX-41-400-A2, same plug same thread. Reads 0.0 with the ram up. Running 10:06. |
| 2026-11-10 | 11:20 | SW | Pressing pressure not reached on every sheet load since 10:50. Stops at 232, never moves off it. The gown and poly loads are fine. |
| 2026-11-10 | 12:45 | SD | Ran pump adjusting screw in 3/4 turn, locked it. Now she gets to 248 and goes. Did not touch the relief, seal is still on it. |
| 2026-11-10 | 18:50 | WS | Better but still got pressure not reached 14 or 15 times. Have to press ack every time. |
| 2026-11-11 | 12:40 | SW | Hotel towels all morning. Pressure not reached on more of them as the day goes. |
| 2026-11-11 | 18:45 | WS | Very bad tonight. Oil temp warning 3 o'clock, never saw that one before. Squealing at the end of the squeeze on towels. |
| 2026-11-12 | 12:50 | SW | First 2 hours no trouble then it starts. Same as yesterday. |
| 2026-11-13 | 13:00 | SW | It is the towels and sheets. Poly and gowns never do it. I think the hotel stuff is too heavy. |
| 2026-11-13 | 13:40 | SD | Told Nadia we are either overloading it or the pump is going. 12 yrs old. |
| 2026-11-14 | 11:50 | SW | Same story on the sheets and the hotel towels. 40 times before noon. |
| 2026-11-16 | 18:50 | WS | Oil warning again end of shift. |
| 2026-11-17 | 12:55 | SW | Squeal you can hear from the folding tables. |
| 2026-11-18 | 13:00 | NM | Switched softener drum. Dryers still long. Average is up a good 2 minutes since September. |
| 2026-11-18 | 18:40 | WS | Good night for once. Not many heavies after 2. |
| 2026-11-19 | 14:50 | SW | Saved a trend like Sven asked, hotel towels, pressure not reached. Cooler pipes are ice cold on the water side and the tank is still hot. |
| 2026-11-20 | 18:50 | WS | Press shut itself off 6:18 oil too hot. Half hour wait. |
| 2026-11-21 | 11:40 | SD | Cleaned cooler strainer. Was not bad. Water valve opens all the way. |
| 2026-11-23 | 13:00 | SW | Same. Filter light, bangs, pressure not reached. You name it. |
| 2026-11-24 | 18:45 | WS | Pressure not reached about 30 on my shift. |
| 2026-11-25 | 12:50 | SW | Big day before the holiday. Got it all out. |
| 2026-11-27 | 18:40 | WS | Oil warning. Let it idle over break and it settled. |
| 2026-11-28 | 11:50 | SD | Cleaned up my bench finally, filter box and the old sensor are up on the shelf. Called Shoreham Fluid Power, coming Wednesday. |
| 2026-11-30 | 13:00 | SW | Better morning. Mostly clinic work. |

… (10 more rows in the original file)

**Sheet: Daily readings**

| Daily readings - utilities and press |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Date | City water in C | Reclaim tank C (10 am) | Boiler psi | Press oil level | F1 light at start | F1 light warm | Loads pressed | Avg dryer min per load | Heat reclaim | Initial |
| 2026-09-28 | 18.3 | 27 | 104 | 3/4 | on | - | 165 | 22.6 | normal | SW |
| 2026-09-29 | 17 | 26.8 | 102 | ok | on | - | 158 | 23.7 | normal | SW |
| 2026-09-30 | 16.9 | 26.5 | 102 | ok | on | - | 163 | 24.2 | normal | SW |
| 2026-10-01 | 17 | 26.9 | 103 | ok | on | - | 161 | 22.3 | normal | SD |
| 2026-10-02 | 16.7 | 26.1 | 103 | ok | on | - | 165 | 20.8 | normal | SW |
| 2026-10-03 | 16.5 | 26.5 | 102 | ok | on | - | 85 | 21.6 | normal | SD |
| 2026-10-05 | 17 | 26.5 | 105 | ok | on | - | 162 | 23.6 | normal | SW |
| 2026-10-06 | 16 | 25.9 | 105 | ok | on | - | 161 | 19.6 | normal | SW |
| 2026-10-07 | 16.2 | 25.8 | 106 | ok | on | - | 164 | 22 | normal | SW |
| 2026-10-08 | 16.1 | 25.4 | 105 | 3/4 | on | - | 161 | 24.2 | normal | SW |
| 2026-10-09 | 15.4 | 25.1 | 99 | 3/4 | on | - | 163 | 20.8 | normal | SW |
| 2026-10-10 | 15.8 | 25.1 | 105 | ok | on | - | 76 | 19.5 | normal | SD |
| 2026-10-12 | 15.2 | 25 | 99 | ok | on | on | 158 | 22.8 | normal | SW |
| 2026-10-13 | 14.2 | 23.3 | 104 | 3/4 | on | on | 160 | 22.3 | normal | SD |
| 2026-10-14 | 14.6 | 24.1 | 100 | ok | on | - | 161 | 24.8 | normal | SW |
| 2026-10-15 | 14.2 | 23.8 | 102 | 3/4 | on | on | 162 | 20.3 | normal | SW |
| 2026-10-16 | 13.9 | 23 | 102 | 3/4 | on | - | 165 | 23.1 | normal | SW |
| 2026-10-17 | 13.5 | 22.7 | 103 | ok | on | on | 82 | 23.5 | normal | SW |
| 2026-10-19 | 13.2 | 22.7 | 104 | ok | on | - | 166 | 24.5 | normal | SW |
| 2026-10-20 | 12.6 | 22.2 | 105 | ok | on | on | 156 | 24.2 | normal | SW |
| 2026-10-21 | 12.8 | 22.7 | 99 | ok | on | on | 160 | 22.9 | normal | SW |
| 2026-10-22 | 11.8 | 21.9 | 106 | ok | on | on | 160 | 22.9 | normal | SD |
| 2026-10-23 | 12.3 | 22 | 105 | 3/4 | on | on | 163 | 22.2 | normal | SW |
| 2026-10-24 | 12.6 | 22.7 | 105 | ok | on | on | 83 | 19.8 | normal | SW |
| 2026-10-26 | 11.4 | 20.8 | 107 | ok | on | on | 165 | 25.2 | normal | SW |
| 2026-10-27 | 11.4 | 20.7 | 102 | ok | on | on | 161 | 25 | normal | SW |
| 2026-10-28 | 11.5 | 21 | 101 | ok | on | on | 167 | 21.7 | normal | SD |
| 2026-10-29 | 11.8 | 21.5 | 104 | ok | on | on | 158 | 22.8 | normal | SD |
| 2026-10-30 | 11.3 | 20.8 | 104 | ok | on | on | 158 | 24.3 | normal | SW |
| 2026-10-31 | 12.2 | 22.1 | 103 | ok | on | on | 82 | 23.1 | normal | SW |
| 2026-11-02 | 11 | 21 | 99 | ok | on | on | 166 | 25.1 | normal | SW |
| 2026-11-03 | 11.4 | 21.2 | 106 | ok | on | on | 156 | 21.1 | normal | SW |
| 2026-11-04 | 11.6 | 21.1 | 105 | ok | on | on | 166 | 23.6 | normal | SW |
| 2026-11-05 | 11.7 | 21.1 | 103 | ok | on | on | 159 | 25 | normal | SW |
| 2026-11-06 | 10.9 | 20.7 | 103 | 3/4 | on | - | 160 | 21.3 | normal | SW |
| 2026-11-07 | 10.7 | 20.1 | 102 | ok | on | on | 82 | 24.4 | normal | SW |
| 2026-11-09 | 9.7 | 19.2 | 105 | ok | on | on | 163 | 26.1 | normal | SW |
| 2026-11-10 | 8.9 | 18.1 | 105 | 3/4 | on | on | 143 | 23.6 | normal | SD |
| 2026-11-11 | 8.8 | 18.7 | 103 | ok | on | on | 160 | 24.1 | normal | SW |
| 2026-11-12 | 8.8 | 18.4 | 103 | ok | on | on | 159 | 24.9 | normal | SW |
| 2026-11-13 | 7.9 | 16.9 | 103 | ok | on | on | 164 | 24.6 | normal | SW |
| 2026-11-14 | 7.6 | 17.5 | 103 | 3/4 | on | on | 84 | 25.7 | normal | SW |
| 2026-11-16 | 8.1 | 17.2 | 103 | 3/4 | on | on | 158 | 24.9 | normal | SW |
| 2026-11-17 | 8 | 17.3 | 105 | 3/4 | on | on | 158 | 23.5 | normal | SW |
| 2026-11-18 | 7.2 | 16.8 | 102 | 3/4 | on | on | 159 | 23 | normal | SW |
| 2026-11-19 | 7.7 | 17.3 | 108 | ok | on | on | 154 | 28.1 | normal | SD |
| 2026-11-20 | 7.1 | 16.6 | 108 | ok | - | on | 158 | 26.5 | normal | SW |
| 2026-11-21 | 6.8 | 15.9 | 107 | 3/4 | on | on | 79 | 22.6 | normal | SD |
| 2026-11-23 | 6.3 | 15.7 | 105 | ok | on | on | 158 | 25.6 | normal | SW |
| 2026-11-24 | 5.8 | 15.4 | 105 | 3/4 | on | on | 161 | 25.5 | normal | SW |
| 2026-11-25 | 5.5 | 15.4 | 104 | 3/4 | on | on | 161 | 26.9 | normal | SD |
| 2026-11-27 | 5 | 14.6 | 103 | ok | on | on | 161 | 25.2 | normal | SW |
| 2026-11-28 | 5.2 | 15.2 | 102 | ok | on | on | 83 | 25.5 | normal | SW |
| 2026-11-30 | 5.2 | 14.4 | 102 | ok | on | on | 163 | 23.9 | normal | SW |
| 2026-12-01 | 5.8 | 15.2 | 105 | ok | on | on | 161 | 25.9 | normal | SW |
| 2026-12-02 | 5.3 | 14.6 | 101 | 3/4 | - | on | 164 | 23.2 | normal | SD |
| 2026-12-03 | 4.6 | 14.1 | 105 | 3/4 | on | on | 160 | 24.9 | normal | SW |
| 2026-12-04 | 4.3 | 13.6 | 101 | 3/4 | - | on | 155 | 27 | normal | SD |

… (4 more rows in the original file)

## Minnehaha\_annual\_inspection\_2026-09-14.pdf

[Open the file](inputs/Minnehaha_annual_inspection_2026-09-14.pdf) · PDF, 4 KB

```
Job 26-0877   PMX40-0417
Page 1
Minnehaha Laundry Machinery Co.
Minneapolis, MN   |   Annual press inspection   |   Job 26-0877
Customer
Longfellow Linen
Date
Mon 9/14/2026
Machine
Brandtner PMX 40, no. PMX40-0417
Hour meter
31,480
Technician
K. Brooks
Present
S. Dubois
Pressure measurement, test gauge TG-03 (0-400 bar, cl. 0.6, cal. 2/2026) at M1, test block in
Test gauge, bar
0
100
180
250
Panel (PT1), bar
0.0
99.7
180.3
249.8
G1 panel gauge, bar
0
100
180
250
Settings and leakage
Check
Found
Left
Remark
PC compensator, dead-headed
265
265
RV1 starts to open
280
280
PC run up for the check, then put back. New
lead seal.
Holding test 200 bar, 60 s, oil 47 C
drop 3.6 bar
-
ok
P1 leakage oil at 250 bar, oil 50 C
4.7 L/min
-
limit 5.4, ok
Decompression from 250 bar
2.3 s
-
ok
Ram, rod, guide shoes
dry, no scoring
-
ok
Membrane
no cracks or
bulging
-
ok
Trend saved, terry, normal load
-
-
in panel memory 10:42
Surface temperatures, IR, after 1 h of production (C)
Tank TK1
RV1 body
T1 line
T2 line at V5
PV1 neck
Case drain
CYL1 barrel
46
46
47
47
44
53
42
Oil and filter
Oil sample
taken from TK1, sent to Prairie Fluid Laboratory
F1 element
1,000 h reached. Not changed, none on the truck. Will mail one, customer to fit.
Oil level
ok
HX1
water side clean
Press in good order. Residual moisture on three terry loads 52.3 / 52.8 / 52.0 %, last rinse 28 C.
K. Brooks
```

## PMX40\_cycle\_log\_20260928-20261209.csv

[Open the file](inputs/PMX40_cycle_log_20260928-20261209.csv) · CSV table, 834 KB

| cycle\_no | plc\_time | prog | prog\_name | cust | dry\_kg | rinse\_C | oil\_C | SP\_bar | t\_press\_s | p\_max\_bar | p\_end\_bar | topups | hold\_s | decomp\_s | resid\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48212 | 2026-09-28 05:05:18 | 3 | POLYCOTTON | NBC | 53.0 | 22.9 | 23.1 | 180 | 7.5 | 178.2 | 168.1 | 2 | 35 | 1.9 | 39.8 |
| 48213 | 2026-09-28 05:09:53 | 3 | POLYCOTTON | NBC | 51.7 | 22.4 | 24.0 | 180 | 7.5 | 178.1 | 168.3 | 2 | 35 | 2.1 | 39.6 |
| 48214 | 2026-09-28 05:15:18 | 3 | POLYCOTTON | NBC | 50.5 | 24.3 | 24.8 | 180 | 7.2 | 178.2 | 169.9 | 2 | 35 | 2.1 | 38.1 |
| 48215 | 2026-09-28 05:20:24 | 3 | POLYCOTTON | NBC | 47.9 | 25.0 | 25.2 | 180 | 6.9 | 178.6 | 169.1 | 2 | 35 | 2.0 | 38.5 |
| 48216 | 2026-09-28 05:25:22 | 3 | POLYCOTTON | NBC | 50.1 | 23.7 | 25.8 | 180 | 7.3 | 178.5 | 169.2 | 2 | 35 | 1.9 | 39.2 |
| 48217 | 2026-09-28 05:30:43 | 3 | POLYCOTTON | NBC | 49.1 | 25.3 | 27.5 | 180 | 7.4 | 178.6 | 168.9 | 2 | 35 | 1.9 | 38.2 |
| 48218 | 2026-09-28 05:35:24 | 3 | POLYCOTTON | NBC | 54.4 | 26.2 | 27.7 | 180 | 7.7 | 178.2 | 169.4 | 2 | 35 | 2.0 | 38.1 |
| 48219 | 2026-09-28 05:40:44 | 3 | POLYCOTTON | NBC | 48.8 | 26.7 | 28.7 | 180 | 7.3 | 178.4 | 168.7 | 2 | 35 | 1.9 | 37.8 |
| 48220 | 2026-09-28 05:45:04 | 3 | POLYCOTTON | NBC | 51.2 | 26.3 | 29.5 | 180 | 7.5 | 178.5 | 169.3 | 2 | 35 | 1.9 | 37.6 |
| 48221 | 2026-09-28 05:49:46 | 2 | FLAT COTTON | RVI | 50.5 | 27.0 | 30.1 | 250 | 9.5 | 248.4 | 238.5 | 2 | 40 | 2.4 | 48.1 |
| 48222 | 2026-09-28 05:55:12 | 2 | FLAT COTTON | RVI | 49.9 | 27.2 | 30.6 | 250 | 9.6 | 248.1 | 239.3 | 2 | 40 | 2.3 | 47.6 |
| 48223 | 2026-09-28 05:59:50 | 2 | FLAT COTTON | RVI | 50.7 | 26.0 | 31.5 | 250 | 9.5 | 248.4 | 238.2 | 2 | 40 | 2.3 | 48.4 |
| 48224 | 2026-09-28 06:04:24 | 4 | GOWN/BLANKET | FVC | 49.9 | 26.3 | 32.4 | 180 | 7.9 | 178.3 | 168.7 | 2 | 40 | 1.9 | 43.5 |
| 48225 | 2026-09-28 06:09:45 | 4 | GOWN/BLANKET | FVC | 50.0 | 26.5 | 32.8 | 180 | 8.1 | 178.7 | 171.0 | 3 | 40 | 1.9 | 43.1 |
| 48226 | 2026-09-28 06:15:15 | 4 | GOWN/BLANKET | FVC | 49.2 | 27.5 | 33.9 | 180 | 7.8 | 178.4 | 168.3 | 2 | 40 | 1.9 | 42.6 |
| 48227 | 2026-09-28 06:19:32 | 1 | TERRY | SPA | 50.5 | 26.4 | 34.3 | 250 | 10.8 | 248.1 | 240.9 | 4 | 50 | 2.3 | 52.2 |
| 48228 | 2026-09-28 06:24:35 | 1 | TERRY | SPA | 51.4 | 27.1 | 35.4 | 250 | 11.1 | 248.5 | 239.8 | 3 | 50 | 2.4 | 53.0 |
| 48229 | 2026-09-28 06:29:42 | 1 | TERRY | SPA | 50.8 | 26.9 | 35.8 | 250 | 11.0 | 248.4 | 239.0 | 4 | 50 | 2.3 | 53.0 |
| 48230 | 2026-09-28 06:34:57 | 1 | TERRY | SPA | 49.0 | 27.6 | 36.3 | 250 | 10.4 | 248.2 | 238.8 | 3 | 50 | 2.3 | 51.5 |
| 48231 | 2026-09-28 06:40:09 | 1 | TERRY | SPA | 50.0 | 28.1 | 37.7 | 250 | 10.3 | 248.1 | 238.3 | 3 | 50 | 2.2 | 51.9 |
| 48232 | 2026-09-28 06:44:44 | 1 | TERRY | RVI | 51.8 | 27.3 | 38.0 | 250 | 10.7 | 248.4 | 240.0 | 4 | 50 | 2.3 | 52.8 |
| 48233 | 2026-09-28 06:49:31 | 1 | TERRY | RVI | 48.7 | 25.9 | 38.8 | 250 | 10.8 | 248.5 | 241.0 | 4 | 50 | 2.4 | 53.5 |
| 48234 | 2026-09-28 06:54:33 | 1 | TERRY | RVI | 50.4 | 27.0 | 38.7 | 250 | 11.0 | 248.4 | 238.4 | 3 | 50 | 2.3 | 52.3 |
| 48235 | 2026-09-28 06:59:24 | 1 | TERRY | RVI | 50.0 | 27.2 | 39.7 | 250 | 10.9 | 248.5 | 239.0 | 3 | 50 | 2.2 | 52.7 |
| 48236 | 2026-09-28 07:05:01 | 1 | TERRY | RVI | 52.0 | 26.9 | 40.3 | 250 | 11.0 | 248.6 | 241.3 | 4 | 50 | 2.2 | 52.6 |
| 48237 | 2026-09-28 07:10:19 | 1 | TERRY | RVI | 50.2 | 27.7 | 40.5 | 250 | 11.0 | 248.3 | 238.6 | 3 | 50 | 2.3 | 52.2 |
| 48238 | 2026-09-28 07:14:52 | 1 | TERRY | RVI | 48.7 | 26.9 | 41.0 | 250 | 10.7 | 248.1 | 238.3 | 3 | 50 | 2.2 | 53.0 |
| 48239 | 2026-09-28 07:19:34 | 1 | TERRY | RVI | 48.4 | 27.1 | 42.5 | 250 | 10.4 | 248.0 | 241.2 | 4 | 50 | 2.4 | 52.9 |
| 48240 | 2026-09-28 07:24:32 | 1 | TERRY | RVI | 51.9 | 27.4 | 42.3 | 250 | 11.4 | 248.3 | 240.8 | 4 | 50 | 2.4 | 53.1 |
| 48241 | 2026-09-28 07:29:53 | 2 | FLAT COTTON | NBC | 49.3 | 28.1 | 42.9 | 250 | 9.7 | 248.6 | 238.6 | 2 | 40 | 2.3 | 47.6 |
| 48242 | 2026-09-28 07:35:40 | 2 | FLAT COTTON | NBC | 49.9 | 27.8 | 43.5 | 250 | 9.5 | 248.2 | 238.7 | 2 | 40 | 2.2 | 49.6 |
| 48243 | 2026-09-28 07:40:15 | 2 | FLAT COTTON | NBC | 49.7 | 27.7 | 43.4 | 250 | 9.8 | 248.6 | 238.8 | 2 | 40 | 2.3 | 48.4 |
| 48244 | 2026-09-28 07:45:27 | 5 | MICROFIBRE | CTR | 50.9 | 28.0 | 43.9 | 120 | 5.0 | 118.4 | 109.4 | 2 | 30 | 1.5 | 30.5 |
| 48245 | 2026-09-28 07:50:20 | 5 | MICROFIBRE | CTR | 48.7 | 28.1 | 44.2 | 120 | 4.8 | 118.2 | 110.2 | 2 | 30 | 1.6 | 31.1 |
| 48246 | 2026-09-28 07:55:27 | 5 | MICROFIBRE | CTR | 47.7 | 27.5 | 44.6 | 120 | 4.7 | 118.2 | 109.6 | 2 | 30 | 1.6 | 31.1 |
| 48247 | 2026-09-28 08:00:42 | 4 | GOWN/BLANKET | NBC | 51.8 | 27.6 | 44.8 | 180 | 8.6 | 178.5 | 169.4 | 3 | 40 | 1.8 | 42.1 |
| 48248 | 2026-09-28 08:05:30 | 4 | GOWN/BLANKET | NBC | 48.3 | 27.9 | 44.8 | 180 | 7.9 | 178.2 | 168.4 | 2 | 40 | 1.9 | 42.7 |
| 48249 | 2026-09-28 08:10:27 | 4 | GOWN/BLANKET | NBC | 49.7 | 27.8 | 45.7 | 180 | 8.1 | 178.0 | 168.2 | 2 | 40 | 2.0 | 42.7 |
| 48250 | 2026-09-28 08:15:16 | 4 | GOWN/BLANKET | NBC | 49.0 | 27.2 | 45.1 | 180 | 8.0 | 178.3 | 169.3 | 2 | 40 | 2.0 | 44.4 |
| 48251 | 2026-09-28 08:20:19 | 4 | GOWN/BLANKET | NBC | 51.0 | 27.0 | 46.0 | 180 | 8.3 | 178.6 | 170.5 | 3 | 40 | 2.0 | 43.8 |
| 48252 | 2026-09-28 08:25:19 | 4 | GOWN/BLANKET | NBC | 52.1 | 27.3 | 45.8 | 180 | 8.3 | 178.3 | 168.5 | 2 | 40 | 2.0 | 43.8 |
| 48253 | 2026-09-28 08:29:37 | 4 | GOWN/BLANKET | NBC | 53.4 | 27.6 | 46.3 | 180 | 8.6 | 178.3 | 170.5 | 3 | 40 | 1.9 | 43.0 |
| 48254 | 2026-09-28 08:34:36 | 4 | GOWN/BLANKET | NBC | 49.7 | 27.6 | 46.3 | 180 | 8.1 | 178.1 | 168.3 | 2 | 40 | 1.9 | 44.2 |
| 48255 | 2026-09-28 08:39:28 | 4 | GOWN/BLANKET | NBC | 52.8 | 28.9 | 46.0 | 180 | 8.6 | 178.4 | 170.7 | 3 | 40 | 1.9 | 42.6 |
| 48256 | 2026-09-28 08:45:14 | 4 | GOWN/BLANKET | NBC | 49.5 | 27.4 | 46.4 | 180 | 7.9 | 178.3 | 168.4 | 2 | 40 | 2.1 | 42.7 |
| 48257 | 2026-09-28 08:50:19 | 4 | GOWN/BLANKET | NBC | 53.0 | 27.7 | 46.8 | 180 | 8.5 | 178.3 | 169.6 | 3 | 40 | 1.9 | 43.2 |
| 48258 | 2026-09-28 08:55:47 | 2 | FLAT COTTON | NBC | 48.9 | 27.4 | 46.9 | 250 | 9.2 | 248.3 | 239.1 | 2 | 40 | 2.4 | 49.1 |
| 48259 | 2026-09-28 09:01:34 | 2 | FLAT COTTON | NBC | 51.5 | 27.9 | 47.0 | 250 | 9.6 | 248.4 | 241.2 | 3 | 40 | 2.4 | 48.6 |
| 48260 | 2026-09-28 09:06:15 | 2 | FLAT COTTON | NBC | 43.9 | 27.4 | 47.0 | 250 | 8.6 | 248.3 | 238.4 | 2 | 40 | 2.3 | 50.1 |
| 48261 | 2026-09-28 09:11:52 | 2 | FLAT COTTON | NBC | 49.9 | 27.7 | 46.7 | 250 | 9.4 | 248.2 | 240.8 | 3 | 40 | 2.4 | 48.2 |
| 48262 | 2026-09-28 09:16:18 | 2 | FLAT COTTON | NBC | 51.5 | 28.0 | 47.0 | 250 | 10.0 | 248.2 | 240.3 | 3 | 40 | 2.2 | 47.7 |
| 48263 | 2026-09-28 09:20:57 | 2 | FLAT COTTON | NBC | 50.5 | 27.7 | 47.3 | 250 | 9.3 | 248.2 | 238.3 | 2 | 40 | 2.4 | 47.0 |
| 48264 | 2026-09-28 09:26:16 | 1 | TERRY | RVI | 47.9 | 28.1 | 46.9 | 250 | 10.6 | 248.5 | 240.5 | 4 | 50 | 2.2 | 53.6 |
| 48265 | 2026-09-28 09:31:31 | 1 | TERRY | RVI | 50.8 | 27.2 | 47.4 | 250 | 11.2 | 248.3 | 237.9 | 3 | 50 | 2.3 | 52.3 |
| 48266 | 2026-09-28 09:36:08 | 1 | TERRY | RVI | 52.2 | 28.2 | 47.4 | 250 | 11.4 | 248.4 | 238.2 | 3 | 50 | 2.4 | 53.0 |
| 48267 | 2026-09-28 09:41:17 | 1 | TERRY | RVI | 52.4 | 27.4 | 47.6 | 250 | 11.1 | 248.3 | 238.7 | 3 | 50 | 2.3 | 51.9 |
| 48268 | 2026-09-28 09:46:47 | 1 | TERRY | RVI | 51.3 | 26.9 | 47.4 | 250 | 11.0 | 248.3 | 239.0 | 3 | 50 | 2.5 | 54.0 |
| 48269 | 2026-09-28 09:51:46 | 1 | TERRY | RVI | 48.0 | 27.8 | 47.8 | 250 | 10.2 | 248.1 | 238.7 | 3 | 50 | 2.2 | 53.7 |
| 48270 | 2026-09-28 09:56:35 | 1 | TERRY | RVI | 49.2 | 27.7 | 47.7 | 250 | 10.4 | 248.5 | 239.9 | 4 | 50 | 2.2 | 52.0 |

… (9,100 more rows and more columns in the original file)

## PMX40\_message\_log\_20260928-20261209.csv

[Open the file](inputs/PMX40_message_log_20260928-20261209.csv) · CSV table, 388 KB

| plc\_time | code | message | state | cycle\_no |
|---|---|---|---|---|
| 2026-09-28 05:01:58 | E-226 | Return filter F1 differential pressure | ON | 48212 |
| 2026-09-28 05:42:28 | E-311 | Cake height out of range | ON | 48219 |
| 2026-09-28 05:42:53 | E-311 | Cake height out of range | OFF | 48219 |
| 2026-09-28 06:09:45 | E-226 | Return filter F1 differential pressure | OFF | 48225 |
| 2026-09-28 08:12:55 | E-302 | Shuttle conveyor not in position | ON | 48249 |
| 2026-09-28 08:13:16 | E-302 | Shuttle conveyor not in position | OFF | 48249 |
| 2026-09-28 10:19:11 | E-305 | Discharge door limit switch | ON | 48274 |
| 2026-09-28 10:19:51 | E-305 | Discharge door limit switch | OFF | 48274 |
| 2026-09-28 11:27:50 | E-311 | Cake height out of range | ON | 48288 |
| 2026-09-28 11:30:14 | E-311 | Cake height out of range | OFF | 48288 |
| 2026-09-28 11:52:50 | E-311 | Cake height out of range | ON | 48292 |
| 2026-09-28 11:53:16 | E-311 | Cake height out of range | OFF | 48292 |
| 2026-09-28 12:34:24 | E-410 | Light curtain interrupted | ON | 48300 |
| 2026-09-28 12:36:41 | E-410 | Light curtain interrupted | OFF | 48300 |
| 2026-09-28 12:46:23 | E-311 | Cake height out of range | ON | 48303 |
| 2026-09-28 12:47:33 | E-311 | Cake height out of range | OFF | 48303 |
| 2026-09-28 12:55:05 | E-311 | Cake height out of range | ON | 48304 |
| 2026-09-28 12:55:16 | E-311 | Cake height out of range | OFF | 48304 |
| 2026-09-28 14:16:46 | E-311 | Cake height out of range | ON | 48321 |
| 2026-09-28 14:17:10 | E-311 | Cake height out of range | OFF | 48321 |
| 2026-09-28 14:38:49 | E-118 | Transfer not ready - washer discharge chute | ON | 48326 |
| 2026-09-28 14:40:21 | E-118 | Transfer not ready - washer discharge chute | OFF | 48326 |
| 2026-09-28 16:21:48 | E-302 | Shuttle conveyor not in position | ON | 48346 |
| 2026-09-28 16:23:48 | E-302 | Shuttle conveyor not in position | OFF | 48346 |
| 2026-09-28 17:12:16 | E-118 | Transfer not ready - washer discharge chute | ON | 48357 |
| 2026-09-28 17:13:15 | E-207 | Ram upper position not seen (B7) | ON | 48357 |
| 2026-09-28 17:14:33 | E-207 | Ram upper position not seen (B7) | OFF | 48357 |
| 2026-09-28 17:14:40 | E-118 | Transfer not ready - washer discharge chute | OFF | 48357 |
| 2026-09-28 17:30:01 | E-302 | Shuttle conveyor not in position | ON | 48360 |
| 2026-09-28 17:31:58 | E-302 | Shuttle conveyor not in position | OFF | 48360 |
| 2026-09-28 18:03:36 | E-118 | Transfer not ready - washer discharge chute | ON | 48367 |
| 2026-09-28 18:03:50 | E-118 | Transfer not ready - washer discharge chute | OFF | 48367 |
| 2026-09-28 18:08:53 | E-302 | Shuttle conveyor not in position | ON | 48368 |
| 2026-09-28 18:10:54 | E-302 | Shuttle conveyor not in position | OFF | 48368 |
| 2026-09-29 05:03:21 | E-226 | Return filter F1 differential pressure | ON | 48377 |
| 2026-09-29 05:11:59 | E-302 | Shuttle conveyor not in position | ON | 48378 |
| 2026-09-29 05:12:43 | E-302 | Shuttle conveyor not in position | OFF | 48378 |
| 2026-09-29 05:26:51 | E-226 | Return filter F1 differential pressure | OFF | 48381 |
| 2026-09-29 05:35:35 | E-311 | Cake height out of range | ON | 48382 |
| 2026-09-29 05:37:58 | E-311 | Cake height out of range | OFF | 48382 |
| 2026-09-29 06:17:03 | E-302 | Shuttle conveyor not in position | ON | 48390 |
| 2026-09-29 06:19:16 | E-302 | Shuttle conveyor not in position | OFF | 48390 |
| 2026-09-29 06:25:28 | E-305 | Discharge door limit switch | ON | 48391 |
| 2026-09-29 06:27:14 | E-305 | Discharge door limit switch | OFF | 48391 |
| 2026-09-29 06:46:20 | E-311 | Cake height out of range | ON | 48396 |
| 2026-09-29 06:47:29 | E-311 | Cake height out of range | OFF | 48396 |
| 2026-09-29 08:40:22 | E-311 | Cake height out of range | ON | 48419 |
| 2026-09-29 08:41:08 | E-311 | Cake height out of range | OFF | 48419 |
| 2026-09-29 08:58:25 | E-311 | Cake height out of range | ON | 48423 |
| 2026-09-29 09:00:52 | E-311 | Cake height out of range | OFF | 48423 |
| 2026-09-29 09:29:08 | E-302 | Shuttle conveyor not in position | ON | 48429 |
| 2026-09-29 09:30:19 | E-302 | Shuttle conveyor not in position | OFF | 48429 |
| 2026-09-29 09:57:47 | E-118 | Transfer not ready - washer discharge chute | ON | 48435 |
| 2026-09-29 09:58:26 | E-118 | Transfer not ready - washer discharge chute | OFF | 48435 |
| 2026-09-29 11:42:21 | E-207 | Ram upper position not seen (B7) | ON | 48452 |
| 2026-09-29 11:43:33 | E-207 | Ram upper position not seen (B7) | OFF | 48452 |
| 2026-09-29 12:06:22 | E-410 | Light curtain interrupted | ON | 48454 |
| 2026-09-29 12:08:40 | E-410 | Light curtain interrupted | OFF | 48454 |
| 2026-09-29 12:11:41 | E-302 | Shuttle conveyor not in position | ON | 48455 |

… (5,558 more rows in the original file)

## PMX40\_trend\_captures.xlsx

[Open the file](inputs/PMX40_trend_captures.xlsx) · Excel workbook, 169 KB

**Sheet: Index**

| BRANDTNER PMX 40  trend memory export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Serial | PMX40-0417 |   | Channels 10/s | PT1 bar / ram stroke mm from contact / main motor kW / valve states |   |   |
| Sheet | PLC time | Cycle no | Program | Setpoint bar | Oil C | Saved by |
| TR-01 | 2026-09-14 10:42:16 | 45986 | 1 TERRY | 250 | 46.1 | Minnehaha (annual) |
| TR-02 | 2026-10-06 13:00:38 | 49363 | 3 POLYCOTTON | 180 | 48.5 | SD |
| TR-03 | 2026-11-10 12:07:43 | 53774 | 2 FLAT COTTON | 250 | 45.6 | SD |
| TR-04 | 2026-11-10 13:59:24 | 53790 | 2 FLAT COTTON | 250 | 47.8 | SD |
| TR-05 | 2026-11-19 14:35:11 | 54995 | 1 TERRY | 250 | 58.4 | SW |
| TR-06 | 2026-12-03 06:13:02 | 56504 | 1 TERRY | 250 | 32.8 | SW |
| TR-07 | 2026-12-08 15:28:14 | 57165 | 1 TERRY | 250 | 60.8 | WS |
| TR-08 | 2026-12-08 09:56:36 | 57103 | 3 POLYCOTTON | 180 | 50.5 | SW |
| TR-09 | 2026-12-06 11:12:40 | MAN | HOLD TEST | 200 | 47.9 | SD |
| TR-10 | 2026-12-06 11:19:05 | MAN | HOLD TEST | 200 | 47.6 | SD |

**Sheet: TR-01**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 9.9 | 0 | 6 | 1 | 0 |
| 0.1 | 23.2 | 0.5 | 8.4 | 1 | 0 |
| 0.2 | 27.6 | 1.6 | 8.6 | 1 | 0 |
| 0.3 | 29 | 2.8 | 10 | 1 | 0 |
| 0.4 | 29.6 | 4.1 | 9.6 | 1 | 0 |
| 0.5 | 29.6 | 5.4 | 9.2 | 1 | 0 |
| 0.6 | 29.8 | 6.7 | 9.7 | 1 | 0 |
| 0.7 | 29.9 | 7.9 | 9.9 | 1 | 0 |
| 0.8 | 30.3 | 9.2 | 9.5 | 1 | 0 |
| 0.9 | 30.3 | 10.6 | 9.8 | 1 | 0 |
| 1 | 30.6 | 11.9 | 10 | 1 | 0 |
| 1.1 | 30.7 | 13.1 | 9.7 | 1 | 0 |
| 1.2 | 31.2 | 14.4 | 9.9 | 1 | 0 |
| 1.3 | 31.6 | 15.7 | 10.5 | 1 | 0 |
| 1.4 | 31.9 | 17 | 9.8 | 1 | 0 |
| 1.5 | 32.2 | 18.2 | 9.8 | 1 | 0 |
| 1.6 | 32.9 | 19.5 | 10.5 | 1 | 0 |
| 1.7 | 33.4 | 20.8 | 10.2 | 1 | 0 |
| 1.8 | 33.9 | 22.1 | 10.5 | 1 | 0 |
| 1.9 | 34.6 | 23.4 | 10.3 | 1 | 0 |
| 2 | 35.2 | 24.7 | 10.8 | 1 | 0 |
| 2.1 | 36.1 | 25.9 | 10.9 | 1 | 0 |
| 2.2 | 36.8 | 27.3 | 11.1 | 1 | 0 |
| 2.3 | 37.3 | 28.4 | 10.9 | 1 | 0 |
| 2.4 | 38.1 | 29.7 | 11.1 | 1 | 0 |
| 2.5 | 39.1 | 30.9 | 11.4 | 1 | 0 |
| 2.6 | 39.8 | 32.2 | 11.9 | 1 | 0 |
| 2.7 | 40.8 | 33.4 | 11.9 | 1 | 0 |
| 2.8 | 42 | 34.7 | 11.8 | 1 | 0 |
| 2.9 | 42.8 | 36 | 12.4 | 1 | 0 |
| 3 | 43.8 | 37.2 | 12.3 | 1 | 0 |
| 3.1 | 45.1 | 38.4 | 12.8 | 1 | 0 |
| 3.2 | 46.3 | 39.5 | 13.1 | 1 | 0 |
| 3.3 | 47.4 | 40.8 | 13.2 | 1 | 0 |
| 3.4 | 48.5 | 42.1 | 13.5 | 1 | 0 |
| 3.5 | 49.8 | 43.3 | 13 | 1 | 0 |
| 3.6 | 51.1 | 44.6 | 13.4 | 1 | 0 |
| 3.7 | 52.7 | 45.8 | 13.8 | 1 | 0 |
| 3.8 | 54 | 47 | 14.2 | 1 | 0 |
| 3.9 | 55.5 | 48.2 | 14.3 | 1 | 0 |
| 4 | 56.9 | 49.4 | 14.7 | 1 | 0 |
| 4.1 | 58.3 | 50.6 | 15 | 1 | 0 |
| 4.2 | 60 | 51.8 | 14.8 | 1 | 0 |
| 4.3 | 61.6 | 53 | 15.4 | 1 | 0 |
| 4.4 | 63.3 | 54.2 | 15.7 | 1 | 0 |
| 4.5 | 65 | 55.5 | 16.2 | 1 | 0 |
| 4.6 | 66.7 | 56.6 | 16.2 | 1 | 0 |
| 4.7 | 68.2 | 57.8 | 16.8 | 1 | 0 |
| 4.8 | 70.1 | 59 | 17.3 | 1 | 0 |
| 4.9 | 72.1 | 60.2 | 17.4 | 1 | 0 |
| 5 | 74.1 | 61.3 | 17.7 | 1 | 0 |
| 5.1 | 75.8 | 62.5 | 18.4 | 1 | 0 |
| 5.2 | 77.8 | 63.8 | 18.5 | 1 | 0 |
| 5.3 | 79.8 | 65 | 19 | 1 | 0 |
| 5.4 | 81.8 | 66.1 | 19.8 | 1 | 0 |
| 5.5 | 84.2 | 67.2 | 19.4 | 1 | 0 |
| 5.6 | 86 | 68.4 | 20.5 | 1 | 0 |
| 5.7 | 88.5 | 69.5 | 20.4 | 1 | 0 |
| 5.8 | 90.6 | 70.7 | 21.1 | 1 | 0 |

… (550 more rows in the original file)

**Sheet: TR-02**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 9.8 | 0 | 5.6 | 1 | 0 |
| 0.1 | 23.2 | 0.6 | 8.4 | 1 | 0 |
| 0.2 | 27.8 | 1.6 | 9.4 | 1 | 0 |
| 0.3 | 29 | 2.8 | 9.3 | 1 | 0 |
| 0.4 | 29.5 | 4.1 | 9.4 | 1 | 0 |
| 0.5 | 29.6 | 5.3 | 10 | 1 | 0 |
| 0.6 | 29.9 | 6.7 | 9.4 | 1 | 0 |
| 0.7 | 30.2 | 8 | 9.5 | 1 | 0 |
| 0.8 | 30.4 | 9.3 | 9.7 | 1 | 0 |
| 0.9 | 30.8 | 10.5 | 10.1 | 1 | 0 |
| 1 | 31.3 | 11.8 | 9.9 | 1 | 0 |
| 1.1 | 31.6 | 13.1 | 10.1 | 1 | 0 |
| 1.2 | 31.9 | 14.4 | 9.8 | 1 | 0 |
| 1.3 | 32.7 | 15.6 | 9.5 | 1 | 0 |
| 1.4 | 32.8 | 16.9 | 10.7 | 1 | 0 |
| 1.5 | 33.8 | 18.2 | 10.4 | 1 | 0 |
| 1.6 | 34.5 | 19.4 | 10.1 | 1 | 0 |
| 1.7 | 35.2 | 20.7 | 10.5 | 1 | 0 |
| 1.8 | 36.1 | 22 | 10.4 | 1 | 0 |
| 1.9 | 36.9 | 23.2 | 11.3 | 1 | 0 |
| 2 | 37.9 | 24.5 | 10.7 | 1 | 0 |
| 2.1 | 39 | 25.7 | 11.1 | 1 | 0 |
| 2.2 | 39.9 | 27 | 11.4 | 1 | 0 |
| 2.3 | 41.3 | 28.3 | 11.6 | 1 | 0 |
| 2.4 | 42.2 | 29.4 | 11.6 | 1 | 0 |
| 2.5 | 43.3 | 30.7 | 12.2 | 1 | 0 |
| 2.6 | 44.7 | 31.8 | 12.2 | 1 | 0 |
| 2.7 | 46.1 | 33.1 | 13.1 | 1 | 0 |
| 2.8 | 47.6 | 34.3 | 12.8 | 1 | 0 |
| 2.9 | 49.3 | 35.5 | 13.3 | 1 | 0 |
| 3 | 50.3 | 36.7 | 13.4 | 1 | 0 |
| 3.1 | 52.1 | 38 | 14 | 1 | 0 |
| 3.2 | 53.7 | 39.1 | 14.1 | 1 | 0 |
| 3.3 | 55.5 | 40.3 | 14.4 | 1 | 0 |
| 3.4 | 57.3 | 41.5 | 15 | 1 | 0 |
| 3.5 | 59 | 42.8 | 15.2 | 1 | 0 |
| 3.6 | 60.9 | 43.9 | 15.2 | 1 | 0 |
| 3.7 | 62.9 | 45 | 16.1 | 1 | 0 |
| 3.8 | 64.9 | 46.2 | 16.4 | 1 | 0 |
| 3.9 | 67 | 47.4 | 16.8 | 1 | 0 |
| 4 | 69 | 48.6 | 16.7 | 1 | 0 |
| 4.1 | 71.3 | 49.8 | 17.5 | 1 | 0 |
| 4.2 | 73.6 | 50.9 | 18 | 1 | 0 |
| 4.3 | 75.8 | 52.1 | 18.1 | 1 | 0 |
| 4.4 | 78 | 53.3 | 18.6 | 1 | 0 |
| 4.5 | 80.6 | 54.5 | 19.2 | 1 | 0 |
| 4.6 | 82.8 | 55.6 | 19.5 | 1 | 0 |
| 4.7 | 85.4 | 56.6 | 20.2 | 1 | 0 |
| 4.8 | 87.9 | 57.8 | 20.9 | 1 | 0 |
| 4.9 | 90.5 | 58.9 | 21.4 | 1 | 0 |
| 5 | 93.1 | 60.2 | 21.5 | 1 | 0 |
| 5.1 | 95.8 | 61.3 | 21.9 | 1 | 0 |
| 5.2 | 98.6 | 62.4 | 22.4 | 1 | 0 |
| 5.3 | 101.5 | 63.5 | 22.9 | 1 | 0 |
| 5.4 | 104.4 | 64.7 | 23.9 | 1 | 0 |
| 5.5 | 107.1 | 65.7 | 24.1 | 1 | 0 |
| 5.6 | 110.2 | 66.8 | 24.9 | 1 | 0 |
| 5.7 | 113.2 | 67.9 | 25.7 | 1 | 0 |
| 5.8 | 116.2 | 69 | 25.9 | 1 | 0 |

… (367 more rows in the original file)

**Sheet: TR-03**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.8 | 0 | 6 | 1 | 0 |
| 0.1 | 20.5 | 0.5 | 9 | 1 | 0 |
| 0.2 | 24.2 | 1.6 | 9.2 | 1 | 0 |
| 0.3 | 25.5 | 2.8 | 9.4 | 1 | 0 |
| 0.4 | 25.7 | 4.1 | 9.1 | 1 | 0 |
| 0.5 | 26 | 5.3 | 9.9 | 1 | 0 |
| 0.6 | 26.2 | 6.6 | 10.2 | 1 | 0 |
| 0.7 | 26.5 | 7.9 | 9.6 | 1 | 0 |
| 0.8 | 26.7 | 9.3 | 9.7 | 1 | 0 |
| 0.9 | 26.6 | 10.6 | 10.2 | 1 | 0 |
| 1 | 26.9 | 11.8 | 9.9 | 1 | 0 |
| 1.1 | 27.7 | 13.1 | 10.3 | 1 | 0 |
| 1.2 | 27.9 | 14.4 | 9.9 | 1 | 0 |
| 1.3 | 28.2 | 15.7 | 10.4 | 1 | 0 |
| 1.4 | 28.5 | 16.9 | 10.5 | 1 | 0 |
| 1.5 | 29.1 | 18.2 | 10.2 | 1 | 0 |
| 1.6 | 29.6 | 19.5 | 10 | 1 | 0 |
| 1.7 | 30.1 | 20.7 | 10.6 | 1 | 0 |
| 1.8 | 31 | 21.9 | 10.6 | 1 | 0 |
| 1.9 | 31.4 | 23.3 | 10.8 | 1 | 0 |
| 2 | 32.2 | 24.5 | 11.2 | 1 | 0 |
| 2.1 | 33.1 | 25.8 | 11.2 | 1 | 0 |
| 2.2 | 34.1 | 27 | 11.3 | 1 | 0 |
| 2.3 | 34.6 | 28.3 | 11.3 | 1 | 0 |
| 2.4 | 35.7 | 29.5 | 12.2 | 1 | 0 |
| 2.5 | 36.5 | 30.7 | 11.9 | 1 | 0 |
| 2.6 | 37.7 | 32 | 12.4 | 1 | 0 |
| 2.7 | 38.5 | 33.2 | 12.6 | 1 | 0 |
| 2.8 | 39.6 | 34.5 | 12.8 | 1 | 0 |
| 2.9 | 40.9 | 35.8 | 12.7 | 1 | 0 |
| 3 | 42.2 | 36.9 | 13.2 | 1 | 0 |
| 3.1 | 43.3 | 38.1 | 13.6 | 1 | 0 |
| 3.2 | 44.5 | 39.3 | 14.2 | 1 | 0 |
| 3.3 | 45.9 | 40.6 | 13.6 | 1 | 0 |
| 3.4 | 47.3 | 41.8 | 14.2 | 1 | 0 |
| 3.5 | 48.6 | 42.9 | 14.3 | 1 | 0 |
| 3.6 | 50.3 | 44.1 | 15.1 | 1 | 0 |
| 3.7 | 51.5 | 45.4 | 14.9 | 1 | 0 |
| 3.8 | 53.1 | 46.5 | 15.6 | 1 | 0 |
| 3.9 | 54.8 | 47.8 | 15.2 | 1 | 0 |
| 4 | 56.5 | 49 | 15.8 | 1 | 0 |
| 4.1 | 58.1 | 50.1 | 16.4 | 1 | 0 |
| 4.2 | 59.9 | 51.3 | 16.6 | 1 | 0 |
| 4.3 | 61.5 | 52.5 | 16.9 | 1 | 0 |
| 4.4 | 63.4 | 53.7 | 17.6 | 1 | 0 |
| 4.5 | 65.3 | 54.8 | 18.1 | 1 | 0 |
| 4.6 | 67.2 | 56.1 | 18.3 | 1 | 0 |
| 4.7 | 68.9 | 57.2 | 19.1 | 1 | 0 |
| 4.8 | 71 | 58.2 | 19.1 | 1 | 0 |
| 4.9 | 73.1 | 59.4 | 20.1 | 1 | 0 |
| 5 | 75 | 60.6 | 20.1 | 1 | 0 |
| 5.1 | 77.3 | 61.7 | 20.2 | 1 | 0 |
| 5.2 | 79.5 | 62.9 | 21.2 | 1 | 0 |
| 5.3 | 81.6 | 64.1 | 21.4 | 1 | 0 |
| 5.4 | 84.2 | 65.1 | 21.7 | 1 | 0 |
| 5.5 | 86.4 | 66.3 | 22.6 | 1 | 0 |
| 5.6 | 88.6 | 67.4 | 23.6 | 1 | 0 |
| 5.7 | 90.9 | 68.6 | 23.9 | 1 | 0 |
| 5.8 | 93.3 | 69.7 | 24.1 | 1 | 0 |

… (592 more rows in the original file)

**Sheet: TR-04**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | 0 | 5.8 | 1 | 0 |
| 0.1 | 20.6 | 0.5 | 8.4 | 1 | 0 |
| 0.2 | 24 | 1.6 | 9.4 | 1 | 0 |
| 0.3 | 25.5 | 2.8 | 9.4 | 1 | 0 |
| 0.4 | 25.8 | 4.1 | 9.3 | 1 | 0 |
| 0.5 | 26 | 5.4 | 9.8 | 1 | 0 |
| 0.6 | 26 | 6.5 | 9.9 | 1 | 0 |
| 0.7 | 26.3 | 8 | 9.9 | 1 | 0 |
| 0.8 | 26.7 | 9.2 | 9.6 | 1 | 0 |
| 0.9 | 26.8 | 10.6 | 9.4 | 1 | 0 |
| 1 | 27 | 11.8 | 10 | 1 | 0 |
| 1.1 | 27.4 | 13.1 | 10 | 1 | 0 |
| 1.2 | 28 | 14.4 | 10.2 | 1 | 0 |
| 1.3 | 28.3 | 15.6 | 9.8 | 1 | 0 |
| 1.4 | 28.8 | 16.9 | 10.4 | 1 | 0 |
| 1.5 | 29.3 | 18.1 | 10.6 | 1 | 0 |
| 1.6 | 30.1 | 19.5 | 10.9 | 1 | 0 |
| 1.7 | 30.8 | 20.6 | 11 | 1 | 0 |
| 1.8 | 31.2 | 21.9 | 10.6 | 1 | 0 |
| 1.9 | 32 | 23.2 | 10.9 | 1 | 0 |
| 2 | 33 | 24.5 | 11.4 | 1 | 0 |
| 2.1 | 33.5 | 25.7 | 11.3 | 1 | 0 |
| 2.2 | 34.5 | 27 | 11.1 | 1 | 0 |
| 2.3 | 35.4 | 28.2 | 11.8 | 1 | 0 |
| 2.4 | 36.4 | 29.4 | 11.9 | 1 | 0 |
| 2.5 | 37.5 | 30.7 | 11.8 | 1 | 0 |
| 2.6 | 38.5 | 31.9 | 12.2 | 1 | 0 |
| 2.7 | 39.9 | 33.1 | 12.6 | 1 | 0 |
| 2.8 | 41 | 34.3 | 12.9 | 1 | 0 |
| 2.9 | 42.2 | 35.6 | 12.9 | 1 | 0 |
| 3 | 43.4 | 36.8 | 13.1 | 1 | 0 |
| 3.1 | 44.7 | 37.9 | 13.8 | 1 | 0 |
| 3.2 | 46.2 | 39.2 | 14.1 | 1 | 0 |
| 3.3 | 47.6 | 40.5 | 15 | 1 | 0 |
| 3.4 | 49.2 | 41.6 | 14.8 | 1 | 0 |
| 3.5 | 50.6 | 42.7 | 14.8 | 1 | 0 |
| 3.6 | 52.2 | 43.9 | 15.5 | 1 | 0 |
| 3.7 | 53.7 | 45.1 | 15.4 | 1 | 0 |
| 3.8 | 55.5 | 46.3 | 16.4 | 1 | 0 |
| 3.9 | 57.1 | 47.5 | 16.4 | 1 | 0 |
| 4 | 59 | 48.7 | 17 | 1 | 0 |
| 4.1 | 60.7 | 49.8 | 17.4 | 1 | 0 |
| 4.2 | 62.6 | 51 | 17.4 | 1 | 0 |
| 4.3 | 64.7 | 52.2 | 18.2 | 1 | 0 |
| 4.4 | 66.5 | 53.4 | 18.1 | 1 | 0 |
| 4.5 | 68.6 | 54.5 | 18.6 | 1 | 0 |
| 4.6 | 70.7 | 55.6 | 19.3 | 1 | 0 |
| 4.7 | 72.7 | 56.8 | 19.9 | 1 | 0 |
| 4.8 | 74.9 | 57.9 | 20.1 | 1 | 0 |
| 4.9 | 76.8 | 59.1 | 20.6 | 1 | 0 |
| 5 | 79.1 | 60.2 | 21 | 1 | 0 |
| 5.1 | 81.5 | 61.4 | 21.2 | 1 | 0 |
| 5.2 | 83.8 | 62.5 | 22 | 1 | 0 |
| 5.3 | 86.2 | 63.6 | 22.6 | 1 | 0 |
| 5.4 | 88.8 | 64.8 | 22.8 | 1 | 0 |
| 5.5 | 90.9 | 65.9 | 23.6 | 1 | 0 |
| 5.6 | 93.6 | 67 | 24.3 | 1 | 0 |
| 5.7 | 96.2 | 68 | 24.8 | 1 | 0 |
| 5.8 | 98.8 | 69.2 | 25.3 | 1 | 0 |

… (448 more rows in the original file)

**Sheet: TR-05**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | 0 | 5.7 | 1 | 0 |
| 0.1 | 20.3 | 0.6 | 8.2 | 1 | 0 |
| 0.2 | 24.2 | 1.6 | 9.2 | 1 | 0 |
| 0.3 | 25.3 | 2.8 | 9.2 | 1 | 0 |
| 0.4 | 25.7 | 4.1 | 9.7 | 1 | 0 |
| 0.5 | 26 | 5.3 | 9.6 | 1 | 0 |
| 0.6 | 26.1 | 6.6 | 9.7 | 1 | 0 |
| 0.7 | 26.1 | 7.9 | 9.6 | 1 | 0 |
| 0.8 | 26.5 | 9.2 | 9.9 | 1 | 0 |
| 0.9 | 26.5 | 10.5 | 9.9 | 1 | 0 |
| 1 | 26.7 | 11.9 | 9.5 | 1 | 0 |
| 1.1 | 26.8 | 13.1 | 9.8 | 1 | 0 |
| 1.2 | 27.3 | 14.5 | 10.5 | 1 | 0 |
| 1.3 | 27.5 | 15.7 | 9.5 | 1 | 0 |
| 1.4 | 27.8 | 17 | 10.4 | 1 | 0 |
| 1.5 | 28.3 | 18.3 | 10.2 | 1 | 0 |
| 1.6 | 28.5 | 19.5 | 10.2 | 1 | 0 |
| 1.7 | 29 | 20.7 | 10.2 | 1 | 0 |
| 1.8 | 29.6 | 22.1 | 10.1 | 1 | 0 |
| 1.9 | 30.2 | 23.3 | 10.9 | 1 | 0 |
| 2 | 30.5 | 24.6 | 10.5 | 1 | 0 |
| 2.1 | 31.2 | 25.8 | 10.7 | 1 | 0 |
| 2.2 | 31.8 | 27.1 | 11.1 | 1 | 0 |
| 2.3 | 32.4 | 28.4 | 11.4 | 1 | 0 |
| 2.4 | 32.9 | 29.7 | 10.8 | 1 | 0 |
| 2.5 | 33.7 | 30.9 | 11.2 | 1 | 0 |
| 2.6 | 34.3 | 32.2 | 11.5 | 1 | 0 |
| 2.7 | 35.1 | 33.4 | 11.6 | 1 | 0 |
| 2.8 | 36.1 | 34.7 | 12.3 | 1 | 0 |
| 2.9 | 36.8 | 35.9 | 12 | 1 | 0 |
| 3 | 37.8 | 37.1 | 11.9 | 1 | 0 |
| 3.1 | 38.8 | 38.4 | 12.3 | 1 | 0 |
| 3.2 | 39.8 | 39.6 | 12.5 | 1 | 0 |
| 3.3 | 40.7 | 40.9 | 12.7 | 1 | 0 |
| 3.4 | 41.6 | 42.1 | 12.5 | 1 | 0 |
| 3.5 | 42.9 | 43.3 | 13.3 | 1 | 0 |
| 3.6 | 43.9 | 44.5 | 13.6 | 1 | 0 |
| 3.7 | 44.9 | 45.7 | 14.1 | 1 | 0 |
| 3.8 | 46.1 | 47 | 14.2 | 1 | 0 |
| 3.9 | 47.6 | 48.1 | 14.8 | 1 | 0 |
| 4 | 48.6 | 49.3 | 14.2 | 1 | 0 |
| 4.1 | 49.7 | 50.6 | 14.8 | 1 | 0 |
| 4.2 | 51.1 | 51.8 | 15.1 | 1 | 0 |
| 4.3 | 52.7 | 53 | 15.4 | 1 | 0 |
| 4.4 | 53.7 | 54.2 | 15.6 | 1 | 0 |
| 4.5 | 55.4 | 55.4 | 15.6 | 1 | 0 |
| 4.6 | 56.7 | 56.6 | 16.4 | 1 | 0 |
| 4.7 | 58.2 | 57.8 | 16.3 | 1 | 0 |
| 4.8 | 59.6 | 59 | 16.7 | 1 | 0 |
| 4.9 | 61.2 | 60.2 | 17.3 | 1 | 0 |
| 5 | 62.7 | 61.4 | 17.8 | 1 | 0 |
| 5.1 | 64.4 | 62.5 | 17.5 | 1 | 0 |
| 5.2 | 66.1 | 63.8 | 18.4 | 1 | 0 |
| 5.3 | 67.8 | 64.9 | 18.4 | 1 | 0 |
| 5.4 | 69.4 | 66.2 | 19.2 | 1 | 0 |
| 5.5 | 71.1 | 67.3 | 19.4 | 1 | 0 |
| 5.6 | 73 | 68.5 | 19.6 | 1 | 0 |
| 5.7 | 74.8 | 69.6 | 20.1 | 1 | 0 |
| 5.8 | 76.5 | 70.7 | 20.3 | 1 | 0 |

… (692 more rows in the original file)

**Sheet: TR-06**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.8 | 0 | 5.9 | 1 | 0 |
| 0.1 | 20.4 | 0.6 | 8.9 | 1 | 0 |
| 0.2 | 24.1 | 1.6 | 9.4 | 1 | 0 |
| 0.3 | 25.3 | 2.8 | 9.5 | 1 | 0 |
| 0.4 | 25.9 | 4.1 | 9.8 | 1 | 0 |
| 0.5 | 26 | 5.4 | 9.6 | 1 | 0 |
| 0.6 | 26.2 | 6.6 | 9.6 | 1 | 0 |
| 0.7 | 26.5 | 7.9 | 10.4 | 1 | 0 |
| 0.8 | 26.8 | 9.3 | 9.3 | 1 | 0 |
| 0.9 | 26.7 | 10.5 | 10 | 1 | 0 |
| 1 | 26.8 | 11.8 | 9.4 | 1 | 0 |
| 1.1 | 27.2 | 13.1 | 10 | 1 | 0 |
| 1.2 | 27.6 | 14.5 | 10 | 1 | 0 |
| 1.3 | 27.8 | 15.7 | 9.7 | 1 | 0 |
| 1.4 | 28.4 | 16.9 | 10 | 1 | 0 |
| 1.5 | 28.6 | 18.2 | 10 | 1 | 0 |
| 1.6 | 29.2 | 19.5 | 10.6 | 1 | 0 |
| 1.7 | 29.6 | 20.8 | 10.3 | 1 | 0 |
| 1.8 | 30.2 | 22.1 | 10.6 | 1 | 0 |
| 1.9 | 30.8 | 23.4 | 10.9 | 1 | 0 |
| 2 | 31.5 | 24.6 | 10.7 | 1 | 0 |
| 2.1 | 32.3 | 25.8 | 10.8 | 1 | 0 |
| 2.2 | 32.8 | 27.2 | 11.3 | 1 | 0 |
| 2.3 | 33.8 | 28.4 | 11.4 | 1 | 0 |
| 2.4 | 34.4 | 29.6 | 11.6 | 1 | 0 |
| 2.5 | 35.4 | 30.9 | 11.8 | 1 | 0 |
| 2.6 | 36 | 32.1 | 11.6 | 1 | 0 |
| 2.7 | 37 | 33.4 | 11.3 | 1 | 0 |
| 2.8 | 37.9 | 34.7 | 12.5 | 1 | 0 |
| 2.9 | 38.8 | 35.8 | 12 | 1 | 0 |
| 3 | 40.2 | 37.1 | 12.6 | 1 | 0 |
| 3.1 | 41 | 38.3 | 12.8 | 1 | 0 |
| 3.2 | 41.9 | 39.5 | 12.4 | 1 | 0 |
| 3.3 | 43.4 | 40.8 | 13.7 | 1 | 0 |
| 3.4 | 44.4 | 42.1 | 13.7 | 1 | 0 |
| 3.5 | 46 | 43.2 | 13.8 | 1 | 0 |
| 3.6 | 47.4 | 44.4 | 14.5 | 1 | 0 |
| 3.7 | 48.6 | 45.7 | 14.4 | 1 | 0 |
| 3.8 | 50 | 46.9 | 14.4 | 1 | 0 |
| 3.9 | 51.3 | 48.1 | 15.2 | 1 | 0 |
| 4 | 52.9 | 49.3 | 15.5 | 1 | 0 |
| 4.1 | 54.2 | 50.5 | 15.6 | 1 | 0 |
| 4.2 | 55.6 | 51.7 | 16.1 | 1 | 0 |
| 4.3 | 57.4 | 52.9 | 16.4 | 1 | 0 |
| 4.4 | 58.9 | 54 | 16.8 | 1 | 0 |
| 4.5 | 60.8 | 55.3 | 17.2 | 1 | 0 |
| 4.6 | 62.3 | 56.4 | 17.5 | 1 | 0 |
| 4.7 | 63.9 | 57.7 | 17.5 | 1 | 0 |
| 4.8 | 65.9 | 58.8 | 18 | 1 | 0 |
| 4.9 | 67.9 | 60 | 18.1 | 1 | 0 |
| 5 | 69.6 | 61.2 | 19.2 | 1 | 0 |
| 5.1 | 71.2 | 62.3 | 19.3 | 1 | 0 |
| 5.2 | 73.4 | 63.5 | 19.8 | 1 | 0 |
| 5.3 | 75.1 | 64.6 | 20 | 1 | 0 |
| 5.4 | 77.4 | 65.8 | 20.6 | 1 | 0 |
| 5.5 | 79.1 | 66.9 | 21.2 | 1 | 0 |
| 5.6 | 81.5 | 68.1 | 22.1 | 1 | 0 |
| 5.7 | 83.6 | 69.2 | 22.5 | 1 | 0 |
| 5.8 | 85.8 | 70.4 | 22.4 | 1 | 0 |

… (557 more rows in the original file)

**Sheet: TR-07**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | -0.1 | 5.9 | 1 | 0 |
| 0.1 | 20.4 | 0.5 | 8.6 | 1 | 0 |
| 0.2 | 24.3 | 1.6 | 9.3 | 1 | 0 |
| 0.3 | 25.3 | 2.9 | 9.2 | 1 | 0 |
| 0.4 | 25.5 | 4 | 9.6 | 1 | 0 |
| 0.5 | 25.9 | 5.3 | 9.8 | 1 | 0 |
| 0.6 | 25.9 | 6.6 | 9.3 | 1 | 0 |
| 0.7 | 26.4 | 7.9 | 9.7 | 1 | 0 |
| 0.8 | 26.2 | 9.3 | 10 | 1 | 0 |
| 0.9 | 26.5 | 10.5 | 10.1 | 1 | 0 |
| 1 | 26.8 | 11.9 | 10 | 1 | 0 |
| 1.1 | 27 | 13.2 | 9.9 | 1 | 0 |
| 1.2 | 27.2 | 14.4 | 9.8 | 1 | 0 |
| 1.3 | 27.6 | 15.7 | 9.8 | 1 | 0 |
| 1.4 | 27.8 | 17 | 10.2 | 1 | 0 |
| 1.5 | 28.1 | 18.2 | 10.1 | 1 | 0 |
| 1.6 | 28.7 | 19.5 | 10.1 | 1 | 0 |
| 1.7 | 28.9 | 20.7 | 10 | 1 | 0 |
| 1.8 | 29.6 | 22 | 10.5 | 1 | 0 |
| 1.9 | 30.1 | 23.3 | 10.1 | 1 | 0 |
| 2 | 30.6 | 24.5 | 10.7 | 1 | 0 |
| 2.1 | 31.3 | 25.9 | 11 | 1 | 0 |
| 2.2 | 32.1 | 27.1 | 10.3 | 1 | 0 |
| 2.3 | 32.6 | 28.3 | 11.2 | 1 | 0 |
| 2.4 | 33.4 | 29.6 | 11 | 1 | 0 |
| 2.5 | 34 | 30.8 | 11 | 1 | 0 |
| 2.6 | 34.7 | 32.1 | 11.7 | 1 | 0 |
| 2.7 | 35.5 | 33.4 | 11.4 | 1 | 0 |
| 2.8 | 36.4 | 34.5 | 11.7 | 1 | 0 |
| 2.9 | 37.3 | 35.8 | 12.2 | 1 | 0 |
| 3 | 38.2 | 37 | 12.5 | 1 | 0 |
| 3.1 | 39 | 38.3 | 12.6 | 1 | 0 |
| 3.2 | 40 | 39.5 | 12.9 | 1 | 0 |
| 3.3 | 41.1 | 40.7 | 13.1 | 1 | 0 |
| 3.4 | 42.1 | 42 | 12.7 | 1 | 0 |
| 3.5 | 43.4 | 43.2 | 13.4 | 1 | 0 |
| 3.6 | 44.2 | 44.5 | 13.9 | 1 | 0 |
| 3.7 | 45.6 | 45.6 | 12.8 | 1 | 0 |
| 3.8 | 46.8 | 46.8 | 14 | 1 | 0 |
| 3.9 | 48 | 48.1 | 14.6 | 1 | 0 |
| 4 | 49.2 | 49.3 | 14.5 | 1 | 0 |
| 4.1 | 50.5 | 50.5 | 14.9 | 1 | 0 |
| 4.2 | 51.9 | 51.6 | 15.3 | 1 | 0 |
| 4.3 | 53.3 | 52.9 | 15.7 | 1 | 0 |
| 4.4 | 54.8 | 54.1 | 15.4 | 1 | 0 |
| 4.5 | 56.1 | 55.2 | 16.2 | 1 | 0 |
| 4.6 | 57.7 | 56.5 | 16.3 | 1 | 0 |
| 4.7 | 59 | 57.6 | 16.6 | 1 | 0 |
| 4.8 | 60.6 | 58.8 | 16.8 | 1 | 0 |
| 4.9 | 62.2 | 60 | 17 | 1 | 0 |
| 5 | 63.9 | 61.1 | 17.6 | 1 | 0 |
| 5.1 | 65.5 | 62.4 | 18 | 1 | 0 |
| 5.2 | 67.3 | 63.5 | 18.4 | 1 | 0 |
| 5.3 | 69 | 64.7 | 19.2 | 1 | 0 |
| 5.4 | 70.7 | 65.8 | 19.4 | 1 | 0 |
| 5.5 | 72.5 | 67 | 20.1 | 1 | 0 |
| 5.6 | 74.3 | 68.1 | 20.3 | 1 | 0 |
| 5.7 | 76.3 | 69.3 | 20.1 | 1 | 0 |
| 5.8 | 78 | 70.5 | 21.1 | 1 | 0 |

… (692 more rows in the original file)

**Sheet: TR-08**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | 0.1 | 6.3 | 1 | 0 |
| 0.1 | 20.4 | 0.5 | 8.4 | 1 | 0 |
| 0.2 | 24.1 | 1.6 | 9.2 | 1 | 0 |
| 0.3 | 25.5 | 2.8 | 9.5 | 1 | 0 |
| 0.4 | 25.9 | 4.1 | 9.6 | 1 | 0 |
| 0.5 | 26 | 5.4 | 9.6 | 1 | 0 |
| 0.6 | 26.2 | 6.7 | 9.4 | 1 | 0 |
| 0.7 | 26.5 | 8 | 9.5 | 1 | 0 |
| 0.8 | 26.4 | 9.2 | 9.9 | 1 | 0 |
| 0.9 | 27 | 10.5 | 10.2 | 1 | 0 |
| 1 | 27.3 | 11.8 | 10.3 | 1 | 0 |
| 1.1 | 27.6 | 13 | 9.8 | 1 | 0 |
| 1.2 | 27.7 | 14.4 | 9.7 | 1 | 0 |
| 1.3 | 28.6 | 15.6 | 9.9 | 1 | 0 |
| 1.4 | 29.1 | 16.9 | 10.4 | 1 | 0 |
| 1.5 | 29.8 | 18.1 | 10 | 1 | 0 |
| 1.6 | 30.5 | 19.4 | 10.8 | 1 | 0 |
| 1.7 | 31.2 | 20.8 | 11.2 | 1 | 0 |
| 1.8 | 32.1 | 21.9 | 10.6 | 1 | 0 |
| 1.9 | 32.7 | 23.2 | 11.1 | 1 | 0 |
| 2 | 33.6 | 24.4 | 11.3 | 1 | 0 |
| 2.1 | 34.5 | 25.7 | 11.4 | 1 | 0 |
| 2.2 | 35.4 | 26.9 | 11.9 | 1 | 0 |
| 2.3 | 36.6 | 28.2 | 12 | 1 | 0 |
| 2.4 | 37.5 | 29.4 | 12.6 | 1 | 0 |
| 2.5 | 38.6 | 30.6 | 12.7 | 1 | 0 |
| 2.6 | 40 | 31.8 | 12.4 | 1 | 0 |
| 2.7 | 41.1 | 33 | 13.2 | 1 | 0 |
| 2.8 | 42.4 | 34.2 | 13.5 | 1 | 0 |
| 2.9 | 43.7 | 35.5 | 13.3 | 1 | 0 |
| 3 | 45.5 | 36.7 | 13.7 | 1 | 0 |
| 3.1 | 46.5 | 37.8 | 13.7 | 1 | 0 |
| 3.2 | 48.2 | 39 | 14.2 | 1 | 0 |
| 3.3 | 49.8 | 40.2 | 14.5 | 1 | 0 |
| 3.4 | 51.4 | 41.4 | 15.7 | 1 | 0 |
| 3.5 | 53.3 | 42.6 | 15.5 | 1 | 0 |
| 3.6 | 54.7 | 43.8 | 15.7 | 1 | 0 |
| 3.7 | 56.8 | 45 | 16 | 1 | 0 |
| 3.8 | 58.4 | 46.1 | 16.3 | 1 | 0 |
| 3.9 | 60.5 | 47.3 | 17.3 | 1 | 0 |
| 4 | 62.3 | 48.5 | 17.4 | 1 | 0 |
| 4.1 | 64.5 | 49.7 | 17.6 | 1 | 0 |
| 4.2 | 66.3 | 50.8 | 18.2 | 1 | 0 |
| 4.3 | 68.4 | 51.9 | 19.2 | 1 | 0 |
| 4.4 | 70.6 | 53 | 19.2 | 1 | 0 |
| 4.5 | 72.8 | 54.3 | 19.6 | 1 | 0 |
| 4.6 | 74.8 | 55.3 | 20.3 | 1 | 0 |
| 4.7 | 77.3 | 56.5 | 20.8 | 1 | 0 |
| 4.8 | 79.6 | 57.6 | 21.6 | 1 | 0 |
| 4.9 | 81.9 | 58.8 | 22 | 1 | 0 |
| 5 | 84.3 | 59.9 | 22.1 | 1 | 0 |
| 5.1 | 86.7 | 60.9 | 23.1 | 1 | 0 |
| 5.2 | 89.2 | 62.1 | 23.1 | 1 | 0 |
| 5.3 | 92 | 63.2 | 23.9 | 1 | 0 |
| 5.4 | 94.6 | 64.3 | 24.4 | 1 | 0 |
| 5.5 | 97.5 | 65.3 | 25.1 | 1 | 0 |
| 5.6 | 100.1 | 66.5 | 26 | 1 | 0 |
| 5.7 | 102.7 | 67.7 | 26.7 | 1 | 0 |
| 5.8 | 105.5 | 68.7 | 26.9 | 1 | 0 |

… (372 more rows in the original file)

**Sheet: TR-09**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | 0 | 6.2 | 1 | 0 |
| 0.1 | 27.8 | 0 | 9.9 | 1 | 0 |
| 0.2 | 46.7 | 0 | 14 | 1 | 0 |
| 0.3 | 65.6 | 0 | 18.1 | 1 | 0 |
| 0.4 | 84.5 | 0 | 22.3 | 1 | 0 |
| 0.5 | 103.2 | 0 | 26.7 | 1 | 0 |
| 0.6 | 121.7 | 0 | 30.4 | 1 | 0 |
| 0.7 | 140.3 | 0 | 34.5 | 1 | 0 |
| 0.8 | 159.1 | 0 | 38.1 | 1 | 0 |
| 0.9 | 177.5 | 0 | 42.2 | 1 | 0 |
| 1 | 195.9 | 0 | 46.3 | 1 | 0 |
| 1.1 | 198.5 | 0 | 4.1 | 0 | 1 |
| 1.2 | 198.5 | 0 | 4 | 0 | 1 |
| 1.3 | 198.5 | 0 | 3.7 | 0 | 1 |
| 1.4 | 198.5 | 0 | 3.8 | 0 | 1 |
| 1.5 | 198.6 | 0 | 3.4 | 0 | 1 |
| 1.6 | 198.6 | 0 | 4.4 | 0 | 1 |
| 1.7 | 198.6 | 0 | 3.9 | 0 | 1 |
| 1.8 | 198.8 | 0 | 3.8 | 0 | 1 |
| 1.9 | 198.4 | 0 | 3.6 | 0 | 1 |
| 2 | 198.5 | 0 | 4.3 | 0 | 1 |
| 2.1 | 198.5 | 0 | 3.9 | 0 | 1 |
| 2.2 | 198.5 | 0 | 4.5 | 0 | 1 |
| 2.3 | 198.4 | 0 | 3.8 | 0 | 1 |
| 2.4 | 198.6 | 0 | 4.2 | 0 | 1 |
| 2.5 | 198.5 | 0 | 4.3 | 0 | 1 |
| 2.6 | 198.6 | 0 | 4 | 0 | 1 |
| 2.7 | 198.6 | 0 | 4.1 | 0 | 1 |
| 2.8 | 198.5 | 0 | 3.7 | 0 | 1 |
| 2.9 | 198.5 | 0 | 4.4 | 0 | 1 |
| 3 | 198.7 | 0 | 4 | 0 | 1 |
| 3.1 | 198.6 | 0 | 4.2 | 0 | 1 |
| 3.2 | 198.3 | 0 | 4.3 | 0 | 1 |
| 3.3 | 198.6 | 0 | 3.9 | 0 | 1 |
| 3.4 | 198.1 | 0 | 4 | 0 | 1 |
| 3.5 | 198.4 | 0 | 4.1 | 0 | 1 |
| 3.6 | 198.4 | 0 | 4 | 0 | 1 |
| 3.7 | 198.3 | 0 | 4.4 | 0 | 1 |
| 3.8 | 198.4 | 0 | 4 | 0 | 1 |
| 3.9 | 198.5 | 0 | 4.1 | 0 | 1 |
| 4 | 198.5 | 0 | 4 | 0 | 1 |
| 4.1 | 198.2 | 0 | 4.3 | 0 | 1 |
| 4.2 | 198.3 | 0 | 4 | 0 | 1 |
| 4.3 | 198.3 | 0 | 4 | 0 | 1 |
| 4.4 | 198.3 | 0 | 3.9 | 0 | 1 |
| 4.5 | 198.2 | 0 | 4 | 0 | 1 |
| 4.6 | 198.3 | 0 | 3.9 | 0 | 1 |
| 4.7 | 198.2 | 0 | 3.9 | 0 | 1 |
| 4.8 | 198.4 | 0 | 3.9 | 0 | 1 |
| 4.9 | 198.4 | 0 | 3.8 | 0 | 1 |
| 5 | 198.4 | 0 | 4.2 | 0 | 1 |
| 5.1 | 198.1 | 0 | 4.3 | 0 | 1 |
| 5.2 | 198.3 | 0 | 4.4 | 0 | 1 |
| 5.3 | 198.3 | 0 | 4.6 | 0 | 1 |
| 5.4 | 198.2 | 0 | 4.4 | 0 | 1 |
| 5.5 | 198.3 | 0 | 4.5 | 0 | 1 |
| 5.6 | 198 | 0 | 3.6 | 0 | 1 |
| 5.7 | 198.3 | 0 | 3.8 | 0 | 1 |
| 5.8 | 198.2 | 0 | 3.5 | 0 | 1 |

… (552 more rows in the original file)

**Sheet: TR-10**

| t\_s | PT1\_bar | ram\_mm | motor\_kW | DV1\_load | HOLD |
|---|---|---|---|---|---|
| 0 | 8.7 | 0 | 5.6 | 1 | 0 |
| 0.1 | 27.9 | 0 | 10.1 | 1 | 0 |
| 0.2 | 46.7 | 0 | 14.2 | 1 | 0 |
| 0.3 | 65.4 | 0 | 18.5 | 1 | 0 |
| 0.4 | 84.4 | 0 | 22.1 | 1 | 0 |
| 0.5 | 103 | 0 | 26.2 | 1 | 0 |
| 0.6 | 121.5 | 0 | 30.4 | 1 | 0 |
| 0.7 | 140.1 | 0 | 34.5 | 1 | 0 |
| 0.8 | 158.7 | 0 | 37.8 | 1 | 0 |
| 0.9 | 177.1 | 0 | 42.2 | 1 | 0 |
| 1 | 195.4 | 0 | 45.6 | 1 | 0 |
| 1.1 | 198.8 | 0 | 4.1 | 0 | 1 |
| 1.2 | 198.8 | 0 | 4.2 | 0 | 1 |
| 1.3 | 198.7 | 0 | 4.4 | 0 | 1 |
| 1.4 | 198.5 | 0 | 4.1 | 0 | 1 |
| 1.5 | 198.3 | 0 | 4 | 0 | 1 |
| 1.6 | 198.4 | 0 | 4.2 | 0 | 1 |
| 1.7 | 198.3 | 0 | 3.8 | 0 | 1 |
| 1.8 | 198.3 | 0 | 4 | 0 | 1 |
| 1.9 | 198.3 | 0 | 3.9 | 0 | 1 |
| 2 | 197.9 | 0 | 4 | 0 | 1 |
| 2.1 | 198 | 0 | 4 | 0 | 1 |
| 2.2 | 197.9 | 0 | 4.3 | 0 | 1 |
| 2.3 | 197.9 | 0 | 4.1 | 0 | 1 |
| 2.4 | 197.7 | 0 | 4.2 | 0 | 1 |
| 2.5 | 197.6 | 0 | 3.8 | 0 | 1 |
| 2.6 | 197.5 | 0 | 3.8 | 0 | 1 |
| 2.7 | 197.3 | 0 | 3.6 | 0 | 1 |
| 2.8 | 197.4 | 0 | 3.7 | 0 | 1 |
| 2.9 | 197.1 | 0 | 3.6 | 0 | 1 |
| 3 | 197.1 | 0 | 4.2 | 0 | 1 |
| 3.1 | 197.3 | 0 | 3.8 | 0 | 1 |
| 3.2 | 196.9 | 0 | 4 | 0 | 1 |
| 3.3 | 197.1 | 0 | 4.5 | 0 | 1 |
| 3.4 | 196.9 | 0 | 4.1 | 0 | 1 |
| 3.5 | 197 | 0 | 3.9 | 0 | 1 |
| 3.6 | 196.6 | 0 | 4 | 0 | 1 |
| 3.7 | 196.5 | 0 | 4.3 | 0 | 1 |
| 3.8 | 196.3 | 0 | 3.5 | 0 | 1 |
| 3.9 | 196.3 | 0 | 4.3 | 0 | 1 |
| 4 | 196.3 | 0 | 4 | 0 | 1 |
| 4.1 | 196.2 | 0 | 3.7 | 0 | 1 |
| 4.2 | 196.2 | 0 | 3.9 | 0 | 1 |
| 4.3 | 196 | 0 | 4.5 | 0 | 1 |
| 4.4 | 195.9 | 0 | 4.1 | 0 | 1 |
| 4.5 | 196.1 | 0 | 4.1 | 0 | 1 |
| 4.6 | 195.9 | 0 | 3.9 | 0 | 1 |
| 4.7 | 195.6 | 0 | 3.9 | 0 | 1 |
| 4.8 | 195.7 | 0 | 3.5 | 0 | 1 |
| 4.9 | 195.4 | 0 | 3.9 | 0 | 1 |
| 5 | 195.4 | 0 | 4.2 | 0 | 1 |
| 5.1 | 195.3 | 0 | 4.2 | 0 | 1 |
| 5.2 | 195.3 | 0 | 4 | 0 | 1 |
| 5.3 | 195.1 | 0 | 4.2 | 0 | 1 |
| 5.4 | 195.2 | 0 | 3.8 | 0 | 1 |
| 5.5 | 195.2 | 0 | 4.1 | 0 | 1 |
| 5.6 | 195 | 0 | 4 | 0 | 1 |
| 5.7 | 194.7 | 0 | 4.3 | 0 | 1 |
| 5.8 | 194.9 | 0 | 3.5 | 0 | 1 |

… (552 more rows in the original file)

## Prairie\_oil\_analysis\_26-12011.pdf

[Open the file](inputs/Prairie_oil_analysis_26-12011.pdf) · PDF, 3 KB

```
26-12011
Page 1
Prairie Fluid Laboratory
Used oil analysis   |   Fargo, ND
Customer
Longfellow Linen
Unit
PMX 40 press, hydraulic tank TK1, 700 L
Oil
ISO VG 46 anti-wear
Reported
12/8/2026
Test
Unit
3/18/2026
9/14/2026
12/2/2026
Lab no.
26-03117
26-09042
26-12011
Sampled by
Longfellow
Minnehaha
Shoreham
Viscosity 40 C
cSt
46.2
45.9
44.3
Acid number
mg KOH/g
0.35
0.41
0.68
Water, Karl Fischer
ppm
110
130
180
Particle count ISO 4406
18/16/13
19/17/14
23/21/17
Iron
ppm
6
7
10
Copper
ppm
7
9
46
Lead
ppm
1
1
1
Tin
ppm
0
0
1
Aluminum
ppm
1
1
2
Chromium
ppm
0
0
0
Silicon
ppm
6
7
15
Sodium
ppm
3
3
4
Zinc
ppm
412
405
372
Phosphorus
ppm
330
326
308
Remarks, 12/2/2026 sample
Particle count severe, four codes up on the previous sample. Copper abnormal. Copper can come from bronze pump
parts, inspect pump. Acid number rising, check operating temperature. Viscosity and water within limits. Microscope:
mostly fine dark particles, some fibers and bright flakes under 50 um.
Rosemary Li, analyst
```

## Press\_tests\_Sven\_Dec6.docx

[Open the file](inputs/Press_tests_Sven_Dec6.docx) · Word document, 37 KB

#### Press tests, Sunday Dec 6

Test block in, oil 46 to 49. HOLD TEST from the service menu, 200 bar, numbers are off the panel. Pipe temperatures with the IR gun at the end of each minute. 5 or 6 minutes between runs. I worked the ram up and down between runs like in production so it goes through the let-go each time.

| Run | Time  | Setup                    | 0 s | 15 s | 30 s | 45 s | 60 s | T2 pipe at V5 | PV1 neck | T1 pipe |
|-----|-------|--------------------------|-----|------|------|------|------|---------------|----------|---------|
| 1   | 10:12 | as is                    | 198 | 197  | 196  | 196  | 195  | 44            | 41       | 48      |
| 2   | 10:19 | as is                    | 198 | 186  | 173  | 161  | 150  | 54            | 41       | 48      |
| 3   | 10:25 | as is                    | 198 | 187  | 176  | 166  | 156  | 57            | 41       | 48      |
| 4   | 10:38 | B line open              | 198 | 197  | 196  | 196  | 195  | 47            | 41       | 48      |
| 5   | 10:44 | B line open              | 198 | 184  | 169  | 156  | 142  | 57            | 41       | 48      |
| 6   | 10:50 | B line open              | 198 | 188  | 178  | 168  | 159  | 58            | 41       | 48      |
| 7   | 11:02 | motor off once it was up | 198 | 185  | 172  | 160  | 148  | 58            | 41       | 47      |
| 8   | 11:08 | motor off once it was up | 198 | 197  | 196  | 195  | 194  | 48            | 41       | 46      |

B line: for runs 4 to 6 I took the ram-up hose off at the cylinder and put the open port into a bucket. About a cup came out when I opened it, nothing after that on any of the three. Hose went back on each time to lift the ram before the next run.

Saved the trend for runs 1 and 2 (TR-09 and TR-10).

Y5 coil 24.1 V when it should be on, 0 V when off. Coil 21 ohm. Swapped the Y5 and Y6 plugs to see, no difference, put them back.

Outside of the cylinder, hoses, fittings dry. Oil in TK1 at the mark.

My guess was the ram seals. Now I am not sure.

#### Pipe temperatures in production, Tue Dec 8, 2:35 pm, towels

Tank 60. RV1 body 78, T1 pipe 73, T2 pipe at V5 71, PV1 neck 56, case drain 67, cylinder barrel 51. Cooler water 4 in, 31 out, valve wide open.

Sven

## Shoreham\_service\_report\_and\_quote\_SFP-12-2608.pdf

[Open the file](inputs/Shoreham_service_report_and_quote_SFP-12-2608.pdf) · PDF, 4 KB

```
SFP-12-2608
Page 1
Shoreham Fluid Power
Hydraulic service and repair, Minneapolis   |   Service report and quotation SFP-12-2608
Customer
Longfellow Linen, attn. Nadia Bell
Visit
Wed 12/2/2026, 1:00 to 3:00 pm
Machine
Laundry press, Brandtner PMX 40
Technician
Matthew Ferguson
Complaint
Press does not reach pressure on towels and sheets. Worse when the oil is hot. Oil over-temperature, two-hour
warm-up pattern, loud squeal. Press has cut out on temperature once.
Findings
Check
Reading
Result
Pressing pressure at panel, towels, oil 51
C
247 bar, set 250
short
Pump case drain at that pressure, oil 51 C
5.5 L/min. Maker allows 5.3 at 247 bar
FAIL
Transducer PT1
4.00 mA, 0.0 bar with ram up. New 11/10
ok
Panel gauge G1
reads higher than the panel under load, same at zero.
Original gauge, glycerine gone
replace
Relief valve RV1
lead seal intact, not disturbed. Body hot
ok
Compensator PC
locknut tight, adjuster has travel left
ok
Pump noise
squeal at end of stroke
worn
Pump output flow
not measured, no flow meter on site
Oil
dark, hot. Sample sent to Prairie
see lab
Assessment
Classic worn piston pump. It holds up cold, and once the oil thins out the leakage past the pistons goes up and it
cannot make the last few bar. The heat is the same leakage. The hold pressure dropping off and the pump reloading
during the squeeze fits as well. With 31,000 hours on it the pump does not owe you anything.
Recommendation
Replace the pump. We can do it in your Sunday 12/20 window if ordered by 12/16. Until then, if it gets worse, the
compensator can go in another 1/4 turn.
Quotation
Item
USD
Axial piston pump 56 cc, new, with compensator
27,900
Coupling insert and bell housing gasket
1,140
Oil, ISO VG 46, 700 L
4,480
Panel gauge G1
185
Labor, two technicians, 14 h each
5,320
Freight
610
Total, plus tax
39,635
Valid to 12/16/2026. 50% with order. Pump is made to order and not returnable.
M. Ferguson
```

## submeter\_M07\_press\_hydraulics.csv

[Open the file](inputs/submeter_M07_press_hydraulics.csv) · CSV table, 150 KB

| Meter | M07 PRESS HYD PUMP MCC-2 |
|---|---|
| Interval | 15 min |
| Time | local |
| interval\_start | kWh |
| 09/28/2026 00:00 | 0.03 |
| 09/28/2026 00:15 | 0.03 |
| 09/28/2026 00:30 | 0.03 |
| 09/28/2026 00:45 | 0.04 |
| 09/28/2026 01:00 | 0.04 |
| 09/28/2026 01:15 | 0.04 |
| 09/28/2026 01:30 | 0.03 |
| 09/28/2026 01:45 | 0.03 |
| 09/28/2026 02:00 | 0.04 |
| 09/28/2026 02:15 | 0.04 |
| 09/28/2026 02:30 | 0.04 |
| 09/28/2026 02:45 | 0.03 |
| 09/28/2026 03:00 | 0.03 |
| 09/28/2026 03:15 | 0.04 |
| 09/28/2026 03:30 | 0.04 |
| 09/28/2026 03:45 | 0.03 |
| 09/28/2026 04:00 | 0.03 |
| 09/28/2026 04:15 | 0.03 |
| 09/28/2026 04:30 | 0.03 |
| 09/28/2026 04:45 | 0.03 |
| 09/28/2026 05:00 | 0.94 |
| 09/28/2026 05:15 | 1.02 |
| 09/28/2026 05:30 | 1.02 |
| 09/28/2026 05:45 | 1.08 |
| 09/28/2026 06:00 | 1.07 |
| 09/28/2026 06:15 | 1.14 |
| 09/28/2026 06:30 | 1.16 |
| 09/28/2026 06:45 | 1.18 |
| 09/28/2026 07:00 | 1.15 |
| 09/28/2026 07:15 | 1.17 |
| 09/28/2026 07:30 | 1.1 |
| 09/28/2026 07:45 | 0.95 |
| 09/28/2026 08:00 | 1.05 |
| 09/28/2026 08:15 | 1.05 |
| 09/28/2026 08:30 | 1.05 |
| 09/28/2026 08:45 | 1.07 |
| 09/28/2026 09:00 | 1.1 |
| 09/28/2026 09:15 | 1.12 |
| 09/28/2026 09:30 | 1.18 |
| 09/28/2026 09:45 | 1.16 |
| 09/28/2026 10:00 | 1.18 |
| 09/28/2026 10:15 | 1.17 |
| 09/28/2026 10:30 | 1.18 |
| 09/28/2026 10:45 | 1.15 |
| 09/28/2026 11:00 | 1.16 |
| 09/28/2026 11:15 | 1.04 |
| 09/28/2026 11:30 | 0.73 |
| 09/28/2026 11:45 | 1.12 |
| 09/28/2026 12:00 | 1.1 |
| 09/28/2026 12:15 | 1.11 |
| 09/28/2026 12:30 | 0.95 |
| 09/28/2026 12:45 | 0.95 |
| 09/28/2026 13:00 | 1.17 |
| 09/28/2026 13:15 | 1.16 |
| 09/28/2026 13:30 | 1.15 |
| 09/28/2026 13:45 | 0.93 |

… (6,952 more rows in the original file)
