# Draw a stratified sample for a staffing survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21825

> **O\*NET task:** Apply sampling techniques to determine groups to be surveyed or use complete enumeration methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the sampling frame from a purchased business list, set sample sizes by stratum, draw main and reserve samples, and prepare the mail file for a statewide survey. |
|:---|:---|
| Employer (invented) | Lolo Peak Research Group, Missoula, MT |
| To hand over | Excel sample workbook with design table, mail shop CSV, and the sampling script |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hospitality-survey** · Tuesday, November 17, 2026
>
> **Janet Yoshida** 8:47 AM  
> Good morning Alejandra! Welcome back, I hope the cabin was lovely. The Council signed off on the sampling plan while you were away, so we're ready for you to draw the sample for the staffing and housing survey. 🎉
>
> **Noah Walsh** 8:51 AM  
> Morning both! The Meridian list is in the folder, along with Willie's do-not-sample list and the file requirements from Northside. They want their file Monday.
>
> **Janet Yoshida** 8:58 AM  
> Thank you Noah! Alejandra, I also put in the plan and the 2024 outcomes by stratum, for the yields. Could I have these from you by Friday?
>
> 1. An Excel workbook with the design table, the frame counts step by step, and the selected establishments, main and reserve, with their stratum, selection probability and weights. The design table goes straight to Nicole Hall at the Council, so please make it one she can read on its own.
> 2. The mail file for Northside, as a .csv.
> 3. The script you drew it with, Python or R, whichever you like. Floyd will rerun it when we write the methods appendix.
>
> **Noah Walsh** 9:03 AM  
> For the .csv, this is drop 1. If any of the names are too long for the label, shorten them however looks sensible to you. I trust your eye more than the press's!
>
> **Janet Yoshida** 9:06 AM  
> Same here. Where we're taking everyone, the margins will come out wider than we'd like, and Nicole knows that. Just show what we expect to get. Thank you so much, it's good to have you back!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2024\_outcomes\_by\_stratum.xlsx](inputs/2024_outcomes_by_stratum.xlsx) · Excel workbook, 6 KB
- [Meridian\_list\_MT\_721-722\_order26-118473.xlsx](inputs/Meridian_list_MT_721-722_order26-118473.xlsx) · Excel workbook, 387 KB
- [Northside\_data\_file\_requirements.pdf](inputs/Northside_data_file_requirements.pdf) · PDF, 3 KB
- [county\_regions.csv](inputs/county_regions.csv) · CSV table, 1 KB
- [do\_not\_sample.xlsx](inputs/do_not_sample.xlsx) · Excel workbook, 7 KB
- [sampling\_plan\_v1.2.docx](inputs/sampling_plan_v1.2.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-2291\_drop1.csv](output/26-2291_drop1.csv) · CSV table, 142 KB
- [draw\_sample.py](output/draw_sample.py) · Python code, 37 KB
- [staffing\_housing\_2026\_sample.xlsx](output/staffing_housing_2026_sample.xlsx) · Excel workbook, 240 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janet, Noah, the sample is drawn. The workbook, the Northside mail file and the script are ready. We mail 1,631 of 3,534 establishments and hold 206 in reserve. With the seed record that uses 1,838 of our 1,900 kits.
>
> **What we expect to get**
> - If the 2024 yields hold, we get about 515 usable completes. That gives margins of ±4.7 points for the state, ±6.0 for lodging and ±5.8 for food and drink.
> - Three strata come out wider than 10 points even though we mail everyone in them:
>   - Lodging with 20 to 49 employees: ±11.7
>   - Lodging with 50 or more: ±16.1
>   - Food and drink with 50 or more: ±12.2
> - The totals of 1,631 mailed and 515 completes match 2024 exactly. That is a coincidence, as the strata differ.
>
> **Frame**
>
> | Step | Removed | Left |
> |---|---|---|
> | Meridian list as delivered | | 3,876 |
> | Out-of-scope industries | 265 | 3,611 |
> | Duplicate phone numbers | 41 | 3,570 |
> | Do-not-sample list | 36 | 3,534 |
>
> The other two businesses on Willie's list are caterers, so they were already out of scope.
>
> **Janet**
> - Please send Nicole only the "Design table" tab, as a one-page PDF. The other tabs name the selected businesses and those that asked not to be contacted.
> - Each main-sample record has two weights: its base weight, and the one that applies if the whole reserve is released.
> - For strata of 50 or more, the plan sets no target. The completes needed are shown there only for comparison.
>
> **Noah**
> - The mail file has 1,632 rows: 601 version L and 1,031 version F, including your seed record as the last line.
> - I shortened 24 names in the mail file and one in the reserve. They are listed side by side on the "Shortened names" tab, so please look them over before Monday.
> - For 73 establishments the list had an out-of-state head office, so I used the street address.
> - Please don't open and re-save the .csv in Excel. It can garble the accented names.
>
> **Floyd**
> - Keep the script in a folder next to `inputs/` and run it with no arguments. It rebuilds both files and overwrites the copies in its own folder.
> - The random seed is 20261117. My rerun gave an identical mail file, even with the Meridian rows shuffled.
> - The starts and intervals are on the "Draw record" tab.
>
> Files are in output/:
> - staffing_housing_2026_sample.xlsx
> - 26-2291_drop1.csv
> - draw_sample.py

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

