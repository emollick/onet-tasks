# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CST\_B4\_Basis\_of\_Design\_Report.docx

[Open the file](output/CST_B4_Basis_of_Design_Report.docx) · Word document, 278 KB

**Building 4 waste treatment: one page for the owners**

Carthage Surface Technologies. Basis of design report, Rev A, March 27, 2026. The engineering starts on page 2.

Building 4 will have its own waste treatment plant, and all of it fits inside Room 118. Curtis will run it on day shift. It is sized for our 2028 volume from the first day, about 18,600 gallons of rinse water a day, so nothing has to be added later.

Two things are different from what we hoped for.

**First, it cannot be one set of tanks.** The lab report that looked like good news compared its results with Building 1’s permit. Building 4 is a new plant, and federal rules hold new plants to a much tighter cadmium limit, about one seventh of what Building 1 is allowed. When the lab mixed all our rinses together, the water never met the new limits at any setting. The cause is the zinc-nickel rinse. It carries an ingredient that keeps cadmium dissolved. With that rinse kept out, the same lab’s numbers pass. So each kind of water gets its own first step, and the zinc-nickel water joins the rest only after the cadmium is gone.

**Second, one waste besides filter cake still has to leave by truck.** It is the cyanide strip we use on rejected parts. One tank of it would take nearly 700 gallons of bleach to treat here, and some of the cyanide would survive even that. It will leave in small totes, about six in the first year and eight a year in 2028. There will be no tankers.

**We need three things to go right.**

1.  Replace the steel anode baskets and heating coils in the cadmium tank before the move in August. They put iron into the cyanide, and that makes the part bleach cannot destroy.

2.  The Sewer District has to agree to measure our cyanide in the way federal rules allow for plants that treat it. If they say no, we have kept a space for one more filter.

3.  The other spent baths have never been tested in the lab. Each one needs a simple jar test before we treat it. Until it passes, that bath leaves in totes too.

If we order in late April, the equipment arrives in time for first production on October 5.

#### 1. Limits the system is designed to meet

Building 4 is a **new source** under 40 CFR 403.3(m): a new building with its own production, utilities, crew and sewer connection, started long after the 1982 cutoff. That puts it under the metal finishing standards for new sources, **40 CFR 433.17**. Building 1’s permit (MCV-IU-0417) is written under Part 413 for an existing job shop, and by its own terms does not cover another building. District Rule 5.02 local limits also apply. The design uses the stricter value for each pollutant.

**Table 1. Design limits, mg/L**

| **Pollutant**                   | **Federal daily / monthly avg** | **Local daily**         | **Design daily / monthly avg** | **Set by**      |
|---------------------------------|---------------------------------|-------------------------|--------------------------------|-----------------|
| Cadmium                         | 0.11 / 0.07                     | 0.5                     | **0.11 / 0.07**                | 433.17          |
| Chromium, total                 | 2.77 / 1.71                     | 5.0                     | **2.77 / 1.71**                | 433.17          |
| Chromium, hexavalent            | none                            | 0.5                     | **0.5 / none**                 | Rule 5.02       |
| Nickel                          | 3.98 / 2.38                     | 2.3                     | **2.3 / 2.3**                  | Rule 5.02       |
| Zinc                            | 2.61 / 1.48                     | 4.0                     | **2.61 / 1.48**                | 433.17          |
| Cyanide, total                  | 1.20 / 0.65                     | 1.0                     | see 1.2                        | Both            |
| Cyanide, amenable (alternative) | 0.86 / 0.32                     | none                    | **0.86 / 0.32**                | 433.17(b)       |
| Copper                          | 3.38 / 2.07                     | 2.5                     | 2.5 / 2.07                     | Both            |
| Lead                            | 0.69 / 0.43                     | 0.8                     | 0.69 / 0.43                    | 433.17          |
| Silver                          | 0.43 / 0.24                     | 0.8                     | 0.43 / 0.24                    | 433.17          |
| Arsenic; mercury                | none                            | 0.4; 0.002              | 0.4; 0.002                     | Rule 5.02       |
| Total toxic organics            | 2.13 daily                      | none                    | 2.13, by certification         | 433.17          |
| Oil and grease; pH; temperature | none                            | 100; 6.0 to 10.0; 140 F | same                           | Rule 5.02       |
| Flow at MH-4, all sources       | none                            | 20 gpm at any time      | **20 gpm**                     | District letter |

Line 3 does not plate copper, lead, silver, arsenic or mercury, and the project files hold no analyses for them. One full scan should go in with the baseline monitoring report. Dithiocarbamate products are banned by the District and are not used, although one gave the lowest nickel in the lab.

##### 1.1 Where samples are taken

**We propose the treated water tank outlet, SP-A, in place of MH-4.** The RO reject and cooling blowdown join the line ahead of MH-4. They are dilution water, so sampling at MH-4 would call for limits lowered by the combined wastestream formula, 40 CFR 403.6(e). The process share at MH-4 is 69%, which would bring the cadmium monthly average down to 0.048 mg/L. SP-A measures the treatment itself. Local limits and flow still apply at MH-4.

##### 1.2 Cyanide: a request to the District

The federal cyanide limit applies right after cyanide treatment, before other water joins (40 CFR 433.12(c)). That is sample point SP-CN on the T-101 outlet. The lab destroyed all of the amenable cyanide (below 0.02 mg/L) but 3.9 mg/L of total cyanide stayed. That remainder is bound to iron. The iron in S-1 accounts for all of it, and the steel anode baskets and coils are the likely source. At Building 4 strength we expect about **5.0 mg/L**, above the 0.65 total cyanide average. Longer time and more chlorine made no difference in the lab.

- **Request:** that the District apply the amenable cyanide limits, 0.86 daily and 0.32 average, at SP-CN in place of total cyanide, as 433.17(b) allows by agreement.

- **Local limit:** total cyanide at MH-4 is predicted at 0.68 mg/L on the highest day, against 1.0.

- **Source control:** replace the plain steel baskets and coils with a material that does not shed iron, such as nickel or suitable stainless, before August.

- **If the District declines:** treated S-1 would get a ferrous sulfate step near neutral pH, then filtration through FP-3 in its reserved space, so the iron cyanide leaves as cake. This needs a bench test first. It should be settled before the draft permit in July.

#### 2. Flows and loads

Dayton’s restrictors are coming with the line, and the water runs whenever the line is open. So **flow follows line hours, and pounds follow racks**. Building 4 will run 6.0 racks an hour against Dayton’s 4.8, so the rinses will be about 25% stronger. Rates come from the 2025 log, leaving out the days when meter FM-301 was away (April 7 to 15) and when the R-4B restrictor had failed (August 12 to 14), for the stream affected only.

**Table 2. Rinse water. Strength is the average in both phases.**

| **Stream**                   | **gal/h** | **Phase 1 gal/day** | **Phase 2 gal/day** | **Phase 2 highest day** | **Average strength, mg/L**       | **Phase 2 load, lb/day** |
|------------------------------|-----------|---------------------|---------------------|-------------------------|----------------------------------|--------------------------|
| S-1 cadmium cyanide rinse    | 150       | 2,394               | 2,993               | 3,300                   | CN 85, Cd 45, Fe 1.9             | CN 2.1, Cd 1.1           |
| S-2 chromate rinse           | 210       | 3,358               | 4,198               | 4,495                   | Cr(VI) 70, Cr 75, Cd 3.0, Zn 6.5 | Cr(VI) 2.5               |
| S-3 zinc-nickel rinse        | 150       | 2,395               | 2,993               | 3,210                   | Ni 10.6, Zn 48                   | Ni 0.27, Zn 1.2          |
| S-4 cleaner and pickle rinse | 420       | 6,723               | 8,403               | 9,029                   | Fe 60, Zn 8.1, Cd 0.38, oil 48   | Fe 4.2, Zn 0.6           |
| **Total**                    | 929       | **14,870**          | **18,588**          | 20,033                  |                                  |                          |

While the line runs, the rinses come in at **15.5 gpm**. RO reject (5.0 gpm, line open) and cooling blowdown (2,400 gal/day, 1.67 gpm) already use 6.7 of the 20 gpm allowed at MH-4. That leaves 13.3 gpm, so rinse water must be stored and let out evenly over the whole day. The design discharges **12.8 gpm with the line open and 17.8 gpm with it closed**. MH-4 then sees 19.5 gpm at most. On those settings a weekday can take 19,632 gallons, against 18,789 from treatment in Phase 2. If all four rinses hit their highest Dayton rate on one day, about 603 gallons would stay in T-501 and go out later that week or on Saturday.

#### 3. Why the streams are kept apart

The lab report set its results beside Building 1’s limits. Set beside Building 4’s, the single mixed treatment fails at every pH tested. Its best filtered cadmium was 0.12 mg/L at pH 11, where chromium (4.5) and zinc (4.6) are also over.

- **The amines in S-3 hold cadmium in the water.** Without S-3, the same test gave 0.040 mg/L of cadmium at pH 10.5 instead of 0.14.

- **Treating S-3 first is not enough.** Run D-7 added already-treated S-3 to the other streams and cadmium rose to 0.11. So S-3 joins after cadmium removal, and no water that has touched S-3 goes back ahead of it.

- **The main train has a narrow pH window.** Cadmium needs pH above 10.0. Zinc goes over its monthly limit above about 10.35, and chromium above about 10.45. The set point is 10.2.

(picture)

**Figure 1.** Left: lab results with and without the zinc-nickel rinse. Right: predicted Phase 2 quality at SP-A against the monthly limits, before any credit for the resin columns.

#### 4. How each stream is treated

Drawing D-1 shows the flow. Everything that needs judgment is a batch, done and tested by the operator on day shift. At night, LC-20 and the filters run unattended on automatic control, fed only by water that has passed its batch test and by S-4, which carries no cyanide or hexavalent chromium.

**S-1, cadmium cyanide (T-101A/B).** One tank fills while the other is treated. Stage 1 adds hypochlorite at pH 10.5 or higher. Stage 2 finishes at pH 8.5. The dose is 8.1 lb chlorine per lb of cyanide, as in the lab, or 17 gallons of bleach a day. Leftover chlorine is removed with bisulfite, because it would turn chromium back to the hexavalent form and damage the resin. Cadmium stays in the water and comes out in LC-20.

**S-2, chromate (T-201A/B).** Acid to pH 2.5, then sodium bisulfite until hexavalent chromium is gone (the lab reached below 0.02 mg/L). The dose is equal to 3.4 lb of metabisulfite per lb. Some zinc-nickel racks also pass through chromate, so S-2 carries a trace of amine. The lab samples included it.

**S-4, cleaner and pickle (T-401).** Equalized, with spent pickle and cleaner metered in. The pickle’s iron also helps carry cadmium down.

**Main train.** S-1, S-2 and S-4 meet in LC-20 at pH 10.2 with caustic and polymer, then settle. The flow averages 11.7 gpm and peaks at 14.0, against a 20 gpm rating. The multimedia filter MF-1 follows, still at pH 10.2. Acid then trims the water to pH 8.5, a bag filter catches anything that forms, and resin columns IX-1 take out more cadmium. The resin is a second line of defense. Compliance does not depend on it.

**S-3, zinc-nickel (T-301A/B, LC-10).** Acid to pH 2.8, ferrous sulfate, 20 minutes of mixing, then lime to pH 9.5, as in lab run D-5. The iron dose is 162 mg/L, the lab’s 100 mg/L raised in step with nickel. The batch settles in LC-10, passes a bag filter and joins at T-501. It has its own press, and that press water returns to T-301.

#### 5. Spent baths

Dumps are scaled from the 2025 record per rack. **Four of the five are treated in Room 118.** None was bench tested, so each needs a passing jar test on the real bath before it is treated here.

**Table 3. Spent bath handling, Phase 2 (Phase 1 in parentheses)**

| **Bath**                               | **Dumps per year** | **Gal per year** | **What happens to it**                                                                | **Why**                                                                                                                     |
|----------------------------------------|--------------------|------------------|---------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **B-1** Cadmium cyanide strip, 250 gal | 7.7 (6.1)          | 1,916            | **Hauled.** Pumped to one tote in Zone 1. Cyanide travels on its own truck.           | 88 lb cyanide and 682 gal of bleach per dump, with heat and toxic gas risk. Would more than double the iron cyanide in S-1. |
| **B-2** Hexavalent chromate, 300 gal   | 17.9 (14.3)        | 5,364            | Pumped whole into the T-201 tank that is filling, then reduced with that day’s batch. | Needs 23 gal of bisulfite. Fits even on the highest rinse day.                                                              |
| **B-3** Zn-Ni carbonate purge, 120 gal | 15.3 (12.2)        | 1,837            | Held in T-703, 7.3 gal added to each T-301 batch.                                     | Same chemistry as S-3. Amines stay out of the cadmium train.                                                                |
| **B-4** HCl pickle, 500 gal            | 33.2 (26.6)        | 16,596           | Held in T-701, metered to T-401 at about 66 gal/day.                                  | Never to T-301: it carries cadmium, and amines would hold it. Its iron makes 62% of the cake.                               |
| **B-5** Alkaline soak cleaner, 600 gal | 15.3 (12.3)        | 9,191            | Held in T-702, metered to T-401 at about 37 gal/day.                                  | Contains gluconate, which can hold cadmium. Slow metering and the jar test guard against that.                              |

