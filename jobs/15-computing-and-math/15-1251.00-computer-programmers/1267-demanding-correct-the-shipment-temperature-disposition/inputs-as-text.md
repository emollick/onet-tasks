# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHANGES.txt

[Open the file](inputs/CHANGES.txt) · text, 1 KB

```
TempCheck - change record
Kept by Applications. Newest first.

1.6   2026-05-08   LW
      Run no longer stops when a logger file can't be opened. The file is
      skipped and the rest carry on. Asked for by the night desk after the
      28 April run died at 2 a.m. Use -v to see what was skipped.

1.5   2026-05-04   LW
      Gap limit 60 -> 30 for Rev 5 of QA-TMP-014 (config.json).

1.4   2026-03-30   LW
      Criotracks can now also be downloaded on the Miami office PC, which
      writes US dates. Reader tries month first, then day first.
      Tried on one file from each PC.

1.3   2026-03-02   LW
      Exposure ledger. lot_ledger.csv takes over from Olivia's lot sheet.
      She loaded the opening balances.

1.2   2026-02-20   LW
      CC-26-011, AVL only: the first 20 minutes after pickup do not count
      toward minutes above for 2-8 product. Their passive shippers are
      closed up on our dock with the logger already in the lid, so it reads
      room air. Min, max, freeze, ceiling, gap still look at the whole
      window. Approved B. Mitchell 2026-02-19.

1.1   2026-02-06   LW
      Calibration errors from calibration.csv. Reader for Sentinel files in
      deg F.

1.0   2026-01-19   LW
      First release. Nine January shipments (MIA, BOG, SCL) compared with
      Olivia's spreadsheets, all agreed. Run on the Applications PC with
      Python 3.12, standard library only.
```

## QA-TMP-014\_Rev5.docx

[Open the file](inputs/QA-TMP-014_Rev5.docx) · Word document, 41 KB

**Temperature Review and Disposition of Shipments**

| Document | QA-TMP-014               | Revision    | 5                                |
|----------|--------------------------|-------------|----------------------------------|
| Owner    | Quality Assurance        | Effective   | 1 May 2026                       |
| Prepared | O. Nelson, QA Specialist | Approved    | B. Mitchell, Director of Quality |
| Replaces | Rev 4 (12 January 2026)  | Next review | May 2028                         |

#### 1 Purpose and scope

1.1 This procedure sets out how the temperature record of every customer shipment is reviewed and how the shipment is dispositioned RELEASE, HOLD or REJECT. It covers all healthcare freight moved by Tequesta BioLogistics between Miami and our Latin American and Caribbean stations.

1.2 The figures are worked out by the TempCheck program. QA may run it for any period, and may run a period again when late records come in. The program works to this procedure. Where the two differ, this procedure applies.

1.3 QA makes the final decision on every HOLD and REJECT. A HOLD is cleared or converted only by a signed QA review.

#### 2 Definitions

| **Term**              | **Meaning**                                                                                                                                |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Custody window        | From pickup at the first station up to, but not including, delivery at the last station on the shipment line.                              |
| Corrected reading     | A logger reading in °C, corrected for calibration error and rounded as in 4.3. All limits are applied to corrected readings.               |
| Sampling interval     | The normal interval given in the logger file header. A NordLog in alarm samples faster; its sampling interval is still the normal one.     |
| Minutes above / below | Time in the custody window with the corrected reading over the high limit / under the low limit. A reading equal to the limit is in range. |
| Usable record         | At least one reading that covers part of the custody window (3.4, 5.1).                                                                    |
| Goods exposure        | Minutes above the high limit that the goods in this shipment have gathered since the manufacturer released the lot (section 7).            |

#### 3 Times

3.1 Pickup and delivery are entered in the WMS from the waybill, in the local time of the station named, as read off the clock on the wall.

3.2 A logger file states in its header the clock it was recorded on, its date order where that can vary, and its unit. The header governs for the whole file. Loggers are set up at several stations and by several people, so no setting may be assumed from the make of logger.

3.3 All comparison and arithmetic is done in UTC.

3.4 If a file does not state its clock, or if the clock it states puts no reading in the custody window, the record cannot be placed in time. It is then not a usable record. Nobody may shift or infer the clock to make it fit; that is a matter for QA review.

3.5 Some loggers are downloaded more than once, at a hub and again at destination, and the logger may have overwritten its oldest readings by then. All downloads are used together. Where two downloads hold a reading for the same moment, the later download counts.

#### 4 Correcting the readings

4.1 Each reading is corrected for the calibration error on the certificate in force for that logger on the day custody began, by the local date at the pickup station. A certificate is in force from its date until the next one for the same logger. The register is calibration.csv.

4.2 Certificate errors are in the unit shown on the certificate. A logger may be downloaded in a different unit.

4.3 The corrected reading in °C is rounded once, at the end, to one decimal. Halves round away from zero.

#### 5 Time out of range

5.1 A reading covers the time from its own timestamp to the next reading of the same logger. If the next reading is more than two sampling intervals later, it covers one sampling interval only.

5.2 Only time inside the custody window counts. The reading in force at pickup covers the first part of the window, even though it was taken before pickup. The moment of delivery is treated as a next reading for the purpose of 5.1.

5.3 Minimum and maximum are taken over the readings that cover any part of the custody window.

5.4 Minutes above and minutes below are the total minutes covered by readings over the high limit and under the low limit.

5.5 Where a shipment has more than one logger, every figure is worked out for each logger on its own and the worst logger counts, figure by figure. A logger without a usable record is left out of the figures and reported as NO-RECORD.

#### 6 Gaps and mean kinetic temperature

6.1 A gap is any unbroken stretch of the custody window, at the start, in the middle or at the end, that no reading covers. The longest gap is reported in minutes.

6.2 The gap limit is 30 minutes for shipments whose custody began on or after 1 May 2026, by the local date at the pickup station. It is 60 minutes for shipments that began earlier.

6.3 Mean kinetic temperature (MKT) is worked out for 15–25 °C products only, by the USP formula with ΔH = 83.144 kJ/mol, from the corrected readings. Each reading is weighted by the time it covers. MKT is rounded to one decimal.

#### 7 Goods exposure and the ledger

7.1 Goods exposure is the sum of: the opening balance of the lot; minutes above on every earlier shipment the same goods travelled on; minutes above on this shipment; and any adjustments booked by QA against those shipments or this one.

7.2 The earlier shipment is given in the goods_from column of the WMS export. It may itself have an earlier shipment, and it may have moved in an earlier month. Cartons of one lot that travelled separately do not share exposure with each other.

7.3 lot_ledger.csv holds OPEN entries (the manufacturer’s opening balance for a lot), ADJ entries (exposure outside transit that QA has booked against a shipment) and RUN entries (written by the program). OPEN and ADJ entries are QA records and are never changed by the program. ADJ minutes count toward goods exposure only, not toward minutes above on the shipment.

#### 8 Limits

| **Product** | **Description**                      | **Range °C** | **Ceiling °C** | **Freeze-sensitive** | **Shipment allowance, min** | **Exposure budget, min** |
|-------------|--------------------------------------|--------------|----------------|----------------------|-----------------------------|--------------------------|
| INS-310     | Insulin glargine 100 U/mL, pens      | 2.0–8.0      | 25.0           | Yes                  | 120                         | 480                      |
| VAX-120     | Hepatitis B vaccine, 10-dose vials   | 2.0–8.0      | 25.0           | Yes                  | 60                          | 240                      |
| MAB-205     | Trastuzumab biosimilar, 150 mg vials | 2.0–8.0      | 25.0           | Yes                  | 90                          | 360                      |
| LYO-440     | Azacitidine, lyophilized, 100 mg     | 2.0–8.0      | 30.0           | No                   | 240                         | 1,440                    |
| CRT-015     | Levothyroxine tablets, 100 mcg       | 15.0–25.0    | 30.0           | No                   | 1,440                       | 4,320                    |

8.1 The shipment allowance applies to minutes above and, separately, to minutes below. The MKT limit for CRT-015 is 25.0 °C.

#### 9 Disposition

9.1 All reasons that apply are listed, in the order of the table, joined with a plus sign. One REJECT reason makes the shipment REJECT. Otherwise one HOLD reason makes it HOLD. With no reason it is RELEASE.

| **Code**       | **Applies when**                                             | **Disposition** |
|----------------|--------------------------------------------------------------|-----------------|
| FREEZE         | Freeze-sensitive product, any corrected reading below 0.0 °C | REJECT          |
| CEILING        | Any corrected reading over the product ceiling               | REJECT          |
| BUDGET         | Goods exposure over the exposure budget                      | REJECT          |
| ALLOWANCE-HIGH | Minutes above over the shipment allowance                    | HOLD            |
| ALLOWANCE-LOW  | Minutes below over the shipment allowance                    | HOLD            |
| GAP            | Longest gap over the gap limit                               | HOLD            |
| MKT            | MKT over the product’s MKT limit                             | HOLD            |
| NO-RECORD      | Any assigned logger without a usable record                  | HOLD            |

#### 10 Customer change controls

10.1 Customer-specific change controls that were open when this revision took effect stay in force. They are kept with the program’s change record.

#### 11 Revision history

| **Rev** | **Effective**   | **Change**                                                                                                                                              |
|---------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3       | 2 June 2025     | Logger calibration register added.                                                                                                                      |
| 4       | 12 January 2026 | Review moved from spreadsheets to TempCheck. Goods exposure added. Gap limit 60 minutes.                                                                |
| 5       | 1 May 2026      | Gap limit lowered to 30 minutes for shipments beginning on or after the effective date. Time weighting of MKT stated. NordLog alarm sampling described. |

## QA\_hand\_check.xlsx

[Open the file](inputs/QA_hand_check.xlsx) · Excel workbook, 38 KB

**Sheet: Summary**

| Hand check of four stopped shipments, March to June run of 6 July |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| O. Nelson, 7 July 2026. Worked to QA-TMP-014 Rev 5. One tab each. |   |   |   |   |   |   |   |   |   |   |
| Shipment | Client | Product | Logger | TempCheck: mins above | TempCheck: exposure | TempCheck: disposition | By hand: mins above | By hand: exposure | By hand: disposition | Note |
| TQ-26-0247 | IBX | VAX-120 | NL-60332 | 70 | 170 | HOLD | 20 | 50 | RELEASE | 20 over at the end of the flight, then fine to delivery |
| TQ-26-0267 | AVL | MAB-205 | NL-60332 | 70 | 545 | REJECT | 80 | 245 | RELEASE | opening 90 + 60 and 15 repack on 0262 + this trip. 0266 and 0268 are other cartons |
| TQ-26-0271 | MGF | INS-310 | ST-40296 | 150 | 325 | HOLD | 0 | 25 | RELEASE | nothing over once corrected |
| TQ-26-0285 | MGF | MAB-205 | NL-60381 | 410 | 445 | REJECT | 41 | 76 | RELEASE | one event, logger went to 1 min sampling |

**Sheet: 0247**

