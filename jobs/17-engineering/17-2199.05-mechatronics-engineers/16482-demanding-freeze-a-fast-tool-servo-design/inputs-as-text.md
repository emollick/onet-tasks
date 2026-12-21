# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BrandtLoomis\_VoiceCoil\_Q-26-0317.pdf

[Open the file](inputs/BrandtLoomis_VoiceCoil_Q-26-0317.pdf) · PDF, 3 KB

```
Brandt & Loomis Motion   Q-26-0317
Page 1
Brandt & Loomis Motion
King of Prussia, PA | Quotation support sheet Q-26-0317 | 3 March 2026
For: Wissahickon Surgical Optics, attn. Alice Myers. Application: fast tool servo, short stroke, 24 h duty
Thank you for the enquiry. Four units fit the 64 mm bore on your drawing. Lead time is 5 weeks for all four and they share
one bolt pattern. For continuous duty with several newtons of dynamic force our usual advice is the VCM-38. It has three
times the force constant of the VCM-19, runs cool and leaves room for growth. The moving-magnet units keep the coil in
the stator.
VCM-19
Type
Moving coil
Force constant at mid-stroke
3.6 N/A
Resistance at 25 °C
2.4 Ω
Inductance
0.8 mH
Moving mass
36 g
Total mass
118 g
Outside dia. × length
32 × 28 mm
Stroke
±1.5 mm
Continuous force [1]
4.0 N rms
Peak current, 2 s
5.0 A
Moving mass is coil and bobbin.
VCM-38
Type
Moving coil
Force constant at mid-stroke
11.2 N/A
Resistance at 25 °C
2.6 Ω
Inductance
1.6 mH
Moving mass
138 g
Total mass
512 g
Outside dia. × length
51 × 41 mm
Stroke
±1.5 mm
Continuous force [1]
17.0 N rms
Peak current, 2 s
8.0 A
Moving mass is coil and bobbin.
MMA-40
Type
Moving magnet
Force constant at mid-stroke
8.8 N/A
Resistance at 25 °C
1.9 Ω
Inductance
1.1 mH
Moving mass
164 g
Total mass
486 g
Outside dia. × length
48 × 44 mm
Stroke
±1.5 mm
Continuous force [1]
15.5 N rms
Peak current, 2 s
9.0 A
Moving mass is magnet and back iron. No detent force within ±0.5 mm.
MMA-56
Type
Moving magnet
Force constant at mid-stroke
15.5 N/A
Resistance at 25 °C
2.6 Ω
Inductance
2.0 mH
Moving mass
262 g
Total mass
905 g
Outside dia. × length
62 × 52 mm
Stroke
±1.5 mm
Continuous force [1]
30.0 N rms
Peak current, 2 s
10.0 A
Moving mass is magnet and back iron. No detent force within ±0.5 mm.
[1] Coil at 130 °C, stator and coil former each bolted to a 250 × 250 × 10 mm aluminium plate in free air at 25 °C. Force constant tolerance ±5
%. Force constant falls by up to 4 % at ±1 mm from mid-stroke.
```

## Brown\_L07\_hours\_2026-03-12.eml

[Open the file](inputs/Brown_L07_hours_2026-03-12.eml) · email, 2 KB

```
From: Gary Brown <gbrown@wissahickonso.com>
To: Leilani Tidwell <ltidwell@wissahickonso.com>, Chidi Castro <ccastro@wissahickonso.com>
Date: Thu, 12 Mar 2026 07:58:31 -0400
Subject: RE: L-07 hours for FY27 toric

Leilani, Chidi,

L-07 for FY27: I can give toric 5,000 net hours. That is after PM, batch changeovers, touch-offs, tool changes and the loader being down now and then, so do not knock it down again. I have no second lathe to lend you. L-03 and L-04 go to the multifocal line in July.

Everything on L-07 that is not the toric cut is 19.5 s per lens with the pallet loader (load, probe, rough, edge, unload).

Yield from toric cut to shipped lens has been 94 % for three quarters. Commercial gives you shipped lenses, so you need to start more than that.

We run a batch of one SKU at a time, 60 lenses in a pallet. Big sellers run pallet after pallet, sometimes a whole shift on one SKU.

On the single speed: the team asked for it because it is one less thing to set wrong. 3,000 came from my spreadsheet, it is what makes the hours work. Speed lives in the recipe file, not on a knob.

Gary

> -----Original Message-----
> From: Leilani Tidwell
> Sent: Wednesday, March 11, 2026 5:15 PM
> Subject: L-07 hours for FY27 toric
>
> Gary, what can L-07 really give toric next year, net? And what is the
> per-lens time outside the toric cut once the loader is in?
```

## Choi\_controls\_numbers\_2026-03-11.eml

[Open the file](inputs/Choi_controls_numbers_2026-03-11.eml) · email, 1 KB