##### Process wastes that will leave by truck (District letter, item 5)

- **Cyanide strip, B-1:** one 250 gal tote about every 33 production days in Phase 2, 1,916 gal/yr. Ship each tote once it is filled, inside the 90-day limit.

- **Filter cake, F006:** about 36 tons/yr in Phase 1 and 44 in Phase 2, in supersacks.

- **Until its jar test passes:** B-2, B-3, B-4 or B-5, in totes. All four should be listed in the application as a fallback.

#### 6. How the day runs

**Table 4. Day shift, Phase 2**

| **Time**       | **What the operator does**                                                                                                                                                     |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 06:00          | Switch the three filling tanks. Yesterday’s water is now full in T-101, T-201 and T-301. Check overnight trends and alarms.                                                    |
| 06:15 to 10:00 | Run the three batches. S-1: stage 1 for 60 min, stage 2 for 90 min, remove chlorine, test. S-2: 30 min, test. S-3: acid and iron 20 min, lime 20 min, test filtered nickel.    |
| 10:00          | Release each batch that passed. It meters out by itself until 06:00.                                                                                                           |
| 10:00 to 14:00 | Press sludge in FP-1 once on most days. Press FP-2 about twice a week. Refill chemicals, change bags, take field cadmium test at SP-A.                                         |
| 14:00 to 14:30 | Check that T-401 is down near 400 gal and hand over to the second-shift crew.                                                                                                  |
| 14:30 to 06:00 | No batches are run. New rinse water collects in the empty tanks. Tested water and S-4 run through LC-20, the filters and the discharge valve on automatic control, unattended. |

**If anything goes wrong at night, the plant stops and holds.** A bad pH, high turbidity, high level or lost power closes the feed and discharge valves and calls Curtis and the crew. S-1, S-2 and S-3 are not affected, because they are only filling. S-4 can keep running into T-401 for 10.8 hours from 14:30. That covers all of the Phase 1 evening and 94% of the Phase 2 evening. If T-401 reaches its high alarm, the crew’s one job is to close the S-4 rinse valves. LC-20 can catch up the next morning at 20 gpm.

(picture)

**Figure 2.** One Phase 2 production day. Left: tank levels. Right: flow to the sewer.

#### 7. Tanks and equipment

Drawing D-2 shows everything in place, to scale. All of it is sized for Phase 2 and bought now. Item numbers are from Buckeye schedule B-26-0188. The workbook carries the full list for pricing, with materials, pumps and instruments.

**Table 5. Main equipment**

| **Tag**             | **Service**                        | **Item and quantity**              | **Size (ft-in)**     | **Basis**                                                            |
|---------------------|------------------------------------|------------------------------------|----------------------|----------------------------------------------------------------------|
| T-101A/B            | Cyanide batch                      | FT-4200, 2                         | 8-6 dia x 11-0       | 3,780 gal working. Average day fills 80%, highest 88%                |
| T-201A/B            | Chromate batch                     | FT-5500, 2                         | 9-6 dia x 11-8       | 4,950 gal. Average 85%, highest plus a B-2 dump 97%                  |
| T-301A/B            | Zinc-nickel batch                  | FT-4200, 2                         | 8-6 dia x 11-0       | 3,780 gal. Average 79%, highest 85%                                  |
| T-401               | Cleaner rinse equalization         | FT-5500, 1                         | 9-6 dia x 11-8       | 4,950 gal. Holds the evening’s flow                                  |
| T-501               | Treated water                      | FT-5500, 1                         | 9-6 dia x 11-8       | 4,950 gal. Evens out the discharge                                   |
| LC-20               | Main clarifier                     | LC-20, 1                           | 13-6 x 6-0 x 11-6    | 20 gpm rated, 14.0 peak; 0.18 gpm/sq ft                              |
| LC-10               | Zinc-nickel clarifier              | LC-10, 1                           | 11-0 x 5-0 x 10-6    | 10 gpm rated, 2.5 used                                               |
| T-402, T-403        | Filter feed; pH trim and backwash  | FT-300, 1; FT-500, 1               | 3-6 x 5-2; 4-0 x 6-4 | T-403 holds one 240 gal backwash; 39 min for pH trim                 |
| MF-1                | Multimedia filter                  | MF-2, 1                            | 6-0 x 3-0 x 7-6      | 12 to 25 gpm. Runs a little under that, which is gentler             |
| IX-1                | Cadmium resin, lead and lag        | IX-2, 1                            | 6-0 x 3-0 x 7-0      | About 92 days per vessel. Regenerated in place, liquid back to T-201 |
| BR-1, BR-2          | Bag filters                        | BR-400, 2                          | 3-0 x 2-0 x 4-0      | S-3 outlet; ahead of the resin                                       |
| T-601               | Sludge thickener                   | CB-2000, 1                         | 7-0 dia x 10-10      | 1,800 gal, 3.3 days                                                  |
| FP-1                | Main press                         | PR-5, 1                            | 8-6 x 3-0 x 5-0      | 5 cu ft, 0.83 cycles/day                                             |
| FP-2                | S-3 press                          | PR-2, 1                            | 6-0 x 2-6 x 4-6      | 2 cu ft, one cycle per 3.4 days                                      |
| T-701, T-702, T-703 | Spent pickle, cleaner, Zn-Ni purge | FT-1000, 2; FT-300, 1              | 5-4 x 7-2; 3-6 x 5-2 | Each holds at least one full dump                                    |
| FS-1, FS-2          | Scrubbers: cyanide; acid           | FS-1, 2                            | 4-0 dia x 12-0       | Separate ducts, never joined                                         |
| TC, DC, PM-1        | Chemical feed                      | TC-1, 2; DC-1, 2; PM-1, 1          | D-2                  | See section 9                                                        |
| AV, MX, PO, CP-1    | Skids, mixers, probes, panel       | AV-1, 3; MX-1, 4; PO-2, 9; CP-1, 1 | D-2                  | Also four lift boxes and pumps, not from Buckeye                     |

##### Fit checks that ruled items in or out

- **Door 118B (10-0 x 12-0)** and the closed roof limit tanks to the FT-5500, with 4 in. to spare. FT-6500 and larger are 10 ft or more across. LC-40 is 12-9 high. They cannot get in.

- **Joists at 15-0.** A top mixer needs 4-0 above the tank to pull its shaft. FT-4200 just allows it. FT-5500 does not, so T-201 is mixed by pump and eductors. CB-5500 is taller than the room.

- **Rinse stubs at +7-0.** Tanks fill to about +9-4, so each stub has a small lift box and pumps. If Line 3 already pumps these lines with 15 ft of head, leave the boxes out.

Buckeye’s schedule gives no delivery times for the control panel, mixers, probes and chemical stations. Get those in writing before the order is placed.

**Table 6. Items not on the Buckeye schedule**

| **Tag**    | **Service**                             | **Qty** | **Size**                       | **Rating**                                          |
|------------|-----------------------------------------|---------|--------------------------------|-----------------------------------------------------|
| LB-1 to 4  | Lift boxes at the four rinse stubs      | 4       | 2-4 x 2-4 x 4-0 high           | Polypropylene, duplex 1/2 hp pumps, level switches  |
| EJ-201A/B  | Mixing eductors for T-201               | 2       | 2 eductors each                | PVDF; 90 gpm pump, 3 hp                             |
| P-401A/B   | Feed to LC-20                           | 2       | 1 hp                           | 5 to 20 gpm, variable speed, duty and standby       |
| PB-3       | LC-10 overflow pump box                 | 1       | 1-6 x 1-6 x 3-0                | 1/2 hp pump                                         |
| P-501A/B   | Treated water discharge                 | 2       | 1 hp                           | 5 to 20 gpm, magnetic flow meter and control valve  |
| SMP-1      | Composite sampler at SP-A               | 1       | 2-0 x 2-0 x 4-0                | Refrigerated, paced by flow                         |
| LM-1       | Slurry pot for ferrous sulfate and lime | 1       | 2-0 dia, on casters            | 40 gal with mixer                                   |
| GD-1 to 3  | Gas monitors                            | 3       | Wall                           | HCN and chlorine in Zone 1, sulfur dioxide at T-201 |
| SS/EW-2    | Second safety shower and eyewash        | 1       | 2-0 x 2-0                      | Tempered                                            |
| B-1 pallet | Spill pallet for the cyanide strip tote | 1       | 5-6 x 5-6                      | 385 gal                                             |
| WALLS      | Containment walls, Zones 1 and 2        | 1       | 2-6 high x 6 in., about 115 ft | Reinforced concrete, doweled, vinyl ester coated    |

#### 8. Operating set points

**Table 7. Set points and what each one protects**

| **Step**        | **Set point**                                                                        | **Test or interlock**                                                                                            |
|-----------------|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| T-101 stage 1   | pH 10.5 to 11.0, ORP +350 to +400 mV, 60 min                                         | Below pH 10 the chlorine feed stops, to avoid cyanogen chloride. Acid valve is locked until stage 1 is complete. |
| T-101 stage 2   | pH 8.5, ORP +600 to +650 mV, 90 min                                                  | Release: amenable cyanide below 0.2 mg/L by field kit, free chlorine zero after bisulfite.                       |
| T-201           | pH 2.3 to 2.6, ORP +230 to +270 mV, 30 min                                           | Release: hexavalent chromium below 0.05 mg/L. Low pH stops acid, to limit sulfur dioxide.                        |
| T-301           | pH 2.8 with 20 lb ferrous sulfate, 20 min; then pH 9.5 with about 14 lb lime, 20 min | Release: filtered nickel at or under 3 mg/L, which adds no more than 0.5 mg/L at SP-A.                           |
| LC-20           | pH 10.2, polymer 2 mg/L                                                              | Alarm at 10.1 and 10.3. Feed stops at 10.05 and 10.35.                                                           |
| MF-1 outlet     | Below 2 NTU                                                                          | Above that, water returns to T-401 ahead of any amine contact.                                                   |
| T-403           | pH 8.5                                                                               | Resin feed stops outside 7.0 to 9.0.                                                                             |
| IX-1            | Change lead vessel at 0.03 mg/L cadmium                                              | Weekly sample between vessels.                                                                                   |
| T-501 discharge | 12.8 gpm line open, 17.8 closed; pH 7.0 to 9.5                                       | Valve closes outside the pH range. Fixed orifice caps flow at 18 gpm. If the line signal is lost, 12.8 applies.  |

ORP values are starting points to be tuned against the test kits. The lab report does not give its exact chlorination times. Ask QEL for them before start-up.

#### 9. Chemicals and sludge

**Table 8. Chemical use**

| **Chemical**                 | **Use**                    | **Phase 1 per year** | **Phase 2 per day** | **Phase 2 per year** | **Feed**                   |
|------------------------------|----------------------------|----------------------|---------------------|----------------------|----------------------------|
| Sodium hypochlorite, 12.5%   | T-101                      | 3,314 gal            | 16.6 gal            | 4,143 gal            | TC-1 tote, 15 days         |
| Sodium hydroxide, 50%        | LC-20, T-101               | 4,610 gal            | 23.1 gal            | 5,763 gal            | TC-2 tote, 11 days, heated |
| Sulfuric acid, 93%           | T-101, T-201, T-301, T-403 | 1,158 gal            | 5.8 gal             | 1,447 gal            | DC-1 drum, 10 days         |
| Sodium bisulfite, 38%        | T-201, T-101               | 773 gal              | 3.9 gal             | 967 gal              | DC-2 drum, 14 days         |
| Ferrous sulfate heptahydrate | T-301                      | 4,028 lb             | 20 lb               | 5,036 lb             | By hand, one batch a day   |
| Hydrated lime                | T-301                      | 2,724 lb             | 14 lb               | 3,405 lb             | By hand, one batch a day   |
| Anionic polymer              | LC-20, LC-10               | 62 lb                | 0.3 lb              | 78 lb                | PM-1                       |

Bleach and bisulfite follow the lab’s doses. Caustic, acid and lime are estimates, because the rinse analyses have no alkalinity, and their pumps are sized at twice the estimate. Most of the caustic goes to neutralize the pickle.

**Sludge.** Phase 2 makes 93 lb/day of dry solids in the main train and 13 in S-3. At 30% solids that is **355 lb/day of wet cake, 44 tons a year** (36 in Phase 1), or a 2,000 lb supersack about every 5.6 production days. FP-1 runs most days, and twice after a B-2 batch. The cake is listed hazardous waste F006 and ships within 90 days.

#### 10. Quality expected at the sewer

**Table 9. Predicted quality, Phase 2, mg/L (Phase 1 is the same within rounding)**

| **Pollutant**        | **Point** | **Average at pH 10.2** | **Range, pH 10.1 to 10.3** | **Monthly limit** | **Daily limit** |
|----------------------|-----------|------------------------|----------------------------|-------------------|-----------------|
| Cadmium              | SP-A      | **0.054**              | 0.046 to 0.062             | 0.07              | 0.11            |
| Chromium, total      | SP-A      | **1.2**                | 1.1 to 1.4                 | 1.71              | 2.77            |
| Chromium, hexavalent | SP-A      | **below 0.02**         | no change                  | none              | 0.5             |
| Nickel               | SP-A      | **0.38**               | no change                  | 2.3               | 2.3             |
| Zinc                 | SP-A      | **1.2**                | 1.1 to 1.4                 | 1.48              | 2.61            |
| Oil and grease       | SP-A      | **31**                 | no change                  | none              | 100             |
| Cyanide, amenable    | SP-CN     | **below 0.02**         | set in T-101               | 0.32              | 0.86            |
| Cyanide, total       | MH-4      | **0.56**               | 0.68 highest day           | none              | 1.0             |

