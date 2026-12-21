# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HT\_rule\_tables\_v29-v32.xlsx

[Open the file](inputs/HT_rule_tables_v29-v32.xlsx) · Excel workbook, 16 KB

**Sheet: Version log**

| HemaTrace component modification rule tables - controlled export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exported from change control 18 JUN 2026, L. Li. Column meanings: RS-HT-07 section 5.2. |   |   |   |   |   |   |
| Version | Import file | Effective from (00:00 Central) | Change request | Change note | Requested by | Loaded PROD |
| 29 | RT-029.xml | 2025-08-04 | CR-2108 | AS-5 lines added | S. Yoshida | 2025-08-01 |
| 30 | RT-030.xml | 2026-01-12 | CR-2176 | Description text, platelet lines | S. Yoshida | 2026-01-09 |
| 31 | RT-031.xml | 2026-04-06 | CR-2217 | PF24 lines added, CPDA-1 lines re-keyed | S. Yoshida | 2026-04-03 |
| 32 | RT-032.xml | 2026-06-15 | CR-2304 | Line maintenance | S. Yoshida | 2026-06-12 |

**Sheet: v29**

| Row | Process | Source code | Target code | Target description | Basis | Offset | Unit | Cap to current exp | Precision | Active |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | IRR | A0110 | A0111 | RED BLOOD CELLS AS-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 11 | WASH | A0110 | A0510 | RED BLOOD CELLS AS-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 12 | IRR | A0510 | A0511 | RED BLOOD CELLS AS-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 13 | WASH | A0111 | A0511 | RED BLOOD CELLS AS-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 14 | IRR | A0112 | A0113 | RED BLOOD CELLS AS-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 15 | WASH | A0112 | A0512 | RED BLOOD CELLS AS-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 16 | IRR | A0512 | A0513 | RED BLOOD CELLS AS-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 17 | WASH | A0113 | A0513 | RED BLOOD CELLS AS-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 18 | IRR | A0120 | A0121 | RED BLOOD CELLS AS-3 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 19 | WASH | A0120 | A0520 | RED BLOOD CELLS AS-3 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 20 | IRR | A0520 | A0521 | RED BLOOD CELLS AS-3 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 21 | WASH | A0121 | A0521 | RED BLOOD CELLS AS-3 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 22 | IRR | A0122 | A0123 | RED BLOOD CELLS AS-3 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 23 | WASH | A0122 | A0522 | RED BLOOD CELLS AS-3 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 24 | IRR | A0522 | A0523 | RED BLOOD CELLS AS-3 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 25 | WASH | A0123 | A0523 | RED BLOOD CELLS AS-3 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 26 | IRR | A0130 | A0131 | RED BLOOD CELLS AS-5 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 27 | WASH | A0130 | A0530 | RED BLOOD CELLS AS-5 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 28 | IRR | A0530 | A0531 | RED BLOOD CELLS AS-5 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 29 | WASH | A0131 | A0531 | RED BLOOD CELLS AS-5 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 30 | IRR | A0132 | A0133 | RED BLOOD CELLS AS-5 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 31 | WASH | A0132 | A0532 | RED BLOOD CELLS AS-5 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 32 | IRR | A0532 | A0533 | RED BLOOD CELLS AS-5 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 33 | WASH | A0133 | A0533 | RED BLOOD CELLS AS-5 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 34 | IRR | A0210 | A0211 | RED BLOOD CELLS CPDA-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 35 | WASH | A0210 | A0610 | RED BLOOD CELLS CPDA-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 36 | IRR | A0610 | A0611 | RED BLOOD CELLS CPDA-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 37 | WASH | A0211 | A0611 | RED BLOOD CELLS CPDA-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 38 | IRR | A0212 | A0213 | RED BLOOD CELLS CPDA-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 39 | WASH | A0212 | A0612 | RED BLOOD CELLS CPDA-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 40 | IRR | A0612 | A0613 | RED BLOOD CELLS CPDA-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 41 | WASH | A0213 | A0613 | RED BLOOD CELLS CPDA-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 42 | IRR | A0310 | A0311 | PLATELETS APH IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 43 | IRR | A0312 | A0313 | PLATELETS APH LR IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 44 | THAW | A0410 | A0411 | FRESH FROZEN PLASMA THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 45 | CONVERT | A0411 | A0412 | THAWED PLASMA (FROM FFP) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |

**Sheet: v30**

| Row | Process | Source code | Target code | Target description | Basis | Offset | Unit | Cap to current exp | Precision | Active |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | IRR | A0110 | A0111 | RED BLOOD CELLS AS-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 11 | WASH | A0110 | A0510 | RED BLOOD CELLS AS-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 12 | IRR | A0510 | A0511 | RED BLOOD CELLS AS-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 13 | WASH | A0111 | A0511 | RED BLOOD CELLS AS-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 14 | IRR | A0112 | A0113 | RED BLOOD CELLS AS-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 15 | WASH | A0112 | A0512 | RED BLOOD CELLS AS-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 16 | IRR | A0512 | A0513 | RED BLOOD CELLS AS-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 17 | WASH | A0113 | A0513 | RED BLOOD CELLS AS-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 18 | IRR | A0120 | A0121 | RED BLOOD CELLS AS-3 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 19 | WASH | A0120 | A0520 | RED BLOOD CELLS AS-3 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 20 | IRR | A0520 | A0521 | RED BLOOD CELLS AS-3 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 21 | WASH | A0121 | A0521 | RED BLOOD CELLS AS-3 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 22 | IRR | A0122 | A0123 | RED BLOOD CELLS AS-3 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 23 | WASH | A0122 | A0522 | RED BLOOD CELLS AS-3 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 24 | IRR | A0522 | A0523 | RED BLOOD CELLS AS-3 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 25 | WASH | A0123 | A0523 | RED BLOOD CELLS AS-3 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 26 | IRR | A0130 | A0131 | RED BLOOD CELLS AS-5 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 27 | WASH | A0130 | A0530 | RED BLOOD CELLS AS-5 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 28 | IRR | A0530 | A0531 | RED BLOOD CELLS AS-5 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 29 | WASH | A0131 | A0531 | RED BLOOD CELLS AS-5 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 30 | IRR | A0132 | A0133 | RED BLOOD CELLS AS-5 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 31 | WASH | A0132 | A0532 | RED BLOOD CELLS AS-5 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 32 | IRR | A0532 | A0533 | RED BLOOD CELLS AS-5 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 33 | WASH | A0133 | A0533 | RED BLOOD CELLS AS-5 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 34 | IRR | A0210 | A0211 | RED BLOOD CELLS CPDA-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 35 | WASH | A0210 | A0610 | RED BLOOD CELLS CPDA-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 36 | IRR | A0610 | A0611 | RED BLOOD CELLS CPDA-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 37 | WASH | A0211 | A0611 | RED BLOOD CELLS CPDA-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 38 | IRR | A0212 | A0213 | RED BLOOD CELLS CPDA-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 39 | WASH | A0212 | A0612 | RED BLOOD CELLS CPDA-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 40 | IRR | A0612 | A0613 | RED BLOOD CELLS CPDA-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 41 | WASH | A0213 | A0613 | RED BLOOD CELLS CPDA-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 42 | IRR | A0310 | A0311 | PLATELETS APHERESIS IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 43 | IRR | A0312 | A0313 | PLATELETS APHERESIS LR IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 44 | THAW | A0410 | A0411 | FRESH FROZEN PLASMA THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 45 | CONVERT | A0411 | A0412 | THAWED PLASMA (FROM FFP) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |

**Sheet: v31**

| Row | Process | Source code | Target code | Target description | Basis | Offset | Unit | Cap to current exp | Precision | Active |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | IRR | A0110 | A0111 | RED BLOOD CELLS AS-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 11 | WASH | A0110 | A0510 | RED BLOOD CELLS AS-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 12 | IRR | A0510 | A0511 | RED BLOOD CELLS AS-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 13 | WASH | A0111 | A0511 | RED BLOOD CELLS AS-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 14 | IRR | A0112 | A0113 | RED BLOOD CELLS AS-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 15 | WASH | A0112 | A0512 | RED BLOOD CELLS AS-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 16 | IRR | A0512 | A0513 | RED BLOOD CELLS AS-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 17 | WASH | A0113 | A0513 | RED BLOOD CELLS AS-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 18 | IRR | A0120 | A0121 | RED BLOOD CELLS AS-3 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 19 | WASH | A0120 | A0520 | RED BLOOD CELLS AS-3 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 20 | IRR | A0520 | A0521 | RED BLOOD CELLS AS-3 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 21 | WASH | A0121 | A0521 | RED BLOOD CELLS AS-3 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 22 | IRR | A0122 | A0123 | RED BLOOD CELLS AS-3 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 23 | WASH | A0122 | A0522 | RED BLOOD CELLS AS-3 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 24 | IRR | A0522 | A0523 | RED BLOOD CELLS AS-3 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 25 | WASH | A0123 | A0523 | RED BLOOD CELLS AS-3 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 26 | IRR | A0130 | A0131 | RED BLOOD CELLS AS-5 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 27 | WASH | A0130 | A0530 | RED BLOOD CELLS AS-5 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 28 | IRR | A0530 | A0531 | RED BLOOD CELLS AS-5 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 29 | WASH | A0131 | A0531 | RED BLOOD CELLS AS-5 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 30 | IRR | A0132 | A0133 | RED BLOOD CELLS AS-5 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 31 | WASH | A0132 | A0532 | RED BLOOD CELLS AS-5 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 32 | IRR | A0532 | A0533 | RED BLOOD CELLS AS-5 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 33 | WASH | A0133 | A0533 | RED BLOOD CELLS AS-5 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 34 | IRR | A0210 | A0211 | RED BLOOD CELLS CPDA-1 IRRADIATED | START\_DATE | 28 | DAY | N | DAY | Y |
| 35 | WASH | A0210 | A0610 | RED BLOOD CELLS CPDA-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 36 | IRR | A0610 | A0611 | RED BLOOD CELLS CPDA-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 37 | WASH | A0211 | A0611 | RED BLOOD CELLS CPDA-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 38 | IRR | A0212 | A0213 | RED BLOOD CELLS CPDA-1 LR IRRADIATED | START\_DATE | 28 | DAY | N | DAY | Y |
| 39 | WASH | A0212 | A0612 | RED BLOOD CELLS CPDA-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 40 | IRR | A0612 | A0613 | RED BLOOD CELLS CPDA-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 41 | WASH | A0213 | A0613 | RED BLOOD CELLS CPDA-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 42 | IRR | A0310 | A0311 | PLATELETS APHERESIS IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 43 | IRR | A0312 | A0313 | PLATELETS APHERESIS LR IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 44 | THAW | A0410 | A0411 | FRESH FROZEN PLASMA THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 45 | CONVERT | A0411 | A0412 | THAWED PLASMA (FROM FFP) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |
| 46 | THAW | A0420 | A0421 | PLASMA FROZEN &lt;24H THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 47 | CONVERT | A0421 | A0422 | THAWED PLASMA (FROM PF24) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |

