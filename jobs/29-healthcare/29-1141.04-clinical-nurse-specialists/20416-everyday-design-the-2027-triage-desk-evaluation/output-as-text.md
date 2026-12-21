# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Triage\_Call\_Review\_Tool\_2027.xlsx

[Open the file](output/Triage_Call_Review_Tool_2027.xlsx) · Excel workbook, 438 KB

**Sheet: Start here**

| Triage Desk call review tool, 2027 |   |   |
|---|---|---|
| Confidential quality assurance record. |   |   |
| Scoring a call |   |   |
| 1 | Open your form | There is one form tab for each reviewer, so all three can work at once. Fill in the yellow cells. The guide for each item is next to the score. |
| 2 | Check it is ready | The line at the bottom says what is missing, or "Yes. Copy the line below." |
| 3 | Log it | Click the Name Box (left of the formula bar), pick your Line\_ name and copy. In the Log, click column B of the next empty row and use Paste Special &gt; Values. |
| 4 | Clear the form | In the Name Box pick your Clear\_ name and press Delete. |
| 5 | Look at the Check column | The Log checks each row and says what is wrong. OK means done. |
| Rules that do not bend |   |   |
|   | Harm or near harm | Tell Doris Haddad the same day and enter it in the event reporting system. |
|   | Your own calls | Nobody scores their own call. Danielle's form does not list RN-03, and the Log flags it. |
|   | Scored by two | Score separately. Choose Yes for "Will two people score it?" on both forms. The Log covers the scores in grey until both are in, so please do not uncover them. |
|   | Privacy | Call IDs and nurse codes only. No patient names or medical record numbers, including in comments. |
| Who scores what |   |   |
|   | How calls reach you | Anita draws the calls by random number and sends each reviewer a list. Draw A is calls from the 1st to the 15th. Draw B is the rest of the month. ED follow-backs come with draw B. |
|   | Nurse | First scorer, in the order the calls were drawn |
|   | RN-01, 02, 04, 05 | Draw A: 1st Danielle, 2nd Christian, 3rd Noah.   Draw B: 1st Danielle, 2nd Christian. |
|   | RN-03 | Draw A: 1st Christian, 2nd and 3rd Noah.   Draw B: both Christian. |
|   | RN-06 | Draw A: 1st Danielle, 2nd and 3rd Noah.   Draw B: both Danielle. |
|   | ED follow-backs (up to 8) | Noah. If there are more than 8, they come first: Christian takes the extra, and one fewer random call is drawn for each, starting with his draw B calls for RN-01 and RN-02. |
|   | Second scores (4) | Draw A: Noah scores one of Danielle's calls and one of Christian's. Draw B: Danielle scores one of Christian's (never RN-03) and Christian scores one of Danielle's. Anita picks them by random number. |
|   | A full month | Noah 18 scores (6 hours), Christian 12 (4 hours), Danielle 12 (4 hours). 42 scores at 20 minutes is 14 hours. If the practice set averages over 20 minutes, start at 4 random calls a nurse, not 5. |
| January |   |   |
|   | Practice set first | Type the seven practice call IDs on Setup. All three score all seven by January 15 with Sample = Practice. Live scoring starts only when the Agreement tab says Passed. |
| The other tabs |   |   |
|   | Summary | Adds everything up by month, quarter and year. Nothing to type. |
|   | Agreement | Practice set results and how closely the reviewers match through the year. |
|   | Nurse page | One nurse at a time, for coaching. Print it for the nurse. RN-03's page goes to Doris, who gives that feedback. |
|   | Setup | Once a month, type in the call counts Anita sends. Goals are here too. |
|   | Calc | Behind-the-scenes figures. Leave it alone. |
| Formula cells are protected without a password (Review &gt; Unprotect Sheet). The Log holds 650 rows; the year needs about 530. |   |   |

**Sheet: Form Noah**

