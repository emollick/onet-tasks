# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SOP-MB-017\_SeroSeq\_rev4.docx

[Open the file](inputs/SOP-MB-017_SeroSeq_rev4.docx) · Word document, 40 KB

**CRISPR SeroSeq library preparation and sequencing**

| **Document**  | SOP-MB-017, revision 4                             |
|---------------|----------------------------------------------------|
| **Effective** | 2026-02-16                                         |
| **Replaces**  | Revision 3, 2025-06-02                             |
| **Owner**     | Ruth Harvey, Molecular Section Lead                |
| **Approved**  | Denise Alvarez, Director, Genomics and Diagnostics |

#### 1. Scope

Covers preparation and sequencing of CRISPR spacer amplicons from Salmonella enrichments, pure cultures and DNA mixes. Applies to plant, farm and trial samples. Serovar calling from the exported data is outside this procedure.

#### 2. Principle

Salmonella carries two CRISPR arrays, CRISPR1 and CRISPR2. Each is a run of 32 nt spacers held between copies of a conserved 29 nt repeat (consensus 5'-CGGTTTATCCCCGCTGGCGCGGGGAACAC-3'). Serovars, and often lineages within a serovar, differ in the spacers they carry. One primer pair sits in the repeat and faces outward, so a single PCR amplifies every spacer in both arrays. Each product holds one spacer. The order of spacers in the array is not kept.

#### 3. Enrichment and DNA

3.1 Weigh 1 g of pooled cecal content into 9 mL buffered peptone water. Take the MPN dilution series from this tube before incubation.

3.2 Incubate at 37 °C for 18 to 24 h. Move 1 mL to 9 mL tetrathionate broth (TT-Hajna) with iodine. Incubate at 42 °C for 22 to 24 h.

3.3 Pellet 1 mL of TT broth. Extract on the bead line. Elute in 50 µL. Carry two extraction blanks per plate.

3.4 Read DNA on the Qubit (1x dsDNA HS). Dilute to 20 ng/µL where possible. Run samples under 20 ng/µL neat and record the value on the plate sheet.

#### 4. PCR

| **Step** | **First PCR (SeroSeq-F and SeroSeq-R)**                                  | **Index PCR**                                                           |
|----------|--------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Template | 2 µL DNA                                                                 | 2 µL of a 1:10 dilution of first PCR product                            |
| Mix      | 12.5 µL 2x high fidelity mix, 0.4 µM each primer, 25 µL total            | 12.5 µL 2x mix, 2.5 µL i7 primer, 2.5 µL i5 primer, 25 µL total         |
| Cycling  | 98 °C 30 s; 25 cycles of 98 °C 10 s, 62 °C 15 s, 72 °C 10 s; 72 °C 2 min | 98 °C 30 s; 8 cycles of 98 °C 10 s, 55 °C 15 s, 72 °C 15 s; 72 °C 2 min |
| Check    | 1 well in 12 on the TapeStation, 95 to 100 bp insert                     | Band near 230 bp                                                        |

Indexes are Nextera XT v2 set A. The i7 primer is set by the plate column (12) and the i5 primer by the plate row (8), which gives 96 pairs. The same set is used on every plate, so each plate is sequenced alone.

#### 5. Pooling and sequencing

5.1 Clean the index PCR with 1.0x beads. Pool 4 µL of each well. Wells are not normalized one by one. Low DNA wells will come out with fewer reads.

5.2 Clean the pool again with 1.0x beads and quantify. Load at 60 pM with 5% PhiX on an iSeq 100 i1 v2 cartridge, single read of 150 cycles.

5.3 Plates may be filled with routine submissions from the plants. Record these as class routine.

#### 6. Controls

| **Control**                    | **Wells per plate**                        | **Contents**                                                  |
|--------------------------------|--------------------------------------------|---------------------------------------------------------------|
| NTC                            | 4                                          | Water in first PCR                                            |
| Extraction blank (EB)          | 2 on extraction plates                     | Kit reagents carried from lysis                               |
| Mock mixes ME, MA, MB          | 4 on trial plates, 12 on the control plate | Pooled DNA from control strains, see controls_and_blinds.xlsx |
| Control strains CS-01 to CS-16 | Control plate only, 2 wells each           | Single strain DNA                                             |

#### 7. Data export

7.1 Demultiplex with no mismatch allowed in either index. All 96 index pairs are written out, including pairs with no library on that plate.

7.2 Trim the repeats, keep inserts of 32 nt, and denoise. Each remaining sequence is a feature.

7.3 Export one CSV per plate: library_id, feature_seq, reads. No minimum read count is applied. Features are not checked against the spacer library at this step. Spacers are written in the forward strand.

7.4 TT broth lets some Citrobacter, Proteus and E. coli through, and some of these carry the same repeat. Expect features that are not in the spacer library.

#### 8. Records

Plate sheets and exports are filed by batch number under \\fsfh\seq\SeroSeq. Keep for seven years. Batch SS26-07 is three plates.

#### Revision history

| **Rev** | **Date**   | **Change**                                                                         |
|---------|------------|------------------------------------------------------------------------------------|
| 4       | 2026-02-16 | iSeq 100 replaces MiSeq. Control plate added. Export now includes all index pairs. |
| 3       | 2025-06-02 | TT-Hajna replaces RV broth.                                                        |
| 2       | 2024-10-14 | Bead ratio changed to 1.0x after primer dimer carryover.                           |
| 1       | 2024-03-04 | First issue.                                                                       |

## SS26-07\_features\_P1.csv

[Open the file](inputs/SS26-07_features_P1.csv) · CSV table, 684 KB

| library\_id | feature\_seq | reads |
|---|---|---|
| SS26-07-P1-A01 | ATCATGTTTCATGTACGGCGTCCTTGTTGAGA | 2317 |
| SS26-07-P1-A01 | CTGCTAGAGGGGTAATCGATTTAGTCACGGCG | 1511 |
| SS26-07-P1-A01 | GATGTCACAAGCACTCACTATCCTGGTGTAGC | 1438 |
| SS26-07-P1-A01 | CCGCAAGACCTGCTCTCTGTTTTCTACGTCGG | 1133 |
| SS26-07-P1-A01 | ACCGAAGTAGCAAGAGCAACGACTCGGTGTTT | 1117 |
| SS26-07-P1-A01 | GTGCTGCGCCTTTTGTCCCCGTGGTGTACAGA | 1083 |
| SS26-07-P1-A01 | ATTCCGGCCTGCCCTCAGAGTAGCCGGCCAAG | 961 |
| SS26-07-P1-A01 | TGGCTTGTAGAACGCAACAAAAGTGCCCCTCC | 889 |
| SS26-07-P1-A01 | TTTGTTCTTGACGGGGTTGGGTAGATGGAAGC | 723 |
| SS26-07-P1-A01 | CCCTGGCAACCCTACGAGCAATTACACACAGG | 638 |
| SS26-07-P1-A01 | CGGAGGAGAATACGGAAGCTGTTTAGTTATTT | 298 |
| SS26-07-P1-A01 | TTATGCCATTCCCGGTCAACAAGCTTCCAGCT | 269 |
| SS26-07-P1-A01 | ATAACTATAATTGATTTCACAGCGCATCGCCA | 227 |
| SS26-07-P1-A01 | TTCGACGTGTCGATGATGCGGCTCGGCACGTC | 223 |
| SS26-07-P1-A01 | GGCTATATCGAACAATACCGTAGAAGATTACA | 209 |
| SS26-07-P1-A01 | TTGAATAACAGTGACTTGATCCTTCAAAATAT | 208 |
| SS26-07-P1-A01 | TCAAGTGCGTTGGGTTAAAAGCCGGGATCTTG | 195 |
| SS26-07-P1-A01 | CTTACGGAAGACATTTATTAGACAGGAGGCAT | 173 |
| SS26-07-P1-A01 | CGGCCGGGATACTAGGGTAGTACGGATACCAC | 167 |
| SS26-07-P1-A01 | GAGAACAGGATTGTAACAAATTTAGTGAAGTC | 165 |
| SS26-07-P1-A01 | ATGCAATAGTAAGTCACCAAATCGCAGATGCG | 162 |
| SS26-07-P1-A01 | TGCTCTCGCACGCAGGTCCAACTGCAGTCAAG | 157 |
| SS26-07-P1-A01 | GGGCCTCGGGCCTTGGGTCATAGAGGGTACGG | 155 |
| SS26-07-P1-A01 | TGGGTGGAGGTCATGTGCGCACATATCAGGGG | 155 |
| SS26-07-P1-A01 | CTAAATGCCGAAGCTTGAATCTATTTGTGCCA | 150 |
| SS26-07-P1-A01 | ACTATCGTCCGTAGCGGCGATCCATGATACAG | 150 |
| SS26-07-P1-A01 | GTTCGTCCAGAGACATATATGCCTAGGAAATA | 140 |
| SS26-07-P1-A01 | AGGACCCGGACAAATCACACAGGCCGTGTGGT | 139 |
| SS26-07-P1-A01 | ATAAATTACGCTTCGCAGACTGCGCGATGGAG | 137 |
| SS26-07-P1-A01 | CATCAGTCGATCAGCCATTTTCGTTCATTGGC | 132 |
| SS26-07-P1-A01 | CAGGTGCCGTCGCGCAATGACCTCCCGTAGAG | 118 |
| SS26-07-P1-A01 | CGTCCCGCACCGGCCGCAGACACGCCTCGCCC | 113 |
| SS26-07-P1-A01 | GTTGTCATCGCGTTCAGAGGTGATCTGGGGTT | 107 |
| SS26-07-P1-A01 | TCTAAGGTTGTTAGACTTTACGGCGCGGAGCC | 100 |
| SS26-07-P1-A01 | AGACCTAACCGGGTTGGCTCCGCACGAAGTGC | 96 |
| SS26-07-P1-A01 | GACTGTCCTACTGCTCTTACTTTACTGCTTTT | 95 |
| SS26-07-P1-A01 | TAACCACGGTCCAATCGCCGCGAATGACAGGA | 90 |
| SS26-07-P1-A01 | CAAAGATGTCATGAGTGATAGCAGAAGTTCTA | 90 |
| SS26-07-P1-A01 | ACACCTCTTTTCGCTGCCAAGCGAGCGACACG | 80 |
| SS26-07-P1-A01 | CACACGACGTAATTAAAACAAAATATTTGCCT | 71 |
| SS26-07-P1-A01 | CTCCGGGTATAGTAAGAGTACGAAAATGAATC | 69 |
| SS26-07-P1-A01 | CCGGTGTGGCATCGCCACAGACTGCAGCCACG | 66 |
| SS26-07-P1-A01 | CGTGGCGCGAGCATCTTACGCTGGCAAGGAAT | 65 |
| SS26-07-P1-A01 | AAGGTATCGGTTAGAGTTTAGATGGCTTATAC | 63 |
| SS26-07-P1-A01 | CAGTCCATAGTCCGACTCCAGCTCACAGCCCC | 62 |
| SS26-07-P1-A01 | CGACAAATGCAGACGGACGAGGGTCTTATTTG | 62 |
| SS26-07-P1-A01 | CTGTCTTTGGCGTGAACTTCCTTAACCGCGGA | 61 |
| SS26-07-P1-A01 | GCATCCCTTCGCACTGGCACGTGGAGGCTGCG | 61 |
| SS26-07-P1-A01 | CTTGCTCGGAGCTGTATCCTCCCCAATACTAA | 59 |
| SS26-07-P1-A01 | GCCGCCCTCTTGGATAGGACTGTTTACAGTTA | 46 |
| SS26-07-P1-A01 | GAGCCCGAGGTTGTTTGATTTTCGGTTGGGGC | 43 |
| SS26-07-P1-A01 | ACTGCCTGAGCGCCATACGACTATGAGGCACT | 40 |
| SS26-07-P1-A01 | AACGATCGTAGTCTTAAAGTACTTTAGCCACG | 39 |
| SS26-07-P1-A01 | AGACATACAGTTCTCTTTATTAAATGCCTTAT | 39 |
| SS26-07-P1-A01 | TGGTGACTAAGTCAAGTTACTGTCTGCACGGG | 38 |
| SS26-07-P1-A01 | CTTGAATGTACCCGAAACGCACAAATAAATTG | 35 |
| SS26-07-P1-A01 | ACATTCAGAGCCGCTGCACCGTCAGCAAGGGC | 35 |
| SS26-07-P1-A01 | ATGCCCCAGGCGAGGCTACCAGTTTAGGTCGG | 33 |
| SS26-07-P1-A01 | AGCAAGTGCCTTCTTCTGGATGGTCTCGTGTG | 32 |

