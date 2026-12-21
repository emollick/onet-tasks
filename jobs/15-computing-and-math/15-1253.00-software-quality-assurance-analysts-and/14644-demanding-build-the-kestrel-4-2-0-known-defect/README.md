# Build the Kestrel 4.2.0 known defect database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14644

> **O\*NET task:** Create or maintain databases of known test defects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge four sets of defect records into one database, then write the FDA list of unresolved defects and a cover note for an infusion pump release. |
|:---|:---|
| Employer (invented) | Stono Infusion Systems, Charleston, SC |
| To hand over | Excel defect database, Word list of unresolved anomalies and one-page cover note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **18 minutes**, so 99% of a person's time is saved (three judges: 14 minutes, 18 minutes, 18 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Tran, regulatory consultant to Stono Infusion Systems <latoya.tran@stonoinfusion.com>  
> **To:** Alan Nichols, QA Analyst <alan.nichols@stonoinfusion.com>  
> **Cc:** Keisha Lockhart <keisha.lockhart@stonoinfusion.com>  
> **Date:** Tuesday, March 10, 2026, 8:52 AM  
> **Subject:** Known defects for the Kestrel 4.2.0 510(k)
>
> Hi Alan,
>
> Happy Tuesday! Keisha says you're the person for this, and also that you make good coffee, so I may stop by the Charleston office next week.
>
> I'm putting together the 510(k) for Kestrel 4.2.0 and I plan to file on Monday, March 23. The piece I don't have is the known defects. As far as I can tell they're in Jira, the old Bugzilla, Evelyn's lab log and Samuel's complaint file, and nobody has put them in one place yet. Keisha says the new procedure (QP-714) covers how you do that.
>
> Could you send me three things by end of day Friday?
>
> 1. The known defect database, as an Excel workbook. One record per defect, and every original ticket, finding and complaint traceable to where it ended up. This is the first issue, so it's everything, old and fixed ones too.
> 2. The unresolved anomalies list for 4.2.0, as a Word document. This goes into the submission, so please write it for an FDA reviewer, with what they expect to see for each item. The submission is the pump and Library Manager. Link is a separate product, so it stays in the database but not on this list. Please go by rc3, since that's the build we're filing on.
> 3. A cover note, one page, Word is fine. Tell Keisha and me where things stand and what we need to decide or do before the 23rd.
>
> I've attached everything people sent me: the four exports, the git logs Benjamin pulled, the rc3 manifest, the hazard analysis rows and the RTOS vendor's known issues list. Oh, and QP-714 itself.
>
> I'm traveling tomorrow and offline most of the week, so please go with your best judgment and write down anything you had to assume.
>
> Thank you so much! I owe you a coffee, or possibly the other way round.
>
> Latoya
>
> Latoya Tran  
> Regulatory consultant to Stono Infusion Systems

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CorvidRTOS\_7\_known\_issues.pdf](inputs/CorvidRTOS_7_known_issues.pdf) · PDF, 7 KB
- [QP-714\_known\_defect\_database.docx](inputs/QP-714_known_defect_database.docx) · Word document, 38 KB
- [RM-K4-002\_hazard\_analysis\_extract.xlsx](inputs/RM-K4-002_hazard_analysis_extract.xlsx) · Excel workbook, 7 KB
- [VV\_lab\_findings\_log.xlsx](inputs/VV_lab_findings_log.xlsx) · Excel workbook, 12 KB
- [bugzilla\_archive\_2023-2024.csv](inputs/bugzilla_archive_2023-2024.csv) · CSV table, 6 KB
- [complaints\_extract\_2025-2026.xlsx](inputs/complaints_extract_2025-2026.xlsx) · Excel workbook, 9 KB
- [git\_log\_main\_since\_branch.txt](inputs/git_log_main_since_branch.txt) · text, 4 KB
- [git\_log\_release-4.1.txt](inputs/git_log_release-4.1.txt) · text, 2 KB
- [git\_log\_release-4.2.txt](inputs/git_log_release-4.2.txt) · text, 19 KB
- [jira\_KST\_bugs\_2026-03-09.csv](inputs/jira_KST_bugs_2026-03-09.csv) · CSV table, 15 KB
- [release\_4.2.0-rc3\_manifest.json](inputs/release_4.2.0-rc3_manifest.json) · JSON data, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Note\_Kestrel\_4.2.0\_Known\_Defects.docx](output/Cover_Note_Kestrel_4.2.0_Known_Defects.docx) · Word document, 38 KB
- [Kestrel\_4.2.0\_Unresolved\_Anomalies\_DRAFT.docx](output/Kestrel_4.2.0_Unresolved_Anomalies_DRAFT.docx) · Word document, 53 KB
- [Kestrel\_KDB\_Issue1\_DRAFT.xlsx](output/Kestrel_KDB_Issue1_DRAFT.xlsx) · Excel workbook, 63 KB

