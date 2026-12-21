# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QPR-03\_WGIRC-25-118.docx

[Open the file](output/QPR-03_WGIRC-25-118.docx) · Word document, 531 KB

Quarterly Technical Progress Report QPR-03

| **Item**               | **Detail**                                                            |
|------------------------|-----------------------------------------------------------------------|
| Agreement              | WGIRC-25-118                                                          |
| Period covered         | August 1 to October 31, 2026 (project quarter 3)                      |
| Recipient              | Cahuenga Gas Optics, Inc., 3140 Casitas Avenue, Los Angeles, CA 90039 |
| Principal investigator | Joan Berry                                                            |
| WGIRC project manager  | Marilyn Schmidt                                                       |
| Prepared by            | Joan Berry, Nathan Ellis                                              |
| Date submitted         | November 16, 2026                                                     |

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Joan Berry, Principal Investigator

#### 1. Summary

The project is building a laser instrument that watches a compressor station fenceline for methane. A beam crosses the fenceline, reflects from a mirror array and returns. The instrument reads the total amount of methane in the beam, in ppm-m (parts per million times meters of path).

**Goals.** Four of the six performance goals are met: noise, temperature, water vapor and eye safety. Linearity is not met. Readings are within the 2.0 % goal up to 3000 ppm-m, but 2.7 % low at 4000 and 4.1 % low at 5000. The fault is in the firmware that converts the signal to an amount of gas. A corrected version brings every level within 1.1 % when run on the recorded data. We will count the goal as met only if a live repeat, planned for November 16 to 18, confirms it. The sixth goal, availability, is tested in the field trial.

**Delays.** The main mirror for the field prototype arrived with a faulty coating and we rejected it. It is being recoated and is due back December 4. The prototype is now forecast for December 18, 18 days late. Laboratory testing is forecast to finish November 20, 35 days late.

**Field trial.** The January 19 start at Soledad Pass still holds, with three working days to spare. It depends on the mirror passing inspection by December 9 and on installing January 11 to 15, the dates the station has given us. The next dates offered are February 8 to 12. Sponsor spending is 1.5 % below plan.

#### 2. Status against performance goals

Table 1. Performance goals, status at October 31, 2026

| **No.**         | **Goal**                                           | **Best result to date**                                                   | **Test, date**    | **Status**     |
|-----------------|----------------------------------------------------|---------------------------------------------------------------------------|-------------------|----------------|
| G1 Noise        | 1.0 ppm-m or less at 10 s                          | 0.68 ppm-m at 10 s                                                        | LC-014, Sep 29    | Met            |
| G2 Linearity    | Within ±2.0 %, 50 to 5000 ppm-m                    | Within ±1.4 % from 50 to 3000 ppm-m; 2.7 % low at 4000; 4.1 % low at 5000 | LC-015, Oct 6-7   | Not met        |
| G3 Temperature  | Within ±3.0 % of 20 C reading, ‑10 to +45 C        | ‑1.8 % at ‑10 C, +2.3 % at +45 C                                          | LC-016, Oct 19-22 | Met            |
| G4 Water vapor  | Change of 5 ppm-m or less, 0.5 to 2.5 % H2O        | 1.6 ppm-m (breadboard)                                                    | LC-011, Jul 21    | Met            |
| G5 Eye safety   | Class 1, IEC 60825-1:2014, including single faults | 8.33 mW with one fault applied; limit 10 mW                               | LC-017, Oct 23    | Met            |
| G6 Availability | 90 % valid 1-minute data over 30 consecutive days  | None                                                                      | Field trial, 2027 | Not yet tested |

G1, G2, G3 and G5 were tested on the engineering model, EM-1. G4 was tested on the breadboard last quarter and has not been repeated.

#### 3. Progress by task

Table 2. Work planned for this quarter and result

| **Planned in QPR-02**                                                        | **Planned date** | **Result**                                                                                                                        |
|------------------------------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Build EM-1 with the wedged window                                            | August           | Done August 28                                                                                                                    |
| Run LC-014 to LC-017 and reach M3                                            | October 16       | Tests finished October 23. M3 not reached because G2 is not met                                                                   |
| Receive FP-1 enclosure, main boards, retroreflector array and primary mirror | October 15       | Array received September 18, enclosure October 2. Boards bench tested October 20. Mirror received October 13, rejected October 14 |
| Survey the beam path at Soledad Pass; sign the site access agreement         | October 31       | Path surveyed September 16, agreement signed October 28                                                                           |

