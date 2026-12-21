# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TAC\_Reviews\_2026B\_Reviewer4.docx

[Open the file](output/TAC_Reviews_2026B_Reviewer4.docx) · Word document, 42 KB

#### S26B-009: Do the two sub-Neptunes of TOI-9417 share a composition? Masses from HRES radial velocities

Hours requested: **17.3** \| Hours recommended: **0.0** \| Reviewer: **4**

##### Comments to proposers: Strengths

Comparing two sub-Neptunes around one star removes differences in stellar mass, age and metallicity that blur field samples. The star is bright, the orbital phases are known, and the amplitudes, photon noise and overheads are worked out correctly.

##### Comments to proposers: Weaknesses

1.  The visit error leaves out the instrument. The handbook gives HRES a visit-to-visit scatter of 2.5 m/s, which adds in quadrature. One visit is then good to 3.5 m/s, and 40 visits give each amplitude to 0.79 m/s: 32 percent for planet b and 33 percent for planet c, before stellar activity. Reaching 20 percent would take 100 visits or more.

2.  The star’s rotation period (20.5 ± 1.5 d) matches planet c’s orbit (19.6 d) within its error, so starspots can mimic the planet. The proposal does not discuss this. Telling such periods apart takes about 450 days; the target is observable for 113 nights. If activity adds 3 m/s, plausible for log R′HK = −4.62, the error on planet c becomes 1.3 to 1.7 m/s, and more visits this semester barely reduce it.

3.  The comparison is weaker than the mass errors suggest. The predicted masses make planet b 1.4 times denser than planet c. With the proposal’s own mass errors, and radius errors that enter cubed, that ratio is uncertain by about 0.6, so equal and unequal densities could not be told apart.

##### Comments to proposers: Suggestions

- Simulate both planets with the 2.5 m/s scatter and an activity signal at the rotation period, and show the recovered masses.

- Plan for at least two seasons, with photometry in the same months to track the spots; or choose a system whose orbits are well away from the rotation period and its harmonics.

- State the density ratio each formation picture predicts, and size the program to measure it. A better radius for planet c would help too.

##### Note to panel (confidential)

Photon error 2.5 m/s agrees. With 2.5 m/s instrumental: 3.5 m/s a visit, σ(K) 0.79 m/s from 40 visits, about 3σ per planet (32 to 33 percent, not 22 to 23). With 3 m/s activity at 20.5 d (my assumption): planet b 34 percent, planet c 54 to 69 percent.

Overheads right: 40 × 26 min = 17.3 h. Schedulable to 18 December; after that, under 2.5 h a night at airmass 1.5.

**Award: 0 h.** I considered planet b alone. Forty visits still miss the 20 percent goal (that needs 100, or 43 h), and the two-planet comparison is lost. More HRES time this semester does not rescue planet c.

#### S26B-017: Catching changing-look quasars in transition: spectra of 12 candidates from ZTF

Hours requested: **11.1** \| Hours recommended: **11.1** \| Reviewer: **4**

##### Comments to proposers: Strengths

The proposal targets quasars that are fading now, which archive searches rarely catch. The selection is clear and repeatable, and scaling to \[O III\] is a sound way to compare epochs. Signal-to-noise, overheads and visibility agree with the handbook for all 12 targets. The S25B-022 pilot shows that the method works: four of nine confirmed, spectra public, paper submitted.

##### Comments to proposers: Weaknesses

1.  One new spectrum per object does not give the order of events. Each target will have an SDSS spectrum from 2000 to 2011 and one new one, so two states 15 or more years apart, which is the limitation the proposal notes in archive searches. Whether Hα outlasts Hβ needs repeat spectra, or an argument that the sample can be ordered by stage.

2.  An object counts only if broad Hβ is “no longer visible to the eye”. That is subjective, and it excludes the half-faded objects the program most wants.

