# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equipment\_locations\_and\_loads.xlsx

[Open the file](inputs/Equipment_locations_and_loads.xlsx) · Excel workbook, 7 KB

**Sheet: Equipment locations**

| Equipment locations, kit and med interior |   |   |   |   |
|---|---|---|---|---|
| Tail-independent unless noted. From kit ICA and med interior ICA. Issue 3, 5/2026. |   |   |   |   |
| Item | FS, in | BL, in (L-/R+) | WL, in | Notes |
| ADC 1 | FS 98 | -14 | 92 | Left avionics shelf |
| ADC 2 | FS 98 | 14 | 92 | Right avionics shelf |
| Static side 1 new tee | FS 131 | -24 | 88 | Behind left sidewall panel |
| Static side 2 new tee | FS 131 | 24 | 88 | Behind right sidewall panel |
| Static ports | FS 372 L and R |   | 108 | Aft fuselage. Lines run forward along both sides to the tees |
| AHRS 1 / AHRS 2 | FS 104 | -9 / 9 | 90 |   |
| Magnetometer 1 | FS 372 | -9 | 118 | Aft bay shelf |
| Magnetometer 2 | FS 428 | 9 | 118 | Aft bay shelf, aft end |
| Pitch servo | FS 405 | 0 | 104 | Bridle to lower elevator cable |
| Fwd / aft pressure bulkhead | FS 84 / FS 347 |   |   | Cabin max differential 6.5 psi |
| Med rack (N417, N422, N431) | FS 236-300 | -18 | 92 | Oxygen, suction, air compressor, inverter |
| Ground stud GS-11 | FS 212 | -16 | 84 | Cabin general ground, tied to battery negative bus by cable |
| Ground stud GS-27 | FS 345 | -14 | 96 | Structure stud on aft bulkhead frame. Used by med interior |

**Sheet: DC loads**

| DC loads, B200 plus kit plus med interior (28 V) |   |   |   |   |
|---|---|---|---|---|
| Generators share the total roughly equally. Recorder sees generator current only. |   |   |   |   |
| Load | Current, A | How it runs | Supply run | Return |
| Avionics, lights, basic ship | 112-121 | steady |   | various |
| Pitot heat L+R, fuel vent heat, stall heat | 13 | steady with ice protection on | nose, wings | local |
| Windshield heat | 15-16 | thermostat, irregular | nose | local at FS 60 |
| Prop deice | 20 | timer, left prop 90 s then right prop 90 s | nacelles | local at nacelle |
| Med rack inverter | 18 | steady when rack is on | twisted pair | GS-11 |
| Med rack air compressor | 12 | cycles on tank pressure | single wire, FS 290 aft to FS 345 | structure at GS-27 |
| Cabin reading lights, outlets | 2 | on demand |   | GS-11 |
| AHRS 1+2, ADC 1+2 | 3 | steady | twisted pairs | avionics ground bus |

## FTR\_channel\_notes.txt

[Open the file](inputs/FTR_channel_notes.txt) · text, 2 KB

```
Paw Creek Flight Test Group - recorder channel notes
Job 26-0813   FTR-9 S/N 0417   installed N438UM, N417UM, N422UM, N431UM in turn
S. Kim   8/17/2026

1 Hz extract of each flight. Recorder clock is disciplined to UTC by its own
receiver. Recorder starts a couple of minutes after takeoff.

UTC            hh:mm:ss
ALT1/ALT2_FT   pressure altitude output, ADC1 / ADC2 (29.92)
IAS1/IAS2_KT   airspeed output, ADC1 / ADC2
TAS1_KT        true airspeed from ADC1
SAT_C          static air temp
HDG1/HDG2_MAG  AHRS1 / AHRS2 magnetic heading, straight off the bus
PITCH/ROLL     AHRS1
AP_LAT         HDG or NAV          AP_VERT   VS or ALT
AP_ADC_SEL     ADC the autopilot is coupled to (1 or 2)
SEL_ALT        selected altitude
SEL_HDG_CRS    heading bug in HDG, selected magnetic course in NAV
XPDR_ALT       what the transponder is sending, 25 ft steps
CABIN_ALT_FT   cabin pressure altitude (our transducer, not ship's)
LGEN_A/RGEN_A  generator current, clamp-on
BUS_V          main bus
ICE_SW         ice protection group, 1 = on
PSRV_POS_DEG   pitch servo capstan position. 8.0 deg capstan = 1.0 deg elevator
PSRV_CUR_A     pitch servo motor current
ELEV_DEG       elevator surface, string pot on the surface

No channel on cabin power or the med rack.
N417UM: 18 s dropout in the climb, card reader hiccup. Left as a gap.
Sensors calibrated before job, checked after. Nothing moved.

PPK_reference_trajectories.csv is our own antenna and base, post-processed. All
four flights in one file, not connected to ship's systems. See the header in the
file for units. Velocities are true north/east. Variation in the area 8 W.
```

## Flight\_test\_log.xlsx

[Open the file](inputs/Flight_test_log.xlsx) · Excel workbook, 10 KB

**Sheet: Flights**

| Post-mod check flights, August 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Uwharrie Air Medical, KJQF. All times on these sheets are local (EDT). Altimeters on 29.92 throughout. |   |   |   |   |   |
| Tail | Date | Pilot / observer | Takeoff (EDT) | Wx | Autopilot used |
| N438UM | 8/11/2026 | F. Gonzalez / M. Butler | 09:40 | Clear, smooth, +12 ISA | Yes, whole flight |
| N417UM | 8/12/2026 | F. Gonzalez / M. Butler | 10:03 | Clear, light chop below 5,000 | Yes, whole flight |
| N422UM | 8/13/2026 | F. Gonzalez / H. Garza | 08:56 | Sct 060, smooth above | Yes, whole flight |
| N431UM | 8/14/2026 | F. Gonzalez / M. Butler | 11:18 | Clear, smooth | Yes, whole flight |

**Sheet: Cards**

| Cards flown |   |   |   |   |
|---|---|---|---|---|
| Tail | Card | Start (EDT) | End (EDT) | Condition |
| N438UM | A | 09:44 | 09:55 | 8,000 ft, unpressurized (cabin dump, door seal look). Slow, fast, slow: 140-225-170 KIAS |
| N438UM | - | 09:55 | 10:03 | Climb FL240, pressurized |
| N438UM | B | 10:03 | 10:15 | FL240. 190 stable, slow to 145, fast to 205, back to 190 |
| N438UM | C | 10:15 | 10:19 | FL240 / 190. Cabin selector up 10,000 and back. Cabin P OK |
| N438UM | D | 10:19 | 10:33 | FL240 / 190. Two legs 060 / 240. Cabin power ON (no rack this ship) |
| N438UM | E | 10:30 | 10:36 | Ice protection ON, overlaps end of D |
| N438UM | - | 10:36 | 10:41 | Descent |
| N417UM | A | 10:08 | 10:18 | 8,000 ft, unpressurized (cabin dump, door seal look). Slow, fast, slow: 140-225-170 KIAS |
| N417UM | - | 10:18 | 10:26 | Climb FL240, pressurized |
| N417UM | B | 10:26 | 10:38 | FL240. 190 stable, slow to 145, fast to 205, back to 190 |
| N417UM | C | 10:38 | 10:43 | FL240 / 190. Cabin selector up 10,000 and back. Cabin P OK |
| N417UM | D | 10:43 | 10:56 | FL240 / 190. Two legs 080 / 260. Cabin power ON, med rack ON |
| N417UM | E | 10:53 | 10:59 | Ice protection ON, overlaps end of D |
| N417UM | - | 10:59 | 11:04 | Descent |
| N422UM | A | 09:01 | 09:11 | 8,000 ft, unpressurized (cabin dump, door seal look). Slow, fast, slow: 140-225-170 KIAS |
| N422UM | - | 09:11 | 09:19 | Climb FL240, pressurized |
| N422UM | B | 09:19 | 09:31 | FL240. 190 stable, slow to 145, fast to 205, back to 190 |
| N422UM | C | 09:31 | 09:36 | FL240 / 190. Cabin selector up 10,000 and back. Cabin P OK |
| N422UM | D | 09:36 | 09:49 | FL240 / 190. Two legs 350 / 170. Cabin power ON, med rack ON |
| N422UM | E | 09:47 | 09:52 | Ice protection ON, overlaps end of D |
| N422UM | - | 09:52 | 09:57 | Descent |
| N431UM | A | 11:22 | 11:33 | 8,000 ft, unpressurized (cabin dump, door seal look). Slow, fast, slow: 140-225-170 KIAS |
| N431UM | - | 11:33 | 11:41 | Climb FL240, pressurized |
| N431UM | B | 11:41 | 11:53 | FL240. 190 stable, slow to 145, fast to 205, back to 190 |
| N431UM | C | 11:53 | 11:57 | FL240 / 190. Cabin selector up 10,000 and back. Cabin P OK |
| N431UM | D | 11:57 | 12:11 | FL240 / 190. Two legs NAV course 030 / 210. Cabin power ON, med rack ON |
| N431UM | E | 12:08 | 12:14 | Ice protection ON, overlaps end of D |
| N431UM | - | 12:14 | 12:19 | Descent |

