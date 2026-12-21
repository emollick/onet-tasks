# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EM-40\_section\_4\_level\_calculation.pdf

[Open the file](inputs/EM-40_section_4_level_calculation.pdf) · PDF, 74 KB

```
--- page 1 of 2 ---
Split Rock Level & Flow, Inc.
EM-40 rev F, section 4
Page 1
Split Rock Level & Flow, Inc.
4   Level calculation
LT-40 Engineering Manual, document EM-40, revision F, March 2025. Applies to firmware 3.0 to 3.2.
4.1   Quantities
Symbol
Meaning
Unit
D
Distance from transducer face to liquid surface
m
H
Mounting height, transducer face to tank datum (entered at setup)
m
L
Liquid level above tank datum
m
t
Round-trip time to the surface, electronic delay removed
s
tp
Round-trip time to the reference pin, electronic delay removed (option -P)
s
d
Distance from transducer face to reference pin, 0.600 m nominal (option -P)
m
Tx
Temperature at the transducer face
K
TL
Liquid temperature from the product RTD (option -R)
K
K0
Sound speed constant for dry air, 20.05
m s-1 K-1/2
4.2   Calculation
The speed of sound is taken from the transducer temperature and applied to the whole path:
(4.1)
(4.2)
(4.3)
Temperatures are stored in kelvin as °C + 273.15. Arithmetic is 32-bit floating point with a hardware square
root. The calculation runs once per second.
4.3   Options
Option
Hardware
Use in firmware 3.2
None
Transducer with built-in thermistor
Equations 4.1 to 4.3
-R
Adds the product RTD
TL is displayed only. Distance as for no option
-P
Adds the reference pin, Invar bracket
tp is used as a self-test only. Distance as for no option
-RP
Both
As above

--- page 2 of 2 ---
Split Rock Level & Flow, Inc.
EM-40 rev F, section 4
Page 2
Split Rock Level & Flow, Inc.
4.4   Input uncertainties
Standard uncertainties (one standard deviation) of a production unit as installed. Treat as independent.
Input
Standard uncertainty
Tx
0.3 K
TL
0.3 K
t
1.0 µs
tp
1.0 µs
d
0.5 mm
K0 (dry air)
0.01 m s-1 K-1/2
4.5   Published specification
Distance accuracy, uniform air in the headspace: ± 6 mm or ± 0.25 % of distance, whichever is larger.
Range 0.6 to 9 m without pin, 0.9 to 9 m with pin. Operating temperature at the transducer -40 to +60 °C.
```

## LT40\_headspace\_results.xlsx

[Open the file](inputs/LT40_headspace_results.xlsx) · Excel workbook, 21 KB

**Sheet: Info**

| LT-40 headspace tests, reduced results |   |
|---|---|
| Job | RD-2631 |
| Tested by | Hassan Porter |
| Tests run | 14 Sep to 23 Oct 2026, test column TC-2 |
| Goes with | Notebook RD-2631, pages 1 to 3 |
| Constants used |   |
| K0, m s^-1 K^-1/2 | 20.05 |
| Pin distance d, m | 0.6 |
| Columns |   |
| D ref | Distance, transducer face to surface, from the magnetostrictive float gauge (within 1 mm) |
| Tx | Transducer thermistor, deg C |
| TL | Product RTD, deg C |
| t | Round-trip time to the surface, ms, mean of 200 pings, electronic delay already removed |
| tp | Round-trip time to the reference pin, ms, same treatment |
| CO2 | Volume fraction, mean of top and bottom sample ports |
| D stock | Distance as firmware 3.2 computes it: half of K0 x root(Tx in kelvin) x t |
| D pin | Distance from scaling by the pin echo: d x t / tp |
| Errors | Computed distance minus D ref, mm. Positive = distance reads long = level reads low |

**Sheet: A uniform**

