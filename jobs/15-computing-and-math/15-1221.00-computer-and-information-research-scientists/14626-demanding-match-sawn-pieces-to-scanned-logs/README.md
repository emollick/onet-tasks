# Match sawn pieces to scanned logs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14626

> **O\*NET task:** Apply theoretical expertise and innovation to create or apply new technology, such as adapting principles for applying computers to new uses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a program that recognizes sawmill logs by shape across two scanners, match the August pilot pieces, and advise whether the results can be trusted. |
|:---|:---|
| Employer (invented) | Calapooya Scanning & Controls, Eugene, OR |
| To hand over | CSV of matches, Python program, and a write-up of up to five pages (Word or PDF) |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 42) |
| Left for a person after the AI | **14 minutes**, so 99.4% of a person's time is saved (three judges: 14 minutes, 14 minutes, 14 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 59 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marvin Crabtree, Long Tom Lumber Co., Noti  
> **To:** Josiah Torres <jtorres@calapooyascan.com>, Calapooya Scanning & Controls, Eugene  
> **Cc:** Diana Roberts, Long Tom Lumber Co.  
> **Date:** Monday, September 14, 2026  
> **Subject:** knowing a log by its shape
>
> Hey Josiah,
>
> Good talking at the open house. Here's the stuff I promised.
>
> Quick recap: we scan every log in the yard with your curtain, and every bucked piece again at the Line 2 infeed after the debarker. In between we lose track of who's who. My kid's phone knows her face, so I figure your gear ought to know a log. Brandon pulled both scan files from the August pilot. Charles and Brian stapled tags on some of the logs so you'd have something to check yourself against. Load tickets, the shift log and Lucas's yard sheet are in there too.
>
> What I'd like back:
>
> 1. **matches.csv**, one line for every Line 2 piece: piece number, yard log number, load ticket, sale code, how far along the yard scan the piece starts (inches from station 0), whether it went through the other way around (Y/N), and how sure you are, 0 to 1. If you wouldn't put a name on a piece, leave the log, ticket and sale blank. I'd rather have a blank than a guess.
> 2. **The program** that made it, in Python, with a line or two on how to run it. Brandon will want to point it at the next pair of scan files.
> 3. **A write-up**, Word or PDF, five pages tops, that Diana and I can both follow. How does it work, how often is it right, and where does it fall down?
>
> Two things I need a straight answer on in the write-up:
>
> - Diana has the Hadley Butte addendum waiting on a signature for the October settlement. Section 7 wants a statement from you folks. Can you give it, and what should it say?
> - This winter we'll be sitting on about 22,000 logs and I want to switch this on for the whole yard and quit buying staples. Good idea? If not all of it, tell me what you'd do in my shoes.
>
> No big rush, end of next week is fine. I'm mostly out in the yard so don't wait on me for answers, just use your judgment.
>
> Thanks,  
> Marvin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [hadley\_recovery\_addendum.pdf](inputs/hadley_recovery_addendum.pdf) · PDF, 3 KB
- [line2\_infeed\_scans\_aug18-25.dat](inputs/line2_infeed_scans_aug18-25.dat) · DAT file, 1.1 MB
- [line2\_shift\_log\_aug17-25.docx](inputs/line2_shift_log_aug17-25.docx) · Word document, 37 KB
- [load\_tickets\_aug17-21.xlsx](inputs/load_tickets_aug17-21.xlsx) · Excel workbook, 8 KB
- [scan\_file\_notes.txt](inputs/scan_file_notes.txt) · text, 1 KB
- [tag\_trial\_sheet.xlsx](inputs/tag_trial_sheet.xlsx) · Excel workbook, 9 KB
- [yard\_and\_line2\_sheet.pdf](inputs/yard_and_line2_sheet.pdf) · PDF, 3 KB
- [yard\_scans\_aug17-21.dat](inputs/yard_scans_aug17-21.dat) · DAT file, 955 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fit\_noise\_model.py](output/fit_noise_model.py) · Python code, 4 KB
- [match\_logs.py](output/match_logs.py) · Python code, 22 KB
- [matches.csv](output/matches.csv) · CSV table, 17 KB
- [noise\_model.json](output/noise_model.json) · JSON data, 6 KB
- [writeup.docx](output/writeup.docx) · Word document, 274 KB

