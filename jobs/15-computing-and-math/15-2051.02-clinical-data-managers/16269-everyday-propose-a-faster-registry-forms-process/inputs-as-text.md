# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DM-SOP-04\_v3.2\_Processing\_of\_Registry\_Forms.docx

[Open the file](inputs/DM-SOP-04_v3.2_Processing_of_Registry_Forms.docx) · Word document, 39 KB

| Approval    | Name                                     | Date             |
|-------------|------------------------------------------|------------------|
| Written by  | Hector Ward, Clinical Data Manager       | 26 February 2024 |
| Approved by | Tiffany Lockhart, Director of Operations | 1 March 2024     |

#### 1. Purpose and scope

This procedure covers every paper, faxed or uploaded form sent to the Registry by a participating hospital, from receipt to sign-off. It applies to operative forms (OPR), patient questionnaires (PRO) and follow-up / event forms (FUP).

#### 2. Definitions

- **Received.** The date on the courier slip, fax header or SendSafe upload notice.

- **Clean.** Both entries compared, all queries closed and the data manager has signed the form off in REDCap.

- **Batch.** 25 forms of the same type.

- **Class A / Class B.** Field classes in Schedule B of the Registry Data Services Agreement.

#### 3. Procedure

| Step               | What is done                                                                                                                                                                                        | Who                   | When                        |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|-----------------------------|
| 3.1 Intake         | Print all faxes and SendSafe uploads. Stamp every form with the date received. Assign a form number and enter the form in the forms log.                                                            | Data entry associates | Tuesday and Thursday        |
| 3.2 Batching       | Sort by form type into batches of 25 with a cover sheet. A batch goes to the entry shelf when it is full.                                                                                           | Data entry associates | Tuesday and Thursday        |
| 3.3 First entry    | Enter all fields in REDCap as Data Entry Person 1. Take batches in order.                                                                                                                           | Data entry associates | Daily                       |
| 3.4 Second entry   | A different person enters all fields again as Data Entry Person 2, without sight of the first entry, no earlier than the next working day.                                                          | Data entry associates | Daily                       |
| 3.5 Comparison     | Run the REDCap comparison for all forms entered twice that week. Settle each mismatch against the paper form and merge the record. Record mismatches by field.                                      | Data coordinator      | Run Friday, finished Monday |
| 3.6 Review         | Review every merged form for blanks, dates out of sequence, side or joint conflicts, and unreadable entries. Sign off forms with no problems. Mark the others for query. Any blank item is queried. | Data manager          | Tuesday and Wednesday       |
| 3.7 Query          | Write a query on form DM-F-11 (PDF) for each marked form and email it to the hospital coordinator. One query per form.                                                                              | Data coordinator      | Thursday                    |
| 3.8 Answer         | When the hospital returns DM-F-11 by email or fax, correct REDCap with the reason for change and file the query with the form.                                                                      | Data coordinator      | On receipt                  |
| 3.9 Final sign-off | Review the answered query and sign the form off.                                                                                                                                                    | Data manager          | Tuesday and Wednesday       |
| 3.10 Filing        | Scan the signed-off form to the archive drive and file the paper by hospital.                                                                                                                       | Data entry associates | Daily                       |

#### 4. Reminders to hospitals

The data coordinator emails a reminder for any query open longer than 15 working days, and again at 25. Queries open at 40 working days are raised with the Director of Operations.

#### 5. Records

Paper forms, queries and the REDCap audit trail are kept for seven years after the form is signed off. Changes to a signed-off form need a reason for change.

#### 6. Version history

| Version | Date            | Change                                                                                          |
|---------|-----------------|-------------------------------------------------------------------------------------------------|
| 3.0     | 11 January 2021 | Moved from Access to REDCap. Double entry of all fields carried over from the Access procedure. |
| 3.1     | 8 August 2022   | SendSafe uploads added. Uploads printed and handled as paper.                                   |
| 3.2     | 4 March 2024    | Query form DM-F-11 revised. Review days set to Tuesday and Wednesday.                           |

## Double\_entry\_mismatches\_Q1-2026.xlsx

[Open the file](inputs/Double_entry_mismatches_Q1-2026.xlsx) · Excel workbook, 9 KB

**Sheet: Q1 by field**

