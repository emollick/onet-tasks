# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cover\_email.txt

[Open the file](output/cover_email.txt) · text, 2 KB

```
To: Folake Luna (Altar Valley)
Cc: Tyrone Parker (Altar Valley)
Subject: Do not bond filter S/N 02 on Tuesday. Design process record attached

Folake,

Please make sure Tyrone sees this before Tuesday 20 January. Filters S/N 02 and 03 should not be bonded. Neither meets the transmission requirement (3.2).

What is wrong. Their passband sits about 0.46 nm too far to the long side of the laser. In the receiver S/N 02 would pass about 46% of the laser line, and 36% at worst. The spec is 85%. S/N 03 is about the same. The design is sound. We aimed it wrong. We mixed air and vacuum wavelengths, and we did not redo the temperature correction when the glass changed to N-BK7. Tyrone's 10 December reading was the warning. Our reply that it was normal was wrong. Tilting the filter with the shims will not fix it.

What we propose. We hold two parts from the same run, S/N 10 and 12, that calculate to 91% and 90% at worst. We will exchange them for 02 and 03 at no charge, once we have re-measured them. I am aiming to get them to you by Wednesday 21 January.

What we need from you:
1. Tyrone: hold the bond, and keep 02 and 03 loose so they can come back.
2. Tyrone: before bonding S/N 10, repeat the seeder test at 0 degrees. Expect about 80%. Bond by Thursday 22 January to keep the seven-day cure before vibration on the 29th.
3. Folake and Tyrone: decide whether to bond S/N 10 before its wavefront is measured. That needs an outside lab and is unlikely to be done by the 22nd. We think the risk is low, but the bond is permanent. The alternative is to move vibration.

For Nancy: three of the seven filter RFAs are still open.
  RFA-09, transmission: S/N 02 does not meet it. Closes when S/N 10 is confirmed and replaces it.
  RFA-14, blocking: our scan reaches only OD 5.1, not 6. To be repeated on S/N 10.
  RFA-15, wavefront: we measured the bare glass, not the coated part.
We propose to close RFA-07, 08, 11 and 12. The answer to RFA-11 (shims) is no.

This is our written notice under term 9 of quote Q25-118. The record and the workbook are attached.

Julia Petrov
Pantano Thin Films, Inc.
```

## TERN\_filter\_design\_process\_record.docx

[Open the file](output/TERN_filter_design_process_record.docx) · Word document, 702 KB

TERN balloon lidar, for the Critical Design Review of 22 January 2026. Issued 16 January 2026.  
Pantano Thin Films, Inc., job 10418, purchase order AVA-25-0091, quote Q25-118 item 4.  
Against AVA-SPEC-0317 Rev C redline 1 and AVA-ICD-0322 Rev C.

#### 1. Where things stand

**The two filters we shipped do not meet the transmission requirement. Do not bond either one.** S/N 02 (flight) and S/N 03 (spare) pass about 46% and 44% of the laser line in the middle of the flight temperature range, and 36% and 34% in the worst case. Paragraph 3.2 asks for 85%. Their passband sits 0.46 to 0.47 nm too far to the long side of the laser. Flown as they are, they would deliver about half the return signal the receiver budget assumes.

**The design is sound. We aimed it wrong.** Two errors, both ours, added up. We compared an air wavelength with a vacuum wavelength (0.29 nm), and we kept the temperature correction for fused silica after the glass changed to N-BK7 (0.18 nm). Our acceptance sheet of 14 November 2025, which shows 0.94, is withdrawn for paragraph 3.2. So is our email of 11 December, which called the low bench reading normal.

**Two parts we hold from the same run are on the line.** S/N 10 and S/N 12 calculate to 91% and 90% in the worst case, from their own scans. We propose to exchange them for S/N 02 and 03 at no charge. They need check measurements first (section 8).

**Two other requirements are not yet shown for any part:** blocking to OD 6 (3.4) and the wavefront of a finished part (3.5). We have no sign of a failure in either. We do not have the measurements, although our acceptance sheet marked both as passed.

(picture)

**Figure 1.** Each filter as the flight beam sees it, at −5 °C. The gray band is how far the laser line and the passband can move against each other in flight. Curves are calculated from the measured scan of each part.

**Table 1.** The board’s filter RFAs at a glance

