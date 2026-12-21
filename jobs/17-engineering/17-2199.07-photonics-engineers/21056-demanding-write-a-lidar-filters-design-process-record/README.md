# Write a lidar filter's design process record

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 21056

> **O\*NET task:** Document photonics system or component design processes, including objectives, issues, or outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Document how a narrow 1064 nm filter for a balloon lidar was designed, what went wrong and where it ended up, and answer the review board's questions. |
|:---|:---|
| Employer (invented) | Pantano Thin Films, Inc., Tucson, AZ |
| To hand over | Word design process record, Excel workbook of calculations, and short cover email (text file) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **35 minutes**, so 98.2% of a person's time is saved (three judges: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Luna, Altar Valley Atmospherics  
> **To:** Julia Petrov, Pantano Thin Films  
> **Date:** Tuesday, January 13, 2026, 11:52 AM  
> **Subject:** Filter design process record for our CDR
>
> Julia,
>
> Sorry, between meetings, so this is quick. Carlos told me you have our 1064 filter job now. The design process record on your quote is the last thing I'm missing for TERN's CDR on Thursday the 22nd. I need it by noon this Friday, the 16th. It goes straight into the board's package.
>
> What I'm after is one document that tells the whole story of how that filter got designed. What we asked for and how that moved. What you tried, what you dropped and why. What went wrong along the way and what you did about it. Where it ended up against the spec, for the parts you're delivering. Include what the coating is made of, they will ask.
>
> It also has to answer the board's filter RFAs, by number, each with the answer, the evidence and a status you'd stand behind. Nancy Morgan chairs and she reads everything. She's an optics person but not a coatings person, and the rest of the board is gondola, software and ops. Plots help. They print it, so it has to work on paper. Twelve to fifteen pages is about right.
>
> Please send:
>
> 1. The record, as a Word file.
> 2. An Excel workbook with the numbers behind it. Tyrone will want to follow the math, so leave the formulas in.
> 3. A short cover email to me, as a text file, that I can forward to Tyrone and Nancy. I'm traveling and probably won't open the record itself until the night before the review, so anything I need to know before then goes in the email.
>
> I don't have all the history on your side. Carlos said everything is in the job folder: his log, the design sheets, the test data, our spec and ICD, the RFA list and the emails.
>
> Thanks. Have to run.
>
> Folake
>
> Folake Luna  
> Payload Systems Lead, Altar Valley Atmospherics

Files that came with it ([all of them as text](inputs-as-text.md)):

- [10418\_acceptance\_R-2263.xlsx](inputs/10418_acceptance_R-2263.xlsx) · Excel workbook, 9 KB
- [10418\_characterization.xlsx](inputs/10418_characterization.xlsx) · Excel workbook, 8 KB
- [10418\_design\_iterations.xlsx](inputs/10418_design_iterations.xlsx) · Excel workbook, 14 KB
- [10418\_design\_log.docx](inputs/10418_design_log.docx) · Word document, 39 KB
- [AVA-ICD-0322\_RevC\_receiver\_optics.pdf](inputs/AVA-ICD-0322_RevC_receiver_optics.pdf) · PDF, 5 KB
- [AVA-SPEC-0317\_RevC\_filter.pdf](inputs/AVA-SPEC-0317_RevC_filter.pdf) · PDF, 4 KB
- [AVA\_email\_thread.txt](inputs/AVA_email_thread.txt) · text, 4 KB
- [M-1017\_transmitted\_wavefront.pdf](inputs/M-1017_transmitted_wavefront.pdf) · PDF, 107 KB
- [Q25-118\_quote\_and\_terms.pdf](inputs/Q25-118_quote_and_terms.pdf) · PDF, 3 KB
- [QP-07\_spectral\_measurement.pdf](inputs/QP-07_spectral_measurement.pdf) · PDF, 3 KB
- [R-2263\_cary\_scans.xlsx](inputs/R-2263_cary_scans.xlsx) · Excel workbook, 43 KB
- [TERN\_PDR\_RFA\_log.xlsx](inputs/TERN_PDR_RFA_log.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_email.txt](output/cover_email.txt) · text, 2 KB
- [TERN\_filter\_design\_process\_record.docx](output/TERN_filter_design_process_record.docx) · Word document, 702 KB
- [TERN\_filter\_numbers.xlsx](output/TERN_filter_numbers.xlsx) · Excel workbook, 272 KB

