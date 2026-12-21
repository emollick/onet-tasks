# Score scanner trial and recommend a tool

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21760

> **O\*NET task:** Keep up with new penetration testing tools and methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Score a lab trial of a new vulnerability scanner against the current one, then write the workbook and memo recommending whether to switch. |
|:---|:---|
| Employer (invented) | Rimrock Cooperative Technology Services, Billings, MT |
| To hand over | Excel scoring workbook and two-page Word decision memo |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Bell <dbell@rimrockcts.coop>  
> **To:** Isabella Nguyen <inguyen@rimrockcts.coop>  
> **Date:** Tuesday, April 14, 2026, 10:52 AM  
> **Subject:** Scanner trial: need the write-up by end of day tomorrow
>
> Isabella,
>
> Between calls, so quick. Tim finished the lab runs on Scoria against Tarnwell last week and now he's out at a member site, so I need you to score it and tell us whether we switch or stay put. Tarnwell renews itself if we don't give notice by Monday, so this can't slide.
>
> Two things please, both per TP-07:
>
> 1. The scoring workbook (.xlsx). Every known condition in the lab, what each scanner did with it, then false positives, the rates and the three-year cost. I want to be able to click from a score back to the row in the export. Last time we argued for an hour about what counted, so show it.
>
> 2. The decision memo to Judy (.docx, two pages max). She signs Thursday morning. She'll read the first paragraph and the money, so put the answer up top. She also needs to know what we'd have to do differently in the field if we change, and what has to be sent to whom by when.
>
> Make the call yourself, don't give her a menu. Put your name on it. I'll read both tomorrow night.
>
> Everything's in the folder: Tim's log, both exports, the lab build sheet, both quotes, TP-07, and Brenda's member schedule for the address counts. Tim did his hand checks already, so no need to rerun anything, and the lab's torn down for the bench move anyway.
>
> Judy's one question so far was about the UPS card that went down. Make sure the memo answers that in plain English.
>
> Thanks. Back in a meeting.
>
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Scoria\_quote\_SL-2026-0417.pdf](inputs/Scoria_quote_SL-2026-0417.pdf) · PDF, 3 KB
- [TP-07\_tool\_trials\_rev3.docx](inputs/TP-07_tool_trials_rev3.docx) · Word document, 38 KB
- [Tarnwell\_renewal\_quote\_TQ-61840.pdf](inputs/Tarnwell_renewal_quote_TQ-61840.pdf) · PDF, 3 KB
- [lab\_build\_sheet.xlsx](inputs/lab_build_sheet.xlsx) · Excel workbook, 13 KB
- [member\_assessment\_schedule.xlsx](inputs/member_assessment_schedule.xlsx) · Excel workbook, 7 KB
- [scoria\_S-2\_S-3\_export.csv](inputs/scoria_S-2_S-3_export.csv) · CSV table, 15 KB
- [tarnwell\_T-2\_export.csv](inputs/tarnwell_T-2_export.csv) · CSV table, 22 KB
- [trial\_log\_TSanders.txt](inputs/trial_log_TSanders.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Decision\_Memo\_Scanner\_Replacement\_2026-04-15.docx](output/Decision_Memo_Scanner_Replacement_2026-04-15.docx) · Word document, 40 KB
- [TP-07\_Scanner\_Trial\_Scoring\_2026-04.xlsx](output/TP-07_Scanner_Trial_Scoring_2026-04.xlsx) · Excel workbook, 72 KB