These figures come from the lab’s filtered results, with nickel and zinc from S-3 raised in step with strength. They take **no credit for the resin columns**, which should bring cadmium well below 0.054. The margin without them is 23% for cadmium, 29% for chromium and 19% for zinc. That is why pH control on LC-20 matters more than any other instrument in the room. The lab work was on one day’s samples. A repeat on Building 4 water in the first month should confirm it.

#### 11. Spills and safety

Today the whole floor drains to one sump. Cyanide and acid meeting there would release hydrogen cyanide gas. So the floor is divided, and the trench is filled with concrete inside each walled zone.

**Table 10. Containment (110% of the largest tank, no credit for space under other tanks)**

| **Area**      | **Contents**                                                          | **Wall**             | **Largest tank** | **Needed, gal** | **Held, gal** |
|---------------|-----------------------------------------------------------------------|----------------------|------------------|-----------------|---------------|
| Zone 1        | Cyanide tanks, bleach, strip tote. Own sump SP-2                      | 2 ft 6 in.           | 4,200            | 4,620           | 5,505         |
| Zone 2        | Chromate, zinc-nickel, cleaner, treated water, spent baths. Sump SP-1 | 2 ft 6 in.           | 5,500            | 6,050           | 7,749         |
| General floor | Clarifiers, filters, presses, T-601. Sump SP-3                        | 6 in. curb, existing | 2,000            | 2,200           | 2,460         |

- Nothing in a sump is pumped automatically. The operator tests it and chooses the tank. Anything with cyanide goes to T-101, and zinc-nickel water to T-301. If a spill mixes amines and cadmium, neither train can treat it, so it leaves in totes.

- Acid reaches T-101 through one line with two shut valves and a key lock. It opens only after stage 1 is complete and the operator confirms.

- Bleach sits in Zone 1. Acid and bisulfite are on separate pallets, well apart.

- Hydrogen cyanide and chlorine monitors in Zone 1 and a sulfur dioxide monitor at T-201 alarm inside and at both doors.

- A second safety shower, SS/EW-2, goes at the caustic tote. The existing one is too far from it.

- Keep 50% caustic on a heating blanket. It starts to crystallize near 58 F and the room is held at 60 F.

#### 12. Permits and dates

**Table 11. Key dates**

| **Date**            | **Step**                                                                                                          |
|---------------------|-------------------------------------------------------------------------------------------------------------------|
| April 17, 2026      | Permit application to the District, with this report, D-1 and D-2                                                 |
| Late April          | Order. LC-20 is the longest lead at 14 weeks: ordered April 27, it arrives August 3. FP-1 takes 12 weeks, tanks 8 |
| May to June         | Fill trench, cut sump SP-2. Set big tanks as they arrive, then pour zone walls                                    |
| July 7              | Baseline monitoring report due, 90 days before discharge (40 CFR 403.12(b))                                       |
| July                | Draft permit expected. Cyanide basis should be settled                                                            |
| August to September | Set skids, pipe, wire. Run on clean water, then on first rinses with the discharge held                           |
| October 5           | First production. Compliance report due within 90 days, by January 3, 2027                                        |

Also to confirm: whether Ohio EPA needs a permit-to-install for the treatment works, an air permit or exemption for the two scrubber vents, and that treating B-2 to B-5 in these tanks falls under the wastewater treatment unit exclusion from hazardous waste permitting (40 CFR 264.1(g)(6)). The site’s slug control plan needs a Building 4 section.

#### 13. What we assumed, and what would change it

- **Federal limits** are entered from the published rule, which was not in the project files. Check them against the current eCFR before filing.

- **Racks and hours** are as in the data sheet. More hours add water. More racks in the same hours make the water stronger.

- **Spent baths** are untested. B-2, B-4 and B-5 pass when the main-train jar at pH 10.2 shows filtered cadmium at or under 0.07, chromium 1.7 and zinc 1.5 mg/L. B-3 passes when the S-3 jar shows nickel at or under 3 mg/L.

- **Acid and base demand** needs a titration of each stream, about half a day of lab work.

- **Dayton water quality** is assumed to repeat in Cincinnati after adjusting for racks per hour.

- **Cover for the operator.** The plan rests on one person. A second trained operator is needed for vacations and sick days.

- **Pickle metering** could later replace some bisulfite and acid, since its iron also reduces chromium. No credit is taken.

The workbook lists every assumption.

Engineer of record, signature and seal: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## CST\_B4\_Calculation\_Workbook.xlsx

[Open the file](output/CST_B4_Calculation_Workbook.xlsx) · Excel workbook, 102 KB

**Sheet: Summary**

| Building 4 Line 3 waste treatment: calculation workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change the yellow cells in the What-if column on the Inputs sheet (racks and line hours). Every sheet follows. |   |   |   |   |   |   |
| Case | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Cadmium racks | racks/d | 29.5968 | 60 | 75 | 75 |   |
| Zinc-nickel racks | racks/d | 17.7823 | 36 | 45 | 45 |   |
| Line hours | h/d | 9.8911 | 16 | 20 | 20 |   |
| Rinse water | gal/d | 9192.63 | 14870.1 | 18587.6 | 18587.6 |   |
| Treated water to sewer | gal/d |   | 15035.1 | 18788.8 | 18788.8 |   |
| Cyanide in rinses | lb/d |   | 1.702 | 2.1276 | 2.1276 |   |
| Hexavalent chromium, rinse + bath | lb/d |   | 3.3254 | 4.1568 | 4.1568 |   |
| Cadmium | lb/d |   | 1.187 | 1.4837 | 1.4837 |   |
| Hypochlorite | gal/d |   | 13.2563 | 16.5704 | 16.5704 |   |
| 50% caustic | gal/d |   | 18.4402 | 23.0502 | 23.0502 |   |
| 93% sulfuric acid | gal/d |   | 4.6308 | 5.7885 | 5.7885 |   |
| Filter cake, wet | lb/d |   | 284.171 | 355.213 | 355.213 |   |
| Filter cake | tons/yr |   | 35.5213 | 44.4017 | 44.4017 |   |
| Cyanide strip totes hauled | no./yr |   | 6.1308 | 7.6635 | 7.6635 |   |
| Checks | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| T-101 holds the highest day |   |   | OK | OK | OK | One day of cyanide rinse per tank |
| T-201 holds the highest day plus a B-2 dump |   |   | OK | OK | OK | One day of chromate rinse per tank |
| T-301 holds the highest day |   |   | OK | OK | OK | One day of Zn-Ni rinse per tank |
| LC-20 within its 20 gpm rating |   |   | OK | OK | OK |   |
| LC-10 within its 10 gpm rating |   |   | OK | OK | OK |   |
| MH-4 at or under 20 gpm, line open |   |   | OK | OK | OK | Includes RO reject and cooling blowdown |
| MH-4 at or under 20 gpm, line closed |   |   | OK | OK | OK |   |
| A full day can be discharged in a weekday |   |   | OK | OK | OK | At 12.8 gpm with the line open, 17.8 gpm closed |
| T-401 covers at least 8 h of evening shutdown, or the whole evening |   |   | OK | OK | OK |   |
| FP-1 average cycles fit one per shift |   |   | OK | OK | OK | Two cycles fit on a peak day |
| Cadmium under monthly average |   |   | OK | OK | OK | 0.07 mg/L |
| Chromium under monthly average |   |   | OK | OK | OK | 1.71 mg/L |
| Nickel under local limit |   |   | OK | OK | OK | 2.3 mg/L |
| Zinc under monthly average |   |   | OK | OK | OK | 1.48 mg/L |
| Total cyanide at MH-4 under local limit |   |   | OK | OK | OK | 1.0 mg/L |
| Line rate no higher than the design strength (6.0 racks/h) |   |   | OK | OK | OK | Above this, rinses are stronger than the design covers |
| Containment, all three zones |   |   |   | OK |   | Containment sheet |
| How to use it: go to Inputs, change racks or hours in the What-if column, come back here. Phase 1 and Phase 2 stay as the record of the design. |   |   |   |   |   |   |
| Adding racks without adding hours makes the rinses stronger. Adding hours adds water even if the racks stay the same. |   |   |   |   |   |   |
| Rates and quality are averages unless the row says highest day. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and design values |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on yellow = typed input. Black = formula. |   |   |   |   |   |   |
| Production | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Cadmium racks per day | racks/d | 29.5968 | 60 | 75 | 75 | Project data sheet rev C, section 3. What-if column is yours to change. |
| Zinc-nickel racks per day | racks/d | 17.7823 | 36 | 45 | 45 | Same |
| Line hours per day (start 06:00) | h/d | 9.8911 | 16 | 20 | 20 | Same. Rinse water runs whenever the line is open, racks or no racks. |
| Production days per year | d/yr | 248 | 250 | 250 | 250 | Same |
| Total racks per day | racks/d | 47.379 | 96 | 120 | 120 |   |
| Racks per line hour | racks/h | 4.7901 | 6 | 6 | 6 | Lab samples were taken near 5 racks/h |
| Other Building 4 water to MH-4 |   |   |   |   |   |   |
| Flow limit at MH-4, all sources | gpm |   | 20 |   |   | District letter 2/19/2026, item 2 |
| RO reject while the line is open | gpm |   | 5 |   |   | Data sheet, section 6 |
| Cooling tower blowdown, every day | gal/d |   | 2400 |   |   | Data sheet, section 6; spread evenly over 24 h |
| Discharge set point, line open | gpm |   | 12.8 |   |   | Chosen. 20.0 - 5.0 - 1.67 = 13.3 gpm is the ceiling; 0.5 gpm kept for meter error. |
| Discharge set point, line closed | gpm |   | 17.8 |   |   | Chosen. 20.0 - 1.67 = 18.3 gpm is the ceiling; 0.5 gpm kept. |
| Shift clock (24-hour time) |   |   |   |   |   |   |
| Operator and line start | h |   | 6 |   |   | Data sheet, sections 3 and 4 |
| Treated batches released from | h |   | 10 |   |   | Chosen. Leaves 4 h for treatment and testing. |
| Operator leaves | h |   | 14.5 |   |   | Data sheet, section 4 |
| Operating values |   |   |   |   |   |   |
| Main precipitation pH set point | s.u. |   | 10.2 |   |   | Centre of the window where Cd, Cr and Zn all meet the monthly average (see Effluent). Enter 8.5 to 11.0. |
| Chlorine fed per lb total cyanide | lb Cl2/lb |   | 8.1 |   |   | QEL-25-3308 Table 2, run C-1 |
| Available chlorine in 12.5% hypochlorite | lb/gal |   | 1.04 |   |   | 12.5 trade percent = 125 g/L |
| Free chlorine left at end of run (Dayton strength) | mg/L |   | 18 |   |   | Table 2, run C-1 |
| Metabisulfite per lb hexavalent chromium | lb/lb |   | 3.4 |   |   | QEL-25-3308 section 2 |
| Metabisulfite equivalent in 38% sodium bisulfite | lb/gal |   | 3.85 |   |   | 11.1 lb/gal x 0.38 x 0.913 |
| Iron dose per lb nickel in S-3 | lb Fe/lb Ni |   | 11.6279 |   |   | Run D-5: 100 mg/L Fe on 8.6 mg/L Ni |
| Sulfuric acid in 93% acid | lb/gal |   | 14.2 |   |   |   |
| Sodium hydroxide in 50% caustic | lb/gal |   | 6.38 |   |   |   |
| Cake solids | fraction |   | 0.3 |   |   | QEL section 5 and Buckeye PR notes |
| Cake density | lb/cu ft |   | 75 |   |   | Assumed |
| Average rinse rates from the log |   |   |   |   |   |   |
| S-1 average while line runs | gal/h |   | 149.654 |   |   | Dayton log, all 248 days |
| S-2 average while line runs | gal/h |   | 209.892 |   |   | Dayton log, all 248 days |
| S-3 average while line runs | gal/h |   | 149.665 |   |   | Dayton log, 241 days; FM-301 out 4/7 to 4/15 |
| S-4 average while line runs | gal/h |   | 420.17 |   |   | Dayton log, 245 days; 8/12 to 8/14 left out, R-4B restrictor missing |
| S-1 highest day | gal/h |   | 165 |   |   | Dayton log |
| S-2 highest day | gal/h |   | 224.737 |   |   | Dayton log |
| S-3 highest day | gal/h |   | 160.5 |   |   | Dayton log |
| S-4 highest day | gal/h |   | 451.429 |   |   | Dayton log |
| Dayton Cd racks per line hour | racks/h |   | 2.9923 |   |   | Dayton log |
| Dayton Zn-Ni racks per line hour | racks/h |   | 1.7978 |   |   | Dayton log |
| Dayton total racks per line hour | racks/h |   | 4.7901 |   |   |   |

**Sheet: Limits**

