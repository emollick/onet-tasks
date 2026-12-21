# Tune the fall quarter's detection rules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21788

> **O\*NET task:** Conduct predictive or reactive analyses on security measures to support cyber security initiatives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure how 14 security alert rules performed over a quarter, fix the noisy or blind ones, test the changes on past alerts, and deliver the updated rules. |
|:---|:---|
| Employer (invented) | Valley Share Services, LLC (credit union service organization), Fort Kent, ME |
| To hand over | Excel tuning workbook and updated Sentinel rule pack (YAML) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Doris Begay <dbegay@valleyshareservices.com>  
> **To:** Pedro Wells <pwells@valleyshareservices.com>  
> **Date:** Wednesday, December 9, 2026, 8:12 AM  
> **Subject:** Fall tuning pass on our detection rules
>
> Good morning Pedro,
>
> I hope you're staying warm. Igor says it was 14 below at his place this morning.
>
> Could you take the quarterly tuning pass this time? Ann and Igor closed nearly 80 alerts a week from September through November, and most of it was the same few harmless things over and over. They've been very patient about it. I also keep thinking about the password spray at Squa Pan in November. Our rule was sitting right there and never made a sound, so please look at that one with the rest.
>
> Please work out how each of our 14 rules did over the quarter, change the ones that need it, and run the changes back over the quarter's alerts so we know what we gain. I care most that nothing real gets lost along the way. Our tuning standard has the counting rules, the targets and what goes in the workbook.
>
> I need two things by end of day Friday:
>
> 1. The tuning workbook (.xlsx)
> 2. The full updated rule pack (.yaml), all 14 rules in one file, ready for Earl to load Monday morning, the 14th
>
> I'll be using the workbook on the 17th when I sit down with the five credit union ops managers, so they may be looking at it over my shoulder.
>
> Everything is in the folder:
>
> - closed alerts, September 1 to November 30
> - hourly failed sign-in counts for the same dates (three or more accounts from one address)
> - the rule pack as it runs today
> - Earl's known infrastructure register
> - Ann's incident and exercise register
> - the tuning standard, SEC-07
>
> Thank you for doing this. Ann has promised you a whoopie pie if the Canadian cell towers go quiet.
>
> Doris

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Detection\_Tuning\_Standard\_SEC-07\_v1.4.docx](inputs/Detection_Tuning_Standard_SEC-07_v1.4.docx) · Word document, 38 KB
- [alerts\_closed\_2026-09-01\_to\_2026-11-30.csv](inputs/alerts_closed_2026-09-01_to_2026-11-30.csv) · CSV table, 337 KB
- [analytics\_rules\_2026-12-08.yaml](inputs/analytics_rules_2026-12-08.yaml) · YAML, 18 KB
- [incident\_and\_exercise\_register\_2026.xlsx](inputs/incident_and_exercise_register_2026.xlsx) · Excel workbook, 8 KB
- [known\_infrastructure\_register.xlsx](inputs/known_infrastructure_register.xlsx) · Excel workbook, 9 KB
- [signin\_failures\_hourly.csv](inputs/signin_failures_hourly.csv) · CSV table, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [analytics\_rules\_2026-12-14.yaml](output/analytics_rules_2026-12-14.yaml) · YAML, 26 KB
- [detection\_tuning\_workbook\_2026-09\_to\_2026-11.xlsx](output/detection_tuning_workbook_2026-09_to_2026-11.xlsx) · Excel workbook, 81 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Doris, the tuning workbook and the updated rule pack are ready. Please approve the nine changes before Earl loads the pack Monday; the Approval column on the Changes sheet is blank for you.
>
> | | This quarter | After the changes | Target |
> |---|---|---|---|
> | Alerts a week | 77.8 | 18.5 | 25 or fewer |
> | Triage hours a week | 10.5 | 5.4 | 6 or fewer |
> | True positives, exercise included | 41 | 41 kept | none lost |
> | Incidents our rules catch | 8 of 9 | 9 of 9 | |
>
> - **Squa Pan spray:** it tried 6 to 8 accounts an hour, and our rule needed 10. Outside addresses now alert at 6, so the first alert would have come about 11:05 pm on November 9, nine hours before Ann found it. This adds about 11 alerts a quarter, and their triage time is estimated.
> - **Canadian towers:** company phones with MFA on a registered carrier go quiet, which removes 246 alerts. Devices we don't manage still alert.
> - **Core banking after hours:** this rule has run an hour off since the clocks changed on November 1. It flagged tellers closing before 7 pm and missed sessions between 5 and 6 am. Earl should check that hour back to November 1.
>
> **Before Monday**
> 1. I checked the new rules against the exported alerts, not in Sentinel. Earl should run each changed query once first (Follow-up items 1 and 2).
> 2. Is 15 accounts all right as the threshold for branch addresses at the three larger members? It removes 24 password-expiry alerts, but we would miss a spray of 10 to 14 accounts from inside one of those branches. Staying at 10 still meets the targets, at 20.4 alerts a week.
> 3. Is the new-domain rule (VSS-NW-003) all right as hunting only? First have Ann check alert 24751. The PC from the October fake support call looked up a new domain the day before. If that was part of the attack, the rule has to keep alerting.
>
> **Two old alerts Ann should reopen**
> - **24598:** a core session at Long Lake opened at 4:50 am when the badge log shows only the cleaner.
> - **24527:** a cut-off PowerShell command from the same user as the fake support call, three weeks earlier.
>
> **For the 17th:** the first four sheets leave out user, machine and member names, apart from a few general mentions. Keep the Follow-up sheet off the screen, because it names members and machines.
>
> Nearly all the register entries come up for review on March 31. If that date slips, about 40 alerts a week come back.
>
> Files are in output/:
> - detection_tuning_workbook_2026-09_to_2026-11.xlsx
> - analytics_rules_2026-12-14.yaml

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 10 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 minutes**. The counts, rule changes and replay over the quarter are sound, and no real alert is lost. But one rule would probably be refused on loading, and one suspicious alert was left off the follow-up list.
  - Shorten the over-long field label in the rewritten inbox rule to 20 characters or fewer, so the security system accepts the rule on Monday. (4 minutes)
  - Add alert 25028, the unexplained cut-off command at Van Buren on November 17, to the follow-up list so Ann gives it a second look. (5 minutes)