- **Nothing**. The sample follows the approved plan, the script reproduces the same files when rerun, the mail file meets the printer's rules, and the design table is clear enough for the Council to read alone.
- **Nothing** (counts). The sample follows the approved plan, the script reproduces the mail file exactly, the file meets the printer's rules, and the client's table reads clearly on its own. All three pieces can go out as they are.
- **Nothing**. The sample follows the approved plan, the script rerun reproduces the mail file exactly, the file meets the printer's rules, and the design table can be read on its own by the client.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sample follows the approved plan: the counts, weights and margins hold up, and the mail file meets the printer's rules. Rerunning the script gives the same sample, and the design table is clear enough for the client to read alone. No mistakes found.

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
| What it does best | The draw follows the approved plan exactly, reruns to an identical mail file, and keeps main sample and reserve as proper probability samples. | It follows the sampling plan exactly, and rerunning the script reproduces the mail file byte for byte. | The draw follows every rule of the plan, and rerunning the script reproduces the mail file exactly, ready for Northside. |
| What holds it back | The selected-establishments sheet is wide and prints very small, and the design table's explanatory notes are somewhat dense for a client. | The Council's design table sits in a workbook that also holds business-level selections and refusals, with no note to separate it before sending. | It does not mention that 1,631 mailed and 515 expected replies exactly match the 2024 totals, which a reader could take for a copying error. |
| Why this grade | All three files are ready to use. Counts, sample sizes and margins follow the plan, the mail file meets the printer's rules, the client's table explains itself, and rerunning the script reproduced the mail file exactly. | All three files are ready to use. The counts, sample sizes, weights and margins follow the approved plan, the mail file meets the printer's rules, and the Council's table explains itself in plain words. | Counts, sample sizes, weights and margins follow the plan, and the mail file meets the printer's rules. The client table explains itself in plain words, and extra sheets record the draw, removals and shortened names. Few professionals are this thorough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran cleanly and reproduced the mail file exactly. Counts, exclusions, addresses and weights follow the approved plan, the file meets the printer's rules, and the Council's table reads clearly on its own.
- **Nothing** (counts). The sample follows the approved plan, the counts and margins check out, the mailing file meets the printer's rules, and rerunning the script gives the identical mailing file. The summary table reads clearly on its own.
- **Nothing**. The sample follows the approved plan. Rerunning the script rebuilt an identical mail file, and the counts, weights, margins, exclusions and addresses hold up. The design table reads clearly on its own, so all three files can go out.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sample follows the approved plan. The counts, weights and margins hold up, the mail file meets the printer's rules, and rerunning the script reproduces the mail file exactly. The design table reads clearly on its own, and nothing was found wrong.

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
| What it does best | The sample follows the approved plan exactly, and rerunning the script reproduces the mail file exactly, with every count and weight adding up. | It follows every rule in the sampling plan exactly, and rerunning the script reproduces the mail file byte for byte. | Follows the approved plan exactly, and the script reruns to an identical mail file with every count, weight and margin checking out. |
| What holds it back | The design table for Nicole sits in a workbook with confidential business names, so Janet must export that page herself. | The design table Nicole will read shares a workbook with confidential tabs, so Janet must split it out before sending. | The design table still carries some technical rows and small print that the Council reader must work through. |
| Why this grade | All three files are ready to use. The counts, weights and margins are right, the mail file meets the printer's rules, and the client's table explains itself. Most professionals would leave a slip or thinner documentation. | The counts, margins, weights and mail file all check out, and the script reran identically. The design table explains itself to an outsider, and the covering message tells each person what to do. Few professionals would deliver this cleanly. | All three files are ready to use. The sample follows the plan, the mail file meets the printer's rules, rerunning gives the same result, and the message warns about private tabs and wide margins. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the frame independently from the Meridian list: 3,876 > 3,611 > 3,570 > 3,534. It matches the workbook and the message, as do the 39 duplicate phone groups and the two do-not-sample caterers already out of scope.
- Checked the do-not-sample IDs and names against the list: all match, none was lost as a duplicate, no listed phone number appears under another record, and none is in the sample.
- Compared the eight stratum populations with my own count: all match, including the 25 blank or zero employee counts placed in 1 to 4.
- Checked completes needed, 2024 yields, pieces, the 80 percent take-all rule, 15 percent reserves, weights, expected completes and the stratum, sector and state margins against the plan's rules: all correct.
- Recalculated the workbook in LibreOffice: every formula gives the stored value.
- Ran draw\_sample.py on a clean copy with no arguments: the mail file is byte-identical to the one submitted. It is also identical with the Meridian rows shuffled, as claimed.
- Reviewed the selection method: main and reserve are drawn in one systematic operation with equal probability, and the main sample alone is also equal probability. Weights sum to the stratum populations and the regional spread is close to expected.
- Checked the mail file against Northside's requirements: field order and lengths, five-digit ZIPs, unique IDs, UTF-8 and quoted commas are right, and the seed record is last. It has 1,632 rows, 601 L and 1,031 F.
- Traced all 1,631 mail addresses to the list: the Montana mailing address or the street address is used as the plan says, and 73 out-of-state head offices were replaced.
- Checked the shortened names: 24 in the mail file and 1 in the reserve, all 40 characters or fewer, and all on the Shortened names tab.
- Checked the message's figures (1,631, 206, 1,838 kits, 515 completes, the margins and the match with 2024 totals): all true.
- Looked at the page images of the Design table, the Frame counts and the first page of the Selected tab: the Design table fits one page and is readable, with nothing overlapping or cut off.

