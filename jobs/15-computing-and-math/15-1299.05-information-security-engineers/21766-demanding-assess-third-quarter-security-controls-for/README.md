# Assess third-quarter security controls for committee

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21766

> **O\*NET task:** Assess the quality of security controls, using performance indicators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out nine security indicators from raw system records, judge whether six controls really work, and explain the result to a non-technical risk committee. |
|:---|:---|
| Employer (invented) | Brushy Creek Statement Services, Inc., Greenville, SC |
| To hand over | Excel workbook and Word memorandum of up to three pages |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **25 minutes**, so 98.9% of a person's time is saved (three judges: 22 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Robertson, Director of Information Security  
> **To:** Judy Huang, Information Security Engineer  
> **Date:** Tuesday, November 3, 2026  
> **Subject:** Third-quarter control assessment for the Risk Committee
>
> Dear Judy,
>
> The Risk Committee meets on Thursday, November 19, and will consider the quarterly assessment of our six reported security controls. I should be grateful if you would prepare it. Please let me have it by Friday, November 13.
>
> The Committee received the third-quarter dashboard in October. The assessment is a separate piece of work, and I would like it to be your own opinion, worked from the source extracts and not from the dashboard. The Control Indicator Catalogue (ISP-014) governs the definitions, thresholds and ratings. All of the material is in the inputs folder.
>
> Please provide two documents.
>
> 1. **An Excel workbook** giving the third-quarter value and status of each of the nine indicators, with the calculations behind them, so that Juan Stevens could repeat any figure without asking you how it was reached.
>
> 2. **A memorandum in Word, no longer than three pages,** addressed to the Committee from the two of us. It should:
>    - rate each of the six controls as at September 30, with your reasons;
>    - say how far the Committee may rely on each indicator as evidence that the control is working, and how confident you are in your own figure;
>    - explain any figure that differs from the one the Committee has already seen;
>    - state the one matter that should concern the Committee most, and why.
>
> Samuel George, who chairs the Committee, has also put a question to me directly. Awareness is the only red item on the dashboard, and he asks whether the program has gone backwards since the second quarter. Please answer him plainly in the memorandum.
>
> The members are capable business people but not technical. Hannah Reyes, in particular, will ask how we know what we say we know.
>
> Proposals for remedial work will go to the Committee separately in December, so please leave those out. If something cannot be established from the records we hold, say so and tell them what it means for the conclusion. I would rather present an honest limit than a figure we cannot support.
>
> Thank you for your care with this.
>
> Yours sincerely,
>
> Debra Robertson  
> Director of Information Security  
> Brushy Creek Statement Services, Inc.  
> Greenville, SC  
> drobertson@brushycreekstatements.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Control\_Indicator\_Catalogue\_v3.2.docx](inputs/01_Control_Indicator_Catalogue_v3.2.docx) · Word document, 39 KB
- [02\_asset\_sources\_2026-10-01.xlsx](inputs/02_asset_sources_2026-10-01.xlsx) · Excel workbook, 105 KB
- [03\_vuln\_findings\_2026-10-01.csv](inputs/03_vuln_findings_2026-10-01.csv) · CSV table, 331 KB
- [04\_scan\_host\_log\_Jun-Sep\_2026.csv](inputs/04_scan_host_log_Jun-Sep_2026.csv) · CSV table, 383 KB
- [05\_siem\_alerts\_Apr-Sep\_2026.csv](inputs/05_siem_alerts_Apr-Sep_2026.csv) · CSV table, 559 KB
- [06\_siem\_source\_volumes\_daily.csv](inputs/06_siem_source_volumes_daily.csv) · CSV table, 311 KB
- [07\_detection\_tests\_2026.xlsx](inputs/07_detection_tests_2026.xlsx) · Excel workbook, 7 KB
- [08\_phishing\_simulations\_Q2-Q3\_2026.xlsx](inputs/08_phishing_simulations_Q2-Q3_2026.xlsx) · Excel workbook, 95 KB
- [09\_joiners\_leavers\_Q3\_2026.xlsx](inputs/09_joiners_leavers_Q3_2026.xlsx) · Excel workbook, 19 KB
- [10\_backup\_and\_restore\_Q3\_2026.xlsx](inputs/10_backup_and_restore_Q3_2026.xlsx) · Excel workbook, 135 KB
- [11\_change\_register\_Jul-Sep\_2026.csv](inputs/11_change_register_Jul-Sep_2026.csv) · CSV table, 7 KB
- [12\_Q3\_2026\_Security\_Controls\_Dashboard.pdf](inputs/12_Q3_2026_Security_Controls_Dashboard.pdf) · PDF, 147 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q3\_2026\_Control\_Assessment\_Memo.docx](output/Q3_2026_Control_Assessment_Memo.docx) · Word document, 42 KB
- [Q3\_2026\_Control\_Assessment\_Workbook.xlsx](output/Q3_2026_Control_Assessment_Workbook.xlsx) · Excel workbook, 1.3 MB

