# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lab5\_Fontenot\_Stephen\_graded.docx

[Open the file](output/Lab5_Fontenot_Stephen_graded.docx) · Word document, 64 KB

Stephen Fontenot

MET 214

Lab 5 Pump Lab

**Objective**

The purpose of the lab was to \[−1, rubric line 2\] Be specific: you measured head, shaft power and efficiency over the full flow range at 1250 rpm, scaled them to 1750 rpm, and compared them with the manufacturer's curve.test a pump and find the efficiency.

**Procedure**

\[−3, rubric line 2\] Say what you did, in the past tense: "We bled both gauge lines, then started the pump with V-2 closed" (2 points). Also give enough detail to repeat the test: the number of flow settings, the one-minute wait, the short zero-flow run (1 point).First bleed the gauge lines. Then start the pump with the valve closed and set it to 1250 rpm. Take the readings at zero flow. Open the valve a little more each time and take readings until \[−2, rubric line 1\] This should be "it's"; "manufacturer's" needs an apostrophe too. More important, replace vague wording ("a little more," "pretty close") with numbers.its all the way open. Frank read the gauges and I wrote down the numbers. \[−3, rubric line 2\] Add a sketch or photo of the bench (2 points). Name the pump, the two pipe sizes, and which gauge is where, including the 18 in. between the gauges (1 point). Your head equation needs that 18 in.Instruments used were pressure gauges, flow meter, torque and tach.

\[−3, rubric line 1\] Number and caption every table and figure: "Table 1. Team C bench data, 1250 rpm nominal."**Data**

[TABLE]

**Calculations**

Run 4

Head = Right: the suction gauge reads vacuum, so it adds to the discharge pressure. Use this same step in Lab 6.8.5 + (2.2 x .491) = 9.58 psi x 2.311 = 22.1 ft

\[−7, rubric line 4\] Two dropped terms: 5 points for the first, 2 for the second. You may neglect a term only if you show it is negligible, and these are not. Run 4 should be  
H = 22.1 + 0.25 (velocity) + 1.5 (elevation) = 23.9 ft  
At Run 8 the two terms are 2.6 ft of 18.4 ft, or 14%. For Lab 6, start from  
H = (p2 − p1)/γ + (V2² − V1²)/2g + (z2 − z1)  
and put a number on every term.Velocity and elevation were neglected because they are small.

\[−2, rubric line 3\] The relations are right, but write the units: 32.3 gpm × 22.1 ft / 3960 = 0.181 hp.WHP = 32.3 x 22.1 / 3960 = 0.181

BHP = 19.4 x 1251 / 63025 = 0.385

\[−2, rubric line 3\] The three scaling steps are missing. For Run 4, 1750/1251 = 1.399, so  
Q = 32.3 gpm × 1.399 = 45.2 gpm  
H = 22.1 ft × 1.399² = 43.3 ft  
BHP = 0.385 hp × 1.399³ = 1.054 hpEff = 0.181 / 0.385 = 46.9%

**Results**

| **Run** | **Head** | **WHP** | **BHP** | **Eff** | **Q 1750** | **H 1750** | Your scaling is correct for all eight runs. Everything here follows correctly from your head values, so the missing terms cost nothing more in this table.**BHP 1750** |
|---------|----------|---------|---------|---------|------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | 24.2     | 0.000   | 0.282   | 0.0     | 0.0        | 47.3       | 0.770                                                                                                                                                                  |
| 2       | 24.0     | 0.066   | 0.314   | 21.0    | 15.2       | 46.9       | 0.857                                                                                                                                                                  |
| 3       | 23.3     | 0.127   | 0.347   | 36.6    | 30.2       | 45.6       | 0.951                                                                                                                                                                  |
| 4       | 22.1     | 0.181   | 0.385   | 46.9    | 45.2       | 43.3       | 1.054                                                                                                                                                                  |
| 5       | 20.9     | 0.220   | 0.425   | 51.8    | 58.5       | 40.8       | 1.163                                                                                                                                                                  |
| 6       | 19.4     | 0.247   | 0.474   | 52.0    | 70.7       | 37.9       | 1.301                                                                                                                                                                  |
| 7       | 17.5     | 0.260   | 0.523   | 49.8    | 82.6       | 34.4       | 1.441                                                                                                                                                                  |
| 8       | 15.8     | 0.267   | 0.595   | 44.9    | 94.4       | 31.1       | 1.649                                                                                                                                                                  |

\[−8, rubric line 7\]  
• The horizontal axis is run number. A pump curve is plotted against flow (gpm at 1750 rpm). On one shared scale the horsepower is also squashed flat along the bottom; give it its own plot (3 points).  
• No axis labels or units, and the title still says "Chart Title" (2 points).  
• Points joined by lines instead of points with a fitted curve (1 point).  
• No BEP marked and no manufacturer's points from Table 1 of the handout (2 points).  
In Excel, use an XY scatter chart with Q 1750 as the x values, then add a second-order polynomial trendline.(picture)

\[−2, rubric line 6\] This is your highest data point. The BEP should come from a second-order fit, because the peak usually falls between runs. A fit to your own numbers peaks at 67.8 gpm, at 38.7 ft, 1.28 hp and 52.6%. You did give all four values, which is right.  
With the two missing head terms put back, the fit gives 71.1 gpm, 42.0 ft, 1.32 hp and 58.2%.The best efficiency was Run 6 at 52.0%. At 1750 this is 70.7 gpm, 37.9 ft and 1.30 hp.

**Uncertainty**

The instruments on the bench are \[−10, rubric line 8\] This section needs a calculation. The instrument uncertainties are in the handout's apparatus table. For your Run 6:  
1. Gauges into head: 0.25 psi = 0.58 ft and 0.25 in. Hg = 0.28 ft. √(0.58² + 0.28²) = 0.64 ft, which is 3.3% of 19.4 ft.  
2. Flow 1.0/50.5 = 2.0%. Torque 0.5/23.9 = 2.1%. Speed 2/1250 = 0.2%.  
3. Combine: √(3.3² + 2.0² + 2.1² + 0.2²) = 4.4% of the efficiency.  
4. State it: 52.0% ± 2.3 points, with head the largest contributor.  
Work through this once by hand so you can do it yourself next time.accurate to within a couple percent so the results should be pretty close. Some human error is also possible from reading the gauges.

**Discussion**

The manufacturers curve shows about 64% and 43 ft and we got 52% and 38 ft so ours is lower. \[−3, rubric line 9\] Your comparison numbers are right. You didn't say whether the gap is bigger than your uncertainty (1 point). You also blamed the pump's age without checking your own work first (2 points). Your head is 5.3 ft low at Run 6, and the two terms you dropped account for 4.2 ft of that once they are scaled to 1750 rpm. They also account for about half of the efficiency gap. When a result is this far off, recheck the calculation before you blame the equipment.This is because the pump is old and the manufacturers numbers are from a new pump.

The operating point is \[−2, rubric line 9\] 74 gpm is right for your head curve. An operating point is a flow and a head, so add the 37 ft (1 point). Show how you found it, and back up "close to the best efficiency" with numbers, such as the BEP flow and the efficiency at 74 gpm (1 point).  
With the full head equation the curves cross at 78.4 gpm and 40.3 ft.around 74 gpm. The pump is a good match because it is close to the best efficiency.

The pump should be started with the valve closed because the BHP is lowest at zero flow, Full credit. Correct answer, with the two numbers from your own results that prove it. Answer every discussion question this way.0.77 compared to 1.65 at the end.

You can cut this sentence. End on a result instead.Overall the lab was a success and it helped me understand how pumps work.

**Lab 5 feedback and score**

**Stephen Fontenot, MET 214 Section 02. Final score: 40 / 100**

*Rubric line numbers match the numbers in the margin comments.*

[TABLE]

**Note to Stephen**

Stephen, your bench data are copied without a single error, your horsepower and efficiency relations are right, and you scaled all eight runs to 1750 rpm with the correct exponents. Your answer on starting the pump is the best part of the report: a clear answer with two of your own numbers behind it.

Fix the head equation first. Write all three terms (pressure, velocity, elevation) every time and put a number on each. Lab 6 uses the same calculation, and here the missing terms lowered your head, your efficiency and your operating point. Next, plot against flow with labeled axes and fitted curves, and do the uncertainty calculation. Those two lines cost you 18 points between them, and both are methods you can learn from the margin comments. Turn Lab 6 in on time as well; the late penalty alone was 10 points.

## Lab5\_Lucas\_Frank\_graded.docx

[Open the file](output/Lab5_Lucas_Frank_graded.docx) · Word document, 120 KB

**Lab 5 – Centrifugal Pump Performance**

Frank Lucas, Team C (partner Stephen Fontenot)

MET 214 Section 02. Bench date October 27, 2026

#### 1. Objective

To measure the head, brake horsepower and efficiency of the bench pump at 1250 rpm, bring the numbers up to 1750 rpm with the affinity laws, and compare the pump with its published curve.

#### 2. Apparatus and Procedure

The pump is a Kessler-Dunn end-suction pump with a 7 inch impeller, the same general type we run on the coolant loops at my plant. Suction is 2 inch pipe and discharge is 1.5 inch. \[−2, rubric line 2\] Your description is clear, and the 18 in. gauge offset is in it. The handout also asks for a sketch or photo of the bench, and there isn't one. Add the wattmeter to the list too: you recorded its readings in Table 1, and Lab 6 uses them.There is a vacuum gauge on the suction side, a pressure gauge on the discharge side mounted 18 inches higher, a mag meter for flow, a torque cell on the motor and a hand tachometer.

