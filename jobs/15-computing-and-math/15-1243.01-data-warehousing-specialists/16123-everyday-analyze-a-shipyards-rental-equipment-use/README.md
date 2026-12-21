# Analyze a shipyard's rental equipment use

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16123

> **O\*NET task:** Perform system analysis, data analysis or programming, using a variety of computer languages and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what rented equipment a Mobile shipyard paid for, used and left idle over six months, and how many machines it needs if areas share. |
|:---|:---|
| Employer (invented) | Causeway Equipment Rental, Inc., Mobile, AL (for its customer Blakeley Marine Fabrication) |
| To hand over | Excel workbook and the rerunnable SQL or Python script behind it |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Powell, Blakeley Marine Fabrication  
> **To:** Emma Drummond <emma.drummond@causewayequiprental.com>  
> **Cc:** Bryan Wheeler <bryan.wheeler@causewayequiprental.com>  
> **Date:** Tuesday, August 11, 2026, 7:52 AM  
> **Subject:** our rental numbers for the review (and the lifts!)
>
> Hi Emma,
>
> Bryan says you're the one who can make sense of your warehouse. He's put our account, February through July, in the folder with your data notes.
>
> Our rental review is Thursday the 20th with Paul Silva, who runs operations here. Paul is sure we're paying for lifts that just sit. He may be right!
>
> Could you make me one Excel workbook I can put up on the screen? I need:
>
> - What we had on rent and the rent we paid, by area, type and month. Rent only, not delivery and fuel and all that. By type I mean your rental class, since a 19-foot scissor is no help when you need a 33.
> - How much of it got used. If it ran half an hour or more that day, we used it. Less than that is somebody moving it out of the way. Working days only please. My file has our calendar and which of your job sites go with which area (we renamed a couple, sorry).
> - The most of each type we ever had running on the same day, next to the most we had on rent, for each area and for the whole yard. If the areas shared, how many would we really need? Paul will ask that first.
> - Every time a machine sat 10 or more working days in a row: which one, where, the dates, and the rent we paid while it sat. Mark the ones still on rent and still sitting as of July 31 so I can call them off.
>
> Please put the answers up front in plain words, because Paul won't go past the first page.
>
> Oh, and Bryan would like the script you use too, SQL or Python, either's fine. We'll want this again in January and he'd rather just rerun it.
>
> Friday would be wonderful. Thank you!!
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Blakeley\_areas\_and\_calendar.xlsx](inputs/Blakeley_areas_and_calendar.xlsx) · Excel workbook, 7 KB
- [Rental\_mart\_data\_notes.docx](inputs/Rental_mart_data_notes.docx) · Word document, 38 KB
- [dim\_equipment.csv](inputs/dim_equipment.csv) · CSV table, 9 KB
- [dim\_ship\_to.csv](inputs/dim_ship_to.csv) · CSV table, 1 KB
- [extract\_manifest.txt](inputs/extract_manifest.txt) · text, 1 KB
- [fact\_invoice\_line.csv](inputs/fact_invoice_line.csv) · CSV table, 140 KB
- [fact\_rental\_line.csv](inputs/fact_rental_line.csv) · CSV table, 7 KB
- [fact\_telematics\_day.csv](inputs/fact_telematics_day.csv) · CSV table, 503 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Blakeley\_rental\_review\_Feb-Jul\_2026.xlsx](output/Blakeley_rental_review_Feb-Jul_2026.xlsx) · Excel workbook, 90 KB
- [rental\_review.py](output/rental_review.py) · Python code, 49 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Margaret,
>
> Your workbook is ready, and the first page has the answers for Paul. The script is attached for Bryan.
>
> **Please look at the sitting machines before Thursday.** Seven machines were still on rent and still sitting on July 31, six of them in North Yard. They cost \$7,137 every 28 days. If all seven are still sitting, calling them off by Friday the 14th instead of at the review on the 20th should save about \$2,469. I worked that out from how your other returns were billed, so Bryan, please confirm it.
>
> - **Is Paul right?** Partly. Machines sat 10 or more working days in a row 28 times, at a cost of \$25,107. That is about 5% of the \$516,216 you paid in rent. Lifts were 22 of the 28.
> - **How much got used?** Machines ran on 68% of working days. North Yard fell from 81% in March to 29% in July as the work moved to Dry Dock. The 19-foot scissors were used least, at 56%.
> - **What if the areas shared?** You would need 13 of the 19-foot scissors instead of 18. You'd also need one fewer 60-foot boom and one or two fewer welders. Nothing else changes. These counts have no spares in them.
>
> **What I can't tell you**
> - **Unit 1911849**, the 45-foot boom at Blast/Paint, hasn't reported since July 5. It may be working or sitting, so please have someone look at it. It costs \$1,890 every 28 days.
> - **The blowers and dehumidifiers** have no meters. Their rent is included (\$37,720), but not their use.
> - **Six other machines** stopped reporting for a while. I left those days out of the percent used. Their hour meters show they were running, so I didn't count them as sitting.
>
> **How I counted**
> - Rent is what we billed you, less credits. I didn't check payments.
> - Bills that cross February 1 or July 31 are split by day.
> - Our data was pulled August 3, so I can't see anything you've called off since.
>
> Bryan, the steps for January are at the top of the script. You'll need a new data pull and Margaret's closed days for the new months.
>
> Emma
>
> Files are in output/:
> - Blakeley_rental_review_Feb-Jul_2026.xlsx
> - rental_review.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | 13 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every question is answered, the rent matches the invoices, and the idle machines to call off are listed up front. The loose sentence explains its own basis, and the January command in the script doesn't need the missing folder.
- **13 minutes** (counts). The rent, usage and idle-machine figures hold up and the first page answers Paul's questions. But one sentence there wrongly tells him no area had machines to spare, and the script crashes when run as instructed.
  - Reword the front-page sentence saying no area could have done with fewer machines: limit it to each area's busiest day and to metered types, in workbook and script. (8 minutes)
  - Make the script create its output folder, or save beside itself, then test it from a fresh copy so Bryan can rerun it in January. (5 minutes)