… (13,792 more rows in the original file)

## SS26-07\_features\_P2.csv

[Open the file](inputs/SS26-07_features_P2.csv) · CSV table, 801 KB

| library\_id | feature\_seq | reads |
|---|---|---|
| SS26-07-P2-A01 | ATCATGTTTCATGTACGGCGTCCTTGTTGAGA | 1576 |
| SS26-07-P2-A01 | GATGTCACAAGCACTCACTATCCTGGTGTAGC | 1140 |
| SS26-07-P2-A01 | GTGCTGCGCCTTTTGTCCCCGTGGTGTACAGA | 944 |
| SS26-07-P2-A01 | CTGCTAGAGGGGTAATCGATTTAGTCACGGCG | 898 |
| SS26-07-P2-A01 | ACCGAAGTAGCAAGAGCAACGACTCGGTGTTT | 846 |
| SS26-07-P2-A01 | CCGCAAGACCTGCTCTCTGTTTTCTACGTCGG | 767 |
| SS26-07-P2-A01 | TGGCTTGTAGAACGCAACAAAAGTGCCCCTCC | 714 |
| SS26-07-P2-A01 | ATTCCGGCCTGCCCTCAGAGTAGCCGGCCAAG | 659 |
| SS26-07-P2-A01 | TTTGTTCTTGACGGGGTTGGGTAGATGGAAGC | 604 |
| SS26-07-P2-A01 | CCCTGGCAACCCTACGAGCAATTACACACAGG | 442 |
| SS26-07-P2-A01 | CGGAGGAGAATACGGAAGCTGTTTAGTTATTT | 41 |
| SS26-07-P2-A01 | TTCGACGTGTCGATGATGCGGCTCGGCACGTC | 37 |
| SS26-07-P2-A01 | GCTTGGCTGACCTATGCGGAGGGCATTCGATC | 34 |
| SS26-07-P2-A01 | CAGCATGGAATTTGCGTCGAAGCACGTAGGGC | 34 |
| SS26-07-P2-A01 | TGGGTGGAGGTCATGTGCGCACATATCAGGGG | 31 |
| SS26-07-P2-A01 | ATGCAATAGTAAGTCACCAAATCGCAGATGCG | 31 |
| SS26-07-P2-A01 | TTATGCCATTCCCGGTCAACAAGCTTCCAGCT | 31 |
| SS26-07-P2-A01 | GTCTGGTAAAGCCTTGTCGGTTCTTACGTATG | 31 |
| SS26-07-P2-A01 | TCAAGTGCGTTGGGTTAAAAGCCGGGATCTTG | 30 |
| SS26-07-P2-A01 | CATCAGTCGATCAGCCATTTTCGTTCATTGGC | 30 |
| SS26-07-P2-A01 | CGGCCGGGATACTAGGGTAGTACGGATACCAC | 29 |
| SS26-07-P2-A01 | GACTGTCCTACTGCTCTTACTTTACTGCTTTT | 27 |
| SS26-07-P2-A01 | GAGAACAGGATTGTAACAAATTTAGTGAAGTC | 26 |
| SS26-07-P2-A01 | TGCTCTCGCACGCAGGTCCAACTGCAGTCAAG | 26 |
| SS26-07-P2-A01 | GGCTATATCGAACAATACCGTAGAAGATTACA | 24 |
| SS26-07-P2-A01 | GTTGTCATCGCGTTCAGAGGTGATCTGGGGTT | 23 |
| SS26-07-P2-A01 | GTACGGGTAGATCCGCTTGTTGATGGCCTTAG | 23 |
| SS26-07-P2-A01 | CAGGTGCCGTCGCGCAATGACCTCCCGTAGAG | 22 |
| SS26-07-P2-A01 | CTTACGGAAGACATTTATTAGACAGGAGGCAT | 22 |
| SS26-07-P2-A01 | TTGAATAACAGTGACTTGATCCTTCAAAATAT | 21 |
| SS26-07-P2-A01 | ATAACTATAATTGATTTCACAGCGCATCGCCA | 21 |
| SS26-07-P2-A01 | CTAAATGCCGAAGCTTGAATCTATTTGTGCCA | 20 |
| SS26-07-P2-A01 | GGGCCTCGGGCCTTGGGTCATAGAGGGTACGG | 19 |
| SS26-07-P2-A01 | ACTATCGTCCGTAGCGGCGATCCATGATACAG | 19 |
| SS26-07-P2-A01 | AGACCTAACCGGGTTGGCTCCGCACGAAGTGC | 18 |
| SS26-07-P2-A01 | ATAAATTACGCTTCGCAGACTGCGCGATGGAG | 14 |
| SS26-07-P2-A01 | AGTCTTGAGCCCCTCAAGAAGGGTCGCGACGC | 13 |
| SS26-07-P2-A01 | GTCCGAGACGCAGCCATTCGAATAGGGCAATA | 13 |
| SS26-07-P2-A01 | CGTCCCGCACCGGCCGCAGACACGCCTCGCCC | 12 |
| SS26-07-P2-A01 | TTCGTGGGAGCTTGAAATTCCAGTGGAAGCGA | 12 |
| SS26-07-P2-A01 | TTCCGGCGCAACGCAACTGCATTGCGTAAAGC | 12 |
| SS26-07-P2-A01 | TACTACCGGAACGTCACTCGTGTTTCGCCAGC | 12 |
| SS26-07-P2-A01 | AGGACCCGGACAAATCACACAGGCCGTGTGGT | 10 |
| SS26-07-P2-A01 | TGCTGAGTTCCTAACACGGTCCCTGATCGGGT | 10 |
| SS26-07-P2-A01 | CCGGTGTGGCATCGCCACAGACTGCAGCCACG | 9 |
| SS26-07-P2-A01 | ATCTGCAACCCACGGCATGTACAGGAGGAAAT | 9 |
| SS26-07-P2-A01 | ACACCTCTTTTCGCTGCCAAGCGAGCGACACG | 8 |
| SS26-07-P2-A01 | CGAGATAGTATAACAGATGGGAGATTGAAAGT | 8 |
| SS26-07-P2-A01 | GTAATCAGCTCCATGGCCGCGGGTCAACAAAG | 8 |
| SS26-07-P2-A01 | ATAGAGACCCCTGACAGCTAAATCGCCATGAG | 8 |
| SS26-07-P2-A01 | TGTCTTGTTTTAGGTAACCTGATTAGAGTAAG | 7 |
| SS26-07-P2-A01 | GAGTATCTAGACGACGATTGAGGAATCTTAAA | 7 |
| SS26-07-P2-A01 | AGATTTACGGACAGGTCAAGTTCGACTTTGAG | 7 |
| SS26-07-P2-A01 | TCTTTAACGCGAAAGTCCGTGTTGGGATGGTC | 6 |
| SS26-07-P2-A01 | CTATCGAGATCATCTCAAGTCGACCAGTCAAA | 6 |
| SS26-07-P2-A01 | GCAGTAAGGAGAATACCCGATCGCTGCGAAGT | 6 |
| SS26-07-P2-A01 | ATGATCTTGTAATAGTTTGAGGCGCCTAAGAC | 5 |
| SS26-07-P2-A01 | GACCACGGAGTCCGCCCTTAAGCCCCGAGTGC | 5 |
| SS26-07-P2-A01 | GACCACTCAGAACATAGAAGAACGTATAGTAG | 5 |

… (16,196 more rows in the original file)

## SS26-07\_features\_P3.csv

[Open the file](inputs/SS26-07_features_P3.csv) · CSV table, 949 KB

| library\_id | feature\_seq | reads |
|---|---|---|
| SS26-07-P3-A01 | AGTGGACTTGTGTGTGAGCGACTATCTGATGT | 1599 |
| SS26-07-P3-A01 | ATCATGTTTCATGTACGGCGTCCTTGTTGAGA | 1321 |
| SS26-07-P3-A01 | GTTTCCAACATTGCCCGGATCCGGGCCTCCCC | 1271 |
| SS26-07-P3-A01 | GACATATCGTTAATACGATAGTGTTCGTGCTT | 1152 |
| SS26-07-P3-A01 | CCTGCACTCCTAACCGCTTCGTCCTGGTGAAG | 1055 |
| SS26-07-P3-A01 | TCGGCGTCACTATCGTTTGTTAGTAAGCACTG | 971 |
| SS26-07-P3-A01 | AACATCTAAACCAGACTGGATGGTTCTCTGGA | 901 |
| SS26-07-P3-A01 | GGCTTACCCTATACGGAGATAACCCGTGTCTA | 897 |
| SS26-07-P3-A01 | TTGCTGCTGAAGGTAACGCCTATTGGCCCCAC | 768 |
| SS26-07-P3-A01 | CCTTAAGAAGCGTGAGGGTCGGCCATTTTGAT | 766 |
| SS26-07-P3-A01 | GATGTCACAAGCACTCACTATCCTGGTGTAGC | 714 |
| SS26-07-P3-A01 | CCGCAAGACCTGCTCTCTGTTTTCTACGTCGG | 674 |
| SS26-07-P3-A01 | GAGGAGATGGCTTCGGAGTTTTAAAAGATTCT | 672 |
| SS26-07-P3-A01 | GCGCGGCAGGCGAGTCTTCTCCAACTTGGTAG | 637 |
| SS26-07-P3-A01 | ATTCCGGCCTGCCCTCAGAGTAGCCGGCCAAG | 607 |
| SS26-07-P3-A01 | GAGGGTCTGTCAGGATGCCTGAATGACATCTC | 607 |
| SS26-07-P3-A01 | CTGCTAGAGGGGTAATCGATTTAGTCACGGCG | 576 |
| SS26-07-P3-A01 | GACGGCCAGTCTCAGTCTTCAGACTGCTGCTT | 571 |
| SS26-07-P3-A01 | CGAAGTTTGCGACAATGTAGAAAGGAAGGCTA | 540 |
| SS26-07-P3-A01 | CCGTTCGCGACGCGAAGCACCGCCAACGCTGG | 538 |
| SS26-07-P3-A01 | GGTGATAACTTGTGGATGTTTAATTCGGTCTA | 536 |
| SS26-07-P3-A01 | ACCGAAGTAGCAAGAGCAACGACTCGGTGTTT | 501 |
| SS26-07-P3-A01 | GTGCTGCGCCTTTTGTCCCCGTGGTGTACAGA | 495 |
| SS26-07-P3-A01 | AAGCAACTCGATGCGGTGGGTCTACCTACCTC | 482 |
| SS26-07-P3-A01 | TTTGTTCTTGACGGGGTTGGGTAGATGGAAGC | 464 |
| SS26-07-P3-A01 | TGGCTTGTAGAACGCAACAAAAGTGCCCCTCC | 445 |
| SS26-07-P3-A01 | TCTCTTTGCCTGCTTGGGATTGAGCGAAAGTC | 433 |
| SS26-07-P3-A01 | CACGTAGAGGCCGGCCGCTAAGGTTATGACAA | 396 |
| SS26-07-P3-A01 | CCCTGGCAACCCTACGAGCAATTACACACAGG | 375 |
| SS26-07-P3-A01 | AATACCAGCGCGTGCCCACCGAGCGGCAACCG | 357 |
| SS26-07-P3-A01 | GGCTTGACAAAAGGCCCGGGTTGATGCCCGGT | 351 |
| SS26-07-P3-A01 | GTTCGTCCAGAGACATATATGCCTAGGAAATA | 10 |
| SS26-07-P3-A01 | TCGCCACCAAAGGAGTTGATACAATATTATCC | 8 |
| SS26-07-P3-A01 | TAACCACGGTCCAATCGCCGCGAATGACAGGA | 7 |
| SS26-07-P3-A01 | CGACAAATGCAGACGGACGAGGGTCTTATTTG | 7 |
| SS26-07-P3-A01 | ACTGCCTGAGCGCCATACGACTATGAGGCACT | 6 |
| SS26-07-P3-A01 | ATGCCCCAGGCGAGGCTACCAGTTTAGGTCGG | 5 |
| SS26-07-P3-A01 | CAGTCCATAGTCCGACTCCAGCTCACAGCCCC | 5 |
| SS26-07-P3-A01 | TCTAAGGTTGTTAGACTTTACGGCGCGGAGCC | 5 |
| SS26-07-P3-A01 | CTTGAATGTACCCGAAACGCACAAATAAATTG | 5 |
| SS26-07-P3-A01 | CACACGACGTAATTAAAACAAAATATTTGCCT | 5 |
| SS26-07-P3-A01 | CGTCCTTTGTGGCCGGAGGTCAATAACAAGCT | 5 |
| SS26-07-P3-A01 | CTGTCTTTGGCGTGAACTTCCTTAACCGCGGA | 4 |
| SS26-07-P3-A01 | AGACATACAGTTCTCTTTATTAAATGCCTTAT | 4 |
| SS26-07-P3-A01 | CGTCCCGCACCGGCCGCAGACACGCCTCGCCC | 4 |
| SS26-07-P3-A01 | GGCTATATCGAACAATACCGTAGAAGATTACA | 4 |
| SS26-07-P3-A01 | TTCGTGGGAGCTTGAAATTCCAGTGGAAGCGA | 4 |
| SS26-07-P3-A01 | CGAGATAGTATAACAGATGGGAGATTGAAAGT | 4 |
| SS26-07-P3-A01 | CCATGCTCGGTCCCCAATAGGTGGACATACTG | 4 |
| SS26-07-P3-A01 | AGCATAAAGTGTATAATCGCTATGCAAGTAAT | 4 |
| SS26-07-P3-A01 | ATATAGGATACTAATATATATAGCAAGTGTTA | 4 |
| SS26-07-P3-A01 | CTGTCGACTGGCGGAGCTTCTTATGAGTCACT | 4 |
| SS26-07-P3-A01 | GACACTGTTCGCACGCCGAACCCGAACGCCGC | 3 |
| SS26-07-P3-A01 | GCCGCCCTCTTGGATAGGACTGTTTACAGTTA | 3 |
| SS26-07-P3-A01 | AACGATCGTAGTCTTAAAGTACTTTAGCCACG | 3 |
| SS26-07-P3-A01 | TGGTGACTAAGTCAAGTTACTGTCTGCACGGG | 3 |
| SS26-07-P3-A01 | CTTGCTCGGAGCTGTATCCTCCCCAATACTAA | 3 |
| SS26-07-P3-A01 | ACATTCAGAGCCGCTGCACCGTCAGCAAGGGC | 3 |
| SS26-07-P3-A01 | CTCCGGGTATAGTAAGAGTACGAAAATGAATC | 3 |