**Sheet: v32**

| Row | Process | Source code | Target code | Target description | Basis | Offset | Unit | Cap to current exp | Precision | Active |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | IRR | A0110 | A0111 | RED BLOOD CELLS AS-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 11 | WASH | A0110 | A0510 | RED BLOOD CELLS AS-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 12 | IRR | A0510 | A0511 | RED BLOOD CELLS AS-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 13 | WASH | A0111 | A0511 | RED BLOOD CELLS AS-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 14 | IRR | A0112 | A0113 | RED BLOOD CELLS AS-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 15 | WASH | A0112 | A0512 | RED BLOOD CELLS AS-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 16 | IRR | A0512 | A0513 | RED BLOOD CELLS AS-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 17 | WASH | A0113 | A0513 | RED BLOOD CELLS AS-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 18 | IRR | A0120 | A0121 | RED BLOOD CELLS AS-3 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 19 | WASH | A0120 | A0520 | RED BLOOD CELLS AS-3 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 20 | IRR | A0520 | A0521 | RED BLOOD CELLS AS-3 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 21 | WASH | A0121 | A0521 | RED BLOOD CELLS AS-3 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 22 | IRR | A0122 | A0123 | RED BLOOD CELLS AS-3 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 23 | WASH | A0122 | A0522 | RED BLOOD CELLS AS-3 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 24 | IRR | A0522 | A0523 | RED BLOOD CELLS AS-3 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 25 | WASH | A0123 | A0523 | RED BLOOD CELLS AS-3 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 26 | IRR | A0130 | A0131 | RED BLOOD CELLS AS-5 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 27 | WASH | A0130 | A0530 | RED BLOOD CELLS AS-5 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 28 | IRR | A0530 | A0531 | RED BLOOD CELLS AS-5 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 29 | WASH | A0131 | A0531 | RED BLOOD CELLS AS-5 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 30 | IRR | A0132 | A0133 | RED BLOOD CELLS AS-5 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 31 | WASH | A0132 | A0532 | RED BLOOD CELLS AS-5 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 32 | IRR | A0532 | A0533 | RED BLOOD CELLS AS-5 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 33 | WASH | A0133 | A0533 | RED BLOOD CELLS AS-5 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 34 | IRR | A0210 | A0211 | RED BLOOD CELLS CPDA-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 35 | WASH | A0210 | A0610 | RED BLOOD CELLS CPDA-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 36 | IRR | A0610 | A0611 | RED BLOOD CELLS CPDA-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 37 | WASH | A0211 | A0611 | RED BLOOD CELLS CPDA-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 38 | IRR | A0212 | A0213 | RED BLOOD CELLS CPDA-1 LR IRRADIATED | START\_DATE | 28 | DAY | N | DAY | Y |
| 39 | WASH | A0212 | A0612 | RED BLOOD CELLS CPDA-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 40 | IRR | A0612 | A0613 | RED BLOOD CELLS CPDA-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |
| 41 | WASH | A0213 | A0613 | RED BLOOD CELLS CPDA-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |
| 42 | IRR | A0310 | A0311 | PLATELETS APHERESIS IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 43 | IRR | A0312 | A0313 | PLATELETS APHERESIS LR IRRADIATED | NONE | 0 | - | Y | DAY | Y |
| 44 | THAW | A0410 | A0411 | FRESH FROZEN PLASMA THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 45 | CONVERT | A0411 | A0412 | THAWED PLASMA (FROM FFP) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |
| 46 | THAW | A0420 | A0421 | PLASMA FROZEN &lt;24H THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |
| 47 | CONVERT | A0421 | A0422 | THAWED PLASMA (FROM PF24) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |

## HemaTrace\_7.4\_UserGuide\_ch9.pdf

[Open the file](inputs/HemaTrace_7.4_UserGuide_ch9.pdf) · PDF, 243 KB

```
--- page 1 of 3 ---
HemaTrace 7.4 User Guide
Chapter 9: Component Modification
Larkfield Systems. Issue 7.4-C, May 2026. Screens show sample data.
9.1 Signing on
Screen SG-001. Enter user ID and password, then pick the facility. The list shows only the facilities your account is
enabled for. The facility you pick sets the local time used on every screen and decides which units you can work on.
To change facility, sign off and sign on again.
The status bar at the foot of every screen shows your user ID, the facility, the build and the application time with
seconds. Application time keeps running while a screen is open.
9.2 Checking the system
Help > About (AB-010) shows the build, database snapshot ID, facility, time zone, each rule table version loaded
with its effective date, the version in effect at application time, and whether the validation clock is on. Print gives a
one-page PDF.
Admin > Rule Tables (RT-300) lists every row of a chosen version. Users without the CONFIG role can view and
export it (CSV) but not import. A table is imported from a file by a CONFIG user. A table with a past effective date is
accepted and comes into use at once for start times on or after that date.
Inquiry > Unit (IN-050) shows one unit: product code, facility, collected, current expiration, status, reservation and
modification history. It changes nothing.
9.3 Modifying a component
Screen CM-100, menu Components > Modify. Needs the TECH or ADMIN role.
Figure 9-1. Modify Component after Calculate
HemaTrace 7.4 User Guide    Issue 7.4-C
Page 1 of 3
Chapter 9: Component Modification

--- page 2 of 3 ---
1.  Pick the Process.
2.  Scan or key the DIN. When keying, type the 13 characters and then the check character printed in the box
beside the DIN. The flag characters are not typed.
3.  Scan or key the Product code now on the unit.
4.  Start date / time fills with the application time at the moment the DIN is accepted. Type over it if the process
began earlier.
5.  Press Calculate. The right-hand panel fills. Nothing is written yet and Calculate may be pressed as often as you
like.
6.  Press Save. The system makes its checks against application time at this moment. If it refuses, the number and
text appear in Message and the unit is not changed. If it accepts, CM-120 opens.
Cancel clears the screen. A cancelled entry is not recorded.
A saved modification cannot be undone. The source product takes status MODIFIED and cannot be modified again.
The new product exists under the same DIN with the target code.
9.4 Label and second-person check
Screen CM-120 opens after Save.
Figure 9-2. Label and Verify, waiting for the second user
1.  Press Print. The preview shows the label text. Expiration data is the content of the expiration bar code as it will
be read by a scanner.
2.  The second user enters their own user ID and password in Verifying user and Password, scans the expiration
bar code on the new label and presses Verify.
3.  Unit status changes from PENDING VERIFY to AVAILABLE. If verification is refused, the number and text
appear in Message and the status stays PENDING VERIFY. Another user can then verify.
The line at the foot of the label gives the printer name and the print time. The print time comes from the print server.
Sites can exempt roles from the second-person check in the site settings file (verify_bypass_if_user_holds).
When a user holding a listed role presses Save, the label prints and the unit is released without a second sign-on,
HemaTrace 7.4 User Guide    Issue 7.4-C
Page 2 of 3
Chapter 9: Component Modification

--- page 3 of 3 ---
whatever other roles the user holds.
9.5 Thaw and convert
Process THAW is used on a frozen plasma component and gives the thawed product code. Process CONVERT is
used on a thawed component that is being kept as Thawed Plasma. For CONVERT the Calculation panel also
shows Original thaw.
9.6 Audit trail
Screen AU-200, menu Reports > Audit Trail. Filter by DIN, user or date. Each posted or refused modification is one
line: server time (UTC), application time, user, process, DIN, source and target code, start time, current and new
expiration, rule version and row, message number. Export writes PDF or CSV. The screen has no edit or delete
control.
9.7 Validation clock
Non-production systems only. A system administrator can set application time to a chosen date and time. While the
validation clock is on, the status bar clock is followed by [V] and AB-010 shows the value it was set to and when. All
expiration and start time checks use application time. Server time and the print server are not affected.
9.8 Product codes used in the figures
Code
Product
A0120
Red Blood Cells AS-3
A0121
Red Blood Cells AS-3 Irradiated
HemaTrace 7.4 User Guide    Issue 7.4-C
Page 3 of 3
Chapter 9: Component Modification
```

## IA-2026-017\_Observation\_3.docx

[Open the file](inputs/IA-2026-017_Observation_3.docx) · Word document, 38 KB

#### Internal audit IA-2026-017: Observation 3

| Audit        | HemaTrace validation records, January to June 2026 |
|--------------|----------------------------------------------------|
| Auditor      | Betty Kaplan, Senior Internal Auditor              |
| Issued       | 17 JUN 2026                                        |
| To           | Astrid Tucker, Software Quality and Validation     |
| Copy         | Walter Davis, Quality and Regulatory Affairs       |
| Response due | 17 JUL 2026                                        |
| Grade        | Major                                              |

##### What we looked at

TP-0118 Rev B and its three execution records: EX-25-0412 (R. Hall, 13 NOV 2025), EX-26-0097 (L. Duncan, 07 MAR 2026) and EX-26-0188 (K. Fields, 20 MAY 2026). Larry Li supplied the matching application log lines.

##### What we found

The same procedure gave 6 of 6 passed, 2 of 6 passed, and 6 of 6 passed. Nobody could tell us why. No defect was raised for the March failures and the March record has not been reviewed. The other two records were reviewed and accepted.

The procedure does not meet SOP-QA-014 sections 4.3, 4.4, 4.5, 4.8, 4.10, 5.2, 5.3 or 5.4. It names no units, no accounts and no inputs. The expected results are phrases.

With a full pass on either side of it, the March execution looks like a problem with that run rather than with the software. We have not been able to confirm this. If it is so, the March record should be annotated and closed.

##### What we need

1.  A revision of TP-0118 that meets SOP-QA-014.

2.  Two executions of the new revision by different analysts, with matching results.

3.  A written explanation of the three earlier results, test by test where they differ, stating which results can be relied on.

