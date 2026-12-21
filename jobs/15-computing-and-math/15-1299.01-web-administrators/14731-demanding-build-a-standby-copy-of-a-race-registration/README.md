# Build a standby copy of a race registration site

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14731

> **O\*NET task:** Back up or modify applications and related data to provide for disaster recovery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn last night's backup of a race registration site into a copy that can take over at a cheaper, different host if the main server dies. |
|:---|:---|
| Employer (invented) | Soapstone Race Timing, Fort Collins, CO |
| To hand over | One zip: converted database (.sql), changed site files, storage list (.csv), nightly refresh script (.sh), switch-on steps (.md) and one-page note (.docx) |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **65 minutes**, so 95.8% of a person's time is saved (three judges: 48 minutes, 65 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Scott <judith@soapstonetiming.com>  
> **To:** Vikram Knight <vikram@soapstonetiming.com>  
> **Date:** Wednesday, June 10, 2026, 9:52 AM  
> **Subject:** standby copy of the registration site
>
> Hi Vikram,
>
> Happy Wednesday! I still wake up thinking about Spring Runoff, so I bought us a second place to live. It's a little hosting account in Cheyenne (Medicine Bow, sheet attached, \$11.95, don't laugh). Yasmin opened it Monday and saved what the terminal said.
>
> What I'd like is a copy of the registration site, made from last night's backup, sitting there ready to take over if our server dies. If it does, we point register.soapstonetiming.com at Cheyenne and carry on. The standby address they gave us is only for poking at it beforehand.
>
> Dome 30K is the 20th and online entry shuts the 17th, so I'd love this by Friday. Ed wrote about what matters to them, that's in there too. Photos would be lovely if they fit! I'm not paying for a bigger plan though.
>
> Could you send me one zip with:
>
> - the database as a single .sql file we can load in Cheyenne as is
> - the site files, with whatever you had to change for over there
> - a .csv list of which storage folders go across and which stay home, with sizes and file counts
> - the script (.sh) that makes a fresh copy every night from the backup, so it doesn't go stale, plus the nightly backup script if you end up touching it
> - the switch-on steps, in order (.md, with any commands in their own .sh or .sql files). You might be on the river that weekend, so write it for me and Yasmin on the phone to each other at 5 am
> - a one-page note to me (.docx): what it does and doesn't cover, and anything you need me to decide or dig up
>
> You can't get into either server from where you are this week, I know, so just work from the files. Mark anything you couldn't try. Please leave passwords as blanks for me to fill in, and keep real ones out of the zip.
>
> Duane's somewhere in Patagonia so his notes are all we've got. Oh, and the DNS login is in my name, I can change things there if you tell me exactly what to type.
>
> Thank you!! Coffee's on me,  
> Judith
>
> Judith Scott  
> Soapstone Race Timing, Fort Collins

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dome\_30K\_what\_we\_need.eml](inputs/Dome_30K_what_we_need.eml) · email, 2 KB
- [Duane\_handover\_notes.docx](inputs/Duane_handover_notes.docx) · Word document, 37 KB
- [MedicineBow\_account\_sheet.pdf](inputs/MedicineBow_account_sheet.pdf) · PDF, 38 KB
- [backup\_nightly.sh](inputs/backup_nightly.sh) · shell script, 1 KB
- [crontab\_production.txt](inputs/crontab_production.txt) · text, 1 KB
- [soapstonetiming.com.zone](inputs/soapstonetiming.com.zone) · ZONE file, 1 KB
- [standby\_shell\_check.txt](inputs/standby_shell_check.txt) · text, 3 KB
- [startline\_backup.log](inputs/startline_backup.log) · log, 1 KB
- [startline\_code\_2026-06-09.tar.gz](inputs/startline_code_2026-06-09.tar.gz) · GZ file, 12 KB
- [startline\_db\_2026-06-10.sql](inputs/startline_db_2026-06-10.sql) · SQL code, 1.5 MB
- [storage\_usage\_2026-06-09.txt](inputs/storage_usage_2026-06-09.txt) · text, 1 KB
- [waivers\_2026-06-09.lst](inputs/waivers_2026-06-09.lst) · LST file, 258 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cheyenne-standby.zip](output/cheyenne-standby.zip) · ZIP archive, 518 KB

