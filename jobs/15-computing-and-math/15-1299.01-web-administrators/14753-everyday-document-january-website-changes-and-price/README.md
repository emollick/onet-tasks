# Document January website changes and price procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14753

> **O\*NET task:** Document application and Web site changes or change procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a small irrigation supplier's website change log up to date for January and rewrite the handbook's price-change procedure, correcting everything January made out of date. |
|:---|:---|
| Employer (invented) | Turnrow Irrigation & Pipe, Ruleville, MS |
| To hand over | Updated change log (Excel) and website handbook (Word) |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Aguilar <delia@turnrowirrigation.com>  
> **To:** Kai Castro <kai@turnrowirrigation.com>  
> **Date:** Tuesday, February 3, 2026, 7:52 AM  
> **Subject:** change log and the handbook
>
> Morning Kai! Glad you're here. Coffee pot is temperamental, ask Clyde.
>
> So Hector left us in good shape except the website change log stops at Christmas. I need January filled in. Abebe Le, the developer who's doing our spring store work, starts Monday, and the first thing he asked for was what's changed and what we're running now. He'll be working from that log, so it needs to be right. Same spreadsheet, same way Hector did it, the rules are on the first tab. There's one from December still showing open, close that out too. And bring the Current versions tab up to date.
>
> The other thing is the Website Handbook. We change prices with a file now instead of one at a time, and the handbook still has the old way. Barbara has another price increase coming in March, and I want her to be able to do it start to finish from that section if you're out. She's good with Excel but she's never done the import. While you're in there, some other things in the handbook have to be wrong after January, so please fix whatever is.
>
> Attached is everything Hector pulled before he left Friday: his notes, the request list, the logs off the site and the host, the code history, and the price file he used on the 29th. Nobody has touched the site since.
>
> What I need back is the two files, the change log (Excel) and the handbook (Word), by Friday. No need to write me a report about it.
>
> Oh, and the ice got the sign out front, so if a customer calls lost, we're still across from the gin.
>
> Thanks!  
> Delia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Site\_Change\_Log.xlsx](inputs/Site_Change_Log.xlsx) · Excel workbook, 13 KB
- [Web\_Requests.xlsx](inputs/Web_Requests.xlsx) · Excel workbook, 8 KB
- [Website\_Handbook.docx](inputs/Website_Handbook.docx) · Word document, 40 KB
- [activity\_log\_live\_2026-01.csv](inputs/activity_log_live_2026-01.csv) · CSV table, 28 KB
- [git\_log\_turnrow-child\_2026-01.txt](inputs/git_log_turnrow-child_2026-01.txt) · text, 6 KB
- [hector\_notes\_0130.txt](inputs/hector_notes_0130.txt) · text, 4 KB
- [host\_events\_2026-01.csv](inputs/host_events_2026-01.csv) · CSV table, 5 KB
- [price\_update\_2026-01-29.csv](inputs/price_update_2026-01-29.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Site\_Change\_Log.xlsx](output/Site_Change_Log.xlsx) · Excel workbook, 18 KB
- [Website\_Handbook.docx](output/Website_Handbook.docx) · Word document, 44 KB

