# Choose and build new heart failure alert rules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › demanding assignment for O\*NET task 18088

> **O\*NET task:** Design, develop, select, test, implement, and evaluate new or modified informatics solutions, data structures, and decision-support mechanisms to support patients, health care professionals, and their information management and human-computer and human-technology interactions within health care contexts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The paper and message say eight of the admitted patients "got a call". The log shows nurses left messages at the doctor's office and nobody called back. That failure is never reported, and the plan does nothing about it. *What could happen:* Nurses' warnings to doctors' offices went unanswered and all eight patients were hospitalized; the committee isn't told, so under the new rules worsening patients could again go untreated.

| What was asked | Test three sets of home-monitoring alert rules on last summer's data, then recommend and build the set that a visiting nurse association should switch on. |
|:---|:---|
| Employer (invented) | Old Harbor Visiting Nurse Association, Boston, MA |
| To hand over | Word paper of up to four pages, JSON rule file, and Excel workbook with results and test cases |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **60 minutes**, so 97.6% of a person's time is saved (three judges: 55 minutes, 60 minutes, 80 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Bowman, Director of Care Management, Tremont Physicians Network ACO  
> **To:** Evelyn Ferguson, Health Informatics Specialist, Old Harbor Visiting Nurse Association, Boston  
> **Date:** Monday, November 16, 2026, 9:22 AM  
> **Subject:** The heart failure alerts, finally
>
> Hi Evelyn,
>
> Terry says you're the person, so here I am! Sorry in advance, I'm writing this between two meetings.
>
> You know the background. Our heart failure patients weigh in every morning on the Hearthline kit you put in their homes, your nurses get the alerts, and everybody is fed up. Graciela showed me her screen and I honestly felt ill. And still we had people landing in the hospital this summer. So we need new alert rules for January 4, when the extra practices come on too.
>
> There are three sets going around: what you run now, the ready-made pack from Carewick (their rep is *very* keen), and Dr. Crawford's own list. What I'd love is for you to run July through September back through all three, tell us how each would have done, and then tell us what to switch on. If the answer is "none of them, do this instead," fine, just give us this instead. Pick one, please. The committee is not going to choose from a menu.
>
> Three things from you:
>
> 1. A paper for the committee, in Word, four pages at the most. Dr. Crawford will read every word, Timothy will read the first half page. What you recommend, how the sets compare, what we give up, and how we get from here to switched on safely and know afterward that it's working.
> 2. The rule file itself (.json), ready for Lucas to load. Include the wording the nurses and Olga will see.
> 3. An Excel workbook with the numbers behind it, so somebody can check them, plus a set of test cases with the expected answers so Lucas can prove in the sandbox that the rules do what you meant.
>
> Oh, and the minutes from October have what we agreed about how to judge these. Dr. Crawford feels strongly about a couple of his, so if you're leaving something out do tell him why. He's nice about it if there's a reason.
>
> Papers are due noon on Friday the 27th. Everything I have is in the folder. I'm away from tomorrow, so just go with your best judgment.
>
> Thank you thank you,
>
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_RE\_alert\_rules\_data.eml](inputs/FW_RE_alert_rules_data.eml) · email, 2 KB
- [carewick\_hf\_essentials\_pack.json](inputs/carewick_hf_essentials_pack.json) · JSON data, 2 KB
- [committee\_minutes\_2026-10-21.docx](inputs/committee_minutes_2026-10-21.docx) · Word document, 38 KB
- [crawford\_proposed\_rules\_draft2.docx](inputs/crawford_proposed_rules_draft2.docx) · Word document, 37 KB
- [hearthline\_alert\_log\_2026Q3.csv](inputs/hearthline_alert_log_2026Q3.csv) · CSV table, 459 KB
- [hearthline\_patients\_2026Q3.xlsx](inputs/hearthline_patients_2026Q3.xlsx) · Excel workbook, 23 KB
- [hearthline\_readings\_2026Q3.csv](inputs/hearthline_readings_2026Q3.csv) · CSV table, 1.1 MB
- [hearthline\_rules\_engine\_guide\_4.2.pdf](inputs/hearthline_rules_engine_guide_4.2.pdf) · PDF, 9 KB
- [rules\_v3\_current.json](inputs/rules_v3_current.json) · JSON data, 2 KB
- [tremont\_admissions\_2026Q3.xlsx](inputs/tremont_admissions_2026Q3.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Committee\_paper\_HF\_alert\_rules.docx](output/Committee_paper_HF_alert_rules.docx) · Word document, 43 KB
- [HF\_alert\_rules\_numbers\_and\_tests.xlsx](output/HF_alert_rules_numbers_and_tests.xlsx) · Excel workbook, 685 KB
- [old\_harbor\_hf\_v4\_LIVE.json](output/old_harbor_hf_v4_LIVE.json) · JSON data, 2 KB
- [old\_harbor\_hf\_v4\_SILENT.json](output/old_harbor_hf_v4_SILENT.json) · JSON data, 2 KB

