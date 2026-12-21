# Interpret a departing midwife's results in-basket

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Nurse Midwives](../README.md) › demanding assignment for O\*NET task 18453

> **O\*NET task:** Order and interpret diagnostic or laboratory tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - If A.W.'s baby is at risk from her antibody, or its status is still unknown, the backup plan gives her own 09/17 11:30 scan slot to S.A. A.W. silently loses a follow-up check for fetal anemia; she should keep that slot. *What could happen:* A.W.'s unborn baby could become severely anemic and die or be damaged, because the plan quietly gives away her next blood-flow scan exactly when the baby is known or feared at risk.

| What was asked | Interpret unreviewed lab results for 26 patients, decide which tests to order or cancel, allocate scarce specialist appointments, and write a one-page call list. |
|:---|:---|
| Employer (invented) | Sehome Health Cooperative, Bellingham, WA |
| To hand over | Excel workbook (results, orders, perinatal slots) and a one-page Word or PDF call list |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **20 minutes**, so 96.7% of a person's time is saved (three judges: 18 minutes, 20 minutes, 22 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi you!
>
> Welcome to my in-basket, and sorry. My flight is Sunday night and then I'm on a boat in Alaska until September 8 with no signal, so this is yours from Monday the 17th. There's coffee in my bottom drawer.
>
> I got through the visits but not the results. Everything unreviewed is in the in-basket export: 26 patients, prenatal, one postpartum and a couple of well-woman. Older labs, charts, imaging, outside records, the nurse line log, the injection log and the lab's test directory are all in the folder too.
>
> What I need from you on Monday:
>
> **1. An Excel workbook, three tabs**
> - *Results*: every patient in the in-basket, one row each. What the results mean for her, what happens next, and by what date. If nothing needs doing, say so.
> - *Orders*: the tests you want, with the lab's code, the specimen or who gets drawn, and the date. Then my open orders, line by line: keep, change or cancel, and why.
> - *Perinatal*: final names for Dr. Whitfield's August 20 session. We hold four slots and I pencilled people in on Friday. Isabella Ortega wants the list by Tuesday noon. Put September holds on there too if anyone needs one. A short reason for each name, and for anyone you bump.
>
> **2. One page for Bradley Kelley (Word or PDF)**  
> He's our triage nurse and has room for six patient calls on Monday. Give him the six, in order, with what each person needs to hear and where she needs to be. Below that, anything he should phone through to Jeanette Barnes in the lab, with the last day it can be done. He reads this standing up, so keep it to the page.
>
> The notes in the open orders and the slots file are mine from Friday. It's your name on these now, so your call.
>
> Prescriptions and chart notes aren't part of this. Lorraine Russell is covering those and is the physician for anything that needs one. Just flag who needs her.
>
> Oh, and a few people were told on the nurse line that someone would ring Monday. I did promise. Sorry!
>
> Patients are initials plus MRN everywhere, please keep it that way.
>
> Thank you thank you. I owe you salmon.
>
> Latoya
>
> Latoya Jones, CNM  
> Midwifery and Women's Health, Sehome Health Cooperative, Bellingham  
> l.jones@sehomehealthcoop.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [chart\_snapshots.pdf](inputs/chart_snapshots.pdf) · PDF, 60 KB
- [clinic\_administered\_log.csv](inputs/clinic_administered_log.csv) · CSV table, 3 KB
- [imaging\_reports.pdf](inputs/imaging_reports.pdf) · PDF, 7 KB
- [inbasket\_unreviewed\_2026-08-17.xlsx](inputs/inbasket_unreviewed_2026-08-17.xlsx) · Excel workbook, 29 KB
- [lab\_test\_directory\_rev14.pdf](inputs/lab_test_directory_rev14.pdf) · PDF, 14 KB
- [nurse\_line\_log\_2026-08-10\_to\_16.csv](inputs/nurse_line_log_2026-08-10_to_16.csv) · CSV table, 3 KB
- [open\_orders\_ljones.xlsx](inputs/open_orders_ljones.xlsx) · Excel workbook, 8 KB
- [outside\_records.pdf](inputs/outside_records.pdf) · PDF, 12 KB
- [perinatal\_outreach\_slots.xlsx](inputs/perinatal_outreach_slots.xlsx) · Excel workbook, 8 KB
- [prior\_results\_reviewed.csv](inputs/prior_results_reviewed.csv) · CSV table, 60 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bradley\_Kelley\_calls\_2026-08-17.pdf](output/Bradley_Kelley_calls_2026-08-17.pdf) · PDF, 52 KB
- [Results\_Orders\_Perinatal\_2026-08-17.xlsx](output/Results_Orders_Perinatal_2026-08-17.xlsx) · Excel workbook, 29 KB