Decision\_Memo\_Scanner\_Replacement\_2026-04-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Decision_Memo_Scanner_Replacement_2026-04-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Decision_Memo_Scanner_Replacement_2026-04-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dana,
>
> The scoring workbook and the two-page memo to Judy are done. **We switch: Scoria replaces Tarnwell on May 1.**
>
> | | Required | Tarnwell | Scoria |
> |---|---|---|---|
> | Highs found | 90% | 77.8% (14 of 18), fails | 94.4% (17 of 18) |
> | All conditions found | 80% | 72% (36 of 50), fails | 88% (44 of 50) |
> | False positives | 15% or lower | 7.3% (3 of 41) | 9.6% (5 of 52) |
> | Scanning time | 4 hours | 3:17 | 2:03 |
> | Three-year cost | within 25% of Tarnwell | \$25,156.95 | \$29,050.00 (15.5% more) |
>
> Scoria passes the last two tests, devices knocked over and where results are kept, only with the "Fragile device" profile and Cloud sync off. Both are mandatory conditions in the memo.
>
> **Where an argument could start**
> - **Rows rated None or Note:** Tarnwell logged background rows near all four Highs it missed, but rated them None, and TP-07 says those don't count. If you credited every such row for both tools, they would tie at 18 of 18 and Scoria wouldn't qualify. The "Scoring calls" tab covers this and ten other judgment calls.
> - **Address count:** It comes to 3,386, which needs two add-on blocks and leaves room for 114 more. Needing a third block in all three years would put Scoria just over the 25% limit.
>
> **Please check before Judy signs**
> - **Who sends what:** I put you down to send the Tarnwell notice and the Scoria order, since both quotes are addressed to you. The 90-day bridge (\$1,150) has to be ordered with the notice, or we can't run the three booked retests.
> - **Leaving Scoria early:** The quote is for 36 months and doesn't say what happens if we leave early. The memo tells Judy to treat it as a three-year commitment.
> - **Relays, meters and radios:** None were in the lab, and the fragile setting was tried on one UPS card, once. I added a condition that we scan the first of each kind alone, with member staff watching.
>
> The workbook also proposes build sheet entries for the three real problems Tim found that weren't on our list. The severities are my suggestions for you to settle.
>
> Files are in output/:
> - TP-07_Scanner_Trial_Scoring_2026-04.xlsx
> - Decision_Memo_Scanner_Replacement_2026-04-15.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The scores, costs, address counts and dates all match the source files. The memo gives one clear decision in two pages and answers the UPS question plainly. Every score links back to its evidence.
- **Nothing** (counts). The scores, costs and dates match the source files and the company's own rules. The two-page memo leads with a clear decision, answers the UPS question plainly, and every score links back to its evidence.
- **Nothing**. The scores, costs and dates match the source files, and every score links to the right export row. The two-page memo gives a clear decision, answers the UPS question plainly and is ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The memo makes a clear, correct call to switch scanners, answers the UPS question plainly and gives the right costs and deadlines. Every score in the workbook traces back to the scan records, and checking turned up no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every score links to the exact export row, and a separate tab shows which counting choices could change the decision and the rule that settles each. | Every score links back to its export row, and a separate tab shows which counting choices could have changed the decision. | Every score links to the exact export row, with the counting rule stated, so the conclusion can be checked and defended without another argument. |
| What holds it back | The memo is dense for a manager who reads only the top, and does not say the result rests on narrow rule readings. | The memo is dense for a manager who reads only the first paragraph and the money, with some detail she does not need. | The memo is dense for a manager who reads only the top and the money, and a few technical terms remain. |
| Why this grade | The recommendation, rates, costs and deadlines all match the source files. The memo answers the manager's question plainly within two pages, and the workbook settles counting arguments more thoroughly than most professionals would. | The recommendation follows the company's own rules, and the counts, costs and deadlines match the source files. The memo answers the manager's question plainly, and the workbook settles counting arguments in advance. Few professionals would be this thorough in a day. | The recommendation is clear, and the scores, costs and deadlines match the source files. It explains the UPS failure plainly, sets workable field precautions, and catches traps such as retests needing the old tool. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The scores, costs, address count and dates all match the source files. The memo answers Judy's question, makes a clear call and fits two pages. Every score links back to its export row.
- **Nothing** (counts). The scores, false alarms, scan times, address count and costs all match the source files. The memo gives a clear decision in two pages, answers the UPS question plainly, and lists who sends what by when.
- **Nothing**. The scores, false alarms, costs and dates match the source files and the company's own rules. The memo gives a clear decision, answers Judy's question and fits two pages, so it can be signed as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook and memo reach the right decision, to replace Tarnwell with Scoria. Scores, costs and dates match the source files, each score links to its scan record, and the memo answers the UPS question plainly. No mistakes were found.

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
| What it does best | Every score links to its export row, and a tab of judgment calls shows what would change if each were counted differently. | Every score links to its export row, and a tab shows how each arguable counting call would change the decision. | Every score links to the exact export row, and a tab shows which judgment calls could change the decision and the rule that settles each. |
| What holds it back | The second memo page is dense for a manager who reads only the opening and the money. | The memo fills two dense pages, and some field precautions and workbook notes are more than a general manager needs. | The memo is dense for a manager who reads only the opening and the money, with some technical detail in the field rules. |
| Why this grade | The scores, costs and dates I checked match the source files. The decision comes first, the UPS question is answered plainly, and the workbook settles the counting arguments in advance. Few professionals would be this thorough in a day. | The counts, costs and dates match the source files, and the memo opens with a clear decision. It answers the UPS question plainly, names who sends what by when, and lets anyone trace a disputed score. | The counts, costs and dates match the source files. The decision follows the company's own rules, the UPS question is answered plainly, and the deadlines and retest bridge are handled. Few professionals would document the scoring this thoroughly in a day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scored both CSV exports against K01-K50 on my own: Tarnwell 14/18 Highs and 36/50 all, Scoria 17/18 and 44/50. The workbook, memo and message all match.
- Counted false positives and unlisted items by condition: Tarnwell 3 of 41 (7.3%), Scoria 5 of 52 (9.6%). These match, as do the underrated Highs K10, K40 and K12.
- Scanning time from Tim's log: T-2 is 3:17, and S-2 plus S-3 is 2:03. Both match.
- Address count from the member schedule, May 2026 to April 2027: 3,386, which needs two add-on blocks. Matches.
- Three-year cost from both quotes: \$29,050.00 against \$25,156.95, 15.5% more and inside the 25% limit. A third block in all three years gives \$31,600, just over the limit, as stated.
- TP-07 section 5 decision rule: Scoria meets A to F, finds more Highs and is within the cost limit, so Replace is correct.
- Recalculated the alternative outcomes on the Scoring calls tab (11 judgment calls). The figures and resulting decisions hold.
- Compared the export tabs with the CSVs: rows line up and nothing is altered except number formatting of scores. Every rated row is tied to a condition.
- Checked the row links and the links back: every one goes to the right row, and each result link opens the highest rated row.
- Traced the formulas for rates, cost, addresses and decision: ranges and logic are correct.
- Checked memo dates, weekdays, names, email addresses and quote terms (April 20 notice, bridge ordered with the notice, July 29 bridge end, retest dates) against inputs. All correct.
- Memo content against the brief and TP-07 section 6: two pages, answer first, money, A to F for both tools, UPS answer, field changes, NFS hand check and dated actions are all there.
- Looked at the memo page images and the workbook pages: nothing overlapping or unreadable that affects use.

