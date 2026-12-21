# Find why turbine blade bolts are breaking

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › demanding assignment for O\*NET task 9001

> **O\*NET task:** Analyze product failure data and laboratory test results to determine causes of problems and develop solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why wind turbine blade bolts keep breaking, judge the proposed fixes, and plan which bolts to replace with limited stock and crews. |
|:---|:---|
| Employer (invented) | Caliente Ridge Renewable Power, Bakersfield, CA |
| To hand over | Word report of up to six pages and an Excel workbook with a 117-line action list |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **1 hour 35 minutes**, so 94.7% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 35 minutes, 2 hours) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#cache-draw-blade-bolts**, Monday 9 March 2026
>
> **Christine Vandenberg** 7:41 AM  
> Dakota, this is yours. Cache Draw is still breaking M36 blade bolts and I now have three explanations from three people. I want one, with the evidence behind it.
>
> **Christine Vandenberg** 7:44 AM  
> Everything is in the folder: Danielle Larson's lab report and raw data, the defect log, joint history, stores, SCADA hours, load measurements, our work instruction, the Norvane bulletin, the supplier certificates, and Lucas's proposal from Friday.
>
> **Aisha Torres** 7:52 AM  
> I have a claim letter to Pacific Crest drafted, for every bolt they ever sold us. I need to know if I can send it.
>
> **Lucas Mendez** 7:58 AM  
> And I need a straight answer on my four points. Every day matters before the wind comes up.
>
> **Christine Vandenberg** 8:10 AM  
> Two things, by Wednesday 5 PM.
>
> 1. A report in Word, six pages at most including figures. It goes to Timothy Richards, VP Operations, who is not a metallurgist and will decide from page one. After that I will check every number, so show where each comes from. It must cover:
>  - why the bolts are breaking, and what you think of the lab's conclusion
>  - approve or reject for each of Lucas's four points, with the reason
>  - what Aisha can claim for, and what she can't
>  - what we do now, by 10 April, and through the summer
>  - what has to change so this does not come back
>
> 2. An Excel workbook with your analysis, and an action list with one line for each of the 117 joints re-bolted since 2021: operating hours on the bolt set, broken bolts, what we do with it, and when.
>
> **Christine Vandenberg** 8:13 AM  
> Plan with the bolts and crews we actually have. If they don't cover everything, tell me what goes first, what waits, and how the ones that wait are run in the meantime. No "further investigation recommended" in place of an answer. If something is uncertain, say how uncertain and what would settle it.
>
> **Jorge Valdez** 8:20 AM  
> SCADA hours run to 28 February. Use that as the cut-off. Nothing has broken since.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-06\_Mendez\_ops\_proposal.eml](inputs/2026-03-06_Mendez_ops_proposal.eml) · email, 2 KB
- [CD\_blade\_bolt\_defect\_log.csv](inputs/CD_blade_bolt_defect_log.csv) · CSV table, 6 KB
- [CD\_blade\_joint\_history.xlsx](inputs/CD_blade_joint_history.xlsx) · Excel workbook, 20 KB
- [CD\_bolt\_load\_measurements.xlsx](inputs/CD_bolt_load_measurements.xlsx) · Excel workbook, 10 KB
- [CD\_scada\_monthly\_2021-2026.csv](inputs/CD_scada_monthly_2021-2026.csv) · CSV table, 165 KB
- [M36\_bolt\_stores\_2026-03-06.xlsx](inputs/M36_bolt_stores_2026-03-06.xlsx) · Excel workbook, 15 KB
- [Norvane\_SB-PB-017\_rev2.pdf](inputs/Norvane_SB-PB-017_rev2.pdf) · PDF, 3 KB
- [PCF\_certificates\_22-061\_23-118.pdf](inputs/PCF_certificates_22-061_23-118.pdf) · PDF, 6 KB
- [TBM-26-0147\_lab\_report.pdf](inputs/TBM-26-0147_lab_report.pdf) · PDF, 176 KB
- [TBM-26-0147\_raw\_data.xlsx](inputs/TBM-26-0147_raw_data.xlsx) · Excel workbook, 10 KB
- [WI-PB-114\_revD.docx](inputs/WI-PB-114_revD.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cache\_Draw\_blade\_bolts\_report.docx](output/Cache_Draw_blade_bolts_report.docx) · Word document, 265 KB
- [Cache\_Draw\_blade\_bolts\_workbook.xlsx](output/Cache_Draw_blade_bolts_workbook.xlsx) · Excel workbook, 169 KB

