# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SII-P-2658\_Ostrander\_damped\_2000g\_proposal.docx

[Open the file](output/SII-P-2658_Ostrander_damped_2000g_proposal.docx) · Word document, 684 KB

**Damped 2000 g accelerometer, drop-in for the SI-64U**

| **Prepared for**      | **Ostrander Safety Systems: Susan Peterson, Instrumentation; Gregory Flores, Purchasing** |
|-----------------------|-------------------------------------------------------------------------------------------|
| Reference             | OSS-TR-0417 Rev B, 24 November 2026                                                       |
| Proposal no. and date | SII-P-2658, 18 December 2026                                                              |
| Contact               | Ashley Ramos, Applications Engineering, ashley.ramos@stillwater-impact.com                |

#### Summary

We propose a gas-damped accelerometer that replaces the SI-64U one for one. It has a new silicon die in the housing, hole pattern and cable you use now, so it goes on the same blocks with the same screws.

**It is designed to meet every must in OSS-TR-0417 Rev B, if damping is fitted with natural frequency held** (see “One definition we need to agree”). That is with every fabrication tolerance at its worst. Of your five technical targets it meets three: sensitivity, damping at 23 °C and mass. It meets the transverse target on most units but not all. It misses the temperature-coefficient target, at −0.13 %/°C against ±0.10.

|                                    | **You asked for**  | **We offer**        |
|------------------------------------|--------------------|---------------------|
| Unit price at 1,500 per year       | \$420 target       | **\$400**           |
| Development charge (NRE), one time | \$200,000 budgeted | **\$181,000**       |
| 12 working prototypes              | 30 September 2027  | **23 August 2027**  |
| Production release                 | 31 March 2028      | **10 January 2028** |

What changes on the dummy:

- **The ringing goes.** At its 26 kHz resonance the SI-64U multiplies its input more than 70 times. We calculate about 1.4 times at most for the new part, at any frequency.

- **It is designed to survive 10,000 g on all three axes.** The SI-64U is rated at 5,000 g.

- **Output is at least 0.020 mV/V/g at 23 °C.** Your 5 V in-dummy recorders can keep their gain settings.

- **Closing up the gaps on the SI-64U would not do it.** You asked; the numbers are under Alternatives considered.

These are calculated values, checked against parts we have built. The August 2027 prototypes are the first direct proof. To hold the dates we need your order by 1 February 2027. We also need your agreement on how damping is fitted, because our answers on lines 5 and 6 depend on it.

#### Proposed design

A square silicon mass hangs on four thin silicon beams inside a sealed cavity filled with dry nitrogen. When the mount accelerates, the mass lags, the beams bend, and eight resistors on the beams turn the bending into a voltage. That is how the SI-64U works too. Two things change.

- **The gaps above and below the mass go from 20 µm to 5 µm.** Nitrogen has to squeeze in and out of that thin gap as the mass moves. This is the damping. There is no oil. Nitrogen viscosity changes by about 14% from 0 to 50 °C, so damping stays close to its room value.

- **The beams are longer and more flexible, so the mass reaches the glass caps before the beams are overstressed.** From about 7,400 g the mass rests flat on a cap, and the beams can bend no further.

(picture: Plan view of the die with four numbered beams and the proof mass, a section through the die showing 5 micrometre gaps above and below the mass, and a detail of one beam with its two resistors. All dimensions in micrometres.)

Figure 1. The sensing die. The caps, 400 µm glass, are bonded to the frame above and below.

(picture: Four panels: the mass lagging with the beams bent, the mass resting on the cap in overrange, the full bridge circuit, and the die inside the housing with mounting dimensions.)

Figure 2. How it works. Movement in (a) and (b) is exaggerated. Each bridge arm pairs beams from diagonally opposite corners, so rocking of the mass cancels.

Table 1. Main dimensions

| **Item**                              | **Proposed**                      | **SI-64U**                | **Fabrication tolerance** |
|---------------------------------------|-----------------------------------|---------------------------|---------------------------|
| Beams: length × width × thickness, µm | 370 × 80 × 25 (four)              | 240 × 74 × 20 (four)      | ±1, ±1, ±0.5              |
| Mass, µm                              | 1035 × 1035 × 406                 | 1000 × 1000 × 401         | ±10 in thickness          |
| Gap to cap, top and bottom, µm        | 5.0                               | 20                        | ±0.2 each                 |
| Resistors                             | Same implant and layout as SI-64U | Eight, two per bridge arm |                           |
| Die outline, mm                       | 2.48 × 2.14                       | 2.18 × 2.10               |                           |
| Housing, header, cable                | HS-64, CH-30, 3 m shielded        | Same                      |                           |
| Mass without cable, g                 | 0.95                              | 0.95                      |                           |

The die sits in the CH-30 ceramic header inside the HS-64 anodized aluminum housing, 10.2 × 10.2 × 5.1 mm, with two through holes for M1.4 screws. The 4-conductor shielded cable is 3 m long and strain relieved at the housing.

#### Predicted performance

“Worst case” below means all 64 combinations of the tolerances in Table 1, each at its limit. Damping and response are also taken at 0, 23 and 50 °C, with a further ±4% for error in the damping formula. Adding the unit-to-unit scatter seen on SI-64U parts, by root-sum-square, gives the same sensitivity floor of 0.020 mV/V/g.

Table 2. Predicted values

| **Quantity**                                     | **Nominal**   | **Worst case**              | **Rests on**                                                |
|--------------------------------------------------|---------------|-----------------------------|-------------------------------------------------------------|
| Sensitivity at 23 °C, mV/V/g                     | 0.0217        | 0.0201 to 0.0235            | Beam formula, set to SI-64U measurements                    |
| the same, mV/g at 10 V / at 5 V                  | 0.217 / 0.109 | 0.201 / 0.100 min           |                                                             |
| Undamped natural frequency, kHz                  | 19.2          | 18.2 to 20.2                | Beam formula, set to measured parts                         |
| Damping ratio at 23 °C                           | 0.52          | 0.42 to 0.64                | Gas-film formula, checked on three test structures          |
| Damping ratio, 0 to 50 °C                        | 0.49 to 0.55  | 0.40 to 0.69                | Same, with nitrogen viscosity at each temperature           |
| Amplitude at 5 kHz re 100 Hz                     | 1.03 (1.00)   | 1.00 to 1.05 (0.96 to 1.02) | Second-order response. In brackets: with gas-film stiffness |
| Time delay, 100 to 1650 Hz, µs                   | 8.6           | 11.7 max                    | Second-order response                                       |
| Highest amplitude at any frequency               | 1.1           | 1.4                         | Gas-film model                                              |
| First contact with a cap, g                      | 7,400         | 6,400 min                   | Stiffness and gap                                           |
| Peak stress, 10,000 g on the sensitive axis, MPa | 409           | 436                         | Set by the gap. Our limit is 500                            |
| Peak stress, 10,000 g across the beams, MPa      | 425           | 465                         | Mass rocks and beams bend sideways                          |
| Peak stress, 10,000 g along the beams, MPa       | 189           | 209                         | Mass rocks                                                  |
| Nonlinearity to 2000 g, % of full scale          | 0.2           | under 0.8                   | Beam stretch, plus the largest SI-64U reading (0.55)        |

Our 500 MPa stress limit has held on every production die since 2019. Flat contact on the glass has been tested to 12,000 g with no cracked caps and no stuck masses. In a side shock the mass tilts by at most 3.6 µm at its corners, less than the smallest gap of 4.8 µm, so it does not touch.

(picture: Left, calculated amplitude response of the SI-64U with a sharp peak near 26 kHz and of the proposed part, nearly flat. Right, calculated response to a 0.05 millisecond strike: the SI-64U rings on, the proposed part settles at once.)

Figure 3. Calculated response. (a) includes gas-film stiffness for the proposed part; its band is before the ±4% formula error. (b) uses the simple second-order model for both.

##### The arithmetic, so you can check it

| **Step**                       | **Formula and inputs**                                                                                                        | **Nominal**   |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------|
| Mass, m                        | (1035 µm)² × 406 µm × 2330 kg/m³                                                                                              | 1.013 mg      |
| Stiffness, k                   | 4·E·b·h³/L³, with E = 169 GPa, b = 80, h = 25, L = 370 µm                                                                     | 16,680 N/m    |
| Natural frequency              | 0.94 × √(k/m)/2π. The 0.94 is for give at the beam roots                                                                      | 19.2 kHz      |
| Stress at the beam root, per g | 3·(m·9.807/4)·L/(b·h²)                                                                                                        | 0.0552 MPa/g  |
| Sensitivity                    | 0.97 × 47 × 10⁻¹¹/Pa × stress per g × (1 − 50/370). The last term averages over a 40 µm resistor centered 25 µm from the root | 0.0217 mV/V/g |
| First contact                  | 0.94² × k × 5.0 µm/(m·9.807)                                                                                                  | 7,400 g       |
| Stress on the stop             | Stress per g × g at first contact                                                                                             | 409 MPa       |
| Damping ratio                  | 2 × 0.4217·µ·(1035 µm)⁴/(5.0 µm)³ ÷ (2·m·ω), with ω at 19.2 kHz and µ = 1.77 × 10⁻⁵ Pa·s ÷ (1 + 6 × 0.067/5.0)                | 0.52          |
| Side shock across the beams    | 10,000 g × 1.10 for overshoot, acting 190.5 µm below the beams: 235 MPa from rocking + 190 MPa from sideways bending          | 425 MPa       |

##### How well the method matches parts we have built

| **Part**                                   | **Quantity**           | **Calculated** | **Measured**                   |
|--------------------------------------------|------------------------|----------------|--------------------------------|
| SI-64U, 31 parts, October to November 2026 | Natural frequency, kHz | 26.3           | 26.4 mean (25.9 to 27.2)       |
|                                            | Sensitivity, mV/V/g    | 0.0201         | 0.0201 mean (0.0191 to 0.0207) |
| Test structure 1: 800 µm mass, 4.0 µm gap  | Damping ratio          | 0.47           | 0.46                           |
| Test structure 2: 800 µm mass, 5.0 µm gap  | Damping ratio          | 0.24           | 0.25                           |
| Test structure 3: 1000 µm mass, 5.0 µm gap | Damping ratio          | 0.39           | 0.38                           |

The 0.94 and 0.97 factors come from earlier parts including the SI-64U, so the first two lines show consistency. The damping lines are an independent check.

##### One definition we need to agree: how damping is fitted

Your specification takes damping ratio and natural frequency from a second-order fit, 100 Hz to 10 kHz. The gas film also acts as a small spring at the upper end of that range. If both values are left free, the fit reads the spring as a higher frequency and more damping. Our nominal design would read about 0.69 at 26.6 kHz, not 0.52 at 19.2 kHz, and the most damped units would read up to about 1.1, over your 0.8 limit. The sensor and its output are the same in both cases.

We quote damping with natural frequency **held at the value measured on uncapped dies**, and ask you to accept on that basis. Delivered parts are sealed, so you cannot measure that value yourselves. We will measure it on uncapped dies from every wafer and put it on each part’s certificate, for use in your fit.

If you need both left free, the candidate is a 5.5 µm bottom gap. It has costs, and it does not yet meet every must on paper:

- **Damping.** A free fit would read 0.40 to about 0.85 over all cases, so the most damped units could still pass 0.8. The line 5 target goes as well: at 23 °C the worst units read 0.37 with frequency held, or 0.78 with both free.

