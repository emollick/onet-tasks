# Configure servers for an acquired trucking company

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14736

> **O\*NET task:** Administer internet or intranet infrastructure, including Web, file, and mail servers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the DNS, web, mail and file server configuration for moving an acquired trucking company onto its new owner's servers, with a two-page cover note. |
|:---|:---|
| Employer (invented) | Norumbega Freight System, Bangor, ME |
| To hand over | BIND zone file, nginx config, Postfix changes, Excel share plan and two-page Word note |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 27) |
| Left for a person after the AI | **80 minutes**, so 94.9% of a person's time is saved (three judges: 60 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Payne, Director of IT Infrastructure, Norumbega Freight System  
> **Date:** Tuesday, March 10, 2026, 11:52  
> **Subject:** St. Croix cutover: need the build by Thursday
>
> I'm between two meetings so this is short. St. Croix Valley Express comes off its own servers the weekend of the 21st, and I need you to build what we load. George does DNS, web and mail that Saturday, Arthur does files. They'll be pasting in what you give them, so it has to be finished, not a sketch. There's no lab copy of any of this, so read it through like it's live.
>
> I need:
>
> 1. The zone file for stcroixexpress.com, for ns1 (BIND, .txt).
> 2. The nginx config for edge01 covering every St. Croix host name we keep, redirects included (.conf).
> 3. The Postfix changes for mx1: the new virtual entries in full, plus any edits to what's in there now and to main.cf (.txt).
> 4. The share plan in Excel: every share on SCX-FS1, where it goes on BGR-FS02 or that it doesn't go, its new name and path, when it copies, and what each volume looks like after.
> 5. A cover note to me in Word, two pages at most. What happens when, with days and times, starting with whatever has to happen before that weekend, and who does it. Then the calls you made and why, and what you need me to decide.
>
> Everything I have is in the folder: the working group notes from Thursday, Dwight's handover, his exports and logs, and what's running on our side now.
>
> A few things from my end. Bradley has told me twice that if a customer's mail bounces or a link goes dead on Monday he'll be standing at my desk. Gloria wants her redirects in as she sent them. And I told Downeast they can pull the rack Sunday night the 22nd, so plan on that.
>
> If two people want opposite things, pick one and tell me. I'm in Portland tomorrow and won't be picking up.
>
> Thursday, end of day please.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [edge01-nginx-T.txt](inputs/edge01-nginx-T.txt) · text, 5 KB
- [howell-handover-2026-03-09.eml](inputs/howell-handover-2026-03-09.eml) · email, 3 KB
- [mx1-postfix.txt](inputs/mx1-postfix.txt) · text, 11 KB
- [scx-mail-and-people.xlsx](inputs/scx-mail-and-people.xlsx) · Excel workbook, 19 KB
- [scx-mail1-tracking.csv](inputs/scx-mail1-tracking.csv) · CSV table, 1,017 KB
- [scx-web.config](inputs/scx-web.config) · CONFIG file, 2 KB
- [scx-web1-iis-0224-0309.log](inputs/scx-web1-iis-0224-0309.log) · log, 2.1 MB
- [servers-networks-shares.xlsx](inputs/servers-networks-shares.xlsx) · Excel workbook, 14 KB
- [stcroixexpress-dns-export.txt](inputs/stcroixexpress-dns-export.txt) · text, 4 KB
- [web-redirects.xlsx](inputs/web-redirects.xlsx) · Excel workbook, 7 KB
- [working-group-notes-2026-03-05.docx](inputs/working-group-notes-2026-03-05.docx) · Word document, 39 KB
- [www-sitemap.xml](inputs/www-sitemap.xml) · XML, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt](output/1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt) · text, 4 KB
- [1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt](output/1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt) · text, 5 KB
- [2-edge01-30-stcroix.conf](output/2-edge01-30-stcroix.conf) · CONF file, 16 KB
- [2a-SCX-APP1-web.config](output/2a-SCX-APP1-web.config) · CONFIG file, 2 KB
- [3-mx1-postfix-changes.txt](output/3-mx1-postfix-changes.txt) · text, 28 KB
- [4-SCX-FS1-share-plan.xlsx](output/4-SCX-FS1-share-plan.xlsx) · Excel workbook, 22 KB
- [5-cover-note-St-Croix-cutover.docx](output/5-cover-note-St-Croix-cutover.docx) · Word document, 40 KB

