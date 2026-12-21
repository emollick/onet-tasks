# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2631-02\_PID\_Rev0.pdf

[Open the file](output/2631-02_PID_Rev0.pdf) · PDF, 16 KB

```
COVERED FLOOR. AIR IS DRAWN DOWN THROUGH EACH PILE.
ZONE 6
30 x 36 x 8 ft, 320 yd³
TT
6A
TT
6B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
6
TIC
6A/B
FT
6
FIC
6
M
ZD-6
14 in.
stays put
ZT
6
S
SV-6
1/4 in. sample
345 ft
ZONE 5
30 x 36 x 8 ft, 320 yd³
TT
5A
TT
5B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
5
TIC
5A/B
FT
5
FIC
5
M
ZD-5
14 in.
stays put
ZT
5
S
SV-5
1/4 in. sample
290 ft
ZONE 4
30 x 36 x 8 ft, 320 yd³
TT
4A
TT
4B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
4
TIC
4A/B
FT
4
FIC
4
M
ZD-4
14 in.
stays put
ZT
4
S
SV-4
1/4 in. sample
230 ft
ZONE 3
30 x 36 x 8 ft, 320 yd³
TT
3A
TT
3B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
3
TIC
3A/B
FT
3
FIC
3
M
ZD-3
14 in.
stays put
ZT
3
S
SV-3
1/4 in. sample
185 ft
ZONE 2
30 x 36 x 8 ft, 320 yd³
TT
2A
TT
2B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
2
TIC
2A/B
FT
2
FIC
2
M
ZD-2
14 in.
stays put
ZT
2
S
SV-2
1/4 in. sample
140 ft
ZONE 1
30 x 36 x 8 ft, 320 yd³
TT
1A
TT
1B
Lances A and B,
points at 1, 4, 7 ft,
by radio (Modbus TCP)
TE
1
TIC
1A/B
FT
1
FIC
1
M
ZD-1
14 in.
stays put
ZT
1
S
SV-1
1/4 in. sample
95 ft
COMMON HEADER, 30 in.
INSULATED, SLOPED TO
SUMP
S
SV-7
outside air
CH-101
chiller
filter
P-102  1.5 L/min
AT
101
0-25 % O2, dry
vent
AIC
101
oxygen floor to FIC-1 to 6
sample scan: KS-101 drives SV-1 to 7
YA
103
YA
102
SAMPLE MANIFOLD, MCC SHED
FILTER
OUTSIDE AIR
M
DD-101
24 in.
spring OPENS
ZT
101
R
YC-101
24 V
PT
101
F-101
40 hp, 480 V
VFD
YS
101
YA
101
SPRAY SECTION
BF-1 BIOFILTER, OPEN TOP
60 x 50 ft, media 3.70 ft (Oct 20, 2026), 11,100 ft³
plenum under media
TE
109A
TE
109B
TE
109C
TE
109D
media, 2 ft down
PDT
107
TE
107A
TE
107B
FT
107
S
SV-108 N.C.
FT
108
PSL
108
3/4 in. WELL WATER, 56 °F
hand drain, low point
40 ft bare pipe: lock out at 38 °F
SUMP
LSH
111
P
P-111
PIC
101
SY
101
LOW SELECT
FIC
107
SC-101
TIC
107
to DD-101
KY
107
RESIDENCE TIME
UY
100
AIR BUDGET
shares air between zones when
the bed is full: to FIC-1 to 6
MY
107
INLET RH, CALCULATED
to SV-108
TT
110
MT
110
outside air, north wall of shed
PANEL CP-1, MCC SHED
HS-101 hand-off-auto
YS-114 UPS on battery
YL-112 beacon, YA-113 horn
Cell modem, cloud, gateway
SYMBOLS
TE
1
Instrument in the field
TIC
1A
Function in the PLC, on screen
Wired signal, 4-20 mA, RTD or contact
Link inside the PLC
Oxygen sample tube
Water
M
Damper, 24 V actuator
S
Solenoid valve
T temp  F flow  P pressure  PD pressure drop  Z position  A analysis  M moisture
K time  L level  S speed or solenoid  U multi-variable  Y relay, state or calculation
TIC-nA holds the stage temperature. TIC-nB holds 150 °F and sets the priority air.
NOTES
1. Built from as-built layout 2631-01 Rev B, field notes of Oct 23, 2026 and the panel hardware list of Nov 9, 2026. Not to scale.
2. All air goes to BF-1. There is no bypass and no zone can be reversed.
3. DD-101: turn the actuator hub to SPRING OPEN. Loss of 24 V, or YC-101 dropping out, sends outside air to the fan and protects the bed.
4. ZD-1 to ZD-6 stay where they are on loss of 24 V. The panel drives them shut on the UPS whenever F-101 stops.
5. Bed flow limit 14,200 acfm (45 s in 11,100 ft³ with 4 % meter error). F-101 reaches it at about 54 Hz.
6. Bed inlet setpoint 102 °F. TIC-107 takes the higher of TE-107A and TE-107B.
7. PT-101 tap is upstream of the dilution tee. Static is negative: more speed, more negative.
8. Inlet humidity is calculated (MY-107). There is no humidity probe in the duct.
9. TT-110, MT-110, PDT-107 and FT-108 land on a new CCA-4131 card in slot 9. Everything else fits the rack as it is.
10. Zones 1 to 6 are identical except for tube length. Loop details, setpoints and alarms: control narrative 2631, Rev 0.
11. Shut zone dampers leak about 3 %. Empty zones still draw a little air.
COWICHE CREEK AERATION, YAKIMA, WA
ROZA SLOPE COMPOST: AERATED FLOOR AND BIOFILTER
PIPING AND INSTRUMENTATION DIAGRAM
JOB
2631
DWG
2631-02
SHEET
1 of 1, 11 x 17
REV
0, issued for programming
DATE
Nov 17, 2026
DRAWN / CHECKED
```

## 2631\_Control\_Narrative\_Rev0.docx

[Open the file](output/2631_Control_Narrative_Rev0.docx) · Word document, 57 KB

Cowiche Creek Aeration, Yakima, WA  
Job 2631, Roza Slope Compost, 6-zone floor and biofilter  
Rev 0, November 17, 2026. Prepared by \_\_\_\_\_\_\_\_\_\_\_\_\_\_. Checked by \_\_\_\_\_\_\_\_\_\_\_\_\_\_.

##### 1. Summary for the owner

**Duane: no, you can't load it the way the plan shows. With two changes you can.**

1\. **Load Thursday instead of Tuesday from June 24 through August 12.** That is eight Thursdays, \$5,120. Mondays stay put. The last three are only there because those zones need their 20 full days.

2\. **Hold the seven fruit piles from July 1 through July 22 to 300 yards.** That keeps 160 yards off the floor in all, about 40 of it fruit. The yard debris can sit. The fruit can't, so tell the packing houses early.

| Pile   | Zone | Your plan   | Load it     | Yards        |
|--------|------|-------------|-------------|--------------|
| B27-23 | 6    | Tue June 22 | Thu June 24 | 325          |
| B27-25 | 2    | Tue June 29 | Thu July 1  | 300, was 320 |
| B27-26 | 3    | Mon July 5  | same        | 300, was 325 |
| B27-27 | 4    | Tue July 6  | Thu July 8  | 300, was 330 |
| B27-28 | 5    | Mon July 12 | same        | 300, was 320 |
| B27-29 | 6    | Tue July 13 | Thu July 15 | 300, was 325 |
| B27-30 | 1    | Mon July 19 | same        | 300, was 325 |
| B27-31 | 2    | Tue July 20 | Thu July 22 | 300, was 315 |
| B27-33 | 4    | Tue July 27 | Thu July 29 | 320          |
| B27-35 | 6    | Tue Aug 3   | Thu Aug 5   | 325          |
| B27-37 | 2    | Tue Aug 10  | Thu Aug 12  | 310          |

**Why.** A green and fruit pile makes most of its heat from day 3 to day 6. Load two back to back and both peak together, and the biofilter can't take that much warm air. Your plan runs short of air more than half the hours from June 21 to July 25. The hottest spots pass 160 around July 3, July 17 and July 23. The worst stretch is not the 108 degree week. It is the muggy one before it.

If every number were perfect your plan would just squeak by, with a hottest reading near 155. Our air meters can be off 4 percent, and that alone sends it past 165. With the two changes the hottest reading is about 153, and it stayed under 155 in every worse case we tried. Wednesday costs you the same and leaves less room, about 155. Thursdays with full piles get to 158, which is too close.

**To save \$1,920:** if the dairy piles due July 27 and August 10 can wait until August 10 and 17, skip July 29 and go back to Tuesdays on August 3. Put the August 3 fruit pile in Zone 4, then Zone 6 on August 10 and Zone 2 on August 17.

**Watch the 72 hours on culls.** Fruit that lands between the Thursday load and 2 pm Friday is too old by Monday afternoon. Ask the packing houses to skip that window. On your plan as drawn the gap is three days, Tuesday afternoon to Friday.

**Nights.** Nobody has to be there. The panel runs the air, texts you and Keoni if something is wrong, and starts itself again after an outage. If a text says "possible fire", don't open the pile. Call the fire district.

##### 2. Equipment

Tags are on P&ID 2631-02. All of it is in place or on the shelf except one card.

| Item             | Tag                                              | What matters to the program                                                                   |
|------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Fan              | F-101                                            | 40 hp, 480 V, VFD, 49 A. 262 acfm per Hz measured. 20 to 60 Hz.                               |
| Zone dampers     | ZD-1 to ZD-6                                     | 14 in., 90 s stroke, 4 mA = closed. Stay where they are on loss of 24 V. Leak about 3 % shut. |
| Dilution damper  | DD-101                                           | 24 in., outside air, 30 s stroke, 4 mA = closed. Turn the hub to spring OPEN.                 |
| Biofilter        | BF-1                                             | 60 x 50 ft, 3.70 ft of media by survey: 11,100 ft³. Not the 12,000 in the order.              |
| Spray            | SV-108                                           | Three fog nozzles, 1.0 gpm, on or off. 40 ft of bare pipe, hand drain.                        |
| Zone instruments | TE-1 to 6, FT-1 to 6                             | Exhaust temperature and air flow in each lateral                                              |
| Lances           | TT-1A-1 to TT-6B-7                               | Two per zone, at 1, 4 and 7 ft, by radio every 10 min. Each has an age tag.                   |
| Header and bed   | PT-101, PDT-107, FT-107, TE-107A/B, TE-109A to D | Static is upstream of the dilution tee. FT-107 and TE-107 are after the spray.                |
| Outside air      | TT-110, MT-110                                   | North wall of the shed                                                                        |
| Oxygen           | AT-101, SV-1 to 7, P-102, CH-101                 | One analyzer shared by six zones and outside air                                              |
| Panel            | CP-1                                             | CCA-4100, 9 slots, 30 min UPS, then the generator. The generator does not run the fan.        |

**One card is short.** The job has 20 analog inputs and slots 4 and 5 hold 16. Buy one CCA-4131 (8-channel analog input) for slot 9, where the CCA-4199 cover is. It is \$180 to \$310 and takes a week. TT-110, MT-110, PDT-107 and FT-108 land on it. The 24 V supply goes from 5.8 A to about 6.0 A of 10.

**What is full.** RTD inputs (12 of 12), analog outputs (8 of 8) and slots. Nothing can be added there without changing the rack. One spare relay in slot 8 (channel 14, YC-101) feeds 24 V to DD-101, so the program can let go of the damper and the spring opens it.

**Why DD-101 springs open.** If its actuator loses power with the fan running, shut would send 138 to 150 °F air into a bed limited to 104. Open sends outside air. The piles get less air and warm a few degrees an hour, and there is time to answer a text. When the fan stops, the panel drives it shut.

##### 3. Modes

| Mode | What it does                                                                                                                              |
|------|-------------------------------------------------------------------------------------------------------------------------------------------|
| OFF  | Fan stopped, all dampers commanded shut, spray and sampling off. Allowed only if no zone is on air, or with a supervisor login.           |
| HAND | Operator sets fan speed, dampers and spray from the screen. Still enforced: 14,200 acfm limit, A-01 to A-07, A-18 and the freeze lockout. |
| AUTO | Everything in sections 4 and 5 runs. This is the normal mode, day and night.                                                              |

**HOA switch (HS-101).** Overrides the screen. In HAND the VFD runs from its keypad, the panel keeps running the dampers and spray, and a text goes out. In OFF the fan is stopped and the panel follows FAN DOWN. The switch has only an in-AUTO contact, so the panel tells HAND from OFF by whether YS-101 says the fan is running.

**Hand time.** The order allows 72 hours of manual operation in a calendar quarter. The panel counts every minute that the HOA is not in AUTO, or the screen is not in AUTO, or any zone with a pile in it is in hand. Text at 48 h, again at 60 h. One zone left in hand goes back to AUTO after 4 h.

**States inside AUTO.** START (section 8), RUN, TIGHT AIR (4.6), HOT INLET (5.6), FAN DOWN (8.1). The state shows at the top of the screen.

**Logins.** Operator: start and end a batch, acknowledge alarms, HAND. Supervisor: everything marked Supervisor in section 6. CCA: tuning, survey and clamps.

##### 4. Zone aeration

###### 4.1 Stages

Every zone runs by itself through these stages. GF is the fruit mix and DS is the dairy mix. The operator enters batch number, recipe, volume, the time the oldest culls were received, then presses START AIR. Hours on air count from there.

| Stage   | What the zone holds                                                                    | Goes to the next stage when              |
|---------|----------------------------------------------------------------------------------------|------------------------------------------|
| EMPTY   | Damper shut                                                                            | Operator presses LOADING                 |
| LOADING | 300 acfm, so fumes from a half-built pile go to the bed                                | Operator presses START AIR               |
| HEAT-UP | Flow: 450 acfm GF, 300 acfm DS, or the oxygen floor (4.4) if higher                    | TE-n is 135 °F or over for 20 min        |
| PEAK    | TE-n at 138 °F                                                                         | 168 h on air GF, 72 h DS                 |
| HOLD    | TE-n at 150 °F                                                                         | 72-hour counter reaches 78 h (4.5)       |
| FINISH  | Setpoint falls from 150 to 137 °F at 0.5 °F per hour. The ramp waits during TIGHT AIR. | 20 full days on air and counter complete |
| READY   | As FINISH. Screen shows "OK to tear down".                                             | Operator presses END BATCH; damper shuts |

END BATCH before READY needs a supervisor login and is logged with a reason.

**Why PEAK before HOLD on fruit.** At its peak a fruit pile needs 1,700 to 2,100 acfm, and that much air chills the top foot to about 115 °F. The 72 hours at 131 cannot be met while that is going on. By day 7 the pile needs about half the air and the top foot stays above 132.5. The dairy mix can go straight to HOLD at 72 h. Batches B26-31 and B26-34 both did this by hand: 127 and 145 hours in a row over 131 at all six points.

###### 4.2 Temperature to flow: TIC-nA

PV is TE-n, filtered 60 s. Output is a flow request, 0 to 100 % = 0 to 3,000 acfm. DIRECT. Kc 12, Ti 540 min, Td 0. Clamps: zone floor (low) and 2,200 acfm (high). When HEAT-UP ends, preset the output to 1,300 acfm for GF or 700 for DS, then release. Without the preset the pile overshoots about 3 °F.

TIC-nB is a second block with the same tuning and a fixed 150 °F setpoint. It answers one question for TIGHT AIR: how much air does this pile need just to stay at 150? Below 147 °F it tracks the flow in use. At 147 °F and up it is released.

###### 4.3 Flow to damper: FIC-n

PV is FT-n in acfm at duct temperature, filtered 10 s. Setpoint is the final request from 4.6. Output is ZD-n. REVERSE. Kc 0.25, Ti 0.2 min, clamps 0 to 100 %. Do not send a change smaller than 0.5 %. In EMPTY, or with the fan off, the output is 0 % and the block tracks it.

###### 4.4 Oxygen floor and sample scan

The analyzer visits each zone under 14 days on air, then outside air. A round starts every 30 min and takes 27.7 min with all six, so every clock hour holds at least one good reading even if one round is lost. Zones past 14 days and empty zones are skipped. One valve is open at a time. Each tube is dead until its valve opens, so each visit flushes three volumes, settles 60 s and averages 30 s.

| Zone     | 1   | 2   | 3   | 4   | 5   | 6   | Outside |
|----------|-----|-----|-----|-----|-----|-----|---------|
| Dwell, s | 190 | 210 | 240 | 260 | 290 | 320 | 150     |

Outside air must read 20.9 ± 0.4 %. If not, text and keep using the last good check for 24 h. After each visit:

> OxFloor_n = FT-n during the visit x (20.9 - O2 reading) / (20.9 - 13.0)
>
> clamp 150 to 1,200 acfm

The zone floor is the larger of 150 acfm, OxFloor_n and, in HEAT-UP, the stage flow. No cut or override goes under it. Both logged batches fell to about 10.2 % oxygen in warm-up at 145 to 155 acfm. That is why the warm-up flows went up.

###### 4.5 The 72-hour counter

One retentive counter per zone, from all six lance points, checked every minute on the last good reading.

- Counts while all six are 132.5 °F or over (131 plus the 1.5 °F lance error).

- Holds between 131.0 and 132.5, or while any point is older than 30 min.

- Resets to zero when any point reads under 131.0, or any point is missing for 60 min.

- At 72 h it logs the start and end and stops resetting. HOLD runs on to 78 h.

- It runs in every stage and through power cuts, because the lances and gateway stay powered.

If a 1 ft point stays under 132.5 for 12 h in HOLD, raise that zone's HOLD setpoint 1 °F, again every 12 h, to 153 at most.

###### 4.6 TIGHT AIR: sharing when the bed is full

The bed can only take so much heat. On a muggy afternoon two young fruit piles can ask for more. UY-100 works it out every 60 s. Air properties are in 5.1. A_n is the TIC-nA request. M_n is the must-have: the TIC-nB output at 147 °F and up, otherwise the zone floor. In LOADING and HEAT-UP, A_n = M_n = the stage flow.

> q(F) = F x 60 / v(TE-n) x ( h(TE-n) - h_out ) heat carried by flow F, Btu/h
>
> CAP = KT x 14,200 x 60 / 15.84 x ( 77.3 - h_out ) heat the bed can take, Btu/h
>
> WANT = sum of q(A_n) MUST = sum of q(M_n)
>
> S1 = 1 if MUST \<= CAP, else CAP / MUST
>
> S2 = 1 if WANT \<= CAP, else (CAP - MUST) / (WANT - MUST), not under 0
>
> REQ_n = S1 x M_n + S2 x ( A_n - M_n ) to FIC-n, never under the floor

14,200, 15.84 and 77.3 are for 3.70 ft of media and a 102 °F setpoint. Calculate them from SP-03 and SP-04 so they follow a new survey. When S2 is under 0.99 the state is TIGHT AIR. It ends when S2 has been 1.00 for 10 min. **Tracking:** while S2 is under 1, TIC-nA tracks REQ_n. While S1 is under 1, TIC-nB tracks REQ_n too.

