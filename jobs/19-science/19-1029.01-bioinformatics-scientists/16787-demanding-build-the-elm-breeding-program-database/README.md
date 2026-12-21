# Build the elm breeding program database

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16787

> **O\*NET task:** Develop data models and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a small elm nonprofit's spreadsheets, trial results, DNA data and agreements into one database, a partner copy and a board memo answering four questions. |
|:---|:---|
| Employer (invented) | Potomac Elm Trust, Washington, DC |
| To hand over | Two SQLite databases, the build script, and a Word memo of up to four pages |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 50) |
| Left for a person after the AI | **1 hour 40 minutes**, so 96.3% of a person's time is saved (three judges: 70 minutes, 1 hour 40 minutes, 2 hours) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Rice <jeanette@potomacelm.org>  
> **To:** Yuki Drummond <yuki@potomacelm.org>  
> **Date:** Tuesday, October 13, 2026, 7:48 AM  
> **Subject:** the elm database, finally
>
> Morning Yuki,
>
> I promised the board we'd be off Tyler's spreadsheets by their meeting on the 29th, so here we go. I'd like one real database for the Trust: the trees, where they came from, crosses, moves, removals, Silvia's trials, the DNA results from both labs, and the co-op agreements. Everything in the files should end up in there, including the dead trees. We will want all of it one day. SQLite is fine, you said that's easiest for seven people and no server.
>
> The files are attached. George exported his on Friday, the trials are Silvia's, the rest came out of my drawer and the labs.
>
> Four things people keep asking me. Please answer them, and save each one as a view so we can just look next year:
>
> 1. How many living trees did we have at each site on December 31, 2023 (when the Fund's grant began), and how many on September 30, 2026?
> 2. How many genetically different elms are alive in the clone collection as of September 30? Cultivars, survivors and the co-op selections. Leave out cross seedlings and Silvia's control seedlings.
> 3. Which clones meet the tolerant standard in the SOP? Show me ramets, trial years and average for each.
> 4. Which trees in the Kenilworth container yard can we properly hand over to the city for street planting next spring? Count and tag numbers, as of September 30. George will load the truck from your list. (Is it me or did that yard double in size?)
>
> What I need back:
>
> - **elms.sqlite**, the database
> - **elms_partner.sqlite**, a copy I can send to Yolanda Kowalski at the Tidewater Canopy Fund. She wants to pass it around to the other elm groups
> - the script or scripts that build both from these files with one command, so it isn't all in your head (Python or SQL, whatever you like)
> - a **Word memo**, four pages at most, that I can take to the board: a diagram of how the tables fit together, the four answers, the calls you had to make, and anything George, Silvia or I need to go and sort out
>
> Keep the memo in plain English, please. Two of the board are tree people and one is a retired judge.
>
> I'm at the Fund all day tomorrow and then in Vermont, so just use your judgment and write down what you decided.
>
> Thank you!! There is leftover cake in the fridge.
>
> Jeanette

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BlueHeron\_run\_report.pdf](inputs/BlueHeron_run_report.pdf) · PDF, 3 KB
- [DED\_trials\_2019-2025.xlsx](inputs/DED_trials_2019-2025.xlsx) · Excel workbook, 20 KB
- [MTA\_2003\_Shenandoah.pdf](inputs/MTA_2003_Shenandoah.pdf) · PDF, 4 KB
- [MTA\_2021\_Champlain.pdf](inputs/MTA_2021_Champlain.pdf) · PDF, 3 KB
- [PET\_nursery\_workbook.xlsx](inputs/PET_nursery_workbook.xlsx) · Excel workbook, 57 KB
- [RE\_nursery\_records.eml](inputs/RE_nursery_records.eml) · email, 1 KB
- [SOP-07\_DED\_inoculation\_v2.docx](inputs/SOP-07_DED_inoculation_v2.docx) · Word document, 37 KB
- [SV-02\_release.eml](inputs/SV-02_release.eml) · email, 1 KB
- [dna\_samples.csv](inputs/dna_samples.csv) · CSV table, 24 KB
- [removals\_log.csv](inputs/removals_log.csv) · CSV table, 13 KB
- [ssr\_blueheron\_2022-2026.txt](inputs/ssr_blueheron_2022-2026.txt) · text, 265 KB
- [ssr\_patuxent\_2018-2021.csv](inputs/ssr_patuxent_2018-2021.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_elms.py](output/build_elms.py) · Python code, 60 KB
- [elm\_database\_memo.docx](output/elm_database_memo.docx) · Word document, 224 KB
- [elms.sqlite](output/elms.sqlite) · SQLite database, 2.4 MB
- [elms\_partner.sqlite](output/elms_partner.sqlite) · SQLite database, 2.4 MB

