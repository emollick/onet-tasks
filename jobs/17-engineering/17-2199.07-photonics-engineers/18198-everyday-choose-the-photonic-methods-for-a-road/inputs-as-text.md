# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TN-014\_film\_model\_and\_windows.pdf

[Open the file](inputs/TN-014_film_model_and_windows.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
TN-014, 2 October 2026
Page 1
TN-014: film model, receiver noise, window tests
Tarryall Road Instruments. Igor Sorensen, 2 October 2026. Applies to TR-2 and to the TR-3 head at the
same 30° tilt.
1. Film model
For a clear film of thickness d on a rough, diffuse road, the return in channel λ falls from its dry value as
S(λ) / Sdry(λ) = exp( −m · α(λ) · d ), m = 2.3
m covers the two passes, the slant at 30° and scattering in the road surface. It was fitted on TR-2 with
sprayed water and with clear ice, 0.1 to 2 mm, and is the same for both. α(λ) is in the bench data
workbook. It is given in 1/cm, so convert before using d in mm.
Snow does not follow this model. Use the measured reflectance.
2. What the receiver can resolve
Sdry is never known on a moving truck, so each channel is read as a ratio to a reference channel that the
film barely absorbs. After the stored correction for pavement color, the errors are as follows, all 1σ and
independent between channels.
Source
Size
Dry ratio of any channel to the reference, all pavement types pooled
3 % of the ratio
Receiver floor (ambient light, electronics)
1 % of that channel’s dry return
Reference channel noise
Included in the 3 %
TR-2 has two channels, 1310 and 1550 nm, with 1310 as the reference.
3. How we state water and ice separation
Take the set of ratios for a water film of thickness d. Find the closest ice film of any thickness. The
separation is the root-sum-square, over the non-reference channels, of the ratio difference divided by that
channel’s 1σ error. Do the same starting from ice and looking for the closest water film. The smaller
number counts.
4. Laser output and Class 1
The emitters are fired one at a time in four equal slots, at 10 kHz. Output leaving the window is set to 5.0
mW peak per channel, so the average is 1.25 mW. We assume the worst case: all beams overlap and all the
light goes through the measuring aperture. Accessible emission limits, long exposure, small source:
Wavelength, nm
905
980
1064
1310
1400 to 4000
Class 1 limit, mW average
1.00
1.42
1.95
15.6
10
Add average power over limit for the channels from 400 to 1400 nm (retina). Do the same separately for
those above 1400 nm. Each sum has to be below 1. The single-pulse limits are met with room to spare at
this pulse length. The 1310 nm limit is the older, lower figure, which we keep for margin. A ranging module
with its own Class 1 certificate points through another port and is not added.
5. Window grit test
10 g of road sand at 25 m/s and 30°, then a wash. This matches about two winters on the Pinon County
truck. Transmission loss is measured in the band where the window is used.

--- page 2 of 2 ---
TN-014, 2 October 2026
Page 2
Material
Loss, %
Remarks
B270, uncoated
19
Pitted, as seen on returned TR-2 heads
Fused silica, AR
11
Coating gone in patches
Sapphire, bare outer face
1
Germanium, DLC outer face
2
Zinc selenide, AR
24
Deep pits
HDPE, 0.5 mm
31
Scuffed and dented
Borosilicate, hard coat
6
6. Road temperature
Emissivity over 8 to 14 µm, measured on our samples against a contact probe: dry asphalt 0.95, concrete
0.95, wet road 0.97, ice 0.97, snow 0.98. The head uses one fixed setting of 0.965, so allow ±0.02. What
the road reflects is mostly sky. On a clear winter night the sky looks like about -35 °C in this band. Sensor
and window are calibrated together, so window loss is already taken out.
7. Other light in the head
The receiver locks on to 10 kHz. Steady daylight and slow strobes are rejected as long as the detector does
not saturate. In full sun TR-2 saturates on fresh snow unless light below about 950 nm is filtered out.
```

## TR-2\_field\_log\_2025-26.csv

[Open the file](inputs/TR-2_field_log_2025-26.csv) · CSV table, 3 KB

| date | unit | customer | topic | conditions | tr2\_reading | actual | notes |
|---|---|---|---|---|---|---|---|
| 2025-11-04 | TR2-031 | Pinon County R&amp;B | Surface state | Dry asphalt | DRY | DRY | First trip after install |
| 2025-11-19 | TR2-017 | Harrow Park Public Works | Surface state | Black ice, bridge deck, est 0.1-0.2 mm | WET | ICE | Deputy slid on it. Operator no longer trusts WET below 0 C |
| 2025-11-19 | TR2-017 | Harrow Park Public Works | Surface temp | Bridge deck | -1.2 | -3.1 (contact probe) | Shoulder was bare and warmer. Spot covers the lane edge at their mount height (1.75 m) |
| 2025-11-23 | TR2-022 | Elk Basin Highway Dist. | Window | Mag chloride spray | Thickness 0.6 mm, all dry road | DRY | Wiped window and it cleared |
| 2025-12-02 | TR2-009 | Pinon County R&amp;B | Surface state | Thin melt film, sun on asphalt | WET | WET |   |
| 2025-12-03 | TR2-009 | Pinon County R&amp;B | Surface state | Refreeze after sundown, same stretch | WET | ICE | Same film as the day before. PM rode along and checked by hand |
| 2025-12-11 | TR2-028 | Tolland Metro District | Surface state | Fresh 2 in snow | SNOW | SNOW |   |
| 2025-12-12 | TR2-028 | Tolland Metro District | Surface state | White edge line | SNOW | DRY | Lane markings read as snow in spots |
| 2025-12-18 | TR2-014 | Cutler Pass Constructors | Height | Wing plow loaded | Thickness drifts | n/a | Truck squats 60-80 mm with a full hopper |
| 2025-12-27 | TR2-031 | Pinon County R&amp;B | Visibility | Ground blizzard | n/a | n/a | Asks for a number on visibility for closing the road. Uses mile markers now |
| 2026-01-06 | TR2-022 | Elk Basin Highway Dist. | Window | Sand and grit | Signal down 20% | n/a | Window pitted. Swapped it on 8 Jan |
| 2026-01-09 | TR2-017 | Harrow Park Public Works | Surface state | Frost, bridge deck | WET | ICE (frost) | Very thin |
| 2026-01-14 | TR2-009 | Pinon County R&amp;B | Film thickness | Ponding at drain, ruler 2-3 mm | 1.0 mm | 2.5 mm | Never reads above about 1 mm |
| 2026-01-15 | TR2-033 | Tolland Metro District | Surface temp | Asphalt | -6.8 | -6.5 (contact probe) | Good. Mount height 1.05 m |
| 2026-01-22 | TR2-014 | Cutler Pass Constructors | Height | Tailgate mount | Thickness drifts | n/a | Ultrasonic add-on tried, drops out over loose snow |
| 2026-01-30 | TR2-028 | Tolland Metro District | Picture | Night | n/a | n/a | Wants to see what the sensor saw. Dash cam points the wrong way |
| 2026-02-05 | TR2-022 | Elk Basin Highway Dist. | Salt | SC-10 puck | 9 g/m2 | 10 g/m2 (wipe test) | OK |
| 2026-02-11 | TR2-017 | Harrow Park Public Works | Picture | Trial 850 nm lamp | n/a | n/a | Driver behind called in a truck with a red light stuck on. Lamp removed |
| 2026-02-12 | TR2-031 | Pinon County R&amp;B | Surface state | Black ice, shaded curve | WET | ICE | Third one this month for this county |
| 2026-02-19 | TR2-033 | Tolland Metro District | Window | Salt haze | No warning shown | n/a | Ran a week on a hazed window before anyone looked |
| 2026-02-26 | TR2-009 | Pinon County R&amp;B | Surface state | Sanded packed snow | SNOW | SNOW |   |
| 2026-03-04 | TR2-014 | Cutler Pass Constructors | Salt | SC-10 puck | 22 g/m2 | 19 g/m2 (wipe test) | OK after puck was cleaned |
| 2026-03-10 | TR2-022 | Elk Basin Highway Dist. | Film thickness | Steady rain, est 0.4 mm | 0.4 mm | 0.4 mm |   |
| 2026-03-17 | TR2-028 | Tolland Metro District | Visibility | Fog on the causeway | n/a | n/a | Same ask as Pinon, wants fog and snow both |
| 2026-03-24 | TR2-031 | Pinon County R&amp;B | Window | End of season | Signal down 24% | n/a | Pitted. Second window this season |
| 2026-04-02 | TR2-017 | Harrow Park Public Works | Surface temp | Clear night, dry asphalt | -4.4 | -3.6 (contact probe) | Reads cold under clear sky |

## TR-3\_feature\_list\_revC.docx

[Open the file](inputs/TR-3_feature_list_revC.docx) · Word document, 39 KB

**Tarryall Road Instruments**

**TR-3 road surface sensor: feature list**

Rev C, 16 October 2026. Owner: Leilani Gilbert. Reviewed: Igor Sorensen, Teresa Kennedy, Samir Allen, Peter Medina.

#### 1. What it is

TR-3 replaces TR-2. It is one sealed head on the back of a supervisor pickup or a plow truck. It looks down at the lane and tells the driver and the dispatcher what is on the road. Customers are counties, small towns, metro districts and road contractors. We expect 250 heads in the first production year, after a pilot build of 12.

Mounting heights and the port layout are on sketch TR3-M-004 (Samir). The film model, receiver noise and window tests are in TN-014 (Igor).

#### 2. Features

| **No.** | **Feature**          | **What it has to do**                                                                                                                                                                                                                                   | **Priority** |
|---------|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| F1      | Surface state        | Report dry, wet, ice or snow, 5 times a second, on asphalt, chip seal, concrete and across lane markings. For clear films from 0.10 to 1.0 mm thick, water and ice must be at least 3σ apart (TN-014 section 3).                                        | Must         |
| F2      | Water film thickness | 0.05 to 3.0 mm. Error (1σ) no more than 0.05 mm up to 0.5 mm, and no more than 0.15 mm from there to 3.0 mm.                                                                                                                                            | Must         |
| F3      | Road temperature     | Pavement at -30 to +50 °C. Within ±1.0 °C when the road is between -10 and +5 °C, day or night. Measured spot no longer than 250 mm in any direction at the highest mount. Response 0.5 s or faster.                                                    | Must         |
| F4      | Head height          | Distance from the head to the road along the line of sight, over the full mounting range, within ±20 mm. Must hold on wet asphalt and on fresh snow, in full sun (100 klux). Used to correct the other channels as the truck squats.                    | Must         |
| F5      | Visibility           | Meteorological optical range 20 to 1,000 m within ±20 %, in fog and in blowing snow.                                                                                                                                                                    | Should       |
| F6      | Night picture        | One still of the patch of road the head is reading, 1.2 x 0.9 m, every 2 s at night. The lamp must not be visible to a driver behind, and that includes a dull red glow.                                                                                | Must         |
| F7      | Dirty window warning | Flag when the window of the surface-state channel has lost 15 % of its transmission. The reading must not depend on what the road looks like.                                                                                                           | Must         |
| F8      | Residual salt        | Chloride left on the pavement, 0 to 40 g/m², within ±5 g/m². We would like this from the head, with nothing touching the road. Today the SC-10 spray conductivity puck behind the wheel does it, sold as a \$420 accessory, and we can keep selling it. | Want         |

#### 3. Limits that apply to everything

| **No.** | **Limit**                                                                                                                                                                                                                              |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| G1      | Whole head is laser Class 1 (IEC 60825-1) in normal use.                                                                                                                                                                               |
| G2      | Ambient -40 to +55 °C. The near-infrared block (emitters, collimators, filter, detector) is held at 45 ±2 °C as on TR-2. Everything else sees ambient.                                                                                 |
| G3      | No moving optics.                                                                                                                                                                                                                      |
| G4      | Photonic parts cost no more than \$700 a head at quantity 250. This covers sources, detectors, sensing modules, lenses, filters, windows and lamps. It leaves out the camera, circuit boards, housing, cables, block heater and SC-10. |
| G5      | Photonic parts average no more than 5 W from the 12 V feed. The camera and block heater have their own budget.                                                                                                                         |
| G6      | Driver board is carried over: four emitter channels, time-shared, and one lock-in receiver. There is one I2C port, one UART, one RS-485 port and one lamp strobe output. F7 has its own small circuit.                                 |
| G7      | Outer windows last two winter seasons without a swap. We take that as no more than 8 % transmission loss in the TN-014 grit test.                                                                                                      |
| G8      | Lead time no more than 16 weeks. Pilot parts are ordered on 2 November.                                                                                                                                                                |
| G9      | Where two choices both meet the numbers, the cheaper one wins.                                                                                                                                                                         |

#### 4. Photonic approach by feature

To be filled in from the selection workbook.

#### 5. Camera (already chosen)

Teresa has picked a monochrome global-shutter silicon camera with a fixed f/2.8 lens and a 2 ms exposure. Her bench result is that dry asphalt gives a usable picture at 0.40 W/m² on the road at 850 nm. Relative response of the sensor, from its data sheet:

| **Wavelength, nm**    | **550** | **650** | **750** | **850** | **905** | **940** | **980** |
|-----------------------|---------|---------|---------|---------|---------|---------|---------|
| Quantum efficiency, % | 62      | 58      | 49      | 36      | 27      | 21      | 11      |

#### 6. Not in TR-3

- Grip or friction number. Under discussion for 2028.

- Films thicker than 3 mm, slush depth and snow depth.

- Fixed roadside mounting.

#### Revision history

| **Rev** | **Date**    | **Change**                                                             |
|---------|-------------|------------------------------------------------------------------------|
| A       | 21 Aug 2026 | First draft from the TR-2 field log.                                   |
| B       | 25 Sep 2026 | Added F5 and F7 after customer calls. Pilot set at 12.                 |
| C       | 16 Oct 2026 | F2 range raised from 2 to 3 mm. Cost limit set at \$700. Camera fixed. |

## TR3-M-004\_head\_mounting\_revB.pdf

[Open the file](inputs/TR3-M-004_head_mounting_revB.pdf) · PDF, 34 KB

```
TRUCK BED
30°
1800 MAX
1000 MIN
2078
1155
VISIBILITY POSITION
(open air, on mast)
LINE OF SIGHT TO ROAD, FACE OF WINDOW TO PAVEMENT
SIDE VIEW, TRUCK PARKED AND LEVEL
LAMP BAR, OUTSIDE, ON BRACKET
P1
P2
P3
Ø25 window
Ø22 clear
Ø20 window
Ø18 clear
45 x 30 window
160
42
110
FRONT FACE, LOOKING AT THE HEAD
TARRYALL ROAD INSTRUMENTS, DENVER CO
TR3-M-004  REV B
TR-3 HEAD, MOUNTING
AND PORT LAYOUT
DRAWN: S. ALLEN
9 OCT 2026
SKETCH, NOT TO SCALE
SHEET 1 OF 1
NOTES
1. Dimensions in mm. Slant distances are height / cos 30°.
2. P1: near-infrared block, up to four emitters around one
    receiver lens. P2: road temperature. P3: shared by the camera
    and the height sensor, if the height sensor is optical.
3. No room for a fourth window. Face is the same casting as TR-2
    with P3 added.
4. Loaded trucks squat up to 80 mm. The height range already
    includes this.
5. The mast position takes a pod up to 300 mm long, 1.5 kg.
```

## bench\_optical\_data\_2026-09.xlsx

[Open the file](inputs/bench_optical_data_2026-09.xlsx) · Excel workbook, 33 KB

**Sheet: readme**

| Bench optical data, TR-3 wavelength work |   |
|---|---|
| Taken by | Igor Sorensen, 9-24 Sep 2026, notebook IS-7 pp. 41-58 |
| Instrument | Fiber spectrometer, InGaAs array, 900-1700 nm, 8 nm bandwidth, data resampled to 2 nm |
| film\_absorption | Napierian absorption coefficient, 1/cm. Water: tap water at 1 °C. Ice: clear, bubble-free, -5 °C. Cells 0.10, 0.50, 2.0 and 10 mm, best cell used for each band |
| surfaces\_dry | Diffuse reflectance (0-1), 30° illumination, 30° view, against a Spectralon reference. Dry samples except the snow columns |
| Repeatability | Absorption about 1 %. Reflectance about 2 % of reading |
| Samples | asphalt\_new: 2026 overlay core. asphalt\_aged: 9-yr core. chip\_seal: county road, granite chip. concrete: bridge deck core. paint\_white: thermoplastic with glass beads. snow\_fresh: Loveland Pass, kept at -8 °C. snow\_dirty: plow berm, sanded |
| Below 900 nm | Not measured. At 850 and 905 nm the dry asphalt samples read within 10 % of their 900 nm value on the Si meter |

**Sheet: film\_absorption**

| wavelength\_nm | water\_1C\_per\_cm | ice\_-5C\_per\_cm |
|---|---|---|
| 900 | 0.0662 | 0.06 |
| 902 | 0.0679 | 0.061 |
| 904 | 0.0702 | 0.062 |
| 906 | 0.0727 | 0.0631 |
| 908 | 0.0767 | 0.0639 |
| 910 | 0.0808 | 0.0651 |
| 912 | 0.0844 | 0.066 |
| 914 | 0.089 | 0.0672 |
| 916 | 0.0941 | 0.0685 |
| 918 | 0.0988 | 0.0698 |
| 920 | 0.106 | 0.071 |
| 922 | 0.111 | 0.0726 |
| 924 | 0.12 | 0.0744 |
| 926 | 0.131 | 0.0759 |
| 928 | 0.14 | 0.0772 |
| 930 | 0.152 | 0.079 |
| 932 | 0.165 | 0.0808 |
| 934 | 0.181 | 0.0833 |
| 936 | 0.195 | 0.0837 |
| 938 | 0.212 | 0.0862 |
| 940 | 0.232 | 0.0877 |
| 942 | 0.248 | 0.0908 |
| 944 | 0.268 | 0.0925 |
| 946 | 0.289 | 0.0951 |
| 948 | 0.31 | 0.0975 |
| 950 | 0.33 | 0.1 |
| 952 | 0.35 | 0.102 |
| 954 | 0.367 | 0.106 |
| 956 | 0.39 | 0.11 |
| 958 | 0.405 | 0.113 |
| 960 | 0.421 | 0.118 |
| 962 | 0.431 | 0.123 |
| 964 | 0.44 | 0.126 |
| 966 | 0.451 | 0.131 |
| 968 | 0.456 | 0.137 |
| 970 | 0.462 | 0.143 |
| 972 | 0.459 | 0.147 |
| 974 | 0.459 | 0.152 |
| 976 | 0.454 | 0.156 |
| 978 | 0.456 | 0.161 |
| 980 | 0.449 | 0.165 |
| 982 | 0.449 | 0.168 |
| 984 | 0.444 | 0.173 |
| 986 | 0.435 | 0.176 |
| 988 | 0.431 | 0.179 |
| 990 | 0.423 | 0.184 |
| 992 | 0.418 | 0.186 |
| 994 | 0.412 | 0.19 |
| 996 | 0.403 | 0.192 |
| 998 | 0.395 | 0.196 |
| 1000 | 0.383 | 0.199 |
| 1002 | 0.376 | 0.204 |
| 1004 | 0.366 | 0.211 |
| 1006 | 0.355 | 0.216 |
| 1008 | 0.341 | 0.22 |
| 1010 | 0.33 | 0.23 |
| 1012 | 0.317 | 0.235 |
| 1014 | 0.302 | 0.242 |
| 1016 | 0.291 | 0.249 |

… (342 more rows in the original file)

**Sheet: surfaces\_dry**

| wavelength\_nm | asphalt\_new | asphalt\_aged | chip\_seal | concrete | paint\_white | snow\_fresh | snow\_packed | snow\_dirty |
|---|---|---|---|---|---|---|---|---|
| 900 | 0.0524 | 0.1271 | 0.1961 | 0.3686 | 0.7363 | 0.8857 | 0.8051 | 0.5069 |
| 902 | 0.0521 | 0.1284 | 0.1955 | 0.3721 | 0.7471 | 0.8817 | 0.7907 | 0.5043 |
| 904 | 0.0519 | 0.1295 | 0.196 | 0.3712 | 0.7485 | 0.8834 | 0.7985 | 0.5019 |
| 906 | 0.0519 | 0.1288 | 0.1979 | 0.3735 | 0.7352 | 0.8707 | 0.8012 | 0.5066 |
| 908 | 0.0523 | 0.1284 | 0.1945 | 0.3693 | 0.7357 | 0.8787 | 0.7938 | 0.5036 |
| 910 | 0.0521 | 0.1289 | 0.196 | 0.3749 | 0.7502 | 0.8826 | 0.7949 | 0.5001 |
| 912 | 0.0527 | 0.1286 | 0.197 | 0.3724 | 0.7462 | 0.8708 | 0.7888 | 0.5024 |
| 914 | 0.0522 | 0.1284 | 0.1982 | 0.3765 | 0.7386 | 0.8795 | 0.7953 | 0.5029 |
| 916 | 0.052 | 0.1283 | 0.1954 | 0.3753 | 0.7389 | 0.8827 | 0.7925 | 0.4975 |
| 918 | 0.0519 | 0.129 | 0.1953 | 0.373 | 0.7398 | 0.8808 | 0.7836 | 0.4981 |
| 920 | 0.0524 | 0.129 | 0.1946 | 0.3713 | 0.7428 | 0.8679 | 0.787 | 0.5021 |
| 922 | 0.0528 | 0.1295 | 0.1973 | 0.3726 | 0.7357 | 0.8794 | 0.7792 | 0.4923 |
| 924 | 0.0521 | 0.1287 | 0.1969 | 0.3774 | 0.7477 | 0.866 | 0.7859 | 0.498 |
| 926 | 0.0529 | 0.1296 | 0.1971 | 0.3767 | 0.7373 | 0.8751 | 0.775 | 0.4946 |
| 928 | 0.0529 | 0.1303 | 0.1972 | 0.3755 | 0.7382 | 0.8595 | 0.7818 | 0.4923 |
| 930 | 0.0525 | 0.1292 | 0.1954 | 0.3759 | 0.742 | 0.865 | 0.7734 | 0.4922 |
| 932 | 0.0531 | 0.131 | 0.1987 | 0.3748 | 0.7451 | 0.858 | 0.7708 | 0.4939 |
| 934 | 0.0522 | 0.1293 | 0.1987 | 0.3738 | 0.7409 | 0.8747 | 0.7774 | 0.4952 |
| 936 | 0.0521 | 0.1294 | 0.1962 | 0.3748 | 0.7419 | 0.8681 | 0.7708 | 0.4923 |
| 938 | 0.0529 | 0.1296 | 0.197 | 0.3749 | 0.7478 | 0.8556 | 0.7687 | 0.4909 |
| 940 | 0.053 | 0.1292 | 0.1968 | 0.3741 | 0.7409 | 0.8552 | 0.7661 | 0.4841 |
| 942 | 0.0531 | 0.1291 | 0.1971 | 0.3766 | 0.7403 | 0.8635 | 0.7577 | 0.4812 |
| 944 | 0.053 | 0.1295 | 0.2002 | 0.381 | 0.7449 | 0.8598 | 0.7635 | 0.4865 |
| 946 | 0.0526 | 0.1303 | 0.1994 | 0.3722 | 0.7433 | 0.8545 | 0.7559 | 0.4848 |
| 948 | 0.0533 | 0.13 | 0.1971 | 0.3779 | 0.7402 | 0.8547 | 0.7601 | 0.4811 |
| 950 | 0.053 | 0.1318 | 0.2008 | 0.3769 | 0.7379 | 0.8549 | 0.7606 | 0.4819 |
| 952 | 0.0535 | 0.1306 | 0.1991 | 0.3743 | 0.743 | 0.8491 | 0.7566 | 0.482 |
| 954 | 0.0533 | 0.1306 | 0.1989 | 0.378 | 0.7427 | 0.8401 | 0.7484 | 0.4805 |
| 956 | 0.0529 | 0.1306 | 0.1979 | 0.3824 | 0.7435 | 0.8429 | 0.7426 | 0.469 |
| 958 | 0.0535 | 0.1315 | 0.1981 | 0.3743 | 0.7374 | 0.8486 | 0.7521 | 0.4712 |
| 960 | 0.0536 | 0.1313 | 0.1988 | 0.3781 | 0.7329 | 0.8479 | 0.7411 | 0.4746 |
| 962 | 0.0537 | 0.1316 | 0.2025 | 0.3752 | 0.7341 | 0.8478 | 0.7412 | 0.4706 |
| 964 | 0.0533 | 0.1321 | 0.198 | 0.3806 | 0.7499 | 0.8452 | 0.7283 | 0.4717 |
| 966 | 0.0532 | 0.1328 | 0.1985 | 0.3795 | 0.7372 | 0.838 | 0.7288 | 0.4641 |
| 968 | 0.0538 | 0.131 | 0.2005 | 0.3788 | 0.7362 | 0.8346 | 0.7279 | 0.4665 |
| 970 | 0.0536 | 0.1323 | 0.1998 | 0.3782 | 0.737 | 0.8404 | 0.7194 | 0.4694 |
| 972 | 0.0536 | 0.132 | 0.1988 | 0.3809 | 0.7327 | 0.8239 | 0.7212 | 0.4598 |
| 974 | 0.054 | 0.1322 | 0.203 | 0.3814 | 0.7342 | 0.8231 | 0.7125 | 0.4583 |
| 976 | 0.0541 | 0.1317 | 0.1997 | 0.3769 | 0.7418 | 0.8302 | 0.7109 | 0.4501 |
| 978 | 0.054 | 0.1327 | 0.1993 | 0.3758 | 0.7429 | 0.8235 | 0.699 | 0.4546 |
| 980 | 0.0538 | 0.1328 | 0.1999 | 0.3791 | 0.734 | 0.8113 | 0.7031 | 0.4517 |
| 982 | 0.0544 | 0.1328 | 0.2009 | 0.3818 | 0.7374 | 0.8028 | 0.6984 | 0.4474 |
| 984 | 0.0536 | 0.132 | 0.2012 | 0.3795 | 0.7366 | 0.8003 | 0.6909 | 0.4445 |
| 986 | 0.054 | 0.1332 | 0.2016 | 0.384 | 0.7392 | 0.8063 | 0.6802 | 0.4409 |
| 988 | 0.0542 | 0.1321 | 0.201 | 0.3803 | 0.736 | 0.7968 | 0.6716 | 0.4378 |
| 990 | 0.0537 | 0.1317 | 0.2002 | 0.3795 | 0.736 | 0.7986 | 0.6689 | 0.4376 |
| 992 | 0.0539 | 0.1337 | 0.2025 | 0.3815 | 0.735 | 0.783 | 0.6665 | 0.4393 |
| 994 | 0.0545 | 0.133 | 0.2008 | 0.3778 | 0.7346 | 0.7915 | 0.6588 | 0.4293 |
| 996 | 0.0542 | 0.132 | 0.2004 | 0.3789 | 0.7321 | 0.7803 | 0.6552 | 0.4279 |
| 998 | 0.054 | 0.1328 | 0.2021 | 0.3802 | 0.738 | 0.7807 | 0.6568 | 0.4246 |
| 1000 | 0.0549 | 0.1335 | 0.2027 | 0.3799 | 0.7396 | 0.7856 | 0.6439 | 0.423 |
| 1002 | 0.0545 | 0.1343 | 0.2009 | 0.3854 | 0.7297 | 0.7745 | 0.6345 | 0.4229 |
| 1004 | 0.0545 | 0.1335 | 0.201 | 0.3839 | 0.7391 | 0.7731 | 0.6407 | 0.4196 |
| 1006 | 0.0551 | 0.1332 | 0.2014 | 0.3825 | 0.7324 | 0.7599 | 0.6339 | 0.4148 |
| 1008 | 0.0541 | 0.1331 | 0.2009 | 0.3812 | 0.7394 | 0.7579 | 0.6334 | 0.4138 |
| 1010 | 0.0544 | 0.133 | 0.2014 | 0.3847 | 0.7376 | 0.7519 | 0.6246 | 0.4105 |
| 1012 | 0.0544 | 0.134 | 0.2029 | 0.3852 | 0.7244 | 0.7607 | 0.6197 | 0.408 |
| 1014 | 0.0551 | 0.1336 | 0.2029 | 0.3818 | 0.7273 | 0.7489 | 0.618 | 0.4054 |
| 1016 | 0.0545 | 0.1348 | 0.1993 | 0.3795 | 0.7355 | 0.7523 | 0.6142 | 0.4082 |

… (342 more rows in the original file)

## photonics\_quotes\_oct2026.xlsx

[Open the file](inputs/photonics_quotes_oct2026.xlsx) · Excel workbook, 13 KB

**Sheet: quotes**

| Photonics quotes for TR-3, collected by Monique Kealoha, 28 Sep - 14 Oct 2026. USD each, delivered Denver. Power is the average as we would run it, from the 12 V feed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Group | Item | Vendor part no. | Vendor | Description | Wavelength nm | Key spec from data sheet | Op temp min °C | Op temp max °C | Avg power W | Price qty 25 | Price qty 250 | Price qty 1000 | Lead weeks | Laser class / risk group | Quote ref |
| Emitter | E-01 | LX980-T56 | Quillon Photonics | Laser diode 980 nm, FP, TO-56, 20 mW cw | 980 | λ ±5 nm at 45 °C | -40 | 85 | 0.12 | 14.2 | 9.8 | 8.6 | 6 | 3B (bare) | QP-26-1187 |
| Emitter | E-02 | LX1064-T56 | Quillon Photonics | Laser diode 1064 nm, FP, TO-56, 20 mW cw | 1064 | λ ±4 nm at 45 °C | -40 | 75 | 0.12 | 52 | 38.5 | 34.9 | 10 | 3B (bare) | QP-26-1187 |
| Emitter | E-03 | LX1310-T56 | Quillon Photonics | Laser diode 1310 nm, FP, TO-56, 10 mW cw | 1310 | λ ±5 nm at 45 °C | -40 | 85 | 0.12 | 11.9 | 8.4 | 7.2 | 4 | 3B (bare) | QP-26-1187 |
| Emitter | E-04 | LX1450-T56 | Quillon Photonics | Laser diode 1450 nm, FP, TO-56, 15 mW cw | 1450 | λ ±3 nm at 45 °C, selected | -40 | 75 | 0.12 | 61 | 46 | 42.5 | 12 | 3B (bare) | QP-26-1187 |
| Emitter | E-05 | DF1490-PON | Norhaven Optical | Laser diode 1490 nm, DFB, TO-56, 10 mW cw | 1490 | λ ±3 nm at 45 °C | -40 | 85 | 0.12 | 23 | 17.2 | 14.8 | 5 | 3B (bare) | NO-55310 |
| Emitter | E-06 | LX1550-T56 | Quillon Photonics | Laser diode 1550 nm, FP, TO-56, 10 mW cw | 1550 | λ ±5 nm at 45 °C | -40 | 85 | 0.12 | 17.5 | 12.6 | 10.9 | 4 | 3B (bare) | QP-26-1187 |
| Emitter | E-07 | DF1625-OTDR | Norhaven Optical | Laser diode 1625 nm, DFB, TO-56, 10 mW cw | 1625 | λ ±3 nm at 45 °C | -40 | 80 | 0.13 | 69 | 54 | 49 | 11 | 3B (bare) | NO-55310 |
| Emitter | E-08 | DF1650-GS | Norhaven Optical | Laser diode 1650 nm, DFB, TO-56, 10 mW cw | 1650 | λ ±2 nm at 45 °C | -20 | 70 | 0.13 | 92 | 71 | 66 | 18 | 3B (bare) | NO-55310 |
| Surface sensing, other | S-01 | MS-1350/1650 | Ostrava MEMS GmbH | MEMS NIR spectrometer, 1350-1650 nm, with halogen source |   | 16 nm resolution, 5 scans/s | -10 | 50 | 2.6 | 455 | 385 | 352 | 14 | n/a | OM-2026-0932 |
| Surface sensing, other | S-02 | PX-POL4 | Calderwood Vision | 4-angle polarization camera module, Si, mono |   | 400-1000 nm, 5 MP, 30 fps | -30 | 70 | 3.1 | 520 | 438 | 410 | 9 | n/a | CV-7714 |
| Detector | D-01 | IG17-2000 | Norhaven Optical | InGaAs photodiode, 2 mm, TO-5, 900-1700 nm |   | 0.75 A/W at 1064, 0.90 at 1310, 1.0 at 1550; Id 4 nA at 45 °C | -40 | 85 | 0.05 | 41 | 34 | 30.5 | 6 | n/a | NO-55310 |
| Detector | D-02 | GE18-3000 | Norhaven Optical | Germanium photodiode, 3 mm, TO-5, 800-1800 nm |   | 0.50 A/W at 1064, 0.85 at 1550; Id 9 µA at 45 °C | -40 | 60 | 0.05 | 46 | 39 | 35.5 | 8 | n/a | NO-55310 |
| Detector | D-03 | IG22-1000-TE | Norhaven Optical | Extended InGaAs, 1 mm, 1-stage cooler, 900-2200 nm |   | 1.1 A/W at 1550; Id 1.5 µA at -10 °C chip | -40 | 70 | 1.4 | 248 | 210 | 196 | 12 | n/a | NO-55310 |
| Optics | O-01 | AC-9-NIR | Front Range Lens Supply | Molded asphere collimator, 9 mm, AR 1000-1650 nm |   | one per emitter | -40 | 85 | 0 | 8.1 | 6.4 | 5.7 | 5 | n/a | FRL-4471 |
| Optics | O-02 | RL-25-NIR | Front Range Lens Supply | Receiver lens, 25 mm f/1, AR 1000-1650 nm |   | one per head | -40 | 85 | 0 | 24 | 19 | 17.1 | 5 | n/a | FRL-4471 |
| Optics | O-03 | LP950-12 | Front Range Lens Supply | Long-pass filter, 950 nm cut-on, 12.5 mm, OD4 to 930 nm |   | T &gt; 92 % 970-1700 nm | -50 | 100 | 0 | 16.5 | 13 | 11.6 | 6 | n/a | FRL-4471 |
| Window | W-01 | B270-25 | Front Range Lens Supply | B270 window, 25 x 2 mm, uncoated |   | T 91 %, 350-2000 nm | -50 | 120 | 0 | 7.4 | 6.1 | 5.2 | 3 | n/a | FRL-4471 |
| Window | W-02 | FS-25-AR | Front Range Lens Supply | Fused silica window, 25 x 2 mm, AR 1000-1600 nm |   | T &gt; 97 % in band | -50 | 120 | 0 | 27 | 22 | 19.8 | 5 | n/a | FRL-4471 |
| Window | W-03 | SA-25-AR | Belcourt Crystal | Sapphire window, 25 x 2 mm, inner face AR 1000-1650 nm |   | T &gt; 91 %, 1000-1650 nm | -50 | 200 | 0 | 57 | 46 | 41 | 8 | n/a | BC-20619 |
| Window | W-04 | SA-20-U | Belcourt Crystal | Sapphire window, 20 x 2 mm, uncoated |   | T &gt; 84 %, 0.3-4.5 µm; opaque past 6 µm | -50 | 200 | 0 | 38 | 31 | 28 | 8 | n/a | BC-20619 |
| Window | W-05 | GE-20-DLC | Belcourt Crystal | Germanium window, 20 x 2 mm, DLC outside, AR inside |   | T 88 % average, 8-12 µm | -50 | 90 | 0 | 71 | 58 | 53 | 10 | n/a | BC-20619 |
| Window | W-06 | ZS-20-AR | Belcourt Crystal | Zinc selenide window, 20 x 2 mm, AR both sides |   | T 96 % average, 8-12 µm | -50 | 120 | 0 | 62 | 49 | 45 | 10 | n/a | BC-20619 |
| Window | W-07 | PE-20 | Belcourt Crystal | HDPE IR window, 20 x 0.5 mm |   | T 68 % average, 8-14 µm | -40 | 70 | 0 | 4.4 | 3.2 | 2.6 | 3 | n/a | BC-20619 |
| Window | W-08 | BF-4530-HC | Front Range Lens Supply | Borosilicate window, 45 x 30 x 3 mm, hard coat outside |   | T &gt; 90 %, 420-1100 nm | -50 | 150 | 0 | 18 | 14 | 12.4 | 5 | n/a | FRL-4471 |
| Thermal | T-01 | TP-10F | Hollis Thermal | Thermopile module 8-14 µm, 10° full field of view, I2C |   | ±0.3 °C (target -40 to +60 °C), 0.2 s | -40 | 85 | 0.02 | 17.2 | 13.9 | 12 | 4 | n/a | HT-3308 |
| Thermal | T-02 | TP-05F | Hollis Thermal | Thermopile module 8-14 µm, 5° full field of view, I2C |   | ±0.3 °C (target -40 to +60 °C), 0.25 s | -40 | 85 | 0.03 | 36 | 29.5 | 26.4 | 6 | n/a | HT-3308 |
| Thermal | T-03 | IRP-15 | Hollis Thermal | Industrial pyrometer 8-14 µm, 15:1, own housing, 4-20 mA |   | ±1.0 °C, 0.15 s | -20 | 80 | 0.9 | 139 | 118 | 110 | 7 | n/a | HT-3308 |
| Thermal | T-04 | PBS-35 | Hollis Thermal | PbSe pyrometer 3-5 µm, 20:1, cooled detector |   | ±1.0 °C above +30 °C, 5 ms | -20 | 60 | 3 | 395 | 340 | 318 | 13 | n/a | HT-3308 |
| Thermal | T-05 | MB-80 | Calderwood Vision | Microbolometer core 80 x 62, 8-14 µm, 45° |   | ±3 °C, 9 Hz | -40 | 70 | 0.2 | 168 | 139 | 128 | 9 | n/a | CV-7714 |
| Height | H-01 | VC940-4M | Aldine Ranging | VCSEL time-of-flight sensor 940 nm | 940 | 4 m indoors; 0.8 m at 100 klux on a 10 % target; ±20 mm | -30 | 85 | 0.1 | 7 | 5.4 | 4.7 | 5 | 1 | AR-11852 |
| Height | H-02 | PL905-10 | Aldine Ranging | Pulsed laser ranging module 905 nm | 905 | 0.1-10 m; to 3 m at 100 klux on a 3 % target; ±15 mm | -40 | 70 | 1.1 | 79 | 64 | 58.5 | 8 | 1 | AR-11852 |
| Height | H-03 | TRI655-2K | Aldine Ranging | Laser triangulation sensor 655 nm | 655 | 0.5-2.5 m; ±2 mm; 40 klux max | -10 | 50 | 1.8 | 171 | 142 | 133 | 6 | 2 | AR-11852 |
| Height | H-04 | PL1550-50 | Aldine Ranging | Pulsed laser ranging module 1550 nm | 1550 | 0.3-50 m; 10 % target or brighter; ±20 mm | -40 | 65 | 2.4 | 465 | 410 | 385 | 15 | 1 | AR-11852 |
| Height | H-05 | US40-3 | Aldine Ranging | Ultrasonic distance sensor 40 kHz |   | 0.3-3 m; ±1 % still air; loses echo on loose snow | -30 | 70 | 0.3 | 28 | 22.5 | 20.1 | 4 | n/a | AR-11852 |
| Visibility | V-01 | FS42-850 | Meridian Met Sensors | Forward-scatter head, 850 nm LED, 42°, heated hoods | 850 | MOR 10-2000 m, ±12 %; fork 240 mm, IP67 | -40 | 60 | 1.6 | 219 | 186 | 171 | 12 | n/a | MM-0457 |
| Visibility | V-02 | TX06-880 | Meridian Met Sensors | Folded transmissometer, 880 nm, 0.6 m total path | 880 | Transmission stability ±0.5 % | -40 | 60 | 1.1 | 144 | 120 | 112 | 10 | n/a | MM-0457 |
| Visibility | V-03 | BS-850 | Meridian Met Sensors | Backscatter visibility sensor, 850 nm LED | 850 | MOR 10-1000 m; ±15 % in fog, ±50 % in snow (factory curve is for fog) | -40 | 60 | 0.9 | 113 | 95 | 88 | 8 | n/a | MM-0457 |
| Illumination | L-01 | BAR-850-IP69 | Calderwood Vision | LED bar 850 nm, 60 x 45°, IP69K | 850 | 3.4 W radiant while on; 55 % lands in the picture area | -40 | 60 | 0.35 | 46 | 38 | 34.5 | 5 | RG0 | CV-7714 |
| Illumination | L-02 | BAR-940-IP69 | Calderwood Vision | LED bar 940 nm, 60 x 45°, IP69K | 940 | 2.9 W radiant while on; 55 % lands in the picture area | -40 | 60 | 0.35 | 49 | 41 | 37 | 5 | RG0 | CV-7714 |
| Illumination | L-03 | BAR-WHT-IP69 | Calderwood Vision | LED bar white 5000 K, 60 x 45°, IP69K |   | 620 lm while on | -40 | 60 | 0.4 | 35 | 29 | 26.5 | 3 | RG1 | CV-7714 |
| Window fouling | F-01 | SBK-850 | Norhaven Optical | Side-lit backscatter pair: 850 nm LED and Si photodiode, fits behind a 25 mm window rim | 850 | 0-40 % transmission loss, ±4 %; any film that scatters | -40 | 85 | 0.05 | 6.2 | 4.6 | 4 | 5 | RG0 | NO-55310 |
| Window fouling | F-02 | CAP-25 | Hollis Thermal | Capacitive film ring for 25 mm window |   | Water only | -40 | 85 | 0.02 | 11 | 8.7 | 7.9 | 7 | n/a | HT-3308 |
| Salt | C-01 | RP785-P | Ostrava MEMS GmbH | Raman probe 785 nm, 300 mW, with spectrometer | 785 | 7.5 mm working distance; 1-10 s per reading | 5 | 40 | 9 | 4350 | 3900 | 3700 | 20 | 3B | OM-2026-0932 |
| Salt | C-02 | RI-INL | Hollis Thermal | Inline prism refractometer, 590 nm LED | 590 | Brix 0-40, ±0.1; liquid must wet the prism | 0 | 60 | 0.8 | 352 | 310 | 294 | 9 | n/a | HT-3308 |

… (more columns in the original file)

**Sheet: quote\_log**

| Quote ref | Vendor | Dated | Good until | Notes |
|---|---|---|---|---|
| QP-26-1187 | Quillon Photonics | 2026-09-30 | 2026-12-31 | Mixed-wavelength order counts toward the price break |
| NO-55310 | Norhaven Optical | 2026-10-02 | 2026-12-31 |   |
| OM-2026-0932 | Ostrava MEMS GmbH | 2026-10-09 | 2026-11-30 | Quoted in EUR, converted at their rate, duty included |
| CV-7714 | Calderwood Vision | 2026-09-28 | 2027-01-15 |   |
| FRL-4471 | Front Range Lens Supply | 2026-10-05 | 2027-03-31 | Will hold TR-2 prices for TR-3 |
| BC-20619 | Belcourt Crystal | 2026-10-07 | 2026-12-15 | Min lot 50 on coated parts |
| HT-3308 | Hollis Thermal | 2026-10-01 | 2026-12-31 |   |
| AR-11852 | Aldine Ranging | 2026-10-14 | 2027-01-14 |   |
| MM-0457 | Meridian Met Sensors | 2026-10-12 | 2026-12-31 | Sample head on the shelf in Denver, PM has it |
