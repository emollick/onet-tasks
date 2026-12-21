# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_9.4\_Nursing\_Release\_Review.xlsx

[Open the file](output/Corvane_9.4_Nursing_Release_Review.xlsx) · Excel workbook, 38 KB

**Sheet: Summary**

| Corvane 9.4 nursing release review |   |   |   |
|---|---|---|---|
| For the Clinical Systems Meeting, Thursday, December 17, 2026. |   |   |   |
| Production upgrade Sunday, January 10, 2027, 06:00 to 10:00. Last day for settings to reach Corvane: Wednesday, December 30. |   |   |   |
| What would stop us dosing on Monday, January 11 |   |   |   |
| What | Why, and the fix | Owner | Due |
| Window 4 computer | WIN-04 runs Windows 10 and 9.4 will not open on it. It is our only buprenorphine window, 56 patients. Upgrade or replace it. If it is not ready on 1/6, move TRN-01 to window 4. | D. Moretti | 2026-12-30 |
| Window 3 pump | Firmware 2.9.4; 9.4 needs 3.2. The spare is the same, so there is no back-up. Update both now, on 9.3, then calibrate (L. Payne, 12/23). | D. Moretti | 2026-12-22 |
| Patients locked after 3 missed days | As shipped, only a practitioner can unlock the patient. We open at 05:30; they start at 08:00 and are off Saturdays. Send RN, LPN and Nurse Manager for Release dosing hold. | S. Black | 2026-12-22 |
| Waste with no RN in the building | As shipped, only an RN can witness, and no RN is here before 07:00. A waste could not be saved. Send LPN and Nurse Manager for Witness waste. | S. Black | 2026-12-22 |
| Untrained nurses | NUR-20 bars a nurse from a window until trained and checked. LPN 1, 2 and 3 are the only nurses here 05:15 to 07:00 that day; all three must be done. | S. Black | 2027-01-06 |
| Disposition | Meaning | Items |   |
| Adopt | Goes live as delivered | 12 |   |
| Adopt, change setting | Goes live with a value or permission of ours in place of the default | 12 |   |
| Hold | Nursing use, but stays off or unused for now | 4 |   |
| Route | Another department's to decide; nursing not affected, or affected only as noted | 3 |   |
| Does not apply | We do not have the module, connection or service | 6 |   |
| Total |   | 37 |   |
| What matters most |   |   |   |
| Corvane Assist ships turned on and sends chart text to an outside AI company. We have not signed Addendum C. We send Off. |   |   |   |
| Twenty setting lines go to Corvane. Any change not received by December 30 goes live at the Corvane default. |   |   |   |
| Four items held: the 2027 label, vital-signs import, Corvane Assist and the cohort export. |   |   |   |
| Of the two items held in 9.3, the waste witness is settled and the vital-signs graph stays off. Of 14 open tickets, 9.4 settles 8; 6 stay open. |   |   |   |
| Paper waste log N-12 ends January 9. Six policy sections need new wording by January 6. |   |   |   |
| Seven patients above 120 mg have no QTc in the last 12 months. That is outside NUR-06 today, whatever happens with 9.4. |   |   |   |
| Training is 14.8 nurse-hours, December 23 to January 12. |   |   |   |
| Decisions needed at the meeting |   |   |   |
| S. Hudson: first-day limit 40 mg (9.4-03), our take-home table (9.4-09), QTc prompt on at 120 mg (9.4-13). |   |   |   |
| D. Nunez: Assist off until Addendum C is signed and she approves it in writing (9.4-18). Cohort export stays off (9.4-26). |   |   |   |
| D. Moretti: time-outs of 5, 10 and 15 minutes (9.4-33), and firm dates for WIN-04 and the two pumps. |   |   |   |
| N. Mendoza: the other 12 setting lines. With D. Nunez, the end of paper waste log N-12 (9.4-22). |   |   |   |
| R. Hayes takes 9.4-20, D. Nunez 9.4-27 and T. Fisher 9.4-35. |   |   |   |

**Sheet: Item Review**