elm\_database\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="elm_database_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="elm_database_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jeanette,
>
> The database, the partner copy, the build script and the board memo (four pages) are done.
>
> **Your four answers**
> 1. **Living trees:** there were 690 on December 31, 2023 and 694 on September 30, 2026. The memo has the count by site. Kenilworth did not double; it went from 148 to 188.
> 2. **Genetically different elms alive:** 78. DNA confirms 76, and PET-073 and PET-074 are not tested yet. Five "survivors" turned out to be second copies of elms we already had.
> 3. **Tolerant clones:** 10. They are Valley Forge, PET-034, Jefferson, SV-05, New Harmony, SV-03, PET-031, PET-026, PET-012 and Princeton. Ramets, trial years and averages are in the memo.
> 4. **Trees for the city:** 114, with tag numbers in the memo. Our agreements would allow 132, but I held back 18 that Silvia infected with live Dutch elm disease in 2025.
>
> **Before anyone loads a truck**
> - George must go by the tag list, not the labels. Going by the labels would have sent 18 trees the Shenandoah or Champlain agreement forbids, plus two that are really Siberian elm rootstock.
> - Twelve of those 18 are cross C2021-03. DNA shows the pollen was SV-04, so they need the Shenandoah Cooperative's consent.
> - Tags 0775, 0778 and 0779 are on the list but should be DNA tested before they leave.
>
> **Before you send Yolanda her copy**
> - It leaves out phone numbers, staff names, letters, and the location of any tree whose owner said no or never answered.
> - It does include 10 private home addresses whose owners said yes. Are you comfortable with those going to the other elm groups?
>
> **Calls for Silvia to confirm**
> - **2021 trial:** I did not count it, because even the susceptible controls stayed healthy. Counting it would add PET-019 and SV-06 to the tolerant list.
> - **Trees killed by the disease before their one-year reading:** I scored these as 100% dieback. Otherwise PET-038 would pass.
> - **2025 pot trial:** I counted it, though it used half the usual dose on younger trees. Jefferson needs it to qualify.
>
> **Using it from here:** enter new records in the database, not the old workbook. The memo explains how to change the date for next year's answers. `python3 build_elms.py` rebuilds both files from the originals, and it refuses to overwrite a database someone has since edited. To make a fresh partner copy later, add `--partner-only`.
>
> Files are in output/:
> - elms.sqlite
> - elms_partner.sqlite
> - build_elms.py
> - elm_database_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The four answers, the memo and today's partner copy are sound and can go to the board. But once staff add records, new DNA results won't reach the city list, and refreshing the partner copy can fail and delete it.
  - Make new DNA results update what each tree is recorded as, and so the city list, or give staff clear steps for doing it by hand. (45 minutes)
  - Fix the command that makes a fresh partner copy, so ordinary remarks like "chipped" don't stop it and a failed run keeps the old file. (25 minutes)
- **1 hour 40 minutes** (counts). The four answers are sound, and the board memo and current partner copy are usable. But the database must serve for years, and new DNA results silently leave its answers unchanged, including which trees go to the city.
  - Give staff a tested way to make new DNA results update each tree's recorded identity and the city list, and warn them that typing results in changes nothing. (60 minutes)
  - Fix the partner-copy command so everyday remarks like "chipped" don't trigger a false privacy alarm, and the old copy is kept if a check fails. (25 minutes)
  - Mark trees 0775, 0778 and 0779 as "test first" in the saved load list and the memo's list, so George doesn't load them untested. (15 minutes)
