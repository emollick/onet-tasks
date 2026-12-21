# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRS-26-07\_Rev\_A\_BV-8.docx

[Open the file](output/PRS-26-07_Rev_A_BV-8.docx) · Word document, 56 KB

#### Performance Requirements Specification

| Product                   | BV-8 Battery Portable Ventilator   |
|---------------------------|------------------------------------|
| Project no.               | 26-07                              |
| Document no. and revision | PRS-26-07, Revision A              |
| Date                      | July 20, 2026                      |
| Author                    | Christian Jensen, Project Engineer |

##### Revisions

| **Rev.** | **Date**      | **Description**                                       | **By**    |
|----------|---------------|-------------------------------------------------------|-----------|
| A        | July 20, 2026 | First issue, for design input review on July 24, 2026 | C. Jensen |

##### Approval at design input review

| **Function**           | **Name**                                 | **Signature** | **Date** |
|------------------------|------------------------------------------|---------------|----------|
| Engineering            | Jeanette Santos, Director of Engineering |               |          |
| Sales                  | Russell Hoffman, Sales Manager           |               |          |
| Operations             | Gloria Morris, Operations Manager        |               |          |
| Quality and Compliance | Mary Simpson, Quality and Compliance     |               |          |

#### 1. Scope and intended use

The BV-8 is a battery-powered portable ventilator for 8 in. duct. It stands at street level and blows fresh air through the duct into a manhole, vault, valve chamber or similar underground structure, before entry and for as long as people are below. It carries its own battery, and it also runs on and charges from a 120-volt receptacle or a small generator. If that supply fails, the air goes on.

It is used by electric utility and telephone construction crews, carried to the work in a truck or van, set up by one person and watched by the attendant. It works outdoors in all seasons, day and night, on the roadway or shoulder.

The design structure is 1,050 cu ft and the design occupied time is 150 minutes. Each covers at least 95 percent of the cases in the 2025–26 entry survey (A-01, A-02). Larger jobs stay with the GV-12.

The BV-8 is for ordinary locations only. It is not for exhausting air from a structure, and it is not for flammable atmospheres. A hazardous-location model would be a separate project. A 12-volt vehicle charger and a run log read by telephone are not part of this release.

The duty to ventilate a confined space rests on the employer under 29 CFR 1910.146, 1910.268(o) and 1910.269(e), and the user's noise exposure is governed by 29 CFR 1910.95. These are given as context. They do not set blower performance, and no requirement below rests on them.

#### 2. Reference documents

| **Reference**             | **Title**                                                                                     | **Date or revision**                 |
|---------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------|
| Project 26-07 minutes     | Minutes of kickoff meeting, BV-8 Battery Portable Ventilator                                  | July 8, 2026; approved July 10, 2026 |
| DBPL letter SFM-26-112    | Delaware Basin Power & Light, S. Anderson to R. Hoffman                                       | June 18, 2026                        |
| WT letter                 | Wissahickon Telecom, B. Richardson to R. Hoffman, “Battery ventilator for telephone manholes” | June 24, 2026                        |
| 26-07 field data          | Entry survey, June 2025 to May 2026, and EV-8 warranty claims, July 2023 to June 2026         | July 6, 2026                         |
| TR-0418                   | Pressure loss of 8 in. flexible duct and fittings                                             | April 22, 2026                       |
| QA-31                     | Standards register, portable ventilators                                                      | Reviewed June 15, 2026               |
| EP-07                     | Performance Requirements Specifications                                                       | Revision D, March 2, 2026            |
| EP-12                     | Aramingo rating plate and serial number practice                                              | In force July 20, 2026               |
| 29 CFR 1910.146           | Permit-required confined spaces (context only)                                                | In force July 20, 2026               |
| 29 CFR 1910.268(o)        | Telecommunications, underground lines (context only)                                          | In force July 20, 2026               |
| 29 CFR 1910.269(e)        | Electric power, enclosed spaces (context only)                                                | In force July 20, 2026               |
| 29 CFR 1910.95            | Occupational noise exposure (context only)                                                    | In force July 20, 2026               |
| 29 CFR 1910.212(a)(5)     | Machine guarding, exposure of blades                                                          | In force July 20, 2026               |
| 47 CFR Part 15, Subpart B | Unintentional radiators                                                                       | In force July 20, 2026               |
| 49 CFR 173.185            | Shipping of lithium batteries (cited in QA-31 with UN 38.3)                                   | In force July 20, 2026               |
| UL 507                    | Electric Fans                                                                                 | In force July 20, 2026               |
| UL 2595                   | General Requirements for Battery-Powered Appliances                                           | In force July 20, 2026               |
| UL 2054                   | Household and Commercial Batteries                                                            | In force July 20, 2026               |
| UL 1012                   | Power Units Other Than Class 2                                                                | In force July 20, 2026               |
| UN 38.3                   | Transport of lithium batteries, tests                                                         | In force July 20, 2026               |
| ANSI/AMCA 210 (ASHRAE 51) | Laboratory Methods of Testing Fans for Certified Aerodynamic Performance Rating               | In force July 20, 2026               |
| ISO 11201                 | Emission sound pressure levels at a work station                                              | In force July 20, 2026               |
| IEC 60529                 | Degrees of protection provided by enclosures (IP Code)                                        | In force July 20, 2026               |
| ANSI Z535.4               | Product Safety Signs and Labels                                                               | In force July 20, 2026               |
| ISTA 3A                   | Packaged-products for parcel delivery, 150 lb or less                                         | In force July 20, 2026               |