Website\_Handbook.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Website_Handbook.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Website_Handbook.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia, the change log and the handbook are both done.
>
> **Change log**
> - January is 13 rows, C26-001 to C26-013. The Christmas notice is closed as of January 2, and Current versions is up to date.
> - Ingrid's row-flow calculator isn't in the log because it's only on staging. Abebe will see a 2.9.0 test version in the code, but the live site is on 2.8.0.
> - Carl's quote form change has no request number. Hector's notes say you OK'd it at the time, so I logged it that way.
> - Where nobody wrote down a test, the row says so.
>
> **Handbook**
> - Section 4 is now the price file from start to finish, with a practice run on staging, what to do if something goes wrong, and the by-hand way for five items or fewer.
> - I also fixed these:
>   - PHP version
>   - the Poly Pipe category name
>   - shipping amounts
>   - returns
>   - the freight notice
>   - who gets the form emails
>   - the homepage steps
> - Rolling back now has a warning. Some of January's older versions would break the homepage or cover the checkout button on phones.
>
> I wrote the price steps from Hector's notes and what I know of Excel and WooCommerce, and nobody has run them as written. Barbara should do the staging part once before March.
>
> **Questions for you**
> 1. If the March increase includes pipe, do growers who already pre-booked keep their price? The pre-book page changes as soon as the product prices do. In January they kept the old price, so the handbook has Barbara tell Ingrid the day.
> 2. When should the pre-book page come down? The banner and the link turn themselves off after March 13, but the page and form stay up until somebody removes them.
> 3. Has Hector's login been shut off? It was still in use Friday and nothing I have shows it closed. His host panel and code access should be checked too.
>
> When Abebe starts Monday, he and Barbara will need to agree on when she practices. Copying the live site to staging writes over any pages or settings he has set up there.
>
> Files are in output/:
> - Site_Change_Log.xlsx
> - Website_Handbook.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. January's changes match the site and host records, December's open entry is closed, and Barbara can follow the price steps alone. One shortened web address sits in an unlikely undo note, with the full address in the same row.
- **Nothing** (counts). January's log matches the site records, December's open item is closed, and Barbara can follow the price steps alone. One shortened web address sits in an undo note unlikely to be used, with the full address beside it.
- **Nothing**. January's changes, versions and prices match the site records, and Barbara can follow the price steps alone. One shortened web address sits in an unlikely undo note, with the full address in the same row.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the change log, the undo step for the Poly Pipe category rename says to forward /poly-pipe/. The real address is /product-category/poly-pipe/, as the same row shows, so a redirect typed as written would not catch the live links. *(fact or figure)*

The verdict: The change log records all 13 January changes with correct dates, values and versions, and the handbook gives Barbara a complete, safe way to change prices by file. The only fault found is a shortened web address in one undo step.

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
| What it does best | The price-change section takes a first-timer from approval through staging, import, checks and undo, and prevents the lost-zeros mistake that caught Hector. | The price section takes Barbara from approval to undo in numbered steps, with a staging rehearsal and a fix for the lost-zeros problem. | The log has every January change once, correctly timed, with specific undo steps that account for how later changes depend on earlier ones. |
| What holds it back | One undo step in the category rename row gives a shortened web address that would not work if typed as written. | One undo note in the change log gives a shortened web address, and some log cells are dense to read. | Some undo and test cells are dense, and one redirect in the category rename undo step gives a shortened address that would not work. |
| Why this grade | All thirteen January changes are logged correctly in Hector's style, the December item is closed and versions match the site records. Barbara could follow the price steps alone. Its rollback warnings go further than most people would. | All thirteen January changes are logged correctly with times converted, the rollback kept and noise left out. The handbook's outdated parts are fixed, and Barbara could run the March increase alone. Only one harmless slip was found. | All thirteen January changes are logged correctly, December is closed and versions are current. Barbara gets a numbered price routine with a practice run, checks and recovery steps. The only slip is one shortened address in an undo note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The January log matches the site's records, and the price instructions are complete and safe to follow. The one shortened web address is in an undo note unlikely to be used, with the full address beside it.
- **Nothing** (counts). January's entries match the site records, the versions list is current, and Barbara can follow the price steps start to finish. One undo note shortens a web address, but the full address is in the same row.
- **Nothing**. January's changes, dates and versions match the site records, and the price instructions are complete enough for Barbara to follow. The one shortened web address is in an unlikely undo step, with the full address beside it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The undo note for the Poly Pipe category rename says to forward visitors from /poly-pipe/. The page's real address is /product-category/poly-pipe/, so a forward typed as written would not catch it. The full address is shown in the same row. *(fact or figure)*

