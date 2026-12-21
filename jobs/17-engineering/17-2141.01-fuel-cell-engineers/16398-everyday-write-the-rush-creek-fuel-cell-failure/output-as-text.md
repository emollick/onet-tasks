# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FFR-2026-19\_NE-147\_Rush\_Creek.docx

[Open the file](output/FFR-2026-19_NE-147_Rush_Creek.docx) · Word document, 422 KB

| **Title**                     | NE-147 Rush Creek: fuel cell stack failure and site outage, 17 November 2026                           |
|-------------------------------|--------------------------------------------------------------------------------------------------------|
| **Report no.**                | FFR-2026-19                                                                                            |
| **Site and ticket**           | NE-147 Rush Creek, Morrill County. Ticket INC-60482                                                    |
| **Equipment and serial nos.** | Corriden CTX-5 backup fuel cell, S/N CTX5-24-0318. Failed stack 80K-11762, replacement stack 80K-13409 |
| **Date of failure**           | 17 November 2026. Fuel cell shut down 07:02, site off air 11:19 to 14:52                               |
| **Prepared by / date**        | B. West, Fuel Cell Engineer / 11 December 2026                                                         |
| **Reviewed by / date**        | A. Jackson, Manager, Network Power Engineering                                                         |
| **Approved by / date**        | R. Bowman, Vice President, Network Operations                                                          |

#### 1. Summary

**What failed.** In the ice storm of 16 to 17 November the backup fuel cell at NE-147 ran for 14.6 hours, then shut down on low voltage with hydrogen still in the cylinders. Batteries carried the site for another 4 h 17 min. All three sectors and the microwave backhaul were then off air for 3 h 33 min, from 11:19 to 14:52 on 17 November (S1, S2).

**Cause.** Ammonia from new cattle pens 0.16 mile upwind. A fuel cell breathes outdoor air. The filter on this one stops dust but not ammonia. It was the right filter when we surveyed the site in January 2024, when the nearest feedlot was 2.3 miles away. The pens were stocked on 14 September 2026 and we had not surveyed again (S2, S6).

**How sure we are.** We are confident that contaminated intake air caused the failure and that ammonia is the contaminant. It is not fully proved: nobody measured ammonia during the two long runs that did the damage. Section 6 lists what is open.

**The Board is asked to approve:**

1.  Chemical filters at seven sites: NE-147, then NE-126, 133, 152, 118, 139 and 155. Cost for the first 12 months is **\$6,273**, parts and labor (Section 7).

2.  No warranty claim, because the maker excludes damage from contaminated air. The old stack is kept as an emergency spare for clean-air sites only.

3.  A tighter weekly-test limit and a call-out on the first low-voltage alarm. Under today’s limit the damaged stack passed three weekly tests before it failed (S1).

**NE-147 today.** The new stack is still on the dust filter. Its weekly test, next due on Wednesday 16 December, is held until the chemical filter is in. The filters are due on 14 December and one is to be fitted by the 16th (S7).

#### 2. What happened

| **When**             | **What**                                                                                                                                                                    | **Source** |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 22 Jan 2024          | Siting survey. Nearest feedlot 2.3 miles. Dust filter (4410-P) chosen.                                                                                                      | S2         |
| 14 Mar 2024          | Unit commissioned with stack 80K-11762.                                                                                                                                     | S1         |
| 26 Aug 2026          | Last maintenance visit. Pens under construction. The form has no line for neighbors, so this was not recorded.                                                              | S2         |
| 14 Sep 2026          | First cattle arrive. About 4,000 head by 19 November.                                                                                                                       | S2         |
| 30 Sep 2026          | **First sign.** Weekly test voltage is 0.2 V below its 30-month trend. It had never been that far off before.                                                               | S1         |
| 20–21 Oct 2026       | Planned utility outage, 31.2 h on fuel cell. Corrected voltage falls from 56.4 V to 51.3 V. The site stays up and no alarm is raised.                                       | S1         |
| 28 Oct, 4 and 11 Nov | Weekly tests read 51.9, 52.0 and 52.2 V corrected. All three are logged PASS.                                                                                               | S1         |
| 16 Nov, 16:25        | Storm outage. Fuel cell takes the load, already at 52.0 V corrected.                                                                                                        | S1         |
| 16 Nov, 20:35        | Low-voltage warning W-20. Logged to the watch list. W-20 is not a call-out alarm.                                                                                           | S1         |
| 17 Nov, 07:02        | Fuel cell shuts down on E-21, stack below 46.0 V. Three restarts fail and it locks out at 07:41. Batteries carry the load. Technician called 07:09, highway closed for ice. | S1         |
| 17 Nov, 11:19        | Batteries reach their cut-off. **Site off air.**                                                                                                                            | S1         |
| 17 Nov, 14:46        | Utility power returns. **Site back on air 14:52.**                                                                                                                          | S1         |
| 19 Nov, 15:05        | New stack 80K-13409 in, unit back in automatic. NE-147 had no fuel cell backup from 07:02 on 17 November until then.                                                        | S1, S2     |

