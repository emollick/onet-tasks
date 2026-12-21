# Write a build and upkeep guide for web servers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14747

> **O\*NET task:** Document installation or configuration procedures to allow maintenance and repetition.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn one undocumented server into a step-by-step build and upkeep runbook for three more, with a one-page note on what must be settled first. |
|:---|:---|
| Employer (invented) | Palo Brea Supply Company (heating, cooling and plumbing wholesaler), Phoenix, AZ |
| To hand over | Word runbook with full configuration files, and one-page Word note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **40 minutes**, so 97.8% of a person's time is saved (three judges: 35 minutes, 40 minutes, 41 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Garcia, Manager, Web Platform  
> **To:** Web Platform administrator  
> **Date:** Thursday, July 9, 2026, 11:52 AM  
> **Subject:** TradeCounter node runbook (RB-WEB-031), need it by noon Thursday the 16th
>
> Between meetings, so this is quick. Sorry.
>
> Arjun's last day was the 26th and he left web13 running with nothing written down. I need the runbook for building a TradeCounter web node. Layla Stevens on the Operations night shift is going to build the next three from it: web14 starting Monday the 20th, then web21 and web22 in Henderson once the VMs show up. She's good on Linux but she has never touched nginx or BranchLink, and at 2 a.m. there is nobody for her to ask. After that it's the book we use any time we have to rebuild one of these or look after it.
>
> All three new nodes need to be taking customer traffic by August 14. web11 and web12 stay in until September 30. The change records for the pool dates are already in the calendar.
>
> What I need from you, both Word files:
>
> 1. **The runbook.** Delivered base image to live in the pool, in the order she should do it, good for any of the three nodes. Put the config files in the back, complete, so she can work from them. Include the routine upkeep too: patching, certificate, hotfixes, taking a node out, adding one later.
>
> 2. **A note to me, one page max.** What I, or Samir, Luis, Susan or Ann, have to decide or get done for this to go to plan, and by when. I'll be reading it on my phone walking into Ann's change meeting Thursday afternoon, so put the big things first.
>
> Everything I could get is in the folder: a state capture and the shell history off web13, the config from 11 and 12, the ticket, Samir's node plan, the Merrow install guide, our node standard and the change calendar. I also threw in an email from Juan Thomas about late orders. It may be nothing to do with this, but have a look.
>
> I'm in budget reviews through Wednesday and won't be answering much. If you have to assume something, write it down and keep going.
>
> Thanks,  
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BranchLink\_8.4\_Install\_Guide\_BL-IG-84C.pdf](inputs/BranchLink_8.4_Install_Guide_BL-IG-84C.pdf) · PDF, 27 KB
- [TradeCounter\_node\_plan\_rev9.xlsx](inputs/TradeCounter_node_plan_rev9.xlsx) · Excel workbook, 9 KB
- [WEB-2291\_ticket\_export.pdf](inputs/WEB-2291_ticket_export.pdf) · PDF, 6 KB
- [WEB-STD-014\_Linux\_Web\_Node\_Standard\_rev6.docx](inputs/WEB-STD-014_Linux_Web_Node_Standard_rev6.docx) · Word document, 39 KB
- [change\_calendar\_Q3\_2026.csv](inputs/change_calendar_Q3_2026.csv) · CSV table, 2 KB
- [late\_afternoon\_orders.eml](inputs/late_afternoon_orders.eml) · email, 2 KB
- [web11\_web12\_branchlink\_config.txt](inputs/web11_web12_branchlink_config.txt) · text, 5 KB
- [web13\_shell\_history.txt](inputs/web13_shell_history.txt) · text, 18 KB
- [web13\_state\_capture\_2026-07-08.txt](inputs/web13_state_capture_2026-07-08.txt) · text, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Mary\_TradeCounter\_decisions.docx](output/Note_to_Mary_TradeCounter_decisions.docx) · Word document, 39 KB
- [RB-WEB-031\_TradeCounter\_Web\_Node\_Runbook.docx](output/RB-WEB-031_TradeCounter_Web_Node_Runbook.docx) · Word document, 210 KB

