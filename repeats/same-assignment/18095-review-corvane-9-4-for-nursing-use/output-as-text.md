# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_9.4\_Nursing\_Release\_Review.xlsx

[Open the file](output/Corvane_9.4_Nursing_Release_Review.xlsx) · Excel workbook, 39 KB

**Sheet: Summary**

| Corvane 9.4 nursing release review |   |   |
|---|---|---|
| S. Black, RN. December 11, 2026, for the Clinical Systems Meeting of December 17. |   |   |
| Production upgrade Sunday, January 10, 2027, 06:00 to 10:00. First dosing day Monday, January 11. Settings due to Corvane December 30; ours go December 28. |   |   |
| Would stop us dosing on Monday, January 11 |   |   |
| What | Why, and what fixes it | Owner and date |
| Window 3 pump (9.4-07) | Pump firmware is 2.9.4; 9.4 connects only to 3.2 or later. The spare pump has the same firmware. Update and calibrate both. They will still run on 9.3. | D. Moretti<br>Spare 12/22; window 3 12/29 |
| Window 4 workstation (9.4-34) | WIN-04 runs Windows 10, and 9.4 will not open on it. All 56 buprenorphine patients are dosed there. Update or replace it. | D. Moretti, 12/23 |
| Missed-dose release (9.4-02) | By default only a practitioner can release a hold. We open at 05:30, they start at 08:00, and none is here Saturday. A patient on hold would wait until then. Send Provider, RN, LPN. | S. Black, 12/28 |
| Waste witness (9.4-22) | By default only an RN can witness. Until 07:00 we have LPNs only, so no waste could be saved. Send RN, LPN. | S. Black, 12/28 |
| Training (NUR-20) | No nurse works a window until trained and checked. LPN 1, 2 and 3 open alone on Monday, so all three must finish on 1/6. LPN 4 is on leave and waits until Tuesday 1/12. | S. Black, 1/6 |
| Disposition | Meaning | Items |
| Adopt | Goes live as delivered | 12 |
| Adopt, change setting | Goes live with a value or permission of ours in place of the default | 12 |
| Hold | Nursing use, but stays off or unused for now | 4 |
| Route | Another department's to decide; nursing not affected, or affected only as noted | 3 |
| Does not apply | We do not have the module, connection or service | 6 |
| Total |   | 37 |
| What matters most |   |   |
| Corvane Assist turns itself on and sends chart text to an outside AI company we have no agreement with. We send Off. |   |   |
| Nine more defaults fall short of our policy: photo age, missed-dose days, first-day total, take-home limits, callback percent, order signing, inventory variance, downtime list time and window time-out. |   |   |
| COWS moves back to the standard form, which now adds the score. The downtime list prints itself at 20:00. The paper waste log ends January 9. |   |   |
| Nine split-dose patients keep their paired orders on January 11 and are re-ordered that week. Callbacks stay on the spreadsheet until February 1. |   |   |
| Six policies need new wording by January 6: NUR-07, NUR-11, NUR-12, NUR-14, NUR-18 and IT-02. |   |   |
| Training is 14.7 nurse-hours, at the December 30 and January 6 meetings and on January 5 and 12. |   |   |
| Of the two 9.3 holds, 9.4 settles the waste witness; the vital-signs graph stays off. Of 14 open tickets it settles 8 and part of 1; 5 stay open. |   |   |
| Decisions needed at the meeting |   |   |
| N. Mendoza: 12 settings (9.4-01, 02, 11, 12, 15, 21, 22, 32), and S. Black working Sunday 1/10 and from 05:00 Monday 1/11, outside her usual hours. |   |   |
| S. Hudson: first-day total 40 mg, take-home limits, QTc prompt above 120 mg (9.4-03, 09, 13). Re-ordering the 9 split patients by January 15 (9.4-06). |   |   |
| D. Nunez: Assist stays Off (9.4-18). Cohort export stays Off until the data use agreement is signed (9.4-26). |   |   |
| D. Moretti: time-outs of 5, 10 and 15 minutes (9.4-33). Dates for both pumps and WIN-04 (9.4-07, 34). |   |   |

**Sheet: Item Review**