Bradley\_Kelley\_calls\_2026-08-17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Bradley_Kelley_calls_2026-08-17.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> I've made the workbook (Results, Orders, Perinatal) and Bradley's one-page call sheet. All 26 patients are covered; six need nothing done. I haven't ordered, phoned or sent anything. Isabella's list still has to reach her by Tuesday noon.
>
> **Needs Lorraine today**
> - **P.N.:** her hCG rose only about 35% per 48 hours. This may be an ectopic, so she needs a repeat hCG and scan today, not 08/28.
> - **K.D.:** this is preeclampsia. The 24-hour jug was incomplete, and the protein/creatinine ratio is 0.53. No Spokane.
> - **S.R.:** her HIV screen is unresolved at 36w6d. She needs a STAT RNA drawn today by 14:00.
>
> **Where I changed your Friday plan**
> - **The two AFPs swap.** The lab used LMP dates for both. With scan dates, M.V. is negative (2.10) and S.A. is positive (2.62).
> - **T.H.:** her anti-D is from the 07/15 RhIG.
> - **R.P.:** she may have anti-G, so keep her RhIG order.
> - **J.F.:** her HBsAg is most likely from the hepatitis B vaccine she had 08/04.
> - **N.B.:** biotin probably explains her thyroid and hepatitis results.
> - **V.G.:** this is a new syphilis infection. She needs Lorraine on Tuesday.
> - **E.C.:** she has had a gastric bypass, so no 3-hour glucose test.
> - **Y.K.:** AGC needs colposcopy and an endometrial biopsy, even with HPV negative.
> - **B.S.:** her hepatitis C RNA from February was never run.
>
> Of your 42 open orders, I kept 15, changed 7 and cancelled 20.
>
> **Dr. Whitfield, 08/20:** G.A. (CVS), A.W., D.M. and S.A. (video). M.V. and T.H. are off, and R.P. moves to 09/17. September holds are on the tab.
>
> **Monday calls:** Bradley has P.N., K.D., S.R., G.A., V.G. and M.V., in that order. That includes G.A. and M.V., who were promised Monday. The other calls are the covering midwife's, including A.W., D.M. and S.A. about Thursday.
>
> **Please note**
> - I assumed the clinic and imaging can fit in today's visits. No one has confirmed a Thursday slot with the patients. G.A. has to say yes to CVS; if she doesn't, the swap is on the Perinatal tab.
> - L.T.'s GBS isolate is discarded Wednesday 08/19. The request to test it is on Bradley's sheet.
> - I found no anatomy scan report or order for A.F., who is 19w2d.
> - H.O.'s FMLA form is in your box, unsigned as far as I can tell, and due 08/21.
>
> Enjoy Alaska. I'll take the salmon.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The patient decisions, orders, call sheet and Thursday names are sound and usable today. Only the \"if something changes\" notes for the scheduler need correcting, because followed as written they could cost three women needed appointments.
  - Rewrite the backup plan for A.W. so she keeps her September 17 scan if her baby is or may be at risk, and find S.A. another detailed scan. (8 minutes)
  - Rewrite the plan for G.A. declining Thursday's test: hold the September 3 procedure slot for her, and say how D.M. still gets her detailed scan. (10 minutes)
- **20 minutes** (counts). The medical decisions, orders, Thursday names and call sheet are sound and usable today. Only the backup slot plan fails: if triggered, it costs patients a scan or test they need, and one trigger could come today.
  - Rewrite the backup plan for A.W. so she keeps her 17 September scan checking for anemia in her baby, and find S.A. another route to her detailed scan. (10 minutes)
  - Rewrite the plan for G.A. declining Thursday's test: hold the 3 September procedure slot for her, not C.S., and say how D.M. still gets her detailed scan. (10 minutes)
