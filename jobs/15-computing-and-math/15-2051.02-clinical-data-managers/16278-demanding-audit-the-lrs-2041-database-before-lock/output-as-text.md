# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRS-2041\_Prelock\_QC\_Audit\_Report.docx

[Open the file](output/LRS-2041_Prelock_QC_Audit_Report.docx) · Word document, 41 KB

**To:** Victoria King, Associate Director, Clinical Data Management **Date:** 12 August 2026 **Data cut:** 7 August 2026  
**Standard:** SOP-CDM-014 v6.0, QC Plan v2 **Prepared by:** \[QC auditor, name and signature to be added\]

#### Can we lock on 21 August?

**No.** None of the four conditions for lock is met. The most serious effect is on safety: the 7 August export shows 5 subjects with a device-related serious adverse event (SAE), while the investigators’ own answers give 10. One hospital admission was never entered or reported at all. Treatment codes must stay closed until the data are corrected and the database is locked.

| **Condition (SOP section 7)**    | **Result** | **Why**                                                                                                       |
|----------------------------------|------------|---------------------------------------------------------------------------------------------------------------|
| Both error rates within limits   | Not met    | Critical: 9 errors in 164 fields, **5.49%** (limit 0.10%). Non-critical: 5 in 1,107, **0.45%** (limit 0.50%). |
| SAE reconciliation complete      | Not met    | Four events differ or are missing, and six causality labels are wrong.                                        |
| Every casebook validly signed    | Not met    | At least 19 of 214 have no valid signature. EDC reports only 3 unsigned.                                      |
| Open findings closed or accepted | Not met    | 67 wrong relationship labels, three accounts still open, and one item reported to you separately.             |

#### What the findings do to the endpoints

[TABLE]

I had no access to treatment assignment, so the effect on the difference between groups is unknown. The separately reported item is not in these figures.

#### What I found, and how far it goes

**1. Relationship to device is exported one step too weak: 67 AE lines, 56 subjects, all 12 sites.** Build 3.0 (16 March) added “Unlikely related” to the list and renumbered the answers. The export now reads old codes with the new list, so “Possibly related” prints as “Unlikely related”. Six SAEs are affected. Five of them drop out of the primary safety count: 01-003, 02-005, 04-003, 06-004 and 09-003. In 48 lines EDC itself is right and repairing the export is enough. The other 19 were saved again under build 3.0 and are now wrong in EDC too, including the SAEs at 02-005 and 09-003. Sites must re-select those from source. Anything produced from this export since 16 March has the same fault.

**2. An unreported hospital admission: 08-007.** A progress note of 4 February 2026 records two nights in hospital in late January with worse breathing. It meets the SAE definition, but it is not on the site’s AE log, in EDC or in the safety database. No causality is on file. A search of the database cannot find others like it, because neither the event nor the medicine was entered.

**3. SAE reconciliation.** EDC and Safety each hold 24 serious events, but not the same 24. 10-009 (syncope, 13 April) is serious in EDC and unknown to Safety. 06-012 (pneumonia) is a hospitalization in Safety and not serious in EDC. 05-012 starts on 4 March in EDC and 3 April in Safety; April looks right. None of these three is rated related, so the endpoint does not change.

**4. PaCO2.** Four of 31 sampled gases do not match the analyzer printout. At site 03, the correction under NTF-03-02 was closed as complete, but 2 of 28 gases were missed: Week 12 for 03-009 (changes responder status) and 03-006 (not expected to). At 05-015 two digits were swapped at baseline, with no change of status. At 07-004 and 07-013 the cause is not yet established.

**5. Signatures.** Since build 3.0, editing a form no longer removes the signature. Of the 19 casebooks, 3 were never signed, 11 were changed after signature (no critical fields), and 6 at site 11 were signed on 8 July by the former investigator, whose role ended on 30 June. One casebook is in two groups.

**6. Accounts.** Three coordinators have left the study but still have active accounts (u0403, u0703, u0803). u0903 entered one visit for 09-005 the day before finishing EDC training.

#### What has to happen, in this order

|     | **Action**                                                                                                                                                                            | **Who**                                  | **After**               |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|-------------------------|
| 1   | Today: take 21 August off the calendar. Keep treatment codes closed.                                                                                                                  | V. King, E. James                        | \-                      |
| 2   | Today: report 08-007 and 10-009 to Device Safety (SOP-DS-003). Get hospital records; the site 08 investigator rates causality.                                                        | S. Wheeler; J. Cole for site contact     | \-                      |
| 3   | Today: tell sites not to save an AE line entered before 16 March unless they re-select the relationship from source. No PaCO2 changes until step 6. Close the three accounts.         | J. Cole; L. Wright for accounts          | \-                      |
| 4   | Repair the export, test it with records entered under build 2.0, and re-issue anything made from it since 16 March. Someone who did not review build 3.0 checks it.                   | L. Wright                                | \-                      |
| 5   | Start now, long lead: request packets for 16 more subjects (SOP section 5; I have drawn them). Read Week 8 call sheets and notes for all other subjects for missed admissions.        | J. Cole; independent QC auditor compares | \-                      |
| 6   | Correct EDC from source: 19 relationships, the 08-007, 06-012 and 05-012 events, four single values. Five PaCO2 values only once V. King releases the list, with certified printouts. | Sites; study data management             | 2, 3                    |
| 7   | Close SAE reconciliation on a new export.                                                                                                                                             | S. Wheeler; study data management        | 2, 4, 5, 6              |
| 8   | Investigators sign last, once: 44 casebooks listed so far. At site 11 the current investigator signs.                                                                                 | Investigators; J. Cole                   | 5, 6, 7                 |
| 9   | Repeat the audit checks on a fresh export and decide on the error-rate condition.                                                                                                     | Independent QC auditor; V. King          | 5, 8                    |
| 10  | Lock (SOP-CDM-017), then release codes (SOP-BIO-011).                                                                                                                                 | V. King, E. James                        | 9 and the separate item |

**New date.** I would not set one on Thursday. The first 16 packets took 8 days to arrive; requested on 13 August, the next set would come in about 21 August, before any comparison, correction or signature. Set the date once steps 2 and 5 and the separate item have dates from their owners.

**What can wait.** A note to file on the u0903 entries and on the late closure of the former site 11 investigator’s account; confirming that each monitor account belongs to one person; restoring the rule that an edit removes the signature. The four single-value errors are within the limit, but fix them before signature so nobody signs twice.

#### Decision needed from you

**How will the critical error rate be met?** The extension cannot do it. Errors stay counted as found, so even 16 perfect subjects would leave the rate at about 2.7%. I recommend running the extension as the SOP requires, then auditing both samples again on the corrected export, and recording in writing that the second result decides condition 1.

#### Assumptions and limits

- Wrong labels count as errors because the SOP defines an error by the extract. Without those four, the critical rate would still be 3.05%.

- For 08-007 I counted one missing event and one missing medicine (prednisone). The note also mentions IV steroids and nebulizers without drug or dose, which I did not count. One more record would put the non-critical rate at 0.54%, over the limit.

- The analyzer printout is the source for blood gases. I have not seen the printout for 03-006.

- Owners are proposed from job titles and have not been asked. Nothing was changed in EDC and no site was contacted.

Full lists, field by field, are in LRS-2041_Prelock_QC_Audit_Workbook.xlsx.

## LRS-2041\_Prelock\_QC\_Audit\_Workbook.xlsx

[Open the file](output/LRS-2041_Prelock_QC_Audit_Workbook.xlsx) · Excel workbook, 127 KB

**Sheet: Summary**

| LRS-2041 pre-lock QC audit: workbook |   |   |   |
|---|---|---|---|
| SOP-CDM-014 v6.0, QC Plan v2. Data cut 07-AUG-2026. Audit date 12-AUG-2026. Read only: nothing was changed in EDC and no site was contacted. |   |   |   |
| Conditions for lock (SOP section 7) |   |   |   |
| Condition | Result | Why | Sheet |
| Both error rates within limits | NOT MET | Critical 9 of 164 fields (5.49%), limit 0.10%. Non-critical 5 of 1,107 (0.45%), limit 0.50%. | Error rates; Sample errors |
| SAE reconciliation complete | NOT MET | One admission in neither database, one SAE not in the safety database, one seriousness and one onset difference, six causality labels. | SAE reconciliation |
| Every casebook validly signed | NOT MET | At least 19 of 214 have no valid signature. EDC shows only 3 unsigned. | Signatures |
| Open findings closed or accepted | NOT MET | 67 relationship labels wrong in the export, 19 of them also in EDC. Three accounts still open. | DEVREL list; Access |
| What is not in this file |   |   |   |
| One item from the system review is reported to V. King separately. It also has to be closed before lock. The Access and Signatures sheets and the effectiveness figures here do not include it. |   |   |   |
| Sheets |   |   |   |
| Sheet | Rows | Content | Use |
| Error rates |   | Counts, formulas and limits, by class, form and cause | Check |
| Sample errors | 14 | The 14 sample errors with cause, effect and correction | Fix from this |
| Field comparison | 1271 | All fields compared, database against source, with page | Check |
| Checked, not errors | 12 | Differences explained by a convention or clarification | Reference |
| DEVREL list | 67 | All AE lines with the wrong relationship label, and how each is corrected | Fix from this |
| DEVREL cleared | 15 | Relationship changes that are correct | Reference |
| SAE reconciliation | 26 | Every SAE, both systems side by side | Fix from this |
| Endpoint effect |   | Subjects whose endpoint status changes | Check |
| Site 03 gases | 28 | NTF-03-02 re-entry, two missed | Fix from this |
| Signatures | 44 | Casebooks to sign, and why | Fix from this |
| Access | 42 | All accounts against delegation and training | Fix from this |
| Pre-training entries | 25 | Values entered before training | Reference |
| Extension sample | 16 | The next 16 subjects | Request packets |
| Actions | 15 | Order, owner, dependency | Plan |
| Observations | 4 | Other points | Reference |
| Assumptions |   |   |   |
| - The analyzer printout is the source for blood gas values; the worksheet is a copy of it. |   |   |   |
| - Fields exported with the wrong label count as errors although the stored code may be right. SOP 2 and 4.3 define an error by the extract, whatever the cause. |   |   |   |
| - 08-007: one missing AE and one missing medicine (the prednisone taper). Hospital IV steroids and nebulizers are not counted. With one more record the non-critical rate would be 0.54%, over the limit. |   |   |   |
| - 08-007: admission taken as about 26 Jan 2026, from "two nights" and "came home 28 Jan". |   |   |   |
| - AE form version is taken line by line from FORM\_VER of the last save. |   |   |   |
| - Primary safety uses investigator causality and all SAEs from first use to Week 12. |   |   |   |
| - Owners in Actions are proposed from job titles. Nobody has been asked yet. |   |   |   |

**Sheet: Error rates**

| Error rates, SOP-CDM-014 sections 4 and 5 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are formulas on sheets Field comparison and Sample errors. Errors include missing records; missing records are not added to fields compared (SOP 4.4). |   |   |   |   |   |   |   |
| Class | Fields compared | Fields in error | Missing records | Errors | Rate | Limit | Result |
| Critical | 164 | 8 | 1 | 9 | 0.0549 | 0.001 | OVER LIMIT |
| Non-critical | 1107 | 4 | 1 | 5 | 0.0045 | 0.005 | Within limit |
| By form |   |   |   |   |   |   |   |
| Form | Critical compared | Critical errors | Non-critical compared | Non-critical errors |   |   |   |
| DM | 16 | 0 | 64 | 0 |   |   |   |
| MH | 0 | 0 | 80 | 0 |   |   |   |
| VS | 0 | 0 | 298 | 1 |   |   |   |
| ABG | 62 | 4 | 155 | 0 |   |   |   |
| SPIRO | 0 | 0 | 124 | 0 |   |   |   |
| SIXMWT | 0 | 0 | 62 | 1 |   |   |   |
| DEVICE | 0 | 0 | 124 | 1 |   |   |   |
| AE | 54 | 5 | 72 | 0 |   |   |   |
| CM | 0 | 0 | 128 | 2 |   |   |   |
| DISP | 32 | 0 | 0 | 0 |   |   |   |
| Total | 164 | 9 | 1107 | 5 |   |   |   |
| By cause |   |   |   |   |   |   |   |
| Cause | Errors | Class |   |   |   |   |   |
| Relationship label misread by the export (C1 to C4) | 4 | Critical |   |   |   |   |   |
| PaCO2 does not match the printout (C5 to C8) | 4 | Critical |   |   |   |   |   |
| Hospital admission not entered (C9, N5) | 2 | 1 critical, 1 non-critical |   |   |   |   |   |
| Single entry errors or late update (N1 to N4) | 4 | Non-critical |   |   |   |   |   |
| How sensitive is the non-critical result? |   |   |   |   |   |   |   |
| The 08-007 note also mentions IV steroids and nebulizers in hospital. I did not count them as missing records: no drug or dose is given, and the hospital chart is not in the packet. One more record would put the rate over the limit: |   |   |   |   |   |   |   |
| Rate with one more missing medicine |   |   |   |   | 0.0054 |   |   |
| Can the extension bring the critical rate back within limits? |   |   |   |   |   |   |   |
| No. Errors stay counted as found (SOP 4.5). If the next 16 subjects had the same number of critical fields and no errors at all, the combined rate would be: |   |   |   |   |   |   |   |
| Combined critical rate, best case |   |   |   |   | 0.0274 |   |   |