##### Task 1. Requirements and optical design

Complete. Closed in the first quarter.

##### Task 2. Laser, detection and firmware breadboard

Complete. Closed last quarter.

##### Task 3. Laboratory characterization

About 90 % complete. EM-1 has the wedged, anti-reflection coated window and firmware 1.3.2. The rest of its optics are the same as the breadboard’s. Noise, linearity, temperature and eye safety were tested on it. The temperature test ran after October 16 because the outside laboratory had no chamber free before October 19. Linearity must be repeated (Sections 4 and 5).

##### Task 4. Field prototype

About 60 % complete. Figure 1 shows the layout of the prototype, FP-1. The seven corner cubes in the retroreflector array are all under 6 arcsec, against a specification of 10. The enclosure passed its leak check, all three main boards passed bench test on October 20, and the fiber assemblies were spliced and tested by October 27. The primary mirror, which collects the returning light, was rejected (Section 5). Until it returns we are aligning the rest of the optics with the breadboard’s mirror in its place.

(picture: Block diagram of the FP-1 sealed head, with laser, splitter, reference cell, launch collimator, primary mirror, detector and window, and the open path to the retroreflector array)

Figure 1. FP-1 optical layout. The primary mirror (gold) is drawn in two parts because the outgoing beam passes through a hole in its center

##### Task 5. Field trial

The surveyed path runs along the north fenceline, 146 m one way with a clear line of sight. That is inside the 125 to 175 m range in the statement of work. Background methane on a handheld meter was about 2.0 ppm. The beam crosses the path twice, 292 m in all, so FP-1 should read about 580 ppm-m when there is no leak.

##### Task 6. Management and reporting

QPR-02 was submitted August 13. There was no Technical Advisory Committee meeting this quarter. The next is December 9.

#### 4. Technical results

All new tests this quarter used EM-1 with firmware 1.3.2. Uncertainties marked k=2 are at about 95 % confidence.

##### Noise, goal G1 (LC-014, September 29)

Test conditions: sealed 498.9 ppm-m reference cell, 22 C, 3 h at 1 Hz with no averaging in firmware. A filter set the return signal to the level expected from a 150 m path in clear air. The beam was blocked by a person for 6 s at 1 h 47 min. Those six points are left out, along with every average that would have included them. The other 10,794 points are used.

(picture: Three hours of 1 second readings with 1 minute means, staying between 492 and 509 ppm-m)

Figure 2. Noise record at 498.9 ppm-m (LC-014)

Allan deviation measures how much successive averages differ from each other, for a given averaging time. At 10 s it is **0.68 ppm-m** (95 % confidence 0.65 to 0.70), against a goal of 1.0. The breadboard gave 1.4 (Figure 3).

(picture: Log-log plot of Allan deviation, falling from 2.1 ppm-m at 1 s to 0.68 at 10 s and a floor of about 0.23 between 200 and 600 s)

Figure 3. Allan deviation against averaging time (LC-014), overlapping estimate

Up to about 30 s the noise averages down as random (white) noise should. It levels off at about 0.23 ppm-m between 200 and 600 s, then rises. The rise comes from a slow drift of about 2.4 ppm-m (0.5 %) over the 3 h, which partly follows lab temperature. The ripple seen on the breadboard is gone: with the drift removed, no periodic component above 0.15 ppm-m remains at periods under 25 min. This is what we expected from the wedged window. The firmware also changed between the two tests, so we cannot credit the whole improvement to the window.

##### Linearity, goal G2 (LC-015, October 6 and 7)

Test conditions: nine levels, three fills per level in random order, 22 C, 1 atm, 60 s mean per reading. A 100.2 mm cell was used for the two lowest levels and a 500.4 mm cell for the rest. The applied value is blender concentration times measured cell length. Its uncertainty is 1.0 % (k=2), mostly from the certificate of the one gas bottle used for every level. **The goal is not met: the mean reading is 2.7 % low at 4000 ppm-m and 4.1 % low at 5000 ppm-m.**

Table 3. Linearity by level (LC-015). Columns 2 to 4 are live readings on firmware 1.3.2

