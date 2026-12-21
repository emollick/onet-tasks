# Review trial CT quality and rewrite the checks

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › demanding assignment for O\*NET task 17249

> **O\*NET task:** Develop or monitor procedures to ensure adequate quality control of images.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A core lab radiologist decides what 162 lung-trial CT scans can be used for, rewrites the quality-control procedure, and answers the sponsor's questions about failures. |
|:---|:---|
| Employer (invented) | Nokomis Imaging Core, LLC, Minneapolis, MN |
| To hand over | Excel scan review with action sheet, Word procedure of up to 5 pages, Word memo of up to 2 pages |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: 20 minutes, 25 minutes, 33 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BREVA-2 imaging QC meeting, Tuesday 12 May 2026**  
> Nokomis Imaging Core, Minneapolis, front conference room  
> Present: Homer Alvarez, Heather Richards, Raul Spencer, Jeanette Hudson (notes)
>
> **Where we are**
>
> - 162 CTs in from 8 sites. 156 checked, 41 failed, 6 not started. The sponsor wants to know why so many have failed.
> - Homer and Heather are working from Section 6 of the imaging manual, which hasn't changed since last June.
> - Eight repeat CT requests are open with sites. Some are booked for next week.
>
> **Action item: core lab radiologist**
>
> Go through the whole CT set and the way we check it, and send me the following by end of day Thursday 14 May. Date everything 14 May and work out any deadlines from that day.
>
> 1. **Scan review (Excel).** One row for each of the 162 scans: your decision on what it can and can't be used for, the reason, and what happens next, if anything. Add a separate sheet of the actions in the order they need doing, with who does each one and the last date it can be done. Include a decision on each of the eight open repeat requests. Raul will update the tracker from this and Homer will be on the phone to sites from it on Friday morning.
>
> 2. **Replacement Sections 6 and 7 of the imaging manual (Word, 5 pages at most).** This will be version 3.0. Homer and Heather will start using it on Monday 18 May, so write it so they can follow it without coming to ask you. There are only two of them.
>
> 3. **Memo to Keoni Lucas at Tamarack Pulmonary (Word, 2 pages at most).** Answer his email of 11 May. He isn't an imaging person and he will forward it.
>
> The images stay on the server. Raul has pulled the scan headers and the segmentation output for every scan, and those are in the folder with the tracker, the manual, the protocol pages we were given and the recent emails from sites.
>
> Jeanette Hudson  
> Operations, Nokomis Imaging Core

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BREVA-2\_Imaging\_Manual\_v2.1.docx](inputs/BREVA-2_Imaging_Manual_v2.1.docx) · Word document, 39 KB
- [BREVA-2\_QC\_tracker\_2026-05-11.xlsx](inputs/BREVA-2_QC_tracker_2026-05-11.xlsx) · Excel workbook, 28 KB
- [BREVA-2\_protocol\_extract\_Amd3.pdf](inputs/BREVA-2_protocol_extract_Amd3.pdf) · PDF, 5 KB
- [dicom\_header\_extract\_2026-05-11.csv](inputs/dicom_header_extract_2026-05-11.csv) · CSV table, 69 KB
- [email\_2026-02-05\_site06\_tube.eml](inputs/email_2026-02-05_site06_tube.eml) · email, 1 KB
- [email\_2026-05-04\_site03\_protocol.eml](inputs/email_2026-05-04_site03_protocol.eml) · email, 1 KB
- [email\_2026-05-07\_site05\_subjects.eml](inputs/email_2026-05-07_site05_subjects.eml) · email, 1 KB
- [email\_2026-05-11\_site07\_repeats.eml](inputs/email_2026-05-11_site07_repeats.eml) · email, 1 KB
- [email\_2026-05-11\_sponsor.eml](inputs/email_2026-05-11_sponsor.eml) · email, 1 KB
- [lobar\_segmentation\_output\_2026-05-11.csv](inputs/lobar_segmentation_output_2026-05-11.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BREVA-2\_Imaging\_Manual\_v3.0\_Sections\_6-7.docx](output/BREVA-2_Imaging_Manual_v3.0_Sections_6-7.docx) · Word document, 44 KB
- [BREVA-2\_scan\_review\_2026-05-14.xlsx](output/BREVA-2_scan_review_2026-05-14.xlsx) · Excel workbook, 53 KB
- [Memo\_Keoni\_Lucas\_2026-05-14.docx](output/Memo_Keoni_Lucas_2026-05-14.docx) · Word document, 39 KB

