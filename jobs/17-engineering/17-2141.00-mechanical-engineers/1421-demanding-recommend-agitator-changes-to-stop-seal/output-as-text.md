# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AG-300\_Agitator\_Calculations.xlsx

[Open the file](output/AG-300_Agitator_Calculations.xlsx) · Excel workbook, 1.4 MB

**Sheet: Summary**

| AG-301 / 302 / 303 agitator calculations, ticket ENG-26-0418 |   |   |   |   |
|---|---|---|---|---|
| Bridesburg Catalyst &amp; Silica Co., Building 12. Goes with the recommendation report. Dates count from 10 Aug 2026. |   |   |   |   |
| Result | Value | Limit | Check | Where |
| Speed HD-70 needs at new solids (x\_new), rpm | 76.0181 |   |   | Suspension A |
| AG-302 true speed when the HMI says 72, rpm | 77.9792 |   |   | Speeds |
| AG-302 critical today, 18 wt%, rpm | 76.4633 |   |   | Rotor |
| AG-302 today, speed / critical | 1.0198 | 0.65 | FAIL | Rotor |
| AG-302 after C1 + A4 + fins, critical at new solids (x\_new), rpm | 108.147 |   |   | Rotor |
| speed / critical at set speed | 0.7027 | 0.8 | PASS | Rotor |
| seal runout expected, in TIR | 0.0242 | 0.03 | PASS | Runout |
| AG-301 after C1 + A4, speed / critical at set speed | 0.6463 | 0.65 | PASS | Rotor |
| AG-303 as it is, speed / critical at set speed | 0.6435 | 0.65 | PASS | Rotor |
| seal runout expected, in TIR | 0.0193 | 0.03 | PASS | Runout |
| AG-303 reducer input at set speed, rpm | 2378.8 | 2400 | PASS | Speeds |
| Motor power at set speed, new solids, hp | 8.7165 | 10 | PASS | Suspension C |
| Motor current at set speed, new solids, A | 11.603 | 12.8 | PASS | Suspension C |
| Output torque at set speed, in-lb | 6866.97 | 11300 | PASS | Suspension C |
| Fall shutdown, shifts for AG-302 | 5 | 5 | PASS | Schedule and cost |
| Order value, phase 1, \$ | 50500 |   |   | Schedule and cost |
| How to use it |   |   |   |   |
| Yellow cells with blue text are inputs, with their source on the Inputs sheet. Everything else is a formula. |   |   |   |   |
| To try the next change, go to the last row of the Rotor sheet, WHAT-IF, and type a mount stiffness, overhang, impeller weight, shaft size, SG and speed. |   |   |   |   |
| For a new solids loading or impeller size, change x\_new on Inputs, read the new speed on Suspension, then type it into N\_set on Inputs. All the checks follow. |   |   |   |   |
| Hist\_data is the historian export with the temperature columns dropped and a batch-start flag added. Nothing was deleted or smoothed. 19 blank readings on 14 March are blank in the original. |   |   |   |   |
| Limits of the model: first bending mode only, support as a rotation spring, linear. It matches the 2011 vendor figure and the June bump tests to about 2%. Runout is scaled from four teardown readings, so read it as plus or minus 25%. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = typed input. Everything else in the workbook is a formula. Change it here and it carries through. |   |   |   |
| Quantity | Value | Unit | Where it came from |
| Materials and constants |   |   |   |
| Elastic modulus, 316L at 150 F | 28000000 | psi | Handbook value, room temp 28.3e6 falling slightly at 150 F   \[E\_mod\] |
| Density, 316L | 0.29 | lb/in3 | Handbook. Gives 583 lb for the 160 in extension, drawing BOM says 585   \[rho\_s\] |
| Density, water | 0.0361 | lb/in3 | Handbook   \[rho\_w\] |
| Gravity | 386.09 | in/s2 | \[g\_in\] |
| Agitator geometry |   |   |   |
| Low speed shaft bearing span | 18 | in | DWG 300-M-014 sht 1, 3   \[a\_span\] |
| Low speed shaft diameter (bearing to coupling) | 4 | in | DWG; RA-40 takes no larger   \[d\_ls\] |
| Impeller centerline above floor | 56 | in | DWG note 8   \[h\_imp\] |
| Impeller diameter, present | 60 | in | DWG   \[D\_imp\] |
| Impeller power number, KH-3 | 0.3 |   | KMS-11-0387; same for all KH-3 (Kestrel note 5)   \[Np\] |
| Impeller, 60 in standard | 212 | lb | DWG sht 2 BOM   \[W\_std\] |
| Impeller, 60 in heavy wear (on AG-302 since Apr 2026) | 262 | lb | WO-23863 pack list. The data sheet still says 212   \[W\_hvy\] |
| Stabilizer fin set (B6) | 28 | lb | Kestrel letter   \[W\_fin\] |
| Coupling, both halves | 76 | lb | 2 x 38 lb, DWG sht 2 BOM   \[W\_cpl\] |
| Normal full level | 168 | in | DWG   \[lvl\_n\] |
| Drive |   |   |   |
| Motor speed at 60 Hz | 1750 | rpm | KMS-11-0387. Historian and HMI use the same constant   \[n\_mot\] |
| Reducer ratio, AG-301 and AG-303 (and the PLC block in all three) | 31.3 | :1 | KMS-11-0387; MOC-2025-031 sect. 2   \[R\_old\] |
| Reducer ratio, AG-302 since 14 Jan 2026 | 28.9 | :1 | WO-23745, nameplate s/n 08-0221, surplus unit from Bldg 9   \[R\_302\] |
| Reducer max input speed | 2400 | rpm | KMS-11-0387   \[n\_inmax\] |
| Reducer output torque rating | 11300 | in-lb | KMS-11-0387. Assumed to hold for the 28.9:1 unit, same frame   \[T\_max\] |
| Allowable bending moment at lower output bearing | 60000 | in-lb | KMS-11-0387   \[M\_max\] |
| Motor rating (1.0 SF on VFD) | 10 | hp | KMS-11-0387   \[HP\_mot\] |
| Motor full load current | 12.8 | A | KMS-11-0387   \[FLA\] |
| Reducer efficiency | 0.95 |   | KMS-11-0387   \[eff\] |
| Process |   |   |   |
| Liquid SG | 1.06 |   | Trial workbook, Materials tab   \[SG\_liq\] |
| HD-70 wetted bead density | 2.4 | g/cc | Trial workbook, Materials tab   \[SG\_hd\] |
| MS-40 wetted particle density | 1.72 | g/cc | Trial workbook, Materials tab   \[SG\_ms\] |
| HD-70 solids today | 0.18 | wt frac | Trial, production plan   \[x\_now\] |
| HD-70 solids from 2 Nov 2026 | 0.25 | wt frac | Production plan, Meridian, fixed   \[x\_new\] |
| Shaft speed that clears the floor, HD-70 at 18 wt% | 72 | rpm | Trial runs 10 and 12 in TK-303, strobe on the shaft (true speed). 70 rpm left grains resting 3-4 s   \[N\_js18\] |
| Zwietering solids exponent | 0.13 |   | Zwietering (1958), standard correlation   \[n\_X\] |
| Zwietering diameter exponent | -0.85 |   | Same   \[n\_D\] |
| Vibration and seal |   |   |   |
| Damping, AG-302 in water | 0.07 | of crit. | KRE 26-118 sect. 4   \[z\_stool\] |
| Damping, bridge mounted unit in water | 0.06 | of crit. | KRE 26-118 sect. 4, AG-303   \[z\_brg\] |
| Seal runout found on AG-302 at HMI 72 (highest of 4) | 0.086 | in TIR | Penn-Jersey Q-26-2207 teardown table (range .078 to .086)   \[TIR\_ref\] |
| PJ-200 runout limit | 0.03 | in TIR | Penn-Jersey Q-26-2207   \[TIR\_lim\] |
| PJ-440 runout limit | 0.04 | in TIR | Penn-Jersey Q-26-2207   \[TIR\_440\] |
| Design limit, running speed / critical, plain impeller | 0.65 |   | Common mixer practice, confirm with Kestrel. AG-303 ran ten years inside it   \[r\_bare\] |
| Design limit, running speed / critical, with stabilizer fins | 0.8 |   | Common mixer practice, confirm with Kestrel   \[r\_fin\] |
| Support stiffness |   |   |   |
| Kestrel bridge C1, rotation at reducer base, weaker axis | 60000000 | in-lb/rad | Kestrel letter note 2 (frame model)   \[k\_C1\] |
| Gussets and repad, weaker axis | 20000000 | in-lb/rad | M. Myers e-mail 7 Aug 2026   \[k\_gus\] |
| Dial at stool top under 150 lb pull at hub | 0.06 | in | KRE 26-118 App. A   \[dial\] |
| Dial height above nozzle face | 16 | in | KRE 26-118 App. A   \[dial\_h\] |
| Pull at hub | 150 | lb | KRE 26-118 App. A   \[pull\] |
| Recommended HD-70 set speed at 25 wt% | 76 | rpm | Result of the Suspension sheet, rounded. Drives the checks   \[N\_set\] |
| MS-40 set speed | 56 | rpm | Production plan, since 2011; trial shows clear at 50   \[N\_ms\] |
| Names in \[brackets\] are the Excel range names used in the formulas. |   |   |   |

**Sheet: Speeds**

| HMI speed against true shaft speed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The PLC computes rpm = Hz x (1750/60) / 31.3 for all three. AG-302 has had a 28.9:1 reducer since 14 Jan 2026. |   |   |   |   |   |   |
| HMI reading | VFD output, Hz | AG-301/303 true, rpm | AG-302 true, rpm | AG-302 1x, Hz | AG-302 input, rpm | AG-301/303 input, rpm |
| 52 | 55.8034 | 52 | 56.3183 | 0.9386 | 1627.6 | 1627.6 |
| 56 | 60.096 | 56 | 60.6505 | 1.0108 | 1752.8 | 1752.8 |
| 72 | 77.2663 | 72 | 77.9792 | 1.2997 | 2253.6 | 2253.6 |
| 74 | 79.4126 | 74 | 80.1453 | 1.3358 | 2316.2 | 2316.2 |
| Proof |   |   |   |   |   |   |
| 1x peak measured on AG-302 at HMI 72, Hz (KRE) | 1.3 | 78 | rpm true. Analyser resolution 0.0125 Hz = 0.75 rpm, so 72 rpm (1.20 Hz) is ruled out |   |   |   |
| 1x peak measured on AG-303 at HMI 72, Hz (KRE) | 1.2 | 72 | rpm true. Same VFD output, 77.3 Hz |   |   |   |
| Ratio of the two peaks | 1.0833 | 1.083 | ratio of the two gearboxes |   |   |   |
| Settings needed for a wanted true speed |   |   |   |   |   |   |
| Wanted | True speed, rpm | Ratio | VFD output, Hz | Reducer input, rpm | Under 2,400? | Old HMI block would read |
| AG-301, MS-40 | 56 | 31.3 | 60.096 | 1752.8 | PASS | 56 |
| AG-301, VFD cap now | 56.8 | 31.3 | 60.9545 | 1777.84 | PASS | 56.8 |
| AG-302, MS-40 | 56 | 28.9 | 55.488 | 1618.4 | PASS | 51.7061 |
| AG-302, VFD cap now | 56.5 | 28.9 | 55.9834 | 1632.85 | PASS | 52.1677 |
| AG-302, HD-70 25 wt% | 76 | 28.9 | 75.3051 | 2196.4 | PASS | 70.1725 |
| AG-302, HMI upper stop | 78 | 28.9 | 77.2869 | 2254.2 | PASS | 72.0192 |
| AG-303, HD-70 25 wt% | 76 | 31.3 | 81.5589 | 2378.8 | PASS | 76 |
| AG-303, HMI upper stop | 76.5 | 31.3 | 82.0954 | 2394.45 | PASS | 76.5 |
| AG-302, HD-70 transfer below 80 in | 60 | 28.9 | 59.4514 | 1734 | PASS | 55.3994 |
| AG-303, HD-70 transfer below 80 in | 60 | 31.3 | 64.3886 | 1878 | PASS | 60 |
| AG-302, MS-40 transfer below 80 in | 50 | 28.9 | 49.5429 | 1445 | PASS | 46.1661 |
| AG-301, MS-40 transfer below 80 in | 50 | 31.3 | 53.6571 | 1565 | PASS | 50 |
| Highest true speed the reducer input allows, AG-301/303 | 76.6773 |   |   |   |   |   |
| Highest true speed the reducer input allows, AG-302 | 83.045 |   |   |   |   |   |
| Highest true speed 10 hp allows at 25 wt% | 79.5609 |   |   |   |   |   |

