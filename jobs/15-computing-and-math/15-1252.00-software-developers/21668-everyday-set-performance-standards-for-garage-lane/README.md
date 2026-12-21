# Set performance standards for garage lane software

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21668

> **O\*NET task:** Determine system performance standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the contract exhibit setting speed, uptime and recovery standards for a parking garage's new entry and exit system, with a workbook showing the math. |
|:---|:---|
| Employer (invented) | Alameda Lane Systems, Los Angeles, CA |
| To hand over | Word contract exhibit and Excel workbook |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **30 minutes**, so 96.7% of a person's time is saved (three judges: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** dylan.hart@alamedalanesystems.com  
> **From:** Nicole Whitfield, Bunker Hill Parking Partners  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** Exhibit C for the Olive Street SOW
>
> Hey Dylan,
>
> Good talking last week. Brittany has the SOW pretty much wrapped except Exhibit C, the performance standards, which is still a blank page with five headings on it. Could you put it together? You know what's reasonable for this stuff way better than I do.
>
> What I'm after is the actual numbers we hold LaneLink to: how fast it decides at the gate coming in and going out, how quickly a new reservation and the FULL sign catch up, how much it can be down, what happens when the internet drops, and when the nightly close is done. Base them on what Olive Street needs on a big show night this fall, and make sure LaneLink can really hit them. They also have to hold once all seven garages are on.
>
> Two things please:
>
> 1. Exhibit C as a Word doc, ready to drop into the SOW under those five headings. Randy and I both have to be able to read it, so plain English where you can.
> 2. An Excel workbook with the math behind each number. Michelle, our traffic engineer, will want to check it.
>
> In the folder:
>
> - the SOW draft
> - Michelle's letter about the driveway
> - the June lane log from the old system (three busiest nights)
> - my fall planning sheet, which also explains the log columns
> - my notes from walking the garage with Randy
> - the pilot timings Kai on your side sent over
>
> Skip credits and penalties, Brittany's handling those separately.
>
> Friday the 17th would be great so we've got a week before signing. No need to make it fancy.
>
> Thanks!  
> Nicole

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SOW\_2026-031\_draft3.docx](inputs/SOW_2026-031_draft3.docx) · Word document, 39 KB
- [arroyo\_traffic\_letter\_26-117.pdf](inputs/arroyo_traffic_letter_26-117.pdf) · PDF, 5 KB
- [fall\_2026\_season\_plan.xlsx](inputs/fall_2026_season_plan.xlsx) · Excel workbook, 11 KB
- [garage\_walk\_notes\_2026-07-08.txt](inputs/garage_walk_notes_2026-07-08.txt) · text, 2 KB
- [lanelink\_pilot\_timings\_june\_2026.xlsx](inputs/lanelink_pilot_timings_june_2026.xlsx) · Excel workbook, 8 KB
- [olive\_st\_lane\_log\_june\_2026.csv](inputs/olive_st_lane_log_june_2026.csv) · CSV table, 940 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Exhibit\_C\_Math.xlsx](output/Exhibit_C_Math.xlsx) · Excel workbook, 1.1 MB
- [Exhibit\_C\_Performance\_Standards.docx](output/Exhibit_C_Performance_Standards.docx) · Word document, 41 KB

