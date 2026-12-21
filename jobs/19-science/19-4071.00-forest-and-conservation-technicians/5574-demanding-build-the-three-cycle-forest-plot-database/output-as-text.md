# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cfi\_change\_log.xlsx

[Open the file](output/cfi_change_log.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| CFI change log, 2006, 2016 and 2026 |   |   |   |
|---|---|---|---|
| One line per value changed. The same entries are in table change\_log of prwp\_cfi.sqlite under the same numbers. Received records are unchanged in table source\_record. |   |   |   |
| Sheet | Topic | Entries | What it covers |
| Corrections | DBH keying error | 10 | Ten DBHs with a wrong or transposed digit |
| Corrections | Leaf-off dead calls | 24 | Ash and tamarack called dead in April 2016 before leaf-out |
| Corrections | Plot 22 azimuths | 52 | Reversed 180 degrees in 2016 and carried into 2026 |
| Corrections | Plot 9 units | 43 | Inches entered in the centimeter column |
| Corrections | Species | 13 | Species call that disagrees with the other two |
| Inferred | Leaf-off dead calls | 3 | Ash and tamarack called dead in April 2016 before leaf-out |
| Inferred | Lost tags, 2026 | 24 | 12 live trees that lost a tag: NF record and new-tag record joined |
| Inferred | Not-found trees | 6 | NF records without a new tag |
| Inferred | Plot 17 clearcut | 33 | 33 trees live in 2016, cut in 2021 |
| Inferred | Plot 36 flooded | 40 | 39 trees and the plot status |
| Inferred | Re-tagged plots, 2016 | 125 | Plots 7, 22, 33 and 40: 110 trees matched by position, 15 gone |
| Inferred | Stumps on plot 5 | 7 | Beaver, not harvest |
| Inferred | Stumps on thinned plots | 17 | Plots 38 and 41, sale 17-01 |
| Inferred | Tree missed in 2016 | 9 | Live in 2006, no 2016 row |
| Aspen split | Aspen split | 344 | 2006 code ASP given its species from the later record |
| Unresolved | Aspen species | 30 | Aspen calls that disagree (10), or no species on any record (20) |
| Unresolved | DBH off breast height | 7 | Taped above or below 4.5 ft |
| Unresolved | Leaf-off dead calls | 22 | Ash and tamarack called dead in April 2016 before leaf-out: 17 ash and 5 tamarack that 2026 did not settle |
| Unresolved | Not-found trees | 3 | NF records without a new tag |
| Unresolved | Plot 23 not reached | 1 | No access in 2026 |
| Unresolved | Plot 29 reserve trees | 1 | Two reserves outside the tally |
| Unresolved | Plot 31 center lost | 1 | 2006 trees cannot be followed |
| Unresolved | Tree missed in 2016 | 3 | Live in 2006, no 2016 row |
| Rules | all | 15 | One line per rule; see the sheet |

**Sheet: Corrections**

| Corrections: a received value was wrong and has been replaced |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Topic | Plot | Tree ID | Measurement | Source file | Sheet | Row | Record | Field | Original value | Value now in database | Reason | Confidence |
| 1 | DBH keying error | 6 | 6023 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 234 | Plot 6 Tree 23 | DBH\_cm | 36.1 | 10.28 in (26.1 cm) | 2006 7.7 in, 2016 as received 14.2 in, 2026 13.6 in. Tens digit one too high. Corrected value used for basal area, not for growth. | Medium |
| 2 | DBH keying error | 24 | 24008 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 889 | Plot 24 Tree 8 | DBH\_cm | 38.3 | 11.14 in (28.3 cm) | 2006 10.1 in, 2016 as received 15.1 in, 2026 11.7 in. Tens digit one too high. Corrected value used for basal area, not for growth. | High |
| 3 | DBH keying error | 26 | 26003 | 2026 | CFI2026\_TREE.csv |   | 524 | REC 20523, PLOT 26 VISIT P TAG 3 | DBH | 12.4 | 14.2 in | 2016 was 13.5 in. Check cruise (REC 20994) read 14.2; crew value 12.4 has the digits transposed. Check value used, including for growth. | High |
| 4 | DBH keying error | 30 | 30010 | 2026 | CFI2026\_TREE.csv |   | 561 | REC 20560, PLOT 30 VISIT P TAG 10 | DBH | 22.1 | 12.1 in | 2016 was 10.9 in; a gain of 11.2 in is not possible in 11 seasons. Ten inches too high. Corrected value used for basal area and tally weight, not for growth. | High |
| 5 | DBH keying error | 30 | 30015 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1138 | Plot 30 Tree 15 | DBH\_cm | 32.8 | 8.98 in (22.8 cm) | 2006 8.0 in, 2016 as received 12.9 in, 2026 10.4 in. Tens digit one too high. Corrected value used for basal area, not for growth. | High |
| 6 | DBH keying error | 41 | 41032 | 2026 | CFI2026\_TREE.csv |   | 64 | REC 20063, PLOT 41 VISIT P TAG 32 | DBH | 20.5 | 10.5 in | 2016 was 9.7 in; a gain of 10.8 in is not possible in 10 seasons. Ten inches too high. Corrected value used for basal area and tally weight, not for growth. | High |
| 7 | DBH keying error | 43 | 43008 | 2026 | CFI2026\_TREE.csv |   | 608 | REC 20607, PLOT 43 VISIT P TAG 8 | DBH | 22.4 | 12.4 in | 2016 was 11.7 in; a gain of 10.7 in is not possible in 11 seasons. Ten inches too high. Corrected value used for basal area and tally weight, not for growth. | High |
| 8 | DBH keying error | 45 | 45022 | 2026 | CFI2026\_TREE.csv |   | 881 | REC 20880, PLOT 45 VISIT P TAG 22 | DBH | 18.7 | 8.7 in | 2016 was 8.2 in; a gain of 10.5 in is not possible in 10 seasons. Ten inches too high. Corrected value used for basal area and tally weight, not for growth. | High |
| 9 | DBH keying error | 51 | 51025 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1908 | Plot 51 Tree 25 | DBH\_cm | 30.3 | 7.99 in (20.3 cm) | 2006 7.9 in, 2016 as received 11.9 in, 2026 7.8 in. Tens digit one too high. Corrected value used for basal area, not for growth. | High |
| 10 | DBH keying error | 52 | 52020 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1945 | Plot 52 Tree 20 | DBH\_cm | 72.2 | 10.71 in (27.2 cm) | 2006 8.8 in, 2016 as received 28.4 in, 2026 12.1 in. Digits transposed (72.2 for 27.2). Corrected value used for basal area, not for growth. | High |
| 11 | Leaf-off dead calls | 4 | 4002 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 131 | Plot 4 Tree 2 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (7.6 in, REC 20856) after a bud and cambium check. | High |
| 12 | Leaf-off dead calls | 4 | 4012 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 141 | Plot 4 Tree 12 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (11.7 in, REC 20860) after a bud and cambium check. | High |
| 13 | Leaf-off dead calls | 4 | 4017 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 145 | Plot 4 Tree 17 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (13.1 in, REC 20862) after a bud and cambium check. | High |
| 14 | Leaf-off dead calls | 4 | 4019 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 147 | Plot 4 Tree 19 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (17.6 in, REC 20863) after a bud and cambium check. | High |
| 15 | Leaf-off dead calls | 4 | 4021 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 149 | Plot 4 Tree 21 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (10.5 in, REC 20864) after a bud and cambium check. | High |
| 16 | Leaf-off dead calls | 4 | 4031 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 159 | Plot 4 Tree 31 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (9.2 in, REC 20867) after a bud and cambium check. | High |
| 17 | Leaf-off dead calls | 4 | 4036 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 164 | Plot 4 Tree 36 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (11.4 in, REC 20869) after a bud and cambium check. | High |
| 18 | Leaf-off dead calls | 4 | 4037 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 165 | Plot 4 Tree 37 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (9.6 in, REC 20870) after a bud and cambium check. | High |
| 19 | Leaf-off dead calls | 14 | 14001 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 521 | Plot 14 Tree 1 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (6.3 in, REC 20820) after a bud and cambium check. | High |
| 20 | Leaf-off dead calls | 14 | 14008 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 528 | Plot 14 Tree 8 | Status | 2 (dead), no live crown | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (12.6 in, REC 20823) after a bud and cambium check. | High |
| 21 | Leaf-off dead calls | 14 | 14015 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 535 | Plot 14 Tree 15 | Status | 2 (dead), no live crown | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (12.2 in, REC 20827) after a bud and cambium check. | High |
| 22 | Leaf-off dead calls | 14 | 14016 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 536 | Plot 14 Tree 16 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (8.7 in, REC 20828) after a bud and cambium check. | High |
| 23 | Leaf-off dead calls | 14 | 14021 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 541 | Plot 14 Tree 21 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (10.6 in, REC 20830) after a bud and cambium check. | High |
| 24 | Leaf-off dead calls | 14 | 14023 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 543 | Plot 14 Tree 23 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-18, before leaf-out. Found alive under the same tag in 2026 (11.4 in, REC 20832) after a bud and cambium check. | High |
| 25 | Leaf-off dead calls | 20 | 20003 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 722 | Plot 20 Tree 3 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-20, before needles were out. Found alive under the same tag in 2026 (9.6 in, REC 20908). | High |
| 26 | Leaf-off dead calls | 20 | 20005 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 724 | Plot 20 Tree 5 | Status | 2 (dead), no live crown | LV | Called dead by eye on 2016-04-20, before needles were out. Found alive under the same tag in 2026 (12.2 in, REC 20910). | High |
| 27 | Leaf-off dead calls | 20 | 20006 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 725 | Plot 20 Tree 6 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-20, before needles were out. Found alive under the same tag in 2026 (10.4 in, REC 20911). | High |
| 28 | Leaf-off dead calls | 27 | 27007 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1010 | Plot 27 Tree 7 | Status | 2 (dead), no live crown | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (11.8 in, REC 20842) after a bud and cambium check. | High |
| 29 | Leaf-off dead calls | 27 | 27009 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1012 | Plot 27 Tree 9 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (13.5 in, REC 20843) after a bud and cambium check. | High |
| 30 | Leaf-off dead calls | 27 | 27019 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1022 | Plot 27 Tree 19 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (7.4 in, REC 20847) after a bud and cambium check. | High |
| 31 | Leaf-off dead calls | 27 | 27020 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1023 | Plot 27 Tree 20 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (10.2 in, REC 20848) after a bud and cambium check. | High |
| 32 | Leaf-off dead calls | 27 | 27031 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1034 | Plot 27 Tree 31 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (11.1 in, REC 20853) after a bud and cambium check. | High |
| 33 | Leaf-off dead calls | 27 | 27032 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1035 | Plot 27 Tree 32 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (11.8 in, REC 20854) after a bud and cambium check. | High |
| 34 | Leaf-off dead calls | 27 | 27033 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1036 | Plot 27 Tree 33 | Status | 2 (dead) | LV | Called dead by eye on 2016-04-19, before leaf-out. Found alive under the same tag in 2026 (6.4 in, REC 20855) after a bud and cambium check. | High |
| 35 | Plot 22 azimuths | 22 | 22001 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 795 | Plot 22 Tree 1 | Azimuth | 184 | 4 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 36 | Plot 22 azimuths | 22 | 22002 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 796 | Plot 22 Tree 2 | Azimuth | 199 | 19 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 37 | Plot 22 azimuths | 22 | 22002 | 2026 | CFI2026\_TREE.csv |   | 763 | REC 20762, PLOT 22 VISIT P TAG 2 | AZ | 199 | 19 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 38 | Plot 22 azimuths | 22 | 22003 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 797 | Plot 22 Tree 3 | Azimuth | 220 | 40 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 39 | Plot 22 azimuths | 22 | 22003 | 2026 | CFI2026\_TREE.csv |   | 764 | REC 20763, PLOT 22 VISIT P TAG 3 | AZ | 220 | 40 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 40 | Plot 22 azimuths | 22 | 22004 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 799 | Plot 22 Tree 5 | Azimuth | 239 | 59 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 41 | Plot 22 azimuths | 22 | 22004 | 2026 | CFI2026\_TREE.csv |   | 765 | REC 20764, PLOT 22 VISIT P TAG 5 | AZ | 239 | 59 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 42 | Plot 22 azimuths | 22 | 22006 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 800 | Plot 22 Tree 6 | Azimuth | 261 | 81 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 43 | Plot 22 azimuths | 22 | 22006 | 2026 | CFI2026\_TREE.csv |   | 766 | REC 20765, PLOT 22 VISIT P TAG 6 | AZ | 261 | 81 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 44 | Plot 22 azimuths | 22 | 22008 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 801 | Plot 22 Tree 7 | Azimuth | 278 | 98 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 45 | Plot 22 azimuths | 22 | 22008 | 2026 | CFI2026\_TREE.csv |   | 767 | REC 20766, PLOT 22 VISIT P TAG 7 | AZ | 278 | 98 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 46 | Plot 22 azimuths | 22 | 22009 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 803 | Plot 22 Tree 9 | Azimuth | 289 | 109 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 47 | Plot 22 azimuths | 22 | 22009 | 2026 | CFI2026\_TREE.csv |   | 768 | REC 20767, PLOT 22 VISIT P TAG 9 | AZ | 289 | 109 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 48 | Plot 22 azimuths | 22 | 22010 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 805 | Plot 22 Tree 11 | Azimuth | 298 | 118 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 49 | Plot 22 azimuths | 22 | 22010 | 2026 | CFI2026\_TREE.csv |   | 769 | REC 20768, PLOT 22 VISIT P TAG 11 | AZ | 298 | 118 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 50 | Plot 22 azimuths | 22 | 22011 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 804 | Plot 22 Tree 10 | Azimuth | 295 | 115 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 51 | Plot 22 azimuths | 22 | 22012 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 807 | Plot 22 Tree 13 | Azimuth | 310 | 130 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 52 | Plot 22 azimuths | 22 | 22013 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 808 | Plot 22 Tree 14 | Azimuth | 324 | 144 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 53 | Plot 22 azimuths | 22 | 22013 | 2026 | CFI2026\_TREE.csv |   | 770 | REC 20769, PLOT 22 VISIT P TAG 14 | AZ | 324 | 144 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 54 | Plot 22 azimuths | 22 | 22015 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 813 | Plot 22 Tree 19 | Azimuth | 348 | 168 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 55 | Plot 22 azimuths | 22 | 22016 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 812 | Plot 22 Tree 18 | Azimuth | 346 | 166 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 56 | Plot 22 azimuths | 22 | 22016 | 2026 | CFI2026\_TREE.csv |   | 771 | REC 20770, PLOT 22 VISIT P TAG 18 | AZ | 346 | 166 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |
| 57 | Plot 22 azimuths | 22 | 22017 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 814 | Plot 22 Tree 20 | Azimuth | 354 | 174 | All 2016 azimuths on plot 22 are back-azimuths (tree to center). Turned by 180 degrees they match the 2006 positions; crew log 12 Oct 2026 confirms. No effect on weights. | High |
| 58 | Plot 22 azimuths | 22 | 22017 | 2026 | CFI2026\_TREE.csv |   | 772 | REC 20771, PLOT 22 VISIT P TAG 20 | AZ | 354 | 174 | Azimuth carried forward by the recorder from the reversed 2016 values. Turned by 180 degrees. | High |

… (84 more rows in the original file)

**Sheet: Inferred**

| Inferred values: no direct record, supplied from evidence |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Topic | Plot | Tree ID | Measurement | Source file | Sheet | Row | Record | Field | Original value | Value now in database | Reason | Confidence |
| 487 | Leaf-off dead calls | 4 | 4010 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 139 | Plot 4 Tree 10 | Status | no 2026 record | DN | Not loaded to the recorder (recorded dead in 2016). Meets the 2026 tally by size and position, and the crew checked every ash and added those alive. It was not added, so it was dead by 2026. | High |
| 488 | Leaf-off dead calls | 4 | 4014 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 142 | Plot 4 Tree 14 | Status | no 2026 record | DN | Not loaded to the recorder (recorded dead in 2016). Meets the 2026 tally by size and position, and the crew checked every ash and added those alive. It was not added, so it was dead by 2026. | High |
| 489 | Leaf-off dead calls | 27 | 27024 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 1027 | Plot 27 Tree 24 | Status | no 2026 record | DN | Not loaded to the recorder (recorded dead in 2016). Meets the 2026 tally by size and position, and the crew checked every ash and added those alive. It was not added, so it was dead by 2026. | High |
| 490 | Lost tags, 2026 | 1 | 1033 | 2026 | CFI2026\_TREE.csv |   | 243 | REC 20242, PLOT 1 VISIT P TAG 50 | TAG | 50 | same tree as tag 33 | Tag 33 was closed NF (REC 20236) and a new tag set 0.4 ft away on a balsam fir of 11.1 in; the old tree was 10.1 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 491 | Lost tags, 2026 | 1 | 1033 | 2026 | CFI2026\_TREE.csv |   | 237 | REC 20236, PLOT 1 VISIT P TAG 33 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 50 (REC 20242). | High |
| 492 | Lost tags, 2026 | 2 | 2010 | 2026 | CFI2026\_TREE.csv |   | 266 | REC 20265, PLOT 2 VISIT P TAG 43 | TAG | 43 | same tree as tag 10 | Tag 10 was closed NF (REC 20249) and a new tag set 1.6 ft away on a quaking aspen of 9.8 in; the old tree was 9.1 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 493 | Lost tags, 2026 | 2 | 2010 | 2026 | CFI2026\_TREE.csv |   | 250 | REC 20249, PLOT 2 VISIT P TAG 10 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 43 (REC 20265). | High |
| 494 | Lost tags, 2026 | 2 | 2033 | 2026 | CFI2026\_TREE.csv |   | 267 | REC 20266, PLOT 2 VISIT P TAG 44 | TAG | 44 | same tree as tag 33 | Tag 33 was closed NF (REC 20262) and a new tag set 3.4 ft away on a quaking aspen of 12.2 in; the old tree was 9.0 in in 2016. One tree that lost its tag: neither a death nor a new tree. | Medium |
| 495 | Lost tags, 2026 | 2 | 2033 | 2026 | CFI2026\_TREE.csv |   | 263 | REC 20262, PLOT 2 VISIT P TAG 33 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 44 (REC 20266). | Medium |
| 496 | Lost tags, 2026 | 6 | 6009 | 2026 | CFI2026\_TREE.csv |   | 762 | REC 20761, PLOT 6 VISIT P TAG 47 | TAG | 47 | same tree as tag 9 | Tag 9 was closed NF (REC 20742) and a new tag set 0.4 ft away on a balsam fir of 7.8 in; the old tree was 7.4 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 497 | Lost tags, 2026 | 6 | 6009 | 2026 | CFI2026\_TREE.csv |   | 743 | REC 20742, PLOT 6 VISIT P TAG 9 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 47 (REC 20761). | High |
| 498 | Lost tags, 2026 | 7 | 7030 | 2026 | CFI2026\_TREE.csv |   | 453 | REC 20452, PLOT 7 VISIT P TAG 42 | TAG | 42 | same tree as tag 34 | Tag 34 was closed NF (REC 20446) and a new tag set 0.3 ft away on a red maple of 9.7 in; the old tree was 9.1 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 499 | Lost tags, 2026 | 7 | 7030 | 2026 | CFI2026\_TREE.csv |   | 447 | REC 20446, PLOT 7 VISIT P TAG 34 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 42 (REC 20452). | High |
| 500 | Lost tags, 2026 | 11 | 11018 | 2026 | CFI2026\_TREE.csv |   | 214 | REC 20213, PLOT 11 VISIT P TAG 59 | TAG | 59 | same tree as tag 18 | Tag 18 was closed NF (REC 20195) and a new tag set 1.5 ft away on a balsam fir of 13.2 in; the old tree was 11.9 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 501 | Lost tags, 2026 | 11 | 11018 | 2026 | CFI2026\_TREE.csv |   | 196 | REC 20195, PLOT 11 VISIT P TAG 18 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 59 (REC 20213). | High |
| 502 | Lost tags, 2026 | 11 | 11030 | 2026 | CFI2026\_TREE.csv |   | 215 | REC 20214, PLOT 11 VISIT P TAG 60 | TAG | 60 | same tree as tag 30 | Tag 30 was closed NF (REC 20202) and a new tag set 0.8 ft away on a quaking aspen of 12.9 in; the old tree was 11.5 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 503 | Lost tags, 2026 | 11 | 11030 | 2026 | CFI2026\_TREE.csv |   | 203 | REC 20202, PLOT 11 VISIT P TAG 30 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 60 (REC 20214). | High |
| 504 | Lost tags, 2026 | 16 | 16026 | 2026 | CFI2026\_TREE.csv |   | 100 | REC 20099, PLOT 16 VISIT P TAG 45 | TAG | 45 | same tree as tag 26 | Tag 26 was closed NF (REC 20088) and a new tag set 1.0 ft away on a red pine of 11.5 in; the old tree was 9.8 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 505 | Lost tags, 2026 | 16 | 16026 | 2026 | CFI2026\_TREE.csv |   | 89 | REC 20088, PLOT 16 VISIT P TAG 26 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 45 (REC 20099). | High |
| 506 | Lost tags, 2026 | 22 | 22025 | 2026 | CFI2026\_TREE.csv |   | 779 | REC 20778, PLOT 22 VISIT P TAG 37 | TAG | 37 | same tree as tag 29 | Tag 29 was closed NF (REC 20776) and a new tag set 1.7 ft away on a paper birch of 12.4 in; the old tree was 12.2 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 507 | Lost tags, 2026 | 22 | 22025 | 2026 | CFI2026\_TREE.csv |   | 777 | REC 20776, PLOT 22 VISIT P TAG 29 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 37 (REC 20778). | High |
| 508 | Lost tags, 2026 | 32 | 32030 | 2026 | CFI2026\_TREE.csv |   | 343 | REC 20342, PLOT 32 VISIT P TAG 42 | TAG | 42 | same tree as tag 30 | Tag 30 was closed NF (REC 20340) and a new tag set 0.2 ft away on a red maple of 13.3 in; the old tree was 12.2 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 509 | Lost tags, 2026 | 32 | 32030 | 2026 | CFI2026\_TREE.csv |   | 341 | REC 20340, PLOT 32 VISIT P TAG 30 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 42 (REC 20342). | High |
| 510 | Lost tags, 2026 | 33 | 33007 | 2026 | CFI2026\_TREE.csv |   | 601 | REC 20600, PLOT 33 VISIT P TAG 32 | TAG | 32 | same tree as tag 6 | Tag 6 was closed NF (REC 20582) and a new tag set 0.7 ft away on a red maple of 13.2 in; the old tree was 11.7 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 511 | Lost tags, 2026 | 33 | 33007 | 2026 | CFI2026\_TREE.csv |   | 583 | REC 20582, PLOT 33 VISIT P TAG 6 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 32 (REC 20600). | High |
| 512 | Lost tags, 2026 | 49 | 49020 | 2026 | CFI2026\_TREE.csv |   | 643 | REC 20642, PLOT 49 VISIT P TAG 34 | TAG | 34 | same tree as tag 20 | Tag 20 was closed NF (REC 20635) and a new tag set 0.5 ft away on a sugar maple of 19.4 in; the old tree was 17.9 in in 2016. One tree that lost its tag: neither a death nor a new tree. | High |
| 513 | Lost tags, 2026 | 49 | 49020 | 2026 | CFI2026\_TREE.csv |   | 636 | REC 20635, PLOT 49 VISIT P TAG 20 | STATUS | NF | LV | Tag not found, but the tree is alive under new tag 34 (REC 20642). | High |
| 514 | Not-found trees | 38 | 38020 | 2026 | CFI2026\_TREE.csv |   | 20 | REC 20019, PLOT 38 VISIT P TAG 20 | STATUS | NF | CU, agent HARV | Crew log 8 Sep: position is under the slash mat on the skid trail. Thinned in sale 17-01, 2018. Counted as harvest. | High |
| 515 | Not-found trees | 38 | 38026 | 2026 | CFI2026\_TREE.csv |   | 25 | REC 20024, PLOT 38 VISIT P TAG 26 | STATUS | NF | CU, agent HARV | Crew log 8 Sep: position is under the slash mat on the skid trail. Thinned in sale 17-01, 2018. Counted as harvest. | High |
| 516 | Not-found trees | 38 | 38041 | 2026 | CFI2026\_TREE.csv |   | 39 | REC 20038, PLOT 38 VISIT P TAG 41 | STATUS | NF | CU, agent HARV | Crew log 8 Sep: position is under the slash mat on the skid trail. Thinned in sale 17-01, 2018. Counted as harvest. | High |
| 517 | Not-found trees | 41 | 41027 | 2026 | CFI2026\_TREE.csv |   | 60 | REC 20059, PLOT 41 VISIT P TAG 27 | STATUS | NF | CU, agent HARV | Crew log 8 Sep: position is under the slash mat on the skid trail. Thinned in sale 17-01, 2018. Counted as harvest. | High |
| 518 | Not-found trees | 44 | 44019 | 2026 | CFI2026\_TREE.csv |   | 729 | REC 20728, PLOT 44 VISIT P TAG 19 | STATUS | NF | DN, agent WIND | Crew log 8 Oct: not found under blowdown piled three deep. Sale 21-04 unit 2 was released uncut and there are no stumps. Counted as natural mortality. | High |
| 519 | Not-found trees | 44 | 44030 | 2026 | CFI2026\_TREE.csv |   | 736 | REC 20735, PLOT 44 VISIT P TAG 30 | STATUS | NF | DN, agent WIND | Crew log 8 Oct: not found under blowdown piled three deep. Sale 21-04 unit 2 was released uncut and there are no stumps. Counted as natural mortality. | High |
| 520 | Plot 17 clearcut | 17 | 17001 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 647 | Plot 17 Tree 1 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 521 | Plot 17 clearcut | 17 | 17002 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 648 | Plot 17 Tree 2 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 522 | Plot 17 clearcut | 17 | 17003 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 649 | Plot 17 Tree 3 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 523 | Plot 17 clearcut | 17 | 17005 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 651 | Plot 17 Tree 5 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 524 | Plot 17 clearcut | 17 | 17006 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 652 | Plot 17 Tree 6 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 525 | Plot 17 clearcut | 17 | 17007 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 653 | Plot 17 Tree 7 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 526 | Plot 17 clearcut | 17 | 17008 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 654 | Plot 17 Tree 8 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 527 | Plot 17 clearcut | 17 | 17009 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 655 | Plot 17 Tree 9 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 528 | Plot 17 clearcut | 17 | 17010 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 656 | Plot 17 Tree 10 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 529 | Plot 17 clearcut | 17 | 17011 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 657 | Plot 17 Tree 11 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 530 | Plot 17 clearcut | 17 | 17012 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 658 | Plot 17 Tree 12 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 531 | Plot 17 clearcut | 17 | 17014 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 660 | Plot 17 Tree 14 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 532 | Plot 17 clearcut | 17 | 17015 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 661 | Plot 17 Tree 15 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 533 | Plot 17 clearcut | 17 | 17016 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 662 | Plot 17 Tree 16 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 534 | Plot 17 clearcut | 17 | 17017 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 663 | Plot 17 Tree 17 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 535 | Plot 17 clearcut | 17 | 17018 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 664 | Plot 17 Tree 18 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 536 | Plot 17 clearcut | 17 | 17019 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 665 | Plot 17 Tree 19 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 537 | Plot 17 clearcut | 17 | 17020 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 666 | Plot 17 Tree 20 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 538 | Plot 17 clearcut | 17 | 17021 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 667 | Plot 17 Tree 21 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 539 | Plot 17 clearcut | 17 | 17023 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 668 | Plot 17 Tree 23 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 540 | Plot 17 clearcut | 17 | 17024 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 669 | Plot 17 Tree 24 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 541 | Plot 17 clearcut | 17 | 17026 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 670 | Plot 17 Tree 26 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 542 | Plot 17 clearcut | 17 | 17027 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 671 | Plot 17 Tree 27 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 543 | Plot 17 clearcut | 17 | 17028 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 672 | Plot 17 Tree 28 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |
| 544 | Plot 17 clearcut | 17 | 17030 | 2026 | CFI2016\_Contractor\_Data.xlsx | Trees | 674 | Plot 17 Tree 30 | Status | no 2026 record | CU, agent HARV | Sale 20-02 unit 1, clearcut Jan to Feb 2021. Crew walked the whole fifth acre on 23 Sep 2026: no tags, no tally trees. Any tree that died between 2016 and 2021 cannot be told apart and is counted as harvest. | High |

… (206 more rows in the original file)

**Sheet: Aspen split**

| Inferred species: 2006 code ASP divided into quaking and bigtooth aspen |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Topic | Plot | Tree ID | Measurement | Source file | Sheet | Row | Record | Field | Original value | Value now in database | Reason | Confidence |
| 143 | Aspen split | 1 | 1001 | 2006 | CFI2006\_TREE.csv |   | 2 | PLOT 1 TREE 1 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 144 | Aspen split | 1 | 1002 | 2006 | CFI2006\_TREE.csv |   | 3 | PLOT 1 TREE 2 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 145 | Aspen split | 1 | 1007 | 2006 | CFI2006\_TREE.csv |   | 8 | PLOT 1 TREE 7 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 146 | Aspen split | 1 | 1008 | 2006 | CFI2006\_TREE.csv |   | 9 | PLOT 1 TREE 8 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 147 | Aspen split | 1 | 1009 | 2006 | CFI2006\_TREE.csv |   | 10 | PLOT 1 TREE 9 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 148 | Aspen split | 1 | 1010 | 2006 | CFI2006\_TREE.csv |   | 11 | PLOT 1 TREE 10 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 149 | Aspen split | 1 | 1011 | 2006 | CFI2006\_TREE.csv |   | 12 | PLOT 1 TREE 11 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 150 | Aspen split | 1 | 1012 | 2006 | CFI2006\_TREE.csv |   | 13 | PLOT 1 TREE 12 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 151 | Aspen split | 1 | 1013 | 2006 | CFI2006\_TREE.csv |   | 14 | PLOT 1 TREE 13 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 152 | Aspen split | 1 | 1014 | 2006 | CFI2006\_TREE.csv |   | 15 | PLOT 1 TREE 14 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 153 | Aspen split | 1 | 1015 | 2006 | CFI2006\_TREE.csv |   | 16 | PLOT 1 TREE 15 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 154 | Aspen split | 1 | 1016 | 2006 | CFI2006\_TREE.csv |   | 17 | PLOT 1 TREE 16 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 155 | Aspen split | 1 | 1018 | 2006 | CFI2006\_TREE.csv |   | 19 | PLOT 1 TREE 18 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 156 | Aspen split | 1 | 1020 | 2006 | CFI2006\_TREE.csv |   | 21 | PLOT 1 TREE 20 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 157 | Aspen split | 1 | 1021 | 2006 | CFI2006\_TREE.csv |   | 22 | PLOT 1 TREE 21 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 158 | Aspen split | 1 | 1023 | 2006 | CFI2006\_TREE.csv |   | 24 | PLOT 1 TREE 23 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 159 | Aspen split | 1 | 1024 | 2006 | CFI2006\_TREE.csv |   | 25 | PLOT 1 TREE 24 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 160 | Aspen split | 1 | 1026 | 2006 | CFI2006\_TREE.csv |   | 27 | PLOT 1 TREE 26 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 161 | Aspen split | 1 | 1027 | 2006 | CFI2006\_TREE.csv |   | 28 | PLOT 1 TREE 27 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 162 | Aspen split | 1 | 1028 | 2006 | CFI2006\_TREE.csv |   | 29 | PLOT 1 TREE 28 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 163 | Aspen split | 1 | 1030 | 2006 | CFI2006\_TREE.csv |   | 31 | PLOT 1 TREE 30 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 164 | Aspen split | 1 | 1035 | 2006 | CFI2006\_TREE.csv |   | 36 | PLOT 1 TREE 35 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 165 | Aspen split | 1 | 1036 | 2006 | CFI2006\_TREE.csv |   | 37 | PLOT 1 TREE 36 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 166 | Aspen split | 1 | 1037 | 2006 | CFI2006\_TREE.csv |   | 38 | PLOT 1 TREE 37 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 167 | Aspen split | 2 | 2002 | 2006 | CFI2006\_TREE.csv |   | 41 | PLOT 2 TREE 2 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 168 | Aspen split | 2 | 2007 | 2006 | CFI2006\_TREE.csv |   | 46 | PLOT 2 TREE 7 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 169 | Aspen split | 2 | 2008 | 2006 | CFI2006\_TREE.csv |   | 47 | PLOT 2 TREE 8 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 170 | Aspen split | 2 | 2009 | 2006 | CFI2006\_TREE.csv |   | 48 | PLOT 2 TREE 9 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 171 | Aspen split | 2 | 2010 | 2006 | CFI2006\_TREE.csv |   | 49 | PLOT 2 TREE 10 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 172 | Aspen split | 2 | 2012 | 2006 | CFI2006\_TREE.csv |   | 51 | PLOT 2 TREE 12 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 173 | Aspen split | 2 | 2016 | 2006 | CFI2006\_TREE.csv |   | 55 | PLOT 2 TREE 16 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 174 | Aspen split | 2 | 2018 | 2006 | CFI2006\_TREE.csv |   | 57 | PLOT 2 TREE 18 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 175 | Aspen split | 2 | 2019 | 2006 | CFI2006\_TREE.csv |   | 58 | PLOT 2 TREE 19 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 176 | Aspen split | 2 | 2021 | 2006 | CFI2006\_TREE.csv |   | 60 | PLOT 2 TREE 21 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 177 | Aspen split | 2 | 2022 | 2006 | CFI2006\_TREE.csv |   | 61 | PLOT 2 TREE 22 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 178 | Aspen split | 2 | 2023 | 2006 | CFI2006\_TREE.csv |   | 62 | PLOT 2 TREE 23 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 179 | Aspen split | 2 | 2025 | 2006 | CFI2006\_TREE.csv |   | 64 | PLOT 2 TREE 25 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 180 | Aspen split | 2 | 2027 | 2006 | CFI2006\_TREE.csv |   | 66 | PLOT 2 TREE 27 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 181 | Aspen split | 2 | 2033 | 2006 | CFI2006\_TREE.csv |   | 72 | PLOT 2 TREE 33 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 182 | Aspen split | 2 | 2034 | 2006 | CFI2006\_TREE.csv |   | 73 | PLOT 2 TREE 34 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 183 | Aspen split | 2 | 2036 | 2006 | CFI2006\_TREE.csv |   | 75 | PLOT 2 TREE 36 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 184 | Aspen split | 5 | 5001 | 2006 | CFI2006\_TREE.csv |   | 147 | PLOT 5 TREE 1 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 185 | Aspen split | 5 | 5002 | 2006 | CFI2006\_TREE.csv |   | 148 | PLOT 5 TREE 2 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 186 | Aspen split | 5 | 5003 | 2006 | CFI2006\_TREE.csv |   | 149 | PLOT 5 TREE 3 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 187 | Aspen split | 5 | 5005 | 2006 | CFI2006\_TREE.csv |   | 151 | PLOT 5 TREE 5 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 188 | Aspen split | 5 | 5007 | 2006 | CFI2006\_TREE.csv |   | 153 | PLOT 5 TREE 7 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 189 | Aspen split | 5 | 5008 | 2006 | CFI2006\_TREE.csv |   | 154 | PLOT 5 TREE 8 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 190 | Aspen split | 5 | 5009 | 2006 | CFI2006\_TREE.csv |   | 155 | PLOT 5 TREE 9 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 191 | Aspen split | 5 | 5011 | 2006 | CFI2006\_TREE.csv |   | 157 | PLOT 5 TREE 11 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 192 | Aspen split | 5 | 5013 | 2006 | CFI2006\_TREE.csv |   | 159 | PLOT 5 TREE 13 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 193 | Aspen split | 5 | 5014 | 2006 | CFI2006\_TREE.csv |   | 160 | PLOT 5 TREE 14 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 194 | Aspen split | 5 | 5015 | 2006 | CFI2006\_TREE.csv |   | 161 | PLOT 5 TREE 15 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 195 | Aspen split | 5 | 5020 | 2006 | CFI2006\_TREE.csv |   | 166 | PLOT 5 TREE 20 | SPP | ASP | 743 Bigtooth aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 196 | Aspen split | 5 | 5021 | 2006 | CFI2006\_TREE.csv |   | 167 | PLOT 5 TREE 21 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 197 | Aspen split | 5 | 5022 | 2006 | CFI2006\_TREE.csv |   | 168 | PLOT 5 TREE 22 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 198 | Aspen split | 5 | 5023 | 2006 | CFI2006\_TREE.csv |   | 169 | PLOT 5 TREE 23 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 199 | Aspen split | 5 | 5024 | 2006 | CFI2006\_TREE.csv |   | 170 | PLOT 5 TREE 24 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |
| 200 | Aspen split | 5 | 5025 | 2006 | CFI2006\_TREE.csv |   | 171 | PLOT 5 TREE 25 | SPP | ASP | 746 Quaking aspen | 2006 code ASP covers both aspens. Species taken from the later record of the same tree. | High |

… (286 more rows in the original file)

**Sheet: Unresolved**

| Unresolved points, with the working value held |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Topic | Plot | Tree ID | Measurement | Source file | Sheet | Row | Record | Field | Original value | Value now in database | Reason | Confidence |
| 751 | Aspen species | 1 | 1001 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 2 | Plot 1 Tree 1 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 752 | Aspen species | 1 | 1025 | 2006 | CFI2006\_TREE.csv |   | 26 | PLOT 1 TREE 25 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 753 | Aspen species | 2 | 2007 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 56 | Plot 2 Tree 7 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 754 | Aspen species | 2 | 2011 | 2006 | CFI2006\_TREE.csv |   | 50 | PLOT 2 TREE 11 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 755 | Aspen species | 2 | 2027 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 72 | Plot 2 Tree 27 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 756 | Aspen species | 5 | 5004 | 2006 | CFI2006\_TREE.csv |   | 150 | PLOT 5 TREE 4 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 757 | Aspen species | 5 | 5006 | 2006 | CFI2006\_TREE.csv |   | 152 | PLOT 5 TREE 6 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 758 | Aspen species | 5 | 5010 | 2006 | CFI2006\_TREE.csv |   | 156 | PLOT 5 TREE 10 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 759 | Aspen species | 5 | 5013 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 182 | Plot 5 Tree 13 | Species | 746 | 743 Bigtooth aspen | The two aspen calls disagree (2006 aspen, 2016 Quaking aspen, 2026 Bigtooth aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 760 | Aspen species | 5 | 5019 | 2006 | CFI2006\_TREE.csv |   | 165 | PLOT 5 TREE 19 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 761 | Aspen species | 6 | 6034 | 2006 | CFI2006\_TREE.csv |   | 214 | PLOT 6 TREE 34 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 762 | Aspen species | 7 | 7017 | 2006 | CFI2006\_TREE.csv |   | 232 | PLOT 7 TREE 17 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 763 | Aspen species | 7 | 7031 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 291 | Plot 7 Tree 35 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 764 | Aspen species | 7 | 7035 | 2006 | CFI2006\_TREE.csv |   | 250 | PLOT 7 TREE 35 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 765 | Aspen species | 9 | 9003 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 347 | Plot 9 Tree 3 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 766 | Aspen species | 11 | 11007 | 2006 | CFI2006\_TREE.csv |   | 358 | PLOT 11 TREE 7 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 767 | Aspen species | 17 | 17022 | 2006 | CFI2006\_TREE.csv |   | 554 | PLOT 17 TREE 22 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 768 | Aspen species | 23 | 23036 | 2006 | CFI2006\_TREE.csv |   | 719 | PLOT 23 TREE 36 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 769 | Aspen species | 24 | 24006 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 887 | Plot 24 Tree 6 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 770 | Aspen species | 24 | 24011 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 892 | Plot 24 Tree 11 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 771 | Aspen species | 31 | 31008 | 2006 | CFI2006\_TREE.csv |   | 969 | PLOT 31 TREE 8 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 772 | Aspen species | 31 | 31019 | 2006 | CFI2006\_TREE.csv |   | 980 | PLOT 31 TREE 19 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 773 | Aspen species | 31 | 31020 | 2006 | CFI2006\_TREE.csv |   | 981 | PLOT 31 TREE 20 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 774 | Aspen species | 31 | 31024 | 2006 | CFI2006\_TREE.csv |   | 985 | PLOT 31 TREE 24 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 775 | Aspen species | 31 | 31029 | 2006 | CFI2006\_TREE.csv |   | 990 | PLOT 31 TREE 29 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 776 | Aspen species | 31 | 31032 | 2006 | CFI2006\_TREE.csv |   | 993 | PLOT 31 TREE 32 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 777 | Aspen species | 34 | 34018 | 2006 | CFI2006\_TREE.csv |   | 1072 | PLOT 34 TREE 18 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 778 | Aspen species | 48 | 48021 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1789 | Plot 48 Tree 21 | Species | 746 | 743 Bigtooth aspen | The two aspen calls disagree (2006 aspen, 2016 Quaking aspen, 2026 Bigtooth aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 779 | Aspen species | 52 | 52016 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1942 | Plot 52 Tree 16 | Species | 743 | 746 Quaking aspen | The two aspen calls disagree (2006 aspen, 2016 Bigtooth aspen, 2026 Quaking aspen); the 2006 code does not separate them. 2026 is taken because the plot was worked in leaf. Affects the split between the two aspens only. | Medium |
| 780 | Aspen species | 52 | 52017 | 2006 | CFI2006\_TREE.csv |   | 1614 | PLOT 52 TREE 17 | SPP | ASP | 740 Cottonwood and poplar spp. | 2006 code ASP covers both aspens and the tree has no later record that names the species. Held to genus. | High |
| 781 | DBH off breast height | 6 | 6001 | 2026 | CFI2026\_TREE.csv |   | 738 | REC 20737, PLOT 6 VISIT P TAG 1 | DBH | 10.3 | 10.3 in | Taped at 7.0 ft ("measured 7.0 ft, butt rot/seam"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 782 | DBH off breast height | 24 | 24002 | 2026 | CFI2026\_TREE.csv |   | 345 | REC 20344, PLOT 24 VISIT P TAG 2 | DBH | 14.8 | 14.8 in | Taped at 6.0 ft ("DBH at 6.0 ft, canker at BH"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 783 | DBH off breast height | 30 | 30002 | 2026 | CFI2026\_TREE.csv |   | 554 | REC 20553, PLOT 30 VISIT P TAG 2 | DBH | 12.6 | 12.6 in | Taped at 6.0 ft ("DBH at 6.0 ft canker"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 784 | DBH off breast height | 32 | 32004 | 2026 | CFI2026\_TREE.csv |   | 322 | REC 20321, PLOT 32 VISIT P TAG 4 | DBH | 11.8 | 11.8 in | Taped at 3.0 ft ("dia at 3.0 ft, forks below BH"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 785 | DBH off breast height | 32 | 32021 | 2026 | CFI2026\_TREE.csv |   | 334 | REC 20333, PLOT 32 VISIT P TAG 21 | DBH | 11.2 | 11.2 in | Taped at 5.8 ft ("DBH at 5.8 ft above burl"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 786 | DBH off breast height | 33 | 33004 | 2026 | CFI2026\_TREE.csv |   | 581 | REC 20580, PLOT 33 VISIT P TAG 4 | DBH | 15.8 | 15.8 in | Taped at 5.5 ft ("DBH taken 5.5 ft - swelling"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 787 | DBH off breast height | 39 | 39024 | 2026 | CFI2026\_TREE.csv |   | 116 | REC 20115, PLOT 39 VISIT P TAG 24 | DBH | 10.9 | 10.9 in | Taped at 6.2 ft ("dia. at 6.2, fork at BH"). Used as received for basal area. Not used for growth, since the earlier height is not recorded. | Medium |
| 788 | Leaf-off dead calls | 4 | 4001 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 130 | Plot 4 Tree 1 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.06 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 789 | Leaf-off dead calls | 4 | 4007 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 136 | Plot 4 Tree 7 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.02 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 790 | Leaf-off dead calls | 4 | 4009 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 138 | Plot 4 Tree 9 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.06 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 791 | Leaf-off dead calls | 4 | 4010 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 139 | Plot 4 Tree 10 | Status | 2 (dead) | LP | Same leaf-off call as the trees found alive, and it grew 0.05 in a year to 2016. But it meets the 2026 tally and was not added as live, so it was dead by 2026. Year of death unknown: carried as live in 2016 and as mortality in 2016-2026. If it was already dead in 2016 the death belongs to 2006-2016. | Medium |
| 792 | Leaf-off dead calls | 4 | 4011 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 140 | Plot 4 Tree 11 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.11 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 793 | Leaf-off dead calls | 4 | 4014 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 142 | Plot 4 Tree 14 | Status | 2 (dead) | LP | Same leaf-off call as the trees found alive, and it grew 0.13 in a year to 2016. But it meets the 2026 tally and was not added as live, so it was dead by 2026. Year of death unknown: carried as live in 2016 and as mortality in 2016-2026. If it was already dead in 2016 the death belongs to 2006-2016. | Medium |
| 794 | Leaf-off dead calls | 4 | 4022 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 150 | Plot 4 Tree 22 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.06 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 795 | Leaf-off dead calls | 14 | 14009 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 529 | Plot 14 Tree 9 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.07 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 796 | Leaf-off dead calls | 14 | 14018 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 538 | Plot 14 Tree 18 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-18, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.07 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 797 | Leaf-off dead calls | 20 | 20001 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 720 | Plot 20 Tree 1 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-20, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, all 3 tamarack were alive in 2026. It grew 0.03 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 798 | Leaf-off dead calls | 20 | 20002 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 721 | Plot 20 Tree 2 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-20, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, all 3 tamarack were alive in 2026. It grew 0.08 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 799 | Leaf-off dead calls | 20 | 20015 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 733 | Plot 20 Tree 15 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-20, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, all 3 tamarack were alive in 2026. It grew 0.10 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 800 | Leaf-off dead calls | 20 | 20019 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 737 | Plot 20 Tree 19 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-20, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, all 3 tamarack were alive in 2026. It grew 0.05 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 801 | Leaf-off dead calls | 20 | 20029 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 747 | Plot 20 Tree 29 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-20, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, all 3 tamarack were alive in 2026. It grew 0.09 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 802 | Leaf-off dead calls | 27 | 27008 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1011 | Plot 27 Tree 8 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.08 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 803 | Leaf-off dead calls | 27 | 27014 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1017 | Plot 27 Tree 14 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.06 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 804 | Leaf-off dead calls | 27 | 27015 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1018 | Plot 27 Tree 15 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.04 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 805 | Leaf-off dead calls | 27 | 27022 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1025 | Plot 27 Tree 22 | Status | 2 (dead) | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.11 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 806 | Leaf-off dead calls | 27 | 27024 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1027 | Plot 27 Tree 24 | Status | 2 (dead) | LP | Same leaf-off call as the trees found alive, and it grew 0.10 in a year to 2016. But it meets the 2026 tally and was not added as live, so it was dead by 2026. Year of death unknown: carried as live in 2016 and as mortality in 2016-2026. If it was already dead in 2016 the death belongs to 2006-2016. | Medium |
| 807 | Leaf-off dead calls | 27 | 27029 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1032 | Plot 27 Tree 29 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.06 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |
| 808 | Leaf-off dead calls | 27 | 27034 | 2016 | CFI2016\_Contractor\_Data.xlsx | Trees | 1037 | Plot 27 Tree 34 | Status | 2 (dead), no live crown | LP | Standing stem called dead by eye on 2016-04-19, before leaf-out. Under 9 in and beyond 26.3 ft, so outside the 2026 tally and never re-checked. Of the leaf-off calls that could be checked, 21 of 24 ash were alive in 2026. It grew 0.05 in a year to 2016. Carried as live. Sheet 'Effect of open … | Medium |

… (10 more rows in the original file)

**Sheet: Rules**

| Conversions and estimation rules applied to many records |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Topic | Plot | Tree ID | Measurement | Source file | Sheet | Row | Record | Field | Original value | Value now in database | Reason | Confidence |
| 819 | 2006 live cull |   |   | 2006 | CFI2006\_TREE.csv |   |   | whole file | ST | 2 | LV | Live cull is a live tree (2006 procedures, section D). 68 trees. | High |
| 820 | 2016-2026 sample |   |   | 2026 | CFI2016\_Contractor\_Data.xlsx and CFI2026\_TREE.csv |   |   | whole file | tpa\_from | 2016 live trees | 5, 20 or 0 | Only trees that met the 2026 tally at their 2016 DBH were loaded and closed, so only they carry weight. The other 2016 live trees have fate NS and weight 0. Those that grew past 9.0 in and were added in 2026 are survivors but carry weight 0: including them would count only the fast growers. | High |
| 821 | 2026 tally |   |   | 2026 | CFI2026\_TREE.csv |   |   | whole file | Weight | nested plot | 5 or 20 trees per acre | 9.0 in and larger count 5 to the acre; 5.0 to 8.9 in within 26.3 ft count 20. | High |
| 822 | Azimuth 2006 |   |   | 2006 | CFI2006\_TREE.csv |   |   | whole file | AZ | magnetic | not adjusted | Mean difference from the 2016 true azimuths of the same trees is under 0.1 degree. | High |
| 823 | Breast height |   |   | 2016 | CFI2016\_Remeasurement\_Report.pdf |   |   | whole file | DBH\_cm | taken at 1.30 m | not adjusted | 4.5 ft is 1.37 m. The 2016 DBH is therefore slightly high, by a few hundredths of an inch at most on ordinary taper. This would raise growth slightly in the first period and lower it in the second. | Medium |
| 824 | Check cruise |   |   | 2026 | CFI2026\_TREE.csv |   |   | whole file | VISIT | Q | held in check\_measurement, not used in estimates | 70 trees on plots 3, 26 and 42. 69 of 70 within 0.2 in. One crew error found (plot 26 tag 3). | High |
| 825 | Plots 17 and 36 |   |   | 2026 | CFI2026\_Crew\_Log.docx |   |   | whole file | tpa\_from | nested weights | 5 trees per acre for every 2016 tree | The fate of every stem on the full 1/5 acre is known on these two plots, so the full plot is used (plot\_interval.coverage = FULL). Nested weights would give 2016-2026 harvest of 0.68 trees and 0.34 sq ft, and mortality of 3.52 trees and 1.48 sq ft, per acre per year. | High |
| 826 | Small trees of 2016 |   |   | 2016 | CFI2016\_Contractor\_Data.xlsx, sheet Trees |   |   | whole file | DBH\_cm | 10.0 to 12.6 cm | held with weight 0 | Below the 5.0 in limit of the 2006 and 2026 tallies. Counting them would inflate 2016. | High |
| 827 | Spring calls, other species |   |   | 2016 | CFI2016\_Contractor\_Data.xlsx, sheet Trees |   |   | whole file | Status | 2 (dead) on spring plots | not changed | Aspen, birch and maple were also called in spring, but none of the ten standing dead that meet the 2026 tally was found alive, and their growth before death was about half that of live trees. | Medium |
| 828 | Tally limit | 24 | 24022 | 2026 | CFI2026\_TREE.csv |   | 356 | REC 20355, PLOT 24 VISIT P TAG 22 | Weight | LV, 8.9 in at 46.9 ft | weight 0 in 2026 live estimate | Loaded because it was 9.0 in or larger in 2016. Below 9.0 in now and beyond 26.3 ft, so outside the 2026 tally. Kept at 5 trees per acre in the 2016-2026 interval, where the 2016 DBH governs. | High |
| 829 | Tally limit | 33 | 33006 | 2026 | CFI2026\_TREE.csv |   | 584 | REC 20583, PLOT 33 VISIT P TAG 7 | Weight | LV, 8.9 in at 47.2 ft | weight 0 in 2026 live estimate | Loaded because it was 9.0 in or larger in 2016. Below 9.0 in now and beyond 26.3 ft, so outside the 2026 tally. Kept at 5 trees per acre in the 2016-2026 interval, where the 2016 DBH governs. | High |
| 830 | Units |   |   | 2006 | CFI2006\_TREE.csv |   |   | whole file | DBH | tenths of an inch, no decimal | inches | Divided by 10 (2006 procedures, section C). | High |
| 831 | Units |   |   | 2016 | CFI2016\_Contractor\_Data.xlsx, sheet Trees |   |   | whole file | DBH\_cm, Dist\_m | centimeters, meters | inches to 0.01, feet to 0.1 | Divided by 2.54 and by 0.3048. Plot 9 DBH excepted. | High |
| 832 | Years, growth |   |   |   | Plot files, all years |   |   | whole file | seasons | dates | growing seasons: 9 then 11 on the 23 plots measured in spring 2016, 10 then 10 on the rest | A plot measured in April or May 2016 had not begun its 2016 growth. | High |
| 833 | Years, mortality and harvest |   |   |   | Plot files, all years |   |   | whole file | years | dates | elapsed years between visits / 365.25 | Trees die and are cut in every month. 9.5 to 10.1 years in the first interval, 9.9 to 10.5 in the second. Growing seasons in place of elapsed years would give mortality of 2.23 and 3.39 trees per acre per year. | High |

**Sheet: Effect of open points**

| Effect of the open points on the figures |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Ash rates are the constant yearly rate that gives the observed loss, weighted by trees per acre. SE is between plots; ash is on five plots. |   |   |   |   |   |   |   |   |   |   |
| Case | Trees changed | Ash mortality 2006-16, % per year | SE | Ash mortality 2016-26, % per year | SE | All species mortality 2006-16, trees/ac/yr | BA/ac/yr, sq ft | All species mortality 2016-26, trees/ac/yr | BA/ac/yr, sq ft | Live trees/ac, 2016 |
| Best estimate: all points as held in the database | 0 | 0.39 | 0.2 | 0.94 | 0.31 | 2.18 | 0.83 | 3.48 | 1.47 | 160.7 |
| The three ash dead by 2026 had already died by 2016 | 3 | 0.69 | 0.12 | 0.44 | 0.21 | 2.21 | 0.84 | 3.42 | 1.45 | 160.4 |
| Upper limit for ash: all 17 undecided ash had died by 2016 | 17 | 2.2 | 0.81 | 0.44 | 0.21 | 2.37 | 0.88 | 3.42 | 1.45 | 159 |
| Upper limit for all species: the 17 ash, 5 tamarack and 3 missed trees had all died by 2016 | 25 | 2.2 | 0.81 | 0.44 | 0.21 | 2.45 | 0.9 | 3.42 | 1.45 | 158.1 |

**Sheet: Contractor check**

| 2016 contractor table against the database, 2006 to 2016 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Contractor: 43 plots, ten years for every plot. The counts can be reproduced from the records supplied. Database: 47 plots, with the four re-tagged plots restored, dead calls corrected and elapsed years. |   |   |   |   |   |   |   |   |
| Species | Contractor: live 2006 | Dead 2016 | Cut 2016 | Mortality, % per year | Database: live 2006 | Dead 2016 | Cut 2016 | Mortality, % per year |
| Aspen | 319 | 59 | 35 | 2 | 347 | 61 | 35 | 2 |
| Paper birch | 114 | 22 | 5 | 2.1 | 134 | 29 | 5 | 2.4 |
| Balsam fir | 196 | 43 | 2 | 2.4 | 229 | 50 | 2 | 2.5 |
| White spruce | 89 | 11 | 5 | 1.3 | 99 | 11 | 5 | 1.2 |
| Black spruce | 101 | 8 | 0 | 0.8 | 107 | 8 | 0 | 0.8 |
| Red pine | 110 | 5 | 0 | 0.5 | 110 | 5 | 0 | 0.5 |
| Jack pine | 56 | 8 | 0 | 1.5 | 56 | 8 | 0 | 1.6 |
| Tamarack | 44 | 9 | 0 | 2.3 | 44 | 1 | 0 | 0.2 |
| N. white-cedar | 42 | 3 | 0 | 0.7 | 42 | 3 | 0 | 0.8 |
| Red maple | 79 | 7 | 3 | 0.9 | 86 | 7 | 3 | 0.9 |
| Sugar maple | 83 | 4 | 0 | 0.5 | 92 | 5 | 0 | 0.6 |
| Black ash | 108 | 42 | 0 | 4.8 | 108 | 4 | 0 | 0.4 |
| Other | 84 | 6 | 1 | 0.7 | 94 | 9 | 1 | 1 |
| All species | 1425 | 227 | 51 | 1.7 | 1548 | 201 | 51 | 1.4 |

## cfi\_memo.docx

[Open the file](output/cfi_memo.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Gregory Palmer, Manager, Licensing and Compliance

**From:** Land & Forestry, Duluth

**Date:** 20 November 2026

**Subject:** Permanent plot figures for Chapter 4 of the Project Lands Forest Plan, and black ash

##### Black ash

**The plot record does not support 4.8 percent a year.** Our best estimate of black ash mortality is 0.4 percent a year for 2006 to 2016 (standard error 0.2) and 0.9 percent a year for 2016 to 2026 (standard error 0.3). We recommend that the salvage of the 1,900-acre ash lowland be taken out of the draft plan before Ms. Cunningham signs, since it rests on the 4.8 percent.

The contractor counted living trees as dead. A tree was called dead when no live crown could be seen, and three of the five ash plots were worked on 18 and 19 April 2016, before ash leafs out. On those three plots 40 of 66 ash were called dead. On the two ash plots worked in September, 2 of 42 were.

In October 2026 our crew checked the buds and bark of every ash in the tally. Of the 40 called dead, two were down and truly dead, and 38 were standing. Of the 24 standing trees that could be checked in 2026, 21 were alive. The other three had died by then, but in which period is not known. The remaining 14 were too small and too far from plot center to be in the 2026 tally. Up to 2016 these 17 undecided trees had grown as fast as the ash known to be alive, so we count them as live in 2016. The table shows what happens if that is wrong. The rates are calculated by the contractor’s method, so they can be set beside the 4.8 percent.

Table 1. Black ash mortality, percent of trees per year (standard error)

| **Assumption about the 17 undecided trees**       | **2006 to 2016** | **2016 to 2026** |
|---------------------------------------------------|------------------|------------------|
| Best estimate: all 17 alive in 2016               | 0.4 (0.2)        | 0.9 (0.3)        |
| The three that were dead by 2026 had died by 2016 | 0.7 (0.1)        | 0.4 (0.2)        |
| Upper limit: all 17 had died by 2016              | 2.2 (0.8)        | 0.4 (0.2)        |

**Has ash mortality changed since 2016? The plots cannot show that it has.** The best estimate rises from 0.4 to 0.9 percent, but the rise is within sampling error, and it turns into a fall if three trees died a few years earlier than assumed. The 2016 to 2026 rate rests on 8 deaths among 58 sampled trees on five plots. A visit to plots 4, 14 and 27 to examine the 17 undecided trees would narrow the range. It would not bring back the 4.8 percent.

The crew log records no sign of emerald ash borer on the three ash plots where it mentions looking (4, 14 and 50). Five plots are too few to rule the borer out, and it was confirmed in Duluth in 2015. Cutting ash ahead of the borer would need its own case, based on that risk and not on past mortality.

##### Figures for Chapter 4

Each figure is the simple average of the plots, with the standard error between plots in parentheses. Live trees are 5.0 inches DBH and larger.

Table 2. Live trees at each measurement

|                            | **2006**    | **2016**    | **2026**    |
|----------------------------|-------------|-------------|-------------|
| Trees per acre             | 164.9 (3.1) | 160.7 (4.5) | 135.1 (8.3) |
| Basal area, sq ft per acre | 63.0 (1.9)  | 70.8 (2.8)  | 68.2 (4.1)  |
| Plots                      | 48          | 48          | 47          |

Table 3. Annual natural mortality and harvest removals, per acre per year

|                                      | **2006 to 2016** | **2016 to 2026** |
|--------------------------------------|------------------|------------------|
| Natural mortality, trees             | 2.18 (0.21)      | 3.48 (0.44)      |
| Natural mortality, basal area, sq ft | 0.83 (0.09)      | 1.47 (0.17)      |
| Harvest removals, trees              | 0.56 (0.42)      | 0.57 (0.35)      |
| Harvest removals, basal area, sq ft  | 0.20 (0.15)      | 0.32 (0.19)      |
| Plots                                | 47               | 47               |

**Mortality of all species together has risen,** by 1.3 trees per acre per year (standard error 0.4) on the 46 plots followed through both periods. About a quarter of that is plot 36, which a beaver dam flooded. The crew could not enter it but saw from the dike that every tree was dead, so it counts as a loss of the whole plot. Beaver-felled trees on plot 5 also count as natural mortality.

**Harvest figures are uncertain.** They come from two cut plots in the first period (8 and 29) and three in the second (17, 38 and 41). For harvest volume, use the sale records and not the plots.

**Two plots are missing from some figures.** Plot 23 could not be reached in 2026. The original center of plot 31 was lost in 2016, so its trees cannot be followed from 2006.

Table 4. Mean annual diameter growth of surviving trees, inches per year, weighted by trees per acre (standard error)

| **Species**          | **2006 to 2016**  | **Trees** | **2016 to 2026**  | **Trees** |
|----------------------|-------------------|-----------|-------------------|-----------|
| American basswood    | 0.105 (0.012)     | 21        | 0.119 (0.019)     | 18        |
| Balsam fir           | 0.097 (0.004)     | 175       | 0.091 (0.006)     | 66        |
| Balsam poplar        | 0.206 (0.019)     | 10        | 0.154 (0.040)     | 3         |
| Bigtooth aspen       | 0.135 (0.016)     | 32        | 0.159 (0.022)     | 9         |
| Black ash            | 0.057 (0.005)     | 87        | 0.044 (0.006)     | 49        |
| Black spruce         | 0.063 (0.003)     | 98        | 0.047 (0.006)     | 34        |
| Eastern white pine   | 0.147 (0.029)     | 8         | 0.133 (0.039)     | 6         |
| Jack pine            | 0.086 (0.002)     | 47        | 0.083 (0.010)     | 29        |
| Northern red oak     | 0.134 (0.017)     | 17        | 0.121 (0.043)     | 8         |
| Northern white-cedar | 0.059 (0.004)     | 39        | 0.048 (0.011)     | 11        |
| Paper birch          | 0.070 (0.005)     | 99        | 0.063 (0.011)     | 40        |
| Quaking aspen        | 0.152 (0.006)     | 217       | 0.146 (0.009)     | 100       |
| Red maple            | 0.113 (0.006)     | 72        | 0.112 (0.008)     | 46        |
| Red pine             | 0.146 (0.004)     | 105       | 0.158 (0.015)     | 67        |
| Sugar maple          | 0.093 (0.008)     | 84        | 0.078 (0.009)     | 53        |
| Tamarack             | 0.096 (0.006)     | 38        | 0.099 (0.014)     | 15        |
| White spruce         | 0.132 (0.007)     | 80        | 0.124 (0.019)     | 39        |
| Yellow birch         | 0.072 (0.006)     | 28        | 0.068 (0.014)     | 16        |
| **All species**      | **0.106 (0.004)** | **1,257** | **0.098 (0.005)** | **609**   |

A year of growth here is one growing season. The 23 plots measured in spring 2016 had nine seasons before that visit and eleven after it; the others had ten and ten. Fewer trees appear in the second period because the 2026 tally took trees under 9.0 inches on a smaller plot. Treat figures based on fewer than 10 trees as indicative only.

##### If the figures are questioned

Our 2006 to 2016 losses differ from the contractor’s table for two reasons. Dead calls on ash and tamarack made before leaf-out were corrected, and four re-tagged plots left out of that table were restored by matching tree positions. If all 25 trees whose 2016 status is still undecided had in fact died by then, 2006 to 2016 mortality would be 2.45 trees per acre per year in place of 2.18. Every change and open point is listed in cfi_change_log.xlsx.

## prwp\_cfi.sqlite

[Open the file](output/prwp_cfi.sqlite) · SQLite database, 2.2 MB

**Table: source\_file** (10 rows)

| file\_id | file\_name | cycle | sha256 | description |
|---|---|---|---|---|
| 1 | CFI2006\_TREE.csv | 2006 | f5e50b29fc274d26f97ca8b6897047682bab9f6d490659bad931eb2851f85d52 | 2006 tree file, DBH in tenths of an inch |
| 2 | CFI2006\_PLOT.csv | 2006 | 3427b5f5bc8c5c32fcc82e061f3108520761570ed26c03899949f44902308084 | 2006 plot file |
| 3 | CFI2016\_Contractor\_Data.xlsx | 2016 | 0a4618e08543e3842d0ae357214218fca817da2de8a036cfb65e8e5712171672 | 2016 contractor workbook, DBH in cm, distance in m |
| 4 | CFI2026\_TREE.csv | 2026 | c6ac9d17aff1069cee3f0aad4f8247e03ca026a58057e39b95c3f04bbbd9949f | 2026 tree file |
| 5 | CFI2026\_PLOT.csv | 2026 | 8d48329997588a1b90d7d33d8a297e5396519fe89923c24b0c1f399dee05d48c | 2026 plot file |
| 6 | Harvest\_Closeouts\_2006-2026.xlsx |   | c9d964f1230314d3fee946ac09d435f524fe6e727f21b917661f9c20a3829e3d | Timber sale closeouts |
| 7 | CFI2026\_Crew\_Log.docx | 2026 | 50023d3cbbb4b83f0fc2f4491e2b83cc854ac1322df92cb62541670d1f6e53bc | 2026 crew log, one record per paragraph |
| 8 | CFI2006\_Field\_Procedures.pdf | 2006 | 9ab904ce89e5be1b02128b964ff5faa8700702dd03af90ad77ed7d23064531c9 | 2006 procedures (reference, not loaded as records) |
| 9 | CFI2016\_Remeasurement\_Report.pdf | 2016 | fda3cce084a2984eade5733b87577b16f7fb30b44c11e5525c2998952d87eb36 | 2016 contractor report (reference, not loaded as records) |
| 10 | CFI2026\_Field\_Manual.docx | 2026 | 11505c2ebc591b4b416d1a0c95f7d4f23bd1e32dcfd25bcb96a9904514d0c0d2 | 2026 field manual (reference, not loaded as records) |

**Table: source\_record** (4,916 rows)

| record\_id | file\_id | sheet | row\_no | record\_type | raw\_text |
|---|---|---|---|---|---|
| 1 | 2 |   | 1 | HEADER | PLOT,UNIT,TYPE,MDATE,CREW,SLOPE,ASPECT,REMARK |
| 2 | 2 |   | 2 | PLOT | 1,UP,A,05-OCT-06,JK/RB,1,282, |
| 3 | 2 |   | 3 | PLOT | 2,UP,A,26-OCT-06,JK/RB,5,228, |
| 4 | 2 |   | 4 | PLOT | 3,UP,NH,21-SEP-06,JK/RB,0,, |
| 5 | 2 |   | 5 | PLOT | 4,UP,ASH,26-SEP-06,TF/JK,0,, |
| 6 | 2 |   | 6 | PLOT | 5,UP,A,12-SEP-06,TF/RB,11,87, |
| 7 | 2 |   | 7 | PLOT | 6,UP,SF,13-SEP-06,JK/RB,4,311, |
| 8 | 2 |   | 8 | PLOT | 7,UP,A,14-SEP-06,TF/RB,2,120, |
| 9 | 2 |   | 9 | PLOT | 8,UP,A,02-OCT-06,TF/JK,0,,OLD SKID TRAIL THRU SW QUAD |
| 10 | 2 |   | 10 | PLOT | 9,UP,A,19-OCT-06,JK/RB,11,114, |
| 11 | 2 |   | 11 | PLOT | 10,UP,NH,25-OCT-06,TF/JK,13,128, |
| 12 | 2 |   | 12 | PLOT | 11,UP,A,18-SEP-06,JK/RB,3,140, |
| 13 | 2 |   | 13 | PLOT | 13,UP,LC,12-OCT-06,JK/RB,0,, |
| 14 | 2 |   | 14 | PLOT | 14,UP,ASH,16-OCT-06,TF/RB,0,,WATER 6 IN DEEP NW HALF |
| 15 | 2 |   | 15 | PLOT | 15,OF,SF,11-OCT-06,TF/RB,6,32, |

… (4,901 more rows in the original file)

**Table: source\_field** (50,023 rows)

| record\_id | field\_name | value |
|---|---|---|
| 2 | ASPECT | 282 |
| 2 | CREW | JK/RB |
| 2 | MDATE | 05-OCT-06 |
| 2 | PLOT | 1 |
| 2 | REMARK |   |
| 2 | SLOPE | 1 |
| 2 | TYPE | A |
| 2 | UNIT | UP |
| 3 | ASPECT | 228 |
| 3 | CREW | JK/RB |
| 3 | MDATE | 26-OCT-06 |
| 3 | PLOT | 2 |
| 3 | REMARK |   |
| 3 | SLOPE | 5 |
| 3 | TYPE | A |

… (50,008 more rows in the original file)

**Table: species** (20 rows)

| spcd | common\_name | scientific\_name | note |
|---|---|---|---|
| 12 | Balsam fir | Abies balsamea |   |
| 71 | Tamarack | Larix laricina |   |
| 94 | White spruce | Picea glauca |   |
| 95 | Black spruce | Picea mariana |   |
| 105 | Jack pine | Pinus banksiana |   |
| 125 | Red pine | Pinus resinosa |   |
| 129 | Eastern white pine | Pinus strobus |   |
| 241 | Northern white-cedar | Thuja occidentalis |   |
| 316 | Red maple | Acer rubrum |   |
| 318 | Sugar maple | Acer saccharum |   |
| 371 | Yellow birch | Betula alleghaniensis |   |
| 375 | Paper birch | Betula papyrifera |   |
| 543 | Black ash | Fraxinus nigra |   |
| 544 | Green ash | Fraxinus pennsylvanica | In the 2006 code list; no tree recorded |
| 740 | Cottonwood and poplar spp. | Populus spp. | Used for 2006 ASP (both aspens) where no later record separates the species |

… (5 more rows in the original file)

**Table: species\_source\_code** (54 rows)

| file\_id | source\_code | spcd | note |
|---|---|---|---|
| 1 | ASP | 740 | Both aspens under one code |
| 1 | BA | 543 |   |
| 1 | BAM | 741 |   |
| 1 | BF | 12 |   |
| 1 | BS | 95 |   |
| 1 | BW | 951 |   |
| 1 | GA | 544 |   |
| 1 | JP | 105 |   |
| 1 | PB | 375 |   |
| 1 | RM | 316 |   |
| 1 | RO | 833 |   |
| 1 | RP | 125 |   |
| 1 | SM | 318 |   |
| 1 | TAM | 71 |   |
| 1 | WC | 241 |   |

… (39 more rows in the original file)

**Table: plot\_status** (4 rows)

| code | meaning | live\_known |
|---|---|---|
| M | Measured | 1 |
| NM | Not measured | 0 |
| OB | Not entered. Whole plot seen from the dike, every tree dead; live trees taken as zero | 1 |
| RL | Measured at a new center; original center not used | 1 |

**Table: fate** (5 rows)

| code | meaning |
|---|---|
| CU | Removed by harvest |
| MO | Natural mortality (includes beaver and flooding) |
| NM | Interval not measurable for this plot |
| NS | Outside the sample at the end measurement; fate not known |
| SV | Survived: live at both ends |

**Table: tree\_status** (8 rows)

| code | meaning | is\_live | fate\_code |
|---|---|---|---|
| CU | Cut and removed in a harvest | 0 | CU |
| DD | Dead and down | 0 | MO |
| DN | Dead of natural cause, inferred: no stem recorded, or seen from a distance | 0 | MO |
| DS | Dead, standing | 0 | MO |
| LP | Live, presumed: evidence favours live but the point is unresolved (see change\_log) | 1 | SV |
| LV | Live | 1 | SV |
| NM | Plot, or plot center, not measured; fate not known | 0 | NS |
| NT | Not in the tally of this measurement; fate not recorded | 0 | NS |

**Table: source\_status\_code** (11 rows)

| file\_id | source\_code | source\_meaning | status\_code |
|---|---|---|---|
| 1 | 1 | Live | LV |
| 1 | 2 | Live cull: rotten or too rough. A live tree | LV |
| 1 | 3 | Dead, standing | DS |
| 3 | 1 | Live | LV |
| 3 | 2 | Dead; DBH blank if down | DS |
| 3 | 3 | Removed by cutting | CU |
| 4 | DD | Dead and down | DD |
| 4 | DS | Dead, standing | DS |
| 4 | LV | Live | LV |
| 4 | NF | Not found. Settled tree by tree, see change\_log | DN |
| 4 | ST | Stump only. Held as CU where a closeout shows a harvest, as DN (beaver) on plot 5 | CU |

**Table: agent** (5 rows)

| code | meaning |
|---|---|
| BEAV | Felled by beaver |
| FLOOD | Flooded by beaver dam |
| HARV | Timber harvest, confirmed by closeout |
| UNK | Natural, cause not recorded |
| WIND | Blowdown |

**Table: value\_basis** (13 rows)

| code | meaning |
|---|---|
| AG | All records agree |
| CK | Check cruise value used in place of crew value |
| CV | As recorded, converted from centimeters |
| DG | Keying error corrected from the other measurements of the same tree |
| GN | Recorded to genus only |
| IN | Inferred from other records |
| IP | Interpolated between 2006 and 2026 by growing seasons |
| LR | Records disagree; leaf-on 2026 call taken over 2016 |
| ME | As recorded in the field |
| MJ | Records disagree; majority of three taken |
| PR | Projected from 2006 by the mean growth of the species |
| RC | Field call corrected on later evidence |
| UN | Recorded in inches in a centimeter column |

**Table: crown\_class** (4 rows)

| code | meaning |
|---|---|
| 1 | Dominant |
| 2 | Codominant |
| 3 | Intermediate |
| 4 | Overtopped (2006: suppressed) |

**Table: cover\_type** (8 rows)

| code | meaning |
|---|---|
| A | Aspen |
| ASH | Black ash |
| JP | Jack pine |
| LC | Lowland conifer |
| NH | Northern hardwoods |
| RP | Red pine |
| SF | Spruce-fir |
| T | Tamarack |

**Table: mgmt\_unit** (4 rows)

| code | meaning |
|---|---|
| BR | Boulder Reservoir |
| OF | Otter Flowage |
| PN | Pine Lake |
| UP | Upper Partridge |

**Table: record\_role** (3 rows)

| code | meaning |
|---|---|
| CHECK | Check cruise record, not used in estimates |
| NOTFOUND | Old tag closed NF; the tree was recorded under a new tag |
| PRIMARY | Record of the measurement |

**Table: change\_class** (4 rows)

| code | meaning |
|---|---|
| CORRECTION | A received value was wrong and has been replaced |
| INFERRED | A value with no direct record, supplied from evidence |
| RULE | A conversion or estimation rule applied to many records |
| UNRESOLVED | The files do not settle the point; a working value is held |

**Table: tally\_design** (2 rows)

| design\_id | name | description |
|---|---|---|
| 1 | Full plot 5.0+ | 1/5 acre, all trees 5.0 in and larger. 2016 also recorded trees of 10.0 to 12.6 cm; these are held but carry no weight |
| 2 | Nested 2026 | 9.0 in and larger on 1/5 acre; 5.0 to 8.9 in on the inner 1/20 acre |

**Table: tally\_rule** (3 rows)

| design\_id | dbh\_min\_in | dbh\_below\_in | radius\_ft | plot\_area\_ac | tpa |
|---|---|---|---|---|---|
| 1 | 5 | 999 | 52.7 | 0.2 | 5 |
| 2 | 5 | 9 | 26.3 | 0.05 | 20 |
| 2 | 9 | 999 | 52.7 | 0.2 | 5 |

**Table: cycle** (3 rows)

| cycle | prev\_cycle | design\_id | note |
|---|---|---|---|
| 2006 |   | 1 | Company crew, 11 Sep to 1 Nov 2006 |
| 2016 | 2006 | 1 | Contractor, two campaigns: 18 Apr to 11 May and 20 Sep to 18 Oct 2016 |
| 2026 | 2016 | 2 | Company crew, 8 Sep to 22 Oct 2026; check cruise 27 to 29 Oct |

**Table: plot** (48 rows)

| plot\_no | unit\_code | cover\_2006 | note |
|---|---|---|---|
| 1 | UP | A |   |
| 2 | UP | A |   |
| 3 | UP | NH |   |
| 4 | UP | ASH |   |
| 5 | UP | A |   |
| 6 | UP | SF |   |
| 7 | UP | A |   |
| 8 | UP | A | OLD SKID TRAIL THRU SW QUAD |
| 9 | UP | A |   |
| 10 | UP | NH |   |
| 11 | UP | A |   |
| 13 | UP | LC |   |
| 14 | UP | ASH | WATER 6 IN DEEP NW HALF |
| 15 | OF | SF |   |
| 16 | OF | RP |   |

… (33 more rows in the original file)