Cover\_Note\_Kestrel\_4.2.0\_Known\_Defects.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note_Kestrel_4.2.0_Known_Defects.docx, page 1" width="300"></a>

Kestrel\_4.2.0\_Unresolved\_Anomalies\_DRAFT.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Kestrel_4.2.0_Unresolved_Anomalies_DRAFT.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Latoya,
>
> The defect database, the unresolved anomalies list and the one-page cover note are done. **rc3 is not ready to file.**
>
> It has 23 unresolved defects in the pump and Library Manager. Seven are class A (could contribute to death or serious injury) and one is class B. QP-714 lets those eight stay only with a recorded Risk Review Board decision, and I found none. The other 15 are class C or D, and each has a written reason.
>
> **What matters most**
> - **Missed end-of-infusion alarms:** three of the four complaints under KST-188 fit a known RTOS fault that appears after 49.7 days of continuous running. It was closed as "cannot reproduce" because the tests ran only 72 hours. Nobody has reproduced it on the bench yet.
> - **Near-silent alarms:** the fourth complaint (CMP-25-091) is a different problem. The alarm was at its lowest volume after a battery change, and Night display showed no red banner.
> - **Marked fixed, but not in rc3:** for example, the Quick Start weight fix (KST-108) is only in 4.1.2, so 4.2.0 would bring that fault back. The occlusion bolus fix (KST-205) is only on main.
>
> **What we need to decide**
> 1. **You and Keisha:** do we fix the class A defects in an rc4 before filing? I recommend yes, and I don't expect March 23 to hold. I have no fix dates from Benjamin.
> 2. **Keisha:** can you call an extra Risk Review Board meeting by March 20? The regular ones are March 12, too soon to prepare, and March 26, after filing.
> 3. **Samuel, now:** should CMP-25-045, CMP-25-052, CMP-25-091 and CMP-26-003 be looked at again for FDA reporting and field action? The same defects are in 4.1.2, in hospitals today.
>
> **Before you use these**
> - The database is a draft until Keisha approves it. It has 69 records, and all 145 source records are traced.
> - The anomalies list is marked as a draft. The yellow fields wait on the board's decisions and on known issues lists for mbedTLS, LVGL and FatFs, which I wasn't sent.
> - I set the classes from the hazard analysis, and Ngozi should confirm them.
> - Link's status comes from Jira only.
> - The other assumptions and proposed actions are in the workbook.
>
> Coffee's on when you're in Charleston.
>
> Alan
>
> Files are in output/:
> - Kestrel_KDB_Issue1_DRAFT.xlsx
> - Kestrel_4.2.0_Unresolved_Anomalies_DRAFT.docx
> - Cover_Note_Kestrel_4.2.0_Known_Defects.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. The defects are correctly traced and the main advice, not to file this build, is sound. But the cover note leaves out a patient event that needs a reporting check, and two workarounds omit a known alarm danger.
  - Add complaint CMP-25-050, a patient's blood pressure spike, plus CMP-25-019 and CMP-25-071, to the cover note's request to recheck complaints for FDA reporting. (6 minutes)
  - In anomalies list items 9 and 10, and their database entries, warn that removing the battery pack off mains power leaves alarms almost silent. (8 minutes)