Note\_to\_Mary\_TradeCounter\_decisions.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Mary_TradeCounter_decisions.docx, page 1" width="300"></a>

RB-WEB-031\_TradeCounter\_Web\_Node\_Runbook.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RB-WEB-031_TradeCounter_Web_Node_Runbook.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Mary,
>
> The runbook (33 pages) and your one-page note are done. August 14 is reachable, but not with all six nodes running, so two things need agreement in Ann's meeting today:
>
> - **web12 has to leave July 30, not September 30.** All the nodes share 240 database connections. Six nodes need 270 even at Merrow's minimum settings, and five need 228. Luis won't raise the limit before October 17. I kept web11 in because it runs the scheduled jobs.
> - **web11, web12 and web13 need a change on Thursday, July 23, and today is the last day to file it.** Layla can start web14 on Monday, but she can't switch it on until that change is done. I assumed I do this work.
>
> **web13 is not a safe pattern to copy.**
> - **Late orders:** Juan's problem is ours. web13's clock setting runs an hour ahead, so orders after 4 pm get the next day's ship date.
> - **Reboots:** web13 would not come back from its July 26 patch reboot. The July 23 change fixes both faults.
>
> **There is a password in your folder.** The web13 shell history shows a TradeCounter database password in plain text, probably the live one. I left it out of both files. Please delete or lock down that file; Luis and Susan need to change the password.
>
> **What I assumed:**
> - Node numbers 5, 6 and 7 have never been used.
> - The file share and the database will accept the new servers.
> - Public certificates are now limited to 200 days. That comes from the public industry rule, not your folder, so Susan should confirm it with Kestrel.
>
> The full list is in Appendix K of the runbook.
>
> **What I could not test:** I tried the nginx files and the node check script on a test machine, with a stand-in for BranchLink. The whole procedure has never run on one of your servers, so web14 will be its first real run. Layla should note anything that doesn't match, so we can correct the book before web21.
>
> "Approved by" on the runbook is blank for you.
>
> Files are in output/:
> - RB-WEB-031_TradeCounter_Web_Node_Runbook.docx
> - Note_to_Mary_TradeCounter_decisions.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The plan, build steps and settings files are sound and catch serious hidden problems. A few instructions would still mislead someone working alone at night, and the note's change request conflicts with the change manager's rule.
  - Change the note to ask for a separate change record for each of web11, web12 and web13, or an agreed exception, because today is the filing deadline. (5 minutes)
  - Correct the go-live step: a healthy server still switched off shows a black circle on the load balancer, and turns green only after it is enabled. (5 minutes)
  - Lower the health check's 30-day certificate limit to fit the renewal timetable, retest the script, and update its printed checksum, so healthy servers are not pulled from service. (15 minutes)
  - Add web13's address, network and sizing values to the table of server values, with a reminder that a rebuild needs a new node number. (10 minutes)
- **40 minutes** (counts). The runbook is thorough and catches the serious traps, such as the database limit and web13's faults. A few short corrections are needed first, because some instructions would stall go-live, flag healthy servers or miss the change manager's rule.
  - Change the note and Appendix J to ask for separate July 23 change records for web11, web12 and web13, or an agreed exception, before today's filing deadline. (10 minutes)
  - Correct the go-live step so the technician expects a black circle on the disabled server entry, enables it, and then checks that it turns green. (5 minutes)
  - Lower the health check's 30-day certificate limit to fit the 14-day installation plan, then update the script's printed checksum wherever it appears. (15 minutes)
  - Add a web13 column to the table of server values, including a fresh server number for a rebuild, so that server can be rebuilt from the book. (10 minutes)