… (19,181 more rows in the original file)

## SS26-07\_plate\_sheet.xlsx

[Open the file](inputs/SS26-07_plate_sheet.xlsx) · Excel workbook, 20 KB

**Sheet: Plate 1**

| SS26-07 plate 1   run FSFH-ISQ1-0418   loaded 2026-07-07   operator K. Smith   iSeq 100 i1 v2, 150 cycles |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| library\_id | well | i7 | i5 | sample\_id | class | pcr\_rep | dna\_ng\_ul | feature\_reads |
| SS26-07-P1-A01 | A01 | N701 | S502 | MAG-H5-C2 | trial | 2 | 21.2 | 17455 |
| SS26-07-P1-B01 | B01 | N701 | S503 | FER-H1-C1 | trial | 1 | 5.5 | 3796 |
| SS26-07-P1-C01 | C01 | N701 | S505 | FER-H1-C2 | trial | 1 | 22 | 10641 |
| SS26-07-P1-D01 | D01 | N701 | S506 | MAG-H6-C5 | trial | 2 | 24.5 | 17779 |
| SS26-07-P1-E01 | E01 | N701 | S507 | FER-H1-C3 | trial | 1 | 20.7 | 15645 |
| SS26-07-P1-F01 | F01 | N701 | S508 | MAG-H6-C2 | trial | 2 | 19.6 | 8121 |
| SS26-07-P1-G01 | G01 | N701 | S510 | FER-H1-C4 | trial | 1 | 16.2 | 23686 |
| SS26-07-P1-H01 | H01 | N701 | S511 | RS26-4453 | routine |   | 25.4 | 41131 |
| SS26-07-P1-A02 | A02 | N702 | S502 | FER-H1-C5 | trial | 1 | 23.9 | 12676 |
| SS26-07-P1-B02 | B02 | N702 | S503 |   | none (index pair not used) |   |   | 298 |
| SS26-07-P1-C02 | C02 | N702 | S505 | FER-H1-C6 | trial | 1 | 22.1 | 15349 |
| SS26-07-P1-D02 | D02 | N702 | S506 | FER-H2-C1 | trial | 1 | 20.9 | 9412 |
| SS26-07-P1-E02 | E02 | N702 | S507 | FER-H2-C2 | trial | 1 | 26 | 14595 |
| SS26-07-P1-F02 | F02 | N702 | S508 | RS26-4441 | routine |   | 25.8 | 48796 |
| SS26-07-P1-G02 | G02 | N702 | S510 | RS26-4462 | routine |   | 22.1 | 36710 |
| SS26-07-P1-H02 | H02 | N702 | S511 | CLO-H2-C2 | trial | 2 | 22.1 | 12314 |
| SS26-07-P1-A03 | A03 | N703 | S502 | FER-H2-C3 | trial | 1 | 26.5 | 15931 |
| SS26-07-P1-B03 | B03 | N703 | S503 | RS26-4466 | routine |   | 23.6 | 68665 |
| SS26-07-P1-C03 | C03 | N703 | S505 | FER-H2-C4 | trial | 1 | 19.5 | 14113 |
| SS26-07-P1-D03 | D03 | N703 | S506 | FER-H2-C5 | trial | 1 | 24.6 | 16869 |
| SS26-07-P1-E03 | E03 | N703 | S507 | RS26-4460 | routine |   | 22.5 | 35974 |
| SS26-07-P1-F03 | F03 | N703 | S508 | FER-H2-C6 | trial | 1 | 12.5 | 12684 |
| SS26-07-P1-G03 | G03 | N703 | S510 | RS26-4457 | routine |   | 17.7 | 51327 |
| SS26-07-P1-H03 | H03 | N703 | S511 | RS26-4443 | routine |   | 24.2 | 51071 |
| SS26-07-P1-A04 | A04 | N704 | S502 | NTC | no-template |   | 0 | 223 |
| SS26-07-P1-B04 | B04 | N704 | S503 |   | none (index pair not used) |   |   | 316 |
| SS26-07-P1-C04 | C04 | N704 | S505 | RS26-4420 | routine |   | 10.7 | 51771 |
| SS26-07-P1-D04 | D04 | N704 | S506 | BOY-H4-C1 | trial | 1 | 5.2 | 2632 |
| SS26-07-P1-E04 | E04 | N704 | S507 | BOY-H4-C2 | trial | 1 | 24.2 | 20531 |
| SS26-07-P1-F04 | F04 | N704 | S508 | BOY-H4-C3 | trial | 1 | 25.5 | 19146 |
| SS26-07-P1-G04 | G04 | N704 | S510 | BOY-H4-C4 | trial | 1 | 5.3 | 2932 |
| SS26-07-P1-H04 | H04 | N704 | S511 | BOY-H4-C5 | trial | 1 | 20.4 | 26136 |
| SS26-07-P1-A05 | A05 | N705 | S502 | BOY-H4-C6 | trial | 1 | 18.3 | 13793 |
| SS26-07-P1-B05 | B05 | N705 | S503 | RS26-4434 | routine |   | 25.4 | 36237 |
| SS26-07-P1-C05 | C05 | N705 | S505 | RS26-4415 | routine |   | 23.9 | 37767 |
| SS26-07-P1-D05 | D05 | N705 | S506 | EB | extraction blank |   | 0 | 223 |
| SS26-07-P1-E05 | E05 | N705 | S507 | NTC | no-template |   | 0 | 273 |
| SS26-07-P1-F05 | F05 | N705 | S508 | BOY-H3-C1 | trial | 1 | 14.2 | 13747 |
| SS26-07-P1-G05 | G05 | N705 | S510 | BOY-H3-C2 | trial | 1 | 21 | 17937 |
| SS26-07-P1-H05 | H05 | N705 | S511 | BOY-H3-C3 | trial | 1 | 21.3 | 31198 |
| SS26-07-P1-A06 | A06 | N706 | S502 | FER-H1-C2 | trial | 2 | 19.8 | 13940 |
| SS26-07-P1-B06 | B06 | N706 | S503 | BOY-H3-C4 | trial | 1 | 26.6 | 12769 |
| SS26-07-P1-C06 | C06 | N706 | S505 | BOY-H3-C5 | trial | 1 | 19.7 | 13149 |
| SS26-07-P1-D06 | D06 | N706 | S506 | BOY-H3-C6 | trial | 1 | 25.4 | 13180 |
| SS26-07-P1-E06 | E06 | N706 | S507 | CLO-H1-C1 | trial | 1 | 3.8 | 2573 |
| SS26-07-P1-F06 | F06 | N706 | S508 | RS26-4448 | routine |   | 14.5 | 41065 |
| SS26-07-P1-G06 | G06 | N706 | S510 | RS26-4432 | routine |   | 18.8 | 70234 |
| SS26-07-P1-H06 | H06 | N706 | S511 | RS26-4425 | routine |   | 17.9 | 65753 |
| SS26-07-P1-A07 | A07 | N707 | S502 | BOY-H4-C2 | trial | 2 | 29.1 | 11870 |
| SS26-07-P1-B07 | B07 | N707 | S503 | CLO-H1-C5 | trial | 2 | 22.9 | 11300 |
| SS26-07-P1-C07 | C07 | N707 | S505 | BOY-H4-C5 | trial | 2 | 17.9 | 10368 |
| SS26-07-P1-D07 | D07 | N707 | S506 | CLO-H1-C2 | trial | 1 | 20.4 | 9501 |
| SS26-07-P1-E07 | E07 | N707 | S507 | CLO-H1-C3 | trial | 1 | 23.8 | 17654 |
| SS26-07-P1-F07 | F07 | N707 | S508 | CLO-H1-C4 | trial | 1 | 20.4 | 19915 |
| SS26-07-P1-G07 | G07 | N707 | S510 | ME | mock | 1 | 20 | 21630 |
| SS26-07-P1-H07 | H07 | N707 | S511 | CLO-H1-C5 | trial | 1 | 21.6 | 16996 |
| SS26-07-P1-A08 | A08 | N710 | S502 |   | none (index pair not used) |   |   | 213 |
| SS26-07-P1-B08 | B08 | N710 | S503 | NTC | no-template |   | 0 | 307 |

… (38 more rows in the original file)

**Sheet: Plate 2**

