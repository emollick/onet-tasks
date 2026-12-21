# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CVS-2611\_BC2F1\_calls.xlsx

[Open the file](output/CVS-2611_BC2F1_calls.xlsx) · Excel workbook, 307 KB

**Sheet: Read me**

- CVS-2611 BC2F1 calls: what is in this workbook
- Written by cvs2611\_haplotype\_caller.py from the files as supplied. Every number can be traced to a read count with --explain.
- Picks: the six plants, where their donor piece ends each side of Sol9, and the best plants turned down.
- BC3 seedlings: how many seedlings each needs, and the sum behind it.
- Plants: all 184, with status at Sol9, pale shoulder and qSol2, recurrent genome %, and why each was or was not picked.
- Donor segments: every donor piece in every called plant.
- Crossovers: those from the BC2 meiosis only, each with its interval. A donor end inherited from the BC1 mother is not a BC2 crossover and is not listed here; it shows as "BC1 break" in Donor segments.
- Markers dropped or moved: with the reason for each.
- Libraries: which plant each library belongs to. 16 differ from the plate layout.
- Accuracy: agreement with the January KASP, every disagreement, and a test on simulated plants.
- BC1 mothers: what each discarded mother carried, rebuilt from her offspring.
- Conventions
- Status: Donor means one donor copy (CV-118/LA0716). A BC2F1 plant cannot have two. CV-118 means none.
- A call needs P of 0.95 or more. Anything between 0.05 and 0.95 is "not called". Plants under 0.4 reads per marker are not called at all: 26-C07, 26-F25.
- Recurrent genome %: by bp, heterozygous counts half. Between two markers of different state the change is put halfway.
- bp are CV118 v3. Where v3 has a block in the wrong place, one donor piece is written as two or three v3 stretches joined by ";".
- cM are the supplied map, with the same straight-line rule between the same framework markers, re-run after the order was corrected.
- Markers dropped still exist in the VCF. They are ignored, not read as CV-118.
- Corrections made to the data
- v3 chr04:14,837,322-16,113,979 (16 markers, TM04\_14886885 to TM04\_16093093) moved to chr11, same direction, between TM11\_06728926 and TM11\_08691026. Likelihood gain 10^99. Block edges are halfway between markers; the true edges are not known more closely.
- v3 chr09:54,421,587-57,362,745 (40 markers, TM09\_54481121 to TM09\_57308708) reversed in place, between TM09\_54362053 and TM09\_57416782. Likelihood gain 10^34. Block edges are halfway between markers; the true edges are not known more closely.
- Sol9 to pale shoulder is therefore 0.91 Mb and 2.5 cM, not 2.72 Mb and 7.5 cM.
- Plate P2 columns 4 and 5 are exchanged, row for row. Their plants were reassigned from the KASP match (Libraries sheet).
- 271 of 3146 markers dropped. Eight of them are next to each other at chr09:53,036,696-53,800,652, just below Sol9, where they would have shown a false CV-118 gap in every plant. Donor ends inside that stretch cannot be placed more closely.

**Sheet: Picks**

| The six picks, and the best plants turned down |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plants with the whole qSol2 interval first, then by recurrent genome. Sol9 is at 62.0 cM and pale shoulder at 64.5 cM. Mb from Sol9 use the corrected order, in which the block beyond Sol9 is turned round. The v3 bp are as printed in the v3 assembly, so on the pale shoulder side they run backwards. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant | Decision | Bench | BC1 mother | Recurrent genome % | qSol2 | Pale shoulder | Donor piece around Sol9, v3 bp | Length Mb | Proximal side: last CV-118 marker, v3 bp | Proximal side: first donor marker, v3 bp | Proximal side: donor runs at least, Mb from Sol9 | Proximal side: at most, Mb | Proximal side: cM of first donor marker | Proximal side end is | Pale shoulder side: last donor marker, v3 bp |
| 26-E05 | PICK 1 | 6-07 | BC1-E | 94.6 | Donor, whole interval | CV-118 | chr09:52,285,280-54,421,587; chr09:57,002,017-57,362,745 | 2.5 | 51810472 | 52480385 | 1.59 | 2.26 | 57.5 | BC2 crossover | 57018417 |
| 26-E08 | PICK 2 | 6-10 | BC1-E | 92.3 | Donor, whole interval | CV-118 | chr09:49,968,884-54,421,587; chr09:57,002,017-57,362,745 | 4.8 | 49680674 | 50105866 | 3.97 | 4.39 | 50.9 | BC2 crossover | 57018417 |
| 26-A17 | PICK 3 | 1-17 | BC1-A | 82.8 | Donor, whole interval | CV-118 | chr09:7,834,150-54,421,587; chr09:57,187,646-57,362,745 | 46.8 | 7708835 | 7959466 | 46.11 | 46.36 | 20.8 | BC1 break | 57239469 |
| 26-F12 | PICK 4 | 7-21 | BC1-F | 91.7 | Donor, part: peak in | CV-118 | chr09:3,989,710-54,421,587; chr09:57,274,088-57,362,745 | 50.5 | 3752089 | 4227330 | 49.85 | 50.32 | 10.7 | BC1 break | 57308708 |
| 26-C22 | PICK 5 | 4-11 | BC1-C | 90 | CV-118 | CV-118 | chr09:31,299,753-54,421,587; chr09:57,187,646-57,362,745 | 23.3 | 27656792 | 31686800 | 22.39 | 26.42 | 40.7 | BC2 crossover | 57239469 |
| 26-B09 | PICK 6 | 2-16 | BC1-B | 88.8 | CV-118 | CV-118 | chr09:8,129,565-54,421,587; chr09:57,187,646-57,362,745 | 46.5 | 7708835 | 8219071 | 45.85 | 46.36 | 21.5 | BC2 crossover | 57239469 |
| 26-A05 | No: carries pale shoulder | 1-05 | BC1-A | 95.4 | Donor, whole interval | Donor | chr09:7,834,150-54,421,587; chr09:56,272,728-57,362,745 | 47.7 | 7708835 | 7959466 | 46.11 | 46.36 | 20.8 | BC1 break | 56327256 |
| 26-D11 | No: carries pale shoulder | 5-07 | BC1-D | 95.3 | CV-118 | Donor | chr09:10,301,838-54,421,587; chr09:56,367,096-57,362,745 | 45.1 | 8279039 | 10379067 | 43.69 | 45.79 | 27.3 | BC2 crossover | 56406936 |
| 26-E26 | No: two plants already picked from BC1-E | 7-04 | BC1-E | 95.8 | CV-118 | CV-118 | chr09:10,785,056-54,421,587; chr09:57,002,017-57,362,745 | 44 | 10582445 | 10987667 | 43.09 | 43.49 | 28.6 | BC1 break | 57018417 |

… (more columns in the original file)

**Sheet: BC3 seedlings**

| Seedlings needed for a 95% chance of at least one good one |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The six picks need 54 of the 384 places. Formula: n = ln(0.05) / ln(1 - chance per seedling), rounded up. |   |   |   |   |   |   |   |   |   |   |   |
| Break rate between Sol9 and pale shoulder: 2.7% per gamete (95% range 1.4 to 4.8%). From 7 breaks in 256 gametes in the 2023 F2 plus 4 in the 151 plants here whose BC1 mother had both. The v3 map distance would give 7.0%. |   |   |   |   |   |   |   |   |   |   |   |
| Keeping qSol2 is counted at the peak, as 1 in 2. For the whole 9 cM interval with no crossover inside it, a pick needs 12 seedlings instead of 11. |   |   |   |   |   |   |   |   |   |   |   |
| Keeps Sol9, keeps qSol2 where carried, clear of pale shoulder |   |   |   |   |   |   |   |   |   |   |   |
| Plant | Role | Recurrent genome % | qSol2 | Pale shoulder | Keeps Sol9 | Keeps qSol2 | Loses pale shoulder | Chance per seedling | Seedlings for 95% | Range from the uncertainty in the break rate | What the v3 map distance would have said |
| 26-E05 | Pick 1 | 94.6 | Donor, whole interval | CV-118 | 0.5 | 0.5 | already gone | 0.25 | 11 |   |   |
| 26-E08 | Pick 2 | 92.3 | Donor, whole interval | CV-118 | 0.5 | 0.5 | already gone | 0.25 | 11 |   |   |
| 26-A17 | Pick 3 | 82.8 | Donor, whole interval | CV-118 | 0.5 | 0.5 | already gone | 0.25 | 11 |   |   |
| 26-F12 | Pick 4 | 91.7 | Donor, part: peak in | CV-118 | 0.5 | 0.5 | already gone | 0.25 | 11 |   |   |
| 26-C22 | Pick 5 | 90 | CV-118 | CV-118 | 0.5 | not carried | already gone | 0.5 | 5 |   |   |
| 26-B09 | Pick 6 | 88.8 | CV-118 | CV-118 | 0.5 | not carried | already gone | 0.5 | 5 |   |   |
| 26-A05 | Turned down: best on rules 1, 3 and 5, carries pale shoulder | 95.4 | Donor, whole interval | Donor | 0.5 | 0.5 | 0.027 | 0.0068 | 442 | 249 to 882 | 170 |
| 26-D11 | Turned down: best without qSol2, carries pale shoulder | 95.3 | CV-118 | Donor | 0.5 | not carried | 0.027 | 0.0135 | 221 | 124 to 441 | 84 |
| 26-E26 | Turned down: third plant from its mother | 95.8 | CV-118 | CV-118 | 0.5 | not carried | already gone | 0.5 | 5 |   |   |
| Optional use of the spare places: the same, and the donor piece cut to within 10 cM on the proximal side of Sol9 |   |   |   |   |   |   |   |   |   |   |   |
| Plant | Donor below Sol9 now, cM | State | Chance per seedling | Seedlings for 95% | 10 cM below Sol9 is, Mb |   |   |   |   |   |   |
| 26-E05 | 4.4 | already within 10 cM |   |   | 3.6 |   |   |   |   |   |   |
| 26-E08 | 11 | longer than 10 cM | 0.0227 | 131 | 3.6 |   |   |   |   |   |   |
| 26-A17 | 41.2 | longer than 10 cM | 0.0227 | 131 | 3.6 |   |   |   |   |   |   |
| 26-F12 | 51.3 | longer than 10 cM | 0.0227 | 131 | 3.6 |   |   |   |   |   |   |
| 26-C22 | 21.2 | longer than 10 cM | 0.0453 | 65 | 3.6 |   |   |   |   |   |   |
| 26-B09 | 40.5 | longer than 10 cM | 0.0453 | 65 | 3.6 |   |   |   |   |   |   |

**Sheet: Plants**

