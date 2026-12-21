# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IPL-26-0118\_Final\_Report.docx

[Open the file](output/IPL-26-0118_Final_Report.docx) · Word document, 820 KB

Job IPL-26-0118. Iberville Parish, Louisiana. Prepared for Nicole Graham, Bayou Maringouin Storage, LLC (BMS). March 27, 2026. This report replaces the preliminary release of March 13, 2026.

1.  **Put the Baffle back in the model.** It is 8 ft of mudstone with a vertical permeability of 0.00022 mD. The several hundred millidarcies released on March 13 came from sand plugs placed at the wrong depth. At this well, Sands A and B are separated.

2.  **We cannot support the draft permit sentence.** The lowest valid result in the Upper Confining Unit (UCU) is equivalent to a carbon dioxide column of 260 to 280 ft, against 240 ft expected. That is one sample, the margin is small, and the lowest 3 ft of the unit has no valid test. A sentence that can be quoted is in section 3.

3.  **Spend \$6,930 of the \$7,500 on five UCU samples.** The last result lands Thursday, April 23, one working day before the model freeze. Section 4 lists each sample, test, cost and date.

4.  **All four zones have changed since March 13.** Section 2 gives each change and the reason.

Table 1. Final zone values for the flow model

| **Zone**                 | **Top (ft)** | **Base (ft)** | **Porosity (%)** | **kh (mD)** | **kv (mD)**  | **Plugs used: porosity / kh / kv** |
|--------------------------|--------------|---------------|------------------|-------------|--------------|------------------------------------|
| **Upper Confining Unit** | 6,400        | 6,462         | **17.6**         | **0.00030** | **0.000039** | 9 / 2 / 6                          |
| **Sand A**               | 6,462        | 6,514         | **31.5**         | **1,130**   | **548**      | 32 / 26 / 6                        |
| **Baffle**               | 6,514        | 6,522         | **18.3**         | **0.00090** | **0.00022**  | 4 / 1 / 3                          |
| **Sand B**               | 6,522        | 6,560         | **29.0**         | **435**     | **15**       | 18 / 14 / 4                        |

**Depths** are wireline measured depth from the kelly bushing (RKB), using the BMS zone picks. kh and kv are horizontal and vertical permeability.

**Averages.** Porosity and kh: arithmetic mean. kv: harmonic mean. In Sand B the 0.4 ft siderite band is weighted by its thickness.

**Conditions.** Permeability is to nitrogen, slip corrected, at 2,800 psi net confining stress. Porosity is at ambient stress.

**Sand B: do not apply these values below about 6,546 ft.** Core ends at 6,541 ft, and the log reads shaly rock from about 6,546 ft to the zone base at 6,560 ft.

#### 1. Using the zone values

**Sand B, siderite band.** A hard band crosses the full core at 6,530.1 to 6,530.5 ft (kh 0.911 mD, kv 0.349 mD). It sets the zone kv: with it, 15 mD; without it, 194 mD. If the model has room for one more layer, give the band its own and use 194 mD for the sand around it. We do not know how far the band extends from the well.

**Sand B, lower part.** Below about 6,546 ft the log gamma rises from about 50 API to 72 to 89 API. The zone as picked includes about 14 ft of this rock. Please check the base of Sand B before the next run. If that rock is modeled as sand, the zone will carry too much flow capacity.

**Sand A.** 6.0 ft of core was lost at 6,503.2 to 6,509.2 ft. The log gamma there averages about 23 API, against 38 API for the rest of the zone, so it is probably clean, permeable sand. The zone kh may be low for that reason. Mud drapes in the bottom 1 ft of the sand were not plugged, so the zone kv may be high.

**UCU and Baffle kh** rest on two plugs and one plug. Treat them as order-of-magnitude values. The UCU kv (six plugs) and Baffle kv (three plugs) are firmer.

(picture: Porosity, grain density and permeability of 72 plugs plotted against wireline depth with zone averages)

Figure 1. Results for all 72 plugs on wireline depth. Dashed lines are the Table 1 zone values over the cored interval.

#### 2. What has moved since March 13

Table 2. Zone values, March 13 and final

| **Zone**                 | **Porosity (%)** | **kh (mD)**            | **kv (mD)**           | **Grain density (g/cc)** |
|--------------------------|------------------|------------------------|-----------------------|--------------------------|
| **Upper Confining Unit** | 18.7 → **17.6**  | 0.000492 → **0.00030** | 0.0286 → **0.000039** | 2.64 → **2.63**          |
| **Sand A**               | 29.9 → **31.5**  | 936 → **1,130**        | 379 → **548**         | 2.64 → **2.65**          |
| **Baffle**               | 29.7 → **18.3**  | 421 → **0.00090**      | 157 → **0.00022**     | 2.65 → **2.63**          |
| **Sand B**               | 25.3 → **29.0**  | 299 → **435**          | 109 → **15**          | 2.64 → **2.65**          |

**The Baffle error.** The March 13 release moved the whole core by one depth shift, set at the top of Sand A. Core 2 needs a larger shift. With one shift, the Baffle mudstone landed in Sand A and seven Sand B plugs landed in the Baffle. The final depths put the mudstone at 6,514 to 6,522 ft, which is where BMS picked the Baffle on the log.

Table 3. Corrections, in order of effect

| **What changed**                                        | **Plugs affected**                                            | **Effect**                                                                                 |
|---------------------------------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Depth. Core 2 shifted in two pieces**                 | 29H to 46H: 1.5 ft deeper. 47H to 72H: 7.5 ft deeper          | 51V to 54V move from Sand A to the Baffle. 55H to 61H move from the Baffle to Sand B       |
| **kv averaged as a harmonic mean, not arithmetic**      | All vertical plugs                                            | Lowers kv wherever the plugs differ. Flow across layers is held back by the tightest layer |
| **Damaged plug left out of permeability**               | 9V                                                            | It supplied almost all of the 0.0286 mD released as UCU kv                                 |
| **Over-dried mudstone plugs left out**                  | 2V, 5V, 8H, 10V, 14V                                          | UCU porosity, grain density and permeability were too high                                 |
| **High-rate gas steps left out of the slip fit**        | All sand plugs except siderite band plugs 62H and 63V         | k rises 13% to 21%                                                                         |
| **Porosimeter volume corrected after an O-ring change** | 35H, 37H, 64H to 72H, and the 13 mudstone plugs dried at 60 C | Porosity rises 1.1 to 1.3 points. Grain density rises 0.04 g/cc                            |
| **Unleached sand plugs left out**                       | 33H, 34H, 35H, 37H                                            | Salt left in the pores. Sand A porosity rises 0.2 points and kh about 2%                   |
| **Siderite band weighted by thickness**                 | 62H, 63V                                                      | Band counts as 0.4 ft of 19.0 ft cored, not as 2 plugs of 18                               |

Appendix A gives the final value for every plug. The results workbook lists the March 13 and final values plug by plug.

#### 3. Seal capacity and the permit sentence

Mercury injection measures the pressure needed to push a non-wetting fluid into the pores. We converted that entry pressure to carbon dioxide and brine using the BMS fluid data in the service order, then to the height of carbon dioxide whose buoyancy equals it.

Table 4. Capillary entry pressure and equivalent carbon dioxide column

| **Sample** | **Plug** | **Depth (ft)** | **Zone** | **Mercury entry (psia)** | **CO2 entry (psi)** | **CO2 column (ft)** | **Standing**               |
|------------|----------|----------------|----------|--------------------------|---------------------|---------------------|----------------------------|
| **MI-1**   | 4V       | 6,430.0        | UCU      | 2,961 to 3,226           | 209 to 228          | **1,180 to 1,280**  | Valid                      |
| **MI-2**   | 5V       | 6,433.8        | UCU      | 1,386 to 1,502           | 98 to 106           | **550 to 600**      | Not valid. Plug over-dried |
| **MI-3**   | 9V       | 6,445.6        | UCU      | 2,113 to 2,292           | 149 to 162          | **840 to 910**      | Indicative. Damaged plug   |
| **MI-4**   | 11V      | 6,453.4        | UCU      | 1,078 to 1,173           | 76 to 83            | **430 to 470**      | Valid                      |
| **MI-5**   | 13V      | 6,459.1        | UCU      | 648 to 698               | 46 to 49            | **260 to 280**      | Valid. Lowest in the UCU   |
| **MI-6**   | 53V      | 6,518.9        | Baffle   | 1,005 to 1,082           | 71 to 76            | **400 to 430**      | Valid                      |

The range runs from the last pressure step before mercury entered the rock to the next step. Use the low end. Conversion: CO2 entry = mercury entry x (30 x cos 30°) / (480 x cos 40°) = mercury entry x 0.0707. Column = CO2 entry / (0.433 x (1.10 - 0.69)) = CO2 entry / 0.178 psi per ft.

(picture: Cumulative mercury intrusion against pressure for six samples with entry points and the 240 ft column line)

Figure 2. Mercury injection curves. Dots mark the last step before entry into the rock.

**Reading the results.** Entry pressure rises upward through the UCU, from 260 ft equivalent at 6,459.1 ft to 430 ft at 6,453.4 ft and 1,180 ft at 6,430.0 ft. The weakest tested rock is the silty mudstone at the base, where silt laminae become more common downward. Plug 9V has a crack that takes mercury at the equivalent of only 50 to 60 ft. We read the crack as handling damage (section 6), but we cannot prove it from this plug.

##### Why “confirms” is too strong

- **The margin is about 20 ft, on one sample.** It depends on supplied fluid values that were not measured on this rock. With an interfacial tension of 25 mN/m instead of 30, the MI-5 column falls to 210 ft. With a contact angle of 40 degrees instead of 30, it falls to 230 ft.

- **The base of the unit is untested.** Below 6,459.1 ft the only plug, 14V, was over-dried. It read 0.0029 mD, higher than any other mudstone plug except damaged plug 9V.

- **The top 19.5 ft of the unit was not cored.**

- **The test covers buoyancy only.** It says nothing about added pressure from injection, about fracturing, or about faults and changes in the rock away from the well.

##### Sentence for the permit writer

> “Mercury injection tests on three mudstone samples from the Upper Confining Unit gave capillary entry pressures equivalent to static carbon dioxide columns of about 260 to 1,180 feet at reservoir conditions, against a maximum expected column of 240 feet; the lowest result is from one sample near the base of the unit, and laboratory tests on small samples do not by themselves confirm that the unit as a whole will contain the column.”

Please quote it whole. The three samples are MI-1, MI-4 and MI-5. The follow-up tests add five entry pressures in the UCU, and the sentence can be revised once they are in.

#### 4. Recommended follow-up testing

The open question for both the permit and the model is the UCU, so all the money goes there. The total is **\$6,930**, which leaves \$570 of the \$7,500 unspent. Dates assume approval on Monday, March 30 and work starting that morning.

Table 5. Recommended tests, cost and result dates (2026)

[TABLE]

**What a result would mean.** Mercury entry below 603 psia is equivalent to less than 240 ft. If PS-5 or the repeat of 13V comes in below that, the base of the UCU should not be counted as seal for the full column, and the case has to rest on the tighter mudstone above.

**Schedule.** Humidity drying takes 16 calendar days. That is how long the first set took to reach constant weight. The plugs go in on Tuesday, March 31 and come out on Thursday, April 16. Pulse decay then takes one plug at a time, two working days each. PS-5 goes first because it matters most, and PS-3 last. There is one working day to spare. A fourth preserved plug would not finish by April 24. Each result goes to Janet Gibson the day it lands.

**What we would leave out**

- **Releaching plugs 33H, 34H, 35H and 37H (\$1,920).** The service order called for salt leaching and these four did not get it, so this is our shortfall. Retesting would move Sand A kh by about 2% and porosity by about 0.1 points. It is not worth your follow-up money.

- **PS-6, Baffle (\$1,850).** The Baffle has four valid plugs that agree. What matters next is how far it extends from the well, and core cannot show that.

- **PS-1 and PS-2, upper UCU (\$1,850 each).** Valid plugs sit close by, and there is no pulse-decay slot for them before April 24.

- **Retesting 9V or the five over-dried plugs.** 9V would measure its own crack. We cannot assume over-drying reverses.

#### 5. Depths

We matched core gamma to the wireline gamma separately for each continuous piece of core. The log is sampled every 0.5 ft, so plug depths are good to about 0.5 ft.

Table 6. Depth shifts

| **Piece of core**            | **Depth marked on liner (ft)** | **Shift (ft)** | **Wireline depth (ft)** | **Match to log, r** |
|------------------------------|--------------------------------|----------------|-------------------------|---------------------|
| **Core 1**                   | 6,412.0 to 6,472.0             | +7.5           | 6,419.5 to 6,479.5      | 0.997               |
| **Core 2, above the rubble** | 6,472.0 to 6,494.0             | +9.0           | 6,481.0 to 6,503.0      | 0.964               |
| **Core 2, below the rubble** | 6,494.2 to 6,526.0             | +15.0          | 6,509.2 to 6,541.0      | 0.994               |

**Where the 6.0 ft of lost core belongs.** The wellsite report placed it at the base of Core 2. The evidence puts it at the rubble, 22 ft below the top of Core 2:

- The base piece came up full diameter in the catcher with a fresh break, so the bottom of the run was recovered.

- Drilling went from about 50 to 110-140 ft/hr at 6,494 to 6,500 ft driller depth, with a drop in pump pressure. The rubble is marked 6,494.0 ft.

- The caliper opens to 14.4 in. in a 12.25 in. hole over the same interval on the log.

- With the gap at the rubble, the slow drilling (6,505 to 6,513 ft) and the hard streak (6,521 to 6,522 ft) line up with the mudstone and the siderite band in the core.

Core 2 also sits 1.5 ft deeper than Core 1 relative to the log. The crew tagged 1.5 ft of fill before cutting Core 2, which is the likely cause. No core represents 6,479.5 to 6,481.0 ft.

(picture: Core gamma overlaid on wireline gamma before and after depth correction, with caliper log)

Figure 3. Core gamma against the wireline log, with the March 13 shift and the final shifts. Right: caliper, showing the washed-out interval.

#### 6. Methods and data quality

Table 7. Methods and checks