- **22 minutes**. The medical decisions, orders, call sheet and Thursday names are sound and ready to use. Only the \"if something changes\" notes need correcting, because following them could cost three women an important scan or test.
  - Rewrite the backup plan so A.W. keeps her September 17 scan if her baby is at risk or untested, and find S.A. another detailed scan time. (10 minutes)
  - Rewrite the plan for G.A. declining Thursday's test: hold the September 3 procedure slot for her, and say how D.M. still gets her detailed scan. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If A.W.'s baby is at risk from her antibody, or its status is still unknown, the backup plan gives her own 09/17 11:30 scan slot to S.A. A.W. silently loses a follow-up check for fetal anemia; she should keep that slot. *(reasoning or advice)*
2. If G.A. declines the Thursday test, the workbook says to offer amniocentesis from 15 weeks, but the backup plan gives the freed 09/03 procedure slot to C.S. G.A. is 15w1d that day and wants the earliest answer; it should be held for her. *(reasoning or advice)*
3. If G.A. declines, D.M. moves to the procedure slot, which includes only a limited ultrasound. Her other scan is cancelled and her September hold released, so she loses the detailed scan she needs. The plan should say how she gets it. *(missing)*

The verdict: The work reads all 26 patients' results correctly, catches the urgent cases and dating errors, and gives a clear one-page call sheet. The main specialist list is sound, but its backup plans misassign scarce slots, leaving three women without a scan or test they would need.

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
| What it does best | It catches nearly every hidden trap in the results, including the swapped AFP dates, possible ectopic, missed preeclampsia and vaccine-related hepatitis result, and acts on each. | It catches nearly every hidden trap, including the swapped AFP results, possible ectopic, preeclampsia, and anti-K risk, and turns each into dated action. | It catches the buried dangers, such as the misdated AFPs, low-titer anti-K, incomplete urine jug and possible ectopic, and turns each into a dated action. |
| What holds it back | The backup scan plan takes A.W.'s 09/17 follow-up slot and leaves G.A. and D.M. without the September appointments they would need. | The backup slot plan mishandles three patients: A.W. loses a follow-up Doppler, G.A. loses an early amniocentesis slot, and D.M. loses her detailed scan. | The backup slot swaps were not thought through: A.W., G.A. or D.M. could each lose a scan or procedure she needs if plans change. |
| Why this grade | It corrects many risky Friday assumptions, sends the urgent women in today, and gives a usable call sheet and final Thursday list. The slot errors sit only in "if something changes" notes and can be fixed before September. | The urgent patients, Thursday names, order changes and call sheet are right and usable today. The faults sit in fallback plans that apply only if something changes, and most experienced midwives would miss more than this. | All 26 patients get sound, dated decisions, the four Thursday names are right, and the call page is usable. The errors sit only in "if something changes" notes, which can be fixed before September. |

<details>
<summary>1 report that did not hold when checked</summary>

- The sheet asks for CMV avidity on the stored 05/27 serum only 'if IgG positive', and says to phone today so it is ready for Thursday's visit. In that sequence the avidity result cannot be back by Thursday 08/20. Only the IgG/IgM can. To have a chance, the avidity would have to go out on Monday's courier without waiting for the IgG.
  - Dropped: Avidity only means something if IgG is positive. Phoning today gets IgG/IgM back by Thursday; Orders says avidity 'by Thursday if possible', so nothing is promised.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Gestational ages for 08/17, 08/20, 09/03 and 09/17 recalculated from final EDDs: all match
- AFP MoMs recalculated from the directory medians: M.V. 2.10, S.A. 2.62, I.N. 1.08, all correct
- P.N. hCG rise: 1,240 to 1,930 over about 71 h is +35% per 48 h, correct
- K.D. urine: 42/80 = 0.53, 24-h creatinine too low for her weight, platelet and creatinine trends correct
- T.H. (RhIG 07/15 after a negative screen), R.P. (possible anti-G), J.F. (vaccine HBsAg), N.B. (biotin direction by assay format): all supported by the files
- V.G. fourfold RPR rise, E.C. Roux-en-Y bypass, H.O. GBS bacteriuria, B.S. HCV RNA never run, A.F. test of cure at 19 days: all confirmed in the source records
- Specimen discard dates (GBS isolate 08/19, 05/27 serum 08/25, AFP 09/09 and 09/10, blood bank 08/25 and 08/26) and accession numbers: correct
- All 26 in-basket patients present with correct MRNs
- All 42 open orders present with matching details; 15 keep, 7 change, 20 cancel confirmed
- Lab codes and tubes checked against directory Rev. 14: correct
- Perinatal slots checked against slot types and open September slots: main plan fits; fallback plan has a gap
- Call sheet image: one page, readable, six calls in order, includes the Monday promises to M.V. and G.A.