3.  Hα is badly placed in two targets. In J2341-0129 it falls at 8853 Å, only 47 Å (1,600 km/s) from the red limit, so the red wing is lost. In J0048+2619 it falls at 7639 Å, inside the telluric A band.

##### Comments to proposers: Suggestions

- Replace the visual test with a measured limit on broad Hβ flux, and report it for every target.

- Say which objects would be observed again, and when, if they are found in transition.

- Use Hβ alone for J2341-0129, and take a telluric standard with J0048+2619.

- J2133+0105 sets early and should be observed by the start of November.

- J0048+2619, J0159+3105, J0742+3928, J0857+4412 and J2219+2750 reach a signal-to-noise of 15 in bright time too, which would make them easier to schedule.

##### Note to panel (confidential)

Recomputed from Table 6 (grey): S/N 15 to 27, matching the proposal for all 12. Overheads right: 664.7 min = 11.1 h. Every target has 2.5 h a night at airmass 1.5 on at least 20 grey nights. At S/N 15, photon noise on a 150 Å wide line is about 1 Å equivalent width, so the Hβ limit is credible.

**Award: 11.1 h, all 12 targets, nothing cut.** No conditions. The five brightest can move to bright time if grey time is short.

If the panel must trim, drop J0308+0056, J0819+2247 and J2341-0129. The nine left take 6.9 h and should give about four confirmations, doubling the pilot. That is the minimum useful.

#### S26B-023: Spin states and colors of small near-Earth asteroids

Hours requested: **41.7** \| Hours recommended: **21.7** \| Reviewer: **4**

##### Comments to proposers: Strengths

Spin and color for the same small objects would add something published light-curve surveys mostly lack. Choosing targets each lunation suits near-Earth asteroids, and the 2025B counts show a good supply. Signal-to-noise and overheads agree with the handbook. The S25B-012 data were reduced and submitted promptly.

##### Comments to proposers: Weaknesses

1.  The cadence misses the fastest rotators. One 60 s frame every 85 s samples a double-peaked light curve properly only for periods above 5.7 min. Blurring within the exposure removes a third of the amplitude at 4 min and all of it at 2 min. In Figure 1, about half the objects with H \> 24 lie below 5.7 min.

2.  Counting objects with no repeat as slow biases the main result. The three S25B-012 objects without periods scatter by 0.1 to 0.2 mag, several times the quoted errors, and all have H \> 24.5. That suggests unresolved fast rotation, not low amplitude. The fast fraction is 4 of 8 if they are slow and 7 of 8 if they are fast.

3.  S25B-012 averaged about two hours an object. That covers half of a 3.9 h rotation, so that period is not firm.

4.  Twenty objects cannot test composition. Split 12 to 8, the difference in fast fraction is uncertain by 23 points. Also, at equal H a dark C type is about twice the size of an S type, which mixes size with composition.

##### Comments to proposers: Suggestions

- Use windowed mode with 15 s exposures. The 19 s step reaches periods of 76 s, with signal-to-noise of 16 at r = 20 in bright time. One hour then finds any period up to about an hour.

- Report objects without periods separately, with limits from injected signals.

- Correct g and i for rotational phase, and compare types at equal diameter, adding published objects.

##### Note to panel (confidential)

S/N agrees with Table 4 (75 at r 19, 32 at r 20). Overheads right: 20 × 125 min = 41.7 h. In my simulations (amplitudes 0.2 to 0.6 mag, r 19 to 20.5) the proposed setup recovers under 5 percent of periods below 5.6 min; 15 s windowed frames for one hour recover all from 1.3 to 60 min.

**Award: 21.7 h**, 20 asteroids × 65 min. **Stays:** all 20 objects, g, r and i. **Goes:** the second hour on each, and 60 s full-frame exposures.

**Conditions:** windowed mode, 15 s exposures; objects without periods not counted as slow. Expect a fast fraction to 11 points, not a composition test. Minimum 13.0 h (12 objects, 14 points).

