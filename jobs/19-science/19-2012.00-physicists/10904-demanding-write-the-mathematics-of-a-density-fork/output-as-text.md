# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TN-2026-14\_FD-40\_fork\_equations.docx

[Open the file](output/TN-2026-14_FD-40_fork_equations.docx) · Word document, 163 KB

[TABLE]

#### Summary

A vibrating tine carries its own steel, the liquid it pushes aside, and a thin layer of liquid that viscosity drags along. The frequency feels all three. The bandwidth feels the dragged layer alone, so it supplies the correction that the frequency needs. No viscosity has to be entered and nothing has to be iterated:

|     | \$\$\rho = e\,\left( S - C_{4} \right) - \lambda,\quad\quad\eta = C_{8}\,\frac{\lambda^{2}f}{\rho},\quad\quad\lambda = \frac{e}{f}\,\left( S\,\Delta f - C_{7} \right)\$\$ |     |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

Here \$S\$ is the period squared, scaled and corrected for temperature and line pressure, and \$e\$ is close to 1 (Section 2). The expressions use exactly the eight coefficient slots in FW-0427. They reproduce 75 bench runs in liquids within 0.10 kg/m³ up to 5 mPa·s, 0.6 kg/m³ up to 142 mPa·s and 1.0 kg/m³ at 513 mPa·s, and viscosity within 2.5 %.

What this means for the data sheet, at 95 % and with the in-service signal accuracies of FW-0427:

- **Density** is good to ±1.0 kg/m³ up to 50 mPa·s (80 mPa·s for liquids no heavier than 1000 kg/m³) and to ±2.0 kg/m³ at 500 mPa·s. K-1 as drafted claims more than that.

- **Pressure does act on the fork.** It stiffens the tines by just enough to hide the water getting denser. Left uncorrected, density reads 4.5 kg/m³ low at 100 bar.

- **Viscosity** within ±5 % from 0.5 to 500 mPa·s is supported, for Newtonian liquids.

- **Suspension fertilizer is not supported.** The one batch tested read 23.7 kg/m³ low, and no test on the transmitter’s own signals can detect it.

K-4 stands once it says “Newtonian”. The other six statements need new wording, which is in Table 6. Everything here comes from one fork, serial 0007.

#### 1. How the fork responds to the liquid

Take the two tines as one oscillator with stiffness \$K\$, effective mass \$M_{e}\$ and damping \$R\$, driven by a force \$F\$ that gives a tine velocity \$u\$:

|     | \$\$F = \left\lbrack R + j\left( 2\pi f\, M_{e} - \frac{K}{2\pi f} \right) \right\rbrack u\$\$ | \(1\) |
|-----|--------------------------------------------------------------------------------------------|-------|

**The liquid adds mass in two ways and damping in one.** The tines push aside a volume \$V\$ of liquid, which adds a mass \$V\rho\$. Viscosity makes a layer of liquid cling to the surface. At about 1100 Hz the layer is thin: 17 µm in water and 0.4 mm in VS-200, against a tine radius of 6.35 mm. For a thin layer on an oscillating surface, Stokes’s solution gives equal in-phase and out-of-phase drag, \$\sqrt{\pi f\rho\eta}\$ per unit area and velocity. With an effective wetted area \$A\$ this adds

|     | \$\$M_{e} = M + V\rho + A\sqrt{\frac{\rho\eta}{4\pi f}},\quad\quad R = R_{0} + A\sqrt{\pi f\rho\eta}\$\$ | \(2\) |
|-----|------------------------------------------------------------------------------------------------------|-------|

**What the loop measures.** The loop holds velocity in phase with force, so the bracket multiplying \$j\$ in (1) is zero. At ±45° the same bracket equals \$\pm R\$. Hence

|     | \$\$(2\pi f)^{2}M_{e} = K,\quad\quad\Delta f = \frac{R}{2\pi M_{e}}\$\$ | \(3\) |
|-----|---------------------------------------------------------------------|-------|

The second of these is first order in \$\Delta f/f\$, which never exceeds 1.5 % here.

**Turn masses into densities.** Divide by the displaced volume at 20 °C, \$V_{20}\$, and call the total \$S\$. The layer then has its own density \$\lambda\$, and the same \$\lambda\$ appears in both measurements:

|     | \$\$S \equiv \frac{K}{4\pi^{2}V_{20}f^{2}} = C_{4} + \frac{\rho + \lambda}{e},\quad\quad S\,\Delta f = C_{7} + \frac{f\lambda}{e},\quad\quad\lambda = G\sqrt{\frac{\rho\eta}{f}}\$\$ | \(4\) |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

Temperature softens the steel and enlarges the displaced volume. Pressure stiffens the fork. With \$t\$ and \$P\$ the scaled temperature and gauge pressure:

|     | \$\$\frac{K}{K_{20}} = \left( 1 + C_{2}t + C_{3}t^{2} \right)\left( 1 + C_{5}P \right),\quad\quad e = \frac{V_{20}}{V} = 1 + C_{6}t\$\$ | \(5\) |
|-----|-------------------------------------------------------------------------------------------------------------------------------------|-------|

Equations (4) are two equations in two unknowns, \$\rho\$ and \$\lambda\$. Solving them, with no approximation beyond the thin layer and (3), gives the transmitter expressions in Section 2.

(picture: Two plots: viscous layer density measured from frequency and from bandwidth against the square root of density times viscosity over frequency; and density error of equation 9 against viscosity)

Figure 1. (a) The layer density from the frequency, with the reference density subtracted, and from the bandwidth, with no density used. (b) What is left after equation (8). The shaded band is the scatter expected from ±0.9 % (k = 2) bench repeatability in bandwidth.

**Two checks that this is the right picture.** First, if \$G\$ is fitted separately to the frequencies and to the bandwidths, the two values agree: their ratio is 1.000 ± 0.002. Second, if every oil frequency is left out of the fit, equation (8) still predicts the density of all 20 oil runs within 0.25 kg/m³ for VS-3 to VS-20, 0.6 for VS-60 and 1.0 for VS-200, where the correction itself is as large as 119 kg/m³.

**It also agrees with the drawing.** Two lone cylinders of radius \$a\$ = 6.35 mm would have \$G = 2/\left( a\sqrt{\pi} \right)\$ = 177.7 m⁻¹. The runs give 185.4, 4 % more, which is reasonable for two neighboring tines of finite length. The effective tine density is \$C_{4}\$ = 7342 kg/m³, against 7980 for 316L. The ratio, 1.087, is the added-mass factor, which is 1 for a lone long cylinder.

**Table 1. Symbols**

| **Symbol** | **Meaning**                      | **Unit**  | **Symbol**              | **Meaning**                                            | **Unit** |
|------------|----------------------------------|-----------|-------------------------|--------------------------------------------------------|----------|
| \$\rho\$     | density of the liquid            | kg/m³     | \$F,\mspace{6mu} u\$      | drive force; tine velocity                             | N; m/s   |
| \$\eta\$     | dynamic viscosity of the liquid  | Pa·s      | \$K,\mspace{6mu} K_{20}\$ | stiffness; at 20 °C, 0 bar gauge                       | N/m      |
| \$f\$        | loop resonance frequency, FRES   | Hz        | \$M,\mspace{6mu} M_{e}\$  | tine mass; effective moving mass                       | kg       |
| \$\Delta f\$ | bandwidth, BW, taken positive    | Hz        | \$R,\mspace{6mu} R_{0}\$  | damping; the fork’s own part                           | kg/s     |
| \$T\$        | temperature, TEMP                | °C        | \$V,\mspace{6mu} V_{20}\$ | displaced volume; at 20 °C                             | m³       |
| \$p\$        | line pressure, LINE_P            | bar gauge | \$A\$                     | effective wetted area                                  | m²       |
| \$t\$        | \$(T - 20)/100\$                   | none      | \$G\$                     | drag constant, \$A/\left( 2\sqrt{\pi}\, V_{20} \right)\$ | m⁻¹      |
| \$P\$        | \$p/100\$                          | none      | \$a\$                     | tine radius, 6.35 mm                                   | m        |
| \$S\$        | total effective density, eq. (4) | kg/m³     | \$j\$                     | imaginary unit                                         | none     |
| \$\lambda\$  | density of the viscous layer     | kg/m³     | \$U_{x}\$                 | 95 % uncertainty (k = 2) of \$x\$                        | as \$x\$   |
| \$X\$        | loss density, \$S\,\Delta f/f\$    | kg/m³     | \$U_{0}\$                 | part of \$U_{\rho}\$ not due to \$\Delta f\$               | kg/m³    |
| \$e\$        | expansion factor, eq. (5)        | none      | \$C_{1}\$ to \$C_{8}\$      | coefficients                                           | Table 2  |
| \$\delta f\$ | shift of \$f\$ caused by \$\lambda\$ | Hz        | \$\tau\$                  | period, \$1/f\$                                          | s        |

#### 2. The expressions for the transmitter

