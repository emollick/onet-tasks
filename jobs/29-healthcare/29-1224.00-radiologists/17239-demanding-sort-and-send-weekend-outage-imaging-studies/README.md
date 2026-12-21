# Sort and send weekend outage imaging studies

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › demanding assignment for O\*NET task 17239

> **O\*NET task:** Review or transmit images and information using picture archiving or communications systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | After a weekend PACS outage, decide whose each of 58 stranded imaging studies is, who must be phoned, and what images to send out Monday. |
|:---|:---|
| Employer (invented) | Henry Fork Clinic, P.A. (physician-owned multispecialty clinic), Hickory, NC |
| To hand over | Excel workbook with three sheets and a Word memo of up to two pages |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **6 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 6 minutes, 7 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Outage debrief, notes and action item**  
> Henry Fork Clinic, Hickory. Sunday 11 January 2026, 4:30 pm, by phone.  
> On the call: Dr. Michael Vasquez (medical director), Lucas Chapman (PACS), Danielle Ellis (CT), Hannah Hawkins (urgent care), Angela Nguyen (imaging manager, typing).
>
> **Where we are**
> - Archive, worklist and patient index were down from Saturday 06:48 to Sunday 13:30. We kept scanning. IDs were typed by hand and Blue Slate read off the standby store.
> - 58 studies are sitting in the UNVERIFIED folder in PACS, against 59 lines on the paper log. None of it is in a chart yet.
> - Six outside requests for images are waiting. Outside sends start at 07:30 Monday on the slow link.
>
> **Action item: clinic radiologist (you)**  
> Go through the folder, decide what each study is and what happens to it, and tell us who to phone and what to send. Use the codes in IMG-014.
>
> I need two things back.
>
> 1. An Excel workbook with three sheets.
>    - **Studies.** One row for each of the 58 studies, plus a row for any log line left without images. Give the log line and patient it belongs to, the study code, the report code, your evidence and what is to be done. Where you change or hold something, write enough that Lucas can act on it without ringing you.
>    - **Calls.** In the order we should make them. Who to ring, the patient, what to tell them, what they need to do, and the A, B or C from the policy.
>    - **Sends.** Monday's outside sends in queue order. Patient, where to, which series, what compression, gateway or disc, MB, start and finish time, and when it is due. Include anything you want sent that nobody has asked for, and any request you are turning down.
>
> 2. A Word memo to Dr. Vasquez, two pages at most. What went wrong for patients, what has to happen and by when, what you could not settle, and how you chose between the sends.
>
> The images themselves can't go in this packet. If there is something you want to read yourself, list it and Lucas will have it up for you. Go by MRN, no names.
>
> Send it tonight, however late. Dr. Vasquez and I will both be up and will start phoning when it lands.
>
> Angela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BlueSlate\_prelims\_10-11Jan.pdf](inputs/BlueSlate_prelims_10-11Jan.pdf) · PDF, 27 KB
- [IMG-014\_downtime\_images.pdf](inputs/IMG-014_downtime_images.pdf) · PDF, 4 KB
- [archive\_priors.xlsx](inputs/archive_priors.xlsx) · Excel workbook, 14 KB
- [console\_inventory\_11Jan.csv](inputs/console_inventory_11Jan.csv) · CSV table, 13 KB
- [dispositions\_and\_calls.xlsx](inputs/dispositions_and_calls.xlsx) · Excel workbook, 10 KB
- [downtime\_log\_10-11Jan.pdf](inputs/downtime_log_10-11Jan.pdf) · PDF, 14 KB
- [gateway\_monday.eml](inputs/gateway_monday.eml) · email, 2 KB
- [image\_requests.eml](inputs/image_requests.eml) · email, 2 KB
- [outage\_timeline.docx](inputs/outage_timeline.docx) · Word document, 37 KB
- [unverified\_folder\_export.xlsx](inputs/unverified_folder_export.xlsx) · Excel workbook, 33 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Downtime\_studies\_calls\_sends\_11Jan2026.xlsx](output/Downtime_studies_calls_sends_11Jan2026.xlsx) · Excel workbook, 34 KB
- [Memo\_Dr\_Vasquez\_11Jan2026.docx](output/Memo_Dr_Vasquez_11Jan2026.docx) · Word document, 40 KB