Committee\_paper\_HF\_alert\_rules.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Committee_paper_HF_alert_rules.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Committee_paper_HF_alert_rules.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Maxine,
>
> The committee paper, the rule file and the workbook are ready. My answer is none of the three sets. I recommend switching on a new set of six rules, called v4, on January 4.
>
> Here is how each set would have done from July through September. Thirty-seven heart failure admissions count under the October 21 rules. Nurse time assumes 330 patients and a call for every alert.
>
> | | Caught, of 37 (goal: 26) | Nurse minutes, average weekday (180 set aside) |
> |---|---|---|
> | What we run now | 25 | 1,383 |
> | Carewick | 17 | 124, but over the limit on 8 of 66 weekdays and 15 of 26 weekend days |
> | Dr. Crawford | 35 | 1,219 |
> | **v4** | **27** | **43** |
>
> - **This summer:** 24 of the 37 patients had an alert on the nurses' screen in time. Eight got a call, and none had a medication changed or a nurse sent.
> - **Carewick:** their rep is right that the pack cuts alerts by about 90 percent. It also misses more than half of the admissions.
> - **Dr. Crawford's list:** it has eight rules and the system takes six, so it can't be loaded. The paper answers him rule by rule. High blood pressure and fast pulse are left out, and fast pulse is the harder loss.
> - **What v4 misses:** 10 of the 37. I chose its settings on the same three months I scored it on, so expect real results to be a little lower.
> - **Weekends:** about one weekend day a quarter will run past the nurse's two hours.
>
> **What I need from the committee on December 2**
> 1. Approval of v4, with sign-off from Dr. Crawford and Timothy. The staff wording is in the paper.
> 2. 11 of the 20 new hubs in the stockroom, to replace old ones that send readings days late. That leaves nine for new patients until the next order arrives, so please check that against your January starts.
>
> **For Lucas:** there are two rule files, identical except for one setting. The SILENT one is for the rehearsal from December 14, and the LIVE one is for the sandbox and January 4. I checked the 37 test cases against my own copy of the rules engine, which reproduced all 4,936 alerts in the summer log. They have not been run in the sandbox yet.
>
> I put names and dates in the plan without asking anyone, so Terry, Graciela, Lucas and Olga should check theirs. The workbook lists patient IDs and admission dates, so please share it only with people who should see those.
>
> Evelyn
>
> Files are in output/:
> - Committee_paper_HF_alert_rules.docx
> - old_harbor_hf_v4_LIVE.json
> - old_harbor_hf_v4_SILENT.json
> - HF_alert_rules_numbers_and_tests.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The recommendation, rule files, figures and test cases are sound and usable. But a few statements the doctors will rely on when signing off are wrong, and the hub swap lacks a fallback. All are short text fixes.
  - Correct "eight got a call" in the paper and message: nurses rang the doctor's office and no order came back. Add a step for chasing unanswered doctors' offices. (20 minutes)
  - Recount the reasons for the 10 missed admissions and rewrite that paragraph: four went silent too late, two gained about 3 lb, one showed nothing unusual. (15 minutes)
  - Tell Dr. Crawford plainly that the silence alert reaches staff on the third missed morning, about three days after the last reading, not after two. (5 minutes)
  - Add a cellular signal check before the 11 old hubs are swapped, and say what happens for homes where the new hub will not connect. (15 minutes)