**Sheet: Crew comments**

| Crew comments (typed up from kneeboard) |   |   |
|---|---|---|
| Tail | Card | Comment |
| N438UM | B | Needles L/R identical everywhere we looked. |
| N438UM | B/C | Started a slow porpoise in ALT maybe 10 min after level-off. Not there at 8,000. Passengers would notice. |
| N438UM | D | Tried the other ADC, no change. HDG vs NAV, no change. Clicked AP off on the way home after the recorder stopped and it flies fine by hand. Servo not hot. |
| N438UM | D | Heading rock steady. |
| N417UM | B | Right altimeter higher than left, right airspeed about 4 fast. ATC asked us to say altitude, they had us 100-200 high with 24,000 on my side. |
| N417UM | D | Heading good both legs. No wander. Write this one down as fixed. |
| N417UM | D | AP ALT hold good. |
| N422UM | A | Moved AP over to ADC2 here and left it. |
| N422UM | B | Coupled to right side, ATC happy at 240, my altimeter says 23,850 or so. I think my side is the bad one. |
| N422UM | D | S-turning in HDG. Bug is on the number, heading tape mostly on the number, but the ground track is wandering. Roll servo? About 3 minutes a cycle. Only started late in the flight. |
| N431UM | B | Altimeters and airspeeds married up in cruise. Best of the four. |
| N431UM | C | AP on ADC2 for this card. Held 24,000 fine. |
| N431UM | D | Left heading flicks off a few degrees and comes back. In NAV it tracks like a train, so not worried. |
| N431UM | - | I would take this one on the line tomorrow. FG |

**Sheet: Shop follow-up**

| Shop follow-up since the flights |   |   |   |
|---|---|---|---|
| Date | Tail | What was done | Result |
| 8/13/2026 | N438UM | Reloaded AP gain file 3.1 (same as before) | Not flown |
| 8/14/2026 | N422UM | Swapped AHRS1 and AHRS2 between positions, aligned, flew 25 min (no recorder, rack on, northbound and back) | LH heading still the one that moves. RH only a little. Put back. |
| 8/17/2026 | N417UM | Swapped ADC1 and ADC2 | Left still reads low on test set. Put back. |
| 8/17/2026 | N431UM | Nothing needed |   |

## LA-2200\_install\_manual\_22-10-417\_excerpt.pdf