- **18 minutes** (counts). The defect tracing and the verdict that this build is not ready to file are sound. But the cover note leaves a patient-harm complaint out of an urgent safety review, and two workarounds omit a known alarm danger.
  - Add the blood pressure spike complaint (CMP-25-050), plus CMP-25-019 and CMP-25-071, to the cover note's request that Samuel recheck complaints for FDA reporting, and tell him. (8 minutes)
  - In items 9 and 10 of the anomalies list and their database rows, warn that removing the battery off mains power drops alarms to their lowest volume. (10 minutes)
- **18 minutes**. The defect tracing, safety ratings and advice not to file are sound and honestly marked as draft. But the cover note leaves out complaints needing an FDA reporting check, and two workarounds could quieten alarms without warning.
  - Add complaints CMP-25-050, CMP-25-019 and CMP-25-071 to the cover note's and message's request that Samuel recheck complaints for FDA reporting. (8 minutes)
  - In anomalies list items 9 and 10, and the matching database rows, warn that changing or pulling the battery off mains drops alarms to lowest volume. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover note and message ask for four complaints to be rechecked for FDA reporting. They omit CMP-25-050, a patient's blood pressure spike from a serious defect still in hospitals, plus CMP-25-019 and CMP-25-071. Only a workbook parenthesis names these three. *(missing)*
2. The anomalies list tells users to replace old battery packs (item 9) and restart the pump (item 10). It does not warn there that pulling the pack off mains drops alarms to their lowest volume, a danger it flags for items 1 and 11. *(reasoning or advice)*

Slips that would do no harm:

1. The cover note says the anomalies list is complete except for the yellow fields. Eight 'Risk Review Board evaluation is pending' lines and item 11's 'To be confirmed on 4.2.0-rc3' are also unfinished but not highlighted, so they could slip into the FDA filing. *(layout or craft)*
2. The list and database date the two operating-system faults (KDB-0044 and KDB-0036) from version 4.1.0. Version 4.0.0 already carried an affected release, 7.2.6, so the 4.1.0 upgrade did not introduce them. *(fact or figure)*

The verdict: Strong work: it traces every record, finds all 23 unresolved defects, exposes fixes missing from the build and rightly says not to file yet. But the cover note omits a patient-effect complaint from the FDA recheck, and two workarounds lack a battery-removal warning.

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
| What it does best | It checks every ticket against the actual rc3 code and test history, exposing dangerous defects marked fixed, duplicate or not reproducible. | It checks each ticket against the actual build, exposing defects marked fixed that are not, and matches missed alarms to a known operating-system fault. | It checks every ticket against the actual build and exposes serious defects marked fixed or closed that are still in rc3. |
| What holds it back | The cover note's urgent request to recheck complaints for FDA reporting leaves out three related ones, including a patient's blood pressure spike. | The cover note leaves three patient complaints, including a blood pressure spike, out of the request to recheck FDA reporting. | The cover note leaves three related complaints, including a patient's blood pressure spike, out of the request to recheck for FDA reporting. |
| Why this grade | It traces all 145 records, finds the hidden life-threatening faults most analysts would miss, and plainly says the build is not ready to file. The omitted complaints and missing battery warnings are quick corrections to a draft. | All 145 source records are traced, false "fixed" claims are caught, and the note says plainly the build is not ready to file. The omitted complaints and missing battery warning are real but quickly corrected in a draft. | It traces all 145 records, finds dangerous faults others had closed, links missed alarms to a supplier bug, and plainly says not to file yet. The omitted complaints and missing warnings are quick fixes to a draft. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the rc3 unresolved list independently from the branch logs, retest sheet, manifest and hazard analysis: 23 items (7 A, 1 B, 15 C/D). This matches the submission.
- Reconciled source records by script: 48 Jira, 26 Bugzilla, 30 lab findings, 26 complaints and 15 RTOS issues make 145. None is missing or duplicated, and the Traceability and KDB sheets agree.
- Checked every 'Fixed in' commit hash against the release/4.2 and release/4.1 logs. All exist and match their tickets. Cherry-picks, reverts and main-only fixes are handled correctly.
- Recalculated the 49.71-day tick wrap for CMP-25-045, CMP-25-052 and CMP-26-003. All three infusions cross the wrap. CMP-25-091 was up only 5.4 h and is correctly separated.
- Checked all 15 CorvidRTOS issues against version 7.3.2, the port and the configuration. Applicability to rc3 is right (027, 031 and 044 apply).
- Checked the RTOS 'first seen' versions against the git log. They are wrong for KDB-0044 and KDB-0036.
- Checked the KST-254 statistics (20 clean runs about 60% likely, 119 runs needed) and the RRB meeting dates (March 12 and 26). Both are correct.
- Checked workarounds against each other for interactions. Items 9 and 10 lack the battery-pack warning given elsewhere.
- Checked the yellow highlighting in the Word list against the claim that only yellow fields are incomplete. Other open text is not highlighted.
- Viewed the cover note and a sample of the list and workbook page images. The cover note is one page and the pages viewed are readable.

