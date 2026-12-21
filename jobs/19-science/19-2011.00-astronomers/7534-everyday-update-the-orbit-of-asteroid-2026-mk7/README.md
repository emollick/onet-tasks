# Update the orbit of asteroid 2026 MK7

[All jobs](../../../README.md) › [Science](../../README.md) › [Astronomers](../README.md) › everyday assignment for O\*NET task 7534

> **O\*NET task:** Calculate orbits and determine sizes, shapes, brightness, and motions of different celestial bodies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit a new orbit to a month of asteroid positions, revise its brightness, size and close-approach figures, and produce nightly telescope pointing data. |
|:---|:---|
| Employer (invented) | Wissahickon Aerospace Corporation, Space Science Division, Philadelphia, PA |
| To hand over | Excel orbit solution record and CSV telescope ephemeris |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Olson <janice.olson@wissahickonaero.com>  
> **To:** Nicholas Moore <nicholas.moore@wissahickonaero.com>  
> **Cc:** Alexander Ramirez; Tunde Soto  
> **Date:** Monday, 20 July 2026, 9:12 AM  
> **Subject:** 2026 MK7: solution S02 and HP2 ephemeris, due Tuesday
>
> Dr. Moore,
>
> Please prepare solution S02 for 2026 MK7. Our current orbit, S01, rests on eight days of positions from June. We now have positions through 19 July, and Tunde's team begins a 24-night run on the object at HP2 on 22 July UTC.
>
> I require two files:
>
> 1. **2026MK7_S02_record.xlsx**, the completed solution record on Form OD-214-1. Please follow the S01 record for layout, with both sheets filled in, including the comparison with S01 and your remarks.
> 2. **2026MK7_S02_ephemeris.csv**, the nightly pointing ephemeris for HP2 from 22 July through 14 August, in the same columns as the S01 file.
>
> Please fit all of the positions together, following OD-214 Revision C. Thuy's spectrum is now in hand, so the size should be revised as well. You may use whatever fitting software you prefer.
>
> Dr. Ramirez will check the solution on Tuesday morning. The ephemeris then goes to Tunde, and the record goes to the program office, where Mary King will use the close-approach figures and the size in her monthly status. Please keep the remarks short and write them so that she can follow them.
>
> I would be grateful to have both files by 10:00 AM on Tuesday, 21 July.
>
> The following are attached:
>
> - K26M07K_obs.txt (all positions to date)
> - stations.csv
> - heliocentric_vectors_2026Jun-Oct.csv
> - OD-214_RevC_orbit_solutions.pdf
> - 2026MK7_S01_record.xlsx and 2026MK7_S01_ephemeris.csv
> - observing_notes_2026-07-19.eml
>
> Sincerely,
>
> Janice Olson  
> Manager, Small Bodies Group  
> Wissahickon Aerospace Corporation, Philadelphia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026MK7\_S01\_ephemeris.csv](inputs/2026MK7_S01_ephemeris.csv) · CSV table, 3 KB
- [2026MK7\_S01\_record.xlsx](inputs/2026MK7_S01_record.xlsx) · Excel workbook, 12 KB
- [K26M07K\_obs.txt](inputs/K26M07K_obs.txt) · text, 6 KB
- [OD-214\_RevC\_orbit\_solutions.pdf](inputs/OD-214_RevC_orbit_solutions.pdf) · PDF, 7 KB
- [heliocentric\_vectors\_2026Jun-Oct.csv](inputs/heliocentric_vectors_2026Jun-Oct.csv) · CSV table, 102 KB
- [observing\_notes\_2026-07-19.eml](inputs/observing_notes_2026-07-19.eml) · email, 2 KB
- [stations.csv](inputs/stations.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026MK7\_S02\_ephemeris.csv](output/2026MK7_S02_ephemeris.csv) · CSV table, 3 KB
- [2026MK7\_S02\_record.xlsx](output/2026MK7_S02_record.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Olson,
>
> The S02 record and the HP2 ephemeris for 2026 MK7 are ready for Dr. Ramirez to check. S02 agrees with S01 within its uncertainties. The one exception is S01's relative velocity, which is wrong.
>
> | | S01 | S02 |
> |---|---|---|
> | Closest approach (TT) | 30 Aug .565 ± 0.124 d | 30 Aug .663 ± 0.005 d |
> | Distance | 5,814,500 ± 75,200 km | 5,874,700 ± 2,900 km (15.28 lunar distances) |
> | Relative velocity | 11.732 km/s (wrong) | 11.684 ± 0.001 km/s |
> | H | 19.93 | 19.94 |
> | Diameter | 370 m (270 to 610) | 290 m (230 to 350) |
> | Orbit class | Amor, potentially hazardous | Unchanged |
>
> **For Mary King**
> - **S01 velocity:** Please do not reuse 11.732 km/s, and correct it if it has already been reported. I reproduce it only by using Earth's velocity at 0h on 30 August instead of at closest approach. Done correctly, the S01 orbit gives 11.681 km/s. Section 7 shows the issued value, and the remarks explain it.
> - **Size:** The estimate is smaller because Thuy's Sq classification means a more reflective surface. The object's brightness has hardly changed.
>
> **For Dr. Ramirez**
> - **Fit:** It uses 74 of the 76 positions, with a reduced chi-square of 0.78.
> - **Rejections:** No. 37 (HP2, 8 July) was merged with a star. No. 65 (LVA, 18 July) was poorly guided. Both match Tunde's notes.
> - **Check on the software:** I first refitted the June positions alone. That reproduced the S01 orbit, residuals and ephemeris to within rounding, apart from the velocity.
>
> **For Tunde**
> - **Pointing:** The 3-sigma uncertainty grows from 0.2 arcsec on 22 July to 12 arcsec on 14 August, well inside the field.
> - **Rates:** They hold at 05:00 UTC only and should be refreshed during the night. If held until dawn, they put the pointing off by about 60 arcsec on 14 August.
> - **Slow motion:** On 26 to 28 July the object barely moves at 05:00 UTC, so exposures should be spread over an hour or more.
>
> I dated the solution 21 July, because OD-214 starts the ephemeris on the first UTC date after issue. I entered Dr. Moore as preparer and left "Checked by" blank.
>
> Files are in output/:
> - 2026MK7_S02_record.xlsx
> - 2026MK7_S02_ephemeris.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the orbit fit, the close approach and all 24 nightly positions, and they match. Two bad measurements were properly dropped, the size follows the written procedure, and the remarks are clear enough for the program office.
- **Nothing** (counts). An independent recalculation reproduced the orbit, close approach and nightly pointing positions. Size and rejected positions follow the procedure. The remarks are clear and correctly flag a speed error in the earlier record.
- **Nothing**. I recalculated the orbit's fit to the sightings, the nightly pointing positions, the close-approach distance and the size. All matched. Both files follow the required form, and the remarks are clear, including a helpful correction to the earlier record.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The orbit, close approach, size and nightly pointing figures all hold up when recomputed from the supplied data. The record also correctly catches a speed error in the previous solution and gives observers useful, accurate advice. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The orbit is correct, and it finds and explains an error in the previous record's approach speed that the program office would have reused. | It fits all the data correctly by the procedure and catches a velocity error in the previous record that would have misled the comparison. | It fits the orbit correctly and also finds and explains a real error in the previous solution's close-approach speed. |
| What holds it back | The remarks are dense, with observer details and sigma figures mixed in, so a non-specialist must pick out what she needs. | The remarks run to seven dense paragraphs, longer than the short note requested, with some technical detail the program office does not need. | The remarks are dense, and the observer and correction notes are harder going than the program office reader needs. |
| Why this grade | My own recalculation matched the orbit, the close approach and the pointing positions I sampled. Both files follow the required form. It also caught an error in the earlier approved record that most people would have carried forward. | Both files are complete, correct and ready to use. The two bad positions were properly rejected, the size was revised, and the remarks explain an inherited error and warn observers about tracking drift most people would miss. | My own recalculation matched its close approach and sky positions. Both files follow the procedure and can be used as they are. It also caught an inherited speed error and warned observers about tracking drift, which most would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files are complete and follow the procedure. Recalculating the orbit matched the nightly positions, the fit quality and the close-approach distance and speed. The remarks are clear and flag an error in the earlier solution.
- **Nothing** (counts). I recalculated the orbit fit, rejections, close approach, size and nightly pointing positions, and they matched. Both files are complete and follow the procedure. The remarks are clear and flag a real error in the earlier solution.
- **Nothing**. An independent recalculation reproduced the orbit fit, close approach, size and nightly pointing positions. The procedure was followed, both bad measurements were properly excluded, and the remarks are clear enough for the program office.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The orbit, close-approach figures, size and all 24 nights of pointing hold up when recalculated independently. The work also catches and clearly explains a wrong speed in the previous solution. Nothing wrong was found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It delivers a sound full-arc orbit fit and also finds, explains and quantifies an error in the previously issued close-approach velocity. | It fits all the positions correctly and also finds, explains and corrects a wrong relative velocity in the previously issued solution. | It completes a correct orbit fit by the written procedure and also finds and explains a wrong velocity in the previous issued record. |
| What holds it back | The remarks run to seven dense paragraphs, longer and more technical than the short notes requested for the program office. | The remarks run to seven dense paragraphs, longer and more technical in places than the short notes requested for the program office. | The remarks run to seven dense paragraphs, longer and more technical in places than the short notes requested for the program office. |
| Why this grade | Both files are complete, follow the procedure and can be used immediately. The right two bad positions were dropped, the size was properly revised, and an earlier published speed error was caught that most would have passed along. | Both files follow the procedure, the two bad positions are rejected with causes, and no significant error was found. It also catches a mistake in the earlier record and gives observers practical tracking advice most would omit. | Both files are complete, follow the house procedure and can be used as they stand. It rejects the right two bad positions, catches an error in the earlier record that most would miss, and gives observers practical tracking advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent numerically integrated weighted least-squares fit (seven perturbers, light time, OD-214 constants). Refitting the 28 June positions reproduces S01.
- Rejection sequence (one at a time, largest chi first) removes No. 37 then No. 65, with final chi 13.3 and 7.44. The next largest is 2.48 and nothing is restored. Matches the record.
- Elements, state vector, all 1-sigma values, RMS 0.204/0.185 arcsec and reduced chi-square 0.783 agree with my fit to a small fraction of sigma.
- MOID 0.03750 au. Close approach Aug 30.663 TT +/- 0.005 d, 0.039270 au, 5,874,700 +/- 2,900 km, 15.28 LD, 11.684 km/s. All match.
- H 19.944, scatter 0.151, 70 magnitudes; diameter 291 m (231 to 353 m), which rounds to 290 (230 to 350). Sq class and albedo 0.22 (0.15 to 0.35) are correct under OD-214.
- S01 velocity claim: the S01 orbit gives 11.681 +/- 0.009 km/s at closest approach, and 11.732 only with Earth's velocity at 0h on 30 August. The correction in the remarks is right.
- Residuals sheet: all 76 rows match the observation file, station sigmas, band corrections, my residuals, chi and H values.
- Section 7: every previous and current value matches its source, and the differences and sigma ratios recompute correctly.
- Ephemeris: all 24 nights recomputed. Positions agree within 0.06 arcsec. Distances, angles, V, rates, PA, altitude, Moon columns and Unc3s agree to rounding.
- CSV format: two comment lines, the same header and column order as S01, 17 columns, 22 July to 14 August complete.
- Observer remarks: drift from holding the 05:00 rates until astronomical dawn is 19 to 28 arcsec in July and about 65 arcsec on 14 August. Zenith distance is under 2 degrees through 4 August. Slow motion on 26 to 28 July confirmed.
- Page images: nothing is cut off, overlapping or unreadable. "Checked by" is blank as required, and both requested files are present and correctly named.

Inspector 2:

- Wrote my own weighted least-squares fit with a numerically integrated orbit (Sun plus seven perturbers, light time, precession-nutation). It reproduces the S01 state, residuals, uncertainties and ephemeris.
- Refit all 76 positions with the one-at-a-time rejection rule: No. 37 goes first, then No. 65 (final chi 13.30 and 7.44), and the next largest is 2.48. This matches the record: 74 used, 2 rejected.
- Elements, state vector, 1-sigma values, RMS (0.204 and 0.185 arcsec) and reduced chi-square (0.783) all agree with the record to well inside their uncertainties.
- MOID 0.037496 au, Amor class and hazardous status confirmed.
- Close approach recomputed: Aug 30.663 TT (15:54 UTC) +/- 0.0050 d, 0.039270 +/- 0.000019 au, 11.6843 +/- 0.0007 km/s. All match.
- Claim that the S01 velocity is wrong: the S01 orbit gives 11.681 +/- 0.009 km/s at closest approach, and 11.732 km/s only when Earth's velocity at 0h on 30 August is used. The claim is correct.
- H 19.944 from 70 magnitudes, scatter 0.151, diameters 291, 231 and 352 m before rounding. These match 19.94, 0.15, 290 and 230 to 350 m, and the Sq albedo values follow OD-214.
- All 76 residual rows checked against the observation file and my fit: positions, stations, magnitudes, band corrections, O-C, chi, flags and reduced H. No discrepancies.
- All 24 ephemeris lines recomputed: position, distances, elongation, phase, V, rates, PA, altitude, Moon and 3-sigma uncertainty agree to rounding. Dates, columns, header and line endings match the S01 file.
- Section 7 differences and sigma ratios agree with the S01 and S02 values.
- Observer remarks checked: rate drift by dawn is about 18 to 27 arcsec in July and about 63 arcsec on 14 August. The object passes within 2 degrees of the zenith through 4 August, and the slow motion on 26 to 28 July is confirmed.
- Page images and the covering message checked against the files: everything is legible, consistent and complete, and 'Checked by' is blank as required.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 74 of 76 positions are used. Under the chi > 3.5 rule two are rejected: HP2 2026 07 08.23434 (chi about 13.3, merged with a star) and LVA 2026 07 18.12959 (chi about 7.4, poorly guided). The next largest chi is about 2.5. RMS is about 0.204 arcsec in RA cos Dec and 0.185 arcsec in Dec; reduced chi-square is about 0.78; arc is 30.90 days.
   - The work **agrees**
2. Osculating elements at 2026 Jun 9.0 TT, ecliptic J2000 (1-sigma): a 2.02290 au (0.00029), e 0.487092 (0.000062), i 17.6812 deg (0.0010), node 154.4858 deg (0.0042), peri 194.6144 deg (0.0053), M 327.8450 deg (0.0068), q 1.037559 au (0.000023), period 1050.9 d (0.22), perihelion JD 2461294.3651 TT (0.0002). From weighted least squares with seven perturbers, confirmed by a second independent fit to within 0.02 sigma.
   - The work **agrees**
3. Every element moved from S01 by less than 1 S01 sigma (0.6 to 0.8), so S02 is consistent with S01. The uncertainties shrink by a factor of roughly 12 to 26.
   - The work **agrees**
4. Next close approach: 2026 Aug 30.663 TT (0.005 d) at 0.03927 au (0.00002), about 5.875 million km or 15.28 lunar distances, with relative velocity 11.745 km/s. S01 gave Aug 30.565 and 0.03887 au.
   - The work **differs, and the work is right**: Time and distance match. Velocity is 11.684 km/s; 11.745 appears only using Earth's velocity at 0h, not closest approach.
5. Class stays Amor (q above 1.017 au). Earth MOID is about 0.0375 au with the OD-214 Earth orbit, so with H 19.94 the object remains potentially hazardous.
   - The work **agrees**
6. H = 19.94 (G 0.15) from 70 magnitudes on accepted positions, scatter 0.15 mag. Including the two rejected positions' magnitudes would be against OD-214.
   - The work **agrees**
7. Spectral class Sq takes the S-complex albedo 0.22 (0.15 to 0.35), giving a diameter of 290 m, range 230 to 350 m. S01 gave 370 m, range 270 to 610 m, for an unclassified object.
   - The work **agrees**
8. The ephemeris has 24 lines at 05:00 UTC, topocentric for HP2. First, 22 July: RA 18 56 43.76, Dec +32 45 54.7, V 19.2, rate 0.231 arcsec/min at PA 325, 3-sigma 0.2 arcsec. 27 July: slowest motion, 0.055 arcsec/min. Last, 14 August: RA 19 13 58.0, Dec +27 44 01, distance 0.1185 au, V 17.3, rate 2.21 arcsec/min at PA 151, 3-sigma about 12 arcsec.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
