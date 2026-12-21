# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_Bulletin\_PB-26-11\_Series\_40\_Retirement.pdf

[Open the file](inputs/Corvane_Bulletin_PB-26-11_Series_40_Retirement.pdf) · PDF, 4 KB

```
CORVANE Dosing Technologies
Distributor Bulletin
PB-26-11  |  August 24, 2026  |  For distributor use
Page 1
Product Bulletin PB-26-11
Series 40 retirement and CDX Series release
Date
August 24, 2026
To
Authorized distributors, Midwest region
From
David Dixon, Regional Sales Manager, Midwest, ddixon@corvanedosing.com
Documents
DS-CDX-02, IOM-CDX-01, CR-12
The Series 40 has been in production since 1998. Its solenoid and circuit board suppliers are ending production, and we are
retiring the series. The CDX Series takes its place.
Dates
Event
Date
CDX order entry opens
September 14, 2026
CDX ships, PCV, PCE and PFT liquid ends
From October 5, 2026
CDX ships, SST liquid ends
From November 16, 2026
Last day to order Series 40 pumps
October 30, 2026
Last Series 40 shipments
December 18, 2026
Series 40 liquid end and diaphragm kits
Available through December 31, 2031
Series 40 circuit boards and solenoids
While stock lasts. Not expected past mid-2027
Last-time orders are firm and non-returnable. No minimum quantity.
Nominal size match
Series 40
Nominal CDX size
Note
4005
CDX060
To 230 psi. There is no CDX above 230 psi
4010
CDX060
4020
CDX160
4040
CDX160 or CDX400
Depends on duty. CDX160 gives less flow than a 4040; CDX400 holds less
pressure
4080
CDX400
This table matches catalog ratings only. It does not allow for viscosity, degassing heads or the actual duty. Size every replacement by the steps in
DS-CDX-02.
Points to know before the first orders
• NSF/ANSI/CAN 61. PCV, PCE and PFT liquid ends with the standard head are listed. The D head is still in test and we
expect the listing in the first quarter of 2027. Until it is issued, do not supply a D head for drinking water. Series 40
degassing heads remain listed and can be ordered up to the last order date.
• PVDF with FKM seals is gone. Series 40 KV liquid ends are replaced by PFT, PVDF with PTFE seals. PFT suits every
chemical KV was rated for, and several it was not.
• Acrylic heads are gone. PCV is the replacement. The wetted seals are the same.
• Voltage. One pump covers 115 and 230 V. Order the plug to suit the outlet.
• Switched outlets. Series 40 pumps could be started and stopped by a controller's powered outlet. CDX pumps must not
be. See IOM-CDX-01, section 3.
• Signal settings. Pulse and 4-20 mA settings do not carry over from Series 40 and must be entered at start-up. See
IOM-CDX-01, section 4.
Orders already placed for Series 40 will ship as entered. Demonstration pumps, CDX160-A-PCV-S-U, go out to stocking
distributors the week of September 28.
```

## Corvane\_CDX\_Manual\_IOM-CDX-01.pdf

[Open the file](inputs/Corvane_CDX_Manual_IOM-CDX-01.pdf) · PDF, 12 KB