\[−2, rubric line 2\] This reads like a work instruction, and a good one. A lab report says what you did, in the past tense: "We bled the gauge lines first, because any air in them would throw the reading off." Keep the reasons. They are the best part of this paragraph.Bleed the gauge lines first, because any air in them will throw the reading off. Close the throttle valve, start the drive and bring it to 1250 rpm. Take the dead-head reading fast and then crack the valve open. Step up through seven flows, give each one a minute to settle, and read all of the instruments. On the last one the valve is wide open. Get the instructor to sign the sheet, then shut down.

#### 3. Data

*Table 1. Team C data at 1250 rpm*

| **Run** | **n (rpm)** | **Q (gpm)** | **P1 (in. Hg vac)** | **P2 (psig)** | **T (lbf·in)** | **Motor input (kW)** |
|---------|-------------|-------------|---------------------|---------------|----------------|----------------------|
| 1       | 1252        | 0.0         | 1.8                 | 9.6           | 14.2           | 0.27                 |
| 2       | 1252        | 10.9        | 1.8                 | 9.5           | 15.8           | 0.30                 |
| 3       | 1251        | 21.6        | 2.0                 | 9.1           | 17.5           | 0.33                 |
| 4       | 1251        | 32.3        | 2.2                 | 8.5           | 19.4           | 0.37                 |
| 5       | 1251        | 41.8        | 2.5                 | 7.8           | 21.4           | 0.40                 |
| 6       | 1250        | 50.5        | 2.8                 | 7.0           | 23.9           | 0.45                 |
| 7       | 1248        | 58.9        | 3.2                 | 6.0           | 26.4           | 0.50                 |
| 8       | 1246        | 67.2        | 3.7                 | 5.0           | 30.1           | 0.56                 |

#### 4. Sample Calculations

Run 5. Pipe areas: \[−2, rubric line 4\] You used the nominal pipe sizes. Schedule 40 pipe has different inside diameters: 2.067 in. and 1.610 in., listed in the handout's apparatus table. That gives A1 = 0.02330 ft² and A2 = 0.01414 ft².  
Your velocity term comes out about 40% too high in every run. At Run 5 it should be 0.43 ft, for a head of 22.8 ft. At Run 8 your head is 0.5 ft high. Look up the real inside diameter before you calculate a velocity in Lab 6.A1 = π(2/12)²/4 = 0.02182 and A2 = π(1.5/12)²/4 = 0.01227.

\[−2, rubric line 3\] You show every step, and the arithmetic checks. None of these lines carries units, though. Write Q = 41.8 gpm / 448.8 = 0.0931 ft³/s, V1 = 4.27 ft/s, H = 23.0 ft, WHP = 0.242 hp, and so on. Units are how you catch a psi that never became feet.Q = 41.8/448.8 = 0.0931

V1 = 0.0931/0.02182 = 4.27, V2 = 0.0931/0.01227 = 7.59

H = Right setup: the vacuum is added, and the velocity and elevation terms are both kept. Use this same equation in Lab 6 with the correct pipe IDs.(7.8 + 2.5 × 0.491) × 144/62.3 + (7.59² − 4.27²)/64.4 + 1.5 = 20.87 + 0.61 + 1.5 = 23.0

WHP = 41.8 × 23.0/3960 = 0.242

BHP = 21.4 × 1251/63025 = 0.425

Efficiency = 0.242/0.425 = 57.1%

Speed ratio = 1750/1251 = 1.399

Q = 41.8 × 1.399 = 58.5, H = 23.0 × 1.399² = 45.0, BHP = 0.425 × 1.399³ = 1.16

#### 5. Results

*Table 2. Results at 1250 rpm and corrected to 1750 rpm*

| **Run** | **Head, ft** | **Water hp** | **Brake hp** | Power, efficiency and scaling all follow correctly from your head values, so the pipe-size error costs nothing more here. For your notes, the corrected heads at 1250 rpm for Runs 1 to 8 are 25.7, 25.5, 24.9, 23.9, 22.8, 21.5, 19.8 and 18.4 ft.**Eff., %** | **Q at 1750, gpm** | **H at 1750, ft** | **BHP at 1750, hp** |
|---------|--------------|--------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|-------------------|---------------------|
| 1       | 25.7         | 0.000        | 0.282        | 0.0                                                                                                                                                                                                                                                            | 0.0                | 50.3              | 0.77                |
| 2       | 25.5         | 0.070        | 0.314        | 22.4                                                                                                                                                                                                                                                           | 15.2               | 49.9              | 0.86                |
| 3       | 25.0         | 0.136        | 0.347        | 39.2                                                                                                                                                                                                                                                           | 30.2               | 48.9              | 0.95                |
| 4       | 24.0         | 0.196        | 0.385        | 50.8                                                                                                                                                                                                                                                           | 45.2               | 47.0              | 1.05                |
| 5       | 23.0         | 0.242        | 0.425        | 57.1                                                                                                                                                                                                                                                           | 58.5               | 45.0              | 1.16                |
| 6       | 21.8         | 0.277        | 0.474        | 58.5                                                                                                                                                                                                                                                           | 70.7               | 42.6              | 1.30                |
| 7       | 20.2         | 0.301        | 0.523        | 57.5                                                                                                                                                                                                                                                           | 82.6               | 39.8              | 1.44                |
| 8       | 18.8         | 0.320        | 0.595        | 53.7                                                                                                                                                                                                                                                           | 94.4               | 37.2              | 1.65                |

(picture)

*Figure 1. Head against flow at 1750 rpm*

Look at the left end of this curve: 0.77 hp at zero flow, rising to 1.65 hp with the valve wide open. This figure answers discussion question 3.(picture)

*Figure 2. Brake horsepower against flow at 1750 rpm*

\[−1, rubric line 7\] The points, fitted curve and manufacturer's data are all here. The BEP is not marked. Add a vertical line at 72.2 gpm on all three plots.(picture)

*Figure 3. Efficiency against flow at 1750 rpm*

The second-order fit of efficiency is -0.01130Q² + 1.6306Q +0.116. Good. You located the BEP from the fit, not from the highest run, and gave all four values. With the correct pipe IDs it moves to 71.1 gpm, 42.0 ft, 1.32 hp and 58.2%.It tops out at 72.2 gpm, which makes the BEP 72.2 gpm, 42.3 ft, 1.33 hp and 59.0% efficiency at 1750 rpm.

#### 6. Uncertainty

Run 6 is the closest to BEP. The two gauges are worth 0.58 ft and 0.28 ft, and √(0.58² + 0.28²) = 0.64 ft. On 21.8 ft of head that is 3.0%. Flow is 1/50.5 = 2.0%, torque is 0.5/23.9 = 2.1% and speed is 2/1250 = 0.2%.

√(3.0² + 2.0² + 2.1² + 0.2²) = 4.1%

Efficiency = \[−2, rubric line 8\] Your root-sum-square is right, but 4.1% is a percentage of the efficiency, not efficiency points. 4.1% of 58.5 is 2.4, so write "58.5% ± 2.4 points" (1 point). Also name the largest contributor; here it is head, at 3.0% (1 point).58.5% ± 4.1%

#### 7. Discussion

Comparison with the manufacturer. At 72 gpm the published curve gives 42.8 ft and 63.7%. We got 42.3 ft and 59.0%. Head is within 0.5 ft, which is inside what the gauges can resolve once you scale it up from 1250 rpm. Efficiency is 4.8 points under, Once the uncertainty is stated as ±2.4 points, your 4.8-point gap is twice the uncertainty, so the shortfall is real. No points off, since this follows from the line above.a little more than the uncertainty. At 1250 rpm the pump only makes about a quarter of a water horsepower, so Very good. You tied the cause to your own result, a quarter of a water horsepower at 1250 rpm, and your shop experience supports it.seal and bearing drag that would hardly show at full speed takes a real bite out of the efficiency. Wear ring clearance opens up with age too. I have seen both on pumps at work.

Operating point. I put the system curve and the pump curve equal to each other and got 79.1 gpm and 40.8 ft. That is 10% to the right of BEP and efficiency is still about 58%. It is a good match. I would put a Full credit. The balancing valve would work, but it has a cost. At 72 gpm the pump makes about 42 ft and the loop needs only about 36 ft, so the valve burns off the other 6 ft. Since the efficiency at 79 gpm is already within a point of the peak, you could leave the loop as it is.balancing valve in the loop so the flow could be trimmed back to BEP.

Starting. This pump \[−5, rubric line 9\] It should be started closed. The question asks you to go by your brake horsepower curve, and your Figure 2 shows 0.77 hp at zero flow against 1.65 hp wide open. A closed valve gives the motor its lightest load while it comes up to speed. For this pump, opening the valve makes the motor work harder, because it is moving more water.  
You are right that a pump must not sit dead-headed: the water heats up and the seal suffers. So start closed, then open the valve as soon as the pump is up to speed. Your plant may have good reasons for its rule. Some pumps, such as axial-flow types, draw their highest power at zero flow and are started open. Check the pump's power curve before you decide.should be started with the discharge valve open. Dead-heading a pump is hard on the seal and the water in the casing heats up in a hurry, which is why we never start against a closed valve at our plant. With the valve open the water is moving and the pump is not fighting against the pressure, so the motor has an easier time.