| Double entry mismatches by field, forms received Q1 2026 (compared through 30-Apr-26) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by J. Holmes at comparison. Each mismatch is settled against the form. "Wording only" = free text typed differently, same meaning, entry 1 kept. |   |   |   |   |   |   |   |   |
| form\_type | field | class (Sched. B) | forms compared | mismatches | entry 1 wrong | entry 2 wrong | both wrong | wording only |
| OPR | registry\_id | A | 852 | 4 | 2 | 2 | 0 | 0 |
| OPR | surgery\_date | A | 852 | 9 | 5 | 4 | 0 | 0 |
| OPR | joint | A | 852 | 9 | 4 | 5 | 0 | 0 |
| OPR | side | A | 852 | 4 | 2 | 2 | 0 | 0 |
| OPR | procedure\_type | A | 852 | 6 | 2 | 4 | 0 | 0 |
| OPR | comp1\_ref | A | 852 | 51 | 18 | 30 | 0 | 3 |
| OPR | comp1\_lot | A | 852 | 56 | 24 | 28 | 0 | 4 |
| OPR | comp2\_ref | A | 852 | 61 | 31 | 27 | 0 | 3 |
| OPR | comp2\_lot | A | 852 | 67 | 35 | 24 | 1 | 7 |
| OPR | comp3\_ref | A | 852 | 46 | 20 | 23 | 0 | 3 |
| OPR | comp3\_lot | A | 852 | 63 | 35 | 20 | 2 | 6 |
| OPR | comp4\_ref | A | 852 | 34 | 15 | 16 | 0 | 3 |
| OPR | comp4\_lot | A | 852 | 34 | 13 | 18 | 0 | 3 |
| OPR | birth\_year | B | 852 | 4 | 4 | 0 | 0 | 0 |
| OPR | sex | B | 852 | 2 | 1 | 1 | 0 | 0 |
| OPR | height\_in | B | 852 | 7 | 5 | 2 | 0 | 0 |
| OPR | weight\_lb | B | 852 | 14 | 10 | 4 | 0 | 0 |
| OPR | smoker | B | 852 | 2 | 2 | 0 | 0 | 0 |
| OPR | diabetes | B | 852 | 2 | 1 | 1 | 0 | 0 |
| OPR | asa\_class | B | 852 | 5 | 5 | 0 | 0 | 0 |
| OPR | primary\_dx | B | 852 | 5 | 4 | 1 | 0 | 0 |
| OPR | prior\_surgery | B | 852 | 4 | 2 | 2 | 0 | 0 |
| OPR | surgeon\_code | B | 852 | 9 | 3 | 6 | 0 | 0 |
| OPR | hospital\_mrn\_last4 | B | 852 | 8 | 3 | 5 | 0 | 0 |
| OPR | anesthesia | B | 852 | 3 | 3 | 0 | 0 | 0 |
| OPR | approach | B | 852 | 9 | 3 | 6 | 0 | 0 |
| OPR | robotic | B | 852 | 1 | 0 | 1 | 0 | 0 |
| OPR | nav\_used | B | 852 | 4 | 0 | 4 | 0 | 0 |
| OPR | tourniquet\_min | B | 852 | 10 | 5 | 5 | 0 | 0 |
| OPR | start\_time | B | 852 | 11 | 5 | 6 | 0 | 0 |
| OPR | end\_time | B | 852 | 13 | 7 | 6 | 0 | 0 |
| OPR | ebl\_ml | B | 852 | 11 | 2 | 9 | 0 | 0 |
| OPR | txa\_given | B | 852 | 2 | 2 | 0 | 0 | 0 |
| OPR | antibiotic | B | 852 | 5 | 4 | 1 | 0 | 0 |
| OPR | antibiotic\_time | B | 852 | 5 | 2 | 3 | 0 | 0 |
| OPR | cement\_used | B | 852 | 7 | 3 | 4 | 0 | 0 |
| OPR | cement\_brand | B | 852 | 7 | 2 | 5 | 0 | 0 |
| OPR | bone\_graft | B | 852 | 4 | 1 | 3 | 0 | 0 |
| OPR | drain | B | 852 | 0 | 0 | 0 | 0 | 0 |
| OPR | fixation\_fem | B | 852 | 6 | 2 | 4 | 0 | 0 |
| OPR | fixation\_tib\_acet | B | 852 | 2 | 0 | 2 | 0 | 0 |
| OPR | patella\_resurf | B | 852 | 0 | 0 | 0 | 0 | 0 |
| OPR | dvt\_prophylaxis | B | 852 | 5 | 4 | 1 | 0 | 0 |
| OPR | discharge\_dest | B | 852 | 3 | 1 | 2 | 0 | 0 |
| OPR | intraop\_event\_text | B | 852 | 69 | 2 | 1 | 0 | 66 |
| OPR | implant\_comment | B | 852 | 125 | 6 | 6 | 0 | 113 |
| PRO | registry\_id | A | 2080 | 12 | 9 | 3 | 0 | 0 |
| PRO | completed\_date | A | 2080 | 23 | 14 | 9 | 0 | 0 |
| PRO | side | A | 2080 | 8 | 5 | 3 | 0 | 0 |
| PRO | timepoint | A | 2080 | 10 | 3 | 7 | 0 | 0 |
| PRO | jr\_1 | B | 2080 | 10 | 3 | 7 | 0 | 0 |
| PRO | jr\_2 | B | 2080 | 5 | 1 | 4 | 0 | 0 |
| PRO | jr\_3 | B | 2080 | 3 | 1 | 2 | 0 | 0 |
| PRO | jr\_4 | B | 2080 | 4 | 4 | 0 | 0 | 0 |
| PRO | jr\_5 | B | 2080 | 8 | 4 | 4 | 0 | 0 |
| PRO | jr\_6 | B | 2080 | 5 | 4 | 1 | 0 | 0 |
| PRO | jr\_7 | B | 2080 | 4 | 1 | 3 | 0 | 0 |

