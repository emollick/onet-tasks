# Build the Q1 member threat briefing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21751

> **O\*NET task:** Develop presentations on threat intelligence.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a 25-minute slide deck with speaker notes briefing 22 credit unions on last quarter's cyber threats, their exposure, and what to do next. |
|:---|:---|
| Employer (invented) | Saluda Ridge Cooperative Services, Greenville, SC |
| To hand over | PowerPoint deck with speaker notes |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **20 minutes**, so 97.4% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Margaret Patel to Timothy Ramos, Monday 13 April 2026**
>
> **10:42** hey, need you to build the Q1 member threat briefing. call is Thu 16 April, 10:00. all 22 members (M07 merged into M15 in January, so not 23 any more)
>
> **10:43** 25 min talking, 5 for questions. mostly their IT managers, but 6 or 7 CEOs/COOs sit in and they're the ones who sign off on things. so start with what changed and what we want them to do
>
> **10:45** use the Q4 deck: same template, roughly the same length. also in the folder: Monique's Q1 intel log, the SOC tickets (Q4 + Q1), the 27 March exposure snapshot, your team's test rollup, and the CFCX and Kestrel Point write-ups
>
> **10:52** sorry, examiner on the phone. has to cover:
> - what members actually got hit with, Q1 against Q4
> - the threats ranked for our members, not for the world
> - help desk callers as the deep dive. walk the attack step by step and show where each step can be stopped
> - how we did on the four things we said to expect in Q1. if we got one wrong, say so
> - where members are exposed, and what you lot got away with in testing
> - asks for the next 30 days with an owner for each, and what we expect in Q2
>
> **10:58** Cynthia sends the file to all members afterwards so it's TLP:GREEN. nothing amber on the slides OR in the notes. and no member identifiable, that includes the M codes. last time someone worked out who "the one with the ATM" was
>
> **11:04** I've got a board thing Thursday so Keoni is presenting. he hasn't seen any of this, so write speaker notes he can actually talk from pls
>
> **11:05** one .pptx, to me by end of day Tuesday so I can read it Wed. thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CFCX\_Advisory\_26-07\_help\_desk\_impersonation.pdf](inputs/CFCX_Advisory_26-07_help_desk_impersonation.pdf) · PDF, 7 KB
- [KestrelPoint\_KP-26-031\_SLATE\_OTTER\_community.pdf](inputs/KestrelPoint_KP-26-031_SLATE_OTTER_community.pdf) · PDF, 7 KB
- [Member\_threat\_briefing\_Q4\_2025.pptx](inputs/Member_threat_briefing_Q4_2025.pptx) · PowerPoint slides, 61 KB
- [member\_exposure\_snapshot\_2026-03-27.csv](inputs/member_exposure_snapshot_2026-03-27.csv) · CSV table, 5 KB
- [pentest\_rollup\_2026Q1.csv](inputs/pentest_rollup_2026Q1.csv) · CSV table, 5 KB
- [soc\_tickets\_2025Q4\_2026Q1.csv](inputs/soc_tickets_2025Q4_2026Q1.csv) · CSV table, 14 KB
- [threat\_intel\_log\_2026Q1.xlsx](inputs/threat_intel_log_2026Q1.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Member\_threat\_briefing\_Q1\_2026.pptx](output/Member_threat_briefing_Q1_2026.pptx) · PowerPoint slides, 77 KB

Member\_threat\_briefing\_Q1\_2026.pptx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Member_threat_briefing_Q1_2026.pptx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Member_threat_briefing_Q1_2026.pptx, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Member_threat_briefing_Q1_2026.pptx, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Member_threat_briefing_Q1_2026.pptx, page 4" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="Member_threat_briefing_Q1_2026.pptx, page 5" width="420"></a>

Covering note. The graders had it too.