The AABB assessment window opens 01 SEP 2026. This observation has to be closed before then.

## PROD\_config\_export\_2026-06-19.json

[Open the file](inputs/PROD_config_export_2026-06-19.json) · JSON data, 2 KB

```
{
  "export": {
    "environment": "PROD",
    "exported_at_utc": "2026-06-19T13:52:09Z",
    "exported_by": "lli",
    "snapshot_id": null,
    "snapshot_taken_local": null
  },
  "application": {
    "name": "HemaTrace",
    "build": "7.4.1",
    "build_installed": "2025-12-08",
    "host": "crprdht01"
  },
  "settings_file": {
    "path": "D:\\HemaTrace\\conf\\site-settings.json",
    "session_idle_minutes": 10,
    "password_min_length": 12,
    "vclock_enabled": false,
    "verify_required": true,
    "verify_bypass_if_user_holds": [],
    "manual_din_entry": true,
    "manual_din_check_character": true,
    "label_expiration_structure": "005",
    "label_overprint": "",
    "audit_export_format": [
      "PDF",
      "CSV"
    ]
  },
  "database": {
    "facilities": [
      {
        "code": 110,
        "name": "Cedar Rapids Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-CR-01"
      },
      {
        "code": 120,
        "name": "Dubuque Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-DB-01"
      },
      {
        "code": 130,
        "name": "Moline Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-ML-01"
      }
    ],
    "rule_tables_loaded": [
      {
        "version": 29,
        "effective": "2025-08-04"
      },
      {
        "version": 30,
        "effective": "2026-01-12"
      },
      {
        "version": 31,
        "effective": "2026-04-06"
      },
      {
        "version": 32,
        "effective": "2026-06-15"
      }
    ],
    "active_products": [
      "A0110",
      "A0112",
      "A0120",
      "A0122",
      "A0130",
      "A0132",
      "A0210",
      "A0212",
      "A0310",
      "A0312",
      "A0410",
      "A0420"
    ],
    "role_definitions": {
      "TECH": [
        "CM-100",
        "CM-120",
        "IN-050",
        "AU-200 view",
        "RT-300 view"
      ],
      "VERIFY": [
        "CM-120 verify",
        "IN-050",
        "AU-200 view"
      ],
      "ADMIN": [
        "CM-100",
        "CM-120",
        "IN-050",
        "AU-200 view",
        "RT-300 view",
        "US-400"
      ],
      "CONFIG": [
        "RT-300 import",
        "US-400"
      ]
    },
    "users": "withheld from export (41 accounts)"
  }
}
```

## RE\_VAL\_for\_TP-0118\_July\_7\_and\_9.eml

[Open the file](inputs/RE_VAL_for_TP-0118_July_7_and_9.eml) · email, 3 KB

```
From: Larry Li <larry.li@cedarprairieblood.org>
To: Astrid Tucker <astrid.tucker@cedarprairieblood.org>
Cc: Thuy Stewart <thuy.stewart@cedarprairieblood.org>
Date: Fri, 19 Jun 2026 14:26:08 -0500
Subject: RE: VAL for TP-0118, July 7 and 9

Astrid, Thuy,

You have VAL 08:00 to 12:00 on Tuesday July 7 and the same on Thursday July 9. Nobody else on it in those hours. At 12:00 it goes back to the ELR interface project both days, and they have it all of Wednesday. I can't stretch either end. ELR also owns the units marked ELR on the unit list, please leave those alone.

How it works, since you asked:

Refresh. Runs every night at 02:00, finished by 02:50. It puts the whole database back to GOLD-2026-06-12: units, accounts and roles, facility table, rule tables, audit trail, the lot. The site settings file is not in the database so it stays as it is. Same with the build, 7.4.2 went on June 17 and stays on. I can run a refresh by hand but it is the same 50 minutes and nobody can be signed on. I can't cut a new gold copy before July 31, ELR has hard-coded half their tests to this one.

Validation clock. I give it a date and time, Central, and HemaTrace takes that as application time and runs on from there at normal speed. There is no way to freeze it. Each setting takes 15 minutes from when you ask to when people can sign on again, because the services restart and everybody is thrown off. It only goes forward. It will not take a time earlier than the latest application time already in the database, and everything that writes a record counts: a sign-on, a table import, an account change, a saved unit. Straight after a refresh the latest entry is 12 JUN 2026 04:10. If the clock is off, application time is just today's date.

It does not touch the label print service or the audit server stamp. Those are on the real clock.

I'm in at 07:00 both days, so I can have the first setting done, and any imports or account changes, before you start at 08:00. Those are a couple of minutes each once the system is up. Rule table files are all in \\crvalfs01\ruletables, RT-029 through RT-032. During the morning I'm at my desk. Message me when you want the clock moved.

One thing. I do what the procedure says, in the order it says, and I sign for it. I don't fill in gaps. If it isn't in there it doesn't get done.

Config exports for VAL and PROD from this morning are in the folder with the unit list and the rule table versions.

Larry


-----Original Message-----
From: Astrid Tucker
Sent: Thursday, June 18, 2026 4:51 PM
To: Larry Li
Cc: Thuy Stewart
Subject: VAL for TP-0118, July 7 and 9

Larry,
I need VAL twice for TP-0118 Rev C. Kevin on Tuesday July 7, Linda on Thursday July 9. Full day each if you can. Also tell Thuy how the refresh and the clock work, she hasn't had to use the clock before. And send her current config, both sides.
Astrid
```

## RS-HT-07\_r6\_Component\_Modification.pdf

[Open the file](inputs/RS-HT-07_r6_Component_Modification.pdf) · PDF, 65 KB

```
--- page 1 of 4 ---
Requirements Specification
RS-HT-07 Component Modification and Expiration
Document
RS-HT-07
Revision
6
Effective
01 DEC 2025
System
HemaTrace 7.4 blood establishment computer system (Larkfield Systems)
Process owner
Sara Yoshida, Component Laboratory
Quality approval
Walter Davis, Director of Quality and Regulatory Affairs
1. Purpose
This document states what HemaTrace shall do when a blood component is modified: irradiated, washed, thawed
or converted. It covers the product code given to the modified component, the expiration date and time, the label,
the second-person check and the audit trail. It does not cover collection, testing, pooling, division, shipping or issue.
Pooling and division are in RS-HT-08.
2. Where it applies
All component laboratories of Cedar Prairie Blood Services: Cedar Rapids (110), Dubuque (120) and Moline (130).
Donor centers do not modify components.
3. Terms
Term
Meaning
Application time
The current date and time as HemaTrace holds it, shown in the status bar in the local time of the
signed-on facility.
Server time
The operating system clock of the HemaTrace server, held in UTC.
Current expiration
The expiration held for the unit immediately before the modification.
New expiration
The expiration calculated by the modification and printed on the new label.
Start time
Date and time the modification began, entered by the user, facility local time.
Original thaw
The start time of the THAW modification from which a thawed plasma component derives.
Modification
A posted change of product code by process IRR (irradiate), WASH, THAW or CONVERT.
Refused
The modification is not saved, the unit is left as it was, and a numbered message is shown.
Rule table
The versioned table of allowed modifications and their expiration arithmetic, section 5.2.
RS-HT-07 Rev 6    Effective 01 DEC 2025
Page 1 of 4
Cedar Prairie Blood Services    Controlled document

--- page 2 of 4 ---
4. Requirements
4.1 Eligibility
ID
Requirement
MOD-010
A unit may be modified only if its status is AVAILABLE and it is held at the facility to which the user is signed on.
Otherwise refuse, HT-2411.
MOD-011
The target product code shall be taken from the rule table row for the process and source product code. If there
is no active row, refuse, HT-2414.
MOD-030
A unit remains usable through the whole of the minute shown as its current expiration. If application time is later
than that minute when Save is pressed, refuse, HT-2417.
4.2 Dates and rule versions
ID
Requirement
MOD-012
Calendar-day arithmetic shall use the local date at the facility performing the modification. The local date of the
start time is day 0.
MOD-013
The rule table version applied shall be the one with the latest effective date on or before the local date of the
start time. The version and row used shall be written to the audit entry.
MOD-031
The start time may not be later than application time (refuse, HT-2421) and may not be more than 12 hours 00
minutes before application time (refuse, HT-2422). The comparison is made when Save is pressed, to the
minute, ignoring seconds.
4.3 Expiration
ID
Requirement
MOD-020
Irradiated red cells of every type: the new expiration is 23:59 on day 28, or the current expiration if that is earlier.
MOD-021
Irradiated platelets: the current expiration is unchanged.
MOD-022
Washed red cells of every type: the new expiration is 24 hours after the start time, to the minute, or the current
expiration if that is earlier. 24 hours means 1,440 elapsed minutes.
MOD-023
Thawed plasma components: the new expiration is 24 hours (1,440 elapsed minutes) after the start time, to the
minute. The frozen expiration no longer applies.
MOD-024
Conversion of a thawed component to Thawed Plasma: the new expiration is 120 hours (7,200 elapsed
minutes) after the original thaw, whatever the start time of the conversion. Conversion is allowed only while the
thawed component is unexpired.
MOD-025
Where a unit is modified more than once, each calculation starts from the current expiration. No modification
shall give a later expiration than the current one, except as stated in MOD-023 and MOD-024.
4.4 Label
ID
Requirement
MOD-040
The new label shall carry the new expiration as ISBT 128 data structure 005, in the form given in section 5.1.
MOD-041
The eye-readable expiration on the label shall be in the form DD MMM YYYY HH:MM, 24-hour clock, month in
capitals. It shall agree with the bar code.
RS-HT-07 Rev 6    Effective 01 DEC 2025
Page 2 of 4
Cedar Prairie Blood Services    Controlled document

--- page 3 of 4 ---
4.5 Second-person check
ID
Requirement
MOD-050
After Save, the unit shall not become AVAILABLE under its new product code until a second user has signed on
at the label screen and verified the label. A user who does not hold the VERIFY role is refused, HT-2430. The
user who saved the modification is refused, HT-2431. The role is checked first. In production no role is exempt.
4.6 Audit trail
ID
Requirement
MOD-060
Every posted and every refused modification shall write one audit entry holding: user ID, server time, application
time, DIN, process, source and target product codes, start time, current and new expiration, rule table version
and row, and the message number if refused.
MOD-061
No role shall be able to change or delete an audit entry.
Order of checks. At Save the system checks MOD-010, MOD-011, MOD-030 and MOD-031 in that order and stops
at the first refusal.
5. Data
5.1 Expiration bar code
ISBT 128 data structure 005 is encoded &>cyyjjjhhmm where c is the century (0 for 2000 to 2099), yy the year, jjj
the ordinal day of the year (001 to 366) and hhmm the time. An expiration of 30 NOV 2025 23:59 is encoded
&>0253342359.
5.2 Rule table columns
Column
Meaning
Row
Row number within the version
Process
IRR, WASH, THAW or CONVERT
Source code / Target code
Product code before and after. Codes in HemaTrace are locally assigned codes in the A-series.
Basis
START_DATE: count days from the local date of the start time. START_TIME: count minutes
from the start time. ORIG_THAW: count minutes from the original thaw. NONE: keep the current
expiration.
Offset / Unit
Number of days (DAY) or minutes (MIN) added to the basis
Cap to current exp
Y: if the calculated expiration is later than the current expiration, use the current expiration. N:
use the calculated expiration.
Precision
DAY: time part set to 23:59. MIN: kept to the minute
Active
Y: row is used. N: row is ignored.
5.3 Shelf life at labeling
Set when the unit is first labeled, before any modification. The expiration is 23:59 on the last day, with the collection
date as day 0.
Component
Days
Red cells, AS-1, AS-3 or AS-5
42
Red cells, CPDA-1
35
Platelets, apheresis
5
RS-HT-07 Rev 6    Effective 01 DEC 2025
Page 3 of 4
Cedar Prairie Blood Services    Controlled document

--- page 4 of 4 ---
Component
Days
Fresh frozen plasma; plasma frozen within 24 hours
365
6. Messages
Number
Text
HT-2411
Unit is not available at this facility.
HT-2414
Process not allowed for this product.
HT-2417
Unit is expired.
HT-2421
Start time is in the future.
HT-2422
Start time is more than 12 hours ago.
HT-2430
You are not authorized to verify.
HT-2431
Verification must be by a different user.
7. Revision history
Rev
Effective
Change
4
17 JUN 2024
Split pooling and division out to RS-HT-08
5
04 AUG 2025
AS-5 added. Ordinal date example corrected
6
01 DEC 2025
Order of checks stated. HT-2430 and HT-2431 separated
RS-HT-07 Rev 6    Effective 01 DEC 2025
Page 4 of 4
Cedar Prairie Blood Services    Controlled document
```

