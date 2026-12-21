# Prepare a PCIe 5.0 technical update session

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7391

> **O\*NET task:** Update knowledge and skills to keep up with rapid advancements in computer technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a slide deck and loss budget workbook that bring a customer's hardware group up to date on PCIe 5.0, using their own carrier board as the example. |
|:---|:---|
| Employer (invented) | Granary Embedded Systems, Salt Lake City, UT |
| To hand over | PowerPoint deck with speaker notes and Excel loss budget workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 23, 24, 26) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, 17 minutes; three more on the confirmed mistakes: 28 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Lawrence, Hardware Engineering Manager, Tintic Geophysical  
> **To:** Tunde Cooper, Hardware Engineer, Granary Embedded Systems <tunde.cooper@granaryembedded.com>  
> **Date:** Tuesday, March 17, 2026  
> **Subject:** PCIe 5.0 session on April 2, what we need from you
>
> Tunde,
>
> Thanks for agreeing to run our hardware group's technical session on Thursday, April 2. The topic is moving from PCIe 4.0 to 5.0. We are respinning the TG-4200 recorder carrier for your GE-C9 module, and nobody here has done a 32 GT/s board. You have 45 minutes, then 15 for questions.
>
> Please send me two files by Friday, March 27:
>
> 1. The slide deck (PowerPoint), about 15 slides, with speaker notes. Two of the group are on the field truck that week and will only read it, so the slides and notes have to make sense without you talking.
> 2. The loss budget workbook (Excel) behind the worked example, with live formulas, so Juan can change a length or a material and see the result.
>
> Use our board as the worked example. Take all six PCIe channels at the rate we want with GE-C9, on the laminate we have now and on the alternate the board shop quoted. I want people to see which ones work as routed, which need something done, and what. Show today's 16 GT/s result next to it for the four that are moving up.
>
> The group sent in eight questions. Please answer every one in the deck. For Juan's question on our routing rules, go through the sheet line by line: what stays, what changes, and the new value.
>
> Skip the PCIe basics. They all know lanes, link training and what a loss budget is for, at least roughly.
>
> Attached:
> - Session_questions_2026-03-13.docx
> - TG4200_PCIe_channels.xlsx
> - TG4200_coupon_IL_lot2231.csv (Laura's measurement, current laminate)
> - JRC_Q26-0318_TG4200_stackup.pdf (board shop)
> - TG-DR-014_PCIe_routing_rules_revC.docx
> - Granary_TN-118_GE-C9_PCIe_numbers_rev2.pdf (the copy Sean Stone sent us)
>
> Thanks,  
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Granary\_TN-118\_GE-C9\_PCIe\_numbers\_rev2.pdf](inputs/Granary_TN-118_GE-C9_PCIe_numbers_rev2.pdf) · PDF, 6 KB
- [JRC\_Q26-0318\_TG4200\_stackup.pdf](inputs/JRC_Q26-0318_TG4200_stackup.pdf) · PDF, 7 KB
- [Session\_questions\_2026-03-13.docx](inputs/Session_questions_2026-03-13.docx) · Word document, 37 KB
- [TG-DR-014\_PCIe\_routing\_rules\_revC.docx](inputs/TG-DR-014_PCIe_routing_rules_revC.docx) · Word document, 37 KB
- [TG4200\_PCIe\_channels.xlsx](inputs/TG4200_PCIe_channels.xlsx) · Excel workbook, 10 KB
- [TG4200\_coupon\_IL\_lot2231.csv](inputs/TG4200_coupon_IL_lot2231.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TG-4200\_PCIe5\_loss\_budget.xlsx](output/TG-4200_PCIe5_loss_budget.xlsx) · Excel workbook, 57 KB
- [TG-4200\_PCIe5\_session.pptx](output/TG-4200_PCIe5_session.pptx) · PowerPoint slides, 1.0 MB

