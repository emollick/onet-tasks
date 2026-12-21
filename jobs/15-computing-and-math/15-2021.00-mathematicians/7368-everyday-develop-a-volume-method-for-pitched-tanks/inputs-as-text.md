# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## D-0412\_tank\_geometry.pdf

[Open the file](inputs/D-0412_tank_geometry.pdf) · PDF, 42 KB

```
liquid surface (true horizontal)
probe_in
l_in  (shell, tangent to tangent)
h
d_in
fall_in
LOW END
x = 0 at tangent
HIGH END
x = l_in at tangent
probe, square to shell
depth
depth
depth
BRIAR CREEK TANK GAUGING, INC.   Charlotte, NC
TANK GEOMETRY AND SIGN CONVENTIONS, VT-2
DWG D-0412  REV A
DRAWN R. ROJAS
3/6/2026   NTS
SIDE ELEVATION, pitch exaggerated
HEAD PROFILES, section through tank axis, inside surface
FL  flat
depth = 0
FD  flanged and dished
dish radius = D
knuckle radius = 0.06 D
depth = 0.16934 D
EL  2:1 elliptical
semi-axes D/2 and D/4
depth = D/4
HE  hemispherical
radius = D/2
depth = D/2
NOTES
1. All dimensions are inside dimensions, inches. D = d_in.
2. l_in includes any straight flange on the heads.
    Head depth is outside l_in.
3. fall_in is the rise of the shell bottom from the low-end
    tangent to the high-end tangent. Slope = fall_in / l_in.
4. h is measured along the probe, from the inside bottom
    of the shell, square to the shell. The probe reads
    from h = 0 to h = d_in.
5. Every head is a surface of revolution about the tank axis.
6. A flat bulkhead in a compartment tank is an FL head.
```

## ENG-118\_revB.docx

[Open the file](inputs/ENG-118_revB.docx) · Word document, 38 KB

#### ENG-118 VT-2 volume routine, requirements

Briar Creek Tank Gauging, Inc. Rev B, 3/9/2026 R. Rojas, Firmware

##### 1. Scope

Replaces vol_34 and height_34 in TG-200 console firmware 4.0. Horizontal cylindrical tanks, pitched or level, any mix of the four head types, probe at any point along the shell. Geometry and signs are on drawing D-0412.

##### 2. Interface

Python module tankvol.py, Python 3.10 or later, standard library only. Inches and US gallons (231 cu in).

| Call               | Returns                                                   |
|--------------------|-----------------------------------------------------------|
| capacity(tank)     | Full geometric volume, gal. 0.0 if the tank record is bad |
| volume(tank, h_in) | (gal, status)                                             |
| height(tank, gal)  | (h_in, status)                                            |

tank is a dict with keys d_in, l_in, head_low, head_high, fall_in, probe_in. Head codes are "FL", "FD", "EL", "HE".

| Field    | Accepted range               |
|----------|------------------------------|
| d_in     | 36 to 144                    |
| l_in     | 24 to 800                    |
| fall_in  | 0 to 0.5 in per foot of l_in |
| probe_in | 0 to l_in                    |

##### 3. Status codes

| Code   | volume()                                                                        | height()                                               |
|--------|---------------------------------------------------------------------------------|--------------------------------------------------------|
| 0 OK   | 0 \< h \< d_in                                                                  | Volume is within the probe's range                     |
| 1 LOW  | h \<= 0. Return the volume at h = 0, which is what the low end can still hold   | gal is at or below the volume at h = 0. Return 0.0     |
| 2 HIGH | h \>= d_in. Return the volume at h = d_in                                       | gal is at or above the volume at h = d_in. Return d_in |
| 3 BAD  | Any input non-finite, or the tank out of range or head code unknown. Return 0.0 | Same                                                   |

##### 4. Accuracy and behavior

- volume() within 0.02% of capacity of the exact geometric volume, anywhere in the ranges above.

- height(volume(h)) returns h within 0.01 in, for h from 0.5 in to d_in - 0.5 in.

- A rising level never gives a falling volume, at the probe's 0.01 in resolution.

##### 5. Compute limits

The processor does double precision in software, and the console scans 8 tanks a second alongside the display.

- volume(): no more than 300 sqrt and trig calls in total, worst case.

- height(): no more than 15 evaluations of the volume, worst case.

- Fixed loop bounds. No recursion, no arrays sized at run time, no tables stored per tank.

- Constant tables shared by all tanks are fine, up to 64 doubles.

##### 6. Strapping charts

Workbook strapping_charts.xlsx, one sheet per tank, sheet name = Tank ID. Top of sheet: the tank record and capacity. Then:

- height at each whole inch from 0 to d_in, and volume to the nearest gallon;

- volume at h = 0, to 0.1 gal;

