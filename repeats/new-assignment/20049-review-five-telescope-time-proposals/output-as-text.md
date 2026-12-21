# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026Q3\_Primary\_Review\_Freeman.docx

[Open the file](output/2026Q3_Primary_Review_Freeman.docx) · Word document, 48 KB

Patapsco University Telescope Allocation Committee · Mesa Blanca Observatory 3.5-m

| **Primary reviewer** | Roger Freeman |
|----------------------|---------------|
| **Date completed**   |               |

#### Summary of recommendations

*List the proposals in order of priority, highest first. Recommended awards should fit the half-nights available (6 dark, 3 gray, 5 bright).*

| **Rank** | **Proposal** | **PI**    | **Grade** | **Requested** | **Recommended**      | **Moon**                 |
|----------|--------------|-----------|-----------|---------------|----------------------|--------------------------|
| 1        | PU-26Q3-01   | Okafor    | 1.5       | 4             | 3 (12 h ToO ceiling) | 2 dark, 1 bright         |
| 2        | PU-26Q3-03   | Moore     | 2.0       | 5             | 4                    | 4 dark                   |
| 3        | PU-26Q3-05   | Collins   | 2.0       | 4             | 4                    | 4 bright                 |
| 4        | PU-26Q3-02   | Cruz      | 2.5       | 4             | 2                    | 2 gray                   |
| 5        | PU-26Q3-04   | Papadakis | 4.0       | 4             | 1                    | 1 gray                   |
|          | Total        |           |           | 21            | 14                   | 6 dark, 3 gray, 5 bright |

Notes for the committee on the overall ranking and use of the time (optional):

**Where the 7 half-nights come from.** Papadakis −3, Cruz −2, Okafor −1, Moore −1. Each award is set at what the program can use this quarter. Okafor is limited by weather, Moore by four targets that are out of season, and Cruz by the read noise of ECHO on faint stars. Collins asked for what the program needs. Papadakis gets the one half-night left over.

**Suggested blocks.** They match the Moon conditions with no swaps. Targets and exposures are in the technical notes.

| **Program**  | **Blocks**                          | **Use**                               |
|--------------|-------------------------------------|---------------------------------------|
| Okafor (ToO) | PU-05, PU-06 (dark), PU-08 (bright) | Given up to cover the 12-hour ceiling |
| Moore        | PU-01, PU-02, PU-10, PU-11 (dark)   | Eight of 12 galaxies, TWINSPEC LR     |
| Collins      | PU-04, PU-09, PU-13, PU-14 (bright) | All 20 stars, ECHO                    |
| Cruz         | PU-03, PU-07 (gray)                 | Three of seven stars, ECHO            |
| Papadakis    | PU-12 (gray)                        | Eight of 22 AGN, TWINSPEC LR          |

**If the committee wants to change the split,** I would cut in this order: Papadakis’s half-night, Okafor’s third (likely to be only about half used), then Moore’s fourth (loses one galaxy). Nobody has a strong case for more than is listed.

**Grades and interests.** Grades are for science and design only; feasibility problems are recorded separately, as the call asks. Amy Okafor is also Co-I on Collins, Matthew Cruz is Co-I on Okafor, and Curtis Johnson is Co-I on both Cruz and Moore.

#### PU-26Q3-01 (Okafor)

[TABLE]

##### Comments to the PI

*Sent word for word, unsigned. Usually 150–300 words: what is proposed, strengths, weaknesses, reason for the recommended award, what would make it stronger.*

This proposal asks for target-of-opportunity spectra of up to eight Type II supernovae within 48 hours of first light, with a second spectrum two days later, to measure how often flash features occur, how long they last, and what mass-loss rates they imply.

The question is important and only very early spectra can answer it. The 2025 program showed that the method works here: SN 2025uqv was observed 5.5 hours after the trigger, its narrow lines had gone by day 3.4, and a paper was submitted in January. The paired spectra are the strongest part of the plan.

Two points need attention. First, the LR spectra cannot give the wind velocity. At R = 900 the resolution is about 330 km/s, while red supergiant winds are usually tens of km/s, so the line cores will be unresolved. The data will give the ratio of mass-loss rate to wind velocity, not the rate “without further assumptions.” Either carry a range of assumed velocities through to the rates, or add an MR spectrum (R = 3500, about 86 km/s) of the brightest events, to measure fast winds and set limits on slow ones. Second, eight triggers is not a conservative request. Ten eligible supernovae per quarter become about five after normal Q3 weather losses, or about six triggers once other transients are included.

The recommended award is therefore 3 half-nights, which covers six full triggers at 2.0 hours each. A fourth would probably go unused.

