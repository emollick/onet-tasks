# Build the Listeria isolate search database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17706

> **O\*NET task:** Develop or maintain applications that process biologically based data into searchable databases for purposes of analysis, calculation, or presentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a loader, a SQLite database and a one-file search page so food plants can look up past Listeria isolates by strain, site and sanitizer tolerance genes. |
|:---|:---|
| Employer (invented) | Bellerive Foods Company, Corporate Food Safety Laboratory, St. Louis, MO |
| To hand over | Python loader script, loaded SQLite database and self-contained HTML search page |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **35 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 32 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [Listeria\_isolate\_search.html](output/Listeria_isolate_search.html) · web page, 205 KB
- [Listeria\_isolates.sqlite](output/Listeria_isolates.sqlite) · SQLite database, 476 KB
- [load\_listeria.py](output/load_listeria.py) · Python code, 57 KB

Listeria\_isolate\_search.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Listeria_isolate_search.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Dana, Andrea,
>
> The Listeria isolate search is ready for Thursday. Both runs loaded cleanly: 210 isolates, 158 of them sequenced, and both run controls typed as ST35. I checked the results against the source files, and the page works with the network off.
>
> **Andrea, before you're in front of that crowd:**
>
> - **St. Joseph's strain is showing up at Quincy.** Four Quincy ST5 isolates are 3 to 11 SNPs from St. Joseph's ST5 strain, which goes back to June 2024. They were collected 11/17/2025 to 2/9/2026 from the line 3 scale platform, the slicing hose reel (twice) and the slicer 2 drip tray. All four are QAC Yes. Clicking any of them shows St. Joseph on screen, so you may want to talk to both plants first. The data shows a match, not how it moved.
> - **Quincy's drain strain matches a finished product.** The smoked turkey log from 7/24/2025 (BFL-25-0065, lot destroyed) is 0 SNPs from isolates out of Drains 14, 15 and 17. The strain is ST121, seen from May 2024 to January 2026.
> - **Quincy ST121 counts 24 in Strains by plant, but the strain has 25 isolates.** BFL-25-0060 from Drain 14 typed as Novel, so the assigned-STs-only rule leaves it out. The page lists it under the table.
> - **Same ST doesn't always mean same strain.** Cape Girardeau also has ST121, but it is 73 to 82 SNPs from Quincy's.
> - **The two newest Quincy drain isolates show "Not sequenced".** These are Drain 15 on 2/17 and Drain 17 on 2/26, both queued for LM2603.
> - **Every plant sees every plant's full log entry.** As the requirements ask, that includes comments, CAPA numbers and the seven product positives. Please confirm you're comfortable with that before it goes on the shared drive.
>
> **One addition:** I added a "Site or product contains" box, because the listed filters had no way to pull up drains. Choose Quincy and type "drain" to get 22 isolates.
>
> **For Monique:** she keeps the script and database in one folder and adds the new log, SNP file and two LM2603 files. Then she runs `python load_listeria.py` and copies the new page to the shared drive. The steps are at the top of the script. It stops with a plain message if a file is missing or from the wrong run, and it lists anything else that needs checking. She needs Igor's updated SNP file, or the new isolates won't show related isolates.
>
> I tested loading with a made-up LM2603 on Python 3.11, including loading it twice, a failed control and a sample missing from the log. That was on Linux with Chrome, so please open the page once in Edge on a plant laptop and have Monique do one practice load on the lab PC.
>
> Files are in output/:
> - load_listeria.py
> - Listeria_isolates.sqlite
> - Listeria_isolate_search.html

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The loader, database and search page work, and reloading the same runs doubles nothing. But the requested heads-up is missing, so Andrea could be surprised by two sensitive Quincy findings in front of the plant managers.
  - Write Andrea a few lines warning that St. Joseph's long-running strain has appeared at Quincy since November 2025, and that a Quincy turkey product matches Quincy's drain strain. (15 minutes)
- **15 minutes** (counts). The loader, database and search page work and follow the written rules. But nobody has warned Andrea about two sensitive findings she would otherwise discover on screen in front of the plant managers.
  - Write Andrea a few lines warning that St. Joseph's strain has appeared at Quincy since November 2025, and that a Quincy turkey product matches Quincy's drains. (15 minutes)
