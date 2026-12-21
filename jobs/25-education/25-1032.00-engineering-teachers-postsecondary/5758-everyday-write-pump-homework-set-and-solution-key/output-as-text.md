# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MET230\_HW6\_Key\_Spring2027.docx

[Open the file](output/MET230_HW6_Key_Spring2027.docx) · Word document, 413 KB

**SOLUTION KEY. Instructors only, do not post before the late window closes.**

| **Posted**       | **Due**                          | **Points** | **Covers**                     |
|------------------|----------------------------------|------------|--------------------------------|
| Thu Mar 18, 2027 | Tue Mar 30, 2027, start of class | 50         | Module 6 (outcomes 6.1 to 6.5) |

Points for each step are in square brackets. Carry errors forward: if a wrong number is used correctly later on, give the later points. Answers within about 2% are fine. Where an answer is read from the curve or is a difference, a wider range is given. Pump values here are interpolated in a straight line between the points of Table 3. The finished pump curve is on the last page.

#### Problem 1. System curve for the loop (13 points)

**Given.** *Q* = 300 gpm; 85 °F water: *ν* = 8.72 × 10⁻⁶ ft²/s, *γ* = 62.2 lb/ft³; 6-in: *D* = 0.5054 ft, *A* = 0.2006 ft², *f_(T)* = 0.015; 4-in: *D* = 0.3355 ft, *A* = 0.0884 ft², *f_(T)* = 0.017; line list in Table 1

**Find.** losses at 300 gpm, static lift, system curve

**a (4).** *Q* = 300/449 = 0.668 ft³/s. For each pipe, *V* and *V*²/2*g* \[1\], Re and *f* \[1\]:

| **Pipe** | ***V*, ft/s** | ***V*²/2*g*, ft** | **Re**     | ***f*** |
|----------|---------------|-------------------|------------|---------|
| 6-in     | 3.33          | 0.172             | 1.93 × 10⁵ | 0.0178  |
| 4-in     | 7.56          | 0.887             | 2.91 × 10⁵ | 0.0181  |

**b (6).** Suction: four fittings \[1\], friction \[1\], strainer in ft \[1\]. Discharge: eight fitting lines \[1\], friction \[1\], condenser and both totals \[1\].

| **Suction loss**                   | **Expression**           | **ft**   |
|------------------------------------|--------------------------|----------|
| Basin outlet, sharp-edged          | 0.50 × 0.172             | 0.086    |
| Three long radius elbows           | 3 (0.015 × 20) 0.172     | 0.155    |
| Butterfly valve V-1                | (0.015 × 45) 0.172       | 0.116    |
| 6×4 reducer (*K* on 6-in velocity) | 0.40 × 0.172             | 0.069    |
| Friction, 6-in                     | 0.0178 (38/0.5054) 0.172 | 0.230    |
| Strainer, clean                    | 1.0 (144/62.2)           | 2.32     |
| **Suction total**                  | ** **                    | **2.97** |

| **Discharge loss**                   | **Expression**            | **ft**   |
|--------------------------------------|---------------------------|----------|
| 3×4 increaser (*K* on 4-in velocity) | 0.17 × 0.887              | 0.15     |
| Swing check CV-1                     | (0.017 × 100) 0.887       | 1.51     |
| Butterfly valves V-2 and V-3         | 2 (0.017 × 45) 0.887      | 1.36     |
| Eight long radius elbows             | 8 (0.017 × 20) 0.887      | 2.41     |
| Two tees, straight through           | 2 (0.017 × 20) 0.887      | 0.60     |
| Tee, through branch                  | (0.017 × 60) 0.887        | 0.90     |
| Balancing valve BV-3, open           | (0.017 × 340) 0.887       | 5.13     |
| Free discharge at the open end       | 1.00 × 0.887              | 0.89     |
| Friction, 4-in                       | 0.0181 (176/0.3355) 0.887 | 8.42     |
| Condenser CH-1                       | given at 300 gpm          | 11.5     |
| **Discharge total**                  | ** **                     | **32.9** |