Covering note. The graders had it too.

> Hi Judith,
>
> The zip is ready: `output/cheyenne-standby.zip`. The site fits your \$11.95 plan, including this season's photos at web size. The 2025 photos stay home, because they would push us over the account's limit of 50,000 files.
>
> **It isn't running yet.** Friday depends on someone who can log in to our own server as root. Without that person, Cheyenne has the database and the pages, but no waivers, medical notes, photos or nightly copy.
>
> **Please do these today:**
> 1. **Get `medical.key` off our server and into your password manager.** It isn't in any backup. If the server dies first, the medical notes for 147 Dome runners can never be read again.
> 2. **Make the four DNS changes** in `SETUP.md`, part 1. They take up to a day to spread.
>
> **What I found:**
> - **Tablet waivers were never backed up.** That's 37 for the Dome and 176 in all. I changed the nightly backup script to include them.
> - **Relay balances could be charged twice.** 36 teams (\$9,180) were due at 6 this morning, and last night's copy still shows them unpaid. Cheyenne won't charge any team until someone compares the list with Stripe.
> - **Some pages may be missing.** The backup has no page for signing waivers or giving out bibs. If those live elsewhere on our server, they aren't in this copy.
>
> **What I couldn't try:**
> - Nothing has run on either real server, and the database file hasn't been loaded into the kind of database Cheyenne uses.
> - The nightly copy script, the changed backup script and the first-time script for our server have only had a syntax check.
> - I ran the changed site code here against stand-ins for the database, Stripe and the mail server. Entry, payment, pickup, the medical sheet, reminders and results all worked. That was on PHP 8.3; Cheyenne has 8.1.
>
> **Questions for you:**
> 1. Shall we make hourly copies from June 15 to 20? I'd say yes. With nightly copies, a crash after supper on the 17th leaves that whole day's entries out of Cheyenne.
> 2. Are you OK with the medical key and the live Stripe keys sitting on a shared server? I'd say yes, because without them there is no medical sheet and no payment.
>
> Start with `Note_to_Judith.docx`, then `SETUP.md` for this week. `SWITCH-ON.md` is the one for 5 am. All passwords are blank. The zip does hold every runner's name, email and phone number, so please don't forward it.
>
> Vikram

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The database, site, scripts and steps are complete, carefully adapted and honest about what is untested. But a few instructions could leave two non-technical people without their emergency guide, payment keys or a clear decision.
  - Change the setup guide so Judith and Yasmin print or save both guides before deleting the zip, its folder and the mailed copy. (4 minutes)
  - Ask the person with root access to hand over the two Stripe payment secrets, and tell Judith that Cheyenne cannot take payments without them. (7 minutes)
  - Fill the gaps in the 5 am decision table, so a promised 45-minute wait on race morning or a three-hour outage any day clearly means switch. (7 minutes)
  - Correct the note and race-day steps: live results need bib numbers recorded before the switch, otherwise the page stays empty; say what to do then. (12 minutes)
  - Stop the nightly script reporting changed code every night because the live payment page holds the real key, and test that fix. (10 minutes)
  - Warn in the setup guide that the first copy ends with "exit code 1" because of the new certificate, and say which message is harmless. (4 minutes)
  - Tell Judith that the copied site cannot sign up relay teams or take deposits, although Long Draw Relay entry is open until July 8. (4 minutes)
- **65 minutes** (counts). The backup site, database, scripts and guides are thorough and honest about what is untested. But the emergency steps could be deleted, the switch decision has gaps, and results, relay entry and payment setup are described too optimistically.
  - Change the setup guide so Judith and Yasmin print or save both guides before deleting the files, which hold the only copies of the emergency steps. (5 minutes)
  - Complete the 'do we switch?' table so it clearly says what to do for a 45-minute outage on race morning and for any outage of several hours. (10 minutes)
  - Correct the promise of live race results: warn that they stay empty without bib numbers, and give a way to record bibs after a switch. (25 minutes)
  - Ask the person with the main server login to hand over the card payment secrets, and tell Judith that Cheyenne cannot take payments without them. (8 minutes)
  - Stop the nightly script reporting changed code every night because of the payment key, and warn that the first copy ends with a harmless certificate notice. (12 minutes)
  - Tell Judith in the note that the copied site cannot sign up relay teams or take their deposits, although relay entry is open until July 8. (5 minutes)
