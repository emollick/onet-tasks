# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R-26-1187.docx

[Open the file](output/R-26-1187.docx) · Word document, 392 KB

(picture: Arroyo Seco Power Testing, Inc. logo)

3126 Humboldt Street, Unit C, Los Angeles, CA 90031 \| (323) 555-0148

**Electrical Maintenance Test Report**

**Report R-26-1187**

[TABLE]

Table 1. Ratings and priorities

[TABLE]

Table 2. Equipment not tested

#### 1 Executive summary

We tested the main electrical system at Mission Junction Cold Storage in two visits: a heat-camera survey with the plant running on November 19, 2026, and hands-on testing during the shutdown on December 6, 2026. The last full cycle was in December 2023.

**Overall result.** The plant returned to normal operation after the shutdown, and most of the equipment is in good condition. Of 15 items rated, 8 are fit for normal service, 6 can stay in service but need correction or further testing, and 1, a spare breaker, must not be used. In 2023 every item was fit for normal service. In our judgment the plant can keep running until the shutdown on February 21, 2027, provided the three actions below start now.

**Main risk.** The main transformer and the cable that feeds it both have faults, and neither has a backup. If either failed, the plant would lose all utility power. If a new oil sample shows the transformer fault is growing, it may have to be taken out of service before February.

**What cannot wait for February** (none of these needs a full plant shutdown)

[TABLE]

Table 3. Equipment tested

**What has to be done in the February 21 shutdown**

- Correct and retest the main transformer contact.

- Repair one end of the high-voltage cable that feeds the transformer. One of its three conductors has lost most of its insulation strength since 2023 and is now just below the minimum.

- Replace the failed heater and torn door seal in the outdoor high-voltage switch. These failures left the switch damp, which probably damaged the cable end.

- Replace the breaker that feeds the evaporator fans and condensers (52-F2). It runs hot on one phase.

- Replace the spare breaker (52-F6), if it is wanted for the truck chargers.

These should not be left for November. The transformer and the fan breaker would then go through the summer, when cooling load is normally highest, with known faults.

**Can the spare breaker feed the truck chargers in March?** Not as it is. It does not trip on one of its three phases, so it could not protect the circuit. It is locked off. It can be used only after it is replaced and tested, and after the conditions in Section 4.2 are met.

**Corrected on December 6.** A poor contact in the high-voltage switch and a loose connection at the dock panel (DP-1) were put right, and the main switchboard and two smaller transformers were cleaned.

Contents