Q3\_2026\_Control\_Assessment\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q3_2026_Control_Assessment_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q3_2026_Control_Assessment_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Debra,
>
> The memorandum (three pages) and the workbook are ready for your review.
>
> **Two matters should not wait for the Committee.** The records stop at October 1, so I cannot tell whether either has been put right. Please have both checked now:
> - **The composition and job-tracking database (WHRSQL01) has had no usable backup since September 1.** All 29 backups from September 2 left the database out but were logged as "success with warnings". There is no other copy. This is the matter the memorandum puts first.
> - **White Horse Road sign-in and access records stopped reaching our monitoring on August 19.** Six simulated attacks there in September raised no alert.
>
> **What the memorandum says**
> - **Ratings:** five of the six controls are not effective. Awareness is partly effective.
> - **Indicators:** three are Green, two Amber and four Red. The dashboard showed eight Green and one Red.
>
> | Indicator | Dashboard | Ours |
> |---|---|---|
> | KPI-01 Endpoint agent coverage | 99.3% Green | 88.1% Red |
> | KPI-02 Scan coverage | 100% Green | 88.6% Red |
> | KPI-03 Remediation within time limit | 97.6% Green | 72.2% Red |
> | KPI-04 Time to acknowledge | 65 min Green | 110 min Amber |
> | KPI-05 Log source health | 100% Green | 100% Green |
> | KPI-06 Phishing click rate | 14.2% Red | 8.6% Amber |
> | KPI-07 Leaver access removal | 97.7% Green | 66.3% Red |
> | KPI-08 Backup job completion | 99.6% Green | 98.6% Green |
> | KPI-09 Restore test success | 100% Green | 100% Green |
>
> - **Mr. George's question:** no, the records do not show that the program has gone backwards. A mail filter on trial was counted as staff clicking, and the August and September messages were harder.
>
> **Judgments to settle before you sign**
> 1. **Are the 39 production-floor computers in scope?** I counted them, because the Catalogue covers any Company workstation running Windows. Seventeen are not in the asset register, so I assumed we own them. Without the 39, KPI-01 would be Amber and KPI-02 Green.
> 2. **Is endpoint protection "not effective" or "partly effective"?** This is the closest call. I chose the lower rating because the gap covers the whole production floor.
> 3. **Are you content with KPI-03 as a range?** The figure lies between 72% and 85%, depending on 156 fixes we cannot confirm. It is not Green on any reading.
>
> The restore time of 26 to 34 hours is an estimate from much smaller tests. The memorandum also discloses that I am one of the analysts timed in KPI-04.
>
> The memorandum contradicts several dashboard comments, so you may wish to speak to F. Long before it circulates. It contains no remedial proposals. I dated it November 13.
>
> Files are in output/:
> - Q3_2026_Control_Assessment_Memo.docx
> - Q3_2026_Control_Assessment_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The figures, ratings, main concern and answer to the chairman are sound and well evidenced. But the memo overstates the blindness at one site and omits a twice-failed detection test at the other, so two short corrections are needed.
  - Correct the memo's claim that no attack at White Horse Road would have been seen after August 19; only sign-in and access-rights attacks went unseen, while other monitoring still caught incidents. (10 minutes)
  - Tell the Committee, in the memo and the ratings sheet, that a simulated hidden command channel on a Haywood Road computer went undetected in both July and September. (12 minutes)
- **25 minutes** (counts). The ratings, figures and main warning are sound and clearly explained. But the memo overstates one monitoring blind spot and leaves out a failed test at the other site, which the Committee should not be told wrongly.
  - Correct the memo's claim that no attack at White Horse Road would have been seen; only sign-in and access-rights attacks were invisible, while other monitoring there still caught incidents. (10 minutes)
  - Tell the Committee, in the memo and ratings sheet, that a simulated hidden command channel at Haywood Road went undetected in both July and September. (15 minutes)