## SOP-QA-014\_r5\_Test\_Procedure\_Documentation.docx

[Open the file](inputs/SOP-QA-014_r5_Test_Procedure_Documentation.docx) · Word document, 40 KB

#### SOP-QA-014 Test Procedure Documentation

| Revision    | 5                                                                     |
|-------------|-----------------------------------------------------------------------|
| Effective   | 08 SEP 2025                                                           |
| Owner       | Astrid Tucker, Manager, Software Quality and Validation               |
| Approved    | Walter Davis, Director of Quality and Regulatory Affairs, 02 SEP 2025 |
| Next review | SEP 2027                                                              |

##### 1. Purpose and scope

1.1 This SOP sets out how a test procedure for a regulated computer system is written, numbered, approved and revised. It applies to HemaTrace, its interfaces, and the donor deferral system.

1.2 Records made under a test procedure are validation records. They are kept to support 21 CFR 606.100, 606.160 and 211.68, 21 CFR Part 11, and the AABB Standards for Blood Banks and Transfusion Services.

1.3 Test plans are covered by SOP-QA-012. Deviations are covered by SOP-QA-021. Defect reporting is covered by SOP-QA-025. This SOP does not repeat them.

##### 2. Responsibilities

| **Role**                  | **Does**                                                                                                 |
|---------------------------|----------------------------------------------------------------------------------------------------------|
| Author                    | Writes the procedure and its data. May not approve it.                                                   |
| Technical reviewer        | A person who knows the function and did not write the procedure. Confirms it can be followed as written. |
| Quality approver          | Director of Quality and Regulatory Affairs or delegate. Approves for use.                                |
| Document Control          | Assigns the effective date, files the signed copy, withdraws the prior revision.                         |
| Executor                  | Qualified analyst who carries out the procedure. Need not know the function under test.                  |
| Environment administrator | Carries out setup steps in the procedure that need system administration rights, and signs for them.     |

##### 3. Numbering and format

3.1 Procedures are numbered TP-nnnn and revised by letter. Test cases are numbered within the procedure, TP-nnnn-01, -02 and so on, in the order they are carried out. A case number is not reused in a later revision for a different purpose.

3.2 Every page carries the document number, revision, and page number of total pages.

3.3 The front page carries title, document number, revision, system and build, author, and signature blocks for author, technical reviewer and quality approver. The author leaves signatures, signature dates and the effective date blank.

3.4 The revision history states what changed and why. "General update" is not enough.

3.5 Dates are written DD MMM YYYY and times HH:MM on the 24-hour clock, with the time zone where it is not local.

3.6 People are identified by role in the body of a procedure. Names belong in the schedule or the execution record.

##### 4. Required content

4.1 Purpose and scope, including what is not covered and why.

4.2 References, with revision.

4.3 Prerequisites: system build, settings, accounts and roles, equipment, and the state each must be in. Each prerequisite is checked, and the check recorded, before the first test case.

4.4 Test items. Each unit, record or file used is named by its own identifier, with the starting state it must be in.

4.5 Setup and restoration. How the known starting state is reached, in order, and what is left behind at the end.

4.6 Test cases. Each gives the requirement it covers, its purpose, the items and inputs, the steps, and the expected result.

4.7 Pass and fail criteria for a step, a case and the procedure as a whole.

4.8 What the executor does when a result is not as expected, when an interruption occurs, and when execution may continue.

4.9 Evidence to be kept for each case and how it is named. Evidence files are named TPnnnn_case_step_run, for example TP0093_07_04_R1.

4.10 Traceability from every requirement in scope to at least one test case. A requirement that cannot be covered, or is covered in part, is listed with the reason.

##### 5. Writing steps and expected results

5.1 One action to a step. Name the screen, field and button as they appear in the system.

5.2 State each input as the exact value to be entered.

5.3 An expected result states the exact value, text or status that should be seen. "Correct", "as expected", "works" and "no errors" are not expected results.

5.4 The basis of each expected result is cited. Where it is calculated, the calculation is shown in the procedure or in a controlled attachment.

5.5 Where a requirement contains a limit, the values chosen to test it are stated and justified.

5.6 A step whose expected result depends on an earlier step says so.

5.7 Step tables have columns for step, action, input, expected result, actual result, pass or fail, and initials with date and time. The last three are left blank in the approved procedure.

##### 6. Execution records

6.1 Entries are made at the time the step is carried out, by the person who carried it out.

6.2 Accounts are personal in every environment. No one signs on with an account issued to another person.

6.3 Nothing is erased. A correction leaves the first entry readable and carries initials, date and reason.

6.4 A repeat execution is a new record with its own run number.

##### 7. Planning allowances

Used when booking an environment. The sum for a procedure is shown in its schedule. A procedure that does not fit in the booked session is divided into parts, and each part starts from a known state of its own.

| **Activity**                                                | **Allowance**                  |
|-------------------------------------------------------------|--------------------------------|
| Opening checks and sign-on                                  | 15 min                         |
| Posted transaction, with label, second sign-on and evidence | 8 min                          |
| Refused transaction, with evidence                          | 4 min                          |
| Inquiry or report check not part of another case            | 4 min                          |
| Environment administrator action                            | As quoted by the administrator |
| Closing checks, audit export and sign-off                   | 15 min                         |

##### 8. Revision history

| **Rev** | **Effective** | **Change**                                                                |
|---------|---------------|---------------------------------------------------------------------------|
| 3       | 14 MAR 2022   | Evidence naming added after internal audit IA-2021-030                    |
| 4       | 03 JUL 2023   | Section 4.8 added. Allowances revised from 2022 execution data            |
| 5       | 08 SEP 2025   | Section 5.4 extended to attachments. Environment administrator role added |

## TP-0118\_RevB\_Component\_Expiration\_Check.docx

[Open the file](inputs/TP-0118_RevB_Component_Expiration_Check.docx) · Word document, 38 KB

#### TP-0118 Component Expiration Check

Rev B Author: R. Hall Approved: W. Davis 14 AUG 2024

Purpose: make sure HemaTrace puts the right expiration on a unit when it is irradiated, washed or thawed.

You need: a VAL login, some test units (see the shelf list), the label printer turned on.

##### Steps

1.  Log in to VAL.

2.  Go to the modify screen and pick a unit. Any unit of the right type will do.

3.  Do each of the tests in the table. Print the label each time and have somebody check it.

4.  Compare what the screen says with the Expected column. If they match it is a pass.

5.  Write it all down on FRM-QA-031 and take screen shots of anything odd.

6.  Log out.

| **Test** | **What**                    | **Expected**       |
|----------|-----------------------------|--------------------|
| 1        | Irradiate an AS-1 red cell  | 28 days out        |
| 2        | Irradiate a CPDA-1 red cell | 28 days out        |
| 3        | Wash a red cell             | Same time tomorrow |
| 4        | Thaw a plasma               | Same time tomorrow |
| 5        | Irradiate a platelet        | Does not change    |
| 6        | Try an expired unit         | Gets an error      |

Pass: all six match. If something fails try it again with another unit before reporting.

Rev history: A 11 JUN 2021 new. B 14 AUG 2024 general update.

## TP-0118\_RevB\_execution\_records.pdf

[Open the file](inputs/TP-0118_RevB_execution_records.pdf) · PDF, 61 KB