[Open the file](inputs/LA-2200_install_manual_22-10-417_excerpt.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Larkfield Avionics   Installation Manual 22-10-417   Rev B   May 4, 2026
Excerpt page 1
LA-2200 Kit, Beech B200 series
LA-2200 Air Data / AHRS / Autopilot Kit
Installation Manual 22-10-417, excerpt supplied for flight test support. Sections 2, 3, 5, 6, 8, 9 and wiring sheet
14.
Record of revisions
Rev
Date
Affects
Description
-
Nov 12, 2025
All
Original issue
A
Feb 20, 2026
Sht 9, 14; sec 6
Added autopilot interlock. Bridle tension chart added
B
May 4, 2026
Sht 14; sec 9
Sht 14: removed duplicate entries W2231, W2233. Sec 9: flight
check limits reformatted
2. System description
Two air data computers (ADC1 left, ADC2 right) each take their own pitot and static source. Static side 1 and
side 2 are separate from port to ADC. Each ADC outputs corrected pressure altitude, indicated airspeed, true
airspeed and static air temperature. The two AHRS each have one remote magnetometer in the aft fuselage.
The autopilot couples to the ADC chosen on the mode panel and to AHRS1. The transponder takes altitude from
ADC2 as delivered. It can be moved to ADC1 with the ALT SRC switch on the maintenance page.
ADC comparator: ALT MISCOMPARE posts when the two altitudes differ by more than 200 ft for 10 s. Heading
comparator: HDG MISCOMPARE posts at 6 degrees for 10 s.
3. ADC airframe strapping
The static source error correction (SSEC) curve is read from program pins at power-up. Pin 34 is even parity
across pins 31 to 34. A parity error posts ADC FAIL. G = jumpered to ground, O = open.
Curve
Airframe
Pin 31
Pin 32
Pin 33
Pin 34
0
None. SSEC off (rotorcraft, test)
O
O
O
O
1
Beech C90 series
G
O
O
G
2
Beech B100 / A100
O
G
O
G
3
Cessna 425 / 441
G
G
O
O
4
Piper PA-31T
O
O
G
G
5
Beech B200 series
G
O
G
O
6
Beech B300 series
O
G
G
O
SSEC curve 5, Beech B200 series. The table gives the correction the ADC adds to sensed static pressure, as a
fraction of measured impact pressure Qci. Linear interpolation.
Indicated Mach
0.10
0.15
0.20
0.25
0.30
0.35
0.40
0.45
0.50
0.55
+dPs / Qci
0.0060
0.0120
0.0180
0.0230
0.0280
0.0320
0.0355
0.0385
0.0410
0.0430
Wiring sheet 14, ADC program pins (Rev B)
Wire no.
From
To
AWG
Note
W2131
P1-31
GS-3
22
Jumper
-
P1-32
-
-
Cap and stow
W2133
P1-33
GS-3
22
Jumper

--- page 2 of 2 ---
Larkfield Avionics   Installation Manual 22-10-417   Rev B   May 4, 2026
Excerpt page 2
LA-2200 Kit, Beech B200 series
Wire no.
From
To
AWG
Note
-
P1-34
-
-
Cap and stow
-
P2-31
-
-
Cap and stow
-
P2-32
-
-
Cap and stow
-
P2-33
-
-
Cap and stow
-
P2-34
-
-
Cap and stow
W2140
P1-35
TB4-2
22
ADC1 valid
W2240
P2-35
TB4-3
22
ADC2 valid
W2241
P2-41
TB4-7
22 TSP
ADC2 429 out to XPDR ALT SRC switch
5. AHRS and remote magnetometer
Heading accuracy after alignment: 2 degrees, all attitudes within limits. Heading is gyro stabilized and slaved to
the magnetometer with a 20 s time constant.
Magnetometer location: at least 60 in from any conductor, stud or structure return point that carries more than 5
A dc, unless supply and return run as a twisted pair. At least 24 in from steel parts that move. Both
magnetometers level within 1 degree.
Compass swing: 12 headings at 30 degree steps. Error not more than 2 degrees on any heading.
6. Pitch servo bridle cable
Set tension with the elevator streamlined and the aircraft at hangar temperature for at least 2 hours. Tolerance 2
lb either side of the chart.
Structure temp, F
0
20
40
50
60
70
80
90
100
Tension, lb
11.5
14.5
17.5
19
20.5
22
23.5
25
26.5
Bridle clamps torqued 45 to 50 in-lb, slippage mark applied. Slip clutch 55 to 65 in-lb.
8. Post-installation ground checks
8.1 Static system leak check per 14 CFR Part 43 Appendix E, as applicable to the airplane, any time a static line
is opened.
8.2 ADC outputs against test set, limits 50 ft and 2 kt.
8.3 Magnetometer calibration and compass swing per section 5.
8.4 Bridle tension per section 6. Autopilot ramp test.
9. Flight check limits
Check
Limit
ADC1 / ADC2 altitude split, any stabilized level condition
75 ft
ADC1 / ADC2 airspeed split
3 kt
AHRS1 / AHRS2 heading split, wings level
4 deg
Heading against known magnetic heading
2 deg
Autopilot ALT hold, smooth air
+/-20 ft, no sustained oscillation
Autopilot HDG hold
+/-1 deg of bug
```

## Larkfield\_parts\_quote\_RE\_KJQF\_fleet.eml

[Open the file](inputs/Larkfield_parts_quote_RE_KJQF_fleet.eml) · email, 2 KB

```
From: Donald Graham <dgraham@larkfieldavionics.com>
To: Leticia Turner <lturner@uwharrieairmed.com>
Cc: Henry Garza <hgarza@uwharrieairmed.com>
Date: Tue, 18 Aug 2026 16:22:41 -0500
Subject: RE: KJQF fleet - exchange units

Leticia,

Exchange pricing, stock on the shelf today, ships same day if I have a PO by noon
Central Thursday:

  ADC, P/N LA-2210-1          5 ea  @ $21,650     $108,250
  AHRS, P/N LA-2240-2         8 ea  @ $17,900     $143,200
  Pitch servo, P/N LA-2275-1  1 ea  @  $9,480       $9,480
                                        Total    $260,930
  AP gain file 3.2                      no charge

Restock is 20% once the box is opened. No-fault-found units come back with a
$1,150 bench fee each.

On Henry's questions:

1. ADC. If it reads 130+ low against a calibrated test set I can't argue with
that. Send it in. Odd to see it on four ships, I will say.

2. AHRS. You have some serials inside our Service Advisory 2207 (S/N 2210
through 2268). Those can take up to 4 minutes to align after a cold-soaked
start. Once the flag clears the heading is good. We have not seen wander in
flight from it, but I'd rather swap than argue.

3. Gain file 3.2 takes about 30% out of the altitude loop. A couple of
operators like it for ride comfort.

4. Drawing. Rev B is current. The change on sheet 14 was a drafting cleanup,
we took out two lines that looked like duplicates of the ADC1 jumpers. N438
was the first kit and was wired to Rev A. Nine kits have gone out on Rev B,
three of them yours.

Donald Graham
Product Support, Larkfield Avionics
Olathe, KS   913-555-0148


On Tue, Aug 18, 2026 at 9:05 AM Henry Garza <hgarza@uwharrieairmed.com> wrote:
> Don, need exchange price on ADCs (5), AHRS (8), pitch servo (1).
> ADC1 reads low on the test set on every ship I have, ADC2 also on 438.
> It's fine static, only goes off when I put airspeed on it. 438 porpoises
> in altitude hold above 200. Two ships have left heading wander.
> Also did anything change on sheet 14 between A and B? 438 has two
> jumpers the others don't.
> Henry
```

## N417UM\_FTR\_20260812.csv

[Open the file](inputs/N417UM_FTR_20260812.csv) · CSV table, 442 KB

| # N417UM  FTR-9 S/N 0417  flight 2026-08-12  1 Hz extract  (channel list: FTR\_channel\_notes.txt) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTC | ALT1\_FT | IAS1\_KT | ALT2\_FT | IAS2\_KT | TAS1\_KT | SAT\_C | HDG1\_MAG | HDG2\_MAG | PITCH\_DEG | ROLL\_DEG | AP\_LAT | AP\_VERT | AP\_ADC\_SEL | SEL\_ALT | SEL\_HDG\_CRS |
| 14:05:50 | 3678 | 160.2 | 3708 | 161.9 | 172.3 | 19.7 | 200.1 | 198.5 | 10.0 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:05:51 | 3710 | 159.4 | 3740 | 161.9 | 172.9 | 19.8 | 200.1 | 198.6 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:05:52 | 3743 | 159.8 | 3775 | 161.8 | 172.4 | 19.4 | 199.8 | 198.8 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:05:53 | 3779 | 160.0 | 3811 | 162.2 | 172.1 | 19.3 | 199.9 | 198.5 | 9.9 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 14:05:54 | 3812 | 159.9 | 3844 | 161.9 | 172.6 | 19.3 | 200.0 | 198.4 | 9.9 | -0.4 | HDG | VS | 1 | 8000 | 200 |
| 14:05:55 | 3845 | 160.0 | 3876 | 161.7 | 173.2 | 19.5 | 200.2 | 198.6 | 10.0 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:05:56 | 3877 | 160.7 | 3912 | 162.0 | 172.5 | 19.4 | 200.1 | 198.5 | 10.0 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:05:57 | 3912 | 159.7 | 3945 | 161.5 | 172.9 | 19.3 | 199.9 | 198.4 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:05:58 | 3947 | 160.1 | 3981 | 162.2 | 173.0 | 19.2 | 199.9 | 198.6 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:05:59 | 3982 | 159.8 | 4016 | 162.3 | 172.9 | 18.8 | 199.8 | 198.5 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:00 | 4014 | 159.8 | 4050 | 161.6 | 173.3 | 19.0 | 200.2 | 198.5 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:01 | 4052 | 160.0 | 4086 | 162.0 | 173.4 | 18.9 | 199.9 | 198.3 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:02 | 4089 | 159.9 | 4120 | 162.9 | 173.3 | 19.0 | 199.9 | 198.6 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:03 | 4121 | 160.5 | 4156 | 161.5 | 172.9 | 19.1 | 200.0 | 198.4 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:04 | 4156 | 159.6 | 4190 | 161.7 | 173.9 | 18.6 | 200.0 | 198.5 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:05 | 4191 | 159.3 | 4225 | 162.1 | 173.8 | 18.8 | 200.2 | 198.5 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:06 | 4222 | 159.8 | 4258 | 162.0 | 173.9 | 18.5 | 199.9 | 198.6 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:07 | 4258 | 160.4 | 4291 | 161.6 | 174.3 | 18.6 | 200.2 | 198.7 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:08 | 4292 | 160.3 | 4325 | 162.5 | 174.7 | 18.5 | 200.0 | 198.5 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:09 | 4325 | 159.7 | 4360 | 162.1 | 173.4 | 18.5 | 200.0 | 198.6 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:10 | 4358 | 160.1 | 4393 | 162.4 | 173.6 | 18.4 | 200.2 | 198.5 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:11 | 4394 | 159.8 | 4425 | 161.9 | 175.4 | 18.2 | 199.9 | 198.3 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:12 | 4426 | 159.6 | 4457 | 161.6 | 174.4 | 18.1 | 200.0 | 198.5 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:13 | 4461 | 160.0 | 4491 | 162.4 | 174.2 | 18.2 | 200.1 | 198.5 | 9.8 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:14 | 4492 | 160.1 | 4526 | 161.7 | 174.3 | 18.0 | 199.9 | 198.4 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:15 | 4528 | 159.9 | 4560 | 162.5 | 173.8 | 18.1 | 200.1 | 198.6 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:16 | 4562 | 159.9 | 4595 | 161.9 | 174.7 | 17.8 | 200.1 | 198.4 | 9.9 | 0.4 | HDG | VS | 1 | 8000 | 200 |
| 14:06:17 | 4595 | 160.0 | 4627 | 162.6 | 175.2 | 17.8 | 200.0 | 198.8 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:18 | 4631 | 160.3 | 4664 | 162.0 | 174.7 | 17.7 | 200.0 | 198.6 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:19 | 4662 | 159.9 | 4696 | 162.0 | 174.6 | 17.7 | 199.8 | 198.6 | 9.9 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 14:06:20 | 4695 | 160.0 | 4729 | 162.5 | 174.6 | 17.6 | 199.9 | 198.7 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:21 | 4728 | 160.4 | 4760 | 162.2 | 174.4 | 17.7 | 200.0 | 198.7 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:22 | 4759 | 161.1 | 4792 | 162.6 | 175.1 | 17.5 | 199.9 | 198.4 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:23 | 4792 | 160.2 | 4825 | 162.4 | 175.2 | 17.2 | 200.0 | 198.6 | 9.7 | 0.4 | HDG | VS | 1 | 8000 | 200 |
| 14:06:24 | 4827 | 160.1 | 4858 | 161.5 | 175.5 | 17.2 | 199.9 | 198.5 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:25 | 4858 | 160.3 | 4891 | 161.9 | 176.2 | 17.1 | 200.2 | 198.5 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:26 | 4887 | 159.0 | 4922 | 161.7 | 175.6 | 17.5 | 200.1 | 198.5 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:27 | 4921 | 159.9 | 4955 | 162.3 | 175.7 | 17.2 | 199.9 | 198.4 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:28 | 4952 | 160.0 | 4987 | 162.1 | 176.1 | 17.3 | 200.1 | 198.3 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:29 | 4983 | 159.5 | 5022 | 162.2 | 175.4 | 17.0 | 200.2 | 198.5 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:30 | 5019 | 159.7 | 5054 | 161.9 | 175.6 | 17.1 | 199.8 | 198.6 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:31 | 5052 | 160.2 | 5085 | 162.1 | 176.1 | 17.1 | 200.0 | 198.4 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:32 | 5084 | 160.4 | 5119 | 162.3 | 175.7 | 16.9 | 200.1 | 198.5 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:33 | 5119 | 159.9 | 5150 | 162.2 | 175.3 | 17.1 | 200.0 | 198.3 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:34 | 5148 | 159.8 | 5185 | 162.4 | 175.7 | 16.6 | 200.0 | 198.3 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:35 | 5182 | 160.6 | 5219 | 161.7 | 175.4 | 16.9 | 200.0 | 198.4 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:36 | 5215 | 160.5 | 5250 | 162.2 | 175.9 | 16.7 | 200.0 | 198.7 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:37 | 5247 | 160.0 | 5280 | 162.7 | 177.1 | 16.5 | 199.9 | 198.7 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:38 | 5281 | 159.4 | 5315 | 162.1 | 176.5 | 16.4 | 199.9 | 198.6 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:39 | 5314 | 159.4 | 5349 | 161.6 | 176.7 | 16.7 | 199.9 | 198.5 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:40 | 5348 | 160.2 | 5385 | 161.6 | 177.1 | 16.1 | 200.0 | 198.5 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 14:06:41 | 5383 | 160.3 | 5421 | 162.1 | 176.8 | 16.2 | 200.2 | 198.6 | 9.8 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 14:06:42 | 5420 | 160.4 | 5454 | 162.0 | 176.6 | 16.6 | 200.0 | 198.7 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:43 | 5453 | 160.0 | 5490 | 161.2 | 176.4 | 16.3 | 200.0 | 198.4 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:44 | 5487 | 160.1 | 5523 | 162.3 | 176.8 | 16.2 | 200.0 | 198.7 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:45 | 5522 | 160.5 | 5556 | 162.9 | 177.0 | 16.0 | 200.2 | 198.5 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 14:06:46 | 5557 | 159.9 | 5592 | 162.8 | 178.0 | 15.8 | 199.7 | 198.4 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 14:06:47 | 5592 | 159.7 | 5627 | 162.4 | 177.2 | 16.1 | 200.0 | 198.4 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |

… (3,444 more rows and more columns in the original file)

## N422UM\_FTR\_20260813.csv

[Open the file](inputs/N422UM_FTR_20260813.csv) · CSV table, 446 KB

| # N422UM  FTR-9 S/N 0417  flight 2026-08-13  1 Hz extract  (channel list: FTR\_channel\_notes.txt) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTC | ALT1\_FT | IAS1\_KT | ALT2\_FT | IAS2\_KT | TAS1\_KT | SAT\_C | HDG1\_MAG | HDG2\_MAG | PITCH\_DEG | ROLL\_DEG | AP\_LAT | AP\_VERT | AP\_ADC\_SEL | SEL\_ALT | SEL\_HDG\_CRS |
| 12:59:00 | 3665 | 159.1 | 3699 | 161.8 | 172.6 | 19.8 | 199.8 | 200.9 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:01 | 3696 | 160.0 | 3729 | 162.0 | 172.7 | 19.8 | 200.0 | 200.8 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:02 | 3731 | 159.4 | 3762 | 161.7 | 172.6 | 19.5 | 199.8 | 200.8 | 9.9 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:03 | 3762 | 159.3 | 3796 | 162.0 | 172.7 | 19.4 | 200.0 | 200.8 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:04 | 3797 | 159.7 | 3828 | 162.4 | 172.7 | 19.2 | 199.9 | 200.8 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:05 | 3829 | 159.8 | 3862 | 162.6 | 172.7 | 19.6 | 200.2 | 201.0 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:06 | 3861 | 160.0 | 3894 | 162.2 | 173.0 | 19.3 | 200.1 | 200.9 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:07 | 3892 | 160.4 | 3926 | 161.8 | 172.4 | 19.3 | 199.8 | 200.9 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:08 | 3926 | 160.1 | 3959 | 162.2 | 172.9 | 19.4 | 200.0 | 201.1 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:09 | 3961 | 160.3 | 3988 | 161.7 | 173.3 | 19.1 | 199.8 | 201.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:10 | 3993 | 159.9 | 4024 | 162.2 | 173.1 | 19.2 | 200.2 | 200.9 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:11 | 4022 | 160.2 | 4057 | 161.9 | 173.8 | 18.9 | 199.9 | 201.1 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:12 | 4056 | 159.7 | 4089 | 161.3 | 174.1 | 18.8 | 199.9 | 201.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:13 | 4090 | 159.9 | 4121 | 162.2 | 172.8 | 18.8 | 199.9 | 201.0 | 10.0 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:14 | 4122 | 160.0 | 4155 | 162.2 | 173.4 | 18.8 | 200.0 | 200.8 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:15 | 4155 | 160.0 | 4187 | 162.5 | 174.3 | 18.6 | 199.9 | 200.9 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:16 | 4186 | 159.8 | 4219 | 162.2 | 173.6 | 18.5 | 200.0 | 201.0 | 10.0 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:17 | 4217 | 160.3 | 4253 | 161.9 | 173.8 | 18.8 | 199.9 | 201.0 | 9.9 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:18 | 4249 | 160.1 | 4285 | 162.2 | 174.0 | 18.5 | 199.9 | 200.9 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:19 | 4281 | 159.7 | 4315 | 161.8 | 173.8 | 18.8 | 199.8 | 201.0 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:20 | 4314 | 160.3 | 4347 | 161.8 | 174.4 | 18.5 | 200.2 | 200.8 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:21 | 4346 | 159.5 | 4376 | 162.2 | 174.2 | 18.2 | 200.2 | 201.0 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:22 | 4377 | 159.4 | 4413 | 161.9 | 174.3 | 18.4 | 200.2 | 200.8 | 9.9 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:23 | 4412 | 160.0 | 4447 | 162.5 | 173.8 | 18.0 | 200.1 | 201.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:24 | 4444 | 160.5 | 4477 | 161.7 | 174.7 | 18.0 | 200.1 | 200.8 | 9.9 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:25 | 4474 | 159.3 | 4508 | 162.0 | 174.6 | 18.2 | 200.0 | 201.2 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:26 | 4507 | 160.7 | 4541 | 162.2 | 174.4 | 18.1 | 200.0 | 200.7 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:27 | 4540 | 160.1 | 4572 | 161.6 | 174.4 | 17.9 | 199.8 | 200.8 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:28 | 4571 | 159.7 | 4601 | 162.0 | 174.8 | 18.0 | 200.0 | 200.9 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:29 | 4602 | 159.2 | 4638 | 161.9 | 174.7 | 17.8 | 199.9 | 200.9 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:30 | 4633 | 160.3 | 4668 | 162.1 | 175.3 | 17.8 | 200.0 | 201.0 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:31 | 4668 | 160.1 | 4697 | 162.4 | 174.9 | 17.5 | 199.8 | 200.9 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:32 | 4698 | 159.8 | 4734 | 162.0 | 175.3 | 17.5 | 199.9 | 201.1 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:33 | 4731 | 159.2 | 4763 | 162.0 | 174.8 | 17.8 | 199.9 | 200.8 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:34 | 4767 | 159.8 | 4799 | 161.8 | 174.5 | 17.7 | 200.1 | 200.7 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:35 | 4800 | 160.7 | 4834 | 162.1 | 175.4 | 17.7 | 200.0 | 201.0 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:36 | 4830 | 159.7 | 4868 | 161.4 | 176.0 | 17.5 | 199.7 | 200.8 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:37 | 4866 | 160.1 | 4900 | 161.6 | 175.0 | 17.2 | 200.0 | 200.8 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:38 | 4899 | 160.0 | 4931 | 161.9 | 175.0 | 17.1 | 200.1 | 200.9 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:39 | 4935 | 160.2 | 4967 | 161.5 | 174.9 | 17.1 | 200.1 | 200.8 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:40 | 4967 | 160.1 | 5001 | 162.1 | 175.7 | 17.1 | 199.8 | 201.1 | 9.8 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:41 | 5000 | 160.1 | 5034 | 162.2 | 176.7 | 17.0 | 200.0 | 201.0 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:42 | 5034 | 159.8 | 5067 | 161.7 | 175.3 | 17.2 | 200.0 | 200.8 | 9.8 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:43 | 5067 | 160.2 | 5100 | 162.3 | 176.2 | 16.8 | 200.1 | 201.1 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:44 | 5099 | 160.2 | 5135 | 161.9 | 175.9 | 16.8 | 200.0 | 201.0 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:45 | 5136 | 159.7 | 5169 | 161.7 | 176.1 | 17.0 | 200.0 | 200.9 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:46 | 5168 | 160.1 | 5203 | 162.0 | 176.8 | 16.6 | 199.9 | 201.0 | 9.8 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:47 | 5201 | 159.3 | 5236 | 162.1 | 177.0 | 16.8 | 199.9 | 200.7 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:48 | 5231 | 160.5 | 5267 | 162.5 | 177.0 | 16.6 | 200.3 | 200.9 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:49 | 5266 | 160.6 | 5299 | 162.1 | 176.4 | 16.7 | 200.1 | 200.8 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:50 | 5299 | 160.0 | 5332 | 162.0 | 176.4 | 16.7 | 199.8 | 200.7 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 12:59:51 | 5328 | 160.0 | 5366 | 162.3 | 176.2 | 16.4 | 200.0 | 200.9 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:52 | 5366 | 160.3 | 5399 | 162.0 | 177.2 | 16.1 | 200.2 | 201.1 | 9.8 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:53 | 5399 | 160.1 | 5433 | 161.8 | 176.9 | 16.0 | 200.0 | 200.9 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 12:59:54 | 5430 | 159.5 | 5465 | 162.5 | 176.8 | 16.3 | 199.9 | 200.8 | 9.8 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 12:59:55 | 5462 | 159.8 | 5496 | 162.3 | 177.4 | 16.1 | 200.0 | 200.9 | 9.8 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 12:59:56 | 5496 | 160.6 | 5532 | 161.6 | 177.3 | 16.0 | 200.1 | 201.1 | 9.8 | -0.4 | HDG | VS | 1 | 8000 | 200 |
| 12:59:57 | 5527 | 160.2 | 5561 | 162.0 | 177.1 | 16.2 | 200.0 | 200.9 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |

… (3,462 more rows and more columns in the original file)

## N431UM\_FTR\_20260814.csv

[Open the file](inputs/N431UM_FTR_20260814.csv) · CSV table, 443 KB

| # N431UM  FTR-9 S/N 0417  flight 2026-08-14  1 Hz extract  (channel list: FTR\_channel\_notes.txt) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTC | ALT1\_FT | IAS1\_KT | ALT2\_FT | IAS2\_KT | TAS1\_KT | SAT\_C | HDG1\_MAG | HDG2\_MAG | PITCH\_DEG | ROLL\_DEG | AP\_LAT | AP\_VERT | AP\_ADC\_SEL | SEL\_ALT | SEL\_HDG\_CRS |
| 15:20:35 | 3643 | 159.9 | 3675 | 162.0 | 172.1 | 19.7 | 200.0 | 200.1 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:36 | 3675 | 160.0 | 3708 | 162.2 | 172.9 | 19.9 | 199.9 | 200.1 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:37 | 3710 | 160.1 | 3742 | 162.3 | 172.8 | 19.7 | 200.2 | 200.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:38 | 3741 | 160.3 | 3775 | 161.8 | 172.0 | 19.6 | 199.9 | 200.0 | 10.0 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:39 | 3773 | 160.7 | 3805 | 162.0 | 172.4 | 19.5 | 199.9 | 200.0 | 10.0 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:20:40 | 3808 | 160.0 | 3840 | 162.1 | 172.5 | 19.4 | 200.2 | 199.9 | 10.0 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:41 | 3837 | 160.1 | 3871 | 162.4 | 172.8 | 19.6 | 199.9 | 200.1 | 10.1 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:42 | 3871 | 160.5 | 3902 | 162.1 | 172.7 | 19.6 | 200.1 | 200.2 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:43 | 3904 | 159.9 | 3938 | 162.2 | 173.1 | 19.7 | 200.0 | 200.2 | 10.1 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:44 | 3938 | 159.5 | 3969 | 162.3 | 172.9 | 19.2 | 199.9 | 199.9 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:45 | 3971 | 160.0 | 4000 | 161.6 | 173.0 | 19.2 | 200.0 | 200.1 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:46 | 4003 | 160.0 | 4034 | 162.0 | 172.9 | 19.1 | 200.1 | 200.0 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:47 | 4033 | 160.4 | 4066 | 161.9 | 173.1 | 18.8 | 199.9 | 200.1 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:48 | 4063 | 159.6 | 4094 | 161.4 | 173.1 | 18.9 | 199.9 | 200.1 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:49 | 4096 | 159.9 | 4130 | 162.4 | 173.5 | 18.9 | 200.1 | 200.1 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:50 | 4128 | 159.7 | 4160 | 161.8 | 173.3 | 18.6 | 200.1 | 200.3 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:51 | 4159 | 160.1 | 4194 | 161.9 | 173.6 | 18.6 | 200.1 | 200.0 | 10.0 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:20:52 | 4194 | 160.0 | 4227 | 162.8 | 173.5 | 18.7 | 200.1 | 200.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:53 | 4227 | 160.4 | 4261 | 161.3 | 174.5 | 18.7 | 200.1 | 200.2 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:54 | 4261 | 160.5 | 4293 | 162.3 | 173.8 | 18.7 | 199.9 | 200.0 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:20:55 | 4295 | 160.1 | 4329 | 161.7 | 174.0 | 18.5 | 200.1 | 199.9 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:56 | 4329 | 159.6 | 4361 | 162.0 | 173.9 | 18.4 | 200.1 | 200.2 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:57 | 4362 | 160.0 | 4395 | 162.2 | 174.1 | 18.4 | 200.1 | 200.3 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:20:58 | 4394 | 160.3 | 4428 | 162.2 | 173.3 | 18.3 | 199.9 | 200.1 | 10.0 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:20:59 | 4427 | 160.4 | 4462 | 162.2 | 174.2 | 18.3 | 200.0 | 200.1 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:00 | 4463 | 159.6 | 4495 | 162.1 | 174.7 | 18.1 | 200.0 | 199.9 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:01 | 4497 | 160.3 | 4532 | 162.5 | 174.3 | 18.3 | 200.1 | 200.0 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:02 | 4532 | 160.3 | 4568 | 161.5 | 174.8 | 17.8 | 200.0 | 200.1 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:03 | 4568 | 160.2 | 4601 | 162.0 | 175.2 | 18.1 | 199.9 | 199.8 | 9.9 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:21:04 | 4601 | 159.5 | 4634 | 162.3 | 174.1 | 18.2 | 200.2 | 199.9 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:05 | 4635 | 160.0 | 4670 | 161.9 | 174.7 | 17.8 | 199.9 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:06 | 4669 | 159.9 | 4703 | 162.2 | 174.9 | 17.7 | 199.9 | 200.1 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:07 | 4703 | 160.3 | 4740 | 162.3 | 175.5 | 17.3 | 199.8 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:08 | 4739 | 160.0 | 4773 | 161.5 | 175.3 | 17.5 | 199.9 | 200.2 | 9.8 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:21:09 | 4771 | 160.1 | 4809 | 162.1 | 175.4 | 17.6 | 199.9 | 200.2 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:10 | 4809 | 159.6 | 4842 | 162.3 | 175.3 | 17.4 | 200.0 | 200.3 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:11 | 4844 | 160.6 | 4877 | 162.8 | 175.6 | 17.4 | 200.1 | 200.0 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:12 | 4877 | 159.6 | 4911 | 162.1 | 176.1 | 17.4 | 200.0 | 200.1 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:13 | 4911 | 160.3 | 4945 | 162.2 | 175.7 | 17.0 | 199.9 | 200.2 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:14 | 4946 | 159.7 | 4980 | 161.4 | 175.9 | 17.4 | 199.9 | 200.2 | 9.8 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:21:15 | 4980 | 160.0 | 5013 | 162.4 | 175.8 | 17.2 | 199.8 | 200.1 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:16 | 5015 | 160.1 | 5048 | 161.6 | 175.7 | 16.8 | 200.1 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:17 | 5049 | 160.2 | 5081 | 162.0 | 175.5 | 16.9 | 200.1 | 199.9 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:18 | 5078 | 160.3 | 5116 | 162.2 | 175.2 | 17.0 | 199.8 | 200.0 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:19 | 5113 | 160.2 | 5147 | 162.1 | 175.8 | 16.7 | 200.0 | 199.9 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:20 | 5145 | 160.1 | 5181 | 161.8 | 176.3 | 16.8 | 200.0 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:21 | 5179 | 160.1 | 5215 | 161.1 | 175.3 | 16.4 | 199.9 | 200.0 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:22 | 5211 | 160.2 | 5247 | 162.3 | 176.3 | 16.8 | 200.1 | 200.0 | 9.8 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:23 | 5247 | 159.7 | 5279 | 161.5 | 177.2 | 16.3 | 200.1 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:24 | 5279 | 159.9 | 5313 | 162.5 | 176.5 | 16.3 | 199.9 | 200.2 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:25 | 5312 | 160.1 | 5345 | 161.9 | 177.0 | 16.3 | 200.1 | 200.0 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:26 | 5348 | 160.5 | 5379 | 161.9 | 176.6 | 16.4 | 199.9 | 200.0 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:27 | 5377 | 160.2 | 5414 | 161.7 | 176.8 | 16.2 | 200.2 | 200.1 | 9.8 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 15:21:28 | 5411 | 160.1 | 5447 | 162.2 | 177.2 | 16.4 | 199.9 | 200.0 | 9.7 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 15:21:29 | 5445 | 160.0 | 5483 | 161.9 | 176.7 | 16.2 | 200.0 | 200.1 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 15:21:30 | 5479 | 160.3 | 5511 | 161.8 | 177.3 | 16.0 | 200.1 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:31 | 5513 | 160.1 | 5547 | 161.9 | 176.8 | 15.6 | 200.0 | 200.0 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 15:21:32 | 5547 | 159.3 | 5581 | 162.1 | 177.3 | 15.8 | 200.2 | 200.0 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |

… (3,462 more rows and more columns in the original file)

## N438UM\_FTR\_20260811.csv

[Open the file](inputs/N438UM_FTR_20260811.csv) · CSV table, 443 KB

| # N438UM  FTR-9 S/N 0417  flight 2026-08-11  1 Hz extract  (channel list: FTR\_channel\_notes.txt) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTC | ALT1\_FT | IAS1\_KT | ALT2\_FT | IAS2\_KT | TAS1\_KT | SAT\_C | HDG1\_MAG | HDG2\_MAG | PITCH\_DEG | ROLL\_DEG | AP\_LAT | AP\_VERT | AP\_ADC\_SEL | SEL\_ALT | SEL\_HDG\_CRS |
| 13:42:30 | 3671 | 160.6 | 3670 | 160.1 | 172.7 | 19.8 | 200.0 | 201.4 | 10.1 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:31 | 3703 | 159.7 | 3703 | 159.6 | 172.5 | 19.9 | 199.9 | 201.4 | 10.1 | 0.4 | HDG | VS | 1 | 8000 | 200 |
| 13:42:32 | 3734 | 160.3 | 3736 | 160.3 | 171.9 | 19.6 | 199.9 | 201.5 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:33 | 3771 | 160.1 | 3769 | 160.2 | 172.3 | 19.6 | 199.8 | 201.3 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:34 | 3805 | 160.1 | 3804 | 160.0 | 172.4 | 19.6 | 200.1 | 201.4 | 10.0 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:42:35 | 3837 | 160.3 | 3839 | 160.2 | 172.8 | 19.4 | 199.9 | 201.4 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:42:36 | 3873 | 160.0 | 3871 | 159.8 | 172.5 | 19.2 | 199.9 | 201.4 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:37 | 3906 | 160.5 | 3908 | 160.6 | 173.1 | 19.3 | 200.1 | 201.2 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:38 | 3942 | 159.5 | 3942 | 160.2 | 173.4 | 19.4 | 200.0 | 201.3 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:39 | 3976 | 160.5 | 3977 | 159.9 | 173.2 | 19.1 | 200.1 | 201.7 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:40 | 4010 | 159.8 | 4010 | 159.9 | 173.1 | 19.1 | 199.8 | 201.4 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:41 | 4042 | 160.0 | 4043 | 159.9 | 172.9 | 19.0 | 200.0 | 201.6 | 10.0 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:42:42 | 4077 | 159.8 | 4076 | 160.5 | 173.3 | 18.8 | 199.9 | 201.4 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:42:43 | 4114 | 160.0 | 4111 | 159.8 | 173.6 | 18.8 | 200.1 | 201.5 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:44 | 4148 | 160.0 | 4146 | 159.7 | 173.9 | 18.8 | 200.1 | 201.5 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:45 | 4180 | 160.2 | 4181 | 160.0 | 173.5 | 18.7 | 200.0 | 201.5 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:46 | 4213 | 160.0 | 4215 | 159.6 | 174.3 | 18.5 | 200.1 | 201.4 | 10.0 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:47 | 4244 | 160.2 | 4249 | 159.8 | 173.7 | 18.5 | 200.0 | 201.4 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:48 | 4279 | 160.1 | 4280 | 159.9 | 173.7 | 18.1 | 200.2 | 201.5 | 10.0 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:42:49 | 4313 | 159.9 | 4313 | 159.6 | 173.6 | 18.6 | 200.0 | 201.5 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:42:50 | 4345 | 160.1 | 4346 | 160.0 | 173.9 | 18.4 | 200.0 | 201.2 | 10.0 | 0.4 | HDG | VS | 1 | 8000 | 200 |
| 13:42:51 | 4379 | 160.1 | 4380 | 159.5 | 173.7 | 18.4 | 200.0 | 201.4 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:52 | 4408 | 160.2 | 4410 | 160.1 | 174.4 | 18.3 | 199.9 | 201.3 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:53 | 4444 | 159.5 | 4444 | 159.6 | 173.7 | 18.1 | 200.0 | 201.4 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:54 | 4476 | 160.4 | 4476 | 160.1 | 174.4 | 18.0 | 200.2 | 201.2 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:42:55 | 4508 | 159.8 | 4508 | 159.0 | 174.6 | 18.0 | 200.0 | 201.6 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:56 | 4541 | 160.0 | 4543 | 160.4 | 175.0 | 18.1 | 200.0 | 201.4 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:42:57 | 4576 | 159.4 | 4575 | 159.3 | 175.6 | 18.0 | 199.9 | 201.4 | 9.9 | -0.4 | HDG | VS | 1 | 8000 | 200 |
| 13:42:58 | 4608 | 160.1 | 4607 | 160.7 | 174.3 | 17.9 | 199.8 | 201.4 | 9.8 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:42:59 | 4640 | 160.1 | 4641 | 160.2 | 174.5 | 17.7 | 200.1 | 201.5 | 9.8 | -0.3 | HDG | VS | 1 | 8000 | 200 |
| 13:43:00 | 4674 | 160.0 | 4676 | 160.2 | 175.3 | 17.6 | 199.7 | 201.5 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:01 | 4709 | 159.8 | 4710 | 159.9 | 174.5 | 17.7 | 199.9 | 201.3 | 9.9 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:43:02 | 4744 | 160.2 | 4744 | 160.0 | 175.6 | 17.9 | 200.0 | 201.6 | 10.0 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:03 | 4777 | 160.7 | 4777 | 160.7 | 175.4 | 17.3 | 200.0 | 201.4 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:04 | 4813 | 160.5 | 4811 | 160.0 | 175.9 | 17.3 | 200.0 | 201.5 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:05 | 4845 | 159.9 | 4845 | 159.6 | 175.8 | 17.4 | 199.9 | 201.4 | 9.9 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:43:06 | 4879 | 159.9 | 4881 | 160.1 | 175.1 | 17.2 | 200.0 | 201.4 | 9.9 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:43:07 | 4914 | 160.4 | 4914 | 160.6 | 176.1 | 17.1 | 200.1 | 201.4 | 9.8 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:08 | 4948 | 160.1 | 4949 | 160.0 | 175.2 | 17.1 | 199.8 | 201.3 | 9.8 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:43:09 | 4982 | 160.1 | 4983 | 160.5 | 175.6 | 17.3 | 200.0 | 201.5 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:10 | 5018 | 160.0 | 5017 | 160.4 | 174.9 | 17.2 | 200.1 | 201.4 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:11 | 5052 | 160.3 | 5052 | 159.8 | 176.5 | 17.1 | 200.1 | 201.3 | 9.8 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:43:12 | 5085 | 159.4 | 5084 | 160.0 | 176.0 | 16.8 | 200.1 | 201.5 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:13 | 5120 | 160.3 | 5121 | 159.3 | 175.8 | 17.1 | 199.9 | 201.3 | 9.9 | -0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:43:14 | 5154 | 160.0 | 5154 | 160.1 | 176.3 | 16.8 | 200.1 | 201.4 | 9.9 | 0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:15 | 5188 | 159.7 | 5190 | 160.4 | 176.0 | 16.7 | 200.1 | 201.4 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:16 | 5221 | 159.9 | 5218 | 159.7 | 176.9 | 16.9 | 199.8 | 201.5 | 9.8 | 0.0 | HDG | VS | 1 | 8000 | 200 |
| 13:43:17 | 5253 | 159.4 | 5254 | 160.2 | 176.1 | 16.7 | 200.2 | 201.3 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:18 | 5286 | 160.0 | 5287 | 159.9 | 177.0 | 16.5 | 200.1 | 201.3 | 9.7 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:19 | 5319 | 159.6 | 5321 | 160.3 | 176.8 | 16.6 | 200.0 | 201.3 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:20 | 5356 | 160.4 | 5356 | 159.6 | 176.5 | 16.5 | 200.1 | 201.5 | 9.7 | 0.4 | HDG | VS | 1 | 8000 | 200 |
| 13:43:21 | 5391 | 160.1 | 5389 | 159.9 | 176.6 | 16.6 | 199.8 | 201.3 | 9.7 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:22 | 5424 | 159.9 | 5426 | 159.9 | 177.1 | 16.3 | 200.0 | 201.4 | 9.7 | 0.3 | HDG | VS | 1 | 8000 | 200 |
| 13:43:23 | 5458 | 159.9 | 5458 | 159.9 | 177.5 | 16.2 | 200.1 | 201.3 | 9.8 | -0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:43:24 | 5491 | 160.1 | 5493 | 159.7 | 177.4 | 16.0 | 199.9 | 201.1 | 9.9 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:25 | 5525 | 160.6 | 5526 | 159.8 | 177.4 | 16.0 | 200.1 | 201.3 | 9.7 | 0.2 | HDG | VS | 1 | 8000 | 200 |
| 13:43:26 | 5559 | 160.3 | 5559 | 160.4 | 177.6 | 15.8 | 200.2 | 201.5 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |
| 13:43:27 | 5593 | 160.7 | 5592 | 160.1 | 177.4 | 15.9 | 200.1 | 201.4 | 9.8 | -0.1 | HDG | VS | 1 | 8000 | 200 |

… (3,462 more rows and more columns in the original file)

## PPK\_reference\_trajectories.csv

[Open the file](inputs/PPK_reference_trajectories.csv) · CSV table, 955 KB

| % program   : PPK post-processed | fwd/back combined | L1/L2 fixed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| % base      : KJQF monument  WGS84 |   |   |   |   |   |   |   |   |   |
| % lat/lon/height : WGS84 | ellipsoidal height (m) |   |   |   |   |   |   |   |   |
| % velocity  : true N / E / up (m/s) |   |   |   |   |   |   |   |   |   |
| % time      : GPST (week | seconds of week) |   |   |   |   |   |   |   |   |
| % Q         : 1=fix 2=float |   |   |   |   |   |   |   |   |   |
| TAIL | GPS\_WEEK | GPS\_SOW | LAT\_DEG | LON\_DEG | H\_ELL\_M | VN\_MPS | VE\_MPS | VU\_MPS | Q |
| N438UM | 2431 | 222168 | 35.315136 | -80.693513 | 1169.66 | -82.45 | -15.69 | 10.26 | 1 |
| N438UM | 2431 | 222169 | 35.314393 | -80.693686 | 1180.30 | -82.65 | -15.67 | 10.22 | 1 |
| N438UM | 2431 | 222170 | 35.313649 | -80.693858 | 1190.99 | -82.69 | -15.64 | 10.35 | 1 |
| N438UM | 2431 | 222171 | 35.312904 | -80.694030 | 1201.85 | -82.69 | -15.56 | 10.38 | 1 |
| N438UM | 2431 | 222172 | 35.312160 | -80.694200 | 1212.60 | -82.69 | -15.47 | 10.26 | 1 |
| N438UM | 2431 | 222173 | 35.311417 | -80.694371 | 1223.38 | -82.45 | -15.45 | 10.41 | 1 |
| N438UM | 2431 | 222174 | 35.310675 | -80.694542 | 1234.32 | -82.55 | -15.56 | 10.52 | 1 |
| N438UM | 2431 | 222175 | 35.309932 | -80.694714 | 1245.31 | -82.53 | -15.57 | 10.53 | 1 |
| N438UM | 2431 | 222176 | 35.309189 | -80.694886 | 1256.35 | -82.51 | -15.60 | 10.63 | 1 |
| N438UM | 2431 | 222177 | 35.308447 | -80.695057 | 1267.27 | -82.41 | -15.57 | 10.33 | 1 |
| N438UM | 2431 | 222178 | 35.307705 | -80.695229 | 1277.96 | -82.46 | -15.57 | 10.36 | 1 |
| N438UM | 2431 | 222179 | 35.306963 | -80.695402 | 1288.76 | -82.47 | -15.73 | 10.21 | 1 |
| N438UM | 2431 | 222180 | 35.306220 | -80.695576 | 1299.43 | -82.55 | -15.76 | 10.18 | 1 |
| N438UM | 2431 | 222181 | 35.305478 | -80.695751 | 1310.31 | -82.39 | -15.80 | 10.54 | 1 |
| N438UM | 2431 | 222182 | 35.304736 | -80.695926 | 1321.24 | -82.53 | -15.84 | 10.53 | 1 |
| N438UM | 2431 | 222183 | 35.303993 | -80.696101 | 1332.07 | -82.41 | -15.84 | 10.40 | 1 |
| N438UM | 2431 | 222184 | 35.303251 | -80.696276 | 1342.87 | -82.51 | -16.02 | 10.16 | 1 |
| N438UM | 2431 | 222185 | 35.302508 | -80.696453 | 1353.44 | -82.55 | -16.01 | 10.00 | 1 |
| N438UM | 2431 | 222186 | 35.301766 | -80.696630 | 1364.38 | -82.45 | -16.06 | 9.92 | 2 |
| N438UM | 2431 | 222187 | 35.301024 | -80.696807 | 1374.32 | -82.44 | -16.00 | 10.04 | 1 |
| N438UM | 2431 | 222188 | 35.300283 | -80.696981 | 1384.84 | -82.30 | -15.69 | 10.03 | 1 |
| N438UM | 2431 | 222189 | 35.299542 | -80.697155 | 1395.17 | -82.27 | -15.86 | 9.83 | 1 |
| N438UM | 2431 | 222190 | 35.298802 | -80.697329 | 1405.55 | -82.36 | -15.72 | 9.97 | 1 |
| N438UM | 2431 | 222191 | 35.298060 | -80.697502 | 1416.01 | -82.53 | -15.75 | 10.00 | 1 |
| N438UM | 2431 | 222192 | 35.297317 | -80.697676 | 1426.40 | -82.46 | -15.82 | 9.98 | 1 |
| N438UM | 2431 | 222193 | 35.296575 | -80.697851 | 1436.74 | -82.42 | -15.76 | 9.74 | 1 |
| N438UM | 2431 | 222194 | 35.295832 | -80.698024 | 1447.05 | -82.53 | -15.63 | 10.02 | 1 |
| N438UM | 2431 | 222195 | 35.295089 | -80.698196 | 1457.45 | -82.62 | -15.61 | 10.07 | 1 |
| N438UM | 2431 | 222196 | 35.294346 | -80.698369 | 1467.97 | -82.55 | -15.72 | 10.05 | 1 |
| N438UM | 2431 | 222197 | 35.293602 | -80.698543 | 1478.61 | -82.77 | -15.76 | 10.20 | 1 |
| N438UM | 2431 | 222198 | 35.292856 | -80.698716 | 1489.38 | -82.99 | -15.74 | 10.47 | 1 |
| N438UM | 2431 | 222199 | 35.292109 | -80.698890 | 1500.38 | -83.03 | -15.89 | 10.58 | 1 |
| N438UM | 2431 | 222200 | 35.291362 | -80.699065 | 1511.31 | -82.98 | -15.87 | 10.49 | 1 |
| N438UM | 2431 | 222201 | 35.290615 | -80.699241 | 1522.22 | -82.90 | -15.97 | 10.45 | 1 |
| N438UM | 2431 | 222202 | 35.289869 | -80.699417 | 1532.98 | -83.05 | -16.09 | 10.31 | 1 |
| N438UM | 2431 | 222203 | 35.289121 | -80.699594 | 1543.89 | -83.10 | -15.95 | 10.40 | 1 |
| N438UM | 2431 | 222204 | 35.288374 | -80.699770 | 1554.84 | -83.03 | -15.91 | 10.44 | 1 |
| N438UM | 2431 | 222205 | 35.287627 | -80.699945 | 1565.71 | -83.06 | -15.91 | 10.40 | 1 |
| N438UM | 2431 | 222206 | 35.286879 | -80.700121 | 1576.63 | -83.08 | -15.96 | 10.33 | 1 |
| N438UM | 2431 | 222207 | 35.286131 | -80.700297 | 1587.44 | -83.06 | -15.85 | 10.40 | 1 |
| N438UM | 2431 | 222208 | 35.285382 | -80.700472 | 1598.34 | -83.37 | -15.92 | 10.46 | 1 |
| N438UM | 2431 | 222209 | 35.284632 | -80.700647 | 1609.34 | -83.29 | -15.87 | 10.54 | 1 |
| N438UM | 2431 | 222210 | 35.283884 | -80.700821 | 1620.42 | -83.08 | -15.84 | 10.41 | 1 |
| N438UM | 2431 | 222211 | 35.283135 | -80.700996 | 1631.21 | -83.25 | -15.80 | 10.36 | 1 |
| N438UM | 2431 | 222212 | 35.282387 | -80.701169 | 1641.99 | -83.33 | -15.64 | 10.21 | 1 |
| N438UM | 2431 | 222213 | 35.281636 | -80.701342 | 1652.54 | -83.31 | -15.62 | 10.03 | 1 |
| N438UM | 2431 | 222214 | 35.280887 | -80.701515 | 1663.12 | -83.43 | -15.78 | 10.27 | 1 |
| N438UM | 2431 | 222215 | 35.280135 | -80.701688 | 1673.74 | -83.55 | -15.71 | 10.10 | 1 |
| N438UM | 2431 | 222216 | 35.279383 | -80.701861 | 1684.44 | -83.55 | -15.66 | 10.23 | 1 |
| N438UM | 2431 | 222217 | 35.278631 | -80.702034 | 1695.20 | -83.49 | -15.74 | 10.43 | 1 |
| N438UM | 2431 | 222218 | 35.277880 | -80.702206 | 1706.00 | -83.48 | -15.52 | 10.23 | 1 |
| N438UM | 2431 | 222219 | 35.277130 | -80.702377 | 1716.69 | -83.40 | -15.41 | 10.44 | 1 |
| N438UM | 2431 | 222220 | 35.276380 | -80.702547 | 1727.54 | -83.40 | -15.42 | 10.42 | 1 |

… (14,027 more rows in the original file)

## Post\_install\_ground\_checks.xlsx

[Open the file](inputs/Post_install_ground_checks.xlsx) · Excel workbook, 14 KB

**Sheet: LRU &amp; config**

| LRU serials and kit drawing status |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Uwharrie Air Medical - KJQF hangar 4 |   |   |   |   |   |   |   |   |   |
| Compiled H. Garza, rev 8/17/2026 |   |   |   |   |   |   |   |   |   |
| Tail | A/C S/N | Kit installed | Wiring built to | ADC1 S/N | ADC2 S/N | AHRS1 S/N | AHRS2 S/N | Pitch servo S/N | Cabin fit |
| N417UM | BB-1612 | 6/19/2026 | Rev B | 4471 | 4468 | 2231 | 2240 | 0932 | Med rack, 1 stretcher |
| N422UM | BB-1655 | 7/8/2026 | Rev B | 4480 | 4483 | 2252 | 2249 | 0941 | Med rack, 1 stretcher |
| N431UM | BB-1701 | 7/24/2026 | Rev B | 4492 | 4490 | 2266 | 2271 | 0950 | Med rack, 2 stretcher |
| N438UM | BB-1538 | 4/17/2026 | Rev A | 4409 | 4412 | 2187 | 2190 | 0907 | Team/organ transport, 8 seats. No med rack (provisions capped) |

**Sheet: Static leak**

| Static system leak check after kit install |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Test set DPS-450 S/N 1120, cal due 1/2027. |   |   |   |   |   |   |   |   |
| Pulled to 1,000 ft above field, valved off, timed 1 min. Both static lines were opened for the ADC tees. |   |   |   |   |   |   |   |   |
| Tail | System | Date | Start, ft (field) | Pulled to, ft | Loss in 1 min, ft | Limit, ft | Result | By |
| N417UM | Static side 1 | 6/22/2026 | 705 | 1705 | 10 | 100 | PASS | HG |
| N417UM | Static side 2 | 6/22/2026 | 705 | 1705 | 10 | 100 | PASS | HG |
| N422UM | Static side 1 | 7/10/2026 | 705 | 1705 | 5 | 100 | PASS | HG |
| N422UM | Static side 2 | 7/10/2026 | 705 | 1705 | 10 | 100 | PASS | HG |
| N431UM | Static side 1 | 7/27/2026 | 705 | 1705 | 10 | 100 | PASS | HG |
| N431UM | Static side 2 | 7/27/2026 | 705 | 1705 | 70 | 100 | PASS | HG |
| N438UM | Static side 1 | 4/21/2026 | 705 | 1705 | 5 | 100 | PASS | HG |
| N438UM | Static side 2 | 4/21/2026 | 705 | 1705 | 5 | 100 | PASS | HG |

**Sheet: ADC test set**

| ADC check with pitot-static test set |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Limits used: +/-50 ft, +/-2 kt. Done at aircraft, hoses on pitot heads and static ports, 29.92 set. Cabin door open. |   |   |   |   |   |   |   |   |   |
| N417 8/17: swapped ADC1 and ADC2 between racks, same result - left side still reads low. Figured both boxes bad? |   |   |   |   |   |   |   |   |   |
| Tail | Set altitude, ft | Set airspeed, kt | ADC1 alt, ft | ADC1 alt err, ft | ADC1 IAS err, kt | ADC2 alt, ft | ADC2 alt err, ft | ADC2 IAS err, kt | Remark |
| N417UM | 1000 | static only | 997 | -3 |   | 1001 | 1 |   | ok |
| N417UM | 10000 | static only | 9998 | -2 |   | 10001 | 1 |   | ok |
| N417UM | 20000 | static only | 20002 | 2 |   | 19995 | -5 |   | ok |
| N417UM | 28000 | static only | 27994 | -6 |   | 28004 | 4 |   | ok |
| N417UM | 10000 | 200 | 9917 | -83 | -3.4 | 10006 | 6 | 0 | ADC1 OUT, reads low |
| N417UM | 24000 | 190 | 23868 | -132 | -3.7 | 24002 | 2 | -0.2 | ADC1 OUT, reads low |
| N417UM | 24000 | 205 | 23836 | -164 | -3.9 | 24000 | 0 | 0.1 | ADC1 OUT, reads low |
| N422UM | 1000 | static only | 1002 | 2 |   | 995 | -5 |   | ok |
| N422UM | 10000 | static only | 10003 | 3 |   | 10001 | 1 |   | ok |
| N422UM | 20000 | static only | 19998 | -2 |   | 19994 | -6 |   | ok |
| N422UM | 28000 | static only | 28004 | 4 |   | 28000 | 0 |   | ok |
| N422UM | 10000 | 200 | 9922 | -78 | -3 | 10003 | 3 | 0.3 | ADC1 OUT, reads low |
| N422UM | 24000 | 190 | 23863 | -137 | -3.5 | 23999 | -1 | 0.3 | ADC1 OUT, reads low |
| N422UM | 24000 | 205 | 23839 | -161 | -4.3 | 23996 | -4 | -0.2 | ADC1 OUT, reads low |
| N431UM | 1000 | static only | 1006 | 6 |   | 999 | -1 |   | ok |
| N431UM | 10000 | static only | 10002 | 2 |   | 9998 | -2 |   | ok |
| N431UM | 20000 | static only | 20000 | 0 |   | 19999 | -1 |   | ok |
| N431UM | 28000 | static only | 27998 | -2 |   | 28001 | 1 |   | ok |
| N431UM | 10000 | 200 | 9920 | -80 | -3 | 10002 | 2 | 0.3 | ADC1 OUT, reads low |
| N431UM | 24000 | 190 | 23869 | -131 | -3.3 | 24002 | 2 | -0.2 | ADC1 OUT, reads low |
| N431UM | 24000 | 205 | 23839 | -161 | -3.8 | 24005 | 5 | 0 | ADC1 OUT, reads low |
| N438UM | 1000 | static only | 1003 | 3 |   | 997 | -3 |   | ok |
| N438UM | 10000 | static only | 10004 | 4 |   | 10001 | 1 |   | ok |
| N438UM | 20000 | static only | 19997 | -3 |   | 19995 | -5 |   | ok |
| N438UM | 28000 | static only | 28004 | 4 |   | 28006 | 6 |   | ok |
| N438UM | 10000 | 200 | 9914 | -86 | -3.1 | 9918 | -82 | -3.5 | ADC1 &amp; ADC2 OUT, reads low |
| N438UM | 24000 | 190 | 23862 | -138 | -3.5 | 23869 | -131 | -3.9 | ADC1 &amp; ADC2 OUT, reads low |
| N438UM | 24000 | 205 | 23836 | -164 | -4.4 | 23837 | -163 | -4.2 | ADC1 &amp; ADC2 OUT, reads low |

**Sheet: ADC strap ohms**

| ADC connector strap pins, ohms to ground (box off) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| OL = open. Checked 8/17/2026 against install manual 22-10-417 sht 14. |   |   |   |   |   |   |   |
| Tail | Position | Conn | Pin 31 | Pin 32 | Pin 33 | Pin 34 | Remark |
| N417UM | ADC1 | P1 | 0.4 | OL | 0.4 | OL | per dwg |
| N417UM | ADC2 | P2 | OL | OL | OL | OL | per dwg |
| N422UM | ADC1 | P1 | 0.3 | OL | 0.4 | OL | per dwg |
| N422UM | ADC2 | P2 | OL | OL | OL | OL | per dwg |
| N431UM | ADC1 | P1 | 0.2 | OL | 0.1 | OL | per dwg |
| N431UM | ADC2 | P2 | OL | OL | OL | OL | per dwg |
| N438UM | ADC1 | P1 | 0.3 | OL | 0.1 | OL | per dwg |
| N438UM | ADC2 | P2 | 0.2 | OL | 0.2 | OL | 2 jumpers fitted that are not on sht 14 Rev B |

**Sheet: Compass swing**

| Compass swing after install - error, deg (indicated minus rose) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| KJQF compass rose. Engines running, gens on line, avionics and exterior lights ON, cabin power OFF (interiors still out). Limit +/-2 deg. All PASS. |   |   |   |   |   |   |   |   |
| N417 6/24, N422 7/13, N431 7/29, N438 4/23 |   |   |   |   |   |   |   |   |
| Rose hdg | N417UM HDG1 | N417UM HDG2 | N422UM HDG1 | N422UM HDG2 | N431UM HDG1 | N431UM HDG2 | N438UM HDG1 | N438UM HDG2 |
| 0 | -0.1 | 0 | -0.3 | 0.7 | 0.8 | 0 | 0.1 | 0.1 |
| 30 | 0.2 | 0.2 | 0 | 0.3 | 0.7 | 0.3 | 0.4 | 0.3 |
| 60 | 0.5 | 0.2 | -0.1 | -0.1 | 0.5 | 0.5 | 0.4 | 0.3 |
| 90 | 0.8 | -0.1 | -0.2 | -0.3 | 0.1 | 0.6 | 0.4 | 0.7 |
| 120 | 1 | -0.4 | -0.2 | -0.4 | -0.3 | 0.6 | 0.3 | 1 |
| 150 | 0.8 | -0.7 | -0.5 | -0.5 | -0.2 | 0.5 | -0.1 | 1 |
| 180 | 0.6 | -0.9 | -0.7 | -0.3 | -0.1 | 0.4 | -0.5 | 0.8 |
| 210 | 0.5 | -1.1 | -1.1 | 0.1 | 0.2 | -0.1 | -0.7 | 0.7 |
| 240 | 0.2 | -0.9 | -0.9 | 0.3 | 0.4 | -0.3 | -0.7 | 0.5 |
| 270 | -0.3 | -0.8 | -0.9 | 0.6 | 0.8 | -0.4 | -0.9 | 0.2 |
| 300 | -0.2 | -0.4 | -0.6 | 0.8 | 0.8 | -0.6 | -0.5 | 0.1 |
| 330 | -0.3 | -0.1 | -0.5 | 0.8 | 1.1 | -0.5 | -0.5 | 0.2 |

**Sheet: Servo bridle**

| Pitch servo bridle cable tension and slip clutch |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tail | Date | Hangar temp, F | Tension, lb | Clutch breakout, in-lb | AP preflight ramp test | Result | By |
| N417UM | 6/23/2026 | 89 | 25 | 62 | smooth | OK | HG |
| N422UM | 7/9/2026 | 92 | 24 | 60 | smooth | OK | HG |
| N431UM | 7/28/2026 | 91 | 26 | 63 | smooth | OK | HG |
| N438UM | 4/20/2026 | 61 | 21 | 61 | smooth | OK | HG |
| N438UM | 8/7/2026 | 90 | 17 | 61 | smooth | OK, in the 15-25 range like the rest | HG (bridle re-clamped after elev cable change) |

**Sheet: Open items**

| Open items - H. Garza, 8/17/2026 |   |   |   |
|---|---|---|---|
| # | Tail | Item | Plan |
| 1 | All | ADC1 reads low on test set with airspeed applied | Exchange ADC1 on all four |
| 2 | N438UM | ADC2 reads low on test set too | Exchange ADC2 |
| 3 | N438UM | P2 pins 31 and 33 jumpered to ground. Not on sht 14 Rev B. Other three do not have them | Remove jumpers so ship matches current drawing |
| 4 | N417, N422 | ALT and IAS split L/R in cruise | Close when ADC1 exchanged. Copy N431 setup |
| 5 | N422, N431 | LH heading wanders | Exchange AHRS. Re-swing |
| 6 | N438UM | Porpoise in ALT hold up high | Exchange pitch servo, load gain file 3.2 |
| 7 | N431UM | None | Ready for line |
