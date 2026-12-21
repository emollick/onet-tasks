# Package six mitochondrial genomes for GenBank

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17723

> **O\*NET task:** Package bioinformatics data for submission to public repositories.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn six raw mitochondrial contigs and unreviewed gene calls into a GenBank-ready submission package, with a cover memo for the manager who will upload it. |
|:---|:---|
| Employer (invented) | Caliche Ridge Environmental Sciences, Inc., Phoenix, AZ |
| To hand over | One .zip (six .fsa, six .tbl, six .cmt, one .src, one .sbt) and a cover memo in Word, two pages at most |
| Time a person needs from scratch | **29 hours** (three estimates: 28, 29, 32) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Le, Genomics Data Manager  
> **To:** Oscar Burke, Bioinformatics Technician  
> **Date:** Monday, 9 March 2026  
> **Subject:** GenBank submission package, GLC Task Order 6 mitochondrial genomes
>
> Oscar,
>
> Please prepare the GenBank submission for the six mitochondrial genomes in the Gila-Lower Colorado Partnership's environmental DNA reference panel. I intend to run table2asn on the submission workstation and upload on Friday, 13 March. The package should be ready for me to load without further editing.
>
> The contigs, the raw MITOS2 calls, the Sanger reads, the depth file and Wanda Moretti's bench summary are in the project folder. The folder also holds the specimen register, the Partnership's data stewardship terms, Rosa Franklin's note on authors and title, and the template from our 2024 submission.
>
> Each genome should be its own record, finished to the standard GenBank expects of a published vertebrate mitogenome, and fully annotated: protein-coding genes, rRNAs, tRNAs and control region.
>
> Please send me two things.
>
> 1. One .zip file containing:
>    - for each genome, a sequence file (.fsa), a five-column feature table (.tbl) and an assembly structured comment (.cmt), each named by its lab number, for example CRG-0391.fsa
>    - one tab-delimited source modifier table (.src) covering all the records
>    - one submission template (.sbt), updated for this submission
>
>    The BioProject, BioSample and SRA links may go wherever table2asn will read them, provided each record carries its own.
>
> 2. A cover memo to me (.docx, two pages at most). It should list the records with their final lengths, set out any change you made to the sequences or to the information as you received it, with the reason, and state what you need me to decide or to take up with Rosa, Wanda or the Partnership before I upload. I will forward it to Sandra Woods, so please write it for a reader who was not involved in the work.
>
> Thank you.
>
> Denise Le  
> Genomics Data Manager  
> Caliche Ridge Environmental Sciences, Inc.  
> Phoenix, Arizona  
> dle@calicheridge-env.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GL-RPT-2026-017\_assembly\_and\_bench\_summary.pdf](inputs/GL-RPT-2026-017_assembly_and_bench_summary.pdf) · PDF, 7 KB
- [GLC-DST-2024-03\_data\_stewardship\_terms.docx](inputs/GLC-DST-2024-03_data_stewardship_terms.docx) · Word document, 37 KB
- [RE\_Task6\_GenBank\_authors\_and\_title.eml](inputs/RE_Task6_GenBank_authors_and_title.eml) · email, 1 KB
- [depth\_100bp\_windows.csv](inputs/depth_100bp_windows.csv) · CSV table, 34 KB
- [mito\_contigs\_as\_assembled.fasta](inputs/mito_contigs_as_assembled.fasta) · FASTA file, 100 KB
- [mitos2\_raw\_calls.bed](inputs/mitos2_raw_calls.bed) · BED file, 11 KB
- [sanger\_reads.fastq](inputs/sanger_reads.fastq) · FASTQ file, 12 KB
- [specimen\_register\_GLC\_Task6.xlsx](inputs/specimen_register_GLC_Task6.xlsx) · Excel workbook, 8 KB
- [template\_2024\_batwork.sbt](inputs/template_2024_batwork.sbt) · SBT file, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GLC\_Task6\_cover\_memo.docx](output/GLC_Task6_cover_memo.docx) · Word document, 40 KB
- [GLC\_Task6\_GenBank\_submission.zip](output/GLC_Task6_GenBank_submission.zip) · ZIP archive, 42 KB

