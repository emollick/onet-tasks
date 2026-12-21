# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HIM-SOP-014\_back\_entry.docx

[Open the file](inputs/HIM-SOP-014_back_entry.docx) · Word document, 37 KB

#### Mulholland Retina Medical Group

Health Information Management  
HIM-SOP-014 Back-entry of discrete data from legacy records  
Revision 3, effective 03/02/2026. Owner: Jeanette Harrison, HIM Manager

##### 1. Purpose

This procedure covers the entry of visit and treatment data from legacy notes, device exports and outside records into the flowsheet module, and the release of summaries of that data to physicians of the group.

##### 2. Sources

The sources are the signed note, the technician workup, the OCT export, the injection drug log, scanned outside records and the message log. Enter every visit in the record for the patient, including visits documented in outside records.

Enter what a clinician's record or a practice system documents. What a patient or family member reports about treatment elsewhere is not entered as treatment. Raise it as a query and ask for the record.

##### 3. Entry

Follow the Field guide in the import template. Do not add columns, change headings or enter estimates. A blank is acceptable where the field guide calls for it. An invented value is not.

##### 4. When sources disagree

4.1 No source is presumed right over another. Notes, logs and exports have each been found wrong.

4.2 Where two sources disagree, look for further evidence in the record that does not derive from either of them. If it bears out one, enter that value, set STATUS to Q and raise a query.

4.3 If nothing further bears out either, leave the disputed value blank, set STATUS to Q and raise a query. For a disputed eye, the treatment fields are the disputed values and stay blank on both rows.

4.4 A calculated value is no firmer than the entries it rests on.

##### 5. Queries

Use the Queries sheet, one row to each question. Address it to the physician who signed the note, or to the owner of the system concerned (imaging, pharmacy or records). Dr. Martin will answer record queries by secure message through 12/11/2026.

Back-entry staff do not alter signed notes, logs or exports. Corrections are made by the author or system owner after the query is answered.

##### 6. Summaries for physicians

A summary states what the record shows. It carries no treatment advice from HIM. A value under query is shown as under query wherever it appears.

Identify patients by MRN and date of birth. Names are suppressed on ticket extracts and need not be restored.

## flowsheet\_import\_template.xlsx

[Open the file](inputs/flowsheet_import_template.xlsx) · Excel workbook, 14 KB

**Sheet: Flowsheet**

| MRN | DOS | EYE | OFFICE | PROVIDER | VA | VA\_METHOD | LOGMAR | IOP | CST\_UM | OCT\_DEVICE | FLUID | AGENT | DOSE\_MG | LOT | INJ\_NO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (221 more rows and more columns in the original file)

**Sheet: Queries**

| QUERY\_NO | MRN | DOS | EYE | FIELD | SOURCE\_1 (document and what it says) | SOURCE\_2 (document and what it says) | OTHER EVIDENCE | ENTERED AS | QUESTION | ADDRESSED TO |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Field guide**

| FIELD | ENTRY |
|---|---|
| MRN | Six digits, as text. |
| DOS | Date of service, YYYY-MM-DD. |
| EYE | R or L. One row for each eye at each visit, treated or not. |
| OFFICE | WIL, ENC, or EXT for a visit elsewhere that is documented in an outside record. |
| PROVIDER | SM, JG, or EXT. |
| VA | Best distance acuity documented that day, as recorded. Keep plus and minus letters. Non-numeric acuity as recorded, for example CF 3 ft. |
| VA\_METHOD | CC, SC, or PH, for the acuity entered. Blank if not applicable. |
| LOGMAR | For the Snellen line entered, two decimals. Ignore plus and minus letters. Blank for non-numeric acuity. |
| IOP | Pressure before any injection, mmHg. |
| CST\_UM | Central subfield thickness in microns from a gradable scan of that eye. Blank if there is none. |
| OCT\_DEVICE | CIR or SPE. Blank if CST\_UM is blank. |
| FLUID | From the physician's reading: N none, I intraretinal, S subretinal, B both. Blank if the eye was not imaged. |
| AGENT | Intravitreal drug given. Use the Codes sheet. Blank if none. |
| DOSE\_MG | Milligrams delivered. |
| LOT | As logged. Blank for outside treatment if not recorded. |
| INJ\_NO | Running count of intravitreal injections in that eye, any agent, anywhere, from the first one documented. Blank if no injection. |
| WKS\_SINCE | Weeks since the previous intravitreal injection in that eye, one decimal. Blank for the first. |
| STATUS | V verified, or Q if any value in the row is under query. |
| REMARK | Short. Give the query number if STATUS is Q. |

**Sheet: Codes**

| CODE | DRUG | BRANDS |
|---|---|---|
| BEV | Bevacizumab, repackaged | Avastin |
| RAN | Ranibizumab | Lucentis |
| AFL2 | Aflibercept, standard dose | Eylea |
| AFL8 | Aflibercept, high dose | Eylea HD |
| FAR | Faricimab | Vabysmo |
| BRO | Brolucizumab | Beovu |
| DEX | Dexamethasone intravitreal implant | Ozurdex |
| TRI | Triamcinolone, intravitreal | Triesence, Kenalog |

## injection\_drug\_log.csv

[Open the file](inputs/injection_drug_log.csv) · CSV table, 69 KB