**Lab 5 feedback and score**

**Frank Lucas, MET 214 Section 02. Final score: 84 / 100**

*Rubric line numbers match the numbers in the margin comments.*

[TABLE]

**Note to Frank**

Frank, this is solid work. You set up the energy equation correctly with the vacuum added and all three terms kept, found the BEP from a proper second-order fit, and combined the uncertainties the right way. Your explanation of why a small pump loses efficiency at 1250 rpm shows how useful your plant experience can be when you tie it to your own numbers.

Fix the pipe diameters first. Lab 6 uses the same head calculation, and nominal size is not inside diameter. While you are on that page, write units on every line. Then, when a question says "going by your curve," look at the curve before you answer. Your Figure 2 had the answer to question 3, and shop practice led you the other way. That one question cost you 5 points.

## Lab5\_Nunez\_Judy\_graded.docx

[Open the file](output/Lab5_Nunez_Judy_graded.docx) · Word document, 155 KB

**MET 214 Lab 5: Pump Performance**

Judy Nunez. Lab partner: Tunde Sanchez (Team A)

Lab date 10/27/26. Due 11/10/26

#### Objective

To find the head, horsepower and efficiency curves of a centrifugal pump running at 1750 rpm, find its best efficiency point, and see how closely it matches the curve published by the manufacturer.

#### Apparatus and Procedure

The test used Bench P-2, which has a KD 1.5x2-7 pump with a 7 in. impeller and a 2 hp motor on a variable-frequency drive. The instruments were a vacuum gauge on the 2 in. suction pipe (P1), a pressure gauge on the 1.5 in. discharge pipe (P2), a magnetic flow meter, a torque cell on the motor cradle, a tachometer and a wattmeter.

(picture)

*Figure 1. Sketch of the bench*

We checked the tank, bled the gauge lines and wrote down the water temperature (70 °F). \[−1, rubric line 2\] Most of this is in the past tense, as it should be, but it slips here and again at "you wait a minute." Write "The drive was started" and "we waited one minute."The drive is started with the throttle valve shut and set to 1750 rpm. The first reading was taken at no flow. Then the valve was opened in seven steps until it was all the way open, at 94.3 gpm. After each step you wait a minute for the gauges to settle and then read everything. The gauge on the suction side moved around a little at the last two points, so Good detail. Reporting how you read an unsteady gauge lets the next person repeat your test.we read the middle of the swing.

#### Data

*Table 1. Data for Team A, 1750 rpm*

| **Run** | **n (rpm)** | **Q (gpm)** | **P1 (in. Hg vac)** | **P2 (psig)** | **T (lbf·in)** | **Motor input (kW)** |
|---------|-------------|-------------|---------------------|---------------|----------------|----------------------|
| 1       | 1753        | 0.0         | 1.8                 | 20.2          | 27.2           | 0.71                 |
| 2       | 1752        | 15.2        | 1.9                 | 20.0          | 30.1           | 0.78                 |
| 3       | 1752        | 30.5        | 2.2                 | 19.3          | 33.3           | 0.87                 |
| 4       | 1751        | 44.8        | 2.6                 | 18.2          | 37.1           | 0.95                 |
| 5       | 1749        | 58.6        | 3.2                 | 16.8          | 41.3           | 1.05                 |
| 6       | 1747        | 70.4        | 3.9                 | 15.2          | 45.2           | 1.16                 |
| 7       | 1747        | 82.1        | 4.6                 | 13.5          | 50.5           | 1.29                 |
| 8       | 1746        | 94.3        | 5.5                 | 11.2          | 58.0           | 1.48                 |

#### Sample Calculations

All sample calculations are for Run 4.

Q = 44.8 gpm ÷ 448.8 = 0.0998 ft³/s

V1 = Q/A1 = 0.0998 ft³/s ÷ 0.02330 ft² = 4.28 ft/s

V2 = Q/A2 = 0.0998 ft³/s ÷ 0.01414 ft² = 7.06 ft/s

Suction pressure: \[−5, rubric line 4\] This is where the head goes wrong. The gauge reads 2.6 in. Hg of vacuum, which is below atmospheric, so  
p1 = −2.6 × 0.491 = −1.28 psi  
The equation on the next line is correct. With the right sign, P2 − P1 = 18.2 − (−1.28) = 19.48 psi. This one sign is in all eight runs.P1 = 2.6 in. Hg × 0.491 = 1.28 psi

Total head: H = (P2 − P1)/γ + (V2² − V1²)/2g + (z2 − z1)

H = (18.2 − 1.28) psi × 144 in²/ft² ÷ 62.3 lbf/ft³ + (7.06² − 4.28²) ft²/s² ÷ 64.4 ft/s² + 1.5 ft

Corrected for Run 4: H = 45.0 + 0.49 + 1.5 = 47.0 ft.  
A quick check you can use in Lab 6: when the suction gauge reads vacuum, the pressure term must be larger than the discharge gauge alone. Here P2 alone is 18.2 psi = 42.1 ft, and you had 39.1 ft. That tells you the sign is reversed.H = 39.1 ft + 0.49 ft + 1.5 ft = 41.1 ft

Water horsepower = γQH/550 = 62.3 lbf/ft³ × 0.0998 ft³/s × 41.1 ft ÷ 550 = 0.465 hp

Brake horsepower = Tn/63025 = 37.1 lbf·in × 1751 rpm ÷ 63025 = 1.031 hp

Efficiency = 0.465 / 1.031 = 0.451 = 45.1%

Scaled to 1750 rpm: Q = 44.8 × (1750/1751) = 44.8 gpm; H = 41.1 × (1750/1751)² = 41.1 ft; BHP = 1.031 × (1750/1751)³ = 1.029 hp

#### Results

*Table 2. Results*

| **Run** | Corrected heads at test speed for Runs 1 to 8: 50.2, 49.9, 48.8, 47.0, 44.8, 42.3, 39.6 and 35.8 ft. Your power, efficiency and scaling all follow correctly from the heads you had, so nothing more comes off here.**Head (ft)** | **Water hp** | **Brake hp** | **Eff. (%)** | **Q, 1750 rpm (gpm)** | **H, 1750 rpm (ft)** | **BHP, 1750 rpm** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------|--------------|-----------------------|----------------------|-------------------|
| 1       | 46.1                                                                                                                                                                                                                              | 0.000        | 0.757        | 0.0          | 0.0                   | 46.0                 | 0.753             |
| 2       | 45.6                                                                                                                                                                                                                              | 0.175        | 0.837        | 20.9         | 15.2                  | 45.5                 | 0.834             |
| 3       | 43.8                                                                                                                                                                                                                              | 0.337        | 0.926        | 36.5         | 30.5                  | 43.7                 | 0.923             |
| 4       | 41.1                                                                                                                                                                                                                              | 0.465        | 1.031        | 45.1         | 44.8                  | 41.1                 | 1.029             |
| 5       | 37.5                                                                                                                                                                                                                              | 0.555        | 1.146        | 48.4         | 58.6                  | 37.6                 | 1.148             |
| 6       | 33.4                                                                                                                                                                                                                              | 0.594        | 1.253        | 47.4         | 70.5                  | 33.5                 | 1.259             |
| 7       | 29.1                                                                                                                                                                                                                              | 0.603        | 1.400        | 43.1         | 82.2                  | 29.2                 | 1.407             |
| 8       | 23.3                                                                                                                                                                                                                              | 0.555        | 1.607        | 34.5         | 94.5                  | 23.4                 | 1.618             |

Very clear plot: each quantity on its own axis, points with a fitted curve, the BEP marked, and the manufacturer's data on it.  
Look at how your head points fall further and further below the manufacturer's as flow goes up. The sign error lowers each head by twice the suction vacuum, which is 4.1 ft at Run 1 and 12.5 ft at Run 8 because the vacuum grows with flow.(picture)

*Figure 2. Head, brake horsepower and efficiency against flow at 1750 rpm. × is the manufacturer's data. The dashed line is the BEP.*

I fitted a second-order polynomial to the efficiency in Excel: y = -0.01288x² + 1.5829x -0.010. The method is exactly right, and you gave all four values. With the heads corrected, the same fit peaks at 70.9 gpm, with 42.3 ft, 1.28 hp and 59.9%.The maximum is at x = −b/2a = 61.4 gpm. The BEP values at 1750 rpm are:

**Flow 61.4 gpm, head 36.7 ft, brake horsepower 1.18 hp, efficiency 48.6%.**

#### Uncertainty

Run 5 is the closest run to my BEP.

Head: 0.25 psi is 0.58 ft and 0.25 in. Hg is 0.28 ft. √(0.58² + 0.28²) = 0.64 ft, and 0.64/37.5 = 1.7%

Flow: 1.0/58.6 = 1.7%

Torque: 0.5/41.3 = 1.2%

Speed: 2/1749 = 0.1%

Efficiency: √(1.7² + 1.7² + 1.2² + 0.1²) = 2.7% of the value, so Full credit. The gauges are carried into head, combined by root-sum-square, and stated in efficiency points. With the corrected heads, Run 6 becomes the run nearest the BEP, and the result is 60.0% ± 1.4 points.48.4% ± 1.3 points.

The head and the flow meter contribute about the same amount and are the largest.

#### Discussion

