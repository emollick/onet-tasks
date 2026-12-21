THMC-CRPA-2026  sequencing files
Ravi Fuller, Microbial Genomics, Larkmont Reference Laboratories, Portland
2 November 2026

FILES
  THMC_ST111_joint_calls.vcf.gz   joint variant calls, every library that typed as ST111 or mapped
                                  like it (coverage of the reference above 95%, or low depth
                                  with ST111 alleles), both plates
  LMG-PA-REF111.gff3.gz           annotation of the reference
  LMG-PA-REF111_mask.bed          prophage, IS/repeat and rRNA regions (BED, 0-based)
  qc_mlst_summary.tsv             run QC, assembly statistics, MLST, in silico serotype
  amr_genes.tsv                   acquired and intrinsic resistance genes from the assemblies
  Larkmont_plate_manifest.xlsx    Larkmont ID to submitter specimen, plate and well

REFERENCE
  LMG-PA-REF111 is our closed ST111 genome (6,812,406 bp, one chromosome, no plasmid), from a
  2016 isolate that is not part of this investigation. The FASTA is on the server; you do not
  need it to use the VCF. The same strain is the positive control on every plate.

HOW IT WAS RUN
  Illumina 2x150. Plate 1 libraries: bead-linked tagmentation. Plate 2 was our first plate on
  the enzymatic fragmentation kit.
  Reads trimmed, mapped with bwa-mem, duplicates marked, called jointly with freeBayes (haploid).
  GT is the majority allele. DP below 8 is set to no call ("."). RO and AO are the read counts.
  The call set is as it came out of the caller. The FILTER column is empty and the mask has not
  been applied.
  MLST: "~n" means closest to allele n but not identical. "-" means no ST could be assigned.
  blaVIM-2 sits in a chromosomal class 1 integron in all of the ST111 isolates here.

QC
  Depth target 40x. Both no-template controls clean. Both positive controls passed
  (acceptance: correct ST, no more than 10 SNPs from the reference outside the mask).
  The four isolates of other STs were not mapped. See the MLST table.