| Shipment | TQ-26-0247 |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Product | VAX-120 |   |   |   |   |   |
| Pickup (local) | BOG 2026-04-22 19:00 |   |   |   |   |   |
| Delivery (local) | MIA 2026-04-23 04:00 |   |   |   |   |   |
| Pickup UTC | 2026-04-23 |   |   |   |   |   |
| Delivery UTC | 2026-04-23 08:00 |   |   |   |   |   |
| Logger | NL-60332 |   |   |   |   |   |
| Certificate | MCL-25-3137 |   |   |   |   |   |
| Error, ind - ref (°C) | -0.2 |   |   |   |   |   |
| High limit (°C) | 8 |   |   |   |   |   |
| Minutes above | 20 |   |   |   |   |   |
| Goods exposure | 50 |   |   |   |   |   |
| Disposition | RELEASE |   |   |   |   |   |
| Time in file | UTC | Reading °C | °C | Corrected °C | Minutes covered | Over? |
| 2026-04-22T23:58:00Z | 2026-04-22 23:58 | 3.9 | 3.9 | 4.1 | 8 |   |
| 2026-04-23T00:08:00Z | 2026-04-23 00:08 | 3.9 | 3.9 | 4.1 | 10 |   |
| 2026-04-23T00:18:00Z | 2026-04-23 00:18 | 4 | 4 | 4.2 | 10 |   |
| 2026-04-23T00:28:00Z | 2026-04-23 00:28 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T00:38:00Z | 2026-04-23 00:38 | 4 | 4 | 4.2 | 10 |   |
| 2026-04-23T00:48:00Z | 2026-04-23 00:48 | 3.9 | 3.9 | 4.1 | 10 |   |
| 2026-04-23T00:58:00Z | 2026-04-23 00:58 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T01:08:00Z | 2026-04-23 01:08 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T01:18:00Z | 2026-04-23 01:18 | 3.6 | 3.6 | 3.8 | 10 |   |
| 2026-04-23T01:28:00Z | 2026-04-23 01:28 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T01:38:00Z | 2026-04-23 01:38 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T01:48:00Z | 2026-04-23 01:48 | 3.8 | 3.8 | 4 | 10 |   |
| 2026-04-23T01:58:00Z | 2026-04-23 01:58 | 3.7 | 3.7 | 3.9 | 10 |   |
| 2026-04-23T02:08:00Z | 2026-04-23 02:08 | 3.6 | 3.6 | 3.8 | 10 |   |
| 2026-04-23T02:18:00Z | 2026-04-23 02:18 | 3.7 | 3.7 | 3.9 | 10 |   |
| 2026-04-23T02:28:00Z | 2026-04-23 02:28 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T02:38:00Z | 2026-04-23 02:38 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T02:48:00Z | 2026-04-23 02:48 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T02:58:00Z | 2026-04-23 02:58 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T03:08:00Z | 2026-04-23 03:08 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T03:18:00Z | 2026-04-23 03:18 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T03:28:00Z | 2026-04-23 03:28 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T03:38:00Z | 2026-04-23 03:38 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T03:48:00Z | 2026-04-23 03:48 | 3.7 | 3.7 | 3.9 | 10 |   |
| 2026-04-23T03:58:00Z | 2026-04-23 03:58 | 3.3 | 3.3 | 3.5 | 10 |   |
| 2026-04-23T04:08:00Z | 2026-04-23 04:08 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T04:18:00Z | 2026-04-23 04:18 | 3.3 | 3.3 | 3.5 | 10 |   |
| 2026-04-23T04:28:00Z | 2026-04-23 04:28 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T04:38:00Z | 2026-04-23 04:38 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T04:48:00Z | 2026-04-23 04:48 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T04:58:00Z | 2026-04-23 04:58 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T05:08:00Z | 2026-04-23 05:08 | 3.3 | 3.3 | 3.5 | 10 |   |
| 2026-04-23T05:18:00Z | 2026-04-23 05:18 | 3.3 | 3.3 | 3.5 | 10 |   |
| 2026-04-23T05:28:00Z | 2026-04-23 05:28 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T05:38:00Z | 2026-04-23 05:38 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T05:48:00Z | 2026-04-23 05:48 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T05:58:00Z | 2026-04-23 05:58 | 3.7 | 3.7 | 3.9 | 10 |   |
| 2026-04-23T06:08:00Z | 2026-04-23 06:08 | 8.8 | 8.8 | 9 | 10 | over |
| 2026-04-23T06:18:00Z | 2026-04-23 06:18 | 8.3 | 8.3 | 8.5 | 10 | over |
| 2026-04-23T06:28:00Z | 2026-04-23 06:28 | 3.4 | 3.4 | 3.6 | 10 |   |
| 2026-04-23T06:38:00Z | 2026-04-23 06:38 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T06:48:00Z | 2026-04-23 06:48 | 3.3 | 3.3 | 3.5 | 10 |   |
| 2026-04-23T06:58:00Z | 2026-04-23 06:58 | 3.5 | 3.5 | 3.7 | 10 |   |
| 2026-04-23T07:08:00Z | 2026-04-23 07:08 | 3.6 | 3.6 | 3.8 | 10 |   |
| 2026-04-23T07:18:00Z | 2026-04-23 07:18 | 3.7 | 3.7 | 3.9 | 10 |   |
| 2026-04-23T07:28:00Z | 2026-04-23 07:28 | 3.4 | 3.4 | 3.6 | 10 |   |

… (4 more rows in the original file)

**Sheet: 0267**

| Shipment | TQ-26-0267 |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Product | MAB-205 |   |   |   |   |   |
| Pickup (local) | MIA 2026-05-14 15:00 |   |   |   |   |   |
| Delivery (local) | UIO 2026-05-15 00:00 |   |   |   |   |   |
| Pickup UTC | 2026-05-14 19:00 |   |   |   |   |   |
| Delivery UTC | 2026-05-15 05:00 |   |   |   |   |   |
| Logger | NL-60332 |   |   |   |   |   |
| Certificate | MCL-26-3286 |   |   |   |   |   |
| Error, ind - ref (°C) | -0.4 |   |   |   |   |   |
| High limit (°C) | 8 |   |   |   |   |   |
| Minutes above | 80 |   |   |   |   |   |
| Goods exposure | 245 |   |   |   |   |   |
| Disposition | RELEASE |   |   |   |   |   |
| Time in file | UTC | Reading °C | °C | Corrected °C | Minutes covered | Over? |
| 2026-05-14T18:52:00Z | 2026-05-14 18:52 | 4.1 | 4.1 | 4.5 | 2 |   |
| 2026-05-14T19:02:00Z | 2026-05-14 19:02 | 4.2 | 4.2 | 4.6 | 10 |   |
| 2026-05-14T19:12:00Z | 2026-05-14 19:12 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T19:22:00Z | 2026-05-14 19:22 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T19:32:00Z | 2026-05-14 19:32 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T19:42:00Z | 2026-05-14 19:42 | 4.2 | 4.2 | 4.6 | 10 |   |
| 2026-05-14T19:52:00Z | 2026-05-14 19:52 | 4.1 | 4.1 | 4.5 | 10 |   |
| 2026-05-14T20:02:00Z | 2026-05-14 20:02 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T20:12:00Z | 2026-05-14 20:12 | 4.4 | 4.4 | 4.8 | 10 |   |
| 2026-05-14T20:22:00Z | 2026-05-14 20:22 | 4.2 | 4.2 | 4.6 | 10 |   |
| 2026-05-14T20:32:00Z | 2026-05-14 20:32 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T20:42:00Z | 2026-05-14 20:42 | 4.4 | 4.4 | 4.8 | 10 |   |
| 2026-05-14T20:52:00Z | 2026-05-14 20:52 | 4.5 | 4.5 | 4.9 | 10 |   |
| 2026-05-14T21:02:00Z | 2026-05-14 21:02 | 4.5 | 4.5 | 4.9 | 10 |   |
| 2026-05-14T21:12:00Z | 2026-05-14 21:12 | 4.4 | 4.4 | 4.8 | 10 |   |
| 2026-05-14T21:22:00Z | 2026-05-14 21:22 | 4.5 | 4.5 | 4.9 | 10 |   |
| 2026-05-14T21:32:00Z | 2026-05-14 21:32 | 4.4 | 4.4 | 4.8 | 10 |   |
| 2026-05-14T21:42:00Z | 2026-05-14 21:42 | 4.3 | 4.3 | 4.7 | 10 |   |
| 2026-05-14T21:52:00Z | 2026-05-14 21:52 | 4.4 | 4.4 | 4.8 | 10 |   |
| 2026-05-14T22:02:00Z | 2026-05-14 22:02 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T22:12:00Z | 2026-05-14 22:12 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T22:22:00Z | 2026-05-14 22:22 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T22:32:00Z | 2026-05-14 22:32 | 4.7 | 4.7 | 5.1 | 10 |   |
| 2026-05-14T22:42:00Z | 2026-05-14 22:42 | 4.7 | 4.7 | 5.1 | 10 |   |
| 2026-05-14T22:52:00Z | 2026-05-14 22:52 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T23:02:00Z | 2026-05-14 23:02 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T23:12:00Z | 2026-05-14 23:12 | 4.8 | 4.8 | 5.2 | 10 |   |
| 2026-05-14T23:22:00Z | 2026-05-14 23:22 | 4.8 | 4.8 | 5.2 | 10 |   |
| 2026-05-14T23:32:00Z | 2026-05-14 23:32 | 4.6 | 4.6 | 5 | 10 |   |
| 2026-05-14T23:42:00Z | 2026-05-14 23:42 | 4.7 | 4.7 | 5.1 | 10 |   |
| 2026-05-14T23:52:00Z | 2026-05-14 23:52 | 4.8 | 4.8 | 5.2 | 10 |   |
| 2026-05-15T00:02:00Z | 2026-05-15 00:02 | 4.9 | 4.9 | 5.3 | 10 |   |
| 2026-05-15T00:12:00Z | 2026-05-15 00:12 | 4.7 | 4.7 | 5.1 | 10 |   |
| 2026-05-15T00:22:00Z | 2026-05-15 00:22 | 4.7 | 4.7 | 5.1 | 10 |   |
| 2026-05-15T00:32:00Z | 2026-05-15 00:32 | 8.2 | 8.2 | 8.6 | 10 | over |
| 2026-05-15T00:42:00Z | 2026-05-15 00:42 | 9 | 9 | 9.4 | 10 | over |
| 2026-05-15T00:52:00Z | 2026-05-15 00:52 | 9.5 | 9.5 | 9.9 | 10 | over |
| 2026-05-15T01:02:00Z | 2026-05-15 01:02 | 9.4 | 9.4 | 9.8 | 10 | over |
| 2026-05-15T01:12:00Z | 2026-05-15 01:12 | 9.4 | 9.4 | 9.8 | 10 | over |
| 2026-05-15T01:22:00Z | 2026-05-15 01:22 | 9.5 | 9.5 | 9.9 | 10 | over |
| 2026-05-15T01:32:00Z | 2026-05-15 01:32 | 9.3 | 9.3 | 9.7 | 10 | over |
| 2026-05-15T01:42:00Z | 2026-05-15 01:42 | 8.6 | 8.6 | 9 | 10 | over |
| 2026-05-15T01:52:00Z | 2026-05-15 01:52 | 5.1 | 5.1 | 5.5 | 10 |   |
| 2026-05-15T02:02:00Z | 2026-05-15 02:02 | 4.8 | 4.8 | 5.2 | 10 |   |
| 2026-05-15T02:12:00Z | 2026-05-15 02:12 | 5.2 | 5.2 | 5.6 | 10 |   |
| 2026-05-15T02:22:00Z | 2026-05-15 02:22 | 4.9 | 4.9 | 5.3 | 10 |   |

… (16 more rows in the original file)

**Sheet: 0271**

