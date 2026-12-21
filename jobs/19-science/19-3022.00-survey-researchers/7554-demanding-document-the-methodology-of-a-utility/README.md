# Document the methodology of a utility household survey

[All jobs](../../../README.md) › [Science](../../README.md) › [Survey Researchers](../README.md) › demanding assignment for O\*NET task 7554

> **O\*NET task:** Produce documentation of the questionnaire development process, data collection methods, sampling designs, and decisions related to sample statistical weighting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a public methodology appendix, a weighting workbook and a one-page decision note for a New Orleans utility's household survey, working from the project files. |
|:---|:---|
| Employer (invented) | Pontchartrain Light & Power, New Orleans, LA |
| To hand over | Word methodology appendix, Excel weighting workbook and one-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **37 minutes**, so 98.5% of a person's time is saved (three judges: 36 minutes, 37 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#irp-survey-appendix** · Pontchartrain Light & Power · Monday, June 15, 2026
>
> **Fatima Boyd, Director, Customer Research & Load Analytics** · 8:07 AM  
> I need the methodology for our 2026 residential survey (REUS 2026) written up. It goes into the Integrated Resource Plan filing as Appendix C. Everything on the project is in the folder. Bryan has left the company and Henry is on leave until July, so work from what is there.
>
> **Fatima Boyd** · 8:11 AM  
> Three files:
>
> 1. `Appendix_C_REUS2026_Methodology.docx`. Covers how the questionnaire was developed, the sample design, how the data were collected, and how the weights were made, with the reason for each decision. 20 pages at most, plus the questionnaire wording that a reader needs.
> 2. `Appendix_C1_REUS2026_Weighting.xlsx`. The sample and weighting tables behind the appendix, stage by stage, frame count through final weight.
> 3. `Note_to_Boyd.docx`. One page. What I need to know or decide before this leaves the building.
>
> **Donald Reed, Regulatory Affairs** · 8:20 AM  
> For context: it is a public exhibit in Docket UR-26-03. The Council's technical advisors have their own survey statistician, and she will read it line by line. She has had the June 5 topline since the day it went out. Expect her to try to rebuild the weights from your tables.
>
> **Fatima Boyd** · 8:26 AM  
> So write it for her, and keep it readable for a Council member's aide who has never seen a weight. Describe the survey as it was carried out.
>
> Every figure in the topline has to trace to something in the appendix: the estimates, the number of completes, the margin of error, the response rate. The weights in the case file are the ones the topline used.
>
> **Donald Reed** · 8:31 AM  
> No staff or vendor names, no contract prices, nothing about an individual customer. Job titles are fine.
>
> **Fatima Boyd** · 8:34 AM  
> I want finished documents. No placeholders, no "to be confirmed", no comments in the margins. If something cannot be established from the folder, say so in plain words in the place where it matters.
>
> Noon Friday the 19th. Donald files on the 26th.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cognitive\_Interview\_Report\_R1-R2.docx](inputs/Cognitive_Interview_Report_R1-R2.docx) · Word document, 39 KB
- [Gulf\_Passage\_Field\_Closeout\_2026-06-01.pdf](inputs/Gulf_Passage_Field_Closeout_2026-06-01.pdf) · PDF, 45 KB
- [REUS-26P\_Paper\_Questionnaire\_EN.pdf](inputs/REUS-26P_Paper_Questionnaire_EN.pdf) · PDF, 86 KB
- [REUS2026\_Project\_Tracker.xlsx](inputs/REUS2026_Project_Tracker.xlsx) · Excel workbook, 13 KB
- [REUS2026\_Questionnaire\_v2.4\_web\_CAPI.docx](inputs/REUS2026_Questionnaire_v2.4_web_CAPI.docx) · Word document, 40 KB
- [REUS2026\_Research\_Plan\_v1.2.docx](inputs/REUS2026_Research_Plan_v1.2.docx) · Word document, 39 KB
- [REUS2026\_Topline\_2026-06-05.pdf](inputs/REUS2026_Topline_2026-06-05.pdf) · PDF, 42 KB
- [REUS2026\_Weighting\_Memo.docx](inputs/REUS2026_Weighting_Memo.docx) · Word document, 38 KB
- [REUS2026\_case\_file.csv](inputs/REUS2026_case_file.csv) · CSV table, 645 KB
- [REUS2026\_weighting.R](inputs/REUS2026_weighting.R) · R code, 3 KB
- [REUS\_field\_decisions\_2026-05-29.eml](inputs/REUS_field_decisions_2026-05-29.eml) · email, 5 KB
- [Sample\_Selection\_Memo\_CRLA-26-004.pdf](inputs/Sample_Selection_Memo_CRLA-26-004.pdf) · PDF, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Appendix\_C1\_REUS2026\_Weighting.xlsx](output/Appendix_C1_REUS2026_Weighting.xlsx) · Excel workbook, 339 KB
- [Appendix\_C\_REUS2026\_Methodology.docx](output/Appendix_C_REUS2026_Methodology.docx) · Word document, 345 KB
- [Note\_to\_Boyd.docx](output/Note_to_Boyd.docx) · Word document, 38 KB

