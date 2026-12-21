# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bradford\_St\_Basis\_of\_Design\_Memo.docx

[Open the file](output/Bradford_St_Basis_of_Design_Memo.docx) · Word document, 437 KB

**OVERLOOK LAND RECOVERY CO.**

**MEMORANDUM**

**To:** Laura Weber, VP Remediation

**From:** Layla Stevens, Senior Remediation Engineer

**Date:** May 20, 2026

**Re:** Basis of design, Bradford Street groundwater containment. ECSI No. 5871, Consent Judgment Attachment C, Task 4

**With:** Design calculations (Excel); drawings, Sheets 1 and 2 (11x17 PDF)

#### 1. What we will build

We will pump **30 gpm, all year, from four wells**: PW-1, which exists, and three new wells at EW-1, EW-2 and EW-3. We will take out the iron, strip the solvents from the water, and send it to the City sewer. This replaces the Pell & Ostrom memorandum of November 9, 2022.

|                              | **EW-1 (new)** | **EW-2 (new)** | **PW-1 (existing)** | **EW-3 (new)** | **Total** |
|------------------------------|----------------|----------------|---------------------|----------------|-----------|
| Design rate, gpm             | 3              | 10             | 6                   | 11             | 30        |
| Location (Easting, Northing) | 1060, 1245     | 1056, 1320     | 1064, 1420          | 1072, 1505     |           |

- **Water.** Iron removal (new), then the Albany tray stripper, then manhole ABM-447 at 30 gpm and 43,200 gallons a day. The City allows 32 gpm and 46,000 gallons.

- **Air.** A heater, the two Albany carbon vessels for trichloroethene (TCE) and cis-1,2-dichloroethene (cDCE), then two new vessels of permanganate media for vinyl chloride (VC). Carbon does not hold VC.

- **Solids.** Iron sludge, spent carbon and spent media are F001 listed hazardous waste, whether or not they pass TCLP.

- **Wet-weather shut-offs.** The wells stop and wait. No storage tanks are needed.

Compared with the plan in our budget, this adds one more new well, an iron removal unit and a second stage of air treatment. EW-4 is kept as a reserve location. We ask DEQ to accept it now, so that it can be drilled without a new submittal if it is needed (Section 4).

**Where each item in DEQ’s letter is answered**

| **DEQ letter, April 28**         | **Answer**                                                                                                                                              | **Shown in**                                             |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| 1\. What must be contained       | N 1210 to N 1595 on the transect, 385 ft. Vinyl chloride sets both ends.                                                                                | Section 2; workbook Target                               |
| 2\. Season, allowance, plan view | Dry season governs. Calculated minimum 25.3 gpm; design 30 gpm. Contained even if the aquifer carries 12 percent more water than we measured.           | Sections 3, 4; Sheet 1; workbook Capture, Trace, Options |
| 3\. Interruptions                | In 36 hours target groundwater moves 2 to 6 ft. It is at least 30 ft from the river, and all of it is recaptured. Nothing more is needed.               | Section 5; workbook Interruption                         |
| 4\. Treatment and air            | Uncontrolled: 39 lb/yr of VC and 403 lb/yr of total VOC, so control is required. At least 95 percent of VC and 90 percent of the total will be removed. | Sections 6, 7; Sheet 2; workbook Treatment, Air          |
| 5\. Waste                        | F001, by the contained-in policy, on the Brandvold records.                                                                                             | Section 8; workbook Solids                               |

#### 2. What must be contained

We took the highest result at each transect well from the last four rounds (May 2025 to February 2026, duplicates included) and placed each limit by log-linear interpolation, as DEQ asked.

| **Compound** | **Level (ug/L)** | **South limit** | **North limit** | **Highest result (ug/L)** |
|--------------|------------------|-----------------|-----------------|---------------------------|
| TCE          | 5                | N 1256          | N 1546          | 1,350 at MW-15            |
| cDCE         | 70               | N 1227          | N 1560          | 6,900 at MW-16            |
| VC           | 2                | **N 1210**      | **N 1595**      | 880 at MW-16              |

The 2022 memorandum contoured TCE only and found a width of 240 ft. That leaves out water over the VC level at both ends.

#### 3. How much water the sand carries

**Transmissivity is 1,220 ft²/day** (hydraulic conductivity 64 ft/day over 19 ft of sand). It comes from Zach Hernandez’s 72-hour test of PW-1 in March. Three points matter to a reviewer:

- **The tide and a rising river hid the drawdown.** Levels in the observation wells ended the test more than a foot higher than they began. We removed this using MW-20, which is beyond the reach of pumping, and the river gauge.

- **The river feeds the sand.** Drawdown stopped growing within about two hours and then held for three days (Figure 1). The 2024 survey shows the sand open to the river between E 990 and E 1006; the test and the dry-season levels both put the effective boundary at E 1000. A well here takes river water before it can close a wide gap. The 2022 memorandum did not consider this.

- **The rate was 13.9 gpm, not 17.** That is the totalizer, which was bench-checked. The rotameter was uncalibrated and fouled.

(picture: Two charts: measured water levels during the pumping test, and drawdown after the tide is removed, which is flat for three days)

**Figure 1.** PW-1 test, March 10 to 13, 2026. Steady drawdown in five wells gives 1,200 to 1,250 ft²/day. The gap on March 11 is a 23-minute generator stop.

**The dry season governs.** Hourly loggers from August 18 to October 5, 2025 give an average gradient of 0.0087 toward the river. Winter (January 10 to February 13, 2026) gives 0.0042. The 2022 memorandum averaged six single hand readings across all seasons and got 0.0048. Single readings on this reach are not reliable, because the tide moves levels by up to about 2 ft in a day.

With no pumping, the target carries T x i x W = 1,220 x 0.0087 x 385 = 4,090 ft³/day, or **21 gpm**. The 2022 figure was 3 gpm. Its slug-test value for the sand was also too low by more than half.

#### 4. Wells and rates

Three limits apply together. The City will take no more than 46,000 gallons a day, which is 31.9 gpm. The pumping level must stay at least 1 ft above the top of the sand at the lowest water of the year, which holds any one well to about 11 gpm. And no target groundwater may pass between wells to the river. We tested every set of three, four and five of the available spots. For each we looked for the split of 31.9 gpm that contains the most. The calculation treats the river as a fixed-level boundary, with an image well for each pumping well. We solved it two ways, by a water balance along the bank and by following the paths of groundwater from the transect. The capture limits agree within 1 ft.

**Well sets at the City’s flow limit (1.00 = contains the target with nothing to spare)**

| **Wells**                             | **Largest share of dry-season flow contained** | **Contains target?** | **Where it leaks**      |
|---------------------------------------|------------------------------------------------|----------------------|-------------------------|
| EW-2, PW-1, EW-3 (best set of three)  | 0.90                                           | No                   | 7 ft at the south end   |
| PW-1, EW-1, EW-4 (budget layout)      | 0.76                                           | No                   | Both gaps, 29 ft in all |
| Best four-well set that includes EW-4 | 0.90                                           | No                   | 8 ft at the south end   |
| **EW-1, EW-2, PW-1, EW-3**            | **1.17**                                       | **Yes**              | None                    |
| All five                              | 1.20                                           | Yes                  | None                    |

EW-1, EW-2, PW-1 and EW-3 are the smallest set that works. A fifth well adds almost nothing. The single well at 6 to 8 gpm proposed in 2022 would let about 14 gpm of target groundwater through.

(picture: Two plan views. With the three-well budget layout, groundwater passes between the wells to the river in two places. With the four proposed wells none does)

**Figure 2.** Paths of target groundwater in the dry season. Red paths reach the river. Sheet 1 shows the full capture zone for the proposed wells.

**Allowance.** The least flow that contains the target is 25.3 gpm. The design is 30 gpm, 19 percent more. Because EW-3 is at its pumping-level limit the extra cannot be shared evenly, so what it buys is this: the target stays contained if the sand carries **12 percent** more water than we calculate. We think that is reasonable, for these reasons:

- The five wells in the test agree within about 3 percent. Moving the river boundary anywhere from E 995 to E 1006 changes transmissivity by no more than 6 percent.

- The steepest three-day gradient on record is 0.0090, 3 percent above the average.

- We re-fitted the test for each boundary position and combined it with the steepest gradient. The target was contained every time, even with the boundary at its far edge, E 990.

A larger factor such as 1.5 is not available. The lateral has no more capacity before fiscal year 2031-32. If monitoring shows a shortfall we can raise the rates toward the City limit (factor 1.17), and then add EW-4.

The wells only take water out, so nothing pushes target groundwater toward the river. Groundwater already west of the transect is not part of the target, but the wells will draw much of it back.

**Pumping levels.** At the lowest hour on record, EW-3 would pump at elevation 1.16 ft against a floor of 1.10 ft. The other wells have 0.5 to 2.6 ft to spare. Each pump will run on variable speed and slow down if its level reaches the floor. EW-3 therefore has to perform as PW-1 does. After development it must hold 11 gpm with no more than 3.3 ft of its own drawdown. If it cannot, we drill EW-4. For example, EW-3 at 8 gpm with EW-4 at 3 gpm, in the same 30 gpm total, contains the target with a 9 percent allowance.

**Winter.** At 30 gpm the wet-season capture zone is wider (N 1135 to N 1663), but about 12 gpm of the flow is river water, against 3 gpm in the dry season. River water carries oxygen, and oxygen with this much iron can plug screens. We will run at 30 gpm all year to begin with. After the first winter we may ask DEQ to consider about 20 gpm from November to March, which would still carry an allowance of about 40 percent for that season.

#### 5. City shut-offs

The City expects 6 to 10 notices a year, nearly all from November to March. The longest since 2018 was 36 hours. When pumps stop, water levels recover in under two hours and groundwater starts toward the river again. We used the steepest 36-hour gradients on record and, because porosity was not measured, both a middle value (0.25) and a low one (0.15).

|                                                         | **Wet season**    | **Dry season** |
|---------------------------------------------------------|-------------------|----------------|
| Movement toward the river in 36 hours                   | 1.8 to 3.0 ft     | 3.5 to 5.8 ft  |
| Closest target groundwater to the river when pumps stop | 54 ft             | 30 ft          |
| Target groundwater lost                                 | None              | None           |
| Time off before any would be lost                       | More than 3 weeks | About 6 days   |

All of it is drawn back when the wells restart. No storage, standby discharge or extra pumping is needed. If an outage of any kind is likely to pass four days in the dry season, we will call DEQ.

#### 6. Water treatment

Design concentrations are the highest transect results, weighted by the flow to each well. We take no credit for river water. PW-1 sampled during the test was lower than the values calculated for it, so the design is on the safe side.

|                        | **Into plant** | **Removal needed** | **Expected out** | **City limit** |
|------------------------|----------------|--------------------|------------------|----------------|
| TCE, ug/L              | 320            | 78%                | 2                | 70             |
| cDCE, ug/L             | 2,400          | 92%                | 110              | 200            |
| VC, ug/L               | 300            | 93%                | Less than 1      | 20             |
| Iron, mg/L             | 21             | 52%                | 1 or less        | 10             |
| Arsenic, mg/L          | 0.012          | None               | 0.012 or less    | 0.2            |
| Suspended solids, mg/L | 8              | None               | Less than 10     | 100            |
| pH                     | 6.6            | None               | 6.5 to 8.5       | 5.5 to 11.5    |

**Iron comes first.** Raw water has twice the iron the City allows, so it must come out whatever else we do. It would also foul the stripper: the iron load is nearly 80 times what the skid saw at Albany, where trays were opened once a year. The unit is a covered oxidation tank dosed with hydrogen peroxide, a plate clarifier, and three filters of which one can be out of service. Tank vents go to the air treatment.

**The Albany stripper is suitable, with clean trays.** The factory table is for water at 68 F. Ours is 51 to 53 F, and cDCE strips less easily when cold. At 50 F and 32 gpm we calculate about 110 ug/L of cDCE against the limit of 200. With one tray in four lost to scale it would be about 210. We will open the trays quarterly at first, track air pressure across them, and clean them if cDCE in the effluent reaches 140 ug/L.

**To meet the City’s terms:** the stripper’s discharge pump can deliver 45 gpm, so it needs a flow control and a high-flow shutoff at 32 gpm. The old 3G alarm dialer must be replaced so that a notice stops all discharge within 30 minutes. We will send the City the process description and get its written agreement before start-up (authorization 5.3). Nothing is added to dilute the discharge (2.1).

#### 7. Air