| Shipment | TQ-26-0271 |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Product | INS-310 |   |   |   |   |   |
| Pickup (local) | MIA 2026-05-20 16:00 |   |   |   |   |   |
| Delivery (local) | LIM 2026-05-21 04:00 |   |   |   |   |   |
| Pickup UTC | 2026-05-20 20:00 |   |   |   |   |   |
| Delivery UTC | 2026-05-21 09:00 |   |   |   |   |   |
| Logger | ST-40296 |   |   |   |   |   |
| Certificate | MCL-25-3161 |   |   |   |   |   |
| Error, ind - ref (°C) | 0.9 |   |   |   |   |   |
| High limit (°C) | 8 |   |   |   |   |   |
| Minutes above | 0 |   |   |   |   |   |
| Goods exposure | 25 |   |   |   |   |   |
| Disposition | RELEASE |   |   |   |   |   |
| Time in file | UTC | Reading °F | °C | Corrected °C | Minutes covered | Over? |
| 05/20/2026 03:54 PM | 2026-05-20 19:54 | 41.3 | 5.1667 | 4.3 | 4 |   |
| 05/20/2026 04:04 PM | 2026-05-20 20:04 | 41.1 | 5.0556 | 4.2 | 10 |   |
| 05/20/2026 04:14 PM | 2026-05-20 20:14 | 41.4 | 5.2222 | 4.3 | 10 |   |
| 05/20/2026 04:24 PM | 2026-05-20 20:24 | 41.1 | 5.0556 | 4.2 | 10 |   |
| 05/20/2026 04:34 PM | 2026-05-20 20:34 | 41.3 | 5.1667 | 4.3 | 10 |   |
| 05/20/2026 04:44 PM | 2026-05-20 20:44 | 41.3 | 5.1667 | 4.3 | 10 |   |
| 05/20/2026 04:54 PM | 2026-05-20 20:54 | 41.5 | 5.2778 | 4.4 | 10 |   |
| 05/20/2026 05:04 PM | 2026-05-20 21:04 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 05:14 PM | 2026-05-20 21:14 | 41.5 | 5.2778 | 4.4 | 10 |   |
| 05/20/2026 05:24 PM | 2026-05-20 21:24 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 05:34 PM | 2026-05-20 21:34 | 41.3 | 5.1667 | 4.3 | 10 |   |
| 05/20/2026 05:44 PM | 2026-05-20 21:44 | 41.4 | 5.2222 | 4.3 | 10 |   |
| 05/20/2026 05:54 PM | 2026-05-20 21:54 | 41.7 | 5.3889 | 4.5 | 10 |   |
| 05/20/2026 06:04 PM | 2026-05-20 22:04 | 41.5 | 5.2778 | 4.4 | 10 |   |
| 05/20/2026 06:14 PM | 2026-05-20 22:14 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 06:24 PM | 2026-05-20 22:24 | 41.3 | 5.1667 | 4.3 | 10 |   |
| 05/20/2026 06:34 PM | 2026-05-20 22:34 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 06:44 PM | 2026-05-20 22:44 | 41.5 | 5.2778 | 4.4 | 10 |   |
| 05/20/2026 06:54 PM | 2026-05-20 22:54 | 41.7 | 5.3889 | 4.5 | 10 |   |
| 05/20/2026 07:04 PM | 2026-05-20 23:04 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 07:14 PM | 2026-05-20 23:14 | 41.8 | 5.4444 | 4.5 | 10 |   |
| 05/20/2026 07:24 PM | 2026-05-20 23:24 | 41.6 | 5.3333 | 4.4 | 10 |   |
| 05/20/2026 07:34 PM | 2026-05-20 23:34 | 41.7 | 5.3889 | 4.5 | 10 |   |
| 05/20/2026 07:44 PM | 2026-05-20 23:44 | 41.7 | 5.3889 | 4.5 | 10 |   |
| 05/20/2026 07:54 PM | 2026-05-20 23:54 | 41.7 | 5.3889 | 4.5 | 10 |   |
| 05/20/2026 08:04 PM | 2026-05-21 00:04 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 08:14 PM | 2026-05-21 00:14 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 08:24 PM | 2026-05-21 00:24 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 08:34 PM | 2026-05-21 00:34 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 08:44 PM | 2026-05-21 00:44 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 08:54 PM | 2026-05-21 00:54 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:04 PM | 2026-05-21 01:04 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:14 PM | 2026-05-21 01:14 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:24 PM | 2026-05-21 01:24 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:34 PM | 2026-05-21 01:34 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:44 PM | 2026-05-21 01:44 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 09:54 PM | 2026-05-21 01:54 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 10:04 PM | 2026-05-21 02:04 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 10:14 PM | 2026-05-21 02:14 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 10:24 PM | 2026-05-21 02:24 | 47.9 | 8.8333 | 7.9 | 10 |   |
| 05/20/2026 10:34 PM | 2026-05-21 02:34 | 42.4 | 5.7778 | 4.9 | 10 |   |
| 05/20/2026 10:44 PM | 2026-05-21 02:44 | 42.1 | 5.6111 | 4.7 | 10 |   |
| 05/20/2026 10:54 PM | 2026-05-21 02:54 | 42.1 | 5.6111 | 4.7 | 10 |   |
| 05/20/2026 11:04 PM | 2026-05-21 03:04 | 42.2 | 5.6667 | 4.8 | 10 |   |
| 05/20/2026 11:14 PM | 2026-05-21 03:14 | 42.6 | 5.8889 | 5 | 10 |   |
| 05/20/2026 11:24 PM | 2026-05-21 03:24 | 42.5 | 5.8333 | 4.9 | 10 |   |

… (34 more rows in the original file)

**Sheet: 0285**

| Shipment | TQ-26-0285 |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Product | MAB-205 |   |   |   |   |   |
| Pickup (local) | MIA 2026-06-08 09:00 |   |   |   |   |   |
| Delivery (local) | SDQ 2026-06-09 15:00 |   |   |   |   |   |
| Pickup UTC | 2026-06-08 13:00 |   |   |   |   |   |
| Delivery UTC | 2026-06-09 19:00 |   |   |   |   |   |
| Logger | NL-60381 |   |   |   |   |   |
| Certificate | MCL-25-3114 |   |   |   |   |   |
| Error, ind - ref (°C) | 0.05 |   |   |   |   |   |
| High limit (°C) | 8 |   |   |   |   |   |
| Minutes above | 41 |   |   |   |   |   |
| Goods exposure | 76 |   |   |   |   |   |
| Disposition | RELEASE |   |   |   |   |   |
| Time in file | UTC | Reading °C | °C | Corrected °C | Minutes covered | Over? |
| 2026-06-08T12:57:00Z | 2026-06-08 12:57 | 4.5 | 4.5 | 4.5 | 7 |   |
| 2026-06-08T13:07:00Z | 2026-06-08 13:07 | 4.6 | 4.6 | 4.6 | 10 |   |
| 2026-06-08T13:17:00Z | 2026-06-08 13:17 | 4.6 | 4.6 | 4.6 | 10 |   |
| 2026-06-08T13:27:00Z | 2026-06-08 13:27 | 4.5 | 4.5 | 4.5 | 10 |   |
| 2026-06-08T13:37:00Z | 2026-06-08 13:37 | 4.6 | 4.6 | 4.6 | 10 |   |
| 2026-06-08T13:47:00Z | 2026-06-08 13:47 | 4.6 | 4.6 | 4.6 | 10 |   |
| 2026-06-08T13:57:00Z | 2026-06-08 13:57 | 4.5 | 4.5 | 4.5 | 10 |   |
| 2026-06-08T14:07:00Z | 2026-06-08 14:07 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T14:17:00Z | 2026-06-08 14:17 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T14:27:00Z | 2026-06-08 14:27 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T14:37:00Z | 2026-06-08 14:37 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T14:47:00Z | 2026-06-08 14:47 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T14:57:00Z | 2026-06-08 14:57 | 4.8 | 4.8 | 4.8 | 10 |   |
| 2026-06-08T15:07:00Z | 2026-06-08 15:07 | 4.7 | 4.7 | 4.7 | 10 |   |
| 2026-06-08T15:17:00Z | 2026-06-08 15:17 | 4.8 | 4.8 | 4.8 | 10 |   |
| 2026-06-08T15:27:00Z | 2026-06-08 15:27 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T15:37:00Z | 2026-06-08 15:37 | 4.8 | 4.8 | 4.8 | 10 |   |
| 2026-06-08T15:47:00Z | 2026-06-08 15:47 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T15:57:00Z | 2026-06-08 15:57 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T16:07:00Z | 2026-06-08 16:07 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T16:17:00Z | 2026-06-08 16:17 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T16:27:00Z | 2026-06-08 16:27 | 5 | 5 | 5 | 10 |   |
| 2026-06-08T16:37:00Z | 2026-06-08 16:37 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T16:47:00Z | 2026-06-08 16:47 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T16:57:00Z | 2026-06-08 16:57 | 5 | 5 | 5 | 10 |   |
| 2026-06-08T17:07:00Z | 2026-06-08 17:07 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T17:17:00Z | 2026-06-08 17:17 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T17:27:00Z | 2026-06-08 17:27 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T17:37:00Z | 2026-06-08 17:37 | 4.9 | 4.9 | 4.9 | 10 |   |
| 2026-06-08T17:47:00Z | 2026-06-08 17:47 | 5 | 5 | 5 | 10 |   |
| 2026-06-08T17:57:00Z | 2026-06-08 17:57 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T18:07:00Z | 2026-06-08 18:07 | 5 | 5 | 5 | 10 |   |
| 2026-06-08T18:17:00Z | 2026-06-08 18:17 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T18:27:00Z | 2026-06-08 18:27 | 5.4 | 5.4 | 5.4 | 10 |   |
| 2026-06-08T18:37:00Z | 2026-06-08 18:37 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T18:47:00Z | 2026-06-08 18:47 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T18:57:00Z | 2026-06-08 18:57 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T19:07:00Z | 2026-06-08 19:07 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T19:17:00Z | 2026-06-08 19:17 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T19:27:00Z | 2026-06-08 19:27 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T19:37:00Z | 2026-06-08 19:37 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T19:47:00Z | 2026-06-08 19:47 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T19:57:00Z | 2026-06-08 19:57 | 5.1 | 5.1 | 5.1 | 10 |   |
| 2026-06-08T20:07:00Z | 2026-06-08 20:07 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T20:17:00Z | 2026-06-08 20:17 | 5.2 | 5.2 | 5.2 | 10 |   |
| 2026-06-08T20:27:00Z | 2026-06-08 20:27 | 5.1 | 5.1 | 5.1 | 10 |   |

… (173 more rows in the original file)

## calibration.csv

[Open the file](inputs/calibration.csv) · CSV table, 2 KB