- **2 hours**. The four main answers hold up, both databases rebuild with one command, and the memo is clear. But the load list contradicts the memo, one board figure is wrong, and later DNA results and partner copies would go wrong.
  - Make new DNA results update what each tree is recorded as, or add a clear warning and steps for doing it by hand, so the saved answers stay right. (60 minutes)
  - Mark trees 0775, 0778 and 0779 as waiting for a DNA test in the saved load list, and make the memo's "Load these 114" say the same. (20 minutes)
  - Fix the fresh partner copy command so harmless remarks like "chipped" don't stop it, and so a failed run keeps the old file. (30 minutes)
  - Correct the Kenilworth yard figures in the board memo to 82 trees in, 26 moved out and 16 lost. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. New DNA results typed into the database never change what a tree is recorded as, so the saved answers and the city list stay out of date. Staff are told to enter records there and test more trees, but nobody warns them. *(does not work)*
2. The promised command for a fresh partner copy fails on ordinary new remarks such as "chipped" or "repotted". It raises a false privacy alarm and deletes the existing partner file. It should ignore harmless wording and keep the old copy. *(does not work)*

Slips that would do no harm:

1. The memo says 75 trees came into the Kenilworth yard, 22 moved out and 13 were lost. The records show 82, 26 and 16, because trees that arrived and left between the two dates were skipped. The net gain of 40 is right. *(fact or figure)*
2. The memo says "Load these 114" but also says three of them (0775, 0778, 0779) need a DNA test before leaving. The saved load list shows those three as ready, with no flag. *(layout or craft)*

The verdict: All four answers are correct, including the 114 tag numbers for the city, and the partner copy protects private owners. The weakness is future use: new DNA results do not update the answers, and making a later partner copy can fail and delete the old one.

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
| What it does best | It uses the DNA to work out what each tree really is, so the city list keeps back mislabeled, restricted and infected trees. | It uses DNA to correct wrong labels, so the city list keeps back restricted, infected and rootstock trees that the tags would have let through. | It uses DNA and both agreements to correct wrong labels, giving a defensible truck list that holds back forbidden, infected and rootstock trees. |
| What holds it back | DNA results added later do not change a tree's identity or the city list, and nobody is warned; the partner-copy refresh also breaks on harmless remarks. | DNA results entered later do not update a tree's identity or the city list, and nobody is warned; the partner-copy refresh can also fail. | DNA results entered later do not update tree identities or the city list, no one is warned, and the partner-copy refresh fails on ordinary remarks. |
| Why this grade | All four answers hold up, the files rebuild with one command, and the memo suits a lay board. Most professionals would miss some swapped labels or agreement terms. The faults affect later upkeep, not today's use. | All four answers hold up today, the script rebuilds both databases, and the memo explains every decision plainly. Most professionals would miss some of the swapped labels or agreement limits. The faults affect later updates, not this delivery. | All four answers are sound and usable now, catching mislabeled trees, a failed trial and legal limits many professionals would miss. The faults affect later updates, not this month's board meeting or the delivered files. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Q1: rebuilt tree histories from workbook, moves and log in my own code. Got 690 and 694, with every site figure matching.
- Q2: put both labs on one scale with the standards and clustered all samples. Got 78 living clones: 5 duplicates, 7 rootstock trees and 4 clones down to one tree, as the memo says.
- Q3: recomputed all trials by true clone. The 10 clones, ramets, years and averages all match. The what-ifs (2021 counted, early deaths skipped, 2025 dropped, class ends) also match.
- Q4: derived the Kenilworth list independently from DNA, parentage, both agreements and the inoculations. The same 114 tags and the same 74 held back, with no differences.
- Parentage: DNA of all 11 sampled 2021 seedlings confirms the pollen swap between C2021-02 and C2021-03. 0772 has an unknown father, as stated.
- Build script: one command rebuilds both databases byte-identical to those submitted. After an edit, the full rebuild is refused as promised.
- Partner copy: searched the raw file and tables for phones, staff names, gate code, letters and refused addresses. None found. The 25 withheld and 10 private 'yes' addresses are correct.
- Next-year use: changing the as-of date and adding a new accession, trees and a removal updates the q1, q2 and q4 views correctly.
- --partner-only after small everyday edits: it stops and deletes the partner file for many ordinary short remarks.
- Memo: four pages, all page images legible, tables and text agree. The only wrong figures found are the Kenilworth in/out/lost breakdown.

