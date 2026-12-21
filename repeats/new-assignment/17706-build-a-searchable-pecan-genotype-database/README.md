# Build a searchable pecan genotype database

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 17706 of [Bioinformatics Technicians](../../../jobs/15-computing-and-math/15-2099.01-bioinformatics-technicians/README.md)

> **O\*NET task:** Develop or maintain applications that process biologically based data into searchable databases for purposes of analysis, calculation, or presentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-2099.01-bioinformatics-technicians/17706-everyday-build-the-listeria-isolate-search-database/README.md).

| What was asked | Build a small application that loads DNA fragment exports into a searchable database and matches growers' pecan samples to known cultivars. |
|:---|:---|
| Employer (invented) | Ogeechee Orchard Genetics, LLC, Savannah, GA |
| To hand over | Zip file with a working search application and source code, a loaded SQLite database, and a short start-up text file |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **Laboratory Systems** (chat thread)  
> Ogeechee Orchard Genetics, LLC, Savannah, Georgia  
> Monday, January 12, 2026
>
> **Judy Medina, 8:41 AM**  
> Good morning. We are still identifying pecan samples by opening GeneMapper exports and comparing them with the reference trees by eye. Would you please build us an application that loads the exports and the accession log into one searchable database, calls the genotypes, and matches each client sample to our reference cultivars?
>
> Leilani will use the search screen at the front desk, usually with a client on the telephone. It should therefore be plain to read and should not require her to know any SQL.
>
> **Curtis Sandoval, 8:50 AM**  
> Good morning. I have placed the four run exports in the folder: the reference collection from September, and the client runs from October, November and last Thursday. The panel file holds the current bins. SOP-07 sets out how we call and match, and the application should follow it exactly.
>
> **Leilani Ortiz, 8:56 AM**  
> The accession log is current as of Friday afternoon. Order 26-003 is logged but has not been run. I have not yet entered P26-0009, which Curtis has already typed. I shall do so this week.
>
> **Judy Medina, 9:04 AM**  
> Thank you both. The requirements page records what the three of us agreed on Friday.
>
> Please send me one .zip file by the end of Thursday containing:
>
> 1. the application, with its source code;
> 2. the SQLite database, already loaded with all four runs and the log, so that Leilani may begin searching at once;
> 3. a short text file stating how to start the application and how to load a new run.
>
> I shall copy the folder to the front-desk computer on Friday morning. Thank you for your attention to this.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Accession\_Log.xlsx](inputs/Accession_Log.xlsx) · Excel workbook, 100 KB
- [Application\_Requirements.docx](inputs/Application_Requirements.docx) · Word document, 38 KB
- [R0187\_2025-09-16\_genotypes.txt](inputs/R0187_2025-09-16_genotypes.txt) · text, 52 KB
- [R0191\_2025-10-21\_genotypes.txt](inputs/R0191_2025-10-21_genotypes.txt) · text, 45 KB
- [R0194\_2025-11-18\_genotypes.txt](inputs/R0194_2025-11-18_genotypes.txt) · text, 46 KB
- [R0198\_2026-01-08\_genotypes.txt](inputs/R0198_2026-01-08_genotypes.txt) · text, 45 KB
- [SOP-07\_Genotype\_Calling\_and\_Matching.pdf](inputs/SOP-07_Genotype_Calling_and_Matching.pdf) · PDF, 50 KB
- [marker\_panel\_OGC12.csv](inputs/marker_panel_OGC12.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pecan\_Sample\_Search.zip](output/Pecan_Sample_Search.zip) · ZIP archive, 239 KB

Covering note. The graders did not see it.