| Item review |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Item | Name | What changes | Area | Disposition | Why, for us | Who it touches | Before upgrade | Owner | Due | Ticket |
| 9.4-01 | Photo and date-of-birth confirmation | Dose button stays gray until the nurse confirms the photo and the stated date of birth. A banner shows when the photo is old | Practice | Adopt, change setting | NUR-07 3.2 already asks for these two checks, so we keep Photo+DOB. The same policy retakes photos every 12 months. At the default of 36 the banner would show for 4 patients and miss the other 59 of our 63. Until 9.4.1 the banner stays up after a retake until the nurse signs out and in (KI-2). | Dosing nurses | Send value. Retake the 63 overdue photos, about 3 a day | L. Payne | 2027-01-08 |   |
| 9.4-02 | Missed-dose hold | The dosing screen locks at a set number of missed days until someone with permission opens it | Practice | Adopt, change setting | NUR-09 acts at 3 consecutive missed days. Our present value of 3 is not carried over; at the default of 5, a patient who has missed 3 or 4 days would be dosed with no order. Only practitioners can release by default. We open at 05:30, they start at 08:00 and none is here Saturday. NUR-09 2.2 has … | Dosing nurses, practitioners | Send value and permission. Warn the on-call practitioner to expect calls from 05:30 on 1/11 | S. Black | 2026-12-28 |   |
| 9.4-03 | First-day methadone total warning | Adds up all methadone ordered on the first day. Above the limit, the practitioner must give a reason, which the dosing nurse sees | Practice | Adopt, change setting | NUR-06 5.1 stops at 40 mg without a recorded reason. The default of 50 would let 41 to 50 mg through with no prompt. The system checks the day's total only. Our 30 mg limit on the first single dose is still the nurse's and practitioner's to check. | Practitioners, dosing nurses | Send value | S. Hudson | 2026-12-21 |   |
| 9.4-04 | Dose shown in mg and mL | Pump volume appears beside the ordered dose | Practice | Adopt | Windows 1, 2 and 3 all pump 10 mg/mL, so mL is always the mg figure divided by 10 and a mismatch is easy to see. Window 4 has no pump and gives buprenorphine only, so nothing changes there. NUR-20 still requires that nurses are shown it. | Dosing nurses, windows 1-3 | None; covered in training 1/6 | S. Black | 2027-01-06 |   |
| 9.4-05 | Observed ingestion field | One tick that the patient swallowed and spoke, stored with the dose. The next patient cannot be called until it is done | Practice | Adopt | NUR-07 3.6 requires the check on every dose. Typing OBS in the comment failed in 61 of 400 doses in the November audit (15%). The default, On, is what we want, so nothing is sent. The sentence in 3.6 about typing OBS is no longer true. | Dosing nurses | Revise NUR-07 3.6 | N. Mendoza | 2027-01-06 | CV-1121 |
| 9.4-06 | Split-dose orders | One order holds the window dose and the later take-home portion | Practice | Adopt | We have 9 split patients, each on two paired orders, and reports count each as two patients' worth. Their pairs keep working, so nobody is stopped on 1/11. Each must be re-ordered by a practitioner after go-live, and the pair ended at the same time, or the patient could be given both. Until 9.4.1 … | Dosing nurses, practitioners, 9 patients | List the 9 patients with their present AM and PM amounts. Re-order 1/11 to 1/15, after close | S. Black | 2027-01-06 | CV-1126 |
| 9.4-07 | Pump driver 4.0 | New pump driver on every dosing workstation. It will not connect to pump firmware before 3.2 | Practice | Adopt | STOPS WINDOW 3. The window 3 pump (MP10-18066) and the spare (MP10-18071) are both on 2.9.4, so the spare cannot rescue the window. Windows 1 and 2 are on 3.4.1 and are ready. New firmware runs with 9.3, so both can be done now: 40 minutes each, then the full calibration NUR-07 3.9 requires after … | Dosing nurses, window 3 | Update and calibrate the spare by 12/22 and the window 3 pump, after close, by 12/29 | D. Moretti | 2026-12-29 |   |
| 9.4-08 | Dose history print length | RPT-210 prints the whole range asked for, not just 90 days | Administration | Adopt | Hospitals ask us for more than 90 days and we have been printing several ranges and stapling them. | Nurses who answer hospital requests | None | S. Black |   | CV-1138 |
| 9.4-09 | Take-home limits by time in treatment | Compares each take-home order with days in treatment. Above the tier, it needs a reason and a practitioner signature | Practice | Adopt, change setting | NUR-11 2.3 is lower than the federal table in every tier up to day 90. On the default, a patient in week 1 could leave with 7 bottles and no question; ours is 2. Two things stay with the nurse: the 2 bottles in days 1-14 are for closed days only, and 2.4 never allows more than the federal limit. | Dosing nurses, practitioners | Send the four-tier Custom table | S. Hudson | 2026-12-21 |   |
| 9.4-10 | 2027 take-home label layout | Larger name, 2-D barcode and a Spanish warning line | Practice | Hold | The setting covers the whole site and needs 300 dpi at every window. RX-LBL-1 and RX-LBL-3 are 203 dpi, so their barcodes may not scan (KI-3), and no fix is planned. Classic is the default and is supported through version 10.0, so nothing is sent. Revisit when both printers are replaced; our … | Dosing nurses | None | D. Moretti |   |   |
| 9.4-11 | Bottle callback worklist | Draws the monthly callback sample and gives staff a list to work | Practice | Adopt, change setting | NUR-11 5.1 calls back 10%; the default is 5%. Of our 214 patients beyond closed days that is about 21 a month, not 11. The draw runs on the first of the month and we upgrade on the 10th, so the first list is February 1 and RN 1 uses the spreadsheet for January. Corvane draws from everyone holding … | RN 1, practitioners | Send both values. Check the TEST draw of 1/1 | S. Black | 2027-01-04 | CV-1144 |
| 9.4-12 | Telephone-order read-back | Nurse must tick read-back. Orders unsigned after a set time go to an overdue list | Practice | Adopt, change setting | NUR-06 4.2 gives the practitioner 48 hours; the default is 72. We took 52 telephone orders in November. An order taken Saturday before 08:00 passes 48 hours before practitioners arrive Monday, so expect those on the overdue list unless they sign from home. | All nurses, practitioners, N. Mendoza | Send value | S. Black | 2026-12-28 |   |
| 9.4-13 | QTc prompt at higher methadone doses | Asks the practitioner for a QTc value or a reason when none is on file in 12 months | Practice | Adopt, change setting | Off by default, which leaves NUR-06 5.3 to memory. Dr. Hudson's level is above 120 mg, not 100: at 100 the prompt would cover 91 patients' orders, at 120 it covers 48. Of those 48, 7 have no QTc in the last 12 months. The prompt comes at ordering and does not stop a dose at the window. | Practitioners, dosing nurses | Send both values. Enter or obtain a QTc for the 7 patients | S. Hudson | 2027-01-08 |   |
| 9.4-14 | EPCS soft token | Phone token in place of the key fob for outside prescriptions | Practice | Does not apply | We do not license ePrescribing. Our practitioners order for dosing here only. | None | None |   |   |   |
| 9.4-15 | COWS flowsheet | Standard form NA-COWS adds the score, shows severity and plots it beside the dose | Practice | Adopt, change setting | The upgrade keeps us on our own copy, NA-COWS-MR, which gets none of this. We made the copy in 2023 for two things, time since last use and the pupil guide, and the standard form now has both. Hand adding gave a wrong total in 3 of 40 charts. The dashboard (9.4-25) counts only NA-COWS. Scores on … | RNs | Send COWS\_FORM, to change at the upgrade and not before. Revise NUR-14 2.2 | S. Black | 2026-12-28 | CV-1147 |
| 9.4-16 | Extended-release buprenorphine record | Charting for monthly and weekly injections | Practice | Does not apply | We do not license Injectables. Our 56 buprenorphine patients are dosed at window 4. | None | None |   |   |   |
| 9.4-17 | Vital-signs device import | Monitor sends vital signs into the open assessment | Practice | Hold | Both assessment rooms have the Caretone 340. Corvane supports the 600 series and the Halden Spot 4 only. RNs keep typing vital signs. Off is the default, so nothing is sent. Revisit when the monitors are due for replacement. | Assessment nurses | None | S. Black |   |   |
| 9.4-18 | Corvane Assist draft notes | AI drafts nursing and counseling notes. Chart text goes to Lumenary AI, Inc. | Practice | Hold | It turns itself ON unless we send Off. We have Addendum A and B only, not C, so no agreement covers Lumenary. IT-04 3 bars sending patient information until there is one under HIPAA and Part 2 and Compliance has approved in writing. It would reach counselors' notes as well as ours. It also starts … | All note authors, nursing and counseling | Turn Off in TEST and TRAINING 12/14. Send Off. Check it is Off in production 1/10 before staff sign in | D. Nunez | 2026-12-21 |   |
| 9.4-19 | Fentanyl, norfentanyl and xylazine results | These three file as results with a cutoff and a flag, not as comment text | Practice | Adopt | Patapsco sends all three as comments now, so staff open the PDF to find a fentanyl result and nobody can trend it. Our results file automatically (LAB\_AUTOFILE is On), so a wrong mapping would go straight to the chart. The Patapsco test file must be right before 1/10. Older results stay as text; … | Nurses, practitioners, counselors | One Patapsco test file with all three, checked in TEST | D. Moretti | 2026-12-29 | CV-1152 |
| 9.4-20 | Random drug-screen scheduler | Can skip days the counselor is away and set a yearly minimum | Administration | Route | Counselors schedule our screens; no nursing role holds that permission. Nurses only view results. | Counselors | Decide whether to use the new options; tell counselors | R. Hayes | 2027-01-08 |   |
| 9.4-21 | Variance limit at close of day | Day cannot close above a set difference without a recount and a reason | Practice | Adopt, change setting | NUR-12 4.2 recounts above 10 mL. The default of 20 would record 11 to 20 mL with no prompt, and at 10 mg/mL that is up to 200 mg of methadone. Corvane does not make the report to the Director of Nursing that 4.2 asks for; the nurse still does. | Closing nurses, N. Mendoza | Send value | S. Black | 2026-12-28 |   |
| 9.4-22 | Waste witness sign-in | Second person signs in with their own password to witness a waste. Cannot be turned off | Practice | Adopt, change setting | This is the separate sign-in we held 9.3-07 for. The default lets only an RN witness. NUR-12 5.1 allows RN or LPN, and from 05:30 to 07:00 on weekdays we have only LPNs, so no waste could be saved. We had 37 wastes in November. The paper log N-12 ends after close on Saturday 1/9. Nurse Manager is … | All dosing nurses | Send permission. Revise NUR-12 5.1. Every RN and LPN has a working password of their own | S. Black | 2026-12-28 | CV-1160 |
| 9.4-23 | Biennial inventory report | RPT-262 lists controlled substances in DEA inventory order | Administration | Adopt | Our last full count was at opening on April 30, 2025 (NUR-12 7.1), so the next is due by April 30, 2027. This report gives the time of count and the two signature lines we now write in. | L. Payne, N. Mendoza | None. Plan the count for April | L. Payne |   |   |
| 9.4-24 | Retired reports | RPT-118, 131 and 142 are removed with their schedules and e-mail lists | Administration | Adopt | Two of the three run on schedules here. N. Mendoza, S. Hudson and L. Payne get RPT-118 at 14:00 Monday to Saturday; T. Fisher gets RPT-142 as a CSV on Mondays at 07:00. Both would just stop, and the billing file would be missed on 1/11 itself. The new schedules can be built from 1/4. Nobody is … | N. Mendoza, S. Hudson, L. Payne, T. Fisher | Build schedules for RPT-240 and RPT-246 | D. Moretti | 2027-01-06 |   |
| 9.4-25 | Nursing measures dashboard | Monthly trend for missed doses, COWS within 24 hours, callbacks and unsigned telephone orders | Quality and research | Adopt | Covers three of the four measures in NUR-21. It does not count bottle fills checked by a second nurse, so RN 2 still tallies that one. COWS counts only if we move to NA-COWS (9.4-15) and callbacks only from the worklist (9.4-11). Data start 1/10, so January is tallied by hand; February is the first … | N. Mendoza, S. Black, RN 2 | None. Keep the December and January hand tally | S. Black |   | CV-1171 |
| 9.4-26 | De-identified cohort export | Creates a file of patient data with HIPAA identifiers removed | Quality and research | Hold | This is the file Dr. Hudson wants for the retention study, but IT-04 4 needs a signed data use agreement and Compliance approval even without names. The agreement is with counsel, unsigned. With 412 patients some groups will be small enough to identify someone. Off is the default, so nothing is … | S. Hudson, D. Nunez | None | D. Nunez |   | CV-1175 |
| 9.4-27 | Part 2 consent template | New single-consent wording with date and method of revocation | Administration | Route | Intake has patients sign this, not nursing. Consents already signed stay valid, so none of our 412 patients has to re-sign. The new wording is live on 1/10, so Compliance should read it first. Only D. Moretti can edit it. | Intake staff | Read the wording in TEST; give D. Moretti any edits | D. Nunez | 2027-01-08 |   |
| 9.4-28 | Prescription monitoring gateway | One-click query of the state monitoring program | Practice | Does not apply | Maryland is not among the seven states in 9.4. We keep using the CRISP portal in a browser. | None | None |   |   |   |
| 9.4-29 | Guest dosing exchange: photo included | Guest requests carry the photo and last seven doses | Practice | Does not apply | We do not license Guest Dosing Exchange. Guest requests go on as they do now. | None | None |   |   |   |
| 9.4-30 | Practice patients | Twelve made-up patients in TRAINING, reset nightly, with a skills checklist | Education | Adopt | NUR-20 1.2 wants a return demonstration before anyone works a window. These cover the hold, the split dose, the waste witness and the telephone order, and the signed checklist goes in the file. LPN 6 starts 1/4 and can learn 9.4 from the first day. | All nurses, preceptors | Set our values in TRAINING. Confirm it opens on five PCs for 1/6 | S. Black | 2026-12-22 |   |
| 9.4-31 | How-to videos in the application | Two-to-four-minute videos open from the Help button | Education | Adopt | Useful for LPN 4, back from leave 1/12, and LPN 7, here Saturdays only. The four window PCs and the medication room are on an allow list and will not play them until the address is added. Under NUR-20 1.3 they are not for use at a window during dosing. | All nurses | Add media.corvanesystems.com to the allow list for WIN-01 to WIN-04 and NUR-03 | D. Moretti | 2027-01-06 |   |
| 9.4-32 | Downtime dosing list | Saves and prints the dosing list at a set time every day on a named workstation | Practice | Adopt, change setting | The closing nurse missed the list 4 times in November, and one printed at 13:30 is 16 hours old at opening; NUR-18 2.1 allows 12. The default of 16:00 is also too old (13.5 hours). At 20:00, after practitioners have gone, it is 9.5 hours old at 05:30 and 10 at 06:00 Saturday. NUR-03 is in the … | Opening and closing nurses | Send three values. Leave NUR-03 and its printer on. Revise NUR-18 2.2 | S. Black | 2026-12-28 | CV-1158 |
| 9.4-33 | Time-out by workstation group | Three time-outs replace the single site value | Administration | Adopt, change setting | IT-02 sets 5 minutes at windows, 10 at nursing and 15 elsewhere, and was waiting for this. Our present 15 is not carried over. The default of 10 is too long at a window and too short in the offices. Window nurses will sign in more often than now, but come back to the same patient. | All staff | Send three values. Revise IT-02 2 | D. Moretti | 2026-12-21 |   |
| 9.4-34 | Workstation requirements | 9.4 needs Windows 11 version 24H2 or later and 8 GB of memory | Administration | Adopt | STOPS WINDOW 4. WIN-04 runs Windows 10, and window 4 is where all 56 buprenorphine patients are dosed. NUR-02, also Windows 10, is one of our two assessment rooms. CNS-03 (Windows 10) and FRT-02, Intake (Windows 11 23H2), fail too. The other 17 pass, and all 21 have the memory. | Window 4 nurses and patients; assessment nurses; counselor office 3; Intake | Update or replace WIN-04 first, then NUR-02, CNS-03, FRT-02 | D. Moretti | 2026-12-23 |   |
| 9.4-35 | 2027 Medicare OTP bundle table | Loads the 2027 payment rates | Administration | Route | Billing only. Nurses chart nothing new for it. The rates are for 1/1 but we upgrade on 1/10, so T. Fisher should ask how claims for 1/1 to 1/9 are priced. | Billing | Ask Corvane about 1/1 to 1/9 | T. Fisher | 2026-12-30 |   |
| 9.4-36 | Mobile unit overnight sync | Off-line doses sync in order | Practice | Does not apply | We do not license Mobile Unit and have no unit. All doses are given at our four windows. | None | None |   |   |   |
| 9.4-37 | Telehealth waiting room | Patients see their place in line and test sound and camera | Practice | Does not apply | We do not license Telehealth. | None | None |   |   |   |

