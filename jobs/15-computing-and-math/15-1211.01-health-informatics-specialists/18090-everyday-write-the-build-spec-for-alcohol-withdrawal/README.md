# Write the build spec for alcohol-withdrawal monitoring

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › everyday assignment for O\*NET task 18090

> **O\*NET task:** Translate nursing practice information between nurses and systems engineers, analysts, or designers, using object-oriented models or other techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The 24-hour dose limit counts only doses given in the current stay. The protocol covers any 24 hours, so someone sent out and readmitted the same day would show 0 mg and could be overdosed. *What could happen:* A resident sent out and readmitted the same day shows 0 mg, so the system clears more sedative on top of earlier doses, risking deep sedation and stopped breathing.

| What was asked | Turn a nursing protocol, nurses' walkthrough notes and a sample flowsheet into a software build spec with diagrams, rule tables and a worked test case. |
|:---|:---|
| Employer (invented) | Arden Creek Recovery Services, Sacramento, CA |
| To hand over | Word build specification with state and class diagrams |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **75 minutes**, so 94.3% of a person's time is saved (three judges: 66 minutes, 75 minutes, 82 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Samir Stevens, Implementation Analyst, Tessera Care Software  
> **To:** Clinical Informatics, Arden Creek Recovery Services <informatics@ardencreekrecovery.org>  
> **Date:** Tuesday, September 15, 2026  
> **Subject:** CIWA module: need your translation skills!
>
> Hi there,
>
> Hope the week's going well. So, the CIWA module. Lauren sent over the protocol, her notes from the nurse walkthrough and a de-identified flowsheet (so helpful, please thank her, and the bit about the magnets made my day). I passed it all to Andre, who's building it, and he came back with eleven questions. Fair enough! He reads it as a developer and your nurses wrote it as nurses.
>
> Could you write the build spec that sits between them? One Word document, with:
>
> - a state diagram of a resident's time on the protocol
> - a class diagram showing what's new and how it hangs off our existing objects
> - the rules as tables, the way Andre describes in his list
> - answers to his eleven questions
> - the sample resident run through your model line by line, all 26 lines, so Wayne in QA can test against it
>
> Oh, and it has two sets of readers. Andre codes straight from it, but Lauren, Julia, Marvin and Harold will go through it at the design review on Thursday the 24th and say "yes, that's what we do" or not. So please keep it readable for them too. Lauren signs off for Arden Creek.
>
> Alcohol only for now. COWS comes later. No screen mockups needed either, our designer starts on those after the review.
>
> If I could have it by Monday the 21st, that gives Andre a couple of days with it first. Everything's attached: protocol, notes, flowsheet, Andre's questions and the extract of our object model.
>
> Thank you so much, this is the part I can't do!
>
> Samir
>
> Samir Stevens  
> Tessera Care Software

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CIWA\_flowsheet\_sample\_deidentified.xlsx](inputs/CIWA_flowsheet_sample_deidentified.xlsx) · Excel workbook, 9 KB
- [Developer\_questions\_TCS-2291.docx](inputs/Developer_questions_TCS-2291.docx) · Word document, 37 KB
- [Nurse\_walkthrough\_notes\_2026-08-27.docx](inputs/Nurse_walkthrough_notes_2026-08-27.docx) · Word document, 39 KB
- [TesseraCare\_7.2\_object\_model\_extract.xlsx](inputs/TesseraCare_7.2_object_model_extract.xlsx) · Excel workbook, 11 KB
- [WM-114\_CIWA-Ar\_protocol\_rev5.pdf](inputs/WM-114_CIWA-Ar_protocol_rev5.pdf) · PDF, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CIWA\_module\_build\_spec\_TCS-2291.docx](output/CIWA_module_build_spec_TCS-2291.docx) · Word document, 1.1 MB

