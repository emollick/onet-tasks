# Schedule the March website update round

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14740

> **O\*NET task:** Implement updates, upgrades, and patches in a timely manner to limit loss of service.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan a month of server and website updates for a maple producers' cooperative, with a line-by-line schedule for the night engineer and a plain notice for members. |
|:---|:---|
| Employer (invented) | Kenduskeag Communications (regional telecom and managed hosting company), Bangor, ME |
| To hand over | Excel maintenance schedule and one-page Word notice |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **8 minutes**, so 97.9% of a person's time is saved (three judges: 8 minutes, 8 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Harrison, Operations Manager, Piscataquis Maple Producers Cooperative  
> **To:** Leilani Cunningham, Web Administrator, Kenduskeag Communications <leilani.cunningham@kenduskeagcomm.com>  
> **Cc:** Kyle Cruz <kyle.cruz@kenduskeagcomm.com>  
> **Date:** Wednesday, March 11, 2026, 9:42 AM  
> **Subject:** March updates, and Maple Weekend!!
>
> Hi Leilani,
>
> Sap's running and so am I, so forgive the jumble. Kyle sent over this morning's list of pending updates and says you're the one who plans the round. Could you work out March for us? It's a crowded month. Our dates are attached, along with Kyle's list, his record of our setup, and the maintenance part of our agreement.
>
> Two things, please, by end of day tomorrow:
>
> 1. The March maintenance schedule, in Excel. It should cover staging and the live servers, with what gets done when, in what order, and which sites are down for how long. Kyle says Oscar Fontenot on your night crew will work straight from it, so it needs whatever he needs. Also, our insurer is asking about patching at renewal, so every line on Kyle's list should show up with the date it'll be done and the date it was due. If something isn't being done this month, just say so and why.
>
> 2. A notice I can forward to members and wholesale buyers, in Word, one page. Just when, which site, and what they'll see. Most of them are in a sugarhouse reading it on a phone, so no server names!
>
> Frances Gonzales and I will click through the staging copies Friday morning, so they'd need to be updated by then. I'll send the notice out Friday right after that.
>
> Oh, and the Thursday TV thing is just good fun, nothing you need to do. Come by on Maple Sunday if you're up this way, we'll have the taffy on snow going.
>
> Thanks so much,  
> Betty
>
> *Attached: pmpc_pending_updates_2026-03-11.csv, PMPC_hosting_record.xlsx, MH-20418_Schedule_B_Maintenance.pdf, Coop_dates_March_2026.docx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coop\_dates\_March\_2026.docx](inputs/Coop_dates_March_2026.docx) · Word document, 37 KB
- [MH-20418\_Schedule\_B\_Maintenance.pdf](inputs/MH-20418_Schedule_B_Maintenance.pdf) · PDF, 4 KB
- [PMPC\_hosting\_record.xlsx](inputs/PMPC_hosting_record.xlsx) · Excel workbook, 12 KB
- [pmpc\_pending\_updates\_2026-03-11.csv](inputs/pmpc_pending_updates_2026-03-11.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PMPC\_March\_2026\_Maintenance\_Schedule.xlsx](output/PMPC_March_2026_Maintenance_Schedule.xlsx) · Excel workbook, 36 KB
- [PMPC\_March\_2026\_Website\_Notice.docx](output/PMPC_March_2026_Website_Notice.docx) · Word document, 37 KB

