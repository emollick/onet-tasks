# Build the Listeria isolate search database

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 17706 of [Bioinformatics Technicians](../../../jobs/15-computing-and-math/15-2099.01-bioinformatics-technicians/README.md)

> **O\*NET task:** Develop or maintain applications that process biologically based data into searchable databases for purposes of analysis, calculation, or presentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-2099.01-bioinformatics-technicians/17706-everyday-build-the-listeria-isolate-search-database/README.md). Both were graded in the same way, by different graders.

| What was asked | Build a loader, a SQLite database and a one-file search page so food plants can look up past Listeria isolates by strain, site and sanitizer tolerance genes. |
|:---|:---|
| Employer (invented) | Bellerive Foods Company, Corporate Food Safety Laboratory, St. Louis, MO |
| To hand over | Python loader script, loaded SQLite database and self-contained HTML search page |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **40 minutes**, so 96.3% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistake: 35 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Sullivan <dana.sullivan@bellerivefoods.com>  
> **To:** Caleb Tran <caleb.tran@bellerivefoods.com>  
> **Cc:** Andrea Wood <andrea.wood@bellerivefoods.com>  
> **Date:** Tuesday, March 10, 2026, 10:52 AM  
> **Subject:** Listeria isolate search, need it for Thursday
>
> Caleb,
>
> Between meetings so this is quick. Andrea is showing the plant FSQA managers the Listeria isolate search at 2:00 Thursday and I told her she'd have the real thing, not a mockup. Please build it and have it to both of us by noon Thursday.
>
> Her requirements are in LmDB_requirements.docx. She and Igor already argued through the rules so go with what's written there. You have the isolate log, the MLST and AMRFinder output for LM2601 and LM2602, and Igor's current SNP pairs file.
>
> What I need back:
>
> 1. The loader, as a Python script. It reads the log and the run files, fills the database and builds the search page. Put how to run it in a comment at the top, I don't need a manual.
> 2. The SQLite database (.sqlite) with both runs loaded.
> 3. The search page, one .html file that Andrea can drop on the shared drive and the plants can just open.
>
> LM2603 comes off the sequencer the week of the 23rd and Monique will be the one loading it, so it has to be something she can run without you standing there.
>
> Andrea will probably start with Quincy and their drains, since that's what everyone on the call will ask about. Plain and fast is fine. These people will be on a plant laptop with a projector, so make it readable.
>
> If you notice anything in there Andrea should know before she's in front of that crowd, put a couple of lines in your reply when you send it over.
>
> Running to the 11:00. Thanks
>
> Dana
>
> Dana Sullivan  
> Manager, Microbial Genomics  
> Corporate Food Safety Laboratory, Bellerive Foods Company  
> St. Louis, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LM2601\_amrfinder.tsv](inputs/LM2601_amrfinder.tsv) · table, 89 KB
- [LM2601\_mlst.tsv](inputs/LM2601_mlst.tsv) · table, 13 KB
- [LM2602\_amrfinder.tsv](inputs/LM2602_amrfinder.tsv) · table, 56 KB
- [LM2602\_mlst.tsv](inputs/LM2602_mlst.tsv) · table, 7 KB
- [Listeria\_isolate\_log.xlsx](inputs/Listeria_isolate_log.xlsx) · Excel workbook, 25 KB
- [LmDB\_requirements.docx](inputs/LmDB_requirements.docx) · Word document, 39 KB
- [snp\_pairs\_cumulative.tsv](inputs/snp_pairs_cumulative.tsv) · table, 56 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Listeria\_isolate\_search.html](output/Listeria_isolate_search.html) · web page, 236 KB
- [LmDB.sqlite](output/LmDB.sqlite) · SQLite database, 424 KB
- [lmdb\_load.py](output/lmdb_load.py) · Python code, 50 KB