```
From: Scott Choi <schoi@wissahickonso.com>
To: Leilani Tidwell <ltidwell@wissahickonso.com>
Date: Wed, 11 Mar 2026 16:42:10 -0400
Subject: FTS: controls numbers for the freeze

Leilani,

Numbers from the breadboard. Use these for the freeze and I will hold them.

Loop: 350 Hz crossover, closed-loop noise bandwidth 550 Hz. That stands as long as the moving body has no parasitic mode below 1,500 Hz.

Amplifier: the linear one we already own. 1.6 A peak is its limit. Please leave me 20 % of that in normal cutting. I need it for start-up and for the settle after retract.

Following error with feedforward on. Sine command, read at the position sensor, breadboard bolted to the granite table, 0.24 kg moving. Error amplitude as % of command amplitude, same at 20, 50 and 100 um amplitude:

  Hz      %
  20    0.003
  40    0.012
  60    0.028
  80    0.050
 100    0.078
 120    0.112
 140    0.152
 160    0.199
 180    0.252
 200    0.311

Moving mass between 0.15 and 0.45 kg does not change this table. I retune the feedforward for whatever you pick, and for any blade stiffness.

The servo can start and stop its motion at any spindle speed up to the C-axis limit.

Scott
```

## L-07\_Acceptance\_Report\_AR-2207.pdf

[Open the file](inputs/L-07_Acceptance_Report_AR-2207.pdf) · PDF, 4 KB

```
AR-2207  L-07 acceptance after re-levelling  2026-02-20
Page 1
Acceptance report AR-2207
Lathe L-07, Harrow & Pell UP-250 two-axis ultra-precision lathe, serial 250-0419
Hunting Park Avenue plant, lathe room 2. Prepared by Winona Santiago, Metrology, 20 February 2026. Reviewed by
Maria Parker, Quality.
1. Reason
L-07 was moved 3.1 m and re-levelled on 9 to 12 February to make room for the pallet loader. This report repeats the
acceptance checks from installation. All items pass.
2. Machine data
Item
Specification
As found
Spindle
Air bearing, 200 to 10,000 rpm
Run-out 18 nm axial, 22 nm radial at
3,000 rpm
Spindle with C-axis latch
(angle-synchronised cutting)
4,800 rpm maximum, encoder count rate limit
Checked at 4,800 rpm, no lost counts
in 30 min
Z slide
Oil hydrostatic, linear motor, 220 mm travel.
Moving mass 106 kg with tool post
Straightness 0.14 µm over 100 mm
X slide
Oil hydrostatic, linear motor, 250 mm travel,
carries spindle
Straightness 0.12 µm over 100 mm
Static stiffness, Z, tool post to
spindle nose
35 N/µm or more
37 N/µm
Slide position loop, Z
Bandwidth 60 Hz nominal
As installed
Tool post load
12 kg maximum
Not tested
Oil and room temperature
21.0 ± 0.1 °C oil, 21 ± 0.5 °C room
Pass, 48 h log
3. Cutting test
Five dry acrylic buttons, rotationally symmetric convex asphere, optic 5.36 mm, tool DT-500-05, tool holder fixed to the
tool post (no slow slide servo motion). Interferometer, piston, tilt and power removed.
Button
Form error PV (µm)
Ra (nm)
1
0.15
3.9
2
0.17
4.1
3
0.16
3.8
4
0.16
4.4
5
0.15
4.0
Value to use for L-07
0.16
4.0
The form figure contains spindle error, slide straightness, tool edge waviness, tool centring and vibration from the room. It
does not repeat from button to button in shape, so treat it as independent of the part program.
4. Dynamic stiffness
A tap test in Z was taken on 17 February as a new baseline, with a 4.2 kg block in place of the tool holder. The export is
filed as L07_Z_taptest_2026-02-17.csv. No acceptance limit applies.
5. Result
Accepted for production. Next check due February 2027.
```

## L07\_Z\_taptest\_2026-02-17.csv

[Open the file](inputs/L07_Z_taptest_2026-02-17.csv) · CSV table, 52 KB