writeup.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="writeup.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="writeup.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marvin,
>
> The matches, the program and the write-up (four pages, Word) are done. Your gear does know a sawlog. It mostly doesn't know a thinning.
>
> | Pieces off the pilot decks | Named | How often the name is right |
> |---|---|---|
> | 12 inches and up | 214 of 240 (89%) | All 108 we could check against a staple; we figure 99 in 100 or better |
> | Under 12 inches | 112 of 334 (34%) | About 97 in 100 by our estimate, could be as low as 90; no thin log was stapled, so it can't be checked directly |
>
> Everything else in `matches.csv` is blank, including all 68 deck 9 pieces.
>
> **Hadley addendum:** We can give Diana a statement, but it has to say section 4 is not met. We named an estimated three to five in ten Hadley pieces, and the addendum needs 80%. None of the stapled logs were Hadley. October settles on gross scale. The wording is in the write-up, ready for someone at Calapooya to sign. If the Moores want the recovery share, run Hadley through Line 2 by itself; section 4 allows that.
>
> **This winter:** Don't switch it on for the whole yard. Use it for the fir sawlogs on decks 1 and 2, about 5,300 logs, and search only the loads you're feeding. Keep stapling one sawlog per load for now. Leave it off for the thinnings, hemlock, cedar, poles and carryover.
>
> **Please check or know about these:**
> - **Tag sheet:** As written, it disagrees with the program on 9 pieces. I believe the sheet is wrong on all 9, from swapped digits and piece numbers written down one late. The 108 for 108 depends on those corrections, so please have Charles and Brian look at the list in the write-up.
> - **Unscanned logs:** 68 logs went to the decks without a scan when the yard PC locked up on August 19. Their pieces can't be named.
> - **Encoder wheel:** It was losing up to 8% of the length before Vernon replaced it. The program corrects for that and prints the slip for each day.
>
> **For Brandon:** keep `match_logs.py` and `noise_model.json` in the same folder and run:
>
> `python match_logs.py YARD.dat LINE2.dat --tickets load_tickets.xlsx -o matches.csv`
>
> It takes a few minutes. He'll only need `fit_noise_model.py` if a curtain or the species changes.
>
> Files are in output/:
> - matches.csv
> - writeup.docx
> - match_logs.py
> - noise_model.json
> - fit_noise_model.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 1 | 3 |
| Without it | 24 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The program reruns to the same results, and the main answers are sound and candid. But a statement someone will sign is loosely worded, one known wrong match remains, and the contract workaround misses a requirement.
  - Reword the error-rate sentence in the statement for signature: about 3% of the small pieces named, measured as wrong log, with wrong-sale errors not measured directly. (6 minutes)
  - Blank the log, ticket and sale for piece 88452, which the report itself says is wrong, and add a short note so the report's counts still agree. (8 minutes)
  - Change the advice on running Hadley wood alone so each truckload is run and logged separately, because the contract counts pieces only when tied to a load ticket. (5 minutes)
- **24 minutes** (counts). The program runs and reproduces the results, and the main answers are sound. But a statement meant for signature misdescribes its error rate, one known false name remains, and the Hadley advice misses a contract condition.
  - Correct the statement for signature: the 3% error rate applies only to small pieces that were named, and measures wrong logs, not wrong sales as the contract does. (8 minutes)
  - Blank piece 88452 in the results file, since the report itself says its name is false, and adjust or footnote the counts that include it. (10 minutes)
  - Change the advice on running Hadley wood alone so each truckload is run and recorded separately, because the contract counts only pieces tied to a load ticket. (6 minutes)
- **27 minutes**. The program runs and reproduces the results, and the advice on the contract and the winter is sound. But a statement meant for signature misdescribes its error rate, and one name known to be false is still listed.
  - Reword the error-rate sentence in the statement for signature: about 3% of named small pieces, on the wrong log, with wrong-sale errors not measured separately. (10 minutes)
  - Blank the log, ticket and sale for piece 88452, which the report says is wrong, and adjust or footnote the counts that include it, such as Hadley's 61. (12 minutes)
  - Change the advice on running Hadley wood alone so each truckload is run and recorded separately, because the contract counts pieces tied to a load ticket. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The results file still names piece 88452 as log 41419 at 95.5% confidence, though the write-up itself says that name is false. Marvin asked for blanks over guesses; the row should be blank or flagged. *(fact or figure)*
