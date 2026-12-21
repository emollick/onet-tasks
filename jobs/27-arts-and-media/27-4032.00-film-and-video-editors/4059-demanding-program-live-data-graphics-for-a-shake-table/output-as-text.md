# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Bernice.docx

[Open the file](output/Note_to_Bernice.docx) · Word document, 38 KB

#### QuietDeck booth video: graphics on picture v07

To: Bernice Ellis

Bernice, the video is ready for Yolanda. **I changed two numbers in Kimberly’s copy because the lab data does not support them** (the first two items below), so please have Kimberly agree to them. The file here is for checking only, since it runs over the stand-in. The show file is the one Curtis makes with the real pictures, once legal clears them. Booth setup is March 2.

##### For Kimberly and Raul

- **End card says 82% less shaking, not 86%.** The lab’s peaks are 2.02 g bolted and 0.37 g on QuietDeck, which is 82%. You get 86% only from the unfiltered bolted peak, which includes a buzzing door latch, or by scaling the bolted run up to full strength, which the lab report says not to do.

- **Freeze callout says PEAK SO FAR 1.69 g, not PEAK 2.02 g.** The picture freezes at 6.75 s. The 2.02 g peak comes at 17.09 s, and viewers see it live in the split screen.

- **I added the quake strength to the panels and end card.** Bolted ran at 75% and QuietDeck at 100%, and the lab asks that published figures say so. SAME QUAKE stays as written. It is the same floor motion, but not the same strength, so Yolanda should confirm she is happy with it.

- **The readout panel is 488 px wide, not 500.** From behind, the rack swings to 493 px from the left edge, so 500 would cover it. I kept one position and made the panel 814 px tall.

- **The alarm is built to avoid rapid full-screen flashing**, which can trigger seizures. The numbers turn red exactly with the data. The red over the picture fades out over half a second. In the split screen it covers the bolted half only, so QuietDeck does not look alarmed. One setting puts it over both.

##### For Yolanda

- Both runs match the lab’s results table: floor, rack top and travel peaks, and the rack top peak times. The video and the readings file come from the same numbers. As on screen, g values have no sign. Travel is plus to the east, so the slider runs the other way in the view from behind.

- In the split screen the QuietDeck peak reaches 0.31 g, not 0.37 g. That shot ends at 19.62 s and the peak is at 20.00 s.

- Camera B on Run 07 stopped before the second LED flash, so shot 6 is timed from the first flash alone. I compared the rack’s movement in every shot with the string pots, and they agree to within one camera frame.

- The alarm uses the value before rounding, so two frames in shot 7 read 1.00 g and are red.

##### Running it again in May

1.  Put the new lab files, Curtis’s timewarp file and the new stand-in picture in the program’s data folder.

2.  Update project.json: file names, run levels, start times, LED frames, shot list and the lab’s results table. Update the test date in copy.txt. The measured numbers in the copy fill themselves in.

3.  Run “python make_graphics.py” with track, then readings, then preview. It stops if our peaks do not match the lab’s.

4.  Watch it once. Panel and label positions suit this cut’s camera framing and may need moving for a bigger platform.

I rehearsed this with altered test numbers and it worked. For the show file Curtis runs the same program with the word overlay. The README has his steps, including turning overscan off on the booth TV.

## program/copy.txt

[Open the file](output/program/copy.txt) · text, 2 KB

```
# WORDS ON SCREEN - QuietDeck booth video
# Change anything to the right of an = sign, save, and run the program again.
#   |        starts a new line
#   {...}    is a number the program works out from the lab data. Move it or
#            remove it, but do not type over it with a number.
#            {hold_peak}       highest rack top g so far at the freeze
#            {travel_peak}     peak travel, inches
#            {reduction}       percent less, peak against peak
#            {bolted_peak}     {quietdeck_peak}     peak rack top g of each run
#            {bolted_level}    {quietdeck_level}    run level, percent
# The smallest type the program will set is 50 px (a 36 px capital, 0.9 inch on
# the booth monitor). Words that will not fit at that size stop the program.

[title]
headline = SAME RACK.|SAME QUAKE.
subline  = Shake table test, January 2026

[supers]
shot2 = BOLTED DOWN.
shot3 = SEEN FROM BEHIND
shot4 = ON QUIETDECK
shot5 = {travel_peak} INCHES OF TRAVEL SOAKS UP THE HIT
shot6 = SEEN FROM BEHIND
shot7 = SAME QUAKE, SIDE BY SIDE.

[freeze]
top    = PEAK SO FAR
number = {hold_peak} g
bottom = AT THE TOP|OF THE RACK

[split]
left  = BOLTED AT {bolted_level}%
right = QUIETDECK AT {quietdeck_level}%

[panel]
floor    = FLOOR
rack_top = RACK TOP
peak     = PEAK
level    = QUAKE AT {level}%
window       = LAST 4 SEC
window_split = LAST 4 s
sensor   = SENSOR
travel   = TRAVEL

[speed]
real_time = REAL TIME
slower    = {times}x SLOWER
paused    = PAUSED

[end]
number   = {reduction}%
headline = LESS SHAKING AT THE TOP OF THE RACK
basis    = QuietDeck {quietdeck_peak} g at {quietdeck_level}% quake. Bolted {bolted_peak} g at {bolted_level}% quake.
line     = No servers came loose
contact  = almadenbase.com    Booth 412
```

## program/data/RackDemo\_v07\_proxy.mp4

[Open the file](output/program/data/RackDemo_v07_proxy.mp4) · film, 1.8 MB

Film file (1,817 KB).

## program/data/RackDemo\_v07\_timewarp.csv

[Open the file](output/program/data/RackDemo_v07_timewarp.csv) · CSV table, 70 KB

| shot | track | rec\_frame | rec\_tc | clip | src\_frame |
|---|---|---|---|---|---|
| 1 | V1 | 0 | 01:00:00;00 | R07\_A | 385 |
| 1 | V1 | 1 | 01:00:00;01 | R07\_A | 386 |
| 1 | V1 | 2 | 01:00:00;02 | R07\_A | 387 |
| 1 | V1 | 3 | 01:00:00;03 | R07\_A | 388 |
| 1 | V1 | 4 | 01:00:00;04 | R07\_A | 389 |
| 1 | V1 | 5 | 01:00:00;05 | R07\_A | 390 |
| 1 | V1 | 6 | 01:00:00;06 | R07\_A | 391 |
| 1 | V1 | 7 | 01:00:00;07 | R07\_A | 392 |
| 1 | V1 | 8 | 01:00:00;08 | R07\_A | 393 |
| 1 | V1 | 9 | 01:00:00;09 | R07\_A | 394 |
| 1 | V1 | 10 | 01:00:00;10 | R07\_A | 395 |
| 1 | V1 | 11 | 01:00:00;11 | R07\_A | 396 |
| 1 | V1 | 12 | 01:00:00;12 | R07\_A | 397 |
| 1 | V1 | 13 | 01:00:00;13 | R07\_A | 398 |
| 1 | V1 | 14 | 01:00:00;14 | R07\_A | 399 |
| 1 | V1 | 15 | 01:00:00;15 | R07\_A | 400 |
| 1 | V1 | 16 | 01:00:00;16 | R07\_A | 401 |
| 1 | V1 | 17 | 01:00:00;17 | R07\_A | 402 |
| 1 | V1 | 18 | 01:00:00;18 | R07\_A | 403 |
| 1 | V1 | 19 | 01:00:00;19 | R07\_A | 404 |
| 1 | V1 | 20 | 01:00:00;20 | R07\_A | 405 |
| 1 | V1 | 21 | 01:00:00;21 | R07\_A | 406 |
| 1 | V1 | 22 | 01:00:00;22 | R07\_A | 407 |
| 1 | V1 | 23 | 01:00:00;23 | R07\_A | 408 |
| 1 | V1 | 24 | 01:00:00;24 | R07\_A | 409 |
| 1 | V1 | 25 | 01:00:00;25 | R07\_A | 410 |
| 1 | V1 | 26 | 01:00:00;26 | R07\_A | 411 |
| 1 | V1 | 27 | 01:00:00;27 | R07\_A | 412 |
| 1 | V1 | 28 | 01:00:00;28 | R07\_A | 413 |
| 1 | V1 | 29 | 01:00:00;29 | R07\_A | 414 |
| 1 | V1 | 30 | 01:00:01;00 | R07\_A | 415 |
| 1 | V1 | 31 | 01:00:01;01 | R07\_A | 416 |
| 1 | V1 | 32 | 01:00:01;02 | R07\_A | 417 |
| 1 | V1 | 33 | 01:00:01;03 | R07\_A | 418 |
| 1 | V1 | 34 | 01:00:01;04 | R07\_A | 419 |
| 1 | V1 | 35 | 01:00:01;05 | R07\_A | 420 |
| 1 | V1 | 36 | 01:00:01;06 | R07\_A | 421 |
| 1 | V1 | 37 | 01:00:01;07 | R07\_A | 422 |
| 1 | V1 | 38 | 01:00:01;08 | R07\_A | 423 |
| 1 | V1 | 39 | 01:00:01;09 | R07\_A | 424 |
| 1 | V1 | 40 | 01:00:01;10 | R07\_A | 425 |
| 1 | V1 | 41 | 01:00:01;11 | R07\_A | 426 |
| 1 | V1 | 42 | 01:00:01;12 | R07\_A | 427 |
| 1 | V1 | 43 | 01:00:01;13 | R07\_A | 428 |
| 1 | V1 | 44 | 01:00:01;14 | R07\_A | 429 |
| 1 | V1 | 45 | 01:00:01;15 | R07\_A | 430 |
| 1 | V1 | 46 | 01:00:01;16 | R07\_A | 431 |
| 1 | V1 | 47 | 01:00:01;17 | R07\_A | 432 |
| 1 | V1 | 48 | 01:00:01;18 | R07\_A | 433 |
| 1 | V1 | 49 | 01:00:01;19 | R07\_A | 434 |
| 1 | V1 | 50 | 01:00:01;20 | R07\_A | 435 |
| 1 | V1 | 51 | 01:00:01;21 | R07\_A | 436 |
| 1 | V1 | 52 | 01:00:01;22 | R07\_A | 437 |
| 1 | V1 | 53 | 01:00:01;23 | R07\_A | 438 |
| 1 | V1 | 54 | 01:00:01;24 | R07\_A | 439 |
| 1 | V1 | 55 | 01:00:01;25 | R07\_A | 440 |
| 1 | V1 | 56 | 01:00:01;26 | R07\_A | 441 |
| 1 | V1 | 57 | 01:00:01;27 | R07\_A | 442 |
| 1 | V1 | 58 | 01:00:01;28 | R07\_A | 443 |