**Trim.** KT starts at 1.00. If TE-107 is over 102.5 °F and DD-101 is over 95 % for 5 min, lower KT by 0.01 a minute, to 0.80 at least. When TE-107 is under 102.2 °F and DD-101 under 90 %, raise it 0.005 a minute, back to 1.00.

This lets piles in PEAK drift up from 138 toward 150 in the afternoon and come back at night. A pile has enough mass to soak up about 2.6 million Btu that way. On the recommended schedule it happens in 139 of 1,512 summer hours. As drawn it would be 508.

###### 4.7 Hot piles

155 °F at any point: text. 158 °F: that zone asks for 2,200 acfm and its M_n equals 2,200, so it is served first, until all its points are under 152 °F. 170 °F, or still climbing from 158 with the damper open: that is not composting heat, and more air feeds it. The damper shuts and locks and the text says possible fire. See A-16 to A-18.

##### 5. Biofilter

###### 5.1 Air properties used by the calculations

T in °F, RH as a fraction, at 1,050 ft. Pile exhaust is saturated (RH = 1). Good to 0.2 % from 32 to 155 °F; below 32 °F use it as it is, the moisture is too small to matter.

> pws(T) = 0.08859 x exp( 17.27 x (T - 32) / (T + 395.14) ) psia
>
> W(T,RH) = 0.62195 x RH x pws / ( 14.147 - RH x pws ) lb water/lb dry air
>
> h(T,W) = 0.24 x T + W x ( 1061 + 0.444 x T ) Btu/lb dry air
>
> v(T,W) = 0.370486 x (T + 459.67) x (1 + 1.607858 x W) / 14.147 ft3/lb dry air

Check values: at 102 °F saturated W = 0.0477, h = 77.3, v = 15.84. At 138 °F saturated W = 0.1498, h = 201.2, v = 19.42.

###### 5.2 Inlet temperature: TIC-107 on DD-101

PV is the higher of TE-107A and B. Setpoint 102 °F. DIRECT. Ti 1.1 min, Td 0, clamps 10 to 100 % while the fan runs. The 10 % keeps enough air moving to prove flow when only a few old piles are on. The damper moves most of its air in the first third, so Kc follows its position (ZT-101), written every second:

> 30 % open or less Kc = 3.0
>
> 30 to 58 % open Kc = 3.0 + 4.0 x (ZT-101 - 30) / 28
>
> 58 % open or more Kc = 7.0

From Amy's tests the gain is 0.36 % per % near 26 % open on a cool morning, and 0.15 near 64 % open on a dry afternoon with the spray on. Dead time is 15 s and time constant 65 s. A 5 °F upset peaks about 2 °F and is back inside half a degree in under 4 min. 102 is the 104 limit less 1.0 for the RTD and 1.0 for movement.

###### 5.3 Fan speed: PIC-101, with FIC-107 on top

**PIC-101** holds header static. PV is PT-101, filtered 3 s. Start at -4.0 in. wg. Static gets more negative as the fan speeds up, so the action is DIRECT. Kc 0.3, Ti 0.13 min.

**Static reset.** Every 120 s in AUTO, look at the most open zone damper. Over 85 %: setpoint 0.1 more negative. Under 65 %: 0.1 less. Limits -6.0 and -1.5. If FIC-107 is in control, do not step it more negative.

**FIC-107** is the limit. PV is FT-107, filtered 10 s. Setpoint is SP-03, 14,200 acfm. REVERSE. Kc 0.3, Ti 0.13 min. The lower of the two outputs goes to the VFD. Both blocks track the one that wins. Clamps 33.3 to 100 % (20 to 60 Hz). The fan reaches the limit near 54 Hz and 40 A, so the bed runs out before the fan.

###### 5.4 Spray and inlet humidity

There is no humidity probe. The order allows a calculated value. MY-107 runs every 10 s:

> m_n = FT-n x 60 / v(TE-n) dry air from each zone, lb/h
>
> mx = sum of m_n
>
> m_b = FT-107 x 60 / v(TE-107) dry air through the bed, taken as saturated
>
> md = m_b - mx, not under 0 outside air
>
> RH0 = 100 x \[ sum(m_n x W(TE-n)) + md x W_out \] / ( m_b x W(TE-107) ) spray ignored
>
> RH = RH0 + 100 x 0.25 x 500 x FT-108 / ( m_b x W(TE-107) ) not over 100
>
> FT-108 in gpm; 500 is lb/h per gpm; 0.25 is SP-13

SV-108 opens when RH0 is under 98 % for 2 min, and closes when RH0 is over 105 % for 10 min. Minimum run is 5 min. It also needs the fan proven, FT-107 over 1,000 acfm and no freeze lockout. Leave it on between those numbers. With the spray on, TIC-107 needs less outside air and RH0 jumps from about 80 to about 99, so an OFF point near 100 would make the valve cycle. Extra water runs to the sump.

On a dry 88 °F day with the spray off the inlet was only 73 to 80 % RH, so losing the spray in summer is a deviation within the hour. Alarm A-10 is urgent for that reason.

###### 5.5 Residence time

> Residence time, s = 3,000 x SP-01 x 60 / FT-107
>
> SP-03, acfm = INT( 3,000 x SP-01 x 60 / 45 / 1.04 / 100 ) x 100

At 3.70 ft the 45 s limit is 14,800 acfm. The pitot can read 4 % low, so the program stops at 14,200, which reads 46.9 s. If the bed has settled to 3.55 ft by next July, 14,200 is still exactly 45 s. Survey it again in May, and enter the new depth. The limit moves by itself, and the recommended loading still works at 3.55 ft. The October 2026 survey runs out on October 20, 2027, so the next one has to be done by then whether or not the media top-up is.

###### 5.6 HOT INLET

TE-107 over 108 °F for 2 min: DD-101 to 100 %, every zone to its floor, beacon, horn, text. It ends when TE-107 has been under 101 °F for 10 min, then zones open again one at a time, 120 s apart. Over 115 °F for 10 min stops the fan. Stopping the fan is last because the piles need air.

###### 5.7 Cold weather

Below about 60 °F outside, hot exhaust and cool air make a wet mix with no spray. At 40 °F outside the panel texts "drain the spray line". At 38 °F SV-108 locks shut. It unlocks over 42 °F once the operator confirms the drain is closed and the line is full. No spray is needed in freezing weather, so the lockout costs nothing. In winter the inlet will often sit under 102 °F with DD-101 nearly shut. That is fine. A-31 watches the media.

###### 5.8 Sump, pressure drop and opening the bed

P-111 starts when LSH-111 closes and runs 3 min after it opens. Bed drop was 2.1 in. wg at 12,600 acfm; alarms are at 5.0 and 0.5. There is no bypass, so the bed cannot be opened while any pile is under 14 days. Plan the October 2027 top-up around that.

##### 6. Setpoints

Every number has a default. The reason for each is beside it. Limits marked fixed are not on the screen.

| No.                   | Setpoint                                                 | Default                        | Range                     | Who can change it | Why                                                                                                                            |
|-----------------------|----------------------------------------------------------|--------------------------------|---------------------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **BIOFILTER AND FAN** |                                                          |                                |                           |                   |                                                                                                                                |
| SP-01                 | Media depth, survey average                              | 3.70 ft                        | 2.00 to 4.00              | CCA               | 12-point rod survey, Oct 20, 2026                                                                                              |
| SP-02                 | Survey date                                              | Oct 20, 2026                   | \-                        | CCA               | Order 2.2: good for 12 months. Text at 330 days.                                                                               |
| SP-03                 | Bed flow limit (calculated)                              | 14,200 acfm                    | fixed                     | Calculated        | INT(3000 x SP-01 x 60/45/1.04/100) x 100. The 1.04 is meter error.                                                             |
| SP-04                 | Bed inlet temperature                                    | 102.0 °F                       | 90.0 to 103.0             | Supervisor        | 104 limit, less 1.0 RTD error, less 1.0 for loop movement                                                                      |
| SP-05                 | Header static, starting value                            | -4.0 in. wg                    | -6.0 to -1.5              | Supervisor        | Zone 6 wide open gets 2,050 acfm here                                                                                          |
| SP-06                 | Header static reset, most-open zone damper, high / low   | 85 / 65 % open                 | 50 to 95                  | Supervisor        | Keeps dampers where they can still move both ways                                                                              |
| SP-07                 | Header static reset step / interval                      | 0.1 / 120 in. wg / s           | fixed                     | CCA               | Slower than the 90 s damper stroke                                                                                             |
| SP-08                 | F-101 speed, low / high clamp                            | 20 / 60 Hz                     | fixed                     | CCA               | 20 is the VFD limit as found; 60 is nameplate                                                                                  |
| SP-09                 | F-101 start speed                                        | 25 Hz                          | 20 to 35                  | CCA               | About 6,500 acfm: enough to prove flow, easy on cold duct                                                                      |
| SP-10                 | DD-101 preset for starts                                 | 60 % open                      | 30 to 100                 | CCA               | Damper needed on a July afternoon is 50 to 60 %                                                                                |
| SP-11                 | Spray ON below / OFF above (calculated RH without spray) | 98 / 105 %                     | 90 to 115                 | Supervisor        | Starting the spray moves this number from about 80 to about 99, so OFF must sit above 99                                       |
| SP-12                 | Spray minimum run                                        | 5 min                          | 1 to 30                   | CCA               | Stops valve chatter                                                                                                            |
| SP-13                 | Spray credit in the RH calculation                       | 0.25                           | 0 to 0.6                  | CCA               | Bump test C needed 0.13 to 0.19 of the water evaporated and got it; the worst hour in the check needs 0.21. Prove at start-up. |
| SP-14                 | Spray freeze lockout / release                           | 38 / 42 °F outside             | 32 to 50                  | Supervisor        | 40 ft of bare pipe. Below 60 °F the mix is wet without spray.                                                                  |
| SP-15                 | Drain-the-line text                                      | 40 °F outside                  | 35 to 50                  | Supervisor        | Gives an evening warning before lockout                                                                                        |
| SP-16                 | DD-101 low limit while the fan runs                      | 10 % open                      | 0 to 30                   | CCA               | Keeps flow provable when few piles are on                                                                                      |
| **ZONES**             |                                                          |                                |                           |                   |                                                                                                                                |
| SP-20                 | LOAD flow                                                | 300 acfm                       | 150 to 600                | Operator          | Keeps a half-built pile under suction                                                                                          |
| SP-21                 | HEAT-UP flow, GF                                         | 450 acfm                       | 300 to 800                | Supervisor        | 145 acfm let oxygen fall to 10.2 %                                                                                             |
| SP-22                 | HEAT-UP flow, DS                                         | 300 acfm                       | 200 to 800                | Supervisor        | 155 acfm let oxygen fall to 10.3 %                                                                                             |
| SP-23                 | PEAK exhaust temperature                                 | 138.0 °F                       | 131.0 to 145.0            | Supervisor        | As run by hand; leaves 12 °F of pile to soak up hot afternoons                                                                 |
| SP-24                 | HOLD exhaust temperature                                 | 150.0 °F                       | 145.0 to 153.0            | Supervisor        | Top foot runs 8 to 18 °F cooler than exhaust                                                                                   |
| SP-25                 | FINISH exhaust temperature                               | 137.0 °F                       | 131.0 to 150.0            | Supervisor        | As logged                                                                                                                      |
| SP-26                 | HOLD start, GF                                           | 168 h on air                   | 120 to 240                | Supervisor        | Before this a fruit pile needs so much air the top foot goes cold                                                              |
| SP-27                 | HOLD start, DS                                           | 72 h on air                    | 48 to 240                 | Supervisor        | DS never needs that much air                                                                                                   |
| SP-28                 | HOLD release, 72-hour counter                            | 78 h                           | 72 to 120                 | Supervisor        | 72 in the order plus 6                                                                                                         |
| SP-29                 | 72-hour counter counts at / resets below                 | 132.5 / 131.0 °F               | fixed                     | CCA               | 131 is the order; 1.5 is lance error                                                                                           |
| SP-30                 | FINISH ramp                                              | 0.5 °F/h                       | 0.1 to 2.0                | Supervisor        | A pile gives up 2.7 million Btu on the way down                                                                                |
| SP-31                 | Zone flow floor / ceiling                                | 150 / 2,200 acfm               | fixed                     | CCA               | Lowest steady flow in the logs / needs -4.6 in. wg at Zone 6                                                                   |
| SP-32                 | PEAK output preset, GF / DS                              | 1,300 / 700 acfm               | fixed                     | CCA               | Stops a 3 °F overshoot at the end of warm-up                                                                                   |
| SP-33                 | Oxygen the floor flow aims for                           | 13.0 % dry                     | 11.0 to 18.0              | Supervisor        | 3 points over the order                                                                                                        |
| SP-34                 | Oxygen floor flow, low / high clamp                      | 150 / 1,200 acfm               | fixed                     | CCA               | A fruit pile at its peak needs about 620 acfm for oxygen alone                                                                 |
| SP-35                 | Full days on air before READY                            | 20 days                        | 15 to 60                  | Supervisor        | Duane, Nov 9                                                                                                                   |
| **TIGHT AIR**         |                                                          |                                |                           |                   |                                                                                                                                |
| SP-40                 | Priority pile temperature                                | 150.0 °F                       | 145.0 to 153.0            | CCA               | A pile at or over this is served first                                                                                         |
| SP-41                 | Trim down / up                                           | 0.01 / 0.005 per min           | fixed                     | CCA               | Corrects for meter error when DD-101 is wide open                                                                              |
| SP-42                 | Enter / leave TIGHT AIR                                  | 0.99 / 1.00 for 10 min         | fixed                     | CCA               | Stops flicker                                                                                                                  |
| **OXYGEN SCAN**       |                                                          |                                |                           |                   |                                                                                                                                |
| SP-50                 | Round start interval                                     | 30 min                         | fixed                     | CCA               | Two chances in every clock hour                                                                                                |
| SP-51                 | Dwell, zones 1 to 6                                      | 190, 210, 240, 260, 290, 320 s | fixed                     | CCA               | Three line volumes, 60 s settle, 30 s average                                                                                  |
| SP-52                 | Dwell, outside air                                       | 150 s                          | fixed                     | CCA               | Same rule, 20 ft of tube assumed                                                                                               |
| **LOOPS**             |                                                          |                                |                           |                   |                                                                                                                                |
| SP-60                 | TIC-107 Kc                                               | 3.0 to 7.0                     | 1.0 to 10.0               | CCA               | 3.0 at 30 % open and below, 7.0 at 58 % and above, straight line between                                                       |
| SP-61                 | TIC-107 Ti                                               | 1.1 min                        | 0.5 to 5.0                | CCA               | 65 s measured                                                                                                                  |
| SP-62                 | TIC-1A to 6A and 1B to 6B Kc / Ti                        | 12 / 540 min                   | 5 to 20 / 200 to 1,000    | CCA               | 144 acfm per °F, 9 h integral                                                                                                  |
| SP-63                 | FIC-1 to 6 Kc / Ti                                       | 0.25 / 0.2 min                 | 0.05 to 1.0 / 0.1 to 2.0  | CCA               | 90 s damper                                                                                                                    |
| SP-64                 | PIC-101 Kc / Ti                                          | 0.3 / 0.13 min                 | 0.05 to 1.0 / 0.05 to 2.0 | CCA               | Fan table slope                                                                                                                |
| SP-65                 | FIC-107 Kc / Ti                                          | 0.3 / 0.13 min                 | 0.05 to 1.0 / 0.05 to 2.0 | CCA               | Fan table slope                                                                                                                |
| **POWER AND MODES**   |                                                          |                                |                           |                   |                                                                                                                                |
| SP-70                 | VFD healthy before restart                               | 60 s                           | 30 to 600                 | CCA               | Rides through a second dip                                                                                                     |
| SP-71                 | Purge on outside air                                     | 120 s                          | 60 to 600                 | CCA               | Clears hot wet air from the header                                                                                             |
| SP-72                 | Time between zone openings                               | 120 s                          | 90 to 600                 | CCA               | One damper stroke plus settling                                                                                                |
| SP-73                 | Hand time, warning / alarm                               | 48 / 60 h per quarter          | fixed                     | CCA               | Order 4.2 allows 72                                                                                                            |
| SP-74                 | Zone hand time-out                                       | 4 h                            | 1 to 12                   | Supervisor        | So nobody leaves one in hand overnight                                                                                         |
| SP-75                 | Alarm repeat if not acknowledged                         | 15 min                         | 5 to 60                   | Supervisor        | Nobody is at the yard 5:30 pm to 6 am                                                                                          |

###### 6.1 Loops in block form

For the block as written in the PLC notes: E and CO in % of span, Ti in minutes, Td = 0, 1 s scan. DIRECT: E = PV - SP. REVERSE: E = SP - PV. Bias is 0; presets go in through tracking.

| Block   | PV and span             | SP          | Output                       | Action  | Kc         | Ti, min | Clamps, %     | Tracks                                       |
|---------|-------------------------|-------------|------------------------------|---------|------------|---------|---------------|----------------------------------------------|
| TIC-nA  | TE-n, 0-250 °F          | Stage       | Flow request, 0-3,000 acfm   | DIRECT  | 12         | 540     | Floor to 73.3 | REQ_n when S2 \< 1, or stage flow            |
| TIC-nB  | TE-n, 0-250 °F          | 150 °F      | Must-have flow, 0-3,000 acfm | DIRECT  | 12         | 540     | Floor to 73.3 | Flow in use below 147 °F; REQ_n when S1 \< 1 |
| FIC-n   | FT-n, 0-3,000 acfm      | REQ_n       | ZD-n                         | REVERSE | 0.25       | 0.2     | 0 to 100      | 0 % when shut; hand value                    |
| TIC-107 | Higher TE-107, 0-250 °F | 102 °F      | DD-101                       | DIRECT  | 3.0 to 7.0 | 1.1     | 10 to 100     | Preset or forced value                       |
| PIC-101 | PT-101, -10 to 0 in. wg | -4.0, reset | F-101                        | DIRECT  | 0.3        | 0.13    | 33.3 to 100   | Selected output                              |
| FIC-107 | FT-107, 0-20,000 acfm   | SP-03       | F-101                        | REVERSE | 0.3        | 0.13    | 33.3 to 100   | Selected output                              |

##### 7. Alarms and interlocks

Urgent: text now, beacon on, repeat every 15 min until acknowledged, and go to the second number after the second repeat. Duane first, then Keoni. Text: one text. All alarms are logged.

| No.  | Cause and trip point                                                                               | Delay  | Action                                                                                                                                    | Reset                                | Text                         |
|------|----------------------------------------------------------------------------------------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|------------------------------|
| A-01 | F-101 fault, power good. VFD healthy contact opens, no UPS event within 30 s                       | 2 s    | FAN DOWN sequence. No automatic restart.                                                                                                  | Manual                               | Urgent                       |

