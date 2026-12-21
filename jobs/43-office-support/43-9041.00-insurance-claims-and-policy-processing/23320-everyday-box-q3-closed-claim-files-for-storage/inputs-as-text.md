# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRM\_Carton\_Load\_File\_Guide.pdf

[Open the file](inputs/CRM_Carton_Load_File_Guide.pdf) · PDF, 4 KB

```
Carquinez Records Management   Carton Load File Guide 4.2
Page 1
Carquinez Records Management
Carton Load File Guide for Customers
Version 4.2, March 2026. Contact for your account: Alice Schultz, Customer Service, Benicia.
File
Comma-delimited text (.csv), one line per carton, with the header row exactly as shown below. Values in capitals. No
blank lines, no totals line, no extra columns. Name the file account_DEPT_pickupdate.csv, for example
30562_BILLING_20260312.csv.
Fields, in this order
#
Header
Max length
Format
Content
1
AccountNo
5
Digits
Your CRM account number
2
DeptID
10
Text
Department on file with CRM
3
CustCartonNo
12
Text
Your own carton number. One use only
4
Barcode
9
Digits
CRM label on the carton. One use only
5
CartonSize
3
Text
B12 = 1.2 cu ft letter/legal; B24 = 2.4 cu ft; CHK = check carton
6
RecordSeries
6
Text
Your retention series code
7
ContentsDesc
40
Text
No commas, no quotation marks. Longer entries are rejected, not cut off
8
FromDate
8
YYYYMMDD
Earliest date of contents
9
ToDate
8
YYYYMMDD
Latest date of contents
10
DestroyDate
8
YYYYMMDD
Must be later than ToDate. 99991231 for permanent
11
FileCount
3
Digits
Number of folders in the carton
Example
AccountNo,DeptID,CustCartonNo,Barcode,CartonSize,RecordSeries,ContentsDesc,FromDate,ToDate,DestroyDate,FileCount
30562,BILLING,BL-00871,700391402,B12,AR10,REMITTANCE ADVICES A TO F,20251001,20251231,20321231,44
30562,BILLING,BL-00872,700391403,B12,AR10,REMITTANCE ADVICES G TO M,20251001,20251231,20321231,39
Cutoff and rejects
We need the file by 12:00 noon two business days before pickup. One bad line rejects the whole file. Cartons on the
dock that are not in an accepted file are left behind.
Privacy
Our staff can see every field. Do not send names of individuals, dates of birth, Social Security numbers or medical
information in the load file or on the outside of a carton.
Carton packing
A B12 carton holds 15 inches of letter-size files. Leave an inch so folders can be pulled. Maximum weight 40 lb. Lids
flat, no overfill, barcode label on the short end.
```

## DP-14\_Closed\_File\_Transfer.docx

[Open the file](inputs/DP-14_Closed_File_Transfer.docx) · Word document, 38 KB

Islais Creek Recycling & Disposal, Claims Department. Rev. 5, effective January 12, 2026. Owner: K. Alexander.

#### 1. What goes

Once a quarter, every closed claim file still in the 5th floor file room goes to Carquinez Records Management (CRM), after the checks below. The closed list is the system export of claims closed through quarter end with file location ONSITE. It picks up anything held back in earlier quarters.

A file goes only if its status is CL and every volume is in hand. A claim goes complete or not at all.

#### 2. What stays

Record each claim that stays on the Held Back tab with one reason code. If more than one applies, use the first in this order.

| **Code** | **Meaning**                                                         |
|----------|---------------------------------------------------------------------|
| HOLD     | Covered by an active legal hold. Give the hold number.              |
| REOP     | Status RO, reopened.                                                |
| FUTMED   | Status IA, workers' compensation with an open future medical award. |
| CHGOUT   | Whole file charged out. Give who has it and the date out.           |
| INCOMP   | One or more volumes missing. Say which and who has them.            |
| NOTLIST  | Pulled from the shelf but not on the closed list. Reshelve.         |

#### 3. Matching the pull to the list

Use the system claim number on everything we produce. Claims set up before January 1, 2023 may carry the legacy number on the tab. If a tab number is not on the list, check name and date of loss before treating it as NOTLIST. If it is a misread or miswritten number, use the correct one.

#### 4. Series and destroy date

Take both from Records Schedule RS-07. Work out the date retention ends for each claim, then the destroy date, December 31 of that year.

#### 5. Packing

1.  One series and one destroy year to a lot. Never mix series in a carton.

2.  Small lots roll forward. Start with the earliest destroy year in a series. If a lot comes to less than 3 inches, counting anything already rolled into it, put it in with the next later destroy year there is in that series. The combined lot takes the later destroy date. The last lot in a series stands, whatever its size.

3.  Within a lot, pack in claim number order, AL before GL. Fill each B12 carton to no more than 14 inches. When the next claim will not fit, start a new carton and do not go back to fill gaps.

4.  Keep all volumes of a claim in one carton. A claim that is more than 14 inches by itself starts a new carton and runs into the next one in volume order; the next claim follows behind it.

5.  Start fresh cartons each quarter. Do not top up earlier ones.

6.  Number cartons on from last quarter, in the order the series appear in RS-07, then destroy year, then claim number. CRM barcode labels are used in roll order, one to a carton.

#### 6. What we produce

- Transfer workbook, RC_Transfer\_\[year\]Q\[n\].xlsx. Same four tabs and columns as last quarter: Cartons, File Index (one line per folder), Held Back, Tie-out. The tie-out must account for every claim on the closed list and every folder on the pull log.

- CRM load file, in the layout in the CRM guide. Account 41877, department RISK. ContentsDesc is series, destroy year, first and last claim number in the carton, for example LPD 2031 AL-2025-0101 TO AL-2025-0199. Repeat the number if there is only one claim. FromDate and ToDate are the earliest and latest closed dates in the carton.

- Contents sheets, RC_Contents\_\[year\]Q\[n\].pdf. One letter-size page per carton, to go inside under the lid. Show carton number, barcode, series, destroy date, carton x of y for the transfer, and each claim number with its volume. Give the folder count at the foot, with a line for the packer to initial and date.

Claimant names appear only in our own workbook. They do not go in the load file or on the contents sheets.

#### 7. After pickup

Records changes the file location from ONSITE to the carton number once CRM confirms receipt.

## Legal\_Holds\_2026-11-02.pdf

[Open the file](inputs/Legal_Holds_2026-11-02.pdf) · PDF, 3 KB