| **Test**                       | **Method**                                                                 | **Check and result**                                                                                          |
|--------------------------------|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **Plugs**                      | 72 plugs, 1.5 in. Friable sand drilled frozen, wrapped in Teflon, screened | Wrap and screen mass and volume subtracted for every mounted plug                                             |
| **Cleaning, sand plugs**       | Toluene, then methanol to remove salt                                      | Silver nitrate test clear on 50 of 54 plugs. No leaching or test recorded for the other four                  |
| **Drying**                     | Sand: 80 C. Mudstone: 60 C at 45% relative humidity to constant weight     | 13 of 18 mudstone plugs dried as intended. Five were dried at 105 C                                           |
| **Porosity and grain density** | Helium grain volume. Bulk volume by caliper, ambient stress                | 24 steel billet readings. Before the O-ring change, average error below 0.01 cc. After it, 0.65 cc, corrected |
| **Permeability, sand**         | Steady-state nitrogen at 2,800 psi net stress, seven pressure steps        | All 378 steps recalculated from flow and pressure. Largest difference from the instrument, 0.05%              |
| **Permeability, mudstone**     | Pulse decay, nitrogen, 2,800 psi net stress, three pore pressures          | Slip corrected by the instrument. Adjacent plugs 5V and 6V show the effect of drying                          |
| **Mercury injection**          | Six trims, to 60,000 psia, corrected for blank                             | Entry picked from the curves. The instrument picks of 8 to 10 psia are surface closure and are not used       |
| **X-ray diffraction**          | 14 trims, bulk and clay fraction                                           | Repeatability about 1% by weight below 10%, and 2% to 3% above. Halite confirmed on fresh powder              |

##### Calls we made

**Over-dried plugs (2V, 5V, 8H, 10V, 14V): left out.** The mudstones are rich in swelling clay. At 105 C they lost about 5% of their dry weight in water, against about 3% at 60 C and 45% relative humidity. The extra loss is clay-bound water, and it opens pore space that is not there in the ground. Plugs 5V and 6V were cut side by side. 5V (105 C) reads 21.6% porosity and 0.00035 mD. 6V (60 C) reads 16.9% and 0.000028 mD. MI-2 was run on 5V, so we do not rely on it.

(picture: Weight loss during drying and porosity against permeability for mudstone plugs by drying method)

Figure 4. Effect of drying temperature on the mudstone plugs. Open symbols are the plugs dried at 105 C.

**Damaged plug (9V): permeability left out, porosity kept.** It read 0.31 mD, several thousand times its valid neighbors, and the instrument log says the pulse was too fast to measure. The steady-state run it called for was not done. A hairline parting was seen after drying, partings opened elsewhere in the mudstone when the liners were cut, and no natural fractures were seen in the core. A parting along bedding would not by itself carry flow through a vertical plug, so there may be other damage we did not see. PS-3 tests the same rock.

**Unleached plugs (33H, 34H, 35H, 37H): left out.** Their grain density is 2.63 to 2.64 g/cc against 2.65 for their neighbors. That implies about 3% halite by weight. X-ray diffraction found 3% halite in the two that were tested, 33H and 37H. It is salt from the formation water, left when the plugs dried.

**Porosimeter: readings after 13:10 on March 5 corrected.** The cup O-ring was replaced at that time. Every billet run after that read 0.65 cc high. We recalculated runs 65 to 96 with a cup volume of 81.75 cc instead of 82.40 cc. Sand grain density then returns to 2.65 g/cc.

(picture: Steel billet error and sand grain density against porosimeter run number)

Figure 5. Billet checks and sand grain density by run. The O-ring was changed before run 65.

**Sand permeability: low-rate steps only.** Steps 5 to 7 ran at about 15 to 35 times the flow of steps 1 to 4. Permeability drops sharply at those steps, which slip does not explain and inertial flow does. Fitting all seven steps gave values 12% to 17% too low. The siderite band plugs flow slowly and show no such drop, so all seven steps are used.

(picture: Gas permeability against reciprocal mean pressure for plugs 42H, 65H and 63V with final and preliminary fits)

Figure 6. Slip correction for three plugs. The permeability is where the line meets the left axis.

#### 7. What we do not know

- **Rock we did not core.** UCU above 6,419.5 ft. Sand A at 6,479.5 to 6,481.0 ft and 6,503.2 to 6,509.2 ft. Sand B below 6,541.0 ft.

- **Porosity at reservoir stress.** It was measured at ambient stress and will be lower in the ground, most of all in the friable sand. We have no measurement of how much.

- **Permeability to brine.** All values are to nitrogen. In mudstone with swelling clay, permeability to brine is normally lower.

- **The tightest mudstones.** The last pulse on 1V, 4V and 6V is logged at 1,200 minutes, which looks like a time limit. Those three values are the least certain of the valid set.

- **Carbon dioxide against this rock and brine.** Interfacial tension and contact angle are supplied values, not measured here.

- **Rock away from the well.** Core shows one point. It cannot show how far the Baffle, the siderite band or the UCU rock types extend.

- **Response to injection.** No test in this program measures the pressure the UCU can take before it fractures. That needs a well test or rock mechanics work.

#### 8. Release

Results apply to the samples tested. Remaining core and plugs are held for 12 months from the date of this report. Rates and turnaround in section 4 are from Appendix A of the service order.

[TABLE]

#### Appendix A. Results for every plug

Depth is wireline measured depth, RKB. H is horizontal, V is vertical. k is slip-corrected permeability to nitrogen at 2,800 psi net confining stress. Shaded rows are left out of one or more zone averages, for the reason given. Their values are as measured and should not be used on their own.

Table A1. Plug results

| **Plug** | **Zone** | **Depth (ft)** | **Core depth as marked (ft)** | **H / V** | **Porosity (%)** | **Grain density (g/cc)** | **k (mD)** | **Note**                   |
|----------|----------|----------------|-------------------------------|-----------|------------------|--------------------------|------------|----------------------------|
| **1V**   | UCU      | 6,420.9        | 6,413.4                       | V         | 17.2             | 2.64                     | 0.000031   |                            |
| **2V**   | UCU      | 6,424.1        | 6,416.6                       | V         | 21.9             | 2.73                     | 0.00034    | Left out: dried at 105 C   |
| **3H**   | UCU      | 6,426.7        | 6,419.2                       | H         | 16.7             | 2.65                     | 0.000076   |                            |
| **4V**   | UCU      | 6,430.0        | 6,422.5                       | V         | 16.4             | 2.64                     | 0.000022   |                            |
| **5V**   | UCU      | 6,433.8        | 6,426.3                       | V         | 21.6             | 2.74                     | 0.00035    | Left out: dried at 105 C   |
| **6V**   | UCU      | 6,434.0        | 6,426.5                       | V         | 16.9             | 2.63                     | 0.000028   |                            |
| **7V**   | UCU      | 6,438.2        | 6,430.7                       | V         | 16.8             | 2.63                     | 0.000041   |                            |
| **8H**   | UCU      | 6,441.9        | 6,434.4                       | H         | 22.4             | 2.73                     | 0.00088    | Left out: dried at 105 C   |
| **9V**   | UCU      | 6,445.6        | 6,438.1                       | V         | 17.6             | 2.62                     | 0.31       | k left out: damaged plug   |
| **10V**  | UCU      | 6,449.5        | 6,442.0                       | V         | 22.6             | 2.73                     | 0.00046    | Left out: dried at 105 C   |
| **11V**  | UCU      | 6,453.4        | 6,445.9                       | V         | 18.3             | 2.64                     | 0.000095   |                            |
| **12H**  | UCU      | 6,456.3        | 6,448.8                       | H         | 19.2             | 2.63                     | 0.00052    |                            |
| **13V**  | UCU      | 6,459.1        | 6,451.6                       | V         | 19.6             | 2.62                     | 0.00024    |                            |
| **14V**  | UCU      | 6,460.9        | 6,453.4                       | V         | 24.6             | 2.73                     | 0.0029     | Left out: dried at 105 C   |
| **15H**  | Sand A   | 6,462.8        | 6,455.3                       | H         | 28.6             | 2.65                     | 397        |                            |
| **16H**  | Sand A   | 6,464.3        | 6,456.8                       | H         | 29.6             | 2.65                     | 511        |                            |
| **17V**  | Sand A   | 6,464.9        | 6,457.4                       | V         | 29.6             | 2.65                     | 293        |                            |
| **18H**  | Sand A   | 6,465.6        | 6,458.1                       | H         | 29.0             | 2.65                     | 344        |                            |
| **19H**  | Sand A   | 6,467.1        | 6,459.6                       | H         | 30.4             | 2.65                     | 734        |                            |
| **20H**  | Sand A   | 6,468.7        | 6,461.2                       | H         | 32.1             | 2.65                     | 1,460      |                            |
| **21H**  | Sand A   | 6,470.0        | 6,462.5                       | H         | 32.1             | 2.65                     | 1,130      |                            |
| **22H**  | Sand A   | 6,471.6        | 6,464.1                       | H         | 31.9             | 2.65                     | 1,450      |                            |
| **23H**  | Sand A   | 6,472.9        | 6,465.4                       | H         | 31.9             | 2.65                     | 1,060      |                            |
| **24V**  | Sand A   | 6,473.3        | 6,465.8                       | V         | 31.4             | 2.65                     | 579        |                            |
| **25H**  | Sand A   | 6,474.4        | 6,466.9                       | H         | 31.6             | 2.65                     | 1,320      |                            |
| **26H**  | Sand A   | 6,475.8        | 6,468.3                       | H         | 32.7             | 2.64                     | 1,680      |                            |
| **27H**  | Sand A   | 6,477.2        | 6,469.7                       | H         | 30.3             | 2.65                     | 883        |                            |
| **28H**  | Sand A   | 6,478.7        | 6,471.2                       | H         | 32.8             | 2.65                     | 1,200      |                            |
| **29H**  | Sand A   | 6,481.9        | 6,472.9                       | H         | 33.1             | 2.64                     | 1,670      |                            |
| **30H**  | Sand A   | 6,483.3        | 6,474.3                       | H         | 32.6             | 2.66                     | 1,100      |                            |
| **31H**  | Sand A   | 6,484.6        | 6,475.6                       | H         | 32.3             | 2.65                     | 1,240      |                            |
| **32V**  | Sand A   | 6,485.1        | 6,476.1                       | V         | 32.8             | 2.65                     | 968        |                            |
| **33H**  | Sand A   | 6,486.1        | 6,477.1                       | H         | 29.9             | 2.63                     | 1,020      | Left out: not salt leached |
| **34H**  | Sand A   | 6,487.4        | 6,478.4                       | H         | 30.5             | 2.63                     | 1,210      | Left out: not salt leached |
| **35H**  | Sand A   | 6,488.8        | 6,479.8                       | H         | 30.2             | 2.63                     | 763        | Left out: not salt leached |
| **36H**  | Sand A   | 6,490.3        | 6,481.3                       | H         | 32.4             | 2.65                     | 1,520      |                            |
| **37H**  | Sand A   | 6,491.6        | 6,482.6                       | H         | 29.2             | 2.63                     | 824        | Left out: not salt leached |
| **38V**  | Sand A   | 6,492.4        | 6,483.4                       | V         | 32.3             | 2.65                     | 1,070      |                            |
| **39H**  | Sand A   | 6,493.2        | 6,484.2                       | H         | 33.4             | 2.65                     | 1,510      |                            |
| **40H**  | Sand A   | 6,494.5        | 6,485.5                       | H         | 32.6             | 2.65                     | 1,100      |                            |
| **41H**  | Sand A   | 6,495.9        | 6,486.9                       | H         | 32.4             | 2.65                     | 1,420      |                            |
| **42H**  | Sand A   | 6,497.4        | 6,488.4                       | H         | 33.0             | 2.65                     | 1,870      |                            |
| **43H**  | Sand A   | 6,498.8        | 6,489.8                       | H         | 33.3             | 2.66                     | 1,540      |                            |
| **44V**  | Sand A   | 6,499.3        | 6,490.3                       | V         | 30.2             | 2.65                     | 521        |                            |
| **45H**  | Sand A   | 6,500.1        | 6,491.1                       | H         | 31.1             | 2.66                     | 1,110      |                            |
| **46H**  | Sand A   | 6,501.7        | 6,492.7                       | H         | 31.0             | 2.65                     | 883        |                            |
| **47H**  | Sand A   | 6,509.9        | 6,494.9                       | H         | 30.2             | 2.65                     | 755        |                            |
| **48H**  | Sand A   | 6,511.3        | 6,496.3                       | H         | 30.6             | 2.65                     | 803        |                            |
| **49V**  | Sand A   | 6,512.1        | 6,497.1                       | V         | 31.3             | 2.65                     | 520        |                            |
| **50H**  | Sand A   | 6,512.8        | 6,497.8                       | H         | 30.3             | 2.65                     | 764        |                            |
| **51V**  | Baffle   | 6,515.2        | 6,500.2                       | V         | 18.3             | 2.63                     | 0.00033    |                            |
| **52H**  | Baffle   | 6,517.1        | 6,502.1                       | H         | 18.9             | 2.63                     | 0.00090    |                            |
| **53V**  | Baffle   | 6,518.9        | 6,503.9                       | V         | 17.4             | 2.63                     | 0.00012    |                            |
| **54V**  | Baffle   | 6,520.8        | 6,505.8                       | V         | 18.7             | 2.62                     | 0.00047    |                            |
| **55H**  | Sand B   | 6,522.9        | 6,507.9                       | H         | 29.0             | 2.65                     | 398        |                            |
| **56H**  | Sand B   | 6,524.2        | 6,509.2                       | H         | 28.2             | 2.65                     | 373        |                            |
| **57H**  | Sand B   | 6,525.6        | 6,510.6                       | H         | 30.8             | 2.65                     | 586        |                            |
| **58V**  | Sand B   | 6,526.2        | 6,511.2                       | V         | 29.0             | 2.65                     | 189        |                            |
| **59H**  | Sand B   | 6,526.9        | 6,511.9                       | H         | 30.9             | 2.65                     | 584        |                            |
| **60H**  | Sand B   | 6,528.3        | 6,513.3                       | H         | 30.5             | 2.65                     | 569        |                            |
| **61H**  | Sand B   | 6,529.4        | 6,514.4                       | H         | 29.3             | 2.65                     | 452        |                            |
| **62H**  | Sand B   | 6,530.2        | 6,515.2                       | H         | 13.1             | 2.78                     | 0.911      | Siderite band, 0.4 ft      |
| **63V**  | Sand B   | 6,530.35       | 6,515.35                      | V         | 12.7             | 2.79                     | 0.349      | Siderite band, 0.4 ft      |
| **64H**  | Sand B   | 6,531.5        | 6,516.5                       | H         | 28.7             | 2.65                     | 369        |                            |
| **65H**  | Sand B   | 6,532.9        | 6,517.9                       | H         | 28.8             | 2.65                     | 321        |                            |
| **66V**  | Sand B   | 6,533.5        | 6,518.5                       | V         | 28.4             | 2.65                     | 204        |                            |
| **67H**  | Sand B   | 6,534.2        | 6,519.2                       | H         | 29.2             | 2.65                     | 326        |                            |
| **68H**  | Sand B   | 6,535.7        | 6,520.7                       | H         | 29.7             | 2.66                     | 403        |                            |
| **69H**  | Sand B   | 6,537.1        | 6,522.1                       | H         | 29.2             | 2.65                     | 385        |                            |
| **70V**  | Sand B   | 6,538.0        | 6,523.0                       | V         | 28.6             | 2.65                     | 191        |                            |
| **71H**  | Sand B   | 6,538.6        | 6,523.6                       | H         | 30.5             | 2.65                     | 649        |                            |
| **72H**  | Sand B   | 6,540.0        | 6,525.0                       | H         | 29.5             | 2.66                     | 361        |                            |

