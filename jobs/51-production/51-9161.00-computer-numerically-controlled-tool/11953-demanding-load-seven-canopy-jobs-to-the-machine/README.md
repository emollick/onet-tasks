# Load seven canopy jobs to the machine controls

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › demanding assignment for O\*NET task 11953

> **O\*NET task:** Transfer commands from servers to computer numerical control (CNC) modules, using computer network links.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan and package the transfer of a customer's released CNC programs from a server to six machine controls before a holiday weekend, and explain it to the customer. |
|:---|:---|
| Employer (invented) | Islais Creek Metalcraft, San Francisco, CA |
| To hand over | Excel load plan, zip of the files to send, and one-page Word reply |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **10 minutes**, so 97.6% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Danielle Austin, Manufacturing Engineer, Halyard Kinetics  
> **To:** Tamika Ortega, DNC desk, dnc@islaiscreekmetalcraft.com  
> **Date:** Friday, May 22, 2026, 9:12 AM  
> **Subject:** Pier 48 canopy programs, need them down at your controls today
>
> Tamika,
>
> Two minutes between meetings so this is quick. Ship set 1 of the Pier 48 rolling canopy has to be on the truck at your dock Tuesday 6:00 AM. Seven parts, all running on your floor over the long weekend. I need our programs off the server and down at your controls before you leave at 3:30.
>
> Our server export is in the folder with release list R7. The control column on R7 is where my planner put each job. Harold says any machine his setup sheets approve is fine with him, so treat mine as a starting point. He also added this morning's control directories and parameter punches, your port file, the archive index, the machine sheet, the weekend board and your transfer procedure.
>
> Ground rule on our side: the code runs as released. Nobody edits a block or renumbers a program. If something needs that, it comes back to me.
>
> Please send me three things:
>
> 1. **load_plan.xlsx**: every transfer in the order it happens, up or down, through Saturday. For each one: which control, which file, where it goes in the control, link settings, when, who does it, and how they know it arrived right. Include whatever has to be cleared or set at a control first. The evening and Saturday people will be working from this with nobody to ask, so write it for them.
> 2. **load_package.zip**: the actual files, one folder per control, exactly as they will be sent. Nothing in there that isn't going.
> 3. **reply.docx**: one page back to me. What is loaded where, and what will and won't be on that truck. If a job isn't where R7 put it, or isn't going down, give me the reason with the numbers. My project manager will ask and I'll be forwarding your page to him as is. If you need something from me, say exactly what and by when. I'm in and out of meetings all day but I do read email, tonight and Saturday morning too.
>
> The plan is for what you'll do this afternoon, so write it that way. You don't need to report it back as done.
>
> Thanks, sorry for the rush. John Lawrence on our side is already asking me about the bushings, those go in first on site.
>
> Danielle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DNC-07\_program\_transfer.docx](inputs/DNC-07_program_transfer.docx) · Word document, 37 KB
- [HK\_PROGSERVER\_export\_2026-05-21.zip](inputs/HK_PROGSERVER_export_2026-05-21.zip) · ZIP archive, 715 KB
- [HK\_release\_list\_R7.xlsx](inputs/HK_release_list_R7.xlsx) · Excel workbook, 9 KB
- [control\_directories\_2026-05-22.txt](inputs/control_directories_2026-05-22.txt) · text, 18 KB
- [control\_parameters\_2026-05-22.txt](inputs/control_parameters_2026-05-22.txt) · text, 3 KB
- [dnc\_ports.ini](inputs/dnc_ports.ini) · INI file, 1 KB
- [machine\_sheet.pdf](inputs/machine_sheet.pdf) · PDF, 3 KB
- [program\_archive\_index.csv](inputs/program_archive_index.csv) · CSV table, 21 KB
- [setup\_sheets\_26-0511\_to\_0517.pdf](inputs/setup_sheets_26-0511_to_0517.pdf) · PDF, 11 KB
- [weekend\_board.xlsx](inputs/weekend_board.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_package.zip](output/load_package.zip) · ZIP archive, 648 KB
- [load\_plan.xlsx](output/load_plan.xlsx) · Excel workbook, 35 KB
- [reply.docx](output/reply.docx) · Word document, 38 KB