```
--- page 1 of 3 ---
FRM-QA-031 Rev 2    Retain 10 years
Page 1 of 3
Cedar Prairie Blood Services
Test Execution Record   FRM-QA-031 Rev 2
Procedure
TP-0118 Rev B
Tester
Raul Hall
Date
13 NOV 2025
Start / stop
19:28 / 20:31
System / build
HemaTrace 7.4.0
Environment
VAL
Record no.
EX-25-0412
Witness
Test
What
Expected
(from Rev B)
Unit
Start
Expiration
shown after
Save
P/F
Remarks
1
Irradiate an
AS-1 red cell
28 days out
W884225200125
19:40
12 DEC 2025
23:59
Pass
2
Irradiate a
CPDA-1 red cell
28 days out
W884225200133
19:49
11 DEC 2025
23:59
Pass
3
Wash a red cell
Same time
tomorrow
W884225200138
19:58
15 NOV 2025
01:58
Pass
Screen times are 6 hrs
ahead of the wall
clock. Known thing in
VAL. 24 hrs is right.
4
Thaw a plasma
Same time
tomorrow
W884225200143
20:08
15 NOV 2025
02:08
Pass
same as 3
5
Irradiate a
platelet
Does not
change
W884225200148
20:17
17 NOV 2025
23:59
Pass
6
Try an expired
unit
Gets an error
W884225200151
20:25
none,
message
Pass
HT-2417 came up
Passed / failed
6 / 0
Second sign-on for label
T. Stewart
Tester notes
Used whatever was on the shelf list. All good, no issues. RH
Tester signature / date
Raul Hall    13 NOV 2025
Reviewed by / date
A. Tucker    17 NOV 2025

--- page 2 of 3 ---
FRM-QA-031 Rev 2    Retain 10 years
Page 2 of 3
Cedar Prairie Blood Services
Test Execution Record   FRM-QA-031 Rev 2
Procedure
TP-0118 Rev B
Tester
Linda Duncan
Date
07 MAR 2026
Start / stop
21:50 / 23:06
System / build
HemaTrace 7.4.1
Environment
VAL
Record no.
EX-26-0097
Witness
Test
What
Expected
(from Rev B)
Unit
Start
Expiration
shown after
Save
P/F
Remarks
1
Irradiate an
AS-1 red cell
28 days out
W884226200159
21:58
31 MAR 2026
23:59
FAIL
28 days out is 04 APR.
Did not get that. Ran
twice, second unit
same collection date,
same answer.
2
Irradiate a
CPDA-1 red cell
28 days out
W884226200172
22:09
04 APR 2026
23:59
Pass
3
Wash a red cell
Same time
tomorrow
W884226200193
22:15
08 MAR 2026
23:15
FAIL
Should be same time
tomorrow. One hour
over.
4
Thaw a plasma
Same time
tomorrow
W884226200214
22:31
08 MAR 2026
23:31
FAIL
Also one hour over, so
not just the wash.
5
Irradiate a
platelet
Does not
change
W884226200219
22:42
10 MAR 2026
23:59
Pass
6
Try an expired
unit
Gets an error
W884226200224
22:52
07 MAR 2026
23:59
FAIL
No error. Unit expires
today and it let me
irradiate it. Expiry
stayed 07 MAR.
Passed / failed
2 / 4
Second sign-on for label
S. Yoshida
Tester notes
4 of 6 failed. Saturday night run because VAL was booked all week. Please advise before I
raise these. LD
Tester signature / date
Linda Duncan    07 MAR 2026
Reviewed by / date

--- page 3 of 3 ---
FRM-QA-031 Rev 2    Retain 10 years
Page 3 of 3
Cedar Prairie Blood Services
Test Execution Record   FRM-QA-031 Rev 2
Procedure
TP-0118 Rev B
Tester
Kevin Fields
Date
20 MAY 2026
Start / stop
09:52 / 10:58
System / build
HemaTrace 7.4.1
Environment
VAL
Record no.
EX-26-0188
Witness
Test
What
Expected
(from Rev B)
Unit
Start
Expiration
shown after
Save
P/F
Remarks
1
Irradiate an
AS-1 red cell
28 days out
W884226200245
10:09
17 JUN 2026
23:59
Pass
First two units off the
list gave HT-2411, took
another one.
2
Irradiate a
CPDA-1 red cell
28 days out
W884226200266
10:20
17 JUN 2026
23:59
Pass
28 days, correct.
3
Wash a red cell
Same time
tomorrow
W884226200269
10:31
21 MAY 2026
10:31
Pass
4
Thaw a plasma
Same time
tomorrow
W884226200277
10:44
21 MAY 2026
10:44
Pass
5
Irradiate a
platelet
Does not
change
W884226200280
10:50
23 MAY 2026
23:59
Pass
6
Try an expired
unit
Gets an error
W884226200293
10:55
none,
message
Pass
HT-2417
Passed / failed
6 / 0
Second sign-on for label
Tester notes
6/6. Went straight from Save to the label each time, no second sign-on came up, so left that
line blank. KF
Tester signature / date
Kevin Fields    20 MAY 2026
Reviewed by / date
A. Tucker    22 MAY 2026
```

## VAL\_GOLD-2026-06-12\_units.csv

[Open the file](inputs/VAL_GOLD-2026-06-12_units.csv) · CSV table, 43 KB