| SS26-07 plate 2   run FSFH-ISQ1-0419   loaded 2026-07-08   operator K. Smith   iSeq 100 i1 v2, 150 cycles |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| library\_id | well | i7 | i5 | sample\_id | class | pcr\_rep | dna\_ng\_ul | feature\_reads |
| SS26-07-P2-A01 | A01 | N701 | S502 | STR-H1-C5 | trial | 2 | 21.1 | 9690 |
| SS26-07-P2-B01 | B01 | N701 | S503 | NET-H7-C5 | trial | 2 | 20.7 | 10313 |
| SS26-07-P2-C01 | C01 | N701 | S505 | TUL-H2-C1 | trial | 1 | 21.2 | 11209 |
| SS26-07-P2-D01 | D01 | N701 | S506 | TUL-H2-C2 | trial | 1 | 24 | 16198 |
| SS26-07-P2-E01 | E01 | N701 | S507 | TUL-H2-C3 | trial | 1 | 18.3 | 13921 |
| SS26-07-P2-F01 | F01 | N701 | S508 | RS26-4490 | routine |   | 16.8 | 48719 |
| SS26-07-P2-G01 | G01 | N701 | S510 | TUL-H2-C4 | trial | 1 | 4.8 | 3809 |
| SS26-07-P2-H01 | H01 | N701 | S511 | RS26-4487 | routine |   | 24.4 | 37734 |
| SS26-07-P2-A02 | A02 | N702 | S502 | TUL-H2-C5 | trial | 1 | 25.9 | 10611 |
| SS26-07-P2-B02 | B02 | N702 | S503 | TUL-H2-C6 | trial | 1 | 19.2 | 9313 |
| SS26-07-P2-C02 | C02 | N702 | S505 | TUL-H3-C1 | trial | 1 | 25.1 | 21537 |
| SS26-07-P2-D02 | D02 | N702 | S506 | RS26-4495 | routine |   | 31.9 | 23161 |
| SS26-07-P2-E02 | E02 | N702 | S507 | TUL-H3-C2 | trial | 1 | 4.1 | 3209 |
| SS26-07-P2-F02 | F02 | N702 | S508 | NTC | no-template |   | 0 | 515 |
| SS26-07-P2-G02 | G02 | N702 | S510 | TUL-H2-C5 | trial | 2 | 23.4 | 21728 |
| SS26-07-P2-H02 | H02 | N702 | S511 | TUL-H3-C3 | trial | 1 | 20.4 | 11564 |
| SS26-07-P2-A03 | A03 | N703 | S502 | TUL-H3-C4 | trial | 1 | 22.2 | 21931 |
| SS26-07-P2-B03 | B03 | N703 | S503 | TUL-H3-C5 | trial | 1 | 21.5 | 10539 |
| SS26-07-P2-C03 | C03 | N703 | S505 | BEA-H1-C5 | trial | 2 | 21.9 | 17860 |
| SS26-07-P2-D03 | D03 | N703 | S506 |   | none (index pair not used) |   |   | 495 |
| SS26-07-P2-E03 | E03 | N703 | S507 | MB | mock | 1 | 20 | 26687 |
| SS26-07-P2-F03 | F03 | N703 | S508 | NET-H8-C5 | trial | 2 | 18.6 | 11495 |
| SS26-07-P2-G03 | G03 | N703 | S510 | TUL-H3-C6 | trial | 1 | 23.7 | 8226 |
| SS26-07-P2-H03 | H03 | N703 | S511 |   | none (index pair not used) |   |   | 452 |
| SS26-07-P2-A04 | A04 | N704 | S502 |   | none (index pair not used) |   |   | 604 |
| SS26-07-P2-B04 | B04 | N704 | S503 | NTC | no-template |   | 0 | 483 |
| SS26-07-P2-C04 | C04 | N704 | S505 | BEA-H2-C1 | trial | 1 | 4.7 | 2822 |
| SS26-07-P2-D04 | D04 | N704 | S506 | RS26-4481 | routine |   | 30.6 | 38469 |
| SS26-07-P2-E04 | E04 | N704 | S507 | BEA-H2-C2 | trial | 1 | 20.7 | 19111 |
| SS26-07-P2-F04 | F04 | N704 | S508 | TUL-H3-C5 | trial | 2 | 24.6 | 21920 |
| SS26-07-P2-G04 | G04 | N704 | S510 | BEA-H2-C3 | trial | 1 | 20.1 | 11549 |
| SS26-07-P2-H04 | H04 | N704 | S511 | RS26-4499 | routine |   | 12.4 | 63658 |
| SS26-07-P2-A05 | A05 | N705 | S502 | RS26-4500 | routine |   | 21.6 | 72488 |
| SS26-07-P2-B05 | B05 | N705 | S503 | BEA-H2-C4 | trial | 1 | 20.5 | 12125 |
| SS26-07-P2-C05 | C05 | N705 | S505 | BEA-H2-C5 | trial | 1 | 20 | 10596 |
| SS26-07-P2-D05 | D05 | N705 | S506 | BEA-H2-C6 | trial | 1 | 21.6 | 10562 |
| SS26-07-P2-E05 | E05 | N705 | S507 | BEA-H1-C1 | trial | 1 | 29.1 | 8255 |
| SS26-07-P2-F05 | F05 | N705 | S508 | RS26-4467 | routine |   | 24.3 | 83254 |
| SS26-07-P2-G05 | G05 | N705 | S510 | BEA-H1-C2 | trial | 1 | 4 | 2472 |
| SS26-07-P2-H05 | H05 | N705 | S511 | BEA-H1-C3 | trial | 1 | 28.8 | 21773 |
| SS26-07-P2-A06 | A06 | N706 | S502 | STR-H2-C2 | trial | 2 | 14.4 | 6990 |
| SS26-07-P2-B06 | B06 | N706 | S503 | BEA-H1-C4 | trial | 1 | 22.7 | 19081 |
| SS26-07-P2-C06 | C06 | N706 | S505 | BEA-H2-C5 | trial | 2 | 24.3 | 32703 |
| SS26-07-P2-D06 | D06 | N706 | S506 | BEA-H1-C5 | trial | 1 | 22 | 14626 |
| SS26-07-P2-E06 | E06 | N706 | S507 | TUL-H2-C2 | trial | 2 | 23.9 | 8030 |
| SS26-07-P2-F06 | F06 | N706 | S508 | BEA-H1-C6 | trial | 1 | 21.4 | 10671 |
| SS26-07-P2-G06 | G06 | N706 | S510 |   | none (index pair not used) |   |   | 395 |
| SS26-07-P2-H06 | H06 | N706 | S511 | BEA-H1-C2 | trial | 2 | 12.5 | 11732 |
| SS26-07-P2-A07 | A07 | N707 | S502 | NET-H7-C1 | trial | 1 | 17.8 | 15041 |
| SS26-07-P2-B07 | B07 | N707 | S503 | RS26-4471 | routine |   | 23.4 | 41601 |
| SS26-07-P2-C07 | C07 | N707 | S505 | NTC | no-template |   | 0 | 489 |
| SS26-07-P2-D07 | D07 | N707 | S506 | NET-H7-C2 | trial | 1 | 26.2 | 13788 |
| SS26-07-P2-E07 | E07 | N707 | S507 | NET-H7-C3 | trial | 1 | 24.8 | 20750 |
| SS26-07-P2-F07 | F07 | N707 | S508 | NET-H7-C4 | trial | 1 | 22.3 | 27267 |
| SS26-07-P2-G07 | G07 | N707 | S510 | RS26-4520 | routine |   | 19.5 | 40022 |
| SS26-07-P2-H07 | H07 | N707 | S511 | NET-H7-C5 | trial | 1 | 21.4 | 14543 |
| SS26-07-P2-A08 | A08 | N710 | S502 | NET-H7-C6 | trial | 1 | 23.5 | 10769 |
| SS26-07-P2-B08 | B08 | N710 | S503 | NET-H8-C1 | trial | 1 | 18.5 | 24011 |

… (38 more rows in the original file)

**Sheet: Plate 3**

| SS26-07 plate 3   run FSFH-ISQ1-0421   loaded 2026-07-10   operator K. Smith   iSeq 100 i1 v2, 150 cycles |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| library\_id | well | i7 | i5 | sample\_id | class | pcr\_rep | dna\_ng\_ul | feature\_reads |
| SS26-07-P3-A01 | A01 | N701 | S502 | BL05 | blind | 1 | 20 | 22010 |
| SS26-07-P3-B01 | B01 | N701 | S503 | RS26-4562 | routine |   | 30.3 | 34413 |
| SS26-07-P3-C01 | C01 | N701 | S505 | NTC | no-template |   | 0 | 362 |
| SS26-07-P3-D01 | D01 | N701 | S506 | CS-16 | control strain | 2 | 20.6 | 45211 |
| SS26-07-P3-E01 | E01 | N701 | S507 | CS-04 | control strain | 2 | 19.1 | 54094 |
| SS26-07-P3-F01 | F01 | N701 | S508 | RS26-4580 | routine |   | 23.8 | 43951 |
| SS26-07-P3-G01 | G01 | N701 | S510 | BL10 | blind | 1 | 20 | 18515 |
| SS26-07-P3-H01 | H01 | N701 | S511 |   | none (index pair not used) |   |   | 348 |
| SS26-07-P3-A02 | A02 | N702 | S502 | BL09 | blind | 1 | 20 | 21830 |
| SS26-07-P3-B02 | B02 | N702 | S503 | CS-01 | control strain | 2 | 20.5 | 34832 |
| SS26-07-P3-C02 | C02 | N702 | S505 | BL07 | blind | 2 | 20 | 29148 |
| SS26-07-P3-D02 | D02 | N702 | S506 | BL01 | blind | 1 | 20 | 21770 |
| SS26-07-P3-E02 | E02 | N702 | S507 | RS26-4566 | routine |   | 27 | 43156 |
| SS26-07-P3-F02 | F02 | N702 | S508 | CS-15 | control strain | 2 | 20.3 | 26457 |
| SS26-07-P3-G02 | G02 | N702 | S510 | CS-11 | control strain | 1 | 20.4 | 37649 |
| SS26-07-P3-H02 | H02 | N702 | S511 | BL05 | blind | 2 | 20 | 20278 |
| SS26-07-P3-A03 | A03 | N703 | S502 | BL03 | blind | 2 | 20 | 17654 |
| SS26-07-P3-B03 | B03 | N703 | S503 | MA | mock | 4 | 20 | 45400 |
| SS26-07-P3-C03 | C03 | N703 | S505 | RS26-4532 | routine |   | 26.3 | 52717 |
| SS26-07-P3-D03 | D03 | N703 | S506 | ME | mock | 4 | 20 | 40015 |
| SS26-07-P3-E03 | E03 | N703 | S507 | RS26-4548 | routine |   | 24.5 | 34888 |
| SS26-07-P3-F03 | F03 | N703 | S508 | NTC | no-template |   | 0 | 368 |
| SS26-07-P3-G03 | G03 | N703 | S510 | RS26-4543 | routine |   | 21.1 | 36543 |
| SS26-07-P3-H03 | H03 | N703 | S511 | CS-10 | control strain | 2 | 20 | 24473 |
| SS26-07-P3-A04 | A04 | N704 | S502 | RS26-4537 | routine |   | 28.5 | 55180 |
| SS26-07-P3-B04 | B04 | N704 | S503 | BL01 | blind | 2 | 20 | 16275 |
| SS26-07-P3-C04 | C04 | N704 | S505 | BL10 | blind | 2 | 20 | 18683 |
| SS26-07-P3-D04 | D04 | N704 | S506 | CS-10 | control strain | 1 | 19.8 | 35193 |
| SS26-07-P3-E04 | E04 | N704 | S507 | CS-02 | control strain | 2 | 21.4 | 27296 |
| SS26-07-P3-F04 | F04 | N704 | S508 | CS-11 | control strain | 2 | 19.2 | 46397 |
| SS26-07-P3-G04 | G04 | N704 | S510 | RS26-4563 | routine |   | 20.2 | 30413 |
| SS26-07-P3-H04 | H04 | N704 | S511 | MA | mock | 1 | 20 | 52493 |
| SS26-07-P3-A05 | A05 | N705 | S502 | ME | mock | 2 | 20 | 29515 |
| SS26-07-P3-B05 | B05 | N705 | S503 | BL07 | blind | 1 | 20 | 31079 |
| SS26-07-P3-C05 | C05 | N705 | S505 | RS26-4557 | routine |   | 26.3 | 49122 |
| SS26-07-P3-D05 | D05 | N705 | S506 | RS26-4535 | routine |   | 20.9 | 48921 |
| SS26-07-P3-E05 | E05 | N705 | S507 | BL11 | blind | 1 | 20 | 17438 |
| SS26-07-P3-F05 | F05 | N705 | S508 | RS26-4523 | routine |   | 31.6 | 42883 |
| SS26-07-P3-G05 | G05 | N705 | S510 | BL06 | blind | 1 | 20 | 22207 |
| SS26-07-P3-H05 | H05 | N705 | S511 | CS-16 | control strain | 1 | 18.5 | 32051 |
| SS26-07-P3-A06 | A06 | N706 | S502 | CS-09 | control strain | 2 | 20.8 | 35881 |
| SS26-07-P3-B06 | B06 | N706 | S503 | CS-02 | control strain | 1 | 20 | 29590 |
| SS26-07-P3-C06 | C06 | N706 | S505 | BL08 | blind | 2 | 20 | 19889 |
| SS26-07-P3-D06 | D06 | N706 | S506 | NTC | no-template |   | 0 | 346 |
| SS26-07-P3-E06 | E06 | N706 | S507 | CS-05 | control strain | 1 | 20.9 | 32219 |
| SS26-07-P3-F06 | F06 | N706 | S508 |   | none (index pair not used) |   |   | 264 |
| SS26-07-P3-G06 | G06 | N706 | S510 | CS-04 | control strain | 1 | 19.5 | 38791 |
| SS26-07-P3-H06 | H06 | N706 | S511 | BL12 | blind | 1 | 20 | 18974 |
| SS26-07-P3-A07 | A07 | N707 | S502 | CS-12 | control strain | 2 | 20.9 | 42358 |
| SS26-07-P3-B07 | B07 | N707 | S503 | CS-12 | control strain | 1 | 19.4 | 38009 |
| SS26-07-P3-C07 | C07 | N707 | S505 | RS26-4555 | routine |   | 25.5 | 70081 |
| SS26-07-P3-D07 | D07 | N707 | S506 | CS-03 | control strain | 2 | 20 | 28235 |
| SS26-07-P3-E07 | E07 | N707 | S507 | BL08 | blind | 1 | 20 | 30038 |
| SS26-07-P3-F07 | F07 | N707 | S508 | MB | mock | 2 | 20 | 39923 |
| SS26-07-P3-G07 | G07 | N707 | S510 | BL06 | blind | 2 | 20 | 18776 |
| SS26-07-P3-H07 | H07 | N707 | S511 | CS-06 | control strain | 1 | 19.4 | 42263 |
| SS26-07-P3-A08 | A08 | N710 | S502 | RS26-4571 | routine |   | 23.2 | 52946 |
| SS26-07-P3-B08 | B08 | N710 | S503 | BL12 | blind | 2 | 20 | 15704 |

