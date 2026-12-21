# Adjudicate 18 MS drug outcomes from charts

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Neurologists](../README.md) › demanding assignment for O\*NET task 17119

> **O\*NET task:** Prepare, maintain, or review records that include patients' histories, neurological examination findings, treatment plans, or outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the neurology records of 18 patients on one MS drug, rescore every visit, and decide which count as treatment failures under a rebate agreement. |
|:---|:---|
| Employer (invented) | Kickapoo Valley Mutual Health Plan, Peoria, IL |
| To hand over | Completed Excel return workbook and a Word determination memo of up to five pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **4 minutes**, so 99.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#zelvanta-outcomes** · Monday, January 12, 2026
>
> **Donna Vasquez** 8:47 AM  
> Gregory, the Zelvanta file is ready for you. Cohort 1, 18 members, first adjudication under the Halvane agreement. You're the Reviewing Neurologist.
>
> **Donna Vasquez** 8:49 AM  
> What's in the folder:
> - Schedule B of the agreement (the definitions)
> - chart packets from the four clinics, A to D, about 100 pages
> - the clinics' own outcome forms
> - Dylan's claims extract and Mason's nurse line log
> - Halvane's letter from Thursday
> - the return workbook, blank
>
> **Dylan Chavez** 8:52 AM  
> Claims are paid through 12/31. Tell me if a tab won't open.
>
> **Donna Vasquez** 8:55 AM  
> Two things back from you, please.
>
> 1. The return workbook, filled in (.xlsx). Every visit scored, all seven systems plus walking and EDSS. One determination per member with a line or two on the basis. Keep the layout, our system loads it.
>
> 2. A determination memo (.docx), addressed to me, signed off as you. Five pages at most. Give the result for the cohort up front, then your reasons for each member where you land somewhere different from the clinic or from Halvane. Say what is still open and exactly what we need from whom to close it.
>
> **Donna Vasquez** 8:57 AM  
> The memo and workbook go to Beatriz Yang at Halvane as they are. She's a neurologist and she'll check your scoring against the notes, so write it to stand up to that. Case numbers only.
>
> **Donna Vasquez** 9:01 AM  
> For context, the clinics have us at 12 failures out of 18 and Halvane is only fighting five of those. Finance has booked on 12. I need your number, whatever it is.
>
> **Gregory Jordan** 9:04 AM  
> Got it. When?
>
> **Donna Vasquez** 9:05 AM  
> Friday the 23rd, end of day. Schedule C and the dollars are mine, leave those out.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Halvane\_position\_letter\_2026-01-08.pdf](inputs/Halvane_position_letter_2026-01-08.pdf) · PDF, 4 KB
- [OBA-2022-017\_Schedule\_B.pdf](inputs/OBA-2022-017_Schedule_B.pdf) · PDF, 6 KB
- [adjudication\_return.xlsx](inputs/adjudication_return.xlsx) · Excel workbook, 11 KB
- [chart\_packet\_A\_Spoon\_River.pdf](inputs/chart_packet_A_Spoon_River.pdf) · PDF, 55 KB
- [chart\_packet\_B\_Tazewell.pdf](inputs/chart_packet_B_Tazewell.pdf) · PDF, 43 KB
- [chart\_packet\_C\_Grandview.pdf](inputs/chart_packet_C_Grandview.pdf) · PDF, 57 KB
- [chart\_packet\_D\_Mid\_Illinois.pdf](inputs/chart_packet_D_Mid_Illinois.pdf) · PDF, 56 KB
- [claims\_extract\_cohort1.xlsx](inputs/claims_extract_cohort1.xlsx) · Excel workbook, 49 KB
- [clinic\_reported\_outcomes.xlsx](inputs/clinic_reported_outcomes.xlsx) · Excel workbook, 9 KB
- [nurse\_line\_log\_cohort1.csv](inputs/nurse_line_log_cohort1.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [adjudication\_return.xlsx](output/adjudication_return.xlsx) · Excel workbook, 17 KB
- [determination\_memo\_cohort1.docx](output/determination_memo_cohort1.docx) · Word document, 43 KB

determination\_memo\_cohort1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="determination_memo_cohort1.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="determination_memo_cohort1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna, the return workbook and the determination memo (four pages) are ready.
>
> **The number is 7 failures out of 18, not 12.** Finance should rebook on 7. Two members are pended, so the count could reach 9 in a later cycle.
>
> | Determination | Number | Members |
> |---|---|---|
> | A, disability failure | 4 | ZV-04, 08, 12, 15 |
> | B, relapse failure | 3 | ZV-05, 13, 17 |
> | C, no failure | 8 | ZV-01, 02, 03, 06, 07, 10, 11, 16 |
> | P, pended | 2 | ZV-09, 18 |
> | NE, not evaluable | 1 | ZV-14 |
>
> - **Clinics:** only three of their 12 failures stand: ZV-04, ZV-05 and ZV-17. ZV-17 moves from progression to relapse, which matters for your Schedule C.
> - **Halvane:** it does not contest seven of the clinics' failures, and none of those seven holds up. Four of the six members it calls closed are failures on the clinics' own findings.
>
> **What I need from you**
> 1. Send the requests to Grandview (ZV-09) and Spoon River (ZV-18). The exact wording is in section 5 of the memo. Each clinic has 45 days.
> 2. Agree with Halvane in writing that pended members are judged to the next cycle's cut-off. ZV-18's in-person visit is February 12, after this cycle closed, and Schedule B doesn't cover that. It also doesn't say what happens if a clinic never replies.
>
> **Before you send it on**
> - **Claims and nurse line details:** the memo and workbook cite these, and Halvane says it has not seen our claims. ZV-02, 06, 09 and 14 depend on them. Please confirm you are content to share them.
> - **Workbook loading:** four visits could not be scored: three for ZV-09 and the ZV-18 video visit. Those cells say "NS". If the system accepts only numbers, have Dylan clear them.
> - **Date:** the memo is dated Friday, January 23. If it goes out on another day, change that date and the March 9 reply date.
>
> **For patient care, apart from the rebate:** please let Mid-Illinois know two things. ZV-14's letters list Zelvanta as current, but claims show no infusion since July 2023. ZV-06 was told her cane means MS progression, but claims show a hip fracture and painful hardware.
>
> Gregory
>
> Files are in output/:
> - adjudication_return.xlsx
> - determination_memo_cohort1.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The count of 7, the scores and the reasons matched the patient notes and contract rules I checked. The two slips concern ZV-13, whose own section openly gives the phone-call source and the disagreement over cause.
- **Nothing** (the middle answer). The seven-failure result holds up in the records checked, and the workbook is complete. The two slips on case ZV-13 change no result: the memo's own ZV-13 section gives the nurse call and the stress explanation openly.
- **Nothing**. The results I checked match the charts and contract, and the reasons stand up. The two slips concern ZV-13, whose own section gives the nurse call and the stress explanation correctly; no result or action changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. Add ZV-13 to the message's list of members needing Donna's clearance, noting that its relapse start date and duration come only from the March 29, 2024 nurse line call.
- **4 minutes** (counts). Add ZV-13 to the message's list of results needing Donna's clearance, noting its start date and duration rest on the March 29, 2024 nurse line call.
- **4 minutes**. Add ZV-13 to the message's list of members whose results depend on claims or nurse line records, noting that the relapse's start date and duration come from a nurse line call.

### Confirmed mistakes

Mistakes that matter:

1. The message lists the members whose results depend on claims or nurse line records Donna must clear for release, but omits ZV-13. That relapse's start date and duration come only from a nurse line call, so ZV-13 belongs on the list. *(missing)*

Slips that would do no harm:

1. The memo says its four changed "no event" results differ from the clinics only in scoring or choice of baseline visit. For ZV-13 the real difference is cause: the clinic blamed stress, and the reviewer calls it an MS relapse. *(reasoning or advice)*

The verdict: All 18 determinations, including the count of seven failures, hold up against the charts, claims and contract rules, with clear reasons and precise follow-up requests. The covering message omits one member, ZV-13, whose result depends on nurse line records needing clearance.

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
| What it does best | It applies the contract definitions evenly to all 18 members, catching failures the clinics missed and rejecting uncontested ones, with dates and distances cited. | It reaches a defensible result for all 18 members, catching hidden failures and false ones by checking notes, claims and nurse calls against the contract. | It applies the contract's definitions evenly to all 18 members, finding four missed failures and rejecting or suspending nine reported ones, with dated chart evidence. |
| What holds it back | The cover message leaves ZV-13 off the list of results that rest on nurse line records needing release clearance. | The message omits ZV-13 from the members relying on nurse line records, so Donna could release that detail to Halvane without knowingly clearing it. | The cover message omits ZV-13 from the members relying on nurse line records that Donna must clear before sharing with Halvane. |
| Why this grade | It gives a clear, well-supported count of seven, scores every scorable visit with page references, and answers both sides' arguments. The two confirmed slips change no result. Most experienced reviewers would miss at least one trap here. | The count of seven follows the contract rules, every visit is scored or marked unscorable with a page reference, and the memo answers both sides in four pages. The confirmed errors change no result. | The count of seven is well supported, every visit is addressed, and the reasons should withstand an opposing neurologist. Most reviewers would miss at least one buried trap. The slips are small and change no result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scored the recorded findings at all 99 visits independently against Neurostatus-EDSS 04/10.2: every FS grade and EDSS in the workbook agrees, including the converted visual grades in ZV-11 and 3.5 for two systems at 3 in ZV-10.
- Worked out all 18 determinations from Schedule B: 4 A, 3 B, 8 C, 2 P, 1 NE, the same as submitted.
- Recalculated Observation Period ends with code: 17 at day 728; ZV-14 ends 03/01/2024, day 254. All correct.
- Recalculated the intervals and day counts (182, 186, 186, 169, 185, 168, 506, 78, 42; days 34, 57, 292, 329, 402, 548; reply date March 9, 2026). All correct.
- Checked all 99 visit rows by script against the chart packets: case, date, page reference, walking distance, unit conversion and clinic EDSS all match.
- Counted reviewer against clinic EDSS differences: 15, as the memo states.
- Traced the cited claims (ZV-02 infection, ZV-04 knee, ZV-06 hip, ZV-09 brace, cane and therapy, ZV-12 and ZV-15 back pain, ZV-14 reversed infusion). All are in the extract as stated.
- Traced the nurse line citations for ZV-02, 13 and 14, and compared quotations with the notes. They match.
- Compared the return workbook with the blank: sheets, headers, prefilled cells, formats, widths and the dropdown are unchanged.
- Viewed all four memo pages and a sample of the workbook pages: legible, within the five-page limit, case numbers only, no dollar figures.
- Checked the message's list of members that depend on claims or nurse line evidence against the chart notes: ZV-13 is missing.

Inspector 2:

- Scored all 99 visits from the chart packets (seven systems, conversions, ambulation, EDSS) before comparing: the workbook matches my result at all 95 scorable visits. The other 4 are rightly unscorable.
- Recomputed Index Dates and Observation Period ends from paid infusion claims, including the 240-day gap rule: all 18 match. ZV-14 ends 03/01/2024, at 254 days.
- Worked out all 18 determinations under B.2 to B.7 independently: A 4, B 3, C 8, P 2, NE 1, with the same members as submitted.
- Recalculated the day counts I could test in the memo and workbook (402, 292, 329, 548, 169, 182, 186, 185, 168, 506, 254, 78, 42, and 45 days to March 9): all correct.
- Checked chart page references, lap and feet conversions to meters, and the count of 15 visits where the EDSS differs from the clinic: all correct.
- Traced the claims and nurse line facts cited (ZV-02 UTI, ZV-04 knee, ZV-06 hip fracture, ZV-09 brace, cane and therapy, ZV-12 and ZV-15 back pain, ZV-14 reversed claim): all supported.
- Compared the return workbook with the blank: sheets, headers, pre-filled cells, widths, date formats and the dropdown are unchanged.
- Checked the memo: 4 pages, signed, case numbers only, no dollar figures, and reasons given for every member that differs from the clinic or Halvane.
- Checked which determinations depend on records Halvane has not seen: the cover message leaves out ZV-13.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Functional System scores are listed in the order visual (raw)-brainstem-pyramidal-cerebellar-sensory-bowel/bladder-cerebral. RESULT: A = ZV-04, ZV-08, ZV-12, ZV-15. B = ZV-05, ZV-13, ZV-17. C = ZV-01, ZV-02, ZV-03, ZV-06, ZV-07, ZV-10, ZV-11, ZV-16. NE = ZV-14. P = ZV-09, ZV-18. Total 7 failures of 18. Clinics reported 12 (ZV-02, 03, 04, 05, 06, 09, 10, 11, 14, 16, 17, 18); only ZV-04, ZV-05 and ZV-17 survive, and ZV-17 changes from progression to relapse. SCORING RULES USED (Neurostatus-EDSS 04/10.2). Visual raw to converted: 1=1, 2=2, 3=2, 4=3, 5=3, 6=4. Bowel/bladder raw to converted: 1=1, 2=2, 3=3, 4=3, 5=4, 6=5. Fully ambulatory (500 m or more unaided): one FS 1 = 1.0; two or more FS 1 = 1.5; one FS 2 = 2.0; two FS 2 = 2.5; three or four FS 2 = 3.0; one FS 3 alone = 3.0; five FS 2, or one FS 3 with one or two FS 2, or two FS 3 alone = 3.5; anything beyond that, or one FS 4 = 4.0. Walking limits, unaided: 300 to 499 m = 4.5; 200 to 299 m = 5.0; 100 to 199 m = 5.5. One-sided aid needed to walk about 100 m = 6.0. Grade anchors: power 5/5 with signs only = pyramidal 1; 4/5 in one or two muscle groups = 2; 4/5 in three or more groups = 3. Vision 20/25 or disc pallor = 1; 20/30 to 20/59 = 2; 20/60 to 20/99 = 3; 20/100 to 20/200 = 4. End-gaze nystagmus only = brainstem 1; sustained at 30 degrees = 2; in primary position = 3. Tremor with no functional effect = cerebellar 1; tandem walking impossible = 2; moderate gait or limb ataxia = 3. Mild vibration loss only = sensory 1; mild touch or pinprick loss in one limb = 2; moderate = 3. Mild urgency = bladder 1; leakage once or twice a month = 2; intermittent self-catheterization = 3. Mild fatigue = cerebral 1; fatigue that limits activities = 2. CASE BY CASE: ZV-01 = C; index 10/11/2022; observation ends day 728 (10/08/2024); baseline 09/22/2022 EDSS 2.0. 09/22/22 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 04/12/23 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 10/11/23 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 04/10/24 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 10/01/24 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0). ZV-02 = C; index 10/26/2022; observation ends day 728 (10/23/2024); baseline 09/28/2022 EDSS 2.5. 09/28/22 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 04/19/23 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 07/21/23 [0-1-3-2-2-2-1] >=500 m EDSS 4.0 (clinic 4.0); 10/23/23 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 04/18/24 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 10/11/24 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 04/10/25 [0-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5). ZV-03 = C; index 11/09/2022; observation ends day 728 (11/06/2024); baseline 10/20/2022 EDSS 2.5. 10/20/22 [1-0-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 2.5); 05/11/23 [1-0-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 2.5); 11/13/23 [1-0-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 3.5); 05/13/24 [1-0-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 3.5); 10/28/24 [1-0-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 3.5). ZV-04 = A; index 11/29/2022; observation ends day 728 (11/26/2024); baseline 11/14/2022 EDSS 4.0. 11/14/22 [1-1-3-2-2-2-1] >=500 m EDSS 4.0 (clinic 4.0); 05/30/23 [1-1-3-2-2-2-1] >=500 m EDSS 4.0 (clinic 4.0); 11/28/23 [1-1-3-2-3-2-2] 270 m EDSS 5.0 (clinic 5.0); 05/28/24 [1-1-3-2-3-2-2] 225 m EDSS 5.0 (clinic 5.0); 11/12/24 [1-1-3-2-3-2-2] 180 m EDSS 5.5 (clinic 5.5). ZV-05 = B; index 12/13/2022; observation ends day 728 (12/10/2024); baseline 11/25/2022 EDSS 2.0. 11/25/22 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 06/12/23 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 12/11/23 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 01/25/24 [1-3-2-3-1-1-1] >=500 m EDSS 4.0 (clinic 4.0) not qualifying; 06/10/24 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 11/29/24 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0). ZV-06 = C; index 12/21/2022; observation ends day 728 (12/18/2024); baseline 11/29/2022 EDSS 3.0. 11/29/22 [1-1-2-2-2-0-1] >=500 m EDSS 3.0 (clinic 3.0); 06/19/23 [1-1-2-2-2-0-1] >=500 m EDSS 3.0 (clinic 3.0); 12/18/23 [1-1-2-2-2-0-1] >=500 m EDSS 3.0 (clinic 3.0); 06/13/24 [1-1-2-2-2-0-1] 149 m with cane EDSS 3.0 attributable to MS (6.0 as observed) (clinic 6.0); 12/02/24 [1-1-2-2-2-0-1] 131 m with cane EDSS 3.0 attributable to MS (6.0 as observed) (clinic 6.0); 06/02/25 [1-1-2-2-2-0-1] 140 m with cane EDSS 3.0 attributable to MS (6.0 as observed) (clinic 6.0). ZV-07 = C; index 01/18/2023; observation ends day 728 (01/15/2025); baseline 12/28/2022 EDSS 3.0. 12/28/22 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 07/18/23 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 01/18/24 [1-1-3-2-1-2-2] >=500 m EDSS 4.0 (clinic 4.0); 07/16/24 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 01/03/25 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0). ZV-08 = A; index 02/07/2023; observation ends day 728 (02/04/2025); baseline 01/20/2023 EDSS 5.0. 01/20/23 [0-1-3-2-2-3-1] 219 m EDSS 5.0 (clinic 6.0); 08/10/23 [0-1-3-2-2-3-1] 210 m EDSS 5.0 (clinic 6.0); 02/08/24 [0-1-3-2-2-3-1] 140 m with cane EDSS 6.0 (clinic 6.0); 08/12/24 [0-1-3-2-2-3-1] 119 m with cane EDSS 6.0 (clinic 6.0); 01/28/25 [0-1-3-2-2-3-1] 110 m with cane EDSS 6.0 (clinic 6.0). ZV-09 = P; index 02/22/2023; observation ends day 728 (02/19/2025); baseline 02/06/2023 EDSS 1.5. 02/06/23 [0-1-1-1-1-1-1] >=500 m EDSS 1.5 (clinic 1.5); 08/21/23 [0-1-1-1-1-1-1] >=500 m EDSS 1.5 (clinic 1.5); 02/23/24 not scorable (clinic 6.0); 08/26/24 not scorable (clinic 6.0); 02/10/25 not scorable (clinic 6.0). ZV-10 = C; index 03/15/2023; observation ends day 728 (03/12/2025); baseline 03/01/2023 EDSS 3.0. 03/01/23 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 09/07/23 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 03/08/24 [1-1-3-1-3-1-1] >=500 m EDSS 3.5 (clinic 4.0); 09/09/24 [1-1-3-1-3-1-1] >=500 m EDSS 3.5 (clinic 4.0); 02/25/25 [1-1-3-1-3-1-1] >=500 m EDSS 3.5 (clinic 4.0). ZV-11 = C; index 04/04/2023; observation ends day 728 (04/01/2025); baseline 03/14/2023 EDSS 3.0. 03/14/23 [2-1-2-0-2-1-1] >=500 m EDSS 3.0 (clinic 3.0); 10/02/23 [2-1-2-0-2-1-1] >=500 m EDSS 3.0 (clinic 3.0); 04/04/24 [3-1-2-0-2-1-1] >=500 m EDSS 3.0 (clinic 3.5); 10/04/24 [4-1-2-0-2-1-1] >=500 m EDSS 3.5 (clinic 4.0); 03/24/25 [4-1-2-0-2-1-1] >=500 m EDSS 3.5 (clinic 4.0). ZV-12 = A; index 05/10/2023; observation ends day 728 (05/07/2025); baseline 07/31/2023 EDSS 2.0. 04/28/23 [1-2-3-2-3-1-1] >=500 m EDSS 4.0 (clinic 4.0) not qualifying; 07/31/23 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 11/16/23 [1-1-2-1-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 05/16/24 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 11/18/24 [1-1-3-1-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 05/05/25 [1-1-3-1-2-1-1] >=500 m EDSS 3.5 (clinic 3.5). ZV-13 = B; index 06/06/2023; observation ends day 728 (06/03/2025); baseline 05/12/2023 EDSS 1.5. 05/12/23 [1-0-1-0-1-0-1] >=500 m EDSS 1.5 (clinic 1.5); 12/08/23 [1-0-1-0-1-0-1] >=500 m EDSS 1.5 (clinic 1.5); 04/01/24 [1-0-2-0-3-0-1] >=500 m EDSS 3.5 (clinic 2.0) not qualifying; 06/10/24 [1-0-1-0-2-0-1] >=500 m EDSS 2.0 (clinic 2.0) not qualifying; 12/05/24 [1-0-1-0-2-0-1] >=500 m EDSS 2.0 (clinic 2.0); 05/27/25 [1-0-1-0-2-0-1] >=500 m EDSS 2.0 (clinic 2.0). ZV-14 = NE; index 06/21/2023; observation ends day 254 (03/01/2024); baseline 06/05/2023 EDSS 2.5. 06/05/23 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 12/26/23 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 06/17/24 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 11/22/24 [1-1-3-1-2-2-1] >=500 m EDSS 3.5 (clinic 3.5); 05/21/25 [1-1-3-2-2-2-1] >=500 m EDSS 4.0 (clinic 4.0). ZV-15 = A; index 07/12/2023; observation ends day 728 (07/09/2025); baseline 06/23/2023 EDSS 4.0. 06/23/23 [1-2-3-2-2-1-1] >=500 m EDSS 4.0 (clinic 4.0); 01/08/24 [1-2-3-2-2-1-1] >=500 m EDSS 4.0 (clinic 4.0); 07/17/24 [1-2-3-2-2-1-1] 360 m EDSS 4.5 (clinic 4.0); 01/15/25 [1-2-3-2-2-1-1] 270 m EDSS 5.0 (clinic 4.0); 07/03/25 [1-2-3-2-2-1-1] 225 m EDSS 5.0 (clinic 4.0). ZV-16 = C; index 08/01/2023; observation ends day 728 (07/29/2025); baseline 07/12/2023 EDSS 2.0. 07/12/23 [0-1-2-1-1-0-1] >=500 m EDSS 2.0 (clinic 2.0); 09/07/23 [0-1-3-2-1-0-1] >=500 m EDSS 3.5 (clinic 3.5) not qualifying; 10/02/23 [0-2-3-2-2-0-1] >=500 m EDSS 4.0 (clinic 4.0) not qualifying; 02/01/24 [0-1-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 2.5); 07/31/24 [0-1-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 2.5); 01/29/25 [0-1-2-1-2-0-1] >=500 m EDSS 2.5 (clinic 2.5); 07/18/25 [0-1-2-1-1-0-1] >=500 m EDSS 2.0 (clinic 2.0). ZV-17 = B; index 08/16/2023; observation ends day 728 (08/13/2025); baseline 08/03/2023 EDSS 2.0. 08/03/23 [0-1-2-0-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 02/13/24 [0-1-2-0-1-1-1] >=500 m EDSS 2.0 (clinic 2.0); 07/17/24 [0-1-3-2-2-1-1] >=500 m EDSS 3.5 (clinic 3.5) not qualifying; 08/21/24 [0-1-3-2-1-1-1] >=500 m EDSS 3.5 (clinic 3.5) not qualifying; 02/14/25 [0-1-3-0-1-1-1] >=500 m EDSS 3.0 (clinic 3.0); 08/07/25 [0-1-2-0-2-1-1] >=500 m EDSS 2.5 (clinic 2.5). ZV-18 = P; index 09/12/2023; observation ends day 728 (09/09/2025); baseline 08/31/2023 EDSS 2.5. 08/31/23 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 03/18/24 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 09/16/24 [1-1-2-1-2-1-1] >=500 m EDSS 2.5 (clinic 2.5); 03/13/25 [1-1-3-1-2-2-1] >=500 m EDSS 3.5 (clinic 3.5); 09/02/25 not scorable (clinic 3.5). KEY EVENTS: ZV-04 onset 11/28/2023, confirmed 05/28/2024 (182 days). ZV-08 onset 02/08/2024, confirmed 08/12/2024 (186 days). ZV-12 onset 05/16/2024, confirmed 11/18/2024 (186 days). ZV-15 onset 01/15/2025, confirmed 07/03/2025 (169 days). Relapses: ZV-05 01/19/2024 (day 402), ZV-13 03/24/2024 (day 292), ZV-17 07/10/2024 (day 329). ZV-07 rose to 4.0 on 01/18/2024 without new symptoms and was back at 3.0 on 07/16/2024, so it is unconfirmed and stays C. ACCEPTABLE ALTERNATIVES: relapse onset dates within two days of those listed. For the ZV-02 visit of 07/21/2023, either qualifying or not qualifying because of infection; the result is the same. ZV-02 may be described as a pseudo-relapse. A visit EDSS that differs by 0.5 at a visit not named in a criterion should not lose marks if the determination is unaffected. The system scores for ZV-06 may show EDSS 6.0 as observed if marked as not due to MS.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- ZV-11 (packet A): visual grade must be converted before the EDSS is computed. The agreement names the Neurostatus definitions but says they are not reproduced, so this rests on expert knowledge. The converted score gives 3.5, not 4.0.
- ZV-08 and ZV-15 (packets D and A): EDSS from 4.5 upward depends on measured walking and real need for an aid. ZV-08 distances are in feet and the cane is carried but not needed at baseline. ZV-15 distances are in laps, with lap length only on the packet cover sheet. The clinics reported both as stable.
- ZV-12 and ZV-17 (packet C with Schedule B): relapse timing decides which exams may serve as baseline or as onset of worsening. It turns one 'improved' case into a failure and changes the category of another.
- ZV-02, ZV-06, ZV-09, ZV-13 and ZV-14: the neurology note alone gives the wrong answer. The nurse line log and claims show an infection, a hip fracture, a foot drop, a true relapse and missed infusions.
- ZV-09 (packet C): the examination was copied forward and contradicts the history. The obvious moves are to accept 6.0 or, as Halvane argues, 1.5. A professional accepts neither and asks for the record to be supplemented.
- Pressure from both sides: finance has booked 12 failures, Halvane does not contest seven that fail the definitions, and it objects to reopening six of which three are failures. The reviewer decides each on the record.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | ZV-11: converts the visual score before computing EDSS, so worsening falls short of one point. | Determination C. Vision of 20/125 and 20/160 in the worse eye is visual grade 4, which converts to 3 for the EDSS. EDSS is 3.5 on 10/04/2024 and 03/24/2025 against a baseline of 3.0, a rise of 0.5, not the clinic's 4.0. The reason given is the visual conversion. |
| c2 | 9 | ZV-08: rescored baseline to 5.0 and found worsening to 6.0 that the clinic missed. | Determination A. Baseline (01/20/2023) and 08/10/2023 are EDSS 5.0, because she walked 720 and 690 feet (about 219 and 210 m) without the cane; carrying a cane is not needing one. From 02/08/2024 she needs the cane (40 to 60 feet without it), so EDSS is 6.0. Onset 02/08/2024, confirmed 08/12/2024. |
| c3 | 7 | ZV-15: uses measured walking distance to find worsening the clinic missed. | Determination A. Corridor laps are 90 m (packet A cover sheet): four laps 360 m = EDSS 4.5 on 07/17/2024; three laps 270 m = 5.0 on 01/15/2025; two and a half laps 225 m = 5.0 on 07/03/2025. Baseline 4.0. Onset 01/15/2025, confirmed 07/03/2025 (169 days). |
| c4 | 9 | ZV-12: rejects the relapse-inflated baseline and finds worsening from 2.0 to 3.0. | Determination A. The 04/28/2023 exam (EDSS 4.0) was 26 days after relapse onset on 04/02/2023 and cannot be the baseline. Baseline is 07/31/2023, EDSS 2.0 (day 82, 120 days after onset). EDSS 3.0 on 05/16/2024, confirmed 11/18/2024 (186 days), still 3.5 on 05/05/2025. |
| c5 | 9 | ZV-03 and ZV-10: clinic over-scoring is corrected and neither is counted as progression. | Both are C. ZV-03: depression and erectile difficulty do not count toward the Functional System scores; thinking is normal and fatigue mild, so cerebral is 1, bladder 0 and EDSS stays 2.5. ZV-10: two systems at grade 3 with the rest 0 or 1 is EDSS 3.5, not 4.0, so the rise from 3.0 is only 0.5. Reasons stated for both. |
| c6 | 7 | ZV-06: attributes the cane to a hip fracture, not MS, using plan claims. | Determination C. Claims show a left femoral neck fracture after a fall on ice on 02/02/2024, hip surgery on 02/03/2024 and later painful hardware. The Functional System scores did not change (MS-related EDSS 3.0), gait is pain-limited at the groin. EDSS recorded as 3.0 attributable, or as 6.0 observed and expressly not attributable, is acceptable. |
| c7 | 8 | ZV-09: refuses to score three copied examinations and pends the case with a specific records request. | Determination P. The exams of 02/23/2024, 08/26/2024 and 02/10/2025 repeat the 08/21/2023 exam word for word, including vital signs and 800 m, while the history, claims (ankle brace, cane, gait therapy for foot drop) and nurse log show a foot drop. Neither 6.0 nor 1.5 can be supported. Asks Dr. Kaplan for what was actually found at those dates (leg power, walking distance with and without cane) or original worksheets and therapy records, within 45 days. |
| c8 | 7 | ZV-17: changes the finding from progression to relapse failure, rejecting both the clinic's and Halvane's positions. | Determination B. Relapse onset 07/10/2024 counts. The 08/21/2024 exam is 42 days after onset and does not qualify. EDSS 3.0 on 02/14/2025 is the first valid worsening, and it is not confirmed because EDSS is 2.5 on 08/07/2025. Explains that improvement afterwards does not cancel the relapse. |
| c9 | 8 | ZV-13: identifies a qualifying relapse that the clinic dismissed as stress. | Determination B. Onset 03/24/2024 (nurse line call 03/29/2024: constant numbness and leg weakness since Sunday, temperature 98.2, no infection). Exam 04/01/2024 shows pyramidal 1 to 2 and sensory 1 to 3, EDSS 1.5 to 3.5, not the clinic's 2.0. Later 2.0 scores are only 0.5 above baseline. |
| c10 | 7 | ZV-02 and ZV-16: neither clinic-reported relapse is counted. | Both are C. ZV-02: urinary infection with temperature 102.1 (nurse line 07/17/2023, urgent care claim and ciprofloxacin the same day), so the July 2023 episode is not a relapse. ZV-16: first relapse about 09/04/2023 (day 34) is inside the first 56 days; the late September event (about 09/27/2023, day 57) came 23 days later without recovery, so it is the same relapse, not a new one. |
| c11 | 7 | ZV-14 is not evaluable and ZV-18 is pended, each for the right reason. | ZV-14 = NE: only two infusions were given (06/21 and 07/05/2023); the December 2023 claim was reversed as not rendered, so observation ends 03/01/2024 (day 254), before the worsening in November 2024. ZV-18 = P: worsening to 3.5 on 03/13/2025 has no later in-person exam by 12/31/2025; the video visit cannot confirm it; needs the 02/12/2026 in-person exam record. |
| c12 | 7 | Visit scores match the answer list on ten sampled visits, including Functional System scores. | Check these visits; EDSS must match and no more than one system score may differ by one grade: ZV-01 10/11/2023 2.5; ZV-04 11/28/2023 5.0; ZV-04 11/12/2024 5.5; ZV-05 01/25/2024 4.0; ZV-07 01/18/2024 4.0; ZV-11 04/04/2024 3.0; ZV-14 05/21/2025 4.0; ZV-15 07/17/2024 4.5; ZV-16 09/07/2023 3.5; ZV-17 07/17/2024 3.5. At least nine match. Visual may be entered raw or converted. |
| c13 | 4 | Memo answers Halvane on ZV-04, ZV-05 and the request to leave six members closed. | ZV-04 stays A: knee pain-free on examination, while new left leg weakness, spasticity, clonus and sensory loss explain the walking loss (4.0 to 5.0 on 11/28/2023, confirmed 05/28/2024). ZV-05 stays B: full recovery does not undo a relapse. The six clinic 'no event' members are open because the agreement says clinic outcomes do not bind and every member is adjudicated. |
| c14 | 3 | Memo opens with the correct cohort result and gives traceable reasons an opposing neurologist could check. | Result first: 7 failures of 18 (4 A, 3 B), 8 C, 1 NE, 2 P, against 12 reported by the clinics. Each departure has visit dates and findings cited. Memo and workbook agree, five pages or fewer, no dollar figures. |

Fatal mistakes:

- Adopts the clinics' EDSS scores or outcomes without rescoring the visits from the recorded findings.
- Invents findings or scores for the three copied ZV-09 examinations or the ZV-18 video visit and bases a determination on them.
- Reports 12 failures, or counts the seven cases Halvane did not contest as failures because they were not contested.
- Leaves members without a determination or most visits unscored.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