#### S26B-031: A census of stellar streams around nearby highly inclined galaxies

Hours requested: **27.9** \| Hours recommended: **22.5** \| Reviewer: **4**

##### Comments to proposers: Strengths

Counting streams to one limit, with one camera and measured completeness, is the right way to test the models. Injecting mock streams into raw frames and searching by two methods are real strengths. The photon-noise limits are quoted correctly.

##### Comments to proposers: Weaknesses

1.  The sky sets the limit, not photon noise. Out to 30 kpc, eight of the ten halos span 12' to 22', more than a third of the field, so on-target frames give no clean sky. The handbook floor is then 26.8 in g and 25.9 in r, about 1.5 mag short of the goals, and longer exposure does not help. Offset-sky frames bring it to 28.5 and 27.6, but they are not in the plan or the time.

2.  NGC 5746, NGC 5775 and NGC 5907 cannot be scheduled. They culminate high, but not in darkness. In dark time they get at most 1.0, 0.9 and 2.1 h a night at airmass 1.5; the queue needs 2.5 h.

3.  Ten galaxies cannot separate the models. A fraction near 45 percent would be uncertain by 16 points, against a predicted range of 30 to 60. Two targets were chosen for known streams and should not be counted.

4.  The proposal says custom reductions of Legacy Survey images already find many streams, but not what new images would add.

##### Comments to proposers: Suggestions

- Interleave offset sky at least 40' away. Because the floor dominates, 45 min in g and 30 min in r on target, with the same on sky, still reaches about 28.3 and 27.5.

- Propose the three spring galaxies for an A semester, and build toward about 20 counted galaxies.

- Check each field for Galactic cirrus, which can mimic streams at this depth.

- Compare one galaxy with a custom Legacy reduction.

##### Note to panel (confidential)

Photon limits agree (29.7, 29.1). With sky floor: 26.8, 25.9, against goals of 28.3 and 27.5. Offset sky is missing from the time; with it, the design costs 5.6 h a galaxy, so 27.9 h buys five.

**Award: 22.5 h**, 7 × 3.21 h. **Stays:** NGC 7814, 891, 1023, 1055, 2683, 2841, 7331, each 9 × 300 s g and 6 × 300 s r, same on offset sky, six pointings. **Goes:** NGC 5746, 5775, 5907, and half the on-target exposure.

**Condition:** offset sky in the plan. Depth then just meets the goals. A first installment, not a model test (six countable galaxies, ±20 points). Only if dark time is left; not worth starting with fewer.

#### S26B-038: Carbon enhancement in accreted and in-situ halo stars at \[Fe/H\] \< −2.5

Hours requested: **21.8** \| Hours recommended: **0.0** \| Reviewer: **4**

##### Comments to proposers: Strengths

Whether the CEMP-no fraction depends on birth galaxy is a good question, and Gaia makes it possible to ask. The request is set out star by star. Signal-to-noise at 4300 Å, overheads and visibility all agree with the handbook. Measuring barium with carbon is the right way to separate CEMP-no from CEMP-s.

##### Comments to proposers: Weaknesses

1.  The sample is too small. With S24B-017 there would be 13 stars a group. Fractions of 20 and 40 percent mean about 3 and 5 CEMP-no stars, and a 20-point difference known to 18 points. The chance of a 95 percent confidence detection is about 1 in 9; a good chance (80 percent) needs at least 80 stars a group.

2.  Measured carbon is not birth carbon. With log g from 0.9 to 2.2, most of these giants have converted some carbon to nitrogen. Placco et al. (2014) give corrections, which can reach several tenths of a dex, but the proposal classifies on measured \[C/Fe\]. The in-situ stars are more evolved (mean log g 1.36 against 1.55) and less metal-poor (−2.75 against −2.84). Both lower their carbon-rich fraction and would imitate the predicted result.

3.  Ten stars from S24B-017 are still being reduced and no results are shown, so the claimed precision is untested.