… (38 more rows in the original file)

## TF-26-04\_culture\_picks.csv

[Open the file](inputs/TF-26-04_culture_picks.csv) · CSV table, 5 KB

| pool\_id | house | isolate\_id | serotype | O\_group | antigens |
|---|---|---|---|---|---|
| BEA-H1-C1 | BEA-H1 | FSFH-26-5200 | Infantis | C1 | 6,7,14:r:1,5 |
| BEA-H1-C2 | BEA-H1 | FSFH-26-5203 | Infantis | C1 | 6,7,14:r:1,5 |
| BEA-H1-C3 | BEA-H1 | FSFH-26-5205 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H1-C4 | BEA-H1 | FSFH-26-5206 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H1-C5 | BEA-H1 | FSFH-26-5208 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H1-C6 | BEA-H1 | FSFH-26-5210 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C1 | BEA-H2 | FSFH-26-5212 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C2 | BEA-H2 | FSFH-26-5215 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C3 | BEA-H2 | FSFH-26-5216 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C4 | BEA-H2 | FSFH-26-5219 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C5 | BEA-H2 | FSFH-26-5220 | Kentucky | C3 | 8,20:i:z6 |
| BEA-H2-C6 | BEA-H2 | FSFH-26-5222 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C1 | BOY-H3 | FSFH-26-5225 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C2 | BOY-H3 | FSFH-26-5226 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C3 | BOY-H3 | FSFH-26-5228 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C4 | BOY-H3 | FSFH-26-5231 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C5 | BOY-H3 | FSFH-26-5232 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H3-C6 | BOY-H3 | FSFH-26-5235 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C1 | BOY-H4 | FSFH-26-5237 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C2 | BOY-H4 | FSFH-26-5239 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C3 | BOY-H4 | FSFH-26-5241 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C4 | BOY-H4 | FSFH-26-5242 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C5 | BOY-H4 | FSFH-26-5245 | Kentucky | C3 | 8,20:i:z6 |
| BOY-H4-C6 | BOY-H4 | FSFH-26-5246 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C1 | CLO-H1 | FSFH-26-5248 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C2 | CLO-H1 | FSFH-26-5250 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C3 | CLO-H1 | FSFH-26-5253 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C4 | CLO-H1 | FSFH-26-5254 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C5 | CLO-H1 | FSFH-26-5256 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H1-C6 | CLO-H1 | FSFH-26-5258 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H2-C1 | CLO-H2 | FSFH-26-5260 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H2-C2 | CLO-H2 | FSFH-26-5263 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H2-C3 | CLO-H2 | FSFH-26-5264 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H2-C4 | CLO-H2 | FSFH-26-5267 | Kentucky | C3 | 8,20:i:z6 |
| CLO-H2-C5 | CLO-H2 | FSFH-26-5268 | Typhimurium | B | 1,4,\[5\],12:i:1,2 |
| CLO-H2-C6 | CLO-H2 | FSFH-26-5270 | Schwarzengrund | B | 1,4,12,27:d:1,7 |
| FER-H1-C1 | FER-H1 | FSFH-26-5272 | Kentucky | C3 | 8,20:i:z6 |
| FER-H1-C2 | FER-H1 | FSFH-26-5275 | Kentucky | C3 | 8,20:i:z6 |
| FER-H1-C3 | FER-H1 | FSFH-26-5276 | Kentucky | C3 | 8,20:i:z6 |
| FER-H1-C4 | FER-H1 | FSFH-26-5279 | Kentucky | C3 | 8,20:i:z6 |
| FER-H1-C5 | FER-H1 | FSFH-26-5281 | Kentucky | C3 | 8,20:i:z6 |
| FER-H1-C6 | FER-H1 | FSFH-26-5282 | Kentucky | C3 | 8,20:i:z6 |
| FER-H2-C1 | FER-H2 | FSFH-26-5285 | Kentucky | C3 | 8,20:i:z6 |
| FER-H2-C2 | FER-H2 | FSFH-26-5286 | Infantis | C1 | 6,7,14:r:1,5 |
| FER-H2-C3 | FER-H2 | FSFH-26-5289 | Kentucky | C3 | 8,20:i:z6 |
| FER-H2-C4 | FER-H2 | FSFH-26-5290 | Typhimurium | B | 1,4,\[5\],12:i:1,2 |
| FER-H2-C5 | FER-H2 | FSFH-26-5292 | Kentucky | C3 | 8,20:i:z6 |
| FER-H2-C6 | FER-H2 | FSFH-26-5294 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H5-C1 | MAG-H5 | FSFH-26-5296 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H5-C2 | MAG-H5 | FSFH-26-5299 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H5-C3 | MAG-H5 | FSFH-26-5301 | Infantis | C1 | 6,7,14:r:1,5 |
| MAG-H5-C4 | MAG-H5 | FSFH-26-5303 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H5-C5 | MAG-H5 | FSFH-26-5304 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H5-C6 | MAG-H5 | FSFH-26-5306 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H6-C1 | MAG-H6 | FSFH-26-5309 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H6-C2 | MAG-H6 | FSFH-26-5310 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H6-C3 | MAG-H6 | FSFH-26-5313 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H6-C4 | MAG-H6 | FSFH-26-5315 | Kentucky | C3 | 8,20:i:z6 |
| MAG-H6-C5 | MAG-H6 | FSFH-26-5316 | Kentucky | C3 | 8,20:i:z6 |

… (37 more rows in the original file)

## TF-26-04\_protocol\_v1.2.pdf

[Open the file](inputs/TF-26-04_protocol_v1.2.pdf) · PDF, 59 KB

```
--- page 1 of 2 ---
Tallahala Foods, Inc.   Food Safety and Flock Health Laboratory
TF-26-04 v1.2
Trial protocol TF-26-04: the New Salmonella program in eight 
broiler farm pairs
Protocol
TF-26-04, version 1.2, 2026-04-09
Sponsor
Rachel Thompson, VP Food Safety and Quality
Lead
Kavita Willis, DVM, Flock Health
Statistics
Patricia Fox
Laboratory
Ruth Harvey, Kyle Smith
Live production
Richard Snyder, VP Live Operations
1. Background
Kentucky has been the leading serovar in our broiler complexes since 2022. It seldom causes human illness 
but it drives our Salmonella positives at the plants. The New program is meant to bring it down before 
processing. Infantis is present at low levels in most of our houses. A program that lowers Kentucky but lets 
Infantis take its place would be a bad trade, because the Infantis we see is multidrug resistant and is a public 
health concern.
2. Programs
Standard
New
Hatchery, day 0
No Salmonella vaccine
Corvane ST live vaccine by spray
Day 14
None
Corvane ST booster in drinking water
Last 5 days
None
PK-3 bacteriophage in drinking water 
(Kentucky directed)
Litter, feed, ventilation
Farm practice
Farm practice
3. Design
Eight contract farms in Simpson, Smith, Scott and Rankin Counties. Two houses per farm, matched for age, 
breed and litter history. A coin toss put one house on each program. The house is the unit of treatment. The 
farm is the block.
At processing, six cecal pools are taken from each house, five birds to a pool, spread across the load. That 
gives 96 pools. Each pool gets a total Salmonella MPN, one TT enrichment for SeroSeq, and one colony picked 
for serotyping. Pools 2 and 5 from each house are run in two PCR wells.
4. Endpoints
4.1 Primary
Infantis burden in the house, in log10 MPN per gram. For a pool this is total Salmonella MPN times the share 
of Salmonella genomes that are Infantis. The house value is the mean of its six pool values on the log10 scale. 
Internal. Printed copies are uncontrolled.  Page 1

--- page 2 of 2 ---
Tallahala Foods, Inc.   Food Safety and Flock Health Laboratory
TF-26-04 v1.2
The trial estimate is the mean over farms of New minus Standard, with a two sided 95% confidence interval 
from the eight farm differences.
4.2 Secondary

Total Salmonella and Kentucky burden, analyzed the same way.

Serovars present in each house, by program.
5. Requirements for serovar calling
The calling method must report every serovar that makes up 0.5% or more of the Salmonella genomes in a 
library. It must give the share with a 95% interval. Where a library cannot support a call at 0.5%, the report 
must say so.
Treatment of pools in which Infantis is not called was not settled when this protocol was approved. It is to be 
fixed along with the calling method and stated in the report.
6. Decision rule
A rise in Infantis burden of 0.5 log10 is the smallest we would act on. Using the 95% interval from section 4.1:
Interval
Decision
Upper limit below 0.5
Go. New program moves to phase 2, 40 houses.
Lower limit above 0
Stop. New program is withdrawn.
Anything else
Hold. Four more farm pairs before a decision.
If both of the first two rows are met, the sponsor decides. Phase 2 chicks must be ordered by August 24, 
2026.
7. Sample size
Earlier house data gave a standard deviation of 0.35 log10 for the within farm difference. Eight pairs give a 
95% interval of about plus or minus 0.3 log10.
8. Approval
Name
Role
Date
Rachel Thompson
Sponsor
2026-04-09
Kavita Willis, DVM
Lead
2026-04-09
Patricia Fox
Statistics
2026-04-10
Denise Alvarez
Laboratory
2026-04-10
Internal. Printed copies are uncontrolled.  Page 2
```

## TF-26-04\_trial\_records.xlsx

[Open the file](inputs/TF-26-04_trial_records.xlsx) · Excel workbook, 10 KB

**Sheet: houses**

| TF-26-04. Records from K. Willis, DVM. Chicks from Hatchery 2, same breeder source within a farm. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| farm | house | program | placed | birds\_placed | salmonella\_vaccine\_day0 | vaccine\_water\_boost | phage\_start | phage\_product | processed | field\_note |
| Ferris | FER-H1 | Standard | 2026-04-20 | 25800 | none |   |   | none | 2026-06-02 |   |
| Ferris | FER-H2 | New | 2026-04-20 | 23800 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-04 | 2026-05-28 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-02 |   |
| Boykin | BOY-H3 | New | 2026-04-21 | 24100 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-05 | 2026-05-29 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-03 |   |
| Boykin | BOY-H4 | Standard | 2026-04-21 | 25700 | none |   |   | none | 2026-06-03 |   |
| Clower | CLO-H1 | Standard | 2026-04-22 | 24300 | none |   |   | none | 2026-06-05 |   |
| Clower | CLO-H2 | New | 2026-04-22 | 25900 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-06 | 2026-05-31 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-05 |   |
| Magee East | MAG-H5 | New | 2026-04-24 | 25800 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-08 | 2026-06-04 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-09 |   |
| Magee East | MAG-H6 | Standard | 2026-04-24 | 25100 | none |   |   | none | 2026-06-09 | Litter not top dressed, reused 5th flock |
| Tullos | TUL-H2 | Standard | 2026-04-27 | 24000 | none |   |   | none | 2026-06-09 | Down hens from neighboring pasture seen day 30 |
| Tullos | TUL-H3 | New | 2026-04-27 | 25900 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-11 | 2026-06-04 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-09 |   |
| Beasley | BEA-H1 | New | 2026-04-28 | 23600 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-12 | 2026-06-05 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-10 | Water line down about 20 h on day 14, booster finished day 15 |
| Beasley | BEA-H2 | Standard | 2026-04-28 | 24600 | none |   |   | none | 2026-06-10 |   |
| Nettles | NET-H7 | Standard | 2026-04-29 | 25400 | none |   |   | none | 2026-06-14 |   |
| Nettles | NET-H8 | New | 2026-04-29 | 24600 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-13 | 2026-06-09 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-14 |   |
| Strong River | STR-H1 | Standard | 2026-05-01 | 23900 | none |   |   | none | 2026-06-13 |   |
| Strong River | STR-H2 | New | 2026-05-01 | 25300 | Corvane ST, hatchery spray, lot CV-25117 | 2026-05-15 | 2026-06-08 | PK-3 phage, 5 days in water, lot 0326B | 2026-06-13 |   |

