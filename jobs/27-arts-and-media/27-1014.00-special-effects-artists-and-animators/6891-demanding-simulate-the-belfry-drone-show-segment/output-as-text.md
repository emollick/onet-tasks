# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## belfry\_note\_v1.pdf

[Open the file](output/belfry_note_v1.pdf) · PDF, 257 KB

```
Belfry (Bell Night segment 4): flight note
For Graciela Vandenberg and Roy Park. Goes with belfry_path_v1.csv and belfry_preview_v1.mp4.
16.0 hanging still
18.02 strike 1
50 swallows
67 turning into the brig
80 under way
How the aircraft are modeled
I used Roy's 24 March log, not the data sheet. The sheet says aircraft follow the path under 0.2 s late. Ours run 0.70 s late sideways
and 1.07 s late in height. The model is a damped second-order response fitted to all three aircraft; it matches the log to about 0.04 m
while moving. Each path leads its picture by that delay, so the aircraft arrive on time. The movie and the spacing figures below come
from flying the finished CSV through the model.
Closest spacing and top speeds
Part
Time, s
Closest
spacing, m
Horizontal
m/s
Climb
m/s
Descent
m/s
Acceleration
m/s²
Dark, to the bell
0 to 14
2.43
5.00
0.65
1.90
2.24
Bell appears, rings
14 to 42.6
2.35
5.62
2.84
1.90
2.34
Swallows
42.6 to 63.8
2.34
5.75
2.63
1.90
2.33
Turn into the brig
63.8 to 70
2.40
5.75
2.85
1.90
2.33
Brig under way
70 to 98.5
2.40
2.48
2.85
1.54
2.32
Dark, to segment 5
98.5 to 116
2.41
5.75
2.85
1.90
2.31
OPS-07 limit
2.00 min
6.00
3.00
2.00
2.50
Spacing is in the air, all 96, lit or dark, height divided by 1.5. Adding the position scatter seen in the log brings the worst case to 2.23 m.
Speeds are the path file over half a second, as the loader measures them. The file starts on the segment 3 exit, every aircraft ends
stopped on its segment 5 point, and all stay inside the fence (34 to 90 m up).
The bell
Gerald's strikes are about 3 s apart. To swing 35 degrees that fast, the lip of this bell would need 23 m/s and 24 m/s². Aircraft flying the
swing within our limits would manage under 4 degrees. Brenda cares most about the wide swing, so I kept it and gave up dots: the
aircraft hold still in a fan and the light swings across them. It makes the full 35 degrees each side, with the clapper meeting the
leading lip at the end of each swing. I measured strikes 2 to 8 from the track. The file only changes lights every 0.1 s, so each flash
lands within 0.05 s of its strike.
What Brenda is not getting quite as she asked
• Fewer dots in the bell. About 30 are lit at once, not 96. The swing moves in steps of about 9 degrees (coarser near the yoke), so up
close it twinkles as it goes. The lip is curved, not straight.
• The swallows do not all leave by the mouth. At strike 9 the whole bell breaks up into four birds of 12 lights, each lit as it forms. The
first is whole at 43.5 s and all four by 45.7 s.
• Four swallows, not a big flock. Five would have had to cut the circle short to stay under 6 m/s. Four make one full turn over the
water and stay up until 63.8 s, 21 s after the strike. All four are whole together for the last 18 s of that.
• The brig is flipped from the drawing she signed. Rev C has the bow to the right, which from the lawn is the bay, so she would be
coming home. I turned her to face left, toward the open lake, with the red ensign at the right. She sails 27 m that way, pitching, past a
sea that stays put. Please tell Brenda and Yuki.
For Roy, before it flies
The log tops out at 5.0 m/s sideways, 2.5 up and 1.8 down, in 3 m/s of wind. This segment goes a little past those speeds, so please fly
a short test at 5.8, 2.9 and 1.9. The spacing also relies on aircraft responding alike. The three in the log agree within about 3 percent in
delay. With a random 3 percent spread across the fleet the model stays above 2.2 m; at 6 percent some runs dip under 2 m, so any
slow aircraft should be swapped for a spare. If you check spacing on the raw file you will see 1.80 m. That is the commanded position,
not where the aircraft are.
```

## belfry\_path\_v1.csv

[Open the file](output/belfry_path_v1.csv) · CSV table, 4.1 MB