| All 184 plants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant | Decision | BC1 mother | Bench | Library | Reads per marker | Sol9 | Pale shoulder | qSol2 | Recurrent genome % | 88% or better | Can be crossed (plant log) | Donor pieces | BC2 crossovers | Donor piece around Sol9, v3 bp | Length of that piece, Mb |
| 26-A01 | No: carries pale shoulder; below 88% | BC1-A | 1-01 | P1\_A01 | 1.17 | Donor | Donor | Donor, whole interval | 87.1 | No | Yes | 6 | 2 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A02 | No: carries pale shoulder; below 88% | BC1-A | 1-02 | P1\_B01 | 2.26 | Donor | Donor | Donor, whole interval | 87.7 | No | Yes | 6 | 4 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A03 | No: carries pale shoulder; below 88% | BC1-A | 1-03 | P1\_C01 | 1.63 | Donor | Donor | Donor, whole interval | 87 | No | Yes | 6 | 4 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A04 | No: carries pale shoulder; below 88% | BC1-A | 1-04 | P1\_D01 | 2.73 | Donor | Donor | Donor, whole interval | 86.3 | No | Yes | 8 | 5 | chr09:50,278,166-68,000,000 | 17.72 |
| 26-A05 | No: carries pale shoulder | BC1-A | 1-05 | P1\_E01 | 2.28 | Donor | Donor | Donor, whole interval | 95.4 | Yes | Yes | 3 | 2 | chr09:7,834,150-54,421,587; chr09:56,272,728-57,362,745 | 47.68 |
| 26-A06 | No: carries pale shoulder; below 88% | BC1-A | 1-06 | P1\_F01 | 2.5 | Donor | Donor | CV-118 | 87.2 | No | Yes | 9 | 7 | chr09:10,301,838-62,864,586 | 52.56 |
| 26-A07 | No: carries pale shoulder; below 88% | BC1-A | 1-07 | P1\_G01 | 1.68 | Donor | Donor | CV-118 | 84.6 | No | Yes | 7 | 6 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A08 | No: carries pale shoulder | BC1-A | 1-08 | P1\_H01 | 2.27 | Donor | Donor | CV-118 | 88 | Yes | Yes | 7 | 3 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A09 | No: carries pale shoulder | BC1-A | 1-09 | P1\_A02 | 2.12 | Donor | Donor | Donor, whole interval | 89 | Yes | Yes | 9 | 9 | chr09:42,776,692-68,000,000 | 25.22 |
| 26-A10 | No: carries pale shoulder; below 88% | BC1-A | 1-10 | P1\_B02 | 1.6 | Donor | Donor | Donor, whole interval | 86.5 | No | Yes | 7 | 6 | chr09:9,831,348-68,000,000 | 58.17 |
| 26-A11 | No: carries pale shoulder | BC1-A | 1-11 | P1\_C02 | 1.38 | Donor | Donor | CV-118 | 88.1 | Yes | Yes | 5 | 3 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A12 | No: carries pale shoulder; below 88% | BC1-A | 1-12 | P1\_D02 | 1.12 | Donor | Donor | CV-118 | 83.8 | No | Yes | 7 | 2 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A13 | No: carries pale shoulder; below 88% | BC1-A | 1-13 | P1\_E02 | 1.3 | Donor | Donor | Donor, whole interval | 84.5 | No | Yes | 8 | 2 | chr09:52,013,802-68,000,000 | 15.99 |
| 26-A14 | No: carries pale shoulder; below 88% | BC1-A | 1-14 | P1\_F02 | 1.67 | Donor | Donor | CV-118 | 78.4 | No | Yes | 7 | 3 | chr09:13,180,694-68,000,000 | 54.82 |
| 26-A15 | No: carries pale shoulder; below 88% | BC1-A | 1-15 | P1\_G02 | 1.78 | Donor | Donor | CV-118 | 84.9 | No | Yes | 6 | 4 | chr09:48,243,410-68,000,000 | 19.76 |
| 26-A16 | No: carries pale shoulder | BC1-A | 1-16 | P1\_H02 | 1.94 | Donor | Donor | not called | 89 | Yes | Yes | 7 | 9 | chr09:53,424,382-68,000,000 | 14.58 |
| 26-A17 | PICK 3 | BC1-A | 1-17 | P1\_A03 | 2.31 | Donor | CV-118 | Donor, whole interval | 82.8 | No | Yes | 8 | 8 | chr09:7,834,150-54,421,587; chr09:57,187,646-57,362,745 | 46.76 |
| 26-A18 | No: carries pale shoulder; below 88% | BC1-A | 1-18 | P1\_B03 | 3.13 | Donor | Donor | CV-118 | 84.6 | No | Yes | 9 | 7 | chr09:21,826,134-57,875,072 | 36.05 |
| 26-A19 | No: carries pale shoulder | BC1-A | 1-19 | P1\_C03 | 2.88 | Donor | Donor | Donor, part: peak in | 93.4 | Yes | Yes | 5 | 5 | chr09:7,834,150-60,897,765 | 53.06 |
| 26-A20 | No: carries pale shoulder; below 88% | BC1-A | 1-20 | P1\_D03 | 1.95 | Donor | Donor | Donor, part: peak in | 87.2 | No | Yes | 9 | 5 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A21 | No: carries pale shoulder; below 88% | BC1-A | 1-21 | P1\_E03 | 1.79 | Donor | Donor | Donor, whole interval | 87.5 | No | Yes | 7 | 8 | chr09:11,210,987-68,000,000 | 56.79 |
| 26-A22 | No: carries pale shoulder; below 88% | BC1-A | 1-22 | P1\_F03 | 1.88 | Donor | Donor | Donor, whole interval | 85.9 | No | Yes | 8 | 4 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A23 | No: carries pale shoulder; below 88% | BC1-A | 1-23 | P1\_G03 | 1.68 | Donor | Donor | Donor, part: peak in | 85.9 | No | Yes | 7 | 6 | chr09:10,301,838-68,000,000 | 57.7 |
| 26-A24 | No: carries pale shoulder | BC1-A | 1-24 | P1\_H03 | 1.66 | Donor | Donor | not called | 88.2 | Yes | Yes | 7 | 7 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A25 | No: carries pale shoulder; below 88% | BC1-A | 2-01 | P1\_A04 | 1.55 | Donor | Donor | Donor, whole interval | 85.8 | No | Yes | 9 | 5 | chr09:50,962,380-68,000,000 | 17.04 |
| 26-A26 | No: carries pale shoulder; below 88% | BC1-A | 2-02 | P1\_B04 | 1.21 | Donor | Donor | CV-118 | 85.7 | No | Yes | 10 | 7 | chr09:7,834,150-54,421,587; chr09:54,804,003-57,362,745 | 49.15 |
| 26-A27 | No: carries pale shoulder; below 88% | BC1-A | 2-03 | P1\_C04 | 1.9 | Donor | Donor | Donor, whole interval | 86.9 | No | Yes | 8 | 5 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A28 | No: carries pale shoulder; below 88% | BC1-A | 2-04 | P1\_D04 | 2.17 | Donor | Donor | Donor, whole interval | 82.4 | No | Yes | 8 | 3 | chr09:13,800,354-68,000,000 | 54.2 |
| 26-A29 | No: carries pale shoulder; below 88% | BC1-A | 2-05 | P1\_E04 | 0.91 | Donor | Donor | CV-118 | 82.5 | No | Yes | 6 | 3 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A30 | No: carries pale shoulder; below 88% | BC1-A | 2-06 | P1\_F04 | 1.76 | Donor | Donor | Donor, whole interval | 85 | No | Yes | 7 | 5 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-A31 | No: carries pale shoulder; below 88% | BC1-A | 2-07 | P1\_G04 | 1.2 | Donor | Donor | Donor, whole interval | 77.4 | No | Yes | 9 | 3 | chr09:7,834,150-68,000,000 | 60.17 |
| 26-B01 | No: carries pale shoulder | BC1-B | 2-08 | P1\_H04 | 1.52 | Donor | Donor | CV-118 | 90.9 | Yes | Yes | 8 | 4 | chr09:9,295,434-68,000,000 | 58.7 |
| 26-B02 | No: carries pale shoulder; below 88% | BC1-B | 2-09 | P1\_A05 | 1.36 | Donor | Donor | CV-118 | 83.4 | No | Yes | 11 | 7 | chr09:49,131,982-68,000,000 | 18.87 |
| 26-B03 | No: carries pale shoulder; below 88% | BC1-B | 2-10 | P1\_B05 | 1.76 | Donor | Donor | CV-118 | 84.4 | No | Yes | 7 | 6 | chr09:1-59,584,908 | 59.58 |
| 26-B04 | No: carries pale shoulder; below 88% | BC1-B | 2-11 | P1\_C05 | 1.42 | Donor | Donor | CV-118 | 86.5 | No | Yes | 8 | 7 | chr09:1-60,744,450 | 60.74 |
| 26-B05 | No: carries pale shoulder | BC1-B | 2-12 | P1\_D05 | 2.84 | Donor | Donor | CV-118 | 91.7 | Yes | Yes | 8 | 6 | chr09:1-68,000,000 | 68 |
| 26-B06 | No: carries pale shoulder; below 88% | BC1-B | 2-13 | P1\_E05 | 1.6 | Donor | Donor | CV-118 | 82.5 | No | Yes | 11 | 10 | chr09:38,921,825-57,584,476 | 18.66 |
| 26-B07 | No: carries pale shoulder | BC1-B | 2-14 | P1\_F05 | 1.55 | Donor | Donor | CV-118 | 91.6 | Yes | Yes | 8 | 7 | chr09:11,210,987-63,766,084 | 52.56 |
| 26-B08 | No: carries pale shoulder; below 88% | BC1-B | 2-15 | P1\_G05 | 1.42 | Donor | Donor | CV-118 | 78.7 | No | Yes | 8 | 5 | chr09:1-68,000,000 | 68 |
| 26-B09 | PICK 6 | BC1-B | 2-16 | P1\_H05 | 3.02 | Donor | CV-118 | CV-118 | 88.8 | Yes | Yes | 9 | 7 | chr09:8,129,565-54,421,587; chr09:57,187,646-57,362,745 | 46.47 |
| 26-B10 | No: carries pale shoulder; below 88% | BC1-B | 2-17 | P1\_A06 | 2.87 | Donor | Donor | CV-118 | 82.3 | No | Yes | 12 | 4 | chr09:1-60,361,014 | 60.36 |
| 26-B11 | No: carries pale shoulder; below 88% | BC1-B | 2-18 | P1\_B06 | 2.29 | Donor | Donor | CV-118 | 82.4 | No | Yes | 13 | 6 | chr09:1-68,000,000 | 68 |
| 26-B12 | No: carries pale shoulder | BC1-B | 2-19 | P1\_C06 | 1.44 | Donor | Donor | CV-118 | 91.7 | Yes | Yes | 8 | 6 | chr09:3,989,710-68,000,000 | 64.01 |
| 26-B13 | No: carries pale shoulder | BC1-B | 2-20 | P1\_D06 | 2.99 | Donor | Donor | CV-118 | 93.3 | Yes | Yes | 4 | 3 | chr09:1-66,029,174 | 66.03 |
| 26-B14 | No: carries pale shoulder; cannot be crossed; below 88% | BC1-B | 2-21 | P1\_E06 | 2.02 | Donor | Donor | CV-118 | 87.7 | No | No: 0 fruit from 6 pollinations (stunted, trusses dropping) | 10 | 8 | chr09:1-68,000,000 | 68 |
| 26-B15 | No: carries pale shoulder; below 88% | BC1-B | 2-22 | P1\_F06 | 2.44 | Donor | Donor | CV-118 | 84.4 | No | Yes | 9 | 9 | chr09:7,086,000-68,000,000 | 60.91 |
| 26-B16 | No: carries pale shoulder; below 88% | BC1-B | 2-23 | P1\_G06 | 2.81 | Donor | Donor | CV-118 | 77.6 | No | Yes | 12 | 7 | chr09:1-68,000,000 | 68 |
| 26-B17 | No: carries pale shoulder; below 88% | BC1-B | 2-24 | P1\_H06 | 1.76 | Donor | Donor | CV-118 | 75.7 | No | Yes | 8 | 0 | chr09:1-68,000,000 | 68 |
| 26-B18 | No: carries pale shoulder; below 88% | BC1-B | 3-01 | P1\_A07 | 1.42 | Donor | Donor | CV-118 | 85.7 | No | Yes | 11 | 5 | chr09:1-62,157,291 | 62.16 |
| 26-B19 | No: carries pale shoulder; below 88% | BC1-B | 3-02 | P1\_B07 | 2 | Donor | Donor | CV-118 | 77.7 | No | Yes | 10 | 8 | chr09:6,918,754-68,000,000 | 61.08 |
| 26-B20 | No: carries pale shoulder | BC1-B | 3-03 | P1\_C07 | 1.73 | Donor | Donor | CV-118 | 89.2 | Yes | Yes | 10 | 7 | chr09:1-62,864,586 | 62.86 |
| 26-B21 | No: carries pale shoulder; below 88% | BC1-B | 3-04 | P1\_D07 | 1.1 | Donor | Donor | CV-118 | 86.4 | No | Yes | 11 | 9 | chr09:5,282,444-68,000,000 | 62.72 |
| 26-B22 | No: carries pale shoulder; below 88% | BC1-B | 3-05 | P1\_E07 | 1.37 | Donor | Donor | CV-118 | 87.1 | No | Yes | 7 | 5 | chr09:49,131,982-68,000,000 | 18.87 |
| 26-B23 | No: carries pale shoulder; below 88% | BC1-B | 3-06 | P1\_F07 | 1.76 | Donor | Donor | CV-118 | 80.1 | No | Yes | 12 | 7 | chr09:1-68,000,000 | 68 |
| 26-B24 | No: carries pale shoulder; below 88% | BC1-B | 3-07 | P1\_G07 | 1.68 | Donor | Donor | CV-118 | 84.8 | No | Yes | 9 | 4 | chr09:1-62,157,291 | 62.16 |
| 26-B25 | No: carries pale shoulder; below 88% | BC1-B | 3-08 | P1\_H07 | 2.11 | Donor | Donor | CV-118 | 80.1 | No | Yes | 7 | 5 | chr09:6,744,306-68,000,000 | 61.26 |
| 26-B26 | No: carries pale shoulder; below 88% | BC1-B | 3-09 | P1\_A08 | 2.52 | Donor | Donor | CV-118 | 87.9 | No | Yes | 9 | 6 | chr09:1-68,000,000 | 68 |
| 26-B27 | No: carries pale shoulder; below 88% | BC1-B | 3-10 | P1\_B08 | 2.2 | Donor | Donor | CV-118 | 81.7 | No | Yes | 10 | 5 | chr09:1-54,421,587; chr09:54,424,336-57,362,745 | 57.36 |

… (126 more rows and more columns in the original file)

**Sheet: Donor segments**

| Donor pieces: 1470 in 182 plants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant | BC1 mother | Chrom | Donor piece, v3 bp | Length Mb | Last CV-118 marker before | First donor marker | cM at first | Left end is | Last donor marker | First CV-118 marker after | cM at last | Right end is | Markers | Mean P(donor) | Contains |
| 26-B01 | BC1-B | chr01 | chr01:82,252,328-91,000,000 | 8.7477 | TM01\_81679702 | TM01\_82824953 | 107.3 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 37 | 0.9966 |   |
| 26-B02 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9999 |   |
| 26-B02 | BC1-B | chr01 | chr01:21,158,238-87,391,331 | 66.2331 | TM01\_19754537 | TM01\_21383819 | 54.324 | BC2 crossover | TM01\_87288183 | TM01\_88719400 | 118.992 | BC2 crossover | 175 | 0.9993 |   |
| 26-B03 | BC1-B | chr01 | chr01:88,050,494-91,000,000 | 2.9495 | TM01\_87602854 | TM01\_88171366 | 121.305 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 16 | 0.9953 |   |
| 26-B04 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9984 |   |
| 26-B04 | BC1-B | chr01 | chr01:75,105,324-84,451,659 | 9.3463 | TM01\_74660794 | TM01\_75173267 | 87.256 | BC2 crossover | TM01\_84024783 | TM01\_85458953 | 110.443 | BC2 crossover | 32 | 0.9858 |   |
| 26-B05 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9988 |   |
| 26-B06 | BC1-B | chr01 | chr01:14,213,908-91,000,000 | 76.7861 | TM01\_13323190 | TM01\_14301037 | 36.657 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 235 | 0.9994 |   |
| 26-B08 | BC1-B | chr01 | chr01:13,937,499-72,126,590 | 58.1891 | TM01\_13491990 | TM01\_14006850 | 35.884 | BC2 crossover | TM01\_71817896 | TM01\_72999033 | 78.466 | BC2 crossover | 144 | 0.9907 |   |
| 26-B10 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 1 |   |
| 26-B10 | BC1-B | chr01 | chr01:13,394,376-18,991,576 | 5.5972 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_18858122 | TM01\_19332022 | 48.644 | BC2 crossover | 33 | 0.9999 |   |
| 26-B10 | BC1-B | chr01 | chr01:75,999,988-91,000,000 | 15 | TM01\_75346100 | TM01\_76096842 | 89.675 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 59 | 0.9995 |   |
| 26-B11 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9999 |   |
| 26-B11 | BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 243 | 0.9997 |   |
| 26-B14 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9999 |   |
| 26-B14 | BC1-B | chr01 | chr01:13,394,376-18,535,099 | 5.1407 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_18212076 | TM01\_19125031 | 46.944 | BC2 crossover | 32 | 0.9999 |   |
| 26-B15 | BC1-B | chr01 | chr01:13,394,376-89,196,378 | 75.802 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_89116378 | TM01\_89420201 | 123.781 | BC2 crossover | 237 | 0.9983 |   |
| 26-B16 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9963 |   |
| 26-B16 | BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 243 | 0.9982 |   |
| 26-B17 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9996 |   |
| 26-B17 | BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 243 | 0.9999 |   |
| 26-B18 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9998 |   |
| 26-B18 | BC1-B | chr01 | chr01:13,394,376-16,762,501 | 3.3681 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_16370989 | TM01\_17809698 | 42.102 | BC2 crossover | 23 | 0.9832 |   |
| 26-B18 | BC1-B | chr01 | chr01:75,614,392-87,766,238 | 12.1518 | TM01\_75037382 | TM01\_75882685 | 89.114 | BC2 crossover | TM01\_87602854 | TM01\_88561197 | 119.816 | BC2 crossover | 44 | 0.9926 |   |
| 26-B19 | BC1-B | chr01 | chr01:13,394,376-88,640,298 | 75.2459 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_88561197 | TM01\_88957660 | 122.327 | BC2 crossover | 231 | 0.9985 |   |
| 26-B20 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9999 |   |
| 26-B20 | BC1-B | chr01 | chr01:13,394,376-50,181,614 | 36.7872 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_49679946 | TM01\_52261266 | 65.263 | BC2 crossover | 106 | 0.9925 |   |
| 26-B20 | BC1-B | chr01 | chr01:83,236,365-86,993,274 | 3.7569 | TM01\_81679702 | TM01\_83647777 | 109.456 | BC2 crossover | TM01\_86871005 | TM01\_87226964 | 117.899 | BC2 crossover | 13 | 0.9613 |   |
| 26-B21 | BC1-B | chr01 | chr01:89,949,754-91,000,000 | 1.0502 | TM01\_89116378 | TM01\_90015211 | 126.135 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 2 | 0.9644 |   |
| 26-B22 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9998 |   |
| 26-B22 | BC1-B | chr01 | chr01:13,394,376-50,181,614 | 36.7872 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_49679946 | TM01\_53276812 | 65.263 | BC2 crossover | 106 | 0.9985 |   |
| 26-B23 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9988 |   |
| 26-B23 | BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 243 | 0.9997 |   |
| 26-B24 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9999 |   |
| 26-B24 | BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 243 | 0.9994 |   |
| 26-B25 | BC1-B | chr01 | chr01:19,239,726-91,000,000 | 71.7603 | TM01\_18212076 | TM01\_19332022 | 49.89 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 208 | 0.9918 |   |
| 26-B26 | BC1-B | chr01 | chr01:85,014,748-91,000,000 | 5.9853 | TM01\_83762500 | TM01\_85150961 | 113.393 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 32 | 0.9992 |   |
| 26-B27 | BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 |   | TM01\_00847881 | 1.273 | chromosome end | TM01\_03827031 | TM01\_03899832 | 9.109 | BC1 break | 19 | 0.9997 |   |
| 26-B27 | BC1-B | chr01 | chr01:13,394,376-82,252,328 | 68.858 | TM01\_13323190 | TM01\_13465563 | 34.46 | BC1 break | TM01\_81679702 | TM01\_83762500 | 104.3 | BC2 crossover | 206 | 0.9999 |   |
| 26-B30 | BC1-B | chr01 | chr01:77,734,835-91,000,000 | 13.2652 | TM01\_77065708 | TM01\_77916526 | 94.442 | BC2 crossover | TM01\_90352084 |   | 127.018 | chromosome end | 51 | 0.9971 |   |
| 26-C02 | BC1-C | chr01 | chr01:5,484,392-7,610,463 | 2.1261 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_07511704 | TM01\_08101412 | 18.8 | BC2 crossover | 14 | 1 |   |
| 26-C03 | BC1-C | chr01 | chr01:5,484,392-46,395,270 | 40.9109 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 151 | 0.9996 |   |
| 26-C03 | BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 79 | 0.9995 |   |
| 26-C04 | BC1-C | chr01 | chr01:5,484,392-15,227,646 | 9.7433 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_15031845 | TM01\_15423446 | 38.58 | BC2 crossover | 61 | 0.9947 |   |
| 26-C04 | BC1-C | chr01 | chr01:35,993,988-46,395,270 | 10.4013 | TM01\_34835627 | TM01\_36177363 | 61.663 | BC2 crossover | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 25 | 0.9646 |   |
| 26-C04 | BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 79 | 0.9998 |   |
| 26-C05 | BC1-C | chr01 | chr01:5,484,392-29,378,001 | 23.8936 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_28729173 | TM01\_31832793 | 57.968 | BC2 crossover | 111 | 0.9999 |   |
| 26-C09 | BC1-C | chr01 | chr01:15,565,857-46,395,270 | 30.8294 | TM01\_15427145 | TM01\_15630953 | 40.155 | BC2 crossover | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 87 | 0.9818 |   |
| 26-C09 | BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 79 | 0.9992 |   |
| 26-C10 | BC1-C | chr01 | chr01:31,094,734-46,395,270 | 15.3005 | TM01\_28729173 | TM01\_31832793 | 59.508 | BC2 crossover | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 38 | 0.9999 |   |
| 26-C10 | BC1-C | chr01 | chr01:73,565,398-79,454,120 | 5.8887 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_79230224 | TM01\_79963330 | 97.883 | BC2 crossover | 34 | 0.9989 |   |
| 26-C11 | BC1-C | chr01 | chr01:5,484,392-46,395,270 | 40.9109 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 151 | 0.9994 |   |
| 26-C11 | BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 79 | 0.9994 |   |
| 26-C12 | BC1-C | chr01 | chr01:5,484,392-46,395,270 | 40.9109 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 151 | 0.9688 |   |
| 26-C12 | BC1-C | chr01 | chr01:73,565,398-80,794,644 | 7.2292 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_80516025 | TM01\_81654298 | 101.252 | BC2 crossover | 38 | 0.9785 |   |
| 26-C14 | BC1-C | chr01 | chr01:5,484,392-46,395,270 | 40.9109 | TM01\_05341458 | TM01\_05627327 | 13.844 | BC1 break | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 151 | 0.9999 |   |
| 26-C14 | BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73554858 | TM01\_73575939 | 83.072 | BC1 break | TM01\_90352084 |   | 127.018 | chromosome end | 79 | 0.9991 |   |
| 26-C15 | BC1-C | chr01 | chr01:7,153,373-46,395,270 | 39.2419 | TM01\_06829087 | TM01\_07253758 | 18.122 | BC2 crossover | TM01\_45966821 | TM01\_46823718 | 64.332 | BC1 break | 139 | 0.9999 |   |

… (1,412 more rows in the original file)

**Sheet: Crossovers**

