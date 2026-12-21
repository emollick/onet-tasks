# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SW-2270\_cooling\_chart.xlsx

[Open the file](output/SW-2270_cooling_chart.xlsx) · Excel workbook, 12 KB

**Sheet: Cooling chart**

| SW-2270 brake cooling chart |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One stop on a cold brake, aircraft parked, new carbon, still air. Brake energy is for one brake, not the whole aircraft. Times start when the brakes are applied, not at the gate. No operating margin is included. |   |   |   |   |   |   |   |   |
| Minutes until the heat pack is at or below 250 °C |   |   |   |   |   |   |   |   |
| Minutes from brake application, rounded up. 250 °C is the dispatch limit. Column headings are outside temperature. |   |   |   |   |   |   |   |   |
| Brake energy | Fan off |   |   |   | Fan on from 5 minutes |   |   |   |
|   | 0 | 15 | 30 | 40 | 0 | 15 | 30 | 40 |
| 10 | 20 | 22 | 26 | 28 | 12 | 14 | 15 | 16 |
| 14 | 40 | 44 | 47 | 50 | 22 | 23 | 25 | 26 |
| 18 | 57 | 60 | 64 | 67 | 29 | 31 | 33 | 34 |
| 22 | 70 | 74 | 78 | 81 | 35 | 37 | 39 | 40 |
| 26 | 81 | 85 | 89 | 92 | 40 | 42 | 44 | 45 |
| 30 | 91 | 95 | 99 | 102 | 44 | 46 | 48 | 49 |
| Peak wheel temperature, °C |   |   |   |   |   |   |   |   |
| Highest temperature at the fuse plug boss while the aircraft stays parked. Wheel caution is 150 °C. |   |   |   |   |   |   |   |   |
| Brake energy | Fan off |   |   |   | Fan on from 5 minutes |   |   |   |
|   | 0 | 15 | 30 | 40 | 0 | 15 | 30 | 40 |
| 10 | 42 | 56 | 70 | 80 | 22 | 37 | 52 | 62 |
| 14 | 58 | 72 | 86 | 95 | 32 | 47 | 62 | 72 |
| 18 | 75 | 89 | 102 | 111 | 43 | 57 | 72 | 82 |
| 22 | 92 | 105 | 119 | 128 | 54 | 69 | 84 | 94 |
| 26 | 110 | 123 | 136 | 145 | 67 | 81 | 96 | 106 |
| 30 | 128 | 140 | 153 | 162 | 80 | 95 | 110 | 120 |
| ▲ | Wheel reaches or passes the 150 °C caution. Fuse plugs release at 177 °C nominal. |   |   |   |   |   |   |   |
| Gray | Outside the tested range, so calculated only. The two ▲ cases are also hotter than any test. |   |   |   |   |   |   |   |
| Between values | Use the next higher energy and the next higher outside temperature. Do not read beyond 30 MJ or 40 °C. |   |   |   |   |   |   |   |

**Sheet: Before you use it**

| Before you use the chart on an airline page |   |
|---|---|
| Margin | None is included. The chart is the nominal answer. In the three check runs the model was within 1.5 minutes and 2 °C of peak wheel temperature, always on the long or hot side or level. That covers the test cell, not wind, wear or an uncertain brake energy. |
| When the clock starts | At brake application on landing. If dispatchers will count from arrival at the gate, taxi-in time has already used up some of the minutes. |
| Which energy | Energy into one SW-2270 brake, in megajoules. The aircraft has four main wheels, and they may not share the stop equally. Use the brake that takes the most energy. |
| Cold brake only | Every case starts with the brake at outside temperature. A brake still warm from the last landing takes longer. In test R12 a 14 MJ stop, 45 minutes after an 18 MJ stop, took 67 minutes to reach 250 °C. From cold it would take about 46. Do not use the chart for a quick second stop; the model can … |
| Fan on | The fan starts 5 minutes after brake application and runs until the end. A later start or an early stop takes longer than the chart shows. |
| Wheel peaks late | In every case up to 18 MJ, and some at 22 MJ, the wheel is still warming when the heat pack reaches 250 °C. The wheel table gives the later peak. The “All 48 cases” sheet shows when it comes. |
| Wheel caution | Two cases reach 150 °C: 30 MJ with the fan off at 30 °C (153 °C) and at 40 °C (162 °C). The nearest below are 26 MJ at 40 °C (145 °C) and 30 MJ at 15 °C (140 °C), both fan off. With the fan on the highest is 120 °C. |
| New carbon only | The chart is for a new 29.4 kg heat pack. A worn pack is lighter, gets hotter and heats the wheel more. Ask for a worn-brake chart before applying this to worn brakes. |
| Outside the tested range | Tests covered 20 to 40 °C; 10 to 30 MJ with the fan off; 14 to 30 MJ with the fan on; and wheels up to 147 °C. 28 of the 48 cases fall outside: all 24 at 0 and 15 °C, 10 MJ with the fan on at 30 and 40 °C, and 30 MJ with the fan off at 30 and 40 °C. The “All 48 cases” sheet gives the reason for … |
| Source | Calculated with sw2270\_thermal.py as MS-014 rev D section 5 asks: one 25 s stop, pack and wheel starting at outside temperature. Limits are from EDS-2270-07 rev B. The method is in SW-2270\_model\_note.docx. |

