# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BREVA-2\_Imaging\_Manual\_v2.1.docx

[Open the file](inputs/BREVA-2_Imaging_Manual_v2.1.docx) · Word document, 39 KB

For CT technologists and coordinators at BREVA-2 sites, and for core lab staff. Sections 1 to 5 and 8 are for sites. Sections 6 and 7 are for core lab staff.

#### 1. Who does what

| **Role**             | **Person or group**                                                                    |
|----------------------|----------------------------------------------------------------------------------------|
| Core lab radiologist | Owns Sections 6 and 7. Signs each version.                                             |
| Operations           | Jeanette Hudson                                                                        |
| Imaging analysts     | Homer Alvarez (HA), Heather Richards (HR)                                              |
| Data management      | Raul Spencer                                                                           |
| Site CT lead         | Named on the site questionnaire. Loads the trial protocol and looks after the phantom. |

#### 2. Site and scanner set-up

2.1 Each site names one CT scanner for BREVA-2. The scanner is qualified with a phantom scan and one test upload before the first subject. All visits for a subject are done on the qualified scanner.

2.2 The site questionnaire records scanner, station name, software, reconstruction kernel and how long raw (projection) data stay on the scanner.

#### 3. CT acquisition

| **Setting**                             | **Siemens**              | **GE**                              | **Philips**                          |
|-----------------------------------------|--------------------------|-------------------------------------|--------------------------------------|
| Tube voltage                            | 120 kVp                  | 120 kVp                             | 120 kVp                              |
| CTDIvol by BMI (\<20 / 20 to 30 / \>30) | 4.2 / 7.6 / 11.4 mGy     | 4.2 / 7.6 / 11.4 mGy                | 4.2 / 7.6 / 11.4 mGy                 |
| Slice thickness / spacing               | 0.75 / 0.5 mm            | 0.625 / 0.5 mm                      | 0.67 / 0.5 mm                        |
| Kernel                                  | B35f                     | STANDARD                            | B                                    |
| Reconstruction                          | Filtered back projection | Filtered back projection (ASiR off) | Filtered back projection (iDose off) |
| Contrast                                | None                     | None                                | None                                 |

3.1 Scan supine, arms up, head first, apices to bases in one breath-hold. Include all of both lungs.

3.2 Sites may send their own clinical reconstructions as well as the trial series.

#### 4. Breath-hold

4.1 Practice twice before the scan. Script: "Take a deep breath in. Let it out. Take another deep breath in. Let it out. Now breathe in all the way, all the way, and hold it. Do not breathe."

4.2 Use the same script at every visit. Start the scan one to two seconds after the hold begins.

#### 5. Sending scans

5.1 Upload all series within 7 calendar days of the scan. Remove names and record numbers. Keep station name, kernel, slice and contrast tags.

5.2 Raw data are kept on the scanner for as long as the site normally keeps them.

#### 6. Core lab quality control

6.1 Timing. QC is completed within 30 calendar days of receipt.

6.2 Protocol check. The analyst opens the thin-section inspiratory series and checks slice thickness, kernel and kVp against Section 3, and looks for a contrast entry in the header.

6.3 Coverage. The analyst scrolls through the series and confirms that apices and bases are included.

6.4 Inspiration. Total lung volume (TLV) at D45 and M6 must be within 10% of the subject's baseline TLV. If it is not, the scan fails and the analyst asks the site for a repeat CT.

6.5 Measurement. The analyst runs the lobar segmentation and enters TLV, target lobe volume and target lobe LAA-950 in the tracker.

6.6 Status. Each scan is marked PASS or FAIL. Failed scans are excluded from all CT analyses.

6.7 Baseline report. For every baseline scan the site is sent the target lobe LAA-950 and the QC status before Day 0.

6.8 Records. Results go in the QC tracker with the analyst's initials. The radiologist reviews the tracker once a year.

#### 7. Phantom

7.1 Each qualified scanner images the trial lung phantom once a month with the trial protocol. The analyst records mean HU for each insert.

| **Insert**           | **Certified value (HU)** |
|----------------------|--------------------------|
| Water                | 0                        |
| Lung-equivalent foam | -856                     |
| Air hole             | -1000                    |
| Acrylic              | 120                      |

7.2 The phantom passes if water is within 4 HU of zero.

7.3 If the phantom fails, the site is asked to recalibrate and rescan it.

#### 8. Questions

breva2@nokomisimagingcore.com

#### Version history

| **Version** | **Date**    | **Change**                                       |
|-------------|-------------|--------------------------------------------------|
| 1.0         | 14 Mar 2025 | First issue                                      |
| 2.0         | 5 May 2025  | Philips column added, phantom section moved to 7 |
| 2.1         | 2 Jun 2025  | Upload time changed from 5 to 7 days             |

## BREVA-2\_QC\_tracker\_2026-05-11.xlsx

[Open the file](inputs/BREVA-2_QC_tracker_2026-05-11.xlsx) · Excel workbook, 28 KB

**Sheet: Scans**

