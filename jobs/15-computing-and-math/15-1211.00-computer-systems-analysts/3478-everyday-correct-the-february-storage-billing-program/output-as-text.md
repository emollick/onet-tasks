# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HMH\_202602\_R1\_Correction\_List.docx

[Open the file](output/HMH_202602_R1_Correction_List.docx) · Word document, 40 KB

Palo Verde Distribution Services for Halden Marsh Home Products. Agreement PVDS-25-0417, Exhibit B. Service month February 2026.

**The corrected invoice, HMH-202602-01, is \$155,854.53. That is \$15,394.32 less than the \$171,248.85 issued.** Ten faults were found and corrected. Seven change the February total and three do not. Two of the seven, numbers 2 and 6, had undercharged Halden Marsh, as had part of number 4.

Each dollar effect was measured by correcting one fault, rerunning February, and leaving that correction in place for the next. A different order would divide the amounts differently but reach the same total. “Listing” is the March 2 run listing. Program lines are those of release 4.2. Sample items are those in the Halden Marsh check of March 4.

| **No.** | **Fault and agreement section**                                                                                                                                                                                                                | **Where in 4.2**                                         | **What shows it**                                                                                                                                                              | **What was changed**                                                                                                                                                                   | **Effect on February (\$)** | **Invoice total after (\$)** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|------------------------------|
|         | **Invoice HMH-202602-00 as issued**                                                                                                                                                                                                            |                                                          |                                                                                                                                                                                |                                                                                                                                                                                        |                             | **171,248.85**               |
| 1       | **Total is not the sum of the lines (6.2).** The invoice total added unrounded amounts. The detail file carries rounded ones.                                                                                                                  | Step 070 total, built at line 258                        | Listing section D: total 171,248.85, detail file 171,245.63, difference 3.22, “out of balance”.                                                                                | The total now adds the rounded lines.                                                                                                                                                  | −3.22                       | 171,245.63                   |
| 2       | **Exact half cents rounded down (6.1).** Ran in Halden Marsh’s favor.                                                                                                                                                                          | Invoice line routine, line 251; rates stored at line 218 | 675 lines were billed one cent short. Sample item 9: 15 cases at 0.415 is 6.225, billed 6.22.                                                                                  | Amounts are calculated in exact decimals. A half cent rounds away from zero.                                                                                                           | +6.75                       | 171,252.38                   |
| 3       | **Negative quantities read as zero (2.1, 3.3).** The warehouse system writes minus 12 as “12-”. The program could not read it and used zero. Stock removed by adjustment stayed on the books, and corrections to case picks were not credited. | Step 010, lines 181–187                                  | Listing section B: 58 such records in February, 375 earlier. Section C: closing pallets 5,188 against 4,939 on the warehouse stock status. Sample items 1, 2, 3, 8 and 10.     | A trailing minus is read as negative. Opening stock falls by 218 pallets (−4,177.60), and 85 cases are credited (−35.32). Closing stock now agrees.                                    | −4,212.92                   | 167,039.46                   |
| 4       | **Opening stock taken a day late (2.1, 2.3).** Recurring storage was charged on stock at the close of February 1, not January 31.                                                                                                              | Step 030, line 240                                       | Listing section C: opening pallets 4,779 against 4,510 on the stock status. Fault 3 explains 218 of the 269, and this fault the other 51.                                      | Opening stock is taken at the close of the prior month. 80 pallets received February 1 are no longer charged twice (−1,498.30). 29 pallets shipped that day are now charged (+530.15). | −968.15                     | 166,071.31                   |
| 5       | **New rates applied to the whole month (5.1).** Every line was priced at the rate in effect on February 28.                                                                                                                                    | Invoice line routine, line 250                           | Listing section D shows only the February 16 rates. Sample items 4 to 7.                                                                                                       | Each line takes the rate on its date of service. Recurring storage −2,677.90, initial storage −637.75, full pallets out −248.85, case picks −169.86.                                   | −3,734.36                   | 162,336.95                   |
| 6       | **Receipts on the 15th charged a half month (2.2).** Ran in Halden Marsh’s favor.                                                                                                                                                              | Step 040, line 267                                       | The program tested for days before the 15th. 10 lots, 50 pallets, were received February 15 and billed at factor 0.5.                                                          | The 15th is included in the full-month period.                                                                                                                                         | +422.83                     | 162,759.78                   |
| 7       | **Order charge made once per lot, not once per order (4.1).**                                                                                                                                                                                  | Step 060, line 108                                       | Listing section D: 2,407 order charges. The warehouse transmittal shows 922 orders shipped. Sample items 11 to 13.                                                             | One charge per order number. 1,485 charges at 4.65 are removed.                                                                                                                        | −6,905.25                   | 155,854.53                   |
| 8       | **An order corrected in a later month would be charged again (4.1).**                                                                                                                                                                          | Step 060, line 107                                       | Found by reading the program, which looked only at lines dated in the billing month. All 922 February orders first shipped in February.                                        | An order is charged only in the month of its first ship date.                                                                                                                          | 0.00                        | 155,854.53                   |
| 9       | **A part pallet on a full-pallet line would be dropped (1.3).**                                                                                                                                                                                | Step 050, line 285                                       | Found by reading the program. Every full-pallet line in February is for whole pallets.                                                                                         | A part pallet counts as one.                                                                                                                                                           | 0.00                        | 155,854.53                   |
| 10      | **Pallet inventory step too slow (7.1).** A change in release 4.1 to tidy lot numbers made the program search the whole transaction history for every lot.                                                                                     | Step 030, lines 75 and 79                                | Listing section A: step 030 took 271.3 of the job’s 272 seconds, over the 60-second limit. The job started at 5:56:58 and the file was sent at 6:02:05, after the 6:00 cutoff. | Lot numbers are tidied once, as the file is loaded, so each lot’s transactions are found directly. The detail file was identical before and after this change alone.                   | 0.00                        | 155,854.53                   |
|         | **Invoice HMH-202602-01, and total of effects**                                                                                                                                                                                                |                                                          |                                                                                                                                                                                |                                                                                                                                                                                        | **−15,394.32**              | **155,854.53**               |