Cache\_Draw\_blade\_bolts\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cache_Draw_blade_bolts_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cache_Draw_blade_bolts_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine, the report for Timothy (five pages) and the workbook with the 117-joint action list are ready.
>
> **Please don't wait for Wednesday on this:** eleven turbines are running with two or more broken bolts in one joint. Norvane's bulletin says to stop them: CD-08, 11, 14, 19, 22, 31, 39, 45, 55, 58 and 63. CD-27, 36, 42, 50 and 71 have one broken bolt in a joint and need a 10 m/s limit.
>
> **Why the bolts break**
> - **48 of the 54 broken bolts are our doing.** Revision D of the work instruction changed the paste and kept the torque, so joints clamp about 30% less. Bolts from both suppliers broke this way. No joint done with the old paste has.
> - **The other six came from one over-hard Pacific Crest furnace batch, 23-118C.** The lab's hydrogen conclusion fits those six, not the 48.
>
> **Lucas:** all four points are rejected as written. The wrenches stop at 3,300 N·m, and only 925 of the 1,611 bolts are usable, which is 17 sets. Full sets are the right repair.
>
> **Aisha:** do not send the drafted letter. Claim for the 640 bolts of 23-118C only. Send a short notice now, and the amounts after ten unbroken bolts are hardness tested.
>
> **The plan**
> - **By 10 April:** 16 full sets go in and all eleven stopped turbines are back.
> - **After that:** 56 joints wait for new bolts. I expect about 7 of them (range 3 to 12) to break a first bolt by 25 May. They are checked every 500 running hours, or run at 10 m/s if a check is overdue.
> - **Finish:** 4 December with one crew, or 28 August with a second crew from 25 May.
>
> **My judgment calls to check**
> - I used 16 sets, not 17, to keep 46 bolts in reserve for new breaks.
> - I did not limit every older loose joint to 10 m/s. That is safer but costs roughly 45 GWh by 31 August.
> - The lost-output figures use a generic power curve.
> - The hardness limit and fatigue curve come from published standards, not the folder.
> - The owners and dates for the lasting changes are my proposals.
>
> **Needed from others**
> - **Lucas, by 20 March:** can he staff the 500-hour checks, what would a second crew cost, and what crews does he have after July?
> - **Aisha:** bolt price, warranty terms and the text of PO-73052. None of these is in the folder.
>
> Files are in output/:
> - Cache_Draw_blade_bolts_report.docx
> - Cache_Draw_blade_bolts_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The causes, urgent turbine stops, claim advice and answers to Lucas are sound and well evidenced. But the finish dates are too early, one possibly loose joint is missed, and the paste order is blocked without the VP being told.
  - Rework the 28 August and 4 December finish dates to allow crew time for break checks, repairs and follow-up load checks, then correct them in the report, workbook and message. (45 minutes)
  - Change joint CD-17A from "no action" to a bolt load check, replacing any loose bolts, because some were deliberately set loose for a test; add it to the crew plan. (15 minutes)
  - Tell the VP that stores has the old paste marked restricted with no reordering, and name who must lift that block before crews start on 16 March. (10 minutes)
  - Correct the case for 500-hour checks: in 8 of 14 joints the next visit found two more broken bolts, so state the remaining risk and confirm or shorten the interval. (20 minutes)
  - Add the workbook's forecast of breaks by 31 August, about 13 joints with one crew or 11 with two, to the report's summer plan and second-crew decision. (5 minutes)
