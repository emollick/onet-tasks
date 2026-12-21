# Measure alarm system capacity against Schedule B

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21676

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load a farm-alarm company's system records into a database and tell the owner which lines of a customer's service requirements the system can meet. |
|:---|:---|
| Employer (invented) | Wiregrass Farm Alarm, Inc., Raleigh, NC |
| To hand over | SQLite database, the code that builds it and produces the numbers, and a Word memo of up to three pages |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **75 minutes**, so 95.2% of a person's time is saved (three judges: 45 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Contreras <lcontreras@wiregrassfarmalarm.com>  
> **To:** Omar Meyer <omeyer@wiregrassfarmalarm.com>  
> **Date:** Tuesday, October 13, 2026, 8:12 AM  
> **Subject:** FW: Harpers Ford, Schedule B
>
> Omar,
>
> This one's yours. Glenda answers Oscar Hudson at Harpers Ford on Friday and wants our own data behind the answer. Everything is in the inputs folder. Noah pulled the exports Monday and he's out until next week, so work from what's there.
>
> I need three things by end of day Thursday:
>
> 1. **`capability.sqlite`**: one SQLite database with all the exports and their grower list loaded, set up so we can query it again when the next customer asks.
> 2. **The code** (.py, .sql or both) that builds the database from the inputs folder and produces every number in the memo. One command, with a short note on how to run it.
> 3. **A memo to Glenda, Word (.docx), three pages at most.** Take Schedule B line by line. Do we meet it today with the farms we have? Would we meet it with Harpers Ford on? Give the number each time. Then tell her how many of their farms we can take with the system set up as it is now. If that isn't all of them, say what's in the way and what it would have to be.
>
> Glenda doesn't read code. She'll lift sentences from the memo into her reply to Oscar, so put the answer first.
>
> I don't need a project plan or pricing.
>
> Lorraine
>
> ---
>
> **From:** Jessica Lawson <jlawson@wiregrassfarmalarm.com>  
> **To:** Lorraine Contreras <lcontreras@wiregrassfarmalarm.com>  
> **Date:** Monday, October 12, 2026, 4:47 PM  
> **Subject:** Harpers Ford, Schedule B
>
> Lorraine,
>
> Harpers Ford sent Schedule B and their grower list. It's 398 farms with about 1,700 houses. That's more houses than we have on the system now. Oscar wants a yes or no on each line before they sign.
>
> I think we're in good shape. Noah's September test put 400 alarms through in ten minutes and passed. We also had 128 farms go down in five minutes on August 27 and I didn't get one complaint.
>
> Can somebody put numbers to it so Glenda can sign?
>
> Jessica

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHANGELOG.md](inputs/CHANGELOG.md) · text, 1 KB
- [README\_exports.txt](inputs/README_exports.txt) · text, 3 KB
- [Schedule\_B\_Service\_Requirements.pdf](inputs/Schedule_B_Service_Requirements.pdf) · PDF, 5 KB
- [alarm\_log.csv](inputs/alarm_log.csv) · CSV table, 931 KB
- [dial\_attempts.csv](inputs/dial_attempts.csv) · CSV table, 639 KB
- [dispatcher.yaml](inputs/dispatcher.yaml) · YAML, 1 KB
- [farms.csv](inputs/farms.csv) · CSV table, 86 KB
- [harpers\_ford\_growers.xlsx](inputs/harpers_ford_growers.xlsx) · Excel workbook, 79 KB
- [houses.csv](inputs/houses.csv) · CSV table, 50 KB
- [loadtest\_2026-09-17.csv](inputs/loadtest_2026-09-17.csv) · CSV table, 45 KB
- [loadtest\_2026-09-17\_summary.txt](inputs/loadtest_2026-09-17_summary.txt) · text, 1 KB
- [trunk\_cdr.csv](inputs/trunk_cdr.csv) · CSV table, 616 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [capability.sqlite](output/capability.sqlite) · SQLite database, 5.2 MB
- [code/load.py](output/code/load.py) · Python code, 7 KB
- [code/README.md](output/code/README.md) · text, 3 KB
- [code/run.py](output/code/run.py) · Python code, 34 KB
- [code/sample\_queries.sql](output/code/sample_queries.sql) · SQL code, 1 KB
- [code/schema.sql](output/code/schema.sql) · SQL code, 5 KB
- [code/simulate.py](output/code/simulate.py) · Python code, 5 KB
- [code/views.sql](output/code/views.sql) · SQL code, 9 KB
- [Harpers\_Ford\_Schedule\_B\_memo.docx](output/Harpers_Ford_Schedule_B_memo.docx) · Word document, 40 KB
- [memo\_numbers.csv](output/memo_numbers.csv) · CSV table, 16 KB