|           | **Uncontrolled (lb/yr)** | **Carbon, V-1 and V-2**            | **Permanganate, V-3 and V-4** | **Required removal** |
|-----------|--------------------------|------------------------------------|-------------------------------|----------------------|
| TCE       | 42                       | Holds it well                      | Backup                        | 90%                  |
| cDCE      | 316                      | Holds it; about a month per vessel | Backup                        | 90%                  |
| Other DCE | 6                        | Holds it weakly                    | Oxidizes it                   | 90%                  |
| VC        | 39 (trigger 5)           | Does not hold it                   | Oxidizes it                   | 95%                  |
| Total VOC | 403 (trigger 100)        |                                    |                               | 90%                  |

The carbon from Albany treated tetrachloroethene and lasted 14 months. It will not do that here. We estimate that VC would pass both carbon vessels in under three weeks, pushed along by the cDCE, so carbon alone does not meet DEQ’s requirement. Stripper air is saturated, so a 3 kW heater brings it below 50 percent humidity ahead of the carbon. The skid’s blower has no spare power, so a booster fan carries the added pressure. In each pair we sample between the vessels and change the first when it breaks through. Media life is our estimate. The vendor must guarantee the VC removal in writing. If none will, the fallback is a small thermal oxidizer with an acid scrubber.

#### 8. Classification of solids

**F001 listed hazardous waste**, under OAR 340-101 and 40 CFR 261.31. Our reasons are in the Brandvold records:

- The solvent was trichloroethylene, 99.5 percent, “straight from the drum” (1979 memo, 1981 invoice). The listing needs 10 percent before use.

- It was used in a vapor degreaser and nothing else was (1979 memo, 2001 deposition).

- The spent solvent and the still bottoms went down Sump 3 to the dry well on the east side. This was still happening in 1983, after the federal listing took effect in 1980. Sump 3 is directly upgradient of MW-15 and MW-16, where results are highest.

Groundwater that contains a listed waste is managed as that waste, and so are the solids made by treating it. A TCLP result cannot change this. TCLP is still needed, because the solids may be characteristic as well: VC in the raw water (0.30 mg/L) is above its TCLP limit of 0.2 mg/L. We expect about 13 tons of sludge cake a year and about 3,800 lb of residuals a month in all, which makes the site a large quantity generator. If tested batches are clean, we can ask DEQ for a written determination that they no longer contain F001. Until we have one, everything ships on a hazardous waste manifest to a facility permitted for F001, and meets the land disposal standard for TCE.

#### 9. What is still uncertain, and what comes next

- **New wells.** We assume they behave like PW-1. Each boring will confirm the top of the sand, and each well gets a step test before its pump is sized. No drilling starts before DEQ has answered.

- **One dry season.** The gradient comes from summer 2025. The loggers should go back in for this summer and fall, and we will check the design against that record.

- **Proof that it works.** We will compare 72-hour average levels with the predictions in the workbook (sheet Monitoring), not single readings. OW-1 and OW-3 should fall below river level in the dry season.

- **Treatment.** Jar tests on PW-1 water will set the peroxide dose and tank sizes. Vendors will confirm stripper performance at 50 F and media life.

- **Pipe route.** The old fire main and timber cribbing have to be located before the header route on Sheet 1 is final.

Engineer’s signature and seal, to be added before this goes to DEQ: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 10. Answers to questions from our own team

**Joshua McDonald: three wells, two of them new?** No. PW-1, EW-1 and EW-4 at 10 gpm each would contain the target in winter. In the dry season about 2.3 gpm, carrying about 9 percent of the cDCE, passes to the river through the two gaps (Figure 2). Higher rates do not close them: the layout still leaks at the City’s full flow. The argument for the third new well is that every three-well set fails DEQ item 1 at the City limit, and four is the smallest number that passes. Please carry EW-4 as a contingency.

**Joshua: the Albany skid and carbon?** Yes, we use the stripper and both carbon vessels. They do not stand alone. Please add the iron unit, sludge handling, heater, two permanganate vessels, booster fan, discharge flow control and a new alarm dialer.

**Scott Miller: pumping level 1 ft above the sand?** Agreed, and the well rates are set by it.

**Scott: three frac tanks?** Please leave them out. Groundwater moves only a few feet in a shut-off, so there is nothing for them to protect. They would also fall short: 36 hours at 30 gpm is 64,800 gallons and they hold 63,000. The City’s daily limit leaves 2,800 gallons a day to empty them, which takes about three weeks.

**Scott: skid condition, and backwash to the head of the plant?** The skid is fine once the pump seal is rebuilt; scrap the bag filter, since dissolved iron passes through it. Backwash should not go straight back, because it would return the iron we just took out. It settles in a tank first. The clear water goes to the head of the plant at 2 gpm or less, and the solids go to the press.

**Harold Carter: TCLP, then Arlington as non-hazardous?** No. The records you added settle it (Section 8). Passing TCLP does not remove a listing. Plan for F001 from the first load. The way out is a contained-in determination from DEQ, and we can start collecting the data for it with the first batches.

## Bradford\_St\_Design\_Calculations.xlsx

[Open the file](output/Bradford_St_Design_Calculations.xlsx) · Excel workbook, 1.5 MB

**Sheet: Read me**

| Bradford Street groundwater containment: design calculations |   |
|---|---|
| Former Brandvold Pump Works, N Bradford Street, Portland. ECSI No. 5871. Supports the basis of design memorandum of May 20, 2026. |   |
| Purpose | Shows every number in the memorandum and lets a reviewer change inputs and see the result. |
| Colors | Blue: typed input. Black: formula. Purple: pasted from a particle-tracking program that solves the same equations as the Trace sheet; does not update. Yellow fill: key result. |
| Model | Upper Sand is confined, uniform, 19 ft thick, with steady flow to a river that is a fixed-head boundary. Wells are full thickness. Each well has an image well across the river line. All levels are tidal averages except the pumping-level check, which uses the lowest hour. |
| What to check first | Target (what must be caught), Aquifer (T), WaterLevels (gradient), then Capture and Trace. Capture and Trace reach the same answer by different routes. |
| Limits of the model | One pumping test at PW-1; sand at the new wells is taken to be like it (logs agree). Effective porosity is from literature and matters only for travel during an interruption. The record covers one dry season and one wet season. Media capacities on the Air sheet are estimates for vendor confirmation. |
| Units | Feet, days, NAVD88, site grid (Easting increases inland; river boundary at E 1000). x on Trace is feet inland from the river boundary. |
| Sheet | Contents |
| Summary | Results against each limit; comparison with 2022 |
| Inputs | All adopted values and sources; well locations and rates |
| Survey | Well coordinates and sand elevations |
| LabData | Laboratory results as received |
| Target | Highest results, interpolated limits, flow crossing the target |
| WaterLevels | Hourly logger record; seasonal gradients; lowest levels |
| TestData | Pumping-test loggers; tide correction; drawdown |
| Aquifer | Rate, transmissivity, boundary, step test |
| PumpLevels | Pumping level in each well at lowest water |
| Capture | Capture zone edges and leakage, closed form |
| Trace | Streamlines for proposed rates |
| Trace\_budget | Streamlines for the three-well budget layout |
| Options | Every set of three, four or five well spots compared; sensitivity |
| Interruption | Groundwater movement in a 36-hour shut-off; storage arithmetic |
| Influent | Flow and concentration from each well; design influent |
| Treatment | Iron removal, stripper performance at 50 F |
| Air | Emissions, control devices, media use |
| Solids | Quantities and classification |
| Monitoring | Predicted heads for checking containment |

**Sheet: Summary**

| Results and check against DEQ letter, City authorization and site rules |   |   |   |   |
|---|---|---|---|---|
| Check | Result | Limit | Met? | Where |
| DEQ 1. Target south limit (Northing) | 1209.84 |   |   | Target. Vinyl chloride, MW-12 to MW-13 |
| DEQ 1. Target north limit (Northing) | 1595.12 |   |   | Target. Vinyl chloride, MW-18 to MW-19 |
| DEQ 1. Capture zone covers south limit (room, ft) | 17.4836 | 0 | YES | Capture |
| DEQ 1. Capture zone covers north limit (room, ft) | 9.1926 | 0 | YES | Capture |
| DEQ 1. Target water reaching river between wells (gpm) | 0 | 0.05 | YES | Capture; Trace |
| DEQ 2. Design rate (gpm) | 30 | 25.3 | YES | Limit is the calculated minimum, Options sheet |
| DEQ 2. Contained with T x i higher by 12 percent (room north, ft) | 0.1538 | -0.05 | YES | Capture |
| DEQ 2. Contained at highest 3-day gradient (room north, ft) | 6.532 | 0 | YES | Capture |
| DEQ 3. Movement in 36 hours, worst case (ft) | 5.8432 | 23 | YES | Interruption. Limit is the dry-season shift that can still be recaptured |
| DEQ 4. Vinyl chloride uncontrolled (lb/year) | 39.4758 | 5 | CONTROL | Air. Over the trigger, so control is provided |
| DEQ 4. Total VOC uncontrolled (lb/year) | 402.917 | 100 | CONTROL | Air. Over the trigger, so control is provided |
| DEQ 4. Removal of vinyl chloride, required of the train | 0.95 | 0.95 | YES | Air; vendor to confirm media |
| DEQ 4. Removal of total VOC that follows | 0.9049 | 0.9 | YES | Air |
| City 1.1. Flow (gpm) | 30 | 32 | YES | Treatment |
| City 1.1. Volume (gal/day) | 43200 | 46000 | YES | Treatment |
| City 2. cis-1,2-DCE in effluent (ug/L), clean trays | 105.894 | 200 | YES | Treatment, 50 F and 32 gpm |
| City 2. TCE in effluent (ug/L) | 2.0267 | 70 | YES | Treatment |
| City 2. Vinyl chloride in effluent (ug/L) | 0.0662 | 20 | YES | Treatment |
| City 2. Iron (mg/L) | 1 | 10 | YES | Design target after filters |
| City 2. Arsenic (mg/L), no removal counted | 0.012 | 0.2 | YES | Influent |
| O&amp;M. Least room above pumping floor (ft) | 0.0602 | 0 | YES | PumpLevels, lowest hour in the record |
| Compared with the 2022 memorandum |   |   |   |   |
| Item | 2022 | This design |   | Why it changed |
| Transmissivity (ft2/day) | 510 | 1220 |   | Slug tests in small, poorly developed wells against a 72-hour pumping test |
| Gradient | 0.0048 | 0.0087 |   | Single hand readings on a tidal river, all seasons averaged, against dry-season loggers |
| Target width (ft) | 240 | 385.28 |   | TCE only, against all three compounds |
| Flow crossing target (gpm) | 3 | 21.2434 |   | Product of the three lines above |
| River boundary | not considered | included |   | The sand is open to the river 60 ft from the wells. Wells take river water before they close wide gaps |

**Sheet: Inputs**