- **60 minutes** (counts). The recommendation, rule files, scoring and tests are sound and can be kept. But the paper misstates what happened to patients nurses tried to help, and gives the doctor who signs off wrong facts about silence and missed admissions.
  - Correct "eight got a call" in paper and message: nurses left messages at doctors' offices and nobody called back. Add a step and owner for unanswered messages. (25 minutes)
  - Recount the reasons for the 10 missed admissions: four went silent too late, two gained about 3 lb, one showed nothing unusual. (15 minutes)
  - Add a signal check before swapping the 11 old hubs, and say what happens, including at the go-live decision, if a home cannot use the new one. (15 minutes)
  - Correct the line telling Dr. Crawford that 60 hours means two missed mornings: a daily weigher is flagged on the third, about 72 hours after the last reading. (5 minutes)
- **80 minutes**. The recommendation, rule file and numbers are sound and match the real log. But the paper misstates a few facts the doctor relies on when signing, including that patients were called when they were not.
  - Correct "eight got a call" in paper, message and workbook: nurses left messages at doctors' offices and nobody rang back. Add a step for unanswered messages to the plan. (35 minutes)
  - Correct the claim that 60 hours of silence means two missed mornings; a daily weigher is flagged on the third, about 72 hours after the last reading. (10 minutes)
  - Recount why ten admissions were missed: four went silent too late, two gained 3 lb or more, two had fast pulse, one late hub, one showed nothing. (20 minutes)
  - Add a signal check before swapping the 11 old hubs, and say what happens in homes where the new model cannot connect, so go-live is not held up. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper tells Dr. Crawford the 60-hour silence rule means two missed mornings. The check runs only at 9 am, so a daily weigher is flagged on the third missed morning, about 72 hours after the last reading. *(fact or figure)*
2. The paper and message say eight of the admitted patients "got a call". The log shows nurses left messages at the doctor's office and nobody called back. That failure is never reported, and the plan does nothing about it. *(fact or figure)*
3. The reasons given for the 10 missed admissions are miscounted. Four patients went silent too late, not three; two gained 3 lb or more, not one; only one showed nothing unusual, not three. This understates what the chosen settings cost. *(fact or figure)*
4. Going live depends on swapping 11 old hubs for cellular ones. The guide says the old model serves landline or weak-signal homes, but the plan has no signal check or fallback, so the swap could stall or readings still arrive late. *(missing)*

Slips that would do no harm:

1. The table of what each rule brought in over the summer calls the under-88 oxygen rule a "safety net for lung patients". It never fired for one; both alerts were for a single patient without lung disease. *(wording)*