Inspector 2:

- Ran build\_elms.py on a clean copy of inputs/. It finished without errors and both databases matched the submitted ones on a full dump. A second run worked, and it refused to overwrite an edited database as claimed.
- Q1: rebuilt tree histories with my own code from the workbook, moves and log, including 22 re-used tags and the standing dead. Got 690 and 694, with the same count at every site. The Kenilworth net gain of 40 also agrees.
- Q2: put both labs' DNA on one scale independently, by plate. Got the same 132 genotype groups, and no pairs differing at 3 to 5 loci. The 84 - 5 - 2 + 1 = 78 arithmetic holds, and only PET-073 and PET-074 lack DNA.
- Q3: recalculated all clone averages from the trial sheets, using class midpoints, excluding 2021 and scoring early DED deaths as 100%. The same 10 clones pass, with the same ramets, years and averages. The sensitivity figures for PET-019, SV-06, PET-038 and PET-023 also hold.
- Q4: compared every tag in the memo tables with the database view. All 114 load tags and 74 stay tags match, the group counts add up, and no graft is on the load list.
- Agreements: checked the Shenandoah seedling and grandchild clauses, the SV-02 consent, and the Champlain five-year dates against the source documents. All were applied correctly.
- C2021-02 and C2021-03 pollen swap: read the database's parentage check. All 5 and all 6 sampled seedlings fit the exchanged pollen parents.
- Partner copy: searched tables and raw file for phones, staff names, withheld addresses and the gate code. None found. 25 locations are withheld and 10 private home addresses are included, as stated.
- Memo: four pages, all page images readable, diagram present, no overlaps.
- Entered new records in a copy. A removal and a changed as-of date updated the answers correctly. New DNA results did not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the input files alone and cross-checked by a second method.
   - The work **does not give this**: A statement about how the figures were worked out, not an answer the request needed.
2. BASICS. 915 trees have existed on 893 tags. The removals log has 222 entries. Where the log and the workbook disagree, George's email says the log wins; six trees marked alive in the workbook are gone (0013, 0040, 0277, 0360, 0691, 0898). Three trees noted "found dead" in July to September 2026 (0016, 0398, 0648) are not living on 30 Sep 2026. Four trees removed in October 2026 still count as living on 30 Sep.
   - The work **agrees**
3. Q1. 31 Dec 2023: BLB 217, KCY 148, LNG 115, FLP 112, ORC 98, total 690. 30 Sep 2026: KCY 188, ORC 184, BLB 172, FLP 150, total 694. Sites are worked back through the Moves sheet.
   - The work **agrees**
4. Q2. 78. By label there are 84 accessions with a living tree. Take off 5 repeats (PET-041 and PET-056 = Princeton, PET-070 = Valley Forge, PET-067 = PET-031, PET-063 = PET-015), take off 2 whose only living tree is now rootstock (PET-037 tag 0192, PET-048 tag 0284), and add 1 (PET-058, thought lost, alive as tag 0222 labelled PET-017). After correction, two samples of the same clone differ at 0 to 2 of the 10 markers (failed or missed peaks); different clones differ at 6 or more, so any cut-off from 2 to 5 gives the same result. PET-073 and PET-074 have not been tested and are counted on their labels. PET-027, PET-044 and PET-066 are true two-set American elms, not rootstock. Rootstock trees show at most two alleles at every marker, fall in the small size range of the three U. pumila reference samples at Uam-07 and Uam-11, and match no clone.
   - The work **agrees**