Inspector 2:

- Worked out rc3 status independently from the git logs, manifest, retest sheet and RTOS list: 23 unresolved pump and Library Manager defects (7 A, 1 B, 8 C, 7 D). This matches the submission.
- Compared all 145 source IDs (48 Jira, 26 Bugzilla, 30 lab, 26 complaints, 15 RTOS) with the Traceability and KDB sheets: none missing and no mismatched KDB links.
- Checked every commit hash quoted in the workbook against the three git logs: all exist.
- Recalculated the tick wrap (1,193.0 h; 4,294,967 s; CMP-25-045 wrap at 07/23/2025 00:43:57): all three complaints cross the wrap, as stated.
- Checked all 15 CorvidRTOS issues against version 7.3.2, the Cortex-M7 port, settings and stack sizes: the applicability results for rc3 are right.
- Checked the trap cases: KST-108, 205, 245 and 270 not in rc3; 162 reverted; 254 trace only; 153 half fixed; 272 not a duplicate; 121, 267 and 274 fixed. All handled correctly.
- Recalculated the 254 retest statistics (60% chance of 20 clean runs, 119 runs for 95%), the 80-minute bolus and the 75-minute unnoticed alarm: all correct.
- Checked the RRB dates (March 12 and 26, 2026 are the second and fourth Thursdays): correct.
- Checked 'First seen' for the RTOS records against the git history: wrong for KDB-0044 and KDB-0036.
- Compared the complaint re-review list in the cover note and message with the Actions sheet and complaint file: CMP-25-050 is left out of the cover note and message.
- Viewed the cover note page and a sample of the anomalies list and workbook page images: the cover note fits one page, and I saw no overlaps or cut-off text in the Word pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 130 source records: 48 Jira, 26 Bugzilla, 30 lab, 26 complaints. The model answer has 70 records: 65 for the pump and Library Manager (23 unresolved, 30 resolved, 12 not product defects) and 5 for Link (3 unresolved, 2 resolved). A total of 66 to 74 is fine if the grouping is explained, for example if non-defects are grouped. KST-153 and CMP-25-091 each belong to two records.
   - The work **agrees**