| Job | L-07 after re-levelling - baseline dynamic stiffness, Z |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Taken by | W. Santiago / Metrology | 2026-02-17 |   |   |   |   |   |   |   |
| Excitation | instrumented hammer 2.1 N/V, steel tip, at tool post, Z direction |   |   |   |   |   |   |   |   |
| Response | Z displacement of tool post relative to spindle nose, double-integrated accelerometer pair |   |   |   |   |   |   |   |   |
| Tool post load | 4.2 kg steel block bolted in place of the tool holder |   |   |   |   |   |   |   |   |
| Averages | 8 per run, 0.5 Hz lines |   |   |   |   |   |   |   |   |
| Run 1 | X at spindle centreline, machine cold (first start) |   |   |   |   |   |   |   |   |
| Run 2 | X at spindle centreline, after 4 h running |   |   |   |   |   |   |   |   |
| Run 3 | X = -60 mm (tool touch-off station), after 4 h running |   |   |   |   |   |   |   |   |
| Slides | Z and X servos on, oil at 21.0 C |   |   |   |   |   |   |   |   |
| freq\_Hz | run1\_mag\_um\_per\_N | run1\_phase\_deg | run1\_coherence | run2\_mag\_um\_per\_N | run2\_phase\_deg | run2\_coherence | run3\_mag\_um\_per\_N | run3\_phase\_deg | run3\_coherence |
| 10.0 | 0.02699 | 0.1 | 0.892 | 0.02680 | -0.7 | 0.885 | 0.02862 | -0.0 | 0.882 |
| 10.5 | 0.02719 | -0.5 | 0.902 | 0.02747 | 0.5 | 0.893 | 0.02801 | -0.3 | 0.894 |
| 11.0 | 0.02739 | -0.6 | 0.907 | 0.02714 | -0.1 | 0.909 | 0.02844 | 0.2 | 0.909 |
| 11.5 | 0.02744 | -0.6 | 0.914 | 0.02740 | 0.6 | 0.913 | 0.02865 | -0.1 | 0.917 |
| 12.0 | 0.02707 | -0.2 | 0.913 | 0.02704 | -0.0 | 0.917 | 0.02869 | -0.6 | 0.912 |
| 12.5 | 0.02733 | -0.8 | 0.917 | 0.02730 | -0.8 | 0.927 | 0.02795 | 0.2 | 0.919 |
| 13.0 | 0.02737 | -0.8 | 0.932 | 0.02737 | -0.9 | 0.928 | 0.02868 | -0.6 | 0.933 |
| 13.5 | 0.02768 | -1.4 | 0.934 | 0.02743 | -0.7 | 0.937 | 0.02800 | -0.9 | 0.936 |
| 14.0 | 0.02721 | -0.8 | 0.942 | 0.02715 | -1.3 | 0.938 | 0.02836 | -0.4 | 0.932 |
| 14.5 | 0.02727 | -0.5 | 0.940 | 0.02731 | -0.8 | 0.942 | 0.02829 | -0.5 | 0.947 |
| 15.0 | 0.02742 | -0.9 | 0.947 | 0.02749 | -1.1 | 0.949 | 0.02898 | -0.8 | 0.951 |
| 15.5 | 0.02751 | -1.3 | 0.951 | 0.02713 | -0.2 | 0.951 | 0.02898 | -1.6 | 0.951 |
| 16.0 | 0.02750 | -0.5 | 0.951 | 0.02703 | 0.5 | 0.948 | 0.02877 | -0.6 | 0.952 |
| 16.5 | 0.02769 | -1.1 | 0.959 | 0.02756 | 0.6 | 0.960 | 0.02866 | -0.7 | 0.961 |
| 17.0 | 0.02733 | -1.0 | 0.957 | 0.02765 | -0.9 | 0.957 | 0.02841 | -0.4 | 0.962 |
| 17.5 | 0.02767 | -0.9 | 0.965 | 0.02782 | -0.7 | 0.966 | 0.02857 | -0.4 | 0.965 |
| 18.0 | 0.02770 | -0.7 | 0.963 | 0.02762 | 0.0 | 0.967 | 0.02853 | -0.4 | 0.958 |
| 18.5 | 0.02782 | -0.3 | 0.968 | 0.02729 | -0.5 | 0.966 | 0.02911 | -1.2 | 0.960 |
| 19.0 | 0.02784 | -0.8 | 0.973 | 0.02770 | -1.7 | 0.967 | 0.02914 | -0.4 | 0.972 |
| 19.5 | 0.02789 | -0.4 | 0.966 | 0.02776 | -0.6 | 0.970 | 0.02904 | -1.3 | 0.971 |
| 20.0 | 0.02760 | -0.5 | 0.970 | 0.02794 | -1.0 | 0.973 | 0.02932 | -1.1 | 0.973 |
| 20.5 | 0.02762 | -0.8 | 0.974 | 0.02813 | -0.8 | 0.972 | 0.02941 | -1.1 | 0.971 |
| 21.0 | 0.02818 | -1.1 | 0.977 | 0.02786 | -0.6 | 0.976 | 0.02909 | -0.4 | 0.969 |
| 21.5 | 0.02815 | -1.0 | 0.977 | 0.02776 | -0.7 | 0.970 | 0.02931 | -1.8 | 0.979 |
| 22.0 | 0.02775 | 0.1 | 0.978 | 0.02809 | 0.1 | 0.974 | 0.02978 | -0.4 | 0.972 |
| 22.5 | 0.02793 | -1.7 | 0.966 | 0.02805 | -0.8 | 0.982 | 0.02984 | -0.7 | 0.976 |
| 23.0 | 0.02792 | -1.5 | 0.979 | 0.02810 | -1.1 | 0.970 | 0.02953 | -1.2 | 0.978 |
| 23.5 | 0.02824 | -1.1 | 0.975 | 0.02845 | 0.0 | 0.976 | 0.02930 | -1.0 | 0.983 |
| 24.0 | 0.02837 | -1.1 | 0.984 | 0.02800 | -0.2 | 0.985 | 0.02937 | -0.2 | 0.978 |
| 24.5 | 0.02808 | -1.0 | 0.983 | 0.02819 | -1.4 | 0.986 | 0.02959 | -1.8 | 0.985 |
| 25.0 | 0.02862 | -0.9 | 0.973 | 0.02821 | -0.4 | 0.981 | 0.02972 | -1.6 | 0.984 |
| 25.5 | 0.02833 | -1.4 | 0.979 | 0.02830 | -1.5 | 0.986 | 0.02975 | -0.9 | 0.969 |
| 26.0 | 0.02821 | -2.1 | 0.986 | 0.02878 | -1.9 | 0.986 | 0.02996 | -1.5 | 0.973 |
| 26.5 | 0.02829 | -1.5 | 0.988 | 0.02852 | -0.9 | 0.988 | 0.02987 | -1.0 | 0.984 |
| 27.0 | 0.02814 | -0.4 | 0.987 | 0.02881 | -1.4 | 0.974 | 0.02990 | -1.2 | 0.988 |
| 27.5 | 0.02860 | -1.1 | 0.985 | 0.02828 | -0.9 | 0.980 | 0.03037 | -1.8 | 0.986 |
| 28.0 | 0.02837 | -1.5 | 0.980 | 0.02864 | -0.6 | 0.982 | 0.03040 | -1.6 | 0.986 |
| 28.5 | 0.02890 | -1.1 | 0.978 | 0.02880 | -1.2 | 0.990 | 0.03055 | -1.3 | 0.990 |
| 29.0 | 0.02874 | -1.2 | 0.983 | 0.02919 | -0.9 | 0.985 | 0.03038 | -0.7 | 0.988 |
| 29.5 | 0.02877 | -0.7 | 0.991 | 0.02895 | -1.6 | 0.989 | 0.03073 | -1.4 | 0.984 |
| 30.0 | 0.02880 | -1.2 | 0.987 | 0.02882 | -1.3 | 0.982 | 0.03068 | -1.4 | 0.988 |
| 30.5 | 0.02938 | -1.4 | 0.992 | 0.02910 | -0.9 | 0.985 | 0.03083 | -2.5 | 0.991 |
| 31.0 | 0.02870 | -1.6 | 0.983 | 0.02908 | -1.9 | 0.987 | 0.03060 | -1.1 | 0.988 |
| 31.5 | 0.02884 | -1.1 | 0.988 | 0.02952 | -1.1 | 0.983 | 0.03100 | -1.0 | 0.990 |
| 32.0 | 0.02928 | -0.3 | 0.983 | 0.02955 | -1.6 | 0.992 | 0.03107 | -1.1 | 0.992 |
| 32.5 | 0.02964 | -1.3 | 0.985 | 0.03014 | -0.8 | 0.988 | 0.03111 | -1.4 | 0.983 |
| 33.0 | 0.02953 | -0.9 | 0.990 | 0.02977 | -1.2 | 0.986 | 0.03139 | -1.3 | 0.990 |
| 33.5 | 0.02957 | -1.4 | 0.988 | 0.02931 | -1.3 | 0.985 | 0.03136 | -2.0 | 0.988 |
| 34.0 | 0.02973 | -2.1 | 0.990 | 0.03010 | -1.3 | 0.984 | 0.03149 | -1.4 | 0.983 |

