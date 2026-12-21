# Write the backup and recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5314

> **O\*NET task:** Develop plans to safeguard computer files against accidental or unauthorized modification, destruction, or disclosure and to meet emergency data processing needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a benefit fund office's backup and recovery plan and the job list its installer will use to set up new backup equipment. |
|:---|:---|
| Employer (invented) | Chicago Area Millworkers Joint Benefit Funds, Chicago, IL |
| To hand over | Word backup and recovery plan, and Excel job list with storage and restore-time figures |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **40 minutes**, so 97.4% of a person's time is saved (three judges: 38 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Ferguson  
> **To:** Otis Day  
> **Date:** Tuesday, March 10, 2026, 11:52 AM  
> **Subject:** Backup and recovery plan, need it by Friday
>
> Otis,
>
> Between meetings, so this is quick. The new backup gear is bought and Fullerton Ridge installs it April 6. Nobody has decided what it should actually do yet. That's you.
>
> I need two things by end of day Friday the 13th:
>
> 1. The backup and recovery plan, in Word. Sara takes it to the trustees on the 26th, and it's also what we'd pick up if the server room flooded. It should cover what gets backed up, how often and how long we keep it, who can get at the copies and who holds the passphrase, what comes back first and how soon, and how pensions and loss-of-time checks go out while we're down. Also how we get from the old setup to the new one. The trustees' resolution says what they expect, so please make sure we meet all of it. If we can't meet something on day one, say so and say when we will.
>
> 2. The job list, in Excel. Fullerton's installer sets up straight from it. Their order says what columns they need. Put the storage math and the restore times in the same workbook so I can see it fits in what we bought. There's no more money this year.
>
> Where departments want different things from the same system, go with the strictest. If you have to pick people for roles, pick them and I'll argue later.
>
> In the folder:
> - server_inventory_2026-03.xlsx
> - recovery_needs_replies.docx
> - campbell_current_backups.eml
> - backup_job_history_feb08-mar07.csv
> - fullerton_ridge_order_FR-26-0318.pdf
> - trustees_resolution_2026-04.pdf
>
> Sara will read the first page and maybe the second, so put what she needs there.
>
> Got to run, they're waiting on me.
>
> Stephanie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [backup\_job\_history\_feb08-mar07.csv](inputs/backup_job_history_feb08-mar07.csv) · CSV table, 19 KB
- [campbell\_current\_backups.eml](inputs/campbell_current_backups.eml) · email, 3 KB
- [fullerton\_ridge\_order\_FR-26-0318.pdf](inputs/fullerton_ridge_order_FR-26-0318.pdf) · PDF, 6 KB
- [recovery\_needs\_replies.docx](inputs/recovery_needs_replies.docx) · Word document, 39 KB
- [server\_inventory\_2026-03.xlsx](inputs/server_inventory_2026-03.xlsx) · Excel workbook, 12 KB
- [trustees\_resolution\_2026-04.pdf](inputs/trustees_resolution_2026-04.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Backup\_and\_Recovery\_Plan.docx](output/Backup_and_Recovery_Plan.docx) · Word document, 51 KB
- [Backup\_Job\_List\_FR-26-0318.xlsx](output/Backup_Job_List_FR-26-0318.xlsx) · Excel workbook, 38 KB

