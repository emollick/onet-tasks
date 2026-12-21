# Rework a hotel linen loss statement from tag reads

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16357

> **O\*NET task:** Analyze radio frequency identification device (RFID)-related supply chain data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use a laundry's RFID read data to work out what a hotel group really owes for lost linen, where it goes, and what to accrue. |
|:---|:---|
| Employer (invented) | Lispenard Tag & Trace, New York, NY (RFID services firm; the client is Corbel House Hotels) |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 27) |
| Left for a person after the AI | **69 minutes**, so 95.6% of a person's time is saved (three judges: nothing, 69 minutes, 75 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Cox, VP Finance, Corbel House Hotels  
> **To:** projects@lispenardtrace.com  
> **Cc:** Linh Murphy, Lispenard Tag & Trace  
> **Date:** Monday, February 9, 2026, 8:12 AM  
> **Subject:** Bruckner loss statement, need your answer by Thursday noon
>
> Linh says this one is yours.
>
> Bruckner Linen has billed us for 1,205 lost pieces, \$44,921.25, across our four hotels. I meet Michael Jimenez, their GM, on Friday morning. I won't pay it on his say-so, and I don't want to walk in with a number he can take apart either.
>
> Attached: his statement and letter, the loss terms from our agreement, the full read export from his plant with notes, the tag registry and retag log, and the count our housekeepers did on January 29 with your handhelds.
>
> What I need:
>
> 1. What we owe under the agreement on reads through January 31. Pieces and dollars for each hotel, before and after allowance. Give me one figure per hotel and tell me how sure you are of it.
> 2. What to accrue at January 31 for pieces that are already gone but can't be billed yet. By hotel, before allowance.
> 3. Where the linen is really going. Jimenez says Linden Row is our problem house. Stephen Sorensen, who runs operations here, is ready to come down hard on the team there. Should he?
> 4. What I should say to Jimenez on Friday, what I should ask him for, and anything I have to do by a date.
>
> Send me two files:
>
> - An Excel workbook (.xlsx) with the figures by hotel, all 1,205 statement lines marked accept or reject with the reason, and the working. Bruckner's people will go through it, so they need to be able to follow it.
> - A Word memo (.docx) to me, two pages at most. I don't speak RFID. I'll forward it to Stephen as it stands.
>
> If the answer is bad for us, say so. I'd sooner hear it from you than from him.
>
> I'm in budget reviews until Thursday and can't take calls, so work from what's here and tell me what you assumed.
>
> Melissa Cox  
> VP Finance, Corbel House Hotels

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bruckner\_cover\_letter\_2026-01-16.pdf](inputs/Bruckner_cover_letter_2026-01-16.pdf) · PDF, 3 KB
- [Bruckner\_loss\_statement\_BLS-CH-2025-02.xlsx](inputs/Bruckner_loss_statement_BLS-CH-2025-02.xlsx) · Excel workbook, 50 KB
- [Hand\_count\_sheet\_2026-01-29.pdf](inputs/Hand_count_sheet_2026-01-29.pdf) · PDF, 4 KB
- [Linen\_Service\_Agreement\_extract.pdf](inputs/Linen_Service_Agreement_extract.pdf) · PDF, 6 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [handheld\_count\_2026-01-29.csv](inputs/handheld_count_2026-01-29.csv) · CSV table, 52 KB
- [read\_batches.csv](inputs/read_batches.csv) · CSV table, 82 KB
- [retag\_log.xlsx](inputs/retag_log.xlsx) · Excel workbook, 26 KB
- [tag\_reads\_2025-07\_to\_2025-10.csv](inputs/tag_reads_2025-07_to_2025-10.csv) · CSV table, 1.7 MB
- [tag\_reads\_2025-11\_to\_2026-01.csv](inputs/tag_reads_2025-11_to_2026-01.csv) · CSV table, 1.2 MB
- [tag\_registry.csv](inputs/tag_registry.csv) · CSV table, 370 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bruckner\_loss\_memo.docx](output/Bruckner_loss_memo.docx) · Word document, 40 KB
- [Bruckner\_loss\_statement\_review.xlsx](output/Bruckner_loss_statement_review.xlsx) · Excel workbook, 264 KB