#### 3. Definitions and rated conditions

The four rated operating points come first. They are the points at which the fan is to be selected. The terms follow.

| **Operating point**       | **Requirement** | **Duct set** | **Delivered air, min. (cfm)** | **Equivalent static pressure at blower outlet (in. w.g.)** |
|---------------------------|-----------------|--------------|-------------------------------|------------------------------------------------------------|
| Purge, standard set       | AIR-01          | Standard     | 740                           | 1.02                                                       |
| Purge, long set           | AIR-02          | Long         | 620                           | 0.98                                                       |
| Ventilation, standard set | AIR-03          | Standard     | 350                           | 0.23                                                       |
| Ventilation, long set     | AIR-03          | Long         | 350                           | 0.31                                                       |

| **Term**                   | **Meaning**                                                                                                                                               |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Unit                       | The complete BV-8 with its battery fitted and everything that is stowed with it, the line cord included. Duct is excluded.                                |
| Delivered air              | Airflow leaving the discharge end of the duct, in cfm, corrected to standard air. Leakage of a clamped set is below 1 percent and is neglected (TR-0418). |
| Standard air               | Air at 0.075 lb/cu ft. All airflow and pressure figures in this specification are at standard air.                                                        |
| Standard duct set          | One 25 ft length of DF-0825, two 90° bends and one SV-08 saddle vent. Loss 1.852 (Q/1000)² in. w.g., Q in cfm.                                            |
| Long duct set              | Two 25 ft lengths of DF-0825, two 90° bends and one SV-08 saddle vent. Loss 2.527 (Q/1000)² in. w.g., Q in cfm.                                           |
| Equivalent static pressure | The static pressure needed at the blower outlet to deliver the stated air through the stated duct set.                                                    |
| Design structure           | A structure of 1,050 cu ft inside volume (A-01).                                                                                                          |
| Design occupied time       | 150 minutes, first person in to last person out, the purge not included (A-02).                                                                           |
| Design entry               | One purge of the design structure on the standard duct set, then one design occupied time.                                                                |
| Purge mode                 | The operating mode used before entry. It gives seven changes of air in the design structure.                                                              |
| Ventilation mode           | The operating mode used while the structure is occupied.                                                                                                  |
| Ventilation rate           | 350 cfm delivered, which is 20 changes of air an hour in the design structure (A-04).                                                                     |
| End of charge              | The moment at which the battery can no longer supply the ventilation rate on the duct set in use.                                                         |
| Aged battery               | A battery whose capacity has fallen to 80 percent of its rated capacity.                                                                                  |
| Operating range            | 0 °F to 110 °F ambient (A-08).                                                                                                                            |
| Line power                 | 120 V, 60 Hz, single phase, from a receptacle on a 15-amp circuit, a small generator or a truck inverter. The unit is tested from 108 V to 132 V (A-17).  |
| Upright                    | Standing on its feet in the working position.                                                                                                             |
| Winter gloves              | Insulated work gloves, size large (10) or bigger (A-17).                                                                                                  |
| “Meets” after a test       | The unit gives the threshold value again, measured by the method given for that requirement, without repair or adjustment.                                |