#### 3. Site and equipment

The CTX-5 makes up to 5 kW from hydrogen and the oxygen in outdoor air. The stack is the part that does it: 80 cells in series, fed by a blower through an intake filter (S6). NE-147 draws about 3.1 kW. Two 8-packs of hydrogen and two battery strings stand behind it (S1).

**Two filters fit the same housing.** The **dust filter**, part 4410-P, removes particles only. The **chemical filter**, part 4410-C, also removes ammonia and acid gases. The maker requires 4410-C within 1.0 mile of livestock pens or runoff ponds, 0.5 mile of ammonia storage or a wastewater lagoon, and 0.1 mile of steady diesel exhaust. It allows 0.1 ppm of ammonia at the stack (S6, Tables 3-1 and 3-2).

**Two voltages appear in this report.** Stack voltage depends on load, so PowerWatch also corrects each reading to 65 A. That corrected figure is **V65**, and all trends here use it. The unit trips on actual voltage. At the shutdown the stack read 46.0 V actual at 78.4 A, which is 47.5 V as V65. Same moment, two ways of stating it (S1). The maker says to replace a stack below 53.0 V at 65 A (S6, 7.3).

#### 4. Evidence

**PowerWatch log**

(picture: Two plots of corrected stack voltage. Left: slow decline of 0.28 V per year from March 2024, then a sudden fall after cattle arrived on 14 September 2026. Right: September to November 2026, showing two long runs in which voltage fell from 56.4 to 51.3 V and from 52.0 to 47.5 V.)

**Figure 1.** V65 of the old stack (S1). (a) Every weekly test since commissioning, with the trend fitted to the 130 tests before the cattle came. (b) The last weeks, with the two long runs in red.

For 30 months the stack lost 0.28 V a year, inside the maker’s 0.2 to 0.4 V (S1, S6). The trend broke within about two weeks of the cattle arriving. Then 5.1 V went in the 31.2 h October run and 4.5 V in the 14.6 h November run, about twice as fast (S1).

(picture: Left: line plot of voltage against hours for NE-147 in October and November, both falling steadily, and NE-112 flat near 57 V. Right: bar chart of voltage lost at nine sites in the November storm. NE-147 lost 4.5 V, NE-126 0.5 V, the other seven 0.1 V or less.)

**Figure 2.** (a) V65 in both long runs at NE-147, and at NE-112 in the November storm, from minute 30 (S1). (b) V65 lost in that storm at all nine sites on fuel cell (S7). Orange is a chemical filter beside a feedlot. Red is a dust filter within 0.25 mile of one.

In the storm, seven of the nine sites lost 0.1 V or less. One of them, NE-108, is 0.3 mile from a feedlot, has the chemical filter, and ran 12.4 h. The two that lost more, NE-147 and NE-126, have the dust filter and are the two nearest a feedlot (S7).

At NE-147 all eight cell groups fell together, by 0.73 to 0.80 V each in October and 0.62 to 0.67 V in November. Load held at 3.0 to 3.2 kW and coolant at 63 to 65 °C once warm. The shutdown left 1,400 psig of hydrogen, enough for about 20 more hours at the rate it was being used. Utility power was back less than 8 hours later (S1).

**Air and water at the site**

The technician noted a strong ammonia smell at the gate on 19 November. Detector tubes (±15 %) read **2.5 ppm** at the fuel cell intake that day and **1.8 ppm** on 1 December, 25 and 18 times the 0.1 ppm limit. At the pen fence the tube went over its 3 ppm range. Upwind of the pens it read under 0.25 ppm. Wind was from the north to northwest, the direction of the pens, in both long runs (S2, S6).