[**1 Executive summary 2**](#executive-summary)

[**2 Scope, standards and equipment not tested 3**](#scope-standards-and-equipment-not-tested)

[**3 System description 4**](#system-description)

[**4 Deficiencies and recommendations 5**](#deficiencies-and-recommendations)

> [4.1 Open deficiencies 5](#open-deficiencies)
>
> [4.2 Answers to Mr. Tidwell’s questions 6](#answers-to-mr.-tidwells-questions)
>
> [4.3 Plan for February 21, 2027, 06:00 to 12:00 7](#plan-for-february-21-2027-0600-to-1200)
>
> [4.4 Corrected during the work 8](#corrected-during-the-work)

[**5 Results and evaluation 8**](#results-and-evaluation)

> [5.1 SW-1, load-interrupter switch 8](#sw-1-load-interrupter-switch)
>
> [5.2 CBL-1, 5 kV cable 9](#cbl-1-5-kv-cable)
>
> [5.3 TX-1, 1500 kVA transformer 10](#tx-1-1500-kva-transformer)
>
> [5.4 SWBD-1, main switchboard bus 12](#swbd-1-main-switchboard-bus)
>
> [5.5 SWBD-1 circuit breakers 12](#swbd-1-circuit-breakers)
>
> [5.6 T-2 and T-3, dry-type transformers 14](#t-2-and-t-3-dry-type-transformers)
>
> [5.7 GND, grounding system 14](#gnd-grounding-system)

[**6 Infrared survey results 15**](#infrared-survey-results)

[**7 Test instruments 16**](#test-instruments)

#### 2 Scope, standards and equipment not tested

The work covered the service equipment from the 5 kV switch to the feeder breakers, the two dry-type transformers and the grounding system.

- **November 19, 2026, plant running:** infrared survey of 19 points at 1,098 A on the main breaker, and an oil sample from TX-1.

- **December 6, 2026, plant shut down:** inspection, cleaning and electrical tests of SW-1, CBL-1, TX-1, SWBD-1 and its eight breakers, T-2, T-3 and the grounding system. LADWP opened its disconnect at 06:12 and restored service at 15:38. Voltages at SWBD-1 on return were 481, 480 and 482 V, with correct rotation.

###### Standards and criteria

Tests and limits follow ANSI/NETA MTS-2023, the manufacturers’ data and IEEE C57.104-2019 for gases in oil. The limit used for each test is given with its results. Insulation resistance is corrected to 20 °C before it is compared, except for low-voltage breakers. Transformer winding resistance is corrected to 85 °C.

| **Term**                                   | **Meaning**                                                                                   |
|--------------------------------------------|-----------------------------------------------------------------------------------------------|
| **Ratings (NETA service classifications)** |                                                                                               |
| Serviceable                                | Meets the criteria. Return to normal service.                                                 |
| Limited service                            | Has a deficiency that does not prevent operation now but needs correction or further testing. |
| Nonserviceable                             | Cannot be relied on to perform its function. Keep out of service until repaired or replaced.  |
| **Priorities**                             |                                                                                               |
| 1                                          | Act now. Do not wait for a scheduled outage.                                                  |
| 2                                          | Correct or test at the next scheduled outage (February 21, 2027).                             |
| 3                                          | Monitor, or correct with routine maintenance.                                                 |

Table 4. Open deficiencies in order of priority

###### Equipment not tested

| **Equipment**                         | **Reason**                                                                                                                               |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| ATS-1, 100 kW generator, panel LP-E   | Maintained by others under a separate contract. Not scanned.                                                                             |
| MCC-1 and MCC-2, internal parts       | In Mission Junction’s own maintenance program. We scanned them by infrared and measured the resistance of their ground connections only. |
| LADWP metering section                | Utility property.                                                                                                                        |
| Panels DP-1 and BF-1, branch breakers | Not in this scope. Incoming lugs were scanned and ground connections measured; the DP-1 main lugs were tightened.                        |
| Panel LP-1                            | Not in this scope. Not scanned.                                                                                                          |
| 52-F6, infrared only                  | No load connected, so there was nothing to scan. Electrical tests were done.                                                             |

Table 5. February 21 work, in the order to protect if time runs short

#### 3 System description

LADWP supplies the site at 4.8 kV. Switch SW-1 and cable CBL-1 feed one 1500 kVA transformer, TX-1, which supplies main switchboard SWBD-1 at 480Y/277 V. There is no second utility path: a failure of SW-1, CBL-1 or TX-1 stops the whole plant except the loads on the generator. Calculated fault current at SWBD-1 is 29.4 kA, within its 65 kA rating.

(picture: Single-line diagram from the LADWP 4.8 kV service through SW-1, CBL-1, TX-1 and main breaker 52-M to switchboard SWBD-1 and its seven feeders, colored by rating. SW-1, CBL-1, TX-1, the grounding system, 52-F2 and 52-F7 are Limited service. 52-F6 is Nonserviceable. The rest of the tested items are Serviceable.)

Figure 1. Single-line diagram with ratings, based on client drawing E-101, rev 3, 03/18/2024

| **Tag**    | **Description**                                                 | **Make / type** | **Rating**                              | **Serial no.** | **Year** |
|------------|-----------------------------------------------------------------|-----------------|-----------------------------------------|----------------|----------|
| **SW-1**   | Load-interrupter switch, fused                                  | Eaton MVS       | 5 kV, 600 A, 250E fuses                 | MVS-110427-1   | 2011     |
| **CBL-1**  | Cable, SW-1 to TX-1, 3-1/C 4/0 Cu shielded EPR                  | Okonite         | 5 kV, 133 %, 140 ft                     | –              | 2011     |
| **TX-1**   | Liquid-filled transformer, mineral oil, sealed nitrogen blanket | Cooper          | 1500 kVA, 4800 V to 480Y/277 V, 5.75 %Z | 1137006218     | 2011     |
| **SWBD-1** | Main switchboard, 7 feeders                                     | Sq D QED-2      | 2000 A, 480Y/277 V, 65 kA               | SQ-31877402    | 2011     |
| **T-2**    | Dry-type transformer                                            | Sq D EX         | 225 kVA, 480 to 208Y/120 V, 5.1 %Z      | D2-225-61907   | 2011     |
| **T-3**    | Dry-type transformer, fed from DP-1                             | Sq D EX         | 75 kVA, 480 to 208Y/120 V, 4.4 %Z       | D2-075-60318   | 2014     |
| **GND**    | Service grounding electrodes: 4 rods and Ufer, ground bar GB-1  | –               | –                                       | –              | 2011     |

Table 6. Items corrected on December 6, 2026

SWBD-1 breaker types are listed in Table 18.

#### 4 Deficiencies and recommendations

Section 4.1 lists the open deficiencies in order of priority. Section 4.2 answers Mr. Tidwell’s email of December 9. Section 4.3 sets out the February 21 work, and Section 4.4 lists what was corrected on December 6.

##### 4.1 Open deficiencies

[TABLE]

Table 7. Summary of ratings

The oil limits in item 1 are our engineering judgment for this unit. Acetylene at 2 ppm is the laboratory’s 95th percentile value. Ethylene at 150 ppm by early February would mean it is forming more than twice as fast as its average since 2024.

##### 4.2 Answers to Mr. Tidwell’s questions

###### 1. What has to be done on February 21, and what cannot wait?

**Cannot wait:** items 1, 2 and 3. They are the oil resample and load limit on TX-1, the 52-F7 setting and BF-1 label, and the MCC-1 ground connection. Item 3 needs MCC-1 off for a short time. The others need no shutdown.

**Has to be done on February 21:** the TX-1 contact, the CBL-1 termination, the SW-1 heater and gasket, and 52-F2. 52-F6 belongs in the same shutdown if the chargers are to go ahead. All need SWBD-1 or the 5 kV equipment de-energized, so the next chance would be November. We advise against leaving any of the first four until then.

**Can wait:** items 8 to 10 are monitoring or routine maintenance. In November, repeat the TX-1 winding resistance, CBL-1 insulation and MCC-1 ground tests to confirm that the repairs have held.

###### 2. Can 52-F6 feed the truck chargers in March?

**No, not the breaker that is there now.** Its phase C will not trip on overload or fault. It is rated Nonserviceable and is locked open. A March start is possible only if all of these are met:

- A replacement breaker is installed on February 21 and passes tests on all three poles.

- The study engineers add the charger circuit to the study and issue the breaker settings. We have not been given the charger load. Chargers are a continuous load, so a 400 A breaker should normally carry no more than 320 A.

- The TX-1 overheating is corrected and a follow-up oil sample is stable. At the survey TX-1 carried 1,098 A of its 1,804 A rating, so capacity is not the obstacle. Added current would make the hot spot hotter.

###### 3. What about the blast freezer breaker setting?

**It should not stay at this setting without an engineering review, and it should not simply be turned back.** The contractor doubled the instantaneous setting from 2,000 A to 4,000 A. The breaker trips correctly at that setting on all three poles, and its overload and short-time settings still match the study, so the circuit is protected. However:

- A fault between about 2,000 and 4,000 A now clears on the short-time delay, up to 0.14 s, where the study assumed an instantaneous trip. The longer time means more arc energy, so the BF-1 label may understate the hazard.

- The August trips have a likely explanation. A 150 HP, 460 V motor started directly across the line typically draws about 1,100 A, with a first-cycle peak that can approach the 1,800 A low end of the 2,000 A setting’s tolerance. The study engineers should confirm this from the motor data and starting method.

We did not change the setting, because protective settings are changed only on the instructions of the engineers responsible for the study. They should choose a value that lets the motor start and then reissue the BF-1 label. After that, no one should move a trip dial without telling them.

##### 4.3 Plan for February 21, 2027, 06:00 to 12:00

The December outage took about nine and a half hours from LADWP opening to restoration. February allows six. Allowing 45 minutes to isolate and ground and an hour to restore, about four hours are left for work. That is enough only with three crews working in parallel and every part on site. Durations are our planning estimates.

| **Order** | **Work**                                                                                                                          | **Crew** | **Est. time** | **Done when**                                                |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------|----------|---------------|--------------------------------------------------------------|
| 1         | **TX-1.** Work the DETC through all positions at least ten times, return to position 3, repeat winding resistance and turns ratio | A        | 3 h           | All three HV readings within 1 % of 2023; ratio within 0.5 % |
| 2         | **CBL-1.** Replace phase C termination at SW-1; inspect A and B; retest all three                                                 | B        | 3 h           | At least 1,000 megohm at 20 °C and in line with A and B      |
| 3         | **SW-1.** New heater and gasket; clean and dry; recheck blade contacts                                                            | B        | 1 h           | Heater draws current; door seals; blades within 50 %         |
| 4         | **52-F2.** Replace breaker                                                                                                        | C        | 1.5 h         | Pole readings within 50 %; settings per study                |
| 5         | **52-F7.** Apply and test the new setting                                                                                         | C        | 0.5 h         | Trips in band on all poles                                   |
| 6         | **52-F6.** Replace breaker, if wanted                                                                                             | C        | 1.5 h         | As for 52-F2                                                 |

Table 8. SW-1 insulation resistance, 2500 Vdc, 1 min, 13 °C (factor 0.738)

**Arrange by January 15:** LADWP disconnect at 06:00 and return by 12:00; delivery dates for both breakers, the termination kits, heater and gasket; and weather cover for SW-1. The new breakers should be trip-tested before the day, so that only installation checks remain.

**If the TX-1 reading does not recover:** test the adjacent tap positions. If one of them reads normal and the voltage (2.5 % higher or lower) suits the plant, TX-1 can run there for the time being, subject to our engineer’s approval on the day. If none does, the fault is elsewhere inside the tank. The oil would have to be drained for an internal inspection, which will not fit in six hours. This is why a rental unit should be identified beforehand.

**After the outage:** sample the TX-1 oil after one month and again after three. The gases already in the oil will remain, so the sign of success is that they stop rising.

##### 4.4 Corrected during the work

| **Equipment**              | **As found**                                                                 | **Correction**                                        | **As left**                       |
|----------------------------|------------------------------------------------------------------------------|-------------------------------------------------------|-----------------------------------|
| **SW-1, phase A blade**    | Discolored; contact resistance 238 microhm, 140 % above the lowest pole      | Cleaned, aligned and lubricated all three blades      | 103 microhm, in line with B and C |
| **DP-1, main lug phase C** | Loose by about 3/4 turn; 6.6 °C hot under load; no heat damage to insulation | Torqued A, B and C to the label value, 31 lb-ft       | Tight. Check under load (item 9)  |
| **SWBD-1**                 | Dust                                                                         | Vacuumed; bus connections checked at the label torque | None moved                        |
| **T-2 and T-3**            | Lint, mainly on T-2                                                          | Vacuumed                                              | Clean                             |

Table 9. SW-1 contact and fuse resistance

The 52-F2 load lugs were also remade and torqued. This did not correct the high pole resistance (item 6).

#### 5 Results and evaluation

In the test tables below, cells shaded red are outside the criterion. 2023 values are from R-23-0644, Appendix A, and are corrected the same way as this year’s.

| **Item**       | **2023**    | **2026**        | **Basis for the 2026 rating**                        |
|----------------|-------------|-----------------|------------------------------------------------------|
| **SW-1**       | Serviceable | Limited service | Failed heater, torn gasket, damp. Contacts corrected |
| **CBL-1**      | Serviceable | Limited service | Phase C insulation below minimum                     |
| **TX-1**       | Serviceable | Limited service | Gassing; H1-H2 resistance high                       |
| **SWBD-1 bus** | Serviceable | Serviceable     | Meets criteria                                       |
| **52-M**       | Serviceable | Serviceable     | Meets criteria                                       |
| **52-F1**      | Serviceable | Serviceable     | Meets criteria                                       |
| **52-F2**      | Serviceable | Limited service | Phase B pole resistance and heating                  |
| **52-F3**      | Serviceable | Serviceable     | Meets criteria                                       |
| **52-F4**      | Serviceable | Serviceable     | Meets criteria                                       |
| **52-F5**      | Serviceable | Serviceable     | Meets criteria                                       |
| **52-F6**      | Serviceable | Nonserviceable  | No trip on phase C                                   |
| **52-F7**      | Serviceable | Limited service | Setting differs from study                           |
| **T-2**        | Serviceable | Serviceable     | Meets criteria                                       |
| **T-3**        | Serviceable | Serviceable     | Meets criteria                                       |
| **GND**        | Serviceable | Limited service | MCC-1 ground connection. Electrodes meet criteria    |

Table 10. CBL-1 insulation resistance, 2500 Vdc, 1 min, 14 °C (factor 0.774)

##### 5.1 SW-1, load-interrupter switch

> **Rating: Limited service.** The heater and gasket must be replaced to stop the damp. The switch itself passes after correction.

| **Phase**   | **Reading, megohm** | **At 20 °C, megohm** | **2023 at 20 °C** | **Change** | **Minimum** |
|-------------|---------------------|----------------------|-------------------|------------|-------------|
| A to ground | 8,900               | 6,570                | 9,400             | −30 %      | 1,000       |
| B to ground | 9,600               | 7,080                | 9,900             | −28 %      | 1,000       |
| C to ground | 7,900               | 5,830                | 8,700             | −33 %      | 1,000       |

Table 11. TX-1 dissolved gas, laboratory report DIF-26-11842

| **Test**                             | **Ph A** | **Ph B** | **Ph C** | **Highest over lowest** | **Criterion** |
|--------------------------------------|----------|----------|----------|-------------------------|---------------|
| Contact resistance 2023, microhm     | 92       | 94       | 97       | 5 %                     | 50 %          |
| Contact resistance as found, microhm | 238      | 99       | 102      | 140 %                   | 50 %          |
| Contact resistance as left, microhm  | 103      | 98       | 101      | 5 %                     | 50 %          |
| Fuse resistance 2023, milliohm       | 1.05     | 1.08     | 1.05     | 3 %                     | 15 %          |
| Fuse resistance 2026, milliohm       | 1.06     | 1.09     | 1.05     | 4 %                     | 15 %          |

Table 12. TX-1 oil quality

Insulation resistance is well above the minimum but about 30 % lower than in 2023 on every phase, which fits the damp found inside. The heater had 240 V at its terminals and an open element, so the supply is good and the heater has failed.

##### 5.2 CBL-1, 5 kV cable

> **Rating: Limited service.** Phase C is below the minimum. The cable is in service and is the only supply to TX-1.

| **Conductor to shield**     | **Reading, megohm** | **At 20 °C, megohm** | **2023 at 20 °C** | **Change** | **Minimum** |
|-----------------------------|---------------------|----------------------|-------------------|------------|-------------|
| Phase A                     | 18,600              | 14,400               | 22,000            | −35 %      | 1,000       |
| Phase B                     | 21,400              | 16,600               | 23,500            | −30 %      | 1,000       |
| Phase C, as found           | 1,240               | 960                  | 19,800            | −95 %      | 1,000       |
| Phase C, terminations wiped | 1,260               | 975                  | 19,800            | −95 %      | 1,000       |

Table 13. TX-1 winding resistance, DETC position 3 (factor 1.2265, copper)

Shield continuity 0.21, 0.21 and 0.22 ohm (2023: 0.21, 0.20 and 0.21 ohm).

The phase C reading of 1,240 megohm looks like a pass, but at 20 °C it is 960 megohm, under the 1,000 megohm minimum. It is also about one fifteenth of phases A and B, measured the same day. Phases A and B pass, though they are 30 to 35 % lower than in 2023.

Phase C alone had a white, dusty film on its termination in the damp SW-1 cabinet. Wiping it and airing it for about three hours changed almost nothing, so the problem is not just surface dirt. The film is consistent with electrical discharge across a damp termination, but this is not proven. The termination is the most likely fault. The tests cannot rule out the cable itself.

**Why it stays in service until February.** The reading is 4 % under the minimum, the insulation withstood 2,500 Vdc, and the shields are intact. A sudden failure is still possible and would stop the plant, so the discharge check and spare termination kits should not wait. If phase C is still low with a new termination, the cable needs a withstand or tan-delta test and phase C may have to be replaced.

##### 5.3 TX-1, 1500 kVA transformer

> **Rating: Limited service.** Overheating metal inside the tank, most likely at a tap-changer contact. Condition could worsen; priority 1.

###### Oil analysis

| **Gas, ppm**          | **12/03/2023** | **12/09/2024** | **11/19/2026** | **Change since 2024** | **90th percentile** | **95th percentile** |
|-----------------------|----------------|----------------|----------------|-----------------------|---------------------|---------------------|
| Hydrogen              | 18             | 21             | 68             | +47                   | 75                  | 200                 |
| Methane               | 12             | 17             | 96             | +79                   | 90                  | 150                 |
| Ethane                | 9              | 11             | 28             | +17                   | 90                  | 175                 |
| Ethylene              | 9              | 14             | 118            | +104                  | 50                  | 95                  |
| Acetylene             | ND             | ND             | 1              | +1                    | 1                   | 2                   |
| Carbon monoxide       | 310            | 335            | 372            | +37                   | 900                 | 1,100               |
| Carbon dioxide        | 2,900          | 3,120          | 3,480          | +360                  | 10,000              | 14,000              |
| Total combustible gas | 358            | 398            | 683            | +285                  | –                   | –                   |

Table 14. TX-1 insulation resistance, 26 °C (oil factor 1.516)

Percentiles are the laboratory’s working values after IEEE C57.104-2019. Amber: above the 90th. Red: above the 95th. ND: below 0.5 ppm.

(picture: Left: bar chart of hydrogen, methane, ethane and ethylene in 2023, 2024 and 2026 against the 90th and 95th percentile values; ethylene at 118 ppm exceeds the 95th percentile of 95 ppm. Right: Duval Triangle 1 with the 2026 sample in zone T3.)

Figure 2. TX-1 gas trend and fault type. T1, T2 and T3 are thermal faults of rising temperature; D1 and D2 are discharges; DT is mixed

- **Level.** Ethylene is above the 95th percentile and methane is above the 90th. This is Status 3, the highest of the three levels in IEEE C57.104-2019.

- **Change.** Ethylene rose by 104 ppm in 23 months, an average of 4.5 ppm a month. It changed little between 2023 and 2024, so the fault is recent and the present rate may be higher. Only a new sample can show that.

- **Fault type.** The sample falls in zone T3 of the Duval Triangle (methane 44.7 %, ethylene 54.9 %, acetylene 0.5 %): a thermal fault above 700 °C. The gas ratios agree (ethylene/ethane 4.2, methane/hydrogen 1.4). The trace of acetylene fits a very hot spot and does not indicate steady arcing.

- **Location.** Carbon monoxide and dioxide are nearly unchanged, so the hot spot is at bare metal in the oil. The paper winding insulation appears unaffected.

| **Oil quality**                    | **12/03/2023** | **12/09/2024** | **11/19/2026** | **Limit in service** |
|------------------------------------|----------------|----------------|----------------|----------------------|
| Dielectric breakdown, 2 mm gap, kV | 52             | 51             | 49             | 40 min.              |
| Water, ppm                         | 9              | 10             | 13             | 35 max.              |
| Acid number, mg KOH/g              | 0.02           | 0.02           | 0.03           | 0.20 max.            |
| Interfacial tension, mN/m          | 37             | 36             | 34             | 25 min.              |
| Power factor at 25 °C, %           | 0.04           | 0.05           | 0.06           | 0.5 max.             |

Table 15. TX-1 turns ratio and excitation current

The oil itself is in good condition.

###### Electrical tests

| **Winding** | **Measured at 26 °C** | **At 85 °C** | **2023 at 85 °C** | **Change** | **Criterion** |
|-------------|-----------------------|--------------|-------------------|------------|---------------|
| HV H1-H2    | 0.10357 ohm           | 0.12703      | 0.12268           | +3.5 %     | 1 %           |
| HV H2-H3    | 0.10086 ohm           | 0.12370      | 0.12262           | +0.9 %     | 1 %           |
| HV H3-H1    | 0.10095 ohm           | 0.12381      | 0.12273           | +0.9 %     | 1 %           |
| LV X1-X0    | 0.5006 milliohm       | 0.614        | 0.612             | +0.3 %     | 1 %           |
| LV X2-X0    | 0.4982 milliohm       | 0.611        | 0.609             | +0.3 %     | 1 %           |
| LV X3-X0    | 0.5014 milliohm       | 0.615        | 0.614             | +0.2 %     | 1 %           |

Table 16. SWBD-1 bus insulation resistance, 1000 Vdc, 1 min, 18 °C (factor 0.924). Minimum 100 megohm

H1-H2 was repeated three times with fresh clamps: 0.10357, 0.10361 and 0.10354 ohm.

| **Insulation**    | **Test, Vdc** | **1 min, megohm** | **At 20 °C** | **2023** | **Change** | **Min.** | **PI** | **PI 2023** |
|-------------------|---------------|-------------------|--------------|----------|------------|----------|--------|-------------|
| HV to LV + ground | 2,500         | 3,150             | 4,780        | 5,200    | −8 %       | 1,000    | 1.6    | 1.6         |
| LV to HV + ground | 1,000         | 1,420             | 2,150        | 2,350    | −8 %       | 100      | 1.5    | 1.5         |
| HV to LV          | 2,500         | 3,740             | 5,670        | 6,050    | −6 %       | 1,000    | 1.6    | 1.6         |

Table 17. Breaker settings in the study of record (rev 1, 03/2024) and as found

| **Test**                        | **H1-H2 / X1-X0** | **H2-H3 / X2-X0** | **H3-H1 / X3-X0** | **Criterion** |
|---------------------------------|-------------------|-------------------|-------------------|---------------|
| Turns ratio (calculated 17.321) | 17.334            | 17.341            | 17.329            | 0.5 %         |
| Difference from calculated      | +0.08 %           | +0.12 %           | +0.05 %           | 0.5 %         |
| Turns ratio 2023                | 17.332            | 17.339            | 17.330            | –             |
| Excitation current, mA          | 14.2              | 10.1              | 14.4              | Compare       |
| Excitation current 2023, mA     | 14.0              | 10.0              | 14.1              | –             |

Table 18. Breaker insulation (1000 Vdc) and pole resistance in microhm

H1-H2 is 3.5 % above 2023, more than three times the 1 % limit, and repeated readings ruled out the test leads. The high-voltage winding is a delta, so every terminal reading includes all three legs. One added resistance of about 8 milliohm in the H1-H2 leg reproduces all three results: +3.5 % there and +0.9 % on the other two. At the survey load it would give off about 30 W at a single contact. Both figures are our estimates.

The low-voltage winding, turns ratio, excitation and insulation are normal, so there is no sign of shorted turns or weak insulation. The oil and electrical tests point to the same thing: a high-resistance joint in the H1-H2 circuit. The most likely place is the DETC contact, which has not moved since startup in 2011, and such contacts can build up film and carbon. A bolted lead inside the tank is the other possibility. The DETC was left alone on December 6 because the oil results were not back.

The infrared survey could not have found this. The spot is under oil, and TX-1 looked normal from outside: top oil 52 °C (highest since last reset 63 °C), pressure +1.0 psi, level normal, no leaks seen.

##### 5.4 SWBD-1, main switchboard bus

> **Rating: Serviceable.** All readings are more than ten times the minimum, though 16 to 20 % lower than in 2023.

| **Megohm** | **A-B** | **B-C** | **C-A** | **A-ground** | **B-ground** | **C-ground** | **N-ground** |
|------------|---------|---------|---------|--------------|--------------|--------------|--------------|
| Reading    | 2,350   | 2,410   | 2,290   | 1,640        | 1,710        | 1,580        | 1,120        |
| At 20 °C   | 2,170   | 2,230   | 2,120   | 1,520        | 1,580        | 1,460        | 1,030        |
| 2023       | 2,600   | 2,700   | 2,550   | 1,850        | 1,900        | 1,800        | 1,300        |
| Change     | −16 %   | −18 %   | −17 %   | −18 %        | −17 %        | −19 %        | −20 %        |

Table 19. Breaker trip tests at as-found settings

Neutral measured with the main bonding jumper link lifted.

##### 5.5 SWBD-1 circuit breakers

52-M, 52-F1, 52-F3, 52-F4 and 52-F5 are **Serviceable**. 52-F2 and 52-F7 are **Limited service**. 52-F6 is **Nonserviceable**.

###### Settings

| **Breaker** | **In, A** | **Ir, A** | **tr, s at 6 × Ir** | **Isd / tsd**   | **Ii**       | **Ig / tg**    | **As found**      |
|-------------|-----------|-----------|---------------------|-----------------|--------------|----------------|-------------------|
| **52-M**    | 2,000     | 1,800     | 8                   | 4 × Ir / 0.3 s  | 8 × In       | 1200 A / 0.3 s | Same as study     |
| **52-F1**   | 800       | 800       | 8                   | 6 × Ir / 0.2 s  | 10 × In      | –              | Same as study     |
| **52-F2**   | 600       | 600       | 4                   | 6 × Ir / 0.1 s  | 10 × In      | –              | Same as study     |
| **52-F3**   | 400       | 350       | 4                   | 10 × Ir / 0.1 s | 12 × In      | –              | Same as study     |
| **52-F4**   | 400       | 400       | 4                   | 5 × Ir / 0.1 s  | 8 × In       | –              | Same as study     |
| **52-F5**   | 225       | Fixed     | –                   | –               | Hi (10 × In) | –              | Same as study     |
| **52-F6**   | 400       | 400       | 4                   | 5 × Ir / 0.1 s  | 8 × In       | –              | Same as study     |
| **52-F7**   | 400       | 360       | 8                   | 4 × Ir / 0.1 s  | 5 × In       | –              | **Ii at 10 × In** |

Table 20. T-2 (29 °C) and T-3 (24 °C) insulation resistance, 1000 Vdc

The 2023 settings were the manufacturer’s startup settings and predate the study, so they are not used for comparison.

###### Insulation and pole resistance

| **Breaker** | **Type / trip unit**        | **Lowest insulation, megohm** | **Pole A** | **Pole B** | **Pole C** | **Highest over lowest** | **2023 A / B / C** | **2023 spread** |
|-------------|-----------------------------|-------------------------------|------------|------------|------------|-------------------------|--------------------|-----------------|
| **52-M**    | NW20H, Micrologic 6.0A      | 5,400                         | 14         | 15         | 14         | 7 %                     | 13 / 14 / 14       | 8 %             |
| **52-F1**   | PowerPact P, Micrologic 5.0 | 5,100                         | 28         | 30         | 29         | 7 %                     | 27 / 29 / 28       | 7 %             |
| **52-F2**   | PowerPact L, Micrologic 5.3 | 4,300                         | 62         | 118        | 65         | 90 %                    | 60 / 74 / 63       | 23 %            |
| **52-F2**   | after lugs remade           |                               | 62         | 116        | 65         | 87 %                    | 60 / 74 / 63       | 23 %            |
| **52-F3**   | PowerPact L, Micrologic 5.3 | 6,900                         | 88         | 92         | 90         | 5 %                     | 86 / 90 / 87       | 5 %             |
| **52-F4**   | PowerPact L, Micrologic 5.3 | 6,400                         | 85         | 95         | 91         | 12 %                    | 83 / 91 / 88       | 10 %            |
| **52-F5**   | PowerPact J, Thermal-mag    | 8,100                         | 210        | 225        | 218        | 7 %                     | 204 / 219 / 212    | 7 %             |
| **52-F6**   | PowerPact L, Micrologic 5.3 | 8,700                         | 94         | 90         | 97         | 8 %                     | 91 / 88 / 94       | 7 %             |
| **52-F7**   | PowerPact L, Micrologic 5.3 | 6,000                         | 101        | 96         | 104        | 8 %                     | 97 / 94 / 101      | 7 %             |

Table 21. T-2 and T-3 turns ratio at nominal tap. Criterion 0.5 %

Minimum insulation resistance is 100 megohm, not temperature-corrected. Investigate a pole more than 50 % above the lowest. Lowest 2023 insulation reading: 4,800 megohm. All breakers are Square D.

###### Trip tests

| **Breaker** | **Test**                | **Setting** | **Maker’s band** | **Ph A** | **Ph B** | **Ph C**    | **2023**           |
|-------------|-------------------------|-------------|------------------|----------|----------|-------------|--------------------|
| **52-M**    | Long-time at 300 %, s   | 32          | 25.6 to 32       | 29.8     | 29.4     | 30.1        | 29.6 / 29.5 / 29.9 |
|             | Short-time pickup, A    | 7,200       | 6,480 to 7,920   | 7,110    | 7,180    | 7,090       | In band            |
|             | Short-time delay, s     | 0.3         | 0.23 to 0.32     | 0.28     | 0.28     | 0.29        | In band            |
|             | Instantaneous pickup, A | 16,000      | 14,400 to 17,600 | 15,700   | 15,850   | 15,780      | In band            |
|             | Ground-fault pickup, A  | 1,200       | 1,080 to 1,320   | 1,175    | 1,180    | 1,170       | 1,180              |
|             | Ground-fault delay, s   | 0.3         | 0.23 to 0.32     | 0.28     | 0.28     | 0.28        | 0.28               |
| **52-F1**   | Long-time at 300 %, s   | 32          | 25.6 to 32       | 28.9     | 29.3     | 28.7        | 29.0 / 29.1 / 28.8 |
|             | Short-time pickup, A    | 4,800       | 4,320 to 5,280   | 4,760    | 4,810    | 4,740       | In band            |
|             | Short-time delay, s     | 0.2         | 0.14 to 0.20     | 0.17     | 0.18     | 0.17        | In band            |
|             | Instantaneous pickup, A | 8,000       | 7,200 to 8,800   | 7,890    | 7,960    | 7,910       | In band            |
| **52-F2**   | Long-time at 300 %, s   | 16          | 12.8 to 16       | 14.6     | 14.9     | 14.7        | 14.7 / 14.8 / 14.6 |
|             | Short-time pickup, A    | 3,600       | 3,240 to 3,960   | 3,560    | 3,610    | 3,580       | In band            |
|             | Short-time delay, s     | 0.1         | 0.08 to 0.14     | 0.11     | 0.11     | 0.12        | In band            |
|             | Instantaneous pickup, A | 6,000       | 5,400 to 6,600   | 5,930    | 5,980    | 5,900       | In band            |
| **52-F3**   | Long-time at 300 %, s   | 16          | 12.8 to 16       | 14.8     | 14.5     | 14.7        | 14.7 / 14.6 / 14.6 |
|             | Short-time pickup, A    | 3,500       | 3,150 to 3,850   | 3,460    | 3,440    | 3,490       | In band            |
|             | Short-time delay, s     | 0.1         | 0.08 to 0.14     | 0.11     | 0.12     | 0.11        | In band            |
|             | Instantaneous pickup, A | 4,800       | 4,320 to 5,280   | 4,760    | 4,710    | 4,790       | In band            |
| **52-F4**   | Long-time at 300 %, s   | 16          | 12.8 to 16       | 14.3     | 14.6     | 14.4        | 14.4 / 14.5 / 14.4 |

… (the rest is in the original file)