| Series A: uniform temperature, dry air |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | D ref (m) | Tx (°C) | TL (°C) | CO2 | t (ms) | tp (ms) | D stock (m) | D pin (m) | Stock error (mm) | Pin error (mm) | Note |
| A-01 | 2026-09-14 | 1.002 | 19.6 | 19.8 | 0 | 5.8411 | 3.4974 | 1.0019 | 1.0021 | -0.0929 | 0.0758 |   |
| A-02 | 2026-09-14 | 2.001 | 19.6 | 19.8 | 0 | 11.6587 | 3.4969 | 1.9998 | 2.0004 | -1.2166 | -0.5939 |   |
| A-03 | 2026-09-14 | 3 | 19.9 | 19.9 | 0 | 17.4762 | 3.4959 | 2.9992 | 2.9994 | -0.8219 | -0.5664 |   |
| A-04 | 2026-09-14 | 4.003 | 19.8 | 19.8 | 0 | 23.3245 | 3.4969 | 4.0022 | 4.002 | -0.849 | -0.9696 |   |
| A-05 | 2026-09-14 | 4.601 | 19.7 | 19.9 | 0 | 26.8146 | 3.497 | 4.6002 | 4.6007 | -0.783 | -0.2679 |   |
| A-06 | 2026-09-15 | 4.002 | 12.3 | 12.4 | 0 | 23.6235 | 3.5421 | 4.0012 | 4.0016 | -0.7688 | -0.3908 | Bay doors open overnight, column cold-soaked |
| A-07 | 2026-09-16 | 4.001 | 29.2 | 29.3 | 0 | 22.9526 | 3.4418 | 4.001 | 4.0013 | 0.0249 | 0.2668 | Bay heaters on, column and water warmed together |

**Sheet: B warm roof**

| Series B: roof plate warmer than liquid, dry air |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | D ref (m) | Tx (°C) | TL (°C) | CO2 | t (ms) | tp (ms) | D stock (m) | D pin (m) | Stock error (mm) | Pin error (mm) | Note |
| B-01 | 2026-09-17 | 4.001 | 23.7 | 18.6 | 0 | 23.2628 | 3.4759 | 4.018 | 4.0156 | 17.0459 | 14.5586 |   |
| B-02 | 2026-09-18 | 4 | 28.2 | 18.2 | 0 | 23.1723 | 3.4523 | 4.0326 | 4.0273 | 32.6369 | 27.2804 |   |
| B-03 | 2026-09-21 | 4.002 | 33.5 | 18.5 | 0 | 23.0887 | 3.4241 | 4.0533 | 4.0458 | 51.2682 | 43.7989 |   |
| B-04 | 2026-09-22 | 4.001 | 38 | 18.5 | 0 | 22.9907 | 3.4006 | 4.0656 | 4.0565 | 64.5703 | 55.4665 |   |
| B-05 | 2026-09-23 | 3.999 | 43.3 | 18.6 | 0 | 22.8834 | 3.374 | 4.0809 | 4.0694 | 81.9144 | 70.3657 |   |
| B-06 | 2026-09-24 | 4 | 48.7 | 18.6 | 0 | 22.7844 | 3.3477 | 4.0978 | 4.0836 | 97.7809 | 83.5917 |   |
| B-07 | 2026-09-28 | 1.001 | 42.8 | 18.4 | 0 | 5.7306 | 3.4069 | 1.0212 | 1.0092 | 20.1597 | 8.2342 |   |
| B-08 | 2026-09-29 | 2 | 42.3 | 18.4 | 0 | 11.456 | 3.3892 | 2.0398 | 2.0281 | 39.7768 | 28.0892 | String sensor 6 failed this morning |
| B-09 | 2026-09-30 | 3.001 |   |   | 0 |   |   |   |   |   |   | VOID. Top hatch found open, profile not settled. Repeated as B-09R |
| B-09R | 2026-10-01 | 3.002 | 42.4 | 18.2 | 0 | 17.1904 | 3.3817 | 3.0613 | 3.05 | 59.2899 | 48.0163 | Repeat of B-09 |
| B-10 | 2026-10-02 | 4.6 | 42.7 | 18.6 | 0 | 26.335 | 3.3766 | 4.692 | 4.6796 | 92.0015 | 79.5593 |   |

