# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ODD-417-02\_RevA\_AP-417\_launch\_optics.docx

[Open the file](output/ODD-417-02_RevA_AP-417_launch_optics.docx) · Word document, 1,010 KB

Optical Design Description

| Document no.                  | ODD-417-02                               |
|-------------------------------|------------------------------------------|
| Revision                      | A                                        |
| Issue date                    |                                          |
| Assembly drawing and rev      | 417-2100 Rev C (optical layout: sheet 2) |
| Requirements document and rev | LRS-417 Rev 2, 24 August 2026            |

Table 1. Reference documents and source codes

| **Role**            | **Name**   | **Signature** | **Date** |
|---------------------|------------|---------------|----------|
| Author              |            |               |          |
| Optical engineering | G. Herrera |               |          |
| Systems engineering | W. Adams   |               |          |
| Quality             | E. Munoz   |               |          |

Table 2. Requirements, all from \[LRS\]

| **Rev** | **Date** | **Change**                                                                                   |
|---------|----------|----------------------------------------------------------------------------------------------|
| A       |          | First issue. Describes 417-2100 Rev C as accepted for pilot build at CDR-417. Closes CDR-06. |

Table 3. Parameters that define the design

#### 1. Purpose and scope

The AP-417 measures ammonia slip across a flue duct by tunable diode laser absorption. The laser is in the analyzer shelter. Single-mode fibre, up to 100 m long, carries the light to the pitch head, which bolts to a flange on the duct wall. The launch optics in the pitch head turn the fibre output into a beam of set divergence and send it through a window and across 2 to 8 m of duct to the catch head \[LRS\].

This document describes the launch optics at 417-2100 Rev C. It records what the design is, why it is that way, how it performs, and what to recheck when something changes. Rev A and Rev B are superseded and no unit of either will ship \[CDR\]. They appear only in Sections 4 and 6.

It does not cover the laser module, fibre run, duct flange adjuster, purge system or catch head. The catch head is in ODD-417-03.

**How figures are labelled.** Required values come from LRS-417. Calculated values come from a model or formula. Measured values come from test record TR-417-06. Tables keep the three in separate columns. A source code in square brackets follows each figure or paragraph, using the codes in Table 1. The code ODD means the figure was calculated or reduced from raw data for this document, by the methods in Sections 5 and 7.1. Divergence is always the 1/e² full angle.

| **Code** | **Document**                                                                              | **Used for**                                 |
|----------|-------------------------------------------------------------------------------------------|----------------------------------------------|
| LRS      | LRS-417 Rev 2, pitch head launch optics requirements, 24 Aug 2026                         | Requirements LR-01 to LR-13                  |
| DWG      | 417-2100 sheet 2 Rev C, optical layout, 22 Oct 2026                                       | Layout, dimensions, part numbers             |
| ZMX      | PHL_RevC prescription, 20 Oct 2026 (Appendix A)                                           | Optical model and calculated beam            |
| MC       | 417_MC_fixed_vs_comp.csv, 20 Oct 2026                                                     | Tolerance Monte Carlo, 2 cases of 500 trials |
| TR       | TR-417-06, EDU test data, last entry 4 Nov 2026. Sheet named after the code               | All measured values                          |
| LOG      | Launch optics working log, 11 Aug to 12 Nov 2026. Entry date after the code. Uncontrolled | Trades, part choices, causes, costs          |
| CDR      | CDR-417 minutes, 5 Nov 2026, action status at 6 Nov                                       | Acceptance, deviation, open actions          |
| ODD      | This document                                                                             | Calculations and data reduction done here    |
| \-       | SRS-417 Rev 3; IEC 60825-1; DOC-0044; DW-0288                                             | Cited through LRS and CDR                    |

Table 4. Parts and cost at 50 pcs. Costs from \[LOG 4-Nov\], balloons from \[DWG\]

#### 2. Design objectives

Table 2 lists the requirements. “Verify” is the method LRS-417 calls for.