#### Appendix B. X-ray diffraction

Table B1. Bulk mineralogy, weight % of crystalline material

| **Plug** | **Zone** | **Quartz** | **K-feld.** | **Plag.** | **Calcite** | **Siderite** | **Pyrite** | **Halite** | **I/S** | **Illite + mica** | **Kaol.** | **Chlor.** |
|----------|----------|------------|-------------|-----------|-------------|--------------|------------|------------|---------|-------------------|-----------|------------|
| **1V**   | UCU      | 29         | 4           | 6         | 6           | 1            | 2          | tr         | 30      | 12                | 8         | 2          |
| **5V**   | UCU      | 27         | 4           | 6         | 5           | 1            | 2          | tr         | 32      | 13                | 8         | 2          |
| **9V**   | UCU      | 28         | 4           | 6         | 4           | 2            | 2          | tr         | 31      | 13                | 8         | 2          |
| **11V**  | UCU      | 34         | 5           | 7         | 4           | 1            | 1          | tr         | 27      | 11                | 8         | 2          |
| **13V**  | UCU      | 38         | 5           | 8         | 3           | 1            | 1          | tr         | 25      | 10                | 7         | 2          |
| **19H**  | Sand A   | 86         | 5           | 5         | 1           | tr           | tr         | \-         | 1       | 1                 | 1         | \-         |
| **27H**  | Sand A   | 87         | 5           | 5         | tr          | tr           | tr         | \-         | 1       | 1                 | 1         | \-         |
| **33H**  | Sand A   | 84         | 5           | 5         | tr          | tr           | tr         | 3          | 1       | 1                 | 1         | \-         |
| **37H**  | Sand A   | 85         | 5           | 4         | tr          | tr           | tr         | 3          | 1       | 1                 | 1         | \-         |
| **42H**  | Sand A   | 89         | 4           | 5         | tr          | \-           | tr         | \-         | tr      | 1                 | 1         | \-         |
| **53V**  | Baffle   | 33         | 5           | 7         | 5           | 1            | 1          | tr         | 27      | 11                | 8         | 2          |
| **57H**  | Sand B   | 85         | 5           | 6         | 1           | tr           | tr         | \-         | 1       | 1                 | 1         | \-         |
| **63V**  | Sand B   | 71         | 4           | 5         | 1           | 14           | tr         | \-         | 1       | 2                 | 2         | \-         |
| **68H**  | Sand B   | 84         | 6           | 6         | 1           | tr           | tr         | \-         | 1       | 1                 | 1         | \-         |

I/S is mixed-layer illite-smectite, the swelling clay. “tr” is below 1%. A dash means not detected.

Table B2. Clay fraction below 2 micron, relative %

| **Plug** | **Zone** | **I/S** | **Expandable layers in I/S (%)** | **Illite** | **Kaolinite** | **Chlorite** |
|----------|----------|---------|----------------------------------|------------|---------------|--------------|
| **1V**   | UCU      | 60      | 65                               | 22         | 14            | 4            |
| **5V**   | UCU      | 61      | 65                               | 22         | 13            | 4            |
| **9V**   | UCU      | 60      | 70                               | 22         | 14            | 4            |
| **11V**  | UCU      | 59      | 60                               | 21         | 16            | 4            |
| **13V**  | UCU      | 59      | 60                               | 21         | 16            | 4            |
| **53V**  | Baffle   | 58      | 65                               | 22         | 16            | 4            |

The mudstones hold 25% to 32% mixed-layer clay with 60% to 70% expandable layers. That is why drying conditions matter so much. The siderite in plug 63V (14%) explains its grain density of 2.79 g/cc.

## IPL-26-0118\_Note\_to\_Dennis.docx

[Open the file](output/IPL-26-0118_Note_to_Dennis.docx) · Word document, 38 KB

To: Dennis Valdez. March 26, 2026. Internal, not for the client.

The report is ready to sign if you agree with the four decisions below. Every zone value has changed since March 13, and most of the causes are ours.

#### Decisions I need

1.  **Call Nicole today.** Janet has removed the Baffle and joined the sands because of our March 13 depths. The Baffle is mudstone, kv 0.00022 mD. She should stop those runs before Friday. Ask her to check the base of Sand B too: the log reads shaly below about 6,546 ft.

2.  **Back the refusal of the permit sentence.** The draft says “confirms.” Our lowest valid UCU result is 260 to 280 ft against 240 ft, from one plug (13V). The replacement sentence is in section 3. I would not go further than that.

3.  **Approve the follow-up offer: \$6,930, last result April 23.** It has one working day to spare, so pulse decay and mercury injection must be held for this job from April 16 to 23. Before it goes out, have someone check that plugs 12H and 13V have enough left for a trim and that PS-3, PS-4 and PS-5 are still sealed. I could not confirm either from the file.

4.  **Decide who pays for our errors.** The service order called for salt leaching and four sand plugs did not get it. The report tells Nicole not to spend on it. I suggest we offer the retest free (\$1,920 at list). PS-3 (\$1,850) partly replaces plugs we over-dried, so she may ask about that too. Luz should know before Friday.

#### What the report says about our work

- Five mudstone plugs went into Oven 2 at 105 C. All five are out, and so is mercury sample MI-2.

- Batch CL-4 (33H, 34H, 35H, 37H, night shift) has no methanol step logged. Halite is confirmed in 33H and 37H, and grain density says the same for 34H and 35H.

- The porosimeter read 0.65 cc high after the March 5 O-ring change. The billets showed it that afternoon and the run carried on. Corrected.

- The permeability software fitted all seven steps. Sand values were 12% to 17% low. Refitted on the four low-rate steps.

- Plug 9V was flagged for a steady-state run that was never done.

#### Calls you may want to test

- **Lost core.** I moved the 6.0 ft from the base of Core 2 to the rubble. This overrides Sven’s assignment. Gamma, drilling rate and caliper all agree (section 5).

- **Sand B kv of 15 mD.** The 0.4 ft siderite band controls it. Without the band it is 194 mD. Both are in the report.

- **9V as damage.** The logged parting lies across the flow, so it does not fully explain 0.31 mD. The report says so. If it were real, it would be the worst result in the seal.

#### What I could not trace

Pulse-decay values arrive already slip corrected, and mercury volumes already blank corrected. The readings behind them are not in the job folder. Everything else in the report traces to a bench reading in the workbook: use “Report numbers” for zone values and “Trace a plug” for single plugs.

## IPL-26-0118\_Results\_Workbook.xlsx

[Open the file](output/IPL-26-0118_Results_Workbook.xlsx) · Excel workbook, 251 KB

**Sheet: Read me**

| Results workbook, Job IPL-26-0118, BMS Strat Test No. 1 |   |
|---|---|
| To trace a report number |   |
| Zone value, seal column, depth shift or cost: go to Report numbers, follow the link. |   |
| Single plug: go to Trace a plug and pick the plug. Every step from bench reading to reported value is on one screen. |   |
| Colors |   |
| Blue text: bench reading or supplied input. Black: formula. Green: pulled from another sheet. Yellow cell: a call you can change. Pink row: plug left out of an average. |   |
| Raw sheets copy the bench files cell for cell. Calculated columns are added to the right. |   |
| Calls that change the numbers |   |
| Depth: Core 2 is in two pieces. The 6.0 ft of lost core is placed at the rubble, not at the base. |   |
| Porosity: cup volume changed when the O-ring was replaced at 13:10 on 03/05/26. Runs 65 to 96 are recalculated with 81.75 cc instead of 82.40 cc. |   |
| Sand permeability: slip fit uses the four low-rate steps only. The last three steps read low from inertial flow. |   |
| Left out of all averages: 2V, 5V, 8H, 10V, 14V (dried at 105 C) and 33H, 34H, 35H, 37H (no salt leaching recorded). Left out of permeability only: 9V (damaged). |   |
| Entry pressure: last step before mercury enters the rock, not the instrument auto threshold. |   |
| Where the trail stops |   |
| Pulse-decay permeability arrives slip corrected from the instrument. Mercury volumes arrive blank corrected. The readings behind those two corrections are not in the job folder. |   |
| Sheets |   |
| Zone table | Final values for the model |
| Report numbers | Index of report numbers with links |
| Plug results | 72 plugs, reported values |
| CO2 columns | Entry pressure, CO2 column and sensitivity |
| Changes since 13 Mar | By zone and by plug, with reason |
| Follow-up | Samples, tests, cost, dates |
| Trace a plug | One plug, every step |
| Zone calc | Averages and sensitivity of the calls |
| Plug calc | Porosity and grain density arithmetic, averaging flags |
| Slip fits | Low-rate and all-step fits side by side |
| Depth match | Gamma correlation by piece of core |
| Constants | Inputs, supplied data, search rules |
| Raw register | Bench file copy |
| Raw core description | Bench file copy |
| Raw GV runs | Bench file copy |
| Raw dry weights | Bench file copy |
| Raw mudstone drying | Bench file copy |
| Raw cleaning | Bench file copy |
| Raw SS steps | Bench file copy |
| Raw SS summary | Bench file copy |
| Raw pulse decay | Bench file copy |
| Raw MICP | Bench file copy |
| Raw MICP summary | Bench file copy |
| Raw XRD | Bench file copy |
| Raw wireline | Bench file copy |
| Prelim 13 Mar zones | 13 March release, copy |
| Prelim 13 Mar plugs | 13 March release, copy |

**Sheet: Zone table**

| Zone values for the flow model |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Final. Replaces the 13 March 2026 release. Depths are wireline measured depth, RKB. Same values as report Table 1. |   |   |   |   |   |   |   |   |   |
| Zone | Top (ft) | Base (ft) | Porosity (%) | Porosity plugs | kh (mD) | kh plugs | kv (mD) | kv plugs | Grain density (g/cc) |
| Upper Confining Unit | 6400 | 6462 | 17.6 | 9 | 0.0003 | 2 | 0 | 6 | 2.63 |
| Sand A | 6462 | 6514 | 31.5 | 32 | 1130 | 26 | 548 | 6 | 2.65 |
| Baffle | 6514 | 6522 | 18.3 | 4 | 0.0009 | 1 | 0.0002 | 3 | 2.63 |
| Sand B | 6522 | 6560 | 29 | 18 | 435 | 14 | 15 | 4 | 2.65 |
| Averaging. Porosity: arithmetic mean. kh: arithmetic mean of horizontal plugs. kv: harmonic mean of vertical plugs. Sand B is thickness weighted with the 0.4 ft siderite band as its own layer. |   |   |   |   |   |   |   |   |   |
| Conditions. Permeability is to nitrogen, slip corrected, at 2,800 psi net confining stress. Porosity is at ambient stress. |   |   |   |   |   |   |   |   |   |
| Sand B. Values come from core over 6,522 to 6,541 ft. Do not use them below about 6,546 ft: the log gamma rises from about 50 to 72-89 API there, which reads as shaly rock, not sand. There is no core to test it. |   |   |   |   |   |   |   |   |   |
| Sand B siderite band. 6,530.1 to 6,530.5 ft, kv 0.349 mD, kh 0.911 mD. The sand without the band has kv 194 mD. If the model can carry it, put the band in as its own layer. |   |   |   |   |   |   |   |   |   |
| Sand A. 6.0 ft of sand was lost at 6,503.2 to 6,509.2 ft. No plugs there. The log gamma averages about 23 API there against 38 API for the rest of the zone, so it is probably clean sand and kh may be low. |   |   |   |   |   |   |   |   |   |
| UCU. Core covers 6,419.5 to 6,462 ft. The top 19.5 ft was not cored. kh rests on 2 plugs. Baffle kh rests on 1 plug. |   |   |   |   |   |   |   |   |   |

**Sheet: Report numbers**