… (2,071 more rows in the original file)

## program/data/Run04\_DAQ.csv

[Open the file](output/program/data/Run04_DAQ.csv) · CSV table, 1.1 MB

| # San Benito Structural Test Lab - DAQ export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job SB-26-011  Run 04  2026-01-21 14:06:32  Rate 500 S/s  Units as column heads  Unfiltered | no offsets removed |   |   |   |   |   |
| # Sensor positions and polarity: drawing SK-3 |   |   |   |   |   |   |
| t\_s | SYNC\_V | A1\_g | A2\_g | A3\_g | SP1\_in | SP2\_in |
| 0.000 | 0.02 | 0.0194 | -0.0220 | 0.0472 | 14.210 | 15.846 |
| 0.002 | 0.01 | 0.0217 | -0.0105 | 0.0307 | 14.217 | 15.845 |
| 0.004 | 0.00 | 0.0139 | -0.0131 | 0.0209 | 14.214 | 15.853 |
| 0.006 | 0.01 | 0.0249 | -0.0064 | 0.0169 | 14.215 | 15.845 |
| 0.008 | 0.01 | 0.0075 | -0.0125 | 0.0285 | 14.211 | 15.842 |
| 0.010 | 0.00 | 0.0205 | -0.0031 | 0.0275 | 14.208 | 15.850 |
| 0.012 | 0.00 | 0.0074 | -0.0071 | 0.0425 | 14.216 | 15.848 |
| 0.014 | 0.01 | 0.0184 | 0.0043 | 0.0393 | 14.212 | 15.843 |
| 0.016 | 0.01 | 0.0189 | -0.0104 | 0.0265 | 14.210 | 15.844 |
| 0.018 | 0.00 | 0.0214 | -0.0151 | 0.0429 | 14.212 | 15.843 |
| 0.020 | 0.01 | 0.0203 | -0.0195 | 0.0405 | 14.211 | 15.844 |
| 0.022 | 0.01 | 0.0061 | -0.0182 | 0.0319 | 14.209 | 15.850 |
| 0.024 | 0.01 | 0.0231 | -0.0112 | 0.0298 | 14.213 | 15.854 |
| 0.026 | 0.01 | 0.0208 | -0.0067 | 0.0312 | 14.216 | 15.854 |
| 0.028 | 0.02 | 0.0055 | -0.0149 | 0.0305 | 14.216 | 15.845 |
| 0.030 | 0.02 | 0.0173 | -0.0063 | 0.0252 | 14.222 | 15.851 |
| 0.032 | 0.01 | 0.0215 | -0.0132 | 0.0375 | 14.214 | 15.855 |
| 0.034 | 0.01 | 0.0268 | -0.0176 | 0.0336 | 14.217 | 15.852 |
| 0.036 | 0.02 | 0.0178 | -0.0143 | 0.0328 | 14.210 | 15.846 |
| 0.038 | 0.02 | 0.0105 | -0.0176 | 0.0325 | 14.211 | 15.848 |
| 0.040 | 0.00 | 0.0202 | -0.0063 | 0.0232 | 14.211 | 15.850 |
| 0.042 | 0.00 | 0.0155 | -0.0076 | 0.0238 | 14.217 | 15.843 |
| 0.044 | 0.01 | 0.0213 | -0.0127 | 0.0315 | 14.208 | 15.848 |
| 0.046 | 0.01 | 0.0190 | -0.0157 | 0.0329 | 14.210 | 15.853 |
| 0.048 | 0.01 | 0.0214 | -0.0053 | 0.0420 | 14.209 | 15.852 |
| 0.050 | 0.01 | 0.0245 | -0.0033 | 0.0478 | 14.211 | 15.847 |
| 0.052 | 0.02 | 0.0149 | -0.0246 | 0.0440 | 14.209 | 15.839 |
| 0.054 | 0.00 | 0.0276 | -0.0229 | 0.0436 | 14.209 | 15.855 |
| 0.056 | 0.01 | 0.0203 | -0.0027 | 0.0341 | 14.215 | 15.843 |
| 0.058 | 0.01 | 0.0182 | -0.0185 | 0.0326 | 14.211 | 15.845 |
| 0.060 | 0.01 | 0.0196 | -0.0102 | 0.0236 | 14.215 | 15.848 |
| 0.062 | 0.01 | 0.0125 | 0.0129 | 0.0386 | 14.209 | 15.846 |
| 0.064 | 0.01 | 0.0172 | -0.0132 | 0.0224 | 14.209 | 15.850 |
| 0.066 | 0.02 | 0.0300 | -0.0025 | 0.0334 | 14.211 | 15.845 |
| 0.068 | 0.02 | 0.0268 | -0.0116 | 0.0386 | 14.216 | 15.855 |
| 0.070 | 0.01 | 0.0175 | -0.0179 | 0.0268 | 14.208 | 15.846 |
| 0.072 | 0.02 | 0.0219 | -0.0181 | 0.0197 | 14.208 | 15.845 |
| 0.074 | 0.01 | 0.0073 | -0.0173 | 0.0350 | 14.211 | 15.844 |
| 0.076 | 0.02 | 0.0075 | -0.0167 | 0.0378 | 14.218 | 15.843 |
| 0.078 | 0.01 | 0.0321 | -0.0094 | 0.0254 | 14.215 | 15.850 |
| 0.080 | 0.02 | 0.0155 | -0.0156 | 0.0249 | 14.213 | 15.847 |
| 0.082 | 0.01 | 0.0218 | -0.0014 | 0.0407 | 14.218 | 15.850 |
| 0.084 | 0.01 | 0.0165 | -0.0176 | 0.0383 | 14.214 | 15.832 |
| 0.086 | 0.01 | 0.0122 | -0.0108 | 0.0307 | 14.216 | 15.850 |
| 0.088 | 0.01 | 0.0178 | -0.0005 | 0.0273 | 14.214 | 15.841 |
| 0.090 | 0.00 | 0.0126 | -0.0039 | 0.0293 | 14.207 | 15.850 |
| 0.092 | 0.01 | 0.0234 | -0.0089 | 0.0332 | 14.210 | 15.849 |
| 0.094 | 0.00 | 0.0113 | -0.0110 | 0.0210 | 14.215 | 15.845 |
| 0.096 | 0.02 | 0.0255 | -0.0127 | 0.0262 | 14.210 | 15.842 |
| 0.098 | 0.02 | 0.0098 | -0.0047 | 0.0275 | 14.209 | 15.843 |
| 0.100 | 0.02 | 0.0163 | -0.0117 | 0.0351 | 14.212 | 15.843 |
| 0.102 | 0.01 | 0.0128 | -0.0171 | 0.0406 | 14.211 | 15.840 |
| 0.104 | 0.00 | 0.0086 | -0.0082 | 0.0482 | 14.205 | 15.848 |
| 0.106 | 0.02 | 0.0200 | -0.0150 | 0.0430 | 14.211 | 15.847 |
| 0.108 | 0.00 | 0.0046 | -0.0022 | 0.0282 | 14.212 | 15.839 |
| 0.110 | 0.01 | 0.0201 | -0.0012 | 0.0277 | 14.213 | 15.850 |

