# Write the genotype batch checking procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17711

> **O\*NET task:** Create data management or error-checking procedures and user manuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a new standard operating procedure and user guide for checking cattle genotype batches, with a one-page check sheet to fill in for each batch. |
|:---|:---|
| Employer (invented) | Northern Range Cooperative, Livestock Genomics Laboratory, Rapid City, SD |
| To hand over | Word procedure and user guide (SOP-GEN-014 Rev 3.0) and a one-page Word check sheet (GEN-014-F1 Rev 3.0) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **6 minutes**, so 99.5% of a person's time is saved (three judges: 6 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Nakamura <maxine.nakamura@northernrangecoop.com>  
> **To:** Isabella Cox <isabella.cox@northernrangecoop.com>  
> **Date:** Wednesday, January 21, 2026, 4:12 PM  
> **Subject:** SOP-GEN-014, can you write the new one?
>
> Hi Isabella,
>
> Hope the roads were okay this morning! So, the batch checking SOP. The one on the books (Rev 2.0, attached) is still about the 50K chip and Ravi's old Excel workbook. Nobody has followed it in ages, we all just ask Ravi. He moves to the Lincoln lab on February 13, and Evelyn Gilbert and one other new tech start February 9. You see where this is going.
>
> Could you write Rev 3.0? Evelyn knows genetics and can find her way around a command line, but she's never seen gbcheck or one of our batches. She should be able to take a batch from the manifest landing to release with just this document open, so it has to be the procedure and the gbcheck user guide in one.
>
> Please use RCB26-0007 as the worked example, start to finish. It's our own research herd and it has a bit of everything. I asked Ravi to leave the flags open, so show what a tech should do with each one.
>
> Oh, and Ravi's 2025 problem log is in there too. Anything that kept coming back belongs in troubleshooting.
>
> Jonathan's README and the config are what's live. My notes are what we agreed on who decides what. Where Rev 2.0 says something different, it's just old.
>
> What I need:
>
> - SOP-GEN-014 Rev 3.0, in Word
> - the batch check sheet, GEN-014-F1 Rev 3.0, in Word, one page, blank, ready to fill in
>
> By Thursday the 29th please, so Richard has a week with it in document control. Leave the signatures and dates in the approval block empty.
>
> Thank you!! I think everything you need is in here.
>
> Maxine
>
> Attached: SOP-GEN-014_Rev2.0.docx, batch_checking_notes_Jan2026.docx, gbcheck_README.md, gbcheck_65k.yaml, batch_problem_log_2025.xlsx, RCB26-0007_manifest.csv, RCB26-0007_terminal_log.txt, RCB26-0007_geno_checks.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RCB26-0007\_geno\_checks.csv](inputs/RCB26-0007_geno_checks.csv) · CSV table, 8 KB
- [RCB26-0007\_manifest.csv](inputs/RCB26-0007_manifest.csv) · CSV table, 8 KB
- [RCB26-0007\_terminal\_log.txt](inputs/RCB26-0007_terminal_log.txt) · text, 5 KB
- [SOP-GEN-014\_Rev2.0.docx](inputs/SOP-GEN-014_Rev2.0.docx) · Word document, 40 KB
- [batch\_checking\_notes\_Jan2026.docx](inputs/batch_checking_notes_Jan2026.docx) · Word document, 39 KB
- [batch\_problem\_log\_2025.xlsx](inputs/batch_problem_log_2025.xlsx) · Excel workbook, 11 KB
- [gbcheck\_65k.yaml](inputs/gbcheck_65k.yaml) · YAML, 2 KB
- [gbcheck\_README.md](inputs/gbcheck_README.md) · text, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GEN-014-F1\_Rev3.0.docx](output/GEN-014-F1_Rev3.0.docx) · Word document, 40 KB
- [SOP-GEN-014\_Rev3.0.docx](output/SOP-GEN-014_Rev3.0.docx) · Word document, 65 KB

GEN-014-F1\_Rev3.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GEN-014-F1_Rev3.0.docx, page 1" width="300"></a>