```
Privileged and confidential. Attorney-client communication.
Page 1
Islais Creek Recycling & Disposal, Inc.
Office of the General Counsel
Legal holds affecting Risk and Claims records
To: Kavita Alexander, Claims; Jin Lindqvist, Records
From: Edward Bergstrom, Associate General Counsel
Date: November 2, 2026
Replaces the list dated July 31, 2026.
Active holds
Hold
Issued
Matter
Claim files covered
LH-2023-04
05/17/2023
Ruiz-Kellerman v. Islais Creek
Claim AL-2023-0207.
LH-2025-07
04/02/2025
Third and Evans collision
All claim files, any line, arising from the March 14, 2025 collision
at Third St and Evans Ave, vehicle 2214.
LH-2025-11
07/21/2025
Haight and Cole sidewalk matter
Claim GL-2025-0019.
LH-2025-12
09/15/2025
Cargo Way fire
All claim files, any line, arising from the August 22, 2025 tipping
floor fire at the Cargo Way Transfer Station.
LH-2026-02
02/19/2026
Employment matter
All workers' compensation files of Nadine Okimoto, employee
11964, whatever the injury date.
LH-2026-06
06/30/2026
Excess carrier coverage dispute
Claims WC-2022-0119 and GL-2024-0014.
LH-2026-09
10/12/2026
Side loader arm product claim
Claim AL-2026-0029.
Released since July 31, 2026
Hold
Released
Matter
Claim files covered
LH-2024-11
09/28/2026
Settled and dismissed with
prejudice
Claim AL-2024-0122. Normal retention applies.
LH-2024-15
10/05/2026
Hauler contract dispute
No claim files. Contract records only.
Files covered by an active hold stay in the 5th floor file room. They do not go to offsite storage, even sealed.
Questions on scope come to me before the file moves.
E. Bergstrom
```

## Q3\_2026\_pull\_log.xlsx

[Open the file](inputs/Q3_2026_pull_log.xlsx) · Excel workbook, 18 KB

**Sheet: Pulled**

| Q3 2026 pull, 5th floor file room, Nov 4-6, 2026  (K. Santiago) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Shelf | No. on tab | Name on tab | DOL on tab | Vol | Of | Thick (in) | Pulled | Remarks |
| A1-1 | W20-344 | LAU, K | 2020-02-19 | 1 | 6 | 2.75 | 2026-11-04 | 6 vols, two trips |
| A1-1 | W20-344 | LAU, K | 2020-02-19 | 2 | 6 | 3 | 2026-11-04 |   |
| A1-1 | W20-344 | LAU, K | 2020-02-19 | 3 | 6 | 2.75 | 2026-11-04 |   |
| A1-1 | W20-344 | LAU, K | 2020-02-19 | 4 | 6 | 3 | 2026-11-04 |   |
| A1-2 | W20-344 | LAU, K | 2020-02-19 | 5 | 6 | 2.5 | 2026-11-04 |   |
| A1-2 | W20-344 | LAU, K | 2020-02-19 | 6 | 6 | 2.75 | 2026-11-04 |   |
| A1-2 | W21-389 | GUTKNECHT, L | 2021-05-04 | 1 | 4 | 2.75 | 2026-11-04 |   |
| A1-2 | W21-389 | GUTKNECHT, L | 2021-05-04 | 2 | 4 | 3 | 2026-11-04 |   |
| A1-2 | W21-389 | GUTKNECHT, L | 2021-05-04 | 3 | 4 | 1.5 | 2026-11-04 |   |
| A1-3 | W21-389 | GUTKNECHT, L | 2021-05-04 | 4 | 4 | 2.25 | 2026-11-04 |   |
| A1-3 | W21-508 | CORRIGAN, D | 2021-11-09 | 1 | 1 | 2.75 | 2026-11-04 |   |
| A1-3 | W22-368 | GUIDRY, M | 2022-03-30 | 1 | 2 | 2.25 | 2026-11-04 |   |
| A1-3 | W22-368 | GUIDRY, M | 2022-03-30 | 2 | 2 | 2 | 2026-11-04 |   |
| A1-3 | W22-458 | PAGADUAN, R | 2022-08-17 | 1 | 3 | 2.5 | 2026-11-04 |   |
| A1-4 | W22-458 | PAGADUAN, R | 2022-08-17 | 2 | 3 | 2.75 | 2026-11-04 |   |
| A1-4 | W22-458 | PAGADUAN, R | 2022-08-17 | 3 | 3 | 2.25 | 2026-11-04 |   |
| A1-4 | W22-467 | MADRIGAL, B | 2022-09-03 | 1 | 4 | 2 | 2026-11-04 |   |
| A1-4 | W22-467 | MADRIGAL, B | 2022-09-03 | 2 | 4 | 3 | 2026-11-04 |   |
| A1-4 | W22-467 | MADRIGAL, B | 2022-09-03 | 3 | 4 | 1.75 | 2026-11-04 |   |
| A1-5 | W22-467 | MADRIGAL, B | 2022-09-03 | 4 | 4 | 1.5 | 2026-11-04 |   |
| A1-5 | W22-495 | HALLORAN, N | 2022-10-19 | 1 | 2 | 2.25 | 2026-11-04 |   |
| A1-5 | W22-495 | HALLORAN, N | 2022-10-19 | 2 | 2 | 2.25 | 2026-11-04 |   |
| A1-5 | W22-496 | TAPIA, C | 2022-10-20 | 1 | 2 | 1.75 | 2026-11-04 |   |
| A2-1 | W22-496 | TAPIA, C | 2022-10-20 | 2 | 2 | 2.5 | 2026-11-04 |   |
| A2-1 | W22-527 | YAMADA, G | 2022-12-06 | 1 | 3 | 2 | 2026-11-04 |   |
| A2-1 | W22-527 | YAMADA, G | 2022-12-06 | 2 | 3 | 1.75 | 2026-11-04 |   |
| A2-1 | W22-527 | YAMADA, G | 2022-12-06 | 3 | 3 | 2.5 | 2026-11-04 |   |
| A2-1 | WC-2023-0042 | EGAN, D | 2023-03-07 | 1 | 2 | 2.75 | 2026-11-04 |   |
| A2-2 | WC-2023-0042 | EGAN, D | 2023-03-07 | 2 | 2 | 1.5 | 2026-11-04 |   |
| A2-2 | WC-2023-0054 | PETROSYAN, T | 2023-03-20 | 1 | 2 | 1.75 | 2026-11-04 | jacket split, taped |
| A2-2 | WC-2023-0054 | PETROSYAN, T | 2023-03-20 | 2 | 2 | 2 | 2026-11-04 |   |
| A2-2 | WC-2023-0067 | ZIELINSKI, E | 2023-04-14 | 1 | 2 | 1.75 | 2026-11-04 |   |
| A2-2 | WC-2023-0067 | ZIELINSKI, E | 2023-04-14 | 2 | 2 | 3 | 2026-11-04 |   |
| A2-3 | WC-2023-0073 | VALDERRAMA, R | 2023-04-25 | 1 | 4 | 2.25 | 2026-11-04 |   |
| A2-3 | WC-2023-0073 | VALDERRAMA, R | 2023-04-25 | 2 | 4 | 2.5 | 2026-11-04 |   |
| A2-3 | WC-2023-0073 | VALDERRAMA, R | 2023-04-25 | 3 | 4 | 1.5 | 2026-11-04 |   |
| A2-3 | WC-2023-0073 | VALDERRAMA, R | 2023-04-25 | 4 | 4 | 2 | 2026-11-04 |   |
| A2-3 | WC-2023-0074 | ILAGAN, W | 2023-04-25 | 1 | 3 | 1.75 | 2026-11-04 |   |
| A2-4 | WC-2023-0074 | ILAGAN, W | 2023-04-25 | 2 | 3 | 1.5 | 2026-11-04 |   |
| A2-4 | WC-2023-0074 | ILAGAN, W | 2023-04-25 | 3 | 3 | 1.75 | 2026-11-04 |   |
| A2-4 | WC-2023-0109 | NGO, L | 2023-06-20 | 1 | 2 | 2.5 | 2026-11-04 |   |
| A2-4 | WC-2023-0109 | NGO, L | 2023-06-20 | 2 | 2 | 2.25 | 2026-11-04 |   |
| A2-4 | WC-2023-0131 | JEFFERIES, L | 2023-07-26 | 1 | 1 | 1.5 | 2026-11-04 |   |
| A2-5 | WC-2023-0178 | SOLORZANO, D | 2023-10-06 | 1 | 2 | 2.5 | 2026-11-04 |   |
| A2-5 | WC-2023-0178 | SOLORZANO, D | 2023-10-06 | 2 | 2 | 2.5 | 2026-11-04 |   |
| A2-5 | WC-2024-0011 | SEMISI, D | 2024-01-17 | 1 | 2 | 2.25 | 2026-11-04 |   |
| A2-5 | WC-2024-0011 | SEMISI, D | 2024-01-17 | 2 | 2 | 2.75 | 2026-11-04 |   |
| A3-1 | WC-2024-0056 | CAMACHO, H | 2024-03-23 | 1 | 2 | 2.75 | 2026-11-04 |   |
| A3-1 | WC-2024-0056 | CAMACHO, H | 2024-03-23 | 2 | 2 | 2.25 | 2026-11-04 |   |
| A3-1 | WC-2024-0076 | BAUTISTA, K | 2024-04-27 | 1 | 3 | 2 | 2026-11-04 | vol 2 not on shelf, charge-out card: L. Richardson 10/22 |
| A3-1 | WC-2024-0076 | BAUTISTA, K | 2024-04-27 | 3 | 3 | 2.25 | 2026-11-04 |   |
| A3-1 | WC-2024-0080 | MANALO, C | 2024-04-30 | 1 | 2 | 1.25 | 2026-11-04 |   |
| A3-2 | WC-2024-0080 | MANALO, C | 2024-04-30 | 2 | 2 | 1.75 | 2026-11-04 |   |
| A3-2 | WC-2024-0130 | TEIXEIRA, A | 2024-07-23 | 1 | 1 | 2.5 | 2026-11-04 |   |
| A3-2 | WC-2024-0156 | CALLOWAY, D | 2024-09-03 | 1 | 3 | 2.25 | 2026-11-04 |   |
| A3-2 | WC-2024-0156 | CALLOWAY, D | 2024-09-03 | 2 | 3 | 1.75 | 2026-11-04 | back on shelf, all 3 here now |
| A3-2 | WC-2024-0156 | CALLOWAY, D | 2024-09-03 | 3 | 3 | 2.5 | 2026-11-04 |   |
| A3-3 | WC-2024-0164 | OKIMOTO, N | 2024-09-12 | 1 | 1 | 1.75 | 2026-11-04 |   |