- **1 hour 30 minutes**. The database, site copy and scripts are thorough and honest about what is untested. But the emergency guide leaves gaps at the moment of decision, and the note promises race results the copy cannot yet deliver.
  - Deal with race results: they need bib numbers, which Dome runners lack in the copy. Add a simple way to enter bibs, or correct the promise and warn clearly. (40 minutes)
  - Complete the "do we switch?" table so it says plainly what to do for "back in 45 minutes" on race morning and "back in three hours" any day. (10 minutes)
  - Tell Judith to print and save the switch-on and setup guides before deleting the zip, its folder and her emailed copy. (5 minutes)
  - Ask the person with server access to hand over the two card payment secrets, and say in the note and message that Cheyenne cannot take payments without them. (10 minutes)
  - Stop the nightly script reporting changed code because of the payment page key, and stop the first successful copy ending as a failure, or explain both in the guide. (20 minutes)
  - Say in the note that relay teams cannot sign up or pay deposits on the copied site, although relay entry is open until July 8. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note promises race results in Cheyenne 'updated every minute'. Finish times are matched by bib number, no Dome runner has one in the copy, and there is no way to enter them. If the switch comes before bibs are recorded, the results page stays empty, with no warning. *(missing)*
2. The setup guide ends by telling Judith to delete the zip, its folder and her mailed copy. Those hold the only copies of the emergency switch-on steps. It should tell her to print or save the two guides first. *(reasoning or advice)*
3. The card payment secrets must be copied from a protected file on the home server, but the root person is never asked to hand them over. The note and message also fail to say that without that person Cheyenne cannot take payments. *(missing)*
4. The 'do we switch?' table has gaps. It gives no answer if the provider says 'back in 45 minutes' on race morning, or 'back in three hours' on any day. Two non-technical people at 5 am need a clear 'switch' for both. *(reasoning or advice)*
5. The note presents online entry as working and lists only waiver and bib pages as missing. The copied site also cannot sign up relay teams or take their deposits, though Long Draw Relay entry is open until July 8. *(missing)*
6. A fully successful first copy from the home server always ends 'exit code 1 (0 is good)', because sending the first security certificate counts as a problem. The guide does not warn of this, yet tells people to stop when something unexpected appears. *(does not work)*

Slips that would do no harm:

1. The nightly script compares the live site's code with the backup's, whose payment page holds a dummy key. The note says the live page has the real key, so the script would wrongly report changed code every night. *(does not work)*