| t\_s | drone\_id | x\_m | y\_m | z\_m | r | g | b |
|---|---|---|---|---|---|---|---|
| 0.0 | 1 | -56.570 | 38.970 | 62.280 | 0 | 0 | 0 |
| 0.0 | 2 | -60.870 | 57.240 | 81.120 | 0 | 0 | 0 |
| 0.0 | 3 | -37.930 | 77.800 | 84.240 | 0 | 0 | 0 |
| 0.0 | 4 | -62.570 | 30.410 | 61.710 | 0 | 0 | 0 |
| 0.0 | 5 | -75.940 | 23.510 | 73.690 | 0 | 0 | 0 |
| 0.0 | 6 | -53.420 | 43.480 | 64.560 | 0 | 0 | 0 |
| 0.0 | 7 | -39.220 | 63.750 | 74.820 | 0 | 0 | 0 |
| 0.0 | 8 | -55.000 | 41.230 | 63.420 | 0 | 0 | 0 |
| 0.0 | 9 | -42.660 | 71.040 | 80.820 | 0 | 0 | 0 |
| 0.0 | 10 | -79.600 | 6.080 | 71.970 | 0 | 0 | 0 |
| 0.0 | 11 | -50.550 | 59.780 | 75.120 | 0 | 0 | 0 |
| 0.0 | 12 | -41.080 | 73.300 | 81.960 | 0 | 0 | 0 |
| 0.0 | 13 | -84.460 | 11.350 | 78.820 | 0 | 0 | 0 |
| 0.0 | 14 | -78.780 | 19.460 | 75.400 | 0 | 0 | 0 |
| 0.0 | 15 | -75.340 | 12.170 | 69.400 | 0 | 0 | 0 |
| 0.0 | 16 | -65.600 | 50.490 | 77.700 | 0 | 0 | 0 |
| 0.0 | 17 | -64.030 | 52.740 | 78.840 | 0 | 0 | 0 |
| 0.0 | 18 | -59.730 | 34.470 | 60.000 | 0 | 0 | 0 |
| 0.0 | 19 | -80.200 | 17.430 | 76.260 | 0 | 0 | 0 |
| 0.0 | 20 | -54.560 | 66.250 | 85.680 | 0 | 0 | 0 |
| 0.0 | 21 | -86.270 | 20.980 | 79.690 | 0 | 0 | 0 |
| 0.0 | 22 | -37.640 | 66.010 | 75.960 | 0 | 0 | 0 |
| 0.0 | 23 | -48.970 | 62.030 | 76.260 | 0 | 0 | 0 |
| 0.0 | 24 | -45.820 | 66.540 | 78.540 | 0 | 0 | 0 |
| 0.0 | 25 | -70.340 | 43.730 | 74.280 | 0 | 0 | 0 |
| 0.0 | 26 | -64.590 | 39.730 | 66.860 | 0 | 0 | 0 |
| 0.0 | 27 | -68.850 | 33.650 | 69.420 | 0 | 0 | 0 |
| 0.0 | 28 | -45.530 | 54.740 | 70.260 | 0 | 0 | 0 |
| 0.0 | 29 | -76.760 | 10.140 | 70.260 | 0 | 0 | 0 |
| 0.0 | 30 | -90.530 | 14.890 | 82.260 | 0 | 0 | 0 |
| 0.0 | 31 | -73.920 | 14.190 | 68.550 | 0 | 0 | 0 |
| 0.0 | 32 | -84.850 | 23.000 | 78.840 | 0 | 0 | 0 |
| 0.0 | 33 | -82.010 | 27.060 | 77.130 | 0 | 0 | 0 |
| 0.0 | 34 | -59.290 | 59.500 | 82.260 | 0 | 0 | 0 |
| 0.0 | 35 | -66.010 | 37.710 | 67.710 | 0 | 0 | 0 |
| 0.0 | 36 | -83.430 | 25.030 | 77.980 | 0 | 0 | 0 |
| 0.0 | 37 | -73.100 | 27.570 | 71.980 | 0 | 0 | 0 |
| 0.0 | 38 | -63.170 | 41.760 | 66.000 | 0 | 0 | 0 |
| 0.0 | 39 | -58.440 | 48.520 | 69.420 | 0 | 0 | 0 |
| 0.0 | 40 | -89.110 | 16.920 | 81.400 | 0 | 0 | 0 |
| 0.0 | 41 | -77.360 | 21.490 | 74.550 | 0 | 0 | 0 |
| 0.0 | 42 | -83.040 | 13.380 | 77.970 | 0 | 0 | 0 |
| 0.0 | 43 | -42.380 | 59.250 | 72.540 | 0 | 0 | 0 |
| 0.0 | 44 | -66.830 | 24.330 | 64.280 | 0 | 0 | 0 |
| 0.0 | 45 | -67.180 | 48.230 | 76.560 | 0 | 0 | 0 |
| 0.0 | 46 | -44.240 | 68.790 | 79.680 | 0 | 0 | 0 |
| 0.0 | 47 | -51.410 | 70.760 | 87.960 | 0 | 0 | 0 |
| 0.0 | 48 | -39.510 | 75.550 | 83.100 | 0 | 0 | 0 |
| 0.0 | 49 | -94.780 | 8.810 | 84.820 | 0 | 0 | 0 |
| 0.0 | 50 | -68.760 | 45.980 | 75.420 | 0 | 0 | 0 |
| 0.0 | 51 | -67.430 | 35.680 | 68.560 | 0 | 0 | 0 |
| 0.0 | 52 | -40.800 | 61.500 | 73.680 | 0 | 0 | 0 |
| 0.0 | 53 | -81.620 | 15.400 | 77.110 | 0 | 0 | 0 |
| 0.0 | 54 | -47.110 | 52.490 | 69.120 | 0 | 0 | 0 |
| 0.0 | 55 | -74.910 | 37.190 | 72.860 | 0 | 0 | 0 |
| 0.0 | 56 | -63.990 | 28.390 | 62.560 | 0 | 0 | 0 |
| 0.0 | 57 | -58.150 | 36.720 | 61.140 | 0 | 0 | 0 |
| 0.0 | 58 | -70.270 | 31.620 | 70.280 | 0 | 0 | 0 |
| 0.0 | 59 | -36.070 | 68.260 | 77.100 | 0 | 0 | 0 |

… (111,397 more rows in the original file)

## belfry\_preview\_v1.mp4

[Open the file](output/belfry_preview_v1.mp4) · film, 15.5 MB

Film file (15,915 KB).