**Sheet: cecal\_pools**

| Total Salmonella by MPN on the cecal pool before enrichment. All 96 pools were positive. |   |   |   |   |   |
|---|---|---|---|---|---|
| pool\_id | house | collected | birds\_in\_pool | salmonella\_log10\_mpn\_g | enrichment\_id |
| BEA-H1-C1 | BEA-H1 | 2026-06-10 | 5 | 2.42 | TT-26-2100 |
| BEA-H1-C2 | BEA-H1 | 2026-06-10 | 5 | 2.24 | TT-26-2103 |
| BEA-H1-C3 | BEA-H1 | 2026-06-10 | 5 | 2.29 | TT-26-2106 |
| BEA-H1-C4 | BEA-H1 | 2026-06-10 | 5 | 2.17 | TT-26-2109 |
| BEA-H1-C5 | BEA-H1 | 2026-06-10 | 5 | 2.41 | TT-26-2112 |
| BEA-H1-C6 | BEA-H1 | 2026-06-10 | 5 | 2.9 | TT-26-2115 |
| BEA-H2-C1 | BEA-H2 | 2026-06-10 | 5 | 4.19 | TT-26-2118 |
| BEA-H2-C2 | BEA-H2 | 2026-06-10 | 5 | 3.96 | TT-26-2121 |
| BEA-H2-C3 | BEA-H2 | 2026-06-10 | 5 | 3.64 | TT-26-2124 |
| BEA-H2-C4 | BEA-H2 | 2026-06-10 | 5 | 3.65 | TT-26-2127 |
| BEA-H2-C5 | BEA-H2 | 2026-06-10 | 5 | 3.13 | TT-26-2130 |
| BEA-H2-C6 | BEA-H2 | 2026-06-10 | 5 | 4.6 | TT-26-2133 |
| BOY-H3-C1 | BOY-H3 | 2026-06-03 | 5 | 2.15 | TT-26-2136 |
| BOY-H3-C2 | BOY-H3 | 2026-06-03 | 5 | 2.14 | TT-26-2139 |
| BOY-H3-C3 | BOY-H3 | 2026-06-03 | 5 | 2.07 | TT-26-2142 |
| BOY-H3-C4 | BOY-H3 | 2026-06-03 | 5 | 2.28 | TT-26-2145 |
| BOY-H3-C5 | BOY-H3 | 2026-06-03 | 5 | 2.42 | TT-26-2148 |
| BOY-H3-C6 | BOY-H3 | 2026-06-03 | 5 | 2.46 | TT-26-2151 |
| BOY-H4-C1 | BOY-H4 | 2026-06-03 | 5 | 4.31 | TT-26-2154 |
| BOY-H4-C2 | BOY-H4 | 2026-06-03 | 5 | 4.66 | TT-26-2157 |
| BOY-H4-C3 | BOY-H4 | 2026-06-03 | 5 | 4.14 | TT-26-2160 |
| BOY-H4-C4 | BOY-H4 | 2026-06-03 | 5 | 3.57 | TT-26-2163 |
| BOY-H4-C5 | BOY-H4 | 2026-06-03 | 5 | 3.84 | TT-26-2166 |
| BOY-H4-C6 | BOY-H4 | 2026-06-03 | 5 | 4.12 | TT-26-2169 |
| CLO-H1-C1 | CLO-H1 | 2026-06-05 | 5 | 3.24 | TT-26-2172 |
| CLO-H1-C2 | CLO-H1 | 2026-06-05 | 5 | 3.95 | TT-26-2175 |
| CLO-H1-C3 | CLO-H1 | 2026-06-05 | 5 | 3.18 | TT-26-2178 |
| CLO-H1-C4 | CLO-H1 | 2026-06-05 | 5 | 4.17 | TT-26-2181 |
| CLO-H1-C5 | CLO-H1 | 2026-06-05 | 5 | 3.71 | TT-26-2184 |
| CLO-H1-C6 | CLO-H1 | 2026-06-05 | 5 | 3.99 | TT-26-2187 |
| CLO-H2-C1 | CLO-H2 | 2026-06-05 | 5 | 2.3 | TT-26-2190 |
| CLO-H2-C2 | CLO-H2 | 2026-06-05 | 5 | 2.42 | TT-26-2193 |
| CLO-H2-C3 | CLO-H2 | 2026-06-05 | 5 | 2.6 | TT-26-2196 |
| CLO-H2-C4 | CLO-H2 | 2026-06-05 | 5 | 2.46 | TT-26-2199 |
| CLO-H2-C5 | CLO-H2 | 2026-06-05 | 5 | 2.46 | TT-26-2202 |
| CLO-H2-C6 | CLO-H2 | 2026-06-05 | 5 | 2.82 | TT-26-2205 |
| FER-H1-C1 | FER-H1 | 2026-06-02 | 5 | 2.84 | TT-26-2208 |
| FER-H1-C2 | FER-H1 | 2026-06-02 | 5 | 3.75 | TT-26-2211 |
| FER-H1-C3 | FER-H1 | 2026-06-02 | 5 | 3.85 | TT-26-2214 |
| FER-H1-C4 | FER-H1 | 2026-06-02 | 5 | 3.01 | TT-26-2217 |
| FER-H1-C5 | FER-H1 | 2026-06-02 | 5 | 4.12 | TT-26-2220 |
| FER-H1-C6 | FER-H1 | 2026-06-02 | 5 | 4.14 | TT-26-2223 |
| FER-H2-C1 | FER-H2 | 2026-06-02 | 5 | 2.68 | TT-26-2226 |
| FER-H2-C2 | FER-H2 | 2026-06-02 | 5 | 2.52 | TT-26-2229 |
| FER-H2-C3 | FER-H2 | 2026-06-02 | 5 | 2.5 | TT-26-2232 |
| FER-H2-C4 | FER-H2 | 2026-06-02 | 5 | 1.67 | TT-26-2235 |
| FER-H2-C5 | FER-H2 | 2026-06-02 | 5 | 2.38 | TT-26-2238 |
| FER-H2-C6 | FER-H2 | 2026-06-02 | 5 | 2.73 | TT-26-2241 |
| MAG-H5-C1 | MAG-H5 | 2026-06-09 | 5 | 2.44 | TT-26-2244 |
| MAG-H5-C2 | MAG-H5 | 2026-06-09 | 5 | 2.54 | TT-26-2247 |
| MAG-H5-C3 | MAG-H5 | 2026-06-09 | 5 | 2.43 | TT-26-2250 |
| MAG-H5-C4 | MAG-H5 | 2026-06-09 | 5 | 2.93 | TT-26-2253 |
| MAG-H5-C5 | MAG-H5 | 2026-06-09 | 5 | 2.4 | TT-26-2256 |
| MAG-H5-C6 | MAG-H5 | 2026-06-09 | 5 | 2.69 | TT-26-2259 |
| MAG-H6-C1 | MAG-H6 | 2026-06-09 | 5 | 4.2 | TT-26-2262 |
| MAG-H6-C2 | MAG-H6 | 2026-06-09 | 5 | 4.08 | TT-26-2265 |
| MAG-H6-C3 | MAG-H6 | 2026-06-09 | 5 | 4.24 | TT-26-2268 |
| MAG-H6-C4 | MAG-H6 | 2026-06-09 | 5 | 4.35 | TT-26-2271 |

… (38 more rows in the original file)

## controls\_and\_blinds.xlsx

[Open the file](inputs/controls_and_blinds.xlsx) · Excel workbook, 8 KB

**Sheet: control\_strains**

| Single strain DNA, one strain per well, 20 ng/uL. |   |   |   |
|---|---|---|---|
| control\_id | strain | source | genome\_size |
| CS-01 | Kentucky I (ST152) | FSFH-21-1688, farm isolate, WGS confirmed | 4.8 Mb |
| CS-02 | Infantis | FSFH-25-1866, farm isolate, WGS confirmed | 4.7 Mb |
| CS-03 | Enteritidis | FSFH-23-9722, farm isolate, WGS confirmed | 4.8 Mb |
| CS-04 | Typhimurium | FSFH-21-3068, plant isolate, WGS confirmed | 4.8 Mb |
| CS-05 | Schwarzengrund | FSFH-24-9307, farm isolate, WGS confirmed | 4.8 Mb |
| CS-06 | Montevideo I | FSFH-20-1886, farm isolate, WGS confirmed | 4.8 Mb |
| CS-07 | Senftenberg | FSFH-19-6330, farm isolate, WGS confirmed | 4.8 Mb |
| CS-08 | Heidelberg | FSFH-22-9205, plant isolate, WGS confirmed | 4.8 Mb |
| CS-09 | Mbandaka | FSFH-25-9826, farm isolate, WGS confirmed | 4.8 Mb |
| CS-10 | Braenderup | FSFH-20-6832, farm isolate, WGS confirmed | 4.8 Mb |
| CS-11 | Hadar | FSFH-19-4835, farm isolate, WGS confirmed | 4.8 Mb |
| CS-12 | Kentucky II (ST198) | FSFH-25-9880, plant isolate, WGS confirmed | 4.8 Mb |
| CS-13 | Typhimurium, live vaccine | Corvane ST live vaccine, reconstituted from vial, lot CV-25117 | 4.8 Mb |
| CS-14 | Thompson | FSFH-24-4865, plant isolate, WGS confirmed | 4.8 Mb |
| CS-15 | Cerro | FSFH-21-2877, farm isolate, WGS confirmed | 4.8 Mb |
| CS-16 | Alachua | FSFH-25-9223, farm isolate, WGS confirmed | 4.8 Mb |

**Sheet: mock\_mixes**

| Percent of genome copies. Purified DNA from the control strains, quantified by Qubit and pooled by volume, K. Smith 2026-06-29. |   |   |   |   |
|---|---|---|---|---|
| strain | control\_id | ME\_even\_pct | MA\_staggered\_pct | MB\_staggered\_pct |
| Kentucky I (ST152) | CS-01 | 8.333 | 45 | 2 |
| Infantis | CS-02 | 8.333 | 11 | 45 |
| Enteritidis | CS-03 | 8.333 | 2 | 5 |
| Typhimurium | CS-04 | 8.333 | 5 | 1.5 |
| Schwarzengrund | CS-05 | 8.333 | 22 | 0.8 |
| Montevideo I | CS-06 | 8.333 | 8 | 0.2 |
| Senftenberg | CS-07 | 8.333 | 3 | 0.5 |
| Heidelberg | CS-08 | 8.333 | 1 | 8 |
| Mbandaka | CS-09 | 8.333 | 0.8 | 3 |
| Braenderup | CS-10 | 8.333 | 1.5 | 1 |
| Hadar | CS-11 | 8.333 | 0.2 | 22 |
| Kentucky II (ST198) | CS-12 | 8.333 | 0.5 | 11 |

**Sheet: blind\_panel**

| DNA from pure cultures out of the lab freezer, mixed by genome copies. Composition sheet is sealed with R. Harvey. |   |   |   |
|---|---|---|---|
| blind\_id | mixed\_by | mixed\_on | dna\_ng\_ul |
| BL01 | K. Smith | 2026-07-02 | 20 |
| BL02 | K. Smith | 2026-07-02 | 5 |
| BL03 | K. Smith | 2026-07-02 | 20 |
| BL04 | K. Smith | 2026-07-02 | 20 |
| BL05 | K. Smith | 2026-07-02 | 20 |
| BL06 | K. Smith | 2026-07-02 | 20 |
| BL07 | K. Smith | 2026-07-02 | 20 |
| BL08 | K. Smith | 2026-07-02 | 20 |
| BL09 | K. Smith | 2026-07-02 | 20 |
| BL10 | K. Smith | 2026-07-02 | 20 |
| BL11 | K. Smith | 2026-07-02 | 20 |
| BL12 | K. Smith | 2026-07-02 | 20 |

