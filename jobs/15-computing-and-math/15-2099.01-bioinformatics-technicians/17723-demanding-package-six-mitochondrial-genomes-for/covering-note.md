Denise,

The submission package (.zip) and the two-page cover memo are ready. All six genomes are in the package, but one needs the Partnership's answer before it can go and one is not complete. I did not have table2asn here, so NCBI's validator has not yet seen the files. My own checks found that all 78 protein genes translate cleanly.

**To settle before Friday**
1. **CRG-0427, pupfish: hold until Donna Mason replies.** The current name is *Cyprinodon eremus*. Its only natural U.S. locality is Quitobaquito, so the name itself gives away the site of a listed species, which the stewardship terms forbid. If she has not answered by Friday, take its three files and its line in the .src file out, and load the other five.
2. **Three species names: please confirm.** I updated the rail to *Rallus obsoletus yumanensis*, the tortoise to *Gopherus morafkai*, and the pupfish as above. Their BioSamples still carry the old names and need correcting. The tortoise and pupfish names rest on where the animals were caught, so a quick BLAST is worthwhile.
3. **CRG-0434, mud turtle: ask Rosa to accept a partial record.** A repeat in the control region is longer than the assembly shows, and the data cannot fix the exact number of copies. I marked a gap of estimated length. Her title and text say all six genomes are complete, which the data do not support for this one.

**Final lengths**

| Record | Length (bp) |
|---|---|
| CRG-0391 | 16,632 |
| CRG-0403 | 16,406 |
| CRG-0412 | 16,486 |
| CRG-0418 | 17,561 |
| CRG-0427 | 16,337 |
| CRG-0434 | 17,309, of which 16,924 is determined sequence |

**Main changes**
- I removed duplicated ends from four contigs.
- I restored two bases in CRG-0427 that the Sanger reads support.
- I corrected the start of 46 protein genes.
- Only the tortoise and mud turtle records carry coordinates, rounded to one decimal place. The four listed species give the county only.

The memo has the reasons, two non-urgent questions for Wanda, and a suggested table2asn command. When you run it, please check that CRG-0434 shows its assembly gap and that each record shows its own BioSample.

Oscar

Files are in output/:
- GLC_Task6_GenBank_submission.zip
- GLC_Task6_cover_memo.docx