1\. At my BEP flow of 61.4 gpm the manufacturer's curve gives 45.3 ft and 62.6%. I measured 36.7 ft and 48.6%. The head is 8.6 ft low and the efficiency is 14 points low. This is about ten times my uncertainty, so it cannot be explained by the instruments. The gap also gets bigger as the flow goes up, from about 5 ft at no flow to 13 ft at the last run. \[−2, rubric line 9\] You did the hard part: you saw that the gap was ten times your uncertainty and that it grew with flow. Then you blamed the pump without checking the calculation. A 14-point gap should send you back to the sample calculation first. Your brake horsepower was a clue too: it is close to what the manufacturer's table implies (about 1.1 hp at 60 gpm), so the trouble had to be on the head side.  
Corrected, your head is within 1 ft of the manufacturer's and your efficiency is about 4 points low. That could be ordinary wear and seal drag. It is no reason to replace the impeller.I think the impeller is badly worn, since this pump has been used by students for years, and I would recommend that the school replace it.

2\. I plotted the system curve H = 12 + 0.0046Q² on top of my head curve. Full credit; this follows correctly from your curve. Corrected, the curves cross at 78.7 gpm and 40.5 ft, 11% past the BEP at about 59% efficiency. This pump is a good match, and the loop doesn't need a larger one.They cross at about 69 gpm and 34 ft. Efficiency there is about 48%, which is close to the peak, although the flow is 13% past the BEP. The pump is an acceptable match, but a slightly larger pump would be better for this loop.

3\. The valve should be closed at startup. Brake horsepower is 0.75 hp at zero flow and rises the whole way to 1.62 hp at full flow, so Full credit. The answer is right, it uses your own curve, and you remembered to open the valve before the water overheats.starting closed puts the lowest load on the motor. It should be opened soon after so the water in the pump does not overheat.

**Lab 5 feedback and score**

**Judy Nunez, MET 214 Section 02. Final score: 92 / 100**

*Rubric line numbers match the numbers in the margin comments.*

|     | **Criterion**                   | **Max** | **Points** | **Points off and why**                                                                                                         |
|-----|---------------------------------|---------|------------|--------------------------------------------------------------------------------------------------------------------------------|
| 1   | Format and writing              | 10      | **10**     | No points off.                                                                                                                 |
| 2   | Objective, apparatus, procedure | 10      | **9**      | −1 Procedure slips out of the past tense in two places.                                                                        |
| 3   | Data and sample calculations    | 15      | **15**     | No points off. All eight runs match the bench sheet, every step shown with units. The sign error is charged on line 4 only.    |
| 4   | Results: total head             | 10      | **5**      | −5 Wrong sign on suction pressure: a vacuum reading entered as positive, so all eight heads are low.                           |
| 5   | Results: power and efficiency   | 10      | **10**     | No points off. Follows correctly from your head values.                                                                        |
| 6   | Results: scaling and BEP        | 10      | **10**     | No points off. Follows correctly from your head values; method right.                                                          |
| 7   | Plots                           | 10      | **10**     | No points off.                                                                                                                 |
| 8   | Uncertainty                     | 10      | **10**     | No points off.                                                                                                                 |
| 9   | Discussion                      | 15      | **13**     | −2 Question 1: a head 8.6 ft low and an efficiency 14 points low put down to a worn impeller without checking the calculation. |
|     | **Subtotal**                    | **100** | **92**     |                                                                                                                                |
|     | Late penalty                    |         | **0**      | Submitted Tuesday 11/10 at 5:03 p.m., on time.                                                                                 |
|     | **Final score**                 | **100** | **92**     |                                                                                                                                |

**Note to Judy**

Judy, this is a careful, well-organized report. Every step of your sample calculation is shown with units, your plots are easy to read, and your uncertainty section is complete. One sign caused nearly everything that looks wrong here.

Fix the suction sign first. When the gauge reads vacuum, p1 is negative, and subtracting a negative adds to the head. Lab 6 uses this same calculation, so rework Run 4 with p1 = −1.28 psi and make sure you get 47.0 ft. After that, build the habit of rechecking your own calculation when a result is far outside your uncertainty. You noticed the problem and measured its size, so you were one step from finding it yourself.

## Lab5\_Price\_Jorge\_graded.docx

[Open the file](output/Lab5_Price_Jorge_graded.docx) · Word document, 184 KB

**Lab 5 Report**

Centrifugal Pump Performance

Jorge Price, Team B. Partner: Katherine Reyes. MET 214-02. November 10, 2026

#### Objective

The objective of this lab was to test a centrifugal pump at 1500 rpm, calculate its head, brake horsepower and efficiency, and use the affinity laws to predict how it performs at 1750 rpm so it can be compared to the manufacturer's curve.

#### Apparatus and Procedure

We used pump bench P-2. Water is pulled up from the tank through a 2 in. line, goes through the pump, and returns through a 1.5 in. line with a throttle valve and a flow meter. Suction vacuum was read on PG-211, discharge pressure on PG-214, flow on FT-203, torque on TQ-207 and speed on ST-209.

(picture)

*Figure 1. Bench layout*

1.  Gauge lines were bled and the water temperature was recorded as 70 °F.

2.  This is how a procedure should read: past tense, who did what, and enough detail to repeat the test.I started the pump with the valve closed and set the drive to 1500 rpm.

3.  Katherine recorded the zero-flow readings in less than a minute.

4.  We opened the valve in seven steps, waiting one minute at each step before reading.

5.  The instructor checked and initialed the data sheet and we shut the bench down.

#### Data

*Table 1.* The wattmeter column (JT-205, kW) is missing. No points off, because nothing in this lab depends on it, but copy it from the bench sheet now. Lab 6 uses it.*Bench data, Team B*

| **Run** | **n (rpm)** | **Q (gpm)** | **P1 (in. Hg vac)** | **P2 (psig)** | **T (lbf·in)**                                                                                                                                                                                                                                            |
|---------|-------------|-------------|---------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | 1502        | 0.0         | 1.8                 | 14.5          | 20.1                                                                                                                                                                                                                                                      |
| 2       | 1504        | 13.1        | 1.8                 | 14.3          | 22.3                                                                                                                                                                                                                                                      |
| 3       | 1502        | 25.8        | 2.0                 | 13.8          | 24.8                                                                                                                                                                                                                                                      |
| 4       | 1502        | 38.4        | 2.4                 | 13.0          | 27.8                                                                                                                                                                                                                                                      |
| 5       | 1501        | 50.6        | 2.9                 | 11.9          | \[−2, rubric line 3\] The bench sheet says 30.6 lbf·in for Run 5, not 36.0. The digits were swapped when you copied them. With 30.6, Run 5 gives BHP = 0.729 hp and an efficiency of 57.7% (1.155 hp at 1750 rpm), and it falls right on your curves.36.0 |
| 6       | 1498        | 60.8        | 3.3                 | 10.6          | 33.3                                                                                                                                                                                                                                                      |
| 7       | 1498        | 70.2        | 3.9                 | 9.5           | 37.5                                                                                                                                                                                                                                                      |
| 8       | 1497        | 80.5        | 4.5                 | 8.0           | 42.8                                                                                                                                                                                                                                                      |

#### Sample Calculations

Run 3 (25.8 gpm):

Q = 25.8 gpm / 448.8 gpm per ft³/s = 0.0575 ft³/s

V1 = 0.0575 ft³/s / 0.0233 ft² = 2.47 ft/s V2 = 0.0575 ft³/s / 0.01414 ft² = 4.07 ft/s

Correct sign on the vacuum, and the units are carried all the way through. Your total head is right for all eight runs. Do it the same way in Lab 6.P1 = −2.0 in. Hg × 0.491 psi/in. Hg = −0.98 psi

H = (13.8 psi + 0.98 psi)(144 in²/ft²)/(62.3 lbf/ft³) + (4.07² − 2.47²) ft²/s² / 64.4 ft/s² + 1.5 ft = 34.17 ft + 0.16 ft + 1.5 ft = 35.8 ft

WHP = (25.8 gpm)(35.8 ft)/3960 = 0.233 hp

BHP = (24.8 lbf·in)(1502 rpm)/63,025 = 0.591 hp

Efficiency = 0.233 hp / 0.591 hp = 39.5%

Affinity laws with speed ratio 1750/1502 = 1.165:

Q2 = 25.8 gpm × 1.165 = 30.1 gpm

\[−5, rubric line 6\] Head scales with the square of the speed ratio:  
H2 = 35.8 ft × 1.165² = 48.6 ft  
Flow goes with the ratio, head with the ratio squared, and power with the ratio cubed. You have the other two right.  
Here is a check that catches this. Efficiency is taken as unchanged by scaling, so Q2 × H2 / 3960 / BHP2 must give back your 39.5%. With 41.7 ft it gives 33.9%. With 48.6 ft it gives 39.5%.H2 = 35.8 ft × 1.165 = 41.7 ft

BHP2 = 0.591 hp × 1.165³ = 0.935 hp

#### Results

*Table 2. Results at test speed (left) and at 1750 rpm (right)*