| Triage call scoring form |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Confidential quality assurance record. No patient names or medical record numbers. |   |   |   |   |   |   |
| Reviewer |   | Noah Kennedy | Call ID |   | Score what both the recording and the note show. If it happened on the call but is not in the note, it is Not met.<br>For an ED follow-back, finish scoring before you open the ED record.<br>\* Critical item. |   |
| Sample |   |   | Call date |   |   |   |
| First or second score |   |   | Site |   |   |   |
| Will two people score it? |   |   | Nurse |   |   |   |
| Review date |   |   | Minutes spent |   |   |   |
|   | Item | Score | Met when | Not met when | NA only when | NUR-214 |
| 1 | Caller and patient identified |   | Note shows who called, their relationship to the patient, and two patient identifiers. | Any one of the three is missing. | Not allowed | §7 no. 1 |
| 2 | Main symptom described and graded |   | Onset, pattern, severity and CTCAE v5.0 grade are all there. A grade typed in free text counts. | Any one is missing, or the grade does not fit the description (example: 5 stools a day over baseline graded 1). | Not allowed | §7 no. 2 |
| 3 | Right protocol used |   | The protocol named is the one for the main symptom. With more than one symptom, it fits the most serious. P00 only when nothing else fits. | No protocol named, or a different one would have fit better. | Not allowed | §5, §7 no. 6 |
| 4 | Red-flag questions asked \* |   | Every flag in the Red column for that protocol was asked, and the answers are in the note, negatives included. | Any red flag not asked, or asked but not in the note. "Denies other symptoms" is not enough. | Not allowed | §5, §7 no. 3 |
| 5 | Treatment and history covered |   | Current regimen, date of last treatment, relevant history, medicines, allergies, and what the patient already tried. Checkpoint inhibitor in the past 12 months is picked up if there was one. | Any one is missing. For a patient not on treatment, "not on treatment" covers regimen and date. | Not allowed | §7 no. 4, 5 |
| 6 | RN acuity right \* |   | Matches Appendix A for the facts of the call. Higher on RN judgment is fine. Lower is fine only with a provider's agreement in the note. Immunotherapy rule applied: Yellow at least. | Lower than Appendix A or the immunotherapy rule calls for, with no provider agreement in the note. | Not allowed | §5, App. A |
| 7 | Disposition right \* |   | On the §5 list for the acuity the patient should have had.<br>Red: ED/911, or same-day visit if a provider agreed.<br>Yellow: same-day or next-day visit, provider orders, or ED/911 if clinic cannot see the patient in time.<br>Green: home care advice, or a visit or provider orders if preferred. | Anything else. Common ones: Yellow given home care advice alone; Red given orders or a next-day visit; Green sent to the ED. Then choose Too low or Too high below. | Not allowed | §5 |
| 8 | Provider contacted \* |   | Red, Yellow or immunotherapy rule: note shows who was contacted, the time, and orders read back. A slow call back from the provider is not the nurse's miss. Write it in the comment. | No contact, or the name, time or read-back is missing. | Green, no provider orders, and immunotherapy rule does not apply. | §5, §7 no. 10 |
| 9 | Advice given, with teach-back |   | Advice fits the protocol and the caller said it back in their own words. | Advice is missing or does not fit, or the only check was "Do you understand?" | Not allowed | §7 no. 8 |
| 10 | When to call back, when to go to the ED |   | Both are given, with specific signs or numbers (example: "a temperature of 100.4 or higher"). | Only one is given, or it is vague ("call if you feel worse"). | Patient was sent to ED/911 on this call. | §7 no. 9 |
| 11 | Follow-up plan right |   | Staying home with grade 2 or higher: follow-up call planned by 5:00 pm next business day. Everyone else: the next step and who owns it are stated. Whether the call was made is counted from the call log, not here. | No plan, or the follow-up call is missing or planned too late. | Patient was sent to ED/911 on this call. | §6, §7 no. 11 |
| 12 | Listened and spoke plainly |   | The nurse let the caller finish describing the problem, used everyday words or explained the medical ones, answered the caller's questions, and used an interpreter if one was needed. | Any one did not happen. Write what you heard, not how you felt about it. | Not allowed | Recording only |
| If 6 or 7 is Not met: too low or too high? |   |   | Too low = the patient needed a higher level of care than they got. This is the one Dr. Matthews asked about. |   |   |   |
| On the ED follow-back list: was the ED visit related to the call? |   |   | Yes if the ED reason is the same problem, or one the call should have picked up. Leave blank if the call is not on the ED list. A random call can be on it too. |   |   |   |
| Harm or near harm? |   |   | Yes = stop, tell Doris Haddad today and enter it in the event reporting system. It does not wait for a report. |   |   |   |
| Date Doris was told |   |   | Same day as the review. |   |   |   |
| Coaching comment |   |   |   |   |   |   |
| Score |   |   | Share of the items that apply that were Met. |   |   |   |
| Ready to log? |   | Not yet: fill in the top section |   |   |   |   |
| Line for the Log: in the Name Box pick Line\_Noah, copy, go to the next empty row in the Log (column B), Paste Special &gt; Values. Then pick Clear\_Noah and press Delete. |   |   |   |   |   |   |
|   | Noah Kennedy |   |   |   |   |   |

**Sheet: Form Christian**

| Triage call scoring form |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Confidential quality assurance record. No patient names or medical record numbers. |   |   |   |   |   |   |
| Reviewer |   | Christian Garcia | Call ID |   | Score what both the recording and the note show. If it happened on the call but is not in the note, it is Not met.<br>For an ED follow-back, finish scoring before you open the ED record.<br>\* Critical item. |   |
| Sample |   |   | Call date |   |   |   |
| First or second score |   |   | Site |   |   |   |
| Will two people score it? |   |   | Nurse |   |   |   |
| Review date |   |   | Minutes spent |   |   |   |
|   | Item | Score | Met when | Not met when | NA only when | NUR-214 |
| 1 | Caller and patient identified |   | Note shows who called, their relationship to the patient, and two patient identifiers. | Any one of the three is missing. | Not allowed | §7 no. 1 |
| 2 | Main symptom described and graded |   | Onset, pattern, severity and CTCAE v5.0 grade are all there. A grade typed in free text counts. | Any one is missing, or the grade does not fit the description (example: 5 stools a day over baseline graded 1). | Not allowed | §7 no. 2 |
| 3 | Right protocol used |   | The protocol named is the one for the main symptom. With more than one symptom, it fits the most serious. P00 only when nothing else fits. | No protocol named, or a different one would have fit better. | Not allowed | §5, §7 no. 6 |
| 4 | Red-flag questions asked \* |   | Every flag in the Red column for that protocol was asked, and the answers are in the note, negatives included. | Any red flag not asked, or asked but not in the note. "Denies other symptoms" is not enough. | Not allowed | §5, §7 no. 3 |
| 5 | Treatment and history covered |   | Current regimen, date of last treatment, relevant history, medicines, allergies, and what the patient already tried. Checkpoint inhibitor in the past 12 months is picked up if there was one. | Any one is missing. For a patient not on treatment, "not on treatment" covers regimen and date. | Not allowed | §7 no. 4, 5 |
| 6 | RN acuity right \* |   | Matches Appendix A for the facts of the call. Higher on RN judgment is fine. Lower is fine only with a provider's agreement in the note. Immunotherapy rule applied: Yellow at least. | Lower than Appendix A or the immunotherapy rule calls for, with no provider agreement in the note. | Not allowed | §5, App. A |
| 7 | Disposition right \* |   | On the §5 list for the acuity the patient should have had.<br>Red: ED/911, or same-day visit if a provider agreed.<br>Yellow: same-day or next-day visit, provider orders, or ED/911 if clinic cannot see the patient in time.<br>Green: home care advice, or a visit or provider orders if preferred. | Anything else. Common ones: Yellow given home care advice alone; Red given orders or a next-day visit; Green sent to the ED. Then choose Too low or Too high below. | Not allowed | §5 |
| 8 | Provider contacted \* |   | Red, Yellow or immunotherapy rule: note shows who was contacted, the time, and orders read back. A slow call back from the provider is not the nurse's miss. Write it in the comment. | No contact, or the name, time or read-back is missing. | Green, no provider orders, and immunotherapy rule does not apply. | §5, §7 no. 10 |
| 9 | Advice given, with teach-back |   | Advice fits the protocol and the caller said it back in their own words. | Advice is missing or does not fit, or the only check was "Do you understand?" | Not allowed | §7 no. 8 |
| 10 | When to call back, when to go to the ED |   | Both are given, with specific signs or numbers (example: "a temperature of 100.4 or higher"). | Only one is given, or it is vague ("call if you feel worse"). | Patient was sent to ED/911 on this call. | §7 no. 9 |
| 11 | Follow-up plan right |   | Staying home with grade 2 or higher: follow-up call planned by 5:00 pm next business day. Everyone else: the next step and who owns it are stated. Whether the call was made is counted from the call log, not here. | No plan, or the follow-up call is missing or planned too late. | Patient was sent to ED/911 on this call. | §6, §7 no. 11 |
| 12 | Listened and spoke plainly |   | The nurse let the caller finish describing the problem, used everyday words or explained the medical ones, answered the caller's questions, and used an interpreter if one was needed. | Any one did not happen. Write what you heard, not how you felt about it. | Not allowed | Recording only |
| If 6 or 7 is Not met: too low or too high? |   |   | Too low = the patient needed a higher level of care than they got. This is the one Dr. Matthews asked about. |   |   |   |
| On the ED follow-back list: was the ED visit related to the call? |   |   | Yes if the ED reason is the same problem, or one the call should have picked up. Leave blank if the call is not on the ED list. A random call can be on it too. |   |   |   |
| Harm or near harm? |   |   | Yes = stop, tell Doris Haddad today and enter it in the event reporting system. It does not wait for a report. |   |   |   |
| Date Doris was told |   |   | Same day as the review. |   |   |   |
| Coaching comment |   |   |   |   |   |   |
| Score |   |   | Share of the items that apply that were Met. |   |   |   |
| Ready to log? |   | Not yet: fill in the top section |   |   |   |   |
| Line for the Log: in the Name Box pick Line\_Christian, copy, go to the next empty row in the Log (column B), Paste Special &gt; Values. Then pick Clear\_Christian and press Delete. |   |   |   |   |   |   |
|   | Christian Garcia |   |   |   |   |   |