| **ID** | **Parameter**                                | **Required**                                                                                            | **Verify** |
|--------|----------------------------------------------|---------------------------------------------------------------------------------------------------------|------------|
| LR-01  | Wavelength and input                         | 1512.2 ± 1.0 nm, SMF-28 type fibre, FC/APC                                                              | Design     |
| LR-02  | Divergence                                   | 6.0 ± 0.6 mrad over operating temperature                                                               | Test       |
| LR-03  | Boresight to flange normal                   | ≤ 0.5 mrad as built at 22 °C; change from 22 °C ≤ 0.5 mrad over operating temperature; total ≤ 1.0 mrad | Test       |
| LR-04  | Collected fraction, 25 mm aperture, 8 m path | \(a\) ≥ 0.15 of exit power at 2.0 mrad pointing error; (b) signal loss from 0 to 2.0 mrad ≤ 55%         | Test       |
| LR-05  | Throughput, connector input to exit          | ≥ 90%                                                                                                   | Test       |
| LR-06  | Exit power at maximum drive                  | ≤ 9.0 mW (Class 1 limit is 10 mW)                                                                       | Test       |
| LR-07  | Transmission ripple                          | ≤ 5.0 × 10⁻⁴ peak to peak over a 40 GHz scan centred on 1512.2 nm                                       | Test       |
| LR-08  | Clear apertures                              | ≥ 2.0 × local 1/e² beam diameter, every surface                                                         | Analysis   |
| LR-09  | Temperature                                  | Operating −20 to +60 °C. Storage −40 to +70 °C, boresight change after soak ≤ 0.2 mrad                  | Test       |
| LR-10  | Window pressure                              | Hold 35 kPa differential. Proof 70 kPa for 10 min, no leak                                              | Test       |
| LR-11  | Envelope                                     | Ø50 × 95 mm from flange face                                                                            | Inspection |
| LR-12  | Parts cost                                   | ≤ \$310 at 50 pcs, optical and optomechanical parts, barrel excluded                                    | Analysis   |
| LR-13  | Adjustment                                   | No optical adjustment accessible to the customer. All settings made and locked at assembly              | Inspection |

Table 5. Settings made and locked at assembly

Four of these drove the design.

- **LR-04, through LR-02.** The duct flange moves as the duct warms, so the beam must tolerate being mispointed by 2.0 mrad. This set the divergence, and everything else follows from it. Pointing, not wavefront, limits this system.

- **LR-03.** The head gets 1.0 mrad of the 2.0 mrad pointing budget and the duct flange gets the other 1.0 mrad. Contributions add directly \[LRS\]. This drove the adhesive-free lens mount and the bench-set fibre position.

- **LR-07.** Reflections between parallel faces add a ripple that looks like ammonia on the scan. This drove the wedged and tilted window.

- **LR-13.** Customers had to realign the earlier AP-310 at each season change \[LOG 11-Aug\]. Adjustment therefore happens once, on the bench, and is then locked.

#### 3. Design as released

**Light path.** Figure 1 shows the layout. The numbers in brackets are the balloon numbers on the drawing. Table 3 gives the defining parameters and Table 4 the parts.

1.  Light enters at the FC/APC receptacle (1) and passes into a fibre stub (3) with an 8° polished face. The angled face stops reflection back to the laser. Light leaves the stub 3.6° off the fibre axis, so the ferrule bore is machined at 3.6° to send the beam through the centre of the lens \[LOG 2-Sep\].

2.  The fibre tip sits 7.752 mm from the plano face of the asphere (4). That is 0.355 mm inside the back focus, so the lens does not collimate. The beam leaves the lens at 2.06 mm diameter, diverging at 6.0 mrad \[ZMX\].

3.  The lens is held against a hard shoulder by a wave spring and threaded ring, with no adhesive \[LOG 9-Oct\].

4.  The window (5) seals the head from the duct. It has a 30 arcmin wedge, so its two faces cannot act as an etalon, and its seat is tilted 6°, so the reflection from its faces misses the lens.

5.  The wedge and tilt together bend the beam by 3.92 mrad \[ZMX\]. The barrel (6) is bored at 0.225° (3.93 mrad) to the flange normal to cancel that. A dowel pin fixes the rotation of the window, so the thick edge of the wedge always faces the correct way \[LOG 14-Oct\].

6.  The ferrule holder and lock ring (2) set the focus and the lateral position of the fibre on the bench. They are then locked.

(picture: Section through the Rev C launch optics: receptacle, ferrule holder with lock ring, fibre stub, asphere in spring cell, tilted wedged window and barrel, 98 mm overall)

Figure 1. Optical layout, Rev C, from 417-2100 sheet 2 \[DWG\]. Schematic, not to scale.