| **Run** | **H (ft)** | **WHP (hp)** | **BHP (hp)** | **Eff. (%)** | **Q (gpm)** | **H (ft)** | **BHP (hp)** |
|---------|------------|--------------|--------------|--------------|-------------|------------|--------------|
| 1       | 37.1       | 0.000        | 0.479        | 0.0          | 0.0         | 43.2       | 0.758        |
| 2       | 36.6       | 0.121        | 0.532        | 22.8         | 15.2        | 42.6       | 0.838        |
| 3       | 35.8       | 0.233        | 0.591        | 39.5         | 30.1        | 41.7       | 0.935        |
| 4       | 34.6       | 0.336        | 0.663        | 50.7         | 44.7        | 40.4       | 1.048        |
| 5\*     | 32.9       | 0.420        | 0.857        | 49.0         | 59.0        | 38.4       | 1.359        |
| 6       | 30.6       | 0.470        | 0.791        | 59.4         | 71.0        | 35.8       | 1.262        |
| 7       | 29.1       | 0.515        | 0.891        | 57.8         | 82.0        | 34.0       | 1.421        |
| 8       | 26.7       | 0.542        | 1.017        | 53.3         | 94.1        | 31.2       | 1.624        |

\* Run 5 does not follow the trend. The torque is higher than in Run 6 even though the flow is lower, and the efficiency drops to 49%. You were right to flag Run 5, to say you left it out of the fits, and to keep it on the plots. The next step is to go back to the bench sheet before you suggest a cause. The wrong number was in your Table 1, and an air bubble had nothing to do with it. Nothing extra comes off here: the misread torque is charged in Table 1, and the 2 points in Discussion question 1 cover both explanations you didn't check.This was probably an air bubble passing through the pump. I left Run 5 out of the efficiency and horsepower curve fits but kept it on the plots.

Every one of your points is about 14% lower than it should be, including the one at zero flow. When all the points are off by the same ratio, look for a missing factor in the calculation. The missing factor here is one more 1.165.(picture)

*Figure 2. Head at 1750 rpm*

(picture)

*Figure 3. Brake horsepower at 1750 rpm*

(picture)

*Figure 4. Efficiency at 1750 rpm*

The second-order trendline for efficiency is y = -0.01157x² + 1.6541x +0.090 and its peak is at 71.5 gpm. BEP at 1750 rpm: Q = 71.5 gpm, Good use of the fit, and all four values are given. Flow, power and efficiency are right. The head follows from the scaling error above; it should be 42.1 ft.H = 36.1 ft, BHP = 1.30 hp, efficiency = 59.2%.

#### Uncertainty

For Run 6, the pressure gauges give 0.58 ft and 0.28 ft, which combine to √(0.58² + 0.28²) = 0.64 ft (2.1%). Flow is 1.0/60.8 = 1.6%, torque is 0.5/33.3 = 1.5% and speed is 2/1498 = 0.1%. The root-sum-square is 3.1%, so the efficiency is Full credit. Complete, correctly combined, stated in points, and the largest contributor is named.59.4% ± 1.8 points. The discharge pressure gauge matters most.

#### Discussion

1\. The manufacturer lists about 43.0 ft and 63.6% at 71.5 gpm. My BEP is 36.1 ft and 59.2%. The efficiency is 4.4 points low, which is larger than the ±1.8 points, and could come from wear and from friction in the seal and bearings. The head is 6.9 ft low, or 16%. That is much more than the gauges can explain. \[−2, rubric line 9\] You worked out that 6.9 ft is much more than the gauges can explain, which is the right test. Then you put it down to the affinity laws without checking. They are approximate, but going from 1500 to 1750 rpm they will not put the head off by 16%. With the square in place, your head at the BEP is 42.1 ft, only 0.9 ft below the manufacturer. That is about your uncertainty once it is scaled to 1750 rpm.  
Your efficiency comparison is sound, and wear and friction are reasonable causes.The affinity laws are only approximate, so some error is expected when going from 1500 to 1750 rpm.

2\. Setting my head curve equal to the system curve gives an operating point of Full credit; this follows correctly from your head curve. With the head corrected, the operating point is 78.6 gpm at 40.4 ft. That is 10% past the BEP at about 59% efficiency, which is still a good match.72 gpm at 36 ft. That is almost exactly at the BEP, so the pump is a very good match for the cooling loop and will run at about 59% efficiency.

3\. Closed. At 1750 rpm the pump needs Full credit. Right answer, backed by your own curve.0.76 hp at zero flow and 1.62 hp with the valve open, so a closed valve makes it easier for the motor to come up to speed. After it is running the valve should be opened before the pump overheats.

**Lab 5 feedback and score**

**Jorge Price, MET 214 Section 02. Final score: 91 / 100**

*Rubric line numbers match the numbers in the margin comments.*

|     | **Criterion**                   | **Max** | **Points** | **Points off and why**                                                                                                                              |
|-----|---------------------------------|---------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Format and writing              | 10      | **10**     | No points off.                                                                                                                                      |
| 2   | Objective, apparatus, procedure | 10      | **10**     | No points off.                                                                                                                                      |
| 3   | Data and sample calculations    | 15      | **13**     | −2 Run 5 torque copied as 36.0 lbf·in; the bench sheet reads 30.6.                                                                                  |
| 4   | Results: total head             | 10      | **10**     | No points off. Correct for all eight runs.                                                                                                          |
| 5   | Results: power and efficiency   | 10      | **10**     | No points off. Relations right; the Run 5 values follow from the misread torque, already charged on line 3.                                         |
| 6   | Results: scaling and BEP        | 10      | **5**      | −5 Head scaled with the speed ratio to the first power instead of squared.                                                                          |
| 7   | Plots                           | 10      | **10**     | No points off.                                                                                                                                      |
| 8   | Uncertainty                     | 10      | **10**     | No points off.                                                                                                                                      |
| 9   | Discussion                      | 15      | **13**     | −2 A head 16% low put down to the affinity laws, and the Run 5 torque put down to an air bubble, without checking either one (2 points cover both). |
|     | **Subtotal**                    | **100** | **91**     |                                                                                                                                                     |
|     | Late penalty                    |         | **0**      | Submitted Tuesday 11/10 at 3:16 p.m., on time.                                                                                                      |
|     | **Final score**                 | **100** | **91**     |                                                                                                                                                     |

**Note to Jorge**

Jorge, your head calculation is correct for all eight runs, with the vacuum sign handled properly and units on every number. Your uncertainty section is complete. I also liked that you flagged Run 5 openly and kept it on the plots instead of quietly dropping it.

Fix the head scaling first: flow goes with the speed ratio, head with its square, power with its cube. Then use the efficiency check in the margin comment whenever you scale results. Your report has two results that looked wrong, Run 5 and the low head. You noticed both, and both times you gave a possible cause without going back to check. The bench sheet would have settled the first in a minute, and the efficiency check would have settled the second. When something looks off in Lab 6, recheck your data and your equation before you explain it.

## Lab5\_Reyes\_Katherine\_graded.docx

[Open the file](output/Lab5_Reyes_Katherine_graded.docx) · Word document, 169 KB

**Centrifugal Pump Performance**

MET 214 Applied Fluid Mechanics, Section 02, Lab 5

Katherine Reyes (Team B, with Jorge Price)

Tested October 27, 2026. Submitted November 9, 2026

#### 1. Objective

The objective was to measure the total head, brake horsepower and efficiency of the Kessler-Dunn KD 1.5x2-7 pump on Bench P-2 at 1500 rpm, scale the results to 1750 rpm with the affinity laws, locate the best efficiency point, and compare the pump with the manufacturer's curve.

#### 2. Apparatus and Procedure

The pump draws from an open tank through 2 in. Schedule 40 pipe (ID 2.067 in.) and discharges through 1.5 in. Schedule 40 pipe (ID 1.610 in.), a throttle valve and a magnetic flow meter back to the tank (Figure 1). Because the tank is below the pump, the suction gauge reads vacuum. The discharge gauge sits 18 in. above the suction gauge. Excellent. You explain why the reading can be used, not just what the instrument is.The motor hangs in a cradle and a torque cell measures its reaction, which equals the shaft torque.

(picture)

*Figure 1. Bench P-2 as tested (redrawn from the bench).*

We bled both gauge lines until no bubbles came out and recorded a water temperature of 70 °F. With valve V-2 closed, Jorge brought the drive up to about 1500 rpm and I read the gauges for the zero-flow run, which took about 40 seconds. We then opened V-2 to reach seven more flows, roughly 9 to 13 gpm apart, ending with the valve wide open. At each flow we waited one minute and then read speed, flow, both gauges, torque and motor input power. Good observation, and it explains why each run needs its own speed ratio.The drive was not adjusted between runs, so the speed fell from 1502 to 1497 rpm as the load went up. Ms. Weber initialed the sheet before shutdown.

#### 3. Data

*Table 1. Measured data, Team B, 1500 rpm nominal*

| **Run** | **n (rpm)** | **Q (gpm)** | **P1 (in. Hg vac)** | **P2 (psig)** | **T (lbf·in)** | **Motor input (kW)** |
|---------|-------------|-------------|---------------------|---------------|----------------|----------------------|
| 1       | 1502        | 0.0         | 1.8                 | 14.5          | 20.1           | 0.45                 |
| 2       | 1504        | 13.1        | 1.8                 | 14.3          | 22.3           | 0.51                 |
| 3       | 1502        | 25.8        | 2.0                 | 13.8          | 24.8           | 0.56                 |
| 4       | 1502        | 38.4        | 2.4                 | 13.0          | 27.8           | 0.62                 |
| 5       | 1501        | 50.6        | 2.9                 | 11.9          | 30.6           | 0.68                 |
| 6       | 1498        | 60.8        | 3.3                 | 10.6          | 33.3           | 0.75                 |
| 7       | 1498        | 70.2        | 3.9                 | 9.5           | 37.5           | 0.83                 |
| 8       | 1497        | 80.5        | 4.5                 | 8.0           | 42.8           | 0.95                 |