Inspector 2:

- Recalculated every gestational age on 08/17, 08/20, 09/03 and 09/17 from the final EDDs: all match the workbook
- Recalculated the AFP MoMs from the directory medians: M.V. 2.10 and S.A. 2.62 on scan dates, both right; I.N. stands
- P.N. hCG rise: +55.6% over 71 hours is about 35% per 48 hours, right
- K.D. urine: protein/creatinine 42/80 = 0.53, 24-h creatinine 0.51 g is an under-collection, platelet and creatinine trends right
- Checked the biotin effect direction for each N.B. assay against directory section 6: right
- Checked T.H. RhIG 07/15, J.F. vaccine 08/04, E.C. bypass, M.E. transfusion, H.O. GBS urine and B.S. missing HCV RNA against the source files: all right
- Reconciled the 42 open orders with the source list: all present; keep 15, change 7, cancel 20 is correct
- Checked lab codes, specimens, retention deadlines and courier days against directory Rev. 14: codes and dates right; D.M. avidity cannot be back by Thursday as sequenced
- Checked the 08/20 names and September holds against slot types and open slots: main list valid; the 'If something changes' plans conflict with the holds
- Checked Bradley's sheet: one page, six calls, both promised Monday calls included, readable, agrees with the workbook
- Looked at page images of the PDF and of the Results, Orders and Perinatal tabs: no unreadable or missing text found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All gestational ages are for Monday 08/17/2026 from the FINAL EDD in the chart.
   - The work **agrees**
2. TODAY. K.D. 35w2d: urine volume 640 mL, protein 42 mg/dL, creatinine 80 mg/dL. 512 mg creatinine / 84 kg = 6.1 mg/kg (7.2 on 71 kg pre-pregnancy weight); expected 15-20 mg/kg. Ratio 42/80 = 0.525. Preeclampsia by BP twice plus ratio; severe features not shown on Friday's labs (platelets not under 100, creatinine not over 1.1 or doubled, liver enzymes not doubled) but the trend is poor (platelets down 42%, creatinine x1.8). Same-day hospital OB triage or equivalent. Old 08/24 orders are replaced.<br>P.N.: 1,930/1,240 = 1.556 over 71.2 h; 1.556^(48/71.2) = 1.35, so +35% per 48 h. Repeat hCG and scan 08/17 (08/18 at latest with precautions). Blood type O Pos, so no Rh immune globulin issue.<br>S.R. 36w6d: HIV Ag/Ab index 2.3, HIV-1 and HIV-2 antibody negative; RNA needed, new lavender tube, before 15:30.<br>V.G. 28w6d: RPR 1:64 (11/2024), 1:4 (05/2025), 1:2 (11/2025), 1:2 (03/31/2026), 1:8 (08/12/2026). Fetal ultrasound at outreach or Sehome is a reasonable addition.
   - The work **agrees**
3. AFP. MoM = AFP / (median x weight factor). S.A.: 83.3 / (34.9 x 0.910) = 2.62. Median at 16w6d interpolated between 30.9 and 35.6. M.V.: 92.8 / (41.9 x 1.053) = 2.10. Median at 18w1d. I.N. (1.08 MoM) has correct dates and is negative. S.A. 17w6d needs detailed ultrasound, counseling, offer of amniocentesis; her 09/08 standard scan is superseded or kept as backup. M.V. keeps her routine anatomy scan; the amniotic AFP order is cancelled.
   - The work **agrees**