PMPC\_March\_2026\_Website\_Notice.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PMPC_March_2026_Website_Notice.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Betty,
>
> The March schedule (Excel) and the notice for members and buyers (Word, one page) are ready. All your dates are kept: the order book, Maple Weekend and the voting.
>
> | Night | What's down | About how long |
> |---|---|---|
> | Tue, Mar 17 | Shop and main site, from 12:30 a.m. | 5 min |
> | | Label downloads, forms and shop photos, from 2:15 a.m. | 10 min |
> | Wed, Mar 18 | Wholesale portal, from 12:30 a.m. | 20 min |
> | | Shop, from 1:30 a.m. (carts are emptied) | 5 min |
> | Tue, Mar 24 | Shop, main site, map and portal, from 2:45 a.m. | 2 min |
>
> **Friday**
> - Staging gets updated Thursday morning, so it's ready for you and Frances on Friday. It only opens over our VPN, so tell me Thursday if either of you can't get in.
> - Please send the notice Friday. The first outage is early Tuesday, and you're due 72 hours' notice.
>
> **For your insurer**
> - The "Update list" tab shows all 114 lines with due and planned dates. 104 get done this month, all on time.
> - The other 10 aren't being done. Nine are new major versions, which your agreement has us quote separately. One is a holiday server we retired in February.
> - The critical fix, for the website forms, goes on March 17. That is the first night it can go and also its due date.
> - One February fix was installed on the server that holds shop carts, but it never took effect because the server wasn't restarted. That happens March 18, a week before it's due.
> - Five lines can't be tried on staging first, as your agreement asks, because staging has no matching update. They cover the two servers that direct traffic and a file-copy tool on the photo server. We'll update the backup traffic server a day before it carries visitors, and take a snapshot of every server first. Please tell me if you object.
>
> **Wholesale portal:** it will reach 28 of its 30 allowed minutes for March, counting the 6 on March 4. Please don't ask for other portal work this month. If the March 18 job runs more than 2 minutes over, I'll need to talk to you about March 24.
>
> March 31 is held in reserve for the database work. If we need it, you'll have a new notice by noon on March 27.
>
> **Kyle:** please add a night phone number at the top of the "Run sheet" tab before it goes to Oscar, and confirm who is doing staging on Thursday. I assumed day staff.
>
> Leilani
>
> Files are in output/:
> - PMPC_March_2026_Maintenance_Schedule.xlsx
> - PMPC_March_2026_Website_Notice.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 2 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every update has a due date and a planned date or a reason. The nights avoid the freezes, order book and backups, and outages stay within limits. The notice matches. The blank phone line is trivial for colleagues.
- **Nothing** (counts). Every update on the list has a due date and a planned date. The timings respect the freezes, order book, nightly jobs and outage limits. The night engineer can follow the steps, and the one-page notice is ready to forward.
- **Nothing**. All 114 updates are accounted for with due and planned dates. The nights avoid the order book, freezes and nightly jobs, and outages stay within limits. The one-page notice matches the schedule and is ready to send.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule accounts for all 114 updates with correct due dates, avoids both freezes and the nightly jobs, and keeps every site within its outage limit. The one-page notice matches it and is easy to read on a phone. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It fits every update around deadlines, freezes, nightly jobs and outage limits, then gives the night engineer checks and fallback steps for each job. | It fits every due update around freezes, the order book, nightly jobs and the 30-minute outage limit, with checks and fallback steps for the night engineer. | It fits every update around freezes, the order book, nightly jobs and outage limits, with clear check and rollback steps for the night engineer. |
| What holds it back | The run sheet is dense, prints very small, and leaves the on-call phone number blank for someone to fill in. | The run sheet is dense, with small text in crowded cells, and the night contact phone number is left blank for someone to fill in. | The run sheet is dense with small text, and the on-call phone number is left blank for someone else to fill in. |
| Why this grade | All 114 lines are accounted for with correct due and planned dates. The plan avoids every trap in the files, and the one-page notice is plain and ready to send. Most professionals would miss something here. | All 114 updates are accounted for with correct due dates, and the timing breaks none of the contract's rules. The night engineer can work straight from it, and the one-page notice is plain and ready to send. | All 114 lines have a planned date and due date, or a reason for waiting. The tight calendar is solved correctly, including the portal's 28 of 30 minutes, and the notice is short, plain and ready to send. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. Dates, order, outage times and all 114 update lines hold up, and the notice can go out. But the night technician follows the sheet literally, and it reopens the shop before testing and lacks a phone number.
  - In the March 17 website step, tell the technician to test checkout and forms while the maintenance page is still up, and reopen the sites only after they pass. (5 minutes)
  - Get the night phone number from Kyle and put it at the top of the run sheet, because many steps tell the technician to call. (3 minutes)