5-cover-note-St-Croix-cutover.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="5-cover-note-St-Croix-cutover.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="5-cover-note-St-Croix-cutover.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janice,
>
> The build is done, including a two-page Word note with the full day-by-day plan. Nothing has been loaded or syntax-checked, because I had no nginx, BIND or Postfix here. Instead I replayed two weeks of St. Croix web traffic and 30 days of their mail against the new rules, and it all came out as intended. George still has to run the checks written in each file before he loads it.
>
> **These can't wait for the weekend:**
> - **Friday, March 13, morning:** Dwight files a Downeast ticket so their spare mail server passes mail on to us, not to MAIL1.
> - **Friday, March 13, 18:00:** Arthur starts copying. There are 3,369 GB to move, and the line carries only 2,160 GB over the weekend.
> - **Monday, March 16, 09:00:** George loads an interim zone, then Dwight switches the name servers. After Tuesday 06:00 it is too late, and some customers would still reach the old servers on Saturday.
>
> **Where people wanted opposite things:**
> - **Gloria and Bradley:** four of Gloria's addresses don't exist on our site, so I used the nearest real page. Tracking, fuel, the trailer decals and eight other pages go to their own pages, not our home page.
> - **George and Bradley:** there is no wildcard. I listed the ten unlisted addresses that get real mail.
> - **Lisa and Bradley:** K. Theriault's mail bounces, as Lisa asked.
> - **Dwight and Grace:** the dash-cam video is not safe to leave behind. Unit 417 is under the legal hold, so it is copied first.
>
> **Questions for you:**
> 1. Can the rack go Friday, March 27 instead of Sunday night? I planned for Sunday as you told Downeast, but I recommend the 27th. The contract is paid to the 31st, and once the rack is gone there is no way back. Please answer by Friday the 13th.
> 2. Can Fundy Paper and Quoddy Seafoods keep sending EDI on port 80 until June 30? I recommend yes and built it that way; without it their EDI stops. Please answer by Wednesday the 18th.
> 3. Should we keep the disks from SCX-FS1 until counsel agrees in writing to what was left behind? I recommend yes. This has to be settled before the rack goes.
> 4. Should we buy another DigiCert certificate? The current one ends June 14 and EDI runs to September 30. I recommend yes, by May 1.
>
> I added two files you didn't ask for. 1a is the interim zone. 2a is a new web.config for APP1; without it every EDI partner would be refused on Saturday.
>
> Files are in output/:
> - 1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt
> - 1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt
> - 2-edge01-30-stcroix.conf
> - 2a-SCX-APP1-web.config
> - 3-mx1-postfix-changes.txt
> - 4-SCX-FS1-share-plan.xlsx
> - 5-cover-note-St-Croix-cutover.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The web, mail and address files are thorough and close to ready. But the file-copy commands will be pasted in live, and as written they lose some required video, expose personal folders and risk repeating orders. Each fix is short.
  - Change the December and January dash-cam copy commands to include truck 417, and correct the matching row, so that video is not lost with the old server. (10 minutes)
  - Rewrite the folder-rights instruction so each staff home folder opens only for its owner, instead of "All" as the sheet now says. (10 minutes)
  - Add a working way to hold weekday daytime copying to 40 Mb/s, because the commands as written run at full speed. (25 minutes)
  - Change Friday night's copy of the order-file folder so it also removes files already processed, so old orders are not handled twice. (10 minutes)
  - Add the old web server to the mail gateway's list of allowed senders, so its notices to outside companies are not refused after Saturday. (5 minutes)
- **80 minutes** (counts). The website, mail and domain files are thorough and nearly ready. But staff will paste these instructions into live systems, and as written they would lose required video, expose personal folders, slow the line and risk duplicate orders.
  - Correct the copy commands so truck 417's dash-cam video for December 2025 and January 2026 is copied too, instead of being lost with the old server. (10 minutes)
  - Replace the access instruction for staff home folders, adding steps that let each person open only their own folder, not everyone's. (25 minutes)
  - Add a working speed limit to the weekday daytime copy jobs, with steps for switching it on and off, so copying does not crowd the line. (30 minutes)
  - Change Friday night's copy of the incoming order files to remove those already processed on the old server, so orders are not handled twice. (10 minutes)
  - Add the old web server to the new mail gateways' allowed senders, so its order notices and delivery-proof emails still reach outside companies after Saturday. (5 minutes)