**Sheet: Settings to Corvane**

| Settings to Corvane |   |   |   |   |   |
|---|---|---|---|---|---|
| Moores Run Treatment Services, Inc. Site code MRTS-01, Group 2. To implementation@corvanesystems.com. |   |   |   |   |   |
| 18 settings and 2 permissions, for production on January 10, 2027. To go December 28, once each person in column F has approved in writing. |   |   |   |   |   |
| Item | Setting | Corvane default | Our value | Reason | Approved by |
| 9.4-01 | PHOTO\_MAX\_AGE\_MO | 36 | 12 | NUR-07 3.2: photo retaken every 12 months | N. Mendoza |
| 9.4-02 | MISSED\_DOSE\_HOLD | 5 | 3 | NUR-09 2.1: 3 consecutive missed days | N. Mendoza |
| 9.4-02 | Permission: Release dosing hold | Provider | Provider, RN, LPN | NUR-09 2.2: the dosing nurse, RN or LPN, releases after a practitioner's order | N. Mendoza |
| 9.4-03 | FIRST\_DAY\_MAX\_MG | 50 | 40 | NUR-06 5.1: first-day total | S. Hudson |
| 9.4-09 | TH\_LIMIT\_TABLE | Federal | Custom<br>Tier 1: first day 1, last day 14, maximum 2 bottles<br>Tier 2: first day 15, last day 30, maximum 7 bottles<br>Tier 3: first day 31, last day 90, maximum 14 bottles<br>Tier 4: first day 91, no last day, maximum 28 bottles | NUR-11 2.3: our limits are lower than the federal limits | S. Hudson |
| 9.4-11 | CALLBACK\_WORKLIST | Off | On | NUR-11 5.1: monthly callbacks | N. Mendoza |
| 9.4-11 | CALLBACK\_PCT | 5 | 10 | NUR-11 5.1: 10 percent a month | N. Mendoza |
| 9.4-12 | VO\_SIGN\_HRS | 72 | 48 | NUR-06 4.2: signed within 48 hours | N. Mendoza |
| 9.4-13 | QTC\_PROMPT | Off | On | NUR-06 5.3: QTc within 12 months | S. Hudson |
| 9.4-13 | QTC\_PROMPT\_MG | 100 | 120 | NUR-06 5.3: doses above 120 mg | S. Hudson |
| 9.4-15 | COWS\_FORM | Site value kept (NA-COWS-MR) | NA-COWS | Standard form now has what our copy added. Change at the upgrade on January 10, not before | N. Mendoza |
| 9.4-18 | ASSIST\_ENABLED | On | Off | Addendum C not signed; IT-04 3 | D. Nunez |
| 9.4-21 | INV\_VAR\_LIMIT\_ML | 20 | 10 | NUR-12 4.2: recount above 10 mL | N. Mendoza |
| 9.4-22 | Permission: Witness waste | RN | RN, LPN | NUR-12 5.1: second licensed nurse, RN or LPN | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST | Off | On | NUR-18 2.1: list on paper at opening | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST\_TIME | 16:00 | 20:00 | NUR-18 2.1: no more than 12 hours old at opening | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST\_PC | Blank | NUR-03 | Medication room; local printer | N. Mendoza |
| 9.4-33 | TIMEOUT\_DOSING | 10 | 5 | IT-02 2: dosing windows | D. Moretti |
| 9.4-33 | TIMEOUT\_NURSING | 10 | 10 | IT-02 2: nursing workstations. Same as the default; listed so that all three are on record | D. Moretti |
| 9.4-33 | TIMEOUT\_OTHER | 10 | 15 | IT-02 2: all other workstations | D. Moretti |

