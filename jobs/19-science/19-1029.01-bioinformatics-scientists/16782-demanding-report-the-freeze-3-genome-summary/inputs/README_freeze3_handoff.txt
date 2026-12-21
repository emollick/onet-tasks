Freeze 3 hand-off
Arjun Salazar, 2026-04-10

freeze3_manifest.csv
  One row per tube, 384 tubes, 8 plates of 48. Export from the LIMS. Group, sex
  and birth year are what the participant gave at enrolment. Wells run down the
  columns: A01, B01 ... H01, A02 ...
  first_freeze = the freeze the tube was sequenced for.

freeze3_sample_metrics.tsv
  Whole genome, GRCh38, PASS sites, one row per tube, order is whatever the
  scheduler gave me. All 384 were called together, Freeze 2 tubes included
  (re-called from the original CRAMs with the same pipeline version).
  n_singleton = variants with one copy among the 384 tubes, carried by this one.
  chrX_ploidy / chrY_ploidy = depth on the chromosome relative to autosomes, x2.
  inferred_sex = female if chrX_ploidy > 1.5, else male if chrY_ploidy > 0.7,
  else undetermined. I have not gone through these against the manifest.

freeze3_king.kin0
  KING --kinship, autosomes, pairs with kinship above 0.0442. Everything not
  listed is below that.

declared_relatives.csv
  What participants told us at enrolment, by participant number.

freeze3_preview_windows.vcf.gz
  Joint calls for the two open-download windows, all 384 tubes, GRCh38:
    chr20:35,400,001-35,800,000
    chrX:2,600,001-3,100,000
  As it came out of the joint caller and VQSR. INFO/AC and INFO/AN are for all
  384. Multi-allelic sites are not split.

freeze3_callable.bed
  Callable regions inside the windows. BED, so 0-based start.

consent_log_to_2026-04-10.csv
  From Peggy's tracker, everything since the first enrolment that touched a
  participant record.

bcftools is not on the stats machine. Python is.