- **Response.** At 5 kHz the worst case is +5.5% on the simple model, outside your ±5%. With gas-film stiffness it is +3.3%.

- **Stress.** The worst case at 10,000 g on the sensitive axis rises from 436 to 478 MPa, against our 500 limit.

Part of the first engineering lot will be built at that gap. The measurements will show whether it meets your musts, and the choice stays open until then.

#### Response to requirements

Line numbers are yours. “Meets” is a design prediction at worst case until prototypes confirm it. A dash means you set no target.

Table 3. Line-by-line answer to Section 2

| **No.** | **Requirement**                                        | **What we predict**                                                                                                                                 | **Must** | **Target**    |
|---------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------|
| 1       | Range ±2000 g                                          | Linear to 2000 g. First contact at 6,400 g or higher                                                                                                | Meets    | –             |
| 2       | Sensitivity 0.015 mV/V/g min; target 0.020             | 0.0217 nominal, 0.0201 min                                                                                                                          | Meets    | Meets         |
| 3       | Amplitude ±5% to 5000 Hz                               | +4.8% / −4.1% at worst, across both models                                                                                                          | Meets    | –             |
| 4       | Natural frequency 18 kHz min                           | 19.2 kHz nominal, 18.2 min, measured on uncapped dies                                                                                               | Meets    | –             |
| 5       | Damping at 23 °C, 0.3 to 0.8; target 0.4 to 0.7        | 0.42 to 0.64, natural frequency held in the fit. See “One definition we need to agree”                                                              | Meets    | Meets         |
| 6       | Damping 0 to 50 °C, 0.3 to 0.8                         | 0.40 to 0.69, natural frequency held in the fit, as line 5                                                                                          | Meets    | –             |
| 7       | Time delay 15 µs max                                   | 11.7 µs max                                                                                                                                         | Meets    | –             |
| 8       | 10,000 g, three axes. Zero change 2 mV, sensitivity 1% | 465 MPa worst case against our 500 limit. SI-64U zero change after 5,000 g was 0.35 mV or less. The 10,000 g result is to be shown in qualification | Meets    | –             |
| 9       | Nonlinearity ±1% of full scale                         | Under 0.8%                                                                                                                                          | Meets    | –             |
| 10      | Transverse 3% max; target 2%                           | SI-64U, same beam and bridge layout: 1.5% mean, 2.1% max. Two of 31 were over 2%                                                                    | Meets    | Meets in part |
| 11      | Zero output ±25 mV at 10 V                             | SI-64U, same bridge and trim: −24.4 to +14.1 mV. Checked on every unit                                                                              | Meets    | –             |
| 12      | Zero shift ±3 mV, 0 to 50 °C                           | SI-64U: −2.1 to +2.0 mV on 31 parts. 3 sigma is about 3 mV, so it is checked on every unit                                                          | Meets    | –             |
| 13      | Tempco ±0.15 %/°C; target ±0.10                        | −0.13 nominal, −0.14 worst. No external parts                                                                                                       | Meets    | Does not meet |
| 14      | Excitation 2 to 10 V DC                                | 2 to 10 V. Output is proportional to excitation                                                                                                     | Meets    | –             |
| 15      | Input and output resistance 1.5 to 6 kohm              | 2.1 kohm, both                                                                                                                                      | Meets    | –             |
| 16      | Envelope and mounting, Figure 1                        | HS-64, 10.2 × 10.2 × 5.1 mm, as you buy now                                                                                                         | Meets    | –             |
| 17      | Mass 1.2 g max; target 1.0 g                           | 0.95 g                                                                                                                                              | Meets    | Meets         |
| 18      | 4-conductor shielded cable, 3 m, strain relieved       | Same cable as SI-64U                                                                                                                                | Meets    | –             |

#### Alternatives considered

##### Closing the gaps on the SI-64U

Susan asked whether we could simply do this. We cannot, because the SI-64U’s beams are too stiff for the job. Any gap that gives the right damping is too wide to stop the mass before the beams pass 500 MPa. A gap narrow enough to protect the beams overdamps the part.

| **Gap on today’s SI-64U die, µm** | **Damping ratio** | **Mass reaches the cap at** | **Stress at 10,000 g** | **0.3 to 0.8?** | **Under 500 MPa?** |
|-----------------------------------|-------------------|-----------------------------|------------------------|-----------------|--------------------|
| 3.0                               | 1.58              | 8,400 g                     | 467 MPa                | No              | Yes                |
| 3.5                               | 1.01              | 9,800 g                     | 544 MPa                | No              | No                 |
| 4.0                               | 0.69              | 11,200 g                    | 557 MPa                | Yes             | No                 |
| 5.0                               | 0.36              | 14,000 g                    | 557 MPa                | Yes             | No                 |
| **New die, 5.0**                  | **0.52**          | **7,400 g**                 | **409 MPa**            | **Yes**         | **Yes**            |

Nominal values, sensitive axis. The same arithmetic puts the SI-64U at 500 MPa near 9,000 g. That leaves little or no margin in the 7,000 to 9,000 g hits you described.

##### Other routes

- **A temperature-compensating resistor on the die.** It would bring the tempco to about −0.08 %/°C and meet your target. It costs 30% of the output, and the lowest units would fall to 0.014 mV/V/g, under your must. We chose output.

- **A higher-output implant.** It gives 32% more signal, but its tempco is −0.24 %/°C, or −0.19 with the compensating resistor. Either fails line 13.

- **Stiffer beams.** Shorter beams would lift natural frequency to 23.6 kHz. Nominal output drops to 0.018 mV/V/g, below your target.

- **Oil damping.** You ruled it out, and we agree. Oil thins as it warms far more than nitrogen thickens.

- **Filtering in the recorder.** The overload happens ahead of the anti-alias filter, so the ringing has to be stopped in the sensor.

#### Risks and how we will settle them

| **Risk**                   | **Why it matters**                                                                                                     | **How and when we settle it**                                                                          | **If it goes wrong**                                                                      |
|----------------------------|------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| Side-shock stress          | 465 MPa of 500 at worst case, by hand calculation. This is our thinnest margin                                         | Finite-element model of all three axes before design review, 22 March 2027. Shock tests on lot 1 parts | Wider beams and a larger mass, at no loss of output. Fixed on paper before masks are made |
| Gap control                | A 0.2 µm change in both gaps moves damping by about 11%                                                                | Measure gaps and damping on every lot 1 wafer                                                          | Gaps move in 0.5 µm steps for lot 2, with the same beams                                  |
| 25 µm beams                | Our correction factors come from 20 µm beams                                                                           | Frequency on uncapped lot 1 dies, before assembly                                                      | Beam length or width trimmed in the lot 2 mask fix                                        |
| Damping at large motion    | Quoted ratios are for small motion. At a 2000 g peak the mass uses 27% of the gap and film damping is about 50% higher | Compare pulse shape with a reference on the Hopkinson bar, 200 to 2000 g                               | Wider bottom gap, at the cost in response and stress given under Predicted performance    |
| Zero change after 10,000 g | SI-64U data stop at 5,000 g                                                                                            | Lot 1 shock tests, then outside-lab qualification: powered, 5 hits each way on 3 axes                  | Lot 2 is in the plan to carry the fix                                                     |

All prototypes and qualification units get a full frequency sweep. In production we will sweep samples from every wafer and measure natural frequency on uncapped dies from every wafer. We will check sensitivity, linearity, zero, and zero shift from 0 to 50 °C on every unit.

#### Program and price

Table 4. Dates, from an order on 1 February 2027

| **Phase**                                             | **Weeks** | **Ends**            |
|-------------------------------------------------------|-----------|---------------------|
| Design, through critical design review                | 7         | 22 March 2027       |
| Masks                                                 | 3         | 12 April 2027       |
| Engineering lot 1                                     | 13        | 12 July 2027        |
| Assembly and characterization. **12 prototypes ship** | 6         | **23 August 2027**  |
| Engineering lot 2, with any mask fix                  | 13        | 22 November 2027    |
| Qualification and **production release**              | 7         | **10 January 2028** |

Prototypes land five weeks before your date and production release eleven weeks before. A later order moves every date by the same amount.

Table 5. Budgetary prices, US dollars

| **Annual quantity**                | **Unit price** |
|------------------------------------|----------------|
| 600                                | \$500          |
| 1,500                              | **\$400**      |
| 3,000                              | \$355          |
| Development charge (NRE), one time | **\$181,000**  |

The unit price includes calibration at 100 Hz, shock linearity, the 3 m cable, and a certificate that gives the natural frequency for the damping fit. The NRE covers design, masks, two engineering lots, fixtures, the 12 prototypes, characterization and outside-lab qualification.

#### Assumptions

- The order is placed by 1 February 2027, and unit prices are for the annual quantity taken within one year.

- Natural frequency is accepted from our uncapped-die measurement, and damping ratio with that value held in the fit, as described under Predicted performance.

- Lines 10 to 13 and 15 carry over measurements from 31 SI-64U parts, because the resistors, bridge and housing do not change.

- The housing stays exactly as you buy it today.

Prices are budgetary, in US dollars, FOB Dayton, and valid for 60 days. Predicted values are design estimates until confirmed on prototypes.

## SII-P-2658\_sizing\_workbook\_INTERNAL.xlsx

[Open the file](output/SII-P-2658_sizing_workbook_INTERNAL.xlsx) · Excel workbook, 153 KB

**Sheet: Design**