#### Step 030 before and after

| **Run**                      | **Release** | **Computer**    | **Work done (million instructions)** | **Seconds** | **60-second limit** |
|------------------------------|-------------|-----------------|--------------------------------------|-------------|---------------------|
| March 2 production run       | 4.2         | PVDS production | 2,887.6                              | 271.3       | Over                |
| Rerun for comparison         | 4.2         | Test            | 2,887.6                              | 78.2        | Over                |
| Corrected run, HMH-202602-01 | 4.3         | Test            | 1.0                                  | Under 0.1   | Met                 |

The instruction count does not depend on the computer. Release 4.3 has not yet been run on the production computer.

#### Agreement with the warehouse stock status, pallets

|                                     | **Ambient** | **Climate controlled** | **Hazardous** | **Total** |
|-------------------------------------|-------------|------------------------|---------------|-----------|
| Opening, as issued (4.2)            | 3,492       | 575                    | 712           | 4,779     |
| Opening, corrected (4.3)            | 3,325       | 511                    | 674           | 4,510     |
| Warehouse stock status, January 31  | 3,325       | 511                    | 674           | 4,510     |
| Closing, as issued (4.2)            | 3,867       | 562                    | 759           | 5,188     |
| Closing, corrected (4.3)            | 3,702       | 519                    | 718           | 4,939     |
| Warehouse stock status, February 28 | 3,702       | 519                    | 718           | 4,939     |

The 4.3 listing is in balance: the total and the detail file are both \$155,854.53. Orders (922), full pallets shipped (1,426) and net cases picked (11,217) also agree with the warehouse transmittal. All 13 sample items now come to the Halden Marsh figures.

#### Not changed

When the listing is out of balance or shows input exceptions, the program prints the warning but still ends as a normal completion. The March 2 listing carried both warnings and the file was still sent to the portal. Stopping the file would change the production schedule as well as the program, so it is left for PVDS to decide.

## HMH\_202602\_R1\_INVDTL.csv

[Open the file](output/HMH_202602_R1_INVDTL.csv) · CSV table, 486 KB