| Adopted design inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = typed input. Change a value here and every sheet follows. Purple values elsewhere are results pasted from the particle-tracking program and do not update. |   |   |   |   |   |   |   |
| Item | Value | Unit | Source or reason |   |   |   |   |
| Easting of river boundary (head in sand = river stage) | 1000 | ft | Upper Sand is open to the river from E 990 to E 1006 (2024 survey, DXF layer RIVER-SAND-SUBCROP). Pumping test gives E 1000 (Aquifer). Dry-season heads extrapolate to E 1000 (WaterLevels). |   |   |   |   |
| Easting of monitoring transect | 1120 | ft | DEQ letter item 1; Survey |   |   |   |   |
| Transmissivity T | 1220 | ft2/day | Aquifer sheet: 72-hour test, steady drawdown in five wells with image well |   |   |   |   |
| Upper Sand thickness b | 19 | ft | Survey: 18.2 to 19.8 ft in 16 wells |   |   |   |   |
| Gradient, dry-season mean | 0.0087 | ft/ft | WaterLevels: hourly loggers, 18 Aug to 5 Oct 2025 |   |   |   |   |
| Gradient, highest 3-day mean | 0.009 | ft/ft | WaterLevels: highest 72-hour running mean, dry season |   |   |   |   |
| Gradient, wet-season mean | 0.0042 | ft/ft | WaterLevels: 10 Jan to 13 Feb 2026 |   |   |   |   |
| Gradient, wet season, highest 36-hour mean | 0.0047 | ft/ft | WaterLevels (MW-15 to river) |   |   |   |   |
| Gradient, dry season, highest 36-hour mean | 0.0091 | ft/ft | WaterLevels (MW-15 to river) |   |   |   |   |
| Effective porosity, middle | 0.25 |   | Literature value for clean fine to medium sand (Pell &amp; Ostrom 2022). Not measured here |   |   |   |   |
| Effective porosity, low | 0.15 |   | Low value used so that travel distance is not understated |   |   |   |   |
| Lowest river level in record | 3.79 | ft NAVD88 | WaterLevels: hourly minimum, SW-1 |   |   |   |   |
| Lowest level at MW-15 in record | 5.18 | ft NAVD88 | WaterLevels: hourly minimum, MW-15 |   |   |   |   |
| Pumping level kept above top of sand by | 1 | ft | O&amp;M rule, S. Miller email 6 May 2026 (well RW-2 at Albany was lost below this) |   |   |   |   |
| Formation loss coefficient B | 0.146 | ft/gpm | Aquifer: step test of 9 March 2026. Includes river boundary |   |   |   |   |
| Well loss coefficient C | 0.0141 | ft/gpm2 | Aquifer: same |   |   |   |   |
| City: maximum flow at any time | 32 | gpm | Authorization 2026-0417, 1.1 |   |   |   |   |
| City: maximum volume in a calendar day | 46000 | gal | Authorization 2026-0417, 1.1 |   |   |   |   |
| Longest interruption | 36 | hours | Authorization 3.1: longest since 2018 |   |   |   |   |
| Design water temperature for stripper | 10 | deg C | Below the PW-1 test water (11.1 C) and all 37 field readings (10.3 to 11.8 C) |   |   |   |   |
| gpm to ft3/day | 192.5 |   | 1440/7.4805 |   |   |   |   |
| Wells and design rates |   |   |   |   |   |   |   |
| Well | Easting (ft) | Northing (ft) | Remarks | Design rate (gpm) | Top of sand (ft NAVD88) | Distance from river boundary d (ft) | Budget layout (gpm) |
| EW-1 | 1060 | 1245 | New. Top of sand from MW-13 | 3 | 0.1 | 60 | 10 |
| EW-2 | 1056 | 1320 | New. Top of sand from PW-1 and MW-14 | 10 | -0.1 | 56 | 0 |
| PW-1 | 1064 | 1420 | Existing | 6 | -0.1 | 64 | 10 |
| EW-3 | 1072 | 1505 | New. Top of sand from MW-17 | 11 | 0.1 | 72 | 0 |
| EW-4 | 1080 | 1575 | Reserve location, not built. Top of sand from MW-18 | 0 | 0.2 | 80 | 10 |
| Total |   |   |   | 30 |   |   | 30 |
| Top of sand at each new well is taken from the nearest logged well and must be confirmed in the boring. |   |   |   |   |   |   |   |

**Sheet: Survey**

| Well survey (from well\_survey\_and\_gauging.xlsx) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Well | Easting | Northing | Ground elev | Top of Upper Sand | Base of Upper Sand | Sand thickness (ft) |
| PW-1 | 1064 | 1420 | 28.6 | -0.1 | -19.1 | 19 |
| OW-1 | 1065 | 1436 | 28.6 | -0.1 | -19.1 | 19 |
| OW-2 | 1094 | 1414 | 28.5 | 0 | -19.1 | 19.1 |
| OW-3 | 1044 | 1426 | 28.5 | -0.2 | -19 | 18.8 |
| MW-03 | 1560 | 1420 | 30.3 | 0.6 | -19.2 | 19.8 |
| MW-06 | 1330 | 1392 | 29.4 | 0.3 | -18.9 | 19.2 |
| MW-11 | 1120 | 1110 | 28.9 | -0.3 | -18.5 | 18.2 |
| MW-12 | 1120 | 1185 | 28.7 | -0.2 | -18.9 | 18.7 |
| MW-13 | 1120 | 1250 | 28.7 | 0.1 | -19.2 | 19.3 |
| MW-14 | 1120 | 1315 | 28.9 | -0.1 | -19.2 | 19.1 |
| MW-15 | 1120 | 1375 | 28.8 | 0 | -19 | 19 |
| MW-16 | 1120 | 1435 | 28.9 | -0.2 | -19 | 18.8 |
| MW-17 | 1120 | 1500 | 28.8 | 0.1 | -19.1 | 19.2 |
| MW-18 | 1120 | 1565 | 28.9 | 0.2 | -19.3 | 19.5 |
| MW-19 | 1120 | 1635 | 28.9 | -0.1 | -18.7 | 18.6 |
| MW-20 | 1120 | 2310 | 28.8 | 0.2 | -19.2 | 19.4 |
|   |   |   |   |   | Mean | 19.0437 |

**Sheet: LabData**

| Laboratory results, May 2025 to March 2026 (copied without change) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Location | Sample ID | Sample date | Lab report | Method | Analyte | Result | Qual | Reporting limit | Units | Dilution |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Tetrachloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Trichloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | cis-1,2-Dichloroethene | 0.96 |   | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | trans-1,2-Dichloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | 1,1-Dichloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Vinyl chloride | 0.2 | U | 0.2 | ug/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Iron, dissolved | 14.2 |   | 0.05 | mg/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Manganese, dissolved | 1.56 |   | 0.005 | mg/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Arsenic, dissolved | 0.0078 |   | 0.001 | mg/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | SM 2340B | Hardness as CaCO3 | 167 |   | 1 | mg/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | SM 2320B | Alkalinity as CaCO3 | 207 |   | 5 | mg/L | 1 |
| MW-11 | MW-11-052025 | 2025-05-20 | 2E0611 | SM 2540D | Total suspended solids | 7 |   | 2 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Tetrachloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Trichloroethene | 0.71 |   | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | cis-1,2-Dichloroethene | 7.3 |   | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | trans-1,2-Dichloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | 1,1-Dichloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Vinyl chloride | 0.41 |   | 0.2 | ug/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Iron, dissolved | 14.7 |   | 0.05 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Manganese, dissolved | 1.61 |   | 0.005 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Arsenic, dissolved | 0.0081 |   | 0.001 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | SM 2340B | Hardness as CaCO3 | 188 |   | 1 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | SM 2320B | Alkalinity as CaCO3 | 213 |   | 5 | mg/L | 1 |
| MW-12 | MW-12-052025 | 2025-05-20 | 2E0611 | SM 2540D | Total suspended solids | 7 |   | 2 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Tetrachloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Trichloroethene | 2.2 |   | 0.2 | ug/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | cis-1,2-Dichloroethene | 170 | D | 2 | ug/L | 10 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | trans-1,2-Dichloroethene | 2.4 |   | 0.2 | ug/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | 1,1-Dichloroethene | 0.36 |   | 0.2 | ug/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Vinyl chloride | 11 |   | 0.2 | ug/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Iron, dissolved | 17.6 |   | 0.05 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Manganese, dissolved | 1.94 |   | 0.005 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Arsenic, dissolved | 0.0097 |   | 0.001 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | SM 2340B | Hardness as CaCO3 | 177 |   | 1 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | SM 2320B | Alkalinity as CaCO3 | 200 |   | 5 | mg/L | 1 |
| MW-13 | MW-13-052025 | 2025-05-20 | 2E0611 | SM 2540D | Total suspended solids | 3 |   | 2 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Tetrachloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Trichloroethene | 420 | D | 20 | ug/L | 100 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | cis-1,2-Dichloroethene | 2100 | D | 20 | ug/L | 100 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | trans-1,2-Dichloroethene | 29 |   | 0.2 | ug/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | 1,1-Dichloroethene | 4.4 |   | 0.2 | ug/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Vinyl chloride | 110 |   | 0.2 | ug/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Iron, dissolved | 19.8 |   | 0.05 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Manganese, dissolved | 2.18 |   | 0.005 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Arsenic, dissolved | 0.0109 |   | 0.001 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | SM 2340B | Hardness as CaCO3 | 162 |   | 1 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | SM 2320B | Alkalinity as CaCO3 | 182 |   | 5 | mg/L | 1 |
| MW-14 | MW-14-052025 | 2025-05-20 | 2E0611 | SM 2540D | Total suspended solids | 5 |   | 2 | mg/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Tetrachloroethene | 0.2 | U | 0.2 | ug/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Trichloroethene | 1250 | D | 20 | ug/L | 100 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | cis-1,2-Dichloroethene | 4800 | D | 20 | ug/L | 100 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | trans-1,2-Dichloroethene | 67 |   | 0.2 | ug/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | 1,1-Dichloroethene | 10 |   | 0.2 | ug/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 8260D | Vinyl chloride | 410 | D | 20 | ug/L | 100 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Iron, dissolved | 20.4 |   | 0.05 | mg/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Manganese, dissolved | 2.24 |   | 0.005 | mg/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | EPA 6020B | Arsenic, dissolved | 0.0112 |   | 0.001 | mg/L | 1 |
| MW-15 | MW-15-052025 | 2025-05-20 | 2E0611 | SM 2340B | Hardness as CaCO3 | 174 |   | 1 | mg/L | 1 |

… (420 more rows in the original file)

**Sheet: Target**

| What must be contained: DEQ letter item 1 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Highest result at each transect well in the last four quarterly rounds (duplicates included). Formulas read LabData. |   |   |   |   |   |   |   |   |   |
| Transect well | MW-11 | MW-12 | MW-13 | MW-14 | MW-15 | MW-16 | MW-17 | MW-18 | MW-19 |
| Northing (ft) | 1110 | 1185 | 1250 | 1315 | 1375 | 1435 | 1500 | 1565 | 1635 |
| TCE (ug/L) | 0.2 | 0.8 | 3.1 | 420 | 1350 | 610 | 48 | 1.9 | 0.2 |
| cis-1,2-DCE (ug/L) | 1.1 | 9.4 | 210 | 2100 | 4800 | 6900 | 2400 | 52 | 2.4 |
| Vinyl chloride (ug/L) | 0.2 | 0.6 | 14 | 120 | 410 | 880 | 640 | 5.7 | 0.5 |
| trans-1,2-DCE (ug/L) | 0.2 | 0.2 | 2.9 | 29 | 67 | 97 | 34 | 0.73 | 0.2 |
| 1,1-DCE (ug/L) | 0.2 | 0.2 | 0.44 | 4.4 | 10 | 14 | 5 | 0.2 | 0.2 |
| Iron, dissolved (mg/L) | 14.5 | 15.7 | 18.1 | 19.8 | 22.1 | 24.5 | 23.4 | 18.8 | 14.9 |
| Arsenic, dissolved (mg/L) | 0.008 | 0.0086 | 0.01 | 0.0109 | 0.0122 | 0.0135 | 0.0128 | 0.0103 | 0.0082 |
| TSS (mg/L) | 7 | 8 | 6 | 6 | 7 | 9 | 8 | 9 | 8 |
| Non-detects are carried at the reporting limit (0.2 ug/L). This affects only MW-11 and MW-19, far outside the limits. |   |   |   |   |   |   |   |   |   |
| Limits of the target by log-linear interpolation: N = N1 + (N2 - N1) x ln(C1/L) / ln(C1/C2) |   |   |   |   |   |   |   |   |   |
| Compound | Level L (ug/L) | South: outer well N | South: outer C | South: inner well N | South: inner C | South limit N | North: inner C | North: outer C | North limit N |
| TCE | 5 | 1250 | 3.1 | 1315 | 420 | 1256.33 | 48 | 1.9 | 1545.52 |
| cis-1,2-DCE | 70 | 1185 | 9.4 | 1250 | 210 | 1227.01 | 2400 | 52 | 1559.96 |
| Vinyl chloride | 2 | 1185 | 0.6 | 1250 | 14 | 1209.84 | 5.7 | 0.5 | 1595.12 |
| Target, any compound |   |   |   |   | South limit | 1209.84 |   | North limit | 1595.12 |
| Width (ft) | 385.28 | Vinyl chloride sets both limits. The 2022 memo contoured TCE only. |   |   |   |   |   |   |   |
| Width from TCE alone (ft) | 289.195 |   |   |   |   |   |   |   |   |
| Groundwater crossing the target, no pumping: Q = T i W |   |   |   |   |   |   |   |   |   |
| ft3/day | 4089.36 |   |   |   |   |   |   |   |   |
| gpm | 21.2434 |   |   |   |   |   |   |   |   |

**Sheet: WaterLevels**