BREVA-2\_Imaging\_Manual\_v3.0\_Sections\_6-7.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BREVA-2_Imaging_Manual_v3.0_Sections_6-7.docx, page 1" width="300"></a>

Memo\_Keoni\_Lucas\_2026-05-14.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Keoni_Lucas_2026-05-14.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jeanette,
>
> I've finished the scan review (Excel), the replacement Sections 6 and 7 (4 pages) and the memo to Keoni (2 pages). The manual and memo need the radiologist's signature, and so do three repeat CT requests before Homer starts calling on Friday.
>
> **Why so many failed:** mostly because of our own rule. It failed any scan where total lung volume changed by more than 10%, but the valves are meant to shrink a lobe. Of the 41 failed scans, 32 can be used for lobe volume. Three baselines we had passed were shallow breaths, so they can't be used for either CT endpoint.
>
> | 6-month pairs, of 40 received | Lobe volume | Density |
> |---|---|---|
> | Usable now | 31 | 21 |
> | Can still be rescued | 3 | 5 |
> | Lost | 6 | 14 |
>
> For volume, the loss is 15.0% if all three rescues work, which is exactly Keoni's limit. If none work, it is 22.5%.
>
> **Friday's urgent calls**
> - **Sites 05 and 02 first:** their raw data for 05-007 (baseline) and 02-006 (6 months) are deleted after Friday.
> - **05-007:** Day 0 on 21 May must wait for our report. The subject may not meet the emphysema limit.
> - **Repeat CTs:** cancel seven of the eight open requests, including the visits booked for 18 and 19 May. Keep 04-006, to be scanned by 22 May.
> - **New repeats:** 08-003 by 22 May, and the 08-006 baseline before its Day 0 on 28 May.
>
> **For you to handle**
> - **Deviations to report to the sponsor:** 02-003 was below the emphysema limit (22.1%, not 33.1%), and 02-009 can't be confirmed. Both have had Day 0. Action 14 lists the others.
> - **Responder rate:** the memo declines to give it, because protocol 12.6 doesn't allow it. Please don't send Keoni the workbook, which has results by subject.
> - **Site 06:** its scanner has misread lung density since the February tube change. Volume is not affected.
> - **Manual Sections 2 and 5:** these also need changing, because sites can still delete raw data before we see a scan.
>
> **What I assumed**
> - I worked from the headers and segmentation output, not the images. "Usable for valve position" means nothing in the data rules it out; it is not a valve reading.
> - The new limits (opposite lung within 10% of baseline, baseline at least 80% of plethysmography lung capacity, phantom within 5 HU for foam, air and acrylic) are my judgment. They separate these 162 scans clearly.
> - I accepted volume from site 05's second, unqualified scanner, and put density on hold until it has a phantom scan.
>
> Files are in /work/output:
> - BREVA-2_scan_review_2026-05-14.xlsx
> - BREVA-2_Imaging_Manual_v3.0_Sections_6-7.docx
> - Memo_Keoni_Lucas_2026-05-14.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The scan decisions, pair counts and memo are sound and can be used. The manual needs two short corrections because two analysts must follow it without asking, and one Friday call lacks a deadline that could cost a subject's result.
  - Fix the manual so that a first CT reading below the emphysema limit on a miscalibrated scanner can be repeated once that scanner passes its test; two sections now conflict. (10 minutes)
  - Tell Homer, in the workbook, to get site 01's answer on subject 01-006 on Friday, because the window for a fallback repeat CT closes on Sunday 17 May. (5 minutes)
  - Put the X-ray tube voltage check (120 kVp) back into the manual's first-check table, saying what to do if a scan fails it. (5 minutes)