SOP-GEN-014\_Rev3.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SOP-GEN-014_Rev3.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Maxine,
>
> SOP-GEN-014 Rev 3.0 (23 pages) and the check sheet, GEN-014-F1 Rev 3.0 (one page, blank), are ready for Richard. The SOP keeps the same header and eleven sections as Rev 2.0. The approval block has names only: I. Cox, R. Patterson, D. Morgan.
>
> **RCB26-0007 as the worked example**
> - All 17 flags have an action and a reason. The count is 94 received = 89 released + 3 rerun + 2 resample.
> - **NR26001516 needs a look at the order form.** Its sire doesn't fit, and the form wasn't in what you sent. The example assumes the sire ID was typed right, so it's accepted with sire parentage EXCLUDED. If it was mistyped, the SOP says what to do instead.
> - **The batch is still open.** Under the two-day rule, its flags were due an action by January 21. Nobody has run the action or final release commands on it yet, so the SOP shows those without screen output.
>
> **Questions for you**
> 1. Who is the Senior Bioinformatics Technician after February 13? Your notes don't name anyone. If it's Ravi, you'll be the only person who can give second initials on an accepted HOLD.
> 2. How is a whole-plate rerun numbered, and what gets entered for the old plate? Nothing I had covers it, so the SOP only says to enter what the Laboratory Director decides.
>
> **Gaps I filled, please check with Diana**
> - A case the tables don't cover goes PENDING, and the tech asks the Senior Technician or you.
> - If gbcheck's release count doesn't match the sheet, or a released result turns out wrong, the tech tells you.
> - A later partial release gets its own check sheet, saved with `_r2` in the name.
> - A plate STOP from the genotype check stays on the check sheet even if a later run clears it, with Diana's initials.
>
> Troubleshooting covers what came up more than once in Ravi's 2025 log, with counts. Excel wrecking the 15-digit IDs leads with 10 batches. I also included blood cards from twins: there was only one in 2025, but RCB26-0007 has another.
>
> I checked the layout in LibreOffice, not Word. If the contents page numbers are off, right-click the list and choose Update Field.
>
> Files are in output/:
> - SOP-GEN-014_Rev3.0.docx
> - GEN-014-F1_Rev3.0.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 2 | 1 |
| Without it | 10 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The procedure, worked example and one-page form are complete and match the source files. One rule is wrong: it could let a real parent mismatch through unreported, and a new technician would follow it as written.
  - Correct the parent-mismatch rule in step 6.5.12 and table 7.4: only a high mixed-DNA reading or sex mismatch explains it; with a low reading, check the parent ID and report EXCLUDED. (10 minutes)
- **10 minutes** (counts). The procedure, worked example and form are complete and match the source files. One rule, followed literally by a new technician, could let a wrong parent go out unreported, so it needs a short correction first.
  - Limit the rule blaming parent mismatches on another flag to high (contaminated) readings or sex mismatches, in both places, so low readings still get the normal parent check. (10 minutes)
- **15 minutes**. The procedure and form are complete, and the worked example matches the real batch. But one rule could let a wrong parent go out unreported, and the failed-plate table misstates what was agreed. Both are quick wording fixes.
  - Correct the parent-mismatch rule in step 6.5.12 and table 7.4, so a sample with low genetic variation still gets its parent ID checked and parentage reported as EXCLUDED. (10 minutes)
  - Correct the failed-plate table in 7.3, so each single failure also says stop, call the lab lead, and normally rerun the whole plate. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plate-failure table says only "the Laboratory Director decides" for a single failed control or too many failed samples. It saves "stop, normally rerun the whole plate" for all three together. The agreed rule applies that to each one separately. *(reasoning or advice)*
2. The procedure blames parent conflicts on any heterozygosity flag and copies that flag's action. A low reading, usual in linebred cattle, is simply accepted, so a real parent mismatch could pass without checking the parent ID or reporting parentage as EXCLUDED. *(reasoning or advice)*

The verdict: A clear, complete procedure and one-page form, with correct limits and a worked example that adds up to 89 of 94 released. Two decision rules need fixing: what happens when a plate check fails, and parent conflicts alongside low heterozygosity.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It walks a new technician through a real batch from start to finish, with every flag decided, explained and counted correctly to 89 released. | It carries the real batch from first check to release emails, giving all 17 open flags a correct action, reason and exact command. | It takes a newcomer from manifest to release in numbered steps, with every flag in the real batch decided, explained and given its exact command. |
| What holds it back | Its shortcut for parent conflicts covers low heterozygosity too, so a real parent mismatch in a linebred animal could be accepted without checking the parent ID. | The parentage rule lumps in low heterozygosity, so a genuine parent mismatch in a linebred animal could be accepted without checking or reporting it. | A parent mismatch on a sample with a low heterozygosity warning would be waved through without checking the parent ID or reporting parentage as EXCLUDED. |
| Why this grade | A new technician could run a batch from this document, and the one-page form is ready to use. Two rules for uncommon cases need a line corrected each, but the worked example, limits and roles match the sources. | A new technician could run a batch from this document alone, and the one-page form is ready to use. Two rule slips need short corrections, but they affect uncommon cases and the worked example is right. | A new technician could run a batch from this alone, and the one-page form is ready to use. The two rule errors affect uncommon cases, need only short edits, and plate failures still go to the Director. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The procedure, worked example and one-page form are complete and match the agreed notes. One rule, stated twice, could let a new technician pass a sample without reporting a wrong parent, so fix it before document control.
  - Limit the rule blaming parent mismatches on another flag to high heterozygosity or a sex mismatch, in step 6.5.12 and table 7.4, so low-heterozygosity samples still get the parent check. (6 minutes)