| **Water drained from the fuel cell (S4)** | **NE-147, 19 Nov** | **NE-112, 20 Nov (clean site)** | **Field blank** |
|-------------------------------------------|--------------------|---------------------------------|-----------------|
| Ammonium (dissolved ammonia), mg/L        | 11.4               | 0.08                            | \<0.05          |
| Bicarbonate alkalinity, mg/L              | 37                 | \<2                             | \<2             |
| pH                                        | 7.8                | 5.7                             | 5.6             |
| Sulfate / fluoride, mg/L                  | 0.16 / 0.06        | 0.14 / 0.05                     | \<0.05 / \<0.02 |
| Platinum, µg/L                            | \<0.5              | \<0.5                           | \<0.5           |

**Old stack on the bench**

At 65 A the stack gave 57.6 V new, 48.9 V as received and 54.6 V after 48 h on clean air. It had lost 8.7 V, got back 5.7 V with no change except clean air and time, and is still 3.0 V down. Resistance went from 32.1 mΩ new to 52.4 mΩ, then back to 36.1 mΩ. On site air on 19 November the same stack was still falling after 12 minutes (S2). On clean air it rose slowly and smoothly. Adding moisture to the air for an hour made no jump. All leak checks passed before and after (S3).

(picture: Left: voltage against current for the stack at the factory, as received and after 48 hours on clean air. Right: over 48 hours at 65 A voltage climbs from 48.9 to 54.6 V and resistance falls from 52.4 to 36.1 milliohms.)

**Figure 3.** Old stack 80K-11762 at the Power Shop, 23 to 25 November, on scrubbed air with ammonia below 0.05 ppm (S3).

#### 5. Cause

**Root cause: ammonia in the intake air, from the new pens, passed through a filter that does not stop it.** Five lines of evidence agree:

- **Timing.** Thirty steady months, then decline within about two weeks of the cattle arriving (S1, S2).

- **Place.** Ammonia was far over the limit at our intake and higher still at the pens, and not detected upwind of them (S2).

- **It got in.** The fuel cell’s water held over 140 times the ammonium of the clean site’s. Bicarbonate balances it, not sulfate, chloride or nitrate. That points to ammonia gas, not dust or fertilizer salt (S4).

- **It behaves like ammonia.** Ammonia takes the place of the acid the cells need, so resistance rises and voltage falls in every cell. Clean air slowly flushes much of it out. The log and the bench show each of these (S1, S3).

- **Comparison.** In the same storm, sites with clean air or the chemical filter held their voltage (S7).

**Contributing causes, all within our control.** (1) The maker asks for a new survey when nearby land use changes and at least every 24 months (S6). Ours fell due on 22 January 2026 and was not done (S2). (2) The maintenance form has nowhere to record a new neighbor (S2). (3) The weekly test passes anything at or above 50.0 V actual, so a stack already below the maker’s replacement limit passed three times (S1). (4) W-20 came 10 h 27 min before the shutdown and called nobody out (S1).

**Other causes considered**

| **Possible cause**                     | **Evidence**                                                                                                                                                                                                                                                                                              | **Finding**                                       |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| **Bad hydrogen**                       | All three lots within specification; ammonia \<0.02 ppm, sulfur \<0.001 ppm, CO \<0.05 ppm (S5). The November lot also fed NE-112 for 17.6 h with no loss (S1, S5). Fresh packs on 26 October did not bring the voltage back (S1). The October lot went to no other site, so it rests on its certificate. | Ruled out for November, very unlikely for October |
| **Hydrogen ran out**                   | 1,400 psig left; the unit stops at 150 psig (S1, S6). Regulator normal at 6.2 psig (S2).                                                                                                                                                                                                                  | Ruled out                                         |
| **Ice, blocked filter or weak blower** | Filter drop 1.6 in. of water, limit 6.0. Blower 198 slpm on a 200 slpm command (S2). Logged air flow matched load within 3 % in both runs. October was clear with intake air at 2 to 16 °C, and the voltage fell just the same (S1, S2).                                                                  | Ruled out                                         |
| **Overheating, coolant**               | 63 to 65 °C once warm, stop is at 72 °C (S1, S6). Coolant conductivity 1.8 µS/cm, limit 5 (S2).                                                                                                                                                                                                           | Ruled out                                         |
| **Cells dried out**                    | Extra moisture for an hour on the bench changed nothing; recovery took many hours, not minutes (S3).                                                                                                                                                                                                      | Ruled out                                         |
| **Cracked or leaking cells**           | Internal leak 14 sccm, limit 80 (S3). Fluoride and platinum in the water no different from NE-112 (S4).                                                                                                                                                                                                   | Ruled out                                         |
| **One bad cell group**                 | All eight groups fell together. Worst was 0.10 V below the mean; the trip is 0.60 V (S1, S6).                                                                                                                                                                                                             | Ruled out                                         |
| **Normal aging**                       | 0.28 V a year, against 5.1 V in 31.2 h (S1).                                                                                                                                                                                                                                                              | Ruled out                                         |
| **Converter or site load**             | Converter output 54.0 V at 94 % efficiency (S2). Load steady at 3.0 to 3.2 kW (S1).                                                                                                                                                                                                                       | Ruled out                                         |

