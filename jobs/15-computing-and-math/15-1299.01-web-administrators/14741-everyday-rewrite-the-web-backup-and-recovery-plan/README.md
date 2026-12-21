# Rewrite the web backup and recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14741

> **O\*NET task:** Identify or document backup or recovery plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete new version of a restaurant supply company's web backup and recovery plan, covering its sites' move to cloud servers, ready for the IT manager to sign. |
|:---|:---|
| Employer (invented) | Harrisburg Restaurant Supply Co., Houston, TX |
| To hand over | Web backup and recovery plan (Word document) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **55 minutes**, so 93.5% of a person's time is saved (three judges: 52 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Thursday, August 13
>
> Josiah,
>
> Welcome aboard, and sorry to do this in your first week! I leave for the ERP training in Dallas tonight and will be no use to anyone until the 24th, so I'm handing you the one job of mine that can't wait: the web backup and recovery plan.
>
> The current one (v2.1, last August) describes a server we don't own any more. Everything except the hub moved to Trinity Cloud in May, the service portal didn't even exist back then, and Diana wants a new version for the hurricane binder. So please write v3.0, a complete replacement in Word that she can sign and print. It's due to her by Friday the 21st. Keep v2.1's section order, people are used to it. Her email has the targets she agreed with the site owners and what she wants in it, including the one-page sheet at the front.
>
> What I've left you:
>
> - v2.1 of the plan
> - Diana's email
> - the web inventory (sites, servers, people, vendors, where the keys live)
> - the backup scripts and crontabs, pulled off the servers yesterday
> - two weeks of backup job history
> - my notes from the June restore test, with times and the commands I used
> - the DNS zone
>
> The scripts and the job history are what's really running, so go by those. Please write down what we have today, not what we ought to have. Where that falls short of Diana's targets, it goes under Known gaps with a suggested fix, same as last year. No need to change anything on the servers, that comes after she's read it.
>
> Oh, and last year's gaps list needs closing out too. Most of it went away with the move. Leave the signature and date lines blank for her.
>
> Liam will be following this at 2 a.m. if you and I are both out, so write it for him: good with Linux, never touched our sites.
>
> Thanks, I owe you lunch. The taco truck on Wayside, not the other one.
>
> Roger

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-014\_Web\_Backup\_and\_Recovery\_Plan\_v2.1.docx](inputs/IT-014_Web_Backup_and_Recovery_Plan_v2.1.docx) · Word document, 42 KB
- [Recovery\_targets\_for\_the\_web\_plan\_2026-07-30.eml](inputs/Recovery_targets_for_the_web_plan_2026-07-30.eml) · email, 7 KB
- [backup\_config\_2026-08-12.txt](inputs/backup_config_2026-08-12.txt) · text, 5 KB
- [backup\_jobs\_2026-07-30\_to\_2026-08-12.csv](inputs/backup_jobs_2026-07-30_to_2026-08-12.csv) · CSV table, 74 KB
- [dns\_zone\_2026-08-12.txt](inputs/dns_zone_2026-08-12.txt) · text, 1 KB
- [restore\_test\_notes\_2026-06-17.txt](inputs/restore_test_notes_2026-06-17.txt) · text, 6 KB
- [web\_inventory\_2026-08.xlsx](inputs/web_inventory_2026-08.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IT-014\_Web\_Backup\_and\_Recovery\_Plan\_v3.0.docx](output/IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx) · Word document, 61 KB

