# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-13\_Fatima\_TrialLedger\_build\_1.3.eml

[Open the file](inputs/2026-07-13_Fatima_TrialLedger_build_1.3.eml) · email, 2 KB

```
From: Fatima Santos <fatima.santos@reedybendregistry.com>
To: Alexis Mills <alexis.mills@reedybendregistry.com>
Date: Mon, 13 Jul 2026 15:18:00 -0400
Subject: Re: can we change the forms before the guide goes out?

Hi Alexis,

Sorry, no. Build 1.3 is frozen until release 1.4, which is planned for 21
September, after the interim cut. So the guide has to live with the forms as
they are. The spec workbook I put in the folder is current. Things people trip
on:

- There is no Closure Confirmation folder. It comes in 1.4. Until then a visit
  that isn't on the schedule goes in an Unscheduled Visit folder. You can add
  Wound Measurement, Closure and the logs from inside it. In 1.4 I will move
  confirmation visits across by searching the reason text, so please get people
  to type exactly the same thing.

- Partial dates work on the fields marked "Partial OK" in the spec. Type
  UN-MAR-2026 or UN-UNK-2026. Ulcer onset is not one of them. It was built
  as a full date and the fix is in 1.4.

- Any field can be marked missing (right-click, Mark missing): ND not done, UNK
  unknown, NA not applicable. That satisfies "required" and the form will save
  as complete.

- Comments: one box per form, 250 characters. Since 1.3 they come out in the
  export as their own table, with participant, visit and form attached. I can
  read them by program if the wording is fixed. If it's free text, nobody will.

- Visibility is by form, not by field. If a role can open a form it can see
  everything on it, including comments, query replies and the audit trail. The
  audit trail keeps the old value, so clearing a comment does not hide it.
  I can lock a whole form away from a role at one clinic if I'm asked, but I
  need the sponsor's OK.

- Saving an Adverse Event form with Serious = Yes sends the alert to Frank and
  to us straight away. It doesn't wait for the form to be complete. You can save
  with only the term, start date, Serious and the aware date, and mark the rest
  later.

- Measurement status = Closed grays out length, width and depth. That is how it's
  meant to work.

Reasons for change are a fixed list: Transcription error, New information,
Source corrected, Guide change.

Fatima
```

## 2026-07-13\_Hassan\_what\_I\_need\_from\_the\_data.eml

[Open the file](inputs/2026-07-13_Hassan_what_I_need_from_the_data.eml) · email, 2 KB

```
From: Hassan Dixon <hassan.dixon@reedybendregistry.com>
To: Alexis Mills <alexis.mills@reedybendregistry.com>
Date: Mon, 13 Jul 2026 09:42:00 -0400
Subject: STRIDE: what I need from the data

Alexis,

You asked what the analysis does with each field. Short version, from Friday's
extract (10 July, everyone at all eight clinics):

Dates. I impute partial dates myself, under rules in the analysis plan that
differ by field. I can only do that if I can see which ones are partial. Of 212
medical history start dates, 71 are the 15th of a month and 38 are 1 July.
That is just over half. I can't tell the real ones from the others. The start
dates that matter most to me are ulcer onset, because 12 weeks is the
cut-point in the model, and adverse events and antibiotics, because I need to
know which came first. Medical history I mostly use as yes/no.

Closure. I take the first observed date and the confirmed date and count the
days. 14 or more is fine (the 1st to the 15th counts). More than 21 is fine for
me too, it is only a deviation. Any open measurement in between cancels it. I
read the measurement status field for open and closed, and I set the area to
zero myself when it says closed. There are 17 measurements at 0.1 x 0.1, which
to me are open ulcers.

Area. For a divided ulcer I can add up pieces if each comes in as its own row
with its own length and width and a label I can pick up in code. I can't do
anything with a single length and width that someone has worked out to hit the
total.

Debridement. This one bothers me. Percent reduction compares each visit with
Baseline. For people whose Baseline was measured before debridement I would
much rather clinics kept measuring before debridement through Week 12, so each
person is compared with themselves. Could the guide say that?

Missing. Leave it missing and say why. No 0, no 99, no estimates.

The interim cut is 28 August. Whatever is going to be put right needs to be
right by then.

Hassan
```

## RBR-DOC-004\_site\_facing\_guides\_v3.docx

[Open the file](inputs/RBR-DOC-004_site_facing_guides_v3.docx) · Word document, 37 KB

#### RBR-DOC-004: How we write site-facing guides

Reedy Bend Registry Services, LLC. Version 3, 9 February 2026. Owner: Gloria Yang.

##### 1. What this covers

Any guide, manual or work instruction we issue to people at a clinic. Our internal procedures follow RBR-DOC-001.

##### 2. Document control

- Number completion guides as study name, ECG, version. The current STRIDE guide is STRIDE-ECG v1.0, so its replacement is STRIDE-ECG v2.0.

- Put the number, version, status and page number on every page.

- Status reads "Draft for client review" until the client has signed. Leave the effective date and the signature lines blank. We do not fill these in for anyone.

- State which protocol version and which EDC build the guide was written against.

- Include a revision history that tells a coordinator what changed in what they do, not just which section moved.

##### 3. Layout

- US Letter. Body text 10.5 point or larger, tables 9 point or larger. Clinics print on black and white printers, so do not rely on color.

- One section per form, in the order a clinic meets the forms. Each starts with who completes it, when, and from what source.

- Use the field label as it appears on screen, with the field code in brackets the first time. Clinics search by label. We search by code.

- You do not have to list fields that need no explanation one by one. A sentence that covers them is enough.

- A worked example for anything people get wrong. Made-up data only, from clinic 99.

##### 4. Wording

- Tell the reader what to do. One action per sentence.

- Say who does it. "The assessor enters" is better than "should be entered".

- Explain a rule in a few words if people are likely to resist it.

- Mark a temporary instruction "INTERIM" and say what will end it.

- Where the clinic must contact us, say so and use the study mailbox: stride@reedybendregistry.com.

##### 5. Before it goes out

A second person at Reedy Bend reads it against the protocol and the EDC build. The client reviews and signs. Clinics acknowledge receipt, and the old version is withdrawn on the effective date.

## STRIDE-ECG\_v1.0\_completion\_guide.docx

[Open the file](inputs/STRIDE-ECG_v1.0_completion_guide.docx) · Word document, 39 KB

#### STRIDE-DFU eCRF Completion Guide

STRIDE-ECG v1.0. Effective 5 January 2026. Written against protocol version 1.0 and TrialLedger build 1.0.

##### 1. Introduction

This guide helps clinic staff complete the electronic case report form (eCRF) for STRIDE-DFU in TrialLedger. Please keep it in the study binder. Enter data within 5 business days of each visit. Questions go to stride@reedybendregistry.com.

##### 2. Logging in

You will receive a user name by email after training. There are three clinic roles: Coordinator, Investigator and Blinded Assessor. Do not share your password. Your login is your electronic signature.

##### 3. General rules

- Dates are entered as DD-MMM-YYYY.

- If the day is not known, enter 15. If the month and day are not known, enter 01-JUL of the year. This keeps the system from raising a query.

- Times are not collected in this study.

- Do not leave required fields empty. If you do not have the value, put your best estimate and explain in the comment box.

- If a visit is missed, leave its forms blank. They will be cleared at the end of the study.

- If you make a mistake, change the value and choose a reason from the list.

##### 4. Screening forms

Informed Consent: enter the date on the signature page. Demographics: year of birth only. Eligibility: answer every criterion. The investigator must sign.

Medical History: list conditions that are active or were treated in the last five years. One condition per line. Enter the diagnosis, not the medication.