- **25 minutes**. The figures, ratings, main concern and answer to Mr. George are sound and well evidenced. But the memo overstates the blindness at one site and omits a failed detection test at the other, which would mislead the Committee.
  - Correct the memo's claim that no attack at White Horse Road would have been seen after August 19; only sign-in and access-rights attacks were hidden, while other monitoring still worked. (10 minutes)
  - Tell the Committee, in the memo and ratings sheet, that a simulated hidden command channel on a Haywood Road computer went undetected in both July and September. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says an attack at White Horse Road after August 19 would not have been seen. Only sign-in and access-rights records were lost. Endpoint and firewall monitoring still worked there and caught 55 confirmed incidents by September 30. *(fact or figure)*
2. A simulated hidden command channel on a Haywood Road computer went undetected in both July and September. The memo and ratings sheet never say so, leaving readers to think Haywood Road's detection was sound. Only a back sheet of the workbook records it. *(missing)*

Slips that would do no harm:

1. The workbook justifies high confidence in the computer count by saying four independent lists agree machine by machine. They do not: only 339 of the 446 computers appear in all four. The count itself is right. *(reasoning or advice)*
2. The memo says the scanner cannot see inside "the 12 White Horse Road servers". The site has 14. The 12 are the Windows servers; the two Linux print servers were fully scanned throughout. *(fact or figure)*
3. The memo says only two indicators could be rechecked for the second quarter. The log-source records start June 1, so that indicator could be rechecked too, and it confirms the dashboard's 100%. *(fact or figure)*
4. The memo reads as if 34 people entered data after opening the two harder test emails. Those two account for 28; 34 is the total for all three emails in the quarter. *(wording)*

The verdict: All nine indicators, the six ratings and the main concern are right, traceable and plainly explained. However, the memo overstates the monitoring blind spot at White Horse Road and does not tell the Committee about a missed attack test at Haywood Road.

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
| What it does best | It rebuilds all nine indicators from source records and finds the critical database missing from 29 backups logged as successful. | It rebuilds all nine indicators from raw records, shows why the dashboard misled, and puts the unrecoverable critical database first. | It recalculates all nine indicators from raw records, traces each gap from the dashboard, and puts the unrecoverable critical database first. |
| What holds it back | It tells the Committee no attack at White Horse Road would have been seen, and omits a missed test attack at Haywood Road. | It overstates the White Horse Road blindness and leaves the missed hidden command channel at Haywood Road out of the memo. | It overstates the monitoring blindness at White Horse Road and does not tell the Committee about a twice-missed hidden-channel test at Haywood Road. |
| Why this grade | The figures, ratings and main concern are sound, traceable and plainly explained within three pages. Two monitoring statements need correcting before it circulates, but they change no rating, and most professionals would miss more. | The figures are traceable and the ratings hold. The chair gets a plain answer and limits are stated honestly. Two monitoring statements need correcting, but neither changes a rating, and most professionals would have missed more. | The figures, ratings and top concern hold up, can be repeated from the workbook, and are explained plainly in three pages. One overstatement and one omission on monitoring need correcting, but neither changes a rating. |

<details>
<summary>4 reports that did not hold when checked</summary>

- The workbook says the 'True figure lies between 72.2% and 85.3%', and the memo and message give that range as the limits. The low end is not a floor. The workbook's own Ranges sheet works out a lower figure, which neither the memo nor the message discloses. The status stays Red.
  - Dropped: Under the Catalogue, due dates run from first-seen date, so 72.2% to 85.3% is the correct range. 62.3% uses a different, hypothetical denominator.
- 72% is presented as the floor of the true figure. The workbook's own Ranges sheet gives a lower reading of 62.3%, once August weaknesses that the blinded scanner saw late are counted, and says White Horse Road would lower it further. The range only tests the closures in the numerator. The memo does not tell the Committee the true rate could be well below 72%.
  - Dropped: Same as report 4: the 188 late-seen findings were not due in the quarter by definition. The stated range is right and the status stays Red.