*h_(L)* = 2.97 + 32.9 = 35.8 ft at 300 gpm (before rounding, 2.97 + 32.87 = 35.84)

**c (3).** Basin surface and pipe end are both open to the air, so static lift = 613.5 − 602.0 = 11.5 ft \[1\]; *H* = 11.5 + 35.8(*Q*/300)² \[1\]; table \[1\]

| ***Q*, gpm** | **0** | **100** | **200** | **240** | **300** | **350** |
|--------------|-------|---------|---------|---------|---------|---------|
| *H*, ft      | 11.5  | 15.5    | 27.4    | 34.4    | 47.3    | 60.2    |

> **Answer:** *h_(L)* = 35.8 ft at 300 gpm (suction 2.97 ft, discharge 32.9 ft); *H* = 11.5 + 35.8(*Q*/300)²

**Watch for.** Two different 11.5s. The static lift is 11.5 ft and so is the condenser loss. A student who counts only one gets 35.8 ft at 300 gpm in place of 47.3 ft (take 1 point off). Scaling the static lift with *Q*² too gives 30.3 ft at 240 gpm (take 1 point off part c). Adding a leaving velocity head on top of the free discharge *K* counts the 0.89 ft twice (take 1 point off). A new *f* at every flow is fine and moves *H* by less than 0.2 ft.

#### Problem 2. Where does the new pump run? (8 points)

**Given.** system curve from Problem 1; pump curve at 1750 rpm

**Find.** operating flow, head and efficiency

**a (3).** Points from Problem 1c plotted correctly \[2\], joined by a smooth curve that starts at 11.5 ft, not at zero \[1\].

**b (3).** The curves cross at *Q* = 307 gpm \[1\], *H* = 49.0 ft \[1\]. Straight below, efficiency = 73.0 + (7/50)(73.9 − 73.0) = 73.1% \[1\]. Check: 11.5 + 35.8(307/300)² = 49.0 ft

**c (2).** Yes \[1\]. At 300 gpm the pump makes 49.5 ft and the loop needs only 47.3 ft, so the flow settles a little higher, at 307 gpm \[1\].

> **Answer:** *Q* = 307 gpm, *H* = 49.0 ft, efficiency = 73.1%

**Watch for.** Accept 301 to 313 gpm, 48 to 50 ft and 72 to 74% if the point sits on the student’s own crossing. Giving 300 gpm at 48 ft as the operating point: that is the duty the pump was bought for, not where it runs (take 2 points off part b).

#### Problem 3. What a summer costs (8 points)

**Given.** *Q* = 307 gpm, *H* = 49.0 ft, pump efficiency 73.1%; sg = 62.2/62.4 = 0.997; motor 91%, drive bypassed; 4,400 h; \$0.094 per kWh; *ρ* = 996 kg/m³

**Find.** water hp, brake hp, water power in kW, motor input, summer energy and cost

**a (3).** water hp = *QH*(sg)/3960 = 307(49.0)(0.997)/3960 = 3.79 hp \[2\]; brake hp = 3.79/0.731 = 5.18 hp \[1\]

**b (2).** *Q* = 307(6.309 × 10⁻⁵) = 0.01937 m³/s and *H* = 49.0(0.3048) = 14.94 m \[1\]; *P* = *ρgQH* = 996(9.81)(0.01937)(14.94) = 2830 W = 2.83 kW, and 3.79(0.746) = 2.83 kW, so they agree \[1\]

**c (3).** kW = 0.746(5.18)/0.91 = 4.25 kW \[1\]; 4.25(4,400) = 18,700 kWh \[1\]; 18,700(0.094) = \$1,760 \[1\]

> **Answer:** 3.79 water hp (2.83 kW); 5.18 brake hp; 4.25 kW; 18,700 kWh and \$1,760 per summer