- **20 minutes**. The loader, database and search page work and follow the written rules. But nothing warns Andrea about two sensitive Quincy findings that she could be caught out by in front of the plant managers.
  - Write Andrea a short warning that St. Joseph's long-running strain has appeared at Quincy since November 2025, and a Quincy turkey product matched Quincy's drain strain. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The requested short note on what Andrea should know is missing. It should warn that St. Joseph's long-running strain has appeared at Quincy since November 2025, and that a Quincy turkey product matches the strain in Quincy's drains. *(missing)*

The verdict: The loader, database and search page work, and every count checked matches the source files. What is missing is the requested heads-up for Andrea, who could meet Quincy's link to St. Joseph's strain unprepared in front of the plant managers.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All three requested pieces work, follow the written rules exactly, and Monique can load the next run with one command and clear warnings. | All three pieces work and follow the written rules, and the one-command loader gives plain warnings that Monique can act on alone. | The loader reruns cleanly, follows every written data rule, and builds a fast, readable search page that works offline. |
| What holds it back | No note warns Andrea that St. Joseph's strain is now at Quincy and that a Quincy turkey product matches the drain strain. | No note warns Andrea that St. Joseph's strain is now at Quincy, or that a Quincy turkey product matches its drains. | No cover note warns Andrea that St. Joseph's strain is now at Quincy or that a Quincy turkey product matches its drain strain. |
| Why this grade | The loader, database and search page are correct and ready for Thursday; my recheck of every strain and sanitizer result matched. But Andrea gets no warning of two sensitive Quincy findings the plant managers could spot live. | The database, loader and search page ran correctly when tested and are ready for Thursday. The missing heads-up could leave Andrea surprised in front of the plants, though the page itself shows both findings. | All three requested files work and follow the rules, and Monique could load the next run alone. The missing heads-up could leave Andrea surprised in front of the plants, though the page does show those matches. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loader ran cleanly, rebuilt the identical page and doubled nothing on a second run. Counts and the main warnings match the data. The remaining faults are small, visible on screen, and would not stop Thursday's demonstration.
- **Nothing** (the middle answer). The database, search page and loader follow the written rules, and a rerun rebuilt the same page. The loose site search shows each result's plant, and the loader flags missing files, so the remaining slips mislead nobody.
- **Nothing**. The loader, database and search page follow the written rules, and rerunning the loader gave an identical page. The Quincy drain demo works as described. The remaining flaws are small, visible on screen or flagged by the loader.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **32 minutes**
  - Change the search rule in the loader script so a typed number matches only a whole number or full site code, then rebuild the page and retest typical searches. (20 minutes)
  - Look up the close matches for the two Dubuque chicken products and the Springfield mozzarella, then add them to Andrea's warning with dates, drains and DNA differences. (12 minutes)
- **35 minutes** (counts)
  - Change the search rule in the loader script so a typed number matches only a whole number, not part of a site code, then rebuild the page and retest common searches. (20 minutes)
  - Check every product positive against its plant's drains, then add the two Dubuque chicken products and the Springfield mozzarella to the message, with dates, drains and DNA differences. (15 minutes)
- **35 minutes**
  - Change the search rule in the loader script so a typed number matches only a whole number, not part of a site code, then rebuild the page and retest searches. (20 minutes)
  - Check every product positive against the DNA-difference file, then add the two Dubuque chicken products and the Springfield mozzarella, with their matching drains, to the message's warning. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. With all plants selected, the site search box matches numbers inside unrelated site codes. Typing "drain 14" returns 16 isolates, 7 of them from a Dubuque drain coded DBQ-014; the right answer is Quincy's 9. Choosing Quincy first avoids it. *(does not work)*
2. The message warns Andrea only that a Quincy product matches its drain strain. Two Dubuque chicken products and a Springfield mozzarella match their own plants' drains almost as closely (0 to 2 DNA differences), and those managers may be on the call. *(missing)*

Slips that would do no harm:

1. The message says the loader stops if a file is missing. Without the SNP file, or with both new run files absent, it finishes and says "LOADED", usually with a note to check. It stops only for a missing log or half a run pair. *(fact or figure)*