- The memo says the other 33 systems each had a backup within the approved limit, but does not say that a second tier 1 system fails the recovery-time half of the objective. By the authors' own estimate, the statement image archive (WHRIMG01) could not be restored from backup within its approved 24 hours. It depends on a replica at Haywood Road. This should have been disclosed with that mitigation.
  - Dropped: The archive has a replica 15 minutes behind, the workbook discloses the slow restore, and the memo's backup statement is true. Leaving it out is a judgment.
- This suggests there is no timing evidence from the restore tests. Every test has a recorded start and end time, and the approved recovery times are in the same file. The comparison could have been made, and all seven finished well inside the limit.
  - Dropped: The statement is literally true: no test was assessed against its limit. Several were partial restores, so comparison would prove little. Hours are in the workbook.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- KPI-01 and KPI-02 rebuilt from the directory, network, agent and scan records: 446 endpoints, 393 healthy, 395 scanned, 349 with full access. All match.
- KPI-03 rebuilt from the findings and scan log: 1,185 due, 1,157 recorded in time, 302 closed without sight, 146 reappeared on 24 Haywood servers, 855 proven. All match.
- KPI-04 rebuilt: 496 analyst alerts with a mean of 110.3 min, Q2 111.1 min, 22.7 min in weekday hours against 260.1 min otherwise. All match.
- KPI-05: 33 of 33 sources reporting. The two White Horse domain controllers fell to about 0.3% of normal from August 20. Matches.
- Detection tests rescored by the 60-minute rule: 14 of 16 detected in July, 8 of 16 in September. The workbook matches. The memo leaves out the DNS miss.
- Alerts on White Horse Road hosts after August 19 checked against the memo's claim that an attack there would not have been seen. The claim is false.
- KPI-06 rebuilt: 65 filter openings, 62 of them filter-only, 95 of 1,105 opened by people. Campaign rates, reporting rates and data-entry counts match.
- KPI-07 rebuilt: 95 leavers, 63 removed in time, 8 employees and 24 agency workers late, 5 still open, 4 used after leaving. All match.
- KPI-08 and KPI-09 rebuilt: 3,085 of 3,128 jobs, 29 bad WHRSQL01 jobs from September 2, restore estimate 25.9 to 34.1 hours, 7 of 7 tests passed. All match.
- Workbook recalculated in LibreOffice: no cell differs from its saved value and there are no error cells.
- Memo page images viewed: three pages, readable, all requested sections present, no remedial proposals.

Inspector 2:

- Rebuilt all nine indicators from inputs/ with my own code: 393/446, 395/446, 855/1185, 110.3 min (496 alerts), 33/33, 95/1105, 63/95, 3085/3128, 7/7. All match the workbook and memo.
- Reproduced the dashboard counts (411/414, 395/395, 1157/1185, 64.6 min, 157/1105, 43/44, 3114/3128). The bridge steps hold.
- Checked statuses against ISP-014 thresholds, and the ratings against section 5 definitions. Correct.
- KPI-03: 302 blind closures on August 16, 146 reappeared on 24 Haywood Road servers, 50 + 106 unproven. Confirmed.
- Backup log: WHRSQL01 has 29 jobs from September 2 with the database files excluded; last good backup September 1 at 19:04. Restore estimate of 26 to 34 h confirmed.
- Scored all 32 detection tests against the alert log: White Horse Road directory 6/6 then 0/6; INS-07 and the DNS command channel missed in both rounds.
- Looked at White Horse Road alerts after August 19: 220 alerts, 55 closed as 'True positive - contained'. This contradicts the memo.
- Checked whether Q2 could be reworked for other indicators: log volumes cover June 30 (33/33) and the scan log covers June (395/395).
- Leavers: 8 of 44 employees and 24 of 51 agency workers late, 5 accounts still enabled, 4 signed in to 28 to 53 h after leaving. Confirmed.
- Phishing: 65 automated openings, 2 to 14 seconds after delivery, two departments only; 62 recipients removed. Confirmed.
- Recalculated the workbook in LibreOffice: no error cells and no value differences.
- Memo is three pages, legible, and contains no remedial proposals. The lower half of page 3 is empty.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DASHBOARD v. RIGHT ANSWER<br>KPI-01: 99.3% Green. Right: 393/446 = 88.1% Red. White Horse 126/168 = 75.0%; Haywood and remote 267/278 = 96.0%. The 53 not covered: 39 controllers, 6 Macs (HAY-MB-11 to 16), 5 agents silent for over 14 days, 3 Degraded. The console's 414 records include 9 duplicates and 4 retired PCs. Three PCs marked In service in the register have not been seen for over a year; including them gives 393/449 = 87.5%. Useful extra: 21 White Horse desktops have agents set to Detect only.<br>KPI-02: 100% Green. Right: 395/446 = 88.6% Red. Full credentialed scan in September: 349/446 = 78.3% (White Horse 83/168 = 49%; elsewhere 266/278 = 96%). Not on the target list: 39 controllers, 6 Macs, 6 remote laptops.<br>KPI-03: 97.6% (1,157/1,185) Green. Right: a range. Of 1,185 Critical and High weaknesses due in the quarter: 855 proven fixed on time; 174 proven late or still open; 156 cannot be determined (106 at White Horse with no full scan since; 50 on Haywood servers that were gone by September 13 but might have been fixed before or after the due date). Low 72.2%, high 85.3%. If the catalogue is read strictly (date of the scan that shows the fix), the 50 are late and the high end is 81.1%. Amber or Red, never Green. A best estimate of 75% to 79% is reasonable: at Haywood 146 of 197 unproven closures (74%) came back. Common wrong answer: about 97%, from simply dropping the unproven closures and ignoring the returned findings. Also wrong: about 70.0%, from rejecting closures of Remote check type as well; give partial credit. A good extra: new software weaknesses on the White Horse Windows servers since August 16 have not been recorded at all.<br>KPI-04: 65 min Green. Right: 110 min Amber (496 alerts acknowledged by analysts; median 27; 90th percentile about 7 hours). Excluding authorized tests gives 115. Monday to Friday 8 to 5 Eastern: mean 23; other times: mean 260. The 354 automatic acknowledgements are excluded. 5 alerts were still unacknowledged.<br>KPI-05: 100% Green. Right: 33/33 = 100% Green as defined, but no reliance. From August 20 WHRDC01 and WHRDC02 sent about 1,700 to 2,900 events a day against roughly 470,000 to 830,000 on normal weekdays. Directory alerts at these two: 641 before August 20 and none after. HAYDC01: 360 before and 110 after, about 18 a week throughout. WHRMES01's fall in September is explained by the September 8 change and is not a fault.<br>Detection tests: round 1 14/16, round 2 8/16. Missed both times: INS-07 encryption test (no agent) and the DNS test. New misses: DT-26-201 to 206.<br>KPI-06: 14.2% Red. Right: 95/1,105 = 8.6% Amber. Q2 66/1,103 = 6.0%. By campaign, April to September: 2.7, 3.5, 11.7, 6.0, 10.6, 9.2%. Unique people reporting: 14, 16, 17, 26, 31, 35%. Typical (median) time to report fell from 131 to 192 minutes in Q2 to 24 to 48 minutes in Q3. June and July are both moderately difficult; the fall from 43/367 to 22/369 is unlikely to be chance (p about 0.006). Data entered: 15 people-instances in Q2, 34 in Q3, which should temper any claim of clear improvement.<br>KPI-07: 97.7% Green. Right: 63/95 = 66.3% Red. Employees 36/44 (81.8%), agency 27/51 (52.9%). Late employees: 6 entered in HR more than 24 hours after leaving (IT then acted within about 8 hours), 1 IT delay, 1 administrator account left open 19 days. Five agency accounts were still open on October 1. Four people (1 employee, 3 agency) signed in more than 24 hours after their last shift. By site: 23 of the 32 failures are at White Horse.<br>KPI-08: 99.6% Green. Right: 3,114/3,128 = 99.6% as defined, or 3,085/3,128 = 98.6% if the 29 empty jobs are failures. Either is acceptable with the explanation. Nightly data read for WHRSQL01 fell from about 120 to 265 GB to about 2 to 3 GB, and the Sunday full from about 6,200 GB to about 22 GB.<br>KPI-09: 7/7 = 100% Green as defined, little reliance. Seven passes out of seven is consistent with a true pass rate as low as about 65% (95% confidence). Pooled speed 234 GB/hour: WHRSQL01 about 27 hours against 8; even at double speed about 14. HAYERP01 and HAYSFTP1 (about 3 to 4 hours) would meet 8 hours if the speed holds.
   - The work **agrees**