#### 6. Confidence and open points

| **Not proved**                                           | **What we have instead**                                                                                                                                                                                                                        | **What settles it**                                                                                               |
|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Ammonia level during the October and November runs**   | Nobody measured it. The readings are from 19 November and 1 December. As a cross-check, 2.5 ppm of intake ammonia, if all caught in the water the cells make, gives about 12 mg/L of ammonium. The lab found 11.4 (calculated from S1, S2, S4). | It cannot be measured now. The water sample and V65 after the filter change will test the cause (actions 12, 13). |
| **That ammonia acted alone**                             | Feedlots also give off hydrogen sulfide, limit 0.02 ppm with sulfur dioxide (S6). We did not test for it. Water sulfate was normal (S4). The chemical filter treats both (S6).                                                                  | Hydrogen sulfide reading at the intake (actions 11, 12)                                                           |
| **How much of the loss is permanent**                    | 3.0 V had not come back at 48 h. About 0.7 V of that is the normal aging seen before the pens, leaving about 2.3 V (S1, S3). Voltage was still creeping up, 0.1 V in the last 8 h (S3).                                                         | Spot check at 65 A before the stack is ever reused (action 10)                                                    |
| **That 4410-C is enough at 0.16 mile**                   | It worked at NE-108, 0.3 mile from a feedlot (S7). Our tubes start at 0.25 ppm, so they cannot show that air meets the 0.1 ppm limit (S2, S6).                                                                                                  | Low-range reading after the filter at NE-147 (actions 11, 12)                                                     |
| **That NE-126 and NE-133 are losing voltage to ammonia** | Source distance, dust filter and fast voltage loss all fit (S7). No air reading has been taken at either.                                                                                                                                       | Tube reading at each filter visit (actions 3, 5)                                                                  |

#### 7. Exposure at other sites

We checked all 42 sites against the maker’s distances, using J. Banks’s distances re-measured on 4 December (S6, S7). **Six other sites have a source inside the limit and only a dust filter.** Of the rest, five already have the chemical filter and 30 have no listed source inside the limit.

**Order.** NE-126 and NE-133 come first because they are already losing voltage two to three times as fast as the rest. The 39 other sites run at 0.22 to 0.32 V a year. NE-126 is also only 1.3 V above the replacement limit, so the one new stack in stock (S7) should be held for it. The last four show no unusual loss yet and go nearest source first.

**One gap in the site list.** It shows only the nearest source at each site. At NE-102, 111, 113, 119, 130 and 150 that is a grain elevator, ammonia tank, truck stop or rail yard less than a mile away, so a feedlot a little farther out but still inside 1.0 mile would not appear. Action 8 checks this. Any site it finds adds \$697.

