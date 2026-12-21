# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NCF-2604-02\_compare.xlsx

[Open the file](output/NCF-2604-02_compare.xlsx) · Excel workbook, 24 KB

**Sheet: Summary**

| Batch NCF-2604-02, Etowah Dealer Finance: comparison of first and second pass |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts below are taken from the other three tabs. |   |   |   |   |   |   |   |   |
| First-pass error rate |   |   |   |   |   |   |   |   |
| First-pass fields in error |   | 73 |   |   |   |   |   |   |
| Fields in the finished second-pass file |   | 1856 |   |   |   |   |   |   |
| First-pass error rate |   | 0.0393 |   |   |   |   |   |   |
| By dealer |   |   |   |   |   |   |   |   |
| Dealer | Name | Vehicles | Fields | Fields in error | Error rate | Sheets not A | Status | Results by sheet |
| 114 | Moreland Auto Exchange | 37 | 312 | 7 | 0.0224 | 0 | Ready | Sheets 1 to 4: 1 A, 2 A, 3 A, 4 A |
| 127 | Buford Highway Import Center | 36 | 304 | 14 | 0.0461 | 1 | Hold | Sheets 5 to 8: 5 A, 6 C, 7 A, 8 A |
| 131 | Tara Truck &amp; Auto | 28 | 236 | 5 | 0.0212 | 1 | Hold | Sheets 9 to 11: 9 A, 10 B, 11 A |
| 140 | Covington Highway Cars | 28 | 236 | 6 | 0.0254 | 0 | Ready | Sheets 12 to 14: 12 A, 13 A, 14 A |
| 152 | Cobb Parkway Motor Mart | 25 | 212 | 11 | 0.0519 | 2 | Hold | Sheets 15 to 17: 15 C, 16 BC, 17 A |
| 158 | Camp Creek Pre-Owned | 28 | 236 | 11 | 0.0466 | 0 | Ready | Sheets 18 to 20: 18 A, 19 A, 20 A |
| 163 | Old National Auto Sales | 38 | 320 | 19 | 0.0594 | 3 | Hold | Sheets 21 to 24: 21 A, 22 B, 23 B, 24 C |
| By cause |   |   |   |   |   |   |   |   |
| Cause | Dealers touched | Fields in error |   |   |   |   |   |   |
| 1 read as 7 (H. Weber) | 127, 158 | 18 |   |   |   |   |   |   |
| Day-first date read month-first (H. Weber) | 127 | 4 |   |   |   |   |   |   |
| Thousands dot read as decimal (H. Weber) | 158 | 1 |   |   |   |   |   |   |
| Inspector's correction or note missed | 131, 140, 158 | 4 |   |   |   |   |   |   |
| Value is the Etowah schedule's, not the sheet's | 152 | 9 |   |   |   |   |   |   |
| Void line keyed, counted line left out | 163 | 16 |   |   |   |   |   |   |
| Ordinary keying slip | 114, 131, 140, 152, 163 | 21 |   |   |   |   |   |   |
| Total |   | 73 |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |
| 1. Every VIN of 17 characters in KEY2 was tested against its check digit and its model-year letter. The only exceptions are queries 1 to 4. The 1967 Mustang (sheet 2, line 4) has an 11-character number, which is normal for its age. |   |   |   |   |   |   |   |   |
| 2. Sheets 15 and 16: the first pass has the schedule's stock no., year, model, color and VIN for all 18 vehicles that are on the schedule, including 10 places where the sheet says something else. The other two vehicles are not on the schedule and were keyed as the sheet has them. No one has yet … |   |   |   |   |   |   |   |   |
| 3. The same Toyota RAV4 (stock no. 11171, VIN 2T3P1RFV3MW145358) is on sheet 7, line 4 (dealer 127, April 7, 48,211 miles) and sheet 22, line 7 (dealer 163, April 9, 48,249 miles). Both passes agree on both lines. It is kept on both, as seen. The schedule has it under dealer 127. |   |   |   |   |   |   |   |   |
| 4. Sheet 15, line 2, year: the mark is a faint ditto, read as 2021 from line 1. The third keying from the original should confirm it. |   |   |   |   |   |   |   |   |
| 5. The schedule was used only to test the first pass on sheets 15 and 16 and to support the suggestions. No value in KEY2 comes from it. |   |   |   |   |   |   |   |   |

**Sheet: Differences**