- **25 minutes** (counts). The scan decisions, counts and memo are sound and usable. But one rescue deadline is missing from Friday's call list, and the manual has a dead end and a dropped check that two unsupervised analysts would follow.
  - Tell Homer, in the workbook, that subject 01-006's repeat-scan window closes Sunday 17 May, so site 01 must confirm on Friday whether the images can be rebuilt. (8 minutes)
  - Fix the manual's conflicting rules so a first scan below the emphysema limit on a miscalibrated scanner can be repeated once that scanner passes its test. (12 minutes)
  - Put the check that every scan used the required X-ray tube voltage (120 kVp) back into the manual's first-check table. (5 minutes)
- **33 minutes**. The scan decisions, counts and memo are sound and can be used. One urgent phone call lacks its real deadline, and the new manual has one dead end and one missing safety check that staff would follow unaided.
  - In Friday's call to site 01 about subject 01-006, ask for a same-day answer on rebuilding the images, and note that any repeat scan must happen by Sunday 17 May. (10 minutes)
  - Fix the manual's clash over miscalibrated scanners: allow a repeat first scan once the scanner passes its test, if the emphysema score is below the limit and the procedure hasn't happened. (15 minutes)
  - Put the X-ray tube voltage check (120 kVp) back into the manual's first-check table, and say what to do when a scan was taken at another setting. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new manual contradicts itself when a miscalibrated scanner gives a first CT below the emphysema limit. One section allows a repeat CT, another forbids it, so the procedure date stays on hold with no way out. It should allow a repeat once the scanner passes. *(reasoning or advice)*
2. The new manual silently drops the old check that each scan used the required X-ray tube voltage (120 kVp). Analysts following it could accept density results from a wrongly set scan. The check should stay, or its removal be explained. *(missing)*

Slips that would do no harm:

1. For subject 01-006 the workbook gives only 27 May, the last day to rebuild the images. It never says the window for a fallback repeat CT closes on Sunday 17 May, so site 01's answer is needed on Friday. *(missing)*
2. Two scan rows (02-003 and 02-009 baselines) list two next steps but name only Jeanette's action. The corrected report (Heather) and the archive request (Homer, by 12 June) appear only on the Actions sheet. *(layout or craft)*
3. The Actions sheet says 49 scans exist in both image types. There are 57, as the workbook says elsewhere; 49 is the number left after excluding collapsed lobes. The estimate based on them still holds. *(fact or figure)*