|     | \$\$S = C_{1}\left( \frac{1000}{f} \right)^{2}\left( 1 + C_{2}t + C_{3}t^{2} \right)\left( 1 + C_{5}P \right),\quad\quad e = 1 + C_{6}t\$\$ | \(6\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------|-------|

|     | \$\$\lambda = \frac{e}{f}\left( S\,\Delta f - C_{7} \right)\$\$ | \(7\) |
|-----|-------------------------------------------------------------|-------|

|     | \$\$\rho = e\,\left( S - C_{4} \right) - \lambda\$\$ | \(8\) |
|-----|--------------------------------------------------|-------|

|     | \$\$\eta = C_{8}\,\frac{\lambda^{2}f}{\rho}\$\$ | \(9\) |
|-----|---------------------------------------------|-------|

One pass from top to bottom, using only add, subtract, multiply and divide. The square root is not needed.

**Two points for the code.** (i) FW-0427 defines BW as the frequency at +45° minus the frequency at −45°. Tine velocity leads the force below resonance, so if the phase is taken as velocity relative to force that difference is negative. The bench log records its size only. BW must enter (6) to (10) as a positive number. (ii) In an empty pipe \$\rho\$ from (8) is about 1 kg/m³ and (9) means nothing. The test below catches this.

**Table 2. Coefficients for fork 0007. Reference 20 °C and 0 bar gauge**

| **Slot** | **Enter**    | **U (k = 2)** | **Unit**  | **Physical meaning**                                                       | **Fixed mainly by runs**      |
|----------|--------------|---------------|-----------|----------------------------------------------------------------------------|-------------------------------|
| **C1**   | 10352.91     | 0.25          | kg/m³     | \$K_{20}/\left( 4\pi^{2}V_{20}\, f_{0}^{2} \right)\$, with \$f_{0}\$ = 1000 Hz | R-401 to R-429                |
| **C2**   | −0.03859390  | 0.000016      | none      | stiffness with temperature                                                 | R-401 to R-410 (air)          |
| **C3**   | −0.002018124 | 0.000038      | none      | the same, squared term                                                     | R-401 to R-410 (air)          |
| **C4**   | 7342.136     | 0.19          | kg/m³     | \$M/V_{20}\$, effective tine density                                         | R-401 to R-429                |
| **C5**   | 0.0005471076 | 0.0000072     | none      | stiffness with pressure                                                    | R-456 to R-465                |
| **C6**   | −0.004633751 | 0.00012       | none      | expansion of the displaced volume                                          | R-450 to R-455, oils at 40 °C |
| **C7**   | 1132.485     | 3.0           | kg/(m³·s) | \$R_{0}/\left( 2\pi V_{20} \right)\$, loss in the fork itself                | R-401 to R-410, thin liquids  |
| **C8**   | 0.02908388   | 0.000056      | 10⁻³ m²   | \$1/G^{2}\$; as entered, η comes out in mPa·s                                | R-430 to R-449, thin liquids  |

All eight come from one least-squares fit to 85 runs: R-401 to R-486 without the void R-422. The suspension runs R-487 to R-489 are not in it. The values for C1 and C4 are strongly correlated (0.98), so their separate uncertainties must not be added. The workbook carries the full covariance matrix; calibration contributes only 0.04 to 0.05 kg/m³ and 0.2 % of viscosity to the field readings. \$C_{6}\$ can be checked: three times the handbook expansion of 316L, 16.0 × 10⁻⁶ per °C, gives −0.0048.

**Uncertainty and status bit 4.** In service the density uncertainty has a nearly constant part \$U_{0}\$, mostly the ±0.15 °C on TEMP, and a part from the ±1.5 % on BW, which grows with \$X\$:

|     | \$\$U_{\rho} = \sqrt{U_{0}^{2} + (0.015\, X)^{2}},\quad\quad X = \frac{S\,\Delta f}{f},\quad\quad U_{0} \leq 0.58\ kg/m^{3}\$\$ | \(10\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------|--------|

\$U_{\rho}\$ reaches 1.0 kg/m³ at \$X\$ = 54, so 53 is the limit. Viscosity stays inside ±5 % everywhere that bit 4 is clear. Set bit 4 unless **all** of these hold:

|     | \$\$\Delta f \geq 0.50\ Hz,\quad X \leq 53\ kg/m^{3},\quad 5 \leq T \leq 60\ ^{\circ}C,\quad 0 \leq p \leq 100\ bar\$\$ | \(11\) |
|-----|---------------------------------------------------------------------------------------------------------------------|--------|

This answers FW-0427 items 6.1 and 6.2. It assumes LINE_P is within 2 bar of the true pressure. No test on FRES, BW and TEMP can tell a suspension from an oil (O-9), nor detect gas caught between the tines (O-6).

#### 3. Field readings of September

**Table 3. The six readings through (6) to (9), for FW-0427 item 6.3. Intermediate values for every line are in the workbook**

[TABLE]

\*These are what the equations return, with the uncertainty of the signals only. They leave out the error from the liquid being a suspension. On the bench that error was −23.7 kg/m³; the same proportion here would put FR-5 near 1418 kg/m³, which is an estimate and not a measurement. Bit 4 is set for FR-5 because \$X\$ = 76, not because it is a suspension. The crude oils are taken to be Newtonian, which has not been checked.

#### 4. The bench observations, restated

Error limits are at 95 %. “Bench line” means the straight line in O-1.

**O-1. Density against period squared.** The straight line is right, but it belongs to \$\rho + \lambda\$, not to \$\rho\$. At 20 °C and 0 bar:

|     | \$\$\rho + \lambda = 10352.91\left( \frac{1000}{f} \right)^{2} - 7342.14\$\$ | \(12\) |
|-----|--------------------------------------------------------------------------|--------|

I reproduce 10,289 and 7,297 from the same runs. Those numbers differ because they have absorbed the layer that even thin liquids carry, from 2.9 kg/m³ in heptane to 11.3 in UAN-32. With \$\lambda\$ included the largest miss in the thin liquids falls from 3.5 to 0.10 kg/m³.

**O-2. Thick oils read heavy.** Confirmed, and the amount is \$\lambda\$. Its effect on frequency is half the bandwidth the liquid adds:

|     | \$\$\lambda = 185.4\sqrt{\frac{\rho\eta}{f}},\quad\quad\delta f = - \frac{f\lambda}{2S} \approx - \frac{1}{2}\left( \Delta f - \frac{C_{7}}{S} \right)\$\$ | \(13\) |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

The two routes to λ agree:

| **At 20 °C**                             | **VS-3** | **VS-6** | **VS-20** | **VS-60** | **VS-200** |
|------------------------------------------|----------|----------|-----------|-----------|------------|
| \$\lambda\$ from the bandwidth, kg/m³      | 10.1     | 15.4     | 31.8      | 61.7      | 119.0      |
| \$\lambda\$ from (13), kg/m³               | 10.1     | 15.5     | 31.8      | 61.7      | 118.1      |
| Minh’s excess over the bench line, kg/m³ | 5        | 10       | 26        | 56        | 112        |

The excess is 5 to 7 below \$\lambda\$ because the bench line already contains some layer. “3.2 Hz per factor of ten” is only an average. The true slope is \$2.303f\lambda/(4S)\$, which rises from 0.7 Hz per decade at VS-3 to 7.4 at VS-200, and should not be used.

**O-3. Bandwidth against viscosity.** The square root is exact once the fork’s own loss and the density are taken into account:

|     | \$\$\Delta f = \frac{1}{S}\left( C_{7} + G\sqrt{f\rho\eta} \right),\quad\quad\frac{\partial\ln\Delta f}{\partial\ln\eta} \approx \frac{1}{2}\left( 1 - \frac{C_{7}}{S\,\Delta f} \right) < \frac{1}{2}\$\$ | \(14\) |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

A constant added to a square root always looks shallower than a half on log-log paper, so Minh’s 0.48 and 0.46 are what (14) predicts. With \$C_{7}\$ removed, \$\lambda\sqrt{f}\$ against \$\rho\eta\$ has an exponent of 0.500 ± 0.001 for all liquids and 0.500 ± 0.002 for the oils at 25 °C.

**O-4. Temperature.** Give Adam neither number. He needs \$C_{2}\$, \$C_{3}\$ and \$C_{6}\$. The coefficient of the fork itself is that of the stiffness alone:

|     | \$\$\frac{1}{f}\frac{\partial f}{\partial T} = \frac{1}{200}\,\frac{C_{2} + 2C_{3}t}{1 + C_{2}t + C_{3}t^{2}} = - 193\ ppm/^{\circ}C\ at\ 20\ ^{\circ}C\$\$ | \(15\) |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

It runs from −189 at 5 °C to −207 at 70 °C, and −197 is its average in air. The −178 in water is the tines (−196), plus the water getting lighter (+18) and thinner (+3), less the growing displaced volume (−3). Water’s own behavior must not go into the transmitter: using −178 for −197 would put density out by 13 kg/m³ at 60 °C.

**O-5. Pressure.** The reading is right and the conclusion is not. Over ten runs the frequency held still:

|     | \$\$\frac{\left| f(p) - f(0) \right|}{f(0)} \leq 3\ ppm,\quad 0 \leq p \leq 100\ bar,\ water,\ 20\ ^{\circ}C\$\$ | \(16\) |
|-----|--------------------------------------------------------------------------------------------------------------|--------|

But water at 100 bar is 4.53 kg/m³ denser (IAPWS steam-table formulation), which should have lowered the frequency by 271 ppm. It did not, so the fork must have stiffened by the same amount:

|     | \$\$\frac{K(p)}{K(0)} - 1 = C_{5}P = (5.47 \pm 0.07) \times 10^{- 4}\ at\ 100\ bar\$\$ | \(17\) |
|-----|------------------------------------------------------------------------------------|--------|

Without the correction, density would fall short by 0.045 kg/m³ for each bar.

The cancellation is a coincidence of water near 20 °C. I have put the effect in the stiffness, as the steel is the only part pressure can plausibly change. The runs cannot prove that, because only water was tested; 3 % of the correction is allowed for it.

**O-6. Mounting.** Confirmed, for the two positions tried. The 11 ppm is real but it is temperature: the cell was 0.065 °C warmer on its side, which accounts for 11.7 ppm.

|     | \$\$\rho_{horizontal} - \rho_{vertical} = - 0.01 \pm 0.04\ kg/m^{3}\$\$ | \(18\) |
|-----|---------------------------------------------------------------------|--------|

Tines-up was not tried. Gas matters far more than angle: the bubble in the void run R-422 made density read 52.5 kg/m³ low while viscosity moved by only 3 %.

**O-7. Drive level.** Confirmed, in water, drive levels 1 to 4:

|     | \$\$\left| \rho_{level\, 4} - \rho_{level\, 1} \right| \leq 0.03\ kg/m^{3},\quad\quad\frac{\left| \Delta f_{level\, 4} - \Delta f_{level\, 1} \right|}{\Delta f_{level\, 1}} \leq 0.7\,\%\$\$ | \(19\) |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

It does not carry over to the suspension, whose viscosity depends on the rate of shear.

**O-8. The empty cell.** Not the zero-density point. It held air at 97.3 to 97.6 kPa, which is 1.16 kg/m³ at 20 °C. The zero is

|     | \$\$f(\rho = 0) = 1000\sqrt{C_{1}/C_{4}} = 1187.463 \pm 0.003\ Hz,\quad\quad\Delta f(\rho = 0) = C_{7}/C_{4} = 0.1542\ Hz\$\$ | \(20\) |
|-----|---------------------------------------------------------------------------------------------------------------------------|--------|

Treating 1187.36 Hz as zero would cost 1.2 kg/m³, more than the whole ±1.0.

**O-9. The suspension.** Confirmed as odd, and it matters more for density than for viscosity. In every Newtonian liquid the layer’s mass and its drag are equal. In the suspension, using the weighing-cup density of 1412.3 kg/m³, they are not:

|     | \$\$\frac{\lambda_{mass}}{\lambda_{drag}} = \frac{e\left( S - C_{4} \right) - \rho}{(e/f)\left( S\,\Delta f - C_{7} \right)} = 0.66 \pm 0.01\quad(suspension)\$\$ | \(21\) |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

This is from R-487 to R-489. Over all the Newtonian runs the ratio is 1.000 ± 0.002. Equation (8) assumes it is 1, so for the suspension it takes off too much and reads 1388.6, which is 23.7 ± 0.8 kg/m³ low. A partly elastic liquid, such as a clay gel, does this; the ratio corresponds to an elastic angle of 23° and a viscosity magnitude of 76 mPa·s at 1085 Hz. Equation (9) returns 109 mPa·s. Neither should match 1,140 at 10 rpm or 265 at 100 rpm: the liquid thins with shear, and the fork works at its own rate. Trapped air could also lower a reading, but three fills agreeing within 0.3 kg/m³ argue against it.

#### 5. The data sheet statements

Table 4 gives the verdicts, Table 5 the margins behind K-1 and K-4, and Table 6 the wording to copy.

**Table 4. What the runs support**

[TABLE]

**Table 5. In-service uncertainty at 60 °C, the worst case in the range. Density in kg/m³, then viscosity in % of reading**

| **Liquid density** | **0.5 mPa·s** | **5 mPa·s**  | **50 mPa·s** | **80 mPa·s** | **200 mPa·s** | **500 mPa·s** |
|--------------------|---------------|--------------|--------------|--------------|---------------|---------------|
| 650 kg/m³          | 0.5 \| 4.0 %  | 0.5 \| 3.3 % | 0.7 \| 3.2 % | 0.8 \| 3.2 % | 1.1 \| 3.2 %  | 1.6 \| 3.3 %  |
| 870 kg/m³          | 0.5 \| 3.9 %  | 0.6 \| 3.3 % | 0.8 \| 3.2 % | 0.9 \| 3.2 % | 1.2 \| 3.2 %  | 1.8 \| 3.2 %  |
| 1000 kg/m³         | 0.5 \| 3.8 %  | 0.6 \| 3.3 % | 0.8 \| 3.2 % | 0.9 \| 3.2 % | 1.3 \| 3.2 %  | 2.0 \| 3.2 %  |
| 1350 kg/m³         | 0.6 \| 3.7 %  | 0.6 \| 3.2 % | 0.9 \| 3.1 % | 1.1 \| 3.1 % | 1.5 \| 3.2 %  | 2.3 \| 3.2 %  |
| 1650 kg/m³         | 0.6 \| 3.6 %  | 0.6 \| 3.2 % | 1.0 \| 3.1 % | 1.2 \| 3.1 % | 1.7 \| 3.1 %  | 2.5 \| 3.2 %  |

**Table 6. Wording for the data sheet**

| **Item** | **Replace with**                                                                                                                                                                                                                                          |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **K-1**  | Density accuracy for Newtonian liquids from 680 to 1620 kg/m³: ±1.0 kg/m³ from 0.5 to 50 mPa·s (to 80 mPa·s for liquids up to 1000 kg/m³). ±2.0 kg/m³ up to 500 mPa·s for liquids up to 1000 kg/m³. A status bit shows when ±1.0 kg/m³ no longer applies. |
| **K-2**  | Density is corrected for viscosity automatically, from the fork’s own signal. No viscosity value needs to be entered.                                                                                                                                     |
| **K-3**  | Density is corrected for line pressure from 0 to 100 bar, using the line pressure entered at commissioning. Accuracy applies when the entered value is within 2 bar; each further bar changes the reading by 0.05 kg/m³.                                  |
| **K-4**  | Viscosity accuracy ±5 % of reading for Newtonian liquids, 0.5 to 500 mPa·s.                                                                                                                                                                               |
| **K-5**  | Mounts vertically with the tines down, or horizontally, with no effect on the reading. Install where gas cannot collect between the tines.                                                                                                                |
| **K-6**  | Temperature compensated from 5 to 60 °C.                                                                                                                                                                                                                  |
| **K-7**  | Accuracy figures apply to Newtonian liquids. They do not apply to suspension fertilizers or other shear-thinning liquids.                                                                                                                                 |

“Suspension fertilizers” should also come out of the list “Where it is used” on the data sheet until more batches have been run. The footnote “within two years of calibration” rests on the signal accuracies in FW-0427; the bench work covers five weeks and one fork, and says nothing about drift.

#### 6. Where the FD-30 formula came from

Scott asked why his formula has the form it does. It is equation (8) with the viscous layer not recognized. In the FD-30’s terms, with \$\tau = 1/f\$:

| **FD-30 term**                     | **What it stands for**                                                                                       | **On the FD-40**                                                                                                                                            |
|------------------------------------|--------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \$K_{0},\mspace{6mu} K_{2}\tau^{2}\$ | minus the tine density, and stiffness over volume                                                            | \$- C_{4}\$ and \$10^{6}C_{1}\$, for τ in seconds                                                                                                               |
| \$K_{1}\tau\$                        | Nothing: (1) has no such term. It was soaking up the viscosity of the calibration liquids.                   | Refitting air, heptane, water and perc gives \$K_{1}\$ = −651 kg/m³ per ms. Add λ back first and it falls to −14, with \$K_{2}\$ = 10,361 and \$K_{0}\$ = −7,336. |
| \$K_{18},\mspace{6mu} K_{19}\$       | The same softening of the steel, seen once in proportion to density and once as an offset. Both were needed. | \$\left( C_{2} + C_{6} \right)/100\$ = −0.000432 and \$C_{2}C_{4}/100\$ = −2.83 kg/m³, per °C                                                                   |
| \$K_{V}\eta\$                        | The layer λ, drawn as a straight line through one point. It is really \$G\sqrt{\rho\eta/f}\$.                  | Set with an oil of 870 kg/m³ at 60 mPa·s, \$K_{V}\$ would be 0.67. Density would then read 10 kg/m³ heavy at 10 mPa·s and 218 light at 500.                   |

So the form was sound, and for liquids thinner than 10 mPa·s with a known viscosity it did its job. What the FD-40 adds is the bandwidth, which measures λ directly instead of asking the customer for it.

#### 7. What is not yet established

- **A second fork.** All eight values belong to serial 0007. Production forks need at least C1, C4 and C7 of their own; whether the other five can be shared is unknown. Table 6 assumes every fork is calibrated as well as this one.

- **Pressure in a second liquid,** and at a second temperature. An oil or heptane at 100 bar would settle where the stiffness term belongs. This bears directly on the condensate duty.

- **Temperature range.** One liquid run to 70 °C, and ethanol or brine to −10 °C, could restore the range in draft C.

- **Liquids both dense and viscous.** Above 5 mPa·s, only oils of 849 to 881 kg/m³ were run. The extension rests on (4) depending only on the product ρη.

- **Suspensions.** More batches, with weighing-cup densities, would show whether the 24 kg/m³ is repeatable enough to correct.

#### Appendix A. The fit and its inputs

**Fit.** For each run the two equations in (4) were fitted together by generalized least squares, with unknowns \$C_{1}\$ to \$C_{7}\$ and \$G\$. The weights used frequency repeatability of 0.0017 Hz and bandwidth repeatability of 0.40 % (one standard deviation), plus the reference uncertainties, treated as common to all runs sharing a source. The weighted sum of squares is 164 for 162 degrees of freedom. The repeatabilities were set from the scatter of the fit itself.

**Table 7. Largest differences from reference in the 75 liquid runs**

| **Viscosity range** | **Runs** | **Density, kg/m³** | **Viscosity** |
|---------------------|----------|--------------------|---------------|
| 0.4 to 5 mPa·s      | 60       | 0.10               | 2.2 %         |
| 5 to 50 mPa·s       | 8        | 0.24               | 1.9 %         |
| 50 to 200 mPa·s     | 4        | 0.60               | 2.5 %         |
| 200 to 513 mPa·s    | 3        | 0.95               | 1.8 %         |

**Reference values.** Oils from ORM-26-07715 and other liquids from QA-2231, both interpolated to bath temperature, with kinematic viscosity multiplied by density. Water from the laboratory table, with compression to line pressure from the IAPWS-IF97 formulation (±0.05 kg/m³ at 100 bar allowed). Air from the station barometer with the ideal gas law; its viscosity from Sutherland’s formula. The compressibility of water, the properties of air and the expansion of 316L are handbook values that are not in the project folder.

**In-service uncertainty.** FRES ±4 ppm, BW ±1.5 %, TEMP ±0.15 °C (FW-0427); LINE_P ±2 bar and 3 % of the pressure correction (assumed here); calibration covariance. Combined in quadrature. LINE_P was taken from the pressure column of the field file.

**A term left out.** Theory for a round tine adds a further drag, about 3 % of λ in VS-200 at 20 °C. The runs show only 8 ± 16 % of that amount, so it is omitted; why it is so small is not known. Any effect is inside the scatter of Table 7.

**References.** LN-118 bench notebook; FD-40_run_log.xlsx; ORM-26-07715; QA-2231; FD-40-102 rev B; FW-0427 rev B; FD-40 data sheet draft C; field_readings_2026-09.csv; S. Salazar, e-mail of 6 October 2026; ENG-012 rev 4.

## TN-2026-14\_FD-40\_fork\_equations\_reading\_copy.pdf

[Open the file](output/TN-2026-14_FD-40_fork_equations_reading_copy.pdf) · PDF, 697 KB

```
--- page 1 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
FD-40 density and viscosity fork: response and equations
Number
TN-2026-14
Author
Samantha Abernathy
Revision
A, for review
Date
20 October 2026
Reviewers
Evelyn Crabtree (Engineering Director)
Adam Hall (owner of FW-0427)
Companion file
TN-2026-14_FD-40_workbook.xlsx
Summary
A vibrating tine carries its own steel, the liquid it pushes aside, and a thin layer of liquid that viscosity drags 
along. The frequency feels all three. The bandwidth feels the dragged layer alone, so it supplies the correction 
that the frequency needs. No viscosity has to be entered and nothing has to be iterated:
Here S is the period squared, scaled and corrected for temperature and line pressure, and e is close to 1 
(Section 2). The expressions use exactly the eight coefficient slots in FW-0427. They reproduce 75 bench runs in 
liquids within 0.10 kg/m³ up to 5 mPa·s, 0.6 kg/m³ up to 142 mPa·s and 1.0 kg/m³ at 513 mPa·s, and viscosity 
within 2.5 %.
What this means for the data sheet, at 95 % and with the in-service signal accuracies of FW-0427:

Density is good to ±1.0 kg/m³ up to 50 mPa·s (80 mPa·s for liquids no heavier than 1000 kg/m³) and to ±2.0 
kg/m³ at 500 mPa·s. K-1 as drafted claims more than that.

Pressure does act on the fork. It stiffens the tines by just enough to hide the water getting denser. Left 
uncorrected, density reads 4.5 kg/m³ low at 100 bar.

Viscosity within ±5 % from 0.5 to 500 mPa·s is supported, for Newtonian liquids.

Suspension fertilizer is not supported. The one batch tested read 23.7 kg/m³ low, and no test on the 
transmitter’s own signals can detect it.
K-4 stands once it says “Newtonian”. The other six statements need new wording, which is in Table 6. 
Everything here comes from one fork, serial 0007.
1. How the fork responds to the liquid
Take the two tines as one oscillator with stiffness K, effective mass Me and damping R, driven by a force F that 
gives a tine velocity u:
(1)
The liquid adds mass in two ways and damping in one. The tines push aside a volume V of liquid, which adds a 
mass Vρ. Viscosity makes a layer of liquid cling to the surface. At about 1100 Hz the layer is thin: 17 µm in 
water and 0.4 mm in VS-200, against a tine radius of 6.35 mm. For a thin layer on an oscillating surface, 
Stokes’s solution gives equal in-phase and out-of-phase drag, √(π fρη) per unit area and velocity. With an 
effective wetted area A this adds
TN-2026-14 rev A, 20 October 2026    Page 1

--- page 2 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
(2)
What the loop measures. The loop holds velocity in phase with force, so the bracket multiplying j in (1) is zero. 
At ±45° the same bracket equals ± R. Hence
(3)
The second of these is first order in Δf/f, which never exceeds 1.5 % here.
Turn masses into densities. Divide by the displaced volume at 20 °C, V20, and call the total S. The layer then has 
its own density λ, and the same λ appears in both measurements:
(4)
Temperature softens the steel and enlarges the displaced volume. Pressure stiffens the fork. With t and P the 
scaled temperature and gauge pressure:
(5)
Equations (4) are two equations in two unknowns, ρ and λ. Solving them, with no approximation beyond the 
thin layer and (3), gives the transmitter expressions in Section 2.
Figure 1. (a) The layer density from the frequency, with the reference density subtracted, and from the bandwidth, with no 
density used. (b) What is left after equation (8). The shaded band is the scatter expected from ±0.9 % (k = 2) bench 
repeatability in bandwidth.
Two checks that this is the right picture. First, if G is fitted separately to the frequencies and to the 
bandwidths, the two values agree: their ratio is 1.000 ± 0.002. Second, if every oil frequency is left out of the 
fit, equation (8) still predicts the density of all 20 oil runs within 0.25 kg/m³ for VS-3 to VS-20, 0.6 for VS-60 and 
1.0 for VS-200, where the correction itself is as large as 119 kg/m³.
TN-2026-14 rev A, 20 October 2026    Page 2

--- page 3 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
It also agrees with the drawing. Two lone cylinders of radius a = 6.35 mm would have G = 2/(a√π) = 177.7 
m⁻¹. The runs give 185.4, 4 % more, which is reasonable for two neighboring tines of finite length. The effective 
tine density is C4 = 7342 kg/m³, against 7980 for 316L. The ratio, 1.087, is the added-mass factor, which is 1 for 
a lone long cylinder.
Table 1. Symbols
Symbol
Meaning
Unit
Symbol
Meaning
Unit
ρ
density of the liquid
kg/m³
F, u
drive force; tine velocity
N; m/s
η
dynamic viscosity of the liquid
Pa·s
K, K20
stiffness; at 20 °C, 0 bar gauge
N/m
f
loop resonance frequency, FRES
Hz
M, Me
tine mass; effective moving mass
kg
Δf
bandwidth, BW, taken positive
Hz
R, R0
damping; the fork’s own part
kg/s
T
temperature, TEMP
°C
V, V20
displaced volume; at 20 °C
m³
p
line pressure, LINE_P
bar gauge
A
effective wetted area
m²
t
(T−20)/100
none
G
drag constant, A/(2√π V20)
m⁻¹
P
p/100
none
a
tine radius, 6.35 mm
m
S
total effective density, eq. (4)
kg/m³
j
imaginary unit
none
λ
density of the viscous layer
kg/m³
Ux
95 % uncertainty (k = 2) of x
as x
X
loss density, S Δf/f
kg/m³
U0
part of Uρ not due to Δf
kg/m³
e
expansion factor, eq. (5)
none
C1 to C8
coefficients
Table 2
δf
shift of f caused by λ
Hz
τ
period, 1/f
s
2. The expressions for the transmitter
(6)
(7)
(8)
(9)
One pass from top to bottom, using only add, subtract, multiply and divide. The square root is not needed.
Two points for the code. (i) FW-0427 defines BW as the frequency at +45° minus the frequency at −45°. Tine 
velocity leads the force below resonance, so if the phase is taken as velocity relative to force that difference is 
negative. The bench log records its size only. BW must enter (6) to (10) as a positive number. (ii) In an empty 
pipe ρ from (8) is about 1 kg/m³ and (9) means nothing. The test below catches this.
TN-2026-14 rev A, 20 October 2026    Page 3

--- page 4 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
Table 2. Coefficients for fork 0007. Reference 20 °C and 0 bar gauge
Slot
Enter
U (k = 2)
Unit
Physical meaning
Fixed mainly by runs
C1
10352.91
0.25
kg/m³
K20/(4π2V20 f0
2), with f0 = 1000 Hz
R-401 to R-429
C2
−0.03859390
0.000016
none
stiffness with temperature
R-401 to R-410 (air)
C3
−0.002018124
0.000038
none
the same, squared term
R-401 to R-410 (air)
C4
7342.136
0.19
kg/m³
M/V20, effective tine density
R-401 to R-429
C5
0.0005471076
0.0000072
none
stiffness with pressure
R-456 to R-465
C6
−0.004633751
0.00012
none
expansion of the displaced volume
R-450 to R-455, oils at 40 °C
C7
1132.485
3.0
kg/(m³·s)
R0/(2π V20), loss in the fork itself
R-401 to R-410, thin liquids
C8
0.02908388
0.000056
10⁻³ m²
1/G2; as entered, η comes out in mPa·s
R-430 to R-449, thin liquids
All eight come from one least-squares fit to 85 runs: R-401 to R-486 without the void R-422. The suspension 
runs R-487 to R-489 are not in it. The values for C1 and C4 are strongly correlated (0.98), so their separate 
uncertainties must not be added. The workbook carries the full covariance matrix; calibration contributes only 
0.04 to 0.05 kg/m³ and 0.2 % of viscosity to the field readings. C6 can be checked: three times the handbook 
expansion of 316L, 16.0 × 10⁻⁶ per °C, gives −0.0048.
Uncertainty and status bit 4. In service the density uncertainty has a nearly constant part U0, mostly the ±0.15 
°C on TEMP, and a part from the ±1.5 % on BW, which grows with X:
(10)
Uρ reaches 1.0 kg/m³ at X = 54, so 53 is the limit. Viscosity stays inside ±5 % everywhere that bit 4 is clear. Set 
bit 4 unless all of these hold:
(11)
This answers FW-0427 items 6.1 and 6.2. It assumes LINE_P is within 2 bar of the true pressure. No test on 
FRES, BW and TEMP can tell a suspension from an oil (O-9), nor detect gas caught between the tines (O-6).
3. Field readings of September
Table 3. The six readings through (6) to (9), for FW-0427 item 6.3. Intermediate values for every line are in the workbook
Reading
Liquid
Density
kg/m³
U
kg/m³
Viscosity
mPa·s
U
mPa·s
Bit 4
Use
FR-1
UAN-32, tank 7, 14.2 °C
1329.4
0.6
3.64
0.12
0
yes
FR-2
Condensate, 31.4 °C, 68 bar
737.2
0.5
0.616
0.024
0
yes; 734.2 if LINE_P were 
left at 0
FR-3
Crude oil, 24.6 °C
893.5
0.7
38.6
1.2
0
yes
FR-4
Heavy crude blend, 22.3 °C
951.4
1.6
321
10
1
yes, at the wider density 
figure
FR-5
10-30-0 suspension, 18.9 °C
1392.4*
1.3*
128*
4*
1
not valid, see below
FR-6
Produced water, 57.7 °C
1081.4
0.5
0.638
0.023
0
yes
*These are what the equations return, with the uncertainty of the signals only. They leave out the error from 
the liquid being a suspension. On the bench that error was −23.7 kg/m³; the same proportion here would put 
TN-2026-14 rev A, 20 October 2026    Page 4

--- page 5 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
FR-5 near 1418 kg/m³, which is an estimate and not a measurement. Bit 4 is set for FR-5 because X = 76, not 
because it is a suspension. The crude oils are taken to be Newtonian, which has not been checked.
4. The bench observations, restated
Error limits are at 95 %. “Bench line” means the straight line in O-1.
O-1. Density against period squared. The straight line is right, but it belongs to ρ+λ, not to ρ. At 20 °C and 0 
bar:
(12)
I reproduce 10,289 and 7,297 from the same runs. Those numbers differ because they have absorbed the layer 
that even thin liquids carry, from 2.9 kg/m³ in heptane to 11.3 in UAN-32. With λ included the largest miss in 
the thin liquids falls from 3.5 to 0.10 kg/m³.
O-2. Thick oils read heavy. Confirmed, and the amount is λ. Its effect on frequency is half the bandwidth the 
liquid adds:
(13)
The two routes to λ agree:
At 20 °C
VS-3
VS-6
VS-20
VS-60
VS-200
λ from the bandwidth, kg/m³
10.1
15.4
31.8
61.7
119.0
λ from (13), kg/m³
10.1
15.5
31.8
61.7
118.1
Minh’s excess over the bench line, kg/m³
5
10
26
56
112
The excess is 5 to 7 below λ because the bench line already contains some layer. “3.2 Hz per factor of ten” is 
only an average. The true slope is 2.303fλ/(4S), which rises from 0.7 Hz per decade at VS-3 to 7.4 at VS-200, and 
should not be used.
O-3. Bandwidth against viscosity. The square root is exact once the fork’s own loss and the density are taken 
into account:
(14)
A constant added to a square root always looks shallower than a half on log-log paper, so Minh’s 0.48 and 0.46 
are what (14) predicts. With C7 removed, λ√f against ρη has an exponent of 0.500 ± 0.001 for all liquids and 
0.500 ± 0.002 for the oils at 25 °C.
O-4. Temperature. Give Adam neither number. He needs C2, C3 and C6. The coefficient of the fork itself is that 
of the stiffness alone:
(15)
TN-2026-14 rev A, 20 October 2026    Page 5

--- page 6 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
It runs from −189 at 5 °C to −207 at 70 °C, and −197 is its average in air. The −178 in water is the tines (−196), 
plus the water getting lighter (+18) and thinner (+3), less the growing displaced volume (−3). Water’s own 
behavior must not go into the transmitter: using −178 for −197 would put density out by 13 kg/m³ at 60 °C.
O-5. Pressure. The reading is right and the conclusion is not. Over ten runs the frequency held still:
(16)
But water at 100 bar is 4.53 kg/m³ denser (IAPWS steam-table formulation), which should have lowered the 
frequency by 271 ppm. It did not, so the fork must have stiffened by the same amount:
(17)
Without the correction, density would fall short by 0.045 kg/m³ for each bar.
The cancellation is a coincidence of water near 20 °C. I have put the effect in the stiffness, as the steel is the 
only part pressure can plausibly change. The runs cannot prove that, because only water was tested; 3 % of the 
correction is allowed for it.
O-6. Mounting. Confirmed, for the two positions tried. The 11 ppm is real but it is temperature: the cell was 
0.065 °C warmer on its side, which accounts for 11.7 ppm.
(18)
Tines-up was not tried. Gas matters far more than angle: the bubble in the void run R-422 made density read 
52.5 kg/m³ low while viscosity moved by only 3 %.
O-7. Drive level. Confirmed, in water, drive levels 1 to 4:
(19)
It does not carry over to the suspension, whose viscosity depends on the rate of shear.
O-8. The empty cell. Not the zero-density point. It held air at 97.3 to 97.6 kPa, which is 1.16 kg/m³ at 20 °C. The 
zero is
(20)
Treating 1187.36 Hz as zero would cost 1.2 kg/m³, more than the whole ±1.0.
O-9. The suspension. Confirmed as odd, and it matters more for density than for viscosity. In every Newtonian 
liquid the layer’s mass and its drag are equal. In the suspension, using the weighing-cup density of 1412.3 
kg/m³, they are not:
(21)
This is from R-487 to R-489. Over all the Newtonian runs the ratio is 1.000 ± 0.002. Equation (8) assumes it is 1, 
so for the suspension it takes off too much and reads 1388.6, which is 23.7 ± 0.8 kg/m³ low. A partly elastic 
liquid, such as a clay gel, does this; the ratio corresponds to an elastic angle of 23° and a viscosity magnitude of 
76 mPa·s at 1085 Hz. Equation (9) returns 109 mPa·s. Neither should match 1,140 at 10 rpm or 265 at 100 rpm: 
the liquid thins with shear, and the fork works at its own rate. Trapped air could also lower a reading, but three 
fills agreeing within 0.3 kg/m³ argue against it.
TN-2026-14 rev A, 20 October 2026    Page 6

--- page 7 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
5. The data sheet statements
Table 4 gives the verdicts, Table 5 the margins behind K-1 and K-4, and Table 6 the wording to copy.
Table 4. What the runs support
Item
Equation or inequality supported
Verdict on draft C
K-1
Uρ ≤ 1.0 kg/m³ when X ≤ 53; that is η ≤ 50 mPa·s up to 1650 kg/m³, 
or η ≤ 80 mPa·s up to 1000 kg/m³.
Uρ ≤ 2.0 kg/m³ for η ≤ 500 mPa·s up to 1000 kg/m³.
Not supported at 500 mPa·s. It would need BW 
good to about ±0.7 %, against ±1.5 % in FW-
0427.
K-2
ρ = e(S−C4)−λ, where λ is about 5 kg/m³ at 1 mPa·s and 120 at 500 
mPa·s. Error left after correction: at most 0.015 X.
Not supported. The reading is corrected for 
viscosity; it is not independent of it.
K-3
∂ρ/∂ p = −0.045 kg/m³ per bar before correction, −4.5 at 100 bar. 
After correction, 0.045 kg/m³ per bar of error in LINE_P.
Not supported. True only if the line pressure is 
entered.
K-4
Uη/η ≈ 2 × 1.5 % ×  X/(X−C7/f) ≤ 4.0 % for 0.5 to 500 mPa·s. Bench 
runs, 0.41 to 513 mPa·s: all within 2.5 %.
Supported, with “Newtonian” added.
K-5
|ρH−ρV| ≤ 0.05 kg/m³, tines down and horizontal only.
Supported for two positions, not for “any”.
K-6
After correction, water from 5 to 60 °C is within 0.07 kg/m³ of 
reference. ±0.15 °C on TEMP gives ±0.5 kg/m³.
Supported from 5 to 60 °C. No liquid was run 
above 60 °C and nothing at all below 5 °C.
K-7
ρreading−ρtrue = −23.7±0.8 kg/m³, one batch of 10-30-0.
Not supported.
Table 5. In-service uncertainty at 60 °C, the worst case in the range. Density in kg/m³, then viscosity in % of reading
Liquid density
0.5 mPa·s
5 mPa·s
50 mPa·s
80 mPa·s
200 mPa·s
500 mPa·s
650 kg/m³
0.5 | 4.0 %
0.5 | 3.3 %
0.7 | 3.2 %
0.8 | 3.2 %
1.1 | 3.2 %
1.6 | 3.3 %
870 kg/m³
0.5 | 3.9 %
0.6 | 3.3 %
0.8 | 3.2 %
0.9 | 3.2 %
1.2 | 3.2 %
1.8 | 3.2 %
1000 kg/m³
0.5 | 3.8 %
0.6 | 3.3 %
0.8 | 3.2 %
0.9 | 3.2 %
1.3 | 3.2 %
2.0 | 3.2 %
1350 kg/m³
0.6 | 3.7 %
0.6 | 3.2 %
0.9 | 3.1 %
1.1 | 3.1 %
1.5 | 3.2 %
2.3 | 3.2 %
1650 kg/m³
0.6 | 3.6 %
0.6 | 3.2 %
1.0 | 3.1 %
1.2 | 3.1 %
1.7 | 3.1 %
2.5 | 3.2 %
Table 6. Wording for the data sheet
Item
Replace with
K-1
Density accuracy for Newtonian liquids from 680 to 1620 kg/m³: ±1.0 kg/m³ from 0.5 to 50 mPa·s (to 80 mPa·s for 
liquids up to 1000 kg/m³). ±2.0 kg/m³ up to 500 mPa·s for liquids up to 1000 kg/m³. A status bit shows when ±1.0 
kg/m³ no longer applies.
K-2
Density is corrected for viscosity automatically, from the fork’s own signal. No viscosity value needs to be 
entered.
K-3
Density is corrected for line pressure from 0 to 100 bar, using the line pressure entered at commissioning. 
Accuracy applies when the entered value is within 2 bar; each further bar changes the reading by 0.05 kg/m³.
K-4
Viscosity accuracy ±5 % of reading for Newtonian liquids, 0.5 to 500 mPa·s.
K-5
Mounts vertically with the tines down, or horizontally, with no effect on the reading. Install where gas cannot 
collect between the tines.
K-6
Temperature compensated from 5 to 60 °C.
K-7
Accuracy figures apply to Newtonian liquids. They do not apply to suspension fertilizers or other shear-thinning 
liquids.
TN-2026-14 rev A, 20 October 2026    Page 7

--- page 8 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
“Suspension fertilizers” should also come out of the list “Where it is used” on the data sheet until more batches 
have been run. The footnote “within two years of calibration” rests on the signal accuracies in FW-0427; the 
bench work covers five weeks and one fork, and says nothing about drift.
6. Where the FD-30 formula came from
Scott asked why his formula has the form it does. It is equation (8) with the viscous layer not recognized. In the 
FD-30’s terms, with τ = 1/f:
FD-30 term
What it stands for
On the FD-40
K0, K2τ2
minus the tine density, and stiffness over 
volume
−C4 and 106C1, for τ in seconds
K1τ
Nothing: (1) has no such term. It was soaking up 
the viscosity of the calibration liquids.
Refitting air, heptane, water and perc gives K1 = −651 kg/m³ 
per ms. Add λ back first and it falls to −14, with K2 = 10,361 
and K0 = −7,336.
K18, K19
The same softening of the steel, seen once in 
proportion to density and once as an offset. 
Both were needed.
(C2+C6)/100 = −0.000432 and C2C4/100 = −2.83 kg/m³, per 
°C
KVη
The layer λ, drawn as a straight line through one 
point. It is really G√(ρη/f).
Set with an oil of 870 kg/m³ at 60 mPa·s, KV would be 0.67. 
Density would then read 10 kg/m³ heavy at 10 mPa·s and 
218 light at 500.
So the form was sound, and for liquids thinner than 10 mPa·s with a known viscosity it did its job. What the FD-
40 adds is the bandwidth, which measures λ directly instead of asking the customer for it.
7. What is not yet established

A second fork. All eight values belong to serial 0007. Production forks need at least C1, C4 and C7 of their 
own; whether the other five can be shared is unknown. Table 6 assumes every fork is calibrated as well as 
this one.

Pressure in a second liquid, and at a second temperature. An oil or heptane at 100 bar would settle where 
the stiffness term belongs. This bears directly on the condensate duty.

Temperature range. One liquid run to 70 °C, and ethanol or brine to −10 °C, could restore the range in 
draft C.

Liquids both dense and viscous. Above 5 mPa·s, only oils of 849 to 881 kg/m³ were run. The extension 
rests on (4) depending only on the product ρη.

Suspensions. More batches, with weighing-cup densities, would show whether the 24 kg/m³ is repeatable 
enough to correct.
Appendix A. The fit and its inputs
Fit. For each run the two equations in (4) were fitted together by generalized least squares, with unknowns C1 
to C7 and G. The weights used frequency repeatability of 0.0017 Hz and bandwidth repeatability of 0.40 % (one 
standard deviation), plus the reference uncertainties, treated as common to all runs sharing a source. The 
weighted sum of squares is 164 for 162 degrees of freedom. The repeatabilities were set from the scatter of 
the fit itself.
TN-2026-14 rev A, 20 October 2026    Page 8

--- page 9 of 9 ---
Cherokee Strip Instrument Company   |   Technical note
Table 7. Largest differences from reference in the 75 liquid runs
Viscosity range
Runs
Density, kg/m³
Viscosity
0.4 to 5 mPa·s
60
0.10
2.2 %
5 to 50 mPa·s
8
0.24
1.9 %
50 to 200 mPa·s
4
0.60
2.5 %
200 to 513 mPa·s
3
0.95
1.8 %
Reference values. Oils from ORM-26-07715 and other liquids from QA-2231, both interpolated to bath 
temperature, with kinematic viscosity multiplied by density. Water from the laboratory table, with 
compression to line pressure from the IAPWS-IF97 formulation (±0.05 kg/m³ at 100 bar allowed). Air from the 
station barometer with the ideal gas law; its viscosity from Sutherland’s formula. The compressibility of water, 
the properties of air and the expansion of 316L are handbook values that are not in the project folder.
In-service uncertainty. FRES ±4 ppm, BW ±1.5 %, TEMP ±0.15 °C (FW-0427); LINE_P ±2 bar and 3 % of the 
pressure correction (assumed here); calibration covariance. Combined in quadrature. LINE_P was taken from 
the pressure column of the field file.
A term left out. Theory for a round tine adds a further drag, about 3 % of λ in VS-200 at 20 °C. The runs show 
only 8 ± 16 % of that amount, so it is omitted; why it is so small is not known. Any effect is inside the scatter of 
Table 7.
References. LN-118 bench notebook; FD-40_run_log.xlsx; ORM-26-07715; QA-2231; FD-40-102 rev B; FW-0427 
rev B; FD-40 data sheet draft C; field_readings_2026-09.csv; S. Salazar, e-mail of 6 October 2026; ENG-012 rev 
4.
TN-2026-14 rev A, 20 October 2026    Page 9
```

## TN-2026-14\_FD-40\_workbook.xlsx

[Open the file](output/TN-2026-14_FD-40_workbook.xlsx) · Excel workbook, 58 KB

**Sheet: Field readings**

| Field readings of September 2026, taken through the equations line by line |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One column per reading, one row per line of code. Equation numbers refer to TN-2026-14. |   |   |   |   |   |   |   |   |
| Line | Quantity | Code | FR-1 | FR-2 | FR-3 | FR-4 | FR-5 | FR-6 |
|   | Service | field\_readings\_2026-09.csv | UAN-32, tank 7 | Condensate, 68 bar | Crude oil | Heavy crude blend | 10-30-0 suspension | Produced water |
| Inputs |   |   |   |   |   |   |   |   |
|   | FRES, resonance frequency | Hz | 1093.13 | 1129.41 | 1117.98 | 1110.3 | 1084.29 | 1099.96 |
|   | BW, bandwidth (magnitude) | Hz | 1.6824 | 0.6598 | 4.5412 | 12.9969 | 9.3772 | 0.7415 |
|   | TEMP | °C | 14.2 | 31.4 | 24.6 | 22.3 | 18.9 | 57.7 |
|   | LINE\_P | bar gauge | 1.8 | 68 | 2.4 | 3.1 | 1.2 | 6.2 |
| Density and viscosity |   |   |   |   |   |   |   |   |
| 1 | t, scaled temperature | (TEMP - 20)/100 | -0.058 | 0.114 | 0.046 | 0.023 | -0.011 | 0.377 |
| 2 | P, scaled pressure | LINE\_P/100 | 0.018 | 0.68 | 0.024 | 0.031 | 0.012 | 0.062 |
| 3 | q, scaled period squared | (1000/FRES)\*(1000/FRES) | 0.8369 | 0.784 | 0.8001 | 0.8112 | 0.8506 | 0.8265 |
| 4 | S, total effective density, kg/m³   (6) | C1\*q\*(1 + t\*(C2 + t\*C3))\*(1 + C5\*P) | 8683.49 | 8083.46 | 8268.42 | 8390.87 | 8809.65 | 8430.06 |
| 5 | e, expansion factor | 1 + C6\*t | 1.0003 | 0.9995 | 0.9998 | 0.9999 | 1.0001 | 0.9983 |
| 6 | X, loss density, kg/m³ | S\*BW/FRES | 13.3645 | 4.7224 | 33.5859 | 98.2219 | 76.188 | 5.6828 |
| 7 | λ, viscous layer density, kg/m³   (7) | e\*(X - C7/FRES) | 12.3318 | 3.7177 | 32.566 | 97.1915 | 75.1473 | 4.6451 |
| 8 | ρ, density, kg/m³   (8) | e\*(S - C4) - λ | 1329.38 | 737.216 | 893.523 | 951.429 | 1392.44 | 1081.38 |
| 9 | η, dynamic viscosity, mPa·s   (9) | C8\*λ\*λ\*FRES/ρ | 3.6369 | 0.6158 | 38.5933 | 320.606 | 127.894 | 0.6383 |
| Status bit 4 (11): set if any test fails |   |   |   |   |   |   |   |   |
| 10 | BW in range? | BW &gt;= 0.50 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | Viscous correction in range? | X &lt;= 53 | 0 | 0 | 0 | 1 | 1 | 0 |
| 12 | Temperature in range? | 5 &lt;= TEMP &lt;= 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | Pressure in range? | 0 &lt;= LINE\_P &lt;= 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | Bit 4 | 1 if any of lines 10 to 13 is 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| Results, as the transmitter shows them, with 95 % uncertainty from sheet Uncertainty |   |   |   |   |   |   |   |   |
|   | Density, kg/m³ | to 0.1 | 1329.4 | 737.2 | 893.5 | 951.4 | 1392.4 | 1081.4 |
|   | U(density), kg/m³ | k = 2 | 0.5594 | 0.5085 | 0.7097 | 1.5565 | 1.2596 | 0.543 |
|   | Viscosity, mPa·s | three significant digits | 3.64 | 0.616 | 38.6 | 321 | 128 | 0.638 |
|   | U(viscosity), mPa·s | k = 2 | 0.119 | 0.0236 | 1.2179 | 10.2347 | 4.0027 | 0.0235 |
|   | U(viscosity), % of reading | k = 2 | 0.0327 | 0.0383 | 0.0316 | 0.0319 | 0.0313 | 0.0368 |
|   | Can it be used? | Assumes a Newtonian liquid, except FR-5 | Within ±1.0 kg/m³ and ±5 % | Within ±1.0 kg/m³ and ±5 % | Within ±1.0 kg/m³ and ±5 % | Viscosity within ±5 %. Density outside ±1.0, inside ±2.0 kg/m³ | NOT VALID as a density. See note 1 | Within ±1.0 kg/m³ and ±5 % |
|   | Density if LINE\_P had been left at 0, kg/m³ | shows what the pressure term does | 1329.3 | 734.213 | 893.414 | 951.288 | 1392.38 | 1081.1 |
|   | Density from bench line O-1, kg/m³ | 10289\*q - 7297, for comparison only | 1313.59 | 769.274 | 934.921 | 1049.35 | 1454.5 | 1206.91 |
| Note 1. FR-5 is a clay suspension, not a Newtonian liquid. The values and uncertainties shown are what the equations return; they do not include the error from the liquid being a suspension. |   |   |   |   |   |   |   |   |
| On the bench the same kind of product (R-487 to R-489) read 23.7 kg/m³ below the weighing cup. If FR-5 behaves in the same proportion its density is near 1418 kg/m³; that is an estimate, not a measurement. |   |   |   |   |   |   |   |   |
| Its viscosity is an apparent value at the fork's own rate of shear and will not agree with a spindle viscometer. |   |   |   |   |   |   |   |   |
| Note 2. Line pressure was read by T. Padilla at the time of each reading; it is used here as LINE\_P. A fixed LINE\_P will be in error by 0.045 kg/m³ for each bar the line moves. |   |   |   |   |   |   |   |   |

**Sheet: Coefficients**

| FD-40 fork 0007: coefficients C1 to C8 |   |   |   |   |   |
|---|---|---|---|---|---|
| Companion to TN-2026-14. Every other sheet reads its coefficients and limits from here. Yellow = entered value; everything else is a formula. |   |   |   |   |   |
| Slot | Value to enter<br>(7 digits) | U, 95 %<br>(k = 2) | Unit | What it is | Set mainly by |
| C1 | 10352.9 | 0.2501 | kg/m³ | Stiffness of the tines over displaced volume, at 20 °C and 0 bar, for f in units of 1000 Hz | R-401 to R-421, R-423 to R-429 |
| C2 | -0.0386 | 0 | per 100 °C | Stiffness against temperature, linear | Air R-401 to R-410 |
| C3 | -0.002 | 0 | (per 100 °C)² | Stiffness against temperature, squared | Air R-401 to R-410 |
| C4 | 7342.14 | 0.1914 | kg/m³ | Tine mass over displaced volume | R-401 to R-421, R-423 to R-429 |
| C5 | 0.0005 | 0 | per 100 bar | Stiffness against line pressure | Pressure runs R-456 to R-465 |
| C6 | -0.0046 | 0.0001 | per 100 °C | Thermal expansion of the displaced volume (1/volume falls as the steel grows) | Water R-450 to R-455, oils at 40 °C |
| C7 | 1132.48 | 2.9511 | kg/(m³·s) | Loss in the fork itself, with no liquid | Air R-401 to R-410, thin liquids |
| C8 | 0.0291 | 0.0001 | 10⁻³ m² | Drag constant, 1/G². Entered in 10⁻³ m² so that η comes out in mPa·s | Oils R-430 to R-449, thin liquids |
| Enter the number in column B with λ and ρ in kg/m³ and FRES in Hz; C8·λ²·FRES/ρ is then in mPa·s. t = (TEMP − 20)/100 and P = LINE\_P/100. |   |   |   |   |   |
| C1 and C4 are strongly correlated (0.98), so do not combine the U column in quadrature. Use sheet Covariance, as sheet Uncertainty does. |   |   |   |   |   |
| Accuracy of the inputs in service, 95 % |   |   |   |   |   |
| FRES | 0 |   | of reading | FW-0427 section 1 |   |
| BW | 0.015 |   | of reading | FW-0427 section 1 |   |
| TEMP | 0.15 |   | °C | FW-0427 section 1 |   |
| LINE\_P | 2 |   | bar | Assumed here: entered pressure within 2 bar of the true line pressure |   |
| Pressure model | 0.03 |   | of correction | Assumed here: pressure law was measured in water only (TN-2026-14, O-5) |   |
| Limits for status bit 4 |   |   |   |   |   |
| BW at least | 0.5 |   | Hz | Below this: empty pipe, or thinner than anything run |   |
| X at most | 53 |   | kg/m³ | X = S·BW/f. Above this the density uncertainty exceeds 1.0 kg/m³ |   |
| TEMP at least | 5 |   | °C | Coldest liquid run |   |
| TEMP at most | 60 |   | °C | Hottest liquid run |   |
| LINE\_P, 0 to | 100 |   | bar g | Highest pressure run |   |

**Sheet: Uncertainty**

| Uncertainty of each field reading, 95 % (k = 2) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each row is one independent contribution, combined in quadrature. Sensitivities are the exact derivatives of the code lines. |   |   |   |   |   |   |   |   |
| Symbol | Quantity | Formula | FR-1 | FR-2 | FR-3 | FR-4 | FR-5 | FR-6 |
| Working values |   |   |   |   |   |   |   |   |
| s′ | Relative change of S per °C | (C2 + 2\*C3\*t)/(1 + C2\*t + C3\*t²)/100 | -0.0004 | -0.0004 | -0.0004 | -0.0004 | -0.0004 | -0.0004 |
| D | e\*S\*(1 - BW/FRES), kg/m³ | part of ρ that scales with stiffness | 8672.46 | 8074.47 | 8233.08 | 8291.76 | 8733.91 | 8409.66 |
| π′ | Relative change of S per bar | C5/(1 + C5\*P)/100 | 0 | 0 | 0 | 0 | 0 | 0 |
| Density, kg/m³ |   |   |   |   |   |   |   |   |
| FRES | Frequency | e\*(2\*S - 3\*X + C7/FRES)\*U\_f | 0.0693 | 0.0646 | 0.0657 | 0.0659 | 0.0696 | 0.0673 |
| BW | Bandwidth | e\*X\*U\_BW | 0.2005 | 0.0708 | 0.5037 | 1.4732 | 1.1429 | 0.0851 |
| TEMP | Temperature | \|D\*s′ + ρ\*C6/(100\*e)\|\*U\_T | 0.5071 | 0.4802 | 0.486 | 0.4882 | 0.5145 | 0.5212 |
| LINE\_P | Entered line pressure | D\*π′\*U\_p | 0.0949 | 0.0883 | 0.0901 | 0.0907 | 0.0956 | 0.092 |
| model | Pressure law outside water | U\_pm \* D\*π′\*LINE\_P | 0.0026 | 0.0901 | 0.0032 | 0.0042 | 0.0017 | 0.0086 |
| C1–C8 | Calibration, with correlations | 2\*SQRT(J·Cov·J) | 0.0419 | 0.0531 | 0.0368 | 0.0371 | 0.0417 | 0.0537 |
| U(ρ) | Density, all combined, kg/m³ | root sum of squares | 0.5594 | 0.5085 | 0.7097 | 1.5565 | 1.2596 | 0.543 |
| Viscosity, relative. ln η = ln C8 + 2 ln λ + ln f − ln ρ |   |   |   |   |   |   |   |   |
| FRES | Frequency | \|2\*e\*(C7/FRES - 3\*X)/λ + 1 + (row 10)/(U\_f\*ρ)\|\*U\_f | 0 | 0.0001 | 0.0001 | 0 | 0 | 0 |
| BW | Bandwidth | (2\*e\*X/λ + e\*X/ρ)\*U\_BW | 0.0327 | 0.0382 | 0.0315 | 0.0319 | 0.0312 | 0.0367 |
| TEMP | Temperature | \|2\*(e\*X\*s′/λ + C6/(100e)) - (∂ρ/∂T)/ρ\|\*U\_T | 0.0002 | 0.0005 | 0.0004 | 0.0004 | 0.0002 | 0.0003 |
| LINE\_P | Entered line pressure | \|2\*e\*X/λ - D/ρ\|\*π′\*U\_p | 0 | 0.0001 | 0.0001 | 0.0001 | 0 | 0.0001 |
| model | Pressure law outside water | as above, U\_pm\*LINE\_P for U\_p | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| C1–C8 | Calibration, with correlations | 2\*SQRT(J·Cov·J) | 0.0019 | 0.0023 | 0.0019 | 0.0019 | 0.0019 | 0.0021 |
| Viscosity, combined |   |   |   |   |   |   |   |   |
| U(η)/η | Viscosity, relative | root sum of squares | 0.0327 | 0.0383 | 0.0316 | 0.0319 | 0.0313 | 0.0368 |
| U(η) | Viscosity, mPa·s | η\*U(η)/η | 0.119 | 0.0236 | 1.2179 | 10.2347 | 4.0027 | 0.0235 |
| J for density: ∂ρ/∂C |   |   |   |   |   |   |   |   |
| C1 |   | D/C1 | 0.8377 | 0.7799 | 0.7952 | 0.8009 | 0.8436 | 0.8123 |
| C2 |   | D\*t/(1 + C2\*t + C3\*t²) | -501.882 | 924.582 | 379.397 | 190.88 | -96.0322 | 3218.19 |
| C3 |   | D\*t²/(1 + C2\*t + C3\*t²) | 29.1092 | 105.402 | 17.4523 | 4.3902 | 1.0564 | 1213.26 |
| C4 |   | -e | -1.0003 | -0.9995 | -0.9998 | -0.9999 | -1.0001 | -0.9983 |
| C5 |   | D\*P/(1 + C5\*P) | 156.103 | 5488.6 | 197.591 | 257.04 | 104.806 | 521.381 |
| C6 |   | t\*ρ/e | -77.0836 | 84.0871 | 41.1108 | 21.8852 | -15.3161 | 408.394 |
| C7 |   | e/FRES | 0.0009 | 0.0009 | 0.0009 | 0.0009 | 0.0009 | 0.0009 |
| C8 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J for viscosity: ∂(ln η)/∂C = 2·(∂λ/∂C)/λ − (∂ρ/∂C)/ρ |   |   |   |   |   |   |   |   |
| C1 |   | 2\*(e\*X/C1)/λ - Jρ/ρ | -0.0004 | -0.0008 | -0.0007 | -0.0006 | -0.0004 | -0.0005 |
| C2 |   | same pattern | 0.2521 | -0.9634 | -0.3296 | -0.1541 | 0.0467 | -2.0413 |
| C3 |   | same pattern | -0.0146 | -0.1098 | -0.0152 | -0.0035 | -0.0005 | -0.7696 |
| C4 |   | -Jρ/ρ | 0.0008 | 0.0014 | 0.0011 | 0.0011 | 0.0007 | 0.0009 |
| C5 |   | same pattern | -0.0784 | -5.7191 | -0.1716 | -0.2075 | -0.0509 | -0.3307 |
| C6 |   | 2\*(t/e) - Jρ/ρ | -0.058 | 0.1141 | 0.046 | 0.023 | -0.011 | 0.3777 |
| C7 |   | -2\*e/(FRES\*λ) - Jρ/ρ | -0.0001 | -0.0005 | -0.0001 | -0 | -0 | -0.0004 |
| C8 |   | 1/C8 | 34.3833 | 34.3833 | 34.3833 | 34.3833 | 34.3833 | 34.3833 |

**Sheet: Covariance**

| Covariance matrix of C1 to C8 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| k = 1, in the units of sheet Coefficients. Used by sheet Uncertainty. |   |   |   |   |   |   |   |   |
|   | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
| C1 | 0.0156 | 0 | 0 | 0.0118 | -0 | -0 | -0.0125 | -0 |
| C2 | 0 | 0 | -0 | 0 | -0 | -0 | 0 | 0 |
| C3 | 0 | -0 | 0 | 0 | 0 | 0 | -0 | -0 |
| C4 | 0.0118 | 0 | 0 | 0.0092 | -0 | -0 | -0.0087 | -0 |
| C5 | -0 | -0 | 0 | -0 | 0 | 0 | -0 | 0 |
| C6 | -0 | -0 | 0 | -0 | 0 | 0 | 0 | 0 |
| C7 | -0.0125 | 0 | -0 | -0.0087 | -0 | 0 | 2.1773 | 0 |
| C8 | -0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 |
| From the joint least-squares fit to 85 bench runs (TN-2026-14, Appendix A). The fit itself was run outside this workbook; its residuals are reproduced on sheet Bench check. |   |   |   |   |   |   |   |   |

**Sheet: Data sheet limits**

| Where ±1.0 kg/m³, ±2.0 kg/m³ and ±5 % hold |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supports K-1 and K-4 in TN-2026-14. The signals a liquid would give are worked out first, then the uncertainty. Change the yellow cells to try another case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TEMP, °C | 60 | LINE\_P, bar g | 0 | e | 0.9981 | C1, at T, p | 10189.7 | U calibration, kg/m³ | 0.06 | and for η | 0.003 |   |   |   |   |
| Density<br>kg/m³ | Viscosity<br>mPa·s | FRES, 1st pass<br>Hz | FRES, 2nd pass<br>Hz | FRES<br>Hz | λ<br>kg/m³ | S<br>kg/m³ | BW<br>Hz | X<br>kg/m³ | U(ρ) from f, T, p, cal. | U(ρ) from BW | U(ρ)<br>kg/m³ | U(η)/η | ±1.0<br>kg/m³? | ±2.0<br>kg/m³? | ±5 % in<br>viscosity? |
| 650 | 0.5 | 1128.84 | 1128.84 | 1128.84 | 3.1463 | 7996.5 | 0.5866 | 4.1554 | 0.5096 | 0.0623 | 0.5134 | 0.0398 | yes | yes | yes |
| 650 | 5 | 1128.35 | 1128.36 | 1128.36 | 9.9516 | 8003.31 | 1.5471 | 10.9737 | 0.5096 | 0.1646 | 0.5355 | 0.0334 | yes | yes | yes |
| 650 | 50 | 1126.82 | 1126.84 | 1126.84 | 31.4909 | 8024.89 | 4.5712 | 32.5543 | 0.5096 | 0.4883 | 0.7058 | 0.0318 | yes | yes | yes |
| 650 | 80 | 1126.23 | 1126.25 | 1126.25 | 39.8435 | 8033.26 | 5.7374 | 40.923 | 0.5097 | 0.6138 | 0.7979 | 0.0318 | yes | yes | yes |
| 650 | 100 | 1125.9 | 1125.92 | 1125.92 | 44.5529 | 8037.98 | 6.3932 | 45.6415 | 0.5097 | 0.6846 | 0.8535 | 0.0319 | yes | yes | yes |
| 650 | 200 | 1124.6 | 1124.63 | 1124.63 | 63.0436 | 8056.5 | 8.9573 | 64.1677 | 0.5097 | 0.9625 | 1.0892 | 0.0321 | no | yes | yes |
| 650 | 500 | 1122.03 | 1122.07 | 1122.07 | 99.7945 | 8093.32 | 14.0012 | 100.989 | 0.5098 | 1.5148 | 1.5983 | 0.0328 | no | yes | yes |
| 870 | 0.5 | 1113.56 | 1113.56 | 1113.56 | 3.6649 | 8217.42 | 0.6354 | 4.6887 | 0.5248 | 0.0703 | 0.5295 | 0.0385 | yes | yes | yes |
| 870 | 5 | 1113.02 | 1113.02 | 1113.02 | 11.5922 | 8225.37 | 1.7092 | 12.6312 | 0.5248 | 0.1895 | 0.558 | 0.033 | yes | yes | yes |
| 870 | 50 | 1111.32 | 1111.33 | 1111.33 | 36.6858 | 8250.51 | 5.0879 | 37.7729 | 0.5249 | 0.5666 | 0.7724 | 0.0316 | yes | yes | yes |
| 870 | 80 | 1110.67 | 1110.67 | 1110.67 | 46.418 | 8260.26 | 6.39 | 47.5238 | 0.5249 | 0.7129 | 0.8853 | 0.0316 | yes | yes | yes |
| 870 | 100 | 1110.3 | 1110.3 | 1110.3 | 51.9055 | 8265.75 | 7.1222 | 53.0219 | 0.5249 | 0.7953 | 0.9529 | 0.0316 | no | yes | yes |
| 870 | 200 | 1108.86 | 1108.85 | 1108.85 | 73.4533 | 8287.34 | 9.983 | 74.611 | 0.525 | 1.1192 | 1.2362 | 0.0318 | no | yes | yes |
| 870 | 500 | 1106.01 | 1105.99 | 1105.99 | 116.29 | 8330.26 | 15.6042 | 117.53 | 0.5251 | 1.7629 | 1.8395 | 0.0324 | no | yes | yes |
| 1000 | 0.5 | 1104.82 | 1104.82 | 1104.82 | 3.9447 | 8347.94 | 0.6587 | 4.9771 | 0.5338 | 0.0747 | 0.539 | 0.038 | yes | yes | yes |
| 1000 | 5 | 1104.26 | 1104.26 | 1104.26 | 12.4774 | 8356.49 | 1.7874 | 13.5261 | 0.5338 | 0.2029 | 0.5711 | 0.0328 | yes | yes | yes |
| 1000 | 50 | 1102.48 | 1102.47 | 1102.47 | 39.4889 | 8383.56 | 5.3377 | 40.5895 | 0.5339 | 0.6088 | 0.8098 | 0.0315 | yes | yes | yes |
| 1000 | 80 | 1101.79 | 1101.78 | 1101.78 | 49.9656 | 8394.05 | 6.7055 | 51.0862 | 0.5339 | 0.7663 | 0.934 | 0.0315 | yes | yes | yes |
| 1000 | 100 | 1101.41 | 1101.39 | 1101.39 | 55.8731 | 8399.97 | 7.4744 | 57.005 | 0.5339 | 0.8551 | 1.0081 | 0.0315 | no | yes | yes |
| 1000 | 200 | 1099.9 | 1099.87 | 1099.87 | 79.071 | 8423.21 | 10.4784 | 80.2475 | 0.534 | 1.2037 | 1.3168 | 0.0317 | no | yes | yes |
| 1000 | 500 | 1096.92 | 1096.87 | 1096.87 | 125.193 | 8469.42 | 16.3775 | 126.458 | 0.5341 | 1.8969 | 1.9706 | 0.0323 | no | yes | yes |
| 1350 | 0.5 | 1082.28 | 1082.28 | 1082.28 | 4.6308 | 8699.28 | 0.7074 | 5.6858 | 0.558 | 0.0853 | 0.5645 | 0.037 | yes | yes | yes |
| 1350 | 5 | 1081.67 | 1081.66 | 1081.66 | 14.6481 | 8709.32 | 1.9526 | 15.7223 | 0.5581 | 0.2358 | 0.6058 | 0.0325 | yes | yes | yes |
| 1350 | 50 | 1079.73 | 1079.69 | 1079.69 | 46.3635 | 8741.09 | 5.867 | 47.4985 | 0.5581 | 0.7125 | 0.9051 | 0.0313 | yes | yes | yes |
| 1350 | 80 | 1078.98 | 1078.93 | 1078.93 | 58.6664 | 8753.42 | 7.3739 | 59.825 | 0.5582 | 0.8974 | 1.0568 | 0.0313 | no | yes | yes |
| 1350 | 100 | 1078.56 | 1078.5 | 1078.5 | 65.604 | 8760.37 | 8.2209 | 66.7759 | 0.5582 | 1.0016 | 1.1467 | 0.0314 | no | yes | yes |
| 1350 | 200 | 1076.91 | 1076.82 | 1076.82 | 92.8503 | 8787.67 | 11.5277 | 94.0744 | 0.5583 | 1.4111 | 1.5175 | 0.0315 | no | yes | yes |
| 1350 | 500 | 1073.66 | 1073.51 | 1073.51 | 147.035 | 8841.95 | 18.013 | 148.363 | 0.5584 | 2.2255 | 2.2944 | 0.032 | no | no | yes |
| 1650 | 0.5 | 1064.03 | 1064.02 | 1064.02 | 5.1633 | 9000.37 | 0.7374 | 6.2372 | 0.5788 | 0.0936 | 0.5863 | 0.0364 | yes | yes | yes |
| 1650 | 5 | 1063.38 | 1063.36 | 1063.36 | 16.3328 | 9011.56 | 2.0565 | 17.4281 | 0.5788 | 0.2614 | 0.6351 | 0.0323 | yes | yes | yes |
| 1650 | 50 | 1061.35 | 1061.28 | 1061.28 | 51.6995 | 9047 | 6.2012 | 52.8626 | 0.5789 | 0.7929 | 0.9818 | 0.0312 | yes | yes | yes |
| 1650 | 80 | 1060.56 | 1060.47 | 1060.47 | 65.4201 | 9060.74 | 7.796 | 66.6094 | 0.579 | 0.9991 | 1.1548 | 0.0312 | no | yes | yes |
| 1650 | 100 | 1060.12 | 1060.02 | 1060.02 | 73.1575 | 9068.49 | 8.6922 | 74.3617 | 0.579 | 1.1154 | 1.2567 | 0.0313 | no | yes | yes |
| 1650 | 200 | 1058.39 | 1058.25 | 1058.24 | 103.547 | 9098.94 | 12.1898 | 104.809 | 0.5791 | 1.5721 | 1.6754 | 0.0314 | no | yes | yes |
| 1650 | 500 | 1054.98 | 1054.74 | 1054.74 | 163.994 | 9159.5 | 19.0431 | 165.372 | 0.5793 | 2.4806 | 2.5473 | 0.0318 | no | no | yes |
| The ±1.0 column uses the status bit 4 test X ≤ 53 kg/m³. The bench has tested viscous liquids (above 5 mPa·s) only between 849 and 881 kg/m³; the other rows rely on λ depending on the product ρη, which the runs confirm within that range. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bench check**

| All 89 bench runs taken through the same equations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reference values are from ORM-26-07715, QA-2231 and the laboratory water table, interpolated to bath temperature. Runs in grey were not used for the coefficients. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Fluid | T<br>°C | p<br>bar g | FRES<br>Hz | BW<br>Hz | In fit? | Reference ρ<br>kg/m³ | Reference η<br>mPa·s | S<br>kg/m³ | e | λ<br>kg/m³ | ρ<br>kg/m³ | η<br>mPa·s | ρ error<br>kg/m³ | η error |
| R-401 | AIR | 20.04 | 0 | 1187.36 | 0.1584 | yes | 1.156 | 0.0181 | 7343.32 | 1 | 0.0259 | 1.1567 | 0.02 | 0.0007 | n/a |
| R-402 | AIR | 29.99 | 0 | 1185.07 | 0.1574 | yes | 1.118 | 0.0186 | 7343.29 | 0.9995 | 0.0197 | 1.1377 | 0.0118 | 0.0197 | n/a |
| R-403 | AIR | 40.02 | 0 | 1182.73 | 0.1588 | yes | 1.082 | 0.0191 | 7343.23 | 0.9991 | 0.0284 | 1.0658 | 0.026 | -0.0162 | n/a |
| R-404 | AIR | 50.04 | 0 | 1180.37 | 0.1577 | yes | 1.049 | 0.0195 | 7343.2 | 0.9986 | 0.0216 | 1.0401 | 0.0154 | -0.0089 | n/a |
| R-405 | AIR | 59.98 | 0 | 1177.99 | 0.1581 | yes | 1.021 | 0.02 | 7343.17 | 0.9981 | 0.0241 | 1.008 | 0.0198 | -0.013 | n/a |
| R-406 | AIR | 69.99 | 0 | 1175.57 | 0.1583 | yes | 0.991 | 0.0204 | 7343.17 | 0.9977 | 0.0254 | 1.0049 | 0.022 | 0.0139 | n/a |
| R-407 | AIR | 20.04 | 0 | 1187.36 | 0.1579 | yes | 1.16 | 0.0181 | 7343.29 | 1 | 0.0228 | 1.1351 | 0.0158 | -0.0249 | n/a |
| R-408 | AIR | 11.99 | 0 | 1189.19 | 0.1583 | yes | 1.192 | 0.0177 | 7343.38 | 1.0004 | 0.0252 | 1.2241 | 0.018 | 0.0321 | n/a |
| R-409 | AIR | 4.98 | 0 | 1190.77 | 0.1585 | yes | 1.222 | 0.0174 | 7343.35 | 1.0007 | 0.0264 | 1.1904 | 0.0203 | -0.0316 | n/a |
| R-410 | AIR | 20.03 | 0 | 1187.36 | 0.1585 | yes | 1.16 | 0.0181 | 7343.33 | 1 | 0.0265 | 1.1721 | 0.0206 | 0.0121 | n/a |
| R-411 | HEP | 20.03 | 0 | 1135.54 | 0.5517 | yes | 683.724 | 0.4094 | 8028.81 | 1 | 2.9035 | 683.766 | 0.4072 | 0.0424 | -0.0056 |
| R-412 | HEP | 19.97 | 0 | 1135.55 | 0.5549 | yes | 683.775 | 0.4097 | 8028.87 | 1 | 2.9261 | 683.804 | 0.4135 | 0.0293 | 0.0094 |
| R-413 | ETH | 20.02 | 0 | 1127.98 | 0.8818 | yes | 789.403 | 1.1947 | 8136.89 | 1 | 5.357 | 789.399 | 1.1926 | -0.0039 | -0.0018 |
| R-414 | ETH | 20 | 0 | 1127.98 | 0.8864 | yes | 789.42 | 1.1952 | 8136.9 | 1 | 5.3902 | 789.372 | 1.2075 | -0.0483 | 0.0103 |
| R-415 | TOL | 20.02 | 0 | 1122.74 | 0.6794 | yes | 866.861 | 0.5902 | 8212.98 | 1 | 3.9612 | 866.881 | 0.5911 | 0.0197 | 0.0014 |
| R-416 | TOL | 19.97 | 0 | 1122.75 | 0.6803 | yes | 866.908 | 0.5906 | 8213.01 | 1 | 3.9678 | 866.903 | 0.593 | -0.0051 | 0.0042 |
| R-417 | H2O | 20.03 | 0 | 1113.76 | 0.8751 | yes | 998.202 | 1.0009 | 8345.89 | 1 | 5.5407 | 998.211 | 0.9962 | 0.0092 | -0.0047 |
| R-418 | H2O | 20.04 | 0 | 1113.76 | 0.8786 | yes | 998.2 | 1.0006 | 8345.9 | 1 | 5.5669 | 998.197 | 1.0057 | -0.0028 | 0.0051 |
| R-419 | NAC | 20.03 | 0 | 1108.9 | 0.968 | yes | 1070.73 | 1.1909 | 8419.22 | 1 | 6.3282 | 1070.75 | 1.2062 | 0.0254 | 0.0128 |
| R-420 | NAC | 19.98 | 0 | 1108.91 | 0.9608 | yes | 1070.75 | 1.1923 | 8419.19 | 1 | 6.2734 | 1070.78 | 1.1854 | 0.0297 | -0.0058 |
| R-421 | CAC | 20.02 | 0 | 1101.8 | 1.2207 | yes | 1177.45 | 1.9596 | 8528.11 | 1 | 8.4205 | 1177.55 | 1.9296 | 0.0997 | -0.0153 |
| R-422 | CAC | 19.97 | 0 | 1105.23 | 1.2284 | no | 1177.47 | 1.9618 | 8475.47 | 1 | 8.3954 | 1124.94 | 2.014 | -52.5324 | 0.0266 |
| R-423 | CAC | 20.02 | 0 | 1101.8 | 1.2278 | yes | 1177.45 | 1.9596 | 8528.06 | 1 | 8.4754 | 1177.45 | 1.955 | -0.0016 | -0.0024 |
| R-424 | U28 | 19.98 | 0 | 1095.01 | 1.3475 | yes | 1282.61 | 2.2584 | 8634.29 | 1 | 9.591 | 1282.56 | 2.2841 | -0.0514 | 0.0114 |
| R-425 | U28 | 20.04 | 0 | 1095.01 | 1.3374 | yes | 1282.58 | 2.2553 | 8634.21 | 1 | 9.5113 | 1282.56 | 2.2463 | -0.0131 | -0.004 |
| R-426 | U32 | 20 | 0 | 1092.2 | 1.5491 | yes | 1325.35 | 3.0616 | 8678.83 | 1 | 11.2726 | 1325.42 | 3.0454 | 0.0733 | -0.0053 |
| R-427 | U32 | 20.01 | 0 | 1092.2 | 1.5602 | yes | 1325.34 | 3.0608 | 8678.8 | 1 | 11.3608 | 1325.3 | 3.0935 | -0.043 | 0.0107 |
| R-428 | PCE | 20.01 | 0 | 1074.22 | 0.9421 | yes | 1622.73 | 0.8892 | 8971.67 | 1 | 6.814 | 1622.72 | 0.8939 | -0.0097 | 0.0053 |
| R-429 | PCE | 19.99 | 0 | 1074.22 | 0.9312 | yes | 1622.77 | 0.8893 | 8971.68 | 1 | 6.7229 | 1622.82 | 0.8702 | 0.0523 | -0.0216 |
| R-430 | VS-3 | 19.99 | 0 | 1122.46 | 1.5181 | yes | 865.007 | 3.8383 | 8217.22 | 1 | 10.1047 | 864.976 | 3.8536 | -0.0315 | 0.004 |
| R-431 | VS-3 | 25.01 | 0 | 1121.63 | 1.4086 | yes | 861.593 | 3.299 | 8213.28 | 0.9998 | 9.3028 | 861.638 | 3.2765 | 0.0451 | -0.0068 |
| R-432 | VS-3 | 40.01 | 0 | 1119.1 | 1.1895 | yes | 851.393 | 2.2438 | 8202.02 | 0.9991 | 7.6989 | 851.388 | 2.2659 | -0.0054 | 0.0099 |
| R-433 | VS-3 | 25.01 | 0 | 1121.64 | 1.4162 | yes | 861.593 | 3.299 | 8213.25 | 0.9998 | 9.3584 | 861.553 | 3.3161 | -0.0397 | 0.0052 |
| R-434 | VS-6 | 20.01 | 0 | 1121.69 | 2.2329 | yes | 870.793 | 9.0178 | 8228.38 | 1 | 15.3702 | 870.872 | 8.8498 | 0.0794 | -0.0186 |
| R-435 | VS-6 | 25 | 0 | 1120.92 | 2.0448 | yes | 867.4 | 7.4197 | 8223.82 | 0.9998 | 13.9885 | 867.493 | 7.3536 | 0.093 | -0.0089 |
| R-436 | VS-6 | 40.01 | 0 | 1118.48 | 1.6126 | yes | 857.393 | 4.5026 | 8211.19 | 0.9991 | 10.8162 | 857.431 | 4.4384 | 0.0378 | -0.0143 |
| R-437 | VS-6 | 25.02 | 0 | 1120.91 | 2.0604 | yes | 867.386 | 7.4142 | 8223.8 | 0.9998 | 14.1029 | 867.358 | 7.4756 | -0.0281 | 0.0083 |
| R-438 | VS-20 | 20 | 0 | 1121.17 | 4.4667 | yes | 862.1 | 38.26 | 8236.02 | 1 | 31.8018 | 862.078 | 38.2544 | -0.0219 | -0.0001 |
| R-439 | VS-20 | 24.99 | 0 | 1120.57 | 3.9285 | yes | 858.906 | 29.1149 | 8228.93 | 0.9998 | 27.8319 | 858.76 | 29.3972 | -0.1458 | 0.0097 |
| R-440 | VS-20 | 40.01 | 0 | 1118.44 | 2.7829 | yes | 849.294 | 14.4577 | 8211.69 | 0.9991 | 19.4017 | 849.344 | 14.4166 | 0.0501 | -0.0028 |
| R-441 | VS-20 | 25 | 0 | 1120.57 | 3.9436 | yes | 858.9 | 29.0995 | 8228.95 | 0.9998 | 27.9429 | 858.661 | 29.6355 | -0.2391 | 0.0184 |
| R-442 | VS-60 | 20 | 0 | 1118.65 | 8.476 | yes | 869.4 | 142.495 | 8273.22 | 1 | 61.6738 | 869.414 | 142.338 | 0.0138 | -0.0011 |
| R-443 | VS-60 | 25 | 0 | 1118.42 | 7.1813 | yes | 866.2 | 101.519 | 8260.6 | 0.9998 | 52.0161 | 866.234 | 101.601 | 0.0339 | 0.0008 |
| R-444 | VS-60 | 40.01 | 0 | 1116.98 | 4.69 | yes | 856.794 | 42.6129 | 8233.23 | 0.9991 | 33.5249 | 856.741 | 42.617 | -0.0532 | 0.0001 |
| R-445 | VS-60 | 24.98 | 0 | 1118.43 | 7.0979 | yes | 866.213 | 101.651 | 8260.56 | 0.9998 | 51.3998 | 866.812 | 99.1419 | 0.5989 | -0.0247 |
| R-446 | VS-200 | 20.01 | 0 | 1114.08 | 16.0354 | yes | 880.994 | 512.678 | 8341.22 | 1 | 119.042 | 880.041 | 521.755 | -0.9528 | 0.0177 |
| R-447 | VS-200 | 25 | 0 | 1114.61 | 13.1477 | yes | 877.9 | 347.034 | 8317.21 | 0.9998 | 97.0698 | 877.782 | 347.981 | -0.1183 | 0.0027 |
| R-448 | VS-200 | 39.98 | 0 | 1114.49 | 8.0082 | yes | 868.612 | 127.832 | 8270.1 | 0.9991 | 58.3546 | 868.748 | 127.053 | 0.1359 | -0.0061 |
| R-449 | VS-200 | 24.99 | 0 | 1114.61 | 13.2125 | yes | 877.906 | 347.295 | 8317.22 | 0.9998 | 97.5531 | 877.301 | 351.648 | -0.6047 | 0.0125 |
| R-450 | H2O | 4.99 | 0 | 1116.81 | 1.0493 | yes | 999.968 | 1.5187 | 8348.26 | 1.0007 | 6.8344 | 999.988 | 1.5172 | 0.0204 | -0.001 |
| R-451 | H2O | 20 | 0 | 1113.77 | 0.8828 | yes | 998.208 | 1.0016 | 8345.88 | 1 | 5.5983 | 998.147 | 1.0171 | -0.0614 | 0.0155 |
| R-452 | H2O | 39.96 | 0 | 1109.83 | 0.7354 | yes | 992.234 | 0.6532 | 8339.77 | 0.9991 | 4.5015 | 992.214 | 0.6592 | -0.0201 | 0.0092 |
| R-453 | H2O | 60.01 | 0 | 1105.94 | 0.6363 | yes | 983.193 | 0.4659 | 8330.95 | 0.9981 | 3.7622 | 983.216 | 0.463 | 0.0234 | -0.0062 |
| R-454 | H2O | 39.97 | 0 | 1109.83 | 0.7298 | yes | 992.23 | 0.6531 | 8339.79 | 0.9991 | 4.4595 | 992.267 | 0.6469 | 0.0374 | -0.0094 |
| R-455 | H2O | 5.02 | 0 | 1116.8 | 1.0539 | yes | 999.968 | 1.5172 | 8348.24 | 1.0007 | 6.8688 | 999.933 | 1.5326 | -0.0353 | 0.0101 |
| R-456 | H2O | 20.01 | 0 | 1113.77 | 0.8695 | yes | 998.206 | 1.0013 | 8345.91 | 1 | 5.4987 | 998.274 | 0.9811 | 0.0675 | -0.0202 |
| R-457 | H2O | 20 | 10 | 1113.77 | 0.8766 | yes | 998.665 | 1.0016 | 8346.35 | 1 | 5.5523 | 998.664 | 0.9999 | -0.0007 | -0.0017 |

… (38 more rows and more columns in the original file)