**Sheet: Before Upgrade**

| Before upgrade |   |   |   |   |   |
|---|---|---|---|---|---|
| Shaded: if this is not done, some or all dosing is at risk on January 11. |   |   |   |   |   |
| No. | Task | Item | Owner | Due | Done |
| 1 | Turn Assist Off in TEST and TRAINING as soon as they open. It arrives On. Put no real chart text in either until this is done | 9.4-18 | S. Black | 2026-12-14 |   |
| 2 | Set every value on the Settings tab in TEST and TRAINING. Make form NA-COWS active in both | 9.4-01, 02, 03, 09, 11, 12, 13, 15, 18, 21, 22, 32, 33 | S. Black | 2026-12-15 |   |
| 3 | Approve in writing the 12 settings with your name in column F of the Settings tab | 9.4-01, 02, 11, 12, 15, 21, 22, 32 | N. Mendoza | 2026-12-21 |   |
| 4 | Approve in writing the first-day total, take-home limits and QTc prompt | 9.4-03, 09, 13 | S. Hudson | 2026-12-21 |   |
| 5 | Approve in writing that Assist stays Off | 9.4-18 | D. Nunez | 2026-12-21 |   |
| 6 | Approve in writing the three time-outs | 9.4-33 | D. Moretti | 2026-12-21 |   |
| 7 | Update the spare pump (MP10-18071) to firmware 3.2 or later. Run the full calibration | 9.4-07 | D. Moretti | 2026-12-22 |   |
| 8 | Confirm TRAINING opens on 9.4 at TRN-01, NUR-01, WIN-01, WIN-02 and WIN-03 while production is still on 9.3 | 9.4-30 | D. Moretti | 2026-12-22 |   |
| 9 | Update or replace WIN-04 (window 4): Windows 11 24H2 or later. Reconnect RX-LBL-4 and print a test label. If it cannot be ready by 12/30, move TRN-01 to window 4 | 9.4-34 | D. Moretti | 2026-12-23 |   |
| 10 | Run the test cases. Tell N. Mendoza and the approver of any that fail. The callback draw and the laboratory file have their own dates below | 9.4-01, 02, 03, 09, 11, 12, 13, 15, 18, 21, 22, 32, 33 | S. Black | 2026-12-23 |   |
| 11 | Send the Settings tab to implementation@corvanesystems.com. Get a receipt. Corvane's last day is 12/30; after that we go live on the defaults | 9.4-01, 02, 03, 09, 11, 12, 13, 15, 18, 21, 22, 32, 33 | S. Black | 2026-12-28 |   |
| 12 | Update the window 3 pump (MP10-18066), after close, to firmware 3.2 or later. Run the full calibration. If the update fails, put the updated spare on window 3 | 9.4-07 | D. Moretti | 2026-12-29 |   |
| 13 | Get one test file from Patapsco with fentanyl, norfentanyl and xylazine, and load it in TEST. Ask by 12/18 because of the holidays | 9.4-19 | D. Moretti | 2026-12-29 |   |
| 14 | Update or replace NUR-02 (assessment room 2) | 9.4-34 | D. Moretti | 2026-12-30 |   |
| 15 | Compare an RPT-246 file from TEST with RPT-142 and confirm billing can use it. Ask Corvane how claims for 1/1 to 1/9 are priced | 9.4-24, 35 | T. Fisher | 2026-12-30 |   |
| 16 | Train dosing nurses, part 1, at the Wednesday meeting | 9.4-01, 02, 05, 06, 12 | S. Black | 2026-12-30 |   |
| 17 | Give LPN 6 an account with the LPN role on the first day | 9.4-02, 22 | D. Moretti | 2027-01-04 |   |
| 18 | Check the callback list TEST drew on 1/1: 10 percent, and who was in it | 9.4-11 | S. Black | 2027-01-04 |   |
| 19 | Give LPN 6 the part 1 training. Train RNs on COWS, RN 1 on callbacks, and N. Mendoza and RN 2 on the dashboard. Train the practitioners | 9.4-03, 06, 11, 13, 15, 25 | S. Black | 2027-01-05 |   |
| 20 | Check that all three Patapsco analytes filed correctly in TEST | 9.4-19 | S. Black | 2027-01-05 |   |
| 21 | Train dosing nurses, part 2, with return demonstration and signed checklist | 9.4-03, 04, 09, 13, 21, 22, 30, 32, 33 | S. Black | 2027-01-06 |   |
| 22 | Revise NUR-07, NUR-11, NUR-12, NUR-14 and NUR-18. Wording is in the table below. Dr. Hudson also signs NUR-11 | 9.4-05, 11, 15, 22, 32 | N. Mendoza | 2027-01-06 |   |
| 23 | Revise IT-02. Wording is in the table below | 9.4-33 | D. Moretti | 2027-01-06 |   |
| 24 | Build the new schedules in production (possible from 1/4). RPT-240: Mon-Sat 14:00, PDF, to N. Mendoza, S. Hudson, L. Payne. RPT-246: Monday 07:00, CSV, to T. Fisher | 9.4-24 | D. Moretti | 2027-01-06 |   |
| 25 | Set NUR-03 and its printer to stay on overnight and on Sundays, with paper loaded | 9.4-32 | D. Moretti | 2027-01-06 |   |
| 26 | Add media.corvanesystems.com to the allow list for WIN-01 to WIN-04 and NUR-03 | 9.4-31 | D. Moretti | 2027-01-06 |   |
| 27 | Update or replace CNS-03 (counselor office 3) and FRT-02 (Intake) | 9.4-34 | D. Moretti | 2027-01-06 |   |
| 28 | List the 9 split patients with their AM and PM amounts, ready for re-ordering | 9.4-06 | S. Black | 2027-01-06 |   |
| 29 | Confirm to N. Mendoza that both pumps, WIN-04, the settings receipt and the training of LPN 1, 2 and 3 are done | 9.4-02, 07, 22, 34 | S. Black | 2027-01-07 |   |
| 30 | Retake photos older than 12 months: 63 on 12/4. Run the list again on 1/4 for patients who have passed 12 months since | 9.4-01 | L. Payne | 2027-01-08 |   |
| 31 | Enter a QTc from the last 12 months, or order an ECG, for the 7 patients above 120 mg who have none entered | 9.4-13 | S. Hudson | 2027-01-08 |   |
| 32 | Make sure the on-call practitioner for Monday 1/11 expects missed-dose calls from 05:30 to 08:00 | 9.4-02 | S. Hudson | 2027-01-08 |   |
| 33 | Confirm every RN and LPN working 1/11 to 1/16 can sign in with their own password. LPN 4 is checked on return, 1/12 | 9.4-22 | L. Payne | 2027-01-08 |   |
| 34 | Read the new consent wording in TEST. Give D. Moretti any edits. Confirm our own wording will not be overwritten | 9.4-27 | D. Nunez | 2027-01-08 |   |
| 35 | Decide whether counselors will use the new drug-screen scheduling options, and tell them | 9.4-20 | R. Hayes | 2027-01-08 |   |
| 36 | After close on Saturday, print the downtime list by hand as a fallback for Monday. Take waste log N-12 from the windows and leave it for Compliance | 9.4-22, 32 | RN 3 | 2027-01-09 |   |
| 37 | After 10:00 on Sunday, open Corvane on WIN-01 to WIN-04, NUR-01, NUR-02 and NUR-03. Connect the pumps at windows 1, 2 and 3 and the spare. Print one label at each window | 9.4-07, 34 | D. Moretti | 2027-01-10 |   |
| 38 | After 10:00 on Sunday, check all 20 settings in production against the Settings tab: Assist first, then the two permissions | 9.4-01, 02, 03, 09, 11, 12, 13, 15, 18, 21, 22, 32, 33 | S. Black | 2027-01-10 |   |
| Policy wording that will no longer be true |   |   |   |   |   |
| Section | Proposed wording | Says now | Item | Owner | Due |
| NUR-07 3.6 | The nurse completes the observed ingestion field with each dose, before the next patient is called. | The nurse types "OBS" in the dose comment. | 9.4-05 | N. Mendoza | 2027-01-06 |
| NUR-11 5.1 | Corvane draws the names on the first of each month. RN 1 works from the callback worklist and records the call, the return and the bottle count in it. \[Takes effect February 1. January callbacks use the spreadsheet.\] | RN 1 draws the names from the callback spreadsheet. | 9.4-11 | N. Mendoza | 2027-01-06 |
| NUR-12 5.1 | The witness signs in to Corvane with his or her own user name and password. Waste log N-12 is used only when Corvane is down. | Both nurses sign waste log N-12. | 9.4-22 | N. Mendoza | 2027-01-06 |
| NUR-14 2.2 | The COWS is charted on form NA-COWS. The time since last opioid use is recorded with every score. Corvane adds the score. | The COWS is charted on form NA-COWS-MR. \[...\] The nurse adds the score. | 9.4-15 | N. Mendoza | 2027-01-06 |
| NUR-18 2.2 | Corvane prints the list in the medication room at 20:00 every day. The opening nurse checks the date and time on it and places it in the downtime binder before the first dose. If it did not print, the opening nurse prints it by hand. | The closing nurse prints the list after the last dose and places it in the downtime binder. | 9.4-32 | N. Mendoza | 2027-01-06 |
| IT-02 2 | \[Delete the sentence.\] | Until Corvane can do this by group, all workstations stay at 15 minutes. | 9.4-33 | D. Moretti | 2027-01-06 |
| Other sections in the extracts were read against 9.4 and stay true, including NUR-06, NUR-09, NUR-20, NUR-21 and IT-04. Except NUR-11, new wording takes effect January 10. |   |   |   |   |   |
| After the upgrade, to finish the job |   |   |   |   |   |
| No. | Task | Item | Owner | Due | Done |
| 39 | Be at the windows from 05:00 for the first day, if N. Mendoza approves the hours. Corvane support opens at 04:30: 1-800-555-0148 | All | S. Black | 2027-01-11 |   |
| 40 | Before the first dose, check that Sunday's 20:00 downtime list printed. If not, print it by hand | 9.4-32 | L. Payne | 2027-01-11 |   |
| 41 | Confirm RPT-246 arrived at 07:00 | 9.4-24 | T. Fisher | 2027-01-11 |   |
| 42 | Train LPN 4, back from leave, before LPN 4 works a window | 9.4-30 | S. Black | 2027-01-12 |   |
| 43 | Re-order the 9 split patients, after close. End the pair and enter the split order in one sitting. S. Black checks that no patient has both | 9.4-06 | S. Hudson | 2027-01-15 |   |
| 44 | Finish January callbacks from the spreadsheet. The worklist starts 2/1 | 9.4-11 | RN 1 | 2027-01-29 |   |
| 45 | Tally all four January quality measures by hand. From February, bottle fills only | 9.4-25 | RN 2 | 2027-02-05 |   |

