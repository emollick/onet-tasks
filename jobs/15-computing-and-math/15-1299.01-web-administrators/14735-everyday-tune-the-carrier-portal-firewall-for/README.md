# Tune the carrier portal firewall for blocking

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14735

> **O\*NET task:** Implement Web site security measures, such as firewalls or message encryption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use two weeks of pilot logs to tune a trucking portal's web application firewall, switch it to blocking, and register every exclusion for security approval. |
|:---|:---|
| Employer (invented) | Cabrillo Gateway Logistics, Los Angeles, CA |
| To hand over | Four firewall configuration files and an Excel exclusion register |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Montgomery, Manager, Web Platform <smontgomery@cabrillogateway.com>  
> **To:** William Mendez <wmendez@cabrillogateway.com>  
> **Cc:** Jacob Henderson <jhenderson@cabrillogateway.com>  
> **Date:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** DrayLink WAF: tune and switch to blocking, WEB-3127
>
> William,
>
> DrayLink's firewall goes from detection to blocking on Thursday, December 17, at 10:00 PM. The remaining carriers come on January 4, and nothing changes in between because of the holiday freeze. It has to be right the first time.
>
> Two weeks of pilot logs are attached, November 30 through December 13. Tune the rule set so that no legitimate pilot request would have been blocked at the settings SEC-STD-031 requires for DrayLink, and the hostile traffic still would have been. Follow the standard to the letter. Jacqueline Fernandez approves line by line and will send back anything broader than it needs to be.
>
> Send me:
>
> 1. The four configuration files, complete and ready to copy to both proxies, under their current names: `crs-setup.conf`, `REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf`, `RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf` and `draylink.conf`.
> 2. The exclusion register from section 6 of the standard, as an Excel workbook, `DrayLink_WAF_exclusion_register.xlsx`. The counts must come from the logs.
>
> About the files:
>
> - The error log has every rule hit. The access log has only the requests that scored above zero, with the score by paranoia level at the end of each line. The unique ID ties the two together.
> - Jacob thinned the F5 health checks to one every six hours per unit. Nothing else was cut.
> - Jacob's workbook lists every endpoint, what each field holds and who calls the site.
> - The two exclusion files were carried over from staging. Check what is already in them against the standard as well.
>
> Use WEB-3127 as the ticket. I need everything by 5:00 PM tomorrow so that Jacqueline has all of Wednesday.
>
> Stephanie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DrayLink\_endpoints\_and\_fields\_b3.11.xlsx](inputs/DrayLink_endpoints_and_fields_b3.11.xlsx) · Excel workbook, 11 KB
- [REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf](inputs/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf) · CONF file, 1 KB
- [RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf](inputs/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf) · CONF file, 1 KB
- [SEC-STD-031\_WAF\_Standard\_v2.3.docx](inputs/SEC-STD-031_WAF_Standard_v2.3.docx) · Word document, 40 KB
- [crs-setup.conf](inputs/crs-setup.conf) · CONF file, 5 KB
- [draylink.conf](inputs/draylink.conf) · CONF file, 3 KB
- [draylink\_access\_flagged\_20261130-20261213.log](inputs/draylink_access_flagged_20261130-20261213.log) · log, 259 KB
- [draylink\_error\_waf\_20261130-20261213.log](inputs/draylink_error_waf_20261130-20261213.log) · log, 1.4 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [crs-setup.conf](output/crs-setup.conf) · CONF file, 6 KB
- [draylink.conf](output/draylink.conf) · CONF file, 3 KB
- [DrayLink\_WAF\_exclusion\_register.xlsx](output/DrayLink_WAF_exclusion_register.xlsx) · Excel workbook, 13 KB
- [REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf](output/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf) · CONF file, 6 KB
- [RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf](output/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf) · CONF file, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The four configuration files and the exclusion register are ready for Jacqueline. At the settings SEC-STD-031 requires for DrayLink (blocking level 2, threshold 5), no legitimate pilot request would be blocked, and all the hostile ones still would be.
>
> | Flagged requests, Nov 30 to Dec 13 | Total | Reach 5 before tuning | Reach 5 after tuning |
> |---|---|---|---|
> | Legitimate | 867 | 851 | 0 (highest is 3) |
> | Hostile | 66 | 66 | 66 |
> | Information Security scanner | 33 | 33 | 33 |
>
> **What changed**
> - **Engine and level:** the engine is On and the blocking level goes from 1 to 2. Thresholds are unchanged.
> - **CRS settings:** PUT, DELETE and `application/edi-x12` are now allowed.
> - **Exclusions:** there are twelve new ones. Each excluded rule would have blocked at least one legitimate request on its own. Rules that fired without reaching 5 stay in place.
> - **Removed from the staging files:** I took out the engine-off rule for `/tms-legacy/` and the `comment_html` exclusion. Those pages left the application in build 3.9. EXC-DL-001 meets the standard and stays.
>
> **Before Thursday, 10:00 PM**
> 1. **Check the upload limit.** `SecRequestBodyLimit` is in `mod_security.conf`, which I did not have. The usual default is 12.5 MB, and DrayLink accepts files up to 15 MB. DetectionOnly does not enforce the limit, but blocking does, so a low value would start rejecting large uploads.
> 2. **Run `httpd -t` on both proxies.** I replayed the pilot requests against these exclusions in a ModSecurity 3 test setup with stand-in CRS rules. I had no httpd with ModSecurity 2.9 and CRS 4.10.
> 3. **Test a track search** such as `TEMU1234567 (PO #4410000) x`, and confirm 942440 does not fire. The log is inconsistent on EXC-DL-001: it worked for six legitimate searches, yet 942440 was logged for five sqlmap requests to the same field.
>
> **For you and Jacqueline to decide**
> - **Should 942131 also come off `notes` on the booking paths?** It misread "temp > 39F" on claims, so I excluded it there only. The same text in a booking note would be blocked, but the pilot has no such case, so the standard gives no basis for a wider exclusion. The freeze means it could not be fixed before January 4.
> - **Should your score-logging rule, 90101 in `draylink.conf`, be renumbered?** Section 5.2 gives DrayLink 14200 to 14299. I left it because it is not an exclusion.
>
> The register also lists three settings that differ from the CRS default but are not false positives: the two paranoia levels and the reporting level. The health check count of 112 comes from Jacob's thinned log.
>
> William
>
> Files are in output/:
> - crs-setup.conf
> - REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
> - RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf
> - draylink.conf
> - DrayLink_WAF_exclusion_register.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Replaying the two weeks of logs against the new settings, every legitimate request gets through and every hostile one is still blocked. The exceptions are as narrow as the standard demands, and the register matches the files and logs.
- **Nothing** (counts). Replaying the pilot logs against the new settings leaves every legitimate request below the blocking score and every hostile one blocked. The exceptions are narrow, follow the standard, and the register's counts match the logs.
- **Nothing**. I replayed both logs against the new settings: no legitimate request reaches the blocking score and every hostile one still does. The register's counts match the logs, and the exclusions are as narrow as the standard requires.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The firewall files and register are ready to use. Replayed against the two weeks of logs, no legitimate request is blocked and all 99 hostile or scanner requests still are. Exclusions are as narrow as the standard requires, and the register's counts match the logs.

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
| What it does best | Every exclusion is as narrow as the standard allows, and replaying the logs leaves no legitimate request blocked and every attack still blocked. | Replaying the logs against its rules leaves every legitimate request at 3 or below and every hostile one at 5 or above, with narrow exclusions. | Every exclusion is as narrow as the standard allows, and replaying the logs blocks no legitimate request while still blocking all hostile ones. |
| What holds it back | Some register cells are dense, with per-rule counts buried in long explanations, and no short cover note sums up the result for the manager. | The register is dense, with long wrapped text and request IDs running into the next column, so line-by-line review is slower than it could be. | No short cover note flags points such as the security scanner now being blocked, and long example IDs run tight in their register column. |
| Why this grade | I recounted the logs and the register's figures matched. The files are ready to copy, stale staging entries are gone, harmless alerts are left alone, and the approver can check each line. Most professionals would slip somewhere here. | The firewall files do exactly what was asked: no genuine user blocked, all attacks still stopped, nothing loosened more than the standard allows. The register's counts match the logs. Most professionals would slip somewhere here. | I replayed two weeks of logs against these settings. No genuine user would be blocked, all 99 attack and scanner requests still would be, and the register's counts match. Most professionals would miss a rule or go too broad. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the settings against the logs: no genuine visitor would be blocked, and every attack still would be. Exceptions are narrow and documented as the standard requires. The one wrong sentence in the message changes nothing.
- **Nothing** (counts). Replaying the logs confirms no legitimate request would be blocked and every hostile one still would. The register's counts match, and the exclusions are narrow and follow the standard. The message's one loose sentence changes nothing.
- **Nothing**. Checked against the logs, the settings let every genuine pilot request through and still block every attack. The exclusions stay narrow, as the standard requires, and the register's counts match. The one misstatement in the message changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says every excluded rule would have blocked a legitimate request on its own. The missing-browser-name rule on the health check scores only 2 of the 5 points needed, and blocks only together with a second rule. The register explains this correctly. *(fact or figure)*