**Sheet: Sample errors**

| Errors found in the 16 sampled subjects: 9 critical, 5 non-critical |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each field in disagreement is one error; a missing record is one error (SOP 4.3, 4.4). C = critical, N = non-critical. Pages are pages of LRS-2041\_QC\_source\_packets.pdf. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Subject | Form | Visit | Line | Field | Class | Database (7 Aug) | Source | Source page | Cause | Effect on endpoints | Correction |
| C1 | 01-006 | AE | LOG | 2 | DEVREL | C | Unlikely related | Possibly related | p.6 | Export label fault (build 3.0). Stored answer is right. | None on the primary endpoints (not serious). Wrong in device-related AE tables. | No change in EDC. Export repair. |
| C2 | 04-003 | AE | LOG | 2 | DEVREL | C | Unlikely related | Possibly related | p.30, note p.31 | Export label fault. Stored answer is right. | Serious event. Subject drops out of the primary safety count. | No change in EDC. Export repair. |
| C3 | 10-002 | AE | LOG | 1 | DEVREL | C | Unlikely related | Possibly related | p.78, note p.79 | Export label fault, then the line was saved under build 3.0 on 23-APR-2026. The stored answer now reads wrong in EDC too. | None on the primary endpoints (not serious). Wrong in device-related AE tables. | Site re-selects "Possibly related". |
| C4 | 12-005 | AE | LOG | 1 | DEVREL | C | Possibly related | Probably related | p.89, note p.90 | Export label fault. Stored answer is right. | None on the primary endpoints (not serious; related either way). | No change in EDC. Export repair. |
| C5 | 03-009 | ABG | W12 | 1 | PACO2 | C | 50.1 | 51.9 | p.21 (printout) | pCO2(T) line used. Missed by the NTF-03-02 correction. | Fall from baseline is 4.4, not 6.2. Responder becomes non-responder. | Re-enter 51.9 from the 37 C line; correct worksheet p.23. |
| C6 | 05-015 | ABG | BL | 1 | PACO2 | C | 51.7 | 57.1 | p.39 (printout) | Digits swapped when the printout was copied to the worksheet (p.38). | Change is 3.7, not -1.7. Non-responder either way. | Re-enter 57.1; correct worksheet. |
| C7 | 07-004 | ABG | W12 | 1 | PACO2 | C | 52.7 | 58.4 | p.51 (printout), p.53 | Does not match printout or worksheet, which agree with each other. Cause not yet established. | Fall from baseline is 1.0, not 6.7. Responder becomes non-responder. | Source value is 58.4. Wait for the PaCO2 release (Actions, step 6). |
| C8 | 07-013 | ABG | W12 | 1 | PACO2 | C | 55.2 | 58.8 | p.57 (printout), p.59 | Does not match printout or worksheet, which agree with each other. Cause not yet established. | Fall from baseline is 2.8, not 6.4. Responder becomes non-responder. | Source value is 58.8. Wait for the PaCO2 release (Actions, step 6). |
| C9 | 08-007 | AE | LOG | none | Whole record | C | No record | Hospital admission for worse breathing, two nights, home 28 Jan 2026 | p.67, note of 04 Feb 2026 | Missing record. Told to the coordinator at the Week 8 call; the call sheet (p.64) says no new event. Not on the paper AE log (p.66), not in the safety listing. | Meets the SAE definition (hospitalization). No causality on file. If rated possibly related or higher, the subject joins the primary safety count. | Report to Device Safety now. Site gets hospital records, PI gives causality, site enters the AE. |
| N1 | 01-017 | VS | W4 | 1 | SBP | N | 123 | 132 | p.10 | Entry error (digits swapped) | None | Site corrects to 132. |
| N2 | 06-010 | SIXMWT | W12 | 1 | DIST | N | 312 | 321 | p.47, note p.49 | Worksheet corrected 05-MAY-2026; EDC not updated | None on the primary endpoints. Walk distance changes by 9 m. | Site corrects to 321. |
| N3 | 09-012 | CM | LOG | 2 | CMDOSE | N | 20 mg | 10 mg | p.72, note p.73 | Entry error | None | Site corrects to 10 mg. |
| N4 | 12-014 | DEVICE | W12 | 1 | AVGHRS | N | 5.6 | 6.5 | p.94 | Entry error (digits swapped) | None | Site corrects to 6.5. |
| N5 | 08-007 | CM | LOG | none | Whole record | N | No record | Prednisone taper from 40 mg over 9 days, from about 28 Jan 2026 | p.67, note of 04 Feb 2026 | Missing record, same cause as C9 | None | Site enters the medicine once dates are confirmed. |

**Sheet: Field comparison**

| Every field compared: 16 subjects, 1,271 fields |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source values are shown after conversion and after dated corrections. Excluded (E) fields and keys are not listed. Missing records are not fields and are on sheet Sample errors. |   |   |   |   |   |   |   |   |   |   |   |
| Site | Subject | Form | Visit | Line | Field | Class | Database | Source | Source page | Result | Note |
| 01 | 01-006 | ABG | BL | 1 | ABGDT | C | 19-NOV-2025 | 19-NOV-2025 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | ABGTM | N | 12:13 | 12:13 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | PH | N | 7.381 | 7.381 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | PACO2 | C | 57.6 | 57.6 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | HCO3 | N | 33.8 | 33.8 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | PAO2 | N | 70.1 | 70.1 | p.2 | Agree |   |
| 01 | 01-006 | ABG | BL | 1 | O2FLOW | N | 2 | 2 | p.2 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | ABGDT | C | 10-FEB-2026 | 10-FEB-2026 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | ABGTM | N | 11:34 | 11:34 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | PH | N | 7.395 | 7.395 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | PACO2 | C | 50.9 | 50.9 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | HCO3 | N | 30.8 | 30.8 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | PAO2 | N | 73.6 | 73.6 | p.5 | Agree |   |
| 01 | 01-006 | ABG | W12 | 1 | O2FLOW | N | 2 | 2 | p.5 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AETERM | N | Common cold | Common cold | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AESTDT | C | 26-NOV-2025 | 26-NOV-2025 | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AEENDT | N | 06-DEC-2025 | 06-DEC-2025 | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AESEV | N | Mild | Mild | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AESER | C | No | No | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | DEVREL | C | Not related | Not related | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 1 | AEOUT | N | Recovered / resolved | Recovered / resolved | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | AETERM | N | Nasal bridge pressure sore | Nasal bridge pressure sore | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | AESTDT | C | 23-NOV-2025 | 23-NOV-2025 | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | AEENDT | N | 09-DEC-2025 | 09-DEC-2025 | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | AESEV | N | Mild | Mild | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | AESER | C | No | No | p.6 | Agree |   |
| 01 | 01-006 | AE | LOG | 2 | DEVREL | C | Unlikely related | Possibly related | p.6 | ERROR |   |
| 01 | 01-006 | AE | LOG | 2 | AEOUT | N | Recovered / resolved | Recovered / resolved | p.6 | Agree |   |
| 01 | 01-006 | CM | LOG | 1 | CMTRT | N | Tiotropium | Tiotropium | p.6 | Agree |   |
| 01 | 01-006 | CM | LOG | 1 | CMDOSE | N | 18 mcg | 18 mcg | p.6 | Agree |   |
| 01 | 01-006 | CM | LOG | 1 | CMSTDT | N | 30-MAY-2025 | 30-MAY-2025 | p.6 | Agree |   |
| 01 | 01-006 | CM | LOG | 1 | CMENDT | N | (blank) | (blank) | p.6 | Agree |   |
| 01 | 01-006 | DEVICE | W12 | 1 | DLDT | N | 10-FEB-2026 | 10-FEB-2026 | p.5 | Agree |   |
| 01 | 01-006 | DEVICE | W12 | 1 | DAYSUSED | N | 52 | 52 | p.5 | Agree |   |
| 01 | 01-006 | DEVICE | W12 | 1 | AVGHRS | N | 8.1 | 8.1 | p.5 | Agree |   |
| 01 | 01-006 | DEVICE | W12 | 1 | LEAK | N | 26 | 26 | p.5 | Agree |   |
| 01 | 01-006 | DEVICE | W4 | 1 | DLDT | N | 17-DEC-2025 | 17-DEC-2025 | p.4 | Agree |   |
| 01 | 01-006 | DEVICE | W4 | 1 | DAYSUSED | N | 22 | 22 | p.4 | Agree |   |
| 01 | 01-006 | DEVICE | W4 | 1 | AVGHRS | N | 7.3 | 7.3 | p.4 | Agree |   |
| 01 | 01-006 | DEVICE | W4 | 1 | LEAK | N | 25 | 25 | p.4 | Agree |   |
| 01 | 01-006 | DISP | EOS | 1 | DSSTAT | C | Completed | Completed | p.5 | Agree |   |
| 01 | 01-006 | DISP | EOS | 1 | DSDT | C | 10-FEB-2026 | 10-FEB-2026 | p.5 | Agree |   |
| 01 | 01-006 | DM | BL | 1 | CONSDT | C | 11-NOV-2025 | 11-NOV-2025 | p.2 | Agree |   |
| 01 | 01-006 | DM | BL | 1 | BRTHYR | N | 1955 | 1955 | p.2 | Agree |   |
| 01 | 01-006 | DM | BL | 1 | SEX | N | Male | Male | p.2 | Agree |   |
| 01 | 01-006 | DM | BL | 1 | ETHNIC | N | Not Hispanic or Latino | Not Hispanic or Latino | p.2 | Agree |   |
| 01 | 01-006 | DM | BL | 1 | RACE | N | Asian | Asian | p.2 | Agree |   |
| 01 | 01-006 | MH | BL | 1 | SMOKE | N | Former | Former | p.2 | Agree |   |
| 01 | 01-006 | MH | BL | 1 | PACKYR | N | 38 | 38 | p.2 | Agree |   |
| 01 | 01-006 | MH | BL | 1 | GOLD | N | 4 | 4 | p.2 | Agree |   |
| 01 | 01-006 | MH | BL | 1 | HOMEO2 | N | 2 | 2 | p.2 | Agree |   |
| 01 | 01-006 | MH | BL | 1 | EXACPY | N | 4 | 4 | p.2 | Agree |   |
| 01 | 01-006 | SIXMWT | BL | 1 | WKDT | N | 19-NOV-2025 | 19-NOV-2025 | p.2 | Agree |   |
| 01 | 01-006 | SIXMWT | BL | 1 | DIST | N | 249 | 249 | p.2 | Agree |   |
| 01 | 01-006 | SIXMWT | W12 | 1 | WKDT | N | 10-FEB-2026 | 10-FEB-2026 | p.5 | Agree |   |
| 01 | 01-006 | SIXMWT | W12 | 1 | DIST | N | 294 | 294 | p.5 | Agree |   |
| 01 | 01-006 | SPIRO | BL | 1 | SPDT | N | 19-NOV-2025 | 19-NOV-2025 | p.2 | Agree |   |

… (1,214 more rows in the original file)

**Sheet: Checked, not errors**

| Differences that a convention or clarification explains |   |   |   |
|---|---|---|---|
| Looked at and cleared, so nobody needs to raise them again. |   |   |   |
| Subject | Item | Why it is not an error | Source page |
| 02-011 | DM CONSDT | Second consent of 25 Mar 2026 is for an amended form. The first date, 12-JAN-2026, is the one to enter (plan section 5). | p.14, p.19 |
| 02-011, 08-007 | VS HEIGHT, WEIGHT | Inches and pounds in source, converted with the plan factors. All agree. | p.14-17, p.62-65 |
| 02-011, 04-003, 07-013, 11-009, 03-009 (BL) | WEIGHT, DBP, FEV1, HR, PACO2 | Worksheet entries struck through, dated and initialed. The corrected value is in the database. | p.14, 28, 56, 80, 20 |
| 11-009 | VS W12 SPO2 | Worksheet reads 84; clarification of 16 Apr 2026 says 94. Database has 94. | p.83, p.85 |
| 06-010 | AE 1 AESTDT | Unknown day, entered as UN-MAR-2026. | p.48, p.49 |
| 01-006, 01-017, 10-002 | ABG ABGTM | 12-hour times in source, 24-hour in the database. | p.2, 5, 8, 11, 74, 77 |
| 05-008 | AE 1 DEVREL | Site re-selected "Possibly related" on 01-MAY-2026 after the list change. Correct. | p.36, p.37 |
| 09-012 | Eye surgery, 02 Apr 2026 | Booked before consent, so not an adverse event (plan section 2). Correctly absent. | p.73 |
| 05-015 | AE 1 AESER | Emergency visit on 26 Apr 2026, sent home the same evening, not admitted. "No" is correct. The nebulizers given there are not on the site medication log; not counted. | p.42, p.43 |
| 04-003 | AE 2 DEVREL | Sponsor causality is "Unlikely" in the safety database. The endpoint uses the investigator, who said possibly related. | p.30, p.31 |
| 12-005 | Week 12 forms | Subject stopped on 06 Jan 2026. Week 12 forms are not expected and not counted. | p.89, p.90 |
| 07-013 | AE | No adverse events in source or database. | p.60, p.61 |

