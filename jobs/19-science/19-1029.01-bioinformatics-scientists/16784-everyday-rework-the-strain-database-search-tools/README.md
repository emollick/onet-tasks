# Rework the strain database search tool's interface

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16784

> **O\*NET task:** Improve user interfaces to bioinformatics software and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redesign the commands, help, messages and result tables of a bacterial strain genome lookup tool from user comments, keeping scheduled jobs working, and update its quick guide. |
|:---|:---|
| Employer (invented) | Nordhem Cultures, Inc., Minneapolis, MN |
| To hand over | Updated Python command-line tool and two-page Word quick guide |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **45 minutes**, so 96.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 42 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket SD-2026-031**  
> **Opened:** Mon 2 Feb 2026 by Amber West, Strain Data, Nordhem Cultures, Inc., Minneapolis  
> **Type:** Change to existing tool  
> **Needed by:** Fri 13 Feb 2026
>
> **Request: make strainq easier to use**
>
> strainq.py is the command-line tool the labs, Quality and Regulatory use to look things up in the strain genome database. The searches are fine. The way you have to ask for them, and what comes back on the screen, is not. People are working from sticky notes, and some have read a blank result the wrong way.
>
> Please rework the interface. I collected comments from users over the winter and marked each one In or Out. Everything marked In should be dealt with in this version. My notes are in the last column.
>
> What has to stay as it is:
>
> - The old options keep working, with the same output. Every call in the svc-strain crontab and in the weekly safety screen script has to produce the same file it does today.
> - Same identity and coverage cutoffs by default, and the same hits for the same cutoffs.
> - One file, Python 3.9, standard library only. Don't change the database.
>
> Please hand over:
>
> 1. `strainq.py`, version 2.0, ready for Randy Castro to put on the server.
> 2. `strainq_quick_guide.docx`, updated to match as SD-G-014 Rev D. Two pages at most. It's for bench people who use this a few times a month, so use examples they would really run.
>
> Attached:
>
> - `strainq.py` (current, v1.6)
> - `strains.db` (copy of the live database)
> - `strainq_comments.xlsx`
> - `putty_log_2026-01-28.txt` (Joyce Chavez and Patricia Jenkins using it, so you can see what they see)
> - `crontab_svc-strain.txt` and `weekly_safety_screen.sh`
> - `strainq_quick_guide.docx` (Rev C, 2021)
>
> Amber

Files that came with it ([all of them as text](inputs-as-text.md)):

- [crontab\_svc-strain.txt](inputs/crontab_svc-strain.txt) · text, 1 KB
- [putty\_log\_2026-01-28.txt](inputs/putty_log_2026-01-28.txt) · text, 7 KB
- [strainq.py](inputs/strainq.py) · Python code, 6 KB
- [strainq\_comments.xlsx](inputs/strainq_comments.xlsx) · Excel workbook, 8 KB
- [strainq\_quick\_guide.docx](inputs/strainq_quick_guide.docx) · Word document, 38 KB
- [strains.db](inputs/strains.db) · SQLite database, 280 KB
- [weekly\_safety\_screen.sh](inputs/weekly_safety_screen.sh) · shell script, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [strainq.py](output/strainq.py) · Python code, 54 KB
- [strainq\_quick\_guide.docx](output/strainq_quick_guide.docx) · Word document, 40 KB