… (the rest is in the original file)

## 2631\_Design\_Workbook\_Rev0.xlsx

[Open the file](output/2631_Design_Workbook_Rev0.xlsx) · Excel workbook, 8.8 MB

**Sheet: Read me**

| Job 2631, Roza Slope Compost: control design workbook |   |
|---|---|
| Rev 0, November 17, 2026. Goes with the control narrative and P&amp;ID 2631-02. |   |
| Answer |   |
| The plan as drawn does not work. The recommended schedule does. Both are checked live, side by side, on the Results sheet: weekly table in rows 5 to 15, pass or fail in rows 18 to 24. |   |
| To try another schedule, edit the yellow cells on the right side of the Schedule sheet and read the RECOMMENDED columns on Results. |   |
| Excel recalculates in a few seconds. The two hourly sheets hold about 330,000 formulas. |   |
| Sheets |   |
| Basis | Every input, the permit limits, the survey, instrument errors and the picked numbers with reasons. Yellow = input. |
| Bump tests | Amy's three damper tests: gain, timing, and the air and water balance that proves the mixing model |
| Log GF, Log DS | The two batch logs with heat release worked out hour by hour |
| Heat curve | Heat per cubic yard against hours on air, checked against oxygen used |
| Weather | Last summer, with the bed's capacity each week |
| Schedule | Duane's plan and the recommended one. Change the right-hand one to try others. |
| Hourly as drawn, Hourly recommended | The floor and biofilter every hour, all six zones |
| Results | Weekly summary, pass or fail, what-ifs, 72-hour hold by batch |
| Loop tuning, Loop check | Kc and Ti for every loop, in Liam's block form, then run against the measured process |
| Oxygen scan | Flush and dwell times for each sample tube |
| Setpoints, Alarms, Cause and effect, IO list | What gets programmed and wired |
| How the hourly check works |   |
| 1. Each pile makes heat by its age (Heat curve). Air leaves the pile saturated at the exhaust temperature and carries that heat off. |   |
| 2. The bed can pass only so much air, at 102 °F and wet. That fixes how much heat it can take, and that depends on how warm and humid it is outside. |   |
| 3. If the floor wants more than the bed can take, piles at 150 °F or over are served first and the rest share what is left. Whatever heat does not leave warms the pile. |   |
| 4. Every zone always gets enough air for 13 % oxygen. After 14 days piles still go through the bed, because there is no other path. |   |
| 5. Weather is last summer's, hour for hour. Heat is the logged heat plus 4 %. |   |

**Sheet: Basis**

| Design basis |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Everything else calculates. Change a yellow cell and the hourly sheets follow. |   |   |   |   |   |   |   |
| Site |   |   |   |   |   |   |   |
| Elevation | 1050 | ft | Field notes, power and weather |   |   |   |   |
| Barometric pressure | 14.1469 | psia | Standard atmosphere at that elevation |   |   |   |   |
| Order 2026-NSR-14 limits |   |   |   |   |   |   |   |
| Residence time, minimum | 45 | s | Condition 2.2, clock-hour average |   |   |   |   |
| Inlet temperature, maximum | 104 | °F | Condition 2.3, clock-hour average |   |   |   |   |
| Inlet humidity, minimum | 95 | % RH | Condition 2.4, clock-hour average |   |   |   |   |
| Zone exhaust oxygen, minimum | 10 | % dry | Condition 2.5, zones under 14 days |   |   |   |   |
| Pile temperature, maximum | 160 | °F | Owner's limit, D. Whitfield Nov 9 |   |   |   |   |
| Biofilter volume, rod survey Oct 20, 2026 (ft) |   |   |   | Survey points |   |   |   |
| North: East, E-center, W-center, West | 3.65 | ft | 3.6  3.8  3.7  3.5 | 3.6 | 3.8 | 3.7 | 3.5 |
| Middle: East, E-center, W-center, West | 3.75 | ft | 3.9  3.7  3.6  3.8 | 3.9 | 3.7 | 3.6 | 3.8 |
| South: East, E-center, W-center, West | 3.7 | ft | 3.7  3.6  3.8  3.7 | 3.7 | 3.6 | 3.8 | 3.7 |
| Surveyed average depth | 3.7 | ft | Mean of 12 evenly spaced points. The order says use the survey, not the 4.0 ft it was approved at. |   |   |   |   |
| Depth used in this run | 3.7 | ft | Type 3.55 here to see the bed after nine more months at the settling rate seen so far (0.3 ft in 18 months) |   |   |   |   |
| Plan area inside walls | 3000 | ft² | Taped Sept 8, 2026 |   |   |   |   |
| Media volume | 11100 | ft³ | 12,000 ft³ was approved; this is what is there |   |   |   |   |
| Flow that gives exactly 45 s | 14800 | acfm | At inlet temperature and pressure |   |   |   |   |
| Flow station error | 4 | % rdg | Field notes, averaging pitot, installed |   |   |   |   |
| Air limit used by the controls | 14200 | acfm | Reading at which the true flow can still not break 45 s. Rounded down to 100. At 3.55 ft and no meter error this flow is also exactly 45 s. |   |   |   |   |
| Residence time at the air limit | 46.9014 | s | As indicated |   |   |   |   |
| Biofilter inlet |   |   |   |   |   |   |   |
| RTD error, installed | 1 | °F | Field notes |   |   |   |   |
| Allowance for loop movement | 1 | °F | Loop check sheet: one hard upset moves the clock-hour average 0.3 °F or less; the rest is for spray starts and zone changes |   |   |   |   |
| Inlet temperature setpoint | 102 | °F | TIC-107 |   |   |   |   |
| Saturated humidity ratio at setpoint | 0.0477 | lb/lb |   |   |   |   |   |
| Saturated enthalpy at setpoint | 77.2671 | Btu/lb | per lb dry air, 0 °F dry air / 32 °F water |   |   |   |   |
| Saturated volume at setpoint | 15.8378 | ft³/lb |   |   |   |   |   |
| Dry air through the bed at the air limit | 53795.3 | lb/h |   |   |   |   |   |
| Fan heat carried | 0 | Btu/h | The bump tests balance to within about 0.3 °F with none. 79,000 is the full shaft heat at 54 Hz; tested on the Results sheet. |   |   |   |   |
| Humidity designed for | 97 | % RH | 95 plus 2 for instrument error |   |   |   |   |
| Spray flow | 1 | gpm | Field notes, three nozzles at 60 psi |   |   |   |   |
| Spray water | 500.4 | lb/h |   |   |   |   |   |
| Share of spray water credited as evaporated | 0.25 | - | Test C reached saturation with 0.13 to 0.19 evaporated (Bump tests sheet), so more was available. The worst hour here needs 0.21. Prove at start-up. |   |   |   |   |
| Piles |   |   |   |   |   |   |   |
| Pile heat capacity | 657 | Btu/yd³·°F | GF weighed 930 lb/yd³ at 58 % moisture: 930 x (0.58 x 1.0 + 0.42 x 0.30). DS works out within 1 %. Matches the warm-up and the two setpoint moves in the logs. |   |   |   |   |
| Heat multiplier on the logged batches | 1.04 | - | The logged heat was measured with a flow station that can read 4 % low, so both schedules are checked with 4 % more heat than the logs show. Type 1.00 to see the logs at face value. |   |   |   |   |
| Heat released per lb of oxygen used | 5900 | Btu/lb O2 | Logs: airside heat divided by oxygen used, steady hours (Log GF and Log DS, column T) |   |   |   |   |
| Oxygen the minimum flow is sized for | 13 | % dry | 3 points over the order |   |   |   |   |
| Dry air needed per Btu of pile heat | 0.0019 | lb/Btu | lb of dry air per Btu released to hold that oxygen |   |   |   |   |
| PEAK setpoint, exhaust | 138 | °F | What Keoni held by hand on both batches. Leaves 12 °F of pile mass to soak up a hot afternoon. |   |   |   |   |
| HOLD setpoint, exhaust | 150 | °F | Both logged batches needed 149 to 150 for the top foot to stay over 131 |   |   |   |   |
| FINISH setpoint, exhaust | 137 | °F | As logged |   |   |   |   |
| HOLD starts, GF | 168 | h on air | After the fruit peak. At 150 the flow is under 1,000 acfm by then, so the top foot stays over 132.5 |   |   |   |   |
| HOLD starts, DS | 72 | h on air | DS never needs enough air to chill the top foot |   |   |   |   |
| HOLD length used in the check | 96 | h | 72 h plus warm-up and margin. The panel ends it on the counter, not the clock. |   |   |   |   |
| FINISH ramp | 0.5 | °F/h | Lets a pile give up heat slowly; stops during tight air |   |   |   |   |
| Response time of zone temperature control | 4 | h | Loop tuning sheet |   |   |   |   |
| Tight-air priority temperature | 150 | °F | A pile at or over this gets air before the others |   |   |   |   |
| Zone flow ceiling | 2150 | acfm | Zone 6 pulled 2,050 at -4.0 in. wg wide open; 2,200 needs -4.6, which the fan makes at 51 Hz |   |   |   |   |
| HEAT-UP flow, GF | 450 | acfm | 145 acfm let oxygen fall to 10.2 % at 15 h |   |   |   |   |
| HEAT-UP flow, DS | 300 | acfm | 145 to 155 acfm let oxygen fall to 10.3 % at 39 h |   |   |   |   |
| Zone flow floor after HEAT-UP | 150 | acfm | Lowest flow the logs show as steady |   |   |   |   |
| Hottest lance point over exhaust | 2.5 | °F | Logs, 95th percentile of hottest lance minus exhaust (Log sheets) |   |   |   |   |
| Lance error | 1.5 | °F | Field notes |   |   |   |   |
| Top-foot point under exhaust: fixed part | 8 | °F | Logs, regression plus one standard deviation |   |   |   |   |
| Top-foot point under exhaust: per acfm | 0.0096 | °F/acfm | Logs, regression of exhaust minus coldest point on zone flow |   |   |   |   |
| Pile temperature when loaded | 80 | °F | Both logs started at 81 |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Bump tests**

| Dilution damper bump tests A, B, C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages, gain and timing calculate from the 5-second logger file at right (column N on). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | test | timestamp | elapsed\_s | dilution\_damper\_pct | bf\_inlet\_temp\_F | header\_static\_inwg | zone3\_flow\_acfm | bf\_flow\_acfm | fan\_hz |
|   | A before | A after | B before | B after | C before | C after | A | 2026-10-14 06:40:00 | 0 | 22 | 116.4 | -5.13 | 1620 | 12630 | 48 |
| Damper, % | 22 | 30 | 58 | 70 | 58 | 70 | A | 2026-10-14 06:40:05 | 5 | 22 | 116.5 | -5.12 | 1650 | 12570 | 48 |
| Inlet temp, °F | 116.55 | 109.387 | 101.475 | 99.185 | 95.3417 | 90.7433 | A | 2026-10-14 06:40:10 | 10 | 22 | 116.3 | -5.08 | 1640 | 12740 | 48 |
| Header static, in. wg | -5.1272 | -4.7693 | -4.0756 | -3.924 | -4.065 | -3.9185 | A | 2026-10-14 06:40:15 | 15 | 22 | 116.6 | -5.16 | 1660 | 12560 | 48 |
| Zone 3, acfm | 1640 | 1581.5 | 1460.83 | 1436.83 | 1460.28 | 1436.17 | A | 2026-10-14 06:40:20 | 20 | 22 | 116.5 | -5.13 | 1620 | 12730 | 48 |
| Bed flow, acfm | 12590.8 | 12621.3 | 12692.8 | 12689.8 | 12667.8 | 12685.8 | A | 2026-10-14 06:40:25 | 25 | 22 | 116.5 | -5.1 | 1630 | 12640 | 48 |
| Outside, °F | 48.6111 | 48.585 | 88.5167 | 88.51 | 87.9833 | 87.995 | A | 2026-10-14 06:40:30 | 30 | 22 | 116.6 | -5.18 | 1620 | 12560 | 48 |
| Outside RH, % | 64 | 64 | 17 | 17 | 17 | 17 | A | 2026-10-14 06:40:35 | 35 | 22 | 116.6 | -5.14 | 1650 | 12600 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:40:40 | 40 | 22 | 116.5 | -5.09 | 1640 | 12550 | 48 |
| Gain, °F per % damper | -0.8954 |   | -0.1908 |   | -0.3832 |   | A | 2026-10-14 06:40:45 | 45 | 22 | 116.5 | -5.17 | 1660 | 12520 | 48 |
| Gain, % of span per % | -0.3582 |   | -0.0763 |   | -0.1533 |   | A | 2026-10-14 06:40:50 | 50 | 22 | 116.5 | -5.11 | 1640 | 12530 | 48 |
| Time to 28.3 % of the move, s | 35 |   | 35 |   | 35 |   | A | 2026-10-14 06:40:55 | 55 | 22 | 116.5 | -5.1 | 1630 | 12590 | 48 |
| Time to 63.2 % of the move, s | 75 |   | 80 |   | 80 |   | A | 2026-10-14 06:41:00 | 60 | 22 | 116.6 | -5.12 | 1620 | 12740 | 48 |
| Time constant, s | 60 |   | 67.5 |   | 67.5 |   | A | 2026-10-14 06:41:05 | 65 | 22 | 116.5 | -5.17 | 1640 | 12590 | 48 |
| Dead time, s | 15 |   | 12.5 |   | 12.5 |   | A | 2026-10-14 06:41:10 | 70 | 22 | 116.5 | -5.12 | 1620 | 12550 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:41:15 | 75 | 22 | 116.6 | -5.12 | 1620 | 12580 | 48 |
| Time constant used, s | 65 | Full least-squares fits of the six moves give 61 to 69 s and 13 to 21 s. Includes the damper moving. |   |   |   |   | A | 2026-10-14 06:41:20 | 80 | 22 | 116.7 | -5.18 | 1650 | 12610 | 48 |
| Dead time used, s | 15 |   |   |   |   |   | A | 2026-10-14 06:41:25 | 85 | 22 | 116.8 | -5.18 | 1640 | 12620 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:41:30 | 90 | 22 | 116.5 | -5.08 | 1660 | 12650 | 48 |
| Air and water balance on each test (exhaust 138.5 °F saturated, no fan heat) |   |   |   |   |   |   | A | 2026-10-14 06:41:35 | 95 | 22 | 116.5 | -5.18 | 1670 | 12530 | 48 |
| Outside W, lb/lb | 0.0048 | 0.0048 | 0.005 | 0.005 | 0.0049 | 0.0049 | A | 2026-10-14 06:41:40 | 100 | 22 | 116.5 | -5.13 | 1640 | 12650 | 48 |
| Outside enthalpy | 16.8573 | 16.8458 | 26.7694 | 26.7666 | 26.5472 | 26.552 | A | 2026-10-14 06:41:45 | 105 | 22 | 116.8 | -5.12 | 1640 | 12560 | 48 |
| Exhaust W | 0.1522 | 0.1522 | 0.1522 | 0.1522 | 0.1522 | 0.1522 | A | 2026-10-14 06:41:50 | 110 | 22 | 116.5 | -5.06 | 1650 | 12500 | 48 |
| Exhaust enthalpy | 204.075 | 204.075 | 204.075 | 204.075 | 204.075 | 204.075 | A | 2026-10-14 06:41:55 | 115 | 22 | 116.3 | -5.08 | 1620 | 12590 | 48 |
| Bed W if saturated | 0.0758 | 0.0604 | 0.0372 | 0.0313 | 0.0385 | 0.0331 | A | 2026-10-14 06:42:00 | 120 | 22 | 116.5 | -5.18 | 1660 | 12490 | 48 |
| Bed enthalpy if saturated | 112.335 | 93.291 | 65.5028 | 58.4032 | 65.3292 | 58.2269 | A | 2026-10-14 06:42:05 | 125 | 22 | 116.7 | -5.17 | 1640 | 12640 | 48 |
| Exhaust share of dry air, saturated | 0.51 | 0.4083 | 0.2185 | 0.1784 | 0.2185 | 0.1784 | A | 2026-10-14 06:42:10 | 130 | 22 | 116.6 | -5.13 | 1640 | 12660 | 48 |
| Bed dry air, lb/h | 44622.4 | 46315.5 | 48900.3 | 49532 | 49246.2 | 50136.5 | A | 2026-10-14 06:42:15 | 135 | 22 | 116.6 | -5.1 | 1640 | 12550 | 48 |
| Dilution air, acfm | 4888.4 | 6126.37 | 9218.19 | 9815.38 | 9273.11 | 9924.53 | A | 2026-10-14 06:42:20 | 140 | 22 | 116.6 | -5.07 | 1640 | 12470 | 48 |
| Damper flow per root in. wg | 2181.78 | 2835.13 | 4442.7 | 4821.03 | 4477.44 | 4880.67 | A | 2026-10-14 06:42:25 | 145 | 22 | 116.6 | -5.12 | 1640 | 12650 | 48 |
| Damper curve on Basis | 2203.31 | 2818.94 | 4413.44 | 4893.89 | 4413.44 | 4893.89 | A | 2026-10-14 06:42:30 | 150 | 22 | 116.4 | -5.12 | 1630 | 12610 | 48 |
| Water the spray had to evaporate, lb/h |   |   |   |   | 67.2655 | 94.4191 | A | 2026-10-14 06:42:35 | 155 | 22 | 116.8 | -5.11 | 1640 | 12570 | 48 |
| as share of spray |   |   |   |   | 0.1344 | 0.1887 | A | 2026-10-14 06:42:40 | 160 | 22 | 116.4 | -5.14 | 1650 | 12650 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:42:45 | 165 | 22 | 116.6 | -5.08 | 1650 | 12490 | 48 |
| Test B predicted with the spray off, °F |   |   | 101.61 | 99.3156 |   |   | A | 2026-10-14 06:42:50 | 170 | 22 | 116.6 | -5.15 | 1640 | 12500 | 48 |
| Test B measured, °F |   |   | 101.475 | 99.185 |   |   | A | 2026-10-14 06:42:55 | 175 | 22 | 116.6 | -5.16 | 1640 | 12600 | 48 |
| Test B humidity, % |   |   | 80.4008 | 73.1302 |   |   | A | 2026-10-14 06:43:00 | 180 | 30 | 116.2 | -4.88 | 1610 | 12560 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:05 | 185 | 30 | 116.6 | -4.78 | 1600 | 12570 | 48 |
| What this shows: (1) the same exhaust share that explains test C with the spray on predicts test B with the spray off, so the saturated-mix model holds and the spray does saturate the air; (2) with the spray off on a dry 88 °F day the bed inlet sits near 75 to 80 % RH, so the spray has to run … |   |   |   |   |   |   | A | 2026-10-14 06:43:10 | 190 | 30 | 116.3 | -4.74 | 1590 | 12640 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:15 | 195 | 30 | 116.6 | -4.74 | 1590 | 12570 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:20 | 200 | 30 | 115.9 | -4.76 | 1580 | 12650 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:25 | 205 | 30 | 115.6 | -4.79 | 1570 | 12690 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:30 | 210 | 30 | 115.1 | -4.73 | 1570 | 12680 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:35 | 215 | 30 | 114.7 | -4.78 | 1590 | 12660 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:40 | 220 | 30 | 114.1 | -4.73 | 1600 | 12660 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:45 | 225 | 30 | 113.7 | -4.77 | 1580 | 12510 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:50 | 230 | 30 | 113.6 | -4.83 | 1570 | 12630 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:43:55 | 235 | 30 | 113.3 | -4.81 | 1570 | 12590 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:00 | 240 | 30 | 112.9 | -4.78 | 1590 | 12660 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:05 | 245 | 30 | 112.6 | -4.79 | 1590 | 12670 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:10 | 250 | 30 | 112.3 | -4.79 | 1570 | 12450 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:15 | 255 | 30 | 112 | -4.71 | 1590 | 12580 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:20 | 260 | 30 | 112.1 | -4.7 | 1590 | 12710 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:25 | 265 | 30 | 112 | -4.71 | 1590 | 12620 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:30 | 270 | 30 | 111.6 | -4.71 | 1580 | 12580 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:35 | 275 | 30 | 111.4 | -4.76 | 1570 | 12580 | 48 |
|   |   |   |   |   |   |   | A | 2026-10-14 06:44:40 | 280 | 30 | 111.2 | -4.72 | 1570 | 12550 | 48 |