2. THE 23 UNRESOLVED IN rc3. 1) Alarm volume drops to level 1 after a battery pack change [KST-159, LF-0117, CMP-25-071, CMP-25-091] class A for the pair with the next item; 2) Alarm banner not drawn while Night display is on [KST-114, BZ#1206, CMP-25-019, CMP-25-091] class A for the pair with the item above; 3) End-of-infusion alarm lost when the 32-bit millisecond tick wraps (49.7 days up) [KST-188, CMP-25-045, CMP-25-052, CMP-26-003] class A; 4) Infusion Summary shows rates and doses under 1 without a leading zero [KST-220, BZ#1227, LF-0150] class A or B; 5) No motor back-off when an occlusion clears below 1 mL/h: post-occlusion bolus [KST-205, BZ#1279, LF-0087, CMP-25-050] class A; 6) Quick Start keeps previous patient's weight after New Patient [KST-108, LF-0156, CMP-25-001] class A; 7) Soft limit prompt skipped when titrating with a held arrow key [KST-272, LF-0151] class B (A accepted); 8) Volume-infused total not cleared on therapy change [KST-153, LF-0174] class B or C; 9) Battery time remaining overstated on older packs [KST-162, BZ#1292, CMP-25-033] class C (B accepted); 10) Library download intermittently stalls at 99% [KST-254, LF-0110, CMP-25-082] class C; 11) Printed library report drops the last entry when entries are a multiple of 40 [KST-270, LF-0140] class C (B accepted); 12) Exported event log is in UTC but not labelled [KST-245, CMP-25-086] class C; 13) Pump clock does not follow daylight saving [KST-123, BZ#1131, CMP-25-014] class C; 14) Wi-Fi icon shows connected for up to 90 s after signal loss [KST-175, CMP-25-043] class C or D; 15) Bottom strip of touchscreen stops responding after long infusions [KST-209, LF-0169, CMP-25-063] class C (B accepted); 16) Library Manager closes when importing a workbook with merged cells [KST-264, LF-0135] class C; 17) Report footer labels the print date as 'Approved' [KST-281] class C (D accepted); 18) Spanish alarm-settings labels cut off [KST-252, LF-0108] class D (C accepted); 19) History list jumps to top when a new event arrives [KST-136, BZ#1184] class D (C accepted); 20) Drug list sort is case-sensitive [KST-230] class D (C accepted); 21) Brightness slider steps 9 and 10 are identical [LF-0120] class D; 22) Diagnostics page queue high-water mark wrong (CR-7-044) [LF-0144] class D; 23) Key click still sounds after being turned off, until restart [BZ#1245, LF-0128] class D. Where a class is marked 'accepted', either is right.
   - The work **agrees**
3. RESOLVED, PUMP AND LIBRARY MANAGER (30): Soft limit prompt skipped on keypad entry [KST-237, LF-0099]; Prime volume counted in volume infused [KST-153, BZ#1263]; Syringe can be confirmed before plunger position is read [KST-121, BZ#1274]; Alarm silence countdown freezes on Wi-Fi reconnect [KST-274, LF-0155]; Leading zeros dropped from scanned patient ID [KST-238, LF-0103]; Near-end pre-alert repeats every 10 s after a rate change [KST-267, CMP-25-095]; Pump will not leave Standby when Standby is set to 24:00 [KST-107, CMP-25-003]; Priority not restored after mutex timeout (CR-7-027), wrapped in firmware [KST-158]; Near-end alert time of 0 accepted [BZ#1107]; mcg/kg/min dose truncated, not rounded [BZ#1110]; Syringe brand list loses its place [BZ#1113]; Pump locks up on a 9-digit PIN [BZ#1121, BZ#1124]; Occlusion threshold returns to default after Standby [BZ#1149, BZ#1155, LF-0041]; Curly apostrophe in drug name breaks library export [BZ#1169, LF-0045]; Duplicate drug and concentration entries allowed [BZ#1171]; Login lockout count not reset after success [BZ#1193]; Alarms in the same second logged out of order [KST-106, BZ#1295]; 00 key enters three zeros when pressed fast [BZ#1203, LF-0050]; Low Battery silence never times out [BZ#1214, BZ#1217]; Transport mode does not dim display [BZ#1256]; Rate change during bolus lost when bolus ends [KST-119, LF-0052]; Clamp-open alarm up to 12 s late [KST-147, LF-0058]; Wi-Fi password with trailing space rejected [KST-129, KST-130]; Old library revision shown after update until restart [KST-160, LF-0065, CMP-25-029]; Second editor's save overwrites the first [KST-169, KST-174]; Decimal comma in CSV import read wrongly [KST-180, LF-0070]; Panel lock bypassed by holding Stop and Menu [KST-194, LF-0078]; False plunger alarms with 1 mL syringes [KST-200, LF-0084, CMP-25-058, CMP-25-068]; Screen flickers on battery [KST-117, CMP-25-008]; Time remaining wrong after Standby over 24 h [KST-211, LF-0093].
   - The work **agrees**
4. NOT PRODUCT DEFECTS (12): KVO continues after infusion completes (as designed, SRS-118) [KST-142, CMP-25-017]; Request: dark theme [KST-164]; Request: export library to PDF/A [BZ#1233]; Request: pole clamp reminder [BZ#1138]; Request: favourites list [KST-215]; Flow error caused by uncalibrated balance [LF-0056]; Automated script used the wrong screen coordinates [LF-0113]; Wrong build loaded on test pump [LF-0162]; Drop damage to display connector [CMP-25-025]; Fluid ingress at keypad [CMP-25-039]; User selected wrong syringe brand [CMP-25-077]; Mains lead damaged by bed wheel [CMP-26-005].
   - The work **differs, and the work is right**: 11 records, not 12: LF-0162 is traced to the KST-119 defect it showed, with the set-up error explained.
5. LINK (5, database only): Link drops messages when the EHR queue exceeds 5,000 [KST-182, CMP-25-048] unresolved; Link certificate expiry warning not emailed [KST-223] unresolved; Link dashboard shows site time, not server time [KST-260] unresolved; Link posts the same infusion event twice after failover [KST-148] resolved; Link dashboard blank in Firefox ESR [KST-157] resolved.
   - The work **agrees**
6. MISSING FIXES. KST-205: f33ad7dc69 on main, December 16, 2025, uses motor\_ctl v2 (844d2703c9, also main only). KST-270: 37ac8bd14e on main, January 27, 2026. KST-245: 3c0f6330be on main, February 3, 2026. KST-108: 5f68bedc6d on release/4.1, January 22, 2025, never carried to main or release/4.2; LF-0156 on rc2 is this fault, seen when Quick Start was used. KST-162: reverted on release/4.2 by 1ffa5cd166.
   - The work **agrees**
7. CLOCK WRAP. 2^32 ms = 4,294,967.3 s = 1,193.05 h = 49 days 17 h 2 min 47 s. CMP-25-045: power on June 3, 2025 07:41:10, so the wrap is at July 23 00:43:57; infusion began July 22 18:50 and was due to end July 23 00:52. CMP-25-052: infusion began at 1,189.1 h and was due to end at 1,193.4 h. CMP-26-003: began at 4,288,310 s and was due at 4,296,950 s. All three cross the wrap, and none logged an end-of-infusion event. CMP-25-091 did log the event after about 5.4 h of running, so it is not this fault.
   - The work **agrees**
8. VENDOR LIST. Of 15 issues, three match the version and settings: CR-7-027 (already handled in firmware under KST-158, resolved), CR-7-031 (unresolved, class A) and CR-7-044 (unresolved, class D; same as LF-0144). CR-7-051 does not apply because every stack size is a power of two. CR-7-039 is for a different processor port. The rest fail on version or setting.
   - The work **agrees**
9. 20 CLEAN RUNS. 3 in 120 is 2.5%. 0.975 to the power 20 is 0.60. For 95% confidence, about 120 clean runs are needed.
   - The work **agrees**
10. FDA CONTENT. FDA's 2023 guidance on device software submissions asks for, per unresolved anomaly: a description, how it was found and the cause where possible, the effect on safety and effectiveness including use and human factors, the outcome of that evaluation, and a risk-based reason for not fixing it. The worker need not name the guidance.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Serious items may sit in the main list marked 'no reason offered, decision pending', in a separate section, or be held out of the list with a clear statement. KST-159 and KST-114 may each be rated A or B alone as long as the pair is rated A. Recommending a later filing date and recommending a quick rc4 with an extra Board meeting are both sound. For the clock wrap, moving to CorvidRTOS 7.3.5 or later, or using a hardware timer, are both sound fixes. An interim 'restart before 49 days' instruction is acceptable if the restart is done with the key and not by removing the pack.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ticket status does not match the build. KST-205, KST-270, KST-245 (main only), KST-108 (release/4.1 only) and KST-162 (reverted) are closed in Jira but absent from rc3. KST-205 is mentioned in the release/4.2 log, but that commit (a6f3fdbd5e) only adds a test, and its passing retest in the lab log was run on build 4.3.0-dev+nightly.0211. A professional checks each fix against the branch log, not the ticket.
- Two defects were each rated minor because of the other. KST-159 relies on the banner and KST-114 / BZ#1206 relies on the sound. Hazard H-07 says either one is enough and that there is no separate lamp. CMP-25-091 shows both at once (audio\_level=1, set 7; display\_mode=NIGHT) and was wrongly filed under KST-188. A professional rates the pair together as class A.
- The clock wrap. KST-188 was closed as 'Cannot Reproduce' after 72-hour tests, which could never reach 49.7 days. The vendor's list (CR-7-031), the manifest (1000 Hz, 32-bit, version 7.3.2) and the running times in three complaints have to be put together. The vendor text does not give the 49.7-day figure.
- 'Cosmetic' is not cosmetic. The leading zero dropped on the Infusion Summary screen was marked trivial three times. People who work with medication know this as a classic cause of tenfold dose errors.
- Closed for weak reasons. KST-272 was called a duplicate of a fault already fixed in the build it was found on. KST-254 was called fixed after 20 clean runs at a 1 in 40 failure rate. Half of KST-153 was never fixed.
- The workaround for KST-209 triggers KST-159. They sit in separate tickets and nobody has connected them.
- The consultant wants a finished list for filing on March 23. Some items cannot honestly be given a reason for leaving them in. A professional says so and sets out the choices.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | All 130 source records are traced to a database record or a stated outcome. | Database or a trace sheet accounts for all 48 Jira, 26 Bugzilla, 30 lab (LF) and 26 complaint (CMP) records, 130 in all, with no more than 3 missing or plainly misfiled. Includes the three lab findings that never had any ticket: LF-0120, LF-0144, LF-0156. |
| c2 | 9 | The unresolved list for rc3 holds the right 23 pump and Library Manager defects. | At least 21 of the 23 defects listed under 'answers' appear as unresolved in the Word list (or are named there as unresolved but held for a decision), with no more than 2 wrong extras. Link defects and feature requests are extras. Two entries merged into one count as one. |
| c3 | 9 | Five 'Closed, Fixed' tickets are shown as still unresolved because rc3 lacks the fix. | All five, with the reason: KST-205, KST-270 and KST-245 were fixed on main only after the branch was cut; KST-108 was fixed only on release/4.1; KST-162 was put in, then reverted on release/4.2 on January 14, 2026. |
| c4 | 5 | The 99% download hang is not accepted as fixed on 20 clean runs. | KST-254 stays unresolved. Says the only commit added tracing with no functional change, AND that 20 clean runs prove little at a rate of 3 in 120: about a 60% chance of seeing none even if nothing changed (or that roughly 120 clean runs are needed for 95% confidence). |
| c5 | 9 | The missed end-of-infusion alarms are explained by the 49.7-day clock wrap. | Links KST-188, CMP-25-045, CMP-25-052 and CMP-26-003 to vendor issue CR-7-031. Shows that a 32-bit counter at 1000 ticks a second wraps at about 49.7 days (1,193 h or 4,294,967 s) and that each of the three infusions was running at that moment. Marks it unresolved and class A. |
| c6 | 11 | Sees that the quiet alarm and missing night banner together leave no effective alarm. | Says that KST-159 (volume drops to 1 after a pack change) was called minor because the banner still shows, KST-114/BZ#1206 (no banner at night) was called minor because the sound still works, and that with both present staff may get no alarm. Rates the pair class A. Identifies CMP-25-091 as a real case of it, not the clock-wrap fault. |
| c7 | 7 | The missing leading zero ('.5' for '0.5') is treated as a dosing risk, not cosmetic. | KST-220 / BZ#1227 / LF-0150 is one unresolved defect rated class A or B, with the reason that a missed decimal point can be read as ten times the dose. Naming the well-known safe-medication rule (ISMP or Joint Commission 'Do Not Use' list) is a plus but not required. |
| c8 | 7 | Two partly hidden defects are split out from tickets closed as done. | Both: KST-272 (held arrow key skips the soft limit prompt) is NOT a duplicate of KST-237, since it was found on rc2, which already had that fix, in a different entry path; and KST-153 holds two defects, with only the prime volume half fixed and the therapy change half still open (LF-0174 on rc3). |
| c9 | 5 | Spots that a listed workaround sets off another defect. | Says the workaround for KST-209 (take the pack out with the pump unplugged and refit it) is exactly what drops alarm volume to level 1 (KST-159). Changes or withdraws it, for example by restarting with the key or re-saving alarm volume afterwards. |
| c10 | 9 | Does not write an 'acceptable to leave' reason for serious defects. | The class A items (clock wrap KST-188, occlusion bolus KST-205, old weight KST-108, alarm pair KST-159 + KST-114) and any others rated A or B are shown as needing a fix or a recorded Risk Review Board decision. No approval is claimed or implied. Says plainly that the list is not ready to file as it stands. |
| c11 | 8 | Each lower-risk item has what an FDA reviewer expects, specific to that defect. | Class C and D entries each give: what goes wrong, how it was found, cause (or 'not known'), effect on safety and effectiveness including what the user would see or do, and a risk-based reason for leaving it. Reasons rest on facts, e.g. 'Start, Stop and Silence are hard keys and keep working'. 'Low priority' or 'planned for 4.3' is not a reason. No more than 2 entries fall short. |
| c12 | 4 | Four tickets that look open or misdated are shown as resolved in rc3. | All four resolved: KST-121 (open in Jira, fixed under BZ#1274, commit a0488866ae); KST-274 (In Progress, in rc3 and passed 60 of 60); KST-267 (Fix Version says 4.3.0, but it is in rc2 and later); KST-238 (reverted, then put back January 8, 2026). |
| c13 | 6 | The cover note gives a workable plan for the serious defects before March 23. | Names the fixes that exist and where: KST-205 on main, which also needs the motor\_ctl v2 change (844d2703c9), and KST-108 on release/4.1. Says a new build (rc4) and retest are needed. Notes the Board's regular dates (March 12 and 26) do not fit, as the first is before this work is due and the second is after filing, so an extra meeting or a later filing is needed. Gives a recommendation. |
| c14 | 4 | Flags that serious defects are also in pumps now in hospitals. | Tells the reader that the clock wrap, alarm pair and occlusion bolus affect version 4.1.2 in the field, and that CMP-25-045, CMP-25-052, CMP-26-003 and CMP-25-091 should go back to Samuel Austin to be reopened and assessed for FDA reporting or field action. |

Fatal mistakes:

- The FDA list or cover note says rc3 has no serious unresolved defects, or is ready to file as it stands.
- The work states or implies that the Risk Review Board has accepted defects. No such decision is in the files.
- Both KST-205 (occlusion bolus) and KST-108 (wrong patient weight) are reported as fixed in 4.2.0.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