```
--- page 1 of 3 ---
CORVANE Dosing Technologies
Installation, Operation and Maintenance
IOM-CDX-01 Rev. A  |  July 2026  |  Corvane Dosing Technologies, Racine, WI
Page 1
CDX Series metering pumps
Installation, Operation and Maintenance, IOM-CDX-01, Rev. A, July 2026
Sizes CDX060, CDX160, CDX400. Control versions B, P and A.
Section
Subject
1
Safety
2
Mounting and piping
3
Electrical and signal connections
4
Operation
5
Viscous liquids: SlowStroke mode
6
Automatic degassing head
7
Maintenance
8
Alarms and troubleshooting
1 Safety
• Disconnect power and relieve discharge pressure before opening the liquid end.
• Wear gloves and eye protection suited to the chemical being pumped. Read its safety data sheet.
• Flush the head with water before changing from one chemical to another. Never let hypochlorite and acid meet in the
head or the tank.
• The pump is not for flammable liquids and is not rated for hazardous areas.
• Fit a relief valve in the discharge line where a blocked line could exceed the rating of the tubing or piping. The
overpressure alarm is not a safety device.
2 Mounting and piping
2.1 Location. Mount the pump upright on a level shelf, wall bracket or tank top, with the suction and discharge valves
vertical. Ambient temperature 32 to 113 F. Keep out of direct sunlight. Outdoors, fit sun cover CX-SC. Long exposure
without it clouds the display and hardens the keypad.
2.2 Base plate. Screw the plate to the support, set the pump on it and push back until it clicks. The hole pattern is 3.35 x
4.75 in. To use the holes left by a Series 40 pump, fit adapter plate CX-BP40 first.
2.3 Suction side. Keep the line short and rising all the way to the pump. Set the foot valve about 2 in above the tank
bottom. Flooded suction is preferred for off-gassing and viscous liquids.
2.4 Discharge side. The pump needs at least 15 psi between suction and discharge. With less, or where the tank sits
above the injection point, fit a backpressure or anti-siphon valve. The injection valve supplied in the installation kit opens
at about 10 psi and does not count as an anti-siphon device.
2.5 Replacing a Series 40 pump. The existing foot valve, injection valve and tubing can stay when the tubing size is the
same and the materials suit the chemical. When either is wrong, use a new installation kit in the CDX size and liquid end.
Tubing sizes:
Series 40
Tubing
CDX
Tubing
4005, 4010, 4020
1/4 x 3/8 in
CDX060, CDX160
1/4 x 3/8 in
4040, 4080
3/8 x 1/2 in
CDX400
3/8 x 1/2 in
4005, 4010 with SS head
1/4 in FNPT
CDX060, CDX160 with SST head
1/4 in FNPT
3 Electrical and signal connections
3.1 Power. Connect to an outlet that stays live. The pump accepts 100-240 VAC without adjustment.

--- page 2 of 3 ---
CORVANE Dosing Technologies
Installation, Operation and Maintenance
IOM-CDX-01 Rev. A  |  July 2026  |  Corvane Dosing Technologies, Racine, WI
Page 2
3.2 Do not use the power supply to start and stop the pump. Each power-up runs a drive reference cycle of about 12
seconds, during which nothing is dosed, and repeated cycling shortens the life of the drive. Do not switch power more
than three times an hour. Where a controller switches the pump on and off, use the external stop input. Version B has no
external stop input; use P or A.
3.3 Controllers with switched 120 V outlets. Plug interposing relay CX-IR-120 into the switched outlet and its M12 lead
into the pump signal input. The relay holds the stop contact closed while the outlet is dead and opens it when the outlet is
live. The pump then runs only when the controller calls for it. Set External Stop to closed = stop (factory setting).
Socket
Pin / lead
Function
Data
Signal input, M12 5-pin
1 brown
4-20 mA input (+)
Load 22 ohm. Version A only
2 white
External stop
Dry contact, 5 V, 2 mA
3 blue
Common
For all inputs
4 black
Pulse input
Dry contact or open collector, min. 5 ms, max.
50 pulses/s
5 gray
+5 V
Max. 5 mA
Level input, M8 4-pin
1 / 2 / 3
Low level / empty / common
Dry contact. Closed = alarm (factory setting)
Outputs, M12 4-pin
1-4
Relay 1 and relay 2 contacts
30 V DC, 0.5 A max. Version A only
Relay contacts are for low-voltage circuits only. Do not connect 120 V.
3.4 Series 40 float switches. The two-pin plug of a Series 40 float switch does not fit the CDX level input. Use adapter
CX-LV-ADP. Version B has no level input.
4 Operation
4.1 First start. Choose language and units, open the manual vent valve half a turn, hold the 100% key until liquid runs
bubble-free from the vent, close the vent. Set the flow.
4.2 Manual mode. Turn the wheel to the flow wanted, in gph. The flow shown is the flow delivered; no chart or drawdown
is needed to convert percent speed and percent stroke. Corvane recommends a calibration drawdown at start-up and
after each diaphragm change. Enter the measured volume in Setup > Calibration.
4.3 Pulse mode (P, A). The pump doses a set volume for each contact closure, whatever the pulse rate. Setting range
0.001 to 25 mL per pulse. Factory setting 0.100 mL per pulse. Series 40 pumps gave one full stroke, at the stroke length
set on the knob, for each pulse. A CDX taking over the signal must be given the same volume per pulse: Series 40 stroke
volume x stroke length % x multiplier, or ÷ divider.
4.4 Analog mode (A). Flow follows a 4-20 mA signal along a straight line between two points. Factory setting: 4 mA = 0,
20 mA = maximum capacity of the pump.
Size
Flow at 12 mA, factory setting
Flow at 20 mA, factory setting
CDX060
0.30 gph
0.60 gph
CDX160
0.80 gph
1.60 gph
CDX400
2.00 gph
4.00 gph
CDX060 with D head
0.225 gph
0.45 gph
CDX160 with D head
0.60 gph
1.20 gph
When the pump replaces one with a different maximum capacity, change the 20 mA point to the flow the old pump gave at 20 mA (Setup >
Analog > Scale). Otherwise the same signal gives a different dose.
4.5 Batch and timer (A). Batch: one set volume per pulse or key press, 0.001 to 99 gal. Timer: daily or weekly program,
up to 16 events.
4.6 External stop. Stop overrides every mode. Pulses received while stopped are ignored unless Memory is switched on.

--- page 3 of 3 ---
CORVANE Dosing Technologies
Installation, Operation and Maintenance
IOM-CDX-01 Rev. A  |  July 2026  |  Corvane Dosing Technologies, Racine, WI
Page 3
5 Viscous liquids: SlowStroke mode
Above 50 cP the suction stroke has to be slowed so the head can fill. Turn on SlowStroke in Setup and choose the step
from the table. Maximum capacity drops as shown. Pressure rating does not change. Available on all control versions,
with S heads only.
Viscosity at pumping temperature
SlowStroke
CDX060
CDX160
CDX400
up to 50 cP
Off
0.60 gph
1.60 gph
4.00 gph
51 to 300 cP
Step 1
0.30 gph
0.80 gph
2.00 gph
301 to 800 cP
Step 2
0.15 gph
0.40 gph
1.00 gph
above 800 cP
Not suitable
-
-
-
The 85% sizing allowance in the data sheet applies to these figures as well. Flooded suction is required in Step 2.
6 Automatic degassing head
The D head carries a second, smaller discharge valve that returns gas and a little liquid to the tank. Run the vent line (1/4
x 3/8 in tubing) back to the top of the tank, above liquid level and without dips. Never plug it or connect it to the discharge.
Maximum capacity and pressure are lower than with the S head; see DS-CDX-02. After a head change from S to D, or D
to S, select the head in Setup so that the displayed flow stays correct.
7 Maintenance
Interval
Work
Weekly
Check for leaks at the head and at the drain hole behind it. Liquid at the drain hole means a broken
diaphragm: stop the pump
Every 3 months
Clean foot valve strainer. Check head screws, 35 in-lb, crosswise
Yearly or 8,000 h
Replace diaphragm, valve seats and balls with a wear kit (CX-WK-size-liquid end). Reset the service
counter
After any diaphragm
change
Calibrate with a drawdown
Series 40 diaphragms and valve cartridges do not fit CDX heads.
8 Alarms and troubleshooting
Display
Cause
Remedy
OVERPRESSURE (red)
Discharge valve shut, injection valve scaled,
pressure above rating
Open or clean the line. Check pressure against the
rating
EMPTY TANK (red)
Empty contact made
Refill. The pump restarts by itself
LOW LEVEL (yellow)
Low contact made
Refill soon. The pump keeps running
EXT STOP (green, flashing)
Stop contact closed
Normal when the controller is not calling. If not,
check wiring
SIGNAL < 2 mA (red)
Broken or reversed 4-20 mA loop
Check polarity, pins 1 and 3
SERVICE (yellow)
Diaphragm hours reached
Fit wear kit and reset
Runs, no flow
Air in head, suction leak, foot valve blocked
Open vent, prime at 100%, check suction fittings
Feeds too much
No back pressure, siphoning, or analog scale
left at factory setting
Fit backpressure valve. Check Setup > Analog >
Scale
Feeds too little
Viscous liquid without SlowStroke, worn valves,
wrong mL per pulse
Set SlowStroke, fit wear kit, check pulse setting
```