| Subject | Visit | Scan date | Received | QC date | Analyst | Series measured (no.) | TLV (mL) | TLV change vs BL (%) | Target lobe vol (mL) | Target lobe LAA-950 (%) | QC status | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | BL | 2025-06-05 | 2025-06-08 | 2025-06-13 | HR | 2 | 5826 |   | 1351 | 34.4 | PASS | Complete, no motion. |
| 01-001 | D45 | 2025-07-28 | 2025-07-29 | 2025-08-18 | HA | 2 | 4926 | -15.4 | 215 | 0 | FAIL | TLV -15.4% vs BL, outside 10%. |
| 01-001 | M6 | 2025-12-26 | 2025-12-28 | 2026-01-08 | HA | 2 | 4794 | -17.7 | 170 | 0 | FAIL | TLV -17.7% vs BL, outside 10%. |
| 01-002 | BL | 2025-06-24 | 2025-06-25 | 2025-07-05 | HA | 2 | 5025 |   | 1448 | 28.5 | PASS | Posterior tracheal wall bows forward, otherwise ok. |
| 01-002 | D45 | 2025-08-21 | 2025-08-26 | 2025-09-08 | HA | 2 | 4831 | -3.9 | 252 | 0 | PASS | ok |
| 01-002 | M6 | 2026-01-02 | 2026-01-04 | 2026-01-14 | HR | 2 | 4905 | -2.4 | 254 | 0 | PASS | Mild motion at bases, acceptable. |
| 01-003 | BL | 2025-07-14 | 2025-07-15 | 2025-07-28 | HA | 2 | 6120 |   | 1642 | 40.7 | PASS |   |
| 01-003 | D45 | 2025-09-09 | 2025-09-11 | 2025-09-22 | HA | 2 | 5839 | -4.6 | 1162 | 41.2 | PASS | ok |
| 01-003 | M6 | 2026-01-26 | 2026-01-29 | 2026-02-13 | HA | 2 | 5670 | -7.4 | 1311 | 37.9 | FAIL | 5 mm slices. Excluded. |
| 01-004 | BL | 2025-08-08 | 2025-08-12 | 2025-08-22 | HR | 2 | 5573 |   | 1281 | 35.3 | PASS |   |
| 01-004 | D45 | 2025-10-06 | 2025-10-08 | 2025-10-20 | HA | 2 | 5712 | 2.5 | 1330 | 37.3 | PASS | Mild motion at bases, acceptable. |
| 01-004 | M6 | 2026-02-19 | 2026-02-22 | 2026-03-16 | HR | 2 | 5601 | 0.5 | 1300 | 35 | PASS |   |
| 01-005 | BL | 2025-09-02 | 2025-09-08 | 2025-09-25 | HR | 2 | 5785 |   | 1717 | 51.4 | PASS | Complete, no motion. |
| 01-005 | D45 | 2025-11-11 | 2025-11-13 | 2025-12-05 | HA | 2 | 5268 | -8.9 | 1090 | 50.7 | PASS |   |
| 01-005 | M6 | 2026-03-27 | 2026-04-01 | 2026-04-14 | HR | 2 | 5278 | -8.8 | 1080 | 50.6 | PASS | Mild motion at bases, acceptable. |
| 01-006 | BL | 2025-09-24 | 2025-09-29 | 2025-10-08 | HR | 2 | 7486 |   | 1725 | 42.6 | PASS | ok |
| 01-006 | D45 | 2025-12-17 | 2025-12-22 | 2026-01-05 | HA | 2 | 7083 | -5.4 | 1226 | 43.7 | PASS | ok |
| 01-006 | M6 | 2026-04-27 | 2026-04-28 |   |   |   |   |   |   |   | PENDING | not started |
| 01-007 | BL | 2025-11-18 | 2025-11-19 | 2025-11-28 | HA | 2 | 6322 |   | 1850 | 52.9 | PASS |   |
| 01-007 | D45 | 2026-01-19 | 2026-01-24 | 2026-02-02 | HA | 2 | 6367 | 0.7 | 1853 | 52 | PASS | Mild motion at bases, acceptable. |
| 01-008 | BL | 2026-01-07 | 2026-01-08 | 2026-01-16 | HR | 2 | 7867 |   | 2130 | 42.5 | PASS | Rec'd in 2 parts, complete. |
| 01-008 | D45 | 2026-03-02 | 2026-03-04 | 2026-03-23 | HA | 2 | 7497 | -4.7 | 1456 | 45.6 | PASS |   |
| 01-009 | BL | 2026-03-02 | 2026-03-04 | 2026-03-19 | HA | 2 | 6418 |   | 1410 | 54.1 | PASS | Complete, no motion. |
| 01-009 | D45 | 2026-04-27 | 2026-05-03 | 2026-05-07 | HA | 2 | 5299 | -17.4 | 1184 | 43.2 | FAIL | TLV -17.4% vs BL, outside 10%. Posterior tracheal wall bowed forward at the arch. |
| 01-010 | BL | 2026-04-14 | 2026-04-17 | 2026-04-27 | HA | 2 | 6085 |   | 1714 | 42.6 | PASS | Rec'd in 2 parts, complete. |
| 02-001 | BL | 2025-06-04 | 2025-06-10 | 2025-06-23 | HR | 2 | 5154 |   | 1450 | 39.8 | PASS |   |
| 02-001 | D45 | 2025-08-06 | 2025-08-12 | 2025-08-26 | HA | 2 | 4817 | -6.5 | 1025 | 41 | PASS | ok |
| 02-001 | M6 | 2025-12-29 | 2025-12-31 | 2026-01-12 | HR | 2 | 4814 | -6.6 | 1004 | 38.6 | PASS | Mild motion at bases, acceptable. |
| 02-002 | BL | 2025-07-01 | 2025-07-07 | 2025-07-18 | HA | 2 | 6653 |   | 1495 | 50.4 | PASS | Complete, no motion. |
| 02-002 | D45 | 2025-09-02 | 2025-09-05 | 2025-09-22 | HA | 2 | 6838 | 2.8 | 1521 | 51.6 | PASS | Slight cardiac motion LLL, acceptable. |
| 02-002 | M6 | 2026-01-13 | 2026-01-17 | 2026-02-05 | HA | 2 | 5584 | -16.1 | 1248 | 40.6 | FAIL | TLV -16.1% vs BL, outside 10%. |
| 02-003 | BL | 2025-07-28 | 2025-07-31 | 2025-08-18 | HA | 2 | 6705 |   | 1956 | 33.1 | PASS | Rec'd in 2 parts, complete. |
| 02-003 | D45 | 2025-09-30 | 2025-10-03 | 2025-10-23 | HR | 2 | 6319 | -5.8 | 1262 | 24 | PASS | Slight cardiac motion LLL, acceptable. |
| 02-003 | M6 | 2026-02-09 | 2026-02-13 | 2026-03-03 | HA | 2 | 6128 | -8.6 | 1217 | 21.1 | PASS | Slight cardiac motion LLL, acceptable. |
| 02-004 | BL | 2025-08-18 | 2025-08-21 | 2025-09-05 | HA | 2 | 6755 |   | 1540 | 52.5 | PASS |   |
| 02-004 | D45 | 2025-11-04 | 2025-11-06 | 2025-11-28 | HA | 2 | 6289 | -6.9 | 964 | 51.8 | PASS |   |
| 02-004 | M6 | 2026-03-19 | 2026-03-22 | 2026-03-31 | HA | 2 | 6469 | -4.2 | 965 | 52 | FAIL | Kernel LUNG, not on list. Asked site for re-recon, raw data already purged. |
| 02-005 | BL | 2025-09-26 | 2025-09-27 | 2025-10-10 | HR | 2 | 5562 |   | 1634 | 34.4 | PASS | Slight cardiac motion LLL, acceptable. |
| 02-005 | D45 | 2025-12-01 | 2025-12-03 | 2025-12-19 | HA | 2 | 4471 | -19.6 | 362 | 0 | FAIL | TLV -19.6% vs BL, outside 10%. |
| 02-005 | M6 | 2026-04-08 | 2026-04-10 | 2026-04-20 | HR | 2 | 4406 | -20.8 | 301 | 0 | FAIL | TLV -20.8% vs BL, outside 10%. |
| 02-006 | BL | 2025-10-07 | 2025-10-11 | 2025-10-30 | HR | 2 | 5267 |   | 1422 | 50.7 | PASS |   |
| 02-006 | D45 | 2025-12-24 | 2025-12-29 | 2026-01-12 | HR | 2 | 5063 | -3.9 | 990 | 50.4 | PASS |   |
| 02-006 | M6 | 2026-05-08 | 2026-05-11 |   |   |   |   |   |   |   | PENDING | not started |
| 02-007 | BL | 2025-11-10 | 2025-11-11 | 2025-11-28 | HA | 2 | 5681 |   | 1230 | 40.7 | PASS | ok |
| 02-007 | D45 | 2026-01-26 | 2026-01-29 | 2026-02-09 | HA | 2 | 5829 | 2.6 | 1259 | 45.4 | FAIL | Kernel LUNG, not on list. Asked site for re-recon, raw data already purged. |
| 02-008 | BL | 2026-01-26 | 2026-01-27 | 2026-02-06 | HA | 2 | 6827 |   | 2019 | 41.6 | PASS |   |
| 02-008 | D45 | 2026-03-25 | 2026-03-26 | 2026-04-17 | HR | 2 | 5985 | -12.3 | 1232 | 42.7 | FAIL | Apices cut off, scan starts too low. TLV -12.3% vs BL, outside 10%. |
| 02-009 | BL | 2026-04-21 | 2026-04-22 | 2026-05-01 | HR | 2 | 7016 |   | 1565 | 30.6 | FAIL | Kernel LUNG, not on list. Asked site for re-recon, raw data already purged. |
| 03-001 | BL | 2025-06-09 | 2025-06-14 | 2025-06-24 | HA | 2 | 5852 |   | 1681 | 36.9 | PASS |   |
| 03-001 | D45 | 2025-08-18 | 2025-08-22 | 2025-09-02 | HR | 2 | 5986 | 2.3 | 1744 | 37 | PASS |   |
| 03-001 | M6 | 2025-12-22 | 2025-12-23 | 2026-01-05 | HA | 2 | 5820 | -0.5 | 1689 | 35.9 | PASS |   |
| 03-002 | BL | 2025-07-14 | 2025-07-20 | 2025-08-04 | HA | 2 | 6402 |   | 1804 | 49.5 | PASS |   |
| 03-002 | D45 | 2025-09-24 | 2025-09-30 | 2025-10-09 | HR | 2 | 5995 | -6.4 | 1223 | 49.1 | PASS |   |
| 03-002 | M6 | 2026-02-02 | 2026-02-08 | 2026-02-17 | HR | 2 | 5939 | -7.2 | 1182 | 47.7 | PASS |   |
| 03-003 | BL | 2025-08-04 | 2025-08-07 | 2025-08-29 | HA | 2 | 6087 |   | 1415 | 33.5 | PASS |   |
| 03-003 | D45 | 2025-10-27 | 2025-11-02 | 2025-11-18 | HA | 2 | 5863 | -3.7 | 937 | 34.3 | PASS | ok |
| 03-003 | M6 | 2026-02-27 | 2026-03-01 | 2026-03-23 | HA | 2 | 5694 | -6.5 | 879 | 40.8 | FAIL | Kernel B60f, not on list. Asked site for re-recon, raw data already purged. |
| 03-004 | BL | 2025-09-22 | 2025-09-23 | 2025-10-03 | HA | 2 | 7385 |   | 1980 | 42 | PASS |   |
| 03-004 | D45 | 2025-11-20 | 2025-11-24 | 2025-12-11 | HA | 2 | 6151 | -16.7 | 371 | 0 | FAIL | TLV -16.7% vs BL, outside 10%. |

