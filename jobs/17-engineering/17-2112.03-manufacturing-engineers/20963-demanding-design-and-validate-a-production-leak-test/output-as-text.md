# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_to\_Nicole.docx

[Open the file](output/Cover_note_to_Nicole.docx) · Word document, 38 KB

**To:** Nicole Knight **From:** Christian Silva **Date:** January 27, 2026  
**Subject:** Leak test for the Norvane plates

Nicole, **I recommend two methods, not one: the DPX-2 for the CP-210, and Wei's helium chamber, the HC-40, for the CP-340 and CP-480.** On the DPX-2, a CP-340 leaking at Norvane's limit reads the same as a good one that is 1.6 C warm. For the CP-480 it is 0.5 C. Our cell climbs 3 C an hour on July mornings. All three on the DPX-2 would also need 159% of its time in Q3. Split this way, the DPX-2 is 80% loaded in Q3 and Q4 and the HC-40 96%, on two shifts.

##### What I need you to decide

1.  **Give the HC-40 to production from Q2 and move development to third shift.** In Q3 it has 2.6 spare hours a week and no backup. I would also hold one third-shift slot a week for catch-up, and get a service and spares quote.

2.  **Put one operator on each station from Q3.** One person could cover both until then.

3.  **Buy a second helium leak standard.** LH-02 is our only one. All three certificates run out on September 16.

##### What I need you to ask for