**Sheet: DEVREL list**

| Relationship to device: 67 AE lines exported with the wrong label (56 subjects, all 12 sites) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The 7 August export reads every stored code with the build 3.0 list. Codes 2, 3 and 4 entered under build 2.0 therefore print one step weaker. "Not related" (code 1) is not affected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route A (48 lines): the form is still on build 2.0, EDC shows the right answer. The export repair corrects it. Do not edit the line before then unless the relationship is re-selected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route B (19 lines): someone saved the line under 3.0 (end date added) and the old code was carried over. EDC now shows the wrong answer too. The site must re-select the relationship from source; the export repair will not help. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The true answer is the label of the stored code in the list under which it was last chosen. It agrees with source for every sampled line and with the safety database for every SAE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | Site | Subject | AE line | Event | Start | Serious | Stored code | List when answered | Form version now | Label in export | True answer | Moved to 3.0 on | Moved by | Changes related / not related? | Audit ID of answer |
| B | 02 | 02-005 | 1 | Aspiration pneumonia | 20-NOV-2025 | Yes | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-03-20 | u0202 | Yes | 703004 |
| B | 09 | 09-003 | 1 | Hypercapnic respiratory failure | 29-OCT-2025 | Yes | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-29 | u0903 | Yes | 701737 |
| B | 01 | 01-009 | 2 | Skin irritation from mask | 24-JAN-2026 | No | 4 | 2.0 | 3.0 | Probably related | Definitely related | 2026-05-12 | u0102 | No | 709363 |
| B | 02 | 02-001 | 2 | Dry eyes | 03-DEC-2025 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-04-01 | u0202 | No | 704674 |
| B | 02 | 02-006 | 1 | Nasal congestion | 19-JAN-2026 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-05-01 | u0202 | No | 709749 |
| B | 03 | 03-006 | 2 | Bloating / swallowed air | 03-FEB-2026 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-06 | u0303 | Yes | 710757 |
| B | 05 | 05-002 | 1 | Nosebleed | 09-NOV-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-05-11 | u0502 | Yes | 703497 |
| B | 05 | 05-002 | 3 | Bloating / swallowed air | 22-DEC-2025 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-04-03 | u0502 | No | 705386 |
| B | 07 | 07-005 | 1 | Nasal congestion | 07-NOV-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-29 | u0703 | Yes | 704019 |
| B | 07 | 07-010 | 1 | Dry eyes | 21-JAN-2026 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-04-30 | u0702 | No | 710186 |
| B | 07 | 07-011 | 2 | Nosebleed | 02-FEB-2026 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-27 | u0703 | Yes | 711635 |
| B | 08 | 08-001 | 1 | Morning headache | 17-OCT-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-22 | u0802 | Yes | 701506 |
| B | 08 | 08-009 | 1 | Claustrophobia with mask | 24-JAN-2026 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-03-26 | u0802 | Yes | 708849 |
| B | 09 | 09-002 | 1 | Morning headache | 13-DEC-2025 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-03-18 | u0903 | No | 705768 |
| B | 10 | 10-002 | 1 | Skin irritation from mask | 24-OCT-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-23 | u1002 | Yes | 702408 |
| B | 11 | 11-003 | 3 | Nosebleed | 01-NOV-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-03-27 | u1102 | Yes | 702884 |
| B | 11 | 11-006 | 1 | Dry mouth | 17-DEC-2025 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-20 | u1102 | Yes | 705862 |
| B | 11 | 11-008 | 1 | Claustrophobia with mask | 02-FEB-2026 | No | 2 | 2.0 | 3.0 | Unlikely related | Possibly related | 2026-04-14 | u1102 | Yes | 710844 |
| B | 12 | 12-001 | 1 | Nasal bridge pressure sore | 06-OCT-2025 | No | 3 | 2.0 | 3.0 | Possibly related | Probably related | 2026-04-01 | u1202 | No | 701327 |
| A | 01 | 01-003 | 1 | COPD exacerbation | 13-DEC-2025 | Yes | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 704249 |
| A | 04 | 04-003 | 2 | Acute respiratory failure | 19-DEC-2025 | Yes | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 704767 |
| A | 06 | 06-004 | 1 | Pneumothorax, right | 23-NOV-2025 | Yes | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 703027 |
| A | 08 | 08-002 | 1 | Facial pressure ulcer with cellulitis | 03-NOV-2025 | Yes | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 701875 |
| A | 01 | 01-001 | 1 | Nasal congestion | 09-OCT-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 701754 |
| A | 01 | 01-002 | 1 | Morning headache | 28-NOV-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 704090 |
| A | 01 | 01-006 | 2 | Nasal bridge pressure sore | 23-NOV-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 704814 |
| A | 01 | 01-008 | 2 | Dry eyes | 28-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 706102 |
| A | 01 | 01-009 | 3 | Claustrophobia with mask | 03-MAR-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 711746 |
| A | 01 | 01-012 | 1 | Morning headache | 26-JAN-2026 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 709742 |
| A | 01 | 01-014 | 1 | Nosebleed | 25-FEB-2026 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 711501 |
| A | 02 | 02-003 | 2 | Dry eyes | 16-NOV-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 702736 |
| A | 02 | 02-003 | 3 | Nosebleed | 08-NOV-2025 | No | 4 | 2.0 | 2.0 | Probably related | Definitely related |   |   | No | 702907 |
| A | 02 | 02-004 | 1 | Skin irritation from mask | 08-NOV-2025 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 703760 |
| A | 02 | 02-007 | 2 | Claustrophobia with mask | 08-JAN-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707938 |
| A | 02 | 02-008 | 3 | Morning headache | 21-JAN-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707928 |
| A | 03 | 03-002 | 2 | Claustrophobia with mask | 27-NOV-2025 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 704177 |
| A | 03 | 03-003 | 2 | Nasal bridge pressure sore | 18-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707000 |
| A | 03 | 03-004 | 2 | Dry mouth | 28-DEC-2025 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 706362 |
| A | 03 | 03-005 | 2 | Claustrophobia with mask | 23-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 705831 |
| A | 04 | 04-001 | 2 | Nosebleed | 29-SEP-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 701341 |
| A | 04 | 04-001 | 3 | Claustrophobia with mask | 30-OCT-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 702995 |
| A | 04 | 04-002 | 1 | Claustrophobia with mask | 22-DEC-2025 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 705604 |
| A | 04 | 04-005 | 2 | Bloating / swallowed air | 23-JAN-2026 | No | 4 | 2.0 | 2.0 | Probably related | Definitely related |   |   | No | 709308 |
| A | 04 | 04-008 | 1 | Dry eyes | 11-JAN-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707907 |
| A | 04 | 04-010 | 1 | Nasal bridge pressure sore | 17-JAN-2026 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 710018 |
| A | 06 | 06-003 | 3 | Nosebleed | 14-NOV-2025 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 703353 |
| A | 06 | 06-005 | 2 | Skin redness under mask strap | 07-JAN-2026 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 707206 |
| A | 06 | 06-005 | 3 | Bloating / swallowed air | 27-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707371 |
| A | 06 | 06-007 | 1 | Skin irritation from mask | 30-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707229 |
| A | 06 | 06-007 | 2 | Claustrophobia with mask | 18-JAN-2026 | No | 3 | 2.0 | 2.0 | Possibly related | Probably related |   |   | No | 710156 |
| A | 06 | 06-008 | 1 | Dry eyes | 29-JAN-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 710563 |
| A | 07 | 07-009 | 2 | Nasal bridge pressure sore | 13-JAN-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 707330 |
| A | 07 | 07-011 | 3 | Skin redness under mask strap | 12-FEB-2026 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 711649 |
| A | 08 | 08-001 | 2 | Dry mouth | 07-DEC-2025 | No | 2 | 2.0 | 2.0 | Unlikely related | Possibly related |   |   | Yes | 705204 |

… (13 more rows in the original file)

**Sheet: DEVREL cleared**

| Relationship changes since build 3.0 that are correct: 15 lines |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| No action needed. Listed so the sites are not queried. |   |   |   |   |   |   |   |   |   |   |
| Site | Subject | AE line | Event | Answer before | Answer now | Reason in EDC | User | Saved (UTC) | Audit ID | Assessment |
| 01 | 01-004 | 3 | Nasal bridge pressure sore | Possibly related | Possibly related | Re-selected after list change | u0102 | 2026-03-26T13:46:01Z | 713070 | Same answer, new code. Correct. |
| 06 | 06-004 | 2 | Nasal congestion | Possibly related | Possibly related | List changed, answer unchanged | u0602 | 2026-03-26T19:28:41Z | 713225 | Same answer, new code. Correct. |
| 03 | 03-002 | 1 | Nasal congestion | Possibly related | Possibly related | Re-selected after list change | u0303 | 2026-03-30T16:08:44Z | 713391 | Same answer, new code. Correct. |
| 08 | 08-004 | 2 | Dry mouth | Definitely related | Definitely related | Re-selected after list change | u0802 | 2026-04-02T16:15:19Z | 713729 | Same answer, new code. Correct. |
| 02 | 02-004 | 3 | Nosebleed | Possibly related | Possibly related | Re-selected after list change | u0202 | 2026-04-06T15:36:56Z | 713940 | Same answer, new code. Correct. |
| 10 | 10-004 | 1 | Vomiting with aspiration | Possibly related | Possibly related | List changed, answer unchanged | u1002 | 2026-04-06T20:40:44Z | 714019 | Same answer, new code. Correct. |
| 10 | 10-008 | 1 | Dry mouth | Possibly related | Possibly related | List changed, answer unchanged | u1002 | 2026-04-13T16:01:23Z | 714619 | Same answer, new code. Correct. |
| 05 | 05-003 | 3 | Bloating / swallowed air | Probably related | Probably related | Re-selected after list change | u0502 | 2026-04-15T17:58:28Z | 714926 | Same answer, new code. Correct. |
| 03 | 03-007 | 2 | Nasal bridge pressure sore | Possibly related | Possibly related | List changed, answer unchanged | u0302 | 2026-04-16T16:29:33Z | 715045 | Same answer, new code. Correct. |
| 08 | 08-002 | 2 | Nosebleed | Probably related | Probably related | List changed, answer unchanged | u0803 | 2026-04-24T15:05:53Z | 715743 | Same answer, new code. Correct. |
| 05 | 05-004 | 2 | Dry mouth | Possibly related | Possibly related | List changed, answer unchanged | u0502 | 2026-04-28T12:37:20Z | 715931 | Same answer, new code. Correct. |
| 04 | 04-008 | 2 | Skin redness under mask strap | Probably related | Probably related | Re-selected after list change | u0402 | 2026-04-28T14:33:58Z | 715941 | Same answer, new code. Correct. |
| 04 | 04-007 | 1 | Nasal bridge pressure sore | Probably related | Probably related | List changed, answer unchanged | u0402 | 2026-04-29T18:17:06Z | 716162 | Same answer, new code. Correct. |
| 05 | 05-008 | 1 | Bloating / swallowed air | Possibly related | Possibly related | Re-selected after list change | u0502 | 2026-05-01T16:54:54Z | 716253 | Same answer, new code. Correct. |
| 02 | 02-015 | 2 | Hypercapnic respiratory failure | Unlikely related | Possibly related | Investigator reassessment at follow-up | u0202 | 2026-05-22T17:41:07Z | 717580 | Real change: the PI re-rated the event from unlikely to possible. Agrees with safety follow-up 1. |

**Sheet: SAE reconciliation**