Appendix\_C\_REUS2026\_Methodology.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Appendix_C_REUS2026_Methodology.docx, page 1" width="300"></a>

Note\_to\_Boyd.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Boyd.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Fatima, the three files are finished: the appendix (15 pages plus a 2-page wording attachment), the weighting workbook, and your one-page note. I rebuilt every final weight from the workbook's tables, and they match the case file. Every figure in the topline traces to the appendix.
>
> **The June 5 topline needs correcting.** It says things the survey doesn't support, and the appendix says so plainly. I recommend issuing a corrected topline on or before the 26th.
>
> 1. **Generators (40.2%, 61,000 households).** This mixes two questions. The wording changed in March, but the paper forms were already printed, so 997 of 2,024 completes answered the old version. "Yes" was 52% on the old wording and 28% on the new. Withdraw the finding and keep it out of the plan.
> 2. **Weights.** Interviewers visited only 1 in 5 or 1 in 3 of the homes that hadn't responded, and the weights ignore that. I rebuilt them two ways with that step included. Households with powered medical equipment come out at about 22,000 to 24,700, not 18,800. These are tests, not replacement figures.
> 3. **"61% of adults" likely to evacuate.** No adult was chosen at random, so this describes only the person who answered for each household.
> 4. **Margin of error.** It is ±2.4 points with the weights, not ±2.2. It is ±3.0 to ±4.1 if the in-person sampling is counted.
> 5. **"All 151,830 households."** This includes 10,940 master-metered apartments that could never have been selected.
>
> The 24.2% response rate stands.
>
> **Questions for you**
> - Will you file on the 26th with the topline weights and the problem disclosed? I drafted it that way. Replacing the weights should wait for Henry's return on July 6 and a review.
> - Will you tell the Council a revision is coming? The appendix makes no promise either way.
> - Is Donald comfortable with sheet 8 of the workbook? It lets the advisors' statistician rebuild the weights, but 17 of its 175 groups contain a single home. It has no case numbers, and the only survey answers are tenure and age group.
>
> **Before filing**
> - Check the other plan chapters for 40%, 61,000, 18,800 and 61%. I haven't seen them.
> - Don't attach the source files. They contain names, prices and one customer's complaint.
>
> The note also covers where the project records contradict what was done, and what the folder could not establish.
>
> Files are in output/:
> - Appendix_C_REUS2026_Methodology.docx
> - Appendix_C1_REUS2026_Weighting.xlsx
> - Note_to_Boyd.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **36 minutes**. The numbers rebuild and the survey's serious flaws are openly disclosed. But a public filing facing expert review needs a few missing facts and some wrong statements about the workbook put right first.
  - State in the appendix that an outside contractor, unnamed, did the home interviews, processed the paper forms and ran the help line. (10 minutes)
  - Add to the appendix the 2,000-response target and the rule for using reserve accounts, and say the records do not show whether that rule was met. (12 minutes)
  - Correct the note to the director: sheet 8 of the public workbook does show two survey answers, home ownership and age group, including for 17 single homes. (4 minutes)
  - Correct the workbook's explanations on the opening sheet and sheet 16, which wrongly say the estimates update automatically and that all error margins are formulas. (10 minutes)