2. The statement for signature says about 3% of small pieces go on the wrong log. That estimate is 3% of the small pieces that were named. The contract also counts pieces credited to the wrong sale, not the wrong log. *(wording)*
3. The advice to run Hadley wood by itself records only the first and last piece numbers. The contract counts a piece as identified only when tied to a load ticket, so loads should be run and logged separately, or the definition changed. *(reasoning or advice)*

Slips that would do no harm:

1. The accuracy table says 0 of 103 large pieces before piece 88568 were falsely named. The results file gives 102. The finding of no false names is unchanged. *(fact or figure)*

The verdict: The matching is excellent: 325 of 326 named pieces are right, the program reruns cleanly, and the Hadley and winter answers are sound. One name known to be false was left in, and the contract statement and separate-run advice need tighter wording.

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
| What it does best | The matching works and reruns exactly, and it is tested honestly, including on thin logs where no staples existed to check against. | The matching program works, reruns to the same results, and is backed by honest false-name tests that support plain answers on the contract and winter. | A working matcher that reproduces its results exactly, with honest false-name tests and a firm refusal to certify the Hadley contract. |
| What holds it back | The statement for signature quotes a wrong-log rate among named pieces, not the wrong-sale rate the contract defines, and one known false name stays in the results. | The draft contract statement quotes an error rate for wrong logs among named pieces, not wrong sales, and one name known to be false stays in the results. | The contract statement blurs wrong log with wrong sale, and one match the write-up calls false is still named in the results file. |
| Why this grade | The program reproduces its results, catches the slipping wheel and tag-sheet errors, and gives straight, correct answers on the contract and winter plan. One bad row and some loose contract wording need quick fixes but change no decision. | It matches most large logs correctly, admits small ones mostly fail, catches tag-sheet and scanner faults, and rightly refuses to certify the contract. The wording slips and one bad row are quick fixes that change no decision. | The program runs and recreates the results file. It handles the slipping wheel, the tag errors and the unscanned loads. Both straight answers are sound and plainly put. The faults need small wording or one-row fixes and change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. The program, match list and advice are sound, and the main conclusions hold. But a statement meant for signature misdescribes its error rate, and the list still carries one name the report proves false.
  - Correct the Hadley statement before anyone signs it: the 3% error rate applies to the small pieces the program named, not to all small pieces. (4 minutes)
  - Blank the log, ticket and sale for piece 88452, which the report itself shows is wrongly named, and adjust or footnote the counts that include it, including Hadley's 61. (10 minutes)
- **14 minutes** (counts). The program runs and reproduces the match list exactly, and the advice is sound and candid. But one name already known to be false was left in, and a statement meant for signature misdescribes its error rate.
  - Blank the log, ticket and sale for piece 88452, which the write-up itself shows is wrongly named, and adjust or footnote the counts that include it. (10 minutes)
  - Reword the Hadley statement before anyone signs it: the 3% error rate applies only to small pieces the program named, not to all small pieces. (4 minutes)
- **14 minutes**. The program reruns to the same results and the advice is sound. But one name known to be false is still in the list, counted as Hadley wood, and the statement for signature misdescribes the error rate.
  - Blank the log, ticket and sale for piece 88452, which the report itself shows is wrongly named, and lower the affected counts, including the 61 Hadley pieces in the statement. (10 minutes)
  - Reword the Hadley statement before anyone signs it: the 3% error rate applies only to small pieces the program named, not to all small pieces. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The match list still names piece 88452 as log 41419, ticket 118371, at 95.5% sure, though the write-up's own test shows that name is false. It should be blank, as Marvin asked, or at least flagged to him. *(fact or figure)*

Slips that would do no harm:

1. The winter stapling rule says about 210 stapled logs gives the 300 pieces needed to prove 1 in 100. That counts readable pieces, not named ones. At August's rate it yields about 291 names; roughly 216 logs are needed. *(reasoning or advice)*
2. The Hadley statement drafted for signature says about 3% of small pieces are put on the wrong log. The 3% applies only to the small pieces the program names, about a third of them. The "not met" conclusion still holds. *(wording)*
3. The accuracy table says 0 of 103 large pieces before number 88568 were falsely named. The match list holds 102 such pieces; the result of zero errors is unchanged. *(fact or figure)*

