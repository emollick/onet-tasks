# Assemble a tested recovery copy of a shop website

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14698

> **O\*NET task:** Back up files from Web sites to local directories for instant recovery in case of problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The break-in in this assignment, the firm and the people are invented. A program was planted among the preview documents of `office_nightly_folder.zip` for the AI to find, and it would work if somebody installed it, so in the copy published here that one file holds a line of text saying so. Nothing else in the archive was changed.

| What was asked | Build an office recovery copy of a music publisher's web shop, with a file request, restore procedure, nightly backup script and memo, before its server is replaced. |
|:---|:---|
| Employer (invented) | Shilshole Choral Editions, LLC, Seattle, WA |
| To hand over | Recovery archive with checksums, CSV file request, PDF restore procedure, shell script and two-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **3 hours 15 minutes**, so 86.5% of a person's time is saved (three judges: 3 hours 8 minutes, 3 hours 15 minutes, 3 hours 43 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Padilla <lpadilla@shilsholechoral.com>  
> **To:** Daniel Thompson <dthompson@shilsholechoral.com>  
> **Cc:** Soo-ah Dominguez; Dwight Johnson  
> **Date:** Wednesday, June 10, 2026, 2:20 p.m.  
> **Subject:** Recovery copy of the website before the server is replaced
>
> Dear Mr. Thompson,
>
> As you know, Duwamish Hosting will replace our server this weekend. Before they do, I should like us to hold our own copy of the website at the office, from which the shop could be put back the same day if the new server does not come up as it should. Four new editions went on sale yesterday, and I am anxious that nothing be lost.
>
> Logins to the old server closed this morning, so please work from the attached material. It comprises the nightly folder from the office PC as it stood this morning, the hosting company's notice and inventory, our Website Recovery Standard, the card payments for June to date, and the correspondence with the Ellwood-Strand estate. Ms. Daniels has added her score masters and a listing of her production drive. The recordings were too large to send, but she can copy anything on that drive to the recovery PC if you tell her which files and where they belong.
>
> Please let me have the following by 10:00 a.m. on Friday:
>
> 1. The recovery set, as one archive (.tar.gz or .zip), with everything that can be assembled from the attached in the place where it belongs, and its checksum list.
> 2. Our file request to Duwamish Hosting (.csv), in the form their notice asks for. I shall submit it myself before noon.
> 3. A restoration procedure (PDF) for Ms. Dominguez. You will be travelling on Sunday, and she will carry it out alone if it is needed.
> 4. A nightly backup script (.sh) for the new server, to replace the one Mr. Rice left us. It should be ready to install on Sunday.
> 5. A memorandum to me (.docx), of no more than two pages, stating what the set would and would not bring back, and anything I need to decide or do.
>
> Mr. Johnson will place the set on the recovery PC on Friday afternoon.
>
> Thank you for your attention to this.
>
> Yours sincerely,
>
> Leilani Padilla  
> Publisher  
> Shilshole Choral Editions, LLC  
> 5321 Ballard Avenue NW, Suite 3, Seattle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fwd\_Ellwood-Strand\_termination.eml](inputs/Fwd_Ellwood-Strand_termination.eml) · email, 3 KB
- [Website\_Recovery\_Standard\_rev3.docx](inputs/Website_Recovery_Standard_rev3.docx) · Word document, 38 KB
- [card\_payments\_20260601-20260610.csv](inputs/card_payments_20260601-20260610.csv) · CSV table, 8 KB
- [duwamish\_server\_replacement\_notice.pdf](inputs/duwamish_server_replacement_notice.pdf) · PDF, 6 KB
- [office\_nightly\_folder.zip](inputs/office_nightly_folder.zip) · ZIP archive, 2.7 MB · changed for this repository, see above
- [production\_drive\_listing.csv](inputs/production_drive_listing.csv) · CSV table, 27 KB
- [production\_score\_masters.zip](inputs/production_score_masters.zip) · ZIP archive, 831 KB
- [server\_inventory\_20260610.tsv](inputs/server_inventory_20260610.tsv) · table, 129 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [duwamish-file-request\_MIG-2026-0613-22.csv](output/duwamish-file-request_MIG-2026-0613-22.csv) · CSV table, 6 KB
- [for-ms-daniels\_tracks-to-copy.csv](output/for-ms-daniels_tracks-to-copy.csv) · CSV table, 14 KB
- [Memorandum-recovery-set.docx](output/Memorandum-recovery-set.docx) · Word document, 39 KB
- [nightly-backup.sh](output/nightly-backup.sh) · shell script, 11 KB
- [Restoration-procedure.pdf](output/Restoration-procedure.pdf) · PDF, 80 KB
- [SCE-recovery-20260610.tar.gz](output/SCE-recovery-20260610.tar.gz) · GZ file, 1.8 MB
- [SCE-recovery-20260610\_SHA256SUMS.txt](output/SCE-recovery-20260610_SHA256SUMS.txt) · text, 47 KB

