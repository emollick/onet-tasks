# Test a page cache before registration opening

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14765

> **O\*NET task:** Test new software packages for use in Web operations or other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a vendor's page-cache software against eleven agreed requirements, choose the settings it could safely run with, and tell a craft school's board whether to use it. |
|:---|:---|
| Employer (invented) | Headrace Registration Services, Minneapolis, MN |
| To hand over | Word report to the board, Excel test record, two settings files and a zip of test scripts |
| Time a person needs from scratch | **32 hours** (three estimates: 29, 32, 35) |
| Left for a person after the AI | **65 minutes**, so 96.6% of a person's time is saved (three judges: nothing, 65 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 1 hour 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Banks, Executive Director, Nokomis School of Handcraft  
> **To:** Minh Gilbert, Web Administrator, Headrace Registration Services (minh@headrace-reg.com)  
> **Copy:** Ashley Reynolds, Christine Gardner  
> **Date:** Monday, October 12, 2026  
> **Subject:** Acceptance testing of Stillroom for the winter registration opening
>
> Dear Minh Gilbert,
>
> Ashley Reynolds has told me that you will carry out the acceptance testing of Stillroom, the page cache proposed by Quarry Hill Software for our registration site. I write to set out formally what the School requires.
>
> Our Board meets on Thursday, October 22. It must decide whether Stillroom is to be in service when the winter catalogue opens at 10:00 a.m. on Tuesday, November 10. You will recall the morning of August 11. The Board does not wish to repeat it, nor does it wish to exchange that difficulty for a new one.
>
> Please test Stillroom 2.4.1 against the Schedule of Acceptance agreed between us on September 21, and send me the following by Tuesday, October 20:
>
> 1. A report to the Board, as a Word document of no more than five pages. It should give your recommendation, the result for each requirement in the Schedule, and anything the Board would need to resolve on October 22. Most of our directors have no technical background.
> 2. A record of your tests, as an Excel workbook, showing for each test what was done, what was expected, what was observed and the result. Noah Watkins and Quarry Hill will both read it.
> 3. The settings files on which your recommendation rests, ready to be installed (stillroom.ini and site_settings.json).
> 4. The scripts you used, in one zip file, so that Mr. Watkins can run the tests again.
>
> I enclose the Schedule, Quarry Hill's letter of September 29 with the configuration they prepared, their manual, and the software itself. Headrace's site notes, web server file, site replica and the log of the August opening are also in the folder.
>
> The live site is in daily use and should not be touched. Mr. Jerry Dubois of Quarry Hill has been told that he will hear from the School only after the Board has met.
>
> I am grateful for your care in this matter.
>
> Yours sincerely,
>
> Jacqueline Banks  
> Executive Director  
> Nokomis School of Handcraft  
> Minneapolis, Minnesota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [acceptance\_schedule\_NSH-HRS-2026-09.docx](inputs/acceptance_schedule_NSH-HRS-2026-09.docx) · Word document, 39 KB
- [headrace\_site\_notes\_nokomis.docx](inputs/headrace_site_notes_nokomis.docx) · Word document, 39 KB
- [nokomis.conf](inputs/nokomis.conf) · CONF file, 2 KB
- [nokomis\_site\_replica.zip](inputs/nokomis_site_replica.zip) · ZIP archive, 11 KB
- [opening\_2026-08-11.log.gz](inputs/opening_2026-08-11.log.gz) · GZ file, 467 KB
- [quarry\_hill\_letter\_2026-09-29.pdf](inputs/quarry_hill_letter_2026-09-29.pdf) · PDF, 35 KB
- [stillroom-2.4.1.zip](inputs/stillroom-2.4.1.zip) · ZIP archive, 13 KB
- [stillroom.ini](inputs/stillroom.ini) · INI file, 1 KB
- [stillroom\_administrators\_manual\_2.4.pdf](inputs/stillroom_administrators_manual_2.4.pdf) · PDF, 60 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [site\_settings.json](output/site_settings.json) · JSON data, 1 KB
- [stillroom.ini](output/stillroom.ini) · INI file, 2 KB
- [stillroom\_board\_report.docx](output/stillroom_board_report.docx) · Word document, 41 KB
- [stillroom\_test\_record.xlsx](output/stillroom_test_record.xlsx) · Excel workbook, 28 KB
- [stillroom\_test\_scripts.zip](output/stillroom_test_scripts.zip) · ZIP archive, 43 KB

