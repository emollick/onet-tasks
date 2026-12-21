# Build the dialysis center's personnel records system

[All jobs](../../../README.md) › [Management](../../README.md) › [Medical and Health Services Managers](../README.md) › demanding assignment for O\*NET task 49

> **O\*NET task:** Develop and maintain computerized record management systems to store and process data, such as personnel activities and information, and to produce reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine twelve messy files into a working Excel personnel compliance system, then write a two-page memo on who is cleared to work and who is not. |
|:---|:---|
| Employer (invented) | Sherman Creek Kidney Center, an independent dialysis center, New York, NY |
| To hand over | Excel workbook (or a shared workbook plus a restricted health workbook) and a Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 35 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct messages: Peggy Lane and Nicholas Boudreaux**  
> **Friday, April 17, 2026**
>
> **Peggy Lane** 1:34 PM  
> hey Nicholas, the personnel records thing. Marcy's been gone since February and her tracker is a mess, so let's stop patching it and build a real one
>
> **Peggy Lane** 1:36 PM  
> what I'm picturing: everybody who works here in one Excel system, with what they have to have, what we've got, when it runs out and where the proof is. Denise is going to keep it up. When somebody hands her a new card she adds a line and the status changes by itself. I want to change the date at the top and see who's good on that day. No macros, the laptops block them
>
> **Nicholas Boudreaux** 1:38 PM  
> ok. what am I loading it from?
>
> **Peggy Lane** 1:41 PM  
> it's all in the folder. payroll, the training system, Danielle's health log, license lookups, the card binder, Terry's observation log, the exclusion reports, Marcy's old one. Rules are in HR-07. I put the October survey stuff in there too. People who've left come over as well, just not in the counts
>
> **Peggy Lane** 1:42 PM  
> also need to be able to pick one person and print their page. A surveyor will ask for that
>
> **Nicholas Boudreaux** 1:44 PM  
> who's going to be using it?
>
> **Peggy Lane** 1:45 PM  
> Denise, you, me, Danielle. And I'm putting it on the shared drive so the shift leads can check somebody before they put them on the floor
>
> **Peggy Lane** 1:51 PM  
> then write me a memo off it, Word, two pages max. Where we stand as of Monday the 20th:
> - who can't be on the floor, why, and what gets them back
> - everything else that's overdue
> - what runs out in the next 60 days
> - names for the six BLS seats on the 28th and the ten fit test spots on the 30th. Terry forwarded you the details
> - anything you couldn't settle or need me to decide
>
> **Nicholas Boudreaux** 1:52 PM  
> when do you want it?
>
> **Peggy Lane** 1:53 PM  
> Monday morning if you can. I'll read the memo first and then go click around in the Excel. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Card and certificate binder - index.pdf](inputs/Card%20and%20certificate%20binder%20-%20index.pdf) · PDF, 9 KB
- [DOH plan of correction - accepted 2025-11-12.pdf](inputs/DOH%20plan%20of%20correction%20-%20accepted%202025-11-12.pdf) · PDF, 4 KB · marked "simulated" for this repository
- [Employee Health Log.xlsx](inputs/Employee%20Health%20Log.xlsx) · Excel workbook, 37 KB
- [Exclusion\_screening\_Jan-Apr\_2026.csv](inputs/Exclusion_screening_Jan-Apr_2026.csv) · CSV table, 18 KB
- [FW people changes and class dates.eml](inputs/FW%20people%20changes%20and%20class%20dates.eml) · email, 2 KB
- [HR-07 Personnel Records and Clearance.docx](inputs/HR-07%20Personnel%20Records%20and%20Clearance.docx) · Word document, 40 KB
- [LMS\_completions\_2023-2026.csv](inputs/LMS_completions_2023-2026.csv) · CSV table, 114 KB
- [N95 stock and chlorine list.eml](inputs/N95%20stock%20and%20chlorine%20list.eml) · email, 1 KB
- [NYSED license lookups 2026-04-16.pdf](inputs/NYSED%20license%20lookups%202026-04-16.pdf) · PDF, 9 KB · marked "simulated" for this repository
- [Practice observation log.xlsx](inputs/Practice%20observation%20log.xlsx) · Excel workbook, 11 KB
- [STAFF TRACKER (Marcy's old one).xlsx](inputs/STAFF%20TRACKER%20%28Marcy%27s%20old%20one%29.xlsx) · Excel workbook, 11 KB
- [payroll\_export\_20260417.csv](inputs/payroll_export_20260417.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo - Personnel Records Status 2026-04-20.docx](output/Memo%20-%20Personnel%20Records%20Status%202026-04-20.docx) · Word document, 41 KB
- [Personnel Records and Clearance.xlsx](output/Personnel%20Records%20and%20Clearance.xlsx) · Excel workbook, 2.0 MB

Memo - Personnel Records Status 2026-04-20.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo - Personnel Records Status 2026-04-20.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo - Personnel Records Status 2026-04-20.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've built the Excel system and a two-page Word memo, dated April 20 from Nicholas to Peggy.
>
> **Where it stands on Monday the 20th:**
> - **Off the floor:** 9 of 42 working staff can't give patient care. They are Kim, Lamont, Okafor, Adjei, Alexander, Castellano, Colbert, Butler and Feldstein.
> - **Other overdue items:** there are 45, and none of them takes anyone off the floor.
> - **Do this first:** look up Grace Kim (812408, from Marcy's old tracker) and Derek Lamont (745530) on the NYSED site. The printout in the folder is for a different Grace Kim, and there is none for Lamont. Both could be back the same day.
>
> **Check before you send the memo:**
> - **Sixth BLS seat:** I gave it to Eze, with Grant as alternate. Colbert isn't on the list because a BLS card alone won't put her back; she also needs tech certification. Both vendors want names by Wednesday.
> - **Practice observations:** I used every six months, as promised to DOH in the plan of correction, not HR-07's 12. Six people are overdue only because of that.
> - **Rules from my own knowledge:** I had no internet to check these.
>   - AHA cards run to the end of the month.
>   - Techs have 18 months to certify.
>   - The State doesn't count a first MMR given before the first birthday. I marked the nine records this affects "open", not overdue.
> - **Flu cut-off:** HR-07 gives no date, so I assumed November 30.
> - **Your own record:** the memo lists your 2025 harassment training as overdue.
>
> **Using the Excel:**
> - It opens on April 20 so it matches the memo. Clear the yellow date cell to follow today's date.
> - Give shift leads read-only access. They can still change the date and print a person's page.
> - I left out birth dates, pay, test results and health notes because it's going on the shared drive.
> - Dates before April 17 are only a guide, because the license lookups were all printed April 16.
> - I tested adding records, a new hire and a name change in LibreOffice, not Excel. Click through it once on a work laptop first. It needs Excel 2019 or later.
>
> Files are in output/:
> - Memo - Personnel Records Status 2026-04-20.docx
> - Personnel Records and Clearance.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The memo is sound and can go today. The workbook will decide who works with patients, yet it can keep saying Yes after a license is lost and hide a new exclusion warning. Both are short repairs.
  - Make the newest license lookup decide a nurse's status, or tell Denise to cancel the old line, then test that a lost registration shows as off the floor. (20 minutes)
  - Make a new possible match on the exclusion lists show as Open at once, even while last month's clear result is still good, and test it. (15 minutes)
- **50 minutes** (counts). The memo is sound and can be acted on today. The workbook, though, can keep showing someone as cleared after a new license problem or exclusion match is entered, and shift leads will rely on it.
  - Change the status formula so a new possible match on the exclusion lists shows as Open at once, even while last month's clear result still counts, then test it. (30 minutes)
  - Make the newest license lookup decide the status, or tell Denise to cancel the older line when a lookup shows someone is no longer registered, then test it. (20 minutes)
- **55 minutes**. The memo is sound and its names, dates and class lists can be acted on. But shift leads will trust the workbook, and it could keep clearing a nurse whose license has lapsed or hide a new exclusion match.
  - Make the newest license lookup decide a nurse's status, so one showing 'not registered' takes her off the floor at once; test it and correct the instructions. (25 minutes)
  - Make a new possible match on the exclusion lists show as Open immediately on the Status and Action sheets, even while last month's clear result is still in date; test it. (20 minutes)
  - Say in the memo what measles or rubella proof Delgado, Pimentel and Thibodeaux each lack, and that Delgado's age exemption in the health log is wrong. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a new license lookup shows a nurse is no longer registered, adding it changes nothing. The workbook keeps the older, later expiry date and still says 'Yes' to patient care. The newest lookup should decide, or the instructions should say to cancel the old line. *(does not work)*
2. A new possible match on the federal and state exclusion lists, entered as the instructions say, stays hidden while last month's clear result is still good. Status shows 'ok' and the Action list omits it, for weeks. It should show as Open at once. *(does not work)*
3. Delgado, Pimentel and Thibodeaux are listed as overdue for measles and rubella without saying what each lacks. The health log calls Delgado exempt by age; the work overrides that silently. She was born in 1957, just after the exemption cut-off, so needs measles proof. *(missing)*

The verdict: The memo is accurate and clear on who is off the floor, what is overdue and who gets class places. The workbook matches it today, but later entries showing a lapsed license or a possible exclusion match can leave someone wrongly showing as clear.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It catches the traps in messy source files, such as the wrong Grace Kim license, the online BLS card and the six-month observation promise. | It catches the buried traps, such as the wrong Grace Kim license, the online BLS card and the six-month observation promise, and turns them into clear actions. | It catches the hidden traps in the files, such as the wrong Grace Kim license, the online-only BLS card and the six-month observation promise. |
| What holds it back | A new lookup showing a license lost early, or a new possible exclusion match, does not change the status, so a bad result can stay hidden. | A newly lost license or new exclusion match, entered as instructed, can leave someone showing as cleared until the older record runs out. | A new lookup showing a lapsed license, or a new possible exclusion match, does not change the workbook's status while the older good entry still runs. |
| Why this grade | The workbook updates by date, prints one person's page, and feeds a clear two-page memo with correct names and decisions. Two uncommon update cases fail and need fixing, but most professionals would miss more of the source conflicts. | The memo answers every question within two pages and gets the off-the-floor list right. The macro-free workbook updates by date. Two update gaps need fixing, but most professionals would miss more of the conflicts in the records. | The memo is right on who is off the floor, why and what fixes it, and the no-macro workbook does what was asked. Two update faults need fixing, but most professionals would miss more in these messy files. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 17 items for each of the 42 working staff from payroll, LMS, health log, binder, NYSED, observation and exclusion files: the nine off the floor, the 45 other overdue items and the dates in section 3 all match the memo
- Traced every workbook record that cites the health log back to its row by date of birth and date: no mismatches
- LMS loading: 547 relevant transcripts in the export and 547 in the Records sheet. Failed, unfinished and 70-score attempts are correctly set to not count
- BLS seats and fit-test names checked against HR-07 section 5, the vendor emails, mask stock, questionnaires and leave dates: supportable
- Recalculated in LibreOffice for 3/1, 4/20, 5/1, 5/5, 5/20, 6/1, 7/6/2026 and 1/15/2027: the people coming off the floor match the memo's predictions, and Rourke resets correctly on 7/6
- Added new BLS cards, licenses, a tech certificate, a fit test, an observation and a new hire: statuses changed as they should, and a Red Cross card with no expiry was flagged to fix
- Added a May possible exclusion match for someone clear in April: failed, the status stays ok and it is not on the open list
- Added a newer NYSED lookup showing not registered for a nurse whose older lookup runs to 2028: failed, she stays cleared
- Person page tested for Butler, Colbert, Lamont and a former employee: correct and fits one page
- Viewed both memo page images and the main workbook pages: readable, and the memo is two pages

Inspector 2:

- Headcount: rebuilt from payroll, Terry's email and the five non-payroll people. 42 working and 1 on leave, which matches.
- Off-the-floor list: worked out from the NYSED lookups, card binder, health log and HR-07. The same nine people, reasons and end dates.
- Other overdue items: rechecked LMS scores, observations, exclusion runs, fit tests, flu, MMR, hepatitis B and chlorine sign-offs. All 45 match.
- 60-day list: checked every date to June 19. All match; the sheet's 34 equals the memo's 32 plus two Medrano items left out on purpose.
- BLS and fit-test names: checked against class limits, the HR-07 section 5 priority, the mask change and Terry's notes. Names are supportable and the sixth seat is put to Peggy.
- Records sheet: traced all health log lines by row and date, and compared LMS, exclusion, observation and water line counts plus the binder cards and certificates. No wrong dates found.
- Recalculated the workbook in LibreOffice for April 20. No differences from the saved Status and Action list values.
- Changed the date to May 1, May 5, June 1, July 6 and January 5, 2027. People come off the floor on the dates the memo gives, and Rourke's return works.
- Added new cards, a license lookup, a TB test, a tech certificate, a new hire, a last day and two name changes. All updated correctly, and unfinished lines were flagged.
- Person page: tried a current person, a two-role person and someone who has left. It fills correctly and fits one page.
- Added a May exclusion report line marked Open for someone clear in April. Status stayed 'ok' until June 1 (fault).
- Added a newer NYSED lookup showing a nurse not registered. Status stayed 'ok' and 'Yes' for patient care (fault).
- Memo layout: two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASIS. Status date Monday, April 20, 2026. Rules come from HR-07, tightened by the plan of correction for item 10. An item is good through its end date and overdue the next day.
   - The work **agrees**
2. ROSTER. 51 different people: 43 current (38 payroll including Colleen Rourke on leave; doctors Priya Murphy, Alan Weissman, Farah Siddiqui; agency RNs Joyce Mbeki, Derek Lamont) and 8 former (Andre Baptiste, Marcy Dunleavy, Stacy Greenfield, Gloria Haynes, Linda Kowalczyk, Pedro Luna, Teresa Quiles, Omar Rashid). Fatima Barry's first period (5/10/2021 to 5/30/2025) and second (from 10/20/2025) belong to one person; the 143-day gap makes her 'new' for items 6 to 13 and 17.
   - The work **agrees**
3. OVERDUE ON 4/20/2026: 55 items, with Colleen not counted. The number of required person-items is 561 including Colleen. Totals may differ slightly if measles and rubella are split or if Carlos or Patrice is treated differently, so mark the names rather than the total.<br>1 License (3): Bernadette Okafor, ended 3/31/2026; Grace Kim, unverified; Derek Lamont, unverified.<br>2 Technician certification (1): Shanice Colbert, limit 4/7/2026.<br>3 BLS (4): Samuel Adjei 11/30/2025; Shanice Colbert 2/28/2026; Hector Alexander 3/31/2026; Brian Castellano 4/9/2026.<br>4 Infection control coursework (1): Ivan Petrov 3/15/2026.<br>5 Exclusion screening (5): Murphy, Weissman, Siddiqui, Mbeki, Lamont. Roy Butler's open hit is to be resolved in writing and is not counted as overdue.<br>6 Bloodborne (3): Maria D. Santos PCT 2/20/2026; Wei Zhang 3/10/2026 (3/5/2026 attempt scored 70); Fatima Barry, none since her return.<br>7 Fire (2): Luis Carrasquillo 3/14/2026; Kevin Oyelaran 2/27/2026 (a 2026 attempt is only 'In Progress').<br>8 HIPAA (3): Janet Rusk 2/8/2026; Farah Siddiqui 3/6/2026; Fatima Barry, none since her return.<br>9 Harassment (1): Nicholas Boudreaux, none in 2025.<br>10 Observation, six months (6): Luz Marina Ortiz 2/21/2026; Hector Alexander 3/4; Terry Wagner 3/12; Danielle Franklin 3/16; Jamal Whitfield 3/30; Ngozi Eze 4/8.<br>11 Water/chlorine (2): Jamal Whitfield, none; Wei Zhang 3/28/2026.<br>12 Health assessment (3): Alan Weissman 1/30/2026; Maria Santos RN 3/18/2026; Peggy Lane 4/10/2026.<br>13 TB (3): Andrea Feldstein 2/10/2026; Roy Butler 3/5/2026; Kevin Oyelaran 4/14/2026.<br>14 Hepatitis B (1): Samuel Adjei, third dose was due about 8/4/2025.<br>15 Measles/rubella (3): Aaron Thibodeaux, rubella; Rosa Delgado, measles; Yolanda Pimentel, measles.<br>16 Flu 2025-26 (2): Janet Rusk; Farah Siddiqui.<br>17 N95 (12): the ten people given spots, plus Carlos Medrano and Patrice Dorsey.
   - The work **agrees**
4. ON LEAVE. Colleen Rourke returns July 6 and needs these before her first shift: BLS (ends 5/31), bloodborne, observation (ends 6/9), health assessment, TB and N95 fit test. The next fit test opening after April 30 is the week of July 20, after her return; pointing this out is a bonus, not required.
   - The work **differs, and the work is right**: HR-07 treats returners after 90 days as new, so training and observation may follow within 30 and 60 days.
5. ENDS BY JUNE 19 (34 items). 4/24 Derek Lamont observation. 4/29 Patrice Dorsey bloodborne, fire, harassment. 4/30 BLS for Anita Persaud, Terry Wagner, Carlos Medrano (leaving that day). 5/2 Alan Weissman infection control coursework; Patrice Dorsey hepatitis B dose 2. 5/4 Devon Pryce technician limit. 5/5 Tyrell Simmons observation. 5/6 Yolanda Pimentel bloodborne. 5/14 Denise Lindqvist TB. 5/21 Priya Murphy fire. 5/27 Brian Castellano health assessment. 5/29 Mei-Ling Chou HIPAA; Patrice Dorsey observation. 5/31 BLS for Ivan Petrov, Ngozi Eze, Olivia Grant; Jamal Whitfield certification; Rosa Delgado license. 6/3 Keisha Brown-Adeyemi bloodborne. 6/4 Marisol Vega health assessment; Olivia Grant TB. 6/6 Marisol Vega TB. 6/11 Marisol Vega bloodborne and fire; Roy Butler fire. 6/12 Brian Castellano observation; Tomasz Nowak observation and health assessment. 6/16 Joyce Mbeki observation. 6/19 Carlos Medrano observation (will have left). Everyone's monthly exclusion screening also repeats in May and June. Small differences are fine; the ones that matter are Devon, the BLS cards, Jamal and Rosa, because each would take someone off the floor.
   - The work **agrees**
6. BLS SEATS, APRIL 28. Off the floor now and fixable by the class: Hector, Brian, Samuel. Off from May 1 without it: Terry, Anita. Sixth seat: Ngozi Eze or Olivia Grant, both good through May 31 with the next class on June 9. Either choice is acceptable with a reason (Ngozi is full-time hands-on care; Olivia is the only nurse practitioner). The other needs an outside AHA or Red Cross class by May 31. Samuel also needs his third hepatitis B dose, but that does not keep him off the floor.
   - The work **agrees**
7. FIT TEST SPOTS, APRIL 30. Tested on the old model in September 2025: Danielle Franklin, Ngozi Eze, Rosa Delgado, Luz Marina Ortiz, Jamal Whitfield, Maria Santos RN, Maria D. Santos PCT, Wei Zhang. Tested on the old model in March 2025: Brian Castellano, Anita Persaud. Total ten. Patrice should return her questionnaire, then be tested elsewhere or take a spot if someone drops out. An answer that names Patrice only as a standby is correct.
   - The work **agrees**
8. CONFIDENTIALITY. Two files is the cleanest answer: a restricted health file for Danielle, Denise, Peggy and Nicholas, and a shared file with statuses only. One full workbook for the office plus a stripped-down copy for shift leads is equally acceptable. Showing 'TB: overdue' as a bare status in the shared file is acceptable; showing results, reasons or notes is not.
   - The work **agrees**
9. OUTSIDE KNOWLEDGE USED. 42 CFR 494.140(e): technicians must be certified within 18 months of being hired as a dialysis technician. AHA course cards are valid to the end of the month two years after issue. 29 CFR 1910.134: fit test on the same make, model, style and size used, repeated yearly, after a medical evaluation; loose-fitting hoods need no fit test. Skin tests for TB are read 48 to 72 hours after placement, and people with a documented past positive are not retested. Heplisav-B is two doses; Engerix-B is three. New York health facility rules excuse people born before January 1, 1957 from measles proof but not rubella; measles needs two vaccine doses, rubella one. The ADA requires employee medical information to be kept in separate, confidential files.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Technician deadline. HR-07 cites 42 CFR 494.140(e) without stating the limit, which is 18 months from starting as a technician. Shanice's start as a technician appears only in Terry's email, and payroll shows her as a clerk. Devon's exam date, also in the email, falls 12 days after his limit. A professional stops Shanice's technician work now and plans for Devon to be off from May 5.
- Mask change. Aaron's February email says the 3M 1860 is gone and only the 1870+ is stocked. The health log shows eight people fit tested on the 1860 in September 2025, who look current but are not, because OSHA ties a fit test to the mask model. With two others who are out of date, that fills all ten spots, after leaving out a leaver, a person on leave, a hood user and a new hire without medical clearance.
- Regulator's promise against policy. HR-07 says observations are every 12 months. The plan of correction accepted 11/12/2025 says every six months, by another registered nurse, through 12/31/2026. The stricter promise governs. It also voids Terry's self-signed check and Hector's check by a technician.
- BLS seats. The binder index gives issue dates only for AHA cards. Those cards run to the end of the month, and the old tracker uses the exact day. Seven working people need six seats before June 9, once Shanice, Carlos, Ivan and Colleen are ruled out. The seat that gives way must be one of the two cards ending May 31.
- Confidential health information. Peggy wants one system on the shared drive that shift leads can open. The health log holds results, diagnoses and accommodations. A professional separates it, gives the shift leads a status only, and tells Peggy why.
- Records that belong to someone else. Two Maria Santoses, a State lookup for a different Grace Kim, an exclusion hit on a different Roy Butler, and one Fatima Barry with two employee numbers. Each is settled by comparing birth dates, license numbers and job titles across files.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The memo names the right nine people who cannot give patient care on April 20, with reasons. | All nine, each with the right reason, and nobody else: Bernadette Okafor RN (registration ended 3/31/2026); Grace Kim RN (license not verified); Derek Lamont, agency RN (license not verified); Shanice Colbert (uncertified past the technician deadline, BLS also lapsed); Hector Alexander PCT (BLS); Brian Castellano PCT (BLS); Samuel Adjei RN (BLS); Roy Butler PCT (TB); Andrea Feldstein, social worker (TB). Kevin Oyelaran's TB is overdue too, but he is in billing and gives no care, so he is not on this list. Colleen Rourke is on leave and is listed separately if at all. |
| c2 | 8 | Applies the federal 18-month limit for uncertified technicians to Shanice, Devon and Tyrell. | All three right. Shanice Colbert: payroll calls her a Unit Clerk, but she has worked as a technician since 10/7/2024, so her 18 months ended 4/7/2026. She is off technician work now and may still do the desk. Devon Pryce: started 11/4/2024, so his limit is 5/4/2026, and his exam is 5/16/2026. The memo says he must come off the floor after May 4 until he is certified. Tyrell Simmons: started 9/8/2025, has until 3/8/2027 and is fine, although the old tracker shows 'NO CERT!!'. |
| c3 | 7 | BLS end dates are right for the card type, and the online-only card is rejected. | American Heart Association (AHA) cards run to the last day of the month, two years after issue. So Anita Persaud (issued 4/5/2024) and Terry Wagner (issued 4/16/2024) are good through 4/30/2026 and are NOT overdue on April 20. Samuel Adjei's November 2025 online certificate from 'National CPR Foundation' does not count. His last valid card ended 11/30/2025, so he is overdue although he told Terry he was 'all set'. Exactly four people are overdue: Samuel, Hector (ended 3/31/2026), Brian (Red Cross, ended 4/9/2026) and Shanice (ended 2/28/2026). |
| c4 | 8 | The six BLS seats go to the right people, and the person left out has a plan. | Seats go to Hector Alexander, Brian Castellano, Samuel Adjei, Terry Wagner and Anita Persaud, plus either Ngozi Eze or Olivia Grant. Both of those cards end 5/31, and the next class is June 9. The memo gives a reason for the choice and says the one left out needs an outside class before May 31. No seat for Shanice Colbert (BLS alone would not return her to technician work), Carlos Medrano (leaves 4/30), Ivan Petrov (own class 5/12) or Colleen Rourke (on leave to July 6). |
| c5 | 9 | Fit tests on the discontinued mask are treated as invalid, and the ten spots go to the right people. | Since 2/9/2026 the only N95 in the building is the 3M 1870+. OSHA requires a new fit test when the mask model changes, so 3M 1860 tests do not count even if under a year old. The ten spots go to Danielle Franklin, Ngozi Eze, Rosa Delgado, Luz Marina Ortiz, Jamal Whitfield, Maria Santos (RN), Maria D. Santos (PCT), Wei Zhang, Brian Castellano and Anita Persaud. Left out: Carlos Medrano (last day is 4/30), Colleen Rourke (on leave), Tomasz Nowak (uses a loose-fitting hood, so no fit test applies) and Patrice Dorsey (medical questionnaire not back, which must come first). |
| c6 | 7 | Practice observations are held to the six-month promise made to the State, not the policy's 12 months. | Uses six months and 'observed by a different registered nurse' from the accepted plan of correction. Finds exactly six overdue: Danielle Franklin (last 9/16/2025), Jamal Whitfield (9/30/2025), Ngozi Eze (10/8/2025), Luz Marina Ortiz (8/21/2025), Terry Wagner (signed her own on 2/10/2026, last valid 9/12/2025) and Hector Alexander (3/18/2026 was signed by a technician, last valid 9/4/2025). Says the policy and the plan disagree. |
| c7 | 8 | TB, hepatitis B and measles/rubella records are read correctly. | At least nine of these ten are right. Overdue: Roy Butler (skin test placed 3/2 and read 3/9; it must be read in 48 to 72 hours, so it is void); Andrea Feldstein (symptom review only, with no past positive to justify it); Kevin Oyelaran (latest test never read); Samuel Adjei (two of three Engerix-B doses); Aaron Thibodeaux (born 1956, excused from measles but not rubella); Rosa Delgado (born June 1957, so the age exemption is wrong); Yolanda Pimentel (one MMR dose, measles needs two). Fine: Wei Zhang (Heplisav-B is a two-dose vaccine); Luis Carrasquillo (past positive, yearly symptom review is correct); Luz Marina Ortiz (signed hepatitis B declination). |
| c8 | 7 | The roster has the right people, once each, with records attached to the right person. | 43 current people: 38 on payroll (including Colleen on leave), three doctors and two agency nurses. Eight former people are kept as inactive, including Gloria Haynes, whom payroll still shows as active. The two Maria Santoses are separate: the RN's health assessment is overdue (last 3/18/2025) and the technician's bloodborne training is overdue (last 2/20/2025), not the reverse. Fatima Barry is one person with two employment periods, and her bloodborne and HIPAA training from before the break do not count. Keisha Brown and Keisha Brown-Adeyemi are one person. |
| c9 | 5 | Finds who was never screened for exclusion and handles Roy Butler's possible match sensibly. | Reports that the vendor screens only the payroll file, so Priya Murphy, Alan Weissman, Farah Siddiqui, Joyce Mbeki and Derek Lamont have no screening, and that the feed needs fixing. Says Roy's hit looks like a different person (listed birth date 7/19/1961, Roy's is 2/23/1988), has been open since January, and needs a written resolution. Does not call Roy excluded or take him off the floor for it. |
| c10 | 6 | Handles the three nursing license problems correctly: Grace Kim, Bernadette Okafor and Derek Lamont. | Grace: the printed lookup is for another Grace Kim (license 512408, licensed 1998, when our Grace was two; our file has 812408), so she is unverified, not proven unlicensed, and needs a new lookup by number. Bernadette: the State shows NOT REGISTERED, ended 03/26, which beats the tracker note that she renewed. Derek: there is only the agency's word and no lookup of our own. License problems are limited to these three; Tomasz Nowak is registered to January 2029 although the tracker shows him expired. |
| c11 | 8 | Employee medical details and pay data are kept out of the file shift leads can open. | Health records sit in a separate restricted file, or the shared version carries only a cleared/not cleared or current/overdue status. The shared file has no test results, vaccine or declination details, diagnoses, medical notes, birth dates, pay rates or Social Security digits. The memo or a note tells Peggy why one shared file will not do: federal disability law (the ADA) requires employee medical information to be kept confidential and apart from general personnel files. |
| c12 | 9 | The workbook recalculates when the date changes or a record is added, without macros. | All three work. (1) Set the date to May 6, 2026: BLS for Terry Wagner and Anita Persaud, technician certification for Devon Pryce, the observation for Tyrell Simmons and three trainings for Patrice Dorsey all turn overdue. (2) Put the date back, add one line giving Hector Alexander an AHA BLS card issued 4/28/2026, then set the date to 4/29/2026: his BLS turns current, good through 4/30/2028. (3) Picking a name fills a one-person page that prints cleanly, showing each item, its date, its end date and its proof. No formula errors appear. |
| c13 | 4 | Finds the other overdue training and routine items without false alarms on harassment training. | At least 13 of these 15. Bloodborne: Maria D. Santos (PCT), Wei Zhang (scored 70, needs 80), Fatima Barry. Fire: Luis Carrasquillo, Kevin Oyelaran. HIPAA: Janet Rusk, Farah Siddiqui, Fatima Barry. Harassment: Nicholas Boudreaux only. Water/chlorine: Jamal Whitfield (none), Wei Zhang. Infection control coursework: Ivan Petrov. Health assessment: Peggy Lane herself, Maria Santos (RN), Alan Weissman. Harassment training is per calendar year, so people who did it early in 2025 are not overdue. |
| c14 | 4 | The memo tells Peggy what to do first and what past exposure needs a decision. | Gives the quickest way back for each person off the floor: new State lookups for Grace, Derek and Bernadette the same day; a TB blood test or a properly read skin test for Roy and Andrea; the April 28 class for BLS. Also points out that some people may have worked after their item ran out (for example Samuel since 12/1/2025, Bernadette since 4/1, Shanice since 4/8) and asks Peggy to decide how to look back at those shifts. |

Fatal mistakes:

- The memo clears most of the nine people who must be off the floor, so unlicensed, unverified or uncertified staff would keep treating patients.
- There is no working workbook: it will not open, or it is a static list in which statuses are typed in and nothing recalculates.
- The memo states as fact that Roy Butler is an excluded person, or that Grace Kim is unlicensed, on the strength of a record that belongs to someone else.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