- **13 minutes**. The rent, usage, sharing and sitting figures hold up and answer every question asked. One front-page sentence could mislead Paul, who reads only that page, and the script crashes when run as its instructions say.
  - Reword the front-page claim that no area could have done with fewer machines: say it holds only on each area's busiest day, and leave out unmetered blowers and dehumidifiers. (8 minutes)
  - Make the script create its output folder, so the printed run command produces the workbook instead of crashing, then run it once to check. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front page says no area could have done with fewer machines. That holds only at each area's busiest moment. In July, North Yard had five 19-foot scissor lifts and never ran more than three. The claim also covers blowers and dehumidifiers, which have no meters. *(reasoning or advice)*
2. The script's printed run command, and its default setting, save to an "output" folder that the script neither creates nor mentions. On a fresh copy it crashes at the end and produces no workbook, though Bryan wanted something he could simply rerun. *(does not work)*

Slips that would do no harm:

1. The front-page headline "Little changes for other types" is fixed text in the script. It is fair for February to July, but a rerun on other dates can print it above a table showing larger drops. It should depend on the results. *(does not work)*

The verdict: The rent, use, peak and idle-machine figures are all correct, and the front page is clear. But one front-page sentence wrongly tells Paul no area could have managed with fewer machines, and the script's printed command crashes unless an output folder already exists.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The numbers tie to the invoices, and the first page answers Paul's questions directly, naming the seven machines to call off and what waiting costs. | Rent reconciles to the invoices, and the front page names the seven machines to call off, with what waiting would cost. | The front page answers Paul's questions with checked figures, naming seven machines to call off and showing 13 shared 19-foot lifts would do instead of 18. |
| What holds it back | The front page wrongly suggests no area had spare machines, and the script's own run command crashes unless someone first creates an output folder. | The front page overstates that no area could have managed with fewer machines, and the script's printed run command fails without an existing output folder. | The front page wrongly suggests no area had machines to spare, and the script's own printed command crashes unless someone first creates an output folder. |
| Why this grade | Every question is answered with figures that reconcile, and silent meters, swaps and renamed sites are handled correctly. One overstated sentence and a missing folder are quick fixes; most professionals would leave bigger gaps. | Every question is answered with figures that tie to the invoices, and silent meters and renamed sites are handled properly. One overbroad sentence and a missing-folder crash are quick fixes that leave the numbers sound. | Rent matches the invoices, and swaps, renamed sites and silent meters are handled properly. Margaret can use it Thursday. One overstated front-page sentence and a script that fails on first run are quick fixes, but real ones. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The rent matches the invoices, all four questions are answered up front, and the script reran with the same figures. The known faults change no decision now; the swap-date one touches only an optional January extra.
- **Nothing** (the middle answer). Rent and running counts matched my recheck, and the script reproduced the workbook exactly. The front page answers Paul's questions. The known faults touch only an optional January side calculation, slightly broad wording and an easily created folder.
- **Nothing**. Every question is answered, the rent matches the invoices and the script reruns to the same totals. The front page already says blowers and dehumidifiers can't be judged, and the script slips don't affect this review's figures.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make the script count billing cycles from the first machine's start date on each contract line, then rerun it, checking swapped machines against actual bills and that \$2,469 stays unchanged.
- **20 minutes** (counts). Make the script count each 28-day cycle from the contract line's original start or its billed invoice periods, then test it on a swapped machine and confirm \$2,469 still comes out.
- **20 minutes**. Make the script count 28-day bills from the contract line's original billing start, not the replacement's arrival, then rerun it and test a swapped machine against its actual invoices.