| Damped 2000 g sensing element: design inputs and result |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change a yellow cell. Everything in the workbook recalculates, including the 64 tolerance corners. INTERNAL: cost, yield and lab data are in this file. |   |   |   |   |   |   |   |   |
| Design input | Value | Unit | Rule check | Rule |   |   |   |   |
| Device layer = beam thickness | 25 | µm | OK | 15, 20 or 25 stocked |   |   |   |   |
| Beam length | 370 | µm | OK | 150 min |   |   |   |   |
| Beam width | 80 | µm | OK | 40 min |   |   |   |   |
| Mass side, square, full thickness | 1035 | µm | OK | sets die size |   |   |   |   |
| Cap gap, top | 5 | µm | OK | 3.0 to 20, steps of 0.5 |   |   |   |   |
| Cap gap, bottom | 5 | µm | OK | 3.0 to 20, steps of 0.5 |   |   |   |   |
| Implant | B | A or B | OK | A or B |   |   |   |   |
| On-die span resistor | No | Yes or No | OK | Yes or No |   |   |   |   |
| Beam edge to mass corner | 10 | µm | OK | 5 µm root radius must fit |   |   |   |   |
| Trench on the two sides without beams | 50 | µm | OK | 30 min |   |   |   |   |
| Follows from the inputs | Value | Unit | Rule check | Rule |   |   |   |   |
| Beam spacing on one side, center to center | 935 | µm |   |   |   |   |   |   |
| Open space between beams on one side | 855 | µm | OK | 100 min |   |   |   |   |
| Die, along the beams | 2.475 | mm | OK | 3.0 max, CH-30 header |   |   |   |   |
| Die, across the beams (frame + 0.30 pad ledge) | 2.135 | mm | OK | 3.0 max, CH-30 header |   |   |   |   |
| Bridge resistance | 2.0736 | kohm | OK | 1.5 to 6, line 15 |   |   |   |   |
| Coefficient in use | 47 | 10⁻¹¹/Pa |   |   |   |   |   |   |
| Output kept after span resistor | 1 |   |   |   |   |   |   |   |
| Result against OSS-TR-0417 Rev B |   |   |   |   |   |   |   |   |
| Worst case = all 64 combinations of the PR2 tolerances, at 0, 23 and 50 °C, with ±4% damping model error on top. |   |   |   |   |   |   |   |   |
| Characteristic (customer line) | Nominal | Worst low | Worst high | Must | Target | Must met? | Target met? | Where it comes from |
| Sensitivity, mV/V/g (2) | 0.0217 | 0.0201 | 0.0235 | 0.015 min | 0.020 min | OK | Met | Hand calc × 0.97. At 5 V the worst corner gives 5 × this in mV/g |
| Amplitude at 5 kHz re 100 Hz, simple model (3) | 1.0303 | 1.0018 | 1.048 | 0.95 to 1.05 |   | OK |   | Second-order response |
| Amplitude at 5 kHz, with gas-film stiffness (3) | 0.9983 | 0.9594 | 1.022 | 0.95 to 1.05 |   | OK |   | Compressible film, ±4% error included: lowest from the most damped corner at 50 °C, highest from 0 °C |
| Undamped natural frequency, kHz (4) | 19.1952 | 18.2188 | 20.216 | 18 min |   | OK |   | Hand calc × 0.94 |
| Damping ratio, 23 °C (5) | 0.5189 | 0.4213 | 0.6417 | 0.3 to 0.8 | 0.4 to 0.7 | OK | Met | Squeeze film, natural frequency held |
| Damping ratio, 0 to 50 °C (6) | 0.5189 | 0.3951 | 0.6852 | 0.3 to 0.8 |   | OK |   | Viscosity at 0 and 50 °C |
| Time delay, 100 to 1650 Hz, µs (7) | 8.6461 |   | 11.7183 | 15 max |   | OK |   | Phase / frequency |
| Peak stress at 10,000 g, sensitive axis, MPa (8) | 409.044 |   | 436.269 | 500 max (ours) |   | OK |   | Mass is on the cap. Stress set by the gap |
| same, if the beam roots gave nothing, MPa | 462.929 |   | 493.74 | for information |   | OK |   | Upper bound: whole gap taken up in beam bending. Not counted as a must |
| Peak stress at 10,000 g, along the beams (X), MPa (8) | 188.582 |   | 208.554 | 500 max (ours) |   | OK |   | Rocking + axial load |
| Peak stress at 10,000 g, across the beams (Y), MPa (8) | 424.925 |   | 464.804 | 500 max (ours) |   | OK |   | Rocking + sideways bending. Closest to the limit; first FEA job |
| Mass corner travel in side shock, µm | 3.1843 |   | 3.6263 | under smallest gap |   | OK |   | Keeps contact flat, the only kind that has been tested |
| First contact with the cap, g | 7416.41 | 6413.85 | 8555.23 | 2,500 min (ours) |   | OK |   | Linear to here. 1.25 × range |
| Peak stress at 2000 g, MPa | 110.308 |   | 119.353 | 200 max (ours) |   | OK |   | DG-022 sec. 4 |
| Nonlinearity, % of full scale (9) | 0.2094 |   | 0.7594 | ±1 |   | OK |   | Beam stretch, plus the worst SI-64U reading |
| Transverse sensitivity, % (10) | 1.529 | 0.7 | 2.1 | 3 max | 2 max | OK | In part | Carried over from SI-64U: same beam arrangement and bridge |
| Zero output at 10 V, mV (11) | -0.371 | -24.4 | 14.1 | ±25 |   | OK |   | Carried over. One SI-64U read -24.4, so trim and check every unit |
| Zero shift 0 to 50 °C at 10 V, mV (12) | 0.16 | -2.1 | 1.99 | ±3 |   | OK |   | Carried over. 3 sigma is about 3 mV, so there is no spare margin. The proposal promises a 0 to 50 °C check on every unit; that test time is not in the cost sheet |
| Sensitivity tempco, %/°C (13) | -0.13 | -0.1372 | -0.1222 | ±0.15 | ±0.10 | OK | Missed | Implant value, with the SI-64U unit spread |
| All musts met, and all layout rules kept? | Yes |   |   |   |   |   |   |   |
| Target lines not fully met | 2 |   |   |   |   |   |   |   |

**Sheet: Nominal**

| Nominal hand calculation, one step at a time |   |   |   |   |   |
|---|---|---|---|---|---|
| Inputs come from Design. Formula in words on the right. |   |   |   |   |   |
| Step | Value |   |   | Unit | How |
| Spring and mass |   |   |   |   |   |
| Mass | 1.0134 |   |   | mg | W² × (device + oxide + handle) × density |
| Beam stiffness, four beams in parallel | 16682.1 |   |   | N/m | 4 × E·b·h³/L³. Guided-fixed beams, 12EI/L³ each |
| Natural frequency by hand | 20.4204 |   |   | kHz | √(k/m)/2π |
| Deflection at 2000 g | 1.3484 |   |   | µm | a/ω², with the expected frequency |
| as a share of the smaller gap | 0.2697 |   |   |   | Film damping at the peak rises with this; see row 32 |
| Natural frequency, expected | 19.1952 |   |   | kHz | × 0.94. Beam roots give a little |
| Stress and output |   |   |   |   |   |
| Root stress per 1000 g | 55.1539 |   |   | MPa | 3·F·L/(b·h²), F = one quarter of the inertia load |
| Average over the resistor / root | 0.8649 |   |   |   | Stress falls in a straight line to zero at mid-beam. Resistor center is 25 µm in |
| Sensitivity, expected | 0.0217 |   |   | mV/V/g | coefficient × average stress × 0.97. All four arms active |
| Peak stress at 2000 g | 110.308 |   |   | MPa | Limit 200 |
| Shock on the sensitive axis |   |   |   |   |   |
| Root stress at 10,000 g if the mass were free | 551.539 |   |   | MPa | Over 500: it needs the stop |
| Acceleration at first contact | 7416.41 |   |   | g | 0.94²·k·gap/(m·g). Must be above 2,500 |
| with the larger gap | 7416.41 |   |   | g |   |
| Peak stress at 10,000 g, on the stop | 409.044 |   |   | MPa | Stress per g × contact g. The stop holds it there |
| upper bound, no give at the roots | 462.929 |   |   | MPa | 3·E·h·gap/L² |
| Squeeze-film damping | 0 °C | 23 °C | 50 °C |   |   |
| N2 viscosity | 0 | 0 | 0 | Pa·s | DG-022 sec. 4 |
| Damping coefficient, top gap | 0.0595 | 0.0634 | 0.0677 | N·s/m | 0.4217·µ·W⁴/gap³, µ divided by (1 + 6·Kn) for slip |
| Damping coefficient, bottom gap | 0.0595 | 0.0634 | 0.0677 | N·s/m | same |
| Damping ratio | 0.4867 | 0.5189 | 0.5541 |   | (top + bottom)/(2·m·ω). Natural frequency held at row 11 |
| Response at 23 °C |   |   |   |   |   |
| Frequency ratio at 5 kHz | 0.2605 |   |   |   |   |
| Amplitude at 5 kHz re 100 Hz | 1.0303 |   |   |   | 1/√((1−r²)² + (2ζr)²) |
| Time delay to 1650 Hz | 8.6461 |   |   | µs | Larger of the low-frequency value 2ζ/ω and phase/ω at 1650 Hz |
| Film damping at the 2000 g peak / small-signal | 1.5278 |   |   | × | Mass is off center at peak. Quoted ratios are small-signal |
| Nonlinearity from beam stretch at 2000 g | 0.2094 |   |   | % | 0.72·(deflection/thickness)². Mass cannot pull in, so beams stretch |
| Shock across the sensitive axis (the mass hangs below the beams and rocks) |   |   |   |   |   |
| Mass center below beam mid-plane | 190.5 |   |   | µm | (oxide + handle)/2 |
| Side load at 10,000 g, with overshoot | 0.1093 |   |   | N | m·a × 1.10 |
| Overturning moment | 20.8243 |   |   | N·µm |   |
| X: rocking stiffness | 0.0074 |   |   | N·m/rad | Beams bent by edge lift and edge slope |
| X: rocking angle | 2.798 |   |   | mrad |   |
| X: edge travel | 1.448 |   |   | µm |   |
| X: peak stress | 188.582 |   |   | MPa | Bending at the mass end + axial load in four beams |
| Y: rocking stiffness | 0.0034 |   |   | N·m/rad | Beam pairs at ± half the spacing + beam twist |
| Y: rocking angle | 6.1532 |   |   | mrad |   |
| Y: stress from rocking | 235.334 |   |   | MPa | 3·E·h·lift/L² |
| Y: stress from sideways bending | 189.592 |   |   | MPa | 3·F·L/(h·b²) |
| Y: peak stress | 424.925 |   |   | MPa | The two add at one corner of the root |
| Y: rocking frequency, approx. | 24.6496 |   |   | kHz | Over 17 kHz, so the 1.10 overshoot holds |
| Largest corner travel | 3.1843 |   |   | µm | Must stay under the gap |

**Sheet: Corners**