- **6 minutes** (counts). The procedure, worked example and one-page form are complete and match the agreed notes and real batch. One rule could let a new technician release an animal without reporting a wrong parent, so fix that first.
  - Correct the parent-conflict rule in the steps and action table: only high heterozygosity or a sex mismatch explains conflicts; with low heterozygosity, check the parent ID and report exclusion. (6 minutes)
- **8 minutes**. The procedure, worked example and form are complete and match the agreed rules. One instruction could lead a new technician to release an animal without reporting a wrong parent, so fix that before sign-off.
  - In step 6.5.12 and the Section 7.4 table, blame parent conflicts only on high heterozygosity or a sex mismatch; with low heterozygosity, still check the parent ID and report exclusion. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The procedure blames parent conflicts on any heterozygosity flag on the same sample. Low heterozygosity, usually harmless inbreeding, doesn't cause them. A technician could accept the sample without checking the parent ID or reporting that parent as excluded. *(reasoning or advice)*
2. When release is refused because a plate-stopping flag is open, the troubleshooting table says the Laboratory Director can sign it. Two such flags, for manifest layout errors, can never be signed away. They must be fixed and the check run again. *(reasoning or advice)*

Slips that would do no harm:

1. The plate-failure table invents a case where all three plate flags occur together, and only there says the whole plate is normally rerun. The agreed notes give that as the usual outcome for each flag on its own. *(fact or figure)*

The verdict: A thorough, usable procedure and one-page form, with correct limits and a worked example that adds up. Two instructions need fixing: one can let a wrong parent go unreported, and one suggests the Director can sign off manifest errors that must be corrected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It takes a new technician through a real batch, with every one of the 17 flags explained, actioned and counted correctly to 89 released. | Takes a new technician from manifest to release with exact commands, and works all 17 real flags to a count that adds up. | Takes a newcomer through the real batch from manifest to release, with a correct action, reason and command for all 17 flags. |
| What holds it back | The parent-conflict rule wrongly covers harmless low heterozygosity, so a technician could miss checking and reporting a wrong parent. | It tells technicians any heterozygosity flag explains parent conflicts, so a low-heterozygosity sample could go out without its wrong parent being checked or reported. | Its blanket rule that a heterozygosity flag explains parent conflicts could let a wrong parent go unchecked and unreported when heterozygosity is low. |
| Why this grade | A new technician could run a batch from this document alone. The worked example, form and troubleshooting counts hold up. The two rule errors affect uncommon cases, one is contradicted correctly elsewhere, and both are one-line fixes. | A new technician could run a batch from this document alone. The worked example matches the real records, the form fits one page, and open questions are raised honestly. Two wrong lines need quick fixes but affect uncommon cases. | A new technician could run a batch from this document, and the worked example adds up correctly. The two real errors affect uncommon cases; one is contradicted by correct instructions elsewhere. Both are quick fixes during review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- RCB26-0007 actions: worked out all 17 flags from the geno checks, manifest notes and meeting notes. Every action and second-initials requirement in the SOP matches.
- Count: 94 = 89 released + 3 rerun + 2 resample. 82 + 4 + 3 = 89 and the 15 resolve commands are both right.
- Screens, the eight manifest corrections and the row numbers (header = row 1) match the terminal log and the CSV.
- Section 7.1 limits checked against gbcheck\_65k.yaml: all correct, including G09 at 10 or more of 94.
- 2025 problem counts in Section 8.1 recounted from the log: all match (M04 10, M05 6, M02 4, G01 hair 5 and the rest).
- Flag actions, deadlines, roles and retention compared with the January notes: they match, except the G06 with G02 rule.
- Refusal and error tables compared with the README: they match, except the advice for R01.
- Both files rendered: SOP 23 pages with working step cross-references, form one page and blank. Header, eleven sections and empty signatures are as asked. No names outside the approval block.
- Form fields checked against the Laboratory Director's list in the notes: all present.

