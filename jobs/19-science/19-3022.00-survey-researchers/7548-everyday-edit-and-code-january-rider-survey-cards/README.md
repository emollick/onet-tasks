# Edit and code January rider survey cards

[All jobs](../../../README.md) › [Science](../../README.md) › [Survey Researchers](../README.md) › everyday assignment for O\*NET task 7548

> **O\*NET task:** Review, classify, and record survey data in preparation for computer analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a raw keyed file and 16 scanned cards from a bus rider survey into a clean, fully coded data file with an edit log. |
|:---|:---|
| Employer (invented) | Cantrell Voss Engineering & Planning, Little Rock, AR |
| To hand over | CSV data file and Excel coding workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Robertson, Service Planning Manager, Big Rock Transit Authority (BRTA)  
> **To:** Kayla Howard, Survey Research Group, Cantrell Voss Engineering & Planning, khoward@cantrellvoss.com  
> **Date:** Tuesday, February 10, 2026, 11:52 AM  
> **Subject:** Rider survey cards, need clean file by Friday
>
> Kayla,
>
> Between meetings so this is quick. The January on-board survey is keyed, sort of, and I need your group to get it ready for analysis. Daniel Estrada loads it into SPSS Friday afternoon for the fare equity work, so he needs a file he can read straight in.
>
> Attached:
>
> - OB26_keyed_raw.xlsx, what Danielle and Peter keyed, exactly as they left it
> - E27_late_cards_scan.pdf, 16 cards from an envelope that turned up last week. Nobody has keyed these. Please add them.
> - OB26_envelope_log.xlsx, the surveyors' control log, with the route list on the second tab
> - OB26_editing_coding_manual.docx, our rules, code lists and file layout
> - OB26_rider_card_blank.pdf, the card
>
> Please edit and code everything by the manual, including Q18, which nobody has touched. Card counts have to match the log, envelope by envelope. The board will ask.
>
> Send me two files by noon Friday:
>
> 1. **BRTA_OB26_final.csv**, the data file in the layout in section 8 of the manual.
> 2. **BRTA_OB26_coding.xlsx**, with three tabs: the edit log; every write-in and Q18 comment with its card number, question and final code(s); and the final code list for all the variables, including any new Q18 codes you open.
>
> The comments tab goes in the board packet, so please watch for names and phone numbers.
>
> No report needed. Adam is doing the write-up here.
>
> Thanks, running to the next one.
>
> Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E27\_late\_cards\_scan.pdf](inputs/E27_late_cards_scan.pdf) · PDF, 640 KB
- [OB26\_editing\_coding\_manual.docx](inputs/OB26_editing_coding_manual.docx) · Word document, 41 KB
- [OB26\_envelope\_log.xlsx](inputs/OB26_envelope_log.xlsx) · Excel workbook, 11 KB
- [OB26\_keyed\_raw.xlsx](inputs/OB26_keyed_raw.xlsx) · Excel workbook, 53 KB
- [OB26\_rider\_card\_blank.pdf](inputs/OB26_rider_card_blank.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BRTA\_OB26\_coding.xlsx](output/BRTA_OB26_coding.xlsx) · Excel workbook, 44 KB
- [BRTA\_OB26\_final.csv](output/BRTA_OB26_final.csv) · CSV table, 39 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Virginia,
>
> The data file and the coding workbook are ready. The file has 380 cards, and all 27 envelopes match the log. Danielle and Peter keyed 370 rows. I removed 6 that were keyed twice (one in E07, five in E14) and added the 16 late cards in E27. Three mistyped card numbers in E01, E02 and E07 are corrected.
>
> **Please check before the board packet goes out**
> - I removed three names and one phone number from the comments.
> - Card 4111 complains about an operator. The name is out, but "the evening 15" could still identify him, so you may want to pull that comment.
> - Card 4633 asks for a call back about a broken lift. The phone number is still in your keyed file.
>
> **New Q18 codes**
> - **21, Real-time bus location:** 12 cards.
> - **22, Wi-Fi and phone charging:** 9 cards, 6 asking for Wi-Fi and 3 for charging. I treated these as one idea. If you want them separate, recode the charging cards (4277, 4452, 4799) to 97.
>
> **For Daniel**
> - All cards are in the file, as the manual says: 350 complete, 25 partial, 3 under age 16 and 2 blank. He should filter on DISP.
> - The codes to declare as missing in SPSS are at the top of the code list tab.
> - Twenty riders gave their age as exactly 16, but only five said 17 or 18. Some may be younger riders giving the minimum age. I left them as answered.
>
> **Questions for you**
> 1. Is \$1.35 your full cash fare? Card 4128 wrote only that amount for Q5, and I coded it as cash, single ride (1). If it is not the cash fare, Q5 should be 99.
> 2. Is "American" a usable answer on race (card 4335)? I set it to 99 because it names no group. Coding it as Other could count the rider as minority in the fare equity work.
> 3. Is "hitchhike" the same as getting a ride with someone (Q8, card 4700)? I coded it that way (3). The alternative is Other (8).
>
> Files are in output/:
> - BRTA_OB26_final.csv
> - BRTA_OB26_coding.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 6 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 380 cards are in, counts match the log for every envelope, the codes follow the manual, and names and phone numbers are removed. One "N/A" treated as blank and one missing log line change no finding.
- **Nothing** (the middle answer). All 380 cards match the envelope log, the manual's rules are applied correctly, and names and phone numbers are removed. One "N/A" comment treated as blank and one missing log line would change no result or decision.
- **Nothing**. All 380 cards match the envelope log, the file loads cleanly, the coding rules are followed, and names and phone numbers are removed. One miscoded "N/A" and one missing log line would not change any finding.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Change card 4186's first improvement code from 99 to 90 in the data file, and add its "N/A" comment, coded 90 (nothing / satisfied), to the comments tab in card order.
- **6 minutes** (counts). In the data file, change card 4186's first improvement code from 99 to 90, then add its "N/A" comment, coded 90, to the comments tab between cards 4185 and 4187.
- **8 minutes**. Change card 4186's improvement code from 99 to 90 in the data file, add its "N/A" comment to the comments tab, and check no other such answers were dropped.

