# Write the pitch head optical design description

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 21056

> **O\*NET task:** Document photonics system or component design processes, including objectives, issues, or outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the signed-release document explaining how a gas analyzer's laser launch optics were designed, what went wrong, what was changed, and how the final design measured up. |
|:---|:---|
| Employer (invented) | Estrella Gas Analytics, Phoenix, AZ |
| To hand over | Optical design description (Word document, 8 to 15 pages) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **AP-417 weekly design meeting, Tue 17 Nov 2026, 10:00**  
> Notes: Glenda Herrera  
> Present: Wanda Adams, Sara Ramos, Billy Pena, Elizabeth Munoz, Emma Brown, you. Anthony Meyer away, on the AP-520 install.
>
> - Pilot build of 12 heads is released. Rev C only.
> - Emma takes over the launch optics in January. She has the drawings but nothing that says why they look the way they do.
> - Elizabeth will not release the package without the design description. Wanda wants it to show every LR number closed, or say plainly which one is not.
>
> **ACTION (you): write ODD-417-02 Rev A, Optical Design Description, AP-417 pitch head launch optics. Due Mon 23 Nov. Closes CDR-06.**
>
> What I expect:
>
> 1. One Word file (.docx) on Elizabeth's template, DOC-0031 Rev F. All sections filled. Ready to sign, not a draft.
> 2. Describe Rev C as the design. Rev A and Rev B belong in the development and issues sections, with what went wrong, how we know, and what we changed.
> 3. Billy's workbook is raw readings and Anthony never wrote up the Monte Carlo. Reduce both. I want values against limits for each Rev C unit tested, and plots from the data where a plot says it better.
> 4. Keep required, calculated and measured apart. Every number gets a source.
> 5. Emma should be able to change the lens supplier in 2028 from this document alone. Write it for her.
> 6. Leave the author name, signatures and issue date blank. Elizabeth fills those in.
>
> Catch head is out of scope. That is ODD-417-03.
>
> Files in the folder: LRS-417 Rev 2, Anthony's log, the Rev C prescription, the Monte Carlo file, TR-417-06, CDR minutes, layout drawing sheet 2, the template. Anthony's log is blunt and in date order. Use the facts, not the wording.
>
> Send it to doccontrol@estrellagasanalytics.com, copy me.
>
> GH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [417-2100\_sht2\_RevC\_optical\_layout.png](inputs/417-2100_sht2_RevC_optical_layout.png) · picture, 118 KB
- [417\_MC\_fixed\_vs\_comp.csv](inputs/417_MC_fixed_vs_comp.csv) · CSV table, 75 KB
- [417\_launch\_optics\_log\_AMeyer.docx](inputs/417_launch_optics_log_AMeyer.docx) · Word document, 42 KB
- [CDR-417\_minutes\_2026-11-05.docx](inputs/CDR-417_minutes_2026-11-05.docx) · Word document, 39 KB
- [DOC-0031\_ODD\_template\_RevF.docx](inputs/DOC-0031_ODD_template_RevF.docx) · Word document, 39 KB
- [LRS-417\_Rev2\_launch\_optics\_requirements.pdf](inputs/LRS-417_Rev2_launch_optics_requirements.pdf) · PDF, 45 KB
- [PHL\_RevC\_prescription.txt](inputs/PHL_RevC_prescription.txt) · text, 3 KB
- [TR-417-06\_EDU\_test\_data.xlsx](inputs/TR-417-06_EDU_test_data.xlsx) · Excel workbook, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ODD-417-02\_RevA\_AP-417\_launch\_optics.docx](output/ODD-417-02_RevA_AP-417_launch_optics.docx) · Word document, 1,010 KB