**Sheet: C cold roof**

| Series C: roof plate colder than liquid, dry air |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | D ref (m) | Tx (°C) | TL (°C) | CO2 | t (ms) | tp (ms) | D stock (m) | D pin (m) | Stock error (mm) | Pin error (mm) | Note |
| C-01 | 2026-10-13 | 4.001 | 14.6 | 18.3 | 0 | 23.4529 | 3.5182 | 3.9883 | 3.9997 | -12.6928 | -1.3013 |   |
| C-02 | 2026-10-13 | 4.001 | 11 | 18.2 | 0 | 23.5272 | 3.5301 | 3.9758 | 3.9988 | -25.1641 | -2.1558 |   |
| C-03 | 2026-10-14 | 4 | 7.8 | 18.1 | 0 | 23.5889 | 3.54 | 3.9638 | 3.9981 | -36.247 | -1.8814 |   |
| C-04 | 2026-10-14 | 4 | 4.3 | 18.1 | 0 | 23.6581 | 3.5509 | 3.9505 | 3.9975 | -49.4587 | -2.4613 | Coil at lowest setting |
| C-05 | 2026-10-15 | 2.002 | 6.4 | 17.9 | 0 | 11.8215 | 3.5457 | 1.9815 | 2.0004 | -20.5336 | -1.577 |   |
| C-06 | 2026-10-15 | 4.602 | 6.4 | 18.3 | 0 | 27.17 | 3.5434 | 4.5541 | 4.6007 | -47.8874 | -1.334 |   |

**Sheet: D CO2**

| Series D: uniform temperature, CO2 added, fan on |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | D ref (m) | Tx (°C) | TL (°C) | CO2 | t (ms) | tp (ms) | D stock (m) | D pin (m) | Stock error (mm) | Pin error (mm) | Note |
| D-01 | 2026-10-19 | 4.001 | 19.4 | 19.4 | 0.01 | 23.4091 | 3.5093 | 4.0139 | 4.0024 | 12.924 | 1.3537 | Fan on |
| D-02 | 2026-10-19 | 4.001 | 19.5 | 19.5 | 0.021 | 23.4794 | 3.5215 | 4.0267 | 4.0005 | 25.6663 | -0.5343 | Fan on |
| D-03 | 2026-10-20 | 4 | 19.7 | 19.7 | 0.035 | 23.5689 | 3.5356 | 4.0434 | 3.9997 | 43.3963 | -0.2998 | Fan on |
| D-04 | 2026-10-20 | 2.001 | 19.8 | 19.8 | 0.05 | 11.8427 | 3.5507 | 2.032 | 2.0012 | 31.0382 | 0.1885 | Fan on |
| D-05 | 2026-10-20 | 4.002 | 19.6 | 20 | 0.05 | 23.6892 | 3.5519 | 4.0633 | 4.0017 | 61.3406 | -0.3333 | Fan on |

**Sheet: E warm roof + CO2**

| Series E: roof plate warmer than liquid, CO2 added |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | D ref (m) | Tx (°C) | TL (°C) | CO2 | t (ms) | tp (ms) | D stock (m) | D pin (m) | Stock error (mm) | Pin error (mm) | Note |
| E-01 | 2026-10-22 | 4.001 | 33.3 | 18.4 | 0.03 | 23.3034 | 3.4573 | 4.0896 | 4.0442 | 88.625 | 43.2079 | Fan off before heating; CO2 2.9 % at top, 3.1 % at bottom |
| E-02 | 2026-10-23 | 3.999 | 43 | 18.5 | 0.03 | 23.0915 | 3.407 | 4.1161 | 4.0666 | 117.073 | 67.5982 | Fan off before heating; CO2 2.9 % at top, 3.1 % at bottom |