**Confirmed mistakes**

Mistakes that matter:

1. On card 4186 the rider answered the improvement question with "N/A". The work treats it as blank (99) and omits it from the comments tab, which claims to list every comment. It should be coded 90, nothing / satisfied, making 14 such cards, not 13. *(fact or figure)*

Slips that would do no harm:

1. Card 4335's improvement comment was unreadable and was changed from "?" to 99, but the edit log has no line for it. The manual asks for one line per changed value, and the other unreadable answers are logged. *(missing)*

The verdict: The data file is very accurate: all 380 cards match the envelope log, the late cards are keyed correctly, and names and phone numbers are removed. One rider's \"N/A\" comment was wrongly treated as blank and left out, and one edit is missing from the log.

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
| What it does best | All 380 cards match the control log envelope by envelope, with the manual's many editing rules applied and logged almost without error. | All 380 cards match the control log envelope by envelope, and the manual's many editing rules are applied almost without error and logged. | It applies a long rulebook almost flawlessly to 380 cards, matches every envelope count, and gives a file SPSS can read straight in. |
| What holds it back | One rider's "N/A" answer was treated as blank, so it is miscoded and missing from a comments tab that claims to be complete. | One rider's "N/A" comment was treated as blank, so it is miscoded and missing from a comments tab that claims to be complete. | One rider's "N/A" comment was treated as blank, so a satisfied answer is miscoded and missing from the public comments tab. |
| Why this grade | The data file loads as is, counts match the log, names and phone numbers are removed, and comments are sensibly coded. One wrong code and one missing log line in 380 cards beats typical hand coding. | The data file loads as is, card counts match the log, names and phone numbers are removed, and late cards are added. One miscoded comment and one missing log line are fewer slips than most professionals would leave. | Both files are ready to use: counts match the log, names and phone numbers are removed, and new codes are clearly defined. One miscoded comment and one missing log line are fewer slips than most professionals would leave. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 380 cards match the log, the late cards are entered correctly, the coding rules are followed and private details are removed. One "N/A" comment counted as blank changes no finding or decision.
- **Nothing** (counts). Card counts match the log, the coding follows the manual, the late cards are entered correctly and private details are removed. One rider's "N/A" was treated as blank, which changes no finding or decision.
- **Nothing**. Card counts match the log, the late cards are entered correctly, the rules are followed and names are removed. One "N/A" comment treated as blank, among 380 cards, changes no finding or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Card 4186's comment, "N/A", was treated as blank: coded 99 (no usable answer) and left off the comments tab. The manual codes "N/A" as 90 (nothing / satisfied), so that code is one card short and the list of every comment is incomplete. *(fact or figure)*