… (843 more rows and more columns in the original file)

**Sheet: Log GF**

| Logged batch B26-31, recipe GF, 325 yd³ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to N are the logger file as received. Heat comes off the air side: dry air x (exhaust enthalpy - outside enthalpy). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Volume |
| timestamp | hr\_on\_air | exh\_temp\_F | zone\_flow\_acfm | damper\_pct | T1\_1ft\_F | T1\_4ft\_F | T1\_7ft\_F | T2\_1ft\_F | T2\_4ft\_F | T2\_7ft\_F | o2\_pct | amb\_temp\_F | amb\_rh\_pct | Dry air, lb/h | Heat to air, Btu/h |
| 2026-09-08 14:00 | 0 | 81 | 145 | 18 | 72.1 | 78 | 81.5 | 73.6 | 79.3 | 83.3 |   | 84.6 | 25 | 591.681 | 10764.5 |
| 2026-09-08 15:00 | 1 | 82.8 | 140 | 18 | 72.6 | 80.3 | 83.5 | 76.5 | 81.2 | 83.5 |   | 85.7 | 24 | 568.067 | 11395.4 |
| 2026-09-08 16:00 | 2 | 83.9 | 145 | 18 | 74.2 | 80.7 | 84 | 77.1 | 81.8 | 85.9 |   | 85.7 | 23 | 586.299 | 12714.8 |
| 2026-09-08 17:00 | 3 | 85 | 140 | 18 | 75.5 | 81.4 | 85.8 | 78.2 | 82.9 | 86.5 | 13.3 | 84.2 | 24 | 564.078 | 13228.4 |
| 2026-09-08 18:00 | 4 | 86.1 | 145 | 18 | 77.1 | 83.6 | 86 | 79.1 | 83.5 | 87.4 |   | 81.9 | 26 | 582.13 | 14769 |
| 2026-09-08 19:00 | 5 | 87.3 | 140 | 18 | 79.3 | 85.2 | 87.1 | 81.2 | 84.6 | 88.4 |   | 79.3 | 28 | 559.829 | 15478.4 |
| 2026-09-08 20:00 | 6 | 88.7 | 140 | 18 | 79.6 | 85.9 | 88.7 | 81.6 | 87.2 | 90.5 |   | 76.3 | 31 | 557.2 | 16858.1 |
| 2026-09-08 21:00 | 7 | 90 | 145 | 18 | 81.1 | 86.9 | 89.9 | 83.7 | 88.2 | 91.3 |   | 71.9 | 36 | 574.54 | 19036.1 |
| 2026-09-08 22:00 | 8 | 91.8 | 145 | 18 | 82.6 | 88.7 | 91.4 | 85.4 | 90.1 | 93.1 |   | 66.9 | 43 | 570.946 | 21084.2 |
| 2026-09-08 23:00 | 9 | 93.1 | 145 | 18 | 84.5 | 89.9 | 92.4 | 86.8 | 90.9 | 93.8 | 11.9 | 63.6 | 48 | 568.312 | 22584 |
| 2026-09-09 | 10 | 93.9 | 145 | 18 | 85.7 | 92.1 | 93.8 | 87.6 | 92.5 | 96.4 |   | 59.6 | 55 | 566.674 | 23797.8 |
| 2026-09-09 01:00 | 11 | 95 | 145 | 18 | 87.5 | 93.5 | 97.1 | 89.5 | 93.7 | 97.7 |   | 56.2 | 61 | 564.401 | 25232.9 |
| 2026-09-09 02:00 | 12 | 97.4 | 150 | 18 | 88.5 | 94.2 | 97.8 | 90.9 | 95.3 | 98.4 |   | 53.4 | 68 | 578.641 | 28566.2 |
| 2026-09-09 03:00 | 13 | 99.5 | 150 | 18 | 90.9 | 96.9 | 98.5 | 91.8 | 97 | 99.9 |   | 52 | 71 | 573.965 | 30707.5 |
| 2026-09-09 04:00 | 14 | 100.7 | 145 | 18 | 92 | 97 | 100.6 | 94.9 | 98.7 | 102.3 |   | 51.9 | 71 | 552.205 | 30802.8 |
| 2026-09-09 05:00 | 15 | 102.3 | 155 | 18 | 94.1 | 100.1 | 102.5 | 95.3 | 100.2 | 103.6 | 10.2 | 52.6 | 69 | 586.485 | 34438.5 |
| 2026-09-09 06:00 | 16 | 104.2 | 170 | 19 | 95.4 | 102.2 | 104 | 97.4 | 102.9 | 105.9 |   | 55.8 | 61 | 638.191 | 39461.5 |
| 2026-09-09 07:00 | 17 | 106 | 170 | 19 | 97.9 | 103.5 | 106.1 | 99.7 | 104.1 | 107.4 |   | 58.4 | 55 | 633.306 | 41228.6 |
| 2026-09-09 08:00 | 18 | 107.7 | 175 | 19 | 99.6 | 105.3 | 108.8 | 101.2 | 105.4 | 109 |   | 62 | 48 | 647.087 | 44053.2 |
| 2026-09-09 09:00 | 19 | 109.8 | 175 | 19 | 101.6 | 107 | 110.1 | 102.7 | 108.5 | 111.1 |   | 65.7 | 42 | 640.967 | 46249.4 |
| 2026-09-09 10:00 | 20 | 111.6 | 195 | 20 | 103.5 | 108.1 | 112.1 | 105.3 | 110.3 | 113.3 |   | 70.2 | 36 | 708.237 | 53499.7 |
| 2026-09-09 11:00 | 21 | 113.8 | 190 | 20 | 103.9 | 110.6 | 113.8 | 107.5 | 112.4 | 114.6 | 10.4 | 73.6 | 32 | 682.777 | 54981.3 |
| 2026-09-09 12:00 | 22 | 115.3 | 190 | 20 | 107 | 113 | 115.9 | 107.7 | 113.9 | 116.9 |   | 76.9 | 28 | 677.684 | 56951.8 |
| 2026-09-09 13:00 | 23 | 117.7 | 195 | 20 | 109.4 | 115 | 117.9 | 111.3 | 116 | 118.5 |   | 78.6 | 27 | 686.948 | 62202.7 |
| 2026-09-09 14:00 | 24 | 119.4 | 340 | 26 | 111.1 | 116.7 | 121 | 113.7 | 117.8 | 121.6 |   | 79.8 | 26 | 1186.89 | 113404 |
| 2026-09-09 15:00 | 25 | 121.9 | 350 | 27 | 112.4 | 118.2 | 121.7 | 114.8 | 119.7 | 123.5 |   | 81.1 | 25 | 1204.9 | 124709 |
| 2026-09-09 16:00 | 26 | 123.8 | 355 | 27 | 114.4 | 120.5 | 124 | 116.7 | 121.8 | 125.6 |   | 82.2 | 24 | 1208.71 | 132952 |
| 2026-09-09 17:00 | 27 | 126.4 | 355 | 27 | 115.9 | 122.7 | 126.6 | 118.8 | 123.4 | 127.3 | 13.9 | 81.8 | 24 | 1189.8 | 142812 |
| 2026-09-09 18:00 | 28 | 127.9 | 855 | 48 | 116.8 | 124.8 | 128.8 | 119.1 | 125.1 | 129.7 |   | 79.5 | 26 | 2838.57 | 359388 |
| 2026-09-09 19:00 | 29 | 129.5 | 860 | 48 | 117.9 | 125.6 | 130.3 | 119.3 | 126.3 | 130.1 |   | 78 | 28 | 2825.58 | 377462 |
| 2026-09-09 20:00 | 30 | 131.4 | 845 | 48 | 118.2 | 127.1 | 131.4 | 119.6 | 128.2 | 131.8 |   | 73.8 | 32 | 2740.93 | 392354 |
| 2026-09-09 21:00 | 31 | 132.2 | 875 | 49 | 119.2 | 127.7 | 133.1 | 121.4 | 128.6 | 134.5 |   | 70.5 | 35 | 2822.54 | 417232 |
| 2026-09-09 22:00 | 32 | 133.6 | 1065 | 56 | 119.5 | 128.9 | 134.2 | 121.6 | 130 | 134.9 |   | 66.4 | 41 | 3401.46 | 528846 |
| 2026-09-09 23:00 | 33 | 134.7 | 1060 | 57 | 119.6 | 129.9 | 134.4 | 122.3 | 129.6 | 136.1 | 17.9 | 62.7 | 47 | 3358.46 | 543619 |
| 2026-09-10 | 34 | 135.1 | 1065 | 57 | 120.5 | 130.1 | 136.1 | 122.1 | 131.5 | 137.2 |   | 57.2 | 57 | 3364.32 | 556066 |
| 2026-09-10 01:00 | 35 | 135.6 | 1095 | 57 | 120.5 | 130.2 | 136.7 | 122.6 | 131 | 137.6 |   | 53.7 | 64 | 3446.18 | 581796 |
| 2026-09-10 02:00 | 36 | 136.5 | 1175 | 61 | 120.4 | 131.3 | 138.1 | 122.1 | 131.1 | 137.8 |   | 50.4 | 73 | 3672.77 | 640476 |
| 2026-09-10 03:00 | 37 | 136.9 | 1180 | 61 | 119.9 | 131.2 | 137.8 | 123.1 | 132.8 | 138.9 |   | 49.2 | 76 | 3677.06 | 650452 |
| 2026-09-10 04:00 | 38 | 137.3 | 1205 | 62 | 120.5 | 131.3 | 138.4 | 122.3 | 133 | 139.5 |   | 48.7 | 78 | 3743.32 | 670761 |
| 2026-09-10 05:00 | 39 | 138 | 1180 | 62 | 119.3 | 131.4 | 138.4 | 122.6 | 131.8 | 139 | 18.1 | 51.3 | 70 | 3645.54 | 665630 |
| 2026-09-10 06:00 | 40 | 138.1 | 1335 | 67 | 121.1 | 132 | 138.4 | 122.6 | 132.2 | 139.5 |   | 53.7 | 65 | 4121.13 | 752053 |
| 2026-09-10 07:00 | 41 | 138.3 | 1325 | 67 | 121 | 131.6 | 139.2 | 122.2 | 132.1 | 139.8 |   | 58 | 55 | 4083.76 | 745965 |
| 2026-09-10 08:00 | 42 | 138.1 | 1305 | 67 | 120 | 132.5 | 138.8 | 122.2 | 133.1 | 140.2 |   | 63.9 | 45 | 4028.52 | 725249 |
| 2026-09-10 09:00 | 43 | 139.4 | 1345 | 67 | 119.1 | 132.4 | 139.6 | 122.8 | 133 | 140.7 |   | 68.7 | 38 | 4108.75 | 766312 |
| 2026-09-10 10:00 | 44 | 139.8 | 1555 | 76 | 120.5 | 132.5 | 139.1 | 123.1 | 133.1 | 140.8 |   | 73.8 | 32 | 4734.69 | 888596 |
| 2026-09-10 11:00 | 45 | 139.4 | 1480 | 75 | 119.7 | 131.2 | 139.1 | 120.6 | 131.9 | 140.9 | 18.2 | 79.7 | 26 | 4521.15 | 831486 |
| 2026-09-10 12:00 | 46 | 139.2 | 1500 | 75 | 118.9 | 131.1 | 139.5 | 120.1 | 132.5 | 141.1 |   | 84.6 | 22 | 4589.72 | 833403 |
| 2026-09-10 13:00 | 47 | 139.7 | 1540 | 76 | 118.5 | 132.1 | 140 | 121.2 | 132.1 | 141 |   | 89 | 20 | 4692.88 | 859858 |
| 2026-09-10 14:00 | 48 | 139.4 | 1660 | 81 | 118.7 | 131.7 | 140.3 | 120.9 | 132.6 | 141.1 |   | 91.4 | 18 | 5071.02 | 918029 |
| 2026-09-10 15:00 | 49 | 139.2 | 1645 | 80 | 118 | 131.7 | 139 | 120.9 | 132.4 | 141.7 |   | 93.5 | 17 | 5033.4 | 902376 |
| 2026-09-10 16:00 | 50 | 139 | 1645 | 80 | 118.2 | 131.5 | 140 | 120.2 | 132.6 | 140.4 |   | 92.7 | 17 | 5041.58 | 899642 |
| 2026-09-10 17:00 | 51 | 140 | 1650 | 81 | 117.7 | 131.4 | 140.5 | 119.9 | 132.3 | 141.3 | 18.3 | 90.6 | 18 | 5015.65 | 928008 |
| 2026-09-10 18:00 | 52 | 139.8 | 1770 | 85 | 116.7 | 131.4 | 140.3 | 119.6 | 131.9 | 141.4 |   | 87.1 | 20 | 5389.32 | 995312 |
| 2026-09-10 19:00 | 53 | 139.6 | 1750 | 85 | 117.1 | 131.8 | 140.6 | 119.3 | 131.5 | 140.4 |   | 83.3 | 23 | 5337.2 | 983523 |
| 2026-09-10 20:00 | 54 | 139.4 | 1750 | 85 | 116.4 | 130.8 | 140.2 | 118.1 | 133 | 141.2 |   | 78.2 | 27 | 5345.95 | 985512 |
| 2026-09-10 21:00 | 55 | 139.1 | 1730 | 85 | 117.2 | 131.2 | 138.7 | 119.3 | 132.1 | 141.2 |   | 71.7 | 34 | 5297.78 | 975048 |

… (424 more rows and more columns in the original file)

**Sheet: Log DS**