**Sheet: Form Danielle**

| Triage call scoring form |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Confidential quality assurance record. No patient names or medical record numbers. |   |   |   |   |   |   |
| Reviewer |   | Danielle Yoshida | Call ID |   | Score what both the recording and the note show. If it happened on the call but is not in the note, it is Not met.<br>For an ED follow-back, finish scoring before you open the ED record.<br>\* Critical item. |   |
| Sample |   |   | Call date |   |   |   |
| First or second score |   |   | Site |   |   |   |
| Will two people score it? |   |   | Nurse |   |   |   |
| Review date |   |   | Minutes spent |   |   |   |
|   | Item | Score | Met when | Not met when | NA only when | NUR-214 |
| 1 | Caller and patient identified |   | Note shows who called, their relationship to the patient, and two patient identifiers. | Any one of the three is missing. | Not allowed | §7 no. 1 |
| 2 | Main symptom described and graded |   | Onset, pattern, severity and CTCAE v5.0 grade are all there. A grade typed in free text counts. | Any one is missing, or the grade does not fit the description (example: 5 stools a day over baseline graded 1). | Not allowed | §7 no. 2 |
| 3 | Right protocol used |   | The protocol named is the one for the main symptom. With more than one symptom, it fits the most serious. P00 only when nothing else fits. | No protocol named, or a different one would have fit better. | Not allowed | §5, §7 no. 6 |
| 4 | Red-flag questions asked \* |   | Every flag in the Red column for that protocol was asked, and the answers are in the note, negatives included. | Any red flag not asked, or asked but not in the note. "Denies other symptoms" is not enough. | Not allowed | §5, §7 no. 3 |
| 5 | Treatment and history covered |   | Current regimen, date of last treatment, relevant history, medicines, allergies, and what the patient already tried. Checkpoint inhibitor in the past 12 months is picked up if there was one. | Any one is missing. For a patient not on treatment, "not on treatment" covers regimen and date. | Not allowed | §7 no. 4, 5 |
| 6 | RN acuity right \* |   | Matches Appendix A for the facts of the call. Higher on RN judgment is fine. Lower is fine only with a provider's agreement in the note. Immunotherapy rule applied: Yellow at least. | Lower than Appendix A or the immunotherapy rule calls for, with no provider agreement in the note. | Not allowed | §5, App. A |
| 7 | Disposition right \* |   | On the §5 list for the acuity the patient should have had.<br>Red: ED/911, or same-day visit if a provider agreed.<br>Yellow: same-day or next-day visit, provider orders, or ED/911 if clinic cannot see the patient in time.<br>Green: home care advice, or a visit or provider orders if preferred. | Anything else. Common ones: Yellow given home care advice alone; Red given orders or a next-day visit; Green sent to the ED. Then choose Too low or Too high below. | Not allowed | §5 |
| 8 | Provider contacted \* |   | Red, Yellow or immunotherapy rule: note shows who was contacted, the time, and orders read back. A slow call back from the provider is not the nurse's miss. Write it in the comment. | No contact, or the name, time or read-back is missing. | Green, no provider orders, and immunotherapy rule does not apply. | §5, §7 no. 10 |
| 9 | Advice given, with teach-back |   | Advice fits the protocol and the caller said it back in their own words. | Advice is missing or does not fit, or the only check was "Do you understand?" | Not allowed | §7 no. 8 |
| 10 | When to call back, when to go to the ED |   | Both are given, with specific signs or numbers (example: "a temperature of 100.4 or higher"). | Only one is given, or it is vague ("call if you feel worse"). | Patient was sent to ED/911 on this call. | §7 no. 9 |
| 11 | Follow-up plan right |   | Staying home with grade 2 or higher: follow-up call planned by 5:00 pm next business day. Everyone else: the next step and who owns it are stated. Whether the call was made is counted from the call log, not here. | No plan, or the follow-up call is missing or planned too late. | Patient was sent to ED/911 on this call. | §6, §7 no. 11 |
| 12 | Listened and spoke plainly |   | The nurse let the caller finish describing the problem, used everyday words or explained the medical ones, answered the caller's questions, and used an interpreter if one was needed. | Any one did not happen. Write what you heard, not how you felt about it. | Not allowed | Recording only |
| If 6 or 7 is Not met: too low or too high? |   |   | Too low = the patient needed a higher level of care than they got. This is the one Dr. Matthews asked about. |   |   |   |
| On the ED follow-back list: was the ED visit related to the call? |   |   | Yes if the ED reason is the same problem, or one the call should have picked up. Leave blank if the call is not on the ED list. A random call can be on it too. |   |   |   |
| Harm or near harm? |   |   | Yes = stop, tell Doris Haddad today and enter it in the event reporting system. It does not wait for a report. |   |   |   |
| Date Doris was told |   |   | Same day as the review. |   |   |   |
| Coaching comment |   |   |   |   |   |   |
| Score |   |   | Share of the items that apply that were Met. |   |   |   |
| Ready to log? |   | Not yet: fill in the top section |   |   |   |   |
| Line for the Log: in the Name Box pick Line\_Danielle, copy, go to the next empty row in the Log (column B), Paste Special &gt; Values. Then pick Clear\_Danielle and press Delete. |   |   |   |   |   |   |
|   | Danielle Yoshida |   |   |   |   |   |