**Sheet: Profiles**

| Thermistor string readings, deg C (blank = sensor under the surface) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | D ref (m) | #1<br>0.05 m | #2<br>0.10 m | #3<br>0.30 m | #4<br>0.60 m | #5<br>1.00 m | #6<br>1.50 m | #7<br>2.00 m | #8<br>2.50 m | #9<br>3.00 m | #10<br>3.50 m | #11<br>4.00 m | #12<br>4.50 m |
| B-01 | 4.001 | 23.6 | 23.4 | 23.4 | 23 | 22.5 | 21.6 | 21.1 | 20.5 | 19.9 | 19.2 |   |   |
| B-02 | 4 | 28 | 28 | 27.6 | 26.8 | 25.7 | 24.7 | 23.4 | 22.1 | 20.8 | 19.4 |   |   |
| B-03 | 4.002 | 33.3 | 33.1 | 32.3 | 31.4 | 29.7 | 28 | 25.9 | 24 | 22.2 | 20.4 |   |   |
| B-04 | 4.001 | 37.6 | 37.6 | 36.3 | 35 | 33.1 | 30.6 | 28.2 | 25.6 | 23.3 | 21 |   |   |
| B-05 | 3.999 | 42.9 | 42.8 | 41.4 | 39.4 | 37 | 33.8 | 30.8 | 27.8 | 24.6 | 21.5 |   |   |
| B-06 | 4 | 48.3 | 47.9 | 46.4 | 44.2 | 41.3 | 37.6 | 33.8 | 30.1 | 26.2 | 22.4 |   |   |
| B-07 | 1.001 | 41.6 | 40.2 | 35.5 | 28.3 |   |   |   |   |   |   |   |   |
| B-08 | 2 | 41.8 | 41.2 | 38.8 | 35.2 | 30.5 | fault |   |   |   |   |   |   |
| B-09R | 3.002 | 42 | 41.8 | 40 | 37.8 | 34.4 | fault | 26.4 | 22.4 |   |   |   |   |
| B-10 | 4.6 | 42.4 | 42.1 | 41.1 | 39.4 | 37.3 | fault | 32.1 | 29.5 | 26.7 | 24.3 | 21.7 | 19.1 |
| C-01 | 4.001 | 15.8 | 16.2 | 16.4 | 16.3 | 16.3 | fault | 16.4 | 16.4 | 16.3 | 16.3 |   |   |
| C-02 | 4.001 | 13.8 | 14.3 | 14.6 | 14.4 | 14.5 | fault | 14.5 | 14.5 | 14.8 | 14.8 |   |   |
| C-03 | 4 | 11.6 | 12.8 | 12.8 | 13 | 12.9 | fault | 13.1 | 12.9 | 12.9 | 13.1 |   |   |
| C-04 | 4 | 9.6 | 11 | 11.3 | 11.4 | 11.4 | fault | 11.3 | 11.3 | 11.5 | 11.4 |   |   |
| C-05 | 2.002 | 10.6 | 11.7 | 12 | 11.9 | 11.9 | fault |   |   |   |   |   |   |
| C-06 | 4.602 | 11 | 12 | 12.5 | 12.3 | 12.5 | fault | 12.3 | 12.5 | 12.3 | 12.4 | 12.4 | 12.9 |
| E-01 | 4.001 | 33.1 | 32.9 | 32.2 | 31.1 | 29.7 | fault | 25.7 | 24 | 22 | 20.2 |   |   |
| E-02 | 3.999 | 42.6 | 42.4 | 41.2 | 39.3 | 37.1 | fault | 30.9 | 27.9 | 24.7 | 21.8 |   |   |
| Depths are measured down from the transducer face. Sensor #6 failed 29 Sep 2026 and was not replaced. |   |   |   |   |   |   |   |   |   |   |   |   |   |