The verdict: The database, search page and loader work, and every count checked matches the source files. Two things need attention before the demo: numbered site searches across all plants pull in wrong sites, and the briefing omits product-to-drain matches at Dubuque and Springfield.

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
| What it does best | All three pieces work and follow the written rules, and the message warns Andrea that St. Joseph's strain is now turning up at Quincy. | Every strain type and sanitizer-tolerance flag I recomputed from the source files matched, and the search page covers the full requirements in one offline file. | A working one-command loader and clear offline search page that follow the written data rules, with a sharp warning about St. Joseph's strain appearing at Quincy. |
| What holds it back | The added site box returns wrong extra isolates for "drain 14" across all plants, and product-to-drain matches at Dubuque and Springfield go unmentioned. | The added site search box mixes in another plant's drain when "drain 14" is typed across all plants, and the message omits product-to-drain matches at Dubuque and Springfield. | The added site box returns Dubuque drains when someone types "drain 14" across all plants, and the message omits product matches at Dubuque and Springfield. |
| Why this grade | The loader ran cleanly first time, the page is fast and readable, and the counts I checked hold. Warnings for the presenter are specific and useful. The search-box flaw disappears once a plant is chosen. | The loader runs cleanly and repeats safely, the results match the raw files, and the page is readable and complete. The warnings to Andrea are sharp. The search-box flaw is in an extra and easily avoided. | All three pieces work: I reran the loader, got the same counts, and reloading doubled nothing. The page is readable and complete. The search box flaw is avoidable by choosing the plant first, and the warnings exceed usual practice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt ST, Incomplete/Novel, QAC marker and latest-run choice for all 210 isolates from the raw files: no differences from the database
- Ran the loader on the supplied inputs twice: 210 isolates, 158 sequenced, 2,160 SNP pairs, nothing doubled, and the page is byte-identical to the one submitted
- Database integrity and foreign-key checks are clean. Plant, zone, species and sample type are normalised, the earlier results are kept, and controls are excluded
- Loaded a made-up LM2603 with a re-streak, a sample not in the log, a failed control, a wrong-run AMR file, a missing AMR file, a missing log, a missing database and a missing SNP file: all behaved as documented except the missing-file claim noted below
- Drove the page in Chrome: every filter, sorting on all 10 columns, CSV export, isolate pages, and all 44 strain rows opening a list with the matching count. No script errors and no network requests
- Tried typical phrases in the added 'Site or product contains' box: numbers also match inside site IDs and area names, giving wrong hits
- Checked the message's figures against the SNP file: Quincy ST5 to St. Joseph 3 to 11 SNPs, smoked turkey log 0 SNPs to Drains 14, 15 and 17, Quincy to Cape Girardeau ST121 73 to 82 SNPs, 22 Quincy drain isolates. All correct
- Checked all seven product isolates for matches within 20 SNPs: Dubuque and Springfield products also match their own plants' drains
- Viewed the page at 1366 px and checked widths of 1024 and 1280 px: readable, no sideways overflow

Inspector 2:

- Rebuilt all 210 isolates from the log, MLST and AMRFinder files with separate code: date, plant, site, zone, ST, CC, lineage, serogroup, QAC marker, comments and CAPA all match the database
- Page data: allele calls, gene hits (method, coverage, identity) and related isolates match the inputs for every isolate; no control appears and there are no outside links
- Totals: 210 isolates, 158 sequenced, QAC 77 Yes / 4 Partial / 77 No / 52 Not sequenced, both controls ST35, all confirmed
- Strains by plant: all 44 rows match my own calculation, and clicking each row lists the same number of isolates
- Message facts: four Quincy ST5 isolates 3 to 11 SNPs from St. Joseph, turkey log 0 SNPs from Drains 14, 15 and 17, 24 versus 25 ST121 isolates, Cape Girardeau 73 to 82 SNPs, 22 drain isolates, seven product positives, all confirmed
- Page in offline Chrome at 1366x768: ID and LIMS search, combined filters, sorting on every column, CSV and detail pages work and are readable
- Loader rebuilt from the inputs gives a page identical to the one submitted; a second load doubles nothing
- Mock LM2603: normal load, reload, failed control, sample not in the log, and old SNP file all behaved as required
- Missing or wrong files: one missing run file, a missing log, or an AMRFinder file from LM2602 each stop with a clear message; a missing SNP file, or both run files missing, do not stop the load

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/17706-build-the-listeria-isolate-search-database/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/17706-build-a-searchable-pecan-genotype-database/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