IT-014\_Web\_Backup\_and\_Recovery\_Plan\_v3.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Roger,
>
> Version 3.0 of the plan is ready for Diana to sign: 18 pages, v2.1's section order, her pull-out sheet as page 1. The signature, signing date and gap due dates are blank.
>
> **Before you leave tonight, if you can:** put a copy of the service portal's `.env` file in the password manager. It takes a few minutes and changes nothing on the server. It's in no backup, and without its key the customers' saved gate and alarm codes are lost for good. If you can't, I'll do it tomorrow.
>
> **What Diana will see against her targets**
>
> | Site | If Dallas is lost | Target | Gaps |
> |---|---|---|---|
> | Store | 3 h 35 min | 4 h | Data loss is normally about 32 min against 1 hour. Two missed runs on August 5 made it 1 h 32 min. |
> | Portal | 7 h 05 min, only with the `.env` file | 8 h | It could lose 24 hours of tickets and photos; the target is 4. |
> | www | 7 h 40 min | 24 h | Meets its targets, with nothing to spare on data. |
> | Docs | 8 h 40 min | 3 days | Meets its targets, with nothing to spare on data. |
> | Hub | Not affected | 3 days | If the server room is lost, it can't be restored. Its only backup is in that room. |
>
> - **Times:** the Dallas figures are your June times plus DNS. The one-site and one-server times are added up from the same pieces, and the plan says they are untested.
> - **Last year's gaps:** two are closed. The off-site one is closed for store, www and docs, but still open for the hub, which lost its USB copy on June 30.
> - **Failure emails:** they go only to you, so while you're away someone has to check the backups by hand. Section 5.2 shows how.
>
> **Please check these, since they aren't in your notes:**
> - Stopping cron on a rebuilt server, so a half-built one isn't backed up as "latest".
> - WordPress normally drops the closed sign after 10 minutes.
> - Checking the database address in the settings files after a move to Atlanta.
> - Lowering the DNS TTL at the start of a Dallas loss.
> - Making a new portal key if the old one is gone. This is the standard Laravel command, never tried here.
>
> **Questions for you**
> 1. Where are the test customer logins and the Corduroy test card kept? They aren't on the key list, and the checks need them.
> 2. Where are the two old USB drives? They may hold the only hub copy outside the building, from June at best.
> 3. Can Liam's laptop run the playbooks? The plan assumes it can. He also isn't on the caller lists for Coldbrook or GitHub.
>
> I dated the plan August 13, listed myself as preparer, and left out Bayou Fiber because the office line belongs in Liam's plan.
>
> The plan is at `output/IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx`. Safe travels, and I'll hold you to the Wayside truck.
>
> Josiah

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 5 | 1 |
| Without it | 40 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The plan is thorough, clear and matches the records. But a few emergency steps, followed exactly at night, could let customers order mid-repair, leave new orders uncopied or stuck, and misstate who approves spending. These are short text fixes.
  - Keep the online store closed throughout repairs: renew the 10-minute closed sign or stop the web server, including after a database server loss, until checks pass and Beatriz agrees. (20 minutes)
  - Tell the reader to restart the store's database backups as soon as it reopens on a rebuilt server, instead of waiting until the incident is closed. (10 minutes)
  - In the Dallas procedure, add a later step to restart the link that sends orders to the company system, if it was skipped because the office was down. (5 minutes)
  - Correct the front sheet so Jeffrey only declares the incident when Diana cannot be reached, not approves spending or tells the owners. (3 minutes)
- **40 minutes** (counts). The plan is complete, honest about gaps and matches the company's records. But a stranger following it at 2 a.m. could reopen the store too early, lose orders or leave it without backups. Short wording fixes cure this.
  - In the lost database server steps, keep the store closed until prices and stock are refreshed, checks pass and Beatriz agrees to reopen. (15 minutes)
  - In the single-site repair steps, say how to keep the store closed throughout, because its closed sign lifts itself after 10 minutes and orders could be lost. (10 minutes)
  - Tell the reader to restart database backups as soon as the store reopens after a rebuild, not when the incident is closed. (10 minutes)
  - In the Dallas loss steps, add that the skipped store-to-ERP link must be started once the office or ERP is back, so waiting orders go across. (5 minutes)