**Sheet: Suspension**

| Speed, power, torque and current: what HD-70 at 25 wt% needs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A. Speed needed, scaled from the July 2025 trial |   |   |   |   |   |   |   |   |   |
|   | 18 wt% (today) | 25 wt% (Nov) |   |   |   |   |   |   |   |
| Solids, wt fraction | 0.18 | 0.25 |   |   |   |   |   |   |   |
| Slurry SG | 1.1784 | 1.232 |   |   |   |   |   |   |   |
| X, solids per 100 liquid by weight | 21.9512 | 33.3333 |   |   |   |   |   |   |   |
| Speed to clear the floor, 60 in impeller, rpm | 72 | 76.0181 |   |   |   |   |   |   |   |
| Speed-up over today | 1 | 1.0558 |   |   |   |   |   |   |   |
| Zwietering tested up to about X = 20. At X = 33 this is an extrapolation, so the report asks for one 25 wt% proving batch in TK-303 before November. |   |   |   |   |   |   |   |   |   |
| B. Impeller sizes at 25 wt% HD-70 |   |   |   |   |   |   |   |   |   |
| Impeller | Dia, in | Weight, lb | Speed needed, rpm | Shaft power, hp | Motor power, hp | Output torque, in-lb | Motor OK? | Reducer OK? | Lead, wk |
| B1  54 in | 54 | 172 | 83.1402 | 6.4013 | 6.7382 | 4852.58 | PASS | PASS | 12 |
| Present 60 in, heavy | 60 | 262 | 76.0181 | 8.2866 | 8.7227 | 6870.25 | PASS | PASS | 0 |
| B4  66 in | 66 | 268 | 70.1025 | 10.4662 | 11.017 | 9409.54 | FAIL | PASS | 16 |
| B5  72 in | 72 | 322 | 65.1048 | 12.953 | 13.6347 | 12539.2 | FAIL | FAIL | 18 |
| C. Present 60 in impeller, duty by duty (true shaft speed) |   |   |   |   |   |   |   |   |   |
| Duty | Speed, rpm | Slurry SG | Shaft power, hp | Motor power, hp | Torque, in-lb | Current, A (fit) | Current measured, A | Motor load |   |
| MS-40, 56 rpm | 56 | 1.1386 | 3.0618 | 3.223 | 3445.93 | outside fit | 5.9873 | 0.3223 |   |
| HD-70 18 wt%, 72 rpm (AG-303) | 72 | 1.1784 | 6.7349 | 7.0894 | 5895.37 | 9.8171 | 9.7984 | 0.7089 |   |
| HD-70 18 wt%, AG-302 at HMI 72 | 77.9792 | 1.1784 | 8.556 | 9.0063 | 6915.18 | 11.9211 | 11.9348 | 0.9006 |   |
| HD-70 18 wt%, AG-302 at HMI 74 | 80.1453 | 1.1784 | 9.289 | 9.7779 | 7304.7 | 12.7679 | 12.8198 | 0.9778 |   |
| HD-70 25 wt%, set speed | 76 | 1.232 | 8.2807 | 8.7165 | 6866.97 | 11.603 |   | 0.8717 |   |
| HD-70 25 wt%, 78 rpm (AG-302 upper stop) | 78 | 1.232 | 8.9518 | 9.4229 | 7233.15 | 12.3783 |   | 0.9423 |   |
| HD-70 25 wt%, 80 rpm | 80 | 1.232 | 9.6582 | 10.1665 | 7608.83 | 13.1945 |   | 1.0167 |   |
| D. Current against power, from the trial log (HD-70, 18 wt%) |   |   |   |   |   |   |   |   |   |
| Trial run | Shaft rpm | Motor A, read | Motor power, hp (calc.) | Heel at wall, in |   |   |   |   |   |
| Run 7 | 64 | 7.5 | 4.9791 | 3 |   |   |   |   |   |
| Run 8 | 68 | 8.6 | 5.9722 | 1 |   |   |   |   |   |
| Run 9 | 70 | 9.2 | 6.5148 | 0.2 |   |   |   |   |   |
| Run 10 | 72 | 9.8 | 7.0894 | 0 |   |   |   |   |   |
| Run 11 | 76 | 11.2 | 8.3378 | 0 |   |   |   |   |   |
| Run 12 | 72 | 9.8 | 7.0894 | 0 |   |   |   |   |   |
| Linear fit, valid 64 to 80 rpm on HD-70 |   |   |   |   |   |   |   |   |   |
| Slope, A per hp | 1.0976 |   |   |   |   |   |   |   |   |
| Intercept, A | 2.0361 |   |   |   |   |   |   |   |   |
| Cross-check: true AG-302 speed from its current alone, at HMI 72, rpm | 78.0152 | The motor current says about 78 rpm too, independent of the nameplate and of the vibration peak. |   |   |   |   |   |   |   |

**Sheet: Rotor**

| First lateral critical speed of the overhung shaft (Rayleigh, tip-load shape) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Support spring + bearing span + 4.000 in low speed shaft + extension. Liquid moving with the shaft is counted. Stations sheet holds the integration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Mount | Support stiffness, in-lb/rad | Lower brg to impeller L, in | Lower brg to coupling s, in | Impeller + fins, lb | Extension OD, in | Extension ID, in | Extension weight, lb/ft | Level, in (0 = dry) | Liquid SG | Pipe flooded? 1=yes | Speed to check, rpm | Limit, N/Nc | EI extension, lb-in2 | Shaft w1, lb/in |
| CAL 1  AG-302 full of water, N-S | measured | 9,716,745.24 | 200 | 40 | 262 | 4 | 0 | 43.731 | 166 | 1 | 0 |   |   | 351,858,377.20 | 3.6442 |
| CAL 2  AG-302 full of water, E-W | measured | 18,789,191.99 | 200 | 40 | 262 | 4 | 0 | 43.731 | 166 | 1 | 0 |   |   | 351,858,377.20 | 3.6442 |
| CAL 3  AG-302 empty, N-S | measured | 9,636,927.06 | 200 | 40 | 262 | 4 | 0 | 43.731 | 0 | 1 | 0 |   |   | 351,858,377.20 | 3.6442 |
| CAL 4  AG-302 empty, E-W | measured | 19,413,296.69 | 200 | 40 | 262 | 4 | 0 | 43.731 | 0 | 1 | 0 |   |   | 351,858,377.20 | 3.6442 |
| CAL 5  AG-303 full of water, N-S | measured | 124,286,070.49 | 180 | 36 | 212 | 4 | 0 | 43.731 | 165 | 1 | 0 |   |   | 351,858,377.20 | 3.6442 |
| As shipped 2011, dry, rigid base (Kestrel says 119) | rigid | 1000000000000000 | 184 | 24 | 212 | 4 | 0 | 43.731 | 0 | 1 | 0 | 56 | 0.65 | 351,858,377.20 | 3.6442 |
| As shipped 2011, in slurry | rigid | 1000000000000000 | 184 | 24 | 212 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 56 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-301/302 after 2023 stool, 212 lb, 56 rpm | stool | 9,716,745.24 | 200 | 40 | 212 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 56 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-301 today on HD-70, 72 rpm | stool | 9,716,745.24 | 200 | 40 | 212 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 72 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-302 Jan to Apr 2026: 28.9:1 reducer, still 212 lb | stool | 9,716,745.24 | 200 | 40 | 212 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 77.9792 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-302 today on HD-70, HMI 72 (true 78) | stool | 9,716,745.24 | 200 | 40 | 262 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 77.9792 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-303 today on HD-70, 72 rpm | bridge (2016) | 124,286,070.49 | 180 | 36 | 212 | 4 | 0 | 43.731 | 168 | 1.1784 | 0 | 72 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-302 interim on MS-40, HMI 52 (true 56.3) | stool | 9,716,745.24 | 200 | 40 | 262 | 4 | 0 | 43.731 | 168 | 1.14 | 0 | 56.3183 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-301 interim on MS-40, 56 rpm | stool | 9,716,745.24 | 200 | 40 | 212 | 4 | 0 | 43.731 | 168 | 1.14 | 0 | 56 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-302 unchanged at 25 wt% | stool | 9,716,745.24 | 200 | 40 | 262 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| A1 4.5 in solid, on stool | stool | 9,716,745.24 | 200 | 40 | 262 | 4.5 | 0 | 55.3 | 168 | 1.232 | 0 | 76 | 0.65 | 563,609,085.16 | 3.6442 |
| A2 5 in solid, on stool | stool | 9,716,745.24 | 200 | 40 | 262 | 5 | 0 | 68.3 | 168 | 1.232 | 0 | 76 | 0.65 | 859,029,241.22 | 3.6442 |
| A4 6 in pipe, on stool | stool | 9,716,745.24 | 200 | 40 | 262 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.65 | 1,133,738,834.70 | 3.6442 |
| Gussets only | stool+gussets | 20000000 | 200 | 40 | 262 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| Gussets + A4 pipe | stool+gussets | 20000000 | 200 | 40 | 262 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.65 | 1,133,738,834.70 | 3.6442 |
| PJ-440 dual seal, 6 in taller | stool+6 | 9,716,745.24 | 206 | 46 | 262 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| 72 in impeller on stool, at its own speed | stool | 9,716,745.24 | 200 | 40 | 322 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 65.1048 | 0.65 | 351,858,377.20 | 3.6442 |
| C1 bridge only, present shaft | bridge C1 | 60000000 | 196 | 40 | 262 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| C1 + A1 4.5 in solid | bridge C1 | 60000000 | 196 | 40 | 262 | 4.5 | 0 | 55.3 | 168 | 1.232 | 0 | 76 | 0.65 | 563,609,085.16 | 3.6442 |
| C1 + A2 5 in solid | bridge C1 | 60000000 | 196 | 40 | 262 | 5 | 0 | 68.3 | 168 | 1.232 | 0 | 76 | 0.65 | 859,029,241.22 | 3.6442 |
| C1 + A3 5 in pipe + fins | bridge C1 | 60000000 | 196 | 40 | 290 | 5.563 | 4.813 | 21.3 | 168 | 1.232 | 0 | 76 | 0.8 | 578,778,306.64 | 3.6442 |
| C1 + A4 6 in pipe, no fins | bridge C1 | 60000000 | 196 | 40 | 262 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.65 | 1,133,738,834.70 | 3.6442 |
| RECOMMENDED AG-302: C1 + A4 + fins | bridge C1 | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| same, at 78 rpm upper stop | bridge C1 | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 78 | 0.8 | 1,133,738,834.70 | 3.6442 |
| same, dry tank | bridge C1 | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 0 | 1 | 0 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| same, water to 166 in (commissioning bump test) | bridge C1 | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 166 | 1 | 0 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| same, bridge one third softer (4e7) | bridge, soft | 40000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| same, pipe leaks and floods | bridge C1 | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 1 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| RECOMMENDED AG-301 (winter): C1 + A4, own 212 lb impeller | bridge C1 | 60000000 | 196 | 40 | 212 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.65 | 1,133,738,834.70 | 3.6442 |
| RECOMMENDED AG-303: no change, 25 wt% | bridge (2016) | 124,286,070.49 | 180 | 36 | 212 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-303 if the heavy spare is fitted, no fins | bridge (2016) | 124,286,070.49 | 180 | 36 | 262 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.65 | 351,858,377.20 | 3.6442 |
| AG-303 if the heavy spare is fitted with fins | bridge (2016) | 124,286,070.49 | 180 | 36 | 290 | 4 | 0 | 43.731 | 168 | 1.232 | 0 | 76 | 0.8 | 351,858,377.20 | 3.6442 |
| WHAT-IF: type your own | your mount | 60000000 | 196 | 40 | 290 | 6.625 | 5.761 | 29.3 | 168 | 1.232 | 0 | 76 | 0.8 | 1,133,738,834.70 | 3.6442 |
| How far to trust it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   | Reference | Model | Error |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel 2011 critical, dry and rigid base, rpm |   | 119 | 120.39 | 0.0117 |   |   |   |   |   |   |   |   |   |   |   |
| Stool stiffness from the dial: 150 lb x L / (0.06/16), in-lb/rad |   | 8000000 | 9,716,745.24 | 0.2146 | Dial is read to one figure (0.06), so 20% is as good as it gets. The bump test is used. |   |   |   |   |   |   |   |   |   |   |
| Stool stiffness, empty-tank test against full-tank test, N-S |   | 9,636,927.06 | 9,716,745.24 | 0.0083 | Same answer wet and dry: the liquid is being counted correctly. |   |   |   |   |   |   |   |   |   |   |
| AG-302 before Apr 2026 (212 lb): peak fitted to historian, rpm |   | 82 | 80.7238 | -0.0156 | Least-squares fit of the Feb-Mar data on the Historian sheet, done outside Excel, gave 81.5 to 83. |   |   |   |   |   |   |   |   |   |   |
| E-W axis is stiffer (CAL 2, 4). The N-S axis governs and is the one used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Runout**