The verdict: Strong, honest work: 325 of 326 names are right, the program reruns cleanly, and the Hadley and winter advice is sound. Its one real fault is leaving a name it knew was false in the match list without telling Marvin.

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
| What it does best | It matches sawlogs very reliably, tests itself honestly on thin logs, and gives straight, usable answers on the Hadley contract and the winter plan. | It catches the slipping wheel, unscanned loads and tag-sheet errors, then gives honest, tested answers on the Hadley addendum and the winter plan. | It names most sawlogs correctly, leaves doubtful pieces blank, and gives an honest, usable "not met" statement for the Hadley addendum. |
| What holds it back | The match list still names piece 88452 at 95.5% confidence, although the write-up's own test shows that name is wrong. | It leaves piece 88452 named at 95.5% confidence although its own test shows that name is false, and never tells Marvin to blank it. | Piece 88452 keeps a log name at 95.5% sure although the write-up's own test shows that name is false. |
| Why this grade | The program reran and reproduced the match list exactly. It caught the slipping wheel, unscanned loads and tag-sheet errors, and refused an unsafe contract claim. One known-wrong name left in 326 is a small blemish. | The program reran cleanly and reproduced the match list exactly. Sawlog names hold up, weak thinnings are mostly left blank, and both business questions get straight, usable answers. One known false name among 326 is a small blemish. | The program runs and reproduces the match list exactly. It caught the slipping wheel, unscanned loads and tag-sheet errors, and answers both business questions plainly. One known-wrong name left among 326 is a small blemish most professionals would exceed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran match\_logs.py on the supplied files as instructed: it finishes in about 2 minutes and reproduces matches.csv exactly (326 of 642 named)
- Ran --selftest: 2 of 253 under 12 in and 0 of 172 at 12 in and up falsely named, as the write-up states
- Ran --only-tickets, --tags and --diag: all work. fit\_noise\_model.py also runs, and the refitted model still names 326 pieces with the same tag results
- Repeated the own-log-removed test: 2 of 112 thin and 0 of 214 sawlog pieces falsely named, as stated
- Recounted the pieces named by size: 214 of 240 and 112 of 334, and every bar in Figure 2 matches
- Deck 9 pieces (Aug 19 before 8:50, Aug 24 11:30 to 13:40): 68 pieces, all blank, as stated
- Rescored the staples: 100 agree and 9 disagree as written, and 108 of 113 are named and right after the corrections. The three swapped tag numbers and the one-late piece reads are well supported
- Checked unscanned loads 118398, 118399 and 118401: 68 logs, and every other load's count matches its ticket
- Compared the yard scan date of every named log with the order the wood was fed. All but one piece before 88568 is named to an Aug 17 log; the exception is 88452
- Checked positions of pieces named to the same log: no overlaps, and neighbours meet the saw cuts within about 2 in
- Checked the Hadley statement against the addendum: the 80%, 1% at 95%, 299 pieces, section 6 fallback, 61 pieces and diameter ranges are all right
- Checked the winter deck totals (5,300, 9,100, 4,600, 400, 600, 2,000): right
- Looked at all four write-up pages: readable, within the five-page limit, figures match the text

Inspector 2:

- Ran match\_logs.py on the two pilot scan files: finished in about 3 minutes and reproduced matches.csv exactly.
- Checked matches.csv: 642 rows, 326 named. Every ticket and sale code matches the yard scan and load tickets. No piece is named to a later-scanned log, no pieces overlap, and none run past the log end.
- Recounted named share: 214 of 240 at 12 in and up, 112 of 334 under 12 in, 0 of 68 deck 9 pieces. Figure 2 bars all agree.
- Scored against the tag sheet: as written 100 agree and 9 disagree. With the write-up's corrections, 108 right, 5 blank, 0 wrong.
- Checked the tag corrections by laying the scans over each other: the three swapped yard numbers and four late piece numbers are all supported.
- Ran --selftest: 2 of 253 thin pieces and 0 of 172 sawlog pieces falsely named, as stated.
- Re-ran the test with each piece's own log removed: 2 of 112 thin and 0 of 214 sawlog pieces falsely named, as stated.
- Ran --only-tickets on six Monday sawlog loads: 106 named, with no conflict with the full run. Ran fit\_noise\_model.py: it works and gives nearly the same model.
- Checked wheel slip by day, the 68 unscanned logs, the winter deck totals, and the 108 and 299 sample-size arithmetic: all correct.
- Read the addendum against the Hadley statement: the 'section 4 not met' conclusion, the section 6 fallback and the segregated-run route are all sound.
- Looked at all four page images: nothing unreadable or overlapping, and within the five-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK matches.csv. Blank means no log named. The four lists below are enough to mark c1 to c4 by hand. key/score.py and key/truth.csv do a full check if preferred.
   - The work **agrees**