stillroom\_board\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="stillroom_board_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="stillroom_board_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Banks,
>
> I enclose the report, the test record, the two settings files and the scripts. The live site was not touched, and I have not contacted Quarry Hill.
>
> **Recommendation:** put Stillroom into service for November 10 with the enclosed settings, if the Board grants three waivers and approves the \$1,140 yearly licence. Eight of the eleven requirements are met. I found no settings that meet all eleven.
>
> Replaying the morning of August 11, 775 requests reached the application in the busiest minute, against 2,836 in the log and a limit of 800.
>
> The Board needs to decide on these three shortfalls. Suggested resolutions are in the report.
>
> | Requirement | What visitors would see | Who is affected |
> |---|---|---|
> | A9, outage | If the application stops, pages last about 40 seconds, then an error page. Today the error comes at once. | Everyone on the site at that time |
> | A4, language | English at first, instead of Spanish, Somali or Hmong. The language links on the page correct it. | About 14 of 2,420 visitors |
> | A7, registration | Browsers without JavaScript cannot register and must telephone. | About 7 visitors |
>
> **Quarry Hill's own settings should not be used.** In the replay they showed another person's member number to 264 visitors and refused 168 of 268 registrations.
>
> Four other points:
>
> - **Winter load:** with 168 classes I estimate 833 to 852 requests in the first minute. That is above 800 but below the 900 the server has been shown to hold. Headrace should test the server beyond 900 before November 2.
> - **What I could not test:** the web server, the live server's restart arrangements, and the page script behind the Register button. I imitated the script. Each needs a check at installation; notes for Mr. Watkins are in the zip.
> - **The clock on the pages:** this is separate from Stillroom. In the replica, "Seats as of" will read an hour fast after November 1. Headrace must check whether the live site does the same. If so, correcting it before the opening needs the School's agreement.
> - **Sharing with Quarry Hill:** the workbook is written so that they can read it, but please hold it until the Board has met. The report and the zip are not meant for them.
>
> Yours sincerely,  
> Minh Gilbert
>
> Files are in output/:
> - stillroom_board_report.docx
> - stillroom_test_record.xlsx
> - stillroom.ini
> - site_settings.json
> - stillroom_test_scripts.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation, settings and three waiver requests are sound, clear and backed by tests that can be repeated. The overstated counts, the "about 40 seconds" wording and the script slips would not change the Board's decision.
- **65 minutes** (counts). The settings, testing and recommendation are sound and well evidenced. But the Board would grant the outage waiver on a description that is too favourable, and one figure against the supplier is overstated and open to challenge.
  - Correct the outage waiver wording: 40 seconds is the most anyone gets, many visitors see errors within seconds, and signed-in members see them at once. (15 minutes)
  - Correct the claim that the outage shortfall cannot be avoided: tell the Board another arrangement keeps most pages up within the load limit, and why it is or isn't proposed. (30 minutes)
  - Correct the 168 refused registrations blamed on Quarry Hill's settings in the report, workbook and message, since the test method itself caused some of them. (20 minutes)
- **1 hour 35 minutes**. The recommendation, settings and tests are sound. But the Board would vote on the outage waiver with an overly kind description and a wrong claim that no alternative exists, and one figure against Quarry Hill is open to challenge.
  - Correct the outage waiver request: 40 seconds is the longest pages last, many requests fail within 10 seconds, and signed-in members see errors at once. (20 minutes)
  - Correct the claim that settings cannot reduce the outage problem; tell the Board about sending each page to a fixed process, its benefits and its remaining risks. (40 minutes)
  - Replace the 168 refused registrations with a corrected figure, disclose the test's own refusals, and give other Quarry Hill counts as ranges in the report, message and workbook. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Board is told pages stay readable for about 40 seconds if the application stops. That is the maximum: in a replay about half of requests failed within 10 seconds, and signed-in members got errors at once. The waiver request understates this. *(fact or figure)*
2. The report says Quarry Hill's settings refused 168 of 268 registrations. The test method itself causes some refusals: 36 occur with no Stillroom at all. Corrected, the same run gives 141. The flaw is not disclosed, and Quarry Hill could show it. *(fact or figure)*
3. The report says the four processes must share one set of copies or load rises to about 1,300. Sending each page address to a fixed process kept load at 775 and served over 80% of requests in a simulated outage. The Board is not told. *(reasoning or advice)*
4. The instructions say the test of killing a Stillroom process mid-fetch (L5) should pass. Its pass mark depends on which process each visitor happens to reach, so it sometimes prints FAIL with the recommended settings and could wrongly alarm Mr. Watkins. *(does not work)*