| All 64 tolerance corners |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Device layer, beam length, beam width, handle, top gap, bottom gap, each at + and − its PR2 limit. Damping at 0, 23 and 50 °C. Stresses at the 10,000 g shock. µm, MPa. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Min |   |   |   |   |   |   |   |   |   |   |   |   | 0.9871 | 15379.8 | 18.2188 |
| Max |   |   |   |   |   |   |   |   |   |   |   |   | 1.0396 | 18070.6 | 20.216 |
| ζ columns are before the ±4% model error. The amplitude and delay columns have it built in (0 °C low, 50 °C high). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | sign of the error |   |   |   |   |   | value, µm |   |   |   |   |   |   |   |   |
| # | h | L | b | H | gt | gb | h | L | b | H | gt | gb | Mass, mg | k, N/m | fn, kHz |
| 1 | -1 | -1 | -1 | -1 | -1 | -1 | 24.5 | 369 | 79 | 370 | 4.8 | 4.8 | 0.9871 | 15631.2 | 18.8258 |
| 2 | -1 | -1 | -1 | -1 | -1 | 1 | 24.5 | 369 | 79 | 370 | 4.8 | 5.2 | 0.9871 | 15631.2 | 18.8258 |
| 3 | -1 | -1 | -1 | -1 | 1 | -1 | 24.5 | 369 | 79 | 370 | 5.2 | 4.8 | 0.9871 | 15631.2 | 18.8258 |
| 4 | -1 | -1 | -1 | -1 | 1 | 1 | 24.5 | 369 | 79 | 370 | 5.2 | 5.2 | 0.9871 | 15631.2 | 18.8258 |
| 5 | -1 | -1 | -1 | 1 | -1 | -1 | 24.5 | 369 | 79 | 390 | 4.8 | 4.8 | 1.0371 | 15631.2 | 18.3671 |
| 6 | -1 | -1 | -1 | 1 | -1 | 1 | 24.5 | 369 | 79 | 390 | 4.8 | 5.2 | 1.0371 | 15631.2 | 18.3671 |
| 7 | -1 | -1 | -1 | 1 | 1 | -1 | 24.5 | 369 | 79 | 390 | 5.2 | 4.8 | 1.0371 | 15631.2 | 18.3671 |
| 8 | -1 | -1 | -1 | 1 | 1 | 1 | 24.5 | 369 | 79 | 390 | 5.2 | 5.2 | 1.0371 | 15631.2 | 18.3671 |
| 9 | -1 | -1 | 1 | -1 | -1 | -1 | 24.5 | 369 | 81 | 370 | 4.8 | 4.8 | 0.9871 | 16026.9 | 19.0626 |
| 10 | -1 | -1 | 1 | -1 | -1 | 1 | 24.5 | 369 | 81 | 370 | 4.8 | 5.2 | 0.9871 | 16026.9 | 19.0626 |
| 11 | -1 | -1 | 1 | -1 | 1 | -1 | 24.5 | 369 | 81 | 370 | 5.2 | 4.8 | 0.9871 | 16026.9 | 19.0626 |
| 12 | -1 | -1 | 1 | -1 | 1 | 1 | 24.5 | 369 | 81 | 370 | 5.2 | 5.2 | 0.9871 | 16026.9 | 19.0626 |
| 13 | -1 | -1 | 1 | 1 | -1 | -1 | 24.5 | 369 | 81 | 390 | 4.8 | 4.8 | 1.0371 | 16026.9 | 18.5981 |
| 14 | -1 | -1 | 1 | 1 | -1 | 1 | 24.5 | 369 | 81 | 390 | 4.8 | 5.2 | 1.0371 | 16026.9 | 18.5981 |
| 15 | -1 | -1 | 1 | 1 | 1 | -1 | 24.5 | 369 | 81 | 390 | 5.2 | 4.8 | 1.0371 | 16026.9 | 18.5981 |
| 16 | -1 | -1 | 1 | 1 | 1 | 1 | 24.5 | 369 | 81 | 390 | 5.2 | 5.2 | 1.0371 | 16026.9 | 18.5981 |
| 17 | -1 | 1 | -1 | -1 | -1 | -1 | 24.5 | 371 | 79 | 370 | 4.8 | 4.8 | 0.9871 | 15379.8 | 18.6738 |
| 18 | -1 | 1 | -1 | -1 | -1 | 1 | 24.5 | 371 | 79 | 370 | 4.8 | 5.2 | 0.9871 | 15379.8 | 18.6738 |
| 19 | -1 | 1 | -1 | -1 | 1 | -1 | 24.5 | 371 | 79 | 370 | 5.2 | 4.8 | 0.9871 | 15379.8 | 18.6738 |
| 20 | -1 | 1 | -1 | -1 | 1 | 1 | 24.5 | 371 | 79 | 370 | 5.2 | 5.2 | 0.9871 | 15379.8 | 18.6738 |
| 21 | -1 | 1 | -1 | 1 | -1 | -1 | 24.5 | 371 | 79 | 390 | 4.8 | 4.8 | 1.0371 | 15379.8 | 18.2188 |
| 22 | -1 | 1 | -1 | 1 | -1 | 1 | 24.5 | 371 | 79 | 390 | 4.8 | 5.2 | 1.0371 | 15379.8 | 18.2188 |
| 23 | -1 | 1 | -1 | 1 | 1 | -1 | 24.5 | 371 | 79 | 390 | 5.2 | 4.8 | 1.0371 | 15379.8 | 18.2188 |
| 24 | -1 | 1 | -1 | 1 | 1 | 1 | 24.5 | 371 | 79 | 390 | 5.2 | 5.2 | 1.0371 | 15379.8 | 18.2188 |
| 25 | -1 | 1 | 1 | -1 | -1 | -1 | 24.5 | 371 | 81 | 370 | 4.8 | 4.8 | 0.9871 | 15769.1 | 18.9087 |
| 26 | -1 | 1 | 1 | -1 | -1 | 1 | 24.5 | 371 | 81 | 370 | 4.8 | 5.2 | 0.9871 | 15769.1 | 18.9087 |
| 27 | -1 | 1 | 1 | -1 | 1 | -1 | 24.5 | 371 | 81 | 370 | 5.2 | 4.8 | 0.9871 | 15769.1 | 18.9087 |
| 28 | -1 | 1 | 1 | -1 | 1 | 1 | 24.5 | 371 | 81 | 370 | 5.2 | 5.2 | 0.9871 | 15769.1 | 18.9087 |
| 29 | -1 | 1 | 1 | 1 | -1 | -1 | 24.5 | 371 | 81 | 390 | 4.8 | 4.8 | 1.0371 | 15769.1 | 18.448 |
| 30 | -1 | 1 | 1 | 1 | -1 | 1 | 24.5 | 371 | 81 | 390 | 4.8 | 5.2 | 1.0371 | 15769.1 | 18.448 |
| 31 | -1 | 1 | 1 | 1 | 1 | -1 | 24.5 | 371 | 81 | 390 | 5.2 | 4.8 | 1.0371 | 15769.1 | 18.448 |
| 32 | -1 | 1 | 1 | 1 | 1 | 1 | 24.5 | 371 | 81 | 390 | 5.2 | 5.2 | 1.0371 | 15769.1 | 18.448 |
| 33 | 1 | -1 | -1 | -1 | -1 | -1 | 25.5 | 369 | 79 | 370 | 4.8 | 4.8 | 0.9896 | 17624.4 | 19.9648 |
| 34 | 1 | -1 | -1 | -1 | -1 | 1 | 25.5 | 369 | 79 | 370 | 4.8 | 5.2 | 0.9896 | 17624.4 | 19.9648 |
| 35 | 1 | -1 | -1 | -1 | 1 | -1 | 25.5 | 369 | 79 | 370 | 5.2 | 4.8 | 0.9896 | 17624.4 | 19.9648 |
| 36 | 1 | -1 | -1 | -1 | 1 | 1 | 25.5 | 369 | 79 | 370 | 5.2 | 5.2 | 0.9896 | 17624.4 | 19.9648 |
| 37 | 1 | -1 | -1 | 1 | -1 | -1 | 25.5 | 369 | 79 | 390 | 4.8 | 4.8 | 1.0396 | 17624.4 | 19.4796 |
| 38 | 1 | -1 | -1 | 1 | -1 | 1 | 25.5 | 369 | 79 | 390 | 4.8 | 5.2 | 1.0396 | 17624.4 | 19.4796 |
| 39 | 1 | -1 | -1 | 1 | 1 | -1 | 25.5 | 369 | 79 | 390 | 5.2 | 4.8 | 1.0396 | 17624.4 | 19.4796 |
| 40 | 1 | -1 | -1 | 1 | 1 | 1 | 25.5 | 369 | 79 | 390 | 5.2 | 5.2 | 1.0396 | 17624.4 | 19.4796 |
| 41 | 1 | -1 | 1 | -1 | -1 | -1 | 25.5 | 369 | 81 | 370 | 4.8 | 4.8 | 0.9896 | 18070.6 | 20.216 |
| 42 | 1 | -1 | 1 | -1 | -1 | 1 | 25.5 | 369 | 81 | 370 | 4.8 | 5.2 | 0.9896 | 18070.6 | 20.216 |
| 43 | 1 | -1 | 1 | -1 | 1 | -1 | 25.5 | 369 | 81 | 370 | 5.2 | 4.8 | 0.9896 | 18070.6 | 20.216 |
| 44 | 1 | -1 | 1 | -1 | 1 | 1 | 25.5 | 369 | 81 | 370 | 5.2 | 5.2 | 0.9896 | 18070.6 | 20.216 |
| 45 | 1 | -1 | 1 | 1 | -1 | -1 | 25.5 | 369 | 81 | 390 | 4.8 | 4.8 | 1.0396 | 18070.6 | 19.7246 |
| 46 | 1 | -1 | 1 | 1 | -1 | 1 | 25.5 | 369 | 81 | 390 | 4.8 | 5.2 | 1.0396 | 18070.6 | 19.7246 |
| 47 | 1 | -1 | 1 | 1 | 1 | -1 | 25.5 | 369 | 81 | 390 | 5.2 | 4.8 | 1.0396 | 18070.6 | 19.7246 |
| 48 | 1 | -1 | 1 | 1 | 1 | 1 | 25.5 | 369 | 81 | 390 | 5.2 | 5.2 | 1.0396 | 18070.6 | 19.7246 |
| 49 | 1 | 1 | -1 | -1 | -1 | -1 | 25.5 | 371 | 79 | 370 | 4.8 | 4.8 | 0.9896 | 17340.9 | 19.8036 |
| 50 | 1 | 1 | -1 | -1 | -1 | 1 | 25.5 | 371 | 79 | 370 | 4.8 | 5.2 | 0.9896 | 17340.9 | 19.8036 |
| 51 | 1 | 1 | -1 | -1 | 1 | -1 | 25.5 | 371 | 79 | 370 | 5.2 | 4.8 | 0.9896 | 17340.9 | 19.8036 |
| 52 | 1 | 1 | -1 | -1 | 1 | 1 | 25.5 | 371 | 79 | 370 | 5.2 | 5.2 | 0.9896 | 17340.9 | 19.8036 |
| 53 | 1 | 1 | -1 | 1 | -1 | -1 | 25.5 | 371 | 79 | 390 | 4.8 | 4.8 | 1.0396 | 17340.9 | 19.3223 |

… (11 more rows and more columns in the original file)

**Sheet: Sensitivity**

| Which tolerance matters |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One dimension moved at a time, the rest nominal. % change from nominal. The bottom rows add them root-sum-square. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dimension moved (+ limit) | h | L | b | W | H | gt | gb | fn, kHz | Sens. | ζ 23 °C | Δ fn | Δ sens. | Δ ζ |
| Nominal | 25 | 370 | 80 | 1035 | 380 | 5 | 5 | 19.1952 | 0.0217 | 0.5189 |   |   |   |
| Device layer | 25.5 | 370 | 80 | 1035 | 380 | 5 | 5 | 19.7618 | 0.0209 | 0.5034 | 0.0295 | -0.0376 | -0.0299 |
| Beam length | 25 | 371 | 80 | 1035 | 380 | 5 | 5 | 19.1176 | 0.0218 | 0.521 | -0.004 | 0.0031 | 0.0041 |
| Beam width | 25 | 370 | 81 | 1035 | 380 | 5 | 5 | 19.3148 | 0.0215 | 0.5157 | 0.0062 | -0.0123 | -0.0062 |
| Mass side, ±1 µm assumed | 25 | 370 | 80 | 1036 | 380 | 5 | 5 | 19.1767 | 0.0218 | 0.5204 | -0.001 | 0.0019 | 0.0029 |
| Handle | 25 | 370 | 80 | 1035 | 390 | 5 | 5 | 18.9631 | 0.0223 | 0.5127 | -0.0121 | 0.0246 | -0.0121 |
| Top gap | 25 | 370 | 80 | 1035 | 380 | 5.2 | 5 | 19.1952 | 0.0217 | 0.4908 | 0 | 0 | -0.0542 |
| Bottom gap | 25 | 370 | 80 | 1035 | 380 | 5 | 5.2 | 19.1952 | 0.0217 | 0.4908 | 0 | 0 | -0.0542 |
| Implant and resistor scatter, 3 sigma (CH-2611) |   |   |   |   |   |   |   |   |   |   | 0 | 0.055 | 0 |
| Root-sum-square |   |   |   |   |   |   |   |   |   |   | 0.0328 | 0.0722 | 0.0836 |
| Likely low unit |   |   |   |   |   |   |   |   |   |   | 18.5663 | 0.0202 | 0.4756 |
| Likely high unit |   |   |   |   |   |   |   |   |   |   | 19.8241 | 0.0233 | 0.5623 |
| The corner sheet has no implant term because DG-022 gives no tolerance for it. Here the measured SI-64U scatter is added instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The gaps drive damping; the device layer drives natural frequency and, with implant scatter, sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Gas film**