Vitals and Labs: HbA1c as a percentage. Perfusion: ABI of the study foot. If over 1.40, also enter the TBI.

Baseline Ulcer: choose the index ulcer (the largest eligible one). Enter the date it started. The participant will usually know roughly. Use the general rule for unknown days.

##### 5. Visit forms

###### 5.1 Wound Measurement

- Measured by the blinded assessor at every visit.

- Length is measured head to toe (12 to 6 o'clock). Width is measured side to side (3 to 9 o'clock).

- Measure when the dressing comes off, before any debridement.

- If length comes out smaller than width the system will ask you to check.

- If the ulcer has closed, the size fields will not take a zero. Enter 0.1 for length and width.

- Use the comment box for anything that helps us interpret the measurement, for example whether matrix was still in place.

- Upload the photo.

###### 5.2 Standard Care and Device Application

Complete Standard Care at every visit. Complete Device Application each time matrix is applied. Peel the lot sticker from the box and keep it in the chart. Enter the lot number, size, sheets opened and the percentage discarded.

###### 5.3 Closure

- Date closure first observed: the date the ulcer closed. If the participant can tell you the day it closed at home, use that.

- Closure confirmed: if it is still closed at the next visit, enter the date of that visit.

- If it opens again, tell us.

##### 6. Running logs

###### 6.1 Adverse Events

- Record events from the date of randomization.

- Record hospital admissions and amputations as adverse events.

- Severity and whether the event was serious must both be completed.

- If the relationship to study treatment is not stated in the notes, choose Not related.

- For serious events, complete the form when you have the discharge summary, so that the information is complete.

###### 6.2 Concomitant Medications

Record every medication, vitamin and over-the-counter product from 30 days before Screening. One line per medication. A change in dose is a new line.

###### 6.3 Procedures, Additional Ulcers, Unscheduled Visits, Deviations

Complete one line or form each time. For deviations, describe what happened in full, including the treatment involved.

##### 7. End of study

Complete when the participant finishes Week 24 or leaves early. If a participant withdraws, give the reason in their own words where you can.

##### 8. Queries

Queries appear as a flag beside the field. Read the query, check the chart, and either correct the value or explain why it is right. Please answer within 10 business days.

##### Revision history

| **Version** | **Date**       | **Change**  |
|-------------|----------------|-------------|
| 1.0         | 5 January 2026 | First issue |

## STRIDE\_Amendment\_1\_summary\_of\_changes.docx

[Open the file](inputs/STRIDE_Amendment_1_summary_of_changes.docx) · Word document, 38 KB

#### STRIDE-DFU (PLPN-2025-02)

##### Amendment 1: Summary of Changes, version 1.0 to version 2.0

Date: 11 May 2026. Prepared by the Piedmont Limb Preservation Network for clinics and their review boards. Text that is not listed here is the same in both versions.

##### Why we amended

In the first four months we saw closures being confirmed too early at some clinics and, because the every-two-weeks visits leave gaps, too late at others. Clinics also asked us when to measure a wound that is being debrided, and told us the medication list was a burden for very little use. The safety board asked that events during the run-in be captured.

##### Changes that affect what clinics do or record

| **No.** | **Section** | **Version 1.0 text**                                                                                                        | **Version 2.0 text**                                                                                                                                                                 | **Who and when it applies to**                                                                                           |
|---------|-------------|-----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| 1       | 4.3         | "Each clinic names at least one blinded assessor on its delegation log."                                                    | "Each clinic names at least one blinded assessor and one backup on its delegation log."                                                                                              | Clinic, from activation                                                                                                  |
| 2       | 7.1, 7.6    | "Closure is confirmed at the next scheduled visit that falls at least 14 days after closure was first observed."            | Closure is confirmed at a Closure Confirmation Visit held 14 to 21 days after closure was first observed. A scheduled visit in that period serves as the Closure Confirmation Visit. | Closures first observed on or after the clinic's activation date                                                         |
| 3       | 7.3         | No statement on debridement.                                                                                                | Where sharp debridement is performed at a visit, measurements are taken after debridement, once bleeding is controlled.                                                              | All participants, at every visit on or after the clinic's activation date                                                |
| 4       | 7.10        | "Record all medications, including vitamins and over-the-counter products, taken from 30 days before Screening to Week 24." | Six named groups, plus any medication given to treat an adverse event.                                                                                                               | All participants, from activation. Entries already made are kept. Those outside the six groups need no further updating. |
| 5       | 8.2         | "Adverse events are collected from the date of randomization to the Week 24 visit or early withdrawal."                     | Adverse events are collected from the date the participant signs consent to the Week 24 visit or early withdrawal.                                                                   | Participants who sign consent on or after the clinic's activation date                                                   |

##### Administrative changes

- Section 9: wording of the ulcer duration covariate made consistent with the analysis plan (12 weeks or less; more than 12 weeks). No change to the method.

- Title page: Karen Kelly replaces the previous program manager.

- Synopsis: date of the interim data cut added (28 August 2026).

- Typographical corrections in sections 2 and 5.

##### Consent form

The consent form changes in one paragraph, to describe the extra visit after closure. Current participants sign the revised form at their next visit after activation.

## STRIDE\_clinic\_status\_2026-07-10.xlsx

[Open the file](inputs/STRIDE_clinic_status_2026-07-10.xlsx) · Excel workbook, 6 KB

**Sheet: Clinics 10 July**

| Clinic | Name | City | Review board | Lead coordinator | Protocol 1.0 activated | Amendment 1 sent to board | Amendment 1 approved | Amendment 1 activation letter | Consented | Randomized | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Paris Mountain Foot and Ankle | Greenville | Central, independent | Doris Tucker | 2026-01-12 | 2026-05-14 | 2026-05-28 | 2026-06-03 | 11 | 9 |   |
| 02 | Pacolet Wound Center | Spartanburg | Central, independent | see delegation log | 2026-01-12 | 2026-05-14 | 2026-06-04 | 2026-06-09 | 10 | 9 |   |
| 03 | Foothills Podiatry Group | Anderson | Central, independent | Cheyenne Hansen | 2026-01-19 | 2026-05-14 | 2026-06-04 | 2026-06-10 | 13 | 11 |   |
| 04 | Keowee Medical Center Wound Clinic | Seneca | Hospital | see delegation log | 2026-02-09 | 2026-05-28 | 2026-07-09 |   | 8 | 7 | Approval letter received 10 July. Stamped consent form still to come |
| 05 | Saluda Valley Foot Care | Greenwood | Central, independent | see delegation log | 2026-01-26 | 2026-05-21 | 2026-06-16 | 2026-06-22 | 9 | 8 |   |
| 06 | St. Brendan Hospital Limb Clinic | Columbia | Hospital | Nicole Ortega | 2026-02-16 | 2026-06-02 |   |   | 8 | 7 | On the agenda for 21 July |
| 07 | Table Rock Wound and Hyperbaric | Easley | Central, independent | see delegation log | 2026-02-02 | 2026-05-14 | 2026-06-09 | 2026-06-15 | 9 | 8 |   |
| 08 | Catawba Limb Salvage Clinic | Rock Hill | Hospital | see delegation log | 2026-02-23 | 2026-07-01 |   |   | 5 | 4 | Board asked for a cover letter. Resubmitted 1 July |

## STRIDE\_eCRF\_spec\_build\_1.3.xlsx

[Open the file](inputs/STRIDE_eCRF_spec_build_1.3.xlsx) · Excel workbook, 18 KB

**Sheet: Forms**