| INVOICE\_NO | LINE\_NO | CHARGE\_CODE | DESCRIPTION | SVC\_DATE | REFERENCE | LOT\_NO | CLASS | QTY | UOM | RATE | FACTOR | AMOUNT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HMH-202602-01 | 1 | STOR-REC | RECURRING STORAGE | 20260201 | L2507-0769 | L2507-0769 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 2 | STOR-REC | RECURRING STORAGE | 20260201 | L2507-0771 | L2507-0771 | CC | 1 | PLT | 21.350 | 1.0 | 21.35 |
| HMH-202602-01 | 3 | STOR-REC | RECURRING STORAGE | 20260201 | L2507-0781 | L2507-0781 | CC | 4 | PLT | 21.350 | 1.0 | 85.40 |
| HMH-202602-01 | 4 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0046 | L2508-0046 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 5 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0106 | L2508-0106 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 6 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0137 | L2508-0137 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 7 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0171 | L2508-0171 | CC | 10 | PLT | 21.350 | 1.0 | 213.50 |
| HMH-202602-01 | 8 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0177 | L2508-0177 | AM | 8 | PLT | 14.850 | 1.0 | 118.80 |
| HMH-202602-01 | 9 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0244 | L2508-0244 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 10 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0249 | L2508-0249 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 11 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0286 | L2508-0286 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 12 | STOR-REC | RECURRING STORAGE | 20260201 | L2508-0307 | L2508-0307 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 13 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0002 | L2509-0002 | AM | 12 | PLT | 14.850 | 1.0 | 178.20 |
| HMH-202602-01 | 14 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0009 | L2509-0009 | AM | 4 | PLT | 14.850 | 1.0 | 59.40 |
| HMH-202602-01 | 15 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0031 | L2509-0031 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 16 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0033 | L2509-0033 | CC | 5 | PLT | 21.350 | 1.0 | 106.75 |
| HMH-202602-01 | 17 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0046 | L2509-0046 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 18 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0055 | L2509-0055 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 19 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0070 | L2509-0070 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 20 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0080 | L2509-0080 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 21 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0114 | L2509-0114 | AM | 3 | PLT | 14.850 | 1.0 | 44.55 |
| HMH-202602-01 | 22 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0117 | L2509-0117 | AM | 3 | PLT | 14.850 | 1.0 | 44.55 |
| HMH-202602-01 | 23 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0124 | L2509-0124 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 24 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0125 | L2509-0125 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 25 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0127 | L2509-0127 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 26 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0129 | L2509-0129 | AM | 2 | PLT | 14.850 | 1.0 | 29.70 |
| HMH-202602-01 | 27 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0132 | L2509-0132 | HZ | 2 | PLT | 29.750 | 1.0 | 59.50 |
| HMH-202602-01 | 28 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0143 | L2509-0143 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 29 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0147 | L2509-0147 | CC | 2 | PLT | 21.350 | 1.0 | 42.70 |
| HMH-202602-01 | 30 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0148 | L2509-0148 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 31 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0152 | L2509-0152 | AM | 10 | PLT | 14.850 | 1.0 | 148.50 |
| HMH-202602-01 | 32 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0160 | L2509-0160 | CC | 1 | PLT | 21.350 | 1.0 | 21.35 |
| HMH-202602-01 | 33 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0169 | L2509-0169 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 34 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0174 | L2509-0174 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 35 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0175 | L2509-0175 | AM | 2 | PLT | 14.850 | 1.0 | 29.70 |
| HMH-202602-01 | 36 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0176 | L2509-0176 | AM | 4 | PLT | 14.850 | 1.0 | 59.40 |
| HMH-202602-01 | 37 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0177 | L2509-0177 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 38 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0189 | L2509-0189 | AM | 2 | PLT | 14.850 | 1.0 | 29.70 |
| HMH-202602-01 | 39 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0193 | L2509-0193 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 40 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0244 | L2509-0244 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 41 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0273 | L2509-0273 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 42 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0275 | L2509-0275 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 43 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0276 | L2509-0276 | CC | 4 | PLT | 21.350 | 1.0 | 85.40 |
| HMH-202602-01 | 44 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0279 | L2509-0279 | CC | 8 | PLT | 21.350 | 1.0 | 170.80 |
| HMH-202602-01 | 45 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0281 | L2509-0281 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 46 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0285 | L2509-0285 | AM | 4 | PLT | 14.850 | 1.0 | 59.40 |
| HMH-202602-01 | 47 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0297 | L2509-0297 | CC | 12 | PLT | 21.350 | 1.0 | 256.20 |
| HMH-202602-01 | 48 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0298 | L2509-0298 | HZ | 12 | PLT | 29.750 | 1.0 | 357.00 |
| HMH-202602-01 | 49 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0314 | L2509-0314 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 50 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0321 | L2509-0321 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 51 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0325 | L2509-0325 | AM | 6 | PLT | 14.850 | 1.0 | 89.10 |
| HMH-202602-01 | 52 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0327 | L2509-0327 | AM | 6 | PLT | 14.850 | 1.0 | 89.10 |
| HMH-202602-01 | 53 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0337 | L2509-0337 | AM | 5 | PLT | 14.850 | 1.0 | 74.25 |
| HMH-202602-01 | 54 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0348 | L2509-0348 | CC | 7 | PLT | 21.350 | 1.0 | 149.45 |
| HMH-202602-01 | 55 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0349 | L2509-0349 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 56 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0351 | L2509-0351 | CC | 3 | PLT | 21.350 | 1.0 | 64.05 |
| HMH-202602-01 | 57 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0352 | L2509-0352 | AM | 1 | PLT | 14.850 | 1.0 | 14.85 |
| HMH-202602-01 | 58 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0361 | L2509-0361 | CC | 5 | PLT | 21.350 | 1.0 | 106.75 |
| HMH-202602-01 | 59 | STOR-REC | RECURRING STORAGE | 20260201 | L2509-0365 | L2509-0365 | AM | 7 | PLT | 14.850 | 1.0 | 103.95 |

… (4,876 more rows in the original file)

## HMH\_202602\_R1\_PRTOUT.txt

[Open the file](output/HMH_202602_R1_PRTOUT.txt) · text, 6 KB