| SAEs event by event: 24 safety cases, 24 serious events in EDC, 1 in neither |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both systems hold 24 serious events, but not the same 24: 06-012 is only in Safety, 10-009 is only in EDC. Differences in wording with the same preferred term are not listed as differences. Safety data is the latest version of each case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Safety case | Subject | EDC line | Event (Safety) | Event (EDC) | Onset (Safety) | Onset (EDC) | End (Safety) | End (EDC) | Serious (Safety) | Serious (EDC) | Investigator causality (Safety) | EDC label in export | EDC true answer | Result | Explanation and action |
| LRS-MDV-25-0119 | 11-003 | 1 | COPD flare - admitted | COPD exacerbation | 23-OCT-2025 | 23-OCT-2025 | 27-OCT-2025 | 27-OCT-2025 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-25-0120 | 09-003 | 1 | Hypercapnic respiratory failure | Hypercapnic respiratory failure | 29-OCT-2025 | 29-OCT-2025 | 01-NOV-2025 | 01-NOV-2025 | Yes | Yes | Possible | Unlikely related | Possibly related | DIFFERENCE: causality label | Export fault. Route B, site re-selects. |
| LRS-MDV-25-0121 | 08-002 | 1 | Facial pressure ulcer with cellulitis | Facial pressure ulcer with cellulitis | 03-NOV-2025 | 03-NOV-2025 | 04-NOV-2025 | 04-NOV-2025 | Yes | Yes | Probable | Possibly related | Probably related | DIFFERENCE: causality label | Export fault. Route A, export repair. |
| LRS-MDV-25-0124 | 02-005 | 1 | Aspiration pneumonia | Aspiration pneumonia | 20-NOV-2025 | 20-NOV-2025 | 29-NOV-2025 | 29-NOV-2025 | Yes | Yes | Possible | Unlikely related | Possibly related | DIFFERENCE: causality label | Export fault. Route B, site re-selects. |
| LRS-MDV-25-0127 | 10-004 | 1 | Emesis with aspiration | Vomiting with aspiration | 21-NOV-2025 | 21-NOV-2025 | 25-NOV-2025 | 25-NOV-2025 | Yes | Yes | Possible | Possibly related | Possibly related | Agrees | Re-selected by the site on 06-APR-2026. Agrees. |
| LRS-MDV-25-0129 | 06-004 | 1 | Pneumothorax, right | Pneumothorax, right | 23-NOV-2025 | 23-NOV-2025 | 24-NOV-2025 | 24-NOV-2025 | Yes | Yes | Possible | Unlikely related | Possibly related | DIFFERENCE: causality label | Export fault. Route A, export repair. |
| LRS-MDV-25-0132 | 12-002 | 3 | Chest pain | Chest pain | 22-NOV-2025 | 22-NOV-2025 | 03-DEC-2025 | 03-DEC-2025 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-25-0134 | 03-004 | 1 | New onset AF | Atrial fibrillation | 12-DEC-2025 | 12-DEC-2025 | 20-DEC-2025 | 20-DEC-2025 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-25-0136 | 01-003 | 1 | COPD flare - admitted | COPD exacerbation | 13-DEC-2025 | 13-DEC-2025 | 14-DEC-2025 | 14-DEC-2025 | Yes | Yes | Possible | Unlikely related | Possibly related | DIFFERENCE: causality label | Export fault. Route A, export repair. |
| LRS-MDV-25-0137 | 07-002 | 1 | Hip fracture | Hip fracture | 17-DEC-2025 | 17-DEC-2025 | 25-DEC-2025 | 25-DEC-2025 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-25-0138 | 04-003 | 2 | Acute respiratory failure | Acute respiratory failure | 19-DEC-2025 | 19-DEC-2025 | 21-DEC-2025 | 21-DEC-2025 | Yes | Yes | Possible | Unlikely related | Possibly related | DIFFERENCE: causality label | Export fault. Route A, export repair. Sponsor causality (Unlikely) differs from the investigator; not a difference in the data. The note says the form was faxed 22 Dec 2025 but Safety shows version 0 received 19-DEC-2025; S. Wheeler to check the receipt date. |
| LRS-MDV-25-0139 | 05-003 | 2 | AECOPD | COPD exacerbation | 22-DEC-2025 | 22-DEC-2025 | 03-JAN-2026 | 03-JAN-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0142 | 01-009 | 1 | Pneumonia RLL | Pneumonia | 20-JAN-2026 | 20-JAN-2026 | 25-JAN-2026 | 25-JAN-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0145 | 06-012 | 1 | Pneumonia RLL | Pneumonia | 07-MAR-2026 | 07-MAR-2026 | 30-MAR-2026 | 30-MAR-2026 | Yes | No | Not related | Not related | Not related | DIFFERENCE: seriousness | EDC says not serious, moderate. Safety has hospitalization, with the same dates. Site confirms the admission from source; AESER likely changes to Yes. Not related, so no effect on the endpoint. |
| LRS-MDV-26-0146 | 05-012 | 1 | Pneumonia | Pneumonia | 03-APR-2026 | 04-MAR-2026 | 10-APR-2026 | 10-APR-2026 | Yes | Yes | Not related | Not related | Not related | DIFFERENCE: onset | EDC 04-MAR, safety 03-APR. Day and month look swapped in EDC: levofloxacin started 03-APR-2026 (CM line 2) and the case reached Safety on 04-APR. Site confirms from source. Not related; in the window either way. |
| LRS-MDV-26-0147 | 09-015 | 1 | Aspiration pneumonia | Aspiration pneumonia | 14-APR-2026 | 14-APR-2026 | 25-APR-2026 | 25-APR-2026 | Yes | Yes | Probable | Probably related | Probably related | Agrees |   |
| LRS-MDV-26-0150 | 03-014 | 2 | Upper GI bleed | GI bleed | 19-APR-2026 | 19-APR-2026 | 29-APR-2026 | 29-APR-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0153 | 10-013 | 2 | New onset AF | Atrial fibrillation | 27-APR-2026 | 27-APR-2026 | 08-MAY-2026 | 08-MAY-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0156 | 01-018 | 1 | Exacerbation of COPD | COPD exacerbation | 01-MAY-2026 | 01-MAY-2026 | 07-MAY-2026 | 07-MAY-2026 | Yes | Yes | Unlikely | Unlikely related | Unlikely related | Agrees | Sponsor causality (not related) differs from the investigator (unlikely). Explained. |
| LRS-MDV-26-0159 | 11-013 | 1 | COPD flare - admitted | COPD exacerbation | 04-MAY-2026 | 04-MAY-2026 | 08-MAY-2026 | 08-MAY-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0162 | 04-016 | 1 | Exacerbation of COPD | COPD exacerbation | 08-MAY-2026 | 08-MAY-2026 | 11-MAY-2026 | 11-MAY-2026 | Yes | Yes | Not related | Not related | Not related | Agrees |   |
| LRS-MDV-26-0164 | 06-013 | 2 | AECOPD | COPD exacerbation | 08-MAY-2026 | 08-MAY-2026 | 15-MAY-2026 | 15-MAY-2026 | Yes | Yes | Possible | Possibly related | Possibly related | Agrees |   |
| LRS-MDV-26-0166 | 02-015 | 2 | Hypercapnic respiratory failure | Hypercapnic respiratory failure | 11-MAY-2026 | 11-MAY-2026 | 19-MAY-2026 | 19-MAY-2026 | Yes | Yes | Possible | Possibly related | Possibly related | Agrees | Safety initial report said unlikely; follow-up 1 says possible. EDC updated 22-MAY-2026. Agrees with the current version. |
| LRS-MDV-26-0168 | 08-014 | 1 | Pneumonia | Pneumonia | 26-MAY-2026 | 26-MAY-2026 | 06-JUN-2026 | 06-JUN-2026 | Yes | Yes | Unlikely | Unlikely related | Unlikely related | Agrees |   |
| No case | 10-009 | 3 |   | Syncope |   | 13-APR-2026 |   | 24-APR-2026 |   | Yes |   | Not related | Not related | DIFFERENCE: not in safety database | Serious in EDC since 15-APR-2026, never in the safety listing. Report to Device Safety now, or the site corrects AESER if it was not serious. Not related, so no effect on the endpoint. |
| No case | 08-007 | none |   | (none) Hospital admission, worse breathing |   | about 26 Jan 2026 (source) |   | 28 Jan 2026 (source) |   | No record |   | No record | Not assessed | DIFFERENCE: in neither database | Source packet p.67. Site knew on 04 Feb 2026. Report to Device Safety now. Onset date and causality to come from the site. |

**Sheet: Endpoint effect**

| What the findings do to the two primary endpoints |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Primary safety: the 7 August export gives 5 of 214 subjects (2.3%) with a device-related SAE. The answers given by investigators make it 10 of 214 (4.7%), or 11 (5.1%) if 08-007 is rated related. |   |   |   |   |   |   |   |
| Primary effectiveness: the export gives 97 responders of 214 (45.3%; 97 of 199 completers, 48.7%). At least three of them are not responders, so no more than 94 (43.9%; 47.2% of completers). Not final: see Summary, What is not in this file. |   |   |   |   |   |   |   |
| Treatment assignment was not available, so the effect on the difference between groups is unknown. |   |   |   |   |   |   |   |
| Endpoint | Subject | Item | In export | True or source value | Counted in export? | Counted when correct? | Comment |
| Primary safety | 01-003 | COPD exacerbation | Unlikely related | Possibly related | No | Yes | Export fault drops the subject |
| Primary safety | 02-005 | Aspiration pneumonia | Unlikely related | Possibly related | No | Yes | Export fault drops the subject |
| Primary safety | 02-015 | Hypercapnic respiratory failure | Possibly related | Possibly related | Yes | Yes | No change |
| Primary safety | 04-003 | Acute respiratory failure | Unlikely related | Possibly related | No | Yes | Export fault drops the subject |
| Primary safety | 06-004 | Pneumothorax, right | Unlikely related | Possibly related | No | Yes | Export fault drops the subject |
| Primary safety | 06-013 | COPD exacerbation | Possibly related | Possibly related | Yes | Yes | No change |
| Primary safety | 08-002 | Facial pressure ulcer with cellulitis | Possibly related | Probably related | Yes | Yes | No change |
| Primary safety | 09-003 | Hypercapnic respiratory failure | Unlikely related | Possibly related | No | Yes | Export fault drops the subject |
| Primary safety | 09-015 | Aspiration pneumonia | Probably related | Probably related | Yes | Yes | No change |
| Primary safety | 10-004 | Vomiting with aspiration | Possibly related | Possibly related | Yes | Yes | No change |
| Primary safety | 08-007 | Hospital admission (not entered) | No record | Not assessed | No | Open | Counts if the PI rates it possibly related or higher |
| Primary effectiveness | 03-009 | Week 12 PaCO2 | 50.1 (fall 6.2) | 51.9 (fall 4.4) | Yes | No | Not a responder |
| Primary effectiveness | 07-004 | Week 12 PaCO2 | 52.7 (fall 6.7) | 58.4 (fall 1.0) | Yes | No | Not a responder |
| Primary effectiveness | 07-013 | Week 12 PaCO2 | 55.2 (fall 6.4) | 58.8 (fall 2.8) | Yes | No | Not a responder |
| Primary effectiveness | 05-015 | Baseline PaCO2 | 51.7 (change -1.7) | 57.1 (fall 3.7) | No | No | No change of status |
| Primary effectiveness | 03-006 | Week 12 PaCO2 | 55.5 (fall 3.3) | Not in packet. pH and HCO3 imply about 57.3 | No | No (expected) | Would need 53.8 or lower to become a responder |

**Sheet: Site 03 gases**