Five new events will fix the flash fraction only to about ±20 percentage points. A future proposal would be stronger if it led with durations and mass-loss rates, showed how the fraction will be combined with published samples, gave trigger numbers net of weather, and said what the second epoch adds when the first shows no narrow lines.

##### Technical notes

*Exposure times, signal-to-noise, target visibility, Moon, time request. Also sent to the PI and to the telescope program manager.*

**Signal-to-noise.** Confirmed in dark time: 16 per Å at r = 19.4 for 2 × 1800 s (5500 Å). In gray time it is 12. In bright time it is 6.5, and 5.9 at the r = 19.5 trigger limit, below the stated minimum of 7. With a bright Moon up, trigger only for r \< 19.3 or add a third exposure.

**Time.** 69 + 49 min = 2.0 h per trigger is correct for the overheads listed. It leaves out flux standards (10 min each), which the line luminosities need. One per epoch makes a trigger 2.3 h, so 12 h covers five full triggers instead of six. Scaling the spectra to ZTF or ATLAS photometry would avoid most of that cost. If ECHO is mounted, add 20 min for the instrument change.

**Trigger rate.** 40 per year is 3.3 per month. With losses of 55, 50 and 35 percent (July, August, September), about 5.3 Type II events can be observed. If one trigger in seven is something else, that means 6.2 triggers.

**Setup and blocks.** Keep LR, 1.5″ slit, 2 × 1800 s then 2 × 1200 s. The ceiling is set in hours, so time saved on single-epoch events can go to further triggers. Half-nights given up to cover it: PU-05 and PU-06 (dark), PU-08 (bright).

##### Comments for the TAC only

*Not passed on to the PI.*

Best science of the five. The risk is unused time: in 2025 Q3 the program was awarded 12 h and used 5.1 h, and whatever is not triggered goes back to the consortium. From the rate and weather above I expect about 7 h to be used under an 8-hour ceiling, 9 h under 12 and 9.5 h under 16. The third half-night is worth giving because no other proposal can use the block. If the committee finds a better use for it, 2 half-nights would still be a sound award.

#### PU-26Q3-02 (Cruz)

[TABLE]

##### Comments to the PI

*Sent word for word, unsigned. Usually 150–300 words: what is proposed, strengths, weaknesses, reason for the recommended award, what would make it stronger.*

This proposal would observe seven warm hydrogen-atmosphere white dwarfs with ECHO to confirm possible Ca II K lines, separate them from interstellar absorption, and derive accretion rates of planetary debris.

The idea is good. In these stars metals sink within days to years, so the measured rate is the current one. High resolution is the right tool.

The main problem is the exposure times. The S/N of 31 measured on G191-B2B agrees with the Rev. 14 performance summary, but it cannot be scaled to these stars by the square root of the photons. At 3950 Å ECHO is limited by read noise for stars fainter than about magnitude 13.5, and S/N then falls in proportion to flux. In 4 × 1800 s the seven stars reach about 16, 12, 7, 6, 5, 4 and 3, not 25 to 10. Only the first two meet the requirement of 10. For the four faintest, the 3σ limit is about equal to the expected line or larger, so a non-detection would not be a useful limit.

There are two scientific concerns. Seven stars are too few to show a trend with cooling age against the large scatter the proposal describes. Stars chosen for 2 to 4σ features will also tend to have weaker lines than listed.

The recommended award is 2 half-nights for J1738+2437, J1952+4118 and J1821+0942, with exposures redistributed to give each S/N of at least 9. The other four are too faint for ECHO.

To make a future proposal stronger: choose stars brighter than V ≈ 14.8, where four exposures give S/N of 10; include stars with no survey hint of calcium for an unbiased occurrence rate; simulate how many stars are needed to detect the expected decline; and use the Hα core, recorded in the same exposure, to show that the calcium is photospheric.

##### Technical notes

*Exposure times, signal-to-noise, target visibility, Moon, time request. Also sent to the PI and to the telescope program manager.*

**Signal-to-noise.** Rev. 14 values at 3950 Å, interpolated in magnitude with V taken as the AB magnitude. This is slightly generous, because the Balmer wings lower the flux at 3934 Å. The 3σ limit is the proposal’s 35 mÅ at S/N = 10, scaled. J0044+0536 is beyond the table and is extrapolated in proportion to flux.

