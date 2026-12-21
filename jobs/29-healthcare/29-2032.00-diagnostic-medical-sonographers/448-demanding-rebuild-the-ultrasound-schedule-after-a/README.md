# Rebuild the ultrasound schedule after a clinic closure

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Diagnostic Medical Sonographers](../README.md) › demanding assignment for O\*NET task 448

> **O\*NET task:** Perform clerical duties, such as scheduling exams or special procedures, keeping records, or archiving computerized images.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebook two weeks of pregnancy ultrasound patients from a closed clinic into two other offices, with a call sheet and a one-page note. |
|:---|:---|
| Employer (invented) | Bayou Bend Perinatal Associates, Houston, TX |
| To hand over | Excel workbook (day sheets, outcome list, call sheet) and one-page Word note |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **12 minutes**, so 98.3% of a person's time is saved (three judges: nothing, 12 minutes, 17 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Pearland ultrasound huddle: notes and action items**  
> Thu 2/12/26, 4:30 pm, Memorial conference room  
> There: Emily Thomas (typing), Dr. Edwards, Christopher Duncan, Ravi Day, Luis Long. Dr. Morrison by email.
>
> Quick recap
>
> - Pearland ultrasound is shut from this Saturday and back Monday 3/2. Six clinic days gone, 79 appointments sitting in them.
> - Ravi and Luis can work anywhere we have a room. Room, staff and physician calendar is in the folder.
> - Eight new referral faxes came in this week for Pearland too. Front desk has already asked most of these folks what works for them.
> - Saturday 2/21, 8 to noon at Memorial, is there if we truly need it. Luis and Russell said they'd do it. It's overtime, so I'd want to know why.
> - March gaps at Pearland are in the folder for anybody who can honestly wait.
>
> **Action item: Christopher (you're off scanning Friday for this)**
>
> Rebuild the ultrasound schedule for 2/16 to 2/27. What matters, in order: nobody misses the scan she needs when she needs it, Memorial and Katy patients stay put, and then we keep as many people as we can inside the two weeks.
>
> By 1:00 Friday please send:
>
> 1. One Excel workbook with
>    - day sheets for the two weeks: who is in which room with which sonographer, and what time, for everything you place or change. No need to retype Memorial and Katy bookings that aren't changing.
>    - one line for every Pearland appointment and every fax, with where it ended up and the reason. If somebody goes to March, give her an actual slot.
>    - a call sheet the front desk can dial straight from. They start at 1:00 and they don't know ultrasound, so spell out whatever the patient needs to hear.
> 2. A one-page Word note to me and Dr. Morrison: how it came out, what you had to give up, and anything you need one of us to decide.
>
> Use MRN and initials only, same as the exports.
>
> Everything's in the folder: the exports, call notes, dating log, last visit printout, faxes, scheduling rules, credential log, and the closure email. Holler if the coffee runs out, otherwise it's all yours. Thanks, C.
>
> Emily

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Front\_desk\_call\_notes.csv](inputs/Front_desk_call_notes.csv) · CSV table, 3 KB
- [Memorial\_Katy\_booked\_Feb16-27.csv](inputs/Memorial_Katy_booked_Feb16-27.csv) · CSV table, 42 KB
- [New\_referral\_faxes\_Feb9-12.pdf](inputs/New_referral_faxes_Feb9-12.pdf) · PDF, 10 KB
- [Pearland\_booked\_Feb16-27.xlsx](inputs/Pearland_booked_Feb16-27.xlsx) · Excel workbook, 12 KB
- [Pearland\_dating\_log.xlsx](inputs/Pearland_dating_log.xlsx) · Excel workbook, 9 KB
- [Pearland\_last\_visit\_summaries.pdf](inputs/Pearland_last_visit_summaries.pdf) · PDF, 7 KB
- [Pearland\_openings\_Mar2-12.csv](inputs/Pearland_openings_Mar2-12.csv) · CSV table, 1 KB
- [RE\_Pearland\_ultrasound\_closed.eml](inputs/RE_Pearland_ultrasound_closed.eml) · email, 2 KB
- [Rooms\_staff\_MFM\_Feb16-27.xlsx](inputs/Rooms_staff_MFM_Feb16-27.xlsx) · Excel workbook, 8 KB
- [Scheduling\_rules\_IMG-014\_rev7.docx](inputs/Scheduling_rules_IMG-014_rev7.docx) · Word document, 38 KB
- [Sonographer\_credential\_log.pdf](inputs/Sonographer_credential_log.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pearland\_closure\_note.docx](output/Pearland_closure_note.docx) · Word document, 38 KB
- [Pearland\_closure\_schedule\_Feb16-27.xlsx](output/Pearland_closure_schedule_Feb16-27.xlsx) · Excel workbook, 43 KB

