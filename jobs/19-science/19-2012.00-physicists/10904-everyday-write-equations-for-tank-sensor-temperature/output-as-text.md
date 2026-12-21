# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TN-26-14\_LT-40\_distance\_equations.docx

[Open the file](output/TN-26-14_LT-40_distance_equations.docx) · Word document, 264 KB

| **Note no.**     | TN-26-14                                 | **Job no.**  | RD-2631          |
|------------------|------------------------------------------|--------------|------------------|
| **Author**       | Luz Guzman                               | **Date**     | 25 November 2026 |
| **Distribution** | Carlos King, Hassan Porter, Heather Long | **Approved** |                  |

Table 1. Hassan’s results and the equations

#### 1 Purpose

This note turns the RD-2631 column tests into equations for correcting the LT-40 distance when the roof and the liquid are at different temperatures. Carlos King will code the equations in Table 4 into firmware 3.3 and test the code against section 6. Heather Long can take the rule in section 5.3 for the application guide.

#### 2 Symbols and sign conventions

Symbols follow EM-40 section 4 where it has them. All temperatures in the equations are in kelvin (°C + 273.15). The transducer reading *T*_(x) stands for the roof temperature.

An error is the computed distance minus the true distance. A positive error means the distance reads long, so the level reads low, because *L* = *H* − *D* (EM-40 equation 4.3, unchanged).

| **Symbol**                       | **Meaning**                                                                      | **Unit**       |
|----------------------------------|----------------------------------------------------------------------------------|----------------|
| *D*                              | True distance, transducer face to liquid surface                                 | m              |
| *D*₀, *D*_(R), *D*_(P), *D*_(RP) | Distance computed for the hardware options none, ‑R, ‑P and ‑RP                  | m              |
| *H*, *L*                         | Mounting height; liquid level above tank datum                                   | m              |
| *t*, *t*_(p)                     | Round-trip time to the surface; to the reference pin. Electronic delay removed   | s              |
| *r*                              | Time ratio, *t*/*t*_(p)                                                          | 1              |
| *d*                              | Distance from transducer face to reference pin, 0.600 nominal                    | m              |
| *z*                              | Depth below the transducer face                                                  | m              |
| *T*(*z*)                         | Air temperature at depth *z*                                                     | K              |
| *T*_(x), *T*_(L)                 | Temperature at the transducer face; of the liquid, from the product RTD          | K              |
| Δ*T*                             | Roof-to-liquid difference, *T*_(x) − *T*_(L). Positive when the roof is warmer   | K              |
| *T*_(m)                          | Mean of the two readings, (*T*_(x) + *T*_(L))/2                                  | K              |
| *T*_(p)                          | Air temperature at the depth of the pin, warm roof                               | K              |
| *c*                              | Speed of sound                                                                   | m s⁻¹          |
| *K*, *K*₀                        | Sound speed constant of the gas present; of dry air, 20.05                       | m s⁻¹ K^(−1/2) |
| *x*, *β*                         | CO₂ volume fraction; slowing of sound per unit CO₂ fraction, 0.31                | 1              |
| *δ*                              | Effective thickness of the cold layer under a cold roof, about 0.03              | m              |
| *ε*₀, *ε*_(P)                    | Temperature error of the stock distance; of the pin-scaled distance              | m              |
| *q*, *u*, *U*                    | Any one input; standard uncertainty; expanded uncertainty with coverage factor 2 | as quantity    |

Table 2. Error measured with each option, range over the runs of each series, mm

#### 3 Observations

Details are in notebook RD-2631, pages 1 to 3, and LT40_headspace_results.xlsx.

- **Uniform dry air (A-01 to A-07).** The stock distance is right to about 1 mm at every distance and temperature. The sound speed constant comes out at 20.054 with a scatter of 0.004.

- **Warm roof, dry air (B-01 to B-10; B-09 void, repeated as B-09R).** Once settled, the air temperature falls in a straight line from *T*_(x) at the transducer to *T*_(L) at the surface, within about 0.3 K. The stock distance reads long, in step with both *D* and Δ*T*. Pin scaling removes only about 15 % of the error at 4 m.

- **Cold roof, dry air (C-01 to C-06).** The air stirs itself. It sits midway between *T*_(x) and *T*_(L) everywhere except in a thin layer at each end. The stock distance reads short, by much the same amount per kelvin. Pin scaling leaves 1 to 3 mm short.

- **CO₂ added, uniform temperature (D-01 to D-05).** The stock distance reads long by 0.31 % for each 1 % of CO₂. Pin scaling removes this to within 1.5 mm.

- **Warm roof with 3 % CO₂ (E-01, E-02).** The two errors add. Pin scaling removes the gas part and leaves the temperature part.

#### 4 Mathematical description

##### 4.1 Assumptions

1.  The speed of sound depends only on the local temperature and the gas. Hassan saw no effect of pressure.

2.  The headspace has settled, and its temperature varies only with depth.

3.  The air is at *T*_(x) at the transducer face and at *T*_(L) at the liquid surface.

4.  With a warm roof the temperature profile is a straight line. With a cold roof the air is uniform at *T*_(m), with matching thin layers at the top and bottom.

5.  The gas has the same composition over the whole path.

##### 4.2 Travel time

The local speed of sound is EM-40 equation 4.1 applied at each depth. The echo time is the sum over the path, down and back:

|     | \$\$c(z) = K\sqrt{T(z)}\$\$                                                                                           | (1) |
|-----|-------------------------------------------------------------------------------------------------------------------|-----|
|     | \$\$t = \frac{2}{K}\int_{0}^{D}\frac{dz}{\sqrt{T(z)}},\quad t_{p} = \frac{2}{K}\int_{0}^{d}\frac{dz}{\sqrt{T(z)}}\$\$ | (2) |

Table 3. Contributions to the standard uncertainty of distance at 4.00 m, mm

##### 4.3 Roof warmer than the liquid

The straight-line profile is

|     | \$\$T(z) = T_{x} - \Delta T\,\frac{z}{D}\$\$ | (3) |
|-----|------------------------------------------|-----|

Table 4. Distance equation for each option. *r* = *t*/*t*_(p), temperatures in kelvin