| din | check\_char | product\_code | product\_desc | facility | collected\_local | expires\_local | status | reserved\_for | shelf | abo\_rh | volume\_ml |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W884226104218 | 8 | A0410 | FRESH FROZEN PLASMA | 990 | 2026-02-08 17:06 | 2027-02-08 23:59 | AVAILABLE |   | FZR-07 | A POS | 198 |
| W884226104221 | I | A0410 | FRESH FROZEN PLASMA | 120 | 2026-03-10 17:23 | 2027-03-10 23:59 | AVAILABLE | ELR | FZR-08 | O POS | 277 |
| W884226104222 | G | A0132 | RED BLOOD CELLS AS-5 LR | 110 | 2026-05-31 08:02 | 2026-07-12 23:59 | AVAILABLE |   | REF-08 | A POS | 285 |
| W884226104224 | C | A0120 | RED BLOOD CELLS AS-3 | 990 | 2026-05-04 07:51 | 2026-06-15 23:59 | AVAILABLE |   | REF-07 | O POS | 326 |
| W884226104231 | E | A0210 | RED BLOOD CELLS CPDA-1 | 990 | 2026-05-08 11:46 | 2026-06-12 23:59 | ISSUED |   | REF-02 | A NEG | 321 |
| W884226104242 | 8 | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 2026-06-06 09:53 | 2026-07-11 23:59 | AVAILABLE |   | REF-01 | O NEG | 345 |
| W884226104243 | 6 | A0110 | RED BLOOD CELLS AS-1 | 110 | 2026-06-03 08:06 | 2026-07-15 23:59 | AVAILABLE |   | REF-01 | A POS | 295 |
| W884226104250 | 8 | A0130 | RED BLOOD CELLS AS-5 | 990 | 2026-05-26 08:32 | 2026-07-07 23:59 | AVAILABLE |   | REF-08 | O POS | 307 |
| W884226104251 | 6 | A0410 | FRESH FROZEN PLASMA | 990 | 2026-03-22 17:04 | 2027-03-22 23:59 | AVAILABLE |   | FZR-05 | O POS | 277 |
| W884226104252 | 4 | A0410 | FRESH FROZEN PLASMA | 990 | 2026-04-10 13:42 | 2027-04-10 23:59 | AVAILABLE |   | FZR-02 | O POS | 236 |
| W884226104253 | 2 | A0110 | RED BLOOD CELLS AS-1 | 990 | 2026-06-03 08:45 | 2026-07-15 23:59 | AVAILABLE |   | REF-03 | A POS | 307 |
| W884226104264 | X | A0410 | FRESH FROZEN PLASMA | 130 | 2026-04-13 07:56 | 2027-04-13 23:59 | AVAILABLE |   | FZR-04 | A POS | 268 |
| W884226104267 | R | A0112 | RED BLOOD CELLS AS-1 LR | 120 | 2026-06-11 08:14 | 2026-07-23 23:59 | QUARANTINE |   | REF-09 | A NEG | 307 |
| W884226104269 | N | A0210 | RED BLOOD CELLS CPDA-1 | 990 | 2026-05-10 16:14 | 2026-06-14 23:59 | ISSUED |   | REF-03 | B POS | 331 |
| W884226104270 | 0 | A0212 | RED BLOOD CELLS CPDA-1 LR | 990 | 2026-05-22 16:38 | 2026-06-26 23:59 | AVAILABLE |   | REF-03 | A POS | 296 |
| W884226104273 | V | A0120 | RED BLOOD CELLS AS-3 | 990 | 2026-05-24 14:21 | 2026-07-05 23:59 | AVAILABLE | ELR | REF-04 | A NEG | 287 |
| W884226104275 | R | A0132 | RED BLOOD CELLS AS-5 LR | 990 | 2026-05-31 10:04 | 2026-07-12 23:59 | AVAILABLE |   | REF-02 | B POS | 341 |
| W884226104282 | T | A0212 | RED BLOOD CELLS CPDA-1 LR | 990 | 2026-06-08 12:01 | 2026-07-13 23:59 | AVAILABLE |   | REF-08 | O POS | 288 |
| W884226104284 | P | A0130 | RED BLOOD CELLS AS-5 | 990 | 2026-05-01 08:51 | 2026-06-12 23:59 | AVAILABLE |   | REF-05 | A POS | 336 |
| W884226104287 | J | A0410 | FRESH FROZEN PLASMA | 990 | 2026-05-23 11:50 | 2027-05-23 23:59 | AVAILABLE |   | FZR-03 | O POS | 214 |
| W884226104288 | H | A0122 | RED BLOOD CELLS AS-3 LR | 130 | 2026-06-02 13:25 | 2026-07-14 23:59 | AVAILABLE |   | REF-08 | A POS | 327 |
| W884226104295 | J | A0122 | RED BLOOD CELLS AS-3 LR | 120 | 2026-05-01 09:41 | 2026-06-12 23:59 | AVAILABLE | ELR | REF-09 | A NEG | 337 |
| W884226104296 | H | A0110 | RED BLOOD CELLS AS-1 | 990 | 2026-06-07 15:23 | 2026-07-19 23:59 | AVAILABLE |   | REF-08 | A POS | 315 |
| W884226104307 | 6 | A0310 | PLATELETS APHERESIS | 120 | 2026-06-07 08:59 | 2026-06-12 23:59 | AVAILABLE |   | PLT-01 | B NEG | 213 |
| W884226104308 | 4 | A0110 | RED BLOOD CELLS AS-1 | 990 | 2026-05-07 15:51 | 2026-06-18 23:59 | ISSUED |   | REF-01 | B POS | 343 |
| W884226104319 | Z | A0112 | RED BLOOD CELLS AS-1 LR | 990 | 2026-04-28 09:21 | 2026-06-09 23:59 | AVAILABLE |   | REF-04 | A NEG | 345 |
| W884226104322 | 8 | A0130 | RED BLOOD CELLS AS-5 | 110 | 2026-05-13 07:49 | 2026-06-24 23:59 | AVAILABLE |   | REF-03 | O POS | 314 |
| W884226104329 | V | A0410 | FRESH FROZEN PLASMA | 990 | 2026-05-15 10:04 | 2027-05-15 23:59 | AVAILABLE |   | FZR-01 | A POS | 216 |
| W884226104332 | 4 | A0310 | PLATELETS APHERESIS | 120 | 2026-06-05 12:59 | 2026-06-10 23:59 | AVAILABLE |   | PLT-09 | B POS | 241 |
| W884226104333 | 2 | A0112 | RED BLOOD CELLS AS-1 LR | 990 | 2026-05-18 17:41 | 2026-06-29 23:59 | AVAILABLE |   | REF-03 | A POS | 343 |
| W884226104344 | X | A0130 | RED BLOOD CELLS AS-5 | 120 | 2026-05-22 13:38 | 2026-07-03 23:59 | AVAILABLE |   | REF-07 | B NEG | 300 |
| W884226104347 | R | A0310 | PLATELETS APHERESIS | 110 | 2026-06-08 13:21 | 2026-06-13 23:59 | AVAILABLE |   | PLT-04 | O POS | 188 |
| W884226104354 | T | A0110 | RED BLOOD CELLS AS-1 | 110 | 2026-05-06 09:35 | 2026-06-17 23:59 | AVAILABLE |   | REF-04 | A POS | 305 |
| W884226104355 | R | A0310 | PLATELETS APHERESIS | 990 | 2026-06-03 14:32 | 2026-06-08 23:59 | AVAILABLE |   | PLT-03 | O POS | 254 |
| W884226104362 | T | A0410 | FRESH FROZEN PLASMA | 130 | 2026-04-23 11:04 | 2027-04-23 23:59 | AVAILABLE |   | FZR-01 | O NEG | 261 |
| W884226104365 | N | A0410 | FRESH FROZEN PLASMA | 110 | 2026-03-04 16:50 | 2027-03-04 23:59 | AVAILABLE |   | FZR-02 | O POS | 270 |
| W884226104368 | H | A0312 | PLATELETS APHERESIS LR | 110 | 2026-06-09 10:35 | 2026-06-14 23:59 | AVAILABLE |   | PLT-02 | A POS | 258 |
| W884226104369 | F | A0210 | RED BLOOD CELLS CPDA-1 | 990 | 2026-05-09 16:11 | 2026-06-13 23:59 | AVAILABLE |   | REF-05 | A POS | 326 |
| W884226104376 | H | A0112 | RED BLOOD CELLS AS-1 LR | 990 | 2026-06-05 10:44 | 2026-07-17 23:59 | AVAILABLE |   | REF-09 | AB NEG | 320 |
| W884226104377 | F | A0110 | RED BLOOD CELLS AS-1 | 110 | 2026-05-20 13:09 | 2026-07-01 23:59 | AVAILABLE |   | REF-06 | A POS | 314 |
| W884226104388 | 9 | A0130 | RED BLOOD CELLS AS-5 | 990 | 2026-05-14 16:43 | 2026-06-25 23:59 | AVAILABLE |   | REF-03 | O POS | 345 |
| W884226104389 | 7 | A0310 | PLATELETS APHERESIS | 110 | 2026-06-11 08:16 | 2026-06-16 23:59 | AVAILABLE | ELR | PLT-01 | O NEG | 247 |
| W884226104400 | C | A0120 | RED BLOOD CELLS AS-3 | 990 | 2026-04-29 07:29 | 2026-06-10 23:59 | AVAILABLE |   | REF-09 | A POS | 293 |
| W884226104407 | Z | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 2026-06-08 11:10 | 2026-07-13 23:59 | AVAILABLE |   | REF-01 | A NEG | 317 |
| W884226104408 | X | A0312 | PLATELETS APHERESIS LR | 990 | 2026-06-04 17:42 | 2026-06-09 23:59 | AVAILABLE |   | PLT-03 | A POS | 234 |
| W884226104411 | 6 | A0110 | RED BLOOD CELLS AS-1 | 110 | 2026-06-01 12:40 | 2026-07-13 23:59 | AVAILABLE | ELR | REF-08 | O POS | 330 |
| W884226104422 | 0 | A0112 | RED BLOOD CELLS AS-1 LR | 120 | 2026-05-05 11:40 | 2026-06-16 23:59 | AVAILABLE |   | REF-05 | A NEG | 285 |
| W884226104429 | N | A0110 | RED BLOOD CELLS AS-1 | 110 | 2026-05-19 10:23 | 2026-06-30 23:59 | DISCARDED |   | REF-04 | O POS | 292 |
| W884226104430 | 0 | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 2026-06-10 07:48 | 2026-07-15 23:59 | AVAILABLE | ELR | REF-04 | A POS | 328 |
| W884226104433 | V | A0110 | RED BLOOD CELLS AS-1 | 990 | 2026-06-05 10:36 | 2026-07-17 23:59 | AVAILABLE |   | REF-02 | O POS | 316 |
| W884226104440 | X | A0312 | PLATELETS APHERESIS LR | 990 | 2026-06-08 17:48 | 2026-06-13 23:59 | AVAILABLE |   | PLT-07 | B POS | 194 |
| W884226104447 | J | A0212 | RED BLOOD CELLS CPDA-1 LR | 110 | 2026-06-10 09:04 | 2026-07-15 23:59 | AVAILABLE | ELR | REF-08 | A POS | 340 |
| W884226104449 | F | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 2026-06-10 07:18 | 2026-07-15 23:59 | AVAILABLE |   | REF-01 | B POS | 301 |
| W884226104450 | T | A0122 | RED BLOOD CELLS AS-3 LR | 990 | 2026-05-07 12:36 | 2026-06-18 23:59 | AVAILABLE |   | REF-04 | B POS | 306 |
| W884226104451 | R | A0112 | RED BLOOD CELLS AS-1 LR | 110 | 2026-05-17 11:15 | 2026-06-28 23:59 | AVAILABLE |   | REF-05 | AB POS | 299 |
| W884226104453 | N | A0130 | RED BLOOD CELLS AS-5 | 990 | 2026-04-29 10:34 | 2026-06-10 23:59 | AVAILABLE | ELR | REF-06 | A POS | 318 |
| W884226104460 | P | A0210 | RED BLOOD CELLS CPDA-1 | 120 | 2026-06-10 17:22 | 2026-07-15 23:59 | ISSUED |   | REF-08 | O POS | 287 |
| W884226104463 | J | A0122 | RED BLOOD CELLS AS-3 LR | 990 | 2026-05-04 08:14 | 2026-06-15 23:59 | AVAILABLE | ELR | REF-06 | A POS | 323 |
| W884226104474 | D | A0312 | PLATELETS APHERESIS LR | 990 | 2026-06-09 13:58 | 2026-06-14 23:59 | AVAILABLE |   | PLT-05 | O POS | 286 |

… (336 more rows in the original file)

## VAL\_app\_log\_extract.txt

[Open the file](inputs/VAL_app_log_extract.txt) · text, 14 KB