| ENTRY\_ID | SERVICE\_DATE | ENTERED\_AT | SITE | MRN | EYE | DRUG | VOL\_ML | LOT | EXP | PROVIDER | STAFF | DISPOSITION | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 55211 | 05/05/2025 | 05/05/2025 09:17 | Wilshire | 207521 | RIGHT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | JG | DW | GIVEN |   |
| 55214 | 05/05/2025 | 05/05/2025 09:28 | Wilshire | 182380 | RIGHT | BEVACIZUMAB RPKG SYR | 0.05 | RB2505-B15 | 07/2025 | SM | DW | GIVEN |   |
| 55218 | 05/05/2025 | 05/05/2025 10:02 | Wilshire | 176166 | RIGHT | FARICIMAB-SVOA | 0.05 | B2413B2 | 09/2025 | SM | DW | GIVEN |   |
| 55227 | 05/05/2025 | 05/05/2025 10:08 | Wilshire | 176166 | LEFT | FARICIMAB-SVOA | 0.05 | B2413B2 | 09/2025 | JG | DW | GIVEN |   |
| 55229 | 05/05/2025 | 05/05/2025 10:14 | Wilshire | 189907 | LEFT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | SM | DW | GIVEN |   |
| 55236 | 05/05/2025 | 05/05/2025 12:22 | Wilshire | 176245 | LEFT | RANIBIZUMAB | 0.05 | 3489411 | 10/2025 | SM | DC | GIVEN |   |
| 55244 | 05/05/2025 | 05/05/2025 12:27 | Wilshire | 178798 | RIGHT | AFLIBERCEPT | 0.07 | 8451408 | 09/2025 | SM | DW | GIVEN |   |
| 55250 | 05/05/2025 | 05/05/2025 12:33 | Wilshire | 178798 | LEFT | AFLIBERCEPT | 0.07 | 8451408 | 09/2025 | SM | DW | GIVEN |   |
| 55255 | 05/05/2025 | 05/05/2025 13:02 | Wilshire | 175937 | RIGHT | FARICIMAB-SVOA | 0.05 | B2413B2 | 09/2025 | SM | DC | GIVEN |   |
| 55259 | 05/05/2025 | 05/05/2025 13:08 | Wilshire | 175937 | LEFT | FARICIMAB-SVOA | 0.05 | B2413B2 | 09/2025 | SM | DC | GIVEN |   |
| 55260 | 05/05/2025 | 05/05/2025 14:11 | Wilshire | 186717 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2505-A15 | 07/2025 | JG | DC | GIVEN |   |
| 55266 | 05/15/2025 | 05/15/2025 09:18 | Wilshire | 178809 | LEFT | AFLIBERCEPT | 0.07 | 8451408 | 09/2025 | JG | DC | GIVEN |   |
| 55267 | 05/15/2025 | 05/15/2025 11:10 | Wilshire | 187352 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2505-A15 | 07/2025 | SM | DC | GIVEN |   |
| 55273 | 05/15/2025 | 05/15/2025 12:47 | Wilshire | 208804 | LEFT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | SM | DC | GIVEN |   |
| 55275 | 05/15/2025 | 05/15/2025 14:37 | Wilshire | 178798 | RIGHT | AFLIBERCEPT | 0.07 | 8451408 | 09/2025 | SM | DC | GIVEN |   |
| 55279 | 05/15/2025 | 05/15/2025 14:43 | Wilshire | 178798 | LEFT | AFLIBERCEPT | 0.07 | 8451408 | 09/2025 | JG | DC | GIVEN |   |
| 55285 | 05/15/2025 | 05/15/2025 14:57 | Wilshire | 198114 | RIGHT | BEVACIZUMAB RPKG SYR | 0.05 | RB2505-B15 | 07/2025 | SM | DC | GIVEN |   |
| 55291 | 05/15/2025 | 05/15/2025 15:03 | Wilshire | 198114 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2505-A15 | 07/2025 | JG | DC | GIVEN |   |
| 55296 | 05/15/2025 | 05/15/2025 15:19 | Wilshire | 173015 | RIGHT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | SM | DW | GIVEN |   |
| 55298 | 05/15/2025 | 05/15/2025 15:49 | Wilshire | 206608 | RIGHT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | SM | DC | GIVEN |   |
| 55300 | 05/15/2025 | 05/15/2025 15:52 | Wilshire | 201738 | RIGHT | RANIBIZUMAB | 0.05 | 3489411 | 10/2025 | JG | DW | GIVEN |   |
| 55301 | 05/15/2025 | 05/15/2025 15:55 | Wilshire | 206608 | LEFT | AFLIBERCEPT | 0.05 | 8239584 | 09/2025 | SM | DC | GIVEN |   |
| 55309 | 06/02/2025 | 06/02/2025 09:47 | Wilshire | 178798 | RIGHT | AFLIBERCEPT | 0.07 | 8451437 | 10/2025 | JG | DW | GIVEN |   |
| 55312 | 06/02/2025 | 06/02/2025 09:53 | Wilshire | 178798 | LEFT | AFLIBERCEPT | 0.07 | 8451437 | 10/2025 | SM | DW | GIVEN |   |
| 55315 | 06/02/2025 | 06/02/2025 09:57 | Wilshire | 182380 | RIGHT | BEVACIZUMAB RPKG SYR | 0.05 | RB2506-A52 | 08/2025 | SM | DW | GIVEN |   |
| 55320 | 06/02/2025 | 06/02/2025 12:41 | Wilshire | 176245 | LEFT | RANIBIZUMAB | 0.05 | 3489722 | 11/2025 | SM | DW | GIVEN |   |
| 55321 | 06/02/2025 | 06/02/2025 14:13 | Wilshire | 207521 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | JG | DC | GIVEN |   |
| 55323 | 06/02/2025 | 06/02/2025 14:34 | Wilshire | 197576 | RIGHT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | SM | DC | GIVEN |   |
| 55332 | 06/10/2025 | 06/10/2025 11:53 | Encino | 200601 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2506-B52 | 09/2025 | SM | DC | GIVEN |   |
| 55340 | 06/10/2025 | 06/10/2025 12:29 | Encino | 193112 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DC | GIVEN |   |
| 55343 | 06/10/2025 | 06/10/2025 13:33 | Encino | 194752 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | JG | DC | GIVEN |   |
| 55349 | 06/10/2025 | 06/10/2025 13:39 | Encino | 194752 | LEFT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DC | GIVEN |   |
| 55356 | 06/10/2025 | 06/10/2025 13:49 | Encino | 171808 | LEFT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | SM | DC | GIVEN |   |
| 55361 | 06/10/2025 | 06/10/2025 14:07 | Encino | 198806 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55363 | 06/10/2025 | 06/10/2025 14:13 | Encino | 198806 | LEFT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55367 | 06/12/2025 | 06/12/2025 09:30 | Wilshire | 174807 | LEFT | RANIBIZUMAB | 0.05 | 3489722 | 11/2025 | JG | DC | GIVEN |   |
| 55376 | 06/12/2025 | 06/12/2025 13:31 | Wilshire | 175586 | RIGHT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | SM | DC | GIVEN |   |
| 55382 | 06/12/2025 | 06/12/2025 13:37 | Wilshire | 175586 | LEFT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | JG | DC | GIVEN |   |
| 55385 | 06/12/2025 | 06/12/2025 13:45 | Wilshire | 204784 | RIGHT | RANIBIZUMAB | 0.05 | 3489722 | 11/2025 | SM | DW | GIVEN |   |
| 55388 | 06/12/2025 | 06/12/2025 13:51 | Wilshire | 204784 | LEFT | RANIBIZUMAB | 0.05 | 3489722 | 11/2025 | SM | DW | GIVEN |   |
| 55397 | 06/12/2025 | 06/12/2025 14:30 | Wilshire | 198599 | RIGHT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | JG | DC | GIVEN |   |
| 55404 | 06/12/2025 | 06/12/2025 14:52 | Wilshire | 187352 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2506-B52 | 09/2025 | SM | DW | GIVEN |   |
| 55412 | 06/30/2025 | 06/30/2025 09:18 | Wilshire | 192824 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DC | GIVEN |   |
| 55419 | 06/30/2025 | 06/30/2025 09:47 | Wilshire | 207347 | RIGHT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | SM | DC | GIVEN |   |
| 55422 | 06/30/2025 | 06/30/2025 09:53 | Wilshire | 207347 | LEFT | FARICIMAB-SVOA | 0.05 | B2426B3 | 10/2025 | SM | DC | GIVEN |   |
| 55427 | 06/30/2025 | 06/30/2025 10:47 | Wilshire | 176245 | LEFT | RANIBIZUMAB | 0.05 | 3489722 | 11/2025 | SM | DW | GIVEN |   |
| 55428 | 06/30/2025 | 06/30/2025 10:59 | Wilshire | 179404 | RIGHT | AFLIBERCEPT | 0.07 | 8451437 | 10/2025 | SM | DW | GIVEN |   |
| 55431 | 06/30/2025 | 06/30/2025 13:59 | Wilshire | 207521 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55433 | 06/30/2025 | 06/30/2025 15:01 | Wilshire | 206608 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | JG | DW | GIVEN |   |
| 55436 | 06/30/2025 | 06/30/2025 15:07 | Wilshire | 206608 | LEFT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55443 | 07/08/2025 | 07/08/2025 11:19 | Encino | 200866 | LEFT | AFLIBERCEPT | 0.07 | 8451437 | 10/2025 | SM | DC | GIVEN |   |
| 55452 | 07/08/2025 | 07/08/2025 12:36 | Encino | 205534 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | JG | DC | GIVEN |   |
| 55453 | 07/08/2025 | 07/08/2025 12:47 | Encino | 193112 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55457 | 07/08/2025 | 07/08/2025 13:26 | Encino | 200601 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2507-B89 | 10/2025 | JG | DW | GIVEN |   |
| 55459 | 07/08/2025 | 07/08/2025 16:15 | Encino | 198806 | RIGHT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN |   |
| 55465 | 07/08/2025 | 07/08/2025 16:21 | Encino | 198806 | LEFT | AFLIBERCEPT | 0.05 | 8239601 | 11/2025 | SM | DW | GIVEN | 2nd eye, separate prep |
| 55470 | 07/10/2025 | 07/10/2025 09:38 | Wilshire | 186717 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2507-B89 | 10/2025 | SM | DC | GIVEN |   |
| 55479 | 07/10/2025 | 07/10/2025 10:27 | Wilshire | 198114 | RIGHT | BEVACIZUMAB RPKG SYR | 0.05 | RB2507-A89 | 10/2025 | JG | DC | GIVEN |   |
| 55481 | 07/10/2025 | 07/10/2025 10:33 | Wilshire | 198114 | LEFT | BEVACIZUMAB RPKG SYR | 0.05 | RB2507-B89 | 10/2025 | SM | DC | GIVEN |   |

… (617 more rows in the original file)

## legacy\_notes\_group\_A.pdf

[Open the file](inputs/legacy_notes_group_A.pdf) · PDF, 84 KB