| **Parameter**                                               | **Value**                                     | **Tolerance**                      | **Source**         |
|-------------------------------------------------------------|-----------------------------------------------|------------------------------------|--------------------|
| Design wavelength                                           | 1512.2 nm                                     | ± 1.0 nm (required)                | LRS                |
| Fibre mode field diameter at 1512 nm                        | 10.2 µm                                       | ± 0.4 µm (analysis)                | ZMX; LOG 30-Sep    |
| Fibre face angle; beam exit angle and ferrule bore          | 8°; 3.6°                                      | Not stated                         | DWG; LOG 2-Sep     |
| Gap, fibre tip to lens plano face                           | 7.752 mm nominal                              | Set on each unit (Table 5)         | DWG; ZMX           |
| Lens focal length **at 1512.2 nm**                          | 11.289 mm                                     | ± 1% (analysis, supplier’s best)   | ZMX; LOG 30-Sep    |
| Lens catalogue focal length, 633 nm. **Not for design use** | 11.00 mm                                      | \-                                 | LOG 19-Aug, 23-Sep |
| Lens back focus at 1512.2 nm, plano face to focus           | 8.106 mm                                      | Follows focal length and thickness | ZMX                |
| Lens glass and index at 1512.2 nm                           | D-ZK3, 1.57100, melt sheet LK-2231            | Not stated                         | ZMX                |
| Lens convex radius; conic                                   | 6.446 mm; −0.5466                             | Not stated                         | ZMX                |
| Lens centre thickness                                       | 5.00 mm                                       | ± 0.05 mm (analysis)               | ZMX; LOG 30-Sep    |
| Lens clear aperture                                         | Ø5.5 mm                                       | Not stated                         | ZMX; LOG 19-Aug    |
| Lens coating, both faces                                    | AR, R \< 0.25% per surface, 1490 to 1580 nm   | Maximum                            | ZMX                |
| Air gap, lens vertex to window                              | 21.50 mm                                      | Not stated                         | DWG; ZMX           |
| Window                                                      | Fused silica, 6.35 mm thick, Ø22 mm clear     | Not stated                         | ZMX                |
| Window wedge                                                | 30 arcmin                                     | ± 3 arcmin (analysis)              | DWG; MC            |
| Window seat tilt                                            | 6°                                            | Not stated                         | DWG                |
| Window coating, both faces                                  | AR, R \< 0.25% per surface, 1512 nm, 0 to 10° | Maximum                            | ZMX                |
| Barrel bore to flange normal                                | 0.225°                                        | Not stated                         | DWG                |
| Window to flange face                                       | 5.50 mm                                       | Not stated                         | DWG                |
| Overall length from flange face                             | 98 mm                                         | LR-11 deviation DW-0288            | DWG; CDR           |

Table 6. Divergence trade, all calculated \[LOG 14-Aug\]

“Analysis” marks a spread assumed in the tolerance study, not a drawing limit. “Not stated” means sheet 2 and the prescription give none. The part drawings govern.

| **Balloon** | **Item**                                    | **Part number**    | **Cost (US\$)**   |
|-------------|---------------------------------------------|--------------------|-------------------|
| 4           | Asphere, plano-convex, molded               | Lenwick LGT-1100-C | 78.00             |
| 5           | Window, wedged, AR both sides               | 417-2107-02        | 94.50             |
| 3           | Fibre stub, FC/APC, 8°                      | 417-2110-01        | 46.00             |
| 2           | Ferrule holder and lock ring                | 417-2112-01        | 31.20             |
| 4           | Lens cell, wave spring, ring                | 417-2114-01        | 12.80             |
| 1           | FC/APC receptacle                           | 417-2116-01        | 18.40             |
| \-          | O-rings, dowel, hardware                    | Kit                | 6.10              |
|             | **Total** \[ODD\]. Required ≤ \$310 (LR-12) |                    | **287.00**        |
| 6           | Barrel, aluminium 6061                      | 417-2101           | Excluded by LR-12 |

Table 7. Concepts considered \[LOG 11-Aug, 14-Aug, 26-Aug\]

**Set at assembly.** Two settings are made on each head at 22 °C, watching the beam on the far-field camera (f = 500 mm, asset 2290 \[TR Index\]). It takes about 40 minutes per head once the camera is warm \[LOG 30-Oct\].

| **Setting**                     | **Target and limit**                                          | **How it responds**                                                      | **Source**         |
|---------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------|--------------------|
| Focus (fibre gap)               | Divergence 6.0 ± 0.12 mrad on the bench. Nominal gap 7.752 mm | 16.5 mrad per mm. A larger gap gives a **narrower** beam                 | LOG 14-Oct, 19-Aug |
| Fibre lateral position, X and Y | Boresight ≤ 0.5 mrad to flange normal                         | 0.089 mrad per µm                                                        | LOG 14-Oct, 19-Aug |
| Lock ring                       | 0.8 N·m                                                       | Locking shifts focus by 10 µm (1 sd), mean near zero, which is 0.17 mrad | DWG; LOG 19-Oct    |

Table 8. Lens focal length trade, calculated \[LOG 19-Aug\]