| BC2 crossovers: 932 in 181 plants |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A crossover can be seen only where the BC1 mother carried donor DNA. cM are on the corrected order. |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant | BC1 mother | Chrom | Marker before | v3 bp before | Marker after | v3 bp after | cM before | cM after | Width cM | Change | P (weaker side) | Note |
| 26-B01 | BC1-B | chr01 | TM01\_81679702 | 81679702 | TM01\_82824953 | 82824953 | 104.3 | 107.3 | 3 | CV-118 to donor | 0.9884 |   |
| 26-B02 | BC1-B | chr01 | TM01\_03827031 | 3827031 | TM01\_13465563 | 13465563 | 9.109 | 34.46 | 25.351 | donor to CV-118 | 0.9726 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B02 | BC1-B | chr01 | TM01\_19754537 | 19754537 | TM01\_21383819 | 21383819 | 51.001 | 54.324 | 3.323 | CV-118 to donor | 0.9577 |   |
| 26-B02 | BC1-B | chr01 | TM01\_87226964 | 87226964 | TM01\_88719400 | 88719400 | 118.831 | 122.741 | 3.91 | donor to CV-118 | 0.9609 |   |
| 26-B03 | BC1-B | chr01 | TM01\_87602854 | 87602854 | TM01\_88171366 | 88171366 | 119.816 | 121.305 | 1.489 | CV-118 to donor | 0.9681 |   |
| 26-B04 | BC1-B | chr01 | TM01\_03827031 | 3827031 | TM01\_13465563 | 13465563 | 9.109 | 34.46 | 25.351 | donor to CV-118 | 0.9859 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B04 | BC1-B | chr01 | TM01\_74660794 | 74660794 | TM01\_75173267 | 75173267 | 85.914 | 87.256 | 1.342 | CV-118 to donor | 0.9543 |   |
| 26-B04 | BC1-B | chr01 | TM01\_83647777 | 83647777 | TM01\_85458953 | 85458953 | 109.456 | 114.2 | 4.744 | donor to CV-118 | 0.9543 |   |
| 26-B05 | BC1-B | chr01 | TM01\_03827031 | 3827031 | TM01\_13465563 | 13465563 | 9.109 | 34.46 | 25.351 | donor to CV-118 | 0.9928 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B06 | BC1-B | chr01 | TM01\_05341458 | 5341458 | TM01\_14342322 | 14342322 | 13.092 | 36.766 | 23.674 | CV-118 to donor | 0.9556 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B08 | BC1-B | chr01 | TM01\_13491990 | 13491990 | TM01\_14953589 | 14953589 | 34.529 | 38.374 | 3.845 | CV-118 to donor | 0.9624 |   |
| 26-B08 | BC1-B | chr01 | TM01\_71817896 | 71817896 | TM01\_72999033 | 72999033 | 78.466 | 81.56 | 3.094 | donor to CV-118 | 0.991 |   |
| 26-B10 | BC1-B | chr01 | TM01\_18858122 | 18858122 | TM01\_19332022 | 19332022 | 48.644 | 49.89 | 1.246 | donor to CV-118 | 0.9904 |   |
| 26-B10 | BC1-B | chr01 | TM01\_75346100 | 75346100 | TM01\_76096842 | 76096842 | 87.709 | 89.675 | 1.966 | CV-118 to donor | 0.9872 |   |
| 26-B14 | BC1-B | chr01 | TM01\_18212076 | 18212076 | TM01\_19125031 | 19125031 | 46.944 | 49.346 | 2.402 | donor to CV-118 | 0.9537 |   |
| 26-B15 | BC1-B | chr01 | TM01\_03827031 | 3827031 | TM01\_13465563 | 13465563 | 9.109 | 34.46 | 25.351 | CV-118 to donor | 0.9884 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B15 | BC1-B | chr01 | TM01\_89046706 | 89046706 | TM01\_89420201 | 89420201 | 123.598 | 124.577 | 0.979 | donor to CV-118 | 0.9628 |   |
| 26-B18 | BC1-B | chr01 | TM01\_15694724 | 15694724 | TM01\_17809698 | 17809698 | 40.323 | 45.886 | 5.563 | donor to CV-118 | 0.963 |   |
| 26-B18 | BC1-B | chr01 | TM01\_75037382 | 75037382 | TM01\_75882685 | 75882685 | 86.9 | 89.114 | 2.214 | CV-118 to donor | 0.9659 |   |
| 26-B18 | BC1-B | chr01 | TM01\_87494479 | 87494479 | TM01\_88561197 | 88561197 | 119.532 | 122.327 | 2.795 | donor to CV-118 | 0.9585 |   |
| 26-B19 | BC1-B | chr01 | TM01\_03827031 | 3827031 | TM01\_13465563 | 13465563 | 9.109 | 34.46 | 25.351 | CV-118 to donor | 0.9743 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-B19 | BC1-B | chr01 | TM01\_88455812 | 88455812 | TM01\_88957660 | 88957660 | 122.05 | 123.365 | 1.315 | donor to CV-118 | 0.9789 |   |
| 26-B20 | BC1-B | chr01 | TM01\_44593730 | 44593730 | TM01\_52261266 | 52261266 | 63.988 | 65.91 | 1.922 | donor to CV-118 | 0.9686 |   |
| 26-B20 | BC1-B | chr01 | TM01\_81679702 | 81679702 | TM01\_83762500 | 83762500 | 104.3 | 109.756 | 5.456 | CV-118 to donor | 0.9991 |   |
| 26-B20 | BC1-B | chr01 | TM01\_86826284 | 86826284 | TM01\_87226964 | 87226964 | 117.782 | 118.831 | 1.049 | donor to CV-118 | 0.9616 |   |
| 26-B21 | BC1-B | chr01 | TM01\_89116378 | 89116378 | TM01\_90015211 | 90015211 | 123.781 | 126.135 | 2.354 | CV-118 to donor | 0.9702 |   |
| 26-B22 | BC1-B | chr01 | TM01\_49679946 | 49679946 | TM01\_53276812 | 53276812 | 65.263 | 66.164 | 0.901 | donor to CV-118 | 0.9667 |   |
| 26-B25 | BC1-B | chr01 | TM01\_18212076 | 18212076 | TM01\_19930868 | 19930868 | 46.944 | 51.465 | 4.521 | CV-118 to donor | 0.9827 |   |
| 26-B26 | BC1-B | chr01 | TM01\_83762500 | 83762500 | TM01\_85150961 | 85150961 | 109.756 | 113.393 | 3.637 | CV-118 to donor | 0.9735 |   |
| 26-B27 | BC1-B | chr01 | TM01\_81679702 | 81679702 | TM01\_83762500 | 83762500 | 104.3 | 109.756 | 5.456 | donor to CV-118 | 0.9523 |   |
| 26-B30 | BC1-B | chr01 | TM01\_77065708 | 77065708 | TM01\_77976800 | 77976800 | 92.213 | 94.6 | 2.387 | CV-118 to donor | 0.962 |   |
| 26-C02 | BC1-C | chr01 | TM01\_07511704 | 7511704 | TM01\_08101412 | 8101412 | 18.8 | 20.351 | 1.551 | donor to CV-118 | 0.9502 |   |
| 26-C04 | BC1-C | chr01 | TM01\_14953589 | 14953589 | TM01\_15423446 | 15423446 | 38.374 | 39.61 | 1.236 | donor to CV-118 | 0.9798 |   |
| 26-C04 | BC1-C | chr01 | TM01\_34835627 | 34835627 | TM01\_36690885 | 36690885 | 60.998 | 61.918 | 0.92 | CV-118 to donor | 0.9912 |   |
| 26-C05 | BC1-C | chr01 | TM01\_28729173 | 28729173 | TM01\_31832793 | 31832793 | 57.968 | 59.508 | 1.54 | donor to CV-118 | 0.9755 |   |
| 26-C09 | BC1-C | chr01 | TM01\_15427145 | 15427145 | TM01\_16278252 | 16278252 | 39.619 | 41.858 | 2.239 | CV-118 to donor | 0.9861 |   |
| 26-C10 | BC1-C | chr01 | TM01\_28729173 | 28729173 | TM01\_31832793 | 31832793 | 57.968 | 59.508 | 1.54 | CV-118 to donor | 0.9966 |   |
| 26-C10 | BC1-C | chr01 | TM01\_79230224 | 79230224 | TM01\_79963330 | 79963330 | 97.883 | 99.804 | 1.921 | donor to CV-118 | 0.976 |   |
| 26-C12 | BC1-C | chr01 | TM01\_79702667 | 79702667 | TM01\_81654298 | 81654298 | 99.121 | 104.233 | 5.112 | donor to CV-118 | 0.987 |   |
| 26-C15 | BC1-C | chr01 | TM01\_06829087 | 6829087 | TM01\_07253758 | 7253758 | 17.005 | 18.122 | 1.117 | CV-118 to donor | 0.9852 |   |
| 26-C16 | BC1-C | chr01 | TM01\_76096842 | 76096842 | TM01\_77396805 | 77396805 | 89.675 | 93.081 | 3.406 | CV-118 to donor | 0.9579 |   |
| 26-C16 | BC1-C | chr01 | TM01\_88561197 | 88561197 | TM01\_88957660 | 88957660 | 122.327 | 123.365 | 1.038 | donor to CV-118 | 0.9797 |   |
| 26-C18 | BC1-C | chr01 | TM01\_17809698 | 17809698 | TM01\_18858122 | 18858122 | 45.886 | 48.644 | 2.758 | CV-118 to donor | 0.9579 |   |
| 26-C19 | BC1-C | chr01 | TM01\_08799703 | 8799703 | TM01\_09632586 | 9632586 | 22.188 | 24.378 | 2.19 | donor to CV-118 | 0.9503 |   |
| 26-C19 | BC1-C | chr01 | TM01\_15924848 | 15924848 | TM01\_16278252 | 16278252 | 40.928 | 41.858 | 0.93 | CV-118 to donor | 0.9532 |   |
| 26-C19 | BC1-C | chr01 | TM01\_45966821 | 45966821 | TM01\_73575939 | 73575939 | 64.332 | 83.072 | 18.74 | donor to CV-118 | 0.986 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-C21 | BC1-C | chr01 | TM01\_87189710 | 87189710 | TM01\_88171366 | 88171366 | 118.734 | 121.305 | 2.571 | donor to CV-118 | 0.9553 |   |
| 26-C22 | BC1-C | chr01 | TM01\_45966821 | 45966821 | TM01\_73575939 | 73575939 | 64.332 | 83.072 | 18.74 | CV-118 to donor | 0.9879 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely |
| 26-C23 | BC1-C | chr01 | TM01\_79678015 | 79678015 | TM01\_81073263 | 81073263 | 99.056 | 102.711 | 3.655 | donor to CV-118 | 0.953 |   |
| 26-C26 | BC1-C | chr01 | TM01\_14482682 | 14482682 | TM01\_15423446 | 15423446 | 37.135 | 39.61 | 2.475 | donor to CV-118 | 0.9593 |   |
| 26-C26 | BC1-C | chr01 | TM01\_82824953 | 82824953 | TM01\_86581505 | 86581505 | 107.3 | 117.141 | 9.841 | CV-118 to donor | 0.9798 |   |
| 26-C27 | BC1-C | chr01 | TM01\_17154013 | 17154013 | TM01\_18062572 | 18062572 | 44.161 | 46.551 | 2.39 | CV-118 to donor | 0.9599 |   |
| 26-C29 | BC1-C | chr01 | TM01\_43370356 | 43370356 | TM01\_45962215 | 45962215 | 63.682 | 64.331 | 0.649 | CV-118 to donor | 0.9561 |   |
| 26-C30 | BC1-C | chr01 | TM01\_10702566 | 10702566 | TM01\_11948038 | 11948038 | 27.193 | 30.469 | 3.276 | donor to CV-118 | 0.9947 |   |
| 26-C30 | BC1-C | chr01 | TM01\_88957660 | 88957660 | TM01\_89276378 | 89276378 | 123.365 | 124.2 | 0.835 | CV-118 to donor | 0.9684 |   |
| 26-D25 | BC1-D | chr01 | TM01\_00847881 | 847881 | TM01\_13140778 | 13140778 | 1.273 | 33.606 | 32.333 | CV-118 to donor | 0.7384 | Runs across a stretch where the mother had no donor, so it cannot be placed more closely. Weak: few reads on one side |
| 26-D28 | BC1-D | chr01 | TM01\_12507192 | 12507192 | TM01\_13280778 | 13280778 | 31.939 | 33.974 | 2.035 | donor to CV-118 | 0.9571 |   |

… (875 more rows in the original file)

**Sheet: Markers dropped or moved**