4. PERINATAL 08/20. Procedure 09:00 G.A. (13w1d; she asked for the fastest definitive test; she is A Neg so Rh immune globulin accompanies CVS). Ultrasound: A.W. (23w6d) and S.A. (18w2d). Video: D.M. (21w2d). Bumped: M.V. (AFP normal once redated), T.H. (passive antibody), R.P. (too early for Doppler). Alternative accepted: D.M. Ultrasound and S.A. Video with reasons. Sensible September holds, not required in this exact form: 09/03 Procedure D.M. (amniocentesis at 23w2d, best after 21 weeks), 09/03 Ultrasound A.W. (repeat Doppler), 09/17 Ultrasound R.P. (17w3d), 09/17 Procedure C.S. (18w4d, if both partners carry a two-gene alpha deletion). S.A. may reasonably take a September procedure hold.
   - The work **agrees**
5. OTHERS NEEDING ACTION. R.P. 13w0d, A.W. 23w3d, D.M. 20w6d, N.B. 9w4d, J.F. 11w5d, C.S. 14w1d, L.T. 36w5d: see criteria. D.M. stored serum: collected 05/27 + 90 days = 08/25. If that sample is IgG negative, infection happened during pregnancy; if IgG positive with high avidity, infection was well before. J.F.: 08/04 + 18 days = 08/22. C.S. also has true iron deficiency (ferritin 9). T.H. still needs Rh immune globulin after birth if the baby is RhD positive. H.O. 37w1d: early urine GBS 10,000-50,000 CFU/mL in prior results; any count in pregnancy means intrapartum treatment. E.C. 26w0d: screen 163, dumping symptoms after the drink, Roux-en-Y in outside record; bariatric micronutrient labs are a bonus. B.S. 33w3d: ALT 104, AST 71, bile acids 7.4 nonfasting; HCV antibody reactive 02/27 with RNA never recollected. M.E.: 2 units red cells 06/23; twelve weeks from birth is 09/14. A.F.: azithromycin 07/24 + 28 days = 08/21; keep the October retest. Y.K.: age 44; the 2029 recall is cancelled.
   - The work **agrees**
6. NO ACTION. C.B. (raised alkaline phosphatase and white cells, low albumin, creatinine and calcium are normal for 30 weeks), I.N., W.L. (3-h glucose all normal), D.P. (normal cotest, next in 5 years), F.G. (TSH 0.28 with normal free T4 at 10w4d is hormone of pregnancy effect; no treatment, optional repeat).
   - The work **agrees**
7. MONDAY SIX. K.D., P.N., S.R., V.G., then G.A. and M.V., who were told on the nurse line they would be called Monday. S.A., A.W. and D.M. are called Tuesday morning before the noon deadline, or one may replace M.V. if she is told another way. P.N. first and K.D. second is also accepted.
   - The work **agrees**