| Item review |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Item | Name | What changes | Area | Disposition | Why, for us | Who it touches | Before upgrade | Owner | Due | Ticket |
| 9.4-01 | Photo and date-of-birth confirmation | Dose button stays gray until the nurse ticks photo and stated birth date. Yellow banner for an old photo. | Practice | Adopt, change setting | NUR-07 3.2 already asks for both checks, so the default Photo+DOB fits. It also has the photo retaken every 12 months. At the default of 36 the banner would show for 4 patients; at 12 it shows for the 63 who are overdue. The banner does not stop a dose. After a new photo it stays up until the nurse … | Dosing nurses | Send PHOTO\_MAX\_AGE\_MO 12. Leave ID\_CONFIRM at default. Retake the 63 photos. | S. Black | 2026-12-22 |   |
| 9.4-02 | Missed-dose hold | Dosing screen locks at a set number of missed days until someone with the permission opens it. | Practice | Adopt, change setting | NUR-09 stops dosing at 3 missed days. The default of 5 would let a patient dose after 3 or 4 with no order, and our old value of 3 is not carried over. NUR-09 2.2 has the dosing nurse, RN or LPN, release the patient once the order is in. The default lets only a Provider do it. Practitioners start … | Dosing nurses, practitioners | Send MISSED\_DOSE\_HOLD 3 and the four roles for Release dosing hold. Confirm who is on call before 08:00. | S. Black | 2026-12-22 |   |
| 9.4-03 | First-day methadone total warning | Adds up the first day's methadone. Above the limit the practitioner must enter a reason, which the nurse sees. | Practice | Adopt, change setting | Our limit is 40 mg (NUR-06 5.1), not the federal 50. At the default, a first day of 41 to 50 mg would go through with no reason asked. It does not check our 30 mg limit on the first single dose; the nurse still checks that. | Practitioners, dosing nurses | Send FIRST\_DAY\_MAX\_MG 40. | S. Black | 2026-12-22 |   |
| 9.4-04 | Dose shown in mg and mL | Pump volume shows beside the ordered dose. | Practice | Adopt | Windows 1 to 3 all run methadone 10 mg/mL, so the nurse can match the screen to the pump, and a slipped decimal shows. Nurses must read mg as the order; mL is only what the pump should deliver. No volume at window 4, which has no pump. | Dosing nurses, windows 1-3 | None. Covered in the 12/23 session. | S. Black |   |   |
| 9.4-05 | Observed ingestion field | One tick after each window dose: swallowed and spoke. Next patient cannot be called until done. | Practice | Adopt | Nurses type "OBS" in the dose comment or forget: the November audit found 61 of 400 doses (15%) without it. The default, On, makes it part of every dose. NUR-07 3.6 still tells nurses to type OBS, so that sentence must change. | Dosing nurses | Leave OBS\_REQUIRED at default On. Revise NUR-07 3.6. | N. Mendoza | 2027-01-06 | CV-1121 |
| 9.4-06 | Split-dose orders | One order holds the window dose and the later take-home part, with one daily total. | Practice | Adopt | Our 9 split patients each have two paired orders, and reports count the daily total as two patients. The pairs keep working on 1/11, so dosing is safe until each is replaced. Once replaced, the later part prints on a last page headed "Split", out of patient order (KI-1), until February. A nurse … | Dosing nurses, practitioners | Nothing to convert before 1/10. Dr. Hudson and the NP re-order the 9 patients 1/12 to 1/15; nurses are taught the "Split" page first. | S. Hudson | 2027-01-15 | CV-1126 |
| 9.4-07 | Pump driver 4.0 | New pump software. Pumps on firmware below 3.2 will not connect. | Practice | Adopt | STOPS DOSING AT WINDOW 3. That pump (MP10-18066) is on 2.9.4, and so is the spare in the medication room (MP10-18071), so we would have no back-up either. Windows 1 and 2 are on 3.4.1 and are fine. Both pumps can be updated now, on 9.3. NUR-07 3.9 requires calibration after any service. | Dosing nurses, window 3; 356 methadone patients | Update and calibrate the spare first, then the window 3 pump. | D. Moretti | 2026-12-22 |   |
| 9.4-08 | Dose history print length | RPT-210 prints the full range chosen, not just 90 days. | Practice | Adopt | Hospitals ask us for more than 90 days and nurses print several ranges and staple them. One print now does it. | Nurses who send records | None | S. Black |   | CV-1138 |
| 9.4-09 | Take-home limits by time in treatment | Checks each take-home order against days in treatment. Above the limit needs a reason and practitioner signature. | Practice | Adopt, change setting | NUR-11 2.3 limits are lower than federal at every step but the last: 2, 7, 14 and 28 bottles. On the federal table a day-10 patient could get 7 bottles with no question; we allow 2, for closed days only. Two checks stay with staff: that the 2 bottles are for closed days, and that an exception never … | Practitioners, dosing nurses | Send the Custom table, four tiers. | S. Black | 2026-12-22 |   |
| 9.4-10 | 2027 take-home label layout | Larger name, barcode for returns, Spanish warning line. One setting for the whole site. | Practice | Hold | The label printers at windows 1 and 3 are 203 dpi and the barcode may not scan; Corvane plans no fix (KI-3). It cannot be turned on for windows 2 and 4 alone. Classic is supported through version 10.0, so waiting costs us nothing. Look again when both printers are 300 dpi. | Dosing nurses | Leave LABEL\_LAYOUT at Classic. Price two 300 dpi printers; one would also replace RX-LBL-1, which skips labels. | D. Moretti |   | CV-1186 |
| 9.4-11 | Bottle callback worklist | Draws a monthly random sample of patients with bottles and tracks call, return and count. | Practice | Adopt, change setting | RN 1 draws names from a spreadsheet. NUR-11 5.1 asks for 10 percent; the default is 5 and the list ships Off. The draw is on the first of the month, so the first is February 1 and January callbacks stay on the spreadsheet. Our policy counts only patients with bottles beyond closed days (214, about … | RN 1, practitioners | Send On and 10. Ask Corvane which patients are in the draw. Revise NUR-11 5.1, effective 2/1. | S. Black | 2026-12-22 | CV-1144 |
| 9.4-12 | Telephone-order read-back | Nurse must tick read-back. Orders unsigned past the limit go to an overdue list. | Practice | Adopt, change setting | NUR-06 4.2 gives the practitioner 48 hours; the default is 72. We took 52 telephone orders in November, and the new hold will bring more before 08:00. Practitioners work Monday to Friday, so a Saturday order can be overdue before they are back Monday at 08:00. Expect that on the list. | All nurses, practitioners | Send VO\_SIGN\_HRS 48. | S. Black | 2026-12-22 |   |
| 9.4-13 | QTc prompt at higher methadone doses | Asks the practitioner for a QTc value above a set dose if none in 12 months. Nurse sees the latest one. | Practice | Adopt, change setting | NUR-06 5.3 requires a QTc within 12 months above 120 mg, a level the Medical Director sets. It ships Off, at 100 mg. At 100 it would cover 91 orders; at 120 it covers the 48 our policy means. Seven of those 48 have no current QTc today, which is outside policy now and should not wait for the … | Practitioners, dosing nurses | S. Black sends On and 120 by 12/22. Dr. Hudson gets a QTc for the 7 patients. | S. Hudson | 2027-01-08 |   |
| 9.4-14 | EPCS soft token | Phone token for controlled-substance prescriptions. | Administration | Does not apply | We do not license ePrescribing. Our practitioners order for dosing here only. | None | None |   |   |   |
| 9.4-15 | COWS flowsheet | NA-COWS adds the score, shows severity and plots scores beside doses. | Practice | Adopt, change setting | Nurses add the score by hand on our copy, NA-COWS-MR, and 3 of 40 charts audited had a wrong total. We made the copy for time since last use and the pupil guide; NA-COWS now has both. The upgrade keeps our copy unless we send the change. Old scores stay readable but are not plotted, so check both … | RNs (LPNs do not chart COWS) | Send COWS\_FORM NA-COWS. Revise NUR-14 2.2. | S. Black | 2026-12-22 | CV-1147 |
| 9.4-16 | Extended-release buprenorphine record | Charting for monthly and weekly injections. | Practice | Does not apply | We do not license Injectables. Window 4 gives only buprenorphine and buprenorphine/naloxone. | None | None |   |   |   |
| 9.4-17 | Vital-signs device import | Monitor readings pass straight into the assessment. | Practice | Hold | Both assessment rooms have the Caretone 340. Only the Caretone 600 series and Halden Spot 4 work. RNs would use this for admissions, so consider it when the monitors are replaced. | RNs, assessment rooms | Leave VS\_IMPORT at default Off. | S. Black |   |   |
| 9.4-18 | Corvane Assist draft notes | Outside AI company drafts nursing and counseling notes from chart text. | Practice | Hold | It ships ON and sends our patients' chart text to Lumenary AI. We have Addenda A and B only, not C, and IT-04 3 requires a signed agreement and Compliance's written approval first. If Off is not received by 12/30 it goes live. It is free only until 3/31/2027. TEST gets the same default on 12/14. | All nurses, counselors | Turn Off in TEST and TRAINING on 12/14. Send ASSIST\_ENABLED Off. | S. Black | 2026-12-22 |   |
| 9.4-19 | Fentanyl, norfentanyl and xylazine results | These file as real results with a cutoff and a flag. | Practice | Adopt | Patapsco sends all three as comment text, so staff open the PDF and nothing can be trended. Results before 1/10 stay as text, so trends start from the upgrade. LAB\_AUTOFILE is On, so a wrong match would file without anyone looking; test with Patapsco's file first. | Nurses, practitioners, counselors | Get one Patapsco test file with all three and check it in TEST. | D. Moretti | 2026-12-23 | CV-1152 |
| 9.4-20 | Random drug-screen scheduler | Skips days the counselor is away; sets a yearly minimum. | Practice | Route | Counselors schedule the screens; only their role has the permission. Nurses see the results and nothing changes for them. | Counselors | Hand to R. Hayes at the 12/17 meeting. | R. Hayes | 2026-12-17 |   |
| 9.4-21 | Variance limit at close of day | Day cannot close above a set mL difference until recount and reason. | Practice | Adopt, change setting | NUR-12 4.2 calls for a recount above 10 mL. The default of 20 would let 200 mg of methadone pass with no prompt at our 10 mg/mL. The system does not report to the DON; the closing nurse still does that. | Nurses who close | Send INV\_VAR\_LIMIT\_ML 10. | S. Black | 2026-12-22 |   |
| 9.4-22 | Waste witness sign-in | Witness signs in with a separate name and password. No save without a witness. | Practice | Adopt, change setting | This is the separate sign-in we held out for in 9.3. NUR-12 5.1 lets an RN or LPN witness; the default is RN only. No RN is here before 07:00 on weekdays, and on Saturday 1/16 RN 3 is the only one, so no one could witness a waste by RN 3. It cannot be turned off, so without the LPN role a waste (37 … | Dosing nurses | Send the three roles for Witness waste. Revise NUR-12 5.1. Pull log N-12 after the last dose 1/9. | S. Black | 2026-12-22 | CV-1160 |
| 9.4-23 | Biennial inventory report | RPT-262 lists all controlled stock with count time and two signature lines. | Administration | Adopt | Our last full inventory was at opening on April 30, 2025, so the next is due by April 30, 2027 (NUR-12 7.1). Use this report for it. | N. Mendoza, inventory nurses | None. Use it by April 30. | N. Mendoza |   |   |
| 9.4-24 | Retired reports | RPT-118, RPT-131 and RPT-142 are removed and their schedules deleted. | Administration | Adopt | Two of ours stop: RPT-118 to N. Mendoza, S. Hudson and L. Payne at 14:00, and RPT-142 to T. Fisher on Mondays at 07:00, which is the first morning on 9.4. New schedules can be built from 1/4. RPT-131 has no schedule here, but D. Nunez has used the census for QI and should know it becomes RPT-241. | N. Mendoza, S. Hudson, L. Payne, T. Fisher, D. Nunez | Build RPT-240 and RPT-246 schedules in production. | D. Moretti | 2027-01-06 |   |
| 9.4-25 | Nursing measures dashboard | Monthly trend for four nursing measures, with the patient list behind each. | Quality and research | Adopt | RN 2 tallies our measures by hand, about 5 hours a month. It covers three of the four in NUR-21 1.1. It does not cover take-home fills checked by a second nurse, so that tally goes on. It counts COWS only from NA-COWS and callbacks only from the worklist, so it works only if we send both. January … | RN 2, N. Mendoza, S. Black | None. Keep the January tally sheet. | S. Black |   | CV-1171 |
| 9.4-26 | De-identified cohort export | File of dosing and assessment data with identifiers removed. | Quality and research | Hold | Dr. Hudson wants this for the retention study with the university nursing school. IT-04 4 requires a signed data use agreement and Compliance approval even without names. The agreement is with counsel, unsigned. With 412 patients, small groups could still point to a person. | S. Hudson, D. Nunez | Leave COHORT\_EXPORT at default Off until the agreement is signed. | D. Nunez |   | CV-1175 |
| 9.4-27 | Part 2 consent template | New consent wording; adds date and method of revocation. | Administration | Route | Compliance owns the wording; intake gets it signed. Consents already signed stay valid, so nurses do not need to re-consent anyone. New admissions from 1/11 will use it. | Intake; RNs on admissions, for information only | Hand to D. Nunez at the 12/17 meeting. She checks the wording before 1/10. | D. Nunez | 2027-01-07 |   |
| 9.4-28 | Prescription monitoring gateway | One-click state query from the patient header. | Practice | Does not apply | Maryland is not on the list. Practitioners and nurses keep using the CRISP portal in a browser. | None | None |   |   |   |
| 9.4-29 | Guest dosing exchange: photo included | Electronic guest request carries photo and last seven doses. | Practice | Does not apply | We do not license the Guest Dosing Exchange. Nothing changes at the window. | None | None |   |   |   |
| 9.4-30 | Practice patients | Twelve made-up patients in TRAINING, reset nightly, with a skills checklist. | Education | Adopt | NUR-20 1.2 requires each window nurse to show the skill back before working on a new version. These patients cover the hold, waste, split dose, telephone order and COWS, and the signed checklist is our proof. LPN 6 starts 1/4 and can learn on 9.4 from the first day. | Dosing nurses, S. Black | Confirm 9.4 TRAINING opens on the stations we will use. | D. Moretti | 2026-12-22 |   |
| 9.4-31 | How-to videos in the application | Two-to-four-minute videos open from the Help button. | Education | Adopt | The four window PCs and the medication room PC reach only allow-listed sites, so the videos would not play where nurses need them. For use after close; NUR-20 1.3 bars training at a window during dosing. | Dosing nurses | Add media.corvanesystems.com to the allow list on WIN-01 to WIN-04 and NUR-03. | D. Moretti | 2026-12-22 |   |
| 9.4-32 | Downtime dosing list | Saves and prints the dosing list at a set time every day, closed days included. | Practice | Adopt, change setting | The closing nurse prints it by hand at 13:30; it was missed 4 times in November and is 16 hours old at opening. NUR-18 2.1 allows 12. The default of 16:00 would be 13.5 hours old at 05:30. At 20:00 it is 9.5 hours old on weekdays and 10 on Saturdays, includes orders written up to 17:00, and is on … | Opening and closing nurses | Send On, 20:00 and NUR-03. Keep NUR-03 and its printer on overnight. Revise NUR-18 2.2. | S. Black | 2026-12-22 | CV-1158 |
| 9.4-33 | Time-out by workstation group | Three time-outs replace the single site value. | Administration | Adopt, change setting | IT-02 sets 5 minutes at windows, 10 at nursing stations and 15 elsewhere. Today all are at 15. If we send nothing all become 10, too long for a window. Window nurses will be signed out sooner but come back to the same patient. | All staff | Send 5, 10 and 15. Remove the last sentence of IT-02 2. | S. Black | 2026-12-22 |   |
| 9.4-34 | Workstation requirements | 9.4 will not open on Windows 10 or on Windows 11 before 24H2. | Administration | Adopt | STOPS DOSING AT WINDOW 4. WIN-04 is on Windows 10, and window 4 is our only buprenorphine window (56 patients). Three others fail: NUR-02 (assessment room 2), CNS-03 (counselor office 3) and FRT-02 (intake). The other 17 pass. All 21 have enough memory. | Dosing nurses, window 4; RNs; intake; one counselor | Upgrade or replace WIN-04 first, then the other three. | D. Moretti | 2026-12-30 |   |
| 9.4-35 | 2027 Medicare OTP bundle table | Loads 2027 weekly bundle rates. | Administration | Route | Billing only; nurses chart nothing new for it. One point for Tammy: the rates start 1/1 but we are on 9.3 until 1/10, so ask Corvane how claims for January 1-9 are priced. | Billing | Hand to T. Fisher at the 12/17 meeting. | T. Fisher | 2026-12-17 |   |
| 9.4-36 | Mobile unit overnight sync | Off-line doses sync in the order given. | Practice | Does not apply | We have no mobile unit and do not license the module. | None | None |   |   |   |
| 9.4-37 | Telehealth waiting room | Patients see their place in line. | Practice | Does not apply | We do not license Telehealth. | None | None |   |   |   |

**Sheet: Settings to Corvane**

| Settings to Corvane |   |   |   |   |   |
|---|---|---|---|---|---|
| To implementation@corvanesystems.com. Moores Run Treatment Services, Inc., site MRTS-01, Group 2. Corvane OTP 9.4 (RN-94-02). |   |   |   |   |   |
| Approvals due 12/17/2026. Must reach Corvane by 12/30/2026. |   |   |   |   |   |
| Item | Setting | Corvane default | Our value | Reason | Approved by |
| 9.4-01 | PHOTO\_MAX\_AGE\_MO | 36 | 12 | NUR-07 3.2, photo retaken every 12 months | N. Mendoza |
| 9.4-02 | MISSED\_DOSE\_HOLD | 5 | 3 | NUR-09 2.1, three consecutive missed days | N. Mendoza |
| 9.4-02 | Permission: Release dosing hold | Provider | Provider, RN, LPN, Nurse Manager | NUR-09 2.2, the dosing nurse releases after the practitioner's order. Same nursing roles that hold Give dose. | N. Mendoza |
| 9.4-03 | FIRST\_DAY\_MAX\_MG | 50 | 40 | NUR-06 5.1 | S. Hudson |
| 9.4-09 | TH\_LIMIT\_TABLE | Federal | Custom<br>Tier 1: first day 1, last day 14, 2 bottles<br>Tier 2: first day 15, last day 30, 7 bottles<br>Tier 3: first day 31, last day 90, 14 bottles<br>Tier 4: first day 91, no last day, 28 bottles | NUR-11 2.3, lower than the federal limits | S. Hudson |
| 9.4-11 | CALLBACK\_WORKLIST | Off | On | NUR-11 5.1 | N. Mendoza |
| 9.4-11 | CALLBACK\_PCT | 5 | 10 | NUR-11 5.1, 10 percent each month | N. Mendoza |
| 9.4-12 | VO\_SIGN\_HRS | 72 | 48 | NUR-06 4.2 | N. Mendoza |
| 9.4-13 | QTC\_PROMPT | Off | On | NUR-06 5.3 | S. Hudson |
| 9.4-13 | QTC\_PROMPT\_MG | 100 | 120 | NUR-06 5.3, level set by the Medical Director | S. Hudson |
| 9.4-15 | COWS\_FORM | NA-COWS-MR (our present value, kept on upgrade) | NA-COWS | Standard form now totals the score and has the fields we added; NUR-14 as revised | N. Mendoza |
| 9.4-18 | ASSIST\_ENABLED | On | Off | Addendum C not signed; IT-04 3 | D. Nunez |
| 9.4-21 | INV\_VAR\_LIMIT\_ML | 20 | 10 | NUR-12 4.2 | N. Mendoza |
| 9.4-22 | Permission: Witness waste | RN | RN, LPN, Nurse Manager | NUR-12 5.1, second licensed nurse, RN or LPN. Same roles that hold Record waste. | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST | Off | On | NUR-18 2.1 | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST\_TIME | 16:00 | 20:00 | NUR-18 2.1, list no more than 12 hours old at opening (05:30 weekdays, 06:00 Saturday) | N. Mendoza |
| 9.4-32 | DOWNTIME\_LIST\_PC | blank | NUR-03 | NUR-18 2.1, medication room; local printer | N. Mendoza |
| 9.4-33 | TIMEOUT\_DOSING | 10 | 5 | IT-02 2 | D. Moretti |
| 9.4-33 | TIMEOUT\_NURSING | 10 | 10 | IT-02 2. Same as default; sent so all three are on record | D. Moretti |
| 9.4-33 | TIMEOUT\_OTHER | 10 | 15 | IT-02 2 | D. Moretti |

**Sheet: Before Upgrade**

| Before upgrade |   |   |   |   |   |
|---|---|---|---|---|---|
| Shaded rows: if not done, dosing stops or is held up on Monday, January 11. Policy changes take effect with the upgrade unless a date is given. |   |   |   |   |   |
| No. | Task | Item | Owner | Due | Done |
| 1 | Turn ASSIST\_ENABLED Off in TEST and TRAINING as soon as 9.4 opens there, before anyone charts. TEST gets the 9.4 default, On. | 9.4-18 | S. Black | 2026-12-14 |   |
| 2 | Enter the values on the Settings tab in TEST and TRAINING. Confirm form NA-COWS is active. | All settings | S. Black | 2026-12-15 |   |
| 3 | Ask Corvane: (a) does CALLBACK\_PCT draw from every patient with a bottle, or can it leave out closed-day bottles; (b) how tier 4 of the take-home table is keyed with no last day; (c) do missed days before 1/10 count toward the hold on 1/11; (d) does the downtime list print when nobody is signed in … | 9.4-02, 09, 11, 32 | S. Black | 2026-12-15 |   |
| 4 | Get each setting approved at the Clinical Systems Meeting by the person named on the Settings tab. | All settings | N. Mendoza | 2026-12-17 |   |
| 5 | Decide upgrade or replacement for WIN-04, NUR-02, CNS-03 and FRT-02, and order any hardware. | 9.4-34 | D. Moretti | 2026-12-18 |   |
| 6 | Update the spare pump (MP10-18071) to firmware 3.2 or later. About 40 minutes, after close. | 9.4-07 | D. Moretti | 2026-12-18 |   |
| 7 | Full calibration of the spare pump. It can then stand in at window 3. | 9.4-07 | L. Payne | 2026-12-21 |   |
| 8 | Finish the test cases, except the laboratory file (cases 37 and 38). Correct any value that fails. | All settings | S. Black | 2026-12-21 |   |
| 9 | Send the Settings tab to Corvane. December 30 is the last day Corvane accepts it. Includes the LPN role for Release dosing hold and Witness waste. | All settings | S. Black | 2026-12-22 |   |
| 10 | Update the window 3 pump (MP10-18066) to firmware 3.2 or later, after close. | 9.4-07 | D. Moretti | 2026-12-22 |   |
| 11 | Add media.corvanesystems.com to the allow list on WIN-01, WIN-02, WIN-03, WIN-04 and NUR-03. | 9.4-31 | D. Moretti | 2026-12-22 |   |
| 12 | Confirm 9.4 TRAINING opens on TRN-01 and WIN-01 to WIN-03 without disturbing 9.3 production on the same PCs. | 9.4-30 | D. Moretti | 2026-12-22 |   |
| 13 | Ask Patapsco for one test file with fentanyl, norfentanyl and xylazine, and load it in TEST. | 9.4-19 | D. Moretti | 2026-12-23 |   |
| 14 | Full calibration of the window 3 pump before its first dose. If it fails, use the spare. | 9.4-07 | L. Payne | 2026-12-23 |   |
| 15 | Check in TEST that all three Patapsco results file with a cutoff and a flag (cases 37 and 38). | 9.4-19 | S. Black | 2026-12-29 |   |
| 16 | Have Corvane confirm in writing that all 20 setting lines were received. Leaves one day to resend. | All settings | S. Black | 2026-12-29 |   |
| 17 | WIN-04 on Windows 11 24H2 or later, dosing on 9.3, with RX-LBL-4 printing. | 9.4-34 | D. Moretti | 2026-12-30 |   |
| 18 | Compare RPT-246 in TEST with RPT-142 and say whether the CSV columns still work for Billing. | 9.4-24 | T. Fisher | 2026-12-30 |   |
| 19 | Approve S. Black's hours for Sunday 1/10 from 10:00 and Monday 1/11 from 05:00. Only LPN 1, 2 and 3 are here from 05:15 to 07:00. | Go-live | N. Mendoza | 2026-12-30 |   |
| 20 | Set up LPN 6's Corvane account (role LPN). Confirm every dosing nurse has her or his own working password; a witness cannot sign in without one. | 9.4-22 | D. Moretti | 2027-01-04 |   |
| 21 | Train and check every dosing nurse except LPN 4, and file the signed checklists. No checklist, no window (NUR-20 1.2). LPN 4 is on leave and finishes 1/12. | Training tab | S. Black | 2027-01-06 |   |
| 22 | If WIN-04 is still not ready, decide to move TRN-01 (Windows 11 24H2) to window 4 and have it working by 1/8. | 9.4-34 | D. Moretti | 2027-01-06 |   |
| 23 | NUR-02, CNS-03 and FRT-02 on Windows 11 24H2 or later. | 9.4-34 | D. Moretti | 2027-01-06 |   |
| 24 | Build in production: RPT-240, Mon-Sat 14:00, PDF, to N. Mendoza, S. Hudson and L. Payne; RPT-246, Monday 07:00, CSV, to T. Fisher. Cannot be built before 1/4. | 9.4-24 | D. Moretti | 2027-01-06 |   |
| 25 | Set NUR-03 and its printer to stay on overnight, loaded with paper. Print a test page. | 9.4-32 | D. Moretti | 2027-01-06 |   |
| 26 | NUR-07 3.6. Take out: The nurse types "OBS" in the dose comment.<br>Put in: The nurse ticks the observed-ingestion field for every window dose before calling the next patient. | 9.4-05 | N. Mendoza | 2027-01-06 |   |
| 27 | NUR-12 5.1. Take out: Both nurses sign waste log N-12.<br>Put in: The second nurse signs in to Corvane as witness with her or his own password. When Corvane is down, both nurses sign paper log N-12. | 9.4-22 | N. Mendoza | 2027-01-06 |   |
| 28 | NUR-14 2.2. Take out: charted on form NA-COWS-MR; the nurse adds the score.<br>Put in: The COWS is charted on form NA-COWS. The time since last opioid use is recorded with every score. Corvane adds the score. | 9.4-15 | N. Mendoza | 2027-01-06 |   |
| 29 | NUR-18 2.2. Take out: The closing nurse prints the list after the last dose and places it in the downtime binder.<br>Put in: Corvane prints the list in the medication room at 20:00 every day. The opening nurse checks its date and time and places it in the downtime binder before the first dose. If … | 9.4-32 | N. Mendoza | 2027-01-06 |   |
| 30 | NUR-11 5.1, effective 2/1/2027; Dr. Hudson also signs. Take out: RN 1 draws the names from the callback spreadsheet.<br>Put in: Corvane draws the names on the first of the month and RN 1 works the callback worklist. If Corvane can only draw from everyone with a bottle, also take out "beyond closed … | 9.4-11 | N. Mendoza | 2027-01-06 |   |
| 31 | IT-02 2. Take out: Until Corvane can do this by group, all workstations stay at 15 minutes. | 9.4-33 | D. Moretti | 2027-01-06 |   |
| 32 | Check the new Part 2 consent wording and give D. Moretti any edits. | 9.4-27 | D. Nunez | 2027-01-07 |   |
| 33 | Order an ECG and enter the QTc for the 7 patients above 120 mg with none in 12 months. | 9.4-13 | S. Hudson | 2027-01-08 |   |
| 34 | Retake the 63 patient photos older than 12 months, about 3 each dosing day. Clears the banner before KI-2 can confuse anyone. | 9.4-01 | L. Payne | 2027-01-08 |   |
| 35 | Post who is on call 05:30 to 08:00 for the week of 1/11 and Saturday 1/16. The hold makes that call the only way to dose a locked patient. | 9.4-02 | S. Hudson | 2027-01-08 |   |
| 36 | After the last dose, print the dosing list for Monday by hand and put it in the downtime binder. Second line of defense if the 20:00 list fails on Sunday. | 9.4-32 | RN 3 | 2027-01-09 |   |
| 37 | After the last dose, take waste log N-12 off the windows for filing with Compliance. Leave blank sheets in the downtime binder. | 9.4-22 | RN 3 | 2027-01-09 |   |
| 38 | After 10:00, open 9.4 on all 21 workstations, connect the pumps at windows 1 to 3 and the spare, and print one label at each window. | 9.4-07, 34 | D. Moretti | 2027-01-10 |   |
| 39 | After 10:00, check production against the Settings tab line by line, including the LPN role on both permissions. Call Corvane about any miss. | All settings | S. Black | 2027-01-10 |   |
| After the upgrade (not due by January 10; listed so they are not lost) |   |   |   |   |   |
| A1 | At 05:15, confirm Sunday's 20:00 list is in the medication room. Calibrate all pumps as usual. | 9.4-07, 32 | L. Payne | 2027-01-11 |   |
| A2 | LPN 4 finishes training before taking a window. | Training tab | S. Black | 2027-01-12 |   |
| A3 | Re-order the 9 split patients as one order each and stop the pairs. Tell the window before each change; check the "Split" page of RPT-205 every morning until 9.4.1. | 9.4-06 | S. Hudson | 2027-01-15 |   |
| A4 | Run January callbacks from the spreadsheet. First Corvane draw is February 1. | 9.4-11 | RN 1 | 2027-01-29 |   |
| A5 | January measures: add January 1-9 and January callbacks by hand. Keep tallying second-nurse bottle checks. | 9.4-25 | RN 2 | 2027-02-05 |   |
| A6 | Biennial inventory with RPT-262, no later than April 30. | 9.4-23 | N. Mendoza | 2027-04-30 |   |

**Sheet: Test Cases**

| Test cases |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Item | Do this in TEST | Expected | Tester | Result |
| 1 | 9.4-01 | Open a patient with a photo 11 months old, then one 13 months old | No banner on the first; yellow banner on the second, and the dose can still be given | S. Black |   |
| 2 | 9.4-02 | Open a patient with 2 consecutive missed days | Opens normally; no hold | S. Black |   |
| 3 | 9.4-02 | Open a patient with 3 consecutive missed days | Dosing screen locks; order suspended | S. Black |   |
| 4 | 9.4-02 | Open a patient absent 3 days, one of them covered by a dispensed take-home bottle | No hold | S. Black |   |
| 5 | 9.4-02 | On a Monday, open a patient who missed Friday and Saturday and had no bottle for Sunday | Hold; Sunday counts as the third day | S. Black |   |
| 6 | 9.4-02 | Signed in as LPN, enter a telephone order for a locked patient, then release the hold | LPN can release; patient can be dosed | L. Payne |   |
| 7 | 9.4-02 | Repeat the release as RN and as Nurse Manager, then try it as Counselor | RN and Nurse Manager can; Counselor cannot | S. Black |   |
| 8 | 9.4-03 | Order 30 mg and 10 mg for a new patient on the first day | Total 40; no reason asked | S. Hudson |   |
| 9 | 9.4-03 | Order 30 mg and 15 mg for a new patient on the first day, then open the dosing screen | Total 45; practitioner must enter a reason; dosing nurse sees it before dosing | S. Hudson |   |
| 10 | 9.4-09 | Day 14 patient: order 2 bottles, then 3 | 2 accepted; 3 opens the exception screen | S. Hudson |   |
| 11 | 9.4-09 | Day 15 patient, then day 30 patient: order 7 bottles, then 8 | 7 accepted; 8 opens the exception screen, on both days | S. Hudson |   |
| 12 | 9.4-09 | Day 31 patient, then day 90 patient: order 14 bottles, then 15 | 14 accepted; 15 opens the exception screen, on both days | S. Hudson |   |
| 13 | 9.4-09 | Day 91 patient: order 28 bottles, then 29 | 28 accepted; 29 refused or sent to the exception screen. Record which | S. Hudson |   |
| 14 | 9.4-09 | Day 10 patient: order 8 bottles with a reason and signature (above the federal limit of 7) | Record what happens. If it is accepted, the federal limit stays a staff check | S. Hudson |   |
| 15 | 9.4-09 | Open a take-home order written before the upgrade that is above our limit | Record whether the window can fill it or the exception screen opens | L. Payne |   |
| 16 | 9.4-11 | Have Corvane run a monthly draw in TEST; count the names and who was eligible | 10% of those eligible. Record whether patients with closed-day bottles only are drawn | S. Black |   |
| 17 | 9.4-11 | Enter a callback with one bottle short | Flag goes to the ordering practitioner | S. Black |   |
| 18 | 9.4-12 | Enter a telephone order without ticking read-back | Cannot save | L. Payne |   |
| 19 | 9.4-12 | Leave a telephone order unsigned; look at the overdue list at 47 hours and at 49 hours | Not listed at 47; listed at 49 for the practitioner and the nurse manager | S. Black |   |
| 20 | 9.4-13 | Order 120 mg for a patient with no QTc in 12 months | No prompt | S. Hudson |   |
| 21 | 9.4-13 | Order 121 mg for the same patient | Asks for a QTc value or a reason | S. Hudson |   |
| 22 | 9.4-13 | Order 130 mg for a patient with a QTc 6 months old, then open the dosing screen | No prompt; dosing nurse sees the value and its date | S. Hudson |   |
| 23 | 9.4-15 | Open a COWS from a new admission; leave time since last use blank; then complete it | NA-COWS opens; cannot save while blank; total and severity band are right against a hand count | S. Black |   |
| 24 | 9.4-15 | Open a patient with scores on NA-COWS-MR | Old scores readable; not on the graph | S. Black |   |
| 25 | 9.4-18 | Open a nursing note as RN and a counseling note as Counselor | No Assist button or draft on either | S. Black |   |
| 26 | 9.4-21 | Close the day with a stock bottle 10 mL off | Closes; variance recorded, no prompt | L. Payne |   |
| 27 | 9.4-21 | Close the day with a stock bottle 11 mL off | Cannot close until recount and reason are entered | L. Payne |   |
| 28 | 9.4-22 | LPN records a waste; a second LPN signs in as witness | Saves with both names; first nurse stays signed in | L. Payne |   |
| 29 | 9.4-22 | Save a waste with no witness; then with the same nurse as witness; then with a Counselor | Refused all three times. If the same nurse is accepted, report it to Corvane | L. Payne |   |
| 30 | 9.4-22 | RN records a waste; Nurse Manager signs in as witness | Saves with both names | S. Black |   |
| 31 | 9.4-32 | Leave NUR-03 signed out; check the printer after 20:00 on a weekday | List prints dated 20:00 for the next day, with photo, ordered dose, last dose and take-home status | S. Black |   |
| 32 | 9.4-32 | Check the lists printed on a Saturday and a Sunday evening | Both print; both cover Monday | S. Black |   |
| 33 | 9.4-33 | Leave WIN-01 idle for 5 minutes with a patient open, then sign in | Signed out at 5; returns to the same patient | D. Moretti |   |
| 34 | 9.4-33 | Leave NUR-01 idle for 10 minutes | Signed out at 10, not before | D. Moretti |   |
| 35 | 9.4-33 | Leave CNS-01 idle for 15 minutes | Signed out at 15, not before | D. Moretti |   |
| 36 | 9.4-06 | No setting. Replace a pair with one split order; give the first part; print RPT-205 | One daily total; second label prints after the first part; later part is on the "Split" page | L. Payne |   |
| 37 | 9.4-19 | No setting. File the Patapsco test file with all three analytes | Each files as a result with a cutoff and a positive or negative flag | S. Black |   |
| 38 | 9.4-19 | No setting. Open a fentanyl result received before the upgrade | Still comment text; not trended | S. Black |   |

**Sheet: Training**

| Training |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Total 14.8 nurse-hours |   |   |   |   |   |   |
| Topic | Items | Who | Minutes each | People | How | When |
| What changes at the window: ID tick and photo banner (5), missed-dose hold and release (10), observed-ingestion tick (5), take-home limits (5), 10 mL variance stop (5), waste witness (5), downtime list (5). mL display and 5-minute time-out mentioned as they come up. | 9.4-01, 02, 04, 05, 09, 21, 22, 32, 33 | RN 1-3; LPN 1-5 and 7 | 40 | 9 | Shown on TRN-01 with the practice patients | Nursing meeting Wed 12/23 |
| Telephone-order read-back and 48-hour signing | 9.4-12 | Same nine, N. Mendoza, S. Black | 5 | 11 | Talk-through with one example | Nursing meeting Wed 12/23 |
| Split orders and the "Split" page of the pick list | 9.4-06 | RN 1-3; LPN 1, 2, 3, 5 and 7 | 15 | 8 | Shown on TRN-01 with a practice patient | Nursing meeting Wed 12/30 |
| Return demonstration and signed checklist: ID and ingestion ticks, hold and release, waste with witness, split dose | 9.4-01, 02, 05, 06, 12, 22 | RN 1-3; LPN 1, 2, 3, 5 and 7 | 20 | 8 | In pairs at windows 1-3 and TRN-01, in TRAINING, after close. S. Black resets TRAINING between rounds so each nurse gets a fresh patient | Nursing meeting Wed 12/30 |
| COWS on NA-COWS | 9.4-15 | RN 1-3 | 10 | 3 | Score one practice patient; return it | Nursing meeting Wed 12/30, last 10 minutes |
| LPN 6: window changes and telephone orders | As 12/23 | LPN 6 | 45 | 1 | One to one on TRN-01, not at a window | Orientation, Tue 1/5 |
| LPN 6: split orders, return demonstration, checklist | As 12/30 | LPN 6 | 35 | 1 | At a window in TRAINING after close, with L. Payne as preceptor | Nursing meeting Wed 1/6 |
| Callback worklist | 9.4-11 | RN 1; RN 2 as back-up | 10 | 2 | Shown in TRAINING | Nursing meeting Wed 1/6 |
| Nursing measures dashboard | 9.4-25 | N. Mendoza, S. Black, RN 2 | 10 | 3 | Shown in TEST | Nursing meeting Wed 1/6 |
| LPN 4: split orders, return demonstration, checklist | As 12/30 | LPN 4 | 35 | 1 | One to one with S. Black on NUR-04 | Tue 1/12, 08:00, before taking a window |
| How it fits the roster |   |   |   |   |   |   |
| Every session is within 45 minutes. 12/23 and 12/30 are full for RNs. Minutes are Corvane's suggested times plus 20 minutes for the return demonstration NUR-20 1.2 requires. |   |   |   |   |   |   |
| 12/16 is not used: 9.4 reaches TRAINING only on 12/14, settings are not approved until 12/17, and that agenda is taken. |   |   |   |   |   |   |
| RN 3 and LPN 7 are paid to come in on 12/23 and 12/30. They work the first Saturday, 1/16, with LPN 4. |   |   |   |   |   |   |
| LPN 4 attends 12/23, is on leave 12/28 to 1/11, and takes no window on 1/12 until checked. Eight other nurses are on that morning. |   |   |   |   |   |   |
| LPN 6 starts 1/4, so has only the week of 1/4. 1/6 is also the make-up date for anyone who missed a session. |   |   |   |   |   |   |
| S. Black checks L. Payne and the RNs; L. Payne helps with the LPNs. Not in the total, as in 9.3: trainer time, about 3.5 hours for S. Black and 35 minutes for L. Payne. |   |   |   |   |   |   |
| Also not in the total, because they are not nurses: Dr. Hudson and the NP, 20 minutes each on Thu 1/7 at 08:00 (9.4-03, 06, 13). R. Hayes and D. Nunez arrange any training for 9.4-20 and 9.4-27. |   |   |   |   |   |   |

**Sheet: Held and Open Tickets**

| Items held in 9.3 and open tickets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Open tickets as of the 12/4/2026 log: 14. Settled by 9.4: 8. Stay open: 6. |   |   |   |   |   |   |   |
| Ref | Opened | Problem | 9.4 item | Result | What 9.4 does | What is left to do | Owner |
| 9.3-07 |   | Electronic waste witness, held: second nurse typed a name under the first nurse's sign-in | 9.4-22 | Settled | Witness signs in with a separate password | Send the LPN role; end log N-12 on 1/9. Same matter as CV-1160 | S. Black |
| 9.3-12 |   | Vital-signs graph, held: pounds plotted on a kilogram axis | None | Stays open | Nothing. Not in the 9.4 notes | Keep TREND\_GRAPH\_VS Off; the value carries over. Same matter as CV-1169 | S. Black |
| CV-1121 | 2026-02-10 | No place to chart that the patient swallowed and spoke | 9.4-05 | Settled | Required tick on every window dose | Revise NUR-07 3.6. Close after a January audit finds no blanks | S. Black |
| CV-1126 | 2026-02-24 | Split doses need two orders; total shows as two patients' worth | 9.4-06 | Settled | One order, one daily total | Close when all 9 patients are re-ordered (1/15). Watch the "Split" page until 9.4.1 | S. Hudson |
| CV-1138 | 2026-03-30 | Dose history prints only 90 days | 9.4-08 | Settled | Full range prints | Close after one print over 90 days on 1/11 | S. Black |
| CV-1144 | 2026-04-14 | No list for bottle callbacks | 9.4-11 | Settled | Corvane draws and tracks the callbacks | Spreadsheet through January. Close after the 2/1 draw | RN 1 |
| CV-1147 | 2026-04-22 | COWS on our copy is added by hand; wrong totals | 9.4-15 | Settled | NA-COWS adds the score | Only if COWS\_FORM is sent as NA-COWS. Second-nurse check of induction scores can then stop | S. Black |
| CV-1152 | 2026-05-13 | Fentanyl and xylazine results come in as comments | 9.4-19 | Settled | File as results with a cutoff and flag | Patapsco test file must pass. Results before 1/10 stay as text | D. Moretti |
| CV-1158 | 2026-06-09 | Downtime list printed by hand, missed, and 16 hours old at opening | 9.4-32 | Settled | Prints itself every day | Only if sent On, 20:00, NUR-03. Close after one week of lists found in place | L. Payne |
| CV-1160 | 2026-06-16 | Two nurses cannot both sign a waste on screen | 9.4-22 | Settled | Separate witness sign-in | Close after the first wastes witnessed by an LPN on 1/11 | L. Payne |
| CV-1169 | 2026-07-21 | Vital-signs graph plots weight in pounds on a kilogram axis | None | Stays open | Nothing. Corvane: "scheduled, no version assigned" | Graph stays off. Ask Corvane for a version number | S. Black |
| CV-1171 | 2026-08-04 | QI measures tallied by hand, about 5 hours a month | 9.4-25 | Stays open, partly helped | Three of our four measures come from the dashboard | Take-home fills checked by a second nurse is not on it. Ask Corvane to add it; RN 2 keeps that tally | S. Black |
| CV-1175 | 2026-08-25 | De-identified data for the retention study | 9.4-26 | Stays open | The export exists | What is missing is ours: a signed data use agreement and Compliance approval | D. Nunez |
| CV-1179 | 2026-09-15 | Waiting-room queue board freezes about once a week | None | Stays open | Nothing. Corvane is collecting logs | Keep restarting the board. Note whether it still freezes on 9.4 | L. Payne |
| CV-1183 | 2026-10-13 | Returned film cannot be entered by half strip | None | Stays open | Nothing. Enhancement under review | Keep the comment on the return | S. Black |
| CV-1186 | 2026-11-17 | RX-LBL-1 skips every second label after a roll change | None | Stays open | Nothing. It is our printer | Roller on order. A 300 dpi printer would fix this and half of what holds 9.4-10 | D. Moretti |