The 0.17 mrad locking shift is larger than the 0.12 mrad bench limit, so a head set within the limit can read outside it once locked. **Read divergence and boresight again after the ring is tight.** A locked reading of 5.6 to 6.4 mrad at 22 °C leaves room for the ± 0.16 mrad thermal change and still meets LR-02 \[ODD\]. Sheet 2 does not carry this check. It is open item OI-3.

#### 4. Design development

##### 4.1 Concepts and trades

**Divergence.** LR-02 was chosen from the calculation in Table 6, for a 25 mm aperture at 8 m. A wider beam collects less when aligned but loses less when mispointed.

| **Divergence (mrad)** | **Beam diameter at 8 m (mm)** | **Collected, aligned** | **Collected, 2.0 mrad off** | **Signal loss, 0 to 2.0 mrad** |
|-----------------------|-------------------------------|------------------------|-----------------------------|--------------------------------|
| Collimated (0.9)      | 7.5                           | 1.000                  | 0.027                       | 97%                            |
| 2                     | 17.9                          | 0.980                  | 0.173                       | 82%                            |
| 4                     | 34.0                          | 0.660                  | 0.231                       | 65%                            |
| 5                     | 42.0                          | 0.507                  | 0.225                       | 56%                            |
| **6 (chosen)**        | **50.0**                      | **0.393**              | **0.208**                   | **47%**                        |
| 7                     | 58.0                          | 0.310                  | 0.187                       | 40%                            |
| 8                     | 66.0                          | 0.249                  | 0.166                       | 33%                            |
| Required              |                               |                        | ≥ 0.15                      | ≤ 55%                          |

Table 9. Design revisions

A collimated beam walks off the aperture at 2 mrad. Power off axis peaks near 4 mrad, but there the signal falls by two thirds over the pointing range and the receiver gain has to follow it. 6 mrad is the lowest whole number that stays inside the 55% limit with ± 0.6 mrad of tolerance: at 5.4 mrad the loss is still 52% \[LOG 14-Aug\]. Figure 2 repeats the calculation independently. LR-04 is met for any divergence from 5.05 to 8.77 mrad, and the loss limit is the nearer one \[ODD\]. Tables 7 and 8 give the other two trades: how to form the beam, and which focal length.

(picture: Line plot of collected fraction aligned, at 2 mrad error, and signal loss, against divergence from 2 to 8 mrad)

Figure 2. Collected fraction and signal loss against divergence, calculated. Lines: recalculated here \[ODD\]. Dots: Table 6 \[LOG 14-Aug\].

| **Concept**                         | **Compared on**                                                                                                                  | **Decision** |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|--------------|
| A. Asphere, collimated              | 97% signal loss at 2 mrad against a 55% limit                                                                                    | Rejected     |
| B. Same asphere, fibre inside focus | 47% loss, 0.208 collected at 2 mrad. Lens \$78.00                                                                                | **Chosen**   |
| C. 90° off-axis parabola            | \$540 each before mount, against \$310 for all parts. Needs 5-axis alignment. Keeps the window, so does not remove window ripple | Rejected     |

Table 10. Calculated performance of the released design at 22 °C, nominal

| **Catalogue focal length (mm)** | **Beam radius at lens (mm)** | **Focus sensitivity (mrad per mm)** | **Boresight per µm lateral (mrad)** | **Decision**                        |
|---------------------------------|------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|
| 8.00                            | 0.78                         | 23                                  | 0.122                               | Rejected, too sensitive to position |
| **11.00**                       | **1.03**                     | **16.5**                            | **0.089**                           | **Chosen**                          |
| 18.40                           | 1.78                         | 10                                  | 0.053                               | Rejected, adds about 8 mm of length |

Table 11. Monte Carlo results, calculated \[MC, reduced here: ODD\]

A longer lens is easier to set and holds boresight better, but the head had no length to give. The chosen lens leaves 2.7 times the beam diameter as clear aperture.

##### 4.2 Revision summary

Table 9 gives the three revisions. Section 6 covers the issues in detail.

[TABLE]

Table 12. Rev C units against calculation and limits. Measured values from \[TR\], reduced as in 7.1 \[ODD\]

Sources: configuration from TR Build and LOG 2-Sep to 14-Oct; outcomes reduced from TR \[ODD\]; acceptance from CDR.

#### 5. Analysis

**Method.** The beam is treated as a Gaussian, M² = 1, starting from the fibre mode. Equations (1) to (3) reproduce the prescription and every divergence in the Monte Carlo file to within 0.01 mrad \[ODD\], so they are sufficient for a lens change without the optical model.