#### 4. Sample Calculations (Run 5)

Flow rate and pipe velocities, with A₁ = 0.02330 ft² and A₂ = 0.01414 ft²:

> Q = (50.6 gpm) / (448.8 gpm/(ft³/s)) = 0.1127 ft³/s
>
> V₁ = (0.1127 ft³/s) / (0.02330 ft²) = 4.84 ft/s, V₂ = (0.1127 ft³/s) / (0.01414 ft²) = 7.97 ft/s

Total head. The suction reading is a vacuum, so p₁ is negative:

> H = (p₂ − p₁) / γ + (V₂² − V₁²) / 2g + (z₂ − z₁)
>
> H = (\[11.9 − Correct sign on the vacuum, all three terms kept, and units carried through every step. Use this page as your model for Lab 6.(−2.9 × 0.491)\] lbf/in² × 144 in²/ft²) / (62.3 lbf/ft³) + ((7.97² − 4.84²) ft²/s²) / (2 × 32.2 ft/s²) + 1.50 ft
>
> H = 30.80 + 0.62 + 1.50 = 32.92 ft

Water horsepower, brake horsepower and efficiency:

> WHP = γQH / 550 = (62.3 lbf/ft³ × 0.1127 ft³/s × 32.92 ft) / (550 ft·lbf/s per hp) = 0.420 hp
>
> BHP = Tn / 63,025 = (30.6 lbf·in × 1501 rpm) / (63,025 lbf·in·rpm/hp) = 0.729 hp
>
> η = WHP / BHP = 0.420 / 0.729 = \[−1, rubric line 3\] Too many digits. You show later that this efficiency is good to about ±1.8 points, so 57.7% is all it can support. The extra digits aren't even reproducible: 0.420/0.729 gives 57.6%. Let your uncertainty decide where to round.57.6898 %

Scaling to 1750 rpm, with the speed ratio 1750/1501 = 1.1659:

> Q₁₇₅₀ = 50.6 × 1.1659 = 59.0 gpm
>
> H₁₇₅₀ = 32.92 × 1.1659² = 44.8 ft
>
> BHP₁₇₅₀ = 0.729 × 1.1659³ = 1.155 hp

#### 5. Results

*Table 2. Calculated results at test speed and scaled to 1750 rpm*

| **Run** | **H (ft)** | **WHP (hp)** | **BHP (hp)** | The same applies to this whole column: one decimal place is enough. This is covered by the point already taken in the sample calculation. All the values are correct.**η (%)** | **Q at 1750 (gpm)** | **H at 1750 (ft)** | **BHP at 1750 (hp)** |
|---------|------------|--------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|--------------------|----------------------|
| 1       | 37.06      | 0.000        | 0.479        | 0.0000                                                                                                                                                                         | 0.0                 | 50.3               | 0.758                |
| 2       | 36.64      | 0.121        | 0.532        | 22.7621                                                                                                                                                                        | 15.2                | 49.6               | 0.838                |
| 3       | 35.83      | 0.233        | 0.591        | 39.4735                                                                                                                                                                        | 30.1                | 48.6               | 0.935                |
| 4       | 34.63      | 0.336        | 0.663        | 50.6592                                                                                                                                                                        | 44.7                | 47.0               | 1.048                |
| 5       | 32.92      | 0.420        | 0.729        | 57.6898                                                                                                                                                                        | 59.0                | 44.8               | 1.155                |
| 6       | 30.65      | 0.470        | 0.791        | 59.4185                                                                                                                                                                        | 71.0                | 41.8               | 1.262                |
| 7       | 29.09      | 0.515        | 0.891        | 57.8183                                                                                                                                                                        | 82.0                | 39.7               | 1.421                |
| 8       | 26.68      | 0.542        | 1.017        | 53.3194                                                                                                                                                                        | 94.1                | 36.5               | 1.624                |

(picture)

*Figure 2. Total head at 1750 rpm.*

\[−1, rubric line 7\] The vertical axis says only "Power." It needs the quantity and the unit: "Brake horsepower (hp)." This will matter even more in Lab 6, where a reader could take it for the motor input in kW.(picture)

*Figure 3. Brake horsepower at 1750 rpm.*

(picture)

*Figure 4. Pump efficiency at 1750 rpm.*

A second-order fit to the efficiency data gives η = 0.05 + 1.6585Q − 0.01161Q². Right method, and all four BEP values are correct.Setting the derivative to zero puts the best efficiency point at **71.4 gpm**. From the fitted curves the head there is **42.1 ft**, the brake horsepower is **1.30 hp** and the efficiency is **59.3 %**.

#### 6. Uncertainty

Run 6 is nearest the BEP (71.0 gpm at 1750 rpm). The gauges contribute ±0.25 psi = ±0.58 ft and ±0.25 in. Hg = ±0.28 ft to the head, so

> u_(H) = √(0.58² + 0.28²) = ±0.64 ft, or 2.1 % of 30.6 ft

The other relative uncertainties are flow 1.0/60.8 = 1.6 %, torque 0.5/33.3 = 1.5 % and speed 2/1498 = 0.1 %. Combining them:

> u_(η) / η = √(1.6² + 2.1² + 1.5² + 0.1²) = 3.1 %

The efficiency of Run 6 is therefore Full credit. The statement is clear, in points, and it traces the largest contributor back to a single instrument.59.4 ± 1.8 percentage points. Head is the largest contributor, and nearly all of that is the discharge gauge.

#### 7. Discussion

**Comparison with the manufacturer.** At 71.4 gpm, interpolating in the manufacturer's table gives 43.0 ft and 63.6 %. Our head is 0.9 ft lower. The ±0.64 ft on our head Very good. You scaled the uncertainty along with the head, so your comparison at 1750 rpm is a fair one. You also concluded only what the numbers support: the head difference may not be real, and the efficiency difference is.becomes about ±0.9 ft after scaling by the square of the speed ratio, so the head difference is about the same size as our uncertainty and may not be real. Our efficiency is 4.4 points lower, which is more than twice the ±1.8 points, so that difference is real. Wear at the impeller clearance could cause it, since water leaking back to suction wastes power and also lowers the head a little. Bearing and seal drag also matter more at 1500 rpm than at 1750, because the affinity laws scale all of the power by the cube and friction does not follow that.

**Operating point.** The fit to our head data is H = 50.25 − 0.0105Q − 0.001451Q². Setting it equal to 12 + 0.0046Q² and Correct, and nicely reasoned. The point about fouling moving the pump back toward the BEP is just what a designer would want to know.solving the quadratic gives Q = 78.6 gpm and H = 40.4 ft. The efficiency there is 58.7 %, within one point of the peak, and the flow is 10 % above BEP flow. The pump is a good match. If the loop fouls, the system curve gets steeper and the operating point moves back toward the BEP.

**Starting the pump.** It should be started with the discharge valve closed. Figure 3 shows 0.76 hp at zero flow and 1.62 hp wide open, so a closed start takes less than half the power and keeps the motor current down while it accelerates. The valve should then be opened right away, because with no flow Right answer, and it uses your own figure. One small refinement: a little of the 0.76 hp is lost in the bearings, so "nearly all" is more accurate.all of the 0.76 hp goes into heating the water in the casing.

**Lab 5 feedback and score**

**Katherine Reyes, MET 214 Section 02. Final score: 98 / 100**

*Rubric line numbers match the numbers in the margin comments.*

|     | **Criterion**                   | **Max** | **Points** | **Points off and why**                                       |
|-----|---------------------------------|---------|------------|--------------------------------------------------------------|
| 1   | Format and writing              | 10      | **10**     | No points off.                                               |
| 2   | Objective, apparatus, procedure | 10      | **10**     | No points off.                                               |
| 3   | Data and sample calculations    | 15      | **14**     | −1 Efficiency reported to four decimal places.               |
| 4   | Results: total head             | 10      | **10**     | No points off.                                               |
| 5   | Results: power and efficiency   | 10      | **10**     | No points off.                                               |
| 6   | Results: scaling and BEP        | 10      | **10**     | No points off.                                               |
| 7   | Plots                           | 10      | **9**      | −1 Figure 3 vertical axis has no unit and says only "Power." |
| 8   | Uncertainty                     | 10      | **10**     | No points off.                                               |
| 9   | Discussion                      | 15      | **15**     | No points off.                                               |
|     | **Subtotal**                    | **100** | **98**     |                                                              |
|     | Late penalty                    |         | **0**      | Submitted Monday 11/9, on time.                              |
|     | **Final score**                 | **100** | **98**     |                                                              |

**Note to Katherine**

Katherine, this is excellent work. Your head, power, scaling and BEP are all correct, and the sample calculation is easy to follow. The best part is the discussion: you scaled the head uncertainty to 1750 rpm before comparing, and you said plainly which difference is real and which may not be.

There is little to fix. First, round your results to match their uncertainty; with ±1.8 points, one decimal place is plenty. Second, label every axis with the quantity and its unit. For Lab 6, where motor input and shaft power appear together, say which power you mean each time.

## Lab5\_Sanchez\_Tunde\_graded.docx

[Open the file](output/Lab5_Sanchez_Tunde_graded.docx) · Word document, 137 KB

**LAB 5: CENTRIFUGAL PUMP PERFORMANCE**