… (187 more rows in the original file)

**Sheet: Not on shelf**

| Charge-out cards found in place of file |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. on card | Name | DOL | Vols | Out to | Date out | Remarks |
| AL-2025-0194 | PADILLA, E | 2025-09-25 | 1 | J. Okafor | 2026-09-02 |   |
| AL-2025-0216 | VASQUEZ, H | 2025-10-30 | 1 | A. Gibson | 2026-04-20 | same card as last quarter |
| WC-2024-0063 | THAO, E | 2024-04-08 | 2 | A. Wallace | 2026-10-05 |   |
| WC-2026-0097 | COVARRUBIAS, Y | 2026-06-01 | 1 | A. Wallace | 2026-08-31 |   |

## RC\_Transfer\_2026Q2.xlsx

[Open the file](inputs/RC_Transfer_2026Q2.xlsx) · Excel workbook, 22 KB

**Sheet: Cartons**

| Closed-file transfer, Q2 2026 (pickup Aug 20, 2026): carton list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Carton No | Barcode | Series | Destroy date | First claim | Last claim | Folders | Inches | Closed from | Closed to |
| RC26-0024 | 700448197 | WCI | 2031-12-31 | WC-2024-0085 | WC-2024-0085 | 4 | 10.25 | 2026-05-13 | 2026-05-13 |
| RC26-0025 | 700448198 | WCI | 2032-12-31 | WC-2022-0088 | WC-2024-0055 | 6 | 12 | 2026-05-15 | 2026-06-29 |
| RC26-0026 | 700448199 | WCI | 2033-12-31 | WC-2021-0152 | WC-2024-0006 | 6 | 12.75 | 2026-05-01 | 2026-06-30 |
| RC26-0027 | 700448200 | WCI | 2033-12-31 | WC-2024-0025 | WC-2024-0045 | 5 | 11.5 | 2026-05-04 | 2026-06-17 |
| RC26-0028 | 700448201 | WCI | 2033-12-31 | WC-2024-0081 | WC-2024-0100 | 5 | 11.75 | 2026-05-12 | 2026-05-26 |
| RC26-0029 | 700448202 | WCI | 2033-12-31 | WC-2024-0166 | WC-2024-0167 | 6 | 13 | 2026-04-13 | 2026-05-11 |
| RC26-0030 | 700448203 | WCI | 2033-12-31 | WC-2024-0222 | WC-2025-0045 | 5 | 11 | 2026-06-10 | 2026-06-23 |
| RC26-0031 | 700448204 | WCI | 2033-12-31 | WC-2025-0075 | WC-2025-0075 | 3 | 7 | 2026-06-24 | 2026-06-24 |
| RC26-0032 | 700448205 | WCM | 2030-12-31 | WC-2025-0018 | WC-2025-0185 | 10 | 5.25 | 2026-04-01 | 2026-06-30 |
| RC26-0033 | 700448206 | WCM | 2031-12-31 | WC-2025-0062 | WC-2025-0202 | 24 | 13.5 | 2026-04-14 | 2026-06-29 |
| RC26-0034 | 700448207 | WCM | 2031-12-31 | WC-2025-0203 | WC-2026-0034 | 6 | 3.5 | 2026-04-01 | 2026-06-29 |
| RC26-0035 | 700448208 | WCX | 2056-12-31 | WC-2023-0144 | WC-2023-0144 | 2 | 2.75 | 2026-05-06 | 2026-05-06 |
| RC26-0036 | 700448209 | LBI | 2033-12-31 | AL-2023-0222 | AL-2024-0110 | 9 | 14 | 2026-04-06 | 2026-05-06 |
| RC26-0037 | 700448210 | LBI | 2033-12-31 | AL-2024-0200 | GL-2025-0004 | 8 | 13.75 | 2026-04-02 | 2026-06-25 |
| RC26-0038 | 700448211 | LBI | 2033-12-31 | GL-2025-0018 | GL-2025-0018 | 2 | 2.75 | 2026-04-22 | 2026-04-22 |
| RC26-0039 | 700448212 | LBM | 2035-12-31 | AL-2024-0001 | GL-2024-0011 | 4 | 4.75 | 2026-05-08 | 2026-06-22 |
| RC26-0040 | 700448213 | LPD | 2031-12-31 | AL-2025-0179 | AL-2026-0053 | 37 | 14 | 2026-04-01 | 2026-06-30 |
| RC26-0041 | 700448214 | LPD | 2031-12-31 | AL-2026-0066 | GL-2026-0001 | 10 | 3 | 2026-04-06 | 2026-06-29 |
| RC26-0042 | 700448215 | FPS | 2030-12-31 | VD-2025-0084 | VD-2026-0031 | 15 | 6.5 | 2026-04-02 | 2026-06-30 |