**Sheet: All 48 cases**

| Case | Brake energy, MJ | Outside temperature, °C | Fan | Minutes to 250 °C or below | Peak wheel temperature, °C | Wheel peaks at, minutes | At or above 150 °C wheel caution | In tested range | Why not |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 0 | Off | 20 | 42 | 89 | No | No | Colder than any test (coldest 20 °C) |
| 2 | 14 | 0 | Off | 40 | 58 | 85 | No | No | Colder than any test (coldest 20 °C) |
| 3 | 18 | 0 | Off | 57 | 75 | 81 | No | No | Colder than any test (coldest 20 °C) |
| 4 | 22 | 0 | Off | 70 | 92 | 76 | No | No | Colder than any test (coldest 20 °C) |
| 5 | 26 | 0 | Off | 81 | 110 | 71 | No | No | Colder than any test (coldest 20 °C) |
| 6 | 30 | 0 | Off | 91 | 128 | 66 | No | No | Colder than any test (coldest 20 °C) |
| 7 | 10 | 15 | Off | 22 | 56 | 87 | No | No | Colder than any test (coldest 20 °C) |
| 8 | 14 | 15 | Off | 44 | 72 | 83 | No | No | Colder than any test (coldest 20 °C) |
| 9 | 18 | 15 | Off | 60 | 89 | 78 | No | No | Colder than any test (coldest 20 °C) |
| 10 | 22 | 15 | Off | 74 | 105 | 73 | No | No | Colder than any test (coldest 20 °C) |
| 11 | 26 | 15 | Off | 85 | 123 | 68 | No | No | Colder than any test (coldest 20 °C) |
| 12 | 30 | 15 | Off | 95 | 140 | 63 | No | No | Colder than any test (coldest 20 °C) |
| 13 | 10 | 30 | Off | 26 | 70 | 84 | No | Yes |   |
| 14 | 14 | 30 | Off | 47 | 86 | 80 | No | Yes |   |
| 15 | 18 | 30 | Off | 64 | 102 | 76 | No | Yes |   |
| 16 | 22 | 30 | Off | 78 | 119 | 71 | No | Yes |   |
| 17 | 26 | 30 | Off | 89 | 136 | 66 | No | Yes |   |
| 18 | 30 | 30 | Off | 99 | 153 | 61 | ▲ Yes | No | Wheel hotter than any test (147 °C) |
| 19 | 10 | 40 | Off | 28 | 80 | 83 | No | Yes |   |
| 20 | 14 | 40 | Off | 50 | 95 | 79 | No | Yes |   |
| 21 | 18 | 40 | Off | 67 | 111 | 74 | No | Yes |   |
| 22 | 22 | 40 | Off | 81 | 128 | 69 | No | Yes |   |
| 23 | 26 | 40 | Off | 92 | 145 | 64 | No | Yes |   |
| 24 | 30 | 40 | Off | 102 | 162 | 60 | ▲ Yes | No | Wheel hotter than any test (147 °C) |
| 25 | 10 | 0 | On | 12 | 22 | 41 | No | No | Colder than any test (coldest 20 °C); Below lowest fan-on test (14.07 MJ) |
| 26 | 14 | 0 | On | 22 | 32 | 41 | No | No | Colder than any test (coldest 20 °C) |
| 27 | 18 | 0 | On | 29 | 43 | 40 | No | No | Colder than any test (coldest 20 °C) |
| 28 | 22 | 0 | On | 35 | 54 | 39 | No | No | Colder than any test (coldest 20 °C) |
| 29 | 26 | 0 | On | 40 | 67 | 37 | No | No | Colder than any test (coldest 20 °C) |
| 30 | 30 | 0 | On | 44 | 80 | 36 | No | No | Colder than any test (coldest 20 °C) |
| 31 | 10 | 15 | On | 14 | 37 | 41 | No | No | Colder than any test (coldest 20 °C); Below lowest fan-on test (14.07 MJ) |
| 32 | 14 | 15 | On | 23 | 47 | 41 | No | No | Colder than any test (coldest 20 °C) |
| 33 | 18 | 15 | On | 31 | 57 | 40 | No | No | Colder than any test (coldest 20 °C) |
| 34 | 22 | 15 | On | 37 | 69 | 38 | No | No | Colder than any test (coldest 20 °C) |
| 35 | 26 | 15 | On | 42 | 81 | 37 | No | No | Colder than any test (coldest 20 °C) |
| 36 | 30 | 15 | On | 46 | 95 | 35 | No | No | Colder than any test (coldest 20 °C) |
| 37 | 10 | 30 | On | 15 | 52 | 41 | No | No | Below lowest fan-on test (14.07 MJ) |
| 38 | 14 | 30 | On | 25 | 62 | 40 | No | Yes |   |
| 39 | 18 | 30 | On | 33 | 72 | 39 | No | Yes |   |
| 40 | 22 | 30 | On | 39 | 84 | 38 | No | Yes |   |
| 41 | 26 | 30 | On | 44 | 96 | 36 | No | Yes |   |
| 42 | 30 | 30 | On | 48 | 110 | 35 | No | Yes |   |
| 43 | 10 | 40 | On | 16 | 62 | 40 | No | No | Below lowest fan-on test (14.07 MJ) |
| 44 | 14 | 40 | On | 26 | 72 | 40 | No | Yes |   |
| 45 | 18 | 40 | On | 34 | 82 | 39 | No | Yes |   |
| 46 | 22 | 40 | On | 40 | 94 | 37 | No | Yes |   |
| 47 | 26 | 40 | On | 45 | 106 | 36 | No | Yes |   |
| 48 | 30 | 40 | On | 49 | 120 | 34 | No | Yes |   |