| Limits the system is designed to meet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| mg/L unless noted. Federal values are 40 CFR 433.17 (pretreatment standards for new sources, metal finishing). Local values are District Rule 5.02. |   |   |   |   |   |   |   |
| Pollutant | Federal daily max | Federal monthly avg | Local daily max | Design daily max | Design monthly avg | Governs | Where it applies |
| Cadmium | 0.11 | 0.07 | 0.5 | 0.11 | 0.07 | Federal daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Chromium, total | 2.77 | 1.71 | 5 | 2.77 | 1.71 | Federal daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Chromium, hexavalent |   |   | 0.5 | 0.5 | none | Local | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Copper | 3.38 | 2.07 | 2.5 | 2.5 | 2.07 | Local daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins. Not used on Line 3 |
| Lead | 0.69 | 0.43 | 0.8 | 0.69 | 0.43 | Federal daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins. Not used on Line 3 |
| Nickel | 3.98 | 2.38 | 2.3 | 2.3 | 2.3 | Local daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Silver | 0.43 | 0.24 | 0.8 | 0.43 | 0.24 | Federal daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins. Not used on Line 3 |
| Zinc | 2.61 | 1.48 | 4 | 2.61 | 1.48 | Federal daily | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Cyanide, total | 1.2 | 0.65 | 1 | 1 | 0.65 | Local daily | Federal: after cyanide treatment, before other water joins (40 CFR 433.12(c)). Local 1.0: at MH-4. |
| Cyanide, amenable (alternative) | 0.86 | 0.32 |   | 0.86 | 0.32 | Federal | Replaces federal total cyanide if the District agrees, 433.17(b). Proposed, sampled at T-101. |
| Oil and grease |   |   | 100 | 100 | none | Local | End of treatment, sample point SP-A (T-501 outlet), before other water joins |
| Mercury |   |   | 0.002 | 0.002 | none | Local | End of treatment, sample point SP-A (T-501 outlet), before other water joins. Not used on Line 3 |
| Arsenic |   |   | 0.4 | 0.4 | none | Local | End of treatment, sample point SP-A (T-501 outlet), before other water joins. Not used on Line 3 |
| Total toxic organics | 2.13 |   |   | 2.13 | none | Federal | Certify with a toxic organic management plan |
| pH 6.0 to 10.0 and temperature under 140 F (local). Flow at MH-4 from all sources: 20 gpm at any time. No dithiocarbamates. No dilution. |   |   |   |   |   |   |   |
| Building 1 permit MCV-IU-0417 is 40 CFR 413 (existing job shop). It does not transfer to Building 4, which is a new source. |   |   |   |   |   |   |   |
| Federal values are entered from the published rule, which was not in the project folder. Check them against the current eCFR before filing. |   |   |   |   |   |   |   |

**Sheet: Dayton log**

| Dayton Line 3 daily log, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from C. Robinson log. Column K marks the days used for the flow averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Line hours | Racks Cd | Racks Zn-Ni | FM-101 Cd-CN gal | FM-201 chromate gal | FM-301 Zn-Ni gal | FM-401 cleaner gal | Init. | Remarks | Use S-4? (1 = yes) | S-1 gph | S-2 gph | S-3 gph | S-4 gph |
| 2025-01-02 | 10 | 28 | 18 | 1515 | 2040 | 1585 | 3890 | JH |   | 1 | 151.5 | 204 | 158.5 | 389 |
| 2025-01-03 | 9.5 | 31 | 19 | 1410 | 1955 | 1320 | 4120 | TB |   | 1 | 148.421 | 205.79 | 138.947 | 433.684 |
| 2025-01-06 | 10.5 | 30 | 17 | 1565 | 2260 | 1550 | 4500 | CR |   | 1 | 149.048 | 215.238 | 147.619 | 428.571 |
| 2025-01-07 | 10.5 | 29 | 15 | 1640 | 2335 | 1605 | 4465 | CR |   | 1 | 156.19 | 222.381 | 152.857 | 425.238 |
| 2025-01-08 | 10 | 30 | 18 | 1510 | 1970 | 1425 | 4245 | JH |   | 1 | 151 | 197 | 142.5 | 424.5 |
| 2025-01-09 | 10.5 | 33 | 17 | 1640 | 2275 | 1605 | 4450 | CR |   | 1 | 156.19 | 216.667 | 152.857 | 423.81 |
| 2025-01-10 | 9.5 | 27 | 16 | 1505 | 1990 | 1390 | 4085 | CR |   | 1 | 158.421 | 209.474 | 146.316 | 430 |
| 2025-01-13 | 10 | 30 | 18 | 1500 | 2085 | 1500 | 4200 | CR |   | 1 | 150 | 208.5 | 150 | 420 |
| 2025-01-14 | 10.5 | 32 | 20 | 1520 | 2185 | 1585 | 4450 | CR |   | 1 | 144.762 | 208.095 | 150.952 | 423.81 |
| 2025-01-15 | 10.5 | 32 | 20 | 1620 | 2285 | 1600 | 4535 | TB |   | 1 | 154.286 | 217.619 | 152.381 | 431.905 |
| 2025-01-16 | 10.5 | 31 | 18 | 1560 | 2260 | 1620 | 4385 | CR |   | 1 | 148.571 | 215.238 | 154.286 | 417.619 |
| 2025-01-17 | 10 | 31 | 18 | 1455 | 2020 | 1470 | 4115 | JH |   | 1 | 145.5 | 202 | 147 | 411.5 |
| 2025-01-20 | 10.5 | 32 | 18 | 1565 | 2155 | 1625 | 4320 | TB |   | 1 | 149.048 | 205.238 | 154.762 | 411.429 |
| 2025-01-21 | 10.5 | 31 | 19 | 1580 | 2175 | 1575 | 4415 | CR |   | 1 | 150.476 | 207.143 | 150 | 420.476 |
| 2025-01-22 | 9.5 | 30 | 18 | 1415 | 2045 | 1455 | 3880 | JH | Cold, line late to temp | 1 | 148.947 | 215.263 | 153.158 | 408.421 |
| 2025-01-23 | 10 | 31 | 18 | 1500 | 2180 | 1415 | 4330 | TB |   | 1 | 150 | 218 | 141.5 | 433 |
| 2025-01-24 | 10.5 | 28 | 16 | 1575 | 2290 | 1580 | 4320 | CR |   | 1 | 150 | 218.095 | 150.476 | 411.429 |
| 2025-01-27 | 9.5 | 31 | 18 | 1430 | 1965 | 1375 | 4005 | CR |   | 1 | 150.526 | 206.842 | 144.737 | 421.579 |
| 2025-01-28 | 9.5 | 26 | 14 | 1350 | 1990 | 1385 | 3945 | CR |   | 1 | 142.105 | 209.474 | 145.79 | 415.263 |
| 2025-01-29 | 10.5 | 30 | 18 | 1495 | 2105 | 1585 | 4495 | TB |   | 1 | 142.381 | 200.476 | 150.952 | 428.095 |
| 2025-01-30 | 9.5 | 29 | 17 | 1375 | 2035 | 1445 | 4020 | CR |   | 1 | 144.737 | 214.21 | 152.105 | 423.158 |
| 2025-01-31 | 10 | 29 | 18 | 1405 | 2065 | 1490 | 4455 | CR |   | 1 | 140.5 | 206.5 | 149 | 445.5 |
| 2025-02-03 | 10.5 | 29 | 18 | 1600 | 2205 | 1630 | 4470 | TB |   | 1 | 152.381 | 210 | 155.238 | 425.714 |
| 2025-02-04 | 9.5 | 28 | 19 | 1475 | 2005 | 1380 | 3930 | TB |   | 1 | 155.263 | 211.053 | 145.263 | 413.684 |
| 2025-02-05 | 10.5 | 31 | 19 | 1610 | 2180 | 1585 | 4185 | TB |   | 1 | 153.333 | 207.619 | 150.952 | 398.571 |
| 2025-02-06 | 10.5 | 35 | 19 | 1630 | 2270 | 1630 | 4445 | TB |   | 1 | 155.238 | 216.19 | 155.238 | 423.333 |
| 2025-02-07 | 10 | 34 | 20 | 1480 | 2210 | 1540 | 4290 | TB |   | 1 | 148 | 221 | 154 | 429 |
| 2025-02-10 | 10 | 29 | 17 | 1565 | 2030 | 1485 | 4215 | CR |   | 1 | 156.5 | 203 | 148.5 | 421.5 |
| 2025-02-11 | 10.5 | 31 | 19 | 1560 | 2170 | 1560 | 4510 | JH |   | 1 | 148.571 | 206.667 | 148.571 | 429.524 |
| 2025-02-12 | 10 | 30 | 19 | 1520 | 2240 | 1425 | 4110 | CR |   | 1 | 152 | 224 | 142.5 | 411 |
| 2025-02-13 | 10 | 29 | 16 | 1485 | 2090 | 1485 | 4095 | JH |   | 1 | 148.5 | 209 | 148.5 | 409.5 |
| 2025-02-14 | 10.5 | 35 | 19 | 1580 | 2220 | 1540 | 4415 | JH |   | 1 | 150.476 | 211.429 | 146.667 | 420.476 |
| 2025-02-17 | 10.5 | 33 | 20 | 1710 | 2270 | 1475 | 4320 | CR |   | 1 | 162.857 | 216.19 | 140.476 | 411.429 |
| 2025-02-18 | 10.5 | 33 | 21 | 1615 | 2225 | 1545 | 4340 | CR |   | 1 | 153.81 | 211.905 | 147.143 | 413.333 |
| 2025-02-19 | 10.5 | 30 | 18 | 1580 | 2130 | 1635 | 4545 | JH |   | 1 | 150.476 | 202.857 | 155.714 | 432.857 |
| 2025-02-20 | 10 | 33 | 19 | 1505 | 2050 | 1440 | 4150 | CR |   | 1 | 150.5 | 205 | 144 | 415 |
| 2025-02-21 | 9.5 | 31 | 17 | 1420 | 1955 | 1450 | 4020 | CR |   | 1 | 149.474 | 205.79 | 152.632 | 423.158 |
| 2025-02-24 | 10 | 32 | 18 | 1530 | 2090 | 1510 | 4310 | CR |   | 1 | 153 | 209 | 151 | 431 |
| 2025-02-25 | 9.5 | 31 | 18 | 1385 | 2135 | 1470 | 3915 | CR |   | 1 | 145.79 | 224.737 | 154.737 | 412.105 |
| 2025-02-26 | 10.5 | 33 | 20 | 1625 | 2265 | 1630 | 4460 | TB |   | 1 | 154.762 | 215.714 | 155.238 | 424.762 |
| 2025-02-27 | 10.5 | 31 | 19 | 1580 | 2205 | 1585 | 4470 | CR |   | 1 | 150.476 | 210 | 150.952 | 425.714 |
| 2025-02-28 | 10 | 28 | 16 | 1415 | 2075 | 1465 | 4110 | CR |   | 1 | 141.5 | 207.5 | 146.5 | 411 |
| 2025-03-03 | 9.5 | 31 | 19 | 1475 | 2055 | 1445 | 4170 | TB |   | 1 | 155.263 | 216.316 | 152.105 | 438.947 |
| 2025-03-04 | 10 | 30 | 18 | 1455 | 2150 | 1515 | 4090 | CR |   | 1 | 145.5 | 215 | 151.5 | 409 |
| 2025-03-05 | 10 | 34 | 20 | 1430 | 2085 | 1515 | 4070 | CR |   | 1 | 143 | 208.5 | 151.5 | 407 |
| 2025-03-06 | 10.5 | 32 | 18 | 1565 | 2225 | 1550 | 4665 | JH |   | 1 | 149.048 | 211.905 | 147.619 | 444.286 |
| 2025-03-07 | 9.5 | 31 | 21 | 1405 | 1945 | 1385 | 3825 | JH |   | 1 | 147.895 | 204.737 | 145.79 | 402.632 |
| 2025-03-08 | 5 | 16 | 9 | 770 | 1070 | 745 | 2145 | CR | Sat. half shift | 1 | 154 | 214 | 149 | 429 |
| 2025-03-10 | 10.5 | 29 | 18 | 1585 | 2080 | 1550 | 4480 | JH |   | 1 | 150.952 | 198.095 | 147.619 | 426.667 |
| 2025-03-11 | 10.5 | 28 | 17 | 1475 | 2240 | 1600 | 4360 | JH |   | 1 | 140.476 | 213.333 | 152.381 | 415.238 |
| 2025-03-12 | 9.5 | 28 | 18 | 1470 | 2040 | 1365 | 3930 | CR |   | 1 | 154.737 | 214.737 | 143.684 | 413.684 |
| 2025-03-13 | 10 | 28 | 17 | 1540 | 2120 | 1565 | 4145 | CR |   | 1 | 154 | 212 | 156.5 | 414.5 |
| 2025-03-14 | 10 | 30 | 18 | 1440 | 2090 | 1400 | 4095 | JH |   | 1 | 144 | 209 | 140 | 409.5 |
| 2025-03-17 | 10.5 | 33 | 21 | 1535 | 2210 | 1550 | 4440 | JH |   | 1 | 146.19 | 210.476 | 147.619 | 422.857 |
| 2025-03-18 | 10.5 | 35 | 21 | 1595 | 2180 | 1620 | 4200 | CR |   | 1 | 151.905 | 207.619 | 154.286 | 400 |
| 2025-03-19 | 10 | 29 | 18 | 1520 | 2105 | 1560 | 4070 | TB |   | 1 | 152 | 210.5 | 156 | 407 |
| 2025-03-20 | 10 | 27 | 17 | 1505 | 2110 | 1540 | 4430 | CR |   | 1 | 150.5 | 211 | 154 | 443 |