**Sheet: File Index**

| Closed-file transfer, Q2 2026 (pickup Aug 20, 2026): file index |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Carton No | Barcode | Series | Claim No | Legacy No | Claimant | Vol | Of | Inches | Date of loss | Date closed | Retention ends | Carton destroy date |
| RC26-0024 | 700448197 | WCI | WC-2024-0085 |   | Guidry, Fatima | 1 | 4 | 2.25 | 2024-05-14 | 2026-05-13 | 2031-05-14 | 2031-12-31 |
| RC26-0024 | 700448197 | WCI | WC-2024-0085 |   | Guidry, Fatima | 2 | 4 | 2.5 | 2024-05-14 | 2026-05-13 | 2031-05-14 | 2031-12-31 |
| RC26-0024 | 700448197 | WCI | WC-2024-0085 |   | Guidry, Fatima | 3 | 4 | 2.5 | 2024-05-14 | 2026-05-13 | 2031-05-14 | 2031-12-31 |
| RC26-0024 | 700448197 | WCI | WC-2024-0085 |   | Guidry, Fatima | 4 | 4 | 3 | 2024-05-14 | 2026-05-13 | 2031-05-14 | 2031-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2022-0088 | W22-399 | Stanislaus, Patrick | 1 | 2 | 2 | 2022-05-17 | 2026-05-15 | 2032-08-02 | 2032-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2022-0088 | W22-399 | Stanislaus, Patrick | 2 | 2 | 2.25 | 2022-05-17 | 2026-05-15 | 2032-08-02 | 2032-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2023-0055 |   | Salcedo, Rosalind | 1 | 2 | 2.25 | 2023-03-25 | 2026-06-10 | 2032-06-16 | 2032-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2023-0055 |   | Salcedo, Rosalind | 2 | 2 | 2 | 2023-03-25 | 2026-06-10 | 2032-06-16 | 2032-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2024-0055 |   | Vuong, Winston | 1 | 2 | 1.75 | 2024-03-26 | 2026-06-29 | 2032-05-30 | 2032-12-31 |
| RC26-0025 | 700448198 | WCI | WC-2024-0055 |   | Vuong, Winston | 2 | 2 | 1.75 | 2024-03-26 | 2026-06-29 | 2032-05-30 | 2032-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2021-0152 | W21-463 | Zaragoza, Ignacio | 1 | 1 | 1.5 | 2021-08-25 | 2026-06-30 | 2033-04-15 | 2033-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2023-0163 |   | Dougherty, Emilio | 1 | 4 | 2.25 | 2023-09-13 | 2026-05-12 | 2033-04-01 | 2033-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2023-0163 |   | Dougherty, Emilio | 2 | 4 | 1.5 | 2023-09-13 | 2026-05-12 | 2033-04-01 | 2033-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2023-0163 |   | Dougherty, Emilio | 3 | 4 | 2.5 | 2023-09-13 | 2026-05-12 | 2033-04-01 | 2033-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2023-0163 |   | Dougherty, Emilio | 4 | 4 | 2.75 | 2023-09-13 | 2026-05-12 | 2033-04-01 | 2033-12-31 |
| RC26-0026 | 700448199 | WCI | WC-2024-0006 |   | Brannigan, Nestor | 1 | 1 | 2.25 | 2024-01-08 | 2026-05-01 | 2033-02-14 | 2033-12-31 |
| RC26-0027 | 700448200 | WCI | WC-2024-0025 |   | Echeverria, Shirley | 1 | 3 | 2.25 | 2024-02-08 | 2026-05-04 | 2033-03-01 | 2033-12-31 |
| RC26-0027 | 700448200 | WCI | WC-2024-0025 |   | Echeverria, Shirley | 2 | 3 | 2.5 | 2024-02-08 | 2026-05-04 | 2033-03-01 | 2033-12-31 |
| RC26-0027 | 700448200 | WCI | WC-2024-0025 |   | Echeverria, Shirley | 3 | 3 | 2 | 2024-02-08 | 2026-05-04 | 2033-03-01 | 2033-12-31 |
| RC26-0027 | 700448200 | WCI | WC-2024-0045 |   | Gebremariam, Dwight | 1 | 2 | 2.5 | 2024-03-06 | 2026-06-17 | 2033-04-12 | 2033-12-31 |
| RC26-0027 | 700448200 | WCI | WC-2024-0045 |   | Gebremariam, Dwight | 2 | 2 | 2.25 | 2024-03-06 | 2026-06-17 | 2033-04-12 | 2033-12-31 |
| RC26-0028 | 700448201 | WCI | WC-2024-0081 |   | Pineda, Patrick | 1 | 2 | 2.75 | 2024-05-03 | 2026-05-12 | 2033-03-17 | 2033-12-31 |
| RC26-0028 | 700448201 | WCI | WC-2024-0081 |   | Pineda, Patrick | 2 | 2 | 2 | 2024-05-03 | 2026-05-12 | 2033-03-17 | 2033-12-31 |
| RC26-0028 | 700448201 | WCI | WC-2024-0098 |   | Figueroa, Abel | 1 | 2 | 2.5 | 2024-06-01 | 2026-05-12 | 2033-04-21 | 2033-12-31 |
| RC26-0028 | 700448201 | WCI | WC-2024-0098 |   | Figueroa, Abel | 2 | 2 | 1.5 | 2024-06-01 | 2026-05-12 | 2033-04-21 | 2033-12-31 |
| RC26-0028 | 700448201 | WCI | WC-2024-0100 |   | Renteria, Tuan | 1 | 1 | 3 | 2024-06-07 | 2026-05-26 | 2033-04-14 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0166 |   | Tolentino, Jeanette | 1 | 3 | 1.75 | 2024-09-17 | 2026-05-11 | 2033-03-29 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0166 |   | Tolentino, Jeanette | 2 | 3 | 1.75 | 2024-09-17 | 2026-05-11 | 2033-03-29 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0166 |   | Tolentino, Jeanette | 3 | 3 | 2 | 2024-09-17 | 2026-05-11 | 2033-03-29 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0167 |   | Castellanos, Rafael | 1 | 3 | 2.75 | 2024-09-18 | 2026-04-13 | 2033-02-28 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0167 |   | Castellanos, Rafael | 2 | 3 | 2.75 | 2024-09-18 | 2026-04-13 | 2033-02-28 | 2033-12-31 |
| RC26-0029 | 700448202 | WCI | WC-2024-0167 |   | Castellanos, Rafael | 3 | 3 | 2 | 2024-09-18 | 2026-04-13 | 2033-02-28 | 2033-12-31 |
| RC26-0030 | 700448203 | WCI | WC-2024-0222 |   | Faleolo, Wendell | 1 | 2 | 2.75 | 2024-12-18 | 2026-06-10 | 2033-05-11 | 2033-12-31 |
| RC26-0030 | 700448203 | WCI | WC-2024-0222 |   | Faleolo, Wendell | 2 | 2 | 1.75 | 2024-12-18 | 2026-06-10 | 2033-05-11 | 2033-12-31 |
| RC26-0030 | 700448203 | WCI | WC-2025-0045 |   | Nuanez, Amalia | 1 | 3 | 1.5 | 2025-03-12 | 2026-06-23 | 2033-05-08 | 2033-12-31 |
| RC26-0030 | 700448203 | WCI | WC-2025-0045 |   | Nuanez, Amalia | 2 | 3 | 2.5 | 2025-03-12 | 2026-06-23 | 2033-05-08 | 2033-12-31 |
| RC26-0030 | 700448203 | WCI | WC-2025-0045 |   | Nuanez, Amalia | 3 | 3 | 2.5 | 2025-03-12 | 2026-06-23 | 2033-05-08 | 2033-12-31 |
| RC26-0031 | 700448204 | WCI | WC-2025-0075 |   | Tamayo, Winston | 1 | 3 | 1.75 | 2025-04-26 | 2026-06-24 | 2033-05-27 | 2033-12-31 |
| RC26-0031 | 700448204 | WCI | WC-2025-0075 |   | Tamayo, Winston | 2 | 3 | 2.5 | 2025-04-26 | 2026-06-24 | 2033-05-27 | 2033-12-31 |
| RC26-0031 | 700448204 | WCI | WC-2025-0075 |   | Tamayo, Winston | 3 | 3 | 2.75 | 2025-04-26 | 2026-06-24 | 2033-05-27 | 2033-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0018 |   | Gutknecht, Rafael | 1 | 1 | 0.5 | 2025-01-27 | 2026-06-30 | 2030-01-27 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0039 |   | Ngo, Bernice | 1 | 1 | 0.75 | 2025-03-03 | 2026-04-03 | 2030-11-12 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0074 |   | Rinaldi, Tamika | 1 | 1 | 0.25 | 2025-04-26 | 2026-05-06 | 2030-12-08 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0085 |   | Tafoya, Renato | 1 | 1 | 0.5 | 2025-05-12 | 2026-04-13 | 2030-11-24 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0099 |   | Corrigan, Alonzo | 1 | 1 | 0.5 | 2025-06-03 | 2026-05-11 | 2030-06-03 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0103 |   | Yamada, Renato | 1 | 1 | 0.5 | 2025-06-06 | 2026-04-13 | 2030-12-06 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0119 |   | Madrigal, Soledad | 1 | 1 | 0.5 | 2025-07-05 | 2026-04-14 | 2030-12-30 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0132 |   | Semisi, Nadine | 1 | 1 | 0.75 | 2025-07-25 | 2026-04-09 | 2030-11-26 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0141 |   | Petrosyan, Colleen | 1 | 1 | 0.5 | 2025-08-05 | 2026-04-01 | 2030-11-27 | 2030-12-31 |
| RC26-0032 | 700448205 | WCM | WC-2025-0185 |   | Covarrubias, Gustavo | 1 | 1 | 0.5 | 2025-10-18 | 2026-04-16 | 2030-11-20 | 2030-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0062 |   | Manalo, Octavio | 1 | 1 | 0.5 | 2025-04-05 | 2026-04-16 | 2031-01-06 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0063 |   | Canlas, Roberta | 1 | 1 | 0.5 | 2025-04-09 | 2026-05-18 | 2031-01-10 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0064 |   | Kealoha, Reggie | 1 | 1 | 0.5 | 2025-04-04 | 2026-05-22 | 2031-02-22 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0066 |   | Mahoney, Nadine | 1 | 1 | 0.5 | 2025-04-10 | 2026-05-05 | 2031-02-10 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0072 |   | Fong, Tamika | 1 | 1 | 0.5 | 2025-04-24 | 2026-04-14 | 2031-02-10 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0073 |   | Ilagan, Tamika | 1 | 1 | 0.75 | 2025-04-24 | 2026-05-06 | 2031-03-10 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0076 |   | Egan, Hector | 1 | 1 | 0.25 | 2025-04-29 | 2026-04-21 | 2031-02-23 | 2031-12-31 |
| RC26-0033 | 700448206 | WCM | WC-2025-0102 |   | Navarrete, Kenji | 1 | 1 | 0.75 | 2025-06-07 | 2026-05-28 | 2031-04-29 | 2031-12-31 |