```
--- page 1 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 1
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 09/08/2025   Wilshire
Stephen Martin, MD   Doc 8104449
Initial visit. New patient sent by her optometrist for two weeks of distortion in the right eye. Straight lines bend.
She takes AREDS2, lisinopril and levothyroxine. She has never had an eye injection.
Examination. Corrected vision right eye 20/80, pinhole 20/70; left eye 20/30, no improvement with pinhole.
Pressure 14 right and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Drusen and pigment change in both maculas, no hemorrhage.
OCT. Right: subretinal fluid with a few intraretinal cysts over a type 1 membrane, central thickness 402. Left:
drusen only, no fluid.
Assessment and plan. New exudative macular degeneration right eye, intermediate dry disease left eye. Avastin
right eye today. Return four weeks.
Procedure, right eye: Avastin, intravitreal, inferotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
D 09/08/2025 12:10  T 09/09/2025  MT 07  E-signed Stephen Martin, MD 09/10/2025
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 10/06/2025   Wilshire
Stephen Martin, MD   Doc 8104878
Return visit. Four weeks after the first Avastin. The lines are straighter.
Examination. Corrected vision right eye 20/70, pinhole 20/60; left eye 20/30, no improvement with pinhole.
Pressure 15 right and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Soft drusen both eyes. No new blood. Periphery flat.
OCT. Right: the cysts have cleared, a shallow pocket of subretinal fluid remains. Left: dry.
Assessment and plan. Good early response. Avastin right eye today, second of the loading doses. Four weeks.
Procedure, right eye: After time-out the right eye was numbed and prepped with povidone-iodine. Using a
30-gauge needle Avastin was given through the pars plana, inferotemporal, 3.5 mm from the limbus. She saw
fingers right away.
D 10/06/2025 14:01  T 10/07/2025  MT 07  E-signed Stephen Martin, MD 10/07/2025
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 11/03/2025   Wilshire
Stephen Martin, MD   Doc 8105086
Return visit. Right eye is better. She has noticed a smudge in the left eye for about ten days.
Examination. Corrected vision right eye 20/60, pinhole 20/50; left eye 20/40, pinhole no better. Pressure 14 right
and 16 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus: Soft drusen both
eyes. No new blood. Periphery flat.
OCT. Right: no fluid, low pigment epithelial detachment unchanged. Left: new subretinal fluid under the fovea,
thickness 324, with a small pigment epithelial detachment.
Assessment and plan. The left eye has converted. Avastin both eyes today, separate prep and separate lots for each
side as usual. Four weeks.
Procedure, right eye: Avastin, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
Procedure, left eye: Site marked over the left brow. Subconjunctival lidocaine, povidone-iodine 5%. Avastin placed
superotemporally 3.5 mm from the limbus without difficulty. Postinjection precautions given in writing.
D 11/03/2025 13:16  T 11/04/2025  MT 07  E-signed Stephen Martin, MD 11/05/2025

--- page 2 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 2
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 12/01/2025   Wilshire
Stephen Martin, MD   Doc 8105197
Return visit. Doing well after bilateral treatment. No floaters.
Examination. Vision with glasses: right 20/50, pinhole no better; left 20/40, pinhole 20/30. Intraocular pressure
right 15, left 16. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus: Drusen and
pigment change in both maculas, no hemorrhage.
OCT. Right: dry. Left: a sliver of subretinal fluid is left.
Assessment and plan. Avastin both eyes. Five weeks.
Procedure, right eye: Avastin, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
Procedure, left eye: Consent reviewed, time-out done. Topical proparacaine and subconjunctival lidocaine. 5%
povidone-iodine, sterile speculum. Avastin injected 3.5 mm behind the limbus in the superonasal quadrant. Nerve
perfused, vision count fingers or better. No complications.
D 12/01/2025 12:52  T 12/02/2025  MT 04  E-signed Stephen Martin, MD 12/02/2025
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 01/05/2026   Wilshire
Stephen Martin, MD   Doc 8105381
Return visit. Five weeks. She found two injections on the same day hard on her and would like to split the eyes
from here on.
Examination. Vision with glasses: right 20/50-1, no improvement with pinhole; left 20/30 with no pinhole gain.
Intraocular pressure right 14, left 14. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered.
Fundus: Soft drusen both eyes. No new blood. Periphery flat.
OCT. Right: trace subretinal fluid is back nasal to the fovea. Left: no fluid, small pigment epithelial detachment.
Assessment and plan. Exudative age-related macular degeneration, both eyes. Avastin both eyes today. We will
separate the eyes from now on. Request Vabysmo for the right eye. Right eye five to six weeks.
Procedure, right eye: Avastin, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
Procedure, left eye: Avastin, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
D 01/05/2026 15:19  T 01/06/2026  MT 11  E-signed Stephen Martin, MD 01/06/2026

--- page 3 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 3
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 02/12/2026   Wilshire
Stephen Martin, MD   Doc 8105476
Return visit. Here for the right eye. Vabysmo is authorized for that side.
Examination. Corrected vision right eye 20/50 with no pinhole gain; left eye 20/30, no improvement with pinhole.
Pressure 15 right and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Soft drusen both eyes. No new blood. Periphery flat.
OCT. Right: subretinal fluid, slightly more than last time. Left: no fluid.
Assessment and plan. Vabysmo right eye today. The left eye stays on Avastin and is to be done at the next visit,
the first week of March.
Procedure, right eye: Consent reviewed, time-out done. Topical proparacaine and subconjunctival lidocaine. 5%
povidone-iodine, sterile speculum. Vabysmo injected 3.5 mm behind the limbus in the superonasal quadrant. Nerve
perfused, vision count fingers or better. No complications.
D 02/12/2026 14:19  T 02/13/2026  MT 04  E-signed Stephen Martin, MD 02/17/2026
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 03/02/2026   Wilshire
Stephen Martin, MD   Doc 8106018
Return visit. Here for her scheduled injection. No new distortion in either eye.
Examination. Corrected vision right eye 20/50, no improvement with pinhole; left eye 20/30-2, no improvement
with pinhole. Pressure 16 right and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants
centered. Fundus: Drusen and pigment change in both maculas, no hemorrhage.
OCT. No fluid in either eye. Pigment epithelial detachments flat and stable.
Assessment and plan. Stable. Avastin given today. Return in five weeks.
Procedure, right eye: Consent reviewed, time-out done. Topical proparacaine and subconjunctival lidocaine. 5%
povidone-iodine, sterile speculum. Avastin injected 3.5 mm behind the limbus in the superotemporal quadrant.
Nerve perfused, vision count fingers or better. No complications.
D 03/02/2026 11:40  T 03/03/2026  MT 11  E-signed Stephen Martin, MD 03/05/2026
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 04/06/2026   Wilshire
Stephen Martin, MD   Doc 8106490
Return visit. Seven and a half weeks since the right eye was last injected. Reading again with a lamp.
Examination. Corrected vision right eye 20/40, pinhole no better; left eye 20/30, no improvement with pinhole.
Pressure 15 right and 16 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Soft drusen both eyes. No new blood. Periphery flat.
OCT. Flat foveal contour both sides. I see no intraretinal or subretinal fluid in either eye.
Assessment and plan. Vabysmo right eye today. Left eye due in five weeks.
Procedure, right eye: Site marked over the right brow. Subconjunctival lidocaine, povidone-iodine 5%. Vabysmo
placed superonasally 3.5 mm from the limbus without difficulty. Postinjection precautions given in writing.
D 04/06/2026 10:51  T 04/07/2026  MT 07  E-signed Stephen Martin, MD 04/08/2026

--- page 4 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 4
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 05/11/2026   Wilshire
Stephen Martin, MD   Doc 8106669
Return visit. Ten weeks on the left eye. No complaints.
Examination. Corrected vision right eye 20/40, pinhole no better; left eye 20/30, pinhole 20/25. Pressure 14 right
and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus: Soft drusen both
eyes. No new blood. Periphery flat.
OCT. Both eyes dry.
Assessment and plan. Exudative age-related macular degeneration, both eyes. Avastin left eye today. Right eye in
three weeks.
Procedure, left eye: Consent reviewed, time-out done. Topical proparacaine and subconjunctival lidocaine. 5%
povidone-iodine, sterile speculum. Avastin injected 3.5 mm behind the limbus in the superonasal quadrant. Nerve
perfused, vision count fingers or better. No complications.
D 05/11/2026 14:27  T 05/12/2026  MT 11  E-signed Stephen Martin, MD 05/12/2026
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 06/01/2026   Wilshire
Stephen Martin, MD   Doc 8106793
Return visit. Eight weeks on the right eye. Had a fall in the garden last week, bruised the wrist, no head injury.
Examination. Corrected vision right eye 20/40, pinhole no better; left eye 20/30, no improvement with pinhole.
Pressure 15 right and 15 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Drusen and pigment change in both maculas, no hemorrhage.
OCT. No fluid, either eye.
Assessment and plan. Vabysmo right eye. Will see her in eight weeks and, as she is willing, treat both eyes that
day.
Procedure, right eye: Site marked over the right brow. Subconjunctival lidocaine, povidone-iodine 5%. Vabysmo
placed superotemporally 3.5 mm from the limbus without difficulty. Postinjection precautions given in writing.
D 06/01/2026 10:46  T 06/02/2026  MT 11  E-signed Stephen Martin, MD 06/03/2026
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 07/27/2026   Wilshire
Stephen Martin, MD   Doc 8107250
Return visit. Eight weeks right, eleven weeks left. Agrees to both eyes today because of the drive from Glendale.
Examination. Vision with glasses: right 20/40-1, no improvement with pinhole; left 20/30, pinhole no better.
Intraocular pressure right 13, left 15. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered.
Fundus: Soft drusen both eyes. No new blood. Periphery flat.
OCT. Right: dry. Left: dry.
Assessment and plan. Vabysmo right eye, Avastin left eye. Extend to ten weeks for both.
Procedure, right eye: After time-out the right eye was numbed and prepped with povidone-iodine. Using a
30-gauge needle Vabysmo was given through the pars plana, superonasal, 3.5 mm from the limbus. She saw fingers
right away.
Procedure, left eye: After time-out the left eye was numbed and prepped with povidone-iodine. Using a 30-gauge
needle Avastin was given through the pars plana, superonasal, 3.5 mm from the limbus. She saw fingers right
away.
D 07/27/2026 10:50  T 07/28/2026  MT 11  E-signed Stephen Martin, MD 07/29/2026

--- page 5 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 5
MRN 204417   DOB 03/22/1941   Sex F
Patient name suppressed on ticket extract
Date of service 10/05/2026   Wilshire
Stephen Martin, MD   Doc 8107620
Return visit. Ten weeks for each eye. Vision steady. She knows I am leaving and that Dr. Young will take over.
Examination. Corrected vision right eye 20/40 with no pinhole gain; left eye 20/30-1 with no pinhole gain.
Pressure 14 right and 16 left. Lids and lashes clean, corneas clear, chambers quiet, lens implants centered. Fundus:
Soft drusen both eyes. No new blood. Periphery flat.
OCT. No fluid in either eye at ten weeks.
Assessment and plan. Vabysmo right eye, Avastin left eye. Hold both eyes at ten weeks.
Procedure, right eye: Vabysmo, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
Procedure, left eye: After time-out the left eye was numbed and prepped with povidone-iodine. Using a 30-gauge
needle Avastin was given through the pars plana, superotemporal, 3.5 mm from the limbus. She saw fingers right
away.
D 10/05/2026 10:22  T 10/06/2026  MT 07  E-signed Stephen Martin, MD 10/06/2026

--- page 6 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 6
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 11/10/2025   Wilshire
Stephen Martin, MD   Doc 8107841
Initial visit. New patient. Central blur in the right eye for three weeks. The left eye was lost to macular
degeneration around 2017 and was never treated. He depends on the right eye for everything.
Examination. Corrected vision right eye 20/100, pinhole 20/80; left eye count fingers at 3 feet, pinhole no better.
Pressure 17 right and 16 left. Anterior segments quiet. Implants clear. Fundus: Right macula with a shallow
elevation, no blood. Left macula with an old gray-white disciform scar.
OCT. Right: large subretinal fluid pocket and intraretinal cysts, thickness 468. Left: disciform scar, no active fluid.
Assessment and plan. Active membrane in his better eye. Avastin right eye today. Four weeks, no longer.
Procedure, right eye: After time-out the right eye was numbed and prepped with povidone-iodine. Using a
30-gauge needle Avastin was given through the pars plana, superotemporal, 3.5 mm from the limbus. He saw
fingers right away.
D 11/10/2025 13:06  T 11/11/2025  MT 11  E-signed Stephen Martin, MD 11/11/2025
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 12/08/2025   Wilshire
Stephen Martin, MD   Doc 8108214
Return visit. Slightly better after the first injection.
Examination. Corrected vision right eye 20/80, no improvement with pinhole; left eye count fingers at 3 feet with
no pinhole gain. Pressure 16 right and 16 left. Anterior segments quiet. Implants clear. Fundus: Right: pigment
change, no hemorrhage. Left: disciform scar, unchanged.
OCT. Right: less fluid, though both intraretinal and subretinal components are still there. Left: disciform scar, no
active fluid.
Assessment and plan. Avastin right eye. Four weeks.
Procedure, right eye: Avastin, intravitreal, inferotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
D 12/08/2025 16:09  T 12/09/2025  MT 11  E-signed Stephen Martin, MD 12/09/2025
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 01/05/2026   Wilshire
Stephen Martin, MD   Doc 8108653
Return visit. Four weeks. No change that he can tell.
Examination. Corrected vision right eye 20/70 with no pinhole gain; left eye count fingers at 3 feet with no
pinhole gain. Pressure 17 right and 15 left. Anterior segments quiet. Implants clear. Fundus: Right: pigment
change, no hemorrhage. Left: disciform scar, unchanged.
OCT. Right: the cysts are gone, subretinal fluid persists, 377. Left: disciform scar, no active fluid.
Assessment and plan. Incomplete response to three Avastin. Give the third today and request Eylea. Four weeks.
Procedure, right eye: Avastin, intravitreal, superotemporal quadrant, 3.5 mm. Betadine prep, speculum,
subconjunctival lidocaine. Tolerated well. Lot recorded in the drug log.
D 01/05/2026 10:38  T 01/06/2026  MT 07  E-signed Stephen Martin, MD 01/06/2026

--- page 7 of 38 ---
Mulholland Retina Medical Group - Legacy Chart Print - Ticket HIM-26-1147 - Transition Group A
Printed 11/18/2026 07:52  Confidential patient information
Page 7
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 02/02/2026   Wilshire
Stephen Martin, MD   Doc 8109215
Return visit. Eylea is approved.
Examination. Vision with glasses: right 20/70, pinhole no better; left count fingers at 3 feet, no improvement with
pinhole. Intraocular pressure right 16, left 16. Anterior segments quiet. Implants clear. Fundus: Right macula with a
shallow elevation, no blood. Left macula with an old gray-white disciform scar.
OCT. Right: subretinal fluid about the same. Left: disciform scar, no active fluid.
Assessment and plan. First Eylea right eye today. Four weeks.
Procedure, right eye: Consent reviewed, time-out done. Topical proparacaine and subconjunctival lidocaine. 5%
povidone-iodine, sterile speculum. Eylea injected 3.5 mm behind the limbus in the superonasal quadrant. Nerve
perfused, vision count fingers or better. No complications.
D 02/02/2026 11:18  T 02/03/2026  MT 07  E-signed Stephen Martin, MD 02/03/2026
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 03/02/2026   Wilshire
Stephen Martin, MD   Doc 8109471
Return visit. Four weeks after Eylea. Reads large print.
Examination. Corrected vision right eye 20/60 with no pinhole gain; left eye count fingers at 3 feet with no
pinhole gain. Pressure 15 right and 15 left. Anterior segments quiet. Implants clear. Fundus: Right: pigment
change, no hemorrhage. Left: disciform scar, unchanged.
OCT. Right: subretinal fluid, a little less. Left: disciform scar, no active fluid.
Assessment and plan. Exudative age-related macular degeneration right eye; disciform macular scar left eye.
Eylea right eye. He asks for five weeks because of his daughter's schedule. We will try it.
Procedure, right eye: Site marked over the right brow. Subconjunctival lidocaine, povidone-iodine 5%. Eylea
placed inferotemporally 3.5 mm from the limbus without difficulty. Postinjection precautions given in writing.
D 03/02/2026 10:44  T 03/03/2026  MT 04  E-signed Stephen Martin, MD 03/03/2026
MRN 204471   DOB 11/09/1949   Sex M
Patient name suppressed on ticket extract
Date of service 04/06/2026   Wilshire
Stephen Martin, MD   Doc 8109794

… (the rest is in the original file)
```