The verdict: The firewall files and register are sound: replaying the logs, no legitimate request would be blocked, every hostile one still would be, and the counts match. The only fault is one overstated sentence in the cover message about the health check exclusion.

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
| What it does best | Every exclusion is as narrow as the standard demands, and the counts match the logs exactly when recomputed. | Every exclusion is as narrow as the standard allows, and the logs confirm it clears all legitimate traffic while still blocking every hostile request. | Every exclusion is as narrow as the standard allows, with log-based counts, so legitimate pilot traffic passes and all hostile requests stay blocked. |
| What holds it back | The cover message slightly overstates that every excluded rule blocked on its own; the health-check rule only blocks in combination. | The cover message overstates one point, saying every excluded rule would block on its own, which is untrue for the health check rule. | The message slightly overstates that each excluded rule would block on its own, and the register's dense small columns are tight to read. |
| Why this grade | Recounting the logs confirmed that no legitimate request would be blocked and all hostile ones would. The exclusions follow the standard closely, stale entries are gone, and it warns about an upload limit that could cause trouble after launch. | I recounted from the logs: no legitimate request would be blocked and all 99 attack or scanner requests still would be. The files follow the standard closely, and the message flags real go-live risks many would miss. | The files are ready to install, follow the security standard closely and remove outdated staging entries. The message also warns about upload limits, untested software versions and a likely future false alarm. Most professionals would miss some of this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every request's score from the error log and matched it to the access log by unique ID: all 966 agree.
- Applied the submitted exclusions and settings to the logs at blocking PL2, threshold 5. Legitimate: 867 total, 851 reach 5 before and 0 after, highest 3. Hostile: 66 of 66 still reach 5. Scanner: 33 of 33 still reach 5. This matches the message.
- Recounted every register row (EXC-DL-002 to 016, with the per-rule, per-path and per-partner splits I checked): all match the logs.
- Looked up every example unique\_id: each exists, is legitimate and shows the stated pattern.
- Recounted the 'Left in place' sheet (requests, rule IDs, highest and lowest scores, dates, the 949110 split of 97 and 270): all match.
- Loaded crs-setup.conf and both exclusion files in Apache with mod\_security 2.9.7 and the real CRS 4.10.0: syntax OK.
- Replayed the pilot requests, rebuilt from the log data, through that setup. No excluded rule fired on its excluded field for any legitimate request, and every hostile and scanner request got 403. Other CRS rules that are not in the supplied pilot log fired on some rebuilt legitimate requests. I treat that as a limit of the supplied log and of my rebuild, not a fault in the work.
- Checked the files against SEC-STD-031 sections 2 to 6: tier 2 settings, narrow scope, health monitor limited by path and source, notes on four paths, retired /tms-legacy/ and comment\_html entries removed, ID block, comments, register columns and review dates. No breach found.
- Compared draylink.conf and crs-setup.conf with the inputs: only the intended changes were made.
- Viewed all three register page images: readable and consistent with the workbook.