- probe height at 90% of capacity (high-level alarm) and at 95% (shutoff), to 0.1 in, rounded down.

##### 7. Method note

Enough to port and maintain the routine without calling the author: formulas, constants, the logic of the inverse, and the evidence that sections 4 and 5 are met. Also two checks against real data:

- Yadkin chart PT-4072 (tank 2615-01): within 1 gal at every inch.

- Water fill of 3/4/2026 (tank 2618-01): within 0.5% of capacity at every reading.

Rev A 2/20/2026 first issue. Rev B 3/9/2026 added status codes, raised the volume() budget from 200 to 300 calls.

## tank\_schedule.xlsx

[Open the file](inputs/tank_schedule.xlsx) · Excel workbook, 7 KB

**Sheet: Schedule**

| Briar Creek Tank Gauging, Inc. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tank schedule, sites waiting on VT-2 charts |   |   |   |   |   |   |   |   |   |   |   |
| H. Lawson, Field Service. Rev 3/9/2026. All dimensions inches, field or mfr drawing. |   |   |   |   |   |   |   |   |   |   |   |
| Tank ID | Site | Product | Inside dia. D | Shell length L (tan to tan) | Head, low end | Head, high end | Fall over L | Probe from low-end tangent | Full vol keyed into 3.4 (gal) | Construction | Notes |
| 2611-01 | Lowder Oil, Pineville | ULSD | 96 | 297 | FD | FD | 2.5 | 148.5 | 10000 | UG steel, 2014 | Probe at center bung |
| 2611-02 | Lowder Oil, Pineville | E10 regular | 120 | 406 | FL | FL | 4.25 | 382 | 20000 | UG steel, 1998 | Probe in old vent bung, high end. Fall re-shot 2/24 |
| 2611-03A | Lowder Oil, Monroe | E10 regular | 96 | 240 | FD | FL | 1.75 | 30 | 8000 | UG steel 2-compartment, 2009 | Low compartment, flat bulkhead at high end |
| 2611-03B | Lowder Oil, Monroe | E10 premium | 96 | 120 | FL | FD | 0.875 | 94 | 4000 | UG steel 2-compartment, 2009 | High compartment, same shell as 03A |
| 2614-01 | Steele Creek Farm Supply | Off-road diesel | 64 | 144 | FL | FL | 1.125 | 132 | 2000 | AG steel on saddles | Saddles have settled |
| 2615-01 | Mint Hill Medical Plaza | Generator #2 | 72 | 211.5 | FD | FD | 0 | 105.75 | 4000 | AG steel, 2025 | Dead level. Mfr chart on file (Yadkin PT-4072) |
| 2617-01 | Union County pump sta. 6 | Generator #2 | 92 | 286 | HE | HE | 3 | 18 | 10000 | UG fiberglass | ID taken inside ribs |
| 2618-01 | Derita Asphalt | Burner fuel | 84 | 252 | EL | EL | 5 | 216 | 6500 | AG, converted pressure vessel | Water fill 3/4/26, see log |
| Head codes: FL flat, FD flanged and dished, EL 2:1 elliptical, HE hemispherical. Profiles on drawing D-0412. |   |   |   |   |   |   |   |   |   |   |   |
| Fall shot with digital level on the shell at both tangents, read to 1/8 in. Two-compartment tank: each compartment listed with its own L, fall and probe. |   |   |   |   |   |   |   |   |   |   |   |

## volcalc\_34.c

[Open the file](inputs/volcalc_34.c) · C file, 1 KB

```
/* volcalc_34.c
 * Briar Creek Tank Gauging, Inc.   TG-200 console firmware 3.4
 * Horizontal tank volume from probe height.
 *
 * 2017-08-14  ER   first release
 * 2019-02-06  ER   clamp height, was returning NaN on overfill
 * 2022-10-19  RR   double, was float
 *
 * One-point profile. Tank is level, ends are flat. full_gal is keyed in at
 * setup from the nameplate, the curve is scaled to it.
 */
#include <math.h>

#define PI 3.14159265358979

/* h_in    product height at the probe, inches
 * d_in    inside diameter, inches
 * full_gal  full volume keyed in at setup, US gallons */
double vol_34(double h_in, double d_in, double full_gal)
{
    double r = d_in / 2.0;
    double s, area;

    if (h_in <= 0.0)  return 0.0;
    if (h_in >= d_in) return full_gal;

    s = h_in - r;
    area = r * r * (PI / 2.0 + asin(s / r)) + s * sqrt(r * r - s * s);
    return full_gal * area / (PI * r * r);
}

/* height for a given volume, used for the 90 / 95 pct setpoints.
 * bisection, runs once at setup */
double height_34(double gal, double d_in, double full_gal)
{
    double lo = 0.0, hi = d_in, mid = 0.0;
    int i;

    for (i = 0; i < 20; i++) {
        mid = 0.5 * (lo + hi);
        if (vol_34(mid, d_in, full_gal) < gal) lo = mid; else hi = mid;
    }
    return mid;
}
```

