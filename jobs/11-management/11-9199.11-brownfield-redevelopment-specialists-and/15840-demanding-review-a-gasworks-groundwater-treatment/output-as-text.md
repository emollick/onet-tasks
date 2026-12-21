# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRGE\_90pct\_Review\_Memo.docx

[Open the file](output/WRGE_90pct_Review_Memo.docx) · Word document, 43 KB

**MEMORANDUM**

**To** Natalie Brooks, Project Director, Tannery Row Development Partners, LLC

**Copy** Samir Wilson, P.E., Penhallow Griggs Engineers, Inc.

**From** Carlos Yazzie, Brownfield Site Manager, Western Reserve Gas & Electric Company (WRG&E)

**Date** April 24, 2026

**Subject** Walworth Run treatment plant, 90 percent design: WRG&E determination under Exhibit G

#### 1. Determination

You can release Package A on May 4. Hold Packages B and C. The plant as designed would not meet the discharge permit for cyanide or naphthalene, and it would need an air permit that could not arrive before October 1. All of this can be corrected inside the existing building, pad, electric service and pumping rates. October 1 is still possible, but the schedule is tighter (Section 6).

| **Bid package**                | **Determination**          | **What you can do**                                                                                                                                                                                                     |
|--------------------------------|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Site and civil**          | **Concur**                 | Release May 4 as planned. No required changes.                                                                                                                                                                          |
| **B. Process equipment**       | **Do Not Concur**          | Do not release. The corrections change the treatment steps and add and resize major equipment, so Exhibit G requires us to review the revised sheets first. Nine required comments.                                     |
| **C. Electrical and controls** | **Concur with Conditions** | Release once comments 90-10, 90-11 and 90-12 are shown on the drawings. No major equipment changes in this package. In practice it goes out with Package B, because the panel and controls serve the revised equipment. |

The workbook sent with this memo holds the full comment log (23 comments: 12 required, 7 recommended, 4 observations) and the calculations. The two-sheet PDF shows the plant we would concur with.

#### 2. Why Package B cannot be released

**Most of the problems come from one table.** The design assumes water quality averaged across 14 monitoring wells, many in cleaner parts of the site. The plant will only treat water from the six extraction wells. Samples from those wells in December and February are 2 to 3 times stronger for the contaminants that matter. The report says these results arrived after the basis was set and the basis was not changed. The extraction rates are fixed, so the plant has to treat this water as it is.

The table tests the Rev. C design on the water it will pump, with no safety factor added.

| **Test**                               | **Rev. C design** | **Limit**  | **With our corrections**                   |
|----------------------------------------|-------------------|------------|--------------------------------------------|
| Cyanide at discharge (monthly average) | About 2.0 mg/L    | 0.60 mg/L  | 0.42 mg/L (0.48 at the top of the pH band) |
| Naphthalene at discharge, peak flow    | 1.4 mg/L          | 0.50 mg/L  | 0.25 mg/L or less                          |
| Air emissions, five compounds combined | 1.56 tons/year    | 1 ton/year | About 0.2 tons/year                        |
| Filter press cycles per working day\*  | 4.1               | 2          | 1.6 (1.9 at peak flow)                     |

\*With the ferric dose that cyanide removal needs. At the original dose it would still be 2.5. The corrected column uses measured values plus 10 percent, the same margin the designer used.

**Cyanide (90-02, 90-03).** 93 percent of the cyanide in the pumped water is locked to iron. Chlorine does not destroy that form. The bench test that supported chlorine used water from two wells near the old plating room, where the cyanide is nearly all the easy form. The same laboratory report shows what does work on our water: iron salt and peroxide at near-neutral pH, which turns the cyanide into a solid that settles out. The plant already has the tanks for it.

**Naphthalene (90-04, 90-05).** The air stripper was sized for water at 77 F. The wells produce water at 52 F all year, and naphthalene is much harder to strip from cold water. Benzene is still removed well below its limit. Carbon filters after the stripper solve it, and they need a stronger discharge pump.

**Air permit (90-06).** The air consultant was given emissions of 0.61 tons per year, from the wrong wells. The correct figure is 1.56, above the 1 ton exemption. A permit can take 180 days and must be in hand before construction starts; applying today would mean October 21. Carbon on the stripper exhaust keeps the plant exempt, provided it always runs and records are kept every day.

**Filter press (90-07).** Removing more iron and cyanide makes almost three times the solids. The specified press would need more than four cycles a day, and one operator can run two.

**Chemical safety (90-09).** The design stores bleach and sulfuric acid in one containment area. Mixed, they release chlorine gas. Our correction removes both chemicals.

#### 3. What to change in Package B

These are the corrections we know meet Exhibit G. You may propose others. Feed points, settings and coordinates are in the comment log.

| **Comment**  | **Change to**                                                                                                                                                                                                                                                                                                  | **Sheets**                 |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| 90-01        | Restate design influent from the extraction wells, weighted by flow: benzene 6.1, naphthalene 3.8, total cyanide 2.4, iron 33, ammonia 48, TSS 52 mg/L, at 52 F.                                                                                                                                               | BOD 3, calculations, P-101 |
| 90-02, 90-03 | Delete chlorination and acid. Feed ferric chloride at **60 mg/L as iron** and hydrogen peroxide at **15 mg/L**, at **pH 6.8** (band 6.5 to 7.0). Move T-401 and T-402 ahead of the clarifier as reaction and slow-mix tanks, in their present positions. Add transfer pumps P-401A/B, 70 gpm at 20 ft, 1.5 hp. | P-101, I-301, I-401, M-101 |
| 90-04        | Keep the ST-6 stripper. Add liquid carbon GAC-501A/B, duplex skid with two **2,000 lb** vessels, after the bag filter. Move the permit sample point to after it.                                                                                                                                               | P-101, I-501, M-101        |
| 90-05        | Discharge pump P-501: **6.5 in impeller, 95 ft, 5 hp**. Same casing and base.                                                                                                                                                                                                                                  | I-501, E-101               |
| 90-06        | Two **2,000 lb** vapor carbon boxes in series on the pad (VP-501A/B), with a **7.5 kW** duct heater. Use the two spare wall sleeves. Existing blower is enough.                                                                                                                                                | P-101, I-501, M-101, E-101 |
| 90-07        | Filter press FP-601: **8 cu ft**, 9 ft 6 in long. The 5 cu ft size is not enough.                                                                                                                                                                                                                              | I-301, M-101               |
| 90-08        | Arrange equipment as on our Sheet 2. The 6 ft x 6 ft reserved space is too small for the carbon skid. Add a hydraulic profile.                                                                                                                                                                                 | M-101                      |

**It fits.** The tallest new item needs 13 ft 2 in against 14 ft 0 in of headroom, and every working side keeps 3 ft. Demand rises from 49.2 to 59.1 kW against the 66 kW limit, and the existing panel has room.

#### 4. Conditions on Package C, and notes on Package A

**Package C.** Three conditions, all wiring, logic or panel schedule:

- **90-10. Stop the wells when the equalization tank is too full.** We asked for this at 60 percent and were told it was done. The drawing still shows only a phone alarm. At night the tank would go from alarm to overflow in 14 minutes or less, with nobody on site. Add a hard-wired stop of all six wells at 3,600 gal.

- **90-11. Replace the chlorination controls** with the pH settings, alarms and trips listed in workbook tab Controls.

- **90-12. Update the electrical schedule E-101** for the pumps and heater above. Total 59.1 kW.

**Package A.** Our concurrence does not depend on the two points below, but please settle them before May 4:

- The slab was checked for 450 lb per sq ft. The equalization tank, when full, bears at about 590. Have Samir extend the check or show a 10 ft x 10 ft pad (90-14).

- Show that the floor trench sump has no pipe to the sewer. If it has one, that becomes a required correction (90-16).

The C-series sheets were not in the set sent to us. Our concurrence does not cover anything shown only on them. Please send us a copy before release.

#### 5. Our 60 percent comments

Of our sixteen comments, eleven stay closed and four are reopened as required corrections: **4** (form of cyanide), **7** (cold water), **9** (stopping the wells) and **16** (liquid carbon).

**We withdraw comment 12.** We had said the tar, filter cake and bag filters should be classed as hazardous waste for benzene. Samir was right to disagree. Federal rules exempt manufactured gas plant waste from that test (40 CFR 261.24(a)), so no hazardous waste storage area is needed on that account. The new process makes a different filter cake, so WRG&E will test and re-profile it before the first load ships.

#### 6. What happens next

| **By**                                  | **Who**            | **Action**                                                                                                                                                                                                                  |
|-----------------------------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri, May 1                              | Tannery Row, Samir | Tell us you accept the corrections, or propose others. Send the revised influent table and P-101. Send the new emission figures to Wallace Air Compliance.                                                                  |
| Mon, May 4                              | Tannery Row        | Release Package A.                                                                                                                                                                                                          |
| Fri, May 8                              | WRG&E              | Notify the sewer authority of the changed treatment steps. The permit requires this 90 days before first discharge. A reply is due in 45 days, by June 22. **The last workable date for an October 1 discharge is July 2.** |
| Fri, May 15                             | Samir              | Send revised Package B and C sheets, with delivery times for the carbon skid, vapor boxes, heater, press and pumps.                                                                                                         |
| Fri, May 22                             | Wallace            | Get the air agency to confirm the exemption in writing, with the carbon in place.                                                                                                                                           |
| Fri, May 22 (no later than Mon, June 1) | WRG&E              | Complete our second review. Exhibit G allows ten business days. We will aim for five.                                                                                                                                       |
| From Tue, May 26                        | Tannery Row        | Release Packages B and C, once we concur and the air exemption is confirmed.                                                                                                                                                |

**October 1.** You planned to award on June 8. With the same five-week bid period, a May 26 release means a June 30 award and 13 weeks to first discharge instead of 16. A four-week bid period gives June 23 and 14 weeks. We cannot say that is enough, because the folder has no equipment delivery times. Samir can ask the vendors now; he does not need to wait for our second review. If the air agency or the sewer authority does not accept the change, October 1 is at risk, and we will tell you the day we hear.

**Cost.** Under Exhibit G you pay for the twelve required corrections. WRG&E pays for recommended items that it asks for and you accept. We have no prices, so your lender should get the figure from Samir. WRG&E will carry the added operating cost, mainly vapor carbon, which we estimate at one box every three weeks.

#### 7. What we could not confirm

- **Pump and stripper elevations.** The drawings do not give water levels. The transfer pumps and the gravity flow from clarifier to stripper depend on them. Samir must show a hydraulic profile (90-08).