> *θ* = (2*θ*₀ / *f*) × √\[ (*B* − *g*)² + *z*_(R)² \], where *θ*₀ = *λ* / (π*w*₀) and *z*_(R) = π*w*₀² / *λ* (1)
>
> *g* = *B* − √\[ (*θf* / 2*θ*₀)² − *z*_(R)² \] (2)
>
> *f* = *R* / (*n* − 1) and *B* = *f* − *t* / *n* (plano face to the fibre) (3)

Here θ is the divergence (rad, full angle), f the focal length, B the back focus, g the gap, w₀ half the mode field diameter, R the convex radius, n the index and t the centre thickness. **f, B and n must be the values at 1512.2 nm.** For the released lens θ₀ = 0.09438 rad, z_(R) = 0.0540 mm, f = 11.289 mm and B = 8.106 mm. With θ = 0.006 rad, equation (2) gives g = 7.752 mm. Lateral fibre or lens movement steers the beam by 1/f, which is 0.089 mrad per µm.

Collected fraction is the offset Gaussian integrated over the 12.5 mm radius aperture. Ripple between two faces of reflectance R₁ and R₂ is 4√(R₁R₂) peak to peak, with period c/2nL. Window angles and ghosts are traced with Snell’s law in the wedge plane.

| **Quantity**                                                           | **Required**            | **Calculated**                               | **Source**      |
|------------------------------------------------------------------------|-------------------------|----------------------------------------------|-----------------|
| Divergence at 7.752 mm gap                                             | 5.4 to 6.6 mrad         | 6.00 mrad                                    | ZMX; ODD        |
| Divergence at −20 °C and +60 °C (gap grows 0.23 µm/K net of lens)      | 5.4 to 6.6 mrad         | 6.16 and 5.86 mrad                           | LOG 19-Oct; ODD |
| Change of divergence for ± 1 nm of wavelength                          | \-                      | \< 0.01 mrad, mean dispersion 633 to 1512 nm | ODD             |
| Beam diameter 8 m from flange                                          | \-                      | 50.2 mm                                      | ZMX             |
| Collected, aligned; at 2.0 mrad; loss                                  | -; ≥ 0.15; ≤ 55%        | 0.390; 0.208; 46.8%                          | ODD             |
| Throughput: uncoated fibre face 3.3%, four AR faces at 0.25%           | ≥ 90%                   | 95.7% before connector loss                  | ODD             |
| Exit power at highest measured input, 9.02 mW                          | ≤ 9.0 mW                | ≤ 8.64 mW                                    | ODD             |
| Clear aperture ÷ beam: lens plano face; lens convex face               | ≥ 2.0                   | 3.8; 2.7                                     | ZMX; ODD        |
| Clear aperture ÷ beam: window faces; flange                            | ≥ 2.0                   | 9.9 or more; 9.7                             | ZMX; ODD        |
| Window deflection; barrel bore; difference                             | \-                      | 3.921; 3.927; 0.006 mrad                     | ZMX; ODD        |
| First window-face ghost at lens: angle; centre; nearest edge from axis | Miss the 2.75 mm radius | 12°; 4.57 mm; 3.4 mm                         | ZMX; ODD        |
| Second window-face ghost at lens: angle; centre                        | Miss the 2.75 mm radius | 13.4°; 6.2 mm                                | ODD             |
| Wavefront, RMS, residual to sphere                                     | \-                      | 0.0011 waves                                 | ZMX             |
| Window bending stress at 70 kPa (simply supported, 22 mm span)         | \-                      | 0.25 MPa; handbook strength is tens of MPa   | ODD; handbook   |

Table 13. Compliance with LRS-417 Rev 2. Details and sources in Tables 10 to 12

Two assumptions need care. The fibre face is taken as uncoated, because no coating is listed for it. The window span is taken as its clear aperture, because sheet 2 does not give the seat diameter.

**Tolerances.** The Monte Carlo compares two ways to build the same optics. FIXED uses a ground spacer at the corrected 7.752 mm. COMP sets fibre focus and XY on the bench, as Rev C does. Each has 500 trials with focal length ± 1%, centre thickness ± 0.05 mm, mode field ± 0.4 µm, lens position ± 25 µm in each axis, wedge ± 3 arcmin and temperature −20 to +60 °C. FIXED also carries ± 0.025 mm on the gap \[MC; LOG 30-Sep\]. Table 11 and Figure 3 give the results.

