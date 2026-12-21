# Review a Beta build against its design

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16202

> **O\*NET task:** Provide feedback to production staff regarding technical game qualities or adherence to original design.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a board game app's Beta build against its rulebook and design spec, then give the developers an issue log, marked-up screens and a sign-off decision. |
|:---|:---|
| Employer (invented) | Heron & Hatch Games, Orlando, FL |
| To hand over | Completed review workbook (.xlsx) and marked-up screen captures (PDF) |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **40 minutes**, so 94.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Bennett, Producer, Brasswick Digital  
> **To:** Kevin Guzman, Heron & Hatch Games <kevin@heronhatchgames.com>  
> **Cc:** Julia Little, Heron & Hatch Games  
> **Date:** Tuesday, August 18, 2026, 9:12 AM  
> **Subject:** SPONGE DOCKS 0.9.4, Beta design review due Friday noon
>
> Kevin,
>
> Build 0.9.4 (2117) is our first Beta candidate. I need your design review by noon on Friday, August 21. My team starts on your findings that afternoon, and nobody will be free to ring you about what you meant.
>
> Return two files:
>
> 1. **The review template, completed (.xlsx).** All sheets: Issues, Known issues, Coverage and Sign-off. The first sheet says how to fill them in. Please keep the columns as they are, because we import them into our tracker.
> 2. **The screen captures, marked up (.pdf).** All five screens. Mark each fault where it sits, label it with its Issues ID, and say on the page what it should be. Ngozi works from this page, not from the spreadsheet.
>
> Review against your rulebook and your design spec v1.6. The changes you approved in section 9 are not faults, so leave them out.
>
> The evidence is one full three-seat match log, the five captures from that same match, the data export and the performance capture. Judge the build on those. If they don't show something, mark it Not tested.
>
> What I need from each row:
>
> - One fault, one owner, and a fix with real values in it. "Feels slow" is no use to Aisha. A number is.
> - Every place in the evidence where it shows, so Joe can reproduce it.
> - A retest we can run without you.
>
> For our five known issues, tell me whether each planned fix is right. If it isn't, tell me what to build.
>
> Julia and I will both act on the Sign-off sheet, so the decision has to follow from your own counts.
>
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BD-QA-07\_design\_review\_b0.9.4.xlsx](inputs/BD-QA-07_design_review_b0.9.4.xlsx) · Excel workbook, 13 KB
- [data\_export\_b0.9.4.json](inputs/data_export_b0.9.4.json) · JSON data, 5 KB
- [digital\_design\_spec\_v1.6.docx](inputs/digital_design_spec_v1.6.docx) · Word document, 44 KB
- [match\_log\_2117-0043.txt](inputs/match_log_2117-0043.txt) · text, 16 KB
- [perf\_capture\_b0.9.4.csv](inputs/perf_capture_b0.9.4.csv) · CSV table, 27 KB
- [screen\_captures\_b0.9.4.pdf](inputs/screen_captures_b0.9.4.pdf) · PDF, 847 KB
- [sponge\_docks\_rulebook\_2nd\_printing.pdf](inputs/sponge_docks_rulebook_2nd_printing.pdf) · PDF, 82 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BD-QA-07\_design\_review\_b0.9.4.xlsx](output/BD-QA-07_design_review_b0.9.4.xlsx) · Excel workbook, 24 KB
- [SPONGE\_DOCKS\_b0.9.4\_captures\_marked\_up.pdf](output/SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf) · PDF, 1.7 MB