| Logged batch B26-34, recipe DS, 315 yd³ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to N are the logger file as received. Heat comes off the air side: dry air x (exhaust enthalpy - outside enthalpy). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Volume |
| timestamp | hr\_on\_air | exh\_temp\_F | zone\_flow\_acfm | damper\_pct | T1\_1ft\_F | T1\_4ft\_F | T1\_7ft\_F | T2\_1ft\_F | T2\_4ft\_F | T2\_7ft\_F | o2\_pct | amb\_temp\_F | amb\_rh\_pct | Dry air, lb/h | Heat to air, Btu/h |
| 2026-09-21 14:00 | 0 | 81.1 | 125 | 17 | 72.9 | 77.6 | 82.4 | 74.8 | 79.2 | 82.5 |   | 80.2 | 26 | 509.911 | 10241.4 |
| 2026-09-21 15:00 | 1 | 82.4 | 135 | 17 | 73.4 | 79.9 | 82.2 | 74.5 | 79.2 | 82.9 |   | 81.7 | 25 | 548.471 | 11607.8 |
| 2026-09-21 16:00 | 2 | 82.7 | 125 | 17 | 74.1 | 79.7 | 82.8 | 75.3 | 81.7 | 84.2 |   | 81.6 | 25 | 507.363 | 10940.8 |
| 2026-09-21 17:00 | 3 | 83 | 130 | 17 | 74.2 | 81 | 84.4 | 75.3 | 82.1 | 84.6 | 16.1 | 79.4 | 26 | 527.157 | 11947.9 |
| 2026-09-21 18:00 | 4 | 84.1 | 135 | 18 | 74.9 | 81.8 | 85.1 | 78.1 | 82.6 | 86.3 |   | 77.8 | 28 | 545.514 | 13227.4 |
| 2026-09-21 19:00 | 5 | 84.9 | 135 | 18 | 76.3 | 82.1 | 85.5 | 77.1 | 82.7 | 86.3 |   | 75 | 30 | 544.109 | 14186.1 |
| 2026-09-21 20:00 | 6 | 85 | 135 | 18 | 76.3 | 82.4 | 86 | 78.6 | 83.2 | 86.6 |   | 71.1 | 34 | 543.933 | 14785.1 |
| 2026-09-21 21:00 | 7 | 86 | 135 | 18 | 78.4 | 83.6 | 87.4 | 80 | 84.8 | 87.9 |   | 67.9 | 38 | 542.161 | 15841.1 |
| 2026-09-21 22:00 | 8 | 87 | 135 | 18 | 78.8 | 84.5 | 87.5 | 80.1 | 83.9 | 89.1 |   | 64 | 43 | 540.374 | 17044.4 |
| 2026-09-21 23:00 | 9 | 87.1 | 135 | 18 | 78.9 | 85.3 | 88.1 | 81.8 | 86.1 | 89.3 | 15.7 | 60.9 | 47 | 540.194 | 17583.3 |
| 2026-09-22 | 10 | 88.2 | 140 | 18 | 80.4 | 85.5 | 89 | 81.8 | 86.8 | 90.4 |   | 57.9 | 52 | 558.142 | 19418.6 |
| 2026-09-22 01:00 | 11 | 89.6 | 140 | 18 | 81.2 | 87.5 | 89.8 | 83.3 | 88.9 | 90.8 |   | 55 | 58 | 555.492 | 20781.2 |
| 2026-09-22 02:00 | 12 | 90.4 | 135 | 18 | 81.7 | 86.7 | 90.1 | 83.3 | 88 | 91.4 |   | 53.5 | 60 | 534.178 | 20854.3 |
| 2026-09-22 03:00 | 13 | 91 | 135 | 18 | 82.8 | 88.5 | 90.8 | 84.8 | 88.9 | 92.2 |   | 52.3 | 63 | 533.065 | 21415.7 |
| 2026-09-22 04:00 | 14 | 92.3 | 135 | 18 | 83.5 | 89.4 | 93 | 86.2 | 89.8 | 94 |   | 52.6 | 61 | 530.631 | 22372.3 |
| 2026-09-22 05:00 | 15 | 93.3 | 140 | 18 | 84.3 | 90.3 | 93.2 | 86.7 | 92.1 | 94.4 | 14.7 | 53.5 | 59 | 548.32 | 23840.5 |
| 2026-09-22 06:00 | 16 | 93.9 | 150 | 18 | 84.9 | 91.6 | 94.9 | 87.5 | 92.3 | 95.3 |   | 54.9 | 56 | 586.214 | 25843.5 |
| 2026-09-22 07:00 | 17 | 95 | 150 | 18 | 86 | 92.4 | 95.8 | 88 | 93.8 | 97.2 |   | 56.2 | 53 | 583.863 | 26610.8 |
| 2026-09-22 08:00 | 18 | 95.9 | 155 | 18 | 87.3 | 92.8 | 96.7 | 89.8 | 94 | 97.1 |   | 58.7 | 48 | 601.317 | 27962.9 |
| 2026-09-22 09:00 | 19 | 96.8 | 150 | 18 | 87.7 | 94.7 | 97.2 | 90.5 | 96.1 | 98.1 |   | 60.8 | 44 | 579.959 | 27593.2 |
| 2026-09-22 10:00 | 20 | 97.8 | 145 | 18 | 89.4 | 94.6 | 97.7 | 91.7 | 95.8 | 99.8 |   | 65.1 | 37 | 558.5 | 27023.5 |
| 2026-09-22 11:00 | 21 | 99 | 145 | 18 | 91 | 96.4 | 99 | 92.8 | 97.2 | 100.4 | 14.1 | 66.3 | 36 | 555.918 | 27878.5 |
| 2026-09-22 12:00 | 22 | 100.5 | 145 | 18 | 91.5 | 97.3 | 100.8 | 93.3 | 98.3 | 101.2 |   | 67.6 | 34 | 552.645 | 29105.6 |
| 2026-09-22 13:00 | 23 | 101.3 | 150 | 18 | 92.7 | 98.7 | 101.8 | 94.8 | 99.6 | 103.7 |   | 68.9 | 32 | 569.874 | 30749.9 |
| 2026-09-22 14:00 | 24 | 102.7 | 145 | 18 | 93.7 | 99.5 | 102.3 | 96.6 | 101 | 104.1 |   | 70.3 | 31 | 547.747 | 30823.1 |
| 2026-09-22 15:00 | 25 | 103.8 | 145 | 18 | 96.4 | 100.9 | 104.2 | 97.4 | 101.7 | 104.9 |   | 70.1 | 32 | 545.254 | 31847.5 |
| 2026-09-22 16:00 | 26 | 105.1 | 145 | 18 | 96.3 | 102.3 | 105.1 | 97.8 | 102.6 | 106.1 |   | 70.2 | 32 | 542.267 | 33124.5 |
| 2026-09-22 17:00 | 27 | 106.4 | 145 | 18 | 97.6 | 102.9 | 106.7 | 99.5 | 103.9 | 107.2 | 13 | 70.2 | 32 | 539.235 | 34459.4 |
| 2026-09-22 18:00 | 28 | 107.7 | 145 | 18 | 98.8 | 105.3 | 107 | 100.7 | 104.8 | 109.4 |   | 68.3 | 34 | 536.158 | 36089.5 |
| 2026-09-22 19:00 | 29 | 109.4 | 145 | 18 | 100.4 | 105.3 | 108.4 | 101.9 | 107.3 | 109.5 |   | 66.7 | 37 | 532.062 | 38049.4 |
| 2026-09-22 20:00 | 30 | 110.1 | 145 | 18 | 101 | 107.4 | 110.8 | 104 | 107.4 | 111.3 |   | 64.4 | 40 | 530.352 | 39128.3 |
| 2026-09-22 21:00 | 31 | 111.5 | 150 | 18 | 102.2 | 108.5 | 111.9 | 104 | 108.8 | 112.2 |   | 62.4 | 43 | 545.056 | 42374.7 |
| 2026-09-22 22:00 | 32 | 112 | 145 | 18 | 104.1 | 110 | 112.5 | 106.2 | 111.7 | 113.8 |   | 59.4 | 48 | 525.636 | 41909.7 |
| 2026-09-22 23:00 | 33 | 113.7 | 150 | 18 | 105.6 | 111.3 | 114.1 | 107.7 | 112.4 | 115.2 | 11.8 | 56 | 55 | 539.3 | 45824.1 |
| 2026-09-23 | 34 | 115.5 | 150 | 18 | 107.3 | 113.5 | 115.7 | 108.8 | 113.6 | 117.4 |   | 53.5 | 60 | 534.472 | 48425.2 |
| 2026-09-23 01:00 | 35 | 116.7 | 155 | 18 | 109.2 | 114.3 | 116.4 | 109.9 | 114.8 | 118.3 |   | 50.4 | 68 | 548.899 | 52021.5 |
| 2026-09-23 02:00 | 36 | 118 | 160 | 18 | 109.4 | 116.1 | 118.6 | 112.4 | 117.4 | 120.4 |   | 48.7 | 73 | 562.756 | 55743.1 |
| 2026-09-23 03:00 | 37 | 119.3 | 155 | 18 | 109.6 | 117.6 | 120.6 | 113.7 | 117.3 | 122.3 |   | 47.4 | 77 | 541.378 | 55981.3 |
| 2026-09-23 04:00 | 38 | 121.3 | 155 | 18 | 112.4 | 119 | 122 | 114.1 | 119.3 | 123 |   | 47.3 | 78 | 535.418 | 58862.6 |
| 2026-09-23 05:00 | 39 | 122.7 | 155 | 18 | 114.5 | 119.7 | 123.4 | 115.9 | 120.7 | 123.7 | 10.3 | 46.7 | 80 | 531.152 | 61028.9 |
| 2026-09-23 06:00 | 40 | 123.8 | 170 | 19 | 115.4 | 121.8 | 124.7 | 118 | 121.7 | 125.6 |   | 49.7 | 72 | 578.817 | 68340.2 |
| 2026-09-23 07:00 | 41 | 125.8 | 175 | 19 | 117.8 | 122.1 | 126.2 | 119.4 | 123.7 | 126.3 |   | 51.9 | 67 | 588.701 | 73579.9 |
| 2026-09-23 08:00 | 42 | 127 | 175 | 19 | 119.3 | 124.1 | 126.9 | 120.2 | 125.3 | 128.1 |   | 55.2 | 60 | 584.323 | 75291.4 |
| 2026-09-23 09:00 | 43 | 128.2 | 175 | 19 | 120.2 | 126.1 | 128.5 | 122 | 127 | 130.2 |   | 58.4 | 54 | 579.875 | 77077.9 |
| 2026-09-23 10:00 | 44 | 130.2 | 190 | 20 | 121.1 | 127.8 | 131.3 | 123 | 129.1 | 132.3 |   | 62.1 | 48 | 621.351 | 87323.4 |
| 2026-09-23 11:00 | 45 | 132 | 190 | 20 | 123.2 | 129.1 | 131.6 | 124.9 | 130 | 133.1 | 10.9 | 65 | 43 | 613.75 | 90901.3 |
| 2026-09-23 12:00 | 46 | 132.9 | 190 | 20 | 125.3 | 130.8 | 133.7 | 126.4 | 131.3 | 135.5 |   | 67.7 | 40 | 609.878 | 92461 |
| 2026-09-23 13:00 | 47 | 134.9 | 195 | 20 | 126.2 | 131.7 | 135.1 | 128.3 | 132.3 | 135.6 |   | 69.8 | 37 | 616.917 | 99402.2 |
| 2026-09-23 14:00 | 48 | 136.7 | 310 | 25 | 127.1 | 132.8 | 136.6 | 129.1 | 134.1 | 137.3 |   | 72 | 34 | 967.499 | 164694 |
| 2026-09-23 15:00 | 49 | 137.9 | 320 | 25 | 128.6 | 135.4 | 138.8 | 131 | 134.9 | 139.8 |   | 72 | 33 | 989.403 | 175244 |
| 2026-09-23 16:00 | 50 | 139.5 | 325 | 25 | 130.1 | 136.8 | 139.5 | 132.6 | 137 | 140.5 |   | 72.7 | 32 | 992.008 | 184876 |
| 2026-09-23 17:00 | 51 | 140.4 | 320 | 25 | 131.7 | 138.3 | 140.7 | 132.8 | 139.2 | 141.8 | 13.9 | 71.7 | 33 | 969.499 | 186265 |
| 2026-09-23 18:00 | 52 | 141.7 | 535 | 34 | 132.5 | 137.6 | 142.3 | 134 | 139.9 | 143.3 |   | 71.5 | 33 | 1603.1 | 321366 |
| 2026-09-23 19:00 | 53 | 142.8 | 530 | 34 | 132.7 | 139.3 | 144.4 | 134.9 | 139.9 | 144.3 |   | 68.4 | 37 | 1572.96 | 327868 |
| 2026-09-23 20:00 | 54 | 143.4 | 535 | 34 | 132.8 | 139 | 144.3 | 135.5 | 141.4 | 145.1 |   | 66.7 | 39 | 1579.35 | 336367 |
| 2026-09-23 21:00 | 55 | 144.6 | 540 | 34 | 134.2 | 141.5 | 145.3 | 135.5 | 141.8 | 145.2 |   | 62 | 45 | 1576.83 | 351147 |

… (424 more rows and more columns in the original file)

**Sheet: Heat curve**

| Heat released per cubic yard against hours on air |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Average of the usable log hours within ±4 h (±12 h after hour 130). The oxygen column is an independent check on the same batch. |   |   |   |   |   |   |   |
| Hour on air | GF, Btu/h·yd³ | DS, Btu/h·yd³ | GF from oxygen | DS from oxygen |   |   |   |
| 0 | 840.286 | 522.869 |   |   |   |   |   |
| 1 | 850.631 | 510.537 |   |   |   |   |   |
| 2 | 853.188 | 518.311 |   |   |   |   |   |
| 3 | 872.877 | 524.147 | 865.308 | 528.962 |   |   |   |
| 4 | 904.726 | 534.042 |   |   |   |   |   |
| 5 | 922.15 | 544.134 |   |   |   |   |   |
| 6 | 947.783 | 540.401 |   |   |   |   |   |
| 7 | 969.502 | 558.634 |   |   |   |   |   |
| 8 | 998.673 | 577.592 |   |   |   |   |   |
| 9 | 1036.97 | 585.753 | 1031.35 | 586.749 |   |   |   |
| 10 | 1066.75 | 599.996 |   |   |   |   |   |
| 11 | 1105.61 | 620.629 |   |   |   |   |   |
| 12 | 1142.2 | 646.868 |   |   |   |   |   |
| 13 | 1177.27 | 653.487 |   |   |   |   |   |
| 14 | 1215.84 | 672.762 |   |   |   |   |   |
| 15 | 1249.27 | 695.923 | 1264.26 | 709.018 |   |   |   |
| 16 | 1289.75 | 710.495 |   |   |   |   |   |
| 17 | 1329.4 | 729.194 |   |   |   |   |   |
| 18 | 1357.84 | 749.346 |   |   |   | GF | DS |
| 19 | 1390.27 | 771.565 |   |   | Total over 20 days, MMBtu per 320 yd³ | 204.226 | 158.262 |
| 20 | 1432.88 | 783.153 |   |   |   |   |   |
| 21 | 1469.94 | 800.073 | 1444.45 | 787.852 |   |   |   |
| 22 | 1489.74 | 819.404 |   |   |   |   |   |
| 23 | 1497.95 | 839.743 |   |   |   |   |   |
| 24 | 1579.86 | 855.312 |   |   |   |   |   |
| 25 | 1643.37 | 879.479 |   |   |   |   |   |
| 26 | 1686.93 | 901.697 |   |   |   |   |   |
| 27 | 1736.9 | 924.831 | 1682.03 | 886.928 |   |   |   |
| 28 | 1812.69 | 946.814 |   |   |   |   |   |
| 29 | 1863.65 | 975.222 |   |   |   |   |   |
| 30 | 1908.32 | 1001.14 |   |   |   |   |   |
| 31 | 1969.5 | 1028.09 |   |   |   |   |   |
| 32 | 2050.83 | 1049.59 |   |   |   |   |   |
| 33 | 2057.26 | 1074.45 | 2054.04 | 1020.93 |   |   |   |
| 34 | 2078.86 | 1090.91 |   |   |   |   |   |
| 35 | 2109.02 | 1100.87 |   |   |   |   |   |
| 36 | 2164.07 | 1115.3 |   |   |   |   |   |
| 37 | 2187.61 | 1136 |   |   |   |   |   |
| 38 | 2201.85 | 1149.64 |   |   |   |   |   |
| 39 | 2229.52 | 1164.41 | 2083.42 | 1170.34 |   |   |   |
| 40 | 2300.14 | 1181.33 |   |   |   |   |   |
| 41 | 2340.91 | 1196.77 |   |   |   |   |   |
| 42 | 2378.72 | 1216.94 |   |   |   |   |   |
| 43 | 2415.99 | 1229.82 |   |   |   |   |   |
| 44 | 2489.51 | 1272.47 |   |   |   |   |   |
| 45 | 2529.14 | 1297.4 | 2493.17 | 1276.15 |   |   |   |
| 46 | 2564.85 | 1319.42 |   |   |   |   |   |
| 47 | 2620.98 | 1332.41 |   |   |   |   |   |
| 48 | 2696.44 | 1376.4 |   |   |   |   |   |
| 49 | 2724.02 | 1412.17 |   |   |   |   |   |
| 50 | 2769.58 | 1434.68 |   |   |   |   |   |
| 51 | 2822.47 | 1455.16 | 2665.28 | 1414.1 |   |   |   |
| 52 | 2871.23 | 1506.28 |   |   |   |   |   |
| 53 | 2897.3 | 1524.78 |   |   |   |   |   |
| 54 | 2933.39 | 1549.67 |   |   |   |   |   |
| 55 | 2981.26 | 1561.79 |   |   |   |   |   |
| 56 | 3041.66 | 1608.43 |   |   |   |   |   |

… (423 more rows in the original file)

(1 chart on this sheet)

**Sheet: Weather**