| **Star**       | **V** | **S/N claimed** | **S/N Rev. 14, 4 × 1800 s** | **3σ limit (mÅ)** | **Listed EW (mÅ)** | **Exposures for S/N 10** | **Time (h)** |
|----------------|-------|-----------------|-----------------------------|-------------------|--------------------|--------------------------|--------------|
| **J1738+2437** | 14.21 | 25              | 16                          | 22                | 38                 | 2                        | 1.1          |
| **J1952+4118** | 14.63 | 20              | 12                          | 30                | 95                 | 3                        | 1.7          |
| **J1821+0942** | 15.18 | 16              | 7.4                         | 48                | 52                 | 8                        | 4.3          |
| J2116−0424     | 15.44 | 14              | 5.9                         | 59                | 60                 | 12                       | 6.4          |
| J2237+3348     | 15.72 | 12              | 4.6                         | 76                | 44                 | 19                       | 10.1         |
| J2329+1212     | 15.95 | 11              | 3.8                         | 93                | 75                 | 29                       | 15.3         |
| J0044+0536     | 16.17 | 10              | 3.1                         | 114               | 70                 | 43                       | 22.7         |

**Time.** 2.2 h per star and 15.4 h in total are correct for 4 × 1800 s. Reaching S/N = 10 on all seven would take about 62 h.

**Plan (keep the three stars in bold).** PU-03: J1738+2437 4 × 1800 s, then J1821+0942 2 × 1800 s (201 of 202 min). PU-07: J1821+0942 4 × 1800 s, then J1952+4118 3 × 1800 s (233 of 234 min). This gives S/N of 16, 9.0 and 10, and the listed lines at about 5, 4 and 8σ. Airmass stays below 1.25. Neither block has any slack, so if time runs short drop one exposure of J1952+4118 (S/N 8, still ample for a 95 mÅ line).

**Visibility and Moon.** All seven stars can be observed in Q3. Moonlight does not matter, so bright blocks of the same length at similar LST would do. If ECHO allows on-chip binning along the slit, it would reduce the read noise; the PI should ask the program manager.

##### Comments for the TAC only

*Not passed on to the PI.*

The grade is for the science. The S/N error is recorded under feasibility. Two half-nights match the PI’s stated minimum, although he expected four stars from them. If the committee wants to give only one, PU-03 can hold J1738+2437 and J1952+4118 at 3 × 1800 s each (201 of 202 min, S/N 14 and 10). I would not add a fourth star: J2116−0424 needs more than 6 h on its own.

#### PU-26Q3-03 (Moore)

[TABLE]

##### Comments to the PI

*Sent word for word, unsigned. Usually 150–300 words: what is proposed, strengths, weaknesses, reason for the recommended award, what would make it stronger.*

This proposal would measure direct-method oxygen abundances in 12 gas-rich dwarf galaxies and combine them with 38 from the literature, to test whether gas content drives the scatter in the mass–metallicity relation.

This is a strong proposal. It makes a numerical prediction that the data can contradict, it justifies the direct method well, the literature sample is already in place, and the exposure times are correctly derived.

The main problem is the season. The four galaxies at RA 10h to 11h are past the 60° zenith-distance limit before the first Q3 block begins, at LST 16h03, and cannot be observed this quarter. Passing near the zenith depends only on declination. To check the season, compare each RA with the LST range of every block in the call. These four would suit a Q1 or Q2 request.

The recommended award is 4 dark half-nights for the other eight. They need 13.3 hours as planned, and the remaining time allows longer exposures on the faintest. Losing four galaxies costs less than it may seem: scaling from the errors in the proposal, the slope would be known to about ±0.10 instead of ±0.09.

Four changes would strengthen the analysis and the next proposal. (1) If time is short, choose targets by gas fraction, not 4363 Å flux. The seven brightest are gas-poorer on average than the others, and two are not observable. (2) In the eight remaining galaxies gas fraction and stellar mass are strongly anticorrelated (r = −0.85), so fit both together instead of fitting mass first. (3) Stellar mass enters both axes, so its errors alone can create or hide a slope. Include them. (4) Requiring a minimum predicted 4363 Å flux favors hot, metal-poor galaxies. Use a simulated sample to show the effect on the scatter.

##### Technical notes

*Exposure times, signal-to-noise, target visibility, Moon, time request. Also sent to the PI and to the telescope program manager.*

**Visibility.** At LST 16h03 (start of PU-01) J1106+2024 is at airmass 2.5 and setting, and J1004+2736, J1029+1219 and J1051+0855 are at 3.9 or more. Swapping blocks within the month would not recover them. The other eight are all observable below airmass 1.5 in the plan below.

**Signal-to-noise.** The listed values of 7 to 15 agree with Rev. 14 (3σ = 3.8 × 10⁻¹⁷ in 1800 s, dark). They assume an unresolved source, and H II regions extended along the slit will do somewhat worse. J2214+1818 (6.6) and J1446+2412 (7.1) have little margin over the requirement of 6, so they get more exposures. The brighter ones can take fewer. Dark time is needed: in gray time the two faintest fall to about 4.5.