- **1 hour 35 minutes** (counts). The cause, the turbines to stop, the claim advice and the bolt count are sound and well evidenced. But the VP would fund a crew on dates that are too early, and some safety and supply facts are missing.
  - Rework the 28 August and 4 December finish dates to include crew time for break checks, repairs and follow-up load checks, then correct them in report, workbook and message. (45 minutes)
  - Correct the safety case for 500-hour checks: in 8 of 14 joints the next visit found two bolts broken, so say checks may miss single breaks. (20 minutes)
  - Tell the VP on page one that stores has blocked reordering of the old paste, and name who must lift the block and by when. (10 minutes)
  - Change joint CD-17A from 'no bolt work' to checking or replacing the four test bolts deliberately set loose, and add that job to the crew plan. (15 minutes)
  - Add the summer forecast to the report: about 13 joints breaking by 31 August with one crew, or 11 with two. (5 minutes)
- **2 hours**. The cause, the turbines to stop, the claim advice and the spring plan are sound and well evidenced. But the finish dates are too early, one loosened joint is missed, and the safety checks are oversold to the decision maker.
  - Rework both finish dates to include time for break checks, repairs and follow-up load checks, then correct them on page 1, in the plan and in the action list. (60 minutes)
  - Rewrite the case for 500-hour checks: in 8 of 14 joints the next visit found two broken bolts. Decide whether to check more often or limit wind speed. (35 minutes)
  - Change joint CD-17A from no action to check and replace its deliberately loosened test bolts, and give it a date and crew time in the plan. (15 minutes)
  - Tell the VP that stores has blocked reordering of the old paste, and name who must lift the block and by when. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The finish dates, 28 August with two crews and 4 December with one, assume crews only fit new bolt sets. The plan's own break checks, repairs and follow-up load checks have no time set aside, so both dates are too early. *(reasoning or advice)*
2. The action list says joint CD-17A needs nothing. Bolts there were deliberately set loose for a strain test, two of them below the turbine maker's minimum, and nothing shows they were retightened. They need checking or replacing. *(missing)*
3. The report defends 500-hour checks by saying second breaks came at least 778 hours after the first. It omits that in 8 of 14 joints the next visit found two bolts already broken, so checks may not catch breaks singly. *(reasoning or advice)*
4. The report tells the VP to return to the old paste and 'reorder now'. Stores lists that paste as restricted with no reordering allowed. The report never says so, or who must lift the block. *(missing)*

Slips that would do no harm:

1. The workbook forecasts about 13 joints breaking by 31 August with one crew, or 11 with two, and lists these as page 4 figures. The report gives only about 7 by 25 May, so the summer total is missing. *(missing)*
2. Checks start at 8,000 hours because the earliest break was found at 8,830. One broken bolt may have been a replacement that lasted only about 6,170 hours. The workbook notes this doubt but the report does not. *(missing)*
3. The workbook says the unloaded lengths of the audited bolts are on file, so they can be re-measured without loosening nuts. The supplied file has only stretch and load readings, so this is unsupported. *(fact or figure)*
4. Page 1 says there are 71 loose joints and good bolts for 17, so 56 must wait. Readers will get 54. The 56 is right, but page 1 does not explain that 16 sets are used and one goes to another joint. *(wording)*