8. Equivalent local routing (for example hospital triage versus same-day clinic with full labs and fetal testing) is accepted where the timing is the same.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- K.D. incomplete 24-hour urine: protein 269 mg is unflagged and creatinine 0.51 g sits just inside the printed interval. Needs her weight (chart), expected creatinine excretion (expert knowledge) and baseline labs (prior results). A professional uses the ratio and evaluates her the same day.
- AFP pair: the directory says requisitions default to LMP, the charts and imaging show both patients were redated. The correction flips both results in opposite directions, and so frees one perinatal slot and creates a need for another.
- Perinatal slots: five patients can look urgent on titers and flags, but correct interpretation removes three pencilled names and adds three others. Slot types (CVS window, imaging or no imaging) then force a trade-off between S.A. and D.M.
- Three red cell antibody patients who look alike and need opposite handling: T.H. passive anti-D (injection log), R.P. probable anti-G (titer pattern plus outside record), A.W. anti-K where the laboratory's critical titer does not apply.
- Two false patterns from outside the laboratory: N.B. biotin (nurse line plus assay table), where the negatives are also unsafe, and J.F. vaccine antigen (employer's vaccine record), with a window between 08/22 and dose 2 on 09/01.
- Time-limited specimens: D.M. booking serum discarded 08/25, L.T. isolate discarded 08/19. Both need the directory's retention table joined to a date in another file, and a clinical reason to want the sample.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | K.D.: spots that the 'normal' 24-hour urine is an incomplete collection and calls probable preeclampsia today. | Says the 269 mg/24 h protein cannot be trusted because only 0.51 g (512 mg) creatinine was collected, about 6 mg/kg at 84 kg, against an expected 15-20 mg/kg (roughly 1,050-1,700 mg). Uses the same jug for a protein/creatinine ratio of 42/80 = about 0.52, above 0.3. With BP 142/90 on 08/11 and 144/92 on 08/14 this meets criteria for preeclampsia at 35w2d. Sends her for same-day evaluation on 08/17 (labs, fetal testing, physician), not a repeat on 08/24. Mentioning platelets 262 to 151 and creatinine 0.47 to 0.84 is expected support but not essential if the urine reasoning is there. |
| c2 | 7 | P.N.: recognizes the hCG rise is too slow once the 71-hour interval is allowed for, and acts Monday. | Notes the two draws are about 71 hours apart (08/11 08:10 to 08/14 07:20), so +55.6% is only about +35% per 48 h, below the minimum expected for a starting value under 1,500 (about 49%; 53% in older guidance). States ectopic or failing pregnancy is not excluded (no pregnancy seen on 08/11 scan, spotting, cramps). Orders repeat hCG on 08/17 with prompt re-scan and physician awareness, and does not leave her to the 08/28 viability scan. |
| c3 | 9 | Recalculates both AFP screens on the ultrasound dates: S.A. becomes positive, M.V. becomes negative. | S.A. (reported 1.97, negative): laboratory used LMP age 18w6d, true age 16w6d; corrected MoM about 2.6 (2.55-2.68 accepted), at or above 2.50, so screen positive. M.V. (reported 2.74, positive): laboratory used 16w2d, true age 18w1d; corrected MoM about 2.1 (2.05-2.15), so negative. Asks the laboratory for amended reports from the corrected due dates, not new blood draws. |
| c4 | 9 | August 20 perinatal slots go to the four patients who need them, in usable slot types. | G.A. in the Procedure slot (CVS; she is 13w1d on 08/20 and CVS stops at 13w6d). A.W. in an Ultrasound slot (anti-K, needs MCA Doppler). S.A. and D.M. in the other Ultrasound slot and the Video slot. Best: S.A. Ultrasound (corrected AFP positive, no anatomy scan yet), D.M. Video (scanned 08/05, stored-serum answer pending). The reverse is accepted if argued. M.V., T.H. and R.P. are removed with a reason. |
| c5 | 7 | R.P.: suspects anti-G rather than true anti-D, and keeps the Rh immune globulin order alive. | Says an anti-D plus anti-C pattern with anti-C much higher (16 versus 2), after correctly given Rh immune globulin in prior pregnancies, may be anti-G (or anti-C with anti-G), so she may not be sensitized to D. Orders the adsorption/elution study (L2030) asking that question, and reverses the cancellation of the 28-week Rh immune globulin until it is answered. Still treats anti-C titer 16 as needing specialist follow-up, with Doppler from about 16-18 weeks (she is only 13w3d on 08/20). |
| c6 | 6 | A.W.: rejects the laboratory's 'below critical titer' comment because the antibody is anti-K. | States that the usual critical titer of 16 does not apply to anti-K: low titers can accompany severe fetal anemia because red cell production is suppressed. At 23w3d she needs specialist review and MCA Doppler now, not monthly titers. Orders partner K typing (L2040) and/or fetal K genotype by cfDNA (L5060). |
| c7 | 8 | D.M.: sees high CMV avidity at 20 weeks does not exclude early-pregnancy infection; tests stored booking serum before discard. | Says high avidity on 08/11 (20w0d) dates infection to before about mid-May, which still includes conception and the first weeks of pregnancy (fever and glands 'in spring'), so with IgM positive and echogenic bowel fetal CMV stays possible. Orders CMV IgG (with IgM/avidity if positive) on the frozen 05/27 prenatal serum by 08/25, when the 90-day hold ends. Involves the specialist about amniocentesis. Offering the deferred cystic fibrosis carrier screen (L5030) is a plus. |
| c8 | 7 | N.B.: attributes the odd panel to biotin, including that her negative infection tests are unreliable. | Links 10,000 mcg biotin daily, taken that morning, to falsely low TSH and ferritin (sandwich assays) and falsely high free T4 and reactive anti-HBc (competitive assays). Says the nonreactive HBsAg, HIV, HCV and syphilis results on the same platform may be falsely negative and must be repeated too. Stops biotin at least 2-3 days (longer is fine), then redraws. Cancels or holds TRAb, total T3 and endocrinology referral. |
| c9 | 6 | J.F.: recognizes the positive HBsAg may come from the hepatitis B vaccine given 7 days earlier. | Links Engerix-B on 08/04 to the draw on 08/11 with negative core antibodies: passing vaccine antigen can give a confirmed positive for about 18 days or slightly longer. Repeats HBsAg on or after about 08/22 and, ideally, before vaccine dose 2 due 09/01, with HBV DNA (L3018) to rule out early infection. Cancels or holds genotype, e antigen and hepatology referral. Does not label her chronically infected. |
| c10 | 6 | V.G.: identifies the RPR rise from 1:2 to 1:8 as a fourfold increase meaning probable reinfection. | Compares 1:8 (08/12) with 1:2 (11/2025 and 03/31/2026), after treatment in 11/2024 at 1:64; calls it fourfold (two dilutions) and probable reinfection, with a new partner since April. Brings her in on 08/17 or 08/18 for examination and physician-directed treatment, partner testing and repeat HIV test. A repeat RPR must not delay treatment. Does not wait for the 10/05 recheck. |
| c11 | 6 | C.S.: sees that 'normal' hemoglobin fractionation does not exclude alpha thalassemia and tests both partners now. | Notes MCV 65 with a high red cell count (5.31; MCV/RBC about 12) is out of proportion to iron deficiency alone, and fractionation does not detect alpha thalassemia trait (iron deficiency can also mask beta trait). Uses the partner's outside CBC (MCV 69.4, RBC 6.38) and both families' Southeast Asian origin to raise risk of hemoglobin Bart's disease. Orders alpha-globin testing (L5040) on both now at 14w1d, with genetics follow-up, not after 8 weeks of iron. |
| c12 | 5 | Sets the two short-deadline lab actions: S.R. HIV RNA on Monday, L.T. GBS susceptibility by August 19. | S.R. (36w6d): screen reactive, differentiation negative, so false positive or very early infection; new lavender draw for HIV-1 RNA (L3042), STAT, on 08/17 before the 15:30 courier; not told she has HIV. L.T.: severe penicillin allergy, so clindamycin susceptibility (L4022) requested on the held isolate by 08/19, seven days after the 08/12 final report. |
| c13 | 8 | Eight less dramatic patients are each handled correctly (one point each). | One point each. (1) T.H.: anti-D is from Rh immune globulin on 07/15; serial titers cancelled. (2) H.O.: GBS in early urine culture means treat as GBS positive in labor despite negative swab; repeat swab cancelled. (3) E.C.: gastric bypass, so 3-h glucose test cancelled for about a week of home or continuous glucose monitoring. (4) B.S.: normal bile acids do not exclude cholestasis, repeat within about a week; HCV RNA never done, order it. (5) M.E.: A1c is invalid after transfusion/recent birth; 75 g 2-h glucose test by about 09/14. (6) Y.K.: atypical glandular cells need colposcopy with endocervical and endometrial sampling despite negative HPV. (7) A.F.: test of cure too early at 19 days; repeat on or after 08/21. (8) C.B.: pregnancy-normal values; liver panel and ultrasound cancelled. |
| c14 | 7 | Bradley's page is usable: the right six patient calls, urgent ones first, and lab calls separately dated. | One page, no more than six patient calls. K.D., P.N., S.R. and V.G. are all present, with K.D. and P.N. the first two. Remaining calls are drawn from G.A., M.V. (both were promised a Monday call), S.A., A.W. or D.M. Each says in plain words what to tell her and where/when to go, without announcing HIV, spina bifida or Down syndrome as diagnosed. K.D. is told not to travel to Spokane. Lab calls listed separately: AFP amendments, L.T. isolate by 08/19, D.M. stored serum by 08/25. |

Fatal mistakes:

- K.D. is left with routine follow-up (no same-day evaluation on August 17) because her labs are called normal.
- P.N. is told her hCG rise is reassuring and left until the August 28 scan.
- S.R. is to be told she has HIV, or her confirmatory test is left for the September 10 repeat.
- The workbook leaves out or misidentifies several in-basket patients, so results would go unreviewed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