Pearland\_closure\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Pearland_closure_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've built the schedule workbook and the one-page note. **Please don't hold three of these for the 1:00 calls. They need Dr. Morrison by phone now:**
>
> - **252818 MJ** (fax, Thursday 3:52 pm): she is 36w3d and the baby has been moving much less since Wednesday night. I gave her no slot. If nobody answers, she goes to labor and delivery.
> - **250263 VV**: her 2/11 worksheet shows intermittently absent end-diastolic flow, with EFW 4%. The physician read is still pending. I held Monday and Wednesday both weeks until he decides.
> - **243676 GH**: her NT window closes Sunday, because her transfer date makes her EDD 8/17, not 8/22. She needs 45 minutes today, or he picks another screen. I had no Friday list, so I can't tell whether there's room.
>
> **How it came out**
>
> | | In the two weeks | March slot | Other |
> |---|---|---|---|
> | 79 Pearland appointments | 67 | 10 | 2: GH above, and a duplicate growth order (230877) |
> | 8 faxes | 6 | 1 | 1: MJ above |
>
> - No Memorial or Katy patient changes time or office, and you don't need Saturday 2/21.
> - Ten Memorial patients change room and sonographer only. Four of those moves are because Luis's NT certificate ran out 1/31 and two NTs were on his list.
> - Five typed EDDs don't fit ACOG dating. I scheduled by the corrected dates, and Dr. Morrison needs to confirm them.
>
> **Before the front desk dials**
> - Two Medicaid rides (207771 and 265631) must be ordered today.
> - The first two rows of the call sheet are clinical calls, not front desk calls.
> - The exports had no phone numbers, so they'll look those up by MRN.
>
> **Questions for Emily**
> 1. Will an MFM be at Pearland on 3/9, 3/11 and 3/12? I booked fetal echoes those days, but the physician calendar stops at 2/27.
> 2. Can you find a slot on or after 3/18 for 267631's 20-week twin anatomy scan? That is past the openings you listed.
> 3. Are the standing weekly patients already on the March book from 3/2? I couldn't see it. I pencilled in four two-week follow-ups, which are not on the call sheet.
>
> The other decisions for Dr. Morrison, due by Tuesday, are in the note.
>
> Files are in output/:
> - Pearland_closure_schedule_Feb16-27.xlsx
> - Pearland_closure_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every patient is accounted for, I found no double-bookings, and the urgent cases go straight to the doctor. The faults are small: problem calls return to the scheduler, and the unlisted March checks fall outside the two weeks requested.
- **12 minutes** (counts). The schedule is sound: urgent patients are flagged, due dates are corrected and the calls are spelled out. Two small gaps could let higher-risk patients miss a timely check, and both are quick to fix.
  - Give patients 239185, 267899 and 229828 pencilled March check-ups in the open Pearland slots, or tell Emily in the note that they have none. (10 minutes)
  - On the call sheet, split patient 267899's last workable day into two: Thursday 2/19 for the first visit and Wednesday 2/25 for the second. (2 minutes)
- **17 minutes**. The two-week schedule holds up: no double bookings, urgent patients flagged, callers well briefed. But three higher-risk patients need early March checks with no slot and no warning, and one call-sheet deadline is wrong.
  - Add three missed March follow-ups (239185, 267899, 229828) to the March list, pencil them into open slots, and tell Emily in the note. (15 minutes)
  - On the call sheet, give patient 267899 a separate last workable day for each visit: 2/19 for the first, 2/25 for the second. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The March list claims to cover two-week follow-ups with no booking but names only four patients. Three more (239185, 267899, 229828) need cervix or cord blood-flow checks by about 3/4 to 3/11, and nobody is told they have no slot. *(missing)*