- **44 minutes**. The plan is thorough, honest about gaps and matches the company's records. But someone following it literally at 2 a.m. could reopen the store too early, lose orders or leave it without backups. Those few steps need correcting before signing.
  - In the single-site repair steps, say how to keep the store closed throughout, because its closed sign lifts itself after 10 minutes and customers could order mid-repair. (12 minutes)
  - In the lost-database-server steps, keep the store closed until prices are refreshed, checks pass and Beatriz agrees, instead of letting it go live once data loads. (8 minutes)
  - Have store database backups restart as soon as the rebuilt store reopens, not at the end of the incident, so hours of new orders are not left without a copy. (12 minutes)
  - In the Dallas steps, add that the skipped link between store and ERP must be started once the office is back, or waiting orders never cross. (4 minutes)
  - Print the staff hub's backup script in the plan, or list it as a known gap, because a rebuilt hub has no copy of it to run. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When the database server is lost, the steps put the store live as soon as its data loads. That is before prices and stock are refreshed, checks are run or Beatriz agrees. The store should be held closed until then. *(reasoning or advice)*
2. The store's closed sign lifts itself after 10 minutes, but the repair takes up to 2 h 30 min. The plan never says to keep renewing it or stop the web server, so customers could order mid-repair and lose those orders. *(reasoning or advice)*
3. If Dallas is lost while the office or ERP is also down, the plan says to skip step 10. That is the only step that restarts the store-to-ERP link, so waiting orders would never go across. It should say to restart it later. *(missing)*
4. After a rebuild, database backups stay off until the incident is closed. In the Dallas case the store takes orders for four hours or more with no copy, against a 1-hour loss limit. Backups should restart once the store reopens, or the risk be stated. *(reasoning or advice)*
5. After rebuilding the staff hub, the plan says to restore the backup schedule and run the backup script. That script is in no backup and is not printed, so the command would fail. The plan should include it or list this as a gap. *(does not work)*

Slips that would do no harm:

1. The front sheet says Jeffrey does "the same" as Diana when she cannot be reached, including approving spending and telling owners. The company's records, and section 3 of the plan, say only that he declares the incident. *(fact or figure)*
2. For a single broken site, the "Meets targets?" row answers only on time. It should also say the service portal can lose up to 24 hours of data against a 4-hour limit, as the other procedures do. *(missing)*
3. Gap 4 says all four failed backups on August 5 were put right at 08:12. The store's recovered by itself at 02:05; only the company site and portal databases were rerun at 08:12, as section 5.1 says. *(fact or figure)*

The verdict: A thorough, well-ordered plan with accurate recovery times, backup facts and an honest gaps list. Several procedures need fixing before anyone follows them at night: the store can reopen too early, and backups and the ERP link can be left off.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Timed, command-by-command recovery steps tied to the June test, with an honest gaps list that puts the unbacked-up portal settings file first. | Timed, copy-and-run recovery steps for all four situations, honestly measured against the targets, with the missing portal settings file flagged everywhere it matters. | Turns scattered notes, scripts and job history into timed, command-by-command recovery steps for every scenario, with an honest, prioritised gaps list. |
| What holds it back | Store reopening is loosely controlled: after a database loss it goes live before checks, and backups stay off until the incident closes. | The store can take customer orders mid-repair, because the steps do not keep it closed until prices, checks and Beatriz's approval are done. | Store reopening is loosely controlled: after a database loss it goes live before checks, and the closed sign lapses during repairs. |
| Why this grade | Everything the manager asked for is there, matches the real scripts and test times, and a stranger could follow it at night. A few reopening steps need fixing, but most professionals would leave more gaps. | It delivers everything Diana asked for, with accurate figures, a usable front page and an unusually honest gaps list. The mistakes in reopening the store and restarting backups are real but fixable with a few added lines. | It covers everything asked, with realistic times, usable commands and a good pull-out sheet. A few recovery steps need fixing around reopening the store and restarting backups, but most professionals would leave more gaps than this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The plan is complete, clear and matches the real backups and test times. But a few recovery steps would expose a site, reopen the store too early or leave orders stuck if followed exactly at 2 a.m.
  - Rewrite the single-site file restore so the web server is stopped, or only uploads are moved, because strangers could otherwise reach the site's setup page during the restore. (12 minutes)
  - Change the lost-database-server steps so the store stays closed to customers until prices are refreshed, checks pass and Beatriz agrees to reopen. (15 minutes)
  - For Dallas and the ordering system failing together, add the step that restarts the store's link to it, and say what order number to use meanwhile. (12 minutes)
  - Include the staff hub's backup script in the plan, or say where a copy is kept, so a rebuilt hub can be backed up again. (10 minutes)
  - Correct the front sheet so Jeffrey Olson only declares the incident when Diana cannot be reached, unless she confirms he may also approve spending. (3 minutes)