SPONGE\_DOCKS\_b0.9.4\_captures\_marked\_up.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> The completed template and the marked-up captures are ready. **Build 0.9.4 is rejected under spec 8.2.** It has nine open S1 findings, where the gate allows none, and eleven open S2, where it allows three. There is also one S3.
>
> **The worst finding:** the build named the wrong winner in your own test match. Cash Rep rounds up, so QA-1 drew level with QA-2 and won on the tie-break. Scored correctly, QA-2 wins 22 to 21 (DR-06).
>
> **Getting candidate 2 through**
> - Close DR-01 to DR-09 (all S1), then DR-10 to DR-17.
> - That leaves only the three performance findings, DR-18 to DR-20. The gate allows three open S2, provided nothing new turns up. They must still close before release.
>
> **Your five known issues** (not in the counts)
> - KI-44, KI-52 and KI-55: build as planned.
> - **KI-41: change.** Keep the Order tray at 100% and collapse chat to a tab.
> - **KI-47: change.** Return the player to the same Dive with the choice still open. Surfacing the diver automatically would be a new S1.
>
> **Before your team starts**
> - **Two findings start with Lawrence.** The slow card flip (DR-21) and the late Air warning (DR-11) are wrong values in the data file. Aisha's part follows, with numbers: a 0.6 s flip and a 0.6 s lead-in.
> - **The discard picker is new work.** DR-04 needs a screen that doesn't exist yet. Joe goes first, and the layout notes for Ngozi are on the SC-02 page.
> - **I filled one gap in the spec.** If the turn timer runs out with that picker open, the newest sponges go first.
> - **The Grader (DR-10) is S2 on its card text alone.** Nobody hired it in the match. If the code also limits it to once per game, it becomes S1.
> - **Some retests need a set card order.** They assume you can stack a deck in a test build.
>
> Work the Docks is marked Not tested because nobody used it. Where a Pass line was only partly shown, the note says what is missing. The Sign-off sheet lists what the next evidence pack should show.
>
> On the captures, solid marks are Ngozi's to build and dashed marks wait on someone else first. Each page also shows the screen corrected. The Sign-off sheet carries Friday's date, August 21.
>
> Files are in output/:
> - BD-QA-07_design_review_b0.9.4.xlsx
> - SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The findings I checked match the evidence. Each fault has an owner, real values and a retest, and the rejection follows from the counts. The new button sits one pixel too close to its neighbours, which changes nothing in practice.
- **Nothing** (counts). The faults, figures and rejection decision match the evidence, and each fix has an owner, values and a retest. One new button sits a single pixel too close to its neighbors, which no player would notice.
- **Nothing**. The findings I checked match the evidence, each has an owner, exact fix and retest, and the rejection follows from the counts. One new button sits a single pixel too close to its neighbors, which changes nothing in practice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The new "cards left" button on the Dive screen is placed 15 pixels below the Undo and Menu buttons. The design spec requires at least 16 pixels between touch targets, so it should start one pixel lower, at y 113. *(layout or craft)*

The verdict: The review finds every fault the evidence shows, gives each one owner and a fix with real values, and correctly rejects the build. The only flaw is one new button placed a single pixel too close to its neighbors.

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
| What it does best | Every fault has one owner, all its evidence, exact fix values and a runnable retest, and each marked-up screen includes a corrected picture. | It finds 21 separate faults, each with one owner, complete evidence, exact fix values and a retest, plus corrected mock-ups of all five screens. | Every fault gets one owner, exact evidence, a fix with real values and a runnable retest, and each screen has a corrected mock-up. |
| What holds it back | The new cards-left button sits one pixel too close to the Undo and Menu buttons, breaking the spec's 16-pixel spacing rule. | The new cards-left button sits one pixel too close to the buttons above it, and the spreadsheet cells are dense to read. | The new cards-left button sits one pixel too close to the buttons above it, and some spreadsheet cells are dense to read. |
| Why this grade | It traces 21 separate faults to their causes, shows the game named the wrong winner, corrects two bad planned fixes and reaches a rejection that follows from its counts. The team could start work without calling anyone. | The developers could start work from this without a phone call. It catches subtle rule faults, including the wrong winner, corrects two bad planned fixes, and its rejection follows from its own counts. The only slip is one pixel. | It finds 21 well-evidenced faults, including that the game named the wrong winner. It corrects two bad planned fixes and reaches a rejection that follows from its own counts. The only confirmed slip is one pixel. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Faults, owners, fixes and retests are sound, and the rejection follows from the counts. The "wrong winner" claim ignores a \$1 knock-on from another bug, but both bugs are correctly reported and no fix or decision changes.
- **Nothing** (the middle answer). The faults, fixes and rejection all match the evidence, and each team member can start from them. The claim about who truly won ignores a \$1 knock-on, but no fix, test, rating or decision depends on it.
- **Nothing**. Every fault has an owner, evidence, exact values and a retest, and the rejection follows from the counts. The corrected match winner overlooks a \$1 knock-on, but no fix, severity, retest or decision changes because of it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Re-trace prices: QA-2's last Yellow sale pays \$6, leaving \$69. Correct the 21–21 tie, QA-1's tie-break win and "cash right" claims in workbook, SC-05 page and message.
- **40 minutes** (counts). Retrace Yellow's price, correct QA-2's last sale to \$6, and rewrite the cash and winner statements in the spreadsheet, message and final-score page, including its corrected picture.
- **45 minutes**. Recalculate QA-2's final cash as \$69 and the result as 21–21 with QA-1 winning on Orders, then correct the message, issue rows, coverage notes and marked-up final score screen.

### Confirmed mistakes

Mistakes that matter:

1. It says every sale paid the right cash and that QA-2 truly won 22 to 21. The price fault overpaid QA-2's last sale by \$1. With that corrected too, both score 21 and QA-1 wins the tie-break. *(reasoning or advice)*

The verdict: A thorough, accurate review: it finds all 21 faults, gives usable fixes and retests, and rightly rejects the build. Its headline about the wrong winner overlooks a \$1 knock-on from the price fault, which hands the match back to QA-1.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every fault has log times, one owner, exact values to build and a runnable retest, and each screen is also shown corrected. | Each of the 21 faults has one owner, exact log times, a fix with real values and a retest the team can run alone. | Every fault has one owner, exact evidence times, a fix with real values and a runnable retest, and each screen is also shown corrected. |
| What holds it back | It claims QA-2 truly won 22 to 21, missing that the price fault also overpaid QA-2's last sale and changes the result. | Its headline that QA-2 truly won ignores the price fault's knock-on; fully corrected, the match ties and QA-1 still wins. | Its headline claim that QA-2 truly won 22 to 21 ignores a \$1 overpayment caused by the price fault it found itself. |
| Why this grade | The team could start work from it without a phone call. It finds deep faults, gives exact fixes and reaches the right rejection. The wrong headline about who won changes no fix and no decision. | The team can start work from it without a phone call, and the rejection follows from its counts. The wrong-winner claim is overstated, but the rounding fault, its fix and the decision all stand. | The team could start work from it without calling anyone. The rejection, counts and fixes hold up. The mistaken claim about who really won is embarrassing but changes no fix and not the decision. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The new tappable deck count is specified at x 1480, y 112, 360 x 96 px. That puts it 15 px below the Undo and Menu buttons, under the spec's 16 px minimum between touch targets. It should start at y 113 or lower.
  - Dropped: The 15 px comes from edge-pixel drawing: a 96 px box renders as 97 rows. On nominal sizes, 96 to 112 is exactly 16 px.