The verdict: A strong, honest standby package: the database loads completely, the site is properly adapted, and lost waivers and double charges are caught. But it overpromises race results and relay entry, leaves gaps in the emergency and payment-key steps, and tells Judith to delete her only switch-on guide.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | The database loads cleanly with Cheyenne-style restricted rights, and it catches hidden dangers: unbacked tablet waivers, the irreplaceable medical key and possible double charges. | It finds and handles the hidden dangers: unsaved tablet waivers, the unbacked medical key, double-charged relay teams, and the differences between the two servers. | It finds the hidden traps, such as the unsaved medical key, missing tablet waivers, double charges and blocked certificates, and builds working fixes for each. |
| What holds it back | The note oversells race results and online entry: results need bib numbers the copy lacks, and relay teams cannot sign up there. | The guides leave gaps at tense moments: some 'switch or wait' cases go unanswered, and Judith is told to delete her only copies of the steps. | The switch decision table has gaps, results depend on bib numbers nobody can enter, and the guide says to delete the only switch-on steps. |
| Why this grade | Everything requested is there, and the database loaded without error in my test. It handles traps most professionals would miss. The gaps in the switch table, cleanup advice and results promise are real but quickly fixed. | Everything requested is there, carefully adapted to the new server and honest about what is untested. The gaps in the instructions are real but quickly fixed, and most professionals would have missed several of the serious risks caught here. | The database loaded cleanly when I tested it, and every requested piece is there. It catches dangers most professionals would miss and says what is untested. The gaps are real but quickly fixed before race day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the .sql into a real MariaDB 10.6.22 on a UTC clock, with exactly the grants on Yasmin's screen: no errors, and all 11 tables show expected = loaded. The trigger, view and procedure are there. Re-running convert\_dump.php gives the identical file.
- Ran setup\_cheyenne.sh, finish\_setup.sh and the database load under PHP 8.1.33, and syntax-checked all the PHP and shell files: they work. This PHP 8.1 build had no sodium, so the web pages, the switch-on and the jobs were run on PHP 8.3.
- Restored the dump to MySQL 8.0, then ran the changed backup\_nightly.sh, first\_time.sh and standby\_refresh.sh end to end over ssh on port 2222, with only the /backup path changed. Tablet waivers were included, the new dump format (events and routines) converted, and the database, waivers, docs and photos arrived.
- Opened the pages through Apache with the supplied .htaccess: home, race page, pickup code (case-sensitive), search, shirts, pickup list, waiver PDF, photo crop and status all work. Entry is refused before the switch.
- Ran switch\_on.sh, then tested with stub Stripe and mail servers: entry, wave assignment, webhook (including a duplicate), confirmation mail and missing\_entries.php all work. New numbers start at SRT-16000 and relay charging stays locked.
- Dropped a chip-read file in the inbox on the simulated race day: the results page for the Dome came out empty, because no Dome runner has a bib in this copy.
- Recomputed the figures: 37 and 176 tablet waivers, 147 medical notes, 36 teams = \$9,180, and every total in the storage CSV. All correct.
- Checked the DNS changes (TTL, AAAA, CAA for Sectigo, SPF) and the UTC cron times against the zone file and the host's sheet: correct. The note is one page, and I found no real passwords or keys in the zip.
- Test environment: I briefly changed the machine's clock, then set it back. My first round of page requests, including one test entry post and one webhook post, reached another server already on port 443. I discarded those results and repeated the tests in an isolated network.

Inspector 2:

- Re-ran convert\_dump.php on the June 10 backup: output is byte-identical to the .sql in the zip
- Loaded the .sql into MariaDB 10.11 as a user with only the granted privileges: clean load, all 11 tables match the expected row counts, and the serialized paths still unserialize
- Checked the headline counts: 549 paid Dome runners, 147 with medical notes, 37 Dome and 176 total tablet waivers, 36 teams owing \$9,180, next balances due July 1. All correct
- Checked the storage CSV sums against the usage report: correct
- Ran setup\_cheyenne.sh, finish\_setup.sh, switch\_on.sh and check.php in order: they work, and new entries start at SRT-16000
- Ran the site under Apache and PHP 8.3 with fake Stripe and mail: entry, webhook, confirmation mail, search, shirts, pickup list, tablet waiver PDF and photo crops all work
- Ran release\_holds and missing\_entries with sample Stripe payments: correct. charge\_balances stays locked as described
- Ran the changed backup\_nightly.sh against MySQL 8.0 and standby\_refresh.sh over ssh on port 2222: both work, tablet waivers are included, and the second refresh exits 0
- Ran first\_time.sh: everything copies, but it ends with exit code 1 because of the certificate notice
- Fed a chip-read file for the Dome into the switched-on copy: the results page stayed empty because no Dome runner has a bib. It worked once I set a bib by hand in SQL
- Checked DNS values, CAA, SPF, cron times in UTC and the mail limit against the account sheet and zone file: correct
- Rendered the note: one page, readable. No real passwords or keys found in the zip

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATABASE. Rows: events 8, payments 2,844, promo\_codes 7, reg\_log 33, registrations 3,291, results 1,827, sent\_mail 4,555, settings 17, teams 110, waivers 3,102, waves 36; total 15,830. Next numbers in the dump: registrations 13694, teams 326, payments 11964, waivers 11943. MariaDB 10.6 has no 0900 or uca1400 collations. For tables in general utf8mb4\_unicode\_520\_nopad\_ci is closest; other utf8mb4 collations are fine on tables other than teams and registrations.claim\_code. With utf8mb4\_unicode\_ci or utf8mb4\_general\_ci both team pairs (ids 268/294 and 275/304) clash; with utf8mb4\_unicode\_520\_ci only 'Trail Mix' does. The load would stop with a duplicate-key error or, since the dump turns unique checks off, could leave wrong look-ups. Lines inside /\*!80016 ... \*/ comments are skipped by MariaDB and harmless; DEFINER inside /\*!50013 and /\*!50017 comments is NOT skipped.
   - The work **agrees**
