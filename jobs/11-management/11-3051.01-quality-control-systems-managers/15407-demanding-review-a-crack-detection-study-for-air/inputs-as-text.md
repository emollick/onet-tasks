# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS-TR-2025-014\_RevA\_EA-32\_POD\_Study.pdf

[Open the file](inputs/BAS-TR-2025-014_RevA_EA-32_POD_Study.pdf) · PDF, 158 KB

```
--- page 1 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 1
BRIGHTWELL ARRAY SYSTEMS, INC.
Everett, Washington
Probability of Detection Study: BoreScan EA-32 Eddy
Current Array for Fastener-Hole Inspection of 7075-T6
Aluminum
Report no.
BAS-TR-2025-014
Revision
A (initial release)
Date
14 November 2025
Prepared by
Bernice Murray, NDE Applications Engineer
Approved by
Joshua Kaplan, Director of Business Development
Test dates
8 September to 3 October 2025, Everett applications lab
Distribution. This report may be given to customers and prospective customers. Response data for individual
specimens are available from Brightwell on request.

--- page 2 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 2
Executive summary
Brightwell carried out a probability of detection (POD) study of the BoreScan EA-32 eddy current array on 3/8 in.
fastener holes in 7075-T6 aluminum. Three operators inspected 53 flawed specimens, giving 159 flaw
inspections, and 60 unflawed holes. The same specimens were inspected with a conventional rotating bolt-hole
probe to provide a baseline. Results were analyzed by the signal-response (â versus a) method of
MIL-HDBK-1823A.
Measure
BoreScan EA-32
Rotary baseline
a50, in.
0.011
0.044
a90, in.
0.019
0.076
a90/95, in.
0.021
0.089
False-call rate
0.4%
0.0%
Scan time per hole
35 s
4 min 20 s
The EA-32 reliably detects flaws less than one quarter the size of those found by the rotary baseline, with a
false-call rate below one half of one percent and at about one seventh of the scan time. Brightwell considers the
system ready for use in place of rotating-probe inspection of 3/8 in. fastener holes.
1. Purpose and scope
The purpose of the study was to establish the detection capability of the EA-32 system with the BP-375
expanding bore probe on corner flaws at fastener holes in aluminum airframe structure, and to compare it with
rotating-probe bolt-hole eddy current (BHEC), the method in general use.
The study covers open holes with fasteners removed, 0.375 in. nominal diameter, in 7075-T6 plate 0.50 in. thick.
Countersinks, bushings, sleeves and multilayer stacks were not included.
2. Equipment
Table 1. EA-32 system as tested
Item
Description
Instrument
BoreScan EA-32, serial 0007, firmware 3.2.1
Probe
BP-375 expanding bore probe, 32 coils in two staggered rows, serial 0112
Usable hole diameter
0.365 to 0.385 in.
Coil size
0.055 in. active diameter, 0.040 in. circumferential pitch
Frequency
400 kHz, absolute mode with digital bridge balance
Display
Unwrapped C-scan of the bore, amplitude color-coded, permanent record saved
Recording range
Responses from 15% to 100% of full screen height (FSH) are recorded as numbers.
Below 15% the channel is treated as noise. Above 100% it is saturated.
2.1 Response gates
The EA-32 software uses two amplitude gates. A response at or above the first gate (G1, 20% FSH) is stored
and shown in amber for the operator to look at. A response at or above the second gate (G2, 40% FSH) is shown
in red and is written to the inspection report as a rejectable indication. Amber responses that stay below G2 are
kept in the scan file but are not reported. Both gates are factory defaults and can be changed by an
administrator.

--- page 3 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 3
2.2 Rotary baseline
The rotary baseline used a hand-held rotating scanner at 1,500 rpm with a 0.375 in. split-core differential probe
at 500 kHz. The reject level was set at 60% FSH. Reject levels from 40% to 60% are found in airframe work;
60% was chosen so that electrical noise from the rotating head would not affect the comparison.
2.3 Reference standard
Both systems were standardized on the same block, BAS-REF-11, at the start of each shift and after each break.
Gain was set so that a 0.030 x 0.030 in. electrical discharge machined (EDM) corner notch in a 0.375 in. hole
gave 60% FSH.
3. Specimens
Specimens were coupons of 7075-T6 plate, 4 x 2 x 0.50 in., each with one reamed 0.375 in. hole. Every flaw is a
single corner flaw at the edge of the hole. Two kinds were made: fatigue cracks, grown in tension from a starter
notch that was then reamed out, and EDM corner notches, cut with a 0.004 in. electrode.
Throughout this report flaw size a is the length of the flaw measured along the axis of the bore. The length on the
face of the coupon, c, was also recorded for every specimen and is listed in Appendix A. EDM notch sizes are
from optical measurement. Crack sizes are from acetate replicas.
Fifty-eight flawed specimens were made. Fifty-three were used in the analysis (see 5.2).
Table 2. Flawed specimens used, by size and type
Bore-axis size a, in.
Fatigue crack
EDM corner notch
Total
under 0.020
1
9
10
0.020 to 0.040
9
11
20
0.040 to 0.060
5
5
10
0.060 to 0.100
5
3
8
0.100 and over
5
0
5
Total
25
28
53
Sixty unflawed holes in coupons of the same plate were included to measure noise and false calls.
4. Test procedure
4.1 Operators
Three Brightwell applications engineers took part. All hold eddy current Level II or III certification under the
company written practice and use the EA-32 daily. Before the rotary runs they were given one day of refresher
training on the rotating scanner.
4.2 Sequence
In the week of 8 September the operators set up and tuned the EA-32 scan plan on the specimen set. The
recorded runs followed from 15 September. Each operator inspected all the flawed specimens once with each
system, in a different shuffled order. Specimens were identified by a coded tag. Unflawed holes were mixed in
and were shared among the operators, each hole being scanned once per system.
4.3 Conditions
All work was done at a bench in the applications laboratory at 68 to 72 °F, with the coupon held in a vise at chest
height. Bores were cleaned with isopropyl alcohol and were free of primer, sealant and fretting product.

--- page 4 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 4
4.4 Recorded value
For flawed specimens the recorded value is the highest response associated with the flaw. For unflawed holes
the bore was divided into eight equal sectors of 45 degrees and the highest response in each sector was
recorded.
5. Analysis
5.1 Method
The natural logarithm of response was regressed on the natural logarithm of flaw size, with normally distributed
residuals of constant variance. POD is the probability that the response to a flaw of size a is at or above the
decision level. Confidence bounds were calculated from the covariance matrix of the fitted intercept, slope and
residual standard deviation by the delta method, one-sided at 95%.
5.2 Data reduction
Five fatigue crack specimens (BA-F12, F13, F16, F18 and F21) were withdrawn before regression because the
flaw length indicated by the EA-32 C-scan was more than 50% below the replica length, and the true size was
therefore considered unconfirmed. They were sent for fractography, and the results were not available when this
report was issued.
Readings outside the recording range of the instrument (under 15% or over 100% FSH) have no numerical value
and were not used in the regression. This left 108 of 159 readings for the EA-32 and 105 of 159 for the rotary
baseline. Each reading was treated as one observation. The number of observations is well above the minimum
of 40 recommended in MIL-HDBK-1823A for signal-response data.
5.3 Decision levels
POD for the EA-32 was evaluated at G1, the level at which the system first alerts the operator. POD for the rotary
baseline was evaluated at its reject level of 60% FSH.
6. Results: flaw detection
Table 3. Regression and POD results, flaw size a in inches
EA-32 at 20% FSH
Rotary at 60% FSH
Readings used
108
105
Intercept (ln % FSH)
6.404
6.648
Slope
0.750
0.819
Residual standard deviation
0.325
0.343
a50
0.0106
0.0443
a90
0.0186
0.0757
a90/95
0.0207
0.0894

--- page 5 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 5
Figure 1. EA-32 response against flaw size, all readings used, with fitted line.
Figure 2. POD curves from Table 3.
Differences between operators were small for the EA-32. The average difference between the highest- and
lowest-reading operator was about 10%. For the rotary baseline it was about 21%.
7. Results: unflawed holes
Table 4. Responses at or above the reportable level in unflawed holes
EA-32 (G2, 40% FSH)
Rotary (60% FSH)
Holes scanned
60
60
Sectors (opportunities)
480
480
Responses at or above level
2
0
False-call rate
0.4%
0.0%
Both EA-32 responses were at the hole edge and were attributed to burrs.

--- page 6 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 6
8. Inspection time
Table 5. Mean time per hole, excluding fastener removal and cleaning
EA-32
Rotary
Set-up and standardization, per shift
11 min
14 min
Scan
35 s
4 min 20 s
Evaluation and recording
50 s
1 min 30 s
9. Discussion
The study followed the signal-response approach of MIL-HDBK-1823A and used more than twice the
recommended number of observations. The a90/95 of 0.021 in. for the EA-32 compares with 0.089 in. for the
rotary baseline, a reduction of 77%. The improvement is attributed to fixed coil position, the absence of rotational
lift-off variation and digital filtering.
Under damage-tolerance principles the repeat inspection interval is set by the time for a crack to grow from the
detectable size to the critical size. A smaller detectable size supports a longer interval. Operators are
encouraged to consider the benefit with their engineering support.
10. Conclusions
1. The EA-32 with BP-375 probe achieved a90/95 = 0.021 in. on corner flaws at 3/8 in. holes in 7075-T6
aluminum.
2. The false-call rate was 0.4%.
3. Detection was better than the rotary baseline by a factor of more than four.
4. Scan time was reduced by 87%.
References
MIL-HDBK-1823A, Nondestructive Evaluation System Reliability Assessment, Department of Defense, 7 April
2009.
ASTM E3023, Standard Practice for Probability of Detection Analysis for â Versus a Data.
S. Gomez, “Array Inspection of Installed-Fastener Lap Joints,” Proc. Inland Northwest NDE Symposium, 2024.

--- page 7 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 7
Appendix A. Flawed specimens used
Specimen
Type
a, in.
c, in.
Specimen
Type
a, in.
c, in.
BA-F01
Crack
0.0988
0.0767
BA-N03
Notch
0.0092
0.0104
BA-F02
Crack
0.0397
0.0296
BA-N04
Notch
0.0405
0.0403
BA-F03
Crack
0.0213
0.0165
BA-N05
Notch
0.0602
0.0599
BA-F04
Crack
0.0325
0.0258
BA-N06
Notch
0.0200
0.0200
BA-F05
Crack
0.1429
0.1072
BA-N07
Notch
0.0405
0.0403
BA-F06
Crack
0.1420
0.1161
BA-N08
Notch
0.0302
0.0293
BA-F07
Crack
0.0452
0.0349
BA-N09
Notch
0.0149
0.0147
BA-F08
Crack
0.0324
0.0241
BA-N10
Notch
0.0073
0.0078
BA-F09
Crack
0.0409
0.0363
BA-N11
Notch
0.0254
0.0252
BA-F10
Crack
0.0730
0.0601
BA-N12
Notch
0.0751
0.0761
BA-F11
Crack
0.0217
0.0180
BA-N13
Notch
0.0225
0.0217
BA-F14
Crack
0.0587
0.0545
BA-N14
Notch
0.0277
0.0278
BA-F15
Crack
0.0222
0.0153
BA-N15
Notch
0.0453
0.0453
BA-F17
Crack
0.1058
0.0844
BA-N16
Notch
0.0353
0.0345
BA-F19
Crack
0.0780
0.0697
BA-N17
Notch
0.0317
0.0314
BA-F20
Crack
0.0254
0.0200
BA-N18
Notch
0.0502
0.0500
BA-F22
Crack
0.0646
0.0497
BA-N19
Notch
0.0201
0.0191
BA-F23
Crack
0.0456
0.0329
BA-N20
Notch
0.0108
0.0095
BA-F24
Crack
0.0482
0.0383
BA-N21
Notch
0.0600
0.0600
BA-F25
Crack
0.1245
0.1154
BA-N22
Notch
0.0150
0.0145
BA-F26
Crack
0.0143
0.0137
BA-N23
Notch
0.0113
0.0117
BA-F27
Crack
0.0257
0.0214
BA-N24
Notch
0.0182
0.0173
BA-F28
Crack
0.1142
0.0934
BA-N25
Notch
0.0252
0.0250
BA-F29
Crack
0.0671
0.0480
BA-N26
Notch
0.0175
0.0180
BA-F30
Crack
0.0382
0.0292
BA-N27
Notch
0.0497
0.0500
BA-N01
Notch
0.0122
0.0119
BA-N28
Notch
0.0351
0.0353
BA-N02
Notch
0.0296
0.0306

--- page 8 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 8
Appendix B. Responses, flawed specimens used (% FSH)
Specimen
EA-32 Op 1
Op 2
Op 3
Rotary Op 1
Op 2
Op 3
BA-F01
>100
>100
>100
94.1
95.7
>100
BA-F02
47.8
39.0
45.4
42.0
40.6
31.1
BA-F03
<15
<15
<15
18.8
19.2
16.7
BA-F04
23.9
22.1
20.9
28.7
39.6
33.2
BA-F05
>100
>100
>100
>100
>100
>100
BA-F06
>100
>100
>100
>100
>100
>100
BA-F07
64.7
56.1
59.3
71.3
59.6
58.3
BA-F08
44.8
34.0
39.9
30.7
33.4
28.3
BA-F09
64.7
53.8
57.4
47.0
41.4
40.8
BA-F10
98.6
>100
95.3
>100
>100
>100
BA-F11
27.7
31.3
28.8
20.0
15.4
17.1
BA-F14
59.0
60.2
46.9
>100
>100
>100
BA-F15
18.2
22.8
18.4
19.0
15.3
18.2
BA-F17
94.9
90.2
88.2
>100
>100
>100
BA-F19
>100
>100
>100
>100
>100
>100
BA-F20
31.8
21.9
27.6
36.7
33.1
29.2
BA-F22
73.9
72.8
68.2
58.7
53.6
65.6
BA-F23
71.8
75.0
79.2
61.1
54.8
55.4
BA-F24
44.9
44.9
48.2
75.3
71.0
66.3
BA-F25
>100
>100
>100
>100
>100
>100
BA-F26
<15
<15
<15
27.4
23.9
24.2
BA-F27
18.9
19.0
17.1
<15
17.4
<15
BA-F28
>100
>100
>100
>100
>100
>100
BA-F29
>100
90.1
90.1
91.5
92.4
78.3
BA-F30
32.7
35.0
30.4
50.6
46.3
37.1
BA-N01
23.1
20.5
19.9
26.2
22.6
26.6
BA-N02
62.2
50.4
69.1
49.2
55.7
47.5
BA-N03
<15
19.8
17.5
<15
<15
<15
BA-N04
84.0
90.1
70.1
95.8
79.4
67.9
BA-N05
>100
>100
>100
>100
>100
>100
BA-N06
41.5
38.5
35.8
40.9
33.9
30.3
BA-N07
78.5
76.7
70.8
>100
90.6
>100
BA-N08
61.3
66.3
56.0
66.6
53.5
49.2
BA-N09
24.0
21.4
18.3
26.9
26.0
23.6
BA-N10
<15
<15
<15
<15
<15
<15
BA-N11
61.2
52.3
46.9
56.4
63.6
43.1
BA-N12
>100
>100
>100
>100
>100
>100
BA-N13
51.5
46.6
37.0
38.1
36.4
33.0
BA-N14
55.9
53.0
52.1
68.5
70.5
51.2
BA-N15
>100
>100
>100
92.5
99.0
87.7
BA-N16
73.1
68.9
64.4
86.8
84.8
63.4
BA-N17
66.6
62.2
67.0
87.6
71.9
72.9

--- page 9 of 9 ---
BAS-TR-2025-014 Rev A   |   Brightwell Array Systems, Inc.
Page 9
Specimen
EA-32 Op 1
Op 2
Op 3
Rotary Op 1
Op 2
Op 3
BA-N18
>100
>100
>100
>100
>100
>100
BA-N19
46.4
32.9
33.4
56.3
37.8
36.0
BA-N20
<15
<15
<15
<15
<15
<15
BA-N21
>100
>100
>100
>100
>100
>100
BA-N22
27.3
28.4
24.9
27.9
25.8
20.5
BA-N23
18.0
15.0
16.4
<15
17.0
16.1
BA-N24
29.3
31.7
32.3
43.4
31.8
28.0
BA-N25
46.8
46.7
41.9
59.9
36.7
37.9
BA-N26
43.1
40.3
37.3
36.5
23.8
28.4
BA-N27
>100
>100
>100
>100
>100
>100
BA-N28
78.4
71.5
73.1
72.3
52.1
66.2
```