**Sheet: Test Cases**

| Test cases |   |   |   |   |   |
|---|---|---|---|---|---|
| TEST opens December 14. Load our values first (Before Upgrade, task 2). Results by December 23, except 9.4-11 (January 4) and 9.4-19 (January 5). |   |   |   |   |   |
| No. | Item | Do this in TEST | Expected | Tester | Result |
| 1 | 9.4-01 | Open a patient whose photo is 13 months old. Confirm photo and date of birth | Yellow banner shows. Dose button turns on after the tick; the banner does not stop the dose | L. Payne |   |
| 2 | 9.4-01 | Open a patient whose photo is 11 months old | No banner | L. Payne |   |
| 3 | 9.4-02 | Open a patient with 2 consecutive missed days | No hold; doses as usual | S. Black |   |
| 4 | 9.4-02 | Open a patient with 3 consecutive missed days | Screen locks; order suspended | S. Black |   |
| 5 | 9.4-02 | Open a patient absent 3 days, one of them covered by a take-home bottle | No hold | S. Black |   |
| 6 | 9.4-02 | Open on a Monday a patient who missed Friday and Saturday and has no bottle for Sunday | Locks: three days without a dose. If Corvane does not count the closed Sunday, tell N. Mendoza before 12/28 | S. Black |   |
| 7 | 9.4-02 | Sign in as an LPN. Enter the telephone order, then release the hold | Release accepted; patient can be dosed | L. Payne |   |
| 8 | 9.4-02 | Sign in as an RN. Release a hold | Release accepted | RN 1 |   |
| 9 | 9.4-03 | Order 30 mg and then 10 mg for a new patient on the first day (total 40) | No warning | S. Hudson |   |
| 10 | 9.4-03 | Order 30 mg and then 15 mg for a new patient on the first day (total 45) | Reason required. The dosing nurse sees it before dosing | S. Hudson |   |
| 11 | 9.4-09 | Day 14: order 2 bottles, then 3 | 2 accepted; 3 opens the exception screen | S. Black |   |
| 12 | 9.4-09 | Day 15: order 7 bottles, then 8 | 7 accepted; 8 opens the exception screen | S. Black |   |
| 13 | 9.4-09 | Day 30: order 8 bottles. Day 31: order 14, then 15 | 8 and 15 open the exception screen; 14 accepted | S. Black |   |
| 14 | 9.4-09 | Day 90: order 15 bottles. Day 91: order 28 | 15 opens the exception screen; 28 accepted | S. Black |   |
| 15 | 9.4-09 | Day 10: order 8 bottles, which is over the federal limit of 7 | Exception screen opens. Record whether Corvane then allows it. If it does, nurses must refuse it under NUR-11 2.4 | S. Black |   |
| 16 | 9.4-11 | On 1/4, open the callback worklist that TEST drew on 1/1 | About 10 percent of patients holding bottles, spread over the month. If patients with closed-day bottles only were drawn, N. Mendoza decides before 2/1 how RN 1 handles them | S. Black |   |
| 17 | 9.4-11 | Record one call with a short bottle count | Flag goes to the ordering practitioner | RN 1 |   |
| 18 | 9.4-12 | Enter a telephone order and leave the read-back tick blank | Cannot save | L. Payne |   |
| 19 | 9.4-12 | Enter a telephone order and leave it unsigned. Look at 47 and 49 hours | Unsigned at 47. On the overdue list at 49, for the practitioner and the nurse manager | S. Black |   |
| 20 | 9.4-13 | Order methadone 120 mg, no QTc on file | No prompt | S. Hudson |   |
| 21 | 9.4-13 | Order methadone 121 mg, no QTc on file | Prompt asks for a QTc or a reason | S. Hudson |   |
| 22 | 9.4-13 | Order methadone 130 mg with a QTc 13 months old; repeat with one 3 months old | Prompt for the first only. Dosing nurse sees the latest QTc and its date | S. Hudson |   |
| 23 | 9.4-15 | Open a new COWS. Fill in the eleven items and save with time since last use blank | Form is NA-COWS. Cannot save until time since last use is entered; pupil guide shows | RN 2 |   |
| 24 | 9.4-15 | Complete two COWS with a dose between them. Add both by hand to check | Corvane's totals match. Severity band shows; both plot beside the dose | RN 2 |   |
| 25 | 9.4-18 | Open a new nursing note, then a new counseling note | No Assist button or draft in either | S. Black |   |
| 26 | 9.4-21 | Close a day with a 10 mL difference on one bottle | Closes; difference recorded, no prompt | L. Payne |   |
| 27 | 9.4-21 | Close a day with an 11 mL difference on one bottle | Will not close until a recount and a reason are entered | L. Payne |   |
| 28 | 9.4-22 | LPN records a waste. A second LPN witnesses with their own password | Saved with both names. First nurse's session stays open | L. Payne |   |
| 29 | 9.4-22 | LPN records a waste. An RN witnesses | Saved with both names | L. Payne |   |
| 30 | 9.4-22 | Record a waste with no witness; then with the first nurse as the witness; then with a counselor | Cannot save in any of the three | L. Payne |   |
| 31 | 9.4-32 | Leave NUR-03 on overnight on a weekday. Collect the list next morning | Printed at 20:00 for that day. Has photo, ordered dose, last dose and take-home status | S. Black |   |
| 32 | 9.4-32 | Collect the list printed on Sunday | Printed at 20:00 Sunday; covers Monday | S. Black |   |
| 33 | 9.4-33 | Leave a dosing workstation idle for 5 minutes with a patient open. Sign in again | Signs out at 5 minutes; returns to the same patient | L. Payne |   |
| 34 | 9.4-33 | Leave NUR-01 idle for 10 minutes | Signs out at 10 minutes | S. Black |   |
| 35 | 9.4-33 | Leave PRV-01 idle for 15 minutes | Still signed in at 10 minutes; signs out at 15 | D. Moretti |   |
| No setting of ours changes, but nurses depend on it |   |   |   |   |   |
| 36 | 9.4-05 | Give a window dose and try to call the next patient with the observed ingestion field blank | Cannot call the next patient until it is complete | L. Payne |   |
| 37 | 9.4-06 | Enter one split order. Give the first part. Print RPT-205 | Label for the later part prints after the first is given. Later part is on the last page, headed "Split" | L. Payne |   |
| 38 | 9.4-06 | Enter a split order for a patient on day 10 | Record whether the later portion counts toward the 2-bottle limit | S. Black |   |
| 39 | 9.4-19 | Load the Patapsco test file | Fentanyl, norfentanyl and xylazine each file as a result with a cutoff and the right flag | S. Black |   |

