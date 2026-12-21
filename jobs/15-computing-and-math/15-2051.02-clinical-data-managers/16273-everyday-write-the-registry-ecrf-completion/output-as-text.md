# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HART-CCG-01\_v1.0\_eCRF\_Completion\_Guidelines.docx

[Open the file](output/HART-CCG-01_v1.0_eCRF_Completion_Guidelines.docx) · Word document, 68 KB

**Hemodialysis Access Registry of Texas (HART)**

eCRF Completion Guidelines

| **Document control**          |                                       |
|-------------------------------|---------------------------------------|
| Document number               | HART-CCG-01                           |
| Version                       | 1.0                                   |
| Effective date                | 13-APR-2026                           |
| Protocol version and date     | Version 2.0, 20-FEB-2026              |
| eCRF version and release date | Version 1.0, released 10-MAR-2026     |
| Author                        | Kavita Russell, Clinical Data Manager |

##### Approval

| **Name**        | **Role**                               | **Signature** | **Date** |
|-----------------|----------------------------------------|---------------|----------|
| Arthur Hunt, MD | Registry medical director              |               |          |
| Marilyn Huang   | Sponsor program manager                |               |          |
| Carl Lynch      | Director, Data Management, Shoal Creek |               |          |

##### Revision history

| **Version** | **Effective date** | **What changed** |
|-------------|--------------------|------------------|
| 1.0         | 13-APR-2026        | First issue      |

##### Contents