… (103 more rows in the original file)

**Sheet: Subjects**

| Subject | Sex | Age | Target lobe | Plethysmography TLC (L) | Day 0 | Day 0 status | Note |
|---|---|---|---|---|---|---|---|
| 01-001 | F | 71 | RUL | 6.68 | 2025-06-17 | done |   |
| 01-002 | M | 64 | LUL | 7.09 | 2025-07-08 | done |   |
| 01-003 | F | 69 | LLL | 6.75 | 2025-07-29 | done |   |
| 01-004 | F | 72 | RUL | 6.29 | 2025-08-26 | done |   |
| 01-005 | F | 56 | LUL | 6.55 | 2025-09-30 | done |   |
| 01-006 | M | 63 | RUL | 8.49 | 2025-10-28 | done |   |
| 01-007 | M | 56 | LUL | 7.41 | 2025-12-09 | done |   |
| 01-008 | M | 60 | LLL | 8.5 | 2026-01-20 | done |   |
| 01-009 | M | 76 | RUL | 7.41 | 2026-03-20 | done |   |
| 01-010 | F | 74 | LUL | 6.89 | 2026-04-28 | done |   |
| 02-001 | F | 60 | LUL | 5.71 | 2025-06-24 | done |   |
| 02-002 | M | 58 | RUL | 7.72 | 2025-07-22 | done |   |
| 02-003 | M | 73 | LUL | 7.42 | 2025-08-19 | done |   |
| 02-004 | M | 68 | RUL | 7.63 | 2025-09-16 | done |   |
| 02-005 | F | 69 | LUL | 6.26 | 2025-10-14 | done |   |
| 02-006 | F | 76 | LLL | 6.02 | 2025-11-04 | done |   |
| 02-007 | F | 56 | RUL | 6.25 | 2025-12-16 | done |   |
| 02-008 | M | 56 | LUL | 7.52 | 2026-02-10 | done |   |
| 02-009 | M | 56 | RUL | 8.1 | 2026-05-05 | done |   |
| 03-001 | F | 58 | LUL | 6.54 | 2025-07-01 | done |   |
| 03-002 | M | 67 | LUL | 7.08 | 2025-08-05 | done |   |
| 03-003 | M | 77 | RUL | 7.07 | 2025-09-09 | done |   |
| 03-004 | M | 58 | LLL | 8.17 | 2025-10-07 | done |   |
| 03-005 | F | 75 | LUL | 6.78 | 2025-11-11 | done |   |
| 03-006 | M | 63 | RLL | 7.8 | 2025-12-02 | done |   |
| 03-007 | M | 74 | LUL | 8.64 | 2026-01-13 | done |   |
| 03-008 | M | 57 | LUL | 7.03 | 2026-03-09 | done |   |
| 04-001 | M | 57 | LUL | 8.07 | 2025-07-15 | done |   |
| 04-002 | F | 74 | RUL | 6.88 | 2025-08-12 | done | Iodine allergy listed on site intake sheet |
| 04-003 | M | 66 | LLL | 8.55 | 2025-09-02 | done |   |
| 04-004 | M | 58 | LUL | 8.69 | 2025-09-30 | done |   |
| 04-005 | F | 77 | LUL | 6.1 | 2025-10-21 | done |   |
| 04-006 | F | 67 | RUL | 5.83 | 2025-11-05 | done |   |
| 04-007 | M | 62 | LUL | 7.07 | 2025-12-30 | done |   |
| 04-008 | M | 58 | LUL | 7.56 | 2026-04-20 | done |   |
| 05-001 | M | 75 | RUL | 7.78 | 2025-07-10 | done |   |
| 05-002 | F | 77 | LUL | 6.59 | 2025-08-21 | done |   |
| 05-003 | F | 75 | LUL | 5.95 | 2025-10-02 | done |   |
| 05-004 | M | 65 | LLL | 8.1 | 2025-10-30 | done | See A. Stallworth email 7 May |
| 05-005 | M | 69 | RUL | 8.6 | 2026-01-27 | done |   |
| 05-006 | F | 63 | LUL | 6.25 | 2026-03-03 | done |   |
| 05-007 | M | 58 | RUL | 7.17 | 2026-05-21 | planned | Day 0 booked 21 May |
| 06-001 | F | 70 | LLL | 6.02 | 2025-06-26 | done |   |
| 06-002 | F | 67 | LUL | 6.29 | 2025-07-31 | done |   |
| 06-003 | F | 75 | RUL | 6.27 | 2025-08-28 | done |   |
| 06-004 | M | 61 | LUL | 7.78 | 2025-09-25 | done |   |
| 06-005 | F | 70 | LUL | 6.49 | 2025-10-23 | done |   |
| 06-006 | M | 58 | RUL | 7.64 | 2025-12-04 | done |   |
| 06-007 | F | 59 | LUL | 6.74 | 2026-01-15 | done |   |
| 06-008 | F | 66 | LLL | 6.74 | 2026-02-19 | done |   |
| 06-009 | M | 61 | LUL | 8.64 | 2026-04-09 | done |   |
| 07-001 | F | 72 | LUL | 6.27 | 2025-07-17 | done |   |
| 07-002 | M | 64 | RUL | 8.43 | 2025-08-14 | done |   |
| 07-003 | M | 62 | LUL | 8.29 | 2025-09-11 | done |   |
| 07-004 | F | 73 | LLL | 5.96 | 2025-10-09 | done |   |
| 07-005 | M | 72 | LUL | 7.22 | 2025-10-30 | done |   |
| 07-006 | F | 75 | RUL | 6.05 | 2025-12-11 | done |   |
| 07-007 | M | 60 | LUL | 8.67 | 2026-02-24 | done |   |
| 08-001 | M | 71 | LUL | 8.41 | 2025-08-07 | done |   |

… (5 more rows in the original file)

**Sheet: Repeat CT requests**

| Request | Subject | Visit | Requested | Reason | Status | Note |
|---|---|---|---|---|---|---|
| RR-01 | 06-002 | D45 | 2025-10-02 | Inspiration (TLV) | Closed | Window passed. Left as FAIL. |
| RR-02 | 01-001 | M6 | 2026-01-08 | Inspiration (TLV) | Closed | Site PI declined repeat. Left as FAIL. |
| RR-03 | 03-006 | D45 | 2026-02-02 | Inspiration (TLV) | Closed | Window passed. Left as FAIL. |
| RR-04 | 02-002 | M6 | 2026-02-05 | Inspiration (TLV) | Closed | Window passed before site could schedule. Left as FAIL. |
| RR-05 | 07-003 | M6 | 2026-03-17 | Inspiration (TLV) | Closed | Subject travelling, window passed 31 Mar. Left as FAIL. |
| RR-06 | 06-004 | M6 | 2026-04-13 | Inspiration (TLV) | Open | Site asking for a window deviation |
| RR-07 | 04-004 | M6 | 2026-04-13 | Inspiration (TLV) | Open | Subject not reached yet |
| RR-08 | 02-005 | M6 | 2026-04-20 | Inspiration (TLV) | Open | Booked Tue 19 May, deviation requested |
| RR-09 | 07-007 | D45 | 2026-04-30 | Inspiration (TLV) | Open | Booked Mon 18 May, deviation requested |
| RR-10 | 07-005 | M6 | 2026-05-06 | Inspiration (TLV) | Open | Booked Mon 18 May |
| RR-11 | 01-009 | D45 | 2026-05-07 | Inspiration (TLV) | Open | Site looking for a slot this week |
| RR-12 | 05-004 | M6 | 2026-05-08 | Inspiration (TLV) | Open | No reply from scheduling |
| RR-13 | 04-006 | M6 | 2026-05-08 | Inspiration (TLV), kernel | Open | Site can do any weekday |

**Sheet: Sites**