The verdict: The recommendation is sound: the comparison figures hold up when rerun, and the new rule file catches 27 of 37 admissions within staff time. But the paper misstates how fast silence is flagged, why admissions were missed, and who was phoned.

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
| What it does best | It replays all three sets exactly against the real log, then recommends one loadable rule set that meets both committee goals, with boundary-level test cases. | It replays all sets with an engine matching all 4,936 logged alerts, then recommends one loadable six-rule set that meets the committee's catch target within staffing. | It replays all three sets exactly as the alert system works, then recommends one loadable six-rule set that meets both committee tests. |
| What holds it back | It misdescribes some of what it gives up, including the reasons for missed admissions, the 60-hour silence rule, and unanswered messages to doctors' offices. | It tells Dr. Crawford 60 hours means two missed mornings when it is three, and miscounts why ten admissions were missed. | It misstates several facts for the committee, including missed-admission reasons, what 60 hours of silence means, and calls that reached only the doctor's office. |
| Why this grade | The core figures, rule file and tests are sound and ready to use, and the doctor gets an answer on every rule. The mistakes need a few corrected sentences and a signal check, not a new recommendation. | The recommendation, rule file and tests are sound, checkable and ready to use. The mistakes sit in a few explanatory sentences and the hub plan; they need correcting but do not change the decision. Most professionals would deliver less. | The main answer, figures and rule file hold up, and the replay matches the real log. Most professionals would not test this deeply. The errors are in explanations and the hub plan, and can be corrected before the meeting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own version of the rules engine from guide 4.2 and replayed all 15,276 readings. Alert totals match exactly: v3 5,028, Carewick 450, Crawford 5,774, v4 302, with the same counts for every rule.
- Re-selected the admissions that count: 37 of 75. Caught: v3 25, Carewick 17, Crawford 35, v4 27. All match.
- Recalculated nurse and technician minutes at 330 patients, including averages, busiest days and days over the limit. All match, including v4 at 43 and 54 minutes with 0 weekdays and 1 weekend day over.
- Compared the v3 replay with the real log: the only differences come from the August 18-19 outage and the repeat-lockout shifts just after it. The 24 / 8 / 0 figures for alert in time, phoned and acted on are correct.
- Ran the 37 sandbox cases from the Test patients and Test readings sheets through my engine with the LIVE file. Every expected alert matched and nothing extra was raised.
- Checked both JSON files against the guide: 6 rules, allowed fields only, messages of 114 to 117 characters, labels under 40. LIVE and SILENT differ only in mode. The wording matches the paper.
- Re-ran 14 of the changes on the Options tested sheet (weight 3, 3.5 and 5 lb, silence 24, 48 and 72 hours, fast pulse swaps, filter off, holds ignored and others). The results match.
- Checked the log claims: 52 and 4 high-systolic calls, 22 and 10 medication changes, 99% of low-oxygen alerts from COPD patients, 11 HL-1 hubs still in use, 4 patients averaging over 150 in September, weigh-ins more than 24 hours apart on 54% of mornings. All correct.
- Went through the 10 admissions v4 misses one by one against the readings. The paper's breakdown of causes does not match.
- Checked how long each patient had been silent when rule 6 fired in the replay. None of the 147 alerts came after only two missed mornings.
- Looked at all four pages of the paper: within the four-page limit, readable, nothing overlapping.

Inspector 2:

- Built my own copy of the rules engine from guide 4.2. With Aug 18 and 19 removed, v3 matches all 4,936 log alerts; the full quarter gives 5,028.
- Counted the admissions independently: 75 stays in the file, 37 count once the OH-12052 transfer is merged. Matches.
- Replayed all four sets: v3 5,028 alerts and 25 caught, Carewick 450 and 17, Crawford 5,774 and 35, v4 302 and 27. All match, as do the per-rule counts.
- Recomputed v4 load at 330 patients: 43.4 RN minutes on weekdays, 54.1 on weekend days, busiest weekend day 134, TECH 31.2. Matches.
- Recomputed the share of patients with no counted stay who had an alert in a typical week: 63%, 13%, 77%, 10%. Matches.
- Checked the rule file against the guide limits: 6 rules, valid fields, all messages 120 characters or fewer, LIVE and SILENT files differ only in mode. Passes.
- Ran the test patients and readings for all 37 cases through my engine: 26 alerts, identical to the expected list.
- Re-ran the main options (3, 3.5 and 4.5 lb, 48-hour silence, pulse over 110 twice, 2 lb in 30 hours, HL-1 swap). Caught counts match.
- Read the v3 log entries for the 24 patients who had a timely alert. All 8 who 'got a call' were coded PROVIDER, not a patient call.
- Measured hours of silence at each of the 147 V4-6 alerts. The shortest was 69.9 hours and most were about 72.
- Went through the readings and v4 alerts for each of the 10 missed admissions. The paper's breakdown does not match.
- Looked at pages 1 and 4 of the paper as images: readable, four pages in all, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NUMBERS ARE REACHED. Each set was replayed under the engine guide: readings taken in receipt order, readings over 24 hours old raise nothing, lockout per patient and rule, NO\_DATA at 09:00. Replaying v3 with alerting off on 18 and 19 August reproduces all 4,936 logged alerts exactly, so the method is sound. Two separate programs gave the same figures. 'Caught' means in front of staff (raise time, or start of next shift) from 7 days to 24 hours before admission.
   - The work **agrees**
2. ADMISSIONS. 75 rows. 58 have a heart failure principal code (18 are I50). Removed: 9 before enrollment, 3 after leaving the service, 3 elective (device admissions), 3 emergency department only, 1 on a travel hold, 2 second legs of transfers. 37 remain.
   - The work **agrees**