Listeria\_isolate\_search.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Listeria_isolate_search.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Dana, Andrea,
>
> The loader, the database and the search page are ready for Thursday. Both runs are loaded and both controls typed as ST35. The database has all 210 isolates from the log: 158 are sequenced and 52 are not.
>
> **Andrea, before you're in front of the plants**
> - **Quincy has St. Joseph's strain.** Quincy had no ST5 until 11/17/2025. It now has four ST5 isolates, the latest from 2/9/2026, and all four are QAC Yes.
>   - They are 3 to 11 SNPs from the St. Joseph ST5 isolates, which go back to June 2024. They came from a scale platform, a hose reel (twice) and the slicer 2 drip tray, not from drains.
>   - Opening any of them lists St. Joseph by name. You may want to call both plants before 2:00. SNPs alone don't show how it got there or which way it moved.
> - **Quincy's drains are mostly one strain.** ST121 has turned up in all four drains, from May 2024 to January 2026, and nearly every isolate is QAC Yes.
>   - A smoked turkey log from 7/24/2025 (test and hold, lot destroyed) is 0 SNPs from isolates in Drains 14, 15 and 17. It shows up when you click through.
> - **Same ST doesn't always mean same strain.** Cape Girardeau also has ST121 with QAC Yes, but its closest isolate to Quincy's is 73 SNPs away.
> - **Strains by plant runs slightly low.** It counts assigned STs only, as your rules say. Quincy shows 24 ST121, but BFL-25-0060 from Drain 14 is the same strain with a Novel ST. St. Joseph and Dubuque each have one like it, typed Incomplete.
>
> **For the demo:** I added a "Site or product contains" box, which wasn't in the requirements. Pick Quincy, type "drain", and you get 22 isolates. Two of those are waiting for LM2603 and show as Not sequenced.
>
> **For Monique:** she puts the new files in the folder with the script and database, then runs `python lmdb_load.py`. It ends with a list of anything to check, such as a failed control, samples missing from the log, or an old SNP file. I tested this with a made-up LM2603, including loading it twice. I tested on Python 3.11 and Chrome, but not on the lab PC or in Edge, so please open the page once on a plant laptop before the call.
>
> **For Igor:** the SNP file puts ST5 and ST121 isolates only 65 to 85 SNPs apart. They are different lineages, so I'd expect far more. This doesn't affect the page, which only uses pairs within 20 SNPs, but he should check it.
>
> Files are in output/:
> - lmdb_load.py
> - LmDB.sqlite
> - Listeria_isolate_search.html

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 1 |
| Without it | 15 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The loader, database and search page work and follow the written rules. But Andrea would present to plant managers without the requested warning that one plant's strain is now showing up at another.
  - Write the short cover note Dana asked for, warning Andrea that St. Joseph's sanitizer-tolerant strain has appeared at Quincy four times since November 2025. (12 minutes)
- **15 minutes** (counts). The search page, database and loader work and follow the agreed rules. But Andrea would face the plant managers without being told that a St. Joseph strain is now turning up at Quincy.
  - Write Andrea the requested short note, warning that St. Joseph's persistent strain with sanitizer-tolerance genes has appeared at Quincy four times since November 2025. (15 minutes)
- **35 minutes**. The database, search page and loader work and follow the written rules. But Andrea was not told about the awkward Quincy finding, and a repeat load can wrongly suggest new samples have no close relatives.
  - Write Andrea a few lines warning that St. Joseph's sanitizer-tolerant strain has been found at Quincy four times since November 2025, so she is not surprised in the meeting. (15 minutes)
  - Make the loading script keep warning, on every run, when newly sequenced samples are missing from the genetic-distance file, then test it by loading twice. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The requested few lines on what Andrea should know are missing. Nothing warns her that the St. Joseph ST5 strain, carrying sanitizer-tolerance genes, has been turning up at Quincy since November 2025, the plant she will probably open with. *(missing)*
2. If a new run is loaded twice with an outdated genetic-distance file, the out-of-date warning disappears the second time. The page then says new isolates have no close relatives, when they were never compared. The warning should stay until the file is updated. *(does not work)*