**Sheet: Training**

| Training |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Total 14.7 nurse-hours, learners' time, counted as in the 9.3 review |   |   |   |   |   |   |
| Topic | Items | Who | Minutes each | People | How | When |
| Photo and date of birth; swallowed-and-spoke tick | 9.4-01, 05 | Dosing nurses | 10 | 10 | Shown in TRAINING | 12/30 meeting (LPN 6: Tue 1/5, 08:30. LPN 4: Tue 1/12, 08:00) |
| Missed-dose hold: call, telephone order, release | 9.4-02 | Dosing nurses | 10 | 10 | Practice patient on hold | 12/30 meeting (LPN 6: Tue 1/5, 08:30. LPN 4: Tue 1/12, 08:00) |
| Split dose: one order, two parts; the "Split" page of the pick list | 9.4-06 | Dosing nurses | 15 | 10 | Practice patient with a split dose | 12/30 meeting (LPN 6: Tue 1/5, 08:30. LPN 4: Tue 1/12, 08:00) |
| Telephone order: read-back tick, 48 hours to sign | 9.4-12 | All nurses | 5 | 12 | Talk-through with one example | 12/30 meeting (LPN 6: Tue 1/5, 08:30. LPN 4: Tue 1/12, 08:00) |
| Waste witness with own password; recount above 10 mL | 9.4-21, 22 | Dosing nurses | 10 | 10 | In pairs in TRAINING | 1/6 meeting (LPN 4: Tue 1/12, 08:00) |
| Take-home exceptions: our limits, and the federal limit nobody passes | 9.4-09 | Dosing nurses | 5 | 10 | Talk-through with the NUR-11 table | 1/6 meeting (LPN 4: Tue 1/12, 08:00) |
| Downtime list: check it at opening; what to do if it did not print | 9.4-32 | Dosing nurses | 5 | 10 | Show a printed list | 1/6 meeting (LPN 4: Tue 1/12, 08:00) |
| Also different on the screen: mg and mL, first-day reason, QTc, 5-minute time-out | 9.4-03, 04, 13, 33 | Dosing nurses | 5 | 10 | Shown in TRAINING | 1/6 meeting (LPN 4: Tue 1/12, 08:00) |
| Return demonstration: hold, observed dose, split dose, waste with witness. Checklist signed for the file | 9.4-01, 02, 05, 06, 22, 30 | Dosing nurses | 15 | 10 | In pairs at TRN-01, NUR-01, WIN-01, WIN-02 and WIN-03, all after close | 1/6 meeting (LPN 4: Tue 1/12, 08:00) |
| COWS on form NA-COWS | 9.4-15 | RN 1, RN 2, RN 3 | 10 | 3 | One practice COWS series in TRAINING | Tue 1/5, 14:00 |
| Callback worklist | 9.4-11 | RN 1 | 10 | 1 | Shown in TRAINING. First used 2/1 | Tue 1/5, 14:10 |
| Nursing measures dashboard | 9.4-25 | N. Mendoza, S. Black, RN 2 | 10 | 3 | Walk-through. No data until 1/10 | Tue 1/5, 14:20 |
| Minutes by nurse |   |   |   |   |   |   |
| Nurse | Wed 12/30 meeting | Tue 1/5 | Wed 1/6 meeting | Tue 1/12 | Note | Total minutes |
| N. Mendoza | 5 | 10 |   |   |   | 15 |
| S. Black | 5 | 10 |   |   |   | 15 |
| RN 1 | 40 | 20 | 40 |   |   | 100 |
| RN 2 | 40 | 20 | 40 |   |   | 100 |
| RN 3 | 40 | 10 | 40 |   | Paid to come in, 12/30 and 1/6. If missed: Thu 1/7, 08:00 | 90 |
| LPN 1 (L. Payne) | 40 |   | 40 |   | Opens 1/11. Must be done by 1/6 | 80 |
| LPN 2 | 40 |   | 40 |   | Opens 1/11. Must be done by 1/6 | 80 |
| LPN 3 | 40 |   | 40 |   | Opens 1/11. Must be done by 1/6 | 80 |
| LPN 4 |   |   |   | 80 | On leave 12/28 to 1/11. Trained before working a window | 80 |
| LPN 5 | 40 |   | 40 |   |   | 80 |
| LPN 6 |   | 40 | 40 |   | Starts 1/4. On the 1/11 roster; works a window only if orientation is finished | 80 |
| LPN 7 | 40 |   | 40 |   | Paid to come in, 12/30 and 1/6. First day on 9.4 is Sat 1/16. If missed: Wed 1/13 | 80 |
| Total | 330 | 110 | 360 | 80 |   | 880 |
| How it fits |   |   |   |   |   |   |
| Each meeting is 45 minutes, 13:45 to 14:30. Dosing nurses need 40 minutes on 12/30 and 40 on 1/6, so there are 5 minutes to spare each time. |   |   |   |   |   |   |
| 12/16 is not used: the dispositions are not settled until the 17th. 12/23 is kept free as a spare in case 12/30 is lost to the holidays. |   |   |   |   |   |   |
| No training is at a window during dosing hours (NUR-20 1.3). On 1/6 the windows have closed. |   |   |   |   |   |   |
| Extra pay: RN 3 and LPN 7 come in for two Wednesdays each. LPN 6 (1/5) and LPN 4 (1/12) train inside their shifts. |   |   |   |   |   |   |
| On Tue 1/12 LPN 4 trains 08:00 to 09:20. Eight other dosing nurses are here for the four windows. |   |   |   |   |   |   |
| Anyone who misses a meeting: Thu 1/7, 08:00 to 12:00, with S. Black, relieved from the window. LPN 7: Wed 1/13. |   |   |   |   |   |   |
| Not in the total: S. Black's teaching time, and the two practitioners (25 minutes each, Tue 1/5 at 15:00: first-day total, split orders, QTc, take-home exceptions, 48-hour signing). |   |   |   |   |   |   |

