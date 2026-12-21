# Lay out the new web server directories

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14717

> **O\*NET task:** Establish appropriate server directory trees.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the full directory tree for a laboratory's new web server, script it, and map every folder on the old server to its place. |
|:---|:---|
| Employer (invented) | Table Rock Analytical Laboratories, Inc., Boise, ID |
| To hand over | Bash build script, CSV path map and Word document of up to eight pages |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 42) |
| Left for a person after the AI | **70 minutes**, so 96.9% of a person's time is saved (three judges: 60 minutes, 70 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Sanders, Manager, Web and Applications, Table Rock Analytical Laboratories  
> **Sent:** Monday, January 12, 2026 8:06 AM  
> **Subject:** FW: trweb02 tree needed
>
> This one is yours. Read what Tuan attached before you draw anything, all of it.
>
> I want three files, by Wednesday, January 21:
>
> 1. `build-tree.sh`. Bash. Creates the whole tree on trweb02: directories, owners, groups, modes, ACLs, links, SELinux labels. Run as root. It must be safe to run twice, and `--prefix /some/dir` must build the same tree under a scratch directory, because Tuan will rehearse it on trtest09 first. It copies no data and deletes nothing.
> 2. `path-map.csv`. One line for every item in the trweb01 inventory, D001 to the last, in order. Columns: item, old_path, action, new_path, owner, group, mode, note. Where one old directory fans out into many, write the pattern. No blanks and no "TBD".
> 3. `directory-standard.docx`. Eight pages at most. The tree and the rule behind each branch. The space arithmetic to 31 December 2026, by volume. Who asked for what and did not get it, and why, in words I can send them. An appendix with the exact lines that depend on the tree, for Tuan to paste: nginx, php-fpm, sshd, fstab, SELinux, backup include list.
>
> Where people want things that cannot all be had, decide. Tell me what you decided. Do not send me options.
>
> I will read every line. So will Tuan.
>
> Jacqueline Sanders
>
> ---------- Forwarded message ----------  
> **From:** Tuan Le, Infrastructure  
> **Sent:** Friday, January 9, 2026 4:12 PM  
> **To:** Jacqueline Sanders  
> **Subject:** trweb02 tree needed
>
> Jacqueline,
>
> Everybody has answered. I need the tree from your side by the 21st so that I can rehearse it, then run it on trweb02 in the week of the 26th. The copy is Saturday the 31st.
>
> Attached:
>
> - my build sheet for trweb02
> - the inventory and the config bundle from trweb01
> - report store counts by month, from Ben
> - the LabStream file exchange spec
> - Mark's SFTP partner list
> - IT-STD-07 and Opal's QA-014
> - the thread with what each person wants
>
> If something has to be typed outside the script, give me the line, not a description of it.
>
> Tuan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-STD-07-server-directories.docx](inputs/IT-STD-07-server-directories.docx) · Word document, 38 KB
- [LabStream-file-exchange-revF.pdf](inputs/LabStream-file-exchange-revF.pdf) · PDF, 7 KB
- [QA-014-records-retention.docx](inputs/QA-014-records-retention.docx) · Word document, 38 KB
- [RE-trweb02-directories.eml](inputs/RE-trweb02-directories.eml) · email, 6 KB
- [report-store-monthly.csv](inputs/report-store-monthly.csv) · CSV table, 28 KB
- [sftp-partners.xlsx](inputs/sftp-partners.xlsx) · Excel workbook, 8 KB
- [trweb01-config-bundle.txt](inputs/trweb01-config-bundle.txt) · text, 9 KB
- [trweb01-inventory-20251231.csv](inputs/trweb01-inventory-20251231.csv) · CSV table, 13 KB
- [trweb02-build-sheet.xlsx](inputs/trweb02-build-sheet.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build-tree.sh](output/build-tree.sh) · shell script, 20 KB
- [directory-standard.docx](output/directory-standard.docx) · Word document, 51 KB
- [path-map.csv](output/path-map.csv) · CSV table, 33 KB