## BAS-TR-2025-014\_response\_data.xlsx

[Open the file](inputs/BAS-TR-2025-014_response_data.xlsx) · Excel workbook, 24 KB

**Sheet: Read me**

| BAS-TR-2025-014 response data |   |
|---|---|
| Brightwell Array Systems, Inc. |   |
| Exported 29 April 2026 from the test database (all runs, including withdrawn specimens) |   |
| Sheet | Contents |
| Specimens | All 58 flawed specimens. a = length along bore axis, c = length on front face from hole edge, both in inches. Cracks by replica, notches by optical measurement. |
| EA-32 flaws | Highest response for the flaw, % FSH, one row per specimen and operator |
| Rotary flaws | Same, rotating probe |
| EA-32 blanks | Highest response in each 45 degree sector, 60 unflawed holes. S1 to S8 clockwise from 12 o'clock |
| Rotary blanks | Same, rotating probe |
| &lt;15 | Below recording range |
| &gt;100 | Saturated |
| Standardization | 0.030 x 0.030 in. EDM corner notch = 60% FSH, both systems |

**Sheet: Specimens**

| Specimen | Flaw type | a, in. | c, in. | Used in Rev A | Note |
|---|---|---|---|---|---|
| BA-F01 | Fatigue crack | 0.0988 | 0.0767 | Y |   |
| BA-F02 | Fatigue crack | 0.0397 | 0.0296 | Y |   |
| BA-F03 | Fatigue crack | 0.0213 | 0.0165 | Y |   |
| BA-F04 | Fatigue crack | 0.0325 | 0.0258 | Y |   |
| BA-F05 | Fatigue crack | 0.1429 | 0.1072 | Y |   |
| BA-F06 | Fatigue crack | 0.142 | 0.1161 | Y |   |
| BA-F07 | Fatigue crack | 0.0452 | 0.0349 | Y |   |
| BA-F08 | Fatigue crack | 0.0324 | 0.0241 | Y |   |
| BA-F09 | Fatigue crack | 0.0409 | 0.0363 | Y |   |
| BA-F10 | Fatigue crack | 0.073 | 0.0601 | Y |   |
| BA-F11 | Fatigue crack | 0.0217 | 0.018 | Y |   |
| BA-F12 | Fatigue crack | 0.061 | 0.048 | N | Withdrawn, see report 5.2. To fractography 11/10/25 |
| BA-F13 | Fatigue crack | 0.079 | 0.067 | N | Withdrawn, see report 5.2. To fractography 11/10/25 |
| BA-F14 | Fatigue crack | 0.0587 | 0.0545 | Y |   |
| BA-F15 | Fatigue crack | 0.0222 | 0.0153 | Y |   |
| BA-F16 | Fatigue crack | 0.048 | 0.037 | N | Withdrawn, see report 5.2. To fractography 11/10/25 |
| BA-F17 | Fatigue crack | 0.1058 | 0.0844 | Y |   |
| BA-F18 | Fatigue crack | 0.071 | 0.056 | N | Withdrawn, see report 5.2. To fractography 11/10/25 |
| BA-F19 | Fatigue crack | 0.078 | 0.0697 | Y |   |
| BA-F20 | Fatigue crack | 0.0254 | 0.02 | Y |   |
| BA-F21 | Fatigue crack | 0.057 | 0.046 | N | Withdrawn, see report 5.2. To fractography 11/10/25 |
| BA-F22 | Fatigue crack | 0.0646 | 0.0497 | Y |   |
| BA-F23 | Fatigue crack | 0.0456 | 0.0329 | Y |   |
| BA-F24 | Fatigue crack | 0.0482 | 0.0383 | Y |   |
| BA-F25 | Fatigue crack | 0.1245 | 0.1154 | Y |   |
| BA-F26 | Fatigue crack | 0.0143 | 0.0137 | Y |   |
| BA-F27 | Fatigue crack | 0.0257 | 0.0214 | Y |   |
| BA-F28 | Fatigue crack | 0.1142 | 0.0934 | Y |   |
| BA-F29 | Fatigue crack | 0.0671 | 0.048 | Y |   |
| BA-F30 | Fatigue crack | 0.0382 | 0.0292 | Y |   |
| BA-N01 | EDM notch | 0.0122 | 0.0119 | Y |   |
| BA-N02 | EDM notch | 0.0296 | 0.0306 | Y |   |
| BA-N03 | EDM notch | 0.0092 | 0.0104 | Y |   |
| BA-N04 | EDM notch | 0.0405 | 0.0403 | Y |   |
| BA-N05 | EDM notch | 0.0602 | 0.0599 | Y |   |
| BA-N06 | EDM notch | 0.02 | 0.02 | Y |   |
| BA-N07 | EDM notch | 0.0405 | 0.0403 | Y |   |
| BA-N08 | EDM notch | 0.0302 | 0.0293 | Y |   |
| BA-N09 | EDM notch | 0.0149 | 0.0147 | Y |   |
| BA-N10 | EDM notch | 0.0073 | 0.0078 | Y |   |
| BA-N11 | EDM notch | 0.0254 | 0.0252 | Y |   |
| BA-N12 | EDM notch | 0.0751 | 0.0761 | Y |   |
| BA-N13 | EDM notch | 0.0225 | 0.0217 | Y |   |
| BA-N14 | EDM notch | 0.0277 | 0.0278 | Y |   |
| BA-N15 | EDM notch | 0.0453 | 0.0453 | Y |   |
| BA-N16 | EDM notch | 0.0353 | 0.0345 | Y |   |
| BA-N17 | EDM notch | 0.0317 | 0.0314 | Y |   |
| BA-N18 | EDM notch | 0.0502 | 0.05 | Y |   |
| BA-N19 | EDM notch | 0.0201 | 0.0191 | Y |   |
| BA-N20 | EDM notch | 0.0108 | 0.0095 | Y |   |
| BA-N21 | EDM notch | 0.06 | 0.06 | Y |   |
| BA-N22 | EDM notch | 0.015 | 0.0145 | Y |   |
| BA-N23 | EDM notch | 0.0113 | 0.0117 | Y |   |
| BA-N24 | EDM notch | 0.0182 | 0.0173 | Y |   |
| BA-N25 | EDM notch | 0.0252 | 0.025 | Y |   |
| BA-N26 | EDM notch | 0.0175 | 0.018 | Y |   |
| BA-N27 | EDM notch | 0.0497 | 0.05 | Y |   |
| BA-N28 | EDM notch | 0.0351 | 0.0353 | Y |   |

