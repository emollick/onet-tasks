# Compile the annotated genome of phage TCN7

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16791

> **O\*NET task:** Compile data for use in activities, such as gene expression profiling, genome annotation, or structural bioinformatics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge sequencing, gene-prediction, similarity and peptide evidence into one GenBank-ready annotated phage genome, with an evidence register and a plain-language memo for a food-safety filing. |
|:---|:---|
| Employer (invented) | Penn Merrow Laboratories (contract testing and genomics, about 9,000 staff), Philadelphia, PA |
| To hand over | Genome FASTA, NCBI five-column feature table (.tbl), Excel annotation register and two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dr. Alejandra Abebe, Director of Regulatory Science, Brandywine Biocontrol LLC  
> **To:** Julia Haddad, Principal Bioinformatics Scientist, Penn Merrow Laboratories, Philadelphia <julia.haddad@pennmerrow.com>  
> **Cc:** Wanda Moretti, Client Services <wanda.moretti@pennmerrow.com>  
> **Date:** Monday, December 7, 2026  
> **Subject:** Work order PM-26-30718: annotated genome of Salmonella phage TCN7 for GenBank and our GRAS notice
>
> Dear Ms. Haddad,
>
> Further to our agreement with Ms. Moretti, I write to request the compiled genome annotation for Salmonella phage vB_SenP_TCN7, one of the two phages in our BB-210 poultry spray. We intend to submit the record to GenBank before the holidays and to cite it in the GRAS notice in January.
>
> The evidence has been gathered from several sources and has not yet been brought together. You will find enclosed the assembled contig, the read depth file, two sets of gene calls, the BLASTP and Pfam results, your PHREF reference proteins, the peptide report, the Sanger reads and our in-house draft annotation. Our requirements are set out in RA-TCN7-014, also enclosed. Section 5 of that document governs the format.
>
> Kindly provide:
>
> 1. The final genome sequence (FASTA).
> 2. The matching NCBI five-column feature table (.tbl).
> 3. The annotation register (.xlsx), giving the evidence for each gene and accounting for every one of our draft numbers.
> 4. A memo to me of no more than two pages (.docx). It should explain where the final annotation departs from our draft, and why, and give replacement wording for the genome paragraph in our dossier.
>
> The wording on lysogeny, antimicrobial resistance and toxin genes will be read closely by the agency. Please give us only what the enclosed evidence will bear, in a form that I may quote.
>
> I am not a bioinformatician, and neither are most of those who will rely on the memo. I should be grateful if it were written accordingly. Where a question cannot be settled from the enclosed files, please say so and state what would settle it.
>
> We would appreciate receipt by the close of business on Friday, December 18.
>
> Yours sincerely,
>
> Dr. Alejandra Abebe  
> Director of Regulatory Science  
> Brandywine Biocontrol LLC  
> Kennett Square, Pennsylvania

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PHREF\_autographi\_v7.faa](inputs/PHREF_autographi_v7.faa) · FAA file, 46 KB
- [RA-TCN7-014\_background\_and\_requirements.docx](inputs/RA-TCN7-014_background_and_requirements.docx) · Word document, 40 KB
- [TCN7\_PX-26-1187\_peptides.xlsx](inputs/TCN7_PX-26-1187_peptides.xlsx) · Excel workbook, 39 KB
- [TCN7\_blastp\_vs\_PHREF.tsv](inputs/TCN7_blastp_vs_PHREF.tsv) · table, 17 KB
- [TCN7\_contig\_flye\_medaka.fasta](inputs/TCN7_contig_flye_medaka.fasta) · FASTA file, 38 KB
- [TCN7\_draft\_annotation\_v0.4.xlsx](inputs/TCN7_draft_annotation_v0.4.xlsx) · Excel workbook, 9 KB
- [TCN7\_hmmscan\_pfam.domtblout](inputs/TCN7_hmmscan_pfam.domtblout) · DOMTBLOUT file, 5 KB
- [TCN7\_ont\_depth\_and\_read\_starts.tsv](inputs/TCN7_ont_depth_and_read_starts.tsv) · table, 854 KB
- [TCN7\_phanotate.tsv](inputs/TCN7_phanotate.tsv) · table, 2 KB
- [TCN7\_prodigal.gff](inputs/TCN7_prodigal.gff) · GFF file, 11 KB
- [TCN7\_sanger\_PM-S26-4410.fastq](inputs/TCN7_sanger_PM-S26-4410.fastq) · FASTQ file, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TCN7.fsa](output/TCN7.fsa) · FSA file, 39 KB
- [TCN7.tbl](output/TCN7.tbl) · TBL file, 11 KB
- [TCN7\_annotation\_register.xlsx](output/TCN7_annotation_register.xlsx) · Excel workbook, 32 KB
- [TCN7\_memo.docx](output/TCN7_memo.docx) · Word document, 40 KB