Tunde Sanchez, Team A (with Judy Nunez)

MET 214 Applied Fluid Mechanics, Section 02, November 10, 2026

#### 1. Objective

This experiment determined the performance curves of the KD 1.5x2-7 centrifugal pump at 1750 rpm. The goals were to calculate head, power and efficiency at eight flow rates, to identify the best efficiency point, and to compare the pump with the manufacturer's published data.

#### 2. Apparatus and Procedure

Bench P-2 circulates water from a supply tank through the pump, a throttle valve and a flow meter, and back to the tank. A vacuum gauge (PG-211) reads the suction pressure in the 2 in. pipe and a pressure gauge (PG-214), mounted 18 in. higher, reads the discharge pressure in the 1.5 in. pipe. A torque cell on the motor cradle, a tachometer and a wattmeter on the drive input complete the instruments.

(picture)

\[−1, rubric line 1\] Your tables are numbered but your two figures are not. This should be "Figure 1" and the pump curves "Figure 2." Then you can refer to them by number in the text.*Bench P-2, after the figure in the lab handout*

Judy and I filled the tank to the mark and bled the gauge lines. The motor was started against a closed throttle valve and the drive was set for 1750 rpm. We recorded the closed-valve reading quickly, then opened the valve a little at a time and took seven more sets of readings. One of us held the valve while the other read the gauges after a one-minute wait. Good. You noticed the speed change and explained why it matters.Speed was measured at every point because it dropped by about 7 rpm from the first run to the last. The last set was taken with the valve fully open.

#### 3. Data

*Table 1: Raw data, Team A, October 27, 2026*

| **Run** | **n (rpm)** | **Q (gpm)** | **P1 (in. Hg vac)** | **P2 (psig)** | **T (lbf·in)** | **Motor input (kW)** |
|---------|-------------|-------------|---------------------|---------------|----------------|----------------------|
| 1       | 1753        | 0.0         | 1.8                 | 20.2          | 27.2           | 0.71                 |
| 2       | 1752        | 15.2        | 1.9                 | 20.0          | 30.1           | 0.78                 |
| 3       | 1752        | 30.5        | 2.2                 | 19.3          | 33.3           | 0.87                 |
| 4       | 1751        | 44.8        | 2.6                 | 18.2          | 37.1           | 0.95                 |
| 5       | 1749        | 58.6        | 3.2                 | 16.8          | 41.3           | 1.05                 |
| 6       | 1747        | 70.4        | 3.9                 | 15.2          | 45.2           | 1.16                 |
| 7       | 1747        | 82.1        | 4.6                 | 13.5          | 50.5           | 1.29                 |
| 8       | 1746        | 94.3        | 5.5                 | 11.2          | 58.0           | 1.48                 |

#### 4. Sample Calculations

Run 5 is used for the sample calculation.

> V₁ = Q / A₁ = (58.6 gpm / 448.8) / (0.02330 ft²) = 5.60 ft/s V₂ = Q / A₂ = (58.6 gpm / 448.8) / (0.01414 ft²) = 9.23 ft/s

The suction gauge reads below atmospheric, so the suction pressure is −3.2 in. Hg × 0.491 = −1.57 psi.

> H = (Correct. The vacuum is negative, all three terms are kept, and the units are carried through. Your total head is right for all eight runs. Use this same setup in Lab 6.\[16.8 − (−1.57)\] psi × 144 in²/ft²) / (62.3 lbf/ft³) + ((9.23² − 5.60²) ft²/s²) / (2(32.2) ft/s²) + 1.5 ft = 44.8 ft
>
> WHP = QH / 3960 = (58.6 gpm × 44.8 ft) / (3960 gpm·ft/hp) = 0.663 hp

Brake horsepower was found from the measured power input:

> \[−5, rubric line 5\] This is the electrical power going into the drive. Brake horsepower is the power at the pump shaft, after the drive and motor losses, and it comes from torque and speed:  
> BHP = T n / 63,025 = (41.3 lbf·in × 1749 rpm) / 63,025 = 1.146 hp  
> The torque is in your Table 1, but you never used it. For Run 5 the pump efficiency is then 0.663/1.146 = 57.8%.  
> This is the most important thing to get straight before Lab 6, which uses the wattmeter and the torque cell together.BHP = 1.05 kW × 1.341 hp/kW = 1.408 hp
>
> η = WHP / BHP = (0.663 hp) / (1.408 hp) = What you have here is the overall efficiency of the pump, motor and drive together. It is a real and useful number, but it is not pump efficiency. Keep it for Lab 6. At this run the motor and drive together pass on 1.146/1.408 = 81% of the input to the shaft.0.471 = 47.1 %

Affinity laws, from 1749 rpm to 1750 rpm:

> Q₂ = 58.6(1750/1749) = 58.6 gpm, H₂ = 44.8(1750/1749)² = 44.9 ft, BHP₂ = 1.408(1750/1749)³ = 1.410 hp

#### 5. Results

*Table 2: Calculated results*

[TABLE]

*Table 3: Results corrected to 1750 rpm*

| **Run** | **Q (gpm)** | **H (ft)** | **BHP (hp)** | **η (%)** |
|---------|-------------|------------|--------------|-----------|
| 1       | 0.0         | 50.1       | 0.947        | 0.0       |
| 2       | 15.2        | 49.8       | 1.042        | 18.3      |
| 3       | 30.5        | 48.7       | 1.163        | 32.2      |
| 4       | 44.8        | 47.0       | 1.272        | 41.7      |
| 5       | 58.6        | 44.9       | 1.410        | 47.1      |
| 6       | 70.5        | 42.4       | 1.564        | 48.3      |
| 7       | 82.2        | 39.7       | 1.739        | 47.4      |
| 8       | 94.5        | 36.0       | 1.998        | 42.9      |

Well-made plot: each quantity on its own axis with units, points with fitted curves, the BEP marked, and the manufacturer's data on it.(picture)

*Pump curves with manufacturer's data*

The efficiency data were fitted with a second-order curve, η = -0.00958Q² + 1.3628Q -0.124, which Right method, and all four values are given. With shaft power, the BEP is 70.9 gpm, 42.3 ft, 1.28 hp and 59.9%.peaks at Q = 71.1 gpm. The best efficiency point is 71.1 gpm, 42.3 ft, 1.59 hp and 48.4 %.

#### 6. Uncertainty

The run nearest the BEP is Run 6. The discharge gauge is good to ±0.25 psi (0.58 ft) and the suction gauge to ±0.25 in. Hg (0.28 ft), so the head is uncertain by 0.58 + 0.28 = 0.86 ft, or 2.0 % of 42.3 ft. The flow is uncertain by 1.0/70.4 = 1.4 % and the power by 0.01/1.16 = 0.9 %. \[−4, rubric line 8\] The handout asks for a root-sum-square. Independent errors rarely all go the same way at once, so adding them straight overstates the uncertainty. You added the two gauges the same way; it is the same mistake, so it is charged once. With your numbers:  
Head: √(0.58² + 0.28²) = 0.64 ft, or 1.5%  
Efficiency: √(1.5² + 1.4² + 0.9²) = 2.2%, or ±1.1 points  
Using torque (0.5/45.2 = 1.1%) and speed (0.1%) for the power gives 2.4%, or ±1.4 points on 60.0%. You did convert both gauges to feet, state the result in points, and name the largest contributor.Adding these gives 2.0 + 1.4 + 0.9 = 4.3 %. The efficiency is 48.3 % ± 2.1 percentage points. Head contributes the most.

#### 7. Discussion

Question 1. At 71.1 gpm the manufacturer gives 43.1 ft and 63.6 %. The measured head of 42.3 ft is only 0.8 ft lower, close to the uncertainty of 0.9 ft, so the head agrees well. The measured efficiency is 15 points lower, far more than 2.1 points. Because the head agrees, the pump itself seems to be in good condition. The extra loss must be on the power side, for example in the motor and the drive, which get warm during the test. \[−1, rubric line 9\] The first half of your reasoning is very good. The head agrees, so the loss must be on the power side, in the motor and drive. That is exactly where it is, which is why only 1 point comes off. But pump efficiency doesn't include the motor at all, so a better motor wouldn't change the manufacturer's number. That should have sent you back to check how you got BHP.  
With shaft power, your efficiency is 59.9%, about 4 points below the manufacturer. That is still more than the ±1.4 points, so it is a real difference. Wear and seal drag are likely causes.The manufacturer probably tests with a much more efficient motor than the one on this bench.

Question 2. The system curve was drawn over the head curve and the two cross at Full credit. Correct operating point, compared with your BEP. The pump efficiency there is about 59% once shaft power is used.79 gpm and 40.5 ft. This is 11 % above the BEP flow, where the efficiency is still 48 %. The pump is a good match for the loop.

Question 3. The pump should be started with the valve closed. The power curve starts at 0.95 hp with no flow and climbs to 2.00 hp at 94.5 gpm, so Full credit. The shape of your curve gives the right answer. On a shaft-power basis the values are 0.75 hp at zero flow and 1.62 hp wide open.a closed valve keeps the starting load as small as possible. The valve should not be left closed, since the water in the casing would heat up.

**Lab 5 feedback and score**

**Tunde Sanchez, MET 214 Section 02. Final score: 89 / 100**

*Rubric line numbers match the numbers in the margin comments.*