**Watch for.** Putting the 97% drive in here gives 4.38 kW and \$1,810. The drive is bypassed all summer (take 1 point off). Using the 7.5 hp nameplate as the brake horsepower gives 6.15 kW and \$2,540 (take 1 point off). Multiplying by the motor efficiency gives 3.52 kW, less than the shaft power, which cannot be (take 1 point off). Using sg = 1.00 is fine. The maker’s test sheet, which students do not have, lists 5.14 brake hp at 300 gpm.

#### Problem 4. Is there enough NPSH? (9 points)

**Given.** *Q* = 300 gpm; *p_(atm)* = 14.38 psia at 600 ft; *γ* = 62.2 lb/ft³; basin 602.0 ft, pump 599.0 ft; suction losses from Problem 1; NPSH_(R) = 9.0 ft at 300 gpm

**Find.** NPSH_(A) and margin, strainer clean and at the alarm limit

**a (3).** One point each: *h_(atm)* = 14.38(144)/62.2 = 33.29 ft absolute; *h_(s)* = 602.0 − 599.0 = +3.0 ft; *h_(vp)* = 1.38 ft (Data Sheet, 85 °F)

**b (3).** Suction line only: *h_(L,suction)* = 2.97 ft \[1\]; NPSH_(A) = 33.29 + 3.0 − 2.97 − 1.38 = 31.9 ft \[1\]; margin = 31.9 − 9.0 = 22.9 ft, more than 5 ft, so it meets the rule \[1\]

**c (3).** Strainer = 6.0(144/62.2) = 13.89 ft in place of 2.32 ft, so *h_(L,suction)* = 2.97 − 2.32 + 13.89 = 14.54 ft \[1\]; NPSH_(A) = 33.29 + 3.0 − 14.54 − 1.38 = 20.4 ft \[1\]; margin = 20.4 − 9.0 = 11.4 ft. It still meets the rule, so the alarm sounds well before the pump is in trouble \[1\].

> **Answer:** Clean, NPSH_(A) = 31.9 ft, margin 22.9 ft. At the alarm, 20.4 ft, margin 11.4 ft. Both OK.

**Watch for: gauge pressure.** The basin is open, so a student thinking in gauge pressure writes zero for *h_(atm)*. The answers come out negative and the verdict flips:

| **At 300 gpm**         | **Right**     | **Gauge pressure (*h_(atm)* = 0)** | **Gauge, and *h_(vp)* left out** |
|------------------------|---------------|------------------------------------|----------------------------------|
| NPSH_(A), clean        | 31.9 ft       | −1.35 ft                           | about 0 ft                       |
| NPSH_(A), at the alarm | 20.4 ft       | −12.9 ft                           | −11.5 ft                         |
| What they conclude     | OK both times | Fails both times                   | Fails both times                 |

Take 2 points off, once: the *h_(atm)* point in part a and the NPSH_(A) point in part b. If part c uses the same wrong *h_(atm)* correctly, give it full points, even though the verdict is “fails”. Write on the paper that NPSH_(A) is absolute and that this pump already runs on this loop, so a negative answer should have raised a flag.

**Also watch for.** Using 14.70 psia gives 32.7 and 21.1 ft (take 1 point off part a). Adding the 6.0 psi to the clean 1.0 psi gives 18.1 ft in part c (take 1 point off). Subtracting 6.0 as if psi were ft gives 28.3 ft in part c (take 1 point off). Subtracting the whole loop loss of 35.8 ft gives −0.9 ft in part b, which looks like the gauge mistake but is not (take 1 point off).

#### Problem 5. Throttle it or slow it down? (12 points)

**Given.** *Q* = 240 gpm; sg = 0.997; motor 91%, drive 97% (in the circuit for parts b and c only); 2,600 h; \$0.094 per kWh

**Find.** input power each way, pump speed, yearly savings

**a (3).** The pump stays on its 1750 rpm curve: at 240 gpm, *H* = 53.1 ft and efficiency = 67.3% \[1\]; brake hp = 240(53.1)(0.997)/(3960 × 0.673) = 4.77 hp \[1\]; kW = 0.746(4.77)/0.91 = 3.91 kW \[1\]. BV-3 is burning 53.1 − 34.4 = 18.7 ft.

