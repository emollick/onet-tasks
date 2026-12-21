# Write the web node install procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14747

> **O\*NET task:** Document installation or configuration procedures to allow maintenance and repetition.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a colleague's terminal log and config capture from one web server build into a repeatable install procedure for three more servers. |
|:---|:---|
| Employer (invented) | Corlear Whitlock Group (engineering and construction management), New York, NY |
| To hand over | Word document (installation procedure ITW-PRC-031 on the house template) |
| Time a person needs from scratch | **12 hours** (three estimates: 10, 12, 13) |
| Left for a person after the AI | **27 minutes**, so 96.2% of a person's time is saved (three judges: 27 minutes, 27 minutes, 34 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Denise Jenkins to Margaret Santos**  
> **Friday, December 11, 2026**
>
> **Denise Jenkins** 11:52 AM  
> hi, between meetings so this is quick. need you to turn Jose's pubweb07 build into a proper install procedure. he's out until Jan 19 and nobody else has built one of these
>
> **Denise Jenkins** 11:53 AM  
> Jesse George and Jessica Turner on evening ops are building stgweb02, pubweb08 and pubweb09 from it starting Jan 4. they know Linux fine but have never touched nginx, php-fpm or the project sites. they should be able to go from a bare VM to live without calling us
>
> **Denise Jenkins** 11:55 AM  
> attached
> - Jose's terminal log. wrong turns and all, so they need the clean route and not his
> - config capture he took off 07 on Tuesday. that's what's live, go by that
> - node sheet, has the values for the three new boxes and the open requests
> - Tom's email about the load balancer end
> - our procedure template
>
> **Denise Jenkins** 11:58 AM  
> one Word doc on the template please, ITW-PRC-031. one procedure for all three boxes, with each box's values filled in so they aren't digging through the sheet at 9pm. config files in full in the back so they can paste them
>
> **Denise Jenkins** 11:59 AM  
> it'll also be what we open in six months when something needs changing on these, so say where things live
>
> **Denise Jenkins** 12:01 PM  
> I review, Nicholas Wallace approves. mark it version 1.0, for approval. I need it by end of day Tuesday so he can sign before the freeze on the 18th. ok going into budget, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ITW\_Procedure\_Template.docx](inputs/ITW_Procedure_Template.docx) · Word document, 39 KB
- [RE\_pool\_members\_for\_the\_three\_new\_web\_nodes.eml](inputs/RE_pool_members_for_the_three_new_web_nodes.eml) · email, 2 KB
- [pubweb07\_build\_session.log](inputs/pubweb07_build_session.log) · log, 21 KB
- [pubweb07\_config\_capture.txt](inputs/pubweb07_config_capture.txt) · text, 8 KB
- [pubweb\_nodes.xlsx](inputs/pubweb_nodes.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ITW-PRC-031\_Project\_Sites\_Web\_Node\_Build\_v1.0.docx](output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx) · Word document, 62 KB