Inspector 2:

- Rebuilt the frame independently from the Meridian list: 3,876 > 3,611 > 3,570 > 3,534, with 265, 41 and 36 removed. All match the workbook and message.
- Checked for do-not-sample businesses under another ID, phone, address or similar name. None is left in the frame or among the selected records.
- Recomputed all eight strata (population, completes needed, yield, pieces mailed, reserve, expected completes, margins). They match, with 1,631 main, 206 reserve and 1,838 kits.
- Recomputed sector and state margins with population weights: ±6.0, ±5.8 and ±4.7. They match the table and message.
- Redrew the systematic sample from the starts and intervals on the Draw record tab. Main and reserve IDs match exactly in all five sampled strata.
- Checked probabilities and weights on the Selected tab. They are constant within each stratum, correct for main alone and for main plus reserve, and sum to the population.
- Ran the script as delivered with no arguments. The mail file is byte-identical, and still identical after shuffling the Meridian rows.
- Ran the script with six other seeds. It completed each time, and the shortened-name list covers all 31 over-length names in the frame.
- Checked the mail file against Northside's requirements: field order, lengths, unique six-digit IDs, five-digit ZIPs, UTF-8, quoted commas, and the seed record last. All pass.
- Checked mail file counts: 1,632 rows, 601 L and 1,031 F including the seed. This matches the message.
- Checked every label address against the Montana-mailing-or-street rule: no mismatches. 73 main records use the street address because the head office is out of state, as stated.
- Checked the shortened names: 24 in main and 1 in reserve, all 40 characters or fewer, and all listed on the tab.
- Opened the Design table as a converted PDF and viewed sample page images. The design table fits one page, reads on its own, and flags the three strata wider than 10 points.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Frame: 3,876 list records; 265 out-of-scope NAICS removed leaves 3,611; 41 older duplicate records (39 shared phone numbers, two of them with three records) removed leaves 3,570; 36 of the 38 do-not-sample entries are still present and removed (the other 2 are out-of-scope caterer/mobile food) leaves N = 3,534.
   - The work **agrees**
2. Stratum populations (1-4, 5-19, 20-49, 50+): Lodging 352, 318, 104, 47 (821); Food and drink 748, 1,236, 611, 118 (2,713). 25 in-scope records with blank or zero employees are in the 1-4 strata.
   - The work **agrees**
3. Completes needed, from n0 = 96.04 with the finite population correction, rounded up: Lodging 76, 74, 51; Food and drink 86, 90, 84 (n0/(1+n0/N) gives 50 instead of 51 for Lodging 20-49, with no effect on the mail-out).
   - The work **agrees**
4. Main mail-out: Lodging 245, 205, 104 (all), 47 (all); Food and drink 344, 312, 256, 118 (all); total 1,631 (601 lodging, 1,030 food and drink). Lodging 20-49 is taken whole because 51 / 0.408 = 125 exceeds 80 percent of 104; both 50+ strata are taken whole by design. Yields rounded to two decimals may shift a stratum by a piece or two.
   - The work **agrees**
5. Reserve, 15 percent rounded up, sampled strata only: 37, 31 lodging; 52, 47, 39 food and drink; total 206. Main + reserve + seed = 1,838, inside 1,900 kits.
   - The work **agrees**
6. Base weights N/mailed: Lodging 1.4367, 1.5512, 1, 1; Food and drink 2.1744, 3.9615, 2.3867, 1; main-sample weights sum to 3,534. If the reserve is released: 1.2482, 1.3475, 1.8889, 3.4429, 2.0712, and 1 in the take-all strata.
   - The work **agrees**
7. Expected completes about 517 (Lodging 76, 74, 42, 21; Food and drink 86, 90, 84, 42). Expected margins at 95 percent: just under 10 points in the five sampled strata; 11.6 in Lodging 20-49, 15.8 in Lodging 50+, 12.1 in Food and drink 50+. Weighted: lodging 6.0, food and drink 5.8, state 4.6 points (all small variations by variance formula acceptable).
   - The work **agrees**
8. Mail file 26-2291\_drop1.csv: 1,631 main records plus one seed as last line = 1,632 data rows, eight fields in Northside's order, names at most 40 characters, MT addresses only (street address where the list mailing address is out of state), 6-digit IDs in random order, seed ID starting 99, version L or F by sector. The reserve is not in it. Which establishments are selected depends on the seed.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [21825-everyday](../../../../grader-tests/21825-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