| Order | Form code | Form name on screen | Folder | Repeats | Coordinator | Investigator | Blinded Assessor | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | SV | Visit Date | Every visit | No | Enter | View | View |   |
| 2 | IC | Informed Consent | Screening | No | Enter | View | View |   |
| 3 | DM | Demographics | Screening | No | Enter | View | View |   |
| 4 | IE | Eligibility | Screening, Baseline | No | Enter | Enter, sign | View | Completed at Screening, rechecked at Baseline |
| 5 | MH | Medical History | Running logs | Log | Enter | View | View |   |
| 6 | VL | Vitals and Labs | Screening, Week 12 | No | Enter | View | View |   |
| 7 | PV | Perfusion | Screening | No | Enter | View | View |   |
| 8 | BU | Baseline Ulcer | Screening | No | Enter | View | View |   |
| 9 | WM | Wound Measurement | Every visit | No | View | View | Enter | One per visit folder |
| 10 | RN | Randomization | Baseline | No | Enter | Enter | No access | Shows assigned arm |
| 11 | SC | Standard Care | Baseline to Week 12 | No | Enter | View | No access |   |
| 12 | DA | Device Application | Baseline to Week 12 | Log | Enter | View | No access | Opens only for participants assigned to matrix |
| 13 | HL | Closure | Running logs | Log | View | View | Enter | New line for each new first observation |
| 14 | AU | Additional Ulcers | Every visit | Log | View | View | Enter |   |
| 15 | AE | Adverse Event | Running logs | Log | Enter | Enter, sign | No access | Alert on save when Serious = Yes |
| 16 | CM | Concomitant Medications | Running logs | Log | Enter | View | View |   |
| 17 | PR | Procedures | Running logs | Log | Enter | View | View |   |
| 18 | UV | Unscheduled Visit | Unscheduled | Yes | Enter | View | View | Opens an unscheduled folder |
| 19 | DV | Protocol Deviation | Running logs | Log | Enter | Enter | View |   |
| 20 | ES | End of Study | End of Study | No | Enter | Enter, sign | View |   |

**Sheet: Fields**

| Form | Field code | Label on screen | Type | Unit or format | Required | Partial date | Codelist | Help text in build 1.3 |
|---|---|---|---|---|---|---|---|---|
| SV | SVSTAT | Visit status | Code |   | Yes |   | VISSTAT |   |
| SV | SVDAT | Date of visit | Date | DD-MMM-YYYY | If held | Full only |   |   |
| SV | SVREAS | Reason not done | Code |   | If not done |   | NDREAS |   |
| SV | SVREASO | Other reason | Text | 60 | If Other |   |   |   |
| IC | ICVER | Consent form version signed | Code |   | Yes |   | ICVER |   |
| IC | ICDAT | Date participant signed | Date | DD-MMM-YYYY | Yes | Full only |   |   |
| IC | ICREDAT | Date revised consent form signed | Date | DD-MMM-YYYY | No | Full only |   | Participants enrolled before the amendment |
| DM | DMYOB | Year of birth | Number | YYYY | Yes |   |   |   |
| DM | DMSEX | Sex | Code |   | Yes |   | SEX |   |
| DM | DMETH | Ethnicity | Code |   | Yes |   | ETHNIC | As reported by the participant |
| DM | DMRACE | Race | Code, multiple |   | Yes |   | RACE | As reported by the participant |
| IE | IEINC1-6 | Inclusion criteria I1 to I6 | Yes/No |   | Yes |   | YN | Protocol 5.1 |
| IE | IEEXC1-8 | Exclusion criteria E1 to E8 | Yes/No |   | Yes |   | YN | Protocol 5.2 |
| IE | IEELIG | Participant eligible | Yes/No |   | Yes |   | YN |   |
| IE | IESIGN | Investigator signature | Signature |   | Yes |   |   |   |
| MH | MHTERM | Condition | Text | 100 | Yes |   |   |   |
| MH | MHSTDAT | Start date | Date | DD-MMM-YYYY | Yes | Partial OK |   |   |
| MH | MHONGO | Ongoing at Screening | Yes/No |   | Yes |   | YN |   |
| MH | MHENDAT | End date | Date | DD-MMM-YYYY | If not ongoing | Partial OK |   |   |
| VL | VLHT | Height | Number | cm, 0 decimals | Yes |   |   | Screening only |
| VL | VLWT | Weight | Number | kg, 1 decimal | Yes |   |   |   |
| VL | VLHBA1C | HbA1c | Number | %, 1 decimal | Yes |   |   |   |
| VL | VLHBDAT | Date of HbA1c sample | Date | DD-MMM-YYYY | Yes | Full only |   | Screening: within 90 days before |
| VL | VLTOB | Tobacco use | Code |   | Yes |   | TOB | Screening only |
| PV | PVABI | ABI, study foot | Number | 2 decimals | Yes |   |   | Range 0.00 to 2.50 |
| PV | PVNONC | Non-compressible | Yes/No |   | Yes |   | YN |   |
| PV | PVTBI | TBI, study foot | Number | 2 decimals | If non-compressible |   |   |   |
| PV | PVDAT | Date of test | Date | DD-MMM-YYYY | Yes | Full only |   |   |
| BU | BUFOOT | Study foot | Code |   | Yes |   | SIDE |   |
| BU | BULOC | Location of index ulcer | Code |   | Yes |   | ULLOC |   |
| BU | BUONSDT | Date index ulcer began | Date | DD-MMM-YYYY | Yes | Full only |   |   |
| BU | BUWAG | Wagner grade | Code |   | Yes |   | WAGNER |   |
| BU | BUNUM | Number of ulcers on both feet | Number |   | Yes |   |   | Includes the index ulcer |
| BU | BUPRIOR | Previous ulcer at this site | Yes/No |   | Yes |   | YN |   |
| WM | WMSTAT | Measurement status | Code |   | Yes |   | WMSTAT |   |
| WM | WMREAS | Reason not assessed | Code |   | If not assessed |   | NDREAS |   |
| WM | WMASSR | Assessor initials | Text | 3 | Yes |   |   |   |
| WM | WMBLIND | Assessor blinded at this assessment | Yes/No |   | Yes |   | YN |   |
| WM | WMTIME | Timing of measurement | Code |   | If open |   | WMTIME |   |
| WM | WMLEN | Length | Number | cm, 1 decimal | If open |   |   | Range 0.1 to 20.0 |
| WM | WMWID | Width | Number | cm, 1 decimal | If open |   |   | Range 0.1 to 20.0 |
| WM | WMDEP | Depth | Number | cm, 1 decimal | If open |   |   |   |
| WM | WMAREA | Area | Derived | cm², 2 decimals |   |   |   | Length x width x 0.785 |
| WM | WMDRN | Drainage | Code |   | Yes |   | DRAIN |   |
| WM | WMUND | Undermining present | Yes/No |   | If open |   | YN |   |
| WM | WMPHOTO | Photograph | Upload | JPG or PDF | Yes |   |   |   |
| RN | RNELIG | Eligibility confirmed | Yes/No |   | Yes |   | YN |   |
| RN | RNAREA | Area stratum | Derived |   |   |   |   | From Baseline WMAREA |
| RN | RNDAT | Date randomized | Date, automatic | DD-MMM-YYYY |   |   |   |   |
| RN | RNARM | Assigned arm | System |   |   |   | ARM |   |
| SC | SCDEB | Sharp debridement at this visit | Yes/No |   | Yes |   | YN |   |
| SC | SCDRS | Primary dressing | Code |   | Yes |   | DRESS |   |
| SC | SCOFF | Offloading device | Code |   | Yes |   | OFFL |   |
| SC | SCWEAR | Offloading worn since last visit | Code |   | Yes |   | WEAR | Participant report |
| DA | DADAT | Date applied | Date | DD-MMM-YYYY | Yes | Full only |   |   |
| DA | DANUM | Application number | Number | 1 to 8 | Yes |   |   |   |
| DA | DALOT | Lot number | Text | DV-nnnnn-A | Yes |   |   | From the sticker |
| DA | DASIZE | Sheet size | Code |   | Yes |   | SHEET |   |
| DA | DASHTS | Sheets opened | Number |   | Yes |   |   |   |