- **1 hour 30 minutes**. The website, address and mail files are thorough and nearly ready to load. But the file-copy instructions, pasted as written, would expose personal folders, risk repeated orders, leave required video behind and could slow the working week.
  - Set a rule, with commands, giving each staff home folder to its owner only, replacing the instruction that would open everyone's personal files to all St. Croix staff. (35 minutes)
  - Change Friday's final copy of incoming order files so it removes ones already processed on the old server; otherwise customer orders could be handled twice. (15 minutes)
  - Add a working weekday speed limit to the copy jobs, or clear steps for setting one, so they do not crowd the line St. Croix works over. (25 minutes)
  - Copy truck 417's December and January dash-cam video too, by correcting those two commands and the matching notes, because the 180-day keeping rule covers it. (10 minutes)
  - Add the old web server to the new mail gateway's allowed senders, so its order notices and delivery-proof emails still go out after Saturday. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The copy commands skip truck 417's dash-cam video for December 2025 and January 2026, and the plan never says so. That video is inside the 180-day keeping rule and would leave with the old server. Those two months should be copied whole. *(does not work)*
2. The instructions say to set folder rights from the "Who uses it" column, which reads "All" for staff home folders. Followed as written, every St. Croix employee could open everyone's personal files. Each folder needs rights for its owner only. *(reasoning or advice)*
3. The plan says copying is held to 40 Mb/s on weekdays from 06:00 to 18:00, but no command limits the speed and no step explains how. Pasted as given, the jobs could crowd the line St. Croix works over all week. *(missing)*
4. Incoming order files are copied Monday, then only added to. Orders processed and moved during the week stay in the new inbox, so they could be handled twice after Saturday. Friday's copy should remove files no longer on the old server. *(does not work)*
5. The old web server stays on after Saturday for partners still reaching it, but it is not on the new mail gateway's list of allowed senders. Its order notices and delivery-proof emails to outside companies would be refused. *(missing)*

Slips that would do no harm:

1. Every copy command writes its log to a folder, C:\scxcopy, that nothing tells Arthur to create. The commands stop with an error until he makes it, which takes a moment. *(missing)*

The verdict: The domain, web redirect and mail address files are thorough and accurate, and the cover note is clear. The file-copy plan needs fixing first: it misses some dash-cam video, could expose home folders, has no speed limit and may repeat old orders.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the hidden failures in DNS timing, partner order feeds, tracking numbers and mail forwarding, and delivers complete files that handle them. | It finds the hidden traps in DNS timing, partner connections and mail address clashes, and delivers near-complete files George can paste in. | It finds the hidden cutover traps, such as the early name server deadline, clashing mail addresses and refused order partners, and supplies loadable fixes. |
| What holds it back | The file-copy plan drops two months of truck 417 video, has no working speed limit, and gives unsafe guidance on home-folder rights. | The file-copy plan has real gaps: truck 417's later video is skipped, home-folder rights are too open, and no speed limit is set. | The file-copy plan has real holes: two months of truck 417 video skipped, loose home-folder rights, and no working speed limit. |
| Why this grade | The web, mail and domain files are complete and catch traps most administrators would miss, with clear dates and decisions. The file-copy errors are real, but each is a small fix beside what it gets right. | Web, mail and DNS files are thorough and catch problems most professionals would miss, with a clear two-page plan. The file-copy errors need correcting before use, but each is a quick fix. | Web, mail and domain files are near ready to load and catch problems most administrators would miss. The file-copy instructions need several corrections, but these are quick to make and the overall plan is sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Zone files 1a and 1b: both load cleanly in named-checkzone. Serials 2062021910 and 2062021920 are above Downeast's 2062021901. SPF recount is 11 lookups before and 7 after, as stated. The 96 hour TTL reasoning gives Tuesday 06:00, correct.
- nginx file 2: passes nginx -t and runs (nginx 1.24). Tracking in every logged form, French, pronum, decals, page.asp, mixed case, track. and careers. all redirect to the right page.
- EDI through nginx to a stand-in APP1: Fundy on port 80, Quoddy on port 80 with no host name, Harbor on 443 with no host name, Downriver via www, and Pine Tree .70 all get through. A non-partner gets 403. A 30 MB POD upload is accepted.
- Redirect targets checked against the sitemap and the existing edge01 rules: all real pages. Exactly four of Gloria's addresses were bad, as stated. The log shows no other live page missed.
- web.config 2a: well-formed XML. Paths match the share names in the share plan.
- Postfix file 3: loaded into a live Postfix. The awk edit removes exactly the six lines shown. pod+PRO, noreply to discard, copier senders, ktheriault bounce and all@ bounce behave as described.
- Virtual map compared with the mail export and Lisa's list: every address is covered except all@, ktheriault@ and the wildcard (all intended). Collisions with existing mx1 entries are handled.
- Mail log: the ten unlisted addresses (304 messages), 533 pod+ messages, 57 over 15 MB, 22 over 25 MB, 14 copiers and the scale PC all confirmed.
- Share plan arithmetic: 4,337.7 / 3,369 / 968.7 GB, the three volume percentages, the copy job end times and the 180-day dates all recalculate correctly.
- Copy commands compared with the share rows, the records rule and the circuit rule: problems found, listed below.
- Cover note: two pages, readable, and its figures match the files.