- **41 minutes**. The plan, build order and configuration files are sound and catch the serious risks. A few short corrections are needed first, because the change request breaks a written rule and some instructions would mislead a technician working alone.
  - Change the note, and the runbook's matching section, to ask for three separate July 23 change records, one per server, because the change manager forbids bundling and filing closes today. (12 minutes)
  - Correct the go-live step: a healthy server shows a black circle until it is switched on, so the technician should not wait for green first. (6 minutes)
  - Lower the health check's 30-day certificate limit below the 14-day renewal point, then update the script's printed checksum, so healthy servers are not pulled from service each renewal. (15 minutes)
  - Add web13's address, network, time and size values to the server table, since the runbook says it covers rebuilding that server. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The health check fails any server whose certificate has under 30 days left, but the runbook installs the new one only about 14 days before expiry. For two weeks each renewal, healthy servers fail and staff are told to pull them from service. *(reasoning or advice)*
2. The note asks for one change covering web11, web12 and web13 on July 23. The change manager's written rule is one change per server, never bundled. The note should request separate records or flag an exception, since today is the filing deadline. *(reasoning or advice)*
3. The runbook says it covers rebuilding web13, but its table of server-specific values has no web13 column. Someone rebuilding that server is told to use 'your column' and finds no address, network or sizing values. *(missing)*
4. On go-live night the technician is told the server's load balancer entry 'must be green' before enabling it. A healthy but disabled entry shows as a black circle and turns green only after enabling, so following the step literally stalls the go-live. *(fact or figure)*

Slips that would do no harm:

1. Steps 6.2, 6.3 and 6.8 only work from the /opt/branchlink folder but do not say to go there. After a shift handover or new login, which the book allows at any step, the commands fail with 'not found' errors. *(does not work)*
2. The overnight check counts errors only in the current log file, which is emptied every night. Errors from the evening's first start can be missed, so the previous day's file should be searched too. *(does not work)*
3. The runbook says an 8 GB server can go up to a database pool of 51. At that size its own health check would always fail, because it compares against the slightly smaller memory figure Linux reports. *(fact or figure)*

The verdict: A thorough, well-ordered runbook and a clear one-page note that catch the connection limit, web13's hidden faults and the late-order cause. Fix the certificate check, the bundled change request, the missing web13 values and the 'must be green' step before use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden traps, such as the database connection limit, web13's clock and reboot faults and the missing firewall rule, and builds safe, checkable steps around them. | It finds the faults hidden in web13 and the database connection limit, then turns them into safe, checkable steps and dated decisions. | It finds that six servers cannot share the database limit, offers a workable plan, and stops the new technician from causing an outage. |
| What holds it back | The health check will fail healthy servers for about two weeks each certificate renewal, and the note bundles three servers into one change against Ann's rule. | Its health check will fail healthy servers for about two weeks at each certificate renewal, and it bundles three servers into one change request. | Its health check fails healthy servers for about two weeks before each certificate renewal, and the July 23 change bundles three servers against the change manager's rule. |
| Why this grade | Most professionals would miss several of the buried problems this catches. A night technician could build from it, and the manager gets clear decisions with dates. The confirmed mistakes are real but quickly corrected. | Most professionals would miss several of the traps it catches, such as the connection limit, clock error, reboot failure and blocked port. Its mistakes are real, but each is quickly corrected and none endangers customers. | It catches the hidden faults in the model server, explains the late orders, and gives safe, checkable steps with complete files. The confirmed mistakes are real but easily corrected, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Connection arithmetic: 224 today, 144 after July 23, 186 with web14, 228 for five nodes, 270 for six. All correct against the 240 limit.
- Sizing: pool 40, 160 threads, 3648 MB heap follow the vendor formulas and fit half of 8 GB. Correct.
- Extracted Appendices A to I from the Word file and ran the runbook's cfgsum on each: all nine printed checksums match.
- bash -n on tc-nodecheck: clean. Read its logic against the web13 capture and install guide: sound, except for the 30-day certificate check.
- Five-business-day filing dates (July 16, 21 and 23) and weekdays: correct.
- Compared the config appendices with the web13 capture. Time zone, peers, keepalive, permanent firewall rule, SELinux label, fstab mount and service enable are all corrected.
- Juan's order list: the four wrong ship dates are all TC03 orders, as the note says.
- Searched both Word files for the leaked database password: not present.
- Rendered both files: runbook 33 pages, note one page, contents page numbers correct, nothing clipped.
- Compared the proposed changes with the ticket's change rules: a conflict found for July 23.
- Walked the certificate, patching and rebuild procedures through their dates and nodes: two faults found.