```
PALO VERDE DISTRIBUTION SERVICES            STGBILL 4.3   ACCT HMH  PERIOD 202602  REV 1                    PAGE    1
SECTION A   STEP STATISTICS
----------------------------------------------------------------------------------------------------------------------
STEP                                        ROWS OUT    VM INSTR (M)   ELAPSED SEC
010   LOAD WMS EXTRACT                        26,627             0.6           0.1
020   LOAD RATE TABLE                             19             0.0           0.0
030   PALLET INVENTORY                         1,792             1.0           0.0
040   STORAGE                                  1,222             0.1           0.0
050   INBOUND / OUTBOUND HANDLING              2,791             0.2           0.0
060   ORDER PROCESSING                           922             0.6           0.0
070   INVOICE DETAIL                           4,935             0.0           0.0

ACCESS PATHS
  STEP 030  SCAN l USING INDEX ix_lot_no
  STEP 030  CORRELATED SCALAR SUBQUERY 1
  STEP 030  SEARCH t USING INDEX ix_txn_lot (lot_no=?)
  STEP 030  CORRELATED SCALAR SUBQUERY 2
  STEP 030  SEARCH t USING INDEX ix_txn_lot (lot_no=?)
  STEP 050  SEARCH t USING INDEX ix_txn_date (txn_date>? AND txn_date<?)
  STEP 050  SEARCH l USING INDEX ix_lot_no (lot_no=?)
  STEP 050  USE TEMP B-TREE FOR LAST TERM OF ORDER BY
  STEP 060  SEARCH txn USING INDEX ix_txn_date (txn_date<?)
  STEP 060  USE TEMP B-TREE FOR GROUP BY
  STEP 060  USE TEMP B-TREE FOR ORDER BY

PALO VERDE DISTRIBUTION SERVICES            STGBILL 4.3   ACCT HMH  PERIOD 202602  REV 1                    PAGE    2
SECTION B   INPUT EXCEPTIONS
----------------------------------------------------------------------------------------------------------------------
FILE       REC  TXN NO    DATE      FIELD   VALUE     ACTION

EXCEPTIONS THIS PERIOD      0
EXCEPTIONS PRIOR PERIODS    0   (NOT LISTED)

PALO VERDE DISTRIBUTION SERVICES            STGBILL 4.3   ACCT HMH  PERIOD 202602  REV 1                    PAGE    3
SECTION C   INPUT COUNTS AND PALLET INVENTORY
----------------------------------------------------------------------------------------------------------------------
LOT RECORDS READ             3,457
TRANSACTION RECORDS READ    23,170

PALLETS ON HAND                       AM        CC        HZ       TOTAL
OPENING                            3,325       511       674       4,510
CLOSING                            3,702       519       718       4,939

PALO VERDE DISTRIBUTION SERVICES            STGBILL 4.3   ACCT HMH  PERIOD 202602  REV 1                    PAGE    4
SECTION D   INVOICE CONTROL   HMH-202602-01
----------------------------------------------------------------------------------------------------------------------
CHARGE                            CLASS      RATE  FACTOR   LINES         QTY          AMOUNT
STOR-REC  RECURRING STORAGE       AM       14.850     1.0     644       3,325       49,376.25
STOR-REC  RECURRING STORAGE       CC       21.350     1.0     102         511       10,909.85
STOR-REC  RECURRING STORAGE       HZ       29.750     1.0     113         674       20,051.50
                                                                                  80,337.60 *
STOR-INI  INITIAL STORAGE         AM       14.850     1.0     130         789       11,716.65
STOR-INI  INITIAL STORAGE         AM       15.350     0.5     126         733        5,625.98
STOR-INI  INITIAL STORAGE         CC       21.350     1.0      36         222        4,739.70
STOR-INI  INITIAL STORAGE         CC       22.150     0.5      24         138        1,528.39
STOR-INI  INITIAL STORAGE         HZ       29.750     1.0      17          89        2,647.75
STOR-INI  INITIAL STORAGE         HZ       30.650     0.5      30         183        2,804.51
                                                                                  29,062.98 *
HAND-INP  INBOUND, PALLETIZED     AM        7.900     1.0     192       1,160        9,164.00
HAND-INP  INBOUND, PALLETIZED     CC        7.900     1.0      44         270        2,133.00
HAND-INP  INBOUND, PALLETIZED     HZ        7.900     1.0      34         200        1,580.00
                                                                                  12,877.00 *
HAND-INF  INBOUND, FLOOR LOADED   AM        0.475     1.0      64      17,625        8,371.91
HAND-INF  INBOUND, FLOOR LOADED   CC        0.475     1.0      16       3,211        1,525.23
HAND-INF  INBOUND, FLOOR LOADED   HZ        0.475     1.0      13       6,083        2,889.43
                                                                                  12,786.57 *
HAND-OUP  OUTBOUND, FULL PALLET   AM        8.250     1.0     261         463        3,819.75
HAND-OUP  OUTBOUND, FULL PALLET   AM        8.600     1.0     271         484        4,162.40
HAND-OUP  OUTBOUND, FULL PALLET   CC        8.250     1.0      85         149        1,229.25
HAND-OUP  OUTBOUND, FULL PALLET   CC        8.600     1.0      75         129        1,109.40
HAND-OUP  OUTBOUND, FULL PALLET   HZ        8.250     1.0      56          99          816.75
HAND-OUP  OUTBOUND, FULL PALLET   HZ        8.600     1.0      60         102          877.20
                                                                                  12,014.75 *
HAND-OUC  OUTBOUND, CASE PICK     AM        0.385     1.0     537       3,720        1,433.21
HAND-OUC  OUTBOUND, CASE PICK     AM        0.415     1.0     547       3,717        1,543.59
HAND-OUC  OUTBOUND, CASE PICK     CC        0.385     1.0     173       1,228          473.17
HAND-OUC  OUTBOUND, CASE PICK     CC        0.415     1.0     129         950          394.49
HAND-OUC  OUTBOUND, CASE PICK     HZ        0.385     1.0     103         714          275.10
HAND-OUC  OUTBOUND, CASE PICK     HZ        0.415     1.0     131         888          368.77
                                                                                   4,488.33 *
ORD-PROC  ORDER PROCESSING        *         4.650     1.0     922         922        4,287.30
                                                                                   4,287.30 *

INVOICE TOTAL                                                                      155,854.53
DETAIL FILE FOOTING                                                                155,854.53
DIFFERENCE                                                                               0.00
IN BALANCE

DETAIL LINES WRITTEN  4,935
END OF LISTING
```

## stgbill.py

[Open the file](output/stgbill.py) · Python code, 19 KB