| Seasonal gradients from hourly loggers (ft NAVD88) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hourly averaging over weeks removes the tide. Single hand rounds cannot: each took 2.5 hours while the tide moved levels by up to 2 ft per day. |   |   |   |   |   |   |   |   |   |
| Statistic | MW-03 | MW-06 | MW-13 | MW-15 | MW-17 | MW-20 | SW-1 (river) |   |   |
| Dry season mean, 18 Aug to 5 Oct 2025 | 10.0439 | 8.0527 | 6.2321 | 6.2317 | 6.2321 | 6.2317 | 5.1926 |   |   |
| Wet season mean, 10 Jan to 13 Feb 2026 | 12.295 | 11.3243 | 10.4369 | 10.4365 | 10.4362 | 10.4366 | 9.9298 |   |   |
| Dry season maximum | 10.58 | 8.89 | 7.5 | 7.52 | 7.51 | 7.51 | 6.82 |   |   |
| Lowest hour in record | 9.6 | 7.36 | 5.18 | 5.18 | 5.18 | 5.18 | 3.79 |   |   |
| Gradient toward river (ft/ft) | MW-03 to MW-06 | MW-06 to MW-15 | MW-03 to MW-15 | MW-15 to river | Implied river boundary E |   |   |   |   |
| Dry season mean | 0.0086 | 0.0087 | 0.0087 | 0.0087 | 1000.06 | Same gradient in every reach: uniform flow to the river, no bend or loss at the river bed. |   |   |   |
| Wet season mean | 0.0042 | 0.0042 | 0.0042 | 0.0042 | 1000.06 |   |   |   |   |
| Highest 72-hour mean, dry (MW-03 to MW-15) | 0.0089 |   |   |   |   |   |   |   |   |
| Highest 72-hour mean, wet (MW-03 to MW-15) | 0.0046 |   |   |   |   |   |   |   |   |
| Highest 36-hour mean, dry (MW-15 to river) | 0.0091 |   |   |   |   |   |   |   |   |
| Highest 36-hour mean, wet (MW-15 to river) | 0.0047 |   |   |   |   |   |   |   |   |
| North-south difference, MW-17 less MW-13, dry mean (ft) | 0 |   |   |   |   |   |   |   |   |
| Pell &amp; Ostrom 2022 used six hand readings of MW-03 and MW-15 (mean 0.0048, range 0.0031 to 0.0064). August 2025 hand round gives 0.0069. The loggers show 0.0087 for the same season. |   |   |   |   |   |   |   |   |   |
| Time (PST) | MW-03 | MW-06 | MW-13 | MW-15 | MW-17 | MW-20 | SW-1 | 72-h mean gradient MW-03 to MW-15 | 36-h mean gradient MW-15 to river |
| 2025-08-18 | 10.13 | 8.03 | 5.99 | 6.01 | 5.98 | 5.97 | 4.83 |   |   |
| 2025-08-18 01:00 | 10.04 | 7.93 | 6 | 6.02 | 6.01 | 6.02 | 4.92 |   |   |
| 2025-08-18 02:00 | 9.99 | 7.96 | 6.19 | 6.17 | 6.17 | 6.19 | 5.24 |   |   |
| 2025-08-18 03:00 | 10 | 8.08 | 6.46 | 6.44 | 6.45 | 6.46 | 5.6 |   |   |
| 2025-08-18 04:00 | 10.07 | 8.24 | 6.73 | 6.7 | 6.72 | 6.71 | 5.93 |   |   |
| 2025-08-18 05:00 | 10.15 | 8.38 | 6.88 | 6.88 | 6.87 | 6.86 | 6.05 |   |   |
| 2025-08-18 06:00 | 10.24 | 8.47 | 6.86 | 6.87 | 6.86 | 6.87 | 5.92 |   |   |
| 2025-08-18 07:00 | 10.29 | 8.45 | 6.71 | 6.72 | 6.73 | 6.71 | 5.68 |   |   |
| 2025-08-18 08:00 | 10.26 | 8.35 | 6.46 | 6.48 | 6.47 | 6.47 | 5.31 |   |   |
| 2025-08-18 09:00 | 10.2 | 8.19 | 6.23 | 6.23 | 6.22 | 6.23 | 5.05 |   |   |
| 2025-08-18 10:00 | 10.12 | 8.05 | 6.04 | 6.04 | 6.04 | 6.05 | 4.83 |   |   |
| 2025-08-18 11:00 | 10.03 | 7.92 | 5.93 | 5.92 | 5.92 | 5.93 | 4.73 |   |   |
| 2025-08-18 12:00 | 9.94 | 7.84 | 5.91 | 5.9 | 5.91 | 5.91 | 4.79 |   |   |
| 2025-08-18 13:00 | 9.89 | 7.85 | 6.03 | 6.03 | 6.03 | 6.02 | 5.05 |   |   |
| 2025-08-18 14:00 | 9.9 | 7.95 | 6.3 | 6.3 | 6.28 | 6.31 | 5.46 |   |   |
| 2025-08-18 15:00 | 9.97 | 8.14 | 6.67 | 6.67 | 6.66 | 6.66 | 5.96 |   |   |
| 2025-08-18 16:00 | 10.08 | 8.38 | 7.07 | 7.05 | 7.06 | 7.06 | 6.43 |   |   |
| 2025-08-18 17:00 | 10.24 | 8.64 | 7.34 | 7.33 | 7.34 | 7.34 | 6.67 |   |   |
| 2025-08-18 18:00 | 10.38 | 8.82 | 7.45 | 7.45 | 7.45 | 7.47 | 6.69 |   |   |
| 2025-08-18 19:00 | 10.5 | 8.88 | 7.36 | 7.37 | 7.36 | 7.37 | 6.45 |   |   |
| 2025-08-18 20:00 | 10.54 | 8.83 | 7.15 | 7.13 | 7.12 | 7.14 | 6.04 |   |   |
| 2025-08-18 21:00 | 10.52 | 8.67 | 6.84 | 6.82 | 6.83 | 6.83 | 5.66 |   |   |
| 2025-08-18 22:00 | 10.44 | 8.48 | 6.52 | 6.51 | 6.52 | 6.51 | 5.27 |   |   |
| 2025-08-18 23:00 | 10.34 | 8.29 | 6.24 | 6.25 | 6.24 | 6.25 | 4.96 |   |   |
| 2025-08-19 | 10.22 | 8.1 | 6.06 | 6.05 | 6.04 | 6.04 | 4.81 |   |   |
| 2025-08-19 01:00 | 10.1 | 7.99 | 5.97 | 5.97 | 5.96 | 5.98 | 4.8 |   |   |
| 2025-08-19 02:00 | 10 | 7.93 | 6.02 | 6.01 | 6.02 | 6.02 | 4.97 |   |   |
| 2025-08-19 03:00 | 9.98 | 7.96 | 6.19 | 6.18 | 6.18 | 6.19 | 5.24 |   |   |
| 2025-08-19 04:00 | 10.01 | 8.06 | 6.44 | 6.43 | 6.43 | 6.43 | 5.6 |   |   |
| 2025-08-19 05:00 | 10.07 | 8.21 | 6.64 | 6.64 | 6.63 | 6.65 | 5.83 |   |   |
| 2025-08-19 06:00 | 10.13 | 8.33 | 6.74 | 6.73 | 6.73 | 6.75 | 5.85 |   |   |
| 2025-08-19 07:00 | 10.19 | 8.37 | 6.68 | 6.67 | 6.68 | 6.68 | 5.69 |   |   |
| 2025-08-19 08:00 | 10.2 | 8.32 | 6.49 | 6.5 | 6.5 | 6.49 | 5.38 |   |   |
| 2025-08-19 09:00 | 10.17 | 8.19 | 6.25 | 6.26 | 6.24 | 6.25 | 5.06 |   |   |
| 2025-08-19 10:00 | 10.11 | 8.04 | 6.04 | 6.05 | 6.04 | 6.03 | 4.84 |   |   |
| 2025-08-19 11:00 | 10 | 7.91 | 5.9 | 5.9 | 5.9 | 5.89 | 4.72 |   | 0.0084 |
| 2025-08-19 12:00 | 9.93 | 7.82 | 5.84 | 5.84 | 5.84 | 5.85 | 4.71 |   | 0.0084 |
| 2025-08-19 13:00 | 9.88 | 7.79 | 5.9 | 5.89 | 5.9 | 5.9 | 4.85 |   | 0.0084 |
| 2025-08-19 14:00 | 9.85 | 7.84 | 6.08 | 6.08 | 6.08 | 6.08 | 5.14 |   | 0.0084 |
| 2025-08-19 15:00 | 9.88 | 7.99 | 6.37 | 6.39 | 6.38 | 6.39 | 5.61 |   | 0.0084 |
| 2025-08-19 16:00 | 9.97 | 8.18 | 6.76 | 6.76 | 6.77 | 6.76 | 6.08 |   | 0.0084 |
| 2025-08-19 17:00 | 10.11 | 8.42 | 7.1 | 7.12 | 7.12 | 7.11 | 6.45 |   | 0.0083 |
| 2025-08-19 18:00 | 10.26 | 8.65 | 7.34 | 7.34 | 7.33 | 7.34 | 6.64 |   | 0.0083 |

… (1,973 more rows in the original file)

**Sheet: TestData**

