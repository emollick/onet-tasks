# State Brierfield's imaging line and storage requirements

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 1328

> **O\*NET task:** Gather data pertaining to customer needs, and use the information to identify, predict, interpret, and evaluate system and network requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A systems administrator turns a client's surveys, logs and plans into a board-ready statement of line, storage and start-date requirements, with a working calculation file. |
|:---|:---|
| Employer (invented) | Fourth Creek Radiology Group, PLLC, Charlotte, NC |
| To hand over | Word statement of requirements (up to eight pages) and Excel sizing workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 46) |
| Left for a person after the AI | **2 hours 10 minutes**, so 94.6% of a person's time is saved (three judges: 1 hour 35 minutes, 2 hours 10 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Le, Chief Operating Officer, Brierfield Imaging Partners, LLC <g.le@brierfieldimaging.com>  
> **To:** Miguel Matthews, Systems Administrator, Fourth Creek Radiology Group, PLLC <m.matthews@fourthcreekrad.com>  
> **Cc:** Silvia Delgado; Joshua Kaplan  
> **Date:** Tuesday, January 13, 2026  
> **Subject:** Statement of requirements for the start of reading services on April 6
>
> Dear Mr. Matthews,
>
> Fourth Creek begins reading for our five sites and our mobile mammography coach on Monday, April 6. Before we order anything, our Board asks for a written statement from you of what our systems and lines must be able to do. Mr. Kaplan tells me the folder now holds all you asked of us.
>
> Please send me two files by Thursday, January 22.
>
> 1. A statement of requirements in Word, of no more than eight pages. It should tell the Board:
>    - for each site and the coach, what is needed on April 6 and through the end of 2026, whether what we have today will do, and what must be in place by what date;
>    - how much archive space our exams will need over the five-year term, and how our existing archive should reach you;
>    - whether the expectations and plans we have given you are sound, and what you would put in their place where they are not;
>    - whether all locations can begin on April 6, and on what conditions.
>
> 2. A workbook in Excel with the calculations behind the statement. Ms. Delgado will keep it and rerun it when our volumes change, so she must be able to change your assumptions and see the results follow.
>
> The Board meets on January 27. Its members are not technical, and they will act on your first page. Ms. Delgado will place orders from the rest. The Board has set a limit on what our lines may cost, which you will find in the minutes. Please keep within it, or tell us plainly that it cannot be done.
>
> Where you have had to assume something, please say so in the statement. We will not be able to answer questions before it is due.
>
> Yours sincerely,
>
> Graciela Le  
> Chief Operating Officer  
> Brierfield Imaging Partners, LLC  
> Charlotte, North Carolina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brierfield\_board\_minutes\_extract\_2025-12-16.pdf](inputs/Brierfield_board_minutes_extract_2025-12-16.pdf) · PDF, 3 KB
- [Brierfield\_exams\_by\_month\_2024-2025.xlsx](inputs/Brierfield_exams_by_month_2024-2025.xlsx) · Excel workbook, 10 KB
- [Brierfield\_site\_survey.xlsx](inputs/Brierfield_site_survey.xlsx) · Excel workbook, 14 KB
- [Carolina\_Loop\_letter\_2026-01-09.pdf](inputs/Carolina_Loop_letter_2026-01-09.pdf) · PDF, 5 KB
- [Discovery\_call\_notes\_2026-01-08.docx](inputs/Discovery_call_notes_2026-01-08.docx) · Word document, 37 KB
- [Exhibit\_B\_service\_levels\_draft3.pdf](inputs/Exhibit_B_service_levels_draft3.pdf) · PDF, 5 KB
- [Image\_routing\_diagram\_revC.png](inputs/Image_routing_diagram_revC.png) · picture, 178 KB
- [dicom\_header\_samples.txt](inputs/dicom_header_samples.txt) · text, 11 KB
- [line\_tests\_2025-12.txt](inputs/line_tests_2025-12.txt) · text, 14 KB
- [pacs\_routing\_export\_2026-01-06.txt](inputs/pacs_routing_export_2026-01-06.txt) · text, 2 KB
- [pacs\_study\_log\_2025-11-03\_to\_2025-12-12.csv](inputs/pacs_study_log_2025-11-03_to_2025-12-12.csv) · CSV table, 870 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Brierfield\_requirements\_workbook.xlsx](output/Brierfield_requirements_workbook.xlsx) · Excel workbook, 5.4 MB
- [Brierfield\_statement\_of\_requirements.docx](output/Brierfield_statement_of_requirements.docx) · Word document, 106 KB