```
#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# PROGRAM   STGBILL      STORAGE AND HANDLING BILLING, CONTRACT ACCOUNTS
# OWNER     BILLING SYSTEMS, PALO VERDE DISTRIBUTION SERVICES
# SCHEDULE  MONTHLY, FIRST BUSINESS DAY, AFTER WMS EXTRACT WMSX210
#
# USAGE     python3 stgbill.py --acct HMH --period 202602 --rev 0
#                  --lots  HMH_LOTS_20260301.csv
#                  --txns  HMH_TXNS_20260301.csv
#                  --rates HMH_RATES.csv
#                  --out   .
#
# OUTPUT    <acct>_<period>_R<rev>_INVDTL.csv   INVOICE DETAIL, TO CUSTOMER
#           <acct>_<period>_R<rev>_PRTOUT.txt   RUN LISTING, TO BILLING OPS
#
# STEPS     010 LOAD WMS EXTRACT          050 INBOUND / OUTBOUND HANDLING
#           020 LOAD RATE TABLE           060 ORDER PROCESSING
#           030 PALLET INVENTORY          070 INVOICE DETAIL AND LISTING
#           040 STORAGE
#
# CHANGE LOG
#  4.0  2025-07-28  JLOPEZ    HMH ACCOUNT ADDED. FIRST PERIOD 202507.
#  4.1  2025-11-12  ASNYDER   UPPER/TRIM ON LOT NUMBER IN STEP 030, RF GUNS
#                             SENDING LOWER CASE AND PADDED LOT NUMBERS.
#  4.2  2026-02-20  JLOPEZ    AMENDMENT 1 RATES. RATE TABLE NOW CARRIES
#                             EFFECTIVE DATES. LOADER AND STEPS 040-070
#                             REWRITTEN.
#  4.3  2026-03-09  JPEREZ    CORRECTIONS TO EXHIBIT B AFTER INVOICE
#                             HMH-202602-00.
#                             010  TRAILING MINUS READ AS NEGATIVE, WAS SET
#                                  TO ZERO. LOT NUMBER UPPER/TRIM MOVED HERE
#                                  FROM STEPS 030 AND 050 SO THAT STEP 030
#                                  USES THE LOT INDEX AGAIN (SLOW SINCE 4.1).
#                             030  OPENING PALLETS AS OF LAST DAY OF PRIOR
#                                  MONTH, WAS FIRST DAY OF BILLING MONTH.
#                             040  RECEIPTS ON THE 15TH PAY A FULL MONTH.
#                             050  FULL PALLET LINE, PART PALLET COUNTS AS
#                                  ONE, WAS DROPPED.
#                             060  ONE CHARGE PER ORDER, WAS PER ORDER AND
#                                  LOT. CHARGED ONLY IN MONTH OF FIRST SHIP
#                                  DATE.
#                             ALL  RATE IN EFFECT ON DATE OF SERVICE, WAS
#                                  MONTH END. DECIMAL ARITHMETIC, HALF CENT
#                                  AWAY FROM ZERO.
#                             070  INVOICE TOTAL IS SUM OF ROUNDED LINES.
# ---------------------------------------------------------------------------
import argparse
import calendar
import csv
import datetime
import os
import sqlite3
import sys
import time
from decimal import ROUND_HALF_UP, Decimal

VERSION = "4.3"
STEP_LIMIT_SEC = 60         # OPERATIONS STANDARD, ANY ONE STEP
LINES_PER_PAGE = 58
VM_TICK = 100000            # SQLITE VM INSTRUCTIONS PER PROGRESS CALLBACK

DESCR = {
    "STOR-REC": "RECURRING STORAGE",
    "STOR-INI": "INITIAL STORAGE",
    "HAND-INP": "INBOUND, PALLETIZED",
    "HAND-INF": "INBOUND, FLOOR LOADED",
    "HAND-OUP": "OUTBOUND, FULL PALLET",
    "HAND-OUC": "OUTBOUND, CASE PICK",
    "ORD-PROC": "ORDER PROCESSING",
}
UOM = {
    "STOR-REC": "PLT", "STOR-INI": "PLT", "HAND-INP": "PLT",
    "HAND-INF": "CS", "HAND-OUP": "PLT", "HAND-OUC": "CS", "ORD-PROC": "ORD",
}
CLASSES = ("AM", "CC", "HZ")
CENT = Decimal("0.01")
FULL, HALF = Decimal("1.0"), Decimal("0.5")

SCHEMA = """
CREATE TABLE lot (
    lot_no TEXT, rcpt_no TEXT, rcpt_date TEXT, sku TEXT, class TEXT,
    pallets INTEGER, cases INTEGER, cases_per_plt INTEGER, load_type TEXT);
CREATE TABLE txn (
    txn_no TEXT, txn_date TEXT, order_no TEXT, lot_no TEXT, txn_type TEXT,
    pick_type TEXT, cases INTEGER, status TEXT);
CREATE TABLE rate (
    charge_code TEXT, class TEXT, eff_date TEXT, rate TEXT);
CREATE INDEX ix_lot_no   ON lot (lot_no);
CREATE INDEX ix_txn_lot  ON txn (lot_no);
CREATE INDEX ix_txn_date ON txn (txn_date);
"""

SQL_ONHAND = """
SELECT l.lot_no, l.class, l.cases_per_plt,
       l.cases
       - COALESCE((SELECT SUM(t.cases) FROM txn t
                    WHERE t.lot_no = l.lot_no
                      AND t.txn_type = 'SHP' AND t.status = 'A'
                      AND t.txn_date <= :asof), 0)
       + COALESCE((SELECT SUM(t.cases) FROM txn t
                    WHERE t.lot_no = l.lot_no
                      AND t.txn_type = 'ADJ' AND t.status = 'A'
                      AND t.txn_date <= :asof), 0) AS cases_oh
  FROM lot l
 WHERE l.rcpt_date <= :asof
 ORDER BY l.lot_no
"""

SQL_RECEIPTS = """
SELECT lot_no, rcpt_no, rcpt_date, class, pallets, cases, load_type
  FROM lot
 WHERE rcpt_date BETWEEN :start AND :end
 ORDER BY rcpt_date, lot_no
"""

SQL_OUTBOUND = """
SELECT t.txn_no, t.txn_date, t.order_no, l.lot_no, t.pick_type, t.cases,
       l.class, l.cases_per_plt
  FROM txn t JOIN lot l ON l.lot_no = t.lot_no
 WHERE t.txn_type = 'SHP' AND t.status = 'A'
   AND t.txn_date BETWEEN :start AND :end
 ORDER BY t.txn_date, t.txn_no
"""

SQL_ORDERS = """
SELECT order_no, MIN(txn_date) AS ship_date
  FROM txn
 WHERE txn_type = 'SHP' AND status = 'A'
   AND txn_date <= :end
 GROUP BY order_no
HAVING MIN(txn_date) >= :start
 ORDER BY ship_date, order_no
"""

SQL_RATE = """
SELECT rate FROM rate
 WHERE charge_code = ? AND class IN (?, '*') AND eff_date <= ?
 ORDER BY eff_date DESC LIMIT 1
"""


class Listing:
    """132-COLUMN PAGED LISTING."""

    def __init__(self, acct, period, rev):
        self.head = "PALO VERDE DISTRIBUTION SERVICES"
        self.sub = "ACCT %s  PERIOD %s  REV %s" % (acct, period, rev)
        self.lines, self.page, self.left, self.title = [], 0, 0, ""

    def new_page(self, title):
        self.page += 1
        self.title = title
        if self.page > 1:
            self.lines.append("\f")
        self.lines.append("%-44s%-64s%s" % (
            self.head, "STGBILL %s   %s" % (VERSION, self.sub),
            "PAGE %4d" % self.page))
        self.lines.append(title)
        self.lines.append("-" * 118)
        self.left = LINES_PER_PAGE - 3

    def put(self, text=""):
        if self.left <= 0:
            self.new_page(self.title)
        self.lines.append(text)
        self.left -= 1

    def save(self, path):
        with open(path, "w", encoding="ascii", newline="\n") as f:
            f.write("\n".join(self.lines) + "\n")


class StgBill:

    def __init__(self, args):
        self.a = args
        y, m = int(args.period[:4]), int(args.period[4:])
        self.start = "%04d%02d01" % (y, m)
        self.prior_end = (datetime.date(y, m, 1)
                          - datetime.timedelta(days=1)).strftime("%Y%m%d")
        self.end = "%04d%02d%02d" % (y, m, calendar.monthrange(y, m)[1])
        self.invoice = "%s-%s-%02d" % (args.acct, args.period, args.rev)
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(SCHEMA)
        self.ticks = 0
        self.db.set_progress_handler(self.on_tick, VM_TICK)
        self.exceptions = []
        self.detail = []
        self.summary = {}
        self.inventory = {}
        self.counts = {}
        self.stats = []

    # -- STEP CONTROL -------------------------------------------------------
    def on_tick(self):
        self.ticks += 1
        return 0

    def step(self, step_no, title, func):
        t0, k0 = time.perf_counter(), self.ticks
        rows = func()
        self.stats.append((step_no, title, rows, self.ticks - k0,
                           time.perf_counter() - t0))

    # -- 010 ----------------------------------------------------------------
    def to_int(self, value, fname, rec, key, date):
        """WMS NEGATIVES CARRY A TRAILING MINUS, 12- IS MINUS TWELVE."""
        text = value.strip()
        try:
            if text.endswith("-") and text[:-1].isdigit():
                return -int(text[:-1])
            return int(text)
        except ValueError:
            self.exceptions.append((fname, rec, key, date, "CASES", text))
            return 0

    @staticmethod
    def to_lot(value):
        """LOT NUMBER IN ONE FORM, SO THE STEPS CAN USE THE LOT INDEXES."""
        return value.strip().upper()

    def load_extract(self):
        n = 0
        with open(self.a.lots, newline="") as f:
            for rec, r in enumerate(csv.DictReader(f), 1):
                self.db.execute("INSERT INTO lot VALUES (?,?,?,?,?,?,?,?,?)", (
                    self.to_lot(r["LOT_NO"]), r["RCPT_NO"], r["RCPT_DATE"],
                    r["SKU"], r["CLASS"], int(r["PALLETS"]), int(r["CASES"]),
                    int(r["CASES_PER_PLT"]), r["LOAD_TYPE"]))
                n += 1
        self.counts["LOTS"] = n
        with open(self.a.txns, newline="") as f:
            for rec, r in enumerate(csv.DictReader(f), 1):
                cases = self.to_int(r["CASES"], "TXNS", rec, r["TXN_NO"],
                                    r["TXN_DATE"])
                self.db.execute("INSERT INTO txn VALUES (?,?,?,?,?,?,?,?)", (
                    r["TXN_NO"], r["TXN_DATE"], r["ORDER_NO"],
                    self.to_lot(r["LOT_NO"]), r["TXN_TYPE"], r["PICK_TYPE"],
                    cases, r["STATUS"]))
                n += 1
        self.counts["TXNS"] = n - self.counts["LOTS"]
        self.db.commit()
        return n

    # -- 020 ----------------------------------------------------------------
    def load_rates(self):
        n = 0
        with open(self.a.rates, newline="") as f:
            for r in csv.DictReader(f):
                self.db.execute("INSERT INTO rate VALUES (?,?,?,?)", (
                    r["CHARGE_CODE"], r["CLASS"], r["EFF_DATE"],
                    r["RATE"].strip()))
                n += 1
        self.db.commit()
        return n

    def get_rate(self, code, cls, as_of):
        row = self.db.execute(SQL_RATE, (code, cls, as_of)).fetchone()
        if row is None:
            sys.exit("STGBILL: NO RATE FOR %s %s AT %s" % (code, cls, as_of))
        return Decimal(row[0])

    # -- 030 ----------------------------------------------------------------
    def onhand(self, as_of):
        """PALLETS ON HAND BY LOT. A PART PALLET COUNTS AS A PALLET."""
        out = []
        for lot_no, cls, cpp, cases in self.db.execute(
                SQL_ONHAND, {"asof": as_of}):
            if cases > 0:
                out.append((lot_no, cls, -(-cases // cpp)))
        return out

    def pallet_inventory(self):
        self.opening = self.onhand(self.prior_end)
        self.closing = self.onhand(self.end)
        for name, rows in (("OPEN", self.opening), ("CLOSE", self.closing)):
            for cls in CLASSES:
                self.inventory[name, cls] = sum(
                    p for _, c, p in rows if c == cls)
        return len(self.opening) + len(self.closing)

    # -- INVOICE LINE -------------------------------------------------------
    def add_line(self, code, svc_date, ref, lot_no, cls, qty, factor=FULL):
        rate = self.get_rate(code, cls, svc_date)
        amount = (qty * rate * factor).quantize(CENT, ROUND_HALF_UP)
        self.detail.append((code, svc_date, ref, lot_no, cls, qty, rate,
                            factor, amount))
        key = (code, cls, rate, factor)
        s = self.summary.setdefault(key, [0, 0, Decimal(0)])
        s[0] += 1
        s[1] += qty
        s[2] += amount

    # -- 040 ----------------------------------------------------------------
    def storage(self):
        n0 = len(self.detail)
        for lot_no, cls, pallets in self.opening:
            self.add_line("STOR-REC", self.start, lot_no, lot_no, cls, pallets)
        for lot_no, rcpt, date, cls, pallets, cases, load in self.db.execute(
                SQL_RECEIPTS, {"start": self.start, "end": self.end}).fetchall():
            factor = FULL if int(date[6:]) <= 15 else HALF
            self.add_line("STOR-INI", date, rcpt, lot_no, cls, pallets, factor)
        return len(self.detail) - n0

    # -- 050 ----------------------------------------------------------------
    def handling(self):
        n0 = len(self.detail)
        span = {"start": self.start, "end": self.end}
        for lot_no, rcpt, date, cls, pallets, cases, load in self.db.execute(
                SQL_RECEIPTS, span).fetchall():
            if load == "F":
                self.add_line("HAND-INF", date, rcpt, lot_no, cls, cases)
            else:
                self.add_line("HAND-INP", date, rcpt, lot_no, cls, pallets)
        for txn, date, order, lot_no, pick, cases, cls, cpp in self.db.execute(
                SQL_OUTBOUND, span).fetchall():
            if pick == "FP":
                self.add_line("HAND-OUP", date, order, lot_no, cls,
                              -(-cases // cpp))
            else:
                self.add_line("HAND-OUC", date, order, lot_no, cls, cases)
        return len(self.detail) - n0

    # -- 060 ----------------------------------------------------------------
    def order_processing(self):
        n0 = len(self.detail)
        for order, date in self.db.execute(
                SQL_ORDERS, {"start": self.start, "end": self.end}).fetchall():
            self.add_line("ORD-PROC", date, order, "", "*", 1)
        return len(self.detail) - n0

    # -- 070 ----------------------------------------------------------------
    def write_detail(self):
        path = os.path.join(self.a.out, "%s_%s_R%d_INVDTL.csv" % (
            self.a.acct, self.a.period, self.a.rev))
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["INVOICE_NO", "LINE_NO", "CHARGE_CODE", "DESCRIPTION",
                        "SVC_DATE", "REFERENCE", "LOT_NO", "CLASS", "QTY",
                        "UOM", "RATE", "FACTOR", "AMOUNT"])
            for i, d in enumerate(self.detail, 1):
                code, date, ref, lot_no, cls, qty, rate, factor, amount = d
                w.writerow([self.invoice, i, code, DESCR[code], date, ref,
                            lot_no, cls, qty, UOM[code], "%.3f" % rate,
                            "%.1f" % factor, "%.2f" % amount])
        return len(self.detail)

    def print_listing(self):
        p = Listing(self.a.acct, self.a.period, self.a.rev)

        p.new_page("SECTION A   STEP STATISTICS")
        p.put("%-6s%-34s%12s%16s%14s" % (
            "STEP", "", "ROWS OUT", "VM INSTR (M)", "ELAPSED SEC"))
        for no, title, rows, ticks, sec in self.stats:
            flag = ("   *** WARNING  OVER %d SEC STEP LIMIT" % STEP_LIMIT_SEC
                    if sec > STEP_LIMIT_SEC else "")
            p.put("%-6s%-34s%12s%16s%14.1f%s" % (
                no, title, "{:,}".format(rows),
                "{:,.1f}".format(ticks * VM_TICK / 1e6), sec, flag))
        p.put()
        p.put("ACCESS PATHS")
        for no, sql in (("030", SQL_ONHAND), ("050", SQL_OUTBOUND),
                        ("060", SQL_ORDERS)):
            names = {"asof": self.end, "start": self.start, "end": self.end}
            for row in self.db.execute("EXPLAIN QUERY PLAN " + sql, names):
                p.put("  STEP %s  %s" % (no, row[3]))

        p.new_page("SECTION B   INPUT EXCEPTIONS")
        p.put("%-6s%8s  %-10s%-10s%-8s%-10s%s" % (
            "FILE", "REC", "TXN NO", "DATE", "FIELD", "VALUE", "ACTION"))
        prior = 0
        for fname, rec, key, date, field, text in self.exceptions:
            if date < self.start:
                prior += 1
                continue
            p.put("%-6s%8d  %-10s%-10s%-8s%-10s%s" % (
                fname, rec, key, date, field, text,
                "NOT NUMERIC, SET TO ZERO"))
        p.put()
        p.put("EXCEPTIONS THIS PERIOD %6d" % (len(self.exceptions) - prior))
        p.put("EXCEPTIONS PRIOR PERIODS %4d   (NOT LISTED)" % prior)

        p.new_page("SECTION C   INPUT COUNTS AND PALLET INVENTORY")
        p.put("LOT RECORDS READ          %8s" % "{:,}".format(
            self.counts["LOTS"]))
        p.put("TRANSACTION RECORDS READ  %8s" % "{:,}".format(
            self.counts["TXNS"]))
        p.put()
        p.put("%-30s%10s%10s%10s%12s" % (("PALLETS ON HAND",) + CLASSES
                                         + ("TOTAL",)))
        for name, label in (("OPEN", "OPENING"), ("CLOSE", "CLOSING")):
            v = [self.inventory[name, c] for c in CLASSES]
            p.put("%-30s%10s%10s%10s%12s" % tuple(
                [label] + ["{:,}".format(x) for x in v + [sum(v)]]))

        p.new_page("SECTION D   INVOICE CONTROL   %s" % self.invoice)
        p.put("%-10s%-24s%-6s%9s%8s%8s%12s%16s" % (
            "CHARGE", "", "CLASS", "RATE", "FACTOR", "LINES", "QTY",
            "AMOUNT"))
        order = list(DESCR)
        total, last, sub = Decimal(0), None, Decimal(0)
        for key in sorted(self.summary,
                          key=lambda k: (order.index(k[0]), k[1:])):
            code, cls, rate, factor = key
            if last is not None and code != last:
                p.put("%77s%16s" % ("", "{:,.2f}".format(sub) + " *"))
                sub = Decimal(0)
            n, qty, amt = self.summary[key]
            p.put("%-10s%-24s%-6s%9.3f%8.1f%8s%12s%16s" % (
                code, DESCR[code], cls, rate, factor, "{:,}".format(n),
                "{:,}".format(qty), "{:,.2f}".format(amt)))
            total, sub, last = total + amt, sub + amt, code
        p.put("%77s%16s" % ("", "{:,.2f}".format(sub) + " *"))
        foot = sum(d[8] for d in self.detail)
        p.put()
        p.put("%-40s%53s" % ("INVOICE TOTAL", "{:,.2f}".format(total)))
        p.put("%-40s%53s" % ("DETAIL FILE FOOTING", "{:,.2f}".format(foot)))
        diff = round(total, 2) - round(foot, 2)
        p.put("%-40s%53s" % ("DIFFERENCE", "{:,.2f}".format(diff)))
        p.put("*** OUT OF BALANCE ***" if abs(diff) >= 0.005 else "IN BALANCE")
        p.put()
        p.put("DETAIL LINES WRITTEN  %s" % "{:,}".format(len(self.detail)))
        p.put("END OF LISTING")
        p.save(os.path.join(self.a.out, "%s_%s_R%d_PRTOUT.txt" % (
            self.a.acct, self.a.period, self.a.rev)))

    def run(self):
        self.step("010", "LOAD WMS EXTRACT", self.load_extract)
        self.step("020", "LOAD RATE TABLE", self.load_rates)
        self.step("030", "PALLET INVENTORY", self.pallet_inventory)
        self.step("040", "STORAGE", self.storage)
        self.step("050", "INBOUND / OUTBOUND HANDLING", self.handling)
        self.step("060", "ORDER PROCESSING", self.order_processing)
        self.step("070", "INVOICE DETAIL", self.write_detail)
        self.print_listing()


def main():
    ap = argparse.ArgumentParser(description="Storage and handling billing")
    ap.add_argument("--acct", required=True)
    ap.add_argument("--period", required=True, help="YYYYMM")
    ap.add_argument("--rev", type=int, default=0)
    ap.add_argument("--lots", required=True)
    ap.add_argument("--txns", required=True)
    ap.add_argument("--rates", required=True)
    ap.add_argument("--out", default=".")
    StgBill(ap.parse_args()).run()


if __name__ == "__main__":
    main()
```
