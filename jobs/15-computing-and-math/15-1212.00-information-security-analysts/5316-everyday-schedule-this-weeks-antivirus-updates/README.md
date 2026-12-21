# Schedule this week's antivirus updates

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5316

> **O\*NET task:** Monitor current reports of computer viruses to determine when to update virus protection systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a week of malware reports for a barge company, decide which computers need antivirus updates and when, and tell the terminals and boats. |
|:---|:---|
| Employer (invented) | Ludlow Bend Barge & Terminal Co., Cincinnati, OH |
| To hand over | Updated antivirus log workbook and one-page notice to terminals and boats |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: 5 minutes; Muse Ember: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joseph Brown <jbrown@ludlowbendbarge.com>  
> **To:** Delia Ryan <dryan@ludlowbendbarge.com>  
> **Date:** Thursday, August 13, 2026, 8:12 AM  
> **Subject:** This week's virus reports and what we update
>
> Morning Delia,
>
> Can you do the Thursday virus review today? Corvane's bulletin, the IWISG flash and the OVCW digest are all attached. The IWISG one is a bit close to home, so I'd like the first updates going out tonight.
>
> I held last night's push to the servers and control PCs when Corvane pulled that bad build. It turns out only the one build was affected, so you're clear to release again.
>
> What I need by the end of the day:
>
> 1. **The update log, filled in for week 33 (.xlsx).** Same file, same tabs. Every threat in the three reports gets a call. The schedule should show what goes to which group or boat, which version, and when it starts and finishes. List the PCs that need someone to chase them, and bring the open ones from earlier weeks up to date.
> 2. **A one-page note to George and Gloria (.docx)** that I can forward as is. What's happening on their control PCs and boats, when, and what they need to do. They're not IT people, so keep it plain.
>
> Please work the old 7.2 engines into the schedule too. Support runs out at the end of the month and I'd rather not find out on September 1 that we missed some. You have my OK for the server restarts, just pick the Sunday.
>
> The console export is from 6:30 this morning and Gloria's lineup is from 6:00. The terminal maintenance windows are on the second tab of that one. Our update standard is in there too.
>
> Miguel's around tonight and all next week if you need him on a boat or at a terminal. Aisha's desk can take the office PCs.
>
> Thanks!  
> Joseph

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IS-14\_antivirus\_update\_standard.docx](inputs/IS-14_antivirus_update_standard.docx) · Word document, 38 KB
- [IWISG\_flash\_2026-031.eml](inputs/IWISG_flash_2026-031.eml) · email, 2 KB
- [OVCW\_digest\_2026-08-12.txt](inputs/OVCW_digest_2026-08-12.txt) · text, 2 KB
- [av\_update\_log\_2026.xlsx](inputs/av_update_log_2026.xlsx) · Excel workbook, 12 KB
- [boat\_and\_terminal\_lineup\_2026-08-13.xlsx](inputs/boat_and_terminal_lineup_2026-08-13.xlsx) · Excel workbook, 7 KB
- [corvane\_console\_export\_2026-08-13.csv](inputs/corvane_console_export_2026-08-13.csv) · CSV table, 31 KB
- [corvane\_release\_notes\_2026-08-13.pdf](inputs/corvane_release_notes_2026-08-13.pdf) · PDF, 6 KB
- [corvane\_threat\_bulletin\_2026-W33.pdf](inputs/corvane_threat_bulletin_2026-W33.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [av\_update\_log\_2026.xlsx](output/av_update_log_2026.xlsx) · Excel workbook, 22 KB
- [note\_to\_George\_and\_Gloria\_2026-08-13.docx](output/note_to_George_and_Gloria_2026-08-13.docx) · Word document, 38 KB

note\_to\_George\_and\_Gloria\_2026-08-13.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_George_and_Gloria_2026-08-13.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Joseph,
>
> The week 33 update log and the one-page note to George and Gloria are done. Please forward the note before 18:00, because the first pushes and the USB locks on two boats start then. Everything in the schedule is planned; nothing has been released yet.
>
> **The two that matter**
> - **TowLine (Corvane calls it Grainlatch) and the USB worm (Pallbind) are both Emergency.** The deadline is Friday 17:00.
> - **Tonight:** all 14 control PCs, the two dispatch remote desktop servers, and seven boats. Six of those are by satellite, and Sayler Park updates at the dock. Big Bone follows Friday morning at North Bend.
>
> **What will miss Friday**
> - **Rabbit Hash** (all three PCs) and the **Fern Bank chart PC** are too far behind to update by satellite. Their USB ports are locked until they dock, on Tuesday, August 18 and Saturday, August 15. Rabbit Hash's outside email attachments are held too.
> - **PCs not reporting:** ten office and terminal PCs, including one Mac, can't update until they turn up.
> - **Point Pleasant** is powered off and gets done August 28, before she goes back to work.
>
> **Not a full rerun of last night's push**  
> Our standard says a held push isn't rerun. The other 20 servers aren't open to either Emergency threat, so they go in the regular push on Wednesday, August 19.
>
> **Old 7.2 engines: 29 in all, 28 with a date**
> - **Servers:** the four restarts are Sunday, August 23. August 16 is too short notice and August 30 is in month-end close.
> - **No date yet:** LB-LT-118, missing since July 22.
> - **No spare time:** the last four Sedamsville control PCs go on August 30, one day before support ends.
> - **Show as current but miss TowLine:** five office and terminal PCs. Aisha has them by Friday.
>
> **Customer file drop server (LB-SFTP01)**  
> It faces the internet and has been stuck on an old build since August 6. Aisha repairs it today, and it needs a break-in check as well.
>
> **Questions for you**
> 1. Can Miguel work Friday morning, August 14, and Sunday, August 16? You said tonight and all next week, so I assumed yes. I also have him on August 22, 23, 28 and 30.
> 2. Can you ask George for a spare slot on Monday evening, August 31? Without it, a failed upgrade on August 30 leaves that control PC without new virus updates from September 1.
>
> Delia
>
> Files are in output/:
> - av_update_log_2026.xlsx
> - note_to_George_and_Gloria_2026-08-13.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 9 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every threat gets a sound decision, every old engine is scheduled and the dates fit the boats and terminals. The note is plain and fits one page. Its small gaps would not change what anyone does.
- **Nothing** (the middle answer). Every threat has a decision, every old engine is scheduled before support ends, and the note is clear enough to forward. The remaining slips concern one boat's routine dock update, overnight restarts and one missing laptop; none changes what people do.
- **Nothing**. Every threat has a call, every old 7.2 engine is scheduled, and the note is plain and fits one page. The gaps are small: Queens Bend's crew has nothing to do, and the servers restart overnight on a Sunday.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **9 minutes**
  - Add a Queens Bend row to Gloria's boat table: Monday 17 August, 11:00 to 18:00, North Bend, all three PCs update at the dock, nobody needs to come aboard. (4 minutes)
  - Move the server restarts out of the Silver Grove row into their own row: Sunday 23 August, 01:00 to 05:00, Cincinnati office, possibly affecting all three terminals; keep to one page. (5 minutes)
- **9 minutes** (counts)
  - Add a Queens Bend row to Gloria's boat table: Mon Aug 17, 11:00 to 18:00, North Bend, all three PCs update at the dock, nobody comes aboard. (4 minutes)
  - Move the server restarts out of the Silver Grove row into their own Sunday Aug 23, 01:00 to 05:00 row, saying these Cincinnati servers may affect all three terminals. (5 minutes)
- **11 minutes**
  - Add a Queens Bend line to Gloria's boat table: second update at North Bend, Monday August 17, 11:00 to 18:00, nobody going aboard. Keep the note to one page. (5 minutes)
  - Move the server restarts out of the Silver Grove row into their own row: Sunday August 23, 01:00 to 05:00, Cincinnati office, brief interruptions possible at all three terminals. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note never says when or where the boat Queens Bend gets her second update, only that it happens "at the dock". The schedule has it at North Bend on Monday 17 August, 11:00 to 18:00, and Gloria should be told that. *(missing)*
2. The note puts the restarts of the scale ticket, time clock, camera and print servers in the Silver Grove row. These are shared servers in the Cincinnati office, so George is not told that the other terminals could be affected too. *(layout or craft)*

Slips that would do no harm:

1. The schedule gives the missing laptop LB-LT-118 until 31 August, although it is marked Emergency. The deadline is 17:00 on Friday 14 August, as the log's own follow-up tab shows. The laptop is offline and will be restricted when it returns, so the risk is small. *(fact or figure)*

The verdict: The threat decisions, software versions and update timetable are sound and cover every computer that needs work. The one-page note is plain and usable, but it omits one boat's dock date and makes company-wide server restarts look local to one terminal.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches that old 7.2 engines look current but miss the email virus, and schedules every one before support ends. | It catches that old-engine PCs look current but miss the barge-email virus, and schedules every one around terminal windows and boat calls. | It finds every old 7.2 engine and gives each one a workable date, a version its system supports, and the right person. |
| What holds it back | The note omits Queens Bend's dock time and place, and lists shared server restarts under one terminal only. | The forwardable note omits when and where Queens Bend gets her second update and makes shared office server restarts look like a Silver Grove matter. | The forwardable note omits when and where Queens Bend docks, and makes shared server restarts look like a Silver Grove matter only. |
| Why this grade | Every threat gets a sound call, and the schedule respects boat calls, satellite limits, test periods and maintenance windows. Most professionals would miss some of these traps. The note's two gaps are real but quickly fixed. | The log makes a sound call on every threat, follows the company's own rules and avoids traps most would miss. The note has two small information gaps, each fixable with one added line before forwarding. | The log makes the right call on every threat, respects boat, terminal and server limits, and catches traps many would miss. The note is plain, one page and nearly ready to forward, needing two small wording fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dates, versions and boat calls I checked fit the company's rules, and the note can be forwarded. One missing laptop's schedule line shows a late deadline, but the chase list has it right and the laptop stays restricted until fixed.
- **Nothing** (counts). The plan fits the reports, company rules and boat times, and the note can be forwarded. One missing laptop has a wrong date in the schedule, but the chase list has it right and the laptop stays restricted until fixed.
- **Nothing**. Calls, dates and versions match the reports and company standard, and the note can be forwarded as is. One missing laptop has a loose schedule date, but the follow-up list gives the right deadline and steps.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The schedule marks missing laptop LB-LT-118 as Emergency but gives it until August 31 and lists only the program upgrade. The deadline is Friday, August 14, as the follow-up tab says, and it needs virus definitions too. *(fact or figure)*

The verdict: The log and note are sound and ready to use: threat calls, versions, boat and terminal timings and old-engine upgrades all match the source files. The only slip is a wrong finish date for one missing laptop, which holds nothing up.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It turns three threat reports and 244 machines into a dated, rule-compliant schedule, catching PCs that look current but still miss the main threat. | It spots PCs that look up to date but still miss the email virus, and fits every update to real dock times and maintenance windows. | It catches that old-engine PCs look current but miss the main threat, and fits every fix to boat calls, maintenance windows and company rules. |
| What holds it back | The missing laptop LB-LT-118 carries an August 31 finish in the schedule though its emergency deadline is August 14. | The one-page note is dense for non-IT readers, and one missing laptop has a looser deadline in the schedule than in the follow-up list. | The schedule gives missing laptop LB-LT-118 an August 31 finish, though its Emergency deadline is August 14, and the one-page note is dense. |
| Why this grade | Every threat gets a sound decision, boats and control PCs get workable dates, old software is tracked, and the one-page note is plain and ready to forward. Only a trivial date mismatch was found. | Every threat gets a sound call, all 29 old engines are accounted for, and the hidden traps in the files are handled. The manager could forward the note and start tonight; the only slip is harmless. | Every threat is rated under the company's own rules, and all 29 old engines are accounted for. Boat and terminal timings work, and the note can be forwarded as is. Only one harmless date slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out from the console export who is open to each threat, by build and engine. All counts match: Grainlatch 15 OFF-WKS, 6 TRM-OPS, 10 wheelhouse, 21 BOAT-OPS. Pallbind 14 control PCs, 3 TRM-OPS, 7 boats (21 PCs), 7 OFF-WKS.
- Checked each call (No action, Routine, Expedited, Emergency) and due date against IS-14 sections 2 and 3: correct, including TowLine = Grainlatch and Copperwren kept at Expedited without the rapid release build.
- Checked build choice: 26.224.03 is the newest certified build over 24 hours old at 18:00 on 13 Aug. Shore Wi-Fi boats correctly take the current certified build.
- Recalculated days behind and package sizes per boat against the 50 MB satellite limit: Rabbit Hash, Big Bone and the Fern Bank chart PC need 412 MB, and Dry Ridge and Fern Bank need 36 MB. All handled correctly.
- Counted 7.2.x engines: 29 (14 control, 4 server, 5 boat, 4 office, 2 terminal). All are in the schedule, and 28 have dates. LB-SCALEDB correctly goes to 7.3.5 on Server 2012 R2.
- Checked engine dates against maintenance windows, boat calls, month-end freeze, 3-day server notice and the two-day pilot wait: all comply.
- Checked Miguel's bookings for clashes: none. The dates beyond what Joseph offered are raised in the message.
- Compared follow-up rows with the export: all 10 PCs not reporting, 8 UPD-118 machines and 7 PCs on the withdrawn build are listed. Older open rows are updated and earlier history is kept.
- Compared the schedule's Finish by dates with the follow-up Due dates: they conflict for LB-LT-118.
- Checked the note against the schedule and lineup: dates, places and boats agree. It fits on one page and is readable.
- Checked the claims in the message (14 control PCs, seven boats, six by satellite, ten not reporting, 29 engines): all true.

Inspector 2:

- Recounted who is open to each threat from the console export (244 PCs): Grainlatch 15 office, 6 terminal, 10 wheelhouse, 2 RDS, 14 control and 21 boat-ops PCs; Pallbind 7 boats, 14 control and 3 terminal PCs. All match the log.
- Checked every call (Emergency, Expedited, Routine, No action) and due date against IS-14 sections 2 and 3: correct, including Pallbind raised above Corvane's Medium and Tarnhook/Mossgate lowered from Critical.
- Checked the build choice: 26.224.03 is over 24 hours old at 18:00 on 13 Aug and 26.225.01 is not. Shore Wi-Fi boats get the current build. The rapid release is correctly not used.
- Recalculated satellite package sizes by days behind: Dry Ridge 11 days and Fern Bank 8 days (36 MB), four boats at 7 days or less (14 MB). Rabbit Hash 28 days and the Fern Bank chart PC 17 days need 412 MB. All correct.
- Counted the 7.2.9 engines: 29 in all, 28 with scheduled dates. Target versions match each operating system, including 7.3.5 for Server 2012 R2.
- Checked engine dates against terminal windows, server notice and month-end rules, boat arrival and departure times, and the two-business-day pilot wait: all fit.
- Checked Miguel's bookings for clashes: none found.
- Compared PC follow-up rows with the export: builds, engines and check-ins match, all 10 non-reporting office/terminal/Mac PCs, 8 UPD-118 errors and 7 PCs on the withdrawn build are listed, and older open items are updated.
- Compared the workbook with the original: same tabs, earlier history kept, only open or held rows updated.
- Checked the note against the schedule and its page image: one page, dates, times and places agree, readable, plain language.
- Checked the message's figures (seven boats tonight, ten PCs not reporting, 20 other servers, 29 engines): all agree with the files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 5 minutes**. The schedule gives the missing laptop an incorrect emergency deadline and omits its needed definition update.
  - Correct LB-LT-118’s schedule to show the August 14 deadline and both definition and engine updates once found. (5 minutes)
- **Muse Ember (Meta): 5 minutes**. Otherwise the log and note are detailed and consistent. Only this row would mislead Aisha past the Emergency Friday deadline and omit needed definitions, so fixing it makes the work usable.
  - Correct schedule row P-26-118 for LB-LT-118: finish by Fri 14 Aug 17:00 not 31 Aug, and add virus definitions alongside engine upgrade to 7.4.2. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calls for the 10 distinct threats (TowLine in the IWISG flash is Grainlatch: same SHA-256 and alias). Emergency: Grainlatch (email, hit two barge lines, leads to ransomware) and Pallbind (USB, hit a bulk terminal, destroys project files), despite Corvane's Medium rating for Pallbind. Expedited, due Tue 18 Aug: Copperwren (web-exposed Windows groups), Quillsnare (only LB-MAC-03 is behind), Mossgate (only LB-SFTP01, internet SSH, is behind). Routine: Tarnhook (SQL not open to the internet, despite the Critical rating). No action: Harrow9, Dunfell, Tollfish, SignPost. For groups with the way in closed, Grainlatch, Pallbind and Copperwren are Routine.
   - The work **agrees**
2. Build for tonight's released pushes is 26.224.03: the newest certified build at least 24 hours old (released Wed 12 Aug 15:40). 26.225.01 is too new, 26.224.01 is withdrawn, and the rapid release 26.225.R1 is not justified because Copperwren is not an Emergency and certified 26.226.01 is due Fri 14 Aug.
   - The work **agrees**
3. Control PCs (TRM-CTL, all 14 on 26.188.02, below Pallbind's 26.219.01) are an Emergency and cannot wait for the 9 September push: SED-SCL02 (PILOT) after gates close at 18:00 tonight, two-hour soak and test ticket, then the other 13 from about 20:00; finished by 17:00 Fri 14 Aug.
   - The work **agrees**
4. Windows servers: LB-RDS01 and LB-RDS02 are an Emergency tonight (email and web use, on 26.216.02) and need a second push with 26.226.01 or later by Tue 18 Aug. The other 20 servers wait for the regular push on Wed 19 Aug at 22:00.
   - The work **agrees**
5. Boats by satellite tonight 22:00 to 04:00 (6 boats, 50 MB limit): Laughery Creek, Little Miami, Moscow Landing and Queens Bend 14 MB each; Dry Ridge and Fern Bank 36 MB each. Fern Bank's chart PC MV-FNB-NAV (26.207.01, 17 days behind) needs the 412 MB package at North Bend Sat 15 Aug. At a terminal: Sayler Park tonight 21:00 Sedamsville (satellite down), Big Bone Fri 14 Aug 05:30 North Bend, Rabbit Hash Tue 18 Aug Silver Grove, Point Pleasant Fri 28 Aug before returning to work. Four Mile's definitions are already current.
   - The work **agrees**
6. Interim protection for boats that miss 17:00 Fri 14 Aug: Rabbit Hash gets the USB lock on all three PCs and external attachments held on its mailbox until 18 Aug; MV-FNB-NAV gets the USB lock until 15 Aug. Wheelhouse PCs still away from a terminal (Laughery Creek, Little Miami, Dry Ridge, Moscow Landing, and Big Bone or Four Mile if they left without it) need a second satellite push for Copperwren, 26.226.01 or later, by 18 Aug.
   - The work **agrees**
7. Engine 7.2.9 is on 29 computers: OFF-WKS 4, TRM-OPS 2, SRV-WIN 4, TRM-CTL 14, boats 5. LB-WS-023, LB-WS-058, LB-LT-121, NBD-PC06 and SLG-PC02 show current definitions but are still open to Grainlatch, so they need 7.4.2 by 17:00 Fri 14 Aug; LB-LT-118 is not reporting. Servers on Sun 23 Aug 01:00 to 05:00 (16 Aug is under 3 business days' notice, 30 Aug is in the freeze): LB-PRT01, LB-CAM01, LB-TIME01 to 7.4.2 and LB-SCALEDB (Server 2012 R2) to 7.3.5. Control PCs to 7.4.2: SED-SCL02 pilot Sun 16 Aug, North Bend 5 Sat 22 Aug, Silver Grove 4 Sun 23 Aug, other 4 at Sedamsville Sun 30 Aug. Boats at a terminal: MV-FMI-ENG tonight before 06:00 Fri (or about 26 Aug), MV-BGB-ENG 14 Aug, MV-RBH-WHL 18 Aug, MV-MSL-ENG 20 Aug, MV-PTP-ENG 28 Aug.
   - The work **agrees**
8. PCs to chase. UPD-118 repair (cvctl defs reset, then full update): LB-WS-017, LB-WS-038, LB-WS-052, LB-LT-112, LB-LT-139, SED-PC07, SLG-PC05 by Fri 14 Aug 17:00, and LB-SFTP01 by 18 Aug with an authorized\_keys check. Not reporting, to Update First: LB-LT-104, 109, 118, 126, 131, 147, LB-WS-061, NBD-PC11, SED-PC16, LB-MAC-03. Confirm seven PCs last seen on withdrawn 26.224.01 move on: LB-WS-009, LB-WS-044, LB-LT-133, SED-PC03, SED-PC12, NBD-PC02, SLG-PC09; SED-PC03 and NBD-PC02 have a quarantined item to check.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