TERN\_filter\_design\_process\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TERN_filter_design_process_record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TERN_filter_design_process_record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> The record (13 pages), the workbook and the cover email to Folake are done. **Please send the email today and call Tyrone.** He permanently bonds S/N 02 into the flight cell on Tuesday the 20th, and S/N 02 does not meet spec.
>
> **What I found**
> - **S/N 02 and 03 miss the laser line by about 0.46 nm.** In use, S/N 02 passes about 46% of the laser, and 36% at worst, against the 85% required. S/N 03 is about the same.
> - **There were two errors, both ours:**
>   - The 0.29 nm "vent shift" of 8 July was really the difference between air wavelengths (Cary) and vacuum wavelengths (TLS and the laser).
>   - The temperature correction was never redone for N-BK7, which added another 0.18 nm.
> - **Tyrone's bench reading confirms it.** He measured 1.5% at 0°. Our own scan predicts 1.5% once it is read as air wavelengths.
> - **S/N 10 and 12, set aside as "off wavelength", are on the line.** They calculate to 91% and 90% at worst. The record proposes swapping them in at no charge.
> - **Not every RFA closes, despite Carlos's note.** RFA-07, 08, 11 and 12 can close. These three stay open:
>   - **RFA-09:** the flight part fails.
>   - **RFA-14:** the blocking scan only reaches the instrument floor, OD 5.1.
>   - **RFA-15:** the wavefront report predates the coating.
>
> **Please check before sending**
> 1. The email says you aim to deliver S/N 10 and 12 by Wednesday the 21st. That date is my proposal, so confirm it with Ruth and Rosemary. Both parts need a TLS check, dimensions and a formal release first.
> 2. The email copies Tyrone, and it serves as our written notice under term 9 of the quote. Rosemary should see it first.
> 3. Ask Bryan what the rear coating is made of and how thick it is. The folder doesn't say, and the record lists it as an open action. I took "ion-beam sputtering" from the run settings, so have him confirm that too.
> 4. RFA-15 needs an outside lab with a source near 1064 nm, because our interferometer can't see through a finished filter.
> 5. Fill in the prepared and released block on page 12.
>
> **Left out under term 7:** layer thicknesses, chamber settings, run cost, yield and the other customer's name. I also left out the other parts' results, because together they would show the yield.
>
> **For our side only:** any other job aimed with the 0.29 nm offset since July could have the same fault.
>
> Files are in output/:
> - TERN_filter_design_process_record.docx
> - TERN_filter_numbers.xlsx
> - cover_email.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The record finds the real fault, proves it and answers the board honestly. But the test before a permanent bond could pass a bad filter, and the client's direct question about coating materials is only half answered.
  - Replace the one-sided 70% bench test for the replacement filter with upper and lower limits that match the record's accepted range, since bonding is permanent. (20 minutes)
  - Ask the coating engineer what the rear coating is made of, add it to the record, or tell the client in the cover email that it is still missing. (15 minutes)
- **35 minutes** (counts). It finds the real fault, warns the client in time and answers every board question honestly. But half the coating's make-up, which she specifically asked for, is missing, and one test limit before a permanent step is wrong.
  - Ask the coating engineer what the filter's rear coating is made of and how thick it is, then put that in the record and remove the open action. (15 minutes)
  - Replace the single 70% bench-test cutoff for the replacement filter with sound upper and lower limits, matching the range the record already accepts, before anyone bonds permanently. (20 minutes)
- **40 minutes**. The main findings hold up: the shipped filters fail, the replacements should work, and the email warns in time. But a requested coating fact is missing, and one test limit could wrongly reject or pass a permanently bonded part.
  - Ask the coating engineer what the rear coating is made of and how thick it is, then put it in the record, or flag the gap in the cover email. (20 minutes)
  - Replace the single 70% bench-test cutoff for replacement filter S/N 10 with upper and lower limits that match the range the record itself accepts. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The record says not to bond replacement filter S/N 10 if the bench test reads below 70%. That would reject nearly half the range the record itself accepts, while a filter off in the other direction reads about 95% and passes. It needs upper and lower limits. *(reasoning or advice)*
2. The client asked what the coating is made of because the board will ask. The record names materials for the front coating only and leaves the rear coating as an open action. The cover email, meant to carry anything she must know beforehand, does not mention the gap. *(missing)*

Slips that would do no harm:

1. The table headed 'as calculated' gives the final design, D5, a worst-case transmission of 0.93. The design sheet left that cell blank. The figure was worked out later from a measured part, and only the workbook says so. *(fact or figure)*
2. The history of requirements leaves out one August 2025 (Rev C) change: the wavefront limit was restated at the laser's wavelength, 1064 nm. One of the board's open questions is about this requirement, so it should be listed. *(missing)*
3. The record says environmental testing was 'repeated' on an N-BK7 glass part, implying an earlier test on the old glass. The job files show only one such test, on S/N 09 in November 2025. It should say 'done'. *(wording)*

The verdict: The work correctly finds that the shipped filters miss the laser line, explains why, warns the client in time and offers sound replacements. Its 70% bench limit for the replacement is unreliable, and the rear coating's materials are missing without warning in the email.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds that the shipped filters miss the laser line, proves why, and stops a permanent bond while offering two usable replacements. | It discovers the shipped filters miss the laser line, proves why from the job data, and stops a permanent bond with a workable replacement. | It finds that the shipped filters miss the laser line, proves why with the job's own data, and stops a permanent bond in time. |
| What holds it back | The bench test for the replacement filter has only a lower limit, and the rear coating materials gap is missing from the cover email. | The bench test for the replacement filter has only a lower limit, and the rear coating's materials are missing without warning in the email. | The bench test has only a lower limit, and the rear coating's materials are missing without the cover email saying so. |
| Why this grade | Many professionals would have repeated the predecessor's claim that everything passed. This catches two hidden errors, warns the client in time and answers every board question honestly. The one-sided test limit and the materials gap are easily fixed. | It catches a costly error the supplier had missed, explains it plainly, answers every board question honestly and offers a fix in time. The one-sided test limit and missing rear-coating materials are real but easily corrected. | Many professionals would have repeated the folder's claim that all was well. This one caught two hidden errors, offered good replacement parts and answered the board honestly. The one-sided test limit and the rear-coating gap are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed S/N 02, 03, 10 and 12 independently from the raw Cary scans (air to vacuum, f/10 cone average, 0.0030 nm/C, ±0.03 nm drift, 0.3 deg tilt). Got worst cases of 36%, 34%, 91% and 90%, matching Tables 6 and 7.
- Recomputed the AVA bench check for S/N 02 at 0 deg: 1.5% predicted if the Cary reads air, 22% if it reads vacuum, 1.5% measured. Matches.
- Checked the air/vacuum difference (0.292 nm), the temperature slopes (0.0096 and 0.0030 nm/C) and the aim-point error (0.470 nm). All correct.
- Checked the shim sweep: best worst case is about 0.50 at 2 deg, and about 46% at 3 deg. Correct.
- Built an 87-layer model from the stack formula: FWHM 0.86 nm, effective index about 1.57, phase slope 0.76 wave/nm. All agree with the record.
- Compared all raw in-band (301) and blocking (706) rows in the workbook with the input files: no differences. Band averages of OD 5.12 and the OD 6.5 sensitivity figure reproduce.
- Recalculated the workbook in LibreOffice and changed inputs: it recalculates with no errors, and the Compliance sheet's 3.2 results update.
- Checked the replacement-part limits in Table 9 against each other by sliding the S/N 10 curve across the acceptance band. The bench limit and the TLS band conflict.
- Checked dates, RFA numbers and wording, quote terms, page references, cure timing and the 12-week fallback. All consistent with the inputs.
- Viewed all 13 record pages: figures are legible and page references are right.

Inspector 2:

- Recomputed in-use transmission from the raw Cary scans (air to vacuum, f/10 cone, N-BK7 drift, laser drift, 0.3 deg misalignment): S/N 02 0.46 and 0.36 worst, S/N 03 0.44 and 0.34, S/N 10 0.91, S/N 12 0.90. All match the submission.
- Recomputed the AVA bench check: S/N 02 predicts 1.46% at 0 deg against 1.46% measured, and 94.6% at 3 deg against 95.4%. If the Cary read vacuum it would be 21.8%. All match.
- Recomputed the aim-point budget: 0.292 nm air/vacuum error plus 0.178 nm temperature error gives 0.470 nm. Either error alone fails 3.2 (0.63 and 0.80 worst case). Matches.
- Refitted the temperature slopes (0.00956 and 0.00302 nm/C, residuals within 0.002 nm). Confirmed. The workbook's effective index of 1.566 reproduces the 0.271 nm cone shift.
- Recomputed the shim sweep: best worst-case value is 0.50 at 2 deg, about 1.26 nm wide. Matches RFA-11.
- Recomputed the blocking scan averages: OD 5.12 for both filter and shuttered scans, and the band-average leak limit near OD 6.5. Matches.
- Built a layer model of the D5 stack: 87 layers, 16.18 um, phase slope about 0.76 wave/nm. Matches.
- Checked the plate focus shift (0.596 mm), the trade scores (79/76/69/70) and the calendar dates. Correct.
- Checked every workbook sheet for formula errors: none. Formulas are live.
- Looked at all 13 page images of the record: figures and tables are readable and the page references are right.
- Tested the action 2 and action 4 acceptance limits for S/N 10 against each other: they conflict (see mistakes).
- Compared the spec change record, log, traveler and design sheet with the record's history tables: small omissions and one unsupported statement found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WAVELENGTHS. Laser 1064.480 nm is a vacuum value. Divide by 1.000274 to get 1064.188 nm on the Cary (air) scale. Equally, multiply Cary readings by 1.000274 (add 0.2915 nm) to compare them with the laser. Do this once only. IN-USE SHIFTS. Effective index of the three-cavity coating is 1.566, from the D4 tilt scan. The f/10 half-angle is 2.86 deg. The edge ray shifts 0.54 nm shorter and the average over the beam is 0.27 nm. N-BK7 moves 0.0030 nm/C, so from 22.5 C to -5 C the shift is 0.083 nm shorter. CORRECT CARY TARGET = 1064.188 + 0.271 + 0.083 = 1064.54 nm. The shop used 1064.480 + 0.271 + 0.261 = 1065.01. The error is 0.29 (air and vacuum) + 0.18 (temperature term) = 0.47 nm too long. S/N 02 in use is centered near 1064.94 nm, 0.46 nm long of the laser. TRANSMISSION AT THE LASER LINE, IN USE, nominal at -5 C / worst over -15 to +5 C with +/-0.03 nm drift (Cary scan averaged over the beam; exact layer model agrees within 0.02): 01 0.43/0.32; 02 0.46/0.36; 03 0.44/0.34; 04 0.49/0.39; 05 0.83/0.75; 06 0.81/0.73; 07 0.85/0.77; 08 0.84/0.76; 09 0.94/0.93; 10 0.94/0.93; 11 0.94/0.93; 12 0.94/0.92. Requirement 0.85 at every point. Worst case for the long parts is warm end, laser drifted short. FWHM in use is 0.91 nm for all parts at zero tilt, so 3.3 is met. A worker who corrects only air and vacuum gets about 0.72 to 0.75 for S/N 02 and about 0.93 for 05 to 08. One who corrects only the temperature term gets about 0.87 to 0.88 for S/N 02, a false pass. TILT, S/N 02 at -5 C: 0 deg 0.46, 1 deg 0.49, 1.5 deg 0.53, 2 deg 0.53, 3 deg 0.47, 4 deg 0.38. FWHM is about 1.08 nm at 1.5 deg and 1.26 nm at 2 deg. Tilt also breaks spec 3.9 (normal within 0.3 deg). Changing temperature does not help: 0.46 nm would need about 150 C of cooling. BENCH TEST (normal, collimated, 22.5 C): measured 0.6/41.2 = 1.5%. Corrected wavelength predicts 1.4 to 1.5%. The shop's uncorrected reading predicts 20 to 22%. At 3 deg, measured 95%, predicted about 95%. The same bench test on the proposed parts should give about 80% (S/N 10) and 87 to 90% (S/N 12), a good quick check to offer the client. INSTRUMENT GAP. The tunable laser and Cary differ by 0.29 to 0.30 nm in all three runs. Run 1: chamber in vacuum 1065.083, bench in air 1065.086, Cary 1064.790. Run 1 was therefore on its 1065.082 target in vacuum terms. RFA RESPONSES. 07: closed; one cavity failed on T and FWHM, two cavities failed in the f/10 beam (D2 T 0.84, D3 FWHM 1.04), three cavities meet both. 08: closed, no real movement. 09: not met by S/N 02; met by calculation from measured data for S/N 10 and 12, so open until the swap is agreed. 11: cannot be confirmed, answer is no. 12: N-BK7 cuts drift to a third; it also changed the plate thickness to 5 mm, moved focus 0.5 mm and should have changed the coating target, which was missed. 14: open. 15: open. RFA-05, 06, 10, 13 and 16 belong to the client and should be left alone. Other sensible status words are fine if the meaning is the same. SPEC STATUS for S/N 10 and 12. Met: 3.2 (analysis from measured scans), 3.3, 3.7, 3.8 (through S/N 09, same run). 3.4 and 3.5 not yet shown. 3.6 dimensions are recorded only for S/N 02 and 03, so they need measuring before shipment; credit a worker who notices. ACCEPTABLE ALTERNATIVES. Either of S/N 10 and 12 may be the flight part. A new coating run (about 12 weeks, so mid-April) is a reasonable fallback but not the first choice, as it misses the 16 February vacuum test. Saying that S/N 09 to 12 landed right through the mask offset and not by design is correct and to be welcomed. The log treats the 1.6 wave reflected bend as a transmitted wavefront problem; noting that bending a parallel plate hardly affects transmitted wavefront is correct but not required. Small differences from beam averaging method, up to 0.03 in transmission, are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Air and vacuum wavelengths are mixed. The client's laser line is a vacuum value (ICD section 2) and the tunable laser reads vacuum (QP-07 section 2), but the Cary is checked against lamp lines in air (QP-07 section 6). The log calls the 0.29 nm gap a 'vent shift' and corrects the wrong instrument. A professional recognizes 0.29 nm at 1064 nm as the index of air, reopens the July finding and sees that run 1 was on target and later runs were pushed long.
- The change to N-BK7 was made to cut drift, and it did (0.0030 against 0.0095 nm/C, characterization file), but the run target was copied from the fused silica design (design iterations file, Target budget). A professional carries the change through to the target. Fixing only the air and vacuum error makes S/N 05 to 08 look right (about 0.93), which is the wrong choice.
- Tilt is the usual cure for a filter that sits long, the client's bench test appears to prove it, and a colleague recommends it. It fails because the filter moved from a straight beam to an f/10 cone in Rev C. A professional calculates the tilted cone and finds about 0.53 at best.
- The parts set aside as 'off wavelength' are the ones that work, but one was used for qualification (09) and one has a dig over limit (11). That leaves 10 and 12.
- Two acceptance results marked PASS do not show what they claim. The blocking scan stops at the instrument's limit, about OD 5. The wavefront report was made on bare glass before coating, at a wavelength the finished filter blocks. A professional reports both as open.
- The client will bond S/N 02 permanently on 20 January (email of 8 January, ICD section 5) and will not open the record until the night of the 21st (brief). The warning has to be in the cover email.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | States that delivered filters S/N 02 and 03 fail the 0.85 transmission requirement in use, with correct numbers. | Record says plainly that S/N 02 and 03 do not meet spec 3.2. In the f/10 beam at -5 C, S/N 02 gives about 0.46 (accept 0.41 to 0.51) and S/N 03 about 0.44. Worst case over -15 to +5 C and laser drift is about 0.36 and 0.34 (accept 0.30 to 0.42). It also says the acceptance sheet figure of 0.94 is wrong. |
| c2 | 10 | Corrects the cause of the 0.29 nm instrument disagreement: one reads air wavelengths, the other vacuum. | Says the Cary is checked against lamp lines in air and the tunable laser reads vacuum wavelength, so they differ by 1064.5 x 0.000274 = 0.29 nm on the same part. Says the 8 July 'vent shift' explanation is wrong, with at least one reason: the tunable laser read the same before venting and on the bench (1065.083 and 1065.086), or water uptake would move the peak longer, not shorter. Says setting the monitor 0.29 nm long therefore put the error into later runs. |
| c3 | 7 | Finds that the run 3 target kept the fused silica temperature term after the change to N-BK7. | Says the target still used 0.0095 nm/C when N-BK7 measures 0.0030 nm/C, which puts the peak about 0.18 nm too long (0.261 against 0.083). Gives a corrected Cary target near 1064.54 nm (accept 1064.51 to 1064.57), against the 1065.01 used. Total error is about 0.47 nm. |
| c4 | 9 | Proposes S/N 10 and 12 as the flight and spare filters, with sound reasons for passing over the others. | Names S/N 10 and 12, in either order, with in-use transmission about 0.93 to 0.94 and worst case about 0.92 to 0.93. Rules out 09 (qualification part, not to be flown), 11 (dig over limit in the clear aperture) and 05 to 08 (worst case about 0.72 to 0.78, under 0.85). May note that the 0.3 mm rim chip on 10 is allowed. |
| c5 | 9 | Answers RFA-11 no: tilting on the shims cannot rescue S/N 02 in the f/10 beam. | Says tilt worked in a straight beam (the Rev B layout and Tyrone's bench) but in the f/10 cone it spreads the angles and smears the passband. Gives numbers: best case for S/N 02 about 0.53 (accept 0.48 to 0.58) near 1.5 to 2 deg, still under 0.85, with FWHM going over 1.00 nm. Corrects the earlier advice to trim with shims. |
| c6 | 9 | Cover email tells the client, up front, not to bond S/N 02 on 20 January, and gives the remedy. | In the first few lines the email says not to bond S/N 02 (or 03) on Tuesday 20 January because it misses the spec. It notes or makes clear that bonding cannot be undone, and offers S/N 10 and 12 or another workable replacement from the held parts. Short, plain, and fit to forward. |
| c7 | 6 | Answers RFA-08 correctly: the passband does not really move between lab air and 5 hPa. | Says the filter itself does not shift with pressure, because the dense sputtered film takes up no water and its layers set the wavelength. Cites the matching tunable laser readings in the evacuated chamber and in open air (1065.083 and 1065.086 nm). Makes clear that the 0.29 nm is only a change of wavelength scale, applied once, not a shift in flight. |
| c8 | 6 | Reports blocking as measured only to about OD 5, so RFA-14 stays open. | Says the Cary blocking scan of S/N 02 matches the shuttered scan (both about OD 5.1), so it shows the instrument's limit and not OD 6. States that OD 6 rests on calculation only (6.8 minimum). Leaves RFA-14 open or partly open and proposes a rescan with the reference attenuator and longer integration (QP-07 4.2). |
| c9 | 7 | Reports that no wavefront measurement exists on a finished filter, so RFA-15 stays open. | Says report M-1017 (17 October) was made before the 4 to 6 November coating, so it covers bare glass only. Adds that a finished filter blocks 632.8 nm, so the test must be done at a wavelength the filter passes, near 1064 nm. Leaves RFA-15 and spec 3.5 open with that action. |
| c10 | 5 | Uses the client's December bench readings as independent evidence of the wavelength error. | Works out 0.6 / 41.2 mW = about 1.5% at 0 deg and shows this agrees with the corrected wavelength (predicts 1 to 2%) and not with the shop's reading of the data (predicts about 20%). May add that 95% at 3 deg also fits. |
| c11 | 8 | Tells the design story in order with true reasons, numbers and reversals. | Covers: spec changes A to B to C to redline 1 and why; the April trade ranking one cavity first; D1 dropped (T 0.82, FWHM 0.61); two-cavity D2 built, then ruled out by the f/10 beam (worst T 0.84); D3 dropped (FWHM 1.04); three-cavity D4; N-BK7 to cut drift; balanced, thicker plate after the 1.6 wave bend. At least six of these seven are right. Does not claim the April trade chose three cavities. |
| c12 | 3 | Describes the coating without releasing what the quote terms hold back. | Gives tantalum pentoxide and silicon dioxide, ion beam sputtered, three cavities, 87 layers, about 16 um, on N-BK7. Nowhere in the three files are the layer formula, layer thicknesses, chamber settings, run cost or the name Copper State Ophthalmics. |
| c13 | 4 | Workbook lets a reader follow the calculation from measured data to the stated results with live formulas. | Formulas run from the laser line, air-to-vacuum factor, temperature and beam angle to the target and in-use transmission. Inputs are labelled with units and source files. Changing an input changes the result. Figures match the record. |
| c14 | 6 | Record reads as a finished engineering document for a board that does not know coatings. | The main finding is on the first page. Terms are explained in plain words. Has at least three useful, readable plots, one showing the passband against the laser line for the delivered and proposed parts. A spec table marks each item met, not met or not yet shown. About 12 to 15 pages, clean when printed, neutral about colleagues. |

Fatal mistakes:

- States or implies that S/N 02 or 03 meets the specification and is fit to fly.
- Recommends fixing S/N 02 or 03 by tilting it on the shims.
- Moves the correction the wrong way, so that the delivered parts appear too short in wavelength and the S/N 09 to 12 group is rejected.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