TG-4200\_PCIe5\_session.pptx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TG-4200_PCIe5_session.pptx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TG-4200_PCIe5_session.pptx, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="TG-4200_PCIe5_session.pptx, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="TG-4200_PCIe5_session.pptx, page 4" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="TG-4200_PCIe5_session.pptx, page 5" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> The slide deck (16 slides with speaker notes, timed to 45 minutes) and the loss budget workbook are ready. All four links you want to move can run at 32 GT/s, but the board needs four changes.
>
> Margins are in dB after the reserve, with the board at 85 C. ML-9 is your current laminate and VL-4 is the alternate.
>
> | Channel | Today at 16 GT/s (ML-9) | Rate wanted | ML-9 | VL-4 | What it needs |
> |---|---|---|---|---|---|
> | A, digitizer card | +3.5 | 32 | −1.7 | +2.5 | Backdrill, VL-4, new clock buffer |
> | B, SSD 1 | +10.8 | 32 | +6.6 | +8.4 | New clock buffer only |
> | C, record buffer SSD | +4.3 | 32 | −4.1 | +2.3 | VL-4, new clock buffer |
> | D, drive bay | +2.5 | 32 | −7.1 | −2.0 | Retimer, backdrill, new clock buffer |
> | E, 10GbE controller | no change | 16 | +8.6 | +11.2 | Nothing |
> | F, GNSS card | no change | 8 | +6.1 | +8.3 | Nothing |
>
> - **Clock buffer:** U15 fails at 32 GT/s, with 0.163 ps of jitter against a 0.15 ps limit. All six of its outputs are in use, and the retimer needs a seventh.
> - **Routing rules:** of the 16 in TG-DR-014, 12 change and 4 stay. Rule 3 (10.5 in with no calculation) is also too generous at 16 GT/s for the slot and the bay cable. None of your current routes is affected.
> - **GE-C9 in a rev C board:** set channels A to D to 16 GT/s in Setup first. The ports will otherwise try for 32.
>
> **Decisions for your side**
> 1. Will you pay for VL-4? With backdrill it comes to about 1.44 times today's panel price and 22 working days. I recommend it, mainly for the record buffer. ML-9 with backdrill is 1.04 times and 17 days, but C stays at 16 GT/s and A's longest pair must come down to 5.2 in.
> 2. Can Terrence confirm that the digitizer card and drives run at 32 GT/s, and what recording rate he needs? If about 7 GB/s is enough for the record buffer, the case for VL-4 is much weaker.
>
> **Please check or keep in mind**
> - The "today" figures use the GE-C9 module allowances, because TN-118 has none for GE-C7.
> - The VL-4 loss figures are the board shop's. Laura should measure a coupon from the first lot.
> - The clock limits at 8 and 32 GT/s, and the 4.0/5.0/6.0 comparison, are from my knowledge of the PCIe specification, not your files.
> - Rule values marked "Practice" (spacing, ground vias, glass, breakout) are starting points. Juan should confirm them in a field solver.
> - The error-count and cold-start pass limits in Anna's procedure are my proposals.
>
> For Juan: the "Try it" sheet opens on the recommended build. He can type over any yellow cell to see the new margin.
>
> Files are in output/:
> - TG-4200_PCIe5_session.pptx
> - TG-4200_PCIe5_loss_budget.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 1 |
| Without it | 35 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All eight questions and all sixteen routing rules are answered, the figures match the source files, and the workbook recalculates. The loose wording concerns the option not recommended, and the deck gives the correct limits elsewhere.
- **Nothing** (the middle answer). All six links and eight questions are answered, the sums match the source files and the workbook is live. The faults are loose wording about alternatives, mostly clarified elsewhere, and do not change the recommended build.
- **Nothing**. All eight questions, six links and sixteen rules are covered, with sound numbers and a live workbook. The loose wording concerns mostly the option not recommended; the correct limits appear elsewhere, so the advice stands.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Check the 16 pair lengths, then rewrite slides 6 and 7 and their notes to say every pair must lose 0.7 to 1.2 inches, by rerouting or moving the slot. (15 minutes)
  - Add the glass condition for SSD 1 on the current laminate to slides 2, 6 and 7, their notes and the workbook's results table, matching slide 12. (20 minutes)
- **35 minutes** (counts)
  - Check the pair-length list, then reword slides 6 and 7, their notes and the workbook result: all 16 digitizer pairs must be rerouted under 5.2 inches, or the slot moved closer. (15 minutes)
  - Add the glass condition for SSD 1 on the current laminate to the tables and notes on slides 2, 6 and 7, and to the workbook's results sheet, matching slide 12. (20 minutes)