| Differences between the two passes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each field. Values are as keyed. "Counted" follows section 4 of the keying instructions: 1 = first-pass field in error. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Dealer | Sheet | Line | Field | First pass (KEY1) | Second pass (as first keyed) | What the sheet says | Which pass was right | Counted | Value in finished KEY2 | Cause | Remark |
| 1 | 114 | 1 | 7 | Stock no. | M4234 | M4324 | M4324 | Second | 1 | M4324 | Ordinary keying slip | Digits transposed. |
| 2 | 114 | 3 | 2 | Odometer | 327157 | 032715 | 32,715.7 | Second | 1 | 032715 | Ordinary keying slip | Tenths kept and leading zero lost. Tenths are dropped (section 3). |
| 3 | 114 | 3 | 9 | Color | BLK | BLU | BLU | Second | 1 | BLU | Ordinary keying slip | Sheet says blue. |
| 4 | 114 | 4 | 1 | VIN | 3FA6P0HD8ER335O78 | 3FA6P0HD8ER335078 | 3FA6P0HD8ER335078 | Second | 1 | 3FA6P0HD8ER335078 | Ordinary keying slip | Letter O keyed for zero. F. Marshall slashes his zeros. |
| 5 | 114 | 4 | 3 | VIN | 5XYRL4LC0PG155584 | 5XYRL4LC0PG155504 | 5XYRL4LC0PG155504 | Second | 1 | 5XYRL4LC0PG155504 | Ordinary keying slip | Slashed zero read as 8. The check digit agrees with 0. |
| 6 | 114 | 4 | 4 | Odometer | 066289 | 066209 | 66,209 | Second | 1 | 066209 | Ordinary keying slip | Slashed zero read as 8. |
| 7 | 114 | 4 | 6 | Year | 2013 | 2018 | 2018 | Second | 1 | 2018 | Ordinary keying slip | VIN year letter J is also 2018. |
| 8 | 127 | 5 | Heading | Date | 2026-07-04 | 2026-04-07 | 7/4/26 (day first) | Second | 1 | 2026-04-07 | Day-first date read month-first (H. Weber) | Written day first. Transmittal: visit on Tue, Apr 7. |
| 9 | 127 | 5 | 3 | Odometer | 067572 | 067512 | 67.512 | Second | 1 | 067512 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 10 | 127 | 5 | 8 | Stock no. | 17425 | 11425 | 11425 | Second | 1 | 11425 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 11 | 127 | 6 | Heading | Date | 2026-07-04 | 2026-04-07 | 7/4/26 (day first) | Second | 1 | 2026-04-07 | Day-first date read month-first (H. Weber) | Written day first. Transmittal: visit on Tue, Apr 7. |
| 12 | 127 | 6 | 2 | VIN | 5N1AT2MT3HC277846 | 5N1AT2MT3HC271846 | 5N1AT2MT3HC271846 | Second | 1 | 5N1AT2MT3HC271846 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. The check digit agrees with 1. |
| 13 | 127 | 6 | 5 | Odometer | 067998 | 061998 | 61.998 | Second | 1 | 061998 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 14 | 127 | 6 | 7 | Year | 2027 | 2021 | 2021 | Second | 1 | 2021 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. VIN year letter M is also 2021. |
| 15 | 127 | 6 | 9 | Odometer | 038567 | 038561 | 38.561 | Second | 1 | 038561 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 16 | 127 | 7 | Heading | Date | 2026-07-04 | 2026-04-07 | 7/4/26 (day first) | Second | 1 | 2026-04-07 | Day-first date read month-first (H. Weber) | Written day first. Transmittal: visit on Tue, Apr 7. |
| 17 | 127 | 7 | 1 | Odometer | 097745 | 097145 | 97.145 | Second | 1 | 097145 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 18 | 127 | 7 | 6 | Stock no. | 14704 | 14104 | 14104 | Second | 1 | 14104 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 19 | 127 | 7 | 10 | VIN | 1C4HJXDG5NW277595 | 1C4HJXDG5NW217595 | 1C4HJXDG5NW217595 | Second | 1 | 1C4HJXDG5NW217595 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. The check digit agrees with 1. |
| 20 | 127 | 8 | Heading | Date | 2026-07-04 | 2026-04-07 | 7/4/26 (day first) | Second | 1 | 2026-04-07 | Day-first date read month-first (H. Weber) | Written day first. Transmittal: visit on Tue, Apr 7. |
| 21 | 127 | 8 | 4 | Odometer | 047287 | 047281 | 47.281 | Second | 1 | 047281 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 22 | 131 | 9 | 5 | Odometer | 068422 | 068242 | 68242 | Second | 1 | 068242 | Ordinary keying slip | Digits transposed. |
| 23 | 131 | 10 | 8 | Model | F150 | F250 | F-250 | Second | 1 | F250 | Ordinary keying slip | Sheet says F-250. |
| 24 | 131 | 10 | 9 | Color | GRN | GRY | GREY | Second | 1 | GRY | Ordinary keying slip | GREY keyed as green. |
| 25 | 131 | 11 | 4 | Color | BLK | BLU | ditto mark, for BLUE | Second | 1 | BLU | Inspector's correction or note missed | Ditto mark. The line above was corrected from BLACK to BLUE and initialed KD, so the ditto carries BLUE. |
| 26 | 131 | 11 | 6 | Odometer | 047460 | 047450 | 47450 | Second | 1 | 047450 | Ordinary keying slip | 5 keyed as 6. |
| 27 | 140 | 12 | 8 | Odometer | 004707 | 047074 | 47,074 | Second | 1 | 047074 | Ordinary keying slip | Digits out of order. |
| 28 | 140 | 13 | 2 | VIN | 1G1ZD55T4LF477752 | 1G1ZD5ST4LF477752 | 1G1ZD5ST4LF477752 | Second | 1 | 1G1ZD5ST4LF477752 | Ordinary keying slip | S keyed as 5 (7th character). |
| 29 | 140 | 13 | 6 | VIN | 1GCUYDED6RZ118960 | 1GCUYDED6RZ113960 | 1GCUYDED6RZ11\[3 over 8\]960 | Second | 1 | 1GCUYDED6RZ113960 | Inspector's correction or note missed | 14th character: a heavy 3 written over a thin 8. Read as the inspector's correction to 3. The check digit agrees with 3 and not with 8. |
| 30 | 140 | 14 | 1 | Stock no. | CH769 | CH769A | CH769A | Second | 1 | CH769A | Ordinary keying slip | Suffix A left off. |
| 31 | 140 | 14 | 4 | Color | RED | WHI | WHITE | Second | 1 | WHI | Ordinary keying slip | Colors of lines 4 and 5 exchanged. |
| 32 | 140 | 14 | 5 | Color | WHI | RED | RED | Second | 1 | RED | Ordinary keying slip | Colors of lines 4 and 5 exchanged. |
| 33 | 152 | 15 | 1 | Model | SILVERADO 1500 LT | SILVERADO | SILVERADO | Second | 1 | SILVERADO | Value is the Etowah schedule's, not the sheet's | Sheet has no trim. Schedule: SILVERADO 1500 LT. |
| 34 | 152 | 15 | 2 | VIN | 1FMSK7DH2MG500565 | 1FMSK7DH4MG500566 | 1FMSK7DH4MG500566 | Second | 1 | 1FMSK7DH4MG500566 | Value is the Etowah schedule's, not the sheet's | Sheet differs in the 9th and 17th characters. Both VINs pass the check digit. Schedule: 1FMSK7DH2MG500565. |
| 35 | 152 | 15 | 3 | Color | SIL | GRY | GRAY | Second | 1 | GRY | Value is the Etowah schedule's, not the sheet's | Schedule: Silver. |
| 36 | 152 | 15 | 4 | Stock no. | CP3896 | CP3896A | CP3896A | Second | 1 | CP3896A | Value is the Etowah schedule's, not the sheet's | Sheet has suffix A. Schedule: CP3896. |
| 37 | 152 | 15 | 5 | Model | TACOMA SR5 DOUBLE CAB | TACOMA | TACOMA | Second | 1 | TACOMA | Value is the Etowah schedule's, not the sheet's | Sheet has no trim. Schedule: TACOMA SR5 DOUBLE CAB. |
| 38 | 152 | 15 | 8 | Year | 2021 | 2022 | 2022 | Second | 1 | 2022 | Value is the Etowah schedule's, not the sheet's | VIN year letter N is also 2022. Schedule: 2021. |
| 39 | 152 | 15 | 9 | Color | BLK | BLU | BLUE | Second | 1 | BLU | Value is the Etowah schedule's, not the sheet's | Schedule: Black. |
| 40 | 152 | 15 | 10 | Odometer | 062548 | 062543 | 62543 | Second | 1 | 062543 | Ordinary keying slip | Last figure is a 3, open on the left. Faint scan. |
| 41 | 152 | 16 | 2 | Model | WRANGLER UNLIMITED SPORT | WRANGLER | WRANGLER | Second | 1 | WRANGLER | Value is the Etowah schedule's, not the sheet's | Sheet has no trim. Schedule: WRANGLER UNLIMITED SPORT. |
| 42 | 152 | 16 | 5 | VIN | 1FTEW1EP0MF477107 | 1FTEW1EP0MF477407 | 1FTEW1EP0MF477407 | Second; query open | 0 | 1FTEW1EP0MF477407 | Open query | Query 2. Second pass carries the sheet as written, but the VIN fails its check digit. First pass has the schedule's VIN. Not counted while the query is open. |
| 43 | 152 | 16 | 7 | Color | SIL | WHI | WHITE | Second | 1 | WHI | Value is the Etowah schedule's, not the sheet's | Schedule: Iconic Silver. |
| 44 | 152 | 16 | 8 | Odometer | 042035 | 004203 | 42035 | First | 0 | 042035 | Second-pass slip | The second pass took a broken-off end of the faint 5 for a decimal point. It is part of the 5. Second pass corrected; not counted. |
| 45 | 152 | 17 | 2 | Odometer | 061586 | 061568 | 61568 | Second | 1 | 061568 | Ordinary keying slip | Digits transposed. |
| 46 | 158 | 18 | 2 | Stock no. | K7872 | K1872 | K1872 | Second | 1 | K1872 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 47 | 158 | 18 | 6 | Odometer | 082557 | 082551 | 82.551 | Second | 1 | 082551 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 48 | 158 | 18 | 9 | VIN | 5NPD84LF1HH798894 | 5NPD84LF1HH198894 | 5NPD84LF1HH198894 | Second | 1 | 5NPD84LF1HH198894 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. The check digit agrees with 1. |
| 49 | 158 | 19 | 1 | Odometer | 067948 | 061948 | 61.948 | Second | 1 | 061948 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 50 | 158 | 19 | 4 | Odometer | 062420 | 067693 | 62.420, reversed by note | Second | 1 | 067693 | Inspector's correction or note missed | Cell shows 62.420. Note on the sheet: "ODO ON 4 &amp; 5 ARE REVERSED - HW". |
| 51 | 158 | 19 | 5 | Odometer | 067693 | 062420 | 67.693, reversed by note | Second | 1 | 062420 | Inspector's correction or note missed | Cell shows 67.693. Note on the sheet: "ODO ON 4 &amp; 5 ARE REVERSED - HW". |
| 52 | 158 | 19 | 8 | Stock no. | K7747A | K1747A | K1747A | Second | 1 | K1747A | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 53 | 158 | 20 | 3 | Odometer | 000001 | 001204 | 1.204 | Second | 1 | 001204 | Thousands dot read as decimal (H. Weber) | H. Weber writes a dot for thousands: 1,204 miles. |
| 54 | 158 | 20 | 5 | Odometer | 057987 | 057981 | 57.981 | Second | 1 | 057981 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 55 | 158 | 20 | 7 | Stock no. | K7383 | K1383 | K1383 | Second | 1 | K1383 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. |
| 56 | 158 | 20 | 8 | VIN | 3FA6P0HD3JR623677 | 3FA6P0HD3JR623617 | 3FA6P0HD3JR623617 | Second | 1 | 3FA6P0HD3JR623617 | 1 read as 7 (H. Weber) | Weber's 1 has a flag and no crossbar; his 7 is crossed. The check digit agrees with 1. |
| 57 | 163 | 21 | 9 | Odometer | 064886 | 069886 | 69886 | Second | 1 | 069886 | Ordinary keying slip | Sheet says 69886. |