| **Applied, mean (ppm-m)** | **Reading, mean (ppm-m)** | **Error**  | **Spread of 3 fills** | **Offline reading, 1.4 beta (ppm-m)** | **Offline error** |
|---------------------------|---------------------------|------------|-----------------------|---------------------------------------|-------------------|
| 50.1                      | 50.6                      | +1.0 %     | 1.0 %                 | 50.5                                  | +0.8 %            |
| 100.1                     | 100.8                     | +0.6 %     | 0.4 %                 | 100.7                                 | +0.5 %            |
| 249.0                     | 248.1                     | ‑0.4 %     | 0.1 %                 | 248.1                                 | ‑0.4 %            |
| 500.6                     | 501.3                     | +0.1 %     | 0.1 %                 | 500.8                                 | 0.0 %             |
| 1001.8                    | 1008.6                    | +0.7 %     | 0.1 %                 | 1005.6                                | +0.4 %            |
| 2002.9                    | 2012.3                    | +0.5 %     | 0.2 %                 | 2016.3                                | +0.7 %            |
| 3007.6                    | 2965.9                    | ‑1.4 %     | 0.1 %                 | 3002.0                                | ‑0.2 %            |
| **4003.4**                | **3895.7**                | **‑2.7 %** | **0.2 %**             | 3979.8                                | ‑0.6 %            |
| **5018.0**                | **4814.5**                | **‑4.1 %** | **0.3 %**             | 4964.9                                | ‑1.1 %            |

(picture: Error against applied methane. Firmware 1.3.2 falls outside the 2 percent band at 4000 and 5000 ppm-m; firmware 1.4 beta offline stays inside at all levels)

Figure 4. Error of the mean reading against applied methane (LC-015)

**Cause.** At 5000 ppm-m the peak absorbance is about 0.2, and the 2f/1f signal no longer grows in proportion to the gas. Firmware 1.3.2 converts the signal with a cubic curve that was fitted only up to 2500 ppm-m, so above that it extrapolates. A gas error does not explain the shortfall: the cells and blender were checked, and one bottle supplied every level, so an error in its certificate would move all the points together. Nor do the EM-1 optics: a 5000 ppm-m fill repeated on the breadboard optics read low by the same amount.

**Correction.** Firmware 1.4 replaces the cubic with a fit of the full absorption line model to each scan. We ran the saved LC-015 signals through the beta version on October 29. Its settings came from an earlier, separate run, and no LC-015 data were used to tune it. All nine levels fall within ±1.1 % (Figure 4). This is an offline result, not a live reading, so G2 stays “Not met”.

**Margin.** Two results lie closer to the 2.0 % limit than the 1.0 % uncertainty of the applied value: the live reading at 3000 ppm-m (‑1.4 %) and the offline result at 5000 ppm-m (‑1.1 %). The offline error also still grows slowly above 2000 ppm-m. The live repeat will show whether that matters.

##### Temperature, goal G3 (LC-016, October 19 to 22)

Test conditions: EM-1 in a walk-in chamber (±0.5 C), reference cell and reflector outside it at 21 to 23 C, 3 h soak and then 20 min of data at each step. Changes are relative to the mean of the three 20 C readings, 499.6 ppm-m.

(picture: Change in reading from minus 1.8 percent at minus 10 C to plus 2.3 percent at 45 C, inside the 3 percent band)

Figure 5. Change in reading with instrument temperature (LC-016)

**The goal is met.** The reading rises steadily with temperature, from ‑1.8 % at ‑10 C to +2.3 % at +45 C. Readings taken at the same setpoint at different times agree within 0.3 %. The laser stayed locked to the methane line throughout. The margin at +45 C is 0.7 percentage points.

The test covers the instrument only. The gas stayed near room temperature, and the chamber was dry (dew point below ‑20 C), so the result says nothing about frost or dew on the window. FP-1 has a window heater, and the field trial will test it.

##### Eye safety, goal G5 (LC-017, October 23)

Test conditions: thermal power meter, ±5 % (k=2), 50 mm from the exit aperture, three 30 s averages per condition. The Class 1 limit at 1653.7 nm for long exposure is 10 mW.

Table 4. Optical power at the exit aperture (LC-017)