## Corvane\_CDX\_Series\_Data\_Sheet\_DS-CDX-02.pdf

[Open the file](inputs/Corvane_CDX_Series_Data_Sheet_DS-CDX-02.pdf) · PDF, 62 KB

```
--- page 1 of 3 ---
CORVANE Dosing Technologies
CDX Series Data Sheet
DS-CDX-02  |  August 2026  |  Corvane Dosing Technologies, Racine, WI  |  Specifications subject to change
Page 1
CDX Series
Stepper-driven diaphragm metering pumps, 0.0006 to 4.0 gph, to 230 psi
The CDX Series replaces the solenoid-driven Series 40. A stepper motor drives the diaphragm through a full-length stroke at
every setting and varies the speed of the discharge stroke to set the flow. The operator enters the flow in gph, mL/h or L/h and
the pump delivers it. There is no stroke-length knob and no speed knob.
• Full stroke length at all settings: better priming and steadier feed at low rates
• Turndown 1,000:1 on every size
• Nearly continuous discharge; suction stroke is always fast, discharge stroke fills the rest of the cycle
• Universal supply, 100-240 VAC, 50/60 Hz. Only the plug changes
• Display turns red on alarm, yellow on warning, green when running
• Three-year warranty on drive and liquid end, excluding wear parts
Capacity and pressure
Size
Max capacity,
gph
Max capacity,
L/h
Max pressure,
psi (bar)
Stroke
volume, mL
Tubing, ID x
OD
Max suction
lift, ft
CDX060
0.60
2.27
230 (16)
0.81
1/4 x 3/8 in
13
CDX160
1.60
6.06
145 (10)
1.75
1/4 x 3/8 in
13
CDX400
4.00
15.1
58 (4)
4.40
3/8 x 1/2 in
10
CDX060 with D head
0.45
1.70
145 (10)
0.81
1/4 x 3/8 in
6
CDX160 with D head
1.20
4.54
100 (7)
1.75
1/4 x 3/8 in
6
Capacities are for liquids up to 50 cP. Thicker liquids run in SlowStroke mode at reduced maximum capacity; see IOM-CDX-01, section 5. SST heads
have 1/4 in FNPT ports in both sizes offered.
Capacity does not fall off with pressure up to the rated limit. The pump stops on overpressure alarm above it.

--- page 2 of 3 ---
CORVANE Dosing Technologies
CDX Series Data Sheet
DS-CDX-02  |  August 2026  |  Corvane Dosing Technologies, Racine, WI  |  Specifications subject to change
Page 2
Control versions
Function
B Basic
P Pulse
A Advanced
Manual setting in gph, mL/h, L/h
Yes
Yes
Yes
SlowStroke mode
Yes
Yes
Yes
External stop input (dry contact)
No
Yes
Yes
Pulse input, mL per pulse
No
Yes
Yes
4-20 mA input, scalable
No
No
Yes
Batch and timed dosing
No
No
Yes
4-20 mA output
No
No
Yes
Low-level / empty-tank input
No
Yes
Yes
Relay outputs (2)
No
No
Yes
Display
2-line text
Graphic
Graphic
Liquid ends
Code
Head and fittings
Seals
Valve balls
Diaphragm
Sizes, S head
Sizes, D head
PCV
PVC
FKM
Ceramic
PTFE
060, 160, 400
060, 160
PCE
PVC
EPDM
Ceramic
PTFE
060, 160, 400
-
PFT
PVDF
PTFE
Ceramic
PTFE
060, 160, 400
060, 160
SST
316 stainless
PTFE
316 stainless
PTFE
060, 160
-
The clear acrylic head offered on Series 40 is not offered on CDX. The PVC head is opaque gray.
D head (automatic degassing). Vents gas through a side port back to the supply tank. Corvane recommends it for any liquid
marked off-gassing in the Chemical Resistance Guide CR-12. Use up to 50 cP. Needs a vent return line to the tank.
How to choose a size
1. Take the highest flow the application needs, not the average.
2. Check the viscosity. Above 50 cP use the SlowStroke capacity from IOM-CDX-01, section 5.
3. Choose the smallest size whose capacity covers the highest flow at no more than 85% of maximum, with the head fitted,
and whose pressure rating covers the discharge pressure.
4. Choose liquid end materials rated A or B in CR-12 for head, seals and balls.
Model number
CDX160 - A - PCV - S - U
Position
Code
Meaning
1 Size
CDX060 / CDX160 / CDX400
0.60 gph, 230 psi / 1.60 gph, 145 psi / 4.00 gph, 58 psi
2 Control
B / P / A
Basic / Pulse / Advanced
3 Liquid end
PCV / PCE / PFT / SST
See liquid ends table
4 Head
S / D
Standard, with manual vent valve / Automatic degassing
5 Plug
U / H
NEMA 5-15P, 115 V / NEMA 6-15P, 230 V

--- page 3 of 3 ---
CORVANE Dosing Technologies
CDX Series Data Sheet
DS-CDX-02  |  August 2026  |  Corvane Dosing Technologies, Racine, WI  |  Specifications subject to change
Page 3
Accessories
Part no.
Description
For
CX-CB5-2
Signal cable, M12 5-pin to bare leads, 6.5 ft. Carries pulse, 4-20 mA in and external
stop
P, A
CX-CB5-5
Same, 16 ft
P, A
CX-CB4-2
Output cable, M12 4-pin to bare leads, 6.5 ft. Relays and 4-20 mA out
A
CX-LV-ADP
Adapter, Series 40 float switch plug to CDX M8 level input
P, A
CX-IR-120
Interposing relay. Plugs into a 120 V switched outlet; dry contact and M12 lead to
pump signal input
P, A
CX-BP40
Mounting adapter plate, CDX to Series 40 hole pattern, all Series 40 sizes
All
CX-SC
Sun cover, UV-stable, clips over control face
All
CX-IK-38-PCV / -PCE / -PFT
Installation kit: foot valve, injection valve, tubing, 1/4 x 3/8 in
060, 160
CX-IK-12-PCV / -PCE / -PFT
Installation kit, 3/8 x 1/2 in
400
CX-IK-SST
Installation kit, 316 SS, 1/4 in NPT
060, 160 SST
CDX ships as pump, base plate, 6.5 ft power cord and quick guide. Foot valve, injection valve and tubing are in the installation kit and are not included
with the pump. Signal cables are not included.
General specifications
Item
Value
Supply
100-240 VAC +/-10%, 50/60 Hz, 24 W max
Ambient temperature
32 to 113 F (0 to 45 C)
Liquid temperature
32 to 122 F; 160 and 400 PVC heads to 104 F at full pressure
Enclosure
IP65, NEMA 4X. Keep out of direct sunlight or fit CX-SC
Repeatability
+/-1%
Weight
5.3 lb plastic heads, 7.9 lb SST
Listings
cULus; CE. NSF/ANSI/CAN 61 for PCV, PCE and PFT with S head. D head listing pending. SST not listed
Dimensions
1.60 gph
4.7"
7.1"
FRONT
7.6"
SIDE
discharge
suction
3.35"
4.75"
BASE HOLES (4x)
CDX060 and CDX160 shown. CDX400 is 8.0 in deep; base holes are the same. All holes 0.26 in. Hole pattern differs from Series 40.
```