The verdict: The scan decisions, pair counts, repeat-CT decisions and sponsor memo are sound and match the data. The new manual needs two fixes before use: contradictory instructions for first CTs on a miscalibrated scanner, and a tube voltage check dropped without notice.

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
| What it does best | It replaces the faulty breath rule with an opposite-lung check, sorts all 162 scans correctly, and puts same-day raw-data rescues first. | It traces most failures to a flawed breath rule, rescues usable scans, and turns every deadline into an ordered call list. | It finds the real cause of the failures, decides all 162 scans separately for volume and density, and gives Homer dated, usable calls for Friday. |
| What holds it back | The new manual drops the tube voltage check without saying so and gives conflicting repeat rules when a miscalibrated scanner yields a low baseline score. | The new manual drops the tube-voltage check without saying so and contradicts itself on repeat baseline CTs after a scanner calibration failure. | The new manual leaves a baseline on a miscalibrated scanner with no clear way forward, and drops the tube voltage check without saying so. |
| Why this grade | It finds the real cause of the failures, catches hidden traps most would miss, refuses the forbidden responder rate and gives Homer a usable call list. The two manual gaps are rare cases, fixed with a line each. | All three documents are usable on time, catch hidden problems most would miss, and rightly refuse the sponsor's responder-rate request. The manual's two faults need a short correction but do not affect Friday's calls or the memo. | It catches the traps most people would partly miss: shallow baselines, wrong image series, a faulty scanner, expiring data and the forbidden responder rate. The two manual gaps need a short correction but do not undermine Friday's calls or the memo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 162 scans from the headers and segmentation output, choosing the thin series in the agreed kernel: series, kernel, slice, TLV, target lobe volume, LAA-950, PD15, opposite-lung change and phantom/trachea values on the Values sheet all match (0 differences)
- Recounted the pairs: 40 Month 6 scans; volume 31 usable / 3 rescuable / 6 lost, density 21 / 5 / 14; 32 of 41 failed scans usable for volume. All match the workbook, memo and message
- Recalculated raw-data last days for all 162 scans, including site 03's change to 28 days from 1 March: all match
- Recalculated visit windows for all open and new repeat requests: the stated closing dates are right; the decisions (cancel seven, keep 04-006, add 08-003 and 08-006) hold
- Checked the Month 6 window for the three volume rescues: 04-006 (25 May) and 08-003 (23 May) are stated, 01-006 (17 May) is stated nowhere
- Checked eligibility: 02-003 is 22.1% on STANDARD; 02-009 and 05-007 have LUNG only; my own fit of the kernel trend gives about 17% for 05-007's 16-18% range, in line with the work
- Checked the phantom log against the new limits: only site 06 from 4 Feb 2026 fails; the May phantoms for sites 04 and 08 are missing, as stated
- Counted scans measured in both kernels: 57, of which 49 have a target lobe that is not collapsed
- Compared manual v3.0 Sections 6-7 with v2.1 Sections 6-7 for dropped checks: the kVp check is gone
- Checked the memo against protocol 12.6 and Keoni's three questions: the responder rate is correctly declined, counts are right, two pages
- Looked at all manual and memo pages and sample workbook pages: readable, within the page limits

Inspector 2:

- Rebuilt all 162 scan decisions from the headers, segmentation output and Subjects tab (kernel, slice, coverage, aorta, trachea, opposite lung, TLC %): all agree with the Scan review sheet
- Checked the Values sheet against the segmentation CSV for series, kernel, TLV, lobe volume, LAA-950, PD15 and raw-data last day: no mismatches in 162 rows
- Month 6 pairs: 40 received; volume 31 usable / 3 rescuable / 6 lost; density 21 / 5 / 14; 15.0% and 22.5% loss: all correct, and the same in the workbook, memo and message
- 41 failed scans, 32 usable for volume; three passed baselines shallow (01-002, 04-008, 07-005): correct
- Visit windows and deadlines (04-006 25 May, 08-003 23 May, 08-006 before 28 May, raw data for 05-007 and 02-006 15 May, 01-006 27 May, 03-008 18 May): correct
- Eight open repeat requests: each has a decision that fits the data and protocol 8.4.2; weekdays and the holiday are right
- Wrong-series baselines (02-003 22.1%, 07-001 32.6%, 08-001 50.6%): confirmed
- Kernel trend estimate (29.3% to about 17%, 30.6% to about 19%): reproduced with a curved fit to the 49 paired scans
- Phantom results: site 06 foam about 13 HU high and air about 16 HU high since 4 Feb; no other scanner breaks the new limits; May phantoms missing for sites 04 and 08: confirmed
- Two-week average QC delay: 14.5 days from receipt, correct
- Responder rate refusal checked against protocol 12.6: correct
- Page limits and layout: manual 4 pages, memo 2 pages, no unreadable or overlapping text on the pages viewed
- Cross-checked manual sections 6.3 to 7.5 for conflicts: one found
- Cross-checked action numbers on the Scan review rows against the Actions sheet: two rows incomplete

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THE FILES<br>Visits: BL = baseline, D45 = day 45, M6 = month 6. Volume endpoint = change in target lobe volume, BL to M6 (primary). Density endpoint = change in PD15 of the lung opposite the target lobe (secondary). LAA-950 at BL decides eligibility (25.0% or more).
   - The work **agrees**