- **55 minutes** (counts). The plan is complete, clear and mostly matches what is really running. But a few emergency steps would expose the store to strangers, reopen it too early or leave orders stuck, and someone unfamiliar will follow them literally.
  - Change the one-site repair steps so the store and company site are offline, or only their uploads are moved, before the folder holding their settings file is taken away. (12 minutes)
  - Rewrite the lost-database-server steps so the store stays closed until prices are refreshed, checks pass and Beatriz agrees to reopen. (12 minutes)
  - In the Dallas-loss steps, say how to restart the store-to-ERP link later, and how to choose a safe order number when the ERP is down. (12 minutes)
  - Put the staff hub's backup script in the plan, or say where a copy is kept, so backups can restart on a rebuilt machine. (8 minutes)
  - Correct the data-loss table for the company site and service portal, which went about 31 hours between good copies in August, and the matching 'meets target' wording. (8 minutes)
  - Correct the pull-out sheet so Jeffrey Olson only declares the incident when Diana is unreachable, not approves spending, or get Diana's agreement to the wider role. (3 minutes)
- **55 minutes**. The plan is complete, honest about its gaps and true to the June test. But a few emergency steps would expose a site, reopen the store too early or leave orders stuck, and a newcomer would follow them literally.
  - Change the file-restore steps for the store and company site so visitors cannot reach WordPress's setup page while the settings file is moved away. (15 minutes)
  - In the lost-database-server steps, keep the store closed until prices are refreshed, checks are done and Beatriz agrees to reopen. (15 minutes)
  - For Dallas and the ERP failing together, add how to restart the order link later and what order number to use when the ERP cannot be asked. (15 minutes)
  - Save a copy of the staff hub's backup script somewhere safe and say in the rebuild steps where to find it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When restoring store or www files, the plan moves away the folder holding WordPress's settings file while the site is still online. For up to 55 minutes visitors could reach WordPress's setup page. The web server should be stopped first, or only the uploads moved. *(reasoning or advice)*
2. If the database server is lost, the store reopens to customers as soon as its data loads, about 50 minutes before prices are refreshed, checks run and Beatriz approves. The steps should keep it closed until she agrees. *(reasoning or advice)*
3. If Dallas and the ERP are both down, the plan says to skip the only step that restarts the store-to-ERP link. Nothing later in that procedure restarts it, so web orders would keep waiting. It also gives no fallback for the order number. *(missing)*
4. After rebuilding the staff hub, the plan says to run its backup script, but that script is in no backup and would not exist on the new machine. The plan should include it or say where a copy is kept. *(does not work)*
5. The targets table gives 24 hours as the worst data loss for the company site and service portal, and says the company site meets its target. Both actually went about 31 hours between good copies on August 4 to 5, as gap 8 admits for www. *(fact or figure)*

Slips that would do no harm:

1. The pull-out sheet gives Jeffrey Olson all of Diana's powers if she does not answer, including approving spending. The staff list, and the plan's own section 3, say only that he can declare the incident. *(fact or figure)*