… (22,944 more rows in the original file)

## program/data/Run07\_DAQ.csv

[Open the file](output/program/data/Run07_DAQ.csv) · CSV table, 1.1 MB

| # San Benito Structural Test Lab - DAQ export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job SB-26-011  Run 07  2026-01-22 10:41:18  Rate 500 S/s  Units as column heads  Unfiltered | no offsets removed |   |   |   |   |   |
| # Sensor positions and polarity: drawing SK-3 |   |   |   |   |   |   |
| t\_s | SYNC\_V | A1\_g | A2\_g | A3\_g | SP1\_in | SP2\_in |
| 0.000 | 0.00 | 0.0052 | -0.0138 | 0.0206 | 14.212 | 12.375 |
| 0.002 | 0.01 | 0.0113 | -0.0132 | 0.0245 | 14.211 | 12.371 |
| 0.004 | 0.01 | 0.0147 | -0.0153 | 0.0235 | 14.207 | 12.373 |
| 0.006 | 0.02 | 0.0166 | -0.0127 | 0.0311 | 14.209 | 12.373 |
| 0.008 | 0.01 | 0.0246 | -0.0035 | 0.0364 | 14.202 | 12.373 |
| 0.010 | 0.01 | 0.0169 | -0.0048 | 0.0390 | 14.202 | 12.370 |
| 0.012 | 0.01 | 0.0208 | -0.0189 | 0.0349 | 14.206 | 12.373 |
| 0.014 | 0.02 | 0.0110 | -0.0171 | 0.0355 | 14.208 | 12.372 |
| 0.016 | 0.01 | 0.0145 | -0.0049 | 0.0244 | 14.203 | 12.377 |
| 0.018 | 0.01 | 0.0164 | -0.0199 | 0.0153 | 14.203 | 12.368 |
| 0.020 | 0.01 | 0.0138 | -0.0169 | 0.0292 | 14.207 | 12.368 |
| 0.022 | 0.01 | 0.0233 | -0.0116 | 0.0331 | 14.205 | 12.366 |
| 0.024 | 0.01 | 0.0034 | -0.0016 | 0.0491 | 14.210 | 12.366 |
| 0.026 | 0.00 | 0.0153 | -0.0141 | 0.0366 | 14.206 | 12.371 |
| 0.028 | 0.00 | 0.0282 | -0.0107 | 0.0283 | 14.206 | 12.368 |
| 0.030 | 0.01 | 0.0308 | -0.0189 | 0.0276 | 14.207 | 12.366 |
| 0.032 | 0.01 | 0.0205 | -0.0126 | 0.0288 | 14.209 | 12.377 |
| 0.034 | 0.01 | 0.0061 | -0.0072 | 0.0233 | 14.206 | 12.368 |
| 0.036 | 0.01 | 0.0106 | -0.0224 | 0.0415 | 14.204 | 12.374 |
| 0.038 | 0.01 | 0.0102 | 0.0011 | 0.0186 | 14.206 | 12.372 |
| 0.040 | 0.02 | 0.0216 | -0.0084 | 0.0186 | 14.208 | 12.363 |
| 0.042 | 0.01 | 0.0248 | -0.0087 | 0.0433 | 14.203 | 12.367 |
| 0.044 | 0.01 | 0.0241 | -0.0105 | 0.0312 | 14.204 | 12.373 |
| 0.046 | 0.02 | 0.0130 | 0.0002 | 0.0212 | 14.213 | 12.373 |
| 0.048 | 0.00 | 0.0054 | -0.0160 | 0.0280 | 14.208 | 12.373 |
| 0.050 | 0.01 | 0.0200 | -0.0248 | 0.0320 | 14.203 | 12.374 |
| 0.052 | 0.01 | 0.0097 | -0.0224 | 0.0344 | 14.207 | 12.369 |
| 0.054 | 0.01 | 0.0103 | -0.0185 | 0.0309 | 14.204 | 12.367 |
| 0.056 | 0.02 | 0.0277 | 0.0047 | 0.0378 | 14.208 | 12.375 |
| 0.058 | 0.01 | 0.0231 | -0.0167 | 0.0312 | 14.211 | 12.369 |
| 0.060 | 0.01 | 0.0104 | -0.0138 | 0.0398 | 14.212 | 12.370 |
| 0.062 | 0.01 | 0.0227 | 0.0028 | 0.0373 | 14.209 | 12.378 |
| 0.064 | 0.01 | 0.0135 | -0.0098 | 0.0349 | 14.206 | 12.377 |
| 0.066 | 0.02 | 0.0179 | -0.0229 | 0.0193 | 14.209 | 12.374 |
| 0.068 | 0.01 | 0.0199 | -0.0170 | 0.0203 | 14.212 | 12.370 |
| 0.070 | 0.01 | 0.0159 | -0.0140 | 0.0276 | 14.208 | 12.371 |
| 0.072 | 0.01 | 0.0175 | -0.0176 | 0.0295 | 14.198 | 12.371 |
| 0.074 | 0.00 | 0.0236 | -0.0102 | 0.0335 | 14.207 | 12.368 |
| 0.076 | 0.00 | 0.0131 | -0.0194 | 0.0374 | 14.201 | 12.380 |
| 0.078 | 0.00 | 0.0263 | -0.0134 | 0.0397 | 14.209 | 12.369 |
| 0.080 | 0.01 | 0.0270 | 0.0068 | 0.0297 | 14.208 | 12.376 |
| 0.082 | 0.01 | 0.0218 | -0.0162 | 0.0206 | 14.209 | 12.371 |
| 0.084 | 0.00 | 0.0101 | -0.0266 | 0.0098 | 14.214 | 12.370 |
| 0.086 | 0.01 | 0.0154 | -0.0105 | 0.0299 | 14.214 | 12.366 |
| 0.088 | -0.00 | 0.0110 | -0.0111 | 0.0305 | 14.205 | 12.373 |
| 0.090 | 0.01 | 0.0173 | -0.0122 | 0.0383 | 14.210 | 12.365 |
| 0.092 | 0.00 | 0.0243 | -0.0045 | 0.0427 | 14.205 | 12.367 |
| 0.094 | 0.02 | 0.0222 | -0.0103 | 0.0338 | 14.205 | 12.368 |
| 0.096 | 0.02 | 0.0226 | -0.0062 | 0.0319 | 14.211 | 12.370 |
| 0.098 | 0.00 | 0.0182 | -0.0137 | 0.0203 | 14.205 | 12.369 |
| 0.100 | 0.01 | 0.0148 | -0.0028 | 0.0249 | 14.203 | 12.373 |
| 0.102 | 0.00 | 0.0192 | -0.0232 | 0.0222 | 14.203 | 12.370 |
| 0.104 | 0.01 | 0.0152 | -0.0235 | 0.0201 | 14.210 | 12.374 |
| 0.106 | 0.01 | 0.0141 | -0.0062 | 0.0326 | 14.207 | 12.374 |
| 0.108 | 0.01 | 0.0232 | -0.0040 | 0.0418 | 14.204 | 12.360 |
| 0.110 | -0.00 | 0.0217 | -0.0056 | 0.0342 | 14.210 | 12.368 |

… (22,944 more rows in the original file)

## program/data/target\_track.csv

[Open the file](output/program/data/target_track.csv) · CSV table, 20 KB

| rec\_frame | x | y |
|---|---|---|
| 150 | 1179.70 | 125.88 |
| 151 | 1184.27 | 126.28 |
| 152 | 1188.63 | 125.91 |
| 153 | 1191.91 | 125.52 |
| 154 | 1192.38 | 126.10 |
| 155 | 1190.77 | 125.81 |
| 156 | 1186.63 | 125.91 |
| 157 | 1180.82 | 125.82 |
| 158 | 1174.34 | 126.26 |
| 159 | 1168.77 | 125.84 |
| 160 | 1165.61 | 125.92 |
| 161 | 1165.67 | 125.88 |
| 162 | 1169.56 | 125.72 |
| 163 | 1175.39 | 125.85 |
| 164 | 1181.91 | 125.52 |
| 165 | 1186.63 | 125.91 |
| 166 | 1189.37 | 125.57 |
| 167 | 1188.42 | 126.13 |
| 168 | 1186.27 | 125.97 |
| 169 | 1183.56 | 125.72 |
| 170 | 1181.36 | 125.56 |
| 171 | 1180.27 | 125.97 |
| 172 | 1180.18 | 126.30 |
| 173 | 1181.40 | 125.47 |
| 174 | 1181.68 | 125.85 |
| 175 | 1181.69 | 125.84 |
| 176 | 1180.87 | 125.75 |
| 177 | 1179.93 | 125.61 |
| 178 | 1178.87 | 125.75 |
| 179 | 1178.22 | 125.97 |
| 180 | 1178.15 | 126.10 |
| 181 | 1178.24 | 126.23 |
| 182 | 1178.40 | 126.29 |
| 183 | 1178.16 | 126.04 |
| 184 | 1177.16 | 125.66 |
| 185 | 1175.72 | 125.81 |
| 186 | 1174.26 | 126.09 |
| 187 | 1174.15 | 126.10 |
| 188 | 1176.00 | 125.85 |
| 189 | 1179.58 | 125.96 |
| 190 | 1184.15 | 126.10 |
| 191 | 1188.99 | 125.65 |
| 192 | 1191.84 | 125.76 |
| 193 | 1192.15 | 126.10 |
| 194 | 1189.51 | 126.08 |
| 195 | 1184.10 | 126.34 |
| 196 | 1178.24 | 126.23 |
| 197 | 1172.99 | 125.65 |
| 198 | 1169.64 | 125.95 |
| 199 | 1169.64 | 125.95 |
| 200 | 1173.22 | 125.57 |
| 201 | 1179.22 | 125.57 |
| 202 | 1185.22 | 125.57 |
| 203 | 1188.99 | 125.65 |
| 204 | 1188.11 | 126.37 |
| 205 | 1183.99 | 125.61 |
| 206 | 1176.45 | 126.23 |
| 207 | 1168.93 | 125.69 |
| 208 | 1163.28 | 125.90 |