**Sheet: EA-32 flaws**

| Run | Date | Operator | Specimen | Response, % FSH |
|---|---|---|---|---|
| 1 | 2025-09-15 | Op 1 | BA-F27 | 18.9 |
| 2 | 2025-09-15 | Op 1 | BA-F28 | &gt;100 |
| 3 | 2025-09-15 | Op 1 | BA-F05 | &gt;100 |
| 4 | 2025-09-15 | Op 1 | BA-N11 | 61.2 |
| 5 | 2025-09-15 | Op 1 | BA-N10 | &lt;15 |
| 6 | 2025-09-15 | Op 1 | BA-N24 | 29.3 |
| 7 | 2025-09-15 | Op 1 | BA-F02 | 47.8 |
| 8 | 2025-09-15 | Op 1 | BA-N02 | 62.2 |
| 9 | 2025-09-15 | Op 1 | BA-F14 | 59 |
| 10 | 2025-09-15 | Op 1 | BA-N14 | 55.9 |
| 11 | 2025-09-15 | Op 1 | BA-F23 | 71.8 |
| 12 | 2025-09-15 | Op 1 | BA-N03 | &lt;15 |
| 13 | 2025-09-15 | Op 1 | BA-N19 | 46.4 |
| 14 | 2025-09-15 | Op 1 | BA-F01 | &gt;100 |
| 15 | 2025-09-15 | Op 1 | BA-N05 | &gt;100 |
| 16 | 2025-09-15 | Op 1 | BA-F21 | 17.6 |
| 17 | 2025-09-15 | Op 1 | BA-N07 | 78.5 |
| 18 | 2025-09-15 | Op 1 | BA-N18 | &gt;100 |
| 19 | 2025-09-15 | Op 1 | BA-N04 | 84 |
| 20 | 2025-09-15 | Op 1 | BA-F07 | 64.7 |
| 21 | 2025-09-16 | Op 1 | BA-F19 | &gt;100 |
| 22 | 2025-09-16 | Op 1 | BA-N26 | 43.1 |
| 23 | 2025-09-16 | Op 1 | BA-N23 | 18 |
| 24 | 2025-09-16 | Op 1 | BA-N25 | 46.8 |
| 25 | 2025-09-16 | Op 1 | BA-N20 | &lt;15 |
| 26 | 2025-09-16 | Op 1 | BA-F13 | 40.6 |
| 27 | 2025-09-16 | Op 1 | BA-N12 | &gt;100 |
| 28 | 2025-09-16 | Op 1 | BA-F12 | 39.4 |
| 29 | 2025-09-16 | Op 1 | BA-N28 | 78.4 |
| 30 | 2025-09-16 | Op 1 | BA-F11 | 27.7 |
| 31 | 2025-09-16 | Op 1 | BA-F26 | &lt;15 |
| 32 | 2025-09-16 | Op 1 | BA-N06 | 41.5 |
| 33 | 2025-09-16 | Op 1 | BA-N15 | &gt;100 |
| 34 | 2025-09-16 | Op 1 | BA-F10 | 98.6 |
| 35 | 2025-09-16 | Op 1 | BA-N01 | 23.1 |
| 36 | 2025-09-16 | Op 1 | BA-F17 | 94.9 |
| 37 | 2025-09-16 | Op 1 | BA-F18 | 29.1 |
| 38 | 2025-09-16 | Op 1 | BA-N21 | &gt;100 |
| 39 | 2025-09-16 | Op 1 | BA-F29 | &gt;100 |
| 40 | 2025-09-17 | Op 1 | BA-F06 | &gt;100 |
| 41 | 2025-09-17 | Op 1 | BA-N08 | 61.3 |
| 42 | 2025-09-17 | Op 1 | BA-F22 | 73.9 |
| 43 | 2025-09-17 | Op 1 | BA-N17 | 66.6 |
| 44 | 2025-09-17 | Op 1 | BA-F08 | 44.8 |
| 45 | 2025-09-17 | Op 1 | BA-F15 | 18.2 |
| 46 | 2025-09-17 | Op 1 | BA-N22 | 27.3 |
| 47 | 2025-09-17 | Op 1 | BA-F09 | 64.7 |
| 48 | 2025-09-17 | Op 1 | BA-F03 | &lt;15 |
| 49 | 2025-09-17 | Op 1 | BA-N13 | 51.5 |
| 50 | 2025-09-17 | Op 1 | BA-N09 | 24 |
| 51 | 2025-09-17 | Op 1 | BA-N16 | 73.1 |
| 52 | 2025-09-17 | Op 1 | BA-F20 | 31.8 |
| 53 | 2025-09-17 | Op 1 | BA-F04 | 23.9 |
| 54 | 2025-09-17 | Op 1 | BA-F24 | 44.9 |
| 55 | 2025-09-17 | Op 1 | BA-F25 | &gt;100 |
| 56 | 2025-09-17 | Op 1 | BA-F16 | 26.8 |
| 57 | 2025-09-17 | Op 1 | BA-N27 | &gt;100 |
| 58 | 2025-09-17 | Op 1 | BA-F30 | 32.7 |
| 59 | 2025-09-16 | Op 2 | BA-N26 | 40.3 |