## SW-2270\_model\_note.docx

[Open the file](output/SW-2270_model_note.docx) · Word document, 681 KB

Stillwater Wheel & Brake, Dayton \| June 2026 \| For sw2270_thermal.py under MS-014 rev D

#### 1. Result

The model gives heat pack and wheel temperature for one stop or several, with the fan on or off. All three held-out runs pass all four MS-014 limits (Table 1). It was fitted to the nine calibration runs only, and its form was chosen before the held-out runs were scored.

**Table 1.** Held-out runs against the MS-014 limits. Errors are model minus test.

| **Run**        | **Pack RMS, °C** | **Wheel RMS, °C** | **Peak wheel, °C model / test** | **Peak error, °C** | **Minutes to 250 °C model / test** | **Time error, min** | **Result** |
|----------------|------------------|-------------------|---------------------------------|--------------------|------------------------------------|---------------------|------------|
| MS-014 limit   | 8                | 3                 |                                 | ±4                 |                                    | ±4                  |            |
| R04, fan on    | 5.3              | 1.9               | 82.8 / 82.0                     | +0.8               | 37.6 / 36.6                        | +1.1                | Pass       |
| R09, fan off   | 1.1              | 0.6               | 111.8 / 111.8                   | 0.0                | 75.4 / 75.3                        | +0.1                | Pass       |
| R12, two stops | 3.1              | 1.8               | 120.1 / 118.2                   | +1.9               | 68.5 / 67.1                        | +1.4                | Pass       |

Time to 250 °C runs from the last brake application. The test time comes from a quadratic through the readings within 5 minutes of the crossing. The test peak is the highest single reading. The first 120 s after each brake application are left out, and outside temperature is the mean logged cell temperature of the run. With the run-sheet starting temperature instead, the three runs still pass.

#### 2. The model

(picture: The three bodies and the heat flows between them. The chassis temperature is an internal state, not an output.)

**Figure 1.** The three bodies and the heat flows between them. The chassis temperature is an internal state, not an output.

With *T* in °C, Θ = *T* + 273.15 in K, *T_(o)* the outside temperature and *s* = 1 while the fan runs, otherwise 0:

> (picture: Equation 1: m_p\\c_p(T_p)\\\frac{dT_p}{dt}=P(t)-q\_{pw}-q\_{pa}-q\_{pc}) (1)
>
> (picture: Equation 2: C_w\\\frac{dT_w}{dt}=q\_{pw}-q\_{wa}\\,\qquad C_c\\\frac{dT_c}{dt}=q\_{pc}-q\_{ca}) (2)
>
> (picture: Equation 3: P(t)=\frac{2E}{d}\left(1-\frac{t-t_0}{d}\right)\quad\text{for}\\ t_0\le t\le t_0+d,\\ \text{otherwise }0) (3)
>
> (picture: Equation 4: q\_{pw}=G\_{pw}(T_p-T_w)+\sigma A\_{pw}(\Theta_p^4-\Theta_w^4)) (4)
>
> (picture: Equation 5: q\_{pa}=(G\_{pa}+sF\_{pa})(T_p-T_o)+\sigma A\_{pa}(\Theta_p^4-\Theta_o^4)) (5)
>
> ![Equation 6: q\_{wa}=A_w\left\[h_n(T_w-T_o)\left\|T_w-T_o\right\|^{1/4}+\varepsilon\sigma(\Theta_w^4-\Theta_o^4)\right\]+sF\_{wa}(T_w-T_o)](media/image7.png) (6)
>
> (picture: Equation 7: q\_{pc}=G\_{pc}(T_p-T_c)\\,\qquad q\_{ca}=(G\_{ca}+sF\_{ca})(T_c-T_o)) (7)