… (191 more rows in the original file)

**Sheet: Rinse lab**

| Dayton rinse analyses, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Twelve monthly samples per stream. Non-detects are carried at the reporting limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| S-1 Cd-CN rinse | pH | Cyanide, total | Cyanide, amenable | Cadmium, total | Chromium, hexavalent | Chromium, total | Nickel, total | Zinc, total | Iron, total | Solids, total suspended | Organic carbon, total | Oil and grease |
| 2025-01-15 | 11.5 | 62.5 | 58.6 | 37.1 | 0.01 | 0.01 | 0.01 | 0.456 | 1.54 | 7.86 | 14.3 |   |
| 2025-02-11 | 11.6 | 58.8 | 54.9 | 35.6 | 0.01 | 0.01 | 0.01 | 0.416 | 1.65 | 7.6 | 14.5 |   |
| 2025-03-10 | 11.5 | 67.3 | 63.3 | 33.4 | 0.01 | 0.01 | 0.01 | 0.4 | 1.32 | 7.8 | 13.1 |   |
| 2025-04-14 | 11.1 | 75.8 | 71.5 | 36.6 | 0.01 | 0.01 | 0.01 | 0.426 | 1.57 | 7.86 | 14.8 |   |
| 2025-05-16 | 11 | 58.6 | 54.6 | 31.2 | 0.01 | 0.01 | 0.01 | 0.379 | 1.39 | 8.09 | 13.6 |   |
| 2025-06-12 | 11.2 | 71.9 | 68.2 | 33.9 | 0.01 | 0.01 | 0.01 | 0.388 | 1.47 | 8.22 | 12.9 |   |
| 2025-07-15 | 11.3 | 61.3 | 57.3 | 37.5 | 0.01 | 0.01 | 0.01 | 0.367 | 1.38 | 7.62 | 12.9 |   |
| 2025-08-15 | 11.4 | 73.4 | 69.4 | 38.5 | 0.01 | 0.01 | 0.01 | 0.441 | 1.76 | 8.2 | 14.2 |   |
| 2025-09-15 | 11.2 | 68.5 | 64 | 40.2 | 0.01 | 0.01 | 0.01 | 0.433 | 1.6 | 8.47 | 13.8 |   |
| 2025-10-13 | 11.6 | 63.9 | 59.8 | 32.4 | 0.01 | 0.01 | 0.01 | 0.395 | 1.36 | 8.05 | 16 |   |
| 2025-11-10 | 11.3 | 74.6 | 70.9 | 33.4 | 0.01 | 0.01 | 0.01 | 0.447 | 1.33 | 8.2 | 13 |   |
| 2025-12-10 | 11.4 | 79.5 | 75.5 | 42.3 | 0.01 | 0.01 | 0.01 | 0.492 | 1.64 | 8.02 | 14.9 |   |
| Average | 11.3417 | 68.0083 | 64 | 36.0083 | 0.01 | 0.01 | 0.01 | 0.42 | 1.5008 | 7.9992 | 14 |   |
| Maximum | 11.6 | 79.5 | 75.5 | 42.3 | 0.01 | 0.01 | 0.01 | 0.492 | 1.76 | 8.47 | 16 |   |
| S-2 Chromate rinse | pH | Cyanide, total | Cyanide, amenable | Cadmium, total | Chromium, hexavalent | Chromium, total | Nickel, total | Zinc, total | Iron, total | Solids, total suspended | Organic carbon, total | Oil and grease |
| 2025-01-15 | 2.9 | 0.01 | 0.01 | 2.6 | 53.5 | 56.5 | 0.541 | 5.28 | 1.14 | 6.1 | 9.74 |   |
| 2025-02-11 | 3 | 0.01 | 0.01 | 2.33 | 58.3 | 63.4 | 0.693 | 4.82 | 1.27 | 6.09 | 8.75 |   |
| 2025-03-10 | 2.8 | 0.01 | 0.01 | 2.27 | 54.5 | 58.4 | 0.534 | 4.82 | 1.17 | 5.87 | 8.65 |   |
| 2025-04-14 | 2.9 | 0.01 | 0.01 | 2.48 | 64.6 | 70 | 0.682 | 5.43 | 1.46 | 6.26 | 10 |   |
| 2025-05-16 | 2.8 | 0.01 | 0.01 | 2.36 | 54.4 | 56.4 | 0.505 | 5.13 | 1.13 | 5.7 | 7.99 |   |
| 2025-06-12 | 2.9 | 0.01 | 0.01 | 2.24 | 52.2 | 55.8 | 0.62 | 4.74 | 1 | 6.35 | 8.46 |   |
| 2025-07-15 | 2.7 | 0.01 | 0.01 | 2.3 | 56.9 | 61.3 | 0.593 | 5.24 | 1.24 | 4.84 | 10.1 |   |
| 2025-08-15 | 2.9 | 0.01 | 0.01 | 2.4 | 58.6 | 62.6 | 0.606 | 4.95 | 1.23 | 6.34 | 9.16 |   |
| 2025-09-15 | 3.2 | 0.01 | 0.01 | 2.61 | 56.5 | 60.3 | 0.608 | 5.94 | 1.38 | 6.66 | 8.98 |   |
| 2025-10-13 | 3 | 0.01 | 0.01 | 2.24 | 54.3 | 58 | 0.591 | 5.68 | 1.09 | 5.94 | 7.93 |   |
| 2025-11-10 | 2.8 | 0.01 | 0.01 | 2.42 | 49.9 | 54.2 | 0.634 | 5.08 | 1.1 | 5.28 | 8.4 |   |
| 2025-12-10 | 2.9 | 0.01 | 0.01 | 2.57 | 58.2 | 63.1 | 0.595 | 5.28 | 1.19 | 6.58 | 9.77 |   |
| Average | 2.9 | 0.01 | 0.01 | 2.4017 | 55.9917 | 60 | 0.6002 | 5.1992 | 1.2 | 6.0008 | 8.9942 |   |
| Maximum | 3.2 | 0.01 | 0.01 | 2.61 | 64.6 | 70 | 0.693 | 5.94 | 1.46 | 6.66 | 10.1 |   |
| S-3 Zn-Ni rinse | pH | Cyanide, total | Cyanide, amenable | Cadmium, total | Chromium, hexavalent | Chromium, total | Nickel, total | Zinc, total | Iron, total | Solids, total suspended | Organic carbon, total | Oil and grease |
| 2025-01-15 | 12.2 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.68 | 41.2 | 0.531 | 11.1 | 189 |   |
| 2025-02-11 | 12.1 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.78 | 36.9 | 0.51 | 10.6 | 185 |   |
| 2025-03-10 | 12.1 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.62 | 36.2 | 0.46 | 10.4 | 164 |   |
| 2025-04-14 | 12.2 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 9.46 | 43.8 | 0.476 | 12.1 | 189 |   |
| 2025-05-16 | 12 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 7.51 | 36.5 | 0.467 | 10.5 | 197 |   |
| 2025-06-12 | 12.4 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.13 | 35.6 | 0.455 | 11.4 | 184 |   |
| 2025-07-15 | 12.3 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 7.45 | 35.9 | 0.503 | 10.8 | 192 |   |
| 2025-08-15 | 12.3 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.36 | 37.3 | 0.462 | 11.9 | 190 |   |
| 2025-09-15 | 12.3 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.8 | 38.7 | 0.552 | 10.8 | 196 |   |
| 2025-10-13 | 12 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 7.66 | 35.6 | 0.513 | 10.6 | 168 |   |
| 2025-11-10 | 12.1 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.51 | 35.6 | 0.462 | 10.4 | 191 |   |
| 2025-12-10 | 12.2 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 10 | 42.7 | 0.611 | 11.4 | 175 |   |
| Average | 12.1833 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 8.4967 | 38 | 0.5002 | 11 | 185 |   |
| Maximum | 12.4 | 0.01 | 0.01 | 0.005 | 0.01 | 0.01 | 10 | 43.8 | 0.611 | 12.1 | 197 |   |
| S-4 Cleaner/pickle rinse | pH | Cyanide, total | Cyanide, amenable | Cadmium, total | Chromium, hexavalent | Chromium, total | Nickel, total | Zinc, total | Iron, total | Solids, total suspended | Organic carbon, total | Oil and grease |
| 2025-01-15 | 4.8 | 0.01 | 0.01 | 0.267 | 0.01 | 0.547 | 0.289 | 6.73 | 49.3 | 47.4 | 63.6 | 43.8 |
| 2025-02-11 | 5.3 | 0.01 | 0.01 | 0.293 | 0.01 | 0.388 | 0.31 | 6.87 | 46.4 | 39.9 | 65.2 | 33.5 |
| 2025-03-10 | 8.1 | 0.01 | 0.01 | 0.286 | 0.01 | 0.393 | 0.276 | 6.44 | 41.9 | 37.7 | 61.5 | 40.6 |
| 2025-04-14 | 6 | 0.01 | 0.01 | 0.368 | 0.01 | 0.397 | 0.299 | 7.17 | 47.7 | 54.4 | 59.5 | 40.3 |
| 2025-05-16 | 6 | 0.01 | 0.01 | 0.301 | 0.01 | 0.367 | 0.285 | 6.35 | 44.6 | 42.7 | 57.5 | 36.8 |
| 2025-06-12 | 4.9 | 0.01 | 0.01 | 0.264 | 0.01 | 0.418 | 0.305 | 5.54 | 54.3 | 39.2 | 65.3 | 39.5 |
| 2025-07-15 | 6.4 | 0.01 | 0.01 | 0.301 | 0.01 | 0.366 | 0.283 | 6.28 | 43.7 | 39.8 | 59.5 | 38.1 |
| 2025-08-15 | 5.2 | 0.01 | 0.01 | 0.279 | 0.01 | 0.362 | 0.312 | 6.59 | 45.1 | 42.1 | 67.1 | 37.6 |
| 2025-09-15 | 5.1 | 0.01 | 0.01 | 0.343 | 0.01 | 0.41 | 0.296 | 6.84 | 54.2 | 46.4 | 67.9 | 34.1 |
| 2025-10-13 | 6.2 | 0.01 | 0.01 | 0.273 | 0.01 | 0.367 | 0.28 | 6.69 | 46.2 | 47.5 | 56.9 | 32.5 |
| 2025-11-10 | 4.7 | 0.01 | 0.01 | 0.283 | 0.01 | 0.363 | 0.312 | 6.07 | 49.1 | 53.1 | 58 | 39.9 |
| 2025-12-10 | 7.8 | 0.01 | 0.01 | 0.342 | 0.01 | 0.422 | 0.353 | 6.42 | 53.4 | 49.8 | 62 | 39.4 |

… (2 more rows in the original file)

**Sheet: Jar tests**

| Bench data used, report QEL-25-3308 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Filtered results, mg/L |   |   |   |   |   |   |
| Series B, filtered (S-1 + S-2 + S-4) | pH | Cd | Cr | Ni | Zn |   |
| B-1 | 8.5 | 2.3 | 0.22 | 0.18 | 0.7 |   |
| B-2 | 9 | 0.82 | 0.28 | 0.11 | 0.38 |   |
| B-3 | 9.5 | 0.23 | 0.46 | 0.06 | 0.41 |   |
| B-4 | 10 | 0.085 | 1.1 | 0.05 | 0.86 |   |
| B-5 | 10.5 | 0.04 | 2.2 | 0.05 | 1.9 |   |
| B-6 | 11 | 0.028 | 4.3 | 0.05 | 3.9 |   |
| At the pH set point (log interpolation) | 10.2 | 0.0629 | 1.4515 | 0.05 | 1.1809 |   |
| Series A, filtered (all four streams) | pH | Cd | Cr | Ni | Zn | Why it fails for Building 4 |
| A-1 | 8.5 | 2.6 | 0.24 | 1.42 | 1.6 | Cd over daily max. |
| A-2 | 9 | 1.05 | 0.3 | 1.36 | 1.1 | Cd over daily max. |
| A-3 | 9.5 | 0.38 | 0.52 | 1.31 | 0.95 | Cd over daily max. |
| A-4 | 10 | 0.21 | 1.15 | 1.28 | 1.3 | Cd over daily max. |
| A-5 | 10.5 | 0.14 | 2.3 | 1.27 | 2.3 | Cd over daily max. |
| A-6 | 11 | 0.12 | 4.5 | 1.27 | 4.6 | Cd over daily max. Cr over daily max. Zn over daily max. |
| S-3 alone and D-7 | Fe dose | Cd | Ni | Zn |   |   |
| D-4 | 50 |   | 3.6 | 2.2 |   |   |
| D-5 (design basis) | 100 |   | 1.3 | 0.74 |   |   |
| D-6 | 200 |   | 0.95 | 0.6 |   |   |
| D-7: D-5 filtrate put into Series B, pH 10.5 |   | 0.11 |   |   |   | S-3 amines raise Cd from 0.040 to 0.11 even after S-3 is treated. S-3 water must join after cadmium is out. |

**Sheet: Flows and loads**