Inspector 2:

- Reworked all 17 RCB26-0007 flags from the notes, config and geno\_checks. The actions match the SOP, and the count 94 = 89 + 3 + 2 is right.
- Compared the terminal screens, the changes table, call rates, conflict counts, wells and IDs with the log and CSVs. They match.
- Checked every limit in Section 7.1 and on the form against gbcheck\_65k.yaml. All are right, including 10 or more samples for G09 on a full plate.
- Recounted the 2025 problem log by code and cause. All the counts in Section 8.1 match.
- Checked commands, refusal codes, error codes, exit statuses and retention against the README and notes. They match, apart from the R01 wording.
- Checked roles, second initials and timings against the January notes. They match.
- Rendered both files. The SOP is 23 pages, its contents page numbers and step cross-references are right, and the form is one blank page.
- Followed the G06 rule through each kind of G02 and G03 flag. It fails when G02 is the low WARN.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Live limits come from config bov65k-2025.11, not Rev 2.0: call rate HOLD below 0.90 and WARN from 0.90 to below 0.95; autosomal heterozygosity HOLD above 0.40 and WARN below 0.22; chrX heterozygosity 0.02 or less is male, 0.10 or more is female; duplicate concordance 0.985; prior genotype 0.98; parent conflicts WARN at 6 and HOLD at 12 on PAR554 with at least 500 SNPs called; negative control call rate at most 0.50; positive control concordance at least 0.995; plate STOP when more than 10% of animal samples have a G01 HOLD.
   - The work **agrees**
2. Worked example, manifest pass: the original manifest of RCB26-0007 gives 0 STOP, 8 HOLD, 4 WARN (M02 x2, M04 x4, M05 x1, M06 x1, M07 x1, M08 x3). The \_c1 manifest leaves 3 M08 WARNs (NR26001498, NR26001541, NR26001558, sire CH938417 not on file), each closed with ACCEPT by the tech alone.
   - The work **agrees**
3. Worked example, genotype pass: 0 STOP, 10 HOLD, 4 WARN on 12 samples. RERUN: NR26001527 (call rate 0.8711) and NR26001521 with NR26001522 (neighbouring wells D05 and E05, opposite sex mismatches plus parent conflicts, so swapped tubes). RESAMPLE: H2600235 (call rate 0.6416, all hair roots used) and B2600078 (heterozygosity 0.4317, blood card from a twin, so ask for hair or tissue).
   - The work **agrees**
4. Worked example, accepted: NR26001534 and NR26001535 (0.9991 match, both noted as twins) and NR26001516 (sire 47 of 546 conflicts; confirm the sire ID against the order form, then parentage goes out as EXCLUDED), all needing second initials. WARNs accepted by the tech alone: NR26001500, H2600233, NR26001560 (call rate) and NR26001556 (sire 7 conflicts, parentage DOUBTFUL).
   - The work **agrees**
5. Release count for RCB26-0007, assuming the order form confirms the sire ID on NR26001516: 94 received = 89 released + 3 rerun + 2 resample + 0 pending + 0 excluded. Release needs --partial, otherwise gbcheck refuses with R03.
   - The work **agrees**
6. Sign-off: a technician closes a WARN alone; ACCEPT on a HOLD needs second initials from the Senior Bioinformatics Technician or the Supervisor, Genomic Data Services; G07 to G09 STOPs need the Laboratory Director; M09 and M10 are fixed and re-run, never signed away. The text uses roles, not names.
   - The work **agrees**
7. Records: raw, export, manifests, checks, release files and signed sheet are kept in the batch folder for 7 years from release (Rev 2.0 said 3). Scratch files and the GenomeStudio project are deleted 90 days after release.
   - The work **agrees**
8. Recurring problems in the 68-entry 2025 log that belong in troubleshooting: M04 scientific notation (10 entries), M05 sex letters (6), G01 low call rate (6, of which 5 are hair cards with few or no roots), G03 sex mismatch (5: 3 form typos and 2 tube swaps), M06 dates (4), M02 duplicate barcodes (4), E12, E13 and E15 run errors (3 each), and the plate turned 180 degrees giving G07 with G08 (2).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