**Starting values.** *T_(p)* and *T_(w)* start from the caller’s values and *T_(c)*(0) = *T_(w)*(0) + 0.25 \[*T_(p)*(0) − *T_(w)*(0)\]. The 0.25 is typical of where the fitted chassis sits between wheel and pack 30 to 90 minutes into a cooldown.

**Fixed inputs** (EDS-2270-07 rev B). *m_(p)* = 29.4 kg, new carbon. *C_(w)* = 47.6 kg × 900 J/kg·K = 42.8 kJ/K. *C_(c)* = 11.8 × 480 + 9.3 × 900 = 14.0 kJ/K. *c_(p)*(*T_(p)*) is the CX-41 table, linear between points and with the first segment extended below 25 °C. The data sheet stops at 1000 °C; the last segment is extended above that, which is an assumption. *σ* = 5.670 × 10⁻⁸ W/m²·K⁴.

**Assumptions**

- Each body has one temperature. The wheel halves agree within 4 °C after 10 minutes (TS-2270-02). The discs need about 120 s to even out, and the model does not describe that period.

- All brake energy goes into the carbon (run sheet). The calibration runs bear this out: pack heat content extrapolated back to brake application is 98 % to 101 % of the stated energy.

- The torque tube and piston housing act as one body, heated only by the pack.

- The outside of the wheel loses heat by natural convection and radiation from one fitted area *A_(w)*. The emissivity *ε* = 0.80 (painted aluminum) and *h_(n)* = 1.60 W/m²·K¹·²⁵ (textbook 1.32 divided by the fourth root of a 0.45 m diameter) are assumed, not measured.

- Air is still except for the fan, and the fan adds a constant conductance at each surface.

**Numerical method.** Pack heat content, not temperature, is the integrated state, so each stop puts in exactly its stated energy. Integration is fourth-order Runge–Kutta with steps of 20 s or less, restarted at every stop and fan event. Output times are read from a cubic through each step, so they never affect the result: 1 s, 120 s and random spacings agree to better than 0.001 °C. Cutting the step to 0.5 s moves results by less than 0.02 °C. A three-hour case takes about 5 ms.

#### 3. Why this form

Each candidate was fitted nine times, leaving out one calibration run each time and predicting it (Table 2). The held-out runs played no part.

**Table 2.** Error in predicting a calibration run left out of the fit. Columns 3 and 4 are RMS over the nine runs; the last two are the worst single run.

| **Form**                                                   | **Fitted values** | **Pack RMS, °C** | **Wheel RMS, °C** | **Time to 250 °C, min** | **Peak wheel, °C** |
|------------------------------------------------------------|-------------------|------------------|-------------------|-------------------------|--------------------|
| Two bodies, constant conductances                          | 5                 | 20.9             | 5.3               | 8.8                     | 8.0                |
| Two bodies, radiation from pack to wheel added             | 6                 | 15.5             | 4.1               | 5.7                     | 11.5               |
| Two bodies, full radiation and natural convection          | 7                 | 6.1              | 1.4               | 4.9                     | 2.1                |
| Three bodies, constant conductances                        | 8                 | 14.5             | 4.5               | 12.8                    | 6.8                |
| Three bodies, no fan effect on chassis                     | 9                 | 3.8              | 1.2               | 1.7                     | 1.9                |
| **Three bodies, as adopted**                               | **10**            | **3.5**          | **1.2**           | **1.5**                 | **2.0**            |
| Three bodies, separate wheel convection and radiation fits | 11                | 3.6              | 1.3               | 1.5                     | 2.2                |

Constant conductances fail because heat loss climbs much faster than temperature above about 300 °C; radiation from the pack fixes that. Two bodies still miss by up to 4.9 minutes: early on, the pack also heats about 14 kJ/K of torque tube and housing, which later holds the pack temperature up. The third body removes most of that error. Fitting wheel convection and radiation separately adds a parameter, predicts no better, and leaves the two unidentifiable.

The fan term on the chassis earns only a small gain. It is kept because the fan blows over those parts, and because it sets how warm they are at the next stop.

#### 4. Fitted parameters

The fit is least squares on 5,639 readings from R01–R03, R05–R08, R10 and R11. Pack residuals are divided by 2.0 °C and wheel residuals by 0.7 °C, about the size of the misfit in each. Blank wheel readings in R03 are skipped. R06 is used up to 3990 s. In R07 the pack temperature is thermocouple 1 alone from 1860 s, as MS-014 asks. Thermocouple 1 was reading 2.6 °C above the mean at that point; correcting for it moves no chart case by more than 0.3 min or 0.1 °C.

**Table 3.** Fitted parameters with 95 % intervals.