| Where each report number comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| Value cells are live links. Follow the link in the Calculation column, then the raw sheet named beside it. |   |   |   |   |   |
| Number in report | Value | Unit | Report location | Calculation | Raw readings behind it |
| Upper Confining Unit porosity | 17.6 | % | Table 1 | Zone calc, cell C5 | Raw GV runs, Raw dry weights, Raw register |
| Upper Confining Unit kh | 0.0003 | mD | Table 1 | Zone calc, cell F5 | Raw pulse decay, column B |
| Upper Confining Unit kv | 0 | mD | Table 1 | Zone calc, cell J5 | Raw pulse decay, column B |
| Sand A porosity | 31.5 | % | Table 1 | Zone calc, cell C6 | Raw GV runs, Raw dry weights, Raw register |
| Sand A kh | 1130 | mD | Table 1 | Zone calc, cell F6 | Raw SS steps, columns C to F |
| Sand A kv | 548 | mD | Table 1 | Zone calc, cell J6 | Raw SS steps, columns C to F |
| Baffle porosity | 18.3 | % | Table 1 | Zone calc, cell C7 | Raw GV runs, Raw dry weights, Raw register |
| Baffle kh | 0.0009 | mD | Table 1 | Zone calc, cell F7 | Raw pulse decay, column B |
| Baffle kv | 0.0002 | mD | Table 1 | Zone calc, cell J7 | Raw pulse decay, column B |
| Sand B porosity | 29 | % | Table 1 | Zone calc, cell B15 | Raw GV runs, Raw dry weights, Raw register |
| Sand B kh | 435 | mD | Table 1 | Zone calc, cell B17 | Raw SS steps, columns C to F |
| Sand B kv | 15 | mD | Table 1 | Zone calc, cell B18 | Raw SS steps, columns C to F |
| MI-1 (plug 4V) CO2 column, low | 1180 | ft | Table 4 | CO2 columns, cell I5 | Raw MICP |
| MI-1 (plug 4V) CO2 column, high | 1280 | ft | Table 4 | CO2 columns, cell J5 | Raw MICP |
| MI-2 (plug 5V) CO2 column, low | 550 | ft | Table 4 | CO2 columns, cell I6 | Raw MICP |
| MI-2 (plug 5V) CO2 column, high | 600 | ft | Table 4 | CO2 columns, cell J6 | Raw MICP |
| MI-3 (plug 9V) CO2 column, low | 840 | ft | Table 4 | CO2 columns, cell I7 | Raw MICP |
| MI-3 (plug 9V) CO2 column, high | 910 | ft | Table 4 | CO2 columns, cell J7 | Raw MICP |
| MI-4 (plug 11V) CO2 column, low | 430 | ft | Table 4 | CO2 columns, cell I8 | Raw MICP |
| MI-4 (plug 11V) CO2 column, high | 470 | ft | Table 4 | CO2 columns, cell J8 | Raw MICP |
| MI-5 (plug 13V) CO2 column, low | 260 | ft | Table 4 | CO2 columns, cell I9 | Raw MICP |
| MI-5 (plug 13V) CO2 column, high | 280 | ft | Table 4 | CO2 columns, cell J9 | Raw MICP |
| MI-6 (plug 53V) CO2 column, low | 400 | ft | Table 4 | CO2 columns, cell I10 | Raw MICP |
| MI-6 (plug 53V) CO2 column, high | 430 | ft | Table 4 | CO2 columns, cell J10 | Raw MICP |
| MI-3 crack, CO2 column, low | 50 | ft | Section 3 | CO2 columns, cell I11 | Raw MICP |
| Mercury entry equal to 240 ft | 603 | psia | Section 3 | CO2 columns, cell E22 | Constants |
| MI-5 column at IFT 25 mN/m | 210 | ft | Section 3 | CO2 columns, cell E18 | Constants |
| MI-5 column at contact angle 40 degrees | 230 | ft | Section 3 | CO2 columns, cell E19 | Constants |
| Depth shift, Core 1 | 7.5 | ft | Table 6 | Depth match, cell H9 | Depth match, column C; Raw wireline |
| Depth shift, Core 2 above rubble | 9 | ft | Table 6 | Depth match, cell K10 | Depth match, column C; Raw wireline |
| Depth shift, Core 2 below rubble | 15 | ft | Table 6 | Depth match, cell W11 | Depth match, column C; Raw wireline |
| Cup volume after O-ring change | 81.7533 | cc | Section 6 | Constants, cell B7 | Raw GV runs, billet rows, column K |
| Sand B kv without the siderite band | 194 | mD | Table 1 notes | Zone calc, cell B19 | Raw SS steps |
| 5V to 6V permeability ratio | 12.5 | times | Section 6 | Zone calc, cell B34 | Raw pulse decay |
| Follow-up total | 6930 | \$ | Table 5 | Follow-up, cell H27 | Service order Appendix A |
| Last follow-up result | 2026-04-23 | date | Table 5 | Follow-up, cell C44 | Service order Appendix A, Raw mudstone drying |
| Any single plug value |   |   | Appendix A | Trace a plug, cell B4 | Pick the plug. Every step is listed |

**Sheet: Plug results**

| Results for every plug |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Wireline depth, zone, reported value. Same values as report Appendix A. Shaded rows are left out of one or more zone averages. |   |   |   |   |   |   |   |   |   |
| Plug | Zone | Wireline depth (ft) | Core depth as marked (ft) | Orient. | Porosity (%) | Grain density (g/cc) | k, slip corrected (mD) | In zone average | Call |
| 1V | UCU | 6420.9 | 6413.4 | V | 17.2 | 2.64 | 0 | Yes | Used |
| 2V | UCU | 6424.1 | 6416.6 | V | 21.9 | 2.73 | 0.0003 | No | Excluded. Dried at 105 C, clay water driven off |
| 3H | UCU | 6426.7 | 6419.2 | H | 16.7 | 2.65 | 0.0001 | Yes | Used |
| 4V | UCU | 6430 | 6422.5 | V | 16.4 | 2.64 | 0 | Yes | Used |
| 5V | UCU | 6433.8 | 6426.3 | V | 21.6 | 2.74 | 0.0003 | No | Excluded. Dried at 105 C, clay water driven off |
| 6V | UCU | 6434 | 6426.5 | V | 16.9 | 2.63 | 0 | Yes | Used |
| 7V | UCU | 6438.2 | 6430.7 | V | 16.8 | 2.63 | 0 | Yes | Used |
| 8H | UCU | 6441.9 | 6434.4 | H | 22.4 | 2.73 | 0.0009 | No | Excluded. Dried at 105 C, clay water driven off |
| 9V | UCU | 6445.6 | 6438.1 | V | 17.6 | 2.62 | 0.31 | Porosity only | Permeability excluded. Damaged plug, no valid test. Porosity kept |
| 10V | UCU | 6449.5 | 6442 | V | 22.6 | 2.73 | 0.0005 | No | Excluded. Dried at 105 C, clay water driven off |
| 11V | UCU | 6453.4 | 6445.9 | V | 18.3 | 2.64 | 0.0001 | Yes | Used |
| 12H | UCU | 6456.3 | 6448.8 | H | 19.2 | 2.63 | 0.0005 | Yes | Used |
| 13V | UCU | 6459.1 | 6451.6 | V | 19.6 | 2.62 | 0.0002 | Yes | Used |
| 14V | UCU | 6460.9 | 6453.4 | V | 24.6 | 2.73 | 0.0029 | No | Excluded. Dried at 105 C, clay water driven off |
| 15H | Sand A | 6462.8 | 6455.3 | H | 28.6 | 2.65 | 397 | Yes | Used |
| 16H | Sand A | 6464.3 | 6456.8 | H | 29.6 | 2.65 | 511 | Yes | Used |
| 17V | Sand A | 6464.9 | 6457.4 | V | 29.6 | 2.65 | 293 | Yes | Used |
| 18H | Sand A | 6465.6 | 6458.1 | H | 29 | 2.65 | 344 | Yes | Used |
| 19H | Sand A | 6467.1 | 6459.6 | H | 30.4 | 2.65 | 734 | Yes | Used |
| 20H | Sand A | 6468.7 | 6461.2 | H | 32.1 | 2.65 | 1460 | Yes | Used |
| 21H | Sand A | 6470 | 6462.5 | H | 32.1 | 2.65 | 1130 | Yes | Used |
| 22H | Sand A | 6471.6 | 6464.1 | H | 31.9 | 2.65 | 1450 | Yes | Used |
| 23H | Sand A | 6472.9 | 6465.4 | H | 31.9 | 2.65 | 1060 | Yes | Used |
| 24V | Sand A | 6473.3 | 6465.8 | V | 31.4 | 2.65 | 579 | Yes | Used |
| 25H | Sand A | 6474.4 | 6466.9 | H | 31.6 | 2.65 | 1320 | Yes | Used |
| 26H | Sand A | 6475.8 | 6468.3 | H | 32.7 | 2.64 | 1680 | Yes | Used |
| 27H | Sand A | 6477.2 | 6469.7 | H | 30.3 | 2.65 | 883 | Yes | Used |
| 28H | Sand A | 6478.7 | 6471.2 | H | 32.8 | 2.65 | 1200 | Yes | Used |
| 29H | Sand A | 6481.9 | 6472.9 | H | 33.1 | 2.64 | 1670 | Yes | Used |
| 30H | Sand A | 6483.3 | 6474.3 | H | 32.6 | 2.66 | 1100 | Yes | Used |
| 31H | Sand A | 6484.6 | 6475.6 | H | 32.3 | 2.65 | 1240 | Yes | Used |
| 32V | Sand A | 6485.1 | 6476.1 | V | 32.8 | 2.65 | 968 | Yes | Used |
| 33H | Sand A | 6486.1 | 6477.1 | H | 29.9 | 2.63 | 1020 | No | Excluded. Salt leaching step not recorded, halite left in pores |
| 34H | Sand A | 6487.4 | 6478.4 | H | 30.5 | 2.63 | 1210 | No | Excluded. Salt leaching step not recorded, halite left in pores |
| 35H | Sand A | 6488.8 | 6479.8 | H | 30.2 | 2.63 | 763 | No | Excluded. Salt leaching step not recorded, halite left in pores |
| 36H | Sand A | 6490.3 | 6481.3 | H | 32.4 | 2.65 | 1520 | Yes | Used |
| 37H | Sand A | 6491.6 | 6482.6 | H | 29.2 | 2.63 | 824 | No | Excluded. Salt leaching step not recorded, halite left in pores |
| 38V | Sand A | 6492.4 | 6483.4 | V | 32.3 | 2.65 | 1070 | Yes | Used |
| 39H | Sand A | 6493.2 | 6484.2 | H | 33.4 | 2.65 | 1510 | Yes | Used |
| 40H | Sand A | 6494.5 | 6485.5 | H | 32.6 | 2.65 | 1100 | Yes | Used |
| 41H | Sand A | 6495.9 | 6486.9 | H | 32.4 | 2.65 | 1420 | Yes | Used |
| 42H | Sand A | 6497.4 | 6488.4 | H | 33 | 2.65 | 1870 | Yes | Used |
| 43H | Sand A | 6498.8 | 6489.8 | H | 33.3 | 2.66 | 1540 | Yes | Used |
| 44V | Sand A | 6499.3 | 6490.3 | V | 30.2 | 2.65 | 521 | Yes | Used |
| 45H | Sand A | 6500.1 | 6491.1 | H | 31.1 | 2.66 | 1110 | Yes | Used |
| 46H | Sand A | 6501.7 | 6492.7 | H | 31 | 2.65 | 883 | Yes | Used |
| 47H | Sand A | 6509.9 | 6494.9 | H | 30.2 | 2.65 | 755 | Yes | Used |
| 48H | Sand A | 6511.3 | 6496.3 | H | 30.6 | 2.65 | 803 | Yes | Used |
| 49V | Sand A | 6512.1 | 6497.1 | V | 31.3 | 2.65 | 520 | Yes | Used |
| 50H | Sand A | 6512.8 | 6497.8 | H | 30.3 | 2.65 | 764 | Yes | Used |
| 51V | Baffle | 6515.2 | 6500.2 | V | 18.3 | 2.63 | 0.0003 | Yes | Used |
| 52H | Baffle | 6517.1 | 6502.1 | H | 18.9 | 2.63 | 0.0009 | Yes | Used |
| 53V | Baffle | 6518.9 | 6503.9 | V | 17.4 | 2.63 | 0.0001 | Yes | Used |
| 54V | Baffle | 6520.8 | 6505.8 | V | 18.7 | 2.62 | 0.0005 | Yes | Used |
| 55H | Sand B | 6522.9 | 6507.9 | H | 29 | 2.65 | 398 | Yes | Used |
| 56H | Sand B | 6524.2 | 6509.2 | H | 28.2 | 2.65 | 373 | Yes | Used |
| 57H | Sand B | 6525.6 | 6510.6 | H | 30.8 | 2.65 | 586 | Yes | Used |

… (15 more rows in the original file)

**Sheet: CO2 columns**

| Mercury injection entry pressure to carbon dioxide column |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry pressure is the last pressure step before mercury enters the rock. The next step up gives the upper end of the range. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Plug | Wireline depth (ft) | Zone | Mercury entry, last step before (psia) | Mercury entry, next step (psia) | CO2 entry, low (psi) | CO2 entry, high (psi) | CO2 column, low (ft) | CO2 column, high (ft) | Reported entry, low (psi) | Reported entry, high (psi) | Reported column, low (ft) | Reported column, high (ft) | Standing | Instrument auto threshold (psia) |
| MI-1 | 4V | 6430 | UCU | 2960.9 | 3226.2 | 209.209 | 227.954 | 1178.44 | 1284.03 | 209 | 228 | 1180 | 1280 | Valid | 10 |
| MI-2 | 5V | 6433.8 | UCU | 1386 | 1502.4 | 97.9309 | 106.155 | 551.63 | 597.958 | 98 | 106 | 550 | 600 | Not valid. Plug dried at 105 C | 9.9 |
| MI-3 | 9V | 6445.6 | UCU | 2113.1 | 2292.5 | 149.306 | 161.982 | 841.017 | 912.419 | 149 | 162 | 840 | 910 | Indicative. Rock between cracks in damaged plug 9V | 8.1 |
| MI-4 | 11V | 6453.4 | UCU | 1077.7 | 1172.9 | 76.1473 | 82.8739 | 428.926 | 466.816 | 76 | 83 | 430 | 470 | Valid | 10.1 |
| MI-5 | 13V | 6459.1 | UCU | 647.8 | 698.2 | 45.7718 | 49.3329 | 257.825 | 277.885 | 46 | 49 | 260 | 280 | Valid. Lowest in the UCU | 8 |
| MI-6 | 53V | 6518.9 | Baffle | 1005 | 1082.1 | 71.0105 | 76.4582 | 399.992 | 430.678 | 71 | 76 | 400 | 430 | Valid. Baffle | 8 |
| MI-3 parting | 9V | 6445.6 | UCU | 124.6 | 139.9 | 8.8039 | 9.8849 | 49.591 | 55.6804 | 9 | 10 | 50 | 60 | Crack in damaged plug, not the rock | 8.1 |
| The instrument auto thresholds of 8 to 10 psia are surface closure: mercury closing around the trim before it enters any pore. They are not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How far can the MI-5 (plug 13V) result move before it falls below 240 ft? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | IFT (mN/m) | Contact angle (degrees) | CO2 column, low (ft) | Rounded (ft) |   |   |   |   |   |   |   |   |   |   |
| Supplied values |   | 30 | 30 | 257.825 | 260 |   |   |   |   |   |   |   |   |   |   |
| IFT lower |   | 25 | 30 | 214.855 | 210 |   |   |   |   |   |   |   |   |   |   |
| Contact angle higher |   | 30 | 40 | 228.06 | 230 |   |   |   |   |   |   |   |   |   |   |
| Both |   | 25 | 40 | 190.05 | 190 |   |   |   |   |   |   |   |   |   |   |
| Mercury entry pressure equal to a 240 ft column (psia) |   |   |   | 603.013 | 603 |   |   |   |   |   |   |   |   |   |   |
| CO2 entry pressure equal to a 240 ft column (psi) |   |   |   | 42.6072 | 43 |   |   |   |   |   |   |   |   |   |   |
| IFT at which MI-5 holds exactly 240 ft (mN/m) |   |   |   | 27.9259 | 28 |   |   |   |   |   |   |   |   |   |   |
| Contact angle at which MI-5 holds exactly 240 ft (degrees) |   |   |   | 36.2785 | 36 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changes since 13 Mar**