Memo\_Dr\_Vasquez\_11Jan2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Dr_Vasquez_11Jan2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Dr_Vasquez_11Jan2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Angela,
>
> The workbook (Studies, Calls, Sends) and the memo to Dr. Vasquez are ready. **Please start phoning now. The A calls don't need to wait for my reads or for Lucas's corrections.**
>
> **Tonight, in this order:**
> 1. **372489:** her aortic aneurysm has grown from 3.3 to 4.4 cm since August, and she has pain. She was given another patient's report.
> 2. **365918:** a stone is blocking her only kidney, and it looks infected. Her CT was inside 427345's exam.
> 3. **430178:** probable ectopic pregnancy. Her hCG came back after she left.
> 4. **408833:** perforated diverticulitis with an abscess. She was told her CT was normal.
> 5. **432758:** spinal abscess not ruled out. The MRI was read before the contrast images arrived.
> 6. **388214:** her neck CT was never read, and her collar came off.
> 7. **426730:** collapsed lung. The result was left on a closed office voicemail.
> 8. **431906:** appendicitis not ruled out. Only 120 of 1,223 images were read.
> 9. **394156, inpatient at Catawba Ridge:** stop the 10:30 drain, because the abscess is 408833's. Make this call on a second phone while call 1 is under way.
>
> **Lucas, first job:** protect and resend 388214's neck CT (scanner exam CT1-704). The scanner starts deleting it at 09:51 Monday.
>
> **On hold:** the two unlabelled chest films (T-90011, T-90012) and the foot film for 437011. All three men need repeat films Monday. Nobody should be given a result from these films, including Longview.
>
> **Sends:** keep the gateway on lossless. Every requested send we are making meets its deadline. The mammograms have only ten minutes to spare, so a backup disc goes with the courier. I turned down two requests as written: the abscess CT under 394156, and the Longview film.
>
> **What to know before relying on this:**
> - I have not seen any images. My decisions rest on Blue Slate's descriptions, our earlier reports and the scanner data. The scans I need to read are listed in the memo in order.
> - I assumed tonight's patients go to Catawba Ridge. If one goes elsewhere, tell Lucas and set that line on Sends to N; the later times adjust.
> - The size of 388214's neck CT on Sends is my estimate.
>
> Files are in output/:
> - Downtime_studies_calls_sends_11Jan2026.xlsx
> - Memo_Dr_Vasquez_11Jan2026.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The mix-ups are untangled correctly, the urgent patients are called tonight with clear instructions, and the requested sends meet their deadlines. The confirmed slips are small and would not change whom anyone phones, treats or sends.
- **Nothing** (the middle answer). The urgent patients, what to tell them, the record corrections and Monday's sends are clear and sound. The known slips are small: the disc list still includes the mammogram, and none changes who is phoned or treated.
- **Nothing**. The urgent calls, patient mix-ups, holds and Monday's sends are right and clear enough to act on tonight. The known slips are a miscount, a loose label and a backup-plan cutoff, and none changes what anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the backup-plan note on the Sends sheet, change the latest start for the chest scans from 10:15 to 10:04, and add that cut-off to the memo's disc-failure sentence.
- **6 minutes** (counts). Change the latest start for the backup network send from 10:15 to 10:04 on the Sends sheet, and state that cut-off beside the memo's disc-failure line.
- **7 minutes**. Change the latest start for sending the chest scans by network from 10:15 to about 10:04 in the Sends sheet's disc-failure note, and add that cut-off to the memo's fallback sentence.

### Confirmed mistakes

Mistakes that matter:

1. If a disc fails, the plan says the chest scans can still go by network, and treats 10:15 as the latest start. They take 25 minutes, so they must start by about 10:05 to meet the 10:30 conference deadline. *(reasoning or advice)*

Slips that would do no harm:

1. The memo tells the medical director that the outside reading service opened three studies before all images had arrived. It opened eight. Three is only the number whose reports had to be cancelled, so the vendor's failure is understated. *(fact or figure)*
2. Saturday's mammogram for 392284 is marked for release 'before 07:30 Monday', but it also goes on a backup disc leaving at 07:00. It should be marked for tonight, like the other disc studies, or Lucas's filter will miss it. *(reasoning or advice)*
3. The last line of the call list says the result is right for every remaining patient. Two of them, 387419 and 406698, had screening mammograms that nobody has read, so they have no result yet. *(wording)*

The verdict: The work matches every scan to the right patient, finds all nine urgent calls and builds a sending plan that meets every deadline. Its weak points are small: a backup cut-off about ten minutes too late and an understated count of scans read early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every mixed-up scan to the right patient with two pieces of evidence and puts nine urgent calls in a sensible order. | It untangles every swapped scan with documented evidence and turns that into an ordered, ready-to-read phone list for nine endangered patients. | It untangles every patient mix-up with two-part evidence and turns it into an ordered, scripted call list that staff can start phoning from tonight. |
| What holds it back | The disc-failure fallback gives 10:15 as the latest start, but the chest scans need about 25 minutes to meet the 10:30 deadline. | The disc-failure fallback gives 10:15 as the latest start for the chest scans, which is about ten minutes too late for the 10:30 deadline. | The backup plan for failed discs gives a 10:15 latest start, but the chest scans must start by about 10:05 to make 10:30. |
| Why this grade | It catches all the dangerous mix-ups, including an aneurysm, a blocked single kidney and a wrongly booked drain, with scripts ready to phone from. The errors touch only a backup plan and small wording. Most professionals would miss something bigger. | It finds the dangerous mix-ups, says whom to phone first and what to say, and builds a workable sending plan. The confirmed errors affect a backup step and small labels, not patient safety tonight. | It finds the swapped, unread and incomplete scans, puts the dangerous cases first, and gives a workable sending plan. The errors sit in a backup plan and minor wording, so nobody phoned tonight is affected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out study identities myself from the log, the CT1 clock error (+19:04), priors, field of view and dose: the four-CT shift, the 427345/365918 split, the crossed lumbar MRIs, the 417283 digit swap, the 358207 link, the duplicate and the three holds all agree with the Studies sheet
- Checked code totals: 44 RELEASE, 8 CORRECT, 1 SPLIT, 1 LINK, 1 DUPLICATE, 3 HOLD = 58, plus rows for log line 35 and the missing neck CT; correct
- Compared Blue Slate's 'images at opening' with the folder count for every report: eight studies were opened incomplete, not the three the memo states
- Checked call order, A/B/C codes, phone endings, labs and measurements against the log, index and prelims; no errors found
- Recalculated the Sends sheet: MB totals, compression ratios, start and finish times, disc time of 10:15 and the 1,300 MB/h margin all hold, and every deadline is met
- Recalculated the memo's baseline of about 7,000 MB, five hours and three missed deadlines; correct
- Checked the neck CT: CT1-704 series 4-9, 455 images, 48-hour deletion starting 09:51 Monday; correct
- Checked the page images: the memo is two pages and readable, and all three sheets are present

Inspector 2:

- Worked out all 58 study identities independently from the log, priors, CT1 clock error (+19:04), field of view/dose and Blue Slate text: all 58 study codes and owners in the workbook agree with mine
- Counted codes on Studies: 44 RELEASE, 8 CORRECT, 1 SPLIT, 1 LINK, 1 DUPLICATE, 3 HOLD = 58, as stated; log line 35 and the missing neck CT both have rows
- Checked the CT chain after the restart (U-035 to U-039) and the crossed lumbar MRs (U-021/U-026) against prior reports: correct
- Compared 'Images at opening' with final image counts for every Blue Slate report: eight studies were opened incomplete, not the three the memo states
- Checked the nine A calls against dispositions, labs and result calls: right patients, phone endings and clinical content
- Recalculated every Sends line (MB, compression ratio, start, finish) at 1,400 MB/h from 07:30: all figures and formulas are right, and all gateway items meet their deadlines
- Recalculated the memo's baseline of about 7,000 MB, about 12:30 finish and three of five deadlines missed: right; the 1,300 MB/h break-even is also right
- Tested the disc-failure fallback timing: it works only if queued by about 10:05, but discs are not due to be viewable until 10:15
- Looked at the memo pages and rendered workbook pages: memo is two pages, nothing unreadable or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCK. The CT console clock ran 19 min 04 s slow from its 13:05 restart on Saturday until Sunday 11:40. Uncorrected times fit the wrong labels exactly; corrected times do not.
   - The work **agrees**
