# Write a cotton warehouse's ransomware recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21774

> **O\*NET task:** Develop response and recovery strategies for security breaches.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a ransomware response and recovery plan for a Lubbock cotton warehouse, with a server-by-server recovery schedule for two cases: local backups intact, and local backups lost. |
|:---|:---|
| Employer (invented) | Blackwater Draw Technology (managed IT and security firm), Lubbock, TX, for its client Yellowhouse Cooperative Compress |
| To hand over | Word response and recovery plan with a one-page wall sheet, and Excel recovery schedule |
| Time a person needs from scratch | **30 hours** (three estimates: 29, 30, 30) |
| Left for a person after the AI | **55 minutes**, so 96.9% of a person's time is saved (three judges: 37 minutes, 55 minutes, 65 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Owens <jowens@yellowhousecompress.com>  
> **To:** Ethan Rahman <erahman@blackwaterdrawtech.com>  
> **Date:** Tuesday, August 11, 2026, 4:52 PM  
> **Subject:** ransomware plan before harvest (and before the board!)
>
> Hi Ethan,
>
> Hope you're staying cool. It was 103 at the scale house today.
>
> One of the gins that ships to us got locked up with ransomware last November and it took them three weeks to get straight. Kenneth has not stopped talking about it. And Rebecca says the insurance company wants a written plan before we renew. All we have is the old taped-up sheet (attached, don't laugh).
>
> So I need a real ransomware plan for us. If we get hit in the middle of the season, who does what in the first hours, how do we stop it, and how do we come back? I want to know what order things come back in and how long until trucks are moving again. Please work it two ways: once where the backups in our building are still good, and once where they got those too and all we have is the cloud copy. If we can't make the times the managers gave me, just say so and tell us what you'd do about it. I'd rather hear it now than in November.
>
> Oh, and please make page one something we can tape up in place of the old sheet, for the folks in the scale house and the office who aren't computer people.
>
> I need two things:
>
> 1. The plan, in Word. Kenneth and the managers will use it, the board sees it August 27, and Rebecca sends it on to the insurance company.
> 2. The recovery schedule, in Excel, server by server with the hours for both cases. Diane wants to be able to change a number and have the rest follow.
>
> Friday the 21st would be wonderful.
>
> Everything is in the folder. Diane did the systems list and network drawing, and Yasmin sent the backup report and June restore test. Kenneth has okayed who decides what.
>
> Thank you!! Sandra says hi and she has peaches for you.
>
> Judy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Computer\_emergency\_sheet\_2021.docx](inputs/Computer_emergency_sheet_2021.docx) · Word document, 36 KB
- [Cyber\_policy\_pages\_and\_renewal\_letter.pdf](inputs/Cyber_policy_pages_and_renewal_letter.pdf) · PDF, 5 KB
- [Department\_downtime\_notes.docx](inputs/Department_downtime_notes.docx) · Word document, 38 KB
- [Restore\_test\_2026-06-18.pdf](inputs/Restore_test_2026-06-18.pdf) · PDF, 5 KB
- [YCC\_backup\_report\_2026-08-10.xlsx](inputs/YCC_backup_report_2026-08-10.xlsx) · Excel workbook, 16 KB
- [YCC\_call\_list\_and\_decisions.xlsx](inputs/YCC_call_list_and_decisions.xlsx) · Excel workbook, 9 KB
- [YCC\_network\_diagram.pdf](inputs/YCC_network_diagram.pdf) · PDF, 38 KB
- [YCC\_systems\_list\_Aug2026.xlsx](inputs/YCC_systems_list_Aug2026.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [YCC\_Ransomware\_Plan.docx](output/YCC_Ransomware_Plan.docx) · Word document, 250 KB
- [YCC\_Recovery\_Schedule.xlsx](output/YCC_Recovery_Schedule.xlsx) · Excel workbook, 47 KB

YCC\_Ransomware\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="YCC_Ransomware_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="YCC_Ransomware_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy,
>
> The plan (Word, 14 pages) and the recovery schedule (Excel) are ready. Page one of the plan is the sheet to tape up. Please take the 2021 one down. It tells people to turn computers off, which destroys evidence the insurance company needs.
>
> **How long until trucks are moving again at Main** (Sandra's limit is 24 hours)
>
> | | Back at hour | Result |
> |---|---|---|
> | Backups in your building still good | 20.4 | Makes it, 3.6 hours to spare |
> | Cloud copy only | 29.4 | Misses by 5.4 hours |
>
> - **Other departments:** everyone else makes their time limit both ways.
> - **Lost records:** in the cloud case you could lose up to a day of bale records, about 8,100 bales at worst. Sandra's crew can key about 1,900 on top of regular work. Load sheets could also run a few hours past her one day.
> - **The good case is tight.** The insurance company's forensic firm can take up to 4 hours to start, and these hours don't include that wait. If they take all 4, Main misses by about half an hour. The plan has you calling the claim hotline in the first hour.
>
> **What I'd do about it**
> 1. Order the faster internet line at Main right after the August 27 board meeting. At only twice today's speed, Main is back at hour 23.3. I don't have a price.
> 2. Have Yasmin add the scale server and the 15-minute database backups to the cloud copy.
> 3. Ask Mesa Ridge whether we may restore onto a spare server while their firm works on yours. With the faster line, that brings Main to about hour 17.
>
> **For Diane:** change the yellow cells on the "Numbers" sheet and the rest follows, including the order of the servers.
>
> **Please check before the board sees it**
> - **My guesses:** Barbara's match against StapleDoc takes 2 hours, three clerks key lost bales, and one person at each site sets up handhelds. With only one clerk, receipts and shipping miss 48 hours in the cloud case.
> - **Never tested:** bringing the big database down from the cloud, or restoring the login and S: drive servers. I'd add all three to the September 14 test.
> - **Kenneth:** the board chair's phone number is blank. He should also name a third person to call the hotline if you're both out. I suggested Janet.
> - **Dates and deadlines:** the to-do and practice dates are my proposals. The state notice deadlines are from memory, so the breach lawyer needs to confirm them.
> - **Rebecca's copy:** it lists your weak spots, including old passwords and a file storage box nobody backs up. I left them in because the underwriter asked for honesty. Read section 12 before it goes to her. She needs it by September 4.
>
> Keep printed copies at home and in the trucks. The S: drive would be locked too.
>
> Tell Sandra hi, and thank her for the peaches.
>
> Files are in output/:
> - YCC_Ransomware_Plan.docx
> - YCC_Recovery_Schedule.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 4 | 3 |
| Without it | 35 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The plan, wall sheet and schedule are sound, and honest about the missed 24-hour limit. But the board and insurer would read too low a worst case, and one outside login into the bale database would go unchanged.
  - Tell the board and insurer up front that 8,100 lost bale records assumes the newest cloud copy is clean, and that each extra night back adds about 7,650. (15 minutes)
  - Add the BaleSight vendor's own remote-access login to the list of passwords changed after an attack, before that vendor is let back in. (5 minutes)
- **35 minutes** (counts). The plan and schedule are sound, honest and answer the request. But the board's worst-case loss figure is understated, one outside login is missed, and staff could be locked out of email. All are short fixes.
  - Tell the board and insurer that 8,100 lost bale records assumes the newest cloud copy is clean, and that a long-hidden attacker could push losses past 100,000. (15 minutes)
  - Add the bale software vendor's remote-access login to the list of passwords changed after an attack, before that vendor is let back in. (5 minutes)
  - Say who gives staff new email passwords after the reset, how, and by what hour, so the one-day email limit is really met. (15 minutes)
- **40 minutes**. The plan and schedule are sound, honest about the missed limit and fit to use. But the board and insurer would be told too small a worst loss, and two recovery steps have gaps. All are quick fixes.
  - Correct the claim that 8,100 bale records is the worst loss; say an attacker hidden over 14 days could cost over 100,000, wherever the figure appears in both files. (25 minutes)
  - Add the bale software vendor's remote-access login to the list of passwords changed after an attack, before that vendor is let back in. (5 minutes)
  - State who gives staff new email passwords after the reset, how and by what hour, so the one-day email limit is really met. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan tells the board that 8,100 bale records is the most they could lose. That holds only if the newest cloud copy is clean. If the attacker was inside over 14 days, which the plan counts as a cloud case, the loss could exceed 100,000. *(reasoning or advice)*
2. The list of passwords to change after an attack leaves out BaleSight's own remote-access login, which is always on and reaches the bale database. It should be changed before vendor access reopens, as the plan does for the scale vendor. *(missing)*
3. Email is marked as meeting its one-day limit, but the plan itself signs everyone out and resets their passwords. It never says who gives staff new email passwords, or when, so the limit is not shown to be met. *(missing)*

Slips that would do no harm:

1. The plan says a forensic firm taking its full 4 hours to start makes Main miss its limit by 0.4 hours. With the insurer called in the first hour, as planned, the added wait is at most 3 hours and Main is back at 23.4. *(reasoning or advice)*
2. The cloud-case table says 74 clerk-hours of catch-up typing. That adds the most lost records to the most paper tickets, which need attacks at different times of day. The most one attack could cause is about 64. *(fact or figure)*

The verdict: A strong, usable plan: the poster is clear, the recovery hours hold up, and the 24-hour miss is stated openly with sound fixes. It understates how many bale records could be lost, omits one vendor login, and assumes email stays available.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It works both recovery cases server by server, admits Main misses its limit by 5.4 hours from the cloud, and offers dated, costed-in-hours fixes. | It works out honest server-by-server recovery hours for both cases, says plainly that Main misses its limit, and gives dated, costed-in-hours fixes. | It works both recovery cases hour by hour, says plainly that Main misses its 24-hour limit by 5.4, and gives priced-in-hours fixes with owners and dates. |
| What holds it back | The board summary understates worst-case bale loss if the attacker was inside for weeks, and one vendor login is missing from the password-change list. | The board is told 8,100 bale records is the worst loss, though a long-hidden attacker could make it many times larger. | The board is told 8,100 bales is the worst loss, though an attacker inside for over two weeks could cost far more. |
| Why this grade | Everything asked for is here and usable: a clear wall sheet, who does what, honest recovery times and a live spreadsheet. The confirmed mistakes need short corrections but don't change the recovery order, hours or main advice. | It gives a usable wall sheet, clear roles, a live schedule and frank misses, tied closely to the files. The understated worst-case loss, one missed vendor login and email gap need short fixes, not a rewrite. | The tape-up page, plan and live schedule all work, follow the insurer's rules and admit the missed limit. The understated worst loss, one omitted vendor login and the email gap need short corrections, not a redo. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The plan, wall sheet and schedule are sound and answer the request. But two promises to the board and insurer are rosier than the facts, and one always-on outside login is missing from the password list. All are quick corrections.
  - Say in the plan and cover message that receipts for bales taken on paper may not be finished until about hour 50 in the cloud case, past the 48-hour limit. (20 minutes)
  - Tell the board that the faster internet line alone misses Main's 24-hour limit, at about hour 26 to 27, if the insurer's investigators take their allowed four hours to start. (12 minutes)
  - Add the BaleSight support company's remote login to the list of passwords to change, before its access is reopened. (5 minutes)
- **55 minutes** (counts). The plan is thorough, clear and honest about the main miss. But the board and insurer would see two recovery times that look safer than they are, and one always-on outside login is missing from the reset list.
  - Tell the board, wherever hour 23.3 appears, that the faster line alone misses 24 hours if the insurer's forensic firm takes its full 4 hours to start. (15 minutes)
  - Add BaleSight support's remote login to the list of passwords to change, to be reset before that vendor is let back in. (5 minutes)
  - Explain that hour 42 is when receipts restart in the cloud case, and that receipts for bales taken on paper come later, around hour 50 or beyond. (25 minutes)
  - Correct the workbook's two spare-server rows so a forensic wait typed on the Numbers sheet is not counted twice, then check the results. (10 minutes)
- **65 minutes**. The plan is thorough, clear and honest about the main shortfall. But two recovery times the board and insurer will rely on look safer than they are, one outside login is missed, and one spreadsheet input gives wrong answers.
  - Tell the board that the faster internet line alone still misses Main's 24-hour limit, at about hour 26 to 27, if the insurer's investigators take their allowed four hours to start. (15 minutes)
  - Say that hour 42 for receipts covers only re-keyed lost bales; bales taken on paper could wait until about hour 50, past the 48-hour limit, and adjust the results shown. (35 minutes)
  - Add BaleSight support's remote login to the list of passwords changed after an attack, before vendor access is reopened. (5 minutes)
  - Correct the spare-server rows in the workbook so a typed investigator wait is not added to the four hours already allowed, then recheck the results. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The board is told a faster internet line brings Main back at hour 23.3, inside the 24-hour limit. If the insurer's forensic firm uses its allowed 4 hours to start, it is about hour 26 to 27, a miss. The plan never says so. *(reasoning or advice)*
2. The plan says receipts are back at hour 42 in the cloud case. That counts only keying lost bales. Receipts for thousands of bales taken on paper must wait for more keying, to about hour 50 or later, and the plan does not say so. *(reasoning or advice)*
3. The list of passwords to change after an attack leaves out BaleSight support's remote login, which is always on and reaches the main database server. It should be reset before vendor access reopens, as the other vendor's login is. *(missing)*
4. In the workbook's spare-server rows, a forensic wait typed on the Numbers sheet is added to 4 hours already allowed for it. Entering 4 wrongly turns a result that meets the limit (22.9) into a miss (26.9). *(does not work)*

Slips that would do no harm:

1. The What if sheet's combined receipts and shipping column checks only the receipts limit. Outside the season shipping has the shorter limit, 48 hours against 72, so the sheet can say "Makes it" when shipping misses. *(does not work)*
2. The plan says a full 4-hour forensic start makes Main miss by 0.4 hours with good local backups. With its own hotline call by hour 1, the firm starts by hour 5 and Main is back at about 23.4, just inside 24. *(reasoning or advice)*
3. The 74 clerk-hours of catch-up keying adds two worst cases that cannot happen in the same attack. The real worst total is about 63 hours, so the figure is overstated but on the safe side. *(fact or figure)*

The verdict: A clear, usable plan with a good tape-up page, sound recovery hours and an honest statement that the cloud-only case misses 24 hours. But it oversells the faster internet line, understates receipt delays for paper bales and omits one vendor login from the resets.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives an honest hour-by-hour recovery order for both cases, says plainly where Main misses its limit, and names fixes with owners and dates. | It works out both recovery cases server by server from tested speeds, says plainly that Main misses its limit, and offers dated, practical fixes. | It gives plain, honest recovery times for both cases, says where Main misses its limit, and assigns named fixes backed by a live schedule. |
| What holds it back | The board is told a faster line brings Main back inside 24 hours, without being warned that a slow forensic start would still cause a miss. | The faster-line fix is shown as meeting 24 hours without saying a slow forensic start would break it, and one vendor login reset is missing. | The board is told a faster line brings Main back inside 24 hours, without saying a slow forensic start would still cause a miss. |
| Why this grade | It answers everything asked, with a usable wall sheet, clear roles, sound recovery hours and a working spreadsheet. A few optimistic claims and one missed vendor password need fixing, but most professionals would deliver less. | Judy gets a clear wall sheet, an honest plan the board and insurer can use, and a live spreadsheet. The missed caveats and the vendor login need fixing, but most professionals would leave larger gaps. | It delivers a usable wall sheet, a full plan and a working schedule, and is candid about shortfalls. A few optimistic hours and one missed vendor login need fixing, but most professionals would hand in less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both schedules from the restore test, backup report and systems list. All ten server ready times, handheld times and department times match the submission (Main 20.4 local, 29.4 cloud).
- Recalculated the workbook in LibreOffice with 12 changes (firm wait, speeds, server order, SCALE01 cloud copy, clerks, sizes, season). The two schedules and Summary follow correctly with no errors. The FIX 2 rows on What if go wrong when a forensic wait is entered.
- Checked the plan's headline fix (cloud at 120 GB an hour) with the policy's 4-hour forensic start: Main is back at hour 27.25, not 23.3.
- Checked the bale and keying figures by simulating every hit time: 8,080 lost bales and 10,437 paper bales are each right alone, but they cannot both happen in one attack.
- Checked the receipts formula: it counts only the lost bales, not the bales taken on paper.
- Compared names, phone numbers, decision rights, policy terms and personal-record counts with inputs/. No errors found.
- Checked the Texas, New Mexico and Oklahoma notice rules against general knowledge. They are right and flagged for the lawyer to confirm.
- Looked at page 1, the chart and all 14 plan pages. They are readable and match the tables.

Inspector 2:

- Rebuilt the local and cloud schedules from the inputs (one restorer, one checker, 240 and 60 GB an hour): Main 20.4 and 29.4, outside sites 19.8 and 30.4, FS01 28.8 and 74.2. All match.
- Recalculated the workbook in LibreOffice with changed season, clerks, forensic wait, server order and SCALE01 cloud copy. The schedules follow and a wrong order is flagged. One What if column uses the wrong limit.
- Checked lost-bale and keying arithmetic (8,080 bales, 10,437 paper bales, 74 clerk-hours, 1,912 absorbable). Correct.
- Compared decision table, call list phone numbers, policy terms and personal-data counts with the inputs. They match.
- Compared the list of passwords to change with the Accounts sheet. The BaleSight vendor VPN login is missing.
- Checked the forensic firm's 4-hour start against the plan's own timeline. The wait is double counted by an hour, and it is left out of the cloud fix.
- Looked at plan pages 1 to 13 as images. Page one is readable and fits one page, and the chart matches the table.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. No restore can begin before hour 12.5: 2.0 h containment + 6.0 h forensic copies and written release + 3.0 h HV01 rebuild + 1.5 h BKP01 rebuild, one after the other (restore test section 3). Restore speeds are 240 GB/h from REPO01 and 60 GB/h from the cloud copy.
   - The work **agrees**
2. Restore order follows the dependencies: DC01, SQL01, WMS01, then SCALE01, RF01 and PRT01 (receiving at Main), then RDS01 (Brownfield and Ralls), EWR01 (receipts and shipping), ACCT01, FS01. DC02, HV02 and NVR01 are rebuilt, not restored. Small swaps within a tier are fine.
   - The work **agrees**
3. Local backups good: 3,680 GB in total, 15.3 h of restore time. With one restore stream and one checker, receiving at Main is back at about hour 19.1 (limit 24, met), outside sites 19.8 (limit 36), receipts and shipping 20.6 (limit 48), payroll and accounting 21.3 (limits 72 and 120), FS01 28.8 (limit 120). Every limit is met. A slightly different order moves these by an hour or so.
   - The work **differs, and the work is right**: Server times match; the work adds re-enrolling handhelds and the receipts match, giving 20.4 and 22.6. All limits still met.
4. Cloud copy only: receiving at Main is back at about hour 28.1, about 4 h past the 24 h limit. No restore order fixes this: in the order above, SQL01 alone (600 GB, 10 h) finishes restoring at hour 23.8 and checking at 25.3. Other functions meet their limits: outside sites 30.4 (36), receipts and shipping 31.3 (48), ACCT01 33.9 (72), FS01 74.2 (120).
   - The work **differs, and the work is right**: Server times match; adding handhelds makes Main 29.4, and keying lost bales first makes receipts 42.2.
5. SCALE01 is not in the cloud copy job (ticket BDT-20817), so in the cloud case it is a 3.0 h vendor reinstall, which can run beside the other restores, plus its 30 minute check. It should be added to the cloud copy before October 1.
   - The work **agrees**
6. Data loss: about 15 minutes of SQL data from REPO01 logs, inside the 4 h limit. From the cloud copy it is up to about a day, or roughly 27 h if the attack lands just before the copy finishes, because SQL logs never leave REPO01. That misses the 4 h limit. A full heavy day is 7,650 bales, about 31 clerk-hours at 250 bales an hour. The fix is to send SQL logs off site during the day.
   - The work **agrees**
7. Sound ways to close the cloud-case gap include the 1 Gbps fiber upgrade (about two weeks to turn up). On the same schedule roughly 90 GB/h of real throughput or better brings Main under 24 h, so 200 Mbps cannot do it and 1 Gbps should. Alternatives are clean standby hardware so restores start during the forensic hold, or diverting about 15 trucks a day to the outside sites. Any gain needs proving in the September 14 week test.
   - The work **agrees**
8. Duties that must appear: call the Mesa Ridge hotline the same day and no later than 48 h (telling the broker does not count); no wiping or restoring until the forensic firm's written release; no extortion payment without the insurer's written consent and the board chair and Kenneth Berry together; disconnect but do not power off, which reverses the 2021 sheet. Personal data covers 412 employees and 2,140 growers (1,956 Texas, 163 New Mexico, 21 Oklahoma), so if it was taken, Texas law calls for notice to individuals within 60 days and to the Attorney General within 30 days (250 or more Texans), with breach counsel handling the other states.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