Inspector 2:

- Rebuilt all 966 flagged requests from the two logs: the rule hits add up to the logged paranoia-level scores on every request. 867 are legitimate, 66 hostile and 33 scanner, as the message says.
- Applied the submitted exclusions and settings to every logged hit: legitimate requests at 5 or more fall from 851 to 0 (highest 3). All 66 hostile and 33 scanner requests stay at 5 or more.
- Recounted every figure in the Exclusions sheet, including the splits by rule, path and partner: all match the logs. Each example unique\_id exists and belongs to the right path and field.
- Recounted the Left in place sheet (rule IDs, request counts, highest and lowest scores, dates, the 367 hits of 949110): all match.
- Loaded the submitted crs-setup, REQUEST-900 and RESPONSE-999 files in Apache 2.4 with ModSecurity 2.9.7 and CRS 4.10 rules: syntax OK. None of the excluded rules fired at its excluded place. All 99 hostile and scanner requests got 403.
- In that same replay 107 legitimate requests were blocked by other CRS rules (such as 942150, 942210, 932236) that appear nowhere in the pilot log. The brief says the log holds every hit, so I treat this as a difference between the supplied log and the rule package I used, not an error in the work.
- Checked each exclusion against SEC-STD-031 sections 4 and 5 (one field on one path, the three-path rule for notes, path plus source for the health check, ID block, comment headers, retired ID): all conform.
- Compared the four files with the inputs: engine On, blocking level 2, thresholds 5 and 4 unchanged, PUT, DELETE and application/edi-x12 added, both tms-legacy entries removed, nothing else altered.
- Looked at the three register page images: all text is readable and the required columns are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Settings: SEC-STD-031 puts DrayLink in tier 2, so crs-setup.conf goes to blocking paranoia level 2 (from 1), detection stays 2, thresholds stay 5 inbound and 4 outbound, and SecRuleEngine in draylink.conf changes from DetectionOnly to On.
   - The work **agrees**