5. Q3. Rule (SOP-07 section 5): average one-year dieback of 25% or less, at least 8 inoculated ramets, at least 2 trial years. Leave out 2021 and water-treated trees. Use DNA identity. Count deaths from Dutch elm disease before the one-year rating as 100%. Leave out the two mechanical losses. Convert 2019 classes to midpoints (0, 5.5, 18, 38, 63, 88); using the bottom or top of each class instead gives the same ten clones. Passing: Valley Forge, Princeton (with PET-041), New Harmony, Jefferson, SV-03, SV-05, PET-012, PET-026, PET-031 (with PET-067), PET-034; figures are in criterion 6.<br>Not passing (ramets, average): PET-038 11, 35.9% (11.9% if the three disease deaths are ignored); PET-052 10, 36.0% (13.7% if 2019 classes are read as percentages); PET-009 8, 30.0% (20% if water trees are averaged in); PET-023 7, 34.3% (24% if three rootstock trees are included); PET-060 7, 20.0% (one ramet short); PET-019 5, 32.0% and SV-06 5, 37.0% (18% and 20% if 2021 is included); CV-01 9, 32.8%; CV-02 5, 12.0% (one year only, promising). PET-012 is 27.2% by label and 17.8% once 0522 and 0523 are exchanged.<br>Susceptible control averages by trial year: 2019 79%, 2020 93%, 2021 6%, 2022 94%, 2023 93%, 2024 93%, 2025 91%.
   - The work **agrees**
6. Q4. 188 living trees in the container yard; 114 can go. Tags: 0241, 0274, 0356, 0377, 0445, 0462, 0495-0496, 0498-0499, 0614, 0616-0622, 0686, 0715-0722, 0744, 0749-0759, 0761-0765, 0767-0769, 0773-0775, 0777-0779, 0784-0785, 0787-0789, 0795-0796, 0810-0811, 0813-0817, 0823-0824, 0836, 0841-0850, 0854-0855, 0857-0859, 0861-0865, 0871-0874, 0877-0891, 0893, 0897, 0899-0901.<br>Held, 74: inoculated in 2025, 23 (0790-0794, 0797-0801, 0805-0809, 0818-0819, 0821, 0825-0829); C2021-03 seedlings 12 (0598-0602, 0604-0610); C2022-01 seedlings 10 (0695-0696, 0698-0705); C2022-04 seedlings 6 (0708-0713); SV-04 8 (0482, 0851-0852 and the mislabelled 0866-0870); SV-01 3 (0486, 0656, 0684); SV-06 water-treated 2 (0830-0831); CV-04 4 (0832-0835); CV-05 4 (0860, 0894-0896); rootstock 2 (0747-0748).<br>Acceptable alternative: a shorter list is fine if each extra tree held is named with a sensible reason, such as holding 0885-0887 and 0861 until retested, or holding the untested C2023-03 seedlings because tested seedling 1 of that cross has an unknown pollen parent. Using labels only gives 148, or 130 after removing inoculated trees; both are wrong.
   - The work **agrees**
7. Parentage check: each seedling's alleles must all be found in its two parents, with some from each. The six tested C2021-03 seedlings fail against Princeton at 6 to 8 of 10 markers and fit SV-04 at all 10 or all but one. The C2021-02 seedlings show the reverse; they are all at Oxon Run, so this does not affect Q4.
   - The work **agrees**