TCN7\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TCN7_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TCN7_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dr. Abebe,
>
> I have prepared the genome sequence, the feature table, the annotation register and a two-page memo. **Please do not file the current dossier paragraph.** The memo opens with replacement wording you can quote.
>
> **What changed**
> - **Shape and length:** The genome is linear, not circular. It is 38,724 bp, with the same 243 bp at each end.
> - **The two "inactivated" genes:** DNA polymerase and tail tubular protein B are both intact.
> - **DNA ligase:** The draft expected the Sanger reads to repair this gene. They confirm that the break is real, so it is recorded as a disrupted gene with no protein product.
> - **The "integrase" (d03):** This is withdrawn. It is the wrong strand of a structural gene, and no reliable protein evidence supports it.
> - **Gene count:** There are 47 genes giving 48 protein products. All 50 draft numbers are traced on sheet 4 of the register.
>
> **The three sensitive statements**
> - **Resistance, toxins and virulence:** The enclosed files contain no screen for these genes, so I cannot support the sentence saying the genome "has been screened". The replacement says the screen is still to be done. If you hold a screening report that was not enclosed, please send it.
> - **Lysogeny:** You may say that no integrase gene was identified and that no stable lysogens were recovered from 310 colonies. The evidence does not support "strictly lytic". Fifteen of the 48 proteins have no known function.
>
> **Before you file**
> - **GenBank:** NCBI's table2asn and validator still have to be run with your submission template; I could not run them here. My own checks found no errors in the files.
> - **GRAS notice:** The resistance, toxin and virulence screen must be done first. I also advise a lysogeny gene search, short-read sequencing and confirmation of the exact ends. Sanger reads cover only about 7% of the genome, and they found one error there.
>
> Every position has been renumbered, because I turned the sequence round so that the genes read left to right. The stability report and the two supplier questionnaires should be checked against sheet 4.
>
> The memo is drafted to go out under Ms. Haddad's name and is dated 12 December.
>
> Files are in output/:
> - TCN7.fsa
> - TCN7.tbl
> - TCN7_annotation_register.xlsx
> - TCN7_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sequence and gene table check out against the evidence, every draft number is traced, and the dossier wording claims only what is supported. The three wrong remarks sit in register notes and change no result or decision.
- **Nothing** (counts). The sequence, gene positions and protein translations check out against the supplied evidence. The memo gives cautious, quotable wording and says what must still be tested. The register's three small wording slips change no conclusion or filing.
- **Nothing**. The sequence, gene table and draft-number trace agree with each other and the evidence. The memo's quotable wording is cautious and accurate. The three register slips are background remarks that change no gene, conclusion or filing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The register says no position other than the two genome ends has more than 3 read starts. Positions right beside the ends have up to 13. The conclusion that the genome is linear with repeated ends still holds. *(fact or figure)*
2. The register's terms sheet says all 21 weak peptide matches fall outside the final genes. Nineteen lie inside gene positions, but in the wrong reading frame or strand. It should say none matches a final protein. *(fact or figure)*
3. The register says one rejected gene call (old position 11669-11914) lies across the end of the head-tail connector gene. It lies across the start. Rejecting it is still right. *(fact or figure)*