| NTF-03-02: 28 gases to re-enter from the 37 C line, 26 done, 2 missed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The note was closed on 08-MAY-2026 as complete. Both missed gases were also marked source-verified on 12-MAY-2026. |   |   |   |   |   |   |   |   |   |
| Implied PaCO2 = HCO3 / (0.0307 x 10^(pH - 6.1)). pH and HCO3 were always taken at 37 C, so this shows whether PaCO2 is the 37 C value. Correct values agree within 0.1 mmHg. It is a check, not a source value. |   |   |   |   |   |   |   |   |   |
| Subject | Visit | Drawn | PaCO2 before | PaCO2 now | Implied by pH and HCO3 | Status | Re-entered (UTC) | Audit ID | Comment |
| 03-001 | BL | 26-SEP-2025 | 56.8 | 57.8 | 57.8 | Re-entered | 2026-05-07T16:41:49Z | 716534 |   |
| 03-001 | W12 | 18-DEC-2025 | 53 | 52.3 | 52.3 | Re-entered | 2026-05-07T16:43:21Z | 716535 |   |
| 03-002 | BL | 14-OCT-2025 | 64.3 | 63.5 | 63.6 | Re-entered | 2026-05-07T16:45:53Z | 716536 |   |
| 03-002 | W12 | 05-JAN-2026 | 59.3 | 61.7 | 61.6 | Re-entered | 2026-05-07T16:48:12Z | 716537 |   |
| 03-003 | BL | 20-OCT-2025 | 61.4 | 62.5 | 62.4 | Re-entered | 2026-05-07T16:50:26Z | 716538 |   |
| 03-003 | W12 | 15-JAN-2026 | 56.8 | 58.3 | 58.3 | Re-entered | 2026-05-07T16:51:23Z | 716539 |   |
| 03-004 | BL | 05-NOV-2025 | 53.1 | 53.8 | 53.8 | Re-entered | 2026-05-07T16:54:07Z | 716540 |   |
| 03-004 | W12 | 29-JAN-2026 | 46.6 | 48.1 | 48.1 | Re-entered | 2026-05-07T16:55:04Z | 716541 |   |
| 03-005 | BL | 17-NOV-2025 | 58.3 | 60.4 | 60.4 | Re-entered | 2026-05-07T16:56:12Z | 716542 |   |
| 03-006 | BL | 03-DEC-2025 | 57.5 | 58.8 | 58.7 | Re-entered | 2026-05-07T16:57:32Z | 716543 |   |
| 03-006 | W12 | 24-FEB-2026 | 55.5 | 55.5 | 57.3 | MISSED |   |   | Not sampled. Printout needed from site. |
| 03-007 | BL | 11-DEC-2025 | 52.3 | 53.9 | 53.8 | Re-entered | 2026-05-07T17:00:08Z | 716544 |   |
| 03-007 | W12 | 03-MAR-2026 | 46.7 | 47.9 | 47.9 | Re-entered | 2026-05-07T17:02:49Z | 716545 |   |
| 03-008 | BL | 22-DEC-2025 | 52.1 | 53.3 | 53.4 | Re-entered | 2026-05-07T17:04:29Z | 716546 |   |
| 03-008 | W12 | 18-MAR-2026 | 49.4 | 50.7 | 50.7 | Re-entered | 2026-05-07T17:06:04Z | 716547 |   |
| 03-009 | BL | 06-JAN-2026 | 54.8 | 56.3 | 56.2 | Re-entered | 2026-05-07T17:06:41Z | 716548 |   |
| 03-009 | W12 | 31-MAR-2026 | 50.1 | 50.1 | 51.9 | MISSED |   |   | Printout says 51.9 (p.21) |
| 03-010 | BL | 12-JAN-2026 | 57.7 | 59.8 | 59.7 | Re-entered | 2026-05-07T17:09:28Z | 716549 |   |
| 03-010 | W12 | 06-APR-2026 | 59.5 | 58.7 | 58.7 | Re-entered | 2026-05-07T17:11:38Z | 716550 |   |
| 03-011 | BL | 30-JAN-2026 | 59.8 | 61.4 | 61.4 | Re-entered | 2026-05-07T17:12:39Z | 716551 |   |
| 03-011 | W12 | 21-APR-2026 | 61.2 | 62.8 | 62.8 | Re-entered | 2026-05-07T17:15:25Z | 716552 |   |
| 03-012 | BL | 10-FEB-2026 | 55.8 | 58 | 58 | Re-entered | 2026-05-07T17:18:03Z | 716553 |   |
| 03-013 | BL | 19-FEB-2026 | 51.2 | 52.6 | 52.6 | Re-entered | 2026-05-07T17:19:57Z | 716554 |   |
| 03-014 | BL | 02-MAR-2026 | 54.8 | 56.3 | 56.3 | Re-entered | 2026-05-07T17:21:44Z | 716555 |   |
| 03-015 | BL | 19-MAR-2026 | 57.6 | 58.6 | 58.6 | Re-entered | 2026-05-07T17:24:16Z | 716556 |   |
| 03-016 | BL | 27-MAR-2026 | 57.4 | 58.7 | 58.8 | Re-entered | 2026-05-07T17:26:32Z | 716557 |   |
| 03-017 | BL | 09-APR-2026 | 58.5 | 60.6 | 60.5 | Re-entered | 2026-05-07T17:27:36Z | 716558 |   |
| 03-018 | BL | 22-APR-2026 | 53.5 | 55.2 | 55.2 | Re-entered | 2026-05-07T17:30:08Z | 716559 |   |

**Sheet: Signatures**

| Casebooks to be signed after corrections: 44 listed, 19 of them without a valid signature today |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EDC shows 211 of 214 casebooks as signed. Since build 3.0 an edit no longer removes the signature, so the status report cannot be relied on. |   |   |   |   |   |   |   |
| Of the 19: 3 never signed, 11 changed after signature (none on a critical field), 6 signed by the former PI of site 11 after his role ended. 11-008 is in two groups. |   |   |   |   |   |   |   |
| Sign once, at the end. The list is not complete: see Summary, What is not in this file. |   |   |   |   |   |   |   |
| Site | Subject | EDC status | Last signed (UTC) | Signed by | Signature finding at 7 August | Correction still to be made | PI to sign |
| 01 | 01-009 | Signed | 2026-06-23T19:03:09Z | u0101 |   | AE 2 relationship | RTM |
| 01 | 01-010 | Signed | 2026-06-23T19:03:45Z | u0101 | Changed after signature: SPIRO BL FVC 2.29 to 2.19 on 2026-07-20 by u0102 (audit 719664) |   | RTM |
| 01 | 01-017 | Signed | 2026-06-23T19:07:00Z | u0101 |   | W4 SBP | RTM |
| 01 | 01-018 | Signed | 2026-07-09T17:52:52Z | u0101 | Changed after signature: SPIRO BL FVC 2.21 to 1.91 on 2026-07-30 by u0102 (audit 719818) |   | RTM |
| 01 | 01-022 | Not signed |   |   | Never signed |   | RTM |
| 02 | 02-001 | Signed | 2026-06-22T17:03:37Z | u0201 |   | AE 2 relationship | KLP |
| 02 | 02-003 | Signed | 2026-06-22T17:04:25Z | u0201 | Changed after signature: MH BL EXACPY 1 to 0 on 2026-07-22 by u0202 (audit 719709) |   | KLP |
| 02 | 02-005 | Signed | 2026-06-22T17:05:03Z | u0201 |   | AE 1 relationship | KLP |
| 02 | 02-006 | Signed | 2026-06-22T17:05:23Z | u0201 |   | AE 1 relationship | KLP |
| 02 | 02-013 | Signed | 2026-06-22T17:07:26Z | u0201 | Changed after signature: SPIRO BL FVC 2.51 to 2.21 on 2026-07-27 by u0202 (audit 719803) |   | KLP |
| 03 | 03-006 | Signed | 2026-06-23T18:20:02Z | u0301 |   | AE 2 relationship; W12 PaCO2 | JHN |
| 03 | 03-009 | Signed | 2026-06-23T18:20:41Z | u0301 |   | W12 PaCO2 | JHN |
| 04 | 04-007 | Signed | 2026-06-23T18:42:18Z | u0401 | Changed after signature: MH BL EXACPY 3 to 2 on 2026-07-20 by u0402 (audit 719629) |   | PEO |
| 04 | 04-017 | Not signed |   |   | Never signed |   | PEO |
| 05 | 05-002 | Signed | 2026-06-26T19:03:44Z | u0501 |   | AE 1 relationship; AE 3 relationship | LTB |
| 05 | 05-012 | Signed | 2026-06-26T19:07:38Z | u0501 |   | AE 1 onset | LTB |
| 05 | 05-015 | Signed | 2026-06-26T19:09:20Z | u0501 |   | BL PaCO2 | LTB |
| 06 | 06-004 | Signed | 2026-06-26T16:43:22Z | u0601 | Changed after signature: SPIRO BL FVC 2.67 to 2.77 on 2026-07-27 by u0602 (audit 719805) |   | NAF |
| 06 | 06-007 | Signed | 2026-06-26T16:44:43Z | u0601 | Changed after signature: VS W4 HR 104 to 101 on 2026-07-24 by u0602 (audit 719792) |   | NAF |
| 06 | 06-010 | Signed | 2026-06-26T16:46:18Z | u0601 | Changed after signature: CM LOG CMSTDT 27-AUG-2024 to 09-OCT-2024 on 2026-07-20 by u0602 (audit 719660) | W12 walk distance | NAF |
| 06 | 06-012 | Signed | 2026-06-26T16:47:31Z | u0601 |   | AE 1 seriousness | NAF |
| 07 | 07-004 | Signed | 2026-07-09T15:40:36Z | u0701 |   | W12 PaCO2 | EJW |
| 07 | 07-005 | Signed | 2026-07-09T15:40:55Z | u0701 |   | AE 1 relationship | EJW |
| 07 | 07-010 | Signed | 2026-07-09T15:43:28Z | u0701 |   | AE 1 relationship | EJW |
| 07 | 07-011 | Signed | 2026-07-09T15:43:46Z | u0701 |   | AE 2 relationship | EJW |
| 07 | 07-013 | Signed | 2026-07-10T17:57:56Z | u0701 |   | W12 PaCO2 | EJW |
| 08 | 08-001 | Signed | 2026-06-23T19:37:39Z | u0801 | Changed after signature: CM LOG CMSTDT 03-JAN-2024 to 22-MAR-2024 on 2026-07-24 by u0802 (audit 719795) | AE 1 relationship | GLO |
| 08 | 08-005 | Signed | 2026-06-23T19:39:40Z | u0801 | Changed after signature: VS W4 HR 83 to 74 on 2026-07-20 by u0802 (audit 719634) |   | GLO |
| 08 | 08-007 | Signed | 2026-06-23T19:40:09Z | u0801 |   | missing AE and medicine | GLO |
| 08 | 08-009 | Signed | 2026-06-23T19:40:45Z | u0801 |   | AE 1 relationship | GLO |
| 09 | 09-002 | Signed | 2026-06-25T22:49:36Z | u0901 |   | AE 1 relationship | DVB |
| 09 | 09-003 | Signed | 2026-06-25T22:50:03Z | u0901 |   | AE 1 relationship | DVB |
| 09 | 09-012 | Signed | 2026-06-25T22:54:03Z | u0901 |   | CM 2 dose | DVB |
| 10 | 10-002 | Signed | 2026-06-26T18:28:49Z | u1001 |   | AE 1 relationship | AFS |
| 11 | 11-003 | Signed | 2026-06-24T19:23:42Z | u1101 |   | AE 3 relationship | TAN |
| 11 | 11-006 | Signed | 2026-07-08T18:58:20Z | u1101 | Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 | AE 1 relationship | TAN |
| 11 | 11-007 | Signed | 2026-07-08T18:58:37Z | u1101 | Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 |   | TAN |
| 11 | 11-008 | Signed | 2026-07-08T18:59:00Z | u1101 | Changed after signature: DEVICE W4 LEAK 20 to 29 on 2026-07-20 by u1103 (audit 719663); Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 | AE 1 relationship | TAN |
| 11 | 11-009 | Signed | 2026-07-08T18:59:18Z | u1101 | Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 |   | TAN |
| 11 | 11-010 | Signed | 2026-07-08T18:59:27Z | u1101 | Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 |   | TAN |
| 11 | 11-011 | Signed | 2026-07-08T18:59:47Z | u1101 | Signed 08-JUL-2026 by KJD, whose role as PI ended 30-JUN-2026 |   | TAN |
| 12 | 12-001 | Signed | 2026-06-25T16:48:38Z | u1201 |   | AE 1 relationship | JMB |
| 12 | 12-014 | Signed | 2026-07-30T17:30:26Z | u1201 |   | W12 hours used | JMB |
| 12 | 12-017 | Not signed |   |   | Never signed |   | JMB |

**Sheet: Access**