| What moved since the 13 March release |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Final minus preliminary. The first table is by zone, the second by plug. |   |   |   |   |   |   |   |   |   |   |   |
| Zone | Porosity 13 Mar (%) | Porosity final (%) | kh 13 Mar (mD) | kh final (mD) | kv 13 Mar (mD) | kv final (mD) | Grain density 13 Mar (g/cc) | Grain density final (g/cc) | Why |   |   |
| Upper Confining Unit | 18.7 | 17.6 | 0.0005 | 0.0003 | 0.0286 | 0 | 2.64 | 2.63 | Five over-dried plugs and damaged plug 9V left out. Porosimeter corrected. kv is now a harmonic mean. |   |   |
| Sand A | 29.9 | 31.5 | 936 | 1130 | 379 | 548 | 2.64 | 2.65 | Four mudstone plugs (51V to 54V) moved out to the Baffle. Four unleached plugs left out. High-rate steps dropped from the slip fit. kv is now a harmonic mean. |   |   |
| Baffle | 29.7 | 18.3 | 421 | 0.0009 | 157 | 0.0002 | 2.65 | 2.63 | Depth correction. The 13 March "Baffle" plugs are Sand B. The real Baffle plugs are 51V, 52H, 53V and 54V. |   |   |
| Sand B | 25.3 | 29 | 299 | 435 | 109 | 15 | 2.64 | 2.65 | Depth correction brings in 55H to 61H. Porosimeter corrected. High-rate steps dropped. Siderite band weighted by thickness. |   |   |
| Plug | Depth 13 Mar (ft) | Depth final (ft) | Depth change (ft) | Zone 13 Mar | Zone final | Porosity 13 Mar (%) | Porosity final (%) | k 13 Mar (mD) | Why | k final (mD) | k change (%) |
| 1V | 6420.9 | 6420.9 | 0 | UCU | UCU | 16.1 | 17.2 | 0 | Porosimeter cup volume | 0 | 0 |
| 2V | 6424.1 | 6424.1 | 0 | UCU | UCU | 21.9 | 21.9 | 0.0003 | Left out, over-dried | 0.0003 | 0 |
| 3H | 6426.7 | 6426.7 | 0 | UCU | UCU | 15.5 | 16.7 | 0.0001 | Porosimeter cup volume | 0.0001 | 0 |
| 4V | 6430 | 6430 | 0 | UCU | UCU | 15.3 | 16.4 | 0 | Porosimeter cup volume | 0 | 0 |
| 5V | 6433.8 | 6433.8 | 0 | UCU | UCU | 21.6 | 21.6 | 0.0003 | Left out, over-dried | 0.0003 | 0 |
| 6V | 6434 | 6434 | 0 | UCU | UCU | 15.8 | 16.9 | 0 | Porosimeter cup volume | 0 | 0 |
| 7V | 6438.2 | 6438.2 | 0 | UCU | UCU | 15.7 | 16.8 | 0 | Porosimeter cup volume | 0 | 0 |
| 8H | 6441.9 | 6441.9 | 0 | UCU | UCU | 22.4 | 22.4 | 0.0009 | Left out, over-dried | 0.0009 | 0 |
| 9V | 6445.6 | 6445.6 | 0 | UCU | UCU | 16.5 | 17.6 | 0.31 | Porosimeter cup volume; permeability left out, damaged | 0.31 | 0 |
| 10V | 6449.5 | 6449.5 | 0 | UCU | UCU | 22.6 | 22.6 | 0.0005 | Left out, over-dried | 0.0005 | 0 |
| 11V | 6453.4 | 6453.4 | 0 | UCU | UCU | 17 | 18.3 | 0.0001 | Porosimeter cup volume | 0.0001 | 0 |
| 12H | 6456.3 | 6456.3 | 0 | UCU | UCU | 18 | 19.2 | 0.0005 | Porosimeter cup volume | 0.0005 | 0 |
| 13V | 6459.1 | 6459.1 | 0 | UCU | UCU | 18.4 | 19.6 | 0.0002 | Porosimeter cup volume | 0.0002 | 0 |
| 14V | 6460.9 | 6460.9 | 0 | UCU | UCU | 24.6 | 24.6 | 0.0029 | Left out, over-dried | 0.0029 | 0 |
| 15H | 6462.8 | 6462.8 | 0 | Sand A | Sand A | 28.6 | 28.6 | 337 | High-rate steps dropped | 397 | 17.8042 |
| 16H | 6464.3 | 6464.3 | 0 | Sand A | Sand A | 29.6 | 29.6 | 437 | High-rate steps dropped | 511 | 16.9336 |
| 17V | 6464.9 | 6464.9 | 0 | Sand A | Sand A | 29.6 | 29.6 | 246 | High-rate steps dropped | 293 | 19.1057 |
| 18H | 6465.6 | 6465.6 | 0 | Sand A | Sand A | 29 | 29 | 290 | High-rate steps dropped | 344 | 18.6207 |
| 19H | 6467.1 | 6467.1 | 0 | Sand A | Sand A | 30.4 | 30.4 | 630 | High-rate steps dropped | 734 | 16.5079 |
| 20H | 6468.7 | 6468.7 | 0 | Sand A | Sand A | 32.1 | 32.1 | 1280 | High-rate steps dropped | 1460 | 14.0625 |
| 21H | 6470 | 6470 | 0 | Sand A | Sand A | 32.1 | 32.1 | 987 | High-rate steps dropped | 1130 | 14.4883 |
| 22H | 6471.6 | 6471.6 | 0 | Sand A | Sand A | 31.9 | 31.9 | 1260 | High-rate steps dropped | 1450 | 15.0794 |
| 23H | 6472.9 | 6472.9 | 0 | Sand A | Sand A | 31.9 | 31.9 | 919 | High-rate steps dropped | 1060 | 15.3428 |
| 24V | 6473.3 | 6473.3 | 0 | Sand A | Sand A | 31.4 | 31.4 | 495 | High-rate steps dropped | 579 | 16.9697 |
| 25H | 6474.4 | 6474.4 | 0 | Sand A | Sand A | 31.6 | 31.6 | 1150 | High-rate steps dropped | 1320 | 14.7826 |
| 26H | 6475.8 | 6475.8 | 0 | Sand A | Sand A | 32.7 | 32.7 | 1460 | High-rate steps dropped | 1680 | 15.0685 |
| 27H | 6477.2 | 6477.2 | 0 | Sand A | Sand A | 30.3 | 30.3 | 771 | High-rate steps dropped | 883 | 14.5266 |
| 28H | 6478.7 | 6478.7 | 0 | Sand A | Sand A | 32.8 | 32.8 | 1050 | High-rate steps dropped | 1200 | 14.2857 |
| 29H | 6480.4 | 6481.9 | 1.5 | Sand A | Sand A | 33.1 | 33.1 | 1480 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1670 | 12.8378 |
| 30H | 6481.8 | 6483.3 | 1.5 | Sand A | Sand A | 32.6 | 32.6 | 959 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1100 | 14.7028 |
| 31H | 6483.1 | 6484.6 | 1.5 | Sand A | Sand A | 32.3 | 32.3 | 1080 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1240 | 14.8148 |
| 32V | 6483.6 | 6485.1 | 1.5 | Sand A | Sand A | 32.8 | 32.8 | 843 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 968 | 14.828 |
| 33H | 6484.6 | 6486.1 | 1.5 | Sand A | Sand A | 29.9 | 29.9 | 884 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped; left out, not leached | 1020 | 15.3846 |
| 34H | 6485.9 | 6487.4 | 1.5 | Sand A | Sand A | 30.5 | 30.5 | 1050 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped; left out, not leached | 1210 | 15.2381 |
| 35H | 6487.3 | 6488.8 | 1.5 | Sand A | Sand A | 29 | 30.2 | 663 | Depth: Core 2 sits 1.5 ft deeper; porosimeter cup volume; high-rate steps dropped; left out, not leached | 763 | 15.083 |
| 36H | 6488.8 | 6490.3 | 1.5 | Sand A | Sand A | 32.4 | 32.4 | 1330 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1520 | 14.2857 |
| 37H | 6490.1 | 6491.6 | 1.5 | Sand A | Sand A | 28.1 | 29.2 | 711 | Depth: Core 2 sits 1.5 ft deeper; porosimeter cup volume; high-rate steps dropped; left out, not leached | 824 | 15.8931 |
| 38V | 6490.9 | 6492.4 | 1.5 | Sand A | Sand A | 32.3 | 32.3 | 932 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1070 | 14.8069 |
| 39H | 6491.7 | 6493.2 | 1.5 | Sand A | Sand A | 33.4 | 33.4 | 1330 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1510 | 13.5338 |
| 40H | 6493 | 6494.5 | 1.5 | Sand A | Sand A | 32.6 | 32.6 | 963 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1100 | 14.2264 |
| 41H | 6494.4 | 6495.9 | 1.5 | Sand A | Sand A | 32.4 | 32.4 | 1250 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1420 | 13.6 |
| 42H | 6495.9 | 6497.4 | 1.5 | Sand A | Sand A | 33 | 33 | 1650 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1870 | 13.3333 |
| 43H | 6497.3 | 6498.8 | 1.5 | Sand A | Sand A | 33.3 | 33.3 | 1350 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1540 | 14.0741 |
| 44V | 6497.8 | 6499.3 | 1.5 | Sand A | Sand A | 30.2 | 30.2 | 446 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 521 | 16.8161 |
| 45H | 6498.6 | 6500.1 | 1.5 | Sand A | Sand A | 31.1 | 31.1 | 970 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 1110 | 14.433 |
| 46H | 6500.2 | 6501.7 | 1.5 | Sand A | Sand A | 31 | 31 | 765 | Depth: Core 2 sits 1.5 ft deeper; high-rate steps dropped | 883 | 15.4248 |
| 47H | 6502.4 | 6509.9 | 7.5 | Sand A | Sand A | 30.2 | 30.2 | 651 | Depth: Core 2 offset and 6.0 ft lost core; high-rate steps dropped | 755 | 15.9754 |
| 48H | 6503.8 | 6511.3 | 7.5 | Sand A | Sand A | 30.6 | 30.6 | 697 | Depth: Core 2 offset and 6.0 ft lost core; high-rate steps dropped | 803 | 15.208 |
| 49V | 6504.6 | 6512.1 | 7.5 | Sand A | Sand A | 31.3 | 31.3 | 445 | Depth: Core 2 offset and 6.0 ft lost core; high-rate steps dropped | 520 | 16.8539 |
| 50H | 6505.3 | 6512.8 | 7.5 | Sand A | Sand A | 30.3 | 30.3 | 662 | Depth: Core 2 offset and 6.0 ft lost core; high-rate steps dropped | 764 | 15.4079 |
| 51V | 6507.7 | 6515.2 | 7.5 | Sand A | Baffle | 17.2 | 18.3 | 0.0003 | Depth: Core 2 offset and 6.0 ft lost core; porosimeter cup volume | 0.0003 | 0 |
| 52H | 6509.6 | 6517.1 | 7.5 | Sand A | Baffle | 17.7 | 18.9 | 0.0009 | Depth: Core 2 offset and 6.0 ft lost core; porosimeter cup volume | 0.0009 | 0 |

… (20 more rows in the original file)

**Sheet: Follow-up**