| Rinse flows and loads |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Flow follows line hours (fixed restrictors). Pounds follow racks. |   |   |   |   |   |   |
| Rinse flow | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| S-1 cadmium cyanide rinse | gal/d | 1480.25 | 2394.47 | 2993.09 | 2993.09 | Average gal/h x line hours |
| S-2 chromate rinse | gal/d | 2076.06 | 3358.27 | 4197.83 | 4197.83 | Average gal/h x line hours |
| S-3 zinc-nickel rinse | gal/d | 1480.35 | 2394.63 | 2993.29 | 2993.29 | Average gal/h x line hours |
| S-4 cleaner and pickle rinse | gal/d | 4155.96 | 6722.72 | 8403.41 | 8403.41 | Average gal/h x line hours |
| Total rinse water | gal/d | 9192.63 | 14870.1 | 18587.6 | 18587.6 |   |
| Total while the line is open | gpm | 15.4897 | 15.4897 | 15.4897 | 15.4897 | Above the 13.3 gpm left at MH-4, so water has to be stored and metered |
| S-1 highest day | gal/d |   | 2640 | 3300 | 3300 | Highest Dayton day, gal/h x line hours |
| S-2 highest day | gal/d |   | 3595.79 | 4494.74 | 4494.74 | Highest Dayton day, gal/h x line hours |
| S-3 highest day | gal/d |   | 2568 | 3210 | 3210 | Highest Dayton day, gal/h x line hours |
| S-4 highest day | gal/d |   | 7222.86 | 9028.57 | 9028.57 | Highest Dayton day, gal/h x line hours |
| Strength ratio to the Dayton averages (racks per hour) |   |   |   |   |   |   |
| Cadmium racks | x | 1 | 1.2532 | 1.2532 | 1.2532 | Same water per hour, more parts per hour, so stronger rinses |
| Zinc-nickel racks | x | 1 | 1.2515 | 1.2515 | 1.2515 |   |
| All racks | x | 1 | 1.2526 | 1.2526 | 1.2526 |   |
| S-1 cadmium cyanide rinse: average concentration |   |   |   |   |   |   |
| Cyanide, total | mg/L | 68.0083 | 85.2305 | 85.2305 | 85.2305 | Average of 12 samples x strength ratio |
| Cyanide, amenable | mg/L | 64 | 80.2071 | 80.2071 | 80.2071 | Average of 12 samples x strength ratio |
| Cadmium | mg/L | 36.0083 | 45.1269 | 45.1269 | 45.1269 | Average of 12 samples x strength ratio |
| Zinc | mg/L | 0.42 | 0.5264 | 0.5264 | 0.5264 | Average of 12 samples x strength ratio |
| Iron | mg/L | 1.5008 | 1.8809 | 1.8809 | 1.8809 | Average of 12 samples x strength ratio |
| Suspended solids | mg/L | 7.9992 | 10.0248 | 10.0248 | 10.0248 | Average of 12 samples x strength ratio |
| S-1: average load |   |   |   |   |   |   |
| Cyanide, total | lb/d | 0.8396 | 1.702 | 2.1276 | 2.1276 |   |
| Cyanide, amenable | lb/d | 0.7901 | 1.6017 | 2.0022 | 2.0022 |   |
| Cadmium | lb/d | 0.4445 | 0.9012 | 1.1265 | 1.1265 |   |
| Zinc | lb/d | 0.0052 | 0.0105 | 0.0131 | 0.0131 |   |
| Iron | lb/d | 0.0185 | 0.0376 | 0.047 | 0.047 |   |
| Suspended solids | lb/d | 0.0988 | 0.2002 | 0.2502 | 0.2502 |   |
| S-2 chromate rinse: average concentration |   |   |   |   |   |   |
| Chromium, hexavalent | mg/L | 55.9917 | 70.1708 | 70.1708 | 70.1708 | Average of 12 samples x strength ratio |
| Chromium, total | mg/L | 60 | 75.1941 | 75.1941 | 75.1941 | Average of 12 samples x strength ratio |
| Cadmium | mg/L | 2.4017 | 3.0099 | 3.0099 | 3.0099 | Average of 12 samples x strength ratio |
| Nickel | mg/L | 0.6002 | 0.7522 | 0.7522 | 0.7522 | Average of 12 samples x strength ratio |
| Zinc | mg/L | 5.1992 | 6.5158 | 6.5158 | 6.5158 | Average of 12 samples x strength ratio |
| Iron | mg/L | 1.2 | 1.5039 | 1.5039 | 1.5039 | Average of 12 samples x strength ratio |
| Suspended solids | mg/L | 6.0008 | 7.5205 | 7.5205 | 7.5205 | Average of 12 samples x strength ratio |
| S-2: average load |   |   |   |   |   |   |
| Chromium, hexavalent | lb/d | 0.9695 | 1.9653 | 2.4567 | 2.4567 |   |
| Chromium, total | lb/d | 1.0389 | 2.106 | 2.6325 | 2.6325 |   |
| Cadmium | lb/d | 0.0416 | 0.0843 | 0.1054 | 0.1054 |   |
| Nickel | lb/d | 0.0104 | 0.0211 | 0.0263 | 0.0263 |   |
| Zinc | lb/d | 0.09 | 0.1825 | 0.2281 | 0.2281 |   |
| Iron | lb/d | 0.0208 | 0.0421 | 0.0527 | 0.0527 |   |
| Suspended solids | lb/d | 0.1039 | 0.2106 | 0.2633 | 0.2633 |   |
| S-3 zinc-nickel rinse: average concentration |   |   |   |   |   |   |
| Nickel | mg/L | 8.4967 | 10.6338 | 10.6338 | 10.6338 | Average of 12 samples x strength ratio |
| Zinc | mg/L | 38 | 47.5582 | 47.5582 | 47.5582 | Average of 12 samples x strength ratio |
| Iron | mg/L | 0.5002 | 0.626 | 0.626 | 0.626 | Average of 12 samples x strength ratio |
| Suspended solids | mg/L | 11 | 13.7668 | 13.7668 | 13.7668 | Average of 12 samples x strength ratio |
| S-3: average load |   |   |   |   |   |   |
| Nickel | lb/d | 0.1049 | 0.2124 | 0.2655 | 0.2655 |   |
| Zinc | lb/d | 0.4692 | 0.9498 | 1.1872 | 1.1872 |   |
| Iron | lb/d | 0.0062 | 0.0125 | 0.0156 | 0.0156 |   |
| Suspended solids | lb/d | 0.1358 | 0.2749 | 0.3437 | 0.3437 |   |
| S-4 cleaner and pickle rinse: average concentration |   |   |   |   |   |   |
| Cadmium | mg/L | 0.3 | 0.3758 | 0.3758 | 0.3758 | Average of 12 samples x strength ratio |
| Chromium, total | mg/L | 0.4 | 0.501 | 0.501 | 0.501 | Average of 12 samples x strength ratio |

… (13 more rows in the original file)

**Sheet: Spent baths**

| Spent baths: how often, how much, where they go |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Frequency scaled from 2025 dumps per rack. |   |   |   |   |   |   |
| 2025 record | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| B-1 Cadmium cyanide strip: dumps in 2025 | no. |   | 3 |   |   | Bath dumps sheet. 250 gal each. |
| B-1 volume per dump | gal |   | 250 |   |   | Bath dumps sheet |
| B-2 Hexavalent chromate: dumps in 2025 | no. |   | 7 |   |   | Bath dumps sheet. 300 gal each. |
| B-2 volume per dump | gal |   | 300 |   |   | Bath dumps sheet |
| B-3 Zn-Ni carbonate purge: dumps in 2025 | no. |   | 6 |   |   | Bath dumps sheet. 120 gal each. |
| B-3 volume per dump | gal |   | 120 |   |   | Bath dumps sheet |
| B-4 HCl pickle: dumps in 2025 | no. |   | 13 |   |   | Bath dumps sheet. 500 gal each. |
| B-4 volume per dump | gal |   | 500 |   |   | Bath dumps sheet |
| B-5 Alkaline soak cleaner: dumps in 2025 | no. |   | 6 |   |   | Bath dumps sheet. 600 gal each. |
| B-5 volume per dump | gal |   | 600 |   |   | Bath dumps sheet |
| Frequency and volume | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| B-1 Cadmium cyanide strip: dumps per year | no./yr | 3 | 6.1308 | 7.6635 | 7.6635 | 2025 dumps per Cd rack x racks per year |
| gallons per year | gal/yr | 750 | 1532.7 | 1915.87 | 1915.87 |   |
| production days between dumps | d |   | 40.7778 | 32.6222 | 32.6222 |   |
| average | gal/d |   | 6.1308 | 7.6635 | 7.6635 |   |
| B-2 Hexavalent chromate: dumps per year | no./yr | 7 | 14.3052 | 17.8815 | 17.8815 | 2025 dumps per Cd rack x racks per year |
| gallons per year | gal/yr | 2100 | 4291.55 | 5364.44 | 5364.44 |   |
| production days between dumps | d |   | 17.4762 | 13.981 | 13.981 |   |
| average | gal/d |   | 17.1662 | 21.4578 | 21.4578 |   |
| B-3 Zn-Ni carbonate purge: dumps per year | no./yr | 6 | 12.2449 | 15.3061 | 15.3061 | 2025 dumps per Zn-Ni rack x racks per year |
| gallons per year | gal/yr | 720 | 1469.39 | 1836.73 | 1836.73 |   |
| production days between dumps | d |   | 20.4167 | 16.3333 | 16.3333 |   |
| average | gal/d |   | 5.8776 | 7.3469 | 7.3469 |   |
| B-4 HCl pickle: dumps per year | no./yr | 13 | 26.5532 | 33.1915 | 33.1915 | 2025 dumps per rack x racks per year |
| gallons per year | gal/yr | 6500 | 13276.6 | 16595.7 | 16595.7 |   |
| production days between dumps | d |   | 9.4151 | 7.5321 | 7.5321 |   |
| average | gal/d |   | 53.1064 | 66.383 | 66.383 |   |
| B-5 Alkaline soak cleaner: dumps per year | no./yr | 6 | 12.2553 | 15.3191 | 15.3191 | 2025 dumps per rack x racks per year |
| gallons per year | gal/yr | 3600 | 7353.19 | 9191.49 | 9191.49 |   |
| production days between dumps | d |   | 20.3993 | 16.3194 | 16.3194 |   |
| average | gal/d |   | 29.4128 | 36.766 | 36.766 |   |
| Bath strength | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| B-1 Cyanide, total | mg/L |   | 42000 |   |   | Bath analyses sheet |
| B-1 Cyanide, amenable | mg/L |   | 39500 |   |   | Bath analyses sheet |
| B-1 Cadmium | mg/L |   | 18000 |   |   | Bath analyses sheet |
| B-1 Iron | mg/L |   | 900 |   |   | Bath analyses sheet |
| B-1 Zinc | mg/L |   | 310 |   |   | Bath analyses sheet |
| B-2 Chromium, hexavalent | mg/L |   | 9500 |   |   | Bath analyses sheet |
| B-2 Chromium, total | mg/L |   | 11200 |   |   | Bath analyses sheet |
| B-2 Cadmium | mg/L |   | 1150 |   |   | Bath analyses sheet |
| B-2 Zinc | mg/L |   | 1400 |   |   | Bath analyses sheet |
| B-2 Iron | mg/L |   | 160 |   |   | Bath analyses sheet |
| B-2 Nickel | mg/L |   | 15 |   |   | Bath analyses sheet |
| B-3 Nickel | mg/L |   | 1350 |   |   | Bath analyses sheet |
| B-3 Zinc | mg/L |   | 8600 |   |   | Bath analyses sheet |
| B-3 Iron | mg/L |   | 25 |   |   | Bath analyses sheet |
| B-4 Iron | mg/L |   | 62000 |   |   | Bath analyses sheet |
| B-4 Zinc | mg/L |   | 2100 |   |   | Bath analyses sheet |
| B-4 Cadmium | mg/L |   | 35 |   |   | Bath analyses sheet |
| B-4 Nickel | mg/L |   | 60 |   |   | Bath analyses sheet |
| B-4 Chromium, total | mg/L |   | 22 |   |   | Bath analyses sheet |
| B-4 Oil and grease | mg/L |   | 180 |   |   | Bath analyses sheet |
| B-5 Iron | mg/L |   | 380 |   |   | Bath analyses sheet |
| B-5 Zinc | mg/L |   | 45 |   |   | Bath analyses sheet |
| B-5 Cadmium | mg/L |   | 1.2 |   |   | Bath analyses sheet |
| B-5 Chromium, total | mg/L |   | 3 |   |   | Bath analyses sheet |
| B-5 Nickel | mg/L |   | 2 |   |   | Bath analyses sheet |

… (30 more rows in the original file)

**Sheet: Chemistry**