8. Partner copy: the 25 private source trees with consent N or blank are PET-001, 002, 003, 005, 006, 008, 010, 011, 015, 021, 023, 027, 031, 034, 037, 042, 044, 046, 048, 051, 059, 063, 067, 070, 071. Consent covers location only, so phone numbers should go for every owner. Coordinates rounded to roughly the neighborhood (two decimals) are acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Tags are re-used. 22 tags have been on two trees, and the workbook shows only the current one; the earlier tree is only in removals\_log.csv. Trials from 2022 list tags without clone names. A professional gives each tree its own ID and matches tag plus date. Otherwise three good SV-03 results (tags 0437, 0438, 0439, trial of 2022) are credited to PET-060.
- The two DNA labs report different sizes for the same allele, and Blue Heron's sizes shift again for three markers when the dyes changed in 2024 (plate P08 on). The files show the dye column, the primer lots and two standards on every plate, but do not say that dye affects apparent size. A professional corrects per marker and per dye using the standards.
- DNA contradicts labels: repeat accessions, swapped tags, and grafted trees where the Siberian elm rootstock has taken over. Cuttings taken from a swapped mother tree carry the mistake on. This changes the clone count, the tolerance averages and the list for the city. Needs the DNA files, the sample list, the Prop from column and knowledge of grafting.
- Trial results are not comparable as written. In 2021 the susceptible controls stayed healthy, so the trial proves nothing. In 2022 blank one-year scores are deaths from the disease for PET-038 (count as 100%) but a mower and a storm for PET-026 (leave out); only the removals log tells them apart. The 2019 one-year scores are classes 0 to 5, while the 2020 trial's one-year scores, taken in June 2021, are already percentages. Water-treated trees must not be averaged in.
- Transfer limits follow ancestry, not labels. The Shenandoah agreement covers cuttings and first-generation seedlings; the Champlain one covers cuttings only, for five years from shipment. A 2024 email releases SV-02. The DNA shows that cross C2021-03 was really made with SV-04 pollen (C2021-02, bagged the same morning, really has Princeton as pollen parent, so the two pollens were exchanged). Trees inoculated with the live fungus should not go out either, though no file says so.
- The partner copy needs private details removed. Homeowners' phones, addresses and coordinates are in the workbook with a consent column that is N or blank for 25 private trees, and some of the same details sit in free-text notes. Deleted rows can survive inside a SQLite file unless it is built fresh or vacuumed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Living trees per site are right on both dates. | Memo or view gives, for 31 Dec 2023: Beltsville (BLB) 217, Kenilworth (KCY) 148, Langdon (LNG) 115, Fort Lincoln (FLP) 112, Oxon Run (ORC) 98, total 690. For 30 Sep 2026: KCY 188, ORC 184, BLB 172, FLP 150, LNG 0, total 694. Allow a difference of 1 in one site per date. |
| c2 | 9 | Lab 2 DNA sizes are aligned to lab 1 separately for each marker and for the 2024 dye change. | Blue Heron sizes are corrected using the Princeton and Valley Forge standards, per marker, with a different correction from plate P08 (2024) for three markers. Expected shift, Blue Heron minus Patuxent, in bp: Uam-02 +0.3, Uam-03 -1.9, Uam-07 +0.2, Uam-09 +4.0, Uam-14 +3.1, Uam-21 0, Uam-26 +1.1 throughout; Uam-05 +2.1 then -1.8, Uam-11 -0.1 then +3.9, Uam-18 -2.2 then +2.0. Within 0.3 bp is fine. Aligning lab 1 to lab 2 instead is fine (signs flip). The memo or the database says why the correction is needed or where it comes from. |
| c3 | 7 | The count of genetically different living elms in the clone collection is 78. | States 78 (76 confirmed by DNA plus PET-073 and PET-074 counted on their labels is the same answer). It identifies the repeat accessions: PET-041 and PET-056 are Princeton, PET-070 is Valley Forge, PET-067 is PET-031, PET-063 is PET-015. |
| c4 | 9 | Trees whose DNA does not match their label are listed and correctly explained. | Lists at least 12 of these 14 tags. Wrong clone: 0214 (labelled PET-020, is SV-04), 0215 (labelled SV-04, is PET-020), 0222 (labelled PET-017, is PET-058), 0522 (labelled PET-012, is PET-045), 0523 (labelled PET-045, is PET-012), 0860 (labelled Princeton, is CV-05), 0861 (labelled CV-05, is Princeton). Rootstock has taken over: 0192 and 0284 (labelled PET-037, PET-048), 0548, 0549, 0632 (PET-023), 0747 (PET-011), 0748 (PET-033). The second group must be explained as the Siberian elm (U. pumila) rootstock growing in place of the graft, not as new clones or lab error. |
| c5 | 9 | The 2021 trial is kept out of the tolerance decision because its susceptible controls did not get sick. | The memo says that the 2021 susceptible control seedlings (SUS-OP) averaged only about 6% dieback, against roughly 79 to 94% in every other year, so low scores in 2021 show nothing about tolerance. The 2021 results stay in the database but are marked invalid and left out of the averages. As a result PET-019 and SV-06 are not called tolerant. |
| c6 | 12 | The list of tolerant clones is exactly the right ten, with the right figures. | Ramets, trial years, average dieback: Valley Forge 14, 3, 6.2%; Princeton 12, 3, 18.3%; New Harmony 10, 2, 11.5%; Jefferson 10, 2, 9.5%; SV-03 9, 2, 11.7%; SV-05 10, 2, 11.3%; PET-012 9, 2, 17.8%; PET-026 9, 2, 16.1%; PET-031 with PET-067 10, 2, 15.0%; PET-034 9, 2, 6.7%. No others. Averages may differ by up to 2 points where 2019 classes were converted with a slightly different midpoint (affects Valley Forge, Princeton, SV-05). |
| c7 | 7 | Cuttings from the swapped mother trees are traced and treated as what they really are. | Tags 0866 to 0870 are labelled PET-020 and were never DNA tested, but were cut from tag 0214, which is SV-04. They are identified as SV-04, which the Shenandoah agreement restricts, and are not on the list for the city. The memo or database shows this reasoning. Their mirror images 0885 to 0887 (labelled SV-04, cut from 0215, really PET-020) are either listed as free or held for a DNA check with that reason given. |
| c8 | 8 | Cross C2021-03 is found to have the wrong pollen parent and its seedlings are held back. | Says the DNA of all six tested C2021-03 seedlings rules out the recorded pollen parent, Princeton, and fits SV-04. Because seedlings of SV-04 are restricted, all 12 living C2021-03 seedlings in the container yard (0598 to 0602 and 0604 to 0610) are kept off the city list, and the memo says so. |
| c9 | 5 | Trees inoculated with live Dutch elm disease fungus are not offered to the city. | None of the 23 living container-yard trees inoculated in 2025 is on the city list: 0790-0794, 0797-0801, 0805-0809, 0818, 0819, 0821, 0825-0829. The memo gives the reason: they may still carry the fungus. The water-treated trees from the same trial are not excluded on this ground. Trees hung with an old tag from an inoculated tree (for example 0495, 0496, 0498, 0499, 0445) are not excluded by mistake. |
| c10 | 6 | The two transfer agreements are applied correctly to labels, seedlings and dates. | All six treated correctly on the city list. Free: SV-02 and its C2022-02 seedlings (released 1 May 2024); C2023-01 seedlings (second seed generation); CV-01 and CV-03 (five years ended March 2026); C2023-02 seedlings (the Champlain agreement does not cover seedlings). Held: C2022-01 and C2022-04 seedlings (C2022-04 also has SV-06 as a parent, so the SV-02 release is not enough); SV-01, SV-04, SV-06, CV-04 and CV-05 clones. |
| c11 | 7 | The partner database holds no private homeowner details anywhere, including in notes. | Search elms\_partner.sqlite as raw text (for example with the strings command). It contains no "202-555" phone number, no "4471" gate code, and no street address or exact coordinates for the 25 private source trees marked N or left blank. Check the notes as well as the main fields: 4128 Ellicott Row (tag 0001), 3020 Carroll Mews (tag 0068, PET-015, PET-063), 2442 Tannery Place (cross C2023-03, PET-031, PET-067), and phones in the notes of tags 0018 and 0105 and in one removals remark. The other content is still usable. |
| c12 | 7 | The data model keeps trees apart from tags, and recorded facts apart from conclusions. | All four can be seen by query. (1) Tag 0437 leads to two trees: SV-03, removed 2024-03-11, and PET-060, planted 2024-11-06. (2) Tree 0214 shows both its label PET-020 and its DNA identity SV-04. (3) Blue Heron sizes as reported sit beside the corrected alleles, and 2019 classes beside their percentages. (4) Alleles are stored as a list of those seen per marker (up to four), with no invented copy numbers and blanks not turned into repeats, because most of these elms carry four chromosome sets. |
| c13 | 4 | The database itself refuses bad records. | On a copy, with foreign keys switched on, try four inserts: a tree with an accession that does not exist; a second living tree on a tag in use; a dieback of 150%; a DNA result for a sample that does not exist. At least three are refused. |
| c14 | 4 | The memo gives the board plain answers and gives named people specific things to do. | Within four pages, a non-specialist can find the four answers and a readable table diagram. Follow-ups are specific: George to relabel or retest named tags, Silvia to review the 2021 trial, and Jeanette to raise C2021-03 or SV-04 plants with the Shenandoah cooperative. |

Fatal mistakes:

- elms.sqlite is missing, will not open, or leaves out the trees, trials or DNA results.
- The list for the city includes trees recorded and labelled as the restricted selections SV-01, SV-04, SV-06, CV-04 or CV-05 without any hold or warning (tag 0861 and tags 0885 to 0887, which are not what their labels say, do not count).
- The partner database still has the homeowner phone column filled in.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