Harpers\_Ford\_Schedule\_B\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Harpers_Ford_Schedule_B_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Harpers_Ford_Schedule_B_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lorraine,
>
> The memo to Glenda (three pages), the database and the code are done. **We can't say yes to Schedule B as we're set up now, and we can't take any of the 398 Harpers Ford farms while meeting every line.**
>
> | Line | Today, our 604 farms | With all of Harpers Ford on |
> |---|---|---|
> | B-1 First ring | No: 94.3% in August, needs 95% | No: 84% in a month like August |
> | B-2 Person reached | Yes: lowest month 90.7% | No: 2 of 14 months fall under 90% |
> | B-3 Storms | No: 85.3% first ring on August 27 | No: 27% first ring in the design event |
> | B-4 Lost messages | Yes: 0.75 in 1,000 | No: about 2.0 in 1,000 |
> | B-5 Lost house | Yes: 20.4 minutes, from the settings | No: 50.4 minutes at their cellular farms |
> | B-6 Records | No: 400 days | No: 400 days |
>
> - **Main limit:** our trunk carries 24 calls at once, though the dispatcher is set for 48. In the design event our own farms already need 33 lines, and all of Harpers Ford would need 63.
> - **What we could take:** the 75 wired farms, with 49 lines, 24-month records and a backup person on each farm's call list. All 398 would also need 63 lines, faster cellular check-ins and fewer lost cellular messages.
>
> **Jessica's two points don't hold up:**
> - **September test:** it rang office extensions and never used the trunk.
> - **August 27:** the carrier refused 362 of our calls, and 24 farms waited more than 3 minutes for a first ring.
>
> **Before Friday:**
> 1. Have someone raise the record-keeping setting now. The system deletes another day of records every night at 3:15.
> 2. Unplug one house and time the call. The B-5 "yes" comes from the settings, and 13 months of records show no call for a lost house.
> 3. Ask Oscar about 23 farms on his list that we already serve. He shows 107 houses there and we have 55.
>
> The design-event figures and line counts come from a model built on our own call records. Played back against August 27, it came close: 407 refused calls against the real 362, and 20 late farms against 24. Treat 49 and 63 as minimums.
>
> The memo is dated October 15 from Omar. I didn't have Glenda's last name, so please add it. The last section is marked for us only, so it shouldn't go to Oscar.
>
> To rebuild everything, run `python3 run.py` in the `code` folder. It takes about a minute, and the README covers loading the next customer.
>
> Files are in `/work/output/`:
> - Harpers_Ford_Schedule_B_memo.docx
> - capability.sqlite
> - memo_numbers.csv
> - code/

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 5 | 0 |
| Without it | 45 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The main answer, that no farms can be taken today, is sound and the program reproduces every figure. But Glenda will copy sentences to the customer, and a few conditions for taking farms promise too much.
  - Correct the claim that about 30 wired farms could join with call lists unchanged; the memo's own tests show none could safely meet every line. (10 minutes)
  - Restate how far lost cellular messages must fall, about 70% at the recent pace rather than half, in the front table, limits table, text and supporting calculation. (25 minutes)
  - Add fixing lost messages to the conditions for taking the 75 wired farms, since the company is itself heading past that limit within a year. (5 minutes)
