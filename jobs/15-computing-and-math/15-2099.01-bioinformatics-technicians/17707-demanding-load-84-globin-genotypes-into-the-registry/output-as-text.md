# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LKM-204\_GVR\_load\_workbook\_v3.xlsx

[Open the file](output/LKM-204_GVR_load_workbook_v3.xlsx) · Excel workbook, 26 KB

**Sheet: NEW\_VARIANT**

| temp\_id | gene | hgvs\_c | hgvs\_p | hgvs\_g\_grch38 | chrom | pos\_grch38 | ref | alt | variant\_type | legacy\_name | common\_name | class | first\_subject | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N01 | HBB | c.\*110T&gt;C | p.? | NC\_000011.10:g.5225488A&gt;G | 11 | 5225488 | A | G | SNV | Poly A (T&gt;C), AATAAA&gt;AACAAA |   | BPLUS | 101-009 | VCF 11:5246718 A&gt;G on GRCh37, lifted to GRCh38. Same change reported in words for 112-004. Not GVR-00071 (c.\*111A&gt;G) or GVR-00068 (c.\*113A&gt;G). Class: poly A signal change, reduced normal output. |
| N02 | HBB | c.\[-138C&gt;T;20A&gt;T\] | p.(Glu7Val) | NC\_000011.10:g.\[5227002T&gt;A;5227159G&gt;A\] |   |   |   |   | COMPLEX | -88 (C&gt;T) with Cd 6 (A&gt;T), in cis | Hb S with -88 (C&gt;T) in cis | STRUCT\_BPLUS | 101-013 | Both changes on one chromosome by read-backed phase (both 1\|0, phase set 5248231). Parts are held as GVR-00057 and GVR-00004; this combination is not held. Class: carries Hb S plus a promoter change that lowers output (Hb S 33.5%). |
| N03 | HBB | c.93-21\_96del | p.? | NC\_000011.10:g.5226796\_5226820del | 11 | 5226795 | GCAGCCTAAGGGTGGGAAAATAGACC | G | DEL | IVS-I 3' end (-25 bp) |   | B0 | 107-008 | VCF 11:5248025 25 bp deletion on GRCh37, lifted to GRCh38. Removes the IVS-I acceptor site and the first 4 nt of exon 2. Class: no normal splicing. |
| N04 | HBB | c.217dup | p.(Ser73LysfsTer2) | NC\_000011.10:g.5226675dup | 11 | 5226674 | C | CT | DUP | Cd 71/72 (+A) |   | B0 | 107-009 | VCF 11:5247834 C&gt;CT on GRCh37, lifted to GRCh38. Same change reported as Cd 71/72 (+A) for 305-005. Class: frameshift, early stop. |
| N05 | HBB | c.22G&gt;A | p.(Glu8Lys) | NC\_000011.10:g.5227000C&gt;T | 11 | 5227000 | C | T | SNV | Cd 7 (G&gt;A) | Hb G-Siriraj | STRUCT | 110-001 | Report: beta 7(A4) GAG&gt;AAG, "beta Glu7Lys", counted without the initiator Met. This is HGVS residue 8. It is NOT Hb C (GVR-00007, c.19G&gt;A, p.(Glu7Lys)), which is beta 6(A3). |
| N06 | HBB | c.67G&gt;A | p.(Glu23Lys) | NC\_000011.10:g.5226955C&gt;T | 11 | 5226955 | C | T | SNV | Cd 22 (G&gt;A) | Hb E-Saskatoon | STRUCT | 110-004 | Report: beta 22(B4) GAA&gt;AAA, Glu&gt;Lys. It is NOT Hb E (GVR-00014, c.79G&gt;A, beta 26). |
| N07 | HBB | c.316-2A&gt;G | p.? | NC\_000011.10:g.5225728T&gt;C | 11 | 5225728 | T | C | SNV | IVS-II-849 (A&gt;G) |   | B0 | 201-008 | Class: invariant AG of the IVS-II acceptor site lost. |
| N08 | HBB | c.76\_92+27del | p.? | NC\_000011.10:g.5226904\_5226947del | 11 | 5226902 | AAACCTGTCTTGTAACCTTGATACCAACCTGCCCAGGGCCTCACC | A | DEL | 44 bp deletion (Cd 25 to IVS-I-27) |   | B0 | 203-003 | Report: 44 bp deletion, last 17 nt of exon 1 and first 27 nt of IVS-I, confirmed by sequencing. Class: IVS-I donor site removed. |
| N09 | HBB | c.85dup | p.(Leu29ProfsTer16) | NC\_000011.10:g.5226939dup | 11 | 5226936 | A | AG | DUP | Cd 27/28 (+C) |   | B0 | 305-009 | Inserted C lies in a run of three C (c.83 to c.85); named at the 3' end. Class: frameshift, early stop. |
| N10 | HBB | c.2T&gt;C | p.(Met1?) | NC\_000011.10:g.5227020A&gt;G | 11 | 5227020 | A | G | SNV | Initiation codon (ATG&gt;ACG) |   | B0 | 305-011 | Other start-codon changes held are GVR-00016 (c.2T&gt;G) and GVR-00052 (c.1A&gt;G). Class: start codon lost. |
| N11 | HBB | c.-81A&gt;G | p.? | NC\_000011.10:g.5227102T&gt;C | 11 | 5227102 | T | C | SNV | -31 (A&gt;G) |   | BPLUS | 305-013 | Class: TATA box change, reduced normal output. |
| N12 | HBB | c.51del | p.(Lys18ArgfsTer2) | NC\_000011.10:g.5226971del | 11 | 5226970 | TG | T | DEL | Cd 16 (-C) |   | B0 | 402-005 | Reported as c.51delC. Class: frameshift, early stop. |
| N13 | HBB | c.112del | p.(Trp38GlyfsTer24) | NC\_000011.10:g.5226781del | 11 | 5226779 | CA | C | DEL | Cd 36/37 (-T) |   | B0 | 402-006 | Reported as c.111delT. T is repeated at c.111 and c.112; HGVS names the 3' position. Class: frameshift, early stop. |
| N14 | HBB | c.92+2T&gt;C | p.? | NC\_000011.10:g.5226928A&gt;G | 11 | 5226928 | A | G | SNV | IVS-I-2 (T&gt;C) |   | B0 | 402-007 | Class: invariant GT of the IVS-I donor site lost. |
| N15 | HBB | c.36del | p.(Thr13LeufsTer7) | NC\_000011.10:g.5226987del | 11 | 5226985 | TA | T | DEL | Cd 11 (-T) |   | B0 | 402-008 | Reported as c.35delT. T is repeated at c.35 and c.36; HGVS names the 3' position. Class: frameshift, early stop. |
| N16 | HBB | c.380\_396del | p.(Val127GlufsTer8) | NC\_000011.10:g.5225649\_5225665del | 11 | 5225645 | TCTGATAGGCAGCCTGCA | T | DEL | Cd 126-131 (-17 bp) |   | B0 | 402-011 | Reported as c.377\_393del17. CAG occurs at c.377-379 and c.394-396, so HGVS names the 3' position; same resulting sequence. Class: exon 3 frameshift. The stratum of 402-011 (T2) does not depend on this class. |