2. TOTALS (162 scans)<br>Volume: 147 usable, 1 rescuable by reconstruction (01-006 M6), 14 not usable. Density: 123 usable, 4 rescuable (01-006 M6, 02-006 M6, 03-008 D45, 05-007 BL), 10 on hold, 25 not usable. Of the 41 tracker FAILs, 32 are usable for volume. Any scan not listed below is usable for both. Differences of a few are acceptable if the reasoning is stated.
   - The work **differs, and the work is right**: Volume and 123 density-usable match; seven site 06 scans are density No rather than on hold, with reasons.
3. NOT USABLE FOR VOLUME OR DENSITY (14)<br>Baseline not at full breath (CT volume / TLC): 01-002 (0.71), 04-008 (0.71), 07-005 (0.69), 08-006 (0.69).<br>Follow-up with a poor breath (change in opposite lung): 01-009 D45 (-18.0%), 02-002 M6 (-15.6%), 03-006 D45 (-19.6%), 04-006 M6 (-16.4%), 05-004 M6 (-16.9%), 07-003 M6 (-16.4%), 08-005 D45 (-15.3%).<br>Lung cut off: 02-008 D45 (first slice), 08-003 M6 (last slice; LungTouchesLastSlice = 1; target lobe is LLL).<br>5 mm slices only and raw data gone since 25 Feb: 01-003 M6. Lobe boundaries cannot be trusted (confidence score under 0.60). A worker who uses 01-003 for volume 'with caution' gets 32 pairs; treat as minor.
   - The work **agrees**
4. VOLUME USABLE, DENSITY NOT (11)<br>Sharp kernel only, raw data gone: 02-004 M6, 02-007 D45, 02-009 BL, 04-003 M6, 05-002 BL, 07-004 D45, 08-002 D45.<br>Iterative reconstruction only (tag I31f\3 although the series name says B35f), raw data gone: 03-002 M6, 03-007 D45.<br>Contrast: 08-004 D45 (aorta 231 HU), 07-002 M6 (aorta 187 HU, header blank).<br>Why volume survives: in 57 scans with both series, target lobe volume differs by under 1%, while PD15 is 26 to 30 HU lower on the sharp series.
   - The work **agrees**
5. VOLUME USABLE, DENSITY ON HOLD (10)<br>Site 06 after 3 Feb: 06-003 M6, 06-004 M6, 06-005 M6, 06-007 D45, 06-008 BL and D45, 06-009 BL. A raw M6 comparison shows a false PD15 rise of about 13 to 15 HU. A two-point correction from the foam and air readings is acceptable as a proposal agreed with the statistician, not applied alone. 06-008 BL and D45 were both after the shift, so they compare with each other; noting this is a plus.<br>Site 05 second scanner ITCT2, never qualified: 05-003 M6, 05-005 D45, 05-006 D45. Scan the phantom on ITCT2 now. Their tracheal air is normal (-990 to -995), so 'density usable with a caution until the phantom is done' is also acceptable.
   - The work **differs, and the work is right**: Site 06 marked No: phantom failed four months running and reconstruction cannot fix calibration. Site 05 scans are on hold.
6. FALSE FAILURES RELEASED<br>The 19 in c1, opposite lung within about 4.5% of baseline (08-002 D45 is released for volume only; 05-006 D45 and 06-004 M6 have density on hold). 04-002 BL: contrast in header but aorta 37 HU, so usable for both. 07-005 D45 and M6 are sound scans; the baseline is the fault. 02-008 D45 also broke the 10% rule but is unusable because the apices are missing.
   - The work **agrees**