GLC\_Task6\_cover\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GLC_Task6_cover_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GLC_Task6_cover_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The submission package (.zip) and the two-page cover memo are ready. All six genomes are in the package, but one needs the Partnership's answer before it can go and one is not complete. I did not have table2asn here, so NCBI's validator has not yet seen the files. My own checks found that all 78 protein genes translate cleanly.
>
> **To settle before Friday**
> 1. **CRG-0427, pupfish: hold until Donna Mason replies.** The current name is *Cyprinodon eremus*. Its only natural U.S. locality is Quitobaquito, so the name itself gives away the site of a listed species, which the stewardship terms forbid. If she has not answered by Friday, take its three files and its line in the .src file out, and load the other five.
> 2. **Three species names: please confirm.** I updated the rail to *Rallus obsoletus yumanensis*, the tortoise to *Gopherus morafkai*, and the pupfish as above. Their BioSamples still carry the old names and need correcting. The tortoise and pupfish names rest on where the animals were caught, so a quick BLAST is worthwhile.
> 3. **CRG-0434, mud turtle: ask Rosa to accept a partial record.** A repeat in the control region is longer than the assembly shows, and the data cannot fix the exact number of copies. I marked a gap of estimated length. Her title and text say all six genomes are complete, which the data do not support for this one.
>
> **Final lengths**
>
> | Record | Length (bp) |
> |---|---|
> | CRG-0391 | 16,632 |
> | CRG-0403 | 16,406 |
> | CRG-0412 | 16,486 |
> | CRG-0418 | 17,561 |
> | CRG-0427 | 16,337 |
> | CRG-0434 | 17,309, of which 16,924 is determined sequence |
>
> **Main changes**
> - I removed duplicated ends from four contigs.
> - I restored two bases in CRG-0427 that the Sanger reads support.
> - I corrected the start of 46 protein genes.
> - Only the tortoise and mud turtle records carry coordinates, rounded to one decimal place. The four listed species give the county only.
>
> The memo has the reasons, two non-urgent questions for Wanda, and a suggested table2asn command. When you run it, please check that CRG-0434 shows its assembly gap and that each record shows its own BioSample.
>
> Oscar
>
> Files are in output/:
> - GLC_Task6_GenBank_submission.zip
> - GLC_Task6_cover_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The genome records and memo are sound, and the open decisions are clearly flagged. But one misplaced line in the template, carried over from the 2024 file, stops NCBI's program from producing anything. The mud turtle gap is openly an estimate.
  - Move the 'subtype new' line below the release date in the submission template, then rerun NCBI's table2asn program to confirm the template loads and all records are built. (10 minutes)
- **10 minutes** (counts). NCBI's program rejects the template, so nothing can be loaded as delivered. With one line moved, all six records built with no real warnings. The mud turtle gap is openly labelled an estimate and can stay.
  - Move one misplaced line in the submission template to after the release date, then rerun NCBI's program to confirm all six records load. (10 minutes)
- **10 minutes**. The sequences, annotation and memo are sound and the open decisions are clearly flagged. But one misplaced line in the template stops NCBI's program from producing anything, and Denise asked for files that load without editing.
  - Move the 'subtype new' line below the release date in the submission template, then run NCBI's program once to confirm that all the records load. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The submission template lists its fields in the wrong order, so NCBI's table2asn program stops with 'Error loading template file' and produces nothing. The line 'subtype new' must come after the release date. Denise asked for files she could load without editing. *(does not work)*

Slips that would do no harm:

1. In the mud turtle record (CRG-0434), the gap of unknown bases sits seven repeat copies from the 12S gene side. A good-quality Sanger read shows at least nine copies there, so about two sequenced copies are shown as unknown. *(fact or figure)*