**Time.** 1.67 h per galaxy and 20.0 h for twelve are correct. Eight take 13.3 h. Twilight standards may fall outside an assigned half-night, so the plan allows 10 min per block for one.

| **Block (dark)** | **Galaxies, in order (number of 1800-s exposures)** | **Predicted S/N at 4363 Å** | **Time used**  |
|------------------|-----------------------------------------------------|-----------------------------|----------------|
| PU-01            | J1446+2412 (3), J1612+1130 (2)                      | 9.2\*, 11                   | 180 of 193 min |
| PU-02            | J1446+2412 (2), J1539+1642 (2)                      | 9.2\*, 9.8                  | 149 of 197 min |
| PU-10            | J2214+1818 (4), J0052+2824 (3)                      | 7.6, 8.1                    | 241 of 259 min |
| PU-11            | J2301+2554 (2), J2347+0936 (2), J0148+1407 (3)      | 7.9, 12, 9.0                | 249 of 265 min |

\* Both nights combined. Splitting J1446+2412 keeps it at lower airmass and means that losing one July night does not lose the galaxy.

**Setup.** Keep LR with the 1.5″ slit. There is no dispersion corrector, so set the slit at the parallactic angle above airmass 1.2. Most of the targets pass that during their exposures.

##### Comments for the TAC only

*Not passed on to the PI.*

The season error is serious for a first look at the target list, but it is easy to correct and two-thirds of the sample survives. I have kept it out of the grade. No other proposal needs dark time, so a fourth half-night here displaces nobody.

With average weather (55 percent lost in July, 35 percent in September) expect four or five galaxies, not eight. The defense is planned for spring 2028, so there is time for a follow-up request. If the committee gives 3 half-nights, drop J1612+1130 and put J1446+2412 (3 exposures) and J1539+1642 (2) in PU-01.

#### PU-26Q3-04 (Papadakis)

[TABLE]

##### Comments to the PI

*Sent word for word, unsigned. Usually 150–300 words: what is proposed, strengths, weaknesses, reason for the recommended award, what would make it stronger.*

This proposal asks for another quarter of monitoring of 22 changing-look AGN, to extend light curves begun in 2023 Q4, catch further transitions, and help decide between changes in accretion rate and changes in obscuration.

Regular spectroscopy is the right way to time these transitions, and the program has built a valuable data set of 123 spectra. The rise in broad Hβ in J1615+4543, followed through the event, is a very good result.

The case for more data now is weak. Long-term programs are judged on what the new data add, and the proposal does not say what one more epoch would show or which result would favor accretion over obscuration. Data from the last seven half-nights are not yet reduced, so the present state of the sample is unknown. After 26 half-nights the first paper is still in preparation, and two of the three transitions are still being analyzed.

The recommended award is 1 half-night in gray time. This is below the stated minimum of two, but it covers the three objects that have changed and five others, and so protects the most valuable light curves while the analysis catches up. (One epoch of all 22 objects would need three half-nights, not four.)

Three things would make the next proposal much stronger. (1) Reduce all the data and submit the J1615+4543 paper. (2) Use the spectra in hand to test the two explanations. LR covers both Hα and Hβ for every object, so the Balmer decrement and continuum color can show whether reddening changed, and archival mid-infrared photometry can show whether the dust responded. State in advance what each explanation predicts. (3) Use public ZTF light curves to choose when to take spectra. That would need far less time and reduce the risk of missing a transition.

##### Technical notes

*Exposure times, signal-to-noise, target visibility, Moon, time request. Also sent to the PI and to the telescope program manager.*

**Signal-to-noise.** Confirmed: 2 × 600 s at g = 18 in gray time gives 20 per Å at 5500 Å. For the faintest objects (g = 18.3) it is about 16.

**Time.** 29.4 min per object is correct. All 22 take 10.8 h, plus two standards per half-night, or 11.8 h in three half-nights.

**Visibility.** All 22 can be observed in Q3, but not all in any one block. Those at RA 15h need a July block, and those at RA 0h to 1h are best in September.

**Plan.** PU-12 (LST 19h14 to 23h43), eight objects and two standards, 255 of 268 min, airmass 1.1 to 1.4. Keep the three transition objects J1615+4543 (observe first), J2206+0316 and J2346+1947. The suggested others have four or five epochs each: J1639+3304 (second), J2257+2223, J2328+2815, J0015+0926 and J0026−0327. The PI may replace any of these five with an object in the same RA range whose ZTF brightness has changed.