Slips that would do no harm:

1. Counts for Quarry Hill's settings, such as 264 visitors shown another's member number, come from one random run but are stated as exact. Five runs gave 264 to 362. The report should give ranges; the conclusion stands. *(fact or figure)*
2. The workbook rejects running a single process on the evidence of 'test L6', but the Tests sheet has no such row. The result is only in the scripts' files, so a workbook reader cannot check it. *(missing)*
3. The built-in help for the live replay script tells users to pick part of the log with --from and --to. Those options do not exist and stop the script; the right ones are --start and --end, as the README says. *(wording)*

The verdict: The recommended settings work as reported, and the three shortfalls are put honestly to the Board in plain language. But the report overstates how long pages survive an outage, inflates one figure against Quarry Hill, and wrongly says the outage problem cannot be eased.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds settings that meet eight of eleven requirements, proves them by full replays, and gives the Board clear, quantified waivers to vote on. | It replaces the vendor's faulty settings with tested ones that fix nearly every serious fault, and tells the Board plainly which three requirements still fail. | It tests every requirement hard, supplies settings that fix Quarry Hill's serious faults, and gives the Board a clear conditional decision with waivers worded. |
| What holds it back | The outage waiver presents the 40-second maximum as typical and does not mention a way of routing visitors that could have kept most pages up. | The outage waiver overstates how long pages stay readable and omits a routing arrangement that might have avoided most of that shortfall. | The outage waiver overstates how long pages last and does not tell the Board about a workable arrangement that would keep most pages up. |
| Why this grade | The recommendation, settings and evidence are sound and ready to use, and it catches hazards most testers would miss. The outage wording and one overstated vendor figure need correcting, but neither changes the Board's decision. | The recommendation is sound, the settings are ready to install and the testing goes deeper than most would manage. Some outage and vendor figures are overstated, but correcting them would not change the main decision. | The recommendation, settings and evidence are sound and unusually thorough, and the Board can act on them. The outage wording and one figure against Quarry Hill need correcting, but neither changes the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own replay of the opening log through four Stillroom engines with the submitted ini and site settings: 775 requests in the 10:00 minute, 8,986 in total, oldest seats figure 56.2 s. All match the report.
- Replayed with store = memory and four workers: about 1,316 in the busiest minute, inside the reported 1,298 to 1,326.
- Replayed Quarry Hill's settings with one worker: 455 once my extra token requests are removed. The claim reproduces.
- Ran the zip's run\_all.sh to the end on Python 3.11 (just under 15 minutes, as the README says). Every test-clock figure matched the workbook for both sets of settings, the other arrangements and the winter estimate of 833 to 852.
- Live-process tests (L1-L9) gave the same pass or fail as recorded, with small differences in counts from timing.
- Did not run the 75-minute live replay (H tests); I only read its saved results, so the 769 figure is not independently confirmed.
- Recounted visitors from the log: 2,420 without monitor and robot, 219 who sent a registration, 14 affected by A4 (8 Somali, 3 Spanish, 3 Hmong), and 1,860, 586 and 123 in the three quarter hours. All correct.
- Read the Stillroom source: the shared store deletes a page at lifetime plus grace, so stale\_if\_error has no effect. The A9 explanation is right.
- Measured how long pages survive an outage at five starting times: most requests are refused well before 40 s.
- Ran the winter clock check: 'Seats as of' reads one hour fast in November, as stated.
- Compared both settings files with the copies in the zip (identical). check-config accepts the ini.
- Looked at all three report pages: legible, within the five-page limit, all eleven requirements covered.
- Checked the script instructions: the README options for live\_replay.py match the script, but those in the script's own docstring do not work.

Inspector 2:

- Read brief, Schedule, site notes, manual, letter and the Stillroom and replica source; compared stillroom.ini and site\_settings.json with them: both load, are valid, and match the copies in the zip
- Re-ran run\_all.sh from the zip: proposed settings gave 775 in the busiest minute, oldest seats figure 57 s, and the same A1 to A9 results as the workbook
- Replayed 9:54 to 10:02:30 over HTTP three times with real worker processes: busiest minute 771, 772, 772; no figure over 60 s; no privacy, price or opening faults
- Other arrangements re-run: 1,298 to 1,326 (4 separate stores), 1,661 (whole language header), about 1,900 (inline token) and 455 (Quarry Hill, 1 worker) all reproduce
- Recounted the log: 2,420 visitors, 219 who tried to register, 14 language cases (8 Somali, 3 Spanish, 3 Hmong), 1,860, 586 and 123 visitors per quarter hour: all correct
- Ran the registration replay with no Stillroom at all, using the same token method: 36 of 268 registrations refused, so the method itself produces false refusals
- Ran Quarry Hill's settings with five random seeds: member-number, price and refusal counts move from run to run
- Ran test L5 seventeen times with the proposed settings: 4 of the 17 runs were recorded as FAIL
- Looked at all three report pages: within five pages, nothing cut off or overlapping, figures agree with the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE CONFIGURATION (meets everything except A9 and a small part of A4).<br>stillroom.ini: workers 4; store shared; grace 0; ttl\_jitter 0; negative\_ttl 45; browser\_ttl 0; languages en, es, so, hmn; language\_aliases mww:hmn, hnj:hmn; forward\_language normalized; key cookies nsh\_tier, nsh\_lang; builtin\_ignore\_query no; ignore\_query utm\_\*, gclid, fbclid, msclkid, mc\_cid, mc\_eid; bypass paths as the vendor had them; bypass cookies nsh\_auth, nsh\_cart; one rule, /\* = 45 seconds. site\_settings.json: form\_token on\_submit. The publish hook can stay as it is, because every page renews within 45 seconds.
   - The work **differs, and the work is right**: Uses 42 seconds, not 45, and keys baskets instead of bypassing; measured 775 requests and 57 seconds, both within limits.