… (39 more rows in the original file)

## Forms\_log\_Q1-2026.xlsx

[Open the file](inputs/Forms_log_Q1-2026.xlsx) · Excel workbook, 313 KB

**Sheet: Log**

| form\_no | site | form\_type | channel | received | logged | batch\_no | entry1\_date | entry1\_by | entry2\_date | entry2\_by | compared\_date | n\_mismatch | review\_date | query\_no | query\_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-00001 | S07 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | OTP | 2026-01-15 | EMH | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00002 | S11 | OPR | FAX | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | OTP | 2026-01-15 | EMH | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00003 | S11 | OPR | FAX | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00004 | S10 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00005 | S11 | OPR | FAX | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00006 | S12 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00007 | S02 | OPR | FAX | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 3 | 2026-01-21 |   |   |
| 26-00008 | S07 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00009 | S07 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 2 | 2026-01-21 |   |   |
| 26-00010 | S01 | OPR | UPL | 2026-01-02 | 2026-01-06 | 3176 | 2026-01-13 | EMH | 2026-01-15 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00011 | S13 | OPR | COUR | 2026-01-02 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00012 | S08 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00013 | S11 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00014 | S11 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00015 | S13 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00016 | S02 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1413 | MIS |
| 26-00017 | S12 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00018 | S12 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1414 | MIS |
| 26-00019 | S02 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00020 | S06 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 1 | 2026-01-21 |   |   |
| 26-00021 | S05 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 1 | 2026-01-21 | Q1415 | MIS |
| 26-00022 | S03 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1416 | MIS |
| 26-00023 | S13 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1417 | MIS |
| 26-00024 | S05 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1418 | MIS |
| 26-00025 | S13 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00026 | S11 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 1 | 2026-01-21 | Q1419 | DTE |
| 26-00027 | S10 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00028 | S08 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00029 | S14 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00030 | S08 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00031 | S11 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1420 | MIS |
| 26-00032 | S02 | PRO | FAX | 2026-01-02 | 2026-01-06 | 3179 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00033 | S03 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00034 | S10 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 | Q1421 | MIS |
| 26-00035 | S07 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00036 | S01 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00037 | S12 | PRO | UPL | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | OTP | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00038 | S03 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | NAB | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00039 | S09 | PRO | COUR | 2026-01-02 | 2026-01-06 | 3180 | 2026-01-14 | EMH | 2026-01-16 | NAB | 2026-01-20 | 0 | 2026-01-21 |   |   |
| 26-00040 | S01 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00041 | S04 | FUP | FAX | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 1 | 2026-01-27 |   |   |
| 26-00042 | S06 | FUP | COUR | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00043 | S12 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00044 | S10 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 2 | 2026-01-27 | Q1432 | ILL |
| 26-00045 | S01 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00046 | S07 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00047 | S01 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00048 | S10 | FUP | UPL | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00049 | S08 | FUP | COUR | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 1 | 2026-01-27 |   |   |
| 26-00050 | S04 | FUP | FAX | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 0 | 2026-01-27 |   |   |
| 26-00051 | S03 | FUP | COUR | 2026-01-02 | 2026-01-06 | 3183 | 2026-01-16 | OTP | 2026-01-20 | NAB | 2026-01-23 | 1 | 2026-01-27 |   |   |
| 26-00052 | S04 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 2 | 2026-01-27 | Q1433 | SIG |
| 26-00053 | S11 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 2 | 2026-01-27 | Q1434 | ILL |
| 26-00054 | S13 | OPR | COUR | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 3 | 2026-01-27 |   |   |
| 26-00055 | S04 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 2 | 2026-01-27 |   |   |
| 26-00056 | S02 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 1 | 2026-01-27 | Q1435 | ILL |
| 26-00057 | S06 | OPR | COUR | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 2 | 2026-01-27 |   |   |
| 26-00058 | S05 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-20 | NAB | 2026-01-23 | 4 | 2026-01-27 |   |   |
| 26-00059 | S03 | OPR | FAX | 2026-01-05 | 2026-01-06 | 3185 | 2026-01-16 | EMH | 2026-01-21 | OTP | 2026-01-23 | 2 | 2026-01-27 | Q1436 | ILL |