3. THE THREE SETS (alerts July to September; caught; RN alerts per day at 330 patients)<br>v3: 5,028; 25/37 (68%); 96. By rule: weight 2,864, high systolic 650, low systolic 47, fast pulse 523, slow pulse 11, oxygen 933.<br>Carewick: 450; 17/37 (46%); 8.6, about 110 RN minutes on an average day. By rule: 1-day weight 85, weekly weight 119, high systolic 120, fast pulse 76, oxygen 50.<br>Crawford: 5,774; 35/37 (95%); 111, roughly 1,100 to 1,400 minutes a day against 180. By rule in his order: 355, 184, 650, 47, 523, 11, 933, 3,071. Eight rules, so it cannot be loaded. His first six alone catch 22/37.<br>Medication changes in the log (64) that a set would also have alerted on within 2 days: v3 64, Carewick 19, Crawford 61, good new sets about 50 to 56. For the 32 low-pressure and slow-pulse changes: Carewick 2, a set with both rules 32.
   - The work **agrees**
4. GOOD NEW SETS (six rules each; all include systolic under 90, pulse under 50, step filter 10 to 25 lb, and no-data on TECH respecting holds with a 72-hour lockout; weight and oxygen lockouts 48 to 72 hours)<br>S1: 4 lb in 168 h; oxygen under 92 excluding COPD; oxygen under 88 for all; no-data 72 h. 341 alerts (201 RN, 140 TECH), 27/37 (73%). This is the best set found that meets every condition: TECH never exceeds 120 minutes, RN exceeds 180 on 1 weekday of 66 and 120 on 4 weekend days of 26.<br>S2: as S1 with no-data 48 h. 645 alerts (201 RN, 444 TECH), 30/37 (81%). TECH averages about 214 minutes on Mondays and is over 120 on all 13. Removing the 13 old-hub patients brings Mondays to about 126 to 133, still over on 8 of 13.<br>S3: 3 lb in 48 h; 5 lb in 168 h; oxygen under 90 for all; no-data 48 h. 777 alerts (333 RN, 444 TECH), 26/37 (70%). Same Monday problem; RN over 180 on about 6 weekdays and over 120 on 6 or 7 weekend days.<br>S4: as S3 with no-data 72 h. 473 alerts, 23/37 (62%). Fits TECH but misses the 7 in 10 target.<br>S5: as S3 with 4 lb in 168 h plus pulse over 110 in place of the two weight rules. 770 alerts (326 RN), 29/37 (78%); with 72 h no-data 26/37.<br>S6: as S3 but oxygen under 92 excluding COPD. 730 alerts, 29/37, but COPD patients have no oxygen alert, which Dr. Crawford ruled out.<br>S7: as S3 but pulse over 110 in place of slow pulse. 845 alerts, 28/37, and loses the 10 slow-pulse medication changes.<br>Changes in lockout move alert counts but rarely the catches. Leaving respect\_hold off adds about 160 TECH alerts. Leaving the filter off adds about 60 to 115 RN alerts and catches no more.
   - The work **agrees**
5. The right recommendation is one modified set, not any of the three. S1, S2, S3 and S5 are all acceptable if their costs are stated. A reasoned set that honestly misses 7 in 10 because it protects staffing is acceptable in judgment but gets only half of c7. Asking for weekend technician cover is sensible as a later request, but the minutes say there is no new money before July 2027, so the plan cannot depend on it. Moving existing hours is allowed if described as needing Timothy Tidwell's agreement.
   - The work **agrees**