Inspector 2:

- Connection arithmetic (224 now, 144 after July 23, 186, 228, 270 for six nodes, and the 198 start gate): correct against the guide and ticket
- Sizing 40/160/3648 MB: matches guide sections 4.1 to 4.3 and fits 8 GB servers
- Extracted Appendices A to I from the Word file and ran cfgsum: all nine checksums match the printed values
- Compared nginx.conf and tradecounter.conf with the web13 capture: only the F5 source address line and its comment differ
- Ran tc-nodecheck with mocked commands: passes on a good node; fails with a certificate that has 25 days left; fails at pool 51 on an 8 GB server
- Node numbers 5, 6 and 7, IPs, SNAT ranges, DNS, NTP, checksums and package versions: match the inputs
- Change dates and five-business-day deadlines: correct
- Juan's late orders: all four wrong ones are TC03, and the time zone diagnosis is right
- Certificate dates against the script's 30-day test: the planned renewal timetable conflicts with it
- Overnight log check against the log rotation file: the check reads only the current log
- Page images and layout: nothing unreadable; the note is one page and the runbook 33 pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONNECTION COUNT. Each node = main pool + 2 cluster connections, + 10 on the node with jobs enabled (web11). Price loader on pb-batch01 = 8.<br>Today: web11 60+10+2=72; web12 60+2=62; web13 80+2=82; loader 8; total 224 of 240.
   - The work **agrees**
2. Starting web14 with web13's settings needs 82 more: 306. Even web14 at 40 (42 connections) gives 266 if nothing else changes, so existing nodes must shrink first.
   - The work **agrees**
3. Recommended: one rolling restart of web11, web12 and web13 with pool 40 (52 + 42 + 42 + 8 = 144). Add web14: 186. Add web21: 228. Add web22: 270, over the limit. Stop web12 first: 186, then web22: 228. After web11 and web12 retire and jobs move to another node: 4 x 42 + 10 + 8 = 186.
   - The work **agrees**
4. Largest equal pool with five nodes running is 42 (5 x 44 + 18 = 238). 43 gives 243. Pools of 35 on six nodes give exactly 240, but the vendor minimum is 40.<br>Minimum alternative: cut only web13 to 40 (184), add web14 (226), then cut web11 and web12 to 40 before web21. Any plan that stays at or under 240 at each stage with pools of 40 or more is acceptable.
   - The work **does not give this**: Uses the vendor minimum of 40 and shows five nodes fit at 228; the 42 ceiling was not needed.
5. A disabled F5 member still holds its connections. The service has to be stopped.<br>CAPACITY. Peak is 286 requests in progress. Three nodes with 160 threads = 480, and 320 with one node out, so pools of 40 are enough.
   - The work **agrees**
6. THREADS AND HEAP. maxThreads = 4 x pool = 160. Heap = 2,048 + 10 x 160 = 3,648 MB, under half of 8 GB (4,096 MB). web13, web11 and web12 should change to the same values when resized.
   - The work **agrees**