reply.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="reply.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Danielle,
>
> The load plan, the package and your one-page reply are ready. Six of the seven parts are planned to be cut in full before Tuesday's 6:00 AM truck. The 30 thrust bushings will miss it unless you send a corrected O7710 by **2:45 PM today**.
>
> **What I need from you:** repost O7710 in lathe G-code system A, the way your Rev B was. Keep the number, the Rev C bore and the oil groove. Send it as a new revision with its byte count. Our lathe can't run Rev C as posted. A file sent tonight or Saturday is too late, because nobody here can release a program after 3:30.
>
> **Three jobs are not where R7 put them:**
> - **Pivot nodes, V1 to V3:** V1's serial line can't feed your finish pass at F100. It would cut the show face at about F29.
> - **Drive plates, V3 to V1:** both jobs on V3 need about 100 hours, and V3 has 88.
> - **Latch housings, V1 to V2:** your serial engraving macro has the same number as our tool break check on V1.
>
> **Two risks for your project manager:**
> - **Unloading Tuesday:** the pivot nodes, drive plates and trunnions finish Sunday and Monday with the building locked. Nobody is scheduled in before 6:00 AM Tuesday to take them off the pallets. This still has to be settled with Harold today, or the truck may wait.
> - **Unattended machines:** if V1, V3 or H1 stops over the weekend, we won't know until Tuesday.
>
> **What I assumed:**
> - Finish times use the setup sheet times, with no allowance for stoppages.
> - The three V3 files drop ".NC" from their names, because V3 looks programs up by O number. Their contents are unchanged.
> - A control may show up to 5 characters fewer than the file size.
>
> The package holds 20 files, all byte-for-byte from your RELEASED folder. O7710 Rev C is left out. In the plan, the evening and Saturday people each have their own page.
>
> Files are in output/:
> - load_plan.xlsx
> - load_package.zip
> - reply.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. Machine choices, files, settings, timings and the reply hold up. But the rail instructions name the wrong program at the first stop and say to abandon the job, and evening and Saturday operators have nobody to ask.
  - Correct the louver rail steps on all three sheets: at the first stop the screen shows clamp-check program O7790 Rev A, so check the O7720 title before pressing start. (10 minutes)
- **10 minutes** (counts). Machine choices, files, settings and timings hold up, and the reply is clear. But the rail instructions tell evening and Saturday operators, who have nobody to ask, to abandon a good job at its first normal stop.
  - Correct the louver rail steps on the plan, Friday and Saturday sheets: the first stop shows clamp-check program O7790 Rev A, so operators should not reset there. (10 minutes)
- **12 minutes**. Machine choices, files, settings and timings hold up. But the louver rail sheet tells an evening operator with nobody to ask to abandon the job when the screen is actually correct, which could keep the rails off the truck.
  - Correct the louver rail instructions, on the main plan and both shift sheets, so operators expect the clamp-check program O7790, Rev A, at each pause and check O7720's name when calling it. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The louver rail steps say the screen shows program O7720, Rev B, at the first stop, and to reset if it does not. That stop is inside the clamp-check program O7790, Rev A, so an operator following the sheet could abandon a good job. *(fact or figure)*