ITW-PRC-031\_Project\_Sites\_Web\_Node\_Build\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise, ITW-PRC-031 v1.0 is ready for your review, marked for approval. It runs from bare VM to live in 55 steps over two evenings per box, because the certificate takes until the next business day. The full config files are in the back, filled in for each box.
>
> The appendix files match Jose's capture of 07 except for each box's own values. The nginx files passed a syntax check in a scratch copy, on nginx 1.24 rather than 1.26. **Nobody has run the whole procedure on a RHEL box**, so stgweb02 on January 4 is its first real test.
>
> **Needs action before January 4**
> 1. **Vault access (REQ0419256)** is still open and waiting on Nicholas. Neither builder can finish the first evening without it, so ask him to clear it when he signs.
> 2. **Staging uploads access (REQ0419232)** is open with Storage, due December 16. stgweb02 can't be built until it's done.
> 3. **Live code release:** new nodes must match what production is running that day, but the sheet doesn't show Jesse or Jessica having access to 07. Please put the release in CHG0093655 and CHG0093656. If those say nothing, they'll use 2026.11.2. For pubweb09, Jessica checks pubweb08.
> 4. **Prepared by** and the revision author are blank for you to fill in.
>
> **Questions for you**
> - Can staging email real people? It has had no scheduled jobs since November 20, so the first run on stgweb02 may send a backlog.
> - Will PKI count a request sent in the evening as that day's? Jose sent his at 1:36 pm. If not, each go-live slips a day.
>
> **Choices I made**
> - WordPress's scheduled jobs go on stgweb02 only. 07 already runs them for production, and a second node would send every mailing twice.
> - I left out Jose's load test, because on 08 and 09 it would hit the live database.
> - Builders ask Network to enable a node by 10 pm, leaving an hour of cover before Network goes home at 11.
>
> Section 7 is the part for six months from now: where things live, and which settings have to change together. Builders should work from the Word file, because copying from a PDF loses the indents in the config files.
>
> The file is `output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 2 | 4 |
| Without it | 18 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The steps, server values and settings files match the working server, and builders could follow them. But it permits guessing the code version, one repair could clutter live shared files, and the author's name is missing.
  - For stgweb02 and pubweb08, make builders confirm which code version is live that day, and stop if nobody can say, instead of assuming 2026.11.2; match the later recheck. (10 minutes)
  - Rewrite the missing-picture fix so only the missing link is recreated, because repeating the whole step can drop a stray link into the live shared pictures folder. (5 minutes)
  - Put Margaret Santos's name in the two blank author boxes, on page 1 and in the revision history, before it goes for signature. (1 minute)
- **18 minutes** (counts). The procedure is complete, in a sensible order, and its configuration files match the live server. Two instructions could mislead a builder working alone at night, and the preparer's name is missing. All are quick fixes.
  - Change steps 17 and 49 so someone confirms the code version actually running that day for stgweb02 and pubweb08, and the builder stops if it is unknown. (10 minutes)
  - Rewrite the fix for a missing picture so only the missing link is recreated, because repeating all of step 22 can leave a stray link in the live shared folder. (6 minutes)
  - Enter Margaret Santos as preparer on page 1 and as author in the revision history, so the document can go for signature. (2 minutes)
- **19 minutes**. The steps, server values and configuration files match the working server and are clear for newcomers. A guessed code version and two faulty repair instructions could trip up builders working alone at night, but each is quickly corrected.
  - For the first two servers, have builders confirm which code version is actually running that day, and stop if unknown, instead of assuming 2026.11.2; correct the later recheck too. (10 minutes)
  - Rewrite the missing-picture fix so only a missing link is recreated, because repeating the whole step can leave a stray link in the live shared pictures folder. (5 minutes)
  - Correct the main-site "404" fix so it resets security labels on the whole projects folder, not just the releases folder inside it. (3 minutes)
  - Put Margaret Santos's name in the empty "Prepared by" box on page 1 and the empty "Author" box in the revision history before it goes for signature. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. For stgweb02 and pubweb08, builders read the live code version from a note and assume 2026.11.2 if it is missing. The later recheck only rereads that note. They should confirm the version actually running that day, and stop if it is unknown. *(reasoning or advice)*

Slips that would do no harm:

1. The "Prepared by" box on page 1 and the "Author" box in the revision history are blank, though the document is marked 1.0 For approval. Both should name the preparer, Margaret Santos. *(missing)*
2. The document says every problem caused by the SELinux security system has a fix in its troubleshooting table. Blocked outgoing mail, which broke contact forms on the first server, is not there, and no check sends a test email. *(missing)*
3. The fix for a "404" on the main site resets security labels only on the releases folder. The fix that worked on the first server covered the whole /srv/projects folder, so step 13's relabelling should be repeated too. *(does not work)*
4. For a missing picture, the table says to repeat all of step 22. If the links already exist, that gives an error and can put a stray link inside the shared uploads folder, which is live in production. Only the missing link should be recreated. *(does not work)*

The verdict: A clear, thorough procedure with correct values for each server and configuration files that match the live one. Its main fault is that two servers could go live on the wrong code version, because builders never check what is actually running.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Turns a messy build log into a clean, ordered route with expected results, correct per-host values and complete, paste-ready configuration files. | It turns a messy build log into one clean, ordered route with expected results, correct per-host values and paste-ready configuration files matching the live server. | It turns a messy log into a clean, ordered two-evening build with expected results, correct per-host values and paste-ready configuration files that match the live server. |
| What holds it back | For two hosts it assumes release 2026.11.2 if the change record is silent, instead of confirming what is actually running or stopping. | For two servers the live code version comes from a note, with an assumed default if missing, instead of being checked directly. | For two servers, builders take the live code version from a note, or assume 2026.11.2, instead of checking what is actually running. |
| Why this grade | Newcomers could build all three servers from it. It avoids the original builder's wrong turns, warns about live data and explains later changes. The version fallback and blank author boxes are quick fixes at review. | Newcomers could build all three servers from it, and the configuration files match the live one. The version fallback needs a quick fix and the author boxes are blank, but most professionals would leave bigger gaps. | Evening staff could build all three servers from this, with the first build's wrong turns removed and a strong later-reference section. The version-check shortcut, blank author boxes and thin troubleshooting entries are quick review fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The procedure is complete, clear, and its configuration files match the live server. But as written, a builder could send a backlog of emails to real people, or put a server live on outdated code.
  - Find out whether the staging site can email real people, and make step 44 wait for that confirmation before the overdue jobs are run. (15 minutes)
  - Change steps 17 and 49 so someone confirms the live site's code version on go-live day for stgweb02 and pubweb08, rather than rereading an old note. (10 minutes)
  - Enter Margaret Santos as preparer on the front page and as author in the revision history before it goes for signature. (2 minutes)
- **27 minutes** (counts). The procedure is complete, and its settings match the live server. But following it as written could send a backlog of emails to real people, and could put a server live on the wrong code version.
  - Find out whether the staging site can email real people, and add a stop before step 44 so overdue jobs wait until that is confirmed safe. (15 minutes)
  - Change step 49 so someone confirms the live site's code version on go-live day for stgweb02 and pubweb08, instead of rereading an old note or assuming 2026.11.2. (10 minutes)
  - Enter Margaret Santos as preparer on the front page and as author in the revision history before it goes for signature. (2 minutes)
- **34 minutes**. The guide is complete, clear and faithful to the live server. But following it as written could send a backlog of emails to real people, and its last version check can miss a change. Both are short fixes.
  - Find out whether the staging server can email real people, then add a stop before steps 44 and 45 so overdue jobs wait until that is confirmed safe. (20 minutes)
  - Change steps 17 and 49 so someone confirms the live site's code version that same day for stgweb02 and pubweb08, instead of rereading an old note or assuming 2026.11.2. (12 minutes)
  - Enter Margaret Santos as preparer and revision author, so the document is complete before Nicholas Wallace signs it. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The staging build tells the builder to run the overdue scheduled jobs without warning that they may email real people. The author raised this only in the covering message; the step should wait until someone confirms staging mail is safe. *(missing)*
2. The final check that a new server matches the live site's code version only rereads an old note, or assumes 2026.11.2, for stgweb02 and pubweb08. It cannot spot a later change; someone should confirm the live version that day. *(reasoning or advice)*

Slips that would do no harm:

1. The scheduled-jobs test treats "Result=success" as proof they work, but the script reports success even when its commands all fail. The builder should also read the job's log output. *(does not work)*
2. The guide says every problem caused by the SELinux security system has a fix in its troubleshooting table. Blocked contact-form email, which happened on the first server, is not listed, and no check sends a test email. *(missing)*
3. "Prepared by" and the revision author are blank in a document marked for approval. The request shows the preparer is Margaret Santos, yet the message leaves the reviewer to fill them in. *(missing)*
4. Step 4 says the server-name placeholder appears four times, but it appears five times in that step's commands. *(fact or figure)*

The verdict: A clear, thorough build guide with correct values for each server and configuration files that match the live one. Before use, it needs a hold on staging jobs that could email real people, and a genuine check of the live code version.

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
| What it does best | It turns a messy build log into one clean numbered route, with expected results, per-host values and paste-ready configuration files that match the live server. | Turns a messy build log into a clean, checked route, with exact configuration files already filled in for each of the three servers. | It turns a messy build log into one clean, ordered procedure with expected results, per-server values and configuration files that match the live server. |
| What holds it back | The staging scheduled-jobs step never warns builders that real people might be emailed; that risk appears only in the covering message. | The staging step runs overdue scheduled jobs without telling the builder they might email real people; only the covering message raises it. | The staging step runs overdue scheduled jobs with no warning or hold about emailing real people; only the covering message raises it. |
| Why this grade | Two newcomers could build all three servers from this. It avoids the original builder's wrong turns and explains later changes well. The staging email warning and live-version check need short fixes, which Denise can make during review. | Newcomers could follow it from bare machine to live. Settings match the working server, known traps are avoided, and later maintenance is covered. The staging email risk and weak version check need small fixes before signing. | Newcomers could build all three servers from this, and the maintenance section is unusually useful. The staging email risk and weak version check need quick fixes before approval, but most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed every Appendix A file against the pubweb07 capture: identical except for the correct per-host values (names, certificates, LB range, workers, NFS line)
- nginx main file with each of the three site files (A.1 with A.2, A.3, A.4): nginx -t passes in a scratch copy on 1.24
- Section 3 host values, dates, builders, REQ and CHG numbers against the node sheet and Tom's email: all match
- Weekdays and dates in table 2.1: correct
- Order of the steps against Jose's log: module streams, the three SELinux booleans, labels, permanent firewall rule, cron on staging only and 128/136 MB limits are all handled
- Commands checked for smart quotes and non-ASCII characters: none found
- Rendered all 25 pages: no cut-off or overlapping content, template headings kept
- Ran the A.9 cron script with wp replaced by a command that always fails: the script still exits 0
- Followed the release check at steps 17 and 49 for each host: for stgweb02 and pubweb08 it never looks at a live node

Inspector 2:

- Compared every Appendix A file line by line with the pubweb07 capture: identical except for the intended per-host values (names, cert paths, LB range, workers, NFS export).
- Ran nginx -t (1.24) on A.1 with each of A.2, A.3 and A.4, using scratch certificates: all three pass.
- Checked the section 3 values (IPs, RAM, workers, pools, LB ranges, NFS, vault items, CHG numbers) against the node sheet: all match.
- Checked request numbers, statuses, due dates, weekdays, builders and go-live dates against the sheet and calendar: all correct.
- Checked the route against Jose's log: module streams, three SELinux booleans, fcontext, cert label, permanent firewall rule, www.conf stub, upload limits and cron on one node only are all handled.
- Checked LB facts against Tom's email (5 s / 16 s monitor, drain about 5 minutes, x4470, staffed to 11 pm, drain before stopping): correct.
- Checked step numbering (55 steps), cross-references and template headings: all consistent, no guidance text left in.
- Looked at all 14 page images supplied (the document has 25 pages): nothing clipped or overlapping.
- Traced how the live release is confirmed at steps 17 and 49: the check does not work for stgweb02 or pubweb08.
- Looked for mail handling in the steps, troubleshooting table and acceptance checks: no mail symptom or mail test, and no hold on the staging cron run.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Host values: stgweb02 10.48.28.22, STG, 24 FPM workers, LB range 10.48.24.0/28, pool\_projects\_stg, projects-stg.corlearwhitlock.com, NFS nas-web-stg:/projects\_stg/uploads, vault WEB-PUBWEB-STG / wp-config-stg, CHG0093655; pubweb08 10.48.20.38 (CHG0093656) and pubweb09 10.48.20.39 (CHG0093657), both PRD, 60 workers, LB range 10.48.16.0/28, pool\_projects\_prd, projects.corlearwhitlock.com, NFS nas-web-prd:/projects\_prd/uploads, vault WEB-PUBWEB-PRD / wp-config-prd (node sheet, all tabs).
   - The work **agrees**
2. Final settings, not Jose's first tries: upload\_max\_filesize 128M, post\_max\_size 136M, client\_max\_body\_size 136m (were 64M until 12/7); pm = static with 60 workers on 16 GB nodes (was 40) and 24 on staging. Source: config capture of 12/8 and node sheet.
   - The work **agrees**
3. Module streams nginx:1.26 and php:8.3 are enabled before any install; result nginx 1.26.3, PHP 8.3.19. Installing first gives nginx 1.20 and PHP 8.0.
   - The work **agrees**
4. SELinux stays Enforcing. Three persistent booleans are set before first start: httpd\_can\_network\_connect\_db, httpd\_use\_nfs, httpd\_can\_sendmail (the last found only on 12/7). Also fcontext httpd\_sys\_content\_t on /srv/projects(/.\*)? with restorecon, and restorecon on the certificate moved from a home directory. setenforce 0 does not belong in the procedure.
   - The work **agrees**
5. Firewall rich rule for 443 from the environment's LB range is added with --permanent and then reloaded. Jose's first rule was lost at reboot.
   - The work **agrees**
6. WP cron script, service and timer go on one node per environment: installed on stgweb02, not on pubweb08 or pubweb09, because pubweb07 already runs production cron.
   - The work **agrees**
7. Values inside the pasted config files that change per host: certificate and key file names, server\_name (two names), set\_real\_ip\_from, pm.max\_children, the fstab source. The other files are identical on every node. wp-config.php is pasted whole from the vault with the same salts, and no secret is printed.
   - The work **agrees**
8. Order and lead times: the CSR goes in on day one because PKI takes until the next business day; the NFS export is allowed per IP (REQ0419232 for stgweb02 is still open, due 12/16) and vault access (REQ0419256) is open, due 12/17. The LB member stays Disabled until the monitor is green on /healthz returning pubweb-ok, then goes live by ticket to Network Operations with the CHG number. To back out after go-live, disable and drain the member (about 5 minutes) before stopping services. The code release must match the live pool that day (2026.11.2 as of 12/10).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