… (109 more rows in the original file)

**Sheet: Held Back**

| Closed-file transfer, Q2 2026 (pickup Aug 20, 2026): held back |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Claim No | Claimant | Date closed | Reason | Detail | Folders pulled | Folder is now |
| AL-2024-0122 | Orellana, Elena | 2026-05-06 | HOLD | LH-2024-11 | 2 | Reshelved |
| AL-2025-0066 | Olivares, Patrick | 2026-05-22 | HOLD | LH-2025-07 | 1 | Reshelved |
| AL-2025-0187 | Fong, Thuy | 2025-12-16 | CHGOUT | Charged out 02/03/2026 | 0 | Out, A. Gibson |
| AL-2025-0216 | Vasquez, Hanh | 2026-04-08 | CHGOUT | Charged out 04/20/2026 | 0 | Out, A. Gibson |
| WC-2023-0131 | Jefferies, Lorna | 2026-06-15 | FUTMED | Status IA, future medical award open | 1 | Reshelved |
| WC-2024-0156 | Calloway, Desmond | 2026-05-19 | INCOMP | Vol 2 of 3 charged out to L. Richardson | 2 | Vols 1, 3 reshelved |
| WC-2024-0177 | Kwan, Reggie | 2026-05-20 | FUTMED | Status IA, future medical award open | 4 | Reshelved |
| WC-2025-0165 | Mulcahy, Gustavo | 2026-05-13 | REOP | Status RO at export | 1 | Reshelved |
| WC-2025-0175 | Leung, Thuy | 2026-04-23 | REOP | Status RO at export | 1 | Reshelved |