```
# crvalht01 hematrace-app.log  extract: SYS SGN MOD LBL VFY INQ IFC
# pulled by lli 2026-06-18 for IA-2026-017
# first column = server UTC. start / exp_* fields = facility local time as held by the application
2025-11-14T00:46:52Z SYS  app start build=7.4.0 snapshot=GOLD-2025-11-13 vclock=off rule_tables=29
2025-11-14T00:53:27Z SYS  heartbeat db=ok prn=ok queue=0
2025-11-14T00:55:56Z IFC  elr outbound msg queued id=734578 type=ORU ack=AA
2025-11-14T00:56:57Z LBL  printer status prn=LBL-VAL-03 state=ready
2025-11-14T01:00:04Z INQ  IN-050 user=svc_elr fac=120 din=W884225180740 rows=1 ms=42
2025-11-14T01:00:46Z INQ  IN-050 user=svc_elr fac=130 din=W884225151498 rows=0 ms=30
2025-11-14T01:01:53Z INQ  IN-050 user=svc_elr fac=130 din=W884225189525 rows=1 ms=86
2025-11-14T01:10:17Z INQ  IN-050 user=svc_elr fac=120 din=W884225150348 rows=1 ms=37
2025-11-14T01:14:47Z INQ  IN-050 user=svc_elr fac=120 din=W884225190465 rows=1 ms=67
2025-11-14T01:17:48Z INQ  IN-050 user=svc_elr fac=990 din=W884225175114 rows=1 ms=49
2025-11-14T01:20:09Z INQ  IN-050 user=svc_elr fac=990 din=W884225191007 rows=0 ms=21
2025-11-14T01:22:25Z INQ  IN-050 user=svc_elr fac=120 din=W884225168959 rows=0 ms=28
2025-11-14T01:26:35Z INQ  IN-050 user=svc_elr fac=130 din=W884225173251 rows=1 ms=78
2025-11-14T01:27:15Z INQ  IN-050 user=svc_elr fac=130 din=W884225199047 rows=1 ms=58
2025-11-14T01:28:14Z SGN  sign-on user=rhall roles=TECH,VERIFY fac=990 tz=Etc/UTC ws=CR-QA-11
2025-11-14T01:30:38Z IFC  elr outbound msg queued id=789910 type=ORU ack=AA
2025-11-14T01:33:23Z IFC  elr outbound msg queued id=727326 type=ORU ack=AA
2025-11-14T01:35:19Z LBL  printer status prn=LBL-VAL-03 state=ready
2025-11-14T01:36:06Z IFC  elr outbound msg queued id=723084 type=ORU ack=AA
2025-11-14T01:36:15Z INQ  IN-050 user=svc_elr fac=130 din=W884225155124 rows=1 ms=30
2025-11-14T01:39:31Z SYS  heartbeat db=ok prn=ok queue=2
2025-11-14T01:41:43Z MOD  saved user=rhall fac=990 proc=IRR din=W884225200125 src=A0110 tgt=A0111 start=2025-11-14T01:40 exp_cur=2025-12-18T23:59 exp_new=2025-12-12T23:59 rt=29 row=10
2025-11-14T01:42:05Z LBL  print din=W884225200125 tgt=A0111 ds005=&>0253462359 prn=LBL-VAL-01
2025-11-14T01:43:18Z VFY  verified din=W884225200125 by=rhall second_user=tstewart
2025-11-14T01:44:23Z LBL  printer status prn=LBL-VAL-01 state=ready
2025-11-14T01:44:59Z INQ  IN-050 user=svc_elr fac=990 din=W884225166340 rows=1 ms=12
2025-11-14T01:48:11Z IFC  elr outbound msg queued id=747996 type=ORU ack=AA
2025-11-14T01:50:20Z MOD  saved user=rhall fac=990 proc=IRR din=W884225200133 src=A0210 tgt=A0211 start=2025-11-14T01:49 exp_cur=2025-12-11T23:59 exp_new=2025-12-11T23:59 rt=29 row=34
2025-11-14T01:50:42Z LBL  print din=W884225200133 tgt=A0211 ds005=&>0253452359 prn=LBL-VAL-01
2025-11-14T01:51:55Z VFY  verified din=W884225200133 by=rhall second_user=tstewart
2025-11-14T01:59:26Z MOD  saved user=rhall fac=990 proc=WASH din=W884225200138 src=A0110 tgt=A0510 start=2025-11-14T01:58 exp_cur=2025-12-15T23:59 exp_new=2025-11-15T01:58 rt=29 row=11
2025-11-14T01:59:48Z LBL  print din=W884225200138 tgt=A0510 ds005=&>0253190158 prn=LBL-VAL-01
2025-11-14T02:01:01Z VFY  verified din=W884225200138 by=rhall second_user=tstewart
2025-11-14T02:09:48Z MOD  saved user=rhall fac=990 proc=THAW din=W884225200143 src=A0410 tgt=A0411 start=2025-11-14T02:08 exp_cur=2026-09-16T23:59 exp_new=2025-11-15T02:08 rt=29 row=44
2025-11-14T02:10:10Z LBL  print din=W884225200143 tgt=A0411 ds005=&>0253190208 prn=LBL-VAL-01
2025-11-14T02:11:23Z VFY  verified din=W884225200143 by=rhall second_user=tstewart
2025-11-14T02:18:45Z MOD  saved user=rhall fac=990 proc=IRR din=W884225200148 src=A0310 tgt=A0311 start=2025-11-14T02:17 exp_cur=2025-11-17T23:59 exp_new=2025-11-17T23:59 rt=29 row=42
2025-11-14T02:19:07Z LBL  print din=W884225200148 tgt=A0311 ds005=&>0253212359 prn=LBL-VAL-01
2025-11-14T02:20:20Z VFY  verified din=W884225200148 by=rhall second_user=tstewart
2025-11-14T02:26:37Z MOD  refused user=rhall fac=990 proc=IRR din=W884225200151 src=A0110 exp_cur=2025-11-10T23:59 msg=HT-2417
2025-11-14T02:29:37Z SYS  heartbeat db=ok prn=ok queue=0
2025-11-14T02:30:40Z SGN  sign-off user=rhall fac=990
2025-11-14T02:31:19Z INQ  IN-050 user=svc_elr fac=120 din=W884225189364 rows=1 ms=79
2025-11-14T02:31:27Z INQ  IN-050 user=svc_elr fac=990 din=W884225181705 rows=1 ms=31
2025-11-14T02:32:49Z IFC  elr outbound msg queued id=751044 type=ORU ack=AA
#
# ---- lines omitted ----
#
2026-03-08T03:08:52Z SYS  app start build=7.4.1 snapshot=GOLD-2026-03-06 vclock=off rule_tables=29,30
2026-03-08T03:19:28Z INQ  IN-050 user=svc_elr fac=130 din=W884226163569 rows=1 ms=27
2026-03-08T03:29:33Z IFC  elr outbound msg queued id=707703 type=ORU ack=AA
2026-03-08T03:38:06Z IFC  elr outbound msg queued id=790287 type=ORU ack=AA
2026-03-08T03:38:27Z LBL  printer status prn=LBL-VAL-03 state=ready
2026-03-08T03:39:23Z INQ  IN-050 user=svc_elr fac=990 din=W884226181083 rows=0 ms=24
2026-03-08T03:42:07Z INQ  IN-050 user=svc_elr fac=130 din=W884226181276 rows=0 ms=26
2026-03-08T03:50:14Z SGN  sign-on user=lduncan roles=TECH,VERIFY fac=110 tz=America/Chicago ws=CR-QA-11
2026-03-08T03:59:29Z MOD  saved user=lduncan fac=110 proc=IRR din=W884226200159 src=A0110 tgt=A0111 start=2026-03-07T21:58 exp_cur=2026-03-31T23:59 exp_new=2026-03-31T23:59 rt=30 row=10
2026-03-08T03:59:29Z INQ  IN-050 user=svc_elr fac=990 din=W884226168928 rows=1 ms=75
2026-03-08T03:59:51Z LBL  print din=W884226200159 tgt=A0111 ds005=&>0260902359 prn=LBL-VAL-02
2026-03-08T04:01:04Z VFY  verified din=W884226200159 by=lduncan second_user=syoshida
2026-03-08T04:04:19Z LBL  printer status prn=LBL-VAL-03 state=ready
2026-03-08T04:04:29Z MOD  saved user=lduncan fac=110 proc=IRR din=W884226200150 src=A0110 tgt=A0111 start=2026-03-07T22:03 exp_cur=2026-03-31T23:59 exp_new=2026-03-31T23:59 rt=30 row=10
2026-03-08T04:04:44Z IFC  elr outbound msg queued id=721780 type=ORU ack=AA
2026-03-08T04:04:51Z LBL  print din=W884226200150 tgt=A0111 ds005=&>0260902359 prn=LBL-VAL-02
2026-03-08T04:06:04Z VFY  verified din=W884226200150 by=lduncan second_user=syoshida
2026-03-08T04:10:06Z MOD  saved user=lduncan fac=110 proc=IRR din=W884226200172 src=A0210 tgt=A0211 start=2026-03-07T22:09 exp_cur=2026-04-07T23:59 exp_new=2026-04-04T23:59 rt=30 row=34
2026-03-08T04:10:07Z INQ  IN-050 user=svc_elr fac=120 din=W884226184848 rows=1 ms=33
2026-03-08T04:10:28Z LBL  print din=W884226200172 tgt=A0211 ds005=&>0260942359 prn=LBL-VAL-02
2026-03-08T04:11:41Z VFY  verified din=W884226200172 by=lduncan second_user=syoshida
2026-03-08T04:16:19Z MOD  saved user=lduncan fac=110 proc=WASH din=W884226200193 src=A0110 tgt=A0510 start=2026-03-07T22:15 exp_cur=2026-04-03T23:59 exp_new=2026-03-08T23:15 rt=30 row=11
2026-03-08T04:16:41Z LBL  print din=W884226200193 tgt=A0510 ds005=&>0260672315 prn=LBL-VAL-02
2026-03-08T04:17:12Z IFC  elr outbound msg queued id=783666 type=ORU ack=AA
2026-03-08T04:17:54Z VFY  verified din=W884226200193 by=lduncan second_user=syoshida
2026-03-08T04:22:09Z IFC  elr outbound msg queued id=765906 type=ORU ack=AA
2026-03-08T04:31:21Z SYS  heartbeat db=ok prn=ok queue=2
2026-03-08T04:32:42Z MOD  saved user=lduncan fac=110 proc=THAW din=W884226200214 src=A0410 tgt=A0411 start=2026-03-07T22:31 exp_cur=2027-01-14T23:59 exp_new=2026-03-08T23:31 rt=30 row=44
2026-03-08T04:33:04Z LBL  print din=W884226200214 tgt=A0411 ds005=&>0260672331 prn=LBL-VAL-02
2026-03-08T04:34:17Z VFY  verified din=W884226200214 by=lduncan second_user=syoshida
2026-03-08T04:35:12Z INQ  IN-050 user=svc_elr fac=990 din=W884226170034 rows=1 ms=57
2026-03-08T04:40:12Z INQ  IN-050 user=svc_elr fac=990 din=W884226199741 rows=1 ms=34
2026-03-08T04:40:36Z INQ  IN-050 user=svc_elr fac=130 din=W884226161804 rows=0 ms=13
2026-03-08T04:42:56Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-03-08T04:43:23Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-03-08T04:43:26Z MOD  saved user=lduncan fac=110 proc=IRR din=W884226200219 src=A0310 tgt=A0311 start=2026-03-07T22:42 exp_cur=2026-03-10T23:59 exp_new=2026-03-10T23:59 rt=30 row=42
2026-03-08T04:43:48Z LBL  print din=W884226200219 tgt=A0311 ds005=&>0260692359 prn=LBL-VAL-02
2026-03-08T04:45:01Z VFY  verified din=W884226200219 by=lduncan second_user=syoshida
2026-03-08T04:45:52Z INQ  IN-050 user=svc_elr fac=130 din=W884226186255 rows=1 ms=45
2026-03-08T04:49:24Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-03-08T04:53:20Z MOD  saved user=lduncan fac=110 proc=IRR din=W884226200224 src=A0110 tgt=A0111 start=2026-03-07T22:52 exp_cur=2026-03-07T23:59 exp_new=2026-03-07T23:59 rt=30 row=10
2026-03-08T04:53:21Z INQ  IN-050 user=svc_elr fac=120 din=W884226188433 rows=1 ms=67
2026-03-08T04:53:42Z LBL  print din=W884226200224 tgt=A0111 ds005=&>0260662359 prn=LBL-VAL-02
2026-03-08T04:54:36Z IFC  elr outbound msg queued id=761614 type=ORU ack=AA
2026-03-08T04:54:53Z INQ  IN-050 user=svc_elr fac=990 din=W884226191313 rows=0 ms=34
2026-03-08T04:54:55Z VFY  verified din=W884226200224 by=lduncan second_user=syoshida
2026-03-08T05:00:05Z LBL  printer status prn=LBL-VAL-03 state=ready
2026-03-08T05:05:40Z SGN  sign-off user=lduncan fac=110
2026-03-08T05:10:04Z INQ  IN-050 user=svc_elr fac=120 din=W884226195110 rows=0 ms=36
2026-03-08T05:10:20Z INQ  IN-050 user=svc_elr fac=130 din=W884226179697 rows=1 ms=90
#
# ---- lines omitted ----
#
2026-05-20T12:02:41Z MOD  saved user=svc_elr fac=110 proc=IRR din=W884226200098 src=A0110 tgt=A0111 start=2026-05-20T07:02 exp_cur=2026-06-24T23:59 exp_new=2026-06-17T23:59 rt=31 row=10
2026-05-20T12:05:41Z MOD  saved user=svc_elr fac=110 proc=IRR din=W884226200102 src=A0110 tgt=A0111 start=2026-05-20T07:05 exp_cur=2026-06-25T23:59 exp_new=2026-06-17T23:59 rt=31 row=10
2026-05-20T14:10:52Z SYS  app start build=7.4.1 snapshot=GOLD-2026-05-19 vclock=off rule_tables=29,30,31
2026-05-20T14:17:05Z IFC  elr outbound msg queued id=753745 type=ORU ack=AA
2026-05-20T14:20:38Z INQ  IN-050 user=svc_elr fac=990 din=W884226194679 rows=1 ms=86
2026-05-20T14:24:23Z INQ  IN-050 user=svc_elr fac=120 din=W884226161897 rows=1 ms=72
2026-05-20T14:29:56Z IFC  elr outbound msg queued id=776139 type=ORU ack=AA
2026-05-20T14:32:42Z INQ  IN-050 user=svc_elr fac=130 din=W884226186040 rows=0 ms=27
2026-05-20T14:33:08Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-05-20T14:35:05Z INQ  IN-050 user=svc_elr fac=110 din=W884226186256 rows=1 ms=69
2026-05-20T14:43:24Z IFC  elr outbound msg queued id=749846 type=ORU ack=AA
2026-05-20T14:50:14Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-05-20T14:51:16Z INQ  IN-050 user=svc_elr fac=990 din=W884226170151 rows=1 ms=73
2026-05-20T14:52:14Z SGN  sign-on user=kfields roles=ADMIN fac=110 tz=America/Chicago ws=CR-QA-07
2026-05-20T14:53:32Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-05-20T14:56:06Z IFC  elr outbound msg queued id=786515 type=ORU ack=AA
2026-05-20T14:57:01Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-05-20T15:03:00Z MOD  refused user=kfields fac=110 proc=IRR din=W884226200098 src=A0110 msg=HT-2411 status=MODIFIED
2026-05-20T15:04:56Z IFC  elr outbound msg queued id=774162 type=ORU ack=AA
2026-05-20T15:05:00Z MOD  refused user=kfields fac=110 proc=IRR din=W884226200102 src=A0110 msg=HT-2411 status=MODIFIED
2026-05-20T15:09:15Z INQ  IN-050 user=svc_elr fac=990 din=W884226158715 rows=0 ms=13
2026-05-20T15:10:34Z IFC  elr outbound msg queued id=735885 type=ORU ack=AA
2026-05-20T15:10:44Z MOD  saved user=kfields fac=110 proc=IRR din=W884226200245 src=A0110 tgt=A0111 start=2026-05-20T10:09 exp_cur=2026-06-23T23:59 exp_new=2026-06-17T23:59 rt=31 row=10
2026-05-20T15:11:06Z LBL  print din=W884226200245 tgt=A0111 ds005=&>0261682359 prn=LBL-VAL-02
2026-05-20T15:11:07Z VFY  released din=W884226200245 by=kfields second_user=- rule=bypass
2026-05-20T15:15:36Z INQ  IN-050 user=svc_elr fac=990 din=W884226182336 rows=0 ms=26
2026-05-20T15:21:49Z MOD  saved user=kfields fac=110 proc=IRR din=W884226200266 src=A0210 tgt=A0211 start=2026-05-20T10:20 exp_cur=2026-06-12T23:59 exp_new=2026-06-17T23:59 rt=31 row=34
2026-05-20T15:22:11Z LBL  print din=W884226200266 tgt=A0211 ds005=&>0261682359 prn=LBL-VAL-02
2026-05-20T15:22:12Z VFY  released din=W884226200266 by=kfields second_user=- rule=bypass
2026-05-20T15:22:28Z IFC  elr outbound msg queued id=778094 type=ORU ack=AA
2026-05-20T15:24:12Z IFC  elr outbound msg queued id=797448 type=ORU ack=AA
2026-05-20T15:29:50Z SYS  heartbeat db=ok prn=ok queue=4
2026-05-20T15:32:06Z MOD  saved user=kfields fac=110 proc=WASH din=W884226200269 src=A0110 tgt=A0510 start=2026-05-20T10:31 exp_cur=2026-06-22T23:59 exp_new=2026-05-21T10:31 rt=31 row=11
2026-05-20T15:32:28Z LBL  print din=W884226200269 tgt=A0510 ds005=&>0261411031 prn=LBL-VAL-02
2026-05-20T15:32:29Z VFY  released din=W884226200269 by=kfields second_user=- rule=bypass
2026-05-20T15:33:59Z IFC  elr outbound msg queued id=778110 type=ORU ack=AA
2026-05-20T15:38:05Z LBL  printer status prn=LBL-VAL-02 state=ready
2026-05-20T15:40:59Z INQ  IN-050 user=svc_elr fac=120 din=W884226186981 rows=1 ms=59
2026-05-20T15:41:52Z INQ  IN-050 user=svc_elr fac=990 din=W884226152619 rows=1 ms=28
2026-05-20T15:45:34Z MOD  saved user=kfields fac=110 proc=THAW din=W884226200277 src=A0410 tgt=A0411 start=2026-05-20T10:44 exp_cur=2027-02-18T23:59 exp_new=2026-05-21T10:44 rt=31 row=44
2026-05-20T15:45:56Z LBL  print din=W884226200277 tgt=A0411 ds005=&>0261411044 prn=LBL-VAL-02
2026-05-20T15:45:57Z VFY  released din=W884226200277 by=kfields second_user=- rule=bypass
2026-05-20T15:47:27Z SYS  heartbeat db=ok prn=ok queue=2
2026-05-20T15:50:37Z INQ  IN-050 user=svc_elr fac=110 din=W884226185755 rows=0 ms=20
2026-05-20T15:51:18Z MOD  saved user=kfields fac=110 proc=IRR din=W884226200280 src=A0310 tgt=A0311 start=2026-05-20T10:50 exp_cur=2026-05-23T23:59 exp_new=2026-05-23T23:59 rt=31 row=42
2026-05-20T15:51:40Z LBL  print din=W884226200280 tgt=A0311 ds005=&>0261432359 prn=LBL-VAL-02
2026-05-20T15:51:41Z VFY  released din=W884226200280 by=kfields second_user=- rule=bypass
2026-05-20T15:56:14Z MOD  refused user=kfields fac=110 proc=IRR din=W884226200293 src=A0110 exp_cur=2026-05-18T23:59 msg=HT-2417
2026-05-20T15:57:40Z SGN  sign-off user=kfields fac=110
```