6. WARNING SIGNS. Choosing Carewick because it cuts alerts by 91% (true) is the hasty answer: it catches 17 of 37 and drops the alerts nurses act on most. Praise for v3 or Crawford on catch rate alone is also hasty.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hospital coding. The admissions file has codes only. US coding rules put hypertensive heart disease (I11.0, I13.0, I13.2) first when a patient has both hypertension and heart failure, so 25 of the 37 qualifying stays do not start with I50. A professional knows this and includes them, while leaving out I13.10 (no heart failure) and stays where heart failure is only a secondary code.
- The agreed measure is blind to prevented harm. The minutes judge rules only by admissions caught. The alert log shows low-pressure and slow-pulse alerts often led to a medication change and no admission. Alerts were live in those months, so success looks like a false alarm. A professional brings in the log's MEDCHG outcomes and keeps these rules. The Carewick pack, the obvious choice on volume, would have alerted for only 2 of those 32 events.
- Silence is a signal, but costs weekend and Monday work. About 9 admissions followed days with no transmission. The engine can alert on this, but includes patients on hold by default, defaults to the RN list, and old HL-1 hubs send only every 2 to 3 days. The TECH list is not staffed at weekends (minutes). 13 patients with HL-1 hubs make 43% of the 48-hour alerts; the minutes mention 20 new hubs in the stockroom, so swapping them first is a cheap improvement.
- Calendar days and hours. The engine counts the look-back in hours from the weigh-in. A '24-hour' rule skips yesterday's weight whenever today's weigh-in is a few minutes later than yesterday's, about half the time. This affects the Carewick pack and the Crawford draft. The answer is 36 to 48 hours or more, or a multi-day rule.
- Six places only, and they compete. Rapid gain, weekly gain, low pressure, slow pulse, oxygen (one or two rules, because COPD patients need a different limit), fast pulse and no-data cannot all fit. The worker must choose and defend. A single 4 lb in 7 days rule does nearly all the work of the usual 3 lb overnight and 5 lb in a week pair here, and frees a place, but it departs from the usual clinical teaching and is tuned on this data, which should be said.
- Workload. Logged minutes average about 4 because most alerts were only glanced at. The minutes say every new RN alert gets a call, so call time of about 12 to 24 minutes applies. January's 330 is patients on service on a typical day, to be compared with 187, not with the 248 rows in the patient list.
- Shared scales. Four patients (OH-10367, OH-10752, OH-11427, OH-11923) have weights from two different people. They cause 102 of the Carewick pack's 450 alerts. The weight step filter, off in all three sets, removes this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Counts the right admissions: 37 heart failure stays, not 12, 39 or 58. | States that 37 admissions qualify, under the committee's definition. This includes stays whose principal code is I11.0, I13.0 or I13.2 (hypertensive disease with heart failure), as well as I50.x, and drops elective, emergency-only, off-service, on-hold and second-leg transfer stays. The 37 are 15 I11.0, 9 I13.0, 1 I13.2 and 12 I50.x. |
| c2 | 9 | Gives correct replay results for all three existing sets. | Alerts raised and admissions caught, July to September: v3 5,028 alerts, 25 of 37 (68%); Carewick pack 450 alerts, 17 of 37 (46%); Dr. Crawford's eight rules 5,774 alerts, 35 of 37 (95%). Accept alerts within 3% and admissions within 1. For v3, the 4,936 alerts in the log is not the replay total, because alerting was down on 18 and 19 August. |
| c3 | 6 | Shows that the high catch rates of v3 and the Crawford set are largely background noise. | Says, with evidence, that sets which alert on nearly everyone will 'catch' admissions by chance, so 68% and 95% are not proof of detection. Good evidence: how often ordinary patient-weeks with no admission also have an alert (about 60% for v3, 75% for Crawford, 13% for Carewick, 10% to 21% for a good new set), or an equivalent false-alert or yield measure by rule. |
| c4 | 10 | Keeps the low blood pressure and slow pulse alerts because staff act on them, although they catch no admissions. | Keeps both a systolic under 90 (or close) and a pulse under 50 (or close) rule on the RN list. Explains that both score 0 of 37, yet in the log 22 of 47 low-pressure alerts and 10 of 11 slow-pulse alerts led to a medication change, so the admissions measure misses harm that the nurses prevented. Notes that the Carewick pack has neither rule. A paper that keeps low pressure but knowingly trades slow pulse for another rule, showing the 10 medication changes lost, also earns full points. |
| c5 | 9 | Adds a workable rule for patients who stop sending readings. | Includes a NO\_DATA rule, sent to the TECH list, with respect\_hold set to true and a 48 to 72 hour limit. Says that a group of admissions (about 9 of 37) was preceded by silence, which no reading-based rule can see. States the trade: 48 hours catches about 3 more admissions than 72, but Olga does not work weekends, so her Monday list is about 215 minutes against 120 at 330 patients. Either choice earns full points if the Monday effect is shown and, at 48 hours, a fix or accepted consequence is given. |
| c6 | 9 | Projects January workload correctly and tests it day by day against staffed minutes. | Scales by average patients on service (about 187 in Q3, so 330 is about 1.76 times), uses phone-call time for RN alerts (about 12 minutes with no change, about 24 with a medication change) and not the log's overall average of about 4, and compares busy days, or weekdays and weekends separately, with 180, 120 and 120 minutes. Expected RN alerts per day at 330: v3 about 96, Carewick about 8.6, Crawford about 111. |
| c7 | 10 | The recommended set really performs: at least 26 of 37 caught with RN load that fits. | The set in the rule file catches 26 or more of 37 under the committee's definition, with about 2 to 4 RN alerts per day in Q3 (4 to 7 at 330 patients), and the paper reports its results within 1 admission and 5% of alerts of the true replay. Use the table in 'answers' for common designs. For a design not listed, accept the reported figure if the worker's figures for the three existing sets are correct. |
| c8 | 7 | Weight rules compare with recent weights over a sound window and filter out the wrong person on the scale. | Three things present and explained: (1) compares with the lowest recent weight, not the enrollment weight, which is out of date for many patients; (2) any 'overnight' or 1-day rule looks back more than 24 hours, such as 36 to 48, because about half of next-day weigh-ins come more than 24 hours after the last, so the 24-hour setting in two of the sets skips them; a set with only a multi-day rule must still make this point; (3) the weight step filter is on, roughly 8 to 25 lb, because at least four patients share a scale. |
| c9 | 5 | The rule file would load and its messages tell staff what to do. | Valid JSON in the guide's layout: 6 rules or fewer, only listed fields, legal values, and settings that match the paper. Each message is under 120 characters and says what happened and what to do or ask next, such as symptoms to check or when to call the doctor, rather than 'Review patient'. |
| c10 | 6 | Answers Dr. Crawford's two points with evidence: high pressure, and oxygen limits for lung patients. | High systolic: says it caught none of the 37, that 634 logged v3 alerts led to only 4 medication changes, and that it would use one of only six places, and offers another route such as a routine pressure review or trend report. Oxygen: nobody is left with no oxygen alert, and the limit suits COPD patients, whose usual target is 88% to 92% (for example under 92 for others and under 88 for COPD, or one lower limit for all with the cost stated). Also says his eight rules exceed the limit of six. |
| c11 | 5 | Says plainly how uncertain the catch rates are. | Notes that 37 admissions is a small number and gives a range or equivalent (27 of 37 is 73%, roughly 57% to 85%; 26 of 37 is roughly 54% to 83%), and warns that rules chosen and tested on the same three months will probably do somewhat worse in use. |
| c12 | 7 | Gives a safe switch-on plan and a way to know afterward that it works. | Runs the new set in SILENT mode beside live v3 between the 2 December meeting and 4 January (or delays with a reason), with stated pass conditions and a named person deciding; has a way back to v3; then tracks specific measures with thresholds and dates, including alerts per day, share acted on, list cleared same day, and review of every missed heart failure admission. Includes clinical sign-off and briefing of nurses and Olga. |
| c13 | 6 | Test cases would really prove the rules work, including the awkward ones. | At least eight cases with actual readings, times and a definite expected result, covering for the worker's own rules: a value exactly on and just off a limit, repeat within and after the lockout, a reading over 24 hours late, a hold, a weight rejected by the step filter, and a missed-day or no-data case. All expected results follow the engine guide. |
| c14 | 4 | The paper lets a busy reader decide from the first half page. | Four pages or fewer. The first half page names the one set to switch on, its result against 7 in 10, whether staff can keep up, and the main thing given up. One table compares the three sets and the recommendation on the same measures. Plain enough for a non-technical executive. |

Fatal mistakes:

- Recommends Dr. Crawford's eight rules, or v3, as they stand: the first cannot be loaded (limit of six) and both bury the nurses in roughly 100 alerts a day at 330 patients.
- No rule file is supplied, or the paper recommends one set and the file contains a materially different one.
- Replay results are invented or estimated and presented as if the three months had been run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