| **Condition**                                                | **Laser current (mA)** | **Mean power (mW)** | **Mean plus 5 % (mW)** | **Class 1 limit (mW)** |
|--------------------------------------------------------------|------------------------|---------------------|------------------------|------------------------|
| Normal operation                                             | 92                     | 6.42                | 6.74                   | 10                     |
| Maximum allowed by firmware                                  | 100                    | 7.03                | 7.39                   | 10                     |
| Single fault: firmware limit bypassed, hardware clamp active | 118                    | 8.33                | 8.75                   | 10                     |

**The goal is met.** Even with the fault applied and the meter uncertainty added, the power is below the limit. The whole 8 mm beam was collected on the meter, which makes this a worst case. The fault tested was loss of the firmware current limit. The measurement will be repeated on FP-1 before it leaves our building.

##### Water vapor, goal G4

No new data. The result in QPR-02 stands: a change of 1.6 ppm-m against a goal of 5.

##### Effect of the firmware change on goals already met

G1, G3 and G4 were shown on earlier firmware. Near 500 ppm-m, where those tests were run, versions 1.3.2 and 1.4 beta agree within 0.1 % at 22 C, so we expect the results to carry over. The noise test will be repeated for 1 h on version 1.4 to check. The temperature and water vapor tests have not been repeated on it.

#### 5. Problems and corrective action

Two milestones are forecast more than 15 days later than baseline.

##### Laboratory characterization, M3: October 16 to November 20, 35 days late

**Cause.** Linearity misses the goal above 3000 ppm-m because of the firmware conversion described in Section 4. Separately, the temperature chamber was not free until October 19, so M3 would have been about a week late even without the linearity miss.

**Effect on later milestones.** We expect none. FP-1 assembly does not wait for M3. At Soledad Pass the background reading of about 580 ppm-m is well inside the range where the present firmware meets the goal. A reading of 3000 ppm-m there would mean an average of about 10 ppm of methane along the whole path.

**Recovery plan.** Release firmware 1.4, scheduled for November 13. Repeat all nine linearity levels live November 16 to 18, and the noise test for 1 h the same week. Complete the write-up by November 20. If any level falls outside ±2.0 %, G2 stays open and we will report a new M3 date.

##### Field prototype, M4: November 30 to December 18, 18 days late

**Cause.** The 100 mm gold-coated primary mirror arrived October 13 and failed incoming inspection October 14. The coating lifted at the edge in the tape adhesion test, and reflectance at 1650 nm was 91.3 % against a specification of at least 97 %. We could have worked with the lower reflectance. We could not accept a coating that lifts on an instrument that will spend three months outdoors.

**Effect on later milestones.** None on M5 to M7 if the dates in Section 6 hold. The delay has used most of the time between M4 and the field trial.

**Recovery plan.** The supplier is stripping and recoating the mirror at no charge. It ships December 1 and is due December 4, with a witness sample from the same coating run so that adhesion can be tested without touching the mirror. Alignment of the launch and detector optics is going ahead now, so that only the mirror swap remains. We looked for a second source and found none that could deliver within eight weeks.

#### 6. Schedule

Table 5. Milestones. Forecasts as of November 5, 2026

| **No.** | **Milestone**                                               | **Baseline** | **Actual**   | **Forecast** | **Against baseline** |
|---------|-------------------------------------------------------------|--------------|--------------|--------------|----------------------|
| M1      | Optical design review held                                  | Mar 31, 2026 | Mar 27, 2026 |              | 4 days early         |
| M2      | Breadboard operating on bench                               | Jun 30, 2026 | Jul 8, 2026  |              | 8 days late          |
| M3      | Laboratory characterization complete, G1 to G5 demonstrated | Oct 16, 2026 |              | Nov 20, 2026 | 35 days late         |
| M4      | Field prototype FP-1 assembled and aligned                  | Nov 30, 2026 |              | Dec 18, 2026 | 18 days late         |
| M5      | Field trial start, Soledad Pass                             | Jan 19, 2027 |              | Jan 19, 2027 | On baseline          |
| M6      | Field trial complete                                        | Apr 23, 2027 |              | Apr 23, 2027 | On baseline          |
| M7      | Final report delivered                                      | Jul 30, 2027 |              | Jul 30, 2027 | On baseline          |

##### Does the January 19 start at Soledad Pass still hold?

Yes, if each step in Table 6 finishes on time. The only slack is December 21 to 23, three working days.

Table 6. Steps to the field trial start