… (961 more rows in the original file)

## program/fonts/Inter-Bold.otf

[Open the file](output/program/fonts/Inter-Bold.otf) · OTF file, 611 KB

OTF file (611 KB).

## program/fonts/Inter-SemiBold.otf

[Open the file](output/program/fonts/Inter-SemiBold.otf) · OTF file, 610 KB

OTF file (610 KB).

## program/fonts/Inter\_license.txt

[Open the file](output/program/fonts/Inter_license.txt) · text, 6 KB

```
Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: fonts-inter
Upstream-Contact: The Inter Project Authors <rasmus@notion.se>
Source: https://github.com/rsms/inter
Files-Excluded: docs/font-files/*.woff* docs/lab docs/samples

Files: *
Copyright: 2016-2023 The Inter Project Authors <rasmus@notion.se>
License: OFL-1.1 and Apache-2.0

License: OFL-1.1
 PREAMBLE
 The goals of the Open Font License (OFL) are to stimulate worldwide
 development of collaborative font projects, to support the font
 creation efforts of academic and linguistic communities, and to
 provide a free and open framework in which fonts may be shared and
 improved in partnership with others.
 .
 The OFL allows the licensed fonts to be used, studied, modified and
 redistributed freely as long as they are not sold by themselves. The
 fonts, including any derivative works, can be bundled, embedded,
 redistributed and/or sold with any software provided that any
 reserved names are not used by derivative works. The fonts and
 derivatives, however, cannot be released under any other type of
 license. The requirement for fonts to remain under this license
 does not apply to any document created using the fonts or their
 derivatives.
 .
 DEFINITIONS
 Font Software refers to the set of files released by the
 Copyright Holder(s) under this license and clearly marked as such.
 This may include source files, build scripts and documentation.
 .
 Reserved Font Name refers to any names specified as such after
 the copyright statement(s).
 .
 Original Version refers to the collection of Font Software
 components as distributed by the Copyright Holder(s).
 .
 Modified Version refers to any derivative made by adding to,
 deleting, or substituting in part or in whole any of the components
 of the Original Version, by changing formats or by porting the Font
 Software to a new environment.
 .
 Author refers to any designer, engineer, programmer, technical
 writer or other person who contributed to the Font Software.
 .
 PERMISSION & CONDITIONS
 Permission is hereby granted, free of charge, to any person
 obtaining a copy of the Font Software, to use, study, copy, merge,
 embed, modify, redistribute, and sell modified and unmodified copies
 of the Font Software, subject to the following conditions:
 .
 1) Neither the Font Software nor any of its individual components,
    in Original or Modified Versions, may be sold by itself.
 .
 2) Original or Modified Versions of the Font Software may be bundled,
    redistributed and/or sold with any software, provided that each
    copy contains the above copyright notice and this license. These
    can be included either as stand-alone text files, human-readable
    headers or in the appropriate machine-readable metadata fields
    within text or binary files as long as those fields can be easily
    viewed by the user.
 .
 3) No Modified Version of the Font Software may use the Reserved Font
    Name(s) unless explicit written permission is granted by the
    corresponding Copyright Holder. This restriction only applies to
    the primary font name as presented to the users.
 .
 4) The name(s) of the Copyright Holder(s) or the Author(s) of the
    Font Software shall not be used to promote, endorse or advertise
    any Modified Version, except to acknowledge the contribution(s)
    of the Copyright Holder(s) and the Author(s) or with their
    explicit written permission.
 .
 5) The Font Software, modified or unmodified, in part or in whole,
    must be distributed entirely under this license, and must not be
    distributed under any other license. The requirement for fonts to
    remain under this license does not apply to any document created
    using the Font Software.
 .
 TERMINATION
 This license becomes null and void if any of the above conditions
 are not met.
 .
 DISCLAIMER
 THE FONT SOFTWARE IS PROVIDED AS IS, WITHOUT WARRANTY OF ANY KIND,
 EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
 MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
 OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL
 THE COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 LIABILITY, INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR
 CONSEQUENTIAL DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR
 OTHERWISE, ARISING FROM, OUT OF THE USE OR INABILITY TO USE THE FONT
 SOFTWARE OR FROM OTHER DEALINGS IN THE FONT SOFTWARE.

License: Apache-2.0
 Licensed to the Apache Software Foundation (ASF) under one or more
 contributor license agreements.  See the NOTICE file distributed with
 this work for additional information regarding copyright ownership.
 The ASF licenses this file to You under the Apache License, Version 2.0
 (the "License"); you may not use this file except in compliance with
 the License.  You may obtain a copy of the License at
 .
      https://www.apache.org/licenses/LICENSE-2.0
 .
 Unless required by applicable law or agreed to in writing, software
 distributed under the License is distributed on an "AS IS" BASIS,
 WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 See the License for the specific language governing permissions and
 limitations under the License.
 .
 On Debian systems, the full text of the Apache Software License version 2 can
 be found in the file `/usr/share/common-licenses/Apache-2.0'.