- **10 minutes** (counts). The counts, rule changes and backtest are sound, and no confirmed threat is lost. But one over-long label could stop a rule loading on Monday, and one unexplained alert is missing from the follow-up list.
  - Shorten the alert label ForwardAsAttachmentTo in the rewritten inbox rule to 20 characters or fewer, so Microsoft Sentinel accepts the rule when Earl loads it Monday. (5 minutes)
  - Add alert 25028, the unexplained cut-off command at Van Buren on November 17, to the follow-up list so Ann takes a second look. (5 minutes)
- **11 minutes**. The counts, rule changes and before-and-after check are sound, and no real alert is lost. But one over-long label could stop a rule loading on Monday, and one suspicious alert is missing from the follow-up list.
  - Shorten the 21-character alert label ForwardAsAttachmentTo in the inbox rule (VSS-ID-004) to 20 or fewer, so Microsoft Sentinel does not reject the rule on Monday. (5 minutes)
  - Add alert 25028, the unexplained cut-off command at Van Buren on November 17, to the follow-up list so Ann takes a second look. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The rewritten inbox rule (VSS-ID-004) labels one alert field ForwardAsAttachmentTo, which is 21 characters. Microsoft Sentinel allows 20 at most, so the rule is likely to be rejected when Earl loads the pack on Monday. The label needs shortening. *(does not work)*