| **No.** | **Site**                   | **Source and distance, miles**    | **V65 when new → 9 Dec (V lost per year)** | **Filter changes** | **Cost (USD)** | **Fit by**                  |
|---------|----------------------------|-----------------------------------|--------------------------------------------|--------------------|----------------|-----------------------------|
| –       | NE-147 Rush Creek          | Feedlot 0.16 (limit 1.0)          | New stack, now 57.2                        | 2                  | 1,394          | 16 Dec 2026 and 16 Jun 2027 |
| 1       | NE-126 Bridgeport West     | Feedlot 0.22 (limit 1.0)          | 57.3 → 54.3 (0.86)                         | 2                  | 1,394          | 18 Dec 2026 and 18 Jun 2027 |
| 2       | NE-133 Letan               | Ammonia storage 0.4 (limit 0.5)   | 57.7 → 55.6 (0.63)                         | 1                  | 697            | 8 Jan 2027                  |
| 3       | NE-152 Gering East         | Wastewater lagoon 0.3 (limit 0.5) | 57.6 → 56.8 (0.32)                         | 1                  | 697            | 12 Jan 2027                 |
| 4       | NE-118 Big Springs         | Feedlot 0.6 (limit 1.0)           | 57.3 → 56.4 (0.25)                         | 1                  | 697            | 14 Jan 2027                 |
| 5       | NE-139 Rushville           | Runoff pond 0.8 (limit 1.0)       | 57.5 → 56.7 (0.25)                         | 1                  | 697            | 19 Jan 2027                 |
| 6       | NE-155 Paxton Road         | Feedlot 0.9 (limit 1.0)           | 57.4 → 56.8 (0.27)                         | 1                  | 697            | 21 Jan 2027                 |
|         | **Total, first 12 months** |                                   |                                            | **9**              | **6,273**      |                             |

Sources: S6, S7. V lost per year is our calculation. The second date is the six-month change.

**Cost.** Each change is \$412 for the filter and \$285 for labor and mileage, \$697 in all (S7). Within 0.25 mile the filter is changed every 6 months, elsewhere every 12 months (S6). That gives NE-147 and NE-126 two each in the first 12 months and the other five one each: nine filters at \$3,708 plus nine visits at \$2,565, **\$6,273**. The maker’s 250-hour limit does not shorten this; no stack on the list has passed 178 h in its whole life (S7). Two of the nine filters, \$824, are already on PO 88213. The same nine changes recur each year. For scale, one new stack fitted is \$10,610 (S7).

#### 8. Actions

**NE-147 until the chemical filter is in.** Every weekly test pulls in air that was at 1.8 to 2.5 ppm of ammonia when measured. The new stack has had 2.5 h of it (S1, S2). Its readings, 57.5, 57.4, 57.5 and 57.2 V, are too few and too close to show damage or rule it out (S1). So we hold the weekly test but leave the unit in automatic. If power fails first, it will still carry the site: at the October rate a stack at 57.2 V takes about a day to reach 53.0 V. If the filters arrive late, the hold stays until one is fitted. NE-126 gets the same hold for its one test before 18 December. The other five keep testing, because that is how we would see damage.

**Old stack 80K-11762.** It held 54.6 V, so it meets the maker’s 53.0 V limit for return to service (S3, S6). It must not go back to NE-147 or to any site with a source inside the limit, because repeated exposure reduces how much voltage comes back (S6, 7.6). At full rated current it gives only 48.9 V, below the 50.0 V warning level (S3, S6). We keep it as a second, emergency spare for clean-air sites with loads no higher than NE-147’s.

**Warranty: no claim.** The stack is inside the term of 5 years or 5,000 h, at 32 months and 153 h (S1, S6). But the maker excludes loss from air outside its limits, and from a filter that does not suit the site (S6, 9.2). Both apply. The same exclusion covers air damage to the new stack and to the stacks at the other six sites for as long as they run on the dust filter.