> The application is ready as one .zip file, with all four runs and the accession log already loaded. It opens as a page in the browser and uses only Python and openpyxl, which the front-desk computer already has. I tested it with Python 3.12 and Chrome, but not on Windows. Please start it once on the front-desk computer on Friday before Leilani relies on it.
>
> To start it, extract the .zip and double-click **Start Pecan Search**. `README.txt` covers starting and loading a new run.
>
> **What is loaded**
>
> The controls were accepted in all four runs. I recalculated every client result separately from the raw exports, and it agreed with the application.
>
> | Reported result | Client samples |
> |---|---|
> | Confirmed | 81 |
> | Identified | 11 |
> | Different cultivar | 9 |
> | Review | 2 |
> | No reference match | 7 |
> | Insufficient data | 4 |
> | Awaiting run (order 26-003) | 8 |
> | Not in log (P26-0009) | 1 |
>
> **For Curtis**
> - **Review:** P25-0446 differs from Western at one marker, and P25-0498 differs from Desirable at one marker. Both await your decision.
> - **Possible new alleles:** three samples with no reference match each have a strong peak about 1 bp from the nearest bin. I left them unscored as "Off bin", as SOP-07 requires:
>   - P25-0419, OGC-023, 239.86 bp
>   - P25-0459, OGC-063, 193.18 bp
>   - P25-0463, OGC-045, 255.10 bp
> - **Conflict:** P25-0427 reads 156/156 in October and 156/158 in November at OGC-042. It is still Confirmed as Cape Fear on its other 10 scored markers.
>
> **For Leilani**
> - P26-0009 matches Curtis (the cultivar). Its reported result will appear once you enter it in the log and load the log.
> - A complete cultivar name finds only that cultivar. "Schley" therefore does not bring in samples received as "Western Schley", which are Western.
>
> **Where SOP-07 is silent, I assumed the following. Please correct any that are wrong.**
> - Cultivars with equal differences are ranked by the number of markers compared, then by name.
> - A run with no PC or NTC well is not accepted.
> - A sample typed only in a run that was not accepted shows "Insufficient data".
> - A Review sample leaves "Cultivar found" blank, so that a near match is not read to a client as a result. The closest cultivar is named on the sample page.
>
> The database stays on the front-desk computer, so Curtis's new runs must be loaded there.
>
> The file is `/work/output/Pecan_Sample_Search.zip`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It loads, matches, searches and prints as asked, and reloading the supplied files reproduced the same results. Some short number searches list extra samples, but never hide the right one; typing all four digits finds it.
- **Nothing** (the middle answer). All results agree with my own separate calculation from the lab's files. Searching, loading and printing work. A few short number searches list extra samples, but the right one is still there, and typing four digits finds it.
- **Nothing**. All four runs and the log are loaded, the results I checked follow the lab's procedure, and the screens and printouts are clear. Some short number searches list extra samples, but the right one still appears.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Change the search so partial accession and order numbers match within the number as written, hyphen included, while full numbers typed without it still work; then test and re-zip.
- **20 minutes** (counts). Change the accession and order search so typed digits must sit together on one side of the hyphen, still accepting full numbers typed without it, then test and re-zip.
- **20 minutes**. Change the accession and order filters so typed digits match only within one side of the hyphen, still accept full numbers typed without it, then test and re-zip.

### Confirmed mistakes

Mistakes that matter:

1. Searching by part of an accession or order number ignores the hyphen, so digits match across it. Typing 504 lists 98 samples instead of only P25-0504, and order 51 lists 106 although no order number contains 51. *(does not work)*

Slips that would do no harm:

1. If a sample's client code is in the log but not yet on the Clients sheet, searching for that code finds nothing, even though the results list shows it. The code alone should be enough. No current sample is affected, and loading gives a warning. *(does not work)*

The verdict: The application loads all four runs correctly, follows the laboratory's matching procedure, and gives right results and clean printed pages. Its main fault is the partial-number search, which can bury the wanted sample among dozens of unrelated ones while a client waits.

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
| What it does best | It follows the laboratory's procedure faithfully; my independent recalculation of all 161 typed profiles agreed with the loaded database. | It follows the lab's written procedure exactly, reloads without duplicates, and gives the front desk a plain search screen and a one-page printable result. | Genotype calls follow the lab's procedure exactly, and every result can be traced back to the exported peak, file and line. |
| What holds it back | Searching by part of an accession or order number ignores the hyphen, so some short entries return about a hundred unrelated samples. | Typing a short part of an accession or order number can return dozens of unrelated samples, because the search ignores the hyphen. | Partial accession and order searches ignore the hyphen, so typing 504 lists 98 samples instead of one. |
| Why this grade | Everything requested is there and working: correct results, safe reloading, a plain search screen and a clean printout. Some short number searches return too many samples, but the wanted one still appears and fuller numbers work. | Everything requested is there and ran when tested, with results that follow the lab's rules. The partial-number search shows extra samples but never hides the right one, and typing four digits or the full number avoids it. | The application runs, its genotype calls matched an independent recalculation, reloading creates no duplicates, and the screens are plain and print well. Some short number searches return too many samples, but the right one still appears. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own SOP-07 calling, matching and probability code from the inputs. All 123 client results, cultivars found, markers scored, compared and different, and '1 in N' figures agree with the supplied database.
- Compared the stored readings with the four exports: all 2,088 lines match on size, height, well, sample name and GQ, with no differences.
- Run controls: all four runs accepted, as I found independently; R0194's NTC peak of 56 RFU is correctly under the limit.
- Working profiles and unscored reasons, including the P25-0427 OGC-042 conflict and repeated samples, agree with mine.
- Supplied unit tests: 11 of 11 pass on Python 3.13.
- Reloaded all inputs: every file reports 'No change', with no duplicates.
- Added P26-0009 to the log: it changes from 'Not in log' to 'Confirmed'. A made-up new run loaded correctly, and it was refused once its NTC reached 150 RFU.
- Cultivar search: accepted alternative names resolve correctly, and 'Schley' does not bring in 'Western Schley'.
- Search by accession, order, client, date, result, run and allele: correct except for short numeric fragments in the accession and order boxes, and client codes missing from the Clients sheet.
- Profile entry: Match, Near match and too-few-markers cases all give the right finding and closest cultivars.
- Printed ten sample pages to PDF in Chrome: letter size, one or two pages each; the pages I viewed were clean and legible.
- Read the .bat file and README: the start and load steps are consistent with the code. I could not run them on Windows.