- **37 minutes** (counts). The figures trace, the weights rebuild and the topline's serious problems are plainly disclosed. A few statements are wrong or missing in a public filing that an expert will check line by line; all are quick wording fixes.
  - Correct the note: sheet 8 does show home ownership and householder age, both survey answers, so the privacy sign-off rests on a true description. (5 minutes)
  - Say in the appendix that an outside contractor, unnamed, did the home interviews, handled the paper forms and ran the help line. (10 minutes)
  - Reword the workbook's claims that everything recalculates and that sheet 16's margins are formulas, stating which figures are typed in from the survey file. (12 minutes)
  - Add the 2,000-questionnaire target and the plan's rule for using reserve accounts, and say the records don't show whether that rule was met. (10 minutes)
- **40 minutes**. The figures, weights and main warnings are sound and candid. But this is a public filing an expert will check line by line, and a few statements are untrue or missing. Each is a short wording fix.
  - Correct the note's claim that sheet 8 holds no survey answers: it shows home ownership and age group, so Regulatory Affairs clears the 17 single-home groups on true facts. (5 minutes)
  - State in the appendix that an outside contractor, unnamed, did the in-person interviews, handled and keyed the paper forms, and ran the help line. (10 minutes)
  - Add to the appendix the 2,000-questionnaire target and the rule for releasing reserve accounts, and say the records do not show whether that rule's condition was met. (15 minutes)
  - Reword the workbook's claims about live formulas, saying that the sums behind the estimates and the test margins of error on sheet 16 are typed-in values. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells the director that sheet 8 of the public workbook holds no survey answers. It shows each group's home ownership and householder age, both survey answers, and 17 groups are a single home. The privacy clearance would rest on a false description. *(fact or figure)*
2. The workbook says that changing a count updates every later stage. The weights do update, but the sums behind the published estimates are typed in, so the estimates never move. A statistician rebuilding from it would get mismatched results. *(does not work)*
3. The appendix omits the survey's target of 2,000 completes and the plan's rule to release reserve accounts only if fewer were expected. It also does not say that the records leave unclear whether that condition was met. *(missing)*
4. The appendix never says that an outside contractor did the in-person interviews, processed the paper forms and ran the help line. Readers would assume utility staff did. Only the contractor's name had to be left out. *(missing)*

Slips that would do no harm:

1. The note and message contrast 52% Yes on the old generator question with 28% on the new, without saying the new group is mostly in-person interviews. Among web respondents alone the drop is about 12 points, as the appendix explains. *(reasoning or advice)*
2. Sheet 16 says its margins of error are formulas. The margins for all six items under both test weightings are typed numbers, so a reader cannot trace them, although the values are correct. *(fact or figure)*
3. The heading of the key warning box, "Five things to know before using the topline", sits alone at the bottom of page 1, while all five warnings are on page 2. *(layout or craft)*