- **40 minutes**
  - Check the pair-length list, then reword slides 6 and 7 and their notes: staying on ML-9 means rerouting all 16 digitizer pairs to 5.2 inches or less, or moving the slot. (20 minutes)
  - Add the glass condition for SSD 1 on the current laminate (replace 1080 glass or angle the pairs) to slides 2, 6 and 7, their notes, and the workbook's Results sheet. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Slide 7 and its notes say the digitizer link works on the current laminate if its longest pair is shortened to 5.2 inches. All 16 pairs are over that limit, so the whole link must be rerouted or the slot moved. *(reasoning or advice)*
2. Slides 2 and 6 say SSD 1 needs only a new clock buffer. Slides 7 and 12 say that on the current laminate it also needs the 1080 glass replaced or the pairs routed at an angle. The summary tables omit that condition. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's Results sheet lists a lower-loss laminate as one possible cure for the drive bay link. The quoted laminate still leaves it 2.0 dB over budget, as the same row shows; the practical fix is a retimer. *(reasoning or advice)*

The verdict: The loss, clock and via figures are correct, all eight questions are answered, and the recommendation is sound. However, it understates what staying on the current laminate involves: rerouting the whole digitizer link, and a glass fix for SSD 1 that the summary tables omit.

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
| What it does best | It turns the group's own files into a correct, live loss budget and a clear fix for each of the six channels, with every question answered. | It gets the loss, via-stub and clock results right for all six channels, then turns them into four clear board changes backed by a live workbook. | It gets every channel's loss budget right, including the traps in test data, temperature, via stubs and clock, and turns them into clear fixes. |
| What holds it back | It makes staying on the current laminate look easier than it is, understating the digitizer reroute and leaving SSD 1's glass fix out of the summaries. | It understates the stay-on-current-laminate option: all 16 digitizer pairs need shortening, not one, and SSD 1's glass-weave fix is missing from the summary tables. | The stay-on-current-laminate option is undersold: all 16 digitizer pairs need shortening, not just the longest, and SSD 1's glass condition is missing from the summaries. |
| Why this grade | The main results and recommendation are right, all eight questions and sixteen rules are answered, and the notes stand alone. The confirmed mistakes affect mainly the option it advises against, and are quickly corrected. | All eight questions and all sixteen routing rules are answered, the sums are right, and the notes stand alone. The confirmed mistakes affect only the option it advises against, so the main recommendation still holds. | All eight questions and all 16 routing rules are answered, the numbers hold up, and the workbook is live and easy to change. The mistakes affect only the option it advises against. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The budgets, recommendations and all eight answers hold up against the source files. The faults sit in a non-recommended option, a secondary input sheet and one generic hint; none changes the board plan or the session.
- **Nothing** (the middle answer). The calculations match the source files, all eight questions and 16 rules are answered, and the workbook recalculates. The confirmed slips are loose wording and a duplicated input; correcting them would only strengthen the recommendation.
- **17 minutes**. The calculations, recommendation and all eight answers are sound and clearly presented. But the cheaper material option is made to look easier than it is, which could sway Heather's purchase decision, and one workbook input can leave an outdated result.
  - Correct the slides, notes and message: staying on today's board material means shortening all 16 digitizer card traces to 5.2 inches, not just the longest one. (12 minutes)
  - In the workbook's Channels sheet, link the drive bay's second set of cable and board lengths to the first, so one change updates every result. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **28 minutes**
  - Check the pair-length list, then reword slides 6 and 7, their notes and the message: all 16 pairs must be re-routed to 5.2 inches or less, shortening each by 0.7–1.2 inches. (20 minutes)
  - Make the retimer-to-drive row take its cable and second-board lengths from the main drive bay row, recolour those cells as formulas, and test that a change carries through. (8 minutes)
- **35 minutes** (counts)
  - Say all 16 digitizer pairs, now 5.9 to 6.4 inches, must be re-routed to 5.2 or less, correcting slides 6 and 7, their notes, the message and the workbook's advice. (25 minutes)
  - Make the retimer-to-drive row take its cable and second-board lengths from the main drive bay row, recolour those cells as formulas, then test that a change carries through. (10 minutes)
