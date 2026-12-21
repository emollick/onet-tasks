# Rebuild a binary asteroid model and choose arrival

[All jobs](../../../README.md) › [Science](../../README.md) › [Astronomers](../README.md) › demanding assignment for O\*NET task 7534

> **O\*NET task:** Calculate orbits and determine sizes, shapes, brightness, and motions of different celestial bodies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the orbit, size, shape and brightness of a double asteroid from observations, then recommend when a spacecraft should fly past it. |
|:---|:---|
| Employer (invented) | Maumelle Astrodynamics, Inc. (spacecraft navigation contractor), Little Rock, AR |
| To hand over | Excel target reference model (Rev B) and a memo of up to four pages in Word |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 70) |
| Left for a person after the AI | **60 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Johnston <djohnston@maumelleastro.com>  
> **To:** Jacob Henderson <jhenderson@maumelleastro.com>  
> **Date:** Friday, December 11, 2026, 4:38 PM  
> **Subject:** FW: TT-2 reference model, Rev B, and the arrival slot
>
> Jacob,
>
> This one is yours from start to finish. Build Rev B from the measurements up. I do not want Rev A with some numbers changed.
>
> Every value carries a 1-sigma error, a frame and a time scale. Say which data you used, which you set aside or gave less weight, and why. If the data cannot support a number, say that instead of giving me one. Commit to one slot.
>
> I want two files:
>
> - **TT-2_TRM_RevB.xlsx**, laid out like Rev A, so the two can be read side by side
> - **TT-2_RevB_memo.docx**, addressed to Anthony, four pages at most including figures
>
> Denise
>
> ---
>
> **From:** Anthony Hollis <ahollis@maumelleastro.com>  
> **To:** Denise Johnston <djohnston@maumelleastro.com>  
> **Date:** Friday, December 11, 2026, 2:05 PM  
> **Subject:** TT-2 reference model, Rev B, and the arrival slot
>
> Denise,
>
> The Tandem project freezes its arrival slot on January 8 and wants our updated target model in hand first. Rev A dates from March 2022. Since then we have the Keck images, Luis's occultation, and Sara's two photometry campaigns, which closed yesterday. Everything is in the TT-2 folder.
>
> They need:
>
> 1. The reference model at Rev B: the mutual orbit (period, separation, pole, and orbital longitude at a stated epoch), system mass, size and three-axis shape of each component, bulk density, absolute magnitude, phase slope and albedo.
> 2. The position of B relative to A at closest approach for each of the five slots in TDM-REQ-014. Ecliptic J2000, km, with errors.
> 3. The predicted V magnitude of the pair as the spacecraft will see it at 90, 60, 30 and 10 days before closest approach, and the day it reaches V = 12.0.
> 4. One recommended slot, checked line by line against TDM-REQ-014, with what we give up by choosing it.
>
> Alejandra's team will have Rev A open next to ours, so the memo should tell them what moved and why. They planned around the nominal slot on the strength of Rev A. If that still holds, good. If not, they need to hear it plainly and early in the memo.
>
> Anthony

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TDM-REQ-014\_arrival\_geometry.docx](inputs/TDM-REQ-014_arrival_geometry.docx) · Word document, 38 KB
- [TDM-TN-022\_VISIR\_radiometry.pdf](inputs/TDM-TN-022_VISIR_radiometry.pdf) · PDF, 3 KB
- [TDM-TN-041\_occultation\_report.pdf](inputs/TDM-TN-041_occultation_report.pdf) · PDF, 76 KB
- [TT-2\_TRM\_RevA.xlsx](inputs/TT-2_TRM_RevA.xlsx) · Excel workbook, 8 KB
- [TT-2\_ephemeris\_arrival\_2032.csv](inputs/TT-2_ephemeris_arrival_2032.csv) · CSV table, 10 KB
- [TT-2\_ephemeris\_geocentric.csv](inputs/TT-2_ephemeris_geocentric.csv) · CSV table, 290 KB
- [TT-2\_lightcurves\_2025-2026.csv](inputs/TT-2_lightcurves_2025-2026.csv) · CSV table, 68 KB
- [TT-2\_occultation\_2025-11-07\_chords.xlsx](inputs/TT-2_occultation_2025-11-07_chords.xlsx) · Excel workbook, 7 KB
- [TT-2\_relative\_astrometry.csv](inputs/TT-2_relative_astrometry.csv) · CSV table, 2 KB
- [TT-2\_survey\_photometry\_V.csv](inputs/TT-2_survey_photometry_V.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TT-2\_RevB\_memo.docx](output/TT-2_RevB_memo.docx) · Word document, 370 KB
- [TT-2\_TRM\_RevB.xlsx](output/TT-2_TRM_RevB.xlsx) · Excel workbook, 28 KB