- **Blower air duct.** We use both spare wall sleeves for the exhaust. The blower needs its own opening, which the drawings do not show. If there is none, tell us at once, because no new openings are allowed.

- **Cold-water stripping.** Our naphthalene figure uses the designer's own method, corrected for temperature with published constants. It is not a vendor guarantee. Samir should include a vendor projection at 52 F in the resubmittal.

- **Cyanide removal** rests on one bench series on water from EW-4, a well with more cyanide than the blend. We recommend a confirming jar test on blended water before startup, but it is not a condition (90-23).

Signed for WRG&E: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Carlos Yazzie, Brownfield Site Manager

Sent with this memo: review workbook (Excel); process flow diagram and equipment arrangement (PDF, two sheets).

## WRGE\_90pct\_Review\_Workbook.xlsx

[Open the file](output/WRGE_90pct_Review_Workbook.xlsx) · Excel workbook, 152 KB

**Sheet: Summary**

| WRG&amp;E review of the 90 percent design: results |   |   |   |   |
|---|---|---|---|---|
| Former Walworth Run Gas Works groundwater treatment plant. Submittal Rev. C, March 30, 2026. Review under Exhibit G. |   |   |   |   |
| Bid package | Determination | Release May 4? | Category A comments | What it depends on |
| A. Site and civil | Concur | Yes | 0 | Nothing. Two Category B comments (90-14, 90-16) are worth settling first. C-series sheets were not supplied (90-20). |
| B. Process equipment | Do Not Concur | No | 9 | Revised sheets and a second WRG&amp;E review (10 business days). The corrections change the treatment steps and add and resize major equipment. |
| C. Electrical and controls | Concur with Conditions | No, until the conditions are drawn | 3 | 90-10, 90-11 and 90-12 shown on I-201, I-301, I-401, I-501, G-001 and E-101. In practice it follows the Package B revision. |
| Rev. C design against its limits, on the water it will pump (no safety factor) |   |   |   |   |
| Test | Rev. C design | Limit | Result | With WRG&amp;E corrections (design influent) |
| Cyanide at discharge, month average | 1.9629 | 0.6 | FAIL | 0.42 mg/L at pH 6.8; 0.48 at pH 7.0 |
| Naphthalene at discharge, 70 gpm | 1.4379 | 0.5 | FAIL | Carbon takes 1.6 mg/L; changed at 0.25 mg/L after the lead vessel |
| Air emissions, five compounds combined | 1.5639 | 1 | FAIL | 0.17 tons/yr |
| Filter press cycles per working day, at the ferric dose cyanide needs | 4.06 | 2 | FAIL | 1.6 at 58 gpm; 1.9 at 70 gpm (8 cu ft) |
| P-501 head at 70 gpm once carbon is added | 73.595 | 60 | FAIL | 95 ft available, 84 ft needed at worst |
| Electrical demand | 49.2 | 66 | PASS | 59.1 kW |
| Blower pressure | 23.5 | 32 | PASS | 30.5 in. w.c. at 900 cfm |
| Comment count |   |   |   |   |
| Category | Package A | Package B | Package C | Total |
| A, required | 0 | 9 | 3 | 12 |
| B, recommended | 2 | 6 | 0 | 7 |
| C, observation | 1 | 2 | 1 | 4 |
| 90-14 covers Packages A and B and is counted in both columns, once in the total. |   |   |   |   |
| Tabs |   |   |   |   |
| Comment log | 23 comments with category, location and correction |   |   |   |
| 60 pct status | Status of the sixteen earlier comments |   |   |   |
| Controls | Setpoints and interlocks to show on the P&amp;IDs |   |   |   |
| Influent to Arrangement | Calculations. Blue = entered, black = formula, green = from another tab |   |   |   |
| Alternatives | Equipment checked and ruled out |   |   |   |
| Schedule | Dates, by formula |   |   |   |
| Lab data | All laboratory results; Influent reads from here |   |   |   |
| What we assumed |   |   |   |   |
| 1. Compound constants, chemical densities, chlorine-ammonia ratio and carbonate chemistry are from general references, not the submittal. |   |   |   |   |
| 2. Carbon loading (5 percent liquid, 10 percent vapor) and 90 percent vapor capture are WRG&amp;E planning figures. They affect change-out frequency, not equipment selection. |   |   |   |   |
| 3. CL-301 and AS-501 nozzle elevations are not in the submittal. P-401A/B and the 12 in fall to AS-501 depend on them (90-02, 90-08). |   |   |   |   |
| 4. B-501 supply air is taken to have its own wall opening, because M-101 calls the two sleeves spare (90-08). |   |   |   |   |
| 5. Equipment prices and delivery times are not in the submittal. |   |   |   |   |

**Sheet: Comment log**