| **Result**                                         | **Required**      | **FIXED spacer**   | **COMP, bench set (Rev C)** |
|----------------------------------------------------|-------------------|--------------------|-----------------------------|
| Divergence, mean and sd (mrad)                     | \-                | 5.97, 1.12         | 6.01, 0.20                  |
| Divergence, central 95% of trials (mrad)           | \-                | 4.10 to 8.00       | 5.64 to 6.41                |
| Divergence, lowest and highest (mrad)              | 5.4 to 6.6        | 3.48 to 8.46       | 5.46 to 6.66                |
| Trials meeting LR-02                               | \-                | 165 of 500 (33.0%) | **498 of 500 (99.6%)**      |
| Boresight, median; 95th percentile; highest (mrad) | -; -; ≤ 1.0 total | 1.94; 3.40; 4.56   | 0.17; 0.37; 0.80            |
| Trials with boresight ≤ 1.0 mrad                   | \-                | 79 of 500 (15.8%)  | 500 of 500                  |
| Collected at 2.0 mrad, lowest                      | ≥ 0.15            | 0.157              | 0.195                       |
| Signal loss to 2.0 mrad, highest                   | ≤ 55%             | 69.6%              | 51.3%                       |
| Trials meeting all four limits                     | \-                | 29 of 500 (5.8%)   | **498 of 500 (99.6%)**      |

Table 14. Open items

(picture: Histogram of divergence and cumulative plot of boresight for fixed spacer and bench set cases)

Figure 3. Monte Carlo distributions, calculated, 500 trials per case \[MC\].

- **Focal length is the problem with a fixed spacer.** It causes 90% of the variance in divergence. A 1% error moves the focus 0.11 mm, and the lens maker will not hold better than 1% \[LOG 30-Sep; ODD\].

- **Bench setting removes it.** What remains is 0.18 mrad sd at 22 °C, mostly the locking shift, plus 0.09 mrad from temperature \[ODD\].

- **The two COMP failures** are both wide and cold: 6.66 mrad at −6 °C and 6.61 mrad at −18 °C. The check after locking in Section 3 would catch heads like these.

- **The gap settings in COMP run from 7.60 to 7.90 mm.** The ferrule holder needs about ± 0.15 mm of focus travel to cover lens spread.

- **Limits of the file.** It gives boresight at the trial temperature only, not the as-built value. The 98 COMP trials within 8 °C of 22 °C reach 0.36 mrad, which is the nearest comparison with the 0.5 mrad as-built limit. FIXED does not include the 3.9 mrad wedge offset of Rev B, so it represents Rev B for focus, not boresight.

#### 6. Issues and resolutions

Issues are in the order they were found. Figures 4 to 6 hold the measurements. EDU-1 and EDU-1B are the Rev A and Rev B units.

##### 6.1 Rev A: beam too wide

**Seen.** EDU-1 measured 10.10 mrad against 6.0 ± 0.6 mrad, a 43 mm beam at 4 m \[TR Beam; ODD\].

**Cause.** The spacer was cut from the catalogue focal length of 11.00 mm, which is for 633 nm. At 1512.2 nm the index falls from 1.586 to 1.571, so the focal length is 11.289 mm and the back focus moves from 7.847 to 8.106 mm. The fibre sat 0.60 mm inside focus, not 0.35 mm. The evidence: the spacer measured 7.502 mm, so the part was to print, and the model gives 10.1 mrad for that gap (Figure 4b) \[LOG 21-Sep, 23-Sep; ODD\].

(picture: Left: beam diameter against distance for five units. Right: calculated divergence against gap with Rev A and Rev B measured points)

Figure 4. Divergence. (a) Measured beam diameter with straight-line fits; the slope is the divergence \[TR Beam; ODD\]. (b) Calculated divergence against gap, with the Rev A and Rev B measurements \[ODD\].

**Changed.** A 0.25 mm shim took the gap to 7.752 mm. The prescription now uses the 1512.2 nm index. CDR-05 adds “lens data at operating wavelength” to checklist DOC-0044.

**Result.** EDU-1B measured 6.05 mrad. The Rev C units measured 5.88 to 6.16 mrad \[TR Beam; ODD\].

##### 6.2 Rev A: ripple from the window

**Seen.** Ripple of 9.5 × 10⁻³ peak to peak against a limit of 5.0 × 10⁻⁴ (Figure 5a). It has about the width of the ammonia line, so a baseline fit cannot remove it \[TR Fringe; LOG 25-Sep\].

**Cause.** The plane-parallel window acted as an etalon. The fitted period is 16.34 GHz, and c/2nL for 6.35 mm of silica is 16.34 GHz. The coating was within specification: at 0.22% per face the expected ripple is 8.8 × 10⁻³, and the fitted component is 8.6 × 10⁻³. To reach the limit with parallel faces, each would need R of about 0.013% \[LOG 25-Sep; ODD\].

**Changed.** Window 417-2107-02 with a 30 arcmin wedge replaced 417-2107-01.

**Result.** No 16.3 GHz component was found on EDU-1B or on any Rev C unit (Figure 5d) \[ODD\].

