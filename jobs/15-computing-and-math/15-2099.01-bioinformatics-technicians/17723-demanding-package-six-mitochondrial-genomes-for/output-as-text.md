# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GLC\_Task6\_cover\_memo.docx

[Open the file](output/GLC_Task6_cover_memo.docx) · Word document, 40 KB

**Memorandum**

**To:** Denise Le, Genomics Data Manager **From:** Oscar Burke, Bioinformatics Technician **Date:** 9 March 2026  
**Subject:** GenBank submission package, GLC Task Order 6 mitochondrial genomes

The package holds all six records. **Five are complete circular genomes. The sixth, CRG-0434, is not**, and I have prepared it as a partial record. **CRG-0427 should not be uploaded until the Partnership has answered a locality question** (item 1). The other points to settle before Friday are three species names and the sample records that go with them (item 2).

##### Records

| **Record** | **Organism name in record (common name)**        | **Received (bp)** | **Final (bp)** | **What was done to the sequence**                              |
|------------|--------------------------------------------------|-------------------|----------------|----------------------------------------------------------------|
| CRG-0391   | *Rallus obsoletus yumanensis* (Yuma rail)        | 16,632            | 16,632         | Start point moved only.                                        |
| CRG-0403   | *Xyrauchen texanus* (razorback sucker)           | 16,467            | 16,406         | 61 bp end duplicate removed.                                   |
| CRG-0412   | *Gopherus morafkai* (Sonoran desert tortoise)    | 16,613            | 16,486         | 127 bp end duplicate removed; strand reversed.                 |
| CRG-0418   | *Thamnophis eques megalops* (gartersnake)        | 17,708            | 17,561         | 147 bp end duplicate removed; strand reversed.                 |
| CRG-0427   | *Cyprinodon eremus* (Quitobaquito pupfish)       | 16,335            | 16,337         | Strand reversed; two missing bases restored.                   |
| CRG-0434   | *Kinosternon sonoriense sonoriense* (mud turtle) | 16,964            | 17,309\*       | 40 bp end duplicate removed; 385 bp gap inserted. **Partial.** |

\* 16,924 bp of determined sequence plus a gap of estimated length. Every record now starts at tRNA-Phe and reads in the customary direction.

##### Changes to the sequences, and why

- **End duplicates (0403, 0412, 0418, 0434).** The assembler wrote the same stretch at both ends of a circle, which would have counted it twice. CRG-0403 was flagged “not circular”, but its ends are identical over 61 bp and the 16S rRNA gene reads whole across the join, so I treat it as circular. CRG-0391 and CRG-0427 had no duplicate; ND4 and CYTB read whole across their joins.

- **CRG-0427, two single-base corrections.** Nanopore assemblies often lose a base in runs of one letter. Both Sanger reads at each site, at high quality, show one more A in the 16S rRNA gene (final positions 1890–1896) and one more C in ND5 (13087–13094). Without the C, ND5 is broken in two.

- **CRG-0434, gap in the control region.** A 77 bp unit repeats here, and the short reads cannot span it. The assembly shows 8 copies. One Sanger read runs through at least 9 without reaching the far side, read depth there suggests about 12, and the PCR band (2,090 bp against 1,673 in the assembly) suggests 13 or 14. I set the gap at five further copies (13 in total), filled with N, not invented sequence. The count is an estimate, so the record is marked linear and partial.

- **Left as they were.** The extra base in ND3 of CRG-0391 and CRG-0412 is a known natural feature in birds and turtles, not an error (Sanger reads confirm it in 0412); the records annotate it as ribosomal slippage. The second control region in CRG-0418 is also real: PCR bands match both copies.

##### Changes to the information, and why

- **Names.** The stewardship terms (3.4) ask for current taxonomy. The Yuma clapper rail is now *Rallus obsoletus yumanensis*. Desert tortoises east of the Colorado River are *Gopherus morafkai*, not *G. agassizii*. The Quitobaquito pupfish is *Cyprinodon eremus*, not *C. macularius*.

- **Localities (terms 4.2, 4.3).** The rail, sucker, gartersnake and pupfish are federally listed, so their records give the county only. (The register’s permits agree: a federal permit for these four only.) The tortoise (32.8 N 111.4 W) and mud turtle (34.2 N 112.1 W) are not, so theirs give county and rounded coordinates. Field numbers contain site codes; I used lab numbers instead and left out permits and remarks.