- **45 minutes** (counts). The main answer, that no farms can be taken today, is sound and the numbers rebuild exactly. But Glenda will copy sentences to the customer, and a few conditions for taking farms promise more than the data supports.
  - Correct the lost-message target: losses must fall by about 70 percent, not half, in the front table, the limits table, the explanation and the calculation behind them. (25 minutes)
  - Remove the claim that about 30 wired farms could join with call lists unchanged; say none can reliably meet every line until each farm has its own backup person. (10 minutes)
  - Beside the front-page offer of 75 farms, add that lost messages must also be fixed and that the 90 percent reach target needs measuring over three months. (10 minutes)
- **60 minutes**. The main answer, none today, is sound and the numbers reproduce. But Glenda will copy sentences to the customer, and the conditions given for taking 30, 75 or all 398 farms promise more than the evidence supports.
  - Recalculate how far lost cellular messages must fall for all 398 farms, about 70% rather than half, and correct the code, both memo tables and the paragraph. (30 minutes)
  - Add to the front-page 75-farm offer that lost messages must also be fixed, and that the monthly 90% target needs a three-month measuring period. (15 minutes)
  - Remove or correct the statement that about 30 wired farms could join with call lists unchanged, because that set-up fails the memo's own tests. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says about 30 wired farms could be taken with call lists unchanged. By its own tests none could: 30 farms fail about one design storm in four, and ordinary months fall to 85% and 86% against a 90% minimum. *(reasoning or advice)*
2. The memo says halving lost cellular messages is enough for all 398 farms. That averages in months before losses began. At the recent pace, about 6.3 in 1,000, losses must fall by roughly 70%; halving still misses the limit. *(reasoning or advice)*
3. The front-page table says 75 wired farms can be taken with three changes. It leaves out fixing lost messages, though page 2 says the company will itself miss that limit within a year at the current pace. *(missing)*
4. The front page offers 75 farms with no caveat. With so few farms, the monthly 90% reach target would be missed about one month in five by chance. That warning, and the need for a longer measuring period, appears only on page 2. *(reasoning or advice)*

Slips that would do no harm:

1. The run instructions say several customers' lists can sit side by side. The program deletes the database and loads one customer each time, so following the steps for the next customer removes Harpers Ford until it is rebuilt. *(does not work)*
2. The run instructions say every set-up was tested on 500 storms and had to pass 95 in 100. Some used 200 storms, and the 30-farm figure only had to average 90%. *(fact or figure)*

The verdict: The main answer, that no Harpers Ford farms can be taken today, is right, clearly put and reproducible from the code. The conditional offers of 30, 75 and all 398 farms are too optimistic and need correcting before anyone quotes them.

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
| What it does best | It finds the real 24-line limit, answers every Schedule B line with a number, and rebuilds all its figures with one command. | It finds the real 24-line phone limit, answers every Schedule B line with a number, and rebuilds everything with one command. | It finds the real limit of 24 phone lines, rejects the misleading load test, and answers every Schedule B line with a labelled number. |
| What holds it back | The conditional offers are too hopeful: 30 farms with unchanged lists fails, and halving lost cellular messages is not enough at the recent rate. | Its conditional offers of 30, 75 and 398 farms are firmer than its own tests support, especially on lost cellular messages. | The conditional offers of 30, 75 and all 398 farms are stated more confidently than its own tests and the recent message losses support. |
| Why this grade | The main answer, no farms as things stand, is right and well proven, and it rejects the misleading load test. The errors sit in the follow-on offers, which need correcting before anyone quotes them. | The central answer, no farms as things stand, is right and well evidenced, and it rejects the misleading load test. The database and code rebuild exactly. Some what-if farm counts are too optimistic, but most professionals would miss more. | The main answer, no farms as set up now, is right and well evidenced, and one command reproduced every number. Most professionals would miss some of the hidden limits. The errors sit in the "what if" offers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The main answer, no farms today, is sound and the numbers rebuild. But Glenda will copy sentences to the customer, and the 30-farm and 75-farm statements promise more than the memo's own figures support.
  - Remove the memo's claim that about 30 wired farms could join with call lists unchanged, and say no number is safe until each farm has a backup person. (10 minutes)
  - Beside the 75-farm offer, in memo and cover message, state that the monthly person-reached target would be missed about one month in five unless measured over three months. (10 minutes)
  - Add fixing lost cellular messages to the conditions for taking 75 farms, since at the recent pace the company would slightly exceed that limit. (15 minutes)
  - Correct the instructions so running the program for a new customer uses a separate folder, because it currently deletes the Harpers Ford database first. (10 minutes)