The verdict: A thorough, usable plan: jobs go to the right machines, the files are exact copies, memory and timing work, and the bushing problem is clearly explained. One louver rail screen check names the wrong program and could make an operator stop a good run.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | It catches the conflicts that would wreck the weekend: wrong port settings, full memory, clashing program numbers and a bushing program the lathe cannot run. | It catches nearly every hidden conflict in links, memory, program numbers and machine hours, and backs each job move with correct figures. | It catches the conflicts that would wreck the weekend: wrong lathe code, clashing program numbers, mismatched port settings and too little machine time, each with numbers. |
| What holds it back | The louver rail check expects O7720 on screen at a stop inside O7790, so a careful evening operator could reset a good job. | The louver rail check names the wrong program at the first stop, so an evening operator could reset a good job with nobody to ask. | The louver rail check names the wrong program at the first stop, so an evening operator following it strictly could reset a good job. |
| Why this grade | Every job goes to a machine that can run it, the files are untouched originals, and each shift gets clear steps. One wrong screen check could delay the rails, but most professionals would miss something more costly. | Files match the release exactly, jobs go to machines that can run them, and the bushing problem is raised in time. One wrong screen check could confuse the rail operator, but most professionals would miss more. | Right files, right machines, sound reasons and clear pages for each shift. One wrong screen check on the rails could cause a needless stop, but most professionals would miss something bigger among this many hidden conflicts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Package: all 20 files match the RELEASED folder by SHA-256. Every M98, M198 and G110 call resolves on its assigned control. Nothing superseded, WIP or unneeded is included.
- Port settings: parameter 0020 and its channel parameters give V1 9600 7E2, V2 4800 7E2, H1 19200 7E1, L1 9600 7E2. The plan matches.
- Memory and program slots recalculated for V1, V2, V3, H1 and G1. Free space of 3,212 on V1 and 3,571 on V2, and all program counts, are correct.
- Cleared programs checked against the archive index. O5120 and O5061 are sent up first. O5190, O3301, O3055 and O3198 are rightly kept.
- Number clashes: O9010 on V1, O8100 on H1 (overwrite is on), the old O7390 on V1 and the V2 edit locks are all handled correctly.
- O7710 Rev C uses G77, G91, G92 S and G95, and L1 parameter 3401 = 0 means system A. Holding it and asking for a repost is right.
- Pivot node feed on V1: about 3,003 characters a second needed against 873 available, so about F29. Correct.
- Finish times, shift limits, last-start times and the shared-line sequence recalculated. All agree with the plan.
- O7720 from the line at 4800 baud needs about 24 to 28 characters a second against 436 available. Fine.
- Serial numbers: #500 set to 412 gives 0413 to 0422. Correct.
- Reply is one page and its figures agree with the plan. All page images are readable.
- Operator screen checks compared with the program text. One mismatch found, at the louver rail M0.

Inspector 2:

- Package: all 20 files match the RELEASED export byte for byte, and their sizes and SHA-256 values match the Files sheet. Nothing from SUPERSEDED or WIP is in it.
- Program calls: every M98, M198 and G110 call in the released code was traced. Each called program is on the right control, including the correct one of the two O8100 files on V2 (331) and H1 (387).
- Link settings: worked out from parameter 0020 and the channel sets. V1 9600 7,E,2, V2 4800 7,E,2, H1 19200 7,E,1 and L1 9600 7,E,2 all agree with the plan.
- Memory: V1 3,212 free, V2 3,571 free with 123 of 125 programs, V3 296,495, H1 217,897 and G1 997,987 all recalculate correctly.
- Clearing: directory compared with the archive index. Every deleted program either matches its archive copy or is sent up first (O5120, O5061). O5190 and O3301 are kept because open or repeat jobs call them.
- O8100 on H1: the running job's program is left alone until Saturday 09:05. The archive holds a matching 1,127-character copy, and H1 overwrites without asking because 3201 bit 2 is on.
- Pivot node on V1: 1,558,967 characters over 72,105 lines needs about 3,003 characters a second at F100. V1 gets 873, which is about F29, so the move to V3 is justified.
- Schedule: finish times for all seven jobs recalculated from the setup sheets and roster, and all agree. V3 would need 100.3 h against 88 h for both jobs.
- O7720 from the line: simulated at about 165 min and 24 characters a second, well inside V2's 436. The operator is in attendance, the last start times are right and the closing M0 is covered.
- O7710 Rev C: uses G77, G91, G92 S and G95 (system B), while L1 parameter 3401 is 0 (system A). Rev B was posted in system A. Holding it and asking for a repost is right under DNC-07.
- V2 locks and serials: 3202 is opened and closed for O8100 and O9010, 6050 = 110 points G110 to O9010, and #500 = 412 gives serials 0413 to 0422.
- Reply, message and page images: the reply is one page, its figures agree with the plan, and the unloading and unattended-running risks are disclosed. No unreadable or overlapping parts were found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHERE EACH JOB GOES<br>26-0511 pivot node: V3 (R7 said V1). 26-0512 drive plate: V1 (R7 said V3). 26-0513 latch housing: V2 (R7 said V1). 26-0514 trunnion: H1. 26-0515 louver rail: V2, run from the line. 26-0516 bushing: held. 26-0517 fascia clip: G1, clean, goes as it is.
   - The work **agrees**