… (115 more rows in the original file)

**Sheet: Rotary flaws**

| Run | Date | Operator | Specimen | Response, % FSH |
|---|---|---|---|---|
| 1 | 2025-09-24 | Op 1 | BA-N24 | 43.4 |
| 2 | 2025-09-24 | Op 1 | BA-F25 | &gt;100 |
| 3 | 2025-09-24 | Op 1 | BA-F03 | 18.8 |
| 4 | 2025-09-24 | Op 1 | BA-N11 | 56.4 |
| 5 | 2025-09-24 | Op 1 | BA-F19 | &gt;100 |
| 6 | 2025-09-24 | Op 1 | BA-F24 | 75.3 |
| 7 | 2025-09-24 | Op 1 | BA-N06 | 40.9 |
| 8 | 2025-09-24 | Op 1 | BA-N28 | 72.3 |
| 9 | 2025-09-24 | Op 1 | BA-N02 | 49.2 |
| 10 | 2025-09-24 | Op 1 | BA-F12 | 96.8 |
| 11 | 2025-09-24 | Op 1 | BA-N27 | &gt;100 |
| 12 | 2025-09-24 | Op 1 | BA-F02 | 42 |
| 13 | 2025-09-24 | Op 1 | BA-F16 | 62.7 |
| 14 | 2025-09-24 | Op 1 | BA-N08 | 66.6 |
| 15 | 2025-09-24 | Op 1 | BA-N10 | &lt;15 |
| 16 | 2025-09-25 | Op 1 | BA-F08 | 30.7 |
| 17 | 2025-09-25 | Op 1 | BA-N16 | 86.8 |
| 18 | 2025-09-25 | Op 1 | BA-N26 | 36.5 |
| 19 | 2025-09-25 | Op 1 | BA-F28 | &gt;100 |
| 20 | 2025-09-25 | Op 1 | BA-F13 | &gt;100 |
| 21 | 2025-09-25 | Op 1 | BA-F23 | 61.1 |
| 22 | 2025-09-25 | Op 1 | BA-N05 | &gt;100 |
| 23 | 2025-09-25 | Op 1 | BA-N25 | 59.9 |
| 24 | 2025-09-25 | Op 1 | BA-N07 | &gt;100 |
| 25 | 2025-09-25 | Op 1 | BA-N09 | 26.9 |
| 26 | 2025-09-25 | Op 1 | BA-N13 | 38.1 |
| 27 | 2025-09-25 | Op 1 | BA-N12 | &gt;100 |
| 28 | 2025-09-25 | Op 1 | BA-N14 | 68.5 |
| 29 | 2025-09-25 | Op 1 | BA-F20 | 36.7 |
| 30 | 2025-09-26 | Op 1 | BA-F04 | 28.7 |
| 31 | 2025-09-26 | Op 1 | BA-N04 | 95.8 |
| 32 | 2025-09-26 | Op 1 | BA-F05 | &gt;100 |
| 33 | 2025-09-26 | Op 1 | BA-F07 | 71.3 |
| 34 | 2025-09-26 | Op 1 | BA-F01 | 94.1 |
| 35 | 2025-09-26 | Op 1 | BA-N21 | &gt;100 |
| 36 | 2025-09-26 | Op 1 | BA-N20 | &lt;15 |
| 37 | 2025-09-26 | Op 1 | BA-F22 | 58.7 |
| 38 | 2025-09-26 | Op 1 | BA-N17 | 87.6 |
| 39 | 2025-09-26 | Op 1 | BA-F17 | &gt;100 |
| 40 | 2025-09-26 | Op 1 | BA-F29 | 91.5 |
| 41 | 2025-09-26 | Op 1 | BA-F27 | &lt;15 |
| 42 | 2025-09-26 | Op 1 | BA-F26 | 27.4 |
| 43 | 2025-09-26 | Op 1 | BA-F11 | 20 |
| 44 | 2025-09-26 | Op 1 | BA-F15 | 19 |
| 45 | 2025-09-29 | Op 1 | BA-N01 | 26.2 |
| 46 | 2025-09-29 | Op 1 | BA-F09 | 47 |
| 47 | 2025-09-29 | Op 1 | BA-N18 | &gt;100 |
| 48 | 2025-09-29 | Op 1 | BA-F10 | &gt;100 |
| 49 | 2025-09-29 | Op 1 | BA-N22 | 27.9 |
| 50 | 2025-09-29 | Op 1 | BA-F21 | 84.5 |
| 51 | 2025-09-29 | Op 1 | BA-F18 | 86 |
| 52 | 2025-09-29 | Op 1 | BA-N15 | 92.5 |
| 53 | 2025-09-29 | Op 1 | BA-N23 | &lt;15 |
| 54 | 2025-09-29 | Op 1 | BA-F14 | &gt;100 |
| 55 | 2025-09-29 | Op 1 | BA-F06 | &gt;100 |
| 56 | 2025-09-29 | Op 1 | BA-F30 | 50.6 |
| 57 | 2025-09-29 | Op 1 | BA-N19 | 56.3 |
| 58 | 2025-09-29 | Op 1 | BA-N03 | &lt;15 |
| 59 | 2025-09-25 | Op 2 | BA-N08 | 53.5 |