| Seal runout, balance and bearing moment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Runout scales from the four teardown readings on AG-302 by: amplification x slurry SG x speed squared x overhang. |   |   |   |   |   |   |   |   |   |
| Case | True speed, rpm | Critical, rpm | SG | Overhang, in | Amplification | Runout, in TIR | Limit, in TIR | Check | What happened |
| AG-302 on HD-70, HMI 72 (reference) | 77.9792 | 76.4633 | 1.1784 | 200 | 6.7438 | 0.086 | 0.03 | FAIL | Seals last 2 to 3 weeks. Runout found .078 to .086 |
| AG-301/302 at 56 rpm, MS-40 (2023 to Aug 2025) | 56 | 80.8068 | 1.14 | 200 | 1.8914 | 0.012 | 0.03 | PASS | No seal changed on either in two years |
| AG-301 on HD-70, 72 rpm | 72 | 80.7238 | 1.1784 | 200 | 4.174 | 0.0454 | 0.03 | FAIL | Seals failed Jan and Jun 2026 |
| AG-303 on HD-70, 72 rpm | 72 | 118.261 | 1.1784 | 180 | 1.5784 | 0.0154 | 0.03 | PASS | Original 2016 seal, dry |
| AG-302 interim, MS-40 at true 56.3 | 56.3183 | 76.5338 | 1.14 | 200 | 2.1279 | 0.0137 | 0.03 | PASS | Expected to hold to October |
| RECOMMENDED AG-302, 25 wt%, 76 rpm | 76 | 108.147 | 1.232 | 196 | 1.9488 | 0.0242 | 0.03 | PASS |   |
| AG-302 at 78 rpm upper stop | 78 | 108.147 | 1.232 | 196 | 2.051 | 0.0268 | 0.03 | PASS |   |
| RECOMMENDED AG-301 after winter, 76 rpm | 76 | 117.588 | 1.232 | 196 | 1.7024 | 0.0211 | 0.03 | PASS |   |
| RECOMMENDED AG-303, 25 wt%, 76 rpm | 76 | 118.103 | 1.232 | 180 | 1.6921 | 0.0193 | 0.03 | PASS |   |
| Dual seal alone at 25 wt%, 76 rpm (limit .040) | 76 | 73.0006 | 1.232 | 206 | 5.9468 | 0.0776 | 0.04 | FAIL |   |
| C1 bridge alone, 76 rpm | 76 | 94.6541 | 1.232 | 196 | 2.7163 | 0.0337 | 0.03 | FAIL |   |
| Gussets + A4 pipe, 76 rpm | 76 | 97.49 | 1.232 | 200 | 2.456 | 0.0311 | 0.03 | FAIL |   |
| Over the limit = seals failed, under = seals lived, on every case we have history for. |   |   |   |   |   |   |   |   |   |
| Draw-down: surface passing the impeller multiplies the side load |   |   |   |   |   |   |   |   |   |
| Vibration at 56-60 in / full level, AG-302 HD-70 | 2.0338 |   |   |   |   |   |   |   |   |
| Same, AG-303 | 1.8193 |   |   |   |   |   |   |   |   |
| AG-302 after the fix, surface at impeller | Speed, rpm | N/Nc | Amplification | Runout, in TIR | Check |   |   |   |   |
| Batch speed held (present SOP 3.2) | 76 | 0.7027 | 1.9488 | 0.0492 | FAIL |   |   |   |   |
| Slow to 64 rpm below 80 in | 64 | 0.5918 | 1.5298 | 0.0274 | PASS |   |   |   |   |
| Slow to 60 rpm below 80 in (recommended) | 60 | 0.5548 | 1.438 | 0.0226 | PASS |   |   |   |   |
| AG-303 at batch speed, 76 rpm, surface at impeller | 76 |   |   | 0.0351 | FAIL |   |   |   |   |
| Balance: is there anything to correct? |   |   |   |   |   |   |   |   |   |
| Balance on the April cert, oz-in | 6 |   |   |   |   |   |   |   |   |
| Out-of-balance force at true speed, lb | 0.0648 |   |   |   |   |   |   |   |   |
| Seal moves how far from that? Shaft static throw at impeller x amplification, in | 0.0097 |   |   |   |   |   |   |   |   |
| G6.3 tolerance at true speed for 262 lb, oz-in | 127.327 |   |   |   |   |   |   |   |   |
| Present balance is better than G6.3 by a factor of | 21.2212 |   |   |   |   |   |   |   |   |
| Bending moment at the lower bearing: two rough routes, both under 60,000 in-lb at full level |   |   |   |   |   |   |   |   |   |
| Seal below lower bearing, in (ASSUMED, not on the drawing) | 24 |   |   |   |   |   |   |   |   |
| Shaft bending at the seal per 1 in-lb of moment, in | 0 |   |   |   |   |   |   |   |   |
| Seal movement, half of TIR, in | 0.043 |   |   |   |   |   |   |   |   |
| Route 1: moment from seal runout, in-lb | 35022.9 |   |   |   |   |   |   |   |   |
| Route 2: moment from 21.6 mils at gearbox base over 16 in height, in-lb | 6558.8 |   |   |   |   |   |   |   |   |
| Route 1 with draw-down factor, in-lb | 71230.5 |   |   |   |   |   |   |   |   |
| Rating, in-lb | 60000 |   |   |   |   |   |   |   |   |
| Route 1 after the fix, AG-302, in-lb | 9849.49 |   |   |   |   |   |   |   |   |
| The two routes disagree by a wide margin, so treat the absolute moment as an estimate only. Route 1 in draw-down reaching the rating fits the January bearing failure and loose studs, but does not prove it. Commissioning measures runout at the seal directly, which settles it. |   |   |   |   |   |   |   |   |   |
| Pipe extension A4, stress |   |   |   |   |   |   |   |   |   |
| Shaft power, hp | 8.2807 |   |   |   |   |   |   |   |   |
| Torque, in-lb | 6866.97 |   |   |   |   |   |   |   |   |
| Moment used, in-lb (today's Route 1, not reduced) | 35022.9 |   |   |   |   |   |   |   |   |
| 4.000 in shaft, bending stress, psi | 5574.07 | Well inside 316L at 150 F (yield about 22,000 psi), even with no credit for the fix. |   |   |   |   |   |   |   |
| 4.000 in shaft, shear stress, psi | 546.456 |   |   |   |   |   |   |   |   |
| 6 in Sch 80 pipe, bending stress, psi | 2865.19 |   |   |   |   |   |   |   |   |
| Pipe, shear stress, psi | 280.89 |   |   |   |   |   |   |   |   |

**Sheet: Historian**

| What the historian shows (live AVERAGEIFS on Hist\_data) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Motor running, level above 160 in unless stated. Speeds are HMI rpm; on AG-302 the true speed is 1.083 times that. |   |   |   |   |   |   |   |   |   |   |   |
| Grade | HMI rpm | AG-301 |   |   | AG-302 |   |   |   | AG-303 |   |   |
|   |   | hours | vib, mils | amps | hours | vib, mils | amps | vib Feb-2 Apr (212 lb) | vib, mils | amps | vib from 9 Apr (262 lb), AG-302 |
| MS-40 | 52 | 346 | 2.5011 | 5.504 | 157.25 | 3.8897 | 6.0332 |   | 1.1591 | 5.5084 | 3.8897 |
| MS-40 | 56 | 1160 | 3.1048 | 5.9873 | 562.75 | 4.8293 | 6.7463 | 4.0634 | 1.3038 | 5.992 | 5.2252 |
| MS-40 | 60 | 258.25 | 3.9265 | 6.624 | 69 | 5.8569 | 7.654 | 5.4671 | 1.4778 | 6.6237 | 7.3544 |
| HD-70 | 68 | 148.75 | 6.8624 | 8.5992 | 200 | 15.4618 | 10.348 | 11.5055 | 1.9072 | 8.6104 | 17.9647 |
| HD-70 | 70 | 201.75 | 8.1206 | 9.177 | 207.25 | 16.8533 | 11.1255 | 14.3349 | 2.0299 | 9.1731 | 21.3174 |
| HD-70 | 72 | 475.5 | 9.7077 | 9.7951 | 931 | 20.5032 | 11.9348 | 17.8586 | 2.1715 | 9.7984 | 21.7178 |
| HD-70 | 74 | 69.5 | 11.8964 | 10.4511 | 137.75 | 20.5506 | 12.8198 | 21.2527 | 2.3403 | 10.4595 | 19.6273 |
| Resonance curve: A r^2 / sqrt((1-r^2)^2 + (2 z r)^2). Only the scale A is fitted. The peak position comes from the bump test (AG-302) or the Rotor sheet (212 lb impeller). |   |   |   |   |   |   |   |   |   |   |   |
| HD-70, HMI rpm | AG-302 true rpm | Measured, 262 lb | Curve, 262 lb | Measured, 212 lb | Curve, 212 lb | AG-301 measured | AG-301 curve | f 262 | f 212 | f 301 |   |
| 68 | 73.6471 | 17.9647 | 18.0409 | 11.5055 | 11.309 | 6.8624 | 6.7867 | 5.876 | 3.4974 | 2.0639 |   |
| 70 | 75.8131 | 21.3174 | 21.2885 | 14.3349 | 14.2093 | 8.1206 | 8.0838 | 6.9337 | 4.3943 | 2.4584 |   |
| 72 | 77.9792 | 21.7178 | 21.7577 | 17.8586 | 17.8371 | 9.7077 | 9.753 | 7.0866 | 5.5163 | 2.966 |   |
| 74 | 80.1453 | 19.6273 | 19.544 | 21.2527 | 21.4573 | 11.8964 | 11.9272 | 6.3655 | 6.6358 | 3.6272 |   |
| Peak, 262 lb, rpm | 76.8 | 1.28 Hz bump test x 60 |   |   |   |   |   |   |   |   |   |
| Peak, 212 lb, rpm | 82 | fitted; Rotor sheet calculates 81 |   |   |   |   |   |   |   |   |   |
| With the 262 lb impeller AG-302 gets smoother from HMI 72 to 74: it is over the top of the peak. With the 212 lb impeller it was still climbing. Balance cannot do that. A moved resonance does. |   |   |   |   |   |   |   |   |   |   |   |
| Draw-down on HD-70, running, by level |   |   |   |   |   |   |   |   |   |   |   |
| Level from, in | to, in | AG-301, mils | AG-301, h | AG-302, mils | AG-302, h | AG-303, mils | AG-303, h |   |   |   |   |
| 17 | 30 | 9.4067 | 11.25 | 19.4138 | 16.25 | 2.0961 | 19.25 |   |   |   |   |
| 30 | 40 | 9.7581 | 7.75 | 21.2796 | 13.5 | 2.354 | 12.5 |   |   |   |   |
| 40 | 50 | 12.9282 | 9.75 | 27.9911 | 14 | 2.8525 | 14.75 |   |   |   |   |
| 50 | 56 | 16.2739 | 5.75 | 36.5619 | 10.5 | 3.5091 | 11 |   |   |   |   |
| 56 | 60 | 17.0667 | 3.75 | 39.2773 | 5.5 | 3.876 | 6.25 |   |   |   |   |
| 60 | 65 | 18.3211 | 4.75 | 36.5333 | 7.5 | 3.6786 | 7 |   |   |   |   |
| 65 | 70 | 14.4 | 4.5 | 31.2538 | 6.5 | 3.3824 | 8.5 |   |   |   |   |
| 70 | 80 | 11.8171 | 8.75 | 24.9982 | 14.25 | 2.5424 | 14.75 |   |   |   |   |
| 80 | 90 | 9.6212 | 13 | 20.6163 | 21.5 | 2.1829 | 20.5 |   |   |   |   |
| 90 | 120 | 9.1319 | 47.75 | 19.3794 | 76.5 | 2.1462 | 78 |   |   |   |   |
| 120 | 160 | 9.3358 | 74.75 | 19.9533 | 118.75 | 2.1504 | 103.25 |   |   |   |   |
| 160 | 175 | 9.0473 | 895.5 | 19.312 | 1476 | 2.1305 | 1541.75 |   |   |   |   |
| Batches actually run, from level rising through 150 in |   |   |   |   |   |   |   |   |   |   |   |
| Week of | HD-70 in 301 | HD-70 in 302 | HD-70 in 303 | HD-70 total | MS-40 total | All |   |   |   |   |   |
| 2026-02-02 | 1 | 4 | 3 | 8 | 3 | 11 |   |   |   |   |   |
| 2026-02-09 | 2 | 4 | 3 | 9 | 5 | 14 |   |   |   |   |   |
| 2026-02-16 | 0 | 3 | 2 | 5 | 7 | 12 |   |   |   |   |   |
| 2026-02-23 | 2 | 2 | 1 | 5 | 5 | 10 |   |   |   |   |   |
| 2026-03-02 | 1 | 3 | 3 | 7 | 6 | 13 |   |   |   |   |   |
| 2026-03-09 | 3 | 1 | 3 | 7 | 5 | 12 |   |   |   |   |   |
| 2026-03-16 | 1 | 1 | 3 | 5 | 7 | 12 |   |   |   |   |   |
| 2026-03-23 | 3 | 3 | 2 | 8 | 4 | 12 |   |   |   |   |   |
| 2026-03-30 | 2 | 1 | 3 | 6 | 5 | 11 |   |   |   |   |   |
| 2026-04-06 | 1 | 1 | 4 | 6 | 5 | 11 |   |   |   |   |   |
| 2026-04-13 | 2 | 4 | 0 | 6 | 7 | 13 |   |   |   |   |   |
| 2026-04-20 | 3 | 2 | 3 | 8 | 5 | 13 |   |   |   |   |   |
| 2026-04-27 | 1 | 0 | 2 | 3 | 7 | 10 |   |   |   |   |   |
| 2026-05-04 | 0 | 4 | 1 | 5 | 7 | 12 |   |   |   |   |   |
| 2026-05-11 | 2 | 2 | 1 | 5 | 7 | 12 |   |   |   |   |   |
| 2026-05-18 | 2 | 1 | 4 | 7 | 4 | 11 |   |   |   |   |   |
| 2026-05-25 | 2 | 3 | 3 | 8 | 4 | 12 |   |   |   |   |   |
| 2026-06-01 | 0 | 4 | 1 | 5 | 7 | 12 |   |   |   |   |   |
| 2026-06-08 | 1 | 4 | 4 | 9 | 2 | 11 |   |   |   |   |   |
| 2026-06-15 | 0 | 2 | 2 | 4 | 7 | 11 |   |   |   |   |   |
| 2026-06-22 | 1 | 3 | 2 | 6 | 7 | 13 |   |   |   |   |   |
| 2026-06-29 | 1 | 3 | 2 | 6 | 6 | 12 |   |   |   |   |   |
| 2026-07-06 | 1 | 1 | 1 | 3 | 8 | 11 |   |   |   |   |   |
| 2026-07-13 | 1 | 3 | 2 | 6 | 8 | 14 |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Seal history**

| Seal changes since October 2025 (CMMS export) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO | Asset | Reported | Back in service | Notes | Labor, h | Parts, \$ | Weeks since last change |
| WO-23665 | AG-302 | 2025-10-27 | 2025-10-30 | First change since 2023. 10 weeks after the speed increase | 26 | 7850 |   |
| WO-23745 | AG-302 | 2026-01-08 | 2026-01-14 | Also lower output bearing. Reducer replaced with 28.9:1 unit | 58 | 9120 | 10 |
| WO-23847 | AG-302 | 2026-02-24 | 2026-02-28 | O-ring fretting | 24 | 7850 | 5.8571 |
| WO-23863 | AG-302 | 2026-04-02 | 2026-04-09 | Also heavy impeller, 262 lb | 64 | 20150 | 4.7143 |
| WO-24044 | AG-302 | 2026-04-29 | 2026-05-04 | 3 coupling studs loose | 28 | 8010 | 2.8571 |
| WO-24115 | AG-302 | 2026-05-21 | 2026-05-26 | Vibration felt on walkway | 26 | 7850 | 2.4286 |
| WO-24227 | AG-302 | 2026-06-15 | 2026-06-19 | Drive pins worn one side | 24 | 7850 | 2.8571 |
| WO-24347 | AG-302 | 2026-07-08 | 2026-07-13 | NH3 alarm. Crack in stool toe weld | 34 | 8120 | 2.7143 |
| WO-24463 | AG-302 | 2026-07-31 | 2026-08-05 | Ninth change. Last seal on the shelf | 24 | 7850 | 2.5714 |
| WO-23834 | AG-301 | 2026-01-29 | 2026-02-03 | 2 of 8 studs under torque | 24 | 7850 |   |
| WO-24169 | AG-301 | 2026-06-05 | 2026-06-10 | Wide track again | 24 | 7850 | 17.4286 |
|   |   |   |   | AG-302 total | 308 | 84650 |   |
|   |   |   |   | AG-301 total | 48 | 15700 |   |
|   |   |   |   | Both | 356 | 100350 |   |
|   |   |   |   | Parts, \$ per week, AG-302 (27 Oct 25 to 5 Aug 26) |   | 2101.24 |   |
|   |   |   |   | of the nine AG-302 failures, reported on a Monday |   | 2 |   |

**Sheet: Schedule and cost**

| Dates, shifts, tank loading and money |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A. Order dates |   |   |   |   |   |   |   |   |
| Item | Lead, weeks | Needed on dock | Last release date | Release asked for | Dock if released then | Float, days | Check |   |
| C1 + A4 for AG-302 (fall) | 7 | 2026-10-09 | 2026-08-21 | 2026-08-14 | 2026-10-02 | 7 | PASS |   |
| B6 fins, 2 sets | 3 | 2026-10-09 | 2026-09-18 | 2026-08-14 | 2026-09-04 | 35 | PASS |   |
| C1 + A4 for AG-301 (winter) | 7 | 2026-12-18 | 2026-10-30 | 2026-10-23 | 2026-12-11 | 7 | PASS |   |
| B2 standard 212 lb impeller | 16 | 2026-10-09 | 2026-06-19 | 2026-08-14 | 2026-12-04 | -56 | FAIL |   |
| B5 72 in impeller | 18 | 2026-10-09 | 2026-06-05 | 2026-08-14 | 2026-12-18 | -70 | FAIL |   |
| D1 15 HP drive | 22 | 2026-10-09 | 2026-05-08 | 2026-08-14 | 2027-01-15 | -98 | FAIL |   |
| PJ-440 dual seals | 6 | 2026-10-09 | 2026-08-28 | 2026-08-14 | 2026-09-25 | 14 | PASS |   |
| B. Crew shifts (Kestrel note 3: one crew, one crane, 10 h shifts, jobs in series) |   |   |   |   |   |   |   |   |
| Job | C1 bridge | A1-A4 shaft | Align, water run, checks | Other | Total | Available | Check |   |
| Fall: AG-302, C1 + A4 (fins pre-fitted on the bench) | 3 | 1.5 | 0.5 | 0 | 5 | 5 | PASS |   |
| Fall: AG-302 and AG-301 both | 6 | 3 | 1 | 0 | 10 | 5 | FAIL |   |
| Winter: AG-301, C1 + A4, plus 0.5 impeller checks on 302 and 303 | 3 | 1.5 | 0.5 | 1 | 6 | 8 | PASS |   |
| C. Tank loading, week by week (4 batches per tank per week) |   |   |   |   |   |   |   |   |
| Week of | HD-70 | MS-40 | HD-70 in 303 | HD-70 in 302 | MS-40 in 301 | MS-40 in 302 | MS-40 in 303 | Check |
| 2026-08-10 | 3 | 6 | 3 | 0 | 4 | 2 | 0 | PASS |
| 2026-08-17 | 4 | 6 | 4 | 0 | 4 | 2 | 0 | PASS |
| 2026-08-24 | 3 | 7 | 3 | 0 | 4 | 3 | 0 | PASS |
| 2026-08-31 | 4 | 6 | 4 | 0 | 4 | 2 | 0 | PASS |
| 2026-09-07 | 4 | 6 | 4 | 0 | 4 | 2 | 0 | PASS |
| 2026-09-14 | 3 | 7 | 3 | 0 | 4 | 3 | 0 | PASS |
| 2026-09-21 | 4 | 5 | 4 | 0 | 4 | 1 | 0 | PASS |
| 2026-09-28 | 4 | 6 | 4 | 0 | 4 | 2 | 0 | PASS |
| 2026-10-05 | 3 | 5 | 3 | 0 | 4 | 1 | 0 | PASS |
| 2026-10-12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| 2026-10-19 | 3 | 7 | 1 | 2 | 4 | 2 | 1 | PASS |
| 2026-10-26 | 3 | 7 | 1 | 2 | 4 | 2 | 1 | PASS |
| 2026-11-02 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| 2026-11-09 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| 2026-11-16 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| 2026-11-23 | 5 | 2 | 2 | 3 | 2 | 0 | 0 | PASS |
| 2026-11-30 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| 2026-12-07 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| 2026-12-14 | 7 | 4 | 3 | 4 | 4 | 0 | 0 | PASS |
| D. Money (Kestrel KMS-26-Q1174, Penn-Jersey Q-26-2207) |   |   |   |   |   |   |   |   |
| Item | Qty | Each, \$ | Total, \$ |   |   |   |   |   |
| C1 support bridge, TK-302 | 1 | 31500 | 31500 |   |   |   |   |   |
| A4 6 in Sch 80 pipe extension, 156 in, TK-302 | 1 | 14200 | 14200 |   |   |   |   |   |
| B6 stabilizer fins: one set for AG-302, one for the spare impeller | 2 | 2400 | 4800 |   |   |   |   |   |
| RELEASE NOW, phase 1 |   |   | 50500 |   |   |   |   |   |
| C1 + A4, TK-301 | 1 | 45700 | 45700 |   |   |   |   |   |
| BOTH PHASES |   |   | 96200 |   |   |   |   |   |
| For comparison: dual seals on 301 and 302, less 5% | 2 | 38150 | 72485 |   |   |   |   |   |
| Phase 1 paid back by AG-302 repair parts alone, weeks |   |   | 24.0334 |   |   |   |   |   |
| Not in these figures: crane hire, plant labor, structural check of the columns, freight, tax. |   |   |   |   |   |   |   |   |

**Sheet: Stations**

| Integration stations for the Rotor sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Simpson, 8 intervals in each of 3 segments: bearing to coupling, coupling to liquid surface, surface to impeller. One column per case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| x, distance below lower bearing, in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg | Simpson | CAL 1  AG-302 full of | CAL 2  AG-302 full of | CAL 3  AG-302 empty, N | CAL 4  AG-302 empty, E | CAL 5  AG-303 full of | As shipped 2011, dry, | As shipped 2011, in sl | AG-301/302 after 2023 | AG-301 today on HD-70, | AG-302 Jan to Apr 2026 | AG-302 today on HD-70, | AG-303 today on HD-70, | AG-302 interim on MS-4 | AG-301 interim on MS-4 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 4 | 5 | 5 | 5 | 5 | 4.5 | 3 | 3 | 5 | 5 | 5 | 5 | 4.5 | 5 | 5 |
| 1 | 2 | 10 | 10 | 10 | 10 | 9 | 6 | 6 | 10 | 10 | 10 | 10 | 9 | 10 | 10 |
| 1 | 4 | 15 | 15 | 15 | 15 | 13.5 | 9 | 9 | 15 | 15 | 15 | 15 | 13.5 | 15 | 15 |
| 1 | 2 | 20 | 20 | 20 | 20 | 18 | 12 | 12 | 20 | 20 | 20 | 20 | 18 | 20 | 20 |
| 1 | 4 | 25 | 25 | 25 | 25 | 22.5 | 15 | 15 | 25 | 25 | 25 | 25 | 22.5 | 25 | 25 |
| 1 | 2 | 30 | 30 | 30 | 30 | 27 | 18 | 18 | 30 | 30 | 30 | 30 | 27 | 30 | 30 |
| 1 | 4 | 35 | 35 | 35 | 35 | 31.5 | 21 | 21 | 35 | 35 | 35 | 35 | 31.5 | 35 | 35 |
| 1 | 1 | 40 | 40 | 40 | 40 | 36 | 24 | 24 | 40 | 40 | 40 | 40 | 36 | 40 | 40 |
| 2 | 1 | 40 | 40 | 40 | 40 | 36 | 24 | 24 | 40 | 40 | 40 | 40 | 36 | 40 | 40 |
| 2 | 4 | 46.25 | 46.25 | 60 | 60 | 40.375 | 44 | 30 | 46 | 46 | 46 | 46 | 40 | 46 | 46 |
| 2 | 2 | 52.5 | 52.5 | 80 | 80 | 44.75 | 64 | 36 | 52 | 52 | 52 | 52 | 44 | 52 | 52 |
| 2 | 4 | 58.75 | 58.75 | 100 | 100 | 49.125 | 84 | 42 | 58 | 58 | 58 | 58 | 48 | 58 | 58 |
| 2 | 2 | 65 | 65 | 120 | 120 | 53.5 | 104 | 48 | 64 | 64 | 64 | 64 | 52 | 64 | 64 |
| 2 | 4 | 71.25 | 71.25 | 140 | 140 | 57.875 | 124 | 54 | 70 | 70 | 70 | 70 | 56 | 70 | 70 |
| 2 | 2 | 77.5 | 77.5 | 160 | 160 | 62.25 | 144 | 60 | 76 | 76 | 76 | 76 | 60 | 76 | 76 |
| 2 | 4 | 83.75 | 83.75 | 180 | 180 | 66.625 | 164 | 66 | 82 | 82 | 82 | 82 | 64 | 82 | 82 |
| 2 | 1 | 90 | 90 | 200 | 200 | 71 | 184 | 72 | 88 | 88 | 88 | 88 | 68 | 88 | 88 |
| 3 | 1 | 90 | 90 | 200 | 200 | 71 | 184 | 72 | 88 | 88 | 88 | 88 | 68 | 88 | 88 |
| 3 | 4 | 103.75 | 103.75 | 200 | 200 | 84.625 | 184 | 86 | 102 | 102 | 102 | 102 | 82 | 102 | 102 |
| 3 | 2 | 117.5 | 117.5 | 200 | 200 | 98.25 | 184 | 100 | 116 | 116 | 116 | 116 | 96 | 116 | 116 |
| 3 | 4 | 131.25 | 131.25 | 200 | 200 | 111.875 | 184 | 114 | 130 | 130 | 130 | 130 | 110 | 130 | 130 |
| 3 | 2 | 145 | 145 | 200 | 200 | 125.5 | 184 | 128 | 144 | 144 | 144 | 144 | 124 | 144 | 144 |
| 3 | 4 | 158.75 | 158.75 | 200 | 200 | 139.125 | 184 | 142 | 158 | 158 | 158 | 158 | 138 | 158 | 158 |
| 3 | 2 | 172.5 | 172.5 | 200 | 200 | 152.75 | 184 | 156 | 172 | 172 | 172 | 172 | 152 | 172 | 172 |
| 3 | 4 | 186.25 | 186.25 | 200 | 200 | 166.375 | 184 | 170 | 186 | 186 | 186 | 186 | 166 | 186 | 186 |
| 3 | 1 | 200 | 200 | 200 | 200 | 180 | 184 | 184 | 200 | 200 | 200 | 200 | 180 | 200 | 200 |
| y, deflection from shaft bending only, under 1 lb at the impeller, in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg | Simpson | CAL 1  AG-302 full of | CAL 2  AG-302 full of | CAL 3  AG-302 empty, N | CAL 4  AG-302 empty, E | CAL 5  AG-303 full of | As shipped 2011, dry, | As shipped 2011, in sl | AG-301/302 after 2023 | AG-301 today on HD-70, | AG-302 Jan to Apr 2026 | AG-302 today on HD-70, | AG-303 today on HD-70, | AG-302 interim on MS-4 | AG-301 interim on MS-4 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 | 0.0001 | 0.0001 |
| 1 | 4 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 1 | 2 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0001 | 0.0001 | 0.0001 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0001 | 0.0002 | 0.0002 |
| 1 | 4 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0002 | 0.0001 | 0.0001 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0002 | 0.0003 | 0.0003 |
| 1 | 2 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0001 | 0.0001 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 |
| 1 | 4 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | 0.0003 | 0.0002 | 0.0002 | 0.0004 | 0.0004 | 0.0004 | 0.0004 | 0.0003 | 0.0004 | 0.0004 |
| 1 | 1 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0004 | 0.0002 | 0.0002 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0004 | 0.0006 | 0.0006 |
| 2 | 1 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0004 | 0.0002 | 0.0002 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0004 | 0.0006 | 0.0006 |
| 2 | 4 | 0.0007 | 0.0007 | 0.0011 | 0.0011 | 0.0005 | 0.0006 | 0.0003 | 0.0007 | 0.0007 | 0.0007 | 0.0007 | 0.0005 | 0.0007 | 0.0007 |
| 2 | 2 | 0.0009 | 0.0009 | 0.0018 | 0.0018 | 0.0006 | 0.0011 | 0.0004 | 0.0009 | 0.0009 | 0.0009 | 0.0009 | 0.0006 | 0.0009 | 0.0009 |
| 2 | 4 | 0.0011 | 0.0011 | 0.0027 | 0.0027 | 0.0007 | 0.0018 | 0.0006 | 0.0011 | 0.0011 | 0.0011 | 0.0011 | 0.0007 | 0.0011 | 0.0011 |
| 2 | 2 | 0.0013 | 0.0013 | 0.0037 | 0.0037 | 0.0008 | 0.0026 | 0.0007 | 0.0013 | 0.0013 | 0.0013 | 0.0013 | 0.0008 | 0.0013 | 0.0013 |
| 2 | 4 | 0.0015 | 0.0015 | 0.0047 | 0.0047 | 0.0009 | 0.0035 | 0.0009 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0009 | 0.0015 | 0.0015 |
| 2 | 2 | 0.0018 | 0.0018 | 0.0059 | 0.0059 | 0.0011 | 0.0045 | 0.001 | 0.0017 | 0.0017 | 0.0017 | 0.0017 | 0.001 | 0.0017 | 0.0017 |
| 2 | 4 | 0.002 | 0.002 | 0.0071 | 0.0071 | 0.0012 | 0.0055 | 0.0012 | 0.0019 | 0.0019 | 0.0019 | 0.0019 | 0.0011 | 0.0019 | 0.0019 |
| 2 | 1 | 0.0023 | 0.0023 | 0.0083 | 0.0083 | 0.0013 | 0.0065 | 0.0014 | 0.0022 | 0.0022 | 0.0022 | 0.0022 | 0.0012 | 0.0022 | 0.0022 |
| 3 | 1 | 0.0023 | 0.0023 | 0.0083 | 0.0083 | 0.0013 | 0.0065 | 0.0014 | 0.0022 | 0.0022 | 0.0022 | 0.0022 | 0.0012 | 0.0022 | 0.0022 |
| 3 | 4 | 0.0029 | 0.0029 | 0.0083 | 0.0083 | 0.0018 | 0.0065 | 0.0019 | 0.0028 | 0.0028 | 0.0028 | 0.0028 | 0.0017 | 0.0028 | 0.0028 |
| 3 | 2 | 0.0036 | 0.0036 | 0.0083 | 0.0083 | 0.0023 | 0.0065 | 0.0025 | 0.0035 | 0.0035 | 0.0035 | 0.0035 | 0.0022 | 0.0035 | 0.0035 |
| 3 | 4 | 0.0043 | 0.0043 | 0.0083 | 0.0083 | 0.0029 | 0.0065 | 0.0031 | 0.0042 | 0.0042 | 0.0042 | 0.0042 | 0.0028 | 0.0042 | 0.0042 |
| 3 | 2 | 0.005 | 0.005 | 0.0083 | 0.0083 | 0.0035 | 0.0065 | 0.0037 | 0.005 | 0.005 | 0.005 | 0.005 | 0.0034 | 0.005 | 0.005 |
| 3 | 4 | 0.0058 | 0.0058 | 0.0083 | 0.0083 | 0.0041 | 0.0065 | 0.0044 | 0.0058 | 0.0058 | 0.0058 | 0.0058 | 0.004 | 0.0058 | 0.0058 |
| 3 | 2 | 0.0066 | 0.0066 | 0.0083 | 0.0083 | 0.0047 | 0.0065 | 0.0051 | 0.0066 | 0.0066 | 0.0066 | 0.0066 | 0.0047 | 0.0066 | 0.0066 |
| 3 | 4 | 0.0074 | 0.0074 | 0.0083 | 0.0083 | 0.0054 | 0.0065 | 0.0058 | 0.0074 | 0.0074 | 0.0074 | 0.0074 | 0.0054 | 0.0074 | 0.0074 |
| 3 | 1 | 0.0083 | 0.0083 | 0.0083 | 0.0083 | 0.0061 | 0.0065 | 0.0065 | 0.0083 | 0.0083 | 0.0083 | 0.0083 | 0.0061 | 0.0083 | 0.0083 |

… (29 more rows and more columns in the original file)

**Sheet: Hist\_data**

| TIMESTAMP | TK301\_GRADE | TK301\_LVL\_IN | AG301\_VFD\_HZ | AG301\_SPD\_RPM | AG301\_AMPS | AG301\_VIB\_MILS | TK302\_GRADE | TK302\_LVL\_IN | AG302\_VFD\_HZ | AG302\_SPD\_RPM | AG302\_AMPS | AG302\_VIB\_MILS | TK303\_GRADE | TK303\_LVL\_IN | AG303\_VFD\_HZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-01 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 |
| 2026-02-01 00:15 |   | 3.1 | 0 | 0 | 0 | 0 |   | 2.8 | 0 | 0 | 0 | 0 |   | 3.2 | 0 |
| 2026-02-01 00:30 |   | 3 | 0 | 0 | 0 | 0.2 |   | 3.3 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 |
| 2026-02-01 00:45 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3.2 | 0 |
| 2026-02-01 01:00 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 |
| 2026-02-01 01:15 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 |
| 2026-02-01 01:30 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 |
| 2026-02-01 01:45 |   | 2.9 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 |
| 2026-02-01 02:00 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3 | 0 |
| 2026-02-01 02:15 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.3 | 0 | 0 | 0 | 0 |   | 3 | 0 |
| 2026-02-01 02:30 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 |
| 2026-02-01 02:45 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.1 | 0 |
| 2026-02-01 03:00 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.1 | 0 |
| 2026-02-01 03:15 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3 | 0 |
| 2026-02-01 03:30 |   | 2.9 | 0 | 0 | 0 | 0.3 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 |
| 2026-02-01 03:45 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 |
| 2026-02-01 04:00 |   | 3 | 0 | 0 | 0 | 0 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3 | 0 |
| 2026-02-01 04:15 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.2 | 0 |
| 2026-02-01 04:30 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.1 | 0 |
| 2026-02-01 04:45 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0 |   | 3.2 | 0 |
| 2026-02-01 05:00 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0 |   | 3.1 | 0 |
| 2026-02-01 05:15 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.2 | 0 |
| 2026-02-01 05:30 |   | 3 | 0 | 0 | 0 | 0 |   | 3 | 0 | 0 | 0 | 0.2 |   | 3.2 | 0 |
| 2026-02-01 05:45 |   | 3.2 | 0 | 0 | 0 | 0.3 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.1 | 0 |
| 2026-02-01 06:00 |   | 3.3 | 0 | 0 | 0 | 0.1 |   | 2.9 | 0 | 0 | 0 | 0.3 |   | 3 | 0 |
| 2026-02-01 06:15 |   | 3.2 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.2 | 0 |
| 2026-02-01 06:30 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 |
| 2026-02-01 06:45 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 8.4 | 0 |
| 2026-02-01 07:00 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 | MS-40 | 25.9 | 0 |
| 2026-02-01 07:15 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.1 | MS-40 | 43.8 | 0 |
| 2026-02-01 07:30 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3 | 0 | 0 | 0 | 0.1 | MS-40 | 61.2 | 0 |
| 2026-02-01 07:45 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.2 | 0 | 0 | 0 | 0.1 | MS-40 | 78.7 | 0 |
| 2026-02-01 08:00 |   | 2.9 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0 | MS-40 | 96.4 | 55.8 |
| 2026-02-01 08:15 |   | 3 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 114.3 | 55.8 |
| 2026-02-01 08:30 |   | 2.9 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0.2 | MS-40 | 132.1 | 55.8 |
| 2026-02-01 08:45 |   | 2.9 | 0 | 0 | 0 | 0 |   | 3.2 | 0 | 0 | 0 | 0.2 | MS-40 | 149.7 | 55.9 |
| 2026-02-01 09:00 |   | 3.2 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 167.7 | 55.8 |
| 2026-02-01 09:15 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3 | 0 | 0 | 0 | 0.1 | MS-40 | 167.6 | 55.8 |
| 2026-02-01 09:30 |   | 3 | 0 | 0 | 0 | 0 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 167.4 | 55.8 |
| 2026-02-01 09:45 |   | 3.1 | 0 | 0 | 0 | 0 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 167.8 | 55.7 |
| 2026-02-01 10:00 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.1 | 0 | 0 | 0 | 0 | MS-40 | 167.7 | 55.8 |
| 2026-02-01 10:15 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3 | 0 | 0 | 0 | 0.2 | MS-40 | 167.7 | 55.8 |
| 2026-02-01 10:30 |   | 3.2 | 0 | 0 | 0 | 0.1 |   | 3 | 0 | 0 | 0 | 0.1 | MS-40 | 167.4 | 55.8 |
| 2026-02-01 10:45 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.1 | MS-40 | 167.3 | 55.8 |
| 2026-02-01 11:00 |   | 3.1 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0 | MS-40 | 167.6 | 55.8 |
| 2026-02-01 11:15 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3.1 | 0 | 0 | 0 | 0 | MS-40 | 167.1 | 55.8 |
| 2026-02-01 11:30 |   | 3.1 | 0 | 0 | 0 | 0.2 |   | 3.2 | 0 | 0 | 0 | 0.1 | MS-40 | 167.4 | 55.8 |
| 2026-02-01 11:45 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3.2 | 0 | 0 | 0 | 0.1 | MS-40 | 167.1 | 55.8 |
| 2026-02-01 12:00 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0.2 | MS-40 | 167.9 | 55.8 |
| 2026-02-01 12:15 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.2 | 0 | 0 | 0 | 0.2 | MS-40 | 167.3 | 55.7 |
| 2026-02-01 12:30 |   | 3 | 0 | 0 | 0 | 0.1 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 167.2 | 55.8 |
| 2026-02-01 12:45 |   | 3.2 | 0 | 0 | 0 | 0 |   | 3.1 | 0 | 0 | 0 | 0.1 | MS-40 | 167.6 | 55.8 |
| 2026-02-01 13:00 |   | 2.9 | 0 | 0 | 0 | 0 | HD-70 | 7.8 | 0 | 0 | 0 | 0 | MS-40 | 167.3 | 55.9 |
| 2026-02-01 13:15 |   | 3.1 | 0 | 0 | 0 | 0.2 | HD-70 | 25.1 | 0 | 0 | 0 | 0.2 | MS-40 | 167.4 | 55.8 |
| 2026-02-01 13:30 |   | 3 | 0 | 0 | 0 | 0 | HD-70 | 43.5 | 0 | 0 | 0 | 0 | MS-40 | 167 | 55.8 |
| 2026-02-01 13:45 |   | 3.1 | 0 | 0 | 0 | 0.1 | HD-70 | 60.2 | 0 | 0 | 0 | 0.1 | MS-40 | 167.8 | 55.8 |
| 2026-02-01 14:00 |   | 3 | 0 | 0 | 0 | 0.1 | HD-70 | 77.5 | 0 | 0 | 0 | 0 | MS-40 | 167 | 55.8 |
| 2026-02-01 14:15 |   | 3 | 0 | 0 | 0 | 0.1 | HD-70 | 95.2 | 79.5 | 74 | 12.6 | 20.6 | MS-40 | 166.9 | 55.8 |
| 2026-02-01 14:30 |   | 3 | 0 | 0 | 0 | 0 | HD-70 | 112.6 | 79.4 | 74 | 12.9 | 18.5 | MS-40 | 167.4 | 55.8 |

… (18,181 more rows and more columns in the original file)

## AG-302\_Agitator\_Recommendation.docx

[Open the file](output/AG-302_Agitator_Recommendation.docx) · Word document, 376 KB

**To:** Adaeze Hudson, Engineering Manager **cc:** Nadia Hansen **Ticket:** ENG-26-0418  
**Date:** 10 August 2026 **Prepared by:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**AG-302 is running at its own natural frequency.** In June its shaft and mount rang at 1.28 Hz, which is 77 rpm. When the HMI says 72, the shaft is really turning at 78. The swing moves the shaft 0.078 to 0.086 in at the seal, and the seal is built for 0.030. The seals are not at fault. What has to change is the mount and the shaft.

#### Recommendation

1.  **TK-302, fall shutdown.** Put the drive on a bridge off the building columns (Kestrel C1) and replace the solid shaft extension with 6 in pipe (A4), 156 in long, with stabilizer fins (B6) on the impeller. This lifts the critical speed from 76 to 108 rpm.

2.  **Run HD-70 at 76 rpm, not 72, once Meridian starts.** At 25 wt% the bead needs 5 to 6 percent more speed to stay off the floor. The plan and the HMI stop (74) are both too low.

3.  **TK-303: no mechanical change.** It is stiff enough for 76 rpm. It needs new drive settings, and it becomes the second Meridian tank.

4.  **TK-301: MS-40 only, at 56 rpm, starting now.** It has the same fault in a milder form. Give it the same bridge and pipe in the winter shutdown.

5.  **From this week until October, all HD-70 goes to TK-303** and TK-302 runs MS-40 at HMI 52. TK-303 can carry the 3 or 4 batches a week in the plan.

|            | **Now to 9 Oct**               | **From Mon 2 Nov (Meridian)**    | **After the winter shutdown**                    |
|------------|--------------------------------|----------------------------------|--------------------------------------------------|
| **TK-301** | MS-40 only, 56 rpm             | MS-40 only, 56 rpm               | Bridge and pipe fitted. Third tank fit for HD-70 |
| **TK-302** | MS-40 only, HMI 52 (56 true)   | Rebuilt. HD-70 at 25 wt%, 76 rpm | Same                                             |
| **TK-303** | HD-70, 72 rpm. Takes all of it | HD-70 at 25 wt%, 76 rpm          | Same. Blade check                                |

#### What I need from you

| **Decision**                                                                            | **Amount** | **By**         | **If it is late**                                                                                                                 |
|-----------------------------------------------------------------------------------------|------------|----------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **Release C1, A4 and two sets of B6 for TK-302**                                        | \$50,500   | **Fri 14 Aug** | Seven week lead. After Fri 21 Aug the parts miss the 9 Oct dock date, and Meridian starts with one good HD-70 tank instead of two |
| **Open an MOC: temporary for the interim limits, permanent for the rebuild and 76 rpm** |            | This week      | The interim limits wait, and so does the cut in NH3 risk on the roof                                                              |
| **Release C1 and A4 for TK-301, once AG-302 has passed its water run**                  | \$45,700   | Fri 23 Oct     | After Fri 30 Oct it misses the winter shutdown. TK-301 stays MS-40 only                                                           |

The two phases come to \$96,200, before crane hire, plant labor, freight and a structural check of the columns. Seal repairs on 302 and 301 since October have taken \$100,350 in parts and 356 labor hours. Jason's dual seals for the same two tanks would be \$72,485 and would fail the same way.

**Main risk:** AG-302 needs all five shifts of the fall shutdown, with no slack. The recovery is Mon 19 and Tue 20 Oct, when Christina can spare one tank.

#### 1. Why the seals fail

The 2011 data sheet gives a critical speed of 119 rpm, and the 2025 MOC checked 72 rpm against it. That figure was for the agitator as shipped, bolted straight to the nozzle on a rigid base. Four changes since then, each reasonable on its own, have brought the critical speed and the running speed together.

| **When**     | **What changed**                                    | **Critical, rpm** | **True speed, rpm** | **Ratio** | **What the seals did**       |
|--------------|-----------------------------------------------------|-------------------|---------------------|-----------|------------------------------|
| **2011**     | As shipped, 184 in overhang                         | 117               | 56                  | 0.48      | Packing                      |
| **2023**     | Stool and 16 in longer shaft, on a roof that flexes | 81                | 56                  | 0.69      | No seal changed in two years |
| **Aug 2025** | HD-70 speed raised (MOC-2025-031)                   | 81                | 72                  | 0.89      | First failure after 10 weeks |
| **Jan 2026** | Spare reducer fitted: 28.9:1, not 31.3:1            | 81                | 78                  | 0.97      | 5 to 6 weeks                 |
| **Apr 2026** | Heavy wear impeller, 262 lb, not 212                | 76                | 78                  | **1.02**  | 2 to 3 weeks                 |

Critical speeds are for the tank full of slurry, N-S, the softer direction. They come from a shaft model set to David's bump test. The same model gives 120 rpm for the 2011 dry, rigid case, against Kestrel's 119.

**The HMI is wrong on AG-302.** The PLC works out speed from VFD output using 31.3:1 for all three tanks. The reducer fitted in January is 28.9:1, so true speed is 8.3 percent higher than shown. David's 1x peaks say the same: 1.30 Hz on AG-302 and 1.20 Hz on AG-303, at the same 77.3 Hz VFD output. So does motor current, 11.9 A against 9.8 A. At HMI 74 the motor averages 12.8 A, which is its full load rating.

(picture)

*Figure 1. Historian averages on HD-70, tank full, since February. Points are measured; curves are the standard resonance response. AG-301 falls on the AG-302 curve only when AG-302 is plotted at its true speed.*

Figure 1 shows a resonance, and not a balance fault. With the new impeller, AG-302 gets smoother from HMI 72 to 74 because it has passed the peak. Before April it was still climbing.

**AG-303 does not do the same job.** It turns at a true 72 rpm, its overhang is 180 in and not 200, and its drive has sat on building beams since 2016. Its natural frequency is 1.98 Hz (119 rpm).

**AG-301 is next.** The historian shows it took about a quarter of the HD-70 batches since February. I estimate 0.045 in runout at its seal on HD-70, and it has used two seals this year.

#### 2. What November needs

Vikram's trial found the floor clear at 72 rpm with 18 wt% solids, and grains resting at 70. The standard suspension correlation (Zwietering) raises the speed with solids loading to the power 0.13. Going to 25 wt% takes 72 to **76 rpm**. Checks at 76 rpm with slurry SG 1.23:

| **Check at 76 rpm, 25 wt%**      | **AG-302 rebuilt** | **AG-303 as it is** | **Limit**                  |
|----------------------------------|--------------------|---------------------|----------------------------|
| **Motor power**                  | 8.7 hp             | 8.7 hp              | 10 hp                      |
| **Motor current (fit to trial)** | 11.6 A             | 11.6 A              | 12.8 A                     |
| **Output torque**                | 6,870 in-lb        | 6,870 in-lb         | 11,300 in-lb               |
| **Reducer input speed**          | 2,196 rpm          | 2,379 rpm           | 2,400 rpm                  |
| **Running / critical speed**     | 0.70 (with fins)   | 0.64                | 0.65 plain, 0.80 with fins |
| **Expected seal runout**         | 0.024 in           | 0.019 in            | 0.030 in                   |

AG-303 has almost no speed left above 76 rpm, because its reducer input stops it at 76.7. AG-302 can reach 78 comfortably; its 28.9:1 reducer is the better one for this duty, so keep it.

**Prove 76 rpm before November.** Twenty-five percent is outside the range the correlation was tested on. I ask for one HD-70 batch at 25 wt% in TK-303 in the week of 14 September, sounded at 72, 74 and 76 rpm the way Vikram did in July 2025. If 76 does not clear the floor, we will have six weeks to act.

#### 3. Choosing the fix

Two tests decide it. Running speed should stay below 0.65 of critical, or 0.80 where the impeller has stabilizer fins; this is common mixer practice, and Kestrel should confirm it for this impeller. Expected runout at the seal must be under 0.030 in.

(picture)

*Figure 2. The options at Meridian conditions. Green is what I recommend.*

- **The mount comes first.** A third of the movement at the impeller comes from the stool and roof. Until they are out of it, no shaft on Kestrel's list gets below 0.88.

- **The bridge alone is not enough.** It reaches 0.80 and 0.034 in at the seal. Fins do not rescue it, because their 28 lb takes it to 0.83.

- **Pipe beats bar.** The 6 in pipe is a third stiffer than the 5 in bar and weighs 29 lb/ft against 68. The 5 in pipe (A3) comes out level when full but worse as the tank drains, so I would pay the extra \$800 for A4.

- **Why keep the heavy impeller and add fins.** A 212 lb impeller would give 0.65 without fins, but it is 16 weeks away, and AG-302's standard blades wore from 3/8 to 3/16 in at the tips before April. The fins also cut side load as the tank drains. The second fin set goes with the spare heavy impeller, which must not go into AG-303 without them (0.68).

#### 4. The other ideas, and why not

| **Idea**                                  | **Answer**    | **Why**                                                                                                                                                                                                                                                                                                                            |
|-------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Dual seal PJ-440 (Jason)**              | No            | Its limit is 0.040 in and it would see about 0.078. It stands 6 in taller, which lowers the critical speed to 73 rpm. His own warranty applies only inside the limit. The same PJ-200 has been dry on AG-303 since 2016, so the single seal suits the service.                                                                     |
| **Trim balance to G6.3 (David)**          | No            | The April impeller is balanced to 6 oz-in, about 20 times better than G6.3 at this speed. That leaves 0.06 lb of force. David's survey data is good, and his bump test is what found the answer.                                                                                                                                   |
| **Gussets and repad (Matthew)**           | No            | Matthew is right that the stool walks. But the roof underside and nozzle bore are rubber lined, and welding outside on 1/4 in plate would burn the lining off the inside. The outside work on 302 planned for next week should not start. Gussets alone reach 0.90; with the pipe shaft 0.78 and 0.031 in, still over both limits. |
| **Steady bearing on the floor (Matthew)** | No            | The floor is lined too, so nothing can be welded or bolted to it. UHMW would be running in bead of Mohs 6 to 7 and dry at the end of every transfer. The shaft ends 56 in above the floor. Once the bush wears, the shaft is loose again with debris in the product.                                                               |
| **72 in impeller (Vikram)**               | No            | Vikram's speed is right: it needs 65 rpm. But it takes 13.6 hp from a 10 hp motor and 12,500 in-lb from an 11,300 in-lb reducer, so it needs the \$41,000 drive at 22 weeks. The 66 in also overloads the motor (11.0 hp).                                                                                                         |
| **4-1/2 or 5 in solid shaft (Vikram)**    | No            | On the present mount the added weight cancels the added stiffness. Critical speed goes from 76 to 76 (4-1/2 in) or 74 (5 in).                                                                                                                                                                                                      |
| **Just slow down**                        | Only on MS-40 | Vikram is right that HD-70 leaves a heel at 56 rpm. MS-40 is clear at 50, so it can run slower safely.                                                                                                                                                                                                                             |
| **Monday starts on a settled bed (Ops)**  | No            | Two of nine failures were reported on a Monday, and the vibration is there all through every batch.                                                                                                                                                                                                                                |

#### 5. Plan

| **When**            | **What**                                                                                                   | **Who**                             |
|---------------------|------------------------------------------------------------------------------------------------------------|-------------------------------------|
| **This week**       | HD-70 to TK-303. New limits on 301 and 302. Stop the welding plan. Order released                          | Christina, controls, Matthew, Nadia |
| **By Fri 21 Aug**   | Kestrel measures the TK-302 columns. Structural engineer checks columns and clips with Kestrel's reactions | Kestrel, Nadia                      |
| **Week of 7 Sep**   | MOC approved. PLC ratio on AG-302 corrected. AG-303 limits raised for the trial                            | Adaeze, controls                    |
| **Week of 14 Sep**  | 25 wt% proving batch in TK-303                                                                             | Vikram, Christina                   |
| **Fri 2 Oct**       | Parts due (9 Oct is the limit). Fins fitted to the spare impeller and balanced on the bench                | Nadia, Matthew                      |
| **12 to 16 Oct**    | TK-302: bridge, pipe shaft, alignment, water run. 5.0 of 5 shifts                                          | Matthew, Kestrel                    |
| **19 Oct to 1 Nov** | TK-302 back on HD-70 at 18 wt%, 72 rpm, watched. TK-301 order released by 23 Oct                           | Christina, Nadia                    |
| **Mon 2 Nov**       | Meridian: HD-70 at 25 wt%, 76 rpm, in 302 and 303 (8 slots for 7 batches). MS-40 in 301                    | Christina                           |
| **21 Dec to 1 Jan** | TK-301: same job. Blade checks on 302 and 303. 6 of 8 shifts. Book the crane now                           | Matthew                             |

Both tanks cannot be done in October. Each needs five shifts, and there is one crew and one crane. I chose TK-302 because it is the worst and has the better reducer for 76 rpm.

**Is TK-301 worth \$45,700?** It can stay on MS-40 at 56 rpm, as it did for two years without losing a seal. But from November the plan fills 7 of 8 HD-70 slots and, in most weeks, all 4 of TK-301's. One seal change on 302 or 303 would cost Meridian batches. I recommend it as cover, and it can wait for AG-302's results.

##### Between now and October

Let TK-302 finish the HD-70 batch it was on at the last historian reading (9 August), then switch. Moving HD-70 off 302 and setting HMI 52 (56 rpm true) should bring runout at the seal down to about 0.014 in. Vibration at that setting has averaged 3.9 mils, against 21.7 on HD-70. That is the main protection for the roof. Around it:

- **Vibration alarm** on 301 and 302: above 6 mils for 15 minutes with level over 90 in, call maintenance. Above 10 mils, stop the agitator and clear the roof.

- **Roof:** no entry without a meter. One NH3 reading at each seal every shift. A rising reading means a planned seal change at the next gap, not a wait for the alarm. Pamela to set the number.

- **Whenever 302 is empty:** check the eight coupling studs at 160 ft-lb, and dye-check the stool weld that cracked in July.

- **Seals:** the shelf is empty. Expedite the two on order and keep both for 301 and 302.

- **If HD-70 goes over four batches a week,** put the extra one in 301, never 302. This could happen: the historian shows about six a week since February, and the plan shows three or four. Five of the weeks before shutdown leave TK-303 no spare slot.

- **If 302 leaks again anyway,** leave it down. 301 and 303 hold 8 batches a week against 8 to 10 planned, so we would be up to two a week short.

#### 6. What could change this

- **Kestrel's bridge stiffness is calculated, not tested.** If it came in a third low, AG-302 would be at 0.72, still inside 0.80. The bump test on the last day will tell us.

- **Runout estimates are scaled from four teardown readings,** so take them as plus or minus 25 percent. They do sort our history correctly: every case over 0.030 in lost seals, and every case under it kept them. We measure it directly at commissioning.

- **Draining the tank.** Vibration nearly doubles as the surface passes the impeller. At batch speed that would put both 302 and 303 over 0.030 in from November, so transfers drop to 60 rpm below 80 in. This changes SOP 3.2. Christina should watch the outlet on the first few transfers.

- **AG-303 at 99 percent of its reducer input speed.** Kestrel to confirm it for continuous duty, and to price a 28.9:1 gear set for the old AG-302 reducer now in the shop. That would give AG-303 the same headroom.

- **Changes that were not reviewed as changes.** I found no MOC for the January reducer or the April impeller. The new MOC should cover both, and reducer ratio and impeller weight should count as MOC items from now on.

- **Blade wear** will go faster at 25 wt% and 76 rpm. AG-303 was at 5/16 in in May. Check it in the winter shutdown.

#### 7. Order details for Kestrel (KMS-26-Q1174)

| **Item**               | **Release for TK-302**                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C1 bridge**          | Rotational stiffness at the reducer base not less than **6.0 x 10^7 in-lb/rad about the weaker axis**. No attachment to the tank. Lower bearing centerline 252 in above tank floor, 4 in lower than today. Flexible adaptor for the existing PJ-200 to nozzle N1. Kestrel to measure columns, supply a drawing and state column reactions before cutting steel.                                                                                                 |
| **A4 extension**       | **156.0 in coupling face to impeller centerline** (not 160; the reducer drops 4 in). 6 in Sch 80 316L pipe, 6.625 OD x 5.761 ID, sealed and air tested. Straight within .003 in/ft and .030 TIR overall. Impeller end 4.000 +.000/-.003 with 1 x 1/2 hook keyway. Top end to carry an 11 in OD coupling half, register and eight 3/4-10 holes to match our low speed shaft. The old half is shrunk on the old shaft, so **confirm a new half is in the price**. |
| **B6 fins**            | Two sets, to suit the 60 in heavy wear blade (B3). State the speed ratio allowed with fins, and any added power.                                                                                                                                                                                                                                                                                                                                                |
| **Confirm in writing** | 2,395 rpm continuous input on AG-303. 11,300 in-lb rating for the 28.9:1 unit, s/n 08-0221. Price held for the TK-301 set to 23 October.                                                                                                                                                                                                                                                                                                                        |
| **TK-301 (later)**     | Same C1 and A4, 156.0 in. No fins with its own 212 lb impeller. Check its as-built dimensions first.                                                                                                                                                                                                                                                                                                                                                            |

(picture)

*Figure 3. TK-302 today and after the fall shutdown. Dimensions in inches. Schematic, not to fabrication detail.*

The calculations are in AG-300_Agitator_Calculations.xlsx. The last row of the Rotor sheet takes any new combination.

#### Pull-out A. TK-302 work scope, fall shutdown, 12 to 16 October 2026

**No welding, cutting or grinding on the tank, roof or nozzle N1, inside or out. All of it is rubber lined.** Column clip work is on the building side only, under a hot work permit.

| **Before the shutdown**                                                                                                                 | **Done by** |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Parts checked against Section 7 on arrival: 156.0 in coupling face to impeller centerline, bores, keyway, stud holes                    | 2 to 9 Oct  |
| Spare heavy impeller from stores: fit one fin set, static balance assembled to 10 oz-in, mark blades to hub, strip for the 24 in manway | 9 Oct       |
| On hand: eight new 3/4-10 B8M Cl 2 studs, N1 gasket, one PJ-200, crane, strobe, dial gauges, NH3 meter                                  | 9 Oct       |
| Bolt column clips while TK-302 is running, if Kestrel's design allows. This is the only way to gain time                                | 9 Oct       |
| TK-302 drained, washed, locked out and gas-free, ready for Monday 1st hour                                                              | Sun 11 Oct  |

| **Shift**                   | **Work**                                                                                                                                                                                                                                                |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon to Wed (3.0)**        | Lower and support the old extension and impeller, then take them out. Lift off the drive. Remove the stool and tag it. Check the low speed shaft under the seal for fretting. Set the bridge, sole plate and N1 flexible adaptor. Set the reducer level |
| **Thu to Fri noon (1.5)**   | Pipe extension in through N1. Studs to 160 ft-lb in a cross pattern. Finned impeller on through the manway, hook key and both set screws. Refit or replace the PJ-200 to its setting drawing                                                            |
| **Fri afternoon (0.5)**     | Alignment, pull test, water to 166 in, bump test, water run                                                                                                                                                                                             |
| **Mon to Tue 19 to 20 Oct** | Recovery days. Use them only if needed, and tell Christina by Thursday noon                                                                                                                                                                             |

| **Hand back when**                            | **Reading to get**                                                      | **If not**                                    |
|-----------------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------|
| **Impeller centerline above floor**           | 56 in, +/- 1/4                                                          | Adjust hub (has 2 in either way)              |
| **Coupling face / lower bearing above floor** | 212 in / 252 in                                                         | Stop: wrong extension or mount height         |
| **Shaft turned by hand**                      | 0.005 TIR at coupling, 0.030 TIR at impeller hub, max                   | Clean the coupling register and redo it       |
| **150 lb pull at hub, through M1**            | Hub moves about 0.9 in, 1.0 max (about 1.9 today)                       | Check bridge bolts and sole plate             |
| **Bump test, water at 166 in, N-S and E-W**   | **1.75 Hz or higher** (1.83 expected)                                   | Hold at 72 rpm, 18 wt%. Engineering to review |
| **True speed by strobe at HMI 76**            | 76 rpm, +/- 0.5, at 75.3 Hz                                             | PLC ratio is not 28.9                         |
| **Runout at seal, water, 76 rpm for 1 hour**  | **0.022 TIR max** (0.019 expected; slurry reads about a quarter higher) | Do not release to 25 wt%                      |
| **Motor current in water at 76 rpm**          | About 10 A, 12.8 max                                                    | Check speed                                   |

**Drawings to mark up as built:** 300-M-014 sheet 1 (mount, 156 in, 196 in overhang, 262 lb + fins) and data sheet KMS-11-0387 (ratio 28.9, impeller). **TK-301 in December is the same job:** keep its own impeller if blades are 5/16 in or more at the leading edge, and expect 1.99 Hz in the bump test.

#### Pull-out B. Settings for controls

True rpm = VFD output Hz x 29.167 / reducer ratio. The speed block is shared by all three tanks. AG-302 needs its own ratio. Step 1 only lowers speeds; the operator makes the change below 80 in by hand until it is programmed.

|                                                                            | **AG-301**     | **AG-302**           | **AG-303**                        |
|----------------------------------------------------------------------------|----------------|----------------------|-----------------------------------|
| Reducer ratio fitted                                                       | 31.3           | **28.9**             | 31.3                              |
| **Step 1. This week, PLC not yet changed**                                 |                |                      |                                   |
| Grade                                                                      | MS-40 only     | MS-40 only           | HD-70 first                       |
| HMI set                                                                    | 56             | **52** (= 56.3 true) | HD-70 72, MS-40 56                |
| Operator trim                                                              | -4 / 0         | -4 / 0               | HD-70 0 / +2                      |
| VFD max output                                                             | 61.0 Hz        | **56.0 Hz**          | 80 Hz (no change)                 |
| MS-40, level below 80 in                                                   | HMI 50         | HMI 46 (= 50 true)   | No change                         |
| **Step 2. Week of 7 Sep, with the MOC**                                    |                |                      |                                   |
| PLC ratio in speed block                                                   | 31.3           | **Change to 28.9**   | 31.3                              |
| HMI set                                                                    | 56             | **56** (now true)    | As step 1. Trial batch 72, 74, 76 |
| HMI upper stop                                                             | 56.5           | 56.5                 | 76.5                              |
| VFD max output                                                             | 61.0 Hz        | 56.0 Hz              | **82.1 Hz**                       |
| MS-40, level below 80 in                                                   | 50             | 50                   | No change                         |
| **Step 3. From 19 Oct, AG-302 handed back**                                |                |                      |                                   |
| HD-70 at 18 wt%                                                            | Not allowed    | 72 (71.3 Hz)         | 72 (77.3 Hz)                      |
| HD-70, level below 80 in                                                   |                | 60 (59.5 Hz)         | No change                         |
| HMI upper stop / VFD max                                                   | 56.5 / 61.0 Hz | **78 / 77.3 Hz**     | 76.5 / 82.1 Hz                    |
| **Step 4. From Mon 2 Nov, Meridian**                                       |                |                      |                                   |
| HD-70 at 25 wt%                                                            | Not allowed    | **76** (75.3 Hz)     | **76** (81.6 Hz)                  |
| Operator trim on HD-70                                                     |                | 0 / +2               | 0 / +0.5                          |
| MS-40                                                                      | 56 (60.1 Hz)   | 56 (55.5 Hz)         | 56 (60.1 Hz)                      |
| HD-70, level below 80 in                                                   |                | 60 (59.5 Hz)         | 60 (64.4 Hz)                      |
| **Step 5. January, AG-301 handed back: same settings as AG-303 in step 4** |                |                      |                                   |

| **Alarm or trip**                                        | **Setting**                                                                  |
|----------------------------------------------------------|------------------------------------------------------------------------------|
| Vibration, steps 1 and 2, level above 90 in, 301 and 302 | 6 mils for 15 min: call maintenance. 10 mils for 1 min: stop and clear roof  |
| Vibration, AG-303, level above 90 in                     | 4 mils for 15 min: call maintenance (runs at 2.2, highest 3.2)               |
| Vibration, 302 from step 3                               | Twice the commissioning reading. Set it on the day                           |
| Motor current                                            | Alert at 12.4 A for 1 min. Keep the SOP action at 12.8 A                     |
| Reducer input speed, all                                 | Never above 2,400 rpm. On 31.3:1 that is 76.7 rpm true; on 28.9:1 it is 83.0 |
| LSL-30x low level trip                                   | No change, 17 in                                                             |
| Agitator start permissive                                | No change, level above 84 in                                                 |

**SOP-12-030 changes that go with the MOC:** Table 1 speeds and trims as above; 3.2, drop to 60 rpm on HD-70 or 50 on MS-40 when level falls below 80 in; 4, replace "Finish the batch" on walkway vibration with the alarm actions above. Speeds in the SOP are true shaft speeds once step 2 is done.