Exhibit\_C\_Performance\_Standards.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Exhibit_C_Performance_Standards.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Exhibit_C_Performance_Standards.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Nicole,
>
> Exhibit C is ready to drop into the SOW under the five headings, along with the workbook for Michelle. In the workbook, the Standards tab shows each number next to what Olive Street needs and what LaneLink has shown.
>
> | | Standard |
> |---|---|
> | Gate decision, in | Average 0.8 seconds for a plate, 1.0 for a reservation, 1.5 for a card tap |
> | Gate decision, out | Average 0.8 seconds for a plate, 1.0 for our part of a card tap. Corvane's part is reported separately |
> | New reservation works at the lane | 99 of 100 within 45 seconds. The quickest June buyer took 73 seconds to reach the gate |
> | FULL sign | 99 of 100 within 20 seconds |
> | Tablet look-up | 95 of 100 within 3 seconds |
> | Down during shows | 10 minutes total, Sept 10 to Dec 31 |
> | Down at other times | 2 hours a month |
> | Internet drops | Lanes take over within 30 seconds and run alone for 13 hours |
> | Settlement files | Every garage by 5:00 am. Our estimate for the busiest day is 4:21 |
>
> The gate decisions also have a 99-of-100 limit. At these speeds the entry lanes are busy 83% of the time at peak, against Michelle's limit of 85%. The exits can pass about 1,580 cars an hour.
>
> **Not proven yet**
> - **Running alone:** our longest offline drill was 6 hours and 1,180 cars. A matinee-plus-evening day needs just over 12 hours, and the busiest day is 4,380 cars.
> - **Seven garages:** gate speeds were tested above the expected load. Reservation, FULL sign, tablet and nightly close times at that load are estimates.
> - All of these are in the August acceptance test, before go-live.
>
> **Things to know on your side**
> - **R1 must switch to exit before each show ends.** Your 9:15 pm switch is too late for Sept 13 and the matinees. With four exit lanes you get about 1,265 cars an hour.
> - **The Wexley 1,500 may fall short even with perfect lanes.** June 20's after-show rush plus 12% is only about 1,340 cars. Check whether the agreement means 1,500 cars or the capacity for 1,500.
> - **Growth has little room.** Above about 15% over June, entry passes Michelle's limit.
> - **Ten minutes is tight.** One failed lane controller on a show night could use it all, so I'd want a spare in the garage. That isn't in the SOW or priced.
>
> **Questions for you**
> 1. Does one lane down count in full against the ten minutes? I assumed yes, since you need all five.
> 2. Can Brittany adjust SOW 7.1? It starts the standards after the acceptance period, but I count the ten minutes from Sept 10.
> 3. Is ten minutes per four months right from January? Your notes only cover fall.
> 4. Will Wexley and the new reservation partner send each sale the moment it's made? The 45 seconds depends on it.
> 5. Where is the FULL sign? I assumed only cars in the entry lanes are past it. If it's out on the street, 15 held spaces may be too few.
>
> Files are in output/:
> - Exhibit_C_Performance_Standards.docx
> - Exhibit_C_Math.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 0 |
| Without it | 45 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The numbers are well founded, achievable and clearly written. But this is contract wording, and as written the gates could be too slow at the busiest moment, or during an internet outage, without breaking any standard.
  - Add a gate-speed limit for the busiest 15 minutes of each show, in the standards, monthly report and acceptance test, because that is when cars reach the sidewalk. (20 minutes)
  - Set a gate-speed limit for lanes working without internet, and check it in the planned 13-hour test, instead of pausing the speed standard with nothing in its place. (20 minutes)
  - Extend the fall ten-minute downtime limit to the end of the New Year's Eve show window at 2:00 a.m., and start the next period after it. (5 minutes)
- **45 minutes** (counts). The numbers are well founded, readable and fit the contract's five headings. But the contract wording would let slow gates pass at the busiest moment, during internet outages, and after midnight on New Year's Eve.
  - Add a rule and acceptance check that gate speed averages are met in the busiest 15 minutes of each show, not just across the whole evening. (20 minutes)
  - Set a gate speed standard, with a test, for lanes running without internet, since the document currently suspends the speed limits for the whole outage. (20 minutes)
  - Extend the fall ten-minute downtime limit to the end of the New Year's Eve show window at 2:00 a.m., and start the next allowance after it. (5 minutes)
- **45 minutes**. The numbers are sound, traceable to the source files and clearly written. But this becomes a signed contract, and three wording gaps leave the garage unprotected at the moments it cares about most. Short additions close them.
  - Require the average gate speeds to be met in the busiest 15 minutes of each show too, and add that to the reporting and acceptance test. (20 minutes)
  - Set a gate speed for lanes working without internet, checking with the pilot team what is achievable, and test it in the internet-off trial. (20 minutes)
  - Reword the ten-minute fall downtime limit so it covers the whole New Year's Eve show, which runs until 2:00 a.m. on January 1. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Gate speed is tested only as an average over a whole show window of about seven hours and over the month. LaneLink could be too slow in the busiest 15 minutes, when lines reach the sidewalk, and still pass. That quarter-hour needs its own test. *(reasoning or advice)*