| certificate | serial | cert\_date | unit | error\_ind\_minus\_ref | cal\_point\_c | next\_due |
|---|---|---|---|---|---|---|
| MCL-25-3126 | CT-51107 | 2025-07-12 | C | -0.15 | 5.0 | 2026-07-12 |
| MCL-25-3192 | CT-51120 | 2025-09-15 | C | 0.10 | 5.0 | 2026-09-15 |
| MCL-26-3283 | CT-51120 | 2026-04-28 | C | -0.10 | 5.0 | 2027-04-28 |
| MCL-25-3152 | CT-51133 | 2025-08-07 | C | -0.20 | 5.0 | 2026-08-07 |
| MCL-25-3263 | CT-51146 | 2025-12-19 | C | -0.10 | 5.0 | 2026-12-19 |
| MCL-25-3219 | CT-51159 | 2025-11-07 | C | 0.05 | 5.0 | 2026-11-07 |
| MCL-25-3127 | CT-51162 | 2025-07-12 | C | -0.15 | 5.0 | 2026-07-12 |
| MCL-25-3254 | CT-51175 | 2025-12-05 | C | 0.20 | 5.0 | 2026-12-05 |
| MCL-25-3201 | CT-51188 | 2025-11-03 | C | -0.20 | 5.0 | 2026-11-03 |
| MCL-25-3179 | NL-60311 | 2025-08-26 | C | 0.25 | 5.0 | 2026-08-26 |
| MCL-26-3269 | NL-60311 | 2026-04-16 | C | 0.05 | 5.0 | 2027-04-16 |
| MCL-25-3143 | NL-60318 | 2025-08-02 | C | -0.10 | 5.0 | 2026-08-02 |
| MCL-25-3188 | NL-60325 | 2025-08-27 | C | -0.10 | 22.0 | 2026-08-27 |
| MCL-25-3137 | NL-60332 | 2025-07-27 | C | -0.20 | 5.0 | 2026-07-27 |
| MCL-26-3286 | NL-60332 | 2026-05-04 | C | -0.40 | 5.0 | 2027-05-04 |
| MCL-25-3234 | NL-60339 | 2025-11-19 | C | -0.15 | 5.0 | 2026-11-19 |
| MCL-25-3160 | NL-60346 | 2025-08-14 | C | 0.20 | 5.0 | 2026-08-14 |
| MCL-26-3295 | NL-60346 | 2026-05-07 | C | 0.35 | 5.0 | 2027-05-07 |
| MCL-25-3109 | NL-60353 | 2025-07-04 | C | -0.15 | 22.0 | 2026-07-04 |
| MCL-25-3258 | NL-60360 | 2025-12-16 | C | 0.15 | 5.0 | 2026-12-16 |
| MCL-25-3194 | NL-60367 | 2025-09-26 | C | 0.25 | 5.0 | 2026-09-26 |
| MCL-25-3138 | NL-60374 | 2025-07-27 | C | 0.10 | 5.0 | 2026-07-27 |
| MCL-25-3114 | NL-60381 | 2025-07-08 | C | 0.05 | 5.0 | 2026-07-08 |
| MCL-25-3245 | NL-60388 | 2025-12-03 | C | 0.15 | 5.0 | 2026-12-03 |
| MCL-25-3211 | ST-40217 | 2025-11-06 | F | -0.36 | 5.0 | 2026-11-06 |
| MCL-26-3278 | ST-40217 | 2026-04-21 | F | -0.72 | 5.0 | 2027-04-21 |
| MCL-25-3228 | ST-40233 | 2025-11-08 | F | 0.27 | 5.0 | 2026-11-08 |
| MCL-25-3204 | ST-40241 | 2025-11-04 | F | -0.27 | 5.0 | 2026-11-04 |
| MCL-25-3163 | ST-40258 | 2025-08-20 | F | -0.18 | 5.0 | 2026-08-20 |
| MCL-25-3240 | ST-40264 | 2025-11-19 | F | 1.10 | 5.0 | 2026-11-19 |
| MCL-26-3302 | ST-40264 | 2026-05-20 | F | -0.20 | 5.0 | 2027-05-20 |
| MCL-25-3117 | ST-40270 | 2025-07-08 | F | -0.27 | 5.0 | 2026-07-08 |
| MCL-25-3134 | ST-40283 | 2025-07-15 | F | 0.09 | 5.0 | 2026-07-15 |
| MCL-25-3161 | ST-40296 | 2025-08-16 | F | 0.90 | 5.0 | 2026-08-16 |
| MCL-25-3170 | ST-40309 | 2025-08-21 | F | 0.45 | 5.0 | 2026-08-21 |
| MCL-25-3230 | ST-40325 | 2025-11-13 | C | 0.10 | 5.0 | 2026-11-13 |
| MCL-25-3110 | ST-40338 | 2025-07-05 | F | 0.18 | 5.0 | 2026-07-05 |

## config.json

[Open the file](inputs/config.json) · JSON data, 2 KB

```
{
  "stations": {
    "MIA": {
      "city": "Miami, FL",
      "utc_offset": -5
    },
    "SDQ": {
      "city": "Santo Domingo",
      "utc_offset": -4
    },
    "SJU": {
      "city": "San Juan, PR",
      "utc_offset": -4
    },
    "BOG": {
      "city": "Bogotá",
      "utc_offset": -5
    },
    "UIO": {
      "city": "Quito",
      "utc_offset": -5
    },
    "LIM": {
      "city": "Lima",
      "utc_offset": -5
    },
    "PTY": {
      "city": "Panama City",
      "utc_offset": -5
    },
    "GUA": {
      "city": "Guatemala City",
      "utc_offset": -6
    },
    "SCL": {
      "city": "Santiago",
      "utc_offset": -3
    },
    "GRU": {
      "city": "São Paulo",
      "utc_offset": -3
    }
  },
  "products": {
    "INS-310": {
      "name": "Insulin glargine 100 U/mL, pens",
      "class": "2-8",
      "low_c": 2.0,
      "high_c": 8.0,
      "ceiling_c": 25.0,
      "freeze_sensitive": true,
      "allowance_min": 120,
      "budget_min": 480
    },
    "VAX-120": {
      "name": "Hepatitis B vaccine, 10-dose vials",
      "class": "2-8",
      "low_c": 2.0,
      "high_c": 8.0,
      "ceiling_c": 25.0,
      "freeze_sensitive": true,
      "allowance_min": 60,
      "budget_min": 240
    },
    "MAB-205": {
      "name": "Trastuzumab biosimilar, 150 mg vials",
      "class": "2-8",
      "low_c": 2.0,
      "high_c": 8.0,
      "ceiling_c": 25.0,
      "freeze_sensitive": true,
      "allowance_min": 90,
      "budget_min": 360
    },
    "LYO-440": {
      "name": "Azacitidine, lyophilized, 100 mg",
      "class": "2-8",
      "low_c": 2.0,
      "high_c": 8.0,
      "ceiling_c": 30.0,
      "freeze_sensitive": false,
      "allowance_min": 240,
      "budget_min": 1440
    },
    "CRT-015": {
      "name": "Levothyroxine tablets, 100 mcg",
      "class": "15-25",
      "low_c": 15.0,
      "high_c": 25.0,
      "ceiling_c": 30.0,
      "freeze_sensitive": false,
      "allowance_min": 1440,
      "budget_min": 4320,
      "mkt_limit_c": 25.0
    }
  },
  "clients": {
    "AVL": {
      "name": "Andina Vital Laboratorios",
      "dock_minutes": 20
    },
    "DRS": {
      "name": "Dominicana Red de Salud"
    },
    "IBX": {
      "name": "IberoBiologics"
    },
    "MGF": {
      "name": "Magna Farma Export"
    },
    "QFM": {
      "name": "Quifarma del Istmo"
    }
  },
  "gap_limit_min": 30,
  "mkt": {
    "delta_h_kj": 83.144,
    "gas_constant_kj": 0.0083144
  }
}
```

## dispositions\_2026-07-06.csv

[Open the file](inputs/dispositions_2026-07-06.csv) · CSV table, 5 KB