… (59 more rows in the original file)

**Sheet: Codelists**

| Codelist | Choices on screen |
|---|---|
| VISSTAT | Held; Not done |
| NDREAS | Participant unwell; Participant unavailable; Participant in hospital; Clinic closed; No assessor; Other |
| ICVER | 1.0; 2.0 |
| YN | Yes; No |
| YNNA | Yes; No; NA |
| SEX | Female; Male; Not reported |
| ETHNIC | Hispanic or Latino; Not Hispanic or Latino; Not reported |
| RACE | American Indian or Alaska Native; Asian; Black or African American; Native Hawaiian or Other Pacific Islander; White; Not reported |
| TOB | Never; Former; Current |
| SIDE | Left; Right |
| ULLOC | Toe, plantar; Toe, other; Forefoot, plantar; Midfoot, plantar; Heel; Dorsum; Side of foot |
| WAGNER | 1; 2 |
| WMSTAT | Open; Closed; Not assessed |
| WMTIME | Before debridement; After debridement; No debridement at this visit |
| DRAIN | None; Scant; Moderate; Heavy |
| ARM | Standard care; Standard care plus matrix |
| DRESS | Non-adherent contact layer; Foam; Alginate; Silver; Other |
| OFFL | Irremovable walker; Removable walker; Offloading shoe; None |
| WEAR | All or nearly all the time; More than half; Less than half; Not worn |
| SHEET | 2 x 2 cm; 4 x 4 cm; 5 x 7 cm |
| VISIT | Week 1 to Week 24 (each visit); Unscheduled |
| HLSTAT | Closed, awaiting confirmation; Closed, confirmed; Reopened before confirmation; Recurred after confirmation |
| AUSTAT | Open; Closed |
| SEV | Mild; Moderate; Severe |
| SERCRIT | Death; Life-threatening; Hospitalization, new or prolonged; Disability; Congenital anomaly; Important medical event |
| REL | Not related; Possibly; Probably; Definitely |
| ACN | None; Treatment delayed; Treatment stopped; Not applicable |
| AETRT | None; Medication; Procedure; Other |
| OUT | Recovered; Recovered with lasting effects; Recovering; Not recovered; Fatal; Unknown |
| ROUTE | Oral; Topical; Injection; Intravenous; Other |
| AMPLEV | Toe; Ray; Transmetatarsal; Midfoot or hindfoot; Below knee; Above knee |
| UVREAS | Adverse event; Wound care; Other |
| DVCAT | Visit window; Visit missed; Assessment not done; Assessor not blinded; Study procedure; Eligibility; Consent; Late safety report; Other |
| ESREAS | Withdrew consent; Lost to follow-up; Death; Investigator decision; Moved away; Other |

**Sheet: Checks**

| Check | Form | Field | Type | Message shown | Added in build |
|---|---|---|---|---|---|
| EC01 | SV | SVDAT | Soft | Visit date is outside the protocol window. Please verify. | 1.0 |
| EC02 | BU | BUONSDT | Hard | Enter a complete date. | 1.0 |
| EC03 | BU | BUONSDT | Soft | Ulcer duration is not between 4 and 52 weeks at Screening. Please verify. | 1.0 |
| EC04 | WM | WMLEN, WMWID | Soft | Width is larger than length. Please verify. | 1.0 |
| EC05 | WM | WMLEN, WMWID | Hard | Value must be between 0.1 and 20.0. | 1.0 |
| EC06 | WM | WMAREA | Soft | Area has increased by more than 50% since the last visit. Please verify. | 1.0 |
| EC07 | HL | HLCONF | Soft | Confirmation is fewer than 14 days after first observation. Please verify. | 1.2 |
| EC08 | HL | HLFIRST | Soft | No visit on this date. Please verify. | 1.2 |
| EC09 | AU | AULOC | Soft | Location is the same as the index ulcer. Please verify. | 1.0 |
| EC10 | AE | AESTDAT | Soft | Start date is before consent. Please verify. | 1.0 |
| EC11 | AE | AESERDT | Soft | Date event became serious is before start date. Please verify. | 1.0 |
| EC12 | AE | AERELBY | Soft | Name of assessing investigator is missing. | 1.2 |
| EC13 | CM | CMIND | Soft | Reason for use is an adverse event but no event number is linked. Please verify. | 1.1 |
| EC14 | PV | PVABI | Soft | ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | 1.0 |
| EC15 | DA | DALOT | Hard | Lot number must be in the form DV-nnnnn-A. | 1.0 |
| EC16 | DA | DADAT | Soft | Fewer than 6 days since the last application. Please verify. | 1.0 |
| EC17 | VL | VLHBDAT | Soft | Sample is more than 90 days before Screening. Please verify. | 1.0 |

**Sheet: Builds**

| Build | Date | Contents |
|---|---|---|
| 1.0 | 2026-01-05 | First release |
| 1.1 | 2026-02-16 | CM link to adverse event number |
| 1.2 | 2026-04-06 | Checks EC07, EC08 and EC12. AERELBY added |
| 1.3 | 2026-06-15 | Consent version 2.0 and revised consent date. Comments included in the export |
| 1.4 (planned) | 2026-09-21 | Closure Confirmation folder; partial dates on BUONSDT; unscheduled confirmation visits moved to the new folder; help text rewritten |

## STRIDE\_protocol\_v2.0\_2026-05-11.pdf

[Open the file](inputs/STRIDE_protocol_v2.0_2026-05-11.pdf) · PDF, 18 KB