**b (4).** With BV-3 open, the loop needs *H* = 11.5 + 35.8(240/300)² = 34.4 ft \[1\].

The affinity laws tie together points on a curve through zero, *H* = 34.4(*Q*/240)² \[1\]. Find where it meets the 1750 rpm curve:

| ***Q*, gpm**         | **280** | **290** | **300** |
|----------------------|---------|---------|---------|
| 34.4(*Q*/240)², ft   | 46.8    | 50.2    | 53.8    |
| Pump at 1750 rpm, ft | 50.7    | 50.1    | 49.5    |

The matching point is 290 gpm, 50.2 ft \[1\]. *N* = 1750(240/290) = 1448 rpm, or 1450 rpm to three figures \[1\]. Check: 50.2(1448/1750)² = 34.4 ft

**c (3).** Efficiency carries over from the matching point: 73.0 − (10/50)(73.0 − 68.8) = 72.2% \[1\]; brake hp = 240(34.4)(0.997)/(3960 × 0.722) = 2.88 hp \[1\]; kW = 0.746(2.88)/(0.91 × 0.97) = 2.43 kW \[1\]. The cube law from the matching point gives the same brake hp: 5.08(1448/1750)³ = 2.88 hp

**d (2).** (3.91 − 2.43)(2,600) = 3,850 kWh \[1\]; 3,850(0.094) = \$362 \[1\]

> **Answer:** Throttled 3.91 kW; slowed to 1450 rpm 2.43 kW; saves 3,850 kWh and \$362 a year

**Watch for: affinity laws straight from the operating point.** The student scales from 307 gpm (Problem 2) to 240 gpm. That skips the matching point, and it would work only in a loop with no static lift:

| **Step**                 | **Right, from 290 gpm**      | **Mistake, from 307 gpm**                |
|--------------------------|------------------------------|------------------------------------------|
| Speed                    | 1750(240/290) = 1448 rpm     | 1750(240/307) = 1368 rpm                 |
| Pump head at 240 gpm     | 34.4 ft, what the loop needs | 49.0(1368/1750)² = 29.9 ft, 4.5 ft short |
| Brake hp by the cube law | 2.88 hp                      | 5.18(1368/1750)³ = 2.47 hp               |
| Electrical input         | 2.43 kW                      | 2.09 kW                                  |
| Savings                  | 3,850 kWh, \$362             | 4,730 kWh, \$445                         |

Take 3 points off part b (the curve, the matching point and the speed). Carry the rest forward. At 1368 rpm this loop would get only about 221 gpm, not 240.

**Check the speed, not just the dollars.** A student can have the wrong 1368 rpm and still get nearly the right savings, by using 34.4 ft for the power: 2.84 hp, 2.40 kW, \$369. The same 3 points come off part b.

**Also watch for.** Scaling on head alone from the throttled point, 1750√(34.4/53.1) = 1409 rpm (take 2 points off part b, the curve and the matching point). Leaving out the 97% drive gives 2.36 kW and \$379 (take 1 point off part c).

**What to accept.** 1420 to 1480 rpm. Savings are a small difference between two larger numbers, so accept \$325 to \$395 if the method is right.

**Finished pump curve.** Compare a student’s Figure 2 with this one. Students draw the system curve (part 2a) and mark the matching point (part 5b). The 1448 rpm curve is there for the grader and is not required.

(picture: Completed pump curve. The system curve crosses the 1750 rpm head curve at 307 gpm, 49.0 ft. The matching curve through zero and 240 gpm, 34.4 ft crosses it at 290 gpm, 50.2 ft. Throttled point 240 gpm, 53.1 ft. Wrong point at 240 gpm, 29.9 ft for 1368 rpm.)

**Figure 2, completed.** Problems 2, 4 and 5.

## MET230\_HW6\_Spring2027.docx

[Open the file](output/MET230_HW6_Spring2027.docx) · Word document, 334 KB