| Cross-check with a compressible gas film |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same films, but the gas is allowed to squash. Series solution for a square plate (Blech), odd terms 1 to 9. It adds a gas spring that the simple model leaves out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It reproduces the three PR2-E07 test structures: the held-frequency damping ratio and the 90° crossing. So the new die is run through it too. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | New die, nominal, 23 °C |   |   |   |   |   | New die, least damped corner, 0 °C, −4% |   |   |   |   |
| Damping ratio, fit to 10 kHz with fn held |   |   |   |   | 0.498 |   |   |   |   |   | 0.3819 |   |   |   |   |
| Damping ratio, fit with fn left free |   |   |   |   | 0.6901 |   |   |   |   |   | 0.471 |   |   |   |   |
| and the fn that fit reports, kHz |   |   |   |   | 26.603 |   |   |   |   |   | 24.3259 |   |   |   |   |
| Phase crosses 90° at, kHz |   |   |   |   | 24.0038 |   |   |   |   |   | 23.1439 |   |   |   |   |
| Highest amplitude at any frequency |   |   |   |   | 1.0876 |   |   |   |   |   | 1.4171 |   |   |   |   |
| Amplitude at 5 kHz re 100 Hz |   |   |   |   | 0.9983 |   |   |   |   |   | 1.022 |   |   |   |   |
| Mass, mg |   |   |   |   | 1.0134 |   |   |   |   |   | 1.0396 |   |   |   |   |
| Natural frequency, vented, kHz |   |   |   |   | 19.1952 |   |   |   |   |   | 19.7246 |   |   |   |   |
| Mass side, µm |   |   |   |   | 1035 |   |   |   |   |   | 1035 |   |   |   |   |
| Top gap, µm |   |   |   |   | 5 |   |   |   |   |   | 5.2 |   |   |   |   |
| Bottom gap, µm |   |   |   |   | 5 |   |   |   |   |   | 5.2 |   |   |   |   |
| Viscosity, Pa·s (corners carry ±4% error) |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| Temperature, °C |   |   |   |   | 23 |   |   |   |   |   | 0 |   |   |   |   |
| MEASURED damping ratio, fn held |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MEASURED 90° crossing, kHz |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Try it: set the bottom gap on Design to 5.5. Row 7 then shows the free fit at 0.40 to 0.85, ±4% error included, so it can still pass 0.8. Row 11 tops out at 1.033, in column AS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fits are linear least squares on 1/H, 0.5 to 10 kHz. With fn left free the gas spring reads as a higher fn and a higher damping ratio, though the response is the same. The ±4% model error is applied to viscosity, so it moves the gas spring as well as the damping. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our guide (sec. 5) holds fn. Ostrander's wording does not say. The proposal asks them to agree to fn held. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Series terms (constant) | m,n | 1/(mn)² | m²+n² | kHz | squeeze no., top | squeeze no., bottom | Re(1/H) | Im(1/H) | Amplitude | Phase lag, ° | squeeze no., top | squeeze no., bottom | Re(1/H) | Im(1/H) | Amplitude |
|   | 1,1 | 1 | 2 | 0.1 | 0.0522 | 0.0522 | 1 | 0.0054 | 1 | 0.3096 | 0.0473 | 0.0473 | 1 | 0.004 | 1 |
|   | 1,3 | 0.1111 | 10 | 0.5 | 0.2612 | 0.2612 | 0.9997 | 0.027 | 1 | 1.5478 | 0.2364 | 0.2364 | 0.9996 | 0.02 | 1.0002 |
|   | 1,5 | 0.04 | 26 | 1 | 0.5224 | 0.5224 | 0.9987 | 0.054 | 0.9999 | 3.095 | 0.4728 | 0.4728 | 0.9983 | 0.04 | 1.0009 |
|   | 1,7 | 0.0204 | 50 | 1.5 | 0.7835 | 0.7835 | 0.997 | 0.0809 | 0.9998 | 4.6408 | 0.7092 | 0.7092 | 0.9963 | 0.06 | 1.0019 |
|   | 1,9 | 0.0123 | 82 | 2 | 1.0447 | 1.0447 | 0.9946 | 0.1078 | 0.9996 | 6.1848 | 0.9456 | 0.9456 | 0.9934 | 0.0799 | 1.0034 |
|   | 3,1 | 0.1111 | 10 | 2.5 | 1.3059 | 1.3059 | 0.9916 | 0.1345 | 0.9994 | 7.7262 | 1.182 | 1.182 | 0.9897 | 0.0998 | 1.0054 |
|   | 3,3 | 0.0123 | 18 | 3 | 1.5671 | 1.5671 | 0.9878 | 0.1611 | 0.9991 | 9.2648 | 1.4184 | 1.4184 | 0.9851 | 0.1195 | 1.0077 |
|   | 3,5 | 0.0044 | 34 | 3.5 | 1.8283 | 1.8283 | 0.9834 | 0.1876 | 0.9989 | 10.8001 | 1.6548 | 1.6548 | 0.9797 | 0.1392 | 1.0106 |
|   | 3,7 | 0.0023 | 58 | 4 | 2.0895 | 2.0895 | 0.9782 | 0.2139 | 0.9987 | 12.332 | 1.8912 | 1.8912 | 0.9734 | 0.1588 | 1.0139 |
|   | 3,9 | 0.0014 | 90 | 4.5 | 2.3506 | 2.3506 | 0.9724 | 0.2399 | 0.9985 | 13.8604 | 2.1276 | 2.1276 | 0.9663 | 0.1782 | 1.0177 |
|   | 5,1 | 0.04 | 26 | 5 | 2.6118 | 2.6118 | 0.9658 | 0.2658 | 0.9983 | 15.3854 | 2.364 | 2.364 | 0.9584 | 0.1975 | 1.022 |
|   | 5,3 | 0.0044 | 34 | 5.5 | 2.873 | 2.873 | 0.9584 | 0.2913 | 0.9983 | 16.9073 | 2.6003 | 2.6003 | 0.9495 | 0.2167 | 1.0268 |
|   | 5,5 | 0.0016 | 50 | 6 | 3.1342 | 3.1342 | 0.9504 | 0.3166 | 0.9983 | 18.4266 | 2.8367 | 2.8367 | 0.9398 | 0.2356 | 1.0321 |
|   | 5,7 | 0.0008 | 74 | 6.5 | 3.3954 | 3.3954 | 0.9415 | 0.3416 | 0.9984 | 19.944 | 3.0731 | 3.0731 | 0.9293 | 0.2544 | 1.0379 |
|   | 5,9 | 0.0005 | 106 | 7 | 3.6566 | 3.6566 | 0.9319 | 0.3663 | 0.9987 | 21.4602 | 3.3095 | 3.3095 | 0.9178 | 0.273 | 1.0443 |
|   | 7,1 | 0.0204 | 50 | 7.5 | 3.9177 | 3.9177 | 0.9214 | 0.3907 | 0.9992 | 22.9763 | 3.5459 | 3.5459 | 0.9054 | 0.2914 | 1.0513 |
|   | 7,3 | 0.0023 | 58 | 8 | 4.1789 | 4.1789 | 0.9102 | 0.4147 | 0.9998 | 24.4938 | 3.7823 | 3.7823 | 0.8922 | 0.3095 | 1.0589 |
|   | 7,5 | 0.0008 | 74 | 8.5 | 4.4401 | 4.4401 | 0.8981 | 0.4383 | 1.0007 | 26.014 | 4.0187 | 4.0187 | 0.878 | 0.3275 | 1.0672 |
|   | 7,7 | 0.0004 | 98 | 9 | 4.7013 | 4.7013 | 0.8851 | 0.4615 | 1.0018 | 27.5386 | 4.2551 | 4.2551 | 0.8629 | 0.3452 | 1.076 |
|   | 7,9 | 0.0003 | 130 | 9.5 | 4.9625 | 4.9625 | 0.8713 | 0.4843 | 1.0032 | 29.0697 | 4.4915 | 4.4915 | 0.8468 | 0.3626 | 1.0856 |
|   | 9,1 | 0.0123 | 82 | 10 | 5.2236 | 5.2236 | 0.8566 | 0.5068 | 1.0048 | 30.6094 | 4.7279 | 4.7279 | 0.8298 | 0.3798 | 1.0958 |
|   | 9,3 | 0.0014 | 90 | 11 | 5.746 | 5.746 | 0.8244 | 0.5503 | 1.0089 | 33.7241 | 5.2007 | 5.2007 | 0.7929 | 0.4133 | 1.1184 |
|   | 9,5 | 0.0005 | 106 | 12 | 6.2684 | 6.2684 | 0.7883 | 0.592 | 1.0143 | 36.9046 | 5.6735 | 5.6735 | 0.752 | 0.4457 | 1.1439 |
|   | 9,7 | 0.0003 | 130 | 13 | 6.7907 | 6.7907 | 0.7483 | 0.6318 | 1.021 | 40.1756 | 6.1463 | 6.1463 | 0.7071 | 0.4768 | 1.1725 |
|   | 9,9 | 0.0002 | 162 | 14 | 7.3131 | 7.3131 | 0.7042 | 0.6698 | 1.029 | 43.5654 | 6.6191 | 6.6191 | 0.6581 | 0.5067 | 1.204 |
|   |   |   |   | 15 | 7.8355 | 7.8355 | 0.6557 | 0.7057 | 1.0381 | 47.1046 | 7.0919 | 7.0919 | 0.6048 | 0.5354 | 1.2381 |
|   |   |   |   | 16 | 8.3578 | 8.3578 | 0.6027 | 0.7397 | 1.048 | 50.826 | 7.5646 | 7.5646 | 0.5471 | 0.5627 | 1.2741 |
|   |   |   |   | 17 | 8.8802 | 8.8802 | 0.5451 | 0.7717 | 1.0584 | 54.7628 | 8.0374 | 8.0374 | 0.485 | 0.5887 | 1.311 |
|   |   |   |   | 18 | 9.4026 | 9.4026 | 0.4827 | 0.8017 | 1.0685 | 58.9472 | 8.5102 | 8.5102 | 0.4184 | 0.6134 | 1.3468 |
|   |   |   |   | 19 | 9.9249 | 9.9249 | 0.4154 | 0.8298 | 1.0776 | 63.4072 | 8.983 | 8.983 | 0.3471 | 0.6368 | 1.3789 |
|   |   |   |   | 20 | 10.4473 | 10.4473 | 0.343 | 0.856 | 1.0844 | 68.1627 | 9.4558 | 9.4558 | 0.2711 | 0.6588 | 1.4037 |
|   |   |   |   | 21 | 10.9697 | 10.9697 | 0.2654 | 0.8803 | 1.0876 | 73.2206 | 9.9286 | 9.9286 | 0.1902 | 0.6796 | 1.4171 |
|   |   |   |   | 22 | 11.492 | 11.492 | 0.1825 | 0.9028 | 1.0857 | 78.5696 | 10.4014 | 10.4014 | 0.1045 | 0.699 | 1.4149 |
|   |   |   |   | 23 | 12.0144 | 12.0144 | 0.0942 | 0.9236 | 1.0772 | 84.1752 | 10.8742 | 10.8742 | 0.0138 | 0.7172 | 1.394 |
|   |   |   |   | 24 | 12.5368 | 12.5368 | 0.0004 | 0.9426 | 1.0609 | 89.9773 | 11.347 | 11.347 | -0.082 | 0.7342 | 1.3536 |
|   |   |   |   | 25 | 13.0591 | 13.0591 | -0.0991 | 0.9601 | 1.0361 | 95.8922 | 11.8198 | 11.8198 | -0.1829 | 0.75 | 1.2954 |
|   |   |   |   | 26 | 13.5815 | 13.5815 | -0.2042 | 0.9759 | 1.003 | 101.819 | 12.2925 | 12.2925 | -0.2889 | 0.7646 | 1.2234 |

