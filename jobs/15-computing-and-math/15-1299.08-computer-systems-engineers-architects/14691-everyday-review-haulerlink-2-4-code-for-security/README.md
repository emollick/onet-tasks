# Review HaulerLink 2.4 code for security flaws

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14691

> **O\*NET task:** Perform security analyses of developed or packaged software components.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the source code and scanner results for a scale-ticket web portal, then write the security report that decides whether the release can go out. |
|:---|:---|
| Employer (invented) | Stonycreek Scale & Systems, Inc., Johnstown, PA |
| To hand over | Security review report (Word document) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **30 minutes**, so 96.7% of a person's time is saved (three judges: nothing, nothing, 15 minutes; three more on the confirmed mistake: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Gonzalez <jgonzalez@stonycreekscale.com>  
> **To:** Tiffany Romero <tromero@stonycreekscale.com>  
> **Cc:** Miguel Harvey <mharvey@stonycreekscale.com>  
> **Date:** Tuesday, October 13, 2026, 8:52 AM  
> **Subject:** HaulerLink 2.4 security review
>
> Hi Tiffany,
>
> Hope the long weekend was good! Ours was mostly gutters.
>
> HaulerLink 2.4.0-rc2 is ready for its security review and you're the lucky one, since Miguel wrote nearly all of it. Could you go through the code and write up the SEC-04 report? One Word document, laid out the way the standard says. I'd love it by end of day Thursday, because Scott wants to know by Friday whether the 10/22 release is on.
>
> Attached is everything: the five Python files (that's the whole API), Miguel's deployment notes, the Bandit scan he ran Friday, and SEC-04 itself in case yours is the old rev.
>
> Oh, the test server is in pieces until the rack move is finished, so plan on working from the code. Nobody expects you to have attacked a live copy.
>
> Miguel will be fixing straight from your report, so please give him the actual corrected lines for each thing and not just "validate input." He's the owner for all of it. He has Friday the 16th through Tuesday the 20th clear for fixes, and I'd want you to have Wednesday the 21st to look them over. If anything can wait until after the release, say so and give it a date. 2.4.1 is penciled in for November 12.
>
> Two things you can skip: Pamela is doing the library versions under SEC-05, and the agent software had its own review in the spring.
>
> The scan looked noisy to me, lots of SQL warnings, but I honestly can't tell which ones matter. That's why we have you!
>
> Thanks so much,  
> Julia
>
> Julia Gonzalez  
> Software Manager, Stonycreek Scale & Systems, Inc.  
> Johnstown, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HaulerLink\_2.4\_deployment\_notes.md](inputs/HaulerLink_2.4_deployment_notes.md) · text, 3 KB
- [SEC-04\_Software\_Security\_Review\_RevC.docx](inputs/SEC-04_Software_Security_Review_RevC.docx) · Word document, 39 KB
- [app.py](inputs/app.py) · Python code, 2 KB
- [auth.py](inputs/auth.py) · Python code, 7 KB
- [bandit\_haulerlink\_2.4.0-rc2.txt](inputs/bandit_haulerlink_2.4.0-rc2.txt) · text, 10 KB
- [db.py](inputs/db.py) · Python code, 3 KB
- [sync.py](inputs/sync.py) · Python code, 7 KB
- [tickets.py](inputs/tickets.py) · Python code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HaulerLink\_2.4.0-rc2\_SEC-04\_Security\_Review.docx](output/HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx) · Word document, 56 KB