Inspector 2:

- I wrote my own SOP-07 calling, run-merging, matching and probability code from the inputs. All 123 client results in the supplied database agree on result, cultivar, markers scored, markers different and 1-in-N.
- All working genotypes and unscored reasons (Low signal, Off bin, Multiple peaks, No peak, Conflict) agree with my own calls.
- All 2,088 exported lines, with file, well, sizes and heights, are held exactly as exported. All 168 log rows agree with the workbook.
- Controls: all four runs are correctly accepted. The R0194 NTC peak is 56 RFU, and PC agrees with R-001 in every run.
- Oddly typed names (p25-0419\_B, 'P25-0451 \_A', \_Br and \_Ar repeats) were read as the right accessions.
- Reloading all six files gave 'No change' with no duplicates. A fresh database built from the inputs gives the same results.
- Adding P26-0009 to the log changed it from 'Not in log' to 'Confirmed', Curtis.
- A run with a 200 RFU NTC peak was refused and its samples dropped out of the working profiles.
- Searches by accession, order, client, cultivar with alternative names, result, run, dates and marker/allele gave the expected lists. The .csv export works.
- Searching for a client code that is in the accession log but not on the Clients sheet found nothing.
- Profile entry with ten markers returned the correct near match to Stuart and the five closest cultivars.
- Seven sample pages printed to letter PDF came out at one or two pages. The four I viewed were clean and legible.
- The 11 supplied unit tests pass. The start file and README agree with the application; I read the .bat file but did not run it on Windows.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Load totals: four runs, all with controls accepted. Samples excluding PC/NTC: R0187 46, R0191 40, R0194 42, R0198 40 (2,088 marker rows including controls). Seven accessions were typed in two runs: P25-0408, -0418, -0427, -0441, -0458, -0462, -0476. P26-0009 is the only typed sample not in the log.
   - The work **agrees**
2. Reported results for the 122 logged client samples: Confirmed 81, Different cultivar 9, Identified 11, Review 2, No reference match 7, Insufficient data 4, Awaiting run 8 (P26-0010 to P26-0017). Follows from SOP-07 sections 3 to 7; P26-0009 is listed separately as Not in log (its profile matches Curtis).
   - The work **agrees**
3. Different cultivar: P25-0406 Kiowa (sent as Desirable), P25-0428 Schley (Cape Fear), P25-0432 Shawnee (Oconee), P25-0452 Mohawk (Pawnee), P25-0454 Morrill (Byrd), P25-0475 Desirable (Kiowa), P25-0500 Forkert (Schley), P25-0508 Amling (Excel), P26-0006 Byrd (Morrill).
   - The work **agrees**
4. Review: P25-0446 differs from Western only at OGC-011 (192/192 against 192/202); P25-0498 differs from Desirable only at OGC-058 (196/204 against 196/202).
   - The work **agrees**
5. No reference match: P25-0419, -0420, -0423, -0457, -0459, -0463, -0496. Insufficient data: P25-0462 (7 markers scored), P25-0470 (2, multiple peaks), P25-0488 (7), P25-0507 (6).
   - The work **agrees**
6. P25-0427: OGC-042 is a Conflict (156/156 in R0191, 156/158 in R0194) and OGC-029 is Low signal, leaving 10 scored markers; it is Confirmed as Cape Fear, random match probability about 1 in 3.67e11.
   - The work **agrees**
7. Random match probability with each cultivar counted once: P25-0417 (Stuart, 12 markers) about 1 in 6.82e15; P25-0403 (Desirable, 12 markers) about 1 in 4.34e13; P25-0500 (Forkert) about 1 in 2.21e12. The only unscored reference marker is OGC-051 for Kanza (R-036), low signal.
   - The work **agrees**
8. Search checks: cultivar found = Stuart returns eight client samples (P25-0407, -0408, -0417, -0421, -0422, -0424, -0493, -0499); allele 195 at OGC-063 returns P25-0412, -0413, -0414, -0469 and R-013; 'Western Schley' finds the same samples as 'Western' (P25-0443 to -0446, the last under submitted name).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