… (115 more rows in the original file)

**Sheet: EA-32 blanks**

| Hole | Operator | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|---|
| BA-U01 | Op 1 | &lt;15 | &lt;15 | 17.3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U02 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 18.7 | &lt;15 | &lt;15 | &lt;15 |
| BA-U03 | Op 3 | &lt;15 | &lt;15 | 15.5 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U04 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 24.5 | &lt;15 | &lt;15 |
| BA-U05 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U06 | Op 3 | &lt;15 | &lt;15 | &lt;15 | 24.7 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U07 | Op 1 | 27.7 | 29 | 22.3 | 15.6 | 25.6 | 24.5 | 32.6 | 25.9 |
| BA-U08 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U09 | Op 3 | 19.1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U10 | Op 1 | &lt;15 | 19.8 | 17 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U11 | Op 2 | &lt;15 | 17.3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U12 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U13 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U14 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U15 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U16 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U17 | Op 2 | 26.6 | 17 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U18 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U19 | Op 1 | 15.5 | &lt;15 | &lt;15 | 17.1 | 16.1 | 27.7 | &lt;15 | 20.5 |
| BA-U20 | Op 2 | 16.9 | 27.1 | &lt;15 | &lt;15 | &lt;15 | 18.1 | 23.3 | 36.1 |
| BA-U21 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U22 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U23 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U24 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U25 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 15.1 | 18.9 | &lt;15 | &lt;15 |
| BA-U26 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U27 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16 | &lt;15 |
| BA-U28 | Op 1 | 15.4 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 26 | &lt;15 | 16.8 |
| BA-U29 | Op 2 | 16.3 | 75.3 | &lt;15 | &lt;15 | &lt;15 | 21.7 | 21.4 | &lt;15 |
| BA-U30 | Op 3 | &lt;15 | &lt;15 | 18.5 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U31 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U32 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U33 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U34 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U35 | Op 2 | &lt;15 | 15.4 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 28.8 |
| BA-U36 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 22.9 | &lt;15 | &lt;15 |
| BA-U37 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U38 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 15.9 | &lt;15 | &lt;15 | &lt;15 |
| BA-U39 | Op 3 | &lt;15 | &lt;15 | 20.2 | &lt;15 | 21.2 | &lt;15 | &lt;15 | &lt;15 |
| BA-U40 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U41 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U42 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U43 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16.6 | &lt;15 |
| BA-U44 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U45 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 21.2 | &lt;15 | &lt;15 |
| BA-U46 | Op 1 | &lt;15 | &lt;15 | 17.1 | &lt;15 | 18.6 | &lt;15 | &lt;15 | &lt;15 |
| BA-U47 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U48 | Op 3 | 16 | 18.8 | &lt;15 | &lt;15 | &lt;15 | 17.3 | &lt;15 | &lt;15 |
| BA-U49 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U50 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U51 | Op 3 | 25.7 | 20.8 | 21.6 | &lt;15 | 29.7 | 19.1 | 24.8 | &lt;15 |
| BA-U52 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U53 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16.5 | 18.5 | &lt;15 | &lt;15 |
| BA-U54 | Op 3 | 17.2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U55 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U56 | Op 2 | &lt;15 | 19.6 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U57 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U58 | Op 1 | &lt;15 | &lt;15 | 17 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U59 | Op 2 | &lt;15 | &lt;15 | &lt;15 | 30.6 | 16.3 | 16.6 | 41.7 | &lt;15 |

… (1 more rows in the original file)

**Sheet: Rotary blanks**

| Hole | Operator | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|---|
| BA-U01 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U02 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U03 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U04 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U05 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U06 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U07 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U08 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U09 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U10 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U11 | Op 2 | &lt;15 | 27.3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 17.6 |
| BA-U12 | Op 3 | &lt;15 | &lt;15 | 20.1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U13 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U14 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U15 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U16 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U17 | Op 2 | &lt;15 | 16.5 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U18 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U19 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U20 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U21 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U22 | Op 1 | &lt;15 | 17.3 | 15.5 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 19.9 |
| BA-U23 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U24 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U25 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U26 | Op 2 | &lt;15 | &lt;15 | &lt;15 | 19.3 | 15.7 | 16.3 | &lt;15 | &lt;15 |
| BA-U27 | Op 3 | &lt;15 | 16.4 | 25.5 | 22.5 | &lt;15 | &lt;15 | 20 | 16.4 |
| BA-U28 | Op 1 | &lt;15 | &lt;15 | 15.5 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U29 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 15.4 | &lt;15 | &lt;15 | &lt;15 |
| BA-U30 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U31 | Op 1 | &lt;15 | &lt;15 | 17.4 | &lt;15 | 15.5 | &lt;15 | &lt;15 | 40.2 |
| BA-U32 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U33 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U34 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 17.1 | &lt;15 | &lt;15 | 18.4 |
| BA-U35 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U36 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U37 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U38 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U39 | Op 3 | &lt;15 | 16.3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U40 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U41 | Op 2 | &lt;15 | &lt;15 | 21.4 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U42 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 15.8 | &lt;15 | 15.2 | &lt;15 |
| BA-U43 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U44 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16.7 | &lt;15 |
| BA-U45 | Op 3 | 15.8 | &lt;15 | 17.9 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U46 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U47 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U48 | Op 3 | &lt;15 | &lt;15 | 19.9 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U49 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U50 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U51 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16.3 |
| BA-U52 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U53 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U54 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U55 | Op 1 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | 16.2 | &lt;15 | &lt;15 |
| BA-U56 | Op 2 | &lt;15 | 15.6 | 15.8 | &lt;15 | &lt;15 | 25.6 | &lt;15 | &lt;15 |
| BA-U57 | Op 3 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |
| BA-U58 | Op 1 | &lt;15 | &lt;15 | 16.9 | &lt;15 | 21.2 | &lt;15 | &lt;15 | &lt;15 |
| BA-U59 | Op 2 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 | &lt;15 |