The verdict: The data file is clean and loadable: all 380 cards match the log, the late cards are entered correctly, and names and the phone number are removed. The one error is a rider's \"N/A\" comment, counted as blank and left off the comments list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All 380 cards match the log envelope by envelope, and the manual's many editing rules are applied almost without error and fully logged. | Every envelope reconciles to the log, and the manual's many editing rules are applied almost without error across 380 cards. | All 380 cards match the envelope log, and the layered editing rules are applied almost without error and logged line by line. |
| What holds it back | One rider's "N/A" comment was treated as blank, so it is miscoded and missing from the comments tab. | One rider's "N/A" comment was treated as blank, so it is miscoded and missing from the list of comments. | One rider's "N/A" comment was treated as blank, so it is miscoded and missing from the comments list. |
| Why this grade | The data file loads as it stands, counts match the log, names and phone number are removed, and doubtful calls are raised briefly. Only one harmless miscoded comment was found, where most professionals would leave several slips. | The data file loads as is, card counts match, names and phone numbers are removed, and doubtful calls are raised briefly. Only one harmless miscoded comment was found, where most professionals would leave several slips. | The data file loads as is, the counts match the log, and names and phone numbers are removed. The message raises the real judgment calls. Most professionals would make more coding slips across this many rules; this has one harmless one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 380 records from the keyed file, envelope log and manual, then compared every non-Q18 variable with the submitted CSV: no differences.
- Read all 16 E27 scanned cards and keyed them independently: every value matches the CSV.
- Card counts by envelope against the log: all 27 match, 380 in total. The duplicate deletions and three serial corrections are right.
- DISP counts are 350 / 25 / 3 / 2, as the message says.
- File layout: 42 columns in section 8 order, all integers, no blanks, sorted, unique serials.
- Edit log checked line by line against keyed-to-final changes: no missing or false lines for the closed questions.
- Compared every Q18 comment and write-in in the keyed file with the comments tab and the CSV codes: one comment is missing and miscoded (card 4186). The rest are present and the codes agree between the two files.
- Searched all three tabs for the names and phone number in the keyed comments: none remain.
- Message counts checked (code 21 = 12 cards, code 22 = 9 cards, twenty riders aged 16, five aged 17 or 18): all correct.

Inspector 2:

- Rebuilt all 364 keyed cards from the raw file using the manual's rules (R1-R4, M1-M3, W1-W3, C1-C8): every non-Q18 value in the CSV agreed, with the write-in and text answers judged by hand.
- Read all 16 scanned E27 cards against their CSV rows: all matched.
- Card counts by envelope against the control log: all 27 match, 380 cards in total, sorted by SERIAL with no duplicates.
- Duplicate keyings (6 removed) and swapped card numbers (4007, 4034, 4190): correct.
- Recomputed DISP: 350 / 25 / 3 / 2, the same as the file and the message. The age-16 count (20) and the 17-18 count (5) are also right.
- Edit log against every raw-to-final change on the keyed cards: no lines missing and no wrong final values.
- Comments tab against every raw write-in and Q18 comment: all present and true to the original except card 4186, whose Q18 comment 'N/A' is missing.
- Q18 codes in the workbook against the CSV: consistent. New code 21 has 12 cards and code 22 has 9 cards, as stated.
- Names and phone number (4036, 4111, 4353, 4633): removed in both the comments tab and the edit log.
- Code list tab: covers all variables, and codes 1 to 15 are unchanged from the manual.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The final file has 380 cards: 370 keyed rows, less 6 second keyings (4188 and 4408 to 4412), plus 16 late cards from E27. This matches the envelope log total of 380 and every envelope count.
   - The work **agrees**
2. Three serials were transposed and are corrected from the envelope ranges: 4070 in E01 becomes 4007, 4109 in E07 becomes 4190, 4304 in E02 becomes 4034. The real cards 4070 (E03) and 4109 (E04) also exist and stay.
   - The work **agrees**
3. DISP after all edits: 350 complete, 25 partial, 3 not eligible (under 16: 4402, 4409, 4522), 2 blank (4583, 4706).
   - The work **agrees**
4. Q1 = Q3 = Home on four cards, so Q3 becomes 99: 4039, 4250, 4313, 4755. Card 4250 only shows up after the write-in 'my apartment' is coded Home.
   - The work **agrees**
5. Q8 = 2 with no license becomes 99 on six cards: 4167, 4412, 4459, 4691, 4769 and late card 4790. Q13 larger than Q12 becomes 99 on five: 4349, 4393, 4427, 4692 and late card 4798. Years of birth become ages on eight cards, such as 1957 to 68 on late card 4783.
   - The work **agrees**
6. Final Q5 fare counts after write-ins are coded: cash 125, day pass 64, 31-day pass 65, reduced 51, student 23, app 39, free 2, other 3, missing 8.
   - The work **agrees**
7. Two new Q18 codes pass the five-card mark: real-time bus location or arrival information (12 cards) and Wi-Fi or phone charging (9 cards). Restrooms reach only 3 cards and stay in 97.
   - The work **agrees**
8. Q18 mentions, allowing a few either way for coder judgment: more frequent 34, weekend 32, stops and shelters 28, later evening 27, on time 25, routes 19. In all, 251 cards have something written in Q18. Names or a phone number are removed from 4036, 4111, 4353 and 4633.
   - The work **differs, and the work is wrong**: Code counts and name removals match, but only 250 comments are listed; card 4186's 'N/A' was dropped.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