```
--- page 1 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 1
Piedmont Limb Preservation Network
STRIDE-DFU
A randomized, assessor-blinded trial of standard care with or without
Dermavale collagen matrix for diabetic foot ulcers
Protocol number
PLPN-2025-02
Version
2.0 (incorporates Amendment 1)
Version date
11 May 2026
Replaces
Version 1.0, 3 November 2025
Sponsor
Piedmont Limb Preservation Network, Spartanburg, SC
Principal investigator and medical monitor
Frank Robinson, DPM
Program manager
Karen Kelly
Data coordinating office
Reedy Bend Registry Services, LLC, Greenville, SC
Study product
Dermavale porcine collagen matrix, 510(k)-cleared, used within its labeling
Planned enrollment
160 participants at 8 clinics
Confidential. For use by participating clinics and their institutional review boards.

--- page 2 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 2
1. Synopsis
Item
Summary
Population
Adults with type 1 or type 2 diabetes and a non-infected, full-thickness foot ulcer of 4 to 52 weeks'
duration, 1.0 to 12.0 cm² after run-in
Design
Parallel group, 1:1 randomization, stratified by clinic and Baseline ulcer area (4.0 cm² or less; more
than 4.0 cm²)
Arms
Standard care alone; standard care plus Dermavale matrix applied every 1 to 2 weeks, up to 8
applications
Run-in
14 days of standard care. Participants whose ulcer shrinks by more than 30% are not randomized
Treatment period
Baseline (Day 0) to Week 12
Follow-up
To Week 24
Primary endpoint
Complete closure of the index ulcer first observed on or before the Week 12 visit, and confirmed
(section 7.5)
Interim review
Data and safety monitoring board review of data cut 28 August 2026
2. Background
Foot ulcers precede most diabetes-related lower limb amputations. Standard care, which is debridement,
moist dressings, control of infection and offloading, closes a minority of ulcers within twelve weeks.
Collagen matrices are widely used as an addition to standard care in network clinics, but their use varies and
the evidence from community podiatry practice is thin. STRIDE-DFU asks whether adding one such matrix
closes more ulcers in the clinics where most people with these wounds are treated.
Earlier open-label work in two network clinics suggested faster area reduction in the first four weeks. Those
clinics used different ways of measuring the wound and did not require that closure be confirmed, which is
why this protocol is specific on both points.
3. Objectives and endpoints
3.1 Primary
To compare the proportion of participants in each arm with complete closure of the index ulcer, first
observed on or before the Week 12 visit (no later than Day 87) and confirmed.
3.2 Secondary
•
Percent reduction in index ulcer area from Baseline to Weeks 4, 6 and 12.
•
Time from Baseline to first observed closure, among confirmed closures.
•
Recurrence of the index ulcer by Week 24.
•
Infection, osteomyelitis and amputation in the study foot by Week 24.
•
All adverse events and serious adverse events.

--- page 3 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 3
4. Design
4.1 Overview
Participants give written consent at Screening and complete a 14-day run-in on standard care. Those who
remain eligible are randomized at Baseline and seen weekly to Week 6, every two weeks to Week 12, and
then at Weeks 16 and 24.
4.2 Randomization
Randomization is performed in the electronic data capture (EDC) system by a coordinator or treating
clinician after Baseline measurements are saved. The assigned arm is shown only to users whose role
permits it.
4.3 Blinding
Participants and treating clinicians know the assigned arm. The person who measures the index ulcer and
judges closure (the blinded assessor) does not. Clinic staff must not disclose the assigned arm to the blinded
assessor by any route before the participant's Week 24 visit is complete.
At each visit a member of the treating team removes the dressing and cleans the wound before the assessor
enters. New matrix is applied only after the assessor has left. The blinded assessor does not debride, dress or
treat the index ulcer, and does not apply study product, for any participant in the trial at that clinic. Each
clinic names at least one blinded assessor and one backup on its delegation log.
If no blinded assessor is available, the measurement is still taken by a qualified member of staff, because a
missed measurement is worse than an unblinded one. The eCRF must show that the assessment was not
blinded, and the event is recorded as a protocol deviation.
5. Population
5.1 Inclusion criteria
•
I1. Age 18 or older, able to give informed consent.
•
I2. Type 1 or type 2 diabetes; HbA1c of 12.0% or lower within 90 days before Screening.
•
I3. One full-thickness ulcer on the foot, below the malleoli, Wagner grade 1 or 2, chosen as the index
ulcer. If there is more than one, the largest eligible ulcer is the index ulcer.
•
I4. Index ulcer present for at least 4 weeks and no more than 52 weeks at Screening.
•
I5. Index ulcer area 1.0 to 12.0 cm² at Baseline.
•
I6. Adequate perfusion of the study foot: ankle-brachial index (ABI) 0.70 to 1.40, or, if the ABI is
above 1.40, toe-brachial index (TBI) of 0.50 or higher.
5.2 Exclusion criteria
•
E1. Clinical infection of the index ulcer, or osteomyelitis in the study foot, at Screening or Baseline.
•
E2. Reduction in index ulcer area of more than 30% from Screening to Baseline.
•
E3. Active Charcot foot in the study foot.
•
E4. Known allergy to porcine collagen, or objection to porcine products.
•
E5. Treatment of the index ulcer with any skin substitute, matrix or growth factor within 30 days before
Screening.

--- page 4 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 4
•
E6. Systemic corticosteroids above 10 mg prednisone equivalent daily, or other immunosuppressants.
•
E7. Dialysis.
•
E8. Participation in another interventional trial.
6. Treatment
6.1 Standard care (both arms)
Sharp debridement when clinically indicated; non-adherent primary dressing with foam or gauze secondary
dressing; offloading by removable or irremovable cast walker; and treatment of infection as the clinician
judges necessary.
6.2 Dermavale matrix
Matrix is cut to fit, applied to the cleaned wound bed, and secured under the standard dressing. Applications
are at least 6 days apart, to a maximum of 8. The lot number, sheet size, number of sheets opened and
approximate area discarded are recorded for each application.
6.3 Stopping treatment
No matrix is applied once the index ulcer is first observed to be closed. If the ulcer reopens before closure is
confirmed and the participant is still within the treatment period, the assigned treatment may resume.
Participants who stop treatment stay in the trial and attend all remaining visits.
7. Schedule and assessments
7.1 Schedule
Visit
Target day
Window
Main procedures
Screening
-14
±3 days
Consent, eligibility, history, vitals and labs,
perfusion, index ulcer selected and measured,
photo
Baseline
0
none
Eligibility recheck, measurement, photo,
randomization, treatment
Weeks 1 to 6 (weekly)
7, 14, 21, 28, 35, 42
±2 days
Measurement, photo, standard care, matrix if
assigned, adverse events, medications
Weeks 8, 10, 12
56, 70, 84
±3 days
As above. HbA1c at Week 12
Closure Confirmation
Visit
14 to 21 days after closure is
first observed
see 7.6
Closure assessment, measurement status, photo,
adverse events
Week 16
112
±7 days
Closure or recurrence, photo, adverse events,
medications
Week 24
168
±7 days
As Week 16, then end of study
7.2 Counting days
Day 0 is the date of the Baseline visit. Target days for all later visits are counted from Baseline, not from the
previous visit, so one late visit does not move the ones that follow. Visits outside the window are still held
and recorded and are protocol deviations.

--- page 5 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 5
7.3 Measuring the index ulcer
The blinded assessor measures the index ulcer at every visit with the disposable ruler supplied. Length is the
greatest distance from edge to edge in any direction. Width is the greatest distance at right angles to that
length. Both are recorded to the nearest 0.1 cm. Depth is measured at the deepest point with a sterile swab.
Where sharp debridement is performed at a visit, measurements are taken after debridement, once bleeding
is controlled.
Area is calculated by the EDC system as length x width x 0.785.
7.4 Photographs
A photograph of the index ulcer is taken at every visit, at the same point in the visit as the measurement,
with the ruler in the frame. The only identifier in the frame is the participant number. Photographs support
the record of each visit. They do not replace in-person assessment.
7.5 Complete closure
Closure means 100% re-epithelialization of the index ulcer with no drainage and no need for a dressing,
observed in person by the blinded assessor, and confirmed in person by a blinded assessor at least 14 days
later with no reopening in between. The date of closure for analysis is the date it was first observed.
A dressing is needed if it is clinically required for the wound. Padding, socks and offloading devices worn to
protect intact skin are not dressings.
If the ulcer is open at any assessment before closure is confirmed, the first observation no longer counts. A
later closure is a new first observation with its own confirmation.
7.6 Confirming closure: the Closure Confirmation Visit
Closure is confirmed at a Closure Confirmation Visit held 14 to 21 days after the date closure was first
observed. If a scheduled visit takes place within those 14 to 21 days, it serves as the Closure Confirmation
Visit and no separate visit is needed. A Closure Confirmation Visit that is missed or held after day 21 is a
protocol deviation; closure should still be assessed at the first opportunity.
7.7 Recurrence
Recurrence is an open wound at the site of the index ulcer after confirmed closure. It is an efficacy outcome.
The confirmed closure stands.
7.8 Other ulcers and divided ulcers
Any other ulcer on either foot present at Screening or appearing later is recorded as an additional ulcer and
measured at the same visits. It is not the index ulcer, even if it becomes larger.
If the index ulcer divides into two or more open areas separated by epithelium, all parts remain the index
ulcer. Its area is the sum of the areas of the parts, and it is closed only when every part is closed.
7.9 Perfusion
ABI of the study foot is measured at Screening. If the ABI is above 1.40 the arteries are treated as
non-compressible and a TBI is required.

--- page 6 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 6
7.10 Concomitant medications
Record medications in these groups taken from 30 days before Screening to Week 24: systemic antibiotics;
topical antimicrobials applied to the study foot; glucose-lowering medications; corticosteroids and
immunosuppressants; anticoagulants and antiplatelets; and analgesics prescribed for foot pain. Also record
any medication given to treat an adverse event.
7.11 Procedures
Record surgical and interventional procedures from consent to Week 24, including any amputation, with its
level, and any revascularization.
7.12 Missed visits
A missed visit is recorded as not done. Assessments are not carried over from other visits. Closure and
measurements cannot be taken from photographs sent in by participants or from telephone or video contact.
8. Safety
8.1 Adverse event
Any untoward medical occurrence in a participant, whether or not related to study treatment. Failure of the
index ulcer to heal, or an increase in its size, is not by itself an adverse event. Infection, osteomyelitis and
gangrene of the study foot are always adverse events.
8.2 Collection period
Adverse events are collected from the date the participant signs consent to the Week 24 visit or early
withdrawal.
8.3 Severity
Mild: noticed but easily tolerated. Moderate: interferes with usual activity. Severe: prevents usual activity.
8.4 Serious adverse event
An adverse event that results in death; is life-threatening; requires or prolongs inpatient hospitalization;
results in persistent or significant disability; is a congenital anomaly; or is another important medical event
that needs intervention to prevent one of these.
8.5 Relationship to study treatment
The investigator assesses the relationship of each adverse event to study treatment as not related, possibly,
probably or definitely related.
8.6 Reporting
The clinic reports every serious adverse event to the medical monitor within 24 hours of any member of the
study team becoming aware of it, by completing the Adverse Event form in the EDC system. All other
adverse events are entered within 5 business days of the visit at which they are reported. The clinic also
reports to its own institutional review board as that board requires.
8.7 Follow-up of events
Serious adverse events are followed until resolved, stable, or 30 days after the Week 24 visit, whichever is
first. Other events are followed to the Week 24 visit.

--- page 7 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 7
9. Statistical considerations
With 80 participants per arm the trial has 80% power to detect a difference in confirmed closure of 50%
against 28% (two-sided alpha 0.05). The primary comparison is adjusted for the stratification factors and for
ulcer duration at Screening (12 weeks or less; more than 12 weeks). Methods for missing and partial data are
set out in the statistical analysis plan.
10. Data handling
10.1 Source records
Every value in the eCRF must be traceable to a source record at the clinic. The eCRF is not source unless the
clinic's source agreement says so. At present no clinic's agreement does.
10.2 Entry
Visit data are entered within 5 business days of the visit. Queries are answered within 10 business days.
10.3 Corrections
Corrections are made by authorized clinic staff under their own login, with a reason. The EDC system keeps
the original value, the new value, the user, and the date and time.
10.4 Confidentiality
Participants are identified in the eCRF only by participant number. Names, medical record numbers and
other direct identifiers stay at the clinic.
11. Ethics and amendments
11.1 Review boards
Clinics use their own or their hospital's institutional review board. The protocol, consent form and
participant materials need that board's approval before use.
11.2 When an amendment takes effect
An amendment takes effect at a clinic on the activation date stated in the sponsor's activation letter, which is
issued once that clinic's review board approval is on file. Until that date the clinic works to the version it is
currently activated for.
12. Protocol deviations
All departures from the protocol are recorded on the Protocol Deviation form within 5 business days of
discovery. Deviations that affect safety or the primary endpoint are also told to the sponsor by telephone
within 1 business day.

--- page 8 of 8 ---
PLPN-2025-02  STRIDE-DFU  Protocol version 2.0, 11 May 2026
Page 8
Appendix A. Wagner grades
Grade
Description
0
Intact skin, foot at risk
1
Superficial ulcer, full skin thickness
2
Ulcer extends to ligament, tendon, joint capsule or deep fascia, without abscess or osteomyelitis
3
Deep ulcer with abscess or osteomyelitis
4
Gangrene of part of the forefoot
5
Extensive gangrene of the foot
Appendix B. Version history
Version
Date
Reason
1.0
3 November 2025
Original
2.0
11 May 2026
Amendment 1. See the separate Summary of Changes
```