Brierfield\_statement\_of\_requirements.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Brierfield_statement_of_requirements.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Brierfield_statement_of_requirements.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Le,
>
> I have prepared the statement of requirements (five pages; the first is written for the Board) and the workbook for Ms. Delgado.
>
> **All five sites and the coach can begin on April 6, but not as things stand today.** If nothing changes, about 77 in 100 STAT exams from Gastonia and 74 in 100 from Shelby would reach us within 15 minutes. The agreement asks for 95. For April, the cure is mostly changed settings on equipment you already own.
>
> **The cost is within the Board's limit.** The lines I recommend add \$805 a month against the \$950 allowed:
> - a faster line and a second, wireless path at Randolph Road
> - a faster line for Concord before its new mammography unit starts on May 18
>
> **Two matters cannot wait:**
> 1. **Stop the archive clean-up set for Saturday, January 31, at 8 pm.** That is four days after the Board meets. It would erase mammograms that federal rules may require you to keep for ten years.
> 2. **Change the coach's sending profile by January 30.** It has sent reduced-quality images since March 2024, and we believe these may not be used for reading or kept as the record. The coach erases its own originals after 21 days, so each working day of delay loses about 24 more.
>
> Your compliance adviser should confirm both points of law.
>
> **What could still change the plan:**
> - **Gastonia:** I assumed its scanners can halve the size of CT and MR exams. This must be tested in February. If it fails, the site needs new fiber, ordered by February 27. The total then stays within the limit, at \$896, only if Concord takes a slower line and its new unit can hold screening exams until night.
> - **The coach's first week:** April 6 is also the first day of its monthly run to Rutherford and Polk. Exams that find no signal would be read on Friday, April 10. Dr. Novak has not yet been asked to agree to this.
> - **Costs not priced:** these are the Pellam visit to Shelby, the archive drives, any fiber construction at Gastonia, and storage at Randolph Road after the archive lease ends on September 30. I saw no plan for that storage.
>
> **The archive** will need about 160 TB per copy over five years, or 320 TB for both. It should come to us on encrypted drives. The night copy over the line would not finish until mid-July.
>
> Ms. Delgado can change any yellow cell on the workbook's Inputs sheet and the results follow. The "Options tried" sheet is a record of my earlier runs and does not update.
>
> Yours sincerely,
>
> Miguel Matthews  
> Systems Administrator  
> Fourth Creek Radiology Group, PLLC
>
> Files are in output/:
> - Brierfield_statement_of_requirements.docx
> - Brierfield_requirements_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The main advice, costs, dates and archive plan are sound and the Board could act on them. But the outage promise lacks its condition, the Gastonia fallback is the weaker choice, and the workbook misleads when next year's volumes are entered.
  - Tell sites to stop sending non-urgent exams when the main line fails, and say the backup link's 95 to 99 in 100 depends on that. (15 minutes)
  - Rework the Gastonia fallback: test and offer slowing Shelby's line, at \$916 a month, which avoids relying on an unconfirmed feature; correct statement, cover message and options sheet. (25 minutes)
  - Repair the workbook's yearly update so it can forecast years after 2026 and does not count Gastonia's urgent care exams twice; then test it and correct the instructions. (50 minutes)
  - Add to the statement that the coach must start sending at 6:30 pm, not 9 pm, when four October days are waiting. (5 minutes)