2. BALANCES. teams with balance\_paid\_at empty and due on or before 2026-06-10: 36 teams, 30 x \$270 + 6 x \$180 = \$9,180. Another 19 teams, \$4,860, are due July 1 and are not part of the problem. The same staleness applies to reminders: 549 paid Dome 30K runners were due the ten-day reminder at 8:00 am on June 10, and the dump shows none sent. Any nightly copy has the same gap, so the safeguard must be permanent and not a one-off. A card that was declined on June 10 would rightly remain unpaid after checking Stripe.
   - The work **agrees**
3. WAIVERS. 3,102 on record, 2,913 PDFs in the list, 189 missing: 176 kiosk (Dome 2025 41, Relay 2025 20, Harvest 2025 37, Thaw Out 2026 20, Runoff 2026 21, Dome 2026 37) and 13 web signed from 22:55 on June 9 to 01:34 on June 10 (Dome 2026 10, Harvest 2026 2, Relay 2026 1). Fix in the backup script: tar with -h, or add /srv/kiosk/waivers, and run the waiver copy after the database dump. Ed's email says insurer Alexander needs the actual PDF the same day.
   - The work **agrees**
4. STORAGE (bytes, files). Already used 412 MB, 1,906. Waivers 558,734,484 / 2,913, plus kiosk about 35 MB / 176 (an estimate, as the report does not measure it). Docs 1,204,331,776 / 1,184. Results 441,387,205 / 3,266. Chipreads 1,482,216,450 / 212 (optional; the inbox and done folders must exist for race day). Web photos 2026 2,790,113,640 / 6,105; 2025 3,334,618,220 / 7,420. Waivers+docs+results+chipreads+2026 web+used is about 6.9 billion bytes (6.5 GB) and 15,800 files, or about 34,100 once 2026 crops are remade. Adding 2025 web photos gives about 10.3 billion bytes (9.6 GB), and with both years of crops about 63,800 files, over the limit. Moving to a bigger plan is not acceptable; Judith ruled it out.
   - The work **agrees**
5. PATHS. Any folder in /home/soapston is acceptable if the document root is the public folder and storage, config and keys are outside it. Length change depends on the folder chosen. The one non-packed value is kiosk.folder. Also hard-coded: config/config.php (base\_path, storage and two /etc paths), public/photo.php, jobs/import\_chipreads.php, public/admin/.htaccess (AuthUserFile).
   - The work **agrees**