| **Parameter**                 | **Symbol** | **Name in module**  | **Value** | **95 % interval** | **Unit** |
|-------------------------------|------------|---------------------|-----------|-------------------|----------|
| Pack to wheel, conductance    | *G_(pw)*   | pack_wheel_cond     | 1.997     | 1.80 to 2.21      | W/K      |
| Pack to wheel, radiation area | *A_(pw)*   | pack_wheel_rad_area | 0.05190   | 0.0478 to 0.0563  | m²       |
| Pack to air, conductance      | *G_(pa)*   | pack_air_cond       | 2.857     | 2.61 to 3.12      | W/K      |
| Pack to air, added by fan     | *F_(pa)*   | pack_air_fan        | 9.438     | 8.78 to 10.14     | W/K      |
| Pack to air, radiation area   | *A_(pa)*   | pack_air_rad_area   | 0.04792   | 0.0391 to 0.0588  | m²       |
| Wheel outside area            | *A_(w)*    | wheel_area          | 0.4209    | 0.4000 to 0.4428  | m²       |
| Wheel to air, added by fan    | *F_(wa)*   | wheel_air_fan       | 4.947     | 4.37 to 5.60      | W/K      |
| Pack to chassis               | *G_(pc)*   | pack_chassis_cond   | 2.338     | 1.76 to 3.10      | W/K      |
| Chassis to air                | *G_(ca)*   | chassis_air_cond    | 1.505     | 0.85 to 2.65      | W/K      |
| Chassis to air, added by fan  | *F_(ca)*   | chassis_air_fan     | 3.529     | 0.94 to 13.22     | W/K      |

**Intervals.** Neighboring residuals in a run are strongly correlated (lag-one correlation typically 0.9), so the run, not the reading, is the independent unit. The intervals come from a delete-one-run jackknife: the spread of the nine refits, on the logarithm of each parameter, with a t factor of 2.306 for 8 degrees of freedom. Treating readings as independent would give intervals roughly 6 to 18 times too narrow.

**What is and is not well determined.** Conductance and radiation area for the same path trade off (correlation −0.9 for pack to wheel). Their total is much firmer: at 400 °C pack and 100 °C wheel it is 3.82 W/K, interval 3.76 to 3.88. *G_(ca)* and especially *F_(ca)* are weak because no thermocouple was on the chassis. Use the set as a whole, and do not read single values as measured properties. One thermocouple on the torque tube in the next series would fix this.

#### 5. Model against test

The held-out residuals lean one way: the model runs warm by 4.7 °C on the pack in R04 and 3.0 °C in R12 (Figure 2). The calibration fan runs scatter in both directions, R08 also warm, R06 and R11 cool (Figure 3). Scaling all three fan terms together by 0.95 to 1.07, run by run, gives the best match to each fan run, so this looks like run-to-run variation in fan cooling. The model uses the average.

(picture: Held-out runs. Green shading: fan running. The gaps in the residuals are the 120 s left out after each brake application.)

**Figure 2.** Held-out runs. Green shading: fan running. The gaps in the residuals are the 120 s left out after each brake application.

(picture: Calibration runs, in °C, titled with run, brake energy and mean cell temperature. Colored: test. Black: model. Green shading: fan running.)

**Figure 3.** Calibration runs, in °C, titled with run, brake energy and mean cell temperature. Colored: test. Black: model. Green shading: fan running.

#### 6. Range of use

**Tested range:** one stop of 10.1 to 30.2 MJ with the fan off, or 14.1 to 29.9 MJ with the fan on; cell temperature 20 to 40 °C; wheel up to 147 °C; new carbon; still air. One run (R12) has a second stop. The hot cell was tested at 22 MJ with the fan off and 18 MJ with it on.

**Chart cases outside the tested range: 28 of 48.**

- All 24 cases at 0 and 15 °C. No run was colder than 20 °C.

- 10 MJ with the fan on at 30 and 40 °C. The lowest fan-on test was 14.07 MJ.

- 30 MJ with the fan off at 30 and 40 °C. The predicted wheel peaks, 153 and 162 °C, are above any wheel temperature tested. These are also the two cases over the 150 °C wheel caution.

Energies within about 1 % of the tested ends (10 MJ against 10.12, 14 against 14.07, 30 against 29.91) are counted as inside. The 26 and 30 MJ cases at 30 and 40 °C are inside each range taken singly, but that combination was not run.

**How far to trust the chart.** Parameter uncertainty (95 %) is at most ±1.6 min and ±2.6 °C over the 48 cases. Five other plausible forms that fit the calibration runs about as well differ from the chart by at most 1.1 min and 3.5 °C, the largest being the wheel at 0 °C. These figures cover the fit, not wind, rain or carbon wear. The chart carries no margin.

**Uses that need care**

- **Worn carbon.** The model is for a new 29.4 kg pack. A lighter pack runs hotter and passes more heat to the wheel. As an illustration, 30 MJ at 30 °C with the fan off gives a 153 °C wheel with new carbon, 161 °C with 10 % less mass and 169 °C with 20 % less. Fuse plugs release at 177 °C nominal. Change pack_mass once a worn mass is agreed.