strainq\_quick\_guide.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="strainq_quick_guide.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="strainq_quick_guide.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Amber,
>
> `strainq.py` 2.0 and the quick guide (SD-G-014 Rev D, two pages) are ready. Every comment marked In is dealt with, and the three marked Out are untouched.
>
> **What users will see**
> - **Commands are words:** `list`, `gene`, `amr`, `compare`, `report`, plus `genes` and `species` to look up names. `strainq.py help` covers all of it.
> - **Names are forgiving:** `tetW`, `lacz`, `ND-0427`, `ND427`, `rhamnosus` and `Lactobacillus rhamnosus` all work. A name it doesn't know gets a message, and suggestions where it can, not a blank.
> - **Percent in and out:** if someone types 0.9, it stops and tells them to type 90.
> - **Results explain themselves:** you see hits and strains found, whether the list was cut short, retired strains left out, and strains with no genome.
> - **Patricia's three strains:** ND0645 has 1 hit, ND0633 is "Screened, nothing found", and ND0622 is "NOT SCREENED, no genome in the database".
> - **Excel:** `--out name.csv` saves a file with every value in its own column. For `amr`, each strain screened gets a line.
>
> **Old options**
> - I ran all the crontab commands and the weekly script with 1.6 and 2.0 on your copy of the database. Every file was byte-identical.
> - About 100 other old-style calls also matched, and the new commands found the same hits as the old ones in over 1,300 comparisons.
>
> **Please check**
> 1. **Different AMR cutoffs:** the weekly safety screen uses 80% identity, but the default is 90%. ND0264 has an *erm(B)* match at 84.13%, so it is in the weekly file but not in a default `amr` search. I kept the default and added a note about weaker matches. Quality and Regulatory should agree which cutoff applies to customer letters.
> 2. **"Nothing found" covers only seven resistance genes:** those are the only ones in the database, and the screen lists them. Letters should not claim more than that.
> 3. **Guide date:** I used 13 Feb 2026. Change the footer if you go live on another day.
>
> **For Randy**
> - I had no Python 3.9 here. I ran it on 3.11 and 3.13, and a check of the code against 3.9 found no problems. Please run one or two commands on the server before swapping it in.
> - It replaces the old file in the same place and opens the database read-only.
> - Old-style commands typed at a terminal now show a two-line pointer to the new command. Jobs and redirected output don't get it.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 2 |
| Without it | 30 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The old scheduled commands I ran gave identical output, and the user complaints I tried are fixed. The safety screen separates clean strains from unsequenced ones. The remaining faults are rare or explained on screen, and can wait for a later version.
- **Nothing** (the middle answer). I ran the scheduled commands and the output matched the old version exactly. The main complaints I tried are fixed, and unsequenced strains are clearly flagged. The remaining faults are rare wording gaps, mostly explained on screen.
- **Nothing**. Every scheduled job I ran gave identical output, and the requested improvements I tried work. The remaining faults are rare cases or loose wording; the screen still gives correct results and warns when a list is cut.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Add the coverage figure beside the identity in the message for rejected matches, which the saved file reuses, then check the screen and file for a low-coverage strain. (10 minutes)
  - Make saved resistance screens ignore the line limit and always include every strain, correct the cut-short message and help wording to match, and test with and without a limit. (20 minutes)
- **30 minutes** (counts)
  - Change the one line of code that words a rejected match so it gives coverage beside identity, then check it on screen and in the saved file. (10 minutes)
  - Make the saved resistance screen always include every strain and hit, whatever the line limit, correct the on-screen cut-short message and help to match, and retest. (20 minutes)
- **32 minutes**
  - Show coverage beside identity wherever the screen describes a rejected weaker match, which also corrects the saved file, then check it on strains ND0024 and ND0516. (12 minutes)
  - Make the saved resistance screen ignore the line limit so every strain with resistance genes is kept, correct the on-screen cut-short message to match, and test with a small limit. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In the safety screen of named strains, a resistance match rejected for low coverage shows only its identity, such as "nothing above the cutoffs (weaker: tet(M) 98.96%)" against a 90% cutoff. It should also show the 32.1% coverage. The saved file never explains it. *(missing)*
2. Saving a resistance screen with a line limit drops strains that have resistance genes but keeps the clean ones, though help promises a line for every strain. The screen warns of the cut; the saved file does not. *(does not work)*

Slips that would do no harm:

1. A retired strain that was never sequenced (ND0416) is reported only as retired, with advice to add --retired. Doing that just gives "no genome". The first message should say both. *(reasoning or advice)*
2. The guide explains NOT SCREENED only as having no genome. The tool also prints it for retired strains that do have one, such as ND0570, which carries two resistance genes. The guide should cover both reasons. *(missing)*
3. The guide says to read the lines under the table and count strains from the Found line. When strains are named in a resistance screen, as in its own example, the key lines sit above the table and no Found line appears. *(wording)*