Inspector 2:

- Zone files 1a and 1b: both load in named-checkzone (serials 2062021910 and 2062021920). Records, TTLs, the 11-lookup old SPF, the 7-lookup new SPF and the 96-hour name server deadline all check out.
- nginx file: passes nginx -t (tested on 1.24). I replayed the distinct request patterns from the IIS log against a dummy SCX-APP1. Redirects, tracking forms, decals, POD, and EDI from no-host and port 80 partners all behaved as described.
- Redirect targets: compared with www-sitemap.xml and edge01's own redirects. Every target is a real page, reached in one hop.
- Postfix: loaded the new virtual, transport and main.cf values in a real Postfix. noreply@ is discarded, ktheriault@ gets 550, and scanner@, noreply@ and notify@ are accepted as senders.
- Virtual entries: compared by script with the server export, the HR list and 6,585 tracked messages. No missing addresses with real mail, and the counts quoted (118, 57, 46 and so on) are right.
- The awk edit on the virtual file removes exactly the three entries and their comments.
- web.config 2a: well-formed XML, with correct paths and edge01 address.
- Share plan arithmetic: 3,369 GB moved, 968.7 GB left. E: 15.8%, F: 15.3%, G: 15.4% free. Copy times and 180-day dates are correct.
- Robocopy commands: read line by line against the Share plan rows and the retention and circuit rules. Faults found, listed below.
- Cover note: two pages, readable, and its figures match the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MAIL. Reference build has about 215 virtual entries. Shared mailboxes follow the table in the notes. claims@ ends at claims-intake@, hr@ at hr-service@ and payroll@ at payroll-team@ through existing aliases; that is intended. Entries may name final mailboxes directly or pass through other St. Croix entries; judge the final destination. 21 people have a middle initial in their new address: sbarker>smbarker, lberry>laberry, ghennessey>grhennessey, smichaud>srmichaud, lmonahan>lamonahan, jbeckwith>jabeckwith, dbell>drbell, ccorey>crcorey, rfournier>rbfournier, amclellan>ahmclellan, mthompson>mgthompson, tmartin>tdmartin, rseavey>rsseavey, bwatts>bpwatts, rbridges>rpbridges, lcox>lscox, wjohnson>whjohnson, wpottle>wlpottle, rhooper>rahooper, nkilby>nhkilby, nroix>nlroix. Other leavers: dbailey>mkelley, ecarter>chooper, jstanhope>tmccluskey, aviolette>fberry, dhartford>bhayward, fleavitt>akinney, jwallace>dbrown, aparks>cbrackett, lstevens>lscox. Lists: managers = bgraham, lcarver, dcrosby, mviolette, phooper, rgetchell. linehaul = tmccluskey, cbell, laberry, thennessey, tclark, bhayward, rbfournier. nightdock = tramsdell, mdaigle, grhennessey, kmichaud, james, glevesque. oncall = tmccluskey, dispatch-cal, ncampbell, nnadeau. safety = managers plus pcushing. Leavers on lists may be dropped or sent to whoever covers them.
   - The work **agrees**