2. The follow-up list omits alert 25028, an unexplained, cut-off PowerShell command at Van Buren three weeks after the break-in there. Two matching alerts were sent for a second look. This one should be too, so nobody is prompted to check it. *(missing)*

The verdict: The analysis is sound: the counts check out, no real attack is lost, the missed password spray is now caught and both targets are met. But one rewritten rule has a field label too long for Sentinel, and one unexplained alert is missing from the follow-up list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It cuts weekly alerts from 78 to 18.5, keeps all 41 real ones, catches the missed November spray, and shows the evidence for each change. | It cuts weekly alerts from 78 to about 19, keeps all 41 real detections, and catches the missed Squa Pan password spray. | It cuts alerts from 78 to 18.5 a week, keeps all 41 real detections, and catches the missed Squa Pan spray, with every alert traceable. |
| What holds it back | One label in the rewritten inbox rule is a character too long, so that rule may be rejected at Monday's load. | One over-long field label in the rewritten inbox rule will probably make Sentinel reject that rule when Earl loads the pack Monday. | One label in the rewritten inbox rule is a character too long, so that rule will probably be rejected when Earl loads the pack. |
| Why this grade | Noise falls by three quarters with nothing real lost, exclusions are tightly matched, and the follow-up list is unusually sharp. The overlong label is a quick fix, and the omitted alert still shows as unexplained in the detail. | It follows the tuning standard closely, loses nothing real, is honest about untested parts and spots extra leads. The label fault is a one-minute fix, and the old rule should keep running until then. | It meets every target without losing a real detection, explains the risks plainly, and finds problems others would miss. The overlong label is a one-line fix, and the omitted alert is one gap in a thorough follow-up list. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 14 rules are scored, tested and ready to load, and no real attack is lost. The one alert missing from the follow-up list was already reviewed, its machine scanned clean, and its rule still alerts.
- **Nothing** (the middle answer). All 14 rules are there, no real alert is lost, the missed November attack is now caught and targets are met. One unexplained alert is missing from a side list, but the workbook still shows it and its rule still alerts.
- **Nothing**. All 14 rules are there, every real alert is kept, the missed attack is now caught and targets are met. The one unlisted old alert still shows as unexplained in the workbook and changes no rule or figure.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add alert 25028 (November 17, Van Buren, user u4010, PC VB-WS-022) to the Follow-up sheet for Ann to recover the full command, and mention it in the cover message.
- **10 minutes** (counts). Add alert 25028 to the Follow-up sheet beside 24527 and 24675, asking Ann to recover the full command, and mention it in the message's list of alerts to reopen.
- **12 minutes**. Add alert 25028 to the Follow-up sheet, asking Ann to recover the full command and check for links to October's Van Buren break-in, and mention it in the message.

### Confirmed mistakes

Mistakes that matter:

1. The follow-up list of unexplained alerts omits alert 25028, a cut-off hidden PowerShell command at Van Buren three weeks after the break-in there. It should be listed for a second look beside the two matching alerts, 24527 and 24675. *(missing)*