| **Posted**       | **Due**                          | **Points** | **Covers**                     |
|------------------|----------------------------------|------------|--------------------------------|
| Thu Mar 18, 2027 | Tue Mar 30, 2027, start of class | 50         | Module 6 (outcomes 6.1 to 6.5) |

**What to turn in.** For each problem show Given, Find and Solution, starting with a sketch where one helps. Box your final answers with units, to three significant figures. A spreadsheet is fine for repeated calculations if you work one row by hand. You need only this handout and the MET 230 Data Sheet (Rev 4). Draw on the pump curve (Figure 2, last page) and turn it in with your work.

#### The cooling tower loop (for all five problems)

The campus cooling tower loop got a new pump, CWP-1, in August 2026 (Figure 1). The pump draws from the open tower basin and sends water through the chiller condenser to the open end of the return pipe, above the hot water deck. Every problem uses this loop and the data in Tables 1 to 3.

Use 85 °F water for everything, winter too. The strainer is clean and every valve is wide open unless a problem says otherwise.

(picture: Schematic of the cooling tower loop. A 6-inch line runs from the basin, water surface at elevation 602.0 ft, through valve V-1, the strainer and a 6 by 4 reducer to pump CWP-1 at elevation 599.0 ft. A 4-inch line runs from the pump through a 3 by 4 increaser, swing check CV-1, valve V-2, the chiller condenser, valve V-3 and balancing valve BV-3 to the open end of the return pipe at elevation 613.5 ft.)

**Figure 1.** Cooling tower loop (not to scale). Not every fitting is drawn. Use the counts in Table 1.

**Table 1.** Line list. All pipe is Sch 40 commercial steel.

| **Suction line, 6-in**    | **Qty** | **Discharge line, 4-in**                  | **Qty** |
|---------------------------|---------|-------------------------------------------|---------|
| Pipe                      | 38 ft   | Pipe                                      | 176 ft  |
| Basin outlet, sharp-edged | 1       | 3×4 increaser                             | 1       |
| 90° elbow, long radius    | 3       | Swing check valve CV-1                    | 1       |
| Butterfly valve V-1, open | 1       | Butterfly valves V-2 and V-3, open        | 2       |
| Strainer STR-1 (Table 2)  | 1       | 90° elbow, long radius                    | 8       |
| 6×4 reducer               | 1       | Tee, flow straight through                | 2       |
|                           |         | Tee, flow through branch                  | 1       |
|                           |         | Balancing valve BV-3, globe pattern, open | 1       |
|                           |         | Chiller condenser CH-1 (Table 2)          | 1       |
|                           |         | Open end of pipe (free discharge)         | 1       |

**Table 2.** Equipment and operating data.

| **Item**                       | **Data**                                                                                                  |
|--------------------------------|-----------------------------------------------------------------------------------------------------------|
| Condenser CH-1                 | 11.5 ft of water at 300 gpm                                                                               |
| Strainer STR-1                 | 1.0 psi at 300 gpm when clean. The alarm is set at 6.0 psi at 300 gpm.                                    |
| Pump CWP-1                     | 7.75-in impeller, 1750 rpm, chosen for 300 gpm at 48 ft                                                   |
| Motor                          | 7.5 hp, 91% efficient at all loads                                                                        |
| Variable frequency drive VFD-1 | 97% efficient. With the drive bypassed, the motor runs at full speed and the drive is not in the circuit. |
| Summer, full load              | 4,400 hours per year, BV-3 wide open, drive bypassed                                                      |
| Winter, lab load only          | 2,600 hours per year, 240 gpm                                                                             |
| Electricity                    | \$0.094 per kWh                                                                                           |

**Table 3.** Pump CWP-1 at 1750 rpm, from the maker’s test. Figure 2 shows the same data.