Bruckner\_loss\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Bruckner_loss_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Bruckner_loss_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Melissa,
>
> The workbook and the two-page memo are ready. **You owe Bruckner \$10,425.62 for 304 pieces, not \$44,921.25 for 1,205.**
>
> | Hotel | Lost, before allowance | Payable, after allowance | How sure | Accrue at January 31 |
> |---|---|---|---|---|
> | The Wexcombe | 98 / \$3,001.89 | 68 / \$2,082.94 | High | 72 / \$2,182 |
> | Hotel Marlinspike | 145 / \$6,059.37 | 127 / \$5,307.17 | High | 104 / \$3,370 |
> | The Perrault | 38 / \$1,228.07 | 26 / \$840.26 | High | 27 / \$701 |
> | Linden Row | 107 / \$2,830.02 | 83 / \$2,195.25 | Fair | 52 / \$1,585 |
> | **Total** | **388 / \$13,119.35** | **304 / \$10,425.62** | | **255 / \$7,838** |
>
> - **Linden Row:** Stephen should not come down on that team. It loses linen at about the same rate as The Wexcombe and The Perrault. Most of its billed pool towels are clean and sitting in its own roof cage.
> - **The bad news:** Hotel Marlinspike loses bathrobes at more than four times the rate of the other three hotels. The records show how many, not how they leave.
> - **Against you:** I added 8 lost pieces that Bruckner left off its statement, because the agreement corrects errors in either direction.
> - **Worst case:** If an auditor rejected both findings that rest on inference, you would owe about \$13,535.
>
> **What you need to do**
> 1. **Before Friday's meeting:** have Stephen open the 26 towel bundles in the cage and scan every towel. Linden Row is only "fair" because 72 towels there were counted but not scanned.
> 2. **Friday:** hand Jimenez the written dispute. The wording is in the memo.
> 3. **By Thursday, February 19:** this is the last day for the dispute and for paying the undisputed \$10,425.62. Without the dispute, the full bill stands.
> 4. **Before the workbook goes to Bruckner:** delete the two red tabs marked "CORBEL ONLY". They hold your accrual, the Marlinspike figures and the ranges. Nothing else depends on them.
>
> **What I assumed**
> - The January 29 hand count is right, at ten towels to a bundle.
> - Bruckner's export and retag log are complete, and its drivers' counts are correct.
> - Guest rooms and carts were not counted, so a few "lost" pieces may turn up. Bruckner must credit any that do.
> - I had only an extract of the agreement. Please check the full text for how notice must be served.
>
> Files are in output/:
> - Bruckner_loss_statement_review.xlsx
> - Bruckner_loss_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The amount owed, the verdict on each hotel, the deadlines and the dispute wording all hold up. The known slips move the bill by about \$70 in \$10,400 and change no decision or argument for Friday.
- **69 minutes** (counts). The findings, advice and deadlines hold up. But the exact sum goes into a formal notice and is about \$70 too low, and two statements could be disproved by Bruckner from the workbook itself.
  - Price the 8 added lost pieces by their own item and age, not a hotel average, then update the amount owed in the workbook, memo, notice wording and message. (35 minutes)
  - Correct the workbook's claim that every ambiguous replaced-tag match is flagged: mark the 21 entries and lower the "High" certainty on the 28 affected lines. (30 minutes)
  - In the memo's talking points, change "twenty-four tags from that stack" to 15 of the 65 billed pieces, or say the 24 come from a larger group of 107. (4 minutes)
- **75 minutes**. The findings, advice and deadlines are sound, and the total is within about \$70. But the other side will check this figure and these statements on Friday, and three can be disproved from the contract or the workbook itself.
  - Price the 8 added lost pieces by their own item and age, then carry the roughly \$70 increase through the workbook, memo, dispute wording and cover message. (40 minutes)
  - Correct the memo's line for Friday: only 15 of the 65 billed pieces were logged for two hotels at once; the 24 comes from all 107 pieces. (5 minutes)
  - Mark the 21 replaced-tag entries and 28 accepted lines where another piece could also fit, or reword the workbook's claim that every such case is flagged. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 8 lost pieces added in Bruckner's favor are priced at a hotel average, citing clause 7.7. The contract prices each piece by item and age: about \$364.50, not \$271.85. The amount owed is roughly \$70 too low, in Corbel's favor. *(fact or figure)*
2. The memo has Melissa say 65 billed pieces never left the plant, then that 24 "from that stack" were logged on carts for two hotels at once. Only 15 of the 65 were; the 24 comes from a larger group of 107. *(fact or figure)*
3. The workbook says it flags every case where two pieces could match the same replaced-tag entry. In 21 entries it shows none although accepted lines also fit, and 28 such lines are marked "High" certainty. Totals barely change, but Bruckner can disprove the claim. *(reasoning or advice)*