The verdict: The new commands are clear, the scheduled jobs' files are unchanged, and the search results check out. The weak spot is the resistance screen: low-coverage matches look wrongly rejected, and a file saved with a line limit omits strains with resistance genes.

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
| What it does best | Every scheduled job gives identical output, while the new word commands clearly separate clean strains, unsequenced strains and misspelled names. | Every comment marked In is handled, results separate clean, unsequenced and retired strains, and the old calls I ran gave identical output. | Every scheduled job gives identical output, while the new word commands clearly separate clean, unsequenced, retired and misspelled cases. |
| What holds it back | A resistance screen saved with a line limit silently drops strains that carry resistance genes, and low-coverage matches show only their identity. | A resistance screen saved with a line limit silently drops strains with hits, and low-coverage rejections show only the identity figure. | A resistance screen saved with a line limit silently drops strains that carry resistance genes, and weak matches omit their coverage. |
| Why this grade | I ran the crontab and safety-script calls and their output matched the old version exactly. Nearly every user complaint is properly fixed. The saved-file flaw needs an unusual option combination, and the screen warns about it. | Old jobs keep working, and users get plain commands, forgiving names and results that explain themselves, plus a usable two-page guide. The confirmed faults sit in unusual combinations or wording; most professionals would leave more gaps. | I ran it: all scheduled jobs matched the old version exactly, and the user complaints marked In are handled, with plain messages. The faults need unusual option combinations or affect wording. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Scheduled jobs produce identical files, the new commands find the right strains, and clean, unsequenced and retired strains are clearly told apart. The remaining faults are rare wording slips that do not change any result.
- **Nothing** (the middle answer). The old commands I compared gave identical output, the new ones answer the users' complaints, and the guide fits two pages. The remaining faults are unclear wording; none gives a wrong result or hides a weak match in a strain screened.
- **Nothing**. The old jobs produce identical files, the new commands answer the users' complaints, and it runs on the server's Python version. The remaining flaws are unclear wording in rare cases; none gives a wrong search result.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **42 minutes**
  - Reword the per-strain result to show how much of the gene was found beside the match percentage, then check screen and saved file, which share that wording. (12 minutes)
  - Make the species lookup reject leftover words that are not a gene or strain, say the species is unknown and list valid names, then retest every command taking a species. (30 minutes)
- **45 minutes** (counts)
  - Make the one line that words this result show coverage beside identity, saying only 32% of the gene was found, then check screen and saved file for ND0024 and ND0516. (15 minutes)
  - Change how species names are read so a leftover word that is no real gene or strain gives an "unknown species" message with suggestions, then retest valid names in every command. (30 minutes)
- **50 minutes**
  - Reword the per-strain result so weaker matches show how much of the gene was found as well as identity, then check ND0024 and ND0516 on screen and in the saved file. (15 minutes)
  - Make the species lookup reject a leftover word that isn't a real gene or strain, say the species is unknown with suggestions, and retest valid word orders in every command. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In the resistance safety screen, a strain whose match fails only on coverage reads "nothing above the cutoffs (weaker: tet(M) 98.96%)" under a 90% cutoff. It should say only about a third of the gene was found. The saved file has the same gap. *(wording)*
2. If the second word of a species name is misspelled, as in "Streptococcus thermophillus", the program can accept the first word and treat the second as a gene or strain. The user gets an unrelated error instead of being told the species is unknown. *(does not work)*

Slips that would do no harm:

1. The summary can say no left-out retired strain has a gene when one has a match just below the cutoffs, such as ND0561 with aph(3')-IIIa at 88.72%. It should say none above the cutoffs, or count the weak match. *(wording)*
2. The guide explains NOT SCREENED only as having no genome to check. The program also prints it for retired strains that do have a genome, such as ND0570. The screen itself gives the right reason. *(missing)*

The verdict: The new commands work, give correct results and leave every scheduled job's output file unchanged. The main flaw is in the safety screen, which hides why some strong-looking resistance matches were not counted; misspelled two-word species names can also bring up confusing errors.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Scheduled jobs give byte-identical files, while new commands clearly separate clean strains, unsequenced strains and retired strains. | Old jobs produce identical files, while new screens clearly separate clean strains, strains never sequenced and retired strains left out. | Scheduled jobs produce identical files, while new word commands clearly separate "screened, nothing found" from "not screened, no genome". |
| What holds it back | The safety screen shows a weak match's identity but not its low coverage, so a partial gene at 98.96% looks puzzling under a 90% cutoff. | A resistance match that fails only on coverage is shown with just its high identity, so the safety screen line looks contradictory. | In the resistance screen, a match failing only on coverage shows just its high identity, which looks contradictory and could puzzle Quality or Regulatory. |
| Why this grade | Every comment marked In is handled, and old job files matched exactly when I reran them. The guide is practical and fits two pages. The confirmed faults touch few cases and don't change which strains count as hits. | I reran the scheduled jobs and outputs matched exactly. The user comments I tried are properly handled, and the guide fits two pages. The confusing weak-match line and one misspelling error are small, quick fixes. | Every requested change works when run, old jobs give identical files, and the two-page guide is practical. The confusing partial-match wording touches few strains, and misspelled species names still stop safely. Most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the crontab calls and over 100 other old-style calls (-m 1 to -m 5, all species, -o 0/1/2) in v1.6 and v2.0 on the supplied database: every valid -m call gave byte-identical stdout
- Ran weekly\_safety\_screen.sh with both versions: all output files identical
- Compared new `gene` with old -m 2 in 600 cases (all 50 genes, 3 species scopes, 4 cutoff pairs): same hits every time
- Compared new `amr` with old -m 5 for every species at 3 cutoff pairs, with and without retired: same hits, and the CSV has one or more lines for every strain in scope
- Checked the width of the default screens for every gene, species and strain report, 30 random compares and all help pages: nothing over 79 columns and no tracebacks
- Worked through the In comments: name forms, lacz/tetW/aph3IIIa, 0.9 as percent, cut-short notice, retired count, no-genome strains, differing-only compare, CSV quoting and blanks. All are dealt with
- ND0645/ND0633/ND0622 screen and ND0061 v ND0454 (4 of 50 genes differ) match the database, the message and the guide sample
- Screened strains whose AMR match fails on coverage, not identity (ND0516, ND0024): the per-strain result text is misleading
- Tried misspelled two-word species names: the error message is wrong for some genera
- Quick guide: two pages, Rev D, all 11 species correct, every example command runs, page images are legible

Inspector 2:

- Old options: all crontab commands, the weekly script and about 18 other -m calls were run on v1.6 and v2.0 with the same database. Standard output and exit codes matched; the only difference was -m 1 -h, which used to crash and now prints help.
- New against old hits: all 50 genes at 3 cutoff pairs, with and without retired strains, the AMR screen for all 11 species, and about 260 pairwise compares. No mismatch.
- In comments: word commands, tetW, lacz, ND-0427, ND427, old species names, 0.9 refused, percent output, CUT SHORT note, hit and strain counts, retired count, and no-genome handling in amr, compare and report all work.
- Width: list, amr, compare, help, every strain report and a sample gene search for each species fit an 80-column window.
- CSV output: commas in the source are quoted, empty cells are blank, and the amr file has a line for each named strain.
- Python 3.9 (through uv): an amr command ran without error.
- Quick guide: two pages, Rev D, every example runs, the sample screen matches real output, and the species table matches the database.
- AMR results for strains whose only match fails on coverage (ND0024, ND0516): the message shows only an identity figure that is above the cutoff.
- Retired count line checked against weak matches in retired strains: ND0561 is missed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Old calls unchanged to the byte. MD5 of v1.6 output on the supplied database: strain\_list.tsv 5e8f22d25bdfdd46649a20a911ab68ed (267 lines); sthe\_cas9.tsv 2830306855f4895671fed18fe40e235b (66 lines; its options start with -t, not -m); citP.csv b8cb0bab8d1e3fecd839143b57694304 (14); panel\_compare.tsv 66f492d89b1dcef1d19e00129eec6a41 (51); ref\_ND0086.txt a5a13755b7112d80c032d4c47a515b1f (16); ref\_ND0244.txt aca156213dc905c9b1dafbf5675757dc (12). weekly\_safety\_screen.sh must also run and give the same files (species 1: 9 plasmid hits, species 8: 2, all others 0).
   - The work **agrees**
2. cas9 in S. thermophilus at the default 90% identity / 60% coverage: 65 hits in 46 strains, with 11 retired strains (17 hits) left out. v1.6 stops at 50 rows without saying so; the new version must state totals and any cut.
   - The work **agrees**
3. erm(B) in S. thermophilus at defaults: 2 strains shown, 1 retired strain (ND0570) left out and reported as such. Typing ermB, tetW or aph3IIIa in any case can be matched safely: all 50 gene names stay unique once case and punctuation are ignored.
   - The work **agrees**
4. Safety screen of ND0645, ND0633, ND0622: ND0645 has tet(S), 99.66% identity, 100% coverage, on a plasmid; ND0633 was screened with nothing found; ND0622 has no genome and was not screened. The three outcomes must be clearly different on screen.
   - The work **agrees**
5. Safety screen of S. thermophilus at defaults: 54 strains not retired, 53 with a genome, 7 with a hit, 46 with none, 1 without a genome (ND0598).
   - The work **agrees**
6. Compare ND0061 with ND0454: 4 of 50 genes differ (abiD1, hsdR and pepX only in ND0454; abiK only in ND0061). Compare ND0633 with ND0622 must say ND0622 has no genome rather than show it as lacking every gene.
   - The work **agrees**
7. Species accepted by current or old name: Lactobacillus rhamnosus and Lacticaseibacillus rhamnosus both give code 7, 12 strains not retired plus 4 retired. ND-0427, ND427 and nd0427 all resolve to ND0427.
   - The work **agrees**
8. Comments 1 to 16 and 20 are In and 17, 18 and 19 (web page, spacer search, source correction) are Out. Identity and coverage are typed and shown in percent, and a typed 0.9 is refused or queried, not run as 0.9%. Default tables fit 80 columns, and CSV output quotes sources containing commas and leaves missing values empty.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