… (3,674 more rows and more columns in the original file)

**Sheet: Codes**

| Item | Meaning |
|---|---|
| Extract | All forms received 2-Jan-26 to 31-Mar-26, status as of 30-Apr-26 close of business. Pulled by J. Holmes 1-May-26. |
| form\_type | OPR = operative form (46 fields)   PRO = patient questionnaire (28 fields)   FUP = follow-up / event form (22 fields) |
| channel | FAX   COUR = courier or mail, original paper   UPL = PDF through the SendSafe portal |
| entry1\_by / entry2\_by | OTP Otis Perry   EMH Emma Harris   NAB Nathan Bailey |
| compared\_date | Date the two entries were compared and any mismatch settled against the form (JH) |
| n\_mismatch | Fields where entry 1 and entry 2 differed |
| review\_date | Date of data manager review (HW) |
| query\_reason | MIS questionnaire answer left blank (not ID, date or side)   ILL entry or implant sticker not legible   DTE date missing or conflicts   RID registry ID missing or wrong   SID side/joint conflicts with other form   CMP component or complication detail incomplete   SIG not signed |
| query\_outcome | COR corrected by site   CNF confirmed as written   NOB not obtainable, closed as missing |
| status | CLEAN signed off   QUERY OPEN with site   VOID duplicate, not entered |
| Working days | Monday to Friday, except 1-Jan-26, 19-Jan-26, 16-Feb-26. Office open Good Friday. |
| S07 tablets | Questionnaires patients filled in on screen at S07 in the Feb-Mar pilot are not in this log. |

## Jack\_Graham\_REDCap\_options\_7-May-2026.eml

[Open the file](inputs/Jack_Graham_REDCap_options_7-May-2026.eml) · email, 3 KB