## clinic\_questions\_to\_2026-07-10.xlsx

[Open the file](inputs/clinic_questions_to_2026-07-10.xlsx) · Excel workbook, 8 KB

**Sheet: Questions**

| No. | Date asked | Clinic | Participant | Question |
|---|---|---|---|---|
| 1 | 2026-06-15 | 06 |   | Our hospital's quality office wants to know if we should record the actual date when a visit is late, or the date it was due. We had one done on Day 45 for Week 6. |
| 2 | 2026-06-16 | 07 |   | The size boxes won't take zero for a closed ulcer. We have been putting 0.1 and 0.1 as the guide says. Is that still right? It makes it look as if there is still a tiny ulcer there. |
| 3 | 2026-06-18 | 02 | 02-004 | His wife told us the ulcer closed over on Sunday 14 June. We saw him Wednesday 17 June, and the assessor agreed it was closed. Which date goes in Date closure first observed? |
| 4 | 2026-06-18 | 08 | 08-002 | She has had diabetes "since around 2009". Start date? We put 01-JUL-2009. |
| 5 | 2026-06-22 | 05 | 05-004 | Source says length 2.1, width 3.4. The system said width is larger than length so I had the assessor swap them and the query went away. OK to keep doing that? |
| 6 | 2026-06-22 | 07 | 07-003 | Her Baseline was measured before debridement. We were activated on 15 June and now measure after. Should we go back and change the Baseline? |
| 7 | 2026-06-23 | 04 | 04-006 | Do we measure before or after debridement? Everybody seems to have a different answer. |
| 8 | 2026-06-24 | 08 |   | The assessor is off on Fridays. Last Friday I put the matrix on and I also did the measurement. Can she enter it on Monday from my notes under her login so the form is complete? |
| 9 | 2026-06-25 | 01 | 01-010 | He consented 29 May, tripped and bruised his hip on 5 June, and was randomized 12 June. Is the fall an adverse event? |
| 10 | 2026-06-26 | 07 | 07-009 | She consented 18 June and has had a stomach bug since 24 June. She isn't randomized until 2 July. Do I record it? |
| 11 | 2026-06-26 | 03 | 03-008 | The ulcer has a bridge of skin across it now, so it is two. One is 1.8 x 1.2 and the other 0.9 x 0.6. The assessor added them up and put 2.7 x 1.8. Is that how you want it? |
| 12 | 2026-06-29 | 05 | 05-003 | Admitted 22 June with a bone infection in the right second toe. Toe amputated 24 June, home on the 27th. The index ulcer is on the heel and wasn't involved. I entered two events, "hospitalization" and "toe amputation". Right? |
| 13 | 2026-06-30 | 06 | 06-004 | Cataract surgery on 25 June. It was booked in February and she joined us in March. They kept her overnight, which they do for everybody who lives alone. Serious? |
| 14 | 2026-06-30 | 01 | 01-006 | Mild cellulitis of the study foot from 2 June, oral antibiotics. It got worse and he was admitted on 9 June for IV antibiotics. One event or two, and which start date? |
| 15 | 2026-07-01 | 02 |   | We get a lot of colds and stubbed toes. Can I choose Not related for those without waiting for the doctor? The old guide says to choose it if the notes don't say. |
| 16 | 2026-07-01 | 01 | 01-003 | Closed 5 May, confirmed 19 May. He came in on 30 June, not a scheduled visit, and it has opened up again in the same place. Do I delete the closure? Is it an adverse event? |
| 17 | 2026-07-02 | 03 | 03-012 | We forgot to put the matrix on at Week 3. I entered a deviation: "Dermavale not applied at Week 3, supply left in the other room". Is that enough detail? |
| 18 | 2026-07-03 | 06 | 06-007 | Closed for the first time at Week 12, yesterday, 2 July (Day 84). Cheyenne in Anderson says to bring him back in two weeks for a confirmation visit. Should I? |
| 19 | 2026-07-06 | 08 |   | I heard we can stop listing vitamins. When? |
| 20 | 2026-07-06 | 04 | 04-005 | He missed Week 5. He was in Florida. He texted a nice clear photo with a ruler in it. Can the assessor measure from that? If not, do I leave the visit blank? |
| 21 | 2026-07-06 | 04 | 04-008 | She thinks the ulcer started "some time in March, after the cruise". The system won't take UN-MAR-2026 and says enter a complete date. The old guide would say the 15th. |
| 22 | 2026-07-07 | 06 | 06-008 | ABI came out at 1.62 and the tech wrote "non-compressible, not valid". Leave it blank? |
| 23 | 2026-07-07 | 03 | 03-011 | Closed for the first time at Week 8 on 18 June (Day 57). Still closed at Week 10 on 29 June (Day 68). That is two visits running, so I had 29 June put in as confirmed. All done with this one? |
| 24 | 2026-07-08 | 01 | 01-009 | Closed for the first time at Week 6 on 7 July (Day 41). Week 8 is booked for Monday 20 July. Is that good for the confirmation, or do I need another visit? |
| 25 | 2026-07-09 | 05 |   | Can I upload a hospital discharge summary to the Adverse Event form as it is? It saves typing. |
| 26 | 2026-07-10 | 05 | 05-006 | His daughter phoned yesterday, Thursday. He was taken into the hospital Tuesday night with chest pain and is still there. We have asked for the records. I will enter it when the discharge summary comes. OK? |