| **From**                | **What**                                                                                                                       | **By**               |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------|----------------------|
| **Tool room**           | HC-40 nest for two CP-340s (one day's work)                                                                                    | Feb 4                |
| **Facilities**          | Dry-air purge rack after Dryer 2, six places now and 14 by April 6. A dew point meter to go with it, bought or rented          | Feb 6                |
| **Facilities**          | Heated enclosure over the DPX-2 bench and rack, 28 to 36 C. Later: cooler on before Door 4 opens, and a curtain at the cell    | Feb 10               |
| **Facilities, Wei**     | HC-40 fill locked at 2.45 bar absolute with a relief valve. Readings stored by serial number, which its sheet does not mention | Feb 6; storage Apr 6 |
| **Production, Quality** | Two more operators for the gauge study, one from second shift. Five water-tank rejects of each plate                           | Feb 6                |

I have no prices for any of this yet.

##### What to take back to Charles

- **The change from what you told him.** Please call him before the plan arrives, and send it this week if you can. Lucas starts on Monday, February 9, only if Charles approves by Friday, February 6.

- **His written agreement on gauge variation for the CP-210.** I forecast 17 to 21% against his 10%.

- **CP-340s tested in pairs.** One at a time works through Q2, but Q3 would need 129% of the HC-40.

- **What he accepts until the new test starts.** Rev C withdrew the water tank in November, and our routing still uses it.

##### What you should know

- **Plates are leaving Dryer 2 wet.** Lucas tipped water out of two CP-480s, and the two CP-340s he set aside gained pressure because of it. The plan tells Charles this. Plates we ship today may hold water too.

- **The helium recipe in use misses leaks near port B.** It skips the flush, and a standard there read 29% of its value. Any plate passed only on that recipe needs a re-check. Wei's detector is right and needs no factor.

- **Wei's eight CP-480s may have seen 2.52 bar across the lid.** The print allows 2.5. Please hold them for a flatness check.

- **The flush has never been run.** It is the first check on February 9. If it needs more than 20 seconds instead of 15, Q3 needs third-shift hours.

- **The schedule uses Presidents' Day, Monday, February 16.** If we are closed, we lose the one day I hold for repeats.

## Norvane\_leak\_test\_and\_validation\_plan.docx

[Open the file](output/Norvane_leak_test_and_validation_plan.docx) · Word document, 130 KB

**Leak test and validation plan**

CP-210, CP-340 and CP-480 cold plates, to Norvane SPR-0417 Rev C  
For approval by Charles Murray, Supplier Quality, Norvane Power Systems. Due February 6, 2026  
Prepared by Christian Silva, Deer Valley Thermal Products. January 27, 2026

#### 1. What we ask you to approve

We will leak test every plate. The CP-210 goes on our DPX-2 air pressure-decay tester. **The CP-340 and CP-480 go in our HC-40 helium vacuum chamber.** We told you earlier that we expected to run all three on the DPX-2. Our January trial showed that it cannot hold your limit through the year on the two larger plates.

**Table 1. The production leak test**

|                                  | **CP-210**                                                    | **CP-340**                                           | **CP-480**                                          |
|----------------------------------|---------------------------------------------------------------|------------------------------------------------------|-----------------------------------------------------|
| **Method**                       | Air pressure decay, DPX-2, two channels                       | Helium in vacuum chamber, HC-40, two plates per load | Helium in vacuum chamber, HC-40, one plate per load |
| **Pressure inside**              | 2.50 bar gauge, dry air                                       | 2.40 bar absolute, helium                            | 2.40 bar absolute, helium                           |
| **Times**                        | Settle 25 s, test 20 s                                        | Flush 15 s, fill 9 s, measure 10 s                   | Flush 15 s, fill 9 s, measure 10 s                  |
| **Your limit at this condition** | 5.84 Pa/s (0.393 sccm of air)                                 | 3.2 x 10⁻³ mbar·L/s of helium                        | 3.2 x 10⁻³ mbar·L/s of helium                       |
| **Reject at or above**           | **2.5 Pa/s** (50 Pa in 20 s)                                  | **1.5 x 10⁻³ mbar·L/s** for the load                 | **1.5 x 10⁻³ mbar·L/s**                             |
| **No valid result**              | Pressure gain of 1.5 Pa/s or more                             | Fill or chamber pressure out of range                | Fill or chamber pressure out of range               |
| **How the plate arrives**        | Dried with -40 C dew point air. Within 0.5 C of the leak cell | Dried the same way. Lid 45 C or below                | Dried the same way. Lid 45 C or below               |

**Six points need your agreement:**

1.  **Two methods.** The HC-40 replaces the DPX-2 for the CP-340 and CP-480.

2.  **CP-480 test pressure.** Your reference of 3.0 bar absolute against vacuum would put 3.0 bar across the lid. The print allows 2.5 bar. We test at 2.40 bar absolute and convert the limit (section 3).

3.  **CP-210 gauge variation.** We forecast 17 to 21% of the span from zero to your limit. Section 5.3 of SPR-0417 needs your written agreement above 10%. We ask for agreement up to 25%.

4.  **CP-340 in pairs.** The reading is the total leak of both plates. We store it against both serials, so each record is never lower than that plate's own leak. If a load fails, both plates count as failed once, and each gets its single re-test alone.

5.  **Pressure gain on the CP-210.** A gain means a wet or cold plate, so we treat it as no result. The plate is dried again and tested. A second gain puts it on hold.

6.  **Summer conditions.** We reproduce a July cell in February with a heated enclosure, then repeat 30 runs per channel in the real heat in July.

#### 2. Why these methods

##### The DPX-2 fits the CP-210 only

The DPX-2 reads the pressure a plate loses. The same leak takes longer to lower the pressure in a larger plate, so the CP-480 reading is 15 times smaller than the CP-210 reading. Plate temperature also moves the pressure, and the DPX-2 has no reference plate to cancel that out.

**Table 2. January trial on the DPX-2: 30 runs of good plates for each part number, 10 runs with leak standard LS-07**

|                                                      | **CP-210**    | **CP-340**  | **CP-480**  |
|------------------------------------------------------|---------------|-------------|-------------|
| **Plate plus hose and fixture, mL**                  | 114           | 292         | 1,202       |
| **Your limit at the trial pressure, Pa/s**           | 5.84          | 2.27        | 0.39        |
| **LS-07 added, measured / calculated, Pa/s**         | 5.22 / 5.36   | 2.01 / 2.09 | 0.37 / 0.36 |
| **Scatter of good plates, standard deviation, Pa/s** | 0.20          | 0.17        | 0.20        |
| **Reading shift for 1 C of plate temperature, Pa/s** | 2.2           | 1.4         | 0.9         |
| **6 x repeatability, share of your limit**           | 17%           | 32%         | 291%        |
| **Room for a reject limit, plate within 0.5 C**      | Yes, 1.4 Pa/s | None        | None        |

The measured LS-07 readings match the calculation within 4%, so the volumes and the method are sound. A longer test does not help, because the scatter does not fall with time. In July the leak cell warms about 3 C an hour once the dock door opens at 6. Plates trail behind the air, gain pressure and hide a leak. Figure 1 shows the result.

(picture)

**Figure 1. Where good and leaking plates would read on the DPX-2 with the plate within 0.5 C of the cell.** Bars include 3.06 standard deviations of scatter and the allowances in section 3. They overlap on the CP-340 and CP-480, so no reject limit can separate them.

##### The HC-40 fits the CP-340 and CP-480, once the air is flushed out

Temperature and volume matter little here, because the HC-40 counts helium that leaves the plate. Eight good CP-480s read at most 0.065 x 10⁻³ mbar·L/s. Your limit at the test pressure is 3.2 x 10⁻³, about 50 times higher.

Figure 2 shows our January runs. With helium standard LH-02 at port A, where helium enters, the reading was 95% of the calculated value. The detector needs no correction factor. **With LH-02 at port B the reading fell to 29%, and one run to 16%.** The plate starts full of air, and the helium pushes that air along the single channel to port B. A leak there passes mostly air. A five-minute wait recovered only part of it.

(picture)

**Figure 2. Helium standard LH-02 on eight good CP-480s, January 14 and 15, stored recipe with no flush.**

The HC-40 has a flush step that sends helium in at port A and out at port B before the fill. The stored recipe skips it. We will switch it on. We have not yet run it, so it is the first thing we check on February 9, and every validation run at your limit has the standard at port B.

##### Plates must be dry

Two CP-340s taken from the line in January gained pressure on the DPX-2. Two CP-480s dripped water from port B when tipped. Water from proof and washing stays inside after our present dryer. On the DPX-2 the water evaporates and hides a leak. On either tester it can block a small leak path. We are adding a drying step (section 4), and we will show with real leaking plates that it works (block G).

#### 3. Equivalent reject limits

This is the basis asked for in SPR-0417 section 4.2. Flow through a leak near your limit is mainly viscous. A single path would be about 10 µm across, many times the distance a gas molecule travels between collisions. Viscous leakage goes as (P inside² - P outside²) / viscosity.

|                                                         | **CP-210, air**                       | **CP-340 and CP-480, helium**    |
|---------------------------------------------------------|---------------------------------------|----------------------------------|
| **Pressure, bar absolute**                              | 3.468 inside, 0.968 outside (Phoenix) | 2.40 inside, vacuum outside      |
| **Pressure term**                                       | (3.468² - 0.968²) / 3.0² = 1.232      | 2.40² / 3.0² = 0.640             |
| **Viscosity term**                                      | 19.6 / 18.2 = 1.077                   | 1, same gas                      |
| **Equivalent of 5.0 x 10⁻³**                            | 6.63 x 10⁻³ mbar·L/s = 0.393 sccm     | 3.20 x 10⁻³ mbar·L/s             |
| **As a reading**                                        | In 113.7 mL: 5.84 Pa/s                | 3.20 x 10⁻³ mbar·L/s             |
| **Lowest reading we expect from a plate at your limit** | 3.2 Pa/s                              | 2.1 x 10⁻³ mbar·L/s              |
| **Reject limit, share of equivalent**                   | **2.5 Pa/s**, 43%                     | **1.5 x 10⁻³ mbar·L/s**, 47%     |
| **Highest good reading we expect**                      | 1.8 Pa/s                              | 0.21 x 10⁻³ mbar·L/s, two plates |

The CP-340 print would allow 3.0 bar absolute. We use 2.40 bar for both plates, so that no recipe mix-up can overload a CP-480.

**What the lowest reading allows for.** CP-210: 10% for conversion, a 38 C cell, 2% on volume, low regulator pressure, a plate 0.5 C colder than the cell, and 3.06 standard deviations of scatter. HC-40: low fill pressure, a 45 C lid, 5% on the detector, 90% helium at port B after the flush, and the same 3.06 standard deviations.

**The conversion allowance.** Helium slips through a small path a little faster than the viscous formula says. For one to ten leak paths this lowers the air reading by 5 to 12%. For helium at 2.40 bar it works in our favor, and we take no credit for it.

**Leak standards.** A certificate value holds only at its own pressure, so we convert it the same way. LS-07 is certified at 0.262 sccm at 2.00 bar gauge and gives 0.361 sccm at our test, 92% of your limit. LH-02 is certified at 1.22 x 10⁻³ at 1.50 bar absolute and gives 3.12 x 10⁻³ at 2.40 bar, 98% of your limit. Both sit just under the limit, so rejecting them is the harder test. LS-11 works out at 138% and cannot prove rejection at the limit. We do not use it.

#### 4. The production test

##### Before the test

Proof (Op 70) is the last operation before the test that loads the plate. Wash 2 (Op 80) and Dryer 2 (Op 90) follow it. Nothing after the test loads the plate.

- **Dry (new Op 95), all plates.** On a rack after Dryer 2, port B lowest, blow air with a -40 C dew point from A to B for 5 minutes. Shut it off for 1 minute, then blow again. The plate is dry when the air leaving it has a dew point of -20 C or lower. We check the first plate of each rack. Cap both ports at once.

- **CP-210.** Rack in the leak cell for at least 45 minutes. A spare CP-210 with a thermocouple on its lid sits in each rack. The rack may be tested when that plate is within 0.5 C of the cell. Our cooling runs and the July log show plates inside that window more than 99% of the time after 45 minutes. The rest wait.

- **CP-340 and CP-480.** Cool for 20 minutes or until the lid is 45 C or below.

##### The test

- **DPX-2.** Remove caps, clamp, fill, isolate, settle 25 s, zero, test 20 s, vent. The low limit (pressure gain) is off as delivered. We switch it on.

- **HC-40.** Remove caps, connect both ports, pump the chamber below 0.1 mbar, flush 15 s, close the port B line, fill to 2.40 bar absolute, measure 10 s, vent. One recipe serves both plates, and the fill is locked at 2.45 bar absolute.

##### Start-of-shift check

| **Station**             | **Run**                                                                                        | **Must read**                                                                                                               |
|-------------------------|------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **DPX-2, each channel** | A known good CP-210, then the same plate type with LS-07 in line                               | Good plate: between -1.5 and 1.8 Pa/s. LS-07: within 10% of its validation mean                                             |
| **HC-40**               | A known good CP-480. Then two good CP-340s with LH-02 at port B of position 1, then position 2 | Good plate: below 0.2 x 10⁻³. LH-02: within 10% of its validation mean. A missed flush reads far lower and fails this check |

If a check fails, the station stops. Plates tested since the last good check are held and tested again once the station is right.

##### Failures and records

A plate that fails is re-tested once, after at least 30 minutes on the rack (CP-210) or a 2 minute dry air purge (HC-40). A plate that fails twice is scrapped or held for braze repair under a deviation you approve. After any HC-40 reading above 1 x 10⁻², the chamber runs empty until it reads 5 x 10⁻⁵ or less. We store the measured value with its unit, plate serial, station, date and time for 15 years, with the shift checks. Storage by serial will be in place on the HC-40 before releases start on April 6.

#### 5. Validation

##### Set-up checks, February 9

These confirm the settings. They are not validation data. If any check fails, we stop, revise this plan and send it to you before we go on.

- DPX-2 capped port: loss of 2 Pa or less in 60 s on each channel. LS-07 adds its calculated reading within 10%.

- HC-40 flush: LH-02 at port B reads at least 90% of its port A reading, on a CP-480 and on both CP-340 positions.

- HC-40 with the flush switched off: LH-02 at port B reads below the reject limit. This proves the shift check catches a missed flush.

- Drying: six plates straight from Dryer 2 reach a dew point of -20 C or lower within 5 minutes.

##### Validation runs, February 10 to 20

**Table 3. Validation blocks: 690 runs, in the order and on the days set in our run sheets**

| **Block**                                   | **CP-210 on DPX-2**                                     | **CP-340 on HC-40, pairs**           | **CP-480 on HC-40**                  | **Shows**                                     |
|---------------------------------------------|---------------------------------------------------------|--------------------------------------|--------------------------------------|-----------------------------------------------|
| **A Good plates, normal**                   | 30                                                      | 30 loads                             | 30                                   | Good plates pass                              |
| **B Standard at port A**                    |                                                         | 10                                   | 10                                   | Detector agrees with the certificate          |
| **C Leak at your limit, normal**            | 30 on each channel, LS-07                               | 30 at each position, LH-02 at port B | 30, LH-02 at port B                  | SPR-0417 5.1                                  |
| **D Leak at your limit, worst summer case** | 30, cell rising 28 to 36 C, plates colder than the cell | 30, lids 40 to 45 C, LH-02 at port B | 30, lids 40 to 45 C, LH-02 at port B | SPR-0417 5.2                                  |
| **E Good plates, worst summer case**        | 30, cell falling, plates warmer than the cell           |                                      |                                      | Good plates still pass                        |
| **F Gauge study**                           | 90, LS-07 in line                                       | 90, LH-02 at port B                  | 90, LH-02 at port B                  | SPR-0417 5.3                                  |
| **G Real leaking plates**                   | 5 dry, 5 after washing, plus 5 on the DPX-2             | 5 dry, 5 after washing               | 5 dry, 5 after washing               | Water does not hide a leak. The methods agree |
| **H Wet plates**                            | 5, no leak                                              |                                      |                                      | The gain limit catches them                   |

**Plates.** 30 production plates of each part number, taken through proof, wash, dryer and the new drying step. None sits overnight to dry out, which is how the January trial plates were treated. Before every helium run we blow dry air through the plate for 2 minutes, so leftover helium cannot make the flush look better than it is. Run order is shuffled.

**Summer.** The cell log for July 2025 runs from 27.6 to 37.7 C. In block D the enclosure climbs 3 C an hour, and at least 10 of the 30 runs must have the plate 0.3 C or more below the cell. In block E at least 10 must be 0.3 C or more above it. The HC-40 tests in vacuum, so the summer effect there is a hotter plate.

**Real leakers.** Five rejects of each part number from the water tank, chosen to leak between one and eight times your limit. We measure them dry on the HC-40, put them back through proof, wash, dryer and drying, and measure again.

##### What counts as a pass

| **Blocks**                         | **Pass rule, fixed now**                                                                                                                                                                                                                                                                                                                                                                                   |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C and D, each block on its own** | Mean x scale factor - k x standard deviation is at or above the reject limit, **and** all 30 runs are rejected. With k = 3.064 for 30 runs this shows with 95% confidence that at least 99% of such plates are rejected. The scale factor is 0.942 for LS-07 and 0.980 for LH-02. It treats each standard as if it were at the top of its uncertainty, so it never counts as a bigger leak than your limit |
| **A and E**                        | Mean + k x standard deviation is below the reject limit, and no run is rejected or reads as a gain                                                                                                                                                                                                                                                                                                         |
| **B**                              | Mean, less the good-plate mean, is within 10% of the calculated value                                                                                                                                                                                                                                                                                                                                      |
| **F**                              | Section 6                                                                                                                                                                                                                                                                                                                                                                                                  |
| **G**                              | All five of each part number are rejected after washing. Each HC-40 reading after washing is 80 to 125% of the dry reading. For the CP-210, the DPX-2 and HC-40 agree within 25% on average after conversion                                                                                                                                                                                               |
| **H**                              | All five read as a gain. If not, every production CP-210 gets the dew point check, not only the first in each rack                                                                                                                                                                                                                                                                                         |

The k rule needs readings that follow a normal distribution. We check each C and D block with the Anderson-Darling test at the 1% level. If a block fails that check, we extend it to 299 runs, and all 299 must be rejected. That gives the same confidence without the assumption.

##### Invalid runs and failed blocks

A run is invalid only for one of these reasons, noted at the time:

- wrong plate, program, recipe or standard, or the standard's valve in the wrong position

- pressure outside 2.48 to 2.52 bar gauge (DPX-2) or 2.35 to 2.45 bar absolute (HC-40)

- plate temperature outside the range set for the block

- loss of power, air or vacuum, or a fitting or seal leak confirmed by a separate check.

An odd reading, a jump or a pressure gain is a result and stays in. Invalid runs are kept, reported and repeated once. More than two in a block stops the work. If a block fails, we report it to you, find the cause and agree the next step before any repeat. Apart from the 299-run rule above, we never add runs to rescue a block.

#### 6. Gauge study

Ten plates (ten pairs for the CP-340), three operators, three trials, to the AIAG manual, with operators from both shifts. Every run carries the leak standard, so we measure the variation where the decision is made. Good plates have almost no leak, so a percentage of part variation would mean nothing. **We take the percentage as 6 x gauge standard deviation against the span from zero to the equivalent limit:** 5.84 Pa/s, or 3.2 x 10⁻³ mbar·L/s.

|                   | **Forecast from January**                                | **Accept**                                               |
|-------------------|----------------------------------------------------------|----------------------------------------------------------|
| **CP-210, DPX-2** | 17% from repeatability alone, 21% with plate differences | 10% or less, or up to 25% with your written agreement    |
| **CP-480, HC-40** | About 9%, from one operator with the standard at port A  | 10% or less. If higher, we come to you before the report |
| **CP-340, HC-40** | No data yet. We expect it close to the CP-480            | 10% or less. If higher, we come to you before the report |

We ask for the CP-210 agreement now because the variation comes from small temperature differences, and neither a longer test nor more practice reduces it. The reject limit at 43% of yours leaves room for it, and blocks C and D prove that directly.

#### 7. Schedule

| **Date, 2026**               | **Work**                                                          |
|------------------------------|-------------------------------------------------------------------|
| **By Fri Feb 6**             | Your written approval. No run starts before it                    |
| **Mon Feb 9**                | Set-up checks on both testers, and drying time                    |
| **Tue Feb 10, Wed Feb 11**   | CP-210: blocks A and C, then summer blocks D and E                |
| **Thu Feb 12, Fri Feb 13**   | CP-480: blocks A to D. CP-340 block B. Real leakers, dry          |
| **Mon Feb 16, Tue Feb 17**   | CP-340: blocks A, C and D. Real leakers after washing. Wet plates |
| **Wed Feb 18 to Fri Feb 20** | Gauge studies: CP-480, CP-340, CP-210                             |
| **Mon Feb 23**               | Held for repeats                                                  |
| **Wed Feb 25**               | Validation report with raw data to you                            |
| **Fri Feb 27**               | PPAP package                                                      |
| **Mon Apr 6**                | Q2 releases start                                                 |
| **July**                     | 30 runs per channel with LS-07 in the real summer cell            |

You are welcome at any of it. February 11 (summer cell) and February 12 (CP-480 at port B) show the most. SPR-0417 asks for two working days' notice, so for February 9 please tell us by February 5. Each day your approval moves past February 6 moves the runs by a day, and we hold only one day in reserve.

#### 8. Where each requirement is met

| **SPR-0417**   | **Requirement**                                | **Where**                                                                                                                                                                                |
|----------------|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.1, 4.2**   | Limit, equivalent limit and basis              | Section 3                                                                                                                                                                                |
| **4.3, 4.4**   | Every plate, after proof                       | Section 4. Sized on two shifts for our busiest quarter, 4,500 CP-210, 1,600 CP-340 and 800 CP-480 good plates a week                                                                     |
| **4.5**        | One re-test                                    | Section 4. Points 4 and 5 in section 1 need your agreement                                                                                                                               |
| **5.1**        | 95% confidence, 99% rejected, each part number | Section 5, block C                                                                                                                                                                       |
| **5.2**        | Conditions through the year                    | Section 5, blocks D, E and G, and the July repeat                                                                                                                                        |
| **5.3**        | Gauge study, 10%                               | Section 6. Point 3 in section 1 needs your agreement                                                                                                                                     |
| **5.4**        | Leak standards                                 | Palo Verde Metrology, ISO/IEC 17025, September 16, 2025. Uncertainty 4.0% (LS-07) and 4.6% (LH-02). Due again September 16, 2026. We will ask for calibration at our test pressures then |
| **5.5**        | Sizes, criteria and invalid runs fixed first   | Section 5                                                                                                                                                                                |
| **7.1 to 7.3** | Records, shift checks, change notice           | Section 4. We notify you before any change to method, gas, pressure, times, limit or fixture                                                                                             |

**Approval**

|                                                             | **Name**       | **Signature** | **Date** |
|-------------------------------------------------------------|----------------|---------------|----------|
| **Norvane Power Systems, Supplier Quality**                 | Charles Murray |               |          |
| **Deer Valley Thermal Products, Manufacturing Engineering** | Nicole Knight  |               |          |

## Norvane\_leak\_test\_workbook.xlsx

[Open the file](output/Norvane_leak_test_workbook.xlsx) · Excel workbook, 760 KB

**Sheet: Start here**

| Norvane leak test: calculations and run sheets |   |   |   |   |
|---|---|---|---|---|
| CP-210, CP-340, CP-480. SPR-0417 Rev C. January 27, 2026. Christian Silva |   |   |   |   |
| Settings the plan rests on (live) |   |   |   |   |
|   | CP-210 | CP-340 | CP-480 | Sheet |
| Tester | DPX-2, both channels | HC-40, two per load | HC-40, one per load |   |
| Gas and pressure | Air, 2.50 bar gauge | Helium, 2.40 bar abs | Helium, 2.40 bar abs | Inputs |
| Times | Settle 25 s, test 20 s | Flush 15 s, measure 10 s | Flush 15 s, measure 10 s | Inputs |
| Norvane limit at the test condition | 5.8356 | 0.0032 | 0.0032 | Limits. Pa/s, then mbar·L/s |
| Reject limit | 2.5 | 0.0015 | 0.0015 | Reject limits |
| Lowest reading expected from a plate at the limit | 3.1695 | 0.0021 | 0.0021 | Reject limits |
| Highest good reading expected | 1.8217 | 0.0002 | 0.0002 | Reject limits. CP-480 shown for two plates |
| Limit sits between them? | YES | YES | YES |   |
| Pressure across lid allowed? | OK | OK | OK | Limits |
| Could the DPX-2 do it? | YES | NO | NO | DPX-2 fit |
| Station load in the busiest quarter | 0.7958 | 0.9585 | 0.9585 | Capacity. CP-340 and CP-480 share the HC-40 |
| What is in here |   |   |   |   |
| Inputs | Every number used, with its source. Change the blue cells. |   |   |   |
| Limits | Norvane's limit and our leak standards converted to each test condition. |   |   |   |
| DPX-2 fit | Why CP-210 fits the DPX-2 and the other two do not. |   |   |   |
| HC-40 check | Answers to Wei's two questions. |   |   |   |
| Reject limits | How each reject limit was set. Sample size factors. |   |   |   |
| Capacity | Load by quarter, people and racks. |   |   |   |
| Validation plan | Blocks, run counts and pass rules. |   |   |   |
| How to run, Plate log | Lucas reads and fills these first. |   |   |   |
| Mon Feb 9 to Fri Feb 20 | Run sheets, one per day, in order. |   |   |   |
| Results, Gauge study, Leakers | Fill in from the run sheets and give the verdicts. |   |   |   |
| Normality, Feb 10 split | Helpers for Results. |   |   |   |
| Trial data, Cooling and warm data, Cell log | Source data behind the calculations. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue cells are inputs. Change one and every sheet follows. Nothing else in the workbook needs typing except the plate log and run sheets. |   |   |   |
| Norvane limit (SPR-0417 Rev C, 4.1) |   |   |   |
| Item | Value | Unit | Source or reason |
| Leak limit, helium | 0.005 | mbar·L/s | SPR-0417 4.1 |
| Reference inside pressure | 3 | bar abs | SPR-0417 4.1. Outside is vacuum |
| Reference temperature | 20 | C | SPR-0417 4.1 |
| Gases and units |   |   |   |
| Item | Value | Unit | Source or reason |
| Helium viscosity at 20 C | 19.6 | µPa·s | Handbook value |
| Air viscosity at 20 C | 18.2 | µPa·s | Handbook value |
| 1 sccm (20 C, 1013.25 mbar) | 0.0169 | mbar·L/s | Reference condition as stated on the certificates |
| Barometer in Phoenix | 0.968 | bar abs | Trial workbook, Read me sheet |
| Air leak temperature exponent | -0.7 |   | Pressure decay goes as 1/viscosity, about T^-0.7 |
| Helium leak temperature exponent | -1.67 |   | Helium molecules per second go as 1/(viscosity x T) |
| Leak standards (Palo Verde certificates, 2025-09-16) |   |   |   |
| Item | Value | Unit | Source or reason |
| LS-07, dry air | 0.262 | sccm | Cert 25-31877, at 2.00 bar gauge in, 1013 mbar out |
| LS-11, dry air | 0.395 | sccm | Cert 25-31878, same conditions |
| Air certificate inlet pressure | 2 | bar gauge | Both air certificates |
| Air certificate outlet pressure | 1.013 | bar abs | Both air certificates |
| LS-07 and LS-11 expanded uncertainty, k=2 | 0.04 |   | Certificates. SPR-0417 5.4 allows 5% |
| LH-02, helium | 0.0012 | mbar·L/s | Cert 25-31902, at 1.50 bar absolute in, vacuum out |
| LH-02 certificate inlet pressure | 1.5 | bar abs | Certificate |
| LH-02 expanded uncertainty, k=2 | 0.046 |   | Certificate |
| Plates (prints) |   |   |   |
| Item | Value | Unit | Source or reason |
| CP-210 internal volume | 62 | mL | Print note 4 |
| CP-210 largest pressure difference across lid | 4 | bar | Print note 7, testing included |
| CP-210 proof pressure | 3.75 | bar gauge | Print note 6 |
| CP-340 internal volume | 240 | mL | Print note 4 |
| CP-340 largest pressure difference across lid | 3.2 | bar | Print note 7, testing included |
| CP-340 proof pressure | 3 | bar gauge | Print note 6 |
| CP-480 internal volume | 1150 | mL | Print note 4 |
| CP-480 largest pressure difference across lid | 2.5 | bar | Print note 7, testing included |
| CP-480 proof pressure | 2.4 | bar gauge | Print note 6 |
| DPX-2, asset DVT-1188 |   |   |   |
| Item | Value | Unit | Source or reason |
| Volume inside the instrument, part side | 9 | mL | Equipment sheet |
| Hose length per channel | 3 | m | Equipment sheet, as installed |
| Hose inside diameter | 4 | mm | Equipment sheet, as installed |
| Fixture manifold and seals | 5 | mL | Equipment sheet |
| Volume added to the plate | 51.6991 | mL | Calculated |
| Trial and test pressure, CP-210 | 2.5 | bar gauge | Trial. Equals the maximum operating pressure |
| Trial pressure, CP-340 | 2.5 | bar gauge | Trial |
| Trial pressure, CP-480 | 2 | bar gauge | Trial |
| Pressure regulation | 0.02 | ± bar | Equipment sheet |
| Settle and test times looked at on the DPX-2 fit sheet |   |   |   |
| Item | Value | Unit | Source or reason |
| CP-210 settle (the plan setting) | 25 | s | Transient is gone by 25 s. Longer times do not cut the scatter |
| CP-210 test (the plan setting) | 20 | s | As above |
| CP-340 settle (comparison only) | 40 | s | Best case for CP-340 |
| CP-340 test (comparison only) | 40 | s |   |
| CP-480 settle (comparison only) | 60 | s | Longest the trial allows |
| CP-480 test (comparison only) | 60 | s |   |
| CP-210 settings proposed |   |   |   |
| Item | Value | Unit | Source or reason |
| High-loss reject limit | 2.5 | Pa/s | Set on the Reject limits sheet, midway between good and leaking |
| Low-loss (pressure gain) limit | -1.5 | Pa/s | Off by default on the DPX-2. Must be switched on |
| Plate to cell temperature window | 0.5 | ± C | Plate must be this close to cell temperature at the test |

… (49 more rows in the original file)

**Sheet: Limits**

| Limits and leak standards at the test conditions |   |   |   |   |
|---|---|---|---|---|
| Viscous flow: leak goes as (inside pressure² - outside pressure²) / gas viscosity. |   |   |   |   |
| 1. Norvane limit at each test condition |   |   |   |   |
|   | CP-210 on DPX-2 | CP-340 on HC-40 | CP-480 on HC-40 | How |
| Gas | Dry air | Helium | Helium |   |
| Inside pressure, bar abs | 3.468 | 2.4 | 2.4 | Gauge setting plus barometer for the DPX-2 |
| Outside pressure, bar abs | 0.968 | 0 | 0 | Chamber is below 0.1 mbar |
| Pressure term / reference | 1.2322 | 0.64 | 0.64 |   |
| Viscosity term | 1.0769 | 1 | 1 | Air is slightly less viscous than helium, so it leaks slightly faster |
| Equivalent limit, mbar·L/s | 0.0066 | 0.0032 | 0.0032 | SPR-0417 4.2 |
| Equivalent limit, sccm | 0.3929 |   |   |   |
| Test volume, mL | 113.699 |   |   | Plate plus instrument, hose and fixture |
| Equivalent limit, Pa/s | 5.8356 |   |   | Leak divided by volume. 1 mbar = 100 Pa |
| Pressure across the lid at top of regulation, bar | 2.52 | 2.45 | 2.45 |   |
| Print limit across the lid, bar | 4 | 3.2 | 2.5 |   |
| Lid check | OK | OK | OK | At the 3.0 bar reference pressure the CP-480 would see 3.0 bar against 2.5 allowed |
| 2. Leak standards at the test conditions |   |   |   |   |
|   | LS-07 (CP-210) | LS-11 (CP-210) | LH-02 (HC-40) | How |
| Certified value | 0.262 | 0.395 | 0.0012 | sccm for the air standards, mbar·L/s for helium |
| Pressure term, test / certificate | 1.3773 | 1.3773 | 2.56 | The tag value applies only at the certificate pressure |
| Expected at the test, sccm | 0.3609 | 0.544 |   |   |
| Expected at the test, mbar·L/s | 0.0061 | 0.0092 | 0.0031 |   |
| Expected added reading, Pa/s | 5.3597 | 8.0804 |   |   |
| Share of the Norvane limit | 0.9184 | 1.3847 | 0.976 | LS-07 sits just under the limit, so rejecting it is the harder test. LS-11 sits above and cannot prove rejection at the limit |
| Lowest limit it could stand for | 0.006 | 0.006 | 0.0032 | After the conversion allowance. Helium to helium needs none |
| Highest the standard could be | 0.0063 | 0.0096 | 0.0033 | Top of the certified uncertainty |
| Scale factor for the pass test | 0.9422 |   | 0.9795 | Readings are multiplied by this, so the standard never counts as a bigger leak than the limit |

**Sheet: DPX-2 fit**

| Which plates can the DPX-2 test? |   |   |   |   |
|---|---|---|---|---|
| Live from Lucas's trial at the settle and test times on Inputs. |   |   |   |   |
|   | CP-210 | CP-340 | CP-480 | How to read it |
| Test volume, mL | 113.699 | 291.699 | 1201.7 | Plate plus 52 mL of instrument, hose and fixture |
| Norvane limit at the trial pressure, Pa/s | 5.8356 | 2.2746 | 0.3919 | What a plate leaking at the limit adds to the reading |
| LS-07 expected, Pa/s | 5.3597 | 2.0891 | 0.36 | From the certificate, corrected to the trial pressure |
| LS-07 measured, Pa/s | 5.2225 | 2.0137 | 0.3666 | With LS-07 minus without. Agrees, so the volumes and the method are right |
| Good plates, mean, Pa/s | 0.116 | 0.0922 | 0.1424 | 30 runs each |
| Good plates, standard deviation, Pa/s | 0.2042 | 0.1699 | 0.1991 | About 0.2 for every plate. A longer test does not reduce it |
| Repeatability on the same plate, Pa/s | 0.1623 | 0.1212 | 0.1902 | 3 runs on each of 10 plates, pooled |
| 6 x repeatability / limit | 0.1669 | 0.3198 | 2.9123 | SPR-0417 5.3: 10% or less accepted, 10 to 30% by agreement, over 30% not allowed. One operator, rested plates |
| Reading shift per 1 C plate to cell, Pa/s | 2.16 | 1.41 | 0.8531 | Box oven runs. The DPX-2 reference side is capped inside, so nothing cancels this |
| 1 C as a share of the limit | 0.3701 | 0.6199 | 2.1766 |   |
| Highest good plate with the window on Inputs, Pa/s | 1.8217 | 1.3177 | 1.179 | Mean + temperature window + 3.06 standard deviations |
| Lowest plate at the limit with the same window, Pa/s | 3.2311 | 0.6988 | -0.7051 | Limit less conversion, volume and hot-cell allowances, window and scatter |
| Gap for a reject limit, Pa/s | 1.4094 | -0.6189 | -1.8841 | Must be above zero |
| Can it work through the year? | YES | NO | NO |   |
| Plate minus cell temperature, from the 2025 and 2026 cell log |   |   |   |   |
|   | CP-210 | CP-340 | CP-480 | How to read it |
| Rack time, min | 45 | 90 | 90 | CP-210 from Inputs, the others on the Cell log sheet |
| July: coldest plate against the cell, C | -0.4056 | -0.8031 | -0.9425 | Door 4 opens at 6 and the cell climbs about 3 C an hour. Plates trail behind and hide a leak |
| July: warmest plate against the cell, C | 0.5352 | 0.5794 | 0.9451 | Evening, as the cell cools. Adds a false loss |
| July: share of time inside the window | 0.9965 | 0.9365 | 0.8204 | Plates outside the window wait |
| January: share of time inside the window | 1 | 1 | 1 |   |
| July: worst leak-hiding shift / limit | 0.1501 | 0.4979 | 2.0514 | Over 100% means a plate at the limit could read zero |
| The two CP-340s that gained pressure (T091, T092) |   |   |   |   |
|   | 340-264017 | 340-264022 |   |   |
| Reading, Pa/s | -1.6975 | -1.0275 |   |   |
| Shift against good plates, Pa/s | -1.7897 | -1.1198 |   |   |
| Reading if the plate also leaked at the limit, Pa/s | 0.5771 | 1.2471 |   |   |
| These were real readings. The plates sat capped for two hours, and water evaporated into the dry test air. A wet plate leaking at the limit would have read less than half the limit. |   |   |   |   |

**Sheet: HC-40 check**

| What the HC-40 runs of January 14 and 15 show |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wei's data, uncorrected. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Start | Serial | Fill bar abs | Standard | At port | s after fill | Reading mbar·L/s | Note | Finding | Value | What it means |
| H01 | 2026-01-14 13:11 | 480-254118 | 2.468 | none | - | 10 | 0 |   | LH-02 tag value, at 1.50 bar absolute | 0.0012 |   |
| H02 | 2026-01-14 13:21 | 480-254162 | 2.468 | none | - | 10 | 0.0001 |   | LH-02 expected at the January fill pressure | 0.0033 | The tag does not apply at 2.468 bar |
| H03 | 2026-01-14 13:27 | 480-254207 | 2.468 | none | - | 10 | 0 |   | Good plates, no standard, mean | 0 | Background of a good CP-480 |
| H04 | 2026-01-14 13:35 | 480-254311 | 2.468 | none | - | 10 | 0 |   | Good plates, highest | 0.0001 |   |
| H05 | 2026-01-14 13:44 | 480-254386 | 2.468 | none | - | 10 | 0 |   | LH-02 at port A, mean less background | 0.0031 |   |
| H06 | 2026-01-14 13:53 | 480-254452 | 2.468 | none | - | 10 | 0 |   | Port A reading / expected | 0.9501 | The detector is right. It needs no factor |
| H07 | 2026-01-14 14:03 | 480-254519 | 2.468 | none | - | 10 | 0.0001 |   | Standard deviation, port A | 0 |   |
| H08 | 2026-01-14 14:11 | 480-254603 | 2.468 | none | - | 10 | 0 |   | 6 x that / limit at the January pressure | 0.0861 | First look at gauge variation. One operator |
| H09 | 2026-01-14 14:17 | 480-254118 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   | LH-02 at port B, 10 s after fill, mean | 0.0009 | Same standard, far end of one long channel |
| H10 | 2026-01-14 14:23 | 480-254162 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   | Port B reading / expected | 0.2855 | The plate starts full of air. Helium from port A pushes that air to port B, so a leak there passes mostly air |
| H11 | 2026-01-14 14:31 | 480-254207 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   | Port B, lowest / expected | 0.1581 | The stored recipe would pass a plate leaking at the limit near port B |
| H12 | 2026-01-14 14:40 | 480-254311 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   | Port B, after 5 minutes, mean | 0.0013 | Helium mixes in slowly. Waiting is not a fix |
| H13 | 2026-01-14 14:48 | 480-254386 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   | Highest port B reading at 10 s, at the plan fill pressure | 0.0013 | Below the reject limit, so the start-of-shift check at port B also catches a failed flush |
| H14 | 2026-01-14 14:53 | 480-254452 | 2.468 | LH-02 | A (fill end) | 10 | 0.0031 |   | January fill at top of regulation, bar across lid | 2.518 | Print allows 2.5 bar. Check the flatness of the eight plates before they ship |
| H15 | 2026-01-14 14:59 | 480-254519 | 2.468 | LH-02 | A (fill end) | 10 | 0.0032 |   |   |   |   |
| H16 | 2026-01-14 15:09 | 480-254603 | 2.468 | LH-02 | A (fill end) | 10 | 0.0031 |   |   |   |   |
| H17 | 2026-01-15 12:45 | 480-254118 | 2.468 | LH-02 | B (far end) | 10 | 0.0009 |   |   |   |   |
| H18 | 2026-01-15 12:53 | 480-254162 | 2.468 | LH-02 | B (far end) | 10 | 0.0006 |   |   |   |   |
| H19 | 2026-01-15 12:59 | 480-254207 | 2.468 | LH-02 | B (far end) | 10 | 0.0005 |   |   |   |   |
| H20 | 2026-01-15 13:04 | 480-254311 | 2.468 | LH-02 | B (far end) | 10 | 0.0013 |   |   |   |   |
| H21 | 2026-01-15 13:12 | 480-254386 | 2.468 | LH-02 | B (far end) | 10 | 0.001 |   |   |   |   |
| H22 | 2026-01-15 13:18 | 480-254452 | 2.468 | LH-02 | B (far end) | 10 | 0.0012 |   |   |   |   |
| H23 | 2026-01-15 13:26 | 480-254519 | 2.468 | LH-02 | B (far end) | 10 | 0.0011 |   |   |   |   |
| H24 | 2026-01-15 13:36 | 480-254603 | 2.468 | LH-02 | B (far end) | 10 | 0.0009 |   |   |   |   |
| H25 | 2026-01-15 13:41 | 480-254207 | 2.468 | LH-02 | B (far end) | 10 | 0.001 |   |   |   |   |
| H26 | 2026-01-15 13:46 | 480-254207 | 2.468 | LH-02 | B (far end) | 300 | 0.0014 | same fill as run above, left on |   |   |   |
| H27 | 2026-01-15 13:56 | 480-254452 | 2.468 | LH-02 | B (far end) | 10 | 0.0008 |   |   |   |   |
| H28 | 2026-01-15 14:02 | 480-254452 | 2.468 | LH-02 | B (far end) | 300 | 0.0012 | same fill as run above, left on |   |   |   |

**Sheet: Reject limits**

| Reject limits |   |   |   |
|---|---|---|---|
| Each limit has to sit above the highest good plate and below the lowest reading from a plate at the Norvane limit. |   |   |   |
| CP-210 on the DPX-2, Pa/s |   |   |   |
| Step | Factor or shift | Running value | Why |
| Equivalent limit at 20 C |   | 5.8356 | Limits sheet |
| Conversion from helium to air | 0.9 | 5.2521 | Inputs |
| Hot cell | 0.9591 | 5.0375 | Air is more viscous at 38 C |
| Volume | 0.98 | 4.9367 | Inputs |
| Pressure at low end of regulation | 0.9875 | 4.8752 |   |
| Plate colder than the cell by the window | -1.08 | 3.7952 | A cold plate gains pressure and hides the leak |
| Scatter, 3.06 standard deviations | -0.6257 | 3.1695 | Factor for 95% confidence of 99%, n = 30 |
| Lowest reading from a plate at the limit |   | 3.1695 |   |
| Highest good plate, warm by the window |   | 1.8217 | Mean + window + scatter |
| Reject limit proposed |   | 2.5 | Midway, rounded |
| Margin to the leaking plate / to the good plate | 0.6695 | 0.6783 | Both must be above zero |
| Reject limit as a share of the Norvane limit |   | 0.4284 |   |
| Loss in Pa over the test time |   | 50 | If the program is set in Pa |
| Lowest good plate, cold by the window |   | -1.5897 | Low-loss limit sits here. Any reading below it means a cold or wet plate |
| CP-340 and CP-480 on the HC-40, mbar·L/s of helium |   |   |   |
| Step | Factor or shift | Running value | Why |
| Equivalent limit at the fill pressure |   | 0.0032 | Limits sheet |
| Fill at low end of regulation | 0.9588 | 0.0031 |   |
| Hot plate | 0.8723 | 0.0027 | Lid at the hottest allowed |
| Detector and standard | 0.95 | 0.0025 | Inputs |
| Helium share at the far port after the flush | 0.9 | 0.0023 | Checked on February 9 before validation starts |
| Scatter, 3.06 standard deviations | -0.0001 | 0.0021 | January port A runs |
| Lowest reading from a plate at the limit |   | 0.0021 |   |
| Highest good load, two plates |   | 0.0002 | Two plates at the 95/99 upper bound, n = 8. No flush in these runs |
| Reject limit proposed |   | 0.0015 | Nearer the good plates would risk stopping on background helium |
| Room above and below | 0.0006 | 0.0013 | Both must be above zero |
| Reject limit as a share of the equivalent limit |   | 0.4688 |   |
| Sample size factors |   |   |   |
| Runs n | k, one-sided 95% / 99% |   |   |
| 8 | 4.354 |   | Exact values from the noncentral t distribution. A block passes when mean - k x s is at or above the reject limit. |
| 10 | 3.981 |   |   |
| 11 | 3.852 |   | Runs needed if passed on counts alone, no misses: |
| 12 | 3.747 |   | 299 |
| 13 | 3.659 |   |   |
| 14 | 3.585 |   |   |
| 15 | 3.52 |   |   |
| 16 | 3.464 |   |   |
| 17 | 3.414 |   |   |
| 18 | 3.37 |   |   |
| 19 | 3.331 |   |   |
| 20 | 3.295 |   |   |
| 21 | 3.263 |   |   |
| 22 | 3.233 |   |   |
| 23 | 3.206 |   |   |
| 24 | 3.181 |   |   |
| 25 | 3.158 |   |   |
| 26 | 3.136 |   |   |
| 27 | 3.116 |   |   |
| 28 | 3.098 |   |   |
| 29 | 3.08 |   |   |
| 30 | 3.064 |   |   |
| 31 | 3.048 |   |   |
| 32 | 3.034 |   |   |
| 33 | 3.02 |   |   |
| 34 | 3.007 |   |   |
| 35 | 2.995 |   |   |

… (5 more rows in the original file)

**Sheet: Capacity**

| Capacity by quarter |   |   |   |   |   |
|---|---|---|---|---|---|
| Good plates per week from the Demand sheet. Every plate is tested once, and every failure once more. |   |   |   |   |   |
| Time available, seconds per week |   |   |   |   |   |
|   | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | How |
| One HC-40, or one DPX-2 channel | 229500 | 229500 | 229500 | 229500 | Two shifts assumed for Q1 too. The shift plan starts in Q2 |
| CP-210 on the DPX-2, two channels |   |   |   |   |   |
|   | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | How |
| First tests | 1536.89 | 3073.77 | 4610.66 | 4610.66 |   |
| Re-tests | 51.8852 | 103.77 | 155.656 | 155.656 | All true rejects plus the re-test allowance |
| Seconds needed, both channels | 123787 | 244533 | 365280 | 365280 | Includes start-of-shift checks |
| Load on the DPX-2 | 0.2697 | 0.5328 | 0.7958 | 0.7958 |   |
| CP-480, one per load, and CP-340, two per load, on the HC-40 |   |   |   |   |   |
|   | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | How |
| Cycle, one plate, s | 115 | 115 | 115 | 115 | Equipment sheet steps 1 to 7, flush included |
| Cycle, CP-340 load, s | 130 | 130 | 130 | 130 |   |
| CP-480 cycles | 211.836 | 476.631 | 847.344 | 847.344 |   |
| CP-340 first-test loads | 256.147 | 512.295 | 819.672 | 819.672 |   |
| Share of CP-340 loads that fail | 0.0664 | 0.0664 | 0.0664 | 0.0664 | Either plate can fail the load |
| CP-340 single re-tests | 34.0063 | 68.0126 | 108.82 | 108.82 | Both plates of a failed load are re-tested alone |
| Seconds needed | 65021.1 | 132682 | 219966 | 219966 | Includes start-of-shift checks |
| Load on the HC-40 | 0.2833 | 0.5781 | 0.9585 | 0.9585 | Above about 95% there is no room to catch up after a stop |
| Spare hours per week on two shifts | 45.6886 | 26.8938 | 2.6483 | 2.6483 |   |
| Longest flush that still fits, s | 324.177 | 104.074 | 20.2794 | 20.2794 | If the February 9 check needs a longer flush than this, we need third-shift hours |
| Ways to split the plates that do not fit |   |   |   |   |   |
|   | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | How |
| All three on the DPX-2 | 0.4961 | 1.0078 | 1.5915 | 1.5915 | Times on Inputs. It also fails on accuracy for the two larger plates |
| CP-210 and CP-340 on the DPX-2 | 0.407 | 0.8074 | 1.2352 | 1.2352 |   |
| CP-340 and CP-480 on the HC-40, one at a time | 0.3866 | 0.7846 | 1.2888 | 1.2888 | Enough until the end of Q2 |
| All three on the HC-40, small plates two at a time | 0.7186 | 1.4487 | 2.2643 | 2.2643 | First tests only for CP-210 |
| People and racks at that rate |   |   |   |   |   |
|   | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | How |
| Operator on the DPX-2, share of a shift | 0.1385 | 0.2769 | 0.4154 | 0.4154 | 12 s to load, 8 s to unload |
| Operator on the HC-40, share of a shift | 0.102 | 0.2131 | 0.3553 | 0.3553 | Load, connect and unload |
| Both stations with one operator | 0.2405 | 0.49 | 0.7707 | 0.7707 | No time for temperature checks or walking. Plan one person per station from Q3 |
| All plates per running hour | 36.5521 | 73.9349 | 114.641 | 114.641 |   |
| Purge positions needed | 5 | 9 | 14 | 14 | Purge rack after Dryer 2 |
| CP-210 rack places in the leak cell | 19 | 38 | 57 | 57 |   |
| CP-340 and CP-480 cooling places at the HC-40 | 4 | 9 | 14 | 14 |   |
| Busiest quarter |   |   |   |   |   |
| DPX-2 load, highest quarter | 0.7958 |   |   |   |   |
| HC-40 load, highest quarter | 0.9585 |   |   |   |   |

**Sheet: Validation plan**

| Validation plan |   |   |   |   |   |
|---|---|---|---|---|---|
| Every block, its runs and its pass rule. Same as section 5 of the plan. |   |   |   |   |   |
| Plate | Block | Day | What we run | Runs | Pass rule |
| CP-210 | A | Tue Feb 10 | Good plates, normal cell, both channels | 30 | Mean + k x s below the reject limit, and no run outside the limits |
| CP-210 | C1 | Tue Feb 10 | LS-07 on channel 1, normal cell | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-210 | C2 | Tue Feb 10 | LS-07 on channel 2, normal cell | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-210 | D | Wed Feb 11 | LS-07, cell rising from 28 to 36 C | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-210 | E | Wed Feb 11 | Good plates, cell falling from 36 C | 30 | Mean + k x s below the reject limit, and no run outside the limits |
| CP-210 | G | Tue Feb 17 | Five real leakers on the DPX-2 after the wash route | 5 | All five rejected. HC-40 reading after washing is 80 to 125% of the dry reading |
| CP-210 | H | Tue Feb 17 | Five wet plates, no leak | 5 | All five read GAIN. If not, every CP-210 gets a dew point check |
| CP-210 | F | Fri Feb 20 | Gauge study, 10 x 3 x 3 | 90 | Same measure. Over 10% and up to 25% passes with Norvane's written agreement |
| CP-340 | A | Mon Feb 16 | Two good plates per load | 30 | Mean + k x s below the reject limit, and no run outside the limits |
| CP-340 | B | Fri Feb 13 | LH-02 at port A | 10 | Within 10% of the expected value |
| CP-340 | C1 | Mon Feb 16 | LH-02 at port B, position 1 | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-340 | C2 | Tue Feb 17 | LH-02 at port B, position 2 | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-340 | D | Tue Feb 17 | LH-02 at port B, lids 40 to 45 C | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-340 | F | Thu Feb 19 | Gauge study, 10 pairs x 3 x 3 | 90 | 6 x gauge standard deviation / equivalent limit: 10% or less |
| CP-480 | A | Thu Feb 12 | Good plates | 30 | Mean + k x s below the reject limit, and no run outside the limits |
| CP-480 | B | Thu Feb 12 | LH-02 at port A | 10 | Within 10% of the expected value |
| CP-480 | C | Thu Feb 12 | LH-02 at port B | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-480 | D | Fri Feb 13 | LH-02 at port B, lids 40 to 45 C | 30 | Mean x scale factor - k x s at or above the reject limit, and no run accepted. k = 3.064 at 30 runs |
| CP-480 | F | Wed Feb 18 | Gauge study, 10 x 3 x 3 | 90 | 6 x gauge standard deviation / equivalent limit: 10% or less |
| All | G-dry | Fri Feb 13 | 15 real leakers, dry, HC-40, one at a time | 15 | No pass rule. Swap any plate outside 3.2E-03 to 2.5E-02 mbar·L/s |
| All | G-wet | Tue Feb 17 | Same 15 after proof, Wash 2, Dryer 2 and purge | 15 | All five rejected. HC-40 reading after washing is 80 to 125% of the dry reading |
|   |   |   | Validation runs | 690 |   |
|   |   |   | Set-up checks on Feb 9 | 51 |   |

**Sheet: How to run**

| How to run the sheets |   |
|---|---|
| For Lucas. Read once before February 9. |   |
| Order |   |
|   | Work down each day sheet in the order printed. The order is shuffled on purpose. |
|   | Run numbers R001 onward are the record. Write the serial of each plate in the Plate log once, against its plate code. |
| What to write for every run |   |
|   | Start time, cell temperature, plate temperature, the pressure on the panel, and the reading with its sign. A gain is a minus number. |
|   | HC-40 cell temperature is the air beside the chamber. Plate temperature is the lid, read just before the chamber closes. |
| DPX-2 settings for CP-210 |   |
|   | 2.5 bar gauge. Settle 25 s, test 20 s. High limit 2.5 Pa/s. Low limit -1.5 Pa/s, switched on. Reading in Pa/s. Flow display stays off. |
|   | Take the caps off at the fixture. Plate within 0.5 C of the cell. At least 45 minutes on the rack. |
| HC-40 settings, recipe R240, for CP-340 and CP-480 |   |
|   | 2.40 bar absolute. Flush ON, 15 s. Measure 10 s. Reject 1.5E-03. Never go above 2.45 bar absolute: the CP-480 lid takes a set above 2.5. |
|   | No factor on the detector. LH-02 should read about 3.1E-03 at this pressure, not the 1.22E-03 on its tag. |
|   | Between helium runs on a plate, 2 minutes of dry air from A to B. |
| When a run is invalid |   |
|   | Wrong plate, program, recipe or standard. Standard valve in the wrong position. Pressure outside 2.48 to 2.52 bar gauge (DPX-2) or 2.35 to 2.45 bar absolute (HC-40). |
|   | Plate more than 0.5 C from the cell at the start (DPX-2), or lid outside the block's range (HC-40). Power, air or vacuum lost during the run. |
|   | A loose fitting or seal, but only if a capped-port or bubble check finds the leak. |
|   | Nothing else. An odd reading, a gain or a jump is a result. Mark the run N, keep the reading, give the reason, and repeat it on a spare line. |
| When to stop and call |   |
|   | More than two invalid runs in one block. Any LS-07 or LH-02 run that reads ACCEPT. Any bare plate that reads REJECT. |
|   | A start-of-day check that fails: capped port over 2 Pa in 60 s, or empty chamber over 5E-05. |

**Sheet: Plate log**

| Plate log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line per plate code. These plates stay out of stock until the report is accepted, then get one normal production test before they ship. |   |   |   |   |   |   |   |   |   |
| Plate code | Serial | Through Op 95 on | Dew point C | Note | Plate code | Serial | Through Op 95 on | Dew point C | Note |
| 210-01 |   |   |   |   | 340-01 |   |   |   |   |
| 210-02 |   |   |   |   | 340-02 |   |   |   |   |
| 210-03 |   |   |   |   | 340-03 |   |   |   |   |
| 210-04 |   |   |   |   | 340-04 |   |   |   |   |
| 210-05 |   |   |   |   | 340-05 |   |   |   |   |
| 210-06 |   |   |   |   | 340-06 |   |   |   |   |
| 210-07 |   |   |   |   | 340-07 |   |   |   |   |
| 210-08 |   |   |   |   | 340-08 |   |   |   |   |
| 210-09 |   |   |   |   | 340-09 |   |   |   |   |
| 210-10 |   |   |   |   | 340-10 |   |   |   |   |
| 210-11 |   |   |   |   | 340-11 |   |   |   |   |
| 210-12 |   |   |   |   | 340-12 |   |   |   |   |
| 210-13 |   |   |   |   | 340-13 |   |   |   |   |
| 210-14 |   |   |   |   | 340-14 |   |   |   |   |
| 210-15 |   |   |   |   | 340-15 |   |   |   |   |
| 210-16 |   |   |   |   | 340-16 |   |   |   |   |
| 210-17 |   |   |   |   | 340-17 |   |   |   |   |
| 210-18 |   |   |   |   | 340-18 |   |   |   |   |
| 210-19 |   |   |   |   | 340-19 |   |   |   |   |
| 210-20 |   |   |   |   | 340-20 |   |   |   |   |
| 210-21 |   |   |   |   | 340-21 |   |   |   |   |
| 210-22 |   |   |   |   | 340-22 |   |   |   |   |
| 210-23 |   |   |   |   | 340-23 |   |   |   |   |
| 210-24 |   |   |   |   | 340-24 |   |   |   |   |
| 210-25 |   |   |   |   | 340-25 |   |   |   |   |
| 210-26 |   |   |   |   | 340-26 |   |   |   |   |
| 210-27 |   |   |   |   | 340-27 |   |   |   |   |
| 210-28 |   |   |   |   | 340-28 |   |   |   |   |
| 210-29 |   |   |   |   | 340-29 |   |   |   |   |
| 210-30 |   |   |   |   | 340-30 |   |   |   |   |
| 210-X1 |   |   |   |   | 340-X1 |   |   |   |   |
| 210-X2 |   |   |   |   | 340-X2 |   |   |   |   |
| 210-X3 |   |   |   |   | 340-X3 |   |   |   |   |
| 210-X4 |   |   |   |   | 340-X4 |   |   |   |   |
| 210-X5 |   |   |   |   | 340-X5 |   |   |   |   |
| 210-W1 |   |   |   |   | 340-Wa |   |   |   |   |
| 210-W2 |   |   |   |   | 340-Wb |   |   |   |   |
| 210-W3 |   |   |   |   | 480-X1 |   |   |   |   |
| 210-W4 |   |   |   |   | 480-X2 |   |   |   |   |
| 210-W5 |   |   |   |   | 480-X3 |   |   |   |   |
| 210-Wa |   |   |   |   | 480-X4 |   |   |   |   |
| 210-Wb |   |   |   |   | 480-X5 |   |   |   |   |
| 480-01 |   |   |   |   | 480-Wa |   |   |   |   |
| 480-02 |   |   |   |   | 480-Wb |   |   |   |   |
| 480-03 |   |   |   |   | Operator A | Lucas Edwards |   |   |   |
| 480-04 |   |   |   |   | Operator B |   |   |   |   |
| 480-05 |   |   |   |   | Operator C |   |   |   |   |
| 480-06 |   |   |   |   |   |   |   |   |   |
| 480-07 |   |   |   |   |   |   |   |   |   |
| 480-08 |   |   |   |   |   |   |   |   |   |
| 480-09 |   |   |   |   |   |   |   |   |   |
| 480-10 |   |   |   |   |   |   |   |   |   |
| 480-11 |   |   |   |   |   |   |   |   |   |
| 480-12 |   |   |   |   |   |   |   |   |   |
| 480-13 |   |   |   |   |   |   |   |   |   |
| 480-14 |   |   |   |   |   |   |   |   |   |
| 480-15 |   |   |   |   |   |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Mon Feb 9**

| Monday, February 9, 2026: Set-up checks. No validation runs today |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Before 7:30: rack plates 210-01 to 210-06 in the leak cell, purged and capped. Have six plates (two of each) tagged wet: take them straight from Dryer 2, not purged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both testers must pass every check below before any validation run on Tuesday. If one fails, stop and call Christian. Do not change a setting yourself. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HC-40: Wei runs the panel with you today. Between helium runs, blow dry air through the plate from A to B for 2 minutes so it starts full of air again. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill in the yellow cells. Write N under Valid only for a reason listed on the How to run sheet, and keep the reading. The grey columns fill themselves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Block | Station | Load pos. | Plate 1 | Plate 2 | Standard | Where | Oper-ator | Trial or time | Start time | Cell C | Plate C | Pressure set, read on panel | Reading | Unit |
| Block S1.  DPX-2 capped port, 2.5 bar g, settle 25 s, test 60 s. Write the loss in Pa.   Pass: 2 Pa or less on each channel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R001 | S1 | DPX-2 ch 1 |   | capped |   | none |   | A |   |   |   |   |   |   | Pa |
| R002 | S1 | DPX-2 ch 2 |   | capped |   | none |   | A |   |   |   |   |   |   | Pa |
| Block S2.  DPX-2 volume check. Six plates bare, then the same six with LS-07 open at the tee. Leave each plate 30 minutes between its two runs.   Pass: LS-07 adds its expected reading within 10% on each channel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R003 | S2 | DPX-2 ch 1 |   | 210-01 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R004 | S2 | DPX-2 ch 1 |   | 210-02 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R005 | S2 | DPX-2 ch 1 |   | 210-03 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R006 | S2 | DPX-2 ch 2 |   | 210-04 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R007 | S2 | DPX-2 ch 2 |   | 210-05 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R008 | S2 | DPX-2 ch 2 |   | 210-06 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R009 | S2 | DPX-2 ch 1 |   | 210-01 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R010 | S2 | DPX-2 ch 1 |   | 210-02 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R011 | S2 | DPX-2 ch 1 |   | 210-03 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R012 | S2 | DPX-2 ch 2 |   | 210-04 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R013 | S2 | DPX-2 ch 2 |   | 210-05 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R014 | S2 | DPX-2 ch 2 |   | 210-06 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| Block S3.  HC-40 empty chamber, recipe R240, both outlets capped.   Pass: 5E-05 or less. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R015 | S3 | HC-40 |   | empty |   | none |   | A |   |   |   |   |   |   | mbar·L/s |
| Block S4.  HC-40 flush check, CP-480, flush 15 s.   Pass: port B mean is 90% of port A mean or more, and no port B run under 85%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R016 | S4 | HC-40 | 1 | 480-01 |   | LH-02 | port A | A |   |   |   |   |   |   | mbar·L/s |
| R017 | S4 | HC-40 | 1 | 480-01 |   | LH-02 | port A | A |   |   |   |   |   |   | mbar·L/s |
| R018 | S4 | HC-40 | 1 | 480-01 |   | LH-02 | port A | A |   |   |   |   |   |   | mbar·L/s |
| R019 | S4 | HC-40 | 1 | 480-01 |   | LH-02 | port B | A |   |   |   |   |   |   | mbar·L/s |
| R020 | S4 | HC-40 | 1 | 480-02 |   | LH-02 | port B | A |   |   |   |   |   |   | mbar·L/s |
| R021 | S4 | HC-40 | 1 | 480-03 |   | LH-02 | port B | A |   |   |   |   |   |   | mbar·L/s |
| R022 | S4 | HC-40 | 1 | 480-01 |   | LH-02 | port B | A |   |   |   |   |   |   | mbar·L/s |
| R023 | S4 | HC-40 | 1 | 480-02 |   | LH-02 | port B | A |   |   |   |   |   |   | mbar·L/s |
| spare | S4 | HC-40 | 1 |   |   | LH-02 | port A |   |   |   |   |   |   |   | mbar·L/s |
| spare | S4 | HC-40 | 1 |   |   | LH-02 | port A |   |   |   |   |   |   |   | mbar·L/s |
| spare | S4 | HC-40 | 1 |   |   | LH-02 | port A |   |   |   |   |   |   |   | mbar·L/s |
| Block S5.  Same plate with the flush switched off. This shows that the daily check catches a missed flush.   Pass: both read below the reject limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R024 | S5 | HC-40 | 1 | 480-03 |   | LH-02 | port B | A | no flush |   |   |   |   |   | mbar·L/s |
| R025 | S5 | HC-40 | 1 | 480-01 |   | LH-02 | port B | A | no flush |   |   |   |   |   | mbar·L/s |
| Block S6.  HC-40 flush check, two CP-340s in the load.   Pass: each position at port B is 90% of the port A mean or more. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R026 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 1 port A | A |   |   |   |   |   |   | mbar·L/s |
| R027 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 1 port A | A |   |   |   |   |   |   | mbar·L/s |
| R028 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 1 port B | A |   |   |   |   |   |   | mbar·L/s |
| R029 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 1 port B | A |   |   |   |   |   |   | mbar·L/s |
| R030 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 1 port B | A |   |   |   |   |   |   | mbar·L/s |
| R031 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 2 port B | A |   |   |   |   |   |   | mbar·L/s |
| R032 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 2 port B | A |   |   |   |   |   |   | mbar·L/s |
| R033 | S6 | HC-40 | both | 340-01 | 340-02 | LH-02 | pos 2 port B | A |   |   |   |   |   |   | mbar·L/s |
| spare | S6 | HC-40 | both |   |   | LH-02 |   |   |   |   |   |   |   |   | mbar·L/s |
| spare | S6 | HC-40 | both |   |   | LH-02 |   |   |   |   |   |   |   |   | mbar·L/s |
| spare | S6 | HC-40 | both |   |   | LH-02 |   |   |   |   |   |   |   |   | mbar·L/s |
| Block S7.  Purge time. Purge for the time shown, shut off 1 minute, purge again and write the highest dew point in C.   Pass: -20 C or drier at 5 min on all six. If not, we set a longer time before Tuesday. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R034 | S7 | Purge rack |   | 480-Wa |   | none |   | A | 3 min |   |   |   |   |   | C dew |
| R035 | S7 | Purge rack |   | 480-Wa |   | none |   | A | 5 min |   |   |   |   |   | C dew |
| R036 | S7 | Purge rack |   | 480-Wa |   | none |   | A | 8 min |   |   |   |   |   | C dew |
| R037 | S7 | Purge rack |   | 480-Wb |   | none |   | A | 3 min |   |   |   |   |   | C dew |
| R038 | S7 | Purge rack |   | 480-Wb |   | none |   | A | 5 min |   |   |   |   |   | C dew |
| R039 | S7 | Purge rack |   | 480-Wb |   | none |   | A | 8 min |   |   |   |   |   | C dew |
| R040 | S7 | Purge rack |   | 340-Wa |   | none |   | A | 3 min |   |   |   |   |   | C dew |
| R041 | S7 | Purge rack |   | 340-Wa |   | none |   | A | 5 min |   |   |   |   |   | C dew |

… (11 more rows and more columns in the original file)

**Sheet: Tue Feb 10**

| Tuesday, February 10, 2026: CP-210 on the DPX-2, normal cell |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plates 210-01 to 210-30: production plates through Ops 70 to 95 on Monday, purged, capped and racked in the leak cell 45 minutes or more. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-07 goes on one channel at a time. Runs on the other channel can overlap. Leave a plate 30 minutes before it runs again. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate must be within 0.5 C of the cell when you start. If not, wait. Do not set a run aside because it looks odd. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill in the yellow cells. Write N under Valid only for a reason listed on the How to run sheet, and keep the reading. The grey columns fill themselves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Block | Station | Load pos. | Plate 1 | Plate 2 | Standard | Where | Oper-ator | Trial or time | Start time | Cell C | Plate C | Pressure set, read on panel | Reading | Unit |
| Block A, C1, C2.  Good plates (A), LS-07 on channel 1 (C1), LS-07 on channel 2 (C2), interleaved.   Every LS-07 run should read REJECT and every bare run ACCEPT. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R052 | C1 | DPX-2 ch 1 |   | 210-22 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R053 | A | DPX-2 ch 2 |   | 210-23 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R054 | C1 | DPX-2 ch 1 |   | 210-09 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R055 | A | DPX-2 ch 2 |   | 210-19 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R056 | C1 | DPX-2 ch 1 |   | 210-08 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R057 | A | DPX-2 ch 2 |   | 210-15 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R058 | C1 | DPX-2 ch 1 |   | 210-04 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R059 | A | DPX-2 ch 2 |   | 210-01 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R060 | C1 | DPX-2 ch 1 |   | 210-29 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R061 | A | DPX-2 ch 2 |   | 210-12 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R062 | C1 | DPX-2 ch 1 |   | 210-11 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R063 | A | DPX-2 ch 2 |   | 210-27 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R064 | C1 | DPX-2 ch 1 |   | 210-25 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R065 | A | DPX-2 ch 2 |   | 210-10 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R066 | C1 | DPX-2 ch 1 |   | 210-16 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R067 | A | DPX-2 ch 2 |   | 210-13 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R068 | C1 | DPX-2 ch 1 |   | 210-18 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R069 | A | DPX-2 ch 2 |   | 210-02 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R070 | C1 | DPX-2 ch 1 |   | 210-05 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R071 | A | DPX-2 ch 2 |   | 210-03 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R072 | C1 | DPX-2 ch 1 |   | 210-14 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R073 | A | DPX-2 ch 2 |   | 210-24 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R074 | C1 | DPX-2 ch 1 |   | 210-07 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R075 | A | DPX-2 ch 2 |   | 210-28 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R076 | C1 | DPX-2 ch 1 |   | 210-06 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R077 | A | DPX-2 ch 2 |   | 210-26 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R078 | C1 | DPX-2 ch 1 |   | 210-17 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R079 | A | DPX-2 ch 2 |   | 210-20 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R080 | C1 | DPX-2 ch 1 |   | 210-21 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R081 | A | DPX-2 ch 2 |   | 210-30 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R082 | C1 | DPX-2 ch 1 |   | 210-23 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R083 | C1 | DPX-2 ch 1 |   | 210-19 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R084 | C1 | DPX-2 ch 1 |   | 210-15 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R085 | C1 | DPX-2 ch 1 |   | 210-01 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R086 | C1 | DPX-2 ch 1 |   | 210-12 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R087 | C1 | DPX-2 ch 1 |   | 210-27 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R088 | C1 | DPX-2 ch 1 |   | 210-10 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R089 | C1 | DPX-2 ch 1 |   | 210-13 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R090 | C1 | DPX-2 ch 1 |   | 210-02 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R091 | C1 | DPX-2 ch 1 |   | 210-03 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R092 | C1 | DPX-2 ch 1 |   | 210-24 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R093 | C1 | DPX-2 ch 1 |   | 210-28 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R094 | C1 | DPX-2 ch 1 |   | 210-26 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R095 | C1 | DPX-2 ch 1 |   | 210-20 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R096 | C1 | DPX-2 ch 1 |   | 210-30 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R097 | C2 | DPX-2 ch 2 |   | 210-23 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R098 | A | DPX-2 ch 1 |   | 210-22 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R099 | C2 | DPX-2 ch 2 |   | 210-19 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R100 | A | DPX-2 ch 1 |   | 210-09 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R101 | C2 | DPX-2 ch 2 |   | 210-15 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R102 | A | DPX-2 ch 1 |   | 210-08 |   | none |   | A |   |   |   |   |   |   | Pa/s |
| R103 | C2 | DPX-2 ch 2 |   | 210-01 |   | LS-07 | tee | A |   |   |   |   |   |   | Pa/s |
| R104 | A | DPX-2 ch 1 |   | 210-04 |   | none |   | A |   |   |   |   |   |   | Pa/s |

… (47 more rows and more columns in the original file)

… (16 more sheets in the original file: Wed Feb 11, Thu Feb 12, Fri Feb 13, Mon Feb 16, Tue Feb 17, Wed Feb 18, Thu Feb 19, Fri Feb 20, Results, Gauge study, Leakers, Trial data, Cooling and warm data, Cell log, Normality, Feb 10 split)