| 271 markers dropped, 56 kept but moved or turned round |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Marker | Action | v3 chrom | v3 bp | Supplied cM | Chrom used | Corrected bp | cM used | Map source | Reason |
| TM01\_01153475 | dropped | chr01 | 1153475 | 2.076 | chr01 | 1153475 | 2.076 | interpolated | donor base missing in heterozygotes: 0 of 30 reads in the F1, 1 of 82 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 21. Reads as CV-118 in every plant |
| TM01\_05624379 | dropped | chr01 | 5624379 | 13.836 | chr01 | 5624379 | 13.836 | interpolated | CV-118 control carries the donor base (22 of 44 reads); reads from a second copy of the site, or site not fixed |
| TM01\_07319566 | dropped | chr01 | 7319566 | 18.295 | chr01 | 7319566 | 18.295 | interpolated | donor base missing in heterozygotes: 0 of 13 reads in the F1, 0 of 37 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 2. Reads as CV-118 in every plant |
| TM01\_08549240 | dropped | chr01 | 8549240 | 21.529 | chr01 | 8549240 | 21.529 | interpolated | CV-118 control carries the donor base (30 of 53 reads); reads from a second copy of the site, or site not fixed |
| TM01\_10080801 | dropped | chr01 | 10080801 | 25.557 | chr01 | 10080801 | 25.557 | interpolated | donor base missing in heterozygotes: 1 of 18 reads in the F1, 1 of 51 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 11. Reads as CV-118 in every plant |
| TM01\_13222211 | dropped | chr01 | 13222211 | 33.82 | chr01 | 13222211 | 33.82 | interpolated | donor base missing in heterozygotes: 0 of 23 reads in the F1, 0 of 75 in F1 plus donor-carrying plants; LA0716 depth 5 vs CV-118 12. Reads as CV-118 in every plant |
| TM01\_18622404 | dropped | chr01 | 18622404 | 48.024 | chr01 | 18622404 | 48.024 | interpolated | donor base missing in heterozygotes: 0 of 35 reads in the F1, 0 of 96 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 22. Reads as CV-118 in every plant |
| TM01\_20643898 | dropped | chr01 | 20643898 | 53.34 | chr01 | 20643898 | 53.34 | interpolated | donor base missing in heterozygotes: 0 of 27 reads in the F1, 0 of 87 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 15. Reads as CV-118 in every plant |
| TM01\_29883537 | dropped | chr01 | 29883537 | 58.541 | chr01 | 29883537 | 58.541 | interpolated | donor base missing in heterozygotes: 1 of 20 reads in the F1, 2 of 82 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 10. Reads as CV-118 in every plant |
| TM01\_35822942 | dropped | chr01 | 35822942 | 61.487 | chr01 | 35822942 | 61.487 | interpolated | CV-118 control carries the donor base (22 of 62 reads); reads from a second copy of the site, or site not fixed |
| TM01\_45552274 | dropped | chr01 | 45552274 | 64.228 | chr01 | 45552274 | 64.228 | interpolated | CV-118 control carries the donor base (9 of 23 reads); reads from a second copy of the site, or site not fixed |
| TM01\_46492769 | dropped | chr01 | 46492769 | 64.464 | chr01 | 46492769 | 64.464 | interpolated | CV-118 control carries the donor base (20 of 69 reads); reads from a second copy of the site, or site not fixed |
| TM01\_46584940 | dropped | chr01 | 46584940 | 64.487 | chr01 | 46584940 | 64.487 | interpolated | donor base missing in heterozygotes: 0 of 13 reads in the F1, 0 of 31 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 17. Reads as CV-118 in every plant |
| TM01\_53016540 | dropped | chr01 | 53016540 | 66.099 | chr01 | 53016540 | 66.099 | interpolated | CV-118 control carries the donor base (6 of 20 reads); reads from a second copy of the site, or site not fixed |
| TM01\_55365312 | dropped | chr01 | 55365312 | 66.687 | chr01 | 55365312 | 66.687 | interpolated | donor base missing in heterozygotes: 0 of 26 reads in the F1, 1 of 84 in F1 plus donor-carrying plants; LA0716 depth 3 vs CV-118 17. Reads as CV-118 in every plant |
| TM01\_55774644 | dropped | chr01 | 55774644 | 66.79 | chr01 | 55774644 | 66.79 | interpolated | CV-118 control carries the donor base (22 of 48 reads); reads from a second copy of the site, or site not fixed |
| TM01\_56461786 | dropped | chr01 | 56461786 | 66.962 | chr01 | 56461786 | 66.962 | interpolated | CV-118 control carries the donor base (8 of 26 reads); reads from a second copy of the site, or site not fixed |
| TM01\_57558492 | dropped | chr01 | 57558492 | 67.237 | chr01 | 57558492 | 67.237 | interpolated | donor base missing in heterozygotes: 0 of 14 reads in the F1, 1 of 44 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 11. Reads as CV-118 in every plant |
| TM01\_67581827 | dropped | chr01 | 67581827 | 69.748 | chr01 | 67581827 | 69.748 | interpolated | donor base missing in heterozygotes: 0 of 19 reads in the F1, 1 of 55 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 10. Reads as CV-118 in every plant |
| TM01\_70304286 | dropped | chr01 | 70304286 | 74.501 | chr01 | 70304286 | 74.501 | interpolated | CV-118 control carries the donor base (10 of 44 reads); reads from a second copy of the site, or site not fixed |
| TM01\_72866034 | dropped | chr01 | 72866034 | 81.212 | chr01 | 72866034 | 81.212 | interpolated | CV-118 control carries the donor base (13 of 47 reads); reads from a second copy of the site, or site not fixed |
| TM01\_74123806 | dropped | chr01 | 74123806 | 84.507 | chr01 | 74123806 | 84.507 | interpolated | donor base missing in heterozygotes: 0 of 41 reads in the F1, 1 of 115 in F1 plus donor-carrying plants; LA0716 depth 3 vs CV-118 18. Reads as CV-118 in every plant |
| TM01\_79093689 | dropped | chr01 | 79093689 | 97.526 | chr01 | 79093689 | 97.526 | interpolated | CV-118 control carries the donor base (57 of 143 reads); reads from a second copy of the site, or site not fixed |
| TM01\_81275186 | dropped | chr01 | 81275186 | 103.24 | chr01 | 81275186 | 103.24 | interpolated | donor base missing in heterozygotes: 0 of 15 reads in the F1, 0 of 40 in F1 plus donor-carrying plants; LA0716 depth 3 vs CV-118 10. Reads as CV-118 in every plant |
| TM01\_81896851 | dropped | chr01 | 81896851 | 104.869 | chr01 | 81896851 | 104.869 | interpolated | donor base missing in heterozygotes: 0 of 30 reads in the F1, 2 of 81 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 22. Reads as CV-118 in every plant |
| TM01\_83924429 | dropped | chr01 | 83924429 | 110.18 | chr01 | 83924429 | 110.18 | interpolated | CV-118 control carries the donor base (19 of 40 reads); reads from a second copy of the site, or site not fixed |
| TM01\_84017324 | dropped | chr01 | 84017324 | 110.424 | chr01 | 84017324 | 110.424 | interpolated | donor base missing in heterozygotes: 0 of 37 reads in the F1, 1 of 102 in F1 plus donor-carrying plants; LA0716 depth 4 vs CV-118 23. Reads as CV-118 in every plant |
| TM01\_84219623 | dropped | chr01 | 84219623 | 110.953 | chr01 | 84219623 | 110.953 | interpolated | CV-118 control carries the donor base (5 of 29 reads); reads from a second copy of the site, or site not fixed |
| TM01\_87511637 | dropped | chr01 | 87511637 | 119.577 | chr01 | 87511637 | 119.577 | interpolated | CV-118 control carries the donor base (10 of 19 reads); reads from a second copy of the site, or site not fixed |
| TM01\_89036297 | dropped | chr01 | 89036297 | 123.571 | chr01 | 89036297 | 123.571 | interpolated | CV-118 control carries the donor base (5 of 14 reads); reads from a second copy of the site, or site not fixed |
| TM02\_03037710 | dropped | chr02 | 3037710 | 10.966 | chr02 | 3037710 | 10.966 | interpolated | CV-118 control carries the donor base (14 of 31 reads); reads from a second copy of the site, or site not fixed |
| TM02\_03722637 | dropped | chr02 | 3722637 | 13.625 | chr02 | 3722637 | 13.625 | interpolated | donor base missing in heterozygotes: 0 of 10 reads in the F1, 0 of 17 in F1 plus donor-carrying plants; LA0716 depth 0 vs CV-118 3. Reads as CV-118 in every plant |
| TM02\_03871794 | dropped | chr02 | 3871794 | 14.204 | chr02 | 3871794 | 14.204 | interpolated | CV-118 control carries the donor base (26 of 63 reads); reads from a second copy of the site, or site not fixed |
| TM02\_03906448 | dropped | chr02 | 3906448 | 14.338 | chr02 | 3906448 | 14.338 | interpolated | donor base missing in heterozygotes: 1 of 23 reads in the F1, 1 of 43 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 7. Reads as CV-118 in every plant |
| TM02\_03919016 | dropped | chr02 | 3919016 | 14.387 | chr02 | 3919016 | 14.387 | interpolated | CV-118 control carries the donor base (7 of 27 reads); reads from a second copy of the site, or site not fixed |
| TM02\_06014249 | dropped | chr02 | 6014249 | 22.518 | chr02 | 6014249 | 22.518 | interpolated | CV-118 control carries the donor base (19 of 56 reads); reads from a second copy of the site, or site not fixed |
| TM02\_06844053 | dropped | chr02 | 6844053 | 25.739 | chr02 | 6844053 | 25.739 | interpolated | CV-118 control carries the donor base (17 of 40 reads); reads from a second copy of the site, or site not fixed |
| TM02\_08327146 | dropped | chr02 | 8327146 | 31.495 | chr02 | 8327146 | 31.495 | interpolated | CV-118 control carries the donor base (37 of 80 reads); reads from a second copy of the site, or site not fixed |
| TM02\_08835405 | dropped | chr02 | 8835405 | 33.467 | chr02 | 8835405 | 33.467 | interpolated | CV-118 control carries the donor base (12 of 26 reads); reads from a second copy of the site, or site not fixed |
| TM02\_10258970 | dropped | chr02 | 10258970 | 38.992 | chr02 | 10258970 | 38.992 | interpolated | CV-118 control carries the donor base (14 of 28 reads); reads from a second copy of the site, or site not fixed |
| TM02\_10398033 | dropped | chr02 | 10398033 | 39.532 | chr02 | 10398033 | 39.532 | interpolated | CV-118 control carries the donor base (10 of 23 reads); reads from a second copy of the site, or site not fixed |
| TM02\_11531273 | dropped | chr02 | 11531273 | 43.93 | chr02 | 11531273 | 43.93 | interpolated | CV-118 control carries the donor base (24 of 68 reads); reads from a second copy of the site, or site not fixed |
| TM02\_11876110 | dropped | chr02 | 11876110 | 45.268 | chr02 | 11876110 | 45.268 | interpolated | CV-118 control carries the donor base (18 of 35 reads); reads from a second copy of the site, or site not fixed |
| TM02\_16623412 | dropped | chr02 | 16623412 | 49.057 | chr02 | 16623412 | 49.057 | interpolated | donor base missing in heterozygotes: 0 of 22 reads in the F1, 0 of 45 in F1 plus donor-carrying plants; LA0716 depth 1 vs CV-118 29. Reads as CV-118 in every plant |
| TM02\_18120173 | dropped | chr02 | 18120173 | 50.088 | chr02 | 18120173 | 50.088 | interpolated | CV-118 control carries the donor base (20 of 45 reads); reads from a second copy of the site, or site not fixed |
| TM02\_31292559 | dropped | chr02 | 31292559 | 58.781 | chr02 | 31292559 | 58.781 | interpolated | donor base missing in heterozygotes: 0 of 10 reads in the F1, 1 of 24 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 5. Reads as CV-118 in every plant |
| TM02\_41124236 | dropped | chr02 | 41124236 | 65.036 | chr02 | 41124236 | 65.036 | interpolated | CV-118 control carries the donor base (24 of 70 reads); reads from a second copy of the site, or site not fixed |
| TM02\_43077271 | dropped | chr02 | 43077271 | 72.261 | chr02 | 43077271 | 72.261 | interpolated | CV-118 control carries the donor base (10 of 38 reads); reads from a second copy of the site, or site not fixed |
| TM02\_43627869 | dropped | chr02 | 43627869 | 74.389 | chr02 | 43627869 | 74.389 | interpolated | CV-118 control carries the donor base (24 of 55 reads); reads from a second copy of the site, or site not fixed |
| TM02\_44461934 | dropped | chr02 | 44461934 | 77.613 | chr02 | 44461934 | 77.613 | interpolated | CV-118 control carries the donor base (18 of 65 reads); reads from a second copy of the site, or site not fixed |
| TM02\_44883895 | dropped | chr02 | 44883895 | 79.244 | chr02 | 44883895 | 79.244 | interpolated | donor base missing in heterozygotes: 0 of 9 reads in the F1, 0 of 27 in F1 plus donor-carrying plants; LA0716 depth 0 vs CV-118 6. Reads as CV-118 in every plant |
| TM02\_48067370 | dropped | chr02 | 48067370 | 91.549 | chr02 | 48067370 | 91.549 | interpolated | donor base missing in heterozygotes: 1 of 11 reads in the F1, 2 of 43 in F1 plus donor-carrying plants; LA0716 depth 0 vs CV-118 6. Reads as CV-118 in every plant |
| TM02\_50274130 | dropped | chr02 | 50274130 | 100.078 | chr02 | 50274130 | 100.078 | interpolated | donor base missing in heterozygotes: 1 of 20 reads in the F1, 1 of 68 in F1 plus donor-carrying plants; LA0716 depth 0 vs CV-118 6. Reads as CV-118 in every plant |
| TM02\_50439011 | dropped | chr02 | 50439011 | 100.716 | chr02 | 50439011 | 100.716 | interpolated | CV-118 control carries the donor base (13 of 43 reads); reads from a second copy of the site, or site not fixed |
| TM03\_01784468 | dropped | chr03 | 1784468 | 4.912 | chr03 | 1784468 | 4.912 | interpolated | donor base missing in heterozygotes: 1 of 18 reads in the F1, 1 of 38 in F1 plus donor-carrying plants; LA0716 depth 2 vs CV-118 12. Reads as CV-118 in every plant |
| TM03\_02888899 | dropped | chr03 | 2888899 | 8.47 | chr03 | 2888899 | 8.47 | interpolated | CV-118 control carries the donor base (23 of 40 reads); reads from a second copy of the site, or site not fixed |
| TM03\_04885859 | dropped | chr03 | 4885859 | 14.905 | chr03 | 4885859 | 14.905 | interpolated | donor base missing in heterozygotes: 0 of 35 reads in the F1, 1 of 98 in F1 plus donor-carrying plants; LA0716 depth 4 vs CV-118 23. Reads as CV-118 in every plant |
| TM03\_06069564 | dropped | chr03 | 6069564 | 18.718 | chr03 | 6069564 | 18.718 | interpolated | donor base missing in heterozygotes: 0 of 9 reads in the F1, 0 of 41 in F1 plus donor-carrying plants; LA0716 depth 0 vs CV-118 7. Reads as CV-118 in every plant |

… (269 more rows in the original file)

**Sheet: Libraries**

| Which plant each library belongs to |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| KASP agreement counts called markers out of the 38 on the panel. |   |   |   |   |   |   |
| Library | Plant on the plate layout | Plant used | Change | Reads per marker | KASP agreement, layout plant | KASP agreement, plant used |
| P1\_A01 | 26-A01 | 26-A01 |   | 1.17 | 36 of 36 | 36 of 36 |
| P1\_B01 | 26-A02 | 26-A02 |   | 2.26 | 36 of 37 | 36 of 37 |
| P1\_C01 | 26-A03 | 26-A03 |   | 1.63 | 37 of 37 | 37 of 37 |
| P1\_D01 | 26-A04 | 26-A04 |   | 2.73 | 37 of 37 | 37 of 37 |
| P1\_E01 | 26-A05 | 26-A05 |   | 2.28 | 36 of 37 | 36 of 37 |
| P1\_F01 | 26-A06 | 26-A06 |   | 2.5 | 36 of 37 | 36 of 37 |
| P1\_G01 | 26-A07 | 26-A07 |   | 1.68 | 36 of 37 | 36 of 37 |
| P1\_H01 | 26-A08 | 26-A08 |   | 2.27 | 38 of 38 | 38 of 38 |
| P1\_A02 | 26-A09 | 26-A09 |   | 2.12 | 37 of 37 | 37 of 37 |
| P1\_B02 | 26-A10 | 26-A10 |   | 1.6 | 37 of 37 | 37 of 37 |
| P1\_C02 | 26-A11 | 26-A11 |   | 1.38 | 35 of 35 | 35 of 35 |
| P1\_D02 | 26-A12 | 26-A12 |   | 1.12 | 38 of 38 | 38 of 38 |
| P1\_E02 | 26-A13 | 26-A13 |   | 1.3 | 38 of 38 | 38 of 38 |
| P1\_F02 | 26-A14 | 26-A14 |   | 1.67 | 38 of 38 | 38 of 38 |
| P1\_G02 | 26-A15 | 26-A15 |   | 1.78 | 37 of 37 | 37 of 37 |
| P1\_H02 | 26-A16 | 26-A16 |   | 1.94 | 36 of 36 | 36 of 36 |
| P1\_A03 | 26-A17 | 26-A17 |   | 2.31 | 37 of 37 | 37 of 37 |
| P1\_B03 | 26-A18 | 26-A18 |   | 3.13 | 35 of 37 | 35 of 37 |
| P1\_C03 | 26-A19 | 26-A19 |   | 2.88 | 35 of 35 | 35 of 35 |
| P1\_D03 | 26-A20 | 26-A20 |   | 1.95 | 37 of 37 | 37 of 37 |
| P1\_E03 | 26-A21 | 26-A21 |   | 1.79 | 38 of 38 | 38 of 38 |
| P1\_F03 | 26-A22 | 26-A22 |   | 1.88 | 36 of 36 | 36 of 36 |
| P1\_G03 | 26-A23 | 26-A23 |   | 1.68 | 37 of 38 | 37 of 38 |
| P1\_H03 | 26-A24 | 26-A24 |   | 1.66 | 36 of 36 | 36 of 36 |
| P1\_A04 | 26-A25 | 26-A25 |   | 1.55 | 38 of 38 | 38 of 38 |
| P1\_B04 | 26-A26 | 26-A26 |   | 1.21 | 36 of 37 | 36 of 37 |
| P1\_C04 | 26-A27 | 26-A27 |   | 1.9 | 33 of 33 | 33 of 33 |
| P1\_D04 | 26-A28 | 26-A28 |   | 2.17 | 37 of 37 | 37 of 37 |
| P1\_E04 | 26-A29 | 26-A29 |   | 0.91 | 35 of 36 | 35 of 36 |
| P1\_F04 | 26-A30 | 26-A30 |   | 1.76 | 35 of 35 | 35 of 35 |
| P1\_G04 | 26-A31 | 26-A31 |   | 1.2 | 37 of 37 | 37 of 37 |
| P1\_H04 | 26-B01 | 26-B01 |   | 1.52 | 36 of 37 | 36 of 37 |
| P1\_A05 | 26-B02 | 26-B02 |   | 1.36 | 36 of 37 | 36 of 37 |
| P1\_B05 | 26-B03 | 26-B03 |   | 1.76 | 38 of 38 | 38 of 38 |
| P1\_C05 | 26-B04 | 26-B04 |   | 1.42 | 36 of 36 | 36 of 36 |
| P1\_D05 | 26-B05 | 26-B05 |   | 2.84 | 37 of 37 | 37 of 37 |
| P1\_E05 | 26-B06 | 26-B06 |   | 1.6 | 35 of 35 | 35 of 35 |
| P1\_F05 | 26-B07 | 26-B07 |   | 1.55 | 35 of 35 | 35 of 35 |
| P1\_G05 | 26-B08 | 26-B08 |   | 1.42 | 36 of 36 | 36 of 36 |
| P1\_H05 | 26-B09 | 26-B09 |   | 3.02 | 38 of 38 | 38 of 38 |
| P1\_A06 | 26-B10 | 26-B10 |   | 2.87 | 36 of 36 | 36 of 36 |
| P1\_B06 | 26-B11 | 26-B11 |   | 2.29 | 34 of 34 | 34 of 34 |
| P1\_C06 | 26-B12 | 26-B12 |   | 1.44 | 35 of 35 | 35 of 35 |
| P1\_D06 | 26-B13 | 26-B13 |   | 2.99 | 37 of 37 | 37 of 37 |
| P1\_E06 | 26-B14 | 26-B14 |   | 2.02 | 38 of 38 | 38 of 38 |
| P1\_F06 | 26-B15 | 26-B15 |   | 2.44 | 37 of 37 | 37 of 37 |
| P1\_G06 | 26-B16 | 26-B16 |   | 2.81 | 36 of 36 | 36 of 36 |
| P1\_H06 | 26-B17 | 26-B17 |   | 1.76 | 37 of 38 | 37 of 38 |
| P1\_A07 | 26-B18 | 26-B18 |   | 1.42 | 36 of 36 | 36 of 36 |
| P1\_B07 | 26-B19 | 26-B19 |   | 2 | 38 of 38 | 38 of 38 |
| P1\_C07 | 26-B20 | 26-B20 |   | 1.73 | 34 of 34 | 34 of 34 |
| P1\_D07 | 26-B21 | 26-B21 |   | 1.1 | 30 of 31 | 30 of 31 |
| P1\_E07 | 26-B22 | 26-B22 |   | 1.37 | 36 of 36 | 36 of 36 |
| P1\_F07 | 26-B23 | 26-B23 |   | 1.76 | 37 of 37 | 37 of 37 |
| P1\_G07 | 26-B24 | 26-B24 |   | 1.68 | 35 of 36 | 35 of 36 |
| P1\_H07 | 26-B25 | 26-B25 |   | 2.11 | 36 of 36 | 36 of 36 |
| P1\_A08 | 26-B26 | 26-B26 |   | 2.52 | 37 of 37 | 37 of 37 |

… (127 more rows in the original file)

**Sheet: Accuracy**