| Scale house weather, June 1 to August 31, 2026, applied to 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to C are the logger file as received. Three missing hours are filled on a straight line (column H = 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 time | Temp, °F | RH, % | Same hour 2027 | Temp used | RH used | Enthalpy, Btu/lb | Filled | Week of (2027) | Mean temp | Max temp | Mean enthalpy | Max enthalpy | Capacity at mean, MMBtu/h | Capacity at worst hour |
| 2026-06-01 | 53.8 | 78 | 2027-06-01 | 53.8 | 78 | 20.6228 | 0 | 2027-05-31 | 68.1618 | 87.8 | 24.1653 | 28.7439 | 2.8566 | 2.6103 |
| 2026-06-01 01:00 | 50.5 | 86 | 2027-06-01 01:00 | 50.5 | 86 | 19.6354 | 0 | 2027-06-07 | 65.4024 | 90 | 22.8308 | 28.083 | 2.9284 | 2.6459 |
| 2026-06-01 02:00 | 48.1 | 96 | 2027-06-01 02:00 | 48.1 | 96 | 19.2083 | 0 | 2027-06-14 | 67.7542 | 88.6 | 22.7794 | 28.3495 | 2.9312 | 2.6315 |
| 2026-06-01 03:00 | 46.3 | 96 | 2027-06-01 03:00 | 46.3 | 96 | 18.2628 | 0 | 2027-06-21 | 71.7726 | 91.7 | 24.2412 | 28.807 | 2.8525 | 2.6069 |
| 2026-06-01 04:00 | 47 | 96 | 2027-06-01 04:00 | 47 | 96 | 18.6267 | 0 | 2027-06-28 | 72.375 | 96.4 | 25.3101 | 31.5628 | 2.795 | 2.4587 |
| 2026-06-01 05:00 | 48 | 96 | 2027-06-01 05:00 | 48 | 96 | 19.1549 | 0 | 2027-07-05 | 72.7339 | 95 | 24.9205 | 30.4115 | 2.816 | 2.5206 |
| 2026-06-01 06:00 | 50.8 | 90 | 2027-06-01 06:00 | 50.8 | 90 | 20.1512 | 0 | 2027-07-12 | 79.6619 | 97.2 | 26.9645 | 36.3153 | 2.706 | 2.203 |
| 2026-06-01 07:00 | 54.5 | 79 | 2027-06-01 07:00 | 54.5 | 79 | 21.0978 | 0 | 2027-07-19 | 81.7173 | 98.7 | 30.1198 | 36.9972 | 2.5363 | 2.1663 |
| 2026-06-01 08:00 | 57.7 | 69 | 2027-06-01 08:00 | 57.7 | 69 | 21.7202 | 0 | 2027-07-26 | 84.347 | 108.2 | 27.718 | 32.941 | 2.6655 | 2.3845 |
| 2026-06-01 09:00 | 62.1 | 60 | 2027-06-01 09:00 | 62.1 | 60 | 22.9271 | 0 | 2027-08-02 | 77.9682 | 98.1 | 26.7799 | 32.1056 | 2.716 | 2.4295 |
| 2026-06-01 10:00 | 67.2 | 50 | 2027-06-01 10:00 | 67.2 | 50 | 24.1325 | 0 | 2027-08-09 | 76.9048 | 93.8 | 27.1755 | 32.9555 | 2.6947 | 2.3838 |
| 2026-06-01 11:00 | 70.5 | 43 | 2027-06-01 11:00 | 70.5 | 43 | 24.6349 | 0 | 2027-08-16 | 71.4935 | 92 | 23.7262 | 28.6232 | 2.8803 | 2.6168 |
| 2026-06-01 12:00 | 73.5 | 38 | 2027-06-01 12:00 | 73.5 | 38 | 25.1928 | 0 | 2027-08-23 | 71.3839 | 95.4 | 24.5264 | 30.181 | 2.8372 | 2.533 |
| 2026-06-01 13:00 | 76.4 | 34 | 2027-06-01 13:00 | 76.4 | 34 | 25.7883 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 14:00 | 77.8 | 32 | 2027-06-01 14:00 | 77.8 | 32 | 26.0214 | 0 | The bed is limited by enthalpy, which is heat plus moisture in the outside air. The humid stretch of July 13 to 26 is worse than the 108 °F afternoon of July 30. |   |   |   |   |   |   |
| 2026-06-01 15:00 | 79.1 | 32 | 2027-06-01 15:00 | 79.1 | 32 | 26.6621 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 16:00 | 78.9 | 31 | 2027-06-01 16:00 | 78.9 | 31 | 26.3218 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 17:00 | 78.7 | 31 | 2027-06-01 17:00 | 78.7 | 31 | 26.2243 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 18:00 | 76.4 | 33 | 2027-06-01 18:00 | 76.4 | 33 | 25.5668 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 19:00 | 75.5 | 35 | 2027-06-01 19:00 | 75.5 | 35 | 25.5626 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 20:00 | 71.9 | 39 | 2027-06-01 20:00 | 71.9 | 39 | 24.5936 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 21:00 | 68.2 | 45 | 2027-06-01 21:00 | 68.2 | 45 | 23.8214 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 22:00 | 65.5 | 49 | 2027-06-01 22:00 | 65.5 | 49 | 23.1041 | 0 |   |   |   |   |   |   |   |
| 2026-06-01 23:00 | 62.1 | 58 | 2027-06-01 23:00 | 62.1 | 58 | 22.6566 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 | 59.3 | 65 | 2027-06-02 | 59.3 | 65 | 22.0905 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 01:00 | 56.1 | 70 | 2027-06-02 01:00 | 56.1 | 70 | 20.9934 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 02:00 | 54.9 | 76 | 2027-06-02 02:00 | 54.9 | 76 | 21.0017 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 03:00 | 55.4 | 76 | 2027-06-02 03:00 | 55.4 | 76 | 21.2687 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 04:00 | 53.5 | 81 | 2027-06-02 04:00 | 53.5 | 81 | 20.7613 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 05:00 | 55.9 | 76 | 2027-06-02 05:00 | 55.9 | 76 | 21.5382 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 06:00 | 58 | 70 | 2027-06-02 06:00 | 58 | 70 | 21.9963 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 07:00 | 61.3 | 63 | 2027-06-02 07:00 | 61.3 | 63 | 22.9008 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 08:00 | 63.9 | 56 | 2027-06-02 08:00 | 63.9 | 56 | 23.3186 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 09:00 | 68 | 49 | 2027-06-02 09:00 | 68 | 49 | 24.3869 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 10:00 | 72.6 | 41 | 2027-06-02 10:00 | 72.6 | 41 | 25.3312 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 11:00 | 76 | 35 | 2027-06-02 11:00 | 76 | 35 | 25.8103 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 12:00 | 80.1 | 31 | 2027-06-02 12:00 | 80.1 | 31 | 26.9128 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 13:00 | 81.7 | 29 | 2027-06-02 13:00 | 81.7 | 29 | 27.189 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 14:00 | 84.1 | 28 | 2027-06-02 14:00 | 84.1 | 28 | 28.1047 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 15:00 | 86.5 | 25 | 2027-06-02 15:00 | 86.5 | 25 | 28.4 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 16:00 | 84.9 | 26 | 2027-06-02 16:00 | 84.9 | 26 | 27.9203 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 17:00 | 84 | 26 | 2027-06-02 17:00 | 84 | 26 | 27.4847 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 18:00 | 82.8 | 27 | 2027-06-02 18:00 | 82.8 | 27 | 27.1864 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 19:00 | 80.4 | 29 | 2027-06-02 19:00 | 80.4 | 29 | 26.5559 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 20:00 | 77.9 | 33 | 2027-06-02 20:00 | 77.9 | 33 | 26.3032 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 21:00 | 74.2 | 37 | 2027-06-02 21:00 | 74.2 | 37 | 25.3386 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 22:00 | 70.2 | 44 | 2027-06-02 22:00 | 70.2 | 44 | 24.6623 | 0 |   |   |   |   |   |   |   |
| 2026-06-02 23:00 | 67.1 | 48 | 2027-06-02 23:00 | 67.1 | 48 | 23.7576 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 | 65 | 53 | 2027-06-03 | 65 | 53 | 23.4528 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 01:00 | 61.6 | 60 | 2027-06-03 01:00 | 61.6 | 60 | 22.6635 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 02:00 | 57.7 | 70 | 2027-06-03 02:00 | 57.7 | 70 | 21.8357 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 03:00 | 57.7 | 71 | 2027-06-03 03:00 | 57.7 | 71 | 21.9511 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 04:00 | 57.5 | 74 | 2027-06-03 04:00 | 57.5 | 74 | 22.1878 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 05:00 | 59.6 | 70 | 2027-06-03 05:00 | 59.6 | 70 | 22.868 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 06:00 | 61.4 | 62 | 2027-06-03 06:00 | 61.4 | 62 | 22.8225 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 07:00 | 65.2 | 56 | 2027-06-03 07:00 | 65.2 | 56 | 24.0102 | 0 |   |   |   |   |   |   |   |
| 2026-06-03 08:00 | 68 | 51 | 2027-06-03 08:00 | 68 | 51 | 24.7202 | 0 |   |   |   |   |   |   |   |

… (2,151 more rows in the original file)

**Sheet: Schedule**

| Loading schedules the hourly sheets read |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: Duane's Nov 6 plan. Right: recommended. Edit the yellow cells on the right to try something else. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As drawn |   |   |   |   |   |   |   |   |   | Recommended |   |   |   |   |   |
| Batch | Zone | Recipe | Volume, yd³ | Load date | Day | Tear-down | Start | End | Days on air | Batch | Zone | Recipe | Volume, yd³ | Load date | Day |
| B27-12 | 1 | DS | 315 | 2027-05-17 | Mon | 2027-06-07 | 2027-05-17 13:58 | 2027-06-07 07:58 | 20 | B27-12 | 1 | DS | 315 | 2027-05-17 | Mon |
| B27-13 | 2 | DS | 315 | 2027-05-18 | Tue | 2027-06-08 | 2027-05-18 13:58 | 2027-06-08 07:58 | 20 | B27-13 | 2 | DS | 315 | 2027-05-18 | Tue |
| B27-14 | 3 | DS | 315 | 2027-05-24 | Mon | 2027-06-14 | 2027-05-24 13:58 | 2027-06-14 07:58 | 20 | B27-14 | 3 | DS | 315 | 2027-05-24 | Mon |
| B27-15 | 4 | GF | 315 | 2027-05-25 | Tue | 2027-06-15 | 2027-05-25 13:58 | 2027-06-15 07:58 | 20 | B27-15 | 4 | GF | 315 | 2027-05-25 | Tue |
| B27-16 | 5 | DS | 315 | 2027-05-31 | Mon | 2027-06-21 | 2027-05-31 13:58 | 2027-06-21 07:58 | 20 | B27-16 | 5 | DS | 315 | 2027-05-31 | Mon |
| B27-17 | 6 | GF | 315 | 2027-06-01 | Tue | 2027-06-22 | 2027-06-01 13:58 | 2027-06-22 07:58 | 20 | B27-17 | 6 | GF | 315 | 2027-06-01 | Tue |
| B27-18 | 1 | DS | 315 | 2027-06-07 | Mon | 2027-06-28 | 2027-06-07 13:58 | 2027-06-28 07:58 | 20 | B27-18 | 1 | DS | 315 | 2027-06-07 | Mon |
| B27-19 | 2 | GF | 320 | 2027-06-08 | Tue | 2027-06-29 | 2027-06-08 13:58 | 2027-06-29 07:58 | 20 | B27-19 | 2 | GF | 320 | 2027-06-08 | Tue |
| B27-20 | 3 | GF | 325 | 2027-06-14 | Mon | 2027-07-05 | 2027-06-14 13:58 | 2027-07-05 07:58 | 20 | B27-20 | 3 | GF | 325 | 2027-06-14 | Mon |
| B27-21 | 4 | DS | 310 | 2027-06-15 | Tue | 2027-07-06 | 2027-06-15 13:58 | 2027-07-06 07:58 | 20 | B27-21 | 4 | DS | 310 | 2027-06-15 | Tue |
| B27-22 | 5 | GF | 320 | 2027-06-21 | Mon | 2027-07-12 | 2027-06-21 13:58 | 2027-07-12 07:58 | 20 | B27-22 | 5 | GF | 320 | 2027-06-21 | Mon |
| B27-23 | 6 | GF | 325 | 2027-06-22 | Tue | 2027-07-13 | 2027-06-22 13:58 | 2027-07-13 07:58 | 20 | B27-23 | 6 | GF | 325 | 2027-06-24 | Thu |
| B27-24 | 1 | GF | 330 | 2027-06-28 | Mon | 2027-07-19 | 2027-06-28 13:58 | 2027-07-19 07:58 | 20 | B27-24 | 1 | GF | 330 | 2027-06-28 | Mon |
| B27-25 | 2 | GF | 320 | 2027-06-29 | Tue | 2027-07-20 | 2027-06-29 13:58 | 2027-07-20 07:58 | 20 | B27-25 | 2 | GF | 300 | 2027-07-01 | Thu |
| B27-26 | 3 | GF | 325 | 2027-07-05 | Mon | 2027-07-26 | 2027-07-05 13:58 | 2027-07-26 07:58 | 20 | B27-26 | 3 | GF | 300 | 2027-07-05 | Mon |
| B27-27 | 4 | GF | 330 | 2027-07-06 | Tue | 2027-07-27 | 2027-07-06 13:58 | 2027-07-27 07:58 | 20 | B27-27 | 4 | GF | 300 | 2027-07-08 | Thu |
| B27-28 | 5 | GF | 320 | 2027-07-12 | Mon | 2027-08-02 | 2027-07-12 13:58 | 2027-08-02 07:58 | 20 | B27-28 | 5 | GF | 300 | 2027-07-12 | Mon |
| B27-29 | 6 | GF | 325 | 2027-07-13 | Tue | 2027-08-03 | 2027-07-13 13:58 | 2027-08-03 07:58 | 20 | B27-29 | 6 | GF | 300 | 2027-07-15 | Thu |
| B27-30 | 1 | GF | 325 | 2027-07-19 | Mon | 2027-08-09 | 2027-07-19 13:58 | 2027-08-09 07:58 | 20 | B27-30 | 1 | GF | 300 | 2027-07-19 | Mon |
| B27-31 | 2 | GF | 315 | 2027-07-20 | Tue | 2027-08-10 | 2027-07-20 13:58 | 2027-08-10 07:58 | 20 | B27-31 | 2 | GF | 300 | 2027-07-22 | Thu |
| B27-32 | 3 | GF | 320 | 2027-07-26 | Mon | 2027-08-16 | 2027-07-26 13:58 | 2027-08-16 07:58 | 20 | B27-32 | 3 | GF | 320 | 2027-07-26 | Mon |
| B27-33 | 4 | DS | 320 | 2027-07-27 | Tue | 2027-08-17 | 2027-07-27 13:58 | 2027-08-17 07:58 | 20 | B27-33 | 4 | DS | 320 | 2027-07-29 | Thu |
| B27-34 | 5 | DS | 310 | 2027-08-02 | Mon | 2027-08-23 | 2027-08-02 13:58 | 2027-08-23 07:58 | 20 | B27-34 | 5 | DS | 310 | 2027-08-02 | Mon |
| B27-35 | 6 | GF | 325 | 2027-08-03 | Tue | 2027-08-24 | 2027-08-03 13:58 | 2027-08-24 07:58 | 20 | B27-35 | 6 | GF | 325 | 2027-08-05 | Thu |
| B27-36 | 1 | DS | 315 | 2027-08-09 | Mon | 2027-08-30 | 2027-08-09 13:58 | 2027-08-30 07:58 | 20 | B27-36 | 1 | DS | 315 | 2027-08-09 | Mon |
| B27-37 | 2 | DS | 310 | 2027-08-10 | Tue | 2027-08-31 | 2027-08-10 13:58 | 2027-08-31 07:58 | 20 | B27-37 | 2 | DS | 310 | 2027-08-12 | Thu |
| Orange = different from the plan. "Days on air" counts full days between the load day and the tear-down day; Duane needs 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursday loads |   |   | 8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Overtime at \$640 each |   |   | 5120 |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume held back, yd³ |   |   | 160 |   |   |   |   |   |   |   |   |   |   |   |   |
| Shortest stay, days |   |   | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Overlaps in any zone (must be 0) |   |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hourly as drawn**

| Hour-by-hour check, as drawn schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per hour, June 14 to August 15, 2027, on last summer's weather. Every cell calculates from Basis, Heat curve, Weather and Schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027 time | Outside °F | Outside RH % | Outside W, lb/lb | Outside enthalpy | Bed can take, Btu/h | Floor wants, Btu/h | Priority piles want, Btu/h | Share given to priority | Share given to the rest | Heat removed, Btu/h | Zone air, lb/h | Zone water, lb/h | Bed air, lb/h | Bed flow, acfm | Residence, s |
| 2027-06-14 | 63.2 | 49 | 0.0062 | 21.9698 | 2,974,739.19 | 2,153,624.75 | 1,168,001.16 | 1 | 1 | 2,153,624.75 | 11215.1 | 1801.59 | 38946.3 | 10280.4 | 64.7836 |
| 2027-06-14 01:00 | 58.8 | 56 | 0.0061 | 20.7492 | 3,040,398.79 | 2,136,457.63 | 1,165,079.73 | 1 | 1 | 2,136,457.63 | 11053.6 | 1775.95 | 37801.4 | 9978.2 | 66.7455 |
| 2027-06-14 02:00 | 57 | 62 | 0.0063 | 20.5655 | 3,050,282.12 | 2,115,358.68 | 1,156,457.87 | 1 | 1 | 2,115,358.68 | 10933.6 | 1756.74 | 37306.9 | 9847.64 | 67.6304 |
| 2027-06-14 03:00 | 54.4 | 69 | 0.0064 | 20.0224 | 3,079,499.89 | 2,101,366.57 | 1,152,661.62 | 1 | 1 | 2,101,366.57 | 10828.5 | 1740.25 | 36708.5 | 9689.69 | 68.7328 |
| 2027-06-14 04:00 | 53.9 | 73 | 0.0067 | 20.1742 | 3,071,332.45 | 2,083,422.72 | 1,144,472.10 | 1 | 1 | 2,083,422.72 | 10744.2 | 1726.74 | 36491.8 | 9632.5 | 69.1409 |
| 2027-06-14 05:00 | 56.7 | 68 | 0.0069 | 21.0841 | 3,022,387.40 | 2,068,365.90 | 1,134,405.41 | 1 | 1 | 2,068,365.90 | 10718 | 1722.34 | 36814.8 | 9717.75 | 68.5344 |
| 2027-06-14 06:00 | 60.1 | 59 | 0.0067 | 21.7603 | 2,986,008.04 | 2,050,946.64 | 1,125,000.92 | 1 | 1 | 2,050,946.64 | 10664.5 | 1713.84 | 36949.5 | 9753.3 | 68.2846 |
| 2027-06-14 07:00 | 62.2 | 54 | 0.0066 | 22.1663 | 2,964,165.42 | 2,036,741.35 | 1,117,029.36 | 1 | 1 | 2,036,741.35 | 10613.9 | 1705.57 | 36963.9 | 9757.12 | 68.2578 |
| 2027-06-14 08:00 | 66.9 | 46 | 0.0067 | 23.3356 | 2,901,263.45 | 1,867,858.52 | 1,025,782.00 | 1 | 1 | 1,867,858.52 | 9708.13 | 1573.82 | 34633.9 | 9142.08 | 72.8499 |
| 2027-06-14 09:00 | 70.8 | 41 | 0.0068 | 24.4213 | 2,842,859.18 | 1,855,404.83 | 1,017,265.01 | 1 | 1 | 1,855,404.83 | 9697.72 | 1572.2 | 35109.8 | 9267.69 | 71.8625 |
| 2027-06-14 10:00 | 74.9 | 34 | 0.0065 | 25.0573 | 2,808,645.42 | 1,835,593.73 | 1,006,843.66 | 1 | 1 | 1,835,593.73 | 9625.13 | 1560.6 | 35158 | 9280.43 | 71.7639 |
| 2027-06-14 11:00 | 79.3 | 31 | 0.0068 | 26.5176 | 2,730,087.77 | 1,820,418.98 | 996485 | 1 | 1 | 1,820,418.98 | 9618.44 | 1559.64 | 35870.7 | 9468.54 | 70.3382 |
| 2027-06-14 12:00 | 83.4 | 27 | 0.0068 | 27.4767 | 2,678,492.71 | 1,807,556.14 | 988077 | 1 | 1 | 1,807,556.14 | 9599.17 | 1556.51 | 36303.3 | 9582.74 | 69.5 |
| 2027-06-14 13:00 | 84.9 | 24 | 0.0063 | 27.3341 | 2,686,164.06 | 1,794,573.11 | 983499 | 1 | 1 | 1,794,573.11 | 9520.17 | 1544.15 | 35939.6 | 9486.74 | 70.2033 |
| 2027-06-14 14:00 | 87.7 | 23 | 0.0066 | 28.3495 | 2,631,541.82 | 1,834,783.01 | 1,003,632.70 | 1 | 1 | 1,834,783.01 | 11431.6 | 1603.95 | 37507.6 | 9900.63 | 67.2685 |
| 2027-06-14 15:00 | 88.6 | 21 | 0.0062 | 28.1208 | 2,643,841.85 | 1,845,718.31 | 995760 | 1 | 1 | 1,845,718.31 | 11435.7 | 1610.63 | 37555.6 | 9913.3 | 67.1825 |
| 2027-06-14 16:00 | 87.7 | 21 | 0.0061 | 27.7084 | 2,666,029.59 | 1,853,690.05 | 984126 | 1 | 1 | 1,853,690.05 | 11426.4 | 1612.97 | 37403.9 | 9873.26 | 67.4549 |
| 2027-06-14 17:00 | 88 | 21 | 0.0061 | 27.8453 | 2,658,663.77 | 1,855,317.20 | 966031 | 1 | 1 | 1,855,317.20 | 11427.3 | 1615.29 | 37540.4 | 9909.3 | 67.2096 |
| 2027-06-14 18:00 | 86 | 22 | 0.006 | 27.2459 | 2,690,910.97 | 1,849,095.75 | 945894 | 1 | 1 | 1,849,095.75 | 11349.2 | 1603.63 | 36966.2 | 9757.72 | 68.2536 |
| 2027-06-14 19:00 | 81.8 | 25 | 0.006 | 26.179 | 2,748,301.97 | 1,846,028.70 | 927593 | 1 | 1 | 1,846,028.70 | 11266 | 1590.24 | 36134.2 | 9538.11 | 69.8252 |
| 2027-06-14 20:00 | 79.3 | 27 | 0.0059 | 25.5425 | 2,782,544.04 | 1,843,661.34 | 906954 | 1 | 1 | 1,843,661.34 | 11217.4 | 1581.71 | 35643.8 | 9408.65 | 70.7859 |
| 2027-06-14 21:00 | 74.5 | 32 | 0.006 | 24.4503 | 2,841,298.26 | 1,840,812.98 | 888096 | 1 | 1 | 1,840,812.98 | 11140.8 | 1568.52 | 34852.8 | 9199.86 | 72.3924 |
| 2027-06-14 22:00 | 70 | 37 | 0.006 | 23.3136 | 2,902,448.44 | 1,835,581.79 | 868002 | 1 | 1 | 1,835,581.79 | 11051.3 | 1553.04 | 34021.5 | 8980.44 | 74.1612 |
| 2027-06-14 23:00 | 66.5 | 42 | 0.006 | 22.5072 | 2,945,826.64 | 1,830,095.35 | 763812 | 1 | 1 | 1,830,095.35 | 10981.9 | 1540.56 | 33420.4 | 8821.75 | 75.4952 |
| 2027-06-15 | 61.9 | 50 | 0.0061 | 21.4808 | 3,001,042.47 | 1,825,106.34 | 765877 | 1 | 1 | 1,825,106.34 | 10903.2 | 1526.58 | 32716 | 8635.84 | 77.1205 |
| 2027-06-15 01:00 | 58.5 | 57 | 0.0061 | 20.7232 | 3,041,800.29 | 1,820,042.42 | 766781 | 1 | 1 | 1,820,042.42 | 10840.3 | 1515.09 | 32188.1 | 8496.48 | 78.3854 |
| 2027-06-15 02:00 | 56.4 | 62 | 0.0062 | 20.2707 | 3,066,140.51 | 1,813,768.94 | 765709 | 1 | 1 | 1,813,768.94 | 10788.1 | 1505.41 | 31822.5 | 8399.98 | 79.2859 |
| 2027-06-15 03:00 | 54.7 | 65 | 0.0061 | 19.7603 | 3,093,598.67 | 1,812,042.14 | 766458 | 1 | 1 | 1,812,042.14 | 10756.8 | 1499.01 | 31510 | 8317.5 | 80.0722 |
| 2027-06-15 04:00 | 54.5 | 67 | 0.0063 | 19.8677 | 3,087,821.87 | 1,806,336.15 | 763616 | 1 | 1 | 1,806,336.15 | 10739.5 | 1494.83 | 31469.6 | 8306.82 | 80.1751 |
| 2027-06-15 05:00 | 54.9 | 65 | 0.0062 | 19.8578 | 3,088,351.64 | 1,803,742.67 | 762354 | 1 | 1 | 1,803,742.67 | 10730.3 | 1492.19 | 31419 | 8293.47 | 80.3042 |
| 2027-06-15 06:00 | 57.5 | 58 | 0.006 | 20.3566 | 3,061,521.20 | 1,797,327.67 | 757847 | 1 | 1 | 1,797,327.67 | 10728.4 | 1490.91 | 31581.6 | 8336.4 | 79.8906 |
| 2027-06-15 07:00 | 62 | 52 | 0.0064 | 21.7974 | 2,984,010.81 | 1,790,880.33 | 748726 | 1 | 1 | 1,790,880.33 | 10780.6 | 1498.05 | 32285.7 | 8522.25 | 78.1483 |
| 2027-06-15 08:00 | 65 | 43 | 0.0058 | 21.9573 | 2,975,411.90 | 1,669,840.45 | 665999 | 1 | 1 | 1,669,840.45 | 10096.7 | 1398 | 30190.7 | 7969.23 | 83.5715 |
| 2027-06-15 09:00 | 69.6 | 38 | 0.006 | 23.3027 | 2,903,034.44 | 1,665,163.40 | 659328 | 1 | 1 | 1,665,163.40 | 10146.7 | 1405.13 | 30856.7 | 8145.04 | 81.7676 |
| 2027-06-15 10:00 | 73.2 | 32 | 0.0057 | 23.8521 | 2,873,479.36 | 1,655,763.00 | 655359 | 1 | 1 | 1,655,763.00 | 10125.2 | 1401.54 | 30998.1 | 8182.36 | 81.3946 |
| 2027-06-15 11:00 | 77.5 | 28 | 0.0058 | 24.9574 | 2,814,017.79 | 1,648,550.08 | 650287 | 1 | 1 | 1,648,550.08 | 10145 | 1404.57 | 31515.2 | 8318.86 | 80.0591 |
| 2027-06-15 12:00 | 80.4 | 25 | 0.0057 | 25.5454 | 2,782,388.94 | 1,648,324.89 | 649300 | 1 | 1 | 1,648,324.89 | 10173.5 | 1409.13 | 31869.1 | 8412.27 | 79.17 |
| 2027-06-15 13:00 | 84.4 | 22 | 0.0057 | 26.5254 | 2,729,670.59 | 1,643,265.95 | 646490 | 1 | 1 | 1,643,265.95 | 10195.2 | 1413.01 | 32384.9 | 8548.42 | 77.9091 |
| 2027-06-15 14:00 | 85 | 21 | 0.0056 | 26.5005 | 2,731,007.30 | 1,257,207.25 | 669583 | 1 | 1 | 1,257,207.25 | 9080 | 1090.91 | 24764.5 | 6536.91 | 101.883 |
| 2027-06-15 15:00 | 86.3 | 20 | 0.0055 | 26.7709 | 2,716,461.70 | 1,271,718.06 | 684357 | 1 | 1 | 1,271,718.06 | 9083.06 | 1104.81 | 25184.4 | 6647.76 | 100.184 |
| 2027-06-15 16:00 | 86.2 | 21 | 0.0058 | 27.032 | 2,702,416.11 | 1,260,711.88 | 699345 | 1 | 1 | 1,260,711.88 | 8938.85 | 1096.74 | 25096.2 | 6624.48 | 100.536 |
| 2027-06-15 17:00 | 85.8 | 20 | 0.0054 | 26.5531 | 2,728,177.74 | 1,253,408.78 | 717416 | 1 | 1 | 1,253,408.78 | 8759.17 | 1086.19 | 24715.2 | 6523.92 | 102.086 |
| 2027-06-15 18:00 | 82.7 | 22 | 0.0054 | 25.7765 | 2,769,955.84 | 1,239,730.62 | 736038 | 1 | 1 | 1,239,730.62 | 8514.5 | 1068.17 | 24076.8 | 6355.4 | 104.793 |
| 2027-06-15 19:00 | 80.6 | 23 | 0.0053 | 25.1276 | 2,804,863.86 | 1,247,126.80 | 758112 | 1 | 1 | 1,247,126.80 | 8387.29 | 1069.33 | 23919 | 6313.75 | 105.484 |
| 2027-06-15 20:00 | 77.1 | 28 | 0.0057 | 24.7762 | 2,823,769.68 | 1,464,845.13 | 987506 | 1 | 1 | 1,464,845.13 | 9122.86 | 1251.22 | 27906.6 | 7366.32 | 90.4115 |
| 2027-06-15 21:00 | 73.6 | 32 | 0.0058 | 24.035 | 2,863,642.05 | 1,473,985.12 | 1,015,907.24 | 1 | 1 | 1,473,985.12 | 9000.57 | 1252.97 | 27689.8 | 7309.08 | 91.1195 |
| 2027-06-15 22:00 | 69.6 | 36 | 0.0057 | 22.9522 | 2,921,889.47 | 1,480,725.93 | 1,040,276.31 | 1 | 1 | 1,480,725.93 | 8858.16 | 1250.3 | 27261.9 | 7196.13 | 92.5497 |
| 2027-06-15 23:00 | 65.2 | 43 | 0.0059 | 22.0507 | 2,970,388.78 | 1,485,820.93 | 1,060,802.35 | 1 | 1 | 1,485,820.93 | 8717.92 | 1247.85 | 26909 | 7103 | 93.7633 |
| 2027-06-16 | 61.9 | 49 | 0.006 | 21.3471 | 3,008,238.52 | 1,851,684.23 | 1,071,571.91 | 1 | 1 | 1,851,684.23 | 10740.2 | 1547.22 | 33113.1 | 8740.64 | 76.1958 |
| 2027-06-16 01:00 | 58.5 | 55 | 0.0059 | 20.4865 | 3,054,535.47 | 1,891,449.68 | 1,084,674.11 | 1 | 1 | 1,891,449.68 | 10845 | 1572.55 | 33311.5 | 8793.02 | 75.7419 |
| 2027-06-16 02:00 | 56.5 | 60 | 0.006 | 20.0995 | 3,075,352.36 | 1,929,076.75 | 1,094,431.76 | 1 | 1 | 1,929,076.75 | 10982 | 1600.19 | 33744.2 | 8907.24 | 74.7707 |
| 2027-06-16 03:00 | 54.8 | 65 | 0.0061 | 19.809 | 3,090,977.36 | 1,950,574.10 | 1,099,378.88 | 1 | 1 | 1,950,574.10 | 11041.3 | 1615.28 | 33947.8 | 8960.97 | 74.3223 |
| 2027-06-16 04:00 | 54.6 | 67 | 0.0063 | 19.917 | 3,085,167.89 | 1,964,822.95 | 1,101,236.41 | 1 | 1 | 1,964,822.95 | 11091 | 1628 | 34260.2 | 9043.43 | 73.6447 |
| 2027-06-16 05:00 | 56.4 | 62 | 0.0062 | 20.2707 | 3,066,140.51 | 1,979,213.09 | 1,101,437.88 | 1 | 1 | 1,979,213.09 | 11166.8 | 1643.08 | 34725.2 | 9166.19 | 72.6583 |
| 2027-06-16 06:00 | 58.8 | 56 | 0.0061 | 20.7492 | 3,040,398.79 | 2,002,376.56 | 1,104,071.57 | 1 | 1 | 2,002,376.56 | 11304.8 | 1666.63 | 35429.1 | 9351.98 | 71.2149 |
| 2027-06-16 07:00 | 62.6 | 51 | 0.0064 | 21.9553 | 2,975,520.75 | 2,014,798.73 | 1,101,081.58 | 1 | 1 | 2,014,798.73 | 11429.1 | 1688.27 | 36426.2 | 9615.17 | 69.2655 |
| 2027-06-16 08:00 | 64.8 | 45 | 0.0061 | 22.1606 | 2,964,471.85 | 2,027,632.85 | 1,102,738.62 | 1 | 1 | 2,027,632.85 | 11497 | 1700.83 | 36794.8 | 9712.48 | 68.5715 |

… (1,456 more rows and more columns in the original file)

**Sheet: Hourly recommended**

| Hour-by-hour check, recommended schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per hour, June 14 to August 15, 2027, on last summer's weather. Every cell calculates from Basis, Heat curve, Weather and Schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027 time | Outside °F | Outside RH % | Outside W, lb/lb | Outside enthalpy | Bed can take, Btu/h | Floor wants, Btu/h | Priority piles want, Btu/h | Share given to priority | Share given to the rest | Heat removed, Btu/h | Zone air, lb/h | Zone water, lb/h | Bed air, lb/h | Bed flow, acfm | Residence, s |
| 2027-06-14 | 63.2 | 49 | 0.0062 | 21.9698 | 2,974,739.19 | 2,153,624.75 | 1,168,001.16 | 1 | 1 | 2,153,624.75 | 11215.1 | 1801.59 | 38946.3 | 10280.4 | 64.7836 |
| 2027-06-14 01:00 | 58.8 | 56 | 0.0061 | 20.7492 | 3,040,398.79 | 2,136,457.63 | 1,165,079.73 | 1 | 1 | 2,136,457.63 | 11053.6 | 1775.95 | 37801.4 | 9978.2 | 66.7455 |
| 2027-06-14 02:00 | 57 | 62 | 0.0063 | 20.5655 | 3,050,282.12 | 2,115,358.68 | 1,156,457.87 | 1 | 1 | 2,115,358.68 | 10933.6 | 1756.74 | 37306.9 | 9847.64 | 67.6304 |
| 2027-06-14 03:00 | 54.4 | 69 | 0.0064 | 20.0224 | 3,079,499.89 | 2,101,366.57 | 1,152,661.62 | 1 | 1 | 2,101,366.57 | 10828.5 | 1740.25 | 36708.5 | 9689.69 | 68.7328 |
| 2027-06-14 04:00 | 53.9 | 73 | 0.0067 | 20.1742 | 3,071,332.45 | 2,083,422.72 | 1,144,472.10 | 1 | 1 | 2,083,422.72 | 10744.2 | 1726.74 | 36491.8 | 9632.5 | 69.1409 |
| 2027-06-14 05:00 | 56.7 | 68 | 0.0069 | 21.0841 | 3,022,387.40 | 2,068,365.90 | 1,134,405.41 | 1 | 1 | 2,068,365.90 | 10718 | 1722.34 | 36814.8 | 9717.75 | 68.5344 |
| 2027-06-14 06:00 | 60.1 | 59 | 0.0067 | 21.7603 | 2,986,008.04 | 2,050,946.64 | 1,125,000.92 | 1 | 1 | 2,050,946.64 | 10664.5 | 1713.84 | 36949.5 | 9753.3 | 68.2846 |
| 2027-06-14 07:00 | 62.2 | 54 | 0.0066 | 22.1663 | 2,964,165.42 | 2,036,741.35 | 1,117,029.36 | 1 | 1 | 2,036,741.35 | 10613.9 | 1705.57 | 36963.9 | 9757.12 | 68.2578 |
| 2027-06-14 08:00 | 66.9 | 46 | 0.0067 | 23.3356 | 2,901,263.45 | 1,867,858.52 | 1,025,782.00 | 1 | 1 | 1,867,858.52 | 9708.13 | 1573.82 | 34633.9 | 9142.08 | 72.8499 |
| 2027-06-14 09:00 | 70.8 | 41 | 0.0068 | 24.4213 | 2,842,859.18 | 1,855,404.83 | 1,017,265.01 | 1 | 1 | 1,855,404.83 | 9697.72 | 1572.2 | 35109.8 | 9267.69 | 71.8625 |
| 2027-06-14 10:00 | 74.9 | 34 | 0.0065 | 25.0573 | 2,808,645.42 | 1,835,593.73 | 1,006,843.66 | 1 | 1 | 1,835,593.73 | 9625.13 | 1560.6 | 35158 | 9280.43 | 71.7639 |
| 2027-06-14 11:00 | 79.3 | 31 | 0.0068 | 26.5176 | 2,730,087.77 | 1,820,418.98 | 996485 | 1 | 1 | 1,820,418.98 | 9618.44 | 1559.64 | 35870.7 | 9468.54 | 70.3382 |
| 2027-06-14 12:00 | 83.4 | 27 | 0.0068 | 27.4767 | 2,678,492.71 | 1,807,556.14 | 988077 | 1 | 1 | 1,807,556.14 | 9599.17 | 1556.51 | 36303.3 | 9582.74 | 69.5 |
| 2027-06-14 13:00 | 84.9 | 24 | 0.0063 | 27.3341 | 2,686,164.06 | 1,794,573.11 | 983499 | 1 | 1 | 1,794,573.11 | 9520.17 | 1544.15 | 35939.6 | 9486.74 | 70.2033 |
| 2027-06-14 14:00 | 87.7 | 23 | 0.0066 | 28.3495 | 2,631,541.82 | 1,834,783.01 | 1,003,632.70 | 1 | 1 | 1,834,783.01 | 11431.6 | 1603.95 | 37507.6 | 9900.63 | 67.2685 |
| 2027-06-14 15:00 | 88.6 | 21 | 0.0062 | 28.1208 | 2,643,841.85 | 1,845,718.31 | 995760 | 1 | 1 | 1,845,718.31 | 11435.7 | 1610.63 | 37555.6 | 9913.3 | 67.1825 |
| 2027-06-14 16:00 | 87.7 | 21 | 0.0061 | 27.7084 | 2,666,029.59 | 1,853,690.05 | 984126 | 1 | 1 | 1,853,690.05 | 11426.4 | 1612.97 | 37403.9 | 9873.26 | 67.4549 |
| 2027-06-14 17:00 | 88 | 21 | 0.0061 | 27.8453 | 2,658,663.77 | 1,855,317.20 | 966031 | 1 | 1 | 1,855,317.20 | 11427.3 | 1615.29 | 37540.4 | 9909.3 | 67.2096 |
| 2027-06-14 18:00 | 86 | 22 | 0.006 | 27.2459 | 2,690,910.97 | 1,849,095.75 | 945894 | 1 | 1 | 1,849,095.75 | 11349.2 | 1603.63 | 36966.2 | 9757.72 | 68.2536 |
| 2027-06-14 19:00 | 81.8 | 25 | 0.006 | 26.179 | 2,748,301.97 | 1,846,028.70 | 927593 | 1 | 1 | 1,846,028.70 | 11266 | 1590.24 | 36134.2 | 9538.11 | 69.8252 |
| 2027-06-14 20:00 | 79.3 | 27 | 0.0059 | 25.5425 | 2,782,544.04 | 1,843,661.34 | 906954 | 1 | 1 | 1,843,661.34 | 11217.4 | 1581.71 | 35643.8 | 9408.65 | 70.7859 |
| 2027-06-14 21:00 | 74.5 | 32 | 0.006 | 24.4503 | 2,841,298.26 | 1,840,812.98 | 888096 | 1 | 1 | 1,840,812.98 | 11140.8 | 1568.52 | 34852.8 | 9199.86 | 72.3924 |
| 2027-06-14 22:00 | 70 | 37 | 0.006 | 23.3136 | 2,902,448.44 | 1,835,581.79 | 868002 | 1 | 1 | 1,835,581.79 | 11051.3 | 1553.04 | 34021.5 | 8980.44 | 74.1612 |
| 2027-06-14 23:00 | 66.5 | 42 | 0.006 | 22.5072 | 2,945,826.64 | 1,830,095.35 | 763812 | 1 | 1 | 1,830,095.35 | 10981.9 | 1540.56 | 33420.4 | 8821.75 | 75.4952 |
| 2027-06-15 | 61.9 | 50 | 0.0061 | 21.4808 | 3,001,042.47 | 1,825,106.34 | 765877 | 1 | 1 | 1,825,106.34 | 10903.2 | 1526.58 | 32716 | 8635.84 | 77.1205 |
| 2027-06-15 01:00 | 58.5 | 57 | 0.0061 | 20.7232 | 3,041,800.29 | 1,820,042.42 | 766781 | 1 | 1 | 1,820,042.42 | 10840.3 | 1515.09 | 32188.1 | 8496.48 | 78.3854 |
| 2027-06-15 02:00 | 56.4 | 62 | 0.0062 | 20.2707 | 3,066,140.51 | 1,813,768.94 | 765709 | 1 | 1 | 1,813,768.94 | 10788.1 | 1505.41 | 31822.5 | 8399.98 | 79.2859 |
| 2027-06-15 03:00 | 54.7 | 65 | 0.0061 | 19.7603 | 3,093,598.67 | 1,812,042.14 | 766458 | 1 | 1 | 1,812,042.14 | 10756.8 | 1499.01 | 31510 | 8317.5 | 80.0722 |
| 2027-06-15 04:00 | 54.5 | 67 | 0.0063 | 19.8677 | 3,087,821.87 | 1,806,336.15 | 763616 | 1 | 1 | 1,806,336.15 | 10739.5 | 1494.83 | 31469.6 | 8306.82 | 80.1751 |
| 2027-06-15 05:00 | 54.9 | 65 | 0.0062 | 19.8578 | 3,088,351.64 | 1,803,742.67 | 762354 | 1 | 1 | 1,803,742.67 | 10730.3 | 1492.19 | 31419 | 8293.47 | 80.3042 |
| 2027-06-15 06:00 | 57.5 | 58 | 0.006 | 20.3566 | 3,061,521.20 | 1,797,327.67 | 757847 | 1 | 1 | 1,797,327.67 | 10728.4 | 1490.91 | 31581.6 | 8336.4 | 79.8906 |
| 2027-06-15 07:00 | 62 | 52 | 0.0064 | 21.7974 | 2,984,010.81 | 1,790,880.33 | 748726 | 1 | 1 | 1,790,880.33 | 10780.6 | 1498.05 | 32285.7 | 8522.25 | 78.1483 |
| 2027-06-15 08:00 | 65 | 43 | 0.0058 | 21.9573 | 2,975,411.90 | 1,669,840.45 | 665999 | 1 | 1 | 1,669,840.45 | 10096.7 | 1398 | 30190.7 | 7969.23 | 83.5715 |
| 2027-06-15 09:00 | 69.6 | 38 | 0.006 | 23.3027 | 2,903,034.44 | 1,665,163.40 | 659328 | 1 | 1 | 1,665,163.40 | 10146.7 | 1405.13 | 30856.7 | 8145.04 | 81.7676 |
| 2027-06-15 10:00 | 73.2 | 32 | 0.0057 | 23.8521 | 2,873,479.36 | 1,655,763.00 | 655359 | 1 | 1 | 1,655,763.00 | 10125.2 | 1401.54 | 30998.1 | 8182.36 | 81.3946 |
| 2027-06-15 11:00 | 77.5 | 28 | 0.0058 | 24.9574 | 2,814,017.79 | 1,648,550.08 | 650287 | 1 | 1 | 1,648,550.08 | 10145 | 1404.57 | 31515.2 | 8318.86 | 80.0591 |
| 2027-06-15 12:00 | 80.4 | 25 | 0.0057 | 25.5454 | 2,782,388.94 | 1,648,324.89 | 649300 | 1 | 1 | 1,648,324.89 | 10173.5 | 1409.13 | 31869.1 | 8412.27 | 79.17 |
| 2027-06-15 13:00 | 84.4 | 22 | 0.0057 | 26.5254 | 2,729,670.59 | 1,643,265.95 | 646490 | 1 | 1 | 1,643,265.95 | 10195.2 | 1413.01 | 32384.9 | 8548.42 | 77.9091 |
| 2027-06-15 14:00 | 85 | 21 | 0.0056 | 26.5005 | 2,731,007.30 | 1,257,207.25 | 669583 | 1 | 1 | 1,257,207.25 | 9080 | 1090.91 | 24764.5 | 6536.91 | 101.883 |
| 2027-06-15 15:00 | 86.3 | 20 | 0.0055 | 26.7709 | 2,716,461.70 | 1,271,718.06 | 684357 | 1 | 1 | 1,271,718.06 | 9083.06 | 1104.81 | 25184.4 | 6647.76 | 100.184 |
| 2027-06-15 16:00 | 86.2 | 21 | 0.0058 | 27.032 | 2,702,416.11 | 1,260,711.88 | 699345 | 1 | 1 | 1,260,711.88 | 8938.85 | 1096.74 | 25096.2 | 6624.48 | 100.536 |
| 2027-06-15 17:00 | 85.8 | 20 | 0.0054 | 26.5531 | 2,728,177.74 | 1,253,408.78 | 717416 | 1 | 1 | 1,253,408.78 | 8759.17 | 1086.19 | 24715.2 | 6523.92 | 102.086 |
| 2027-06-15 18:00 | 82.7 | 22 | 0.0054 | 25.7765 | 2,769,955.84 | 1,239,730.62 | 736038 | 1 | 1 | 1,239,730.62 | 8514.5 | 1068.17 | 24076.8 | 6355.4 | 104.793 |
| 2027-06-15 19:00 | 80.6 | 23 | 0.0053 | 25.1276 | 2,804,863.86 | 1,247,126.80 | 758112 | 1 | 1 | 1,247,126.80 | 8387.29 | 1069.33 | 23919 | 6313.75 | 105.484 |
| 2027-06-15 20:00 | 77.1 | 28 | 0.0057 | 24.7762 | 2,823,769.68 | 1,464,845.13 | 987506 | 1 | 1 | 1,464,845.13 | 9122.86 | 1251.22 | 27906.6 | 7366.32 | 90.4115 |
| 2027-06-15 21:00 | 73.6 | 32 | 0.0058 | 24.035 | 2,863,642.05 | 1,473,985.12 | 1,015,907.24 | 1 | 1 | 1,473,985.12 | 9000.57 | 1252.97 | 27689.8 | 7309.08 | 91.1195 |
| 2027-06-15 22:00 | 69.6 | 36 | 0.0057 | 22.9522 | 2,921,889.47 | 1,480,725.93 | 1,040,276.31 | 1 | 1 | 1,480,725.93 | 8858.16 | 1250.3 | 27261.9 | 7196.13 | 92.5497 |
| 2027-06-15 23:00 | 65.2 | 43 | 0.0059 | 22.0507 | 2,970,388.78 | 1,485,820.93 | 1,060,802.35 | 1 | 1 | 1,485,820.93 | 8717.92 | 1247.85 | 26909 | 7103 | 93.7633 |
| 2027-06-16 | 61.9 | 49 | 0.006 | 21.3471 | 3,008,238.52 | 1,851,684.23 | 1,071,571.91 | 1 | 1 | 1,851,684.23 | 10740.2 | 1547.22 | 33113.1 | 8740.64 | 76.1958 |
| 2027-06-16 01:00 | 58.5 | 55 | 0.0059 | 20.4865 | 3,054,535.47 | 1,891,449.68 | 1,084,674.11 | 1 | 1 | 1,891,449.68 | 10845 | 1572.55 | 33311.5 | 8793.02 | 75.7419 |
| 2027-06-16 02:00 | 56.5 | 60 | 0.006 | 20.0995 | 3,075,352.36 | 1,929,076.75 | 1,094,431.76 | 1 | 1 | 1,929,076.75 | 10982 | 1600.19 | 33744.2 | 8907.24 | 74.7707 |
| 2027-06-16 03:00 | 54.8 | 65 | 0.0061 | 19.809 | 3,090,977.36 | 1,950,574.10 | 1,099,378.88 | 1 | 1 | 1,950,574.10 | 11041.3 | 1615.28 | 33947.8 | 8960.97 | 74.3223 |
| 2027-06-16 04:00 | 54.6 | 67 | 0.0063 | 19.917 | 3,085,167.89 | 1,964,822.95 | 1,101,236.41 | 1 | 1 | 1,964,822.95 | 11091 | 1628 | 34260.2 | 9043.43 | 73.6447 |
| 2027-06-16 05:00 | 56.4 | 62 | 0.0062 | 20.2707 | 3,066,140.51 | 1,979,213.09 | 1,101,437.88 | 1 | 1 | 1,979,213.09 | 11166.8 | 1643.08 | 34725.2 | 9166.19 | 72.6583 |
| 2027-06-16 06:00 | 58.8 | 56 | 0.0061 | 20.7492 | 3,040,398.79 | 2,002,376.56 | 1,104,071.57 | 1 | 1 | 2,002,376.56 | 11304.8 | 1666.63 | 35429.1 | 9351.98 | 71.2149 |
| 2027-06-16 07:00 | 62.6 | 51 | 0.0064 | 21.9553 | 2,975,520.75 | 2,014,798.73 | 1,101,081.58 | 1 | 1 | 2,014,798.73 | 11429.1 | 1688.27 | 36426.2 | 9615.17 | 69.2655 |
| 2027-06-16 08:00 | 64.8 | 45 | 0.0061 | 22.1606 | 2,964,471.85 | 2,027,632.85 | 1,102,738.62 | 1 | 1 | 2,027,632.85 | 11497 | 1700.83 | 36794.8 | 9712.48 | 68.5715 |

… (1,456 more rows and more columns in the original file)

**Sheet: Results**

| Can the plan be loaded as drawn? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week by week from the two hourly sheets. Live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | AS DRAWN |   |   |   |   | RECOMMENDED |   |   |   |   | THE WEEK ITSELF |   |   |   |   |
| Week of (Mon) | Mean heat released, MMBtu/h | Hours short of air | Hottest lance point, °F | Highest bed flow, acfm | Lowest RH, % | Mean heat released, MMBtu/h | Hours short of air | Hottest lance point, °F | Highest bed flow, acfm | Lowest RH, % | Bed can take, mean | Bed can take, worst hour | Batch (recomm.) | Hottest exhaust, °F | Hours on air when 72 h is done |
| 2027-06-14 | 2.3006 | 0 | 152.5 | 12753 | 100 | 2.3006 | 0 | 152.5 | 12753 | 100 | 2.9312 | 2.6315 | B27-12 | off before June 14 | loaded before June 14 |
| 2027-06-21 | 2.5514 | 87 | 152.712 | 14200 | 100 | 2.2435 | 11 | 152.5 | 14200 | 100 | 2.8525 | 2.6069 | B27-13 | off before June 14 | loaded before June 14 |
| 2027-06-28 | 2.631 | 91 | 165.206 | 14200 | 100 | 2.5464 | 42 | 152.5 | 14200 | 100 | 2.795 | 2.4587 | B27-14 | 137 | loaded before June 14 |
| 2027-07-05 | 2.6065 | 99 | 160.441 | 14200 | 100 | 2.4237 | 6 | 152.5 | 14200 | 100 | 2.816 | 2.5206 | B27-15 | 137 | loaded before June 14 |
| 2027-07-12 | 2.5881 | 88 | 166.612 | 14200 | 100 | 2.4117 | 39 | 152.5 | 14200 | 100 | 2.706 | 2.203 | B27-16 | 137 | loaded before June 14 |
| 2027-07-19 | 2.5693 | 123 | 165.856 | 14200 | 100 | 2.3947 | 40 | 152.5 | 14200 | 100 | 2.5363 | 2.1663 | B27-17 | 137 | loaded before June 14 |
| 2027-07-26 | 2.2691 | 18 | 154.044 | 14200 | 97.8759 | 2.3005 | 1 | 152.5 | 14200 | 98.2159 | 2.6655 | 2.3845 | B27-18 | 150 | loaded before June 14 |
| 2027-08-02 | 2.1766 | 2 | 152.5 | 14200 | 100 | 2.0134 | 0 | 152.5 | 13213.7 | 100 | 2.716 | 2.4295 | B27-19 | 150 | loaded before June 14 |
| 2027-08-09 | 1.965 | 0 | 152.5 | 12594 | 100 | 2.0955 | 0 | 152.5 | 11833.5 | 100 | 2.6947 | 2.3838 | B27-20 | 150 | 242 |
| All nine weeks | 2.4064 | 508 | 166.612 | 14200 | 97.8759 | 2.3033 | 139 | 152.5 | 14200 | 98.2159 |   |   | B27-21 | 150 | 146 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | B27-22 | 150 | 242 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | B27-23 | 150 | 242 |
| Check | As drawn | Recommended | Limit | As drawn | Recommended |   |   |   |   |   |   |   | B27-24 | 150 | 242 |
| Residence time, lowest clock hour, s | 46.9014 | 46.9014 | 45 | OK | OK |   |   |   |   |   |   |   | B27-25 | 150 | 242 |
| Inlet RH, lowest hour, % | 97.8759 | 98.2159 | 95 | OK | OK |   |   |   |   |   |   |   | B27-26 | 150 | 242 |
| Spray water needed, most, lb/h | 103.341 | 95.8823 | 125.1 | OK | OK |   |   |   |   |   |   |   | B27-27 | 150 | 242 |
| Hottest lance point plus lance error, °F | 168.112 | 154 | 160 | NOT OK | OK |   |   |   |   |   |   |   | B27-28 | 150 | 240 |
| Dilution damper open, most, % | 71.4102 | 61.1309 | 90 | OK | OK |   |   |   |   |   |   |   | B27-29 | 150 | 242 |
| Fan speed, most, Hz | 54.1891 | 54.1891 | 60 | OK | OK |   |   |   |   |   |   |   | B27-30 | 150 | 242 |
| The 104 °F inlet limit is met by construction: the check sizes bed air to hold the setpoint, and when there is not enough bed air the piles warm up instead. |   |   |   |   |   |   |   |   |   |   |   |   | B27-31 | 150 | 242 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | B27-32 | 150 | 242 |
| What if the numbers are a little worse? (values recorded from this workbook by changing the Basis cell named; not live) |   |   |   |   |   |   |   |   |   |   |   |   | B27-33 | 150 | 146 |
| Case (Basis cell changed) | As drawn: hottest lance, °F | As drawn: hours short | Recommended: hottest | Recommended: hours short | Thursdays only, full piles: hottest | Thursdays only: hours short |   |   |   |   |   |   | B27-34 | 150 | 146 |
| Design case, heat + 4 % | 166.612 | 508 | 152.5 | 139 | 157.762 | 268 |   |   |   |   |   |   | B27-35 | 150 | finishes after Aug 15 |
| Heat exactly as logged (1.00) | 155.077 | 401 | 152.5 | 83 | 152.794 | 173 |   |   |   |   |   |   | B27-36 | 150 | finishes after Aug 15 |
| Heat + 8 % | 185.135 | 611 | 153.302 | 237 | 168.608 | 386 |   |   |   |   |   |   | B27-37 | 149.386 | finishes after Aug 15 |
| Bed settled to 3.55 ft | 185.528 | 622 | 153.665 | 250 | 169.071 | 395 |   |   |   |   |   |   |   |   |   |
| All fan heat reaches the bed (79,000) | 179.946 | 589 | 153.082 | 213 | 165.853 | 351 |   |   |   |   |   |   |   |   |   |
| Weather 7 days later | 163.616 | 463 | 152.5 | 114 | 156.304 | 225 |   |   |   |   |   |   |   |   |   |
| Weather 7 days earlier | 170.549 | 547 | 152.5 | 169 | 159.024 | 312 |   |   |   |   |   |   |   |   |   |
| Weather 14 days earlier | 173.264 | 530 | 154.843 | 149 | 158.731 | 266 |   |   |   |   |   |   |   |   |   |
| Inlet setpoint 103 °F | 155.971 | 416 | 152.5 | 86 | 152.794 | 183 |   |   |   |   |   |   |   |   |   |
| Over about 160 the model is only saying "out of control": real piles slow down or smolder before they reach the higher numbers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other schedules tried (design case) | Hottest lance, °F | Hours short | Thursday loads |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended, but July 29 skipped and Tuesdays again from Aug 3 | 152.5 | 139 | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wednesday instead of Thursday, same 300 yd³ piles | 155.3 | 245 | 8 Wed |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursdays, every pile full size | 157.8 | 268 | 8 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Loop tuning**

| Loop tuning |   |   |   |   |
|---|---|---|---|---|
| For Liam's block: CO = bias + Kc x (E + (1/Ti) x integral(E dt)), E and CO in % of span, Ti in minutes. Td = 0 on every loop. |   |   |   |   |
| TIC-107, biofilter inlet temperature to DD-101. DIRECT. |   |   |   |   |
|   | Damper 26 %, cool, spray off | Damper 64 %, dry, spray off | Damper 64 %, dry, spray on | Note |
| Process gain, % per % | 0.3582 | 0.0763 | 0.1533 | Measured |
| Closed-loop time wanted, s | 45 | 45 | 45 | Three dead times |
| Kc by rule = tau / (gain x (wanted + dead time)) | 3.0247 | 14.1921 | 7.0678 | Lambda rule |
| Kc used | 3 | 7 | 7 | Kc = 3.0 up to 30 % open, 7.0 from 58 % up, straight line between. The spray-off case is left at 7.0: it only happens when the spray has failed, and slower is safer. |
| Ti used, min | 1.1 | 1.1 | 1.1 | Time constant |
| Gain margin with the Kc used | 6.3348 | 12.7388 | 6.344 | How many times the gain could rise before it cycles. Over 2.5 everywhere. |
| Margin if Kc 7.0 ever met the cool-day gain | 2.7149 |   |   | Still stable, so a wrong damper reading cannot make it cycle |
| TIC-1A to 6A, zone exhaust temperature to zone flow setpoint. DIRECT, cascade. |   |   |   |   |
|   | GF, 325 yd³ | DS, 315 yd³ |   | Note |
| Batch volume, yd³ | 325 | 315 |   |   |
| Outside enthalpy, Btu/lb | 33 | 33 |   | Hot afternoon |
| Exhaust W at PEAK setpoint | 0.1498 | 0.1498 |   |   |
| Heat carried per acfm, Btu/h | 519.618 | 519.618 |   |   |
| Integrating gain, % of span per min per % | 0.0005 | 0.0005 |   | 1 % output = 30 acfm, 1 % PV = 2.5 °F |
| Closed-loop time wanted, min | 240 | 240 |   | 4 h. The pile can move 2 to 3 °F in that time, and zones do not fight over air. |
| Dead time, min | 60 | 60 |   | The hourly logs show the air side answering within one hour; a full hour is taken |
| Kc by rule | 12.3278 | 11.9485 |   | Lambda rule for an integrating process |
| Kc used | 12 | 12 |   | 12 % output per 2.5 °F, which is 144 acfm per °F |
| Ti used, min | 540 | 540 |   |   |
| FIC-1 to 6, zone flow to zone damper. REVERSE. |   |   |   |   |
|   | Value |   |   | Note |
| Process gain, % flow span per % damper | 0.8017 |   |   | Log GF hours 28 to 215: flow against damper position |
| Closed-loop time wanted, min | 1 |   |   | Damper needs 90 s end to end; one minute keeps it from hunting |
| Kc used | 0.25 |   |   | Mostly integral action, because flow answers as fast as the damper moves |
| Ti used, min | 0.2 |   |   | Kc x gain x wanted time |
| PIC-101, header static to fan speed. DIRECT (static goes more negative as the fan speeds up). |   |   |   |   |
|   | Value |   |   | Note |
| Process gain, % static span per % speed | 1.25 |   |   | Fan table; 1 % output = 0.6 Hz, span 10 in. wg |
| Time constant, s | 8 |   |   | Judgment: duct fills in seconds, VFD ramps 60 s end to end. In the bump tests static settled inside 10 s. |
| Closed-loop time wanted, s | 20 |   |   | Three times faster than the zone flow loops it feeds |
| Kc by rule | 0.2909 |   |   | 2 s dead time |
| Kc used | 0.3 |   |   |   |
| Ti used, min | 0.13 |   |   |   |
| FIC-107, bed flow limit to fan speed. REVERSE, low-select with PIC-101. |   |   |   |   |
|   | Value |   |   | Note |
| Process gain, % flow span per % speed | 0.7861 |   |   | Fan table |
| Time constant, s | 8 |   |   |   |
| Closed-loop time wanted, s | 30 |   |   |   |
| Kc by rule | 0.318 |   |   |   |
| Kc used | 0.3 |   |   |   |
| Ti used, min | 0.13 |   |   |   |

… (6 more sheets in the original file: Loop check, Oxygen scan, Setpoints, Alarms, Cause and effect, IO list)