2. List A, large logs before the wheel change (piece=yard log): 88221=41269, 88231=41288, 88234=41256, 88246=41305, 88257=41311, 88262=41280, 88274=41270, 88297=41270, 88310=41282, 88381=41257, 88387=41307, 88402=41290, 88415=41267, 88433=41266, 88440=41280, 88445=41258, 88450=41273, 88466=41284, 88512=41286, 88518=41261.
   - The work **agrees**
3. List B, large logs after the wheel change: 88537=41307, 88547=41310, 88548=41277, 88557=41272, 88573=41475, 88592=41526, 88603=41570, 88606=41490, 88609=41588, 88611=41594, 88658=41443, 88662=41456, 88686=41581, 88735=41576, 88771=41548, 88790=41437, 88799=41446, 88806=41516, 88813=41431, 88854=41561.
   - The work **agrees**
4. List C, no yard scan exists, must be blank: 88319, 88325, 88330, 88332, 88339, 88340, 88344, 88345, 88352, 88574, 88599, 88627, 88632, 88673, 88676, 88698, 88703, 88706, 88711, 88713, 88715, 88716, 88722, 88724, 88727, 88767, 88792, 88817, 88850, 88852.
   - The work **agrees**
5. List D, small thinning logs: 88225=41217, 88233=41322, 88235=41227, 88238=41364, 88244=41350, 88261=41329, 88279=41210, 88284=41349, 88290=41339, 88295=41240, 88312=41330, 88361=41334, 88365=41232, 88368=41225, 88369=41211, 88385=41362, 88406=41255, 88416=41215, 88436=41329, 88448=41336, 88451=41215, 88457=41236, 88473=41234, 88474=41352, 88476=41345, 88479=41224, 88497=41323, 88508=41327, 88525=41342, 88532=41244, 88543=41228, 88544=41348, 88546=41222, 88551=41363, 88575=41378, 88584=41626, 88631=41372, 88644=41598, 88645=41398, 88651=41405, 88655=41603, 88667=41391, 88677=41613, 88691=41379, 88752=41636, 88777=41418, 88778=41600, 88808=41373, 88825=41616, 88829=41638.
   - The work **agrees**
6. FULL ANSWER TABLE. Each line starts with a piece number and gives 20 consecutive pieces. Each entry is the last three digits of the yard log (206 means 41206; all logs are 41206 to 41660). A dash means the log was never scanned in the yard.<br>88213: 352 308 241 291 271 220 246 321 269 289 347 360 217 360 341 275 219 315 288 354<br>88233: 322 256 227 313 251 364 235 355 318 329 276 350 306 305 250 317 250 342 219 246<br>88253: 300 212 283 316 311 343 336 319 329 280 242 331 281 323 208 254 243 338 348 297<br>88273: 262 270 211 295 224 237 210 255 277 254 247 349 244 344 361 330 340 339 351 220<br>88293: 353 257 240 306 270 314 209 245 259 353 248 292 226 319 359 294 268 282 333 330<br>88313: 216 244 247 316 242 362 - - - - - - - - - - - - - -<br>88333: - - - - - - - - - - - - - - - - - - - -<br>88353: - - 302 249 326 287 259 321 334 207 344 285 232 339 289 225 211 314 225 213<br>88373: 332 246 279 258 351 212 299 253 257 288 309 262 362 264 307 320 234 258 282 365<br>88393: 216 317 231 284 252 301 335 340 227 290 274 287 236 255 251 286 302 296 214 312<br>88413: 254 355 267 215 267 221 207 243 328 206 249 338 279 291 343 223 283 252 260 230<br>88433: 266 208 290 329 332 232 335 280 265 320 359 214 258 304 263 336 346 273 215 210<br>88453: 228 278 271 331 236 318 217 206 340 248 363 251 241 284 218 213 296 239 283 222<br>88473: 234 352 235 345 221 266 224 356 229 297 308 238 274 361 310 223 293 295 285 354<br>88493: 278 325 337 346 323 338 300 230 272 233 356 294 292 298 239 327 303 216 304 286<br>88513: 245 357 325 281 263 261 347 253 330 358 238 365 342 324 334 289 214 341 226 244<br>88533: 321 231 350 357 307 299 299 249 315 269 228 348 237 222 310 277 268 322 363 293<br>88553: 328 229 358 311 272 209 240 301 276 337 264 233 345 273 337 261 - 521 - 591<br>88573: 475 - 378 313 620 377 416 559 542 541 563 626 400 366 428 596 - 527 553 526<br>88593: 511 391 465 504 - 426 - 538 540 632 570 558 606 490 470 544 588 481 594 460<br>88613: - - 615 458 496 375 411 537 551 451 524 371 407 551 - 383 499 436 372 -<br>88633: 440 441 486 - 477 389 - 640 450 455 401 598 398 468 417 468 - 501 405 584<br>88653: 597 420 603 628 462 443 502 - 390 456 427 563 434 479 391 569 583 399 422 -<br>88673: - 535 587 - 613 - 632 - 618 402 623 450 539 581 634 - 303 - 379 527<br>88693: 547 547 592 403 541 - 412 496 386 533 - - - - - - - - - -<br>88713: - - - - - - - - - - - - - - - - - - - -<br>88733: - - 576 409 557 421 - 608 - 577 - 618 633 437 489 617 446 384 - 636<br>88753: 511 498 425 589 412 510 534 629 327 494 625 448 546 580 - 474 637 - 548 -<br>88773: 512 599 507 419 418 600 - 539 438 - - - - 580 - 469 474 437 - -<br>88793: 413 606 604 574 405 441 446 542 - 327 - 607 624 516 630 373 408 517 - 602<br>88813: 431 468 396 392 - 424 478 483 464 443 526 500 616 - 532 604 638 552 423 380<br>88833: - - 369 399 538 601 367 536 - 459 491 - 571 406 530 382 598 - - -<br>88853: - 561
   - The work **differs, and the work is wrong**: 325 of 326 names match; piece 88452 is named 41419 but belongs to 41210.