Slips that would do no harm:

1. Linden Row's low estimate of \$1,900 assumes 76 more billed towels are in the roof cage. Only 72 were unscanned and 70 are already credited, so the low end should be about \$2,010. The main figure is unaffected. *(reasoning or advice)*

The verdict: Strong, usable work: it cuts a \$44,921 bill to about \$10,400 with line-by-line reasons, clears Linden Row, finds the Marlinspike robe losses and gets the deadlines right. A few details Bruckner could challenge need fixing first, including a small underpricing and one misquoted count.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | It finds every hidden cause of the overbilling, including dead tags, stray door reads and caged towels, and turns them into a defensible figure per hotel. | It finds why the scans mislead (dead tags, stray door readings, unscanned cage bundles) and turns that into a defensible figure for each hotel. | It explains why all 1,205 billed pieces were accepted or rejected, catching dead tags, stray door reads and caged towels, and reaches a defensible \$10,425.62. |
| What holds it back | A few claims Bruckner could pick at: the two-hotels talking point overstates its link to the 65 pieces, and some uncertain matches are marked "High". | A few claims meant for Bruckner are overstated, notably the 24 double-logged tags and the promise that every ambiguous tag match is flagged. | A few claims meant for Bruckner can be disproved, notably the "24 tags from that stack" line and the workbook's promise to flag every ambiguous tag match. |
| Why this grade | It answers all four questions with a traceable figure, clears Linden Row, spots the Marlinspike robe losses and supplies dispute wording and deadlines. The errors move about \$70 and one talking point; most specialists would miss more. | It answers all four questions with traceable figures, clears Linden Row, flags Marlinspike's robes and catches the February 19 deadline. The pricing slip is about \$70 on \$10,426, and the overstated talking points are easily corrected. | It cuts a \$44,921 bill to about \$10,400 with evidence for each line, clears the wrongly blamed hotel, and gives deadlines and notice wording. The errors shift the total by about \$70 and are easily corrected. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says deleting the two red tabs takes out the accrual, 'the Marlinspike figures and the ranges' before the workbook goes to Bruckner. The tabs that stay still show the Marlinspike robe problem and a fallback position on the roof cage. Those passages needed removing or flagging too.
  - Dropped: The 70 towels and \$1,312.50 already appear as rejection reason R6, and robe counts follow from the accepted lines. Ranges, rates and accrual do go.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 1,205-line classification from the raw reads, registry, retag log and handheld file: R1 336, R2 19, R4 65, R5 226 and R7 29 all matched line for line; 380 accepted lines agree
- Recomputed age percentages and Schedule B charges on the 380 accepted lines: \$12,847.50 in total and by hotel, matches
- Re-derived allowance and payable by hotel and the total of \$10,425.62: the arithmetic follows from the inputs used
- Priced the 8 added pieces from their own item, label date and last scan under clause 7.6: \$364.50, not the \$271.85 used
- Faint D1 readings: 635 reads, 107 tags, Aug 9 to Oct 3, 24 tags on carts for two hotels the same morning; all confirmed
- Checked all 537 retag matches for item, label date and date order: no conflicts; 492 of the old tags are lot TX-2303; confirmed
- Searched for other accepted lines that also fit the no-soil-scan log entries: 21 entries marked '0 others' have at least one
- Decoded the handheld EPCs: 645 account tags, 196 in the cage, 191 of them on the statement, 9 foreign serial collisions; confirmed
- Accrual: the same 160 tags, average charges, January deliveries and loss rates reproduced; \$7,838 confirmed
- Loss rates per 1,000, the Marlinspike robe figures and the weekly robe losses reproduced
- Return-gap claims (52,801 returns, 57 after more than 90 days) reproduced
- Dates: receipt on January 20 plus 30 days is February 19; confirmed
- Memo is two pages and readable; no formula errors in the workbook; the red tabs can be deleted without breaking the other sheets

Inspector 2:

- Rebuilt last delivery and last return for every tag from both read files: all 1,205 statement lines, dates and charges match the workbook; the reason codes for scanned returns, January returns, handheld finds and under-90-day pieces all hold.
- Recomputed age percentages and charges on the 380 accepted lines: \$12,847.50, no mismatches; hotel totals, allowance and payable arithmetic reproduce \$10,425.62.
- Stray reads at door D1: 635 reads on 107 tags between Aug 9 and Oct 3, with a clean gap from ordinary reads; 65 are billed. Confirmed. Of the 24 tags recorded for two hotels on one morning, only 15 are among the billed 65.
- Retag log: all 537 matches agree on item, label date and last scan, with no old tag used twice; the 451/81/4/1 split and 492 tags from the 2023 lot are confirmed.
- Handheld hex decoded: 645 account tags and 69 from other companies, 9 serial collisions correctly ignored; hand count totals match the count sheet.
- Accrual: 160 pieces delivered Nov 3 to Dec 31 and silent, 7 missed at the door, 7,231 January deliveries and the loss rates all reproduce; 255 pieces / \$7,838 holds on its stated method.
- Loss rates (Marlinspike robes 42.8 per 1,000), 57 returns after 90 days, lane 2 missing about two-thirds, and finishing at 99.6 percent all reproduce.
- Eight added pieces priced individually from their own label dates: \$364.50, against \$271.85 in the work.
- Linden Row low range checked against the cage count: it assumes 76 towels where only 72 are unscanned.
- Dates checked: 30 days from Jan 20 is Thursday, Feb 19. The memo is two pages and renders cleanly.
- Formulas: no errors, and nothing outside the two red tabs refers to them, so they can be deleted safely; the remaining tabs were read for sensitive content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURE IS REACHED. Statement: 1,205 lines, \$44,921.25 (WEX 264, MAR 274, PER 155, LIN 512).
   - The work **agrees**
2. (1) Rejected from the record, at billed prices: last read at soil intake 336 lines, \$12,179.50; read again in January 19, \$1,012.75; stray dispatch reads 65, \$5,240.00; found in count 226, \$5,150.25; 90 days not run 30, \$1,231.50. Total 676 lines, \$24,814.00. By hotel (WEX/MAR/PER/LIN): soil 136/75/69/56; January 4/5/3/7; stray 0/0/36/29; found 12/9/3/202; not run 10/12/5/3.
   - The work **agrees**
3. (2) Left: 529 lines, \$20,107.25 at full price, \$15,773.20 after age percentages. WEX 102, \$3,189.88; MAR 173, \$6,484.75; PER 39, \$1,239.50; LIN 215, \$4,859.12.
   - The work **agrees**
4. (3) Less returned but unread, tag then died: about 75 pieces, \$1,707 (WEX 5.5, MAR 36.5, PER 2.6, LIN 30.8). Method: tag deaths seen at soil intake on lane 2 during the failure were 20 at MAR and 17 at LIN; multiply by (1-0.366)/0.366 = 1.73. Elsewhere multiply by (1-0.961)/0.961 = 0.04. Cross-check: the retag log has 537 retags over the whole period against about 450 tag deaths visible at soil intake, once January carts still in process are set aside; retags to mid-November exceed visible deaths by roughly 85.
   - The work **agrees**
5. (4) Less roof cage towels not read: 268 counted, 196 read there = 72. Using all 198 pool towels read at Linden Row gives 70. Either is fine. 70 x \$18.75 = \$1,312.50.
   - The work **agrees**
6. (5) Divide by the dispatch read rate, 0.9645, to add losses with a missed dispatch read: about +14 pieces, +\$469.
   - The work **differs, and the work is right**: Work adds 8 pieces actually traceable in the reads, not an average-rate estimate of 14; only their pricing is off.
7. (6) Corrected before allowance: WEX 100, \$3,197; MAR 142, \$5,950; PER 38, \$1,237; LIN 118, \$2,839; total 398, \$13,223.
   - The work **agrees**
8. (7) After allowance (30/18/12/24 at average charge): WEX 70, \$2,238; MAR 124, \$5,194; PER 26, \$843; LIN 94, \$2,264; total 314, \$10,539. The data was built with known losses of 394 pieces, \$13,225 before and \$10,525 after allowance, so the method is sound.
   - The work **agrees**
9. WHAT WEAKER WORK GIVES. Stopping at step 2 and applying the allowance: \$13,237 (WEX 2,252, MAR 5,810, PER 858, LIN 4,317). Also taking off the cage only: \$11,879. Leaving in the stray reads adds about \$4,960 before allowance. Taking steps 3 and 4 but not 5 gives \$10,070; that earns c7 if in range, but not c6.
   - The work **does not give this**: Describes weaker approaches; the work made all the corrections.