| **No.** | **Action**                                                                                                                                                       | **Site(s)**                     | **Owner**   | **Cost (USD)** | **Due**     |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|-------------|----------------|-------------|
| 1       | Hold the Wednesday test until the chemical filter is in. Leave both units in automatic.                                                                          | NE-147, NE-126                  | A. Edwards  | 0              | 15 Dec 2026 |
| 2       | Fit the first 4410-C from PO 88213, set parameter P‑31 to 2, restart the weekly test.                                                                            | NE-147                          | L. Clark    | 697            | 16 Dec 2026 |
| 3       | Fit the second 4410-C from PO 88213, set P‑31 to 2, restart the test. Take a tube reading at the intake.                                                         | NE-126                          | L. Clark    | 697            | 18 Dec 2026 |
| 4       | Order seven 4410-C: five to arrive by 5 January, two by 1 June. Cost is in actions 5 and 6.                                                                      | Stock                           | A. Cooper   | 0              | 18 Dec 2026 |
| 5       | Fit 4410-C in this order by the Section 7 dates. Set P‑31 to 2 and take a tube reading at each.                                                                  | NE-133, 152, 118, 139, 155      | L. Clark    | 3,485          | 21 Jan 2027 |
| 6       | Six-month filter change: NE-147 by 16 June, NE-126 by 18 June.                                                                                                   | NE-147, NE-126                  | L. Clark    | 1,394          | 18 Jun 2027 |
| 7       | Change the weekly test: fail below 53.0 V as V65, and open a ticket on a fall of 1.0 V in four weeks. Make W-20 a call-out alarm.                                | All 42                          | A. Edwards  | 0              | 8 Jan 2027  |
| 8       | Check for a second source inside its own limit. Report any site found to A. Jackson.                                                                             | NE-102, 111, 113, 119, 130, 150 | J. Banks    | 0              | 8 Jan 2027  |
| 9       | Add “new neighbors or land use” to the maintenance form. File the 4 December distances as each site’s survey and set the next for no later than 4 December 2028. | All 42                          | J. Banks    | 0              | 15 Jan 2027 |
| 10      | Retag the old stack from HOLD to “Emergency spare, clean-air sites only. Check at 65 A before use.”                                                              | Power Shop                      | P. Friedman | 0              | 18 Dec 2026 |
| 11      | Get a price for ammonia readings below 0.1 ppm, hydrogen sulfide readings below 0.02 ppm, and one repeat water test.                                             | NE-147                          | A. Cooper   | 0              | 8 Jan 2027  |
| 12      | Take those readings and the water sample with the chemical filter in place.                                                                                      | NE-147                          | L. Clark    | See note       | 29 Jan 2027 |
| 13      | Report V65 before and after the change at all seven sites, with the new readings, to A. Jackson.                                                                 | Seven sites                     | B. West     | 0              | 26 Feb 2027 |
|         | **Total, equal to the filter cost in Section 7**                                                                                                                 |                                 |             | **6,273**      |             |

**Note.** Action 12 is the only one without a price, because no rate for it is on the parts list (S7). It is not in the total and goes to A. Jackson for approval. The new limits in action 7 would have opened a ticket on 28 October, 20 days before the outage, and would have raised no false alarm in the 30 months before (S1). On the 9 December readings, no site falls below 53.0 V (S7). The six ammonia tubes in stock cover one reading at each of the six other sites (S7). Action 4 allows the supplier’s 10 working days from 18 December, not counting 25 December and 1 January (S7).

#### 9. Source records

| **Tag** | **Record**                                                 | **File**                                    | **Date**                      |
|---------|------------------------------------------------------------|---------------------------------------------|-------------------------------|
| S1      | PowerWatch site export, NE-147 (includes NE-112 storm log) | NE147_PowerWatch_export.xlsx                | 10 Dec 2026                   |
| S2      | Field service report FSR-26-1142, L. Clark                 | FSR-26-1142_NE-147_field_service_report.pdf | 2 Dec 2026                    |
| S3      | Bench test PS-26-0871, stack 80K-11762, P. Friedman        | PS-26-0871_stack_80K-11762_bench_test.xlsx  | 23–25 Nov 2026                |
| S4      | Platte Analytical certificate PAL-2611-0457                | PAL-2611-0457_condensate_analysis.pdf       | 2 Dec 2026                    |
| S5      | Hydrogen certificate, PO 87940, Wildcat Hills Gas          | Hydrogen_certificates_Oct-Nov_2026.pdf      | 7 Dec 2026                    |
| S6      | Corriden CTX-5 manual 900-0418 Rev F, extract              | Corriden_CTX-5_manual_extract_900-0418.pdf  | Mar 2025                      |
| S7      | Site list (J. Banks) and parts and rates (A. Cooper)       | Fuel_cell_site_list_2026-12.xlsx            | 4 Dec 2026, prices 8 Dec 2026 |

#### Distribution

| **Name**          | **Role**                                                            |
|-------------------|---------------------------------------------------------------------|
| Richard Bowman    | Vice President, Network Operations. Chairs the Network Review Board |
| Agnieszka Jackson | Manager, Network Power Engineering                                  |
| Bruce West        | Fuel Cell Engineer                                                  |
| Amanda Edwards    | Manager, Network Operations Center. Owns PowerWatch alarms          |
| Luis Clark        | Field Power Technician. Owns PM visits and field filter changes     |
| Paul Friedman     | Power Shop Lead                                                     |
| John Banks        | Site Records. Owns siting surveys and the PM form                   |
| Alice Cooper      | Supply Chain                                                        |