#### 4. Requirements

Verification codes: T test, A analysis, I inspection, D demonstration (EP-07, section 5). Sources: D is a decision in the minutes; DBPL and WT are the numbered items of the customers' letters; A is an entry in Appendix A; QA-31 is the standards register. A dash under Objective means that neither a customer nor the minutes asked for one.

##### 4.1 Air performance (AIR)

[TABLE]

##### 4.2 Power and run time (PWR)

| **No.** | **Requirement and conditions**                                                                                                                                                                                                                                                                                                          | **Threshold**                                                | **Objective**                  | **Verification**                                                                                        | **Source**                            |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|--------------------------------|---------------------------------------------------------------------------------------------------------|---------------------------------------|
| PWR-01  | One full charge shall run the unit through a complete design entry before the low-battery warning operates: purge on the standard duct set (AIR-01), then ventilation on either duct set (AIR-03). Applies with an aged battery, with unit and battery at 0 °F at the start and throughout. The warning period (CTL-01) is in addition. | At least 160 min: 10 min purge plus 150 min ventilation      | 480 min (8 h), same conditions | T. Timed run in a cold chamber, from full charge to warning, ventilation against the long-set pressure. | D2, D5, D9; DBPL 11; A‑02, A‑06, A‑08 |
| PWR-02  | The unit shall run on line power, and charge its battery from line power, from any of three sources: a 120 V, 15 A receptacle, a portable generator rated 1,800 W or less, or a truck inverter of the same rating.                                                                                                                      | Runs in both modes and charges on each source                | –                              | D. Operate and charge on each source.                                                                   | D6; DBPL 2; WT 7; A‑17                |
| PWR-03  | The total current drawn from line power shall be limited in every condition: starting, running in either mode, charging, or running and charging together. Applies from 108 V to 132 V.                                                                                                                                                 | 12 A max.                                                    | –                              | T. Rms current over any 1 s in each condition.                                                          | D6; A‑17                              |
| PWR-04  | With the blower off, the unit shall recharge its battery on line power from end of charge to full charge. Applies with a new battery at an ambient of 40 °F to 110 °F.                                                                                                                                                                  | 4 h max.                                                     | –                              | T. Timed recharge at 40 °F, 70 °F and 110 °F.                                                           | D6; WT 7; A‑17                        |
| PWR-05  | If line power fails while the unit is running, the unit shall carry on from its battery in the mode in use, with the ventilation rate restored, without any action by the attendant. Applies in both modes, on either duct set, at any battery charge above the low-battery warning level.                                              | 350 cfm min. within 5 s of power failure                     | –                              | T. Cut the supply in each mode. Time to 350 cfm.                                                        | DBPL 2; A‑04                          |
| PWR-06  | While the unit runs on line power in either mode, the battery shall not discharge, so that the cover given by PWR-05 is still there when the supply fails. Applies from 108 V to 132 V.                                                                                                                                                 | Battery charge at end of 160 min run not lower than at start | –                              | T. Battery charge measured before and after a design entry on line power.                               | DBPL 2; D6; A‑06                      |
| PWR-07  | One person wearing winter gloves shall be able to take out the battery and fit another without tools.                                                                                                                                                                                                                                   | 2 min max.                                                   | –                              | D. Timed change by one person in winter gloves.                                                         | WT 6; A‑17                            |

##### 4.3 Controls and warnings (CTL)

