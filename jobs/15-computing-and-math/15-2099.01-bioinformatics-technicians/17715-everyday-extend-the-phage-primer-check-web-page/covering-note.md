Zachary,

The extended page, version 1.5, and the CSV for Kettle Ridge's April contigs are ready to forward. The page covers all seven of Judith's points.

**April results (2 mismatches, 3 bases at the 3' end)**
- 26 contigs against 9 pairs gave 46 products. Of these, 44 are within the size windows.
- The two outside their windows are STR-VR2 on KR-2604-021_c01 (803 bp) and a second C2-A product on KR-2604-025_c01 (728 bp).
- The CSV has 236 rows: the 46 products, plus 190 rows for combinations with no product.

**Points Judith may ask about**
- **Pair 936-A:** it finds only 4 of the 8 contigs where 936-D finds a product. It misses KR-2604-009_c01, 011_c01, 015_c01 and 020_c01.
- **Pair P335-A:** it misses 2 of the 4 contigs that P335-D finds (018_c01 and 030_c01).
- **Pair PAC-A:** it misses 031_c01.
- **Why these are missed:** in all seven, the primer sites are there but have a mismatch in the last three bases or more than two mismatches. These results come from sequence only, not from the bench.
- **KR-2604-014_c02** (6,513 bp, circular) gives no product with any pair.

**Checks**
- The three control fragments give the sizes and positions in Walter's notes.
- The single-pair entry gave the same results as version 1.4 in 224 side-by-side checks.
- The CSV matches a separate calculation I wrote to check it.
- I tested in Chrome only, so please open the page once in Edge before it goes to the portal.

**What to know before you forward it**
- **Single-pair entry:** it still takes only A, C, G and T and needs an exact match, as Judith asked. It can therefore show no product where the contig file check finds one; Help explains this. The only change is that pasting several sequences now gives a message pointing to the new section.
- **Size limit:** I took "your size limit" as the page's 2,000 bp. Products outside a pair's own window are still listed and marked N.
- **Not reported:** products made by one primer acting at both ends, and products where the two primer sites overlap.
- **Mismatch settings:** Kettle Ridge's layout has no column for them, so their lab should note any change from 2 and 3.
- **Other customers:** the export uses Kettle Ridge's PCR-07 layout and file name. Their company name does not appear on the page.
- **Change log:** the entry is dated 12 May 2026 with Svetlana's initials (SR). Please correct it if the release date differs.

Files are in output/:
- primer_check_v1.5.html
- PCR07_KR_contigs_2026-04.csv