| 90 percent comment log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Category A = required, B = recommended, C = observation (Exhibit G-4). One row per comment. Filter on any column. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Cat. | Package | Where in the submittal | Subject | Comment | Why it is in this category | Correction: change it to | Sheets to revise | Changes treatment steps or major equipment? (G-3 test) | Calculation tab | Who pays (G-6) | 60% comment |
| 90-01 | A | B | BOD Sec. 3, Table 3-1 (pp. 2-3); PG-CALC-011 tab Basis B12:D28; P-101 stream table | Design influent uses the wrong wells | The design influent is the plain average of 14 monitoring wells across the site. The plant will treat water from extraction wells EW-1 to EW-6 only. Weighted by the Lakemont pumping rates, the December 2025 and February 2026 wellhead samples give benzene 5.6, naphthalene 3.5, total cyanide 2.2, … | Permit. The process, air and solids sizing all rest on this table. Comments 90-02 to 90-07 follow from it. | Replace Table 3-1 and tab Basis with the flow-weighted extraction well averages, times your own 1.1 factor, to two significant figures: benzene 6.1, toluene 1.6, ethylbenzene 0.65, xylenes 1.3, naphthalene 3.8, total cyanide 2.4, ammonia 48, sulfide 3.3, dissolved iron 33, manganese 1.5, arsenic … | BOD 3 to 9; PG-CALC-011 all tabs; P-101 stream table | No (basis only) | Influent | Developer | 3 |
| 90-02 | A | B | BOD Sec. 4.3 (p. 3); I-401; P-101 T-401/T-402; PG-CALC-011 tab Cyanide B4:B7 | Chlorination will not remove this cyanide | 93 percent of the cyanide in the pumped water is bound to iron (total 2.2 mg/L, available 0.15 mg/L). Alkaline chlorination destroys only the available part. Bench Series A used water from MW-3 and MW-11, by the old plating room, where 92 percent of the cyanide is available, so its 93 percent … | Permit, Part 1 (cyanide, total) and 2.5 (chlorine) | Delete chlorination: hypochlorite tote, caustic feed to pH 10.5, sulfuric acid drum, P-412, AIT-402 and AIT-403. Remove the cyanide as an iron-cyanide solid. Feed ferric chloride 60 mg/L as Fe plus hydrogen peroxide 15 mg/L at pH 6.8 (band 6.5 to 7.0). Bench Series C gave 0.27 to 0.44 mg/L filtered … | P-101, I-301, I-401, M-101; BOD 4, 4.2, 4.3, 7; PG-CALC-011 tab Cyanide | Yes: type and order of steps; adds pumps | Cyanide; Chemicals | Developer | 4 |
| 90-03 | A | B | BOD Sec. 4.2 (p. 3) and Sec. 7 (p. 4); I-301 note 1 and AIT-301; P-101 CL-301 | Clarifier pH and ferric dose | At pH 9.0 and 15 mg/L ferric, Ridgeline measured 3.2 of 3.4 mg/L cyanide still in solution. The clarifier as designed takes out almost none. At pH 6.5 to 7.0 without an oxidant, 22 to 30 mg/L of iron stays dissolved and would foul the stripper (feed limit 1.0 mg/L). Both the low pH and the peroxide … | Permit (cyanide, total); stripper feed limit of 1.0 mg/L iron | Ferric: 60 mg/L as Fe. P-311 stays at 1.5 gph; it needs 1.06 gph at 58 gpm and 1.28 at 70. Do not use 90 mg/L: it needs 1.92 gph and overloads the press at peak flow. Do not use 30: cyanide stays at 0.79 to 1.0 mg/L.<br>Caustic: one feed point at T-401, pH set point 6.8 on AIT-401. P-312 stays at … | I-301, I-401, P-101; BOD 4.2 and 7; PG-CALC-011 tab Cyanide | Yes: part of 90-02 | Cyanide; Chemicals | Developer | 4 |
| 90-04 | A | B | BOD Sec. 4.4, Table 4-1 (pp. 3-4); PG-CALC-011 tab Stripper B7 and B15; Vendor data p. 1, TW-11874 | Stripper sized for warm water; naphthalene over the limit | The stripper calculation and Traywell's projection are both at 77 F. The wells run at 52 F (11 C), year round. Naphthalene's tendency to leave the water falls by almost two thirds at that temperature. Removal drops from 97 to about 67 percent at 58 gpm and 58 percent at 70 gpm. With measured … | Permit, Part 1 (naphthalene 0.50 mg/L) | Keep AS-501 (ST-6). Add GAC-501A/B, Carbotrace duplex skid with two 2,000 lb vessels in lead-lag, 11 ft 0 in x 5 ft 6 in x 9 ft 2 in, after BF-501. It is rated to 90 gpm and gives 7.6 min of contact per vessel at 70 gpm. It needs 13 ft 2 in with filling clearance, under the 14 ft 0 in trusses. … | P-101, I-501, M-101; BOD 4.4 and Table 4-1; PG-CALC-011 tab Stripper | Yes: adds a treatment step and major equipment | Stripper | Developer | 7, 16 |
| 90-05 | A | B | BOD Sec. 8 (p. 4); I-501 P-501; PG-CALC-011 tab Hydraulics B6:B8; Vendor data Sec. 6 | P-501 cannot push through the carbon | P-501 is picked for 60 ft with 8 ft in hand. The carbon skid adds about 22 ft when the lead vessel is due for change (7 psi) with a clean lag vessel (2.5 psi), and 32 ft with both vessels at 7 psi. Total needed is 74 to 84 ft. | Permit. Without this the carbon in 90-04 cannot run at 70 gpm. | Change P-501 to the 6.5 in impeller: 70 gpm at 95 ft, 5 hp, 3.4 kW. Same casing and base. 11 ft remains in hand with both vessels at 7 psi and the bag filter at 15 psi. | I-501, E-101; BOD 8; PG-CALC-011 tab Hydraulics | Yes: resizes equipment | Hydraulics | Developer |   |
| 90-06 | A | B | BOD Sec. 5 (p. 4); PG-CALC-011 tab Air B9:D9; P-101 note 2; Air agency call notes 3/13/2026, items 1 to 4 | Untreated off-gas would need an air permit | With the extraction well results the stripper releases 8.6 lb/day and 1.56 tons per year of hazardous air pollutants, not 3.4 and 0.61. The daily test (10 lb) is met at normal flow. The annual test (1 ton per year combined) is not, even if the naphthalene that stays in the cold water is left out … | Air permit not planned for; Fixed Constraint (October 1) | Add two Carbotrace VP-2000 boxes in series, VP-501A/B, on the outdoor pad (5 ft x 5 ft x 7 ft 6 in each, under the 8 ft limit). Add duct heater DH-501, 7.5 kW, 480 V, ahead of them, to bring the off-gas from saturated 52 F to about 78 F and 40 percent humidity. Route the gas out through one spare … | P-101, I-501, M-101, E-101; BOD 5; PG-CALC-011 tab Air | Yes: adds off-gas treatment | Air | Developer | 10 |
| 90-07 | A | B | BOD Sec. 6 (p. 4); I-301 FP-601; PG-CALC-011 tab Solids B3:B15; Vendor data Sec. 3 | Filter press too small | With the measured iron and the ferric dose needed for cyanide, dry solids rise from 56 to about 152 lb/day (160 on the corrected basis). That is 224 lb for each working day and 4.3 press cycles with the 3 cu ft press. One operator can run two. Even at the Rev. C dose of 15 mg/L, the measured iron … | Fixed Constraint (one operator, one shift, Monday to Friday) | Change FP-601 to the 8 cu ft Corliss 630 mm long-frame press, 9 ft 6 in x 3 ft 0 in. It needs 1.6 cycles per working day at 58 gpm and 1.9 at 70. The same feed pump and air supply serve it. The 5 cu ft press needs 2.6 cycles and is not enough. Keep the southwest corner at X 4.0, Y 4.0; 3 ft 3 in … | I-301, P-101, M-101; BOD 6 and 9; PG-CALC-011 tab Solids | Yes: resizes major equipment | Solids | Developer | 8 |
| 90-08 | A | B | M-101 plan, pad and schedule; BOD Sec. 4.4 last paragraph (p. 4) | Arrangement does not fit the equipment needed | The 6 ft x 6 ft reserved space cannot take the 11 ft 0 in x 5 ft 6 in carbon skid. M-101 also does not show the stack, the stripper air duct or the wall opening it uses. | Fixed Constraint (building, pad, access) | Arrange as on Sheet 2 (coordinates in tab Arrangement). GAC-501 at X 27.0, Y 17.0. CF-401 cut to 4 ft x 4 ft at X 20.0, Y 17.0. CF-301 moved 1 ft east to X 41.0, Y 18.0. P-401A/B (4 ft x 2 ft skid) at X 27.5, Y 25.75. VP-501A/B on the pad at X 17.0, Y 0.5 and 8.5. OWS-101, T-201, P-201A/B, CL-301, … | M-101; new hydraulic profile | Yes: follows 90-02, 90-04, 90-06 and 90-07 | Arrangement | Developer | 8, 16 |
| 90-09 | A | B | BOD Sec. 7 (p. 4); I-401; M-101 CF-401 | Bleach and acid in one containment area | CF-401 holds 275 gal of hypochlorite and 55 gal of 50 percent sulfuric acid in one containment. A double leak or a misconnected hose would release chlorine gas inside the building. | Operator safety | Solved by 90-02, which removes both chemicals. If the Developer proposes another process that keeps them, put each in its own containment at opposite ends of the building. | I-401, M-101; BOD 7 | No (solved by 90-02) |   | Developer | 11 |
| 90-10 | A | C | I-201 LSHH-201, setpoint table and note 1; G-001 general note 5; BOD Sec. 4.1 (p. 3) | High-high level in T-201 does not stop the wells | The response to 60 percent comment 9 says LSHH-201 now stops EW-1 to EW-6. I-201 does not show it. LSHH-201 only dials the operator, WP-1 is a stand-alone panel that follows well level, and G-001 note 5 says an interlock not shown is not in the work. If the blower or filter trips at night, P-201A/B … | Permit 2.4 (overflow to a drain); operator and public risk; Fixed Constraint (unattended operation) | Add hard-wired interlock I-3: LSHH-201 at 3,600 gal stops all six well pumps at WP-1. It must act in both Hand and Auto, use a contact that opens on high level or loss of power, and need a manual reset. Keep LAHH-201 to the autodialer. Wire from CP-1 to WP-1. Revise the setpoint table and delete … | I-201, E-101; BOD 4.1 | No | Equalization | Developer | 9 |
| 90-11 | A | C | I-301, I-401 and I-501 instruments and setpoints; G-001 note 5 | Controls for the corrected process | The pH, ORP and chlorine controls on I-301 and I-401 are for the process being removed. The corrected plant also needs trips so that a fault at night stops flow instead of sending out untreated water. Rev. C has no trip if P-501 fails: the stripper sump would overflow and T-201 would not alarm. | Permit (cyanide, naphthalene); permit 2.4; unattended operation | Show on the P&amp;IDs and setpoint table (full list in tab Controls):<br>AIT-401: set 6.8. Alarm below 6.5 or above 7.0. Below 6.0 or above 7.5 for 10 min stops P-201A/B (I-8).<br>LSHH-501, stripper sump: stops P-201A/B (I-4).<br>LSHH-402, 8 ft 0 in: stops P-201A/B (I-5).<br>PDIT-502, carbon skid: … | I-301, I-401, I-501, G-001 | No (instruments and logic only) | Controls | Developer | 6 |
| 90-12 | A | C | E-101 demand table and panel schedule | Electrical loads for the corrected equipment | E-101 carries 49.2 kW for the Rev. C equipment. The corrected plant runs at about 59.1 kW. That is inside the 66 kW limit with 6.9 kW to spare, and the existing panel has room. | Fixed Constraint (66 kW) must be shown to be met | Revise E-101: P-501 from 2.0 to 3.4 kW. Add DH-501, 7.5 kW, on spare 3P-15A. Add P-401A/B, one duty, 1.0 kW, one on spare 3P-15A and one on spare 3P-20A. Move P-501 (5 hp) to the other spare 3P-20A. P-411 peroxide reuses the hypochlorite pump circuit; delete P-412. Total 59.1 kW. The old P-501 … | E-101 | No (loads and breakers only) | Electrical | Developer | 14 |
| 90-13 | B | B | I-301 T-601 and LAH-601; PG-CALC-011 tab Solids A17:B19 | Sludge storage over long weekends | At 3 percent solids the corrected plant makes about 640 gal/day of sludge. T-601 holds 3.1 days: enough for a normal weekend, not for a three-day one. The bench sludge settled to well under 1 percent in 30 minutes, so 3 percent depends on thickening in T-601. LAH-601 does not reach the autodialer. | Reliability | Add three 2 in decant valves on T-601 at 4, 6 and 8 ft, piped to T-201. Send LAH-601 to the autodialer at 1,800 gal. Start each weekend with T-601 empty. | I-301 | No | Solids | WRG&amp;E if accepted |   |
| 90-14 | B | A, B | G-001 note 3; Vendor data Sec. 7; M-101 schedule | Slab check is below full-tank loads | The slab is noted as checked for 450 lb per sq ft. Full of water, T-201 bears at about 590 lb per sq ft on its own footprint, T-601 at 500 and T-401/T-402 at 440 before tank weight. We do not say the slab is inadequate. The check does not cover these loads. | Reliability. Nothing in the file shows a failure. | State the slab check at 600 lb per sq ft, or spread the load on pads: 10 ft x 10 ft x 6 in under T-201 (about 430 lb per sq ft with pad), 8 ft x 8 ft under T-601, 7 ft x 7 ft under T-401 and T-402. The T-201 pad is in Package A, so settle this before May 4. | C-series pad detail; G-001 note 3 | No | Arrangement | WRG&amp;E if accepted |   |
| 90-15 | B | B | BOD Sec. 7 (p. 4); M-101 CF-301 | Ferric and caustic share one containment | Ferric chloride is strongly acidic. Mixed with 25 percent caustic in the same sump it gives off heat and splatters. | Reliability and housekeeping. No toxic gas forms. | Put a divider wall in the CF-301 containment. Each side to hold at least 303 gal (110 percent of 275 gal), which is about 2 ft 1 in deep on half of the 8 ft x 5 ft footprint. | I-301, M-101 | No |   | WRG&amp;E if accepted | 13 |
| 90-16 | B | A | I-201 note 3; BOD Sec. 10 Package A (p. 5) | Where the trench sump drains | T-201 overflow, and any washdown, goes to the floor trench and then the trench sump. No sheet we have shows where the sump discharges. | Reliability. If the sump has a pipe to the sewer, this becomes Category A (permit 2.3 and 2.4). | Show the sump with no gravity outlet and no connection to the sewer lateral. Contents are to be pumped back to T-201 by the operator. | C-series; I-201 | No |   | WRG&amp;E if accepted | 9 |
| 90-17 | B | B | BOD Sec. 10 package table (p. 5) | Gaps in the package scopes | P-201A/B are in no package. "Clarifier and everything downstream" no longer describes Package B once T-401 and T-402 come before the clarifier. | Avoids a bid gap | Define Package B as "everything from the T-201 outlet valve to the sewer lateral connection, including P-201A/B, chemical feed, solids handling, GAC-501, VP-501A/B, DH-501 and the stack". | BOD 10 | No |   | No cost |   |
| 90-18 | B | B | BOD Sec. 9 (p. 5); Ridgeline p. 2, Sec. 6 | Residuals table and waste profiles are out of date | Cake rises from 3.4 to about 9.7 wet tons per month and will carry the cyanide taken out of the water, roughly 1 percent of the dry solids. The reactive cyanide result came from a pH 9 sludge that had captured almost no cyanide. Spent vapor and liquid carbon are not listed. | Reliability. WRG&amp;E is the generator and must hold correct profiles. | Revise the table: cake 9.7 wet tons per month. Add spent vapor carbon (about 2,000 lb every 3 weeks) and spent liquid carbon (about 2,000 lb every 3 to 4 months). Mark both carbon figures as estimates for Carbotrace to confirm. WRG&amp;E will test the first cake for reactive cyanide and sulfide and … | BOD 9 | No | Solids; Air | WRG&amp;E | 12 |
| 90-19 | C | B | BOD Sec. 9 (p. 5); 60 percent comment 12 | Waste classification: WRG&amp;E withdraws comment 12 | The Penhallow Griggs response was right. Federal rule 40 CFR 261.24(a) excludes manufactured gas plant waste from the TCLP toxicity test, so TCLP benzene above 0.5 mg/L does not make these streams D018. No 90 day storage area is needed. The other hazard tests (ignitability, corrosivity, reactivity) … |   | None. No change to BOD Sec. 9 on this point. | None | No |   |   | 12 |
| 90-20 | C | A | G-001 index, C-series | C-series sheets were not in the submittal | G-001 lists the C-series as issued separately. We did not receive them. Our concurrence with Package A rests on I-201, M-101 and BOD Sec. 10 and does not cover anything shown only on the C-series. |   | None required. Please send a set for our file before release. | None | No |   |   |   |
| 90-21 | C | C | I-201 setpoint table; I-501 note 1 and PDIT-501; I-201 LSL-101 | Tag mismatches | The bag filter switch is PSH-501 in the I-201 table and the I-501 note, and PDIT-501 on the I-501 drawing. LSL-101 is described as "oil layer at 6 in", which is an interface level, not a low level. |   | None required. | None | No |   |   | 1 |
| 90-22 | C | B | Vendor data Sec. 4 and 5 | Operating cost of carbon | WRG&amp;E expects to change a vapor carbon box about every three weeks. This is our estimate at 10 percent loading, not a vendor figure. It is an operating cost we accept in place of an air permit. |   | None required. | None | No | Air |   |   |
| 90-23 | B | B | Ridgeline p. 1 Sec. 2 and p. 2 Series C; BOD Sec. 4.2 and 4.3 (p. 3) | Confirm the new dose on blended water | Series C was run on water from EW-4 alone. It is stronger than the blend, so we take it as the safe side, but no jar has been run on the actual mix. | Reliability. Not a condition: the bench result passes with margin. | Run jars on EW-1 to EW-6 water mixed 8:11:9:13:12:5 by volume, unpreserved, at 11 C: ferric 50, 60 and 70 mg/L as Fe, peroxide 15 mg/L, pH 6.5, 6.8 and 7.0. Measure total cyanide filtered and unfiltered, dissolved iron, reactive cyanide on the solids, and solids after 24 h of thickening. Results … | None | No | Cyanide | WRG&amp;E if accepted | 4 |