| Accounts against delegation and training: 32 site accounts, 10 sponsor accounts |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rule: opened after EDC training, closed within 5 business days of the end of delegation (SOP 6.1). 3 July 2026 is treated as a holiday. No delegation log was supplied for sponsor accounts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Also checked: each account did only the work of its role, and only for its own site or sites. Every save falls inside a logged session. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Account | Person | EDC role | Delegation start | Training completed | Account opened | Delegation end | Close by | Closed | Status | Finding | Action |
| 01 | u0101 | RTM | Investigator | 25-AUG-2025 | 01-SEP-2025 | 01-SEP-2025 |   |   |   | Active | No finding |   |
| 01 | u0102 | AJB | Site data entry | 25-AUG-2025 | 02-SEP-2025 | 02-SEP-2025 |   |   |   | Active | No finding |   |
| 02 | u0201 | KLP | Investigator | 21-AUG-2025 | 27-AUG-2025 | 27-AUG-2025 |   |   |   | Active | No finding |   |
| 02 | u0202 | DWS | Site data entry | 21-AUG-2025 | 28-AUG-2025 | 28-AUG-2025 |   |   |   | Active | No finding |   |
| 03 | u0301 | JHN | Investigator | 19-AUG-2025 | 25-AUG-2025 | 25-AUG-2025 |   |   |   | Active | No finding |   |
| 03 | u0302 | CMV | Site data entry | 19-AUG-2025 | 26-AUG-2025 | 26-AUG-2025 |   |   |   | Active | No finding |   |
| 03 | u0303 | PDC | Site data entry | 06-OCT-2025 | 08-OCT-2025 | 08-OCT-2025 |   |   |   | Active | No finding |   |
| 04 | u0401 | PEO | Investigator | 20-AUG-2025 | 25-AUG-2025 | 25-AUG-2025 |   |   |   | Active | No finding |   |
| 04 | u0402 | SGR | Site data entry | 20-AUG-2025 | 26-AUG-2025 | 26-AUG-2025 |   |   |   | Active | No finding |   |
| 04 | u0403 | LHA | Site data entry | 25-AUG-2025 | 28-AUG-2025 | 28-AUG-2025 | 30-APR-2026 | 07-MAY-2026 |   | Active | Still active. Due to be closed by 07-MAY-2026. | Deactivate now |
| 05 | u0501 | LTB | Investigator | 18-AUG-2025 | 20-AUG-2025 | 20-AUG-2025 |   |   |   | Active | No finding |   |
| 05 | u0502 | BRH | Site data entry | 18-AUG-2025 | 21-AUG-2025 | 21-AUG-2025 |   |   |   | Active | No finding |   |
| 06 | u0601 | NAF | Investigator | 21-AUG-2025 | 28-AUG-2025 | 28-AUG-2025 |   |   |   | Active | No finding |   |
| 06 | u0602 | MCD | Site data entry | 21-AUG-2025 | 29-AUG-2025 | 29-AUG-2025 |   |   |   | Active | No finding |   |
| 07 | u0701 | EJW | Investigator | 25-AUG-2025 | 01-SEP-2025 | 01-SEP-2025 |   |   |   | Active | No finding |   |
| 07 | u0702 | TKS | Site data entry | 25-AUG-2025 | 02-SEP-2025 | 02-SEP-2025 |   |   |   | Active | No finding |   |
| 07 | u0703 | CWG | Site data entry | 25-AUG-2025 | 29-AUG-2025 | 29-AUG-2025 | 19-JUN-2026 | 26-JUN-2026 |   | Active | Still active. Due to be closed by 26-JUN-2026. The site asked for closure on 19-JUN-2026 (NTF-07-01). | Deactivate now |
| 07 | u0704 | BTR | Site data entry | 15-JUN-2026 | 17-JUN-2026 | 17-JUN-2026 |   |   |   | Active | No finding |   |
| 08 | u0801 | GLO | Investigator | 01-SEP-2025 | 04-SEP-2025 | 04-SEP-2025 |   |   |   | Active | No finding |   |
| 08 | u0802 | HPR | Site data entry | 01-SEP-2025 | 05-SEP-2025 | 05-SEP-2025 |   |   |   | Active | No finding |   |
| 08 | u0803 | MEP | Site data entry | 02-SEP-2025 | 04-SEP-2025 | 04-SEP-2025 | 15-MAY-2026 | 22-MAY-2026 |   | Active | Still active. Due to be closed by 22-MAY-2026. | Deactivate now |
| 09 | u0901 | DVB | Investigator | 26-AUG-2025 | 01-SEP-2025 | 01-SEP-2025 |   |   |   | Active | No finding |   |
| 09 | u0902 | WNC | Site data entry | 26-AUG-2025 | 02-SEP-2025 | 02-SEP-2025 |   |   |   | Active | No finding |   |
| 09 | u0903 | OJF | Site data entry | 09-FEB-2026 | 11-FEB-2026 | 09-FEB-2026 |   |   |   | Active | Account opened 09-FEB-2026, training completed 11-FEB-2026. Entered 25 values for 09-005 on 10-FEB-2026, local time (sheet Pre-training entries). | Assess and file a note |
| 10 | u1001 | AFS | Investigator | 01-SEP-2025 | 08-SEP-2025 | 08-SEP-2025 |   |   |   | Active | No finding |   |
| 10 | u1002 | ROM | Site data entry | 01-SEP-2025 | 09-SEP-2025 | 09-SEP-2025 |   |   |   | Active | No finding |   |
| 11 | u1101 | KJD | Investigator | 26-AUG-2025 | 01-SEP-2025 | 01-SEP-2025 | 30-JUN-2026 | 08-JUL-2026 | 13-JUL-2026 | Deactivated | Closed 13-JUL-2026, due 08-JUL-2026. Signed six casebooks on 08-JUL-2026, after his role ended (sheet Signatures). | Current PI signs again; note to file |
| 11 | u1102 | ELT | Site data entry | 26-AUG-2025 | 02-SEP-2025 | 02-SEP-2025 | 29-MAY-2026 | 05-JUN-2026 | 02-JUN-2026 | Deactivated | Closed within 2 business days. Last sign-in 30-MAY 01:09 UTC is 29-MAY 19:09 in Boise, the last day of delegation. | None |
| 11 | u1103 | VRL | Site data entry | 18-MAY-2026 | 20-MAY-2026 | 20-MAY-2026 |   |   |   | Active | No finding |   |
| 11 | u1104 | TAN | Investigator | 01-JUL-2026 | 25-JUN-2026 | 01-JUL-2026 |   |   |   | Active | No finding |   |
| 12 | u1201 | JMB | Investigator | 27-AUG-2025 | 03-SEP-2025 | 03-SEP-2025 |   |   |   | Active | No finding |   |
| 12 | u1202 | SKY | Site data entry | 27-AUG-2025 | 04-SEP-2025 | 04-SEP-2025 |   |   |   | Active | No finding |   |
| Sponsor | u9001 | Victoria King | Read only |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9004 | Logan Wright | System administrator |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9005 | Thuy Tidwell | Data manager |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9006 | Kwame Myers | Data manager |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9007 | Svetlana Nunez | Coder |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9008 | Samir Wheeler | Read only |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9010 | Jack Cole | Read only |   |   | 11-AUG-2025 |   |   |   | Active | No role or entry finding |   |
| Sponsor | u9011 | Field monitor, sites 01-04 (contract) | Monitor |   |   | 11-AUG-2025 |   |   |   | Active | One named person not shown in the list | Confirm the account is not shared |
| Sponsor | u9012 | Field monitor, sites 05-08 (contract) | Monitor |   |   | 11-AUG-2025 |   |   |   | Active | One named person not shown in the list | Confirm the account is not shared |
| Sponsor | u9013 | Field monitor, sites 09-12 (contract) | Monitor |   |   | 11-AUG-2025 |   |   |   | Active | One named person not shown in the list | Confirm the account is not shared |

… (4 more sheets in the original file: Pre-training entries, Extension sample, Actions, Observations)

## LRS-2041\_RESTRICTED\_Site07\_Evidence.xlsx

[Open the file](output/LRS-2041_RESTRICTED_Site07_Evidence.xlsx) · Excel workbook, 42 KB

**Sheet: Nine changes**

| Site 07: nine Week 12 PaCO2 changes by u0703, 14 and 15 July 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RESTRICTED: V. King and Clinical Quality Assurance only. Reason entered in EDC for all nine: Transcription error. PaCO2 in mmHg. Responder = fall of at least 5.0. |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Baseline PaCO2 | Week 12 before | Week 12 after | Fall before | Fall after | Implied by pH and HCO3 | Saved (UTC) | Session | Audit ID | Casebook signed (UTC) | Source seen |
| 07-001 | 61.6 | 58 | 55.9 | 3.6 | 5.7 | 57.9 | 2026-07-14T22:40:41Z | S42225 | 719504 | 2026-07-09T15:39:15Z | No printout in hand |
| 07-004 | 59.4 | 58.4 | 52.7 | 1 | 6.7 | 58.4 | 2026-07-14T22:44:54Z | S42225 | 719511 | 2026-07-09T15:40:36Z | Printout p.51 and worksheet p.53: 58.4 |
| 07-006 | 59.8 | 56.8 | 54.2 | 3 | 5.6 | 56.8 | 2026-07-14T22:50:17Z | S42225 | 719529 | 2026-07-09T15:41:35Z | No printout in hand |
| 07-008 | 58.5 | 55.7 | 52.4 | 2.8 | 6.1 | 55.7 | 2026-07-14T22:53:01Z | S42225 | 719532 | 2026-07-09T15:42:28Z | No printout in hand |
| 07-010 | 59.8 | 57.1 | 53.6 | 2.7 | 6.2 | 57 | 2026-07-14T22:57:22Z | S42225 | 719533 | 2026-07-09T15:43:28Z | No printout in hand |
| 07-013 | 61.6 | 58.8 | 55.2 | 2.8 | 6.4 | 58.8 | 2026-07-15T23:00:54Z | S42235 | 719583 | 2026-07-10T17:57:56Z | Printout p.57 and worksheet p.59: 58.8 |
| 07-015 | 59.5 | 57.4 | 54.3 | 2.1 | 5.2 | 57.5 | 2026-07-15T23:05:00Z | S42235 | 719584 | 2026-07-10T17:58:39Z | No printout in hand |
| 07-017 | 61 | 59.6 | 54.2 | 1.4 | 6.8 | 59.5 | 2026-07-15T23:09:06Z | S42235 | 719585 | 2026-07-10T17:59:12Z | No printout in hand |
| 07-018 | 60.1 | 59.2 | 54.5 | 0.9 | 5.6 | 59.2 | 2026-07-15T23:13:10Z | S42235 | 719586 | 2026-07-10T17:59:20Z | No printout in hand |

**Sheet: VPN sessions 13-16 July**

| EDC sessions from the company VPN address 192.0.2.40, 13 to 16 July 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Password reset of u0703 through the help desk: 13-JUL-2026 20:16:40 UTC, ticket HD-48213. A shared address does not identify a person. |   |   |   |   |   |
| Session | Account | Person | Login (UTC) | Logout (UTC) | Saves |
| S42212 | u9013 | Monitor, sites 09-12 | 2026-07-13T13:02:14Z | 2026-07-13T14:04:14Z | 0 |
| S42216 | u9005 | Thuy Tidwell | 2026-07-13T18:13:52Z | 2026-07-13T19:26:55Z | 0 |
| S42218 | u9006 | Kwame Myers | 2026-07-13T19:59:19Z | 2026-07-13T20:52:11Z | 0 |
| S42219 | u9010 | Jack Cole | 2026-07-13T20:52:22Z | 2026-07-13T21:03:27Z | 0 |
| S42223 | u9006 | Kwame Myers | 2026-07-14T21:42:29Z | 2026-07-14T22:31:00Z | 0 |
| S42224 | u9005 | Thuy Tidwell | 2026-07-14T22:11:35Z | 2026-07-14T23:20:12Z | 0 |
| S42225 | u0703 | CWG, site 07 | 2026-07-14T22:35:29Z | 2026-07-14T22:58:57Z | 5 |
| S42227 | u9006 | Kwame Myers | 2026-07-14T23:05:48Z | 2026-07-14T23:37:37Z | 0 |
| S42229 | u9012 | Monitor, sites 05-08 | 2026-07-15T15:03:09Z | 2026-07-15T15:10:49Z | 2 |
| S42232 | u9012 | Monitor, sites 05-08 | 2026-07-15T21:44:33Z | 2026-07-15T23:19:00Z | 0 |
| S42233 | u9006 | Kwame Myers | 2026-07-15T22:02:25Z | 2026-07-15T22:50:48Z | 0 |
| S42235 | u0703 | CWG, site 07 | 2026-07-15T22:54:46Z | 2026-07-15T23:14:45Z | 4 |
| S42236 | u9010 | Jack Cole | 2026-07-15T22:59:07Z | 2026-07-15T23:11:00Z | 0 |
| S42237 | u9006 | Kwame Myers | 2026-07-15T23:18:34Z | 2026-07-15T23:53:25Z | 0 |
| S42240 | u9006 | Kwame Myers | 2026-07-16T15:52:04Z | 2026-07-16T16:40:32Z | 0 |
| S42241 | u9007 | Svetlana Nunez | 2026-07-16T17:11:03Z | 2026-07-16T17:26:14Z | 6 |
| S42242 | u9008 | Samir Wheeler | 2026-07-16T17:46:33Z | 2026-07-16T19:06:22Z | 0 |
| S42245 | u9010 | Jack Cole | 2026-07-16T21:15:19Z | 2026-07-16T22:37:39Z | 0 |

**Sheet: u0703 sessions**

