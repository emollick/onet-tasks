# Fix defects in a website release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14758

> **O\*NET task:** Correct testing-identified problems, or recommend actions for their resolution.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Correct 25 logged test defects in a freight carrier's web pages, scripts and redirects, refer the ones others own, and return the build with a completed defect log. |
|:---|:---|
| Employer (invented) | Wabash & Erie Freight Lines, Fort Wayne, IN |
| To hand over | Corrected website build (zip) and completed defect log (Excel workbook) |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SHIP-26.09 handover: rc1 defects**
>
> I'm on the careers site cutover from tomorrow, so the Shipper Resources release is yours. Soo-ah Harvey finished testing rc1 yesterday and logged 25 defects. Nothing has been started. She begins the retest Monday morning, 9/14, and go-live is Thursday, 9/17.
>
> What I need you to do:
>
> - Fix everything that's ours to fix, in the files in the rc1 zip. The page generator is off, so edit the built files directly.
> - For anything that isn't ours, write up what should happen and who has to do it. Don't guess at prices or other people's content.
> - Fill in the log for every defect, Status column onward. Soo-ah retests straight from it, so be exact about what you changed and where.
>
> Hand over to Soo-ah, copy Grace Stallworth:
>
> 1. `SHIP-26.09-rc2.zip`, the full corrected build
> 2. `SHIP-26.09_defect-log.xlsx`, the same workbook with your columns filled in. Leave the rc2 result column on the redirect tab for Soo-ah.
>
> In the folder:
>
> - `SHIP-26.09-rc1.zip`: the build. Start with BUILD.txt.
> - `SHIP-26.09_defect-log.xlsx`: defects, redirect checks, run summary
> - `link-crawl_rc1_2026-09-08.csv` and `axe-results_rc1_2026-09-08.json`: test output
> - `SHIP-214_transit-times_375px.png`: phone screenshot
> - `terminal-master_2026-09-01.csv`: Carl Martin's terminal list
> - `DS-STD-014_Web-Release-Standards_v3.2.docx`: standards, including who owns what and how to close out the log
>
> Soo-ah only sampled the terminal directory. Check every row.
>
> Nathan Rahman  
> Web Administration, Thursday 9/10

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-STD-014\_Web-Release-Standards\_v3.2.docx](inputs/DS-STD-014_Web-Release-Standards_v3.2.docx) · Word document, 39 KB
- [SHIP-214\_transit-times\_375px.png](inputs/SHIP-214_transit-times_375px.png) · picture, 68 KB
- [SHIP-26.09-rc1.zip](inputs/SHIP-26.09-rc1.zip) · ZIP archive, 64 KB
- [SHIP-26.09\_defect-log.xlsx](inputs/SHIP-26.09_defect-log.xlsx) · Excel workbook, 14 KB
- [axe-results\_rc1\_2026-09-08.json](inputs/axe-results_rc1_2026-09-08.json) · JSON data, 16 KB
- [link-crawl\_rc1\_2026-09-08.csv](inputs/link-crawl_rc1_2026-09-08.csv) · CSV table, 34 KB
- [terminal-master\_2026-09-01.csv](inputs/terminal-master_2026-09-01.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SHIP-26.09-rc2.zip](output/SHIP-26.09-rc2.zip) · ZIP archive, 65 KB
- [SHIP-26.09\_defect-log.xlsx](output/SHIP-26.09_defect-log.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Soo-ah Harvey  
> **Copy:** Grace Stallworth  
> **Subject:** SHIP-26.09 rc2 ready for retest Monday 9/14
>
> Soo-ah,
>
> rc2 and the completed defect log are ready. No defect is still Open.
>
> | Status | Count | Defects |
> |---|---|---|
> | Fixed - retest | 19 | 201–214, 216–219, 221 |
> | Referred | 4 | 220, 222, 223, 225 |
> | Duplicate | 1 | 215 (same as 214) |
> | Won't fix | 1 | 224 (IE mode is not supported) |
>
> **Still needed from others.** I haven't contacted any of these owners. The full request for each is in the log.
> - **Ann Reed, SHIP-222:** which limited access price is right, \$95.00 or \$120.00? Please confirm by noon Wednesday 9/16. I changed neither, so rc2 still shows both.
> - **Raul Tucker, SHIP-220:** a LoadLantern ticket for the search box label and text contrast. Our part, the frame title, is fixed.
> - **Joseph Lawson, SHIP-223:** the blank terminal name in the confirmation email template.
> - **Stephen Zhou, SHIP-225:** the sample hazmat shipping paper. The link is off the page until he supplies the file.
>
> **Grace:** SHIP-220 and SHIP-222 are both High. Referred meets the release rule, but if Ann hasn't answered by Wednesday noon, you would need to decide whether the rates page goes live with two prices.
>
> **For the retest**
> - **What I tested:** I used desktop Chrome with a stand-in for the pickup API. I had no axe, NVDA, Firefox, Safari, iPhone or Apache server. Your axe, NVDA and curl runs will be the first real test of those fixes.
> - **Cached files:** clear your browser cache first, because the script and style file names haven't changed.
> - **Phone extensions, SHIP-203:** submit one request with an extension. rc1 never sent one, so we don't know that the API accepts it.
> - **Terminal directory, SHIP-211:** I checked every row. Besides your three, Davenport, Lafayette and Madison had wrong details, and Youngstown was listed though closed. The page now matches all 34 open terminals.
> - **Claim form redirect, SHIP-217:** this one wasn't on your fail list, but it broke when the old address had capital letters. It is fixed too.
>
> **Names and dates:** I put "Web Administration" in BUILD.txt and under Resolved by. The standards ask for a name in BUILD.txt, so that needs adding. I dated everything 9/10. On the Referred rows, that is the date I logged the referral, not a fix date.
>
> I left the rc2 result column on the redirect tab blank for you.
>
> Files are in output/:
> - SHIP-26.09-rc2.zip
> - SHIP-26.09_defect-log.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The faults that were ours are fixed, the terminal list matches the master, and other people's items are clearly handed on. The two known slips affect a rare old link and a name in a build note; neither holds up retesting.
- **Nothing** (counts). All 25 reported faults are properly fixed or passed to the right owner, and the log tells the tester exactly what to recheck. The two slips, a rare old-link variation and a department name as builder, change nothing.
- **Nothing**. Every fault that was theirs is fixed, the terminal list matches the master, and the rest is clearly passed to its owners. The two slips, a rare old-link variation and a department name, would not hold up Monday's retest.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Old fuel surcharge addresses that arrive with extra tracking text (such as ?utm=1) lose that text and land at the top of the rates page, not the fuel section. The company's standards say to keep it. The planned addresses all work. *(does not work)*
2. The build note gives "Web Administration" as the builder, where the last build named a person. The standards ask for the name to be updated, and nothing says it still needs filling in. *(missing)*

The verdict: The corrected build is ready to retest: the form, calculator, terminal list, links and all 22 planned redirects work, and the log is exact and refers outside issues to the right owners. Only two small slips remain, in rare redirect cases and the builder's name.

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
| What it does best | Every defect is properly fixed or sent to the right owner, with exact file changes and retest steps the tester can follow directly. | Every defect that was theirs is correctly fixed in the build, and each log entry gives the cause, exact change and precise retest steps. | Every defect that was theirs is correctly fixed, and each log entry gives the cause, the exact change and a precise retest. |
| What holds it back | Two old fuel surcharge redirects lose the page section when extra tracking text is attached, and the build note names a team, not a person. | Old fuel surcharge links carrying extra tracking text lose it and miss the fuel section, and the log doesn't mention this. | Old fuel surcharge addresses carrying extra tracking text land at the top of the rates page, and the build note names a department, not a person. |
| Why this grade | All 25 defects are handled correctly, the full terminal list matches the master, and no price was guessed. It also caught related faults nobody logged and said plainly what could not be tested. The remaining slips are trivial. | All 25 defects are handled correctly, and all 34 terminals match the master list. Prices and others' content are referred to named owners, not guessed. The log says what was not tested. The remaining slips are trivial. | All 25 defects are handled correctly. The full terminal check caught errors the tester had not sampled, prices were left to their owner, and the log says what was not tested. The two slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every fault that was ours is fixed, the terminal list matches the master, and other owners' items are clearly referred. The missing personal name and rare tracked-link glitch would not stop retesting or change anyone's decision.
- **Nothing** (counts). Every defect is fixed or sent to its proper owner, the terminal list matches the master, and the log supports retesting. The missing builder's name and the rare tracking-link fault would not stop Monday's retest.
- **Nothing**. Every logged defect is fixed or properly passed to its owner, and the log tells the tester exactly what to check. The missing name and the rare tracking-link fault would not stop the retest or mislead anyone.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Old web addresses that redirect to a section of a page, such as the fuel surcharge, mishandle any extra tracking text in the link. Visitors reach the right page but not the section, and the tracking is lost. The company's standards say to keep it. *(does not work)*
2. The build file says it was built by "Web Administration", a department. The company's standards require a person's name there, as the previous build had. The message admits the name still needs adding. *(missing)*

The verdict: A thorough, accurate release: the fixes tested work, all 22 planned redirects pass, the terminal list matches the master, and other people's items are properly referred. Two small gaps remain: some redirects mishandle links with tracking text, and the build file lacks a person's name.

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
| What it does best | Every defect we own is correctly fixed, and the log gives exact causes, files, lines and retest steps the tester can follow directly. | Every defect that was theirs is properly fixed, and the log gives exact causes, files, line numbers and retest steps for each one. | Every defect is correctly fixed or sent to the right owner, with exact causes, file locations and retest steps the tester can follow directly. |
| What holds it back | BUILD.txt and the log name a department, not a person, and redirects to page sections mishandle extra tracking text. | The build file names a department instead of a person, and redirects to page sections mishandle links carrying tracking text. | The build file and log name a department instead of a person, and redirects to page sections mishandle extra tracking text. |
| Why this grade | All 25 defects are handled correctly, including hidden terminal errors and an untested redirect fault. Other people's prices and content were left alone and properly referred. Testing limits are stated honestly, and only trivial slips remain. | All 25 defects are correctly handled, and all 34 open terminals match the master list. Prices were left for their owner, extra faults were caught, and the limits of testing were stated. Only two harmless slips remain. | All the fixable faults are fixed, including terminal errors and a redirect fault the tester had missed. Prices were left for their owner, and untested areas are stated openly. The remaining slips are tiny. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared rc1 and rc2 file by file: same 23 files and layout, zip and folder correctly named. Every line number I spot-checked from the log matches rc2.
- Compared all 34 directory rows and tel: links with the 9/1 terminal master: every field matches. Closed and planned terminals are left off. State filter counts match the log.
- Ran the pickup form in Chrome with a fixed clock and a stand-in API. Default dates, weekend and holiday rejection, phone formats, weight limits, double-click, retry after failure, and focus and aria on errors all work as logged.
- Ran the density calculator on the two SHIP-208 cases, the SHIP-209 case and the tier limits: all classes match the scale on the page.
- Ran axe-core 4.10.3 on all 10 pages at 360, 375, 768, 1366 and 1920 px, with the tracker frame stubbed: no violations, no sideways page scroll, no script errors.
- Tested the Menu by keyboard at 375 px: Tab reaches it, Enter and Space work, aria-expanded changes, and focus is visible.
- Ran .htaccess on a real Apache 2.4.58: all 22 planned redirects give one 301 to the planned target, and upper-case versions work too. With a query string added, the redirects to #anchors fail.
- Checked canonicals, robots tags, sitemap, changed links against docs-listing.csv, and holiday dates: all correct.
- Compared the log with the original: QA's columns are unchanged, all 25 defects are filled in with allowed statuses, the rc2 result column is blank, and the counts in the message are right.

Inspector 2:

- Ran rc2 .htaccess on a real Apache 2.4: all 22 planned redirects give one 301 to the planned target with final status 200. /Forms/Claim-Form.aspx also passes.
- Sent query strings to the # redirects on the same server: the query lands after the fragment (see mistakes).
- Compared all 34 OPEN rows of the terminal master with terminals.html, every field and tel: link: exact match, and the closed and planned terminals are absent.
- Pickup form default date in Chrome with a set clock: 9/2 8:40 p.m. gives 9/3, 2:00 p.m. gives 9/3, 12:59 p.m. gives 9/2, and Fri 9/4 3:15 p.m. gives 9/8. Thanksgiving and Christmas also skip correctly.
- Pickup form typed dates: Sat 9/12 and Thu 11/26 are rejected with the stated message.
- Pickup form phone and weight: all four phone formats are accepted and 9 digits rejected. Weights 950, 2500, 9500 and 19999 are accepted; 0, 20000 and 100000 are rejected.
- Pickup form submit: a double-click sends one POST, retry works after a failure, and focus moves to Company with aria-invalid set on an empty submit.
- Density calculator: both logged cases, the 3-piece case and all 12 tier limits give the right class.
- State filter counts match the log for all 11 states and for All (34).
- axe-core 4.14 on all 10 pages at 375 and 1280 px: no violations in our own code. The vendor frame was not loaded.
- Keyboard: Menu is reached by Tab, Enter and Space both toggle it, aria-expanded is correct, and every focused item has an outline.
- Page widths from 360 to 1920 px: no page scrolls sideways in rc2. rc1 measured 1,416 and 1,539 px, as the log says.
- All internal links, anchors and document links resolve against the build and docs-listing.csv. Canonicals, robots and sitemap are correct.
- Defect log: tester columns and the rc2 result column are untouched, all 25 rows are filled, statuses match the message's counts, and the cited line numbers I checked are right.
- Contrast ratios recalculated: 8.7:1 and 7.6:1, as stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Log outcomes: 19 defects Fixed - retest (SHIP-201 to 214, 216 to 219, 221); Referred: 222 (Ann Reed, Pricing), 223 (Joseph Lawson, Integration Services), 220 vendor part (Raul Tucker, LoadLantern ticket) and 225 (Stephen Zhou, Safety); 215 Duplicate of 214; 224 Won't fix (IE mode unsupported, Standards 7.1; URLSearchParams missing in IE). 220 is split: iframe title added by us, label and contrast inside the frame referred. Prices on the rates page (\$95 and \$120) stay unchanged until Pricing confirms.
   - The work **agrees**
2. Pickup form dates (201, 202): cause is toISOString() giving the UTC date, and no weekend or holiday check. After the fix: Wed 9/2 8:40 p.m. ET gives 9/3; Fri 9/4 3:15 p.m. gives Tue 9/8; Wed 11/25 2 p.m. gives Mon 11/30; Sat 9/12, Thu 11/26 and Fri 11/27 are rejected on submit.
   - The work **agrees**
3. Pickup form checks (203 to 207): weight was compared as text, so 950, 2500 and 9500 failed and 100000 passed; numeric comparison accepts 1 to 19,999 only. Phone accepts the four listed formats and still rejects short numbers. One POST per double-click, with the button usable again after a failure. Labels on ZIP and Dock closes at; aria-describedby, aria-invalid, focus to first error, and a status region for the result.
   - The work **agrees**
4. Density calculator (208, 209): use >= at tier floors and multiply volume by pieces. 48x48x48, 1 pc, 640 lb = 10.00, class 92.5; 48x48x36, 1 pc, 1440 lb = 30.00, class 60; 48x40x50, 3 pcs, 1500 lb = 9.00, class 100.
   - The work **agrees**
5. Terminal directory (210, 211): filter must compare the State cell, not the whole row; Indiana then shows 6 rows (FWA, GYY, EVV, IND, LAF, SBN), Missouri 1. Seven differences from the master: TOL phone 419-555-0168 (was 0186); MSN phone 608-555-0179 (was 0197); SBN address 25770 Edison Rd; DVN street number 6310 (was 6130); LAF hours 6:00 a.m. to 7:00 p.m. (was 7 to 6); GRB Green Bay added; YNG Youngstown removed (closed 7/31/2026). TVC (planned) and MUN (closed) stay off. Total stays 34 rows. tel: links must change with the phone numbers.
   - The work **agrees**
6. Redirects (217), 7 failures: terminal-locator.aspx straight to terminals.html (was a chain); density-calculator rule moved above tools/.\*; /pickup R changed to R=301; trailing ? removed from the track.aspx target so ?pro= is kept; NC added to forms/bol.aspx (and its sibling forms/claim-form.aspx); rates/fuel.aspx and fuel-surcharge looped into each other, both now go to /shipping/rates-tariffs.html#fuel with NE. All 22 then end at the planned target in one 301.
   - The work **agrees**
7. Links (216, 225): terminal.html to terminals.html; wef-bol-short-form.pdf; wef-cargo-claim-form-2026.pdf; wef-100-rules-tariff-2026.pdf; footer /about/contact-us.html to /contact/ on claims, rates-tariffs and transit-times; #concealed to #concealed-damage; mailto comma to dot. Hazmat sample link taken out until Safety supplies the file.
   - The work **agrees**
8. Site-wide: Menu becomes a real button with aria-expanded on all 10 pages and :focus outline none is removed (213); buttons move from orange (2.45:1) to Canal Blue #0B4F7A and hints to Lock Grey #4A5560 (212); transit table goes in a named, focusable .table-scroll (214); skip link target matches main id on all 10 pages, 2 alt texts, h4 to h2 on claims, lang on hazmat (219); 3 canonicals, 2 noindex tags, sitemap lists all 10 pages with terminals, track and holidays added and locations removed (218); Thanksgiving Nov 26 and 27 (221).
   - The work **differs, and the work is right**: Only the claims heading differs: h3, not h2. It sits under an h2, so the skipped level is fixed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