##### 6.3 Rev B: ripple from the air gap

**Seen.** Once the window ripple had gone, EDU-1B still showed 1.44 × 10⁻³ peak to peak, about three times the limit (Figure 5b).

**Cause.** The first window face was still square to the beam and reflected straight back to the lens. The fitted period is 6.97 GHz and c/2L for the 21.5 mm air gap is 6.97 GHz. The same component is in the EDU-1 trace at the same size, 1.3 × 10⁻³, so it was there before the wedge was fitted \[LOG 6-Oct; ODD\].

**Changed.** The window seat is tilted 6°. The reflection returns at 12° and lands 4.57 mm off axis at the lens, with its near edge at 3.4 mm, clear of the 2.75 mm aperture radius. A 4° tilt was rejected because the reflection would land 3.0 mm off axis, half on the lens \[LOG 14-Oct; ODD\].

**Result.** Rev C units measure 1.7 to 2.4 × 10⁻⁴ peak to peak, most of it noise. A trace of the 7.0 GHz component remains at 0.25 to 0.64 × 10⁻⁴, 2 to 5% of its Rev B size and at least 7 times below the limit. It is too small to see by eye in the traces but the fit resolves it on all three units. It is the first thing to look at if a later build has ripple \[ODD\].

(picture: Four panels: ripple traces for Rev A, Rev B and Rev C and fitted sine size against period)

Figure 5. Transmission ripple, measured \[TR Fringe\]. Bands in (a) to (c) are the 5.0 × 10⁻⁴ peak-to-peak limit. Note the larger scale in (a). (d) Size of the best-fit sine at each period \[ODD\]; small side peaks come from the finite scan length.

##### 6.4 Rev B: boresight offset from the wedge

**Seen.** EDU-1B boresight measured 3.84 mrad at 22 °C against 0.5 mrad \[TR Thermal; ODD\].

**Cause.** A wedge bends the beam by (n − 1) × wedge angle: 0.4446 × 8.73 mrad = 3.88 mrad. This was not allowed for when the wedge was added \[LOG 6-Oct\].

**Changed.** The barrel is bored at 0.225° to cancel the 3.92 mrad deflection of the tilted window. A dowel pin clocks the window. The bench XY setting takes out the remainder.

**Result.** Rev C units measured 0.21, 0.40 and 0.28 mrad as built \[TR Thermal; ODD\].

##### 6.5 Rev B: boresight drift with temperature

**Seen.** EDU-1B boresight moved 1.22 mrad between 22 and −20 °C and 1.31 mrad between 22 and 60 °C, against 0.5 mrad (Figure 6a) \[TR Thermal; ODD\].

**Cause.** At 0.089 mrad per µm, the drift equals about 15 µm of sideways lens movement. It was attributed to the three epoxy dots, which are unequal and expand at 55 ppm/K. Boresight came back to within 0.03 mrad at 22 °C after the cold step, so the bond had not failed \[LOG 9-Oct; TR Thermal\]. The expansion figure alone does not account for the size: a dot 1 mm thick grows only about 2 µm over 38 °C \[ODD\]. Bond dimensions were not recorded. The case for the epoxy rests on the Rev C result.

**Changed.** The lens now sits against a hard shoulder in a cell with a wave spring and threaded ring.

**Result.** The largest change on any Rev C unit is 0.25 mrad, one fifth of Rev B. Rev C also changed the fibre mount, so the test does not isolate the lens cell. **Do not put adhesive back near the lens without a thermal test.**

(picture: Boresight change and divergence against housing temperature for EDU-1B and the three Rev C units)

Figure 6. Temperature runs, measured \[TR Thermal\]. (a) Length of the vector change from the first 22 °C reading; open markers are that reading \[ODD\]. (b) Divergence, with the calculated slope.

##### 6.6 Fixed spacer cannot hold tolerance

**Seen.** A first tolerance study put only about a third of units inside 5.4 to 6.6 mrad, even with the corrected gap \[LOG 30-Sep\].

**Cause.** Lens focal length spread of ± 1%. The Monte Carlo confirms it: 165 of 500 trials pass with a fixed spacer \[MC; ODD\].

**Changed.** Focus and fibre XY became bench settings, then locked.

**Result.** Calculated yield is 498 of 500. All three Rev C units met LR-02 and LR-03 over temperature (Table 12).

##### 6.7 Rev C: over length

**Seen.** Rev C is 98 mm long against 95 mm in LR-11. Rev A was 91 mm.

**Cause.** The tilted window seat added 4 mm and the lock ring 3 mm \[LOG 14-Oct\]. Both are needed.