| Pumping test, March 2026: logger record and tide-corrected drawdown |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corrected drawdown = level predicted from MW-20 and the river (relation fitted before pumping) less measured level. MW-20 (N 2310) is beyond the influence of PW-1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fit to 5 to 9 March, before pumping | PW-1 | OW-1 | OW-2 | OW-3 | MW-15 | MW-16 |   |   |   |   |   |   |   |   |
| Constant | -0.1911 | -0.1863 | -0.1108 | -0.1738 | 0.0069 | 0.0035 |   |   |   |   |   |   |   |   |
| MW-20 coefficient | 0.608 | 0.6187 | 0.8326 | 0.4394 | 0.9981 | 0.9996 |   |   |   |   |   |   |   |   |
| River coefficient | 0.4105 | 0.3991 | 0.1778 | 0.5771 | 0.0012 | 0 |   |   |   |   |   |   |   |   |
| Fit error, rms (ft) | 0.0208 | 0.0061 | 0.0055 | 0.0075 | 0.0054 | 0.0059 |   |   | Window from |   | to |   |   |   |
| Steady drawdown, last 24 h (ft) | 4.7868 | 0.7385 | 0.574 | 0.5832 | 0.3299 | 0.3951 |   |   | 2026-03-12 10:00 |   | 2026-03-13 10:00 |   |   |   |
| Uncorrected change, start to end (ft) | 2.7875 | -1.2666 | -1.3956 | -1.4407 | -1.6002 | -1.5379 |   |   |   |   |   |   |   |   |
| The last row shows why correction matters: the river rose during the test and most of the drawdown would be hidden. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time (PST) | PW-1 | OW-1 | OW-2 | OW-3 | MW-15 | MW-16 | MW-20 | SW-1 | PW-1 s (ft) | OW-1 s (ft) | OW-2 s (ft) | OW-3 s (ft) | MW-15 s (ft) | MW-16 s (ft) |
| 2026-03-05 | 8.55 | 8.561 | 8.682 | 8.468 | 8.783 | 8.79 | 8.786 | 8.27 | -0.0046 | -0.0105 | -0.0075 | -0.0082 | 0.0032 | -0.0038 |
| 2026-03-05 00:10 | 8.53 | 8.547 | 8.669 | 8.449 | 8.788 | 8.783 | 8.787 | 8.26 | 0.0119 | 0.0001 | 0.0046 | 0.0055 | -0.0008 | 0.0042 |
| 2026-03-05 00:20 | 8.55 | 8.532 | 8.666 | 8.439 | 8.779 | 8.779 | 8.768 | 8.23 | -0.032 | -0.0086 | -0.0136 | -0.0102 | -0.0108 | -0.0108 |
| 2026-03-05 00:30 | 8.53 | 8.519 | 8.643 | 8.421 | 8.755 | 8.765 | 8.765 | 8.2 | -0.0261 | -0.0094 | 0.0016 | -0.0108 | 0.0102 | 0.0002 |
| 2026-03-05 00:40 | 8.49 | 8.493 | 8.637 | 8.405 | 8.753 | 8.743 | 8.748 | 8.21 | 0.0076 | 0.01 | -0.0048 | 0.0035 | -0.0048 | 0.0052 |
| 2026-03-05 00:50 | 8.47 | 8.479 | 8.611 | 8.382 | 8.739 | 8.737 | 8.729 | 8.17 | -0.0003 | -0.0037 | -0.0017 | -0.0049 | -0.0098 | -0.0078 |
| 2026-03-05 01:00 | 8.45 | 8.453 | 8.591 | 8.36 | 8.724 | 8.721 | 8.717 | 8.15 | 0.0042 | 0.0069 | 0.0048 | 0.0002 | -0.0068 | -0.0038 |
| 2026-03-05 01:10 | 8.44 | 8.441 | 8.576 | 8.331 | 8.706 | 8.704 | 8.702 | 8.12 | -0.0073 | -0.0024 | 0.0019 | 0.0053 | -0.0038 | -0.0018 |
| 2026-03-05 01:20 | 8.42 | 8.418 | 8.563 | 8.318 | 8.693 | 8.682 | 8.69 | 8.09 | -0.0069 | 0.0012 | -0.0004 | -0.0043 | -0.0028 | 0.0082 |
| 2026-03-05 01:30 | 8.36 | 8.403 | 8.546 | 8.298 | 8.666 | 8.676 | 8.674 | 8.06 | 0.0311 | -0.0056 | -0.002 | -0.0086 | 0.0082 | -0.0018 |
| 2026-03-05 01:40 | 8.37 | 8.377 | 8.52 | 8.273 | 8.65 | 8.658 | 8.644 | 8.04 | -0.0054 | -0.0062 | -0.0046 | -0.0083 | -0.0058 | -0.0138 |
| 2026-03-05 01:50 | 8.32 | 8.355 | 8.507 | 8.251 | 8.636 | 8.634 | 8.631 | 8.02 | 0.0285 | -0.0002 | -0.006 | -0.0036 | -0.0048 | -0.0027 |
| 2026-03-05 02:00 | 8.33 | 8.336 | 8.482 | 8.231 | 8.615 | 8.612 | 8.619 | 8 | 0.003 | 0.0034 | 0.0055 | -0.0004 | 0.0042 | 0.0073 |
| 2026-03-05 02:10 | 8.32 | 8.316 | 8.463 | 8.211 | 8.591 | 8.592 | 8.598 | 7.97 | -0.0121 | -0.0016 | 0.0017 | -0.0069 | 0.0072 | 0.0063 |
| 2026-03-05 02:20 | 8.27 | 8.298 | 8.445 | 8.183 | 8.582 | 8.574 | 8.58 | 7.96 | 0.0229 | 0.0013 | 0.0029 | 0.0074 | -0.0018 | 0.0063 |
| 2026-03-05 02:30 | 8.27 | 8.272 | 8.433 | 8.165 | 8.565 | 8.564 | 8.563 | 7.91 | -0.008 | -0.0032 | -0.0081 | -0.0109 | -0.0018 | -0.0007 |
| 2026-03-05 02:40 | 8.24 | 8.251 | 8.409 | 8.147 | 8.543 | 8.536 | 8.546 | 7.9 | 0.0076 | 0.0033 | -0.0001 | -0.0062 | 0.0032 | 0.0103 |
| 2026-03-05 02:50 | 8.22 | 8.231 | 8.392 | 8.127 | 8.528 | 8.53 | 8.531 | 7.89 | 0.0144 | 0.01 | 0.0027 | 0.0015 | 0.0032 | 0.0013 |
| 2026-03-05 03:00 | 8.25 | 8.224 | 8.367 | 8.104 | 8.513 | 8.508 | 8.507 | 7.86 | -0.0426 | -0.0098 | 0.0024 | -0.0034 | -0.0058 | -0.0007 |
| 2026-03-05 03:10 | 8.21 | 8.197 | 8.357 | 8.082 | 8.484 | 8.494 | 8.484 | 7.86 | -0.0165 | 0.003 | -0.0068 | 0.0085 | 0.0003 | -0.0097 |
| 2026-03-05 03:20 | 8.19 | 8.183 | 8.341 | 8.074 | 8.475 | 8.48 | 8.478 | 7.83 | -0.0125 | 0.0013 | -0.0011 | -0.0035 | 0.0033 | -0.0017 |
| 2026-03-05 03:30 | 8.16 | 8.165 | 8.33 | 8.059 | 8.458 | 8.471 | 8.459 | 7.81 | -0.0023 | -0.0004 | -0.0095 | -0.0084 | 0.0013 | -0.0117 |
| 2026-03-05 03:40 | 8.16 | 8.158 | 8.306 | 8.048 | 8.447 | 8.45 | 8.44 | 7.79 | -0.022 | -0.0132 | -0.0049 | -0.0172 | -0.0067 | -0.0097 |
| 2026-03-05 03:50 | 8.13 | 8.138 | 8.292 | 8.028 | 8.428 | 8.432 | 8.433 | 7.78 | -0.0004 | -0.0015 | 0.0015 | -0.0061 | 0.0053 | 0.0013 |
| 2026-03-05 04:00 | 8.13 | 8.131 | 8.278 | 8.01 | 8.415 | 8.421 | 8.417 | 7.76 | -0.0183 | -0.0124 | -0.0014 | -0.0067 | 0.0023 | -0.0037 |
| 2026-03-05 04:10 | 8.09 | 8.111 | 8.267 | 8.003 | 8.409 | 8.408 | 8.407 | 7.77 | 0.0197 | 0.0054 | 0.0031 | 0.0017 | -0.0017 | -0.0007 |
| 2026-03-05 04:20 | 8.1 | 8.104 | 8.261 | 7.99 | 8.404 | 8.396 | 8.388 | 7.75 | -0.0101 | -0.0073 | -0.0103 | -0.0052 | -0.0157 | -0.0077 |
| 2026-03-05 04:30 | 8.08 | 8.096 | 8.245 | 7.978 | 8.381 | 8.386 | 8.388 | 7.74 | 0.0058 | -0.0033 | 0.0039 | 0.001 | 0.0073 | 0.0023 |
| 2026-03-05 04:40 | 8.05 | 8.089 | 8.244 | 7.967 | 8.383 | 8.373 | 8.376 | 7.73 | 0.0244 | -0.0077 | -0.0068 | 0.001 | -0.0067 | 0.0033 |
| 2026-03-05 04:50 | 8.11 | 8.074 | 8.232 | 7.96 | 8.373 | 8.37 | 8.369 | 7.74 | -0.0357 | 0.0069 | 0.0011 | 0.0107 | -0.0036 | -0.0006 |
| 2026-03-05 05:00 | 8.08 | 8.072 | 8.222 | 7.96 | 8.367 | 8.357 | 8.359 | 7.72 | -0.02 | -0.0052 | -0.0008 | -0.0052 | -0.0077 | 0.0024 |
| 2026-03-05 05:10 | 8.05 | 8.07 | 8.219 | 7.958 | 8.363 | 8.362 | 8.354 | 7.74 | 0.0152 | 0.0017 | 0.0016 | 0.0061 | -0.0086 | -0.0076 |
| 2026-03-05 05:20 | 8.03 | 8.061 | 8.214 | 7.96 | 8.352 | 8.352 | 8.357 | 7.74 | 0.037 | 0.0125 | 0.0091 | 0.0054 | 0.0054 | 0.0054 |
| 2026-03-05 05:30 | 8.05 | 8.072 | 8.213 | 7.962 | 8.357 | 8.348 | 8.354 | 7.73 | 0.0111 | -0.0043 | 0.0059 | -0.0037 | -0.0026 | 0.0064 |
| 2026-03-05 05:40 | 8.05 | 8.074 | 8.225 | 7.967 | 8.347 | 8.355 | 8.351 | 7.74 | 0.0133 | -0.0042 | -0.0069 | -0.0042 | 0.0044 | -0.0036 |
| 2026-03-05 05:50 | 8.06 | 8.08 | 8.227 | 7.981 | 8.352 | 8.358 | 8.35 | 7.77 | 0.015 | 0.0012 | -0.0044 | -0.0013 | -0.0016 | -0.0076 |
| 2026-03-05 06:00 | 8.05 | 8.081 | 8.226 | 7.983 | 8.361 | 8.36 | 8.361 | 7.77 | 0.0317 | 0.007 | 0.0058 | 0.0015 | 0.0004 | 0.0014 |
| 2026-03-05 06:10 | 8.08 | 8.098 | 8.237 | 8.001 | 8.37 | 8.361 | 8.364 | 7.79 | 0.0118 | -0.0002 | 0.0009 | -0.0036 | -0.0056 | 0.0034 |
| 2026-03-05 06:20 | 8.11 | 8.113 | 8.256 | 8.008 | 8.371 | 8.371 | 8.379 | 7.8 | -0.005 | -0.0019 | -0.0039 | 0.0017 | 0.0084 | 0.0083 |
| 2026-03-05 06:30 | 8.13 | 8.132 | 8.261 | 8.027 | 8.38 | 8.39 | 8.385 | 7.84 | -0.0049 | -0.0012 | 0.0032 | 0.0084 | 0.0054 | -0.0047 |
| 2026-03-05 06:40 | 8.1 | 8.145 | 8.282 | 8.05 | 8.404 | 8.411 | 8.402 | 7.84 | 0.0354 | -0.0037 | -0.0036 | -0.0071 | -0.0016 | -0.0087 |
| 2026-03-05 06:50 | 8.17 | 8.172 | 8.302 | 8.07 | 8.421 | 8.42 | 8.42 | 7.89 | -0.0031 | 0.0004 | 0.0003 | 0.0097 | -0.0006 | 0.0003 |
| 2026-03-05 07:00 | 8.17 | 8.203 | 8.322 | 8.111 | 8.442 | 8.44 | 8.436 | 7.93 | 0.023 | -0.0048 | 0.0007 | -0.0012 | -0.0055 | -0.0037 |
| 2026-03-05 07:10 | 8.2 | 8.222 | 8.347 | 8.136 | 8.461 | 8.463 | 8.463 | 7.95 | 0.0176 | 0.0009 | 0.0017 | -0.0028 | 0.0024 | 0.0003 |
| 2026-03-05 07:20 | 8.24 | 8.253 | 8.374 | 8.172 | 8.481 | 8.482 | 8.48 | 8 | 0.0085 | 0.0004 | -0.0022 | -0.0025 | -0.0005 | -0.0017 |
| 2026-03-05 07:30 | 8.27 | 8.286 | 8.405 | 8.212 | 8.518 | 8.517 | 8.518 | 8.03 | 0.0139 | 0.0029 | 0.0037 | -0.0085 | 0.0004 | 0.0013 |
| 2026-03-05 07:40 | 8.33 | 8.318 | 8.431 | 8.245 | 8.546 | 8.54 | 8.54 | 8.08 | -0.0122 | 0.0044 | 0.0049 | -0.0029 | -0.0056 | 0.0003 |
| 2026-03-05 07:50 | 8.37 | 8.36 | 8.472 | 8.29 | 8.575 | 8.574 | 8.572 | 8.13 | -0.0122 | 0.0022 | -0.0005 | -0.005 | -0.0026 | -0.0017 |
| 2026-03-05 08:00 | 8.39 | 8.408 | 8.509 | 8.317 | 8.617 | 8.604 | 8.606 | 8.18 | 0.009 | -0.0048 | -0.0003 | 0.0118 | -0.0106 | 0.0023 |

… (2,322 more rows in the original file)

(1 chart on this sheet)

**Sheet: Aquifer**