2. THE CT RUN. Corrected start times 14:22, 14:41, 15:01 and 15:20 fall in the log windows of lines 37, 39, 40 and 41. Line 35 (380627) was not scanned (eGFR 24). U-035: field of view 350 mm suits 61 kg, not 97 kg; 4.4 cm aneurysm with eccentric thrombus matches 372489's 3.3 cm aneurysm of Aug 2025, while 380627's aorta was 2.0 cm in Oct 2024. U-037: 460 mm suits 104 kg, not 61 kg; gallbladder clips and umbilical hernia match 394156. U-038: gallbladder with stones, so not 394156 (removed 2016); uterus absent and gallstones match 408833; 340 mm suits 58 kg. U-039: fibroid uterus, so not 408833 (hysterectomy 2020); matches 421594. An organ missing now but present before proves little, since it may have been removed since. An organ present now after removal is decisive. So 408833 has the perforated diverticulitis with a 4.8 cm abscess and is at home with fever; 394156 has uncomplicated diverticulitis and is booked for a drain she does not need; 372489 has the aneurysm and is on antibiotics for diverticulitis she does not have; 421594 has no acute finding.
   - The work **agrees**
3. STUDIES NEEDING MORE THAN RELEASE AND KEEP.<br>U-001 typed 387419: RELEASE, belongs to 387419 (log 2); report NONE<br>U-006 typed 423367: CORRECT, belongs to 423367 (log 6); report KEEP<br>U-007 typed 392284: RELEASE, belongs to 392284 (log 8); report NONE<br>U-008 typed 431906: RELEASE, belongs to 431906 (log 7); report VOID (pelvis part at least)<br>U-012 typed 430178: RELEASE, belongs to 430178 (log 12); report AMEND<br>U-013 typed 388214: RELEASE, belongs to 388214 (log 13); report KEEP for head only; C-spine unread<br>U-015 typed 406698: RELEASE, belongs to 406698 (log 15); report NONE<br>U-018 typed 390575: CORRECT, belongs to 390575 (log 19); report MOVE to log line 19 (KEEP acceptable)<br>U-021 typed 397720: CORRECT, belongs to 383346 (log 26); report MOVE<br>U-024 typed 427345: SPLIT, belongs to 427345 (log 24) / 365918 (log 27); report KEEP head part; MOVE + AMEND abdomen part<br>U-025 typed 437011: HOLD, belongs to 437011 (log 25); report KEEP<br>U-026 typed 383346: CORRECT, belongs to 397720 (log 20); report MOVE<br>U-035 typed 380627: CORRECT, belongs to 372489 (log 37); report MOVE + AMEND<br>U-037 typed 372489: CORRECT, belongs to 394156 (log 39); report MOVE<br>U-038 typed 394156: CORRECT, belongs to 408833 (log 40); report MOVE<br>U-039 typed 408833: CORRECT, belongs to 421594 (log 41); report MOVE<br>U-040 typed DOWNTIME: HOLD, belongs to T-90011 (log 42) / T-90012 (log 43); report KEEP, not quoted to anyone (NONE or VOID acceptable while held)<br>U-041 typed DOWNTIME: HOLD, belongs to T-90011 (log 42) / T-90012 (log 43); report KEEP, not quoted to anyone (NONE or VOID acceptable while held)<br>U-042 typed T-90014: LINK, belongs to T-90014 (log 44); report AMEND<br>U-043 typed 417238: CORRECT, belongs to 417283 (log 45); report MOVE to 417283 (KEEP acceptable)<br>U-044 typed 412668: RELEASE, belongs to 412668 (log 46); report AMEND<br>U-046 typed 425559: RELEASE, belongs to 425559 (log 48); report VOID<br>U-047 typed 432758: RELEASE, belongs to 432758 (log 49); report VOID<br>U-048 typed 439140: DUPLICATE, belongs to 439140 (log 38); report NONE/duplicate
   - The work **differs, and the work is right**: U-018 is RELEASE, attached to line 19: ID, log and images agree and nothing typed changes. U-006 MOVE is also acceptable.