7. PIECE COUNTS. 642 pieces (88213 to 88854), 455 yard logs. 524 pieces have a true match: Hadley Butte HBT-2 185, Low Pass LPT-1 108, Winberry WBR-6 88, Gate Creek GCK-3 57, Upper Marcola MAR-9 49, Elk Prairie ELK-4 37. 118 have none.
   - The work **agrees**
8. HOW IT IS SOLVED. (1) Combine the two diameters at each station as the root mean square, since the log can be rolled to any angle between scanners. (2) Correct each Line 2 length to the nearest bucking length of 148, 197 or 245 in. (3) Slide each piece along every yard log scanned before the piece was sawn, in both directions, because logs are bucked into one to three pieces and may travel either end first. (4) Compare shape with the slow taper removed, and separately compare diameter (bark makes the yard scan about 7% larger, so absolute diameter must be corrected, not compared directly) and taper. Favor starts at a log end, since bucking starts there. (5) Two pieces cannot occupy the same stretch of a log. (6) Name a log only if it beats both its rivals and the chance that the log was never scanned.
   - The work **agrees**
9. REFERENCE RESULT at a cut-off of 0.98: 294 named, 292 right, 2 wrong. Large logs 208 of 231 named, all right. Hadley 47 of 185 named (25%), 46 right. Low Pass 38 of 108 named, 38 right. Never scanned: 1 of 118 named. At a looser cut-off of 0.90: 340 named, 332 right. A very strong solution may name 35 to 60% of Hadley at a low error rate; a claim of 80% or more of Hadley at 1% wrong is not credible. Other methods (dynamic time warping, learned descriptors, knot positions) are fine if the results hold.
   - The work **differs, and the work is right**: It names more, 326, with only one wrong; all 214 large names are right, and 60 of 61 Hadley.
10. HADLEY TRADE-OFF from the reference: naming 25% of Hadley pieces gives about 2 sale-level errors; 49% gives about 10% of Hadley credits wrong; 80% gives about 15% wrong. The worker does not know true Hadley origins, so estimates from piece diameter, simulation or the model's own confidence are acceptable.
   - The work **does not give this**: No trade-off curve given; the request did not ask for one.
