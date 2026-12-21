# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## P-4\_HPU\_Rev\_D\_modification\_11-0437.pdf

[Open the file](output/P-4_HPU_Rev_D_modification_11-0437.pdf) · PDF, 399 KB

```
--- page 1 of 12 ---
Press P-4 hydraulic unit: ending the oil temperature trips
Proposed modification, job 11-0437, schematic 11-0437-H1 Rev D. August 19, 2026
To: Opal Ivanova, Clinton Drive Rubber & Seal. From: Almeda Fluid Power, Inc. Engineer: ____________________
The answer
•
Cause. Through every cure, pump P-2 pushes 3 GPM across relief valve RV-1 at about 2,800 psi. That turns 4.9 HP
into heat in the oil and cuts the valve seat. It was tolerable at the 4 min cures we designed for in 2011. At 14 and 18
min it makes 60% of all the heat in the oil, and the tank cannot shed it.
•
Recommendation. Hold cure pressure with a 5 gal accumulator behind a zero-leak pilot-operated check valve, and
send both pumps to tank at 90 psi during the cure. At 102 °F ambient the oil settles at 127 °F on CD-7714 and 127
°F on CD-7720, against your 135 °F limit. RV-1 no longer opens in a normal cycle.
•
The fan cooler does not meet your requirements. At 102 °F the oil would settle at about 141 °F on CD-7714 and
143 °F on CD-7720. It would stop the TS-1 trips, but the oil would run 6 to 8 °F over your limit and RV-1 would keep
wearing out.
•
Delivery. Every part is in stock or 2 working days out. With your order on August 24, all of it can be on your dock by
August 27, a week before September 3.
Requirement (site record, section 3)
Today
Fan cooler offered
Rev D
Oil at or below 135 °F at 102 °F ambient,
CD-7714 / CD-7720
No. 166 / 169 °F if TS-1 did
not trip
No. 141 / 143 °F
Yes. 127 / 127 °F
2,650 to 2,850 psi at the ram for the full
cure
Yes while the RV-1 seat is
sound
Same as today
Yes. Held 2,700 to 2,800 psi
No change to ram, platens, reservoir,
motor
-
Yes
Yes
No stored pressure when locked out
Yes, once the ram is down
Same as today
Oil side: yes, by the steps in 2.6.
See item 1 below
E-stop must not let the platen drop
Held by DV-1 spool, which
leaks
Same as today
Yes. Held by zero-leak poppets
TS-1 unchanged
-
Yes
Yes
Cycle grows no more than 30 s
-
Yes
Yes. 8 s, or 18 s on the first cycle
after start-up
One outage, 60 hours
-
Yes
Yes. Planned to finish in 43 hours
(section 6)
RV-1 wear removed
No
No
Yes
What I need from you before the order goes out on August 24
1. Accept the nitrogen precharge in writing. At lockout all oil pressure goes to zero. The nitrogen in the accumulator
bladder, about 2,400 psi, stays sealed in its ASME shell, as in any gas accumulator. I read your requirement as
covering hydraulic pressure. If it also covers the gas, this design does not comply and we need to talk before you
order.
2. Let us measure for tubing by Friday, August 21. The 1-1/4 in. tube is shop bent. We need the run from the unit to
the 24 x 24 in. floor spot and the ram line at HV-1.
3. Have three full nitrogen bottles on site by September 4. Two full ones reach the precharge (2.4). If you cannot,
add our rental booster, N2B-HP, to the order.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 1 of 12

--- page 2 of 12 ---
1. Cause of the trips and the relief valve wear
1.1 Where the power goes
Motor input comes from your log. Shaft power is input ÷ 0.7457 × motor efficiency from data sheet section 3. All shaft
power ends up as heat in the oil: the press does no lasting work, because lift energy comes back as heat when the ram
lowers.
Step
Pressure at PT-1
Motor input, log
average
Motor efficiency
Shaft power = heat
Data sheet check
Idle / load
90 psi
2.15 kW
0.718
2.07 HP
2.1 HP
Close
300 psi
5.44 kW
0.867
6.33 HP
-
Build
rising
4.02 kW
0.829
4.47 HP
-
Cure
2,783 psi
6.09 kW
0.874
7.14 HP
7.27 HP
Open
95 psi
2.22 kW
0.722
2.15 HP
-
The 7.27 HP at cure, from the data sheet:
P-2 oil power = 3.0 GPM × 2,800 psi ÷ 1,714 = 4.90 HP, all dropped across RV-1
P-2 shaft = 4.90 ÷ 0.85 = 5.77 HP. Add the unloaded P-1 section, 1.50 HP. Total = 7.27 HP
Measured and calculated agree within 2%. The pump, motor and unloading valve are doing what the schematic tells
them to do. The step sequence sends P-2 to tank through RV-1 for the whole cure.
1.2 How fast the unit sheds heat
Overnight the unit is off, so the oil cools with no heat going in. The cooling rate gives the heat rejection directly. Heat
capacity: 120 gal × 7.25 lb/gal × 0.46 = 400 BTU/°F for oil, plus 480 lb steel × 0.11 = 53, total 453 BTU/°F.
Night of 08/04, hours after
shutdown
Oil, start to end
Average oil minus
ambient
Heat rejection, UA
0 to 1
153.0 to 128.0 °F
47.9 °F
453 × 25.0 ÷ (47.9 × 1 h) = 236 BTU/hr-°F
1 to 2
128.0 to 112.3 °F
29.4 °F
453 × 15.7 ÷ (29.4 × 1 h) = 242 BTU/hr-°F
2 to 4
112.3 to 96.6 °F
14.9 °F
453 × 15.7 ÷ (14.9 × 2 h) = 239 BTU/hr-°F
A fit to all three nights and all five trip cooldowns gives UA = 238 BTU/hr-°F (range 237 to 239). Fitting the running hours
instead gives 245 to 250. I used 238, the lower figure.
1.3 Heat in against heat out
Existing cycle
Shaft HP
CD-7714, min
HP-min
CD-7720, min
HP-min
Cure, P-2 over RV-1
7.27
14.00
101.78
18.00
130.86
Close
6.33
0.33
2.09
0.33
2.09
Build
4.47
0.30
1.34
0.30
1.34
Open
2.15
0.50
1.08
0.50
1.08
Idle and load
2.10
3.87
8.13
3.87
8.13
Cycle total
19.00
114.42
23.00
143.50
Average heat
6.02 HP
6.24 HP
× 2,544 = BTU/hr
15,320
15,872
÷ 238 = oil rise over ambient
64.4 °F
66.7 °F
Steady oil at 102 °F ambient
166 °F
169 °F
Ambient at which it reaches 155 °F
91 °F
88 °F
That is why it trips on summer afternoons and not in winter. Once the air beside the unit stays above about 90 °F, the oil
is heading past 155 °F. Your log shows 93 to 99 °F at the six trips. At the 2011 duty (4 min cure, 8.5 min cycle) the same
method gives 4.78 HP and 153 °F at 102 °F ambient, just under the trip. It also predicts 133 °F for our 2011
commissioning run, where we read 131 °F.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 2 of 12

--- page 3 of 12 ---
Figure 1. Your three-day log against the heat balance. The calculation starts once, at 06:00 on 08/04, and is never reset. It averages 1.2 °F
above the measurement (worst case 3.0 °F), so it errs on the safe side.
Figure 2. Heat into the oil by source. Rev D removes the red bar, and P-2 losses with it.
1.4 Relief valve wear
RV-1 is a direct-acting 5 GPM cartridge. Our stock list marks that cartridge "not for continuous relieving", and the Rev C
sequence asks for exactly that. Oil crosses the seat at about 690 ft/s and leaves 21 °F hotter. Your work orders describe
the result: "seat cut", "seat wire drawn", "same wear as last 2".
Cartridge replaced
Calendar days since previous
Weekdays
Hours relieving at 11.8 h per day
07/22/2025
71, counted from the CD-7714 move on 05/12/2025
51
600
12/03/2025
134
96
1,130
04/09/2026
127
91
1,070
07/27/2026
109
77
910
Hours per day = 16 h × 14 min cure ÷ 19 min cycle = 11.8. Weekday production is assumed. As the seat erodes, cure
pressure sags: 2,600 psi hot in July 2025, 2,550 to 2,750 hunting in December. Both readings are under your 2,650 psi
limit. A fifth cartridge in the same service will go the same way.
Since June 2025 the work orders record 19 trips with 19 mold loads scrapped, and 7 more loads on the four relief
valve jobs. The first trip came five weeks after CD-7714 moved to P-4.
1.5 What I ruled out
•
Worn pump: P-2 measured 3.0 GPM at 2,800 psi on 07/14/2026, and motor power matches the data sheet.
•
Unloading valve: UV-1 opens at 500 psi. A stuck UV-1 would show far more than 6.1 kW at cure.
•
False trips: TS-1 read 155 at 155 °F on 07/09/2025, and TT-1 agrees with it in the log.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 3 of 12

--- page 4 of 12 ---
•
Oil: viscosity 42.8 cSt at 40 °C and ISO 18/16/13 are both acceptable. The oil was changed 07/23/2025 and the trips
continued.
•
Dirty tank: cleaned 06/24/2025. It tripped again on 07/09.
2. Recommended modification
2.1 How it works
1. Close and build as today, through a new pilot-operated check valve, POC-1, in the ram line. While P-2 builds the
ram to 2,800 psi it also tops up accumulator ACC-1 through check valve CV-3.
2. Cure. DV-1 drops to center. Both pumps run to tank at 90 psi, 2.1 HP instead of 7.27. POC-1 locks the ram. Two
poppet valves, IV-1 and IV-2, connect ACC-1 to the ram to make up leakage. If the ram falls to 2,700 psi, SOL a
comes on for 3 to 4 s and P-2 pumps it back to 2,800.
3. Open. IV-1 and IV-2 close first, so the accumulator stays charged for the next cycle. SOL b then feeds pilot oil to
POC-1, which decompresses the ram through its small poppet and then opens fully. The ram lowers through FC-1 as
now.
4. E-stop, TS-1 or power loss. All four solenoid circuits drop. The accumulator bleeds to tank. The ram stays where it
is.
DV-1, UV-1, PT-1, the RV-1 body, the pumps, motor and reservoir all stay. The existing B-to-T line gets an orifice, OR-1.
DV-1 keeps its tandem-center spool.
2.2 Expected oil temperature at 102 °F ambient
Rev D cycle
Shaft HP
CD-7714, min
HP-min
CD-7720, min
HP-min
Cure, pumps unloaded
2.10
13.80
28.98
17.80
37.38
Recharges, 3 at 4 s
7.27
0.20
1.45
0.20
1.45
Close, through POC-1
6.86
0.33
2.26
0.33
2.26
Build and charge
7.27
0.37
2.69
0.37
2.69
Open, P-2 through OR-1
2.85
0.57
1.62
0.57
1.62
Idle and load
2.10
3.87
8.13
3.87
8.13
Cycle total
19.14
45.13
23.14
53.53
Average heat
2.36 HP
2.31 HP
× 2,544 = BTU/hr
5,998
5,885
÷ 238 = oil rise over ambient
25.2 °F
24.7 °F
Steady oil at 102 °F ambient
127.2 °F
126.7 °F
The margin is 8 °F. The limit of 135 °F allows a 33 °F rise, so UA could fall from 238 to 182, a 24% loss, before the oil
passed it. CD-7720 runs very slightly cooler because more of its cycle is the 2.1 HP unloaded cure. P-2 power on
opening: 3 GPM × 615 psi ÷ 1,714 ÷ 0.80 = 1.35 HP, plus 1.50 for P-1 = 2.85 HP. POC-1 adds 25 psi at 31 GPM on
closing: 6.33 + 0.53 = 6.86 HP.
2.3 Leakage the accumulator has to make up
From Reggie Dean's leak-down tests of 08/07/2026. Trapped oil = 201.06 in² × 12.0 in. + 19 in³ of pipe = 2,432 in³. Bulk
modulus assumed 200,000 psi. Leakage = volume × pressure rate ÷ bulk modulus.
Test
Rate
Leakage
Meaning
HV-1 closed
2,800 to 2,640 psi in 60 s = 160
psi/min
2,432 × 160 ÷ 200,000 = 1.9
in³/min
Ram side alone. This is what Rev D
must feed.
HV-1 open, DV-1
centered
800 psi in 64 s = 750 psi/min
2,432 × 750 ÷ 200,000 = 9.1
in³/min
DV-1 spool adds 7.2 in³/min, inside its
10 in³/min rating.
Two things follow. Centering DV-1 on its own will not work: 12.5 psi/s takes the ram from 2,800 to 2,650 psi in 12 s.
With POC-1 alone and no accumulator, the ram still falls 100 psi every 38 s. I size for 3.3 in³/min: 1.9 × 1.3 for oil hotter
than the 118 °F test × 1.3 for press frame stretch. Both factors are my assumptions.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 4 of 12

--- page 5 of 12 ---
2.4 Accumulator size and precharge
Working range at the ram is 2,800 down to 2,700 psi. That centers your 2,650 to 2,850 band and leaves room for
transducer error (0.25% of 5,000 = 12.5 psi) and overshoot (about 6 psi). Precharge is 2,400 psi at 100 °F, 0.89 of the
lowest working pressure. ACC-05-30 holds 5 × 231 = 1,155 in³ of gas.
Gas at 2,800 psi = 1,155 × 2,414.7 ÷ 2,814.7 = 990.9 in³. At 2,700 psi = 1,155 × 2,414.7 ÷ 2,714.7 = 1,027.4 in³.
Oil delivered = 1,027.4 - 990.9 = 36.5 in³. Less 15% for nitrogen at this pressure (assumed) = 31 in³.
Time between recharges = 31 ÷ 1.9 = 16 min at the tested leak, 31 ÷ 3.3 = 9 min at the design leak.
First fill after start-up = 1,155 - 990.9 = 164 in³, ÷ 11.55 in³/s = 14 s.
Expect one or two recharges per cure. Fresh compression warms the gas and it then cools, so the first cure of the day
may take one more. The heat table allows three. If a recharge fails, the ram still takes about 5 min to fall from 2,700 to
2,650 psi at the design leak.
•
Fit: 34 in. shell + 3 in. stand + 6 in. safety block = 43 in. against 60 in. clear. The stand base is 20 x 20 in. on your 24
x 24 in. spot.
•
Smaller, 2.5 gal: works, with half the interval and twice the DV-1 shifts. It saves no floor space. Larger, 10 gal: 56 +
9 = 65 in., too tall. 15 gal is also too tall and 15 working days out.
•
Nitrogen: at 80 °F the precharge is 2,314 psi. From bottles at 2,640 psi, assumed 2,990 in³ (49 L) each, equalizing
the first gives 1,904 psi and the second gives 2,435 psi. Two full bottles do it. The third is margin.
2.5 Opening the check valve
The plain 3:1 valve would need 2,850 ÷ 3 = 950 psi of pilot. POC-20-3D decompresses at 2,850 ÷ 12 = 238 psi. Today B
goes straight to tank, so there would be no pilot pressure. OR-1 in the B-to-T line creates it:
ΔP = 0.87 × [3.0 ÷ (29.84 × 0.62 × 0.0781²)]² = 615 psi at 3 GPM through a 5/64 in. (0.078) orifice
615 psi opens the decompression poppet 2.6 times over and is above the 500 psi setting of UV-1, so P-1 unloads. It is far
below RV-1. After decompression the platen load is under 300 psi (your closing pressure). Because FC-1 is downstream
of POC-1 as the ram lowers, the pilot must then match about that same 300 psi, so the margin is still 2 to 1. When DV-1
centers it blocks port B. The pilot then drains to tank through OR-1, and POC-1 seats.
2.6 E-stop and lockout
Where pressure can sit
How it goes to zero
Proof
ACC-1 and its line, oil side
SOL c is energized to hold. It opens on E-stop, TS-1, motor stop or power
loss, and the oil goes to tank.
PG-3 and PS-1
Ram, and line down from
POC-1
Deliberately held, so the platen cannot drop. Lower the platen or block it,
then open the SB-2 manual bleed.
PG-2
P line, pumps to DV-1
To tank through the DV-1 tandem center.
PG-1
A line, DV-1 to POC-1
Through the DV-1 spool, in about a minute. Press the DV-1 "b" manual
override once to be sure.
Override
Pilot and B line
Through OR-1.
Always open to tank
Between IV-1 and IV-2
The valves face opposite ways and each passes flow outward, so the gap
vents to the accumulator line.
PG-3
ACC-1 nitrogen
Stays at precharge, sealed by the bladder. Discharge it with kit ACK-3K
before any work on the shell.
Charging kit gauge
Two ordinary-looking choices would have broken your requirements. Tying the accumulator straight to the ram would
drain the ram through the bleed on every E-stop and drop the platen. IV-1 and IV-2 prevent that. And an accumulator on
the P line would dump through DV-1 every time the press opened. CV-3 prevents that.
SB-2 is an accumulator safety block used here for the ram, because it combines a manual bleed, a relief and a gauge
port in one stock part. It protects the trapped ram. If a tight ram were left locked under a hot press, each 1 °F of oil
warming could add about 80 psi. Its relief opens at 3,000 psi, below the 3,200 psi ram rating.
New shutdown rule: your log shows the unit switched off mid-cure at 22:00 on 08/04 and 08/05. After Rev D the ram
stays pressurized if you do that. Open the press before stopping the motor.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 5 of 12

--- page 6 of 12 ---
2.7 Cycle time
Added time
Normal cycle
First cycle after start-up
Accumulator charge while building: 43 in³ allowed, 164 in³ first fill, ÷ 11.55 in³/s
4 s
14 s
Isolate (0.5 s) and decompress before lowering (3.5 s, assumed)
4 s
4 s
Total, against 30 s allowed
8 s
18 s
2.8 The fan cooler offer
The cooler is rated 150 BTU/hr-°F and adds to the 238 the unit already sheds. Heat into the oil stays the same.
At 102 °F ambient
CD-7714
CD-7720
Heat to shed, from 1.3
15,320 BTU/hr
15,872 BTU/hr
Rise = heat ÷ (238 + 150)
39.5 °F
40.9 °F
Steady oil temperature
141.5 °F
142.9 °F
Over the 135 °F limit by
6.5 °F
7.9 °F
Cooler rating needed to reach 135 °F
226 BTU/hr-°F
243 BTU/hr-°F
Return oil reaches the cooler up to 3 °F hotter than the tank. Crediting that lowers both figures by 1 °F, to 140.5 and
141.9 °F, still over. In fairness to the offer, it would keep the oil under the 155 °F trip. It does nothing for RV-1, so the
cartridge changes and low-pressure scrap continue.
2.9 Alternatives rejected
Alternative
Why not
Larger cooler: AOC-25 (250
BTU/hr-°F, in stock)
The closest rival. It calculates to 133.4 and 134.5 °F, or about 1 °F less with the credit above.
So it just passes when clean, and 10% fouling uses up the margin. RV-1 still relieves through
every cure, so the cause remains.
AOC-40 (400 BTU/hr-°F)
None in stock and 10 working days out. It misses September 3. Cause remains.
Center DV-1 at cure, nothing else
Spool leakage takes the ram below 2,650 psi in 12 s.
POC-1 with pump top-ups, no
accumulator
A top-up every 38 s, 22 or more per cure. With 0.15 s of valve delay (assumed) each one
overshoots about 140 psi, because the trapped oil is so stiff. That uses most of your 200 psi
band.
Accumulator on the P line, DV-1 left
energized
It must feed 9.1 in³/min, so 5 gal lasts about 3 min. P-2 needs its own dump valve, and the
charge is lost at every opening.
Pressure-compensated pump PCP-03
Sound in principle: 0.9 HP at deadhead. But 60 working days out, and it needs a case drain.
Pilot-operated relief, RVP-12-35 or
RVP-12-35V
RVP-12-35 might wear better, but the same 4.9 HP still goes into the oil. RVP-12-35V unloads
P-2 but is 12 working days out, and the ram would still leak down.
Stop the motor during cure
About 3 starts an hour is inside the 6 allowed. But leakage still needs ACC-1 and POC-1, so it
adds starter wear for cooling we do not need.
Other DV-1 spools
D07-F blocks P, so both pumps would deadhead at center. D07-O connects B to P at center,
so up to 60 psi could reach the pilot of a 12:1 valve and unseat it under platen weight. Tandem
plus OR-1 does the job.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 6 of 12

--- page 7 of 12 ---
SEQUENCE (PLC)
D
STEP
DESCRIPTION
SOL a
SOL b
SOL c
SOL d
ENDS ON
P-1 / P-2 FLOW TO
0
IDLE / LOAD
-
-
ON
-
CYCLE START PB
TANK THRU DV-1 CENTER
1
CLOSE
ON
-
ON
-
LS-1 MOLD CLOSED
RAM THRU POC-1
2
BUILD + CHARGE
ON
-
ON
-
PT-2 AT 2800 PSI AND PS-1 OK
P-1 TANK THRU UV-1 / P-2 RAM + ACC-1
3
CURE, HOLD
-
-
ON
ON
CURE TIMER
BOTH TO TANK THRU DV-1 CENTER
3A
CURE, RECHARGE
ON
-
ON
ON
START PT-2 2700, STOP 2800 PSI
P-1 TANK THRU UV-1 / P-2 RAM + ACC-1
4
OPEN
-
ON*
ON
-
LS-2 PRESS OPEN
P-1 TANK THRU UV-1 / P-2 THRU OR-1
-
E-STOP, TS-1, M-1 OFF
-
-
-
-
RESET
PUMPS OFF. ACC-1 BLEEDS TO TANK
* SOL d OFF AT LEAST 0.5 S BEFORE SOL b ON.   SOL a, b, c, d DROP WITH M-1 ON E-STOP AND TS-1.
D
AND BLUE = ADDED OR CHANGED AT REV D
NOTES
1.  FLUID: ISO VG 46 AW HYDRAULIC OIL, 120 GAL.
2.  P LINE 1 IN. SCH 160. RETURN LINE 1-1/2 IN. SCH 40.
3.  VALVES SHOWN DE-ENERGIZED. DV-1 SPRING CENTERED.
4.  E-STOP AND TS-1 DROP M-1 AND ALL SOLENOIDS.
5.  LOCK OUT M-1, BLOCK PLATEN, OPEN SB-2 BLEED, PROVE
     ZERO AT PG-1, PG-2, PG-3 BEFORE OPENING ANY LINE.
6.  SB-1, SB-2 SHUTOFFS AND HV-1: LOCK OPEN IN SERVICE.
7.  ACC-1 N2 PRECHARGE 2400 PSI AT 100°F, OIL BLED TO 0.
8.  IV-1, IV-2 OPPOSED: EACH BLOCKS FROM ITS OUTER SIDE.
9.  OR-1 VENTS THE POC-1 PILOT WHEN DV-1 CENTERS.
10. DO NOT RUN THE REV C PROGRAM WITH RV-1 AT 2950:
     RAM WOULD PASS THE 2850 PSI CURE LIMIT.
M
M-1  20 HP
1765 RPM
P-1
28 GPM
P-2
3.0 GPM
ST-1
ST-2
CV-1
CV-2
UV-1
UNLOAD 500 PSI
RV-1
SET 2950
PSI
D
F-1  10 MIC
W/ 25 PSI BYPASS
RESERVOIR 120 GAL WORKING
TS
TS-1  TRIP 155°F / RESET 135°F
TT
TT-1  OIL TEMP
LG
LG-1  SIGHT GLASS
PG-1
PT-1
a
b
DV-1
D07 120 VAC
A
B
P
T
FC-1
LOWERING SPEED
1-1/4 SCH 160
OR-1
0.078 IN.
D
POC-1
3:1 MAIN,
12:1 DECOMP.
D
CV-3
D
ACC-1  5 GAL
N2 2400 PSI AT 100°F
D
PG-3
P
PS-1
0-3000
SB-1 (3000 PSI)
RV-2
3000 PSI
BLEED
c
NO
IV-1
d1
IV-2
d2
NC POPPET, SOL d
D
PG-2
PT-2
D
TP-1
BLEED
SB-2
(3000 PSI)
D
RV-3 3000 PSI
HV-1
PRESS P-4
UPSTROKING
MOLD
CYL-1
16.00 IN. RAM
SINGLE ACTING
GRAVITY RETURN
3200 PSI MAX
ALMEDA FLUID POWER, INC.
HOUSTON, TEXAS
HYDRAULIC SCHEMATIC - 320 TON COMPRESSION PRESS P-4
CUSTOMER: CLINTON DRIVE RUBBER & SEAL
JOB 11-0437
REV D DRAWN ________   CHECKED ________
ORIGINAL DRAWN A. KAPLAN 05/17/2011
11-0437-H1
REV D
PROPOSED
FOR CUSTOMER APPROVAL
D
08/19/2026
CURE HELD ON ACC-1, PUMPS UNLOADED
C
02/12/2024
ADDED TT-1, PT-1 TO PLC
BW
B
09/08/2016
F-1 WAS 25 MIC
AK
A
06/30/2011
AS BUILT
AK
0
05/17/2011
ISSUED FOR FABRICATION
AK
REV
DATE
DESCRIPTION
BY
Section 3. Hydraulic schematic 11-0437-H1, proposed Rev D (17 x 11 in.)
Page 7 of 12

--- page 8 of 12 ---
4. Parts list for Larry's quote
Item
AFP part no.
Qty
Tag
Use
On hand
Lead,
working
days
1
ACC-05-30
1
ACC-1
5 gal bladder accumulator, 3,000 psi, ASME U stamp
4
Stock
2
ABR-09
1
-
Floor stand, base bracket, clamps
5
Stock
3
ASB-20-E12
1
SB-1
Accumulator safety block with normally open solenoid bleed
(SOL c)
2
Stock
4
ASB-20-M
1
SB-2
Ram line: manual bleed, 3,000 psi relief, gauge port
3
Stock
5
POC-20-3D
1
POC-1
Pilot-operated check with decompression, ram line
2
Stock
6
SV2-08-NC12
2
IV-1, IV-2
Accumulator isolation, normally closed, opposed (SOL d)
5
Stock
7
CKV-08
1
CV-3
Accumulator charge check
14
Stock
8
RVC-12-35
1
RV-1
New cartridge, so Rev D starts on a sound seat
9
Stock
9
PTX-5K
1
PT-2
Ram pressure transducer, controls the cure
6
Stock
10
PSW-3K
1
PS-1
Accumulator pressure switch, 2 outputs
3
Stock
11
PGG-25-5K
2
PG-2, PG-3
Ram and accumulator gauges
20
Stock
12
ORF-KIT
1
OR-1
0.078 in. orifice plug in the B-to-T line
8
Stock
13
TBF-20
2
-
1-1/4 in. tube sets, up to 40 ft: POC-1 tie-in, charge line,
SB-1 return to tank
1
2
14
TBF-04
3
-
1/4 in. tube sets, up to 60 ft: pilot, IV feed to ram, gauges,
SB-2 drain
4
Stock
15
ACK-3K
1
-
Nitrogen charging and gauging kit
4
Stock
16
OIL-46
1
-
One drum, ISO VG 46 AW, flushing and make-up
12
Stock
Dates. Order Monday 08/24. Stock ships Tuesday 08/25. The second TBF-20 set is ready Wednesday 08/26. I allow one
day in transit, so everything is on your dock by Thursday 08/27. The deadline of 09/03 is the 8th working day after the
order.
For Larry to confirm with the quote:
•
The TBF sets include the reducing adapters: 1-1/4 SAE to 1/2 SAE for CV-3, 1/4 in. tube to the 1/2 SAE ports of IV-1
and IV-2, 1/4 in. tube to the 1-1/4 SAE port of SB-2, and 1/4 NPT for gauges and transducer. The stock list does not
say.
•
The second TBF-20 set can be made in the 2 working days shown. One is on hand.
•
ORF-KIT contains a 5/64 in. (0.078) plug. Anything from 0.073 to 0.080 in. will work.
•
The POC-1 pilot port, the SB-1 and SB-2 tank ports and the oil ports match the tube sizes above.
By Clinton Drive: nitrogen, floor anchors, solenoid cable and conduit, 24 VDC supply for PT-2 and PS-1. Not ordered:
N2B-HP booster, unless you cannot have three full bottles ready.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 8 of 12

--- page 9 of 12 ---
5. Settings and program, for Darnell Romero
5.1 Pressure settings
Device
Setting
Today
Notes
RV-1
2,950 psi
2,800
Safety only. Set with oil at 100 °F or warmer. Your log
shows relief pressure about 40 psi lower hot than
cold.
UV-1
500 psi
500
No change.
PT-2, end of build and
recharge
2,800 psi
PT-1 at 2,750
PT-2 reads the ram. PT-1 does not see the ram
during cure.
PT-2, start recharge
2,700 psi
-
During cure only.
PT-2, low and high alarm
2,670 / 2,835 psi
-
Inside the 2,650 to 2,850 limits by more than
transducer error.
PS-1, output 1 (charged)
On at 2,650, off at 2,550 psi
-
Accumulator ready.
PS-1, output 2 (bled)
On below 50 psi
-
Proves the dump after a stop.
RV-2 in SB-1, RV-3 in SB-2
3,000 psi
-
Factory set. Do not adjust.
OR-1
0.078 in.
-
PT-1 should read 550 to 800 psi while opening.
FC-1
Reset to 30 s lowering
30 s
Time it with POC-1 in the line.
TS-1
155 trip, 135 °F reset
Same
No change.
Nitrogen precharge: 2,400 psi at 100 °F. Set it with the oil side bled to zero (PG-3 at 0) and the gas at room
temperature for 30 min. Correct for temperature:
Gas temperature, °F
70
80
90
100
110
Precharge, psi
2,271
2,314
2,357
2,400
2,443
5.2 Inputs and outputs
This uses exactly the spare points in the site record.
Point
Device
Function
Relay output 1, 120 VAC
SOL c, in SB-1
ON whenever M-1 runs. OFF opens the bleed.
Relay output 2, 120 VAC
SOL d1 and d2, IV-1 and IV-2, in parallel
ON connects ACC-1 to the ram, steps 3 and 3A only.
Check the relay contact rating against two coils.
Analog input, 4-20 mA
PT-2, 0 to 5,000 psi
Ram pressure.
Discrete input 1, 24 VDC
PS-1 output 1
Accumulator charged.
Discrete input 2, 24 VDC
PS-1 output 2
Accumulator bled.
Feed both relay outputs from the 120 VAC circuit that E-stop and TS-1 already cut for SOL a and b. The dump
must not depend on the PLC.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 9 of 12

--- page 10 of 12 ---
5.3 Revised step sequence
Step
SOL a
SOL b
SOL c
SOL d
Ends on
What happens
0 Idle / load
-
-
ON
-
Cycle start PB
Pumps to tank at 90 psi. ACC-1 stays
charged.
1 Close
ON
-
ON
-
LS-1 mold closed
31 GPM to ram through POC-1, about 20 s.
2 Build and charge
ON
-
ON
-
PT-2 at 2,800 psi and
PS-1 output 1 on
P-1 unloads through UV-1. P-2 fills ram and
ACC-1.
3 Cure, hold
-
-
ON
ON
Cure timer, 14 or 18 min
Timer starts on entry. Pumps to tank at 90
psi. ACC-1 feeds the ram.
3A Cure, recharge
ON
-
ON
ON
PT-2 at 2,800 psi, back
to 3
Enter from 3 when PT-2 is at 2,700 psi. 3 to 4
s. Cure timer keeps running.
4a Isolate
-
-
ON
-
0.5 s
SOL d must be off before SOL b comes on, or
ACC-1 empties through the ram line.
4b Open
-
ON
ON
-
LS-2 press open
P-2 through OR-1 makes pilot pressure. Ram
decompresses, then lowers.
E-stop, TS-1,
motor off
-
-
-
-
Reset, then step 0
ACC-1 bleeds to tank. Platen held by POC-1,
IV-2.
Interlocks: SOL a and b never on together. SOL b and d never on together. Manual open is allowed from step 0 after a
reset.
5.4 Faults to program
Condition
Likely cause
Action
Step 2 longer than 60 s
Low precharge, SB-1 bleed open, worn P-2
SOL a off, stop the cycle
Recharge longer than 10 s
As above
SOL a off, alarm
More than 4 recharges in one cure
Ram packing or POC-1 leaking, low
precharge
Alarm, finish the cure
PT-2 at 2,670 or below in steps 3 and 3A
Leak, or recharge failed
Alarm, flag the load for Quality
PT-2 at 2,835 or above in steps 2, 3 and 3A
Transducer or valve fault
SOL a off, alarm, flag the load
PT-1 at 2,900 or above with SOL a on
PT-2 reading low
SOL a off, stop the cycle
PT-1 and PT-2 differ by more than 60 psi at the
end of step 2 or 3A
Transducer drift, POC-1 restricted
Alarm
PT-1 above 150 psi for 3 s in step 3
DV-1 not centered
Alarm: unit is heating
PT-1 above 900 psi for 2 s in step 4b
OR-1 plugged
SOL b off, alarm
PS-1 output 2 not on 60 s after motor stop
Accumulator has not bled
Alarm: do not work on the unit
Manual mode: checks 3 and 9 need a maintenance screen that runs SOL a and SOL d by hand, with a 10 s limit on SOL
a and the 2,900 psi fault bypassed.
Do not run the old program with RV-1 at 2,950 psi. It would hold the ram at 2,950 psi through the cure, 100 psi over
your limit. Load the new program before RV-1 is raised.
6. Checks before P-4 returns to production
Use the empty steel mold for checks 1 to 13. Record the reading and initial each line. All must pass.
No.
Check
Pass
Reading
Initials
1
Flush new tube. Sample the oil after 1 h of circulation.
ISO 18/16/13 or cleaner
2
Precharge ACC-1 with the oil side at zero. Recheck
after 1 h.
Table value for gas temperature, ±25 psi
3
Platen down, HV-1 and SB-1 shutoff closed. Set RV-1 in
manual with SOL a, in bursts under 10 s. Then reopen
and lock open HV-1 and SB-1.
2,950 ±15 psi at PG-1
4
Hold 2,800 psi on the ram for 10 min. Walk every new
joint.
No visible leak
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 10 of 12

--- page 11 of 12 ---
No.
Check
Pass
Reading
Initials
5
Compare PT-2 with the calibrated gauge at TP-1 at
2,700 and 2,800 psi.
Within 15 psi
6
E-stop with the platen at mid-stroke, closing, then
again while opening.
Platen stops. Drift 1/16 in. or less in 10 min.
PG-3 at zero within 60 s
7
E-stop during cure hold.
Ram stays closed. PG-3 at zero within 60 s.
PS-1 output 2 on
8
Full lockout from a pressurized cure: disconnect
locked, platen blocked, SB-2 bleed opened.
PG-1, PG-2, PG-3 all zero
9
Ram leak-down at 2,800 psi. Pumps running, SOL a
and d off (manual).
No more than 160 psi in 60 s, as tested 08/07
10
Full 18 min cure hold, PT-2 logged every second.
2,687 to 2,820 psi throughout. 3 recharges or
fewer. Motor 2.3 kW or less between
recharges (6.1 today)
11
Time three cycles, the first from a bled accumulator.
Press time outside cure no more than 30 s
longer than today. PT-1 550 to 800 psi while
opening
12
Heat run: 18 min cycles for at least 6 h. Log TT-1 and
TT-2.
Oil no more than 28 °F above ambient at the
end. About 24 °F expected
13
Force each fault in 5.4. Confirm TS-1 drops the motor
and all solenoids.
Each acts as listed
14
First production load of each part, released by Quality.
Cure pressure trace inside 2,650 to 2,850 psi
Check 12 stands in for a 102 °F day. Oil rise depends on heat in and UA, not on the air temperature. Six hours reaches
96% of the final rise, so 28 °F measured means about 29 °F final, or 131 °F oil at 102 °F ambient. For the first hot week,
watch TT-1 in the afternoons.
Outage plan, Saturday 09/05 06:00 to Monday 09/07 18:00
When
Work
Before 09/05
Tube bent to site measurements. Program written and desk-checked. Stand location marked. Nitrogen on
site.
Sat 06:00 to 09:00
Lock out, block platen, prove zero, drain the ram line.
Sat 09:00 to 20:00
Anchor the stand. Fit ACC-1 and SB-1. Cut in POC-1 above HV-1. Fit OR-1, CV-3, IV-1, IV-2, SB-2, PT-2,
gauges and tube. New RV-1 cartridge.
Sun 06:00 to 12:00
Wire the solenoids, PT-2 and PS-1. Load the program. Precharge. Flush.
Sun 12:00 to 18:00
Checks 1 to 11 and 13.
Sun 18:00 to Mon 01:00
Check 12, heat run.
Mon 06:00 to 18:00
Held in reserve: 12 hours. Then check 14.
This assumes two fitters and Darnell. The hours are my estimate. If the tie-in is not closed up by midnight Saturday, the
Monday reserve covers it.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 11 of 12

--- page 12 of 12 ---
Appendix: values I assumed
Assumption
Value
If it is wrong
All pump shaft power becomes heat in the
oil
100%
Conservative.
Heat rejection does not change with Rev D
or a cooler
238 BTU/hr-°F
At 200 the Rev D oil is 132 °F. At 182 it reaches 135
°F.
Steel specific heat
0.11 BTU/lb-°F
12% of the heat capacity. Small effect.
Bulk modulus, oil with a little air
200,000 psi
Scales the leakage. The design leak has 1.7 times
allowance over the test.
Leak factors, hot oil and press stretch
1.3 × 1.3
More recharges. Four extra per cure (16 s) add
about 1 °F.
Step times
Close 0.33, build 0.30, open 0.50,
idle 3.87 min
Close and open are commissioning times. Build is
estimated from the log: 40 build samples to 48 close
samples, × 20 s = 17 s. Idle is the balance of your 5
min.
Oil held beneath the ram at bottom of
stroke
None
More trapped oil would mean more leakage. Check
9 compares like with like.
Nitrogen non-ideal allowance
15%
Shorter recharge interval.
Orifice coefficient, oil specific gravity
0.62, 0.87
OR-1 is checked by the PT-1 reading when opening.
P-2 efficiency at 615 psi
0.80
Negligible. 30 s per cycle.
Decompression time, valve delay
3.5 s, 0.15 s
Cycle time has 12 s or more to spare.
TP-1 port
1/4 NPT or larger. A manifold there
carries PT-2, PG-2, SB-2 and the
IV feed, and keeps TP-1 for test
gauges
Confirm at the measuring visit. Otherwise we add a
tee in the 18 in. of pipe below HV-1.
DV-1 has manual overrides, as is usual for
D07
Yes
Confirm at the measuring visit.
Nitrogen bottle volume
2,990 in³ (49 L)
Smaller bottles: use three, or the booster.
Sources: 11-0437-H1 Rev C, 11-0437-DS Rev B, P-4 log 08/04 to 08/06/2026, work orders 01/2025 to 08/2026, site
record 08/07/2026, AFP stock list 08/07/2026.
P-4 hydraulic unit, proposed Rev D. Job 11-0437
Page 12 of 12
```