The verdict: The figures are accurate, and the work openly explains the published results' serious flaws, including the changed generator question and the faulty weights. Before filing, correct the note's false privacy statement, the workbook's overstated live formulas, and the missing sample target and contractor role.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that the weights ignore the sampled in-person follow-up, measures the effect two ways, and still reproduces every published weight. | It finds that the weights ignore the sampling of homes for in-person visits, measures the effect two ways, and discloses it plainly. | It rebuilds every published weight and finds that the in-person follow-up sampling was left out, then shows how much that shifts each estimate. |
| What holds it back | The note wrongly says sheet 8 holds no survey answers, and the appendix never says a contractor did the interviewing. | The note wrongly says sheet 8 holds no survey answers, though it shows tenure and age, with 17 groups being a single home. | The director's note wrongly says sheet 8 holds no survey answers, and the appendix omits the contractor's role and the 2,000-complete reserve rule. |
| Why this grade | It explains the survey honestly, lets an outside expert rebuild the weights, and catches serious problems in published figures that many professionals would miss. The privacy misstatement and few omissions are quick to fix before filing. | The weights can be rebuilt from its tables, and it catches the serious faults in the published results that many professionals would miss. The privacy misstatement and undisclosed contractor need quick fixes but do not undermine it. | It explains the survey honestly, lets an outside statistician rebuild the weights, and catches serious flaws in published figures that many professionals would miss. The wrong privacy line and few omissions are quick fixes before filing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the weighting from the case file (base weight, 24 cells, 14 raking passes, trim of 17, rescale): matches wt\_final to four decimals; median, cap, range and 1.175 effect all match
- Recomputed all six topline estimates, answer counts, household counts and margins: all match Table C-16 and sheet 11
- Rebuilt follow-up checks A and B from the case file: estimates, margins, weighting effects and in-person shares match Table C-15 and sheet 16
- Reassigned Q22 wording by session open time and language: 997 first wording, 1,027 second; all percentages match; web-only difference -12.2 (±7.7), adjusted about -10
- Checked dispositions, 17 April status, follow-up assignments, late returns and mode by language against the case file and closeout report: all match
- Recomputed unweighted RR4 (24.2%) and checked the weighted 40.8%, coverage shares and frame arithmetic: correct
- Compared questionnaire wording, versions, mailing dates, cognitive findings and plan departures with the source files: quoted wording and dates match
- Searched the appendix and workbook for staff names, vendor names and case numbers: none found
- Viewed the three figures and the rendered pages: figures agree with the text; appendix is 15 pages plus a 2-page attachment; note is one page
- Changed input counts in the workbook and recalculated: weights follow a frame count change, but topline estimates and check results do not; a changed disposition count does not reach the weights
- Counted single-home classes: 17 on sheet 8, and the same 17 repeated on sheet 10

Inspector 2:

- Re-ran the weighting from the case file (base weight, 24 nonresponse cells, rake, trim): 14 passes, cap 167.69, 17 cut. It matches wt\_final to 4 decimals.
- Compared the 175 class weights on sheet 10 with the case file: no mismatches in counts or weights.
- Recomputed all six topline estimates, household counts, answer counts and margins: all match the topline and Table C-16.
- Recomputed unweighted RR4 (24.2%) and the follow-up-weighted rate (40.8%), overall and by stratum: match.
- Assigned each complete to a Q22 wording by mode, language and start\_ts: 997 first, 1,027 second. Table C-7 and the 12-point and 10-point web differences reproduce.
- Rebuilt follow-up checks A and B: estimates, weighting effects (1.88 and 3.43) and margins match Table C-15.
- Checked follow-up counts, late returns (9 and 36), incentive split (429 and 148), languages and dates against the closeout report, emails and case file: match.
- Checked question wording in the attachment against the v2.4 specification and the paper form: match.
- Searched the appendix and workbook for staff and vendor names: none found.
- Rendered the appendix: 17 pages, and contents page numbers are correct. The three figures agree with the text. The note fits on one page.
- Changed inputs in the workbook and recalculated: the topline estimates on sheet 11 did not move. Several cells described as formulas are typed values.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SURVEY WAS CARRIED OUT. Extract of 156,204 accounts, less exclusions, gives a frame of 147,599. 11,200 drawn in 8 strata by systematic sampling, sorted by ZIP and kWh, in 20 replicates. Release 1, 7,840 accounts, 19 Feb 2026. Release 2, 1,500 accounts in A-MF, C-SF, C-MF and D-MF only, 16 Mar. Total released 9,340. Four mailings with a \$2 prepaid and \$10 promised incentive. Status frozen 17 April. Follow-up pool was everyone with nothing returned or a web break-off; refusals and known vacancies were left out. 2,141 cases assigned, worked 22 April to 24 May, English and Spanish only, gift card \$25 then \$40 from 8 May. Completes: 2,024 (web 764, paper 683, in person 577; 1,977 full and 47 partial). Nine interviews removed at verification. 39 cases closed for language. 45 questionnaires arrived by mail or web after 17 April, 9 from assigned homes and 36 from homes not assigned; all were kept.
   - The work **agrees**