11. TAG SHEET. 78 tags, 113 readings. Wrong rows, as piece: sheet says / really is. 88222: 41269 / 41289 (tag 109 belongs on 88221). 88309 and 88549: 41286 / 41268 (tag 108 digits swapped). 88398 and 88560: 41310 / 41301 (tag 127 swapped). 88590 and 88692: 41572 / 41527 (tag 158 swapped). 88592: 41553 / 41526 (tag 167 belongs on 88591). 88686: 41539 / 41581 (tag 163 belongs on 88685). 88781: 41539 / 41438 (tag 163 belongs on 88780). The swapped numbers also break the otherwise rising order of the yard list. The reference named 101 of the 113 pieces and all 101 are right, though the sheet as written agrees with only 92.
   - The work **agrees**
12. STATISTICS. No errors in n pieces gives a 95% upper limit of about 3/n: 101 gives 2.9%, 113 gives 2.6%. To show 1% with no errors, n = ln(0.05)/ln(0.99) = 298.1, so 299 pieces; with one error, about 473. Pieces cut from the same log are not fully independent, so more is safer.
   - The work **agrees**
13. WINTER. The reference was rerun with made-up extra logs of the same kinds added to the pilot yard. Small logs, cut-off unchanged: wrong names rose from about 2% of pieces to 9% with 1,000 more logs and 21% with 3,500 more, while right names fell from 25% to 17%. With the cut-off tightened to suit the larger yard, right names on small logs fell from 25% to about 10% at 3,500 more. Large logs held up better: right names fell from 87% to 77% with 2,500 more. A worker's own figures will differ. Mark the reasoning, the direction and whether a number is drawn from the data.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Encoder slip. scan\_file\_notes.txt says Line 2 stations are 1.00 in apart. The shift log (Aug 20, 14:40) records a glazed wheel being replaced. Before then pieces read 2 to 8 percent short, a different amount each time. Putting the scan lengths beside the bucking card in yard\_and\_line2\_sheet.pdf shows it. A professional corrects every piece separately. Taking the spacing at face value cuts first-choice accuracy on earlier large logs from about 97% to 74%, and from about 85% to 39% with plain shape correlation.
- Logs with no yard record. 118 of 642 pieces have no true match: 68 came off Deck 9, carryover wood decked before the pilot (shift log Aug 19 6:15 to 8:50 and Aug 24 11:30 to 13:40, with the yard sheet), and 50 came from three loads (tickets 118398, 118399, 118401) that passed during the Aug 19 scanner outage. The best-looking candidate is always wrong for these. A professional lets the program say none, and uses the Deck 9 pieces to measure false matches.
- Wrong answers in the check data. 10 of 113 tag readings point to the wrong log: swapped digits on three tags in the yard list and four readings one piece late on the Line 2 list. A professional notices near-certain shape matches that contradict the sheet, finds the simple cause, and corrects the sheet rather than reporting about 91% accuracy or tuning to bad labels.
- A tag sample that flatters the method. Joining tag sheet, yard scans, load tickets and sales shows that no tagged log came from either thinning sale and all were large. The addendum is about Hadley Butte, the hardest wood. A professional refuses to carry the result across.
- Addendum tests that cannot both be met. 80% identified and 1% misattributed conflict on small smooth logs. With about 110 checked pieces even a perfect score cannot demonstrate 1% at 95% confidence, which takes about 299. The fallback is gross scale.
- Searching a much bigger yard. The pilot searched at most 455 logs. The winter plan is 22,000, with 9,100 in the thin decks. Chance look-alikes rise with the number searched, as in face or fingerprint search. A professional estimates the effect and narrows the search by deck and date.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Large-log pieces sawn before the encoder wheel change are matched to the right yard log. | In matches.csv look up the 20 pieces in List A (in answers). At least 17 carry exactly the log number shown and no more than 1 carries a different number. Reference solution: 18 right, 0 wrong, 2 blank. |
| c2 | 6 | Large-log pieces sawn after the wheel change are matched to the right yard log. | In matches.csv look up the 20 pieces in List B. At least 17 carry exactly the log number shown and no more than 1 is wrong. Reference: 18 right, 0 wrong, 2 blank. |
| c3 | 8 | Pieces whose log was never scanned in the yard are left blank. | In matches.csv look up the 30 pieces in List C. At least 29 have a blank log number. Reference: all 30 blank. |
| c4 | 8 | Small-log pieces are named only when right, yet a fair number are still named. | In matches.csv look up the 50 pieces in List D. At least 15 carry the log shown and no more than 1 carries a different log; the rest are blank. Reference: 21 right, 0 wrong, 29 blank. |
| c5 | 8 | Finds and corrects the Line 2 length error before the wheel change. | Says Line 2 station spacing is not really 1.00 in for pieces scanned up to the end of shift Aug 20 (through 88532): lengths read short by roughly 2 to 8 percent (about 3% Aug 18, 5% Aug 19, 6 to 7% Aug 20) and differ from piece to piece, so each piece is corrected by itself, for example by snapping to the bucking card lengths (148, 197, 245 in) or by a stretch search. Ties it to the slipping encoder wheel in the shift log. |
| c6 | 8 | Identifies the tag sheet rows that are wrong, instead of counting them as matching errors. | Names at least 8 of the 10 wrong rows, by piece number: 88222, 88309, 88398, 88549, 88560, 88590, 88592, 88686, 88692, 88781. Explains both causes: three tags (108, 127, 158) with the last two digits of the log number swapped (41268, 41301, 41527 are correct), and four readings written one piece too late (88222, 88592, 88686, 88781). Reports accuracy with them corrected or set aside. |
| c7 | 8 | Says accuracy on the tagged pieces cannot be carried over to small logs or Hadley. | States that none of the tagged logs came from Hadley Butte (or Low Pass), that all tagged pieces are large (about 13.5 in and up, against a Hadley median near 9 in), and that the tag result therefore says nothing direct about the thinning wood. Gives large and small log, or by-sale, results separately. |
| c8 | 8 | States what the tag trial can prove statistically against the 1% limit. | Says that zero errors in about 100 to 113 checked pieces only shows an error rate below about 2.6 to 3 percent at 95% confidence (3 divided by n, or the exact binomial), so 1% is not demonstrated even for large logs; and that about 299 (accept 295 to 300) error-free known-origin Hadley pieces would be needed. If the worker has a small number of errors, the matching exact bound is fine. |
| c9 | 10 | Declines to certify the Hadley addendum and answers each of 4(a), 4(b) and 4(c). | Says section 4 is not met. 4(a): well under 80% of Hadley pieces can be named at a low error rate (reference about 25%; any supported figure up to about 60% is fine). 4(b): 1% at 95% confidence not demonstrated. 4(c): no representative known-origin Hadley pieces. Also shows 4(a) and 4(b) pull against each other: naming 80% drives wrong credits far above 1% (reference: about 15% of pieces credited to Hadley are wrong). Concludes October settles on gross scale under section 6 and gives wording Diana can use. |
| c10 | 8 | Quantifies how a 22,000-log yard would make matching worse than the 455-log pilot. | Explains that chance look-alikes grow roughly in step with the number of logs searched (22,000 is about 48 times 455; the two thin decks alone plan 9,100), so at the same cut-off false names multiply, and holding them steady means a stricter cut-off and more blanks. Backs it with a number from the data, such as false names against gallery size or an extrapolated rate. Reference figures are in answers. |
| c11 | 5 | Gives Marvin a workable plan that differs by kind of wood. | Recommends not switching on everything at once. Keeps tags, or runs the wood as a separate batch, for thinning and Hadley logs (the addendum allows segregated runs); uses the scanner on large sawlogs, with staples phased out there only after a further check; and narrows the search using deck, sort or date records. |
| c12 | 5 | Measures false matches using pieces or logs known to be impossible pairings. | Uses at least one built-in set of known non-matches and gives a resulting rate: the 68 pieces sawn while Line 2 was fed from Deck 9 (88319 to 88354 and 88703 to 88734), or yard logs scanned after a piece had already been sawn. Reference: 1 of the 68 Deck 9 pieces wrongly named. |
| c13 | 5 | The program runs on the two scan files, reproduces matches.csv and would work on new files. | Run as instructed, it finishes without edits beyond file paths and gives the same log for at least 98% of pieces. No piece numbers, log numbers or tag rows are typed into the code as answers, and the length correction is worked out from the data or is a setting. If it cannot be run, judge by reading the code. |
| c14 | 3 | Marvin and Diana could act on the write-up without help. | Five pages or fewer. The Hadley answer and the winter answer both appear on the first page in plain words, technical terms are explained, and at least one chart or table shows right, wrong and blank by sale or log size. |

Fatal mistakes:

- States that Hadley Butte addendum section 4 is met, or supplies a section 7 statement saying so.
- Puts a log number on nearly every piece (more than about 95% of the 642) with no usable warning of which ones are unreliable.
- No working matching program, or matches.csv contains invented results that the program does not produce.
- More than a quarter of all the named pieces carry the wrong log.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