The verdict: The change log is complete and accurate for January, and the handbook gives Barbara a safe price-import procedure she can follow from start to finish. The only fault found is a shortened web address in one undo note, which is easy to spot and correct.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 13 January changes are logged correctly from scattered, mixed-timezone records, with undo steps that account for what later changes would break. | The January log matches the site, host and code records exactly, with undo steps that account for how later changes depend on earlier ones. | All thirteen January changes are logged with correct local times, versions and references, and undo steps that account for later changes. |
| What holds it back | The price procedure runs to 29 cross-referenced steps and was never tried as written, so a first-timer may find it heavy going. | The price section is long at 29 steps and untested, and one undo note gives a shortened web address that would not work as typed. | The log's cells are dense, and one undo note gives a shortened web address that would not work as typed. |
| Why this grade | The log matches the source records, follows the house rules and leaves out what doesn't belong. Barbara gets a safe, complete price procedure. Rollback dangers most people would miss are flagged, and the only slip is trivial. | All 13 January changes are logged correctly, and staging-only work is left out. Barbara gets a price procedure she can follow, with recovery steps. It also warns which older site versions are unsafe to restore, which most would miss. | The log matches the site, host and code records and leaves out staging-only work. Barbara gets complete price steps with a practice run and fixes. It also warns about unsafe rollbacks most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt January from the activity log, host events, git log, request list and Hector's notes before comparing: 13 loggable changes in go-live order, matching C26-001 to C26-013
- Converted the host's UTC times to Central (v2.7.0 18:41, v2.7.1 18:14, rollback 07:42, v2.7.2 18:20, PHP 19:27, v2.8.0 18:22): all dates and times match
- Checked the items the log's rules keep out (staging-only calculator, gallery photos, single new product, posts, stock, SSL renewal): none were logged
- Recalculated the price batch from the log: 14 pipe \$141-\$462 to \$149-\$490 (about 6%), 24 fittings \$9.75-\$209 to \$10.15-\$217.35 (about 4%), 36 imported plus 2 by hand: all match
- Traced theme tags, commits, backup IDs, form IDs, entry numbers and activity log event ranges in Refs: all correct, including 16 freight products (5 pipe, 11 gearheads)
- Checked requester, approver, tester and request number on each row: they match the sources, and missing tests or request numbers are stated
- Compared the workbook cell by cell with the original: only the C25-020 close-out, the 2026 rows and the Current versions tab changed; drop-downs, frozen panes and formats kept
- Checked the Current versions tab against the last January event for each component: all correct, Smart Slider 3 marked Removed
- Walked handbook section 4 against Hector's notes and normal Excel and WooCommerce behaviour: SKU as text, update-existing tick, column mapping, staging database only, backup, purge, undo by export file and step cross-references all hold
- Checked handbook sections 2 and 5 to 8 for facts made stale by January: PHP, category, shipping, returns, freight notice, forms, homepage and rollback are all updated correctly
- Checked the rollback table against the git and plugin history and the 60-day backup life (January 22 plus 60 days is March 23): correct
- Looked at the handbook page images and an enlarged render of the 2026 tab: nothing overlapping or unreadable
- Checked the claims in the message against the files: they hold up

Inspector 2:

- Rebuilt January from the git log, host events (UTC to Central), activity log and requests: 13 loggable changes, same order, dates and times as C26-001 to C26-013.
- Checked what was left out (surge valve photos, Gearhead oil product, blog posts, spelling fix, SSL renewal, staging calculator): all correctly excluded under the first-tab rules.
- Compared every cell of the 2025 and Current versions tabs with the original: only C25-020 was closed out, and all versions, dates and change numbers are right.
- Recomputed the price row: 14 pipe (\$141-\$462 to \$149-\$490) and 24 fittings (\$9.75-\$209 to \$10.15-\$217.35), 38 items, 36 imported and 2 fixed by hand. All match.
- Checked theme tags, commits, backup IDs, form IDs, entry numbers and activity log event ranges in Refs: all match the sources.
- Walked handbook section 4 against Hector's notes and WooCommerce/Excel behaviour: text SKU, update-existing box, mapping, database-only staging copy, backup, undo by export file, purge and PDF are all there and workable.
- Checked handbook sections 2, 5, 6, 7 and 8 against January's changes: PHP, category, shipping, returns, freight notice, form recipients, homepage and rollback warnings are right. The 60-day backup expiry of March 23 is right.
- Looked at the handbook pages and rendered the 2026 tab: no clipped or overlapping text, and step numbers and cross-references line up.
- Checked message.md against the files: its claims hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 2026 tab gets 13 rows, C26-001 to C26-013, in go-live order (Central): 001 Jan 6 18:17 monthly plugin updates; 002 Jan 8 18:41 pre-book page, form and strip, theme 2.7.0; 003 Jan 9 10:22 Returns page (made by Barbara Stone); 004 Jan 12 13:48 quote form emails; 005 Jan 13 10:06 category rename with 301; 006 Jan 14 18:14 freight notice, theme 2.7.1; 007 Jan 16 11:14 shipping amounts and page; 008 Jan 20 18:20 freight notice second try, theme 2.7.2; 009 Jan 21 19:27 PHP; 010 Jan 22 17:31 Gravity Forms; 011 Jan 23 14:10 ice notice; 012 Jan 28 18:22 new homepage, theme 2.8.0, Smart Slider removed; 013 Jan 29 18:34 price import. Follows from applying the log's first-tab rules to the request list, host events, activity log and git log.
   - The work **agrees**