## query\_log\_2026-01-12\_to\_2026-07-10.csv

[Open the file](inputs/query_log_2026-01-12_to_2026-07-10.csv) · CSV table, 44 KB

| query\_id | opened | clinic | participant | folder | form | field | raised\_by | query\_text | status | response | responded\_by | closed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q10012 | 29-JAN-2026 | 01 | 01-002 | Screening | PV | PVABI | System | EC14 ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | Closed | TBI added. | Coordinator | 02-FEB-2026 |
| Q10015 | 29-JAN-2026 | 02 | 02-001 | Baseline | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | L and W swapped. | Blinded Assessor | 04-FEB-2026 |
| Q10018 | 30-JAN-2026 | 03 | 03-002 | Screening | IC | ICDAT | Reedy Bend | Consent date is after the Screening visit. Please check. | Closed | Corrected from signed form. | Coordinator | 10-FEB-2026 |
| Q10021 | 30-JAN-2026 | 05 | 05-001 | Screening | VL | VLWT | Reedy Bend | Weight looks like pounds. Please check. | Closed | Converted to kg. | Coordinator | 05-FEB-2026 |
| Q10024 | 06-FEB-2026 | 02 | 02-001 | Week 1 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Measured 12 to 6 and 3 to 9 per guide. Values are right. | Blinded Assessor | 13-FEB-2026 |
| Q10027 | 11-FEB-2026 | 01 | 01-003 | Screening | BU | BUONSDT | System | EC03 Ulcer duration is not between 4 and 52 weeks at Screening. Please verify. | Closed | Wrong year, corrected. | Coordinator | 16-FEB-2026 |
| Q10030 | 11-FEB-2026 | 04 | 04-001 | Screening | PV | PVABI | System | EC14 ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | Closed | Corrected, decimal error. | Coordinator | 13-FEB-2026 |
| Q10033 | 11-FEB-2026 | 05 | 05-001 | Baseline | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Reversed L &amp; W per query. | Blinded Assessor | 16-FEB-2026 |
| Q10036 | 16-FEB-2026 | 03 | 03-003 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | AE number added. | Coordinator | 20-FEB-2026 |
| Q10039 | 17-FEB-2026 | 02 | 02-001 | Week 3 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | L and W swapped. | Blinded Assessor | 20-FEB-2026 |
| Q10042 | 18-FEB-2026 | 02 | 02-002 | Week 1 | WM | WMAREA | System | EC06 Area has increased by more than 50% since the last visit. Please verify. | Closed | Verified against source. | Blinded Assessor | 23-FEB-2026 |
| Q10045 | 18-FEB-2026 | 05 | 05-001 | Week 1 | SV | SVDAT | System | EC01 Visit date is outside the protocol window. Please verify. | Closed | Counted from last visit instead of baseline. Date is correct. | Coordinator | 25-FEB-2026 |
| Q10048 | 19-FEB-2026 | 02 | 02-002 | Week 1 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Assessor confirms. Head to toe is the shorter side. | Blinded Assessor | 23-FEB-2026 |
| Q10051 | 25-FEB-2026 | 02 | 02-003 | Screening | VL | VLWT | Reedy Bend | Weight looks like pounds. Please check. | Closed | Converted to kg. | Coordinator | 09-MAR-2026 |
| Q10054 | 25-FEB-2026 | 03 | 03-001 | Week 3 | WM | WMAREA | System | EC06 Area has increased by more than 50% since the last visit. Please verify. | Closed | Graft had lifted at one side, measured around it. | Blinded Assessor | 02-MAR-2026 |
| Q10057 | 26-FEB-2026 | 02 | 02-001 | Week 4 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Correct. Oblique wound, measured on the clock face. | Blinded Assessor | 06-MAR-2026 |
| Q10060 | 27-FEB-2026 | 03 | 03-007 | Screening | BU | BUONSDT | System | EC03 Ulcer duration is not between 4 and 52 weeks at Screening. Please verify. | Closed | Corrected from referral letter. | Coordinator | 11-MAR-2026 |
| Q10063 | 27-FEB-2026 | 04 | 04-002 | Screening | PV | PVABI | System | EC14 ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | Closed | TBI 0.64 added. | Coordinator | 16-MAR-2026 |
| Q10066 | 27-FEB-2026 | 05 | 05-001 | Week 2 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Measured 12 to 6 and 3 to 9 per guide. Values are right. | Blinded Assessor | 04-MAR-2026 |
| Q10069 | 02-MAR-2026 | 07 | 07-002 | Baseline | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Assessor confirms. Head to toe is the shorter side. | Blinded Assessor | 09-MAR-2026 |
| Q10072 | 04-MAR-2026 | 03 | 03-003 | Week 2 | SV | SVDAT | System | EC01 Visit date is outside the protocol window. Please verify. | Closed | Date is correct. Patient had no ride. | Coordinator | 05-MAR-2026 |
| Q10075 | 04-MAR-2026 | 06 | 06-004 | Screening | BU | BUONSDT | System | EC03 Ulcer duration is not between 4 and 52 weeks at Screening. Please verify. | Closed | Estimate only. Patient not sure. | Coordinator | 06-MAR-2026 |
| Q10078 | 05-MAR-2026 | 05 | 05-002 | Week 1 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Assessor confirms. Head to toe is the shorter side. | Blinded Assessor | 12-MAR-2026 |
| Q10081 | 05-MAR-2026 | 08 | 08-001 | Screening | IC | ICDAT | Reedy Bend | Consent date is after the Screening visit. Please check. | Closed | Corrected from signed form. | Coordinator | 18-MAR-2026 |
| Q10084 | 06-MAR-2026 | 03 | 03-002 | Running logs | AE | AESER | Reedy Bend | Severity is Severe but Serious is No. Please check both. | Closed | ER visit only, sent home. Correct. | Coordinator | 23-MAR-2026 |
| Q10087 | 06-MAR-2026 | 03 | 03-005 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | Linked to AE 2. | Coordinator | 18-MAR-2026 |
| Q10090 | 06-MAR-2026 | 03 | 03-005 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | For old infection before study. | Coordinator | 20-MAR-2026 |
| Q10093 | 06-MAR-2026 | 05 | 05-002 | Running logs | AE | AETERM | Reedy Bend | Term is "amputation". What was the diagnosis? | Closed | Osteomyelitis. Updated. | Coordinator | 09-MAR-2026 |
| Q10096 | 10-MAR-2026 | 02 | 02-002 | Week 3 | SV | SVSTAT | Reedy Bend | No forms in this folder. Was the visit held? | Closed | Missed. | Coordinator | 23-MAR-2026 |
| Q10099 | 10-MAR-2026 | 07 | 07-002 | Week 1 | WM | WMAREA | System | EC06 Area has increased by more than 50% since the last visit. Please verify. | Closed | Decimal error, corrected. | Blinded Assessor | 19-MAR-2026 |
| Q10102 | 11-MAR-2026 | 02 | 02-001 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | Linked to AE 2. | Coordinator | 23-MAR-2026 |
| Q10105 | 12-MAR-2026 | 01 | 01-006 | Screening | PV | PVABI | System | EC14 ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | Closed | TBI 0.64 added. | Coordinator | 19-MAR-2026 |
| Q10108 | 12-MAR-2026 | 05 | 05-002 | Week 2 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Swapped, sorry. | Blinded Assessor | 23-MAR-2026 |
| Q10111 | 13-MAR-2026 | 03 | 03-005 | Week 2 | WM | WMAREA | System | EC06 Area has increased by more than 50% since the last visit. Please verify. | Closed | Sheet was stuck to the edge so size is approximate. | Blinded Assessor | 26-MAR-2026 |
| Q10114 | 13-MAR-2026 | 05 | 05-003 | Baseline | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Swapped, sorry. | Blinded Assessor | 16-MAR-2026 |
| Q10117 | 13-MAR-2026 | 06 | 06-006 | Screening | PV | PVABI | System | EC14 ABI is above 1.40. Non-compressible should be Yes and a TBI entered. | Closed | TBI 0.64 added. | Coordinator | 23-MAR-2026 |
| Q10120 | 13-MAR-2026 | 07 | 07-001 | Week 2 | SV | SVSTAT | Reedy Bend | No forms in this folder. Was the visit held? | Closed | Held, will enter this week. | Coordinator | 17-MAR-2026 |
| Q10123 | 13-MAR-2026 | 07 | 07-001 | Week 3 | DA | DADAT | System | EC16 Fewer than 6 days since the last application. Please verify. | Closed | Correct, sheet had come off. | Coordinator | 23-MAR-2026 |
| Q10126 | 16-MAR-2026 | 02 | 02-002 | Week 4 | SV | SVDAT | System | EC01 Visit date is outside the protocol window. Please verify. | Closed | Date is correct. Patient had no ride. | Coordinator | 30-MAR-2026 |
| Q10129 | 16-MAR-2026 | 03 | 03-002 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | Linked to AE 2. | Coordinator | 19-MAR-2026 |
| Q10132 | 16-MAR-2026 | 03 | 03-002 | Running logs | MH | MHSTDAT | Reedy Bend | Two start dates are 01-JUL. Please confirm. | Closed | Per guide 3. | Coordinator | 24-MAR-2026 |
| Q10135 | 18-MAR-2026 | 07 | 07-001 | Week 4 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Assessor confirms. Head to toe is the shorter side. | Blinded Assessor | 26-MAR-2026 |
| Q10138 | 18-MAR-2026 | 07 | 07-003 | Baseline | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | L and W swapped. | Blinded Assessor | 23-MAR-2026 |
| Q10141 | 19-MAR-2026 | 04 | 04-001 | Week 3 | DA | DADAT | System | EC16 Fewer than 6 days since the last application. Please verify. | Closed | Correct, sheet had come off. | Coordinator | 30-MAR-2026 |
| Q10144 | 19-MAR-2026 | 05 | 05-001 | Week 5 | SV | SVDAT | System | EC01 Visit date is outside the protocol window. Please verify. | Closed | Counted from last visit instead of baseline. Date is correct. | Coordinator | 23-MAR-2026 |
| Q10147 | 20-MAR-2026 | 02 | 02-001 | Running logs | MH | MHSTDAT | Reedy Bend | Start date is 01-JUL. Is this the recorded date? | Closed | Correct per guide, date is approximate. | Coordinator | 26-MAR-2026 |
| Q10150 | 20-MAR-2026 | 02 | 02-002 | Running logs | AE | AESER | Reedy Bend | Serious is Yes but no reason is given. | Closed | Reason added: hospitalization. | Coordinator | 30-MAR-2026 |
| Q10153 | 20-MAR-2026 | 02 | 02-003 | Week 3 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Correct. Oblique wound, measured on the clock face. | Blinded Assessor | 30-MAR-2026 |
| Q10156 | 20-MAR-2026 | 05 | 05-003 | Week 1 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Measured 12 to 6 and 3 to 9 per guide. Values are right. | Blinded Assessor | 26-MAR-2026 |
| Q10159 | 20-MAR-2026 | 06 | 06-003 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | Linked. | Coordinator | 03-APR-2026 |
| Q10162 | 20-MAR-2026 | 06 | 06-003 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | Linked to AE 2. | Coordinator | 31-MAR-2026 |
| Q10165 | 20-MAR-2026 | 07 | 07-001 | Running logs | AE | AETERM | Reedy Bend | Term is "amputation". What was the diagnosis? | Closed | Guide says record amputation as AE. | Coordinator | 30-MAR-2026 |
| Q10168 | 20-MAR-2026 | 08 | 08-002 | Screening | BU | BUONSDT | System | EC03 Ulcer duration is not between 4 and 52 weeks at Screening. Please verify. | Closed | Day unknown, used 15th. Changed to 1st so it fits. | Coordinator | 25-MAR-2026 |
| Q10171 | 23-MAR-2026 | 02 | 02-003 | Week 3 | SV | SVDAT | System | EC01 Visit date is outside the protocol window. Please verify. | Closed | Correct, deviation entered. | Coordinator | 27-MAR-2026 |
| Q10174 | 26-MAR-2026 | 06 | 06-006 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | AE not entered yet. | Coordinator | 03-APR-2026 |
| Q10177 | 26-MAR-2026 | 07 | 07-001 | Week 5 | WM | WMLEN | System | EC04 Width is larger than length. Please verify. | Closed | Swapped, sorry. | Blinded Assessor | 30-MAR-2026 |
| Q10180 | 26-MAR-2026 | 07 | 07-001 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | AE not entered yet. | Coordinator | 30-MAR-2026 |
| Q10183 | 26-MAR-2026 | 07 | 07-005 | Screening | VL | VLHBDAT | System | EC17 Sample is more than 90 days before Screening. Please verify. | Closed | Newer result entered. | Coordinator | 27-MAR-2026 |
| Q10186 | 27-MAR-2026 | 02 | 02-002 | Running logs | CM | CMAENO | System | EC13 Reason for use is an adverse event but no event number is linked. Please verify. | Closed | For old infection before study. | Coordinator | 30-MAR-2026 |

… (189 more rows in the original file)