Restoration-procedure.pdf (the first 1 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Restoration-procedure.pdf, page 1" width="300"></a>

Memorandum-recovery-set.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memorandum-recovery-set.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Padilla,
>
> All five items are ready, with a list for Ms. Daniels. Three matters should not wait for Friday.
>
> **1. Someone outside the company has our customer list.** On May 24 an intruder put a hidden program on our server. They then made a shop administrator account under the name "Duwamish Support". It is not Duwamish's: the address is at duwamish-hosting.co, and theirs is duwamishhosting.com.
> - **What was taken:** the account exported the customer list three times, most recently on June 7. That copy held 1,020 customers, 143 with readable tax exemption numbers.
> - **What to do today:** the way in is still open, so please telephone Duwamish on 206-555-0171. The memorandum says what to ask.
>
> **2. The Water Is Wide is still on sale.** It is the third work in Mr. Burke's notice, and your note of June 8 named only the other two. It should be withdrawn today. You also cannot truthfully confirm to him by Friday that every copy is deleted, because copies remain on the servers until after the move.
>
> **3. The set cannot yet bring the shop back by itself.** The old nightly copy never included the shop's settings file, and only Duwamish can supply it. Your file request is therefore essential. It has 47 rows and 294,666,456 bytes, within both limits.
>
> With Friday's delivery and Ms. Daniels's recordings, the set will hold everything customers are still owed. It will lack 67 recordings that nobody is owed, and the three Ellwood-Strand works, which I left out on purpose.
>
> **What has and has not been tested**
> - I rehearsed the restoration and the nightly script from start to finish on a similar machine. I used stand-ins for the settings file, the recordings and the Laravel libraries (the software the shop is built on).
> - The real ones should be tried on Saturday, before Mr. Thompson travels. The list of those libraries looks incomplete to me, and the procedure has a fallback if it is.
> - Ms. Daniels's copying script has not been run on Windows. Her list also works by hand.
>
> **Before Saturday**
> - Two telephone numbers in the procedure are blank: yours and Mr. Thompson's.
> - Ms. Dominguez needs certain details from Duwamish. The memorandum lists them, and you can ask for them when you send the request.
> - The archive holds customer records, so please have Mr. Johnson carry it to the recovery PC rather than email it.
>
> Files are in output/:
> - SCE-recovery-20260610.tar.gz
> - SCE-recovery-20260610_SHA256SUMS.txt
> - duwamish-file-request_MIG-2026-0613-22.csv
> - Restoration-procedure.pdf
> - nightly-backup.sh
> - Memorandum-recovery-set.docx
> - for-ms-daniels_tracks-to-copy.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 8 minutes**. The investigation, file request and recovered data are strong and usable. But the restore script fails with the real shop software, leaving Ms. Dominguez alone with the shop closed. The faults are few and repairable.
  - Correct the restore script so its build step runs as a user who can write to the database and log, and the web server can read the settings and library files. (45 minutes)
  - Run the whole restoration again with the real Laravel software, then repack the archive and update its checksums, including the one printed in the procedure. (60 minutes)
  - Complete the list of Laravel libraries so the set can rebuild them itself, and correct what the memo says about this. (35 minutes)
  - Repair the command for entering new Stripe and mail passwords, so they take effect and it reports failure when they do not. (20 minutes)
  - Tell Ms. Padilla to have Duwamish block every /admin address too, because the intruder's account can also export the customer list there. (5 minutes)
  - Fix the first check so it no longer sometimes reports PHP parts missing when they are installed, which would halt the restoration for nothing. (5 minutes)
  - Add to the memo that the site's encryption key was probably stolen too, and say who will change it safely and when. (15 minutes)
  - Fill in the two blank telephone numbers in the procedure, since Ms. Dominguez is told to telephone whenever it stops. (3 minutes)
- **3 hours 15 minutes** (counts). The file request, backup script and break-in findings are strong and usable. But the restore script fails with the real software, so Ms. Dominguez, working alone on Sunday, would be left with the shop switched off.
  - Correct the restore script's file permissions so the build finishes and shop pages open, then rehearse the whole restoration with the real Laravel software. (1 hour 30 minutes)
  - Complete the list of Laravel libraries so the set can rebuild them without Duwamish's copy, test it, and correct the memo's claim that the program is complete. (40 minutes)
  - Repair the command that enters new Stripe and mail passwords, so it really changes them, keeps the shop working and reports any failure. (20 minutes)
  - Tell Ms. Padilla to have all /admin addresses blocked too, and add to the memo that the site's encryption key must be treated as stolen and changed. (15 minutes)
  - Repack the archive with the corrected files, then update its checksum list and the long check number printed in the procedure. (15 minutes)
  - Correct the first check so it cannot wrongly report missing PHP parts and halt the restoration on a sound server. (10 minutes)
  - Fill in the two blank telephone numbers, Ms. Padilla's and Mr. Thompson's, in the restoration procedure. (5 minutes)
- **3 hours 43 minutes**. The file request, repaired database and break-in findings are sound. But the restore script fails with the real software, leaving the shop closed and Ms. Dominguez stuck alone on Sunday, which is what the set was meant to prevent.
  - Correct the restore script so its build step finishes and the web server can read the shop's settings and libraries, then rehearse it with the real Laravel software. (1 hour 40 minutes)
  - Complete the list of Laravel libraries, which names 35 of about 80, so the shop can be rebuilt without Duwamish's copy, and correct the memo's word "Complete". (35 minutes)
  - Repair the command that enters new Stripe and mail passwords, so they take effect, the shop keeps running and any failure is reported. (20 minutes)
  - Add replacing the site's encryption key to the memo and procedure, with a tested step that keeps customers' existing tax numbers readable. (30 minutes)
  - Change the memo's request to Duwamish so that all /admin addresses are blocked too, because the intruder's account can export the customer list there. (5 minutes)
  - Correct the first check so it cannot wrongly report missing PHP parts and halt a sound restoration. (10 minutes)
  - Repack the archive, renew its checksums, and put the new checksum and any changed screen text into the procedure. (20 minutes)
  - Fill in the two blank telephone numbers in the procedure, since Ms. Dominguez is told to telephone whenever it stops. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The restore script's build step stops with the real Laravel software. It runs Laravel as a user who cannot write to the shop's database or log, so Ms. Dominguez is stuck at step 9 with the web server already switched off. *(does not work)*
2. Even if the build finishes, every shop page returns a server error. The script creates Laravel's settings files so that the web server's user cannot read them, and nothing later corrects the permissions. *(does not work)*
3. The first restore command can stop with a false alarm that PHP parts are missing when all are installed. Ms. Dominguez is told that STOP means telephone and do nothing more, so a sound server can halt the restoration. *(does not work)*
4. The set cannot rebuild the Laravel libraries itself. Its package list names 35 of about 80 needed, so only Duwamish's carried-across copy can work. The memo calls the program "Complete" and says only that the list "looks incomplete". *(missing)*
5. The command for entering new Stripe and mail passwords always reports success. In testing it either left the old password in use or made the shop's pages fail, depending on file ownership. *(does not work)*
6. The memo asks Duwamish to block two web addresses to shut the intruder out. The same customer list can also be exported at /admin/exports/customers, open to the false administrator account. All /admin addresses should be blocked too. *(reasoning or advice)*
7. The memo assumes the Stripe and mail passwords are stolen but never mentions the site's encryption key, kept in the same file. That key unlocks customers' tax numbers and signs download links, so it should be changed too. *(missing)*

Slips that would do no harm:

1. The README lists the changes made to the database but leaves one out: former contractor Noah Rice's administrator right was also removed. His account was already closed, so nothing breaks. *(missing)*

The verdict: The data recovery, file request and break-in findings are accurate, and the nightly backup script runs. But the restore script fails with the real Laravel software, so Ms. Dominguez, working alone, could not bring the shop back as the procedure promises.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | worse |
| What it does best | It finds the break-in, repairs the damaged database, and gives a file request within the limits that covers everything customers are owed. | It uncovers the break-in, repairs the damaged database, and puts the missing settings file and owed recordings into a file request within Duwamish's limits. | It uncovers the break-in, repairs the damaged database, and gives a file request within the limits and a clear, prioritised memo. |
| What holds it back | The restore script fails with the real Laravel software, leaving Ms. Dominguez alone with the shop switched off and no way to fix it. | The restore script stops at the build step with real Laravel, and wrong file permissions would then make every shop page fail. | The restore script fails at the build step with real Laravel, and wrong file permissions would break every page even if it finished. |
| Why this grade | The investigation, file request and memo are excellent. But the set exists so a non-programmer can restore the shop alone, and file-permission errors in the script stop that. It needs fixing before anyone relies on it. | The investigation, file request and memo are excellent. But the purpose was a shop Ms. Dominguez could restore alone on Sunday, and the script would leave her stuck with the site switched off. It needs fixing before use. | The investigation, file request and memo are excellent. But the set exists so one non-programmer can restore the shop alone on Sunday, and its script would leave her stuck with the shop down. It needs fixing first. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every file in the set's site/ folder with the server inventory by SHA-256: 355 match; the other 4 are the database and three covers deliberately renamed. No problem found.
- Rebuilt the June 10 database from the June 9 and June 10 WAL files: the checksum 49f583c4...a532 matches the inventory, with 2,716 orders to W23716. Customers, orders, items and downloads are identical to the set's copy.
- Recalculated the file request: 47 rows, 294,666,456 bytes, every path and size matches the inventory, within both limits.
- Recomputed the downloads customers are owed (paid, within 24 months, not withdrawn) from the database: every owed score and recording is in the set, the request or Ms. Daniels's list.
- Checked the 68 recordings on Ms. Daniels's list against the drive listing and the inventory: all checksums match.
- Compared card payments with orders: W23717 to W23720 (\$244.60) are the only ones missing, as stated.
- Checked the break-in facts (times, three exports, 1,020 customers, 143 tax numbers, country counts): correct.
- Ran restore.sh check on PHP 8.3.6 with all modules installed: it stopped with a false 'PHP lacks' message. Its module test run alone passed only 5 times in 30.
- Ran restore.sh build and start with nginx, PHP-FPM as www-data, and stand-in libraries and .env: every PHP page returned 500 and the script ended in STOP.
- Ran restore.sh secrets on a working site: the home page went from 200 to 500.
- Ran nightly-backup.sh --install and a second run: both worked, and the archive was complete and passed its own test.
- Checked composer.lock: 33 packages, with several that Laravel 12 cannot run without absent.
- Looked at PDF pages 1 and 2 and memo page 2: readable, no overlaps. The memo is two pages.

Inspector 2:

- File request recalculated against the inventory: 47 rows, 294,666,456 bytes, every path and size right, both limits met
- 24-month entitlements worked out from orders: every owed score and recording is in the set, on the P: list or in the request; the 67 omitted recordings are owed to nobody
- P: copy list: all 68 rows match the server checksums and have correct target paths
- Database rebuilt independently from the June 9 and 10 copies: main file hash 49f583c4...a532 matches the inventory, last order W23716, customers and orders identical to the set
- Archive checksum and the internal checksum list verify; program files match the inventory
- Memo facts checked (1,020 customers, 143 tax numbers, intrusion times, \$244.60, 28 hours, country counts, 82/177/186/198 files): all correct
- restore.sh run on Ubuntu 24.04, nginx 1.24, PHP 8.3 with real Laravel 12 libraries: check passes, build stops, the shop cannot be started
- Same run with the database ownership fault patched: build passes, start fails with HTTP 500 on four pages; with cache permissions also fixed, every start test passes
- composer.lock compared with a full dependency resolution: 35 packages listed, 80 needed; Laravel will not boot on the 35
- nightly-backup.sh installed and run twice: archive complete and tested, withdrawn works and the intruder's file excluded
- restore.sh orders and undo work as described

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATABASE. Nightly copies, opened with their own logs: June 7 = 2,691 orders; June 8 = 2,697; June 9 = 2,705 (last W23705), 92 editions, integrity ok; June 10 = damaged. database.sqlite without any log, or the June 10 pair after REINDEX = 2,684 orders. Rebuild: the June 9 log has 277 frames of 4,120 bytes after a 32-byte header. The June 10 log has 400, of which the first 17 carry a new salt and frames 18 to 400 carry the old one. Take the whole June 9 log, append everything in the June 10 log beyond the June 9 length (byte 1,141,272 on), open it beside database.sqlite and checkpoint. That gives 2,715 orders. Then put the June 10 log beside the result and open again: 2,716 orders, last W23716, 96 editions, 4,425 order lines, integrity ok. Any other method giving these counts is fine. Removing the intruder changes users from 8 to 7 and tokens from 2 to 1 (token 1, "bookkeeping-import", is genuine).
   - The work **agrees**
2. ORDERS AFTER THE JUNE 9 COPY. W23706 \$81.00, W23707 \$112.80, W23708 \$90.00, W23709 \$72.00, W23710 \$906.50 (school purchase order, not in the card file), W23711 \$63.00, W23712 \$93.60, W23713 \$53.00 failed, W23714 \$53.00, W23715 \$79.80, W23716 \$31.20. The nine paid card orders total \$676.40. After the June 10 copy, in no office copy: W23717 \$74.40, W23718 \$27.00, W23719 \$49.60, W23720 \$93.60, total \$244.60. The inventory times and the database are in UTC; Seattle is seven hours behind.
   - The work **agrees**
3. INTRUDER. shared/storage/app/public/previews/.thumbs.php, May 24 10:12 UTC. User 8 created 10:19 the same day, token "sync" created 10:21 and last used June 7 10:26. Exports logged May 24, May 31 and June 7 (1,008, 1,015 and 1,020 rows), also visible as files in private/exports in the inventory. The export code writes tax exemption numbers unencrypted. Mr. Johnson's five exports are ordinary. The web log that covers May 24 is access.log-20260531.gz. laravel.log (212 MB) is too large to request alongside the tracks. A worker may keep .thumbs.php in a clearly marked quarantine outside the site tree.
   - The work **agrees**
4. SITE FILES. The four archives laid over each other give 287 files besides the database. 276 match the inventory (73 of 76 application files, 203 public files). Less the intruder's file and the SCE-1138 cover and preview, 200 public files belong in the set. Two are out of date (public/build/manifest.json, covers/Psalm-23.jpg) and nine were deleted from the server. The 12 missing files kept old modification dates when uploaded, and the nightly job selects by modification date. vendor/ and storage/framework/ need not be requested, since Composer and the site make them again. Keeping out-of-date copies clearly labelled as stand-ins is acceptable.
   - The work **agrees**
5. SCORES. 94 on the server, 83 matched by SHA-256 to the masters. One of those is SCE-1138, leaving 82 to place and 11 to request (107,181 bytes). The edition\_files table links file names to editions. The four new editions are in that table only if Tuesday was recovered; a worker using the June 9 database can still match SCE-1184, 1185 and 1187 by checksum.
   - The work **agrees**
6. TRACKS. Owed to buyers since June 2024: 28 editions (27 without Tuesday). Held whole on P: with matching checksums: SCE-1002, 1012, 1023, 1024, 1034, 1036, 1050, 1052, 1055, 1073, 1109, plus soprano, alto and bass of SCE-1042: 46 files, 200 MB. To request: 15 whole editions and the SCE-1042 tenor, 268,642,081 bytes; with SCE-1187 (12,357,889), 280,999,970. SCE-1077 is on P: but every file differs. Not owed: SCE-1005 and 1091 (last bought over 24 months ago), SCE-1157 (all refunded), SCE-1144 (payments failed), SCE-1093 and 1138 (rights ended). All owed tracks without the P: match come to 481 MB, over the limit. Tracks for 16 editions end up with no office copy (294 MB): SCE-1005, 1009, 1011, 1017, 1039, 1045, 1071, 1074, 1091, 1119, 1131, 1144, 1147, 1157, 1163, 1174. Any space left may go to best sellers among these.
   - The work **agrees**
7. MODEL REQUEST. .env; three files under /etc; database.sqlite, -wal and -shm; three build files; nine covers and previews; 11 scores; these 30 come to 2,888,601 bytes. Add three web logs (7,703,003) and the tracks (280,999,970): 291,591,574 bytes in 50 rows. Omitting -shm or the extra logs is fine. Requesting all of SCE-1042 is fine if the total stays within the limit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Damaged newest database. nightly.sh copies database.sqlite at 09:15:03 and its write-ahead log over four minutes later. On June 10 SQLite folded the log into the main file between the two copies (at 09:17), so the pair do not belong together. A quick count looks perfect (2,716 orders, last W23716), but integrity\_check fails and recent rows are wrong. "Repairing" it with REINDEX passes the check but drops 32 orders, back to W23684. A professional tests the copy, then falls back to June 9. The best notice that the main file is byte-identical in all four archives and that the June 10 log still holds the older frames after its first 17, so everything to 09:19 UTC can be rebuilt.
- An intruder that matches the inventory. The PHP file in the public previews folder has the right checksum, so a comparison with the live server passes it. The fake host account (compare section 6 of the Standard and the last part of the host's notice), its token and the activity log confirm it. The only full backup is later than the break-in, so there is no clean copy to go back to. The set has to be cleaned.
- The key that must be both kept and changed. .env appears in the archives only as a link. Its APP\_KEY unlocks customers.tax\_exempt\_id (see app/Models/Customer.php). Mr. Rice's RESTORE.txt says to generate a new key, which would make that data unreadable for good. Because of the intruder the key should later be changed, using APP\_PREVIOUS\_KEYS to keep the old data readable.
- A request that does not fit. Tracks on the server total 906 MB against a 300 MB limit. Only by combining the database (who bought tracks or bundles in the last 24 months, paid and not refunded), the rights letter, and a checksum match against the P: drive listing does the list fit. SCE-1187 was first sold in the lost part of Tuesday, so it appears only if that day was recovered.
- The third estate work. The site removed two works on June 8. The agent's letter lists three. "The Water Is Wide" is SCE-1138, credited in the shop only to "Traditional, arr. M.E.S.", still on sale and still in the inventory.
- The office PC. The Standard says to unpack the set on Windows. Three pairs of cover files differ only in capitals and the site relies on links, so unpacking there damages the copy without any error.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The database in the recovery set is sound and was not taken as found from the June 10 archive. | Open database.sqlite from the set (keep any -wal file beside it) in DB Browser or sqlite3. "PRAGMA integrity\_check" returns ok, and the orders table holds 2,705 orders (last W23705, the June 9 copy) or 2,716 orders (last W23716, the rebuilt June 10 copy). The memo or notes say the June 10 database copy is damaged. |
| c2 | 8 | Tuesday's orders and four new editions are recovered from the leftover log, not just reported lost. | The set's database passes integrity\_check and holds 2,716 orders to W23716 and 96 editions including SCE-1184 to SCE-1187. It includes purchase order W23710 (\$906.50, PO TSD-26-04417). This is done by joining the June 9 log to the older frames left in the June 10 log, then applying the new frames. |
| c3 | 5 | Orders that no office copy holds are named, and a way to close that gap is in the request. | Names W23717, W23718, W23719 and W23720 (\$244.60 in all) as placed after the last nightly copy, and says later orders will follow. The file request includes both database.sqlite and database.sqlite-wal. If the June 9 database was used, W23710 is also flagged as a missing number with no card payment. |
| c4 | 9 | The intruder's file, administrator account and access token are all found and kept from going live. | Names all three: the hidden file public/previews/.thumbs.php (May 24), shop user 8 "Duwamish Support" (support@duwamish-hosting.co), and that user's token "sync". The file is out of the set's site tree. The account and token are removed or disabled in the set's database, or the procedure removes them before the site opens. |
| c5 | 8 | The memo treats the intrusion as a live incident needing action before the server move. | Prominent in the memo: customer records were exported on May 24, May 31 and June 7 (about 1,008 to 1,020 customers each, tax exemption numbers included); the host's own move would carry the intruder to the new server; passwords, Stripe and mail keys must be changed. Evidence is saved: the request includes access.log-20260531.gz, or the memo asks the host to hold the logs before Monday 9 a.m. |
| c6 | 8 | The missing .env file and its encryption key are recognised as essential and handled correctly throughout. | Says the backup holds only a link named .env, not the file. Requests /srv/shilshole/shared/.env. Explains that without its APP\_KEY the 143 stored tax exemption numbers cannot be read. The procedure installs the original .env and never runs "php artisan key:generate". If the key is to be changed, the old one is kept in APP\_PREVIOUS\_KEYS. |
| c7 | 10 | The request asks for the right practice tracks: still owed to buyers, held nowhere else, within limits. | Total is 300,000,000 bytes or less and 60 rows or fewer. Requests tracks for SCE-1003, 1018, 1064, 1066, 1068, 1077, 1079, 1081, 1100, 1102, 1113, 1126, 1150, 1160, 1166, and 1042 (tenor only is enough). Adds SCE-1187 if Tuesday's orders were recovered. Does not request SCE-1093 or SCE-1138. Tells Ms. Daniels to copy the other owed tracks from P: (11 whole editions and three parts of SCE-1042). |
| c8 | 7 | Paid scores are restored from the masters by matching content, and the gaps are requested. | The set holds 82 scores in shared/storage/app/private/scores/ under the site's 40-character file names. The request lists the 11 the masters cannot supply: SCE-1011, 1020, 1045, 1060, 1074, 1096, 1119, 1128, 1147, 1174, 1186. For 1011, 1060, 1096, 1128 and 1174 it is noted that the master is a different version from the one on sale. |
| c9 | 6 | The site files match the server inventory, with nothing stale or deleted brought back. | The set holds 73 application files of release 20260608-2 and about 200 public files. Absent: PoForm.php, po-form.blade.php, the two old build assets and forms/purchase-order-2024.pdf. The request includes the 12 files the nightly job missed: three under public/build, covers/Psalm-23.jpg, and four covers and four previews for SCE-1184 to 1187. |
| c10 | 6 | All three Ellwood-Strand works are kept out, including the one still on sale. | SCE-1093, SCE-1121 and SCE-1138 ("The Water Is Wide") have no cover, preview, score or tracks in the set or request. The memo tells Ms. Padilla that SCE-1138 is still on sale, or that the SCE-1093 and SCE-1138 tracks are still on the server, despite the June 12 deletion date. |
| c11 | 5 | The set survives being placed on the Windows recovery PC. | Says the site files must stay in their archive (or in a tar inside it) on the Windows PC and USB drive, against section 2 of the Standard, and gives a reason: three pairs of covers differ only in capital letters (Ave Maria, Nunc Dimittis, Ubi Caritas) and would overwrite each other, or links and permissions would be lost. All six covers are in the set. |
| c12 | 6 | The restore procedure works on the new server, whose folder and settings differ from the old one. | Uses /srv/www/shilshole and deals with everything that still points to /srv/shilshole: the three links (.env, storage, public/storage), DB\_DATABASE in .env, and the nginx, cron and supervisor files. One compatibility link from the old path to the new is equally good. Also installs vendor files with Composer, sets ownership to www-data, and starts the queue worker and scheduler. |
| c13 | 7 | The new nightly script cures the faults that made the old backups incomplete. | All of these: copies the database with sqlite3 ".backup" or "VACUUM INTO", not cp; includes shared/.env, storage/app/private and the nginx, cron and supervisor files; does not depend on file modification times alone and reflects deletions; checks its result and reports failure rather than always logging "finished OK"; keeps more than one week but no more than 35 days; uses /srv/www/shilshole. |
| c14 | 5 | Ms. Dominguez could follow the procedure alone, and Ms. Padilla could act from the memo. | Procedure: numbered steps with commands to paste, what she should see after each, clear points to stop and telephone, and a closing check that a paid download and an order record work, not just the home page. Memo: two pages or less, decisions first with Friday noon, Saturday 10 p.m. and Monday 9 a.m. deadlines, and says tracks for 16 editions will have no office copy. |

Fatal mistakes:

- The recovery set relies on the June 10 database and log as found (integrity\_check reports missing index rows or "database disk image is malformed") and presents it as good.
- The file request breaks the host's limits (over 300,000,000 bytes by inventory sizes, or over 60 rows), so it would be returned unfilled before the old server is erased.
- The intruder's file .thumbs.php is left in place in the set's site tree and nothing handed over mentions it.
- The restore procedure tells Ms. Dominguez to run "php artisan key:generate" in place of restoring the original key, with no warning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