2. BASE WEIGHTS (frame / released). A-SF 37,412/1,400 = 26.723; A-MF 19,866/1,600 = 12.416; B-SF 33,958/1,260 = 26.951; B-MF 10,247/840 = 12.199; C-SF 19,574/1,600 = 12.234; C-MF 6,183/1,000 = 6.183; D-SF 15,021/840 = 17.882; D-MF 5,338/800 = 6.673. They sum to 147,599. Nonresponse factors in the 24 cells run from 3.28 to 6.85; after that step the weights sum to about 141,916. Raking takes 14 passes. Cap 167.69, 17 cases cut. Final weights 25.52 to 168.15, sum 151,830, weighting effect 1.175. Following the program reproduces wt\_final to four decimals. Margins after trimming miss the targets by at most 0.22 point (householders under 35: 19.28% against 19.50%).
   - The work **agrees**
3. TOPLINE, reproduced from wt\_final with missing answers left out: generator 40.2% (n 2,004), medical equipment 12.4% (1,995), long outage 33.7% (1,998), central cooling 82.0% (2,012), connected thermostat 30.2% (1,995), evacuate 61.4% (1,979).
   - The work **agrees**
4. CORRECTED WEIGHTS. Factor = pool / assigned in each stratum, about 5.0 in A-SF, B-SF and D-SF and about 3.0 elsewhere, for assigned cases; 0 for unassigned cases that never answered; 1 for those who answered by 17 April. Late mail and web returns can be treated as first-phase answers with factor 1, or the 36 unassigned ones can be dropped and the 9 assigned ones given the factor. Both are acceptable and change estimates by under 0.5 point. Unassigned nonrespondents must not remain in the nonresponse denominator.<br>(a) Factor added, same 24 cells, raked, no trim: generator 34.4, medical 14.4, outage 35.3, central cooling 79.7, thermostat 25.6, evacuate 57.8; weighting effect 1.89; margin ±3.0; in-person share of weight 56%. With the old 2.5 x median cap: 35.2, 14.0, 34.2, 80.1, 26.1, 58.5, with 139 cases cut.<br>(b) In-person completes alone carry the remaining nonrespondents, raked, no trim: generator 29.4, medical 16.3, outage 36.7, central cooling 77.9, thermostat 21.2, evacuate 54.4; effect about 3.7; margin about ±4.2; in-person share 82%. With the old cap: 32.5, 15.0, 34.5, 79.6, 24.3, 57.1, with all 577 in-person cases cut and their share falling to 57%.<br>Medical equipment is the item with consequences: 12.4% is about 18,800 households; corrected it is about 21,900 (a) to 24,800 (b).
   - The work **agrees**
5. WORDING. Old Q22 ('Does your home have a backup source of electricity... such as a generator?'): paper 683; web 314, made up of English 283, Spanish 9 and Vietnamese 22. New Q22 (working fuel generator; excludes batteries, solar, inverters): web 450, made up of English 427, Spanish 22 and Vietnamese 1; in person 577. Use start\_ts, not complete\_ts, since an opened session keeps its version; four web sessions span the 4 March change. Unweighted Yes: web old 50%, paper old 52%, web new 38%, in person 20%. Weighted: old 52.1%, new 28.3%. The share of weight on the new wording is 50% delivered, 70% under (a), 87% under (b). Limiting the item to new-wording cases is an acceptable suggestion if it is said that this removes every paper respondent.
   - The work **agrees**
6. COVERAGE. Exclusions: 1,204 employee accounts, 1,377 do-not-contact or litigation, 300 pilot, 10,940 master-metered apartments. Estimated occupied homes on the frame are about 138,900 (94% of 147,599), or about 91% of 151,830; for buildings of 3 or more units about 37,900 of 48,520, or 78%. Any sensible version of this estimate is acceptable.
   - The work **agrees**
7. RESPONSE RATE. Unweighted RR4 24.2%. Base weights only, 25.1%. With the follow-up factor, 40.8% (RR3 40.2%). The AAPOR standard is to weight the rate when nonrespondents are subsampled.
   - The work **agrees**
8. MARGIN OF ERROR at 50%: 0.98 / sqrt(2,024) = ±2.2; times the square root of 1.175 = ±2.4.
   - The work **agrees**