2. The fall's ten-minute downtime limit ends December 31 and a fresh ten minutes starts January 1. The New Year's Eve show window runs to 2:00 a.m., so a failure during its exit rush would not count against the fall limit. *(reasoning or advice)*
3. When the internet is down, the gate speed standard is paused and nothing replaces it, for up to 13 hours. The lanes decide locally then, so a slow offline lane on a show night would break no standard and no test would catch it. *(missing)*
4. The workbook labels all six other garages 'Easier than Olive Street' by comparing them with Olive's exit rate. Entry is the tighter case: if their busiest hour were all arrivals, four garages would exceed Olive's entry peak of about 205 cars per lane. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says the FULL sign could lag 32.3 seconds at most. That uses all 15 held-back spaces on cars entering during the delay and leaves none for cars already past the sign. The real limit is shorter, though the 20-second standard is reasonable. *(reasoning or advice)*

The verdict: The standards are clear, achievable and backed by accurate, traceable math from the June log and pilot. Before signing, close gaps in how they apply: peak-time gate speed, offline gate speed, New Year's Eve after midnight, and an unsupported claim about the other garages.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every standard traces through live formulas from Olive Street's real need to LaneLink's proven speed, and unproven claims are openly marked for testing. | Every standard is traced from Olive Street's real need to LaneLink's measured speed, in live formulas, with unproven items openly flagged for testing. | Every standard traces by live formula to what Olive Street needs and what LaneLink has shown, with unproven items openly flagged for testing. |
| What holds it back | Gate speed is averaged over a whole show and paused during internet outages, so slow lanes at the worst moments could still pass. | Gate speed is averaged over a whole show and paused during internet outages, so slow lanes in the worst quarter-hour could still pass. | Gate speed is judged over a whole show window, so slow decisions in the busiest fifteen minutes, or while offline, could still pass. |
| Why this grade | The exhibit is short, readable and ready to insert, with sound numbers the engineer can check. The loopholes on peak quarter-hours, New Year's Eve and offline speed need brief wording fixes, but most professionals would leave more gaps. | A short, plain-English exhibit under the five agreed headings, backed by a checkable workbook with sound numbers. The gaps, such as no quarter-hour speed test, need a few added lines before signing, and most professionals would leave more. | The exhibit is short, plain and nearly ready to sign, and the workbook lets the traffic engineer check each number. The gaps in peak, offline and New Year's Eve coverage are real but need only a few added lines. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The numbers are well supported and the exhibit fits the contract. But one clause lets the supplier's own outage suspend the speed, reservation and FULL sign limits without any breach, and Nicole wasn't told. That needs closing before signing.
  - Rewrite the offline clause so a failure of LaneLink's own service doesn't suspend the standards, keep a gate-speed limit for offline lanes, add it to the offline test, and tell Nicole. (30 minutes)
- **30 minutes** (counts). The numbers are well founded, readable and honest about what is unproven. But this is contract wording, and it lets the supplier's gate-speed promises lapse offline, even through its own fault. That needs a short fix before signing.
  - Keep a gate-speed limit in force while lanes run offline, especially when LaneLink's own service caused it, and correct the matching measurement rule and tell Nicole. (25 minutes)
  - Extend the fall ten-minute down-time limit to the end of the New Year's Eve show period at 2:00 am, and start the next allowance after it. (5 minutes)
- **35 minutes**. The numbers are well founded, readable and fit the five headings. But the contract wording drops every gate-speed limit when lanes run offline, leaving the sidewalk problem uncovered, and it splits New Year's Eve across two allowances.
  - Keep a gate-speed limit in force while lanes run offline, add it to the offline acceptance test and measurement rules, and tell Nicole about the change. (30 minutes)
  - Reword the fall ten-minute down-time limit so it runs to the end of the New Year's Eve show period, with the next allowance starting after that. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Gate-speed limits are suspended whenever lanes run offline, even if LaneLink's own service caused it, and the cover message never says so. Slow offline lanes could back cars onto the sidewalk without breaking any standard. A speed limit should still apply. *(reasoning or advice)*