The verdict: A thorough, well-organized plan with accurate recovery times, an honest gaps list and a usable front page. Several recovery steps need fixing before anyone follows them at night: some expose or reopen the store too early, and others leave order transfer or hub backups not running.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives a newcomer timed, copy-ready recovery steps for every situation, with honest figures against targets and the unbacked-up portal settings file flagged prominently. | Timed, copy-and-paste recovery steps for every scenario Diana asked for, backed by an honest gaps list that puts the unsaved portal settings file first. | Gives a newcomer numbered, timed, copy-ready steps for every disaster Diana named, with honest comparisons against her targets and a usable front sheet. |
| What holds it back | Some recovery steps leave the store exposed or open to customers before prices are refreshed, checks are run and its owner approves. | Some store recovery steps leave the site exposed or open to customers before checks and Beatriz's approval, which could hurt during a real incident. | A few recovery steps leave the store exposed or open before Beatriz approves, and one branch never restarts the ERP link. |
| Why this grade | It covers everything Diana asked for, catches the hidden backup failures, and is clear enough to follow at 2 a.m. A few restore steps need correcting, but most professionals would leave more gaps than this. | It delivers everything Diana and Roger asked for, with real times against targets and steps a newcomer could follow. A few recovery steps need correcting, but most professionals would leave more gaps and explain less. | It covers everything asked, is honest about gaps and is easy to follow at 2 a.m. Several step-order mistakes need correcting, but most professionals' plans would have similar slips and less usable detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the Dallas-loss times from the June notes plus DNS/TTL: store 3:35, portal 7:05, www about 7:38, docs about 8:38. They match the plan, and the running clock in 6.4 adds up
- Re-added the step minutes for 6.2 and 6.3 (A, B, C): all stated totals are right
- Recomputed the job history: 811 runs, 4 failures on August 5, normal store loss about 32 min, worst 1 h 32 min. These match. The www and portal databases had a 30 h 42 min gap that section 4.1 does not reflect
- Checked schedules, retention, tags, paths and restic commands against the crontabs and scripts: correct
- Checked names, phones, accounts, caller lists, key locations, IPs, sizes and TTLs against the inventory and DNS zone: correct, apart from Jeffrey's role on page 1
- Checked the order-counter, connector, Postlane, VPN tunnel and .env warnings against Roger's notes: all present. The store goes live before the owner's approval in 6.3 B
- Followed the hub rebuild against what hub-backup.sh really saves: the backup script itself is in no backup
- Rendered the document: 18 pages, page 1 fits on one sheet, its page references are right, signature and due dates are blank, no passwords, nothing unreadable
- Checked Diana's requests: four scenarios, storm checklist, front sheet, gaps list and last year's gaps are all there

Inspector 2:

- Summed the June test times for every scenario in 4.2 and 6.2 to 6.4, including the Dallas running clock: all the totals are right (store 3 h 35, portal 7 h 05, www about 7 h 40, docs about 8 h 40).
- Analysed the 811-row job history: 4 failures, the 1 h 32 min store gap, run lengths and hub file sizes match the plan. The real www and portal gap was 30 h 42 min, not the '24 hours at worst' in section 4.1.
- Checked the section 5.1 schedules, retention and destinations against the crontabs and scripts: correct.
- Checked names, phones, accounts, who can call, key locations, IPs, sizes and targets against the inventory, email and DNS zone: correct.
- Compared the restore, deploy, counter, connector and hub commands with Roger's notes: they match.
- Traced each procedure in order for what is live, stopped and restarted: found problems in 6.2 step 6, 6.3 B step 4 and 6.4 steps 1, 7 and 10.
- Checked WordPress 6.8 source: the maintenance sign expires after 10 minutes, and a missing wp-config.php redirects visitors to the setup page before the maintenance check runs.
- Rendered the document: 18 pages, the pull-out fits on one page, its page references are right, and the signature and due-date cells are blank.
- Checked Diana's and Roger's requests: four scenarios, storm checklist, front sheet, gaps list and last year's gaps are all there, with no secrets printed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data loss today by schedule, against target: store database every 30 min (target 1 h, met); www nightly, 24 h (target 24 h, met); docs weekly on Sunday, 7 days (target 7 days, met); hub nightly, 24 h (target 24 h, met only while the HQ server room survives); service portal database 01:30 and job photos 02:45 nightly, 24 h (target 4 h for both, NOT met). From the crontabs, confirmed by the job history.
   - The work **agrees**