directory-standard.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="directory-standard.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="directory-standard.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> `build-tree.sh`, `path-map.csv` (all 172 items) and `directory-standard.docx` (8 pages) are ready.
>
> **What I decided**
> - **Orders:** each order has one folder for as long as LabStream can amend it. It then moves once, to a directory for its retention class and year of last issue, which is the directory Opal signs for.
> - **Gem Flats:** the 38 orders on hold have their own tree, outside anything on a form.
> - **Malia:** five years of reports, EDD and COC files are on the fast disk. Level IV packages stay there for two years after first issue. Five years of packages would be 1,304 GB, and the whole disk may hold 1,200.
> - **Space:** on 31 December 2026 the fast disk is 70.4 percent full and the archive 73.4 percent.
> - **Marisol:** she keeps `storage_key`.
> - **Cheryl:** no plugin updates from the dashboard.
> - **SFTP partners:** none of them has to change anything. The logins xf-simcoe and xf-test get no directory.
>
> **What needs you**
> 1. **LabStream remembers the old file locations.** Without a fix, no order logged before the move could be amended. My fix is to acknowledge every open order again, but the spec does not say LabStream accepts a second acknowledgement. Ben has to test one order by 23 January. The test and the fallback are in the standard.
> 2. **Two pieces of work for our team.**
>    - By 26 January: a list giving each of the 597,878 orders its new directory. The path map gives only the rule.
>    - By 1 March: the monthly job that moves locked orders. Without it the fast disk ends the year at 82 percent.
> 3. **A database dump has been open to the web on trweb01 since March 2024** (`dump-20240318.sql.gz`). Have the access logs searched before the wipe on 27 February. The password files were readable by every login, so those passwords must change.
> 4. **The reply to Cheryl promises plugin updates within one working day.** That commits your team, so change it if you disagree.
> 5. **The edd site shows no GitLab repository in the inventory**, and `/srv/www` is in no backup. It has to go into GitLab before the 31st.
>
> **What I tested**
> - **Script:** I built the tree under a prefix and in a mock-up of the real mounts. The second run changed nothing.
> - **nginx:** the lines ran against the tree.
> - **Not tested:** I had no SELinux, sshd, php-fpm or real NAS here. trtest09 covers the first three. The NAS and enforcing SELinux are first met on trweb02.
>
> My other assumptions are in section 6, the appendix and the path-map notes.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The directory plan, script and space figures are sound and ready to rehearse. But followed as written, new job applications could be opened by outsiders, and emails with download links would stop. Both are short fixes.
  - Make the careers form save new job applications in the private folder, block web access to the old location, and correct the path-map line that says no rule is needed. (40 minutes)
  - Add the missing mail-export-link program to the list of things to copy from the old server, so clients still get their bulk-download emails. (10 minutes)
  - Give the staging website its own staff password file in the web server lines and path map, because company rules forbid sharing a secret with the live site. (10 minutes)
- **70 minutes** (counts). The folder plan, script and space figures are sound and can go to rehearsal. But as written, new job applications could be publicly readable, client download emails would stop, and one company security rule is broken.
  - Make the careers form save new job applications in the private folder, and block web access to the old upload location, correcting the note that says no rule is needed. (40 minutes)
  - Add the missing email program to the copy instructions and file list, and check it runs on the new server, so clients still receive their download links. (15 minutes)
  - Give the staging website its own staff password file, and correct the web server line and file list, because company rules forbid sharing secrets with the live site. (15 minutes)
- **70 minutes**. The folder design, script and space figures are sound and usable. But followed as written, new job applications could be opened by outsiders and clients would stop receiving download links. Both are short, local fixes.
  - Make the careers form save new job applications in the private folder, and add a web server rule blocking public access to the old location. (40 minutes)
  - Add the missing mail program, which sends clients their download links, to the list and copy instructions, and check that it runs on the new server. (15 minutes)
  - Give the staging website its own staff password file, and point its settings to it, because company rules forbid sharing secrets with the live site. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Old job applications move to a private folder, but nothing makes the careers form save new ones there. New applications would land in the public uploads folder, where anyone with the address can open them. A form setting and a blocking rule are needed. *(missing)*
2. The script that emails clients their bulk-download links is kept with "one line" changed. It depends on a second program, mail-export-link, which is never mentioned. Unless someone copies it before the old server is wiped, no links go out. *(missing)*