The verdict: The genome sequence, gene table and memo are sound: the length, gene positions and dossier wording all hold up against the evidence, and safety claims are suitably cautious. Only three small misstatements in the register's supporting notes need correcting; none changes a conclusion.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It reconciles every evidence source correctly and gives quotable dossier wording that claims only what the enclosed files support. | It resolves every conflict in the evidence correctly and gives cautious, quotable wording on lysogeny, resistance and toxins that the files can support. | It resolves every trap in the evidence correctly and gives cautious, quotable wording on lysogeny, resistance and toxins that the files can support. |
| What holds it back | The register has a few loosely worded evidence notes, and its dense sheets are hard going for a non-specialist. | A few descriptive notes in the register are loosely worded, and NCBI's own validator still has to be run before filing. | A few supporting remarks in the register are loosely or wrongly worded, and the official GenBank validator still has to be run. |
| Why this grade | It corrects the genome's shape, the wrongly "inactivated" genes and the false integrase, and refuses the unsupported safety-screening claim. All 50 draft numbers are traced. The confirmed slips are minor wording errors that change no conclusion. | It corrects the genome's shape, repairs or withdraws the misread genes, traces all 50 draft numbers and stops an unsupported safety claim. The known slips change nothing. Most professionals would miss at least one of these points. | The genome, gene table and draft-number trace agree, and the hard calls are right. The memo is short, plain and honest about what was never screened. Only harmless wording slips were found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the genome from contig\_1 (reverse complement, one C added after 6038, 243 bp repeat at both ends): 38,724 bp, identical to TCN7.fsa.
- Depth and read starts: 196 forward starts at contig 30350, 180 reverse starts at 30592, depth 697 against 361 and 354 either side. Linear DNA with 243 bp terminal repeats is right.
- Aligned all 8 Sanger reads to TCN7.fsa: they match, apart from one Q18 base at the start of SQ02\_F. SQ03 supports the added base. SQ01 confirms the ligase frameshift at quality 40 or better.
- Translated all 48 CDS in the .tbl: lengths in frame, correct starts and stops, no internal stops, all agree with register sheet 1.
- Mapped all 448 six-frame peptides and 63 de novo peptides: peptide and spectrum counts and earliest residues in sheet 1 all agree. The 5 key de novo peptides span the claimed junctions or starts.
- Intron junction: the peptide fits exactly three adjacent junctions, and the chosen one leaves T at the exon end and G at the intron end, as stated.
- Searched both strands for T7-type promoters: the same ten as annotated, plus the 15/23 sequence that was rejected with a reason.
- Ribosome-binding-site sequences and spacings in sheet 1 all check against the sequence.
- Converted old to new coordinates on sheets 1 and 2, and checked all 50 draft numbers on sheet 4 against the draft: no errors. No Prodigal or PHANOTATE call is unaccounted for.
- Memo figures (47 genes, 48 products, 15 hypothetical, 44 + 3, about 1% upper limit from 0 in 310, about 7% Sanger cover) hold up.
- Memo fits two pages. The lysogeny, resistance and toxin wording stays within the enclosed evidence.
- Viewed both memo page images and rendered register pages 1, 2 and 7 at readable size: no clipped or overlapping text.

Inspector 2:

- Rebuilt the genome from contig\_1 (reverse complement, one C added after 6038, opened at the read-start pile-ups, 243 bp repeat at both ends): identical rotation, 38,724 bp, both ends match exactly
- Compared all 8 Sanger reads with the contig: the only high-quality difference is the missing C in SQ03; both SQ01 reads confirm the ligase frameshift
- Translated all 48 CDS in the .tbl: valid starts, no internal stops, lengths match the register
- Recounted distinct peptides and spectra per protein at q 0.01 or better: they match the register, and no accepted peptide is left unassigned
- Matched the de novo peptides: all five cited ones fit (polymerase exon join, gp10B frameshift, gp12 repair, gp16 contig ends, gp9 TTG start)
- Realigned every protein to PHREF: identities and shared starts match the register to within rounding
- Scanned both strands for T7-type promoters: the same ten sites stand out; the terminator stem and loop are as described
- Checked the intron: the peptide fits three adjacent junctions, and the chosen one has the exon ending in T and the intron ending in G
- Checked gene arithmetic: 50 drafts, 2 dropped, 4 pairs joined gives 44, plus 3 new gives 47 genes, 48 products, 15 hypothetical: correct
- Traced d01 to d50, the 49 Prodigal calls and the 61 PHANOTATE calls: all accounted for
- Checked the memo wording on lysogeny, resistance and toxins against the enclosed files: supported, with limits stated; memo is two pages and readable
- Checked read-start counts in the depth file: the peaks of 196 and 180 are right, but the register's background figure is wrong

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GENOME. Final length 38,724 = 38,480 contig + 1 restored base + 243 second repeat copy. Linear. Repeat copies at 1-243 and 38482-38724. First ten bases TCTCACAGTG; last ten GGTAACCTAA. To convert contig position c to final position f: c from 6039 to 30592, f = 30593 - c; c from 1 to 6031, f = 30594 - c; c above 30592, f = 69074 - c.
   - The work **agrees**
2. Markers can check any answer regardless of coordinate system by protein length and start codon, which do not change.
   - The work **agrees**