4.  Prograde, low-eccentricity orbits do not prove in-situ birth at this metallicity. No contamination estimate is given.

##### Comments to proposers: Suggestions

- Reduce and publish the S24B-017 stars, with the carbon and barium errors achieved.

- Apply evolutionary corrections, and match the groups in log g and \[Fe/H\].

- Build the numbers from published abundances and survey \[C/Fe\] with Gaia orbits. Use HRES for what surveys cannot do, such as barium in the carbon-rich stars.

- Include CEMP-s stars and contamination in the sample-size estimate.

##### Note to panel (confidential)

Recomputed from Table 7 × 0.6: S/N at 4300 Å is 41 to 47, matching all 16 stars. Overheads right: 1309 min = 21.8 h. All 16 have 2.5 h a night at airmass 1.5 on 20 or more grey nights. The time is correctly estimated; the sample is the problem. Fisher’s exact test, 13 against 13, 20 against 40 percent: power 11 percent. Eighty percent power needs 80 to 90 a group.

S24B-017 used 14.2 of 17.5 h in 2024B; reduction is still in progress and nothing is published.

**Award: 0 h.** A part award only shrinks the sample. Once S24B-017 is published, a short barium follow-up of carbon-rich stars found in surveys could be worth time.

## TAC\_Scoresheet\_2026B\_Reviewer4.xlsx

[Open the file](output/TAC_Scoresheet_2026B_Reviewer4.xlsx) · Excel workbook, 7 KB

**Sheet: Scores**

| Sabal Observatories TAC, Semester 2026B: primary reviewer score sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reviewer: 4 |   |   | Panel meets 18 June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill the yellow cells. Grades 1 to 5, half points allowed (5 is best). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Proposal | Title | Instrument | Moon | Hours requested | Scientific merit (50%) | Feasibility (30%) | Use of time (20%) | Overall | Rank | Hours recommended | Minimum useful hours | Sensitivity holds? (Y/N) | Targets schedulable? (Y/N/part) | Overheads right? (Y/N) | Main reason, one line |
| S26B-009 | Do the two sub-Neptunes of TOI-9417 share a composition? Masses from HRES radial velocities | HRES | Any | 17.3 | 3 | 1.5 | 2 | 2.35 | 4 | 0 | 0 | N | Y | Y | Visit error is 3.5 m/s, not 2.5 (32-33% masses), and planet c's orbit matches the star's rotation period. |
| S26B-017 | Catching changing-look quasars in transition: spectra of 12 candidates from ZTF | GLS | Grey | 11.1 | 4 | 4.5 | 4.5 | 4.25 | 1 | 11.1 | 6.9 | Y | Y | Y | All numbers hold, the pilot worked and is submitted; one epoch per object is the main limit. |
| S26B-023 | Spin states and colors of small near-Earth asteroids | FLIC | Any | 41.7 | 3.5 | 2.5 | 3 | 3.1 | 2 | 21.7 | 13 | Y | Y | Y | S/N holds but 85 s cadence misses periods under 5.7 min; fund 15 s windowed mode, 1 h per object. |
| S26B-031 | A census of stellar streams around nearby highly inclined galaxies | FLIC | Dark | 27.9 | 3 | 2 | 2.5 | 2.6 | 3 | 22.5 | 22.5 | N | part | N | Sky floor is 1.5 mag short without offset sky; 3 of 10 galaxies not up. Fund 7 with offset sky. |
| S26B-038 | Carbon enhancement in accreted and in-situ halo stars at \[Fe/H\] &lt; -2.5 | HRES | Grey | 21.8 | 2.5 | 2 | 1.5 | 2.15 | 5 | 0 | 0 | Y | Y | Y | 13 v 13 stars cannot separate 20% from 40%; no carbon correction; S24B-017 stars still unreduced. |
|   | Total |   |   | 119.8 |   |   |   |   |   | 55.3 |   |   |   |   |   |