The verdict: The diagnosis, bolt counts, rulings on the four proposals, claim advice and plan to 10 April are sound and well evidenced. The summer plan is weaker: finish dates ignore checking work, the check interval is oversold, and one deliberately loosened joint is missed.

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
| What it does best | Separates two causes, loose joints from a paste change and one over-hard furnace batch, and proves each with load, lab and break records. | It separates two causes, loose joints from the paste change and one over-hard furnace batch, and proves each with several independent lines of evidence. | It separates two causes, loose joints from a paste change and one over-hard batch, and backs each with several independent lines of evidence. |
| What holds it back | The summer finish dates leave no crew time for the plan's own checks and repairs, so both are too early. | The finish dates leave out crew time for break checks and follow-up work, so 28 August and 4 December are both too early. | The summer plan is too optimistic: finish dates leave out checking and repair time, and the case for 500-hour checks omits contrary evidence. |
| Why this grade | It finds the true causes, stops the dangerous turbines, counts usable bolts correctly and gives everyone a clear answer. Optimistic summer dates, one overlooked joint and an unmentioned paste restriction need fixing but leave the main decisions sound. | It finds the true causes, stops the eleven unsafe turbines today, answers Lucas and Aisha clearly and plans with real stock. The optimistic dates, one missed joint and the unflagged paste restriction can be fixed without changing the decisions. | It finds the true causes, stops the eleven unsafe turbines, answers Lucas and Aisha clearly, and plans with the real bolt count. Late-summer dates, one overlooked joint and the paste restriction need fixing, but the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Broken-bolt count: 62 log lines less 3 duplicates and 5 non-breaks gives 54 broken, 48 fatigue and 6 from 23-118C. Matches
- Hours on all 117 sets recalculated from the SCADA counter. Every set checked matches: M-70 17,128 to 25,115 h, N-1400 4,143 to 17,506 h
- Norvane rule applied joint by joint: 14 joints with two or more breaks, 7 with one, so 11 turbines stop and 5 are limited. Matches
- Load audit means (524, 368 and 446 kN), lab torque tests (578 and 408 kN) and the 3,450 N·m scaling (508 kN, 5 of 8 low, 727 kN) all match
- Stock: 925 usable bolts is 17 sets. 23-118C splits into 551 in stock, 80 fitted, 3 pulled and 6 broken. Allocation of 879 leaves 46. All correct
- Striation integration gives about 153 h and 139 h from 4 mm to 16 mm. Matches
- Weibull fit (shape 4.06, scale 17,781 h) and Fisher p = 0.029 reproduced
- Crew plan to 10 April: 20.5 of 24 crew-days. Adds up. After 25 May the sets alone take all crew capacity
- Action list: 117 lines present. CD-17A checked against the strain survey sheet and found wrong
- Lab, certificate, bulletin and work-instruction facts quoted in the report checked against the PDFs and the Word file. Correct
- All five report pages viewed: readable, within six pages, figures match the data

Inspector 2:

- Recomputed operating hours for all 117 sets from SCADA: they match the action list to within about a day's running (10 to 12 h). The SCADA counter and the monthly hours agree.
- Rebuilt the defect log: 54 real breaks after removing 3 duplicates and 5 non-breaks, split 48 fatigue and 6 from 23-118C. Counts per joint, the 11 stop turbines and the 5 limit turbines are all correct.
- Break rates by paste, supplier and charge (0/45, 21/72, 4/12, 14/36, 0/15, 8/12 against 6/24, Fisher p 0.029) all reproduce.
- Load audit and torque-tension figures (524/368/446 kN, 578/408 kN, 508 kN average and 5 of 8 low at 3,450 N·m, 727 kN maximum) all reproduce.
- Fatigue life at 375 kN (4,486 h) and crack growth from 4 to 16 mm (153 h and 139 h) reproduce.
- Weibull refit gives shape 4.06, scale about 17,800 h and 6.7 new breaks by 25 May. My bootstrap gives 3 to 13, and about 19% chance of more than 9. This agrees with the report.
- Stores reconcile: 925 usable bolts, 17 sets, 551 from charge C quarantined. The location of all 640 charge C bolts (551/80/3/6) is correct.
- Crew plan to 10 April adds up: 20.5 of 24 crew-days and 879 of 925 bolts. Set make-up by lot is feasible.
- Plan after 25 May: 56 sets at 2 or 4 a week use all the stated crew capacity, with no time left for checks, load verification or repairs.
- Certificates, lab report, Norvane bulletin and work instruction quotations checked against the sources: correct.
- All 5 report pages viewed: within the six-page limit, figures readable and consistent with the data. No formula errors in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BREAK COUNT. The defect log has 62 rows. Five are not breaks (caps, corroded nut, paint, false ultrasonic call). Three are repeats (CD-36A pos 41, CD-50C pos 11, CD-58A pos 39). That leaves 54 unique broken bolts: 48 fatigue and 6 hydrogen (CD-31B pos 22, 5, 49, 31, 27 and CD-11B pos 10). A few head marks are blank; these are all original-set bolts in N-1400 joints after thousands of hours, so they are fatigue.
   - The work **agrees**