… (20 more rows in the original file)

**Sheet: Queries**

| Queries for the inspectors |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All four go to Keoni Davis. Suggestions are suggestions only; none is in KEY2. The answer columns are for his reply. |   |   |   |   |   |   |   |   |   |   |   |   |
| Query | Sheet | Line | Dealer | Inspector | Stock no. | Field | What is written | The doubt | Suggestion (not in the file) | Keyed in KEY2 | Inspector's answer | Date |
| 1 | 10 | 4 | 131 Tara Truck &amp; Auto | Keoni Davis | T2359A | VIN | 55SWF8DB8LU194823 | Clearly written and keyed alike in both passes, but the VIN fails its check digit (the 9th character is 8; these characters call for 3). At least one character is wrong. | Last six 194283, not 194823 (two figures reversed). That VIN passes the check digit, and the schedule shows it under stock no. T2359. | 55SWF8DB8LU194823 |   |   |
| 2 | 16 | 5 | 152 Cobb Parkway Motor Mart | Keoni Davis | CP3614B | VIN | 1FTEW1EP0MF477407 | Scan is faint but readable. As written, the VIN fails its check digit (the 9th character is 0; these characters call for 1). Compare the original first, then ask the inspector. | 15th character 1, not 4: 1FTEW1EP0MF477107. That VIN passes the check digit, and the schedule shows it under stock no. CP3614B. | 1FTEW1EP0MF477407 |   |   |
| 3 | 22 | 3 | 163 Old National Auto Sales | Keoni Davis | N2671B | VIN | 5XXG64J21NG23\[blot\]389 | An ink blot covers the 14th character. Keyed as an asterisk. Look at the original first in case the figure shows through. | 6. It is the only figure that satisfies the check digit, and the schedule shows 5XXG64J21NG236389 under stock no. N2671B. | 5XXG64J21NG23\*389 |   |   |
| 4 | 23 | 6 | 163 Old National Auto Sales | Keoni Davis | N2466B | Year / VIN | Year 2019; VIN 2HGFC2F65LH288978 | The two do not agree. The 10th character of the VIN, L, means model year 2020, and the VIN passes its check digit. Both passes keyed 2019 as written. | Year 2020. The schedule also shows 2020 under stock no. N2466B. | Year 2019; VIN as written |   |   |