| **No.** | **Requirement and conditions**                                                                                                                                                                                                                                                                                 | **Threshold**                                                                            | **Objective** | **Verification**                                                                                                         | **Source**             |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|---------------|--------------------------------------------------------------------------------------------------------------------------|------------------------|
| CTL-01  | A warning by horn and flashing light shall operate ahead of end of charge. Applies on battery, in ventilation mode on either duct set, across the operating range, with a battery in any condition from new to aged.                                                                                           | At least 20 min before end of charge                                                     | –             | T. Timed from warning until delivered air falls below 350 cfm, at 0 °F with an aged battery and at 70 °F with a new one. | DBPL 3; WT 4; D5; A‑10 |
| CTL-02  | The same warning shall operate whenever the air delivered while the unit is running falls below the ventilation rate for any reason. Reasons include a kinked or blocked duct, a blocked inlet, a duct off its collar, a stopped motor and end of charge. Applies in both modes, on battery and on line power. | Warning on within 10 s of delivered air falling below 350 cfm                            | –             | T. Produce each listed fault. Time from 350 cfm to warning.                                                              | DBPL 3; A‑04           |
| CTL-03  | The warning horn shall be loud enough for the attendant to hear over the work. Applies in every horizontal direction, with the unit running in either mode.                                                                                                                                                    | 90 dBA min. at 10 ft                                                                     | –             | T. Sound level at 10 ft over a hard reflecting plane, A-weighted.                                                        | DBPL 3; D10            |
| CTL-04  | The flashing light shall be visible to the attendant from every side of the unit in daylight.                                                                                                                                                                                                                  | Visible at 10 ft through 360°                                                            | –             | D. Observer at 10 ft, outdoors in daylight, from eight directions.                                                       | DBPL 3; A‑17           |
| CTL-05  | No control shall silence the horn while the delivered air is below the ventilation rate. Switching the unit off is the one exception.                                                                                                                                                                          | Horn stays on below 350 cfm under every control action except off                        | –             | D. Operate every control in turn with the duct blocked.                                                                  | DBPL 3; A‑17           |
| CTL-06  | Every control shall be workable by a person wearing winter gloves.                                                                                                                                                                                                                                             | Each control set correctly at first attempt, without removing gloves                     | –             | D. One person in winter gloves works each control.                                                                       | WT 10; A‑17            |
| CTL-07  | The unit shall have a purge timer, set by the attendant, that signals by sound and light when the set time is complete. The signal differs from the warning in CTL-01 and CTL-02.                                                                                                                              | Range 1 to 20 min, steps of 1 min or less; signal 0 to 10 s after set time, never before | –             | T. Time the signal at 1, 10, 12 and 20 min.                                                                              | DBPL 10; A‑07, A‑17    |

##### 4.4 Noise (NOI)

| **No.** | **Requirement and conditions**                                                                                                                                                                         | **Threshold**       | **Objective** | **Verification**                                        | **Source**              |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|---------------|---------------------------------------------------------|-------------------------|
| NOI-01  | The sound level of the unit shall be limited in every direction and at every setting. Applies with duct attached, on battery and on line power, charging and not charging. The warning horn is exempt. | 80 dBA max. at 3 ft | –             | T. ISO 11201, over a hard reflecting plane, A-weighted. | DBPL 4; WT 5; D10; A‑09 |

##### 4.5 Weight, size and handling (PHY)

| **No.** | **Requirement and conditions**                                                                                                                                                                       | **Threshold**                                       | **Objective** | **Verification**                                                     | **Source**             |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|---------------|----------------------------------------------------------------------|------------------------|
| PHY-01  | The weight of the unit, battery fitted and duct excluded, shall be within the lighter of the two customers' limits.                                                                                  | 40 lb max.                                          | –             | I. Weigh.                                                            | D8; WT 3; DBPL 5; A‑10 |
| PHY-02  | The unit, standing upright with everything attached that is stowed with it, shall fit the stowage spaces of both customers with 1 in. of clearance on every side and at the top.                     | 20 in. wide × 18 in. deep × 19 in. high max.        | –             | I. Measure overall with a rule.                                      | D8; DBPL 6; WT 2; A‑11 |
| PHY-03  | One person shall be able to carry the unit in one hand by a single handle.                                                                                                                           | Carried 50 ft in one hand                           | –             | D. One person, in winter gloves.                                     | WT 3; DBPL 5; A‑17     |
| PHY-04  | One person shall be able to lift the unit with two hands.                                                                                                                                            | Lifted from ground to 34 in. with two hands         | –             | D. One person, in winter gloves.                                     | WT 3; DBPL 5; A‑17     |
| PHY-05  | The unit shall stand and run on a sloping road surface without tipping or creeping. Applies with the slope in any direction, on wet or dry pavement, in both modes, with the duct attached and free. | 10° slope; no tipping; creep 1/8 in. max. in 10 min | –             | T. Inclined pavement surface, eight headings 45° apart, wet and dry. | DBPL 7; A‑17           |