| Recommended follow-up tests, cost and dates |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rates and turnaround are from service order Appendix A. Dates are live: change the start date or the drying time and they move. |   |   |   |   |   |   |   |   |   |   |   |   |
| Start date | 2026-03-30 |   |   |   |   |   |   |   |   |   |   |   |
| Laboratory closed | 2026-04-03 |   |   |   |   |   |   |   |   |   |   |   |
| Results due | 2026-04-24 |   |   |   |   |   |   |   |   |   |   |   |
| Approval limit (\$) | 7500 |   |   |   |   |   |   |   |   |   |   |   |
| Humidity drying time (calendar days) | 16 | From the drying log: all 13 plugs changed by 0.01 g or less between day 14 and day 16 |   |   |   |   |   |   |   |   |   |   |
| Service | Rate (\$ per sample) | Working days | Sets at a time |   |   |   |   |   |   |   |   |   |
| Cut plug from preserved core, with trim | 125 | 1 | 6 per day |   |   |   |   |   |   |   |   |   |
| Humidity drying, 60 C and 45% RH | 160 | to constant weight | 20 at a time |   |   |   |   |   |   |   |   |   |
| Helium porosity and grain density | 95 | 1 | 18 per day |   |   |   |   |   |   |   |   |   |
| Pulse-decay permeability | 780 | 2 | 1 at a time |   |   |   |   |   |   |   |   |   |
| Mercury injection to 60,000 psia | 690 | 2 | 1 at a time |   |   |   |   |   |   |   |   |   |
| Salt leaching, methanol | 140 | 5 | 12 at a time |   |   |   |   |   |   |   |   |   |
| Convection drying, clean sand | 35 | 2 | 40 at a time |   |   |   |   |   |   |   |   |   |
| Steady-state gas permeability | 210 | 1 | 10 per day |   |   |   |   |   |   |   |   |   |
| Sample | Wireline depth (ft) | Cut | Humidity dry | Helium | Pulse decay | Mercury | Cost (\$) | Running total (\$) | Porosity result | Permeability result | Mercury result | Why |
| 13V, second trim | 6,459.1 | 0 | 0 | 0 | 0 | 1 | 690 | 690 | - | - | 2026-03-31 | Repeats the single result that sits closest to 240 ft |
| 12H, trim | 6,456.3 | 0 | 0 | 0 | 0 | 1 | 690 | 1380 | - | - | 2026-04-02 | Third silty mudstone entry pressure, between 11V and 13V |
| PS-5 | 6,460.2-6,460.8 | 1 | 1 | 1 | 1 | 1 | 1850 | 3230 | 2026-04-20 | 2026-04-17 | 2026-04-17 | Lowest 3 ft of the UCU, many silt laminae, no valid test there now |
| PS-4 | 6,457.7-6,458.4 | 1 | 1 | 1 | 1 | 1 | 1850 | 5080 | 2026-04-16 | 2026-04-21 | 2026-04-21 | Silty mudstone just above 13V |
| PS-3 | 6,448.0-6,448.7 | 1 | 1 | 1 | 1 | 1 | 1850 | 6930 | 2026-04-16 | 2026-04-23 | 2026-04-23 | Fills a 15 ft gap with no valid permeability, and tests the same rock as damaged plug 9V |
| Total |   |   |   |   |   |   | 6930 |   |   |   |   |   |
| Left under the limit |   |   |   |   |   |   | 570 |   |   |   |   |   |
| Schedule |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Start | Finish | Note |   |   |   |   |   |   |   |   |   |
| Mercury, 13V second trim | 2026-03-30 | 2026-03-31 | Trim cut from the dry plug the same morning |   |   |   |   |   |   |   |   |   |
| Mercury, 12H trim | 2026-04-01 | 2026-04-02 |   |   |   |   |   |   |   |   |   |   |
| Cut PS-3, PS-4 and PS-5 | 2026-03-30 | 2026-03-30 | Plug and trim from each |   |   |   |   |   |   |   |   |   |
| Humidity drying, all three | 2026-03-31 | 2026-04-16 | Finish is the morning the weight is constant. Testing starts that day |   |   |   |   |   |   |   |   |   |
| Helium, PS-4 and PS-3 | 2026-04-16 | 2026-04-16 |   |   |   |   |   |   |   |   |   |   |
| Pulse decay, PS-5 | 2026-04-16 | 2026-04-17 | One instrument, so one plug at a time |   |   |   |   |   |   |   |   |   |
| Mercury, PS-5 | 2026-04-16 | 2026-04-17 |   |   |   |   |   |   |   |   |   |   |
| Helium, PS-5 | 2026-04-20 | 2026-04-20 | After pulse decay releases the plug |   |   |   |   |   |   |   |   |   |
| Pulse decay, PS-4 | 2026-04-20 | 2026-04-21 |   |   |   |   |   |   |   |   |   |   |
| Mercury, PS-4 | 2026-04-20 | 2026-04-21 |   |   |   |   |   |   |   |   |   |   |
| Pulse decay, PS-3 | 2026-04-22 | 2026-04-23 |   |   |   |   |   |   |   |   |   |   |
| Mercury, PS-3 | 2026-04-22 | 2026-04-23 |   |   |   |   |   |   |   |   |   |   |
| Last result |   | 2026-04-23 |   |   |   |   |   |   |   |   |   |   |
| Working days to spare |   | 1 |   |   |   |   |   |   |   |   |   |   |
| Working days a 4th mudstone plug would need beyond the last one |   | 2 | More than the days to spare, so three preserved plugs is the most that fits |   |   |   |   |   |   |   |   |   |
| Looked at and left out |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Cost each (\$) | Samples | Cost (\$) | Why left out |   |   |   |   |   |   |   |   |
| Releach and retest 33H, 34H, 35H, 37H | 480 | 4 | 1920 | Would move Sand A kh by about 2% and porosity by about 0.1 points |   |   |   |   |   |   |   |   |
| PS-6, full set, Baffle | 1850 | 1 | 1850 | The Baffle has 4 valid plugs that agree. Core cannot show how far it extends |   |   |   |   |   |   |   |   |
| PS-1 and PS-2, full set | 1850 | 2 | 3700 | Good plugs close by. No pulse-decay slot before 24 April |   |   |   |   |   |   |   |   |
| Plug 9V, steady-state run | 210 | 1 | 210 | Would measure the crack, not the rock |   |   |   |   |   |   |   |   |
| Plugs 2V, 5V, 8H, 10V, 14V, pulse decay again | 780 | 5 | 3900 | Over-drying cannot be assumed to reverse |   |   |   |   |   |   |   |   |

**Sheet: Trace a plug**

| Trace a plug from bench reading to reported value |   |   |   |
|---|---|---|---|
| Type or pick a plug number in the yellow cell. |   |   |   |
| Plug | 42H | Row | 47 |
| Step | Value | Unit | Where it comes from |
| DEPTH |   |   |   |
| Core depth as marked | 6488.4 | ft | Raw register, column C |
| Depth shift | 9 | ft | Depth match, best r |
| Wireline depth | 6497.4 | ft | Marked depth + shift |
| Zone | Sand A |   | Service order section 2 picks |
| POROSITY |   |   |   |
| Length | 4.965 | cm | Raw register, column E |
| Diameter | 3.789 | cm | Raw register, column F |
| Bulk volume | 55.9833 | cc | pi/4 x D^2 x L |
| Porosimeter run | 34 | run no. | Raw GV runs, column A |
| P1 | 100.993 | psig | Raw GV runs, column E |
| P2 | 59.708 | psig | Raw GV runs, column F |
| Cup volume used | 82.4 | cc | Constants. Depends on run number |
| Grain volume, gross | 40.9131 | cc | Cup volume - 60.00 x (P1/P2 - 1) |
| Wrap + screens volume | 3.42 | cc | Raw dry weights, column D |
| Grain volume, net | 37.4931 | cc | Gross - wrap |
| Dry mass, gross | 110 | g | Raw dry weights, column B |
| Wrap + screens mass | 10.54 | g | Raw dry weights, column C |
| Porosity | 33.028 | % | 100 x (1 - grain / bulk) |
| Grain density | 2.6528 | g/cc | Net mass / net grain volume |
| PERMEABILITY |   |   |   |
| Method | Steady state |   |   |
| Step 1: Pm \| kg | 19.88 | psia | 1950 |
| Step 2: Pm \| kg | 27.94 | psia | 1926 |
| Step 3: Pm \| kg | 42.24 | psia | 1904 |
| Step 4: Pm \| kg | 70.15 | psia | 1890 |
| Step 5: Pm \| kg | 88.04 | psia | 1733 |
| Step 6: Pm \| kg | 108.11 | psia | 1651 |
| Step 7: Pm \| kg | 131.41 | psia | 1589 |
| Steps used in fit | 4 |   | Slip fits, column K. Dash: pulse decay plug, k comes slip corrected from the instrument |
| k, slip corrected | 1865.34 | mD | Slip fits column L, or Raw pulse decay column B |
| REPORTED |   |   |   |
| Wireline depth | 6497.4 | ft | Plug results |
| Porosity | 33 | % | Plug results |
| Grain density | 2.65 | g/cc | Plug results |
| k, slip corrected | 1870 | mD | Plug results |
| In zone average | Yes |   | Plug results |
| Call | Used |   |   |

**Sheet: Zone calc**

| Zone averages, step by step |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| kh: arithmetic mean of horizontal plugs. kv: harmonic mean of vertical plugs. Sand B: the 0.4 ft siderite band is weighted by thickness. |   |   |   |   |   |   |   |   |   |   |
| Zone | Plugs in zone | Porosity mean (%) | n | Grain density mean (g/cc) | kh arithmetic mean (mD) | n | Sum of 1/kv (1/mD) | n | kv harmonic mean (mD) | kv arithmetic mean, for comparison (mD) |
| UCU | 14 | 17.641 | 9 | 2.6321 | 0.0003 | 2 | 152510 | 6 | 0 | 0.0001 |
| Sand A | 36 | 31.5342 | 32 | 2.6511 | 1132.43 | 26 | 0.0109 | 6 | 548.081 | 658.703 |
| Baffle | 4 | 18.3358 | 4 | 2.627 | 0.0009 | 1 | 13491.3 | 3 | 0.0002 | 0.0003 |
| Sand B, sand plugs only | 16 | 29.3961 | 16 | 2.6515 | 444.424 | 13 | 0.0154 | 3 | 194.243 | 194.466 |
| Sand B, siderite band | 2 | 12.9019 | 2 | 2.7836 | 0.9108 | 1 | 2.8685 | 1 | 0.3486 | 0.3486 |
| Sand B, thickness weighted over the cored interval |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |   |   |
| Cored interval | 19 | ft | Top of Sand B to base of core |   |   |   |   |   |   |   |
| Sand thickness | 18.6 | ft | Cored interval less the siderite band |   |   |   |   |   |   |   |
| Porosity | 29.0489 | % | Thickness-weighted mean |   |   |   |   |   |   |   |
| Grain density | 2.6543 | g/cc | Thickness-weighted mean |   |   |   |   |   |   |   |
| kh | 435.087 | mD | Layers in parallel: thickness-weighted arithmetic |   |   |   |   |   |   |   |
| kv | 15.2838 | mD | Layers in series: thickness-weighted harmonic |   |   |   |   |   |   |   |
| kv if the band is left out | 194.243 | mD | Sand plugs only |   |   |   |   |   |   |   |
| Plugs, porosity | 18 |   |   |   |   |   |   |   |   |   |
| Plugs, kh | 14 |   |   |   |   |   |   |   |   |   |
| Plugs, kv | 4 |   |   |   |   |   |   |   |   |   |
| How much do the calls matter? |   |   |   |   |   |   |   |   |   |   |
| Test | Value | Unit | Reading |   |   |   |   |   |   |   |
| Sand A porosity with the 4 unleached plugs put back | 31.3589 | % | Moves 0.2 points |   |   |   |   |   |   |   |
| Sand A kh with the 4 unleached plugs put back | 1108.43 | mD | About 2% lower |   |   |   |   |   |   |   |
| Mean kh of 5 leached neighbors (30H, 31H, 36H, 39H, 40H) | 1292.36 | mD | What the 4 plugs might read once leached |   |   |   |   |   |   |   |
| Sand A kh if all 4 read like those neighbors | 1153.75 | mD | About 2% higher. This is the most that releaching could be expected to move the zone value |   |   |   |   |   |   |   |
| UCU kv, weighted by rock type (32.0 ft massive, 10.5 ft silty) | 0 | mD | Within 10% of the plain harmonic mean |   |   |   |   |   |   |   |
| UCU kh, weighted the same way | 0.0002 | mD | Two plugs only, 3H and 12H. The plain mean is high by about 60%, inside the spread of the two plugs |   |   |   |   |   |   |   |
| UCU kv with the 5 plugs dried at 105 C put back | 0.0001 | mD | All 11 vertical plugs, including 9V |   |   |   |   |   |   |   |
| Permeability of 5V (105 C) divided by 6V (60 C, 45% RH), cut side by side | 12.5 | times | Effect of over-drying |   |   |   |   |   |   |   |
| Halite check on the 4 unleached plugs |   |   |   |   |   |   |   |   |   |   |
| Plug | Grain density (g/cc) | Halite implied (wt %) | Porosity as measured (%) | Porosity if the halite were gone (%) | Halite by X-ray (wt %) |   | Salt-free grain density: mean of 8 leached neighbors, 29H to 40H (g/cc) |   |   |   |
| 33H | 2.6342 | 2.8856 | 29.9108 | 32.3716 | 3 |   | 2.6512 |   |   |   |
| 34H | 2.6317 | 3.3073 | 30.4951 | 33.2894 | not run |   | 2.165 | Halite density (g/cc) |   |   |
| 35H | 2.6346 | 2.8042 | 30.1891 | 32.5714 | not run |   |   |   |   |   |
| 37H | 2.6318 | 3.2841 | 29.2312 | 32.0564 | 3 |   |   |   |   |   |

**Sheet: Plug calc**