- The work says the Dive screen count in SC-02 should read "14 cards left". That is the count for the faulty 17-card Bar deck. With The Bar at its correct 16 cards (the work's own DR-07) it should read 13. Page 1 does correct The Bar's count for DR-07 (4 to 3), so the two corrected screens use different deck sizes.
  - Dropped: 14 is the true count for the captured deck in the log. Page 2 says it corrects only faults marked there, and DR-07 is not.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 14 Dive cards, 18 Orders, 10 Crew and the constants in the data export with Appendix A, the spec and section 9: the faults are DB-05 copies, O-11 Rep, C-03 cost, C-05 text, card\_flip\_s and air\_low\_threshold. All are reported.
- Traced the full match log for turn order, Air, Blackouts, holds, prices, Orders, Undo, shuffles and scoring: every rule fault I found has a row, with correct clock times.
- Carried the corrected prices forward to the end of the match: the 11:25 Yellow sale should have been at \$6, not \$7. The review misses this, and it changes the result.
- Recalculated performance: Dive 38.4 and 41.7 ms, 234 of 3,113 and 208 of 2,865 long frames, about 610 draw calls, Moto G cold load median 11.5 s, soak growth 43.5% and 41.6%. All match.
- Counted 65 flips (mean 1.40 s), 11 air\_low starts, 8 silent moments at 2 Air and five AI Dives over 5.0 s. All match.
- Checked contrast (1.8:1, 12.8:1, 5.1:1) and the hold counts 4/11 and 3/8: right.
- Compared the workbook with the template: columns, prompts and drop-downs are unchanged, all sheets are filled, and the counts (9 S1, 11 S2, 1 S3) lead to Rejected under 8.2.
- Viewed all five marked-up pages: marks sit on the faults, IDs match the Issues sheet, and the corrected screens are readable.
- Measured the proposed deck-count button on the corrected SC-02 image: it sits 15 px below Undo and Menu.
- Checked the five known-issue answers against spec 3.4, 3.5, 5.2.3, 5.4.2 and 6.2: all sound.

Inspector 2:

- Replayed the match log against the rulebook: the price, Blackout, Tender, auto-discard, Undo and cash-rounding faults, the three reshuffles, recoveries, hold counts, and the 22 to 21 rescore all match DR-01 to DR-06.
- Compared the data export with Appendix A as changed by section 9. The only differences are DB-05 copies, O-11 Rep, C-03 cost, C-05 text, card\_flip\_s and air\_low\_threshold, and all are reported. AC-01 to AC-03 are correctly left out.
- Recalculated the performance capture for all devices and scenes. Dive on Tier B (38.4 and 41.7 ms, 7.5% and 7.3% long frames, about 610 draw calls), Moto cold load 11.5 s, and soak growth of 43.5% and 41.6% are all right. The other 14 device and scene pairs pass.
- Counted flips and audio cues: 65 flips averaging 1.40 s, eight choices at 2 Air with no air\_low, 11 air\_low starts, five AI Dives over 5.0 s. All match the work.
- Measured the captures: button sizes, text size and contrast (1.8:1, 12.8:1, 5.1:1) are as stated. All ten Crew texts fit in three lines or fewer at 28 px in 420 px.
- Viewed all five marked-up pages and the corrected mock-ups. Marks sit on the faults, IDs match the Issues sheet, and the notes are readable.
- Checked the template: columns, dropdowns and pre-filled cells are unchanged. All Coverage and Known issues rows are answered. The counts 9, 11 and 1 match the Issues rows, and Rejected follows from spec 8.2.
- Checked the known-issue answers against spec 3.4, 3.5, 5.2.3, 5.4.2 and 6.2: Change on KI-41 and KI-47 and Agree on the other three are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Six rules faults in the match log, all S1, owner Joe Yang. (1) Price falls \$1 per Sell action, not per sponge: YEL 5->4 for 2 at 02:07 (should be 3), GRS 6->5 for 7 at 06:30 (should be 1), WOL 8->7 for 3 at 09:45 (should be 5; the undone sale of 4 at 09:35 shows it too); SC-03 previews the same wrong \$5. (2) Blackout keeps the last sponge, not the first: 05:34 P1, 07:52 P3, 09:56 P3. (3) The Tender gives 7 Air on a second Dive in the round: P1 at 03:06, 03:15 and 05:51. (4) Undo accepted at 03:11 after a Snag was revealed; Undo also live on SC-02. (5) Hold limit discards for a human without asking: P1 at 06:14 and 09:28. (6) Cash Rep rounds up: \$39->8, \$14->3.
   - The work **agrees**
2. The rounding fault changes the winner. With full \$5 only, P1 scores 21 and P2 scores 22, so P2 should win; the build ties them at 22 and gives P1 the tie-break. With O-11 at its printed 6 Rep, P3's total is 13 rather than 12.
   - The work **agrees**
3. Data faults, owner Lawrence Sanchez: DB-05 Snag has 3 copies, should be 2 (Bar deck 17, not 16); O-11 is 4 Rep, should be 6; C-03 costs \$4, should be \$5 (all S1); C-05 text says once per game, should be once per round (S2). The O-16 title, \$5 start cash and \$3 Docks pay are approved changes AC-02, AC-01 and AC-03 and must not be logged.
   - The work **agrees**
4. Low-air threshold is 1, should be 2: the constant is in the data export, air\_low does not start at 2 Air (eight draws, e.g. 01:05, 04:51, 08:57), and the SC-02 gauge is not red at 2. One root cause, one row, S2. Card flip is 1.4 s against 0.6 s (S3); it pushes five three-card AI Dives to 6.1-6.5 s against the 5.0 s limit, and at 0.6 s they would take about 3.7-4.1 s.
   - The work **agrees**
5. Interface faults, owner Ngozi Luna, S2: SC-01 opponents' hold counts missing; SC-02 Surface (220 x 60 px) and Draw (800 x 170 px) unequal, and Surface under 96 px high; SC-02 cards left in deck missing; SC-03 sponge types shown by color alone, with no icon or name; SC-04 ability text about 18 px against a 28 px minimum; SC-05 losing columns about 1.8:1 contrast against 4.5:1.
   - The work **agrees**
6. Performance faults, owner Lawrence Sanchez, S2: Dive scene on tier B averages about 38.4 ms (Tab A8) and 41.7 ms (Moto G) against 33.3, with about 7% of frames over 50 ms against 1% and about 611 draw calls against 250; Moto G cold load median 11.5 s against 8.0; soak memory grows 43% (Tab A8, 423 to 607 MB) and 42% (Moto G, 404 to 572 MB) against 5%. Both tier A devices pass everything.
   - The work **agrees**
7. Known issues: KI-41 Change (keep the Order tray at 100% and collapse chat to a tab, spec 5.2.3); KI-47 Change (restore the exact Dive state with the choice still open, spec 3.4); KI-44, KI-52 and KI-55 Agree.
   - The work **agrees**
8. Sign-off: Rejected under spec 8.2, which allows no open S1 and at most three S2. Counting one row per root cause gives 21 issues: 9 S1, 11 S2 and 1 S3. Small differences in how rows are grouped are reasonable, but the decision does not change. Work the Docks never occurs in the log, so it is Not tested in play.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