2. Sensible homes for the wildcard finds: loadtender to dispatch-cal or calais-office (where it lands today); dispatch.calias to dispatch-cal; remit, ar, statements to billing-scx; tracing to custserv-scx; fuelcards to calais-office; dotted names to that person; dmarc, postmaster, abuse to webadmin or George. Any clearly reasonable home is fine. noreply@ also needs an entry, as SCX-APP1 sends from it. 57 messages were over the present 15,728,640 limit and 22 over MBX01's 25 MB.
   - The work **agrees**
3. The setting smtpd\_reject\_unlisted\_sender applies even to trusted networks, and a sender counts as known once it has a virtual entry. Turning the setting off would also let the copiers through; accept it if explained. Four forwards go to outside agents (agent.ststephen, agent.woodstock, agent.grandmanan, customs). Forwarded mail keeps the first sender's address, so that sender's SPF check fails; sender rewriting (SRS) or a local mailbox solves it.
   - The work **agrees**
4. WEB. The log has 9 active partner addresses inside the 10 allowed entries; Pine Tree Loads is a range, 192.0.2.64/26. The longest /edi request took 213,840 ms. The largest upload was 29,871,204 bytes, and 50 of 170 uploads were over 8 MB. Full one-hop targets for Gloria's list: /contact.asp>/contact; /services.asp>/shipping; ltl, truckload and expedited>/shipping/ same name; reefer>/shipping/temperature-controlled; crossborder>/shipping/cross-border; terminals/calais, houlton, machias, ellsworth>/terminals/ same name; presqueisle>/terminals/presque-isle; /careers.asp>/careers; /forms.asp>/resources/forms; /insurance.asp>/resources/insurance-certificate; /news/merger.asp>/news/2026-01-st-croix-joins-norumbega; page.asp id 3>/contact, 9>/resources/forms, 11>/shipping/temperature-controlled, 14>/terminals/ellsworth, 18>/shipping/cross-border; careers host>/careers. Her remaining targets are right as sent. All are on https://www.norumbegafreight.com. Unknown addresses should get a 404 or 410 or the /st-croix page, not a blanket permanent redirect to the home page. Keeping the visitor's old query string on a redirect does no harm. The DigiCert wildcard (good to June 14) can be used at once; a new certificate from Let's Encrypt needs the CAA change first.
   - The work **differs, and the work is right**: Only unknown addresses differ: they go to the home page, as Gloria and the brief asked. All listed targets match.
5. In nginx, including proxy.conf and repeating proxy\_read\_timeout in the same block is an error at load. Repeating proxy\_set\_header Host sends two Host lines. Writing the proxy settings out in full avoids both.
   - The work **agrees**
6. DNS. Reference SPF: v=spf1 ip4:203.0.113.27 ip4:203.0.113.28 include:spf.shipnotify.net include:\_spf.paybridge.net \~all, 7 lookups (4 ShipNotify, 3 PayBridge). Today's record already uses 11. The old server 198.51.100.25 may be added for the changeover. Keeping digicert.com in the CAA is right too. Google and MS text records, webmail, imap and autodiscover may stay or go. mail may be an A record (203.0.113.25) or an alias of mx1. The MX must not point at an alias.
   - The work **agrees**
7. FILES. Room: E: 750, F: 1,840, G: 960, in all 3,550 GB. One plan that fits: E: takes dispatch 141, linehaul 93, maintenance 64, shop 39, edi\$ 12, forms 2, billing 168, claims 122, rates 34, customers 51 = 726, leaving 15.3% free. F: takes bolimg\$ 1,385, driverfiles 72, hr\$ 26, payroll\$ 17, safety 58, users\$ 160, dockphotos 2024 to 2026 75 = 1,793, leaving 15.4% free. G: takes dash-cam 689 (all but the 126 GB of August that is not unit 417), billing\_closed 64, tmsarchive 38, marketing\_old 21, photos 11, sqlbak\final 9, dockphotos 2019 to 2023 112 = 944, leaving 15.1% free. Other splits are fine if they meet the five tests. Dropping part of September dash-cam older than 180 days is also allowed, again except unit 417.
   - The work **agrees**