… (1 more rows in the original file)

## Brightwell\_letter\_2026-04-27.pdf

[Open the file](inputs/Brightwell_letter_2026-04-27.pdf) · PDF, 3 KB

```
Brightwell Array Systems, Inc.
Page 1
BRIGHTWELL ARRAY SYSTEMS, INC.
2210 Merrill Creek Way, Everett, WA 98203
April 27, 2026
Gregory Diaz, Director of Maintenance
Selkirk Aerial Fire Services, LLC
Deer Park, WA
Subject: BoreScan EA-32 for your Harrow 620F spar cap inspections
Dear Gregory,
It was good to talk at the operators’ meeting in Boise. As promised, here is our study report, BAS-TR-2025-014,
and a short summary of what it could mean for your fleet this season.
Detection. The EA-32 finds cracks of 0.021 in. with 90% probability and 95% confidence. Your current spar
inspection is based on a 0.050 in. crack. The rotating probe in our study came out at 0.089 in.
Interval. You are inspecting every 600 flight hours. With a detectable crack less than half the size, you should be
able to go to at least twice the interval, 1,200 hours. For most operators that is one full season and then some
without opening the wing.
False alarms. Our measured rate is 0.4%.
Approvals. The system is MIL-HDBK-1823A certified and has been accepted by the FAA for fastener-hole
inspection. Since it is still an eddy current inspection, and equal or better than the one in your manual, your NDT
shop can substitute it under its own procedures with a logbook entry.
Independent support. Dr. Soo-ah Gomez at Inland Northwest Polytechnic has confirmed our array technology
at 90/95 on real fatigue cracks in aircraft aluminum, with 30 detections out of 30. Her paper is enclosed.
Offer. We will place a loaner EA-32 and BP-375 probe with you or with Latah Creek NDT from June 1 to August
31 at no charge, with one day of training, against a purchase order for one system at $68,500 received by May
29. If you decide not to keep it, there is a 15% restocking fee.
I would be glad to join a call with your inspection shop.
Best regards,
Joshua Kaplan
Director of Business Development
Enclosures: BAS-TR-2025-014 Rev A; Gomez (2024)
```

## Gomez\_2024\_lap\_joint\_array\_trial.pdf