- **Annotation.** I reviewed every MITOS2 call. Start positions moved in 46 of the 78 protein genes, split genes were joined, stop codons completed, rRNA ends set against the neighbouring genes, and control regions added. Each record has 13 protein genes, 22 tRNAs and 2 rRNAs. In CRG-0418 a partial extra tRNA-Pro is labelled a pseudogene.

- **Template.** You are the contact; authors and title are as Rosa gave them; release date is 30 June 2026. The 2024 bat project links are removed, and each .fsa file carries its own BioProject, BioSample and SRA numbers. Coverage figures are from Wanda’s table.

##### For decision before upload

1.  **Partnership (Donna Mason): may CRG-0427 be named *C. eremus* with Pima County?** Quitobaquito is this fish’s only natural U.S. locality, so the correct name alone identifies the site, which term 4.2 forbids for a listed species. Term 6.2 requires us to raise this before deposit. I recommend the correct name and county, with Donna’s written agreement. If she has not replied by Friday, take the three CRG-0427 files and its line in the .src file out of the folder and upload the other five. Leaving out the county would not help, because the name itself gives the site; if she objects, the record has to be held back.

2.  **You: do you accept the three new names, and will you have BioSamples SAMN54811207, -209 and -211 corrected to match?** They still carry the field-card names, and GenBank is likely to query a mismatch. I recommend asking NCBI before Friday, but holding -211 for Donna’s answer. Term 6.1 allows 60 days (to 8 May). Please also check there for coordinates (due on -209 and -212) and for any field numbers; I have seen only the register’s summary. The tortoise and pupfish names rest on where the animals were caught; I could not compare them with GenBank, so a quick BLAST is worthwhile. If you keep *G. agassizii*, remove the tortoise’s coordinates.

3.  **Rosa: is she content for CRG-0434 to go in as partial?** Her title and text say all six are complete, which the data do not support. I recommend depositing it as partial now and updating it later; the alternative is to hold it back. Her text also says “37 genes and the control region” for each, but CRG-0418 has two control regions. For her Table 1, CRG-0434 is “about 17.3 kb, 16,924 bp determined”. If the title changes, it appears once in the .sbt file.

4.  **Wanda: can CRG-0434 be finished, and is she satisfied with CRG-0427?** For 0434, long-read sequencing of the existing 2.1 kb PCR product would count the repeats; only 44 ng of extract remains. For 0427, Sanger reads cover parts of 16S, ND5 and COX1. The other protein genes read through cleanly, but letter runs in 12S, the rest of 16S, the tRNAs and the control region are unchecked. Neither point need delay Friday.

##### Loading

I did not have table2asn, so the files have not been through NCBI’s validator. My own checks found that all 78 protein genes translate without internal stops and that nothing in the sequences changed beyond the edits above. Suggested command, run in the unzipped folder:

> table2asn -indir . -outdir out -t GLC_Task6.sbt -src-file GLC_Task6.src -T -V vb

Create “out” first. Then check that CRG-0434 shows an assembly gap at 16348–16732 and that each record shows its own BioSample.

## GLC\_Task6\_GenBank\_submission.zip

[Open the file](output/GLC_Task6_GenBank_submission.zip) · ZIP archive, 42 KB

```
CRG-0391.fsa  (17,105 bytes)
CRG-0403.fsa  (16,866 bytes)
CRG-0412.fsa  (16,947 bytes)
CRG-0418.fsa  (18,045 bytes)
CRG-0427.fsa  (16,796 bytes)
CRG-0434.fsa  (17,794 bytes)
CRG-0391.tbl  (2,975 bytes)
CRG-0403.tbl  (3,284 bytes)
CRG-0412.tbl  (3,273 bytes)
CRG-0418.tbl  (3,461 bytes)
CRG-0427.tbl  (3,284 bytes)
CRG-0434.tbl  (3,353 bytes)
CRG-0391.cmt  (192 bytes)
CRG-0403.cmt  (188 bytes)
CRG-0412.cmt  (192 bytes)
CRG-0418.cmt  (178 bytes)
CRG-0427.cmt  (234 bytes)
CRG-0434.cmt  (192 bytes)
GLC_Task6.src  (710 bytes)
GLC_Task6.sbt  (1,857 bytes)
```