HaulerLink\_2.4.0-rc2\_SEC-04\_Security\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> The SEC-04 report is done, and the decision is **Do not release** for 2.4.0-rc2. There are 13 findings: 2 Critical, 5 High, 2 Medium and 4 Low. The seven Critical and High ones must be fixed first.
>
> **For Scott on Friday:** 10/22 is possible but not confirmed. It holds if Miguel has all seven fixes in by Tuesday 10/20 and they pass review on Wednesday 10/21. Only the webhook fix is sizable. If it runs late, 2.4.0 can ship with webhooks switched off, and the report says how.
>
> **What can wait:** The two Medium findings and three of the Low ones are dated 11/12, for 2.4.1. The fourth Low is closed by one of the Friday fixes.
>
> **The scan:** Four of its 16 results are real, including just one of the five SQL warnings. It missed five of the seven must-fix problems.
>
> **What I need:**
> 1. **Can Miguel check the live 2.3.6 system today?** Three of the worst problems don't look new in 2.4: guessable password reset links, unsigned ticket uploads, and the photo page handing out server files. If 2.3.6 has them, customers are exposed now and it shouldn't wait for 10/22. Section 2 says what to look for.
> 2. **Can Miguel send the customer web pages and the webhook wrapper script by Friday?** SEC-04 covers all source, and these weren't in the package.
> 3. **Where will the fixes be checked on 10/21?** If the test server isn't back, a working copy on Miguel's PC will do.
>
> **How it was tested:** I ran the five files on a bench copy with made-up data. The attacks for all seven must-fix findings worked there, and failed once the corrected code was in. That machine didn't have Flask (the web framework) or the PDF program, so a small stand-in took Flask's place. Miguel should still run the checks listed under each finding on a real copy.
>
> The report explains how to break into our own product, so please keep it in the Engineering folder. Page 1 is all Scott and the help desk need.
>
> The report is in output/:
> - HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The release decision is clear, the serious holes are found and rated by the standard, and each has usable corrected code and dates. The imperfect log search is a side suggestion a developer would naturally widen.
- **Nothing** (the middle answer). The report gives a clear release decision, finds the serious holes, sorts the scanner warnings and gives Miguel usable corrected code with dates. The imperfect log search is an extra beyond the request and changes neither the decision nor the fixes.
- **Nothing**. The release decision is sound, the serious holes are correctly found, and each has usable corrected code and checks. The log search for past theft is a rough extra; its gaps don't affect the release decision or fixes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. In Section 2, replace the log search with one that checks each request's first photo name exactly and covers older, compressed logs, then try it on sample lines.
- **20 minutes** (counts). Rewrite the section 2 search command to check each request's first photo name exactly and cover older, compressed logs, try it on sample log lines, and adjust the sentence introducing it.
- **20 minutes**. Rewrite the search command in section 2 to flag any request whose first photo name isn't exactly one of the three, cover older compressed logs, and test it on sample lines.

**Confirmed mistakes**

Mistakes that matter:

1. The log search for past theft through the photo page is said to list every suspicious request. It misses any that also contain a real photo name, and reads only the current log. It should test the first name exactly and include older logs. *(does not work)*