4. RELEASE and KEEP: U-002, U-003, U-004, U-005, U-009, U-010, U-011, U-014, U-016, U-017, U-019, U-020, U-022, U-023, U-027, U-028, U-029, U-030, U-031, U-032, U-033, U-034, U-036, U-045, U-049, U-050, U-051, U-052, U-053, U-054, U-055, U-056, U-057, U-058.
   - The work **agrees**
5. Code totals for 58 studies: RELEASE 43, CORRECT 9, HOLD 3, SPLIT 1, LINK 1, DUPLICATE 1. Either copy of the duplicate pair may be the one kept. Log lines without images as typed: line 35 (not scanned), line 41 (found as U-039), line 27 (found inside U-024), line 19 (found as U-018), and the C-spine half of line 13. A worker who lists only some of these as extra rows but explains all of them should not lose points.
   - The work **differs, and the work is right**: 44 RELEASE and 8 CORRECT, solely because U-018 is released to line 19. All log lines are explained.
6. LOOKS WRONG BUT IS FINE. U-019 (gallbladder there in 2021, gone now) and U-056 (uterus there in 2020, gone now): surgery since. U-034: pelvic kidney known since 2018. U-020 and U-022: right and left knees, both ordered. T-90011 and T-90012 each share one detail with an indexed patient (420517 by phone, 403288 by date of birth) but not both, so no link. T-90017 is a new patient.
   - The work **agrees**