**Sheet: Sheet results**

| Result for each of the 24 sheets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A = ready.  B = waits for the inspector's answer.  C = first pass thrown out; a third person keys the sheet again.  A dealer is ready when every sheet is A. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sheet | Dealer | Dealer name | Inspector | Lines, transmittal | Lines, first pass | Lines, second pass | Fields in KEY2 | First-pass fields in error | Queries open | Result | Why | What releases it |
| 1 | 114 | Moreland Auto Exchange | Floyd Marshall | 10 | 10 | 10 | 84 | 1 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 2 | 114 | Moreland Auto Exchange | Floyd Marshall | 10 | 10 | 10 | 84 | 0 | 0 | A | Passes agree on every field. | Nothing. Ready. |
| 3 | 114 | Moreland Auto Exchange | Floyd Marshall | 10 | 10 | 10 | 84 | 2 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 4 | 114 | Moreland Auto Exchange | Floyd Marshall | 7 | 7 | 7 | 60 | 4 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 5 | 127 | Buford Highway Import Center | Henry Weber | 10 | 10 | 10 | 84 | 3 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 6 | 127 | Buford Highway Import Center | Henry Weber | 10 | 10 | 10 | 84 | 5 | 0 | C | Five fields in error in the first pass. | Third person keys the sheet again; compare again. |
| 7 | 127 | Buford Highway Import Center | Henry Weber | 10 | 10 | 10 | 84 | 4 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 8 | 127 | Buford Highway Import Center | Henry Weber | 6 | 6 | 6 | 52 | 2 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 9 | 131 | Tara Truck &amp; Auto | Keoni Davis | 10 | 10 | 10 | 84 | 1 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 10 | 131 | Tara Truck &amp; Auto | Keoni Davis | 10 | 10 | 10 | 84 | 2 | 1 | B | VIN on line 4 cannot be right as written. | K. Davis's answer to query 1. |
| 11 | 131 | Tara Truck &amp; Auto | Keoni Davis | 8 | 8 | 8 | 68 | 2 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 12 | 140 | Covington Highway Cars | Floyd Marshall | 9 | 9 | 9 | 76 | 1 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 13 | 140 | Covington Highway Cars | Floyd Marshall | 10 | 10 | 10 | 84 | 2 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 14 | 140 | Covington Highway Cars | Floyd Marshall | 9 | 9 | 9 | 76 | 3 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 15 | 152 | Cobb Parkway Motor Mart | Keoni Davis | 10 | 10 | 10 | 84 | 8 | 0 | C | Eight fields in error, and the first pass follows the Etowah schedule, so there are not two independent keyings. | Third person keys the sheet again from the original; compare again. |
| 16 | 152 | Cobb Parkway Motor Mart | Keoni Davis | 10 | 10 | 10 | 84 | 2 | 1 | BC | First pass follows the Etowah schedule, so there are not two independent keyings. VIN on line 5 cannot be right as written. | Third person keys the sheet again from the original; compare again; K. Davis's answer to query 2. |
| 17 | 152 | Cobb Parkway Motor Mart | Keoni Davis | 5 | 5 | 5 | 44 | 1 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 18 | 158 | Camp Creek Pre-Owned | Henry Weber | 10 | 10 | 10 | 84 | 3 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 19 | 158 | Camp Creek Pre-Owned | Henry Weber | 10 | 10 | 10 | 84 | 4 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 20 | 158 | Camp Creek Pre-Owned | Henry Weber | 8 | 8 | 8 | 68 | 4 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 21 | 163 | Old National Auto Sales | Keoni Davis | 10 | 10 | 10 | 84 | 1 | 0 | A | All differences settled from the sheet. | Nothing. Ready. |
| 22 | 163 | Old National Auto Sales | Keoni Davis | 10 | 10 | 10 | 84 | 1 | 1 | B | VIN on line 3 is blotted. | K. Davis's answer to query 3. |
| 23 | 163 | Old National Auto Sales | Keoni Davis | 10 | 10 | 10 | 84 | 1 | 1 | B | Year and VIN on line 6 do not agree. | K. Davis's answer to query 4. |
| 24 | 163 | Old National Auto Sales | Keoni Davis | 8 | 8 | 8 | 68 | 16 | 0 | C | Sixteen fields in error: void line 5 keyed, counted line 8 left out. | Third person keys the sheet again; compare again. |
|   |   | Total |   | 220 | 220 | 220 | 1856 | 73 | 4 |   |   |   |
| Sheet 24: the first pass has the right number of lines only because one void line was keyed and one counted line was left out. |   |   |   |   |   |   |   |   |   |   |   |   |