| Set up from site initiation questionnaires, summer 2025. Raw data: last day available = scan date + days kept. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Site | Name | City | Scanner qualified | Station name | Agreed kernel | Raw data kept (days) | Qualified on | Contact |
| 01 | St. Brendan's Medical Center | St. Paul, MN | Siemens SOMATOM Definition AS+ | SBCT02 | B35f | 30 | 2025-05-20 |   |
| 02 | Red Cedar Regional Hospital | Eau Claire, WI | GE Revolution EVO | RCCT1 | STANDARD | 7 | 2025-05-28 |   |
| 03 | Prairie Coteau Medical Center | Sioux Falls, SD | Siemens SOMATOM Definition AS | PCCT3 | B35f | 14 | 2025-06-03 | Jacqueline Harrison, CT supervisor |
| 04 | Superior Shore Lung Center | Duluth, MN | Philips Ingenuity CT | SSLC\_CT1 | B | 21 | 2025-06-09 |   |
| 05 | Iron Trail Medical Center | Hibbing, MN | GE Optima CT660 | ITCT1 | STANDARD | 10 | 2025-06-12 | Arjun Stallworth, research coordinator |
| 06 | Coulee Ridge Hospital | La Crosse, WI | Siemens SOMATOM Definition Edge | CRHCT\_A | B35f | 30 | 2025-05-22 | Opal Fontenot, CT physics lead |
| 07 | Three Rivers University Hospital | Davenport, IA | Siemens SOMATOM Definition Flash | TRUHCT4 | B35f | 14 | 2025-06-04 | Kelly Ramirez, research coordinator |
| 08 | Platte Bend Medical Center | Omaha, NE | GE Discovery CT750 HD | PBCT2 | STANDARD | 14 | 2025-06-24 |   |

**Sheet: Phantom**

| Site | Station name | Phantom date | Water (HU) | Lung foam (HU) | Air hole (HU) | Acrylic (HU) | Noise SD, water (HU) | Result | Checked by |
|---|---|---|---|---|---|---|---|---|---|
| 01 | SBCT02 | 2025-06-06 | 0.5 | -855.8 | -999 | 119.8 | 18.2 | PASS | HA |
| 01 | SBCT02 | 2025-07-08 | 0.4 | -855.9 | -998.8 | 120.9 | 17.6 | PASS | HA |
| 01 | SBCT02 | 2025-08-04 | 0.5 | -856.9 | -999 | 119.5 | 17.6 | PASS | HA |
| 01 | SBCT02 | 2025-09-08 | -0.1 | -856 | -998.6 | 119.9 | 16.8 | PASS | HR |
| 01 | SBCT02 | 2025-10-06 | -0.3 | -857.6 | -998.2 | 120 | 18.3 | PASS | HR |
| 01 | SBCT02 | 2025-11-03 | -1.3 | -857 | -999.1 | 119.8 | 16.7 | PASS | HA |
| 01 | SBCT02 | 2025-12-08 | 0.1 | -855.1 | -999.8 | 120.4 | 18.2 | PASS | HA |
| 01 | SBCT02 | 2026-01-05 | 0.9 | -856 | -998.2 | 118.8 | 18.1 | PASS | HA |
| 01 | SBCT02 | 2026-02-05 | -0.3 | -855.8 | -998.2 | 119 | 17.9 | PASS | HR |
| 01 | SBCT02 | 2026-03-09 | -0.4 | -856.7 | -998.7 | 119.3 | 18.9 | PASS | HR |
| 01 | SBCT02 | 2026-04-06 | -0.3 | -855.7 | -999.5 | 120.8 | 16.6 | PASS | HA |
| 01 | SBCT02 | 2026-05-04 | -0.7 | -856.8 | -998.6 | 121.3 | 17.2 | PASS | HR |
| 02 | RCCT1 | 2025-06-09 | 0.3 | -855.1 | -998.7 | 120 | 18.2 | PASS | HA |
| 02 | RCCT1 | 2025-07-08 | -0.2 | -856.8 | -998.4 | 118.8 | 16.5 | PASS | HR |
| 02 | RCCT1 | 2025-08-11 | -0.4 | -857.4 | -999.4 | 121.1 | 19.1 | PASS | HA |
| 02 | RCCT1 | 2025-09-09 | -0.1 | -856.8 | -998.3 | 119 | 17 | PASS | HR |
| 02 | RCCT1 | 2025-10-06 | 0.1 | -854.9 | -998.2 | 120.1 | 16.5 | PASS | HR |
| 02 | RCCT1 | 2025-11-06 | -0.2 | -855.6 | -999.6 | 118.7 | 18.5 | PASS | HR |
| 02 | RCCT1 | 2025-12-04 | 0.6 | -855 | -999.8 | 120.5 | 17.8 | PASS | HR |
| 02 | RCCT1 | 2026-01-05 | 0 | -854.5 | -998.4 | 120.9 | 19.3 | PASS | HA |
| 02 | RCCT1 | 2026-02-09 | 0.7 | -854.9 | -999.7 | 120.4 | 16.6 | PASS | HA |
| 02 | RCCT1 | 2026-03-04 | -0.9 | -856.8 | -999.7 | 120.5 | 18.1 | PASS | HR |
| 02 | RCCT1 | 2026-04-03 | 0.5 | -855.6 | -998.5 | 119.8 | 17.6 | PASS | HR |
| 02 | RCCT1 | 2026-05-04 | -1.1 | -857.2 | -998.3 | 119 | 18.1 | PASS | HR |
| 03 | PCCT3 | 2025-06-13 | 0.7 | -856.1 | -999.8 | 118.9 | 16.5 | PASS | HR |
| 03 | PCCT3 | 2025-07-08 | 0.2 | -857 | -998.3 | 120.8 | 17.7 | PASS | HR |
| 03 | PCCT3 | 2025-08-08 | -0.3 | -855.7 | -998.7 | 121.3 | 16.9 | PASS | HR |
| 03 | PCCT3 | 2025-09-02 | 0.5 | -854.8 | -998.4 | 118.9 | 18.8 | PASS | HA |
| 03 | PCCT3 | 2025-10-08 | 0.3 | -856.8 | -999.3 | 120.5 | 17.4 | PASS | HR |
| 03 | PCCT3 | 2025-11-06 | 0.4 | -855.2 | -998.8 | 118.8 | 18 | PASS | HA |
| 03 | PCCT3 | 2025-12-08 | 1.2 | -854.4 | -999.8 | 120.6 | 18.8 | PASS | HR |
| 03 | PCCT3 | 2026-01-06 | -0.2 | -856.3 | -999.6 | 119.3 | 17.7 | PASS | HR |
| 03 | PCCT3 | 2026-02-02 | 0.1 | -855.1 | -999.2 | 120.7 | 16.7 | PASS | HA |
| 03 | PCCT3 | 2026-03-05 | 0.3 | -855.2 | -999.5 | 119.7 | 18.5 | PASS | HR |
| 03 | PCCT3 | 2026-04-08 | 0.8 | -855.4 | -999.1 | 120.5 | 19.1 | PASS | HR |
| 03 | PCCT3 | 2026-05-08 | -0.4 | -855.7 | -998.2 | 118.9 | 17.9 | PASS | HA |
| 04 | SSLC\_CT1 | 2025-06-23 | -0.4 | -855.7 | -999.3 | 119 | 18.2 | PASS | HR |
| 04 | SSLC\_CT1 | 2025-07-02 | -1.1 | -856.8 | -999.2 | 118.8 | 18.3 | PASS | HA |
| 04 | SSLC\_CT1 | 2025-08-08 | -0.2 | -857.3 | -998.9 | 119.1 | 19.3 | PASS | HR |
| 04 | SSLC\_CT1 | 2025-09-03 | 0.3 | -855.3 | -999.5 | 120.7 | 17.7 | PASS | HA |
| 04 | SSLC\_CT1 | 2025-10-09 | 0.6 | -855.4 | -999.7 | 120.2 | 17 | PASS | HR |
| 04 | SSLC\_CT1 | 2025-12-02 | -0.5 | -857.4 | -998.2 | 119 | 17.4 | PASS | HA |
| 04 | SSLC\_CT1 | 2026-01-08 | 0.7 | -856 | -999.8 | 119.9 | 18.3 | PASS | HR |
| 04 | SSLC\_CT1 | 2026-02-06 | -0.1 | -856.6 | -999.7 | 120.6 | 19.1 | PASS | HR |
| 04 | SSLC\_CT1 | 2026-03-03 | -1.2 | -857.5 | -999.9 | 119.9 | 16.8 | PASS | HR |
| 04 | SSLC\_CT1 | 2026-04-06 | -0.2 | -855.5 | -999 | 119.5 | 18.1 | PASS | HA |
| 05 | ITCT1 | 2025-06-23 | 0.8 | -855.2 | -999.5 | 118.9 | 17 | PASS | HR |
| 05 | ITCT1 | 2025-07-07 | 0 | -857 | -999.1 | 119.7 | 17.6 | PASS | HA |
| 05 | ITCT1 | 2025-08-04 | 0.8 | -855.5 | -999.5 | 120.7 | 16.6 | PASS | HR |
| 05 | ITCT1 | 2025-09-08 | 0.9 | -855.9 | -999.2 | 121.1 | 16.7 | PASS | HA |
| 05 | ITCT1 | 2025-10-02 | 0 | -857.6 | -998.3 | 119.1 | 17.6 | PASS | HR |
| 05 | ITCT1 | 2025-11-04 | -0.3 | -857.7 | -999.4 | 121.3 | 18.2 | PASS | HA |
| 05 | ITCT1 | 2025-12-02 | 0.4 | -854.9 | -999.7 | 119.2 | 16.7 | PASS | HR |
| 05 | ITCT1 | 2026-01-05 | 1.2 | -855.3 | -999.2 | 120.2 | 17.7 | PASS | HR |
| 05 | ITCT1 | 2026-02-04 | 0.1 | -855.1 | -998.7 | 120.2 | 17.5 | PASS | HR |
| 05 | ITCT1 | 2026-03-09 | -0.4 | -857 | -998.8 | 118.8 | 18.8 | PASS | HR |
| 05 | ITCT1 | 2026-04-08 | -0.8 | -856.6 | -998.8 | 120.3 | 17.9 | PASS | HA |
| 05 | ITCT1 | 2026-05-04 | -0.2 | -854.9 | -998.2 | 119.3 | 19.1 | PASS | HR |
| 06 | CRHCT\_A | 2025-06-09 | -0.7 | -856.3 | -999.6 | 120.4 | 19 | PASS | HA |