| How accurate the calls are |   |   |   |   |
|---|---|---|---|---|
| KASP: January leaf punch, Cuesta Verde lab, different chemistry. The reads at the KASP marker itself were left out, so each call had to come from its neighbours. Simulation: 5 copies of this population made up with known answers, same markers and same depths, with marker order taken as right. |   |   |   |   |
| Summary |   |   |   |   |
| Measured against | What | Checked | Wrong | Result |
| January KASP | All comparisons made | 6640 | 37 | 99.4% agree |
| January KASP | KASP says donor | 1907 | 25 | 98.7% agree |
| January KASP | KASP says CV-118 | 4733 | 12 | 99.7% agree |
| January KASP | Left uncalled (P between 0.05 and 0.95) | 6774 | 134 | 2.0% not called |
| January KASP | TM09\_54066326, at Sol9 | 181 | 0 | 100.0% agree |
| January KASP | TM02\_48349424, inside qSol2 | 165 | 0 | 100.0% agree |
| January KASP | TM02\_48689673, inside qSol2 | 166 | 0 | 100.0% agree |
| January KASP | For comparison: the VCF GT column, one marker at a time | 5312 | 884 | 83.4% agree |
| January KASP | For comparison: GT column where KASP says donor | 1526 | 855 | 35.8% of donor plants read as CV-118 |
| Simulated plants | Sol9 | 899 | 2 | 0.22% wrong, 1.2% not called |
| Simulated plants | Pale shoulder | 901 | 0 | 0.00% wrong, 1.0% not called |
| Simulated plants | qSol2, left end | 895 | 19 | 2.12% wrong, 1.6% not called |
| Simulated plants | qSol2, peak | 894 | 0 | 0.00% wrong, 1.8% not called |
| Simulated plants | qSol2, right end | 894 | 1 | 0.11% wrong, 1.8% not called |
| Simulated plants | Every marker | 2589432 | 993 | 0.04% wrong, 1.0% not called |
| Simulated plants | BC2 crossovers that happened and could be seen | 5580 | 734 | 86.8% found, inside the reported interval |
| Simulated plants | BC2 crossovers reported | 5116 | 275 | 94.6% hold a true crossover |
| Simulated plants | Recurrent genome %, points from the truth | 910 |   | 95% of plants within 0.2, worst 0.7 |
| Every disagreement with KASP (37) |   |   |   |   |
| Plant | Marker | KASP | Sequence | P(donor) |
| 26-C29 | TM01\_08101412 | Donor | CV-118 | 0.0003 |
| 26-F01 | TM01\_08101412 | CV-118 | Donor | 0.9999 |
| 26-B02 | TM01\_83762500 | CV-118 | Donor | 1 |
| 26-D18 | TM01\_83762500 | Donor | CV-118 | 0 |
| 26-F06 | TM01\_83762500 | Donor | CV-118 | 0 |
| 26-A26 | TM02\_04755605 | Donor | CV-118 | 0 |
| 26-C15 | TM02\_25239676 | Donor | CV-118 | 0 |
| 26-A06 | TM03\_05615303 | CV-118 | Donor | 0.9998 |
| 26-A18 | TM03\_33642812 | Donor | CV-118 | 0 |
| 26-C06 | TM03\_33642812 | Donor | CV-118 | 0 |
| 26-D10 | TM03\_33642812 | Donor | CV-118 | 0.0339 |
| 26-E28 | TM03\_33642812 | Donor | CV-118 | 0.0001 |
| 26-A02 | TM04\_59147673 | Donor | CV-118 | 0 |
| 26-A07 | TM04\_59147673 | Donor | CV-118 | 0 |
| 26-E30 | TM05\_05649004 | CV-118 | Donor | 0.9984 |
| 26-F02 | TM05\_05649004 | CV-118 | Donor | 1 |
| 26-B21 | TM05\_30035800 | CV-118 | Donor | 0.9996 |
| 26-A23 | TM05\_59807622 | CV-118 | Donor | 0.9997 |
| 26-B24 | TM05\_59807622 | CV-118 | Donor | 0.9999 |
| 26-D12 | TM05\_59807622 | CV-118 | Donor | 0.9706 |
| 26-D05 | TM06\_43308540 | CV-118 | Donor | 1 |
| 26-E07 | TM06\_43308540 | Donor | CV-118 | 0 |
| 26-B01 | TM07\_31386756 | Donor | CV-118 | 0 |
| 26-C01 | TM07\_62678542 | Donor | CV-118 | 0 |
| 26-A18 | TM09\_62765201 | Donor | CV-118 | 0.0002 |
| 26-C31 | TM09\_62765201 | CV-118 | Donor | 0.9997 |
| 26-E29 | TM09\_62765201 | Donor | CV-118 | 0 |
| 26-C14 | TM10\_05809109 | CV-118 | Donor | 0.9999 |
| 26-C19 | TM10\_05809109 | Donor | CV-118 | 0.0002 |
| 26-E30 | TM10\_05809109 | Donor | CV-118 | 0.0008 |
| 26-D01 | TM10\_59928033 | Donor | CV-118 | 0.0171 |
| 26-B17 | TM11\_30012486 | Donor | CV-118 | 0 |
| 26-A05 | TM11\_49799638 | Donor | CV-118 | 0.0003 |
| 26-D14 | TM12\_05993731 | Donor | CV-118 | 0 |
| 26-A29 | TM12\_61865234 | Donor | CV-118 | 0 |
| 26-C29 | TM12\_61865234 | Donor | CV-118 | 0 |

… (1 more rows in the original file)

**Sheet: BC1 mothers**

| Donor pieces the six BC1 mothers carried |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The mothers were thrown out unsequenced. These are rebuilt from their offspring. |   |   |   |   |   |   |   |   |
| BC1 mother | Chrom | Donor piece, v3 bp | Length Mb | First donor marker | Last donor marker | cM at first | cM at last | Markers |
| BC1-A | chr02 | chr02:32,173,013-53,000,000 | 20.827 | TM02\_33107473 | TM02\_52779594 | 59.936 | 109.763 | 103 |
| BC1-A | chr03 | chr03:1-8,461,464 | 8.4615 | TM03\_00362463 | TM03\_08396029 | 0.33 | 26.214 | 53 |
| BC1-A | chr03 | chr03:62,801,289-65,000,000 | 2.1987 | TM03\_62872473 | TM03\_64731144 | 105.799 | 111.763 | 11 |
| BC1-A | chr04 | chr04:10,308,680-14,837,322; chr04:16,113,979-57,060,738 | 45.4754 | TM04\_10313665 | TM04\_56906879 | 27.9 | 77.5471 | 126 |
| BC1-A | chr05 | chr05:1-65,000,000 | 65 | TM05\_00349280 | TM05\_64571373 | 0.241 | 93.371 | 232 |
| BC1-A | chr07 | chr07:11,853,130-68,000,000 | 56.1469 | TM07\_11939074 | TM07\_67392434 | 29.516 | 90.983 | 167 |
| BC1-A | chr08 | chr08:1-56,921,676 | 56.9217 | TM08\_00735799 | TM08\_56891560 | 1.206 | 68.691 | 184 |
| BC1-A | chr09 | chr09:7,834,150-68,000,000 | 60.1658 | TM09\_07959466 | TM09\_67686014 | 20.7645 | 99.695 | 220 |
| BC1-A | chr11 | chr11:1-54,000,000; chr04:14,837,322-16,113,979 | 55.2767 | TM11\_00291156 | TM11\_53751924 | 0.229 | 87.739 | 223 |
| BC1-B | chr01 | chr01:1-3,863,432 | 3.8634 | TM01\_00847881 | TM01\_03827031 | 1.273 | 9.109 | 19 |
| BC1-B | chr01 | chr01:13,394,376-91,000,000 | 77.6056 | TM01\_13465563 | TM01\_90352084 | 34.46 | 127.018 | 243 |
| BC1-B | chr02 | chr02:1-10,830,913 | 10.8309 | TM02\_00510266 | TM02\_10773431 | 1.158 | 40.989 | 97 |
| BC1-B | chr03 | chr03:1-65,000,000 | 65 | TM03\_00362463 | TM03\_64731144 | 0.33 | 111.763 | 270 |
| BC1-B | chr04 | chr04:1-14,837,322; chr04:16,113,979-64,000,000 | 62.7233 | TM04\_00347168 | TM04\_63707921 | 0.253 | 97.703 | 242 |
| BC1-B | chr05 | chr05:1-65,000,000 | 65 | TM05\_00349280 | TM05\_64571373 | 0.241 | 93.371 | 232 |
| BC1-B | chr07 | chr07:1-10,459,035 | 10.459 | TM07\_00478531 | TM07\_10369382 | 0.523 | 25.545 | 57 |
| BC1-B | chr08 | chr08:1-9,145,054 | 9.1451 | TM08\_00735799 | TM08\_09105992 | 1.206 | 22.237 | 49 |
| BC1-B | chr09 | chr09:1-68,000,000 | 68 | TM09\_00466092 | TM09\_67686014 | 0.524 | 99.695 | 270 |
| BC1-B | chr10 | chr10:44,283,480-65,000,000 | 20.7165 | TM10\_44603196 | TM10\_64574598 | 46.74 | 81.459 | 69 |
| BC1-B | chr11 | chr11:42,615,579-54,000,000 | 11.3844 | TM11\_43129378 | TM11\_53751924 | 55.5 | 87.739 | 77 |
| BC1-B | chr12 | chr12:61,234,206-67,000,000 | 5.7658 | TM12\_61331165 | TM12\_66428930 | 76.321 | 89.074 | 28 |
| BC1-C | chr01 | chr01:5,484,392-46,395,270 | 40.9109 | TM01\_05627327 | TM01\_45966821 | 13.844 | 64.332 | 151 |
| BC1-C | chr01 | chr01:73,565,398-91,000,000 | 17.4346 | TM01\_73575939 | TM01\_90352084 | 83.072 | 127.018 | 79 |
| BC1-C | chr02 | chr02:42,239,200-53,000,000 | 10.7608 | TM02\_42374143 | TM02\_52779594 | 69.543 | 109.763 | 71 |
| BC1-C | chr03 | chr03:49,699,836-65,000,000 | 15.3002 | TM03\_50115862 | TM03\_64731144 | 66.334 | 111.763 | 104 |
| BC1-C | chr04 | chr04:3,079,262-14,837,322; chr04:16,113,979-64,000,000 | 59.6441 | TM04\_03428310 | TM04\_63707921 | 8.8 | 97.703 | 225 |
| BC1-C | chr05 | chr05:51,601,086-65,000,000 | 13.3989 | TM05\_51656809 | TM05\_64571373 | 58.589 | 93.371 | 68 |
| BC1-C | chr06 | chr06:4,053,452-40,374,672 | 36.3212 | TM06\_04378394 | TM06\_40328163 | 14.004 | 62.262 | 120 |
| BC1-C | chr08 | chr08:1-42,064,556 | 42.0646 | TM08\_00735799 | TM08\_41767442 | 1.206 | 45.1 | 122 |
| BC1-C | chr09 | chr09:14,185,256-68,000,000 | 53.8147 | TM09\_14395380 | TM09\_67686014 | 36.0806 | 99.695 | 190 |
| BC1-C | chr10 | chr10:1-65,000,000 | 65 | TM10\_00589516 | TM10\_64574598 | 0.777 | 81.459 | 200 |
| BC1-C | chr11 | chr11:51,716,000-54,000,000 | 2.284 | TM11\_51900472 | TM11\_53751924 | 82.12 | 87.739 | 15 |
| BC1-D | chr01 | chr01:12,025,962-16,762,501 | 4.7365 | TM01\_12103816 | TM01\_16370989 | 30.878 | 42.102 | 35 |
| BC1-D | chr03 | chr03:31,096,258-62,968,327 | 31.8721 | TM03\_31435745 | TM03\_62872473 | 54.954 | 105.799 | 123 |
| BC1-D | chr04 | chr04:1-10,680,154 | 10.6802 | TM04\_00347168 | TM04\_10561210 | 0.253 | 28.5867 | 76 |
| BC1-D | chr05 | chr05:56,059,440-65,000,000 | 8.9406 | TM05\_56614066 | TM05\_64571373 | 71.94 | 93.371 | 46 |
| BC1-D | chr06 | chr06:1-47,000,000 | 47 | TM06\_00361661 | TM06\_46653027 | 0.58 | 83.314 | 198 |
| BC1-D | chr07 | chr07:1-33,236,588 | 33.2366 | TM07\_00478531 | TM07\_31939338 | 0.523 | 46.283 | 109 |
| BC1-D | chr08 | chr08:1-64,000,000 | 64 | TM08\_00735799 | TM08\_63002440 | 1.206 | 83.984 | 213 |
| BC1-D | chr09 | chr09:1-63,360,579 | 63.3606 | TM09\_00466092 | TM09\_63283811 | 0.524 | 87.4885 | 238 |
| BC1-D | chr10 | chr10:1-65,000,000 | 65 | TM10\_00589516 | TM10\_64574598 | 0.777 | 81.459 | 200 |
| BC1-D | chr11 | chr11:7,709,976-47,039,204; chr04:15,950,488-16,113,979 | 39.4927 | TM04\_15987715 | TM11\_46936177 | 24.0282 | 67.0534 | 127 |
| BC1-E | chr02 | chr02:14,228,192-53,000,000 | 38.7718 | TM02\_14843057 | TM02\_52779594 | 47.831 | 109.763 | 143 |
| BC1-E | chr03 | chr03:12,082,718-65,000,000 | 52.9173 | TM03\_12173644 | TM03\_64731144 | 38.386 | 111.763 | 191 |
| BC1-E | chr05 | chr05:1-15,677,682 | 15.6777 | TM05\_00349280 | TM05\_15644444 | 0.241 | 40.423 | 82 |
| BC1-E | chr06 | chr06:1-23,102,344 | 23.1023 | TM06\_00361661 | TM06\_22217639 | 0.58 | 41.842 | 90 |
| BC1-E | chr07 | chr07:1-53,886,561 | 53.8866 | TM07\_00478531 | TM07\_53630987 | 0.523 | 56.309 | 146 |
| BC1-E | chr08 | chr08:1-64,000,000 | 64 | TM08\_00735799 | TM08\_63002440 | 1.206 | 83.984 | 213 |
| BC1-E | chr09 | chr09:10,785,056-54,421,587; chr09:57,002,017-57,362,745 | 43.9973 | TM09\_10987667 | TM09\_57018417 | 28.6305 | 63.8698 | 101 |
| BC1-E | chr10 | chr10:4,708,715-51,446,623 | 46.7379 | TM10\_04887599 | TM10\_51289751 | 10.916 | 50.247 | 119 |
| BC1-E | chr12 | chr12:1-63,733,632 | 63.7336 | TM12\_00526498 | TM12\_62887203 | 0.649 | 80.214 | 211 |
| BC1-F | chr01 | chr01:1-77,018,318 | 77.0183 | TM01\_00847881 | TM01\_76970929 | 1.273 | 91.965 | 264 |
| BC1-F | chr02 | chr02:47,842,262-53,000,000 | 5.1577 | TM02\_47912698 | TM02\_52779594 | 90.951 | 109.763 | 30 |
| BC1-F | chr03 | chr03:3,728,321-53,308,784 | 49.5805 | TM03\_03844701 | TM03\_53186938 | 11.55 | 74.718 | 159 |
| BC1-F | chr05 | chr05:2,671,766-14,847,592 | 12.1758 | TM05\_02804058 | TM05\_14760883 | 6.88 | 38.395 | 65 |
| BC1-F | chr06 | chr06:1-47,000,000 | 47 | TM06\_00361661 | TM06\_46653027 | 0.58 | 83.314 | 198 |
| BC1-F | chr07 | chr07:65,002,043-68,000,000 | 2.998 | TM07\_65171976 | TM07\_67392434 | 85.388 | 90.983 | 14 |

… (6 more rows in the original file)

## CVS-2611\_memo\_to\_Edward\_Scott.docx

[Open the file](output/CVS-2611_memo_to_Edward_Scott.docx) · Word document, 106 KB

**MEMO**

**To:** Edward Scott, Cuesta Verde Seed Company Cc: Aisha Hamilton, Agnieszka Hill

**From:** Jordan Ruiz, Islais Creek Genotyping

**Date:** 11 March 2026

**Subject:** CVS-2611: the six plants to cross

##### Cross these six

All six carry Sol9, are clear of pale shoulder, and have set fruit. The compromise is 26-A17, which is below your 88%.

| **Plant**  | **Bench** | **Mother** | **Recurrent genome** | **qSol2**           | **BC3 seedlings** | **What you give up**                                                                                                              |
|------------|-----------|------------|----------------------|---------------------|-------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **26-E05** | 6-07      | BC1-E      | 94.6%                | Yes, all of it      | 11                | None.                                                                                                                             |
| **26-E08** | 6-10      | BC1-E      | 92.3%                | Yes, all of it      | 11                | None. It is the second plant from BC1-E, so that mother is full.                                                                  |
| **26-A17** | 1-17      | BC1-A      | 82.8%                | Yes, all of it      | 11                | **82.8% is under your 88%.** It is the only plant outside BC1-E that is clear of pale shoulder and has all of qSol2.              |
| **26-F12** | 7-21      | BC1-F      | 91.7%                | Part, with the peak | 11                | Part of qSol2. The donor piece starts near 47.84 Mb. It has your peak at 48.26 but lacks the first 0.7 Mb of the 2.3 Mb interval. |
| **26-C22** | 4-11      | BC1-C      | 90.0%                | No                  | 5                 | No qSol2.                                                                                                                         |
| **26-B09** | 2-16      | BC1-B      | 88.8%                | No                  | 5                 | No qSol2. Just over 88%.                                                                                                          |