ODD-417-02\_RevA\_AP-417\_launch\_optics.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ODD-417-02_RevA_AP-417_launch_optics.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ODD-417-02_RevA_AP-417_launch_optics.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Glenda,
>
> ODD-417-02 Rev A is finished, on DOC-0031 Rev F: 15 pages plus the prescription. The author name, signatures and all dates are blank for Elizabeth. I can't send mail from here, so it has **not** gone to doccontrol@estrellagasanalytics.com. Please forward it.
>
> **Compliance**
> - **Eleven of the 13 LR numbers are met.**
> - **LR-11 (length) is not met.** The units measure 98.0 to 98.1 mm against 95 mm, covered by DW-0288.
> - **LR-13 (no customer adjustment) is not closed.** LRS-417 asks for an inspection, and I found no record of one. The lock ring sits at the rear, outside the barrel, so someone needs to check a head with its weather cover on.
> - **LR-09 (storage soak) is marked met, but the record is thin.** Billy logged the size of the boresight error before and after (0.27 and 0.31 mrad), not its direction. A change of direction would not show.
>
> **What the data reduction turned up**
> - **Monte Carlo:** 498 of 500 bench-set trials meet the divergence limits, against 165 of 500 with a fixed spacer.
> - **Ripple:** Rev C still has a faint 7 GHz ripple that Anthony's log says he could not see. It is at least 7 times below the limit.
> - **Lock ring:** tightening it can move divergence by more than the ±0.12 mrad bench limit. EDU-3 reads 6.21 mrad after locking, outside the bench limit but inside LR-02. I proposed a re-check after locking, at 5.6 to 6.4 mrad.
> - **Rev B drift:** the log blames the epoxy, but its expansion figure alone does not explain 15 µm of movement. The document says so.
>
> **Before signing**
> 1. Who owns the three new open items: the LR-13 inspection, the soak re-test and the post-lock check? They show "Not assigned".
> 2. Have any CDR actions moved since the 6 November minutes? I used those statuses. CDR-05 was due 20 November and CDR-03 is due 11 December.
>
> **For Emma:** Section 9 takes her through a lens change step by step, with limits and a worked check. She will also need drawings 417-2112-01 and 417-2114-01, because holder travel, lens outside diameter and cell seat size were not in the folder.
>
> I checked the layout in LibreOffice, not Word, so page breaks may shift slightly.
>
> The file is `output/ODD-417-02_RevA_AP-417_launch_optics.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 3 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The design description is thorough, and the figures I compared with the test data agree. But people will sign its compliance statement, and that counts one requirement as met while its own notes say the test could not show it.
  - Change the temperature requirement (LR-09) from met to not closed in the compliance table, the bold summary count and the related notes, since the storage test cannot prove it. (8 minutes)
- **10 minutes** (counts). The design description is thorough and usable, but its sign-off summary claims a storage temperature requirement is met when the test record cannot prove it. The request asked for unclosed requirements to be stated plainly.
  - Change the storage temperature requirement (LR-09) from met to not closed in the compliance table, and correct the bold summary and its note to ten requirements met. (10 minutes)
- **10 minutes**. The design, calculations and test results are sound and well explained. But the sign-off summary claims a storage test proves something it cannot, and the request demanded a plain statement of anything unproven.
  - Change the storage-temperature requirement (LR-09) from met to not closed in the compliance table, and correct the bold summary and its note to ten met, two not closed. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The compliance table and bold summary count the temperature requirement (LR-09) as met. The storage test recorded only the size of the pointing error, not its direction, so the 0.2 mrad limit is unproven. It should read not closed, with ten requirements met. *(reasoning or advice)*

Slips that would do no harm:

1. The caption to Figure 6 tells the reader that open markers show the first 22 °C reading. The plot has no open markers; the points at 22 °C are the second reading. *(layout or craft)*
2. The window strength is credited only to a "handbook", with no title, and no handbook appears in the source list. The request wanted a source for every number. The safety margin is large, so the conclusion stands. *(missing)*

The verdict: A thorough, accurate design description: the test and simulation figures hold up, and a newcomer could change the lens from it. Its main fault is declaring the storage-temperature requirement met when its own text says the test record cannot prove it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It gives the next engineer equations, a worked check and a lens acceptance table, so she can change supplier without repeating the Rev A mistake. | It reduces all the raw data correctly and gives the new engineer equations, a worked check and acceptance limits for changing the lens supplier. | It turns raw test and simulation data into sourced results against limits, and gives the successor a checkable step-by-step method for changing the lens supplier. |
| What holds it back | It counts the temperature requirement as met in the headline, although its own notes admit the storage test cannot prove the 0.2 mrad limit. | It counts the temperature requirement as met, although its own note says the storage test cannot prove the 0.2 mrad limit. | It counts the storage temperature requirement as met, though its own note admits the test record cannot prove the 0.2 mrad limit. |
| Why this grade | It reduces all the raw data, explains each failure and finds gaps others would miss. The one overstated "met" is flagged beside the table and listed as an open item, so correcting it takes minutes. | Complete, well sourced and usable by the new engineer. One requirement is wrongly marked met, but the gap is flagged, explained and listed as open beside it. Most professionals would miss that gap and analyse less. | It fills every template section, explains each failure with evidence and equips the new engineer. One requirement is wrongly marked met, but the gap is flagged beside the table and listed as open, so correction is quick. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The document is complete, accurate and usable by the next engineer. But it was asked to say plainly which requirements are not closed, and it marks one as met while its own notes admit the test cannot prove it.
  - Change the storage-soak requirement (LR-09) from "Met" to "Not closed" in the compliance table, and correct the summary to ten met, one not met, two not closed. (10 minutes)
- **10 minutes** (counts). The design record is complete, matches the test data and would serve the next engineer. But it signs off one requirement as met while admitting the test cannot show that, and the request asked for exactly this to be plain.
  - Change the storage-soak requirement from "Met" to "Not closed", and correct the count to ten met, one not met and two not closed, matching the open item. (10 minutes)
- **12 minutes**. The document is thorough, matches the test data and suits its future reader. But its sign-off table calls one requirement met while its own text says the test cannot prove it, and the request wanted unclosed items named plainly.
  - Change the storage-temperature requirement (LR-09) from "Met" to "not closed" in the compliance table, and correct the summary count to ten met, two not closed. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The storage-soak requirement (LR-09) is marked 'Met' and counted in 'eleven of thirteen'. The test logged only the size of the pointing error, not its direction, so the 0.2 mrad limit is unproven. It should be 'not closed': ten met, two not closed. *(reasoning or advice)*

Slips that would do no harm:

1. Table 12 gives the calculated as-built pointing error as '≤ 0.36', as if it were a ceiling. It is only the largest value among about 98 simulated heads near room temperature. One real unit measured 0.40, above it, and the text does not say so. *(reasoning or advice)*
2. The Figure 6 caption says open markers show the first 22 °C reading, but none can be seen. They sit at zero, hidden by the axis and the filled markers. *(layout or craft)*
3. Section 6 says the issues are in the order they were found. The fixed-spacer problem (6.6) was logged on 30 September, before issues 6.3 to 6.5, which date from 6 and 9 October. *(fact or figure)*

The verdict: A thorough, well-sourced design description: its test results match the raw data and its lens-change guide is usable. Its main fault is counting the storage-soak requirement as met when the test record cannot prove it; the other slips are minor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reduces all the raw test and simulation data into sourced unit-by-unit results, and gives Emma a lens-change procedure she can check her working against. | It turns raw readings into sourced values against limits and gives Emma a worked, checkable procedure for changing the lens supplier. | It turns raw test readings and an unwritten simulation into sourced results, then gives Emma a worked, step-by-step lens change procedure with limits. |
| What holds it back | The storage-soak requirement is marked met although the record cannot prove it, so the headline count of eleven met is one too high. | It marks the storage-soak requirement as met although its own text admits the test record cannot prove the limit was kept. | It counts the storage-soak requirement as met although the test record cannot prove it, so the headline of eleven met is overstated. |
| Why this grade | Complete, traceable and useful to the next engineer, with deeper data analysis than most would do. One requirement's status is too generous, but the document and message both explain the gap, so fixing it is quick. | Complete, carefully sourced and usable by a newcomer, with deeper data analysis than most would do. One requirement is wrongly labelled met, but the doubt is stated openly in the table, text, open items and message. | Complete, traceable and usable by a newcomer, with deeper data analysis than most would do. The one wrong status is openly caveated in the table, text, open items and message, so it is quickly corrected before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the knife-edge data with a straight line weighted by 1/diameter: 10.10, 6.05, 5.95, 6.16 and 5.88 mrad. All match.
- Recomputed the thermal boresight vectors and changes: EDU-1B 1.22 and 1.31 mrad, Rev C worst change 0.25 mrad, worst total 0.65 mrad. All match.
- Recomputed throughput, exit power, collection and signal loss for EDU-2, EDU-3 and EDU-4. All match Table 12.
- Fitted the ripple traces: 16.34 GHz on Rev A, 6.96 to 6.97 GHz on Rev B, residual 0.25 to 0.64e-4 on Rev C, peak to peak 1.7 to 2.4e-4. All match.
- Reduced the Monte Carlo file: 165 of 500 and 498 of 500 meet LR-02, 29 and 498 meet all four limits. Percentiles, extremes and worst loss match.
- Ran equations (1) to (3): f 11.289, B 8.106 and g 7.752 mm. They reproduce every Monte Carlo divergence to within 0.01 mrad, as claimed.
- Checked window deflection, both ghosts, clear aperture ratios, window stress, AR throughput, the 5.05 to 8.77 mrad LR-04 range and the Table 15 limits. All hold.
- Checked the parts cost sum: \$287.00, with \$23.00 margin. Correct.
- Compared Appendix A with the prescription file: text identical.
- Compared CDR actions, owners, due dates, DW-0288 and the LRS limits with the source files. All match.
- Checked the template: all sections kept in order, bracketed text removed, author, signatures and dates blank, 15 pages plus the prescription as the message says.
- Viewed the figures, the original page images that cover the key tables, and a fresh render of the rest. Found one caption that does not match its plot.

Inspector 2:

- Divergence refit from the knife-edge data: EDU-1 10.10, EDU-1B 6.05, EDU-2/3/4 5.95/6.16/5.88 mrad. All match the document.
- Boresight vectors, thermal changes and totals recomputed for every unit. As built 0.21/0.40/0.28, largest change 0.21/0.25/0.21, largest total 0.33/0.65/0.44 mrad. All match.
- Collection, signal loss, throughput and exit power recomputed from raw readings. All match Table 12.
- Ripple peak to peak and fitted periods recomputed. 9.5e-3 and 1.44e-3 for Rev A and B, 1.7 to 2.4e-4 for Rev C, with a 7 GHz residual of 0.25 to 0.64e-4. All match.
- Monte Carlo reduced independently. 165/500 and 498/500 pass LR-02; means, sds, percentiles, extremes and the all-limits counts match Table 11.
- Equations (1) to (3) checked against all 1,000 trials: largest error 0.009 mrad, within the 0.01 claimed. The worked lens example (f, B, g) is right.
- Offset-Gaussian collection integral rerun. The 5.05 to 8.77 mrad LR-04 range, 0.208 collected and 46.8% loss are confirmed.
- Window deflection, both ghosts, clear-aperture ratios, window stress, dispersion and replacement-lens limits checked by hand. All hold.
- Parts cost sums to \$287.00. Part numbers, dates, CDR actions, owners, due dates and DW-0288 match the sources.
- Appendix A compared line by line with the prescription file: no text differences.
- All template sections are present and in order, instructions removed, author, signatures and dates blank. Renders to 16 pages, as the message says.
- All figures viewed against the data. Only the Figure 6 caption has a fault.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Compliance (LR-01 to LR-13): Rev C meets every requirement except LR-11 length, 98.0 to 98.1 mm measured against 95 mm, accepted under deviation DW-0288 for all AP-417 units. Parts cost is \$287.00 against \$310 (sum of the 4-Nov log table).
   - The work **differs, and the work is right**: LRS-417 verifies LR-13 by inspection and no inspection is on file, so 'not closed' is right. LR-11 and cost agree.
2. Divergence, from fits to the knife-edge data at 22 C (limit 6.0 +/- 0.6 mrad full angle): EDU-2 about 5.9, EDU-3 about 6.15, EDU-4 about 5.9 mrad. Over -20 to +60 C the Rev C range is 5.72 (EDU-4, 60 C) to 6.35 mrad (EDU-3, -20 C). Superseded units: EDU-1 (Rev A) about 10.1, EDU-1B (Rev B) about 6.05 mrad.
   - The work **agrees**
3. Boresight from X and Y components, Thermal sheet: as built at 22 C EDU-2 0.21, EDU-3 0.40, EDU-4 0.28 mrad (limit 0.5). Largest vector change from 22 C 0.21, 0.25, 0.21 mrad (limit 0.5). Worst total 0.65 mrad, EDU-3 at 60 C (limit 1.0). EDU-1B with the epoxied lens moved 1.31 mrad at 60 C, about 15 um of lens motion at 0.0886 mrad/um.
   - The work **agrees**
4. Transmission ripple, peak to peak over 40 GHz (limit 5.0e-4): EDU-1 9.5e-3, EDU-1B 1.4e-3, EDU-2 2.1e-4, EDU-3 2.4e-4, EDU-4 1.7e-4. The 16.3 GHz period is the parallel 6.35 mm window (c/2nL, n 1.4446), removed by the 30 arcmin wedge. The 7.0 GHz period is the 21.5 mm lens-to-window gap, removed by the 6 degree seat tilt.
   - The work **agrees**
5. Monte Carlo, 500 trials each: fixed spacer has 33.0% of trials inside 5.4 to 6.6 mrad (mean 5.97, sd 1.12) and 15.8% at or under 1.0 mrad boresight. Bench-set has 99.6% inside the divergence band (mean 6.01, sd 0.20, range 5.46 to 6.66), boresight 95th percentile 0.37 and maximum 0.80 mrad, and collected fraction never below 0.1945 (limit 0.15).
   - The work **agrees**
6. Collected fraction at 8 m: calculated 0.393 aligned and 0.208 at 2 mrad, a 47% loss. Measured aligned, 2 mrad mean and loss: EDU-2 0.403, 0.209, 48%; EDU-3 0.374, 0.203, 46%; EDU-4 0.407, 0.210, 48%. Limits are at least 0.15 and at most 55% loss.
   - The work **agrees**
7. Throughput averages 93.3% (EDU-2), 92.9% (EDU-3), 93.7% (EDU-4) against 90%. Highest exit power at maximum drive is 8.43 mW (EDU-2), under the 9.0 mW requirement and the 10 mW Class 1 limit.
   - The work **agrees**
8. Root cause of the Rev A divergence error: the spacer was set from the 633 nm catalogue focal length (11.00 mm) instead of 11.289 mm at 1512.2 nm, so the fibre sat 0.60 mm inside focus instead of 0.355 mm. Correct gap is 7.752 mm, not 7.50 mm. Open items to carry: window ammonia and humidity exposure (B. Pena, 22 Jan 2027), lock ring cycling (M. Cox, 11 Dec 2026), checklist update (G. Herrera, 20 Nov 2026), detector overload at 2 m moved to ODD-417-03 (W. Adams, 15 Jan 2027).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