- **35 minutes**
  - Check the pair-length list, then reword slides 6 and 7, their notes, the workbook's result text and the message: all 16 pairs need re-routing to 5.2 inches or less. (25 minutes)
  - Link the retimer-to-drive row's cable and second-board cells to the main drive bay row, recolour them as formulas, add a short note, and test that a change carries through. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For staying on the current laminate, the deck and message say to shorten the digitizer card's longest trace pair to 5.2 inches. All 16 pairs are longer than that and fail, so the whole link needs re-routing, a much bigger job than described. *(reasoning or advice)*
2. In the workbook's Channels sheet, the drive bay's cable and second-board lengths are typed in two places. Changing them on the main row leaves the retimer-to-drive result at its old value, with no warning, so Juan could read a stale margin. *(does not work)*

Slips that would do no harm:

1. The workbook's Results sheet lists "lower-loss laminate" as one way to fix the drive bay link. The quoted low-loss laminate still leaves that link 2.0 dB over budget; it needs a retimer, as the deck correctly says. *(reasoning or advice)*

The verdict: The loss figures, channel results and answers to all eight questions are sound and clearly explained. However, it understates the re-routing needed to keep the current laminate, and one part of the workbook does not update when the drive bay cable length changes.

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
| What it does best | It gets all six channel results right, including coupon launches, heat, via stubs and the failing clock buffer, and says plainly what each link needs. | It works out all six channels correctly, catching the test-launch loss, heat, via stubs and failing clock buffer, then says exactly what each link needs. | It gets all six channel budgets right, including coupon launches, board heat, via stubs and the failing clock buffer, and says plainly what each link needs. |
| What holds it back | It describes staying on the current laminate as shortening one digitizer pair, when all sixteen pairs are too long and need re-routing. | It says shortening the digitizer's longest pair is enough on the current laminate, when all 16 pairs are too long and need re-routing. | It describes staying on the current laminate as shortening one long digitizer pair, when all sixteen pairs exceed the limit and need re-routing. |
| Why this grade | All eight questions and sixteen rules are answered, the main numbers are sound, and the notes work for absent readers. The understated re-routing affects only the option it advises against, and the workbook's double entry is a small trap. | Every question is answered, the margins are right, and the notes work for people only reading. The understated re-routing job affects only the option it advises against, and the workbook trap is avoidable. Most professionals would deliver less. | The central answers are correct, all eight questions and sixteen rules are covered, and the notes work for absent readers. The understated re-routing and one duplicated workbook input affect side cases, not the recommended build. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed ML-9 loss per inch from the coupon CSV (10 in minus 2 in, divided by 8, plus 12 %) and VL-4 from JRC plus 6 %: all match. The 200 copied coupon rows match the CSV.
- Rebuilt all six channel budgets, plus the two retimer segments, independently on both laminates: every margin matches the workbook, slides and message.
- Via stubs from the JRC stackup (78.9 mil on L3, 11.7 mil on L10) and the quarter-wave frequency of 19 GHz: correct.
- Clock root sum of squares (0.391, 0.284, 0.163 ps), the 0.102 ps buffer allowance and the U15 output count: correct.
- Maximum lengths in rule 3, price factors, lead times, throughput and bit errors per day: correct.
- Checked the maximum lengths against every pair on the 'Pair lengths' sheet: all 16 channel A pairs exceed the ML-9 limit, not only the longest.
- Recalculated the workbook in LibreOffice with changed laminate, length, layer, temperature, Trial material and clock buffer: results respond correctly. Changing the cable on Channels row D does not reach D-2.
- All eight questions are answered, all 16 routing rules are covered (12 change, 4 stay), and the notes' timings add to 45 minutes.
- Looked at the rendered images of all 16 slides and the first four workbook pages: no clipped or overlapping content found.

Inspector 2:

- Worked all six channel budgets independently from TN-118, the channel sheet, the coupon (10 in minus 2 in, over 8 in) and the JRC VL-4 figures: every margin in the deck, message and workbook matches (A +3.46/-1.71/+2.50, B +10.8/+6.6/+8.4, C +4.3/-4.1/+2.3, D +2.5/-7.1/-2.0, E +8.6/+11.2, F +6.1/+8.3)
- Retimer split of channel D (4.80 in on L3 with 2 vias, then 1.00 in L1, cable and BP1): +7.7/+10.9 and +10.0/+12.0 dB confirmed
- Stubs from the JRC stackup: L3 78.9 mil, L10 11.7 mil, backdrilled 12 mil max, all correct against the 90 and 15 mil limits
- Clock RSS: 0.391/0.284/0.163 ps confirmed; U15 fails at 32 GT/s; six outputs all used, a seventh needed; 0.102 ps maximum for a new buffer is correct
- Recalculated the workbook in LibreOffice: no difference from stored values and no errors
- Changed lengths, layers, laminate (ML-9, VL-4, Trial), rate, clock buffer and board temperature: Results and Try it updated correctly
- Compared all 200 coupon rows in the workbook with the CSV: identical
- Maximum lengths in rule 3 (5.2/9.3, 6.8/10.8, 6.9/12.2, 9.8/17.4 in; 10.1 and 8.5 in at 16 GT/s) confirmed
- TG-DR-014: all 16 rules are covered, the rev C wording is quoted correctly, and the 12 change / 4 stay count is right
- All eight questions are answered on the slides listed on slide 1; 16 slides, all with notes, and the note timings add up to 45 minutes
- Throughput, 1 TB times, bit errors per day, amplitude percentages, panel price 1.44 and 22 working days all confirmed
- Rendered and viewed every slide and the Results and Try it sheets: no overlaps or unreadable parts, and charts match the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ML-9 trace loss at 23 C comes from the two coupon lengths, (10 in minus 2 in)/8, which removes the launches: inner L3/L10 about 0.50, 0.82 and 1.35 dB/in and outer L1 about 0.55, 0.90 and 1.50 dB/in at 4, 8 and 16 GHz. At 85 C multiply ML-9 by 1.12 and VL-4 by 1.06.
   - The work **agrees**
2. At 32 GT/s on ML-9, hot, against 36 dB with 3 dB held back (limit 33): A 34.7 dB (inside 36, but eats into reserve, 1.7 over limit), B 26.4 (works as routed), C 37.1 (fails), D 40.2 (fails). A and D figures assume the L3 vias are backdrilled.
   - The work **agrees**
3. At 32 GT/s on VL-4 (carrier and BP1), hot: A 30.5 dB, B 24.6, C 30.7, all within the 33 dB limit; D 35.0, still 2.0 over. So VL-4 fixes A and C, and D needs a retimer on either laminate.
   - The work **agrees**
4. D with a retimer 1.00 in before J8, on ML-9: module side about 25.3 dB, drive side about 23.0 dB, each against its own 36 dB with 3 dB held back. On VL-4 about 22.1 and 21.0 dB. A retimer, not a redriver, because only a retimer recovers the data and restarts the budget.
   - The work **agrees**
5. Channels that do not move up pass on both laminates: E at 16 GT/s 17.4 dB (ML-9) and 14.8 dB (VL-4) against 28 with 2 held back; F at 8 GT/s 13.9 and 11.8 dB against 22 with 2 held back. Today at 16 GT/s on ML-9, A 22.5, B 15.2, C 21.7, D 23.5 dB all pass the 26 dB limit.
   - The work **agrees**
6. L3 through vias leave a stub of about 79 mil (91.2 minus 12.3). Quarter-wave resonance is about 19 GHz with Dk 3.85, lower in practice with via pad loading, so close to the 16 GHz Nyquist but far above 8 GHz. Channels A and D need backdrilling (12 mil stub maximum) or a move to L10; C on L10 has an 11.7 mil stub and is fine as is.
   - The work **agrees**
7. Clock buffer U15 does not pass at 32 GT/s: root sum of squares of 0.11 and 0.12 ps is 0.163 ps against the 0.15 ps PCIe 5.0 limit. It passes at 16 GT/s (0.28 against 0.5 ps). A replacement needs additive jitter of about 0.10 ps or less with the 32 GT/s filter.
   - The work **agrees**
8. PCIe 5.0 is still two-level NRZ with 128b/130b coding; PAM4 and flit mode arrive with 6.0. Line rate after coding per direction: x4 goes from 7.9 to 15.8 GB/s and x8 from 15.8 to 31.5 GB/s, with real throughput lower after packet overhead.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