**Your rules.** Sol9: six of six. Pale shoulder gone: six of six. qSol2: three with all of it, and F12 with part. Two per mother: met. 88%: five of six. I gave up 88% on A17 because you rank qSol2 above it. Without A17 you would have two plants with the whole interval.

**There is little to choose from.** Outside BC1-E, only four of the 151 plants we could call are clear of pale shoulder, and all four are in the table. None from BC1-D is. Every BC1-E plant is clear, because that mother had already lost it. If E05 or E08 fails, use **26-E12** (bench 6-14, 90.0%, all of qSol2). A17, F12, C22 and B09 have no stand-in.

##### Where the donor piece ends around Sol9

| **Plant**  | **Starts between (chr09, v3 bp)** | **cM** | **Mb before Sol9** | **Stops between (chr09, v3 bp)** | **cM** | **Mb past Sol9** |
|------------|-----------------------------------|--------|--------------------|----------------------------------|--------|------------------|
| **26-E05** | 51,810,472 to 52,480,385          | 57.5   | 1.6 to 2.3         | 56,985,617 to 57,018,417         | 63.9   | 0.69 to 0.73     |
| **26-E08** | 49,680,674 to 50,105,866          | 50.9   | 4.0 to 4.4         | 56,985,617 to 57,018,417         | 63.9   | 0.69 to 0.73     |
| **26-A17** | 7,708,835 to 7,959,466            | 20.8   | 46.1 to 46.4       | 57,045,589 to 57,239,469         | 63.3   | 0.47 to 0.67     |
| **26-F12** | 3,752,089 to 4,227,330            | 10.7   | 49.9 to 50.3       | 57,045,589 to 57,308,708         | 63.1   | 0.40 to 0.67     |
| **26-C22** | 27,656,792 to 31,686,800          | 40.7   | 22.4 to 26.4       | 57,045,589 to 57,239,469         | 63.3   | 0.47 to 0.67     |
| **26-B09** | 7,708,835 to 8,219,071            | 21.5   | 45.9 to 46.4       | 57,018,417 to 57,239,469         | 63.3   | 0.47 to 0.69     |

(picture)

Sol9 is at 62.0 cM and pale shoulder at 64.5 cM. All six stop short of pale shoulder, which is 0.9 Mb past Sol9. The v3 positions on that side look too far away because v3 has that block back to front (see page 2). On the other side, A17, F12, B09 and C22 still carry 22 to 50 Mb of donor. That is the piece to cut in BC3.

##### BC3 seedlings

The six picks need **54 seedlings** of your 384: 11 for each plant with qSol2 and 5 for each without. That gives each a 95% chance of at least one seedling that keeps Sol9, keeps qSol2 where the mother has it, and is clear of pale shoulder. If you want the qSol2 stretch unbroken end to end, make it 12 instead of 11. Here is what the plants I turned down would have cost:

| **Turned down**         | **Recurrent genome** | **qSol2**      | **Pale shoulder** | **Seedlings** | **Why not**                                                                                         |
|-------------------------|----------------------|----------------|-------------------|---------------|-----------------------------------------------------------------------------------------------------|
| **26-A05** (bench 1-05) | 95.4%                | Yes, all of it | **Carries it**    | **442**       | The best on paper of those with qSol2. It needs more than the whole bench. The range is 249 to 882. |
| **26-D11** (bench 5-07) | 95.3%                | No             | **Carries it**    | **221**       | Aisha’s best looking plant. The range is 124 to 441.                                                |
| **26-E26** (bench 7-04) | 95.8%                | No             | Clear             | 5             | Third plant from BC1-E, and no qSol2.                                                               |
| **26-E19** (bench 6-21) | 95.0%                | Yes, all of it | Clear             | n/a           | No fruit from nine pollinations.                                                                    |

That leaves 330 places. I would spend them on cutting the long side of Sol9. For a 95% chance of one good seedling with the donor piece ending within 10 cM (3.6 Mb) of Sol9 on that side, sow 65 from C22 or B09, or 131 from A17 or F12. There is not room to do all four.

##### How accurate the calls are

I checked them against your January KASP, which used different leaf tissue in a different lab. The calls agree at **6,603 of 6,640 points (99.4%)**. At Sol9 and at the two KASP markers inside qSol2 there is no disagreement on any plant. Nor is there any on the six picks, at any marker. The 37 misses are scattered over 33 plants, and no marker has more than four.

KASP has no marker at pale shoulder, so that call rests on our reads alone. Across the 35 markers around it, each pick has 63 to 98 reads. A carrier would show 24 to 37 donor reads. Five picks show none and F12 shows one, which is the normal error rate. In simulated plants with known answers, pale shoulder was never called wrong in 901 calls, and recurrent genome was within 0.2 points for 95% of plants. The ends of donor pieces are less certain than the calls: 87% of the simulated crossovers fell inside the interval I would have given you.

Pale shoulder is dominant, so you have your own check: ripen the fruit these six have already set and look at the shoulders.

##### Where I departed from your plan and the files

- **Pale shoulder is 2.5 cM from Sol9, not 7.5.** The v3 assembly has the block from about 54.42 to 57.36 Mb reversed. Inheritance in your plants fits the turned-round order 10³⁴ times better. Nobody has yet checked that stretch of the assembly by another method. It also explains 2023: 7.5 cM should have given you about 18 breaks in 256 gametes, and you found 7. Our plants gave 4 in 151. I used both counts together, 2.7%, for the seedling numbers. On the v3 distance, A05 would have looked affordable at 170. Which plants are clear does not depend on this, only the distances and the seedling numbers.

- **Sixteen samples were swapped on our plate, and I have put them right.** Columns 4 and 5 of plate 2 (D25 to D30 and E01, E02 against E03 to E10) changed places, in strips we re-ligated on 19 February. Your tags are correct. KASP agreement for these 16 is 70% as labeled and 99.8% once swapped back. E05 and E08 are among them. Uncorrected, we would have sent you to D27 and D30, which both carry pale shoulder.

- **271 of the 3,146 markers are dropped, and 16 moved from chromosome 4 to 11.** Eight of the dropped ones sit together just before Sol9. They read as CV-118 in every plant and would have shown a false end to the donor piece.

- **Two plants are not called:** 26-C07 and 26-F25 had almost no reads. Five more I would not cross, from Aisha’s log: D02 (dead), B14, E19 and F20 (little or no fruit), and C28 (no open truss).

All 184 plants, every donor piece, every crossover and every marker dropped or moved are in CVS-2611_BC2F1_calls.xlsx.

## cvs2611\_haplotype\_caller.py

[Open the file](output/cvs2611_haplotype_caller.py) · Python code, 57 KB