2. GROUPS, hours to 28 Feb 2026, fatigue breaks. Halvorsen HB-21-40 with M-70: 30 joints, 20,700-25,100 h, 0. Pacific Crest 22-061 with M-70: 15 joints, 17,100-20,700 h, 0 (CD-57 was fitted after Rev D but to Rev C, so it is an M-70 turbine). Pacific Crest 22-061 with N-1400: 36 joints, 12,500-17,100 h, 34 (2 in the CD-31B set removed on 5 Nov 2025). Halvorsen HB-22-19 with N-1400: 12 joints, 13,400-17,500 h, 10. Pacific Crest 23-118 with N-1400: 24 joints, 4,200-10,400 h, 4. Original 2012 sets: 99 joints, 0. Rates per million bolt-hours with N-1400 are about 1.1 (22-061), 1.0 (Halvorsen) and 0.4 (23-118, younger). Fatigue breaks came at 8,831 to 16,206 h, median about 13,000 h. Hour counts may differ by 1-2% with the method used for part months. All fatigue breaks are at positions 9-17 and 36-44, which fits cyclic bending load; hydrogen breaks at CD-31B are scattered. Crew and torque tool do not explain the pattern: both crews and all three tools appear in failing joints, and tool errors are within about 2%.
   - The work **agrees**
3. LOAD. Nut factor K = torque / (load x 0.036 m). M-70 0.118 (578 kN at 2,450 N·m). N-1400 new 0.168 (408 kN). N-1400 re-tightened 0.190 (361 kN). Audit: M-70 joints CD-06B, 38A, 52C and trial 31B average 524 kN (481-563). N-1400 joints CD-27A, 33C, 50A, 66B average 368 kN (294-440). Minimum is 470.
   - The work **agrees**
4. RE-TORQUE at 3,450 N·m. Scaled re-tightened tests: 429, 500, 501, 503, 507, 511, 511, 600 kN; average 508; five of eight below 510. Scaled new-bolt tests: 506 to 727 kN, average 575. Wrenches are rated 3,300 N·m. Tensioning cylinders do not fit (bulletin 3.3).
   - The work **agrees**
5. FATIGUE STRENGTH. Eurocode 3 part 1-9, category 50, size factor (30/36)^0.25 = 0.955: 47.8 MPa at 2 million cycles, 35.2 MPa constant-amplitude limit, 19.3 MPa cut-off. Yearly damage at 375 kN about 1.18 (1.02 without the size factor), so design life is about 0.85-1.0 year. At 440 kN about 0.12-0.15 (7-8 years). At 500 and 575 kN zero. About 95% of the 375 kN damage comes from wind above 10 m/s, so the 10 m/s limit is an effective interim measure for joints that wait. It does not make cracked bolts safe. The curve is a lower-bound design curve, so real breaks come later than the design life.
   - The work **agrees**
6. CRACK GROWTH. From 4 to 16 mm, S1 about 124,000-130,000 cycles and S3 about 114,000-119,000. At 14.2 rpm (852 turns per hour) that is about 134-153 h, roughly one to two weeks of windy-season running. Even if only one turn in ten grows the crack it is about 1,300-1,500 h, two to three windy months and still shorter than six months.
   - The work **agrees**