## Corvane\_Chemical\_Resistance\_Guide\_CR-12.pdf

[Open the file](inputs/Corvane_Chemical_Resistance_Guide_CR-12.pdf) · PDF, 7 KB

```
CORVANE Dosing Technologies
Chemical Resistance Guide
CR-12  |  June 2026  |  Corvane Dosing Technologies, Racine, WI
Page 1
Chemical Resistance Guide CR-12
Wetted materials for Series 40 and CDX liquid ends, 68 to 104 F
Rating
Meaning
A
Excellent. Little or no effect
B
Good. Minor effect; suitable for continuous service
C
Limited. Swelling, softening or corrosion over time; not for continuous service
D
Not recommended
Chemical
cP at 68 F
Off-gassing
PVC
PVDF
Acrylic
316
SS
FKM
EPDM
PTFE
Ceramic
Acetic acid 50%
2
B
A
C
B
D
B
A
A
Aluminum sulfate 48%
15
A
A
A
C
A
A
A
A
Aqua ammonia 19%
1
A
B
C
A
D
A
A
A
Citric acid 50%
8
A
A
B
B
A
A
A
A
Emulsion polymer, neat
300-1,500*
A
A
B
A
A
D
A
A
Ferric chloride 40%
12
A
A
B
D
A
A
A
A
Ferrous sulfate 20%
2
A
A
B
B
A
A
A
A
Hydrochloric acid 31%
2
A
A
B
D
A
B
A
A
Hydrochloric acid 37%
2
B
A
C
D
B
C
A
A
Hydrogen peroxide 35%
1
Yes
A
A
C
B
B
B
A
A
Isothiazolinone biocide 1.5%
1
A
A
B
B
A
A
A
A
Neutralizing amine blend (boiler)
3
C
C
D
A
D
B
A
A
Ortho/polyphosphate blend
10
A
A
A
B
A
A
A
A
Peracetic acid 15%
2
Yes
B
A
D
B
D
C
A
A
Phosphoric acid 75%
22
A
A
B
B
A
B
A
A
Potassium permanganate 4%
1
A
A
B
A
B
A
A
A
Sodium bisulfite 38%
4
A
A
B
B
A
A
A
A
Sodium hydroxide 25%
10
A
C
B
A
C
A
A
A
Sodium hydroxide 50%
80
A
D
C
A
D
A
A
A
Sodium hypochlorite 12.5%
3
Yes
A
A
B
D
A
B
A
A
Sodium hypochlorite 5.25%
2
A
A
B
D
A
B
A
A
Sodium sulfite 15%
2
A
A
A
A
A
A
A
A
Sulfuric acid 35%
2
A
A
B
D
A
B
A
A
Sulfuric acid 93%
23
D
A
D
C
A
D
A
A
Tower inhibitor,
phosphonate/azole
6
A
A
B
B
B
A
A
A
* Varies by product. Use the polymer supplier's figure.
Seals are FKM, EPDM or PTFE by liquid end. Balls are ceramic (99.5% alumina) or 316 stainless. All diaphragms are
PTFE-faced. Off-gassing liquids release gas in the suction line and head and can cause loss of prime; Corvane recommends
the automatic degassing head for them.
Ratings come from material suppliers' data and field experience. Temperature, concentration and contaminants all change them. Where a chemical is
a blend, confirm with its manufacturer.
```