| Reagents and reactions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Doses from the bench report where tested. Acid and base demands are estimates; see Assumptions. |   |   |   |   |   |   |
| S-1 cyanide destruction (batch, T-101A/B) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Chlorine fed | lb/d |   | 13.7865 | 17.2332 | 17.2332 | Total cyanide x 8.1 |
| 12.5% hypochlorite | gal/d |   | 13.2563 | 16.5704 | 16.5704 |   |
| Bleach tote (250 gal) lasts | prod. days |   | 18.859 | 15.0872 | 15.0872 |   |
| Iron-bound cyanide left after chlorine | mg/L |   | 5.0234 | 5.0234 | 5.0234 | Total minus amenable. Lab saw 3.9 mg/L left from 66.8. |
| Same, from iron in S-1 as Fe(CN)6 | mg/L |   | 5.2571 | 5.2571 | 5.2571 | All the iron in S-1 is tied up as iron cyanide. It comes from the steel anode baskets and coils. |
| Metabisulfite to remove leftover chlorine | lb/d |   | 0.6037 | 0.7546 | 0.7546 | 1.34 lb per lb Cl2 |
| Acid demand, pH 11.3 to 8.5 | meq/L |   | 5 |   |   | Assumed; confirm by titration |
| Sulfuric acid | lb/d |   | 4.8952 | 6.119 | 6.119 |   |
| S-2 chromium reduction (batch, T-201A/B) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Hexavalent chromium, rinse + B-2 average | lb/d |   | 3.3254 | 4.1568 | 4.1568 |   |
| Metabisulfite, average day | lb/d |   | 11.3064 | 14.133 | 14.133 |   |
| Metabisulfite, day a B-2 dump is treated | lb |   | 87.4967 | 89.1673 | 89.1673 | Whole 300 gal dump in one batch |
| 38% bisulfite, average incl. chlorine removal | gal/d |   | 3.0935 | 3.8669 | 3.8669 |   |
| 38% bisulfite for a B-2 batch | gal |   | 22.7264 | 23.1603 | 23.1603 |   |
| Bisulfite drum (55 gal) lasts | prod. days |   | 17.7791 | 14.2233 | 14.2233 |   |
| Acid demand to pH 2.5 and reaction | meq/L |   | 5 |   |   | Assumed; confirm by titration |
| Sulfuric acid | lb/d |   | 6.8655 | 8.5819 | 8.5819 |   |
| S-3 iron co-precipitation (batch, T-301A/B) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Batch volume with B-3 purge | gal/d |   | 2400.51 | 3000.64 | 3000.64 |   |
| Nickel in the batch | mg/L |   | 13.9132 | 13.9132 | 13.9132 | Rinse plus metered purge |
| Zinc in the batch | mg/L |   | 68.4985 | 68.4985 | 68.4985 |   |
| Iron dose | mg/L |   | 161.782 | 161.782 | 161.782 | Iron kept in the same ratio to nickel as run D-5 |
| Iron | lb/d |   | 3.2389 | 4.0486 | 4.0486 |   |
| Ferrous sulfate heptahydrate, dry | lb/batch |   | 16.114 | 20.1425 | 20.1425 | 20.1% Fe. Added by hand once a day. |
| Acid demand, pH 12.2 to 2.8 (rinse) | meq/L |   | 35 |   |   | Assumed; confirm by titration |
| Acid demand of B-3 purge | eq/L |   | 5 |   |   | Assumed |
| Sulfuric acid | lb/d |   | 46.2844 | 57.8555 | 57.8555 |   |
| Base for leftover acid and buffering | meq/L |   | 5 |   |   | Assumed |
| Hydrated lime to pH 9.5 | lb/batch |   | 10.8949 | 13.6186 | 13.6186 | Metal equivalents + allowance, 10% excess |
| Main precipitation (continuous, LC-20) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Iron from B-4 pickle | lb/d |   | 27.4602 | 34.3253 | 34.3253 |   |
| Free acid in B-4 | eq/L |   | 1.65 |   |   | 6% HCl, about 60 g/L |
| Base for buffering and leftover S-2 acid | meq/L |   | 4 |   |   | Assumed over the main-train flow |
| Chromium | lb/d |   | 3.7481 | 4.6851 | 4.6851 |   |
| Zinc | lb/d |   | 1.791 | 2.2388 | 2.2388 |   |
| Cadmium | lb/d |   | 1.187 | 1.4837 | 1.4837 |   |
| Nickel | lb/d |   | 0.0713 | 0.0892 | 0.0892 |   |
| Iron | lb/d |   | 31.0265 | 38.7831 | 38.7831 |   |
| Main-train flow (S-1, S-2, S-4, B-2, B-4, B-5) | gal/d |   | 12575.1 | 15718.9 | 15718.9 |   |
| Sodium hydroxide | lb/d |   | 117.648 | 147.06 | 147.06 | Metal equivalents + pickle acid + buffering, 15% allowance. No credit for B-5 alkalinity. |
| 50% caustic | gal/d |   | 18.4402 | 23.0502 | 23.0502 |   |
| Caustic tote (250 gal) lasts | prod. days |   | 13.5574 | 10.8459 | 10.8459 |   |
| Acid to trim pH 10.2 to 8.5 | meq/L |   | 1.5 |   |   | Assumed |
| Sulfuric acid, trim | lb/d |   | 7.7125 | 9.6406 | 9.6406 |   |
| Sulfuric acid, all uses | lb/d |   | 65.7576 | 82.197 | 82.197 |   |
| 93% acid | gal/d |   | 4.6308 | 5.7885 | 5.7885 |   |
| Acid drum (55 gal) lasts | prod. days |   | 11.877 | 9.5016 | 9.5016 |   |
| Anionic polymer at 2 mg/L | lb/d |   | 0.2498 | 0.3122 | 0.3122 | QEL section 1 |
| Water added with chemicals | gal/d |   | 59.4208 | 69.276 | 69.276 | Includes 20 gal/d of make-down water |
| Annual chemical use | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| 12.5% sodium hypochlorite | gal/yr |   | 3314.07 | 4142.59 | 4142.59 |   |
| 38% sodium bisulfite | gal/yr |   | 773.381 | 966.726 | 966.726 |   |
| 93% sulfuric acid | gal/yr |   | 1157.7 | 1447.13 | 1447.13 |   |
| 50% sodium hydroxide | gal/yr |   | 4610.04 | 5762.55 | 5762.55 |   |
| Ferrous sulfate heptahydrate | lb/yr |   | 4028.49 | 5035.62 | 5035.62 |   |
| Hydrated lime | lb/yr |   | 2723.72 | 3404.65 | 3404.65 |   |
| Polymer | lb/yr |   | 62.4485 | 78.0606 | 78.0606 |   |

**Sheet: Effluent**

| Predicted quality at the sampling points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Compliance is shown without taking credit for the resin columns. |   |   |   |   |   |   |
| Flow split | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Main train (cadmium removed) | gal/d |   | 12575.1 | 15718.9 | 15718.9 |   |
| S-3 train | gal/d |   | 2400.51 | 3000.64 | 3000.64 |   |
| S-3 share of final | fraction |   | 0.1603 | 0.1603 | 0.1603 |   |
| Sample point SP-A, average (no credit for IX-1) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| S-3 treated nickel | mg/L |   | 2.1032 | 2.1032 | 2.1032 | Run D-5 scaled up in step with batch strength (a cautious assumption) |
| S-3 treated zinc | mg/L |   | 1.32 | 1.32 | 1.32 | Same |
| Cadmium | mg/L |   | 0.0536 | 0.0536 | 0.0536 | Series B at the pH set point; S-3 has no cadmium |
| Chromium, total | mg/L |   | 1.2204 | 1.2204 | 1.2204 |   |
| Chromium, hexavalent | mg/L |   | 0.02 | 0.02 | 0.02 | Below 0.02 after reduction (QEL section 2) |
| Nickel | mg/L |   | 0.3791 | 0.3791 | 0.3791 |   |
| Zinc | mg/L |   | 1.2032 | 1.2032 | 1.2032 |   |
| Oil and grease, no removal credited | mg/L |   | 31.0451 | 31.0451 | 31.0451 |   |
| Total cyanide at SP-A | mg/L |   | 0.8032 | 0.8032 | 0.8032 | Iron-bound, harmless to the process, counted as total cyanide |
| Total cyanide at SP-A, highest day | mg/L |   | 0.9857 | 0.9857 | 0.9857 | Highest iron sample |
| Total cyanide at MH-4, highest day | mg/L |   | 0.6657 | 0.6804 | 0.6804 | Where the local limit of 1.0 applies |
| Share of limit used (100% = at the limit) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Cadmium, of design monthly average | % |   | 0.7657 | 0.7657 | 0.7657 |   |
| Chromium, of design monthly average | % |   | 0.7137 | 0.7137 | 0.7137 |   |
| Nickel, of design monthly average | % |   | 0.1648 | 0.1648 | 0.1648 |   |
| Zinc, of design monthly average | % |   | 0.813 | 0.813 | 0.813 |   |
| pH window for the main train | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| pH |   | Cd | Cr | Zn | All under monthly avg? | At SP-A, case Phase 2 |
| 9.6 |   | 0.1591 | 0.4614 | 0.6109 | no |   |
| 9.7 |   | 0.1305 | 0.549 | 0.6746 | no |   |
| 9.8 |   | 0.1071 | 0.6533 | 0.7485 | no |   |
| 9.9 |   | 0.0879 | 0.7775 | 0.8343 | no |   |
| 10 |   | 0.0722 | 0.9253 | 0.9337 | no |   |
| 10.1 |   | 0.0622 | 1.0626 | 1.0578 | OK |   |
| 10.2 |   | 0.0536 | 1.2204 | 1.2032 | OK |   |
| 10.3 |   | 0.0462 | 1.4016 | 1.3735 | OK |   |
| 10.4 |   | 0.0399 | 1.6098 | 1.5731 | no |   |
| 10.5 |   | 0.0344 | 1.849 | 1.807 | no |   |
| 10.6 |   | 0.0321 | 2.1139 | 2.0538 | no |   |
| 10.7 |   | 0.0299 | 2.4169 | 2.3388 | no |   |
| 10.8 |   | 0.0279 | 2.7633 | 2.6678 | no |   |
| If samples were taken at MH-4 instead (combined wastestream formula, 40 CFR 403.6(e)) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Process share of MH-4 flow | fraction |   | 0.6738 | 0.6887 | 0.6887 | RO reject and cooling blowdown are dilution water |
| Cadmium monthly average would drop to | mg/L |   | 0.0472 | 0.0482 | 0.0482 |   |
| Chromium monthly average would drop to | mg/L |   | 1.1521 | 1.1778 | 1.1778 |   |
| Zinc monthly average would drop to | mg/L |   | 0.9972 | 1.0193 | 1.0193 |   |

**Sheet: Sludge**

| Sludge and filter presses |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dry solids by stoichiometry plus suspended solids |   |   |   |   |   |   |
| Main train solids (LC-20, T-601, FP-1) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Iron as Fe(OH)3 | lb/d |   | 59.2606 | 74.0758 | 74.0758 | Mostly the B-4 pickle |
| Chromium as Cr(OH)3 | lb/d |   | 7.4212 | 9.2765 | 9.2765 |   |
| Zinc as Zn(OH)2 | lb/d |   | 2.7223 | 3.4029 | 3.4029 |   |
| Cadmium as Cd(OH)2 | lb/d |   | 1.5431 | 1.9289 | 1.9289 |   |
| Nickel as Ni(OH)2 | lb/d |   | 0.1127 | 0.1409 | 0.1409 |   |
| Suspended solids in rinses | lb/d |   | 3.5712 | 4.464 | 4.464 |   |
| Dry solids, main | lb/d |   | 74.6311 | 93.2889 | 93.2889 |   |
| Sludge at 2% solids | gal/d |   | 442.999 | 553.749 | 553.749 | To thickening tank T-601 |
| T-601 (1,800 gal working) holds | prod. days |   | 4.0632 | 3.2506 | 3.2506 |   |
| Wet cake, main | lb/d |   | 248.77 | 310.963 | 310.963 |   |
| Cake volume | cu ft/d |   | 3.3169 | 4.1462 | 4.1462 |   |
| FP-1 cycles (5 cu ft) | per day |   | 0.6634 | 0.8292 | 0.8292 | One a day on average, two after a B-2 batch. Two fit in a shift. |
| Dry solids on the day after a B-2 batch | lb |   | 131.96 | 149.748 | 149.748 |   |
| FP-1 cycles that day | no. |   | 1.173 | 1.3311 | 1.3311 |   |
| S-3 solids (LC-10, FP-2) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Dry solids, S-3 | lb/d |   | 10.6201 | 13.2751 | 13.2751 | Includes 15% of the lime as grit and carbonate |
| Wet cake, S-3 | lb/d |   | 35.4002 | 44.2502 | 44.2502 |   |
| Production days per FP-2 cycle (2 cu ft) | d |   | 4.2373 | 3.3898 | 3.3898 |   |
| Filter cake leaving (F006) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Wet cake, total | lb/d |   | 284.171 | 355.213 | 355.213 |   |
| Wet cake | tons/yr |   | 35.5213 | 44.4017 | 44.4017 |   |
| Production days to fill a 2,000 lb supersack | d |   | 7.038 | 5.6304 | 5.6304 |   |
| Share of cake from B-4 pickle iron | % |   | 0.6152 | 0.6152 | 0.6152 |   |

**Sheet: Tanks**