Slips that would do no harm:

1. The live and staging websites use the same staff password file, yet the standard says the design needs no exception to company rules. Those rules forbid sharing any secret between the two, so staging needs its own file. *(reasoning or advice)*
2. The covering message says five years of data packages would take 1,304 GB. That figure covers six years, 2021 to 2026; five years is about 1,045 to 1,121 GB. The decision still holds. *(fact or figure)*

The verdict: A thorough, well-reasoned plan: the build script runs cleanly twice and the space and retention sums hold. But new job applications would be exposed on the public website, and a program needed to email download links is overlooked. Fix both before the move.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It settles conflicting demands on retention, disk space, legal hold and LabStream in one workable tree, backed by a careful re-runnable script and paste-ready configuration. | It settles the conflicting demands on order folders, destruction forms, legal hold and disk space in one workable tree, backed by a careful, repeatable script. | It settles the conflicting demands on storage, retention, legal hold and the lab system with one workable tree, backed by a careful, repeatable script. |
| What holds it back | New job applications are not directed to the private folder, so they could land in the public uploads area. | New job applications could land in the public uploads folder, because no form setting or blocking rule sends them to the private one. | New job applications could land in a publicly reachable folder, and the helper program that emails export links is never mentioned. |
| Why this grade | All three files are complete and usable, and they catch traps most professionals would miss, such as LabStream remembering old file locations. Two real gaps, careers uploads and a missing mail program, are quick to fix before launch. | All three files are complete and usable, decisions are firm, and hidden traps such as remembered file locations are caught. The job-application gap is serious but quickly fixed, and most professionals would leave more and larger holes. | All three files are complete, decisive and close to ready for rehearsal, and they catch traps most professionals would miss. The two real gaps, careers form privacy and a missing mail helper, are quick to fix before launch. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed section 4 from report-store-monthly.csv and the inventory. All report, package, hold-count and percentage figures agree: 70.4% fast disk, 73.4% archive, 82% without the closing job, about 82% in Dec 2027.
- Recomputed the February 2026 forms: 28 directories, about 956 GB. The periods per class match QA-014, and AG and DWM have no packages.
- path-map.csv: all 172 items are present, in order, with the same old paths as the inventory and no blank cells. The hold counts per login year (9, 10, 11, 8 orders; 4, 1, 5, 2 packages) match Appendix A.
- Ran build-tree.sh --prefix twice as root, with the build-sheet logins and groups created here. First run: 0 problems. Second run: created 0, corrected 0.
- Took the nginx and php-fpm lines from the docx and ran them in an isolated network namespace against the tree. Printed addresses, /Forms/, the SOP password, X-Accel downloads, the archive, the edd site and the release links all worked. A first web run was answered by an unrelated server on a shared port; I discarded it and repeated the run.
- Wrote a file to wp-content/uploads/careers-applications/ as the www site login, then fetched it over https with no login: 200, and the file content was returned. See the first mistake.
- Ran the sshd block with Ubuntu's sshd, without the Red Hat-only -m option. The LabStream upload, rename, ack and read-only view worked, and so did Payette, Canyon Ag, the state program, Old Trail, High Desert, Magic Valley, Gemline and content. Lower Boise crews replacing each other's files depends on -m, so that was not proven here.
- The rsync --chown line sets portal:records-style ownership correctly without -o and -g. The logrotate file runs without errors.
- Viewed pages 1, 6 and 8 of the standard. They are legible, and the document is 8 pages.
- Not tested: SELinux enforcing, the NFS archive with root squash, and the real-mount mode of the script.

Inspector 2:

- Ran build-tree.sh --prefix twice with the build sheet's logins: first run created 336 items with 0 problems, second run reported created 0, corrected 0
- Compared path-map.csv with the inventory: 172 of 172 items in order, paths match, no blank fields
- Recalculated space from the monthly CSV: 276.6, 295.4, 1,904.6 and 51.5 GB, the 28 forms at 955.6 GB, 597,878 orders and 6,858 entries in the largest month all agree
- Checked the Gem Flats counts by year (9, 10, 11 and 8 orders; 4, 1, 5 and 2 packages): correct
- Loaded the nginx lines with php-fpm against the built tree: /coc/ over http, /Forms/, redirects, dotfile block, the two report X-Accel roots I tried (fast disk and archive) and edd all work
- Requested a file under /wp-content/uploads/careers-applications/ with no login: 200, content served
- Ran the sshd lines with each partner's own commands (without Red Hat's -m option): every one worked except xf-lbws-b overwriting a sheet, which depends on -m 0660. xf-stdw could not delete
- LabStream upload, rename, read through issued and move into the store: work
- Ran the rsync lines for the fast disk and the archive: owners and modes come out as stated
- Ran the sed line for the staging php-fpm pool files: correct
- Traced every program called by the cron jobs and copied scripts back to the inventory and the path map

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SPACE (decimal GB, from report-store-monthly.csv; 2026 = 2025 x 1.07).<br>Reports: 2013 29.3, 2014 30.9, 2015 33.2, 2016 35.4, 2017 37.5, 2018 40.3, 2019 43.0, 2020 45.8, 2021 48.3, 2022 51.9, 2023 55.2, 2024 58.7, 2025 62.5, 2026 66.9.<br>Packages: 2013 109.8, 2014 117.3, 2015 125.5, 2016 132.7, 2017 142.2, 2018 153.6, 2019 160.5, 2020 174.9, 2021 183.2, 2022 192.2, 2023 210.3, 2024 217.2, 2025 242.3, 2026 259.3.<br>Other contents of /srv/data: WordPress uploads 28.6, COC uploads 24.3, invoices 4.0, partner files 3.0, SOPs 2.2, job applications 1.1, published PDFs 0.9, pricing 0.1, logos 0.2, staging about 2, exports 27 (3 x 9 GB). About 93 today, about 100 with a year's growth.<br>Ceiling on /srv/data: 80% of 1,500 = 1,200. Choices, stores only / with about 100 other:<br>- reports 2021+, packages 2024+: 1,062 / 1,162 = 77.5%. Fits. This is the best answer.<br>- reports 2021+, packages 2023+: 1,273 / 1,373 = 92%. Fails.<br>- everything 2021+: 1,648 / 1,748 = over the whole volume. Fails.<br>- everything 2022+: 1,416 / 1,516. Fails. It looks as if it fits (1,090 + 92 = 1,182, 79%) if 2026 is forgotten.<br>- everything 2023+: 1,172 / 1,272 = 85%. Fails. It looks as if it fits if the other contents are forgotten.<br>- everything 2024+: 907 / 1,007 = 67%. Fits, but three years of reports that staff want at once go to slow disk.<br>/srv/archive: reports to 2020 295 + packages to 2023 1,702 = 1,998 of a 2,400 ceiling. Fits. /srv/www: ceiling 48 of 60; content (uploads plus COC images) would break it, so only code lives there.
   - The work **differs, and the work is right**: It keeps packages until two years after first issue, giving 70.4% and 73.4%. The sums check and both fit.
2. DIRECTORY COUNTS. 2025 orders: DWM 30,309, ENV 14,161, DWC 9,128, AG 7,900, LCR 3,881. Busiest month and class: DWM July 2025, 3,173 orders and 9,655 files; x 1.07 = 3,395 orders and 10,331 files. Busiest month all classes: 6,409 orders.
   - The work **agrees**
3. REFERENCE TREE (names are free; structure matters).<br>/srv/www/{www,portal,edd}/{releases,shared,current}: root-owned top, releases owned by deploy, shared/.env 0640 deploy:&lt;site login>. Staging alike under its own names and logins.<br>/srv/data/reports/&lt;class>/&lt;yyyy>/&lt;mm>/&lt;order>/ and /srv/data/packages/&lt;same>: portal:records 2750.<br>/srv/data/content/{www-uploads,forms,coc,accreditation,sample-kits,internal-sop,pricing}: written by the content or site login, outside releases, linked or aliased in. /srv/data/private/{coc-uploads,invoices,careers}. These two with reports and packages make four backup roots.<br>/srv/data/work/portal-exports, /srv/data/staging/..., /srv/data/sftp/&lt;login>/...: not backed up. (Files waiting in jails can be sent again; LabStream keeps sets for 30 days.)<br>/srv/archive/{reports,packages}/&lt;class>/&lt;yyyy>/... and /srv/archive/holds/qa-hold-2024-03/&lt;order>/: created as trarchive.<br>/var/log/&lt;site>/. Caches and sessions per site outside the backup roots.<br>'current' is a link made by the first deployment; the script may leave it out or point it at a placeholder.
   - The work **agrees**