2. The workbook says the FULL sign can lag 32.3 seconds before the 15 held spaces run out. That ignores cars already past the sign. Counting two per lane, the limit is about 17.5 seconds, so the 20-second standard has no real margin. *(reasoning or advice)*
3. The fall's ten-minute down-time limit ends December 31 and a fresh ten minutes starts January 1. The New Year's Eve show period runs to 2:00 am, so its after-show exit escapes the fall limit. The limit should run to that show's end. *(wording)*

The verdict: The standards are clear, well sourced and mostly achievable, and the message is honest about what is unproven. Before signing, fix the suspended gate-speed limits when lanes run offline, the overstated FULL sign margin, and the New Year's Eve cut-off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every standard is traced from the June log, traffic letter and pilot timings through live formulas showing both what is needed and what is achievable. | Every standard is traced by live formulas to what the garage needs and what LaneLink has shown, with unproven numbers openly flagged. | Every standard is traced through live formulas from Olive Street's need to LaneLink's proven speed, with unproven items openly flagged. |
| What holds it back | Gate-speed limits are suspended whenever lanes run offline, whoever caused it, and the cover message does not tell Nicole. | Gate-speed limits are suspended whenever lanes run offline, even if LaneLink caused it, and the cover message does not tell Nicole. | Gate-speed limits pause whenever lanes run offline, even when LaneLink causes it, and the cover message never tells Nicole. |
| Why this grade | The exhibit fits the five headings, reads plainly, and its key numbers check out against the source data. It flags unproven claims and real operating problems. The offline gap, FULL-sign margin and New Year's Eve cutoff need small edits before signing. | The numbers are sound, readable and checkable, and the message warns about real operating problems most people would miss. The offline loophole, thin sign margin and New Year's Eve gap need short wording fixes before signing. | The exhibit is short, plain and nearly ready to sign, with math the traffic engineer can check and useful warnings. The offline loophole, thin FULL-sign margin and New Year's Eve gap need small wording fixes, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the June log figures from the CSV (peak quarter 229, rolling 238, June 20 entries 1,345, read/gate/help averages, exit rush 1,210.5/h): all match the workbook
- Compared the workbook's June log tab with the CSV (key fields, all 8,352 rows): no differences
- Recalculated the whole workbook in LibreOffice: no changed values, no error cells
- Checked the entry cycle and 83% busy, exit 1,581 cars an hour, 1,265 with four lanes, and the 14.7% growth room: all correct
- Rebuilt the Event Windows from the Wexley calendar: 46 shows, 314.25 hours, longest 12.25 hours, all correct
- Checked pilot and bench figures, seven-garage load (15.8 against 20 messages a second) and nightly close (81.26 min, 4:21 am): correct
- Checked reservation lead times (73.1 s quickest; all 11 not-found cases bought earlier than that): correct
- Wrote my own simulation of the internet-freeze cross-check: similar results (about 1% of nights over five cars with no freeze, 4% at 30 s, 30% at 60 s)
- Tested the FULL sign limit against the workbook's own count of cars already in the lanes: 20 s does not fit its heavy-moment case
- Read the Exhibit C wording against the SOW, walk notes and calendar: gaps found in offline operation and New Year's Eve
- Viewed all four pages of the Word document: five headings present, tables readable, no overlaps

Inspector 2:

- Recomputed the entry lanes from the raw lane log: busiest clock quarter 229 cars (6/20, 7:00 pm), x1.12 = 256.5, one car per lane every 17.5 s, cycle at standard 14.56 s, 83.0% busy. Matches.
- Recomputed the exit lanes: 11.38 s cycle gives 1,581 cars an hour on five lanes and 1,265 on four. Matches.
- Compared the June log tab with the CSV on ID, lane, direction, credential and result: all 8,352 rows match. Average read, decision and gate times match my own.
- Recalculated the whole workbook in LibreOffice: no cell changed from its saved value.
- Checked pilot and bench figures against Kai's file: copied correctly, and the estimates at 20 messages a second are calculated correctly.
- Checked reservations: quickest buyer 73.1 s, 11 not-found cases. Both match the log.
- Checked the Wexley calendar: 46 shows, longest joined Event Window 12.25 h. The Sept 13 and matinee warnings about R1 are right.
- Checked the nightly close: 23,900 cars x 3.4 min per 1,000 = 81.3 min, finishing 4:21 am. Peak message load 15.8 a second, under the 20 tested. Both right.
- Re-ran the random-arrival check on the Internet drop tab with my own simulation: 0.8%, 2.8% and 33% of nights over five cars at 0, 30 and 60 s. Agrees closely with the typed-in 0.9%, 2.7% and 29%.
- Checked the FULL sign limit against the workbook's own second step: the limit leaves out cars already past the sign.
- Read all four pages of the Exhibit C Word document: the five SOW headings are there, the tables are readable, and there are no penalties or credits.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Entry design volume: the busiest clock quarter-hour in the June log is 229 cars in (Sat June 20, 7:00 to 7:15 pm). With 12% growth that is 256.5 per quarter-hour, about 1,026 an hour, or 205 an hour in each of five lanes: one car every 17.5 s per lane.
   - The work **agrees**
2. Entry time allowance: 85% busy gives an average cycle of at most 14.9 s. At the fall mix (25% LPR, 50% QR, 25% TAP) the non-system time is about 13.3 s: 4.6 s presenting the credential and 5.2 s gate and drive-through from the log, plus 3.5 s move-up from the letter. That leaves about 1.6 s average for the system decision, before any allowance for attendant assists. The old system averages about 3.3 s with assists (3.0 s without), which would put lanes about 93 to 95% busy; the pilot averages 0.63 s at the same mix. Entry standards should average under 1.6 s at the fall mix and sit at or above pilot and 20-message bench results, for example p95 around 1.0 to 2.0 s by type.
   - The work **agrees**
3. Exit time allowance: 1,500 cars in 60 minutes through five lanes is a 12.0 s average cycle, with no 85% factor. Non-system time at 75% LPR and 25% TAP is about 10.0 s (2.4 s presenting, 4.6 s gate and drive-through, 3.0 s move-up), leaving about 2.0 s average across all exits including the card processor. The pilot averages 0.93 s at that mix. The exit tap must be split: 2.31 s average total, 1.71 s of it Corvane, about 0.60 s LaneLink. Subtracting the p95 figures does not give LaneLink's p95.
   - The work **agrees**
4. Reservation sync: 1,244 reservation entries in the log have a purchase time. The shortest gap from purchase to scan is 79 s, none are under 60 s, and 12 (1.0%) are under 2 minutes. A standard of about 60 s or less covers every June buyer; the pilot p99 is 26 s and its maximum 71 s, so it should be a percentile such as 99% within 60 s or tighter.
   - The work **agrees**
5. FULL sign and count: 15 held-back spaces at 1,026 cars an hour fill in about 53 s, so the count and sign must update in under about 50 s. The pilot p99 is 14 s and maximum 41 s, so 30 s at p99 is comfortable.
   - The work **agrees**
6. Uptime in show windows: the calendar has 46 shows. Windows as defined in SOW 4.1, with overlaps merged, total 314.25 hours (18,855 minutes); without merging, 318 hours. Ten minutes for the season is 0.053%, so availability must be about 99.95% in Event Windows (99.9% would allow 18.9 minutes). Outside them about two hours a month is acceptable, roughly 99.7%.
   - The work **agrees**
7. Network loss: five cars of storage at one car per 17.5 s fills an empty entry lane in about 88 s, less if a line is already standing, so lanes must decide on their own well inside that, for example within 30 s. Pilot drills: median 8 s, maximum 14 s. Offline running must last a whole show night: the longest single show window is 8 hours (New Year's Eve), and merged matinee and evening days run 12.25 hours, while the longest pilot drill was 6 hours, so this needs a longer test.
   - The work **agrees**
8. Load and nightly close: the seven garages total 4,850 cars in the busiest hour, 1.35 cars a second, at 9 messages each about 12 messages a second. Standards should be stated at or above that, for example 20 a second, where the bench still holds; at 40 timings degrade. The busiest day is 23,900 transactions, about 74 minutes of close at 3.1 minutes per 1,000 (81 at the 3.4 worst case), inside the 120 minutes from 3:00 to 5:00 am.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