**Figure 1.** Please check the flux scale before publication. A continuum of 0.6 × 10⁻¹⁵ at 5100 Å corresponds to an AB magnitude of about 17.1, but Table 1 gives g = 18.3 for this object.

##### Comments for the TAC only

*Not passed on to the PI.*

This one takes the largest cut. By the call’s definition a 4.0 is scheduled only if time is left over, and one gray half-night is: the other four proposals are each at the most they can use well. It is the first award I would remove. Giving zero until the backlog is cleared would also be reasonable, but PU-12 then has no strong use.

If the award stands, I suggest telling the PI that the next request will be judged on the reduced light curves through 2026 Q1 and the submitted paper. The table of past use stops at 2026 Q1. Dana may know whether the program has time in 2026 Q2. If it does not, the gap the proposal warns about has already begun.

#### PU-26Q3-05 (Collins)

[TABLE]

##### Comments to the PI

*Sent word for word, unsigned. Usually 150–300 words: what is proposed, strengths, weaknesses, reason for the recommended award, what would make it stronger.*

This proposal would observe 20 bright, very metal-poor giants selected from Gaia XP metallicities, to find r-process-enhanced (r-II) stars, compare accreted and in situ orbits, and test the XP metallicity scale below −2.5.

This is a well-prepared program. The pilot confirmed 9 of 11 candidates and found one new r-II star, the paper was submitted within months, and the reduced spectra are public. The exposure times, overheads and visibility all check out. Bright r-II stars for detailed follow-up and a better XP calibration are useful results that this sample can deliver.

The weak point is the second aim. If about one star in ten is r-II, each group of ten will contain about one. Even four in one group and none in the other would not be significant at the 95 percent level. Telling a 20 percent fraction from 5 percent takes about 75 stars in each group. Present this aim as a contribution to a larger sample.

The recommended award is the full 4 half-nights, for the first and third aims.

Three suggestions. (1) The equal split between orbit classes is no longer needed, so consider replacing some of the fainter stars that are not among the most metal-poor with brighter ones from the list of 143. Each star brighter than V ≈ 12 takes about half an hour, so the same time would yield more stars and more r-II discoveries. (2) To pursue the question of origins, add published r-II surveys, with orbits computed from Gaia in the same way, and state the sample size needed. (3) The S/N goal is set at 5500 Å, but europium is measured at 4129 Å, where these red stars are fainter. Use the pilot spectra to give the S/N there and the smallest \[Eu/Fe\] that can be detected.

##### Technical notes

*Exposure times, signal-to-noise, target visibility, Moon, time request. Also sent to the PI and to the telescope program manager.*

**Signal-to-noise.** The 5500 Å values agree with Rev. 14 to within 2 for all 20 stars. At 4129 Å, allowing for B−V, they correspond to only about 20 to 30 per pixel. That should be compared with the europium line strength expected at \[Eu/Fe\] = +0.7.

**Time.** The sum of 16.5 h is correct. The twelve stars brighter than V = 12.3 take 6.7 h.

**Visibility.** All 20 stars can be observed in the bright blocks. The grouping below keeps every star below airmass 1.5. It leaves only 13 min spare over four blocks, so if a night runs short, cut J1722+1239 to two exposures (S/N 50) or drop J0132+4411.

| **Block (bright)** | **Stars, in order**                                                    | **Time used**  |
|--------------------|------------------------------------------------------------------------|----------------|
| PU-04              | J1630+2702, J1702−0130, J1722+1239, J1747+1512                         | 205 of 209 min |
| PU-13              | J1606+3510, J2041+0027, J2102−0922, J2128+2147, J2247−0709, J2311+2132 | 271 of 275 min |
| PU-09              | J2152+0408, J2221+0937, J2340+2610, J0132+4411, J0212+3718             | 242 of 243 min |
| PU-14              | J0018+3731, J0056−0601, J0248+1301, J0321−0448, J0354−0700             | 274 of 277 min |

**Setup and Moon.** Keep the standard ECHO format. Moonlight makes little difference at these magnitudes, so gray or dark blocks at similar LST would also do. PU-04 is the only bright block that reaches all the RA 16h to 17h stars at low airmass. Any substitute stars should fit the same RA ranges.

##### Comments for the TAC only

*Not passed on to the PI.*

The full award reflects how little is wrong and that no other proposal needs the bright blocks. If bright time is wanted elsewhere, the PI’s own two-half-night version is still worthwhile: 12 stars brighter than V = 12.3, plus J2340+2610 for the metal-poor end, take 7.9 h. Expect about two new r-II stars from 20, or about one from 13.

Amy Okafor is Co-I here and PI of PU-26Q3-01.