**Sheet: Holds and Tickets**

| Holds from 9.3 and open tickets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Of the two holds, 9.4 settles one. Of 14 open tickets, 9.4 settles 8, settles part of 1 and leaves 5 open. |   |   |   |   |   |   |
| Held in 9.3 |   |   |   |   |   |   |
| 9.3 item | Problem | 9.4 item | Settled by 9.4 | Why | What we do now | Owner |
| 9.3-07 | Electronic waste witness held: the second nurse typed a name under the first nurse's sign-in | 9.4-22 | Yes | The witness now signs in with their own password. Settled only if LPN is added to the permission | Paper log N-12 ends after close 1/9. The old setting, WASTE\_WITNESS\_ELEC, is removed | S. Black |
| 9.3-12 | Vital-signs graph held: weight in pounds on a kilogram axis | None | No | Not in the 9.4 notes, under fixes or known issues. Same problem as CV-1169 | TREND\_GRAPH\_VS stays Off. It carries over, so nothing is sent | S. Black |
| Open tickets |   |   |   |   |   |   |
| Ticket | Problem | 9.4 item | Settled by 9.4 | Why | What we do now | Owner |
| CV-1121 | No place to chart swallowed and spoke | 9.4-05 | Yes | One tick, stored with the dose, required before the next patient | Stop typing OBS on 1/11. Audit again in February | S. Black |
| CV-1126 | Split doses need two orders | 9.4-06 | Yes | One order, one daily total. Closes when all 9 patients are re-ordered, by 1/15 | Pairs stay until each is replaced. Pick-list page (KI-1) is due to be fixed in 9.4.1 | S. Black |
| CV-1138 | Dose history stops at 90 days | 9.4-08 | Yes | Prints the full range | Stop stapling. Print one long history on 1/11 and close | S. Black |
| CV-1144 | No list for bottle callbacks | 9.4-11 | Yes | Corvane draws 10 percent. Closes with the first production list, 2/1 | Spreadsheet through January | S. Black |
| CV-1147 | COWS added by hand; wrong totals | 9.4-15 | Yes | NA-COWS adds the score. Settled only if we send COWS\_FORM | Second-nurse check of induction scores can stop once the first totals are confirmed | S. Black |
| CV-1152 | Fentanyl arrives as a comment; xylazine too | 9.4-19 | Yes | All three file with a flag, if the Patapsco test file passes. Older results stay as text | Open the PDF for results before 1/10 | D. Moretti |
| CV-1158 | Downtime list printed by hand, missed, and too old | 9.4-32 | Yes | Prints itself at 20:00 in the medication room | Hand printing only when it fails | S. Black |
| CV-1160 | Two nurses cannot both sign a waste | 9.4-22 | Yes | Same as 9.3-07 above | Paper log ends 1/9 | S. Black |
| CV-1171 | QI measures tallied by hand | 9.4-25 | Partly | Three of four measures. Bottle fills checked by a second nurse are not on the dashboard | RN 2 tallies all four for December and January, then bottle fills only. Ask Corvane to add the fourth | S. Black |
| CV-1169 | Weight on the wrong axis | None | No | Corvane: "scheduled, no version assigned". Ask for a version | Graph stays off | S. Black |
| CV-1175 | De-identified data for the retention study | 9.4-26 | No | The export now exists, but the data use agreement is unsigned and Compliance has not approved | Export stays Off | D. Nunez |
| CV-1179 | Waiting-room queue board freezes weekly | None | No | Not in 9.4. Corvane is collecting logs | Restart the board | S. Black |
| CV-1183 | Returned film cannot be entered by half strip | None | No | Not in 9.4. Enhancement request under review | Comment on the return | S. Black |
| CV-1186 | RX-LBL-1 skips labels after a roll change | None | No | Local fault, not Corvane. Roller on order. This printer is also 203 dpi (9.4-10), so ask whether to replace it | Feed one blank | D. Moretti |