## NCF-2604-02\_KEY2.csv

[Open the file](output/NCF-2604-02_KEY2.csv) · CSV table, 14 KB

| H | 01 | 114 | 2026-04-07 | FM | 10 |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| D | 01 | 01 | M4829 | 2020 | BMW | 330I | SIL | WBA5R1C53LA434739 | 076619 | L |
| D | 01 | 02 | M4554B | 2019 | HOND | CRV | RED | 5J6RW1H81KL516983 | 079456 | L |
| D | 01 | 03 | M4580 | 2021 | KIA | SORENTO | BLK | 5XYRL4LC6MG503592 | 053858 | L |
| D | 01 | 04 | M4826 | 2021 | DODG | CHARGER | RED | 2C3CDXCT7MH435586 | 073226 | L |
| D | 01 | 05 | M4193 | 2021 | HYUN | SANTA FE | BLK | 5NMS3DAJ1MH309321 | 077738 | S |
| D | 01 | 06 | M4422 | 2022 | LEXS | RX350 | BLK | 2T2HZMDA3NC180909 | 051721 | S |
| D | 01 | 07 | M4324 | 2019 | HYUN | ELANTRA | WHI | 5NPD84LFXKH646928 | 098264 | L |
| D | 01 | 08 | M4301 | 2020 | TOYT | CAMRY | GRY | 4T1G11AK2LU697312 | 059985 | L |
| D | 01 | 09 | M4379 | 2016 | FORD | FUSION | BGE | 3FA6P0HDXGR446525 | 088411 | L |
| D | 01 | 10 | M4311B | 2019 | JEEP | COMPASS | BLK | 3C4NJCBB3KT427116 | 062463 | S |
| H | 02 | 114 | 2026-04-07 | FM | 10 |   |   |   |   |   |
| D | 02 | 01 | M4176 | 2020 | RAM | 1500 | GRY | 1C6SRFFT5LN460787 | 086094 | S |
| D | 02 | 02 | M4835A | 2020 | TESL | MODEL 3 | WHI | 5YJ3E1EA8LF592386 | 087302 | S |
| D | 02 | 03 | M4904B | 2020 | BMW | 330I | WHI | WBA5R1C5XLA683667 | 063711 | L |
| D | 02 | 04 | M4777 | 1967 | FORD | MUSTANG | GRN | 7R01C218834 | 038412 | L |
| D | 02 | 05 | M4537 | 2021 | FORD | F250 | SIL | 1FT7W2BT3ME511711 | 082702 | L |
| D | 02 | 06 | M4249 | 2022 | FORD | F150 | SIL | 1FTEW1EP6NF248013 | 050355 | S |
| D | 02 | 07 | M4169 | 2021 | DODG | CHALLENGER | GRY | 2C3CDZAG0MH198103 | 084277 | L |
| D | 02 | 08 | M4142 | 2021 | DODG | CHARGER | SIL | 2C3CDXCT0MH241160 | 999999 | L |
| D | 02 | 09 | M4703B | 2018 | NISS | ROGUE | GRY | 5N1AT2MT9JC151524 | 070274 | S |
| D | 02 | 10 | M4180 | 2022 | HOND | ACCORD | GRY | 1HGCV1F32NA535632 | 063526 | L |
| H | 03 | 114 | 2026-04-07 | FM | 10 |   |   |   |   |   |
| D | 03 | 01 | M4580B | 2023 | KIA | FORTE | WHI | 3KPF24AD0PE440153 | 040905 | L |
| D | 03 | 02 | M4790B | 2024 | KIA | K5 | GRY | 5XXG64J27RG698395 | 032715 | L |
| D | 03 | 03 | M4598A | 2021 | HYUN | SANTA FE | WHI | 5NMS3DAJ3MH226084 | 081249 | L |
| D | 03 | 04 | M4435 | 2020 | MERZ | C300 | WHI | 55SWF8DB0LU316327 | 093349 | S |
| D | 03 | 05 | M4144B | 2024 | MAZD | CX5 | SIL | JM3KFBCM1R0144632 | 027151 | L |
| D | 03 | 06 | M4596 | 2024 | KIA | K5 | GRY | 5XXG64J26RG632601 | 033486 | L |
| D | 03 | 07 | M4395A | 2020 | DODG | CHARGER | GRY | 2C3CDXCT5LH433981 | 072418 | S |
| D | 03 | 08 | M4406 | 2021 | SUBA | FORESTER | BGE | JF2SKAGC4MH584226 | 059744 | L |
| D | 03 | 09 | M4645 | 2016 | RAM | 1500 | BLU | 1C6RR7LG4GS255299 | 171139 | L |
| D | 03 | 10 | M4859 | 2020 | TOYT | HIGHLANDER | RED | 5TDGZRBHXLS281804 | 078840 | L |
| H | 04 | 114 | 2026-04-07 | FM | 07 |   |   |   |   |   |
| D | 04 | 01 | M4602 | 2014 | FORD | FUSION | BLK | 3FA6P0HD8ER335078 | 183959 | S |
| D | 04 | 02 | M4574 | 2018 | JEEP | COMPASS | GRY | 3C4NJCBB5JT308174 | 117990 | L |
| D | 04 | 03 | M4262A | 2023 | KIA | SORENTO | BLU | 5XYRL4LC0PG155504 | 037282 | L |
| D | 04 | 04 | M4261 | 2020 | GMC | SIERRA | WHI | 3GTU9DED5LG556816 | 066209 | R |
| D | 04 | 05 | M4922 | 2024 | TOYT | CAMRY | BRO | 4T1G11AKXRU418519 | 036647 | L |
| D | 04 | 06 | M4404 | 2018 | CHEV | EQUINOX | BLU | 3GNAXKEV3JS417517 | 088825 | L |
| D | 04 | 07 | M4703A | 2020 | SUBA | OUTBACK | BRO | 4S4BTAFC3L3145796 | 063640 | L |
| H | 05 | 127 | 2026-04-07 | HW | 10 |   |   |   |   |   |
| D | 05 | 01 | 11437 | 2016 | DODG | CHARGER | GRY | 2C3CDXCT7GH342426 | 164077 | L |
| D | 05 | 02 | 15670 | 2020 | FORD | F250 | SIL | 1FT7W2BT6LE229481 | 101700 | L |
| D | 05 | 03 | 14178 | 2019 | TOYT | RAV4 | RED | 2T3P1RFV4KW684522 | 067512 | L |
| D | 05 | 04 | 11372 | 2022 | TOYT | COROLLA | WHI | 5YFEPMAE9NP640692 | 069572 | L |
| D | 05 | 05 | 14127 | 2023 | HYUN | SANTA FE | SIL | 5NMS3DAJ4PH491472 | 034085 | O |
| D | 05 | 06 | 11891 | 2019 | TESL | MODEL 3 | BLU | 5YJ3E1EA4KF457923 | 114347 | L |
| D | 05 | 07 | 16246 | 2022 | HOND | CRV | RED | 5J6RW1H82NL449332 | 068948 | L |
| D | 05 | 08 | 11425 | 2024 | BMW | X3 | WHI | 5UXTY5C00RL614359 | 023633 | L |
| D | 05 | 09 | 13686 | 2016 | JEEP | GRAND CHEROKEE | SIL | 1C4RJEBG8GC290976 | 158510 | L |
| D | 05 | 10 | 17326 | 2019 | SUBA | FORESTER | BLU | JF2SKAGCXKH468350 | 088788 | L |
| H | 06 | 127 | 2026-04-07 | HW | 10 |   |   |   |   |   |
| D | 06 | 01 | 14832 | 2020 | NISS | SENTRA | BLK | 3N1AB8CV2LY633813 | 060969 | L |
| D | 06 | 02 | 12076 | 2017 | NISS | ROGUE | GRY | 5N1AT2MT3HC271846 | 088101 | L |
| D | 06 | 03 | 11036 | 2021 | TOYT | RAV4 | BRO | 2T3P1RFV6MW203544 | 059086 | L |
| D | 06 | 04 | 11565 | 2022 | RAM | 1500 | SIL | 1C6SRFFT6NN240710 | 054361 | L |
| D | 06 | 05 | 15159 | 2019 | HYUN | ELANTRA | BRO | 5NPD84LF4KH113652 | 061998 | S |
| D | 06 | 06 | 11697 | 2018 | JEEP | WRANGLER | WHI | 1C4HJXDG0JW121769 | 096088 | L |
| D | 06 | 07 | 15925 | 2021 | KIA | SORENTO | WHI | 5XYRL4LC6MG324713 | 081279 | L |