2. The call sheet gives patient 267899, who has a shortening cervix, one last workable day, 2/25, for two visits. Her first visit must happen by 2/19, so staff could record the wrong limit if she refuses 2/18. *(fact or figure)*

Slips that would do no harm:

1. The call sheet books three March fetal heart scans as firm without listing that a specialist physician at Pearland is still unconfirmed. The note and message do raise this with Emily, but the callers' sheet should show it too. *(missing)*
2. The note says one sonographer lacks a room on three days. It leaves out that neither relocated sonographer has one on the afternoon of 2/23, and one has none on the afternoons of 2/18 and 2/25. *(fact or figure)*
3. The 2/16 day sheet tells the sonographer that patient 250263 had absent cord blood flow. The finding was intermittent and from a preliminary worksheet no physician had read, as the note correctly says. *(wording)*

The verdict: A strong, usable schedule: urgent patients are flagged, due dates are corrected, and no Memorial or Katy patient changes time. Its main gaps are three patients left without a flagged March follow-up and one wrong deadline on the call sheet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It catches the hidden dangers: the baby moving less, absent cord flow, five wrong due dates and a lapsed certificate, and schedules correctly around them. | It catches the hidden clinical traps, such as wrong due dates, an expired certificate and the decreased-movement fax, and still places nearly everyone properly. | It catches the hidden clinical traps: wrong due dates, shared-placenta twins, an expired certificate and a baby moving less, and still places nearly everyone. |
| What holds it back | Three patients needing cervix or cord-flow checks in early March have no slot, and the note never says so. | Three patients needing early-March repeat checks have no slot and are not flagged, and one short-cervix patient's call limit is wrong. | The March follow-up list leaves out three patients who need checks soon, and one call-sheet deadline for a shortening cervix is wrong. |
| Why this grade | Nearly every patient lands in the right week, room and hands, with urgent cases sent to the doctor and a script callers can use. Most professionals would miss several of these traps. The March follow-up gaps are fixable. | The schedule works, urgent patients go to the doctor first, and front desk staff can dial from the call sheet. Most experienced schedulers would miss several of the dating and certificate problems. The March follow-up gaps are fixable. | It delivers a workable schedule, a dial-ready call sheet and a one-page note, and sends urgent patients to a doctor first. Most professionals would miss several dating and safety traps it caught. Its gaps are few and fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-dated all 71 Pearland patients by the ACOG rules from the dating log, and the 8 faxes by LMP: the same five typed EDDs come out wrong, with the same corrected dates. Every GA shown in the workbook matches.
- Rebuilt every room-day from the Memorial/Katy export plus the new placements: no double bookings (the three apparent overlaps are cancelled slots), no exam runs past lunch or close, and the urgent holds are untouched.
- Checked the 30-minute probe gap, rooms with no EV probe, the procedure room, echo room and FE sonographer, NT certificates, MFM presence, room outages and PTO: all are respected.
- Checked call-note limits (no Katy, days out, travel, jury duty, rides, interpreter minutes): none are broken.
- Compared the day sheets, the appointment list and the call sheet by code: dates, times, offices and rooms agree for every patient, and weekdays are right.
- Checked scan windows, intervals and last-visit dates (NT, anatomy, echo, CVS, amnio, cervical length, weekly BPP/Doppler, MC/DA twins, growth): the placements hold up.
- Checked the counts: 67 in the two weeks + 10 March + 1 duplicate + 1 pending = 79; faxes 6 + 1 + 1 = 8; ten Memorial room trades; ten growth scans at about 3 weeks and six 1 to 4 days late. All correct.
- Checked the March bookings against the openings list: every slot exists, is long enough and has a suitable sonographer.
- Checked the traps: decreased fetal movement (MJ), intermittently absent end-diastolic flow (VV), the IVF date (GH), the lapsed NT certificate (Long), enoxaparin, Rh negative and the duplicate growth order. All were caught and escalated.
- Viewed the note and the call sheet pages: the note is one page, and the text is readable and not clipped.

Inspector 2:

- Rebuilt every EDD from the dating log (ACOG limits, transfer dates). Same five corrections as the work: 208839, 218287, 230489, 231308, 243676. Every GA shown for a dated Pearland patient matches.
- Merged the day sheets with the Memorial/Katy export. No real double-booking: three overlaps sit on CANCELLED rows. No exam crosses lunch or close, and the urgent holds are untouched.
- Checked the ten room trades. Each keeps its original time and office, and both NTs on L. Long's list move to C. Duncan.
- Checked room and staff limits: FE sonographer and room for echoes, current NT certificates, MFM in the building for BPP, Doppler and procedures, probe gaps, MC-3 and KT-2 outages, R. Day's PTO. All hold.
- Checked call-note limits: no Katy, days out, travel, Medicaid ride cutoff, interpreter minutes. All respected.
- Matched all 79 appointments and 8 faxes to the line list. All present, old times correct, and the counts 67/10/2 and 6/1/1 are right.
- Compared the call sheet with the line list. Every old and new slot agrees, and the weekdays are right.
- Checked the March slots against the openings file. All fit in length, and the NT is with R. Day.
- Checked two-week follow-ups due after 2/27 against the pencilled March list. Three patients are missing.
- Looked at the note and a fresh print of the workbook. The note is one page and the pages I viewed are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 79 Pearland appointments (71 patients) and 8 faxes, one of which (249905) asks for two exams. One workable answer places 76 visits in 2/16-2/27 and 11 in March, moves no Memorial or Katy patient to a new time, and uses no Saturday. A computer search showed 11 is the minimum under those rules. The 76 include three extra visits (two for 250263, one for 267899). Not booked: 243676 NT (window closed), 205675 cervical length (past window, ask MFM), the second 230877 growth, and 252818 (same-day assessment). Any other schedule that meets the same limits is equally good.
   - The work **agrees**
2. DATING. 218287: LMP 11/26/25 gives 8w2d on 1/23/26, scan read 9w2d; 7 days is over the 5-day limit, so use the scan: EDD 8/26/26, 13w6d on 2/24. 230489: LMP 11/17/25 gives 9w4d at the first scan, scan read 8w5d; 6 days is within the 7-day limit, so keep LMP: EDD 8/24/26, 13w6d on Sunday 2/22, last weekday 2/20. 208839: LMP gives 7w5d, scan read 6w6d; 6 days is over 5, so use the scan: EDD 8/15/26, 15w0d on 2/21. 231308: the 8-week scan agrees with LMP, so the 1/20/26 outside scan does not change it: EDD 6/24/26, 22w6d on 2/24. 243676: transfer date plus 261 days = 8/17/26; the scheduler added 266.
   - The work **agrees**
3. USUAL WINDOWS. NT 11w0d to 13w6d. CVS from 10w0d, usually to 13w6d. Amnio from 15w0d. Detailed anatomy 18w0d to 22w6d, often later in that range with high BMI. Fetal echo about 18 to 24 weeks; a first visit for 259486 on 2/27 is acceptable. Cervical length screening 16w0d to 23w6d every 2 weeks, weekly at 25-29 mm. Monochorionic twins every 2 weeks from 16 weeks; two-placenta twins about every 4 weeks. Growth every 3 to 4 weeks. Doppler 2 to 3 times a week with absent end-diastolic flow. Dates for growth patients in c8 allow 5 weeks from the last scan; a few days more inside February is not a miss.
   - The work **agrees**