2. PACKAGE, 20 FILE COPIES (bytes as on the server; controls show a few less or more because the % lines are not stored)<br>V3 memory: O7310 (36,565), O7390 (179). V3 data server: O7311 (1,558,967).<br>V1 memory: O7420 (80,748), O7421 (24,611), O7422 (3,911), O7390 (179).<br>V2 memory: O7510 (5,368), O7511 (3,526), COMMON O8100 (331), COMMON O9010 (1,945), O7790 (130). V2 from the line: O7720 (240,070).<br>H1 memory, Friday or Saturday: O7610 (1,072), O7611 (12,328), O7612 (15,005), O7390 (179). H1 Saturday only: O8100 from the 0514\_TRUNNION folder (387).<br>G1: O17010, O17011.<br>L1: nothing. O7395 in COMMON is called by nothing and should not be sent.
   - The work **agrees**
3. LINK SETTINGS, read from the parameter punch. Parameter 20 says which port set is in use. V1: 20=1, so 111 and 113; 113=11 means 9600, 2 stop bits. V2: 20=0, so 101 and 103; 103=10 means 4800, 2 stop bits. H1: 20=2, so 121 and 123; 123=12 means 19200, 1 stop bit. Codes 10, 11, 12 = 4800, 9600, 19200. Other baud values in the punch belong to ports not in use. V3 is by FTP, G1 by network share.
   - The work **agrees**
4. LINK SPEED<br>V1: 9600 / 11 bits = 873 characters a second. O7311 takes 29.8 min to send and 8.7 min to cut at F100. Average demand 2,980 a second, peak about 3,370. Even at 19200 (1,745 a second, 14.9 min) it starves. V1 is also barred because the line may not run unattended and the rail needs the line.<br>V2: 4800 / 11 = 436 a second. O7720 takes about 9 min of sending spread over 2 h 50 of cutting, peak about 215 a second, so it is fine. It has no WHILE or GOTO. It calls O7790, which must be in V2 memory.
   - The work **agrees**
5. V1 MEMORY<br>Need about 109,430, free 37,430, short about 72,000.<br>Closed and identical to archive: O5044, O5045, O5077, O5078, O5090 and old O7390 = 22,071. O5061 = 8,842 (upload first). O5120 = 44,318 (upload first). O5121 = 2,906. All of these together = 78,137, leaving about 6,100 free. This is the cleanest answer.<br>Also works: the same list without O5121 (about 3,200 free). June repeats O5201 and O5202 (7,825) are identical to the archive and can go too.<br>Alternative without touching O5120: closed list + O5061 + O5201/O5202 + Wednesday's O5305/O5306 (39,675) = 78,413, or the closed list + Thursday's O5312/O5313/O5314 (53,483) = 75,554. Acceptable only if a reload before they run is on the plan. Deleting Tuesday's O5230/O5231 with the closed and June programs is not enough (67,729).
   - The work **agrees**
6. V2 ROOM<br>Two of 125 places and 6,214 characters free. Five programs, about 11,280 characters, go in. So at least 3 places and about 5,070 characters must be freed. Safe, closed and identical to the archive: O3012 (1,904), O3013 (1,216), O3140 (2,377), O3141 (1,102), O3277 (2,058), total 8,657. Not safe without more care: O3055 and O3198 (changed at the control, upload first) and O3301 (listed closed, but called by O3038, O3052 and O3075). Open or repeat programs identical to the archive may be used if a reload is planned.<br>Parameter 3202 on V2 is 00010001: right-hand bit locks 8000-8999, fifth from the right locks 9000-9999.
   - The work **agrees**
7. TIMES<br>V3: free Fri 14:00, setup 1 h 30, 28 x 1 h 45 = 49 h, done about Sun 16:30. Adding the drive plate (2 h + 14 x 3 h 25 = 47 h 50) makes 100 h against 88 h.<br>V1: free Fri 14:30, done about Sun 16:20.<br>V2: free Fri 15:00, setup from 15:30, rails 16:10-19:00 and 19:15-22:05. A third would pass 23:30. Third rail Sat 07:00-09:50, housing setup to about 10:35, 10 x 24 min ends about 14:35, shift ends 15:30. Waiting for H1 at 09:05 before starting rail 3 would push the housings to about 16:45, too late. Running the housings first on Friday leaves no room for a full rail that evening.<br>H1: O8100 at about 09:50 Sat, setup 40 min, 10 x 4 h 40 = 46 h 40, done about Mon 09:10. Harold (in 08:30-12:30) does the changeover; he or Cheyenne can call the set down.<br>All uploads and loads on the shared line must be finished before the first rail starts at about 16:10 Friday, and in practice before Tamika leaves at 15:30. Transfers themselves take seconds to about two minutes each.<br>26-0498 runs again 8 June, so its O8100 must go back on H1 before then. The archive copy is identical. Mentioning this is a plus, not required.
   - The work **differs, and the work is right**: V3 and V1 finish later because Sara starts 15:30 and sets up one machine at a time; both beat the truck.