The verdict: The database and search page are accurate, readable and follow the written rules. But the requested heads-up about a St. Joseph strain appearing at Quincy is missing, and reloading a run with an old comparison file can wrongly show new isolates as unrelated.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The loader, database and search page all work, follow the written rules exactly, and one command loads the next run with clear checks. | All three requested pieces work, follow the written data rules correctly, and give plants a fast, readable search page that runs from one file. | The loader and one-file search page follow nearly every written rule, rerun cleanly without doubling, and are fast and readable on a projector. |
| What holds it back | No note warns Andrea that St. Joseph's sanitizer-tolerant strain has been appearing at Quincy, the plant she will probably open with. | No note warns Andrea that St. Joseph's sanitizer-tolerant strain has been appearing at Quincy since November, so she could be surprised in front of plant managers. | No cover note warns Andrea that St. Joseph's sanitizer-tolerant ST5 strain has been turning up at Quincy since November 2025. |
| Why this grade | All three requested files work and the results matched my independent check. The page is readable and ready to demonstrate. It misses top marks because Andrea gets no heads-up about the St. Joseph strain at Quincy. | The loader, database and search page are correct, repeatable and ready to show, beyond what most would build. The missing heads-up about Quincy and a warning that vanishes on reloading are real gaps, but fixable with a short follow-up. | All three requested files work, and the results I checked follow the rules. The missing heads-up could embarrass Andrea, and one warning vanishes on a second load, but the tool is ready for Thursday. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The page, database and loader follow the written rules, and rebuilding from the source files gave the same page. The loader does warn about an old comparison file on first load, and the misquoted range changes nothing.
- **Nothing** (the middle answer). The search page, database and loader follow the written rules, and the counts I checked are right. The loader clearly warns about an old SNP file the first time; losing that on a repeat load is a small gap.
- **20 minutes**. The search page and database are accurate and ready for Thursday's demo. But when the next run is loaded twice with an old distance file, the warning disappears and plants could be told a strain is new.
  - Make the loader keep warning, on every load, about newly sequenced isolates missing from the genetic-distance file, so the page never wrongly says they have no close relatives. (20 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Make the loader check each run's newly sequenced isolates against the SNP file on every load, ignoring repeats, warn until they are covered, and retest by loading twice.
- **40 minutes** (counts). Make the loader remember in the database which new isolates still await SNP data, repeat the warning on every load until it arrives, then test by loading a run twice.
- **40 minutes**. Make the loader remember in the database which runs still await an updated SNP file, repeat the warning until one arrives, and test by loading a run twice.

### Confirmed mistakes

Mistakes that matter:

1. The loader's out-of-date SNP file warning can vanish when a run is loaded a second time. It then prints "Nothing to check", while the page wrongly says new isolates have no close relatives. It should keep warning until they have SNP data. *(does not work)*

Slips that would do no harm:

1. The message says ST5 and ST121 isolates are 65 to 85 SNPs apart. The file shows 65 to 87. The point, that the two lineages look too close, still holds. *(fact or figure)*

The verdict: The database and search page are accurate and ready to show, and the message flags the key finding that St. Joseph's strain is now at Quincy. The main weakness is that reloading a run can silence the warning about an outdated SNP file.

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
| What it does best | All the written rules are applied correctly in a fast, readable page, and Andrea is warned that Quincy now carries St. Joseph's strain. | The search page works as specified, and the message warns Andrea that Quincy now carries St. Joseph's strain before she presents. | A working, readable search page that follows every written rule, with a message warning Andrea that Quincy now carries St. Joseph's strain. |
| What holds it back | If a new run is loaded twice with an old SNP file, the warning can vanish and the page wrongly shows no close relatives. | Loading a run twice with an old SNP file can drop the warning, so new isolates wrongly appear to have no relatives. | The out-of-date SNP file warning can disappear on a second load, leaving new isolates wrongly shown as having no close relatives. |
| Why this grade | All three pieces work and the counts I checked hold up. The page is ready for Thursday, and the message flags what could embarrass Andrea. The loader's fading warning matters only for later runs, in a narrow case. | Everything asked for is there, runs cleanly and follows the written rules. The page is ready to project, and the advance warnings are valuable. The one real fault affects a later reload, not Thursday's demonstration. | Everything asked for works and is ready for Thursday's demo, and the message flags sensitive findings most technicians would miss. The one real fault affects a later reload with an old file, and the first load does warn. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 210 isolate records from the log, mlst and AMRFinder files with separate code. LIMS number, date, plant, zone, species, ST, CC, QAC marker and current run all match the database, with 0 differences.
- Counts: 158 sequenced, 52 not sequenced; QAC Yes 77, No 77, Partial 4. Both controls are ST35 and neither appears on the page. All five \_R2 repeats are current and the earlier results are kept.
- Strains by plant: plant and ST rows, site ID counts, QAC Yes counts and first/last dates agree with the source data (for example Quincy ST121: 24 isolates, 6 sites, 23 Yes).
- Message claims checked: four Quincy ST5 isolates 3 to 11 SNPs from St. Joseph ST5, turkey log 0 SNPs from Drains 14, 15 and 17, Cape Girardeau ST121 at least 73 SNPs from Quincy, 22 Quincy drain isolates with 2 not sequenced. All correct.
- Message claim on ST5 versus ST121 SNP range: stated 65 to 85, the file gives 65 to 87.
- Ran the loader from an empty folder and again on top of itself. Both gave the same page as the one submitted and nothing doubled. It compiles on Python 3.11.
- Ran a made-up LM2603 with repeats, a failed control, a sample missing from the log and an old SNP file. Each was handled or listed. A second load did not double anything, and a missing AMRFinder file stops the load cleanly.
- Opened the page in Chromium at 1366x768: filters, ID and LIMS search, sorting, CSV, isolate detail, related isolates closest first, and strain row click-through all work. No script errors and no outside requests.
- Viewed screenshots of the list, isolate and strains views: readable, nothing overlapping or cut off.

Inspector 2:

- Rebuilt all 210 log records independently (plant, date, zone, site, sample type, ST, QAC) and compared them with v\_isolate in LmDB.sqlite: 0 differences
- Compared the SNP table (2,160 pairs) with the input: identical. Both controls are ST35 and excluded. The 5 \_R2 repeats are current and the earlier results are kept
- Ran the loader from scratch: it reproduced the submitted HTML byte for byte. Reloading both runs doubled nothing
- Ran a made-up LM2603 (repeats, a sample not in the log, a failed control, a missing AMRFinder file): correct warnings and stop
- Ran LM2603 twice with the old SNP file: warned on the first load, said 'Nothing to check' on the second
- Opened the page in Chrome at 1366x768: filters, combinations, sorting, CSV, strain click-through and detail views all work, with no network requests
- Checked the message figures: 158/52 sequenced split, Quincy ST5 (4 isolates, 3 to 11 SNPs), 24 ST121, smoked turkey log at 0 SNPs, 73 SNPs to Cape Girardeau and 22 drain isolates are all right. The ST5/ST121 range is slightly off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 210 isolates in the database, one per log row across the 2024, 2025 and 2026 sheets: 167 L. monocytogenes, 27 L. innocua, 12 L. welshimeri, 4 L. seeligeri. Four LIMS sample numbers each cover two isolates.
   - The work **agrees**
2. After spelling clean-up via the Plants sheet, isolates per plant are STL 47, QCY 44, STJ 34, SGF 32, CGI 27, DBQ 26. Eight collection dates are stored as text (m/d/yy) and must load as real dates.
   - The work **agrees**
3. 158 isolates have a current sequence result. LM2601 has 103 isolates plus control and LM2602 has 60 plus control; five (BFL-24-0005, BFL-24-0024, BFL-24-0076, BFL-25-0028, BFL-25-0044) are in both, so LM2602 is current: ST155, ST121, ST1, ST9 and ST5. Both controls type as ST35 and are excluded. The gene-hit files have 378 and 236 rows including controls.
   - The work **agrees**
4. QAC marker on current results: Yes 77, Partial 4, No 77, Not sequenced 52. The four Partial are BFL-24-0003 (bcrC partial), BFL-24-0043 (qacH partial), BFL-25-0052 (qacH internal stop) and BFL-26-0013 (bcrB without bcrC). BFL-24-0024 is Yes because the re-sequenced assembly has a complete qacH.
   - The work **agrees**
5. Seven isolates have no assigned ST. Novel: BFL-24-0015, BFL-24-0038, BFL-25-0060 (\~ alleles), BFL-25-0033 and BFL-25-0081 (new combination of known alleles). Incomplete: BFL-25-0077, BFL-25-0095.
   - The work **agrees**
6. Strains by plant has 44 plant and ST rows covering 151 isolates. Largest: QCY ST121, 24 isolates, 6 site IDs, 23 QAC Yes, 05/03/2024 to 01/22/2026; STJ ST5, 21 isolates, 6 site IDs, 17 QAC Yes, 06/07/2024 to 02/13/2026; STL ST9, 15 isolates, 5 site IDs, 13 QAC Yes, 02/05/2024 to 04/09/2025.
   - The work **agrees**
7. 866 of the 2,160 listed SNP pairs are within 20 SNPs. The only related pairs across plants (88) join the four Quincy ST5 isolates (BFL-25-0100, BFL-26-0004, BFL-26-0010, BFL-26-0011) to 22 St. Joseph isolates, so the St. Joseph strain has appeared at Quincy since 11/17/2025. Novel isolate BFL-25-0060 is within 20 SNPs of 24 isolates, the Quincy ST121 strain.
   - The work **agrees**
8. Quincy drain sites have 22 isolates: 17 ST121 (16 QAC Yes, 1 Partial), one Novel, one ST9, one ST1 and two not sequenced.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