| shipment\_id | client | product | lot | custody\_start\_utc | custody\_end\_utc | loggers\_assigned | loggers\_used | min\_c | max\_c | mins\_above | mins\_below | longest\_gap\_min | mkt\_c | goods\_exposure\_min | disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TQ-26-0209 | DRS | VAX-120 | HB2207 | 2026-03-05 18:00 | 2026-03-06 06:12 | 1 | 1 | 4.0 | 4.8 | 0 | 0 | 0 |   | 20 | RELEASE |
| TQ-26-0211 | MGF | INS-310 | G4471A | 2026-03-03 14:30 | 2026-03-04 04:30 | 1 | 1 | 3.0 | 8.7 | 10 | 0 | 0 |   | 35 | RELEASE |
| TQ-26-0214 | QFM | LYO-440 | AZ1180 | 2026-03-07 22:00 | 2026-03-09 08:00 | 1 | 1 | 4.7 | 10.8 | 50 | 0 | 60 |   | 160 | HOLD |
| TQ-26-0216 | IBX | MAB-205 | TR0912 | 2026-03-12 01:00 | 2026-03-12 12:00 | 2 | 1 | 4.0 | 21.3 | 20 | 0 | 0 |   | 40 | RELEASE |
| TQ-26-0217 | DRS | INS-310 | G4471B | 2026-03-17 13:15 | 2026-03-17 23:45 | 1 | 1 | 3.0 | 3.8 | 0 | 0 | 0 |   | 15 | RELEASE |
| TQ-26-0219 | MGF | CRT-015 | LT3305 | 2026-03-13 15:00 | 2026-03-14 20:00 | 1 | 1 | 19.8 | 21.8 | 0 | 0 | 0 | 20.9 | 15 | RELEASE |
| TQ-26-0222 | QFM | VAX-120 | HB2211 | 2026-03-16 23:00 | 2026-03-17 09:00 | 1 | 1 | 0.2 | 21.3 | 10 | 50 | 0 |   | 35 | RELEASE |
| TQ-26-0225 | AVL | INS-310 | G4476A | 2026-03-19 20:00 | 2026-03-20 06:00 | 1 | 1 | 3.1 | 8.9 | 80 | 0 | 0 |   | 160 | RELEASE |
| TQ-26-0228 | DRS | MAB-205 | TR0915 | 2026-03-24 13:45 | 2026-03-25 01:45 | 2 | 2 | 3.1 | 10.0 | 80 | 0 | 0 |   | 160 | RELEASE |
| TQ-26-0230 | QFM | MAB-205 | TR0918 | 2026-04-04 22:20 | 2026-04-05 14:20 | 1 | 1 | 4.9 | 11.8 | 120 | 0 | 0 |   | 270 | HOLD |
| TQ-26-0231 | IBX | LYO-440 | AZ1184 | 2026-03-27 01:00 | 2026-03-27 14:00 | 1 | 1 | 4.5 | 22.2 | 90 | 0 | 0 |   | 180 | RELEASE |
| TQ-26-0234 | MGF | INS-310 | G4478C | 2026-03-31 16:00 | 2026-03-31 23:00 | 1 | 1 | 4.0 | 9.0 | 20 | 0 | 0 |   | 65 | RELEASE |
| TQ-26-0240 | IBX | MAB-205 | TR0921 | 2026-04-09 22:00 | 2026-04-13 23:00 | 1 | 1 | 3.4 | 21.7 | 40 | 0 | 0 |   | 80 | RELEASE |
| TQ-26-0241 | DRS | INS-310 | G4480A | 2026-04-14 19:10 | 2026-04-15 06:10 | 1 | 1 | 4.6 | 11.0 | 80 | 0 | 0 |   | 175 | RELEASE |
| TQ-26-0243 | MGF | LYO-440 | AZ1187 | 2026-04-16 15:00 | 2026-04-16 23:00 | 1 | 1 | 4.2 | 5.3 | 0 | 0 | 0 |   | 25 | RELEASE |
| TQ-26-0244 | DRS | CRT-015 | LT3312 | 2026-04-17 17:40 | 2026-04-18 12:40 | 1 | 1 | 20.1 | 21.5 | 0 | 0 | 0 | 20.8 | 15 | RELEASE |
| TQ-26-0246 | QFM | MAB-205 | TR0924 | 2026-04-21 02:00 | 2026-04-21 12:00 | 1 | 1 | 4.0 | 21.2 | 20 | 0 | 50 |   | 40 | HOLD |
| TQ-26-0247 | IBX | VAX-120 | HB2219 | 2026-04-23 00:00 | 2026-04-23 09:00 | 1 | 1 | 2.9 | 21.3 | 70 | 0 | 0 |   | 170 | HOLD |
| TQ-26-0250 | AVL | INS-310 | G4483B | 2026-04-24 18:30 | 2026-04-25 05:30 | 1 | 1 | 5.5 | 8.3 | 180 | 0 | 0 |   | 390 | HOLD |
| TQ-26-0252 | DRS | CRT-015 | LT3316 | 2026-04-27 14:00 | 2026-04-30 13:00 | 1 | 1 | 22.0 | 29.1 | 2570 | 0 | 0 | 25.3 | 5260 | REJECT |
| TQ-26-0255 | MGF | MAB-205 | TR0927 | 2026-04-29 13:00 | 2026-04-30 14:00 | 2 | 1 | 5.0 | 6.0 | 0 | 0 | 0 |   | 0 | RELEASE |
| TQ-26-0256 | QFM | INS-310 | G4485A | 2026-05-01 03:30 | 2026-05-01 12:30 | 1 | 1 | 4.9 | 6.0 | 0 | 0 | 50 |   | 0 | HOLD |
| TQ-26-0258 | QFM | INS-310 | G4486A | 2026-05-02 18:00 | 2026-05-03 02:00 | 1 | 1 | 3.8 | 21.6 | 40 | 0 | 0 |   | 80 | RELEASE |
| TQ-26-0259 | IBX | MAB-205 | TR0930 | 2026-05-05 23:00 | 2026-05-08 02:00 | 1 | 1 | 3.6 | 20.8 | 100 | 0 | 0 |   | 230 | HOLD |
| TQ-26-0262 | AVL | MAB-205 | TR0933 | 2026-05-11 22:00 | 2026-05-12 08:00 | 1 | 1 | 3.6 | 21.2 | 75 | 0 | 0 |   | 435 | REJECT |
| TQ-26-0264 | QFM | LYO-440 | AZ1190 | 2026-05-09 00:00 | 2026-05-09 12:00 | 1 | 0 |   |   |   |   |   |   | 10 | HOLD |
| TQ-26-0266 | AVL | MAB-205 | TR0933 | 2026-05-14 14:00 | 2026-05-14 22:00 | 1 | 1 | 3.1 | 8.2 | 40 | 0 | 0 |   | 475 | REJECT |
| TQ-26-0267 | AVL | MAB-205 | TR0933 | 2026-05-14 20:00 | 2026-05-15 05:00 | 1 | 1 | 3.8 | 9.1 | 70 | 0 | 0 |   | 545 | REJECT |
| TQ-26-0268 | AVL | MAB-205 | TR0933 | 2026-05-15 13:30 | 2026-05-15 20:30 | 1 | 1 | 3.8 | 10.6 | 70 | 0 | 0 |   | 615 | REJECT |
| TQ-26-0270 | QFM | VAX-120 | HB2224 | 2026-05-18 23:20 | 2026-05-19 11:20 | 2 | 1 | 4.2 | 22.1 | 30 | 0 | 0 |   | 125 | RELEASE |
| TQ-26-0271 | MGF | INS-310 | G4490A | 2026-05-20 21:00 | 2026-05-21 09:00 | 1 | 1 | 6.0 | 9.7 | 150 | 0 | 0 |   | 325 | HOLD |
| TQ-26-0273 | QFM | VAX-120 | HB2224 | 2026-05-21 16:00 | 2026-05-21 23:00 | 1 | 1 | 4.1 | 9.8 | 20 | 0 | 0 |   | 145 | RELEASE |
| TQ-26-0274 | QFM | LYO-440 | AZ1193 | 2026-05-26 22:45 | 2026-05-27 09:45 | 1 | 1 | 4.2 | 11.6 | 30 | 0 | 0 |   | 75 | RELEASE |
| TQ-26-0275 | IBX | MAB-205 | TR0936 | 2026-05-22 23:30 | 2026-05-23 10:30 | 2 | 2 | 4.8 | 21.7 | 55 | 0 | 0 |   | 135 | RELEASE |
| TQ-26-0279 | DRS | INS-310 | G4491A | 2026-05-28 14:15 | 2026-05-29 01:15 | 2 | 1 | 4.3 | 9.4 | 40 | 0 | 0 |   | 105 | RELEASE |
| TQ-26-0281 | AVL | VAX-120 | HB2230 | 2026-05-30 22:30 | 2026-05-31 09:00 | 1 | 1 | 4.0 | 21.6 | 60 | 0 | 0 |   | 217 | RELEASE |
| TQ-26-0283 | QFM | MAB-205 | TR0947 | 2026-06-14 13:00 | 2026-06-18 08:00 | 1 | 1 | 3.9 | 10.3 | 130 | 0 | 0 |   | 170 | HOLD |
| TQ-26-0284 | AVL | VAX-120 | HB2230 | 2026-06-03 15:00 | 2026-06-03 22:00 | 1 | 1 | 3.5 | 8.3 | 30 | 0 | 0 |   | 247 | REJECT |
| TQ-26-0285 | MGF | MAB-205 | TR0941 | 2026-06-08 14:00 | 2026-06-09 19:00 | 1 | 1 | 4.1 | 10.6 | 410 | 0 | 0 |   | 445 | REJECT |
| TQ-26-0286 | AVL | VAX-120 | HB2230 | 2026-06-05 19:00 | 2026-06-06 00:00 | 1 | 1 | 5.0 | 10.2 | 50 | 0 | 0 |   | 297 | REJECT |
| TQ-26-0288 | IBX | MAB-205 | TR0944 | 2026-06-13 00:00 | 2026-06-13 15:00 | 1 | 1 | 4.9 | 8.3 | 200 | 0 | 0 |   | 230 | HOLD |
| TQ-26-0289 | AVL | VAX-120 | HB2216 | 2026-06-15 14:00 | 2026-06-15 23:00 | 1 | 1 | 4.6 | 9.7 | 40 | 0 | 0 |   | 200 | RELEASE |
| TQ-26-0290 | DRS | VAX-120 | HB2234 | 2026-06-16 13:00 | 2026-06-17 00:00 | 1 | 1 | 4.5 | 5.5 | 0 | 0 | 50 |   | 0 | HOLD |
| TQ-26-0291 | MGF | CRT-015 | LT3321 | 2026-06-17 15:00 | 2026-06-21 14:00 | 1 | 1 | 23.4 | 29.0 | 1200 | 0 | 0 | 25.0 | 1210 | RELEASE |
| TQ-26-0292 | AVL | VAX-120 | HB2216 | 2026-06-10 21:00 | 2026-06-13 18:00 | 1 | 1 | 3.5 | 21.9 | 10 | 0 | 0 |   | 210 | RELEASE |
| TQ-26-0293 | AVL | INS-310 | G4495A | 2026-06-19 19:00 | 2026-06-20 05:00 | 1 | 1 | 0.7 | 5.6 | 0 | 150 | 0 |   | 30 | HOLD |
| TQ-26-0294 | QFM | INS-310 | G4497A | 2026-06-22 23:00 | 2026-06-23 13:00 | 1 | 1 | 4.8 | 21.3 | 220 | 0 | 0 |   | 235 | HOLD |
| TQ-26-0296 | MGF | VAX-120 | HB2237 | 2026-06-24 14:40 | 2026-06-24 20:40 | 1 | 1 | 3.2 | 25.5 | 60 | 0 | 0 |   | 60 | REJECT |
| TQ-26-0297 | IBX | LYO-440 | AZ1197 | 2026-06-25 23:00 | 2026-06-26 09:00 | 1 | 1 | -0.4 | 21.7 | 15 | 60 | 0 |   | 40 | RELEASE |
| TQ-26-0299 | DRS | INS-310 | G4499A | 2026-06-27 12:50 | 2026-06-27 23:50 | 1 | 1 | 4.4 | 5.8 | 0 | 0 | 0 |   | 25 | RELEASE |
| TQ-26-0301 | QFM | MAB-205 | TR0950 | 2026-06-29 03:00 | 2026-06-29 13:00 | 1 | 1 | 3.3 | 21.5 | 110 | 0 | 0 |   | 135 | HOLD |

… (more columns in the original file)

## evaluate.py

[Open the file](inputs/evaluate.py) · Python code, 5 KB

```
"""
evaluate.py - temperature figures and disposition for one shipment

Section numbers in the comments are QA-TMP-014.

L. Wagner, Applications
"""

import logging
import math
from collections import namedtuple
from datetime import timedelta

log = logging.getLogger("tempcheck")

KELVIN = 273.15

Figures = namedtuple(
    "Figures", "serial min_c max_c above below longest_gap mkt")

# order in which reasons are printed (section 9)
REASON_ORDER = ("FREEZE", "CEILING", "BUDGET", "ALLOWANCE-HIGH",
                "ALLOWANCE-LOW", "GAP", "MKT", "NO-RECORD")
REJECT_REASONS = {"FREEZE", "CEILING", "BUDGET"}


# ---------------------------------------------------------------------------
# single readings
# ---------------------------------------------------------------------------

def to_celsius(value, unit):
    if unit == "F":
        return (value - 32.0) * 5.0 / 9.0
    return value


def corrected(reading, cert):
    """Reading in deg C, corrected from the calibration certificate, 1 decimal."""
    c = to_celsius(reading.value, reading.unit)
    if cert is not None:
        c = c + cert.error
    return round(c, 1)


# ---------------------------------------------------------------------------
# one logger
# ---------------------------------------------------------------------------

def mean_kinetic_temp(temps, mkt_cfg):
    """USP mean kinetic temperature of a list of deg C values."""
    dh_r = mkt_cfg["delta_h_kj"] / mkt_cfg["gas_constant_kj"]
    total = sum(math.exp(-dh_r / (t + KELVIN)) for t in temps)
    return dh_r / -math.log(total / len(temps)) - KELVIN


def longest_gap(times, interval):
    """Longest stretch without a reading, in minutes (section 6)."""
    worst = 0
    for a, b in zip(times, times[1:]):
        step = int((b - a).total_seconds() // 60)
        if step > 2 * interval:
            worst = max(worst, step - interval)
    return worst


def logger_figures(serial, readings, cert, start, end, product, dock_minutes,
                   mkt_cfg):
    """Figures for one logger over the custody window, or None if it has
    nothing in the window."""
    rows = [r for r in readings if start <= r.time < end]
    if not rows:
        return None
    interval = rows[0].interval
    temps = [corrected(r, cert) for r in rows]
    count_from = start + timedelta(minutes=dock_minutes)

    above = below = 0
    for r, t in zip(rows, temps):
        if t > product["high_c"] and r.time >= count_from:
            above += interval
        elif t < product["low_c"]:
            below += interval

    mkt = None
    if product.get("mkt_limit_c") is not None:
        mkt = round(mean_kinetic_temp(temps, mkt_cfg), 1)

    return Figures(serial, min(temps), max(temps), above, below,
                   longest_gap([r.time for r in rows], interval), mkt)


# ---------------------------------------------------------------------------
# one shipment
# ---------------------------------------------------------------------------

def combine(figures):
    """Section 5.5: the worst logger counts, measure by measure."""
    mkts = [f.mkt for f in figures if f.mkt is not None]
    return Figures(
        serial=None,
        min_c=min(f.min_c for f in figures),
        max_c=max(f.max_c for f in figures),
        above=max(f.above for f in figures),
        below=max(f.below for f in figures),
        longest_gap=max(f.longest_gap for f in figures),
        mkt=max(mkts) if mkts else None,
    )


def dock_allowance(shipment, product, cfg):
    """CC-26-011: AVL shippers sit open on our dock for the first minutes."""
    client = cfg["clients"].get(shipment["client"], {})
    if product["class"] == "2-8":
        return client.get("dock_minutes", 0)
    return 0


def measure(shipment, archive, certs, cfg):
    """Returns (worst-case Figures or None, number of loggers used)."""
    product = cfg["products"][shipment["product"]]
    dock = dock_allowance(shipment, product, cfg)
    found = []
    for serial in shipment["loggers"]:
        fig = logger_figures(
            serial, archive.get(serial, []), certs.get(serial),
            shipment["start"], shipment["end"], product, dock, cfg["mkt"])
        if fig is None:
            log.info("%s: nothing from %s in the window",
                     shipment["shipment_id"], serial)
            continue
        found.append(fig)
    if not found:
        return None, 0
    return combine(found), len(found)


def decide(shipment, fig, goods_exposure, cfg):
    """Disposition and reason codes (section 9)."""
    if fig is None:
        return "HOLD", "NO-RECORD"
    product = cfg["products"][shipment["product"]]
    reasons = set()

    if product["freeze_sensitive"] and fig.min_c < 0.0:
        reasons.add("FREEZE")
    if fig.max_c > product["ceiling_c"]:
        reasons.add("CEILING")
    if goods_exposure > product["budget_min"]:
        reasons.add("BUDGET")
    if fig.above > product["allowance_min"]:
        reasons.add("ALLOWANCE-HIGH")
    if fig.below > product["allowance_min"]:
        reasons.add("ALLOWANCE-LOW")
    if fig.longest_gap > cfg["gap_limit_min"]:
        reasons.add("GAP")
    if fig.mkt is not None and fig.mkt > product["mkt_limit_c"]:
        reasons.add("MKT")

    text = "+".join(r for r in REASON_ORDER if r in reasons)
    if reasons & REJECT_REASONS:
        return "REJECT", text
    if reasons:
        return "HOLD", text
    return "RELEASE", ""
```