> Margaret, the Q1 briefing is ready for you to read Wednesday: 11 slides on the Q4 template (Q4 had 10). The extra slide scores our Q1 forecasts. Keoni's notes are a full script at about 130 words a minute, with a start time for each slide to land on 25 minutes. Answers to likely questions are in the notes on the last slide.
>
> **What it says**
>
> | | Q4 | Q1 |
> |---|---|---|
> | Confirmed incidents | 31 | 40 |
> | Gross losses | \$222,385 | \$674,910 (\$300,700 recovered) |
> | Help desk impersonation cases | 2 | 8 (5 resets given, 3 led to payments) |
> | Members with a vulnerable internet-facing device | 9 of 23 | 5 of 22 |
>
> - **Ranking:** help desk callers move from fourth to first.
> - **Our forecasts:** three right, one wrong. We said vendor payment fraud would fall. It stayed at five cases and the cost doubled, and the slide says so.
> - **Testing:** we got a reset on 7 of 18 help desk calls, and on none of the 6 where the call-back rule was in use.
>
> **Needs action before Thursday. This is not in the deck.**
> - **M18:** its NetScaler was broken into on 6 March by session reuse. It was still unpatched on the 27 March scan, and the change window is 18 April. I'd ask them to bring it forward and end all live sessions.
> - **M04:** the same vulnerable SonicWall as in December, still without MFA.
>
> **TLP and anonymity**
> - There are no member codes, single-case amounts or single-case stories on the slides or in the notes. ATM and help desk losses appear only as Q1 totals.
> - What we were told in confidence about the print vendor is left out. The notes keep to its public notice. Please tell Keoni not to go beyond it.
> - One test finding pointed too clearly to one member, so I left it out. It supports extending the call-back rule to after-hours desks.
> - The notes go out with the file, so anything you add there reaches all members.
>
> **Please check**
> 1. I set the deadline for the asks at Friday 15 May. The call-back rule and the 24-hour payment hold are marked for CEO sign-off.
> 2. Has everyone had their 27 March exposure list? The notes say to ask us if not.
> 3. Slide 1 says "Member Security Services" because I don't have Keoni's surname.
> 4. I assumed the next briefing is in July. One Q2 forecast is about after-hours calls, so the SOC needs to start logging the time and desk for each one.
> 5. The three print vendor tickets count as three incidents, as in Q4. The deck says they were one event.
>
> The file is `output/Member_threat_briefing_Q1_2026.pptx`. I checked the layout in LibreOffice, not PowerPoint, so give it a quick flick through there.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 2 |
| Without it | 6 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The briefing covers everything asked, its main figures match the records, and no member is named. But the payment hold executives must approve leaves out a transfer type thieves used this quarter. Other slips are minor.
  - Add ACH bank transfers to the 24-hour payment hold on the summary and action slides and in their speaker notes, so executives approve a rule covering them. (5 minutes)
- **6 minutes** (counts). The figures I checked match the records, members stay anonymous and the presenter can talk from the notes. But executives would approve a payment hold that misses one route thieves used this quarter. Other slips change nobody's decision.
  - Add ACH bank transfers to the 24-hour payment hold executives are asked to approve, on both request slides and in the matching speaker notes. (6 minutes)
- **8 minutes**. The figures, ranking, forecasts and speaker notes are sound, and nothing confidential slips out. But the payment hold executives will approve leaves out a transfer type thieves used this quarter. The other slips would not change what members do.
  - Add ACH bank transfers to the 24-hour payment hold executives are asked to approve, on the summary and action slides and in the speaker notes for both. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The 24-hour hold that executives are asked to approve covers only wires and vendor bank changes. The deck itself shows thieves also using ACH bank transfers, as in one Q1 case. The hold should cover ACH too. *(reasoning or advice)*
2. Phishing falls from first to fourth, and the notes say this is mainly because the other threats went up. Vendor fraud and ransomware kept the same ratings and ranks as last quarter. The notes should give the real reason, such as fewer phishing cases. *(reasoning or advice)*
3. The step-by-step attack ends at the payment. The source advisory says callers may also copy files and send an extortion email days later, seen in three cases. The slide prints the technique code for data theft but never explains it. *(missing)*