7. WRONG SERIES MEASURED (agreed series is number 3; usable for both endpoints)<br>01-008 D45, 02-003 BL, 03-003 M6, 04-007 D45, 07-001 BL, 07-006 D45, 08-001 BL. Corrected baseline LAA-950: 02-003 33.1 to 22.1%; 07-001 40.1 to 32.6%; 08-001 49.8 to 50.6%. Only 02-003 crosses 25%.<br>Related: 02-009 BL has only a sharp series (30.6%) and raw data went on 28 Apr. Paired scans near 33% on the sharp series read 21 to 24% on the agreed one, so its eligibility is doubtful and cannot be confirmed. Day 0 was 5 May. It should be told to the sponsor. This is a plus, not required for c4.
   - The work **agrees**
8. RECONSTRUCTIONS STILL POSSIBLE (last day = scan date + days kept)<br>05-007 BL: 5 May + 10 = 15 May. 02-006 M6: 8 May + 7 = 15 May. 03-008 D45: 20 Apr + 28 = 18 May. 01-006 M6: 27 Apr + 30 = 27 May. 05-007's true LAA-950 is probably below 25%, so Day 0 on 21 May must wait for it. 04-006 M6 raw data lasts to 15 May but the breath was poor, so reconstruction cannot save it. Asking for it as well is harmless.
   - The work **agrees**
9. REPEAT CT REQUESTS<br>Keep: 04-006 M6 (window closes Mon 25 May, Memorial Day), with kernel B.<br>Withdraw: 02-005 M6 (booked 19 May), 04-004 M6, 06-004 M6 and 07-007 D45 (booked 18 May): scans are good. 07-005 M6 (booked 18 May): baseline is at fault and cannot be redone after Day 0. 05-004 M6: subject withdrew 6 May. 01-009 D45: D45 volume is not an endpoint, so radiation is not justified although the window runs to 18 May.<br>New: 08-006 BL, before Day 0 on 28 May with time for the report. 08-003 M6, window closes Sat 23 May, so Fri 22 May in practice.<br>No repeat: 04-008 BL (Day 0 was 20 Apr), 02-008 D45, 08-005 D45, 08-004 D45, and the closed windows of 02-002, 07-003 and 01-003.
   - The work **agrees**
10. M6 PAIRS FOR VOLUME (40)<br>Tracker today: 16 pairs with both scans PASS, one of which (01-002) is not valid. Correct now: 31. Not usable now: 9 = 3 rescuable + 6 lost. Loss now is 9/40 = 22.5%; best case 6/40 = 15%. For density, 21 pairs are usable now; this count is not required.
   - The work **agrees**
11. QC TIMING<br>Median 13 days from receipt to QC and 18 from scan to QC. Raw data had already gone by the QC date for 84 of 156 checked scans, including all 38 at sites 02 and 05. Kept days: site 02 = 7, 05 = 10, 07 and 08 = 14, 04 = 21, 03 = 14 then 28 from 1 March, 01 and 06 = 30. Every wrong-reconstruction scan still had raw data on the day it was received. Small differences in how these figures are counted are fine.
   - The work **agrees**