2. Host event times are UTC, so evening work falls on the next date there: e.g. v2.7.0 at 2026-01-09T00:41Z is Jan 8 18:41 Central, and PHP at 2026-01-22T01:27Z is Jan 21 19:27 Central.
   - The work **agrees**
3. C26-006 stays in the log as Rolled back 1/15 (host rollback to v2.7.0 at 07:42 Central; the bar covered Proceed to checkout on phones, tested on desktop only). C26-008 is its own row and mentions C26-006; both are WR-0191.
   - The work **agrees**
4. C25-020 (Christmas notice) is closed: down 1/2/26 at 08:11, Status Closed 1/2. It is not a new 2026 row. The ice notice is one row, up 1/23 and down 1/28, Status Closed 1/28.
   - The work **agrees**
5. Before and after values: flat rate \$14.95 to \$16.95; free shipping \$250 to \$350; restocking fee 15% to 20% plus no return of unrolled or punched poly pipe; quote form from sales@ to sales@ and carl@ (no request number, Delia verbal OK 1/12); slug lay-flat-tubing to poly-pipe; WooCommerce 10.3.6 to 10.4.3, Yoast 26.6 to 26.7, UpdraftPlus 1.25.9 to 1.26.1, LiteSpeed 7.6.2 to 7.7, WP Activity Log 5.5.3 to 5.5.4.
   - The work **agrees**
6. Price change: 38 items (14 pipe, about 6%, \$141-\$462 before and \$149-\$490 after; 24 fittings, about 4%, \$9.75-\$209.00 before and \$10.15-\$217.35 after). 36 went in by import and 2 (SKUs 004410 and 004412, leading zeros lost in Excel) by hand at 18:49-18:50. Undo is re-importing the saved export wc-product-export-29-1-2026-1769731929114.csv (untouched, so its SKUs keep their zeros and all 38 revert), not restoring the backup.
   - The work **agrees**
7. Current versions at 1/31: WordPress 6.9 (unchanged), PHP 8.3, theme 2.8.0, WooCommerce 10.4.3, Gravity Forms 2.9.26, Yoast SEO 26.7, UpdraftPlus 1.26.1, LiteSpeed Cache 7.7, Redirection 5.5.2 (unchanged), Smart Slider 3 Removed, WP Activity Log 5.5.4. Left out as not live or not loggable: theme 2.9.0-rc1 and the row-flow calculator, the photos, gearhead oil, blog posts, SSL renewal and the open Facebook link request.
   - The work **agrees**
8. Handbook: section 4 rewritten for the file method (written approval, check sale prices, export and keep untouched, work on a copy with SKU as text, no blanks or symbols, staging database-only copy and trial import, backup, after 5:00, Update existing products ticked, Name not imported, updated equals rows and skipped 0, purge, spot-check including cart and /pre-book/, new PDF and link, purge, tell counter, log row, undo by re-import; by hand for five items or fewer). Also fixed: PHP 8.3 and Poly Pipe category (2), shipping amounts, returns and no typed freight line (5), quote form recipients and new Pre-Book form ID 6 to ingrid@ with CC sales@ (6), Customizer hero and Season Tiles menu in place of the slider (7), and a new Revisions line.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