2. Baseline: the access log has 966 scored requests, 867 legitimate and 99 hostile or scan (66 from eight outside addresses, 33 from the InfoSec scanner 10.60.14.21). At PL2 and threshold 5, 851 legitimate requests would have been blocked (270 at PL1 only). The other 16 scored 3 from 942430 alone: 10 on notes, 6 on refs.
   - The work **agrees**
3. Fixed by settings, not exclusions: 911100 hit 129 API requests (96 PUT, 33 DELETE), so allowed\_methods adds PUT and DELETE only, not PATCH. 920420 hit 107 EDI posts, so allowed\_request\_content\_type adds |application/edi-x12| in lower case.
   - The work **agrees**
4. Path and field exclusions in the 900 file: /auth/callback iss 931130 (246 requests), code 942440 (4), state 942440 (3); /reports/run and /reports/saved filter 942120 and 942131 (39 + 9); /dispatch/messages message 942440 (35) and 942131 (12); /claims/new notes 942131 (5); /api/v2/webhooks callback\_url 931130 (7); /documents/upload document 920120 and 920121 (23).
   - The work **agrees**
5. Advisory editor, POST /admin/advisories/{id}, body\_html, 17 requests: 941320 and 942131 (17 each), 941100, 941150 and 941160 (11 each), 942440 (3). Removal is by ID, not by tag. 942430 can stay because it leaves a score of 3.
   - The work **agrees**
6. notes is on four paths (/appointments/new, /claims/new, /api/v2/appointments, /api/v2/appointments/{id}), so 942440 (103 requests) and 942410 (57) may be removed from ARGS:notes for the whole site with SecRuleUpdateTargetById in the 999 file. 942131 on notes is seen on /claims/new only, so it stays limited to that path.
   - The work **agrees**
7. F5 health check: /healthz scores 3 (920350) + 2 (920320) = 5 on all 112 logged probes, so blocking would take the site out of the pool. Removing either rule is enough, limited to /healthz and 10.44.8.4 and 10.44.8.5 together. 942430 needs no exclusion anywhere.
   - The work **agrees**
8. Carried-over entries: keep 14200 (942440 on refs at /track/search). Remove 14201 (engine off for /tms-legacy/) and the 941100 comment\_html line, since those pages were retired October 30. IDs 14200 and 14201 are not reused. With all of this applied, the highest legitimate score is 3 and all 99 hostile or scan requests still score 5 or more.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