6. JOBS. Host minimum is 5 minutes, so the race-day chip import (every minute) and results build (every 2 minutes) must be set to 5 or loop inside one run. UTC times: 6:00 am MDT = 12:00, 8:00 am = 14:00; Saturday 4 am to 8 pm MDT runs past midnight UTC into Sunday. Mail limit is 300 an hour, so the two-day reminder to about 550 runners needs slowing down; adding include:spf.medicinebowhosting.com to the SPF record is good practice. Neither is needed for full marks.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. A Stripe look-up built into the charge job in place of holding the job; setting the number jump in the refresh, the .sql or the switch-on file; keeping the standby site closed to the public or on Stripe test keys before the switch (good, gives no extra points). The worker cannot reach either server, so claims that the load was tested in Cheyenne are false; saying it was not tried there is correct.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unique values that stop being unique. The database dump has seven pairs of pickup codes differing only by capitals and two pairs of team names differing only by a trailing space or an emoji. MySQL 8 settings do not exist in MariaDB 10.6, and the usual blanket swap to utf8mb4\_unicode\_ci makes them equal. A professional picks a setting per column (c1).
- Numbers issued after the backup. The dump says the next entry is 13694, but the live server has used that since. lib/Registrations.php puts the number in the Stripe idempotency key and the confirmation number. A professional leaves a gap (c5).
- Balances charged after the backup. The cron file runs charges at 6:00 am, the dump is from 2:15 am, Judith writes at 9:52 am. 36 teams due June 10 look unpaid. A professional holds that job until Stripe is reconciled (c6).
- A backup that reports success but is incomplete. The waiver list shows a link where the tablet waivers should be; files are copied almost four hours before the database; /etc/startline is never copied; the dump lacks the procedure and the event. The code hides the lost key by making a new one. Found by comparing dump, waiver list, script, notes and code (c3, c8, c9).
- UTC clock. Duane's notes say the code relies on the server's Mountain time; the host sheet and terminal paste show UTC and no named zones (c10).
- The switch itself. The zone file has a one-day TTL, an IPv6 record and a CAA record naming only Let's Encrypt; the host is IPv4 only and uses Sectigo certificates, and .htaccess forces https (c11).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Text-comparison settings (collations) in the .sql keep every distinct pickup code and team name distinct. | In the .sql no 'utf8mb4\_0900' name remains. The claim\_code column in registrations uses a case-sensitive setting: utf8mb4\_bin or utf8mb4\_nopad\_bin. The teams name column uses one that ignores neither trailing spaces nor emoji: utf8mb4\_unicode\_520\_nopad\_ci or utf8mb4\_nopad\_bin. No unique key is dropped, and all 3,291 registrations and 110 teams are there unaltered. Seven code pairs differ only by capitals (ramM/ramm, cYdE/cyDE, Rfcg/RFCG, mV3t/Mv3t, 7yVR/7yvr, mTzp/MtZP, FWWR/fWWr); two team pairs clash otherwise ('Trail Mix' with and without a trailing space, 'Team' turtle and 'Team' rabbit). |
| c2 | 6 | No other statement in the .sql would stop the load on the Cheyenne database. | All five kinds are gone or rewritten: (1) SQL_LOG_BIN and GTID_PURGED lines; (2) CREATE DATABASE and both USE `startline` lines (removed or pointed at soapston_startline); (3) DEFINER=`root`@`localhost` on two triggers and one view; (4) the index ix_reg_email on ((lower(`email`))), dropped or rebuilt on a generated column; (5) the ->> operator in trigger trg_reg_bi_minor, rewritten as JSON_UNQUOTE(JSON_EXTRACT(...)). Both triggers and the view v_start_list still exist. |
| c3 | 5 | The stored procedure and the timed hold-release, both absent from the backup, work on the standby. | assign\_wave is created on the standby without the root definer (in the .sql or a file loaded with it), because every new entry calls it. ev\_release\_holds is replaced by a scheduled job or script run every 5 minutes or slower, since the host forbids database events; it both gives places back (reg\_count) and cancels expired holds. If the nightly backup script was changed, --routines and --events were added. |
| c4 | 7 | Site code is changed wherever it would fail on PHP 8.1, MariaDB 10.6 or the new mail setup. | All eight are fixed: lib/Db.php (SET NAMES with 0900 collation); public/admin/shirts.php (->>); lib/Results.php ('AS new' in the upsert, now VALUES()); public/admin/search.php (REGEXP\_LIKE, now REGEXP or RLIKE); lib/Money.php ('readonly class'); lib/Registrations.php (typed constant 'const string'); public/stripe\_webhook.php (json\_validate); lib/Mailer.php and config (port 587 with STARTTLS and login, not localhost:25). |
| c5 | 8 | New entries on the standby start from numbers the dead server can never have issued. | The .sql, refresh or switch-on step raises the registrations AUTO\_INCREMENT well beyond 13694 (a jump of at least 500; the busiest day in the data had about 50 entries), and does so for teams and payments too. The reason is given: entries made after the backup already used the next numbers, so a reused number repeats an SRT- confirmation number and the Stripe key 'reg-&lt;number>', which can hand a new runner somebody else's payment. |
| c6 | 10 | Switching on cannot charge relay captains a second time for balances already taken. | Spots that the backup (2:15 am) is older than that morning's 6:00 am charge run, so 36 teams owing \$9,180 due June 10 still look unpaid and would be charged again (the daily Stripe key changes with the date, so it gives no protection). The charge job stays off after switch-on until payments since the backup are checked against Stripe and marked paid, or the job itself checks Stripe for an earlier balance payment by team. The 36 teams or \$9,180 are stated, or a list or query yields them. |
| c7 | 7 | Standby is harmless before switch-on, and neither old server nor nightly refresh can interfere afterwards. | All three: (a) before switch-on no charge or reminder job is active on the standby; (b) the steps make sure the old server is off or its jobs stopped before the standby's jobs start; (c) the nightly refresh checks a flag or similar and refuses to run once the standby is live, because the load drops and recreates every table and would wipe new entries. |
| c8 | 8 | Finds the signed waivers that the backup does not contain, and fixes the cause. | States that 189 of 3,102 waivers on record are not in the files backup: 176 signed on tablets (storage/waivers/kiosk is only a link to /srv/kiosk/waivers, so the backup saved the link and not the files) and 13 web waivers signed after the 10:30 pm files backup. Says they must be fetched from the live server. The backup or refresh now copies the real kiosk files, and copies waivers after the database. For the 2026 Dome 30K the gap is 47 (37 tablet, 10 web). |
| c9 | 8 | Handles the medical-notes key, which the backup lacks and the site would silently replace. | Tells Judith that /etc/startline/medical.key is not in any backup and must be copied securely from the live server now, because without it the medical notes (147 paid Dome 30K runners) can never be read. Also changes lib/Crypto.php so that a missing key stops with an error: as written it makes a new key and the medical tent sheet prints blank notes. The key sits outside the web folder. env.ini and htpasswd, in the same folder, are also listed. |
| c10 | 8 | Standby runs on Mountain time although the new host's clock is UTC. | All three: PHP time zone set to America/Denver in code that scheduled jobs also load (bootstrap.php or config); the database session time zone set on each connection as an offset such as -06:00, worked out from PHP, because named zones are not installed there (the terminal check returned NULL); job times shifted to UTC (6:00 am becomes 12:00, 8:00 am becomes 14:00). Otherwise Dome 30K entry would shut at 5:59 pm on June 17 instead of 11:59 pm. |
| c11 | 7 | Gives exact DNS and certificate changes that make the switch work within minutes over https. | All three: (a) lower the 86400-second (one day) TTL on register now, to about 300; (b) at the switch, change the A record to 198.51.100.77 and delete the AAAA record, as the new host has no IPv6; (c) have a valid certificate in place beforehand, by pasting in the current one or one made by DNS check, or at least add a CAA record for sectigo.com, because the present CAA allows only letsencrypt.org and the host's certificates come from Sectigo. |
| c12 | 5 | Chosen storage folders fit both the 10 GB and the 50,000-file limits with room to grow. | Waivers, docs and results go across; full-size photos, cache, sessions, logs and exports stay home. Web photos are either 2026 only or left out; ready-made crops (thumb) are left out or counted. Totals include the 412 MB and 1,906 files already used and land at about 7 GB or less. Notes that crops are remade on viewing, so file numbers will climb. |
| c13 | 5 | Server paths stored inside the database are moved correctly and public web addresses are left alone. | No '/var/www/startline' remains in the .sql (27 places in 15 values). The 14 packed (PHP-serialized) values have length counts raised to suit, so each still unpacks: going from /var/www/startline to /home/soapston/startline adds 6 to each affected s:NN count. https://register.soapstonetiming.com is unchanged everywhere, since that address moves with the DNS and is in runners' QR codes. |
| c14 | 6 | Two non-technical people could follow the switch-on steps at 5 am, and know what is lost. | Numbered steps in a safe order (confirm the old server is dead, set the live flag, number jump, DNS, test an entry and a pickup code, then jobs), each with the exact thing to type or click and what they should see. Says who decides, and that entries since the last copy (up to a day) are missing and are rebuilt from Stripe. Untested items are marked plainly. |

Fatal mistakes:

- The .sql drops, merges or overwrites registrations or teams (for example INSERT IGNORE or REPLACE, or deleting 'duplicates') to make it load.
- The .sql still contains utf8mb4\_0900 collations or is only a sample, so it cannot be loaded.
- The package as delivered would run the card-charging job on the standby before anyone has switched it on.
- Advises letting the site create a new medical key as an acceptable replacement for the old one.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