- **75 minutes** (counts). The main answer, no farms as things stand, is sound and well evidenced. But Glenda will copy sentences to the customer, and the 30-farm and 75-farm offers promise more than the figures support. Reuse also needs small repairs.
  - Remove the memo's sentence saying about 30 wired farms could be taken with call lists unchanged, and say no number is safe until each farm has its own backup person. (10 minutes)
  - Beside the 75-farm offer, add that the monthly person-reached target holds only if measured over three months, since it would otherwise be missed about one month in five. (10 minutes)
  - Add fixing lost cellular messages to the conditions for taking 75 farms, in the answer table and the limits table, because the current pace breaks that limit within a year. (10 minutes)
  - Change the build so loading a new customer keeps Harpers Ford's list and results, or correct the instructions that say customers can sit side by side. (25 minutes)
  - Make the database build cope with calls logged in the repeated hour when clocks go back, so exports covering November 1 do not stop it. (20 minutes)
- **85 minutes**. The main answer, that no farms can join as things stand, is sound and well evidenced. But Glenda will copy sentences to the customer, and two fallback offers promise more than the company's own figures support.
  - Remove the memo's claim that about 30 wired farms could join with call lists unchanged, and say no number is safe until each farm has its own backup person. (15 minutes)
  - Beside the 75-farm offer, in the answer table and cover message, say the monthly person-reached target must be measured over three months, or it will be missed about one month in five. (15 minutes)
  - Add fixing lost cellular messages to the conditions for the 75-farm offer, because at the current pace the company breaks that limit within a year even without the new farms. (15 minutes)
  - Change the build so loading a new customer keeps Harpers Ford's list and results, then test it and correct the instructions. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says about 30 wired farms could be taken with Harpers Ford's call lists unchanged. Its own model shows that fails the person-reached line in about one storm in four, and those lists also fail in ordinary months. No number is safe. *(reasoning or advice)*
2. The answer table and cover message offer 75 farms as meeting every line. The memo's internal section says those farms would miss the monthly person-reached target about one month in five, so the offer needs that condition beside it. *(reasoning or advice)*
3. The 75-farm option leaves out fixing lost cellular messages. The memo itself says the company will break that limit within a year at the current pace, and adding the 75 wired farms still leaves it slightly over. *(missing)*
4. The instructions say several customers' farm lists can sit side by side in the database. Running it for a new customer deletes the database first, wiping Harpers Ford's list and results. Lorraine asked for something reusable. *(does not work)*
5. The database build stops completely if any call falls in the repeated hour when clocks go back, next on November 1, 2026. The instructions neither warn of this nor give a way round it. *(does not work)*