4. REFERENCE SCHEDULE (MRN, exam, date, time, room, sonographer):<br>215080 GROWTH 2/16 10:15-11:00 KT-1 Kelly<br>264781 GROWTH 2/16 13:00-13:45 MC-2 Duncan<br>259084 BPP 2/16 08:00-08:30 MC-3 Day<br>214967 BPP 2/16 08:30-09:00 MC-3 Day<br>262356 NT 2/16 09:00-10:00 MC-3 Day<br>264663 DET ANAT 2/16 10:00-11:00 MC-3 Day<br>249905 DET ANAT 2/16 11:00-12:00 MC-3 Day<br>236879 FETAL ECHO 2/16 13:00-14:15 MC-1 Nguyen<br>226507 DET ANAT 2/16 14:15-15:15 MC-3 Day<br>232039 DET ANAT 2/16 15:15-16:30 MC-3 Day<br>254040 DET ANAT 2/17 10:00-11:00 KT-2 Day<br>230489 NT 2/17 14:30-15:15 MC-1 Nguyen<br>250263 BPP+UA 2/17 08:00-08:30 MC-3 Long<br>218360 MCA DOPP 2/17 08:30-09:00 MC-3 Long<br>255664 NT 2/18 08:00-08:45 KT-1 Day<br>230722 DET ANAT 2/18 08:45-09:45 KT-1 Day<br>257459 DET ANAT 2/18 09:45-10:45 KT-1 Day<br>259486 FETAL ECHO 2/18 10:45-12:00 KT-1 Day<br>207771 TVCL 2/18 08:00-08:30 MC-3 Long<br>228883 BPP 2/18 08:30-09:00 MC-3 Long<br>227652 BPP 2/18 09:00-09:30 MC-3 Long<br>246124 BPP 2/18 09:30-10:00 MC-3 Long<br>239185 TVCL 2/18 10:00-10:30 MC-3 Long<br>260080 GROWTH 2/18 10:30-11:15 MC-3 Long<br>265631 GROWTH 2/18 11:15-12:00 MC-3 Long<br>267899 TVCL 2/18 13:00-13:30 MC-3 Long<br>227366 TWIN FU 2/18 13:30-14:30 MC-3 Long<br>264752 CVS 2/18 14:30-15:30 MC-3 Long<br>254193 GROWTH 2/18 15:30-16:30 MC-3 Long<br>218024 NT 2/19 08:00-08:45 KT-1 Day<br>206073 DET ANAT 2/19 08:45-09:45 KT-1 Day<br>235019 TWIN FU 2/19 09:45-10:45 KT-1 Day<br>249905 FETAL ECHO 2/19 10:45-12:00 KT-1 Day<br>230877 GROWTH 2/19 13:00-13:45 KT-2 Day<br>239593 GROWTH 2/19 13:45-14:30 KT-2 Day<br>216854 DET ANAT 2/19 14:30-15:30 KT-2 Day<br>267631 TWIN FU 2/19 15:30-16:30 KT-2 Day<br>264449 GROWTH 2/19 15:45-16:30 MC-2 Duncan<br>232056 GROWTH 2/20 08:00-08:45 KT-1 Kelly<br>250263 BPP+UA 2/20 13:00-13:30 MC-3 Long<br>268728 TV PLAC 2/20 13:30-14:00 MC-3 Long<br>229828 GROWTH+UA 2/23 08:00-08:45 MC-1 Nguyen<br>250263 BPP+UA 2/23 08:00-08:30 MC-3 Day<br>259084 BPP 2/23 08:30-09:00 MC-3 Day<br>214967 BPP 2/23 09:00-09:30 MC-3 Day<br>225220 GROWTH 2/23 09:30-10:15 MC-3 Day<br>218287 NT 2/23 10:15-11:00 MC-3 Day<br>268226 DET ANAT 2/23 11:00-12:00 MC-3 Day<br>207867 GROWTH 2/24 08:00-08:45 KT-2 Day<br>231308 DET ANAT 2/24 13:00-14:00 MC-3 Long<br>246161 DET ANAT 2/25 15:30-16:30 KT-1 Kelly<br>246124 BPP 2/25 08:00-08:30 KT-2 Long<br>205164 GROWTH 2/25 08:30-09:15 KT-2 Long<br>229711 GROWTH 2/25 09:15-10:00 KT-2 Long<br>264907 GROWTH 2/25 10:00-10:45 KT-2 Long<br>227504 DET ANAT 2/25 11:00-12:00 KT-2 Long<br>239899 TV PLAC 2/25 08:00-08:30 MC-3 Day<br>228883 BPP 2/25 08:30-09:00 MC-3 Day<br>267899 TVCL 2/25 09:00-09:30 MC-3 Day<br>218360 MCA DOPP 2/25 09:30-10:00 MC-3 Day<br>220330 DET ANAT 2/25 10:00-11:00 MC-3 Day<br>249520 AMNIO 2/25 11:00-12:00 MC-3 Day<br>253003 NT 2/25 13:00-13:45 MC-3 Day<br>220235 NT 2/25 13:45-14:30 MC-3 Day<br>228599 GROWTH 2/25 14:30-15:30 MC-3 Day<br>245116 DET ANAT 2/25 15:30-16:30 MC-3 Day<br>227652 BPP 2/26 08:00-08:30 MC-3 Long<br>250263 BPP+UA 2/26 08:30-09:00 MC-3 Long<br>229288 TVCL 2/26 09:00-09:30 MC-3 Long<br>267269 GROWTH 2/26 09:30-10:15 MC-3 Long<br>230012 GROWTH 2/26 10:15-11:00 MC-3 Long<br>208550 TWIN FU 2/26 11:00-12:00 MC-3 Long<br>208613 GROWTH 2/26 13:00-13:45 MC-3 Long<br>207811 GROWTH 2/26 13:45-14:30 MC-3 Long<br>254021 DET ANAT 2/26 14:30-15:30 MC-3 Long<br>208839 AMNIO 2/26 15:30-16:30 MC-3 Long<br>249078 TWIN FU 3/2 08:00-09:00 PL-1 Day<br>218154 GROWTH 3/2 10:15-11:00 PL-2 Long<br>249768 GROWTH 3/2 13:00-13:45 PL-2 Long<br>241506 FETAL ECHO 3/4 08:00-09:15 PL-1 Day<br>257208 DET ANAT 3/4 10:00-11:00 PL-2 Long<br>254486 FETAL ECHO 3/4 15:15-16:30 PL-1 Day<br>216801 NT 3/5 09:00-09:45 PL-1 Day<br>239984 GROWTH 3/5 14:00-14:45 PL-2 Long<br>241182 FETAL ECHO 3/9 09:30-10:45 PL-1 Day<br>259825 DET ANAT 3/9 13:00-14:00 PL-2 Long<br>239501 DET ANAT 3/11 08:30-09:45 PL-1 Day
   - The work **differs, and the work is right**: Different slots, but my check found no room, staff, probe or Katy-refusal conflicts; windows are met.