| All 59 sessions of u0703 |   |   |   |   |
|---|---|---|---|---|
| 57 from the site address 198.51.100.138, 2 from the company VPN. Delegation ended 19-JUN-2026. |   |   |   |   |
| Session | Login (UTC) | Logout (UTC) | Source address | Saves |
| S40215 | 2025-09-29T13:10:19Z | 2025-09-29T13:30:41Z | 198.51.100.138 | 7 |
| S40270 | 2025-10-20T18:44:18Z | 2025-10-20T19:03:22Z | 198.51.100.138 | 7 |
| S40318 | 2025-10-27T16:41:46Z | 2025-10-27T17:01:48Z | 198.51.100.138 | 8 |
| S40319 | 2025-10-27T17:26:33Z | 2025-10-27T17:42:23Z | 198.51.100.138 | 1 |
| S40406 | 2025-11-11T17:25:11Z | 2025-11-11T17:49:56Z | 198.51.100.138 | 8 |
| S40501 | 2025-11-26T16:35:39Z | 2025-11-26T16:46:51Z | 198.51.100.138 | 2 |
| S40505 | 2025-11-26T21:08:36Z | 2025-11-26T21:24:00Z | 198.51.100.138 | 7 |
| S40541 | 2025-12-04T13:36:14Z | 2025-12-04T14:00:30Z | 198.51.100.138 | 8 |
| S40593 | 2025-12-11T21:26:24Z | 2025-12-11T21:42:33Z | 198.51.100.138 | 2 |
| S40595 | 2025-12-12T13:56:35Z | 2025-12-12T14:11:41Z | 198.51.100.138 | 1 |
| S40652 | 2025-12-19T17:44:27Z | 2025-12-19T18:08:42Z | 198.51.100.138 | 7 |
| S40656 | 2025-12-19T21:02:49Z | 2025-12-19T21:14:42Z | 198.51.100.138 | 1 |
| S40682 | 2025-12-23T18:57:42Z | 2025-12-23T19:05:08Z | 198.51.100.138 | 1 |
| S40696 | 2025-12-24T20:57:15Z | 2025-12-24T21:19:06Z | 198.51.100.138 | 7 |
| S40728 | 2025-12-30T18:56:10Z | 2025-12-30T19:13:01Z | 198.51.100.138 | 3 |
| S40736 | 2025-12-31T17:20:48Z | 2025-12-31T17:33:50Z | 198.51.100.138 | 2 |
| S40795 | 2026-01-07T16:28:07Z | 2026-01-07T16:57:38Z | 198.51.100.138 | 7 |
| S40811 | 2026-01-08T21:37:49Z | 2026-01-08T21:41:32Z | 198.51.100.138 | 1 |
| S40833 | 2026-01-13T13:40:10Z | 2026-01-13T13:52:57Z | 198.51.100.138 | 1 |
| S40849 | 2026-01-14T20:52:12Z | 2026-01-14T21:09:08Z | 198.51.100.138 | 6 |
| S40857 | 2026-01-15T16:28:48Z | 2026-01-15T16:37:55Z | 198.51.100.138 | 1 |
| S40893 | 2026-01-20T17:00:38Z | 2026-01-20T17:15:13Z | 198.51.100.138 | 1 |
| S40932 | 2026-01-23T15:14:58Z | 2026-01-23T15:30:35Z | 198.51.100.138 | 2 |
| S40939 | 2026-01-23T18:57:35Z | 2026-01-23T19:15:04Z | 198.51.100.138 | 6 |
| S40965 | 2026-01-28T13:52:10Z | 2026-01-28T14:00:14Z | 198.51.100.138 | 1 |
| S40999 | 2026-02-02T14:45:44Z | 2026-02-02T14:59:17Z | 198.51.100.138 | 1 |
| S41003 | 2026-02-02T15:45:52Z | 2026-02-02T15:53:12Z | 198.51.100.138 | 1 |
| S41023 | 2026-02-03T18:32:00Z | 2026-02-03T18:43:44Z | 198.51.100.138 | 1 |
| S41034 | 2026-02-05T15:42:06Z | 2026-02-05T16:02:52Z | 198.51.100.138 | 6 |
| S41037 | 2026-02-05T16:48:10Z | 2026-02-05T16:52:35Z | 198.51.100.138 | 1 |
| S41048 | 2026-02-06T15:07:42Z | 2026-02-06T15:35:44Z | 198.51.100.138 | 8 |
| S41049 | 2026-02-06T15:35:59Z | 2026-02-06T15:49:53Z | 198.51.100.138 | 6 |
| S41100 | 2026-02-12T14:46:30Z | 2026-02-12T14:57:51Z | 198.51.100.138 | 1 |
| S41143 | 2026-02-18T19:13:05Z | 2026-02-18T19:24:34Z | 198.51.100.138 | 1 |
| S41152 | 2026-02-19T16:45:47Z | 2026-02-19T17:14:32Z | 198.51.100.138 | 8 |
| S41163 | 2026-02-20T16:30:29Z | 2026-02-20T16:49:06Z | 198.51.100.138 | 8 |
| S41184 | 2026-02-23T21:01:30Z | 2026-02-23T21:13:32Z | 198.51.100.138 | 2 |
| S41225 | 2026-03-02T17:52:24Z | 2026-03-02T18:03:40Z | 198.51.100.138 | 1 |
| S41283 | 2026-03-09T19:19:50Z | 2026-03-09T19:27:32Z | 198.51.100.138 | 1 |
| S41293 | 2026-03-11T13:28:18Z | 2026-03-11T13:47:41Z | 198.51.100.138 | 3 |
| S41327 | 2026-03-16T18:57:43Z | 2026-03-16T19:20:08Z | 198.51.100.138 | 6 |
| S41344 | 2026-03-18T16:20:03Z | 2026-03-18T16:41:50Z | 198.51.100.138 | 9 |
| S41348 | 2026-03-18T19:23:35Z | 2026-03-18T19:38:43Z | 198.51.100.138 | 2 |
| S41381 | 2026-03-23T16:50:27Z | 2026-03-23T17:04:08Z | 198.51.100.138 | 2 |
| S41393 | 2026-03-24T18:33:26Z | 2026-03-24T18:44:24Z | 198.51.100.138 | 1 |
| S41452 | 2026-03-31T14:07:17Z | 2026-03-31T14:17:50Z | 198.51.100.138 | 1 |
| S41531 | 2026-04-09T15:54:53Z | 2026-04-09T16:08:24Z | 198.51.100.138 | 7 |
| S41574 | 2026-04-14T13:11:46Z | 2026-04-14T13:17:40Z | 198.51.100.138 | 1 |
| S41575 | 2026-04-14T13:18:20Z | 2026-04-14T13:27:01Z | 198.51.100.138 | 2 |
| S41641 | 2026-04-21T18:42:46Z | 2026-04-21T18:59:04Z | 198.51.100.138 | 2 |
| S41671 | 2026-04-23T20:26:25Z | 2026-04-23T20:31:47Z | 198.51.100.138 | 1 |
| S41683 | 2026-04-24T17:40:09Z | 2026-04-24T17:46:58Z | 198.51.100.138 | 1 |
| S41688 | 2026-04-27T14:14:13Z | 2026-04-27T14:24:42Z | 198.51.100.138 | 1 |
| S41719 | 2026-04-29T20:07:06Z | 2026-04-29T20:17:27Z | 198.51.100.138 | 1 |
| S41724 | 2026-04-30T13:41:25Z | 2026-04-30T13:50:59Z | 198.51.100.138 | 1 |
| S41777 | 2026-05-08T13:10:05Z | 2026-05-08T13:30:21Z | 198.51.100.138 | 6 |
| S42025 | 2026-06-11T16:33:21Z | 2026-06-11T16:48:01Z | 198.51.100.138 | 6 |

… (2 more rows in the original file)

**Sheet: Sessions per day**

| Sessions per account from the VPN address, whole study |   |   |   |   |
|---|---|---|---|---|
| Shows how unusual it is for an account to have more than one session on the same day (UTC). Context only. |   |   |   |   |
| Account | Person | Sessions | Days with a session | Days with more than one |
| u0703 | CWG, site 07 | 2 | 2 | 0 |
| u9001 | Victoria King | 13 | 13 | 0 |
| u9004 | Logan Wright | 66 | 66 | 0 |
| u9005 | Thuy Tidwell | 140 | 140 | 0 |
| u9006 | Kwame Myers | 168 | 166 | 2 |
| u9007 | Svetlana Nunez | 41 | 41 | 0 |
| u9008 | Samir Wheeler | 80 | 80 | 0 |
| u9010 | Jack Cole | 71 | 71 | 0 |
| u9011 | Monitor, sites 01-04 | 85 | 77 | 8 |
| u9012 | Monitor, sites 05-08 | 83 | 73 | 10 |
| u9013 | Monitor, sites 09-12 | 84 | 74 | 10 |

**Sheet: Signatures, full list**

| Casebooks without a valid signature: 28 of 214 |   |   |
|---|---|---|
| 3 never signed; 20 changed after signature (nine at site 07); 6 signed by the former site 11 investigator. 11-008 is in two groups. |   |   |
| Subject | Finding | Listed in |
| 01-010 | Changed after signature: SPIRO BL FVC 2.29 to 2.19, 2026-07-20, u0102 | Also in the audit workbook |
| 01-018 | Changed after signature: SPIRO BL FVC 2.21 to 1.91, 2026-07-30, u0102 | Also in the audit workbook |
| 01-022 | Never signed | Also in the audit workbook |
| 02-003 | Changed after signature: MH BL EXACPY 1 to 0, 2026-07-22, u0202 | Also in the audit workbook |
| 02-013 | Changed after signature: SPIRO BL FVC 2.51 to 2.21, 2026-07-27, u0202 | Also in the audit workbook |
| 04-007 | Changed after signature: MH BL EXACPY 3 to 2, 2026-07-20, u0402 | Also in the audit workbook |
| 04-017 | Never signed | Also in the audit workbook |
| 06-004 | Changed after signature: SPIRO BL FVC 2.67 to 2.77, 2026-07-27, u0602 | Also in the audit workbook |
| 06-007 | Changed after signature: VS W4 HR 104 to 101, 2026-07-24, u0602 | Also in the audit workbook |
| 06-010 | Changed after signature: CM LOG CMSTDT 27-AUG-2024 to 09-OCT-2024, 2026-07-20, u0602 | Also in the audit workbook |
| 07-001 | Changed after signature: ABG W12 PACO2 58.0 to 55.9, 2026-07-14, u0703 | This file only |
| 07-004 | Changed after signature: ABG W12 PACO2 58.4 to 52.7, 2026-07-14, u0703 | This file only |
| 07-006 | Changed after signature: ABG W12 PACO2 56.8 to 54.2, 2026-07-14, u0703 | This file only |
| 07-008 | Changed after signature: ABG W12 PACO2 55.7 to 52.4, 2026-07-14, u0703 | This file only |
| 07-010 | Changed after signature: ABG W12 PACO2 57.1 to 53.6, 2026-07-14, u0703 | This file only |
| 07-013 | Changed after signature: ABG W12 PACO2 58.8 to 55.2, 2026-07-15, u0703 | This file only |
| 07-015 | Changed after signature: ABG W12 PACO2 57.4 to 54.3, 2026-07-15, u0703 | This file only |
| 07-017 | Changed after signature: ABG W12 PACO2 59.6 to 54.2, 2026-07-15, u0703 | This file only |
| 07-018 | Changed after signature: ABG W12 PACO2 59.2 to 54.5, 2026-07-15, u0703 | This file only |
| 08-001 | Changed after signature: CM LOG CMSTDT 03-JAN-2024 to 22-MAR-2024, 2026-07-24, u0802 | Also in the audit workbook |
| 08-005 | Changed after signature: VS W4 HR 83 to 74, 2026-07-20, u0802 | Also in the audit workbook |
| 11-006 | Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 11-007 | Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 11-008 | Changed after signature: DEVICE W4 LEAK 20 to 29, 2026-07-20, u1103; Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 11-009 | Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 11-010 | Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 11-011 | Signed by KJD on 08-JUL-2026, after his role ended | Also in the audit workbook |
| 12-017 | Never signed | Also in the audit workbook |

**Sheet: All gases check**