Files: debian/*
Copyright: 2019-2023 Gürkan Myczko <tar@debian.org>
License: GPL-2+
 This package is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License as published by
 the Free Software Foundation; either version 2 of the License, or
 (at your option) any later version.
 .
 This package is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
 .
 You should have received a copy of the GNU General Public License
 along with this program. If not, see <https://www.gnu.org/licenses/>
 .
 On Debian systems, the complete text of the GNU General
 Public License version 2 can be found in "/usr/share/common-licenses/GPL-2".
```

## program/make\_graphics.py

[Open the file](output/program/make_graphics.py) · Python code, 36 KB

```
#!/usr/bin/env python3
"""
QuietDeck booth video - graphics program.

  python make_graphics.py preview     graphics over the stand-in picture   -> out/preview.mp4   (H.264)
  python make_graphics.py overlay     graphics by themselves               -> out/overlay.mov   (ProRes 4444, straight alpha)
  python make_graphics.py readings    what the screen shows, every frame   -> out/readings.csv
  python make_graphics.py track       find the sensor target in a new stand-in picture
  python make_graphics.py still 400   one frame, to check a change quickly -> out/still_0400.png

Options:  --out FILE   --from N --to N (part of the video, record frames, both included)
Needs Python 3.11 or later with numpy, scipy, pillow and opencv, and ffmpeg.
Words are in copy.txt. Everything that changes with a new test or a new cut is in project.json.
"""
import argparse
import configparser
import csv
import json
import math
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfiltfilt

HERE = Path(__file__).resolve().parent
W, H = 1920, 1080
FPS = 30000 / 1001
SPLIT_L_END, SPLIT_R_START = 957, 963          # the black divider in shot 7
LOGO = (1660, 48, 1860, 128)                    # x0, y0, x1, y1 kept empty from start to finish


def stop(msg):
    sys.exit("\nSTOPPED: " + msg + "\n")


def rgb(hexcode):
    return tuple(int(hexcode[i:i + 2], 16) for i in (0, 2, 4))


# ------------------------------------------------------------------ lab data

class Run:
    """One test run, processed the way the lab report describes."""

    def __init__(self, name, spec, proc):
        self.name, self.spec = name, spec
        path = HERE / spec["csv"]
        if not path.exists():
            stop(f"Run {name}: cannot find {spec['csv']}")
        lines = [ln for ln in path.read_text(encoding="utf-8-sig").splitlines() if ln.strip() and not ln.startswith("#")]
        head = [c.strip() for c in lines[0].split(",")]
        need = ["t_s", "SYNC_V", "A1_g", "A3_g", "SP1_in", "SP2_in"]
        missing = [c for c in need if c not in head]
        if missing:
            stop(f"Run {name}: {spec['csv']} has no column {', '.join(missing)}")
        raw = np.array([ln.split(",") for ln in lines[1:]], dtype=float)
        col = {c: raw[:, head.index(c)] for c in need}
        daq = col["t_s"]
        rate = 1 / np.median(np.diff(daq))
        self.rate = rate
        self.t = daq - spec["floor_start_s"]             # seconds from the start of floor motion
        zero = (daq >= proc["zero_from_s"]) & (daq <= proc["zero_to_s"])
        sos = butter(proc["order"], proc["lowpass_hz"], fs=rate, output="sos")

        def clean(x):
            return sosfiltfilt(sos, x - x[zero].mean())

        self.floor = clean(col["A1_g"])
        self.top = clean(col["A3_g"])
        # SP1 pays out when the table moves WEST, SP2 pays out when the rack moves EAST.
        # rack relative to table, plus to the east = SP2 - (-SP1) = SP2 + SP1
        self.travel = clean(col["SP1_in"]) + clean(col["SP2_in"])
        started = self.t >= 0
        self.peak = np.maximum.accumulate(np.where(started, np.abs(self.top), 0.0))
        lit = col["SYNC_V"] > 2.5
        self.led_times = daq[1:][lit[1:] & ~lit[:-1]] - spec["floor_start_s"]
        if len(self.led_times) < 1:
            stop(f"Run {name}: no LED flash found on the SYNC channel")

    def at(self, series, t):
        return float(np.interp(t, self.t, series))

    def peak_at(self, t):
        """Highest rack top value up to this moment, from every sample, not just the frames shown."""
        i = np.searchsorted(self.t, t + 1e-9, side="right") - 1
        return max(float(self.peak[max(i, 0)]), abs(self.at(self.top, t)) if t >= 0 else 0.0)


class Project:
    def __init__(self):
        self.cfg = json.loads((HERE / "project.json").read_text(encoding="utf-8"))
        c = self.cfg
        self.runs = {n: Run(n, s, c["processing"]) for n, s in c["runs"].items()}
        self.col = {k: rgb(v) for k, v in c["colors"].items()}
        self.shots = c["shots"]
        self.n = c["frames"]
        by = {}
        for r in self.runs.values():
            by.setdefault(r.spec["condition"], r)
        if set(by) != {"bolted", "quietdeck"}:
            stop("project.json needs one run with condition 'bolted' and one with 'quietdeck'")
        self.bolted, self.qd = by["bolted"], by["quietdeck"]
        self.frame_to_time()
        self.build_states()
        self.load_copy()
        top = max(np.abs(r.top).max() for r in self.runs.values())
        top = max(top, max(np.abs(r.floor).max() for r in self.runs.values()))
        self.chart_range = top * 1.07

    # ---- picture to test time
    def frame_to_time(self):
        self.clip = {}
        for name, c in self.cfg["clips"].items():
            run = self.runs[c["run"]]
            rate = c["rate_set"] * 1000 / 1001
            t1 = run.led_times[0]
            if c.get("led2_frame") is not None:
                if len(run.led_times) < 2:
                    stop(f"{name}: the log has a second LED flash but run {c['run']} does not")
                measured = (c["led2_frame"] - c["led1_frame"]) / (run.led_times[1] - t1)
                if abs(measured / rate - 1) > 0.0005:
                    stop(f"{name}: the two LED flashes give {measured:.2f} frames a second, not {rate:.2f}. "
                         "Check the LED frames and rate in project.json.")
            self.clip[name] = (run, rate, c["led1_frame"], t1)

        self.src = {"V1": {}, "V2": {}}
        self.tc = {}
        with open(HERE / self.cfg["timewarp"], newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                n = int(r["rec_frame"])
                self.tc[n] = r["rec_tc"]
                if r["clip"] in self.clip:
                    self.src[r["track"]][n] = (r["clip"], int(r["src_frame"]))
                elif r["clip"] not in ("", "BL"):
                    stop(f"The timewarp file uses clip {r['clip']}, which is not in project.json")

    def test_time(self, track, n):
        name, f = self.src[track][n]
        run, rate, f1, t1 = self.clip[name]
        return run, t1 + (f - f1) / rate

    def speed(self, track, n, first, last):
        """How many times slower than life: 1, 2, 4 or 8. 0 = picture held."""
        s = self.src[track]
        f = lambda k: s[min(max(k, first), last)][1]
        if (n < last and f(n + 1) == f(n)) or (n > first and f(n - 1) == f(n)):
            return 0
        a, b = max(n - 2, first), min(n + 2, last)
        while f(b) == f(b - 1) and b > n:
            b -= 1
        step = (f(b) - f(a)) / (b - a)
        real = self.clip[s[n][0]][1] / FPS                 # source frames per record frame at real speed
        return 2 ** max(0, round(math.log2(real / step)))

    # ---- the one list that both the picture and the readings file are made from
    def build_states(self):
        self.states = {}
        wash = self.cfg["wash"]
        for sh in self.shots:
            if sh["kind"] not in ("single", "split"):
                continue
            sides = [("", "V1")] if sh["kind"] == "single" else [("L", "V1"), ("R", "V2")]
            level = {s: 0.0 for s, _ in sides}
            for n in range(sh["first"], sh["last"] + 1):
                out = []
                for side, track in sides:
                    run, t = self.test_time(track, n)
                    top = run.at(run.top, t)
                    on = abs(top) > self.cfg["alarm_g"]
                    k = 1 / wash["fade_in_frames"] if on else -1 / wash["fade_out_frames"]
                    level[side] = min(1.0, max(0.0, level[side] + k))
                    out.append(dict(side=side, run=run, t=t, floor=abs(run.at(run.floor, t)), top=abs(top),
                                    peak=run.peak_at(t), alarm=on, wash=level[side],
                                    travel=None if run.spec["condition"] == "bolted" else run.at(run.travel, t)))
                self.states[n] = dict(shot=sh, sides=out, clock=out[0]["t"],
                                      speed=self.speed("V1", n, sh["first"], sh["last"]))

    def load_copy(self):
        cp = configparser.ConfigParser(delimiters=("=",), comment_prefixes=("#",), interpolation=None)
        cp.read_string((HERE / "copy.txt").read_text(encoding="utf-8-sig"))
        b, q = np.abs(self.bolted.top).max(), np.abs(self.qd.top).max()
        hold = [s["sides"][0]["peak"] for s in self.states.values() if s["speed"] == 0 and s["shot"].get("freeze")]
        self.numbers = dict(
            hold_peak=f"{hold[0]:.2f}" if hold else "", travel_peak=f"{np.abs(self.qd.travel).max():.1f}",
            # worked out from the two-decimal peaks, so anyone can check it from the numbers on screen
            reduction=f"{100 * (1 - round(q, 2) / round(b, 2)):.0f}", bolted_peak=f"{b:.2f}", quietdeck_peak=f"{q:.2f}",
            bolted_level=self.bolted.spec["level_pct"], quietdeck_level=self.qd.spec["level_pct"])
        self.copy = {s: dict(cp[s]) for s in cp.sections()}

    def words(self, section, key, **more):
        try:
            text = self.copy[section][key].format(**{**self.numbers, **more})
        except KeyError as e:
            stop(f"copy.txt: [{section}] {key} is missing or uses a number the program does not know ({e})")
        return [p.strip() for p in text.split("|")]

    def speed_words(self, k):
        if k == 0:
            return self.words("speed", "paused")[0]
        if k == 1:
            return self.words("speed", "real_time")[0]
        return self.words("speed", "slower", times=k)[0]

    # ---- checks against the lab's own table
    def check(self):
        print("Check against the lab report")
        bad = False
        for r in self.runs.values():
            s = r.spec
            i = int(np.abs(r.top).argmax())
            rows = [("floor peak g", np.abs(r.floor).max(), s["lab_table_g"], 2),
                    ("rack top peak g", abs(r.top[i]), s["lab_rack_top_g"], 2),
                    ("rack top peak time s", r.t[i], s["lab_rack_top_s"], 2)]
            if s.get("lab_travel_in") is not None:
                rows.append(("peak travel in", np.abs(r.travel).max(), s["lab_travel_in"], 1))
            for label, ours, lab, d in rows:
                ok = abs(round(ours, d) - lab) < 0.6 * 10 ** -d
                bad |= not ok
                print(f"  Run {r.name}  {label:<21} ours {ours:8.{d}f}   lab {lab:8.{d}f}   {'ok' if ok else 'DOES NOT MATCH'}")
        if bad:
            stop("our numbers do not match the lab's table. Do not use the video until that is explained.")
        rng, most = self.cfg["slider_range_in"], np.abs(self.qd.travel).max()
        if most > rng or rng % 2:
            stop(f"peak travel is {most:.1f} in. Set slider_range_in in project.json to an even number above that (now {rng}).")
        ts = [(s["sides"][0]["t"] - s["sides"][1]["t"]) for s in self.states.values() if len(s["sides"]) == 2]
        if ts and max(map(abs, ts)) > 0.010:
            stop(f"the two halves of the split screen are {max(map(abs, ts)):.3f} s apart, too far for one clock.")


# ------------------------------------------------------------------ readings file

def write_readings(p, out):
    n_rows = 0
    z = lambda v, d: f"{v + 0.0:.{d}f}".replace("-0.00", "0.00") if abs(v) < 0.005 else f"{v:.{d}f}"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow("rec_frame rec_tc shot side run test_clock_s floor_g rack_top_g peak_g travel_in speed_tag alarm_on".split())
        for n, st in sorted(p.states.items()):
            for s in st["sides"]:
                w.writerow([n, p.tc[n], st["shot"]["shot"], s["side"], s["run"].name, f"{st['clock']:.2f}",
                            f"{s['floor']:.2f}", f"{s['top']:.2f}", f"{s['peak']:.2f}",
                            "" if s["travel"] is None else z(s["travel"], 2), p.speed_words(st["speed"]), int(s["alarm"])])
                n_rows += 1
    print(f"Wrote {out}  ({n_rows} rows)")


# ------------------------------------------------------------------ sensor target

def ffmpeg_reader(p, first, last):
    """The stand-in picture as RGB frames, read as Rec.709."""
    path = HERE / p.cfg["proxy"]
    if not path.exists():
        stop(f"cannot find the stand-in picture {p.cfg['proxy']}")
    vf = f"select='between(n,{first},{last})',scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24"
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v:0", "-vf", vf, "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = W * H * 3
    for _ in range(first, last + 1):
        buf = proc.stdout.read(size)
        if len(buf) < size:
            stop("the stand-in picture is shorter than project.json says")
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    proc.stdout.close()
    proc.wait()


def track(p):
    """Center of the yellow and black target, from its two yellow quarters."""
    rows, lost = [], []
    for sh in p.shots:
        if not sh.get("sensor"):
            continue
        for n, im in zip(range(sh["first"], sh["last"] + 1), ffmpeg_reader(p, sh["first"], sh["last"])):
            r = im[30:260].astype(int)
            m = (r[..., 0] > 200) & (r[..., 1] > 170) & (r[..., 2] < 110)
            ys, xs = np.nonzero(m)
            if len(xs) < 60:
                lost.append(n)
                continue
            rows.append((n, xs.mean(), ys.mean() + 30))
    if lost:
        stop(f"lost the target on {len(lost)} frames, first one {lost[0]}. Nothing was written.")
    out = HERE / p.cfg["target_track"]
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rec_frame", "x", "y"])
        w.writerows([(n, f"{x:.2f}", f"{y:.2f}") for n, x, y in rows])
    print(f"Wrote {out}  ({len(rows)} frames)")


def load_track(p):
    path = HERE / p.cfg["target_track"]
    if not path.exists():
        track(p)
    with open(path, newline="") as f:
        pts = {int(r["rec_frame"]): (float(r["x"]), float(r["y"])) for r in csv.DictReader(f)}
    for sh in p.shots:
        if sh.get("sensor") and any(n not in pts for n in range(sh["first"], sh["last"] + 1)):
            stop(f"the target track does not cover shot {sh['shot']}. Run:  python make_graphics.py track")
    return pts


# ------------------------------------------------------------------ drawing

FONT = {"semi": "fonts/Inter-SemiBold.otf", "bold": "fonts/Inter-Bold.otf"}


@lru_cache(None)
def font(weight, size):
    return ImageFont.truetype(str(HERE / FONT[weight]), size)


class Canvas:
    """Graphics for one frame, kept as premultiplied color plus alpha, 0 to 1."""

    def __init__(self):
        self.a = np.zeros((H, W, 4), np.float32)

    def clear(self):
        self.a[:] = 0

    def guard(self, x0, y0, x1, y1):
        if x0 < LOGO[2] and x1 > LOGO[0] and y0 < LOGO[3] and y1 > LOGO[1]:
            stop("something would be drawn in the logo box. Shorten the words or move the item.")

    def stamp(self, mask, x, y, color, opacity=1.0):
        """Lay a flat color through a 0..1 mask whose top left corner is at x, y."""
        h, w = mask.shape
        self.guard(x, y, x + w, y + h)
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
        if x1 <= x0 or y1 <= y0 or opacity <= 0:
            return
        m = mask[y0 - y:y1 - y, x0 - x:x1 - x, None] * opacity
        d = self.a[y0:y1, x0:x1]
        src = np.array([*(c / 255 for c in color), 1.0], np.float32)
        d *= 1 - m
        d += m * src

    def wash(self, x0, x1, color, opacity):
        """Full height tint. The only thing allowed to pass over the logo box, and the logo sits above it."""
        if opacity > 0:
            self.rect(x0, 0, x1, H, color, opacity, guard=False)

    def rect(self, x0, y0, x1, y1, color, opacity, guard=True):
        if guard:
            self.guard(x0, y0, x1, y1)
        d = self.a[y0:y1, x0:x1]
        d *= 1 - opacity
        d += np.array([*(c / 255 * opacity for c in color), opacity], np.float32)

    def over(self, pic):
        out = pic.astype(np.float32) * (1 - self.a[..., 3:]) + self.a[..., :3] * 255
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)

    def straight(self):
        """Unpremultiplied 16 bit RGBA for the graphics-only file."""
        al = self.a[..., 3:]
        col = np.divide(self.a[..., :3], al, out=np.zeros_like(self.a[..., :3]), where=al > 1e-4)
        return (np.clip(np.concatenate([col, al], 2), 0, 1) * 65535 + 0.5).astype("<u2")


@lru_cache(4000)
def text_mask(text, weight, size):
    """(mask, left offset, baseline row)"""
    f = font(weight, size)
    asc, desc = f.getmetrics()
    w = int(f.getlength(text)) + 12
    im = Image.new("L", (w, asc + desc + 4), 0)
    ImageDraw.Draw(im).text((4, asc), text, font=f, fill=255, anchor="ls")
    return np.asarray(im, np.float32) / 255, 4, asc


def text_w(text, weight, size):
    return font(weight, size).getlength(text)


def digit_w(weight, size):
    return max(font(weight, size).getlength(d) for d in "0123456789")


class Artist:
    def __init__(self, p):
        self.p, self.c = p, p.col
        self.min = p.cfg["min_type_px"]
        self.cv = Canvas()
        self.track = load_track(p)
        self.fitted = {}

    # ---- type
    def size_ok(self, size):
        if size < self.min:
            stop(f"type at {size} px is smaller than the {self.min} px limit")

    def text(self, s, x, base, size, weight="bold", color=None, align="l", op=1.0):
        self.size_ok(size)
        w = text_w(s, weight, size)
        x = x - (w if align == "r" else w / 2 if align == "c" else 0)
        m, left, b = text_mask(s, weight, size)
        self.cv.stamp(m, int(round(x)) - left, int(round(base)) - b, color or self.c["type"], op)
        return w

    def number(self, s, x, base, size, weight="bold", color=None, align="l", op=1.0):
        """Digits on equal spacing so live numbers do not jitter sideways."""
        dw = digit_w(weight, size)
        adv = [dw if ch.isdigit() else text_w(ch, weight, size) for ch in s]
        x = x - (sum(adv) if align == "r" else sum(adv) / 2 if align == "c" else 0)
        for ch, a in zip(s, adv):
            self.text(ch, x + (a - text_w(ch, weight, size)) / 2, base, size, weight, color, "l", op)
            x += a
        return sum(adv)

    def fit(self, s, size, width, weight="bold"):
        """Largest size up to 'size' at which s fits the width. Stops if that is too small to read."""
        key = (s, size, width, weight)
        if key not in self.fitted:
            k = size
            while k > self.min and text_w(s, weight, k) > width:
                k -= 1
            if text_w(s, weight, k) > width:
                stop(f'"{s}" is too long to fit at a size people can read from the aisle. Shorten it in copy.txt.')
            self.fitted[key] = k
        return self.fitted[key]

    def value(self, v, right, base, size, color):
        u = int(size * 0.55) if size * 0.55 >= self.min else self.min
        w = self.text("g", right, base, u, "semi", color, "r")
        self.number(f"{v:.2f}", right - w - size * 0.14, base, size, "bold", color, "r")

    # ---- G2 readout panel
    def panel(self, s, x0, x1, y0, pad, wide):
        c, cv = self.c, self.cv
        navy, op = c["navy"], self.p.cfg["panel_opacity"]
        bolted = s["run"].spec["condition"] == "bolted"
        hot, al = c["bolted" if bolted else "quietdeck"], s["alarm"]
        L, R = x0 + pad, x1 - pad
        if wide:
            # quake level, then the numbers, then the chart
            y_num, y_chart, y_end = y0 + 72, y0 + 72 + 388, 850
            cv.rect(x0, y0, x1, y_num, navy, op)

… (the rest is in the original file)
```

## program/project.json

[Open the file](output/program/project.json) · JSON data, 3 KB

```
{
  "_read_me": "Everything that changes from one test or one cut to the next is in this file. Lines starting with _ are notes.",

  "proxy": "data/RackDemo_v07_proxy.mp4",
  "timewarp": "data/RackDemo_v07_timewarp.csv",
  "target_track": "data/target_track.csv",
  "frames": 2010,
  "start_timecode": "01:00:00;00",

  "_runs": "floor_start_s = 'Start of floor motion, DAQ time' in the lab report run log. lab_* = the lab's results table, used only to check our numbers.",
  "runs": {
    "04": {"csv": "data/Run04_DAQ.csv", "condition": "bolted",    "level_pct": 75,  "floor_start_s": 6.250,
           "lab_table_g": 0.78, "lab_rack_top_g": 2.02, "lab_rack_top_s": 17.09, "lab_travel_in": null},
    "07": {"csv": "data/Run07_DAQ.csv", "condition": "quietdeck", "level_pct": 100, "floor_start_s": 5.870,
           "lab_table_g": 1.04, "lab_rack_top_g": 0.37, "lab_rack_top_s": 20.00, "lab_travel_in": 5.6}
  },

  "_processing": "Lab report section 6.",
  "processing": {"zero_from_s": 3.5, "zero_to_s": 5.5, "lowpass_hz": 30, "order": 4},

  "_clips": "From the lab camera log. rate = 'Rate set' 240 is really 240000/1001, 120 is 120000/1001. led2 null = not recorded.",
  "clips": {
    "R04_A": {"run": "04", "rate_set": 240, "led1_frame": 424, "led2_frame": 10354},
    "R04_B": {"run": "04", "rate_set": 120, "led1_frame": 263, "led2_frame": 5227},
    "R07_A": {"run": "07", "rate_set": 240, "led1_frame": 435, "led2_frame": 10272},
    "R07_B": {"run": "07", "rate_set": 120, "led1_frame": 172, "led2_frame": null},
    "R07_C": {"run": "07", "rate_set": 240, "led1_frame": 521, "led2_frame": 10358}
  },

  "_shots": "first/last are record frames. east = which way east is in the picture: right for A and C, left for B (behind the rack). slider_zero_x = picture x of the rack center with the platform centered.",
  "shots": [
    {"shot": 1, "first": 0,    "last": 149,  "kind": "title"},
    {"shot": 2, "first": 150,  "last": 449,  "kind": "single", "layout": "A", "sensor": true,  "slider": false, "freeze": true},
    {"shot": 3, "first": 450,  "last": 629,  "kind": "single", "layout": "B", "sensor": true,  "slider": false},
    {"shot": 4, "first": 630,  "last": 929,  "kind": "single", "layout": "A", "sensor": true,  "slider": true, "east": "right", "slider_zero_x": 1180},
    {"shot": 5, "first": 930,  "last": 1169, "kind": "single", "layout": "C", "sensor": false, "slider": true, "east": "right", "slider_zero_x": 1200},
    {"shot": 6, "first": 1170, "last": 1409, "kind": "single", "layout": "B", "sensor": true,  "slider": true, "east": "left",  "slider_zero_x": 640},
    {"shot": 7, "first": 1410, "last": 1769, "kind": "split"},
    {"shot": 8, "first": 1770, "last": 2009, "kind": "end"}
  ],

  "alarm_g": 1.0,
  "_wash": "Red wash over the picture. strength 0 to 1. split_both_halves true puts it over both halves of shot 7 instead of the bolted half only. Read the README about flashing before you raise strength or shorten fade_out.",
  "wash": {"strength": 0.36, "fade_in_frames": 2, "fade_out_frames": 15, "split_both_halves": false},

  "chart_seconds": 4.0,
  "slider_px_per_in": 22.0,
  "slider_range_in": 6,
  "min_type_px": 50,

  "colors": {"navy": "0B1F33", "floor": "B8C4CE", "quietdeck": "3DA5F4", "bolted": "F28C28", "alarm": "E02B2B", "alarm_chart": "4A1420", "type": "FFFFFF"},
  "panel_opacity": 0.80
}
```

## program/README.txt

[Open the file](output/program/README.txt) · text, 4 KB

```
QUIETDECK BOOTH VIDEO - GRAPHICS PROGRAM

make_graphics.py   the program
copy.txt           every word on screen. Edit this for late copy changes.
project.json       everything else that changes: files, runs, levels, LED frames,
                   shot list, colors, red wash
data/              lab data, timewarp, stand-in picture, sensor target track
fonts/             Inter (free license, in the same folder)


SET UP
Python 3.11 or later with numpy, scipy, pillow and opencv, and ffmpeg 5.1 or
later. Open a terminal in this folder. Nothing to install in After Effects.


THE GRAPHICS-ONLY FILE FOR THE REAL PICTURES (Curtis)
  python make_graphics.py overlay
Writes out/overlay.mov: ProRes 4444, straight alpha, 2010 frames, 1920x1080,
29.97, start 01:00:00;00, Rec.709. Lay it over v07 from the first frame, normal
blend. In the import settings choose straight (unmatted) alpha.
  - Put the logo on a track ABOVE the graphics. No panel or type enters the logo
    box, but the red alarm wash covers the whole picture, box included.
  - The sensor line follows data/target_track.csv, measured from the stand-in.
    It does not need the real pictures.
  - On the booth TV turn overscan off ("Just Scan", "Screen Fit", "1:1"). The
    readout type starts 36 px from the left edge.


OTHER COMMANDS
  python make_graphics.py still 400     one frame as a PNG, to check a change
  python make_graphics.py preview       H.264 over the stand-in picture
  python make_graphics.py readings      CSV of what the screen shows
  add  --from 1410 --to 1769            for part of the video (preview, overlay)
Every command first checks our peaks against the lab's table and stops if they
do not match.


A NEW TEST (MAY)
1. Put the new DAQ files, timewarp CSV and stand-in picture in data/.
2. In project.json update, in this order:
     proxy, timewarp, frames
     runs     DAQ file, level, start of floor motion (report run log), and the
              lab_* numbers from the report's results table. Keep one run marked
              "bolted" and one "quietdeck".
     clips    camera rate and LED frames (lab camera log)
     shots    first and last record frame, camera, which side is east, and
              slider_zero_x (picture x of the rack center when the platform is
              centered)
     slider_range_in   if travel goes past 6 in. Use an even number.
3. python make_graphics.py track        finds the target in the new stand-in
4. Update copy.txt: the test date, and anything else. The numbers in {braces}
   fill themselves in.
5. python make_graphics.py readings, then preview. Watch it once for anything
   touching the rack: the panel, clock and label positions are set for the v07
   framing (layouts A, B and C in make_graphics.py).


HOW THE NUMBERS ARE MADE
Processing   Lab report section 6: zero on 3.5 to 5.5 s, 30 Hz low-pass, 4th
             order, forward and backward.
Clock        Camera frame -> LED flash -> DAQ time -> minus the lab's start of
             floor motion. "240" is 239.76 and "120" is 119.88 frames a second.
Travel       SP1 + SP2, plus to the east. SP1 is wired from the east wall and
             SP2 from the west wall, so adding them takes the table's own motion
             out.
PEAK         Highest rack top value since the floor started moving, from every
             DAQ sample, not just the frames on screen.
Alarm        Rack top over 1.0 g before rounding. A frame can read 1.00 and be
             in alarm (two frames in shot 7).
Speed tag    8x, 4x, 2x or REAL TIME, whichever is nearest. Steady stretches are
             exact. The ramps last about half a second.


FLASHING RED
In real time the bolted rack passes 1.0 g up to six times a second. Full-screen
red flashing faster than three times a second can trigger seizures. So the
numbers block switches red exactly with the data, while the wash over the picture
comes up fast and fades over half a second, which holds it up between peaks.
Measured on the finished stand-in video, the area flashing faster than three a
second is about 7% of the screen. The published limits work out to about 10% of
this screen from 12 feet (WCAG) and 25% (broadcast). Do not shorten
fade_out_frames or raise strength in project.json without checking this again.
```

## QuietDeck\_booth\_v07\_graphics\_over\_standin.mp4

[Open the file](output/QuietDeck_booth_v07_graphics_over_standin.mp4) · film, 13.5 MB

Film file (13,792 KB).

## QuietDeck\_booth\_v07\_readings.csv

[Open the file](output/QuietDeck_booth_v07_readings.csv) · CSV table, 116 KB

| rec\_frame | rec\_tc | shot | side | run | test\_clock\_s | floor\_g | rack\_top\_g | peak\_g | travel\_in | speed\_tag | alarm\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 150 | 01:00:05;00 | 2 |   | 04 | 2.12 | 0.12 | 0.19 | 0.43 |   | REAL TIME | 0 |
| 151 | 01:00:05;01 | 2 |   | 04 | 2.16 | 0.18 | 0.07 | 0.43 |   | REAL TIME | 0 |
| 152 | 01:00:05;02 | 2 |   | 04 | 2.19 | 0.13 | 0.33 | 0.43 |   | REAL TIME | 0 |
| 153 | 01:00:05;03 | 2 |   | 04 | 2.22 | 0.11 | 0.53 | 0.53 |   | REAL TIME | 0 |
| 154 | 01:00:05;04 | 2 |   | 04 | 2.26 | 0.23 | 0.60 | 0.60 |   | REAL TIME | 0 |
| 155 | 01:00:05;05 | 2 |   | 04 | 2.29 | 0.23 | 0.56 | 0.60 |   | REAL TIME | 0 |
| 156 | 01:00:05;06 | 2 |   | 04 | 2.32 | 0.02 | 0.42 | 0.60 |   | REAL TIME | 0 |
| 157 | 01:00:05;07 | 2 |   | 04 | 2.36 | 0.17 | 0.17 | 0.60 |   | REAL TIME | 0 |
| 158 | 01:00:05;08 | 2 |   | 04 | 2.39 | 0.32 | 0.18 | 0.60 |   | REAL TIME | 0 |
| 159 | 01:00:05;09 | 2 |   | 04 | 2.42 | 0.29 | 0.54 | 0.60 |   | REAL TIME | 0 |
| 160 | 01:00:05;10 | 2 |   | 04 | 2.46 | 0.11 | 0.79 | 0.79 |   | REAL TIME | 0 |
| 161 | 01:00:05;11 | 2 |   | 04 | 2.49 | 0.11 | 0.85 | 0.86 |   | REAL TIME | 0 |
| 162 | 01:00:05;12 | 2 |   | 04 | 2.52 | 0.20 | 0.59 | 0.86 |   | REAL TIME | 0 |
| 163 | 01:00:05;13 | 2 |   | 04 | 2.56 | 0.12 | 0.15 | 0.86 |   | REAL TIME | 0 |
| 164 | 01:00:05;14 | 2 |   | 04 | 2.59 | 0.09 | 0.33 | 0.86 |   | REAL TIME | 0 |
| 165 | 01:00:05;15 | 2 |   | 04 | 2.62 | 0.26 | 0.65 | 0.86 |   | REAL TIME | 0 |
| 166 | 01:00:05;16 | 2 |   | 04 | 2.66 | 0.25 | 0.69 | 0.86 |   | REAL TIME | 0 |
| 167 | 01:00:05;17 | 2 |   | 04 | 2.69 | 0.10 | 0.47 | 0.86 |   | REAL TIME | 0 |
| 168 | 01:00:05;18 | 2 |   | 04 | 2.72 | 0.15 | 0.13 | 0.86 |   | REAL TIME | 0 |
| 169 | 01:00:05;19 | 2 |   | 04 | 2.76 | 0.34 | 0.17 | 0.86 |   | REAL TIME | 0 |
| 170 | 01:00:05;20 | 2 |   | 04 | 2.79 | 0.35 | 0.31 | 0.86 |   | REAL TIME | 0 |
| 171 | 01:00:05;21 | 2 |   | 04 | 2.82 | 0.14 | 0.27 | 0.86 |   | REAL TIME | 0 |
| 172 | 01:00:05;22 | 2 |   | 04 | 2.86 | 0.02 | 0.12 | 0.86 |   | REAL TIME | 0 |
| 173 | 01:00:05;23 | 2 |   | 04 | 2.89 | 0.14 | 0.04 | 0.86 |   | REAL TIME | 0 |
| 174 | 01:00:05;24 | 2 |   | 04 | 2.92 | 0.16 | 0.13 | 0.86 |   | REAL TIME | 0 |
| 175 | 01:00:05;25 | 2 |   | 04 | 2.96 | 0.09 | 0.15 | 0.86 |   | REAL TIME | 0 |
| 176 | 01:00:05;26 | 2 |   | 04 | 2.99 | 0.05 | 0.10 | 0.86 |   | REAL TIME | 0 |
| 177 | 01:00:05;27 | 2 |   | 04 | 3.02 | 0.02 | 0.01 | 0.86 |   | REAL TIME | 0 |
| 178 | 01:00:05;28 | 2 |   | 04 | 3.06 | 0.02 | 0.08 | 0.86 |   | REAL TIME | 0 |
| 179 | 01:00:05;29 | 2 |   | 04 | 3.09 | 0.13 | 0.12 | 0.86 |   | REAL TIME | 0 |
| 180 | 01:00:06;00 | 2 |   | 04 | 3.12 | 0.17 | 0.09 | 0.86 |   | REAL TIME | 0 |
| 181 | 01:00:06;01 | 2 |   | 04 | 3.16 | 0.07 | 0.01 | 0.86 |   | REAL TIME | 0 |
| 182 | 01:00:06;02 | 2 |   | 04 | 3.19 | 0.02 | 0.11 | 0.86 |   | REAL TIME | 0 |
| 183 | 01:00:06;03 | 2 |   | 04 | 3.22 | 0.15 | 0.17 | 0.86 |   | REAL TIME | 0 |
| 184 | 01:00:06;04 | 2 |   | 04 | 3.26 | 0.31 | 0.12 | 0.86 |   | REAL TIME | 0 |
| 185 | 01:00:06;05 | 2 |   | 04 | 3.29 | 0.31 | 0.05 | 0.86 |   | REAL TIME | 0 |
| 186 | 01:00:06;06 | 2 |   | 04 | 3.32 | 0.14 | 0.27 | 0.86 |   | REAL TIME | 0 |
| 187 | 01:00:06;07 | 2 |   | 04 | 3.36 | 0.03 | 0.43 | 0.86 |   | REAL TIME | 0 |
| 188 | 01:00:06;08 | 2 |   | 04 | 3.39 | 0.12 | 0.44 | 0.86 |   | REAL TIME | 0 |
| 189 | 01:00:06;09 | 2 |   | 04 | 3.42 | 0.22 | 0.29 | 0.86 |   | REAL TIME | 0 |
| 190 | 01:00:06;10 | 2 |   | 04 | 3.46 | 0.30 | 0.01 | 0.86 |   | REAL TIME | 0 |
| 191 | 01:00:06;11 | 2 |   | 04 | 3.49 | 0.20 | 0.35 | 0.86 |   | REAL TIME | 0 |
| 192 | 01:00:06;12 | 2 |   | 04 | 3.52 | 0.05 | 0.62 | 0.86 |   | REAL TIME | 0 |
| 193 | 01:00:06;13 | 2 |   | 04 | 3.56 | 0.03 | 0.71 | 0.86 |   | REAL TIME | 0 |
| 194 | 01:00:06;14 | 2 |   | 04 | 3.59 | 0.08 | 0.59 | 0.86 |   | REAL TIME | 0 |
| 195 | 01:00:06;15 | 2 |   | 04 | 3.62 | 0.12 | 0.28 | 0.86 |   | REAL TIME | 0 |
| 196 | 01:00:06;16 | 2 |   | 04 | 3.66 | 0.17 | 0.13 | 0.86 |   | REAL TIME | 0 |
| 197 | 01:00:06;17 | 2 |   | 04 | 3.69 | 0.21 | 0.52 | 0.86 |   | REAL TIME | 0 |
| 198 | 01:00:06;18 | 2 |   | 04 | 3.72 | 0.10 | 0.80 | 0.86 |   | REAL TIME | 0 |
| 199 | 01:00:06;19 | 2 |   | 04 | 3.76 | 0.19 | 0.85 | 0.87 |   | REAL TIME | 0 |
| 200 | 01:00:06;20 | 2 |   | 04 | 3.79 | 0.39 | 0.58 | 0.87 |   | REAL TIME | 0 |
| 201 | 01:00:06;21 | 2 |   | 04 | 3.82 | 0.39 | 0.06 | 0.87 |   | REAL TIME | 0 |
| 202 | 01:00:06;22 | 2 |   | 04 | 3.86 | 0.10 | 0.54 | 0.87 |   | REAL TIME | 0 |
| 203 | 01:00:06;23 | 2 |   | 04 | 3.89 | 0.20 | 0.95 | 0.95 |   | REAL TIME | 0 |
| 204 | 01:00:06;24 | 2 |   | 04 | 3.92 | 0.35 | 1.01 | 1.04 |   | REAL TIME | 1 |
| 205 | 01:00:06;25 | 2 |   | 04 | 3.96 | 0.23 | 0.68 | 1.04 |   | REAL TIME | 0 |
| 206 | 01:00:06;26 | 2 |   | 04 | 3.99 | 0.13 | 0.13 | 1.04 |   | REAL TIME | 0 |
| 207 | 01:00:06;27 | 2 |   | 04 | 4.02 | 0.15 | 0.46 | 1.04 |   | REAL TIME | 0 |
| 208 | 01:00:06;28 | 2 |   | 04 | 4.06 | 0.10 | 0.92 | 1.04 |   | REAL TIME | 0 |

… (1,921 more rows in the original file)