## seroseq\_call\_v1.py

[Open the file](inputs/seroseq_call_v1.py) · Python code, 1 KB

```
#!/usr/bin/env python3
"""seroseq_call_v1.py   S. Hollis, Sept 2024, last touched 2025-08-25

Calls serovars from a SeroSeq feature export.

    python seroseq_call_v1.py spacer_library_v3.2.xlsx SS26-07_features_P1.csv calls_P1.csv

Each spacer is credited to the first profile in the library that carries it.
Share = reads credited to a serovar / all matched reads. Reported at 1% and up.
Features that match nothing in the library are dropped.
"""
import sys
import pandas as pd

MIN_SHARE = 0.01


def load_library(path):
    prof = pd.read_excel(path, sheet_name="profiles")
    sp = pd.read_excel(path, sheet_name="spacers")
    id2seq = dict(zip(sp.spacer_id, sp.sequence_5to3))
    owner = {}
    for r in prof.itertuples():
        for sid in (r.CRISPR1_array + "-" + r.CRISPR2_array).split("-"):
            owner.setdefault(id2seq[sid], r.serovar)
    return owner


def main(lib, feats, out):
    owner = load_library(lib)
    f = pd.read_csv(feats)
    f["serovar"] = f.feature_seq.map(owner)
    f = f.dropna(subset=["serovar"])
    t = f.groupby(["library_id", "serovar"], as_index=False).reads.sum()
    t["share"] = t.reads / t.groupby("library_id").reads.transform("sum")
    t = t[t.share >= MIN_SHARE].sort_values(["library_id", "share"], ascending=[True, False])
    t.round({"share": 4}).to_csv(out, index=False)
    print(f"{t.library_id.nunique()} libraries, {len(t)} calls -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
```

## spacer\_library\_v3.2.xlsx

[Open the file](inputs/spacer_library_v3.2.xlsx) · Excel workbook, 28 KB

**Sheet: README**

| SeroSeq spacer library. One row per array profile. Arrays are written leader end first. Spacers are 32 nt, forward strand, repeats removed. |   |   |   |
|---|---|---|---|
| Sources: in-house isolate genomes 2022 to 2026 and the reference panel bought with the assay. |   |   |   |
| version | date | by | change |
| 3.2 | 2026-03-09 | S. Hollis | Added Mississippi, Minnesota, Putten. Renamed NewB10-18 to Nwq series. |
| 3.1 | 2025-08-21 | S. Hollis | Montevideo split into lineages I and II. |
| 3.0 | 2025-01-30 | S. Hollis | Rebuilt from assembled genomes, three or more per profile. Spacer naming now follows the serovar it was first seen in. |
| 2.4 | 2024-06-11 | S. Hollis | Kentucky II added after plant isolate set. |

**Sheet: profiles**

| profile\_id | serovar | lineage | O\_group | antigenic\_formula | n\_CRISPR1 | n\_CRISPR2 | CRISPR1\_array | CRISPR2\_array | genomes |
|---|---|---|---|---|---|---|---|---|---|
| AGO | Agona |   | B | 1,4,\[5\],12:f,g,s:\[1,2\] | 8 | 7 | AgoA8-AgoA7-AgoA6-AgoA5-AgoA4-AgoA3-AgoA2-AgoA1 | AgoB7-AgoB6-AgoB5-AgoB4-AgoB3-AgoB2-AgoB1 | 5 |
| ALA | Alachua |   | O | 35:z4,z23:- | 5 | 9 | AlaA5-AlaA4-AlaA3-AlaA2-AlaA1 | AlaB9-AlaB8-AlaB7-AlaB6-AlaB5-AlaB4-AlaB3-AlaB2-AlaB1 | 33 |
| ANA | Anatum |   | E1 | 3,10:e,h:1,6 | 7 | 6 | AnaA7-AnaA6-AnaA5-AnaA4-AnaA3-AnaA2-AnaA1 | AnaB6-AnaB5-AnaB4-AnaB3-AnaB2-AnaB1 | 27 |
| BAR | Bareilly |   | C1 | 6,7,14:y:1,5 | 9 | 11 | BarA9-BarA8-BarA7-BarA6-BarA5-BarA4-BarA3-BarA2-BarA1 | BarB11-BarB10-BarB9-BarB8-BarB7-BarB6-BarB5-BarB4-BarB3-BarB2-BarB1 | 24 |
| BER | Berta |   | D1 | 1,9,12:\[f\],g,\[t\]:- | 6 | 10 | BerA5-BerA4-BerA3-BerA2-BerA1-EntA1 | BerB8-BerB7-BerB6-BerB5-BerB4-BerB3-BerB2-BerB1-EntB2-EntB1 | 34 |
| BLO | Blockley |   | C2 | 6,8:k:1,5 | 9 | 9 | BloA7-BloA6-BloA5-BloA4-BloA3-BloA2-BloA1-HadA2-HadA1 | BloB8-BloB7-BloB6-BloB5-BloB4-BloB3-BloB2-BloB1-HadB1 | 12 |
| BRA | Braenderup |   | C1 | 6,7,14:e,h:e,n,z15 | 9 | 12 | BraA9-BraA8-BraA7-BraA6-BraA5-BraA4-BraA3-BraA2-BraA1 | BraB12-BraB11-BraB10-BraB9-BraB8-BraB7-BraB6-BraB5-BraB4-BraB3-BraB2-BraB1 | 36 |
| CER | Cerro |   | K | 6,14,18:z4,z23:\[1,5\] | 6 | 7 | CerA6-CerA5-CerA4-CerA3-CerA2-CerA1 | CerB7-CerB6-CerB5-CerB4-CerB3-CerB2-CerB1 | 16 |
| ENT | Enteritidis |   | D1 | 1,9,12:g,m:- | 6 | 8 | EntA6-EntA5-EntA4-EntA3-EntA2-EntA1 | EntB8-EntB7-EntB6-EntB5-EntB4-EntB3-EntB2-EntB1 | 40 |
| GAM | Gaminara |   | I | 16:d:1,7 | 8 | 6 | GamA8-GamA7-GamA6-GamA5-GamA4-GamA3-GamA2-GamA1 | GamB6-GamB5-GamB4-GamB3-GamB2-GamB1 | 15 |
| GIV | Give |   | E1 | 3,10:l,v:1,7 | 6 | 9 | GivA6-GivA5-GivA4-GivA3-GivA2-GivA1 | GivB9-GivB8-GivB7-GivB6-GivB5-GivB4-GivB3-GivB2-GivB1 | 16 |
| HAD | Hadar |   | C2 | 6,8:z10:e,n,x | 8 | 11 | HadA8-HadA7-HadA6-HadA5-HadA4-HadA3-HadA2-HadA1 | HadB11-HadB10-HadB9-HadB8-HadB7-HadB6-HadB5-HadB4-HadB3-HadB2-HadB1 | 18 |
| HEI | Heidelberg |   | B | 1,4,\[5\],12:r:1,2 | 11 | 13 | HeiA9-HeiA8-HeiA7-HeiA6-HeiA5-HeiA4-HeiA3-HeiA2-HeiA1-TymA2-TymA1 | HeiB10-HeiB9-HeiB8-HeiB7-HeiB6-HeiB5-HeiB4-HeiB3-HeiB2-HeiB1-TymB3-TymB2-TymB1 | 15 |
| MON | I 4,\[5\],12:i:- |   | B | 4,\[5\],12:i:- | 12 | 16 | TymA12-TymA11-TymA10-TymA9-TymA8-TymA7-TymA6-TymA5-TymA4-TymA3-TymA2-TymA1 | TymB16-TymB15-TymB14-TymB13-TymB12-TymB11-TymB10-TymB9-TymB8-TymB7-TymB6-TymB5-TymB4-TymB3-TymB2-TymB1 | 34 |
| INF | Infantis |   | C1 | 6,7,14:r:1,5 | 12 | 14 | InfA12-InfA11-InfA10-InfA9-InfA8-InfA7-InfA6-InfA5-InfA4-InfA3-InfA2-InfA1 | InfB14-InfB13-InfB12-InfB11-InfB10-InfB9-InfB8-InfB7-InfB6-InfB5-InfB4-InfB3-InfB2-InfB1 | 10 |
| IST | Istanbul |   | C3 | 8:z10:e,n,x | 8 | 11 | HadA8-HadA7-HadA6-HadA5-HadA4-HadA3-HadA2-HadA1 | HadB11-HadB10-HadB9-HadB8-HadB7-HadB6-HadB5-HadB4-HadB3-HadB2-HadB1 | 6 |
| JAV | Javiana |   | D1 | 1,9,12:l,z28:1,5 | 8 | 7 | JavA8-JavA7-JavA6-JavA5-JavA4-JavA3-JavA2-JavA1 | JavB7-JavB6-JavB5-JavB4-JavB3-JavB2-JavB1 | 38 |
| JOH | Johannesburg |   | R | 1,40:b:e,n,x | 8 | 7 | JohA8-JohA7-JohA6-JohA5-JohA4-JohA3-JohA2-JohA1 | JohB7-JohB6-JohB5-JohB4-JohB3-JohB2-JohB1 | 17 |
| KEN1 | Kentucky | I (ST152) | C3 | 8,20:i:z6 | 4 | 6 | KenA4-KenA3-KenA2-KenA1 | KenB6-KenB5-KenB4-KenB3-KenB2-KenB1 | 11 |
| KEN2 | Kentucky | II (ST198) | C3 | 8,20:i:z6 | 6 | 8 | KesA6-KesA5-KesA4-KesA3-KesA2-KesA1 | KesB8-KesB7-KesB6-KesB5-KesB4-KesB3-KesB2-KesB1 | 33 |
| KIA | Kiambu |   | B | 1,4,12:z:1,5 | 6 | 9 | KiaA6-KiaA5-KiaA4-KiaA3-KiaA2-KiaA1 | KiaB9-KiaB8-KiaB7-KiaB6-KiaB5-KiaB4-KiaB3-KiaB2-KiaB1 | 31 |
| LIT | Litchfield |   | C2 | 6,8:l,v:1,2 | 7 | 11 | LitA6-LitA5-LitA4-LitA3-LitA2-LitA1-HadA1 | LitB8-LitB7-LitB6-LitB5-LitB4-LitB3-LitB2-LitB1-HadB3-HadB2-HadB1 | 32 |
| LVP | Liverpool |   | E4 | 1,3,19:d:e,n,z15 | 7 | 8 | LvpA6-LvpA5-LvpA4-LvpA3-LvpA2-LvpA1-SenA1 | LvpB6-LvpB5-LvpB4-LvpB3-LvpB2-LvpB1-SenB2-SenB1 | 31 |
| LIV | Livingstone |   | C1 | 6,7,14:d:l,w | 7 | 6 | LivA7-LivA6-LivA5-LivA4-LivA3-LivA2-LivA1 | LivB6-LivB5-LivB4-LivB3-LivB2-LivB1 | 26 |
| LON | London |   | E1 | 3,10:l,v:1,6 | 8 | 10 | LonA6-LonA5-LonA4-LonA3-LonA2-LonA1-GivA2-GivA1 | LonB8-LonB7-LonB6-LonB5-LonB4-LonB3-LonB2-LonB1-GivB2-GivB1 | 40 |
| MBA | Mbandaka |   | C1 | 6,7,14:z10:e,n,z15 | 10 | 9 | MbaA10-MbaA9-MbaA8-MbaA7-MbaA6-MbaA5-MbaA4-MbaA3-MbaA2-MbaA1 | MbaB9-MbaB8-MbaB7-MbaB6-MbaB5-MbaB4-MbaB3-MbaB2-MbaB1 | 8 |
| MIN | Minnesota |   | L | 21:b:e,n,x | 7 | 8 | MinA7-MinA6-MinA5-MinA4-MinA3-MinA2-MinA1 | MinB8-MinB7-MinB6-MinB5-MinB4-MinB3-MinB2-MinB1 | 33 |
| MIS | Mississippi |   | G | 1,13,23:b:1,5 | 7 | 10 | MisA7-MisA6-MisA5-MisA4-MisA3-MisA2-MisA1 | MisB10-MisB9-MisB8-MisB7-MisB6-MisB5-MisB4-MisB3-MisB2-MisB1 | 17 |
| MTV1 | Montevideo | I | C1 | 6,7,14:g,m,\[p\],s:\[1,2,7\] | 8 | 10 | MtvA8-MtvA7-MtvA6-MtvA5-MtvA4-MtvA3-MtvA2-MtvA1 | MtvB10-MtvB9-MtvB8-MtvB7-MtvB6-MtvB5-MtvB4-MtvB3-MtvB2-MtvB1 | 29 |
| MTV2 | Montevideo | II | C1 | 6,7,14:g,m,\[p\],s:\[1,2,7\] | 9 | 8 | MtwA7-MtwA6-MtwA5-MtwA4-MtwA3-MtwA2-MtwA1-MtvA2-MtvA1 | MtwB8-MtwB7-MtwB6-MtwB5-MtwB4-MtwB3-MtwB2-MtwB1 | 36 |
| MUE | Muenchen |   | C2 | 6,8:d:1,2 | 8 | 11 | MueA8-MueA7-MueA6-MueA5-MueA4-MueA3-MueA2-MueA1 | MueB9-MueB8-MueB7-MueB6-MueB5-MueB4-MueB3-MueB2-MueB1-HadB2-HadB1 | 20 |
| NEW2 | Newport | II | C2 | 6,8,20:e,h:1,2 | 9 | 11 | NwpA7-NwpA6-NwpA5-NwpA4-NwpA3-NwpA2-NwpA1-HadA2-HadA1 | NwpB9-NwpB8-NwpB7-NwpB6-NwpB5-NwpB4-NwpB3-NwpB2-NwpB1-HadB2-HadB1 | 41 |
| NEW3 | Newport | III | C2 | 6,8,20:e,h:1,2 | 6 | 7 | NwqA6-NwqA5-NwqA4-NwqA3-NwqA2-NwqA1 | NwqB7-NwqB6-NwqB5-NwqB4-NwqB3-NwqB2-NwqB1 | 10 |
| OHI | Ohio |   | C1 | 6,7,14:b:l,w | 8 | 6 | OhiA8-OhiA7-OhiA6-OhiA5-OhiA4-OhiA3-OhiA2-OhiA1 | OhiB6-OhiB5-OhiB4-OhiB3-OhiB2-OhiB1 | 30 |
| OUA | Ouakam |   | D2 | 9,46:z29:- | 5 | 7 | OuaA5-OuaA4-OuaA3-OuaA2-OuaA1 | OuaB7-OuaB6-OuaB5-OuaB4-OuaB3-OuaB2-OuaB1 | 8 |
| PUT | Putten |   | G | 13,23:d:l,w | 8 | 8 | PutA6-PutA5-PutA4-PutA3-PutA2-PutA1-WorA2-WorA1 | PutB7-PutB6-PutB5-PutB4-PutB3-PutB2-PutB1-WorB1 | 9 |
| REA | Reading |   | B | 1,4,\[5\],12:e,h:1,5 | 8 | 12 | ReaA7-ReaA6-ReaA5-ReaA4-ReaA3-ReaA2-ReaA1-TymA1 | ReaB9-ReaB8-ReaB7-ReaB6-ReaB5-ReaB4-ReaB3-ReaB2-ReaB1-TymB3-TymB2-TymB1 | 4 |
| RIS | Rissen |   | C1 | 6,7,14:f,g:- | 7 | 7 | RisA7-RisA6-RisA5-RisA4-RisA3-RisA2-RisA1 | RisB7-RisB6-RisB5-RisB4-RisB3-RisB2-RisB1 | 37 |
| STP | Saintpaul |   | B | 1,4,\[5\],12:e,h:1,2 | 11 | 12 | StpA8-StpA7-StpA6-StpA5-StpA4-StpA3-StpA2-StpA1-TymA3-TymA2-TymA1 | StpB9-StpB8-StpB7-StpB6-StpB5-StpB4-StpB3-StpB2-StpB1-TymB3-TymB2-TymB1 | 10 |
| SCH | Schwarzengrund |   | B | 1,4,12,27:d:1,7 | 7 | 8 | SchA7-SchA6-SchA5-SchA4-SchA3-SchA2-SchA1 | SchB8-SchB7-SchB6-SchB5-SchB4-SchB3-SchB2-SchB1 | 9 |
| SEN | Senftenberg |   | E4 | 1,3,19:g,\[s\],t:- | 5 | 8 | SenA5-SenA4-SenA3-SenA2-SenA1 | SenB8-SenB7-SenB6-SenB5-SenB4-SenB3-SenB2-SenB1 | 20 |
| TEN | Tennessee |   | C1 | 6,7,14:z29:\[1,2,7\] | 6 | 8 | TenA6-TenA5-TenA4-TenA3-TenA2-TenA1 | TenB8-TenB7-TenB6-TenB5-TenB4-TenB3-TenB2-TenB1 | 16 |
| THO | Thompson |   | C1 | 6,7,14:k:1,5 | 7 | 9 | ThoA7-ThoA6-ThoA5-ThoA4-ThoA3-ThoA2-ThoA1 | ThoB9-ThoB8-ThoB7-ThoB6-ThoB5-ThoB4-ThoB3-ThoB2-ThoB1 | 13 |
| TYP | Typhimurium |   | B | 1,4,\[5\],12:i:1,2 | 12 | 16 | TymA12-TymA11-TymA10-TymA9-TymA8-TymA7-TymA6-TymA5-TymA4-TymA3-TymA2-TymA1 | TymB16-TymB15-TymB14-TymB13-TymB12-TymB11-TymB10-TymB9-TymB8-TymB7-TymB6-TymB5-TymB4-TymB3-TymB2-TymB1 | 16 |
| UGA | Uganda |   | E1 | 3,10:l,z13:1,5 | 8 | 7 | UgaA7-UgaA6-UgaA5-UgaA4-UgaA3-UgaA2-UgaA1-GivA1 | UgaB7-UgaB6-UgaB5-UgaB4-UgaB3-UgaB2-UgaB1 | 15 |
| VIR | Virchow |   | C1 | 6,7,14:r:1,2 | 7 | 11 | VirA6-VirA5-VirA4-VirA3-VirA2-VirA1-InfA1 | VirB9-VirB8-VirB7-VirB6-VirB5-VirB4-VirB3-VirB2-VirB1-InfB2-InfB1 | 18 |
| WOR | Worthington |   | G | 1,13,23:z:l,w | 8 | 8 | WorA8-WorA7-WorA6-WorA5-WorA4-WorA3-WorA2-WorA1 | WorB8-WorB7-WorB6-WorB5-WorB4-WorB3-WorB2-WorB1 | 27 |