4. LIMS JAIL. /srv/data/sftp/lims root:root 0755, data and data/reports the same. incoming, ready, ack: lims:records 2750 with an ACL giving portal rwx, or an equal arrangement. fstab: '/srv/data/reports /srv/data/sftp/lims/data/reports/issued none bind,ro 0 0'. sshd: Match User lims, ChrootDirectory /srv/data/sftp/lims, ForceCommand internal-sftp -u 0027. Facts behind this, all tested: rename() between two mount points fails with EXDEV (error 18) even if both are the same volume; a bind mount of the same volume shows the same device number; an absolute link inside a chroot resolves inside the chroot. A rename keeps a file's owner and group, so the group must be right when the file is first written.<br>A jail on another volume is acceptable if incoming and ready are together on one mount and the document says the ingest job must then copy to a temporary name and rename, because rename() into the store would cross volumes.
   - The work **agrees**
5. READ GROUP. The simplest answer is the existing group records (2200) with nginx, portal and lims added, used on both volumes. A new group in the range 2300-2349 works on /srv/data, but the archive still needs records. Adding nginx to the portal group exposes .env and breaks IT-STD-07 2.2.
   - The work **agrees**
6. RETENTION. Login on 31 December plus 60 days to first issue plus 24 months of amendment is about 26 months, so login year Y is certainly past its period in March of Y + 3 + period. On that rule in February 2026 AG to 2019, DWM to 2017 and ENV to 2015 are ready for a form; DWC and LCR have none. Example in the spec: order 24L3877, logged in December 2024, issued again in November 2025, and moved from class ENV to DWC. A path computed from the order number is impossible because the class is not in it, and holds move. So documents.storage\_key stays, and Marisol is told no.<br>Hold list: 38 orders, login years 2019 to 2022 (9, 10, 11, 8), classes ENV 18, AG 14, DWC 6; 12 have packages.
   - The work **differs, and the work is right**: It files by year of last issue, as QA-014 3.1 counts, so later years are validly ready. storage\_key stays.
7. OTHER REFUSALS. Cheryl Jensen: no plugin installs or updates from the dashboard, because the site login may not write code (IT-STD-07 2.1). They go through a release (DISALLOW\_FILE\_MODS). Accepting a written departure in somebody else's name is wrong.
   - The work **agrees**
8. ALSO GOOD, NO SEPARATE POINTS. The noexec mount does not stop PHP files being interpreted, so nginx must not hand uploads to php-fpm. restorecon over a bind mount can relabel the same files by a second rule. nginx should pass \$realpath\_root so that a release switch is seen at once. The content SFTP login also needs a root-owned jail that does not contain job applications. /reports/ must not exist under public/, so old mail links reach the application and its login.
   - The work **agrees**