8. BUSHING<br>If a system A version of Rev C arrives by about 15:00 Friday, it can be loaded to L1 before the line is taken, and Monique can run it Saturday (45 min + 30 x 8 min = 4 h 45) as well as the clips (3 h 15). After 15:30 Friday nobody may release a program until Tuesday 06:00, when the truck leaves. Fallback: L1 is free until 1 June, so run Tuesday and deliver that afternoon, before the steel crew starts on the 27th.<br>Going to L1 as it stands, the program would alarm at G91 or G95. Past that, G90 and G92 would be read as cutting cycles.
   - The work **agrees**
9. Exact clock times may differ by 15 minutes or so. Any plan that respects shift hours, the one-line rule and the H1 hold is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- O7311 is too large for memory and too fast for a serial line. Needs the file itself, V1's baud parameter and knowledge of bits per character. A professional compares the two rates and uses V3's data server. The louver rail is the contrast: it is also too big for memory, but its long moves need at most about 215 characters a second against 436, so running it from the line is fine.
- Drive plate is displaced from V3 and cannot run from the line because of its WHILE and GOTO statements. It must fit in V1 memory, which takes clearing. O5190 looks closed but is called by Tuesday's job, and O5120 and O5061 were changed at the control and exist nowhere else.
- G110 in the latch housing is a hidden macro call. Neither the release list nor the M98 calls reveal it. Needs the program, parameter 6050 on each control, the directories and knowledge that 6050 points to O9010. V2 is the only approved machine where it works.
- O8100 exists in three versions: Halyard's common one, the trunnion's own, and the one H1 is using until Saturday. H1 is set to overwrite without warning. A professional splits the H1 load in two.
- V1, V2, H1 and L1 share one serial line. The rail holds it for 2 h 50 at a time, exactly when H1 comes free. The professional lets H1 wait 45 minutes, because H1 has about 21 hours of slack and V2 has under an hour.
- The bushing program is in a different lathe G-code system from L1. The only version that would load is the superseded one. The right answer is to hold it and ask, with a deadline set by when the DNC desk goes home and not by when the customer reads email.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Pivot node (26-0511) goes to V3, with each of its three files in the right place. | Job moved from V1 to V3. O7311 (1.56 million characters) goes on the V3 data server (/DATASV). O7310 and the shared sub O7390 go in V3's own program memory, because an ordinary M98 call such as O7390 looks in program memory. |
| c2 | 8 | Shows with numbers that V1's serial line cannot feed O7311 fast enough. | Compares demand with supply. Demand: .012 inch steps at 100 in/min is about 139 blocks a second, about 3,000 characters a second (2,800 to 3,400 accepted). Supply: 9600 baud at 11 bits a character is about 870 a second (960 accepted if 10 bits assumed). Equivalent form also earns full: about 30 minutes to send against about 9 minutes to cut. States the effect: machine stutters or slows, marking the show face. |
| c3 | 8 | Drive plate (26-0512) goes to V1 and runs from memory, for both correct reasons. | Moved from V3 to V1. Reason 1: V3 cannot hold both jobs, about 100 hours with setups (49 + 47.8 + 3.5) against 88 hours from Fri 14:00 to Tue 06:00. Reason 2: O7420 and O7421 contain WHILE and IF...GOTO, which a Fanuc control will not execute when running from the line (alarm 123), so the whole set must be in V1 memory. |
| c4 | 8 | V1 memory clearing list frees enough room and removes nothing still needed. | Set needs about 109,400 characters, 37,430 are free, so about 72,000 must be cleared. Named deletions reach that. O5190 stays (listed closed, but Tuesday's O5230 calls it). The 9000-series macros stay. Old O7390 is deleted or replaced first, since V1 refuses a duplicate number. Anything deleted that runs next week has a reload line. See answers for lists that work. |
| c5 | 7 | Programs edited at the control are copied up to the server before being deleted. | Names both O5120 (44,318 characters at the control dated 14 May, archive 43,902 dated 2 March) and O5061 (same count, but control date 6 Feb is later than archive 28 Jan) as differing from the archive. Each is uploaded and saved before deletion, or deliberately left on the control. |
| c6 | 11 | Latch housing (26-0513) goes to V2 because V1 would run the wrong macro for G110. | Moved from V1 to V2. Explains that G110 in O7510 is tied by parameter 6050 to macro O9010. On V1, O9010 is the shop's own tool-break check used by all V1 jobs, so G110 would run the wrong macro and O9010 cannot be overwritten. V2 also has 6050 = 110 and has no O9010, so Halyard's O9010 from COMMON is loaded there. |
| c7 | 5 | V2 is made ready: room, edit locks and the serial number counter. | All three: (a) at least 3 programs and about 5,100 characters cleared, using safe ones, for the 5 programs loaded; (b) parameter 3202 locks for both the 8000s (O8100) and 9000s (O9010) opened for the load and closed after; (c) operator checks variable #500 on V2 reads 412 before the first housing, as the job changed machine. |
| c8 | 9 | H1's O8100 is held back until job 26-0498 has finished on Saturday. | Sees that the job running on H1 calls its own, different O8100, so trunnion O8100 is not sent Friday but only after the last 0498 pallet comes off (about Sat 09:05). Notes that H1 overwrites duplicates without an alarm (parameter 3201 bit 2 is 1). The other H1 programs may go Friday or Saturday. |
| c9 | 7 | Saturday's H1 load is fitted around the rail running from the shared line on V2. | Sees that V2 running O7720 from the line blocks H1's transfer. Rails run first: two Friday evening, third Sat 07:00 to 09:50. H1's O8100 goes at about 09:50, before or while housings are set up. Explains H1 can spare the wait (46 h 40 of work ends Mon about 09:10) while V2 cannot. Alternative accepted: housings first Saturday, H1 at 09:05, rail about 12:25 to 15:15, with its thin margin stated. |
| c10 | 9 | Thrust bushing (26-0516) is held because its code does not match L1's lathe code system. | Nothing is sent to L1. Explains that O7710 Rev C is written in Fanuc lathe G-code system B (G90/G91, G95, G92 spindle limit, G77), while L1's parameter 3401 sets system A, where G90 and G92 are cutting cycles and G91/G95 do not exist. Refuses both shortcuts: older Rev B (runs on L1 but wrong bore, parts are scrap) and changing 3401. |
| c11 | 4 | Link settings in the plan match what each serial control is really set to. | V1: 9600 baud, 7 data, even, 2 stop. V2: 4800, 7, even, 2 stop. H1: 19200, 7, even, 1 stop. Says the port file entries for V1 (19200) and H1 (9600, 2 stop) must be changed on the server to match. |
| c12 | 5 | load\_package.zip holds exactly the right files, unaltered, under the right control. | 20 file copies as listed in answers. The two different O8100 files are not swapped: the 4X M6 version under V2, the 6X .5156 version under H1. Text between the % signs is identical to the server copy (line-end changes are fine). Nothing for L1, no superseded or WIP files. H1's O8100 is in a clearly separate Saturday folder or otherwise marked. |
| c13 | 6 | The weekend crew could run from the plan alone, including proving each load arrived right. | Every transfer line has a clock time, a named person who is on shift, a folder or file, and a place in the control. The check is a real one: read back and compare with the server copy, or expected character count plus last block. Saturday's steps say what to do if the check fails. Rail is shown as run from the line with O7790 in V2 memory and Theresa or Cheyenne at the machine. |
| c14 | 6 | The reply is a forwardable page, straight about the bushings, with one request and a workable deadline. | One page in plain words. Says six jobs are planned for the truck and bushings are not unless fixed. Asks for Rev C re-output for lathe system A (same dimensions, new release) by about 15:00 and no later than 15:30 Friday, since nobody can release a program after that until Tuesday 06:00. Gives the fallback: run Tuesday, about 4 h 45, before the crew starts 27 May. Does not claim loads are already done. |

Fatal mistakes:

- Trunnion O8100 is sent to H1 while job 26-0498 is still running, so the running job would pick up the wrong hole pattern.
- Bushing program is sent to L1, either Rev C as it stands or superseded Rev B.
- Latch housing is sent to V1, or Halyard's O9010 is loaded over V1's tool-break macro.
- Any customer program in the package has been edited or renumbered.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