## RD-2631\_notebook\_headspace\_tests.pdf

[Open the file](inputs/RD-2631_notebook_headspace_tests.pdf) · PDF, 178 KB

```
--- page 1 of 3 ---
Laboratory notebook RD-2631
LT-40 headspace temperature tests
Page 1
Split Rock Level & Flow, Inc.
LT-40 headspace temperature tests
Job RD-2631  |  Hassan Porter  |  Test column TC-2, high bay  |  14 September to 23 October 2026
Why we ran this
Field reports on outdoor tanks: the LT-40 level drops by a few centimeters on sunny afternoons and comes
back overnight, with no product moved. On clear cold nights some sites see the level creep the other way.
The transducer sits at the roof and measures temperature only there. I wanted to see the effect under
control, find out what it depends on, and see whether the reference pin or the product RTD fixes it.
Setup
Vertical column, 0.9 m inside diameter, 16 ft (4.9 m)
tall. Water level set by pump. Standard LT-40 at the
top center, 40 kHz, firmware 3.2, with both the
product RTD (-R) and the reference pin (-P) fitted.
The oil film keeps water vapor out of the headspace.
The column was purged with dry air before every run;
dew point below -20 °C, so treat the gas as dry air in
series A, B and C.
True distance is from the magnetostrictive float
gauge, good to 1 mm. Pin distance was measured on
the bench, 0.6000 m within 0.2 mm.
Times are means of 200 pings with the electronic
delay already taken off. Station pressure was 95 to 97
kPa throughout; I saw no effect from it.
All errors below are computed distance minus true distance. Positive means the distance reads long, so
the tank level reads low. Full numbers are in LT40_headspace_results.xlsx.
Runs
Series
Runs
What was set
Varied
A
7
Roof, air and liquid all at one temperature.
Dry air
Distance 1.0 to 4.6 m, temperature 12 to
29 °C
B
10 + 1 void
Roof plate heated. Dry air
Roof 5 to 30 K above liquid; distance 1.0
to 4.6 m
C
6
Roof plate chilled. Dry air
Roof 4 to 14 K below liquid; distance 2.0
to 4.6 m
D
5
Uniform temperature, CO2 bled in, fan on
CO2 1 to 5 % by volume
E
2
Roof plate heated and CO2 at 3 %
Roof 15 and 25 K above liquid

--- page 2 of 3 ---
Laboratory notebook RD-2631
LT-40 headspace temperature tests
Page 2
Split Rock Level & Flow, Inc.
Series A. Uniform column (14 to 16 September)
Stock reading is right to about 1 mm at every distance and at all three temperatures. Time is proportional
to distance; no leftover offset. Backing the constant out of the seven runs gives 20.054 with a scatter of
0.004, against 20.05 in the firmware.
Series B. Warm roof (17 September to 2 October)
It takes 5 to 6 hours for the column to settle after the plate is heated. Once it has, the air temperature falls
in a straight line from the transducer face to the liquid surface. The largest departure from a straight line on
any run was about 0.3 K. The top of the line is at the transducer thermistor reading and the bottom is at the
product RTD reading, both within 0.2 K.
What the stock reading does:
•
It reads long on every run.
•
At 4.00 m the error grows in step with the roof-to-liquid difference: 3.30 mm per kelvin (± 0.05) up to 30
K, where it is 98 mm.
•
With the roof 24 K above the liquid, the error grows in step with distance: 19.9 mm per meter (± 0.2),
and it goes to zero at zero distance.
What pin scaling does: less than I hoped. It still reads long. At 4.00 m it leaves 2.82 mm per kelvin (± 0.05),
so it removes only about 15 % of the error. At 24 K the leftover is again about 20 mm per meter, but
counted from the pin, not from the transducer: it would go to zero for a surface right at the pin and grows
from there.
B-09 is void. I found the top hatch open and the profile had not settled. Repeated next day as B-09R.
String sensor 6 (1.50 m) died on 29 September; the other eleven are fine.
String readings, two warm-roof runs (B) and two cold-roof runs (C), surface at 4.00 m.

--- page 3 of 3 ---
Laboratory notebook RD-2631
LT-40 headspace temperature tests
Page 3
Split Rock Level & Flow, Inc.
Series C. Cold roof (13 to 15 October)
Completely different column. Settles in about half an hour and stays stirred: cold air drops off the roof and
the headspace turns over by itself. From about 0.15 m below the transducer to about 0.15 m above the
liquid the temperature is the same everywhere, within 0.2 K, and it sits midway between the transducer
and liquid readings, also within 0.2 K or so. All of the change happens in the two thin layers.
The stock reading is now short. At 4.00 m the error is 3.5 mm per kelvin (± 0.1), so much the same size as
with a warm roof but the other way. It is in step with distance as before. I did not expect the size to match,
given how different the two profiles look.
Pin scaling nearly cures it here: the leftover was 1 to 3 mm short on all six runs, whatever the distance. I
put that down to the cold layer, which the pin path sees as a larger share of its length than the full path
does.
Series D. Different gas (19 and 20 October)
Stand-in for tanks where the headspace is not air. CO2 is heavier than air, so sound is slower. Fan on to
keep the gas mixed, temperature uniform. Stock reading is long by 0.31 % of distance for each 1 % of CO2
by volume (± 0.01), up to 5 %. It is the same fraction at 2 m as at 4 m. Pin scaling removes it completely, to
within 1.5 mm. The product RTD is no help, as the temperature is already uniform.
Series E. Both at once (22 and 23 October)
Mixed the gas with the fan, turned the fan off, then heated the plate and let it settle as in series B. CO2
stayed even: 2.9 % at the top port, 3.1 % at the bottom. Same straight-line profile as B.
Stock reading is long by 89 mm at 15 K and 117 mm at 25 K, both at 4.00 m. That is the series B error and
the series D error added together, near enough. Pin scaling takes out the gas part and leaves the same
temperature part as in series B.
Things I did not cover
Distances over 4.6 m. Roof more than 30 K above or 14 K below the liquid. A headspace where the gas
itself is layered. Sun moving on and off the roof, so the column is never settled. Agitated tanks and foam.
I have kept this to what I set and what I saw. The equations I will leave to Luz.
H. Porter, 30 October 2026. Read by A. Ward, 2 November 2026.
```