##### 4.6 Environment (ENV)

[TABLE]

##### 4.7 Durability and service life (DUR)

[TABLE]

##### 4.8 Interfaces (INT)

| **No.** | **Requirement and conditions**                                                                                                      | **Threshold**                                                         | **Objective** | **Verification**                                            | **Source**                |
|---------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|---------------|-------------------------------------------------------------|---------------------------|
| INT-01  | The outlet collar shall have the outside diameter that fits duct DF-0825 and clamp BC-08.                                           | 7-7/8 in. outside diameter, +0, –1/16 in.                             | –             | I. Measure on four diameters.                               | D13; WT 9; TR‑0418 sec. 4 |
| INT-02  | The outlet collar shall have enough straight length to take the clamp.                                                              | 3 in. min.                                                            | –             | I. Measure.                                                 | D13; WT 9; TR‑0418 sec. 4 |
| INT-03  | The unit shall work with the customer's existing 8 in. duct set, DF-0825 duct, BC-08 clamp and SV-08 saddle vent, without adapters. | Duct fits and is held by one BC-08; stays on for 10 min in purge mode | –             | D. Assemble with production parts, both duct sets, and run. | D13; WT 9                 |
| INT-04  | The power inlet shall connect to an ordinary grounded 120 V, 15 A receptacle without an adapter.                                    | Plug mates with the receptacle                                        | –             | I. Check plug type and listing.                             | D6; WT 7                  |

##### 4.9 Safety, listing and marking (SAF)

| **No.** | **Requirement and conditions**                                                                                                                               | **Threshold**                                                                                            | **Objective** | **Verification**                  | **Source**                         |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|---------------|-----------------------------------|------------------------------------|
| SAF-01  | The unit shall carry a permanent warning label that states its limits of use.                                                                                | Label to ANSI Z535.4 stating: ordinary locations only; not for exhausting; not for flammable atmospheres | –             | I. Check label text and format.   | D1; QA‑31                          |
| SAF-02  | Every opening through which the fan blades can be reached, at the inlet and at the outlet with the duct off, shall be guarded.                               | Openings 1/2 in. max.                                                                                    | –             | I. Measure the largest opening.   | 29 CFR 1910.212(a)(5); D12 (guard) |
| SAF-03  | The unit shall be listed by a third party as an electric fan and as a battery-powered appliance before the first shipment.                                   | Listed to UL 507 with UL 2595                                                                            | –             | I. Check the listing certificate. | UL 507; UL 2595; QA‑31             |
| SAF-04  | The battery pack shall be listed, either as bought or on our own application.                                                                                | Listed to UL 2054                                                                                        | –             | I. Check the listing certificate. | UL 2054; QA‑31                     |
| SAF-05  | The charger, built in or separate, shall be listed.                                                                                                          | Listed to UL 1012                                                                                        | –             | I. Check the listing certificate. | UL 1012; QA‑31                     |
| SAF-06  | If the battery is a lithium type, it shall have passed the transport tests before any pack is shipped. Shipping then follows 49 CFR 173.185.                 | UN 38.3 test summary on file                                                                             | –             | I. Check the test summary.        | UN 38.3; QA‑31                     |
| SAF-07  | The unit, with its charger and any electronic speed control, shall keep radio emissions within the legal limits. Applies running in both modes and charging. | Limits of 47 CFR Part 15, Subpart B                                                                      | –             | T. By an outside laboratory.      | 47 CFR Part 15; QA‑31              |
| SAF-08  | The unit shall carry a rating plate.                                                                                                                         | Model, serial number, volts, amps, airflow at rated duct set and weight, to EP-12                        | –             | I. Check against EP-12.           | EP-12; QA‑31                       |

#### Appendix A. Derivations

One entry for each calculated value. Derived values are rounded in the safe direction. Supporting tables follow the entries.