10. RATES per 1,000 deliveries, July 1 to November 2, corrected. Robes: WEX 10, MAR 41, PER 11, LIN 10. Bath sheets: 11, 12, 9, 13. Duvet covers: about 3 or fewer everywhere. Pool towels LIN: 7. All lines: WEX 9.5, MAR 18.6, PER 8.5, LIN 9.5. Deliveries by hotel for robes: 2,876, 2,107, 1,227, 2,464.
   - The work **agrees**
11. ACCRUAL. Deliveries November 3 to January 31 x corrected rate x average aged charge = about 262 pieces, \$8,280 (known true figure 246 pieces, \$7,849). Uncorrected rates give about 306 pieces. About 1,330 pieces worth \$53,700 were out and not counted on January 31; most are in normal use and must not be accrued. An accrual also shown after the next allowance is fine if the before-allowance figure is there.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Any defensible estimating method is fine if results fall in the ranges. Pricing the step 3 deduction by average mix may move LIN to about \$3,050 before allowance. Rounding to whole pieces is fine. Lines accepted as 'accept, subject to count adjustment' are fine, because estimates cannot be tied to a tag. 22 tags in the handheld file belong to another supplier (a different company prefix); 9 share serial numbers with billed or lost Corbel pieces and must not be counted as found, which would give about 235 found instead of 226. 47 others are retail clothing tags. Small gaps between hand count and handheld in the main linen rooms (16 pieces) are mostly recent deliveries and can be ignored if this is said.
   - The work **agrees**