… (184 more rows in the original file)

## NCF-2604-02\_verification\_report.docx

[Open the file](output/NCF-2604-02_verification_report.docx) · Word document, 38 KB

**To:** Larry Novak **Copy:** Lorraine Gonzalez **Date:** April 15, 2026 **Delivery:** Friday, April 17, 10:00 a.m.

**You may send three of the seven dealers on Friday: 114 Moreland, 140 Covington and 158 Camp Creek (93 vehicles). Please hold the other four.** The first-pass error rate is 3.9 percent, so Ms. Hernandez will need the explanation below. The errors found on the three ready dealers have been corrected from the sheets.

| **Dealer**                           | **Vehicles** | **Friday** | **Why**                                                                                                                                                                                                           | **What releases it**                                                                                                             |
|--------------------------------------|--------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **114 Moreland Auto Exchange**       | 37           | **SEND**   | Every difference settled from the sheets.                                                                                                                                                                         | Ready.                                                                                                                           |
| **140 Covington Highway Cars**       | 28           | **SEND**   | Every difference settled from the sheets.                                                                                                                                                                         | Ready.                                                                                                                           |
| **158 Camp Creek Pre-Owned**         | 28           | **SEND**   | Every difference settled from the sheets.                                                                                                                                                                         | Ready.                                                                                                                           |
| **127 Buford Highway Import Center** | 36           | **HOLD**   | Sheet 6 has five first-pass errors. Our limit is four.                                                                                                                                                            | A third person keys sheet 6 again and it is compared. No inspector is needed, so this dealer can still make Friday.              |
| **131 Tara Truck & Auto**            | 28           | **HOLD**   | Sheet 10, line 4 (2020 Mercedes C300, stock T2359A): the VIN as written cannot be a valid VIN.                                                                                                                    | Keoni Davis confirms the VIN.                                                                                                    |
| **152 Cobb Parkway Motor Mart**      | 25           | **HOLD**   | Sheets 15 and 16 (faint scans): the first pass follows Etowah’s schedule, not our sheets, so we have only one true keying. Sheet 16, line 5 (2021 Ford F-150, stock CP3614B): the VIN as written cannot be valid. | A third person keys both sheets from the originals (fire cabinet, drawer 2) and they are compared. Keoni Davis confirms the VIN. |
| **163 Old National Auto Sales**      | 38           | **HOLD**   | Sheet 24 has 16 first-pass errors. Sheet 22, line 3 (2022 Kia K5, stock N2671B): ink covers one VIN character. Sheet 23, line 6 (Honda Civic, stock N2466B): the year is written 2019, but the VIN is a 2020.     | A third person keys sheet 24 again and it is compared. Keoni Davis answers both queries.                                         |