**Sheet: 60 pct status**

| Where WRG&amp;E's sixteen comments on the 60 percent set now stand |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exhibit G-2: a closed comment may be reopened if the response was not carried into the documents, and WRG&amp;E may withdraw its own comments. |   |   |   |   |   |   |   |
| No. | Document | WRG&amp;E comment, 12/19/2025 | Designer response, 3/30/2026 | Designer status | WRG&amp;E status now | Reason | 90% comment |
| 1 | G-001 | Use WRG&amp;E standard tag prefixes. | Tags changed on all sheets. | Closed | Closed | Tags on the eight sheets follow one system. Two small mismatches are noted in 90-21. | 90-21 |
| 2 | P-101 | Add a sample tap after each treatment step. | Added. See P-101, SC-1 to SC-5. | Closed | Closed | SC-1 to SC-5 are shown on P-101 and the P&amp;IDs. Two taps are added with the carbon (90-04). | 90-04 |
| 3 | BOD 3 | Why are the data from 2019 left out? | Those wells were removed in the 2021 tar excavation. Only current wells are used. | Closed | Closed | Explanation accepted. The wells removed in 2021 do not represent present water. The wells now used are a separate problem (90-01). | 90-01 |
| 4 | BOD 4.3 | Purifier waste sites usually have more than one form of cyanide. What form is this? | Total cyanide is used as the design value. Total includes all forms, so the design is conservative. | Closed | Reopened, Category A | The question was not answered. "Total includes all forms" is true of the test, not of the treatment. The lab data show 93 percent of the cyanide in the pumped water is iron-bound, and chlorination does not destroy that form. | 90-02, 90-03 |
| 5 | BOD 4.2 | Confirm the clarifier is not overloaded at 70 gpm. | 0.23 gpm per sq ft against a limit of 0.25. | Closed | Closed | Checked: 70 / 300 = 0.233 gpm per sq ft, limit 0.25. With press filtrate returning during a cycle it is about 0.245. |   |
| 6 | I-501 | Add low flow switch on stripper air, to stop the feed pump. | Added. FSL-501 stops P-201A/B. | Closed | Closed | Carried out. FSL-501 and interlock I-1 are shown on I-501 and in the I-201 setpoint table at 600 cfm. | 90-11 |
| 7 | BOD 4.4 | Our water comes out of the ground cold. Is the stripper good for that? | Manufacturer's projection TW-11874 is attached to the vendor data and shows the limit is met. | Closed | Reopened, Category A | The projection cited is for water at 77 F. The wells are at 52 F. It does not answer the comment, and at 52 F the naphthalene limit is not met. | 90-04 |
| 8 | M-101 | Show 3 ft access at the filter press. | Dimension added. | Closed | Closed | The dimension is shown (5 ft 7 in to T-601). With the longer 8 cu ft press it becomes 3 ft 3 in, still above 3 ft. | 90-07, 90-08 |
| 9 | I-201 | T-201 will overflow at night if the discharge side trips and the wells keep running. High-high level must stop the wells. | Agreed. LSHH-201 now stops EW-1 through EW-6. See I-201. | Closed | Reopened, Category A | The response says LSHH-201 stops the wells. I-201 shows an alarm to the autodialer only, and G-001 note 5 excludes interlocks that are not shown. Not carried into the documents. | 90-10 |
| 10 | BOD 5 | Who talks to the air agency? | Wallace Air Compliance. Call held 03/12/2026, notes attached. | Closed | Closed | Question answered: Wallace made the call. The numbers given to the agency were too low and must be resent. | 90-06 |
| 11 | I-401 | Show containment at the hypochlorite tote. | Shown, 110 percent of tote volume. | Closed | Closed, superseded | BOD Sec. 7 gives 110 percent containment; I-401 does not draw it, although the response says it does. The hypochlorite tote is now removed. The same 110 percent applies to the peroxide drums. | 90-03, 90-09 |
| 12 | BOD 9 | Tar, filter cake and bag filters are all over 0.5 mg/L benzene by TCLP. They should be listed as D018 hazardous waste, with a 90 day storage area. | Not agreed. The streams are correctly described. No change made. | Open | Withdrawn by WRG&amp;E | The designer is correct. Manufactured gas plant waste is excluded from the TCLP toxicity test, so these streams are not D018 and no 90 day storage area is needed (Exhibit G-2). | 90-19, 90-18 |
| 13 | BOD 7 | Is there enough containment for the caustic tote? | Yes, 310 gal at CF-301. | Closed | Closed | Checked: 110 percent of 275 gal is 303 gal; 310 gal is provided. We suggest a divider between ferric and caustic. | 90-15 |
| 14 | E-101 | Show spare breakers. | Four spares shown. | Closed | Closed | Four spares are shown on E-101. The corrections use all four and free the old P-501 breaker. | 90-12 |
| 15 | BOD 2 | Is 70 gpm inside the permit? | Yes. 100,800 gpd against 105,000 gpd. | Closed | Closed | Checked: 70 gpm is 100,800 gpd against 105,000 gpd. |   |
| 16 | BOD 4.4 | Please carry a price for liquid carbon as a bid alternate. | Not needed to meet limits. Space is held for the future. | Closed | Reopened, Category A | The liquid carbon is needed to meet the naphthalene limit at 52 F. It is now base-bid equipment, not an alternate. The 6 ft x 6 ft reserved space is too small for it. | 90-04, 90-08 |
| Count |   | Status |   |   |   |   |   |
| 11 |   | Closed |   |   |   |   |   |
| 4 |   | Reopened |   |   |   |   |   |
| 1 |   | Withdrawn |   |   |   |   |   |

**Sheet: Controls**

| Setpoints and interlocks for the concurred plant |   |   |   |   |   |
|---|---|---|---|---|---|
| Replaces the I-201 setpoint table. Required under 90-10 and 90-11. |   |   |   |   |   |
| Loop | Service | Setting | Action | Interlock | Status |
| LIT-201 | T-201 level | 200 to 3,200 gal | Sets P-201A/B speed. Stops pumps at low level. |   | As Rev. C |
| LSH-201 | T-201 high level | 3,200 gal | LAH-201 to autodialer. |   | As Rev. C |
| LSHH-201 | T-201 high-high level | 3,600 gal | Stops EW-1 to EW-6 at WP-1, in Hand and in Auto. Hard wired, opens on high level or loss of power, manual reset. LAHH-201 to autodialer. | I-3 | New |
| AIT-401 | T-401 pH | Set 6.8. Alarm below 6.5, above 7.0 (10 min delay) | Controls caustic pump P-312. Alarm to autodialer. |   | Changed (was 10.5) |
| AIT-401 | T-401 pH, trip | Below 6.0 or above 7.5 for 10 min | Stops P-201A/B. | I-8 | New |
| AIT-301 | CL-301 pH | 6.8 | Check meter. Alarm if more than 0.5 from AIT-401. |   | Changed (was 9.0) |
| FIT-201 | Plant feed flow | Pace | Paces P-311 (60 mg/L as Fe), P-411 (15 mg/L peroxide) and P-312. |   | Changed |
| LIC-402 | T-402 level | 7 ft 1 in (1,500 gal) | Sets P-401A/B speed. Standby starts on duty pump fault. |   | New |
| LSHH-402 | T-402 high-high level | 8 ft 0 in above tank floor (about 1,690 gal) | Stops P-201A/B. Alarm to autodialer. | I-5 | New |
| FSL-501 | Stripper air flow | 600 cfm | Stops P-201A/B. Alarm to autodialer. | I-1 | As Rev. C, add alarm |
| LSHH-501 | Stripper sump high-high | 6 in above LIC-501 control level, or Traywell maximum sump level if lower | Stops P-201A/B. Alarm to autodialer. | I-4 | New |
| PDIT-501 | Bag filter | Alarm 15 psi, trip 20 psi | Stops P-201A/B at 20 psi. | I-2 | As Rev. C, add alarm |
| PDIT-502 | Carbon skid GAC-501 | Alarm 7 psi across lead vessel. Trip 14 psi across skid | Alarm: change lead vessel. Trip: stops P-201A/B. | I-6 | New |
| TIC-502 | Off-gas after DH-501 | 78 F. Low alarm 70 F | Controls DH-501. |   | New |
| TSHH-502 | Off-gas after DH-501 | 120 F, or FSL-501 tripped | Turns DH-501 off. | I-7 | New |
| P-201A/B | Plant feed stopped | Any stop | Stops P-311, P-312 and P-411. | I-9 | New |
| LAH-601 | T-601 sludge level | 1,800 gal | Alarm to autodialer (recommended, 90-13). |   | Category B |
| CP-1 | Daily air-control record | Every day, weekends included | Logs B-501 run time, FSL-501 air flow and TIC-502 temperature. Operator adds the VOC reading between VP-501A and VP-501B each working day. |   | New |
| AIT-402, AIT-403, P-412 | Chlorination ORP and acid trim | - | Delete. |   | Deleted |
| Why 6.0 and 7.5 for the pH trip: at pH 7.5 bench cyanide was 0.88 mg/L, still under the 1.00 daily maximum. At pH 6.0 iron was 2.6 mg/L, above the stripper feed limit. |   |   |   |   |   |