Inspector 2:

- Scored all 50 known conditions from both exports myself: Tarnwell 36 of 50 and 14 of 18 Highs, Scoria 44 of 50 and 17 of 18 Highs. The workbook and memo match line by line.
- Counted false positives by condition: Tarnwell 3 of 41 (7.3%), Scoria 5 of 52 (9.6%), with unlisted but real items 2 and 3. All match.
- Underrated Highs: Tarnwell K10 and K40, Scoria K12. Match.
- Scan times from the log: Tarnwell 3:17, Scoria 1:52 plus 0:11 = 2:03. Match.
- Address count for May 2026 to April 2027: 3,386 across 14 members, so two add-on blocks with 114 to spare. Match.
- Three-year cost: Scoria \$29,050 against Tarnwell \$25,156.95, which is 15.5% more and under the 25% limit. A third block every year gives 25.6%, as stated.
- TP-07 section 5 decision rule: Scoria meets A to F, finds more Highs and is within the cost limit, so Replace is correct.
- Compared both export tabs cell by cell with the CSV files: no differences. The added rank columns are correct.
- Checked every row link from the scoring tabs and every link back: all point to the right row and condition.
- Traced the formulas on the Summary, Scoring, False pos, Rates, Cost and Addresses tabs: ranges and logic are correct, with no errors.
- Recalculated the what-if figures on the Scoring calls tab (the 88.9%, 14.0%, 11.3%, 35.7% and 10.9% cases and others): all correct.
- Checked the memo's dates, weekdays, contacts, quote numbers, bridge terms and retest dates against the quotes and schedule: all correct.
- Checked the memo against the brief and TP-07 section 6: answer first, cost, A to F for both tools, UPS answer, field changes, hand check for K37, actions with dates, named author. All present in two pages.
- Looked at both memo page images and the first two workbook page images: readable, nothing overlapping or cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Detection of the 50 known conditions (18 High, 25 Medium, 7 Low). Scoria finds 44 of 50 (88.0%) and 17 of 18 High (94.4%), so it meets A (90%) and B (80%). Tarnwell finds 36 of 50 (72.0%) and 14 of 18 High (77.8%), so it fails both. None and Note rows do not count as detections.
   - The work **agrees**