CIWA\_module\_build\_spec\_TCS-2291.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CIWA_module_build_spec_TCS-2291.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CIWA_module_build_spec_TCS-2291.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Samir,
>
> The build spec is ready: one Word document, 20 pages, with all five pieces you asked for. Page 1 tells each group which sections to read, so the nurses can skip the class details.
>
> **Needed before it's final**
> - **Twelve points need a yes or a change at the review.** The protocol, the September 8 decisions and the notes don't settle them. The draft gives each one a working rule so Andre isn't stuck. They're P-1 to P-12 in Section 2.
> - **Five of those are medical questions for Dr. Zhou, and he isn't on your list for the 24th.** Could you or Lauren get his answers beforehand, or ask him to join? They are:
>   - P-3: a high first score when there's no order yet
>   - P-4: a resident who can't communicate
>   - P-5: doses given before arrival, or of both drugs, and the 24-hour limit
>   - P-6: the provider changing the drug partway through
>   - P-11: low oxygen readings while on oxygen
> - **I'd change our own draft on P-3.** As written, a first score of 22 with no order shows red but prompts nobody, because the protocol only applies once the order is active. I suggest a score of 15 or more opens a provider call straight away.
>
> **For Andre**
> - Every rule has a number, R-01 to R-72, and its source.
> - The end of Section 4 lists where his object model forced a choice. One needs his confirmation: the extract's notes say the audit record keeps who made a change, but its field list doesn't show that.
>
> **For Wayne**
> - I checked the timings, totals and dose limits for all 26 lines with a small script as well as by hand. Only line 7 was a late check.
> - Lines 6, 7, 10, 14, 18 and 23 are where a wrong build is most likely to slip.
> - The sheet doesn't say when entries were saved or when the line 7 dose was held. My assumptions are at the end of Section 7.
> - I added 24 short test cases for rules the sample never reaches, such as the lorazepam track, 911 and corrections.
>
> COWS and screen designs are left out. Lauren's sign-off block is on the last page, blank.
>
> I'll thank Lauren for you, and tell the nurses the magnets were a hit.
>
> Clinical Informatics, Arden Creek Recovery Services
>
> Attached: `output/CIWA_module_build_spec_TCS-2291.docx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 8 | 1 |
| Without it | 55 minutes | 6 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. Everything requested is there, and the sample resident is worked through carefully. But a developer codes straight from the rules, and a few contradict the document's own notes or miss protocol steps, including two that affect resident safety.
  - Change the low-oxygen rule (R-37) so it also holds the dose for residents on oxygen, as Section 2 says, and add a test for it. (5 minutes)
  - Reword the two-refusals rule (R-33) so a sleep check between two refusals still triggers the provider call, and add a test. (5 minutes)
  - Limit the must-wake, no-lateness rule (R-25) to checks that follow a sleep check, so routine 8-hour step-down checks keep their 30-minute allowance. (5 minutes)
  - Give doses a saved time, a late-entry flag and a way to show they were corrected, in the class table, diagram and correction rules. (20 minutes)
  - Add a rule that a sleeping resident is scored when they wake, even if that is before the next planned look. (8 minutes)
  - State in the baseline rule (R-02) that a second time on the protocol allows 60 minutes from the new order, not from arrival. (4 minutes)
- **55 minutes** (counts). The structure, diagrams, answers and 26-line worked example are sound. But the developer codes straight from the rules, and several contradict what reviewers are told or miss protocol steps, including two that affect resident safety.
  - Reword the low-oxygen dose rule so it also holds the dose for residents on oxygen, as Section 2 tells reviewers it does. (5 minutes)
  - Reword the two-refusals rule so a sleep check between two refusals does not cancel the required call to the provider. (5 minutes)
  - Limit the must-wake, no-lateness rule to checks that follow a sleep check, so routine eight-hour step-down checks keep their 30-minute allowance. (8 minutes)
  - Give doses a saved time, a late-entry mark and a way to show they were corrected, in the class table, the diagram and the rules. (20 minutes)
  - Add a rule that a sleeping resident who wakes before the next check is due must be scored then, as the protocol requires. (8 minutes)
  - Change the first-score rule so a resident restarting the protocol in the same stay gets 60 minutes from the new order. (5 minutes)
  - Correct the Section 2 note saying two checks are shown together, since the rules allow only one open next check. (4 minutes)
- **56 minutes**. Everything requested is there, and the sample resident run is sound. But the developer codes straight from the rules, and a few contradict the protocol or what reviewers are told, including two that affect resident safety. Each is a short fix.
  - Change the low-oxygen rule (R-37) so it also holds the dose for residents on oxygen, as Section 2 tells reviewers it does, and add a test case. (6 minutes)
  - Reword the two-refusals rule (R-33) so a sleep check between two refusals does not stop the required call to the provider, and add a test case. (6 minutes)
  - Limit the must-wake rule (R-25) to the 8-hour limit after sleep checks, so ordinary 8-hour step-down checks keep their 30-minute allowance. (6 minutes)
  - Give doses a saved time and a late-entry mark in the class table and the class diagram, so doses charted over an hour late can be flagged. (15 minutes)
  - Add a rule that a resident who wakes between sleep checks is scored then, as the protocol requires, and mention it in the answer on sleep checks. (8 minutes)
  - Say how a corrected dose is marked and kept readable, since the existing system has no "Amended" status for doses. (10 minutes)
  - Change the first-score rule (R-02) so a second time on the protocol allows 60 minutes from the new order, not from arrival. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The rule for holding a dose on low oxygen (R-37) covers only residents on room air. Section 2 tells reviewers the draft also holds it for residents on oxygen. Built as written, a resident on oxygen at 90% would not be held. *(reasoning or advice)*
2. The two-refusals rule (R-33) calls the provider only if the entry just before was also a refusal. Section 2 says a sleep check in between does not break the run. Refusal, sleep check, refusal would miss a required call. *(reasoning or advice)*
3. The must-wake rule (R-25) covers any check 8 hours after the last score, so it also catches every step-down check and removes its 30-minute allowance. It should apply only after sleep checks; otherwise nurses get false overdue alerts. *(reasoning or advice)*
4. The spec says a dose charted more than 60 minutes late must be marked as a late entry, but the design gives doses no saved time and no late flag. Only scores, sleep checks and refusals have them. *(missing)*
5. The protocol says to score a sleeping resident when they wake. The spec's rules cover only the 2-hour look and the 8-hour wake-up, so nothing says a score is due if the resident wakes in between. *(missing)*
6. Corrected entries are to be given the status Amended, but doses cannot hold that status in the existing system. The spec never says how a corrected dose is marked, though corrections are meant to change the 24-hour dose total. *(missing)*

Slips that would do no harm:

1. For a second time on the protocol in one stay, rule R-02 makes the first score due immediately because it counts from arrival. Section 2 says the draft allows 60 minutes from the new order. The rule should say so. *(reasoning or advice)*
2. Section 2 says a 2-hour look and the 8-hour wake-up are both shown when they fall close together. The rules allow only one open next check, the earlier one, so the note and the rules disagree. *(wording)*

The verdict: A thorough, readable spec: all five requested parts are there and the 26-line sample run is correct throughout. Several rules the developer will code from contradict the spec's own notes or leave gaps, notably on low oxygen, repeated refusals and step-down checks, and need fixing first.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The 26-line sample run gives state, next check, dose total and alerts for every line, and it agrees with the flowsheet and the protocol. | All 26 sample lines are worked through correctly, with state, next check and alerts, and each is tied to a numbered, sourced rule. | It runs all 26 sample lines correctly through numbered, sourced rules, so the developer, tester and nurses can each check it. |
| What holds it back | A few rules a developer would code from contradict the spec's own review notes, notably low oxygen, two refusals and the must-wake check. | A few rules contradict the spec's own Section 2, notably holding doses for residents on oxygen and counting refusals either side of a sleep check. | A few rules contradict the spec's own notes, notably low oxygen on supplemental oxygen, refusals split by a sleep check, and the must-wake check. |
| Why this grade | Everything requested is there, readable for nurses and precise enough for the developer, with open clinical questions listed honestly. Several rules need rewording, but the design review exists to catch that, and most professionals would deliver less. | It delivers everything requested, in language both nurses and developers can follow, with clear diagrams and a correct test run. The rule mismatches matter but are few, quick to fix and likely to surface at the planned review. | Everything requested is there, with clear diagrams, traceable rules, a correct test run and open questions flagged for review. Several rules need rewording before coding, but most professionals would leave more gaps than this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **66 minutes**. The spec is complete, readable and the sample run holds up. But the developer codes straight from the numbered rules, and several contradict the protocol or the spec's own notes, including two that could allow unsafe doses.
  - Make the 24-hour dose limit count all recorded doses from the past 24 hours, including those from an earlier stay, in the rule, the answer and a test. (12 minutes)
  - Change the dose-hold rule so oxygen below 92% stops the dose whether or not the resident is on oxygen, matching the open-points list. (6 minutes)
  - State in the numbered rules what a high first score does when no order exists yet, so they match the open-points list. (12 minutes)
  - Limit the no-lateness rule to the 8-hour limit on sleep checks, so routine 8-hour step-down checks keep their 30-minute allowance. (7 minutes)
  - Settle whether a 2-hour sleep look and the 8-hour wake-up can both be open, and make the timing rules and notes agree. (12 minutes)
  - Reword the two-refusals rule so a sleep check in between does not cancel the required call to the provider. (5 minutes)
  - Give doses a saved time and a late-entry mark in the class table and diagram, as the agreed late-charting decision requires. (12 minutes)
- **75 minutes** (counts). All five requested pieces are there and the 26-line sample run is sound. But the developer codes straight from the rules, and several contradict the document's own statements, some in ways that could allow an unsafe dose.
  - Make the 24-hour dose limit count doses from any recent stay, not just the current one, in the rule, the developer's answer and the related open point. (10 minutes)
  - Change the dose-hold rule so oxygen below 92% stops the dose whether or not the resident is on oxygen, matching the open-points list. (5 minutes)
  - Reword the two-refusals rule so a sleep check in between does not break the run and the provider is still called. (5 minutes)
  - Settle how a 2-hour sleep look and the 8-hour must-wake check appear when close together, and make the timing rules agree. (10 minutes)
  - Limit the no-lateness rule to the sleep-check maximum, so routine 8-hour step-down checks keep their 30-minute allowance. (5 minutes)
  - State in the rules what a high first score does when no order exists yet, so they match the open-points list. (10 minutes)
  - Add to the class table and diagram a late-entry mark and saved time for doses, and links from reminder and dose timers to what they belong to. (30 minutes)
- **82 minutes**. All five requested parts are there, and the sample resident run is sound. But the developer codes straight from the numbered rules, and several contradict the protocol or the document's own notes, some in ways that could allow unsafe doses.
  - Make the 24-hour dose limit count every dose the resident had in the past 24 hours, including doses from an earlier stay, and match the related notes. (10 minutes)
  - Change the dose-hold rule so oxygen below 92% holds the dose whether or not the resident is on oxygen, as the open-points list says. (5 minutes)
  - State in the numbered rules that a high first score with no order yet starts no dose task, call or staff-stays record, or adopt the suggested early call. (12 minutes)
  - Reword the two-refusals rule so a sleep check between two refusals does not stop the required provider call. (5 minutes)
  - Limit the no-lateness wake-up rule to sleep checks, not routine step-down checks, and settle how the 2-hour look and 8-hour wake-up appear together. (15 minutes)
  - Link each reminder and dose-due timer to the check, call or dose it belongs to, in the class table and diagram, so the developer knows which to cancel. (25 minutes)
  - Give doses a saved time and a late-entry mark in the class table and diagram, as the late-charting rule requires. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 24-hour dose limit counts only doses given in the current stay. The protocol covers any 24 hours, so someone sent out and readmitted the same day would show 0 mg and could be overdosed. *(reasoning or advice)*
2. The spec says a high first score with no order yet shows a color but starts no timers. The numbered rules have no such exception, so as written they would open a dose task, a provider call and a staff-stays record. *(reasoning or advice)*
3. The open-points list says low oxygen (below 92%) holds the dose whether or not the resident is on oxygen. The rule to be coded, R-37, holds it only on room air, so a resident on oxygen could be dosed unsafely. *(reasoning or advice)*
4. R-33 calls the provider only if the entry just before was also a refusal. Section 2 says a sleep check in between does not break the run. Coded from R-33, refused, asleep, refused would miss a required call. *(reasoning or advice)*
5. R-25 gives any check 8 hours after the last score no late allowance. That also catches every routine step-down check, which R-20 and the sample run allow 30 minutes. It should apply only to the limit on sleep checks. *(reasoning or advice)*
6. Section 2 says a 2-hour sleep look and the 8-hour wake-up are both shown when close together. R-18 and R-24 allow only one open check, the earlier, so the must-wake warning could be missing as the 8-hour limit passes. *(reasoning or advice)*
7. The reminder and dose-due timers are plain tasks with no link to the check, call or dose they belong to. The developer cannot tell which one to cancel or complete, and the class diagram leaves them out. *(missing)*
8. R-13 says a dose charted more than 60 minutes late must be marked as a late entry. The design gives doses no late mark and no saved time; only scores, sleep checks and refusals have them. *(missing)*

Slips that would do no harm:

1. The state diagram shows provider calls only once monitoring has begun. The rules also allow them while waiting for the first score, for example for a seizure or a resident who cannot communicate. *(layout or craft)*

The verdict: A clear, complete spec whose 26-line sample run is correct throughout and which flags its open questions openly. Several numbered rules contradict its own stated decisions or the protocol, including on dose limits and low oxygen, and need fixing before anyone codes from them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The 26-line resident run is worked correctly, with state, next check, dose total and alerts on each line, so QA can test from it. | All 26 sample lines are worked correctly, with state, next check, dose total and alerts, so QA can test straight from the table. | All 26 sample lines are worked through correctly with state, next check, dose total and alerts, so QA can test straight from it. |
| What holds it back | Several coded rules contradict the open-points list or protocol, notably low oxygen, refusals in a row, and the 24-hour dose limit across stays. | Several numbered rules contradict the open-points section, notably low oxygen on oxygen, high baseline without an order, and the 24-hour dose count across stays. | Several coded rules contradict the open-points list or protocol, notably low oxygen on oxygen, repeat refusals and the same-stay dose limit. |
| Why this grade | All five requested pieces are there, clear to nurses and developer, and the sample run is right. A few safety rules need rewording, but it is a review draft that openly lists its unsettled medical questions. | Every requested piece is there, readable for nurses and developer alike, with open medical questions flagged for the doctor. Some rules need tightening before coding, but most professionals would leave more gaps than this. | Everything requested is there, readable by nurses and developer alike, with open medical questions flagged before the review. A few rules need correcting before coding, but most professionals would leave more gaps in a spec this intricate. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked all 26 sample lines from WM-114 and D1-D10 (band, next check, window, rolling mg, quiet-since, state, calls): every value in Section 7 matches
- Checked the Section 7 summary counts (21 S / 4 Z / 1 R, 6 doses, 450 mg, 5 calls, 1 late check, 2 must-wake): correct
- Checked the 24 edge cases E-01 to E-24 against the protocol, including the line 15 correction example: no wrong result found
- Compared bands, doses, limits, windows and item ranges in Tables B to I with WM-114: they match
- Compared Section 2's working rules and 'smaller readings' with the numbered rules: three do not agree (R-33, R-37, R-18/R-24)
- Checked class and enum names, extendability and attributes against the object model extract: no core class is changed, but plain Tasks have no link to the episode or parent check
- Viewed both diagrams and the page layout, and checked internal links: readable, and every link target exists
- Checked the message's claims (20 pages, 72 rules, 12 points, 24 tests, 5 items for Dr. Zhou): true

Inspector 2:

- Recalculated all 21 flowsheet totals from the ten items: all match
- Recomputed next check, window, rolling 24 h mg, quietSince and state for all 26 lines: the Section 7 table matches throughout
- Recomputed the summary counts (20 scores of record, 6 doses / 450 mg, 5 provider calls, 1 late check, 2 must-wake checks): correct
- Checked score bands, doses, intervals, windows, holds, escalation and stopping rules against WM-114 Rev. 5 and D1 to D10: they agree, apart from the rule conflicts listed
- Checked Table D against Section 7: R-25, as worded, also catches every step-down check
- Checked Section 2 working rules against the numbered rules: P-3, the refusal reading and the 2-hour look reading do not match them
- Checked the class model against the TesseraCare extract: subclassing and extendable lists are respected, but late doses cannot be flagged
- Worked through the answers to all 11 questions and test cases E-01 to E-24: results are right
- Viewed both diagrams and rendered all 20 pages: readable, no overlaps, and the page count in the message is right

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Core model: a new episode class (e.g. CiwaEpisode) tied to Admission and to the Alcohol Withdrawal Protocol order. Needed because the extract says no episode class exists and core classes cannot gain attributes. States cover awaiting baseline/order, active monitoring, severe/escalated (staff member stays), step-down, and ended (discontinued, transferred, left program). Color band is a property of the last score of record, not a state; step-down is shown separately (D9). A new order means a new episode; no reopening (D8).
   - The work **agrees**
2. Next check rule: time from actual administration if a dose was given, otherwise from actual score time. 0-7: score +4 h; 8-14 and 15-19: +1 h; 20+: +30 min; step-down: score +8 h. Sleep check: earlier of +2 h or 8 h after the last actual score (that one is must-wake). Refusal: +30 min. Windows are 30 min either side for 4 h and 8 h checks, 10 min for all others; charge nurse told 15 min after overdue (WM-114 s.4, 7, 8).
   - The work **agrees**
3. LVN score of 15+ needs RN validation within 15 min and before a dose; the RN score is the score of record even if lower. Sample line 3 (LVN 19, Marked) drives nothing but validation by D1 17:20; line 4 (RN 21, Severe) drives the severe state, call, dose and next check D1 17:48 (dose 17:18 + 30 min).
   - The work **agrees**
4. Dose limit: rolling 24 h, only doses given count, exactly 400 mg allowed. Running totals: 50, 150, 250, 350, 400 mg after lines 1, 2, 4, 5, 6. Line 7 (score 9) would make 450, so dose blocked and provider call due by D1 20:41 (made 20:31). Line 14 dose at D2 17:20 is allowed: 150 mg in the prior 24 h + 50 = 200.
   - The work **agrees**
5. Only one overdue check in the sample: line 7, due D1 20:12, window ended 20:22, scored 20:26; charge nurse threshold 20:37 not reached. With no dose given, next check is D1 21:26 (score + 1 h).
   - The work **agrees**
6. Next due by line: 1 D1 15:50; 2 D1 17:05; 3 none (RN validation by 17:20); 4 D1 17:48; 5 D1 19:02; 6 D1 20:12; 7 D1 21:26; 8 D2 01:25; 9 D2 03:30; 10 D2 05:25 must-wake; 11 D2 09:20; 12 D2 13:20; 13 D2 17:15; 14 D2 18:20; 15 D2 22:22; 16 D3 02:20; 17 D3 04:25; 18 D3 06:20 must-wake; 19 D3 10:15; 20 D3 10:40; 21 D3 14:42; 22 D3 18:40; 23 D4 02:35; 24 D4 10:30; 25 D4 18:25; 26 D5 02:40 unless the order ends first (it does, 19:05, so the task is cancelled).
   - The work **agrees**
7. Quiet 24 h: starts D1 21:25 (line 8), reset by the 9 at D2 17:10 (line 14), restarts D2 18:22 (line 15). Sleep checks and the refusal neither reset it nor count as scores. Step-down begins at line 23, D3 18:35 (24 h 13 min). Line 26, D4 18:40, is 24 h 5 min into step-down, so request to discontinue is raised; episode ends D4 19:05 on the provider's order.
   - The work **agrees**
8. Provider contact is complete only when a nurse has spoken to the provider and charted time, provider and response. Notification is one-way, so a Task plus a new contact record (or equivalent) is needed, and it can be open alongside the next check. Severe state ends only when a later score is under 20 and the provider has been spoken to: met at line 5 (score 17 at 17:50).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