Slips that would do no harm:

1. The notes say seven of 22 members have the kind of gap the ransomware group uses. One of the seven has only a NetScaler gateway flaw, which the cited report does not list as a way in. Six is the supported number. *(fact or figure)*
2. The notes call six hours 20 minutes the quickest route to full network control. Only one of the two successful tests has a recorded time, so it should say 'one took' that long. *(fact or figure)*

The verdict: A clear, well-scripted briefing whose incident, loss and test counts match the records and which names no member. Its main faults are a payment hold that misses ACH transfers, a wrong explanation for phishing's drop, and no mention of data theft and extortion.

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
| What it does best | Every count and loss figure I recomputed matches the tickets, and timed, plain-spoken notes let a presenter new to the material deliver it. | Timed, plain-spoken notes let a presenter who has seen nothing deliver it, with correct counts and no confidential source or member named. | Correct counts, no confidential or member-identifying details, and timed, plain-spoken notes that a presenter new to the material could deliver. |
| What holds it back | The 24-hour payment hold executives must approve leaves out ACH transfers, and the attack walk-through never mentions data theft and later extortion. | The 24-hour payment hold executives must approve leaves out ACH transfers, though the deck itself shows thieves using them. | The 24-hour payment hold executives must approve leaves out ACH transfers, and the attack walkthrough never mentions data theft and later extortion. |
| Why this grade | It covers everything asked, keeps confidential details and member identities out, admits the wrong forecast and gives checkable actions with owners. The payment-hold gap follows the source advisory's own wording and takes one quick edit. | Everything asked for is covered, the ticket and loss figures match the records, and confidential material stays out. The ACH gap and missing extortion step need small edits during Wednesday's read-through, but most professionals would leave more to fix. | Everything requested is covered, the main figures match the source files, and confidential material stayed out. The errors, such as leaving ACH out of the payment hold, are quick wording fixes during Wednesday's read-through. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The figures, ranking, anonymity and script are sound and fit the request. But two instructions members will act on leave gaps: the payment hold misses a transfer type attackers used, and the mailbox clean-up lets them back in.
  - Add ACH (batch bank transfers) to the 24-hour payment hold on the summary and action slides and in the speaker notes, so executives approve a rule without that gap. (10 minutes)
  - On the attack walk-through slide and its notes, tell IT to remove the attacker's phone, reset the password and delete the mailbox rule, as well as ending sessions. (10 minutes)
- **20 minutes** (counts). The figures, ranking, forecasts and script are sound, and no member is identifiable. But two instructions members will copy into their procedures leave gaps: one payment route is not held, and an intruder could sign back in.
  - Extend the 24-hour payment hold to ACH (batch bank transfers) on slides 2 and 9 and in the notes, so executives approve a rule covering every payment route. (10 minutes)
  - On slide 6 and in its notes, add the missing clean-up steps: remove the attacker's phone, reset the password again and delete the inbox rule, besides ending sessions. (10 minutes)
- **20 minutes**. The briefing covers everything requested, its main figures hold up and no member is named. But two pieces of advice members will act on leave gaps: intruders could sign back in, and one payment type escapes the hold.
  - On slide 6 and in its notes, say that shutting out an intruder also means removing their phone, resetting the password and deleting their inbox rule. (10 minutes)
  - Extend the 24-hour payment hold to ACH batch transfers wherever it appears on slides 2 and 9 and in the speaker notes, so executives approve a hold without that gap. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When an attacker is found in a mailbox, the deck says only to end every session. The attacker still has the new password and their own phone registered, so can sign back in. It should also say to remove that phone, reset the password and delete the inbox rule. *(missing)*