**Sheet: Influent**

| Influent: what the plant will pump |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lab averages come from tab Lab data by formula. Non-detects taken as zero, as in the BOD. EW-4 duplicates averaged in. mg/L unless noted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Extraction well | EW-1 | EW-2 | EW-3 | EW-4 | EW-5 | EW-6 | Total |   |   |   |   |   |   |   |
| Average rate, gpm (Lakemont) | 8 | 11 | 9 | 13 | 12 | 5 | 58 |   |   |   |   |   |   |   |
| Seasonal high water rate, gpm | 10 | 13 | 11 | 15 | 14 | 7 | 70 |   |   |   |   |   |   |   |
| Design factor (same as BOD) | 1.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| lb/day per gpm per mg/L | 0.012 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | EW-1 | EW-2 | EW-3 | EW-4 | EW-5 | EW-6 | Flow-weighted, 58 gpm | Flow-weighted, 70 gpm | Mean of 14 monitoring wells | BOD design influent | Measured / BOD design | WRG&amp;E design influent (x 1.1, 2 figures) | Daily limit | Limit note |
| Benzene | 3.165 | 6.785 | 4.03 | 7.9175 | 6.14 | 2.005 | 5.5665 | 5.4706 | 2.0425 | 2.2 | 2.5302 | 6.1 | 0.2 |   |
| Toluene | 0.9015 | 2.1 | 1.185 | 2.1525 | 1.295 | 0.3915 | 1.4906 | 1.4644 | 0.5317 | 0.58 | 2.5701 | 1.6 |   | in BTEX 0.75 |
| Ethylbenzene | 0.489 | 0.6955 | 0.4785 | 0.8017 | 0.6 | 0.1955 | 0.5943 | 0.5856 | 0.2255 | 0.25 | 2.3772 | 0.65 |   | in BTEX 0.75 |
| Xylenes, total | 0.88 | 1.47 | 0.9965 | 1.7025 | 1.065 | 0.39 | 1.1904 | 1.1721 | 0.4565 | 0.5 | 2.3807 | 1.3 |   | in BTEX 0.75 |
| Naphthalene | 1.885 | 4.535 | 2.635 | 4.9175 | 3.56 | 0.99 | 3.4531 | 3.3903 | 1.1434 | 1.3 | 2.6562 | 3.8 | 0.5 |   |
| Phenolics, total | 0.8765 | 1.65 | 1.4 | 2.2675 | 1.875 | 0.58 | 1.5972 | 1.5705 | 0.528 | 0.58 | 2.7538 | 1.8 | 5 |   |
| Cyanide, total | 0.51 | 1.125 | 1.345 | 3.485 | 4.225 | 0.891 | 2.2245 | 2.174 | 0.751 | 0.83 | 2.6801 | 2.4 | 1 | 0.60 month avg. |
| Cyanide, available | 0.0589 | 0.0976 | 0.1085 | 0.2052 | 0.26 | 0.0795 | 0.1501 | 0.1475 | 0.1396 |   |   | 0.17 |   | not limited |
| Ammonia as N | 22.2 | 38.4 | 39.7 | 62.525 | 55.45 | 16.9 | 43.4487 | 42.7196 | 13.3046 | 15 | 2.8966 | 48 |   | report |
| Sulfide | 1.555 | 2.565 | 2.94 | 4.2175 | 3.715 | 1.08 | 2.9642 | 2.9152 | 0.9606 | 1.1 | 2.6947 | 3.3 | 5 |   |
| Iron, dissolved | 17.65 | 26.15 | 25.6 | 42.2 | 36.5 | 14.1 | 29.5922 | 29.1536 | 12.0341 | 13 | 2.2763 | 33 | 15 | as total iron |
| Manganese, dissolved | 1.08 | 1.295 | 1.245 | 1.8025 | 1.625 | 0.8965 | 1.4053 | 1.3913 | 0.734 | 0.81 | 1.7349 | 1.5 |   | report |
| Arsenic, total | 0.0209 | 0.0333 | 0.0385 | 0.0845 | 0.066 | 0.0171 | 0.0492 | 0.0482 | 0.0155 | 0.017 | 2.8965 | 0.054 | 0.1 |   |
| Lead, total | 0.0061 | 0.0111 | 0.0086 | 0.014 | 0.0116 | 0.0049 | 0.0102 | 0.0101 | 0.0041 | 0.0045 | 2.2748 | 0.011 | 0.3 |   |
| Zinc, total | 0.0588 | 0.0803 | 0.0669 | 0.1125 | 0.1015 | 0.0497 | 0.0842 | 0.0832 | 0.0502 | 0.055 | 1.5314 | 0.093 | 2 |   |
| Hardness as CaCO3 | 373.5 | 432.5 | 402.5 | 487.5 | 441 | 355.5 | 427.155 | 425.143 | 361.964 | 400 | 1.0679 | 470 |   |   |
| Alkalinity as CaCO3 | 366 | 378.5 | 400 | 430.75 | 421 | 349.5 | 398.116 | 396.889 | 348.643 | 380 | 1.0477 | 440 |   |   |
| Total suspended solids | 37.7 | 45.75 | 43.95 | 57.2 | 52.9 | 33.15 | 47.3198 | 46.9407 | 24.8588 | 27 | 1.7526 | 52 | 250 |   |
| pH (field) | 6.945 | 6.935 | 6.8 | 6.7125 | 6.645 | 6.995 | 6.8107 | 6.8155 | 6.9954 | 7 | 0.973 | 6.8 |   | 6.0 to 10.0 |
| Temperature (field) | 11.3 | 10.7 | 11.05 | 11.15 | 10.75 | 11.6 | 11.0259 | 11.0371 | 11.4786 | 11 | 1.0024 | 11 |   | deg C |
| BTEX | 5.4355 | 11.0505 | 6.69 | 12.5742 | 9.1 | 2.982 | 8.8418 | 8.6927 | 3.2562 | 3.53 | 2.5048 | 9.65 | 0.75 |   |
| Form of the cyanide: why the bench water does not represent the plant water |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Water | Total | Available | Available share | Iron-bound share |   |   |   |   |   |   |   |   |   |   |
| Pumped water, flow-weighted | 2.2245 | 0.1501 | 0.0675 | 0.9325 |   |   |   |   |   |   |   |   |   |   |
| MW-3 (Series A) | 0.7 | 0.6502 | 0.9289 | 0.0711 |   |   |   |   |   |   |   |   |   |   |
| MW-11 (Series A) | 0.6587 | 0.6025 | 0.9146 | 0.0854 |   |   |   |   |   |   |   |   |   |   |
| Equal mix of MW-3 and MW-11 | 0.6794 | 0.6264 | 0.922 | 0.078 |   |   |   |   |   |   |   |   |   |   |
| The calculations test the Rev. C design on the measured values (column H, no safety factor) and size the corrections on column M (measured x 1.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cyanide**

| Cyanide: Rev. C chlorination, and ferric precipitation |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Bench results are from Ridgeline RPL-26-014. Blue = entered value, black = formula, green = from another tab. |   |   |   |   |   |   |   |   |   |   |
| A. Rev. C design on the water it will receive |   |   |   |   |   |   |   |   |   |   |
| Total cyanide, flow-weighted | 2.2245 | mg/L | Tab Influent |   |   |   |   |   |   |   |
| Available cyanide, flow-weighted | 0.1501 | mg/L | Tab Influent |   |   |   |   |   |   |   |
| Iron-bound cyanide | 2.0744 | mg/L | Not destroyed by alkaline chlorination |   |   |   |   |   |   |   |
| Fraction left in solution by CL-301 at pH 9.0, 15 mg/L Fe | 0.9412 |   | Ridgeline Series B: 3.4 to 3.2 mg/L |   |   |   |   |   |   |   |
| Removal of available cyanide by chlorination | 0.9254 |   | Ridgeline jar A-4, as in PG-CALC-011 |   |   |   |   |   |   |   |
| Expected effluent total cyanide | 1.9629 | mg/L | Iron-bound form passes through |   |   |   |   |   |   |   |
| Monthly average limit | 0.6 | mg/L | Permit Part 1 |   |   |   |   |   |   |   |
| Daily maximum limit | 1 | mg/L | Permit Part 1 |   |   |   |   |   |   |   |
| Meets monthly average? | FAIL |   |   |   |   |   |   |   |   |   |
| Meets daily maximum? | FAIL |   |   |   |   |   |   |   |   |   |
| B. Would more chlorine fix it? |   |   |   |   |   |   |   |   |   |   |
| Ammonia as N, flow-weighted | 43.4487 | mg/L | Tab Influent |   |   |   |   |   |   |   |
| Chlorine to take out ammonia | 7.6 | lb/lb N | Textbook breakpoint ratio (not in the submittal) |   |   |   |   |   |   |   |
| Chlorine taken by ammonia at 58 gpm | 230.152 | lb/day |   |   |   |   |   |   |   |   |
| P-411 full output as chlorine | 49.92 | lb/day | 2.0 gph x 1.04 lb/gal x 24 h (PG-CALC-011) |   |   |   |   |   |   |   |
| Full output as a dose at 58 gpm | 71.6227 | mg/L | Mostly chloramine once the sulfide is used up; permit 2.5 allows 2.0 mg/L |   |   |   |   |   |   |   |
| C. Concurred process: 60 mg/L Fe + 15 mg/L peroxide, pH 6.5 to 7.0 |   |   |   |   |   |   |   |   |   |   |
| Filtered cyanide at pH 6.5 | 0.27 | mg/L | Series C. Start 3.4 mg/L, stronger than the 2.4 design blend, so taken without scaling |   |   |   |   |   |   |   |
| Filtered cyanide at pH 7.0 | 0.44 | mg/L | Series C |   |   |   |   |   |   |   |
| Filtered cyanide at set point 6.8 | 0.372 | mg/L | Straight line between the two jars |   |   |   |   |   |   |   |
| Dissolved iron at pH 6.5 | 0.9 | mg/L | Series C |   |   |   |   |   |   |   |
| Dissolved iron at pH 7.0 | 0.4 | mg/L | Series C |   |   |   |   |   |   |   |
| Iron limit for stripper feed | 1 | mg/L | Vendor data p. 1 |   |   |   |   |   |   |   |
| Iron within limit across the band? | PASS |   |   |   |   |   |   |   |   |   |
| Cyanide carried in floc, share of dry solids | 0.0088 |   | Bench filtrate was 0.45 micron; the permit counts total, so floc must be added back |   |   |   |   |   |   |   |
| TSS leaving bag filter | 5 | mg/L | P-101 stream 5 |   |   |   |   |   |   |   |
| TSS leaving clarifier | 15 | mg/L | P-101 stream 2 |   |   |   |   |   |   |   |
| Discharge total cyanide, set point 6.8 | 0.4162 | mg/L |   |   |   |   |   |   |   |   |
| Discharge total cyanide, pH 7.0 | 0.4842 | mg/L | Upper end of the control band |   |   |   |   |   |   |   |
| Discharge, pH 7.0 and no credit for bag filter or carbon | 0.5725 | mg/L | Worst case |   |   |   |   |   |   |   |
| Meets monthly average of 0.60? | PASS |   |   |   |   |   |   |   |   |   |
| D. Choice of dose and pH (Ridgeline Series C, with peroxide). A cell pair passes if cyanide is at or below 0.60 and iron at or below 1.0. |   |   |   |   |   |   |   |   |   |   |
| Final pH | Cyanide, 30 Fe | Iron, 30 Fe | Result at 60 mg/L Fe | Cyanide, 60 Fe | Iron, 60 Fe | Cyanide, 90 Fe | Iron, 90 Fe | 30 Fe | 60 Fe | 90 Fe |
| 5.5 | 0.61 | 3.9 | Too much iron left | 0.19 | 4.8 | 0.15 | 6.2 | FAIL | FAIL | FAIL |
| 6 | 0.66 | 2.1 | Too much iron left | 0.21 | 2.6 | 0.16 | 3.3 | FAIL | FAIL | FAIL |
| 6.5 | 0.79 | 0.8 | Passes. Lower end of the control band | 0.27 | 0.9 | 0.21 | 1.2 | FAIL | PASS | FAIL |
| 7 | 1 | 0.4 | Passes. Upper end of the control band | 0.44 | 0.4 | 0.33 | 0.5 | FAIL | PASS | PASS |
| 7.5 | 1.6 | 0.2 | Cyanide over the monthly limit | 0.88 | 0.2 | 0.7 | 0.2 | FAIL | FAIL | FAIL |
| 8 | 2.2 | 0.1 | Cyanide over the monthly limit | 1.6 | 0.1 | 1.4 | 0.1 | FAIL | FAIL | FAIL |
| 9 | 3 | 0.1 | Cyanide over. Rev. C clarifier pH | 2.7 | 0.1 | 2.6 | 0.1 | FAIL | FAIL | FAIL |
| Iron reported as &lt;0.1 is entered as 0.1. 90 mg/L passes on chemistry at pH 7.0 but fails on ferric pump capacity and press cycles (tabs Chemicals and Solids). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Chemicals**

| Chemical feeds and contact time for the concurred process |   |   |   |   |
|---|---|---|---|---|
| Feed pumps P-311 and P-312 do not change. P-411 becomes a small peroxide pump. |   |   |   |   |
| Item | 58 gpm | 70 gpm | Unit | Source or note |
| Flow | 58 | 70 | gpm | Lakemont |
| Ferric chloride, 40 percent |   |   |   |   |
| Dose as Fe | 60 | 60 | mg/L | Ridgeline Series C |
| Feed rate | 1.0625 | 1.2823 | gph | 1.64 lb Fe/gal, BOD Sec. 7 |
| P-311 capacity | 1.5 | 1.5 | gph | BOD Sec. 7, unchanged |
| Within capacity? | PASS | PASS |   |   |
| Feed rate if 90 mg/L were used | 1.5937 | 1.9235 | gph | Over the 1.5 gph pump at peak |
| Days per 275 gal tote | 10.7845 | 8.9358 | days |   |
| Hydrogen peroxide, 27.5 percent |   |   |   |   |
| Dose | 15 | 15 | mg/L | Ridgeline Series C |
| Needed for iron and sulfide | 13.5445 | 13.5445 | mg/L | Reaction ratios: 0.30 per Fe, 1.06 per S. Design influent |
| Dose covers need? | PASS | PASS |   |   |
| Peroxide per gallon | 2.5229 | 2.5229 | lb/gal | Specific gravity 1.10 (textbook) |
| Feed rate | 0.1727 | 0.2084 | gph | New P-411: 0.5 gph, degassing head |
| Gallons per day | 4.144 | 5.0014 | gal/day |   |
| Days on two 55 gal drums | 26.5441 | 21.9937 | days |   |
| Sodium hydroxide, 25 percent (closed-tank estimate, no CO2 loss) |   |   |   |   |
| Alkalinity | 7.9623 | 7.9623 | meq/L | Tab Influent |
| Dissolved CO2 at influent pH | 3.5506 | 3.5506 | mmol/L | pKa 6.46 at 11 C (textbook) |
| Acid from ferric and from iron oxidation | 4.4047 | 4.4047 | meq/L | 3 per ferric added, 2 per ferrous oxidized |
| Alkalinity wanted at pH 6.8 | 7.9014 | 7.9014 | meq/L |   |
| Caustic needed | 173.747 | 173.747 | mg/L NaOH |   |
| Feed rate | 1.8981 | 2.2908 | gph | Specific gravity 1.275 (textbook) |
| P-312 capacity | 3 | 3 | gph | BOD Sec. 7, unchanged |
| Within capacity? | PASS | PASS |   |   |
| Days per 275 gal tote | 6.0368 | 5.0019 | days | About one tote a week |
| Reaction and floc time |   |   |   |   |
| CL-301 floc compartment alone | 7.7586 | 6.4286 | min | I-301: 450 gal. Bench used 15 min |
| T-401 + T-402 ahead of CL-301 | 51.7241 | 42.8571 | min | 2 x 1,500 gal |
| At least 15 min? | PASS | PASS |   |   |
| Clarifier |   |   |   |   |
| Surface loading, plus press filtrate at 3.6 gpm | 0.2053 | 0.2453 | gpm/sq ft | Filtrate: about 640 gal over a 3 h cycle |
| Within 0.25? | PASS | PASS |   | Vendor limit, BOD Sec. 4.2 |

**Sheet: Stripper**

| Stripper at well water temperature, and liquid carbon |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Same Kremser method, stages and air flow as PG-CALC-011. Only the temperature and the influent change. |   |   |   |   |   |   |   |   |   |
| Air flow | 900 | cfm | BOD Sec. 4.4 |   |   |   |   |   |   |
| Water temperature | 11.0259 | deg C | Tab Influent. Lakemont: 10 to 12 C, little seasonal change |   |   |   |   |   |   |
| Theoretical stages | 4 |   | PG-CALC-011 (six trays) |   |   |   |   |   |   |
| Air to water, 58 gpm | 116.077 | vol/vol |   |   |   |   |   |   |   |
| Air to water, 70 gpm | 96.1781 | vol/vol |   |   |   |   |   |   |   |
| Compound | H at 25 C (PG-CALC-011) | Heat of vaporization at boiling, cal/mol | Boiling point, K | Critical point, K | Heat of vaporization at water temp. | H at water temp. | Fraction left, 58 gpm | Fraction left, 70 gpm | Removal, 58 gpm |
| Benzene | 0.227 | 7342 | 353.24 | 562.16 | 8111.53 | 0.1215 | 0 | 0 | 1 |
| Toluene | 0.271 | 7930 | 383.78 | 591.79 | 9143.39 | 0.1331 | 0 | 0 | 1 |
| Ethylbenzene | 0.322 | 8501 | 409.34 | 617.2 | 10143.6 | 0.1456 | 0 | 0 | 1 |
| Xylenes, total | 0.27 | 8525 | 411.52 | 616.2 | 10236.5 | 0.1211 | 0 | 0 | 1 |
| Naphthalene | 0.018 | 10373 | 491.14 | 748.4 | 12902.1 | 0.0065 | 0.327 | 0.4164 | 0.673 |
| Temperature correction: US EPA vapor intrusion method (Clausius-Clapeyron). Compound constants are from general references, not the submittal. |   |   |   |   |   |   |   |   |   |
| Effluent, mg/L | Measured influent | 58 gpm | 70 gpm | Limit | Meets limit at 70? | WRG&amp;E design influent | 58 gpm | 70 gpm |   |
| Benzene | 5.5665 | 0.0001 | 0.0003 | 0.2 | PASS | 6.1 | 0.0001 | 0.0003 |   |
| BTEX | 8.8418 | 0.0002 | 0.0004 | 0.75 | PASS | 9.65 | 0.0002 | 0.0004 |   |
| Naphthalene | 3.4531 | 1.129 | 1.4379 | 0.5 | FAIL | 3.8 | 1.2425 | 1.5824 |   |
| Naphthalene against water temperature (measured influent) |   |   |   |   |   |   |   |   |   |
| Water temperature, deg C | deg F | H | Effluent, 58 gpm | Effluent, 70 gpm | Meets 0.50 at both flows? |   |   |   |   |
| 10 | 50 | 0.006 | 1.2607 | 1.5671 | FAIL |   |   |   |   |
| 11 | 51.8 | 0.0065 | 1.1323 | 1.4412 | FAIL |   |   |   |   |
| 12 | 53.6 | 0.007 | 1.0071 | 1.3143 | FAIL |   |   |   |   |
| 15 | 59 | 0.0088 | 0.6664 | 0.9434 | FAIL |   |   |   |   |
| 20 | 68 | 0.0127 | 0.2769 | 0.4482 | PASS |   |   |   |   |
| 25 | 77 | 0.018 | 0.0969 | 0.1735 | PASS |   |   |   |   |
| Liquid carbon GAC-501A/B, 2,000 lb per vessel |   |   |   |   |   |   |   |   |   |
| Carbon per vessel | 2000 | lb | Vendor data Sec. 4 |   |   |   |   |   |   |
| Bed volume | 534.323 | gal | 28 lb per cu ft |   |   |   |   |   |   |
| Contact time per vessel at 70 gpm | 7.6332 | min |   |   |   |   |   |   |   |
| Loading rate at 70 gpm | 5.5704 | gpm/sq ft | 4 ft diameter vessel |   |   |   |   |   |   |
| Naphthalene to carbon at 58 gpm | 0.866 | lb/day | Design influent |   |   |   |   |   |   |
| Working loading | 0.05 | lb/lb | WRG&amp;E planning assumption, with phenols competing. No vendor figure in the file |   |   |   |   |   |   |
| Estimated life of lead vessel | 115.474 | days |   |   |   |   |   |   |   |
| Clear height needed | 13.1667 | ft | 9 ft 2 in + 4 ft for filling; 14 ft 0 in available |   |   |   |   |   |   |

**Sheet: Air**

| Stripper off-gas |   |   |   |   |   |
|---|---|---|---|---|---|
| Exemption tests are from the air agency call notes, March 13, 2026. |   |   |   |   |   |
| Compound (all five are hazardous air pollutants) | BOD design, mg/L | BOD, lb/day | Measured, mg/L | Measured, lb/day | Tons/year, measured |
| Benzene | 2.2 | 1.5334 | 5.5665 | 3.8798 | 0.7081 |
| Toluene | 0.58 | 0.4043 | 1.4906 | 1.039 | 0.1896 |
| Ethylbenzene | 0.25 | 0.1742 | 0.5943 | 0.4142 | 0.0756 |
| Xylenes, total | 0.5 | 0.3485 | 1.1904 | 0.8297 | 0.1514 |
| Naphthalene | 1.3 | 0.9061 | 3.4531 | 2.4067 | 0.4392 |
| Total | 4.83 | 3.3664 | 12.2949 | 8.5693 | 1.5639 |
| Exemption tests, no controls, measured values, 58 gpm |   |   |   |   |   |
| Daily total, lb/day | 8.5693 | lb/day | Limit: less than 10 |   |   |
| Under 10 lb/day? | PASS |   |   |   |   |
| Largest single compound (benzene) | 0.7081 | tons/yr | Limit: 1 |   |   |
| Single compound at or under 1 ton? | PASS |   |   |   |   |
| All five combined | 1.5639 | tons/yr | Limit: 1 |   |   |
| Combined at or under 1 ton? | FAIL |   |   |   |   |
| Combined, counting only the naphthalene that strips at 52 F | 1.4203 | tons/yr | Still over 1 |   |   |
| Combined on WRG&amp;E design influent | 1.7108 | tons/yr | Measured x 1.1 |   |   |
| Daily total at 70 gpm, for information | 10.1641 | lb/day | Over 10, but the agency uses normal rate |   |   |
| With vapor carbon VP-501A/B |   |   |   |   |   |
| Capture needed to reach 1 ton per year | 0.4155 |   | On the design influent |   |   |
| Capture assumed for two boxes in series | 0.9 |   | WRG&amp;E assumption, low side. Lead box is changed before the second box sees load |   |   |
| Controlled emissions | 0.1711 | tons/yr |   |   |   |
| At or under 1 ton? | PASS |   |   |   |   |
| Organics to carbon | 9.3745 | lb/day |   |   |   |
| Working loading | 0.1 | lb/lb | WRG&amp;E planning assumption at 40 percent humidity. No vendor figure in the file |   |   |
| Estimated life of lead box (2,000 lb) | 21.3346 | days |   |   |   |
| Duct heater DH-501 |   |   |   |   |   |
| Off-gas temperature leaving stripper | 52 | deg F | Saturated, at water temperature |   |   |
| Heater size | 7.5 | kW | Vendor data: 5, 7.5, 10 or 15 |   |   |
| Temperature rise at 900 cfm | 26.3272 | deg F |   |   |   |
| Temperature to carbon | 78.3272 | deg F |   |   |   |
| Relative humidity to carbon | 0.3999 |   | Magnus formula. Want 50 percent or less |   |   |
| 50 percent or less? | PASS |   |   |   |   |
| Humidity if 5 kW were used | 0.5367 |   | Over 50 percent |   |   |
| Blower B-501, pressure at 900 cfm (inches of water) |   |   |   |   |   |
| ST-6 trays | 22 | in. w.c. | Vendor data Sec. 1 |   |   |
| Piping, demister and stack | 1.5 | in. w.c. | Vendor data Sec. 2 |   |   |
| VP-2000, two in series, 3.0 each | 6 | in. w.c. | Vendor data Sec. 5 |   |   |
| Duct heater | 0.5 | in. w.c. | Vendor data Sec. 5 |   |   |
| Added 12 in duct, about 150 ft with bends | 0.5 | in. w.c. | WRG&amp;E allowance: 1,150 ft per min |   |   |
| Needed | 30.5 | in. w.c. |   |   |   |
| Available | 32 | in. w.c. | Vendor data Sec. 2 |   |   |
| Blower enough? | PASS |   |   |   |   |

**Sheet: Solids**

| Solids and filter press |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same method as PG-CALC-011: 1.91 x (dissolved iron + ferric) + TSS. Cases side by side. |   |   |   |   |   |   |   |
| Item | Rev. C (BOD) | WRG&amp;E design, 58 gpm | WRG&amp;E design, 70 gpm | Measured, 58 gpm | Ferric 90, 58 gpm | Ferric 90, 70 gpm | Measured, Rev. C ferric dose |
| Dissolved iron, mg/L | 13 | 33 | 33 | 29.5922 | 33 | 33 | 29.5922 |
| Ferric dose as Fe, mg/L | 15 | 60 | 60 | 60 | 90 | 90 | 15 |
| Solids per unit iron | 1.91 | 1.91 | 1.91 | 1.91 | 1.91 | 1.91 | 1.91 |
| Suspended solids, mg/L | 27 | 52 | 52 | 47.3198 | 52 | 52 | 47.3198 |
| Flow, gpm | 58 | 58 | 70 | 58 | 58 | 70 | 58 |
| Dry solids, mg/L | 80.48 | 229.63 | 229.63 | 218.441 | 286.93 | 286.93 | 132.491 |
| Dry solids, lb/day | 56.0934 | 160.049 | 193.162 | 152.25 | 199.986 | 241.363 | 92.3444 |
| Dry solids per working day, lb (x 7/5) | 78.5308 | 224.069 | 270.427 | 213.15 | 279.981 | 337.908 | 129.282 |
| Cycles per day, 3 cu ft press | 1.4958 | 4.268 | 5.151 | 4.06 | 5.333 | 6.4363 | 2.4625 |
| Cycles per day, 5 cu ft press | 0.8975 | 2.5608 | 3.0906 | 2.436 | 3.1998 | 3.8618 | 1.4775 |
| Cycles per day, 8 cu ft press | 0.5609 | 1.6005 | 1.9316 | 1.5225 | 1.9999 | 2.4136 | 0.9234 |
| Cycles one shift can run | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 3 cu ft enough? | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| 5 cu ft enough? | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | PASS |
| 8 cu ft enough? | PASS | PASS | PASS | PASS | PASS | FAIL | PASS |
| Sludge at 3 percent, gal/day | 224.194 | 639.684 | 772.032 | 608.514 | 799.305 | 964.679 | 369.082 |
| Days of storage in T-601 (2,000 gal) | 8.9208 | 3.1265 | 2.5906 | 3.2867 | 2.5022 | 2.0732 | 5.4188 |
| Cake at 25 percent, wet tons/month | 3.4124 | 9.7363 | 11.7507 | 9.2619 | 12.1658 | 14.6829 | 5.6176 |
| Cake density 70 lb per cu ft and 25 percent solids are from BOD Sec. 6. One shift can run two 3-hour cycles. A normal weekend is 64 hours (2.7 days); a three-day weekend is 3.7 days. |   |   |   |   |   |   |   |
| At 90 mg/L ferric the 8 cu ft press has no margin at average flow and fails at peak, so 60 mg/L is the dose to use. |   |   |   |   |   |   |   |

**Sheet: Hydraulics**

| P-501 head at 70 gpm |   |   |   |   |
|---|---|---|---|---|
| Friction and lift from PG-CALC-011 tab Hydraulics. Carbon losses from vendor data Sec. 4. |   |   |   |   |
| Head, ft | Rev. C | With carbon, lead vessel at changeout | With carbon, both vessels at 7 psi | Source |
| Static lift to MH-7 high point | 8 | 8 | 8 | PG-CALC-011 |
| Pipe and fittings | 9 | 9 | 9 | PG-CALC-011 |
| Bag filter at changeout, 15 psi | 34.65 | 34.65 | 34.65 | PG-CALC-011 |
| Lead carbon vessel | 0 | 16.17 | 16.17 | Change at 7 psi |
| Lag carbon vessel | 0 | 5.775 | 16.17 | 2.5 psi clean at 70 gpm |
| Total needed | 51.65 | 73.595 | 83.99 |   |
| 5.5 in impeller, 3 hp (Rev. C) | 60 | 60 | 60 | Vendor data Sec. 6 |
| 6.5 in impeller, 5 hp | 95 | 95 | 95 | Vendor data Sec. 6 |
| 7.0 in impeller, 7.5 hp | 115 | 115 | 115 | Vendor data Sec. 6 |
| 5.5 in enough? | PASS | FAIL | FAIL |   |
| 6.5 in enough? | PASS | PASS | PASS |   |
| In hand with 6.5 in, ft | 43.35 | 21.405 | 11.01 |   |
| Transfer pump P-401A/B |   |   |   |   |
| Lift, T-402 level 7.1 ft to CL-301 inlet (taken as 12 ft), ft | 4.9 |   |   |   |
| Pipe, fittings and flow control allowance, ft | 15 |   |   |   |
| Head to specify, ft | 20 |   |   |   |
| Demand at 70 gpm, 40 percent pump and 80 percent motor-drive efficiency, kW | 0.8242 |   |   |   |
| Samir to confirm against the CL-301 inlet elevation. If the inlet is at least 6 in below 7 ft 1 in, P-401A/B can be dropped. |   |   |   |   |

**Sheet: Equalization**

| T-201: time to overflow if the plant feed stops and the wells keep running |   |   |   |   |
|---|---|---|---|---|
| Volumes from I-201. |   |   |   |   |
| From | Level, gal | Minutes at 58 gpm | Minutes at 70 gpm | Note |
| Half full | 1700 | 39.6552 | 32.8571 |   |
| High alarm, LSH-201 | 3200 | 13.7931 | 11.4286 | Autodialer call |
| High-high, LSHH-201 | 3600 | 6.8966 | 5.7143 | Stops the wells with I-3 |
| Hours a week with no operator | 128 |   |   |   |

… (5 more sheets in the original file: Electrical, Arrangement, Alternatives, Schedule, Lab data)

## WRGE\_PFD\_and\_Arrangement\_Markup.pdf

[Open the file](output/WRGE_PFD_and_Arrangement_Markup.pdf) · PDF, 19 KB

```
--- page 1 of 2 ---
WESTERN RESERVE GAS & ELECTRIC: REVIEW MARK-UP
Former Walworth Run Gas Works, Cleveland, Ohio. 90 percent review under Exhibit G
PROCESS FLOW DIAGRAM AS WRG&E WOULD CONCUR
Marks up P-101 Rev. C (03/30/2026). Not for construction. Samir Wilson to carry into P-101.
Not to scale
Sheet 1 of 2
PROCESS FLOW DIAGRAM
New or changed from Rev. C
As Rev. C
Air
Interlock
EW-1 to EW-6
58 gpm average
70 gpm peak
1
OWS-101
Oil/water
separator
Tar and oil to drums
SC-1
T-201
Equalization
4,000 gal
P-201A/B
T-401
Reaction
pH 6.8
1,500 gal
T-402
Slow mix
(floc)
1,500 gal
P-401A/B
70 gpm at 20 ft
CL-301
Flash, floc,
lamella clarifier
pH 6.8 (was 9.0)
Peroxide 27.5%
15 mg/L, P-411
Ferric chloride 40%
60 mg/L as Fe, P-311
Caustic 25%
to pH 6.8, P-312
I-3: LSHH-201 at 3,600 gal stops all six wells
(in Hand and in Auto, hard wired)
T-601
Sludge
2,000 gal
P-601
FP-601
Filter press
8 cu ft (was 3)
RO-601
Cake roll-off
9.7 wet tons/month
Press filtrate to T-201
2
SC-2
AS-501
Traywell ST-6
six trays
900 cfm
No size change
B-501
900 cfm. 30.5 in. w.c. needed, 32 available
3
SC-3
P-501
6.5 in impeller
95 ft, 5 hp
BF-501
Duplex bag filter
10 micron
4
SC-4
GAC-501A
Liquid carbon
lead, 2,000 lb
SC-5A
GAC-501B
Liquid carbon
lag, 2,000 lb
FQIT
501
AIT
501
SC-5
SP-1, permit sample point
(moved to after the carbon)
5
MH-7
Authority sewer
DH-501 heater
7.5 kW, to 78 F
VP-501A
Vapor carbon, 2,000 lb
VP-501B
Vapor carbon, 2,000 lb
To the one roof stack
No bypass. Daily record kept.
Duct out
VOC tap
STREAM TABLE 58 gpm, WRG&E design influent (extraction wells, flow-weighted, x 1.1). mg/L except pH.
Stream
pH
Benzene
BTEX
Naphthalene
Cyanide, total
Iron, dissolved
TSS
Ammonia as N
1  Influent
6.8
6.1
9.7
3.8
2.4
33
52
48
2  Clarified
6.8
6.1
9.7
3.8
0.50
0.6
15
48
3  Stripped
7 to 8
<0.01
<0.01
1.2
0.50
0.6
15
48
4  Filtered
7 to 8
<0.01
<0.01
1.2
0.42
0.6
5
48
5  Discharge at SP-1
7 to 8
<0.01
<0.01
0.25 or less
0.42
0.6
5 or less
48
Permit limit, daily
6.0 to 10.0
0.20
0.75
0.50
1.00 (0.60 month)
15 (total)
250
Report
1. Cyanide in streams 2 to 5 includes cyanide carried in unsettled floc. At the top of the pH band (7.0) the discharge is 0.48 mg/L.
2. Naphthalene at 70 gpm is 1.6 mg/L before the carbon. Lead vessel is changed when the mid-skid tap (SC-5A) reaches 0.25 mg/L or at 7 psi.
3. Stripper air before carbon carries 9.4 lb/day. After carbon, at 90 percent capture: about 0.17 tons per year against the 1 ton limit.
4. A fault that stops P-201A/B also stops the three chemical feeds (I-9). Full interlock list: workbook tab Controls.
5. P-401A/B lift water from T-402 (9 ft tall) to CL-301 (12 ft). CL-301 then feeds AS-501 by gravity; show the hydraulic profile.
6. If any pH is raised above 7.5 ahead of CL-301, the cyanide goes back into solution. Do not add caustic at a second point.
CHANGES FROM P-101 REV. C
Comment
Influent values from EW-1 to EW-6, not monitoring wells
90-01
DELETED: hypochlorite, caustic to pH 10.5, sulfuric acid, P-412
90-02
T-401 and T-402 moved ahead of CL-301. Same tanks, same place
90-02
P-401A/B transfer pumps added, 70 gpm at 20 ft, 1.5 hp
90-02
Ferric raised from 15 to 60 mg/L as Fe. P-311 unchanged
90-03
Peroxide added at 15 mg/L. New P-411, 0.5 gph
90-03
Clarifier at pH 6.8 (band 6.5 to 7.0), not 9.0
90-03
GAC-501A/B liquid carbon added after the bag filter
90-04
Meter, pH meter and SP-1 moved to after the carbon
90-04
P-501: 6.5 in impeller, 5 hp
90-05
DH-501 and VP-501A/B added on the off-gas
90-06
FP-601: 8 cu ft instead of 3
90-07
I-3: T-201 high-high level stops the wells
90-10
Order of treatment: oil/water separation, equalization, iron-cyanide precipitation with
peroxide, clarification, air stripping, bag filtration, liquid carbon. This sheet can go with
the permit 2.6 notice until P-101 is reissued.

--- page 2 of 2 ---
WESTERN RESERVE GAS & ELECTRIC: REVIEW MARK-UP
Former Walworth Run Gas Works, Cleveland, Ohio. 90 percent review under Exhibit G
EQUIPMENT ARRANGEMENT AS WRG&E WOULD CONCUR
Marks up M-101 Rev. C (03/30/2026). Not for construction. Samir Wilson to carry into M-101.
Scale 3/16 in = 1 ft 0 in on 17 x 11 in paper
Sheet 2 of 2
EQUIPMENT ARRANGEMENT
New, moved, resized or new duty
As Rev. C
12 in off-gas duct, overhead
BUILDING PLAN
0
5
10
15
20
25
30
35
40
45
50
0
5
10
15
20
25
30
35
3 ft 6 in clear
CENTER AISLE, 8 ft 3 in clear
8 ft overhead door
OWS-101
Separator
T-201
Equalization
P-201A/B
Feed
pumps
CL-301
Flash, floc, clarifier
T-401
Reaction,
pH 6.8
T-402
Slow mix
CF-401
Peroxide
GAC-501A/B
Liquid carbon, 2 x 2,000 lb
11 ft 0 in x 5 ft 6 in
CF-301
Ferric, caustic
P-401
A/B
FP-601
Filter press, 8 cu ft
T-601
Sludge
AS-501
Stripper
BF-501
P-501
MCC-1
Sleeve 1: out
Sleeve 2: back
DH-501
Stack
(overhead)
3-0
3-0
3-0
3-0
3-3
3-9
4-0
3-0
3-3
3-3
5-6
8-3
N
0
5
10
15
20 ft
OUTDOOR PAD
north side of building, same scale, nothing above 8 ft 0 in
0
4
8
12
16
20
24
0
4
8
12
RO-601
Cake roll-off
B-501
Blower
VP-501A
Vapor carbon
2,000 lb
VP-501B
Vapor carbon
2,000 lb
In
Back
3-0
4-6
SCHEDULE
X, Y = southwest corner, ft. Sizes in feet-inches.
Tag
X
Y
Size in plan
Height
With service
Change from Rev. C
OWS-101
1.5
29.5
10-0 x 5-0
6-0
6-0
No change
T-201
14.75
26.75
8-6 dia
11-0
11-0
No change
P-201A/B
26.5
31.0
5-0 x 4-0
3-0
3-0
No change
CL-301
34.5
28.0
14-0 x 7-0
12-0
12-0
No change in size
T-401
2.0
17.0
6-0 dia
9-0
9-0
New duty, same place
T-402
11.0
17.0
6-0 dia
9-0
9-0
New duty, same place
CF-401
20.0
17.0
4-0 x 4-0
5-0
5-0
Peroxide; was 8-0 x 6-0
GAC-501A/B
27.0
17.0
11-0 x 5-6
9-2
13-2
New
CF-301
41.0
18.0
8-0 x 5-0
5-0
5-0
Moved 1 ft east
P-401A/B
27.5
25.75
4-0 x 2-0
3-0
3-0
New
FP-601
4.0
4.0
9-6 x 3-0
5-6
5-6
8 cu ft; was 7-2 long
T-601
16.75
2.25
6-6 dia
10-0
10-0
No change
AS-501
27.0
3.0
7-0 x 5-0
10-6
13-6
No change
BF-501, P-501
38.0
3.0
4-6 x 4-0
5-0
5-0
P-501 impeller only
MCC-1
48.0
2.0
2-0 x 10-0
7-6
7-6
No change
RO-601 (pad)
0.5
0.5
12-0 x 6-0
5-0
5-0
No change
B-501 (pad)
1.0
9.5
5-0 x 4-0
4-6
4-6
No change
VP-501A (pad)
17.0
0.5
5-0 x 5-0
7-6
7-6
New
VP-501B (pad)
17.0
8.5
5-0 x 5-0
7-6
7-6
New
"With service" adds 4 ft over GAC-501 for filling and 3 ft over AS-501 for trays.
Limits: 14 ft 0 in to the trusses inside, 8 ft 0 in on the pad.
1. OWS-101 and T-201 do not move. Package A is not affected.
2. Off-gas duct: center at 10 ft elevation, in the 3 ft gap between CF-401 and GAC-501. Keep all pipe and duct clear of the space above GAC-501 and AS-501.
3. Outside, the duct turns down at the wall. All duct and fittings over the pad stay below 8 ft 0 in. Insulate outdoor duct and both VP-501 boxes.
4. B-501 supply air uses its own wall opening. Rev. C does not show it: add it to M-101. Stack position is also not shown on Rev. C; keep the approved one.
5. GAC-501 is serviced from the center aisle. CF-301 is serviced from the west and south; 1 ft is left at the east wall.
6. Rev. C does not give the pad position along the north wall, so it is drawn apart. RO-601 is pulled from the west end, since VP-501 closes the east end: confirm truck access.
```