```
From: Jack Graham <jgraham@knickarthroplasty.org>
To: Hector Ward <hward@knickarthroplasty.org>
Cc: Tiffany Lockhart <tlockhart@knickarthroplasty.org>
Date: Thu, 07 May 2026 16:42:00 -0400
Subject: What REDCap can do for forms processing, and my hours

Hector,

Here is what I can build and how long each takes me, including testing with you. I have 8 hours a week for this from June 1, and I'm away the week of July 6.

1. Second entry of selected fields only: 24 hours
REDCap's double entry setting is all or nothing for a project. I'd turn it off and add a short "verify" form per form type, where a second person keys just the chosen fields without seeing the first entry. A data quality rule lists any differences. Every pair has to be merged before I turn double entry off, or we're left with "--1" and "--2" records, so plan a day with no new first entry. The extra fields you pick don't change my hours.

2. Queries inside REDCap: 8 hours
Turns on the Data Resolution Workflow. The site gets an email with a link, answers in REDCap, and you and Juan see it the same minute. It's part of what we already have. Only works for coordinators who have a login. Adam's site list shows who does.

3. SendSafe straight into REDCap: 12 hours
Each upload creates its own log entry with the received date and attaches the PDF. Nobody prints, stamps or logs it, and entry staff key from the PDF. They all have two screens already. The PDF also goes to the archive drive, so no scanning or filing later. Doesn't help with faxes or courier forms. New SendSafe logins are free and take me a few minutes each.

4. Questionnaires on a tablet in the clinic: 40 hours
This is the S07 pilot made permanent for other sites. From Feb 9 to Mar 27, 212 patients were offered the tablet and 131 finished on it. The other 81 wanted paper. No blanks on the 131, because each question needs an answer or "prefer not to say". The answers go straight into REDCap, nothing to key or log. We have permission on file for screen versions of all the questionnaires. One tablet per site. S07 still has the borrowed one, which has to go back.

5. Scanning implant sticker barcodes: 20 hours
Scan the sticker and REF and LOT fill in by themselves. I tried 60 stickers of each kind:
    original paper     58 read
    SendSafe PDF       54 read (scanned off the screen)
    fax                 4 read
Emma timed it at just under 1 minute for a form with four stickers. Typing REF and LOT takes her a bit over 3 minutes of the 9.

Changing which days things happen (logging, comparison, review, queries) needs nothing from me. The comparison takes about a minute to run and can be run any day.

The quotes are in the PDF. ScribeLane sent me a demo, and it's decent on tick boxes but weak on our lot numbers.

Jack

Jack Graham
REDCap Administrator
Knickerbocker Arthroplasty Registry, Inc.
224 West 36th Street, New York, NY
```

## Quotes\_Apr-May\_2026.pdf

[Open the file](inputs/Quotes_Apr-May_2026.pdf) · PDF, 5 KB

```
--- page 1 of 3 ---
ScribeLane Capture
ScribeLane Software, Inc. 410 Summer Street, Stamford, CT
Quote SL-26-0883 29 April 2026 Valid to 30 June 2026
For: Jack Graham, Knickerbocker Arthroplasty Registry, Inc., 224 West 36th Street, New York, NY
Item
Price
ScribeLane Capture server licence, up to 20,000 pages a year
$9,600.00 per year
Template set-up, 3 forms, with REDCap export
$11,400.00 one time
Training and go-live support, 2 days
$5,400.00 one time
First-year total
$26,400.00
Typical read accuracy on clean 300 dpi scans: tick boxes 99.5 percent, hand-printed numbers 96 percent,
hand-printed letters and mixed codes 91 percent. Faxed pages read lower. Values under the confidence
limit go to an operator for checking. Set-up takes 10 to 12 weeks from order.

--- page 2 of 3 ---
PASSAIC DATA KEYING LLC
88 Market Street, Passaic, NJ
Proposal 2026-117 4 May 2026 Prices held 60 days
Prepared for Knickerbocker Arthroplasty Registry, Inc. Attention: T. Lockhart
Service
Price
Second key entry of all fields from scanned image, any of the 3 form types
$1.20 per form
Secure transfer set-up and test file
$2,200.00 one time
Minimum monthly charge
$1,250.00
Keyed file returned within 3 working days of image receipt. Customer supplies the scans, loads the keyed
file to its own system and settles mismatches. Business associate agreement required before first transfer.
Twelve-month term.

--- page 3 of 3 ---
Varick Business Systems
161 Varick Street, New York, NY
Quotation 55207 6 May 2026 Good for 45 days
Ship to: Knickerbocker Arthroplasty Registry, Inc., 224 West 36th Street, New York, NY Attention: Jack
Graham
Line
Item
Qty
Each
Total
1
10.9-inch tablet, 128 GB
10
$349.00
$3,490.00
2
Locking counter stand and wipe-down case
10
$68.00
$680.00
3
Device management licence, 12 months
10
$60.00
$600.00
4
2D barcode scanner, USB, reads DataMatrix and
GS1-128
3
$214.00
$642.00
5
Delivery
1
$85.00
$85.00
Total (tax-exempt certificate on file)
$5,497.00
Line 3 renews each year at the same price. Lines may be ordered separately and quantities changed at
the same unit price. Delivery is 10 working days from order.
```

## RDSA-2024-02\_Schedule\_B.pdf