**Sheet: SUBJECT\_ALLELE**

| subject\_id | allele\_no | registry\_id | hgvs\_c\_or\_name | zygosity | basis | source\_file | comment |
|---|---|---|---|---|---|---|---|
| 101-001 | 1 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | No Hb A; Hb F 6.8%. |
| 101-001 | 2 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-002 | 1 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | No Hb A. Hb F 20.2% with MCV 104 on hydroxyurea; Hb A2 3.4% does not fit an HPFH deletion. |
| 101-002 | 2 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-003 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Adjacent bases, read together at VCF 5248231 (1/2): S and C are on different reads. |
| 101-003 | 2 | GVR-00007 | c.19G&gt;A | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-004 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 101-004 | 2 | GVR-00054 | c.-79A&gt;G | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 101-005 | 1 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | No Hb A. Hb F 22.4% with MCV 102 on hydroxyurea. Minor 1.4% peak in the A2' zone suggests a delta-globin variant (Hb A2', GVR-00039); not a beta-globin allele, so not entered as one. |
| 101-005 | 2 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-006 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Same codon, read together at VCF 5248231 (1/3): S and the deletion are on different reads. |
| 101-006 | 2 | GVR-00089 | c.20del | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-007 | 1 | GVR-00004 | c.20A&gt;T | HEMI | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Called homozygous in the VCF because the other chromosome has no HBB gene. One copy only. Father Hb S trait. |
| 101-007 | 2 | GVR-00088 | HPFH-2 (Ghanaian) | HET | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | HPFH-2 junction fragment present in the subject by gap-PCR. Mother Hb F 24.6%, no Hb S. |
| 101-008 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 101-008 | 2 | GVR-00057 | c.-138C&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 101-009 | 1 | GVR-00004 | c.20A&gt;T | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Reads not phased. Hb A 17.8% with Hb S 72.1%: the normal Hb comes from the thalassaemia chromosome, so the two changes are on separate chromosomes. |
| 101-009 | 2 | N01 | c.\*110T&gt;C | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-010 | 1 | GVR-00004 | c.20A&gt;T | UNDETERMINED | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Called homozygous, but this assay does not detect large deletions. One or two copies of S not established. |
| 101-010 | 2 | UNK | not identified | UNDETERMINED | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Either a second Hb S or a large deletion. Hb F 28.6%, Hb A2 1.8%, never on hydroxyurea, parents not available. |
| 101-011 | 1 | GVR-00004 | c.20A&gt;T | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Reads not phased. No Hb A, so neither chromosome is normal: the two changes are on separate chromosomes. |
| 101-011 | 2 | GVR-00127 | c.315+1G&gt;A | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-012 | 1 | GVR-00004 | c.20A&gt;T | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Different phase sets. Hb S 50.2%, Hb D 44.3%, no Hb A: the two changes are on separate chromosomes. |
| 101-012 | 2 | GVR-00010 | c.364G&gt;C | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 101-013 | 1 | N02 | c.\[-138C&gt;T;20A&gt;T\] | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Read-backed phase puts -88 (C&gt;T) and Hb S on the SAME chromosome. One complex allele, not S/beta-plus. |
| 101-013 | 2 | WT | WT | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | No disease change on the other chromosome; Hb A 62.7% with Hb S 33.5%, no transfusion recorded. |
| 104-001 | 1 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Hb A 65.8% is donor blood (transfused 10 days before sampling). Hb F is 2.2% against Hb S 28.9%, too low for an HPFH deletion. |
| 104-001 | 2 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 104-002 | 1 | GVR-00004 | c.20A&gt;T | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Different phase sets. Two abnormal bands (55.4% and 39.9%) and no Hb A: S and O-Arab are on separate chromosomes, not Hb S-Oman. |
| 104-002 | 2 | GVR-00013 | c.364G&gt;A | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 104-003 | 1 | UNK | not identified | HET | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Hb S (GVR-00004) and Hb O-Arab (GVR-00013) both found, phase not established. Either one on each chromosome, or both on one chromosome (Hb S-Oman, GVR-00115) with a normal second allele. |
| 104-003 | 2 | UNK | not identified | HET | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | See allele 1. Transfused 15 days before sampling, single unresolved peak, no family samples. |
| 104-004 | 1 | GVR-00079 | c.\[20A&gt;T;220G&gt;A\] | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Reads not phased. Hb A 58.6%, no band at S, one abnormal band 38.0%, solubility positive, not transfused: both changes are in one chain (Hb C-Harlem). |
| 104-004 | 2 | WT | WT | HET | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Hb A 58.6% without transfusion. |
| 104-005 | 1 | GVR-00004 | c.20A&gt;T | HET | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Father Hb S trait. |
| 104-005 | 2 | UNK | not identified | HET | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Beta-zero allele inferred, change not identified. Hb A 0.0% and never transfused. Mother MCV 63, Hb A2 5.7%, Hb F 0.9%, not sequenced. |
| 104-006 | 1 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | No Hb A. Low MCV (71.4) explained by homozygous alpha -3.7 kb deletion (site report); alpha-globin, not entered as a beta-globin allele. |
| 104-006 | 2 | GVR-00004 | c.20A&gt;T | HOM | HB | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 104-007 | 1 | GVR-00004 | c.20A&gt;T | HET | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | One copy of S. |
| 104-007 | 2 | UNK | not identified | UNDETERMINED | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | No second change seen on full HBB amplicon sequencing. Transfused 13 days before sampling, so own Hb A cannot be told from donor Hb A. Pre-transfusion fractions never measured; adopted. |
| 104-008 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 104-008 | 2 | GVR-00059 | c.92+6T&gt;C | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 104-009 | 1 | GVR-00004 | c.20A&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 104-009 | 2 | GVR-00077 | c.25\_26del | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 104-010 | 1 | GVR-00004 | c.20A&gt;T | HET | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Hb S on both chromosomes. Mother has simple Hb S trait (Hb S 36%), so this is the maternal allele. |
| 104-010 | 2 | GVR-00079 | c.\[20A&gt;T;220G&gt;A\] | HET | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | Second Hb S carries Korle-Bu (c.220G&gt;A) as well: Hb C-Harlem. Hb S 51.3% and a second band 43.1%, no Hb A. |
| 107-001 | 1 | GVR-00038 | c.118C&gt;T | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 107-001 | 2 | GVR-00067 | c.93-21G&gt;A | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 107-002 | 1 | GVR-00038 | c.118C&gt;T | HOM | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; LKM-204\_family\_studies\_log.docx | Both parents heterozygous. |
| 107-002 | 2 | GVR-00038 | c.118C&gt;T | HOM | FAM | CPCL\_HBB\_sites101-104-107\_joint.vcf; LKM-204\_family\_studies\_log.docx |   |
| 107-003 | 1 | GVR-00096 | c.126\_129del | HET | CLIN | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv | Reads not phased; no family study. 17 transfusions in 12 months: a single beta-thalassaemia chromosome does not explain this, so the two changes are taken as on separate chromosomes. No laboratory phase. |
| 107-003 | 2 | GVR-00029 | c.316-197C&gt;T | HET | CLIN | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv |   |
| 107-004 | 1 | GVR-00014 | c.79G&gt;A | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 107-004 | 2 | GVR-00096 | c.126\_129del | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 107-005 | 1 | GVR-00095 | c.27dup | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 107-005 | 2 | GVR-00061 | c.92+5G&gt;C | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 107-006 | 1 | GVR-00077 | c.25\_26del | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf | Read-backed phase: the two changes are on opposite chromosomes. |
| 107-006 | 2 | GVR-00125 | c.17\_18del | HET | READ | CPCL\_HBB\_sites101-104-107\_joint.vcf |   |
| 107-007 | 1 | GVR-00038 | c.118C&gt;T | HET | UNK | CPCL\_HBB\_sites101-104-107\_joint.vcf; Hb\_fractions\_screening.csv; LKM-204\_family\_studies\_log.docx | One copy of Cd 39. |

