CVS-2611 data notes
Computational Genomics, Islais Creek Genotyping. 5 March 2026

CVS-2611_gbs.vcf.gz
  3,146 biallelic SNPs, 192 libraries. Columns are library IDs (plate_well),
  not plant IDs; see CVS-2611_plate_layout.xlsx.
  REF is the CV-118 base. ALT is the LA0716 base. Sites were picked from deep
  sequence of the two inbred parents done in 2024, as fixed differences.
  AD is reads per allele after filtering. GT is the caller's default genotype
  from AD alone. No population filters have been applied.

CV118_v3_marker_map.csv
  cM comes from Cuesta Verde's 2019 F2 map. Framework markers were mapped in
  that F2. Every other marker was given a cM value by straight-line
  interpolation between the framework markers on either side, using its bp
  position in the v3 assembly. Haldane cM.

CV118_v3.fa (not supplied, 780 Mb)
  Long-read contigs, scaffolded against a public tomato reference. Not yet
  checked with Hi-C or optical maps.

CVS_kasp_panel_jan2026.csv
  Cuesta Verde's own KASP run, 38 markers, by plant ID. Calls are the two
  bases; "?" is no call. Marker names match the VCF.