… (33 more rows in the original file)

## BREVA-2\_protocol\_extract\_Amd3.pdf

[Open the file](inputs/BREVA-2_protocol_extract_Amd3.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tamarack Pulmonary, Inc.  Confidential.  BREVA-2 Protocol TP-0217, Amendment 3, 14 Nov 2025 (extract for imaging core lab)
Page 1
BREVA-2: Bronchial Valve Treatment for Severe Emphysema
Protocol TP-0217, Amendment 3. Sections 3, 5.2, 8.4, 9.1, 9.3 and 12.6 only.
3. Design
Prospective, multicenter, open-label trial. Subjects are randomized 2:1 to bronchial valve treatment of a
single target lobe plus standard care, or standard care alone. Planned enrollment is 96 subjects at up to 10 US
sites. Day 0 is the day of the valve procedure, or the matching scheduled date for subjects in the control arm.
Valves are intended to block air entering the target lobe so that it shrinks over the following days to weeks.
The target lobe is chosen by the site investigator before randomization and recorded for every subject in both
arms.
5.2 Imaging eligibility
5.2.1 Target lobe emphysema score of at least 25.0%, defined as the percentage of target lobe voxels below
-950 HU on the baseline CT, measured by the imaging core lab.
5.2.2 Intact fissure between the target lobe and its neighbor on the site radiologist's read.
5.2.3 Day 0 may not go ahead until the site has the core lab's baseline report. Subjects found after Day 0 not
to have met an eligibility criterion are reported as protocol deviations and remain in follow-up.
8.4 CT schedule
Visit
Timing
Purpose
Baseline (BL)
Within 60 days before Day 0
Eligibility. Baseline for all CT endpoints.
Day 45 (D45)
Day 45, window 14 days either side
Valve position and lobar occlusion, read by the site and
the core lab. Volume at this visit is listed but is not an
endpoint.
Month 6 (M6)
Day 180, window 21 days either side
Primary and secondary CT endpoints.
8.4.1 All CTs are low-dose, non-contrast, at full inspiration, under the BREVA-2 Imaging Manual.
8.4.2 One repeat CT per visit is allowed at the request of the core lab radiologist. A repeat must fall inside
the visit window. A baseline CT may be repeated only before Day 0. The consent form tells subjects to
expect three study CTs and that a repeat will be asked for only if it is needed.
9.1 Primary imaging endpoint
Change in target lobe volume from baseline to M6, on full-inspiration CT. A subject with a reduction of 350
mL or more is a responder. Analysis is by intention to treat. Subjects without an evaluable pair of scans are
handled by multiple imputation.
9.3 Secondary CT endpoint
Change from baseline to M6 in the 15th percentile lung density (PD15) of the lung opposite the target lobe.
Values are reported as measured, in HU. No adjustment for lung volume is applied.

--- page 2 of 2 ---
Tamarack Pulmonary, Inc.  Confidential.  BREVA-2 Protocol TP-0217, Amendment 3, 14 Nov 2025 (extract for imaging core lab)
Page 2
12.6 Release of results during the trial
Until database lock, endpoint results that are pooled or summarized by arm, including responder counts, are
released only by the independent statistician (Halvorsen Biostatistics, St. Paul) to the Data and Safety
Monitoring Board. The sponsor, sites, steering committee and core laboratories neither receive nor circulate
them. Counts of scans received, evaluable and not evaluable may be shared for trial management.
```

## dicom\_header\_extract\_2026-05-11.csv

[Open the file](inputs/dicom_header_extract_2026-05-11.csv) · CSV table, 69 KB

| SubjectID | Visit | StudyDate | AccessionNumber | StationName | Manufacturer | ManufacturerModelName | SoftwareVersions | SeriesNumber | SeriesDescription | SeriesInstanceUID | KVP | CTDIvol | SliceThickness | SpacingBetweenSlices | ConvolutionKernel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | BL | 20250605 | 01480493 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.41056 | 120 |   | 0.6 |   | T20f |
| 01-001 | BL | 20250605 | 01480493 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.41116 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-001 | D45 | 20250728 | 01852160 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.41251 | 120 |   | 0.6 |   | T20f |
| 01-001 | D45 | 20250728 | 01852160 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.41415 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-001 | D45 | 20250728 | 01852160 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.41443 | 120 | 7.6 | 0.75 | 0.5 | B60f |
| 01-001 | M6 | 20251226 | 01582952 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.41498 | 120 |   | 0.6 |   | T20f |
| 01-001 | M6 | 20251226 | 01582952 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.41581 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-001 | M6 | 20251226 | 01582952 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.41623 | 120 | 7.6 | 3.0 | 3.0 | B30f |
| 01-002 | BL | 20250624 | 01977092 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.41721 | 120 |   | 0.6 |   | T20f |
| 01-002 | BL | 20250624 | 01977092 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.41729 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-002 | BL | 20250624 | 01977092 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.41895 | 120 | 4.2 | 3.0 | 3.0 | B30f |
| 01-002 | D45 | 20250821 | 01214088 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.41925 | 120 |   | 0.6 |   | T20f |
| 01-002 | D45 | 20250821 | 01214088 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.42007 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-002 | D45 | 20250821 | 01214088 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.42069 | 120 | 4.2 | 3.0 | 3.0 | B30f |
| 01-002 | M6 | 20260102 | 01528222 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.42256 | 120 |   | 0.6 |   | T20f |
| 01-002 | M6 | 20260102 | 01528222 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.42300 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-002 | M6 | 20260102 | 01528222 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.42317 | 120 | 4.2 | 0.75 | 0.5 | B60f |
| 01-003 | BL | 20250714 | 01409573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.42358 | 120 |   | 0.6 |   | T20f |
| 01-003 | BL | 20250714 | 01409573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.42381 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-003 | BL | 20250714 | 01409573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.42564 | 120 | 4.2 | 3.0 | 3.0 | B30f |
| 01-003 | D45 | 20250909 | 01878079 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.42672 | 120 |   | 0.6 |   | T20f |
| 01-003 | D45 | 20250909 | 01878079 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.42772 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-003 | M6 | 20260126 | 01676269 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.42919 | 120 |   | 0.6 |   | T20f |
| 01-003 | M6 | 20260126 | 01676269 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 5.0 B35f | 1.2.826.0.1.3680043.9.7781.43026 | 120 | 4.2 | 5.0 | 5.0 | B35f |
| 01-003 | M6 | 20260126 | 01676269 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | COR MPR 3.0 | 1.2.826.0.1.3680043.9.7781.43184 | 120 | 4.2 | 3.0 | 3.0 | B30f |
| 01-004 | BL | 20250808 | 01832906 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.43353 | 120 |   | 0.6 |   | T20f |
| 01-004 | BL | 20250808 | 01832906 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.43442 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-004 | BL | 20250808 | 01832906 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.43538 | 120 | 4.2 | 0.75 | 0.5 | B60f |
| 01-004 | BL | 20250808 | 01832906 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 4 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.43600 | 120 | 4.2 | 3.0 | 3.0 | B30f |
| 01-004 | D45 | 20251006 | 01279573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.43781 | 120 |   | 0.6 |   | T20f |
| 01-004 | D45 | 20251006 | 01279573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.43924 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-004 | D45 | 20251006 | 01279573 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.44026 | 120 | 4.2 | 0.75 | 0.5 | B60f |
| 01-004 | M6 | 20260219 | 01478148 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.44096 | 120 |   | 0.6 |   | T20f |
| 01-004 | M6 | 20260219 | 01478148 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.44120 | 120 | 4.2 | 0.75 | 0.5 | B35f |
| 01-004 | M6 | 20260219 | 01478148 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.44273 | 120 | 4.2 | 0.75 | 0.5 | B60f |
| 01-005 | BL | 20250902 | 01364168 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.44423 | 120 |   | 0.6 |   | T20f |
| 01-005 | BL | 20250902 | 01364168 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.44447 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-005 | BL | 20250902 | 01364168 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.44637 | 120 | 7.6 | 0.75 | 0.5 | B60f |
| 01-005 | D45 | 20251111 | 01379684 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.44818 | 120 |   | 0.6 |   | T20f |
| 01-005 | D45 | 20251111 | 01379684 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.44829 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-005 | D45 | 20251111 | 01379684 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.44942 | 120 | 7.6 | 0.75 | 0.5 | B60f |
| 01-005 | D45 | 20251111 | 01379684 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 4 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.45003 | 120 | 7.6 | 3.0 | 3.0 | B30f |
| 01-005 | M6 | 20260327 | 01910108 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.45039 | 120 |   | 0.6 |   | T20f |
| 01-005 | M6 | 20260327 | 01910108 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.45178 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-005 | M6 | 20260327 | 01910108 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.45253 | 120 | 7.6 | 3.0 | 3.0 | B30f |
| 01-006 | BL | 20250924 | 01450137 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.45432 | 120 |   | 0.6 |   | T20f |
| 01-006 | BL | 20250924 | 01450137 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.45506 | 120 | 11.3 | 0.75 | 0.5 | B35f |
| 01-006 | D45 | 20251217 | 01393581 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.45601 | 120 |   | 0.6 |   | T20f |
| 01-006 | D45 | 20251217 | 01393581 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.45719 | 120 | 11.3 | 0.75 | 0.5 | B35f |
| 01-006 | D45 | 20251217 | 01393581 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | INSP LUNG 0.75 B60f | 1.2.826.0.1.3680043.9.7781.45730 | 120 | 11.3 | 0.75 | 0.5 | B60f |
| 01-006 | D45 | 20251217 | 01393581 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 4 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.45857 | 120 | 11.3 | 3.0 | 3.0 | B30f |
| 01-006 | M6 | 20260427 | 01706381 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.45971 | 120 |   | 0.6 |   | T20f |
| 01-006 | M6 | 20260427 | 01706381 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 5.0 B35f | 1.2.826.0.1.3680043.9.7781.46120 | 120 | 11.3 | 5.0 | 5.0 | B35f |
| 01-006 | M6 | 20260427 | 01706381 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | COR MPR 3.0 | 1.2.826.0.1.3680043.9.7781.46181 | 120 | 11.3 | 3.0 | 3.0 | B30f |
| 01-007 | BL | 20251118 | 01955240 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.46281 | 120 |   | 0.6 |   | T20f |
| 01-007 | BL | 20251118 | 01955240 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.46352 | 120 | 7.6 | 0.75 | 0.5 | B35f |
| 01-007 | BL | 20251118 | 01955240 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 3 | MEDIASTINUM 3.0 B30f | 1.2.826.0.1.3680043.9.7781.46458 | 120 | 7.6 | 3.0 | 3.0 | B30f |
| 01-007 | D45 | 20260119 | 01559992 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 1 | Topogram 0.6 T20f | 1.2.826.0.1.3680043.9.7781.46579 | 120 |   | 0.6 |   | T20f |
| 01-007 | D45 | 20260119 | 01559992 | SBCT02 | Siemens | SOMATOM Definition AS+ | syngo CT VA48A | 2 | INSP 0.75 B35f | 1.2.826.0.1.3680043.9.7781.46655 | 120 | 7.6 | 0.75 | 0.5 | B35f |

… (388 more rows and more columns in the original file)

## email\_2026-02-05\_site06\_tube.eml

[Open the file](inputs/email_2026-02-05_site06_tube.eml) · email, 1 KB

```
From: Opal Fontenot <ofontenot@couleeridgehospital.org>
To: Homer Alvarez <halvarez@nokomisimagingcore.com>
Date: Thu, 05 Feb 2026 10:14:00 -0600
Subject: RE: BREVA-2 monthly phantom, site 06

Homer,

February phantom is on your server, scanned yesterday. You will see a service event in the log: the tube on CRHCT_A was replaced on Tuesday 3 February and the engineer ran the vendor calibration set the same afternoon. Our in-house water check was 0.8 HU and he signed the scanner back over to us.

Same protocol, same kernel, so nothing should change on your side. We have kept the same slot for BREVA-2 subjects. Raw data is still kept 30 days.

Opal Fontenot
CT physics lead, Coulee Ridge Hospital
```

## email\_2026-05-04\_site03\_protocol.eml

[Open the file](inputs/email_2026-05-04_site03_protocol.eml) · email, 1 KB

```
From: Jacqueline Harrison <jharrison@prairiecoteaumed.org>
To: Heather Richards <hrichards@nokomisimagingcore.com>
Cc: Raul Spencer <rspencer@nokomisimagingcore.com>
Date: Mon, 04 May 2026 15:37:00 -0500
Subject: BREVA-2 site 03: upload for 03-005 and a couple of notes

Hi Heather,

03-005 had the 6-month CT this morning and it is uploading now.

Two notes for your file. The new disk array went in at the end of February, so from 1 March we keep raw data for 28 days on PCCT3, not 14. Anything before that went on the old schedule.

Also, our evening crew has been running BREVA-2 from a copied protocol since around late January when the trial one went missing from the console. I put the original back last week. Names look the same in the list so it took us a while to spot. Let me know if you need anything from us.

Thanks,
Jacqueline Harrison
CT supervisor, Prairie Coteau Medical Center
```

## email\_2026-05-07\_site05\_subjects.eml

[Open the file](inputs/email_2026-05-07_site05_subjects.eml) · email, 1 KB

```
From: Arjun Stallworth <astallworth@irontrailmed.org>
To: Raul Spencer <rspencer@nokomisimagingcore.com>
Date: Thu, 07 May 2026 09:02:00 -0500
Subject: Site 05 subject updates

Raul,

Updates for the tracker:

- 05-004 came in yesterday (6 May) and withdrew from any further study visits or tests. He is fine with us using everything collected up to then. Form is in the binder.
- 05-007 is eligible on PFTs and walk test. Baseline CT was done on 5 May. Day 0 is booked for Thursday 21 May, as long as your baseline report is back.
- The second CT in the new wing opened in March. It is the same model as the first one and takes the overflow, so a few of ours have gone there.

Raw data here is still 10 days on both scanners.

Arjun Stallworth
Research coordinator, Iron Trail Medical Center
```

## email\_2026-05-11\_site07\_repeats.eml

[Open the file](inputs/email_2026-05-11_site07_repeats.eml) · email, 1 KB

```
From: Kelly Ramirez <kramirez@threeriversuh.org>
To: Homer Alvarez <halvarez@nokomisimagingcore.com>
Date: Mon, 11 May 2026 11:26:00 -0500
Subject: Repeat CTs 07-005 and 07-007

Homer,

Both repeats are on the schedule for Monday 18 May, 07-005 at 9:20 and 07-007 at 10:00. 07-007 is past the 45-day window, so I have put in for a deviation.

Both of them want to know why they have to come back. The techs here say the breath-holds were good and they coached the same way they did for the first scans. Can you send me a sentence or two I can read to them? 07-007 drives 70 miles each way.

Thank you,
Kelly Ramirez
Research coordinator, Three Rivers University Hospital
```

## email\_2026-05-11\_sponsor.eml

[Open the file](inputs/email_2026-05-11_sponsor.eml) · email, 1 KB

```
From: Keoni Lucas <klucas@tamarackpulmonary.com>
To: Jeanette Hudson <jhudson@nokomisimagingcore.com>
Date: Mon, 11 May 2026 16:05:00 -0500
Subject: BREVA-2: CT failure rate

Jeanette,

I went through Friday's status report. 41 failed CTs out of 156 checked is far more than we planned for, and at 6 months it is worse. We powered the primary endpoint on losing no more than 15% of 6-month pairs.

Before I take this to our board on 21 May I need three things from your radiologist, in plain terms:

1. How many 6-month pairs do we really have for the lobar volume endpoint, and how many can still be rescued?
2. What went wrong, and what changes so it stops.
3. How the responder rate at 6 months looks once any scans you clear are put back in. By arm if you can, overall if not.

If the quickest fix is to bring every failed subject back for another CT, we will pay for it. Tell me and I will get the sites moving this week. The data cut for the DSMB is 12 June.

Keoni Lucas
Director, Clinical Programs
Tamarack Pulmonary, Inc., Plymouth, MN
```

## lobar\_segmentation\_output\_2026-05-11.csv

[Open the file](inputs/lobar_segmentation_output_2026-05-11.csv) · CSV table, 28 KB

| SubjectID | Visit | SeriesInstanceUID | Vol\_RUL\_mL | Vol\_RML\_mL | Vol\_RLL\_mL | Vol\_LUL\_mL | Vol\_LLL\_mL | Vol\_Total\_mL | LAA950\_RUL\_pct | LAA950\_RML\_pct | LAA950\_RLL\_pct | LAA950\_LUL\_pct | LAA950\_LLL\_pct | PD15\_R\_HU | PD15\_L\_HU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | BL | 1.2.826.0.1.3680043.9.7781.41116 | 1351 | 456 | 1356 | 1430 | 1233 | 5826 | 34.4 | 9.6 | 8.0 | 7.5 | 13.8 | -957 | -945 |
| 01-001 | D45 | 1.2.826.0.1.3680043.9.7781.41415 | 215 | 506 | 1505 | 1441 | 1259 | 4926 | 0.0 | 9.9 | 8.6 | 7.8 | 12.8 | -932 | -945 |
| 01-001 | D45 | 1.2.826.0.1.3680043.9.7781.41443 | 215 | 504 | 1502 | 1439 | 1256 | 4916 | 0.7 | 23.3 | 21.0 | 20.1 | 26.1 | -960 | -972 |
| 01-001 | M6 | 1.2.826.0.1.3680043.9.7781.41581 | 170 | 502 | 1483 | 1418 | 1221 | 4794 | 0.0 | 9.7 | 7.1 | 6.7 | 12.8 | -931 | -943 |
| 01-002 | BL | 1.2.826.0.1.3680043.9.7781.41729 | 928 | 388 | 1159 | 1448 | 1102 | 5025 | 6.2 | 4.7 | 12.5 | 28.5 | 6.6 | -941 | -956 |
| 01-002 | D45 | 1.2.826.0.1.3680043.9.7781.42007 | 1128 | 470 | 1409 | 252 | 1572 | 4831 | 13.7 | 11.9 | 22.5 | 0.0 | 15.3 | -957 | -941 |
| 01-002 | M6 | 1.2.826.0.1.3680043.9.7781.42300 | 1143 | 479 | 1424 | 254 | 1605 | 4905 | 15.6 | 12.5 | 24.2 | 0.0 | 15.4 | -959 | -941 |
| 01-002 | M6 | 1.2.826.0.1.3680043.9.7781.42317 | 1142 | 479 | 1424 | 254 | 1604 | 4903 | 27.5 | 25.8 | 34.4 | 1.5 | 28.7 | -987 | -970 |
| 01-003 | BL | 1.2.826.0.1.3680043.9.7781.42381 | 1090 | 457 | 1515 | 1416 | 1642 | 6120 | 12.0 | 16.6 | 17.7 | 11.4 | 40.7 | -954 | -967 |
| 01-003 | D45 | 1.2.826.0.1.3680043.9.7781.42772 | 1095 | 461 | 1519 | 1602 | 1162 | 5839 | 12.2 | 16.3 | 18.4 | 12.7 | 41.2 | -955 | -964 |
| 01-003 | M6 | 1.2.826.0.1.3680043.9.7781.43026 | 1068 | 445 | 1475 | 1371 | 1311 | 5670 | 8.1 | 12.3 | 14.2 | 8.2 | 37.9 | -949 | -957 |
| 01-004 | BL | 1.2.826.0.1.3680043.9.7781.43442 | 1281 | 412 | 1328 | 1335 | 1217 | 5573 | 35.3 | 15.7 | 14.8 | 14.2 | 14.5 | -964 | -953 |
| 01-004 | BL | 1.2.826.0.1.3680043.9.7781.43538 | 1286 | 414 | 1336 | 1343 | 1224 | 5603 | 41.0 | 27.3 | 27.3 | 27.7 | 27.1 | -992 | -982 |
| 01-004 | D45 | 1.2.826.0.1.3680043.9.7781.43924 | 1330 | 422 | 1351 | 1364 | 1245 | 5712 | 37.3 | 16.0 | 15.1 | 16.1 | 16.6 | -966 | -956 |
| 01-004 | D45 | 1.2.826.0.1.3680043.9.7781.44026 | 1330 | 423 | 1352 | 1366 | 1245 | 5716 | 42.5 | 28.6 | 28.5 | 28.8 | 28.0 | -994 | -984 |
| 01-004 | M6 | 1.2.826.0.1.3680043.9.7781.44120 | 1300 | 414 | 1330 | 1331 | 1226 | 5601 | 35.0 | 15.3 | 15.2 | 15.3 | 14.6 | -964 | -954 |
| 01-004 | M6 | 1.2.826.0.1.3680043.9.7781.44273 | 1299 | 414 | 1329 | 1330 | 1225 | 5597 | 41.7 | 27.5 | 27.2 | 27.2 | 27.5 | -992 | -982 |
| 01-005 | BL | 1.2.826.0.1.3680043.9.7781.44447 | 1022 | 451 | 1316 | 1717 | 1279 | 5785 | 32.1 | 19.5 | 18.3 | 51.4 | 33.3 | -965 | -986 |
| 01-005 | BL | 1.2.826.0.1.3680043.9.7781.44637 | 1022 | 452 | 1317 | 1716 | 1280 | 5787 | 39.5 | 30.6 | 30.4 | 51.8 | 39.6 | -993 | -1014 |
| 01-005 | D45 | 1.2.826.0.1.3680043.9.7781.44829 | 990 | 443 | 1296 | 1090 | 1449 | 5268 | 30.4 | 17.2 | 16.7 | 50.7 | 30.9 | -963 | -982 |
| 01-005 | D45 | 1.2.826.0.1.3680043.9.7781.44942 | 989 | 442 | 1295 | 1089 | 1446 | 5261 | 38.5 | 29.1 | 29.2 | 50.5 | 38.7 | -991 | -1010 |
| 01-005 | M6 | 1.2.826.0.1.3680043.9.7781.45178 | 1001 | 443 | 1296 | 1080 | 1458 | 5278 | 31.1 | 17.6 | 17.3 | 50.6 | 32.0 | -964 | -982 |
| 01-006 | BL | 1.2.826.0.1.3680043.9.7781.45506 | 1725 | 599 | 1728 | 1746 | 1688 | 7486 | 42.6 | 15.7 | 26.3 | 13.5 | 24.1 | -974 | -959 |
| 01-006 | D45 | 1.2.826.0.1.3680043.9.7781.45719 | 1226 | 634 | 1824 | 1725 | 1674 | 7083 | 43.7 | 14.5 | 24.5 | 13.3 | 24.0 | -971 | -958 |
| 01-006 | D45 | 1.2.826.0.1.3680043.9.7781.45730 | 1233 | 636 | 1832 | 1733 | 1680 | 7114 | 45.1 | 27.1 | 35.3 | 26.4 | 33.7 | -999 | -986 |
| 01-006 | M6 | 1.2.826.0.1.3680043.9.7781.46120 | 1369 | 435 | 1804 | 1697 | 1639 | 6944 | 41.3 | 11.5 | 22.9 | 10.7 | 19.9 | -967 | -954 |
| 01-007 | BL | 1.2.826.0.1.3680043.9.7781.46352 | 1126 | 486 | 1539 | 1850 | 1321 | 6322 | 27.2 | 19.1 | 15.1 | 52.9 | 19.5 | -961 | -980 |
| 01-007 | D45 | 1.2.826.0.1.3680043.9.7781.46655 | 1141 | 494 | 1549 | 1853 | 1330 | 6367 | 28.9 | 20.5 | 14.8 | 52.0 | 20.6 | -961 | -981 |
| 01-008 | BL | 1.2.826.0.1.3680043.9.7781.46773 | 1438 | 583 | 1851 | 1865 | 2130 | 7867 | 21.7 | 10.4 | 20.4 | 13.2 | 42.5 | -960 | -969 |
| 01-008 | D45 | 1.2.826.0.1.3680043.9.7781.46906 | 1454 | 587 | 1864 | 2136 | 1456 | 7497 | 32.2 | 23.8 | 31.5 | 26.5 | 45.6 | -987 | -993 |
| 01-008 | D45 | 1.2.826.0.1.3680043.9.7781.46971 | 1455 | 587 | 1864 | 2136 | 1457 | 7499 | 21.7 | 10.8 | 20.6 | 13.7 | 42.0 | -960 | -965 |
| 01-009 | BL | 1.2.826.0.1.3680043.9.7781.47150 | 1410 | 494 | 1580 | 1519 | 1415 | 6418 | 54.1 | 15.4 | 24.0 | 22.0 | 17.2 | -977 | -961 |
| 01-009 | BL | 1.2.826.0.1.3680043.9.7781.47238 | 1410 | 494 | 1583 | 1518 | 1415 | 6420 | 52.0 | 27.8 | 33.4 | 33.7 | 28.9 | -1003 | -989 |
| 01-009 | D45 | 1.2.826.0.1.3680043.9.7781.47532 | 1184 | 408 | 1301 | 1245 | 1161 | 5299 | 43.2 | 6.4 | 11.2 | 11.1 | 6.8 | -962 | -942 |
| 01-010 | BL | 1.2.826.0.1.3680043.9.7781.47817 | 1079 | 464 | 1483 | 1714 | 1345 | 6085 | 21.1 | 14.7 | 11.5 | 42.6 | 21.4 | -954 | -975 |
| 02-001 | BL | 1.2.826.0.1.3680043.9.7781.48052 | 948 | 399 | 1266 | 1450 | 1091 | 5154 | 18.1 | 12.5 | 15.7 | 39.8 | 19.8 | -956 | -973 |
| 02-001 | BL | 1.2.826.0.1.3680043.9.7781.48064 | 952 | 401 | 1268 | 1455 | 1094 | 5170 | 30.2 | 24.8 | 27.8 | 45.0 | 30.2 | -983 | -1001 |
| 02-001 | D45 | 1.2.826.0.1.3680043.9.7781.48236 | 941 | 395 | 1244 | 1025 | 1212 | 4817 | 17.9 | 11.2 | 15.4 | 41.0 | 18.1 | -955 | -970 |
| 02-001 | M6 | 1.2.826.0.1.3680043.9.7781.48568 | 938 | 393 | 1249 | 1004 | 1230 | 4814 | 17.7 | 11.0 | 14.8 | 38.6 | 17.8 | -954 | -969 |
| 02-001 | M6 | 1.2.826.0.1.3680043.9.7781.48660 | 937 | 393 | 1249 | 1003 | 1229 | 4811 | 30.0 | 23.6 | 27.6 | 43.9 | 29.6 | -982 | -997 |
| 02-002 | BL | 1.2.826.0.1.3680043.9.7781.48800 | 1495 | 513 | 1535 | 1618 | 1492 | 6653 | 50.4 | 26.4 | 15.3 | 28.4 | 15.8 | -973 | -963 |
| 02-002 | D45 | 1.2.826.0.1.3680043.9.7781.49040 | 1521 | 525 | 1578 | 1666 | 1548 | 6838 | 51.6 | 28.0 | 16.9 | 30.9 | 17.8 | -974 | -966 |
| 02-002 | D45 | 1.2.826.0.1.3680043.9.7781.49167 | 1525 | 526 | 1578 | 1669 | 1552 | 6850 | 51.2 | 37.1 | 29.7 | 38.7 | 29.5 | -1003 | -994 |
| 02-002 | M6 | 1.2.826.0.1.3680043.9.7781.49566 | 1248 | 430 | 1282 | 1365 | 1259 | 5584 | 40.6 | 17.2 | 7.2 | 17.8 | 7.5 | -960 | -949 |
| 02-003 | BL | 1.2.826.0.1.3680043.9.7781.49816 | 1254 | 523 | 1531 | 1956 | 1441 | 6705 | 21.6 | 20.7 | 19.6 | 33.1 | 17.4 | -968 | -979 |
| 02-003 | BL | 1.2.826.0.1.3680043.9.7781.49952 | 1248 | 520 | 1525 | 1948 | 1433 | 6674 | 8.1 | 7.7 | 6.7 | 22.1 | 5.0 | -939 | -950 |
| 02-003 | D45 | 1.2.826.0.1.3680043.9.7781.50016 | 1275 | 534 | 1557 | 1262 | 1691 | 6319 | 8.3 | 7.7 | 7.1 | 24.0 | 5.4 | -940 | -947 |
| 02-003 | D45 | 1.2.826.0.1.3680043.9.7781.50030 | 1274 | 533 | 1554 | 1259 | 1686 | 6306 | 22.0 | 20.8 | 20.6 | 33.1 | 17.3 | -969 | -974 |
| 02-003 | M6 | 1.2.826.0.1.3680043.9.7781.50274 | 1236 | 513 | 1506 | 1217 | 1656 | 6128 | 7.3 | 7.0 | 6.0 | 21.1 | 4.4 | -937 | -943 |
| 02-003 | M6 | 1.2.826.0.1.3680043.9.7781.50304 | 1240 | 515 | 1512 | 1222 | 1663 | 6152 | 20.9 | 19.8 | 19.2 | 32.9 | 15.9 | -966 | -971 |
| 02-004 | BL | 1.2.826.0.1.3680043.9.7781.50363 | 1540 | 514 | 1615 | 1632 | 1454 | 6755 | 52.5 | 18.0 | 25.9 | 27.1 | 15.2 | -978 | -962 |
| 02-004 | D45 | 1.2.826.0.1.3680043.9.7781.50550 | 964 | 550 | 1726 | 1609 | 1440 | 6289 | 51.8 | 17.6 | 25.8 | 26.5 | 15.0 | -974 | -962 |
| 02-004 | M6 | 1.2.826.0.1.3680043.9.7781.50913 | 965 | 569 | 1791 | 1660 | 1484 | 6469 | 52.0 | 31.6 | 36.4 | 37.1 | 29.0 | -1004 | -992 |
| 02-005 | BL | 1.2.826.0.1.3680043.9.7781.51260 | 969 | 417 | 1318 | 1634 | 1224 | 5562 | 14.7 | 10.8 | 20.3 | 34.4 | 12.2 | -956 | -965 |
| 02-005 | D45 | 1.2.826.0.1.3680043.9.7781.51628 | 968 | 413 | 1320 | 362 | 1408 | 4471 | 13.6 | 9.4 | 19.3 | 0.0 | 11.9 | -955 | -926 |
| 02-005 | M6 | 1.2.826.0.1.3680043.9.7781.51786 | 962 | 413 | 1310 | 301 | 1420 | 4406 | 13.8 | 9.9 | 19.5 | 0.0 | 11.7 | -955 | -929 |
| 02-005 | M6 | 1.2.826.0.1.3680043.9.7781.51855 | 966 | 414 | 1314 | 303 | 1426 | 4423 | 27.0 | 23.1 | 30.0 | 0.7 | 24.8 | -982 | -956 |
| 02-006 | BL | 1.2.826.0.1.3680043.9.7781.52012 | 913 | 398 | 1275 | 1259 | 1422 | 5267 | 25.8 | 21.9 | 15.9 | 30.4 | 50.7 | -961 | -984 |
| 02-006 | BL | 1.2.826.0.1.3680043.9.7781.52086 | 914 | 399 | 1274 | 1258 | 1420 | 5265 | 35.4 | 32.8 | 28.2 | 37.6 | 50.1 | -989 | -1011 |

… (160 more rows and more columns in the original file)