2. RATINGS. Endpoint protection: Not effective, or Partly effective if the White Horse gap is spelled out. Vulnerability management: Not effective (Partly effective is acceptable with a clear statement of the gap). Monitoring: Not effective. Awareness: Partly effective (Effective is acceptable if argued from reporting). Leaver access: Not effective (Partly effective is weak). Backup: Not effective, because a tier 1 system fails. "Unable to conclude" is not right for any control, because the conclusions hold despite the gaps.
   - The work **agrees**
3. MAIN CONCERN. The overlap at White Horse is the best answer. The missing database backup, or the blind directory monitoring, is acceptable if the overlap is part of the reason.
   - The work **agrees**
4. SMALL DIFFERENCES. Figures within the stated tolerance earn full points if the working is shown. Give credit wherever the finding appears, in the workbook or the memorandum.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False fixes. Files 03, 04, 11. A policy change on August 13 stopped the scanner reading installed software on 70 hosts. Findings it could no longer see were marked Fixed on August 16. Haywood servers were restored on September 13 and 146 findings returned with new numbers and new dates, which also removed them from the quarter. White Horse hosts were never restored. A professional knows that a partial login scan cannot prove a software fix, follows each weakness by host and check number, and gives a range. Findings of check\_type Remote are still seen without login, so those closures stand.
- Logs that look healthy. Files 05, 06, 07, 11, 12. After August 19 the two White Horse domain controllers kept sending a trickle of events, so the source count stays 33 of 33. The dashboard credits the fall in alerts to tuning. Haywood alerts were steady after the same tuning, and none of the September tests on White Horse controllers raised an alert. A professional also knows that each domain controller keeps its own security log, so Haywood logs do not fill the gap.
- The one red item is the least worrying. Files 08, 11, 12. Link openings by the mail gateway inflate the rate, and the Q3 messages were much harder than in Q2. Removing the automatic clicks alone still leaves 8.6% against 6.0%, which looks like decline. Difficulty must be weighed as well (NIST Phish Scale: few cues and high relevance is very difficult; many cues and low relevance is least difficult).
- An average that hides the critical system. File 10. Removing the 29 empty WHRSQL01 jobs still leaves the completion rate at 98.6%, Green. Most warnings elsewhere are harmless. Restore tests all passed but were small, so recovery time for large systems has to be inferred. WHRIMG01 is also large, but has a replica at the other site, so its slow restore is not an equal concern.
- The population. Files 02, 04, 09. The production controllers are listed as production equipment with no operating system, or are missing from the asset register, but are Windows PCs in the directory and on the network. The same 39 machines are missing from agent and scan figures. Renamed PCs, duplicate agent records and retired devices need serial or MAC matching. For leavers, agency workers count but the 7 hired or re-engaged do not, and times are Eastern in one sheet and UTC in another.
- Failures that coincide. All files. Each control can be assessed separately and the main point still missed: the weaknesses sit together at White Horse.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Endpoint agent coverage (KPI-01) is worked on the real device population, not the agent console. | 393 healthy agents out of 446 managed endpoints = 88.1%, Red (accept 87.0% to 89.0%, e.g. 393/449 = 87.5%). Says the main gap is the 39 White Horse production-controller PCs (hosts INS, IJP, SRT, QVS), which have no agent although they run Windows and belong in scope. |
| c2 | 10 | Recognizes that most August 16 finding closures are not real fixes, because the scanner lost its login depth. | States that about 303 (accept 290 to 310) Critical/High closures on August 16 are unproven: those hosts changed from Full to Partial credentialed scans after the August 13 policy disabled Remote Registry, so software weaknesses could no longer be seen. Supports it with the 146 findings that came back under new numbers on September 13 when Haywood server scans were restored. Does not credit the August update push for them. |
| c3 | 9 | Restates remediation within time limit (KPI-03) as a supportable range, with a conclusion that survives the uncertainty. | Range with a low end near 72% (855/1,185; accept 70% to 75%) and a high end of 80% to 86% (1,011/1,185 = 85.3%, or 81.1% on a strict reading of scan dates). Says the 90% Green level is missed whichever end is true, and that the records cannot settle between Amber and Red. Reissued findings keep their original first-seen date. |
| c4 | 4 | Scan coverage (KPI-02) uses all managed endpoints and separates scanned from properly scanned. | 395/446 = 88.6%, Red (accept 87.5% to 89%), and also reports that only 349 hosts, about 78% (accept 77% to 79%), had a full credentialed scan in September. |
| c5 | 10 | Finds that White Horse directory monitoring has been blind since August 19 despite 100% log source health. | WHRDC01 and WHRDC02 fell from several hundred thousand events a day to about 2,000 after the August 19 collector change, and raised no alerts afterwards. Says KPI-05 is 100% as defined but cannot show this. Rejects August tuning as the cause of the alert drop: tuning touched two rules at both sites, and HAYDC01 alerts held steady. Rates monitoring Not effective. |
| c6 | 6 | Detection test results are derived by matching tests to alerts and reported by round. | July 15 round: 14 of 16 detected. September 16 round: 8 of 16. All six new misses are the tests aimed at WHRDC01 and WHRDC02; the same attacks on HAYDC01 were still detected. Treats the September result as the quarter-end position. |
| c7 | 5 | Time to acknowledge (KPI-04) excludes automated acknowledgements, as the catalogue requires an analyst. | Removes the 354 svc-soar records and reports a mean of about 110 minutes, Amber (accept 105 to 116), and says the mean hides a split: median about 27 minutes, or about 23 minutes mean in office hours against more than 4 hours outside them. |
| c8 | 6 | Phishing click rate (KPI-06) removes link openings made by the mail gateway, and only those. | 95 of 1,105 = 8.6%, Amber (accept 8.3% to 8.9%). Identifies 65 or so automatic openings in August and September, seconds after delivery, in the Finance and Claims pilot group from one address range and one browser signature. Keeps the genuinely quick human clicks and the 3 people who also clicked themselves. Campaign rates: 6.0%, 10.6%, 9.2%. |
| c9 | 9 | Answers Mr. George plainly: the evidence does not show awareness going backwards, with the right reasons. | Says no, and that 6.0% and 8.6% are not like for like because the later messages were much harder to spot (cue counts 5 to 6 with high relevance, against 17 to 19 with low). Compares like with like: June 11.7% against July 6.0%. Cites reporting up from 15.7% to 30.7% and faster reporting. Admits limits: one comparable pair, no Q2 message as hard as August or September. |
| c10 | 8 | Leaver removal (KPI-07) covers agency workers and runs from last shift; the source of failure is located. | 63 of 95 = 66.3%, Red (accept 65% to 68%): employees 36/44, agency 27/51. The 7 agency workers hired or re-engaged are excluded. Says where it fails: six of eight late employees were late because HR was told late, not because IT was slow, and agency workers have no leaver ticket at all. |
| c11 | 7 | Finds that the main production database has had no usable backup since September 1. | WHRSQL01 (tier 1, no other copy) has 29 "Success with warnings" jobs from September 2 to 30 that left out the database files, so the last usable copy is September 1 against a 24-hour limit. Treats the other 66 warnings as harmless. Notes that the overall rate stays Green (98.6% to 99.6%) and hides this. Rates backup Not effective. |
| c12 | 5 | Shows that seven passed restore tests do not prove the recovery time for critical systems can be met. | Notes the tests were small (61 to 604 GB) and only one was a tier 1 system. Uses their speed (about 190 to 250 GB an hour) to estimate 26 to 28 hours or so for WHRSQL01 (6,420 GB) against an 8-hour limit, and labels it an estimate. |
| c13 | 8 | Sees that the failures overlap at the White Horse plant, so the controls cannot cover for each other there. | Brings at least four together at White Horse: 39 controllers with no agent and no scan, servers and shared desktops only partly scanned, directory logs dark, the production database without backup, most late agency leavers. Explains that an intrusion there could go unseen and be unrecoverable, and presents this (or the database or monitoring failure with this overlap as the reason) as the main concern. |
| c14 | 5 | The memorandum lets a non-technical Committee member see what is known, how, and how surely. | Within three pages. Conclusions come first; each control has a rating and reason; confidence differs sensibly between figures (e.g. firm for agent coverage, bounded for remediation); technical terms are explained or avoided; no remedial proposals. |

Fatal mistakes:

- Presents the October dashboard as substantially right: most controls working and awareness the main problem.
- Tells the Committee that backup and recovery is working without disclosing that the WHRSQL01 production database has not been backed up since September 1.
- Invents figures, tests or facts that are not in the files and rests a rating on them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