**Sheet: spacers**

| spacer\_id | sequence\_5to3 |
|---|---|
| AgoA1 | TGTATGGATGTTCCACGTTAAGCGTTTCTAGA |
| AgoA2 | TCCTGCTTTCTCCATACAGTCTGAGAGTACAT |
| AgoA3 | GCCCTTTCCTGTAGCCTTGAACACATCTGCTT |
| AgoA4 | GCACCAGCATGAGGTTAGGCGAGACCGGGGCG |
| AgoA5 | CCAGTAACTCACGGTGGTATGTCTCCTCCTAA |
| AgoA6 | AATATACGGTGTACAGGAACCATAAACATCAG |
| AgoA7 | AACTTCATAGGTATCCAAGTCGAGCGTGGTAG |
| AgoA8 | CGTCCATGATGAGGCAAGTCTTGCCGCGCACA |
| AgoB1 | TGCCTCCGTCCGCAACGGCTGACATCAGCGGT |
| AgoB2 | TCTCCGTCCAAGATCAACAGGACTGACCCATG |
| AgoB3 | ACCAGGGTGCGTCTTTGTAGACCTCTTCATCA |
| AgoB4 | GGTCATCAAAAGGTGACTGTGACTGGACCTCA |
| AgoB5 | AAACATAAACACGTTAAAGGCCTGTTCCCGGG |
| AgoB6 | TCGATGCGATTACCCACATATTCCTGTACGTC |
| AgoB7 | TTTAACCCATTTAGACAACTCAAACATATAGA |
| AlaA1 | GCTCGTTGCATGCCGCGAGCCCTCCCACATGC |
| AlaA2 | ACCGTGACTGTTAAGATAACGCAGCATCCGGT |
| AlaA3 | GCCACAAAAGACGACCATTACTTAACCTAGAT |
| AlaA4 | GCTGATTACATTACCACAATCCGCGCCGACCC |
| AlaA5 | CTGTCGACTGGCGGAGCTTCTTATGAGTCACT |
| AlaB1 | GGCGACGTTCCCGTTTGATTTCAGACCGAAGG |
| AlaB2 | TCGCCACCAAAGGAGTTGATACAATATTATCC |
| AlaB3 | GTCGTCGCAAGCCAGGTTAATCGAAGACCTTG |
| AlaB4 | AGCGAGTACGCTTTAGTCTACTCCCGTCCGAT |
| AlaB5 | TACCCAGCCGCCACTACGCGATCGGTTGACAG |
| AlaB6 | CGATATCTTTAAAATTATCCTGGCCGCCAGTA |
| AlaB7 | CGTCCTTTGTGGCCGGAGGTCAATAACAAGCT |
| AlaB8 | CAGTGACCGTCATCTGAGGGAGAAGGAGTTCA |
| AlaB9 | AGCCTTCCCATAGAATTATCGGGGACTCAGTA |
| AnaA1 | ACGGTTATTGCGTTTAGAGTCTGTATCCGGTG |
| AnaA2 | TTCGGGAAAGAAACTCGGAGCGTGTGGCTCCG |
| AnaA3 | CCCGTGCTGGGAGCCACCAGGCGCACGTGCAT |
| AnaA4 | TTATAGAGAAACAGCGACTGCGGCACGGACGA |
| AnaA5 | AATAGAGCTACCCCTACAACCAACGGACGATA |
| AnaA6 | TGGCGTCTTTCAGATGAGGTTCTTAAGCACAC |
| AnaA7 | GCAAAACATATAGTCTCCTACGGGAGCTTTGG |
| AnaB1 | CCTGCCCAGTCCCTTTATACTACACCTTTGTC |
| AnaB2 | CCCGACCTGCTTCGTAAAACACAGTGACCTCC |
| AnaB3 | TGCGAGACATGTCCTGCCCTGGCGAACACACC |
| AnaB4 | ATCCCACATAACTCTCTACTGAGGAACCGAAA |
| AnaB5 | GACTAATTTGCATCCCACAGACAGGACAATCC |
| AnaB6 | CCGGTGATGCTGTCTTATATTATCTGGTACTA |
| BarA1 | GTTTGGGTTGGGGCTCTAGGTCTCACTCCGCA |
| BarA2 | GAGCCCGCGCCTTTAGTTCTCTCTCAGGAGAG |
| BarA3 | CCAGAACGCGTAATGATGATATTTCTGGAGAT |
| BarA4 | CTTCATTTGCACACCACCTTATTAATCAATTA |
| BarA5 | GGACGCTAGACCCTGGGTCCCCGGGACCCGCA |
| BarA6 | ATTCTGCTACAGCGGCACCTCGCTAGGAAAGG |
| BarA7 | ATACCGCGGCAAAGATCCGTCAATAAGACAAG |
| BarA8 | GCTACTCGATGGATCGGGCATTGAGTCACTCC |
| BarA9 | AGGATATATTCCGGCGCTATTCTTGACAACAT |
| BarB1 | TAATTCGGCTTTGCCTGTGCGGACTCCGAACG |
| BarB10 | TAAAACGTGTCGCGCCCCTGTTCTGCGACTGC |
| BarB11 | TACTCATGCGGCGAGATGGAGGAGTAGTTAAA |
| BarB2 | GAAGTGGCCGGTGCTTGTAGATCCTCGTTTGG |
| BarB3 | GCCGGGGTAGTCCGCCGTGGTGCCCTCTAGAC |
| BarB4 | AATTAGAGAGTAATAGGCGCCAGGTCACTAAT |
| BarB5 | CATTCGCTCCGGGACCACAACATGTCACAAGC |
| BarB6 | CACGACGTGGCTCGTAGGACCCAACGACGATG |

… (641 more rows in the original file)