| Plug calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue: bench reading. Black: formula. Green: pulled from another sheet. Rows follow the plug register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Porosity = 100 x (1 - grain volume / bulk volume). Grain density = net dry mass / net grain volume. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plug | Core | Core depth as marked (ft) | Orient. | Length (cm) | Diameter (cm) | Depth shift (ft) | Wireline depth (ft) | Zone | Bulk volume (cc) | Porosimeter run no. | Grain volume, gross (cc) | Wrap + screens volume (cc) | Grain volume, net (cc) | Dry mass, gross (g) | Wrap + screens mass (g) |
| 1V | 1 | 6413.4 | V | 4.804 | 3.794 | 7.5 | 6420.9 | UCU | 54.311 | 80 | 44.9442 | 0 | 44.9442 | 118.47 | 0 |
| 2V | 1 | 6416.6 | V | 4.74 | 3.807 | 7.5 | 6424.1 | UCU | 53.9553 | 41 | 42.144 | 0 | 42.144 | 115.18 | 0 |
| 3H | 1 | 6419.2 | H | 4.769 | 3.804 | 7.5 | 6426.7 | UCU | 54.1999 | 81 | 45.1654 | 0 | 45.1654 | 119.55 | 0 |
| 4V | 1 | 6422.5 | V | 5.097 | 3.801 | 7.5 | 6430 | UCU | 57.8363 | 82 | 48.3662 | 0 | 48.3662 | 127.62 | 0 |
| 5V | 1 | 6426.3 | V | 4.754 | 3.823 | 7.5 | 6433.8 | UCU | 54.5705 | 42 | 42.7791 | 0 | 42.7791 | 117.12 | 0 |
| 6V | 1 | 6426.5 | V | 4.792 | 3.798 | 7.5 | 6434 | UCU | 54.2896 | 83 | 45.0882 | 0 | 45.0882 | 118.57 | 0 |
| 7V | 1 | 6430.7 | V | 5.116 | 3.786 | 7.5 | 6438.2 | UCU | 57.5946 | 84 | 47.9004 | 0 | 47.9004 | 125.74 | 0 |
| 8H | 1 | 6434.4 | H | 4.855 | 3.796 | 7.5 | 6441.9 | UCU | 54.9454 | 43 | 42.6217 | 0 | 42.6217 | 116.35 | 0 |
| 9V | 1 | 6438.1 | V | 4.871 | 3.795 | 7.5 | 6445.6 | UCU | 55.0975 | 85 | 45.373 | 0 | 45.373 | 119.08 | 0 |
| 10V | 1 | 6442 | V | 4.996 | 3.775 | 7.5 | 6449.5 | UCU | 55.9173 | 44 | 43.2824 | 0 | 43.2824 | 118.05 | 0 |
| 11V | 1 | 6445.9 | V | 4.621 | 3.802 | 7.5 | 6453.4 | UCU | 52.4626 | 88 | 42.8708 | 0 | 42.8708 | 113 | 0 |
| 12H | 1 | 6448.8 | H | 4.759 | 3.78 | 7.5 | 6456.3 | UCU | 53.4059 | 89 | 43.1539 | 0 | 43.1539 | 113.42 | 0 |
| 13V | 1 | 6451.6 | V | 4.979 | 3.773 | 7.5 | 6459.1 | UCU | 55.668 | 90 | 44.7738 | 0 | 44.7738 | 117.51 | 0 |
| 14V | 1 | 6453.4 | V | 4.938 | 3.8 | 7.5 | 6460.9 | UCU | 56.0026 | 45 | 42.2314 | 0 | 42.2314 | 115.33 | 0 |
| 15H | 1 | 6455.3 | H | 5.038 | 3.775 | 7.5 | 6462.8 | Sand A | 56.3874 | 3 | 43.8237 | 3.55 | 40.2737 | 117.72 | 10.93 |
| 16H | 1 | 6456.8 | H | 4.907 | 3.798 | 7.5 | 6464.3 | Sand A | 55.5925 | 4 | 42.6051 | 3.49 | 39.1151 | 114.46 | 10.74 |
| 17V | 1 | 6457.4 | V | 4.901 | 3.786 | 7.5 | 6464.9 | Sand A | 55.1742 | 5 | 42.382 | 3.53 | 38.852 | 113.76 | 10.88 |
| 18H | 1 | 6458.1 | H | 5.091 | 3.767 | 7.5 | 6465.6 | Sand A | 56.7393 | 6 | 43.8956 | 3.6 | 40.2956 | 117.9 | 11.08 |
| 19H | 1 | 6459.6 | H | 4.944 | 3.801 | 7.5 | 6467.1 | Sand A | 56.1002 | 7 | 42.4242 | 3.38 | 39.0442 | 113.93 | 10.41 |
| 20H | 1 | 6461.2 | H | 5.024 | 3.764 | 7.5 | 6468.7 | Sand A | 55.9035 | 8 | 41.3127 | 3.36 | 37.9527 | 110.93 | 10.35 |
| 21H | 1 | 6462.5 | H | 4.878 | 3.802 | 7.5 | 6470 | Sand A | 55.3804 | 9 | 40.9092 | 3.32 | 37.5892 | 110 | 10.24 |
| 22H | 1 | 6464.1 | H | 5.108 | 3.797 | 7.5 | 6471.6 | Sand A | 57.8392 | 10 | 42.8846 | 3.51 | 39.3746 | 115.11 | 10.81 |
| 23H | 1 | 6465.4 | H | 5.093 | 3.8 | 7.5 | 6472.9 | Sand A | 57.7605 | 11 | 42.8216 | 3.49 | 39.3316 | 115.15 | 10.74 |
| 24V | 1 | 6465.8 | V | 4.875 | 3.813 | 7.5 | 6473.3 | Sand A | 55.667 | 14 | 41.6266 | 3.43 | 38.1966 | 111.79 | 10.56 |
| 25H | 1 | 6466.9 | H | 4.581 | 3.789 | 7.5 | 6474.4 | Sand A | 51.6535 | 15 | 38.7533 | 3.4 | 35.3533 | 104.24 | 10.48 |
| 26H | 1 | 6468.3 | H | 5.031 | 3.788 | 7.5 | 6475.8 | Sand A | 56.6975 | 16 | 41.5719 | 3.43 | 38.1419 | 111.37 | 10.58 |
| 27H | 1 | 6469.7 | H | 4.894 | 3.78 | 7.5 | 6477.2 | Sand A | 54.9209 | 17 | 41.9365 | 3.67 | 38.2665 | 112.57 | 11.32 |
| 28H | 1 | 6471.2 | H | 4.671 | 3.798 | 7.5 | 6478.7 | Sand A | 52.9188 | 18 | 39.0019 | 3.45 | 35.5519 | 104.97 | 10.64 |
| 29H | 2 | 6472.9 | H | 4.941 | 3.759 | 9 | 6481.9 | Sand A | 54.8339 | 19 | 40.0282 | 3.37 | 36.6582 | 107.33 | 10.39 |
| 30H | 2 | 6474.3 | H | 5.057 | 3.79 | 9 | 6483.3 | Sand A | 57.0507 | 20 | 41.8097 | 3.37 | 38.4397 | 112.6 | 10.38 |
| 31H | 2 | 6475.6 | H | 4.575 | 3.787 | 9 | 6484.6 | Sand A | 51.5314 | 21 | 38.3741 | 3.48 | 34.8941 | 103.35 | 10.73 |
| 32V | 2 | 6476.1 | V | 4.631 | 3.8 | 9 | 6485.1 | Sand A | 52.5209 | 22 | 38.804 | 3.52 | 35.284 | 104.31 | 10.85 |
| 33H | 2 | 6477.1 | H | 4.944 | 3.793 | 9 | 6486.1 | Sand A | 55.8643 | 27 | 42.6948 | 3.54 | 39.1548 | 114.05 | 10.91 |
| 34H | 2 | 6478.4 | H | 4.713 | 3.807 | 9 | 6487.4 | Sand A | 53.6479 | 28 | 40.9079 | 3.62 | 37.2879 | 109.29 | 11.16 |
| 35H | 2 | 6479.8 | H | 4.954 | 3.789 | 9 | 6488.8 | Sand A | 55.8592 | 65 | 42.3659 | 3.37 | 38.9959 | 113.14 | 10.4 |
| 36H | 2 | 6481.3 | H | 4.599 | 3.787 | 9 | 6490.3 | Sand A | 51.8017 | 29 | 38.4817 | 3.44 | 35.0417 | 103.42 | 10.59 |
| 37H | 2 | 6482.6 | H | 4.924 | 3.785 | 9 | 6491.6 | Sand A | 55.4038 | 66 | 42.7186 | 3.51 | 39.2086 | 114.02 | 10.83 |
| 38V | 2 | 6483.4 | V | 5.056 | 3.803 | 9 | 6492.4 | Sand A | 57.4314 | 30 | 42.391 | 3.49 | 38.901 | 113.7 | 10.75 |
| 39H | 2 | 6484.2 | H | 4.642 | 3.791 | 9 | 6493.2 | Sand A | 52.3965 | 31 | 38.3384 | 3.46 | 34.8784 | 103.22 | 10.66 |
| 40H | 2 | 6485.5 | H | 5.12 | 3.819 | 9 | 6494.5 | Sand A | 58.6488 | 32 | 42.8785 | 3.36 | 39.5185 | 115.22 | 10.35 |
| 41H | 2 | 6486.9 | H | 4.946 | 3.801 | 9 | 6495.9 | Sand A | 56.1229 | 33 | 41.3578 | 3.42 | 37.9378 | 110.95 | 10.53 |
| 42H | 2 | 6488.4 | H | 4.965 | 3.789 | 9 | 6497.4 | Sand A | 55.9833 | 34 | 40.9131 | 3.42 | 37.4931 | 110 | 10.54 |
| 43H | 2 | 6489.8 | H | 4.893 | 3.782 | 9 | 6498.8 | Sand A | 54.9678 | 37 | 40.1064 | 3.46 | 36.6464 | 107.99 | 10.66 |
| 44V | 2 | 6490.3 | V | 4.61 | 3.811 | 9 | 6499.3 | Sand A | 52.5858 | 38 | 40.1929 | 3.49 | 36.7029 | 108.06 | 10.74 |
| 45H | 2 | 6491.1 | H | 4.867 | 3.786 | 9 | 6500.1 | Sand A | 54.7914 | 39 | 41.1098 | 3.37 | 37.7398 | 110.77 | 10.38 |
| 46H | 2 | 6492.7 | H | 4.707 | 3.807 | 9 | 6501.7 | Sand A | 53.5796 | 40 | 40.4163 | 3.44 | 36.9763 | 108.67 | 10.6 |
| 47H | 2 | 6494.9 | H | 4.884 | 3.787 | 15 | 6509.9 | Sand A | 55.0118 | 50 | 41.8103 | 3.4 | 38.4103 | 112.14 | 10.47 |
| 48H | 2 | 6496.3 | H | 5.027 | 3.793 | 15 | 6511.3 | Sand A | 56.8021 | 51 | 42.9073 | 3.47 | 39.4373 | 115.38 | 10.69 |
| 49V | 2 | 6497.1 | V | 4.721 | 3.792 | 15 | 6512.1 | Sand A | 53.3164 | 52 | 40.0374 | 3.43 | 36.6074 | 107.59 | 10.57 |
| 50H | 2 | 6497.8 | H | 4.641 | 3.79 | 15 | 6512.8 | Sand A | 52.3576 | 53 | 39.919 | 3.44 | 36.479 | 107.27 | 10.6 |
| 51V | 2 | 6500.2 | V | 5.014 | 3.779 | 15 | 6515.2 | Baffle | 56.2378 | 91 | 45.9332 | 0 | 45.9332 | 120.6 | 0 |
| 52H | 2 | 6502.1 | H | 5.077 | 3.783 | 15 | 6517.1 | Baffle | 57.065 | 92 | 46.2938 | 0 | 46.2938 | 121.65 | 0 |
| 53V | 2 | 6503.9 | V | 4.576 | 3.8 | 15 | 6518.9 | Baffle | 51.8971 | 93 | 42.8691 | 0 | 42.8691 | 112.83 | 0 |
| 54V | 2 | 6505.8 | V | 4.908 | 3.801 | 15 | 6520.8 | Baffle | 55.6917 | 94 | 45.2503 | 0 | 45.2503 | 118.67 | 0 |
| 55H | 2 | 6507.9 | H | 5.067 | 3.8 | 15 | 6522.9 | Sand B | 57.4656 | 54 | 44.3977 | 3.57 | 40.8277 | 119.18 | 10.99 |
| 56H | 2 | 6509.2 | H | 4.894 | 3.81 | 15 | 6524.2 | Sand B | 55.7961 | 55 | 43.4828 | 3.43 | 40.0528 | 116.81 | 10.56 |

… (16 more rows and more columns in the original file)

**Sheet: Slip fits**

