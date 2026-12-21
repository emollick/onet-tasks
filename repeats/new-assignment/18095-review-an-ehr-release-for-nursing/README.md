# Review an EHR release for nursing applicability

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18095 of [Health Informatics Specialists](../../../jobs/15-computing-and-math/15-1211.01-health-informatics-specialists/README.md)

> **O\*NET task:** Analyze computer and information technologies to determine applicability to nursing practice, education, administration, and research.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1211.01-health-informatics-specialists/18095-everyday-review-corvane-9-4-for-nursing-use/README.md).

| What was asked | Judge all 40 changes in a home care charting system upgrade for nursing use, and complete the review workbook the nursing council votes from. |
|:---|:---|
| Employer (invented) | Cabrillo Basin Home Care & Hospice, Los Angeles, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **CLINICAL INFORMATICS WORK ORDER CI-26-0418**
>
> | | |
> |---|---|
> | Opened | Monday, 10/12/2026, 8:41 a.m. |
> | Requester | Regina Miller, Director, Clinical Informatics (rmiller@cabrillobasincare.org) |
> | Assigned to | Clinical Informatics Specialist |
> | Due | Monday, 10/19/2026, end of day |
> | Subject | Nursing applicability review, AtHome 2026.4 |
>
> Halewick sent the 2026.4 release notes. Our production upgrade is Sunday, 11/15. I need the nursing applicability review done for the Nursing Technology Council on 10/22. Homer Kowalski chairs. They vote straight from the workbook, and Clyde Hill builds from it.
>
> What I need:
>
> - Every numbered change in the release notes on the Review sheet, all 40, with a firm recommendation on each. Where a change needs particular settings here, say what they are.
> - Council votes, Training load and Held items sheets filled in.
> - Learning minutes inside Beatriz Crawford's limits for both windows. If something optional doesn't fit in November, move it to the 1/25 window.
>
> Use the blank 2026.4 workbook. Codes and vote rules are on its last sheet. Last quarter's final is attached; match its level of detail. Keep the council motions short enough to read aloud.
>
> We don't get 2026.4 in test until the week of 10/26, so work from the notes.
>
> Hand over: the completed workbook, .xlsx, attached to this work order. No separate memo.
>
> Attached:
>
> 1. Halewick_AtHome_2026.4_Release_Notes.pdf
> 2. 2026.4_Nursing_Applicability_Review.xlsx (blank)
> 3. 2026.3_Nursing_Applicability_Review_FINAL.xlsx
> 4. CBHH_AtHome_Environment_2026-10-09.xlsx (modules, users, tablets, settings, owners)
> 5. Nursing_Policy_Extracts_2026-10-09.docx
> 6. Nursing_requests_open_2026-10-09.csv
> 7. RE_Release_2026.4_training_minutes.eml
>
> Regina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026.3\_Nursing\_Applicability\_Review\_FINAL.xlsx](inputs/2026.3_Nursing_Applicability_Review_FINAL.xlsx) · Excel workbook, 15 KB
- [2026.4\_Nursing\_Applicability\_Review.xlsx](inputs/2026.4_Nursing_Applicability_Review.xlsx) · Excel workbook, 12 KB
- [CBHH\_AtHome\_Environment\_2026-10-09.xlsx](inputs/CBHH_AtHome_Environment_2026-10-09.xlsx) · Excel workbook, 15 KB
- [Halewick\_AtHome\_2026.4\_Release\_Notes.pdf](inputs/Halewick_AtHome_2026.4_Release_Notes.pdf) · PDF, 70 KB
- [Nursing\_Policy\_Extracts\_2026-10-09.docx](inputs/Nursing_Policy_Extracts_2026-10-09.docx) · Word document, 40 KB
- [Nursing\_requests\_open\_2026-10-09.csv](inputs/Nursing_requests_open_2026-10-09.csv) · CSV table, 4 KB
- [RE\_Release\_2026.4\_training\_minutes.eml](inputs/RE_Release_2026.4_training_minutes.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026.4\_Nursing\_Applicability\_Review.xlsx](output/2026.4_Nursing_Applicability_Review.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Regina,
>
> The 2026.4 workbook is done. All 40 changes are on the Review sheet with a recommendation, and the Council votes, Training load and Held items sheets are filled in. Everything is from the release notes; nothing has been tested.
>
> | Recommendation | Changes |
> |---|---|
> | ADOPT-NOV | 21 |
> | ADOPT-JAN | 6 |
> | HOLD | 2 |
> | DECLINE | 2 |
> | NO NURSING ACTION | 9 |
>
> There are nine council votes.
>
> **Act on these before or on 11/15**
> - **Aide tablets (SY-4954):** 46 aide tablets stop working at the upgrade unless Clyde acts first. 25 need replacing from the IT pool, which leaves 5 spares, and 21 need an update.
> - **Tablet sign-out (SY-4951):** The upgrade sets tablets to 5 minutes. Clyde should change that to 15 before the first visits that Sunday.
> - **Aide supervision tracker (AD-4604):** It starts at 14 days for everyone. Patients who receive aide services only need 60.
>
> **Policy revisions:** MM-118 (pump checks) and HSP-322 (drug disposal) must pass at the 12/3 Policy and Procedure Committee meeting. If either fails, that January item stays off.
>
> **Learning minutes:** Every role is within Beatriz's limits. RN-HH, LVN-HSP and AIDE are exactly at theirs in November, and RN-HSP is in January. If RN-HH needs slack, move the fall-risk tool (AS-4216) to January first.
>
> **Judgment calls**
> - **OASIS warnings (AS-4201):** I marked these N because they check data and do not prompt care. A strict reading of your vote rule could make them Y.
> - **Rehospitalization score (AN-4807):** I recommend running it in the background only, with no nurse seeing it. Mei would report to the Council in April 2027; I proposed that date.
>
> **Questions for you and Beatriz**
> 1. Regina, does 4:30 p.m. work as the time for case managers to mark handoff patients (CC-4508)? It is my placeholder, because triage shift times weren't in the files.
> 2. Beatriz, can fingerprint sign-in (SY-3862) go out as a newsletter notice only? IS-407 now allows it, so I have it turning on 11/15. I found no learning time for it, and three roles have no minutes left.
> 3. Beatriz, how will the 24 preceptors be briefed on student co-signing (ED-4707)? Halewick lists no minutes for them. I counted them as users, but their roles aren't in the files.
>
> The workbook is at `output/2026.4_Nursing_Applicability_Review.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 40 changes have firm, well-supported recommendations, settings and votes, and training time stays within limits. One line overstates how many aide tablets are too old, but the decision to wait is unaffected.
- **Nothing** (counts). All 40 changes have sound recommendations with usable settings, training time stays within limits, and votes match the rules. The tablet slip overstates one supporting reason; without Bluetooth devices, that item stays on hold anyway.
- **Nothing**. All 40 changes have firm, well-supported recommendations, the settings match policy, and training minutes fit the limits. The one slip, about aide tablets, overstates a side reason; holding that feature is still right because no Bluetooth devices exist.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Bluetooth vital signs entry and its Council line say no aide tablet can run the required iPadOS 18. The workbook's own plan gives 25 aides newer iPads by 11/13, so it is 139 of 164 that cannot. The hold is still right. *(fact or figure)*

The verdict: All 40 changes get a firm, well-supported recommendation, with correct settings, votes and training minutes inside the limits, so the Council can vote from it. The one slip overstates how many aide tablets are too old for Bluetooth readings, and it changes no decision.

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
| What it does best | Every recommendation is checked against local policy, tablets, licences and training limits, with exact settings the builder can use. | Every one of the 40 changes gets a firm recommendation tied to local policy, tablets, contracts and training limits, with settings the builder can use. | It checks every change against local policies, tablets, contracts and training limits, then gives the exact settings the builder needs. |
| What holds it back | The Bluetooth entry says no aide tablet can run iPadOS 18, though its own plan gives 25 aides newer iPads. | The Bluetooth entry says no aide tablet can run iPadOS 18, though the plan gives 25 aides newer iPads before go-live. | Some Review cells are dense, and the Bluetooth entry overstates that no aide tablet can run the required system. |
| Why this grade | All 40 changes have firm, correct recommendations. Training minutes fit both windows, policy conflicts and risky default settings are caught, and the motions are short enough to read aloud. The one confirmed slip changes no decision. | All 40 changes are decided correctly, training minutes fit both windows, and policy conflicts, old tablets and wrong default settings are caught. Motions are short enough to read aloud. The one slip changes no decision. | All 40 changes get a firm, well-supported decision, training time fits both windows, and the nine motions are short and correct. It catches traps many specialists would miss; the one known slip changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 40 release-note items are on the Review sheet; item numbers, titles and delivery codes match the notes.
- Recomputed Users affected from the Roles sheet for every row: all correct. SY-4954 (46 aides) and ED-4707 (6 educators + 24 preceptors) are deliberate, explained counts.
- Re-added learning minutes by role and window from the Review sheet: they match the Training load sheet, and no role exceeds Beatriz Crawford's limits (RN-HH 45/45 and AIDE 20/20 in November, RN-HSP 45/45 in January).
- Training hours formulas recalculated: 369.1 h in November, 153.0 h in January, 696 users. All correct.
- CC-4508 says RN-HH has 5 minutes left in November. That is true before AS-4216 takes them, and the move to January is sound either way.
- Checked recommendations against policy extracts CL-205, CL-214, MM-118, HSP-322, HSP-340, CL-260, HHA-310, IS-407, RS-105 and ADM-520: consistent, including the 12/03 policy meeting and 12/04 effective date.
- Checked settings: tablet sign-out 15 min, urgent message wait 20 min, aide supervision 14/14/60 days, all eight visit weights and the 25/28 targets, Day of episode plus Three-digit ZIP, score in Background only. All correct.
- Matched the open request log to the Review sheet: every relevant request is cited against the right item.
- Applied the vote rules: the nine Y items each have a line on Council votes, and the N choices are defensible.
- Held items: the status of CC-3418, AD-3522 and SY-3862 agrees with the environment file and IS-407.
- Tablet counts for SY-4954: 25 iPad 5th gen cannot be updated, 21 iPad 6th gen need the update, and the pool of 30 leaves 5. Correct.
- Rendered the workbook and read the three Review pages, Training load and Held items: no cut-off text in the cells.

Inspector 2:

- All 40 release-note numbers, titles and delivery codes are on the Review sheet, and every row has one valid recommendation code: pass
- Users affected recalculated from the Roles sheet for every row: all match (ED-4707 = 6 + 24 preceptors; SY-4954 = 21 + 25 tablets)
- Learning minutes re-added by role and window from the Review sheet: match the Training load sheet and stay inside Beatriz Crawford's limits (RN-HH 45/45 and AIDE 20/20 in Nov, RN-HSP 45/45 in Jan)
- Training hours formulas and totals recalculated: 696 users, 369.1 h Nov, 153.0 h Jan: correct
- Council vote rules applied to every row: the 9 Y items match the 9 lines on the Council votes sheet
- Settings checked against policy: 15-minute tablet sign-out, 14/14/60-day aide supervision, ADM-520 weights and targets, 20-minute escalation, Day of episode plus Three-digit ZIP, Braden cut-off 18, MAHC-10: all correct
- Policy conflicts (CL-214, CL-205, MM-118, HSP-322) and the 12/03 Policy Committee timing: handled correctly
- Open request numbers traced to the request log: correct, none missed that a 2026.4 change answers
- Tablet models and iPadOS checked: the 46 aide tablets, 25 swaps and 5 pool iPads left are right; one statement about iPadOS 18 conflicts with the swap plan
- Held items checked against the CertaLingua contract, the HR interface plan and the IS-407 revision: correct
- Dates and weekdays checked, including 11/15 + 90 days = 02/13/2027: correct
- Review sheet rendered at high resolution: no clipped or overlapping text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendations: 20 ADOPT-NOV (VM-4101, 4115, 4119, 4123; AS-4201, 4208, 4216; WD-4401, 4404; CC-4505, 4511; AD-4601, 4604; EV-4651; ED-4701, 4704; AN-4801, 4804; SY-4951, 4954), 6 ADOPT-JAN (AS-4211, MD-4301, MD-4307, CC-4501, CC-4508, ED-4707), 3 HOLD (VM-4107 no Bluetooth equipment before July 2027; AD-4610 no HR interface until April to June 2027; AN-4807 needs local validation), 2 DECLINE (VM-4112 breaks CL-214; AS-4204 breaks CL-205 and 42 CFR 484.55), 9 NO NURSING ACTION (AS-4213, MD-4304, MD-4310, AD-4607, BL-4901, BL-4904, NX-4971, NX-4974, NX-4981). A different choice among optional items is acceptable if it fits the minutes and is reasoned.
   - The work **differs, and the work is right**: Only AN-4807 differs: background-only running is the local validation needed, and no nurse sees the score.
2. Tablets (SY-4954): 46 aide tablets are on iPadOS 16.7 and stop working on 11/15. 21 iPad 6th gen can be updated to 17; 25 iPad 5th gen cannot and must be swapped from the IT pool of 30. All tablets must sync before the upgrade.
   - The work **agrees**
3. November learning minutes per person: RN-HH 45 of 45, LVN-HH 25 of 30, RN-HSP 35 of 45, LVN-HSP 30 of 30, RN-TRI 10 of 30, RN-WND 45 of 60, AIDE 20 of 20, RN-SUP 35 of 60, RN-QA 20 of 30, RN-INT 10 of 30, RN-EDU 50 of 60, RN-EBP 20. Total 369.1 paid hours. RN-HH has 40 minutes taken by AUTO and ON changes, so only AS-4216 (5 min) fits; Braden suggestions and SBAR go to January.
   - The work **agrees**
4. January learning minutes: RN-HH 20, RN-HSP 45 of 45, RN-TRI 20, RN-WND 10, RN-EDU 15, other roles 0. Total 148.5 paid hours. ED-4707 would take RN-EDU to 65 of 60 in November, and the January window still precedes the 02/01/2027 student start.
   - The work **differs, and the work is right**: RN-WND counts as Field RN for Medications changes, so MD-4307 adds 15 minutes: 25 each, 153.0 hours total.
5. Settings: SY-4951 tablets raised from the shipped 5 minutes to 15 on upgrade day (IS-407), desktops stay at 10. AD-4604 14 days for skilled home health and hospice, 60 days for aide-only home health patients (HHA-310). CC-4501 wait time 20 minutes (CL-260). AD-4601 weights and 25/28 point targets from ADM-520. AN-4801 with Day of episode and Three-digit ZIP both on; otherwise it is a limited data set needing a data use agreement and IRB determination (RS-105).
   - The work **agrees**
6. Council votes, 9 items under the four rules: VM-4107, VM-4112, AS-4204, AS-4208, AS-4211, MD-4301, MD-4307, WD-4401, AN-4807. MD-4301 needs MM-118 revised and MD-4307 needs HSP-322 revised at the 12/03/2026 policy committee. WD-4401 is limited to the 18 RN-WND users because only their iPad Pros have LiDAR.
   - The work **agrees**
7. Held items: CC-3418 closed, replaced by CC-4505 because the CertaLingua contract is active since 09/01/2026. AD-3522 stays on hold, HR interface not built, and AD-4610 depends on it. SY-3862 released, because IS-407 was revised 08/18/2026 to allow fingerprint and face sign-in.
   - The work **agrees**
8. Open requests matched: 19 requests to 18 items. NR-2417 VM-4101; 2420 WD-4401; 2430 AD-4601; 2436 CC-4505; 2439 and 2471 SY-4951; 2444 VM-4123; 2448 AD-4604; 2452 AS-4216; 2455 ED-4701; 2459 VM-4112; 2463 CC-4508; 2466 AS-4208; 2475 AS-4204; 2478 VM-4107; 2481 MD-4307; 2484 ED-4707; 2487 VM-4115; 2490 AN-4801. The other 11 of the 30 are unrelated to this release.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