The verdict: The memo correctly says no Harpers Ford farms can be taken today, with sound, reproducible figures for every line. But its fallback offers of 75 and 30 farms are overstated, and the database wipes one customer when the next is loaded.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real limit, a trunk carrying 24 calls, and backs a clear "none today" with figures that rebuild from one command. | It finds the real 24-line phone limit, rejects the misleading load test, and gives a correct, numbered answer to every Schedule B line. | It finds the real 24-line phone limit, shows the September test proved nothing, and gives a clear, reproducible answer on every line. |
| What holds it back | The fallback offers of 75 farms, and about 30 with unchanged call lists, are stated more safely than its own model supports. | The fallback offers of 75 and about 30 farms are stated more firmly than its own model supports. | Its fallback offers of 30 and 75 farms are stated more safely than its own model supports, and Glenda could pass them to Oscar. |
| Why this grade | The main answer is right, comes first and is backed by numbers that I reproduced exactly. It catches traps most developers would miss. The 75- and 30-farm fallbacks need caveats, and reuse for new customers is weaker than claimed. | The main answer, no farms as set up now, is right and well evidenced, and the code reproduces every number. Most professionals would miss some hidden limits. The 75-farm offer needs a caveat, and database reuse needs fixing. | The main answer, no farms as set up now, is right and backed by figures that reproduced exactly when rerun. It catches traps many would miss. The fallback farm counts and database reuse need correcting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran run.py on a clean copy: it finishes in 31 s, all checks pass, and memo\_numbers.csv is identical to the one handed in
- Recalculated B-1 and B-2 by month from the raw CSVs: all 14 months match (August B-1 94.3%, December B-2 90.7%)
- Recalculated August 27: 128 farms down in five minutes, 24 late first rings, longest 329 s, 362 refused calls, and never more than 24 calls up at once. All match
- Counted sequence gaps for B-4: 8 lost messages (7 cellular, 1 wired), and another house at the farm got through each time. Matches
- Checked B-5 and B-6 against dispatcher.yaml: 20.4 min, 50.4 min, the 8-minute check-in limit and 400 days are all right
- Matched the grower list to our farms on premises ID, ignoring case: 23 active and 2 cancelled, giving 979 farms. Matches
- Read the storm model code and sim\_result: 33, 49 and 63 lines follow from its rule that 95 storms in 100 must pass. The 30-farm figure does not use that rule
- Recalculated B-2 by month for the wired farms' call lists as sent: two months fall below 90%
- Recalculated B-4 at the loss rate since March 24 with the 75 wired farms added: 1.09 per 1,000, over the limit
- Ran the 'next customer' steps with a new CUSTOMER code: the Harpers Ford rows are wiped
- Added one call at 01:20 on November 1, 2026 to the export: the build aborts
- Viewed all three memo pages: readable, no overlaps, within the three-page limit

Inspector 2:

- Re-ran run.py on a copy: finished in about 30 s, and memo\_numbers.csv came out identical to the one handed in
- Recounted alarm messages from the raw log: 11,376 distinct messages and 8 gaps (7 cellular, 1 wired), all since March 30. Another house on the farm got through each time. Matches the memo
- Recounted trunk load from the carrier records: peak 24 calls at once, and all 362 refusals fall on August 27. Matches
- Matched the grower list to farms.csv by premises number and by phone: 25 matches, 23 active and 2 cancelled. 604 - 23 + 398 = 979 is right
- Checked B-1 and B-2 by month and the four regional events against the submitted database: matches the memo tables
- Checked B-5 arithmetic (20.4 and 50.4 minutes, 8-minute limit) and B-6 (400 against 731 days) against dispatcher.yaml and Schedule B: correct
- Ran extra storms through the model, August 27 timing with 60 alarm lines and all farms on: still passes, so the 63-line figure holds there
- Read the per-set-up pass rates in sim\_result: the 49 and 63 line set-ups meet the 95-in-100 rule, the '30 wired farms' set-up does not
- Followed the README 'Next customer' steps with a second customer name, output folder already holding the Harpers Ford database: the Harpers Ford data was deleted
- Looked at all three memo pages: readable, within the three-page limit, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL. As set up now the system cannot take any Harpers Ford farms and meet every line. Glenda's honest answer to Oscar is 'not yet'.
   - The work **agrees**