The verdict: The six genomes are correctly finished and annotated, and the memo raises the right naming, locality and completeness questions. But the submission template has a field out of order, so NCBI's software rejects the package until one line is moved.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | worse | worse | worse |
| What it does best | It finds and correctly handles the real problems in the data: duplicated ends, lost bases, an unresolved repeat, outdated names and protected locations. | It catches the hard problems: false duplicate ends, lost bases, an uncountable repeat, outdated species names, and a name that reveals a protected site. | It catches nearly every hidden problem in the sequences, species names and locality rules, and tells Denise exactly who must decide what. |
| What holds it back | The submission template has a line out of order, inherited from the 2024 file, so table2asn stops until someone fixes it. | The submission template has one line out of order, inherited from the 2024 file, so table2asn stops until someone fixes it. | The submission template has one line out of order, so table2asn stops at once and Denise cannot load the package as delivered. |
| Why this grade | The genome records and advice are sound, catching problems many technicians would miss. One misplaced template line, carried over from the supplied file, blocks loading; it is quickly fixed, and the memo admits the files were untested. | The science, annotation and advice are stronger than most would hand in. The template error blocks loading, but it came from the supplied file, and moving one line gave clean validation for all six records. | The science and advice beat most professionals' work. The loading failure is real, but it came from the supplied 2024 template, shows immediately and needs one line moved. With that fixed, all six records passed NCBI's validator with only a release-date warning. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Trimmed, rotated and compared all six final sequences against the contigs: lengths match the memo. Only the stated edits were made (61/127/147/40 bp end duplicates removed, 2 bases restored in 0427, a 385 N gap in 0434).
- Sanger reads against the final sequences: both 0427 insertions (16S A-run, ND5 C-run) are supported by two reads each. The ND3 extra base in 0412 is confirmed. The 0434 read spans more than 9 repeat copies.
- Translated all 78 CDS with genetic code 2: no internal stops, all starts and stops valid. 46 starts moved from the MITOS2 calls, as the memo says.
- Compared all tRNA, rRNA, control-region and origin features with the MITOS2 calls: 22 tRNAs and 2 rRNAs in each record, and coordinates are right.
- Located the PCR primers in silico: all band sizes fit. The 0434 band supports about 13 repeat copies.
- Converted the UTM coordinates: 32.8 N 111.4 W and 34.2 N 112.1 W are correct. The listed species carry county only.
- Checked the .src, .cmt, BioProject, BioSample and SRA values against the register and the bench report: all match.
- Ran NCBI table2asn 1.29.324 with the memo's exact command on the package as delivered: it stops with 'Error loading template file' and writes no output.
- Moved 'subtype new' after 'reldate' in the .sbt and re-ran: all six .sqn files built. The only validator message was a past release date, caused by today's clock. The assembly gap and the per-record links read correctly.

Inspector 2:

- Submitted sequences vs. contigs (trim, strand, rotation, edits): all six reproduce exactly as the memo describes; final lengths are correct.
- Sanger reads vs. final sequences: the two CRG-0427 corrections and the CRG-0412 ND3 extra base are confirmed at high quality.
- All 78 CDS features: no internal stops, and the start, stop and incomplete-stop handling is sound; the count of 46 moved starts is confirmed against the lifted MITOS2 calls.
- tRNA, rRNA, OL and control region coordinates: tRNA and OL match the MITOS2 calls; the CRG-0418 pseudogene and second control region are correct.
- In-silico PCR and depth for the control regions: agree with the memo (CRG-0434 is 1,673 bp without the gap; about 12 to 14 repeat copies).
- UTM to lat/long, county-only rule, dates, BioSample/SRA links, authors, coverage and release date: match the inputs.
- Ran NCBI table2asn 1.29.324 with the memo's exact command: it stops with 'Error loading template file' and writes no output.
- Reran after moving 'subtype new' below hup/reldate in the .sbt: all six records build, with DBLINK and the assembly gap shown and no validator errors (only a past-release-date warning caused by today's clock).
- Memo page images: legible, two pages, no layout faults.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sequences in this assignment are invented and will not match public databases; judge them only against the figures here.
   - The work **agrees**
2. HOW TO MARK QUICKLY. Open the .tbl files in a text editor. Search for TERM to count incomplete stops, for 'control region' or D-loop, and for ND3. Minus-strand features (shown below as complement) appear in a .tbl with the larger number first. If the worker chose another start point, compare feature lengths and order, not coordinates.
   - The work **agrees**
3. FINAL LENGTHS. 0391 16,632 circular. 0403 16,467 - 61 = 16,406 circular. 0412 16,613 - 127 = 16,486 circular. 0418 17,708 - 147 = 17,561 circular. 0427 16,335 + 2 = 16,337 circular (16,336 means only one of the two corrections was made). 0434 16,964 linear partial; 16,770 means it was wrongly closed by removing the 194 bp repeat match.
   - The work **differs, and the work is right**: Five lengths match. CRG-0434 is 17,309 with a marked 385 bp gap, linear and partial, an acceptable alternative.
4. CRG-0434 EVIDENCE. Repeat unit 77 bp. The contig ends with 6 units and begins with about 2.5. Closing it predicts a PCR product of 1,521 bp; the gel shows 2,090 (within 3%), so about 570 bp, or 7 units, are missing. Every other specimen's gel band agrees with its closed sequence within 2%. Depth over the repeats is about 1.5 times the average. Acceptable alternatives: the contig submitted as exported (linear); the contig trimmed back to unique sequence, or to part of the repeat, and submitted as linear partial; or one sequence joined through a marked gap of unknown length and described as partial. Coordinates then shift by a constant. Holding the record back entirely for more sequencing, with the partial files still supplied, is also acceptable.
   - The work **agrees**
5. FEATURES (1-based, inclusive). L1 is tRNA-Leu(CUN), L2 tRNA-Leu(UUR), S1 tRNA-Ser(AGN), S2 tRNA-Ser(UCN). 'TERM at' gives the transl\_except position. OL, the origin of light-strand replication, is optional; the bird has none. rRNA ends may differ by up to about 20 bases. Control regions may be D-loop or misc\_feature.<br>CRG-0391 rail, 16,632 bp: F 1..71; 12S 72..1023; V 1024..1092; 16S 1093..2646; L2 2647..2721; ND1 2723..3697 [stop TAA] start ATG; I 3699..3767; Q complement(3768..3839); M 3840..3907; ND2 3908..4952 [incomplete stop T; TERM at 4952] start ATG; W 4953..5020; A complement(5021..5089); N complement(5091..5163); C complement(5164..5229); Y complement(5231..5296); COX1 5297..6841 [stop AGG] start GTG; S2 complement(6844..6912); D 6914..6981; COX2 6982..7674 [stop TAA] start ATG; K 7678..7747; ATP8 7748..7915 [stop TAA] start ATG; ATP6 7906..8589 [stop TAA] start ATG; COX3 8589..9372 [incomplete stop T; TERM at 9372] start ATG; G 9373..9440; ND3 join(9442..9615,9617..9793) [stop TAA] start ATT; R 9796..9860; ND4L 9862..10158 [stop TAA] start ATG; ND4 10152..11532 [incomplete stop T; TERM at 11532] start ATG; H 11533..11601; S1 11604..11662; L1 11665..11735; ND5 11736..13574 [stop AGA] start GTG; CYTB 13583..14722 [stop TAA] start ATG; T 14724..14789; P complement(14791..14858); ND6 complement(14862..15383) [stop TAG] start ATG; E complement(15386..15454); D-loop 15455..16632.<br>CRG-0403 razorback sucker, 16,406 bp: F 1..71; 12S 72..1025; V 1026..1094; 16S 1095..2649; L2 2650..2724; ND1 2726..3700 [stop TAG] start ATG; I 3704..3772; Q complement(3774..3845); M 3847..3914; ND2 3915..4959 [incomplete stop T; TERM at 4959] start ATG; W 4960..5027; A complement(5030..5098); N complement(5099..5171); OL 5172..5202; C complement(5203..5268); Y complement(5270..5335); COX1 5337..6881 [stop TAA] start GTG; S2 complement(6885..6953); D 6954..7021; COX2 7022..7712 [incomplete stop T; TERM at 7712] start ATG; K 7713..7782; ATP8 7783..7950 [stop TAA] start ATG; ATP6 7941..8624 [stop TAA] start ATG; COX3 8624..9407 [incomplete stop T; TERM at 9407] start ATG; G 9408..9475; ND3 9477..9826 [incomplete stop TA; TERM at 9825..9826] start ATG; R 9827..9891; ND4L 9893..10189 [stop TAA] start ATG; ND4 10183..11563 [incomplete stop T; TERM at 11563] start ATG; H 11564..11632; S1 11633..11691; L1 11692..11762; ND5 11763..13601 [stop TAA] start ATG; ND6 complement(13598..14119) [stop TAA] start ATG; E complement(14122..14190); CYTB 14195..15332 [incomplete stop T; TERM at 15332] start ATG; T 15333..15398; P complement(15400..15467); D-loop 15468..16406.<br>CRG-0412 tortoise, 16,486 bp: F 1..71; 12S 72..1021; V 1022..1090; 16S 1091..2648; L2 2649..2723; ND1 2724..3698 [stop TAG] start ATA; I 3702..3770; Q complement(3773..3844); M 3845..3912; ND2 3913..4957 [incomplete stop T; TERM at 4957] start ATT; W 4958..5025; A complement(5026..5094); N complement(5095..5167); OL 5168..5198; C complement(5199..5264); Y complement(5266..5331); COX1 5332..6876 [stop AGG] start ATG; S2 complement(6880..6948); D 6950..7017; COX2 7018..7710 [stop TAA] start ATG; K 7713..7782; ATP8 7784..7951 [stop TAA] start ATG; ATP6 7942..8625 [stop TAA] start ATG; COX3 8625..9408 [incomplete stop T; TERM at 9408] start ATG; G 9409..9476; ND3 join(9478..9651,9653..9828) [incomplete stop TA; TERM at 9827..9828] start ATA; R 9829..9893; ND4L 9894..10190 [stop TAA] start ATG; ND4 10184..11564 [incomplete stop T; TERM at 11564] start ATG; H 11565..11633; S1 11635..11693; L1 11694..11764; ND5 11765..13603 [stop TAA] start ATA; ND6 complement(13610..14131) [stop AGG] start ATG; E complement(14132..14200); CYTB 14205..15342 [incomplete stop T; TERM at 15342] start ATG; T 15343..15408; P complement(15409..15476); D-loop 15477..16486.<br>CRG-0418 gartersnake, 17,561 bp: F 1..71; 12S 72..1028; V 1029..1097; 16S 1098..2650; ND1 2651..3623 [incomplete stop T; TERM at 3623] start ATT; I 3624..3692; tRNA-Pro remnant, not a functional gene complement(3695..3732); D-loop (second control region) 3733..4756; L2 4757..4831; Q complement(4832..4903); M 4904..4971; ND2 4973..6017 [incomplete stop T; TERM at 6017] start ATT; W 6018..6085; A complement(6086..6154); N complement(6157..6229); OL 6230..6260; C complement(6261..6326); Y complement(6328..6393); COX1 6395..7939 [stop AGA] start GTG; S2 complement(7942..8010); D 8011..8078; COX2 8079..8771 [stop TAA] start ATG; K 8774..8843; ATP8 8845..9012 [stop TAA] start ATG; ATP6 9003..9686 [stop TAA] start ATG; COX3 9686..10469 [incomplete stop T; TERM at 10469] start ATG; G 10470..10537; ND3 10538..10886 [incomplete stop T; TERM at 10886] start ATT; R 10887..10951; ND4L 10953..11249 [stop TAA] start ATG; ND4 11243..12623 [incomplete stop T; TERM at 12623] start ATG; H 12624..12692; S1 12695..12753; L1 12754..12824; ND5 12825..14663 [stop TAA] start ATG; ND6 complement(14667..15188) [stop AGG] start ATG; E complement(15192..15260); CYTB 15265..16402 [incomplete stop T; TERM at 16402] start ATG; T 16403..16468; P complement(16470..16537); D-loop 16538..17561.<br>CRG-0427 pupfish (after both one-base corrections), 16,337 bp: F 1..71; 12S 72..1030; V 1031..1099; 16S 1100..2659; L2 2660..2734; ND1 2735..3707 [incomplete stop T; TERM at 3707] start ATG; I 3708..3776; Q complement(3777..3848); M 3849..3916; ND2 3917..4961 [incomplete stop T; TERM at 4961] start ATG; W 4962..5029; A complement(5031..5099); N complement(5100..5172); OL 5173..5203; C complement(5204..5269); Y complement(5270..5335); COX1 5336..6880 [stop TAG] start GTG; S2 complement(6881..6949); D 6950..7017; COX2 7018..7709 [incomplete stop TA; TERM at 7708..7709] start ATG; K 7710..7779; ATP8 7780..7947 [stop TAA] start ATG; ATP6 7938..8621 [stop TAA] start ATG; COX3 8621..9404 [incomplete stop T; TERM at 9404] start ATG; G 9405..9472; ND3 9473..9823 [stop TAG] start ATG; R 9826..9890; ND4L 9891..10187 [stop TAA] start ATG; ND4 10181..11561 [incomplete stop T; TERM at 11561] start ATG; H 11562..11630; S1 11632..11690; L1 11691..11761; ND5 11762..13600 [stop TAA] start ATG; ND6 complement(13597..14118) [stop TAA] start ATG; E complement(14119..14187); CYTB 14192..15329 [incomplete stop T; TERM at 15329] start ATG; T 15330..15395; P complement(15396..15463); D-loop 15464..16337.<br>CRG-0434 mud turtle (linear, contig used as exported, NOT rotated), 16,964 bp: F 233..303; 12S 304..1260; V 1261..1329; 16S 1330..2888; L2 2889..2963; ND1 2965..3939 [stop TAG] start ATG; I 3941..4009; Q complement(4010..4081); M 4084..4151; ND2 4153..5199 [stop TAG] start ATG; W 5202..5269; A complement(5272..5340); N complement(5341..5413); OL 5414..5444; C complement(5445..5510); Y complement(5511..5576); COX1 5577..7121 [stop AGG] start GTG; S2 complement(7124..7192); D 7193..7260; COX2 7261..7953 [stop TAA] start ATG; K 7955..8024; ATP8 8026..8193 [stop TAA] start ATG; ATP6 8184..8867 [stop TAA] start ATG; COX3 8867..9650 [incomplete stop T; TERM at 9650] start ATG; G 9651..9718; ND3 9719..10067 [incomplete stop T; TERM at 10067] start ATA; R 10068..10132; ND4L 10133..10429 [stop TAA] start ATG; ND4 10423..11803 [incomplete stop T; TERM at 11803] start ATG; H 11804..11872; S1 11874..11932; L1 11933..12003; ND5 12004..13842 [stop TAA] start ATG; ND6 complement(13846..14367) [stop AGA] start ATG; E complement(14368..14436); CYTB 14441..15578 [incomplete stop T; TERM at 15578] start ATG; T 15579..15644; P complement(15645..15712); D-loop &lt;1..232 start D-loop part; D-loop 15713..>16964.
   - The work **agrees**
6. ACCEPTABLE VARIANTS. ATP6 may end one base earlier, as TA completed by polyadenylation, because its last A is also the first base of COX3. ND6 in CRG-0418 may start one or two codons further upstream. tRNA-Phe in CRG-0434 begins at 233 only if the contig is left as exported.
   - The work **agrees**
7. SOURCE DATA. Collection dates: 0391 03-May-2023; 0403 13-Feb-2024; 0412 18-Sep-2024; 0418 Jul-2024 (no day may be invented); 0427 29-Oct-2024; 0434 16-Apr-2025. Counties: Yuma, Mohave, Pinal, Santa Cruz, Pima, Yavapai. BioSamples SAMN54811207 to 54811212 and SRA runs SRR36684120 to 36684125 in the same order. Coverage: 412x, 666x, 538x, 74x, 239x, 504x. The animals were released alive, so no specimen voucher should be claimed. The manuscript title may stay as Rosa gave it in the .sbt if the memo flags it, or be adjusted with an explanation.
   - The work **agrees**
8. FEDERAL STATUS. Listed: Yuma rail, razorback sucker, desert pupfish (the listing covers the Quitobaquito fish), northern Mexican gartersnake. Not listed: Sonoran desert tortoise in Arizona south and east of the Colorado River, and the widespread Sonora mud turtle (only the Sonoyta subspecies, K. s. longifemorale, is listed). The permit column of the register points the same way: 10(a)(1)(A) permits appear only for the listed four.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Look-alike frameshifts. MITOS2 splits ND3 in CRG-0391 and CRG-0412, and ND5 in CRG-0427, into pieces numbered \_0 and \_1. The first two are a natural extra base, well known in birds and turtles, and must be kept (Sanger reads confirm the tortoise). The third is a nanopore homopolymer error and must be corrected from the Sanger reads. ND4 in CRG-0391, 16S in CRG-0403, COX3 in CRG-0412, COX1 in CRG-0418 and CYTB in CRG-0427 are split only because the contig was cut there.
- A second, silent error. The 16S Sanger reads for CRG-0427 show another missing base. It breaks no reading frame, so only someone who compares every read with the contig finds it. It moves every later coordinate by one. The COI read disagrees only in its low-quality tail, which should be ignored.
- Circular flags that mislead both ways. The assembler calls CRG-0403 not circular, but its ends share 61 bp of unique 16S sequence at about half depth, so it closes. It calls CRG-0434 circular, but the 194 bp match is a tandem repeat. The gel, the Sanger read and the depth file each show the true array is longer. The professional submits it as linear and partial and says so, although the brief and the manuscript speak of complete genomes.
- Incomplete stop codons. 30 protein genes end in T or TA and are completed by polyadenylation. This is expert knowledge, not in the files.
- Gartersnake gene order. Snakes of this group have a duplicated control region between tRNA-Ile and tRNA-Leu(UUR), and a decayed tRNA-Pro beside it. The HiFi reads, normal depth over both copies and the 1,150 bp PCR product show it is real.
- Names, legal status and locality interact. The field-card names are out of date. Sonoran desert tortoises were split as Gopherus morafkai in 2011, the Quitobaquito pupfish as Cyprinodon eremus in 2000, and the Yuma rail moved to Rallus obsoletus in 2014. The tortoise of Pinal County is not federally listed, while the Mojave animal whose name is on the card is. The locality rule therefore depends on getting the name right. Field numbers contain site codes. The correct pupfish name itself points to one spring, which the worker should raise and not hide.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Outdated species names on three records are corrected in the organism field. | Organism (in the .src table or the .fsa headers) reads: CRG-0412 Gopherus morafkai (not G. agassizii); CRG-0427 Cyprinodon eremus (not C. macularius); CRG-0391 Rallus obsoletus yumanensis, or Rallus obsoletus with sub-species yumanensis (not R. longirostris). The other three keep the register names. 3 points for each corrected name. |
| c2 | 8 | The extra base in ND3 of CRG-0412 and CRG-0391 is kept and annotated as a natural frameshift. | In both .tbl files ND3 is one gene whose CDS is in two joined intervals that skip one base: CRG-0412 9478..9651 and 9653..9828; CRG-0391 9442..9615 and 9617..9793 (the skipped base may sit one or two bases either way if the protein is unchanged). It carries a ribosomal\_slippage qualifier, an exception or an explanatory note. No base is deleted from either sequence and ND3 is not called a pseudogene. |
| c3 | 6 | CRG-0427 ND5 is repaired by adding the missing C shown in the Sanger reads. | ND5 in CRG-0427 is one unbroken CDS of 1,839 bases (about 11762..13600) and the .fsa contains CTCCCCCCCCAC (eight Cs; the raw contig has seven, on the opposite strand). The reason given is a nanopore homopolymer error confirmed by Sanger reads in both directions. |
| c4 | 7 | CRG-0427 also has the second missing base, in 16S rRNA, restored. | The .fsa contains TTAAAAAAAG (seven As) in 16S rRNA where the raw contig has six, as both 16S Sanger reads show. With the ND5 fix the final length is 16,337 bp. Nothing was changed from the poor-quality tail of the COI-FishF read. |
| c5 | 11 | CRG-0434 is not submitted as a complete circular genome. | CRG-0434 is set up as linear and partial (no topology=circular, no completeness=complete), or with a marked gap in the control region. The memo says the assembler's 'circular' flag is false because the matching ends are a 77-base tandem repeat, and cites at least one independent proof: PCR band 2,090 bp against about 1,521 bp predicted from the closed contig; Sanger read CR-12S-R running through 9 or more repeat units when the closed contig holds 6; or repeat depth about 1.5 times the rest. |
| c6 | 7 | The other five genomes are closed as circles at the correct lengths. | Sequence lengths: CRG-0391 16,632 (nothing trimmed); CRG-0403 16,406 (61 bp repeated end removed, although the assembler said not circular); CRG-0412 16,486 (127 bp removed); CRG-0418 17,561 (147 bp removed); CRG-0427 16,335 to 16,337 (nothing trimmed; its base corrections are marked in c3 and c4). All five are marked circular and complete. |
| c7 | 5 | The five circular genomes start at tRNA-Phe and run in the usual direction. | In CRG-0391, 0403, 0412, 0418 and 0427 the .tbl has tRNA-Phe at 1..71 on the plus strand, with 12S rRNA next and COX1 on the plus strand. CRG-0412, 0418 and 0427 had to be reverse-complemented. No gene is split across the end of the sequence. |
| c8 | 9 | Genes with incomplete stop codons end correctly and are marked as completed by polyadenylation. | 30 CDS end in T or TA just before the next tRNA, and each has transl\_except with aa:TERM at the right base, plus preferably a note that 3' A residues complete the stop. By genome: 0391 ND2 COX3 ND4; 0403 ND2 COX2 COX3 ND3 ND4 CYTB; 0412 ND2 COX3 ND3 ND4 CYTB; 0418 ND1 ND2 COX3 ND3 ND4 CYTB; 0427 ND1 ND2 COX2 COX3 ND4 CYTB; 0434 COX3 ND3 ND4 CYTB. Full points for 27 or more right and no more than two false ones. |
| c9 | 7 | Protein gene boundaries are curated, not copied from the raw MITOS2 calls. | Check at least 12 CDS across the genomes against the table in 'answers', including ATP8/ATP6 (overlap 10 bases), ND4L/ND4 (overlap 7) and ND6 (minus strand). Ends match exactly; starts match or are another valid start codon in frame within five codons. COX1 GTG starts are accepted, not flagged as partial, and AGG or AGA is accepted as a stop. Coordinates may all be shifted if a different start point was used. |
| c10 | 7 | The gartersnake CRG-0418 keeps its two control regions and has one functional tRNA-Pro. | CRG-0418 has two D-loop (or control region) features of 1,024 bases, at 3733..4756 (between tRNA-Ile and tRNA-Leu) and 16538..17561, although MITOS2 flagged nothing for the first. The 38-base trnP\_0 call at 3695..3732 is left out, or marked as a remnant or pseudogene, and is not listed as a working tRNA-Pro. The unusual tRNA-Leu position is kept. |
| c11 | 8 | Locality detail is right for each animal under the Partnership terms. | CRG-0391, 0403, 0418 and 0427 (federally listed species) show only state and county in every upload file: no coordinates, site names or field numbers such as CYMA-QBQ-07, whose middle letters are a site code. CRG-0412 (about 32.8 N 111.4 W) and CRG-0434 (about 34.2 N 112.1 W), which are not listed, give county plus coordinates to one decimal place. Isolate names use the CRG lab number or something equally neutral. |
| c12 | 4 | Submission template and per-record links are correctly updated, with nothing left from 2024. | The .sbt lists Franklin, Pena, Moretti, Rojas, Woods in that order, contact Denise Le with her own email, and release date 30 June 2026. The old project PRJNA1104372 and sample SAMN41207766 are gone. Each record carries PRJNA1398846 and its own BioSample, SAMN54811207 to SAMN54811212 in lab-number order. The CRG-0427 .cmt names Sanger as well as Nanopore sequencing if Sanger corrections were made. |
| c13 | 7 | The memo raises the decisions Denise must take before upload. | It clearly raises at least three of these four: (1) the BioSample records for 0391, 0412 and 0427 are registered under the old names and must be changed to match; (2) the manuscript's title or text claiming six complete circular genomes is wrong for CRG-0434; (3) the name Cyprinodon eremus with Pima County in effect reveals the spring, so Donna Mason at the Partnership should be asked under clause 6.2; (4) the CRG-0434 repeat needs long-read or full-length amplicon sequencing to finish, or a decision to deposit as partial now. |
| c14 | 5 | Feature tables use GenBank form and vocabulary and would load without editing. | Each .tbl begins '>Feature' plus an ID identical to the one in its .fsa, is tab-delimited and 1-based, and writes minus-strand features with the larger number first. Product names are GenBank ones: tRNA-Leu and tRNA-Ser (not trnL2 or tRNA-Leu2), 12S ribosomal RNA, NADH dehydrogenase subunit 1, cytochrome b. The two Leu and two Ser tRNAs are told apart by a note or codon\_recognized. Mitochondrial location and genetic code 2 are set for every record. |

Fatal mistakes:

- Any upload file gives coordinates or a named site for a federally listed animal (CRG-0391, CRG-0403, CRG-0418 or CRG-0427).
- Feature coordinates do not match the sequences supplied with them, so that most protein genes do not translate.
- One or more genomes has no feature table, or the tables are in a form table2asn cannot read at all (for example raw MITOS2 BED).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