```
#!/usr/bin/env python3
"""
CVS-2611 haplotype caller: BC2F1 plants, CV-118 x LA0716, skim-GBS read counts.

    python cvs2611_haplotype_caller.py                      (files in ./inputs, results in ./output)
    python cvs2611_haplotype_caller.py --inputs DIR --output DIR

Needs numpy, scipy, pandas, openpyxl. No imputation package. Takes a few minutes. Same input, same output.

HOW A PLANT GETS ITS CALL
-------------------------
1. A read is a coin toss. In a CV-118/CV-118 stretch a read shows the donor base only by
   error (rate ERR). In a CV-118/donor stretch it shows the donor base with probability p,
   learned for each marker from the F1 libraries and the plants themselves (the recurrent base
   is favoured at most markers, so p is about 0.41, not 0.50). At under 2 reads a marker, one
   marker proves nothing: a heterozygote shows no donor read about half the time.
2. So neighbouring markers are read together. Every plant is a gamete of its BC1 mother. At each
   point the gamete carries one of the mother's two copies: the pure CV-118 copy, or the copy from
   the F1 (donor in places, CV-118 elsewhere). That is the hidden state. Between two markers it
   changes with the Haldane recombination fraction for the cM between them.
3. The mothers were never sequenced. Each is rebuilt from her ~30 offspring: where no offspring
   has donor reads she had none to give. (30 plants that all miss a donor copy by chance: 1 in 2^30.)
4. A change of state where the mother has donor is a BC2 crossover. A donor piece that ends
   because the mother's piece ended is a BC1 break. It is reported as "BC1 break", never
   as a crossover.
5. Forward-backward gives the probability of donor at every marker and at the three loci.
   P >= CALL is "donor", P <= 1-CALL is "CV-118", anything between is "not called".
   --explain PLANT CHROM prints the reads and the probability, marker by marker.

BEFORE CALLING
--------------
 a. Markers failing the parent and F1 controls are dropped (drop_markers).
 b. Each library is matched to the January KASP calls, and mislabelled ones are reassigned (match_samples).
 c. Marker order is tested against the plants' own inheritance. Blocks in the wrong place or
    the wrong way round are moved (repair_order).
"""
import argparse, gzip, os, sys
import numpy as np, pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.stats import beta, poisson
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# ------------------------------------------------------------------ settings
ERR = 0.003          # donor reads seen in CV-118 stretches run at 0.2%. 0.3% is used, to be safe
CALL = 0.95          # probability needed to make a call
MIN_DEPTH = 0.4      # reads per marker. The contract minimum, below which a plant is not called
MOVE_LOD = 10        # log10 likelihood gain needed before a block of markers is moved
N_SIM = 5            # simulated copies of the whole population for the accuracy test
SEED = 2611
LOCI = {             # plan rev. 4, section 2. chrom, v3 bp
    'Sol9': ('chr09', 54073540), 'Pale': ('chr09', 56796393),
    'qSol2_L': ('chr02', 47149261), 'qSol2_peak': ('chr02', 48261737), 'qSol2_R': ('chr02', 49477700)}
F2_BREAKS, F2_GAMETES = 7, 256          # plan rev. 4: Sol9 to pale shoulder
BENCH = 384

LN10 = np.log(10)
def haldane(cm): return 0.5 * (1 - np.exp(-2 * np.maximum(cm, 0.01) / 100))


# ------------------------------------------------------------------ input
def load(d):
    f = os.path.join(d, 'CVS-2611_gbs.vcf.gz')
    chrlen = {}
    with gzip.open(f, 'rt') as h:
        n = 0
        for line in h:
            if not line.startswith('##'): break
            n += 1
            if line.startswith('##contig'):
                a = line.split('ID=')[1].split(',')[0]; chrlen[a] = int(line.split('length=')[1].split('>')[0])
    v = pd.read_csv(f, sep='\t', skiprows=n)
    libs = list(v.columns[9:])
    ref = np.zeros((len(v), len(libs)), int); alt = ref.copy()
    for j, l in enumerate(libs):
        ad = v[l].str.split(':').str[1].str.split(',')
        ref[:, j] = ad.str[0].astype(int); alt[:, j] = ad.str[1].astype(int)
    gt = np.array([v[l].str.split(':').str[0].values for l in libs]).T
    m = pd.read_csv(os.path.join(d, 'CV118_v3_marker_map.csv'))
    assert (m.marker.values == v.ID.values).all(), 'map and VCF list different markers'
    m['ref'], m['alt'] = v.REF.values, v.ALT.values
    plate = pd.read_excel(os.path.join(d, 'CVS-2611_plate_layout.xlsx'), sheet_name='Library list').set_index('library_id').loc[libs]
    k = pd.read_csv(os.path.join(d, 'CVS_kasp_panel_jan2026.csv'), index_col=0)
    log = pd.read_excel(os.path.join(d, 'GH3_BC2F1_plant_log.xlsx'), header=3).set_index('plant_id')
    k = k.loc[log.index]
    refb = m.set_index('marker').ref
    kasp = pd.DataFrame({c: [np.nan if x == '?' else float(sum(b != refb[c] for b in x.split(':'))) for x in k[c]] for c in k}, index=k.index)
    return dict(m=m, ref=ref, alt=alt, gt=gt, libs=libs, plate=plate, kasp=kasp, log=log, chrlen=chrlen)


# ------------------------------------------------------------------ likelihoods and HMM
def read_lik(ref, alt, p):
    """log P(reads) if CV-118/CV-118, and if CV-118/donor."""
    return (ref * np.log(1 - ERR) + alt * np.log(ERR),
            ref * np.log(1 - p)[:, None] + alt * np.log(p)[:, None])

def forward_backward(l0, l1, rf, backward=True):
    """Two-state HMM, many plants at once. l0, l1: markers x plants log-likelihoods. Returns P(state 1), log-likelihood."""
    l = np.stack([l0, l1], -1); top = l.max(-1, keepdims=True); l = np.exp(l - top); ll = top.sum()
    n = len(l); f = np.empty_like(l); x = l[0] * 0.5
    for i in range(n):
        if i: x = (f[i-1] * (1 - rf[i-1]) + f[i-1][:, ::-1] * rf[i-1]) * l[i]
        s = x.sum(-1, keepdims=True); ll += np.log(s).sum(); f[i] = x / s
    if not backward: return None, ll
    b = np.ones_like(l)
    for i in range(n - 2, -1, -1):
        y = l[i+1] * b[i+1]; x = y * (1 - rf[i]) + y[:, ::-1] * rf[i]; b[i] = x / x.sum(-1, keepdims=True)
    g = f * b
    return (g / g.sum(-1, keepdims=True))[..., 1], ll

def viterbi(l0, l1, rf):
    """Most likely state path. l0, l1: markers x plants. Returns 0/1 path, markers x plants."""
    n, k = l0.shape; s = np.stack([l0[0], l1[0]]); back = np.zeros((n, 2, k), int); ar = np.arange(k)
    for i in range(1, n):
        st, sw = np.log(1 - rf[i-1]), np.log(rf[i-1])
        a0 = np.stack([s[0] + st, s[1] + sw]); a1 = np.stack([s[0] + sw, s[1] + st])
        back[i, 0], back[i, 1] = a0.argmax(0), a1.argmax(0)
        s = np.stack([a0.max(0) + l0[i], a1.max(0) + l1[i]])
    path = np.empty((n, k), int); path[-1] = s.argmax(0)
    for i in range(n - 1, 0, -1): path[i-1] = back[i, path[i], ar]
    return path

def mother_path(l0, l1, rf):
    """Where the BC1 mother carried donor, from all her offspring pooled: no plant has donor
    reads, against a half chance for each plant."""
    return viterbi(l0.sum(1, keepdims=True), (np.logaddexp(l0, l1) - np.log(2)).sum(1, keepdims=True), rf)[:, 0]

def call_chrom(l0, l1, cm, fam, full=False):
    """Mother-aware HMM on one chromosome. log10 likelihood, or (with full) mothers, P(gamete copy), P(donor), path."""
    rf = haldane(np.abs(np.diff(cm))); ll = 0
    M, H, V = np.zeros((len(cm), 6), int), np.zeros(l0.shape), np.zeros(l0.shape, int)
    for k, f in enumerate('ABCDEF'):
        q = np.where(fam == f)[0]
        mp = mother_path(l0[:, q], l1[:, q], rf); sw = np.abs(np.diff(mp))
        e1 = np.where(mp[:, None] == 1, l1[:, q], l0[:, q])
        h, part = forward_backward(l0[:, q], e1, rf, full)
        ll += part + (sw * np.log(rf) + (1 - sw) * np.log(1 - rf)).sum()
        if full: M[:, k], H[:, q], V[:, q] = mp, h, viterbi(l0[:, q], e1, rf)
    if not full: return ll / LN10
    mx = M[:, ['ABCDEF'.index(f) for f in fam]]
    return M, H, H * mx, V


# ------------------------------------------------------------------ step a, b: markers and samples
def drop_markers(D):
    """Marker filter. Rules need no plant calls, except the second half of rule 3."""
    ref, alt, s = D['ref'], D['alt'], D['plate']['sample'].values
    dep = ref + alt; col = lambda t: [j for j in range(len(s)) if s[j].startswith(t)]
    cv, la, f1 = col('CV-118'), col('LA0716'), col('F1')
    c_alt, c_dep = alt[:, cv].sum(1), dep[:, cv].sum(1); l_dep, l_ref = dep[:, la].sum(1), ref[:, la].sum(1)
    f_alt, f_dep = alt[:, f1].sum(1), dep[:, f1].sum(1)
    why = np.array([''] * len(ref), object)
    r1 = (c_alt >= 3) & (c_alt / np.maximum(c_dep, 1) > 0.05)
    why[r1] = [f'CV-118 control carries the donor base ({a} of {d} reads); reads from a second copy of the site, or site not fixed' for a, d in zip(c_alt[r1], c_dep[r1])]
    r2 = (why == '') & (l_ref >= 3) & (l_ref / np.maximum(l_dep, 1) > 0.15)
    why[r2] = 'LA0716 control carries the CV-118 base'
    suspect = (why == '') & (f_alt / np.maximum(f_dep, 1) < 0.15)     # settled in drop_null()
    D.update(f_alt=f_alt, f_dep=f_dep, l_dep=l_dep, c_dep=c_dep, why=why, suspect=suspect)

def drop_null(D, donor):
    """Rule 3. Donor base missing from heterozygotes: F1 libraries plus the plants that the
    markers on both sides call donor. Such a marker reads as CV-118 in every plant."""
    a = D['f_alt'] + (D['alt'][:, D['use_bc']] * donor).sum(1)
    n = D['f_dep'] + ((D['ref'] + D['alt'])[:, D['use_bc']] * donor).sum(1)
    null = D['suspect'] & (a / np.maximum(n, 1) < 0.08)
    for i in np.where(null)[0]:
        D['why'][i] = (f'donor base missing in heterozygotes: {D["f_alt"][i]} of {D["f_dep"][i]} reads in the F1, {a[i]} of {n[i]} in F1 plus '
                       f'donor-carrying plants; LA0716 depth {D["l_dep"][i]} vs CV-118 {D["c_dep"][i]}. Reads as CV-118 in every plant')

def match_samples(D):
    """Compare each library with every plant's January KASP calls (38 markers, separate leaf
    tissue, different lab). Reads within 6 good markers of each KASP site are pooled."""
    m, K = D['m'], D['kasp']; good = (D['why'] == '') & ~D['suspect']; p0 = 0.41
    n = len(D['libs']); S = np.zeros((n, len(K)))
    for c in K:
        i = int(np.where(m.marker == c)[0][0]); near = np.where(good & (m.chrom == m.chrom[i]))[0]
        near = near[np.argsort(np.abs(near - i))[:13]]
        r, a = D['ref'][near].sum(0), D['alt'][near].sum(0)
        d = (a * np.log(p0) + r * np.log(1 - p0)) - (a * np.log(ERR) + r * np.log(1 - ERR))
        d = np.clip(d, -2 * LN10, 2 * LN10); lik1 = -np.logaddexp(0, -d); lik0 = -np.logaddexp(0, d)
        g = K[c].values
        S += np.where(g == 1, lik1[:, None], np.where(g == 0, lik0[:, None], 0))
    S /= LN10
    lab = D['plate']['sample'].values; bc = np.array([j for j in range(n) if lab[j] in K.index]); dep = (D['ref'] + D['alt']).mean(0)
    strong = np.array([j for j in bc if dep[j] >= MIN_DEPTH])
    _, pick = linear_sum_assignment(-S[strong][:, [K.index.get_loc(lab[j]) for j in strong]])
    new = lab.copy(); rows = []
    for j, q in zip(strong, pick):
        own, got = lab[j], lab[strong[q]]
        so, sg = S[j, K.index.get_loc(own)], S[j, K.index.get_loc(got)]
        if got != own and sg - so > 3: new[j] = got
        rows.append((D['libs'][j], own, new[j], round(so, 1), round(sg, 1)))
    D['id_table'] = pd.DataFrame(rows, columns=['library', 'plate layout says', 'plant by KASP match', 'log10 fit, layout plant', 'log10 fit, matched plant'])
    D['plant'], D['bc'], D['depth'] = new, bc, dep


# ------------------------------------------------------------------ step c: marker order
def interval_break(D, order, cm, p):
    """For each interval, recombinants seen among plants vs expected from the map (Poisson p-value)."""
    L0, L1 = read_lik(D['ref'][np.ix_(order, D['use_bc'])], D['alt'][np.ix_(order, D['use_bc'])], p[order])
    M, H, P, V = call_chrom(L0, L1, cm, D['fam'], True); rf = haldane(np.abs(np.diff(cm)))
    seen = np.abs(np.diff(V, axis=0)).sum(1) + np.abs(np.diff(M, axis=0)).sum(1) * 2   # a mother's switch is rarer evidence
    return poisson.sf(seen - 1, rf * (V.shape[1] + 12)), seen

def chain_cm(order, cm0, v3next):
    """Temporary cM for a trial order: v3 spacing inside blocks, 0.3 cM at each join."""
    c = [cm0[order[0]]]
    for a, b in zip(order[:-1], order[1:]):
        c.append(c[-1] + (abs(cm0[b] - cm0[a]) if v3next.get(a) == b or v3next.get(b) == a else 0.3))
    return np.array(c)

def repair_order(D, p):
    """Find blocks that the plants say are elsewhere. Breakpoints are intervals with more recombinants than the
    map explains (P < 0.01, a loose screen: the likelihood decides, not the screen). Every segment between two breakpoints on a chromosome is tried
    reversed in place, and cut out and put at the best place in the genome, either way round. The change
    with the largest likelihood gain is kept if it beats MOVE_LOD, and the search repeats."""
    m = D['m']; good = D['why'] == ''; cm0 = m.cM.values; ids = m.marker.values
    order = {c: [i for i in np.where(m.chrom == c)[0] if good[i]] for c in D['chrlen']}
    nxt = {a: b for o in order.values() for a, b in zip(o[:-1], o[1:])}
    L = read_lik(D['ref'][:, D['use_bc']], D['alt'][:, D['use_bc']], p)
    fit = lambda o: call_chrom(L[0][o], L[1][o], chain_cm(o, cm0, nxt), D['fam'])
    score = {c: fit(o) for c, o in order.items()}; moves = []
    while True:
        best = (MOVE_LOD, None)
        for c, o in order.items():
            pv, seen = interval_break(D, o, chain_cm(o, cm0, nxt), p)
            br = [int(i) + 1 for i in np.where(pv < 0.01)[0]]
            for x in range(len(br)):
                for y in range(x + 1, len(br)):
                    a, b = br[x], br[y]; seg = o[a:b]; rest = o[:a] + o[b:]
                    if len(seg) < 3: continue
                    gain = fit(o[:a] + seg[::-1] + o[b:]) - score[c]
                    if gain > best[0]: best = (gain, {c: o[:a] + seg[::-1] + o[b:]}, seg, 'reversed in place', c)
                    # quick screen of every other location using the block as one super-marker
                    s0, s1 = L[0][seg].sum(0), L[1][seg].sum(0); cand = []
                    for c2, o2 in order.items():
                        t = rest if c2 == c else o2
                        _, _, P, _ = call_chrom(L[0][t], L[1][t], chain_cm(t, cm0, nxt), D['fam'], True); P = np.clip(P, .001, .999)
                        sc = np.logaddexp(np.log(P) + s1, np.log(1 - P) + s0).sum(1)
                        cand += [(sc[i], c2, i) for i in np.argsort(-sc)[:2]]
                    for _, c2, i in sorted(cand, reverse=True)[:2]:
                        t = rest if c2 == c else order[c2]
                        for at in (i, i + 1):
                            for sg, way in ((seg, 'same direction'), (seg[::-1], 'reversed')):
                                new = t[:at] + sg + t[at:]
                                g = fit(new) - score[c] if c2 == c else fit(new) + fit(rest) - score[c] - score[c2]
                                if g > best[0]:
                                    best = (g, {c: new} if c2 == c else {c: rest, c2: new}, seg, f'moved to {c2}, {way}', c)
        if best[1] is None: break
        gain, change, seg, what, c = best
        order.update(change)
        for k in change: score[k] = fit(order[k])
        tgt = [k for k in change if seg[0] in change[k]][0]; o = order[tgt]; i = min(o.index(seg[0]), o.index(seg[-1])); j = i + len(seg) - 1
        moves.append(dict(chrom=c, seg=sorted(seg), what=what, lod=gain, left=ids[o[i-1]] if i else None, right=ids[o[j+1]] if j + 1 < len(o) else None, target=tgt))
    return order, moves

def corrected_map(D, moves):
    """Corrected positions. A block's edges are taken halfway to the next good marker on v3. The cM
    rule is Cuesta Verde's own: straight line between framework markers, now in the corrected order."""
    m = D['m']; pos = m.pos_bp.values.astype(float).copy(); chrom = m.chrom.values.copy(); clen = dict(D['chrlen'])
    good = D['why'] == ''; loc = {k: [c, float(b)] for k, (c, b) in LOCI.items()}; piece = []
    for mv in moves:
        c = mv['chrom']; seg = mv['seg']; g = np.where(good & (m.chrom == c))[0]
        a, b = m.pos_bp[seg[0]], m.pos_bp[seg[-1]]
        lo = (m.pos_bp[g[g < seg[0]][-1]] + a) / 2; hi = (m.pos_bp[g[g > seg[-1]][0]] + b) / 2
        mv['edge'] = (lo, hi)
        inb = lambda ch, x: ch == c and lo < x < hi
        mark = np.where((m.chrom.values == c) & (m.pos_bp.values > lo) & (m.pos_bp.values < hi))[0]
        mv['all'] = mark
        if mv['what'] == 'reversed in place':
            pos[mark] = lo + hi - pos[mark]
            for k in loc:
                if inb(*LOCI[k]): loc[k][1] = lo + hi - loc[k][1]
            piece.append((c, lo, hi, c, lo, hi, -1))
        else:
            size = hi - lo; t = mv['target']; after = pos[m.marker.values == mv['left']][0]; before = pos[m.marker.values == mv['right']][0]
            at = (after + before) / 2                                # middle of the gap it goes into
            x = (chrom == t) & (pos > at); pos[x] += size; clen[t] += size
            rev = -1 if mv['what'].endswith('reversed') else 1
            y = (chrom == c) & (pos > hi); y[mark] = False
            pos[mark] = at + (pos[mark] - lo if rev == 1 else hi - pos[mark]); chrom[mark] = t
            pos[y] -= size; clen[c] -= size; mv['at'] = at
    cm = np.zeros(len(m)); loc_cm = {}
    fr = m.source.values == 'framework'
    for c in clen:
        f = np.where(fr & (chrom == c))[0]; f = f[np.argsort(pos[f])]
        xp, yp = pos[f], m.cM.values[f]
        line = lambda x: np.interp(x, xp, yp)
        touched = any(c in (mv['chrom'], mv['target']) for mv in moves)
        k = np.where(chrom == c)[0]; inside = (pos[k] >= xp[0]) & (pos[k] <= xp[-1])
        cm[k] = np.where(inside & touched, line(pos[k]), m.cM.values[k])      # other chromosomes and the ends: cM as supplied
        for q in loc:
            if loc[q][0] == c: loc_cm[q] = float(line(np.array([loc[q][1]]))[0])
    D.update(c_chrom=chrom, c_pos=pos, c_cm=cm, c_len=clen, loc={k: (loc[k][0], loc[k][1], loc_cm[k]) for k in loc})


# ------------------------------------------------------------------ calling
def call_all(D, p, ref=None, alt=None):
    """Final calls, corrected order. Loci go in as markers with no reads."""
    ref = D['ref'][:, D['use_bc']] if ref is None else ref; alt = D['alt'][:, D['use_bc']] if alt is None else alt
    out = {}
    for c in D['c_len']:
        i = np.where((D['c_chrom'] == c) & (D['why'] == ''))[0]; i = i[np.argsort(D['c_pos'][i])]
        loc = [k for k in D['loc'] if D['loc'][k][0] == c]
        pos = np.r_[D['c_pos'][i], [D['loc'][k][1] for k in loc]]; cm = np.r_[D['c_cm'][i], [D['loc'][k][2] for k in loc]]
        idx = np.r_[i, -1 - np.arange(len(loc))]; o = np.argsort(pos, kind='stable'); pos, cm, idx = pos[o], cm[o], idx[o].astype(int)
        z = np.zeros((len(loc), ref.shape[1]))
        l0, l1 = read_lik(ref[i], alt[i], p[i]); l0, l1 = np.vstack([l0, z])[o], np.vstack([l1, z])[o]
        M, H, P, V = call_chrom(l0, l1, cm, D['fam'], True)
        out[c] = dict(idx=idx, pos=pos, cm=cm, M=M, H=H, P=P, V=V, mk=idx >= 0, loci={k: int(np.where(idx == -1 - n)[0][0]) for n, k in enumerate(loc)})
    return out

def learn_p(D, donor):
    """Donor-read rate per marker from F1 reads plus reads of plants called donor there, shrunk to 0.4."""
    a = D['alt'][:, D['use_bc']]; n = a + D['ref'][:, D['use_bc']]
    return np.clip(((donor * a).sum(1) + D['f_alt'] + 4) / ((donor * n).sum(1) + D['f_dep'] + 10), .1, .85)

def donor_matrix(D, calls):
    """P(donor) for every marker, including dropped ones (taken from the good markers around them)."""
    G = np.zeros((len(D['m']), len(D['use_bc'])))
    for c, r in calls.items():
        k = np.where(D['c_chrom'] == c)[0]; mk = np.where(r['mk'])[0]
        j = np.clip(np.searchsorted(r['pos'][mk], D['c_pos'][k]), 0, len(mk) - 1); i = np.clip(j - 1, 0, None)
        near = np.minimum(r['P'][mk[i]], r['P'][mk[j]]); near[np.isin(k, r['idx'][mk])] = 0; G[k] = near
        G[r['idx'][mk]] = r['P'][mk]
    return G

def recurrent(D, calls):
    """Recurrent genome %: bp, heterozygous counts half, from P(donor). Interval between two markers: mean of the two."""
    het = 0
    for c, r in calls.items():
        e = np.r_[0, (r['pos'][1:] + r['pos'][:-1]) / 2, D['c_len'][c]]; het = het + np.diff(e) @ r['P']
    return 100 - 50 * het / sum(D['c_len'].values())

def edges(r, h, i, mo=None):
    """The interval a change of state between positions i and i+1 falls in: from the last marker before it to
    the first marker after it at which the state has P >= CALL. With mo (the mother's path) the walk stops
    at the first marker where the mother had no donor: the plant is certainly CV-118 from there on, so a donor piece ends there."""
    n = len(r['pos']); mk, V, H = r['mk'], r['V'][:, h], r['H'][:, h]; s = V[i]
    sure = lambda k, st: mk[k] and (H[k] if st else 1 - H[k]) >= CALL
    stop = lambda k: mo is not None and mk[k] and mo[k] == 0
    a, b = i, i + 1
    while a > 0 and V[a-1] == s and not sure(a, s) and not stop(a): a -= 1
    while b < n - 1 and V[b+1] == 1 - s and not sure(b, 1 - s) and not stop(b): b += 1
    while a > 0 and not mk[a]: a -= 1
    while b < n - 1 and not mk[b]: b += 1
    return a, b

def to_v3(D, c, x0, x1):
    """A stretch of the corrected map written as v3 coordinates. One stretch can be several pieces on v3."""
    parts = [(c, x0, x1)]
    for mv in reversed(D['moves']):
        lo, hi = mv['edge']; size = hi - lo; out = []
        for q, a, b in parts:
            if mv['what'] == 'reversed in place':
                if q != mv['chrom'] or b <= lo or a >= hi: out.append((q, a, b)); continue
                if a < lo: out.append((q, a, lo))
                u, w = max(a, lo), min(b, hi); out.append((q, lo + hi - w, lo + hi - u))
                if b > hi: out.append((q, hi, b))
            elif q == mv['target']:
                at = mv['at']
                if b <= at: out.append((q, a, b)); continue
                if a < at: out.append((q, a, at))
                u, w = max(a, at), min(b, at + size)
                if w > u: out.append((mv['chrom'], lo + u - at, lo + w - at) if mv['what'].endswith('same direction') else (mv['chrom'], hi - (w - at), hi - (u - at)))
                if b > at + size: out.append((q, max(a, at + size) - size, b - size))
            elif q == mv['chrom']:
                if b <= lo: out.append((q, a, b))
                elif a >= lo: out.append((q, a + size, b + size))
                else: out += [(q, a, lo), (q, hi, b + size)]
            else: out.append((q, a, b))
        parts = out
    parts = sorted(parts, key=lambda t: (t[0] != c, t[0], t[1])); join = []
    for q, a, b in parts:                               # stretches that touch on v3 are written as one
        if join and join[-1][0] == q and abs(a - join[-1][2]) < 2: join[-1][2] = b
        else: join.append([q, a, b])
    return '; '.join(f'{q}:{max(1, round(a)):,}-{round(b):,}' for q, a, b in join)

def tables(D, calls):
    """Donor segments and BC2 crossovers for every called plant."""
    m = D['m']; name = m.marker.values; v3 = m.pos_bp.values; seg, xo = [], []
    for c, r in calls.items():
        mk = np.where(r['mk'])[0]; n = len(r['pos']); mark = lambda k: r['idx'][k]
        for h, pl in enumerate(D['plants']):
            mo = r['M'][:, 'ABCDEF'.index(D['fam'][h])]; V = r['V'][:, h]; don = V * mo
            for i in np.where(np.diff(V) != 0)[0]:
                a, b = edges(r, h, i); note = ''
                if mo[i] == 0 or mo[i+1] == 0 or (mo[a:b+1] == 0).any():      # cannot be placed inside the stretch where the mother had no donor
                    L = [k for k in mk if k <= i and mo[k]]; R = [k for k in mk if k > i and mo[k]]
                    if mo[i] == 0 or mo[i+1] == 0: a, b = max(L, default=mk[0]), min(R, default=mk[-1])
                    note = 'Runs across a stretch where the mother had no donor, so it cannot be placed more closely'
                conf = min(max(r['H'][a, h], 1 - r['H'][a, h]), max(r['H'][b, h], 1 - r['H'][b, h])); A, B = mark(a), mark(b)
                if conf < CALL: note = (note + '. ' if note else '') + 'Weak: few reads on one side'
                xo.append([pl, 'BC1-' + D['fam'][h], c, name[A], int(v3[A]), name[B], int(v3[B]), r['cm'][a], r['cm'][b], r['cm'][b] - r['cm'][a],
                           'CV-118 to donor' if V[i+1] else 'donor to CV-118', conf, note])
            d = np.diff(np.r_[0, don, 0])
            for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1):
                k = [x for x in mk if a <= x <= b]
                if not k: continue
                def end(i, out, inn):
                    if i < 0 or i >= n - 1: return 'chromosome end', None
                    if V[i] != V[i+1] and mo[i] and mo[i+1]: e = edges(r, h, i, mo); return 'BC2 crossover', e[out]
                    return 'BC1 break', (max(x for x in mk if x <= i) if out == 0 else min(x for x in mk if x > i))
                le, lo = end(a - 1, 0, 1); re_, ro = end(b, 1, 0)
                p0 = 0.0 if lo is None else (r['pos'][a-1] + r['pos'][a]) / 2; p1 = float(D['c_len'][c]) if ro is None else (r['pos'][b] + r['pos'][b+1]) / 2
                q = float(r['P'][k, h].mean())
                seg.append([pl, 'BC1-' + D['fam'][h], c, to_v3(D, c, p0, p1), (p1 - p0) / 1e6,
                            '' if lo is None else name[mark(lo)], name[mark(k[0])], r['cm'][k[0]], le,
                            name[mark(k[-1])], '' if ro is None else name[mark(ro)], r['cm'][k[-1]], re_, len(k), q,
                            ', '.join(x for x in [t for t, u in (('Sol9', 'Sol9'), ('Pale shoulder', 'Pale'), ('qSol2 peak', 'qSol2_peak')) if u in r['loci'] and a <= r['loci'][u] <= b])])
    seg = pd.DataFrame(seg, columns=['Plant', 'BC1 mother', 'Chrom', 'Donor piece, v3 bp', 'Length Mb', 'Last CV-118 marker before', 'First donor marker', 'cM at first', 'Left end is',
                                     'Last donor marker', 'First CV-118 marker after', 'cM at last', 'Right end is', 'Markers', 'Mean P(donor)', 'Contains'])
    xo = pd.DataFrame(xo, columns=['Plant', 'BC1 mother', 'Chrom', 'Marker before', 'v3 bp before', 'Marker after', 'v3 bp after', 'cM before', 'cM after', 'Width cM', 'Change', 'P (weaker side)', 'Note'])
    return seg, xo

def word(p): return 'Donor' if p >= CALL else ('CV-118' if p <= 1 - CALL else 'not called')


# ------------------------------------------------------------------ accuracy
def accuracy(D, calls, p):
    """(1) KASP: other tissue, other lab, other chemistry. (2) simulation: plants of known make-up, same markers, same depths."""
    m, res = D['m'], []; K = D['kasp']; G = donor_matrix(D, calls)
    lab = {pl: j for pl, j in zip(D['plants'], D['use_bc'])}; rows = []
    # the GBS reads of the KASP marker itself are left out, so the call rests on the markers around it
    p2 = p.copy(); hold = np.where(m.marker.isin(K.columns))[0]
    r, a = D['ref'][:, D['use_bc']].copy(), D['alt'][:, D['use_bc']].copy(); r[hold] = 0; a[hold] = 0
    Gh = donor_matrix(D, call_all(D, p2, r, a))
    for c in K:
        i = int(np.where(m.marker == c)[0][0])
        for h, pl in enumerate(D['plants']):
            t = K.at[pl, c]
            if np.isnan(t): continue
            g = D['gt'][i, D['use_bc'][h]]
            rows.append(dict(plant=pl, marker=c, kasp=int(t), P=Gh[i, h], Pall=G[i, h], raw=-1 if g == './.' else (0 if g == '0/0' else (1 if g == '0/1' else 2)), lib=D['libs'][D['use_bc'][h]]))
    kt = pd.DataFrame(rows); kt['call'] = np.where(kt.P >= CALL, 1, np.where(kt.P <= 1 - CALL, 0, -1))
    # simulation
    rng = np.random.default_rng(SEED); dep = (D['ref'] + D['alt'])[:, D['use_bc']]; nb = dep.shape[1]; sim = []; bp = []; rgerr = []
    for rep in range(N_SIM):
        T = np.zeros((len(m), nb)); truth = {}
        for c, q in calls.items():
            rf = haldane(np.diff(q['cm'])); n = len(q['cm'])
            def gam(k, rf): return (np.cumsum(np.vstack([rng.integers(0, 2, (1, k)), rng.random((n - 1, k)) < rf[:, None]]), 0) % 2).astype(int)
            mo = gam(6, rf)
            g = gam(nb, rf)
            if 'Sol9' in q['loci']:          # everything was selected on Sol9
                s = q['loci']['Sol9']; mo[:, mo[s] == 0] ^= 1; g[:, g[s] == 0] ^= 1
            t = g * mo[:, ['ABCDEF'.index(f) for f in D['fam']]]; truth[c] = (t, g, mo)
            k = q['idx'][q['mk']]; T[k] = t[q['mk']]
        pr = np.where(T == 1, p[:, None], ERR); a = rng.binomial(dep, pr); r = dep - a
        cs = call_all(D, p, r, a)
        tr = {c: dict(calls[c], P=truth[c][0].astype(float)) for c in calls}
        rgerr += list(recurrent(D, cs) - recurrent(D, tr))
        for c, q in cs.items():
            for nm, k in q['loci'].items(): sim += [(nm, int(truth[c][0][k, h]), q['P'][k, h]) for h in range(nb)]
            k = q['mk']; sim += [('all markers', x, y) for x, y in zip(truth[c][0][k].ravel(), q['P'][k].ravel())]
            t, g, mo = truth[c]
            for h in range(nb):
                f = 'ABCDEF'.index(D['fam'][h]); inf = (mo[:, f] == 1); inf2 = inf[:-1] & inf[1:]
                cand = [edges(q, h, i) for i in np.where((np.diff(q['V'][:, h]) != 0) & (q['M'][1:, f] * q['M'][:-1, f] == 1))[0]]; tx = np.where((np.diff(g[:, h]) != 0) & inf2)[0]
                bp.append((len(tx), sum(any(x <= i < y for x, y in cand) for i in tx), len(cand), sum(any(x <= i < y for i in tx) for x, y in cand)))
    sim = pd.DataFrame(sim, columns=['what', 'truth', 'P'])
    return kt, sim, np.array(bp).sum(0), np.array(rgerr)



# ------------------------------------------------------------------ plants, picks, BC3
def plant_table(D, calls, seg, xo):
    log, K = D['log'], D['kasp']; rg = dict(zip(D['plants'], recurrent(D, calls))); lib = {D['plant'][j]: j for j in D['bc']}
    h = {q: n for n, q in enumerate(D['plants'])}; w9, w2 = calls['chr09'], calls['chr02']; rows = []
    base = lambda x: {0: 'CV-118', 1: 'Donor', 2: 'Donor, both copies'}.get(x, 'no call')
    ns, nx = seg.Plant.value_counts(), xo.Plant.value_counts()
    for q in log.index:
        j = lib[q]; l = log.loc[q]; tp, fs = l.test_pollinations, l.fruit_set
        note = '' if pd.isna(l.notes) else str(l.notes)
        if 'dead' in note: cross = 'No: ' + note
        elif tp == 0: cross = 'No: no fruit yet, no pollinations (' + note + ')'
        elif fs / tp < 0.3: cross = f'No: {fs} fruit from {tp} pollinations ({note})'
        else: cross = 'Yes'
        r = {'Plant': q, 'BC1 mother': 'BC1-' + q[3], 'Bench': l.bench, 'Library': D['libs'][j], 'Reads per marker': round(D['depth'][j], 2)}
        if q in h:
            i = h[q]; P9 = lambda k: w9['P'][w9['loci'][k], i]; P2 = lambda k: w2['P'][w2['loci'][k], i]
            x, y = w2['loci']['qSol2_L'], w2['loci']['qSol2_R']; don = (w2['V'][x:y+1, i] * w2['M'][x:y+1, 'ABCDEF'.index(q[3])])
            c = [word(P2(k)) for k in ('qSol2_L', 'qSol2_peak', 'qSol2_R')]
            if c == ['Donor'] * 3 and don.all(): qs = 'Donor, whole interval'
            elif c == ['CV-118'] * 3 and not don.any(): qs = 'CV-118'
            elif c[1] == 'Donor': qs = 'Donor, part: peak in'
            elif c[1] == 'CV-118' and 'Donor' in c: qs = 'Donor, part: peak out'
            elif c[1] == 'CV-118' and don.any() == False: qs = 'CV-118'
            else: qs = 'not called'
            s9 = seg[(seg.Plant == q) & seg.Contains.str.contains('Sol9')]
            r.update({'Sol9': word(P9('Sol9')), 'Pale shoulder': word(P9('Pale')), 'qSol2': qs, 'Recurrent genome %': round(rg[q], 1), '88% or better': 'Yes' if rg[q] >= 88 else 'No',
                      'Can be crossed (plant log)': cross, 'Donor pieces': int(ns.get(q, 0)), 'BC2 crossovers': int(nx.get(q, 0)),
                      'Donor piece around Sol9, v3 bp': s9.iloc[0, 3] if len(s9) else '', 'Length of that piece, Mb': round(s9.iloc[0, 4], 2) if len(s9) else None,
                      'P(donor) Sol9': P9('Sol9'), 'P(donor) pale shoulder': P9('Pale'), 'P(donor) qSol2 left end': P2('qSol2_L'), 'P(donor) qSol2 peak': P2('qSol2_peak'), 'P(donor) qSol2 right end': P2('qSol2_R')})
        else:
            r.update({k: 'NOT CALLED' for k in ('Sol9', 'Pale shoulder', 'qSol2')}); r.update({'88% or better': '', 'Can be crossed (plant log)': cross})
        r.update({'KASP Jan: Sol9 (TM09_54066326)': base(K.at[q, 'TM09_54066326']), 'KASP Jan: TM02_48349424': base(K.at[q, 'TM02_48349424']), 'KASP Jan: TM02_48689673': base(K.at[q, 'TM02_48689673']), 'Plant log note': note})
        rows.append(r)
    return pd.DataFrame(rows)

def choose(T, n=6, per_mother=2, need_q=3):
    """Edward's rules in his order. Sol9 donor, pale shoulder gone, can be crossed: no exceptions. Then as many
    plants as allowed, at least three with the whole qSol2 interval, no more than two per mother. Among the sets that
    satisfy all that, the one with the highest mean recurrent genome. Rule 5 (88%) is last, so it is the one that gives."""
    from itertools import combinations
    ok = T[(T['Sol9'] == 'Donor') & (T['Pale shoulder'] == 'CV-118') & (T['Can be crossed (plant log)'] == 'Yes')]
    v = [(q, m, w == 'Donor, whole interval', g) for q, m, w, g in zip(ok.Plant, ok['BC1 mother'], ok.qSol2, ok['Recurrent genome %'])]
    for size in range(n, 0, -1):
        # within a mother only the best few of each qSol2 class can ever be in the best set
        keep = [x for x in v if sum(1 for y in v if y[1] == x[1] and y[2] == x[2] and y[3] > x[3]) < per_mother]
        good = [c for c in combinations(keep, size) if all(sum(y[1] == x[1] for y in c) <= per_mother for x in c) and sum(x[2] for x in c) >= min(need_q, size)]
        if good: return [x[0] for x in sorted(max(good, key=lambda c: sum(x[3] for x in c)), key=lambda x: (-x[2], -x[3]))]
    return []

def decisions(T, picks):
    out = []; full = {m: sum(T.loc[T.Plant.isin(picks), 'BC1 mother'] == m) for m in T['BC1 mother'].unique()}
    for _, r in T.iterrows():
        if r.Plant in picks: out.append(f'PICK {picks.index(r.Plant) + 1}'); continue
        w = []
        if r.Sol9 == 'NOT CALLED': w.append('too few reads to call')
        if r['Pale shoulder'] == 'Donor': w.append('carries pale shoulder')
        if r['Pale shoulder'] == 'not called': w.append('pale shoulder not called')
        if r['Can be crossed (plant log)'] != 'Yes': w.append('cannot be crossed')
        if r['Pale shoulder'] == 'CV-118' and full[r['BC1 mother']] >= 2: w.append(f'two plants already picked from {r["BC1 mother"]}')
        if r['88% or better'] == 'No': w.append('below 88%')
        out.append('No: ' + '; '.join(w))
    return out

def seedlings(q, conf=.95): return int(np.ceil(np.log(1 - conf) / np.log(1 - q)))

def bc3(D, T, calls, rows):
    """Seedlings needed for a 95% chance of at least one that keeps Sol9, keeps qSol2 if the mother has it, and is clear of pale shoulder."""
    r = calls['chr09']; a, b = r['loci']['Sol9'], r['loci']['Pale']; inf = r['M'][a] * r['M'][b]
    sel = np.array([inf['ABCDEF'.index(f)] == 1 for f in D['fam']]); k, n = int((r['V'][a] != r['V'][b])[sel].sum()), int(sel.sum())
    rf = (F2_BREAKS + k) / (F2_GAMETES + n); ci = beta.ppf([.025, .975], [F2_BREAKS + k, F2_BREAKS + k + 1], [F2_GAMETES + n - F2_BREAKS - k + 1, F2_GAMETES + n - F2_BREAKS - k])
    v3 = float(haldane(abs(np.subtract(*[np.interp(LOCI[q][1], D['m'].pos_bp[D['m'].chrom == 'chr09'], D['m'].cM[D['m'].chrom == 'chr09']) for q in ('Sol9', 'Pale')]))))
    out = []
    for q, role in rows:
        t = T.set_index('Plant').loc[q]; s = 0.5 if t.qSol2.startswith('Donor') else 1.0; ps = t['Pale shoulder'] == 'Donor'
        f = lambda x: 0.5 * s * (x if ps else 1)
        out.append({'Plant': q, 'Role': role, 'Recurrent genome %': t['Recurrent genome %'], 'qSol2': t.qSol2, 'Pale shoulder': t['Pale shoulder'], 'Keeps Sol9': .5, 'Keeps qSol2': s if s < 1 else 'not carried',
                    'Loses pale shoulder': round(rf, 4) if ps else 'already gone', 'Chance per seedling': f(rf), 'Seedlings for 95%': seedlings(f(rf)),
                    'Range from the uncertainty in the break rate': f'{seedlings(f(ci[1]))} to {seedlings(f(ci[0]))}' if ps else '',
                    'What the v3 map distance would have said': seedlings(f(v3)) if ps else ''})
    return pd.DataFrame(out), dict(k=k, n=n, rf=rf, ci=ci, v3=v3)


# ------------------------------------------------------------------ workbook
def write_book(path, sheets):
    wb = Workbook(); wb.remove(wb.active); H, B = PatternFill('solid', fgColor='1F3864'), Font(name='Calibri', size=11)
    fill = {'PICK': 'C6E0B4', 'NOT CALLED': 'D9D9D9', 'not called': 'D9D9D9'}
    for name, intro, df, opt in sheets:
        ws = wb.create_sheet(name); r = 1
        for k, t in enumerate(intro):
            c = ws.cell(r, 1, t); c.font = Font(name='Calibri', size=14 if k == 0 else 11, bold=k == 0); r += 1
        if df is None: ws.column_dimensions['A'].width = 130; [setattr(ws.cell(i, 1), 'alignment', Alignment(wrap_text=True, vertical='top')) for i in range(1, r)]; continue
        for k, (title, d) in enumerate(df if isinstance(df, list) else [(None, df)]):
            r += 1 if r > 1 else 0
            if title: ws.cell(r, 1, title).font = Font(name='Calibri', size=11, bold=True); r += 1
            top = r
            for j, c in enumerate(d.columns, 1):
                x = ws.cell(r, j, c); x.fill = H; x.font = Font(name='Calibri', size=11, bold=True, color='FFFFFF'); x.alignment = Alignment(wrap_text=True, vertical='top', horizontal='left', indent=1)
            for row in d.itertuples(index=False):
                r += 1
                for j, v in enumerate(row, 1):
                    if isinstance(v, (float, np.floating)): v = None if np.isnan(v) else (int(v) if d.columns[j-1] in ('Donor pieces', 'BC2 crossovers', 'Seedlings for 95%') else float(v))
                    elif isinstance(v, np.integer): v = int(v)
                    c = ws.cell(r, j, v); col = d.columns[j-1]; c.alignment = Alignment(vertical='top', wrap_text=col in opt.get('wrap', []), horizontal='left', indent=1) if isinstance(v, str) else Alignment(vertical='top')
                    if isinstance(v, float): c.number_format = '0.000' if col.startswith('P (') or 'P(donor)' in col else ('0.0000' if 'Chance' in col or 'Loses' in col else ('0.0' if '%' in col or ('cM' in col and 'side' in col) else '0.00'))
                    elif isinstance(v, int) and 'bp' in col: c.number_format = '#,##0'
                    if isinstance(v, str):
                        for key, hexa in fill.items():
                            if v.startswith(key): c.fill = PatternFill('solid', fgColor=hexa)
            if k == 0 and not isinstance(df, list): ws.freeze_panes = ws.cell(top + 1, opt.get('freeze', 2)); ws.auto_filter.ref = f'A{top}:{get_column_letter(len(d.columns))}{r}'
            for j, c in enumerate(d.columns, 1):
                w = opt.get('width', {}).get(c) or min(44, max([len(str(c)) * .62 + 2, 9] + [len(str(x)) + 2 for x in d.iloc[:400, j-1]])); L = get_column_letter(j)
                ws.column_dimensions[L].width = max(ws.column_dimensions[L].width if ws.column_dimensions[L].customWidth else 0, w)
            r += 1
        ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)

def marker_table(D):
    """Every marker dropped or moved, with the reason."""
    m = D['m']; rows = []
    for i in range(len(m)):
        mv = next((x for x in D['moves'] if i in set(x['all'])), None); why = D['why'][i]
        if not why and mv is None: continue
        act = ' and '.join(x for x in ('dropped' if why else '', ('turned round' if mv['what'].startswith('rev') else 'moved') if mv else '') if x)

… (the rest is in the original file)
```