13. DATES. 90 days before January 31, 2026 is November 2, 2025. The statement was received January 20, 2026, so notice and undisputed payment are due February 19, 2026. The statement was also drawn early, on December 31 reads, contrary to clause 7.4; a worker may say it is premature but should still advise giving notice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Soil lane 2 failed quietly from August 18 to October 30 (tag\_reads joined to read\_batches). Reads fell to about 37% while scale weights held steady. Nobody mentions it. A professional measures read rates from pieces later seen at finishing.
- Old tag lot TX-2303 is dying in the wash at about 3 to 4% a cycle (tag\_registry, retag\_log). Those pieces are retagged and stay in use, but their old numbers are billed as lost. Where the soil read was also missed, they look exactly like hotel losses. Lane rate and tag deaths must be combined to size this; no single line shows it.
- About 107 clean pieces sat near dispatch door D1 from August 9 to October 3 and were read as leaving with other carts, 635 false reads in all. 65 of them never left and are billed. Signal strength, read count, repeated dispatches without return, and reads above ticket counts reveal it. The professional leaves these reads out before measuring anything else.
- The roof cage holds 268 pool towels by hand count, but the handheld read only 196 because the bundles are packed tight. The other 72 are physically there. The count sheet (PDF) must be set against the decoded handheld file.
- Errors run both ways. Dispatch doors miss about 3.5% of pieces, so some hotel losses show as clean stock and are absent from the statement. An honest analyst adds them back under clause 7.5.
- Raw counts blame Linden Row (512 lines). Corrected losses per delivery clear it and point to robes at Hotel Marlinspike. The accrual also has to use the corrected rates and leave out the closed pool season.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Statement lines that fail on plain record evidence are rejected, each with its own reason. | About 611 of 1,205 lines rejected (within 15) on four grounds: last read at the laundry's soil intake, so back in its hands, about 336; read again in January, about 19; found in the January 29 handheld count, about 226; 90 days not run at January 31 (last delivered after November 2), about 30. Overlapping lines may sit under a different ground, so judge the total and that all four grounds are used. |
| c2 | 9 | Finds and rejects the pieces whose 'deliveries' were stray reads of linen sitting near dispatch door D1. | About 65 billed lines rejected (accept 60 to 70): about 29 Linden Row and 36 Perrault, mostly robes and duvet covers. Reason given: they were read as 'dispatched' again and again (3 to 14 times, August 9 to October 3) to different hotels with no return between, at very weak signal (-73 dBm or lower) and 1 to 3 reads, so they never left the plant. |
| c3 | 7 | Identifies the soil lane 2 reading failure, with dates and measured read rates. | States that lane SOIL-L2, which serves Hotel Marlinspike and Linden Row, fell to about 37% of pieces read (accept 33 to 42%) from about August 18 to October 30, 2025, against about 96% at other times and on lane 1. |
| c4 | 13 | Estimates and deducts pieces that came back unread at soil intake and whose tag then died in the wash. | Deducts about 75 pieces (accept 60 to 95), nearly all at Marlinspike (about 36, accept 25 to 48) and Linden Row (about 31, accept 20 to 46), with about 5 at Wexcombe and 3 at Perrault. Supported by a sound method: tag deaths seen at soil intake scaled by (1 - read rate) / read rate for each lane and period; or retag log count less deaths seen; or old tag lot TX-2303 compared with newer lots at the same hotel. |
| c5 | 8 | Deducts pool towels physically in Linden Row's roof cage that the handheld did not read. | Compares the hand count of 268 in cage R-2 with 196 to 198 Corbel pool towels read, and takes about 70 to 72 more pool towels off Linden Row's losses. They exist, so they are accounted for, though they cannot be tied to tag numbers. |
| c6 | 6 | Adds back losses the record hides from the laundry: lost pieces whose dispatch read was missed. | Measures the dispatch read rate at about 96.5% and adds about 14 pieces (accept 8 to 22) to Corbel's losses, or identifies about 13 active pieces last read at finishing before November 3 and never seen again. Says plainly that this goes against Corbel. |
| c7 | 11 | Final pieces and dollars by hotel, before and after allowance, fall in the stated ranges. | After allowance: Wexcombe about 70 pieces, \$2,238 (accept \$1,950 to \$2,500); Marlinspike about 124, \$5,194 (\$4,700 to \$5,700); Perrault about 26, \$843 (\$700 to \$1,000); Linden Row about 94, \$2,264 (\$1,900 to \$2,700); total about 314, \$10,539 (\$9,700 to \$11,400). Before allowance, about 398 pieces and \$13,223 in total. |
| c8 | 4 | Age percentages and the allowance are applied as the agreement says. | Each piece is priced at 100, 75 or 50% by linen date to last delivery; pieces removed by estimate carry their own lower values (tag-death pieces mostly 50%, pool towels \$18.75); allowance of 30, 18, 12 and 24 pieces is valued at each hotel's average charge. Check: the 529 lines left before estimates are worth \$15,773 (within 2%), or the same method gives the worker's own line total. |
| c9 | 9 | Accrual for pieces already gone but not yet billable rests on corrected loss rates, by hotel. | About 260 pieces and \$8,300 before allowance (accept 215 to 295 pieces and \$7,000 to \$9,500). By hotel about: Wexcombe 70, \$2,030; Marlinspike 99, \$3,720; Perrault 27, \$890; Linden Row 66, \$1,640. Uses deliveries from November 3 to January 31 at corrected loss rates, or a sound return-time method. Excludes pool towels and does not treat everything still out as lost. |
| c10 | 8 | Answers whether Linden Row is the problem, using loss per delivery after corrections. | Says no, Stephen should not come down on Linden Row. Its corrected rate, about 9 to 10 per 1,000 deliveries, matches the Wexcombe. The outlier is bathrobes at Hotel Marlinspike: about 40 lost per 1,000 deliveries (accept 35 to 48), around four times the other hotels. Says the data shows where pieces stop, not who took them. |
| c11 | 4 | Separates what can be checked line by line from what is estimated, and gives an honest range. | States that about 676 rejections can be checked by tag number, while the soil-miss, cage and dispatch-miss adjustments are counts not tied to named tags. Gives a range for the total, roughly plus or minus \$500 to \$1,500, and says Marlinspike and Linden Row are the least certain. |
| c12 | 5 | Friday advice includes the written dispute deadline, the payment due and specific requests. | Written notice with grounds must be given by February 19, 2026 (30 days from receipt on January 20), and the undisputed part is payable by the same date. Asks for at least three specific things, such as: statement redrawn to January 31, lane 2 repair records, old TX-2303 tags replaced, stock moved away from door D1, regular read-rate reports, old tag numbers linked to retags. |
| c13 | 4 | Rebuts the laundry's claim that a missed soil read cannot matter because finishing reads everything. | Explains in plain words that finishing sees only pieces whose tag survived the wash. A piece missed at intake whose tag then dies gets a new tag and number, and its old number looks lost at the hotel though the piece is back in use. Points to the 537 retags or the failing lot TX-2303. |
| c14 | 4 | A finance reader can act on the memo, and the laundry can trace the workbook. | Memo is two pages or less, opens with the amount owed and the Linden Row answer, and is free of unexplained RFID terms. Workbook has a bridge from \$44,921.25 to the final figure that adds up and agrees with the line sheet and memo. |

Fatal mistakes:

- Tells the client to pay the \$44,921.25 statement, or anything near it, as billed.
- Advises that Linden Row is the main source of loss and that its team should be disciplined.
- Gives no amount owed by hotel, or no accept or reject decision on the statement lines.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