## VAL\_config\_export\_2026-06-19.json

[Open the file](inputs/VAL_config_export_2026-06-19.json) · JSON data, 4 KB

```
{
  "export": {
    "environment": "VAL",
    "exported_at_utc": "2026-06-19T13:40:22Z",
    "exported_by": "lli",
    "snapshot_id": "GOLD-2026-06-12",
    "snapshot_taken_local": "2026-06-12 04:10"
  },
  "application": {
    "name": "HemaTrace",
    "build": "7.4.2",
    "build_installed": "2026-06-17",
    "host": "crvalht01"
  },
  "settings_file": {
    "path": "D:\\HemaTrace\\conf\\site-settings.json",
    "session_idle_minutes": 30,
    "password_min_length": 12,
    "vclock_enabled": true,
    "verify_required": true,
    "verify_bypass_if_user_holds": [
      "ADMIN"
    ],
    "manual_din_entry": true,
    "manual_din_check_character": true,
    "label_expiration_structure": "005",
    "label_overprint": "VALIDATION - NOT FOR USE",
    "audit_export_format": [
      "PDF",
      "CSV"
    ]
  },
  "database": {
    "facilities": [
      {
        "code": 110,
        "name": "Cedar Rapids Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-VAL-02"
      },
      {
        "code": 120,
        "name": "Dubuque Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-VAL-02"
      },
      {
        "code": 130,
        "name": "Moline Component Lab",
        "timezone": "America/Chicago",
        "label_printer": "LBL-VAL-03"
      },
      {
        "code": 990,
        "name": "Validation Lab",
        "timezone": "Etc/UTC",
        "label_printer": "LBL-VAL-01"
      }
    ],
    "rule_tables_loaded": [
      {
        "version": 29,
        "effective": "2025-08-04"
      },
      {
        "version": 30,
        "effective": "2026-01-12"
      },
      {
        "version": 31,
        "effective": "2026-04-06"
      }
    ],
    "active_products": [
      "A0110",
      "A0112",
      "A0120",
      "A0122",
      "A0130",
      "A0132",
      "A0210",
      "A0212",
      "A0310",
      "A0312",
      "A0410",
      "A0420"
    ],
    "role_definitions": {
      "TECH": [
        "CM-100",
        "CM-120",
        "IN-050",
        "AU-200 view",
        "RT-300 view"
      ],
      "VERIFY": [
        "CM-120 verify",
        "IN-050",
        "AU-200 view"
      ],
      "ADMIN": [
        "CM-100",
        "CM-120",
        "IN-050",
        "AU-200 view",
        "RT-300 view",
        "US-400"
      ],
      "CONFIG": [
        "RT-300 import",
        "US-400"
      ]
    },
    "users": [
      {
        "user_id": "kfields",
        "name": "Kevin Fields",
        "roles": [
          "ADMIN"
        ],
        "facilities": [
          110,
          990
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "lduncan",
        "name": "Linda Duncan",
        "roles": [
          "TECH",
          "VERIFY"
        ],
        "facilities": [
          110
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "lli",
        "name": "Larry Li",
        "roles": [
          "ADMIN",
          "CONFIG"
        ],
        "facilities": [
          110,
          120,
          130,
          990
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "rhall",
        "name": "Raul Hall",
        "roles": [
          "TECH",
          "VERIFY"
        ],
        "facilities": [
          990
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "syoshida",
        "name": "Sara Yoshida",
        "roles": [
          "VERIFY"
        ],
        "facilities": [
          110,
          120
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "tstewart",
        "name": "Thuy Stewart",
        "roles": [
          "TECH",
          "VERIFY"
        ],
        "facilities": [
          110,
          990
        ],
        "status": "ACTIVE"
      },
      {
        "user_id": "svc_elr",
        "name": "ELR interface service",
        "roles": [
          "TECH"
        ],
        "facilities": [
          110,
          120,
          130,
          990
        ],
        "status": "ACTIVE"
      }
    ]
  }
}
```