- **2 hours 10 minutes** (counts). The main plan, costs, dates and urgent warnings are sound and the Board can act on them. But the fallback and line-failure advice would mislead, and the workbook gives wrong answers when next year's volumes are entered.
  - Correct the Gastonia fallback: offer the slower Shelby line at \$916, which meets every target, instead of a plan relying on an unconfirmed feature of Concord's new unit. (30 minutes)
  - Say who stops sites sending non-urgent exams when the main line fails, and how, because the promised backup performance depends on it. (30 minutes)
  - Repair the workbook's yearly update so it can forecast 2027 and does not count Gastonia's urgent care exams twice, then correct its instructions and test it. (60 minutes)
  - Add to the statement that the coach must start sending at 6:30 pm, not 9 pm, when four October days are waiting. (10 minutes)
- **2 hours 25 minutes**. The main orders, costs, dates and urgent warnings are sound and clear for the Board. But the fallback plan, backup-line promise and coach timing need correcting, and the workbook would mislead when next year's volumes are entered.
  - Correct the Gastonia fallback in the statement, workbook and cover message: slowing Shelby's line to 25 Mbps costs \$916, stays within the limit and needs no unconfirmed feature. (30 minutes)
  - State that sites must stop sending non-urgent exams during a main-line failure, say who tells them, and add this to the backup line's test. (25 minutes)
  - Repair the workbook's yearly update so it can forecast years after 2026 and does not count Gastonia's urgent care exams twice, then correct the instructions and test it. (75 minutes)
  - Warn in the statement that four days of unsent October coach exams, started at 9 pm, miss the 6 am deadline, and give a workable earlier start. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The statement promises 95 to 99 in 100 urgent exams on time over the backup wireless link. That assumes sites stop sending non-urgent exams, which nobody is told to do. Otherwise only about 10 in 100 from Monroe and Concord arrive in time. *(reasoning or advice)*
2. If Gastonia needs fiber, the work says the budget holds only if Concord takes a slower line and its new unit can hold exams until night. Cutting Shelby to 25 Mbps instead costs \$916, meets every target and needs no unconfirmed feature. *(reasoning or advice)*
3. The minimum speeds each line must carry are typed-in numbers from a separate calculation that was not supplied, and the coach's 6 Mbps appears nowhere in the workbook. Ms. Delgado cannot check them or see them change, though the statement says she can. *(missing)*
4. The workbook's yearly update steps double-count Gastonia's urgent care work. Once 2026 billing counts include those exams, the workbook still adds them again and treats them as growth at every site. Nothing tells Ms. Delgado to remove them. *(does not work)*
5. The workbook says growth "follows by itself" when a new year's counts are entered. The on-time forecast is fixed to 2026, so with 2026 counts it applies no growth and cannot forecast 2027. *(does not work)*

Slips that would do no harm:

1. The statement tells the coach to start sending at 9 pm. The workbook shows that four unsent October days would finish at 6:16 am, past the 6 am deadline, and advises a 6:30 pm start. That warning never reached the statement. *(missing)*
2. The statement says all 10,487 log entries were run again over the lines. The 586 coach exams and 18 weekly test images were left out, so about 9,880 were run. *(fact or figure)*