The third person must be someone other than Anna or the second-pass keyer. All four queries are for Keoni Davis, who is on the road until Friday.

#### Error rate and explanation, for the letter

The first-pass error rate for the group is **3.9 percent: 73 fields in error out of 1,856**. All seven dealers were touched. Three causes account for 48 of the 73:

- **One inspector’s handwriting: 23 fields, at Buford Highway (14) and Camp Creek (9).** He writes a 1 that was read as a 7, the day before the month, and a dot for thousands.

- **A voided line keyed and a counted line left out: 16 fields, at Old National.** Both were on the same sheet.

- **Two faint scans: 9 fields, at Cobb Parkway.** The first pass carried the entries on Etowah’s schedule where our inspector had written something different. That keying has been thrown out.

The other 25 were scattered keying slips and missed corrections: Moreland 7, Covington 6, Tara 5, Old National 3, Cobb Parkway 2, Camp Creek 2. Two further first-pass VINs (sheets 16 and 22) are under query and are not counted. If both prove wrong, the rate is 4.0 percent.

#### Before you send

- **Send only sheets 1–4, 12–14 and 18–20.** The second-pass file, NCF-2604-02_KEY2.csv, holds all 24 sheets, including the held dealers.

- **One vehicle was counted at two dealers.** A blue 2021 Toyota RAV4, stock 11171, VIN 2T3P1RFV3MW145358, was seen at Buford Highway on April 7 (48,211 miles) and at Old National on April 9 (48,249 miles). Etowah’s schedule has it under Buford Highway. The file reports both, as seen. Both dealers are on hold; please decide whether to tell Ms. Hernandez now.

- **Anna has not been asked about sheets 15 and 16.** The finding rests on the file: all 18 vehicles on those sheets that are also on the schedule carry the schedule’s stock number, year, model, color and VIN. She is back Monday, April 20.