2. The 24-hour hold executives are asked to approve covers only wires and vendor bank changes. The deck itself says attackers also send ACH (batch bank transfers), and one Q1 case did. The hold should cover ACH too. *(reasoning or advice)*
3. The step-by-step attack ends at the payment. The regional advisory says attackers may also copy files and send an extortion email days later, as in three cases. The deck never mentions this, and a payment hold does not stop it. *(missing)*

Slips that would do no harm:

1. The slide 8 notes say the quickest network takeover took 6 hours 20 minutes. That is one member's test, and the only one timed. The cover message wrongly says the notes contain no single-case stories. *(fact or figure)*
2. The slide 5 notes say seven members have the kind of gap a named ransomware group uses. One of the seven has only a different flaw, which the research report does not link to that group. The supported number is six at most. *(fact or figure)*

The verdict: The briefing is clear, its main figures match the records, it admits the wrong forecast and it names no member. But its central attack walk-through leaves gaps: incomplete steps for removing an intruder, a payment hold that omits ACH transfers, and no mention of data theft.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Correct, well-reconciled figures become a clear story for executives, with a full timed script a presenter new to the material can deliver. | Gives a stand-in presenter a timed, natural script on clean slides, with correct counts and no member codes or confidential intelligence exposed. | Turns messy ticket, scan and test data into a clear executive-first briefing, with a timed script a newcomer could present and checkable asks. |
| What holds it back | The attack walkthrough omits removing the attacker's phone, resetting the password and later extortion, and the payment hold leaves out ACH. | The attack walkthrough omits data theft and extortion, and its advice for removing an intruder and holding payments leaves gaps. | The help desk attack walk-through omits removing the attacker's phone, resetting the password and the later extortion threat, and the payment hold leaves out ACH. |
| Why this grade | It covers every request, gets the counts right, keeps confidential details and member names out, and admits the wrong forecast. The response advice has real gaps, but they take a few added lines to fix. | It covers every item requested, admits the wrong forecast, protects member identities and can be presented as is. The response advice has real gaps, but the main defence is right and the fixes are a few lines. | It covers everything asked, admits the wrong forecast, protects member identities and gives the stand-in presenter a full script. The gaps in the attack advice are real but take minutes to fix before Thursday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt ticket counts from the SOC CSV with duplicates and false positives removed: Q4 31, Q1 40. All eight category counts on slide 3 match.
- Recalculated gross, recovered and net losses by category, plus the 78% and 45% figures. All match slides 2, 4 and 7.
- Recounted the 27 March snapshot: 5 of 22 vulnerable internet-facing, 4 of 22 without MFA, 7 of 22 either, 3 of 22 Veeam. All match slide 8.
- Recalculated the test rollup: 7 of 18 resets, 0 of 6 with call-back, 5 of 6 phishing, 2 of 5 domain admin, 15 of 36 detected. All match.
- Compared slide 6 and its notes with CFCX 26-07 (times, technique IDs, the 13/4/3/0 split). All match.
- Compared the Kestrel Point claims (19 days, under five days, patched VPNs) with KP-26-031. They match, except the '7 of 22' gap claim in the slide 5 notes.
- Scored the four Q1 forecasts against the Q4 deck and the tickets. Three right and one wrong is correct.
- Searched slides and notes for M codes and AMBER log content. Found no codes, and the print vendor text stays within the public notice.
- Checked single-case details in the notes against the message's assurance. Found one test engagement's timing.
- Added up the slide timings: 25 minutes, about 130 words a minute overall. 15 May and 24 April 2026 are both Fridays.
- Viewed all 11 page images. No overlaps, cut-off text or unreadable parts.

Inspector 2:

- Recounted the SOC tickets: Q1 has 46 opened, 2 duplicates, 4 false positives, 40 confirmed; Q4 has 31. All category counts match the deck
- Recalculated losses and recoveries: \$674,910 gross, \$300,700 recovered, \$374,210 net, 78% share, 45 cents on the dollar, and each category total. All correct
- Checked the help desk case breakdown (8 cases at 8 members, 5 resets, 2 shut down, 3 paid; 2 stopped by call-back, 1 by manager approval). Correct
- Recounted the exposure snapshot: 5 vulnerable internet-facing, 4 without MFA, 7 with either, 3 Veeam plus 1 unread. Correct
- Recounted the test rollup: 7 of 18 resets, 0 of 6 with call-back, 5 of 6 phishing, 2 of 5 domain admin, 15 of 36 detected. Correct
- Checked the Q4 comparison figures and the wording of the four forecasts against the Q4 deck. Correct, and the wrong one is admitted
- Compared the slide 6 attack steps, times, ATT&CK IDs and stop points with CFCX 26-07. The times match; two content gaps are reported
- Searched slides, notes and package for M codes, AMBER-only intel and actor names. No M codes found; the print vendor actor and entry point are not disclosed
- Compared the message's claim of no single-case stories with the notes. One contradiction found, on slide 8
- Checked dates (16 April Thursday, 24 April and 15 May Fridays) and script length (about 3,165 spoken words, about 24 minutes at 130 wpm). Fine
- Looked at the page images for slides 1 to 11: no overlaps, cut-off text or unreadable parts

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Confirmed incidents rose from 31 in Q4 to 40 in Q1 (46 Q1 tickets opened, less 4 false positives and 2 duplicates). By type, Q4 to Q1: help desk impersonation 2 to 8, credential phishing 11 to 8, malware 3 to 6, payment fraud 5 to 5, member account takeover 6 to 5, ATM jackpotting 1 to 3, third party 2 to 3, edge device 1 to 2.
   - The work **agrees**
2. Gross losses rose from \$222,385 to \$674,910, about three times. Recovered \$95,400 then \$300,700, so net \$126,985 then \$374,210. Q1 gross by type: payment fraud \$286,150 (42%), help desk \$242,450 (36%), ATM \$129,400 (19%), account takeover \$12,190, credential phishing \$4,720.
   - The work **agrees**
3. Help desk impersonation should rank at or near the top: incidents up fourfold, access gained in 5 of 8, money sent in 3, and testers got a reset on 7 of 18 calls at 4 of 6 members (5 of 12 in Q4). The call-back rule stopped every call where it was used: 0 of 6 test calls at the two members using it. None of the successful test calls was detected.
   - The work **agrees**
4. Score on the four Q1 expectations: help desk growth right (2 to 8); fake CAPTCHA pages overtaking attachments right (5 of 6 confirmed malware cases, 1 of 3 in Q4); payment fraud falling off wrong (5 and 5, gross loss up from \$135,700 to \$286,150, four of five Q1 cases opened from February on); one supplier incident hitting several members right (statement print vendor, 3 members, one event).
   - The work **agrees**
5. Exposure on 27 March: 5 of 22 members have an internet-facing device marked vulnerable (9 of 23 in December) and 4 of 22 have VPN without MFA (7 of 23). Two are in both groups, so 7 of 22 have at least one. Inside the network, 3 members run a vulnerable Veeam version and 1 an unpatched WSUS server. Three of the five vulnerable internet-facing devices are SonicWall.
   - The work **agrees**
6. Testing: 36 of 54 test steps had at least one success and 15 of those 36 were detected (42%; 9 of 21, or 43%, in Q4). Registering a new MFA device worked at 4 of 6 members and raised an alert at 1. Domain admin was reached at 2 of 5 members where it was tried.
   - The work **agrees**
7. TLP: 11 of the 52 log entries are AMBER (8) or AMBER+STRICT (3) and cannot be used in slides or notes. The print vendor ransomware can be mentioned only as in its public notice (TI-26-033), with no actor or entry point. The after-hours help desk trend can be used from the GREEN entry TI-26-046. AI voice cloning is unconfirmed (TI-26-012 graded D4, TI-26-038 graded C4) and should not be presented as fact.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