**Changed.** Nothing in the hardware. Deviation DW-0288 was raised and approved at CDR for all AP-417 units. The weather cover 417-3005 still clears by 9 mm. LRS-417 will not be revised \[CDR\].

**Result.** LR-11 stays **not met**, covered by DW-0288.

#### 7. Outcomes

##### 7.1 How the raw data were reduced

- **Divergence:** slope of a straight-line fit of beam diameter against distance, 0.25 to 8 m, X and Y together, weighted by 1/diameter. Standard error is 0.02 to 0.03 mrad. On Rev C, X and Y differ by at most 0.10 mrad and the far-field camera agrees to 0.05 mrad.

- **Boresight:** length of the X, Y vector. Change is the length of the vector difference from the first 22 °C reading.

- **Collected fraction:** aperture power divided by exit power, point by point. The worse of +2.0 and −2.0 mrad is reported.

- **Throughput:** lowest of three drive levels. **Ripple:** highest minus lowest of 401 points, noise included, with no smoothing.

##### 7.2 Measured performance by unit

| **Quantity**                               | **Required** | **Calculated**         | **EDU-2**                 | **EDU-3**  | **EDU-4**            | **TR sheet**  |
|--------------------------------------------|--------------|------------------------|---------------------------|------------|----------------------|---------------|
| Divergence, 22 °C, knife-edge (mrad)       | 5.4 to 6.6   | 6.00                   | 5.95                      | 6.16       | 5.88                 | Beam          |
| Divergence, 22 °C, camera (mrad)           | 5.4 to 6.6   | 6.00                   | 5.94                      | 6.21       | 5.88                 | Thermal       |
| Divergence, −20 °C (mrad)                  | 5.4 to 6.6   | 6.16                   | 6.10                      | 6.35       | 6.01                 | Thermal       |
| Divergence, +60 °C (mrad)                  | 5.4 to 6.6   | 5.86                   | 5.80                      | 6.06       | 5.72                 | Thermal       |
| Boresight as built, 22 °C (mrad)           | ≤ 0.5        | ≤ 0.36 (MC)            | 0.21                      | 0.40       | 0.28                 | Thermal       |
| Boresight, largest change (mrad)           | ≤ 0.5        | Not separated          | 0.21                      | 0.25       | 0.21                 | Thermal       |
| Boresight, largest total (mrad)            | ≤ 1.0        | ≤ 0.80 (MC)            | 0.33                      | 0.65       | 0.44                 | Thermal       |
| Collected, aligned                         | \-           | 0.390                  | 0.403                     | 0.374      | 0.407                | Collection_8m |
| Collected, 2.0 mrad off                    | ≥ 0.15       | 0.208                  | 0.208                     | 0.200      | 0.208                | Collection_8m |
| Signal loss, 0 to 2.0 mrad                 | ≤ 55%        | 46.8%                  | 48.3%                     | 46.4%      | 48.9%                | Collection_8m |
| Throughput, lowest                         | ≥ 90%        | 95.7% before connector | 93.2%                     | 92.9%      | 93.5%                | Throughput    |
| Exit power, maximum drive (mW)             | ≤ 9.0        | ≤ 8.64                 | 8.43                      | 8.39       | 8.41                 | Throughput    |
| Ripple, peak to peak (10⁻⁴)                | ≤ 5.0        | Not calculated         | 2.1                       | 2.4        | 1.7                  | Fringe        |
| Boresight change after storage soak (mrad) | ≤ 0.2        | Not calculated         | Not tested                | Not tested | 0.04, magnitude only | Env_mech      |
| Proof, 70 kPa, 10 min                      | No leak      | 0.25 MPa stress        | 70.2 to 70.1 kPa, no leak | Not tested | Not tested           | Env_mech      |
| Length (mm)                                | ≤ 95         | 98                     | 98.1                      | 98.0       | 98.1                 | Env_mech      |
| Largest diameter (mm)                      | ≤ 50         | Not stated             | 48                        | Not tested | Not tested           | Env_mech      |

Table 15. What a replacement lens must satisfy

(picture: Collected fraction against pointing error for EDU-2, 3 and 4 with calculated curve and 0.15 limit)

Figure 7. Collected fraction at 8 m against pointing error: measured points \[TR Collection_8m; ODD\] on calculated curves \[ODD\]. Points are offset sideways by up to 0.04 mrad so they can be told apart.

- **Divergence** is within 0.21 mrad of 6.0 mrad at 22 °C on all three units and follows the calculated thermal slope (Figure 6b). EDU-3 is the widest and reads 6.21 mrad, outside the 6.0 ± 0.12 mrad bench target but inside LR-02. A difference of this size is expected from the locking shift.


… (the rest is in the original file)