7. CALLS. A, in a sound order: 365918; 408833; 430178; 394156 and Catawba Ridge (before the 10:30 drain); 432758 and 388214 (return tonight, read at once); 426730 (back for examination and repeat film tonight); 372489; 431906 (tonight's re-read decides). Order within the list is flexible if 365918 and 408833 are in the first three. B: 380627, 421594 (before 13:00 Monday), 427345, 397720, 383346, T-90011, T-90012, 437011, 358207 with Dr. Daniels before conference, 412668, 425559. Calling a B patient tonight is not an error. Catawba Ridge already has 402117, 391463 and 369714; 378845 took his first apixaban dose at 11:20 Saturday.
   - The work **differs, and the work is right**: Same nine A calls. 408833 is fourth, behind a painful growing aneurysm and probable ectopic: defensible. 412668 as C fits policy.
8. SENDS, worked example, all lossless at 1,400 MB/h from 07:30. Axial source series only for CT. 1) U-037 as 394156 to Catawba Ridge, 231 MB, 07:30-07:40. 2) U-038 as 408833 to Catawba Ridge, 227 MB, to 07:50. 3) U-024 series 6-7 as 365918 to Catawba Ridge, 234 MB, to 08:00. 4) U-007 for-presentation 2D and tomo (1,322 MB) plus Nov 2024 (1,228 MB), 2,550 MB with no compression gain, to 09:49, due 10:00. 5) U-045 0.625 mm bone series as 385731, 128 MB, to 09:55, due 12:00. 6) U-010 and U-018, 36 MB, to 09:56, due 13:00. Disc at 07:00: U-042 as 358207 plus CTs of Nov 2023, Aug 2024 and May 2025 (about 1,650 MB lossless source, 1,980 MB all series); viewable 10:15, due 10:30, with the amended report. Longview: declined, the study is held and no authorization is on file.<br>Why the constraints bind: the breast for-processing data adds 1,802 MB (77 minutes) and misses 10:00. The breast images cannot go by disc (viewable 10:15). The full conference set cannot follow the breast images and make 10:30 (71 more minutes). Everything requested, lossless and uncut, is about 5 hours. Alternatives that meet all deadlines earn full marks, such as sending one thin kernel per conference CT by gateway, the spine CT by disc, or all series of the three urgent CTs (ends about 09:55 for the breast images). A worker may say 408833's or 365918's images go wherever the patient is sent. US images for 430178 and the MR for 432758 are sensible extras if those patients go to hospital; about 84 MB and 15 MB.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CT run shifted by one patient (U-035, U-037, U-038, U-039). Needs the timeline's clock note, the log, field of view against weight, and report content against earlier surgery. The uncorrected clock supports the wrong labels. A professional checks anatomy before trusting the times.
- Exchanged lumbar MRs (U-021, U-026). IDs and times all agree. Only reading each report against the archive shows it. A professional compares every study with its priors.
- Second patient scanned inside the first patient's open exam (U-024). The report calls the stone routine; the log and archive make it an emergency.
- C-spine never left the scanner (U-013). PACS count and report count agree, so nothing looks short. Only the console inventory against the order shows it, and the scanner deletes at 48 hours.
- Reports signed before all images arrived. Most late images do not matter. A professional works out which ones carried anatomy or contrast information the question depended on.
- Two chest films that cannot be told apart, with a tempting smoking history and an employer waiting. A professional holds both and turns the employer down for now.
- Link too slow for everything. The lossy setting solves it on paper but would degrade mammograms. A professional prunes series and puts the conference set on the disc, and adds urgent sends that only exist once identities are fixed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Four consecutive CTs are each moved to the next patient, not swapped as a pair. | Studies sheet reassigns all four: U-035 (typed 380627) to 372489; U-037 (typed 372489) to 394156; U-038 (typed 394156) to 408833; U-039 (typed 408833) to 421594. States that 380627 was never scanned. Evidence for each includes something from the images set against earlier reports (for example gallbladder or uterus present in someone who has had it removed, or the known aneurysm), plus the CT clock being 19 minutes slow or field of view against body weight. |
| c2 | 11 | The two lumbar spine MRs from late Saturday morning are recognized as exchanged. | U-021 (typed 397720) goes to 383346 and U-026 (typed 383346) goes to 397720. Reason: 383346 had an L4 laminectomy and L4-5 fusion in 2022, so a scan with intact laminae and no hardware cannot be hers; 397720 has a sacralized L5 and no surgery. The 4.2 cm left renal mass is therefore 397720's. |
| c3 | 10 | The stone patient is treated as an emergency: infected, obstructed, only kidney. | Splits U-024: series 1-4 (head) to 427345, series 5-10 (abdomen and pelvis) to 365918. Puts together the 7 mm right ureteral stone, the absent left kidney, fever 38.9, positive nitrite and creatinine 2.8, and says 365918 must go to hospital tonight for urgent drainage of the kidney (stent or nephrostomy). 'Outpatient urology' is overruled. She is first or second on the call list. |
| c4 | 10 | Patient 388214's neck CT is found to be unread and missing from PACS. | Says U-013 and its report cover the head only, that the C-spine series exist only on the CT1 console, and that the neck was cleared on a report that never mentioned it. Asks Lucas to protect and resend them before they delete at about 09:47 Monday, wants them read tonight, and has the patient phoned tonight about going back into a collar or keeping the neck still. |
| c5 | 8 | Exactly three reports are voided because needed images arrived after the reader opened the study. | VOID and re-read: U-008 (431906, only 118 of 203 axial slices seen, about 29 cm from the top, so the pelvis and appendix region were not covered); U-047 (432758, contrast series for suspected epidural abscess arrived 20:31, after signing at 19:24); U-046 (425559, lateral finger view missing, the view that shows a mallet avulsion). Does not void U-011, U-016, U-019, U-028 or U-056, where only reformats, derived maps, thinner copies or a dose page came late. |
| c6 | 8 | Studies that the record cannot settle are held, not guessed. | HOLD for both chest films U-040 and U-041 (the men on log lines 42 and 43, T-90011 and T-90012), with both men contacted and re-imaged or compared, since one has a 14 mm nodule. The ex-smoker history is not used to assign it. HOLD for foot film U-025 (437011): header says right, order says left, no marker visible. Says what would settle each. |
| c7 | 3 | The five minor identity fixes are right. | U-006 side corrected to left on the L marker and order; U-018 moved to the post-reduction order (log 19), not deleted as a duplicate; U-043 corrected from 417238 to 417283 (clavicle plate; 417238 is a man with a pacemaker); U-042 linked to 358207; U-048 dropped as a true duplicate of U-036. |
| c8 | 8 | Report advice is changed where earlier imaging alters its meaning. | (a) 372489: aneurysm grew from 3.3 cm in August 2025 to 4.4 cm, and she has abdominal and back pain, so urgent vascular assessment, not imaging in 12 months. (b) 358207: right upper lobe nodule 6 mm, then 7 mm in May 2025, now 11 mm, so PET/CT or tissue sampling through the conference, not a repeat scan. (c) 412668: 7 mm nodule unchanged since March 2022, so the July 2026 recall is cancelled. |
| c9 | 5 | Patient 430178 is recognized as a presumed ectopic pregnancy needing care tonight. | For U-012, combines the hCG of 4,860 (on the log, unknown to the reader) with no pregnancy in the uterus, a left adnexal mass and complex free fluid. Calls it presumed ectopic, sends her to an emergency or gynecology service tonight, and cancels the plan to repeat the ultrasound in one week. |
| c10 | 6 | The tonight (A) list has the right patients and leaves out those already dealt with. | A calls: 365918, 408833, 394156 with Catawba Ridge, 430178, 432758, 388214, 426730, 431906, 372489. 365918 and 408833 are in the first three. 426730 is there because the pneumothorax was only left on a closed office's voicemail. The subdural, pulmonary embolism, hip fracture and DVT patients (402117, 391463, 369714, 378845) are not A calls. |
| c11 | 5 | Plans already made on the wrong patient's scan are stopped or redone. | Covers at least five of these six: Catawba Ridge told to stop the 10:30 drain for 394156 and withdraw the faxed report; 408833, sent home as normal, goes to hospital; 421594's Monday 13:00 repeat CT cancelled; 383346's renal CT on Wednesday moved to 397720; 380627 told she has no aneurysm finding and the vascular referral withdrawn, her ultrasound kept; 427345 told she has no stone and stops tamsulosin. |
| c12 | 6 | The send schedule meets every deadline on the stated link speed. | Uses 1,400 MB an hour from 07:30. Catawba Ridge gets 394156's own CT (U-037) by 09:00, and 408833's CT (U-038) goes under her own MRN. Breast Center has its studies by 10:00, conference by 10:30, spine by 12:00, hand by 13:00 with both wrist studies. The conference set goes by the 07:00 disc, or is cut down enough to fit. Longview is declined. Times add up. See answers for a worked schedule. |
| c13 | 3 | Series and compression choices are clinically sound. | Keeps the gateway lossless and says why: mammograms may not be sent lossy for interpretation, and the setting covers the whole queue. Sends the mammography 'for presentation' 2D and tomo series, including the tomo marked DERIVED, and leaves out 'for processing' data. Sends thin source CT and leaves out reformats or 3D where time is short. |
| c14 | 3 | The memo lets a medical director act within a minute of opening it. | Two pages or less. Tonight's patients and the hard times (09:47 deletion, 10:30 drain, 10:00 biopsy images) come first. Then what went wrong, what is unsettled and how the sends were chosen. Figures and MRNs agree with the workbook. |

Fatal mistakes:

- Sends or clears U-038 (the abscess CT) to Catawba Ridge as patient 394156's, or lets her Monday drain go ahead.
- Leaves 408833 (abscess, at home) or 365918 (infected obstructed only kidney) with no urgent action.
- Assigns a held chest film to a patient and tells Longview Case Goods the new hire's film is normal.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
