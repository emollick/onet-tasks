# Report the drone control target trial

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveyors](../README.md) › everyday assignment for O\*NET task 3546

> **O\*NET task:** Conduct research in surveying and mapping methods, using knowledge of photogrammetric map compilation and electronic data processing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare six ground control layouts over two drone flights of a railway corridor and write up the fewest targets that still meet the company's accuracy limits. |
|:---|:---|
| Employer (invented) | Mountain & Gulf Railway Company, Surveying and Mapping, Raton, NM |
| To hand over | Survey Methods Note (Word) and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **24 minutes**, so 97.8% of a person's time is saved (three judges: 16 minutes, 24 minutes, 27 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#raton-survey**, Tuesday, June 9, 2026
>
> **Michelle Guerrero** 9:12 AM  
> Morning Grace! The Raton Pass drone trial is finally all processed, so it's yours if you have room this week. What I need is the methods note. How few control targets can we set on a corridor flight and still meet Section 9? Right now it's 14 and I'm forever begging for lookouts
>
> **Zachary Esposito** 9:15 AM  
> my knees vote zero
>
> **Michelle Guerrero** 9:16 AM  
> ha, zero is one of the ones Mei ran! Two flights, six layouts each, from none up to the full 14. Same images every time, just different targets held
>
> **Mei Robinson** 9:21 AM  
> It's all in the folder. The run exports are estimated coordinates straight out of the software, so you'll need to difference them against Theresa's control file. Have a look at the focal lengths in my processing log too, the no-target runs came out odd and I'd love to know if that explains the heights
>
> **Zachary Esposito** 9:24 AM  
> leave CK-17 out of flight 2, elk got it. it's in my field log, with how long every target took
>
> **Michelle Guerrero** 9:30 AM  
> Oh, and Martha Sims in drainage wants to cut cross-sections from the surface. People keep telling her more targets would fix the scrub oak. Would they? Please put an answer in for her
>
> **Michelle Guerrero** 9:34 AM  
> So, two things: the note in Word on our template, with charts and a map of the layouts, and an Excel workbook behind it with the differences and stats, so anyone can follow a number back. Say which layout you'd go with and what it saves in field hours. We have nine of these to fly August to October, all about this length. Betty Wang has it on the Standards Committee agenda for the 18th, so end of Tuesday the 16th would be lovely. Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ESM\_Section\_9\_Aerial\_Mapping.pdf](inputs/ESM_Section_9_Aerial_Mapping.pdf) · PDF, 5 KB
- [RP26\_control\_and\_checks.csv](inputs/RP26_control_and_checks.csv) · CSV table, 9 KB
- [RP26\_corridor\_and\_targets.dxf](inputs/RP26_corridor_and_targets.dxf) · CAD drawing (DXF), 167 KB
- [RP26\_field\_log.xlsx](inputs/RP26_field_log.xlsx) · Excel workbook, 8 KB
- [RP26\_processing\_log.xlsx](inputs/RP26_processing_log.xlsx) · Excel workbook, 10 KB
- [RP26\_run\_surface\_at\_shots.csv](inputs/RP26_run_surface_at_shots.csv) · CSV table, 8 KB
- [RP26\_run\_targets.csv](inputs/RP26_run_targets.csv) · CSV table, 31 KB
- [Survey\_Methods\_Note\_template.docx](inputs/Survey_Methods_Note_template.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SMN-26-03\_RatonPass\_Control\_Trial.xlsx](output/SMN-26-03_RatonPass_Control_Trial.xlsx) · Excel workbook, 183 KB
- [SMN-26-03\_Survey\_Methods\_Note.docx](output/SMN-26-03_Survey_Methods_Note.docx) · Word document, 573 KB