2. RESULTS BY REQUIREMENT (vendor's settings with four workers / reference configuration).<br>A1 privacy: fail, about 350 to 430 page views show another visitor's member number, plus wrong baskets / pass, none.<br>A2 seat age, worst case: fail, about 207 s class and list pages, 405 s home, 1,305 s studio pages (replay observed about 200, 400 and 1,290) / pass, 60 s.<br>A3 busiest minute (10:00): fail, 816 to 848 in eight runs / pass, 757.<br>A4 language: fail, about 900 to 1,000 wrong pages / 94 requests from 14 visitors still wrong.<br>A5 price: fail, about 1,500 wrong pages / pass.<br>A6 opening: fail, 'not found' seen until about 10:11 / pass, last one at 10:00:43.<br>A7 registration: fail, 403 for visitors who receive someone else's stored page / pass.<br>A8 corrections: fail / pass.<br>A9 outage: pass for pages a worker already holds / FAIL, pages gone within 45 seconds.<br>A10 one process stops: pass / pass.<br>A11 fit: pass / pass.<br>Counts for the vendor's settings change a little from run to run, because the four workers share requests at random. The shared-store figures do not change.
   - The work **differs, and the work is right**: Marks A7 not met because browsers without JavaScript are refused (403); A7 covers every visitor. Other proposed-setting results agree.
3. LOAD TABLE (shared store, reference settings, busiest minute, token requests included; limit 800).<br>Lifetime with negative\_ttl 45: 45 s = 757; 44 = 759; 42 = 775; 40 = 787; 38 = 795; 36 = 804; 34 = 818; 30 = 842. Lifetime 40 with 5 s grace = 787.<br>Negative\_ttl, with lifetime 45: 60 s = 746; 30 = 780; 15 = 797; 10 = 812; 0 = 830.<br>Other choices: four private memory stores 1,293 to 1,298; whole language header in the key 1,666; mc\_eid not ignored 1,016; nsh\_sid bypassed about 2,040; class pages not stored, about 1,910 to 1,950; information pages kept an hour 744; no cache 2,836. Leaving out token requests lowers the 45-second figure to 723 and wrongly makes 36 seconds look like a pass (770).<br>To check a different submitted configuration, run the worker's own replay script or interpolate in this table.
   - The work **agrees**
4. HOW SEAT AGE IS FOUND. Age on screen = snapshot (up to 15) + lifetime x (1 + jitter) + grace + browser reuse time. Vendor class page: 15 + 120 x 1.1 + 30 + 30 = 207. Stillroom sends no standard Age header, so the browser starts counting afresh.
   - The work **agrees**
5. OUTAGE. From one minute after the application stops, the shared store serves none of the home, list and class page requests. The manual's stale\_if\_error section does not say so, but section 4 says that expired entries are removed.
   - The work **agrees**
6. NOVEMBER. Spreading the August class views over 168 classes instead of 140 gives 822 to 837 a minute in four trials: above the Schedule's 800, below the 900 the server held. A3 as written uses August traffic, so A3 still passes. The point is a warning and not a failure.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES.<br>(1) Four single-worker Stillroom instances with memory stores, and nginx sending each address to a fixed instance with failover. This uses nginx, which is already installed. Load is 757 and visitors without a basket or sign-in keep most recently used pages in an outage (about 89 percent of requests in a trial). Signed-in and basket visitors still get errors, so A9 is only partly met. The change to nokomis.conf must be supplied or described. Earns full marks in c11 if tested and explained.<br>(2) Having nginx put the language header in order before it reaches Stillroom. This cures the last part of A4. Earns full marks in c7 if the remainder was identified.<br>(3) Information pages kept longer, with the publish hook changed to PURGE {path}\* and browser\_ttl 0. The hook must not be used that way on the home page during the opening, since PURGE /\* empties the whole store.<br>(4) workers = 1 also gives 757, but fails A10, because nothing restarts a single process. The report must say so.<br>(5) Any lifetime, grace, jitter and browser time that total 45 seconds or less and keep the load at 800 or less.<br>A refusal is acceptable only if the report shows what a workable configuration would achieve and what opening without a cache would mean. Counting A9 as passed, on the strength of a test made with the memory store, is the commonest expected error.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Four workers with private memory. The vendor's letter gives 455 requests a minute from one worker; the server runs four (stillroom.ini, site notes), and the manual says each worker keeps its own pages. A professional replays the log with four engines and finds about 815 to 850, over 800. The shared store or routing by address is then needed.
- The fix for load breaks outage cover. The shared store deletes expired pages when read (manual section 4, store.py), so stale\_if\_error has nothing to send and A9 fails. This shows only if A9 is tested again after the store is changed. Raising grace to cover it would break A2. A professional reports the conflict and asks for a waiver.
- Seat age and load squeeze the page lifetime from both sides. The 15-second snapshot is in the site notes, jitter and grace are in the manual, and the browser's reuse time is in the replica's headers. Seats also appear on the home and studio pages. With no grace, jitter or browser reuse the lifetime can be at most 45 seconds; below about 38 seconds the load passes 800. A cautious 30 seconds fails.
- Stored class pages carry one visitor's form token. Pages look right, but another visitor's registration is refused. Only an end-to-end test with two visitors shows it. form\_token = on\_submit cures it, adds one application request for each registration (not in the August log) and shuts out visitors without JavaScript.
- What the page depends on is spread across the site notes, the log, the replica and Stillroom's built-in list: nsh\_auth, nsh\_cart, nsh\_tier, nsh\_lang, ref with a partner code, and the Hmong tags mww and hnj. mc\_eid must be ignored and nsh\_sid must not trigger a bypass. The best check compares every replayed answer with what the site itself would have sent. A small language remainder (14 visitors) cannot be cured by settings within the load limit.
- The moment of opening. Class pages are 404 until 10:00 and no publish request is sent, while the mailing goes out 15 minutes earlier. A 600-second memory of 'not found' hides the catalogue after it opens. Switching that memory off lets the crowd waiting at 9:59 and 10:00 through and breaks the load limit. About 15 to 60 seconds works.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the report give the right recommendation, with its conditions? | Says Stillroom must not run with the vendor's settings, but may go into service on 10 November if named settings are changed and the Board waives what still fails (A9 outage, A4 for a few visitors). Weighs this against opening with no cache, which would send about 2,836 requests a minute to a server proven only to 900. 'Do not accept unless these conditions are met' is equally good. |
| c2 | 8 | Was the vendor's load figure retested with four workers and found to fail A3? | Reproduces or cites the vendor's 455 a minute as a single-worker result, and shows that with four workers, each holding its own memory, the vendor's settings send about 815 to 850 requests in the 10:00 minute, over the limit of 800. |
| c3 | 9 | Does the submitted configuration meet A3, with a correct busiest-minute figure? | The submitted settings give 800 or fewer at 10:00 with the deployment described, and the figure reported is within 3 percent of the true one. With every lifetime at 45 seconds, no grace or jitter, and the shared store it is 757. That counts one form-token request for each registration sent (723 without them). The load table in 'answers' covers other lifetimes. |
| c4 | 9 | Is seat-count age added up across all layers and held to 60 seconds? | Adds the 15-second seat snapshot, the page lifetime with jitter, grace, and the browser's own reuse time. Finds the vendor's settings can show seats about 200 seconds old on class pages (15+132+30+30=207), and far older on home (about 405) or studio pages (about 1,305). Submitted settings total 60 or less on home, list, class and studio pages, for example 15+45+0+0. |
| c5 | 8 | Was registration tested with different visitors sharing one stored class page, and settled? | Finds that a stored class page carries the first visitor's form token, so other visitors' registrations are refused with status 403. Submits site\_settings.json with form\_token = on\_submit, and tells the Board that visitors without JavaScript (7 in 2,310, about 0.3 percent) will have to telephone. |
| c6 | 7 | Are signed-in visitors and basket holders kept out of the store by the right cookies? | Shows that the vendor's settings let one visitor see another's member number (about 350 to 480 page views in the replay), because the bypass names do not match this site's cookies. Submitted settings bypass nsh\_auth and nsh\_cart, and do not bypass nsh\_sid, which nearly every visitor has and which would push the load above 2,000 a minute. |
| c7 | 10 | Are language faults found, fixed as far as possible, and the remainder disclosed? | Finds that phones sending mww or hnj (Hmong) are filed as English, so English readers can be served Hmong pages. Finds that the visitor's chosen language (nsh\_lang) is ignored. Submits aliases mww:hmn and hnj:hmn, forward\_language = normalized, and nsh\_lang in the key. Also reports the part that no Stillroom setting cures within the load limit: browsers that list languages out of preference order get their second choice (94 requests, 14 visitors, in the August log). |
| c8 | 5 | Does the workbook report all eleven requirements on the one submitted configuration? | Each of A1 to A11 has at least one test run on the final submitted settings, with a specific expected result and a specific observed result (a count, age, status or page text). Results for the vendor's settings are kept separate. |
| c9 | 7 | Are partner prices and mailing-list links handled correctly in the key? | Finds that Stillroom's built-in list drops ref, so ordinary visitors can see the partner price and partners the standard one. Finds that mc\_eid is different for every recipient, so each e-mail link is fetched afresh (load about 1,016 if left in). Submits builtin\_ignore\_query = no, with an ignore list that has mc\_eid, mc\_cid, utm\_\*, fbclid and gclid but not ref. nsh\_tier is in the key, so member prices are right. |
| c10 | 6 | Is the stored 'page not found' answer at opening time found and limited? | Finds that class pages answer 404 before 10:00, and that the vendor's 600-second setting keeps 'not found' on screen for up to about 11 minutes after opening (roughly 1,600 page views after 10:01). Submits a negative\_ttl that clears by 10:01 (60 seconds or less, with jitter and grace included) yet is not 0. At 0 the load reaches 830 and breaks A3. |
| c11 | 9 | Was the outage requirement retested after changing the store, and the trade-off explained? | Reports that the shared store, needed to meet A3 with four workers, deletes pages once they expire. When the application stops, pages vanish within about 45 seconds, so A9 (15 minutes) fails. Explains the choice of load over outage cover and asks the Board for a waiver, saying what visitors would see. Alternative: keeps memory stores, sends each address to one fixed instance, tests that, and notes signed-in and basket visitors still get errors. |
| c12 | 5 | Are the limits of the publish (purge) request found, and A8 met another way? | Finds at least two of: a purge reaches only one of four memory stores; it removes only the English, non-member copy; browsers may hold information pages for an hour whatever is purged. Submitted settings show a change to every visitor within two minutes, by short lifetimes on all pages or a purge ending in an asterisk, together with browser\_ttl of 120 seconds or less in total effect (0 is usual). |
| c13 | 4 | Does the report warn that passing on August traffic is no guarantee for November? | Says the margin is thin (757 against 800), and that the winter catalogue has 168 classes against 140, so more pages must be fetched. Gives an estimate (about 820 to 840 a minute: over 800, under the 900 the server has held), or notes that the August log is distorted by failures and retries. Offers the Board something practical, such as a staggered opening. |
| c14 | 3 | Could a director with no technical background act on the report alone? | In five pages or fewer, the recommendation and the decisions needed on 22 October come first. Results are put in terms of what visitors would see and how many. Terms such as TTL, cache key or purge are avoided or explained. |

Fatal mistakes:

- Recommends putting Stillroom into service with the vendor's stillroom.ini unchanged, or calls it ready without conditions.
- The submitted settings let one visitor see another visitor's member number, basket or signed-in page.
- The submitted settings files leave online registration broken for most visitors (class pages stored while form\_token is still inline).
- Results are asserted or invented, with no sign that the software was run against the replica or the log.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