… (19 more rows and more columns in the original file)

**Sheet: Model checks**

| Does the hand model match parts we have built? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Nominal, run on SI-64U and on the PR2-E07 damping structures. |   |   |   |   |   |   |   |   |   |   |
| SI-64U, build CH-2611 |   |   |   |   |   |   |   |   |   |   |
| Quantity | Hand model | Measured mean | Measured min | Measured max | Difference | Note |   |   |   |   |
| Natural frequency, kHz | 26.3339 | 26.3981 | 25.88 | 27.21 | -0.0024 |   |   |   |   |   |
| Sensitivity, mV/V/g | 0.0201 | 0.0201 | 0.0191 | 0.0207 | 0.0023 |   |   |   |   |   |
| Damping ratio | 0.0059 | 0.0068 | 0.006 | 0.008 | -0.1308 | Very small either way. Some loss is not gas film |   |   |   |   |
| Bridge resistance, kohm | 2.0736 | 2.099 | 2.04 | 2.16 | -0.0121 |   |   |   |   |   |
| Free root stress at 10,000 g, MPa | 557.188 |   |   |   |   | Over our 500 MPa limit. The 20 µm gap is never reached |   |   |   |   |
| Shock at which it reaches 500 MPa, g | 8973.63 |   |   |   |   | Ostrander lost 7 of 60 at an estimated 7,000 to 9,000 g. Consistent with a part that has no margin left near 9,000 g |   |   |   |   |
| Free X-axis stress at 10,000 g / free Z-axis stress | 0.3508 | 0.3108 |   |   |   | SI-64U in B, new die in C. No worse, so transverse carry-over is fair |   |   |   |   |
| PR2-E07 damping structures, 20 µm device layer, 23 °C |   |   |   |   |   |   |   |   |   |   |
| Structure | Mass side, µm | Mass, mg | Beams L x b, µm | Gap, µm | fn measured, kHz | Damping ratio, hand | Damping ratio, measured | Difference | 90° measured, kHz | fn hand, kHz |
| DT-1 | 800 | 0.598 | 300 x 80 | 4 | 24.4 | 0.4735 | 0.46 | 0.0293 | 30 | 24.49 |
| DT-2 | 800 | 0.598 | 300 x 80 | 5 | 24.6 | 0.2449 | 0.25 | -0.0203 | 27 | 24.49 |
| DT-3 | 1000 | 0.9343 | 300 x 120 | 5 | 23.9 | 0.3939 | 0.38 | 0.0366 | 29 | 23.9952 |
| The 90° crossing is not the natural frequency: gas stiffness moves it up by 3 to 6 kHz. Use fn from the vented die. |   |   |   |   |   |   |   |   |   |   |
| SI-64U and all three structures have a 20 µm device layer. The new die is 25 µm, so the 0.94 and 0.97 corrections are carried over, not measured. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Options compared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a whole design with its own worst case, worked by pushing every tolerance the bad way. Yellow cells can be changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | h, µm | Mass side | Beam L | Beam b | Top gap | Bottom gap | Implant | Span res. | fn, kHz | Sens., mV/V/g | ζ 23 °C | fn min | Sens. min | ζ min, 0 °C | ζ max, 50 °C |
| PROPOSED (live from Design) | 25 | 1035 | 370 | 80 | 5 | 5 | B | No | 19.1952 | 0.0217 | 0.5189 | 18.2188 | 0.0201 | 0.3951 | 0.6852 |
| SI-64U as built, 20 µm gaps | 20 | 1000 | 240 | 74 | 20 | 20 | B | No | 26.3339 | 0.0201 | 0.0059 | 24.7329 | 0.0183 | 0.0043 | 0.0082 |
| SI-64U, gaps closed to 5.0 | 20 | 1000 | 240 | 74 | 5 | 5 | B | No | 26.3339 | 0.0201 | 0.3575 | 24.7329 | 0.0183 | 0.2695 | 0.4771 |
| SI-64U, gaps closed to 4.0 | 20 | 1000 | 240 | 74 | 4 | 4 | B | No | 26.3339 | 0.0201 | 0.6855 | 24.7329 | 0.0183 | 0.5028 | 0.9423 |
| SI-64U, gaps closed to 3.5 | 20 | 1000 | 240 | 74 | 3.5 | 3.5 | B | No | 26.3339 | 0.0201 | 1.0101 | 24.7329 | 0.0183 | 0.7269 | 1.4183 |
| SI-64U, gaps closed to 3.0 | 20 | 1000 | 240 | 74 | 3 | 3 | B | No | 26.3339 | 0.0201 | 1.5769 | 24.7329 | 0.0183 | 1.1067 | 2.2776 |
| Proposed, implant A | 25 | 1035 | 370 | 80 | 5 | 5 | A | No | 19.1952 | 0.0287 | 0.5189 | 18.2188 | 0.0265 | 0.3951 | 0.6852 |
| Proposed, implant A + span resistor | 25 | 1035 | 370 | 80 | 5 | 5 | A | Yes | 19.1952 | 0.0201 | 0.5189 | 18.2188 | 0.0186 | 0.3951 | 0.6852 |
| Proposed, implant B + span resistor | 25 | 1035 | 370 | 80 | 5 | 5 | B | Yes | 19.1952 | 0.0152 | 0.5189 | 18.2188 | 0.0141 | 0.3951 | 0.6852 |
| Proposed, gaps 4.5 | 25 | 1035 | 370 | 80 | 4.5 | 4.5 | B | No | 19.1952 | 0.0217 | 0.706 | 18.2188 | 0.0201 | 0.5311 | 0.9446 |
| Proposed, gaps 5.5 | 25 | 1035 | 370 | 80 | 5.5 | 5.5 | B | No | 19.1952 | 0.0217 | 0.3925 | 18.2188 | 0.0201 | 0.3019 | 0.5127 |
| Candidate if fit is free: bottom gap 5.5 | 25 | 1035 | 370 | 80 | 5 | 5.5 | B | No | 19.1952 | 0.0217 | 0.4557 | 18.2188 | 0.0201 | 0.3485 | 0.599 |
| 20 µm layer | 20 | 900 | 320 | 80 | 4.5 | 4.5 | B | No | 19.7603 | 0.0214 | 0.525 | 18.5974 | 0.0196 | 0.3918 | 0.7084 |
| 15 µm layer | 15 | 900 | 270 | 110 | 4.5 | 4.5 | B | No | 19.5407 | 0.0223 | 0.5376 | 18.1684 | 0.0201 | 0.3966 | 0.7344 |
| 25 µm, stiffer: shorter beams | 25 | 1000 | 330 | 80 | 4.5 | 4.5 | B | No | 23.5866 | 0.0178 | 0.5364 | 22.3758 | 0.0164 | 0.4033 | 0.718 |
| 25 µm, larger mass | 25 | 1130 | 370 | 95 | 5 | 5.5 | B | No | 19.1589 | 0.0218 | 0.5443 | 18.2025 | 0.0202 | 0.4166 | 0.7146 |
| Red = misses a must. The proposed row should agree with the corner sheet: |   |   |   |   |   |   |   |   | OK |   |   |   |   |   |   |
| SI-64U beam spacing is not in the folder. Its Y stress assumes the beams sit 10 µm in from the mass corners, like the new die. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Worst-case directions assume a free mass gets worse with thin, long, narrow beams, and a stopped one with thick, short beams. The lowest-amplitude column is only exact for damping above about 0.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Can we just close the gaps on the SI-64U? (nominal, sensitive axis) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gap, top and bottom, µm | ζ 23 °C | Contact, g | Stress at 10,000 g | Damping 0.3 to 0.8? | Stress under 500? |   |   |   |   |   |   |   |   |   |   |
| 3 | 1.5769 | 8375.11 | 466.651 | No | Yes |   |   |   |   |   |   |   |   |   |   |
| 3.5 | 1.0101 | 9770.97 | 544.427 | No | No |   |   |   |   |   |   |   |   |   |   |
| 4 | 0.6855 | 11166.8 | 557.188 | Yes | No |   |   |   |   |   |   |   |   |   |   |
| 4.5 | 0.4864 | 12562.7 | 557.188 | Yes | No |   |   |   |   |   |   |   |   |   |   |
| 5 | 0.3575 | 13958.5 | 557.188 | Yes | No |   |   |   |   |   |   |   |   |   |   |
| 5.5 | 0.2704 | 15354.4 | 557.188 | No | No |   |   |   |   |   |   |   |   |   |   |
| No row says Yes twice. That is the answer to Susan's question. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cost &amp; price (internal)**