| **Flow, gpm**  | **0** | **50** | **100** | **150** | **200** | **250** | **300** | **350** | **400** | **450** |
|----------------|-------|--------|---------|---------|---------|---------|---------|---------|---------|---------|
| Total head, ft | 59.5  | 59.3   | 58.5    | 57.1    | 55.2    | 52.6    | 49.5    | 45.7    | 41.4    | 36.5    |
| Efficiency, %  | –     | 20.2   | 37.1    | 50.9    | 61.5    | 68.8    | 73.0    | 73.9    | 71.7    | 66.3    |
| NPSH_(R), ft   | –     | –      | 4.6     | 5.3     | 6.3     | 7.5     | 9.0     | 10.8    | 12.9    | 15.2    |

#### Problem 1. System curve for the loop (13 points)

Find the head the loop needs at any flow. Work out the losses once, at 300 gpm, then scale them.

> \(a\) At 300 gpm, find the velocity, velocity head, Reynolds number and friction factor in the 6-in and the 4-in pipe. (4)
>
> \(b\) List every loss at 300 gpm with its value in ft. Give one total for the suction line and one for the discharge line. (6)
>
> \(c\) Find the static lift. Then write the system curve as *H* = static lift + *h_(L)*(*Q*/300)², where *h_(L)* is the total loss at 300 gpm, and find *H* at 0, 100, 200, 240, 300 and 350 gpm. Treat *f* as constant. (3)

#### Problem 2. Where does the new pump run? (8 points)

The pump runs at 1750 rpm with BV-3 wide open.

> \(a\) Plot your system curve on Figure 2. (3)
>
> \(b\) Mark the operating point and read its flow, head and pump efficiency. (3)
>
> \(c\) The pump was chosen for 300 gpm at 48 ft. Will the loop get its 300 gpm? Back up your answer with the pump head and the system head at 300 gpm. (2)

#### Problem 3. What a summer costs (8 points)

All summer the pump runs at the operating point from Problem 2, with the drive bypassed. Use sg = *γ*/62.4. For part b, 1 gpm = 6.309 × 10⁻⁵ m³/s and 1 ft = 0.3048 m, and you may use the Data Sheet density for 30 °C.

> \(a\) Find the water horsepower and the brake horsepower. (3)
>
> \(b\) Find the water power again in SI units, in kW. Show that it agrees with part a. (2)
>
> \(c\) Find the motor input in kW, then the energy in kWh and the cost for one summer. (3)

#### Problem 4. Is there enough NPSH? (9 points)

Check the pump suction at 300 gpm. The campus is at 600 ft elevation.

> \(a\) Find *h_(atm)*, *h_(s)* and *h_(vp)* in ft of water. (3)
>
> \(b\) With the strainer clean, find NPSH_(A) and its margin over NPSH_(R). Does it meet the course rule? (3)
>
> \(c\) Repeat part b with the strainer at its alarm limit. Does the alarm sound before the pump is in trouble? (3)

#### Problem 5. Throttle it or slow it down? (12 points)

In winter the loop needs only 240 gpm. One way to get it is to bypass the drive and close BV-3 partway until the flow drops to 240 gpm. The other is to leave BV-3 wide open and use VFD-1 to slow the pump until the flow is 240 gpm.

> \(a\) Throttling: find the pump head, pump efficiency, brake horsepower and motor input in kW. (3)
>
> \(b\) Slowing down: find the head the loop needs at 240 gpm, then the pump speed that gives that flow and head. Mark on Figure 2 the 1750 rpm point you scaled from. (4)
>
> \(c\) Find the pump efficiency, brake horsepower and electrical input in kW at that speed. (3)
>
> \(d\) How much would slowing the pump save each year, in kWh and in dollars? (2)

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Section \_\_\_\_\_\_\_\_\_\_

(picture: Pump curve for CWP-1, 7.75-inch impeller at 1750 rpm. Upper grid: total head, 0 to 70 ft, against flow, 0 to 450 gpm. Lower grid: pump efficiency and NPSH required against the same flows. The values are in Table 3.)

**Figure 2.** Pump curve for CWP-1. Small squares: 10 gpm across; 2 ft up on the top grid; 4% or 1 ft NPSH_(R) up on the bottom grid.