The verdict: The tuning is sound: noise falls from 78 to about 18.5 alerts a week, every real alert is kept, and the missed password attack would now be caught. One unexplained suspicious command at Van Buren was left off the follow-up list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It cuts weekly alerts from 78 to 18.5, keeps every real one, and catches the missed Squa Pan spray, with each choice shown and reversible. | Cuts alerts from 78 to about 18 a week, keeps every real one, and now catches the missed Squa Pan password spray. | Cuts alerts from 78 to 18.5 a week, keeps all 41 real ones, and fixes the missed Squa Pan spray with narrow, register-based exclusions. |
| What holds it back | The follow-up list leaves out alert 25028, an unexplained cut-off PowerShell command at Van Buren weeks after the break-in there. | The follow-up list leaves out alert 25028, an unexplained cut-off PowerShell command at Van Buren, though it lists two matching alerts. | The follow-up list leaves out alert 25028, an unexplained cut-off PowerShell command at the branch that had been broken into three weeks earlier. |
| Why this grade | Both files are complete, follow the house standard and meet its targets without losing a real alert. It also found a clock fault and other gaps. One missed follow-up alert matters but is quickly added. | Both files are complete, follow the company's tuning standard and lose no real alert. It also spotted a clock error and suspicious old alerts. One unexplained alert is missing from the follow-up list, which is easily added. | Both files are complete and usable, follow the tuning standard, lose no real alert and catch a hidden clock error. It admits the rules weren't run live. One suspicious old alert is missing from the follow-up list. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran all nine rule changes in Python over the 1,011 closed alerts using Active register rows: 781 drop and 230 stay, with no keep/drop mismatch against the Alert detail sheet on any alert
- Recounted the Scorecard by rule (alerts, closures by type, exercise alerts, rates, triage hours): all match, including 77.8 alerts and 10.5 hours a week
- True positives: none of the 35 true positives or 6 exercise alerts is dropped, so 41 of 41 are kept
- VSS-ID-001 threshold tables rebuilt from the hourly counts (outside 3 to 10, branch 10 to 23): all match, and the Squa Pan spray gives 5 rounds at 6 accounts, the first at 10 pm
- After-change totals of 18.5 alerts and 5.4 hours a week, and the all-branches-at-10 alternative of 20.4 and 5.7, all reproduce
- Incident table checked against the register alert numbers: 9 of 9 caught after the change, and alert counts per rule are right
- Rule pack: parses as 14 documents; a diff shows only the nine changed rules and one header line differ; versions and history lines follow SEC-07
- Queries read through for logic (watchlist ReviewBy check, paired exclusions, local-time fix, branch fallback): no error found; not run in Sentinel
- VSS-AP-001 clock claim checked: 27 alerts fall between 6 and 7 pm local after November 1, 14 are month-end batch, and the 5 to 6 am gap is real
- Follow-up sheet: alert lists, counts, dates and addresses match the export; the 84 missing alert numbers are confirmed; unexplained alerts were compared with the full list of Undetermined closures
- Page images 1 to 4 and 14 viewed: readable, no overlaps; the first four sheets hold no user, machine or member names

Inspector 2:

- Recounted all 1,011 alerts by rule (closures, true positives including the 6 exercise alerts, rate, alerts a week, triage hours). Every Scorecard figure matches: 77.8 alerts a week, 10.5 hours a week, 41 true positives.
- Rebuilt all nine changed rules in code against the active register rows and ran them over the closed alerts. 781 dropped, 230 kept, no true positive lost. All 1,011 keep/drop marks match the Alert detail sheet.
- Rebuilt the VSS-ID-001 threshold table from the hourly counts. Outside addresses give 12/13/14/17/23/44/105/253 for thresholds 10 down to 3, and the branch options match too. At 6 all five Squa Pan rounds are caught, with 11 new alerts.
- Checked the after-change totals: 18.5 alerts and 5.4 hours a week, and 20.4 alerts a week if branches stay at 10. All correct.
- Traced all 9 incidents and the October exercise to their alert numbers and rules. The counts are correct.
- Compared the old and new rule packs. There are 14 rules, the YAML parses, the ids are unchanged, the five untouched rules are identical, and versions and history lines follow SEC-07.
- Read the changed queries for logic: ReviewBy expiry, retired scanner, paired conditions, local-time conversion, filter before summarize. No fault found. They were not run in Sentinel, and the work says so.
- Checked the VSS-AP-001 clock claim. 27 alerts fell between 6:00 and 7:00 pm after November 1 and 14 were the month-end batch. Both are correct.
- Checked the Follow-up alert lists and counts (Dell 13, Xplore 4, print servers 7, unmanaged devices 23, admin 19, 84 missing numbers, 43 active register rows). All are correct.
- Compared every undetermined alert outside VSS-NW-003 with the Follow-up sheet. Apart from two labelled duplicates, one is missing: 25028.
- Looked at the rendered Scorecard, Changes and Backtest pages and two of the Follow-up pages. Nothing was cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: 1,011 closed alerts in 13 weeks = 77.8 a week, 136.2 triage hours (10.5 a week), 41 true positives once the 6 exercise alerts (EX-2026-02) are counted, 54 undetermined, overall true positive rate 41/957 = 4.3%.
   - The work **agrees**