- **8 minutes** (counts). Dates, order of work, outage times and all 114 updates hold up, and the notice can go out as written. The night technician's sheet needs two quick corrections because he follows it literally on live sites.
  - In the March 17 shop and main site step, move the checkout and form tests ahead of reopening, so a failed update is undone before customers place orders. (5 minutes)
  - Fill in the blank night phone number at the top of the run sheet, because the technician is told to call when a step fails. (3 minutes)
- **20 minutes**. The dates, update list and customer notice are sound, and the notice can go out as written. But the night technician follows the run sheet literally, and a few instructions for when something fails could lose orders or overrun limits.
  - In step 1.1 on March 17, have the technician test checkout and forms before taking the maintenance page down, so a failed update can be undone without losing orders. (5 minutes)
  - Correct the wholesale portal's fallback instructions for March 18, 24 and 31: set an earlier undo-or-call point, and warn when its monthly downtime allowance would be exceeded. (12 minutes)
  - Get a night phone number from Kyle and fill in the blank on the run sheet, since several steps tell the technician to call. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On March 17 the run sheet has the technician reopen the shop and main site before testing checkout and forms. Testing should come first, because undoing a failed update after reopening would lose new customer orders. *(reasoning or advice)*
2. If the March 18 wholesale portal update fails, the technician is told to wait until 1:30 a.m. before undoing it. By then the portal has been down about 45 minutes, when only 24 remain under its monthly limit. The sheet does not say so. *(reasoning or advice)*

Slips that would do no harm:

1. The March 24 fallback says switching the databases back uses the portal's last 2 allowed minutes. If the portal was down 22 minutes on March 18, which the sheet permits, it goes over. The March 31 reserve night does not warn that no minutes would remain. *(reasoning or advice)*

The verdict: The schedule accounts for all 114 updates, meets every due date and freeze, and comes with a clear one-page notice. The weak spot is the night technician's instructions for when something fails: the shop reopens before testing, and the portal's undo time is too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It fits all 114 updates around freezes, order book, nightly jobs, due dates and outage limits, with a step-by-step sheet the night technician can follow. | It fits all 104 due updates around order dates, freezes, nightly jobs and contract limits, with an insurer-ready record of every line. | It fits all 104 applicable updates around the freezes, order book, nightly jobs and outage limits, with every line dated for the insurer. |
| What holds it back | On March 17 the run sheet reopens the shop before testing checkout, so undoing a bad update could lose new orders. | The night sheet reopens the shop before testing checkout, and lets a failed portal update run past its monthly outage limit without warning. | The night run sheet reopens the shop before testing it, and lets a failed portal update run past its outage limit without warning. |
| Why this grade | The schedule meets every deadline and blackout date, accounts for every update for the insurer, and the notice is ready to send. Its faults bite only if an update fails, and are quickly corrected. | Dates, order and outage totals hold up, hidden traps were caught, and the notice is ready to send. The flaws are in test order and fallback instructions, which are quickly fixed; most professionals would miss more. | The dates, order and outage totals hold up in a very tight month, and the notice can be sent as is. Two fallback instructions need correcting, but most professionals would miss more than that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the due date for all 114 lines from Schedule B (7, 14 or 30 days, or month end, moved ahead of a freeze where needed): all match, and every planned date is on time
- Compared the Update list with the CSV line by line (server, item, versions, severity, release date): no line missing or changed; only blank or '-' entries were reworded
- Count of 104 done and 10 not done: correct (9 major versions or new streams, plus the retired web04)
- Checked the production nights against the 00:30-04:30 window, both freezes and the wholesale order book: Mar 17, 18 and 24 are valid, and the portal is untouched before Mar 17 at 17:00
- Checked step lengths and order against the step times, the nightly backup, the order export, the media snapshot and the one-server-at-a-time rule: no clashes
- Outage totals per site: shop 12, main site 7, map 2, portal 28 (including 6 on Mar 4), media 10. All correct and under 30
- Staging time: finishes Thu 11:15, about 109 hours before the first live step. The five lines that cannot be staged are correctly named
- Notice: one page, no server names, and its times, sites and effects match the run sheet
- Read the run sheet as the night engineer would, including the back-out column: found one problem with the order in step 1.1 and one with the minutes in step 3.2
- Rendered the workbook pages: nothing cut off or overlapping on the pages viewed