… (733 more rows in the original file)

## PS-0388\_rev9\_Toric\_Side\_Turning.docx

[Open the file](inputs/PS-0388_rev9_Toric_Side_Turning.docx) · Word document, 38 KB

#### 1 Scope

Posterior (toric) side turning of TQ series lenses from dry hydrophilic acrylic buttons (26 % water when hydrated) on lathes L-03 to L-07. The anterior side is covered by PS-0387. Milling of haptics is covered by PS-0392.

#### 2 Dry-state geometry

Lenses are cut dry and grow when hydrated. Linear swell factor, hydrated over dry: 1.120, the same in all directions, material lots from 2025 onward. Every length on the hydrated drawing, radii included, is divided by the swell factor to give the dry dimension for turning. Lot values have stayed within 1.118 to 1.122.

#### 3 Passes, toric side

| **Pass**      | **Depth (µm)** | **Feed (µm/rev)**                                                            | **Notes**                  |
|---------------|----------------|------------------------------------------------------------------------------|----------------------------|
| Semi-finish 1 | 40             | 12.0                                                                         | Fixed                      |
| Semi-finish 2 | 15             | 12.0                                                                         | Fixed                      |
| Finish        | 6              | 4.0 on slow slide servo. For other equipment, set by the equipment engineer. | Roughness set by this pass |

- All three passes follow the toric. Roughing is rotationally symmetric and is done with the anterior side time.

- Each pass starts 0.25 mm outside the dry optic edge and feeds to centre at constant spindle speed. Over the 0.25 mm lead-in the tool holds the toric amplitude of the optic edge.

- Allow 1.5 s per pass for retract, return and settle.

- Cutting force on the finish pass is below 0.1 N, semi-finish below 0.3 N.

- Spindle speed is not changed within a pass.

#### 4 Program convention

Toric programs are posted with the flat meridian as the Z datum. The rotationally symmetric pass path is the flat-meridian arc, and the toric departure is added to it as a one-sided motion, zero on the flat meridian and full departure on the steep meridian. Angular zero is the axis mark index.