## water\_fill\_2618-01.xlsx

[Open the file](inputs/water_fill_2618-01.xlsx) · Excel workbook, 6 KB

**Sheet: Fill log**

| Water fill log |   |   |   |   |   |
|---|---|---|---|---|---|
| Tank | 2618-01 Derita Asphalt, burner fuel |   |   |   |   |
| Date | 3/4/2026, start 8:20 AM |   |   |   |   |
| By | H. Lawson, E. Wood |   |   |   |   |
| Meter | 2 in turbine, S/N 70418, cal. 11/18/2025, +/-0.25% of throughput |   |   |   |   |
| Dip | Steel stick through the probe bung, square to shell, read to 1/8 in |   |   |   |   |
| Start | Tank dry and empty, meter zeroed |   |   |   |   |
| Temp | Water 54 F in, no temperature correction |   |   |   |   |
| Rdg | Time | Meter total (gal) | Dip (in) | 3.4 console (gal) | Remarks |
| 1 | 8:27 | 131.2 | 2.625 | 60 | Low end only, first water on stick |
| 2 | 8:40 | 456.4 | 8.5 | 344 |   |
| 3 | 8:52 | 774.4 | 13 | 640 |   |
| 4 | 9:04 | 1090.8 | 16.875 | 931 |   |
| 5 | 9:17 | 1418.1 | 20.75 | 1249 |   |
| 6 | 9:31 | 1777.4 | 24.5 | 1577 |   |
| 7 | 9:43 | 2093.9 | 27.875 | 1885 | Waited for surface to settle |
| 8 | 9:55 | 2401.4 | 30.875 | 2167 |   |
| 9 | 10:08 | 2746.1 | 34.25 | 2491 |   |
| 10 | 10:21 | 3070.1 | 37.5 | 2807 |   |
| 11 | 11:00 | 3432.6 | 40.875 | 3139 | Moved hydrant hose, 25 min |
| 12 | 11:13 | 3763.6 | 44.125 | 3459 |   |
| 13 | 11:25 | 4084 | 47.25 | 3766 |   |
| 14 | 11:37 | 4379.3 | 50.25 | 4058 |   |
| 15 | 11:51 | 4745.5 | 53.75 | 4392 |   |
| 16 | 12:04 | 5069.2 | 57.25 | 4719 |   |
| 17 | 12:16 | 5366.4 | 60.5 | 5012 |   |
| 18 | 12:29 | 5715.3 | 64.5 | 5356 |   |
| 19 | 12:42 | 6040.4 | 68.75 | 5695 |   |
| 20 | 12:55 | 6374.7 | 73.625 | 6039 | Stopped, 95% |

## yadkin\_chart\_PT-4072.pdf

[Open the file](inputs/yadkin_chart_PT-4072.pdf) · PDF, 4 KB

```
Yadkin Tank & Fabrication Co.
Salisbury, North Carolina
TANK CALIBRATION CHART
Serial no.
PT-4072
Nominal capacity
4,000 gal
Inside diameter
72 in
Shell, tangent to tangent
17 ft 7-1/2 in
Heads
Flanged and dished, both ends
Dish radius / knuckle
72 in / 4.32 in
Position
Horizontal, level
Date
09/22/2025
Inches
Gallons
Inches
Gallons
Inches
Gallons
Inches
Gallons
1
10
19
830
37
2,066
55
3,282
2
30
20
893
38
2,138
56
3,341
3
55
21
957
39
2,209
57
3,399
4
84
22
1,021
40
2,280
58
3,455
5
117
23
1,087
41
2,351
59
3,510
6
153
24
1,154
42
2,422
60
3,563
7
193
25
1,221
43
2,492
61
3,614
8
235
26
1,290
44
2,562
62
3,663
9
280
27
1,358
45
2,631
63
3,710
10
327
28
1,428
46
2,700
64
3,755
11
376
29
1,497
47
2,768
65
3,797
12
427
30
1,568
48
2,836
66
3,836
13
480
31
1,638
49
2,902
67
3,873
14
534
32
1,709
50
2,968
68
3,906
15
591
33
1,780
51
3,033
69
3,935
16
648
34
1,852
52
3,097
70
3,960
17
708
35
1,923
53
3,160
71
3,979
18
768
36
1,995
54
3,222
72
3,990
US gallons of 231 cubic inches, to the nearest gallon. Height measured at inside bottom of shell. Chart
is computed from inside dimensions and applies to a level tank only.
```