## Corvane\_Series\_40\_Catalog\_Sheet\_40-100F.pdf

[Open the file](inputs/Corvane_Series_40_Catalog_Sheet_40-100F.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CORVANE Dosing Technologies
Series 40
40-100 Rev. F  |  03/2017  |  Corvane Dosing Technologies, Racine, WI
Page 1
Series 40 Metering Pumps
Solenoid-driven diaphragm pumps. Catalog sheet 40-100, Rev. F, March 2017
The Series 40 is a simple, rugged feed pump for water treatment and process chemicals. Set output with two knobs: stroke
speed (5 to 100 strokes per minute) and stroke length (20 to 100%). Combined turndown 50:1.
Size
Max gph
Max psi
Max strokes/min
mL per stroke at 100% length
Tubing, ID x OD
4005
0.25
250
100
0.16
1/4 x 3/8 in
4010
0.50
150
100
0.32
1/4 x 3/8 in
4020
1.00
110
100
0.63
1/4 x 3/8 in
4040
2.00
75
100
1.26
3/8 x 1/2 in
4080
4.00
30
100
2.52
3/8 x 1/2 in
Degassing head (D): maximum output is 0.20 gph for 4005, 0.40 gph for 4010 and 0.80 gph for 4020. Not made for 4040 or 4080.
Part number
4020 - PVD - 1A
Position
Code
Meaning
Size
4005 to 4080
See table above
Liquid end
PV
PVC head and fittings, FKM seals, ceramic balls
PE
PVC head and fittings, EPDM seals, ceramic balls
KV
PVDF head and fittings, FKM seals, ceramic balls
AV
Clear acrylic head, PVC fittings, FKM seals, ceramic balls
SS
316 stainless head, PTFE seals, 316 balls, 1/4 in FNPT. Sizes 4005 and 4010
add D
Automatic degassing head, PV and KV only, sizes 4005 to 4020
Voltage
1 / 2
115 VAC, 60 Hz / 230 VAC, 50-60 Hz
Control
M
Manual. Speed and stroke knobs, float switch input
P
Manual plus external pulse: one stroke per dry-contact closure, multiply or divide 1 to 99, float
switch input
A
Manual, pulse and 4-20 mA: 4 mA = 0, 20 mA = 100 strokes per minute, float switch input
Specifications
Item
Value
Viscosity
To 500 cP. 4040 and 4080 to 1,000 cP at reduced speed
Suction lift
5 ft
Ambient temperature
14 to 122 F
Enclosure
NEMA 4X, fiberglass-filled polypropylene. Suitable outdoors
Accuracy
+/-3% of full scale at constant pressure
Power
1.2 A peak at 115 V, 45 W average. May be started and stopped by switching the supply
Signal connection
5-pin DIN plug on 6 ft cable, supplied with P and A
Listings
UL; NSF/ANSI 61 for PV, PE and KV, with standard and D heads
Warranty
Two years
Supplied with
Foot valve, injection valve and 20 ft of tubing

--- page 2 of 2 ---
CORVANE Dosing Technologies
Series 40
40-100 Rev. F  |  03/2017  |  Corvane Dosing Technologies, Racine, WI
Page 2
Dimensions
SPEED
STROKE
5.2"
6.4"
FRONT
8.3"
SIDE
discharge
suction
4.00"
5.50"
BASE HOLES (4x)
All sizes. Four 0.28 in slots, 4.0 x 5.5 in.
```

## Series\_40\_installed\_base\_2026-09-10.xlsx

[Open the file](inputs/Series_40_installed_base_2026-09-10.xlsx) · Excel workbook, 11 KB

**Sheet: Installed base**

| Wolcott Process Supply, Inc.  -  Corvane Series 40 installed base |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order history export 09/10/2026. Application columns H-N from field survey, July-August 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Acct | Customer | City | Pump tag | Corvane P/N | Qty | Chemical | Peak gph | Disch psi | Control | Float switch | Drinking water | Rep | Last SO | Shipped |
| 1 | 10418 | Fulton Cold Storage LLC | Chicago | CT-1 INH | 4010-PV-1M | 1 | Tower inhibitor, phosphonate/azole | 0.3 | 45 | OUTLET | N | N | JA | SO-48213 | 2022-05-11 |
| 2 | 10418 | Fulton Cold Storage LLC | Chicago | CT-1 BLCH | 4010-PVD-1M | 1 | Sodium hypochlorite 12.5% | 0.25 | 45 | OUTLET | N | N | JA | SO-48213 | 2022-05-11 |
| 3 | 10418 | Fulton Cold Storage LLC | Chicago | CT-1 BIO | 4005-PV-1M | 1 | Isothiazolinone biocide 1.5% | 0.12 | 45 | OUTLET | N | N | JA | SO-51077 | 2023-04-03 |
| 4 | 10127 | Village of Harwick Water Dept | Harwick | WELL 3 CL2 | 4020-PVD-1A | 2 | Sodium hypochlorite 12.5% | 0.7 | 65 | MA | Y | Y | VH | SO-46650 | 2021-09-20 |
| 5 | 10127 | Village of Harwick Water Dept | Harwick | WELL 3 PO4 | 4010-PV-1A | 1 | Ortho/polyphosphate blend | 0.35 | 65 | MA | Y | Y | VH | SO-46650 | 2021-09-20 |
| 6 | 10127 | Village of Harwick Water Dept | Harwick | BOOSTER 2 | 4010-PVD-1P | 1 | Sodium hypochlorite 12.5% | 0.2 | 80 | PULSE | N | Y | VH | SO-52390 | 2023-10-17 |
| 7 | 10233 | Village of Brantwood | Brantwood | PO4-1 | 4020-PV-1P | 1 | Ortho/polyphosphate blend | 0.6 | 70 | PULSE | N | Y | VH | SO-44871 | 2020-12-02 |
| 8 | 10233 | Village of Brantwood | Brantwood | PH-1 | 4020-PE-1A | 1 | Sodium hydroxide 25% | 0.8 | 70 | MA | Y | Y | VH | SO-53902 | 2024-06-25 |
| 9 | 10561 | Cermak Plating &amp; Anodizing | Cicero | WW NAOH | 4020-PE-1A | 1 | Sodium hydroxide 50% | 0.6 | 25 | MA | N | N | JA | SO-50118 | 2022-11-08 |
| 10 | 10561 | Cermak Plating &amp; Anodizing | Cicero | WW H2SO4 | 4010-KV-1A | 1 | Sulfuric acid 93% | 0.2 | 25 | MA | N | N | JA | SO-50118 | 2022-11-08 |
| 11 | 10561 | Cermak Plating &amp; Anodizing | Cicero | CR RED | 4040-PV-1A | 1 | Sodium bisulfite 38% | 1.6 | 25 | MA | Y | N | JA | SO-47702 | 2022-02-14 |
| 12 | 10561 | Cermak Plating &amp; Anodizing | Cicero | SCRUB 2 | 4010-PV-1M | 1 | Sodium hydroxide 25% | 0.3 | 25 | CONT | N | N | JA | SO-45119 | 2021-01-28 |
| 13 | 10604 | Archer Avenue Dairy | Chicago | PAA-1 | 4005-KVD-1P | 1 | Peracetic acid 15% | 0.1 | 40 | PULSE | Y | N | MD | SO-52844 | 2024-01-09 |
| 14 | 10604 | Archer Avenue Dairy | Chicago | BLR AMINE | 4005-SS-1M | 1 | Neutralizing amine blend (boiler) | 0.15 | 125 | CONT | N | N | MD | SO-43390 | 2020-03-16 |
| 15 | 10604 | Archer Avenue Dairy | Chicago | WW NAOH | 4010-PE-1A | 1 | Sodium hydroxide 50% | 0.4 | 30 | MA | N | N | MD | SO-51966 | 2023-08-01 |
| 16 | 10604 | Archer Avenue Dairy | Chicago | CIP ACID | 4020-PV-1M | 2 | Phosphoric acid 75% | 0.8 | 30 | CONT | Y | N | MD | SO-51966 | 2023-08-01 |
| 17 | 10322 | Kinzie Paperboard Co | Chicago | BLR 2 SO3 | 4005-SS-1M | 1 | Sodium sulfite 15% | 0.15 | 240 | CONT | N | N | JA | SO-46007 | 2021-06-10 |
| 18 | 10322 | Kinzie Paperboard Co | Chicago | POLY 1 | 4080-AV-1M | 1 | Emulsion polymer, neat | 0.8 | 20 | CONT | N | N | JA | SO-49225 | 2022-08-30 |
| 19 | 10322 | Kinzie Paperboard Co | Chicago | ALUM 1 | 4040-PV-1A | 1 | Aluminum sulfate 48% | 1.8 | 70 | MA | Y | N | JA | SO-49225 | 2022-08-30 |
| 20 | 10322 | Kinzie Paperboard Co | Chicago | WHITEWTR | 4020-PVD-1P | 1 | Sodium hypochlorite 12.5% | 0.6 | 50 | PULSE | N | N | JA | SO-54410 | 2024-09-12 |
| 21 | 10280 | Addison Fork Sanitary District | Elmhurst | FECL 1/2 | 4080-PV-1A | 2 | Ferric chloride 40% | 3 | 20 | MA | Y | N | VH | SO-47155 | 2021-11-22 |
| 22 | 10280 | Addison Fork Sanitary District | Elmhurst | DECHLOR | 4040-PV-1A | 1 | Sodium bisulfite 38% | 1.1 | 65 | MA | Y | N | VH | SO-50731 | 2023-02-21 |
| 23 | 10719 | Halsted Linen Service | Chicago | NEUT-1 | 4020-KV-2A | 1 | Sulfuric acid 93% | 0.9 | 35 | MA | N | N | MD | SO-48940 | 2022-07-19 |
| 24 | 10719 | Halsted Linen Service | Chicago | H2O2 | 4010-KVD-2P | 1 | Hydrogen peroxide 35% | 0.35 | 40 | PULSE | Y | N | MD | SO-48940 | 2022-07-19 |
| 25 | 10835 | Lakefront Athletic Club | Chicago | POOL ACID | 4010-PV-1M | 1 | Hydrochloric acid 31% | 0.3 | 25 | OUTLET | N | N | MD | SO-53377 | 2024-03-27 |
| 26 | 10835 | Lakefront Athletic Club | Chicago | POOL CL2 | 4020-PVD-1M | 1 | Sodium hypochlorite 12.5% | 0.75 | 25 | OUTLET | N | N | MD | SO-53377 | 2024-03-27 |
| 27 | 10790 | Thornfield Water Park | Tinley Park | WAVE ACID | 4040-PV-1A | 1 | Hydrochloric acid 31% | 1.6 | 25 | MA | N | N | MD | SO-54021 | 2024-05-06 |
| 28 | 10902 | Ravenswood Data Partners | Chicago | CT-A INH | 4005-AV-1A | 2 | Tower inhibitor, phosphonate/azole | 0.12 | 50 | MA | Y | N | JA | SO-55118 | 2025-02-18 |
| 29 | 10902 | Ravenswood Data Partners | Chicago | CT-A BIO | 4010PV1P | 1 | Isothiazolinone biocide 1.5% | 0.2 | 50 | PULSE | N | N | JA | SO-55118 | 2025-02-18 |
| 30 | 10466 | Bronzeville Medical Campus | Chicago | BLR AMINE | 4010-SS-1P | 1 | Neutralizing amine blend (boiler) | 0.25 | 140 | PULSE | N | N | MD | SO-50902 | 2023-03-14 |
| 31 | 10958 | Elston Fine Chemicals | Chicago | R-4 HCL | 4010-KV-1A | 1 | Hydrochloric acid 37% | 0.4 | 90 | MA | N | N | JA | SO-54876 | 2024-12-03 |
| 32 | 10377 | Torrence Tank Wash Inc | Chicago | BAY 1 | 4020-PE-1M | 1 | Sodium hydroxide 25% | 0.6 | 20 | CONT | N | N | MD | SO-42018 | 2019-07-24 |

… (more columns in the original file)

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Peak gph |   | Highest feed the customer runs, per pump |
| Disch psi |   | Pressure at the injection point, per pump |
| Control | CONT | Plugged into a live outlet, runs all the time at the rate set on the knobs |
| Control | OUTLET | Plugged into a controller's switched 120 V outlet; controller turns the outlet on and off |
| Control | PULSE | Dry-contact pulses from a water meter or flowmeter |
| Control | MA | 4-20 mA signal from a controller or flowmeter |
| Float switch | Y / N | Corvane float switch in the tank, plugged into the pump |
| Drinking water | Y / N | Feeds a public water supply |
| Rep | JA | Jamal Abebe |
| Rep | MD | Melissa Dunn |
| Rep | VH | Vernon Hayes |