## messages\_export.csv

[Open the file](inputs/messages_export.csv) · CSV table, 10 KB

| MSG\_ID | RECEIVED | MRN | FROM | CATEGORY | TEXT | ROUTED\_TO | STATUS | CLOSED |
|---|---|---|---|---|---|---|---|---|
| 90172 | 06/11/2025 15:02 | 176245 | Staff KY | Records | Records from Dr. West received, 3 pages, scanned to outside records tab. | Martin in-basket | No action recorded |   |
| 90204 | 09/08/2025 12:09 | 208730 | Payer | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 09/08/2025 |
| 90221 | 09/08/2025 16:23 | 168799 | Son | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 09/09/2025 |
| 90243 | 09/09/2025 13:46 | 202435 | Patient | Billing | Copay card information given. | Billing | Closed | 09/09/2025 |
| 90267 | 09/26/2025 15:41 | 206366 | Patient | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 09/30/2025 |
| 90298 | 10/21/2025 15:53 | 174112 | Daughter | Billing | Copay card information given. | Billing | Closed | 10/21/2025 |
| 90303 | 10/30/2025 16:40 | 187352 | Pharmacy | Refill | Dorzolamide-timolol left eye twice daily, 90 day supply with refills. | Martin in-basket | Closed | 10/31/2025 |
| 90312 | 10/31/2025 09:55 | 174112 | Patient | Billing | Question about statement balance. | Billing | Closed | 11/03/2025 |
| 90352 | 11/10/2025 14:10 | 207347 | Son | Scheduling | Asks to move appointment one week later. | Front desk | Closed | 11/11/2025 |
| 90388 | 11/17/2025 14:23 | 189907 | Patient | Billing | Copay card information given. | Billing | Closed | 11/18/2025 |
| 90428 | 11/17/2025 14:37 | 205534 | Daughter | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 11/19/2025 |
| 90435 | 12/05/2025 11:53 | 212269 | Patient | Clinical | Eye red after injection, no pain, vision same. Seen by DW, subconjunctival hemorrhage, reassured. | DW | Closed | 12/05/2025 |
| 90458 | 12/08/2025 13:22 | 208034 | Patient | Billing | Question about statement balance. | Billing | Closed | 12/10/2025 |
| 90477 | 12/12/2025 15:51 | 171584 | Son | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 12/16/2025 |
| 90509 | 12/15/2025 13:49 | 182605 | Patient | Scheduling | Wants Encino instead of Wilshire. | Front desk | Closed | 12/15/2025 |
| 90524 | 12/24/2025 13:55 | 198057 | Patient | General | Needs DMV vision form completed. | Martin in-basket | Closed | 12/25/2025 |
| 90564 | 12/26/2025 10:47 | 173831 | Son | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 12/30/2025 |
| 90601 | 12/30/2025 14:41 | 198114 | Patient | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 12/30/2025 |
| 90622 | 02/02/2026 12:24 | 176166 | Patient | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 02/04/2026 |
| 90655 | 02/11/2026 09:30 | 209130 | Staff KY | Records | Records from Tijuana received by fax, scanned to outside records tab. In Spanish. | Martin in-basket | Closed | 02/13/2026 |
| 90659 | 03/03/2026 13:35 | 168295 | Payer | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 03/05/2026 |
| 90663 | 03/11/2026 10:20 | 201593 | Wife | Clinical | Eye was scratchy last night after the visit, fine this morning. Told that is usually the Betadine, artificial tears, call back if pain or vision change. | DW | Closed | 03/11/2026 |
| 90695 | 03/16/2026 12:04 | 189155 | Daughter | Clinical | Eye red after injection, no pain, vision same. Seen by DW, subconjunctival hemorrhage, reassured. | DW | Closed | 03/17/2026 |
| 90701 | 03/25/2026 08:50 | 192824 | Daughter | Billing | Copay card information given. | Billing | Closed | 03/27/2026 |
| 90736 | 03/27/2026 14:45 | 207521 | Patient | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 03/30/2026 |
| 90761 | 03/30/2026 08:59 | 182380 | Patient | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 03/31/2026 |
| 90800 | 04/01/2026 15:52 | 192597 | Payer | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 04/01/2026 |
| 90809 | 04/02/2026 10:15 | 208034 | Daughter | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 04/02/2026 |
| 90846 | 04/06/2026 10:00 | 174112 | Patient | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 04/06/2026 |
| 90859 | 04/08/2026 13:39 | 186717 | Patient | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 04/08/2026 |
| 90877 | 04/10/2026 12:46 | 205534 | Patient | General | Asks for copy of last note for primary doctor. | HIM | Closed | 04/14/2026 |
| 90909 | 04/27/2026 15:17 | 198599 | Son | Billing | Question about statement balance. | Billing | Closed | 04/28/2026 |
| 90926 | 04/27/2026 16:49 | 192597 | Daughter | Billing | Question about statement balance. | Billing | Closed | 04/29/2026 |
| 90961 | 04/29/2026 08:42 | 193112 | Patient | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 05/01/2026 |
| 90978 | 05/13/2026 11:40 | 205534 | Patient | Scheduling | Wants Encino instead of Wilshire. | Front desk | Closed | 05/14/2026 |
| 90993 | 05/19/2026 09:46 | 193112 | Patient | Scheduling | Asks to move appointment one week later. | Front desk | Closed | 05/20/2026 |
| 91014 | 05/22/2026 12:49 | 186065 | Patient | Scheduling | Wants Encino instead of Wilshire. | Front desk | Closed | 05/22/2026 |
| 91034 | 05/27/2026 12:57 | 189155 | Daughter | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 05/27/2026 |
| 91064 | 05/29/2026 15:49 | 196730 | Daughter | General | Asks for copy of last note for primary doctor. | HIM | Closed | 05/29/2026 |
| 91090 | 06/11/2026 10:58 | 204140 | Patient | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 06/12/2026 |
| 91118 | 06/16/2026 10:59 | 200866 | Daughter | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 06/17/2026 |
| 91149 | 06/18/2026 08:21 | 178809 | Payer | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 06/22/2026 |
| 91164 | 06/25/2026 12:14 | 198806 | Staff KY | Supply | Only one 8 mg kit on the shelf at Wilshire today. Per Dr. Martin the right eye got it and the left was done with the 2 mg. Please reorder. | Purchasing | Closed | 06/26/2026 |
| 91196 | 06/26/2026 15:17 | 168295 | Son | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 06/29/2026 |
| 91227 | 06/29/2026 13:14 | 182605 | Payer | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 06/29/2026 |
| 91257 | 07/08/2026 14:36 | 193112 | Patient | Billing | Copay card information given. | Billing | Closed | 07/08/2026 |
| 91295 | 07/22/2026 09:50 | 201593 | Wife | General | Needs a letter for jury duty. | Front desk | Closed | 07/24/2026 |
| 91330 | 07/24/2026 12:15 | 202435 | Son | General | Needs DMV vision form completed. | Martin in-basket | Closed | 07/27/2026 |
| 91370 | 07/28/2026 11:26 | 173015 | Patient | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 07/30/2026 |
| 91399 | 07/31/2026 13:34 | 174112 | Patient | Authorization | Faricimab denied, peer to peer requested. | Martin in-basket | Closed | 08/03/2026 |
| 91413 | 08/04/2026 11:05 | 204471 | Daughter | Scheduling | Thanks Dr. Grant for fitting in yesterday. Asks for morning slots from now on. | Front desk | Closed | 08/04/2026 |
| 91444 | 08/07/2026 08:23 | 196730 | Patient | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 08/10/2026 |
| 91482 | 08/14/2026 16:27 | 212269 | Daughter | Authorization | Aflibercept renewal approved, 12 months. | Authorizations | Closed | 08/17/2026 |
| 91496 | 08/25/2026 16:44 | 189907 | Patient | Scheduling | Wants Encino instead of Wilshire. | Front desk | Closed | 08/26/2026 |
| 91520 | 08/31/2026 08:48 | 194752 | Patient | Billing | Copay card information given. | Billing | Closed | 09/01/2026 |
| 91527 | 09/01/2026 08:51 | 176876 | Patient | Refill | Prednisolone acetate refill request. | Martin in-basket | Closed | 09/02/2026 |
| 91547 | 09/07/2026 14:32 | 205534 | Patient | Scheduling | Confirmed next visit, will need interpreter (Armenian). | Front desk | Closed | 09/08/2026 |
| 91569 | 09/07/2026 15:00 | 194205 | Patient | Scheduling | Wants Encino instead of Wilshire. | Front desk | Closed | 09/07/2026 |
| 91586 | 09/28/2026 10:21 | 192824 | Patient | Clinical | Eye red after injection, no pain, vision same. Seen by DW, subconjunctival hemorrhage, reassured. | DW | Closed | 09/28/2026 |