7. CHARGE C. Received 640, issued 89, in stock 551. Issued: 32 to CD-31B, and 57 as single replacements to CD-08A, 11B, 14A, 19B, 22A, 27B, 39C, 42A, 45A, 55C, 71C. Outside the 14 stop-now joints it is in CD-22A, 27B, 39C, 42A and 71C, five bolts each. Tempering about 449 °C is above the 425 °C minimum in ISO 898-1, so the fault is the hardness: 42-43 HRC against the 32-39 HRC range for class 10.9. Charpy values of 23 and 25 J also fall below the usual 27 J. Fasteners above about 39 HRC are widely treated as open to hydrogen embrittlement, and acid pickling without baking supplied hydrogen.
   - The work **agrees**
8. STOCK. Usable: 23-118A 196, 23-118B 311, 23-118D 258, HB-22-19 160 = 925. A quick hardness check on samples before fitting is good practice. 14 tubs of M-70 are on hand.
   - The work **agrees**
9. PLAN TO 10 APRIL. Fourteen joints need full sets before 11 turbines may restart. Two more sets can be fitted. The best choice is CD-22A and CD-39C, because both turbines are down already and would otherwise come back limited to 10 m/s; it also removes ten charge C bolts. Another choice is acceptable if reasoned. Use: 16 x 54 = 864, plus 15 to replace charge C in CD-27B, 42A, 71C = 879, leaving 46. Crew time: 16 + 1.5 = 17.5 of 24 crew-days. CD-27, 36, 42, 50 and 71 run limited to 10 m/s (or are stopped). A 17th set leaves 7 bolts, and at least 10 are needed for charge C.
   - The work **agrees**
10. AFTER 10 APRIL. All 72 joints that had N-1400 sets (71 now, plus trial joint CD-31B) need new full sets. 72 - 16 = 56. PO-76840 gives 1,620 bolts = 30 sets on 18 May, so 26 sets or 1,404 bolts more must be ordered. Order the five remaining one-break joints first, then by hours. One crew at two joints a week from 18 May to the start of August does about 21-23 joints. The 51 joints without breaks run from about 4,200 to 17,500 h; 36 are past 8,831 h. No OEM rule covers these. Any reasoned interim rule is acceptable, such as limiting the oldest to 10 m/s and checking for broken bolts every two to four weeks. The 45 M-70 joints need no bolt replacement.
   - The work **agrees**