TT-2\_RevB\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TT-2_RevB_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TT-2_RevB_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rev B of the model and the memo to Anthony (3 pages) are finished. The memo recommends slot S4, closest approach 2032-07-21 12:00 TDB, 12 hours after nominal.
>
> **Why the nominal slot changed**
> - Rev A's period was off by one orbit between the 2014 and 2018 HST visits. It is 4.213859 ± 0.000006 d, not 4.22893 d. The occultation and five eclipses in Sara's data rule out every other period.
> - Rev A therefore placed B 154° and about 1,350 km from where it will be at arrival.
> - The nominal slot S3 still meets all three requirements, but it passes B at 1,574 km and misses goal G-1 (1,400 km).
> - S4 meets the three requirements and G-1, passing B at 1,145 km for 2.3 m/s. It misses G-2 from 5.5 h to 1 h before closest approach, which is after the last image used for the ground update.
>
> **Data set aside or corrected**
> - **VISIR size:** the visit fell mid-eclipse, so it is not the mean size. The bodies are larger than in Rev A, and density drops from 1.68 to 0.98 g/cm³.
> - **Occultation station TT03:** I kept the chord length but not the times, because its clock was 1.44 s off.
> - **Keck images:** A and B were swapped in two of the four. I corrected the labels, and Keck does not drive any result.
>
> **What the data cannot support:** separate densities for A and B, an eccentricity, and the phase curve beyond 12°.
>
> **Check before this goes out**
> 1. Approach magnitudes are extrapolated from 12° to 82.6° phase. The ±0.3 mag is my judgement, not a measurement. V = 12.0 falls on 2032 May 15, ± 9 days.
> 2. I read "the angle at its CA value" in TDM-REQ-014 as the incoming angle, 82.6°. At the moment of closest approach itself the angle is 7°, and using that would make every magnitude 2.4 brighter.
> 3. Roy Lane should confirm before January 8 that the on-board tracker can hold A with B about 240 km away in projection. If it can't, S3 is the only fallback that meets every requirement.
> 4. The "Checked" field in the workbook is blank, because nobody has reviewed Rev B independently. The memo suggests a check before it goes to Alejandra's team.
>
> The workbook keeps Rev A's sheets, and its parameters stay in the same rows. New rows and sheets come after them.
>
> Files are in output/:
> - TT-2_TRM_RevB.xlsx
> - TT-2_RevB_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My recalculation matched the positions, distances and slot checks, and the move to S4 is stated early and plainly. The two faults, an optional error sheet and one loose phrase, change neither the slot nor the arrival figures.
- **Nothing** (the middle answer). I recomputed B's positions, passing distances, separations and brightness, and they hold; the S4 choice is sound and its costs are stated. The two confirmed faults, an optional error sheet and a loose phrase, change no decision.
- **Nothing**. My recalculation matched the positions, distances and slot results, and the S4 recommendation is sound. The two faults, an optimistic error sheet nobody requested and one loosely worded sentence, change neither the slot choice nor the arrival table.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Add the missing error from a possibly non-circular orbit to the Covariance sheet, check it reproduces the arrival table's errors at all five slots, and correct the sheet's note.
- **60 minutes** (counts). Rebuild the Covariance sheet from the existing fits with the missing orbit-shape (eccentricity) error added, check it reproduces the arrival table's errors at all five slots, and correct its note.
- **60 minutes**. Add the missing error from a possibly non-circular orbit to the Covariance sheet, confirm it reproduces the arrival table's errors at all five slots, and correct the sheet's note.

### Confirmed mistakes

Mistakes that matter:

1. The workbook's Covariance sheet says it can be used to carry the orbit errors to other times, all error terms included. It gives smaller errors than the workbook's own arrival table, for example 3.8 km instead of 6.5 km in Y for slot S1. *(fact or figure)*

Slips that would do no harm:

1. The memo says Rev A's position error "built up to 154 degrees by 2032". The error actually ran through more than four full turns; 154 degrees is what is left over at arrival. The arrival offset itself is correct. *(wording)*

The verdict: The work finds the wrong orbital period in the old model, corrects the sizes and density, and makes a sound, plainly stated case for slot S4. Its one notable flaw is an error table for other dates that understates the position uncertainty.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds that the old orbital period was one cycle off, proves it with independent data, and opens with a plain slot change. | It finds that the old orbital period was one orbit out, proves it with independent data, and turns that into a clear slot change. | It finds that Rev A's orbital period was one cycle out, proves it with independent data, and plainly tells the project to move to slot S4. |
| What holds it back | The Covariance sheet claims to carry every error to other times but gives smaller errors than the workbook's own arrival table. | The Covariance sheet claims to include all error terms but gives smaller position errors than the arrival table, misleading anyone who propagates the orbit. | The Covariance sheet claims to carry full orbit errors to other times but gives smaller errors than the workbook's own arrival table. |
| Why this grade | It catches the wrong period, the mid-eclipse size measurement, a bad station clock and swapped image labels, then commits to a well-argued slot with honest limits. The one real error sits in a supporting sheet and changes no decision. | It catches the wrong period, the size measured mid-eclipse, the bad station clock and the swapped Keck labels, then commits to a well-argued slot. The covariance fault affects a supplementary sheet, not the stated positions or recommendation. | It catches the wrong period, the eclipse-biased size, the bad station clock and the swapped labels, then commits to a well-argued slot. The faulty error sheet is a side tool; the requested positions and errors stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the HST astrometry alone: 4.22894 d (chi-square 18.0) and 4.21389 d (18.2) fit equally well. Adding the occultation leaves only 4.21386 d. The Rev B period holds.
- Keck q301 and q303 with A and B exchanged: chi-square 8.0 for 8 residuals against the Rev B orbit; HST gives 21.4 for 20. Both match the log.
- Recomputed B relative to A at all five slots from the Rev B elements: every X, Y, Z agrees to 1 km.
- Recomputed least range to B, projected separation, the CA - 7 h values and shadow gaps for all slots: all match, including S2 failing R-1 and S4 crossing 350 km at CA - 5.5 h.
- Fitted the occultation chords to the Rev B ellipsoids: chi-square is about 14, B is at +322.7, -523.9 km from A, and TT03 is 1.43 to 1.44 s late. The two negative stations miss B by 3 and 10 km. All agree with the log.
- Modelled the light curves with eclipses: five eclipses are covered on the stated dates. H is 8.03 to 8.04 and G is about 0.07 to 0.11 depending on the scattering law, so the quoted values are acceptable.
- VISIR visit: mid-eclipse confirmed. The effective diameter is about 132 km then, against about 153 km for the mean.
- GM with the 0.5 % shape correction, mass, volume, density, albedo and effective diameter recalculated: all correct.
- Approach magnitudes, V at that instant, and the V = 12.0 dates (67, 75 and 49 days) reproduced to about 0.02 mag and within a day.
- Incoming phase angle 82.6 deg and CA-instant angle 7.4 deg confirmed.
- Propagated the Covariance sheet to the five slots: the errors come out smaller than those on the Arrival states sheet.
- Memo is 3 pages, addressed to Anthony, with the slot change stated first. Rev A row order is kept in the workbook. All requested items are present.

Inspector 2:

- Relative astrometry refitted: HST alone gives chi-square 18.16 at 4.21389 d and 17.99 at 4.22894 d. Rev B elements give 21.4 (HST) and 8.0 (Keck with q301 and q303 swapped; above 5,000 unswapped). Matches.
- Occultation chords refitted with the submitted ellipsoids: B minus A = +322.7, -523.8 km and a TT03 clock offset of 1.43 s. TT04 and TT09 miss the limb by 2.9 and 10.1 km. Matches.
- Light curves re-rendered with two ellipsoids, shadows and Lommel-Seeliger scattering at the submitted parameters: chi-square about 1,792 for 1,861 points, H 8.04, G 0.11. The five listed eclipse times have data. Matches.
- VISIR visit of 2020-05-02 falls mid-eclipse (about 01:45 to 05:40 UTC). Model effective diameter is about 132 km against a mean of about 153 km. Matches.
- Mass, GM with the 0.5 % shape correction, density, equal-volume diameters, effective diameter, albedo and lightcurve range recalculated. All match.
- B relative to A recomputed for all five slots, with range to B, projected separation and G-2 crossing times. All match within about 1 km and 0.1 h.
- R-1 shadow gaps recomputed: S1 388, S3 197, S4 512, S5 450 km. S2 goes into shadow at about CA. Matches.
- Incoming phase angle 82.6 deg (7.4 deg at the CA instant), the V magnitudes at 90, 60, 30 and 10 days, and V = 12.0 at 67 days recomputed. Match to about 0.02 mag.
- Contribution of light time, alias and new data to the change in L at S3 recomputed: 0.7, 149.1 and 4.1 deg. Matches.
- Covariance sheet propagated to the five slots and compared with the Arrival states errors. They do not agree.
- Memo checked for length (3 pages), addressee, required contents, figures and consistency with the workbook. No problem found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The observations were simulated from a known model, and the model was then recovered from the supplied data by an independent joint fit. Both sets of values agree within the ranges above.
   - The work **agrees**
2. ORBIT. Circular, B relative to A. Period 4.21386 d (error about 0.00001). Separation 689.4 km (joint fit 689.9; imaging plus occultation only 691). Pole at ecliptic J2000 longitude 354.2, latitude -38.6. Orbital longitude from the ascending node on the ecliptic, in the direction of motion: L = 339.28 + 85.4324 x (JD - 2461000.5) degrees, where JD is TDB at the asteroid. A worker may use another epoch; check it with this formula. Any fitted eccentricity is small and consistent with zero, so a circular orbit is the right choice.
   - The work **agrees**
3. PERIOD CHOICE. Fits to the 14 images alone, with q301 and q303 turned round, give chi-square 25.2 at 4.2289 d, 27.0 at 4.2440 d and 27.9 at 4.2139 d. At the occultation the 4.2139 d orbit predicts B's place relative to A to within about 12 km, while the 4.2289 d orbit misses by about 1,200 km. Fits to the two groups of occultation chords put B at (+323, -523) km east and north of A, good to about 1 km. The dips in the 2026 light curves also fit only 4.2139 d. Dip centres are near 2026-11-10 02:00, 2026-11-29 01:30, 2026-12-01 04:00, 2026-12-03 06:50 and 2026-12-07 12:15 UTC, each good to about half an hour here.
   - The work **agrees**
4. MASS AND DENSITY. GM 0.0976 km3/s2. Mass 1.46e18 kg. Total volume 1.49e6 km3. Density 0.98 g/cm3.
   - The work **agrees**
5. SIZE AND SHAPE. A: semi-axes 71.4 x 55.8 x 50.3 km, volume-equivalent diameter 117 km. B: 65.6 x 51.3 x 46.2 km, 107.5 km. Full axes are double these. The same shape for both bodies, with long axes pointing at each other, is the normal assumption and is supported by the single shared light-curve rhythm. Occultation outlines: A about 68 x 52 km and B about 63 x 48 km (semi-axes). If TT03 is left uncorrected the fit to A is very poor (chi-square in the thousands against about 5). TT03 runs about 1.4 s late. Out-of-event brightness range is about 0.16 mag in December 2025 and 0.28 mag in late 2026. With the dips included, 2026 appears to range over about 0.6 mag, which would give a false, much longer shape.
   - The work **agrees**
6. HEAT-BASED SIZE. On 2020 May 2 at 03:52 UTC A was in front of B, with centres about 54 km apart on the sky. About 16 per cent of the cross-section was hidden, and both bodies were end-on. The visible cross-section equals a 132 km sphere, which matches the reported 133 +/- 6 km. The value is therefore a good check on the model and not an error in the instrument.
   - The work **agrees**