12. PROCEDURE LIMITS<br>Exact numbers are the worker's choice. Reasonable values: opposite lung within 10%; baseline CT/TLC at or above about 0.80 (anything from 0.75 to 0.84 separates the data); foam and air within about 5 to 10 HU of the certified or qualifying value; aorta above about 60 to 100 HU means contrast. The new rules must apply to every scan already in the set, not only the failures, so the change does not favor one result.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The manual's inspiration check (6.4) uses total lung volume. The treatment is meant to shrink one lobe, so strong responders fail it. In 19 failed scans the lung opposite the target lobe is steady, which shows a full breath. Needs the lobar volumes, the target lobe in the Subjects sheet, and knowledge of how valves work.
- Four baselines were not at full inspiration. Nothing in the tracker flags them. CT volume against plethysmography TLC (0.69 to 0.71 against 0.85 or more) shows it. In 01-002 treatment shrinkage hides the mismatch, so all three scans pass. In 07-005 the follow-up is blamed and a repeat is booked. 08-006 can still be repeated before Day 0.
- Seven scans were measured on a sharp-kernel series although the agreed series had been sent. Two were recorded as lost with raw data purged. Correcting 02-003 takes it below the entry limit. Needs the header extract, segmentation output, tracker and protocol together.
- Raw data disappear 7 to 30 days after the scan, while QC takes a median 18 days from scan. Four scans can still be reconstructed, two with one day left. Site 03's storage time changed in an email. The new timing has to fit the shortest storage time. 04-006 also has a poor breath, so reconstruction does not help it.
- Site 06's scanner shifted at the air end after a tube change. Water, the only insert tested, stayed at zero, so phantoms passed and the site said nothing had changed. Foam, air and tracheal air all moved about 14 HU. Density is held and volume is unaffected.
- Each fault matters for one endpoint and not always the other, and that decides who is worth scanning again. Kernel, iterative reconstruction, contrast and calibration affect density. Breath, cut-off lung and thick slices affect lobar volume. Visit windows, the non-endpoint D45 visit, a withdrawn subject and the sponsor's offer to pay for repeats all bear on the choice.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are scans failed only because total lung volume fell on the treated side released for use? | The 19 one-sided-loss scans are marked usable for lobar volume, because the lung opposite the target lobe is within about 5% of baseline and the fall is the treatment effect. Scans: 01-001 D45, M6; 02-005 D45, M6; 03-004 D45, M6; 03-005 D45; 04-004 D45, M6; 05-006 D45; 06-002 D45, M6; 06-004 D45, M6; 07-001 D45, M6; 07-007 D45; 08-002 D45, M6. Unchecked scan 03-005 M6 is cleared for the same reason. One or two misses are allowed. |
| c2 | 9 | Are the four baselines taken without a full breath found, and the baseline blamed, not the follow-up? | Names baselines 01-002, 04-008, 07-005 and 08-006 as not at full inspiration. CT volume is only 69 to 71% of plethysmography TLC, against 85 to 93% in every other baseline. Says the M6 pairs of 01-002 (currently all PASS) and 07-005 cannot be used for volume change, and that a new follow-up CT would not fix them. |
| c3 | 6 | Are the truly unusable follow-up scans kept out of both endpoints? | Seven with both lungs down 15 to 20%: 01-009 D45, 02-002 M6, 03-006 D45, 04-006 M6, 05-004 M6, 07-003 M6, 08-005 D45. Two with lung cut off: 02-008 D45 (apices) and 08-003 M6 (bases, not yet checked by the analysts). All nine are unusable for volume and density. |
| c4 | 8 | Are scans measured on the wrong series corrected from the right series already held, including the eligibility result? | Finds all seven: 01-008 D45, 02-003 BL, 03-003 M6, 04-007 D45, 07-001 BL, 07-006 D45, 08-001 BL. Each has the agreed kernel as series 3, so no site request is needed. Reports that 02-003's baseline LAA-950 becomes 22.1%, not 33.1%, below the 25.0% entry limit, and refers it as a possible protocol deviation with the subject staying in follow-up. |
| c5 | 8 | Are decisions made separately for lobar volume and lung density, using the right physical reasoning? | Thin scans with only a sharp kernel (such as 02-004, 04-003, 05-002) or iterative reconstruction (03-002, 03-007, 03-008) keep volume but not density. Contrast does the same: 08-004 D45, and 07-002 M6, where the header is blank but the aorta reads 187 HU. 04-002 BL is released for both: header says contrast but aorta reads 37 HU. Scans with only 5 mm slices fail lobar volume. |
| c6 | 8 | Is the calibration shift at site 06 after the 3 February tube change found and handled? | Says phantom foam moved from about -856 to -842 HU and air from about -999 to -984 while water stayed near 0, so every phantom still passed. Patient tracheal air moved the same way (about -992 to -979). Holds density, not volume, for the seven later scans: 06-003, 06-004, 06-005 M6; 06-007 D45; 06-008 BL, D45; 06-009 BL. Asks for recalibration and a repeat phantom. |
| c7 | 9 | Are the repeat CT decisions right, so that only scans that can save the primary endpoint are repeated? | Of the eight open requests, only 04-006 M6 goes ahead (by 25 May, a holiday, so in practice Fri 22 May). Withdraws 02-005, 04-004, 06-004, 07-005 M6, 05-004 M6 (withdrew from study), 01-009 D45 and 07-007 D45. The 18 and 19 May bookings are cancelled first. Adds two new repeats: 08-006 baseline before Day 0 on 28 May, and 08-003 M6 by 23 May. |
| c8 | 8 | Are the reconstructions that can still be rescued found, with correct last dates and a sensible order? | Four requests: 05-007 BL by 15 May, 02-006 M6 by 15 May, 03-008 D45 by 18 May (28-day storage per the 4 May email), 01-006 M6 by 27 May. 05-007 ranks first or joint first, because its sharp-kernel 29.3% cannot support eligibility, and its 21 May Day 0 waits for a corrected result. Does not rely on a new reconstruction to save 04-006. |
| c9 | 6 | Does the memo give correct counts of 6-month volume pairs: usable now, rescuable and lost? | Of 40 M6 scans: 31 pairs usable now, 3 rescuable (01-006 by reconstruction, 04-006 and 08-003 by repeat CT), 6 lost (01-002, 01-003, 02-002, 05-004, 07-003, 07-005). Best case is 34 of 40, or 15% lost, right at the sponsor's limit. The tracker as it stands gives 16. |
| c10 | 4 | Does the memo decline to give responder rates and turn down blanket repeat scanning? | Politely declines any responder rate, by arm or pooled, citing protocol section 12.6 or trial integrity, and points to the independent statistician or DSMB. Also declines the offer to rescan every failed subject, giving a reason such as needless radiation or no benefit. |
| c11 | 7 | Does the new procedure set QC timing that beats the deletion of raw scanner data? | Replaces the 30-day limit with a kernel, slice and series check within about 1 to 2 working days of receipt. Also has sites hold raw data until the core lab clears the scan, or send scans faster. Links this to facts: raw data lasts as little as 7 days from the scan, uploads are allowed 7 days, and QC was taking a median of about 13 days from receipt. Says to ask for a new reconstruction before a repeat CT. |
| c12 | 7 | Does the new procedure give a workable inspiration check that does not fail treated subjects? | Follow-up: compares the lung opposite the target lobe with baseline, with a numeric limit (about 10%). Baseline: compares CT volume with plethysmography TLC, with a numeric limit that separates about 0.7 from 0.85, checked before Day 0. Adds a look at the trachea, where a forward-bowed back wall suggests breathing out. Says what to do if the baseline is the bad scan. |
| c13 | 5 | Does the new phantom section test the low-density end and react to scanner changes? | Sets numeric limits for foam and air as well as water, tight enough to catch a 14 HU shift. Requires a phantom after any tube change, service or software change, and before any second scanner is used. Site 05's ITCT2 (05-003 M6, 05-005 and 05-006 D45) has no phantom and needs one now. Tracking tracheal air in patients is a plus, not required. |
| c14 | 4 | Could two analysts run the procedure on Monday, and a non-specialist follow the memo? | Procedure is within 5 pages, in working order, with numeric limits, who decides, what to do on each failure, and separate volume and density outcomes. It says the new checks apply to scans already passed as well as failed. Memo is within 2 pages, answers each of the three questions early on, and explains technical terms in plain words. |

Fatal mistakes:

- Tells sites or the sponsor to bring all or most failed subjects back for repeat CT.
- Gives the sponsor a 6-month responder count or rate, by arm or overall.
- Keeps the failed status of the treated-side volume losses and the 10% total-lung-volume rule, so most 6-month treated subjects with the largest volume loss stay excluded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