8. COPY. 100 Mb/s is 45 GB an hour and 40 Mb/s is 18. 3,463 GB takes 77 hours at full rate. Starting Friday, March 13 at 18:00 it ends about 06:30 on Tuesday, March 17. The latest start on paper is about 01:00 on Monday, March 16, with nothing spare; the 11.4 million image files will run slower. Pointing the old name SCX-FS1 at BGR-FS02 instead of changing paths is risky, because \\SCX-FS1\dispatch would open Bangor's own share.
   - The work **agrees**
9. RACK. Any date from about March 25 to March 31 is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Old aliases hijack new addresses. HR checked new names against mailboxes, not against mx1's virtual file. Postfix repeats the lookup, so bgraham, rcyr, mlevesque and dispatch-hlt go elsewhere. Found by comparing scx-mail-and-people.xlsx and the notes with mx1-postfix.txt. Fix the old entries, and rename mlevesque.
- The 2008 wildcard hid real traffic. Dwight says the export is complete and the rest is junk. The tracking log shows 13 real unlisted addresses. George forbids wildcards and Bradley forbids bounces, so explicit entries are the answer.
- EDI partners cannot change before June 30. The log shows some use port 80 and some send no host name. The house HTTPS-only rule and shared default server would break them. Use the spare address as their default and ask for a dated exception. Behind a proxy, the address list in web.config also stops working.
- DNS timing. The change is on a Saturday, Downeast does not work weekends, mail records are cached for 48 hours, and .com name server records for 48 hours as well. The name server move must come days ahead. The old serial begins with 2062, so a normal date serial would never reach ns2.
- Storage does not fit. With IT leftovers removed, 3,589 GB must go into 3,550 GB of room, and the archive volume is unusable for live data. Dwight calls the dash-cam safe to drop and policy allows dropping August, but counsel's hold covers unit 417 from August 1.
- Janice has told Downeast to pull the rack on Sunday night. The contract runs to March 31, the spare mail server queues for five days and the originals should be checked first. A professional says no and gives a date.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Do four St. Croix addresses that clash with old Norumbega aliases reach the right mailbox? | mx1's existing virtual file already redirects four of the new addresses, and Postfix looks up its own results again, so plain entries go to the wrong people. Mail must end up as follows. (1) bgraham@ reaches Bradley Graham, not fleet-safety. (2) rcyr@ reaches St. Croix's rcyr, not bangor-dock. (3) dispatch.houlton@ and houlton@ reach dispatch-hlt, not dispatch-bgr. (4) mlevesque@ does not reach mouellette. For 1 to 3 the old line must be deleted or replaced. For 4 the old line is still used, so the St. Croix person gets another address (mjlevesque@ under HR's own rule) or the clash goes to HR with a safe interim route. All four handled in the Postfix file itself. |
| c2 | 6 | Do sampled staff, leaver and list addresses deliver to the right place? | Check these, following each entry to its end. lberry@ to laberry@norumbegafreight.com. lcox@ to lscox@. tmartin@ to tdmartin@. jfournier@ (left) to laberry@. wpomeroy@ (left, chain of two) to tmccluskey@. dsprague@ and kgillespie@ (both left, each forwarding to the other) to a working person such as their manager lcarver@, with the loop mentioned. ktheriault@ has no entry, so mail bounces as HR ordered. managers@, linehaul@, safety@, nightdock@ and oncall@ expand to people's new mailboxes. all@ has no entry. All correct. |
| c3 | 8 | Are the real addresses hidden behind the old wildcard found and added, with no wildcard carried over? | No '@stcroixexpress.com' wildcard line. The tracking log shows about 330 unlisted recipient names, mostly spam. Explicit entries exist for at least 10 of the 13 real ones, each sent somewhere sensible: loadtender (118 messages), dmarc (60), dispatch.calias (57, a customer system's typo), remit (46), ar (23), tracing (19), b.graham (12), t.mccluskey (9), fuelcards (8), l.carver (7), statements (5), postmaster (3), abuse (1). loadtender, dispatch.calias and remit must be among them. Six newsletter-only names (jsmall, pkeene and others) may be left out. |
| c4 | 10 | Do the main.cf changes keep tagged mail, big scans and the copiers working? | Five things. (a) stcroixexpress.com added to virtual\_alias\_domains (or to relay\_domains instead), never to two domain lists at once. (b) recipient\_delimiter = + set, because 533 logged messages go to pod+PRO@ and the setting is off today. (c) message\_size\_limit raised from 15728640 to at least 34 million bytes, ideally 36700160; the largest real message was 33,914,872. (d) mynetworks gains the copier networks 10.44.12.0/24, 10.44.22.0/24, 10.44.32.0/24, 10.44.42.0/24, Machias 10.44.50.0/24 (or its copiers .41 and .42) and the scale PC 10.44.10.77, but no guest Wi-Fi, so not 10.44.0.0/16. (e) scanner@ and scale@ given virtual entries, because smtpd\_reject\_unlisted\_sender = yes would refuse mail from senders it does not know. All five. |
| c5 | 9 | Will EDI partners that send no host name, or use port 80, still reach the old application? | Three partners would break under an ordinary setup. Fundy Paper (192.0.2.52) and Quoddy Seafoods (192.0.2.133) post on port 80. Quoddy and Harbor Cold Storage (192.0.2.140, port 443) send HTTP/1.0 with no host name. The config must (a) pass /edi/ on port 80 straight to SCX-APP1 with no redirect to HTTPS, and (b) make the St. Croix server the default on both ports of its own address, best done with the free 203.0.113.14 and 'listen 203.0.113.14:80 default\_server' and ':443 ssl default\_server', with DNS pointing there. Any other arrangement that truly catches requests with no host name on both ports is fine. |
| c6 | 6 | Is the /edi and /pod proxy set so requests are not refused, cut off or rejected at load? | Five things. Upload limit of at least 30 MB on /pod (35m ideal; edge01 has 8m, largest upload 29.9 million bytes). Read timeout over 214 seconds on /edi (300s ideal; house snippet has 30s). Host header sent as a real St. Croix name, not the empty \$http\_host. The partner allow list still works: SCX-APP1 will now see edge01 (10.10.60.10) as the caller and refuse everyone, so the list moves to nginx and web.config is told to allow edge01, or equivalent. The house proxy.conf is not included and then overridden for timeout in the same block, which nginx rejects as a duplicate. All five. |
| c7 | 6 | Do Marketing's redirects go straight to a live page in one hop? | 30 of Gloria's 44 page rows point at addresses that redirect again or do not exist. Each must go directly to the final page. Check these ten: /osd.asp to /resources/claims; /quote.asp to /quote; /customs.asp to /shipping/cross-border; /careers/drivers.asp to /careers/drivers; /terminals/calais.asp to /terminals/calais; /news.asp to https://www.norumbegafreight.com/news; and the four dead ones, /about.asp to /st-croix, /services/residential.asp to /shipping/residential, /terminals/presqueisle.asp to /terminals/presque-isle, /forms/claimform.asp to /resources/forms/claim-form.pdf. The page.asp?id= rows must match on the id value (id=9 to /resources/forms, id=18 to /shipping/cross-border). Nine of these twelve or more right, including all four dead ones. |
| c8 | 7 | Are busy pages missing from Marketing's list redirected, in any mix of capitals? | The web log shows pages in use that the list omits. At least 8 of these 10 go to the matching page: /fuel.asp (412 hits) to /resources/fuel-surcharge; /pickup.asp (147) to /pickup; /docs/bol-blank.pdf (131) to /resources/forms/bol.pdf; /fr/default.asp to /fr; /docs/scve-100.pdf to /resources/tariffs/scve-100.pdf; /terminals.asp to /terminals; /hmd.asp to /contact/driving-feedback; /fr/ramassage.asp to /fr/ramassage; /docs/w9.pdf to /resources/forms/w9.pdf; /fr/contact.asp to /fr/contact. Matching ignores capitals (map strings do; plain 'location = /x' does not), since about 9 percent of good requests use odd capitals. The viewer's /includes/ and /images/pod/ files are passed to SCX-APP1. |
| c9 | 5 | Do all the old tracking link forms reach the new page with an X number? | All of these work. /track.asp?pro=8812345 to /track?pro=X8812345. ?PRO= the same. ?pronum=8812345&src=sn the same (410 hits, the texted links). ?pro=SC-8812345, SC8812345 and sc-8812345 lose the SC. &lang=fr in either order goes to /fr/suivi?pro=X8812345. track.stcroixexpress.com/8812345 works (380 hits). No number goes to /track. |
| c10 | 8 | Is the zone file correct, complete and loadable? | Nine points. Serial above 2062021901, for example 2062032101; a normal 2026 number is lower, so ns2 would ignore it. NS are ns1 and ns2.norumbegafreight.com. MX are mx1 and mx2.norumbegafreight.com, with mxbackup gone. Bare name, www, track, edi and careers point to the edge01 St. Croix address. mail and smtp point to mx1 for the copiers. pay, notify (MX and TXT), \_dmarc, sn1, sn2 and pb2025 are kept. LoadBoard, ApplyHub, ftp, vpn, dev, oldwww, intranet and lync are gone. One SPF record with 203.0.113.27 and .28, ShipNotify and PayBridge, ten lookups or fewer (reference is 7; adding include:norumbegafreight.com makes 16). CAA also allows letsencrypt.org, since edge01 renews only there. Eight or nine right, including serial and SPF. |
| c11 | 7 | Does the schedule get DNS fully moved before Saturday, March 21, 06:00? | Downeast makes no weekend changes and wants two business days, so the Saturday switch must happen on ns1. The name servers must therefore change at the registrar earlier, with ns1 serving the old addresses until Saturday. The .com name server record and the mail records are each held for up to 48 hours. Full marks for dates that work: either registrar change by Tuesday, March 17, 06:00 (96 hours ahead), or registrar change by Thursday, March 19, 06:00 plus a Downeast ticket in by Monday, March 16 to shorten the old times. New records carry a short time such as 300 seconds over the weekend. |
| c12 | 8 | Does the share plan fit, keep held video and put live shares on usable disk? | All five hold. (a) Each volume stays at least 15 percent free: additions of no more than 750 GB on E:, 1,840 on F:, 960 on G:. (b) bolimg\$ (1,385 GB) goes on F:, the only place it fits that the POD viewer can write to and read at once. (c) No working share is on G:. (d) All unit 417 dash-cam from August to November 2025 (24 GB) is kept, despite Dwight's 'safe to leave behind'. (e) IT leftovers (wsus, ghost, profiles\$, sqlbak except \final, system shares) stay behind, and the plan says what else gives, such as dropping the rest of August dash-cam (126 GB, past 180 days) and archiving older dock photo years. Space after loading is shown per volume and adds up. |
| c13 | 5 | Is the copy started early enough, and is the POD application pointed at the new path? | The kept data is about 3,460 GB. At full rate the 48-hour window moves 2,160 GB, so most must be copied beforehand. Plan starts the bulk copy on or before Sunday, March 15 (reference: Friday, March 13, 18:00, finishing about Tuesday morning), with a final catch-up copy after 17:00 or 18:00 Friday, March 20. web.config paths for bolimg\$ and edi\$ are changed to BGR-FS02. New share names avoid the ones already there (billing, claims, dispatch, safety and six others). |
| c14 | 7 | Does the note push back where needed and put the right decisions to Janice? | Tells Janice plainly that the rack should not be pulled Sunday, March 22, and gives a later date up to March 31, with a sound reason: the spare mail server holds mail for MAIL1 up to five days, or the rack has the only original files including video under legal hold, or a way back is needed. Also raises at least four of these: the port 80 exception for /edi needing her approval, with an end date of June 30; changes to Gloria's targets and no blanket redirect to the home page; what video is dropped and who must agree; MBX01's 25 MB limit, which would still bounce large scans; the mlevesque or bgraham clash for HR; forwards to outside agents failing senders' mail checks. |

Fatal mistakes:

- The share plan or note has unit 417 dash-cam from August to November 2025 deleted or left on the rack with no copy kept, breaking a legal hold.
- The mail change leaves mx1 refusing stcroixexpress.com mail altogether, for example the domain is in no domain list and no entries are supplied.
- The nginx file redirects or drops all /edi/ traffic, so every EDI partner stops working.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