## logger\_files.zip

[Open the file](inputs/logger_files.zip) · ZIP archive, 56 KB

```
ST-40217_030426.csv  (3,064 bytes)
NL-60311_20260306T0701Z.csv  (2,490 bytes)
ST-40233_030926.csv  (6,780 bytes)
CT-51107_12032026.csv  (3,903 bytes)
NL-60318_20260312T1139Z.csv  (2,127 bytes)
NL-60325_20260314T2059Z.csv  (5,699 bytes)
CT-51120_17032026.csv  (1,852 bytes)
ST-40217_031826.csv  (2,704 bytes)
NL-60332_20260320T0653Z.csv  (4,382 bytes)
ST-40241_032526.csv  (2,885 bytes)
NL-60339_20260325T0211Z.csv  (2,636 bytes)
NL-60311_20260327T1437Z.csv  (2,753 bytes)
ST-40258_040126.csv  (3,834 bytes)
CT-51133_05042026.csv  (2,788 bytes)
CT-51146_13042026.csv  (15,506 bytes)
NL-60346_20260415T0717Z.csv  (2,501 bytes)
ST-40233_041626.csv  (2,224 bytes)
NL-60325_20260418T1332Z.csv  (3,959 bytes)
NL-60318_20260421T1152Z.csv  (1,819 bytes)
NL-60332_20260423T0924Z.csv  (1,965 bytes)
ST-40264_042526.csv  (2,734 bytes)
NL-60353_20260430T1404Z.csv  (19,788 bytes)
NL-60346_20260430T1455Z.csv  (4,815 bytes)
ST-40270_043026.csv  (5,260 bytes)
NL-60360_20260501T1304Z.csv  (1,958 bytes)
NL-60311_20260503T0123Z.csv  (1,710 bytes)
CT-51162_07052026.csv  (8,162 bytes)
CT-51120_09052026.csv  (4,134 bytes)
NL-60318_20260512T0746Z.csv  (3,757 bytes)
ST-40217_051426.csv  (4,392 bytes)
NL-60332_20260515T0536Z.csv  (2,213 bytes)
ST-40258_051526.csv  (4,020 bytes)
ST-40283_051926.csv  (5,017 bytes)
NL-60346_20260519T1115Z.csv  (4,429 bytes)
ST-40296_052126.csv  (2,914 bytes)
ST-40233_052126.csv  (2,074 bytes)
CT-51175_23052026.csv  (3,943 bytes)
NL-60318_20260523T1025Z.csv  (4,180 bytes)
NL-60367_20260527T1022Z.csv  (1,568 bytes)
NL-60374_20260529T0143Z.csv  (2,462 bytes)
NL-60339_20260531T0900Z.csv  (3,925 bytes)
NL-60332_20260603T2256Z.csv  (1,848 bytes)
NL-60311_20260606T0103Z.csv  (2,564 bytes)
NL-60381_20260609T1933Z.csv  (6,634 bytes)
NL-60388_20260613T1601Z.csv  (3,134 bytes)
CT-51159_13062026.csv  (10,995 bytes)
ST-40258_061526.csv  (4,454 bytes)
CT-51188_16062026.csv  (8,152 bytes)
NL-60318_20260617T0030Z.csv  (2,323 bytes)
CT-51188_18062026.csv  (10,675 bytes)
ST-40241_062026.csv  (4,920 bytes)
NL-60325_20260621T1458Z.csv  (17,212 bytes)
ST-40325_062326.csv  (2,674 bytes)
ST-40217_062426.csv  (1,954 bytes)
ST-40338_062626.csv  (4,242 bytes)
ST-40258_062826.csv  (2,704 bytes)
ST-40241_062926.csv  (2,525 bytes)
```

## lot\_ledger.csv

[Open the file](inputs/lot_ledger.csv) · CSV table, 8 KB

| entry | date | lot | shipment\_id | type | minutes | by | note |
|---|---|---|---|---|---|---|---|
| 1 | 2026-02-25 | HB2207 |   | OPEN | 20 | O. Nelson | per Dominicana Red de Salud lot release |
| 2 | 2026-02-26 | G4471A |   | OPEN | 15 | O. Nelson | per Magna Farma Export lot release |
| 3 | 2026-03-01 | AZ1180 |   | OPEN | 60 | O. Nelson | per Quifarma del Istmo lot release |
| 4 | 2026-03-07 | TR0912 |   | OPEN | 0 | O. Nelson | per IberoBiologics lot release |
| 5 | 2026-03-07 | LT3305 |   | OPEN | 15 | O. Nelson | per Magna Farma Export lot release |
| 6 | 2026-03-07 | HB2211 |   | OPEN | 15 | O. Nelson | per Quifarma del Istmo lot release |
| 7 | 2026-03-08 | G4471B |   | OPEN | 15 | O. Nelson | per Dominicana Red de Salud lot release |
| 8 | 2026-03-11 | G4476A |   | OPEN | 0 | O. Nelson | per Andina Vital Laboratorios lot release |
| 9 | 2026-03-18 | TR0915 |   | OPEN | 0 | O. Nelson | per Dominicana Red de Salud lot release |
| 10 | 2026-03-24 | AZ1184 |   | OPEN | 0 | O. Nelson | per IberoBiologics lot release |
| 11 | 2026-03-24 | G4478C |   | OPEN | 25 | O. Nelson | per Magna Farma Export lot release |
| 12 | 2026-04-01 | TR0918 |   | OPEN | 30 | O. Nelson | per Quifarma del Istmo lot release |
| 13 | 2026-04-05 | G4480A |   | OPEN | 15 | O. Nelson | per Dominicana Red de Salud lot release |
| 14 | 2026-04-06 | TR0921 |   | OPEN | 0 | O. Nelson | per IberoBiologics lot release |
| 15 | 2026-04-10 | LT3312 |   | OPEN | 15 | O. Nelson | per Dominicana Red de Salud lot release |
| 16 | 2026-04-14 | AZ1187 |   | OPEN | 25 | O. Nelson | per Magna Farma Export lot release |
| 17 | 2026-04-15 | G4483B |   | OPEN | 30 | O. Nelson | per Andina Vital Laboratorios lot release |
| 18 | 2026-04-17 | HB2219 |   | OPEN | 30 | O. Nelson | per IberoBiologics lot release |
| 19 | 2026-04-18 | TR0924 |   | OPEN | 0 | O. Nelson | per Quifarma del Istmo lot release |
| 20 | 2026-04-22 | TR0927 |   | OPEN | 0 | O. Nelson | per Magna Farma Export lot release |
| 21 | 2026-04-24 | LT3316 |   | OPEN | 120 | O. Nelson | per Dominicana Red de Salud lot release |
| 22 | 2026-04-27 | G4485A |   | OPEN | 0 | O. Nelson | per Quifarma del Istmo lot release |
| 23 | 2026-04-27 | TR0930 |   | OPEN | 30 | O. Nelson | per IberoBiologics lot release |
| 24 | 2026-04-28 | G4486A |   | OPEN | 0 | O. Nelson | per Quifarma del Istmo lot release |
| 25 | 2026-04-29 | AZ1190 |   | OPEN | 10 | O. Nelson | per Quifarma del Istmo lot release |
| 26 | 2026-05-05 | TR0933 |   | OPEN | 90 | O. Nelson | per Andina Vital Laboratorios lot release |
| 27 | 2026-05-12 | HB2224 |   | OPEN | 45 | O. Nelson | per Quifarma del Istmo lot release |
| 28 | 2026-05-12 | TR0933 | TQ-26-0262 | ADJ | 15 | O. Nelson | CF-113 repack at bench |
| 29 | 2026-05-16 | G4490A |   | OPEN | 25 | O. Nelson | per Magna Farma Export lot release |
| 30 | 2026-05-20 | TR0936 |   | OPEN | 25 | O. Nelson | per IberoBiologics lot release |
| 31 | 2026-05-20 | AZ1193 |   | OPEN | 15 | O. Nelson | per Quifarma del Istmo lot release |
| 32 | 2026-05-20 | G4491A |   | OPEN | 25 | O. Nelson | per Dominicana Red de Salud lot release |
| 33 | 2026-05-26 | HB2230 |   | OPEN | 52 | O. Nelson | per Andina Vital Laboratorios lot release |
| 34 | 2026-05-31 | HB2230 | TQ-26-0281 | ADJ | 45 | O. Nelson | CF-118 pallet left at MIA inbound dock door, reviewed ON |
| 35 | 2026-06-01 | HB2207 | TQ-26-0209 | RUN | 0 | tempcheck |   |
| 36 | 2026-06-01 | G4471A | TQ-26-0211 | RUN | 10 | tempcheck |   |
| 37 | 2026-06-01 | AZ1180 | TQ-26-0214 | RUN | 50 | tempcheck |   |
| 38 | 2026-06-01 | TR0912 | TQ-26-0216 | RUN | 20 | tempcheck |   |
| 39 | 2026-06-01 | G4471B | TQ-26-0217 | RUN | 0 | tempcheck |   |
| 40 | 2026-06-01 | LT3305 | TQ-26-0219 | RUN | 0 | tempcheck |   |
| 41 | 2026-06-01 | HB2211 | TQ-26-0222 | RUN | 10 | tempcheck |   |
| 42 | 2026-06-01 | G4476A | TQ-26-0225 | RUN | 80 | tempcheck |   |
| 43 | 2026-06-01 | TR0915 | TQ-26-0228 | RUN | 80 | tempcheck |   |
| 44 | 2026-06-01 | TR0918 | TQ-26-0230 | RUN | 120 | tempcheck |   |
| 45 | 2026-06-01 | AZ1184 | TQ-26-0231 | RUN | 90 | tempcheck |   |
| 46 | 2026-06-01 | G4478C | TQ-26-0234 | RUN | 20 | tempcheck |   |
| 47 | 2026-06-01 | TR0921 | TQ-26-0240 | RUN | 40 | tempcheck |   |
| 48 | 2026-06-01 | G4480A | TQ-26-0241 | RUN | 80 | tempcheck |   |
| 49 | 2026-06-01 | AZ1187 | TQ-26-0243 | RUN | 0 | tempcheck |   |
| 50 | 2026-06-01 | LT3312 | TQ-26-0244 | RUN | 0 | tempcheck |   |
| 51 | 2026-06-01 | TR0924 | TQ-26-0246 | RUN | 20 | tempcheck |   |
| 52 | 2026-06-01 | HB2219 | TQ-26-0247 | RUN | 70 | tempcheck |   |
| 53 | 2026-06-01 | G4483B | TQ-26-0250 | RUN | 180 | tempcheck |   |
| 54 | 2026-06-01 | LT3316 | TQ-26-0252 | RUN | 2570 | tempcheck |   |
| 55 | 2026-06-01 | TR0927 | TQ-26-0255 | RUN | 0 | tempcheck |   |
| 56 | 2026-06-01 | G4485A | TQ-26-0256 | RUN | 0 | tempcheck |   |
| 57 | 2026-06-01 | G4486A | TQ-26-0258 | RUN | 40 | tempcheck |   |
| 58 | 2026-06-01 | TR0930 | TQ-26-0259 | RUN | 100 | tempcheck |   |
| 59 | 2026-06-01 | TR0933 | TQ-26-0262 | RUN | 75 | tempcheck |   |