… (109 more rows in the original file)

**Sheet: SUBJECT\_STRATUM**

| subject\_id | cohort | genotype | stratum | status | comment |
|---|---|---|---|---|---|
| 101-001 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 101-002 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 101-003 | S | c.20A&gt;T / c.19G&gt;A (Hb S / Hb C) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 101-004 | S | c.20A&gt;T / c.-79A&gt;G (Hb S / -29 (A&gt;G)) | S2 | FINAL | Hb S + BPLUS. |
| 101-005 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 101-006 | S | c.20A&gt;T / c.20del (Hb S / Cd 6 (-A)) | S1 | FINAL | Hb S + B0. |
| 101-007 | S | c.20A&gt;T / HPFH-2 (Hb S / HPFH-2) | GI | FINAL | 9.4.1 GI(b): one allele is an HPFH deletion. |
| 101-008 | S | c.20A&gt;T / c.-138C&gt;T (Hb S / -88 (C&gt;T)) | S2 | FINAL | Hb S + BPLUS. |
| 101-009 | S | c.20A&gt;T / c.\*110T&gt;C (Hb S / Poly A (T&gt;C), AATAAA&gt;AACAAA) | S2 | FINAL | Hb S + BPLUS. |
| 101-010 | S | c.20A&gt;T / UNK (Hb S / second Hb S or deletion) | HOLD | HOLD | 9.4.3: S/S is S1; S/delta-beta-zero deletion is S1; S/HPFH deletion is GI. |
| 101-011 | S | c.20A&gt;T / c.315+1G&gt;A (Hb S / IVS-II-1 (G&gt;A)) | S1 | FINAL | Hb S + B0. |
| 101-012 | S | c.20A&gt;T / c.364G&gt;C (Hb S / Hb D-Punjab) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 101-013 | S | c.\[-138C&gt;T;20A&gt;T\] / WT (S with -88 in cis / normal) | GI | FINAL | 9.4.1 GI(a): one beta-globin allele is normal. |
| 104-001 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 104-002 | S | c.20A&gt;T / c.364G&gt;A (Hb S / Hb O-Arab) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 104-003 | S | UNK / UNK (Hb S and Hb O-Arab present, phase not established) | GI | PROVISIONAL | Provisional, 9.4.3: Hb S/Hb O-Arab is GI(d); Hb S-Oman with a normal allele is GI(a). GI either way. |
| 104-004 | S | c.\[20A&gt;T;220G&gt;A\] / WT (Hb C-Harlem / normal) | GI | FINAL | 9.4.1 GI(a): one beta-globin allele is normal. |
| 104-005 | S | c.20A&gt;T / UNK (Hb S / unidentified) | S1 | PROVISIONAL | Provisional, 9.4.3: no Hb A in a never-transfused subject and a maternal beta-thalassaemia trait leave only Hb S/beta-zero. S1 whichever change is found. |
| 104-006 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 104-007 | S | c.20A&gt;T / UNK (Hb S / unidentified) | HOLD | HOLD | 9.4.3: S1, S2 or GI, depending on whether the second allele is beta-zero, beta-plus or normal. |
| 104-008 | S | c.20A&gt;T / c.92+6T&gt;C (Hb S / IVS-I-6 (T&gt;C)) | S2 | FINAL | Hb S + BPLUS. |
| 104-009 | S | c.20A&gt;T / c.25\_26del (Hb S / Cd 8 (-AA)) | S1 | FINAL | Hb S + B0. |
| 104-010 | S | c.20A&gt;T / c.\[20A&gt;T;220G&gt;A\] (Hb S / Hb C-Harlem) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 107-001 | T | c.118C&gt;T / c.93-21G&gt;A (Cd 39 (C&gt;T) / IVS-I-110 (G&gt;A)) | T1 | FINAL | B0 + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2. |
| 107-002 | T | c.118C&gt;T / c.118C&gt;T (Cd 39 (C&gt;T) / Cd 39 (C&gt;T)) | T1 | FINAL | B0 + B0. |
| 107-003 | T | c.126\_129del / c.316-197C&gt;T (Cd 41/42 (-TTCT) / IVS-II-654 (C&gt;T)) | T2 | FINAL | B0 + BPLUS. Phase rests on clinical picture only, see SUBJECT\_ALLELE. |
| 107-004 | T | c.79G&gt;A / c.126\_129del (Hb E / Cd 41/42 (-TTCT)) | T2 | FINAL | STRUCT\_BPLUS + B0. |
| 107-005 | T | c.27dup / c.92+5G&gt;C (Cd 8/9 (+G) / IVS-I-5 (G&gt;C)) | T2 | FINAL | B0 + BPLUS. |
| 107-006 | T | c.25\_26del / c.17\_18del (Cd 8 (-AA) / Cd 5 (-CT)) | T1 | FINAL | B0 + B0. |
| 107-007 | T | c.118C&gt;T / UNK (Cd 39 (C&gt;T) / unidentified) | HOLD | HOLD | 9.4.3: T1, T2 or GI, depending on whether the second allele is beta-zero, beta-plus or normal. |
| 107-008 | T | c.93-21\_96del / c.92+1G&gt;T (IVS-I 3' end (-25 bp) / IVS-I-1 (G&gt;T)) | T1 | FINAL | B0 + B0. |
| 107-009 | T | c.217dup / c.-78A&gt;G (Cd 71/72 (+A) / -28 (A&gt;G)) | T2 | FINAL | B0 + BPLUS. Phase rests on clinical picture only, see SUBJECT\_ALLELE. |
| 107-010 | T | c.52A&gt;T / c.52A&gt;T (Cd 17 (A&gt;T) / Cd 17 (A&gt;T)) | T1 | FINAL | B0 + B0. |
| 110-001 | S | c.20A&gt;T / c.22G&gt;A (Hb S / Hb G-Siriraj) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 110-002 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 110-003 | S | c.20A&gt;T / c.118C&gt;T (Hb S / Cd 39 (C&gt;T)) | S1 | FINAL | Hb S + B0. |
| 110-004 | S | c.20A&gt;T / c.67G&gt;A (Hb S / Hb E-Saskatoon) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 110-005 | S | c.20A&gt;T / c.-138C&gt;T (Hb S / -88 (C&gt;T)) | S2 | FINAL | Hb S + BPLUS. |
| 110-006 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 110-007 | S | c.20A&gt;T / c.-79A&gt;G (Hb S / -29 (A&gt;G)) | S2 | FINAL | Hb S + BPLUS. |
| 112-001 | S | c.20A&gt;T / c.364G&gt;C (Hb S / Hb D-Punjab) | GI | FINAL | 9.4.1 GI(d): Hb S with a structural allele other than a second Hb S. |
| 112-002 | S | c.20A&gt;T / c.20A&gt;T (Hb S / Hb S) | S1 | FINAL | Hb S + Hb S. |
| 112-003 | S | c.20A&gt;T / Hb Lepore-BW (Hb S / Hb Lepore-BW) | S2 | FINAL | Hb S + DBPLUS. |
| 112-004 | S | c.20A&gt;T / c.\*110T&gt;C (Hb S / Poly A (T&gt;C), AATAAA&gt;AACAAA) | S2 | FINAL | Hb S + BPLUS. |
| 201-001 | T | c.93-21G&gt;A / c.93-21G&gt;A (IVS-I-110 (G&gt;A) / IVS-I-110 (G&gt;A)) | T1 | FINAL | BPLUS + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2. |
| 201-002 | T | c.93-21G&gt;A / c.92+6T&gt;C (IVS-I-110 (G&gt;A) / IVS-I-6 (T&gt;C)) | T2 | FINAL | BPLUS + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2; the other allele is not. |
| 201-003 | T | c.118C&gt;T / c.92+1G&gt;A (Cd 39 (C&gt;T) / IVS-I-1 (G&gt;A)) | T1 | FINAL | B0 + B0. |
| 201-004 | T | c.93-21G&gt;A / c.316-106C&gt;G (IVS-I-110 (G&gt;A) / IVS-II-745 (C&gt;G)) | T2 | FINAL | BPLUS + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2; the other allele is not. |
| 201-005 | T | c.118C&gt;T / UNK (Cd 39 (C&gt;T) / unidentified) | HOLD | HOLD | 9.4.3: T1 if the maternal allele is beta-zero (or IVS-I-110), T2 if it is not. |
| 201-006 | T | c.17\_18del / c.20del (Cd 5 (-CT) / Cd 6 (-A)) | T1 | FINAL | B0 + B0. |
| 201-007 | T | c.315+1G&gt;A / c.93-21G&gt;A (IVS-II-1 (G&gt;A) / IVS-I-110 (G&gt;A)) | T1 | FINAL | B0 + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2. |
| 201-008 | T | c.316-2A&gt;G / c.118C&gt;T (IVS-II-849 (A&gt;G) / Cd 39 (C&gt;T)) | T1 | FINAL | B0 + B0. |
| 201-009 | T | c.-137C&gt;G / c.93-21G&gt;A (-87 (C&gt;G) / IVS-I-110 (G&gt;A)) | T2 | FINAL | BPLUS + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2; the other allele is not. |
| 201-010 | T | c.93-15T&gt;G / c.135del (IVS-I-116 (T&gt;G) / Cd 44 (-C)) | T1 | FINAL | B0 + B0. |
| 203-001 | T | c.118C&gt;T / c.93-21G&gt;A (Cd 39 (C&gt;T) / IVS-I-110 (G&gt;A)) | T1 | FINAL | B0 + BPLUS. IVS-I-110 counted as beta-zero, 9.4.2. |
| 203-002 | T | c.118C&gt;T / c.92+6T&gt;C (Cd 39 (C&gt;T) / IVS-I-6 (T&gt;C)) | T2 | FINAL | B0 + BPLUS. |
| 203-003 | T | c.76\_92+27del / c.118C&gt;T (44 bp deletion (Cd 25 to IVS-I-27) / Cd 39 (C&gt;T)) | T1 | FINAL | B0 + B0. |
| 203-004 | T | c.118C&gt;T / Sicilian (db)0 (Cd 39 (C&gt;T) / Sicilian (db)0) | T1 | FINAL | B0 + DB0. |
| 203-005 | T | c.20del / c.20del (Cd 6 (-A) / Cd 6 (-A)) | T1 | FINAL | B0 + B0. |

… (25 more rows in the original file)

**Sheet: FOLLOW\_UP**

| subject\_id | issue | strata\_still\_possible | action\_needed | who | lab\_slot |
|---|---|---|---|---|---|
| 101-010 | Homozygous Hb S call, but Hb F 28.6% and Hb A2 1.8% without hydroxyurea. Assay does not detect large deletions, so a second Hb S and a deletion on the other chromosome look the same. | S1; GI | Beta-globin cluster MLPA on banked DNA, 24 September run. No deletion: S/S, S1. Delta-beta deletion: S1. HPFH deletion: GI. | Donald Hamilton, central laboratory (Norcross) | Y |
| 104-003 | Hb S and Hb O-Arab both present, phase not established (one on each chromosome, or Hb S-Oman with a normal allele). | GI | None needed for the stratum. To complete the registry record: long-range phasing of HBB on a later run. | Donald Hamilton, central laboratory (Norcross) | N |
| 104-005 | Second allele is beta-zero by fractions and family study; the change is not identified. | S1 | None needed for the stratum. To complete the registry record: beta-globin cluster MLPA, including the upstream control region, on a later run. | Donald Hamilton, central laboratory (Norcross) | N |
| 104-007 | One Hb S found, second allele unexplained. Own Hb A masked by transfusion; no pre-transfusion fractions and no family samples. | S1; S2; GI | Beta-globin cluster MLPA, including the upstream control region, on banked DNA, 24 September run. Deletion found: assign by its class. No deletion: registry review of whether the second allele can be entered as WT (GI). | Donald Hamilton, central laboratory (Norcross) | Y |
| 107-007 | One Cd 39 found, second allele unexplained in a transfusion-dependent subject. Deletions and alpha-globin gene number not tested. | T1; T2; GI | Beta-globin cluster MLPA, including the upstream control region, AND alpha-globin cluster MLPA on banked DNA, 24 September run. Beta deletion: assign by its class. No beta deletion, extra alpha genes: second beta allele normal, GI. Neither: stays on HOLD pending registry review. | Donald Hamilton, central laboratory (Norcross) | Y |
| 201-005 | Reported homozygous Cd 39, but mother is Cd 39 negative with beta-thalassaemia trait. Maternal allele not identified. | T1; T2 | Beta-globin cluster MLPA AND full HBB sequencing with alternative primers on banked DNA, 24 September run. Assign by the class of the maternal allele. | Donald Hamilton, central laboratory (Norcross) | Y |
| 305-004 | Reported homozygous Hb E, but mother has no Hb E and has beta-thalassaemia trait. Maternal allele not identified. | T2 | None needed for the stratum. To complete the registry record: beta-globin cluster MLPA and HBB sequencing with alternative primers on a later run. | Donald Hamilton, central laboratory (Norcross) | N |
| 402-009 | Report names two different changes for variant 2: c.93-21G&gt;A (IVS-I-110) and IVS-I-5 (G&gt;C). | T1; T2 | Send the sequencing trace files covering HBB intron 1 (c.92+5 and c.93-21), both strands, for lab ref WMH26-17942, and a corrected signed report. No new DNA test needed. | Site 402 Birmingham laboratory, requested through the trial office | N |

**Sheet: LISTS**

| class | variant\_type | zygosity | basis | stratum | status | yes\_no |
|---|---|---|---|---|---|---|
| B0 | SNV | HOM | READ | T1 | FINAL | Y |
| BPLUS | DEL | HET | FAM | T2 | PROVISIONAL | N |
| DB0 | DUP | HEMI | HB | S1 | HOLD |   |
| DBPLUS | INS | UNDETERMINED | CLIN | S2 |   |   |
| HPFH | DELINS |   | REPORT | GI |   |   |
| STRUCT | COMPLEX |   | UNK | HOLD |   |   |
| STRUCT\_BPLUS |   |   |   |   |   |   |
| BENIGN |   |   |   |   |   |   |

## LKM-204\_reply\_to\_D\_Santos.docx

[Open the file](output/LKM-204_reply_to_D_Santos.docx) · Word document, 38 KB

**To:** Danielle Santos, Larkmoor Therapeutics **Cc:** Marilyn Gutierrez, Andre Rojas

**From:** Globin Variant Registry desk, Calloway Pruitt **Date:** September 17, 2026

**Subject:** LKM-204 genotype strata, 84 subjects

Danielle,

**79 of the 84 subjects have a stratum. Five are on hold** until one more result comes in, so I can’t give your VP all 84. The protocol does not allow a stratum based on what is likely (9.4.5), and a subject released in the wrong one cannot be moved (9.4.4).

##### For the DSMB call on Monday

| **Stratum** | **Who is in it**                                                   | **Subjects** |
|-------------|--------------------------------------------------------------------|--------------|
| T1          | Thalassemia, both gene copies make no beta-globin (or almost none) | 23           |
| T2          | Thalassemia, at least one copy still makes some                    | 21           |
| S1          | Sickle cell, second copy is also sickle or makes nothing           | 14           |
| S2          | Sickle cell, second copy makes a reduced amount                    | 9            |
| GI          | Genotype-ineligible: a combination the protocol excludes           | 12           |
| HOLD        | Cannot be assigned yet                                             | 5            |
| **Total**   |                                                                    | **84**       |

Three of these are provisional: 305‑004 (T2), 104‑005 (S1) and 104‑003 (GI). Some detail is missing for each, but every remaining possibility falls in the same stratum.

Two of the T2 subjects, 107‑003 and 107‑009, rest partly on their transfusion history. The lab found two faults in each but could not show that they sit on separate copies. Needing 17 and 14 transfusions a year is our evidence that they do. If site 107 has results for the parents, please send them.

The 12 ineligible subjects are settled; more testing would not change them. Three have one normal copy (101‑013, 104‑004, 305‑007). One has a deletion that keeps fetal hemoglobin switched on (101‑007). Seven have sickle plus a different abnormal hemoglobin (101‑003, 101‑012, 104‑002, 104‑010, 110‑001, 110‑004, 112‑001). 104‑003 fits one of those groups either way.

##### The five on hold, and what settles each

**Donald Hamilton’s four places on September 24 go to the first four.** He already has DNA for all of them.

| **Subject** | **Why we can’t assign**                                                                                                                                                   | **Could be** | **What to run or ask for**                                                                      |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|-------------------------------------------------------------------------------------------------|
| 101‑010     | It looks like two sickle copies. A sickle copy opposite a large missing piece of DNA would look the same on this test, and fetal hemoglobin is unusually high.            | S1 or GI     | Beta-globin cluster MLPA (a test for missing DNA)                                               |
| 104‑007     | We found one sickle copy and nothing wrong with the other. A recent transfusion hides whether the second copy works.                                                      | S1, S2 or GI | Beta-globin cluster MLPA, including the upstream control region                                 |
| 107‑007     | We found one faulty copy, which does not explain 14 transfusions a year. Either the second fault was missed, or extra alpha-globin genes are making a single fault worse. | T1, T2 or GI | Beta-globin cluster MLPA, including the upstream control region, plus alpha-globin cluster MLPA |
| 201‑005     | The lab reported the same fault on both copies, but the mother does not carry it. She carries a different one that nobody has identified.                                 | T1 or T2     | Beta-globin cluster MLPA, plus HBB sequencing with alternative primers                          |
| 402‑009     | Birmingham’s report gives two different names for the second fault, and they belong in different strata.                                                                  | T1 or T2     | No lab place needed. See below.                                                                 |

##### To chase today: Birmingham (site 402)

Please ask for this, through Andre’s office: “For subject 402‑009, lab ref WMH26-17942, variant 2 is written as both c.93‑21G\>A and IVS-I-5 (G\>C). These are different changes. Please send the sequencing trace files for HBB intron 1, both strands, and a corrected signed report.” Nothing else is needed from a site to assign a stratum.

##### Timing

The cut-off is October 2. Please ask Donald to report by September 30, so we can update the registry in time. Anyone still on hold after October 2 moves to the next enrollment window. Even if all five are resolved, 101‑010, 104‑007 and 107‑007 could turn out to be ineligible.

Globin Variant Registry desk