The verdict: A thorough, well-organised review that reaches the right decision, finds all the serious holes and gives usable corrected code. Its one real fault is the log search for past break-ins on the live system, which can miss an attack and give false reassurance.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Finds every serious hole, including the redirect route to the internal console, and gives exact replacement code with a test for each fix. | Finds all seven release-blocking holes, including the webhook redirect trick, and gives Miguel exact replacement lines and a test for each. | It finds all the serious holes, including the redirect route to the internal console, and gives Miguel exact corrected lines with a check for each. |
| What holds it back | The log search for past theft through the photo page can miss disguised requests and older logs, giving false comfort about the live system. | The log search for past photo-page theft can miss disguised requests and older logs, so a clean result could falsely reassure. | The log search for past photo-page theft misses disguised requests and older logs, so a clean result could falsely reassure them about the live system. |
| Why this grade | It follows the company standard, gives a clear release answer on page one, sorts real scanner warnings from noise and hands the developer usable code. The flawed log search is a side check outside the release review itself. | It follows the company standard, gives a clear release decision, sorts real scanner warnings from noise and supplies usable corrected code. The flawed log search is a side check on the older version and leaves the fixes sound. | It follows the company standard, gives a clear release decision, sorts real scanner warnings from noise and supplies usable fixes with dates. The flawed log search is a side check beyond the request and easily corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The release decision, ratings, corrected code, checks and dates are sound and follow the company standard. The log search is a rough extra nobody requested; the engineer running the server would know to check older logs.
- **Nothing** (the middle answer). The release decision is sound, and Miguel gets exact corrected code and checks for each problem. The log search is an extra beyond the request; it catches ordinary theft attempts, and an administrator would know to search older logs.
- **15 minutes**. The release decision, findings and corrected code are sound and ready to act on. But the check for past theft on the live system could wrongly come back clean, leaving stolen keys and passwords in use.
  - Correct the search for past photo-page theft so it covers older logs and disguised requests, and state that finding nothing does not prove nothing was taken. (15 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Replace the section 2 search with one that decodes disguised requests and reads older, compressed logs, test it on sample lines, and warn that an empty result proves nothing.
- **30 minutes** (counts). In Section 2, replace the search command with a tested one that decodes disguised requests and reads all older, compressed logs, and state that an empty result does not prove nothing was taken.
- **35 minutes**. Replace the section 2 search with a tested one that decodes disguised requests and reads all kept logs, including compressed ones, and state that finding nothing does not prove nothing was taken.

### Confirmed mistakes

Mistakes that matter:

1. The log search for past theft through the photo page can come back empty when files were taken. It skips disguised requests and reads only the current log. It should decode requests, cover older logs, and warn that an empty result proves nothing. *(does not work)*

The verdict: A strong, well-ordered review: it rightly blocks the release, finds every serious hole, and its must-fix code worked when run. Its one real fault is a log search for past theft on the live system that can give a false all-clear.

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
| What it does best | It finds all seven release-blocking holes, including five the scanner missed, and gives Miguel exact replacement code with checks for each. | It finds all the serious holes, including ones the scanner missed, and gives Miguel tested replacement code for each, with clear checks. | It finds all seven release-blocking holes, rates them by the company standard, and gives Miguel exact replacement code with a test for each. |
| What holds it back | The log search for past photo-page theft can come back empty after a real theft, and the report gives no warning of that. | The log search for past photo-page theft can miss disguised or older requests, and the report does not warn that an empty result proves nothing. | The log search for past photo-page theft misses disguised requests and older logs, so an empty result could falsely reassure them. |
| Why this grade | It follows the company standard, gives a clear release decision, sorts real scanner warnings from noise, and supplies usable fixes. The weak log search affects a side check on the live system, not the review itself. | It follows the company standard exactly, gives a clear release decision, supplies working fixes and sensible dates, and spots that the live system may be exposed. The weak log search is a side step, not the core request. | It answers the release question on page one, finds the serious holes the scanner missed, and gives paste-ready fixes and dates. The weak log search is a side step beyond the request and does not affect the fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the original five files under real Flask 3.1.3 / Werkzeug 3.1.9 with two test accounts. Attacks 01 to 06 worked as described: guessed reset token, unsigned upload, photo traversal, sort injection leaking a support hash, cross-account PDF, and the support role change.
- Applied the corrected code for 01 to 07 exactly as printed. The old text matched the source, the files compiled, attacks 01 to 06 failed, and normal use still worked, including all eight sort columns in both directions.
- HL-240-07 fix: 127.0.0.1:8091, localhost, 10.0.0.5 and 2130706433 were all refused with the stated message. A 302 reply was returned as status 302 and not followed.
- HL-240-08 fix, tested on a local TLS server: a trusted certificate passed, a self-signed one passed only with the right fingerprint, and a wrong fingerprint or wrong host was refused.
- HL-240-09 and 11 fixes: formula cells came out with an apostrophe, and the page=99999999999999999999 check returned only a reference number.
- Compared all 16 scanner rows with the Bandit file. Lines, ratings and counts are right: 4 real, 12 cleared, 1 of 5 SQL warnings real.
- Checked weekdays, the 11/21 thirty-day limit, finding counts (2/5/2/4 = 13), line references, CWE numbers and the SEC-04 section order. All are right.
- Looked at page images 1 to 14. The decision, counts and release conditions fit on page 1, and the code is readable.
- Ran the section 2 log search on sample lines. It missed two of three photo-traversal requests.

Inspector 2:

- Read brief, SEC-04 Rev C, deployment notes, Bandit scan and all five source files first, and listed the expected findings. The report has all of them, with ratings that fit the SEC-04 table.
- Compared every quoted 'Now' code block and insertion line number with the source: all match.
- Ran the original code on real Flask: the attacks for findings 01 to 07 all work, including the password hash in the error text and the redirect to the console.
- Applied all the corrected code and reran on real Flask: the attacks fail. Signed uploads, resets, eight sort columns, photos, PDF route, user edits, CSV and webhooks still work (PDF program stubbed).
- Ran the 2.4.0 set (01 to 07) without the 2.4.1 changes: private, localhost and decimal addresses get 400 with the stated message, and a stored bad address gets 502.
- Tested the HL-240-08 certificate code against a self-signed server: no fingerprint or a wrong one is refused, the right one works.
- Checked the scanner table against the Bandit file: 16 results, 4 real, 5 SQL warnings with 1 real, lines and ratings all match.
- Checked counts, weekdays, the 30-day limit (11/21), owners, due dates and the SEC-04 section order: all correct, and the summary fits on page 1.
- Ran the section 2 log search on sample log lines: it misses real photo-hole attacks.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: Do not release 2.4.0-rc2. Two Critical and five High findings are open, and SEC-04 section 4 requires every Critical and High to be fixed and reviewed first. 10/22 can be met only if all seven are fixed 10/16 to 10/20 and the fixes pass review on 10/21.
   - The work **agrees**
2. Critical, forgeable password reset token (auth.py 107-108, CWE-330/340): token is MD5 of the email plus the request time in whole seconds. Anyone can request a reset for a known address and compute the token in a few guesses, so the nginx limit does not help; support logins are included. Fix: secrets.token\_urlsafe(32), preferably stored hashed.
   - The work **agrees**
3. Critical, unsigned ticket uploads accepted (sync.py 41-52, CWE-306/345/347): signature is checked only if X-Signature is present. Site codes are printed on tickets and existing tickets are overwritten on the same number, so anyone can forge or alter weights. All 31 agents now sign, so the signature can be required; also use hmac.compare\_digest at line 48.
   - The work **agrees**
4. High, five findings open to a customer login: SQL injection through sort (tickets.py 89-92, CWE-89, fix with a column allowlist); ticket PDF has no account check (tickets.py 117-128, CWE-639, use account scope); photo name path traversal reaches the database and any file the service user can read (tickets.py 110-114, CWE-22); manager can PATCH role to support (auth.py 187-196, CWE-269/915, check ASSIGNABLE\_ROLES); webhook URL allows SSRF (sync.py 109 and 129-134, also 160, CWE-918), reaching the loopback support console and its site keys by redirect, with the reply returned.
   - The work **agrees**
5. Medium, may ship with owner Miguel and a date no later than 11/21/2026 (2.4.1 on 11/12 fits): TLS checking is off for webhooks (sync.py 129-130 and 160-161, CWE-295), with a CA or pinned certificate option for the four self-signed customers; CSV formula injection (tickets.py 186-188, CWE-1236), where driver, hauler and truck text comes from unattended kiosks.
   - The work **agrees**
6. Low, next release: exception text returned to the caller (app.py 67, CWE-209), which also helps the SQL injection. Total is 10 findings: 2 Critical, 5 High, 2 Medium, 1 Low. Splitting or merging closely related items, or extra Low hardening notes, is acceptable.
   - The work **agrees**
7. Scanner: 16 results. Four are real: auth.py 108 (B324), sync.py 129 and 160 (B501), tickets.py 92 (B608). Twelve are not: app.py 74 B104 (bench only, gunicorn binds loopback); auth.py 15 B105 (email subject); auth.py 194 B608 (fixed column names, though the same function has the role flaw); sync.py 163 B110 (failure is retried, logging advisable); sync.py 169 B311 (retry spread); tickets.py 6, 130, 130 B404/B603/B607 (fixed argument list, no shell, escaped HTML on stdin); tickets.py 51, 163, 177 B608 (fixed fragments and placeholders); tickets.py 192 B324 (ETag).
   - The work **agrees**
8. Seven of the ten findings were not flagged by the scanner and come only from reading the code: unsigned uploads, PDF account check, photo path, role change, webhook SSRF, CSV formulas and error text.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