SMN-26-03\_Survey\_Methods\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SMN-26-03_Survey_Methods_Note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SMN-26-03_Survey_Methods_Note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle, the methods note (7 pages, on the template) and the workbook behind it are ready for Betty's agenda.
>
> **How few targets:** Go with four, one at each end and two spaced between (Mei's Layout D). It is the fewest of the layouts tried that meets every Section 9 limit on both flights. Seven and 14 also pass.
>
> | Control targets | Flight 1 | Flight 2 | Why it fails |
> |---|---|---|---|
> | 0 | Fail | Fail | Whole surface 0.19 ft low, then 0.12 ft high |
> | 1 | Fail | Fail | Surface tilts end to end |
> | 2 | Pass | Fail | Middle about 0.2 ft low on Flight 2 |
> | **4** | **Pass** | **Pass** | |
>
> **What it saves:** About 21 person-hours and 8 clock hours per flight at the control targets, or about 186 person-hours over the nine flights.
>
> **Lookouts:** You will still need one. All four targets in that layout are inside 25 ft, so lookout time drops from 7.8 to 3.2 hours a flight, not to zero. Moving the panels to the access road edge would end it, but the trial didn't test that.
>
> **For Martha:** No, more targets won't fix the scrub oak. The error there is 0.70 to 0.74 ft with either four or 14 targets, against her 0.30 ft limit. She can cut sections on open ground and grass, but needs rod shots in the oak. August to October leaf will probably be no better.
>
> **For Mei:** Yes, the focal length explains the no-target heights, to within about 0.01 ft. It doesn't explain the one-target tilt.
>
> **Before it goes to Betty:**
> - **Name:** I didn't have Grace's surname. It is highlighted in the "Prepared by" box.
> - **Three targets:** Nobody ran three, and the committee may ask. Mei could process it from the same images with no field work. It would save at most about 3 more person-hours a flight.
> - **Proposed 9.3 wording:** I kept it to what was tested: flights up to 2.5 miles with the same camera and settings, and no gap over 4,850 ft. Please check that the nine flights fit. Until the committee adopts it, they stay at 14.
> - **CK-17:** I left it out of Flight 2 only. Putting it back changes no pass or fail.
>
> Files are in output/:
> - SMN-26-03_Survey_Methods_Note.docx
> - SMN-26-03_RatonPass_Control_Trial.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 24 minutes | 2 | 3 |
| Without it | 13 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The answer, figures, charts, time savings and drainage advice are sound and traceable. Only the wording proposed for the permanent manual needs tightening, and a highlighted blank must be filled before the committee sees it.
  - In the proposed manual rule, point to the processing log for the full software settings, or add the missing ones to Table 1. (5 minutes)
  - Match the rule's flight length and gap limits to what was flown, or correct the sentence claiming the rule stays within what was tested. (5 minutes)
  - Replace the highlighted surname placeholder on the first page with Grace's actual surname. (1 minute)
- **13 minutes** (counts). The main results match the source data when recalculated, and the four-target recommendation, hours saved and scrub oak answer hold up. Only a few wording fixes are needed before the committee considers it as manual text.
  - Add the missing processing settings to Table 1, or point the proposed rule to the processing log, because the rule limits four targets to flights using those settings. (8 minutes)
  - Correct the opening answer on focal length: it does explain the mid-corridor sag, as the note's own next paragraph shows; only the tilt is unexplained. (4 minutes)
  - Fill in Grace's surname where the highlighted blank sits on the front page before it goes to the committee. (1 minute)
- **14 minutes**. The four-target answer, accuracy figures, time savings and drainage advice are sound and traceable. Only a few wordings need fixing before committee: the rule it would adopt, one self-contradicting answer and a blank name.
  - Correct the proposed manual rule: cite the processing log for the full settings, and make the length and gap limits match what was actually flown. (10 minutes)
  - Change the opening answer on focal length to say it explains the mid-corridor sag as well as the shift, but not the tilt. (3 minutes)
  - Fill in the author's surname, still a highlighted blank on the front page. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The proposed manual rule limits four targets to flights processed with "the settings in Table 1", but that table omits most of them, including image alignment, point cloud quality and ground filtering. They should be listed, or the rule should cite the processing log. *(missing)*
2. The note says its proposed rule "stays within what was tested", but it allows flights of 2.5 miles (13,200 ft) when only 12,740 ft was flown. Its 4,850 ft gap limit also rules out the recommended layout as tested, which had a 4,868 ft gap. *(reasoning or advice)*
3. Asked whether focal length explains the height errors, the note opens with "no" for the mid-corridor sag, then explains that sag by a focal length solved too long. The answer should be yes for the shift and the sag, no only for the tilt. *(reasoning or advice)*

Slips that would do no harm:

1. The note says the Flight 2 images put the elk-dragged panel, CK-17, 0.28 to 0.34 ft from its surveyed position. The largest offset is 0.335 ft before rounding (0.3348), so the upper figure should read 0.33. *(fact or figure)*

The verdict: The note correctly shows four targets is the fewest tested that passes, with sound accuracy figures, time savings and scrub oak advice. The proposed manual wording needs fixing before adoption: it cites incomplete settings and goes slightly beyond the length tested.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every accuracy figure for all twelve runs is right, leading to a clear four-target answer with honest field savings and a traceable workbook. | It gives a clear, correct answer of four targets, proven flight by flight against every limit and traceable through a live workbook. | Every pass or fail figure recomputes correctly from the raw exports, and the four-target answer, hours saved and scrub oak advice are plain and usable. |
| What holds it back | The proposed manual wording needs tightening: its gap limit excludes the tested layout, and it cites a settings table that omits key processing settings. | The proposed manual wording is loose: its length and gap limits do not match what was flown, and it cites an incomplete settings table. | The proposed manual wording is loose: it cites an incomplete settings table and sets length and gap limits that do not match what was flown. |
| Why this grade | I recomputed the main results and they all match. It answers the manager, the processor and drainage clearly, and warns that lookouts are still needed. The faults are in rule wording, fixable in minutes before committee. | The main answer, hours saved and drainage advice are right, well explained and checkable. The rule wording and one opening line on focal length need small edits before committee, but most professionals would deliver less. | The main answer, statistics, savings and drainage advice are right and traceable in a live workbook. The rule wording and one focal-length sentence need small edits before committee, but neither changes the recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The main answer, four targets, is sound and backed by traceable figures, savings and charts. But the proposed rule relies on an incomplete settings table, one explanation contradicts itself, and the author's name is unfinished.
  - Add the missing image-alignment and ground-surface settings, coordinate system and height datum to Table 1, because the proposed rule makes crews follow that table. (10 minutes)
  - Correct the focal length answer: it does explain the average size of the two-target sag, and only the one-target tilt remains unexplained. (5 minutes)
  - Fill in Grace's surname in the highlighted "Prepared by" box. (1 minute)
- **24 minutes** (counts). The answer of four targets is sound: I recalculated the accuracy results and they match. But the rule the committee would adopt excludes the very layout tested and relies on an incomplete settings table, so it needs short corrections.
  - Add the missing image-alignment, camera and ground-surface settings to Table 1, and name the coordinate system and height datum, because the proposed rule depends on that table. (10 minutes)
  - Correct the proposed rule's spacing and length limits so the tested four-target layout passes, and say plainly that 2.5 miles slightly exceeds the 2.4 miles flown. (8 minutes)
  - Reword the focal length answer so it no longer denies, then gives, the same explanation for the mid-corridor sag with two targets. (5 minutes)
  - Fill in Grace's surname in the highlighted box on the first page. (1 minute)
- **27 minutes**. The results recalculate correctly and the four-target recommendation holds. But the committee would be adopting rule wording that relies on an incomplete settings table and narrowly excludes the layout tested, so short text fixes come first.
  - Add the missing image-alignment and ground-surface settings, coordinate system and height datum to Table 1, because the proposed rule depends on that table. (10 minutes)
  - Correct the proposed rule's limits so the recommended layout passes its own spacing limit, and describe 2.5 miles as slightly beyond the 2.4 miles tested. (10 minutes)
  - Rewrite the focal length answer so it no longer denies, then gives, the same explanation for the two-target sag. (6 minutes)
  - Fill in Grace's surname in the highlighted box on the first page. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The proposed rule allows four targets only with "the settings in Table 1", but that table omits the image-alignment and ground-surface settings. The note also never names the coordinate system or height datum. Another surveyor could not repeat the work or check compliance from it. *(missing)*
2. The note says the camera's focal length does not explain the mid-corridor sag with two targets, then explains the sag by exactly that. The focal length error does account for its average size, 0.10 ft; only the one-target tilt is unexplained. *(reasoning or advice)*

Slips that would do no harm:

1. The proposed rule asks for evenly spaced targets with no gap over 4,850 ft. The four-target layout that was tested and recommended has gaps of 3,862, 4,868 and 3,880 ft, so it would narrowly fail its own rule. *(reasoning or advice)*
2. The note and message say the 2.5-mile limit stays within what was tested. The corridor flown was 12,740 ft, about 2.4 miles, so the limit reaches some 460 ft further and should be called a small extension. *(fact or figure)*
3. The note says the second flight placed the elk-dragged check panel 0.28 to 0.34 ft from its surveyed position. The largest figure is 0.335 ft (0.3348), which rounds to 0.33. *(fact or figure)*

The verdict: The four-target recommendation, accuracy results, time savings and scrub oak answer are all correct and traceable in the workbook. The proposed manual wording needs tightening before adoption: it relies on an incomplete settings table, and the focal length explanation contradicts itself.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every accuracy figure for all 12 runs recomputes correctly, and it gives a clear four-target answer, the hours saved and a firm reply for drainage. | It gives a correct, traceable answer of four targets, judged flight by flight, with hours saved, lookout needs and Martha's scrub oak question all settled. | It gives a correct, well-evidenced answer of four targets, with every run shown against its limit and traceable through a live workbook. |
| What holds it back | The proposed rule leans on a settings table that omits alignment, surface settings and datum, and its gap limit narrowly excludes the layout tested. | The proposed rule leans on a settings table that omits alignment and ground-surface settings, and the note never names the coordinate system or height datum. | The proposed rule relies on an incomplete settings table, omits the coordinate system and height datum, and narrowly excludes the layout actually tested. |
| Why this grade | The answer, statistics and time savings are right and traceable through live formulas. It also flags lookouts, the untested three-target case and leaf cover. The rule wording needs small fixes before adoption, but most professionals would deliver less. | The main answer, error figures and time savings are right and easy to trace. The missing datum and settings, and a muddled focal-length sentence, need short fixes before committee but do not change the recommendation. | The main answer, time savings and drainage advice are right, clear and checkable. The rule wording, missing datum and muddled focal-length remark need short edits before committee, but none changes the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed check-target RMSEH, RMSEV and mean elevation error for all 12 runs from the CSVs, with survey error added in quadrature and CK-17 out of Flight 2: every Table 2 value and every pass or fail matches
- Recomputed surface RMSEV for open ground, grass and scrub oak for all 12 runs, plus the oak mean, spread and maximum: all match
- Reran Flight 2 with CK-17 put back: no pass or fail changes, as claimed; the panel's horizontal displacement is 0.278 to 0.335 ft
- Rebuilt field time from the field log: Layout F 11.2 clock / 30.2 person / 7.8 lookout hours, Layout D 3.2 / 9.5 / 3.2; savings of 20.7 per flight and 186 over nine flights match
- Recomputed the focal-length prediction for each run against Layout F: agrees with the measured mean to within 0.01 ft, as stated
- Compared workbook raw data with the three input CSVs (552 target rows, 75 ground-shot rows, 121 survey points): no differences
- Recalculated the workbook in LibreOffice: no changed values and no error cells; the Results sheet is all live formulas
- Checked layout membership, gaps and centerline length against the processing log, run roles and DXF: correct (12,740 ft; Layout D gaps 3,862 / 4,868 / 3,880 ft)
- Viewed all seven note pages and the layout map: charts match the table, labels are readable, template sections are all present
- Checked the proposed Section 9.3 wording against what was flown and processed: small mismatches, listed below

Inspector 2:

- Recomputed RMSE\_H, RMSE\_V, mean error and open-ground, grass and oak RMSE\_V for all 12 runs from the CSVs: every Table 2 figure matches, and so does every pass/fail (D, E and F qualify; C fails on Flight 2)
- Compared all 552 target rows, 75 surface rows and 121 survey points in the workbook with the inputs: no differences; formulas trace correctly and there are no error cells
- CK-17 with and without on both flights: 0.28 to 0.34 ft displacement confirmed, and no pass/fail changes
- Field time from the log: F 11.2 clock / 30.2 person-hours, D 3.2 / 9.5, saving 20.7 a flight and 186 over nine; lookout 7.8 to 3.2 hours; all correct
- Focal length: shift = -260 x df/f gives -0.189, +0.122 and -0.099 ft for F1-A, F2-A and F2-C, matching the measured means; the wording about the sag was checked against this
- Target gaps and DXF centerline length: 12,740 ft (2.41 mi), longest gap in D 4,868 ft; compared with the proposed 2.5 mile / 4,850 ft rule
- Scrub oak: Layout D mean +0.57 / +0.65 ft, SD about 0.4, maximum 1.32 ft; the answer to Martha Sims is supported
- Looked at all note pages and figures: layouts map, charts and labels are readable and agree with the data
- Checked the note against the template prompts and the processing log settings: surface-building settings and datum are missing from the note

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fewest targets that qualify: 4 (Layout D: GT-01, GT-05, GT-10, GT-14). It meets every target and open-ground limit on both flights taken separately, as Section 9.6 requires. E (7) and F (14) also pass; A (0), B (1) and C (2) do not. Gaps between targets in D are 3,862, 4,868 and 3,880 ft. Choosing E for extra margin is a defensible judgment if D is still shown as the fewest that pass.
   - The work **agrees**
2. RMSE\_V at check targets CK-01 to CK-32, including 0.020 ft check survey (limit 0.10 ft). Flight 1: A 0.195, B 0.109, C 0.057, D 0.050, E 0.048, F 0.043. Flight 2, without CK-17 (n = 31): A 0.130, B 0.138, C 0.127, D 0.057, E 0.048, F 0.047. Going from 4 to 14 targets gains only about 0.01 ft.
   - The work **agrees**
3. Mean elevation error (limit 0.05 ft either way). Flight 1: A -0.190, B +0.011, C -0.030, D -0.008, E -0.005, F 0.000. Flight 2: A +0.117, B -0.017, C -0.100, D -0.013, E -0.008, F -0.002. C passes on Flight 1 and fails both elevation limits on Flight 2, with a sag in mid-corridor. B tilts along the corridor.
   - The work **agrees**
4. RMSE\_H, including 0.030 ft check survey (limit 0.15 ft), passes in every run: about 0.075 to 0.077 ft with no targets and 0.054 to 0.055 ft with 14. Horizontal accuracy does not decide the layout.
   - The work **agrees**
5. Focal length explains the no-target height errors. Elevation shift is about -H x (change in f) / f with H = 260 ft. F1-A f is 5.80 px longer than F1-F, predicting -0.189 ft against -0.190 observed. F2-A f is 3.73 px shorter than F2-F, predicting +0.122 ft against +0.117 to +0.118 observed. The sign changes between flights, so no fixed correction would work.
   - The work **agrees**
6. Open-ground surface RMSE\_V (RD and BE together, 40 shots, including 0.040 ft survey, limit 0.15 ft). Flight 1: A 0.208, B 0.146, C 0.087, D 0.088, E 0.085, F 0.084. Flight 2: A 0.163, B 0.144, C 0.119, D 0.081, E 0.077, F 0.078. Only A fails.
   - The work **agrees**
7. More targets would not fix the scrub oak. Its RMSE\_V is 0.702 (D) and 0.702 (F) on Flight 1, and 0.737 (D) and 0.740 (F) on Flight 2, with the surface 0.56 to 0.65 ft high. This is over the 0.30 ft drainage limit with any layout. Grass is about 0.18 to 0.19 ft with D, E or F and passes. Oak sections need ground shots or another method such as lidar.
   - The work **agrees**
8. Field time at control targets per flight, two-person crew plus lookout where marked: F 30.2 person-hours, D 9.5, saving 20.7 per flight and about 186 over nine flights. Crew clock time falls from 11.2 to 3.2 hours. Lookout time falls from 7.8 to 3.2 hours, saving 4.65 per flight and about 42 over nine. All four D targets still need a lookout where they were set. The 2.6 hours of setup and driving and the five check targets do not change. With E: 15.4 person-hours, saving 14.8 per flight.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