Put into (2), it gives exact results with no series or approximation:

|     | \$\$t = \frac{4D}{K\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)}\$\$                                                 | (4) |
|-----|----------------------------------------------------------------------------------------------------------------|-----|
|     | \$\$t_{p} = \frac{4d}{K\left( \sqrt{T_{x}} + \sqrt{T_{p}} \right)},\quad T_{p} = T_{x} - \Delta T\,\frac{d}{D}\$\$ | (5) |

Table 5. Error that remains, and expanded uncertainty at about 4 m (coverage factor 2)

In dry air (*K* = *K*₀) the stock distance (EM-40 equation 4.2) and the pin-scaled distance (*dt*/*t*_(p)) are then in error by

|     | \$\$\varepsilon_{0} = D\,\frac{\sqrt{T_{x}} - \sqrt{T_{L}}}{\sqrt{T_{x}} + \sqrt{T_{L}}} \approx \frac{D\,\Delta T}{4T_{m}}\$\$       | (6) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------|-----|
|     | \$\$\varepsilon_{P} = D\,\frac{\sqrt{T_{p}} - \sqrt{T_{L}}}{\sqrt{T_{x}} + \sqrt{T_{L}}} \approx \frac{(D - d)\,\Delta T}{4T_{m}}\$\$ | (7) |

Table 6. Inputs and intermediate values

The stock error starts from zero at the transducer, and the pin error starts from zero at the pin, as Hassan found. The pin samples only the warmest 0.6 m of air, so pin scaling removes just the fraction *d*/*D* of the error: 15 % at 4 m and 7 % at 9 m.

##### 4.4 Roof colder than the liquid

The cold layer at the top and the matching warm layer at the surface cancel over the full path. The pin path crosses only the top layer, so its time keeps a small extra term:

|     | \$\$t \approx \frac{2D}{K\sqrt{T_{m}}}\$\$                                                             | (8) |
|-----|----------------------------------------------------------------------------------------------------|-----|
|     | \$\$t_{p} \approx \frac{2d}{K\sqrt{T_{m}}}\left( 1 + \frac{\delta\,|\Delta T|}{4d\, T_{m}} \right)\$\$ | (9) |

Table 7. Distances, m. The error against the float gauge, mm, is in parentheses

Here *δ* is defined so that the missing heat in the top layer, the integral of *T*_(m) − *T*(*z*), equals *δ*\|Δ*T*\|/2. The six pin times give *δ* = 0.03 m, and the top two string sensors give about 0.04 m. The dry-air errors are

|     | \$\$\varepsilon_{0} = D\left( \sqrt{\frac{T_{x}}{T_{m}}} - 1 \right) \approx \frac{D\,\Delta T}{4T_{m}}\$\$ | (10) |
|-----|---------------------------------------------------------------------------------------------------------|------|
|     | \$\$\varepsilon_{P} \approx - \frac{D\,\delta\,|\Delta T|}{4d\, T_{m}}\$\$                                  | (11) |

Equations (6) and (10) have the same approximate form. To first order the travel time depends only on the mean air temperature along the path, and a straight line and a stirred column have the same mean, *T*_(m). That is why Hassan found the same size of error from two very different profiles. The value per kelvin is slightly larger in series C only because *T*_(m) was lower.

##### 4.5 Gas other than dry air

Series D gives the sound speed constant with CO₂ present, and (13) combines it with a temperature error *ε*₀:

|     | \$\$K = \frac{K_{0}}{1 + \beta x},\quad\beta = 0.31\  \pm \ 0.01\$\$                          | (12) |
|-----|-------------------------------------------------------------------------------------------|------|
|     | \$\$D_{0} - D = (D + \varepsilon_{0})(1 + \beta x) - D \approx \varepsilon_{0} + \beta xD\$\$ | (13) |

*K* cancels in the ratio *t*/*t*_(p), so any method that uses the pin is free of this error, whatever the gas, as long as assumption 5 holds.

##### 4.6 Distance from each set of hardware

**None.** With *T*_(x) alone there is nothing to correct with. The stock equation stays:

|     | \$\$D_{0} = \frac{1}{2}K_{0}\sqrt{T_{x}}\, t\$\$ | (14) |
|-----|----------------------------------------------|------|

**‑R.** Solving (4) for distance with *K* = *K*₀ gives

|     | \$\$D_{R} = \frac{1}{4}K_{0}\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)\, t\$\$ | (15) |
|-----|----------------------------------------------------------------------------|------|

This is exact for a warm roof. For a cold roof it differs from (8) by only 0.3 mm at 4 m and 14 K, so one equation serves both signs of Δ*T*.

**‑P.** Pin scaling is the best use of the pin by itself:

|     | \$\$D_{P} = d\,\frac{t}{t_{p}}\$\$ | (16) |
|-----|--------------------------------|------|

Without *T*_(L) the firmware cannot tell a warm roof from a cold one, or either from a change of gas, so error (7) or (11) remains. The pin time could in principle be turned into a temperature gradient and extended to the surface. This should not be used: at 4 m its uncertainty is about ± 60 mm, and it misses by 264 mm on C-04 and 218 mm on E-02.

**‑RP, roof warmer.** Dividing (4) by (5) removes *K*:

|     | \$\$r = \frac{t}{t_{p}} = \frac{D\left( \sqrt{T_{x}} + \sqrt{T_{p}} \right)}{d\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)}\$\$ | (17) |
|-----|---------------------------------------------------------------------------------------------------------------------------|------|

*T*_(p) itself depends on *D*. Isolating √*T*_(p) and squaring cancels the terms in *D*². What is left is linear in *D*, so no iteration is needed:

|     | \$\$D_{RP} = \frac{d\, r^{2}\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)}{2r\sqrt{T_{x}} - \sqrt{T_{x}} + \sqrt{T_{L}}}\quad\left( T_{x} > T_{L} \right)\$\$ | (18) |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------|------|

**‑RP, roof colder or equal.** The air is uniform apart from the thin layers, so pin scaling is already right to within (11):

|     | \$\$D_{RP} = d\, r\quad\left( T_{x} \leq T_{L} \right)\$\$ | (19) |
|-----|--------------------------------------------------------|------|

The switch is essential. Equation (18) used with a cold roof would read 39 mm long on C-04. The two equations give the same value at *T*_(x) = *T*_(L), so the reading does not jump at the changeover and no dead band is needed.

##### 4.7 Agreement with the tests

Table 1 sets Hassan’s results beside the equations evaluated at the measured *T*_(x), *T*_(L) and *D* of the same runs, and summarized in the same way. All agree within his limits where he gave them. Run by run, the stock error follows the equations within 1.2 mm in series B and C and within 1.5 mm in series E. Figure 1 shows the same for the runs at 4 m.

| **Quantity**                                         | **Measured**     | **From equations**  | **Equation** |
|------------------------------------------------------|------------------|---------------------|--------------|
| Warm roof, stock error at 4.00 m                     | 3.30 ± 0.05 mm/K | 3.29 mm/K           | \(6\)        |
| Warm roof, stock error at 4.00 m, 30 K (B-06)        | 98 mm            | 98 mm               | \(6\)        |
| Roof 24 K warmer, stock error                        | 19.9 ± 0.2 mm/m  | 19.8 mm/m           | \(6\)        |
| Warm roof, pin-scaled error at 4.00 m                | 2.82 ± 0.05 mm/K | 2.81 mm/K           | \(7\)        |
| Share of error removed by pin at 4.00 m              | about 15 %       | 15 %                | \(7\)        |
| Roof 24 K warmer, pin-scaled error, counted from pin | about 20 mm/m    | 20 mm/m             | \(7\)        |
| Cold roof, stock error at 4.00 m                     | 3.5 ± 0.1 mm/K   | 3.52 mm/K           | \(10\)       |
| Cold roof, pin-scaled error, all six runs            | 1 to 3 mm short  | 0.6 to 2.4 mm short | \(11\)       |
| Warm roof and CO₂, stock error (E-01, E-02)          | 89 mm, 117 mm    | 88 mm, 119 mm       | \(13\)       |
| Warm roof and CO₂, pin-scaled error (E-01, E-02)     | 43 mm, 68 mm     | 42 mm, 69 mm        | \(7\)        |

The values of *β* and *δ* come from these tests, so the CO₂ coefficient of series D is an input to the equations, not a check on them. Equation (11) says the cold-roof pin error should grow with distance. The measured 1 to 3 mm is too close to the timing noise (1 µs in *t*_(p) is 1.2 mm at 4 m) to show whether it does.

Table 2 gives the error left when the option equations are applied to the measured times. This includes the 1 mm uncertainty of the float gauge.

| **Series**                 | **None**        | **‑R**         | **‑P**         | **‑RP**      |
|----------------------------|-----------------|----------------|----------------|--------------|
| A Uniform dry air          | −1.2 to 0.0     | −0.9 to +0.4   | −1.0 to +0.3   | −1.0 to +0.3 |
| B Warm roof                | +17.0 to +97.8  | −1.1 to +1.1   | +8.2 to +83.6  | −1.4 to +1.1 |
| C Cold roof                | −49.5 to −12.7  | −0.9 to +0.1   | −2.5 to −1.3   | −2.5 to −1.3 |
| D CO₂, uniform temperature | +12.9 to +61.3  | +12.9 to +62.7 | −0.5 to +1.4   | −0.5 to +1.4 |
| E Warm roof and CO₂        | +88.6 to +117.1 | +35.7 to +38.3 | +43.2 to +67.6 | −1.1 to +0.7 |

(picture: Two charts. Left: measured air temperatures against depth for runs B-05, B-02, C-02 and C-04 with the assumed profiles drawn through them. Right: distance error at 4 m against roof-to-liquid difference for the stock, pin-scaled and -RP distances, with lines from the equations.)

Figure 1. Points are measured; lines are the equations. (a) Straight line (3) for series B; uniform air at *T*_(m) with thin end layers for series C. (b) Stock and pin-scaled errors from (6), (7), (10) and (11), drawn for a liquid at 18.4 °C. Triangles are the error left after the ‑RP equations.

##### 4.8 Uncertainty

The inputs in EM-40 section 4.4 are independent, so their contributions combine as

|     | \$\$u^{2}(D) = \sum_{q}^{}{\left( \frac{\partial D}{\partial q} \right)^{2}u^{2}(q)},\quad U = 2u(D)\$\$ | (20) |
|-----|------------------------------------------------------------------------------------------------------|------|

| **Input**                                      | **None** | **‑R**  | **‑P**  | **‑RP** |
|------------------------------------------------|----------|---------|---------|---------|
| *T*_(x), 0.3 K                                 | 1.9      | 1.0     | –       | 0.8     |
| *T*_(L), 0.3 K                                 | –        | 1.0     | –       | 0.9     |
| *t*, 1.0 µs                                    | 0.2      | 0.2     | 0.2     | 0.2     |
| *t*_(p), 1.0 µs                                | –        | –       | 1.2     | 1.2     |
| *d*, 0.5 mm                                    | –        | –       | 3.4     | 3.3     |
| *K*₀, 0.01 (dry air)                           | 2.0      | 2.0     | –       | –       |
| Combined, *u*                                  | 2.8      | 2.4     | 3.6     | 3.7     |
| **Expanded,** *U***, roof 25 K warmer (B-05)** | **5.6**  | **4.9** | **7.2** | **7.5** |
| **Expanded,** *U***, roof 14 K colder (C-04)** | **5.8**  | **5.0** | **7.0** | **7.0** |

Contributions are for B-05. The pin position dominates both pin options. Measuring each pin to 0.2 mm, as was done on the bench, would bring the ‑RP figure down from 7.5 to 4.3 mm. These figures cover the inputs only. They do not include the errors in Table 5, or gas other than dry air for none and ‑R.

#### 5 Conclusions

##### 5.1 Equations for firmware 3.3

| **Option** | **Roof condition**                 | **Distance**                                                                                                          | **Equation** |
|------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------|--------------|
| None       | Any                                | \$\$D_{0} = \frac{1}{2}K_{0}\sqrt{T_{x}}\, t\$\$                                                                          | \(14\)       |
| ‑R         | Any                                | \$\$D_{R} = \frac{1}{4}K_{0}\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)\, t\$\$                                            | \(15\)       |
| ‑P         | Any                                | \$\$D_{P} = d\, r\$\$                                                                                                     | \(16\)       |
| ‑RP        | Warmer, *T*_(x) \> *T*_(L)         | \$\$D_{RP} = \frac{d\, r^{2}\left( \sqrt{T_{x}} + \sqrt{T_{L}} \right)}{2r\sqrt{T_{x}} - \sqrt{T_{x}} + \sqrt{T_{L}}}\$\$ | \(18\)       |
|            | Colder or equal, *T*_(x) ≤ *T*_(L) | \$\$D_{RP} = d\, r\$\$                                                                                                    | \(19\)       |

The same equations as single-precision code, with temperatures in kelvin and times in seconds:

> float a = sqrtf(Tx), b = sqrtf(TL), r = t / tp;
>
> D_none = 0.5f \* K0 \* a \* t;
>
> D_R = 0.25f \* K0 \* (a + b) \* t;
>
> D_P = d \* r;
>
> D_RP = (Tx \> TL) ? d\*r\*r\*(a + b) / (2.0f\*r\*a - a + b) : d\*r;

*K*₀ stays at 20.05. The denominator of (18) is always positive, because *r* \> 1.

##### 5.2 What remains, range and uncertainty

| **Option** | **Roof warmer**                                         | **Roof colder**                                      | **Each 1 % CO₂**                    | ***U* at 4 m** |
|------------|---------------------------------------------------------|------------------------------------------------------|-------------------------------------|----------------|
| None       | Long by *D*Δ*T*/(4*T*_(m)): 3.3 mm per K at 4 m         | Short by *D*\|Δ*T*\|/(4*T*_(m)): 3.5 mm per K at 4 m | Long by 0.31 % of *D*: 12 mm at 4 m | ± 5.8 mm       |
| ‑R         | Within 1.1 mm in the tests                              | Within 0.9 mm in the tests                           | Long by 0.31 % of *D*: 12 mm at 4 m | ± 5.0 mm       |
| ‑P         | Long by (*D* − *d*)Δ*T*/(4*T*_(m)): 2.8 mm per K at 4 m | Short by 1 to 3 mm                                   | Removed                             | ± 7.2 mm       |
| ‑RP        | Within 1.4 mm in the tests                              | Short by 1 to 3 mm                                   | Removed                             | ± 7.5 mm       |

- **Range tested.** *D* from 1.0 to 4.6 m with the roof up to 30 K warmer, and from 2.0 to 4.6 m with the roof up to 14 K colder. Dry air throughout, with CO₂ up to 5 % at uniform temperature and 3 % under a warm roof. CO₂ under a cold roof was not tested.

- **Beyond the range.** The equations can run over the full product range, to 9 m. Past 4.6 m, or outside −14 to +30 K, their accuracy is calculated, not shown by test. As a share of distance *U* stays nearly constant: 0.15 % for none, 0.13 % for ‑R, 0.18 % for ‑P and 0.19 % for ‑RP. The cold-roof pin error (11) grows to about 6 mm at 9 m and 14 K.

- **Choosing an option.** The published specification allows ± 10 mm at 4 m, and the stock temperature error alone reaches that at about 3 K. With a settled headspace, ‑R meets it in dry air, and ‑RP meets it in dry air or with CO₂ evenly mixed in. The pin alone does not meet it with a warm roof.

Three conditions were not tested and limit what can be promised in the field:

- **Headspace not settled.** The column took 5 to 6 hours to settle under a warm roof, and half an hour under a cold one. If the roof has warmed but the air has not, (15) reads long by up to *D*Δ*T*/(4*T*_(m)) and (18) reads short by up to (*D* − *d*)Δ*T*/(4*T*_(m)), about 3 mm per kelvin at 4 m either way. An outdoor tank should be followed through a sunny day before corrected accuracy is published.

- **Water vapor.** Humid air carries sound faster, so none and ‑R read short. From standard air properties, saturated air gives about 0.4 % of distance at 20 °C and 0.7 % at 30 °C, or 15 and 27 mm at 4 m. The pin options cancel this if the vapor is evenly mixed.

- **Layered gas or layered liquid.** Gas that is not evenly mixed breaks assumption 5 and affects every option. If the liquid surface and the product RTD differ, ‑R and ‑RP are out by about 3 mm per kelvin at 4 m.

##### 5.3 Rule for the application guide

| **A stock LT-40 is off by 1 % of the distance for every 12 °C (22 °F) between roof and liquid.** With a warm roof the distance reads long and the level reads low. With a cold roof the distance reads short and the level reads high. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Example: at 4 m with the roof 24 °C warmer, the rule gives 2 % of 4 m, so the level reads 80 mm low. The rule is (6) and (10) with *T*_(m) set to 300 K. It is within 4 mm of all 16 runs in series B and C. The instrument’s own ± 6 mm at 4 m comes on top. It holds for the tested range above, in dry air with the headspace settled. Near −20 °C the error is closer to 1 % for every 10 °C.

#### 6 Check values

Computed from the workbook times with *K*₀ = 20.05 and *d* = 0.6000 m. Single-precision arithmetic, as in the LT-40, changes no distance by more than 0.001 mm.

| **Run** | ***T*_(x) (K)** | ***T*_(L) (K)** | ***t* (ms)** | ***t*_(p) (ms)** | **√*T*_(x)** | **√*T*_(L)** | ***r***  |
|---------|-----------------|-----------------|--------------|------------------|--------------|--------------|----------|
| B-05    | 316.45          | 291.75          | 22.8834      | 3.3740           | 17.78904     | 17.08069     | 6.782276 |
| C-04    | 277.45          | 291.25          | 23.6581      | 3.5509           | 16.65683     | 17.06605     | 6.662564 |
| E-02    | 316.15          | 291.65          | 23.0915      | 3.4070           | 17.78061     | 17.07776     | 6.777664 |

| **Run** | **Gauge** | **None** (14)   | **‑R** (15)    | **‑P** (16)    | **‑RP**       |
|---------|-----------|-----------------|----------------|----------------|---------------|
| B-05    | 3.999     | 4.0809 (+81.9)  | 3.9997 (+0.7)  | 4.0694 (+70.4) | 4.0001 (+1.1) |
| C-04    | 4.000     | 3.9505 (−49.5)  | 3.9991 (−0.9)  | 3.9975 (−2.5)  | 3.9975 (−2.5) |
| E-02    | 3.999     | 4.1161 (+117.1) | 4.0347 (+35.7) | 4.0666 (+67.6) | 3.9979 (−1.1) |

For ‑RP, B-05 and E-02 use (18) and C-04 uses (19). The 36 mm left by ‑R on E-02 is the CO₂ error, which ‑R cannot see.

#### Revision history

| **Rev** | **Date**         | **Change**  | **By**     |
|---------|------------------|-------------|------------|
| A       | 25 November 2026 | First issue | Luz Guzman |