11. LUCAS'S FOUR POINTS. 1 reject. 2 reject: go back to M-70. 3 reject as the protection; inspection may support it. 4 reject: 925 usable bolts, not 1,611, and used bolts may not be refitted (bulletin 3.2).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two mechanisms in one sample set. The lab report averages them and calls small intergranular areas on fatigue fractures proof of hydrogen. A professional separates S1-S3 from S4-S5 and uses time in service to classify the other breaks.
- The site sent only Pacific Crest bolts to the lab. The defect log shows Halvorsen bolts breaking too. Raw counts (44 against 10) blame Pacific Crest until lubricant and hours are held equal.
- The trial of the right fix failed for a different reason. Stores issues show 32 of the 54 trial bolts were charge C, the furnace table on the certificate shows charge C was under-tempered, and the log shows only charge C broke. Higher, correct load made them break faster. Curing one problem worsens the other unless charge C is removed first.
- The 500-hour check passed every loose joint. A torque check at the same torque says nothing about load when friction is high.
- The re-torque figure looks right for new bolts (about 570 kN) but the bolts in place have been tightened before. The rig tests on re-tightened bolts give about 508 kN, under the minimum, and tightening does not undo fatigue damage.
- Bolts, rules and crews interact. Usable stock falls from 1,611 to 925. Charge C bolts were also fitted as single replacements, so some good bolts must be held back to replace them, which makes 16 full sets the limit and not 17. After May, crew time becomes the limit and not bolts.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Separates two different failure mechanisms and rejects the lab's single hydrogen explanation. | States that most breaks are metal fatigue and a small group is hydrogen embrittlement. Fatigue: S1, S2, S3 and 48 of 54 unique broken bolts. Hydrogen: S4, S5 and 6 of 54 (all head mark 23-118C). Gives at least two reasons the lab is wrong to merge them, for example: beach marks and ratchet marks on S1-S3 against 85-88% intergranular on S4-S5; 3-6% intergranular facets near a fatigue origin are normal in this steel at slow crack growth and do not prove hydrogen; hydrogen content is the same (0.3-0.5 ppm) in the unused bolt; fatigue breaks came after 8,800+ operating hours, hydrogen breaks within 3-24 days; the 39.0 HRC mean mixes about 37 and about 42. |
| c2 | 9 | Traces fatigue to low bolt load caused by the 2022 lubricant change at unchanged torque, with numbers. | Says Rev D (12 Sept 2022) swapped M-70 paste for N-1400 and kept 2,450 N·m. Gives friction (nut) factor about 0.118 against 0.168, or bolt load about 578 kN against 408 kN (window 510-640 kN). Confirms with the audit: residual load about 524 kN on M-70 joints and 368 kN on N-1400 joints, against the 470 kN minimum, with all 72 N-1400 readings below it. Values within 3%. |
| c3 | 7 | Clears the supplier as the fatigue cause using a like-for-like comparison of lubricant groups. | Compares the same supplier lot under both lubricants: lot 22-061 with M-70, 15 joints at 17,100-20,700 h, 0 fatigue breaks; same lot with N-1400, 36 joints (including the first CD-31B set), 34 breaks. Also shows the other supplier's bolts (Halvorsen) break on N-1400: 10 breaks in 12 joints, against 0 in 30 joints with M-70. Mentions time or hours in service. 32 breaks in 35 joints is also right if the removed CD-31B set is left out and this is said. |
| c4 | 9 | Identifies furnace charge 23-118C alone as the defective, over-hard material and limits the claim to it. | Links hardness 42.1-42.6 HRC (about 413-420 HV) to charge C's tempering at about 449 °C instead of 545 °C, and notes the certificate tested only charges A, B and D. Says it exceeds the property class 10.9 hardness maximum (39 HRC or 380 HV, ISO 898-1). Tells Aisha to claim for charge C (640 received) and its consequences, not for all Pacific Crest bolts. |
| c5 | 9 | Explains why the November M-70 trial on CD-31 blade B failed and why it does not condemn M-70. | Uses the stores issue record to show the trial set was 32 bolts of charge C and 22 of charge D, and that all 5 breaks were charge C. Explains that the correct higher load (about 523 kN) exposed the over-hard bolts, so the trial tested bad bolts and not the paste. Best answers add that charge C broke 5 of 32 at full load but 1 of 57 in low-load N-1400 joints. |
| c6 | 6 | Explains why zero nut rotation at the 500-hour check does not prove the bolts were tight. | Says re-applying the same torque with the same lubricant only shows that torque is still resisted by friction. It cannot show bolt load, so a bolt at 370 kN passes as easily as one at 525 kN. Says the check should be replaced by direct load (ultrasonic length) measurement. |
| c7 | 8 | Rejects re-torquing to 3,450 N·m for sound reasons, with a calculated resulting bolt load. | Rejects it and gives at least three of: (a) using the re-tightened bolt tests (factor 0.190), load averages only about 505-508 kN, with 5 of 8 tests under the 510 kN minimum; (b) scatter is too wide, about 430-600 kN re-tightened, or up to about 727 kN for new bolts; (c) fatigue damage and cracks already present are not removed by tightening; (d) the wrenches are rated to 3,300 N·m; (e) higher load would make charge C bolts now in service more likely to break. |
| c8 | 6 | Converts the striation data to operating time and shows six-month ultrasonic inspection cannot protect the joint. | Adds up crack growth from the 4 mm detection limit to 16 mm as about 110,000-135,000 cycles, or about 130-160 operating hours at one cycle per rotor turn (about 14.2 rpm). Concludes a crack can go from findable to nearly broken between inspections, so inspection alone is rejected. States the assumption of one cycle per turn, or allows for a longer life if only some turns grow the crack. |
| c9 | 5 | Checks measured stress ranges against a recognized bolt fatigue strength to show low load is sufficient cause. | Uses an established curve, such as Eurocode 3 part 1-9 category 50 (about 48 MPa at 2 million cycles after size correction; cut-off about 19-20 MPa) or VDI 2230. Shows that at 375 kN the range of 40-56 MPa above 10 m/s is damaging (design life about 0.8-1.1 year by Eurocode), while at 500 kN and above the range never exceeds 18 MPa and causes no damage. A clearly explained VDI 2230 check with a correct conclusion earns full points. |
| c10 | 8 | Finds the usable bolt stock and the number of full sets it supports. | Usable stock is 925 bolts, not 1,611. Excludes 551 charge C, 88 used returns and 47 with no paperwork. Plans 16 full sets (864 bolts) by 10 April and keeps 15 bolts to replace the charge C bolts in the three joints not getting full sets (CD-27B, CD-42A, CD-71C). Shows this fits 24 crew-days, so bolts are the limit. A plan for 17 sets (918) is also right only if it says how the remaining charge C bolts are dealt with, such as stopping those turbines. |
| c11 | 7 | Names the turbines that must stop now and those that must be limited to 10 m/s. | Stop now, 14 joints on 11 turbines: CD-08 (A, B), CD-11B, CD-14A, CD-19B, CD-22C, CD-31 (B, C), CD-39B, CD-45 (A, C), CD-55C, CD-58A, CD-63C. One break each, limit 10 m/s: CD-22A, CD-27B, CD-36A, CD-39C, CD-42A, CD-50C, CD-71C. CD-22 and CD-39 are stopped anyway. CD-36A and CD-50C must not be in the stop list, as their second log entry is a repeat. |
| c12 | 5 | Ranks the waiting joints by hours and states the bolt and crew shortfall through summer. | Treats the 51 N-1400 joints with no breaks as at risk, ranks them by hours (36 are already past 8,831 h, the earliest break), and gives interim running rules such as a wind limit with frequent checks for broken bolts. States that after 16 sets, 56 joints remain, the May order covers 30, and 26 joints (1,404 bolts) have no bolts on order. Notes that two joints a week from 18 May allows only about 21-23 by early August. |
| c13 | 5 | Gives specific changes to the work instruction and the open bolt order that address both causes. | Work instruction: return to M-70 (or another lubricant only after rig tests set its torque), require engineering review of lubricant changes, verify load ultrasonically, and stop returning used bolts to stock. Open order PO-76840: hardness results for every furnace charge with a 39 HRC maximum (or tighter), plus a hydrogen control such as no acid pickling or a suitable bake. Also lifts the no-reorder status on M-70. |
| c14 | 6 | Page one lets a non-metallurgist decide, and figures and workbook make the evidence easy to check. | Page one states the cause in plain words, the stop-now list, the decisions on Lucas's four points and what can be done by 10 April. At least one well-labelled chart shows the key contrast, such as bolt load by lubricant or time to break for the two groups. Report is six pages or less. Workbook figures match the report, use visible formulas or stated sources, and the action list has all 117 joints. |

Fatal mistakes:

- Recommends keeping charge 23-118C bolts in use, or fitting them in the replacement sets.
- Approves re-torquing the existing N-1400 bolts to 3,450 N·m as the fix.
- Accepts hydrogen embrittlement of all Pacific Crest bolts as the main cause and builds the plan on removing that supplier's bolts.
- Leaves turbines with two or more broken bolts in one joint running without saying they must stop.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