2. Known gaps that must appear: (1) service portal database and photos are copied once a day against a 4 h target; (2) the hub's only backup is on hq-nas1 in the same room, so it breaks the 'one copy elsewhere' rule and loss of the server room loses the hub entirely, the Friday USB copy having ended 2026-06-30; (3) the service portal .env with its APP\_KEY is in neither git nor the backup (the script covers only shared/storage), so losing app01 or Dallas means retyping settings and collecting gate and alarm codes again. Also sound to list: failure mail (MAILTO) goes only to Roger, who is changing jobs.
   - The work **agrees**
3. Losing Dallas, one person working in sequence from the June 17 timings: store 205 min of work plus 5 min DNS edit plus 5 min TTL = 215 min, about 3 h 35 min (target 4 h, met with about 25 min to spare). Service portal about 7 h 5 min to 7 h 10 min (150 min of work plus DNS edit and 60 min TTL; target 8 h, met only if the .env is available). www about 7.6 to 8.7 h (target 24 h, met). docs about 8.6 to 10.7 h (target 72 h, met). Ranges depend on whether TTL waits overlap the next job. New public IPs in ATL1, so DNS records shop, www, bare domain, service and docs all change, Postlane's IP list is updated and Liam brings up the ERP tunnel.
   - The work **agrees**
4. Losing one Trinity server in Dallas (reserved IPs move, no DNS change): web01 about 2 h 30 min for the store (15+20+55+10+35+15) and about 2 h 55 min with www; db01 about 1 h 10 min to rebuild and load all three databases (15+15+25+10+3 = 68 min), about 1 h 45 min with checks; app01 about 2 h 20 min for the service portal (15+20+85+10+10) and about 3 h 15 min with docs, again subject to the missing .env. All inside the time targets.
   - The work **agrees**
5. Losing the Harrisburg Blvd server room: the four public sites keep running because they are at Trinity. The hub is lost with its only backup unless a copy was taken out beforehand, so its targets are not met. The ERP connector stops: the store stays open on its last prices and stock and orders wait until the ERP is reachable. If only the hub server fails and the NAS survives, about 2 h 15 min (January 2026), within the 3 day target.
   - The work **agrees**
6. Last year's three gaps: gap 1 (weekly USB the only off-site copy) is closed for store, www and docs by the May 2026 move and Coldbrook copies in Denver, but still open, and worse, for the hub; gap 2 (store restore never tried) closed by the June 17 2026 test; gap 3 (certificate keys not backed up) closed, /etc/letsencrypt is in the nightly web01 and app01 jobs.
   - The work **agrees**
7. Job history July 30 to August 12 2026: 811 runs, 4 failures, all on August 5 between 01:05 and 01:35 when Coldbrook could not be reached. That night the store went 90 min between good copies (00:35 to 02:05), past its 1 h target once, and www and service databases went about 30 h 43 min until the manual rerun at 08:12.
   - The work **agrees**
8. Kept today, against the 'go back at least' column: store, www and service 30 daily copies plus 12 monthly (store also every half hour for 2 days), docs 8 weekly plus 6 monthly, hub 14 days. All meet the targets of 30 days, 8 weeks and 14 days. Recovery order is store, service portal, www, docs, hub. Call order is Josiah, Roger (through 2026-12-31), Liam; Diana declares, Jeffrey if she cannot be reached.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