| **Step**                                    | **Dates**                         | **Depends on**                                                                    |
|---------------------------------------------|-----------------------------------|-----------------------------------------------------------------------------------|
| Recoated mirror received and inspected      | December 4                        | Supplier shipping December 1; coating passing the adhesion and reflectance checks |
| Mount mirror, align, seal, bench check (M4) | December 7 to 18, 10 working days | Mirror accepted                                                                   |
| Slack                                       | December 21 to 23, 3 working days |                                                                                   |
| Company closed                              | December 24 to January 1          |                                                                                   |
| Shakedown on our roof, 100 m path           | January 4 to 8                    | FP-1 sealed                                                                       |
| Install at Soledad Pass                     | January 11 to 15                  | Host window. Station is in maintenance until January 8                            |
| Field trial start (M5)                      | January 19                        | January 18 is a holiday at the station                                            |

- **Latest date for the mirror.** It must be accepted by December 9 for FP-1 to be finished by December 23. If inspection goes to plan on December 4, we can give the committee the result at its December 9 meeting.

- **If we miss the January window.** The next one the host has offered is February 8 to 12. The trial would then start about February 16, four weeks late. A trial of the same length would end about May 21 instead of April 23. That leaves ten weeks for the final report, and we would still expect to deliver it July 30.

- **If the recoated mirror also fails.** A replacement ordered December 4 would not arrive before about January 29, and FP-1 needs ten working days after that. We would miss the February window as well and would have to agree a later date with the host.

- **Already in place.** The site access agreement is signed and the path is surveyed. The start does not depend on the linearity repeat.

#### 7. Cost status

Table 7. Cost status at October 31, 2026 (\$)

| **Category**      | **Budget**  | **This quarter** | **To date** | **Planned to date** | **Variance** | **Variance %** | **Balance** |
|-------------------|-------------|------------------|-------------|---------------------|--------------|----------------|-------------|
| Labor             | 186,000     | 38,707           | 102,341     | 99,000              | 3,341        | 3.4 %          | 83,659      |
| Indirect          | 158,100     | 32,901           | 86,990      | 84,150              | 2,840        | 3.4 %          | 71,110      |
| Materials         | 62,000      | 16,569           | 36,769      | 45,000              | ‑8,231       | ‑18.3 %        | 25,231      |
| Equipment         | 24,000      | 7,485            | 23,415      | 24,000              | ‑585         | ‑2.4 %         | 585         |
| Subcontract       | 38,000      | 11,350           | 11,350      | 12,000              | ‑650         | ‑5.4 %         | 26,650      |
| Travel            | 9,900       | 813              | 1,877       | 2,700               | ‑823         | ‑30.5 %        | 8,023       |
| **Sponsor funds** | **478,000** | **107,825**      | **262,742** | **266,850**         | **‑4,108**   | **‑1.5 %**     | **215,258** |
| Cost share        | 119,500     | 22,550           | 56,300      | 59,000              | ‑2,700       | ‑4.6 %         | 63,200      |

**Materials** is the only category that differs from plan by more than 10 % and more than \$1,000. It is \$8,231 (18.3 %) under plan. Two purchases account for \$8,090 of that: the primary mirror (\$6,850), which we pay for only on acceptance, and a spare detector and preamplifier set (\$1,240), which arrived November 3. We still expect to spend both amounts, so this is a delay and not a saving.

Travel is 30.5 % under plan, but by only \$823. Labor is 3.4 % over because of the extra weeks of testing, and indirect follows it at the fixed 85 % rate. Cost share is \$2,700 (4.6 %) below plan. No transfer between categories is needed.

#### 8. Plan for next quarter (November 2026 to January 2027)

- Release firmware 1.4 and repeat the linearity and noise tests live on EM-1 (November 16 to 18). Reach M3 (November 20).

- Receive and inspect the recoated primary mirror (December 4).

- Attend the Technical Advisory Committee meeting (December 9).

- Complete FP-1 and reach M4 (December 18).

- Repeat the eye safety measurement on FP-1 before it leaves our building.

- Run FP-1 on our roof over a 100 m path (January 4 to 8).

- Install FP-1 at Soledad Pass (January 11 to 15) and start the field trial, M5 (January 19).

#### 9. Other items

- Publications: none.

- Inventions: one disclosure, “Window fringe rejection by synchronized bias dither”.

- Changes in key personnel: none. Marisol Haddad, optical technician, joined the project October 5. She is not key personnel under the agreement, and her time is charged to cost share.