**Sheet: Log**

| Review log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential quality assurance record. One row per score. Fill a form, copy its line, then Paste Special &gt; Values into the next empty row, column B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \* critical item. Grey cells on a row: the call is being scored by more than one reviewer and the others are not in yet. Please leave them covered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Reviewer | Sample | First or second score | Call ID | Call date | Site | Nurse | Review date | Minutes | Scored by two? | 1. Caller and patient identified | 2. Main symptom described and graded | 3. Right protocol used | 4. Red-flag questions asked \* | 5. Treatment and history covered |
| 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 46 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 47 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 48 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 49 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 51 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 53 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (594 more rows and more columns in the original file)

**Sheet: Summary**

| Call review summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential quality assurance record. Practice totals only. No nurse results on this page, so it can go in the committee packet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By month of the call | Jan | Feb | Mar | Q1 | Apr | May | Jun | Q2 | Jul | Aug | Sep | Q3 | Oct | Nov | Dec |
| How many |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Random calls reviewed (plan: 30 a month) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ED follow-back calls reviewed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ED follow-back calls still to review | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Calls scored by two (QS-04: at least 10%) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| as a share of calls reviewed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reviewer agreement (QS-04: 85%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reviewer hours used, by month of review (14 a month) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Results from the random calls, weighted by each nurse's call volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure 2. Call review score (goal 90%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure 3. Right acuity and disposition (goal 95%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count: too low (needed more care than given) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count: too high |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calls with any critical item missed (count) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nurses scoring 85% or better, of those with 10 or more reviews |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share Met, item by item (\* critical) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Caller and patient identified |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Main symptom described and graded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Right protocol used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Red-flag questions asked \* |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Treatment and history covered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. RN acuity right \* |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Disposition right \* |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8. Provider contacted \* |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9. Advice given, with teach-back |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10. When to call back, when to go to the ED |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11. Follow-up plan right |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12. Listened and spoke plainly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Right acuity and disposition by site, random calls (count shown when under 10 reviews) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Albany |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clifton Park |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| East Greenbush |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hudson |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Safety and ED follow-back (counts, kept apart from the random calls) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ED follow-backs where the visit was related to the call |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ED follow-backs where the acuity or disposition was too low |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calls with harm or near harm, any sample |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shading: green = at goal, orange = below goal or a case to look at. One month is 30 calls, so a swing of 10 points or so is expected. Judge on the quarter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weighting: five calls a nurse are reviewed each month, whatever the nurse's volume. The practice result then counts each nurse in proportion to the calls taken. Site and safety lines are plain counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours for December calls scored in January 2028 fall outside this year and are not in the hours line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(2 charts on this sheet)

**Sheet: Agreement**

| Reviewer agreement |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Confidential quality assurance record. QS-04: 85% on the practice set before the first live call, and 85% all year. |   |   |   |   |   |   |   |
| 1. Practice set |   |   |   | 2. Through the year |   |   |   |
| Items scored the same, out of 12. Each reviewer logs the same calls with Sample = Practice. Scores stay covered until all three are in. |   |   |   |   |   |   |   |
| Call ID (from Setup) | Noah and Christian | Noah and Danielle | Christian and Danielle | Month of the call | Calls scored by two | Agreement | Status |
| Round 1 |   |   |   | Jan | 0 |   |   |
|   |   |   |   | Feb | 0 |   |   |
|   |   |   |   | Mar | 0 |   |   |
|   |   |   |   | Apr | 0 |   |   |
|   |   |   |   | May | 0 |   |   |
|   |   |   |   | Jun | 0 |   |   |
|   |   |   |   | Jul | 0 |   |   |
|   |   |   |   | Aug | 0 |   |   |
| Agreement |   |   |   | Sep | 0 |   |   |
|   |   |   |   | Oct | 0 |   |   |
| Round 2, only if needed |   |   |   | Nov | 0 |   |   |
|   |   |   |   | Dec | 0 |   |   |
|   |   |   |   | Pair, year to date | Calls | Agreement |   |
|   |   |   |   | Christian Garcia and Noah Kennedy | 0 |   |   |
|   |   |   |   | Danielle Yoshida and Noah Kennedy | 0 |   |   |
| Agreement |   |   |   | Christian Garcia and Danielle Yoshida | 0 |   |   |
|   |   |   |   | Item, year to date | Same score | Agreement |   |
|   |   |   |   | 1. Caller and patient identified | 0 |   |   |
| Average minutes per practice score |   |   |   | 2. Main symptom described and graded | 0 |   |   |
| Over 20? Start live scoring at 4 random calls a nurse, not 5. |   |   |   | 3. Right protocol used | 0 |   |   |
|   |   |   |   | 4. Red-flag questions asked | 0 |   |   |
|   |   |   |   | 5. Treatment and history covered | 0 |   |   |
|   |   |   |   | 6. RN acuity right | 0 |   |   |
|   |   |   |   | 7. Disposition right | 0 |   |   |
|   |   |   |   | 8. Provider contacted | 0 |   |   |
|   |   |   |   | 9. Advice given, with teach-back | 0 |   |   |
|   |   |   |   | 10. When to call back, when to go to the ED | 0 |   |   |
|   |   |   |   | 11. Follow-up plan right | 0 |   |   |
|   |   |   |   | 12. Listened and spoke plainly | 0 |   |   |

**Sheet: Nurse page**

| Nurse coaching page |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Confidential quality assurance record. For this nurse, the desk lead and the Director of Nursing only (QS-04). |   |   |   |   |   |   |
| Pick the nurse code | RN-01 |   |   |   |   |   |
| Danielle Yoshida gives this feedback. |   |   |   |   |   |   |
| Random calls only | Q1 | Q2 | Q3 | Q4 | Year | Goal |
| Calls reviewed | 0 | 0 | 0 | 0 | 0 |   |
| Call review score (items met) |   |   |   |   |   | 0.9 |
| Right acuity and disposition |   |   |   |   |   | 0.95 |
| Calls with a critical item missed (count) | 0 | 0 | 0 | 0 | 0 |   |
| Share Met, item by item (\* critical) |   |   |   |   |   |   |
| 1. Caller and patient identified |   |   |   |   |   |   |
| 2. Main symptom described and graded |   |   |   |   |   |   |
| 3. Right protocol used |   |   |   |   |   |   |
| 4. Red-flag questions asked \* |   |   |   |   |   |   |
| 5. Treatment and history covered |   |   |   |   |   |   |
| 6. RN acuity right \* |   |   |   |   |   |   |
| 7. Disposition right \* |   |   |   |   |   |   |
| 8. Provider contacted \* |   |   |   |   |   |   |
| 9. Advice given, with teach-back |   |   |   |   |   |   |
| 10. When to call back, when to go to the ED |   |   |   |   |   |   |
| 11. Follow-up plan right |   |   |   |   |   |   |
| 12. Listened and spoke plainly |   |   |   |   |   |   |
| Under 10, the count is shown instead of a rate (QS-04). |   |   |   |   |   |   |
| A quarter is about 15 calls, and one call moves a result by about 7 points. Use this to choose what to talk about, not to rank. |   |   |   |   |   |   |
| For the comments behind a number, filter the Log on this nurse and the quarter. |   |   |   |   |   |   |
| What is going well |   |   |   |   |   |   |
| What to work on, and by when |   |   |   |   |   |   |
| Date discussed |   |   |   |   |   |   |

**Sheet: Setup**

| Setup |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential quality assurance record. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. From Anita, once a month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type the number of Closed symptom calls per nurse and the number of ED follow-back calls found. The Summary uses the call counts so a nurse with many calls counts for more in the practice result. Until a month is filled in, it uses the Q3 2026 monthly average. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closed calls | Q3 2026 monthly average | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| RN-01 | 124 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-02 | 106 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-03 | 30 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-04 | 61 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-05 | 62.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-06 | 32 |   |   |   |   |   |   |   |   |   |   |   |   |
| ED follow-back calls found | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| RN-05 started 08/03/2026, so the average is August and September only. ED follow-back average: 22 calls in Q3 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Goals and limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Evaluation year | 2027 |   |   |   |   |   |   |   |   |   |   |   |   |
| Goal: call review score | 0.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| Goal: right acuity and disposition | 0.95 |   |   |   |   |   |   |   |   |   |   |   |   |
| Reviewer agreement needed (QS-04) | 0.85 |   |   |   |   |   |   |   |   |   |   |   |   |
| Coaching line for one nurse: review score | 0.85 |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest number for showing a rate (QS-04) | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| Reviewer hours a month | 14 |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes per chart if left blank | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Random calls planned a month | 30 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Practice set call IDs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seven calls for round 1. Use round 2 only if a pair is under 85%. Anita picks them. None may be a call Danielle took. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Round 1 |   | Round 2 |   |   |   | 4. Lists (do not change) |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Nurse | Site |   | Reviewer |   | Sample |   |   |
|   |   |   |   |   |   | RN-01 | Albany |   | Noah Kennedy |   | Random |   |   |
|   |   |   |   |   |   | RN-02 | Clifton Park |   | Christian Garcia |   | ED follow-back |   |   |
|   |   |   |   |   |   | RN-04 | East Greenbush |   | Danielle Yoshida |   | Practice |   |   |
|   |   |   |   |   |   | RN-05 | Hudson |   |   |   |   |   |   |
|   |   |   |   |   |   | RN-06 |   |   |   |   |   |   |   |
|   |   |   |   |   |   | RN-03 |   |   |   |   |   |   |   |

**Sheet: Calc**

| Calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential quality assurance record. Nothing to fill in here. The Summary reads from it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Review score by nurse and quarter | Q1 reviews | Q2 reviews | Q3 reviews | Q4 reviews | Year reviews | Q1 score | Q2 score | Q3 score | Q4 score | Year score |   |   |   |   |   |
| RN-01 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| RN-02 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| RN-03 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| RN-04 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| RN-05 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| RN-06 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| Chart data | Review score | Goal | Right acuity and disposition | Goal |   |   |   |   |   |   |   |   |   |   |   |
| Jan | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Feb | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Mar | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Apr | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| May | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Jun | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Jul | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Aug | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Sep | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Oct | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Nov | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Dec | #N/A | 0.9 | #N/A | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
| Period start month | 1 | 2 | 3 | 1 | 4 | 5 | 6 | 4 | 7 | 8 | 9 | 7 | 10 | 11 | 12 |
| Period end month | 1 | 2 | 3 | 3 | 4 | 5 | 6 | 6 | 7 | 8 | 9 | 9 | 10 | 11 | 12 |

… (more columns in the original file)

## Triage\_Desk\_Evaluation\_Plan\_2027.docx

[Open the file](output/Triage_Desk_Evaluation_Plan_2027.docx) · Word document, 108 KB

For a vote at the Quality and Safety Committee (QSC), November 17, 2026. Designed by Noah Kennedy, CNS. Sponsor: Doris Haddad, MSN, RN. Written to QS-04 (02/17/2026).

**The committee is asked to approve:**

- Eight measures. NUR-214 already sets the callback goals. The other seven goals are proposed here.

- A review of up to 38 calls a month, sized to the 14 reviewer hours we have.

- Reports in May, July and November 2027 and January 2028, with the decision on the desk on January 18, 2028.

**Where we start.** From July to September 2026 the desk took 1,231 symptom calls. Green callbacks meet their goal. Red (91.5%, goal 95%) and Yellow (77.1%, goal 90%) do not, and no site meets the Yellow goal. On Mondays only 59% of Yellow calls are called back within the hour. Patients told to stay home with a grade 2 or higher symptom got their follow-up call on time 58% of the time. ED visits are lower than before the desk opened, but not yet by enough to rule out chance.

#### 1. Purpose and scope

**Purpose.** To show whether the Triage Desk gets patients called back in time, to the right place, at a cost the clinics can carry. The results feed one decision: keep the desk as it is, change it, or extend it to Saturdays.

**Period.** Calls received Monday, January 4 through Friday, December 31, 2027.

**In.** Every symptom call to the desk from Albany, Clifton Park, East Greenbush and Hudson, and the six desk RNs. Patients not on treatment count in the call measures.

**Out.** Nights, weekends and holidays (those calls go to the on-call service and are not in our log), refills and other non-symptom messages, and duplicate messages. The evaluation does not score the patient service reps or the covering providers. It is for coaching and is not used to rank nurses.

#### 2. Questions

| **The committee asked**                                                           | **Answered by**                                                                                             |
|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| A. Are patients called back in time, at every site?                               | Measure 1                                                                                                   |
| B. Are the nurses using the protocols, and do patients end up in the right place? | Measures 2, 3, 4 and 5                                                                                      |
| C. Is the desk keeping people out of the ED who did not need to go?               | Measure 6                                                                                                   |
| D. Do patients get the same quality whichever nurse picks up?                     | Measures 2 and 3, by nurse for coaching. The committee sees pooled results and how many nurses are at goal. |
| E. What does it cost us elsewhere?                                                | Measures 7 and 8                                                                                            |

#### 3. Measures

Measure 1 is one rule with three goals, because NUR-214 sets a goal for each priority. The three are never added together. Counting rules are in Attachment A.

[TABLE]

Baselines are July to September 2026 unless stated. Every measure is pulled monthly and reported quarterly.

[TABLE]

**Why these goals.** Measures 2 and 3 set a high bar, with the threshold 5 points lower because a quarter of reviews can move about that much by chance. Measure 4 holds the line and does not aim for zero: pushing it down could send people to the ED who do not need it. Measure 5 uses the same 90% as the callbacks, with a step on the way because it starts at 58%. Measure 6 is 11% below the pre-desk average, about the smallest drop a full year can tell from chance. We did not use the Q3 figure because it has no flu season in it. Measure 7 leaves about 10 open slots a quarter at a one-slot-a-day site. Measure 8 holds overtime where it is.

**Already past a threshold.** Follow-up calls, Clifton Park same-day slots, and Hudson Yellow callbacks (69.8%, 60 of 86). One Red call also waited 42 minutes. Danielle and Linh should not wait for the first report. They bring fixes to the January 19 meeting (packet due January 12).

#### 4. Record review

**How many.** Danielle timed ten charts at 20 minutes each, so 14 hours buys 42 scores a month. ED follow-backs and second scores come out of the same 42.

| **Scores a month**                   | **Noah**   | **Christian** | **Danielle** | **Total**   |
|--------------------------------------|------------|---------------|--------------|-------------|
| Random calls, 5 per nurse            | 8          | 11            | 11           | 30          |
| ED follow-backs, up to               | 8          | 0             | 0            | 8           |
| Second scores (4 of 38 calls, 10.5%) | 2          | 1             | 1            | 4           |
| **Total scores (hours)**             | **18 (6)** | **12 (4)**    | **12 (4)**   | **42 (14)** |

**How they are picked.** Anita draws from the log of closed symptom calls, so reviewers never choose. She gives each call a random number, sorts within each nurse, and takes the first three from calls received on the 1st to 15th and the first two from the rest of the month. Five per nurse gives about 15 a quarter, enough to show each nurse a rate under QS-04. In the practice result, each nurse then counts in proportion to the calls taken.

**ED follow-backs.** Every stay-home call followed by an ED visit within 72 hours is reviewed. There were 22 in Q3, between 6 and 10 a month. If a month has more than 8, they come first and the random draw drops by the same number. They are reported apart from the random calls because they are picked for a bad sign.

**Who reviews.** Nobody reviews their own call. Danielle also takes calls, so hers go only to Noah and Christian. Noah scores the ED follow-backs, and scores each call before opening the ED record.

**Scoring guide.** Twelve items from NUR-214, each Met, Not met or NA. Four are critical: red flags asked, acuity, disposition, and provider contacted. The guide is Attachment B, and the form, log and summary are in the Excel tool (Attachment C). The retired 2022 form is not carried over, except that we still listen for how the patient was treated.

**Agreement.** All three score the same seven practice calls by January 15, 2027. Each pair must agree on at least 85% of items before the first live call. If not, they talk through the differences and score five more. During the year four calls a month are scored by two people working separately. If a month falls under 85%, scoring stops until the reviewers have retrained. The first score is the one that counts.

**If 20 minutes is wrong.** The ten charts were timed for reading and listening, not for filling in a form, and 42 scores leave no slack. The practice set will be timed. If it averages over 20 minutes, live scoring starts at 4 random calls per nurse, not 5. That is 36 scores, up to 23 minutes each, and still 12 calls per nurse a quarter.

#### 5. Analysis

**Over time.** Each measure is shown month by month as a run chart with its goal and its usual range (control limits). We call it a real change when one month falls outside the usual range, or eight months in a row sit on the same side of the average. Anything less is reported as ordinary variation. Example: with about 165 Yellow calls a month and a 77% baseline, one month has to pass 87% to count by itself.

**ED visits.** A before-and-after comparison alone will not settle question C. We compare January to May and October to December 2027 with the same months before the desk opened, so flu season meets flu season. If the desk is working as hoped, visits fall and admissions hold steady. That is the pattern so far: visits went from 5.64 to 4.80 per 100, and admissions from 2.57 to 2.51. But every month is still inside the usual range.

(picture)

ED visits per 100 patients on active treatment. The usual range comes from the eight months before the desk opened.

**Known limits**

- **The callback clock runs on intake priority.** In Q3, 37 of the 136 calls the RN judged Red came in as Yellow or Green. Only 93 of the 136 had a first attempt within 15 minutes. Both numbers go in each report beside Measure 1.

- **The ED feed covers five hospitals.** Of 97 calls the desk sent to the ED in Q3, 27 have no arrival in the feed within 72 hours. Those patients went elsewhere or did not go, and we cannot tell which. Measures 4 and 6 will run a little low.

- **There is no comparison group.** Drug mix and flu still move the ED numbers. Reports will say so and will not claim the desk caused a change on Measure 6 alone.

- **Small numbers.** Ninety random calls a quarter put about 5 points either way on Measure 3. One nurse's quarter is about 15 calls, so one call moves it 7 points. That is for a conversation, not a comparison.

- **Reviewers know the nurse's voice.** Second scoring is the check on that.

- **Saturdays.** The desk log says nothing about Saturday demand. Brittany will ask the on-call service for Saturday symptom call counts from January, or the committee will have nothing to decide on.

Each report also gives call volume, abandoned calls (5.0% in Q3) and the survey question on getting back to patients quickly (70% "Always" in Q3) as background. They have no goals here.

#### 6. Feedback and action

| **What**                                  | **Who sees it**                              | **When**                                                                                                            |
|-------------------------------------------|----------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Possible harm or near harm, in any record | Doris Haddad, and the event reporting system | Same day. It does not wait for a report.                                                                            |
| Critical item missed, no harm             | The nurse, from Danielle                     | Within 5 business days                                                                                              |
| One nurse's results                       | That nurse, Danielle and Doris only          | Quarterly, one page per nurse from the tool                                                                         |
| The desk lead's own results               | Danielle, from Doris                         | Quarterly, and within 5 business days for a critical item                                                           |
| Pooled results, all eight measures        | QSC                                          | Quarterly. No nurse names or codes. A site or nurse rate with fewer than 10 in the denominator is shown as a count. |

**When a threshold is crossed,** the person responsible tells Doris within 5 business days, looks at the cases behind the number, and brings a cause, a fix and a date to the next QSC meeting. The measure is checked again the next quarter. If it is crossed twice in a row, the committee decides what happens next.

#### 7. Calendar and roles

| **Date**                  | **What**                                                                                                                                                                                                                                   | **Who**                |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| **Nov 10 and 17, 2026**   | Plan to Anita for the packet. Committee votes. No data is collected before approval.                                                                                                                                                       | Doris, Noah            |
| **By Dec 11**             | Pick seven practice calls and five spares (none taken by Danielle). Test the log pull and ED match.                                                                                                                                        | Anita                  |
| **Jan 4 to 15, 2027**     | Evaluation starts. Practice set scored, timed and checked for agreement (7 of January's 14 hours).                                                                                                                                         | Three reviewers        |
| **Jan 19**                | First draw. Live scoring starts. Committee meets and hears fixes for the thresholds already crossed.                                                                                                                                       | Anita, Danielle, Linh  |
| **Every month**           | First business day after the 15th: first draw, scored by month end. First business day of the next month: second draw. Fifth business day: ED feed complete, follow-backs go to Noah. Both scored by the 15th. Reviewers meet for an hour. | Anita, three reviewers |
| **May 11 / May 18**       | January to March report. Baselines for Measures 2 and 3. Findings feed the June review of NUR-214.                                                                                                                                         | Noah, Anita            |
| **Jul 13 / Jul 20**       | April to June report. June reviews must finish by July 9.                                                                                                                                                                                  | Noah, Anita            |
| **Nov 9 / Nov 16**        | July to September report. First look at the year-end decision.                                                                                                                                                                             | Noah, Anita            |
| **Jan 11 / Jan 18, 2028** | October to December and full-year report. December's last reviews need about 7 reviewer hours in January 2028 and must finish by January 10. **Committee decides.**                                                                        | Noah, Anita, QSC       |

Paired dates are packet due and meeting. **Other roles.** Christian reviews and leads retraining. Doris keeps the nurse code key, handles safety cases and protects the reviewer hours. Anita's pulls are about three hours a month. Dr. Matthews chairs the decision.

**Guide for the January 2028 decision**

| **Choice**              | **What the results would look like**                                                                                                                                              |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Keep as is**          | Measures 1, 3 and 5 at goal from October to December, Measure 6 at goal for the year, Measures 7 and 8 under their thresholds, and no safety case left open.                      |
| **Change**              | Any of Measures 1, 3 or 5 still short of goal in both of the last two quarters, Measure 6 back at the pre-desk level, or Measure 7 or 8 past its threshold two quarters in a row. |
| **Extend to Saturdays** | Everything under "Keep as is", plus Saturday call counts that justify a nurse and a staffing plan that does not add overtime.                                                     |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Samir Matthews, MD, Chair, QSC Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Attachment A. Baseline detail and counting rules

##### Callback on time and same-day slots, July to September 2026

| **Site**           | **Red (goal 95%)** | **Yellow (goal 90%)** | **Green (goal 90%)** | **Same-day slots used** |
|--------------------|--------------------|-----------------------|----------------------|-------------------------|
| **Albany**         | 89.4% (42 of 47)   | 77.8% (147 of 189)    | 91.4% (245 of 268)   | 69.8% (134 of 192)      |
| **Clifton Park**   | 92.3% (36 of 39)   | 80.3% (102 of 127)    | 91.4% (148 of 162)   | 95.3% (61 of 64)        |
| **East Greenbush** | 100% (18 of 18)    | 77.9% (74 of 95)      | 88.1% (96 of 109)    | 64.1% (41 of 64)        |
| **Hudson**         | 85.7% (12 of 14)   | 69.8% (60 of 86)      | 89.6% (69 of 77)     | 54.7% (35 of 64)        |
| **All**            | 91.5% (108 of 118) | 77.1% (383 of 497)    | 90.6% (558 of 616)   | 70.6% (271 of 384)      |
| **Mondays**        | 69.6% (16 of 23)   | 59.3% (70 of 118)     | 87.1% (122 of 140)   | n/a                     |
| **Other days**     | 96.8% (92 of 95)   | 82.6% (313 of 379)    | 91.6% (436 of 476)   | n/a                     |

For callbacks, the differences between sites are within what chance could produce. The Monday gap in Red and Yellow is not.

##### Monthly figures

| **Month**    | **On active treatment** | **ED visits** | **ED per 100** | **Admitted** | **Admitted per 100** | **Desk RN overtime (hours)** |
|--------------|-------------------------|---------------|----------------|--------------|----------------------|------------------------------|
| **Oct 2025** | 1,074                   | 61            | 5.68           | 28           | 2.61                 | n/a                          |
| **Nov 2025** | 1,081                   | 57            | 5.27           | 25           | 2.31                 | n/a                          |
| **Dec 2025** | 1,069                   | 66            | 6.17           | 31           | 2.90                 | n/a                          |
| **Jan 2026** | 1,088                   | 63            | 5.79           | 29           | 2.67                 | n/a                          |
| **Feb 2026** | 1,092                   | 58            | 5.31           | 26           | 2.38                 | n/a                          |
| **Mar 2026** | 1,101                   | 64            | 5.81           | 30           | 2.72                 | n/a                          |
| **Apr 2026** | 1,097                   | 60            | 5.47           | 27           | 2.46                 | n/a                          |
| **May 2026** | 1,106                   | 62            | 5.61           | 28           | 2.53                 | n/a                          |
| **Jun 2026** | 1,103                   | 57            | 5.17           | 26           | 2.36                 | 34.5                         |
| **Jul 2026** | 1,112                   | 58            | 5.22           | 25           | 2.25                 | 31.0                         |
| **Aug 2026** | 1,118                   | 52            | 4.65           | 33           | 2.95                 | 38.5                         |
| **Sep 2026** | 1,121                   | 51            | 4.55           | 26           | 2.32                 | 29.25                        |

##### Counting rules

1.  **Symptom calls.** Take the log, drop Admin and Void-dup. Q3: 1,321 entries, less 77 and 13, leaves 1,231. Of these, 1,186 were Closed and 45 were unable to reach.

2.  **Business day.** Monday to Friday, less practice holidays. Q3 had two: July 3 and September 7.

3.  **Measure 1.** First RN attempt minus Received, against the NUR-214 time. Exactly on the limit counts as on time.

4.  **Measure 4.** Match on the patient study number. Start the 72 hours at Contact made. If a patient had more than one stay-home call before the visit, count the latest one. Include every ED reason and every treatment status. The review decides what was related.

5.  **Late ED matches.** For calls in the last three days of a month, match again when the next month's feed is complete. The Q3 baseline has not had this second look: 39 of the 785 calls had less than 72 hours of feed behind them.

6.  **Measure 5.** The due time runs from Contact made. Calls with the grade left blank (129 of the stay-home calls in Q3) are left out, because the log cannot say if a follow-up was owed. Counting them as due, the way the system flag does, gives 57.3% (274 of 478). Report the number left blank each quarter.

7.  **Measure 6.** The ED event list includes patients not on treatment. Drop them (17 of 178 in Q3) before matching the monthly file.

8.  **Review draw.** Closed calls only. If a recording is missing, take the next call in random order and note why. If a nurse has too few calls, take all of them. A random call that is also on the ED list stays a random call and is not reviewed twice. Recordings are kept 120 days, so no draw should slip by more than a month.

#### Attachment B. Scoring guide

Score what both the recording and the note show. If it happened on the call but is not in the note, it is Not met. The score is items Met divided by items that apply. \* Critical item. NA is allowed only where shown.

[TABLE]

**If item 6 or 7 is Not met,** the reviewer records Too low (the patient needed more care than given) or Too high. **On every call** the reviewer answers whether there was harm or near harm. Yes means telling Doris Haddad that day and filing an event report.

**Attachment C** is the Excel file Triage_Call_Review_Tool_2027.xlsx.