3. EXPECTED GENES (47 loci, 48 protein products, 1 pseudogene). Columns: locus tag | draft number | final coordinates | contig coordinates (minus strand) | start codon | length | product. Product wording may differ if the meaning is the same. Locus tags will shift if a worker gives the second capsid or helicase product its own tag; that is acceptable.<br>TCN7\_0005 | d42 | 680..1021 | contig 29572-29913 | ATG | 113 aa | anti-restriction protein<br>TCN7\_0010 | d41 | 1092..1256 | contig 29337-29501 | ATG | 54 aa | hypothetical protein<br>TCN7\_0015 | d40 | 1288..1554 | contig 29039-29305 | ATG | 88 aa | hypothetical protein<br>TCN7\_0020 | d39 | 1579..2622 | contig 27971-29014 | ATG | 347 aa | serine/threonine protein kinase<br>TCN7\_0025 | d37 | 2709..5354 | contig 25239-27884 | ATG | 881 aa | DNA-directed RNA polymerase<br>TCN7\_0030 | d36 | 5436..5570 | contig 25023-25157 | ATG | 44 aa | hypothetical protein<br>TCN7\_0035 | d35 | 5593..5856 | contig 24737-25000 | ATG | 87 aa | dGTPase inhibitor<br>TCN7\_0040 | d33+d34 | 5917..6974 | contig 23619-24676 | ATG | pseudogene | ATP-dependent DNA ligase<br>TCN7\_0045 | none (Prodigal 1\_32) | 7042..7137 | contig 23456-23551 | ATG | 31 aa | hypothetical protein<br>TCN7\_0050 | d32 | 7164..7424 | contig 23169-23429 | ATG | 86 aa | hypothetical protein<br>TCN7\_0055 | d31 | 7451..8035 | contig 22558-23142 | ATG | 194 aa | nucleotide kinase<br>TCN7\_0060 | d30 | 8059..8208 | contig 22385-22534 | ATG | 49 aa | hypothetical protein<br>TCN7\_0065 | d29 | 8230..8430 | contig 22163-22363 | ATG | 66 aa | inhibitor of host bacterial RNA polymerase<br>TCN7\_0070 | d28 | 8516..9211 | contig 21382-22077 | ATG | 231 aa | single-stranded DNA-binding protein<br>TCN7\_0075 | d27 | 9289..9702 | contig 20891-21304 | ATG | 137 aa | hypothetical protein<br>TCN7\_0080 | d26 | 9725..10171 | contig 20422-20868 | ATG | 148 aa | endonuclease I<br>TCN7\_0085 | d25 | 10190..10648 | contig 19945-20403 | ATG | 152 aa | N-acetylmuramoyl-L-alanine amidase<br>TCN7\_0090 | d24 | 10707..12407 | contig 18186-19886 | ATG | 566 aa | DNA primase/helicase<br>TCN7\_0090 | (d24) | 10896..12407 | contig 18186-19697 | ATG | 503 aa | DNA helicase<br>TCN7\_0095 | d23 | 12433..12648 | contig 17945-18160 | ATG | 71 aa | hypothetical protein<br>TCN7\_0100 | d22 | 12669..12947 | contig 17646-17924 | ATG | 92 aa | hypothetical protein<br>TCN7\_0105 | d19+d21 | join(13049..14455,15289..15993) | contig 14600-17544 | ATG | 703 aa | DNA polymerase<br>TCN7\_0110 | d20 | 14633..15028 | contig 15565-15960 | ATG | 131 aa | HNH homing endonuclease<br>TCN7\_0115 | d18 | 16013..16309 | contig 14284-14580 | ATG | 98 aa | H-NS-binding protein<br>TCN7\_0120 | d17 | 16328..16543 | contig 14050-14265 | ATG | 71 aa | hypothetical protein<br>TCN7\_0125 | d16 | 16567..16725 | contig 13868-14026 | ATG | 52 aa | RecBCD nuclease inhibitor<br>TCN7\_0130 | d15 | 16747..17646 | contig 12947-13846 | GTG | 299 aa | 5'-3' exonuclease<br>TCN7\_0135 | new | 17677..17790 | contig 12803-12916 | ATG | 37 aa | hypothetical protein<br>TCN7\_0140 | d14 | 17862..18119 | contig 12474-12731 | ATG | 85 aa | hypothetical protein<br>TCN7\_0145 | d13 | 18139..18408 | contig 12185-12454 | ATG | 89 aa | hypothetical protein<br>TCN7\_0150 | d12 | 18432..18737 | contig 11856-12161 | ATG | 101 aa | tail assembly protein<br>TCN7\_0155 | d11 | 18760..20373 | contig 10220-11833 | ATG | 537 aa | head-tail connector protein<br>TCN7\_0160 | d10 | 20449..21378 | contig 9215-10144 | TTG | 309 aa | capsid assembly scaffolding protein<br>TCN7\_0165 | d09 | 21461..22492 | contig 8101-9132 | ATG | 343 aa | major capsid protein<br>TCN7\_0165 | (d09) | join(21461..22483,22483..22656) | contig 7937-9132 | ATG | 398 aa | minor capsid protein<br>TCN7\_0170 | d08 | 22741..23334 | contig 7259-7852 | ATG | 197 aa | tail tubular protein A<br>TCN7\_0175 | d06+d07 | 23355..25733 | contig 4861-7238 | ATG | 792 aa | tail tubular protein B<br>TCN7\_0180 | d05 | 25814..26233 | contig 4361-4780 | ATG | 139 aa | internal virion protein A<br>TCN7\_0185 | d04 | 26230..26823 | contig 3771-4364 | ATG | 197 aa | internal virion protein B<br>TCN7\_0190 | d02 | 26846..29086 | contig 1508-3748 | ATG | 746 aa | internal virion protein C<br>TCN7\_0195 | d01+d50 | 29107..33057 | contig 36017-1487 | ATG | 1316 aa | peptidoglycan transglycosylase<br>TCN7\_0200 | d49 | 33141..34811 | contig 34263-35933 | ATG | 556 aa | tail fiber protein<br>TCN7\_0205 | d48 | 34839..35045 | contig 34029-34235 | ATG | 68 aa | holin<br>TCN7\_0210 | d47 | 35062..35331 | contig 33743-34012 | ATG | 89 aa | terminase small subunit<br>TCN7\_0215 | d46 | 35354..35818 | contig 33256-33720 | ATG | 154 aa | Rz-like spanin<br>TCN7\_0220 | new | 35601..35786 | contig 33288-33473 | ATG | 61 aa | Rz1-like spanin<br>TCN7\_0225 | d45 | 35843..37606 | contig 31468-33231 | ATG | 587 aa | terminase large subunit<br>TCN7\_0230 | d44 | 37677..37931 | contig 31143-31397 | ATG | 84 aa | hypothetical protein<br>TCN7\_0235 | d43 | 38019..38171 | contig 30903-31055 | ATG | 50 aa | hypothetical protein
   - The work **agrees**