- **Warm brakes.** The chart assumes a cold brake. In R12 a 14.11 MJ stop on a warm brake took 67 minutes to reach 250 °C; the model gives 46 from cold.

- **Back-to-back stops.** Put every stop in one call. Starting a new call from the returned temperatures loses the chassis temperature. In trial cases of 14 to 22 MJ at 20 °C, that shifts the next cooldown by up to 4.4 °C and 2.2 min for stops 20 minutes apart, and by under 1 °C and 0.4 min at 45 minutes. Errors build up over a day: 4.5 °C after six 16 MJ stops an hour apart.

- **Very hot cases.** Repeated stops heat the wheel quickly. Two 18 MJ stops 45 minutes apart at 30 °C with the fan off give a 170 °C wheel, against 102 °C for one; two 22 MJ stops pass 177 °C. The module keeps computing and does not model plug release, so the simulator should test for it. Rejected takeoffs are outside the range.

## sw2270\_thermal.py

[Open the file](output/sw2270_thermal.py) · Python code, 12 KB

```
"""SW-2270 main wheel brake: cooldown model for the turnaround simulator (TAS).

Interface: MS-014 rev D, section 2.   Data: EDS-2270-07 rev B, dyno order TO-26-0417.
Basis and limits of use: see SW-2270_model_note.docx.

    from sw2270_thermal import simulate
    pack_c, wheel_c = simulate(times_s, stops, fan, oat_c, pack0_c, wheel0_c)

Example, two 18 MJ stops 45 min apart with the fan on between them:

    pack_c, wheel_c = simulate(
        times_s=range(0, 10801, 10),
        stops=[(0, 18.0, 25), (2700, 18.0, 25)],
        fan=[(300, 2400)],
        oat_c=20.0, pack0_c=20.0, wheel0_c=20.0)

Back-to-back stops: put all of them in ONE call. The model carries a third, hidden
temperature (torque tube with piston housing) that the interface does not return.
A new call started from pack_c and wheel_c has to guess it (chassis_start_weight).

Python 3.11, numpy only. No file reads.
"""

import math

import numpy as np

__all__ = ["simulate"]

# Every parameter of the model: name -> (value, unit).
# "fitted" = least squares on calibration runs R01-R03, R05-R08, R10, R11.
PARAMS = {
    # Heat capacity (data sheet sections 2 and 3)
    "pack_mass":            (29.4, "kg"),              # new carbon
    "wheel_mass":           (47.6, "kg"),              # both halves, 26.9 + 20.7
    "wheel_cp":             (900.0, "J/(kg K)"),
    "tube_mass":            (11.8, "kg"),              # torque tube
    "tube_cp":              (480.0, "J/(kg K)"),
    "housing_mass":         (9.3, "kg"),               # piston housing with pistons
    "housing_cp":           (900.0, "J/(kg K)"),
    "pack_cp_temps":        ((25.0, 100.0, 200.0, 300.0, 400.0, 500.0, 600.0,
                              700.0, 800.0, 900.0, 1000.0), "degC"),
    "pack_cp_values":       ((742.0, 924.0, 1148.0, 1331.0, 1474.0, 1583.0, 1668.0,
                              1737.0, 1794.0, 1841.0, 1880.0), "J/(kg K)"),
    # Heat pack to wheel, across the 12 mm gap
    "pack_wheel_cond":      (1.997, "W/K"),            # fitted
    "pack_wheel_rad_area":  (0.05190, "m2"),           # fitted, area x exchange factor
    # Heat pack to outside air
    "pack_air_cond":        (2.857, "W/K"),            # fitted
    "pack_air_rad_area":    (0.04792, "m2"),           # fitted, area x exchange factor
    "pack_air_fan":         (9.438, "W/K"),            # fitted, added while fan runs
    # Wheel to outside air
    "wheel_area":           (0.4209, "m2"),            # fitted, effective outside area
    "wheel_emissivity":     (0.80, "-"),               # assumed, painted aluminum
    "wheel_natural_conv":   (1.60, "W/(m2 K^1.25)"),   # assumed, 1.32/D^0.25, D = 0.45 m
    "wheel_air_fan":        (4.947, "W/K"),            # fitted, added while fan runs
    # Heat pack to chassis (torque tube + piston housing), chassis to outside air
    "pack_chassis_cond":    (2.338, "W/K"),            # fitted
    "chassis_air_cond":     (1.505, "W/K"),            # fitted
    "chassis_air_fan":      (3.529, "W/K"),            # fitted, added while fan runs
    # Starting value of the hidden chassis temperature:
    # wheel0 + weight * (pack0 - wheel0)
    "chassis_start_weight": (0.25, "-"),
    # Constants and numerics
    "stefan_boltzmann":     (5.670374e-8, "W/(m2 K4)"),
    "zero_celsius":         (273.15, "K"),
    "max_step":             (20.0, "s"),               # internal step, not the output step
}


def _value(name):
    return PARAMS[name][0]


def _cp_table():
    """Knots for specific enthalpy e(T), J/kg, zero at the first table temperature.

    cp is linear between table points, so e(T) is quadratic in each segment. The first
    and last segments are extended below 25 degC and above 1000 degC.
    """
    temps = np.array(_value("pack_cp_temps"), dtype=float)
    cps = np.array(_value("pack_cp_values"), dtype=float)
    slopes = np.diff(cps) / np.diff(temps)
    rises = 0.5 * (cps[1:] + cps[:-1]) * np.diff(temps)
    enth = np.concatenate(([0.0], np.cumsum(rises)))
    return temps, cps, slopes, enth


def _enthalpy(temp, table):
    temps, cps, slopes, enth = table
    i = min(max(int(np.searchsorted(temps, temp, side="right")) - 1, 0), len(slopes) - 1)
    d = temp - temps[i]
    return float(enth[i] + cps[i] * d + 0.5 * slopes[i] * d * d)


def _temperature(e, table):
    """Inverse of _enthalpy, for an array."""
    temps, cps, slopes, enth = table
    i = np.clip(np.searchsorted(enth, e, side="right") - 1, 0, len(slopes) - 1)
    de = e - enth[i]
    root = np.sqrt(np.maximum(cps[i] ** 2 + 2.0 * slopes[i] * de, 0.0))
    return temps[i] + 2.0 * de / (cps[i] + root)


def _brake_energy(t, stops):
    """Energy put into the pack by time t, J. Power falls linearly to zero in each stop."""
    total = 0.0
    for start, joules, duration in stops:
        x = (t - start) / duration
        if x >= 1.0:
            total += joules
        elif x > 0.0:
            total += joules * x * (2.0 - x)
    return total


def _check_inputs(times_s, stops, fan, oat_c, pack0_c, wheel0_c):
    times = np.array(times_s, dtype=float)
    if times.ndim != 1 or times.size == 0:
        raise ValueError("times_s must be a non-empty one-dimensional list of seconds")
    if not np.all(np.isfinite(times)) or times[0] != 0.0 or np.any(np.diff(times) <= 0):
        raise ValueError("times_s must start at 0 and increase")
    temps = [float(v) for v in (oat_c, pack0_c, wheel0_c)]
    if not all(-100.0 < v < 2000.0 for v in temps):
        raise ValueError("oat_c, pack0_c and wheel0_c must be real temperatures in degC")
    clean_stops = []
    for start, energy_mj, duration in stops:
        start, energy_mj, duration = float(start), float(energy_mj), float(duration)
        if not (math.isfinite(start) and start >= 0.0):
            raise ValueError("each stop must start at or after time 0")
        if not (math.isfinite(energy_mj) and energy_mj >= 0.0):
            raise ValueError("stop energy must be zero or more, in MJ")
        if not (math.isfinite(duration) and duration > 0.0):
            raise ValueError("stop duration must be more than zero seconds")
        clean_stops.append((start, energy_mj * 1.0e6, duration))
    clean_fan = []
    for on, off in fan:
        on, off = float(on), float(off)          # off may be float("inf")
        if not off >= on:
            raise ValueError("each fan interval needs off_s at or after on_s")
        clean_fan.append((on, off))
    return times, clean_stops, clean_fan, temps


def simulate(times_s, stops, fan, oat_c, pack0_c, wheel0_c):
    """Heat pack and wheel temperature at the times asked for.

    times_s   output times, s; increasing, starts at 0, spacing may vary
    stops     list of (start_s, energy_MJ, duration_s); may be empty
    fan       list of (on_s, off_s); empty list means fan off throughout
    oat_c     outside air temperature, degC, constant over the call
    pack0_c, wheel0_c   heat pack and wheel temperature at time 0, degC

    Returns (pack_c, wheel_c), numpy arrays the same length as times_s, degC.
    The answer does not depend on the output spacing: the integration uses its own steps.
    """
    times, stops, fan, temps = _check_inputs(times_s, stops, fan, oat_c, pack0_c, wheel0_c)
    oat, pack0, wheel0 = temps
    table = _cp_table()

    mass = _value("pack_mass")
    wheel_cap = _value("wheel_mass") * _value("wheel_cp")
    chassis_cap = (_value("tube_mass") * _value("tube_cp")
                   + _value("housing_mass") * _value("housing_cp"))
    sigma, kelvin = _value("stefan_boltzmann"), _value("zero_celsius")
    pw, pw_rad = _value("pack_wheel_cond"), sigma * _value("pack_wheel_rad_area")
    pa, pa_rad = _value("pack_air_cond"), sigma * _value("pack_air_rad_area")
    wa_nat = _value("wheel_natural_conv") * _value("wheel_area")
    wa_rad = sigma * _value("wheel_emissivity") * _value("wheel_area")
    pc, ca = _value("pack_chassis_cond"), _value("chassis_air_cond")
    pa_fan, wa_fan, ca_fan = (_value("pack_air_fan"), _value("wheel_air_fan"),
                              _value("chassis_air_fan"))
    oat4 = (oat + kelvin) ** 4
    knots_t, knots_cp, knots_s, knots_e = (list(map(float, a)) for a in table)
    last = len(knots_s) - 1

    def rates(q_joule, loss, wheel, chassis, fan_on):
        # Pack temperature from its heat content: energy in by the brake less energy lost
        e = (q_joule - loss) / mass
        i = 0
        while i < last and e >= knots_e[i + 1]:
            i += 1
        de = e - knots_e[i]
        pack = knots_t[i] + 2.0 * de / (
            knots_cp[i] + math.sqrt(max(knots_cp[i] ** 2 + 2.0 * knots_s[i] * de, 0.0)))
        pack4, wheel4 = (pack + kelvin) ** 4, (wheel + kelvin) ** 4
        dw = wheel - oat
        q_pw = pw * (pack - wheel) + pw_rad * (pack4 - wheel4)
        q_pa = (pa + fan_on * pa_fan) * (pack - oat) + pa_rad * (pack4 - oat4)
        q_pc = pc * (pack - chassis)
        q_wa = wa_nat * dw * abs(dw) ** 0.25 + wa_rad * (wheel4 - oat4) + fan_on * wa_fan * dw
        q_ca = (ca + fan_on * ca_fan) * (chassis - oat)
        return q_pw + q_pa + q_pc, (q_pw - q_wa) / wheel_cap, (q_pc - q_ca) / chassis_cap

    # Integrate with fourth-order Runge-Kutta, restarting the step at every stop and fan
    # event. State: energy lost by the pack (J), wheel and chassis temperature (degC).
    end = float(times[-1])
    events = {0.0}
    for start, _, duration in stops:
        events.update((start, start + duration))
    for on, off in fan:
        events.update((on, off))
    events = sorted(t for t in events if t >= 0.0 and math.isfinite(t))
    start_heat = mass * _enthalpy(pack0, table)
    y = (-start_heat, wheel0, wheel0 + _value("chassis_start_weight") * (pack0 - wheel0))
    max_step = _value("max_step")
    t0s, hs, y0s, y1s, f0s, f1s = [], [], [], [], [], []
    for k, seg_start in enumerate(events):
        is_last = k + 1 == len(events)
        seg_end = end if is_last else events[k + 1]
        if seg_start >= end:
            break
        fan_on = 1.0 if any(on <= seg_start < off for on, off in fan) else 0.0
        n = max(1, math.ceil((seg_end - seg_start) / max_step - 1e-9))
        # Steps are laid out from the events, never from the output times, so a longer or
        # shorter call gives the same values at the times they share.
        h = max_step if is_last else (seg_end - seg_start) / n
        f0 = None
        for j in range(n):
            t = seg_start + j * h
            if t >= end:
                break
            qa, qm, qb = (_brake_energy(t, stops), _brake_energy(t + 0.5 * h, stops),
                          _brake_energy(t + h, stops))
            if f0 is None:
                f0 = rates(qa, *y, fan_on)
            k2 = rates(qm, *(a + 0.5 * h * b for a, b in zip(y, f0)), fan_on)
            k3 = rates(qm, *(a + 0.5 * h * b for a, b in zip(y, k2)), fan_on)
            k4 = rates(qb, *(a + h * b for a, b in zip(y, k3)), fan_on)
            y1 = tuple(a + h / 6.0 * (b + 2.0 * c + 2.0 * d + g)
                       for a, b, c, d, g in zip(y, f0, k2, k3, k4))
            f1 = rates(qb, *y1, fan_on)
            t0s.append(t); hs.append(h); y0s.append(y); y1s.append(y1)
            f0s.append(f0); f1s.append(f1)
            y, f0 = y1, f1

    if not t0s:                                   # only time 0 was asked for
        return np.array([pack0]), np.array([wheel0])

    # Read off the output times with a cubic through each step's end values and slopes
    t0s, hs = np.array(t0s), np.array(hs)
    i = np.clip(np.searchsorted(t0s, times, side="right") - 1, 0, len(t0s) - 1)
    h = hs[i]
    x = (times - t0s[i]) / h
    y0, y1, f0, f1 = (np.array(a)[i, :2] for a in (y0s, y1s, f0s, f1s))
    x, h = x[:, None], h[:, None]
    out = ((1 + 2 * x) * (1 - x) ** 2 * y0 + x * (1 - x) ** 2 * h * f0
           + x * x * (3 - 2 * x) * y1 + x * x * (x - 1) * h * f1)
    energy_in = np.zeros_like(times)
    for start, joules, duration in stops:
        frac = np.clip((times - start) / duration, 0.0, 1.0)
        energy_in += joules * frac * (2.0 - frac)
    pack_c = _temperature((energy_in - out[:, 0]) / mass, table)
    return pack_c, out[:, 1]
```