| Slip-corrected permeability, sand plugs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight-line fit of kg on 1/Pm. Intercept = k at infinite pressure. Slip factor b = slope / intercept. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Steps 1 to 4 (low rate) are used for friable sand. Steps 5 to 7 ran at about 15 to 35 times the flow and read low from inertial flow. The two siderite band plugs show no such break, so all 7 steps are used. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plug | First row in Raw SS steps | Last row | k, steps 1-4 (mD) | b, steps 1-4 (psi) | R2, steps 1-4 | k, all 7 steps (mD) | b, all 7 steps (psi) | R2, all 7 steps | Software value, 13 March (mD) | Steps used | k used (mD) | b used (psi) | Change from 13 March (%) |
| 15H | 5 | 11 | 397.317 | 1.7338 | 0.9988 | 337.367 | 6.5395 | 0.6777 | 337 | 4 | 397.317 | 1.7338 | 17.8982 |
| 16H | 12 | 18 | 511.317 | 1.6329 | 0.9787 | 437.327 | 6.2707 | 0.6699 | 437 | 4 | 511.317 | 1.6329 | 17.0062 |
| 17V | 19 | 25 | 292.963 | 1.6059 | 0.9998 | 245.768 | 6.9061 | 0.6613 | 246 | 4 | 292.963 | 1.6059 | 19.0906 |
| 18H | 26 | 32 | 344.033 | 1.8413 | 0.9918 | 290.058 | 7.0183 | 0.6817 | 290 | 4 | 344.033 | 1.8413 | 18.6321 |
| 19H | 33 | 39 | 734.48 | 1.2799 | 0.9722 | 629.809 | 5.6885 | 0.6497 | 630 | 4 | 734.48 | 1.2799 | 16.5842 |
| 20H | 40 | 46 | 1458.71 | 1.0646 | 0.9975 | 1276.09 | 4.8843 | 0.6393 | 1280 | 4 | 1458.71 | 1.0646 | 13.962 |
| 21H | 47 | 53 | 1131.23 | 1.1131 | 0.9771 | 986.763 | 4.9095 | 0.6345 | 987 | 4 | 1131.23 | 1.1131 | 14.6134 |
| 22H | 54 | 60 | 1448.43 | 1.0063 | 0.9895 | 1261.9 | 4.9312 | 0.6332 | 1260 | 4 | 1448.43 | 1.0063 | 14.9547 |
| 23H | 61 | 67 | 1055.22 | 1.3959 | 0.9929 | 919.104 | 5.4128 | 0.6617 | 919 | 4 | 1055.22 | 1.3959 | 14.8223 |
| 24V | 68 | 74 | 579.097 | 1.6342 | 0.9952 | 494.909 | 6.4113 | 0.6758 | 495 | 4 | 579.097 | 1.6342 | 16.9894 |
| 25H | 75 | 81 | 1320.29 | 1.1439 | 0.9958 | 1153.31 | 5.0484 | 0.652 | 1150 | 4 | 1320.29 | 1.1439 | 14.8076 |
| 26H | 82 | 88 | 1676.45 | 1.1029 | 0.9927 | 1462.69 | 5.1084 | 0.6489 | 1460 | 4 | 1676.45 | 1.1029 | 14.8252 |
| 27H | 89 | 95 | 882.777 | 1.4013 | 0.986 | 771.277 | 5.2769 | 0.6647 | 771 | 4 | 882.777 | 1.4013 | 14.4977 |
| 28H | 96 | 102 | 1201.44 | 1.3406 | 0.9983 | 1052.32 | 5.2522 | 0.6602 | 1050 | 4 | 1201.44 | 1.3406 | 14.4231 |
| 29H | 103 | 109 | 1674.85 | 1.1153 | 0.9743 | 1475.04 | 4.7776 | 0.656 | 1480 | 4 | 1674.85 | 1.1153 | 13.1652 |
| 30H | 110 | 116 | 1097.37 | 1.3645 | 0.9967 | 958.83 | 5.2597 | 0.6625 | 959 | 4 | 1097.37 | 1.3645 | 14.4289 |
| 31H | 117 | 123 | 1237.35 | 1.3136 | 0.9938 | 1084.47 | 5.134 | 0.6607 | 1080 | 4 | 1237.35 | 1.3136 | 14.5698 |
| 32V | 124 | 130 | 967.586 | 1.4645 | 0.9855 | 842.83 | 5.5147 | 0.6762 | 843 | 4 | 967.586 | 1.4645 | 14.7789 |
| 33H | 131 | 137 | 1017.03 | 1.343 | 0.9952 | 884.057 | 5.4373 | 0.6577 | 884 | 4 | 1017.03 | 1.343 | 15.0491 |
| 34H | 138 | 144 | 1205.6 | 1.1304 | 0.9875 | 1054.18 | 5.0029 | 0.6485 | 1050 | 4 | 1205.6 | 1.1304 | 14.8194 |
| 35H | 145 | 151 | 763.437 | 1.3041 | 0.9777 | 663.091 | 5.4044 | 0.6583 | 663 | 4 | 763.437 | 1.3041 | 15.1489 |
| 36H | 152 | 158 | 1516.24 | 1.1044 | 0.9937 | 1333.63 | 4.8426 | 0.6497 | 1330 | 4 | 1516.24 | 1.1044 | 14.0027 |
| 37H | 159 | 165 | 823.664 | 1.1093 | 0.9923 | 710.81 | 5.376 | 0.6361 | 711 | 4 | 823.664 | 1.1093 | 15.8459 |
| 38V | 166 | 172 | 1070.83 | 0.9875 | 0.9706 | 932.488 | 4.9033 | 0.6191 | 932 | 4 | 1070.83 | 0.9875 | 14.8957 |
| 39H | 173 | 179 | 1513.82 | 1.2345 | 0.9963 | 1329.51 | 5.0296 | 0.666 | 1330 | 4 | 1513.82 | 1.2345 | 13.8212 |
| 40H | 180 | 186 | 1096.99 | 1.3107 | 0.9874 | 962.898 | 5.0951 | 0.6608 | 963 | 4 | 1096.99 | 1.3107 | 13.9143 |
| 41H | 187 | 193 | 1424.13 | 1.1499 | 0.9667 | 1250.66 | 4.8575 | 0.6473 | 1250 | 4 | 1424.13 | 1.1499 | 13.9305 |
| 42H | 194 | 200 | 1865.34 | 0.9019 | 0.999 | 1648.74 | 4.3898 | 0.6276 | 1650 | 4 | 1865.34 | 0.9019 | 13.0507 |
| 43H | 201 | 207 | 1538.18 | 1.1505 | 0.9974 | 1345.47 | 5.0044 | 0.6539 | 1350 | 4 | 1538.18 | 1.1505 | 13.939 |
| 44V | 208 | 214 | 521.258 | 1.581 | 0.9996 | 445.669 | 6.1897 | 0.6719 | 446 | 4 | 521.258 | 1.581 | 16.874 |
| 45H | 215 | 221 | 1113.61 | 1.1426 | 0.997 | 969.979 | 5.0402 | 0.6449 | 970 | 4 | 1113.61 | 1.1426 | 14.8052 |
| 46H | 222 | 228 | 882.535 | 1.2922 | 0.9902 | 764.868 | 5.4225 | 0.6481 | 765 | 4 | 882.535 | 1.2922 | 15.3641 |
| 47H | 229 | 235 | 754.552 | 1.3115 | 0.9992 | 651.258 | 5.6357 | 0.6541 | 651 | 4 | 754.552 | 1.3115 | 15.9067 |
| 48H | 236 | 242 | 802.519 | 1.4786 | 0.9982 | 696.552 | 5.6053 | 0.6681 | 697 | 4 | 802.519 | 1.4786 | 15.139 |
| 49V | 243 | 249 | 520.489 | 1.5616 | 0.9857 | 445.025 | 6.2404 | 0.6742 | 445 | 4 | 520.489 | 1.5616 | 16.9639 |
| 50H | 250 | 256 | 763.943 | 1.4235 | 0.9989 | 661.912 | 5.6564 | 0.6678 | 662 | 4 | 763.943 | 1.4235 | 15.3992 |
| 55H | 257 | 263 | 398.415 | 1.6254 | 0.9927 | 337.38 | 6.6521 | 0.6715 | 337 | 4 | 398.415 | 1.6254 | 18.2241 |
| 56H | 264 | 270 | 372.862 | 1.8866 | 0.9998 | 317.213 | 6.7463 | 0.6941 | 317 | 4 | 372.862 | 1.8866 | 17.6222 |
| 57H | 271 | 277 | 586.254 | 1.7708 | 0.9965 | 505.232 | 6.2254 | 0.6938 | 505 | 4 | 586.254 | 1.7708 | 16.09 |
| 58V | 278 | 284 | 188.582 | 2.3415 | 0.9977 | 156.956 | 8.0491 | 0.7075 | 157 | 4 | 188.582 | 2.3415 | 20.1157 |
| 59H | 285 | 291 | 584.296 | 1.4493 | 0.987 | 500.214 | 6.0893 | 0.6613 | 500 | 4 | 584.296 | 1.4493 | 16.8591 |
| 60H | 292 | 298 | 569.329 | 1.3366 | 0.988 | 485.824 | 5.9669 | 0.651 | 486 | 4 | 569.329 | 1.3366 | 17.1458 |
| 61H | 299 | 305 | 451.642 | 1.3986 | 0.9924 | 383.377 | 6.2494 | 0.661 | 383 | 4 | 451.642 | 1.3986 | 17.9222 |
| 62H | 306 | 312 | 0.9064 | 13.5932 | 0.9998 | 0.9108 | 13.4051 | 0.9998 | 0.911 | 7 | 0.9108 | 13.4051 | -0.0234 |
| 63V | 313 | 319 | 0.3501 | 17.189 | 0.9999 | 0.3486 | 17.371 | 0.9998 | 0.349 | 7 | 0.3486 | 17.371 | -0.1093 |
| 64H | 320 | 326 | 369.375 | 1.61 | 0.9956 | 310.485 | 6.8027 | 0.6617 | 310 | 4 | 369.375 | 1.61 | 19.1531 |
| 65H | 327 | 333 | 320.71 | 1.5736 | 0.9965 | 270.298 | 6.6863 | 0.6659 | 270 | 4 | 320.71 | 1.5736 | 18.7816 |
| 66V | 334 | 340 | 203.761 | 2.1628 | 0.9964 | 169.894 | 7.7222 | 0.7019 | 170 | 4 | 203.761 | 2.1628 | 19.8595 |
| 67H | 341 | 347 | 325.978 | 2.0192 | 0.9978 | 274.782 | 7.2344 | 0.7019 | 275 | 4 | 325.978 | 2.0192 | 18.5374 |
| 68H | 348 | 354 | 403.403 | 1.6806 | 0.9917 | 342.185 | 6.7012 | 0.6831 | 342 | 4 | 403.403 | 1.6806 | 17.9541 |
| 69H | 355 | 361 | 385.162 | 1.8392 | 0.988 | 327.494 | 6.6403 | 0.6884 | 327 | 4 | 385.162 | 1.8392 | 17.7866 |
| 70V | 362 | 368 | 191.055 | 2.0387 | 0.9968 | 158.386 | 7.8103 | 0.6946 | 158 | 4 | 191.055 | 2.0387 | 20.921 |
| 71H | 369 | 375 | 648.885 | 1.6423 | 0.9957 | 558.674 | 6.1105 | 0.683 | 559 | 4 | 648.885 | 1.6423 | 16.0797 |
| 72H | 376 | 382 | 361.195 | 1.9855 | 0.9958 | 306.075 | 7.0897 | 0.7017 | 306 | 4 | 361.195 | 1.9855 | 18.0375 |

**Sheet: Depth match**

| Core gamma against wireline gamma |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each core gamma reading is compared with the log at a trial shift. Correlation coefficient r is worked out for each piece of core separately. The best shift feeds Constants. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Correlation coefficient r at each trial shift (ft, added to the depth marked on the liner) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece |   |   |   | Readings | 6.5 | 7 | 7.5 | 8 | 8.5 | 9 | 9.5 | 10 | 10.5 | 11 | 11.5 |
| Core 1 |   |   |   | 120 | 0.9789 | 0.9923 | 0.997 | 0.991 | 0.9767 | 0.963 | 0.9508 | 0.9395 | 0.9311 | 0.9255 | 0.9212 |
| Core 2, marked 6,472.0 to 6,493.5 ft (above rubble) |   |   |   | 44 | 0.3302 | 0.4589 | 0.6158 | 0.7879 | 0.9168 | 0.9643 | 0.9246 | 0.7742 | 0.5968 | 0.425 | 0.3061 |
| Core 2, marked 6,494.5 to 6,525.5 ft (below rubble) |   |   |   | 63 | -0.355 | -0.3048 | -0.2344 | -0.1523 | -0.0649 | 0.0177 | 0.0995 | 0.1775 | 0.2481 | 0.3146 | 0.3879 |
| Whole core moved as one piece (13 March method) |   |   |   | 228 | 0.7744 | 0.7909 | 0.8069 | 0.82 | 0.8293 | 0.8372 | 0.8448 | 0.8506 | 0.8559 | 0.8613 | 0.8685 |
| Why the 6.0 ft of lost core sits at the rubble, not at the base of Core 2: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The base piece of Core 2 was full diameter in the catcher with a fresh break and 14 klb overpull, so the bottom of the run was recovered (coring report, section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. The only break in Core 2 is the rubble at 22.0 ft (marked 6,494.0 ft). Drilling there, 6,494 to 6,500 ft, went to 110-140 ft/hr at 3 klb with a pump pressure drop. The caliper reads 14.4 in. at the matching log depth. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Below the rubble, marks plus 6.0 ft agree with the driller: mudstone drilled at 6,505-6,513 ft is marked 6,499-6,507 ft. The hard streak drilled at 6,521-6,522 ft is marked 6,515.1-6,515.5 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Core 2 also sits 1.5 ft deeper than Core 1. The same 1.5 ft of fill was tagged before Core 2 was cut. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Core | Core depth as marked (ft) | Core gamma (API) | Final wireline depth (ft) | Log gamma at final depth (API) | Log gamma at +6.5 ft | Log gamma at +7 ft | Log gamma at +7.5 ft | Log gamma at +8 ft | Log gamma at +8.5 ft | Log gamma at +9 ft | Log gamma at +9.5 ft | Log gamma at +10 ft | Log gamma at +10.5 ft | Log gamma at +11 ft | Log gamma at +11.5 ft |
| 1 | 6412 | 99.3 | 6419.5 | 114.156 | 116.891 | 116.782 | 114.156 | 110.475 | 105.645 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 |
| 1 | 6412.5 | 98.7 | 6420 | 110.475 | 116.782 | 114.156 | 110.475 | 105.645 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 |
| 1 | 6413 | 96.4 | 6420.5 | 105.645 | 114.156 | 110.475 | 105.645 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 |
| 1 | 6413.5 | 93.4 | 6421 | 103.48 | 110.475 | 105.645 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 |
| 1 | 6414 | 92.7 | 6421.5 | 102.636 | 105.645 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 |
| 1 | 6414.5 | 92.2 | 6422 | 101.212 | 103.48 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 |
| 1 | 6415 | 93.4 | 6422.5 | 102.661 | 102.636 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 |
| 1 | 6415.5 | 93.4 | 6423 | 104.849 | 101.212 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 |
| 1 | 6416 | 98.1 | 6423.5 | 108.695 | 102.661 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 |
| 1 | 6416.5 | 100.3 | 6424 | 110.45 | 104.849 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 |
| 1 | 6417 | 96.5 | 6424.5 | 111.704 | 108.695 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 |
| 1 | 6417.5 | 97.4 | 6425 | 109.515 | 110.45 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 |
| 1 | 6418 | 96.7 | 6425.5 | 108.942 | 111.704 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 |
| 1 | 6418.5 | 97.6 | 6426 | 106.228 | 109.515 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 |
| 1 | 6419 | 93.9 | 6426.5 | 104.541 | 108.942 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 |
| 1 | 6419.5 | 92.6 | 6427 | 101.55 | 106.228 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 |
| 1 | 6420 | 91.6 | 6427.5 | 106.495 | 104.541 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 |
| 1 | 6420.5 | 97.2 | 6428 | 109.474 | 101.55 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 |
| 1 | 6421 | 100.6 | 6428.5 | 114.681 | 106.495 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 |
| 1 | 6421.5 | 104.2 | 6429 | 120.131 | 109.474 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 |
| 1 | 6422 | 109.3 | 6429.5 | 121.099 | 114.681 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 |
| 1 | 6422.5 | 107.1 | 6430 | 120.959 | 120.131 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 |
| 1 | 6423 | 106.9 | 6430.5 | 121.668 | 121.099 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 |
| 1 | 6423.5 | 107 | 6431 | 119.314 | 120.959 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 |
| 1 | 6424 | 106.8 | 6431.5 | 120.517 | 121.668 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 |
| 1 | 6424.5 | 102.9 | 6432 | 115.605 | 119.314 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 |
| 1 | 6425 | 100.7 | 6432.5 | 112.858 | 120.517 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 |
| 1 | 6425.5 | 97.5 | 6433 | 107.253 | 115.605 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 |
| 1 | 6426 | 93.7 | 6433.5 | 106.173 | 112.858 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 |
| 1 | 6426.5 | 96.1 | 6434 | 105.745 | 107.253 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 |
| 1 | 6427 | 96.3 | 6434.5 | 108.442 | 106.173 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 |
| 1 | 6427.5 | 97.8 | 6435 | 112.559 | 105.745 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 |
| 1 | 6428 | 98 | 6435.5 | 114.245 | 108.442 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 |
| 1 | 6428.5 | 95.9 | 6436 | 113.095 | 112.559 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 |
| 1 | 6429 | 98.8 | 6436.5 | 112.072 | 114.245 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 |
| 1 | 6429.5 | 97.8 | 6437 | 109.576 | 113.095 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 |
| 1 | 6430 | 96.4 | 6437.5 | 108.781 | 112.072 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 |
| 1 | 6430.5 | 96.2 | 6438 | 109.857 | 109.576 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 |
| 1 | 6431 | 94 | 6438.5 | 111.322 | 108.781 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 |
| 1 | 6431.5 | 102.6 | 6439 | 111.367 | 109.857 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 |
| 1 | 6432 | 100.1 | 6439.5 | 111.624 | 111.322 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 |
| 1 | 6432.5 | 99.3 | 6440 | 111.795 | 111.367 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 | 109.822 |
| 1 | 6433 | 97.9 | 6440.5 | 111.14 | 111.624 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 | 109.822 | 111.357 |
| 1 | 6433.5 | 96.4 | 6441 | 110.334 | 111.795 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 | 109.822 | 111.357 | 110.13 |
| 1 | 6434 | 96.2 | 6441.5 | 107.095 | 111.14 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 | 109.822 | 111.357 | 110.13 | 103.913 |
| 1 | 6434.5 | 94.3 | 6442 | 107.748 | 110.334 | 107.095 | 107.748 | 107.65 | 107.139 | 109.679 | 109.822 | 111.357 | 110.13 | 103.913 | 102.507 |

… (182 more rows and more columns in the original file)

… (16 more sheets in the original file: Constants, Raw register, Raw core description, Raw GV runs, Raw dry weights, Raw mudstone drying, Raw cleaning, Raw SS steps, Raw SS summary, Raw pulse decay, Raw MICP, Raw MICP summary, Raw XRD, Raw wireline, Prelim 13 Mar zones, Prelim 13 Mar plugs)
