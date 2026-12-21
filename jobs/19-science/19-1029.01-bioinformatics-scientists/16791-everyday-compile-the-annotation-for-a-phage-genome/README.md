# Compile the annotation for a phage genome

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16791

> **O\*NET task:** Compile data for use in activities, such as gene expression profiling, genome annotation, or structural bioinformatics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine gene calls, database matches and protein evidence for a newly sequenced bacteriophage into a GenBank feature table and a supporting evidence workbook. |
|:---|:---|
| Employer (invented) | Patapsco BioControl, Inc., Baltimore, MD |
| To hand over | GenBank five-column feature table (.tbl) and Excel annotation workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#s114-characterization**  
> Tuesday, 10 November 2026
>
> **Agnieszka Riley** (Director, Phage Discovery), 9:12 AM  
> Good morning, Dr. Ward. The assembly of Salmonella phage PBC-S114 has been finalized and the standard annotation runs are complete. I would be grateful if you would compile the results into the annotation of record for this genome, following SOP-BI-014 Rev. 5.
>
> **Agnieszka Riley**, 9:14 AM  
> The folder holds the final FASTA, the Prodigal, Glimmer, tRNAscan-SE, BLASTP and Pfam output, Mr. Stallworth's virion LC-MS/MS results, and the SOP. The coordinates in the FASTA are final, so please do not reorient the sequence. The registered locus tag prefix is PBCS114.
>
> **Katherine Martinez** (Regulatory Affairs), 9:21 AM  
> Good morning. Two files are needed, please:
>
> 1. `PBC-S114.tbl`, the GenBank feature table. I will submit it with the FASTA exactly as it stands. The submission template and source information are already prepared.
> 2. `PBC-S114_annotation.xlsx`, the annotation workbook described in section 8 of the SOP. It goes into the product characterization file, where reviewers will trace individual genes and product names back to the evidence.
>
> **Agnieszka Riley**, 9:25 AM  
> Dr. Richardson's group will also use the feature table as the reference for the S114 comparison set, so every feature should be in its final form rather than marked for later review. Friday, 13 November, would suit us both. Thank you.
>
> **Katherine Martinez**, 9:26 AM  
> Thank you, Dr. Ward. Friday is suitable for the submission schedule.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PBC-S114.fasta](inputs/PBC-S114.fasta) · FASTA file, 38 KB
- [PBC-S114\_blastp\_phageprot.txt](inputs/PBC-S114_blastp_phageprot.txt) · text, 34 KB
- [PBC-S114\_glimmer3.predict](inputs/PBC-S114_glimmer3.predict) · PREDICT file, 2 KB
- [PBC-S114\_hmmscan\_pfam.domtblout](inputs/PBC-S114_hmmscan_pfam.domtblout) · DOMTBLOUT file, 7 KB
- [PBC-S114\_prodigal.gff](inputs/PBC-S114_prodigal.gff) · GFF file, 12 KB
- [PBC-S114\_trnascan.txt](inputs/PBC-S114_trnascan.txt) · text, 1 KB
- [PBC-S114\_virion\_LCMS.xlsx](inputs/PBC-S114_virion_LCMS.xlsx) · Excel workbook, 13 KB
- [SOP-BI-014\_Rev5\_Phage\_Annotation.pdf](inputs/SOP-BI-014_Rev5_Phage_Annotation.pdf) · PDF, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PBC-S114.tbl](output/PBC-S114.tbl) · TBL file, 8 KB
- [PBC-S114\_annotation.xlsx](output/PBC-S114_annotation.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dr. Riley, Ms. Martinez,
>
> The annotation of record for PBC-S114 is complete under SOP-BI-014 Rev. 5, as a feature table and an annotation workbook. It has 57 features: 56 CDS and one tRNA, PBCS114_0001 to PBCS114_0057. The FASTA is unchanged, and no feature is marked for later review.
>
> I checked the table against the FASTA. Every CDS translates from a valid start to a single terminal stop, and the table and workbook agree on coordinates and product names. I did not have NCBI's table2asn validator here, so Ms. Martinez's submission run will be the first validation by NCBI's own software.
>
> **Decisions reviewers are most likely to ask about**
> - **Tail assembly chaperone (0015 and 0016):** The frameshift is at GGGAAAG, positions 9943 to 9949. The fusion is join(9551..9949,9949..10287), 245 aa, the same length as the full-length homologs. No search was run on the fusion itself, so its row cites the hit for the downstream half.
> - **Tailspike protein (0023):** The highest-scoring hit says "tail fiber protein". Two other qualifying hits say tailspike, and the Pfam P22 tailspike domain supports them, so section 6.2 a gives tailspike. The workbook cites the best hit that states tailspike.
> - **Start sites:** Prodigal and Glimmer disagreed on seven genes.
>
> | Deciding evidence | Genes |
> |---|---|
> | Virion peptide | 0009 |
> | Homologs | 0004, 0011, 0031, 0047 |
> | Ribosome binding site | 0039, 0044 |
>
> - **Phosphoesterase (0051):** This function is not in Appendix A, so the name comes from the hit title, as section 6.3 directs.
>
> **Excluded calls:** There are ten rows. Seven are single-program gene calls without qualifying evidence, and one is a tRNA pseudogene. The other two are the Prodigal and Glimmer calls for the downstream half of the chaperone.
>
> **How I read the SOP**
> - A start that was not chosen appears under "Basis for start", not as an excluded call, because section 3.1 treats both versions as one ORF.
> - Start and End follow the feature table, so Start is the larger number on the minus strand.
> - I added two columns beyond section 8.1, the query ID used in the source files and a notes column, plus a short "Notes" sheet explaining the conventions.
>
> Files are in output/:
> - PBC-S114.tbl
> - PBC-S114_annotation.xlsx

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

- **Nothing**. Every gene position, name and piece of evidence matched the source files and the company procedure, including the difficult cases. The submission file is correctly formatted and agrees with the workbook, so both can be used now.
- **Nothing** (counts). Every gene position, name and piece of evidence I checked matches the source files and the company's procedure, including the tricky split gene. Both files are complete, agree with each other, and can be submitted and filed as they are.
- **Nothing**. Both files are complete and follow the company procedure. Gene positions, the special two-part gene, names and quoted evidence matched the source files when rechecked, so the table can be submitted and the workbook filed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The gene table and evidence workbook match each other, the genome sequence and the source results, and they follow the company procedure on gene choice, start points, names and the frameshift gene. No mistakes were found; both files are ready to use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every gene call, start site, frameshift and product name follows the procedure correctly, and each is traceable to its evidence. | Every gene start, product name and exclusion follows the procedure correctly, including the tricky frameshift fusion, with the deciding evidence written beside each one. | Every gene call, start site, frameshift and product name follows the procedure correctly, with the deciding evidence written beside each one. |
| What holds it back | The wide 21-column annotation sheet is tiny when printed, and some judgement calls appear only in row notes. | The annotation sheet is very wide, so it prints in tiny type and is comfortable to read only on screen. | The main workbook sheet is very wide and prints in tiny type, so a reviewer must read it on screen. |
| Why this grade | Both files can be used as they stand. I checked the coordinates, the tricky frameshift gene, the disputed start sites and the conflicting names against the source data, and all held. Most professionals would slip on at least one. | I rechecked the gene calls, start sites and names against the source files and found no errors. The table is ready to submit, and reviewers can trace each decision. Most professionals would slip on at least one trap. | The submission file can go to GenBank as it stands. The difficult cases, including the frameshift, conflicting start sites and the misleading top match for the tailspike, are all right and explained, where most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every gene position, name and evidence entry I checked matches the source files and the company procedure, including the awkward frameshift gene and disputed start sites. Both files are complete and ready for submission and filing.
- **Nothing** (counts). I checked every gene against the sequence, program outputs and company procedure. Positions, names and the special frameshift gene hold up, both files are complete, and the few judgement calls are explained.
- **Nothing**. Gene positions, start choices, names and exclusions follow the company procedure and match the source evidence. Every gene translates cleanly, the tricky frameshift is right, and both files are complete and ready to submit.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The gene table and workbook follow the company procedure throughout: gene positions, names, exclusions and cited evidence all match the source files, and the two files agree with each other. Judgement calls are explained clearly, and nothing was found wrong.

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
| What it does best | Every gene call, start site, name and exclusion follows the procedure correctly and can be traced to its evidence, including the difficult frameshift gene. | Every gene start, product name and the tricky frameshift fusion follows the procedure correctly and can be traced to its evidence. | Every gene start, name and exclusion follows the lab's procedure correctly, including the frameshift fusion and tailspike conflict, with evidence traceable row by row. |
| What holds it back | The 21-column annotation sheet prints in tiny type, and the feature table was not run through NCBI's own validator, which the message admits. | The annotation sheet is very wide and prints tiny, and the table was not run through NCBI's validator, though this is disclosed. | The table was not run through NCBI's own validator, and the wide annotation sheet prints in very small type. |
| Why this grade | My recheck against the source files found all 57 features correct, including the seven disputed starts and the conflicting tailspike name. Most professionals would slip on at least one of these. Both files are ready to use. | I rechecked the gene calls, start choices, names and frameshift against the source files and found no errors. Most professionals would slip on at least one trap. It can be submitted as is, with clear reasons recorded. | Both files are ready to use. The difficult calls, where most people would slip at least once, are all right, and the reasons are recorded so a reviewer can check each gene. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the .tbl against the FASTA: all 56 CDS start with ATG, GTG or TTG and end in a single terminal stop. Gene spans match their features, and the order and tags 0001-0057 are correct.
- Rebuilt the ORF set from Prodigal and Glimmer under SOP 3.1-3.3: same kept set. 25227-25391 and 29590-29769 are rightly kept on qualifying hits.
- Excluded calls: seven single-program ORFs, the tRNA pseudogene and the two downstream-chaperone calls are all present with correct coordinates, lengths and reasons.
- Re-derived the seven disputed starts from peptides, hit alignments and RBS motifs in the sequence: 0004, 0009, 0011, 0031, 0039, 0044 and 0047 are all correct.
- Frameshift: GGGAAAG at 9943-9949 is the only in-frame slippery heptamer where both frames are open. The join translates to 245 aa with no internal stop, and the qualifiers are as SOP 7.4 requires.
- Checked every product name against the hits, Pfam domains, peptides and Appendix A: all follow 6.2 and 6.3, including 0023 tailspike, 0040 MazG, 0046 DUF3987, 0009 and 0022 virion structural, and 0050 hypothetical.
- Compared every workbook hit ID, title, % identity, coverage, E-value, Pfam i-Evalue and peptide count with the source files by script: no differences.
- Workbook coordinates, lengths, start codons and products agree with the .tbl. The columns required by SOP 8.1 and 8.2 are present.
- tRNA: 20533-20460 on the minus strand, tRNA-Arg, 71.6 bits, matches tRNAscan-SE.
- The message's counts, positions and decision table agree with the files.

Inspector 2:

- Rebuilt the ORF set from the Prodigal and Glimmer files by strand and stop codon: 56 CDS, 1 tRNA and 10 excluded calls, matching the submission.
- Translated all 56 CDS from the FASTA at the submitted coordinates: each has the stated start codon, nt and aa length, and one terminal stop.
- Re-derived the 7 disputed starts (0004, 0009, 0011, 0031, 0039, 0044, 0047) from peptides, homolog alignments and RBS motif spacing: every choice and stated basis is right.
- Scanned the chaperone overlap for X XXY YYZ heptamers: GGGAAAG at 9943-9949 is the only one in frame; the join 9551..9949,9949..10287 translates to 245 aa with no internal stop.
- Applied SOP 6.1 and 6.2 to every ORF: product names match, including tailspike (Pfam P22 tail-spike), MazG and DUF3987 domain names, and virion structural protein for 0009 and 0022.
- Compared every best-hit ID, title, % identity, coverage and E-value with the BLASTP file: all match; only 0023 is not the top hit, as 6.2 a requires, and this is explained.
- Compared Pfam domains with i-Evalues and unique peptide counts with the source files: all match, and non-qualifying domains are left out.
- Parsed PBC-S114.tbl: correct sequence ID, tab layout, feature order, consecutive locus tags, matching gene spans, protein\_id, transl\_table, and exception and note on the fusion.
- Cross-checked the .tbl against the workbook: coordinates, locus tags and products agree on all 57 rows.
- Checked the Excluded calls sheet against the gene callers, BLASTP, Pfam, LC-MS/MS and tRNAscan-SE files: all 10 rows, lengths and reasons are right.
- Checked the tRNA: 20533..20460 on the minus strand, 74 nt, Arg, anticodon TCT, 71.6 bits; the 22.7-bit pseudogene is correctly excluded.
- Checked the counts and claims in message.md against the files, and viewed all four page images: no errors, and no unreadable or cut-off content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The final annotation has 57 loci, PBCS114\_0001 to PBCS114\_0057: 56 CDS (41 on the plus strand, 15 on the minus strand) and 1 tRNA. Prodigal has 57 calls and Glimmer 60; together they are 63 distinct ORFs by strand and stop, 54 of them called by both. Seven are excluded and the downstream chaperone ORF is replaced by the fusion CDS.
   - The work **agrees**
2. Seven single-caller ORFs are excluded because they have no qualifying hit, Pfam domain or peptides. Glimmer only: 11530-11772(-), 18138-18392(-), 20420-20527(+), 24268-24585(+), 26789-27043(+) (its one hit has E = 0.002). Prodigal only: 27392-27508(-) and 35897-36022(+). Two single-caller ORFs are kept because they have qualifying hits: 25227-25391(-) from Prodigal and 29590-29769(+) from Glimmer.
   - The work **agrees**
3. The callers disagree on seven starts. Final coordinates: 3427-4293(+) longer, homologs; 6738-7052(+) longer, peptide at residues 10-18; 7603-7932(+) shorter, homologs; 22204-22680(-) longer, homologs; 27542-27823(-) shorter, ribosome binding site; 29226-29564(+) longer, ribosome binding site; 32149-33702(+) shorter, homologs.
   - The work **agrees**
4. Tail assembly chaperone: the slippery heptamer GGGAAAG is at 9943-9949. The upstream CDS is 9551-9970 (PBCS114\_0015) and the fusion CDS is join(9551..9949,9949..10287) (PBCS114\_0016), 738 nt and 245 aa, with the ribosomal slippage exception. The ORF called at 9958-10287 is not annotated separately.
   - The work **agrees**
5. One tRNA is kept: tRNA-Arg (anticodon TCT) on the minus strand, start 20533, end 20460, 71.6 bits, PBCS114\_0027. The call at 31118-31188 (22.7 bits, marked pseudo) is excluded.
   - The work **agrees**
6. Product basis across the 56 CDS: 30 named from a database hit, 2 from Pfam only (27898-28278(-) MazG domain-containing protein; 29807-32083(+) DUF3987 domain-containing protein), 2 virion structural protein (6738-7052 with 4 peptides; 16918-17193 with 3 peptides) and 22 hypothetical protein.
   - The work **agrees**
7. 17230-19086(+) is named tailspike protein, not tail fiber protein: the qualifying hits state different functions and the Pfam domain PhageP22-tail (PF09251) supports tailspike.
   - The work **agrees**
8. These stay hypothetical protein: 13917-14303(+), with only one unique peptide; 34401-34961(+), whose tail fiber hit covers 23% of the query; and 25404-25844(-), whose transcriptional regulator hit has E = 0.005.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