| **No.** | **Value**                                   | **Inputs**                                                                                                                                                                    | **Method**                                                                                                                   | **Result**                                                                                                                                                                                                                                                                                                                          | **Figure used**                                              |
|---------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| A-01    | Design structure volume                     | 132 visits in the entry survey. Length × width × height; for round structures π/4 × dia.² × height. The three visits without an entry are included, because D2 counts visits. | Rank by volume and take the smallest volume that covers 95 percent of visits (D2). See Table A-2.                            | 960 cu ft covers 118 of 132 (89.4%). 1,050 cu ft covers 127 of 132 (96.2%). Five visits are larger, 1,120 to 1,600 cu ft.                                                                                                                                                                                                           | **1,050 cu ft** (vault 10 × 15 × 7 ft)                       |
| A-02    | Design occupied time                        | 129 completed entries in the entry survey.                                                                                                                                    | Rank by occupied time and take the shortest time that covers 95 percent of entries (D2). See Table A-3.                      | 145 min covers 116 of 129 (89.9%). 150 min covers 124 of 129 (96.1%). Five entries are longer, 165 to 240 min. 119 entries (92.2%) fall within both the design volume and the design time.                                                                                                                                          | **150 min**                                                  |
| A-03    | Purge rate                                  | Seven changes (DBPL 1) against five (WT 1): seven governs. V = 1,050 cu ft. 10 min on the standard set, 12 min on the long set (D3).                                          | Q = changes × V / time                                                                                                       | Standard set 7 × 1,050 / 10 = 735 cfm. Long set 7 × 1,050 / 12 = 612.5 cfm. At the rounded rates the purge takes 9.9 and 11.9 min.                                                                                                                                                                                                  | **740 cfm** standard; **620 cfm** long (up to next 10 cfm)   |
| A-04    | Ventilation rate                            | 20 changes an hour (DBPL 1) against 15 (WT 1): 20 governs. V = 1,050 cu ft. Either duct set (D4).                                                                             | Q = changes per hour × V / 60                                                                                                | 20 × 1,050 / 60 = 350 cfm. (15 an hour would need 262.5 cfm.) CTL-02 warns at anything below this figure, so normal delivery must stand above it by the tolerance of the warning.                                                                                                                                                   | **350 cfm**, exact                                           |
| A-05    | Equivalent static pressure at blower outlet | TR-0418 curve fits, in. w.g.: 25 ft duct 0.675, 90° bend 0.307, saddle vent 0.563, each × (Q/1000)². Rates from A-03 and A-04.                                                | Standard set 0.675 + 2 × 0.307 + 0.563 = 1.852. Long set 2 × 0.675 + 2 × 0.307 + 0.563 = 2.527. Multiply by (Q/1000)².       | 740 cfm standard 1.014; 620 cfm long 0.971; 350 cfm standard 0.227; 350 cfm long 0.310 (0.3096). Check at 800 cfm, standard set: 1.19, as measured in TR-0418. Eleven of the 129 entries used three bends, which is outside both sets. A third bend adds 0.04 in. w.g. at 350 cfm, and CTL-02 gives warning if the air falls short. | **1.02, 0.98, 0.23 and 0.31 in. w.g.** (up to next 0.01)     |
| A-06    | Run time to low-battery warning             | Purge 10 min on the standard set (D3). Occupied time 150 min (A-02). Warning time in addition (D5).                                                                           | 10 + 150. D4 and D5 do not name the duct set for the occupied time, so the harder one is taken: the long set, 0.31 in. w.g.  | 160 min to the warning, then 20 min of warning (CTL-01): 180 min to end of charge. A long-set purge is covered as well: 620 cfm at 0.98 in. w.g. for 12 min is 14.3 Wh of air energy, against 14.8 Wh for 740 cfm at 1.02 in. w.g. for 10 min. Objective 8 × 60 = 480 min (DBPL 11, D5).                                            | **160 min**; objective **480 min**                           |
| A-07    | Purge timer range                           | Surveyed volumes 88 to 1,600 cu ft. Seven changes. Purge rates from A-03.                                                                                                     | Time = 7 × V / Q. Longest: largest structure on the long set. Shortest: smallest structure on the standard set.              | Longest 7 × 1,600 / 620 = 18.1 min. Shortest 7 × 88 / 740 = 0.8 min.                                                                                                                                                                                                                                                                | **1 to 20 min**                                              |

… (the rest is in the original file)