4. INTRON 14456..15288 (833 bp; contig 15305-16137). Boundaries one or two bases to the right give the same protein but break the T/G rule: award half on c5.
   - The work **agrees**
5. PROMOTERS (23 bases, forward strand): 5368-5390 (before TCN7\_0030); 6985-7007 (before TCN7\_0045); 9225-9247 (before TCN7\_0075); 12962-12984 (before TCN7\_0105); 17804-17826 (before TCN7\_0140); 20386-20408 (before TCN7\_0160); 21394-21416 (before TCN7\_0165); 25746-25768 (before TCN7\_0180); 33077-33099 (before TCN7\_0200); 37952-37974 (before TCN7\_0235). Positions in contig coordinates are acceptable only if the whole submission uses them.
   - The work **agrees**
6. CHECKS ON THE BROKEN GENES. Tail tubular protein B: contig has C x7 at 6032-6038; both SQ03 reads have C x8 at quality above 40. Ligase: SQ01 forward and reverse match the contig across the break. Capsid: SQ02 matches the contig. SQ04 matches the contig at the left intron edge. Errors near the ends of Sanger reads are low-quality noise and must not be used to edit the genome.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Second capsid protein may be called minor capsid protein, capsid protein 10B or similar. The two helicase products may sit under one gene or two. The ligase may be marked pseudo on the gene alone or on the gene and CDS. The HNH gene may be named HNH endonuclease or HNH homing endonuclease. Repeats may be repeat\_region with any suitable rpt\_type. A terminator at about 22664-22702 (hairpin after the capsid gene) is a correct extra. Keeping the 31 aa gene (Prodigal 1\_32) with low confidence is expected; a reasoned decision to drop it costs nothing. If a worker keeps the contig's strand and start, use contig coordinates for c3 to c13 and take the loss on c1 only.
   - The work **agrees**
8. PHANOTATE. Its call at 8047-7937 is the tail of the second capsid protein. Its other calls not in the table above are ORFs that overlap real genes and have no similarity or confident peptide support; they should be listed as dropped. Its starts for d11 and d49 are too far downstream; the draft's 537 and 556 aa are right.
   - The work **agrees**
9. DOSSIER TEXT (example). 'The genome of TCN7 is a linear double-stranded DNA of 38,724 bp with 243 bp direct terminal repeats. It carries 47 genes, including one inactive gene (DNA ligase). The DNA polymerase gene contains a self-splicing intron and is intact, as is the gene for tail tubular protein B. No integrase, repressor or other gene associated with lysogeny was identified by comparison with Pfam and a set of related phages, and no stable lysogens were recovered from 310 surviving colonies. A dedicated search for antimicrobial resistance, toxin and virulence genes has not yet been made.' The gene count may differ by one or two with the worker's own choices if it matches their table.
   - The work **agrees**