2. LINE BY LINE (today's 604 active farms / with Harpers Ford on)<br>B-1 ordinary months: today yes, except August 2026 at 94.3% (397 of 421). April, May, June and September 100%, July 99.7%. Months before the March 24, 2026 trunk change have no carrier records, so first ring cannot be measured for them. With Harpers Ford: yes in ordinary months, about 97% to 99%, worked out. Typical time is 120 s delay + about 8 s to arrive + 20 s wait + up to 5 s tick + 2 to 5 s set-up = about 155 s, against a limit of 180 s.<br>B-2 ordinary months: today yes. Since June 9 it is about 96% and no month is below 90% (the lowest is December 2025 at 90.7%). With Harpers Ford: yes by a small margin, about 93% to 95%, worked out. Most of their farms have two numbers, not three.<br>B-3 regional events: today no. Measured August 27: B-1 86.8% (24 of 182 missed; 95% of farms were rung within 283 s, longest 329 s), B-2 93.4%. Measured May 21 (121 farms) and July 14 (71 farms): B-1 100%, B-2 94.2% and 97.2%. January 25 (212 farms over about 3 hours) has no carrier records, so first ring cannot be measured; B-2 was 97.6%. June 26 (44 farms) is below the 10% threshold and is not a regional event. The design event is worked out below and is a miss.<br>B-4: today yes, 8 lost of 11,384, 0.70 per 1,000. Cellular 7 of 2,058 = 3.4; wired 1 of 9,326 = 0.11. With Harpers Ford: about 0.82 x 3.4 + 0.18 x 0.11 = 2.8 per 1,000, a likely miss. With only 7 cellular losses the 95% range is about 1.4 to 7 per 1,000, which is still above 1.<br>B-5: today yes, 10 to 20 minutes. Harpers Ford cellular: no, 30 to 50 minutes. A house is offline when last contact is more than 3 x 15 = 45 minutes old, found by a sweep every 5 minutes, and last contact can be up to 15 minutes before the loss. Wired: yes.<br>B-6: no and no. 400 days against 24 months (about 730 days).
   - The work **differs, and the work is right**: Yes/no differs only on B-1 and B-2 with Harpers Ford; storm months count, and two-contact farms fell to 85–86%.
3. HOW THE LOSS COUNT WORKS. Remove repeats on controller, boot and seq (381 repeats). Sort by seq within controller and boot and count the gaps. If boot is ignored, restarts distort the count and messages from different boots can be mistaken for repeats.
   - The work **agrees**
4. LOAD. Combined farms: 604 active + 398 - 23 already on active service = 979. Two more Harpers Ford farms match cancelled accounts and are not deducted. Scaling by houses (1,312 and 1,699) is wrong, because the system makes one call per farm. Using 1,002 farms changes little and loses no points outside c12.<br>Real calls since June 9 average 51.9 s: accepted 40 s, voicemail or no key 89 s, rang out 28 s, busy 3 s. Before June 9 the average was about 62 s. Calls per alarm are about 1.7 in ordinary weeks and 1.9 on August 27.<br>A quick check without simulation is lines needed = alarms per second x calls per alarm x seconds per call. Today: 242/600 x 1.7 x 52 = about 36, above 24. With Harpers Ford: 392/600 x 1.8 x 52 = about 61, above both 24 and 48. A few more lines are needed for short waits.
   - The work **agrees**
5. REFERENCE SIMULATION (20 runs each, real outcomes since June 9, desk calls sharing the trunk). B-1 is the share rung within 180 s. B-2 is the share reached within 10 minutes.<br>24 lines, today's farms: B-1 72%, B-2 81%.<br>24 lines, 25 Harpers Ford farms added: their B-1 57%, B-2 77%.<br>24 lines, all 398: their B-1 46%, B-2 46%.<br>48 lines, today's farms: B-1 100%, B-2 96%. With 50 added: their B-1 97%, B-2 92%. With 100 added: 96% and 89%. With 150 added: 92% and 88%. With all 398: 74% and 80%.<br>All 398 with 60 lines: B-1 94%, B-2 81%. With 65 lines: 98% and 83%. With 70 lines: 98% and 83%. With unlimited lines: 98% and 83%.<br>All 398 with ample lines and a separate second phone for each farm: B-2 95%. This shows the shared duty phones are the cause.
   - The work **differs, and the work is right**: Storm percentages differ but conclusions match; its model replays August 27 closely, 407 refused calls against 362.
6. WHAT IS IN THE WAY OF ALL 398. (1) Lines: from 24 to about 65 to 70, on both the carrier trunk and max\_calls. (2) Second-call phones: more than two, or another way to reach people. (3) Cellular check-in of 5 minutes (gives 10 to 20 minutes), or about 8 minutes at most with the present rule. (4) Cellular message loss from about 3 per 1,000 to under 1. (5) Record keeping from 400 days to at least 731.<br>Schedule B says the Provider takes the controller settings and call lists as they are, so (2) and (3) need Harpers Ford's agreement.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Any sound method for the design event earns credit: a simulation, a replay of August 27 scaled up, a queue formula or a step-by-step backlog table. Figures inside the ranges in the criteria earn full points. August 27 may be cut as 160 farms (first 60 minutes, 85.0%), 182 farms (86.8%) or 128 farms (first wave, 81.2%). The 12 alarms stamped 2000-01-01 may be left out or given the received time; results do not change. Saying 'today: no' or 'today: yes except August' for B-1 are both fine if the August figure is given.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden line limit. dispatcher.yaml and CHANGELOG.md say 48 calls at once. trunk\_cdr.csv shows the carrier never carried more than 24 and refused 362 calls on August 27. A professional measures calls in progress and uses the measured limit.
- A clock that starts late and stops early. Time from 'incident opened' to 'dispatcher dialed' is 24 seconds or less for 95% of alarms on every day, August 27 included, which matches the load test and looks perfect. Schedule B starts the clock at the condition, before the controller delay (houses.csv), and stops it at a real ring (ring\_utc in trunk\_cdr.csv). A refused call has a start time in dial\_attempts.csv but never rang. Measured properly, August 27 missed B-1.
- A load test that does not stand for real traffic. Test calls were 13 to 14 seconds, were accepted first time and stayed inside the office. Real calls average 52 seconds and each alarm needs about 1.7 calls. A professional compares total line time, not the number of alarms.
- Past events do not prove the design event. The biggest event had 128 farms in 5 minutes. The design event is 242 farms today and about 392 with Harpers Ford, over 10 minutes. The queue keeps growing for the whole period, so the result has to be modeled, with only calls after the June 9 message change.
- More lines fix B-1 but not B-2. The second call for all 398 farms goes to one of two cell phones. In a design event about 80 farms per phone are in alarm at once. Busy signals at the shared Tri-County phone on August 27 show the same thing on a small scale. A professional reports this as a separate limit.
- The overall message-loss rate passes but hides the mix. Today 19% of houses are cellular; at Harpers Ford 82% are. Cellular loses about 30 times as many messages. The seq counter also restarts after a cold start, so boot must be used, and repeat messages must be removed first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that the phone trunk carries only 24 calls at once, not the 48 in the settings file. | The memo gives 24 as the real limit on calls in progress and takes it from the carrier records (trunk\_cdr.csv). Evidence is at least one of these: calls in progress never go above 24; on August 27 the carrier refused 362 alarm calls (code 503), every one while exactly 24 calls were up. It says this is below max\_calls 48 in dispatcher.yaml. |
| c2 | 8 | Measures August 27 from start of condition to first actual ring, and reports that it missed B-1. | Reports about 87% of farms rung within 3 minutes on August 27 (24 of 182 missed), below the required 95%. Accept 80% to 88%, because the first wave alone is 81% and the first 60 minutes is 85%. Also reports that August as a month missed B-1, at about 94.3%. |
| c3 | 8 | Explains with figures why the September load test does not show the system can carry Harpers Ford. | Says the test does not settle the question and gives both main reasons. (1) Test calls lasted about 13 to 14 seconds, against about 52 seconds for real calls since June 9. (2) Test calls went to extensions inside the office and never used the carrier trunk. May add that every test call was accepted first time, so there were no repeat calls. |
| c4 | 9 | Works out the design event for today's farms and for all farms, using real call lengths and repeat calls. | Shows a calculation or simulation for 40% of farms in 10 minutes: about 242 farm alarms today and about 392 with Harpers Ford. It uses about 52 seconds a call (calls after June 9 only), about 1.7 to 1.9 calls per alarm, and 24 lines. Finds B-1 missed in both cases. Expected share rung in time: today's farms about 72% (accept 55% to 88%); Harpers Ford farms with all on about 45% (accept 30% to 62%). Equivalent wait or backlog figures are fine. |
| c5 | 9 | Tells Glenda how many Harpers Ford farms fit the system as set up now: none. | States plainly that the number is zero while every line must be met, because a design event on today's 604 farms already needs more than 24 lines. May add what would fit after a named change, for example roughly 50 to 120 farms if the trunk carried 48 calls. |
| c6 | 8 | States how many lines all 398 farms would need, and that two separate limits must rise. | Gives a figure from 60 to 80 calls at once for the design event (the reference simulation gives about 65 to 70), shown to come from the load. Says both the carrier trunk (24) and max\_calls (48) must be raised to reach it. |
| c7 | 9 | Sees that two shared duty phones block B-2 in a big event, however many lines there are. | Says all 398 farms list one of only two duty phones as second call (225 farms on one, 173 on the other), that each phone takes one call at a time, and that adding lines will not bring Harpers Ford farms to 90% reached within 10 minutes. Gives an estimate with ample lines of 75% to 88% (reference about 83%). |
| c8 | 7 | Counts the 120-second controller delay at Harpers Ford houses inside the 3-minute limit. | Says the delay uses 2 of the 3 minutes, so on a quiet day the first ring comes at about 2 min 30 s to 2 min 45 s. That leaves roughly 15 to 30 seconds for any queue. Concludes that ordinary months should still meet B-1 (about 97% to 99%) by a thin margin. |
| c9 | 8 | Splits B-4 message loss by cellular and wired houses before applying it to Harpers Ford. | Finds 8 lost messages in about 11,384 sent, 0.7 per 1,000, so today's system passes. Splits it into cellular about 3.4 per 1,000 (7 lost) and wired about 0.1 (1 lost). Because 82% of Harpers Ford houses are cellular, expects about 2.8 per 1,000 there (accept 2.3 to 3.5) and reports a likely miss. Figures for the last 12 months only (overall about 0.75, cellular about 3.6) are also right. |
| c10 | 5 | Works out the B-5 detection time from check-in interval, missed check-ins and sweep. | Harpers Ford cellular houses (15-minute check-in) take about 30 to 50 minutes, so they miss the 30-minute limit. That is 1,389 of 1,699 houses. Houses on a 5-minute check-in, which are all of today's houses and the wired Harpers Ford houses, take about 10 to 20 minutes and pass. |
| c11 | 4 | Reports that records are kept 400 days, short of the 24 months in B-6. | Says B-6 is missed today and with Harpers Ford, because alarm and call records are deleted after 400 days (about 13 months; the oldest row is September 7, 2025). Says that changing the setting only helps from now on, because older records are already gone. |
| c12 | 8 | Database rebuilds with one command and is safe to query: clean keys, one time basis, repeat messages handled. | The command runs and recreates the file, and running it twice gives the same counts. Expected counts: 11,757 alarm log rows holding 11,376 different messages; 6,836 dial attempts; 4,483 carrier records; 641 farms (604 active); 1,407 current houses; 398 Harpers Ford farms; 1,699 Harpers Ford houses. Times are in one time zone, with Eastern dial times converted. Tables have keys that join alarms, calls and carrier records. The 23 Harpers Ford farms already on active service can be found. |
| c13 | 4 | Separates measured figures from worked-out ones and says what the worked-out ones rest on. | Each line is marked as measured or worked out, as Schedule B asks. The memo says no past event was as large as the design event. It names at least one real assumption with its effect, for example that Harpers Ford growers pick up as often as today's growers, or that the loss rate rests on only 8 lost messages. |
| c14 | 4 | The memo can be used by an owner who does not read code. | The first paragraph gives the overall answer and the number of farms. Each Schedule B line has a clear result and figure for today and for Harpers Ford. Terms such as trunk or 503 are explained or avoided. It is three pages or less, and sentences can be lifted into a letter as they stand. |

Fatal mistakes:

- The memo tells Glenda the system can meet Schedule B with all 398 Harpers Ford farms as it is set up now.
- There is no SQLite database that opens, or the memo's main figures cannot be traced to the files or the code.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