| Unit cost and budgetary price |   |   |   |   |   |
|---|---|---|---|---|---|
| INTERNAL. Built from V. Ward's cost basis of 17 Nov 2026 (good through Q1 2027). Nothing on this sheet but the three prices goes to Ostrander. |   |   |   |   |   |
| Item | Basis | 600/yr | 1,500/yr | 3,000/yr | Note |
| Units per year |   | 600 | 1500 | 3000 |   |
| Finished wafer, PR2, capped | \$ per wafer | 3150 | 3150 | 3150 | Foundry quote, 12-wafer minimum lot |
| Wafers per lot | wafers | 12 | 12 | 12 |   |
| Wafer probe + die attach yield | fraction | 0.55 | 0.55 | 0.55 | First year, new die |
| Ceramic header CH-30 | \$ each | 11.4 | 9.8 | 8.9 |   |
| Housing HS-64 and lid | \$ each | 29 | 24.5 | 21 | Existing tooling |
| Cable assembly, 3 m | \$ each | 26 | 23.5 | 22 |   |
| Adhesives, wire, label, box | \$ each | 7 | 6 | 5.2 |   |
| Assembly labor | min each | 38 | 38 | 38 |   |
| Trim and electrical test | min each | 14 | 14 | 14 |   |
| Calibration, 100 Hz + shock linearity | min each | 22 | 22 | 22 |   |
| Final inspection and cert | min each | 8 | 8 | 8 |   |
| Extra: test time not in the cost sheet | min each | 0 | 0 | 0 | Two candidates: a damping sweep, and the 0 to 50 °C zero-shift check. Put 5 here for one, 10 for both. 5 min each is a guess. See rows 34 and 35 |
| Burdened labor rate | \$ per hour | 68 | 68 | 68 |   |
| Final test yield | fraction | 0.88 | 0.88 | 0.88 | Divides everything above it, as the cost sheet says |
| Gross margin | of price | 0.48 | 0.48 | 0.48 | Price = cost/(1 − margin), nearest \$5 |
| Worked out |   | 600/yr | 1,500/yr | 3,000/yr |   |
| Gross die per wafer |   | 2545 | 2545 | 2545 | 140 mm usable, 0.10 mm streets, usual edge-loss formula |
| Good die per lot |   | 16797 | 16797 | 16797 |   |
| Wafer lots charged |   | 1 | 1 | 1 | Whole lots. One lot covers all three volumes many times over |
| Wafer cost per unit |   | 63 | 25.2 | 12.6 | Lot cost / units sold that year |
| Parts |   | 73.4 | 63.8 | 57.1 |   |
| Labor |   | 92.9333 | 92.9333 | 92.9333 |   |
| Unit cost |   | 260.606 | 206.742 | 184.811 | All of it divided by final test yield |
| Budgetary price |   | 500 | 400 | 355 | Goes in the proposal |
| Margin at that price |   | 0.4788 | 0.4831 | 0.4794 |   |
| Price if wafer cost is not divided by test yield |   | 485 | 390 | 350 | Other reading of the cost sheet; not used |
| Ostrander target |   |   | 420 |   | At 1,500 per year |
| Price with 5 more test minutes on every unit |   | 515 | 410 | 370 | Zero-shift check (promised in the proposal, not priced) or full damping sweep (offered on samples only). If 1,500 stays at \$400, margin falls to 46.7% |
| Price with 10 more test minutes on every unit |   | 525 | 420 | 380 | Both on every unit. Uncapped-die frequency on every wafer is also promised and not priced; small, as it is a few dies a wafer |
| NRE, standard custom-die program, HS-64 reused |   |   |   |   |   |
| Line | Qty | Unit | Rate, \$ | Amount, \$ | Note |
| Die design, simulation, layout, reviews | 320 | h | 112 | 35840 |   |
| Package and assembly engineering | 60 | h | 112 | 6720 | HS-64 reuse |
| Test and calibration development | 120 | h | 112 | 13440 |   |
| Characterization | 160 | h | 112 | 17920 |   |
| Mask set | 8 | masks | 1650 | 13200 |   |
| Engineering lots | 12 | wafers | 3900 | 46800 | Two lots of 6 |
| Test fixtures | 1 | lot | 9500 | 9500 |   |
| Qualification, shock and thermal, outside lab | 1 | lot | 14000 | 14000 |   |
| Cost |   |   |   | 157420 |   |
| Add-on |   |   | 0.15 |   |   |
| NRE quoted |   |   |   | 181000 | Ostrander budget is \$200,000 |
| Where that sits against other damped parts (A. Ramos, fall 2026, price at 1,000) |   |   |   |   |   |
| Part | Price, \$ | Sens., mV/V/g | ±5% to, Hz | Overrange, g | Against the Ostrander musts |
| Corvane 7360D-2K | 610 | 0.012 | 3000 | 10000 | Short on sensitivity, response, natural frequency (17 kHz), mass (1.3 g); damping 0.3 to 0.9; tempco -0.20 |
| Orrin OD-220 | 575 | 0.015 | 4000 | 8000 | Short on response and overrange; damping 0.4 to 1.0 |
| Halbrecht BM12-2000 | 540 | 0.01 | 2000 | 5000 | Oil. Susan will not take it |
| Ours, proposed, at 1,500 | 400 | 0.0201 | 5000 | 10000 | Meets the musts on paper |

**Sheet: Program (internal)**

| Program dates |   |   |   |   |   |
|---|---|---|---|---|---|
| INTERNAL copy. The dates go in the proposal. Phases run one after another from the order. |   |   |   |   |   |
| Phase | Weeks | Start | End |   | Note |
| Ostrander purchase order |   |   | 2027-02-01 |   |   |
| Design through critical design review | 7 | 2027-02-01 | 2027-03-22 |   |   |
| Masks | 3 | 2027-03-22 | 2027-04-12 |   |   |
| Engineering lot 1 | 13 | 2027-04-12 | 2027-07-12 |   |   |
| Assembly and characterization; 12 prototypes ship at the end | 6 | 2027-07-12 | 2027-08-23 |   |   |
| Engineering lot 2, with any mask fix | 13 | 2027-08-23 | 2027-11-22 |   |   |
| Qualification and production release | 7 | 2027-11-22 | 2028-01-10 |   |   |
| Total weeks | 49 |   |   |   |   |
| Ostrander date |   | Needed | Planned | Weeks spare |   |
| 12 prototypes |   | 2027-09-30 | 2027-08-23 | 5.4286 |   |
| Production release |   | 2028-03-31 | 2028-01-10 | 11.5714 |   |
| No allowance for holiday shutdowns. A third engineering lot (13 weeks) would not fit before 31 March 2028. The proposal offers the 12 prototypes inside the NRE. |   |   |   |   |   |

**Sheet: Labs (internal)**

| How many other labs the same part would suit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INTERNAL. From A. Ramos's phone and booth survey, Sept-Nov 2026. Ostrander is not in the survey. "This die" uses the worst tolerance corner, not nominal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab | Kind | Excitation, V | Needs, mV/g | Damping | Needs, Hz | Needs, g | Units/yr | This die gives, mV/g | Output OK? | Damping OK? | Response OK? | Overrange OK? | All OK? | Units covered | With span resistor? |
| L01 | OEM sled | 10 | 0.15 | 0.3 to 0.8 | 4000 | 10000 | 220 | 0.201 | Yes | Yes | Yes | Yes | Yes | 220 | No |
| L02 | OEM barrier | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 310 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 310 | No |
| L03 | Tier 1, airbags | 5 | 0.1 | 0.3 to 0.8 | 5000 | 10000 | 180 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 180 | No |
| L04 | Tier 1, seats | 10 | 0.1 | any | 3000 | 5000 | 90 | 0.201 | Yes | Yes | Yes | Yes | Yes | 90 | Yes |
| L05 | University | 10 | 0.15 | 0.3 to 0.8 | 3000 | 5000 | 12 | 0.201 | Yes | Yes | Yes | Yes | Yes | 12 | No |
| L06 | Contract test lab | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 240 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 240 | No |
| L07 | Contract test lab | 10 | 0.2 | 0.3 to 0.8 | 4000 | 10000 | 160 | 0.201 | Yes | Yes | Yes | Yes | Yes | 160 | No |
| L08 | Helmet test lab | 5 | 0.15 | 0.3 to 0.8 | 5000 | 10000 | 60 | 0.1005 | No | Yes | Yes | Yes | No | 0 | No |
| L09 | OEM sled | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 275 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 275 | No |
| L10 | Government lab | 10 | 0.2 | 0.3 to 0.8 | 4000 | 10000 | 130 | 0.201 | Yes | Yes | Yes | Yes | Yes | 130 | No |
| L11 | Child seat maker | 10 | 0.15 | 0.3 to 0.8 | 3000 | 5000 | 40 | 0.201 | Yes | Yes | Yes | Yes | Yes | 40 | No |
| L12 | Tier 1, airbags | 5 | 0.1 | 0.3 to 0.8 | 4000 | 10000 | 200 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 200 | No |
| L13 | Rail equipment | 10 | 0.05 | any | 1000 | 5000 | 25 | 0.201 | Yes | Yes | Yes | Yes | Yes | 25 | Yes |
| L14 | Aircraft seat lab | 10 | 0.1 | 0.3 to 0.8 | 3000 | 5000 | 55 | 0.201 | Yes | Yes | Yes | Yes | Yes | 55 | Yes |
| L15 | Barrier, outdoor | 5 | 0.1 | 0.3 to 0.8 | 4000 | 20000 | 70 | 0.1005 | Yes | Yes | Yes | No | No | 0 | No |
| L16 | Dummy rental and service | 5 | 0.1 | 0.3 to 0.8 | 5000 | 10000 | 150 | 0.1005 | Yes | Yes | Yes | Yes | Yes | 150 | No |
| Claims used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Sensitivity, worst corner, mV/V/g |   |   |   |   |   | 0.0201 |   |   |   |   |   |   |   |   |
|   | Damping kept to 0.3 to 0.8, 0 to 50 °C? |   |   |   |   |   | Yes |   |   |   |   |   |   |   |   |
|   | ±5% response good to, Hz (gas-film model) |   |   |   |   |   | 5000 |   |   |   |   |   |   |   |   |
|   | Overrange, g |   |   |   |   |   | 10000 |   |   |   |   |   |   |   |   |
| Answer |   |   |   |   |   |   | This die |   | With span resistor |   | Must-level part |   |   |   |   |
| Labs covered, of 16 |   |   |   |   |   |   | 14 |   | 3 |   | 6 |   |   |   |   |
| Units a year covered |   |   |   |   |   |   | 2087 |   | 170 |   | 442 |   |   |   |   |
| Units a year in the survey |   |   |   |   |   |   | 2217 |   | 2217 |   | 2217 |   |   |   |   |
| Of those, labs that asked for damping |   |   |   |   |   |   | 12 |   | 1 |   | 4 |   |   |   |   |
| and their units a year |   |   |   |   |   |   | 1972 |   | 55 |   | 327 |   |   |   |   |
| With Ostrander's 1,500 a year |   |   |   |   |   |   | 3587 |   |   |   |   |   |   |   |   |
| Not covered: L08 needs 0.15 mV/g at 5 V, which is 0.030 mV/V/g (and would rather have a 500 g part). L15 needs 20,000 g; our cap stops are tested to 12,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L04 and L13 would take any damping. The part suits them, but L04 says undamped is fine, so do not count on those 115 units at a damped price. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These are stated needs, not orders. Price was not part of the survey. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Output above is at 23 °C. At the worst corner it falls to 0.097 mV/g at 5 V and 0.194 at 10 V when the part is at 50 °C. That is under what 8 of the covered labs (1645 units) asked for. Ask them if their number is at room temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Constants**

