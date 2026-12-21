# Write the online hold request specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14722

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full technical specification for a prop rental house's new online hold request feature, so an outside developer can build it. |
|:---|:---|
| Employer (invented) | Halloran Prop House, New York, NY |
| To hand over | Website feature specification, Word document |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **30 minutes**, so 97.6% of a person's time is saved (three judges: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket WEB-412: Write the spec for online hold requests**
>
> | | |
> |---|---|
> | Opened | Mon Jan 12, 2026, 9:20 AM |
> | From | Carolyn Cox, Operations, Halloran Prop House |
> | Assigned to | Reggie Lewis, Web |
> | Priority | High |
> | Due | Wed Jan 21, 2026 |
>
> Reggie,
>
> Graciela signed off on online hold requests Friday. Please write the spec. It will be SPEC-021.
>
> It's for Terry Thompson. He builds from it starting February 2, offsite, with no access to the desk's notes. Everything he needs has to be in the document. Mei and I will also read it to check the rules are right, and Thuy will use it to set up the server.
>
> Use the same layout as SPEC-018. Cover what the feature does, the pages, the data we store, how the site talks to StockLine and back, and the software and servers it runs on. Use Thuy's January inventory for versions. SPEC-018 is from June.
>
> The rules are settled in Mei's notes, so don't reopen them. Where the notes leave a technical choice, make it and write it down. Work through Mei's five date cases.
>
> For the size figures in section 9, use the Q4 hold log: how many holds, the busiest day, how long the lists get, and what share came by phone and email.
>
> Send me one Word file, SPEC-021_online_hold_requests.docx, version 1.0, ready to pass to Terry.
>
> Carolyn
>
> **Attached**
>
> - hold_requests_decisions_2026-01-08.docx (Mei's notes, approved)
> - hold_request_screens.pdf (Mei's screens)
> - SPEC-018_catalog_search.docx (layout to follow)
> - stockline_api_v2.yaml (StockLine's API description)
> - web_server_inventory_2026-01-09.txt (Thuy)
> - hold_log_2025_Q4.xlsx (hold desk log)

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SPEC-018\_catalog\_search.docx](inputs/SPEC-018_catalog_search.docx) · Word document, 42 KB
- [hold\_log\_2025\_Q4.xlsx](inputs/hold_log_2025_Q4.xlsx) · Excel workbook, 45 KB
- [hold\_request\_screens.pdf](inputs/hold_request_screens.pdf) · PDF, 13 KB
- [hold\_requests\_decisions\_2026-01-08.docx](inputs/hold_requests_decisions_2026-01-08.docx) · Word document, 40 KB
- [stockline\_api\_v2.yaml](inputs/stockline_api_v2.yaml) · YAML, 16 KB
- [web\_server\_inventory\_2026-01-09.txt](inputs/web_server_inventory_2026-01-09.txt) · text, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SPEC-021\_online\_hold\_requests.docx](output/SPEC-021_online_hold_requests.docx) · Word document, 1.1 MB

SPEC-021\_online\_hold\_requests.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SPEC-021_online_hold_requests.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SPEC-021_online_hold_requests.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> SPEC-021 is ready for your approval. It's version 1.0, 24 pages, in the SPEC-018 layout with Mei's screens included. I dated it January 21 and left the status as "for C. Cox to approve". Once you approve it, it can go to Terry.
>
> **Mei's five cases** (New York time; working in 3.3)
>
> | Case | Deadline | "Ends today" email | Estimate |
> |---|---|---|---|
> | A | Thu May 28, 5:00 PM | Thu May 28, 9:00 AM | \$1,260.00 |
> | B | Thu Jul 16, 5:00 PM | Thu Jul 16, 9:00 AM | \$365.00 |
> | C | Tue Apr 7, 5:00 PM | Tue Apr 7, 9:00 AM | \$1,022.00 |
> | D, second hold | Fri Jun 26, 5:00 PM | None | \$900.00 |
> | D, moved up | Wed Jun 24, 5:00 PM | Wed Jun 24, 9:00 AM | \$900.00 |
> | E | Tue Dec 29, 5:00 PM | Tue Dec 29, 9:00 AM | \$5,175.00 |
>
> In case D, moving up to first brings the deadline two days earlier. That follows from the rules, but customers may ask the desk about it.
>
> **Q4 hold log:**
> - **Holds:** there were 659, and the busiest day was Monday, November 3, with 23.
> - **List length:** the middle value is 7 lines and the longest is 87, so the 100-line limit covers every hold in the log.
> - **How they came in:** 84.2% came by phone and email (45.1% phone, 39.1% email).
>
> **For you and Mei:** please read the starred rows in 7.4. The notes were silent on these, so I chose, and customers or the desk will notice them. For example, a same-day return is allowed and charged as one week, and the 180-day limit counts from the day a request counts as sent.
>
> **For Mei:** please enter the 2027 closed days in StockLine by May 15. The list stops at January 1, 2027. From late May, customers can pick return dates beyond that, and the site would accept days we are closed.
>
> **For Thuy:** her setup list is in 7.2. I suggested February 13 for staging and March 20 for live. Three items matter most:
> - StockLine has to widen our access, which is read-only today.
> - StockLine's messages can't reach staging until one path is opened.
> - The site certificate in her inventory expires March 28, four days after launch, so she should check that it renewed.
>
> **For the desk trial:** StockLine's test system wipes itself every Sunday. Holds made in the first week will be gone on Monday, March 9.
>
> The file is output/SPEC-021_online_hold_requests.docx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 25 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The rules, worked dates, prices and server details are sound and complete enough to build from. Two instructions for rare failures are wrong, though, and followed literally could show false errors, duplicate a hold or cancel a customer's hold.
  - Correct the instructions for a hold still being sent, so the page's repeat question keeps the original reference and skips the one-use bot check. (15 minutes)
  - Tell the builder to fetch the current hold from the rental system before cancelling an unclear one, so a hold the desk has changed is never cancelled. (10 minutes)
- **25 minutes** (counts). The spec is complete, and its rules, date cases and server details are sound. But Terry builds offsite exactly from this text, and two rare-case instructions would give customers false errors or cancel holds the desk had changed.
  - Correct the repeat-after-3-seconds rule so the page reuses the original request reference and is not stopped by the one-use bot check. (15 minutes)
  - Make the site fetch the hold's current state from StockLine before cancelling an unclear one, so a hold the desk has changed is never released. (10 minutes)
- **30 minutes**. The rules, five date cases, server setup and tests are sound and complete. But the builder works only from this document, and two recovery steps, built as written, could duplicate a hold or cancel one the desk extended.
  - Correct the repeat after a "still sending" reply so it keeps the original reference and skips the one-use bot check, preventing false errors or duplicate holds. (20 minutes)
  - Make the site fetch the current hold from the rental system before cancelling an unclear one, so holds the desk has changed are not cancelled. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When a hold is still being sent, the page is told to ask again after 3 seconds. As written, that repeat either fails the one-use bot check or goes out as a new request, risking a false error or a second hold. It should reuse the original reference. *(does not work)*
2. Before cancelling an unclear hold, the site is meant to check whether the desk has changed it. It looks at StockLine's repeated first answer, which never shows later changes, so a hold the desk extended could be cancelled. It must fetch the current hold first. *(does not work)*

Slips that would do no harm:

1. The size table gives email's share of holds as 39.1%. The log shows 258 of 659, which rounds to 39.2%. The count and the combined phone and email share are right. *(fact or figure)*

The verdict: A thorough, buildable spec: the five date cases, prices, server versions and StockLine limits are right. Two recovery steps for interrupted or repeated sends fail as written and need fixing before the build, or customers could get duplicate or wrongly cancelled holds.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It gives an offsite builder every rule, data table, call, failure path and test needed, with all five date cases worked correctly. | Gives an offsite builder everything needed: correct date cases, full data and interface design, exact server changes, and a test for nearly every rule. | It gives an offsite builder everything needed: settled rules, five correct date cases, data tables, StockLine failure handling, server setup and testable acceptance checks. |
| What holds it back | Two rare recovery paths are wrong: the retry while a hold is still sending, and the check before cancelling an unclear hold. | The recovery logic for unclear sends has two flaws that could show a false error or cancel a hold the desk extended. | Two rare-case recovery steps are wrong: the "ask again" after a double click, and the check before cancelling a hold whose outcome is unclear. |
| Why this grade | The rules, dates, prices and server versions are right, and it foresees problems most specs would miss. Its two real errors sit in rare failure cases and need only short corrections. | All five date cases are right and the server, privacy and failure planning goes deeper than most specs. The two logic errors sit in rare timing situations and need short corrections, not a rewrite. | The rules, dates, prices and versions are right, and it foresees problems most specs would miss. Its two real errors sit in rare timeout situations and can be fixed with a few sentences before building. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The spec is complete, and its dates, prices and setup details hold up. But the offsite builder would follow two faulty recovery rules, which could confuse customers or cancel a hold staff are working on. Both are short fixes.
  - Rewrite the rule for a request still being sent, so the page keeps its reference and the site looks it up before repeating the bot check. (15 minutes)
  - Make the site fetch the hold's current state from the rental system before cancelling an unclear one, so it never releases a hold the desk has changed. (10 minutes)
- **30 minutes** (counts). The spec is complete, and its date cases, prices and setup are sound. But the offsite builder will follow it literally, and two rare-case rules could create duplicate holds or cancel one the desk is handling.
  - Rewrite the rule for re-asking about a request still being sent, so it keeps its reference number and is looked up before the bot check. (20 minutes)
  - Make the site fetch the hold's current state from StockLine before cancelling an unclear hold, so it never releases one the desk has already picked up. (10 minutes)
- **35 minutes**. The rules, date cases, data and server setup are thorough and right. But the builder works only from this document, and two rare-case instructions, followed as written, could duplicate a hold or cancel one the desk is handling.
  - Rewrite the retry rule so a request still being sent keeps its reference and is looked up before the bot check, not rejected or sent twice. (20 minutes)
  - Make the site fetch the current hold from StockLine before cancelling an unclear one, so it never releases a hold the desk has already picked up. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a request is still being sent, the page asks again after 3 seconds. The rules make that retry fail the one-use bot check or go out as a new request. It should keep its reference and be looked up before the bot check. *(does not work)*
2. Before cancelling an unclear hold, the site checks whether the desk has changed it, but it reads StockLine's repeated first answer, which never shows later changes. It should fetch the current hold first, or it may release one the desk has picked up. *(does not work)*

Slips that would do no harm:

1. The size table and the cover message say 39.1% of holds came by email. The log shows 258 of 659, which rounds to 39.2%. The count and the combined 84.2% are right. *(fact or figure)*

The verdict: A thorough, buildable spec: the five date cases, prices, server versions and StockLine limits are right. Two recovery rules, for a request still being sent and for an unanswered one, do not work as written and need fixing before the build.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | An offsite builder gets everything needed: numbered rules, five correctly worked date cases, data tables, StockLine calls, server setup and matching acceptance checks. | All five date cases are worked correctly, and it foresees traps such as Safari's 7-day storage limit, staging access and private links in logs. | It gives an offsite builder every rule, page, table, call, server setting and test, with all five date cases worked correctly. |
| What holds it back | Recovery after a lost or repeated Send has two logic faults, which could fail a retry or release a hold the desk has picked up. | The recovery rules for an unanswered or still-sending request have two logic faults, one of which could release a hold the desk has picked up. | Recovery steps for unclear or still-sending requests contain two logic errors that could duplicate a hold or release one the desk picked up. |
| Why this grade | It covers everything asked, gets Mei's five cases right and foresees problems most developers would miss. Its two real faults sit in rare failure situations that many specs would never address, and each is a short fix. | A builder could start from this alone: rules, pages, data, server setup and tests are all there and nearly all correct. The two faults sit in rare failure cases most specs would never cover, and are quickly fixed. | The builder could start from this document alone, and the business rules, dates and prices are right. Its two real errors sit in rare failure situations that most specs would barely cover, and each is a short fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked Mei's five date cases independently (deadlines, UTC times, 9:00 AM emails, weeks, estimates): all match 3.3 and the message
- Recounted the Q4 log: 659 holds, 23 on Mon Nov 3, median 7, max 87, 95% at 35 or fewer, 5 over 50 lines, phone 297, email 258, walk-in 104, 159 with second holds. All counts match; one percentage is rounded wrongly
- Checked versions, machines, cron times, certificate date and secrets in section 7 against the January 9 inventory: match
- Checked endpoints, scopes, limits, field lengths, enums, retries, signature and sandbox reset against stockline\_api\_v2.yaml: match
- Checked notes 1 to 24, the form fields, six emails, exclusions and closed days against the requirements: all covered
- Recalculated the JSON examples (44100/22050/66150 and 76650) and the screen 4 deadline: correct
- Checked the daylight-saving, Sunday sandbox wipe and 2027 closed-day reach statements: correct
- Traced the Send flow (6.2, 6.4, 6.5, 6.9) through normal, double-send, timeout and refusal paths: the 202 path contradicts other rules
- Rendered the Word file: 24 pages as claimed, 12 sections in the SPEC-018 layout, screens and diagram present, no overlaps seen

Inspector 2:

- Recalculated all five date cases (deadline, UTC value, ends-today email, weeks, estimate) from Mei's rules and closed days: all match the spec and the message
- Recalculated the Q4 log: 659 holds, 61 days, busiest day Nov 3 with 23, peak hour 7, median 7, mean 10.7, 95th percentile 35, max 87, 5 over 50 lines, phone 297, email 258, walk-in 104, 159 with second holds: all match
- Checked versions, servers, cron, nginx, certificate date and secrets against the January 9 inventory: all match
- Checked API calls, scopes, field lengths, enums, the 50-item limit, webhook headers and retry times against stockline\_api\_v2.yaml: all match except use of the Idempotency-Key replay (see mistakes)
- Checked all 24 decision notes, the form fields, six emails and out-of-scope list against the requirements: all are covered
- Checked the worked JSON examples (44100/22050/66150 and 76650, Mar 30 21:00Z), the clock-change test A-2 and the release weekdays: correct
- Traced the Send, retry and clean-up logic in 6.2, 6.4, 6.5 and 6.9 step by step: two faults found
- Rendered the Word file: 24 pages as the message says, SPEC-018's 12 sections in order, screens and diagram readable, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mei's five cases (third business day at 5:00 PM New York, capped at 5:00 PM on the last business day before pickup; estimate = week-one total x (1 + 0.5 x (weeks - 1)), weeks = days / 7 rounded up). A: Thu May 28, 2026 5 PM EDT = 2026-05-28T21:00:00Z, reminder May 28 9 AM, 2 weeks, \$1,260.00. B: counts as Mon Jul 13, so Thu Jul 16 5 PM = 2026-07-16T21:00:00Z, reminder Jul 16 9 AM, 1 week, \$365.00. C: capped by pickup, Tue Apr 7 5 PM = 2026-04-07T21:00:00Z, reminder Apr 7 9 AM, 3 weeks, \$1,022.00. D: before moving up Fri Jun 26 5 PM = 2026-06-26T21:00:00Z; after, Wed Jun 24 5 PM = 2026-06-24T21:00:00Z (Jun 19 closed), reminder Jun 24 9 AM, 7 weeks, \$900.00. E: Tue Dec 29, 2026 5 PM EST = 2026-12-29T22:00:00Z (Dec 24 and 25 closed), reminder Dec 29 9 AM, 8 weeks, \$5,175.00.
   - The work **agrees**
2. Volumes from the Q4 2025 log: 659 holds over 61 open days (about 10.8 a day; Oct 271, Nov 233, Dec 155); busiest day Mon Nov 3 with 23; lines per hold median 7, mean 10.7, 95th percentile 35, longest 87, five lists over 50 lines; phone 297 (45.1%), email 258 (39.2%), together 555 (84.2%), walk-in 104 (15.8%). 23 rentals ran longer than 8 weeks.
   - The work **differs, and the work is wrong**: Email share is given as 39.1%; 258 of 659 is 39.15%, so 39.2%. The other figures given match.
3. StockLine limits the build must respect: availability takes 50 items a call, so a 51 to 100 line pull list needs two calls; a hold takes 100 lines; 60 requests a minute with 429 and Retry-After; OAuth 2.0 client credentials tokens last 3,600 s; POST /holds needs a UUID Idempotency-Key kept 24 hours; a 409 means no hold was made and the customer goes back to the list with the new states.
   - The work **agrees**
4. State mapping: FREE = Available (position 1), PARTIAL = Only N available using qty\_free (blocks sending), HELD = On hold, second hold possible (position 2 if ticked), BLOCKED = Not available for these dates. Production types: Film FILM, TV TV, Commercial COMM, Theater THTR, Photo shoot PHOTO, Event EVENT, Student EDU. Field limits: name 80, company 80, email 120, phone 20, production 60, job number 30, notes 500.
   - The work **agrees**
5. When a second hold moves up, StockLine keeps the old expires\_at. On hold.promoted the site must work out the new deadline and PATCH /holds/{hold\_id}/lines/{line\_no}, then send the 'You moved up' email. Webhooks are checked with HMAC-SHA256 over '&lt;timestamp>.&lt;raw body>', answered with 2xx within 10 seconds, de-duplicated on event\_id and checked for staleness with hold.updated\_at.
   - The work **agrees**
6. Runs on: web01 DigitalOcean NYC3, 4 vCPU, 8 GB RAM, 160 GB SSD; staging 2 vCPU, 4 GB, 80 GB; Ubuntu 24.04.3 LTS, nginx 1.24.0, PHP-FPM 8.3.6, MariaDB 10.11.13, Redis 7.0.15, WordPress 6.9 (SPEC-018 says 6.8), hph-catalog 2.6.1, JavaScript ES2020 modules and Sass built with @wordpress/scripts 30 on Node 22; HTTPS with TLS 1.2 and 1.3; mail by Postmark SMTP on 587 with STARTTLS; WordPress scheduled events run every 5 minutes from cron.
   - The work **agrees**
7. Server changes that follow from the inventory: widen the StockLine scope from items:read to add holds:write and customers:write; add a webhook signing key to the secrets file for live and for staging; keep the private hold page (and any page with per-visitor content) out of the 10-minute nginx page cache; add a rate limit to the new public routes; let the StockLine sandbox webhook through staging's basic auth and office/VPN limit; keep the private link token out of the access log or otherwise protect it, since full URLs are logged for 14 days.
   - The work **agrees**
8. Scope and dates: out of scope are accounts, payment, insurance upload, delivery booking, editing a hold on the site and queuing requests while StockLine is down. Build starts Mon Feb 2, staging Mon Mar 2, desk trial through Fri Mar 13, live Tue Mar 24, 2026. One switch hides buttons and the pull list while existing hold links, webhooks and emails keep working. Site copy deleted 24 months after the return date; the link works until 30 days after it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