[1. About this guide [3](#about-this-guide)](#about-this-guide)

[2. Who to contact [5](#who-to-contact)](#who-to-contact)

[3. Using Ledgerline EDC [5](#using-ledgerline-edc)](#using-ledgerline-edc)

[4. Rules for every form [5](#rules-for-every-form)](#rules-for-every-form)

[4.1 What you enter must match the chart [5](#what-you-enter-must-match-the-chart)](#what-you-enter-must-match-the-chart)

[4.2 Dates [5](#dates)](#dates)

[4.3 Numbers and units [6](#numbers-and-units)](#numbers-and-units)

[4.4 Missing information [6](#missing-information)](#missing-information)

[4.5 Protecting the patient's identity [6](#protecting-the-patients-identity)](#protecting-the-patients-identity)

[4.6 When data are due [7](#when-data-are-due)](#when-data-are-due)

[5. Visits and windows [8](#visits-and-windows)](#visits-and-windows)

[5.1 Which forms at which visit [8](#which-forms-at-which-visit)](#which-forms-at-which-visit)

[5.2 How days are counted [8](#how-days-are-counted)](#how-days-are-counted)

[5.3 Worked example: index procedure on April 14, 2026 [8](#worked-example-index-procedure-on-april-14-2026)](#worked-example-index-procedure-on-april-14-2026)

[5.4 When a visit is missed or falls outside the window [9](#when-a-visit-is-missed-or-falls-outside-the-window)](#when-a-visit-is-missed-or-falls-outside-the-window)

[5.5 What “since last visit” means [10](#what-since-last-visit-means)](#what-since-last-visit-means)

[6. Form by form [11](#form-by-form)](#form-by-form)

[6.1 Enrollment and Eligibility (ENR) [11](#enrollment-and-eligibility-enr)](#enrollment-and-eligibility-enr)

[6.2 Demographics and History (DEM) [13](#demographics-and-history-dem)](#demographics-and-history-dem)

[6.3 Index Access Procedure (ACC) [15](#index-access-procedure-acc)](#index-access-procedure-acc)

[6.4 Maturation Assessment (MAT) [17](#maturation-assessment-mat)](#maturation-assessment-mat)

[6.5 Follow-Up (FUP) [19](#follow-up-fup)](#follow-up-fup)

[6.6 Access Intervention (INT) [22](#access-intervention-int)](#access-intervention-int)

[6.7 Access Complication (ACE) [24](#access-complication-ace)](#access-complication-ace)

[6.8 Registry Exit (EXT) [26](#registry-exit-ext)](#registry-exit-ext)

[7. Corrections and queries [28](#corrections-and-queries)](#corrections-and-queries)

[Appendices [29](#appendices)](#appendices)

[Appendix A. Intervention, complication, both or neither? [29](#appendix-a.-intervention-complication-both-or-neither)](#appendix-a.-intervention-complication-both-or-neither)

[Appendix B. HART quick reference [33](#appendix-b.-hart-quick-reference)](#appendix-b.-hart-quick-reference)

#### 1. About this guide

This guide explains how to complete the electronic case report forms (eCRFs) for the HART registry. It is for site staff who enter data and for investigators who sign it. Keep the current version where everyone who enters data can reach it.

HART follows adults in Texas who have a new fistula or graft created in the arm for hemodialysis. It records whether the access becomes usable, what is done to keep it working and what goes wrong, for 12 months after the index procedure. The registry does not ask for any extra visit or test. You record what was done as part of usual care. There are 15 sites and the plan is to enroll 600 patients.

If this guide does not cover your situation, do not guess. Ask us. In this guide, “we” and “us” mean Shoal Creek Registry Services. Section 2 has the details.

**Words you will meet**

| **Word**                   | **What it means in HART**                                                                                 |
|----------------------------|-----------------------------------------------------------------------------------------------------------|
| **Access**                 | The fistula or graft used for dialysis. A catheter is not counted as an access in HART.                   |
| **Index access**           | The one new fistula or graft that brought the patient into the registry. Every form is about this access. |
| **Index procedure, Day 0** | The operation or procedure that created the index access, and the calendar date it was done               |
| **Session (intervention)** | One trip to the procedure room, however many things are done there                                        |
| **Cannulation**            | Putting the dialysis needle or needles into the access                                                    |
| **Run sheet**              | The dialysis unit's treatment record for one dialysis session                                             |
| **Patent**                 | Open, with blood flowing through it                                                                       |
| **Thrombosis, declot**     | Thrombosis is a clotted access. A declot is a procedure to clear it.                                      |
| **Stenosis**               | A narrowing in the access or the vessels joined to it                                                     |
| **Steal syndrome**         | The access takes too much blood from the hand, causing pain, coolness, numbness, weakness or tissue loss  |
| **Duplex**                 | An ultrasound that shows the vessel and measures the flow in it                                           |
| **Fistulogram, venogram**  | X-ray pictures of the access or veins, taken with contrast dye                                            |

**The eight forms and their codes**

| **Code** | **Form**                   | **In plain words**                            |
|----------|----------------------------|-----------------------------------------------|
| **ENR**  | Enrollment and Eligibility | Consent, and the entry rules                  |
| **DEM**  | Demographics and History   | Who the patient is                            |
| **ACC**  | Index Access Procedure     | How the access was made                       |
| **MAT**  | Maturation Assessment      | How the access looks at Week 6                |
| **FUP**  | Follow-Up                  | How the access is doing at Months 3, 6 and 12 |
| **INT**  | Access Intervention        | What was done about a problem                 |
| **ACE**  | Access Complication        | What went wrong                               |
| **EXT**  | Registry Exit              | When and why the patient left                 |

**Abbreviations**

| **Abbreviation** | **Meaning**                                                                                                                                          |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ASC**          | Ambulatory surgery center                                                                                                                            |
| **AV**           | Arteriovenous: joining an artery and a vein                                                                                                          |
| **AVF**          | Arteriovenous fistula. The patient's own vein is joined to an artery.                                                                                |
| **AVG**          | Arteriovenous graft. A tube of artificial or biologic material joins an artery to a vein.                                                            |
| **CMS-2728**     | The Medicare form the dialysis unit or nephrologist files when a patient starts treatment for kidney failure. It gives the start date and the cause. |
| **CMS-2746**     | The Medicare form the dialysis unit files when a dialysis patient dies                                                                               |
| **DRIL, RUDI**   | Two operations for steal syndrome. DRIL is distal revascularization with interval ligation. RUDI is revision using distal inflow.                    |
| **eCRF**         | Electronic case report form. Each on-screen form in the registry is one.                                                                             |
| **EDC**          | Electronic data capture. Ours is called Ledgerline EDC.                                                                                              |
| **ePTFE**        | Expanded polytetrafluoroethylene, the usual artificial graft material                                                                                |
| **ESKD**         | End-stage kidney disease                                                                                                                             |
| **HART**         | Hemodialysis Access Registry of Texas                                                                                                                |
| **HIPAA**        | Health Insurance Portability and Accountability Act, the federal privacy law                                                                         |
| **ID**           | Identification number. The registry ID is the only one used in HART.                                                                                 |
| **ND, UNK, NA**  | The missing-data reasons: Not done, Unknown, Not applicable (section 4.4)                                                                            |
| **TDAS**         | Texas Dialysis Access Society, the registry sponsor                                                                                                  |
| **TIA**          | Transient ischemic attack, or mini-stroke                                                                                                            |
| **UN**           | Typed in place of the day when a date is only partly known (section 4.2)                                                                             |

#### 2. Who to contact

[TABLE]

Use the registry ID only when you write or call. Never send a patient's name, record number or a copy of the chart.

#### 3. Using Ledgerline EDC

- You get your own login once your training certificate is on file. Do not share it. Everything entered under your login is recorded as yours.

- The system signs you out after 15 minutes without activity. Save before you step away.

- Each form shows its status: Not started (grey), Incomplete (yellow), Complete (green), Query open (red flag), Signed (blue lock).

- You can save a form that is not finished. It stays yellow until every required item has a value or a missing-data reason.

- On the screen, a red asterisk marks a required item. Round buttons take one answer. Square boxes take as many as apply. Grey boxes fill in by themselves.

- Some items stay hidden until an earlier answer makes them appear. This guide says when. If you cannot see an item, check the earlier answer.

#### 4. Rules for every form

##### 4.1 What you enter must match the chart

Enter only what you can point to in the source record. If the information comes from a conversation, write it in the chart first.

##### 4.2 Dates

Enter dates as DD-MMM-YYYY, for example 14-APR-2026.

**Never guess a day or a month.** Some dates may be partly unknown. Type **UN** for an unknown day and **UNK** for an unknown month:

| **What the chart says** | **Enter**                                                         |
|-------------------------|-------------------------------------------------------------------|
| March 2019              | UN-MAR-2019                                                       |
| 2019                    | UN-UNK-2019                                                       |
| No year anywhere        | Leave the date empty, click the flag and choose UNK (section 4.4) |

[TABLE]

##### 4.3 Numbers and units

Read the unit on the report before you type the number. Convert if you need to, and round to the decimals shown.

| **Item**                               | **Enter in**         | **If the source uses** | **Do this** | **Example**             |
|----------------------------------------|----------------------|------------------------|-------------|-------------------------|
| Height (DEM05)                         | cm, whole number     | inches                 | × 2.54      | 65 in = 165 cm          |
| Weight (DEM06)                         | kg, 1 decimal        | pounds                 | ÷ 2.2046    | 178 lb = 80.7 kg        |
| Vessel diameters (ACC08, ACC09, MAT08) | mm, 1 decimal        | cm                     | × 10        | 0.54 cm = 5.4 mm        |
| Access flow (MAT07)                    | mL/min, whole number | L/min                  | × 1000      | 0.72 L/min = 720 mL/min |

##### 4.4 Missing information

Do not leave a required item empty, and do not type "N/A" or zeros to fill it. Click the flag beside the item and choose a reason:

| **Reason**        | **Use it when**                                                       |
|-------------------|-----------------------------------------------------------------------|
| ND Not done       | The test or measurement was not performed                             |
| UNK Unknown       | It was probably done or known, but you have looked and cannot find it |
| NA Not applicable | The item does not apply to this patient                               |

**When the item has its own answer for this, use that answer, not the flag:** Declined / not recorded (DEM03, DEM04), Unknown (DEM07, EXT03) and Not documented (MAT09).

**Two dates are optional:** FUP06 and FUP10. If there is nothing to report, leave them empty. They need no reason.

##### 4.5 Protecting the patient's identity

The registry ID is the only way a patient is identified in the EDC. **Never** enter any of these, anywhere, including free-text boxes and query replies:

- Names

- Medical record numbers

- Social Security numbers

- Full dates of birth (the year alone goes in DEM01)

- Addresses

- Telephone numbers

Keep your site's list linking registry IDs to patients in a secure place, outside the EDC.

##### 4.6 When data are due

| **What**                                                                                         | **Due**                                                                                                     |
|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Baseline forms: Enrollment and Eligibility, Demographics and History, Index Access Procedure** | 10 business days after the index procedure or the consent date, whichever is later                          |
| **Maturation Assessment and Follow-Up**                                                          | 10 business days after the visit date. If the visit was not done, 10 business days after the window closes. |
| **Access Intervention and Access Complication**                                                  | 5 business days after **your site learns** of the event, even if it happened somewhere else or months ago   |
| **Registry Exit**                                                                                | 10 business days after your site learns that the patient has left the registry                              |
| **Answers to queries**                                                                           | 10 business days after the query opens                                                                      |
| **Investigator signature (EXT06)**                                                               | 30 calendar days after the rest of the Registry Exit form is complete                                       |

**Counting business days.** Count Monday to Friday, starting with the next business day after the event. Do not skip public holidays. That way your date is never too late.

#### 5. Visits and windows

##### 5.1 Which forms at which visit

[TABLE]

##### 5.2 How days are counted

- **The day of the index procedure is Day 0.** The day after it is Day 1.

- For a two-stage fistula, Day 0 is the day of the **first** stage.

- A window includes its first and last days.

- Windows do not move for weekends or holidays.

- To find a date in a spreadsheet, add the day number to the index date. 14-APR-2026 plus 42 is 26-MAY-2026.

##### 5.3 Worked example: index procedure on April 14, 2026

Day 0 is Tuesday, 14-APR-2026. The patient can sign consent and HIPAA authorization on any date from **15-MAR-2026** (Day -30) to **28-APR-2026** (Day 14).

[TABLE]

Here is how the year might go for this patient, with each due date:

| **What happens**                                                                                                                          | **Forms**     | **Due**                                                                             |
|-------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------------------------------------|
| Consent signed 07-APR-2026, procedure 14-APR-2026. The procedure is later, so count from it.                                              | ENR, DEM, ACC | 28-APR-2026                                                                         |
| **Or** consent signed after the procedure, on 24-APR-2026 (Day 10). Consent is later, so count from it.                                   | ENR, DEM, ACC | 08-MAY-2026                                                                         |
| Access examined 26-MAY-2026 (Day 42)                                                                                                      | MAT           | 09-JUN-2026                                                                         |
| Month 3 clinic visit 14-JUL-2026 (Day 91)                                                                                                 | FUP           | 28-JUL-2026                                                                         |
| The access clots and is declotted at another hospital on 22-JUL-2026. Nobody tells you. You find out at the Month 6 visit on 08-OCT-2026. | INT, ACE      | 15-OCT-2026. This is 5 business days after you learned of it. **You are not late.** |
| Month 6 clinic visit 08-OCT-2026 (Day 177)                                                                                                | FUP           | 22-OCT-2026                                                                         |
| Month 12 clinic visit 14-APR-2027 (Day 365). This is also the exit date.                                                                  | FUP, EXT      | 28-APR-2027                                                                         |
| Exit form finished 28-APR-2027, ready for signature                                                                                       | EXT06         | 28-MAY-2027 (30 calendar days)                                                      |

##### 5.4 When a visit is missed or falls outside the window

1.  **Look for something dated inside the window.** For a follow-up, use a dialysis unit record, phone contact or chart entry. For Week 6, it must be an examination of the access.

2.  **If you find it,** the visit is done. Use the date of that record as the visit date. If there are several, use a clinic visit first, then the record closest to the target day. The 10 business days count from that date, so look as soon as a visit is missed.

3.  **If you find nothing,** answer No to “done” and give the reason. Do not enter findings from outside the window.

4.  **Either way,** if you learn of an intervention or complication, enter it on its own form. Those forms have no window.

**With real dates.** The patient above misses Month 3 and comes in on 10-AUG-2026 (Day 118). The window closed on 03-AUG-2026. The dialysis unit has run sheets from inside the window, and the one closest to the target day is 14-JUL-2026 (Day 91). Answer FUP01 Yes, FUP03 14-JUL-2026 and FUP04 Dialysis unit record. Fill in the form as things stood on that date. If there were no record at all from 22-JUN-2026 to 03-AUG-2026, you would answer FUP01 No and FUP02 Seen outside window only, and the form would be due 17-AUG-2026.

##### 5.5 What “since last visit” means

It means since the last **follow-up that was done**. The Week 6 assessment does not count as a follow-up.

| **You are completing**             | **Look back to**                                                 | **For the patient above**   |
|------------------------------------|------------------------------------------------------------------|-----------------------------|
| Month 3                            | Day 0                                                            | 14-APR-2026                 |
| Month 6, Month 3 was done          | The Month 3 follow-up date                                       | 14-JUL-2026                 |
| Month 6, Month 3 was **not** done  | Day 0                                                            | 14-APR-2026                 |
| Month 12, Month 6 was done         | The Month 6 follow-up date                                       | 08-OCT-2026                 |
| Month 12, Month 6 was **not** done | The Month 3 follow-up date, or Day 0 if that was not done either | 14-JUL-2026, or 14-APR-2026 |

#### 6. Form by form

The forms are in the same order as on the screen. Every item is required once it appears, except the ones the system fills in (ENR01, ENR02, ENR13) and the two optional dates (FUP06, FUP10).

Under “Watch out for” you will find the mistakes that are easiest to make, most of them seen in the pilot, then the messages the system may show. Unless marked **Form will not save**, a message lets you save the form but opens a query.

##### 6.1 Enrollment and Eligibility (ENR)

**Purpose:** To record consent and show that the patient meets every entry rule.

**When to complete it:** Start it when the patient signs consent: enter ENR03 and ENR04 and save. Answer ENR05 to ENR12 after the access has been created, because Inclusions 3 and 4 cannot be known before then. The form stays yellow in between, and that is fine. It is due 10 business days after the index procedure or the consent date, whichever is later.

**Where to look:** Signed consent form and HIPAA authorization; pre-operative clinic note; nephrology or transplant note; operative note; your site's list linking registry IDs to patients.

[TABLE]

**Watch out for:**

- **The direction of the questions.** To be eligible, all four inclusions are Yes and all three exclusions are **No**.

- **Patients who turn out not to be eligible.** Keep this form, with the true answers. Complete no other form, not even Registry Exit.

- **Forcing an answer.** Never change a true answer to clear a message. If the patient is not eligible and the form will not save, call EDC Support.

**Messages you may see**

| **Message**                                                                                      | **What to do**                                                                                                                                         |
|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Consent date cannot be in the future. **(Form will not save)**                                   | Correct the date. Check the year first.                                                                                                                |
| Consent date is outside the allowed period around the index procedure. Please verify both dates. | Check ENR03 and ACC01 against the signed consent and the operative note. If both are right, the patient does not meet Inclusion 4. Answer No to ENR08. |
| Patient does not meet eligibility. Remaining forms will not open. **(Form will not save)**       | Check for a wrong button. If the answers are true, stop here and see “Patients who turn out not to be eligible” above.                                 |

##### 6.2 Demographics and History (DEM)

**Purpose:** To describe the patient as they were on the day of the index procedure.

**When to complete it:** Baseline. Due 10 business days after the index procedure or the consent date, whichever is later.

**Where to look:** CMS-2728 (first dialysis date and cause of kidney failure; ask the dialysis unit for a copy); run sheet for the last dialysis session before the procedure (weight); pre-operative history and physical; nephrologist's note; discharge medication list from the index procedure.

[TABLE]

**Watch out for:**

- **Pounds entered as kilograms.** The system warns you only outside 35.0 to 180.0. A weight of 150 lb typed as 150 looks like a possible kg weight and **no message appears**. Read the unit every time.

- **The pre-dialysis weight.** The run sheet shows two weights. Use the one taken **after** dialysis.

- **January 1 as a stand-in.** If the chart says only “2020”, enter UN-UNK-2020. Never 01-JAN-2020.

- **Failed fistulas left out of DEM13.** A fistula that never worked still counts.

**Messages you may see**

| **Message**                                                                                     | **What to do**                                                                                                |
|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Year of birth gives an unusual age. Please verify.                                              | Appears if the patient was under 18 or over 95 at consent. Look for a typing slip, such as 2049 for 1949.     |
| Height is outside the expected range in cm. Please verify value and unit.                       | Expected range is 120 to 210. Check that you did not enter inches.                                            |
| Weight is outside the expected range in kg. Please verify value and unit.                       | Expected range is 35.0 to 180.0. Check that you did not enter pounds.                                         |
| First hemodialysis is after the index procedure but status is 'On hemodialysis'. Please verify. | Check DEM10 and ACC01. If dialysis really began after the procedure, change DEM09 to Not yet on hemodialysis. |
| 'None of these' cannot be combined with another condition. **(Form will not save)**             | In DEM11, clear None of these, or clear the conditions.                                                       |
| 'None' cannot be combined with a medication. **(Form will not save)**                           | In DEM15, clear None, or clear the medications.                                                               |

##### 6.3 Index Access Procedure (ACC)

**Purpose:** To record how, where and when the index access was created. Its date, ACC01, sets every visit window.

**When to complete it:** Baseline. Due 10 business days after the index procedure or the consent date, whichever is later. For a planned two-stage fistula, complete everything else on time, save the form without ACC07, and come back when the second stage is done.

**Where to look:** Operative or procedure note for the **first** stage; pre-operative vein mapping or ultrasound report; graft implant record; discharge summary. For ACC07, the second operative note.

[TABLE]

**Watch out for:**

- **The second-stage date entered as Day 0.** This moves every window. Find the first operative note.

- **A planned second stage entered as an intervention.** It belongs in ACC07 only.

- **The wrong arm.** Left and right are easy to click by mistake. Read the note once more before you save.

**Messages you may see**

| **Message**                                                                        | **What to do**                                                                                        |
|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Access type and configuration do not agree. Please verify.                         | A graft type was chosen with a fistula configuration, or the other way round. Correct ACC02 or ACC04. |
| Second stage date must be after the index procedure. **(Form will not save)**      | Check that ACC01 is the first stage and ACC07 is the second.                                          |
| Vessel diameter is outside the expected range in mm. Please verify value and unit. | Expected range is 1.0 to 10.0. A value such as 0.3 is usually centimeters. Multiply by 10.            |
| A procedural complication is reported but no Access Complication form was found.   | ACC12 is Yes. Add the Access Complication form, or correct ACC12.                                     |

##### 6.4 Maturation Assessment (MAT)

**Purpose:** To record how the new access looks, feels and measures about six weeks after it was created.

**When to complete it:** Week 6: target Day 42, window Day 28 to Day 56. Due 10 business days after the examination date. If it was not done, 10 business days after Day 56.

**Where to look:** Clinic note with an examination of the access; dialysis unit record of an access examination; vascular lab or duplex ultrasound report.

[TABLE]

**Watch out for:**

- **Centimeters and liters.** Vascular labs often report vein size in cm and flow in L/min. The form wants mm and mL/min.

- **Working out maturation yourself.** You do not need to. Enter the measurements and the coordinating center does the rest.

- **Visits outside the window.** Do not enter findings from Day 27 or earlier, or Day 57 or later. See section 5.4.

**Messages you may see**

| **Message**                                                                                    | **What to do**                                                                                                   |
|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| Examination date is outside the Week 6 window. Please verify, or mark the assessment Not done. | Check the date. If it is right, look for an examination inside the window. If there is none, change MAT01 to No. |
| Ultrasound date is outside the Week 6 window. Please verify.                                   | Check the date. If it is right and there was no scan inside the window, change MAT05 to No.                      |
| Flow volume is outside the expected range in mL/min. Please verify value and unit.             | Expected range is 100 to 4000. A value such as 0.72 is L/min. Multiply by 1000.                                  |
| Vein diameter is outside the expected range in mm. Please verify value and unit.               | Expected range is 2.0 to 20.0. A value such as 0.54 is cm. Multiply by 10.                                       |

##### 6.5 Follow-Up (FUP)

**Purpose:** To record how the index access is being used, and what has happened to it since the last follow-up.

**When to complete it:** Month 3 (Day 69 to 111), Month 6 (Day 150 to 210) and Month 12 (Day 320 to 410). Due 10 business days after the follow-up date. If it was not done, 10 business days after the window closes. A clinic visit is not essential. A dialysis unit record, phone contact or chart entry inside the window is enough.

**Where to look:** Clinic note; dialysis run sheets, especially for FUP05 to FUP08; dialysis unit nursing notes and catheter record; phone contact note in the chart; letters, procedure reports and discharge summaries from other hospitals.

[TABLE]

**Worked example: finding FUP06 and FUP08.** The patient from section 5.3 dialyzes three times a week. The run sheets show:

| **Tuesday**        | **Thursday**       | **Saturday**       |
|--------------------|--------------------|--------------------|
| 09-JUN two needles | 11-JUN one needle  | 13-JUN two needles |
| 16-JUN one needle  | 18-JUN one needle  | 20-JUN two needles |
| 23-JUN one needle  | 25-JUN two needles | 27-JUN two needles |
| 30-JUN two needles | 02-JUL two needles | 04-JUL two needles |
| 07-JUL two needles | 09-JUL two needles | 11-JUL two needles |

1.  **FUP06** is the first two-needle day: **09-JUN-2026**.

2.  Start counting on that day. The 28 days run from 09-JUN to 06-JUL. There were 12 sessions and 8 used two needles. That is 67%, which is not enough.

3.  Move to the next two-needle day, 13-JUN. The 28 days run from 13-JUN to 10-JUL. There were 12 sessions and 9 used two needles. That is 75%, which passes.

4.  **FUP08** is day 28 of that period: **10-JUL-2026**. It does not have to be a dialysis day. At the Month 3 visit on 14-JUL-2026, FUP07 is Yes, first met since last visit.

Three sessions a week is 12 in 28 days, so at least 9 must use two needles. If sessions were missed, use the number actually held. For example, 8 of 10 is 80%, which passes.

**Watch out for:**

- **The wrong “last visit”.** At Month 3, look back to Day 0, not to Week 6. At Month 6 and Month 12, look back to the last follow-up that was **done**. See section 5.5.

- **No-shows and late visits.** Look for a record inside the window first. If there is none, answer No and give the reason. Do not enter the late visit, even though its date is true. See section 5.4.

- **A catheter that is “in but not used”.** FUP09 is Yes.

- **A change to peritoneal dialysis, or recovered kidney function.** The patient stays in unless the access has been abandoned.

**Messages you may see**

| **Message**                                                                                 | **What to do**                                                                                                                             |
|---------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Follow-up date is outside the visit window. Please verify, or mark the follow-up Not done.  | Check the date. If it is right, look for a record inside the window. If there is none, change FUP01 to No.                                 |
| Maturation date must be at least 27 days after first two-needle cannulation. Please verify. | FUP08 is too early. You may have entered the first day of the 28-day period, or the first two-needle day. Count again from the run sheets. |
| An intervention is reported but no Access Intervention form was found for this period.      | Add the Access Intervention form. If it was imaging only, change FUP12 to No and FUP11 to Yes.                                             |
| A complication is reported but no Access Complication form was found for this period.       | Add the Access Complication form, or correct FUP13.                                                                                        |
| The access is reported as abandoned but the Registry Exit form has not been started.        | Complete Registry Exit, or correct FUP14.                                                                                                  |

##### 6.6 Access Intervention (INT)

**Purpose:** To record what was done to treat a problem with the index access.

**When to complete it:** Each time there is an intervention, from Day 0 to the date of exit. **One form per session.** A session is one trip to the procedure room, however many things are done. A second trip is a second form, even on the same day. Due 5 business days after your site learns of it.

**Where to look:** Procedure or operative note; access center report; angiogram report; hospital discharge summary. If it was done elsewhere, ask for the procedure note.

[TABLE]

**Watch out for:**

- **Splitting one session.** Balloon, stent and declot in one sitting is **one** form with three boxes checked.

- **Imaging alone.** A fistulogram, venogram or duplex with no treatment is **not** an intervention. Do not complete this form. Answer Yes to FUP11 at the next follow-up.

- **A planned second stage.** Not an intervention. Enter the date in ACC07.

- **Catheters.** Placing, exchanging or removing a dialysis catheter is not an intervention, even over a wire.

- **Forgetting the other form.** If you treated a complication (a clot, steal, infection, aneurysm or bleeding), you need an Access Complication form too. Appendix A has examples.

- **Old news.** If you find out late about a procedure done elsewhere, you are not late. The 5 days start when your site learns of it.

**Messages you may see**

| **Message**                                                                             | **What to do**                                                                                                                                                                   |
|-----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Two intervention forms have the same date. Please confirm these were separate sessions. | If it was one session, keep one form with every procedure checked, and ask us about removing the other. If there really were two trips, say so and name the two procedure notes. |
| Main reason is thrombosis but the access is recorded as not thrombosed. Please verify.  | Check the procedure note. If the access was clotted, change INT03 to Yes. If it was narrowed but open, change INT02.                                                             |
| The access was thrombosed but no thrombosis is recorded on an Access Complication form. | Add an Access Complication form, type Thrombosis.                                                                                                                                |

##### 6.7 Access Complication (ACE)

**Purpose:** To record what went wrong with the index access, whether or not it needed a procedure.


… (the rest is in the original file)