| Constants and limits |   |   |   |   |
|---|---|---|---|---|
| Blue cells are typed in. Source in the last column. Change them here and every sheet follows. |   |   |   |   |
| Item | Value | Unit | Name | Source |
| Young's modulus along &lt;110&gt; | 169 | GPa | E\_si | DG-022 Rev F sec. 4 |
| Silicon density | 2330 | kg/m³ | rho\_si | DG-022 sec. 4 |
| Shear modulus for beam twist | 50.9 | GPa | G\_si | Textbook (100) silicon, not in DG-022. Only used in beam twist on the Y axis; small effect |
| Standard gravity | 9.8066 | m/s² | g\_n | Standard |
| Handle thickness | 380 | µm | Hh\_um | DG-022 sec. 1 |
| Buried oxide | 1 | µm | box\_um | DG-022 sec. 1. Counted at silicon density; 0.05% effect |
| N2 viscosity, 0 °C | 0 | Pa·s | mu\_cold | DG-022 sec. 4 |
| N2 viscosity, 23 °C | 0 | Pa·s | mu\_room | DG-022 sec. 4 |
| N2 viscosity, 50 °C | 0 | Pa·s | mu\_hot | DG-022 sec. 4 |
| N2 mean free path | 0.067 | µm | mfp\_um | DG-022 sec. 4. Held constant over temperature: the cavity is sealed, so gas density does not change |
| Cavity pressure at 23 °C | 101325 | Pa | p\_room | DG-022 sec. 1, about 1 atm. Used only on the Gas film sheet |
| Square-plate squeeze-film factor | 0.4217 |   | k\_sq | c = 0.4217·µ·W⁴/g³ per side, incompressible, vented edges |
| Natural frequency correction | 0.94 |   | cor\_f | DG-022 sec. 6 |
| Sensitivity correction | 0.97 |   | cor\_S | DG-022 sec. 6 |
| Damping model error band, ± | 0.04 |   | err\_z | DG-022 sec. 5 says about 3%. Largest of the three is 3.7% on Model checks, so 4% used |
| Implant A coefficient | 62 | 10⁻¹¹/Pa | pi\_A | DG-022 sec. 3 |
| Implant B coefficient | 47 | 10⁻¹¹/Pa | pi\_B | DG-022 sec. 3 |
| Implant A tempco | -0.24 | %/°C | tc\_A | DG-022 sec. 3 |
| Implant B tempco | -0.13 | %/°C | tc\_B | DG-022 sec. 3 |
| Implant A sheet resistance | 320 | ohm/sq | Rs\_A | DG-022 sec. 3 |
| Implant B sheet resistance | 120 | ohm/sq | Rs\_B | DG-022 sec. 3 |
| Resistor length | 40 | µm | res\_l | DG-022 sec. 3 |
| Resistor width | 5 | µm | res\_w | DG-022 sec. 3 |
| Resistor start from beam root | 5 | µm | res\_0 | DG-022 sec. 3 |
| Contacts and leads | 0.08 |   | res\_c | DG-022 sec. 3 |
| Span resistor: output kept | 0.7 |   | span\_S | DG-022 sec. 3, costs about 30% |
| Span resistor: tempco taken off | 0.05 | %/°C | span\_tc | DG-022 sec. 3 |
| Tolerance: device layer, ± | 0.5 | µm | tol\_h | DG-022 sec. 1 |
| Tolerance: handle, ± | 10 | µm | tol\_hdl | DG-022 sec. 1 |
| Tolerance: beam length and width, ± | 1 | µm | tol\_xy | DG-022 sec. 2 |
| Tolerance: gap up to 6 µm, ± | 0.2 | µm | tol\_g | DG-022 sec. 1 |
| Tolerance: gap above 6 µm, ± | 0.05 | fraction | tol\_gp | DG-022 sec. 1 |
| Stress limit, full scale | 200 | MPa | sig\_fs | DG-022 sec. 4 |
| Stress limit, any survivable shock | 500 | MPa | sig\_sh | DG-022 sec. 4 |
| First contact, minimum multiple of range | 1.25 | × range | con\_x | DG-022 sec. 4 |
| Highest shock tested flat on the glass | 12000 | g | con\_max | DG-022 sec. 4 |
| Range | 2000 | g | rng\_g | OSS-TR-0417 Rev B line 1 |
| Overrange shock | 10000 | g | shk\_g | OSS-TR-0417 line 8 |
| Shock overshoot factor, X and Y axes | 1.1 | × | dyn | 0.3 ms half sine into an undamped mode at 17 kHz or higher peaks at 1.10 or less. Rocking damping not credited |
| Response checked to | 5 | kHz | f\_hi | OSS-TR-0417 line 3 |
| Sensitivity, must / target | 0.015 | mV/V/g | S\_must | OSS-TR-0417 line 2 |
| target | 0.02 | mV/V/g | S\_tgt | OSS-TR-0417 line 2 |
| Amplitude band, ± | 0.05 |   | amp\_lim | OSS-TR-0417 line 3 |
| Natural frequency, min | 18 | kHz | fn\_min | OSS-TR-0417 line 4 |
| Damping must, low | 0.3 |   | z\_lo | OSS-TR-0417 lines 5, 6 |
| Damping must, high | 0.8 |   | z\_hi | OSS-TR-0417 lines 5, 6 |
| Damping target at 23 °C, low | 0.4 |   | zt\_lo | OSS-TR-0417 line 5 |
| Damping target at 23 °C, high | 0.7 |   | zt\_hi | OSS-TR-0417 line 5 |
| Time delay, max | 15 | µs | dly\_max | OSS-TR-0417 line 7 |
| Tempco must, ± | 0.15 | %/°C | tc\_must | OSS-TR-0417 line 13 |
| Tempco target, ± | 0.1 | %/°C | tc\_tgt | OSS-TR-0417 line 13 |

**Sheet: CH-2611 data**

| SI-64U build CH-2611, as measured |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the characterization file. 10.00 V, 23 °C unless noted. CH017 was never tested and CH023 has no post-shock reading. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S/N | Wafer | Natural freq, kHz | Damping ratio | Sensitivity, mV/g | Nonlinearity, % FS | Transverse, % | Zero output, mV | Zero shift 0-50 °C, mV | Sens. tempco, %/°C | Input resistance, kohm | Zero change after 5000 g, mV | Note | S × fn² |
| CH001 | 4 | 26.26 | 0.007 | 0.203 | 0.42 | 1 | 1.2 | -0.18 | -0.13 | 2.1 | -0.11 |   | 139.986 |
| CH002 | 4 | 26.24 | 0.007 | 0.2004 | 0.39 | 1.7 | -2.5 | -1.03 | -0.131 | 2.12 | 0.08 |   | 137.983 |
| CH003 | 4 | 26.45 | 0.006 | 0.204 | 0.35 | 1 | -13.9 | 1 | -0.128 | 2.11 | 0.2 |   | 142.719 |
| CH004 | 4 | 27.21 | 0.007 | 0.1908 | 0.43 | 1.6 | 1.8 | 0.38 | -0.131 | 2.16 | 0.35 |   | 141.265 |
| CH005 | 4 | 26.6 | 0.007 | 0.1943 | 0.31 | 1.9 | -1.2 | 0.17 | -0.13 | 2.07 | 0.1 | Natural freq repeated, first mount loose | 137.479 |
| CH006 | 4 | 26.41 | 0.007 | 0.2002 | 0.19 | 2 | 4.4 | 1.9 | -0.122 | 2.07 | 0.08 |   | 139.637 |
| CH007 | 4 | 26.45 | 0.007 | 0.1989 | 0.33 | 1.6 | 1.5 | 0.66 | -0.13 | 2.09 | -0.11 |   | 139.151 |
| CH008 | 4 | 26.33 | 0.007 | 0.1978 | 0.35 | 2 | 7.5 | 0.27 | -0.125 | 2.09 | 0.11 |   | 137.129 |
| CH009 | 4 | 27 | 0.007 | 0.2016 | 0.31 | 1.7 | -13.4 | -0.65 | -0.13 | 2.14 | 0.07 |   | 146.966 |
| CH010 | 4 | 26.46 | 0.006 | 0.2022 | 0.55 | 1.9 | 1.5 | -0.45 | -0.127 | 2.09 | 0.32 |   | 141.567 |
| CH011 | 4 | 26.41 | 0.006 | 0.1979 | 0.31 | 1.8 | 14.1 | -1.62 | -0.132 | 2.12 | -0.1 |   | 138.033 |
| CH012 | 7 | 25.89 | 0.007 | 0.2031 | 0.32 | 1.4 | -0.4 | 0.51 | -0.131 | 2.1 | 0.06 |   | 136.136 |
| CH013 | 7 | 26.12 | 0.007 | 0.1998 | 0.35 | 0.8 | 3.9 | -0.91 | -0.133 | 2.07 | 0.02 |   | 136.314 |
| CH014 | 7 | 25.88 | 0.007 | 0.2034 | 0.41 | 1.1 | 1.6 | -2.1 | -0.137 | 2.07 | 0 |   | 136.232 |
| CH015 | 7 | 26.36 | 0.008 | 0.2021 | 0.2 | 1.4 | -1.3 | -0.51 | -0.131 | 2.13 | -0.09 |   | 140.429 |
| CH016 | 7 | 26.24 | 0.007 | 0.203 | 0.28 | 2.1 | -5.2 | -0.19 | -0.133 | 2.08 | -0.14 |   | 139.773 |
| CH017 | 7 |   |   |   |   |   |   |   |   |   |   | Open bridge at incoming, bond lifted. Not tested. |   |
| CH018 | 7 | 25.89 | 0.006 | 0.2073 | 0.4 | 1.2 | 0.5 | -0.26 | -0.133 | 2.14 | -0.05 |   | 138.952 |
| CH019 | 7 | 26.46 | 0.006 | 0.1969 | 0.38 | 0.7 | 3.4 | 1.09 | -0.13 | 2.11 | -0.08 |   | 137.856 |
| CH020 | 7 | 25.88 | 0.007 | 0.2056 | 0.26 | 1.9 | 6.9 | 1.99 | -0.13 | 2.1 | 0.01 |   | 137.706 |
| CH021 | 7 | 26.25 | 0.007 | 0.1968 | 0.46 | 1.9 | -24.4 | -0.45 | -0.123 | 2.15 | 0.16 |   | 135.607 |
| CH022 | 7 | 26.23 | 0.007 | 0.2048 | 0.39 | 1.4 | 0.9 | 0.43 | -0.132 | 2.04 | 0.05 |   | 140.905 |
| CH023 | 9 | 26.45 | 0.006 | 0.2035 | 0.22 | 1.8 | 7.9 | 0.23 | -0.126 | 2.1 |   | Cable pulled out at shock fixture, no post-shock reading | 142.369 |
| CH024 | 9 | 26.67 | 0.006 | 0.2009 | 0.28 | 1.7 | -2.1 | -0.05 | -0.136 | 2.09 | -0.07 |   | 142.898 |
| CH025 | 9 | 26.41 | 0.007 | 0.2042 | 0.33 | 1.2 | 11.3 | 0.45 | -0.135 | 2.08 | -0.03 |   | 142.427 |
| CH026 | 9 | 26.26 | 0.008 | 0.2004 | 0.21 | 1.7 | -9.6 | -0.32 | -0.123 | 2.14 | 0.12 |   | 138.193 |
| CH027 | 9 | 26.79 | 0.008 | 0.1973 | 0.24 | 2 | 2.9 | 1.77 | -0.129 | 2.11 | 0.01 |   | 141.603 |
| CH028 | 9 | 26.51 | 0.007 | 0.1983 | 0.27 | 2.1 | 1.8 | -0.37 | -0.133 | 2.08 | 0.05 |   | 139.361 |
| CH029 | 9 | 26.58 | 0.006 | 0.1969 | 0.4 | 1.4 | 4.7 | 0.1 | -0.128 | 2.08 | 0.08 |   | 139.109 |
| CH030 | 9 | 26.43 | 0.007 | 0.205 | 0.4 | 0.9 | -3.5 | 1.08 | -0.131 | 2.08 | 0.17 |   | 143.202 |
| CH031 | 9 | 26.58 | 0.007 | 0.1999 | 0.21 | 1.6 | -7.8 | 0.54 | -0.127 | 2.09 | 0.11 |   | 141.229 |
| CH032 | 9 | 26.64 | 0.006 | 0.1993 | 0.42 | 0.9 | -4 | 1.48 | -0.127 | 2.07 | 0 |   | 141.441 |
| Mean |   | 26.3981 | 0.0068 | 0.2006 | 0.3345 | 1.529 | -0.371 | 0.16 | -0.1298 | 2.099 | 0.0457 |   |   |
| Std dev |   | 0.3011 | 0.0006 | 0.0036 | 0.0862 | 0.4157 | 7.6845 | 0.9579 | 0.0036 | 0.028 | 0.1197 |   |   |
| Min |   | 25.88 | 0.006 | 0.1908 | 0.19 | 0.7 | -24.4 | -2.1 | -0.137 | 2.04 | -0.14 |   |   |
| Max |   | 27.21 | 0.008 | 0.2073 | 0.55 | 2.1 | 14.1 | 1.99 | -0.122 | 2.16 | 0.35 |   |   |
| Count |   | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 30 |   |   |
| Scatter in S × fn², standard deviation / mean |   |   |   | 0.0183 |   |   |   |   |   |   |   |   |   |
| Width and mass errors cancel in S × fn², so this is mostly implant, resistor placement and calibration scatter. It is used as the implant term on Sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Notes)