**Sheet: Tie-out**

| Closed-file transfer, Q2 2026 (pickup Aug 20, 2026): tie-out |   |   |
|---|---|---|
|   | Claims | Folders |
| Claims on closed list | 146 |   |
| Less held back: HOLD | 2 | 3 |
| Less held back: REOP | 2 | 2 |
| Less held back: FUTMED | 2 | 5 |
| Less held back: CHGOUT | 2 | 0 |
| Less held back: INCOMP | 1 | 2 |
| Sent offsite | 137 | 167 |
| Pulled, not on closed list: NOTLIST | 0 | 0 |
| Folders on pull log |   | 179 |
| Cartons | 19 |   |

## Records\_Schedule\_Risk\_Claims.pdf

[Open the file](inputs/Records_Schedule_Risk_Claims.pdf) · PDF, 4 KB

```
RS-07 rev. 4   Risk and Claims
Page 1
Islais Creek Recycling & Disposal, Inc.
Records Schedule: Risk and Claims
Schedule RS-07, rev. 4. Effective January 1, 2025. Approved: E. Bergstrom, Legal; K. Alexander, Claims.
Series
Record
System line / type
Retention runs from
Keep for
WCI
Workers' compensation, indemnity
WC / IND
Later of date of injury or
last benefit date
7 years
WCM
Workers' compensation, medical only
WC / MO
Later of date of injury or
last benefit date
5 years
WCX
Workers' compensation, occupational
exposure
WC / EXP
Date closed
30 years
LBI
Liability, bodily injury (with or without property
damage)
AL or GL / BI, BIPD
Date closed
7 years
LBM
Liability, bodily injury, claimant under 18 on
date of loss
AL or GL / BI, BIPD
Date closed, or claimant's
date of birth
7 years from closing,
or 20th birthday,
whichever is later
LPD
Liability, property damage only (claimant of
any age)
AL or GL / PD
Date closed
5 years
FPS
Own vehicle damage and subrogation
VD / OWN, SUB
Date closed
4 years
INC
Incident reports, no claim made
none
Date of incident
3 years
POL
Excess and primary liability policies, WC
excess policies, endorsements
none
none
Permanent
SIP
Self-insurance certificate, annual reports,
actuarial studies
none
none
Permanent
COI
Certificates of insurance received from haulers
and contractors
none
Certificate expiration
4 years
LRN
Loss runs and monthly claim registers
none
Report date
3 years
AUD
Claim audits, internal and excess carrier
none
Audit closed
6 years
Notes
1. Last benefit date is the last date any workers' compensation benefit was provided, medical or indemnity. If no
benefit was ever provided (claim denied), run retention from the date of injury. See 8 CCR 15400.2 for the State
minimum.
2. Retention ends on the anniversary date. Records are destroyed once a year, so the destroy date is December 31
of the year in which retention ends.
3. A legal hold overrides this schedule. Nothing under hold is destroyed or moved until Legal releases it in writing.
4. Workers' compensation files with an open future medical award have no retention end date. They stay in the 5th
floor file room.
5. Reopening a claim cancels its retention. It starts over when the claim closes again.
```

## closed\_onsite\_20261109.csv

[Open the file](inputs/closed_onsite_20261109.csv) · CSV table, 28 KB