| Tank and equipment sizing checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Batch tanks (one fills while the other is treated and drained) | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| T-101A/B cyanide, FT-4200 working volume | gal |   | 3780 |   |   | 8-6 dia x 11-0. Passes door 118B; 4-0 left to pull the mixer shaft. |
| average day uses | % |   | 0.637 | 0.7962 | 0.7962 |   |
| highest day uses | % |   | 0.7019 | 0.8774 | 0.8774 | Highest Dayton day, plus bath and reagents |
| T-201A/B chromate, FT-5500 working volume | gal |   | 4950 |   |   | 9-6 dia x 11-8. Too tall for a top mixer (needs 4-0 above); pump and eductor mixed. |
| average day uses | % |   | 0.6784 | 0.848 | 0.848 |   |
| highest day uses | % |   | 0.7916 | 0.9733 | 0.9733 | Highest Dayton day, plus bath and reagents |
| T-301A/B zinc-nickel, FT-4200 working volume | gal |   | 3780 |   |   | As T-101 |
| average day uses | % |   | 0.6351 | 0.7938 | 0.7938 |   |
| highest day uses | % |   | 0.6809 | 0.8511 | 0.8511 | Highest Dayton day, plus bath and reagents |
| Continuous equipment | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Recycle: filter backwash + press water | gal/d |   | 922.999 | 1033.75 | 1033.75 | Two backwashes a day, 30 gpm x 8 min. Press water returns to T-401. |
| LC-20 average over 24 h | gpm |   | 9.415 | 11.6819 | 11.6819 | Rated 20 gpm |
| LC-20 highest rate in the day clock | gpm |   | 12.9122 | 14.0135 | 14.0135 | 10:00 to 14:30, batches released and T-401 held at its heel |
| LC-20 rise rate at that flow | gpm/sq ft |   | 0.1614 | 0.1752 | 0.1752 | 80 sq ft of plate at the rated 0.25 |
| LC-10 rate, batch released over 20 h | gpm |   | 2.0004 | 2.5005 | 2.5005 | Rated 10 gpm |
| T-403 trim tank time (450 gal) | min |   | 47.7962 | 38.5211 | 38.5211 |   |
| Metal reaching the resin, no credit for the guard filter | lb/d |   | 0.1304 | 0.163 | 0.163 | Dissolved Cd + Zn after the main filter |
| Lead vessel lasts | prod. days |   | 114.996 | 91.9967 | 91.9967 | 10 cu ft at 1.5 lb metal per cu ft, assumed. Buckeye to confirm. |
| Discharge | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| Water to the sewer from treatment | gal/d |   | 15035.1 | 18788.8 | 18788.8 |   |
| Most that can be discharged in a weekday | gal/d |   | 20832 | 19632 | 19632 | At the two set points |
| MH-4 peak, line open | gpm |   | 19.4667 | 19.4667 | 19.4667 |   |
| MH-4 peak, line closed | gpm |   | 19.4667 | 19.4667 | 19.4667 |   |
| Highest day to the sewer | gal/d |   | 16191.6 | 20234.5 | 20234.5 | All four streams at their highest together |
| Surplus carried to the weekend if every day were highest | gal/wk |   | 0 | 3012.69 | 3012.69 | Weekend capacity is 25,600 gal/d |
| If treatment stops at 14:30 | Unit | Dayton 2025 | Phase 1 | Phase 2 | What-if | Basis or source |
| T-401 equalization, FT-5500 working volume | gal |   | 4950 |   |   |   |
| T-401 level at 14:30 | gal |   | 400 |   |   | Day clock draws it to the heel by 10:00 and holds it there |
| Cleaner rinse arriving | gpm |   | 7.0028 | 7.0028 | 7.0028 |   |
| T-401 can keep filling for | h |   | 10.8289 | 10.8289 | 10.8289 |   |
| Line hours left after 14:30 | h |   | 7.5 | 11.5 | 11.5 |   |
| Share of the evening covered | % |   | 1 | 0.9416 | 0.9416 | S-1, S-2 and S-3 are collecting in their own tanks and are not affected |

… (4 more sheets in the original file: Day clock, Containment, Equipment list, Assumptions)

## CST\_B4\_Drawings.pdf

[Open the file](output/CST_B4_Drawings.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
WASTE TREATMENT, ROOM 118: PROCESS FLOW DIAGRAM
Flows are Phase 2 averages (75 + 45 racks/day, 20 line hours). Numbers in circles refer to the stream table.
ZONE 1: cyanide, its own walled area
S-1
Cd-cyanide rinse
S-2
Chromate rinse
S-4
Cleaner, pickle
S-3
Zinc-nickel rinse
Hypochlorite, caustic,
acid (locked),
bisulfite
Acid, bisulfite
B-2 chromate bath,
300 gal per dump
50% caustic, polymer
Acid
backwash supply
Backwash and press water return to T-401 (no amines in either)
Acid, ferrous sulfate, lime
Polymer
Zinc-nickel water joins only after cadmium is out
Press water returns to T-301
12.8 / 17.8 gpm
To Fairpark
Avenue sewer
RO reject 5.0 gpm (line open)
Cooling blowdown 1.67 gpm
SP-CN: cyanide
sample point
By truck, licensed facility,
250 gal about every 33
production days
Scrubbers: FS-1 vents Zone 1. FS-2 vents T-201, T-301 and T-701.
The two ducts are never joined.
No.
Stream (Phase 2 average)
gal/day
Strength, mg/L unless noted
1
S-1 Cd-cyanide rinse
2,993
CN 85, Cd 45
2
S-2 chromate rinse
4,198
Cr(VI) 70, Cd 3.0
3
S-3 zinc-nickel rinse
2,993
Ni 10.6, Zn 48
4
S-4 cleaner and pickle rinse
8,403
Fe 60, Zn 8.1
5
B-2 spent chromate (average)
21
Cr(VI) 9,500
6
B-4 spent pickle
66
Fe 62,000
7
B-5 spent cleaner
37
O&G 4,600
8
S-1 treated
3,010
CN amen. <0.02, CN total 5.0
9
S-2 treated
4,223
Cr(VI) <0.02
No.
Stream (Phase 2 average)
gal/day
Strength, mg/L unless noted
10
T-401 to LC-20, incl. recycle
9,583
pH swings evened out
11
LC-20 overflow to filter
16,822
Cd 0.06 dissolved
12
Main train to T-501
15,788
Cd 0.06 or less
13
B-3 zinc-nickel purge
7
Ni 1,350, Zn 8,600
14
S-3 treated to T-501
3,001
Ni 2.1, Zn 1.3
15
Filter cake, both presses
355 lb/day wet
16
Treated water at SP-A
18,789
Cd 0.054, Cr 1.2, Ni 0.38, Zn 1.2
17
RO reject + cooling blowdown
8,400
untreated city water salts
18
B-1 cyanide strip, hauled
8
CN 42,000
LB-1
lift
LB-2
lift
LB-4
lift
LB-3
lift
T-101A/B
3,780 gal each, batch
1: pH 10.5+, 2: pH 8.5
T-201A/B
4,950 gal each, batch
pH 2.5, Cr(VI) to Cr(III)
T-401
4,950 gal
Equalization
T-701
B-4 pickle
T-702
B-5 cleaner
LC-20
pH 10.2, polymer,
settle. 20 gpm rated
T-402
filter feed
MF-1
multimedia
T-403
pH 8.5
BR-2
bag
IX-1
Cd resin
T-501
4,950 gal
treated water
T-601
thickener
FP-1
press, 5 cu ft
FILTER CAKE
F006, by truck
supersacks
T-301A/B
3,780 gal each, batch
pH 2.8, iron, then pH 9.5
T-703
B-3 purge
LC-10
settle, 10 gpm rated
runs at 2.5 gpm
PB-3
pump box
BR-1
bag filter
FP-2
press, 2 cu ft
SP-A
sewer sample point
MH-4
20 gpm max
B-1 STRIP TOTE
Zone 1, spill pallet
1
2
4
3
5
6
7
8
9
10
11
12
15
13
14
16
17
18
CARTHAGE SURFACE TECHNOLOGIES, INC.
Building 4, 7110 Fairpark Avenue, Cincinnati, Ohio 45216
PROCESS FLOW DIAGRAM
Basis of design, for sewer permit application
Not for construction
Engineer / seal:
March 27, 2026
Rev A
Sheet D-1 of 2
No scale

--- page 2 of 2 ---
EQUIPMENT LAYOUT, ROOM 118
118A
3-0
118B roll-up, 10-0 W x 12-0 H
S-1
Cd-cyanide
S-2
chromate
S-3
zinc-nickel
S-4
cleaner, pickle
Treated water stub, 2 in., to line ahead of MH-4
FIRE LANE, KEEP CLEAR
AISLE
4-6
AISLE AND TOTE ROUTE, 4-2 MIN
FP-1: 3-0 clear
FP-2: 3-0 clear
MCC
3-6 clear
CP-1
3-6 clear
ZONE 1: CYANIDE
wall 2-6 high
56-0 inside
12-0
4-6
39-6
40-0 inside
16-0
24-0
0
5
10
15
20
ft
N
HEIGHT AND DOOR CHECK
Item
Size (ft-in)
Through 118B
Under 15-0 joists
FT-5500 tanks
9-6 dia x 11-8
upright, 4 in. spare
3-4 above: no top mixer
FT-4200 tanks
8-6 dia x 11-0
upright
4-0 to pull mixer shaft
LC-20
6-0 W x 11-6 H
6 in. spare
3-6 above
LC-10
5-0 W x 10-6 H
passes
4-6 above
T-601 (CB-2000)
7-0 dia x 10-10
passes
4-2 above
FS-1, FS-2
4-0 dia x 12-0
lying down
3-0 above
Not used because they do not fit: LC-40 (12-9 high), CB-5500 (15-4 high),
FT-6500 and larger (10-0 dia and up).
CONTAINMENT
Area
Largest tank, gal
Needed, gal
Held, gal
Zone 1, cyanide
4,200
4,620
5,505
Zone 2, other tanks
5,500
6,050
7,749
General floor, 6 in. curb
2,000
2,200
2,460
Needed = 110% of largest tank. Held leaves out the space taken by every
other tank and skid in the area.
TAGS
LB-1 to 4
rinse lift boxes
T-101A/B
cyanide batch tanks
T-201A/B
chromate batch tanks
T-301A/B
zinc-nickel batch tanks
T-401
cleaner rinse equalization
T-402
filter feed
T-403
pH trim, backwash supply
T-501
treated water
T-601
sludge thickener
T-701
spent pickle, B-4
T-702
spent cleaner, B-5
T-703
zinc-nickel purge, B-3
LC-20, LC-10
clarifiers
MF-1
multimedia filter
BR-1, BR-2
bag filters
IX-1
cadmium resin
FP-1, FP-2
filter presses
PB-3
pump box
AV-1 to 3
valve and pump skids
TC-1, TC-2
bleach, caustic totes
DC-1, DC-2
acid, bisulfite drums
PM-1
polymer make-down
FS-1, FS-2
scrubbers
CP-1, SMP-1
control panel, sampler
NOTES
1. Base plan: drawing A-118 rev 2. Column is inside Zone 2 between tanks.
2. Trench is filled with concrete inside Zones 1 and 2 (dotted) so the zones
    cannot drain to each other. SP-1 serves Zone 2 only. SP-2 is new.
3. Set the big tanks first, then pour the zone walls, then set the skids.
4. Rinse stubs are at +7-0. Tanks fill to about +9-4, so each stub has a lift box.
5. Level grout under the 8-6 tanks may take up to 1 in. Put mixers between joists.
6. Everything shown is sized for Phase 2 (2028). Nothing is left to add. FP-3 is
    space held in case the District does not accept the amenable cyanide limit.
7. Tote moves and cake pulls share the north aisle and are not done together.
8. ST-1 to ST-3 are steps over the walls. 3-0 is kept clear beside each.
9. SS/EW-2 is new, at the caustic. SS/EW-1 is as built.
LB-1
T-101A
FT-4200
8-6 dia
T-101B
FT-4200
8-6 dia
AV-1
TC-1
bleach
5-6 sq
B-1 tote
cyanide
strip
FS-1
4-0 dia
FP-3 reserved
SP-2
T-703
3-6 dia
LB-2
LB-3
LB-4
T-301A
FT-4200
8-6 dia
T-301B
FT-4200
8-6 dia
T-201A
FT-5500
9-6 dia
T-201B
FT-5500
9-6 dia
T-401
FT-5500
9-6 dia
T-501
FT-5500
9-6 dia
AV-3
AV-2
P-401
P-501
T-701
FT-1000
5-4 dia
T-702
FT-1000
5-4 dia
SP-1
LC-20
13-6 x 6-0 x 11-6 high
LC-10
11-0 x 5-0 x 10-6 high
T-601
CB-2000
7-0 dia
BR-1
3-0 x 2-0
PM-1
polymer
SMP-1
T-402
3-6 dia
PB-3
T-403
4-0 dia
DC-1
acid
MF-1
MF-2
3-0
x 6-0
BR-2
IX-1
IX-2
3-0
x 6-0
FP-2
PR-2, 6-0 x 2-6
FP-1
PR-5, 8-6 x 3-0
TC-2
50% caustic
5-6 sq
DC-2
bisulfite
SS/
EW-2
CP-1
FS-2
4-0 dia
MCC-4B
SS/
EW-1
ST-1
ST-2
ST-3
SP-3: open trench
in aisle, deepened
ZONE 2
wall 2-6 high
column
CARTHAGE SURFACE TECHNOLOGIES, INC.
Building 4, 7110 Fairpark Avenue, Cincinnati, Ohio 45216
EQUIPMENT LAYOUT, ROOM 118
Basis of design, for sewer permit application
Not for construction
Engineer / seal:
March 27, 2026
Rev A
Sheet D-2 of 2
3/16 in. = 1 ft-0
```