|     | **Criterion**                   | **Max** | **Points** | **Points off and why**                                                                                            |
|-----|---------------------------------|---------|------------|-------------------------------------------------------------------------------------------------------------------|
| 1   | Format and writing              | 10      | **9**      | −1 The two figures have captions but no numbers.                                                                  |
| 2   | Objective, apparatus, procedure | 10      | **10**     | No points off.                                                                                                    |
| 3   | Data and sample calculations    | 15      | **15**     | No points off. All eight runs match the bench sheet, every step shown. The power error is charged on line 5 only. |
| 4   | Results: total head             | 10      | **10**     | No points off. Correct for all eight runs.                                                                        |
| 5   | Results: power and efficiency   | 10      | **5**      | −5 Brake horsepower taken from the electrical input to the drive instead of shaft torque and speed.               |
| 6   | Results: scaling and BEP        | 10      | **10**     | No points off. Exponents and fit are right; values follow from your BHP.                                          |
| 7   | Plots                           | 10      | **10**     | No points off.                                                                                                    |
| 8   | Uncertainty                     | 10      | **6**      | −4 Uncertainties added directly instead of combined by root-sum-square.                                           |
| 9   | Discussion                      | 15      | **14**     | −1 Question 1: low efficiency put down to the manufacturer's motor without checking how BHP was found.            |
|     | **Subtotal**                    | **100** | **89**     |                                                                                                                   |
|     | Late penalty                    |         | **0**      | Submitted Tuesday 11/10 at 5:38 p.m., on time.                                                                    |
|     | **Final score**                 | **100** | **89**     |                                                                                                                   |

**Note to Tunde**

Tunde, your total head is correct for all eight runs, your plots are clear, and your operating point is right. In question 1 you reasoned that since the head agreed, the missing efficiency had to be on the power side. That is good engineering thinking, and it led you to the right place.

Fix the brake horsepower first. Shaft power comes from torque and speed, BHP = Tn/63,025. The wattmeter reads what goes into the drive, before the motor and drive losses. Lab 6 uses both numbers, so be sure you can say which is which. Rework Run 5 and check that you get 1.146 hp and 57.8%. Next, combine uncertainties by root-sum-square instead of adding them.

## MET214-02\_Lab5\_section\_workbook.xlsx

[Open the file](output/MET214-02_Lab5_section_workbook.xlsx) · Excel workbook, 14 KB

**Sheet: Team A 1750 rpm**

| MET 214-02  Lab 5 bench sheet, Bench P-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Team | A: Judy Nunez, Tunde Sanchez |   |   |   |   |   |   |
| Date / start | Tue 10/27/2026, 6:20 p.m. |   |   |   |   |   |   |
| Nominal speed | 1750 rpm |   |   |   |   |   |   |
| Water temp | 70 °F |   |   |   |   |   |   |
| Checked | CW 10/27 |   |   |   |   |   |   |
| Run | n, rpm<br>ST-209 | Q, gpm<br>FT-203 | P1, in. Hg vac<br>PG-211 | P2, psig<br>PG-214 | T, lbf·in<br>TQ-207 | Input, kW<br>JT-205 | Notes |
| 1 | 1753 | 0 | 1.8 | 20.2 | 27.2 | 0.71 |   |
| 2 | 1752 | 15.2 | 1.9 | 20 | 30.1 | 0.78 |   |
| 3 | 1752 | 30.5 | 2.2 | 19.3 | 33.3 | 0.87 |   |
| 4 | 1751 | 44.8 | 2.6 | 18.2 | 37.1 | 0.95 |   |
| 5 | 1749 | 58.6 | 3.2 | 16.8 | 41.3 | 1.05 |   |
| 6 | 1747 | 70.4 | 3.9 | 15.2 | 45.2 | 1.16 |   |
| 7 | 1747 | 82.1 | 4.6 | 13.5 | 50.5 | 1.29 | P1 swinging about ±0.2, read mid-swing |
| 8 | 1746 | 94.3 | 5.5 | 11.2 | 58 | 1.48 | V-2 full open. P1 swinging |

**Sheet: Team B 1500 rpm**

| MET 214-02  Lab 5 bench sheet, Bench P-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Team | B: Katherine Reyes, Jorge Price |   |   |   |   |   |   |
| Date / start | Tue 10/27/2026, 7:15 p.m. |   |   |   |   |   |   |
| Nominal speed | 1500 rpm |   |   |   |   |   |   |
| Water temp | 70 °F |   |   |   |   |   |   |
| Checked | CW 10/27 |   |   |   |   |   |   |
| Run | n, rpm<br>ST-209 | Q, gpm<br>FT-203 | P1, in. Hg vac<br>PG-211 | P2, psig<br>PG-214 | T, lbf·in<br>TQ-207 | Input, kW<br>JT-205 | Notes |
| 1 | 1502 | 0 | 1.8 | 14.5 | 20.1 | 0.45 | about 40 s at zero flow |
| 2 | 1504 | 13.1 | 1.8 | 14.3 | 22.3 | 0.51 |   |
| 3 | 1502 | 25.8 | 2 | 13.8 | 24.8 | 0.56 |   |
| 4 | 1502 | 38.4 | 2.4 | 13 | 27.8 | 0.62 |   |
| 5 | 1501 | 50.6 | 2.9 | 11.9 | 30.6 | 0.68 |   |
| 6 | 1498 | 60.8 | 3.3 | 10.6 | 33.3 | 0.75 |   |
| 7 | 1498 | 70.2 | 3.9 | 9.5 | 37.5 | 0.83 |   |
| 8 | 1497 | 80.5 | 4.5 | 8 | 42.8 | 0.95 | V-2 full open |

**Sheet: Team C 1250 rpm**

| MET 214-02  Lab 5 bench sheet, Bench P-2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Team | C: Stephen Fontenot, Frank Lucas |   |   |   |   |   |   |
| Date / start | Tue 10/27/2026, 8:05 p.m. |   |   |   |   |   |   |
| Nominal speed | 1250 rpm |   |   |   |   |   |   |
| Water temp | 70 °F |   |   |   |   |   |   |
| Checked | CW 10/27 |   |   |   |   |   |   |
| Run | n, rpm<br>ST-209 | Q, gpm<br>FT-203 | P1, in. Hg vac<br>PG-211 | P2, psig<br>PG-214 | T, lbf·in<br>TQ-207 | Input, kW<br>JT-205 | Notes |
| 1 | 1252 | 0 | 1.8 | 9.6 | 14.2 | 0.27 |   |
| 2 | 1252 | 10.9 | 1.8 | 9.5 | 15.8 | 0.3 |   |
| 3 | 1251 | 21.6 | 2 | 9.1 | 17.5 | 0.33 |   |
| 4 | 1251 | 32.3 | 2.2 | 8.5 | 19.4 | 0.37 | re-read after gauge line re-bled |
| 5 | 1251 | 41.8 | 2.5 | 7.8 | 21.4 | 0.4 |   |
| 6 | 1250 | 50.5 | 2.8 | 7 | 23.9 | 0.45 |   |
| 7 | 1248 | 58.9 | 3.2 | 6 | 26.4 | 0.5 |   |
| 8 | 1246 | 67.2 | 3.7 | 5 | 30.1 | 0.56 | V-2 full open |

**Sheet: Submissions**

| Lab 5 submissions, Section 02 (course site export 11/12/2026) |   |   |   |
|---|---|---|---|
| Due Tue 11/10/2026 6:00 PM |   |   |   |
| Student | Team | File | Submitted |
| Fontenot, Stephen | C | Lab5\_Fontenot\_Stephen.docx | 2026-11-11 14:41 |
| Lucas, Frank | C | Lab5\_Lucas\_Frank.docx | 2026-11-08 19:52 |
| Nunez, Judy | A | Lab5\_Nunez\_Judy.docx | 2026-11-10 17:03 |
| Price, Jorge | B | Lab5\_Price\_Jorge.docx | 2026-11-10 15:16 |
| Reyes, Katherine | B | Lab5\_Reyes\_Katherine.docx | 2026-11-09 21:20 |
| Sanchez, Tunde | A | Lab5\_Sanchez\_Tunde.docx | 2026-11-10 17:38 |

**Sheet: Scores**

| MET 214-02  Lab 5 scores |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Student | 1 Format and writing | 2 Objective, apparatus, procedure | 3 Data and sample calcs | 4 Total head | 5 Power and efficiency | 6 Scaling and BEP | 7 Plots | 8 Uncertainty | 9 Discussion | Subtotal | Late (points off) | Final |
| Max | 10 | 10 | 15 | 10 | 10 | 10 | 10 | 10 | 15 | 100 |   |   |
| Fontenot, Stephen | 5 | 3 | 9 | 3 | 10 | 8 | 2 | 0 | 10 | 50 | 10 | 40 |
| Lucas, Frank | 10 | 6 | 13 | 8 | 10 | 10 | 9 | 8 | 10 | 84 | 0 | 84 |
| Nunez, Judy | 10 | 9 | 15 | 5 | 10 | 10 | 10 | 10 | 13 | 92 | 0 | 92 |
| Price, Jorge | 10 | 10 | 13 | 10 | 10 | 5 | 10 | 10 | 13 | 91 | 0 | 91 |
| Reyes, Katherine | 10 | 10 | 14 | 10 | 10 | 10 | 9 | 10 | 15 | 98 | 0 | 98 |
| Sanchez, Tunde | 9 | 10 | 15 | 10 | 5 | 10 | 10 | 6 | 14 | 89 | 0 | 89 |