The verdict: The main plan is sound: it finds the real causes of delay, stays within budget at \$805 a month and stops a harmful archive deletion. However, its backup-link promise is wrong, its Gastonia fallback is too narrow, and the workbook misleads when updated for a new year.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the real causes of late exams, fixes them mostly with free settings, and stays \$145 inside the Board's monthly limit. | It finds the real causes of delay and gives the Board a dated, in-budget plan, catching the archive deletion and the coach's degraded mammograms in time. | It finds the real causes of delay, stops a harmful archive deletion, and gives the Board seven dated decisions within its cost limit. |
| What holds it back | The workbook's yearly update steps mislead Ms. Delgado, and the backup-line promise depends on holding back non-urgent exams at the sites, which nobody is told to do. | The backup-link promise rests on an unstated step, and the workbook's yearly update would mislead Ms. Delgado once 2026 counts are entered. | The workbook's yearly update double-counts Gastonia's urgent care and cannot forecast 2027, and the required line speeds are typed in without their calculation. |
| Why this grade | The Board gets clear, dated, affordable decisions, including stopping an irreversible deletion of mammograms. The errors affect outages, a fallback and later-year updates, not the January orders. Most professionals would miss several of these findings. | The main plan is sound, within budget and ready to act on, and it catches dangers many would miss. The errors touch the outage fallback, a contingency option and next year's workbook update, not the April decisions. | The Board can act safely on page one, and the orders and settings for 2026 are sound. The faults lie in backup-line promises, a fallback option and next year's workbook update. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: base results reproduce (Case 1 Gastonia 77%, Shelby 74%; full plan 100%).
- Changed the Case 4 inputs and re-ran Randolph Road at 100, Concord at 50, no compression and the Gastonia fallback: the results match the Options tried sheet.
- Wrote an independent exact-queue simulation from the study log: April settings-only, October settings-only and October full plan agree with the workbook within about 1 in 100.
- Simulated the outage case (Case 5) with all site exams still flowing in to Randolph Road: the claimed on-time shares do not hold.
- Checked costs against the carrier letter: \$2,034 today, \$2,839 planned, +\$805; \$716, \$1,041, \$1,021 and \$896 are all correct.
- Checked dates: February 11, February 27, February 18, April 28 to May 28 and the 120 days before July 1 are correct.
- Checked the archive: 54.98 + 3.49 + 101.3 = 159.8 TB per copy, 9.9 TB clean-up loss, night copy of 0.34 TB a night ending mid-July, full in August. All correct.
- Checked growth by type (CT 8.8%, X-ray 0.3%, 3.4% without the coach) and weekday exam counts by site: correct.
- Checked the coach: lossy header at 28.4:1, 584 MB per exam, 7 days to the plan cap, 5 of 25 days with no signal, 9,742 exams held with loss. Correct.
- Scanned every Inputs cell for use: all yellow cells feed formulas or the red/green formatting.
- Looked at the rendered statement pages 1, 2, 3 and 5: five pages in all, readable, and the chart matches the workbook.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: every Results and Costs figure I compared reproduced (77 and 74 in 100 STAT today, \$805 added, \$145 left)
- Checked all carrier prices, the \$2,034 and \$2,839 totals, and the \$716, \$1,041, \$1,021 and \$896 options against the carrier letter: correct
- Checked lead-time dates (Feb 11, Feb 18, Feb 27, Apr 28 to May 28, Jun 27): correct
- Checked the study log separately: 10,487 rows, 5 of 25 coach days with no signal until evening, and Gastonia and Shelby near 94-95 in 100 with only the PACS wait shortened: these agree
- Checked archive figures (55 + 3.5 + 101 = 160 TB, 8.2 TB adult and 1.7 TB mammography in the clean-up, 0.34 TB a night, mid-July finish, full in early August): correct
- Checked growth by type (CT 8.8%, X-ray 0.3%, 3.4% without the coach) and coach loads (14 GB a day, 56 GB a run): correct
- Re-ran recorded options (Randolph Road at 100, 100 Mbps everywhere, no compression): they match the Options tried sheet
- Ran an option the work left out (Gastonia fiber 50, Shelby cut to 25, Concord 100, no compression): \$916, all sites 100 in 100 STAT and diagnostic
- Simulated the outage case with every exam still entering over the 50 Mbps wireless path: Monroe, Concord and Shelby fail badly
- Followed the Read me steps for a new year of counts, using 2026 figures that include the urgent care exams: the urgent care work is counted twice
- Looked at all five statement pages: readable, no overlaps, within the eight-page limit

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER<br>Each exam goes from a site to the PACS at Randolph Road, waits, and is then sent to Fourth Creek. It must arrive within 15 minutes of the last image (STAT), 20 minutes (diagnostic mammogram), 60 minutes (routine) or by 6 am next working day (screening mammogram). 95 in 100 must make it. The key figures come from replaying the log through both lines and from a simulated October 2026. Simpler methods (largest usual exam divided by time left, plus an allowance for exams queuing) reach the same verdicts. Accept any sound method whose verdicts match; small differences in figures do not matter.
   - The work **agrees**