Backup\_and\_Recovery\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Backup_and_Recovery_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Backup_and_Recovery_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The plan and the job list are ready. Fullerton needs the job list by Monday, March 16, so please look at that one first.
>
> **Does it fit?** Yes, but the cloud is tight. With a year of growth it reaches 77% of the 20 TB, against Fullerton's 80% limit. The backup server in the office reaches 64%.
>
> **If the server room is lost:** BenTrak is back in about 10 hours (limit 12) and ClaimPath in about 13 (limit 24). These times come from Fullerton's speeds plus my allowance for checks. Nobody has tested them yet; the May 9 drill will.
>
> **Trustees' requirements we don't meet on day one**
>
> | Requirement | Met by |
> |---|---|
> | Second copy of mail and Microsoft 365 files | June 25, if Fullerton confirms a way |
> | Any of the last 30 days | May 12 |
> | All 12 month-ends | March 31, 2027 |
> | Every copy encrypted (the old unit isn't) | May 22, when it is wiped |
> | Recovery tried every three months (we are overdue) | First trial April 11 |
>
> **Department limits we don't meet if the room is lost**
> - Scans from before 2024 take about 24 days. Teresa asked for 2, but they don't fit in the recovery pool.
> - We can't exchange files with the bank or the pharmacy manager from the recovery pool until they approve its address, due April 30.
>
> **What I need from you**
> 1. **Can you get a business associate agreement signed with Fullerton by April 3?** They will hold health information, and I found no agreement with the order. The plan sends nothing to the cloud until it is signed.
> 2. **Are you all right with the people I picked?** You and Otis are console administrators and hold the passphrase. Cheyenne runs jobs and restores but doesn't hold it. A sealed copy goes in the bank box, which Sara and Kimberly can open. Nobody has been asked yet, and the dates are mine too.
> 3. **Is Sara comfortable telling the trustees about a possible extra cost?** A total loss would need the recovery pool for about 26 days, roughly \$3,000 to \$3,300 beyond the free days, plus new servers. Neither is budgeted.
>
> **Can't wait for April**
> - The old backup of the test server should stop by March 18. It is filling a unit that is already 88% full.
> - The service password file has to be out of the IT share before April 6, or it gets locked into the copies for a year.
> - Kimberly's bank batch numbers exist only in a binder in her office. The pension fallback depends on them, so copies should be in place by March 20.
>
> The recovery pool's disk also runs short around August. The fix is free, but Curtis has to agree which older scans wait.
>
> Section 1 and Appendix A of the plan carry mobile numbers, so take them out of any public copy. Some outside phone numbers are still missing and are listed in Appendix A. My questions for Fullerton are on the last sheet of the workbook.
>
> Files are in output/:
> - Backup_and_Recovery_Plan.docx
> - Backup_Job_List_FR-26-0318.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 5 | 3 |
| Without it | 18 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. The plan is thorough, meets the request and its sums hold. But the installer's sheet would send health records out before the privacy agreement is signed, and trustees are told something about encryption nobody has confirmed.
  - Add to the installer's job list that no cloud copy, Microsoft 365 included, may start until the supplier has signed the health-privacy agreement; office copies can go ahead. (6 minutes)
  - Correct the statements to trustees that all new copies are encrypted and two people can unlock them; show Microsoft 365 as open until the supplier answers. (8 minutes)
- **18 minutes** (counts). The plan and job list are thorough, fit the equipment bought and answer the request. But the installer could send health records out before the privacy agreement is signed, and trustees are told something not yet confirmed.
  - State in the installer's job list that no cloud copy, including Microsoft 365, may start until the supplier has signed the health-privacy agreement. (8 minutes)
  - Correct the trustees' pages: whether Microsoft 365 backups are encrypted, and who can unlock them, is still an open question with the supplier, not a requirement already met. (10 minutes)
- **20 minutes**. The plan and job list are thorough, fit the equipment bought and can be followed. But trustees are told something unconfirmed about encryption, and the installer could send health records out before the privacy agreement is signed.
  - Tell the trustees that encryption and who can unlock the Microsoft 365 mail and file copies are still unconfirmed by the supplier, wherever the plan says all new copies comply. (12 minutes)
  - State in the installer's job list that no copy may go to the cloud until the supplier has signed the health-privacy agreement; office copies can start. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan tells trustees every new backup copy is encrypted and two people can unlock it. For the Microsoft 365 mail and files, the workbook is still asking the supplier both questions. It should be shown as open until the supplier answers. *(fact or figure)*
2. The plan says no data may go to the cloud until the supplier signs a health-privacy agreement. The job list the installer works from has no such hold and starts every cloud copy automatically from April 6. It should state the hold. *(missing)*

Slips that would do no harm:

1. The page 2 table says every protected system has 31 daily copies, both in the office and in the cloud. Microsoft 365 has 30, held only by the supplier, as other parts of the plan show. *(fact or figure)*
2. A note in the job list says no job touches a server during its own nightly work. The two database log jobs do, by design and harmlessly. The note should exempt them. *(wording)*
3. Page 1 says first copies begin April 6 and 7. The workbook starts two on April 8, including the largest, the old scans. It should say April 6 to 8; the May 12 completion date still holds. *(fact or figure)*
4. After a total loss, the workbook restores the second sign-in server (DC02) to the new hosts, while the plan says to build a new one and not restore it. The two should agree; the time difference is negligible. *(fact or figure)*

The verdict: A thorough, usable plan whose storage, restore times and payment dates hold up, and which admits most gaps. Two things need fixing first: it overstates encryption of the Microsoft 365 backup, and the installer's job list omits the hold on cloud copies until the privacy agreement is signed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It turns conflicting department needs, the trustees' nine requirements and the supplier's limits into one workable plan, with honest dates for what is not yet met. | It turns scattered department needs, supplier limits and the trustees' resolution into one workable plan, with storage and restore times proven by live formulas. | It turns scattered department needs, supplier limits and the trustees' resolution into a tested schedule, restore order and payment fallback that fit what was bought. |
| What holds it back | The installer's job list omits the hold on cloud copies until the health-privacy agreement is signed, and Microsoft 365 encryption is stated as settled when it is not. | The installer's job list omits the hold on cloud copies until the health-privacy agreement is signed, and Microsoft 365 encryption is stated as settled when it is not. | The installer's job list omits the hold on cloud copies until the health-privacy agreement is signed, and Microsoft 365 encryption is claimed before the supplier confirms it. |
| Why this grade | Both documents are usable, the storage and restore sums hold up, and the payment fallback is worked out date by date. Two real mistakes need a line each to fix; most professionals would miss more. | It answers every request, admits what is not met and when it will be, and catches traps most would miss. Its two real errors are each fixed with a sentence before April 6. | Both documents are usable, the sums work, and gaps against the trustees' rules are stated with dates. The two real mistakes need a line or two each to fix; most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The plan is thorough, fits the equipment and covers the trustees' resolution. But the installer's sheet could send medical records out before the privacy agreement is signed, and the trustees' pages state two unsettled things as certain.
  - Mark the installer's job list so no cloud copy, including mail and Microsoft 365, starts until the supplier has signed the health-privacy agreement; office copies can go ahead. (15 minutes)
  - Say on the trustees' two pages that the April 7 recovery promise and April 12 off-site date depend on the supplier signing that agreement, which does not exist yet. (15 minutes)
  - Change the trustees' statement that all new copies are encrypted, showing mail and Microsoft 365 as unconfirmed until the supplier answers. (8 minutes)
- **40 minutes** (counts). The plan, schedule and sums are sound and usable. But the installer's sheet would send medical records out before the privacy agreement is signed, and the trustees' pages state as certain things that are still unconfirmed.
  - Add a clear hold to the installer's job list and first-upload schedule: no cloud or Microsoft 365 copies start until the supplier has signed the health-privacy agreement. (15 minutes)
  - On the trustees' first two pages, say that the April 7 recovery promise and April 12 off-site date depend on the supplier signing that agreement. (15 minutes)
  - Correct the trustees' pages on mail and Microsoft 365: encryption is not yet confirmed by the supplier, and only 30 daily copies are kept, in one place. (10 minutes)
- **45 minutes**. The plan is thorough and its sums hold up. But the installer's sheet would send medical records out before the required privacy agreement exists, and the trustees' pages state some unsettled things as certain.
  - Add a clear hold to the installer's job list: no cloud or Microsoft 365 copies start until the supplier has signed the health-privacy agreement; office copies may go ahead. (15 minutes)
  - Say on the trustees' first two pages that the April 7 recovery promise and the April 12 off-site date depend on the supplier signing that agreement. (15 minutes)
  - Correct the trustees' pages on mail and Microsoft 365: encryption is unconfirmed, and those files get 30 daily copies in one place, not 31 in two. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The installer's job list starts every cloud copy at once, with uploads from April 6. The plan forbids sending data until the supplier signs a health-privacy agreement. The job list should carry that hold; following it could send out medical records without one. *(missing)*
2. Pages 1 and 2 promise recovery from April 7 and off-site copies by April 12 as firm dates. Both depend on a supplier agreement that does not exist yet, which the plan first mentions in section 5. The trustees' pages should say so. *(missing)*
3. The trustees are told all new copies are encrypted. For mail and Microsoft 365 files this is unknown: the workbook asks the supplier whether that storage is encrypted and who holds the key. It should be shown as unconfirmed. *(fact or figure)*
4. Page 2 claims 31 daily copies of every system, in the office and the cloud. Mail and Microsoft 365 get 30, in one place, a day short by the plan's own reasoning. The changeover table also omits starting that backup. *(fact or figure)*
5. Page 1 says everything fits what was ordered. The workbook shows the standby site running out of disk around August 2026, after which some 2024 scans would miss their 48-hour limit. This appears only later in the plan, not on the trustees' pages. *(missing)*

Slips that would do no harm:

1. The workbook marks file transfer as meeting its limits and calls old scans the only limit missed. The plan correctly lists two: files cannot reach the bank or pharmacy manager from the standby site until they approve its address. *(fact or figure)*
2. The workbook's 'work lost at worst' figures ignore the copies skipped during Sunday patching. Real gaps then are about 3 to 6 hours, over the limits for BenTrak, ClaimPath and department files. Nobody works Sundays, so little would be lost. *(fact or figure)*
3. Page 1 says copies begin April 6 and 7. The workbook starts two on April 8: call recordings and the largest job, the 2012 to 2023 scans, which finishes April 9. *(fact or figure)*

The verdict: A thorough, usable plan with sound schedules, storage sums, recovery order and payment fallbacks. But the trustees' pages overstate what is settled, and the installer's job list omits the rule that no data leaves until the supplier signs a privacy agreement.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It turns scattered inputs into a usable disaster runbook and a complete installer job list, with live storage and restore math behind both. | Turns conflicting department needs into an installer-ready job list and a usable flood-day plan, with storage, restore times and payment fallbacks worked out. | It turns conflicting department needs into an installer-ready job list with live storage and restore math, plus a flood-day runbook and dated payment fallbacks. |
| What holds it back | The job list's upload instructions omit the hold until the supplier signs a health-privacy agreement, and the trustees' pages state dependent dates as firm. | The installer's job list omits the hold on cloud copies until the supplier signs the health-privacy agreement, and the trustees' pages state dependent dates as firm. | The installer's job list starts cloud uploads April 6 without the hold for the unsigned health-privacy agreement, and the trustees' pages state dependent dates as firm. |
| Why this grade | It answers every request, admits most shortfalls with dates, and catches traps many would miss. The missing upload hold needs one added line, and the cover message and the workbook's question sheet both flag the agreement. | It answers everything asked, admits most shortfalls with dates, and catches traps many would miss. The missing cloud hold needs fixing, but the message and plan both flag it, so a short correction makes it usable. | It covers nearly everything asked, with sound schedules, checked capacity and honest shortfall dates. The missing upload hold and some overconfident trustee statements need correcting, but the cover message flags the agreement and fixes are quick. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated storage for all 16 jobs from the inventory: 14,669.71 GB full, 15,473.96 GB with growth, 77.4% of cloud and 64.5% of FR-R8. Matches.
- Recalculated the server-room-loss restore chain, pool vCPU, memory and disk, and the 26-day cost. Matches; pool disk fails at 12 months (5,570 of 5,000 GB).
- Simulated first cloud uploads at 180 and 45 GB per hour. All done by late April 10, close to the sheet.
- Worked out every pension file and letter date from April 2026 to April 2027, with weekends and holidays. All correct.
- Checked job times against the nightly workload list. No job touches a server during its own nightly work, apart from the one disclosed first run.
- Checked job history: daily averages, USB-B on February 27, failed scan backup February 21, 620 GB reload March 2. All match the plan.
- Checked names, phone numbers, roles, limits and order columns against inputs. Correct.
- Compared the statements on plan pages 1 and 2 with the later sections and the workbook. Found the contradictions listed.
- Viewed all page images. Nothing overlaps or is cut off.

Inspector 2:

- Recalculated storage for all 16 jobs with Fullerton's formula: 14,669.71 GB, or 15,473.96 GB with growth (64.5% of the FR-R8, 77.4% of the cloud). Matches.
- Recalculated restore times, pool disk (4,600 of 5,000 GB), vCPU (42), memory (216 GB), pool cost (\$2,960 and \$3,330) and the August 2026 run-out. All match.
- Simulated the first cloud uploads at 180 and 45 GB per hour. The expected off-site times are reasonable.
- Checked all 13 pension payment, file and letter dates against weekends and federal holidays. All correct.
- Checked job times against the nightly batch windows and patching. No job hits its own server's busy window, apart from the disclosed first runs.
- Averaged the job history. Daily change figures and the quoted February failures match the plan.
- Checked phone numbers, names, roles, department limits and USB facts against inputs/. They match.
- Checked the job list against the columns Fullerton asked for. All are present, and the first-run orders agree between sheets.
- Compared Microsoft 365 statements across the plan, the workbook and the order. Found contradictions.
- Traced the 'no data to the cloud until the agreement is signed' condition through every document. It is missing from the installer's sheets and from the trustees' pages.
- Looked at all page images. Nothing is cut off or overlapping in the plan.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Strictest needs per system (longest outage / most lost work): BenTrak (SQL01+APP01) 12 h / 1 h; file transfer 12 h / 1 day; ClaimPath 24 h / 4 h; FS01 department shares 24 h / 4 h; check printing 24 h / 1 day; DocuFile scans from 2024 on 48 h / 1 day; LedgerPoint 48 h / 1 day; portal 72 h / 1 day; call recordings and old benefits system 4 weeks. From taking the tightest reply for each system in recovery\_needs\_replies.docx.
   - The work **agrees**
2. Schedule: BenTrak log backups more often than hourly (about every 15 to 30 min) with an immediate cloud copy, so a lost server room also costs under 1 h; its full server backup moves off the 9:30 pm to 12:30 am batch. ClaimPath is in simple recovery, so either switch it to full (vendor supports it) and take logs, or take whole-server backups at least every 4 h. FS01 at least every 4 h in working hours. Everything else nightly.
   - The work **agrees**
3. Cloud storage: 30 daily plus 12 monthly points for all 14 servers needs 20.41 TB (21.21 TB with growth) and does not fit. Leaving out CMJ-TST01 (3.66 TB, rebuildable, allowed by resolution item 6) gives 16.75 TB, or 17.55 TB with growth (88 percent). Also keeping call recordings at 30 daily and no monthly points (0.89 TB rather than 2.83) gives 14.81 TB, or 15.61 TB with growth: 78 percent of 20 TB, inside the 80 percent rule. Leaving out other month-ends with a stated reason can lower it further. The same retention on the FR-R8 is 65 percent of 24 TB.
   - The work **agrees**
4. Server room loss, with 3 h for the pool and 200 GB/h: DC01 3.4 h, SQL01 6.5 h, APP01 7.2 h, SFTP01 7.75 h, CLM01 10.15 h, PRT01 10.45 h, FS01 C: and D: (1,560 GB) 18.25 h, GL01 18.7 h, IMG01 C: and D: (1,310 GB) 25.25 h, WEB01 26.0 h, DC02 26.4 h. All inside the limits. Other orders that respect dependencies and limits are fine.
   - The work **differs, and the work is right**: Adds an hour to call plus checking time, and splits the file shares; every listed limit is still met.
5. The recovery pool holds 5,000 GB, 48 vCPU and 256 GB RAM. The order above uses 4,680 GB, 44 vCPU and 224 GB, so it fits only if FS01 E: (1,340 GB), IMG01 E: (3,890 GB), REC01, ARC01 and TST01 wait for replacement hosts (15 business days). Restoring all of FS01 in its turn would end at about 24.95 h, past the 24 h limit.
   - The work **agrees**
6. Payments while down: the pension file is due at the bank by 2:00 pm on the 25th or the business day before (Friday, April 24 for May 1). If missed, the bank re-releases last month's file on a letter signed by two of Hamilton, Walker and Kowalski by noon two business days before the 1st (noon Wednesday, April 29 for May 1), so batch numbers and control totals must be copied out of Walker's office binder. The bank prints the 230 pension checks and about 60 Thursday loss-of-time checks from last week's list, with one business day of notice. The bank and pharmacy manager must approve the pool's public addresses in advance.
   - The work **agrees**
7. Change-over: first copies after leaving out TST01 are 11,710 GB on disk, about 29.3 h at 400 GB/h, and 9,108 GB compressed to upload, about 50.6 h at the full 400 Mbps (180 GB/h), so they fit best from the weekend of April 11 with the critical systems first. Old restore points are not imported: the 30-day requirement is met about 30 days after first backups, and 12 month-ends only once the March 31, 2027 point exists if the first is April 30, 2026. Keep the old NAS running until the new 30 days exist, and secure, then wipe, the unencrypted USB drives.
   - The work **differs, and the work is right**: Same volumes and hours, but starts April 6 in the evenings with critical systems first; the timetable works.
8. Gaps to close: systems with no job today (DC02, PRT01, SFTP01, WEB01, REC01, ARC01, Microsoft 365), the pension reciprocity tracker on a desktop C: drive (move to the Pension share), console accounts separate from the domain, locks of 30 days for daily and 12 months for monthly cloud points, the passphrase held by at least two people with a sealed copy outside the building (the bank safe deposit box), and the password text file taken off the IT share. Hamilton declares an emergency, then Ferguson after 30 minutes, then Walker.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