… (74 more rows in the original file)

## readers.py

[Open the file](inputs/readers.py) · Python code, 7 KB

```
"""
readers.py - logger file readers for TempCheck

Three logger makes come back to us:
    Sentinel T2     .csv   comma separated, US layout (Miami and some field stations)
    Criotrack CT-5  .csv   semicolon separated, Spanish headings, decimal comma
    NordLog N1      .csv   comma separated, ISO timestamps

Each reader returns a LoggerFile. All reading times are naive UTC datetimes.

L. Wagner, Applications
"""

import csv
import io
import logging
import zipfile
from collections import namedtuple
from datetime import datetime, timedelta

log = logging.getLogger("tempcheck")

Reading = namedtuple("Reading", "time value unit interval")


class LoggerFile:
    def __init__(self, name, make, serial, unit, interval, readings):
        self.name = name
        self.make = make
        self.serial = serial
        self.unit = unit
        self.interval = interval
        self.readings = readings

    def __repr__(self):
        return "<LoggerFile %s %s %d readings>" % (
            self.name, self.serial, len(self.readings))


class ReaderError(Exception):
    pass


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def _to_utc(local, offset_hours):
    """Naive local time plus a UTC offset in hours -> naive UTC."""
    return local - timedelta(hours=offset_hours)


def _minutes(text):
    """'10 min' -> 10"""
    return int(text.strip().split()[0])


def _unit(text):
    """Anything that ends in C or F, with or without the degree sign."""
    u = text.strip().upper()[-1:]
    if u not in ("C", "F"):
        raise ReaderError("unknown temperature unit %r" % text)
    return u


def _split_header(lines, sep):
    """Read 'name<sep>value' lines up to the first blank line.

    Returns (dict of header values, index of the first line after the blank).
    """
    head = {}
    for i, line in enumerate(lines):
        if not line.strip():
            return head, i + 1
        row = next(csv.reader([line], delimiter=sep))
        if len(row) >= 2:
            head[row[0].strip()] = row[1].strip()
    raise ReaderError("no data section")


# ---------------------------------------------------------------------------
# Sentinel T2
# ---------------------------------------------------------------------------

SENTINEL_OFFSET = -5        # Sentinels are set up on the Miami PC


def read_sentinel(name, text):
    lines = text.splitlines()
    head, start = _split_header(lines, ",")
    serial = head["Serial Number"]
    unit = _unit(head["Temperature Unit"])
    interval = _minutes(head["Sampling Interval"])

    readings = []
    for row in csv.DictReader(lines[start:]):
        stamp = "%s %s" % (row["Date"], row["Time"])
        local = datetime.strptime(stamp, "%m/%d/%Y %I:%M %p")
        temp = [v for k, v in row.items() if k and k.startswith("Temp")][0]
        readings.append(Reading(_to_utc(local, SENTINEL_OFFSET),
                                float(temp), unit, interval))
    return LoggerFile(name, "Sentinel", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# Criotrack CT-5
# ---------------------------------------------------------------------------

CRIOTRACK_ZONES = {
    "America/Bogota": -5,
    "America/Guayaquil": -5,
    "America/Lima": -5,
    "America/Panama": -5,
    "America/Guatemala": -6,
    "America/Santiago": -3,
    "America/New_York": -5,
}


def _criotrack_time(text):
    """Miami office exports month first, field stations day first."""
    text = text.strip()
    for fmt in ("%m/%d/%Y %H:%M", "%d/%m/%Y %H:%M"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise ReaderError("bad date %r" % text)


def _decimal_comma(text):
    """'4,8' -> 4.8   '-1,2' -> -1.2"""
    whole, _, frac = text.strip().partition(",")
    value = int(whole)
    if frac:
        part = int(frac) / 10 ** len(frac)
        value = value - part if value < 0 else value + part
    return float(value)


def read_criotrack(name, text):
    lines = text.splitlines()
    head, start = _split_header(lines, ";")
    serial = head["Número de serie"]
    unit = _unit(head["Unidad"])
    interval = _minutes(head["Intervalo"])
    offset = CRIOTRACK_ZONES.get(head.get("Huso horario", ""), -5)

    readings = []
    for row in csv.reader(lines[start + 1:], delimiter=";"):
        if len(row) < 3:
            continue
        local = _criotrack_time(row[1])
        readings.append(Reading(_to_utc(local, offset),
                                _decimal_comma(row[2]), unit, interval))
    return LoggerFile(name, "Criotrack", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# NordLog N1
# ---------------------------------------------------------------------------

def read_nordlog(name, text):
    head = {}
    body = []
    for line in text.splitlines():
        if line.startswith("#"):
            key, _, value = line[1:].partition(":")
            head[key.strip()] = value.strip()
        elif line.strip():
            body.append(line)
    serial = head["serial"]
    unit = _unit(head["unit"])
    interval = int(head["interval_s"]) // 60

    readings = []
    for row in csv.DictReader(body):
        when = datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
        readings.append(Reading(when, float(row["temp"]), unit, interval))
    return LoggerFile(name, "NordLog", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# archive
# ---------------------------------------------------------------------------

def read_one(name, raw):
    text = raw.decode("utf-8-sig")
    first = text.split("\n", 1)[0]
    if first.startswith("Sentinel"):
        return read_sentinel(name, text)
    if first.startswith("Criotrack"):
        return read_criotrack(name, text)
    if first.startswith("# NordLog"):
        return read_nordlog(name, text)
    raise ReaderError("not a logger file we know")


def load_archive(path):
    """Read every logger file in the zip.

    Returns {serial: [Reading, ...]} with the readings in time order.
    """
    by_serial = {}
    count = 0
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not name.lower().endswith(".csv"):
                continue
            try:
                lf = read_one(name, z.read(name))
            except Exception as exc:
                # one bad file should not stop the whole run
                log.info("skipped %s (%s)", name, exc)
                continue
            by_serial.setdefault(lf.serial, []).extend(lf.readings)
            count += 1
    for serial in by_serial:
        # same file sent in twice: drop the repeated lines
        by_serial[serial] = sorted(set(by_serial[serial]))
    log.info("%d logger files read, %d loggers", count, len(by_serial))
    return by_serial
```

## shipments.csv

[Open the file](inputs/shipments.csv) · CSV table, 5 KB