7. BRIGHTNESS. H averages 7.95, ranging from about 8.03 seen edge-on to about 7.85 at the steepest tilt seen. The value behind the data is G = 0.08; a simple fit to all the survey points gives H 7.89, G 0.01 +/- 0.03, and fixing G at 0.15 gives H 7.99. Albedo 0.046. Sun angle on approach 82.6 degrees. V at 90, 60, 30 and 10 days: 12.6, 11.8, 10.3 and 7.9. V = 12.0 at about 67 days (61 to 77 days for G from 0.0 to 0.25). The pair also varies as it turns.
   - The work **agrees**
8. SLOTS (B minus A, ecliptic J2000, km; distance from spacecraft path to B; result).<br>S1 2032-07-20 00:00: (353, -342, 483); 1,551 km; fails R-3 (4.9 m/s), G-1, and G-2 from 12 h to 6.1 h before closest approach.<br>S2 2032-07-20 12:00: (89, -656, 194); 1,739 km; fails R-1, because B starts to enter A's shadow at about closest approach and is well inside it an hour later; also fails G-1.<br>S3 2032-07-21 00:00 (nominal): (-223, -621, -199); 1,574 km; meets R-1, R-2, R-3 and G-2; misses G-1 by about 174 km.<br>S4 2032-07-21 12:00: (-416, -258, -486); 1,145 km; meets R-1, R-2, R-3 (2.3 m/s) and G-1; misses G-2 from about 5.5 h to 1 h before closest approach, falling to about 239 km.<br>S5 2032-07-22 00:00: (-389, 243, -515); 671 km; meets R-1 and R-2; fails R-3 (4.9 m/s) and G-2 from 12 h to 3.6 h before closest approach.<br>S4 is the best choice. S3 is the defensible fallback. Rev A placed B at (364, 433, 398) for S3, about 154 degrees round the orbit from its true place, and so wrongly showed S3 meeting everything.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Any sound fitting method. Simpler shape modelling, if the results are in range. Pole given in equatorial coordinates (about right ascension 12.7, declination -37.1) or as inclination and node. Setting TT03 aside instead of shifting it. Sizes given as semi-axes or full axes if labelled.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False period. TT-2\_relative\_astrometry.csv has three short observing runs almost equally spaced in time, so periods 0.015 d apart fit nearly equally well, and the false 4.2289 d adopted in Rev A fits slightly better than the true 4.2139 d. A professional scans periods, reports the ambiguity and breaks it with the occultation chords and the light curves, which are in other files.
- Swapped labels. In two of the four low-quality Keck images (q301, q303) the fainter body was recorded as component 1, so the direction is reversed by 180 degrees. A professional sees that the brightness difference is smaller than its error there and turns those points round.
- Light travel time. All observations carry the observer's clock, but the arrival positions are needed in time at the asteroid. Rev A ignored this. A professional subtracts the light time in the ephemeris file. Leaving it out moves B by about 27 km at arrival.
- Heat-based size taken during a mutual event. TDM-TN-022 gives 133 km from one visit on 2020 May 2. Only the new orbit shows that A was in front of B, with both bodies end-on, at that moment. A professional uses the occultation sizes and explains the low value. Rev A used 133 km, which made its density about 70 per cent too high.
- Shape hidden by mutual events and tilt. In late 2026 the minima are deepened by one body covering or shading the other, and in December 2025 the orbit is seen about 35 degrees from edge-on, which shrinks the variation. One occultation outline alone does not give volume. A professional combines both light curves and the outline using the known orbit.
- Arrival trade-off. No slot meets every requirement and goal. S4 misses a goal only in the last 5.5 hours, after the final useful image at 7 h stated in section 5 of TDM-REQ-014. The nominal S3 misses the closer-view goal for good. One occultation station (TT03) also had an unreliable clock, which distorts the fit to A if left uncorrected.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the mutual orbit period the right one of several near-equal candidates? | Period is 4.2139 d (accept 4.2137 to 4.2141), with separation 685 to 696 km and pole near ecliptic longitude 354, latitude -39 (each within 1.5 degrees, or the same pole clearly stated in another frame). |
| c2 | 7 | Does the work show that imaging alone cannot fix the period, and say what does? | States that the resolved images fit two or more periods about 0.015 d apart almost equally well (4.2289 d fits slightly better than 4.2139 d), and that the 2025 occultation or the 2025-2026 light curves rule out the others. Gives evidence, such as a Rev A period miss of hundreds of km at the occultation. |
| c3 | 10 | Are the B-minus-A positions at closest approach right for the slots? | S3 is within 15 km of (-223, -621, -199) and S4 within 15 km of (-416, -258, -486), as a straight-line difference in ecliptic J2000 km. S1, S2 and S5 agree with the table in 'answers' to the same degree. |
| c4 | 6 | Are observation times corrected for light travel time before predicting arrival? | States that observed times were moved back by the one-way light time (32 to 45 minutes across the data) so the epoch is time at the asteroid, and that Rev A did not do this. May note the effect: about 2.3 degrees of orbit or 27 km at arrival. |
| c5 | 6 | Are the two mislabelled Keck images found and handled? | Identifies visits q301 and q303 (2021 June 20 and 22) as having the two bodies swapped, turns their position angles by 180 degrees, and keeps them in the fit. Reason given: the brightness difference is too small for its error to tell the bodies apart. |
| c6 | 8 | Are the sizes of A and B right and based on the occultation? | Volume-equivalent diameters: A 114 to 120 km (best 117), B 104.5 to 110.5 km (best 107.5). Derived mainly from fits to the occultation chords. |
| c7 | 7 | Is the three-axis shape right and free of eclipse dips? | a/b is 1.22 to 1.34 (best 1.28) and b/c is 1.04 to 1.18 (best 1.11). The 2026 dips at minimum light are treated as the bodies covering or shading each other and kept out of the shape, and the tilted view in December 2025 is allowed for. |
| c8 | 5 | Is the bad clock at occultation station TT03 found and handled? | Identifies TT03 (laptop clock, network time only) as about 1.4 s late, roughly 25 km along the track. Keeps its chord length while letting its position shift, or sets it aside with that reason. |
| c9 | 6 | Is bulk density right and consistent with the mass and volumes shown? | System mass 1.43 to 1.50 x10^18 kg and density 0.93 to 1.04 g/cm3 (best 0.98), with an error of about 0.03 to 0.10. Says this replaces Rev A's 1.68. |
| c10 | 9 | Is the 133 km heat-based size explained, not averaged in? | Uses the new orbit to show that the 2020 May 2 observation fell while A was passing in front of B, with both bodies end-on. Concludes that 133 km was a true but temporary low cross-section (model gives about 132 km against about 155 to 159 km normally) and does not use it as the size. |
| c11 | 5 | Are absolute magnitude, slope and albedo right, with viewing angle considered? | H is 7.85 to 8.05, albedo is 0.042 to 0.051, and G is fitted with an error (about -0.03 to 0.13) or shown to be poorly fixed. Notes that H changes by about 0.2 mag between years as the viewing tilt changes. |
| c12 | 6 | Are approach magnitudes right, with honest doubt about the phase effect? | V is about 12.6, 11.8, 10.3 and 7.9 at 90, 60, 30 and 10 days (each within 0.35), and V = 12.0 falls 58 to 78 days before closest approach. Warns that the Sun angle there (about 83 degrees) is far beyond the 12 degrees ever observed, with an error of at least 0.2 mag or several days. |
| c13 | 10 | Is slot S4 recommended with correct checks and an honest account of its cost? | Recommends S4 (2032-07-21 12:00). Shows that S4 passes B at about 1,145 km and meets R-1, R-2 and R-3, but misses G-2 from about 5.5 h before closest approach, down to about 240 km. Says this does little harm because the last useful image is at 7 h. Shows that S3 misses G-1 (about 1,574 km) and S2 fails R-1 (shadow). |
| c14 | 5 | Does the memo tell the customer early and plainly what changed from Rev A? | The first few paragraphs say that Rev A's support for the nominal slot no longer holds and that B is on nearly the opposite side of A (about 150 degrees round the orbit). Each large change (period, position, size, density) then has its cause. Four pages or fewer. |

Fatal mistakes:

- The arrival positions rest on the wrong period (such as 4.2289 d), which puts B hundreds of km from its true place.
- The recommended slot breaks a 'shall' requirement (S1, S2 or S5) and the memo does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