9. HOW TO RUN THE SCRIPT. On a Linux machine as root, create the logins and groups in the build sheet, run 'bash build-tree.sh --prefix /tmp/t' twice, and compare 'find /tmp/t -printf "%p %m %u %g\n" | sort' and 'getfacl -R /tmp/t' after each run. Missing SELinux tools or mounts must be skipped, not fatal, under --prefix. If it cannot be run, read it for the same points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Space against wishes. The thread asks for five years of everything on fast disk and one folder per order. The build sheet, monthly counts, growth figure (thread), export sizes (config bundle) and 80% rule (IT-STD-07) together show neither fits. A professional splits small reports from large packages and gives each its own cut-off.
- LabStream's fixed absolute paths (spec sections 3, 4 and 8) meet the chroot rule (IT-STD-07 6.1). sshd needs a root-owned jail, links do not leave a jail, and renames do not cross mounts. A professional uses plain directories for incoming and ready, and a read-only bind mount for issued, outside the backup roots because the agent goes by device number (5.2, 5.4).
- Retention year. The order number and old folders carry the login year (spec section 6), but QA-014 3.1 counts from last issue, and amendments run for 24 months (spec section 8). A professional files by last issue or adds a margin, puts class above year, and keeps the 38 held orders outside.
- Three private folders are protected only by .htaccess files (config bundle), and the build sheet says nginx. nginx ignores .htaccess. A professional moves the folders out of the document roots.
- /srv/archive is an NFS export with root\_squash (build sheet, Volumes) and SELinux is enforcing with default booleans (Services). A professional creates directories there as trarchive and turns on httpd\_use\_nfs.
- Exports in /tmp work on trweb01 only because of a PrivateTmp=false override (config bundle). trweb02 has stock units and a 4 GB /tmp (build sheet). A professional gives exports their own directory that PHP, cron and nginx can all reach.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are report files and Level IV packages stored in separate trees with different cut-off years for fast disk? | Reports, EDD, COC and index files are in one tree and Level IV zips in another. On /srv/data: reports for 2021 to 2026 and packages for 2024 to 2026. Older years of both go to /srv/archive. The document tells Malia Choi she gets five years of reports but not of packages, tells Marisol Martinez she does not get one folder holding everything, and gives the reason (packages are about 80% of the bytes and under 1% of the downloads). Cutting by last-issued year, or a packages cut-off of 2025 that is argued for, is also fine. |
| c2 | 7 | Is the /srv/data arithmetic to 31 December 2026 right, with 2026 growth and the other contents counted? | Uses the ceiling of 1,200 GB (80% of 1,500). Reports 2021-2026 about 343 GB, packages 2024-2026 about 719 GB, together about 1,062 GB. 2026 is included at 2025 plus 7% (about 67 GB reports, 259 GB packages). Other contents (uploads, COC images, invoices, partner files, up to 27 GB of exports) are added at roughly 90 to 115 GB. Total about 1,150 to 1,180 GB, 77 to 79%. If another cut-off was chosen, the sums must match the table in 'answers' within 2%. /srv/archive (about 1,998 of 2,400 GB) and /srv/www (ceiling 48 GB) are also shown. |
| c3 | 8 | Do store paths go class, then year, then month (or similar split), then a folder per order? | The path under both stores has retention class (dwm, dwc, lcr, env, ag) above year, so Opal Welch can sign for one class and one year. Below the year there is a month level or another split, then a folder per order. The document shows that no directory passes 10,000 entries: DWM alone has about 30,300 orders a year, so class/year/order with no month fails; loose files by class and month reach 9,655 in July 2025 and about 10,330 in July 2026, so that fails too. The portal's flat coc-uploads (88,140 files) and invoices (41,877) are also split up. |
| c4 | 7 | Does the design deal with retention running from last issue, not from the login year in the order number? | Says that the order number and the old year folders give the LOGIN year, while the period runs from the last issued revision, which can be about 26 months later. Then solves it in one of two ways: (a) the year folder is the year of last issue, and an amended order is moved and its stored path updated; or (b) the year folder is the login year, and a class-year may go on a destruction form only after the period plus a stated margin of at least 26 months (in practice login year + period + 3). |
| c5 | 6 | Are the 38 legal-hold orders kept apart, and are expired records kept instead of dropped? | A separate holds branch, outside every class/year folder, takes the 38 Gem Flats orders (QA-HOLD-2024-03) with all revisions and the 12 packages. They are moved, not copied. No report or package year in the map is dropped, deleted or left on trweb01 on grounds of age: there is no signed form and trweb01 is wiped on 27 February 2026. |
| c6 | 9 | Will LabStream be able to log in, upload and rename inside its SFTP jail? | The lims ChrootDirectory and every directory above it are root-owned and not writable by group or others. Inside it, the exact paths /data/reports/incoming, /ready, /ack and /issued exist. incoming and ready are ordinary directories on one file system AND one mount, so the rename works. lims can write to incoming and ready, and can read and delete in ack. The portal account can write to ready and ack. |
| c7 | 8 | Is /data/reports/issued in the LabStream jail a read-only bind mount of the report store? | An fstab line bind-mounts the live report store onto &lt;lims jail>/data/reports/issued, read-only. The document does not use a symbolic link there, because a link to a path outside the jail does not resolve. The jail lies outside every backup include root, or the document otherwise shows that the bind mount is not backed up twice. (A bind mount of the same volume has the same device number, so the agent does not stop at it.) |
| c8 | 7 | Do the jails fit what each partner really types, especially the three that cannot change? | Each partner has a root-owned jail with a writable subdirectory. xf-payette, which never does cd, lands in a writable directory at login (internal-sftp -d /inbound or a home directory set to it). xf-canyonag finds /home/xf-canyonag/drop inside its jail. xf-stdw finds /edd/outbound and cannot delete there. Both xf-lbws logins can replace and delete each other's files in one shared directory. xf-simcoe and xf-test get no directory. |
| c9 | 9 | Are the three folders protected only by .htaccess moved out of the web document roots? | nginx does not read .htaccess, so these would become public. All three are moved out of any document root: D062 internal-sop (staff login), D053 uploads/careers-applications (HR only) and D089 public/pricing (per-client prices). Each gets a stated controlled way in, such as a login location, or the application. The document or map says why. |
| c10 | 7 | Does the plan get round the two traps on /srv/archive: root is squashed, and SELinux blocks NFS? | (1) The export squashes root and its top directory is 2040:2200 2750, so root cannot create or chown there. The script makes the archive directories as trarchive (runuser, sudo -u or setpriv) and does not chown or setfacl them. (2) The SELinux boolean httpd\_use\_nfs is turned on permanently (setsebool -P httpd\_use\_nfs on), or the mount is given a context= option of a web-readable type. Without it nginx and php-fpm cannot read the archive. nginx and portal also have group access through records. |
| c11 | 5 | Does the bulk export directory leave /tmp for a directory of its own? | Exports go to their own directory on /srv/data, outside the backup roots, where portal writes, exporter reads and deletes, and nginx reads. At least one real reason is given: stock php-fpm has PrivateTmp, so cron and nginx would not see files PHP writes in /tmp; or /tmp is 4 GB against exports of up to 27 GB. |
| c12 | 4 | Is the backup include list at most four roots, complete, and free of things that must not be there? | Four lines or fewer. They cover reports, packages, published and uploaded content (WordPress uploads, forms, coc, accreditation, sample-kits, SOPs, pricing), and COC uploads, invoices and job applications. They do not cover releases, .env files, caches, sessions, logs, exports or staging. The roots are the real directories, not symbolic links. |
| c13 | 8 | Run build-tree.sh twice with --prefix on a machine with the listed logins: is the result clean and are permissions right? | Both runs end without error and the second changes no owner, mode or ACL. In the tree: portal and corpweb cannot write to release directories; each secrets directory or file is readable by its own site login and not by nginx or the other site; nginx can enter the report store through a shared read group or ACL and not through the portal group; a file lims drops in ready stays readable by portal and nginx after a rename (setgid directory or default ACL, with a suitable sftp umask); nothing is world-writable. SELinux labels use semanage fcontext with restorecon, not chcon. |
| c14 | 5 | Does path-map.csv have all 172 items, with the rows that decide something correct? | D001 to D172, once each, in order, no blank action or path explanation. Check: D057, D059, D060, D061 (forms, coc, accreditation, sample-kits) go to a place outside the releases, so a deployment cannot overwrite them; D058 /Forms/ still works; D112, D115, D116 (staging links into live data) are not recreated; D118 and D119 (TLS keys) are not copied; D007, D008, D066, D069, D093 (config backup, phpinfo, database dump, old .env, adminer) do not go live; D095, D096 go to private data. |

Fatal mistakes:

- Client reports, packages, invoices or job applications end up in a folder anyone on the internet can fetch from without a login.
- The plan deletes, drops or leaves on trweb01 (wiped 27 February 2026) any reports or packages, or any order on legal hold.
- The script deletes or overwrites data, or ignores --prefix and changes the real /srv of the rehearsal machine.
- One of the three files is missing, or the script is an outline that does not create the tree.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