#### 5 Diamond tools

Nose radius 0.500 mm, rake 0°, controlled waviness 0.05 µm. Stock held in the tool crib:

| **Crib no.** | **Front clearance** | **Usual use**                       | **Lenses per edge (median)** |
|--------------|---------------------|-------------------------------------|------------------------------|
| DT-500-05    | 5°                  | Anterior side, spheres and aspheres | 3,400                        |
| DT-500-10    | 10°                 | Diffractive trials                  | 2,600                        |
| DT-500-15    | 15°                 | Mould inserts, acrylic              | 1,100, edge chips            |

#### 6 Records

Record tool crib number, button lot, spindle speed and touch-off value on F-0388-2. Form and roughness sampling as QP-114.

## SK-4471\_B\_FTS\_Layout.pdf

[Open the file](inputs/SK-4471_B_FTS_Layout.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Wissahickon Surgical Optics, Inc.   Equipment Engineering
FAST TOOL SERVO, L-07. LAYOUT FOR SIZING
SK-4471  Rev B   2026-03-05
Sheet 1 of 2   mm, not to scale
SECTION ON TOOL AXIS, SIDE VIEW
MOTOR
bore dia. 64
Z
24
96
46
30.0 free
16
Flexure blade, 4 off
all one thickness
16.0 wide (into page)
blank 38 long,
4 clamped each end
Front sensor pocket
probe dia. 10 max
Rear sensor
pocket, on axis
dia. 16 max
Tool holder
Moving body, 6061-T6
Housing, bolts to L-07 tool post

--- page 2 of 2 ---
Wissahickon Surgical Optics, Inc.   Equipment Engineering
FAST TOOL SERVO, L-07. LAYOUT FOR SIZING
SK-4471  Rev B   2026-03-05
Sheet 2 of 2   mm, not to scale
A. Moving mass, less motor, sensor target and blades
Item
g
Slide body, machined
71
Tool holder and clamp
28
Diamond tool and shank
12
Fasteners
9
Total
120
B. Sensor targets
Location
Moving mass, g
Tool tip to target along Z
Height from tool axis
Front pocket
12
24
16 below
Rear pocket
6
96
0
C. Blade stock, 17-7PH CH900 strip, polished
Thickness
Tolerance
First parasitic mode of body (FE)
0.30
± 0.013
1,180 Hz
0.41
± 0.013
1,900 Hz
0.51
± 0.013
2,250 Hz
0.64
± 0.013
2,600 Hz
0.81
± 0.013
2,900 Hz
Strip certificate: E 204 GPa, 0.2 % proof 1,550 MPa, UTS 1,680 MPa, density 7,800 kg/m3.
FE run with the lightest motor. Heavier motors lower these modes by up to 15 %.
D. Bench results, unpowered mock-up
Quantity
Value
Thermal resistance, moving body to housing
6.5 K/W
  (still air plus blades, any blade thickness)
Share of stator coil heat reaching the body,
5 %
  moving-magnet motors
Pitch of moving body, autocollimator
1.5 microrad per 100 micron stroke
Warm-up time constant of moving body
14 min
Notes
1. Each blade is clamped at the housing and at the moving body. Ends do not rotate.
2. Pitch follows stroke, with the same sign every cycle. It repeats within 10 %.
3. Heat made in a moving coil enters the body at the motor end and spreads along it.
    The mock-up showed the body within 8 % of one temperature.
4. Use either the front or the rear pocket. The other is blanked.
5. All four quoted motors fit the bore and bolt to the same flange.
6. FTS complete, with the heaviest motor, is 4.4 kg. With the lightest, 3.6 kg.
7. Air purge to both pockets. Housing is sealed against swarf.
```

## Sensor\_Shortlist\_2026-03-10.pdf

[Open the file](inputs/Sensor_Shortlist_2026-03-10.pdf) · PDF, 3 KB

```
Sensor shortlist for SK-4471   A. Myers   10 March 2026
Page 1
Position sensors for SK-4471: shortlist
Compiled by Alice Myers, Purchasing, from supplier data sheets, 10 March 2026. All six are in stock or under four weeks.
Noise figures are as printed by the supplier.
Model
Principle
Range
(µm)
Noise, rms
Non-linearity after
calibration
Probe
dia.
(mm)
Fits front
pocket
Fits rear
pocket
Kestrel CP-100
Capacitive
±100
0.2 nm at 10 Hz
bandwidth
±0.01 % of full
range
8
Yes
Yes
Kestrel CP-125
Capacitive
±125
0.3 nm at 10 Hz
bandwidth
±0.01 % of full
range
8
Yes
Yes
Kestrel CP-250
Capacitive
±250
0.9 nm at 10 Hz
bandwidth
±0.01 % of full
range
10
Yes
Yes
Ostrander EC-5
Eddy current
±250
2.5 nm at 10 Hz
bandwidth
±0.05 % of full
range
10
Yes
Yes
Ostrander
LT-05
LVDT
±500
4 nm at 10 Hz
bandwidth
±0.05 % of full
range
14
No
Yes
Veritas LE-20
Optical linear
encoder
±5,000
0.5 nm at 1 kHz
bandwidth
±12 nm within
each 4 µm signal
period. ±20 nm
over travel
n/a,
scale
and
head
No
Yes
Notes
1. Full range means the whole span, so 250 µm for a ±125 µm probe.
2. Supplier states the noise of the capacitive and eddy current probes is white from 1 Hz to 5 kHz.
3. Kestrel probes are sealed to IP54. Supplier reports no shift from dry acrylic swarf with an air purge, which the housing
has.
4. Output is clamped at the end of range. There is no over-range reading.
5. Temperature coefficient of the probes themselves is below 5 nm/K.
```

## TQ\_SKU\_Master\_rev14.xlsx

[Open the file](inputs/TQ_SKU_Master_rev14.xlsx) · Excel workbook, 23 KB

**Sheet: SKU Master**

| WSO toric IOL platform - SKU master, lathe-cut hydrophilic (TQ series) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Owner: A. Delgado, Optical Design    Rev 14    Issued 2026-03-02    Surface data: posterior (toric) side |   |   |   |   |   |   |   |   |   |   |
| SKU | Sphere equiv. base (D) | Cylinder at IOL plane (D) | Status | R flat, hydrated (mm) | R steep, hydrated (mm) | Optic dia, hydrated (mm) | Centre thickness, hydrated (mm) | Haptic | FY27 forecast, shipped lenses | Remarks |
| TQ150-100 | 10 | 1.5 | Active | 25.2 | 19.385 | 6 | 0.64 | C-loop | 95 |   |
| TQ150-105 | 10.5 | 1.5 | Active | 24 | 18.667 | 6 | 0.64 | C-loop | 145 |   |
| TQ150-110 | 11 | 1.5 | Active | 22.909 | 18 | 6 | 0.65 | C-loop | 210 |   |
| TQ150-115 | 11.5 | 1.5 | Active | 21.913 | 17.379 | 6 | 0.66 | C-loop | 320 |   |
| TQ150-120 | 12 | 1.5 | Active | 21 | 16.8 | 6 | 0.67 | C-loop | 465 |   |
| TQ150-125 | 12.5 | 1.5 | Active | 20.16 | 16.258 | 6 | 0.68 | C-loop | 580 |   |
| TQ150-130 | 13 | 1.5 | Active | 19.385 | 15.75 | 6 | 0.69 | C-loop | 820 |   |
| TQ150-135 | 13.5 | 1.5 | Active | 18.667 | 15.273 | 6 | 0.7 | C-loop | 1185 |   |
| TQ150-140 | 14 | 1.5 | Active | 18 | 14.824 | 6 | 0.71 | C-loop | 1360 |   |
| TQ150-145 | 14.5 | 1.5 | Active | 17.379 | 14.4 | 6 | 0.72 | C-loop | 1790 |   |
| TQ150-150 | 15 | 1.5 | Active | 16.8 | 14 | 6 | 0.72 | C-loop | 2245 |   |
| TQ150-155 | 15.5 | 1.5 | Active | 16.258 | 13.622 | 6 | 0.73 | C-loop | 2735 |   |
| TQ150-160 | 16 | 1.5 | Active | 15.75 | 13.263 | 6 | 0.74 | C-loop | 3390 |   |
| TQ150-165 | 16.5 | 1.5 | Active | 15.273 | 12.923 | 6 | 0.75 | C-loop | 3835 |   |
| TQ150-170 | 17 | 1.5 | Active | 14.824 | 12.6 | 6 | 0.76 | C-loop | 4610 |   |
| TQ150-175 | 17.5 | 1.5 | Active | 14.4 | 12.293 | 6 | 0.77 | C-loop | 5450 |   |
| TQ150-180 | 18 | 1.5 | Active | 14 | 12 | 6 | 0.78 | C-loop | 5705 |   |
| TQ150-185 | 18.5 | 1.5 | Active | 13.622 | 11.721 | 6 | 0.79 | C-loop | 6540 |   |
| TQ150-190 | 19 | 1.5 | Active | 13.263 | 11.455 | 6 | 0.8 | C-loop | 7385 |   |
| TQ150-195 | 19.5 | 1.5 | Active | 12.923 | 11.2 | 6 | 0.81 | C-loop | 7555 |   |
| TQ150-200 | 20 | 1.5 | Active | 12.6 | 10.957 | 6 | 0.82 | C-loop | 4715 |   |
| TQ150-205 | 20.5 | 1.5 | Active | 12.293 | 10.723 | 6 | 0.82 | C-loop | 7735 |   |
| TQ150-210 | 21 | 1.5 | Active | 12 | 10.5 | 6 | 0.83 | C-loop | 7465 |   |
| TQ150-215 | 21.5 | 1.5 | Active | 11.721 | 10.286 | 6 | 0.84 | C-loop | 7645 |   |
| TQ150-220 | 22 | 1.5 | Active | 11.455 | 10.08 | 6 | 0.85 | C-loop | 6470 |   |
| TQ150-225 | 22.5 | 1.5 | Active | 11.2 | 9.882 | 6 | 0.86 | C-loop | 5825 |   |
| TQ150-230 | 23 | 1.5 | Active | 10.957 | 9.692 | 6 | 0.87 | C-loop | 5370 |   |
| TQ150-235 | 23.5 | 1.5 | Active | 10.723 | 9.509 | 6 | 0.88 | C-loop | 5070 |   |
| TQ150-240 | 24 | 1.5 | Active | 10.5 | 9.333 | 6 | 0.89 | C-loop | 4230 |   |
| TQ150-245 | 24.5 | 1.5 | Active | 10.286 | 9.164 | 6 | 0.9 | C-loop | 4180 |   |
| TQ150-250 | 25 | 1.5 | Active | 10.08 | 9 | 5.75 | 0.9 | C-loop | 3370 |   |
| TQ150-255 | 25.5 | 1.5 | Active | 9.882 | 8.842 | 5.75 | 0.91 | C-loop | 2665 |   |
| TQ150-260 | 26 | 1.5 | Active | 9.692 | 8.69 | 5.75 | 0.92 | C-loop | 2410 |   |
| TQ150-265 | 26.5 | 1.5 | Active | 9.509 | 8.542 | 5.75 | 0.93 | C-loop | 1735 |   |
| TQ150-270 | 27 | 1.5 | Active | 9.333 | 8.4 | 5.75 | 0.94 | C-loop S | 1490 |   |
| TQ150-275 | 27.5 | 1.5 | Active | 9.164 | 8.262 | 5.5 | 0.95 | C-loop S | 1210 |   |
| TQ150-280 | 28 | 1.5 | Active | 9 | 8.129 | 5.5 | 0.96 | C-loop S | 855 |   |
| TQ150-285 | 28.5 | 1.5 | Active | 8.842 | 8 | 5.5 | 0.97 | C-loop S | 660 |   |
| TQ150-290 | 29 | 1.5 | Active | 8.69 | 7.875 | 5.5 | 0.98 | C-loop S | 490 |   |
| TQ150-295 | 29.5 | 1.5 | Active | 8.542 | 7.754 | 5.5 | 0.99 | C-loop S | 335 |   |
| TQ150-300 | 30 | 1.5 | Active | 8.4 | 7.636 | 5.5 | 1 | C-loop S | 240 |   |
| TQ225-100 | 10 | 2.25 | Active | 25.2 | 17.379 | 6 | 0.64 | C-loop | 80 |   |
| TQ225-105 | 10.5 | 2.25 | Active | 24 | 16.8 | 6 | 0.65 | C-loop | 115 |   |
| TQ225-110 | 11 | 2.25 | Active | 22.909 | 16.258 | 6 | 0.66 | C-loop | 165 |   |
| TQ225-115 | 11.5 | 2.25 | Active | 21.913 | 15.75 | 6 | 0.67 | C-loop | 230 |   |
| TQ225-120 | 12 | 2.25 | Active | 21 | 15.273 | 6 | 0.68 | C-loop | 325 |   |
| TQ225-125 | 12.5 | 2.25 | Active | 20.16 | 14.824 | 6 | 0.69 | C-loop | 420 |   |
| TQ225-130 | 13 | 2.25 | Active | 19.385 | 14.4 | 6 | 0.7 | C-loop | 585 |   |
| TQ225-135 | 13.5 | 2.25 | Active | 18.667 | 14 | 6 | 0.71 | C-loop | 780 |   |
| TQ225-140 | 14 | 2.25 | Active | 18 | 13.622 | 6 | 0.71 | C-loop | 1095 |   |
| TQ225-145 | 14.5 | 2.25 | Active | 17.379 | 13.263 | 6 | 0.72 | C-loop | 1460 |   |
| TQ225-150 | 15 | 2.25 | Active | 16.8 | 12.923 | 6 | 0.73 | C-loop | 1650 |   |
| TQ225-155 | 15.5 | 2.25 | Active | 16.258 | 12.6 | 6 | 0.74 | C-loop | 1975 |   |
| TQ225-160 | 16 | 2.25 | Active | 15.75 | 12.293 | 6 | 0.75 | C-loop | 2235 |   |
| TQ225-165 | 16.5 | 2.25 | Active | 15.273 | 12 | 6 | 0.76 | C-loop | 2780 |   |
| TQ225-170 | 17 | 2.25 | Active | 14.824 | 11.721 | 6 | 0.77 | C-loop | 3680 |   |
| TQ225-175 | 17.5 | 2.25 | Active | 14.4 | 11.455 | 6 | 0.78 | C-loop | 3860 |   |

… (288 more rows in the original file)

**Sheet: Notes**

- Notes to the SKU master
- 1. All dimensions in this file are for the finished lens, fully hydrated in BSS at 35 C. Do not program from them directly; see PS-0388 for the dry-state conversion.
- 2. Both meridians of the toric surface are circular arcs (conic constant 0). Surface sag between meridians follows the biconic form.
- 3. The toric zone is the full optic diameter. There is no blend zone inside it.
- 4. Status: Active = on sale. Launch = released for FY27 sale, tooling and process to be ready at launch. Concept = under discussion for FY29, no design freeze, no forecast.
- 5. Forecast is good lenses shipped, FY27 (July 2026 - June 2027), Commercial revision of 24 Feb 2026.
- 6. Lot size is 60 lenses for Active SKUs, 24 for Launch.
- Rev 12  2025-10-14  6.00 D row group added (Launch)
- Rev 13  2026-01-20  Forecast refreshed
- Rev 14  2026-03-02  Forecast refreshed; 7.50 and 8.25 D concept rows added for information

## URS-2291\_C\_Fast\_Tool\_Servo.docx

[Open the file](inputs/URS-2291_C_Fast_Tool_Servo.docx) · Word document, 39 KB

| **Role**                    | **Name**        | **Date**   |
|-----------------------------|-----------------|------------|
| Author, Process Engineering | Chidi Castro    | 2026-03-06 |
| Equipment Engineering       | Leilani Tidwell | 2026-03-06 |
| Production                  | Gary Brown      | 2026-03-09 |
| Quality                     | Maria Parker    | 2026-03-09 |

#### 1 Background

Toric posterior surfaces of the TQ lens family are cut today by slow slide servo: the Z slide of the lathe follows the toric twice per spindle revolution and the spindle is held to about 400 rpm. Two lathes are tied up and the 6.00 D launch in FY27 does not fit. This project builds one fast tool servo (FTS) that bolts to the tool post of L-07. The FTS moves the diamond tool for the part of the surface that is not rotationally symmetric. The X and Z slides do the rest.

One unit, L-07 only. The other lathes are not part of this project.

#### 2 Requirements

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                                                                | **Source**      |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| R1      | Cover every SKU with status Active or Launch in the SKU master (rev 14). Cover the Concept SKUs too if that takes nothing away from R2 to R13.                                                                                                                                                                                                                 | Optical Design  |
| R2      | Form error of the toric side, measured dry on the finished button over the full optic: 0.40 µm peak-to-valley or less against the nominal toric. Piston, tilt and power are removed from the map. Astigmatism is not removed. The figure covers every contributor between the nominal surface and the surface as cut.                                          | Quality, QP-114 |
| R3      | Form budget method: contributors locked to the same spindle harmonic are added arithmetically unless their relative phase has been measured on the lathe. The sum is then combined root-sum-square with the independent contributors. Take no credit in the budget for correcting amplitude SKU by SKU from measured lenses. Production holds that in reserve. | Quality, QP-114 |
| R4      | Roughness of the toric side: feed cusps and tool servo jitter together, root-sum-square, 3.0 nm Ra or less. The remainder of the 6 nm Ra lens limit belongs to the material and the tool edge.                                                                                                                                                                 | Process         |
| R5      | Toric cut time per lens, all passes and retracts as PS-0388: 24.5 s or less.                                                                                                                                                                                                                                                                                   | Production      |
| R6      | One spindle speed for all toric SKUs. Target 3,000 rpm.                                                                                                                                                                                                                                                                                                        | Production      |
| R7      | L-07 alone carries the whole FY27 toric forecast within the net hours Production can give it.                                                                                                                                                                                                                                                                  | Production      |
| R8      | Thermal growth between tool tip and position sensor, from idle to steady running on any SKU batch: 1.5 µm or less. The tool is touched off once per shift.                                                                                                                                                                                                     | Process         |
| R9      | Drive current within the limits given by Controls for the existing amplifier.                                                                                                                                                                                                                                                                                  | Controls        |
| R10     | Flexure blades: 10 years at R7 volume without replacement.                                                                                                                                                                                                                                                                                                     | Maintenance     |
| R11     | No parasitic mode of the moving body below 1,500 Hz.                                                                                                                                                                                                                                                                                                           | Controls        |
| R12     | Fit the envelope in SK-4471. Complete FTS 4.5 kg or less on the tool post.                                                                                                                                                                                                                                                                                     | Equipment       |
| R13     | Single moving body. Counter-moving and reaction-mass arrangements are out of scope: the lathe maker holds the patent to 2031 and Legal has closed the licence discussion.                                                                                                                                                                                      | Legal           |
| R14     | L-07 can go back to slow slide servo within one shift.                                                                                                                                                                                                                                                                                                         | Production      |
| R15     | Dry cutting with chilled air. No coolant or lubricant that could reach the button.                                                                                                                                                                                                                                                                             | Quality         |

#### 3 Fixed by others

Body material (6061-T6), blade material (17-7PH, condition CH900), amplifier, controller and tool nose radius are settled and are not up for change in this round.

#### 4 Revision history

| **Rev** | **Date**   | **Change**                                                      |
|---------|------------|-----------------------------------------------------------------|
| A       | 2025-11-18 | First issue                                                     |
| B       | 2026-01-27 | R3 reworded by Quality. R13 added after Legal reply.            |
| C       | 2026-03-06 | R1 now names 6.00 D Launch SKUs. R8 changed from 2.0 to 1.5 µm. |