| Aquifer properties from the March 2026 test |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. Pumping rate from the totalizer (field book) |   |   |   |   |   |   |   |
| Totalizer, pump on 10 Mar 10:00 (gal) | 421026 |   |   |   |   |   |   |
| Totalizer, pump off 13 Mar 10:00 (gal) | 481293 |   |   |   |   |   |   |
| Minutes pumped (72 h less 23 min generator stop) | 4297 |   |   |   |   |   |   |
| Mean rate, whole test (gpm) | 14.0254 |   |   |   |   |   |   |
| Rate, 11 Mar 18:35 to end (gpm) | 13.9501 | The rotameter read 16 to 17 gpm. It is uncalibrated and had iron slime on the float. Using it would overstate T by about 20 percent. |   |   |   |   |   |
| Meter reads high by | 0.006 |   |   |   |   |   |   |
| Rate used (gpm) | 13.8669 |   |   |   |   |   |   |
| 2. Transmissivity from steady drawdown: s = Q / (2 pi T) x ln(r' / r). River is a fixed-head boundary (image well) |   |   |   |   |   |   |   |
| Drawdown stops growing within about two hours and then holds for 70 hours. A sand this size without a boundary would keep drawing down. The river is feeding it. |   |   |   |   |   |   |   |
| Well | Easting | Northing | r to PW-1 (ft) | r' to image (ft) | Drawdown s (ft) | ln(r'/r) | T (ft2/day) |
| OW-1 | 1065 | 1436 | 16.0312 | 129.988 | 0.7385 | 2.0929 | 1204.01 |
| OW-2 | 1094 | 1414 | 30.5941 | 158.114 | 0.574 | 1.6425 | 1215.67 |
| OW-3 | 1044 | 1426 | 20.8806 | 108.166 | 0.5832 | 1.6449 | 1198.31 |
| MW-15 | 1120 | 1375 | 71.8401 | 189.423 | 0.3299 | 0.9695 | 1248.55 |
| MW-16 | 1120 | 1435 | 57.9741 | 184.61 | 0.3951 | 1.1583 | 1245.49 |
|   |   |   |   |   |   | Least squares, all five | 1213.18 |
|   |   |   |   |   |   | Adopted | 1220 |
|   |   |   |   |   |   | K = T / b (ft/day) | 64.2105 |
|   |   |   |   |   |   | Range, single wells | 1,198 to 1,249 |
| 3. How T changes with the assumed river boundary |   |   |   |   |   |   |   |
| River boundary Easting (ft) | OW-1 | OW-2 | OW-3 | MW-15 | MW-16 | T, least sq. | T vs adopted |
| 990 | 2.2351 | 1.7615 | 1.8143 | 1.0674 | 1.2608 | 1312.59 | 0.0759 |
| 995 | 2.1665 | 1.7038 | 1.7332 | 1.0196 | 1.2108 | 1264.5 | 0.0365 |
| 1000 | 2.0929 | 1.6425 | 1.6449 | 0.9695 | 1.1583 | 1213.18 | -0.0056 |
| 1003 | 2.046 | 1.6039 | 1.5879 | 0.9383 | 1.1253 | 1180.66 | -0.0322 |
| 1006 | 1.9969 | 1.5636 | 1.5275 | 0.9062 | 1.0913 | 1146.7 | -0.0601 |
| Columns B to F are ln(r'/r). E 995 to E 1006 is the plausible range: T changes by about 5 percent either way. |   |   |   |   |   |   |   |
| Independent check: a least-squares fit of the full early-time record (Theis with image well, first 32 hours, five wells) gave T = 1,220 ft2/day, S = 0.0009 and a river boundary at E 1000, rms error 0.008 ft. |   |   |   |   |   |   |   |
| The 2022 slug tests gave 510 ft2/day. They test a few feet around 2-inch wells that have 10-ft screens in the upper half of the sand and were only surged and bailed. |   |   |   |   |   |   |   |
| 4. Step test of PW-1, 9 March 2026: s = B Q + C Q^2 |   |   |   |   |   |   |   |
| Step | Gallons pumped | Minutes | Q (gpm) | Drawdown at end (ft) | s / Q |   |   |
| 1 | 246 | 60 | 4.1 | 0.8278 | 0.2019 |   |   |
| 2 | 480 | 60 | 8 | 2.0644 | 0.2581 |   |   |
| 3 | 726 | 60 | 12.1 | 3.8235 | 0.316 |   |   |
| 4 | 954 | 60 | 15.9 | 5.8533 | 0.3681 |   |   |
| B (ft/gpm), from fit | 0.1447 | adopted | 0.146 |   |   |   |   |
| C (ft/gpm2), from fit | 0.0141 | adopted | 0.0141 |   |   |   |   |
| Check: drawdown at 14 gpm, predicted (ft) | 4.8076 | measured, 72-h test | 4.7868 |   |   |   |   |
| Check: B from T alone, 8-inch borehole (ft/gpm) | 0.1495 |   |   |   |   |   |   |

**Sheet: PumpLevels**

| Pumping levels at the lowest water of the year |   |   |   |   |   |
|---|---|---|---|---|---|
| Rule: pumping level stays at least 1 ft above the top of the sand. Static level at each well is taken on a straight line between river and MW-15 at their lowest recorded hour. |   |   |   |   |   |
| Interference (ft per gpm): column well, from row well | EW-1 | EW-2 | PW-1 | EW-3 | EW-4 |
| EW-1 | 0 | 0.0153 | 0.0051 | 0.0029 | 0.002 |
| EW-2 | 0.0153 | 0 | 0.0111 | 0.0048 | 0.003 |
| PW-1 | 0.0051 | 0.0111 | 0 | 0.0158 | 0.0077 |
| EW-3 | 0.0029 | 0.0048 | 0.0158 | 0 | 0.0217 |
| EW-4 | 0.002 | 0.003 | 0.0077 | 0.0217 | 0 |
| Proposed rates |   |   |   |   |   |
|   | EW-1 | EW-2 | PW-1 | EW-3 | EW-4 |
| Rate (gpm) | 3 | 10 | 6 | 11 | 0 |
| Lowest static level (ft NAVD88) | 4.485 | 4.4387 | 4.5313 | 4.624 | 4.7167 |
| Floor: top of sand + 1 ft | 1.1 | 0.9 | 0.9 | 1.1 | 1.2 |
| Own drawdown B Q + C Q^2 (ft) | 0.5649 | 2.87 | 1.3836 | 3.3121 | 0 |
| Drawdown from the other wells (ft) | 0.215 | 0.1656 | 0.3007 | 0.1517 | 0.3215 |
| Pumping level (ft NAVD88) | 3.7051 | 1.403 | 2.8471 | 1.1602 | 4.3952 |
| Room above the floor (ft) | 2.6051 | 0.503 | 1.9471 | 0.0602 | not pumped |
| Rule met? | YES |   |   |   |   |
| Budget layout (PW-1, EW-1, EW-4 at 10 gpm) |   |   |   |   |   |
|   | EW-1 | EW-2 | PW-1 | EW-3 | EW-4 |
| Rate (gpm) | 10 | 0 | 10 | 0 | 10 |
| Lowest static level (ft NAVD88) | 4.485 | 4.4387 | 4.5313 | 4.624 | 4.7167 |
| Floor: top of sand + 1 ft | 1.1 | 0.9 | 0.9 | 1.1 | 1.2 |
| Own drawdown B Q + C Q^2 (ft) | 2.87 | 0 | 2.87 | 0 | 2.87 |
| Drawdown from the other wells (ft) | 0.0713 | 0.2945 | 0.1278 | 0.4041 | 0.0971 |
| Pumping level (ft NAVD88) | 1.5437 | 4.1441 | 1.5335 | 4.2199 | 1.7495 |
| Room above the floor (ft) | 0.4437 | not pumped | 0.6335 | not pumped | 0.5495 |
| Rule met? | YES |   |   |   |   |
| Largest rate one well can hold with 0.2 ft of interference |   |   |   |   |   |
| Room for own drawdown at EW-3 (ft) | 3.324 |   |   |   |   |
| Largest rate (gpm) | 11.0261 |   |   |   |   |
| So no well in this strip can be asked for more than about 11 gpm at lowest water. EW-3 is the well at its limit; its pump slows on level control if the floor is reached. |   |   |   |   |   |

**Sheet: Capture**

| Capture at the proposed rates: water balance along the river line |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closed-form solution: uniform flow to a fixed-head river, each well with an image well. Independent of the particle tracking. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Equations |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discharge to the river per foot at Northing y:  q(y) = f T i - SUM\[ Q d / (pi (d^2 + (y - yw)^2)) \].  Negative means river water moves inland toward the wells. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow across the river line south of y:  FR(y) = f T i y - SUM\[ Q/pi x (atan((y - yw)/d) + pi/2) \].     Flow across the transect south of y:  FT(y) = f T i y + SUM\[ Q/(2 pi) x (atan((y - yw)/(X - d)) - atan((y - yw)/(X + d))) \]. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Between the southmost and northmost points where q = 0 no groundwater reaches the river. The streamlines through those two points bound the capture zone, so FT(south edge) = FR(ys) and FT(north edge) = FR(yn) + total pumping. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor f multiplies T x i. f = 1.00 is the calculated condition. The largest f that still contains the target is the allowance the design carries. Valid while q(y) is negative at the wells; small well EW-1 is covered by the Trace sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | f = 1.00 | f = allowance | 3-day high gradient | Wet season |   |   |   |   |   |   |   |   |   |
| Factor f on T x i | 1 | 1.12 | 1.0345 | 0.4828 |   |   |   |   |   |   |   |   |   |
| South point on river where q = 0, ys (N) | 1272.39 | 1284.46 | 1276.07 | 1203.96 |   |   |   |   |   |   |   |   |   |
| North point on river where q = 0, yn (N) | 1530.5 | 1515.95 | 1526.73 | 1590.64 |   |   |   |   |   |   |   |   |   |
| River water drawn in (gpm) | 2.9337 | 1.3124 | 2.4499 | 12.0302 |   |   |   |   |   |   |   |   |   |
| Leak to river between ys and yn (gpm) | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Capture zone at transect, south edge (N) | 1192.36 | 1201.78 | 1195.16 | 1135.42 |   |   |   |   |   |   |   |   |   |
| Capture zone at transect, north edge (N) | 1604.32 | 1595.28 | 1601.66 | 1663.13 |   |   |   |   |   |   |   |   |   |
| Room beyond target, south (ft) | 17.4836 | 8.0679 | 14.6811 | 74.4275 |   |   |   |   |   |   |   |   |   |
| Room beyond target, north (ft) | 9.1926 | 0.1538 | 6.532 | 68.0025 |   |   |   |   |   |   |   |   |   |
| Target contained? | YES | YES | YES | YES |   |   |   |   |   |   |   |   |   |
| Width of capture zone at transect (ft) | 411.956 | 393.502 | 406.493 | 527.71 |   |   |   |   |   |   |   |   |   |
| Width far upgradient, total groundwater / (f T i) (ft) | 490.886 | 464.545 | 483.004 | 675.095 |   |   |   |   |   |   |   |   |   |
| Particle tracking gives 1192.3 and 1604.3 at f = 1.00 and loses the first foot of target at f = 1.122 (north limit). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Northing y | Well term (ft2/day) | q(y), f=1.00 | zero point, f=1.00 | FT(y), f=1.00 | q(y), allowance | zero point, allowance | FT(y), allowance | q(y), 3-day high | zero point, 3-day high | FT(y), 3-day high | q(y), wet | zero point, wet | FT(y), wet |
| 900 | 0.4975 | 10.1165 |   | 9329.3 | 11.3902 |   | 10475.6 | 10.4825 |   | 9658.7 | 4.6265 |   | 4388.3 |
| 901 | 0.4997 | 10.1143 |   | 9339.51 | 11.388 |   | 10487.1 | 10.4803 |   | 9669.28 | 4.6243 |   | 4393.02 |
| 902 | 0.5019 | 10.1121 |   | 9349.72 | 11.3858 |   | 10498.6 | 10.4781 |   | 9679.85 | 4.6221 |   | 4397.74 |
| 903 | 0.504 | 10.11 |   | 9359.92 | 11.3836 |   | 10510.1 | 10.476 |   | 9690.42 | 4.62 |   | 4402.45 |
| 904 | 0.5062 | 10.1078 |   | 9370.12 | 11.3814 |   | 10521.5 | 10.4738 |   | 9700.99 | 4.6178 |   | 4407.16 |
| 905 | 0.5085 | 10.1055 |   | 9380.33 | 11.3792 |   | 10533 | 10.4715 |   | 9711.56 | 4.6155 |   | 4411.88 |
| 906 | 0.5107 | 10.1033 |   | 9390.53 | 11.377 |   | 10544.5 | 10.4693 |   | 9722.12 | 4.6133 |   | 4416.59 |
| 907 | 0.5129 | 10.1011 |   | 9400.73 | 11.3747 |   | 10556 | 10.4671 |   | 9732.69 | 4.6111 |   | 4421.3 |
| 908 | 0.5152 | 10.0988 |   | 9410.92 | 11.3725 |   | 10567.4 | 10.4648 |   | 9743.25 | 4.6088 |   | 4426 |
| 909 | 0.5175 | 10.0965 |   | 9421.12 | 11.3702 |   | 10578.9 | 10.4625 |   | 9753.81 | 4.6065 |   | 4430.71 |
| 910 | 0.5198 | 10.0942 |   | 9431.31 | 11.3679 |   | 10590.4 | 10.4602 |   | 9764.37 | 4.6042 |   | 4435.41 |
| 911 | 0.5221 | 10.0919 |   | 9441.51 | 11.3656 |   | 10601.8 | 10.4579 |   | 9774.93 | 4.6019 |   | 4440.12 |
| 912 | 0.5244 | 10.0896 |   | 9451.7 | 11.3633 |   | 10613.3 | 10.4556 |   | 9785.49 | 4.5996 |   | 4444.82 |
| 913 | 0.5268 | 10.0872 |   | 9461.89 | 11.3609 |   | 10624.8 | 10.4532 |   | 9796.05 | 4.5972 |   | 4449.52 |
| 914 | 0.5291 | 10.0849 |   | 9472.08 | 11.3586 |   | 10636.2 | 10.4509 |   | 9806.6 | 4.5949 |   | 4454.22 |
| 915 | 0.5315 | 10.0825 |   | 9482.27 | 11.3562 |   | 10647.7 | 10.4485 |   | 9817.16 | 4.5925 |   | 4458.92 |
| 916 | 0.5339 | 10.0801 |   | 9492.45 | 11.3538 |   | 10659.1 | 10.4461 |   | 9827.71 | 4.5901 |   | 4463.61 |
| 917 | 0.5363 | 10.0777 |   | 9502.64 | 11.3514 |   | 10670.6 | 10.4437 |   | 9838.26 | 4.5877 |   | 4468.31 |
| 918 | 0.5387 | 10.0753 |   | 9512.82 | 11.349 |   | 10682.1 | 10.4413 |   | 9848.81 | 4.5853 |   | 4473 |
| 919 | 0.5411 | 10.0729 |   | 9523 | 11.3465 |   | 10693.5 | 10.4389 |   | 9859.36 | 4.5829 |   | 4477.69 |
| 920 | 0.5436 | 10.0704 |   | 9533.18 | 11.3441 |   | 10705 | 10.4364 |   | 9869.9 | 4.5804 |   | 4482.38 |
| 921 | 0.5461 | 10.0679 |   | 9543.36 | 11.3416 |   | 10716.4 | 10.4339 |   | 9880.45 | 4.5779 |   | 4487.07 |
| 922 | 0.5486 | 10.0654 |   | 9553.54 | 11.3391 |   | 10727.9 | 10.4314 |   | 9890.99 | 4.5754 |   | 4491.76 |
| 923 | 0.5511 | 10.0629 |   | 9563.71 | 11.3366 |   | 10739.3 | 10.4289 |   | 9901.53 | 4.5729 |   | 4496.44 |
| 924 | 0.5536 | 10.0604 |   | 9573.89 | 11.3341 |   | 10750.8 | 10.4264 |   | 9912.07 | 4.5704 |   | 4501.13 |
| 925 | 0.5562 | 10.0578 |   | 9584.06 | 11.3315 |   | 10762.2 | 10.4238 |   | 9922.61 | 4.5678 |   | 4505.81 |
| 926 | 0.5587 | 10.0553 |   | 9594.23 | 11.3289 |   | 10773.7 | 10.4213 |   | 9933.15 | 4.5653 |   | 4510.49 |
| 927 | 0.5613 | 10.0527 |   | 9604.4 | 11.3264 |   | 10785.1 | 10.4187 |   | 9943.68 | 4.5627 |   | 4515.17 |
| 928 | 0.5639 | 10.0501 |   | 9614.57 | 11.3238 |   | 10796.5 | 10.4161 |   | 9954.22 | 4.5601 |   | 4519.85 |
| 929 | 0.5665 | 10.0475 |   | 9624.74 | 11.3211 |   | 10808 | 10.4135 |   | 9964.75 | 4.5575 |   | 4524.53 |
| 930 | 0.5692 | 10.0448 |   | 9634.9 | 11.3185 |   | 10819.4 | 10.4108 |   | 9975.28 | 4.5548 |   | 4529.2 |
| 931 | 0.5718 | 10.0422 |   | 9645.07 | 11.3158 |   | 10830.9 | 10.4082 |   | 9985.81 | 4.5522 |   | 4533.88 |
| 932 | 0.5745 | 10.0395 |   | 9655.23 | 11.3132 |   | 10842.3 | 10.4055 |   | 9996.34 | 4.5495 |   | 4538.55 |
| 933 | 0.5772 | 10.0368 |   | 9665.39 | 11.3105 |   | 10853.7 | 10.4028 |   | 10006.9 | 4.5468 |   | 4543.22 |
| 934 | 0.5799 | 10.0341 |   | 9675.55 | 11.3078 |   | 10865.2 | 10.4001 |   | 10017.4 | 4.5441 |   | 4547.89 |
| 935 | 0.5827 | 10.0313 |   | 9685.7 | 11.305 |   | 10876.6 | 10.3973 |   | 10027.9 | 4.5413 |   | 4552.55 |
| 936 | 0.5854 | 10.0286 |   | 9695.86 | 11.3023 |   | 10888 | 10.3946 |   | 10038.4 | 4.5386 |   | 4557.22 |
| 937 | 0.5882 | 10.0258 |   | 9706.01 | 11.2995 |   | 10899.5 | 10.3918 |   | 10049 | 4.5358 |   | 4561.88 |

… (963 more rows in the original file)

(1 chart on this sheet)

**Sheet: Trace**

| Streamline check: proposed rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Default starts are the two limits of the target and the water beside each divide between wells. All must end at a well. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | d (ft) | yw (N) | Q (gpm) | Q (ft3/d) |   | Factor f on T x i |   |   | 1 |   |   |   |   |   |   |
| EW-1 | 60 | 1245 | 3 | 577.5 |   | Uniform flow f T i (ft2/day) |   |   | 10.614 |   |   |   |   |   |   |
| EW-2 | 56 | 1320 | 10 | 1925 |   |   |   |   |   |   |   |   |   |   |   |
| PW-1 | 64 | 1420 | 6 | 1155 |   | Type any start Northing in the blue cells of row 12. Each block follows the water from the transect (E 1120) to where it ends. |   |   |   |   |   |   |   |   |   |
| EW-3 | 72 | 1505 | 11 | 2117.5 |   | Method: midpoint steps along the velocity direction; step 12 percent of distance to nearest well, 0.3 to 3 ft. |   |   |   |   |   |   |   |   |   |
| EW-4 | 80 | 1575 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Start Northing | 1209.84 |   |   |   |   |   |   |   |   |   | 1249 |   |   |   |   |
| Ends at | EW-1 |   |   |   |   |   |   |   |   |   | EW-1 |   |   |   |   |
| Final N | 1244.18 |   |   |   |   |   |   |   |   |   | 1245.38 |   |   |   |   |
|   | x from river | y (N) | to well | vx | vy | step | x mid | y mid | vx mid | vy mid | x from river | y (N) | to well | vx | vy |
|   | 120 | 1209.84 | 69.5405 | -10.6629 | 2.5003 | 3 | 118.54 | 1210.19 | -10.6546 | 2.5396 | 120 | 1249 | 60.1332 | -11.666 | 2.5883 |
|   | 117.082 | 1210.54 | 66.6768 | -10.6463 | 2.5801 | 3 | 115.624 | 1210.89 | -10.6377 | 2.622 | 117.073 | 1249.66 | 57.2625 | -11.6946 | 2.6536 |
|   | 114.169 | 1211.26 | 63.8183 | -10.6291 | 2.6653 | 3 | 112.714 | 1211.62 | -10.6203 | 2.7101 | 114.149 | 1250.33 | 54.4102 | -11.7252 | 2.7178 |
|   | 111.262 | 1212 | 60.9655 | -10.6116 | 2.7565 | 3 | 109.81 | 1212.38 | -10.6026 | 2.8046 | 111.228 | 1251.01 | 51.5793 | -11.7577 | 2.7798 |
|   | 108.362 | 1212.77 | 58.119 | -10.5937 | 2.8546 | 3 | 106.913 | 1213.16 | -10.5846 | 2.9065 | 108.31 | 1251.71 | 48.7731 | -11.7923 | 2.838 |
|   | 105.469 | 1213.56 | 55.2792 | -10.5756 | 2.9607 | 3 | 104.025 | 1213.97 | -10.5663 | 3.017 | 105.394 | 1252.41 | 45.9958 | -11.8288 | 2.8903 |
|   | 102.584 | 1214.39 | 52.4468 | -10.5573 | 3.076 | 3 | 101.144 | 1214.81 | -10.548 | 3.1375 | 102.481 | 1253.13 | 43.2522 | -11.8668 | 2.9339 |
|   | 99.7087 | 1215.24 | 49.6226 | -10.539 | 3.2021 | 3 | 98.2735 | 1215.68 | -10.5296 | 3.2699 | 99.5694 | 1253.85 | 40.548 | -11.9056 | 2.9651 |
|   | 96.8437 | 1216.13 | 46.8072 | -10.5206 | 3.3412 | 3 | 95.4141 | 1216.58 | -10.5112 | 3.4163 | 96.6586 | 1254.58 | 37.8898 | -11.944 | 2.9788 |
|   | 93.9906 | 1217.06 | 44.0015 | -10.5023 | 3.4956 | 3 | 92.5674 | 1217.53 | -10.4928 | 3.5796 | 93.7474 | 1255.31 | 35.2857 | -11.9798 | 2.9687 |
|   | 91.1513 | 1218.03 | 41.2066 | -10.484 | 3.6688 | 3 | 89.7355 | 1218.52 | -10.4744 | 3.7636 | 90.8343 | 1256.02 | 32.745 | -12.0094 | 2.9261 |
|   | 88.328 | 1219.04 | 38.4234 | -10.4655 | 3.8649 | 3 | 86.9209 | 1219.56 | -10.4556 | 3.9731 | 87.9174 | 1256.72 | 30.2789 | -12.0269 | 2.8403 |
|   | 85.5237 | 1220.11 | 35.6531 | -10.4465 | 4.0894 | 3 | 84.1269 | 1220.65 | -10.4359 | 4.2145 | 84.9943 | 1257.4 | 27.9002 | -12.0232 | 2.6976 |
|   | 82.7419 | 1221.23 | 32.8971 | -10.4261 | 4.3498 | 3 | 81.3576 | 1221.81 | -10.4141 | 4.4963 | 82.0622 | 1258.03 | 25.6241 | -11.9839 | 2.4816 |
|   | 79.9877 | 1222.42 | 30.1564 | -10.4029 | 4.6559 | 3 | 78.6185 | 1223.03 | -10.3882 | 4.8301 | 79.1182 | 1258.61 | 23.4676 | -11.887 | 2.1737 |
|   | 77.2673 | 1223.68 | 27.4325 | -10.3742 | 5.0215 | 3 | 75.9172 | 1224.34 | -10.3545 | 5.2322 | 76.3414 | 1259.08 | 21.5693 | -11.7152 | 1.7848 |
|   | 74.5898 | 1225.04 | 24.7263 | -10.3351 | 5.4659 | 2.9672 | 73.2783 | 1225.73 | -10.3068 | 5.7226 | 73.7765 | 1259.43 | 19.9471 | -11.4566 | 1.3316 |
|   | 71.9956 | 1226.48 | 22.0679 | -10.2777 | 6.0103 | 2.6481 | 70.8527 | 1227.15 | -10.2393 | 6.2963 | 71.3939 | 1259.66 | 18.5639 | -11.0996 | 0.8292 |
|   | 69.7398 | 1227.86 | 19.7104 | -10.1988 | 6.6167 | 2.3652 | 68.7477 | 1228.51 | -10.1466 | 6.9347 | 69.1693 | 1259.77 | 17.3873 | -10.6363 | 0.2969 |
|   | 67.7871 | 1229.2 | 17.6158 | -10.0908 | 7.2906 | 2.1139 | 66.9304 | 1229.82 | -10.0208 | 7.643 | 67.0829 | 1259.78 | 16.3893 | -10.0637 | -0.2425 |
|   | 66.1063 | 1230.48 | 15.751 | -9.9455 | 8.0371 | 1.8901 | 65.3713 | 1231.07 | -9.8533 | 8.4262 | 65.1187 | 1259.68 | 15.546 | -9.3842 | -0.7644 |
|   | 64.6698 | 1231.71 | 14.0873 | -9.754 | 8.8614 | 1.6905 | 64.0442 | 1232.28 | -9.6351 | 9.2899 | 63.2647 | 1259.47 | 14.8365 | -8.6062 | -1.2438 |
|   | 63.4529 | 1232.88 | 12.5997 | -9.5072 | 9.7693 | 1.512 | 62.9256 | 1233.42 | -9.3569 | 10.2401 | 61.5116 | 1259.16 | 14.2425 | -7.7438 | -1.6575 |
|   | 62.433 | 1234 | 11.267 | -9.1953 | 10.7672 | 1.352 | 61.994 | 1234.51 | -9.0087 | 11.2834 | 59.8536 | 1258.75 | 13.7479 | -6.8158 | -1.9851 |
|   | 61.5894 | 1235.06 | 10.0708 | -8.8085 | 11.8625 | 1.2085 | 61.2292 | 1235.54 | -8.5804 | 12.4282 | 58.2878 | 1258.23 | 13.338 | -5.8446 | -2.2113 |
|   | 60.9028 | 1236.05 | 8.9955 | -8.3362 | 13.0642 | 1.0795 | 60.6125 | 1236.5 | -8.0613 | 13.6844 | 56.8146 | 1257.6 | 12.9984 | -4.8546 | -2.326 |
|   | 60.3549 | 1236.98 | 8.0279 | -7.7674 | 14.3835 | 0.9633 | 60.126 | 1237.4 | -7.4403 | 15.0642 | 55.4387 | 1256.87 | 12.7137 | -3.8697 | -2.3261 |
|   | 59.9283 | 1237.84 | 7.1567 | -7.0907 | 15.8341 | 0.8588 | 59.7528 | 1238.24 | -6.7053 | 16.583 | 54.1716 | 1256.02 | 12.4642 | -2.9111 | -2.2156 |
|   | 59.6063 | 1238.64 | 6.3723 | -6.2935 | 17.4328 | 0.7647 | 59.4765 | 1239 | -5.8433 | 18.2591 | 53.0381 | 1255.04 | 12.2189 | -1.9923 | -2.0085 |
|   | 59.3733 | 1239.37 | 5.6666 | -5.3621 | 19.1999 | 0.68 | 59.2818 | 1239.7 | -4.8401 | 20.1149 | 52.0982 | 1253.92 | 11.9137 | -1.1089 | -1.7374 |
|   | 59.2142 | 1240.03 | 5.0324 | -4.2813 | 21.1598 | 0.6039 | 59.1543 | 1240.33 | -3.6796 | 22.1768 | 51.5304 | 1252.6 | 11.3823 | -0.2098 | -1.4973 |
|   | 59.1153 | 1240.62 | 4.4635 | -3.0342 | 23.3412 | 0.5356 | 59.0808 | 1240.89 | -2.3437 | 24.4757 | 51.7719 | 1251.26 | 10.3386 | 0.7902 | -1.5957 |
|   | 59.0643 | 1241.16 | 3.9541 | -1.6013 | 25.7775 | 0.4745 | 59.0496 | 1241.39 | -0.8117 | 27.0476 | 52.5201 | 1250.27 | 9.1501 | 1.8303 | -2.0591 |
|   | 59.0501 | 1241.63 | 3.4989 | 0.0397 | 28.5071 | 0.4199 | 59.0504 | 1241.84 | 0.9401 | 29.9335 | 53.3081 | 1249.51 | 8.0673 | 2.9802 | -2.6768 |
|   | 59.0632 | 1242.05 | 3.0931 | 1.9142 | 31.574 | 0.3712 | 59.0745 | 1242.24 | 2.939 | 33.1802 | 54.051 | 1248.88 | 7.1051 | 4.2815 | -3.4168 |
|   | 59.096 | 1242.42 | 2.732 | 4.0516 | 35.0281 | 0.3278 | 59.1148 | 1242.58 | 5.2163 | 36.8408 | 54.7283 | 1248.37 | 6.2552 | 5.7647 | -4.2767 |
|   | 59.142 | 1242.75 | 2.4113 | 6.4856 | 38.9261 | 0.3 | 59.1666 | 1242.89 | 7.861 | 41.055 | 55.337 | 1247.93 | 5.5059 | 7.4582 | -5.2642 |
|   | 59.1984 | 1243.04 | 2.1165 | 9.3709 | 43.5166 | 0.3 | 59.2299 | 1243.19 | 11.1791 | 46.2981 | 55.8804 | 1247.55 | 4.8459 | 9.3919 | -6.3922 |
|   | 59.2688 | 1243.33 | 1.8205 | 13.2016 | 49.5831 | 0.3 | 59.3074 | 1243.48 | 15.6832 | 53.3815 | 56.3634 | 1247.23 | 4.2649 | 11.5983 | -7.6774 |
|   | 59.3533 | 1243.62 | 1.5235 | 18.5315 | 57.997 | 0.3 | 59.399 | 1243.76 | 22.1463 | 63.5085 | 56.7917 | 1246.95 | 3.7533 | 14.1141 | -9.1398 |
|   | 59.4521 | 1243.9 | 1.2254 | 26.4541 | 70.483 | 0.3 | 59.5048 | 1244.04 | 32.2026 | 79.2229 | 57.1708 | 1246.7 | 3.3031 | 16.9809 | -10.8028 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 57.506 | 1246.49 | 2.9068 | 20.2456 | -12.6932 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 57.8021 | 1246.31 | 2.5581 | 23.9619 | -14.8415 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 58.0634 | 1246.15 | 2.2511 | 28.1906 | -17.2829 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 58.3196 | 1245.99 | 1.9512 | 33.6148 | -20.411 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 58.5763 | 1245.84 | 1.6512 | 41.0166 | -24.6757 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 58.8337 | 1245.68 | 1.3512 | 51.7135 | -30.8342 |
|   | 59.5651 | 1244.18 | 0.9266 | 39.4722 | 91.0016 | 0.3 | 59.6248 | 1244.32 | 50.0117 | 106.993 | 59.0917 | 1245.53 | 1.0512 | 68.5262 | -40.5079 |

… (123 more rows and more columns in the original file)

… (8 more sheets in the original file: Trace\_budget, Options, Interruption, Influent, Treatment, Air, Solids, Monitoring)

## Bradford\_St\_Drawings\_11x17.pdf

[Open the file](output/Bradford_St_Drawings_11x17.pdf) · PDF, 300 KB

```
--- page 1 of 2 ---
N 1100
N 1200
N 1300
N 1400
N 1500
N 1600
SITE N
0
60
120 ft
Treatment plant
on existing pad
60 x 50 ft
(Sheet 2)
EW-1 new
3 gpm
EW-2 new
10 gpm
PW-1 existing
6 gpm
EW-3 new
11 gpm
EW-4 reserve location,
not built
WELLS AND DESIGN RATES
Well
Easting
Northing
Rate, gpm
Level at lowest water, ft
Floor*, ft
Status
EW-1
1060
1245
3
3.7
1.1
New, 6-inch
EW-2
1056
1320
10
1.4
0.9
New, 6-inch
PW-1
1064
1420
6
2.8
0.9
Existing
EW-3
1072
1505
11
1.2
1.1
New, 6-inch
Total
30
* Top of Upper Sand plus 1 ft. EW-3 pumps at 1.16 ft against a floor of 1.10 ft at the lowest hour on record.
TARGET AND CAPTURE AT THE TRANSECT (E 1120)
Condition
South edge
North edge
Width (ft)
Contains target?
Target, DEQ letter item 1
N 1210
N 1595
385
Dry season, i = 0.0087 (shown)
N 1192
N 1604
412
Yes
Highest 3 days, i = 0.0090
N 1195
N 1602
406
Yes
Aquifer flow 12 percent higher
N 1202
N 1595
394
Yes
Wet season, i = 0.0042
N 1135
N 1663
528
Yes
HIGHEST RESULTS, MAY 2025 TO FEBRUARY 2026 (ug/L)
MW-11
MW-12
MW-13
MW-14
MW-15
MW-16
MW-17
MW-18
MW-19
TCE (level 5)
<0.2
0.8
3.1
420
1,350
610
48
1.9
<0.2
cDCE (level 70)
1.1
9.4
210
2,100
4,800
6,900
2,400
52
2.4
VC (level 2)
<0.2
0.6
14
120
410
880
640
5.7
0.5
LEGEND
Limit of capture zone at design rates
Bank where river water moves in to the wells
Path of target groundwater to a well
Divide between wells
Target at transect, N 1210 to N 1595
Raw water header
Sanitary lateral
Greenway setback
Extraction well; tint shows the area it captures
Monitoring or observation well
KEY PLAN (1 in = 340 ft)
NOTES
1. Base from drawing 5871-C1 Rev 3 (March 2026). Wells, pad, setback and sewer are as drawn there.
2. Capture zone is for tidal-average levels in the dry season, T = 1,220 ft2/day, river boundary at E 1000 (workbook sheets Capture and Trace).
3. At design rates about 3 gpm of the 30 gpm is river water in the dry season and about 12 gpm in the wet season.
4. EW-4 is held in reserve. It would be built only if EW-3 cannot hold 11 gpm or if water levels show a gap at the north end.
5. No storage tanks are shown because none are needed: target groundwater moves no more than 6 ft in a 36-hour shut-off.
6. Top of sand at new wells to be confirmed in each boring. No well work before DEQ has answered the basis of design.
MH ABM-447
N BRADFORD STREET
MW-03
MW-06
OVERLOOK LAND RECOVERY CO.
ECSI No. 5871
Former Brandvold Pump Works, N Bradford Street, Portland
WELL LAYOUT AND CAPTURE ZONE
Drawn:
Checked:
Scale: 1 in = 60 ft
Grid: site, ft. Vert: NAVD88
Date: May 20, 2026
Base: 5871-C1 Rev 3
SHEET 1
of 2
FOR DEQ REVIEW. NOT FOR CONSTRUCTION

--- page 2 of 2 ---
PROCESS FLOW DIAGRAM
Groundwater containment and treatment, 30 gpm, dry-season design condition. Solid blue: water.  Green: air.  Brown: solids.  Dashed: controls.
3 gpm
10 gpm
6 gpm
11 gpm
Wells: submersible pumps on
variable speed, level control
City sample tap
Tank vents, about 10 scfm
Stack
Dirty backwash
solids
Clear decant and press filtrate back to T-1, 2 gpm at most
Feed pump
New
Albany equipment, reused
Stream
1
2
3
4
5
6
7
8
9
10
Name
EW-1
EW-2
PW-1
EW-3
Raw water,
design
Decant
return
Filtered, to
stripper
Stripper
effluent
Backwash
supply
Discharge
to City
City limit
Flow (gpm)
3.0
10.0
6.0
11.0
30.0
0.7 avg
2.0 max
30.7 avg
32.0 max
30.7 avg
32.0 max
0.6 avg
30.0
32
TCE (ug/L)
1.9
400
823
53
320
320
320
2
2
2
70
cis-1,2-DCE (ug/L)
76
1,900
5,820
1,530
2,400
2,400
2,400
110
110
110
200
Vinyl chloride (ug/L)
5.0
131
665
314
300
300
300
<1
<1
<1
20
Total VOC (ug/L)
84
2,460
7,400
1,920
3,062
3,062
3,062
about 110
about 110
about 110
none set
Iron (mg/L)
17
20
24
21
21
<10
1 or less
1 or less
1 or less
1 or less
10
WATER STREAMS
AIR STREAMS (150 scfm from the stripper)
Compound
A. Stripper
off-gas
mg/m3 | lb/yr
B. After
carbon
mg/m3
C. Stack
mg/m3 | lb/yr
(at most)
DEQ rule
TCE
8.6 | 42
0.9
0.9 | 4.2
cis-1,2-DCE
64.2 | 316
6.4
6.4 | 31.6
Vinyl chloride
8.0 | 39
8.0
0.4 | 2.0
95% removal
Total VOC
81.9 | 403
15
7.8 | 38
90% removal
SOLIDS.  11: clarifier underflow 208 gal/day at 1 percent solids.  12: cake 69 lb/day
at 25 percent solids, about 13 tons/year. Cake, spent carbon and spent media: F001.
NOTES
1. Well concentrations are from the highest results at the transect, weighted by flow (workbook sheet Influent). No credit is taken for river water drawn in.
    Stream 5 is the blend of 1 to 4, rounded up.
2. No VOC removal is counted in T-1, C-1 or F-1. Their vents go to the vapor train. Arsenic (0.012 mg/L), TSS and pH are inside City limits throughout.
3. Stripper effluent is for water at 50 F, 32 gpm and four clean trays. At 68 F, as in the factory sheet, it would be lower. With one tray lost to scale it
    would be about 210 ug/L cis-1,2-DCE, over the limit.
4. Carbon does not hold vinyl chloride, so stream B still carries all of it. V-3 and V-4 remove it. In each pair the first vessel is changed when it breaks
    through and the second moves up.
5. Filter backwash does not go to the head of the plant. It settles in T-2 first; only clear water returns. No water is added to the discharge.
6. Equipment sizes are for process design. Vendor data and jar tests will fix final sizes, doses and media life.
EW-1
EW-2
PW-1
EW-3
T-1
Oxidation tank
750 gal, covered
20 min
C-1
Plate clarifier
130 ft2, covered
F-1 A/B/C
Three 36-in.
multimedia filters
one may be out
AS-1
LP-45 tray stripper
(Albany skid)
4 trays, 150 scfm
50 F design water
sump 180 gal
P-1
Discharge pump,
held to 32 gpm max
FQ-1 / XV-1
Recording meter,
high-flow shutoff
CITY SEWER
MH ABM-447
30 gpm
43,200 gal/day
Hydrogen peroxide, polymer,
pH trim if needed
H-1
Heater 3 kW
50 F to 75 F
V-1, V-2
Carbon, 2 x 1,000 lb
TCE, cDCE
V-3, V-4
Permanganate media
2 x 1,000 lb. VC
B-2
Booster
fan
T-3
Sludge tank,
1,000 gal
FP-1
Filter press
F001 WASTE
Lined roll-off,
manifest, off site
T-2
Backwash settling
tank, 1,500 gal
T-4
Backwash supply,
1,500 gal, treated
Backwash pump,
85 gpm, 10 min/day
CONTROLS
City notice (new cellular dialer), high flow at FQ-1, high level, blower or heater failure,
or vapor alarm: all well pumps stop and XV-1 closes. City allows 30 minutes.
Each well pump slows to hold its water level at least 1 ft above the top of the sand.
1
2
3
4
5
7
8
10
A
B
C
11
12
6
9
OVERLOOK LAND RECOVERY CO.
ECSI No. 5871
Former Brandvold Pump Works, N Bradford Street, Portland
PROCESS FLOW DIAGRAM
Drawn:
Checked:
Scale: none
Grid: site, ft. Vert: NAVD88
Date: May 20, 2026
Base: 5871-C1 Rev 3
SHEET 2
of 2
FOR DEQ REVIEW. NOT FOR CONSTRUCTION
```