| **RFA**    | **Short answer**                                                                                                                                         | **Proposed status** | **Page**                                                        |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-----------------------------------------------------------------|
| **RFA-07** | Three cavities, because two cannot meet both 85% and 1.00 nm in the f/10 beam.                                                                           | Close               | [8](#rfa-07-why-three-cavities)                                 |
| **RFA-08** | The filter does not move between the lab and 5 hPa. A 0.29 nm air-to-vacuum correction is needed to read its scans, and we had applied it the wrong way. | Close               | [8](#rfa-08-does-the-passband-move-between-lab-and-float)       |
| **RFA-09** | The flight part, S/N 02, does not meet 3.2. S/N 10 does, by calculation from its scan.                                                                   | **OPEN**            | [8](#rfa-09-transmission-at-the-laser-line-for-the-flight-part) |
| **RFA-11** | No. Tilting the filter in the f/10 beam does not recover it.                                                                                             | Close               | [9](#rfa-11-can-the-shims-trim-the-filter)                      |
| **RFA-12** | N-BK7 cuts the movement with temperature to a third. We did not redo the aim point for it.                                                               | Close               | [10](#rfa-12-why-the-glass-changed-and-what-else-it-affected)   |
| **RFA-14** | Not yet measured. The scan we have stops at OD 5.1, the floor of the instrument.                                                                         | **OPEN**            | [11](#rfa-14-measurement-showing-od-6)                          |
| **RFA-15** | Not yet measured. The report we have is for bare glass, before coating.                                                                                  | **OPEN**            | [11](#rfa-15-wavefront-evidence-for-the-flight-part)            |

**Contents.** 2 The filter and what it is made of, page 2. 3 What was asked, page 3. 4 What we tried, page 3. 5 What went wrong, page 5. 6 Where the parts stand, page 7. 7 RFA responses, page 8. 8 What happens next, page 12. Appendix A Dates, page 13. Appendix B Method and sources, page 13.

#### 2. The filter and what it is made of

The filter passes a slice of light about one nanometer wide around the laser line and blocks the rest of the daylight the silicon detector (APD) can see. It is a stack of very thin, hard, transparent layers on a glass disc. No dye or absorbing glass does the work. Light reflecting between the layers adds up at the chosen wavelength and cancels elsewhere.

(picture: Cross section of the filter in the converging beam)

**Figure 2.** The filter in the receiver. The filter side faces the lens.

**Table 2.** Make-up of the production parts (design D5, run R-2263)

| **Item**                           | **What it is**                                                                                                                                                                             |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Coating materials, filter side** | Tantalum pentoxide (Ta₂O₅) and silicon dioxide (SiO₂), in alternate layers                                                                                                                 |
| **How it is deposited**            | Ion-beam sputtering. It gives dense layers with no open pores, which matters for RFA-08                                                                                                    |
| **Filter side**                    | 87 layers, 16.2 µm in total, three cavities                                                                                                                                                |
| **Rear side**                      | A wide-band blocker, plus balance layers so that both faces pull equally on the glass. Its materials and thickness are not stated in the job documents this record draws on. Open action 8 |
| **Glass**                          | N-BK7, 25.0 mm diameter, 5.0 mm thick                                                                                                                                                      |

**Five terms used in this record**

- **Passband:** the slice that gets through. Its **center** is midway between the two points at half of peak.

- **FWHM:** the width of the passband at half of peak. Narrower means less daylight.

- **Cavity:** a thicker layer between two mirror stacks. One cavity gives a pointed passband. Each one added makes the top flatter and the sides steeper.

- **OD (optical density):** how strongly light is blocked. OD 5 lets through one part in 100,000, OD 6 one part in a million.

- **In use:** in the receiver as the ICD describes it, with its beam, angle, temperature and laser drift.

Three things move the passband. Light arriving at an angle moves it short. Cold moves it short. And the same light has a wavelength 0.29 nm longer when stated in vacuum than in air. Much of this story is about getting those three right. Unless a number is marked “air”, wavelengths here are in vacuum, like the laser line in the ICD.

#### 3. What was asked, and how it moved

The limit of 85% at the laser line never changed. Nearly everything around it did.

**Table 3.** Requirements by revision. Bold marks a change

[TABLE]

- **Rev B was at our request.** Our first design showed that 0.60 nm and 85% could not both hold over 10 °C. Altar Valley accepted 0.80 nm and about a third more sky light. The long-wave limit moved to 1100 nm because the detector stops responding there.

- **Rev C came from the gondola.** The pressure vessel lost 240 mm. The collimated leg went, and the filter moved into the converging beam in front of the detector. The heater went too, so the filter now runs cold. We asked for 1.00 nm.

- **Redline 1 was at our request.** We asked for N-BK7 so the passband would drift less with temperature, and for 5 mm so the coating would bend the part less.

#### 4. What we tried, what we dropped, and why

##### 4.1 The first trade, April 2025

We scored four approaches against Rev A. One cavity came first with 79 points, two cavities had 76, one cavity in a temperature-controlled oven 70, and three cavities 69. The oven was dropped because it needed 4 W the gondola did not have. Three cavities were set aside because they came out near 0.86 nm wide and the limit was 0.60.

That sheet was never redone after the requirements changed. It explains where we started. It does not support the three-cavity filter we built, and we do not offer it as the basis for RFA-07. That basis is the August work below.

##### 4.2 Five designs

**Table 4.** The designs, as calculated. Each is judged against the spec in force on its date

| **Design**     | **Cavities, layers** | **Spec**  | **FWHM in use (limit)** | **Worst T in use (limit 0.85)** | **What happened**                                                                                          |
|----------------|----------------------|-----------|-------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------|
| **D1, 15 Apr** | 1, 35                | Rev A     | 0.61 (0.60)             | 0.82                            | Missed both. Not built.                                                                                    |
| **D2, 20 May** | 2, 63                | Rev B     | 0.72 (0.80)             | 0.94                            | Met both. Built as development run R-2217 in June.                                                         |
| **D2, 14 Aug** | 2, 63                | Rev C     | 0.77 (1.00)             | 0.84                            | Same design in the new beam. Missed on transmission even if placed perfectly. Dropped.                     |
| **D3, 19 Aug** | 2, 55                | Rev C     | 1.04 (1.00)             | 0.92                            | Widened to regain transmission. Now too wide, and Altar Valley would not go past 1.00. Not built.          |
| **D4, 22 Aug** | 3, 87                | Rev C     | 0.91 (1.00)             | 0.91                            | Met both. Built as development run R-2241 in September.                                                    |
| **D5, 3 Oct**  | 3, 87                | Redline 1 | 0.91 (1.00)             | 0.93                            | D4’s filter layers on 5 mm N-BK7, with a thicker rear coating. Built as production run R-2263 in November. |

(picture: Three panels of FWHM against worst transmission, one per spec revision)

**Figure 3.** The same designs against the limits. The shaded corner meets both. A cross misses at least one.

The converging beam decided it. Its rays arrive at anything from 0° to 2.9°, and each angle sees the passband in a slightly different place. Averaged over the beam, the corners of the passband are rounded off. A two-cavity filter has little flat top to lose. A three-cavity filter keeps a flat middle at less than 1.00 nm wide. The price is the longest coating run of the options.

#### 5. What went wrong, and what we did about it

The first two problems below put S/N 02 and 03 off the laser line. We found both this month, while preparing this record.

##### 5.1 Air and vacuum wavelengths were mixed (0.29 nm)

We measure a filter’s center with two instruments. A tunable laser (TLS) watches the coating in the chamber. A Cary spectrophotometer provides the certificate value. On the first run in June they disagreed by 0.29 nm on the same part. Both repeated well, and the Cary passed its lamp check.

We decided in July that the filter itself had moved: that the coating took up water when the chamber was opened. We closed the question and from then on aimed every run 0.29 nm longer, so that the Cary would read the target number. **That was wrong.** Our own data from the week before showed it. The same part read 1065.083 nm on the TLS under vacuum and 1065.086 nm on the TLS in room air. The filter had not moved.

The two instruments state wavelength differently. The TLS reports vacuum wavelength. The Cary is checked against lamp lines listed in air, so it reports air wavelength. At this wavelength the difference is 0.292 nm. The laser line in the ICD is a vacuum wavelength, so the TLS had been right and the first run had been on target.

(picture: Bar chart of four differences near 0.292 nm)

**Figure 4.** TLS reading minus Cary reading on the same part, four times over three runs. The lighter bar was taken with the part in room air. It is the same height as the others, so venting is not the cause.

In September the second run read 1065.01 nm on the Cary, exactly the target number, and we took that as proof. It was not. We had adjusted the aim until that instrument gave that number.

##### 5.2 The temperature correction was not redone for N-BK7 (0.18 nm)

The filter is measured at 22.5 °C and works at −5 °C, so the lab target has to allow for the movement in between. On fused silica that is 0.0095 nm per °C, or 0.261 nm. We changed to N-BK7 to cut the movement to about a third, and then carried the fused silica figure into the new budget unchanged. The correct allowance is 0.083 nm.

We measured N-BK7 on S/N 09 on 19 November, after acceptance and the day before shipping. The result, 0.0030 nm per °C, was welcomed as good news. Nobody took it back to the budget.

**Table 5.** The aim point for the production run, as used and as it should have been

|                                               | **As used** | **Correct** | **Difference** |
|-----------------------------------------------|-------------|-------------|----------------|
| **Laser line, vacuum**                        | 1064.480    | 1064.480    |                |
| **Add back for the angles in the f/10 beam**  | 0.271       | 0.271       |                |
| **Add back for temperature**                  | 0.261       | 0.083       | 0.178          |
| **Lab target, vacuum wavelength**             | 1065.012    | 1064.834    | 0.178          |
| **What the Cary should read, air wavelength** | 1065.012    | 1064.542    | **0.470**      |

Either error alone would have failed 3.2. The design leaves about 0.13 nm of room on the long side.

##### 5.3 A warning we misread

On 10 December Altar Valley measured S/N 02 with the flight seeder. At 0° it passed 0.6 mW of 41.2, or 1.5%. We replied that a filter built for cold and for a converging beam should look dark when warm and straight on. It should look dimmer, but not that dark. From our Cary scan, the reading should have been about 22% if the part were where we claimed. Read as an air wavelength, the same scan predicts 1.5%. That is an independent check, with the flight laser, that the explanation in 5.1 is right.

##### 5.4 The coating bent the glass

On the second run the coated face showed 1.6 waves of bend in reflection (at 632.8 nm). We balanced the rear coating and went from 3.5 to 5 mm. The production parts read about 0.2 wave. The fix worked, but we had overstated the problem. Paragraph 3.5 limits the **transmitted** wavefront, and a plate that bends evenly changes that very little. We never measured the second run in transmission, so we cannot say it would have failed.

##### 5.5 Position in the chamber matters

Parts coated at different positions in the same run finish at different wavelengths, by up to 0.5 nm. We saw this on every run and did not correct it, because the job needed only two parts. In November we set aside S/N 10 and 12 as about 0.5 nm “short”. Our aim was 0.47 nm long, so they ended up in the right place. That is luck, not design. We therefore judge them on their own scans and nothing else.

##### 5.6 Two requirements were signed off on the wrong evidence

The acceptance sheet passed blocking on a scan that cannot see past OD 5.1, and wavefront on a report made before the parts were coated. Both are covered under RFA-14 and RFA-15.

#### 6. Where the parts stand against the spec

S/N 02 and 03 are the parts delivered on 20 November. S/N 10 and 12 are the parts we propose to deliver in their place.

**Table 6.** AVA-SPEC-0317 Rev C redline 1, by paragraph

| **Paragraph**                                            | **S/N 02, shipped as flight**       | **S/N 03, shipped as spare**       | **S/N 10, proposed flight**         | **S/N 12, proposed spare**         |
|----------------------------------------------------------|-------------------------------------|------------------------------------|-------------------------------------|------------------------------------|
| **3.2 Transmission at the laser line in use, 0.85 min**  | **FAIL 0.36**                       | **FAIL 0.34**                      | Meets, calculated 0.91              | Meets, calculated 0.90             |
| **3.3 FWHM in use, 1.00 nm max**                         | Meets 0.91                          | Meets 0.91                         | Meets 0.91                          | Meets 0.91                         |
| **3.4 Blocking, OD 6.0 min**                             | **Not shown. Scan stops at OD 5.1** | **Not shown**                      | **Not shown**                       | **Not shown**                      |
| **3.5 Transmitted wavefront, finished part, ¼ wave max** | **Not shown. Bare glass was 0.05**  | **Not shown. Bare glass was 0.07** | **Not shown. Bare glass was 0.06**  | **Not shown. Bare glass was 0.05** |
| **3.6 Diameter and thickness (mm)**                      | Meets 24.96, 5.02                   | Meets 24.95, 5.01                  | **Not recorded. To measure**        | **Not recorded. To measure**       |
| **3.7 Surface 60-40, edge chips 0.5 mm max**             | Meets 40-20                         | Meets 40-20                        | Meets 40-20. Chip 0.3 mm at the rim | Meets 60-20                        |
| **3.8 Environment, one part of the lot**                 | Meets, by S/N 09                    | Meets, by S/N 09                   | Meets, by S/N 09                    | Meets, by S/N 09                   |
| **3.10 Glass**                                           | Meets N-BK7                         | Meets N-BK7                        | Meets N-BK7                         | Meets N-BK7                        |
| **3.11 Serial number on rim**                            | Meets                               | Meets                              | Meets                               | Meets                              |

Paragraph 3.2 figures are the worst case over −15 to +5 °C, ±0.03 nm of laser drift, and the filter up to 0.3° off square as the ICD allows. S/N 09 came from the same run. It went through 10 cycles from −30 to +50 °C, 24 hours at 95% humidity and a tape pull on both faces with no change seen. It will not be flown. Paragraphs 3.1 and 3.9 describe the receiver, not the part, so they are not listed.

(picture)

**Figure 5.** Transmission at the laser line over the flight temperature range. Shading covers laser drift and 0.3° of misalignment, for S/N 10 and S/N 02.

#### 7. Responses to the board’s filter RFAs

##### RFA-07: why three cavities

*Request: State the basis for three cavities. The preliminary design carried a two-cavity part. What was tried and why was it dropped?*

**Answer.** In the f/10 beam no two-cavity design we tried meets both limits. Kept narrow (D2), it passes 0.84 against 0.85 with nothing left for build error. Opened up (D3), it reaches 0.92 but is 1.04 nm wide against 1.00. Three cavities (D4) pass 0.91 and are 0.91 nm wide. One cavity (D1) had already failed under Rev A, in an easier beam.

**Evidence.** Calculated performance in section 4.2 and workbook sheet Designs. The three-cavity parts measure 0.87 nm straight on, against 0.86 calculated. Two-cavity D2 was built and measured for the earlier beam (0.71 nm against 0.70). D3 was calculated only. The April trade sheet is not evidence for this choice. It scored three cavities last, against a requirement that no longer applies.

> **Proposed status: Close.** The choice does not depend on the aim-point errors.

##### RFA-08: does the passband move between lab and float?

*Request: The filter is measured in a lab and flown at about 5 hPa. Does the passband move between the two? Show a correction or show evidence that none is needed.*

**Answer.** The filter does not move. The wavelength scale does, and that needs a correction. Our certificate instrument reads air wavelengths and the laser line is a vacuum wavelength. Add 0.292 nm to a Cary center before comparing it with the laser. We had this backwards. We treated the 0.29 nm as a real movement and aimed the production run 0.29 nm too long.

**Evidence.** Three results show that the coating stays put. The chamber test goes well below 5 hPa, so it covers flight.

- **Vacuum against room air, same instrument:** first-run witness part, 1065.083 nm under vacuum on 19 June and 1065.086 nm in air on 2 July 2025.

- **Dry nitrogen against room air:** S/N 09, 1064.539 nm (air wavelength) in dry nitrogen after the 95% humidity soak, 1064.54 nm in the open lab before it.

- **Size of the instrument difference:** 0.289 to 0.297 nm on four comparisons, average 0.293. The standard formula for air gives 0.292. See Figure 4 and workbook sheet Air and vacuum.

> **Proposed status: Close.** The question is answered in full. What the mistake did to the flight part is carried under RFA-09.

##### RFA-09: transmission at the laser line for the flight part

*Request: Show transmission at the laser line for the flight serial number against 3.2, in the f/10 beam, over −15 to +5 C, with laser drift.*

**Answer.** **S/N 02 does not meet 3.2.** It passes 0.46 at −5 °C and 0.36 in the worst case, against 0.85. S/N 03 is much the same, at 0.44 and 0.34. We propose S/N 10 as the flight part and S/N 12 as the spare.

**Evidence.** Each part’s own Cary scan of 12 November, converted to vacuum, averaged over the f/10 beam and moved for temperature with the measured N-BK7 value. Every step is in the workbook, sheets Scans to In use.

**Table 7.** Transmission at the laser line in the f/10 beam

| **Part**   | **Center in use at −5 °C** | **Off the laser line** | **−15 °C**   | **−5 °C**    | **+5 °C**    | **Worst case** |
|------------|----------------------------|------------------------|--------------|--------------|--------------|----------------|
| **S/N 02** | 1064.938                   | +0.458                 | 0.46 to 0.56 | 0.41 to 0.51 | 0.36 to 0.46 | **FAIL 0.36**  |
| **S/N 03** | 1064.948                   | +0.468                 | 0.44 to 0.55 | 0.39 to 0.50 | 0.34 to 0.44 | **FAIL 0.34**  |
| **S/N 10** | 1064.468                   | −0.012                 | 0.91 to 0.94 | 0.92 to 0.94 | 0.93 to 0.94 | 0.91           |
| **S/N 12** | 1064.438                   | −0.042                 | 0.90 to 0.93 | 0.91 to 0.94 | 0.92 to 0.94 | 0.90           |

- **Check with the flight laser:** the same scan predicts 1.5% for S/N 02 on Altar Valley’s bench at 0°. They measured 1.5%.

- **A test Altar Valley can repeat:** S/N 10 in the same setup at 0° and 22.5 °C should pass about 80% (71 to 88% if the laser or the center is off by 0.03 nm). S/N 12 should pass about 87% (80 to 92%).

- **Limit of this evidence:** the scans used a 5 mm spot at the center of each part. The beam covers 11 mm. We will scan S/N 10 and 12 across the full footprint before release.

> **Proposed status: OPEN.** Not met by the part now marked flight. It closes when S/N 10 is confirmed on a vacuum scale, formally released, and named the flight part.

##### RFA-11: can the shims trim the filter?

*Request: Confirm the cell shims (0 to 4 deg) can be used to trim the filter on the bench or in the field if it is off the laser line.*

**Answer.** No, we cannot confirm that. The shims were made for the collimated Rev B layout. In the f/10 beam a tilt spreads the rays over a wider range of angles, so the passband smears out as it moves. The best S/N 02 reaches at any shim is 0.50 in the worst case, at 2°, and it is then 1.26 nm wide. Tilt also moves the passband only one way, to shorter wavelengths, and 3.9 limits it to 0.3°. Use S/N 10 with the shim at zero.

**Evidence.** Calculated from the S/N 02 scan for each shim, workbook sheet Shims.

(picture: Two plots against tilt)

**Figure 6.** S/N 02 against shim tilt. Left: the bench reading recovers at 3°, the receiver does not. Right: the passband goes over its width limit beyond about 1°.

A bench trim would look like a success. With a collimated beam at 3° S/N 02 passes 95%, as Altar Valley saw. In the receiver the same part at the same tilt would pass about 46%. Our email of 11 December suggested using the shims. Please disregard it.

> **Proposed status: Close,** with the answer “no”. Altar Valley to take shim trimming out of the integration plan.

##### RFA-12: why the glass changed, and what else it affected

*Request: Substrate changed from fused silica to N-BK7 after PDR. State why, and what else the change affected.*

**Answer.** The passband moves with temperature. On fused silica that used up most of the room we had to hit the line: 0.095 nm each way over the flight range. N-BK7 expands more and stretches the coating with it, which cancels about two thirds of the movement. It is now 0.03 nm each way. The filter layers did not change. Thickness went from 3.5 to 5 mm in the same redline, for stiffness.

**Table 8.** What else the change of glass and thickness affected

| **Item**        | **Effect**                                                                                                               | **State**                                    |
|-----------------|--------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| **Aim point**   | The temperature allowance should have dropped from 0.261 to 0.083 nm. It was not changed, which put the run 0.18 nm long | Our error. Carried under RFA-09              |
| **Focus**       | The thicker plate moves focus back by 0.60 mm, counting the change of glass. The spacer was adjusted 0.5 mm              | Altar Valley to confirm 0.1 mm is acceptable |
| **Flatness**    | Thicker plate and balanced rear coating. Coated face went from 1.6 to about 0.2 wave, reflected                          | Done                                         |
| **Blocking**    | The rear coating changed, so blocking has to be shown on a part from this run                                            | Open, RFA-14                                 |
| **Wavefront**   | New glass, so new evidence needed. Bare plates were measured, finished parts were not                                    | Open, RFA-15                                 |
| **Environment** | Repeated on an N-BK7 part, S/N 09. No change seen                                                                        | Done                                         |
| **Radiation**   | Altar Valley checked the dose for one 10-day flight and found it negligible                                              | Done by Altar Valley, 6 Oct 2025             |

**Evidence.** Cold-cell measurements on both glasses, six temperatures each, fit a straight line within 0.002 nm.

(picture: Center against temperature for fused silica and N-BK7)

**Figure 7.** Measured movement of the passband with temperature.

> **Proposed status: Close.** The reason holds and the measurement supports it. The effects still open are carried under RFA-09, 14 and 15.

##### RFA-14: measurement showing OD 6

*Request: Provide the measurement that shows OD 6.0 over the 3.4 bands.*

**Answer.** We do not have that measurement. The blocking scan of S/N 02 stops at about OD 5.1, and so does the same scan with the beam shuttered. The scan shows the floor of the instrument, not the filter. It supports “about OD 5 or better at each wavelength” and no more. The entry “\> 6” on our acceptance sheet is withdrawn.

**Evidence.** Scan of 12 and 13 November, 1 second per point, without the reference-beam attenuator that our own procedure calls for at this level.

(picture)

**Figure 8.** The blocking scan and the shuttered scan lie on top of each other. The few spikes past OD 6 are noise and appear in both.

There are two encouraging signs. Our layer model gives a minimum of OD 6.8, at 742 nm. And averaged over 400 to 1050 nm the two scans agree so closely that a broad leak of more than one part in three million (OD 6.5) would have shown, if the floor was steady between them. But the spec says “at all wavelengths”, and a narrow leak could hide in this noise. Until this is measured, the ICD’s out-of-band solar figure (under 2% at OD 6.0) rests on calculation.

> **Proposed status: OPEN.** It closes with a repeat scan using the 3.0 OD attenuator and at least 10 seconds per point, which reaches about OD 7. We propose to run it on S/N 10 itself. The scan and its shuttered twin take about four hours of instrument time.

##### RFA-15: wavefront evidence for the flight part

*Request: Provide wavefront evidence for the flight part against 3.5.*

**Answer.** We have no measurement of a finished part. Report M-1017 is dated 17 October 2025. Coating began on 4 November. Its values, 0.05 wave for S/N 02 and 0.06 for S/N 10 at 1064 nm, describe the bare glass. Paragraph 3.5 asks for the finished part, each one.

**Evidence.** The glass used at most 0.07 wave of the 0.25 allowed on the four parts discussed here. After coating, the filter faces of the same parts measured 0.18 to 0.20 wave in reflection (at 632.8 nm), so they are nearly flat. Both are good signs. Neither captures what the coating adds. If the passband center varies across the part, so does the phase. Our layer model puts that at about 0.8 wave per nanometer, or 0.04 wave for a variation of 0.05 nm. We have not mapped it.

We cannot simply repeat M-1017. Our interferometer works at 632.8 nm, where the finished filter blocks the light. The test needs a source inside the passband, near 1064.8 nm for these parts at room temperature, and we do not have that instrument in house.

> **Proposed status: OPEN.** It closes with a transmitted wavefront measurement near 1064 nm on S/N 10 and on S/N 12. An outside laboratory has to do it. The date is not yet set.

#### 8. What happens next

The cell bond is permanent, and it needs seven days to cure before vibration on 29 January. **To hold that date, S/N 10 has to be bonded by Thursday 22 January.** The bond now planned for Tuesday 20 January should not go ahead with S/N 02.

**Table 9.** Actions. Pantano dates are proposals

| **No.** | **Action**                                                                                                                                                                                                                | **Who**              | **When**                            |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|-------------------------------------|
| **1**   | Do not bond S/N 02 or S/N 03. Keep both unbonded for return                                                                                                                                                               | Altar Valley         | Now                                 |
| **2**   | S/N 10 and 12: measure the center on the TLS (vacuum scale, straight on, 22.5 °C) across the 11 mm footprint. Accept 1064.72 to 1064.97 nm. Expect about 1064.82 and 1064.79. Measure size, inspect, and release formally | Pantano              | Before delivery, proposed by 21 Jan |
| **3**   | Blocking scan with attenuator on S/N 10 (RFA-14)                                                                                                                                                                          | Pantano              | Before delivery                     |
| **4**   | Test S/N 10 with the flight seeder at 0° before bonding. Expect about 80%. Do not bond below 70%                                                                                                                          | Altar Valley         | On receipt                          |
| **5**   | Decide whether to bond S/N 10 with RFA-15 still open                                                                                                                                                                      | Altar Valley         | By 22 Jan                           |
| **6**   | Transmitted wavefront near 1064 nm, S/N 10 and 12 (RFA-15)                                                                                                                                                                | Pantano, outside lab | Date to be set                      |
| **7**   | Confirm the remaining 0.1 mm of focus is acceptable (RFA-12)                                                                                                                                                              | Altar Valley         | Before bonding                      |
| **8**   | State the materials and thickness of the rear coating                                                                                                                                                                     | Pantano              | Before the CDR                      |
| **9**   | Mark every wavelength “air” or “vacuum”, remove the 0.29 nm offset, and redo the aim point whenever the glass, beam or temperature changes                                                                                | Pantano              | Before any further run              |

**On action 5.** The wavefront result is unlikely to arrive by 22 January. Bonding S/N 10 without it is a risk, since a bad result would cost the cell as well as the filter. We think the risk is low, for the reasons under RFA-15, and the filter can still be measured in its cell. The other choice is to move vibration. The decision is Altar Valley’s.

**If S/N 10 or S/N 12 fails its checks,** the fallback is a new run at the corrected aim point. Our quoted time is 12 weeks from receipt of glass, so no earlier than mid-April. That misses receiver thermal vacuum (16 to 20 February) but comes before gondola integration on 1 June.

**Warranty.** S/N 02 and 03 are covered by the 12-month warranty in quote Q25-118. This record and its cover email are our written notice under term 9 of that quote.

[TABLE]

#### Appendix A. Dates

| **Date**         | **Event**                                                                                |
|------------------|------------------------------------------------------------------------------------------|
| **10 Mar 2025**  | Spec Rev A received. Quote Q25-118 sent 24 March, ordered 29 April                       |
| **8 Apr**        | Trade of four approaches. One cavity scored first                                        |
| **15 Apr**       | D1 calculated. Misses both limits. Altar Valley told 0.60 nm and 85% do not fit together |
| **12 May**       | Rev B. FWHM 0.80 nm. D2 frozen 20 May                                                    |
| **17 to 19 Jun** | Run 1, R-2217 (D2, fused silica). On target by the TLS                                   |
| **1 to 8 Jul**   | Cary reads 0.29 nm short. Wrongly put down to venting. Offset adopted                    |
| **12 Aug**       | Rev C. f/10 beam, cold, FWHM 1.00 nm. D2 and D3 ruled out, D4 chosen by 22 August        |
| **9 to 10 Sep**  | PDR. Filter RFAs raised                                                                  |
| **15 to 22 Sep** | Run 2, R-2241 (D4, fused silica). Read as on target. In fact 0.29 nm long                |
| **24 Sep**       | Coated face found bent by 1.6 waves                                                      |
| **3 to 6 Oct**   | D5: N-BK7, 5 mm, balanced rear coating. Redline 1 agreed. Aim point not redone           |
| **17 Oct**       | Wavefront of the bare glass, M-1017                                                      |
| **4 to 7 Nov**   | Run 3, R-2263 (D5). Scans 12 and 13 November, acceptance 14 November                     |
| **18 to 19 Nov** | Qualification of S/N 09. N-BK7 measured at 0.0030 nm per °C                              |
| **20 Nov**       | S/N 02 and 03 shipped                                                                    |
| **10 to 11 Dec** | Altar Valley bench check of S/N 02. We wrongly called it normal                          |
| **Jan 2026**     | Both errors found while preparing this record                                            |

#### Appendix B. Method and sources

**How transmission in use is worked out.** We start from the measured scan of the part, not from the design. (1) Convert the Cary scale to vacuum with the standard formula for air (Ciddor 1996). (2) Move the passband for each ray angle, using the effective index of 1.57 fitted to our own tilt scans. (3) Average over a uniformly filled f/10 cone. (4) Move the result for temperature with the measured 0.0030 nm per °C. (5) Read it at the laser line, with ±0.03 nm of drift. A separate layer model gives the same shift in the cone (0.271 nm, against 0.271) and the same width (0.91 nm).

**How sure we are of S/N 10 and 12.** The lab center has to fall between 1064.43 and 1064.68 nm on the Cary. S/N 10 reads 1064.53 and S/N 12 reads 1064.50. The Cary’s own tolerance is 0.05 nm, and its last lamp check was within 0.011 nm. Both parts stay inside if the reading is off by the full tolerance. The six-month lamp check is due this month and should be done before the repeat scans. The temperature value comes from S/N 09, a sister part, not from S/N 10 or 12.

**Sources.** AVA-SPEC-0317 Rev C redline 1. AVA-ICD-0322 Rev C. TERN PDR RFA log. Pantano quote Q25-118, procedure QP-07 Rev F, report M-1017, and the job 10418 design sheets, characterization data, R-2263 scans and acceptance sheet. Altar Valley and Pantano emails, 9 May 2025 to 8 January 2026. Dates and decisions come from our internal job log, which is not attached.

**Not included.** Layer-by-layer thicknesses and chamber settings are not released, under term 7 of the quote. The numbers in this record do not depend on them. They can be followed in the workbook, TERN_filter_numbers.xlsx.

## TERN\_filter\_numbers.xlsx

[Open the file](output/TERN_filter_numbers.xlsx) · Excel workbook, 272 KB

**Sheet: Guide**

| 1064 nm receiver filter: the numbers behind the design process record |   |   |
|---|---|---|
| Job 10418. PO AVA-25-0091. AVA-SPEC-0317 Rev C redline 1. AVA-ICD-0322 Rev C. Goes with the Word record of the same job. |   |   |
| Sheet | What it holds | Feeds section of the record |
| Inputs | Laser, beam, temperatures, limits. Change a number here and everything follows | All |
| Spec history | Requirements, revision by revision | 3 |
| Trade Apr 2025 | First trade of four architectures | 4 |
| Designs | Designs D1 to D5 against the spec of the day | 4, RFA-07 |
| Air and vacuum | The 0.29 nm between our two instruments, explained | 5.1, RFA-08 |
| Temperature | Movement with temperature, both glasses | 5.2, RFA-12 |
| Tilt | Movement with angle, gives the effective index | Method |
| Target | The aim point as used and as it should have been | 5.1, 5.2 |
| Scans | Raw scans of S/N 02, 03, 10 and 12, with center and width | 6 |
| Beam | How the f/10 beam spreads over angle | Method |
| In-use curves | Each part as the f/10 beam sees it | 6, RFA-09, RFA-11 |
| In use | Transmission at the laser line, case by case | RFA-09 |
| Bench check | AVA bench readings against prediction | 5.1, RFA-09 |
| Shims | Tilting S/N 02 | RFA-11 |
| Blocking | Raw blocking scan and its floor | RFA-14 |
| Wavefront | What was measured and when. Focus shift | RFA-12, RFA-15 |
| Compliance | Para by para, four parts | 6 |
| RFA status | Proposed status of the seven filter RFAs | 7 |
| Blue numbers are typed in from source documents. Black numbers are formulas. Yellow marks results used in the record. |   |   |
| All wavelengths are in nm. Where it matters the label says air or vacuum. The laser line is a vacuum wavelength. Cary readings are air wavelengths. |   |   |
| To follow the main result: Scans, then Beam, then In-use curves, then In use. |   |   |
| Layer thicknesses and process settings are not included (quote Q25-118, term 7). |   |   |

**Sheet: Inputs**

| Inputs used by the other sheets |   |   |   |
|---|---|---|---|
| Blue = a number typed in from a source document. Black = a formula. |   |   |   |
| Item | Value | Unit | Source |
| Laser line, vacuum wavelength | 1064.48 | nm | AVA-ICD-0322 Rev C section 2. AVA wavemeter, 3 Mar 2025, vacuum |
| Laser drift, either way | 0.03 | nm | AVA-SPEC-0317 3.1 |
| Filter temperature, coldest | -15 | C | AVA-ICD-0322 section 4 |
| Filter temperature, middle | -5 | C | AVA-ICD-0322 section 4 |
| Filter temperature, warmest | 5 | C | AVA-ICD-0322 section 4 |
| Lab temperature | 22.5 | C | Cary scans and AVA bench, 10 Dec 2025 |
| Focal ratio of the beam | 10 | f/ | AVA-ICD-0322 section 3, uniformly filled round pupil |
| Cone half-angle | 2.8624 | deg | From the focal ratio |
| Chief-ray alignment tolerance | 0.3 | deg | AVA-ICD-0322 section 3 |
| Effective index of the filter coating | 1.5662 | - | Fitted to our own tilt scans, sheet Tilt |
| Movement with temperature, coating on fused silica | 0.0096 | nm/C | Fitted, sheet Temperature |
| Movement with temperature, coating on N-BK7 | 0.003 | nm/C | Fitted, sheet Temperature |
| Transmission required at the laser line | 85 | % | AVA-SPEC-0317 3.2 |
| FWHM in use, limit | 1 | nm | AVA-SPEC-0317 3.3 |
| Index of standard air at the laser line | 1.0003 | - | Ciddor (1996) formula, standard air 15 C, 101.325 kPa. NIST lamp lines "in air" are on this scale |
| Wavelength in vacuum minus wavelength in air | 0.2916 | nm | Same light, two ways of stating its wavelength |
| Shift of the passband for light arriving at angle A:  shift = laser x sin(A)^2 / (2 x n\_eff^2), always toward shorter wavelength. |   |   |   |

**Sheet: Spec history**

| What was asked for, and how it moved |   |   |   |   |
|---|---|---|---|---|
| Source: change record in AVA-SPEC-0317 and AVA-ICD-0322. |   |   |   |   |
| Item | Rev A, 10 Mar 2025 | Rev B, 12 May 2025 | Rev C, 12 Aug 2025 | Rev C redline 1, 6 Oct 2025 |
| Where the filter sits | Collimated beam | Collimated beam | Converging f/10 beam | Converging f/10 beam |
| Tilt to the beam (deg) | 3 | 3 | 0 | 0 |
| Beam half-angle (deg) | 0.4 | 0.4 | 2.8624 | 2.8624 |
| Coldest (C) | 15 | 15 | -15 | -15 |
| Warmest (C) | 25 | 25 | 5 | 5 |
| FWHM in use, max (nm) | 0.6 | 0.8 | 1 | 1 |
| T at laser line, min | 0.85 | 0.85 | 0.85 | 0.85 |
| Long-wave blocking to (nm) | 1150 | 1100 | 1100 | 1100 |
| Thickness (mm) | 3.5 | 3.5 | 3.5 | 5 |
| Substrate | Fused silica | Fused silica | Fused silica | Fused silica or N-BK7 |

**Sheet: Trade Apr 2025**

| Architecture trade of 8 April 2025, against Rev A (FWHM 0.60 nm) |   |   |   |   |   |
|---|---|---|---|---|---|
| Score 1 poor to 5 good. One cavity scored highest. The sheet was never redone for Rev C, so it is not the basis for three cavities. That basis is on sheet Designs. |   |   |   |   |   |
| Criterion | Weight | One cavity | Two cavities | Three cavities | One cavity in an oven |
| T at laser line over temp and laser drift | 5 | 2 | 4 | 5 | 5 |
| FWHM | 4 | 5 | 2 | 1 | 5 |
| Out-of-band skirts | 2 | 2 | 4 | 5 | 2 |
| Run length and risk | 3 | 5 | 4 | 2 | 5 |
| Mass and power on gondola | 4 | 5 | 5 | 5 | 1 |
| Cost | 2 | 5 | 4 | 2 | 1 |
| Weighted total |   | 79 | 76 | 69 | 70 |
| Rank |   | 1 | 2 | 4 | 3 |

**Sheet: Designs**

| Five designs, calculated performance, against the spec in force at the time |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calculated with our layer model (average of both polarizations). Values typed from the job design sheet, 15 Apr to 3 Oct 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every worst case used 0.0095 nm/C, right for fused silica. The D5 cell was blank in the job sheet: it is filled here from the measured S/N 10 scan, centered, with the N-BK7 value. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Design | Date | Spec rev | Cavities | Layers, filter side | Thickness, filter side (um) | Substrate | FWHM, straight-on (nm) | FWHM in use (nm) | Worst T in use, perfectly placed | FWHM limit then (nm) | FWHM met? | T met? | Outcome |
| D1 | 2025-04-15 | A | 1 | 35 | 5.6 | Fused silica, 3.5 mm | 0.554 | 0.607 | 0.822 | 0.6 | NO | NO | Missed both. Not built. |
| D2 | 2025-05-20 | B | 2 | 63 | 10.8 | Fused silica, 3.5 mm | 0.702 | 0.722 | 0.939 | 0.8 | yes | yes | Built, run R-2217. Met Rev B. |
| D2 (re-check) | 2025-08-14 | C | 2 | 63 | 10.8 | Fused silica, 3.5 mm | 0.702 | 0.767 | 0.842 | 1 | yes | NO | Same design checked in the f/10 beam. Missed T. Dropped. |
| D3 | 2025-08-19 | C | 2 | 55 | 11 | Fused silica, 3.5 mm | 0.983 | 1.037 | 0.916 | 1 | NO | yes | T good, too wide. Not built. |
| D4 | 2025-08-22 | C | 3 | 87 | 16.2 | Fused silica, 3.5 mm | 0.862 | 0.906 | 0.912 | 1 | yes | yes | Met both. Built, run R-2241 (development). |
| D5 | 2025-10-03 | C redline 1 | 3 | 87 | 16.2 | N-BK7, 5.0 mm | 0.862 | 0.906 | 0.9318 | 1 | yes | yes | D4 layers on N-BK7, 5 mm. Built, run R-2263 (production). |

**Sheet: Air and vacuum**

| Same part, two instruments: is the 0.29 nm a real shift of the filter? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The tunable laser (TLS) reports vacuum wavelength. The Cary is checked against lamp lines listed in air, so it reports air wavelength. |   |   |   |   |   |   |   |   |
| If the filter moved when the chamber was vented, the TLS would see it too. It did not. |   |   |   |   |   |   |   |   |
| Run | Part | Substrate | TLS, part under vacuum (nm) | TLS, same part in lab air (nm) | Cary, lab air (nm) | TLS minus Cary (nm) | Predicted: vacuum minus air (nm) | Left over (nm) |
| R-2217 | Witness W1 | Fused silica | 1065.08 |   | 1064.79 | 0.293 | 0.2917 | 0.0013 |
| R-2217 | Witness W1 | Fused silica |   | 1065.09 | 1064.79 | 0.294 | 0.2917 | 0.0023 |
| R-2241 | Witness W1 | Fused silica | 1065.3 |   | 1065.01 | 0.289 | 0.2918 | -0.0028 |
| R-2263 | S/N 04 | N-BK7 | 1065.28 |   | 1064.98 | 0.297 | 0.2918 | 0.0052 |
| Average |   |   |   |   |   | 0.2933 | 0.2918 | 0.0015 |
| Did the part move when it left vacuum?  TLS in air minus TLS in vacuum, W1 (nm) |   |   |   |   |   | 0.003 |   |   |
| Lamp check of the Cary, 2 July 2025 (QP-07 section 6) |   |   |   |   |   |   |   |   |
| Lamp | Line, NIST, in air (nm) | Cary reading (nm) | Error (nm) | Line in vacuum (nm) | Error if the Cary were reading vacuum (nm) |   |   |   |
| Hg | 546.074 | 546.08 | 0.006 | 546.226 | -0.1458 |   |   |   |
| Ar | 763.511 | 763.51 | -0.001 | 763.721 | -0.2112 |   |   |   |
| Ar | 912.297 | 912.29 | -0.007 | 912.547 | -0.2574 |   |   |   |
| Ar | 965.779 | 965.79 | 0.011 | 966.044 | -0.2539 |   |   |   |
| Hg | 1013.98 | 1013.98 | 0.004 | 1014.25 | -0.274 |   |   |   |

**Sheet: Temperature**

| Passband center against part temperature |   |   |   |   |   |
|---|---|---|---|---|---|
| Cary with cold cell, dry nitrogen, straight-on. Fused silica measured 15 Jul 2025, N-BK7 measured 19 Nov 2025. Slope is a straight-line fit. |   |   |   |   |   |
| Part | Substrate | Temp (C) | Center (nm) | Slope (nm/C) | Note |
| W1 (R-2217) | Fused silica | -20 | 1064.38 | 0.0096 | The value in the target budget (0.0095) was right for fused silica |
| W1 (R-2217) | Fused silica | -5 | 1064.53 |   |   |
| W1 (R-2217) | Fused silica | 10 | 1064.67 |   |   |
| W1 (R-2217) | Fused silica | 22.5 | 1064.79 |   |   |
| W1 (R-2217) | Fused silica | 40 | 1064.96 |   |   |
| W1 (R-2217) | Fused silica | 60 | 1065.15 |   |   |
| S/N 09 (R-2263) | N-BK7 | -20 | 1064.41 | 0.003 | Measured 19 Nov, after the run was coated and accepted. The target had used 0.0095 |
| S/N 09 (R-2263) | N-BK7 | -5 | 1064.45 |   |   |
| S/N 09 (R-2263) | N-BK7 | 10 | 1064.5 | 3.1635 | Fused silica moves this many times as much as N-BK7 |
| S/N 09 (R-2263) | N-BK7 | 22.5 | 1064.54 |   |   |
| S/N 09 (R-2263) | N-BK7 | 40 | 1064.59 |   |   |
| S/N 09 (R-2263) | N-BK7 | 60 | 1064.65 |   |   |

**Sheet: Tilt**

| Passband center against tilt, collimated beam |   |   |   |   |
|---|---|---|---|---|
| Cary, 22.5 C. Fit: center = center at zero - slope x sin(angle)^2, and n\_eff = SQRT(center / (2 x slope)). |   |   |   |   |
| Part | Angle (deg) | Center (nm) | sin(angle)^2 | Fit minus data (nm) |
| W1 (R-2217), design D2 | 0 | 1064.8 | 0 | -0.0021 |
| W1 (R-2217), design D2 | 2 | 1064.53 | 0.0012 | 0.0031 |
| W1 (R-2217), design D2 | 3 | 1064.22 | 0.0027 | -0.0023 |
| W1 (R-2217), design D2 | 4 | 1063.77 | 0.0049 | 0.002 |
| W1 (R-2217), design D2 | 6 | 1062.5 | 0.0109 | -0.0007 |
| W1 (R-2241), design D4 | 0 | 1065.01 | 0 | 0.0005 |
| W1 (R-2241), design D4 | 1 | 1064.95 | 0.0003 | -0.0026 |
| W1 (R-2241), design D4 | 2 | 1064.75 | 0.0012 | 0.0011 |
| W1 (R-2241), design D4 | 3 | 1064.41 | 0.0027 | 0.0029 |
| W1 (R-2241), design D4 | 4 | 1063.96 | 0.0049 | -0.0029 |
| W1 (R-2241), design D4 | 5 | 1063.36 | 0.0076 | 0.0014 |
| W1 (R-2241), design D4 | 6 | 1062.64 | 0.0109 | -0.0005 |
| Fitted effective index | n\_eff |   |   |   |
| Design D2 | 1.5922 |   |   |   |
| Designs D4 and D5 (used here) | 1.5662 |   |   |   |

**Sheet: Target**

| Where the peak was aimed, and where it should have been aimed |   |   |   |   |
|---|---|---|---|---|
| Column B is the budget used for the production run. Column C is the same budget with the two errors put right. |   |   |   |   |
| Line | As used for R-2263 | Corrected | Difference (nm) | Note |
| Laser line, vacuum (nm) | 1064.48 | 1064.48 | 0 |   |
| Add back for the angles in the f/10 beam (nm) | 0.271 | 0.271 | 0 | Layer model. The tilt fit gives the same: see the check below |
| Movement with temperature (nm/C) | 0.0095 | 0.003 | 0.0065 | ERROR 2: fused silica value carried over to N-BK7 |
| Lab temperature minus middle of flight range (C) | 27.5 | 27.5 | 0 |   |
| Add back for temperature (nm) | 0.2612 | 0.0831 | 0.1781 |   |
| Target in the lab, vacuum wavelength (nm) | 1065.01 | 1064.83 | 0.1781 | What the tunable laser (TLS) should read |
| Offset added to the aim point (nm) | 0.29 | 0 | 0.29 | ERROR 1: added after 8 Jul 2025. Not needed |
| Center expected in the chamber, vacuum wavelength (nm) | 1065.3 | 1064.83 | 0.4681 | In-chamber reading on S/N 04 was 1065.277 |
| What the Cary should read, air wavelength (nm) | 1065.01 | 1064.54 | 0.4698 | As used, the vacuum target was compared with an air reading |
| Size of each error | nm |   |   | Would this error alone have failed 3.2? |
| Error 1: air reading compared with a vacuum target | 0.2916 |   |   | Yes. It is more than the room available on the long side (0.13 nm) |
| Error 2: temperature term not redone for N-BK7 | 0.1781 |   |   | Yes. It is more than the room available on the long side (0.13 nm) |
| Both together: how far long the run was aimed | 0.4697 |   |   |   |
| Check: average shift in the f/10 beam from the tilt fit (nm) | 0.2706 |   |   | Against 0.271 from the layer model |

**Sheet: Scans**

| Cary scans of the parts in question, 12 Nov 2025, transmission in percent |   |   |   |   |   |
|---|---|---|---|---|---|
| Straight-on, collimated, 5 mm spot at part center, 22.5 C, slit 0.10 nm, step 0.02 nm. Raw data, columns A and C to F. Column B turns the Cary reading into vacuum wavelength. |   |   |   |   |   |
| Summary |   | S/N 02 | S/N 03 | S/N 10 | S/N 12 |
| Highest T (%) |   | 94.75 | 95.22 | 95.19 | 95.1 |
| Half of highest |   | 47.375 | 47.61 | 47.595 | 47.55 |
| Rough middle of the passband (nm) |   | 1065 | 1065.01 | 1064.53 | 1064.5 |
| Short-side half-power point, air (nm) |   | 1064.57 | 1064.58 | 1064.1 | 1064.07 |
| Long-side half-power point, air (nm) |   | 1065.43 | 1065.45 | 1064.97 | 1064.93 |
| Center, air (nm) |   | 1065 | 1065.01 | 1064.53 | 1064.5 |
| Center, vacuum (nm) |   | 1065.29 | 1065.3 | 1064.82 | 1064.79 |
| FWHM, straight-on (nm) |   | 0.8699 | 0.8697 | 0.8698 | 0.8696 |
| Cary wavelength, air (nm) | Same, vacuum (nm) | S/N 02 | S/N 03 | S/N 10 | S/N 12 |
| 1062 | 1062.29 | 0.03 | -0.04 | -0.03 | -0.04 |
| 1062.02 | 1062.31 | -0.05 | 0.02 | -0.01 | -0.02 |
| 1062.04 | 1062.33 | -0.02 | 0.03 | -0.04 | 0.07 |
| 1062.06 | 1062.35 | -0.07 | -0.02 | 0 | -0.04 |
| 1062.08 | 1062.37 | 0 | -0.01 | 0.01 | 0.03 |
| 1062.1 | 1062.39 | -0.04 | 0.02 | 0.03 | 0.07 |
| 1062.12 | 1062.41 | -0.01 | 0.03 | 0.01 | 0.02 |
| 1062.14 | 1062.43 | -0.01 | 0 | -0.02 | 0.05 |
| 1062.16 | 1062.45 | 0.02 | 0.01 | 0.02 | -0.05 |
| 1062.18 | 1062.47 | -0.05 | -0.03 | -0.03 | 0.01 |
| 1062.2 | 1062.49 | -0.03 | 0 | 0.01 | 0.03 |
| 1062.22 | 1062.51 | 0 | 0.04 | 0.04 | 0.01 |
| 1062.24 | 1062.53 | -0.01 | 0.03 | 0.03 | 0.05 |
| 1062.26 | 1062.55 | -0.01 | 0.04 | -0.07 | 0 |
| 1062.28 | 1062.57 | -0.02 | -0.02 | 0.02 | 0.02 |
| 1062.3 | 1062.59 | 0.02 | 0.01 | -0.03 | -0.02 |
| 1062.32 | 1062.61 | 0.01 | 0.02 | 0.01 | 0.01 |
| 1062.34 | 1062.63 | -0.03 | 0.01 | 0.05 | -0.01 |
| 1062.36 | 1062.65 | 0 | 0.02 | -0.07 | 0.01 |
| 1062.38 | 1062.67 | 0 | 0 | -0.02 | 0 |
| 1062.4 | 1062.69 | -0.01 | -0.01 | 0.02 | 0.03 |
| 1062.42 | 1062.71 | -0.01 | 0.03 | 0.03 | 0.04 |
| 1062.44 | 1062.73 | -0.01 | -0.06 | 0.05 | -0.02 |
| 1062.46 | 1062.75 | 0.06 | -0.03 | 0.04 | 0.03 |
| 1062.48 | 1062.77 | 0.06 | -0.01 | -0.01 | 0.03 |
| 1062.5 | 1062.79 | -0.01 | 0.04 | 0.03 | 0.02 |
| 1062.52 | 1062.81 | -0.05 | -0.02 | 0 | -0.03 |
| 1062.54 | 1062.83 | 0.02 | -0.01 | -0.02 | 0.08 |
| 1062.56 | 1062.85 | 0.02 | 0.02 | -0.01 | 0.01 |
| 1062.58 | 1062.87 | 0.03 | 0.02 | 0.01 | 0.05 |
| 1062.6 | 1062.89 | 0.01 | 0.03 | 0.01 | 0.02 |
| 1062.62 | 1062.91 | 0.03 | -0.02 | -0.01 | -0.02 |
| 1062.64 | 1062.93 | -0.05 | -0.03 | 0.01 | -0.03 |
| 1062.66 | 1062.95 | -0.01 | -0.01 | 0.01 | 0.07 |
| 1062.68 | 1062.97 | -0.03 | -0.03 | 0 | -0.02 |
| 1062.7 | 1062.99 | -0.01 | 0.05 | 0.03 | 0 |
| 1062.72 | 1063.01 | 0.02 | 0.01 | 0 | 0.03 |
| 1062.74 | 1063.03 | 0.06 | -0.07 | 0.02 | 0.04 |
| 1062.76 | 1063.05 | 0.04 | 0.02 | 0.04 | -0.03 |
| 1062.78 | 1063.07 | -0.01 | 0.02 | 0.01 | 0.04 |
| 1062.8 | 1063.09 | 0.05 | -0.04 | -0.03 | 0.01 |
| 1062.82 | 1063.11 | 0.02 | -0.02 | -0.02 | 0.06 |
| 1062.84 | 1063.13 | 0 | 0.04 | 0.01 | 0.04 |
| 1062.86 | 1063.15 | -0.02 | 0.02 | 0.03 | 0.01 |
| 1062.88 | 1063.17 | 0.01 | -0.04 | 0 | 0 |
| 1062.9 | 1063.19 | -0.01 | 0.02 | -0.01 | 0.01 |
| 1062.92 | 1063.21 | 0.01 | -0.03 | 0.06 | 0.02 |
| 1062.94 | 1063.23 | 0.05 | 0 | -0.01 | -0.03 |

… (253 more rows in the original file)

**Sheet: Beam**

| How the f/10 beam spreads over angle, for each tilt of the filter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each ray meets the filter at some angle A and sees the passband moved short by laser x sin(A)^2/(2 x n\_eff^2). This sheet finds what share of the beam has each shift, in steps of 0.02 nm (the step of the scan). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of the beam with a shift below s = overlap area of two circles: the pupil (radius = cone half-angle) and a circle of radius A(s) centered one tilt angle away. Small-angle geometry, uniform pupil. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift, upper edge of step (nm) | Angle A at that shift (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share below: tilt (deg) | Share in step: tilt (deg) | Share in step: tilt (deg) | Share in step: tilt (deg) | Share in step: tilt (deg) |
| Tilt (deg) |   | 0 | 0.3 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 0 | 0.3 | 0.5 | 1 |
| 0.01 | 0.389 | 0.0185 | 0.0185 | 0.0185 | 0.0185 | 0.0185 | 0.0185 | 0.0183 | 0.005 | 0 | 0 | 0.0185 | 0.0185 | 0.0185 | 0.0185 |
| 0.03 | 0.6737 | 0.0554 | 0.0554 | 0.0554 | 0.0554 | 0.0554 | 0.0554 | 0.0448 | 0.0193 | 0.0004 | 0 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.05 | 0.8697 | 0.0923 | 0.0923 | 0.0923 | 0.0923 | 0.0923 | 0.0923 | 0.0674 | 0.0341 | 0.0065 | 0 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.07 | 1.0291 | 0.1293 | 0.1293 | 0.1293 | 0.1293 | 0.1293 | 0.1233 | 0.0885 | 0.049 | 0.0151 | 0 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.09 | 1.1669 | 0.1662 | 0.1662 | 0.1662 | 0.1662 | 0.1662 | 0.1506 | 0.1086 | 0.0638 | 0.0247 | 0.0003 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.11 | 1.29 | 0.2031 | 0.2031 | 0.2031 | 0.2031 | 0.2031 | 0.1758 | 0.1278 | 0.0785 | 0.0349 | 0.0041 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.13 | 1.4024 | 0.24 | 0.24 | 0.24 | 0.24 | 0.2391 | 0.1997 | 0.1465 | 0.0931 | 0.0454 | 0.0095 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.15 | 1.5064 | 0.277 | 0.277 | 0.277 | 0.277 | 0.2702 | 0.2224 | 0.1647 | 0.1076 | 0.0562 | 0.016 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.17 | 1.6037 | 0.3139 | 0.3139 | 0.3139 | 0.3139 | 0.2987 | 0.2443 | 0.1825 | 0.1219 | 0.0672 | 0.0231 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.19 | 1.6954 | 0.3508 | 0.3508 | 0.3508 | 0.3508 | 0.3256 | 0.2654 | 0.1998 | 0.1361 | 0.0783 | 0.0307 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.21 | 1.7824 | 0.3878 | 0.3878 | 0.3878 | 0.3878 | 0.351 | 0.2858 | 0.2168 | 0.1501 | 0.0895 | 0.0387 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.23 | 1.8654 | 0.4247 | 0.4247 | 0.4247 | 0.4247 | 0.3753 | 0.3057 | 0.2335 | 0.164 | 0.1007 | 0.047 | 0.0369 | 0.0369 | 0.0369 | 0.0369 |
| 0.25 | 1.9448 | 0.4616 | 0.4616 | 0.4616 | 0.4575 | 0.3987 | 0.325 | 0.2499 | 0.1778 | 0.1119 | 0.0555 | 0.0369 | 0.0369 | 0.0369 | 0.0329 |
| 0.27 | 2.0211 | 0.4986 | 0.4986 | 0.4986 | 0.4874 | 0.4212 | 0.3439 | 0.266 | 0.1914 | 0.1232 | 0.0641 | 0.0369 | 0.0369 | 0.0369 | 0.0298 |
| 0.29 | 2.0946 | 0.5355 | 0.5355 | 0.5355 | 0.5153 | 0.443 | 0.3623 | 0.2818 | 0.205 | 0.1344 | 0.0729 | 0.0369 | 0.0369 | 0.0369 | 0.0279 |
| 0.31 | 2.1656 | 0.5724 | 0.5724 | 0.5724 | 0.5417 | 0.464 | 0.3803 | 0.2974 | 0.2184 | 0.1457 | 0.0819 | 0.0369 | 0.0369 | 0.0369 | 0.0264 |
| 0.33 | 2.2344 | 0.6093 | 0.6093 | 0.6093 | 0.5668 | 0.4845 | 0.3979 | 0.3127 | 0.2316 | 0.1569 | 0.0909 | 0.0369 | 0.0369 | 0.0369 | 0.0251 |
| 0.35 | 2.3011 | 0.6463 | 0.6463 | 0.6463 | 0.5907 | 0.5043 | 0.4151 | 0.3278 | 0.2448 | 0.1681 | 0.1 | 0.0369 | 0.0369 | 0.0369 | 0.024 |
| 0.37 | 2.366 | 0.6832 | 0.6832 | 0.6831 | 0.6137 | 0.5236 | 0.432 | 0.3427 | 0.2578 | 0.1793 | 0.1092 | 0.0369 | 0.0369 | 0.0369 | 0.023 |
| 0.39 | 2.4291 | 0.7201 | 0.7201 | 0.7154 | 0.6358 | 0.5424 | 0.4486 | 0.3573 | 0.2707 | 0.1904 | 0.1185 | 0.0369 | 0.0369 | 0.0323 | 0.0221 |
| 0.41 | 2.4906 | 0.7571 | 0.7571 | 0.7442 | 0.657 | 0.5607 | 0.4648 | 0.3718 | 0.2835 | 0.2015 | 0.1278 | 0.0369 | 0.0369 | 0.0288 | 0.0212 |
| 0.43 | 2.5506 | 0.794 | 0.794 | 0.7707 | 0.6774 | 0.5785 | 0.4807 | 0.3861 | 0.2961 | 0.2125 | 0.1371 | 0.0369 | 0.0369 | 0.0265 | 0.0204 |
| 0.45 | 2.6092 | 0.8309 | 0.8272 | 0.7953 | 0.6971 | 0.5959 | 0.4963 | 0.4001 | 0.3087 | 0.2235 | 0.1464 | 0.0369 | 0.0332 | 0.0246 | 0.0197 |
| 0.47 | 2.6666 | 0.8679 | 0.8552 | 0.8183 | 0.7161 | 0.6129 | 0.5117 | 0.414 | 0.3211 | 0.2345 | 0.1558 | 0.0369 | 0.028 | 0.023 | 0.019 |
| 0.49 | 2.7227 | 0.9048 | 0.8801 | 0.8398 | 0.7344 | 0.6294 | 0.5268 | 0.4277 | 0.3335 | 0.2454 | 0.1651 | 0.0369 | 0.0249 | 0.0215 | 0.0183 |
| 0.51 | 2.7777 | 0.9417 | 0.9025 | 0.8599 | 0.7521 | 0.6456 | 0.5416 | 0.4412 | 0.3457 | 0.2562 | 0.1745 | 0.0369 | 0.0224 | 0.0201 | 0.0177 |
| 0.53 | 2.8317 | 0.9786 | 0.9226 | 0.8786 | 0.7691 | 0.6613 | 0.5561 | 0.4546 | 0.3578 | 0.267 | 0.1839 | 0.0369 | 0.0201 | 0.0188 | 0.0171 |
| 0.55 | 2.8846 | 1 | 0.9407 | 0.8962 | 0.7856 | 0.6767 | 0.5704 | 0.4677 | 0.3698 | 0.2778 | 0.1932 | 0.0214 | 0.018 | 0.0175 | 0.0164 |
| 0.57 | 2.9366 | 1 | 0.9566 | 0.9125 | 0.8015 | 0.6917 | 0.5844 | 0.4807 | 0.3816 | 0.2884 | 0.2026 | 0 | 0.016 | 0.0163 | 0.0159 |
| 0.59 | 2.9877 | 1 | 0.9705 | 0.9276 | 0.8167 | 0.7064 | 0.5982 | 0.4936 | 0.3934 | 0.2991 | 0.212 | 0 | 0.0139 | 0.0151 | 0.0153 |
| 0.61 | 3.0379 | 1 | 0.9823 | 0.9415 | 0.8315 | 0.7207 | 0.6118 | 0.5062 | 0.4051 | 0.3096 | 0.2213 | 0 | 0.0118 | 0.0139 | 0.0147 |
| 0.63 | 3.0873 | 1 | 0.9917 | 0.9543 | 0.8456 | 0.7346 | 0.6251 | 0.5187 | 0.4166 | 0.3201 | 0.2306 | 0 | 0.0094 | 0.0127 | 0.0142 |
| 0.65 | 3.1359 | 1 | 0.9983 | 0.9658 | 0.8593 | 0.7482 | 0.6382 | 0.5311 | 0.4281 | 0.3306 | 0.2399 | 0 | 0.0066 | 0.0115 | 0.0136 |
| 0.67 | 3.1838 | 1 | 1 | 0.976 | 0.8724 | 0.7615 | 0.6511 | 0.5433 | 0.4394 | 0.3409 | 0.2492 | 0 | 0.0017 | 0.0102 | 0.0131 |
| 0.69 | 3.231 | 1 | 1 | 0.9848 | 0.8849 | 0.7745 | 0.6637 | 0.5553 | 0.4507 | 0.3513 | 0.2585 | 0 | 0 | 0.0088 | 0.0125 |
| 0.71 | 3.2774 | 1 | 1 | 0.9921 | 0.8969 | 0.7871 | 0.6762 | 0.5672 | 0.4618 | 0.3615 | 0.2677 | 0 | 0 | 0.0073 | 0.012 |
| 0.73 | 3.3233 | 1 | 1 | 0.9975 | 0.9084 | 0.7994 | 0.6884 | 0.5789 | 0.4729 | 0.3717 | 0.2769 | 0 | 0 | 0.0054 | 0.0115 |
| 0.75 | 3.3685 | 1 | 1 | 1 | 0.9193 | 0.8114 | 0.7004 | 0.5905 | 0.4838 | 0.3818 | 0.2861 | 0 | 0 | 0.0025 | 0.0109 |
| 0.77 | 3.4131 | 1 | 1 | 1 | 0.9297 | 0.8231 | 0.7121 | 0.6019 | 0.4946 | 0.3919 | 0.2953 | 0 | 0 | 0 | 0.0104 |
| 0.79 | 3.4572 | 1 | 1 | 1 | 0.9395 | 0.8345 | 0.7237 | 0.6132 | 0.5053 | 0.4019 | 0.3044 | 0 | 0 | 0 | 0.0098 |
| 0.81 | 3.5006 | 1 | 1 | 1 | 0.9488 | 0.8455 | 0.7351 | 0.6243 | 0.516 | 0.4118 | 0.3135 | 0 | 0 | 0 | 0.0093 |
| 0.83 | 3.5436 | 1 | 1 | 1 | 0.9575 | 0.8562 | 0.7462 | 0.6353 | 0.5265 | 0.4217 | 0.3226 | 0 | 0 | 0 | 0.0087 |
| 0.85 | 3.586 | 1 | 1 | 1 | 0.9655 | 0.8666 | 0.7572 | 0.6461 | 0.5369 | 0.4315 | 0.3316 | 0 | 0 | 0 | 0.0081 |
| 0.87 | 3.628 | 1 | 1 | 1 | 0.973 | 0.8767 | 0.7679 | 0.6568 | 0.5472 | 0.4413 | 0.3406 | 0 | 0 | 0 | 0.0074 |
| 0.89 | 3.6694 | 1 | 1 | 1 | 0.9797 | 0.8865 | 0.7784 | 0.6674 | 0.5575 | 0.4509 | 0.3495 | 0 | 0 | 0 | 0.0068 |
| 0.91 | 3.7104 | 1 | 1 | 1 | 0.9858 | 0.896 | 0.7888 | 0.6778 | 0.5676 | 0.4605 | 0.3585 | 0 | 0 | 0 | 0.0061 |
| 0.93 | 3.751 | 1 | 1 | 1 | 0.991 | 0.9051 | 0.7989 | 0.6881 | 0.5776 | 0.4701 | 0.3673 | 0 | 0 | 0 | 0.0053 |
| 0.95 | 3.7911 | 1 | 1 | 1 | 0.9954 | 0.9139 | 0.8088 | 0.6982 | 0.5875 | 0.4796 | 0.3762 | 0 | 0 | 0 | 0.0044 |
| 0.97 | 3.8308 | 1 | 1 | 1 | 0.9986 | 0.9224 | 0.8185 | 0.7082 | 0.5974 | 0.489 | 0.385 | 0 | 0 | 0 | 0.0032 |
| 0.99 | 3.8701 | 1 | 1 | 1 | 1 | 0.9306 | 0.828 | 0.718 | 0.6071 | 0.4983 | 0.3938 | 0 | 0 | 0 | 0.0014 |
| 1.01 | 3.909 | 1 | 1 | 1 | 1 | 0.9384 | 0.8373 | 0.7278 | 0.6167 | 0.5076 | 0.4025 | 0 | 0 | 0 | 0 |
| 1.03 | 3.9475 | 1 | 1 | 1 | 1 | 0.9459 | 0.8464 | 0.7373 | 0.6263 | 0.5168 | 0.4112 | 0 | 0 | 0 | 0 |
| 1.05 | 3.9857 | 1 | 1 | 1 | 1 | 0.953 | 0.8553 | 0.7467 | 0.6357 | 0.5259 | 0.4198 | 0 | 0 | 0 | 0 |
| 1.07 | 4.0234 | 1 | 1 | 1 | 1 | 0.9597 | 0.864 | 0.756 | 0.645 | 0.535 | 0.4284 | 0 | 0 | 0 | 0 |
| 1.09 | 4.0609 | 1 | 1 | 1 | 1 | 0.9661 | 0.8725 | 0.7652 | 0.6543 | 0.544 | 0.437 | 0 | 0 | 0 | 0 |

… (112 more rows and more columns in the original file)

**Sheet: In-use curves**

| Passband as the f/10 beam sees it, part at 22.5 C, transmission in percent |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each value = sum over the beam of (share of beam with shift s) x (scan of the part at wavelength + s). Shares from sheet Beam, scans from sheet Scans. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FWHM rows use half of the highest point of each curve. Rows run to 1066.20 nm, where the curves are back at zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 02 | S/N 03 | S/N 03 | S/N 10 | S/N 10 |
|   | Tilt (deg) | 0 | 0.3 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 0 | 0.3 | 0 | 0.3 |
| Highest T (%) |   | 93.2971 | 92.859 | 91.9815 | 86.4961 | 77.58 | 67.6861 | 58.3191 | 50.1599 | 43.3671 | 37.8501 | 93.7215 | 93.2532 | 93.7946 | 93.3267 |
| Rough middle (nm, air) |   | 1064.73 | 1064.72 | 1064.71 | 1064.66 | 1064.58 | 1064.46 | 1064.32 | 1064.13 | 1063.92 | 1063.71 | 1064.74 | 1064.73 | 1064.26 | 1064.25 |
| Short-side half-power (nm, air) |   | 1064.28 | 1064.27 | 1064.27 | 1064.22 | 1064.1 | 1063.9 | 1063.63 | 1063.31 | 1062.94 | 1062.52 | 1064.29 | 1064.28 | 1063.81 | 1063.81 |
| Long-side half-power (nm, air) |   | 1065.18 | 1065.18 | 1065.18 | 1065.19 | 1065.18 | 1065.16 | 1065.12 | 1065.07 | 1064.99 | 1064.89 | 1065.19 | 1065.19 | 1064.71 | 1064.71 |
| Center (nm, vacuum) |   | 1065.02 | 1065.02 | 1065.02 | 1065 | 1064.93 | 1064.82 | 1064.67 | 1064.48 | 1064.25 | 1063.99 | 1065.03 | 1065.03 | 1064.55 | 1064.55 |
| FWHM in use (nm) |   | 0.907 | 0.9085 | 0.9129 | 0.9619 | 1.0836 | 1.2645 | 1.4922 | 1.7588 | 2.0541 | 2.3678 | 0.9072 | 0.9088 | 0.9064 | 0.908 |
| Wavelength, air (nm) | Same, vacuum (nm) | 02 | 02 | 02 | 02 | 02 | 02 | 02 | 02 | 02 | 02 | 03 | 03 | 10 | 10 |
| 1062 | 1062.29 | -0.009 | -0.0085 | -0.0089 | -0.0073 | -0.0049 | -0.0016 | 0.0073 | 0.0554 | 1.2901 | 7.7643 | 0.0042 | 0.0052 | 0.0027 | 0.002 |
| 1062.02 | 1062.31 | -0.0079 | -0.0078 | -0.0082 | -0.0068 | -0.0044 | -0.0015 | 0.0078 | 0.0637 | 1.4992 | 8.1697 | 0.0049 | 0.0051 | 0.0029 | 0.0032 |
| 1062.04 | 1062.33 | -0.0056 | -0.0062 | -0.0066 | -0.0054 | -0.0031 | -0.0002 | 0.0096 | 0.0735 | 1.7283 | 8.5828 | 0.0047 | 0.004 | 0.0039 | 0.0044 |
| 1062.06 | 1062.35 | -0.0033 | -0.0045 | -0.0046 | -0.0036 | -0.0016 | 0.0015 | 0.0116 | 0.0853 | 1.9756 | 9.0036 | 0.0054 | 0.0041 | 0.005 | 0.0054 |
| 1062.08 | 1062.37 | -0.0012 | -0.0033 | -0.0027 | -0.0019 | -0.0003 | 0.003 | 0.0139 | 0.0988 | 2.2404 | 9.4321 | 0.006 | 0.0047 | 0.0048 | 0.0054 |
| 1062.1 | 1062.39 | -0.0011 | -0.0022 | -0.0013 | -0.0009 | 0.0005 | 0.0041 | 0.0156 | 0.1148 | 2.521 | 9.8683 | 0.0049 | 0.0042 | 0.0041 | 0.0048 |
| 1062.12 | 1062.41 | -0.0011 | -0.0007 | 0 | 0.0002 | 0.0016 | 0.0054 | 0.0178 | 0.1338 | 2.8167 | 10.3119 | 0.0033 | 0.0034 | 0.0037 | 0.0044 |
| 1062.14 | 1062.43 | -0.0016 | 0.0001 | 0.0004 | 0.0009 | 0.0022 | 0.0059 | 0.0198 | 0.1564 | 3.1262 | 10.7623 | 0.0019 | 0.0029 | 0.0041 | 0.0048 |
| 1062.16 | 1062.45 | -0.0024 | 0.0004 | 0.0003 | 0.0011 | 0.0023 | 0.006 | 0.0216 | 0.1836 | 3.4491 | 11.219 | 0.0024 | 0.0026 | 0.0047 | 0.005 |
| 1062.18 | 1062.47 | -0.0016 | 0.0014 | 0.0012 | 0.0019 | 0.0032 | 0.0071 | 0.0237 | 0.217 | 3.784 | 11.6813 | 0.0037 | 0.0027 | 0.0054 | 0.0053 |
| 1062.2 | 1062.49 | 0.0015 | 0.003 | 0.0032 | 0.0036 | 0.0051 | 0.009 | 0.0274 | 0.2575 | 4.1304 | 12.1477 | 0.0029 | 0.0031 | 0.0062 | 0.0059 |
| 1062.22 | 1062.51 | 0.0038 | 0.0035 | 0.0041 | 0.0046 | 0.0058 | 0.0101 | 0.0308 | 0.3065 | 4.4881 | 12.6167 | 0.0015 | 0.0022 | 0.0064 | 0.0053 |
| 1062.24 | 1062.53 | 0.0044 | 0.0038 | 0.0046 | 0.0054 | 0.0063 | 0.011 | 0.0342 | 0.3658 | 4.8566 | 13.0867 | 0.001 | 0.0007 | 0.0059 | 0.0043 |
| 1062.26 | 1062.55 | 0.0057 | 0.0044 | 0.0052 | 0.0062 | 0.0069 | 0.0122 | 0.0382 | 0.4379 | 5.2355 | 13.5557 | -0.0009 | -0.0006 | 0.0062 | 0.0054 |
| 1062.28 | 1062.57 | 0.0074 | 0.0055 | 0.0057 | 0.007 | 0.0078 | 0.0136 | 0.0429 | 0.5249 | 5.6242 | 14.0214 | -0.0023 | -0.001 | 0.0062 | 0.0068 |
| 1062.3 | 1062.59 | 0.0078 | 0.0063 | 0.0059 | 0.0072 | 0.0081 | 0.0143 | 0.0481 | 0.6289 | 6.0229 | 14.4818 | -0.0015 | -0.0012 | 0.0063 | 0.0075 |
| 1062.32 | 1062.61 | 0.0068 | 0.0065 | 0.0058 | 0.0071 | 0.0081 | 0.0148 | 0.0531 | 0.7524 | 6.4316 | 14.9353 | -0.0011 | -0.0021 | 0.0075 | 0.0087 |
| 1062.34 | 1062.63 | 0.007 | 0.0073 | 0.0068 | 0.0079 | 0.0093 | 0.0162 | 0.0597 | 0.8978 | 6.8496 | 15.3804 | -0.0021 | -0.003 | 0.0068 | 0.0082 |
| 1062.36 | 1062.65 | 0.0075 | 0.0082 | 0.0081 | 0.0089 | 0.0106 | 0.018 | 0.0679 | 1.0662 | 7.2771 | 15.8161 | -0.0029 | -0.004 | 0.007 | 0.009 |
| 1062.38 | 1062.67 | 0.0076 | 0.0087 | 0.009 | 0.0092 | 0.0111 | 0.0194 | 0.0767 | 1.2586 | 7.714 | 16.2417 | -0.0036 | -0.0048 | 0.0098 | 0.011 |
| 1062.4 | 1062.69 | 0.009 | 0.0092 | 0.0098 | 0.0097 | 0.0119 | 0.0213 | 0.0872 | 1.4756 | 8.16 | 16.6572 | -0.0039 | -0.0048 | 0.0105 | 0.0114 |
| 1062.42 | 1062.71 | 0.0099 | 0.01 | 0.0106 | 0.0103 | 0.0131 | 0.0239 | 0.0998 | 1.7168 | 8.6152 | 17.0629 | -0.0045 | -0.0051 | 0.0111 | 0.0111 |
| 1062.44 | 1062.73 | 0.0104 | 0.0108 | 0.0114 | 0.0111 | 0.0144 | 0.0264 | 0.1149 | 1.9816 | 9.0791 | 17.4587 | -0.0051 | -0.0047 | 0.0117 | 0.0104 |
| 1062.46 | 1062.75 | 0.0098 | 0.0104 | 0.0108 | 0.0107 | 0.0143 | 0.0273 | 0.1319 | 2.268 | 9.5523 | 17.8449 | -0.0047 | -0.0032 | 0.0109 | 0.0094 |
| 1062.48 | 1062.77 | 0.008 | 0.0088 | 0.0088 | 0.0091 | 0.0129 | 0.0272 | 0.1507 | 2.5751 | 10.0353 | 18.2221 | -0.0047 | -0.0027 | 0.0112 | 0.0097 |
| 1062.5 | 1062.79 | 0.0074 | 0.0085 | 0.0082 | 0.0089 | 0.0128 | 0.0291 | 0.1741 | 2.902 | 10.5275 | 18.5908 | -0.0058 | -0.0036 | 0.0108 | 0.0104 |
| 1062.52 | 1062.81 | 0.01 | 0.01 | 0.0099 | 0.0108 | 0.0146 | 0.0333 | 0.2044 | 3.2477 | 11.0285 | 18.9517 | -0.0056 | -0.0042 | 0.0098 | 0.0111 |
| 1062.54 | 1062.83 | 0.0119 | 0.0109 | 0.0108 | 0.0119 | 0.016 | 0.0373 | 0.2412 | 3.6097 | 11.5385 | 19.3052 | -0.004 | -0.0039 | 0.0113 | 0.0127 |
| 1062.56 | 1062.85 | 0.0117 | 0.0106 | 0.0105 | 0.0116 | 0.0162 | 0.0404 | 0.2842 | 3.9872 | 12.0574 | 19.652 | -0.0033 | -0.0044 | 0.0127 | 0.0142 |
| 1062.58 | 1062.87 | 0.0117 | 0.0102 | 0.0102 | 0.0114 | 0.0165 | 0.0437 | 0.3364 | 4.3794 | 12.5845 | 19.9921 | -0.0043 | -0.0051 | 0.0132 | 0.0154 |
| 1062.6 | 1062.89 | 0.0116 | 0.0102 | 0.0099 | 0.0112 | 0.0173 | 0.0475 | 0.4001 | 4.7857 | 13.1193 | 20.3262 | -0.0059 | -0.0056 | 0.0142 | 0.0161 |
| 1062.62 | 1062.91 | 0.0103 | 0.0101 | 0.0096 | 0.0111 | 0.0182 | 0.0522 | 0.4774 | 5.2056 | 13.6608 | 20.6545 | -0.0063 | -0.0052 | 0.0167 | 0.0171 |
| 1062.64 | 1062.93 | 0.0104 | 0.011 | 0.0105 | 0.0121 | 0.0203 | 0.0587 | 0.5716 | 5.6392 | 14.2071 | 20.9773 | -0.0049 | -0.0036 | 0.0183 | 0.0189 |
| 1062.66 | 1062.95 | 0.0116 | 0.0125 | 0.0124 | 0.0141 | 0.0231 | 0.0672 | 0.6862 | 6.0855 | 14.7566 | 21.295 | -0.0041 | -0.0025 | 0.0187 | 0.0207 |
| 1062.68 | 1062.97 | 0.0126 | 0.0137 | 0.014 | 0.0158 | 0.0258 | 0.0767 | 0.8224 | 6.5439 | 15.307 | 21.6081 | -0.0035 | -0.0014 | 0.0205 | 0.0229 |
| 1062.7 | 1062.99 | 0.0148 | 0.0148 | 0.0157 | 0.0177 | 0.0286 | 0.0876 | 0.9837 | 7.0142 | 15.856 | 21.9168 | -0.0022 | -0.0016 | 0.0225 | 0.0251 |
| 1062.72 | 1063.01 | 0.0157 | 0.0148 | 0.0162 | 0.0187 | 0.0305 | 0.099 | 1.1711 | 7.496 | 16.401 | 22.2212 | -0.0016 | -0.0022 | 0.0231 | 0.0277 |
| 1062.74 | 1063.03 | 0.0138 | 0.0139 | 0.0152 | 0.0183 | 0.0314 | 0.1109 | 1.3862 | 7.9889 | 16.9403 | 22.5217 | 0.0005 | -0.0006 | 0.0252 | 0.0308 |
| 1062.76 | 1063.05 | 0.0119 | 0.0129 | 0.0139 | 0.0176 | 0.0321 | 0.1249 | 1.6299 | 8.4933 | 17.4719 | 22.8185 | 0.0014 | 0.0011 | 0.0286 | 0.0335 |
| 1062.78 | 1063.07 | 0.0123 | 0.0132 | 0.0137 | 0.0183 | 0.0345 | 0.1428 | 1.9042 | 9.0096 | 17.9937 | 23.1118 | 0.0014 | 0.0009 | 0.0327 | 0.037 |
| 1062.8 | 1063.09 | 0.012 | 0.0134 | 0.0133 | 0.0189 | 0.0372 | 0.1638 | 2.2077 | 9.537 | 18.5053 | 23.4015 | 0.0024 | 0.002 | 0.0378 | 0.0423 |
| 1062.82 | 1063.11 | 0.0107 | 0.0129 | 0.0127 | 0.0192 | 0.0399 | 0.1885 | 2.5382 | 10.0757 | 19.0059 | 23.6879 | 0.0038 | 0.004 | 0.0434 | 0.0486 |
| 1062.84 | 1063.13 | 0.0116 | 0.0129 | 0.0132 | 0.0206 | 0.0438 | 0.2194 | 2.8957 | 10.6258 | 19.4953 | 23.9711 | 0.0037 | 0.0044 | 0.0492 | 0.0552 |
| 1062.86 | 1063.15 | 0.0144 | 0.0139 | 0.0145 | 0.0226 | 0.049 | 0.2575 | 3.2784 | 11.1873 | 19.9732 | 24.2512 | 0.0039 | 0.004 | 0.0556 | 0.062 |
| 1062.88 | 1063.17 | 0.0163 | 0.0148 | 0.0159 | 0.0245 | 0.0548 | 0.3035 | 3.6839 | 11.7602 | 20.4402 | 24.5286 | 0.0054 | 0.0053 | 0.0628 | 0.0697 |
| 1062.9 | 1063.19 | 0.0174 | 0.0155 | 0.0171 | 0.0264 | 0.0611 | 0.3591 | 4.1107 | 12.3443 | 20.8966 | 24.8032 | 0.0055 | 0.0067 | 0.0708 | 0.0793 |
| 1062.92 | 1063.21 | 0.0183 | 0.0165 | 0.0185 | 0.0283 | 0.0683 | 0.4262 | 4.5577 | 12.9397 | 21.343 | 25.0751 | 0.0058 | 0.008 | 0.0787 | 0.0889 |
| 1062.94 | 1063.23 | 0.0169 | 0.0167 | 0.019 | 0.0294 | 0.0755 | 0.5068 | 5.0226 | 13.5457 | 21.7805 | 25.3444 | 0.0079 | 0.0098 | 0.088 | 0.0999 |

… (163 more rows and more columns in the original file)

(1 chart on this sheet)

… (7 more sheets in the original file: In use, Bench check, Shims, Blocking, Wavefront, Compliance, RFA status)