… (18 more rows in the original file)

## oct\_measurements\_export.csv

[Open the file](inputs/oct_measurements_export.csv) · CSV table, 93 KB

| SCAN\_ID | ACQ\_DATE | ACQ\_TIME | SITE | DEVICE | MRN | EYE | PROTOCOL | QUALITY | CST\_UM | OPERATOR |
|---|---|---|---|---|---|---|---|---|---|---|
| 301884 | 05/05/2025 | 08:40 | Wilshire | Cirrus HD-OCT 5000 | 207521 | R | Macular Cube 512x128 | 7/10 | 327 | DW |
| 301885 | 05/05/2025 | 08:41 | Wilshire | Cirrus HD-OCT 5000 | 207521 | L | Macular Cube 512x128 | 9/10 | 372 | DW |
| 301891 | 05/05/2025 | 09:00 | Wilshire | Cirrus HD-OCT 5000 | 182380 | R | Macular Cube 512x128 | 7/10 | 300 | DC |
| 301894 | 05/05/2025 | 09:01 | Wilshire | Cirrus HD-OCT 5000 | 182380 | L | Macular Cube 512x128 | 7/10 | 276 | DC |
| 301896 | 05/05/2025 | 09:22 | Wilshire | Cirrus HD-OCT 5000 | 176166 | R | Macular Cube 512x128 | 9/10 | 418 | DC |
| 301898 | 05/05/2025 | 09:23 | Wilshire | Cirrus HD-OCT 5000 | 176166 | L | Macular Cube 512x128 | 9/10 | 262 | DW |
| 301903 | 05/05/2025 | 09:39 | Wilshire | Cirrus HD-OCT 5000 | 189907 | R | Macular Cube 512x128 | 8/10 | 341 | DW |
| 301906 | 05/05/2025 | 09:40 | Wilshire | Cirrus HD-OCT 5000 | 189907 | L | Macular Cube 512x128 | 7/10 | 389 | DC |
| 301909 | 05/05/2025 | 11:36 | Wilshire | Cirrus HD-OCT 5000 | 176245 | L | Macular Cube 512x128 | 7/10 | 334 | DW |
| 301915 | 05/05/2025 | 11:53 | Wilshire | Cirrus HD-OCT 5000 | 178798 | R | Macular Cube 512x128 | 7/10 | 409 | DC |
| 301916 | 05/05/2025 | 11:54 | Wilshire | Cirrus HD-OCT 5000 | 178798 | L | Macular Cube 512x128 | 8/10 | 343 | DW |
| 301917 | 05/05/2025 | 12:09 | Wilshire | Cirrus HD-OCT 5000 | 175937 | R | Macular Cube 512x128 | 8/10 | 260 | DW |
| 301918 | 05/05/2025 | 12:10 | Wilshire | Cirrus HD-OCT 5000 | 175937 | L | Macular Cube 512x128 | 8/10 | 385 | DW |
| 301924 | 05/05/2025 | 13:48 | Wilshire | Cirrus HD-OCT 5000 | 186717 | R | Macular Cube 512x128 | 7/10 | 364 | DC |
| 301930 | 05/05/2025 | 13:49 | Wilshire | Cirrus HD-OCT 5000 | 186717 | L | Macular Cube 512x128 | 8/10 | 321 | DC |
| 301931 | 05/15/2025 | 08:43 | Wilshire | Cirrus HD-OCT 5000 | 178809 | R | Macular Cube 512x128 | 7/10 | 319 | DC |
| 301935 | 05/15/2025 | 08:44 | Wilshire | Cirrus HD-OCT 5000 | 178809 | L | Macular Cube 512x128 | 7/10 | 383 | DW |
| 301940 | 05/15/2025 | 10:36 | Wilshire | Cirrus HD-OCT 5000 | 187352 | R | Macular Cube 512x128 | 8/10 | 258 | DC |
| 301943 | 05/15/2025 | 10:37 | Wilshire | Cirrus HD-OCT 5000 | 187352 | L | Macular Cube 512x128 | 7/10 | 612 | DC |
| 301949 | 05/15/2025 | 12:12 | Wilshire | Cirrus HD-OCT 5000 | 208804 | R | Macular Cube 512x128 | 9/10 | 380 | DW |
| 301956 | 05/15/2025 | 12:13 | Wilshire | Cirrus HD-OCT 5000 | 208804 | L | Macular Cube 512x128 | 7/10 | 341 | DC |
| 301958 | 05/15/2025 | 14:04 | Wilshire | Cirrus HD-OCT 5000 | 178798 | R | Macular Cube 512x128 | 8/10 | 407 | DW |
| 301965 | 05/15/2025 | 14:05 | Wilshire | Cirrus HD-OCT 5000 | 178798 | L | Macular Cube 512x128 | 7/10 | 366 | DC |
| 301966 | 05/15/2025 | 14:26 | Wilshire | Cirrus HD-OCT 5000 | 198114 | R | Macular Cube 512x128 | 8/10 | 292 | DW |
| 301972 | 05/15/2025 | 14:27 | Wilshire | Cirrus HD-OCT 5000 | 198114 | L | Macular Cube 512x128 | 8/10 | 285 | DC |
| 301977 | 05/15/2025 | 14:47 | Wilshire | Cirrus HD-OCT 5000 | 173015 | R | Macular Cube 512x128 | 7/10 | 354 | DW |
| 301979 | 05/15/2025 | 14:48 | Wilshire | Cirrus HD-OCT 5000 | 173015 | L | Macular Cube 512x128 | 9/10 | 397 | DW |
| 301981 | 05/15/2025 | 15:05 | Wilshire | Cirrus HD-OCT 5000 | 206608 | R | Macular Cube 512x128 | 8/10 | 433 | DC |
| 301985 | 05/15/2025 | 15:06 | Wilshire | Cirrus HD-OCT 5000 | 206608 | L | Macular Cube 512x128 | 9/10 | 422 | DC |
| 301991 | 05/15/2025 | 15:20 | Wilshire | Cirrus HD-OCT 5000 | 201738 | R | Macular Cube 512x128 | 9/10 | 269 | DW |
| 301992 | 05/15/2025 | 15:21 | Wilshire | Cirrus HD-OCT 5000 | 201738 | L | Macular Cube 512x128 | 9/10 | 306 | DW |
| 301995 | 06/02/2025 | 09:04 | Wilshire | Cirrus HD-OCT 5000 | 178798 | R | Macular Cube 512x128 | 9/10 | 424 | DC |
| 301999 | 06/02/2025 | 09:05 | Wilshire | Cirrus HD-OCT 5000 | 178798 | L | Macular Cube 512x128 | 9/10 | 363 | DC |
| 302004 | 06/02/2025 | 09:23 | Wilshire | Cirrus HD-OCT 5000 | 182380 | R | Macular Cube 512x128 | 8/10 | 319 | DC |
| 302007 | 06/02/2025 | 09:24 | Wilshire | Cirrus HD-OCT 5000 | 182380 | L | Macular Cube 512x128 | 7/10 | 270 | DW |
| 302013 | 06/02/2025 | 11:51 | Wilshire | Cirrus HD-OCT 5000 | 176245 | L | Macular Cube 512x128 | 9/10 | 318 | DW |
| 302014 | 06/02/2025 | 13:48 | Wilshire | Cirrus HD-OCT 5000 | 207521 | R | Macular Cube 512x128 | 7/10 | 317 | DW |
| 302015 | 06/02/2025 | 13:49 | Wilshire | Cirrus HD-OCT 5000 | 207521 | L | Macular Cube 512x128 | 9/10 | 373 | DC |
| 302016 | 06/02/2025 | 14:06 | Wilshire | Cirrus HD-OCT 5000 | 197576 | R | Macular Cube 512x128 | 7/10 | 299 | DC |
| 302021 | 06/02/2025 | 14:07 | Wilshire | Cirrus HD-OCT 5000 | 197576 | L | Macular Cube 512x128 | 7/10 | 424 | DW |
| 302027 | 06/10/2025 | 11:17 | Encino | Spectralis OCT2 | 200601 | R | Volume 20x15, 25 lines | Q 25 dB | 289 | DW |
| 302028 | 06/10/2025 | 11:18 | Encino | Spectralis OCT2 | 200601 | L | Volume 20x15, 25 lines | Q 26 dB | 317 | DC |
| 302033 | 06/10/2025 | 11:32 | Encino | Spectralis OCT2 | 193112 | R | Volume 20x15, 25 lines | Q 33 dB | 271 | DC |
| 302040 | 06/10/2025 | 11:33 | Encino | Spectralis OCT2 | 193112 | L | Volume 20x15, 25 lines | Q 24 dB | 300 | DW |
| 302043 | 06/10/2025 | 12:50 | Encino | Spectralis OCT2 | 194752 | R | Volume 20x15, 25 lines | Q 26 dB | 422 | DC |
| 302045 | 06/10/2025 | 12:51 | Encino | Spectralis OCT2 | 194752 | L | Volume 20x15, 25 lines | Q 30 dB | 361 | DC |
| 302049 | 06/10/2025 | 13:09 | Encino | Spectralis OCT2 | 171808 | R | Volume 20x15, 25 lines | Q 27 dB | 361 | DW |
| 302055 | 06/10/2025 | 13:10 | Encino | Spectralis OCT2 | 171808 | L | Volume 20x15, 25 lines | Q 32 dB | 300 | DC |
| 302062 | 06/10/2025 | 13:28 | Encino | Spectralis OCT2 | 198806 | R | Volume 20x15, 25 lines | Q 31 dB | 418 | DW |
| 302068 | 06/10/2025 | 13:29 | Encino | Spectralis OCT2 | 198806 | L | Volume 20x15, 25 lines | Q 32 dB | 446 | DC |
| 302072 | 06/12/2025 | 09:04 | Wilshire | Cirrus HD-OCT 5000 | 174807 | R | Macular Cube 512x128 | 9/10 | 362 | DW |
| 302076 | 06/12/2025 | 09:05 | Wilshire | Cirrus HD-OCT 5000 | 174807 | L | Macular Cube 512x128 | 9/10 | 325 | DW |
| 302083 | 06/12/2025 | 12:52 | Wilshire | Cirrus HD-OCT 5000 | 175586 | R | Macular Cube 512x128 | 9/10 | 369 | DW |
| 302086 | 06/12/2025 | 12:53 | Wilshire | Cirrus HD-OCT 5000 | 175586 | L | Macular Cube 512x128 | 9/10 | 386 | DW |
| 302087 | 06/12/2025 | 13:08 | Wilshire | Cirrus HD-OCT 5000 | 204784 | R | Macular Cube 512x128 | 8/10 | 400 | DW |
| 302093 | 06/12/2025 | 13:09 | Wilshire | Cirrus HD-OCT 5000 | 204784 | L | Macular Cube 512x128 | 7/10 | 316 | DC |
| 302095 | 06/12/2025 | 14:08 | Wilshire | Cirrus HD-OCT 5000 | 198599 | R | Macular Cube 512x128 | 9/10 | 286 | DC |
| 302096 | 06/12/2025 | 14:09 | Wilshire | Cirrus HD-OCT 5000 | 198599 | L | Macular Cube 512x128 | 8/10 | 328 | DC |
| 302097 | 06/12/2025 | 14:26 | Wilshire | Cirrus HD-OCT 5000 | 187352 | R | Macular Cube 512x128 | 9/10 | 256 | DW |