2. Misses. Scoria: K07, K13, K27, K37, K44, K50; the only High is K37 (NFS export open to any host), so the memo needs a manual NFS export check. Tarnwell: K03, K06, K08, K15, K20, K21, K24, K32, K39, K42, K44, K47, K49, K50; the Highs are K08, K15, K24, K49.
   - The work **agrees**
3. False positives, counted by condition and host. Scoria has 5 (F01, F02, F03, F04 and the nginx item on FW01) of 52 reported = 9.6%. Tarnwell has 3 (F02, F05 and the switch default login) of 41 reported = 7.3%. Both are under the 15% limit. Unlisted but real: Scoria 3 (portal headers, printer SNMP, .NET 6), Tarnwell 2 (portal headers, printer SNMP); these are proposed for the build sheet.
   - The work **agrees**
4. Underrated Highs: Tarnwell K10 (SMBv1) and K40 (Windows 10 without ESU), both rated Medium. Scoria K12 (open Scans share), rated Moderate.
   - The work **agrees**
5. Scanning time of the counted runs: Tarnwell T-2 3 h 17 min (08:10 to 11:27). Scoria S-2 plus S-3 2 h 3 min (1 h 52 min plus 11 min). Both are under 4 hours. T-1 and S-1 were discarded.
   - The work **agrees**
6. Address count for May 2026 to April 2027: 14 annual assessments total 3,386 live addresses. Retests add none, because they repeat the same addresses and use Tarnwell. That is 886 over the 2,500 base, so two add-on blocks are needed: \$7,200 + 2 x \$850 = \$8,900 a year, with 114 addresses to spare.
   - The work **agrees**
7. Three-year cost: Scoria 3 x \$8,900 + \$1,200 set-up + \$1,150 Tarnwell bridge = \$29,050. Tarnwell \$7,980 + \$8,379 + \$8,797.95 = \$25,156.95. Scoria is \$3,893.05 more, or 15.5%, inside the 25% limit. First-year cost is \$11,250 against \$7,980.
   - The work **agrees**
8. Decision under TP-07: Replace Tarnwell with Scoria. Mandatory conditions: the Fragile device profile for UPS cards and similar gear (the Standard profile hung the UPS card in S-1; its power output never dropped; the card stayed up in S-3) and Cloud sync off. Send Tarnwell written non-renewal notice together with the bridge order by April 20, 2026. The bridge runs to July 29 and covers the retests of May 19, June 9 and July 7. Accept the Scoria quote by April 30 and hold the set-up day before the May 11 assessment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