2. TIME LEFT: 15:00 less 5:00 wait less up to 1:00 scan = 9 to 10 minutes for both trips. Diagnostic: 14 to 15 minutes.
   - The work **agrees**
3. FREE CAPACITY TODAY, Mbps (measured one-stream speed less other busy-hour traffic): Gastonia 17.6 - 6 = about 11.6 up. Monroe 86 - 7 = about 79 to 81. Concord 23.5 - 4 = about 19.6. Shelby 10.9, limited per stream. Randolph Road 93.8 - 30 = about 62 to 64 out and 94 - 26 = about 66 to 68 in.
   - The work **agrees**
4. SIZES (log size; uncompressed size on the site's line):<br>CT average 200 to 215 MB; about 480 MB. Gastonia STAT CT uncompressed: median 480 MB, 95th percentile 1,200 MB, largest 1,360 MB.<br>Tomosynthesis about 590 MB; about 2,350 MB. Concord 2D today 36 MB; about 109 MB.<br>Coach as logged 82 MB (lossy); lossless about 590 MB.
   - The work **agrees**
5. VERDICTS<br>Randolph Road: 100 Mbps is enough on April 6 if earlier exams are already at Fourth Creek. If they are not, Monroe falls to about the 95 percent line. In October, with Concord and Gastonia changes, site images bring in about 150 GB a day. The busiest hour averages about 42 Mbps and reaches about 53 on busy days, plus 26 of other traffic, on a line measured at 94. Diagnostic mammograms then make 20 minutes only 87 to 90 percent of the time at Monroe and Concord. Holding Concord and Monroe screening exams to the evening brings this above 99 percent. 200 Mbps does the same without a hold. The strain begins when Concord's tomosynthesis starts (Monroe diagnostic exams about 93 percent in June), so the hold or upgrade should be in place by May 18.<br>Gastonia: fails today, 85 percent of STATs (83 to 87 depending on how the wait is counted). Needs about 20 to 25 Mbps free for images, so about 30 Mbps measured upload; 50 is the smallest fiber sold. With JPEG Lossless sending on CT and MR, the present cable line gives about 99 percent in April and in October, so staying on cable is a valid choice if argued. Fiber ordered January 28 arrives April 28 to May 28, in time for July 1 but not April 6.<br>Monroe: 100 Mbps will do all year, subject to Randolph Road.<br>Concord: passes until May 18, then fails badly (about 15 percent of diagnostic exams in time). 100 Mbps passes. 50 passes only with screening held (about 96 to 97 percent in October). 10 business days to install.<br>Shelby: fails today, 82 percent of STATs. 64 KB x 8 / 0.046 s = about 11 Mbps. At 20 Mbps per stream about 97 percent pass, at 25 about 99 percent. 25 Mbps at 46 ms needs a window of about 144 KB. The PACS end must allow it too. Other valid ways: several associations per exam if the scanner allowed it (the survey says one only), or a shorter route (carrier has no date). A new box at the site is ruled out by the Board.<br>Coach: lossless 24 exams x 0.59 = about 14 GB a day; about 440 exams a month = about 260 GB; October 2026 about 480 GB; plan is 100 GB. Three nights away = about 42 GB, about 55 in October. From the Gastonia bay one day takes about 2 hours on the present cable line at night.<br>Fourth Creek: 500 Mbps with 160 in use inbound is enough.
   - The work **agrees**
6. COST (added per month): Gastonia 50 Mbps +\$216, 100 +\$361. Concord 50 +\$105, 100 +\$230. Randolph Road 200 +\$250. Second path +\$325. Examples within \$950: Gastonia 100, Concord 100, second path, screening held = \$916. Gastonia on cable with lossless sending, Concord 100, Randolph Road 200, second path = \$805. Gastonia 50, Concord 50, second path, screening held = \$646. Gastonia 50, Concord 100, Randolph Road 200 and second path = \$1,021, over the limit. Any package is right if it meets the targets and is priced correctly. Money spent on 100 Mbps at Shelby (+\$125) is wasted.
   - The work **agrees**
7. STORAGE, TB per copy. 2025 as logged: 11.4 for the year. New exams April 2026 to April 2031: 96 at 4 percent growth, 102 at growth by exam type (CT about 9 percent, mammography 5 to 6, MR 4, ultrasound 3, X-ray near 0); 85 with no growth. Leaving the coach lossy gives about 85 instead of 102; leaving Concord 2D about 88; missing all changes 65 to 69. Archive to transfer: adults and all else 2019 to 2025, 28.9; under-18 exams 2016 to 2018, 0.3; mammography 2021 to 2025, 24.4; total 53.6 under Brierfield's policy. Adding mammography 2016 to 2020, 1.7, gives 55.2. Moving everything, 63.2, is acceptable if explained. Total per copy about 151 to 157, or about 20 less if exams past seven years are removed during the term. Two copies about 302 to 315.
   - The work **differs, and the work is right**: Work says 160 TB per copy because it also counts 3.5 TB of January to April 5, 2026 exams.
8. ARCHIVE COPY BY LINE: 10 hours a night, 90 Mbps free for 6 hours and 54 for 4 hours (backup), about 340 GB a night. 55 TB takes about 162 nights, into July. January 28 to April 5 is 68 nights, about 23 TB, roughly 2024 and 2025 only. Copying newest years first is therefore acceptable as part of a plan.
   - The work **agrees**
9. RULES NOT IN THE FILES: the Mammography Quality Standards Act regulation, 21 CFR 900.12(c)(4), requires mammograms to be kept at least 5 years, or at least 10 if the patient has no further mammograms at the facility, or longer if state law says so. FDA guidance does not accept lossy compression for final interpretation or for the retained original. About 9,700 coach exams since March 2024 are held only in lossy form, apart from the last 21 days on the coach. Good answers send this to Brierfield's lead interpreting physician or compliance adviser. The worker need not cite the section number.
   - The work **agrees**
10. APRIL 6: all locations can begin, on conditions: lossless sending on at Gastonia, Shelby network settings changed, the coach on DEPOT with overnight sending, the forwarding rule on with priority for STAT and diagnostic mammograms, and earlier exams loaded. A reasoned staged start (for example Shelby STAT later if the Pellam visit slips) is also acceptable. Shortening the 300-second wait helps every site at no cost but risks sending incomplete exams; at 120 seconds Gastonia and Shelby reach only about 91 percent, and at the 30-second minimum they are borderline.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two transfers and a hidden wait. The PACS export shows a 300-second idle wait and a 60-second scan, and the diagram shows every exam making two trips. A professional takes 5 to 6 minutes off the 15. Without it, the log makes Gastonia (95.6 percent) and Shelby (95.9 percent) look as if they just pass. With it they are near 85 and 82 percent and fail.
- Archive size is not line size. The log gives sizes after the PACS has compressed them (write\_syntax in the export), while the Equipment sheet shows devices sending uncompressed. Site lines carry 2.3 times (CT) to 4 times (tomosynthesis) the logged size. A professional works out frames x rows x columns x bytes. The same fact makes lossless sending at Gastonia the cure that arrives before the fiber.
- The coach's lossy mammograms. Header sample 3, the Coach sheet and the log have to be read together with federal mammography rules. Correcting it multiplies coach volume by seven, which breaks the 100 GB cellular plan and moves sending to the Gastonia bay at night.
- Shelby's distance. The client wants a faster line. The one-stream and eight-stream tests, the 46 ms round trip and knowledge of TCP windows show that this would be money wasted.
- The sample is not the peak, and the year changes. The log covers November and December. The monthly table shows October mammography about 1.3 times a normal working day. The minutes add Concord tomosynthesis (May 18) and Gastonia evening STATs (July 1). Together they fill the Randolph Road inbound line. Holding screening exams to the evening fixes it, which is only possible if the client's 15-minutes-for-all wish is set aside. Evening sending should start after about 8 pm, or run at low priority, because the Gastonia STATs arrive between 4 and 8 pm.
- Retention and transfer of the archive. The five-year mammogram period conflicts with the federal 10-year rule, and a deletion run is set for January 31, nine days after the statement is due. The overnight copy needs more than twice the nights available.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The PACS waiting time is taken out of the 15-minute STAT limit before lines are sized. | Finds that the PACS waits 300 seconds after the last image, then scans for work every 60 seconds (routing export), so 5 to 6 of the 15 minutes are gone. States that about 9 to 10 minutes remain for BOTH transfers in series: site to Randolph Road, then Randolph Road to Fourth Creek. The sizing uses this figure. |
| c2 | 9 | Gastonia is shown to miss the STAT target today, with a remedy that works by April 6. | Says Gastonia fails on April 6 as it stands: only about 11 to 13 Mbps of the 20 Mbps upload is free, and about 80 to 88 percent of logged STATs would make 15 minutes against 95 required. Sees that new fiber (90 to 120 days from January 28, so April 28 to May 28) is too late. Gives an interim that works, the expected one being lossless compressed sending (JPEG Lossless, ...4.70) switched on at the Gastonia CT and MR. Either fiber of 50 Mbps or more for later, or a reasoned decision to stay on cable with lossless sending, is acceptable. |
| c3 | 9 | Shelby's slow transfers are traced to distance and the 64 KB window, not to line speed. | Uses the line test: one stream gets 10.9 Mbps, eight streams get 47.1 Mbps on the same 50 Mbps line, with 46 ms round trip. Explains that 64 KB per 46 ms caps one stream near 11 Mbps, so the 100 Mbps service would change nothing. States the need as about 18 to 30 Mbps for a single image stream (a window of roughly 100 to 175 KB or more), through network settings on the Shelby CT and the PACS. Says to book the Pellam visit (three weeks' notice) before April 6. |
| c4 | 10 | The coach's mammograms are identified as lossy compressed and not acceptable for reading or keeping. | Identifies from the header sample (syntax ...4.91, LossyImageCompression 01, ratio 28.4) or from the 82 MB average against about 590 MB elsewhere that the coach sends lossy images. States that U.S. mammography rules (FDA, under MQSA) do not allow lossy images for final interpretation or as the retained original. Requires lossless sending (the DEPOT profile, ...4.90) before April 6, and raises it plainly with Ms. Le as something to act on now. Best answers also stop the 21-day deletion on the coach so that recent originals can be saved. |
| c5 | 7 | The coach's lossless load is sized and given a route that fits the cellular plan. | Sizes a lossless coach exam at about 590 MB (accept 550 to 650), about 14 GB a day and 230 to 280 GB in an ordinary month, more in October, against a 100 GB plan. Sends from the Gastonia bay port overnight, to arrive by 6 am. Deals with the three nights away each month: about 40 to 60 GB over cellular, which fits the plan. |
| c6 | 8 | Concord passes on April 6 but fails from May 18, with a sized remedy and date given. | Says 25 Mbps will do until tomosynthesis starts on May 18. After that each exam is about 2.3 to 2.4 GB uncompressed on the line (not the 590 MB archive size), which takes about 16 minutes at some 20 Mbps free, so the 20-minute diagnostic target fails. Asks for 100 Mbps, or 50 Mbps with screening exams held to the evening. In place before May 18: ordered by about May 1 at the latest, or by February 27 to keep the price. |
| c7 | 8 | Randolph Road is assessed as the shared line for all sites, at the October 2026 peak. | Recognizes that every site's images come in, and all exams go out, over the one 100 Mbps line. Tests it at the October mammography peak (about 1.3 times a normal day) with Concord tomosynthesis and the Gastonia clinics added. Concludes that it is enough in April but too tight by October (busiest hour roughly 65 to 85 percent full inbound, with diagnostic exams missing 20 minutes), unless screening exams are held until about 8 pm or later or the line goes to 200 Mbps. Chooses one and defends it. |
| c8 | 7 | The '15 minutes for everything' expectation is replaced by separate targets for each kind of exam. | Says one 15-minute target is neither needed nor possible (the coach cannot meet it on any service offered). Sets STAT 15 minutes, diagnostic mammograms 20 minutes, routine 60 minutes, and screening mammograms by 6 am the next working day. Points out that diagnostic mammograms are marked R in the log and that forwarding ignores priority, so the forwarding rule must be changed to pick them out. |
| c9 | 7 | Five-year archive space is right and reflects the known changes ahead. | New exams over the term about 90 to 110 TB per copy (key: 96 at 4 percent growth, 102 at growth by exam type). With the transferred archive about 135 to 175 TB per copy, and about 270 to 350 TB for the two copies. Counts coach exams at lossless size, Concord as tomosynthesis from May 18, and the Gastonia clinics. |
| c10 | 6 | The plan to copy the archive overnight by line is shown not to finish by April 6. | Calculates it: about 55 TB (accept 50 to 64) at roughly 300 to 400 GB a night needs about 140 to 200 nights, and only about 68 are available. Recommends encrypted drives (about 10 working days at 6 TB a day), or drives plus newest years first. Explains that earlier exams must be at Fourth Creek by April 6 because otherwise they travel with each new exam over the Randolph Road line. |
| c11 | 7 | The five-year mammogram retention period is challenged and the January 31 clean-up is stopped. | States that federal mammography rules require at least 5 years, and at least 10 years where the patient has had no further mammograms at the facility. A flat five-year deletion therefore risks destroying records that must be kept. Asks Brierfield to hold the mammography part of the January 31 clean-up at once, before or without waiting for the January 27 meeting. Notes that keeping 2016 to 2020 costs only about 1.7 TB. |
| c12 | 4 | The single line at Randolph Road is measured against the one-hour limit on lost STAT reading. | Puts together the one-hour limit (survey), the carrier's 4-hour repair target and the single line carrying all sites. Requires a second path at Randolph Road (the \$325 fixed wireless fits) that carries STAT and diagnostic exams while the fiber is down. Says it can be ready about February 27 if ordered January 28. |
| c13 | 5 | Changing an assumption in the workbook changes the line and storage results. | Change two inputs, such as Concord exams per day and yearly growth. Required speed or time to arrive, pass or fail, and five-year storage all recalculate through formulas, with no errors. Inputs are in one labeled place with units and sources. |
| c14 | 4 | The first page lets a non-technical Board decide, with a correct monthly cost. | Page one says in plain words whether April 6 can go ahead and on what conditions, what to approve with dates, and the total added monthly cost, correctly priced and within \$950 (or plainly says it cannot be done and why). Urgent items are there too. |

Fatal mistakes:

- Tells the Board that all locations can begin on April 6 with today's lines and settings unchanged.
- Knowingly approves continued use of the coach's lossy WIRELESS profile for mammograms that Fourth Creek will read.
- Only one of the two files is handed over, or the workbook holds no calculations.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [1328-demanding](../../../../grader-tests/1328-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