Inspector 2:

- Compared all 114 lines with Kyle's CSV for server, item, versions, severity and release date: all match. 104 are done and 10 are not, and the reasons given are right.
- Worked out every due date from B2 and the freezes (critical Mar 17, internet-facing kernel Mar 19 brought forward to Mar 18 noon, cache01 February kernel Mar 25 brought forward to Mar 24 08:00): all correct, and no planned date is late.
- Checked step order and times against the windows, the 03:30 finish, the nightly jobs, the order book and both freezes: no clash in the planned times.
- Added up planned downtime per site: shop 12, main site 7, map 2, portal 28 including 6 on Mar 4, media 10. All are within 30 minutes and match the workbook.
- Checked staging soak time (109 hours), the 72-hour notice deadline, one reboot per server, one server out at a time and the database roles: all correct.
- Checked the claim that five lines cannot be tried on staging (006, 007, 013, 014, 057): true.
- Compared the notice with the run sheet: dates, times, sites and effects agree. It is one page with no server names.
- Traced the workbook formulas and looked at the Overview, run sheet and first Update list page images: the formulas are right and no text is cut off or overlapping.
- Tested the run sheet's back-out instructions against the contract limits: the app01 back-out time fails the 30-minute outage limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Usable production mornings are Tue 17, Wed 18 and Tue 24 March (Tue 31 is spare). Thu 12 fails the 72 h and 24 h staging rule; Thu 19 is in the Maple Weekend freeze; Wed 25 and Thu 26 are in the voting freeze.
   - The work **agrees**
2. Staging: stg01 (90 min) and stg02 (45 min) between Wed 11 and Thu 12 March, 09:00-16:00, so they are ready for Friday morning's click-through and have run 72 h before Tue 17 at 00:30.
   - The work **agrees**
3. The Critical formgrove-pro fix on shop and www was released 10 March, so it is due 17 March and must go live on Tue 17. WordPress core 6.9.3 goes on before it in the same release. The release must avoid the 01:00-01:45 database backup.
   - The work **agrees**
4. Internet-facing Important due dates: haproxy 18 March, kernel and tomcat 19 March, openssl and nginx 20 March. The freeze starts Wed 18 at noon, so web01-03, img01, lb01 and lb02 are done on Tue 17 or Wed 18. Web nodes go one at a time, and the standby lb02 goes before lb01.
   - The work **agrees**
5. app01 can only be done on Wed 18 March: the order book closes Tue 17 at 5 pm and the freeze starts Wed 18 at noon. It must avoid the 02:00-02:40 order export, for example 00:30-01:05 with the portal down 20 min.
   - The work **agrees**
6. Database pair and cache01 go on Tue 24 March, finished before voting opens at 8 am. Order: db02 (replica), switchover, then db01, leaving db02 as primary, clear of the 01:00-01:45 backup and 02:00-02:40 export. The February kernel on cache01 was released 23 Feb, so it is due 25 March and Tue 31 is too late. One reboot covers both kernels. Other internal due dates: kernel 4 April, openssl 5 April, Moderate and Low 31 March.
   - The work **differs, and the work is right**: Database plan matches. cache01 goes March 18 instead, which is allowed, before its March 25 due date, and leaves March 24 as fallback.
7. Planned outage in March against the 30 min limit: wholesale portal 28 (6 already used on 4 March + 20 + 2), shop 12 (5 release + 5 cache + 2 switchover), media 10, main site 7, map 2. A second database switchover would take the portal to the full 30.
   - The work **agrees**
8. Of 114 lines, 104 are scheduled (25 staging, 79 production) and none is late. Ten are not done: nine major version or module stream offers (excluded by B1.2, quoted separately: PHP 8.4 x4, MariaDB 11.8 x3, Tomcat 11 x2) and the web04 line (server retired 26 Feb).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