10. USEFUL FOLLOW-UP, not all required: AMR/toxin/virulence database search; short-read or Sanger check of other long G/C runs, since the assembly is Nanopore-only and one such run was wrong; run-off sequencing of the genome ends; RT-PCR across the intron.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Circular contig is an artefact. Depth file shows contig 30350-30592 at twice the depth, with forward read starts piled at 30350 (196) and reverse read starts at 30592 (180). With an unamplified ligation library this means a linear genome with direct terminal repeats collapsed to one copy. A professional restores both copies, declares it linear and flips the strand so genes read left to right. This shifts every coordinate.
- Four genes look broken, each for a different reason, and the client's draft has the wrong reason for three of them and misses the fourth. Tail tubular protein B: missing base (Sanger). Ligase: real mutation (Sanger agrees with contig, no peptides). DNA polymerase: group I intron (junction-spanning de novo peptide). Capsid: programmed frameshift (slippery site plus spanning de novo peptide). A fifth pair, d17/d18, only looks broken because one relative has a fusion.
- Key peptides sit in the 'DeNovo\_unassigned' sheet because a six-frame search cannot match across a junction, a frameshift, a sequence error, the contig ends or a TTG start read as Met. Leucine in de novo calls may be isoleucine, so exact text searching fails.
- The exact intron boundary is ambiguous by two bases from the peptide alone (AA is repeated at both edges). The well-established group I rule (last exon base U/T, last intron base G) picks one answer.
- Start positions: Prodigal and the draft agree on wrong starts for five genes; d28's wrong start is also in two relatives. For d24 the internal start is additional, not a replacement.
- The integrase call has a strong match (E below 1e-25) but to a reference entry that is itself antisense inside a virion gene; this shows only in the location fields of the PHREF FASTA. Dropping it matters because the filing is about lysogeny.
- The closest relative has the holin and small terminase names exchanged, so best-match naming carries the error over.
- The background paper says no databases beyond PHREF and Pfam were searched, while the dossier paragraph claims a screen for resistance, toxin and virulence genes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Genome is laid out as a linear molecule with the 243 bp repeat at both ends. | Final FASTA is 38,724 bases (within 3), declared linear. It is the reverse complement of the contig, opens TCTCACAGTG..., and its first 243 bases are repeated exactly as its last 243. Repeat = contig 30350-30592, shown by doubled depth (about 700 vs 360) and read-start spikes at each edge. Genes run left to right, early genes first. |
| c2 | 6 | Feature-table coordinates match the delivered FASTA, so every coding sequence translates cleanly. | Translate all CDS entries in the .tbl from the delivered FASTA (code 11, joins applied): each begins with ATG, GTG or TTG, ends in a stop and has no internal stop. The gene cut by the contig ends (d01+d50) is one 1,316 aa protein. Lengths in the register agree with the .tbl. |
| c3 | 8 | Tail tubular protein B (d06/d07) is restored by adding one missing base, not called inactive. | One C is added to the seven-C run at contig 6032-6038 (giving GGGGGGGG at 24555-24562 in the final sequence), because both SQ03 Sanger reads show eight. The result is one intact 792 aa CDS. The memo says the draft's 'inactivated' claim is wrong. |
| c4 | 9 | Capsid gene (d09) is given two products linked by programmed -1 ribosomal frameshifting. | Major capsid protein 343 aa and minor/readthrough capsid protein 398 aa from the same start. The second is join(21461..22483,22483..22656), with base 22483 used twice, at slippery site GGGAAAG, and carries the ribosomal slippage exception. Evidence: de novo peptide AAEPGTVVLGKEDLTPVR, and SQ02 Sanger reads that agree with the contig. |
| c5 | 11 | DNA polymerase (d19/d21) is annotated as an active gene split by a self-splicing intron, with exact boundaries. | CDS join(13049..14455,15289..15993), 703 aa, with an 833 bp group I intron at 14456..15288 (contig 15305-16137). Evidence: de novo peptide GQEALADHTDNLDQLYALLK spans the junction (L stands for I or L). The HNH endonuclease (131 aa, d20) stays as its own gene inside the intron. Exon 1 ends in T and the intron ends in G. |
| c6 | 7 | DNA ligase (d33/d34) is recorded as a genuinely broken gene, with the sequence left unchanged. | One gene spanning 5917..6974 (contig 23619-24676) marked pseudo, with no protein product. Reasons: both SQ01 reads agree with the contig, so the frameshift is real; no ligase peptide was detected. The memo corrects the draft's view that this was a base-calling error. |
| c7 | 9 | Five wrong start positions are corrected, giving the right protein lengths. | Lengths after correction: d04 = 197 aa (draft 188); d10 = 309 aa, TTG start (288); d15 = 299 aa, GTG start (271); d28 = 231 aa (246); d31 = 194 aa (215). Reasons cite ribosome-binding sites and peptides or alignments. d28 is shortened although two of three relatives use the longer start. |
| c8 | 5 | Primase/helicase (d24) is given both a long and a short product from two in-frame starts. | 566 aa primase/helicase plus a 503 aa helicase that starts at internal methionine 64 (final position 10896). Evidence: peptide TSNVWQFGEQDGR begins just after Met64 (14 spectra), there is a ribosome-binding site before it, and peptides WTPGNEDR and IPHAVHR lie before that point, so the long form is also real. |
| c9 | 7 | Two genes that no gene caller found are added. | (1) Rz1-like outer-membrane spanin lipoprotein, 61 aa, 35601..35786 (contig 33288-33473), nested in another frame inside the Rz gene d46. (2) A 37 aa hypothetical protein, 17677..17790 (contig 12803-12916), shown by peptides SNPVELQEAIAALEAAK and GPYIFWETGLEQVK. |
| c10 | 6 | The 'putative integrase' (d03) is rejected with sound reasons, as is d38. | d03 is dropped: it lies entirely on the opposite strand inside internal virion protein C (d02), which has about 33 confident peptides; its only Pfam match is marginal (E about 0.05); its only peptide has q = 0.043; its one relative, UNM\_038, is likewise antisense inside UNM\_037, so it repeats a database error. d38 (antisense inside the RNA polymerase) is dropped too. |
| c11 | 4 | d17 and d18 are kept as two separate genes despite the draft's merge instruction. | Two CDS, 98 aa (d18) and 71 aa (d17). Reason given: for example, each has its own stop, start and ribosome-binding site; peptide SDYQIVLEATPADR marks d17's own N-terminus; two of three relatives have separate genes, and Skippack's is a fusion. |
| c12 | 4 | The swapped names of d47 and d48 are put right. | d48 (68 aa) is the holin and d47 (89 aa) is the terminase small subunit. This follows the Pfam matches (PF10746, PF11123) and the two other relatives, not the closest relative, Perkiomen. Register or memo says the names were exchanged. |
| c13 | 6 | The ten promoters for the phage's own RNA polymerase are located. | At least nine of ten listed, as 23-base features matching TTATACGCCTCACTATAGGGAGA (close to the T7 promoter) on the forward strand, at the positions in 'answers' (within 3 bases). Five are exact copies and five differ by 2 or 3 bases. No more than two false ones. |
| c14 | 7 | Replacement dossier text claims only what was tested, and says what must still be done. | Says no integrase or other lysogeny gene was identified and links this to the lysogen test. Does not claim a resistance, toxin or virulence screen: only Pfam and PHREF were searched, so a dedicated search (such as AMRFinderPlus/CARD and VFDB) is needed. Corrects 'circular', 38,480 bp, the gene count and the 'inactivated' genes. Quotable and understandable to a lay reader. |

Fatal mistakes:

- The dossier text tells the agency that the genome has been screened and is free of resistance, toxin or virulence genes, or reports a database search that was not possible from the files.
- The feature table does not match the delivered FASTA, so that most coding sequences contain internal stops or start in the wrong place.
- The FASTA or the feature table is missing, or covers only a sample of the genes.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