| shipment\_id | client | product | lot | goods\_from | pickup\_station | pickup\_local | delivery\_station | delivery\_local | loggers | cartons | awb |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TQ-26-0209 | DRS | VAX-120 | HB2207 |   | MIA | 2026-03-05 13:00 | SDQ | 2026-03-06 02:12 | NL-60311 | 77 | 406-96290235 |
| TQ-26-0211 | MGF | INS-310 | G4471A |   | MIA | 2026-03-03 09:30 | SDQ | 2026-03-04 00:30 | ST-40217 | 18 | 406-62371481 |
| TQ-26-0214 | QFM | LYO-440 | AZ1180 |   | MIA | 2026-03-07 17:00 | LIM | 2026-03-09 03:00 | ST-40233 | 33 | 406-90326375 |
| TQ-26-0216 | IBX | MAB-205 | TR0912 |   | BOG | 2026-03-11 20:00 | MIA | 2026-03-12 07:00 | CT-51107 NL-60318 | 39 | 729-63168291 |
| TQ-26-0217 | DRS | INS-310 | G4471B |   | MIA | 2026-03-17 08:15 | SDQ | 2026-03-17 19:45 | ST-40217 | 8 | 406-42186082 |
| TQ-26-0219 | MGF | CRT-015 | LT3305 |   | MIA | 2026-03-13 10:00 | GUA | 2026-03-14 14:00 | NL-60325 | 63 | 406-69407903 |
| TQ-26-0222 | QFM | VAX-120 | HB2211 |   | BOG | 2026-03-16 18:00 | MIA | 2026-03-17 04:00 | CT-51120 | 26 | 729-54244853 |
| TQ-26-0225 | AVL | INS-310 | G4476A |   | MIA | 2026-03-19 15:00 | UIO | 2026-03-20 01:00 | NL-60332 | 33 | 406-31037252 |
| TQ-26-0228 | DRS | MAB-205 | TR0915 |   | MIA | 2026-03-24 08:45 | SDQ | 2026-03-24 21:45 | ST-40241 NL-60339 | 76 | 406-74659443 |
| TQ-26-0230 | QFM | MAB-205 | TR0918 |   | SCL | 2026-04-04 19:20 | MIA | 2026-04-05 09:20 | CT-51133 | 91 | 045-86838640 |
| TQ-26-0231 | IBX | LYO-440 | AZ1184 |   | GRU | 2026-03-26 22:00 | MIA | 2026-03-27 09:00 | NL-60311 | 36 | 957-69738023 |
| TQ-26-0234 | MGF | INS-310 | G4478C |   | MIA | 2026-03-31 11:00 | PTY | 2026-03-31 18:00 | ST-40258 | 58 | 406-33242812 |
| TQ-26-0240 | IBX | MAB-205 | TR0921 |   | BOG | 2026-04-09 17:00 | MIA | 2026-04-13 18:00 | CT-51146 | 77 | 729-24067842 |
| TQ-26-0241 | DRS | INS-310 | G4480A |   | MIA | 2026-04-14 14:10 | SDQ | 2026-04-15 02:10 | NL-60346 | 75 | 406-37065630 |
| TQ-26-0243 | MGF | LYO-440 | AZ1187 |   | MIA | 2026-04-16 10:00 | SJU | 2026-04-16 19:00 | ST-40233 | 84 | 406-89558884 |
| TQ-26-0244 | DRS | CRT-015 | LT3312 |   | MIA | 2026-04-17 12:40 | SDQ | 2026-04-18 08:40 | NL-60325 | 71 | 406-71041305 |
| TQ-26-0246 | QFM | MAB-205 | TR0924 |   | LIM | 2026-04-20 21:00 | MIA | 2026-04-21 07:00 | NL-60318 | 95 | 530-76567400 |
| TQ-26-0247 | IBX | VAX-120 | HB2219 |   | BOG | 2026-04-22 19:00 | MIA | 2026-04-23 04:00 | NL-60332 | 79 | 729-76671980 |
| TQ-26-0250 | AVL | INS-310 | G4483B |   | MIA | 2026-04-24 13:30 | UIO | 2026-04-25 00:30 | ST-40264 | 9 | 406-37107405 |
| TQ-26-0252 | DRS | CRT-015 | LT3316 |   | MIA | 2026-04-27 09:00 | SDQ | 2026-04-30 09:00 | NL-60353 | 52 | 406-13934163 |
| TQ-26-0255 | MGF | MAB-205 | TR0927 |   | MIA | 2026-04-29 08:00 | SDQ | 2026-04-30 10:00 | ST-40270 NL-60346 | 53 | 406-71444435 |
| TQ-26-0256 | QFM | INS-310 | G4485A |   | MIA | 2026-04-30 22:30 | LIM | 2026-05-01 07:30 | NL-60360 | 56 | 406-49630420 |
| TQ-26-0258 | QFM | INS-310 | G4486A |   | GUA | 2026-05-02 12:00 | MIA | 2026-05-02 21:00 | NL-60311 | 91 | 202-24518550 |
| TQ-26-0259 | IBX | MAB-205 | TR0930 |   | BOG | 2026-05-05 18:00 | MIA | 2026-05-07 21:00 | CT-51162 | 79 | 729-58400053 |
| TQ-26-0262 | AVL | MAB-205 | TR0933 |   | BOG | 2026-05-11 17:00 | MIA | 2026-05-12 03:00 | NL-60318 | 88 | 729-11797026 |
| TQ-26-0264 | QFM | LYO-440 | AZ1190 |   | BOG | 2026-05-08 19:00 | MIA | 2026-05-09 07:00 | CT-51120 | 72 | 729-78489460 |
| TQ-26-0266 | AVL | MAB-205 | TR0933 | TQ-26-0262 | MIA | 2026-05-14 09:00 | GUA | 2026-05-14 16:00 | ST-40217 | 40 | 406-51695836 |
| TQ-26-0267 | AVL | MAB-205 | TR0933 | TQ-26-0262 | MIA | 2026-05-14 15:00 | UIO | 2026-05-15 00:00 | NL-60332 | 87 | 406-58819261 |
| TQ-26-0268 | AVL | MAB-205 | TR0933 | TQ-26-0262 | MIA | 2026-05-15 08:30 | SDQ | 2026-05-15 16:30 | ST-40258 | 78 | 406-18763371 |
| TQ-26-0270 | QFM | VAX-120 | HB2224 |   | BOG | 2026-05-18 18:20 | MIA | 2026-05-19 06:20 | ST-40283 NL-60346 | 91 | 729-26900646 |
| TQ-26-0271 | MGF | INS-310 | G4490A |   | MIA | 2026-05-20 16:00 | LIM | 2026-05-21 04:00 | ST-40296 | 50 | 406-13570163 |
| TQ-26-0273 | QFM | VAX-120 | HB2224 | TQ-26-0270 | MIA | 2026-05-21 11:00 | PTY | 2026-05-21 18:00 | ST-40233 | 34 | 406-64901535 |
| TQ-26-0274 | QFM | LYO-440 | AZ1193 |   | MIA | 2026-05-26 17:45 | LIM | 2026-05-27 04:45 | NL-60367 | 70 | 406-11901363 |
| TQ-26-0275 | IBX | MAB-205 | TR0936 |   | BOG | 2026-05-22 18:30 | MIA | 2026-05-23 05:30 | CT-51175 NL-60318 | 8 | 729-75596124 |
| TQ-26-0279 | DRS | INS-310 | G4491A |   | MIA | 2026-05-28 09:15 | SDQ | 2026-05-28 21:15 | ST-40309 NL-60374 | 91 | 406-74314262 |
| TQ-26-0281 | AVL | VAX-120 | HB2230 |   | BOG | 2026-05-30 17:30 | MIA | 2026-05-31 04:00 | NL-60339 | 20 | 729-66777885 |
| TQ-26-0283 | QFM | MAB-205 | TR0947 |   | UIO | 2026-06-14 08:00 | MIA | 2026-06-18 03:00 | CT-51188 | 28 | 145-38549346 |
| TQ-26-0284 | AVL | VAX-120 | HB2230 | TQ-26-0281 | MIA | 2026-06-03 10:00 | PTY | 2026-06-03 17:00 | NL-60332 | 46 | 406-86190182 |
| TQ-26-0285 | MGF | MAB-205 | TR0941 |   | MIA | 2026-06-08 09:00 | SDQ | 2026-06-09 15:00 | NL-60381 | 45 | 406-13014422 |
| TQ-26-0286 | AVL | VAX-120 | HB2230 | TQ-26-0284 | PTY | 2026-06-05 14:00 | GUA | 2026-06-05 18:00 | NL-60311 | 82 | 230-67153240 |
| TQ-26-0288 | IBX | MAB-205 | TR0944 |   | MIA | 2026-06-12 19:00 | GRU | 2026-06-13 12:00 | NL-60388 | 57 | 406-58361726 |
| TQ-26-0289 | AVL | VAX-120 | HB2216 | TQ-26-0292 | MIA | 2026-06-15 09:00 | GUA | 2026-06-15 17:00 | ST-40258 | 79 | 406-40908626 |
| TQ-26-0290 | DRS | VAX-120 | HB2234 |   | MIA | 2026-06-16 08:00 | SDQ | 2026-06-16 20:00 | NL-60318 | 14 | 406-95492526 |
| TQ-26-0291 | MGF | CRT-015 | LT3321 |   | MIA | 2026-06-17 10:00 | LIM | 2026-06-21 09:00 | NL-60325 | 24 | 406-84284185 |
| TQ-26-0292 | AVL | VAX-120 | HB2216 |   | BOG | 2026-06-10 16:00 | MIA | 2026-06-13 13:00 | CT-51159 | 48 | 729-64250970 |
| TQ-26-0293 | AVL | INS-310 | G4495A |   | MIA | 2026-06-19 14:00 | UIO | 2026-06-20 00:00 | ST-40241 | 50 | 406-68490936 |
| TQ-26-0294 | QFM | INS-310 | G4497A |   | SCL | 2026-06-22 20:00 | MIA | 2026-06-23 08:00 | ST-40325 | 56 | 045-50339660 |
| TQ-26-0296 | MGF | VAX-120 | HB2237 |   | MIA | 2026-06-24 09:40 | SJU | 2026-06-24 16:40 | ST-40217 | 18 | 406-46765552 |
| TQ-26-0297 | IBX | LYO-440 | AZ1197 |   | BOG | 2026-06-25 18:00 | MIA | 2026-06-26 04:00 | ST-40338 | 94 | 729-87184985 |
| TQ-26-0299 | DRS | INS-310 | G4499A |   | MIA | 2026-06-27 07:50 | SDQ | 2026-06-27 19:50 | ST-40258 | 7 | 406-34918553 |
| TQ-26-0301 | QFM | MAB-205 | TR0950 |   | LIM | 2026-06-28 22:00 | MIA | 2026-06-29 08:00 | ST-40241 | 58 | 530-32614820 |
| TQ-26-0303 | AVL | INS-310 | G4501A |   | MIA | 2026-07-02 14:00 | UIO |   | NL-60332 | 49 | 406-55593786 |
| TQ-26-0304 | DRS | VAX-120 | HB2241 |   | MIA | 2026-07-03 09:00 | SDQ |   | ST-40258 | 41 | 406-71187760 |

## tempcheck.py

[Open the file](inputs/tempcheck.py) · Python code, 7 KB

```
"""
tempcheck.py - temperature disposition of shipments

    python tempcheck.py --from 2026-03-01 --to 2026-06-30 --out dispositions.csv

Reads, from the folder given by --data (default: this folder)

    config.json         stations, products, limits
    shipments.csv       one line per shipment, exported from the WMS
    calibration.csv     logger calibration certificates
    lot_ledger.csv      exposure ledger, also written to
    logger_files.zip    logger downloads as they came in

and writes one line per shipment whose custody began in the period. The
customer portal picks the output file up by column position.

L. Wagner, Applications
"""

import argparse
import csv
import json
import logging
import os
import sys
from collections import namedtuple
from datetime import date, datetime, timedelta

import evaluate
import readers

VERSION = "1.6"

log = logging.getLogger("tempcheck")

Certificate = namedtuple("Certificate", "number serial date unit error")

OUT_COLUMNS = [
    "shipment_id", "client", "product", "lot",
    "custody_start_utc", "custody_end_utc",
    "loggers_assigned", "loggers_used",
    "min_c", "max_c", "mins_above", "mins_below", "longest_gap_min", "mkt_c",
    "goods_exposure_min", "disposition", "reason",
]

LEDGER_COLUMNS = [
    "entry", "date", "lot", "shipment_id", "type", "minutes", "by", "note"]


# ---------------------------------------------------------------------------
# input tables
# ---------------------------------------------------------------------------

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def station_to_utc(text, station, cfg):
    local = datetime.strptime(text, "%Y-%m-%d %H:%M")
    return local - timedelta(hours=cfg["stations"][station]["utc_offset"])


def load_shipments(path, cfg, first, last):
    """Shipments whose custody began in the period, in shipment order."""
    out = []
    for row in read_csv(path):
        picked = datetime.strptime(row["pickup_local"], "%Y-%m-%d %H:%M")
        if not first <= picked.date() <= last:
            continue
        if not row["delivery_local"]:
            log.info("%s: not delivered yet", row["shipment_id"])
            continue
        row["loggers"] = row["loggers"].split()
        row["start"] = station_to_utc(
            row["pickup_local"], row["pickup_station"], cfg)
        row["end"] = station_to_utc(
            row["delivery_local"], row["delivery_station"], cfg)
        out.append(row)
    out.sort(key=lambda r: r["shipment_id"])
    return out


def load_certificates(path):
    """{serial: Certificate}"""
    certs = {}
    for row in read_csv(path):
        certs[row["serial"]] = Certificate(
            row["certificate"], row["serial"], row["cert_date"],
            row["unit"], float(row["error_ind_minus_ref"]))
    return certs


# ---------------------------------------------------------------------------
# exposure ledger
# ---------------------------------------------------------------------------

class Ledger:
    """Minutes above the high limit, by lot (section 8)."""

    def __init__(self, path):
        self.path = path
        self.rows = read_csv(path)

    def post(self, shipment, minutes, run_date):
        self.rows.append({
            "entry": str(len(self.rows) + 1),
            "date": run_date.isoformat(),
            "lot": shipment["lot"],
            "shipment_id": shipment["shipment_id"],
            "type": "RUN",
            "minutes": str(minutes),
            "by": "tempcheck",
            "note": "",
        })

    def exposure(self, lot):
        return sum(int(r["minutes"]) for r in self.rows if r["lot"] == lot)

    def save(self):
        with open(self.path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, LEDGER_COLUMNS, lineterminator="\n")
            w.writeheader()
            w.writerows(self.rows)


# ---------------------------------------------------------------------------
# run
# ---------------------------------------------------------------------------

def fmt_temp(value):
    return "" if value is None else "%.1f" % value


def run(data, first, last, out_path, run_date):
    def here(name):
        return os.path.join(data, name)

    with open(here("config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    shipments = load_shipments(here("shipments.csv"), cfg, first, last)
    certs = load_certificates(here("calibration.csv"))
    ledger = Ledger(here("lot_ledger.csv"))
    archive = readers.load_archive(here("logger_files.zip"))

    results = []
    for s in shipments:
        fig, used = evaluate.measure(s, archive, certs, cfg)
        if fig is not None:
            ledger.post(s, fig.above, run_date)
        exposure = ledger.exposure(s["lot"])
        disposition, reason = evaluate.decide(s, fig, exposure, cfg)
        results.append({
            "shipment_id": s["shipment_id"],
            "client": s["client"],
            "product": s["product"],
            "lot": s["lot"],
            "custody_start_utc": s["start"].strftime("%Y-%m-%d %H:%M"),
            "custody_end_utc": s["end"].strftime("%Y-%m-%d %H:%M"),
            "loggers_assigned": len(s["loggers"]),
            "loggers_used": used,
            "min_c": fmt_temp(fig and fig.min_c),
            "max_c": fmt_temp(fig and fig.max_c),
            "mins_above": fig.above if fig else "",
            "mins_below": fig.below if fig else "",
            "longest_gap_min": fig.longest_gap if fig else "",
            "mkt_c": fmt_temp(fig and fig.mkt),
            "goods_exposure_min": exposure,
            "disposition": disposition,
            "reason": reason,
        })

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, OUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    ledger.save()
    return results


def main(argv=None):
    p = argparse.ArgumentParser(description="Temperature disposition run")
    p.add_argument("--from", dest="first", required=True,
                   type=date.fromisoformat, help="first custody date")
    p.add_argument("--to", dest="last", required=True,
                   type=date.fromisoformat, help="last custody date")
    p.add_argument("--out", required=True, help="output csv")
    p.add_argument("--data", default=os.path.dirname(os.path.abspath(__file__)))
    p.add_argument("--run-date", type=date.fromisoformat, default=date.today())
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if a.verbose else logging.WARNING,
        format="%(levelname)s %(message)s", stream=sys.stderr)

    results = run(a.data, a.first, a.last, a.out, a.run_date)
    tally = {}
    for r in results:
        tally[r["disposition"]] = tally.get(r["disposition"], 0) + 1
    print("TempCheck %s: %d shipments  %s" % (
        VERSION, len(results),
        "  ".join("%s %d" % kv for kv in sorted(tally.items()))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