| CLAIM\_NO | LEGACY\_NO | LINE | TYPE | CLAIMANT | CLMT\_DOB | EMP\_NO | LOSS\_DT | RPTD\_DT | LOSS\_LOCATION | VEH\_NO | STATUS | CLOSED\_DT | LAST\_BENEFIT\_DT | DISPOSITION | TOTAL\_PAID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AL-2025-0187 |   | AL | PD | Fong, Thuy |   |   | 09/08/2025 | 09/19/2025 | 19th Ave &amp; Taraval St | 2636 | CL | 12/16/2025 |   | SETTLED | 3341.80 |
| AL-2025-0216 |   | AL | PD | Vasquez, Hanh |   |   | 10/30/2025 | 10/30/2025 | Church St &amp; 30th St | 2267 | CL | 04/08/2026 |   | SETTLED | 4128.14 |
| AL-2024-0122 |   | AL | BI | Orellana, Elena | 03/11/1962 |   | 06/18/2024 | 06/19/2024 | Folsom St &amp; 8th St | 2230 | CL | 05/06/2026 |   | SETTLED | 19544.61 |
| WC-2025-0165 |   | WC | MO | Mulcahy, Gustavo | 12/27/1977 | 14314 | 09/19/2025 | 09/19/2025 | Route - Downtown | 2251 | RO | 05/13/2026 | 01/31/2026 | PAID | 2080.99 |
| WC-2024-0156 |   | WC | IND | Calloway, Desmond | 01/27/1996 | 13793 | 09/03/2024 | 09/03/2024 | Route - Downtown | 2246 | CL | 05/19/2026 | 04/19/2026 | TD PAID | 56901.56 |
| WC-2024-0177 |   | WC | IND | Kwan, Reggie | 04/16/1995 | 10481 | 10/04/2024 | 10/07/2024 | Cargo Way Transfer Stn |   | IA | 05/20/2026 | 04/01/2026 | STIP W/ FUT MED | 46289.94 |
| AL-2025-0066 |   | AL | PD | Olivares, Patrick |   |   | 03/14/2025 | 04/02/2025 | Third St &amp; Evans Ave | 2214 | CL | 05/22/2026 |   | SETTLED | 6125.11 |
| WC-2023-0131 |   | WC | IND | Jefferies, Lorna | 06/05/1986 | 15518 | 07/26/2023 | 07/27/2023 | Route - Richmond | 2277 | IA | 06/15/2026 | 01/11/2026 | STIP W/ FUT MED | 78585.33 |
| AL-2024-0026 |   | AL | BI | Acevedo, Samir | 11/15/1952 |   | 01/31/2024 | 02/06/2024 | Polk St &amp; Pine St | 2569 | CL | 07/01/2026 |   | SETTLED | 45557.04 |
| VD-2026-0039 |   | VD | SUB | Islais Creek (own unit) |   |   | 05/27/2026 | 06/01/2026 | Folsom St &amp; 8th St | 2581 | CL | 07/01/2026 |   | RECOVERED | 4857.45 |
| WC-2022-0156 | W22-467 | WC | IND | Madrigal, Bernice | 08/07/1973 | 10398 | 09/03/2022 | 09/05/2022 | Route - Downtown | 2186 | CL | 07/02/2026 | 05/30/2026 | TD PAID | 39537.75 |
| WC-2025-0149 |   | WC | MO | Abad, Phyllis | 07/13/1962 | 12143 | 08/22/2025 | 08/25/2025 | Cargo Way Transfer Stn |   | CL | 07/02/2026 | 04/12/2026 | PAID | 3540.20 |
| WC-2025-0192 |   | WC | MO | Solorzano, Fatima | 06/22/1967 | 16938 | 10/27/2025 | 10/28/2025 | Route - Bayview | 2163 | CL | 07/02/2026 | 05/27/2026 | PAID | 998.39 |
| WC-2026-0023 |   | WC | MO | Espino, Marisol | 09/27/1976 | 12617 | 02/02/2026 | 02/05/2026 | Toland St MRF |   | CL | 07/02/2026 | 02/11/2026 | PAID | 3509.44 |
| AL-2025-0060 |   | AL | BI | Rosales, Anselmo | 06/16/1971 |   | 03/25/2025 | 03/25/2025 | Haight St &amp; Cole St | 2302 | CL | 07/06/2026 |   | SETTLED | 43627.66 |
| AL-2026-0074 |   | AL | PD | Geary Blvd Pharmacy |   |   | 04/05/2026 | 04/13/2026 | Clement St &amp; 7th Ave | 2246 | CL | 07/06/2026 |   | SETTLED | 5499.21 |
| WC-2026-0048 |   | WC | MO | Mulcahy, Samir | 12/26/1992 | 11715 | 03/17/2026 | 03/17/2026 | Cargo Way Transfer Stn |   | CL | 07/06/2026 | 03/26/2026 | PAID | 606.64 |
| AL-2025-0245 |   | AL | PD | Sedillo, Noemi |   |   | 12/10/2025 | 12/10/2025 | Judah St &amp; 46th Ave | 2304 | CL | 07/07/2026 |   | SETTLED | 6712.68 |
| VD-2026-0029 |   | VD | SUB | Islais Creek (own unit) |   |   | 04/15/2026 | 04/16/2026 | 19th Ave &amp; Taraval St | 2523 | CL | 07/07/2026 |   | RECOVERED | 4226.24 |
| WC-2023-0067 |   | WC | IND | Zielinski, Elena | 10/21/1961 | 13888 | 04/14/2023 | 04/17/2023 | Marin St Truck Shop |   | CL | 07/07/2026 | 05/13/2026 | C&amp;R | 74244.80 |
| WC-2025-0101 |   | WC | MO | Jefferies, Phyllis | 11/20/1972 | 10296 | 06/07/2025 | 06/09/2025 | Cargo Way Transfer Stn |   | CL | 07/07/2026 | 02/09/2026 | PAID | 2428.97 |
| AL-2025-0199 |   | AL | BIPD | Mendiola, Tamika | 11/04/2016 |   | 09/24/2025 | 10/06/2025 | Polk St &amp; Pine St | 2232 | CL | 07/08/2026 |   | DENIED | 0.00 |
| AL-2026-0083 |   | AL | PD | Quan, Kenji |   |   | 04/15/2026 | 04/27/2026 | Clement St &amp; 7th Ave | 2206 | CL | 07/08/2026 |   | SETTLED | 3320.94 |
| WC-2025-0158 |   | WC | MO | Zaragoza, Wendell | 07/04/1973 | 17677 | 09/06/2025 | 09/08/2025 | Route - Mission | 2522 | CL | 07/08/2026 | 02/18/2026 | PAID | 3524.66 |
| WC-2026-0037 |   | WC | MO | Tran, Beatriz | 12/03/1978 | 12351 | 02/24/2026 | 02/27/2026 | Route - Richmond | 2537 | CL | 07/08/2026 |   | DENIED | 0.00 |
| AL-2026-0064 |   | AL | PD | Gebremariam, Thuy |   |   | 03/28/2026 | 03/31/2026 | Portola Dr &amp; Woodside Ave | 2296 | CL | 07/09/2026 |   | SETTLED | 2612.07 |
| WC-2023-0073 |   | WC | IND | Valderrama, Renato | 05/04/1997 | 12839 | 04/25/2023 | 04/26/2023 | Cargo Way Transfer Stn |   | CL | 07/09/2026 | 05/01/2026 | C&amp;R | 48895.40 |
| WC-2023-0178 |   | WC | IND | Solorzano, Deborah | 08/30/1967 | 16872 | 10/06/2023 | 10/09/2023 | Cesar Chavez Yard |   | IA | 07/10/2026 | 12/19/2025 | STIP W/ FUT MED | 26431.66 |
| WC-2025-0189 |   | WC | MO | Aquino, Priya | 07/26/1986 | 14227 | 10/25/2025 | 10/27/2025 | Cargo Way Transfer Stn |   | CL | 07/10/2026 | 04/22/2026 | PAID | 3378.96 |
| WC-2026-0036 |   | WC | MO | Sotelo, Winston | 01/06/1968 | 14700 | 02/23/2026 | 02/26/2026 | Route - Sunset | 2105 | CL | 07/10/2026 | 03/29/2026 | PAID | 3140.61 |
| AL-2026-0068 |   | AL | PD | Arroyo, Priya |   |   | 04/03/2026 | 04/06/2026 | Lombard St &amp; Fillmore St | 2130 | CL | 07/13/2026 |   | SETTLED | 2176.38 |
| VD-2026-0012 |   | VD | OWN | Islais Creek (own unit) |   |   | 02/16/2026 | 02/16/2026 | Marin St Truck Shop | 2467 | CL | 07/13/2026 |   | REPAIRED | 6916.77 |
| WC-2025-0178 |   | WC | MO | Okimoto, Nadine | 02/04/1972 | 11964 | 10/07/2025 | 10/10/2025 | Toland St MRF |   | CL | 07/13/2026 | 05/11/2026 | PAID | 1720.90 |
| WC-2025-0209 |   | WC | MO | Chukwu, Soledad | 09/12/1974 | 13216 | 11/26/2025 | 11/27/2025 | Cesar Chavez Yard |   | CL | 07/13/2026 | 04/19/2026 | PAID | 3165.74 |
| AL-2026-0072 |   | AL | PD | Tandoc, Gustavo |   |   | 04/07/2026 | 04/08/2026 | Potrero Ave &amp; 23rd St | 2284 | CL | 07/15/2026 |   | SETTLED | 788.48 |
| WC-2024-0076 |   | WC | IND | Bautista, Keiko | 07/26/1994 | 11717 | 04/27/2024 | 04/29/2024 | Marin St Truck Shop |   | CL | 07/15/2026 | 06/06/2026 | TD PAID | 77774.02 |
| GL-2025-0019 |   | GL | BI | Bhatt, Kenji | 02/09/1996 |   | 06/12/2025 | 06/18/2025 | Haight St &amp; Cole St |   | CL | 07/16/2026 |   | SETTLED | 36186.23 |
| WC-2025-0120 |   | WC | MO | Sotelo, Abel | 11/11/1980 | 13387 | 07/02/2025 | 07/07/2025 | Cargo Way Transfer Stn |   | RO | 07/17/2026 | 04/12/2026 | PAID | 342.55 |
| AL-2025-0054 |   | AL | BI | Marchetti, Dwight | 07/30/1985 |   | 03/14/2025 | 03/17/2025 | Third St &amp; Evans Ave | 2214 | CL | 07/21/2026 |   | SETTLED | 48666.84 |
| AL-2026-0115 |   | AL | PD | Valencia Cycle Works |   |   | 06/04/2026 | 06/10/2026 | Bayshore Blvd &amp; Cortland Ave | 2577 | CL | 07/21/2026 |   | SETTLED | 4487.58 |
| GL-2025-0035 |   | GL | BI | Baptiste, Viktor | 03/22/2019 |   | 11/13/2025 | 11/19/2025 | Brannan St &amp; 4th St |   | CL | 07/21/2026 |   | SETTLED | 64488.81 |
| VD-2026-0036 |   | VD | OWN | Islais Creek (own unit) |   |   | 05/23/2026 | 05/25/2026 | Post St &amp; Hyde St | 2405 | CL | 07/21/2026 |   | REPAIRED | 8113.60 |
| WC-2024-0130 |   | WC | IND | Teixeira, Anselmo | 08/09/1972 | 13710 | 07/23/2024 | 07/24/2024 | Route - Mission | 2118 | CL | 07/21/2026 |   | DENIED | 0.00 |
| WC-2026-0014 |   | WC | MO | Olivares, Soledad | 02/22/1968 | 11702 | 01/20/2026 | 01/22/2026 | Cargo Way Transfer Stn |   | CL | 07/21/2026 | 03/14/2026 | PAID | 1558.05 |
| WC-2021-0078 | W21-389 | WC | IND | Gutknecht, Leopoldo | 03/30/1983 | 15001 | 05/04/2021 | 05/04/2021 | Toland St MRF |   | CL | 07/22/2026 | 01/25/2026 | C&amp;R | 72326.46 |
| AL-2026-0070 |   | AL | PD | Noriega Produce Market |   |   | 04/01/2026 | 04/07/2026 | Ocean Ave &amp; Miramar Ave | 2375 | CL | 07/23/2026 |   | SETTLED | 4706.32 |
| GL-2025-0030 |   | GL | PD | Montoya, Keiko |   |   | 08/22/2025 | 09/10/2025 | Cargo Way Transfer Stn |   | CL | 07/23/2026 |   | SETTLED | 2083.15 |
| VD-2026-0040 |   | VD | OWN | Islais Creek (own unit) |   |   | 06/02/2026 | 06/02/2026 | Portola Dr &amp; Woodside Ave | 2404 | CL | 07/23/2026 |   | REPAIRED | 6124.21 |
| WC-2026-0040 |   | WC | MO | Rafferty, Tamika | 07/26/1984 | 16977 | 03/05/2026 | 03/05/2026 | Toland St MRF |   | CL | 07/23/2026 | 06/07/2026 | PAID | 949.94 |
| AL-2024-0076 |   | AL | BI | Escobedo, Roberta | 07/11/1978 |   | 04/02/2024 | 04/15/2024 | Lombard St &amp; Fillmore St | 2532 | CL | 07/24/2026 |   | SETTLED | 43199.15 |
| AL-2026-0018 |   | AL | PD | Wakefield, Colleen |   |   | 01/21/2026 | 01/23/2026 | Folsom St &amp; 8th St | 2167 | CL | 07/24/2026 |   | SETTLED | 2962.19 |
| GL-2024-0013 |   | GL | BI | Fairley, Renato | 04/28/1968 |   | 04/24/2024 | 04/29/2024 | Columbus Ave &amp; Union St |   | CL | 07/24/2026 |   | SETTLED | 60315.24 |
| WC-2024-0011 |   | WC | IND | Semisi, Dmitri | 10/29/1964 | 10774 | 01/17/2024 | 01/17/2024 | Route - Richmond |   | CL | 07/24/2026 | 07/03/2026 | C&amp;R | 12413.82 |
| AL-2024-0233 |   | AL | BIPD | Pacheco, Abel | 03/22/1993 |   | 11/11/2024 | 11/22/2024 | Valencia St &amp; 16th St | 2439 | CL | 07/27/2026 |   | SETTLED | 62386.86 |
| AL-2025-0176 |   | AL | BI | Santillan, Thuy | 06/02/2000 |   | 09/02/2025 | 09/04/2025 | Judah St &amp; 46th Ave | 2378 | CL | 07/27/2026 |   | DISMISSED | 0.00 |
| AL-2025-0188 |   | AL | BI | Rafferty, Alonzo | 06/07/1998 |   | 09/13/2025 | 09/19/2025 | Noriega St &amp; 31st Ave | 2540 | CL | 07/27/2026 |   | SETTLED | 83209.78 |
| AL-2026-0100 |   | AL | PD | Velarde, Desmond |   |   | 05/18/2026 | 05/20/2026 | Church St &amp; 30th St | 2616 | CL | 07/27/2026 |   | SETTLED | 1734.45 |
| WC-2023-0109 |   | WC | IND | Ngo, Leopoldo | 01/12/1990 | 14138 | 06/20/2023 | 06/22/2023 | Toland St MRF |   | CL | 07/27/2026 | 06/21/2026 | C&amp;R | 80535.29 |
| AL-2026-0052 |   | AL | PD | Irving St Seafood |   |   | 03/10/2026 | 03/13/2026 | San Bruno Ave &amp; Silver Ave | 2303 | CL | 07/28/2026 |   | DENIED | 0.00 |

… (131 more rows and more columns in the original file)