## TN\_template.docx

[Open the file](inputs/TN_template.docx) · Word document, 38 KB

| **Note no.**     | TN-26-\_\_ | **Job no.**  |     |
|------------------|------------|--------------|-----|
| **Author**       |            | **Date**     |     |
| **Distribution** |            | **Approved** |     |

#### 1 Purpose

*\[Two or three sentences. Who uses this note and for what.\]*

#### 2 Symbols and sign conventions

*\[Every symbol, its meaning and its SI unit. Keep the symbols of the product manual where they exist.\]*

| **Symbol** | **Meaning** | **Unit** |
|------------|-------------|----------|
|            |             |          |
|            |             |          |

#### 3 Observations

*\[What was observed, with run numbers. Short. Point to the notebook for detail.\]*

#### 4 Mathematical description

*\[Assumptions first, then the equations in order. Equations are typed with the Word equation editor, set on their own line and numbered (1), (2) and so on.\]*

#### 5 Conclusions

*\[The results a reader would take away and use, each with its range of validity and its uncertainty. Quote expanded uncertainty, coverage factor 2.\]*

#### 6 Check values

*\[Inputs and results with enough figures for someone to test their own code.\]*

#### Revision history

| **Rev** | **Date** | **Change**  | **By** |
|---------|----------|-------------|--------|
| A       |          | First issue |        |