… (936 more rows in the original file)

## outside\_records\_176245.pdf

[Open the file](inputs/outside_records_176245.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Kern Valley Retina Consultants
Bakersfield, California    Raymond West, MD
June 10, 2025
To: Stephen Martin, MD, Mulholland Retina Medical Group
Re: your MRN 176245, date of birth 12/02/1938. Our chart 31-0884.
Dear Dr. Martin,
Thank you for seeing this patient, who has moved to Los Angeles to live with her son. The right eye was lost to
a penetrating injury in 1961 and has no light perception. I have treated exudative macular degeneration in the
left eye since July 2024.
She began on aflibercept and was changed in October 2024 because fluid persisted. The left eye had a difficult
autumn and treatment was interrupted. We resumed in February 2025 with ranibizumab, which she has
tolerated. At the last visit here the acuity was 20/80 with subretinal fluid remaining.
My flow sheet and the relevant visit note are enclosed. She was a pleasure to look after. Please call if anything
is unclear.
Sincerely,
Raymond West, MD
Enclosures: treatment flow sheet, 1 page; visit note, 1 page

--- page 2 of 3 ---
Kern Valley Retina Consultants
Treatment flow sheet, left eye    Chart 31-0884    OCT: Cirrus    VA with correction    Right eye NLP, pressure 6 at
each visit
Date
VA OS
IOP OS
CST OS
OCT
Injection OS
Comment
07/11/2024
20/100
15
388
IRF and SRF
Eylea 2 mg
New. Start
08/08/2024
20/80
14
352
SRF
Eylea 2 mg
09/05/2024
20/80
15
361
SRF
Eylea 2 mg
10/10/2024
20/80
15
344
SRF
Beovu 6 mg
Change of drug
11/07/2024
20/60
16
291
dry
Beovu 6 mg
11/21/2024
20/200
22
312
IRF
none
Unscheduled. See note
12/12/2024
20/100
17
298
dry
none
Recheck
02/13/2025
20/100
15
356
SRF
Lucentis 0.5 mg
Restart
03/13/2025
20/80
15
322
SRF
Lucentis 0.5 mg
Moving to LA

--- page 3 of 3 ---
Kern Valley Retina Consultants
Visit note    Chart 31-0884    11/21/2024    Raymond West, MD
Unscheduled visit. Two weeks after the second Beovu in the left eye she reports floaters, light sensitivity and a
drop in vision over four days. No discharge.
Acuity left 20/200, was 20/60 on 11/07. Pressure 22. Conjunctiva 1+ injected. Anterior chamber 1+ cell, no
hypopyon. Vitreous 2+ cell. There is sheathing of the inferotemporal arterioles with two small intraretinal
hemorrhages. OCT shows a few intraretinal cysts, 312.
Fluorescein angiogram: segmental arteriolar leakage inferotemporally with a small area of nonperfusion outside
the macula. Cultures not taken, the picture is inflammatory and the onset gradual.
Impression: intraocular inflammation with retinal vasculitis, left eye, after brolucizumab. This is the only seeing
eye.
Plan: prednisone 60 mg daily with taper, difluprednate every two hours. No injection today. Brolucizumab is
stopped and is not to be given to her again. Added to the intolerance list here. I have explained this to her,
though she was upset today and I am not certain how much she took in. Recheck three weeks.
R. West, MD. Signed 11/21/2024
```

## outside\_records\_209130.pdf

[Open the file](inputs/outside_records_209130.pdf) · PDF, 221 KB

1 drawn or scanned page (221 KB).

## technician\_workup\_export.xlsx

[Open the file](inputs/technician_workup_export.xlsx) · Excel workbook, 36 KB

**Sheet: Workup**

| VISIT\_DATE | CHECK\_IN | SITE | MRN | CORR | VA\_R | PH\_R | VA\_L | PH\_L | IOP\_R | IOP\_L | IOP\_METHOD | POST\_INJ\_CHECK | TECH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-05-05 | 08:29 | Wilshire | 207521 | cc | 20/50+1 |   | 20/80 | NI | 18 | 20 | iCare | hand motion then CF, nerve perfused | DW |
| 2025-05-05 | 08:48 | Wilshire | 182380 | sc | 20/30-1 | 20/25 | 20/40+1 | NI | 14 | 17 | Tono-Pen | CF vision, nerve perfused | DW |
| 2025-05-05 | 09:07 | Wilshire | 176166 | cc | 20/30+1 | NI | 20/80-2 | NI | 17 | 18 | iCare | R and L checked, CF vision, ONH perfused | DW |
| 2025-05-05 | 09:26 | Wilshire | 189907 | cc | 20/70-2 |   | 20/40 |   | 18 | 21 | Tono-Pen | CF vision, nerve perfused | DW |
| 2025-05-05 | 11:20 | Wilshire | 176245 | cc | NLP |   | 20/80 | NI | 6 | 15 | Tono-Pen | Left eye: hand motion then CF, nerve perfused | DC |
| 2025-05-05 | 11:39 | Wilshire | 178798 | sc | 20/80-1 | NI | 20/100-1 | NI | 11 | 19 | Tono-Pen | Both eyes: CF vision, nerves perfused | DW |
| 2025-05-05 | 11:58 | Wilshire | 175937 | cc | 20/200+1 | 20/150 | 20/50 | NI | 15 | 20 | Tono-Pen | R and L checked, CF vision, ONH perfused | DC |
| 2025-05-05 | 13:33 | Wilshire | 186717 | sc | 20/40 | NI | 20/40 |   | 12 | 17 | Tono-Pen | Left: CF vision, ONH perfused, no complaints | DC |
| 2025-05-15 | 08:29 | Wilshire | 178809 | cc | 20/80 | NI | 20/200-2 | NI | 15 | 12 | Tono-Pen | CF vision, nerve perfused | DC |
| 2025-05-15 | 10:23 | Wilshire | 187352 | cc | 20/25 | NI | 20/200 | 20/150 | 16 | 16 | iCare | CF vision, ONH perfused, no complaints | DC |
| 2025-05-15 | 11:58 | Wilshire | 208804 | cc | 20/60 | NI | 20/200 | NI | 13 | 14 | Tono-Pen | Left eye: CF vision, ONH perfused, no complaints | DC |
| 2025-05-15 | 13:52 | Wilshire | 178798 | cc | 20/80 | 20/70 | 20/100+1 |   | 11 | 19 | iCare | R and L checked, CF vision, ONH perfused | DC |
| 2025-05-15 | 14:11 | Wilshire | 198114 | cc | 20/70-2 | NI | 20/50-2 | NI | 15 | 21 | Tono-Pen | Both eyes: CF vision, nerves perfused | DC |
| 2025-05-15 | 14:30 | Wilshire | 173015 | cc | 20/30-2 |   | 20/30-1 | NI | 20 | 20 | iCare | CF vision, ONH perfused, no complaints | DW |
| 2025-05-15 | 14:49 | Wilshire | 206608 | cc | 20/70-1 | 20/60 | 20/200-2 |   | 16 | 13 | Tono-Pen | Both eyes: CF vision, nerves perfused | DC |
| 2025-05-15 | 15:08 | Wilshire | 201738 | sc | 20/80 |   | 20/40 | NI | 11 | 13 | iCare | RE CF vision, nerve perfused | DW |
| 2025-06-02 | 08:48 | Wilshire | 178798 | cc | 20/80 | NI | 20/100 | NI | 12 | 19 | iCare | Both eyes: CF vision, nerves perfused | DW |
| 2025-06-02 | 09:07 | Wilshire | 182380 | cc | 20/30+1 |   | 20/40 |   | 13 | 19 | Tono-Pen | Right eye: CF vision, ONH perfused, no complaints | DW |
| 2025-06-02 | 11:39 | Wilshire | 176245 | cc | NLP |   | 20/80 | 20/70 | 6 | 15 | Tono-Pen | Left: CF vision, ONH perfused, no complaints | DW |
| 2025-06-02 | 13:33 | Wilshire | 207521 | sc | 20/50 |   | 20/80-1 | NI | 17 | 22 | iCare | CF vision, nerve perfused | DC |
| 2025-06-02 | 13:52 | Wilshire | 197576 | cc | 20/200 | NI | 20/25+1 | NI | 14 | 18 | iCare | RE CF vision, nerve perfused | DC |
| 2025-06-10 | 11:01 | Encino | 200601 | cc | 20/200-2 | NI | 20/60-2 | NI | 15 | 15 | iCare | Left eye: hand motion then CF, nerve perfused | DC |
| 2025-06-10 | 11:20 | Encino | 193112 | cc | 20/70+1 | NI | 20/60 | NI | 18 | 19 | Tono-Pen | CF vision, ONH perfused, no complaints | DC |
| 2025-06-10 | 12:36 | Encino | 194752 | cc | 20/60 |   | 20/200 | NI | 13 | 10 | Tono-Pen | Both eyes: CF vision, nerves perfused | DC |
| 2025-06-10 | 12:55 | Encino | 171808 | sc | 20/100 | 20/80 | 20/200 | NI | 19 | 18 | iCare | hand motion then CF, nerve perfused | DC |
| 2025-06-10 | 13:14 | Encino | 198806 | cc | 20/60 | 20/50 | 20/70 | 20/60 | 16 | 17 | iCare | Both eyes: CF vision, nerves perfused | DW |
| 2025-06-12 | 08:48 | Wilshire | 174807 | sc | 20/80 | 20/70 | 20/60+1 | NI | 16 | 20 | iCare | hand motion then CF, nerve perfused | DC |
| 2025-06-12 | 12:36 | Wilshire | 175586 | cc | 20/50 | 20/40 | 20/100-2 | 20/80 | 18 | 20 | iCare | R and L checked, CF vision, ONH perfused | DC |
| 2025-06-12 | 12:55 | Wilshire | 204784 | cc | 20/80-2 | NI | 20/60 | NI | 15 | 16 | Tono-Pen | R and L checked, CF vision, ONH perfused | DW |
| 2025-06-12 | 13:52 | Wilshire | 198599 | cc | 20/50 | 20/40 | 20/30-2 | NI | 18 | 13 | iCare | CF vision, ONH perfused, no complaints | DC |
| 2025-06-12 | 14:11 | Wilshire | 187352 | cc | 20/25 | NI | 20/150 | NI | 15 | 16 | iCare | Left: CF vision, ONH perfused, no complaints | DW |
| 2025-06-30 | 08:29 | Wilshire | 192824 | sc | 20/200-1 | NI | 20/30 | 20/25 | 22 | 12 | iCare | Right: CF vision, nerve perfused | DC |
| 2025-06-30 | 09:07 | Wilshire | 207347 | cc | 20/50+1 | NI | 20/70+1 | 20/60 | 14 | 16 | iCare | Both eyes: CF vision, nerves perfused | DC |
| 2025-06-30 | 09:45 | Wilshire | 176245 | cc | NLP |   | 20/70 | NI | 6 | 16 | iCare | LE hand motion then CF, nerve perfused | DW |
| 2025-06-30 | 10:04 | Wilshire | 179404 | cc | 20/30 | NI | 20/60 |   | 11 | 13 | iCare | RE CF vision, ONH perfused, no complaints | DW |
| 2025-06-30 | 12:55 | Wilshire | 207521 | cc | 20/50 | 20/40 | 20/80-2 | NI | 18 | 22 | iCare | RE CF vision, nerve perfused | DW |
| 2025-06-30 | 14:11 | Wilshire | 206608 | cc | 20/70 | NI | 20/200 | NI | 15 | 13 | Tono-Pen | Both eyes: CF vision, nerves perfused | DW |
| 2025-07-08 | 10:23 | Encino | 200866 | cc | 20/40 | NI | 20/60 | NI | 16 | 13 | iCare | LE CF vision, ONH perfused, no complaints | DC |
| 2025-07-08 | 11:39 | Encino | 193112 | cc | 20/70-2 | NI | 20/60+1 | NI | 17 | 17 | iCare | Right eye: CF vision, ONH perfused, no complaints | DW |
| 2025-07-08 | 11:58 | Encino | 205534 | cc | 20/30 | NI | 20/25 | NI | 16 | 18 | iCare | hand motion then CF, nerve perfused | DC |
| 2025-07-08 | 12:17 | Encino | 200601 | sc | 20/200 | NI | 20/60 | NI | 18 | 15 | Tono-Pen | LE hand motion then CF, nerve perfused | DW |
| 2025-07-08 | 15:08 | Encino | 198806 | cc | 20/50 | NI | 20/60 | NI | 16 | 16 | Tono-Pen | Both eyes: CF vision, nerves perfused | DW |
| 2025-07-10 | 08:29 | Wilshire | 186717 | cc | 20/40 | 20/30 | 20/40 |   | 15 | 17 | iCare | Left: CF vision, ONH perfused, no complaints | DC |
| 2025-07-10 | 09:26 | Wilshire | 198114 | sc | 20/70 |   | 20/50-1 | 20/40 | 18 | 21 | iCare | R and L checked, CF vision, ONH perfused | DC |
| 2025-07-10 | 11:20 | Wilshire | 189907 | cc | 20/70-1 | NI | 20/40 | 20/30 | 18 | 20 | iCare | Left: CF vision, nerve perfused | DW |
| 2025-07-10 | 11:58 | Wilshire | 192824 | cc | 20/200 | NI | 20/30-1 | NI | 20 | 13 | Tono-Pen | RE CF vision, ONH perfused, no complaints | DW |
| 2025-07-10 | 12:36 | Wilshire | 204784 | sc | 20/80 |   | 20/60-1 | NI | 18 | 14 | Tono-Pen | R and L checked, CF vision, ONH perfused | DC |
| 2025-07-10 | 13:14 | Wilshire | 197197 | cc | 20/30-1 | NI | 20/80-2 |   | 19 | 13 | Tono-Pen | LE CF vision, nerve perfused | DC |
| 2025-07-10 | 13:52 | Wilshire | 198928 | sc | 20/40 | 20/30 | 20/60-1 | NI | 16 | 15 | iCare | Both eyes: CF vision, nerves perfused | DW |
| 2025-07-10 | 14:11 | Wilshire | 187352 | cc | 20/25 | NI | 20/125 | NI | 16 | 15 | iCare | Left: CF vision, ONH perfused, no complaints | DW |
| 2025-08-04 | 08:10 | Wilshire | 192824 | cc | 20/200 |   | 20/30-2 | NI | 20 | 12 | iCare | RE CF vision, ONH perfused, no complaints | DC |
| 2025-08-04 | 08:29 | Wilshire | 185605 | sc | 20/50 | NI | 20/50+1 | NI | 20 | 13 | Tono-Pen | Both eyes: CF vision, nerves perfused | DW |
| 2025-08-04 | 09:07 | Wilshire | 204784 | cc | 20/80+1 | NI | 20/60-1 | NI | 15 | 14 | Tono-Pen | R and L checked, CF vision, ONH perfused | DW |
| 2025-08-04 | 09:26 | Wilshire | 194205 | cc | 20/25-2 | NI | 20/40+1 | 20/30 | 21 | 12 | Tono-Pen | Right: hand motion then CF, nerve perfused | DW |
| 2025-08-04 | 11:39 | Wilshire | 202435 | cc | 20/70 | NI | 20/50-2 | 20/40 | 13 | 13 | Tono-Pen | RE CF vision, nerve perfused | DC |
| 2025-08-04 | 13:52 | Wilshire | 186717 | cc | 20/40 | NI | 20/40-1 | NI | 13 | 15 | iCare | Left: CF vision, nerve perfused | DC |
| 2025-08-04 | 14:11 | Wilshire | 176245 | cc | NLP |   | 20/70 | NI | 6 | 14 | iCare | Left: CF vision, nerve perfused | DC |
| 2025-08-04 | 14:30 | Wilshire | 198599 | cc | 20/50 | NI | 20/30-2 | NI | 17 | 12 | iCare | Right eye: hand motion then CF, nerve perfused | DW |
| 2025-08-05 | 11:01 | Encino | 175806 | cc | 20/60-1 | NI | 20/80-1 |   | 14 | 17 | Tono-Pen | CF vision, ONH perfused, no complaints | DC |

… (445 more rows in the original file)

## transition\_schedule.xlsx

[Open the file](inputs/transition_schedule.xlsx) · Excel workbook, 8 KB

**Sheet: First visits**

| DATE | TIME | SITE | MRN | DOB | GROUP | VISIT TYPE | PROVIDER |
|---|---|---|---|---|---|---|---|
| 2026-11-30 | 11:20 | Wilshire | 176245 | 12/02/1938 | A | Retina follow-up, injection possible | V. Young |
| 2026-12-01 | 09:40 | Encino | 181602 | 05/19/1965 | C | OCT and exam | V. Young |
| 2026-12-01 | 10:00 | Encino | 209130 | 08/17/1958 | A | Retina follow-up, injection possible | V. Young |
| 2026-12-03 | 13:00 | Wilshire | 196730 | 09/11/1953 | B | Retina follow-up | V. Young |
| 2026-12-07 | 09:40 | Wilshire | 204140 | 10/23/1937 | B | OCT and exam | V. Young |
| 2026-12-07 | 13:20 | Wilshire | 208804 | 12/08/1939 | C | OCT and exam | V. Young |
| 2026-12-08 | 08:20 | Encino | 171808 | 10/07/1969 | C | OCT and exam | V. Young |
| 2026-12-14 | 09:00 | Wilshire | 202435 | 06/27/1941 | C | Retina follow-up | V. Young |
| 2026-12-14 | 09:20 | Wilshire | 204417 | 03/22/1941 | A | Retina follow-up, injection possible | V. Young |
| 2026-12-14 | 10:40 | Wilshire | 204471 | 11/09/1949 | A | Retina follow-up, injection possible | V. Young |
| 2026-12-17 | 11:40 | Wilshire | 173344 | 08/15/1950 | C | OCT and exam | V. Young |
| 2026-12-17 | 12:40 | Wilshire | 178798 | 02/24/1967 | B | OCT and exam | V. Young |
| 2026-12-17 | 13:20 | Wilshire | 187352 | 01/30/1955 | A | Retina follow-up, injection possible | V. Young |
| 2026-12-17 | 15:20 | Wilshire | 201738 | 03/05/1971 | C | OCT and exam | V. Young |
| 2026-12-21 | 14:40 | Wilshire | 176166 | 11/16/1961 | B | Retina follow-up, injection possible | V. Young |
| 2026-12-28 | 13:00 | Wilshire | 198928 | 10/15/1960 | C | Retina follow-up, injection possible | V. Young |
| 2026-12-29 | 11:00 | Encino | 194752 | 12/25/1959 | B | Retina follow-up, injection possible | V. Young |
| 2026-12-29 | 11:20 | Encino | 193112 | 10/23/1963 | C | OCT and exam | V. Young |
| 2027-01-04 | 10:40 | Wilshire | 185605 | 04/05/1945 | B | Retina follow-up | V. Young |
| 2027-01-04 | 11:40 | Wilshire | 207964 | 09/08/1951 | C | OCT and exam | V. Young |
| 2027-01-04 | 12:20 | Wilshire | 173015 | 09/06/1940 | B | Retina follow-up, injection possible | V. Young |
| 2027-01-04 | 15:20 | Wilshire | 176876 | 03/02/1937 | C | Retina follow-up | V. Young |
| 2027-01-05 | 09:40 | Encino | 201593 | 05/05/1944 | A | Retina follow-up, injection possible | V. Young |
| 2027-01-07 | 10:20 | Wilshire | 168799 | 08/09/1946 | B | Retina follow-up, injection possible | V. Young |
| 2027-01-07 | 14:00 | Wilshire | 211768 | 09/26/1967 | A | Retina follow-up, injection possible | V. Young |
| 2027-01-12 | 09:20 | Encino | 208034 | 06/24/1962 | C | Retina follow-up, injection possible | V. Young |
| 2027-01-19 | 14:20 | Encino | 212269 | 11/04/1953 | B | Retina follow-up, injection possible | V. Young |
| 2027-01-21 | 10:20 | Wilshire | 197576 | 02/05/1939 | C | Retina follow-up, injection possible | V. Young |
| 2027-01-21 | 14:20 | Wilshire | 194205 | 10/09/1956 | B | OCT and exam | V. Young |
| 2027-01-21 | 15:40 | Wilshire | 171584 | 08/22/1944 | B | Retina follow-up, injection possible | V. Young |
| 2027-01-26 | 13:00 | Encino | 192597 | 02/05/1956 | C | Retina follow-up | V. Young |
| 2027-02-01 | 13:00 | Wilshire | 188462 | 03/03/1965 | C | Retina follow-up | V. Young |
| 2027-02-01 | 14:00 | Wilshire | 206608 | 08/28/1961 | B | Retina follow-up | V. Young |
| 2027-02-02 | 08:40 | Encino | 198806 | 06/14/1962 | A | Retina follow-up, injection possible | V. Young |
| 2027-02-02 | 11:20 | Encino | 175806 | 06/05/1966 | B | Retina follow-up, injection possible | V. Young |

**Sheet: Notes**

- Transition of Dr. S. Martin's patients to Dr. V. Young
- Dr. Martin's last clinic: Friday 11/13/2026. Dr. J. Grant covers through Sunday 11/29/2026.
- Dr. Young: Monday and Thursday Wilshire, Tuesday Encino, starting Monday 11/30/2026.
- Group A: flowsheet back-entry first. Groups B and C follow in December.
- Dates were assigned by template opening, in order of request. Printed 11/17/2026.

## young\_request.eml

[Open the file](inputs/young_request.eml) · email, 1 KB

```
From: "Victoria Young", MD <vyoung@mulhollandretinamg.com>
To: Jeanette Harrison <jharrison@mulhollandretinamg.com>
Cc: "Joseph Grant", MD <jgrant@mulhollandretinamg.com>
Date: Mon, 16 Nov 2026 18:22:10 -0800
Subject: Dr. Martin's patients, what I need on paper

Jeanette,

Thank you for taking this on. I will have about two minutes with each chart before I go into the room, so this is what would help.

One page for each patient, both eyes on it, in a single PDF. I think in pictures, so please give me the course as a graph: acuity and OCT thickness over time for each eye, with the injections marked and the drug identifiable. I would like to see from across the desk what worked and what did not.

Next to it, for each eye: how many injections of which drug, the first and the last, the interval the patient is on now, when the next one falls due by the last signed plan, and the date they are actually booked with me. Then anything else in the record that I would be sorry to find out about afterwards. Say where it comes from, so I can look it up.

I do not need the notes retyped and I do not need opinions on treatment.

A cover page of one page at most. If something in the data is not settled, tell me so plainly. I would sooner have a gap than a guess.

Victoria Young, MD
Mulholland Retina Medical Group
```