[Open the file](inputs/RDSA-2024-02_Schedule_B.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Registry Data Services Agreement RDSA-2024-02, Schedule B
Page B-1
REGISTRY DATA SERVICES AGREEMENT RDSA-2024-02
between Knickerbocker Arthroplasty Registry, Inc. ("Registry") and Corvane Orthopedics, Inc. and Halden
Joint Systems, LLC ("Participating Manufacturers")
SCHEDULE B: DATA QUALITY AND TURNAROUND
Effective 1 July 2024 through 30 June 2027
B.1 Field classes
Class A fields identify the patient, the procedure and the device, or record a reportable event. All other fields
are Class B.
Form
Class A fields
OPR Operative form
Registry ID; surgery date; joint; side; procedure type; reference (REF) and lot
(LOT) number of each implanted component, up to four
PRO Patient questionnaire
Registry ID; date completed; side; time point
FUP Follow-up / event form
Registry ID; visit date; side; revision (yes/no); revision date; complication
(yes/no); death (yes/no)
B.2 Accuracy
The error rate is the number of fields in the Registry database that differ from the source form, divided by the
number of fields checked. It is calculated each quarter for each form type and field class. Free text that differs in
wording but not in meaning is not an error.
Field class
Highest acceptable error rate
Class A
10 errors per 10,000 fields
Class B
50 errors per 10,000 fields
B.3 Method of capture
(a) The Registry chooses its method of data capture, provided the rates in B.2 are met.
(b) Every Class A field taken from a paper, faxed or scanned form is independently verified. Entry by a second
person without sight of the first, or a successful read of the manufacturer's barcode, is independent verification.
(c) An answer entered on screen by the patient is itself the source and needs no verification.
(d) The Registry confirms the rates in B.2 each quarter by checking a random sample of at least 100 signed-off
forms, spread over the three form types, against source.
B.4 Missing data
A Class B item left blank on the source form is recorded as missing. It is not an error under B.2, and the
Registry decides whether to ask the hospital about it. A blank Class A item is always queried.
B.5 Turnaround
At least 85 percent of forms received in a quarter are signed off as clean within 15 working days of receipt. The
day of receipt is day 0. From the fourth quarter of 2026 the Registry reports this figure to the Participating
Manufacturers within 30 days of quarter end. If it is missed in two consecutive quarters, 5 percent of the
quarterly fee for the second quarter is withheld.

--- page 2 of 2 ---
Registry Data Services Agreement RDSA-2024-02, Schedule B
Page B-2
B.6 Changes
The Registry gives the Participating Manufacturers 30 calendar days' written notice before it changes how Class
A fields are entered or verified. Consent is not required. Scheduling, staffing and query handling may be
changed without notice.
B.7 Records
Source forms, or complete scanned images of them, and the full audit trail are kept for seven years. The audit
trail shows who entered, verified or changed each value, when, and why. A scanned image may replace the
paper once it has been checked for legibility.
```

## Site\_list\_May-2026.xlsx

[Open the file](inputs/Site_list_May-2026.xlsx) · Excel workbook, 7 KB

**Sheet: Sites**

| site | hospital | borough / county | sends forms mainly by | coordinator has a REDCap login | would host a tablet for questionnaires | patients with email on file | comment (from spring calls) |
|---|---|---|---|---|---|---|---|
| S01 | Kingsbridge Orthopaedic Hospital | Bronx | Upload | Yes | Yes | 0.81 | Asked twice for queries in REDCap instead of email |
| S02 | St. Brendan Medical Center | Queens | Fax | Yes | Yes | 0.58 | Will switch to SendSafe as soon as we send logins |
| S03 | Gravesend Surgical Institute | Brooklyn | Courier | Yes | Yes | 0.66 | Courier twice a week. Has a scanner, happy to upload |
| S04 | Inwood General Hospital | Manhattan | Fax | No | No | 0.44 | Will switch, wants to start after 1 July |
| S05 | East Harlem Joint Center | Manhattan | Upload | Yes | Yes | 0.79 | Asked in March for queries in REDCap instead of email |
| S06 | Bay Ridge Community Hospital | Brooklyn | Courier | Yes | No | 0.61 | Courier weekly. Keeps no copy, prefers to send originals |
| S07 | Van Cortlandt Hospital for Joint Surgery | Bronx | Upload | Yes | Yes | 0.83 | Ran the questionnaire pilot Feb-Mar, wants to keep the tablet |
| S08 | Ozone Park Medical Center | Queens | Fax | Yes | Yes | 0.52 | Already has SendSafe, staff still fax out of habit |
| S09 | Tottenville Hospital | Staten Island | Courier | No | No | 0.49 | Courier weekly. One research nurse, part time |
| S10 | Murray Hill Surgical Pavilion | Manhattan | Upload | Yes | Yes | 0.85 |   |
| S11 | Canarsie General Hospital | Brooklyn | Fax | No | No | 0.41 | Hospital IT has to approve SendSafe, no date yet |
| S12 | Larchmont Shore Hospital | Westchester | Upload | Yes | Yes | 0.88 | Asked for queries in REDCap |
| S13 | Woodhaven Orthopaedic Center | Queens | Courier | Yes | Yes | 0.63 | Courier twice a week. Could upload |
| S14 | Stapleton Harbor Hospital | Staten Island | Fax | Yes | No | 0.55 | Will switch to SendSafe |

**Sheet: Joining 1 Sept**

| site | hospital | borough / county | OPR forms per quarter | PRO forms per quarter | FUP forms per quarter | will send by | comment |
|---|---|---|---|---|---|---|---|
| S15 | Riverdale Surgical Hospital | Bronx | 90 | 205 | 75 | Upload | Contract signed 24-Apr-26. Will host a tablet |
| S16 | Sunnyside Medical Center | Queens | 75 | 170 | 65 | Upload | Contract signed 30-Apr-26. Will host a tablet |

## Time\_study\_Mar-2026.xlsx

[Open the file](inputs/Time_study_Mar-2026.xlsx) · Excel workbook, 10 KB

**Sheet: Timings**

| date | staff | step | form\_type | forms | minutes | comment |
|---|---|---|---|---|---|---|
| 2026-03-09 | Otis Perry | First entry | OPR | 9 | 79 |   |
| 2026-03-09 | Otis Perry | First entry | PRO | 25 | 106 |   |
| 2026-03-09 | Emma Harris | First entry | PRO | 25 | 119 |   |
| 2026-03-09 | Nathan Bailey | First entry | FUP | 23 | 92 |   |
| 2026-03-09 | Nathan Bailey | Second entry | OPR | 9 | 75 |   |
| 2026-03-10 | Otis Perry | First entry | FUP | 23 | 106 |   |
| 2026-03-10 | Otis Perry | Second entry | PRO | 16 | 61 |   |
| 2026-03-10 | Emma Harris | Second entry | OPR | 8 | 64 |   |
| 2026-03-10 | Otis Perry | Print, stamp and log | All | 94 | 198 | Uploads and faxes printed first |
| 2026-03-11 | Otis Perry | First entry | OPR | 13 | 110 |   |
| 2026-03-11 | Otis Perry | First entry | PRO | 11 | 47 |   |
| 2026-03-11 | Otis Perry | Second entry | PRO | 25 | 110 |   |
| 2026-03-11 | Emma Harris | First entry | PRO | 25 | 118 |   |
| 2026-03-11 | Emma Harris | Second entry | PRO | 19 | 91 |   |
| 2026-03-11 | Emma Harris | Second entry | FUP | 6 | 25 |   |
| 2026-03-11 | Otis Perry | Scan and file | All | 80 | 102 |   |
| 2026-03-12 | Otis Perry | Second entry | FUP | 17 | 67 |   |
| 2026-03-12 | Emma Harris | First entry | FUP | 23 | 112 |   |
| 2026-03-12 | Nathan Bailey | Second entry | OPR | 12 | 100 |   |
| 2026-03-12 | Nathan Bailey | Second entry | PRO | 10 | 39 |   |
| 2026-03-12 | Emma Harris | Print, stamp and log | All | 56 | 109 | Uploads and faxes printed first |
| 2026-03-12 | Emma Harris | Scan and file | All | 80 | 96 |   |
| 2026-03-13 | Otis Perry | First entry | OPR | 23 | 194 |   |
| 2026-03-13 | Otis Perry | Second entry | PRO | 25 | 115 |   |
| 2026-03-13 | Emma Harris | Second entry | PRO | 25 | 115 |   |
| 2026-03-13 | Nathan Bailey | Second entry | PRO | 7 | 31 |   |
| 2026-03-13 | Nathan Bailey | Second entry | FUP | 23 | 90 |   |
| 2026-03-16 | Otis Perry | First entry | PRO | 25 | 122 |   |
| 2026-03-16 | Emma Harris | First entry | PRO | 25 | 120 |   |
| 2026-03-16 | Emma Harris | Second entry | OPR | 16 | 140 |   |
| 2026-03-16 | Nathan Bailey | First entry | FUP | 10 | 44 |   |
| 2026-03-17 | Otis Perry | Second entry | PRO | 16 | 72 |   |
| 2026-03-17 | Emma Harris | First entry | OPR | 12 | 110 |   |
| 2026-03-17 | Emma Harris | Second entry | PRO | 15 | 64 |   |
| 2026-03-17 | Nathan Bailey | Second entry | PRO | 25 | 112 |   |
| 2026-03-17 | Otis Perry | Print, stamp and log | All | 93 | 184 | Uploads and faxes printed first |
| 2026-03-18 | Otis Perry | First entry | OPR | 8 | 81 |   |
| 2026-03-18 | Otis Perry | Second entry | PRO | 24 | 115 |   |
| 2026-03-18 | Emma Harris | First entry | PRO | 25 | 122 |   |
| 2026-03-18 | Emma Harris | Second entry | FUP | 23 | 98 |   |
| 2026-03-18 | Otis Perry | Scan and file | All | 80 | 102 |   |
| 2026-03-19 | Otis Perry | Second entry | PRO | 13 | 56 |   |
| 2026-03-19 | Emma Harris | First entry | OPR | 12 | 116 |   |
| 2026-03-19 | Emma Harris | Second entry | OPR | 8 | 73 |   |
| 2026-03-19 | Emma Harris | Print, stamp and log | All | 63 | 135 | Uploads and faxes printed first |
| 2026-03-19 | Emma Harris | Scan and file | All | 80 | 88 |   |
| 2026-03-20 | Otis Perry | First entry | OPR | 25 | 244 |   |
| 2026-03-20 | Otis Perry | Second entry | OPR | 12 | 109 |   |
| 2026-03-20 | Emma Harris | First entry | PRO | 25 | 112 |   |
| 2026-03-20 | Emma Harris | Second entry | FUP | 22 | 83 |   |
| 2026-03-20 | Nathan Bailey | First entry | PRO | 25 | 107 |   |
| 2026-03-09 | Juan Holmes | Compare and settle mismatches | OPR | 21 | 62 |   |
| 2026-03-09 | Juan Holmes | Compare and settle mismatches | PRO | 60 | 109 |   |
| 2026-03-09 | Juan Holmes | Compare and settle mismatches | FUP | 25 | 64 |   |
| 2026-03-09 | Juan Holmes | Enter query answer and close | All | 7 | 41 |   |
| 2026-03-10 | Hector Ward | Data manager review and sign-off | OPR | 29 | 69 |   |
| 2026-03-10 | Hector Ward | Data manager review and sign-off | PRO | 60 | 96 |   |
| 2026-03-10 | Hector Ward | Data manager review and sign-off | FUP | 50 | 111 |   |
| 2026-03-10 | Juan Holmes | Enter query answer and close | All | 12 | 71 |   |

… (40 more rows in the original file)

**Sheet: Staff**

| name | role | FTE | time on forms processing | productive hrs per day (1.0 FTE) | days out in Q1 | loaded rate \$/hr |
|---|---|---|---|---|---|---|
| Otis Perry | Data entry associate | 1 | 100% | 6 | 5 | 34 |
| Emma Harris | Data entry associate | 1 | 100% | 6 | 3 | 34 |
| Nathan Bailey | Data entry associate (afternoons) | 0.5 | 100% | 6 | 2 | 31 |
| Juan Holmes | Data coordinator | 1 | 80% | 6 | 4 | 46 |
| Hector Ward | Clinical data manager | 1 | 35% | 6 | 3 | 71 |
| Jack Graham | REDCap administrator | 1 | 8 hrs/week from 1-Jun-26 | 6 | n/a | 68 |
| Q1 2026 had 61 working days (2-Jan to 31-Mar). |   |   |   |   |   |   |
| Open request: one more data entry associate, 1.0 FTE, \$61,400 a year loaded. Recruiting and training about 10 weeks before full speed. |   |   |   |   |   |   |