2. Rules to tune: VSS-ID-002 (305 alerts, 6 TP, 2.0%), VSS-EP-001 (162, 3, 1.9%), VSS-ID-004 (112, 4, 3.6%), VSS-NW-003 (88, 0, 0%), VSS-EP-002 (73, 2, 2.8%), VSS-NW-001 (62, 2, 3.3%), VSS-AP-001 (58, 1, 1.8%), VSS-NW-002 (56, 2, 3.6%), all 20+ alerts and under 10%; plus VSS-ID-001 (37 alerts, 11 TP, 29.7%) because it missed INC-2026-018. Left alone: ID-003 (7), EP-003 (18), NW-004 (11, protected), ID-005 (22 alerts, 0 TP, protected), EP-004 (0 alerts, silent and protected, needs a test fire).
   - The work **agrees**
3. VSS-ID-001: the missed Squa Pan spray ran at 6, 7, 6, 8 and 7 accounts an hour, so the non-branch threshold must be 6 or lower. At 6 or more the hourly file adds 11 new alerts for the quarter (5 of them INC-2026-018); at 5 or more it adds 32. Branch egress needs its own threshold above 13 (highest benign hour) and no higher than 22 (exercise spray); 15 drops all 24 benign branch alerts and keeps the exercise. Result with 6 and 15: 37 becomes 13 kept + 11 new = 24.
   - The work **agrees**
4. VSS-ID-002: excluding Canada + registered carrier ASN (855, 577, 812, 852) + compliant device drops 246 alerts and leaves 59 (11.1% TP). Carrier ASN alone would lose INC-2026-019's sign-in alert (Rogers, device not compliant); excluding all Canada would also lose those of INC-2026-015.
   - The work **agrees**
5. Paired exclusions from Active register entries: EP-001 full RMM path + valid signature and Veeam on backup servers, 162 to 28 (12.0%); EP-002 service account + its host, 73 to 13 (16.7%); NW-001 active scanners, 62 to 17 (12.5%, the retired 10.23.1.40 stays in, 7 alerts); NW-002 destination + source host, 56 to 10 (20.0%). File name, account or destination alone would lose INC-2026-016 or exercise alerts. Dell updater (13) and print servers (7) go to Earl for registration, not excluded.
   - The work **agrees**
6. VSS-AP-001 uses a fixed UTC-4 offset, wrong since clocks changed on November 1. 27 alerts were 6 pm hour sessions in Eastern Standard Time. Using true local time drops those 27, and svc-corebatch + batch host drops 14 more: 58 to 17, 1.3 a week (meets the 2-a-week test, rate 6.2%). The old rule also missed 5 to 6 am sessions since November 1, which the closed alerts cannot show.
   - The work **agrees**
7. VSS-ID-004 limited to rules that delete, forward out, or move to hiding folders such as RSS Feeds and Conversation History: 112 to 15 with all 4 TP kept (more if finance keywords are added). VSS-NW-003 qualifies for hunting only: 0 TP this quarter and last (71 alerts), T1071 also covered by VSS-NW-004.
   - The work **agrees**
8. Overall after tuning with these choices: 230 alerts kept + 11 new = 241, or 18.5 a week, against a target of 25. Triage on kept alerts is 63.5 hours, 4.9 a week, about 5.2 to 5.4 with the new spray alerts, against a target of 6. All 41 true positives are kept and all nine incidents INC-2026-012 to 020 would be caught by at least one rule.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