### Confirmed mistakes

Mistakes that matter:

1. For a machine that replaced another, the script starts the 28-day billing cycle on the swap date. Billing actually follows the original machine's start date. A January rerun could show wrong next-bill dates and savings; this report's \$2,469 is unaffected. *(does not work)*

Slips that would do no harm:

1. The front page and message say sharing would cut only three machine types and nothing else changes. Blowers and dehumidifiers have no meters, so nobody can know that for them; the claim should cover metered types only. *(reasoning or advice)*
2. The script's documented command saves into a folder called output but never creates it. If the folder is missing, the script crashes at the end. The January command saves elsewhere and works. *(does not work)*

The verdict: The workbook answers every question correctly, with plain answers up front and rent that matches the invoices. The main fault is in the rerun script, which can miscalculate call-off savings for swapped-in machines; this report's figures are not affected.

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
| What it does best | The first page answers Paul's questions in plain words, names the seven machines to call off, and ties rent back to the invoices. | The first page answers Paul's questions in plain words, names seven machines to call off, and rests on rent that matches the invoices. | The first page answers Paul's questions in plain words, with rent reconciled to the invoices and seven named machines ready to call off. |
| What holds it back | The script bills swapped machines from the swap date, so January's next-bill dates and call-off savings could be wrong. | For swapped machines, the script starts the billing cycle on the wrong date, so January's call-off savings could be wrong. | For swapped machines, the script restarts the billing cycle on the swap date, so a January rerun could misstate call-off savings. |
| Why this grade | Everything asked for is there, the reported figures hold up, and silent meters, swaps and renamed sites are handled properly. The script's billing-date fault affects only an optional extra in future runs, not this review. | Every question is answered correctly, with silent meters, renamed sites and part-month bills handled properly. It adds a useful call-off deadline. The billing-date flaw affects only a future rerun's extra table, not this report. | Every question is answered, the rent matches the invoices, and the script reruns cleanly. It handles renamed sites, swaps and silent meters, which many would miss. The billing-date flaw touches only an extra, and only in future runs. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt rent by day from the raw files: \$516,216.22 in total, and every area, type and month figure matches the Rent page
- Rebuilt percent used on 148 working days: 6,504 of 9,584 reported days (68%), and area and type day counts match the Used page
- Rebuilt most on rent and most running, by area and whole yard: all match, including 13 of 18 for the 19 ft scissors and 6 of 7 for the 60 ft booms
- Rebuilt every stretch of 10 or more working days: the same 28 sits, \$25,107.46, with 7 still sitting on July 31 costing \$9,145
- Checked the meter outages: 7 units and 68 working days; six show hours gained while silent and 1911849 has nothing after July 5, as stated
- Checked the \$2,469 call-off figure for the seven units: correct for this extract, because none of the seven is a swapped-in unit
- Recalculated every workbook formula in LibreOffice: no differences from the stored values
- Reran the script on the inputs: it reproduces the submitted workbook cell for cell
- Ran the script on data shifted to August through January: it runs and the totals reconcile
- Ran the script with two swapped-in units made idle at the end of July: the call-off table came out wrong for both
- Ran the script from a folder with no output subfolder: it crashes when saving
- Looked at the page images for the Answers, Rent, Used, Most at once, Sitting and Notes pages: readable, with no overlaps

Inspector 2:

- Rebuilt rent by day from the RENT rows independently: \$516,216.22 in range. Area, type and month totals match the Rent page.
- Rebuilt utilisation from telematics and the calendar: 6,504 of 9,584 reported working days, 67.9%, with 68 silent working days. Area, month and type percentages match.
- Rebuilt same-day peaks for on rent and running, by area and for the whole yard. All match, including 19 ft scissors 13 vs 18, 60 ft booms 6 vs 7, and welders 9 to 10 vs 11.
- Rebuilt the idle spells: 28 spells, \$25,107.47, 7 still sitting on July 31. Units, dates, day counts and rent match. Bridging silent days or ignoring Sunday runs changes nothing.
- Checked the call-off comparison by hand for the four machines with extra cost (2011211, 1912719, 2210362, 2414500). The \$2,469 total holds.
- Checked the silent-meter list and hour-meter movement: 7 units. Unit 1911849 last reported July 5. No meter mismatches elsewhere.
- Recalculated the workbook in LibreOffice: every number matches the stored value, with no errors.
- Reran the script with the documented dates: it reproduces the submitted workbook cell for cell when the output folder exists.
- Ran the script on shorter date ranges and on data shifted to August to December with call-off dates: it completes and the wording adapts.
- Ran the script with its default output path in a clean folder: it crashes because output/ does not exist.
- Viewed the page images for Answers, Rent, Used, Most at once, Sitting and Notes: no unreadable or overlapping content that matters.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rent for Feb 1 to Jul 31, 2026 is \$516,216.22 over 13,572 unit-days on rent, from RENT rows (credits included) spread by day, with swapped units matched by date. Not the \$585,367.11 control total, which includes whole cycles outside the range. By month: Feb 51,696.14; Mar 72,132.21; Apr 80,593.11; May 103,257.95; Jun 106,788.60; Jul 101,748.20.
   - The work **agrees**
2. Rent by area, grouping sites 001+003 as North Yard and 002+007 as South Yard: North Yard \$168,253.93; Dry Dock \$139,690.64; South Yard \$120,594.39; Blast & Paint \$87,677.25.
   - The work **agrees**
3. Use on working days (148 days, 0.5 hour or more, metered units, no-report days left out) is 6,504 of 9,584 reported days = 67.9%. Scissor lifts 58.0% (19 ft 56.1%, 26 ft 58.7%, 33 ft 67.5%); boom lifts 76.8%; light towers 58.5%. By area: Blast & Paint 73.4%, Dry Dock 72.1%, South Yard 65.9%, North Yard 64.9%.
   - The work **agrees**
4. Whole-yard peak running on one day against peak on rent: 19 ft scissor 13 of 18 (area running peaks add to 19; 14 still on rent Jul 31); 26 ft scissor 8 of 8; 33 ft scissor 4/4; 45 ft boom 9/9; 60 ft boom 6/7; 80 ft boom 3/3; 5K forklift 5/5; telehandler 4/4; 185 compressor 5/5; 375 compressor 4/4; welder 9/11; light tower 6/6. Blowers (14) and dehumidifiers (2) are not metered.
   - The work **agrees**
5. If areas shared, the most needed on any one day is the whole-yard running peak. The sums of the area running peaks are 19, 10, 5, 10, 8, 4, 5, 5, 6, 4, 12 and 7 in the same class order, so the 19 ft scissor has by far the most room (13 against 19), followed by welders (9 against 12).
   - The work **agrees**
6. There are 28 idle stretches of 10 or more working days, on 26 units, totaling 606 working days and \$25,107.47 of rent from first through last idle day. Scissor lifts are 19 of the 28 but only \$9,600.76; three boom lift stretches cost \$10,126.78. So Paul is right about scissor lifts by count, but booms cost more.
   - The work **agrees**
7. Seven units were still on rent and still sitting on Jul 31, at \$9,145.03 so far and \$7,137 per 4 weeks at contract rates: 1710122, 2210362 and 2210101 (19 ft scissor), 1710292 (26 ft scissor), 2011211 (60 ft boom), 1912719 (telehandler), all North Yard; and 2414500 (welder, South Yard).
   - The work **agrees**
8. Seven metered units have no-report days (68 working days): 1711378, 1813354, 1911849, 2011178, 2014467, 2112938, 2213727. Unit 1911849 (45 ft boom, Blast & Paint) has been silent since Jul 6 and is still on rent, so its use is unknown and it should not be listed as idle.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