[Open the file](inputs/Gomez_2024_lap_joint_array_trial.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Inland Northwest NDE Symposium 2024
Page 1
Proceedings of the Inland Northwest NDE Symposium, 2024, pp. 41–45
Array Inspection of Installed-Fastener Lap Joints: A Three-Inspector
Trial
Soo-ah Gomez
Department of Materials and Manufacturing, Inland Northwest Polytechnic, Cheney, Washington
Abstract. A flexible eddy current array was compared with a sliding pencil probe on lap-joint panels with
fasteners installed. Three inspectors examined 30 fastener sites without flaws and 16 sites with fatigue cracks
growing from the fastener hole in the outer skin. All cracks 0.100 in. and longer were found by all inspectors with
the array (30 of 30). The array reduced inspection time by about 80% and gave closer agreement between
inspectors. Shorter cracks were found less reliably.
1. Introduction
Lap joints in transport and utility aircraft contain long rows of flush rivets. Cracks start at the holes and grow
along the row. Inspection from the outside, without removing the fasteners, is slow with a pencil probe because
the inspector must circle each head by hand. Arrays cover the full row in one pass and display the result as an
image. This trial looked at whether the faster method keeps the detection performance inspectors are used to.
2. Panels and equipment
Six panels were assembled from two layers of 0.063 in. 2024-T3 clad sheet with 5/32 in. flush rivets. Cracks
were grown in fatigue in the outer skin before final riveting. Crack length was measured from the edge of the hole
along the sheet surface. Part of each crack lies under the rivet head. The array was a flexible surface probe with
32 coils, used at 40 kHz and 10 kHz on a Brightwell instrument of the generation before the EA-32. The pencil
probe was used at 200 kHz with a circle template.
3. Procedure
Three inspectors, all from regional repair shops and certified to Level II, inspected every site once with each
method. They did not know how many cracks there were or where. Each recorded a call of crack or no crack at
every site.
4. Results
Table 1. Array calls by crack. 1 = detected, 0 = missed.
Crack
Length, in.
Inspector A
Inspector B
Inspector C
Pencil probe, detected of
3
L01
0.042
0
0
0
0
L02
0.051
0
1
0
0
L03
0.058
1
0
1
1
L04
0.067
1
1
0
1
L05
0.078
1
1
1
2
L06
0.089
1
1
0
2
L07
0.101
1
1
1
2
L08
0.106
1
1
1
3
L09
0.112
1
1
1
2
L10
0.118
1
1
1
3
L11
0.125
1
1
1
3
L12
0.133
1
1
1
3

--- page 2 of 2 ---
Inland Northwest NDE Symposium 2024
Page 2
Crack
Length, in.
Inspector A
Inspector B
Inspector C
Pencil probe, detected of
3
L13
0.141
1
1
1
3
L14
0.150
1
1
1
3
L15
0.164
1
1
1
3
L16
0.182
1
1
1
3
With the array, all ten cracks of 0.100 in. or longer were detected by all three inspectors, 30 detections in 30
trials. This exceeds the 29-of-29 criterion in common use for demonstrating 90% probability of detection with
95% confidence. The inspectors detected 10 of 18 trials on cracks shorter than 0.100 in. In 90 looks at unflawed
sites there was one false call with the array and two with the pencil probe.
Table 2. Time and agreement
Array
Pencil probe
Mean time per 14-fastener row
6 min
31 min
Sites where all three inspectors agreed
41 of 46
38 of 46
5. Discussion
The time saved is the clearest result. Inspectors also said that the image made it easier to discuss a doubtful site
with a colleague, and a saved image allows a later inspection to be compared with an earlier one. The array was
not superior on short cracks, where the signal from the rivet head edge hides much of the response.
The panels were new, flat and painted to one thickness. Service structure is not. The results apply to this joint
and this probe, and a trial on other joints would need its own panels.
6. Conclusion
For flush-rivet lap joints of the type tested, the array detected all cracks of 0.100 in. and longer in much less time
than a pencil probe. Further work on cracks between 0.050 and 0.100 in. is planned.
Acknowledgment. Brightwell Array Systems lent the instrument and probe.
```

## KRA-DT-620-11\_summary.pdf

[Open the file](inputs/KRA-DT-620-11_summary.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
KRA-DT-620-11 Rev B summary
Page 1
KETTLE RANGE AEROSTRUCTURES, INC.
Damage Tolerance Summary, Lower Spar Cap Splice Holes, Harrow 620F
Document
KRA-DT-620-11 Rev B, summary sheet
Date
6 February 2024
Prepared by
Russell Stone, DER (Structures)
Supports
KRA-ICA-620-03, Task 57-12-04
1. Basis
The analysis covers a single corner crack at a splice hole in the lower cap, growing under the fire-mission load
spectrum. Crack size is described by the face length c, measured on the faying surface from the edge of the
hole. The bore length a is carried at a/c = 1.25 from test until the crack breaks through. Critical size is c = 0.420
in. at limit load.
2. Inspection size and repeat interval
The inspection size for Task 57-12-04 is c = 0.050 in., taken as the face length found by rotating-probe bolt-hole
eddy current with 90% probability at 95% confidence. The repeat interval is the flight time from the inspection
size to critical size divided by two:
1,200 / 2 = 600 flight hours.
3. Crack growth
Table 1. Growth of corner crack, baseline spectrum
Face length c, in.
Bore length a, in.
Flight hours from c = 0.005 in.
Flight hours left to critical
0.005
0.006
0
3,010
0.010
0.013
610
2,400
0.015
0.019
940
2,070
0.020
0.025
1,165
1,845
0.025
0.031
1,330
1,680
0.030
0.037
1,460
1,550
0.035
0.044
1,570
1,440
0.040
0.050
1,660
1,350
0.045
0.056
1,740
1,270
0.050
0.062
1,810
1,200
0.055
0.069
1,870
1,140
0.060
0.075
1,930
1,080
0.070
0.088
2,025
985
0.080
0.100
2,110
900
0.100
0.125
2,245
765
0.125
0.156
2,375
635
0.150
0.188
2,475
535
0.200
0.250
2,635
375
0.250
0.312
2,750
260
0.300
0.375
2,845
165
0.350
0.438
2,920
90
0.420
through
3,010
0

--- page 2 of 2 ---
KRA-DT-620-11 Rev B summary
Page 2
4. Sensitivity
Growth life from c = 0.050 in. to critical falls by 18% for a spectrum 5% more severe. The change is covered by
the factor of two.
```

## KRA-ICA-620-03\_RevD\_extract.pdf

[Open the file](inputs/KRA-ICA-620-03_RevD_extract.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
KRA-ICA-620-03   Rev D   12 March 2024
Page 4-3
KETTLE RANGE AEROSTRUCTURES, INC.
Colville, Washington
Instructions for Continued Airworthiness
Wing Reinforcement and 800-Gallon Tank Installation, Harrow 620F
Furnished to Latah Creek NDT, LLC for inspection work on aircraft operated by Selkirk Aerial Fire Services. Pages 4-3, 5-1 and B-2
only.
SECTION 4. AIRWORTHINESS LIMITATIONS
4.2 Structural inspections
Table 4-2. Times are flight hours. Repeat times run from the last accomplishment of the same task.
Task
Structure
Method
Initial
Repeat
57-12-02
Upper spar cap, strap ends
Detailed visual, 10x
3,000
1,200
57-12-03
Wing attach fitting lugs
Eddy current, surface probe,
Appendix B-1
2,400
800
57-12-04
Lower spar cap, splice strap
fastener holes, 14 left and 14 right
Eddy current, bolt hole, rotating
probe, Appendix B-2
2,400
600
57-12-06
Tank frame hard points
Fluorescent penetrant, Appendix
B-4
1,800
600
57-12-09
Center section lower skin
Eddy current, surface probe,
Appendix B-1
3,000
1,200
4.3 Life limits
Table 4-3. Parts to be retired at or before the time shown.
Part
Part number
Retire at, flight hours
Lower spar splice strap
KRA-620-5717-1/-2
9,000
Wing attach bolts
KRA-620-5731-3
3,000
Lower spar cap with any hole past second
oversize
KRA-620-5712-1/-2
At discovery
4.4 Task 57-12-04, notes
1. Remove all fasteners common to the splice strap and lower cap. Do one side at a time with the wing
supported.
2. Cracks start at the corner of the hole on the faying face and grow forward and aft in the cap.
3. Report every rejectable indication to Kettle Range Aerostructures within ten days, with hole number and
oversize.

--- page 2 of 3 ---
KRA-ICA-620-03   Rev D   12 March 2024
Page 5-1
SECTION 5. SCHEDULED MAINTENANCE
5.1 General
Scheduled maintenance tasks in this Section may be extended by up to 10% of the stated time to allow for
planning. Time used beyond the stated time is deducted from the next period.
Table 5-1. Scheduled tasks (first sheet)
Task
Item
Repeat, flight hours
12-20-01
Lubricate tank gate hinges and torque tube
50
28-40-02
Tank level sender, functional check
200
29-10-01
Gate hydraulic accumulator precharge
100
51-20-01
Splice strap edge sealant, visual
200
57-20-01
Wing attach bolt torque check
300

--- page 3 of 3 ---
KRA-ICA-620-03   Rev D   12 March 2024
Page B-2
APPENDIX B. NONDESTRUCTIVE INSPECTION PROCEDURES
B-2. Bolt hole eddy current, lower spar cap splice holes (Task 57-12-04)
Item
Requirement
Material
7075-T6511 extrusion, 0.50 in. at the splice. Steel splice strap removed before inspection.
Hole size
0.375 in. nominal. First oversize 0.3906 in. (1/64). Second oversize 0.4063 in. (1/32).
Equipment
Eddy current instrument with rotating bolt-hole scanner, 200 kHz to 1 MHz. Split-core
differential probe to suit the actual hole size.
Reference standard
7075-T6 block with a 0.030 x 0.030 in. EDM corner notch in a hole of the same size as the
hole to be inspected.
Standardization
Set the notch response to 60% FSH. Check at the start, every 60 minutes and at the end.
Reject level
Any response at or above 40% FSH that repeats on a second scan.
Coverage
Full bore, with both edges of the hole scanned at reduced feed.
Personnel
Eddy current Level II or III.
Disposition
Ream a rejected hole to the next oversize and reinspect. If the indication remains at second
oversize, the cap is rejected. No hole may be reamed past second oversize.
Prepared: R. Stone, DER (Structures). Section 4 is FAA-approved.
```

## LC-ET-07\_Rev4\_rotary\_bolt\_hole.docx

[Open the file](inputs/LC-ET-07_Rev4_rotary_bolt_hole.docx) · Word document, 38 KB

#### Bolt Hole Eddy Current Inspection, Rotating Probe

| Procedure      | LC-ET-07                        |
|----------------|---------------------------------|
| Revision       | 4, 10 February 2025             |
| Prepared       | Piotr Jordan, ET Level II       |
| Approved       | Margaret Howard, ET Level III   |
| Quality review | Yasmin Vasquez, Quality Manager |

##### 1. Scope

This procedure covers rotating-probe eddy current inspection of open fastener holes from 0.1875 to 0.500 in. diameter in aluminum structure. Where a customer or design approval holder supplies a procedure, that procedure governs and this one fills in shop practice.

##### 2. Personnel

Inspections are done by personnel certified to ET Level II or III under LC-QP-02. Currently certified: M. Howard (Level III), P. Jordan (Level II).

##### 3. Equipment

| **Item**                                                        | **Asset**     | **Calibration due** |
|-----------------------------------------------------------------|---------------|---------------------|
| Eddy current instrument, rotary capable                         | LC-104        | 14 Nov 2026         |
| Rotating scanner, variable speed                                | LC-105        | 14 Nov 2026         |
| Differential probes, 0.375, 0.3906, 0.4063 in.                  | LC-P31 to P33 | Checked at use      |
| 7075-T6 notch block, three hole sizes, 0.030 in. corner notches | LC-R12        | 3 Mar 2028          |

##### 4. Standardization

1.  Warm up the instrument for 15 minutes.

2.  Fit the probe for the measured hole size. Adjust it to light drag.

3.  Set the corner notch to the response given in the governing procedure. For Harrow 620F Task 57-12-04 this is 60% FSH.

4.  Confirm signal-to-noise of at least 3 to 1 in an unflawed hole of the block.

5.  Repeat every 60 minutes, after a probe change and at the end. If the notch response has moved by more than 10%, reinspect everything since the last good check.

##### 5. Inspection

- Clean the bore and check for burrs, galling and corrosion. Report bore damage before scanning.

- Scan the full bore at 1,200 to 1,800 rpm and no more than 0.020 in. of feed per revolution.

- Scan each edge again at no more than 0.008 in. per revolution.

- Rescan any response at or above half the reject level.

##### 6. Evaluation

| **Job**                    | **Reject level**                  | **Action**                                               |
|----------------------------|-----------------------------------|----------------------------------------------------------|
| Harrow 620F, Task 57-12-04 | 40% FSH, repeatable               | Tag the hole. Notify the customer. Reinspect after ream. |
| Other aircraft             | As the governing procedure states | As the governing procedure states                        |

##### 7. Records

Record on form LC-F-07: aircraft, hole number, measured diameter, probe, standardization times, highest response and result. Keep screen captures of all rejectable responses. Retain for the life of the aircraft or ten years.

##### 8. Revision history

| **Rev** | **Date**    | **Change**                                                    |
|---------|-------------|---------------------------------------------------------------|
| 2       | 8 Jun 2021  | Added 0.4063 in. probe                                        |
| 3       | 19 Apr 2024 | Harrow 620F job added, to KRA-ICA-620-03 Rev D                |
| 4       | 10 Feb 2025 | Edge scan feed reduced from 0.012 to 0.008 in. per revolution |

## Murray\_to\_Howard\_2026-04-30.eml

[Open the file](inputs/Murray_to_Howard_2026-04-30.eml) · email, 2 KB

```
From: "Bernice Murray"
To: Margaret Howard <margaret.howard@latahcreekndt.com>
Cc: Yasmin Vasquez <yasmin.vasquez@latahcreekndt.com>
Date: Thu, 30 Apr 2026 14:22:00 -0700
Subject: RE: EA-32 study, specimen data request

Hi Margaret,

Happy to send these. Attached:

1. BAS-TR-2025-014_response_data.xlsx. Everything in the database for the study, both systems, flawed and unflawed. I left the five withdrawn specimens in so the run numbers stay complete. They are marked N on the Specimens sheet.
2. PFM-26-0093_fractography.pdf. The break-open report on those five, plus four others we sent as a check. It came back in January. I have a Rev B of the study on my list but have not started it, so nothing in Rev A reflects it yet.

To your other questions:

- Operators: me and two colleagues, all array people. The same three of us ran both systems.
- Gates: factory defaults, 20 and 40. An amber that stays under 40 does not go on the report. We did not run the study with any other settings, but you have the amplitudes, so you can look at any level you like.
- Rotary reject level: 60 was my choice for the baseline. I had not seen the Kettle Range procedure at that point.
- Hole sizes: the BP-375 goes from 0.365 to 0.385. There is no larger probe in this family yet. One is planned for next year.
- Paint, sealant and fretted bores: not tested.

Best,
Bernice

Bernice Murray
NDE Applications Engineer
Brightwell Array Systems, Inc.

> On Apr 28, 2026, Margaret Howard wrote:
>
> Bernice, Selkirk has passed us your EA-32 study. Could you send the
> specimen-level data for both probes, including anything not used in the
> report? Also: who were the operators, how are the gates set, why 60% for
> the rotary, and what hole sizes does the probe cover? Please copy Yasmin,
> who runs quality here.
>
> Margaret Howard
> Owner, ET/PT Level III
> Latah Creek NDT, LLC, Spokane
```

## PFM-26-0093\_fractography.pdf

[Open the file](inputs/PFM-26-0093_fractography.pdf) · PDF, 3 KB

```
PFM-26-0093
Page 1
PALISADE FRACTURE & METALLOGRAPHY, LLC
Tacoma, Washington
Laboratory report
PFM-26-0093
Customer
Brightwell Array Systems, Inc., PO 41877
Date received
11 November 2025
Date reported
22 January 2026
Subject
Break-open and measurement of fatigue cracks in nine 7075-T6 coupons
1. Work requested
Break open the cracked hole in each coupon and measure the crack along the bore and along the front face.
Report the crack front shape and anything unusual. Five coupons (Group A) were identified by the customer as
size-unconfirmed. Four coupons (Group B) were included as a check on replica measurements.
2. Method
Coupons were cooled in liquid nitrogen and broken in three-point bending. Crack boundaries were measured on
a traveling stereo microscope at 50x, calibrated against stage micrometer SM-04. The expanded uncertainty of
each length is 0.03 mm (k = 2).
3. Results
Table 1. Measured crack size. “Bore” is along the hole axis and “face” is along the front face from the hole edge.
Coupon
Group
Bore, mm
Face, mm
Observation
BA-F12
A
1.60
1.26
Single corner origin at front face edge. Crack faces in close
contact over the full front before opening.
BA-F13
A
2.00
1.69
Single corner origin. Crack tightly closed. Rubbed oxide near
the mouth.
BA-F16
A
1.24
0.98
Single corner origin. Crack tightly closed.
BA-F18
A
1.86
1.43
Two origins 0.2 mm apart, joined into one front. Crack tightly
closed.
BA-F21
A
1.50
1.15
Single corner origin. Crack tightly closed. No visible opening
at 50x before break-open.
BA-F03
B
0.55
0.41
Single corner origin. Regular front.
BA-F07
B
1.16
0.88
Single corner origin. Regular front.
BA-F15
B
0.57
0.38
Single corner origin. Regular front.
BA-F24
B
1.23
0.97
Single corner origin. Regular front.
All nine coupons contained one fatigue crack at the hole edge. Beach marks were continuous and there was no
sign of overload growth during specimen preparation.
4. Comparison with replica sizes
The customer’s replica lengths agree with the fracture surface within 0.07 mm on all nine coupons.
Reported by the laboratory on the coupons as received. Broken halves are held for twelve months.
```

## Selkirk\_620F\_spar\_status.xlsx

[Open the file](inputs/Selkirk_620F_spar_status.xlsx) · Excel workbook, 10 KB

**Sheet: Spar status**

| Selkirk Aerial Fire Services, Deer Park WA |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Harrow 620F lower spar cap splice holes, Task 57-12-04 |   |   |   |   |   |   |   |   |   |   |   |
| Hours as of close of business Monday 4 May 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Tanker | Airframe S/N | Total time, hrs | Last 57-12-04, date | Last 57-12-04, total time | Hours since | Next due (600 + 10%) | Hours left | Due this season? | Holes at 1st oversize | Holes at 2nd oversize | Remarks |
| T-61 | 620F-0118 | 5873.4 | 2024-11-19 | 5452.4 | 421 | 660 | 239 | Yes, early Aug | 0 | 0 |   |
| T-62 | 620F-0124 | 5210.8 | 2025-01-22 | 4838.8 | 372 | 660 | 288 | Yes, mid Aug | 3 | 0 | L6, L9 and R4 reamed at Jan 2025 inspection |
| T-64 | 620F-0131 | 4466.2 | 2025-08-27 | 4298.2 | 168 | 660 | 492 | No | 1 | 0 | R11 reamed 2023 |
| T-67 | 620F-0140 | 3307.5 | 2025-10-14 | 3245.5 | 62 | 660 | 598 | No | 0 | 0 | Next season |
| 28 splice holes per aircraft (14 left, 14 right). Nominal 0.375 in. |   |   |   |   |   |   |   |   |   |   |   |
| Allow two days per aircraft in the hangar for this task, including fastener removal and close-up. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Planned hours**

| Planned flight hours by month, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tanker | May (5th on) | Jun | Jul | Aug | Sep | Oct | Total |
| T-61 | 30 | 75 | 120 | 130 | 75 | 20 | 450 |
| T-62 | 35 | 80 | 125 | 130 | 70 | 15 | 455 |
| T-64 | 40 | 75 | 120 | 130 | 80 | 25 | 470 |
| T-67 | 40 | 75 | 115 | 130 | 70 | 20 | 450 |
| Contract availability starts 15 June and ends 30 September, seven days a week. May and early June are training and ferry. |   |   |   |   |   |   |   |

**Sheet: Retired caps**

| Lower caps held in hangar 2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cap P/N | S/N | From | Total time at removal, hrs | Reason removed | Holes | Holes at 1st oversize | Holes at 2nd oversize |
| KRA-620-5712-1 | C-0231 | T-58 left | 6120 | Hail and forklift damage, outboard end | 14 | 2 | 0 |
| KRA-620-5712-2 | C-0232 | T-58 right | 6120 | Removed with C-0231 | 14 | 1 | 0 |
| KRA-620-5712-1 | C-0207 | T-55 left | 7415 | Corrosion at tank frame pick-up | 14 | 4 | 1 |
| KRA-620-5712-2 | C-0208 | T-55 right | 7415 | Corrosion at tank frame pick-up | 14 | 3 | 0 |
| All four passed their last 57-12-04 before removal. |   |   |   |   |   |   |   |