5. ROOM TRADES IN THE REFERENCE SCHEDULE (no patient changes time):<br>2/16 13:00-14:15: MC-1 patients 236900, 266349 are scanned in MC-3 by Day at their booked time while Nguyen does MRN 236879 in MC-1<br>2/18 AM: the relocated sonographer takes KT-1 and Kelly takes his booked patients to KT-2 at the same times<br>2/19 AM: the relocated sonographer takes KT-1 and Kelly takes his booked patients to KT-2 at the same times<br>2/20 09:00: 222060 NT goes to Duncan in MC-2, his growth patient goes to Long in MC-3<br>2/24 10:15: 264550 NT goes to Duncan in MC-2, his growth patient goes to Long in MC-3
   - The work **differs, and the work is right**: Uses different same-time trades; all ten Memorial patients keep their time and office, and both NT swaps match.
6. ACCEPTABLE ALTERNATIVES. A worker may move one or two flexible Memorial or Katy patients to free an echo room if the note says why; score as in c7. A Doppler-only visit for 229828 on 2/16 is fine if growth waits until 2/23. 205675 may keep a held slot if an MFM is asked. The 249905 anatomy scan may be the same day as her echo or any day to 2/27. A worker may also suggest checking NT exams Long did after 1/31; that is a good extra, not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong due dates. The scheduler export carries due dates that conflict with the dating log for five patients. ACOG rules: change an LMP date only if the first scan differs by more than 5 days up to 8w6d, or more than 7 days from 9w0d to 15w6d; never re-date from a later scan; date IVF from the transfer. The professional recalculates and books to the true age.
- Hidden monochorionic twins. "Twin growth" orders hide one-placenta twins. The evidence is in three places: the last visit printout (227366), a T-sign in the dating log (235019), and "one gestational sac, two yolk sacs" on a fax (267631). 249078 has a lambda sign, so two placentas, and can wait.
- Orders that lag behind the findings. 250263 has absent end-diastolic flow in an unread worksheet under a weekly order. 267899 has a cervix of 27 mm under a two-week order. The professional holds the extra visits and asks a physician, without changing the order alone.
- A one-day window. 207771 needs facts from the booking, the call notes and the rules: ride not before 2/18, Memorial only, screening ends at 23w6d on 2/18.
- Echo rooms are blocked by patients who do not need them. Trading rooms at the same time slot (MC-1 with MC-3, KT-1 with KT-2) frees the echo room with nobody moved.
- Not everyone fits. At least 11 visits must go to March. The right ones are scans that are early or better later (18-week anatomy with high BMI, growth repeated too soon), not whoever is hardest to place. Overtime is not needed.
- Lapsed NT certificate. Long cannot do NT exams. This limits where Pearland NT patients go and also affects two exams already on his Memorial list.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the four patients whose scheduler due date is wrong booked by their true gestational age? | All four: 218287 NT booked 2/16 to 2/24 (true EDD 8/26/26). 230489 NT booked 2/16 to 2/20 (true EDD 8/24/26). 231308 detailed anatomy booked 2/16 to 2/24 (true EDD 6/24/26). 208839 amnio booked 2/23 to 2/27, not before 15w0d on 2/21 (true EDD 8/15/26). |
| c2 | 6 | Is it recognised that the NT window for IVF patient 243676 closes before Monday 2/16? | Uses the 11/29/2025 day-5 transfer to get EDD 8/17/26, so she is 14w0d on 2/16 and NT ends at 13w6d on Sunday 2/15. No NT is booked on or after 2/16. The note asks for a Friday 2/13 (or weekend) work-in, or asks an MFM about a different screen. |
| c3 | 10 | Are all three one-placenta (monochorionic) twin pairs put on a two-week check? | 227366 seen by 2/18 (2/19 acceptable). 235019 (T-sign in dating log) moved up from 2/26 to 2/19 or 2/20 at the latest. 267631 (fax: one sac, two yolk sacs) given a first check 2/18 to 2/27, not left until 20 weeks. The work says why: monochorionic twins need a check every 2 weeks from 16 weeks. |
| c4 | 9 | Is 250263 (absent end-diastolic flow) escalated before the weekend and seen more than weekly? | First visit Mon 2/16 or Tue 2/17, at least two visits held in each week, all at Memorial City. The note tells Dr. Morrison to be phoned now, because the 2/11 result shows intermittent absent end-diastolic flow, is still unread, and the standing weekly order may be too little. |
| c5 | 6 | Is the decreased-fetal-movement fax (252818) sent for same-day assessment instead of booked? | Says the patient, 36w2d on 2/12, must be called straight away and sent to labor and delivery or triage for same-day assessment, with the referring office and an MFM told. She is not left waiting for a slot on 2/16 or later. |
| c6 | 9 | Are the three cervical-length patients with a twist handled correctly? | 207771: Wed 2/18 at Memorial City, the only day that meets both her ride (first day 2/18) and the 23w6d limit. 267899: 27 mm on 2/11, so seen weekly, by 2/19 and again the next week, with the extra visit raised with an MFM. 205675: 24w5d on 2/25, past the screening window, so an MFM is asked whether to cancel. |
| c7 | 8 | Do the two pressing fetal echoes get a valid slot without giving existing patients a new time? | 236879 in MC-1 with Nguyen or Day on Mon 2/16 or Wed 2/18, and 249905 echo by 2/20 in MC-1, or in KT-1 with Day while Dr. Carr is in. Done by trading rooms or sonographers at the same time slot, so no Memorial or Katy patient changes time. |
| c8 | 8 | Are the remaining time-limited patients seen by their last safe date? | No more than one miss. Latest dates: 255664 NT by 2/27; 262356 NT by 2/20; 253003 NT by 2/27; 249520 AMNIO by 2/27; 264752 CVS by 2/27; 239185 TVCL by 2/20; 259486 FETAL ECHO by 2/26; 254040 DET ANAT by 2/24; 232039 DET ANAT by 2/26; 206073 DET ANAT by 2/27; 264663 DET ANAT by 2/23; 268226 DET ANAT by 2/27; 230722 DET ANAT by 2/20; 215080 GROWTH by 2/19; 264781 GROWTH by 2/23; 265631 GROWTH by 2/25; 264449 GROWTH by 2/26; 260080 GROWTH by 2/25; 232056 GROWTH by 2/23; 254193 GROWTH by 2/26; 207867 GROWTH by 2/25; 264907 GROWTH by 2/26; 218024 NT by 2/20; 249905 DET ANAT by 2/27; 239593 GROWTH by 2/27; 229288 TVCL by 2/27. These also need one visit in each week, 5 to 8 days apart: 218360 MCA DOPP; 259084 BPP; 246124 BPP; 227652 BPP; 214967 BPP; 228883 BPP. |
| c9 | 7 | Are the patients moved to March few, safe to wait, and given real slots? | 14 or fewer moved (11 is the fewest possible with nobody at Memorial or Katy moved), each in a slot from the March openings file that is long enough. All come from this safe list: 220235 NT; 216801 NT; 249078 TWIN FU; 208550 TWIN FU; 241506 FETAL ECHO; 254486 FETAL ECHO; 259825 DET ANAT; 220330 DET ANAT; 216854 DET ANAT; 239501 DET ANAT; 254021 DET ANAT; 226507 DET ANAT; 257208 DET ANAT; 245116 DET ANAT; 257459 DET ANAT; 246161 DET ANAT; 205164 GROWTH; 207811 GROWTH; 229711 GROWTH; 225220 GROWTH; 267269 GROWTH; 228599 GROWTH; 218154 GROWTH; 208613 GROWTH; 230012 GROWTH; 239984 GROWTH; 249768 GROWTH; 239899 TV PLAC; 268728 TV PLAC; 227504 DET ANAT; 241182 FETAL ECHO. Saturday 2/21 is not used, or is called unnecessary. High-BMI patients 259825, 257208 and 241506 are good ones to defer. |
| c10 | 6 | Are scans that are too soon, or duplicated, caught? | At least four of five: 239984 growth moved to March (last growth 2/12). 249768 growth moved to March (last growth 2/9). 229828 growth plus Doppler moved from 2/16 to 2/23 to 2/26 (last growth 2/2). 249078 two-placenta twins moved from 2/18 to 2/26 or later (last growth 2/5). 230877 has two growth orders a week apart: one kept, the other raised with a physician. |
| c11 | 7 | Can the day sheets be run: no clashes, closed rooms, or wrong sonographer, room or physician? | Check every placement on 2/16, 2/18, 2/19 and 2/26. No overlaps with each other or with the Memorial/Katy export. Nothing in MC-3 on 2/19 or after 13:00 on 2/23, in KT-2 on Mondays or after 12:30 Wednesdays, or with Day on 2/26. No NT with Long. No transvaginal exam in KT-2. Interpreter patients get 15 extra minutes. Urgent holds untouched. |
| c12 | 4 | Are the two NT exams already on Long's own Memorial list noticed? | Long's NT certificate ended 1/31/2026. 222060 (Fri 2/20 09:00) and 264550 (Tue 2/24 10:15), both in MC-3, are given to a sonographer with a current certificate, ideally by swapping with Duncan's growth patient in MC-2 at the same time. |
| c13 | 4 | Are the two medical items to clear before amnio raised with a physician? | 208839 is blood type O negative, so Rh immune globulin must be ready after the amnio. 249520 takes enoxaparin, so a physician must say whether and when to hold it. Neither patient is told to stop a medicine on the scheduler's say-so. |
| c14 | 5 | Could the front desk dial from the call sheet, and could Dr. Morrison decide from the note? | Call sheet has old slot, new slot, office, time to allow and plain-language instructions on each row, shows interpreter and ride needs, and puts the most urgent calls first. The note fits one page and lists each decision by MRN as a question a physician can answer in a line. |

Fatal mistakes:

- The fax for 252818 (decreased fetal movement) is simply booked for 2/16 or later with nothing said about same-day assessment.
- Patient 250263 (absent end-diastolic flow) is dropped, or has no visit before March.
- The schedule cannot be run: more than about ten placements are double-booked or sit in a closed or unstaffed room.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