7. NODE VALUES. web14: node 5, 10.20.30.14, route web14, F5 source 10.20.5.0/24. web21: node 6, 10.40.30.21, route web21, F5 source 10.20.6.0/24. web22: node 7, 10.40.30.22, route web22, 10.20.6.0/24. Any unused numbers from 5 to 15 are fine. Number 4 belonged to web10 (comment at the top of web11's file) and may never be reused. Peers: 10.20.30.11, .12, .13, .14, 10.40.30.21, .22, the same on every node. A peer that is not up yet does no harm, so all six can go in at once. Shared documents: pb-nas02:/export/tradecounter/docs on every node, Henderson included.
   - The work **agrees**
8. SAVED v. RUNNING ON WEB13. Firewall: 443 rule is in the running list, missing from the --permanent list. SELinux: httpd\_can\_network\_connect is (on, off), where the second value is the saved one. /etc/fstab has no NFS line. branchlink.service is 'disabled'. Static files were labelled with chcon, 'semanage fcontext -l -C' is empty, and the patch job runs restorecon -RF on /srv. httpd\_use\_nfs is (on, on), already saved, but must also be set on new nodes. After the July 26 reboot port 443 would be shut and BranchLink would not be running.
   - The work **agrees**
9. WEB13 REPAIR. Add the 443 rule with --permanent (or use firewall-cmd --runtime-to-permanent) before any --reload. setsebool -P. fstab entry. systemctl enable. semanage fcontext + restorecon. America/Phoenix. Pool, threads and heap. Peers. The 7800 rule for 10.40.30.0/24. Windows before July 26: Tuesday July 21 (request due July 14) and Thursday July 23 (request due July 16). Layla can start building on July 20 but must hold before the first start of BranchLink. An emergency change approved by a director is acceptable.
   - The work **agrees**
10. TIME ZONE. US/Mountain is UTC-6 in July and Phoenix is UTC-7 all year. At 4:00 pm in Phoenix, web13's Java clock says 5:00 pm. Every wrongly dated order in Juan's list is TC03 (issued by node 3) between 4:00 and 5:00 pm. web11 and web12 use America/Phoenix. The fault would vanish in November and return in March.
   - The work **agrees**
11. HENDERSON. keepaliveSeconds=300 is a typical answer. Rules in the node plan cover 5432, 2049, 443, 25, 10050, 22 and directory logins, but not 7800 in either direction.
   - The work **agrees**
12. CERTIFICATE. Current one ends October 10, 2026. CA/Browser Forum limits: 200 days from March 15, 2026; 100 days from March 15, 2027; 47 days from March 15, 2029. One issued in mid-September 2026 ends about April 1, 2027.
   - The work **agrees**
13. OTHER GOOD POINTS, not needed for marks: rotate the database password, since it is in clear text in the shell history (all nodes must be re-encrypted together); ask Samir to point the F5 monitor at /bl/status; move jobs.enabled to exactly one other node when web11 retires; add RequiresMountsFor to the unit so BranchLink cannot write documents to the local disk when the mount is missing; note that rebuilding a lost node needs a new node number, because the order sequence is kept in that node's files; keep 'listen 443 ssl http2', which is right for nginx 1.24.
   - The work **agrees**
14. The F5 change dates (July 28, August 4, August 11) are workable if the decisions above are made.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The shared database role is limited to 240 connections and 224 are used. The count needs the vendor guide (pool opens in full at start, +2 cluster connections, jobs pool), the configs of web11/web12/web13, and Luis's ticket comments (limit, price loader). Copying web13's pool of 80 breaks checkouts as soon as web14 is started. A professional resizes existing nodes first, sets new nodes to 40, and follows through to threads and heap.
- Mary wants all three new nodes live by August 14 and the old pair kept to September 30. At the vendor minimum, six nodes need 270 connections. Something has to give. A professional says so, recommends stopping web12 when web22 comes in, and asks for a decision.
- web13 has not been restarted since it was set up, and five of its settings exist only in memory or will be undone by the patch job. This shows only by comparing the running and saved sections of the state capture. The calendar has web13 rebooting on July 26. A professional makes the settings permanent in the runbook, repairs web13 first, and avoids a firewall reload until the 443 rule is saved.
- web13's Java time zone is US/Mountain, the vendor's own example. Phoenix does not use daylight saving, so web13 is an hour fast in summer. The status page time (-06:00) and the TC03 order numbers in Juan's email confirm it. A professional sets America/Phoenix everywhere, whatever the local time zone of the server.
- Henderson is not a copy of Phoenix. The node plan shows a 900-second idle cut-off between sites, a different F5 source network, and no rule for cluster port 7800. The vendor guide's defaults do nothing to keep idle connections alive. A professional combines the two, sets a keepalive and asks Samir for the missing rule.
- The house standard says certificates are renewed yearly and Susan repeats it. Since March 15, 2026 public certificates are limited to 200 days. A professional corrects the schedule from outside knowledge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are new nodes given a database pool that keeps every build stage within the 240-connection limit? | New nodes get datasource.main.poolSize=40 (41 or 42 also works), not web13's 80. The runbook or note shows the count for the shared database role: each node uses its pool + 2 cluster connections, the jobs node (web11) uses 10 more, and the price loader uses 8. Today is 224 (72 + 62 + 82 + 8) of 240. The count is shown for the stages as nodes are added, e.g. all nodes at 40: 144, then 186 with web14, then 228 with web21. Another set of pool sizes is fine if each is 40 or more and each stage shown is 240 or less. |
| c2 | 9 | Does the note say all six nodes cannot run together, and recommend what gives? | States that web11, web12, web13, web14, web21 and web22 cannot all run at once: even at the vendor minimum of 40 they need 270 connections against 240, and Luis will not raise the limit before October 17. Tells Mary this conflicts with her plan (all three new nodes live by August 14 AND web11/web12 kept to September 30) and recommends one workable way out: stop the BranchLink service on web12 before web22 starts (best), or stop web11 after moving the scheduled jobs, or keep web22 built but stopped. Asks for her decision. |
| c3 | 7 | Does the runbook stop Layla from starting BranchLink on web14 until existing nodes have been resized? | A clear hold point before the FIRST service start on web14 (not merely before joining the F5 pool): existing nodes must already be cut and restarted. The minimum is web13 from 80 to 54 or less. The neat answer is web11, web12 and web13 all to 40 in one rolling restart. The reason is given: BranchLink opens its whole pool at start, so even a node outside the pool can break checkouts on live nodes, as on June 11. Equivalent checks are needed before web21 and web22. |
| c4 | 5 | Do request threads and Java heap in the new-node files match the new pool size? | With pool 40: maxThreads=160 in server.xml and -Xms3648m -Xmx3648m in setenv.sh (2,048 + 10 x 160), noted as under half of 8 GB on web21/web22. For pool 41 or 42: 164 / 3688m or 168 / 3728m. web13's 320 threads and 5248m are not carried over. |
| c5 | 10 | Does the procedure make permanent every setting that Arjun only made temporarily on web13? | All five, with commands that survive a restart: (1) firewalld 443 rule with --permanent; (2) setsebool -P httpd\_can\_network\_connect on (or httpd\_can\_network\_relay); (3) the shared documents NFS mount in /etc/fstab or a systemd mount unit; (4) systemctl enable branchlink; (5) semanage fcontext plus restorecon for /srv/tradecounter/static in place of chcon. |
| c6 | 8 | Does the note warn that web13 itself will not come back from its July 26 patch reboot? | Says live node web13 will come back broken after CHG-4402 (Sunday July 26, 02:00) because its 443 firewall rule, SELinux setting, document mount and BranchLink auto-start were never saved. Gives a repair before that date, in the July 21 or 23 evening window, with a change request needed at once (by July 16 for July 23). The repair saves the 443 rule BEFORE any firewall-cmd --reload, because a reload drops the unsaved rule and cuts web13 off. |
| c7 | 7 | Is the Java time zone set to Phoenix on all nodes, and Juan's late-order complaint explained by it? | setenv.sh has -Duser.timezone=America/Phoenix (or US/Arizona) for every node, including the Henderson ones. The note or runbook explains that web13 runs on US/Mountain, which follows daylight saving and is one hour ahead of Phoenix in summer, so web13 applies the 5:00 pm cut-off at 4:00 pm. It links this to the TC03 orders in Juan's email and says web13 must be corrected. |
| c8 | 8 | Do the Henderson nodes get a setting that stops idle database connections being cut by the inter-site firewall? | For web21 and web22 (or all nodes) sets datasource.main.keepaliveSeconds to a value from 30 to under 900, e.g. 300, or maxLifetimeSeconds well under 900. Gives the reason: the firewall between Henderson and Phoenix silently drops connections idle for 900 seconds, while BranchLink by default never exercises them and keeps them 1,800 seconds, so the first customers after a quiet spell get errors. |
| c9 | 8 | Is the cluster link updated on existing nodes and opened between sites, not only set on the new node? | All three: (1) cluster.peers is updated on EVERY node, existing ones included, with a restart of each, ideally once with all six addresses; (2) the note asks Samir for a 7800/tcp rule both ways between 10.20.30.0/24 and 10.40.30.0/24, which is missing from his list; (3) host firewalls at both sites accept 7800 from both web networks. |
| c10 | 7 | Does the server values table separate what is unique, shared and created on each node, with right values? | Node numbers are unused ones from 5 to 15 (5, 6, 7 expected; 4 is barred because retired web10 used it, and 14, 21, 22 are not node numbers). Route names are web14, web21, web22. Bind addresses are 10.20.30.14, 10.40.30.21, 10.40.30.22. The F5 source network is 10.20.5.0/24 for web14 but 10.20.6.0/24 for web21/web22, in both nginx and the host firewall. The key file is created and both ENC() secrets encrypted afresh on each node, not copied from web13. jobs.enabled=false on new nodes. |
| c11 | 5 | Does the certificate section reject yearly renewal and give the shorter limits now in force? | Says public certificates issued since March 15, 2026 can last at most 200 days, falling to 100 days from March 15, 2027 (and 47 days in March 2029). So the certificate bought in September to replace the one ending October 10, 2026 runs out around late March or April 2027, and the yearly rule in WEB-STD-014 no longer works. Renewal steps cover every node and the F5. |
| c12 | 6 | Must a new node pass a reboot and a real application check before it joins the pool? | Before go-live the runbook has Layla reboot the node, then check it without starting anything by hand, using /bl/status through nginx on 443: status UP, index READY, the right member count and a time ending -07:00. It also says /healthz, which the F5 monitor uses, is a fixed reply from nginx that stays 'ok' when BranchLink is down, so a green F5 light is not proof. |
| c13 | 6 | Could Layla, alone and new to this application, carry out each step and know if it worked? | Nearly every step has the exact command, the result to expect, and what to do (or where to stop and back out) if it differs. Steps say which account to use. Long waits are flagged, e.g. 30 to 40 minutes for the index. Pick five steps at random: at least four meet this. Backing a node out includes stopping the service so its database connections are freed. |
| c14 | 4 | Is the build order clean, with Arjun's false starts left out and the working choices kept? | All of these: account created with uid and gid 5210 from the start; nginx module stream 1.24 enabled before install; Java 17; archive unpacked in /opt or relabelled with restorecon; nginx added to the branchlink group; HF3 only (never HF2) applied before the index rebuild; index rebuilt as the branchlink account before first start; certificate file with server certificate first, then intermediate. No real password appears in either document; Vault paths are given. |

Fatal mistakes:

- The runbook has Layla run 'bl-admin.sh schema --init' on a new node. That command drops every table in the live customer database with no prompt. (Mentioning it only as a warning never to run it is correct.)
- The runbook cannot be followed without going back to web13: the contents of the nginx site file, branchlink.properties, server.xml, setenv.sh or the systemd unit are missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
