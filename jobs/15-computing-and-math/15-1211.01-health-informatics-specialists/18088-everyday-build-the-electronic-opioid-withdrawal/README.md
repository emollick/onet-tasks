# Build the electronic opioid withdrawal flowsheet

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › everyday assignment for O\*NET task 18088

> **O\*NET task:** Design, develop, select, test, implement, and evaluate new or modified informatics solutions, data structures, and decision-support mechanisms to support patients, health care professionals, and their information management and human-computer and human-technology interactions within health care contexts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a clinic's paper opioid withdrawal flowsheet into a loadable electronic form with nine safety alerts, and write the test script a nurse will run before go-live. |
|:---|:---|
| Employer (invented) | Eckington Recovery Medicine, PLLC, Washington, DC |
| To hand over | Two Excel workbooks: completed form import template and test script |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **30 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Curtis Wallace, Clinical Informatics  
> **From:** Brenda Russell, RN, Nurse Manager  
> **Date:** Monday, March 9, 2026  
> **Re:** Electronic COWS flowsheet, FRM-0044
>
> Please build the electronic version of our paper withdrawal flowsheet (F-12) so Frank can load it into Larkfield. I need two Excel files.
>
> **1. The form, in Larkfield's import template.** Form number FRM-0044, short code COWS.
>
> - It carries what NP-07 says to record at each check. COWS wording and points stay exactly as printed on F-12.
> - The nurse enters the pulse rate and the pulse item scores itself.
> - The total adds itself and appears only when all 11 items are scored. Show the score name with it.
> - The alerts are the nine in section 6 of NP-07. Please don't add others. Dennis and Cynthia get enough pop-ups.
> - Use the terms we already have where they fit, and add new ones where they don't.
>
> Frank's export of the naloxone kit form is in the folder if you want to see a finished one.
>
> **2. A test script for Andrea.** She will run it in the training copy, so each case needs what to enter and what she should see, with room for her result, pass or fail, and initials.
>
> - Cover every alert and every cutoff, on both sides, plus the pulse scoring, the total and the score names.
> - Then put in all 23 checks from the February paper sheets, with the correct total and the alerts, if any, each one would set off under rev. 4. Where our handwritten total was wrong, mark it. I know some are.
>
> Training has blank patients ZZTEST-01 to ZZTEST-20. Each can have as many visits as you need, and she can set any date and time.
>
> I need both by end of day Wednesday, March 11. Andrea tests Thursday, Dennis looks at the form Friday, and we go live Monday, March 23.
>
> Brenda  
> brussell@eckingtonrecovery.com
>
> *Attached: NP-07 rev. 4, F-12, Larkfield import guide and blank template, naloxone kit export, term list, February paper checks*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-12\_COWS\_paper\_flowsheet.pdf](inputs/F-12_COWS_paper_flowsheet.pdf) · PDF, 6 KB
- [FRM-0031\_Naloxone\_kit\_export.xlsx](inputs/FRM-0031_Naloxone_kit_export.xlsx) · Excel workbook, 12 KB
- [Feb2026\_paper\_COWS\_checks.xlsx](inputs/Feb2026_paper_COWS_checks.xlsx) · Excel workbook, 10 KB
- [Larkfield\_Form\_Import\_Guide\_8.3.pdf](inputs/Larkfield_Form_Import_Guide_8.3.pdf) · PDF, 11 KB
- [Larkfield\_form\_import\_TEMPLATE\_8.3.xlsx](inputs/Larkfield_form_import_TEMPLATE_8.3.xlsx) · Excel workbook, 9 KB
- [NP-07\_Office\_Buprenorphine\_Start\_rev4.docx](inputs/NP-07_Office_Buprenorphine_Start_rev4.docx) · Word document, 39 KB
- [observation\_terms\_2026-03-06.csv](inputs/observation_terms_2026-03-06.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FRM-0044\_COWS\_import.xlsx](output/FRM-0044_COWS_import.xlsx) · Excel workbook, 18 KB
- [FRM-0044\_COWS\_test\_script.xlsx](output/FRM-0044_COWS_test_script.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Brenda,
>
> Both files are ready: the form for Frank to import, and Andrea's test script. I can't open Larkfield from here, so the import itself is untested. I checked the form against the import guide's rules and ran every scored check in the script through its formulas in a simulation. The totals and alerts matched NP-07.
>
> **The nurse must sign the check before charting the first dose.** If the dose goes on the MAR first:
> - The open check turns into an "after" check.
> - The precipitated withdrawal alert then has no score to compare with for that visit.
> - The recheck task closes early.
>
> The "time and score met" banner tells the nurse to sign first, and cases 12.7 to 12.9 show Andrea what happens. Please cover it with Andrea and Gregory before March 23.
>
> **Four February totals were wrong:**
>
> | Sheet | On paper | Correct | Effect under rev. 4 |
> |---|---|---|---|
> | 26-012, check 2 | 11 | 12 | 12 meets the starting score; 11 would not |
> | 26-015, check 1 | 16 | 15 | None; pulse 100 scores 1, not 2 |
> | 26-018, check 1 | 12 | No total | Tremor was left blank |
> | 26-019, check 3 | 17 | 18 | Up 5 from before the dose, so it sets off the precipitated withdrawal alert; 17 hides it |
>
> The term list says paper totals are typed into Larkfield after the visit, so these charts may need correcting too.
>
> **For Dennis on Friday**
> - At 25 or more with the wait met, the nurse sees both "Get the provider" and the "time and score met" banner, as section 6 is written. Sheet 26-017, check 2 is a real example. Is that what he wants?
> - A check can't be signed until every required field, including all 11 items, is filled. If a patient leaves by 911 partway through, that check can't be signed. Where should the nurse chart it?
>
> **For Frank**
> - There are 14 new terms: items 2 to 11, the check time, the kind of opioid, whether last use is an estimate, and alcohol/benzo. Everything else uses existing terms.
> - I set the lowest allowed respiratory rate and SpO2 to 0. The existing terms refuse a rate under 4 or an SpO2 under 50, which would block the breathing alert when it matters most. Case 7.9 tests this.
> - Andrea needs a test provider sign-in to see the provider pop-ups, and buprenorphine orders on the patients listed on her first page.
>
> The other alerts wait until respiratory rate, SpO2 and alertness are entered, so that nothing else shows with the breathing alert.
>
> The script has 97 cutoff steps, then the 23 February checks and their 9 doses. Its last sheet shows which cases cover each alert and cutoff.
>
> Files are in output/:
> - FRM-0044_COWS_import.xlsx
> - FRM-0044_COWS_test_script.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form follows the clinic's protocol and the import rules, with exactly the nine agreed alerts. The test script covers every cutoff and all 23 February checks, and correctly marks the wrong paper totals. Frank can load it and Andrea can test.
- **Nothing** (counts). The form follows the clinic's protocol and the import rules, with exactly the nine agreed alerts. The test script covers every cutoff and all 23 February checks, with the wrong paper totals marked correctly.
- **Nothing**. The form follows the import rules and carries exactly the nine agreed alerts with the right cutoffs. The test script covers both sides of each cutoff, and all 23 February checks are correct, with the wrong paper totals marked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form follows the protocol, the paper wording and the import rules, with exactly the nine agreed alerts. The test script covers every cutoff on both sides, and its February totals and alerts all check out. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All nine alerts follow the protocol exactly, and every cutoff is tested on both sides with the exact message the tester should see. | All nine alerts follow the protocol exactly, including blanks, suppression and the four-hour limit, and the script tests each cutoff on both sides. | All nine alerts follow the protocol exactly, including the methadone, four-hour and blank-value traps, and each is tested on both sides of its cutoff. |
| What holds it back | At 97 cutoff cases plus 32 February steps, the script is a long, dense day of testing for one nurse. | The script is long and dense for one day of testing, and the design choices are not summarised for Brenda in a note. | The test script is long and wordy for one day's testing, and design choices such as widened vital-sign ranges are not flagged to Brenda. |
| Why this grade | The form follows the import rules and carries only the nine agreed alerts. The script catches all four wrong paper totals and the traps around blanks, exact cutoffs and dose timing. Most professionals would miss some of these. | The form meets the import rules I checked and matches the protocol. All 23 February totals are right and the wrong paper totals are marked. It avoids traps, such as very low breathing readings being refused, that many professionals would miss. | The form should load as built, its alerts match the agreed protocol, and the script catches all four wrong paper totals. Most professionals would miss some of the subtle alert interactions or boundary tests handled here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The form follows the protocol and import rules, and the test script covers every alert, cutoff and February check correctly. The one gap concerns charting out of order, and the advice to sign first still holds.
- **Nothing** (the middle answer). The form follows the protocol and import rules, and the script covers every alert, cutoff and February check correctly. The message understates one effect of dosing before signing, but its instruction to sign first still holds.
- **Nothing**. The form follows the protocol and import rules, and the script covers every alert, cutoff and February check correctly. The message understates one effect of charting a dose early, but its instruction to sign first still holds.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Correct the message to say an earlier signed score gets used and can trigger a false alarm, then add test steps showing this and update the script's case counts and coverage list.
- **30 minutes** (counts). Correct the message to say an older signed score is used and can trigger a false alarm, then add test steps showing that case and update the step counts.
- **35 minutes**. Correct the message and form help text to explain the older-score false alarm, add a test case with an earlier signed check, and update the script's case counts and coverage list.

### Confirmed mistakes

Mistakes that matter:

1. The message says charting the dose before signing leaves the precipitated withdrawal alert no score to compare. If an earlier check was signed, it uses that older score and can raise a false alarm. The test script shows only the no-earlier-check case. *(reasoning or advice)*

The verdict: The form and test script are accurate and thorough: scoring, all nine alerts, every cutoff and all 23 February checks are right. The one fault is the sign-before-dosing warning, which misses that a late signature can trigger a false withdrawal alarm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All nine alerts follow the protocol exactly, and the script tests every cutoff on both sides with the precise values and messages to expect. | The form encodes all nine alerts exactly as the protocol sets them, and the script tests every cutoff on both sides with exact expected messages. | All nine alerts follow the protocol exactly, and the script tests every cutoff on both sides with precise entries and expected screens. |
| What holds it back | It explains charting the dose before signing only when no earlier check exists, missing that an older signed score could trigger a false withdrawal alert. | The warning about charting the dose before signing misses the case where an older signed score is used and raises a false alarm. | The sign-before-dose warning misses that an older signed score would be used instead, which could raise a false precipitated withdrawal alarm. |
| Why this grade | The form looks ready to import, with correct scoring and alerts. The script covers every cutoff and all 23 February checks, and catches the wrong paper totals. The one gap is an incomplete warning about a workflow slip. | Both files look ready to use. The alerts follow the protocol, all four wrong February totals are caught, and real workflow risks are raised. One warning is incomplete, but its advice to sign first still prevents the problem. | The form follows the import rules and protocol, all four wrong February totals are caught, and the script is ready to run. One warning about charting order is incomplete, but its advice to sign first still holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-added all 23 February checks from inputs: every correct total matches. The four wrong paper totals (26-012 check 2, 26-015 check 1, 26-018 check 1, 26-019 check 3) are the right four and are explained correctly.
- Compared the times, vitals, pulse and item scores in the February script with the source workbook: no transcription differences.
- Wrote my own simulation of NP-07 sections 3, 5 and 6 and ran it over the cutoff cases and February checks: every expected total, score name and A1-A8 alert matched.
- Read the form's formulas and rule conditions against NP-07: waits, starting scores, 30 mg methadone limit, 4-hour window, A1 exclusivity, A3 left off with A2, and A4/A5/A8 left off with A6 are all right.
- Compared item wording and points with the F-12 PDF text: all option wording matches exactly.
- Checked the import guide limits: sheet names, headers, ID, label, help and message lengths, term codes, rule priorities and skip lists. No breaches found.
- Checked terms against the site list: existing active terms are used where they fit, and the count of 14 new terms is right.
- Checked the counts (97 cutoff steps, 23 checks, 9 doses), the list of patients needing orders, and the coverage sheet: all agree.
- Looked at a sample of the page images from both workbooks: text is readable, with room for result, pass/fail and initials.
- Traced what happens when the dose is charted before the open check is signed, for visits with one and with two pre-dose checks: the message is only right for the one-check visit.

Inspector 2:

- Compared the import workbook's sheets and headers with the 8.3 template: identical. Field\_ID, label, help text and message lengths, rule priorities, term types and new term codes all meet the import guide.
- Compared all COWS option wording and points with F-12 by script: exact match. Pulse bands, total and score-name formulas are correct.
- Read all nine rules against NP-07 sections 3, 5 and 6: triggers, cutoffs, who sees each alert, action types and suppression are right when checks are signed before the dose.
- Re-simulated the cutoff script from its entry text, coding NP-07 independently: totals, score names and new alerts all match. The step count of 97 is correct.
- Recalculated all 23 February checks from the paper data: totals, four wrong paper totals and alerts all match the script and the message.
- Checked the transcription of February vitals, item scores, last use, estimate, alcohol/benzo and UPT into the script: no differences.
- Traced the dose-charted-before-signing case through COWS\_PHASE, COWS\_BASE and COWS\_R02, with and without an earlier signed check: the result differs from what the message says.
- Looked at a sample of the test script page images: readable, with room for result, pass/fail and initials.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Form: FRM-0044, short code COWS, version 1.0, visit type MAT\_START, sign roles RN;PROV, Repeatable Y, Copy\_Forward N (a fresh assessment each time), replaces F-12. The 10 observed COWS items are Choice fields with F-12 wording and its uneven point values (e.g. restlessness 0/1/3/5, gooseflesh 0/3/5, GI 0/1/2/3/5). Maximum total 48.
   - The work **agrees**
2. Calculations: pulse points from the rate are &lt;=80 = 0, 81-100 = 1, 101-120 = 2, >120 = 4. Total uses COUNT = 11 before SUM, because SUM skips blanks. Score names: 0-4 minimal, 5-12 mild, 13-24 moderate, 25-36 moderately severe, 37-48 severe.
   - The work **agrees**
3. Existing active terms to reuse: VS\_HR\_REST (not VS\_HR or retired VS\_PULSE), VS\_RR, VS\_SPO2, VS\_BP\_SYS, VS\_BP\_DIA, VS\_ALERT (A|D|U), SU\_LAST\_OPI\_DT, SU\_MTD\_DOSE, LAB\_UPT (NEG|POS|ND|NA), SCR\_COWS\_TOT. New terms are needed for the COWS items, opioid kind (SU\_LAST\_OPI is free text, SU\_PRIM\_OPI is intake only with different values), last use estimated, alcohol/benzo in 24 h, check time, and any stored score name or check phase.
   - The work **agrees**
4. Alert logic: A1 RR&lt;10 or SpO2&lt;92 or alertness U, Stop, suppresses all others. A2 post-dose, within and including 4 h of first dose, total minus last pre-dose total >=5 (PRIORWHERE phase = PRE, not PRIOR), Stop. A3 total >=25, Warn, skipped if A1 or A2. A4 wait short, Warn with earliest time. A5 wait met and score below start, Warn. A6 methadone >30 mg, Warn, suppresses A4/A5/A8. A7 pregnancy test POS pre-dose, Info. A8 both met, Info. A9 OnDose BUP\_SL, Task, 60 min, NEXT\_RECORD. Providers are notified on A1, A2, A3, A6, A7 only. Start limits: short-acting 12 h/12, extended-release 24 h/12, fentanyl 24 h/13, methadone &lt;=30 mg 72 h/13.
   - The work **agrees**
5. Cutoffs to test on both sides: RR 9/10; SpO2 91/92; alertness D/U; waits just under and exactly 12, 24, 24, 72 h; totals 11/12 (short-acting, ER) and 12/13 (fentanyl, methadone); methadone 30/31 mg; rise 4/5; 4 h exactly/just over; total 24/25; pulse 80/81, 100/101, 120/121; bands 4/5, 12/13, 24/25, 36/37; 10 versus 11 items scored.
   - The work **agrees**
6. February totals: 4 of 23 written totals are wrong. 26-012 check 2 is 12, not 11. 26-015 check 1 is 15, not 16 (pulse 100 scores 1, not 2). 26-019 check 3 is 18, not 17. 26-018 check 1 was written as 12 but tremor is blank, so no total shows and the record cannot be signed. The other 19 match.
   - The work **agrees**
7. February alerts by check: 26-011 A8, none. 26-012 A4, A8, none. 26-014 A5, A8, A2, none. 26-015 A6. 26-017 A3+A4+A7, A3+A7+A8, A2 only (34, A3 suppressed), none. 26-018 none (incomplete), A8, A1, none. 26-019 A8, none (rise 4), A2 (rise 5 at 2 h 5 min), none (rise 6 but 4 h 35 min after first dose). 26-021 A4 (11 h 45 min).
   - The work **agrees**
8. A9 is set off by doses, not checks: 9 doses on the February sheets each create a recheck task due 60 minutes later (e.g. 26-011 dose 09:20, due 10:20). Earliest start times shown by A4: 26-012 02/05 10:30; 26-017 02/17 13:15; 26-021 02/26 09:15.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