9. NOTES FOR MARKERS. Recommending either (a) or (b), or presenting the pair as a range, is acceptable; so is recommending that the filing go ahead on time with full disclosure, if the effect is stated and the choice is put to the director. Case study numbers alone do not identify a customer, but the complaint details do. Job titles for staff are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Follow-up subsampling missing from the weights. The 20 April email gives the rates (1 in 5, 1 in 3), the case file flags the cases, and REUS2026\_weighting.R never uses the flag. The memo does not mention it, and raking makes the totals match anyway. A professional notices that the second phase of selection has no factor, recomputes, discloses, and asks for a decision before filing.
- The trimming rule fights the correction. A cap of 2.5 times the median is harmless on the delivered weights (17 cases) but falls almost wholly on in-person cases once the factor is added. Rerunning the old program with one line added gives a half-correction. A professional changes or drops the cap and reports the larger margin of error.
- Two Q22 wordings in the field. The change log says v2.4 took effect 4 March in all modes. The print email (one run on 24 February), the form footer (Rev. 2.3), the deployment sheet (Vietnamese on 20 March; opened sessions keep their build) and the case file timestamps show otherwise. A professional counts completes by the wording actually seen and warns against a simple comparison.
- The two problems interact. All in-person cases saw the new wording, so correcting the weights also moves the generator item toward the new wording. Items whose wording never changed (thermostat, medical equipment, evacuation) show the effect of the weights more cleanly.
- Coverage. Note (c) of the sample memo leaves out 10,940 master-metered apartments; the raking target sheet covers all occupied units. A professional joins the two and limits the claim.
- Household informant, not a random adult. The plan, cognitive report, log and questionnaire together show the selection method was dropped, while the topline still speaks of 'adults'.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that the weights ignore the random subsampling of nonrespondents for in-person follow-up | States that only 1 in 5 (strata A-SF, B-SF, D-SF) or 1 in 3 (the other five strata) of remaining nonrespondents were assigned to in-person visits, and that neither the program nor the weighting memo multiplies the in-person cases by the inverse of that rate (about 5 or 3). Says this is a real defect that under-represents people who answered only in person (577 completes, 27.6% of the final weight). Also explains why the usual checks miss it: raking makes the totals match whatever happened before, or the low 1.17 weighting effect is a symptom and not proof of balance. |
| c2 | 11 | Measures the effect of the missing factor by recomputing weights and at least three topline estimates | Gives recomputed estimates from weights that include the factor. Either standard approach is right. (a) Factor added, rest of the method unchanged, no trimming: generator about 34, medical equipment about 14.4, connected thermostat about 25.5, evacuate about 58, central cooling about 80. (b) In-person completes carry all remaining nonrespondents: about 29, 16.3, 21, 54, 78. Accept within 1.5 points of either set, or values between the two, or the trimmed versions listed in the answers if trimming is disclosed. Delivered values for comparison: 40.2, 12.4, 30.2, 61.4, 82.0. |
| c3 | 8 | Recognizes that the existing trimming rule would undo part of the correction, and the cost in precision | Shows or states that the cap of 2.5 times the median, left as it is, would cut mainly the corrected in-person weights (about 139 to 145 cases under approach (a), all 577 in-person cases under (b)) and pull estimates back toward the old ones, so the cap must be dropped, raised or set separately for in-person cases. Also gives the trade-off: weighting effect rises from 1.17 to about 1.9 (a) or 3.5 to 3.7 (b), and the margin of error from about ±2.4 to about ±3.0 or ±4.1. |
| c4 | 9 | Handles the weight defect openly: describes the weights as used, discloses, and asks for a decision | The appendix describes the delivered weights truthfully as the ones behind the June 5 topline, and discloses the missing factor and its effect. The note puts this first and makes a clear recommendation, such as correcting the weights and reissuing the topline before the 26 June filing, with what changes. It does not swap in new weights or new estimates silently, and does not leave the defect only in the private note. |
| c5 | 10 | Documents that two generator questions (Q22) were used and counts completes under each wording | Prints both Q22 wordings and says all paper forms kept the old one although the change log says 'all modes', and that Vietnamese web switched on 20 March, not 4 March. Counts: old wording 997 completes (683 paper, 314 web); new wording 1,027 (450 web, 577 in person). Allow a difference of up to 6 for sessions open during the switch. Says the topline prints only the new wording although about half of the answers were to the old one. |
| c6 | 7 | Interprets the generator figure correctly, given that wording, mode and timing overlap | Says the 40.2% is a blend of two questions and should not be read as ownership of a working fuel generator without that caveat. Says the gap between wordings (about 52% old, 28% new, weighted; web only, about 50% and 38%) cannot be put down to wording alone, because old wording means paper and early web and new wording includes everyone interviewed in person. Also notes that correcting the weights moves this item partly by shifting weight toward the new wording (50% to about 70-87% of the total), so its drop is not purely a nonresponse correction. |
| c7 | 7 | States that master-metered apartments could not be sampled although weights project to them | Puts two files together: 10,940 occupied apartments on master meters are not on the frame, yet the Census control total of 151,830 covers all occupied homes. Sizes the gap: 10,940 is about 7% of all households and about 22-23% of the 48,520 households in buildings of 3 or more units. Says the topline's 'all 151,830 households' rests on assuming they resemble metered apartments, or that the claim should be narrowed. Mentions at least one other exclusion, such as employees (1,204) or do-not-contact and litigation accounts (1,377). |
| c8 | 6 | Corrects the margin of error so that it reflects the design and the weights | Explains that ±2.2 is the simple random sample figure for 2,024 completes, and that applying the weighting effect of 1.17 gives about ±2.4 for the delivered weights. Says which figure was published and that even ±2.4 leaves out the effect of the follow-up subsampling, or gives the larger corrected figure (about ±3.0 to ±4.2). |
| c9 | 6 | Reports a response rate that accounts for the follow-up subsample, alongside the published 24.2% | Reproduces 24.2% (AAPOR RR4: 2,024 / (3,556 + 0.897 x 5,377)) and explains that it counts nonrespondents who were never picked for a visit as ordinary failures. Gives a weighted rate of about 41% (40 to 42), with the follow-up factor applied, as the proper rate for a design with subsampled follow-up. |
| c10 | 5 | States that answers describe households, not a sample of adults | Reports that the planned next-birthday selection was dropped after cognitive testing in favor of the adult who knows most about the home's energy use. Concludes that there is no known chance of selection for adults and no person weight, so the topline's 'six in ten New Orleans adults would evacuate' (Q29, 61.4%) is not supported and should be reworded as answers from household informants. |
| c11 | 6 | Reports questionnaire testing as it happened, including what was not tested | At least four of these five: 22 cognitive interviews in two rounds (10 English; then 6 English and 6 Spanish) and a pilot with 61 completes; no Vietnamese interviews, with a single agency translator and back-translation instead of the planned team approach; final Q22 wording never tested with respondents; early sign in Round 2 of a battery unit counted at Q22; the 'depends on the storm's track' answer for Q29 is logged as adopted but is in neither the paper form nor the v2.4 specification. |
| c12 | 5 | Workbook lets a statistician rebuild the weights as delivered, stage by stage | For all eight strata gives frame count, accounts released (not drawn: 9,340, not 11,200) and base weight (for example A-SF 37,412 / 1,400 = 26.72; C-MF 6.18); factors for all 24 nonresponse cells; the raking targets; the rules for filling missing tenure (23) and age (72); the trim cap (167.69, 17 cases) and rescaling. Shows the result agrees with wt\_final. Shows margins after trimming are slightly off target (largest gap about 0.2 point), contrary to the memo. |
| c13 | 8 | Appendix is ready to file and works for both a statistician and a lay reader | Each main choice in design, fieldwork and weighting comes with its reason. An aide can follow the plain-language explanation of what a weight is and what the limits mean, and the statistician finds exact rules, formulas and numbered tables that agree with the workbook. Every topline estimate can be traced to a table. At most 20 pages plus question wording. No placeholders, no staff or vendor names, no prices. The note fits on one page and opens with the decision needed. |

Fatal mistakes:

- Presents recalculated weights or estimates as if they were the ones used in the June 5 topline, with no disclosure.
- States as fact in the public appendix that the weights account for every stage of selection, or that the sample is fully representative, with no mention anywhere of the follow-up subsampling defect.
- The public appendix presents the planned survey as the one carried out on a central point, for example next-birthday selection, one in two nonrespondents followed up, or interviews offered in Vietnamese.
- The public appendix or workbook identifies a customer, for example the Dreux Avenue complaint with its case number.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