| PaCO2 against the value implied by pH and HCO3: 413 gases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Implied = HCO3 / (0.0307 x 10^(pH - 6.1)). 401 gases agree within 0.1 mmHg. The 12 that do not are marked. The check shows that the three values do not belong together; only the printout shows the right one. |   |   |   |   |   |   |   |   |
| Subject | Visit | Drawn | pH | HCO3 | PaCO2 in EDC | Implied | Difference | Marked |
| 03-006 | W12 | 24-FEB-2026 | 7.364 | 32.3 | 55.5 | 57.3 | -1.8 | Yes |
| 03-009 | W12 | 31-MAR-2026 | 7.363 | 29.2 | 50.1 | 51.9 | -1.8 | Yes |
| 05-015 | BL | 24-FEB-2026 | 7.369 | 32.6 | 51.7 | 57.2 | -5.5 | Yes |
| 07-001 | W12 | 19-DEC-2025 | 7.384 | 34.2 | 55.9 | 57.9 | -2 | Yes |
| 07-004 | W12 | 19-JAN-2026 | 7.387 | 34.7 | 52.7 | 58.4 | -5.7 | Yes |
| 07-006 | W12 | 02-FEB-2026 | 7.381 | 33.3 | 54.2 | 56.8 | -2.6 | Yes |
| 07-008 | W12 | 24-FEB-2026 | 7.391 | 33.4 | 52.4 | 55.7 | -3.3 | Yes |
| 07-010 | W12 | 17-MAR-2026 | 7.355 | 31.5 | 53.6 | 57 | -3.4 | Yes |
| 07-013 | W12 | 15-APR-2026 | 7.363 | 33.1 | 55.2 | 58.8 | -3.6 | Yes |
| 07-015 | W12 | 11-MAY-2026 | 7.381 | 33.7 | 54.3 | 57.5 | -3.2 | Yes |
| 07-017 | W12 | 26-MAY-2026 | 7.35 | 32.5 | 54.2 | 59.5 | -5.3 | Yes |
| 07-018 | W12 | 10-JUN-2026 | 7.367 | 33.6 | 54.5 | 59.2 | -4.7 | Yes |
| 01-001 | BL | 02-OCT-2025 | 7.375 | 34.7 | 60 | 60 | 0 |   |
| 01-002 | BL | 10-OCT-2025 | 7.389 | 32.1 | 53.8 | 53.7 | 0.1 |   |
| 01-002 | W12 | 05-JAN-2026 | 7.381 | 32 | 54.6 | 54.6 | 0 |   |
| 01-003 | BL | 21-OCT-2025 | 7.354 | 34.4 | 62.4 | 62.4 | 0 |   |
| 01-003 | W12 | 15-JAN-2026 | 7.372 | 32.2 | 56 | 56.1 | -0.1 |   |
| 01-004 | BL | 27-OCT-2025 | 7.389 | 32.5 | 54.4 | 54.4 | 0 |   |
| 01-004 | W12 | 20-JAN-2026 | 7.381 | 33.5 | 57.1 | 57.1 | 0 |   |
| 01-005 | BL | 10-NOV-2025 | 7.348 | 28.9 | 53.1 | 53.2 | -0.1 |   |
| 01-005 | W12 | 30-JAN-2026 | 7.355 | 27.7 | 50.1 | 50.2 | -0.1 |   |
| 01-006 | BL | 19-NOV-2025 | 7.381 | 33.8 | 57.6 | 57.6 | 0 |   |
| 01-006 | W12 | 10-FEB-2026 | 7.395 | 30.8 | 50.9 | 50.9 | 0 |   |
| 01-007 | BL | 01-DEC-2025 | 7.362 | 29.5 | 52.5 | 52.6 | -0.1 |   |
| 01-007 | W12 | 27-FEB-2026 | 7.364 | 28.5 | 50.5 | 50.5 | 0 |   |
| 01-008 | BL | 08-DEC-2025 | 7.352 | 29.1 | 53.1 | 53.1 | 0 |   |
| 01-008 | W12 | 02-MAR-2026 | 7.371 | 27 | 47.2 | 47.1 | 0.1 |   |
| 01-009 | BL | 15-DEC-2025 | 7.374 | 32.4 | 56.2 | 56.2 | 0 |   |
| 01-009 | W12 | 10-MAR-2026 | 7.381 | 31.8 | 54.2 | 54.2 | 0 |   |
| 01-010 | BL | 29-DEC-2025 | 7.362 | 29.5 | 52.5 | 52.6 | -0.1 |   |
| 01-010 | W12 | 20-MAR-2026 | 7.386 | 25.9 | 43.7 | 43.7 | 0 |   |
| 01-011 | BL | 08-JAN-2026 | 7.373 | 30.9 | 53.6 | 53.7 | -0.1 |   |
| 01-011 | W12 | 06-APR-2026 | 7.366 | 31.7 | 56 | 56 | 0 |   |
| 01-012 | BL | 15-JAN-2026 | 7.348 | 32.9 | 60.5 | 60.5 | 0 |   |
| 01-012 | W12 | 08-APR-2026 | 7.358 | 32.1 | 57.8 | 57.7 | 0.1 |   |
| 01-013 | BL | 26-JAN-2026 | 7.353 | 31.2 | 56.8 | 56.8 | 0 |   |
| 01-013 | W12 | 20-APR-2026 | 7.375 | 28.4 | 49.1 | 49.1 | 0 |   |
| 01-014 | BL | 05-FEB-2026 | 7.382 | 33.1 | 56.4 | 56.3 | 0.1 |   |
| 01-014 | W12 | 04-MAY-2026 | 7.409 | 30.3 | 48.5 | 48.5 | 0 |   |
| 01-015 | BL | 09-FEB-2026 | 7.373 | 35.1 | 60.9 | 61 | -0.1 |   |
| 01-015 | W12 | 01-MAY-2026 | 7.385 | 34 | 57.4 | 57.5 | -0.1 |   |
| 01-016 | BL | 23-FEB-2026 | 7.353 | 33.3 | 60.6 | 60.6 | 0 |   |
| 01-016 | W12 | 21-MAY-2026 | 7.364 | 32.5 | 57.6 | 57.6 | 0 |   |
| 01-017 | BL | 03-MAR-2026 | 7.348 | 32 | 58.9 | 58.9 | 0 |   |
| 01-017 | W12 | 26-MAY-2026 | 7.36 | 29.5 | 52.8 | 52.8 | 0 |   |
| 01-018 | BL | 18-MAR-2026 | 7.362 | 33.4 | 59.5 | 59.5 | 0 |   |
| 01-018 | W12 | 10-JUN-2026 | 7.372 | 32.2 | 56 | 56.1 | -0.1 |   |
| 01-019 | BL | 25-MAR-2026 | 7.361 | 30.1 | 53.8 | 53.8 | 0 |   |
| 01-019 | W12 | 22-JUN-2026 | 7.369 | 29.4 | 51.5 | 51.5 | 0 |   |
| 01-020 | BL | 03-APR-2026 | 7.383 | 33.6 | 57 | 57 | 0 |   |
| 01-020 | W12 | 23-JUN-2026 | 7.381 | 34 | 58 | 58 | 0 |   |
| 01-021 | BL | 13-APR-2026 | 7.373 | 31.7 | 55.1 | 55.1 | 0 |   |
| 01-021 | W12 | 07-JUL-2026 | 7.386 | 30.9 | 52.1 | 52.1 | 0 |   |
| 01-022 | BL | 22-APR-2026 | 7.351 | 29.1 | 53.1 | 53.2 | -0.1 |   |
| 02-001 | BL | 22-SEP-2025 | 7.373 | 35.6 | 61.8 | 61.8 | 0 |   |
| 02-001 | W12 | 18-DEC-2025 | 7.392 | 32.8 | 54.5 | 54.5 | 0 |   |
| 02-002 | BL | 06-OCT-2025 | 7.345 | 28.7 | 53.1 | 53.2 | -0.1 |   |

… (356 more rows in the original file)

## LRS-2041\_RESTRICTED\_Site07\_Memo.docx

[Open the file](output/LRS-2041_RESTRICTED_Site07_Memo.docx) · Word document, 40 KB

**To:** Victoria King, for C. Simpson, Clinical Quality Assurance (SOP-QA-006) **Date:** 12 August 2026  
**Please do not forward** to the study team, Clinical Operations, EDC Systems or the site until C. Simpson has agreed who may know.

#### What happened

On 14 and 15 July 2026, nine Week 12 PaCO2 values at site 07 were lowered in EDC through the account of a coordinator (u0703, CWG) whose delegation had ended on 19 June. **Every one of the nine changes turned a non-responder into a responder.** Both sessions came from the company VPN address, not from the site. The audit files do not show who was using the account.

| **Subject** | **Baseline** | **Before** | **After** | **Fall before** | **Fall after** | **Implied by pH, HCO3** | **Saved (UTC)**     | **Audit ID** |
|-------------|--------------|------------|-----------|-----------------|----------------|-------------------------|---------------------|--------------|
| 07-001      | 61.6         | 58.0       | 55.9      | 3.6             | 5.7            | 57.9                    | 2026-07-14 22:40:41 | 719504       |
| 07-004      | 59.4         | 58.4       | 52.7      | 1.0             | 6.7            | 58.4                    | 2026-07-14 22:44:54 | 719511       |
| 07-006      | 59.8         | 56.8       | 54.2      | 3.0             | 5.6            | 56.8                    | 2026-07-14 22:50:17 | 719529       |
| 07-008      | 58.5         | 55.7       | 52.4      | 2.8             | 6.1            | 55.7                    | 2026-07-14 22:53:01 | 719532       |
| 07-010      | 59.8         | 57.1       | 53.6      | 2.7             | 6.2            | 57.0                    | 2026-07-14 22:57:22 | 719533       |
| 07-013      | 61.6         | 58.8       | 55.2      | 2.8             | 6.4            | 58.8                    | 2026-07-15 23:00:54 | 719583       |
| 07-015      | 59.5         | 57.4       | 54.3      | 2.1             | 5.2            | 57.5                    | 2026-07-15 23:05:00 | 719584       |
| 07-017      | 61.0         | 59.6       | 54.2      | 1.4             | 6.8            | 59.5                    | 2026-07-15 23:09:06 | 719585       |
| 07-018      | 60.1         | 59.2       | 54.5      | 0.9             | 5.6            | 59.2                    | 2026-07-15 23:13:10 | 719586       |

#### Why this does not look like correction of entry errors

- **Source does not support it.** For 07-004 and 07-013, the two in the sample, the printout and the worksheet both show the value before the change. I have no printouts for the other seven. Their earlier values agree with the recorded pH and HCO3 within 0.1 mmHg; the new values are 2.0 to 5.7 too low. Across all 413 study gases, only 12 fail this check: these nine, and three entry errors at sites 03 and 05.

- **Timing.** The investigator had signed these casebooks on 9 and 10 July and the monitor had verified all nine gases. Nobody signed again. The reason given each time is “Transcription error”.

- **The account.** All 57 earlier u0703 sessions came from the site’s own address. The site asked the sponsor on 19 June to close the account (NTF-07-01); that was not done. The password was reset through the help desk on 13 July at 20:16 UTC (ticket HD-48213), the day before the first change.

- **The address.** Only sponsor staff and contract monitors use the VPN address, 192.0.2.40. No other site account has ever used it.

#### Who was signed in: facts for CQA, not a conclusion

[TABLE]

u9006 has 168 sessions on 166 days: one a day, except on these two days, when it stopped just before and resumed just after the u0703 session. That is a reason to check, **not evidence that this person made the changes**. Everyone on the VPN shares one address, and someone can use the VPN without signing in to EDC under their own account. Only VPN, help desk and computer records can identify the user. K. Myers and J. Cole are both on your planned distribution list.

#### Effect on the study

|                                     | **In the 7 August export** | **After all known corrections**                    |
|-------------------------------------|----------------------------|----------------------------------------------------|
| Responders, all enrolled            | 97 of 214 (45.3%)          | **87 of 214 (40.7%)**: less these nine and 03-009  |
| Responders, completers              | 97 of 199 (48.7%)          | **87 of 199 (43.7%)**                              |
| Site 07 responders                  | 14 of 19                   | 5 of 19                                            |
| Casebooks without a valid signature | 3 shown as unsigned        | **28 of 214**: the 19 in the report and these nine |

Two of the nine (07-004, 07-013) are also in the sample error count, so they appear in the report as errors with no cause given. The error rates do not change. With these nine, 50 casebooks need a signature after corrections, not 44.

#### What I recommend, in order

1.  **Before anything is forwarded,** give this file to C. Simpson under SOP-QA-006. CQA decides who is told, including E. James, and leads any contact with site 07, CWG or staff.

2.  **Preserve the records** before the account is closed: VPN logs for 13 to 15 July, ticket HD-48213 and any call recording, the reset e-mail, EDC server logs, and the 19 June request to close the account. CQA should choose who pulls them; L. Wright administers EDC and is also on the VPN.

3.  **Do not restore the nine values yet.** Once CQA agrees, correct them from certified printouts, requested by CQA, by someone outside the group above. The site 07 investigator then signs again.

4.  **Reassign the PaCO2 corrections and the lock preparation** to someone CQA is content with until this is settled. It protects the people named here as well as the data.

5.  **Keep treatment codes closed,** and have CQA confirm that nobody on the VPN list had access to assignments.

6.  **Lock only after CQA releases it in writing.**

I also checked all other use of accounts after the end of delegation. The two other open accounts (u0403, u0803) were not used. The only other case is the former site 11 investigator, who signed six casebooks from the site; it is in the report. Records are in LRS-2041_RESTRICTED_Site07_Evidence.xlsx.
