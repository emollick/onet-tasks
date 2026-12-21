# Enter May HBB results into variant database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17707

> **O\*NET task:** Enter or retrieve information from structural databases, protein sequence motif databases, mutation databases, genomic databases or gene expression databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter a month of beta-globin gene reports from two laboratories into a hospital system's mutation database, matching existing records and creating correctly named new ones. |
|:---|:---|
| Employer (invented) | Piedra Lumbre Health, Laboratory Services, Española, NM |
| To hand over | Excel import workbook |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jerry Hart, HBBase registry, Española  
> **To:** Rachel Simmons  
> **Date:** Tuesday, June 9, 2026, 8:12 AM  
> **Subject:** FW: May HBB results into HBBase
>
> Rachel,
>
> Yours please. Enter all of May, both labs, into one import workbook. Use the template and follow Hector's entry guide. Match against Friday's export before you give anything a new number. Nothing else has gone in since.
>
> Send me back HBBase_import_2026-06.xlsx, filled in and ready to load. Richard Stephens loads it Thursday morning, so I need it by end of day Wednesday.
>
> Attached:
> - HBB_reports_May2026.pdf (our lab, 30 reports)
> - PalmerDivide_HBB_May2026.xlsx (send-outs, 17 reports)
> - HBBase_export_2026-06-05.xlsx
> - HBBase_import_template.xlsx
> - HBBase_entry_guide.docx
> - HBB_GRCh38_region.gb
>
> Jerry
>
> ---------- Forwarded message ----------  
> **From:** Frances Price, Hemoglobinopathy Clinic, Santa Fe  
> **To:** Jerry Hart  
> **Date:** Monday, June 8, 2026, 4:47 PM  
> **Subject:** May HBB results into HBBase
>
> Jerry,
>
> Case conference is Thursday the 18th and I pull the patient list straight from HBBase. May isn't in there yet. Can you get it loaded this week?
>
> Our own reports still use the old names (codon 39, IVS-I-110 and so on). Palmer Divide sends HGVS, but on GRCh37. I need them all under the registry's naming so one variant comes up as one variant.
>
> There are a few in this batch I don't think we've had before, Hb G-Coushatta for one. Those need proper variant records. I also want the Española teenager with the open sickle workup to show her final genotype. Her sequencing came back on May 11.
>
> Thanks,  
> Frances
>
> Frances Price, MS, CGC  
> Hemoglobinopathy Clinic, Piedra Lumbre Health  
> frances.price@piedralumbrehealth.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HBB\_GRCh38\_region.gb](inputs/HBB_GRCh38_region.gb) · GB file, 4 KB
- [HBB\_reports\_May2026.pdf](inputs/HBB_reports_May2026.pdf) · PDF, 112 KB
- [HBBase\_entry\_guide.docx](inputs/HBBase_entry_guide.docx) · Word document, 39 KB
- [HBBase\_export\_2026-06-05.xlsx](inputs/HBBase_export_2026-06-05.xlsx) · Excel workbook, 45 KB
- [HBBase\_import\_template.xlsx](inputs/HBBase_import_template.xlsx) · Excel workbook, 12 KB
- [PalmerDivide\_HBB\_May2026.xlsx](inputs/PalmerDivide_HBB_May2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HBBase\_import\_2026-06.xlsx](output/HBBase_import_2026-06.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Jerry,
>
> The May import workbook, `HBBase_import_2026-06.xlsx`, is filled in and ready for Richard to load Thursday. All 47 reports are accounted for: 44 are entered and 3 are left out because they found no variant (M26-03390, M26-03591, PD26-119073).
>
> | Sheet | Rows | What they are |
> |---|---|---|
> | Variants | 12 | HBBV-0049 to HBBV-0060 |
> | Individuals | 41 | 40 new people (HBR-00432 to HBR-00471) and 1 update |
> | Observations | 53 | 34 from our lab, 19 from Palmer Divide |
>
> I checked every new variant, and every Palmer Divide GRCh37 position, against the GRCh38 sequence file. They all agree. Pick-list values and IDs also check out, but I have not run the file through the loader itself.
>
> **For Frances**
> - **Española teenager (HBR-00418):** she moves from UNRESOLVED to Hb S/beta-plus thal (Hb S with IVS-I-110 G>A). Phase is entered as UNKNOWN because the lab inferred it from HPLC and had no family samples. Her new note replaces the old "Sequencing advised" one.
> - **New variants:** there are 12, more than the few she expected.
>   - Hemoglobin variants: Hb G-Coushatta, Hb Korle-Bu, Hb Hope, Hb New York and Hb Köln.
>   - Thalassemia alleles: -88 C>T, CD 5 -CT, CD 44 -C, CD 71/72 +A, IVS-I-2 T>C, IVS-II-844 C>G and Poly A (AATAAA>AACAAA).
> - **Hb C-Harlem carrier (HBR-00441, Amarillo):** this patient has the Hb S and Hb Korle-Bu changes on one chromosome, so the guide makes it one variant allele, coded TRAIT_OTHER. He will still come up in a search for Hb S, but he is not a sickle trait or sickle disease patient.
>
> **Matching to what's on file**
> - **CD 41/42 -TTCT:** all three reports go to HBBV-0017. Palmer Divide's c.124_127del matches the name on the retired HBBV-0007, which is the same deletion.
> - **People already on file:** HBR-00287 and HBR-00196 had repeat reports with nothing changed, so they appear only on Observations.
> - **Tested by both labs:** MRN 00455019 is one new person (HBR-00446) with both reports entered.
> - **Phase not established:** HBR-00464 (Hb C/beta-plus thal) and HBR-00469 (Hb S/D) are also UNKNOWN. Their diagnosis codes follow the lab's interpretation.
>
> Nothing needs a decision from you before the load.
>
> Rachel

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

- **Nothing**. All 44 reports naming a variant are entered, and the three negatives are rightly left out. Patient details, variant names, positions and ID matches agree with the sources, and the teenager's sickle result is updated. It can be loaded.
- **Nothing** (counts). Every May report naming a variant is entered once, matched to the right patient and variant. The twelve new variant records agree with the reference sequence, the teenager's genotype is updated, and the template is intact for loading.
- **Nothing**. Every reported result is entered once, the three no-variant reports are rightly left out, and existing patients and variants are matched. New variant names check out against the reference sequence, and the teenager's genotype is updated. It can be loaded.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to load. Every May result from both labs is entered once under the right patient and variant, the 12 new variants are correctly named, and the Española teenager's final genotype is recorded. Checking against the source files found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 12 new variants are named and positioned correctly, including the repeat deletion where the chromosome and transcript names differ. | All 12 new variants, 41 patient rows and 53 result rows match the lab reports, the existing registry and the entry guide. | All 53 observations, 12 new variants and every patient row match the source reports, including the tricky repeat-shifted deletion and the retired duplicate record. |
| What holds it back | It comes with no short summary of what was left out, such as the three reports with no variant. | It comes with no short summary of the three reports left out, the patients already on file, or the retired-variant match. | It comes with no summary of what was left out or matched, so Jerry must check exclusions such as the three negative reports himself. |
| Why this grade | Patient details, report dates and new variant positions all matched the source files. It avoided the retired record, reused existing patients, updated the teenager's diagnosis and can be loaded as is. Most professionals would slip somewhere. | The file can be loaded as it stands. It avoids the traps most people would hit: shifted deletion positions, a retired duplicate record, a patient reported by both labs, and phase that was only inferred. | I checked every entry against the lab reports, the existing registry and the gene sequence and found no errors. Most experienced technicians would slip on at least one naming, matching or phase trap here. It can be loaded as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 47 reports are handled correctly. Patients, dates, diagnoses and variant names match the lab reports, the entry guide and the reference sequence. New and existing records are properly separated, and the template is intact, so it can be loaded.
- **Nothing** (counts). Every report is entered or correctly left out. Patients, dates, sites, diagnoses and variant names match the lab reports, the gene sequence and the entry guide. The template is intact, so it can be loaded.
- **Nothing**. All 47 lab reports are accounted for. Patients, dates, variant names and genome positions match the source reports and sequence file, and the entry guide was followed, so the workbook can be loaded as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The import workbook is complete and follows the entry guide: every reportable May result is in, matched to the right patient and variant, and the 12 new variants are named correctly against the supplied sequence. No mistakes were found.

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
| What it does best | Every report is matched, named and coded by the entry guide, including the traps: retired variant, two-lab patient, cis alleles and shifted deletion. | Every new variant name, genomic position and patient match checks out, including the tricky deletion in a repeat and the retired duplicate record. | Every report, patient and variant is entered correctly, including the awkward cases: retired duplicate record, shifted deletions, unproven phase and a patient tested twice. |
| What holds it back | The file was not run through the loader, though the message says so openly. | The file was not run through the loader, and the message is somewhat dense for a busy manager. | The file was not run through the loader, and the covering message is somewhat dense for a busy manager. |
| Why this grade | All 47 reports are correctly handled, and patient details, dates and new variant names check out against the sources. Most professionals would slip on at least one of the naming or matching traps; this can be loaded as is. | All 47 reports are handled correctly, the hidden traps were avoided, and the file looks ready to load. Most experienced people would slip on at least one naming, matching or coding detail. | I checked all 47 reports against the workbook and found no errors in patients, dates, codes or gene positions. Most experienced people would slip on at least one trap here. It can be loaded as it stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Applied all 12 new variants' c. and g. names independently to the GRCh38 sequence file: each pair gives the same sequence, reference bases match, and the 3' rule holds on both strands, including c.135del and c.217dup
- Translated every new coding variant: hgvs\_p, frameshift lengths, legacy codon numbers and Hb names are all correct
- Checked region, var\_type, consequence, allele\_class and first\_report\_no for the 12 new variants against the guide and the lab interpretations: all correct
- Compared the new variants with the export by resulting sequence: none is already on file, and CD 41/42 -TTCT goes to active HBBV-0017, not retired HBBV-0007
- Converted all Palmer Divide GRCh37 Pos/Ref/Alt entries to GRCh38 and matched them to the assigned variant IDs: all agree
- Checked all 30 PLHM reports against the workbook for MRN, sex, birth year, site, reported date, variant, zygosity, phase and diagnosis: no differences
- Checked all 17 Palmer Divide reports the same way, including restored leading zeros: no differences
- Matched MRNs against the export: only HBR-00418, HBR-00287 and HBR-00196 were already on file, and only HBR-00418 has changed fields and an update row
- Checked ID sequences: they continue correctly from HBBV-0048 and HBR-00431, with no duplicates
- Checked exclusions: the three reports with no variant are left out and no common polymorphisms were entered
- Checked the cis pair (Hb C-Harlem note on both rows, TRAIT\_OTHER), UNKNOWN phase where there was no family study, and both labs' reports for MRN 00455019: all follow the guide
- Checked headers, sheet names, Lists, validations, text MRNs and date format against the template: intact
- Recounted the message's figures (44 entered, 3 left out, 12 variants, 41 individuals, 53 observations as 34 + 19): all correct

Inspector 2:

- Rebuilt all 12 new variants from the GRCh38 GenBank file: in every case the c. and g. names give the same altered sequence, reference bases match, and deletions/duplications are 3'-shifted on the correct strand
- Translated each coding variant: all p. names are right, including frameshift Ter counts (Ser73LysfsTer2, Phe46LeufsTer16, Pro6ArgfsTer17)
- Lifted all 19 Palmer Divide GRCh37 Pos/Ref/Alt rows to GRCh38 and compared with their c. names: all agree
- Checked the 12 new variants against the export: none is already on file; IDs run on from HBBV-0048; CD 41/42 goes to active HBBV-0017, not retired HBBV-0007
- Checked legacy names, Hb names, region, var\_type, consequence, allele class and first report number against the guide and lab interpretations: all correct
- Matched MRN, sex, birth year, site, lab and reported date for all 53 observation rows against the 30 PDF reports and 17 Palmer Divide reports: no mismatches
- Checked people against the export: HBR-00418, HBR-00287 and HBR-00196 are the only ones on file and are handled per the guide; MRN 00455019 is one person with two reports
- Checked zygosity, phase and diagnosis codes against each report: all correct, including UNKNOWN phase for HBR-00418, HBR-00464 and HBR-00469 and CIS for Hb C-Harlem with the name on both rows
- Reports left out (M26-03390, M26-03591, PD26-119073) are the only three with no variant; 44 of 47 entered
- Compared with the template: sheet names, headers and Lists unchanged; MRNs stored as text, dates are real dates in yyyy-mm-dd, drop-down validations intact
- Checked the message's counts (12, 41, 53; 34 PLHM and 19 PDRL) and statements against the workbook and inputs: all true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 12 new variant records, HBBV-0049 to HBBV-0060 in any order (highest on file is HBBV-0048): c.68A>C, c.135del, c.-138C>T, c.295G>A, c.17\_18del, c.\*110T>C, c.316-7C>G, c.92+2T>C, c.220G>A, c.217dup, c.410G>A, c.341T>A. Every other variant in the batch matches an active record.
   - The work **agrees**
2. GRCh38 names (NC\_000011.10:g.) and protein names, from the supplied sequence: c.68A>C 5226954T>G p.(Glu23Ala) Hb G-Coushatta; c.135del 5226758del p.(Phe46LeufsTer16) (3' rule on the chromosome, so not 5226757); c.-138C>T 5227159G>A p.?; c.295G>A 5226597C>T p.(Val99Met) Hb Köln; c.17\_18del 5227004\_5227005del p.(Pro6ArgfsTer17); c.\*110T>C 5225488A>G p.?.
   - The work **agrees**
3. The other six: c.316-7C>G 5225733G>C p.? (IVS-II-844 C>G, splice\_region\_variant); c.92+2T>C 5226928A>G p.? (IVS-I-2 T>C); c.220G>A 5226672C>T p.(Asp74Asn) Hb Korle-Bu; c.217dup 5226675dup p.(Ser73LysfsTer2) (CD 71/72 +A); c.410G>A 5225632C>T p.(Gly137Asp) Hb Hope; c.341T>A 5225701A>T p.(Val114Glu) Hb New York.
   - The work **agrees**
4. 53 observation rows from 44 reports: 34 PLHM (SANGER) and 19 PDRL (NGS); 49 HET and 4 HOM; phase 35 SINGLE, 10 TRANS, 6 UNKNOWN, 2 CIS. The three reports with no variant (M26-03390, M26-03591, PD26-119073) are not entered.
   - The work **agrees**
5. 41 Individuals rows: 40 new people, HBR-00432 to HBR-00471, plus one update. HBR-00418 (MRN 00486617) goes from UNRESOLVED to DIS\_SBP on report M26-03427, with Hb S and IVS-I-110 (HBBV-0006) observations, both phase UNKNOWN.
   - The work **agrees**
6. HBR-00287 (M26-03541) and HBR-00196 (PD26-119012) are already on file and unchanged: new observations only, no Individuals row. MRN 00455019 is in both labs' results (M26-03431 and PD26-118931): one new individual, two observations of c.135del.
   - The work **agrees**
7. PD26-119140 reports c.124\_127del, which is retired record HBBV-0007. Its observation goes to active record HBBV-0017 (c.126\_129del), as do the two in-house CD 41/42 -TTCT results.
   - The work **agrees**
8. PD26-118390 is Hb C-Harlem: rows for c.20A>T and c.220G>A, both HET and CIS with the Hb C-Harlem name in the note, and diagnosis TRAIT\_OTHER, not a two-allele disease code.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
