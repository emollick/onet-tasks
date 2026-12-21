# Tune an online store's search rules

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › everyday assignment for O\*NET task 15719

> **O\*NET task:** Measure and analyze Web site usage data to maximize search engine returns or refine customer interfaces.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of searches on a door hardware web store, then write the rules file and review workbook that fix failed searches. |
|:---|:---|
| Employer (invented) | Mockingbird Door & Hardware, Inc., Dallas, TX |
| To hand over | Search rules import file (CSV) and monthly review workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Castillo, General Manager <jcastillo@mockingbirddoorhardware.com>  
> **To:** Rebecca Ramos <rramos@mockingbirddoorhardware.com>  
> **Cc:** Guadalupe Hart; Thomas Warren  
> **Date:** Monday, December 7, 2026, 8:42 AM  
> **Subject:** November site search review and December rules file
>
> Dear Rebecca,
>
> Please complete the site search review for November and prepare the rules file for December. This is the first full month since Smart Match was turned off, and far more customers are searching the store and being shown nothing. I would like those searches put right before the January maintenance orders begin.
>
> I require two files:
>
> 1. **search_rules_import_2026-12.csv**, ready for Guadalupe to import on Thursday morning. It should contain the new rules, together with any changes to the existing rules that the November figures or the page list show to be necessary.
> 2. **search_review_2026-11.xlsx**, the review workbook, with the same sheets as October and November added to the monthly summary. Thomas will work from the Not carried sheet, so please be sure it is complete.
>
> Please follow Layla's procedure, WS-07, which sets out how the search works, the import layout and the cut-offs we use. October's deadbolt entry was left to be looked at again this month, and I would like it settled.
>
> Attached are:
>
> - the November search term export
> - the catalog export, the live search rules and the site page list, all as of December 1
> - WS-07
> - the October review workbook
>
> Please send me both files by the end of the day on Wednesday, December 9. Guadalupe will import the rules exactly as you supply them.
>
> Sincerely,
>
> Janet Castillo  
> General Manager  
> Mockingbird Door & Hardware, Inc.  
> Dallas, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WS-07\_site\_search\_rules\_and\_review.docx](inputs/WS-07_site_search_rules_and_review.docx) · Word document, 39 KB
- [catalog\_export\_2026-12-01.csv](inputs/catalog_export_2026-12-01.csv) · CSV table, 66 KB
- [search\_review\_2026-10.xlsx](inputs/search_review_2026-10.xlsx) · Excel workbook, 14 KB
- [search\_rules\_live\_2026-12-01.csv](inputs/search_rules_live_2026-12-01.csv) · CSV table, 2 KB
- [site\_pages\_2026-12-01.csv](inputs/site_pages_2026-12-01.csv) · CSV table, 3 KB
- [site\_search\_terms\_2026-11.csv](inputs/site_search_terms_2026-11.csv) · CSV table, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [search\_review\_2026-11.xlsx](output/search_review_2026-11.xlsx) · Excel workbook, 20 KB
- [search\_rules\_import\_2026-12.csv](output/search_rules_import_2026-12.csv) · CSV table, 4 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Janet,
>
> The December rules file and the November review workbook are ready.
>
> In November, 3,361 of 13,471 searches (24.9%) showed the customer nothing, up from 7.9% in October. The new file answers 2,338 of those. At November volumes, the rate would fall to about 7.7%. Most of what remains is goods we do not carry, or small one-off terms below the 10-search cut-off.
>
> I could not run the importer itself. Instead I rebuilt the search from WS-07 and ran all 778 November terms through it. It matched the export on every term before I used it to test the new rules. The file also passes the import checks listed in WS-07.
>
> **Rules file: 36 new rules, 8 updates, 1 deletion**
> - **Deadbolt is settled.** Rule R-003 treated lock, latch and deadbolt as one word, so "deadbolt" showed 127 products. I have deleted it, and the search will now show 14. Two small searches, "gate latch" (6) and "lock box" (5), will then show nothing. Each was showing one unrelated item.
> - **Two redirects led to pages that had been taken down.** Clearance and sale searches still went to the Fall Sale page, and 68 of those 88 searches ended with the customer leaving the site. Automatic door bottom searches went to a page that has since been merged, and 37 of 47 left. Both now go to live pages.
>
> **For Thomas:** the Not carried sheet has 15 entries.
> - Hager, black hinges, door window kits, and screen and storm door closers are new this month.
> - Floor closers are also listed. We carry two, but both are backordered.
> - I carried his October replies forward, marked "October".
>
> **For Guadalupe:** please import the CSV without opening and saving it in Excel, which may change sizes such as 4-1/2 into dates.
>
> **Judgment calls you may want to check**
> - "Push bar" now shows exit devices as well as our storefront push bar sets.
> - "1601" on its own is treated as our HX-1601, although Norton uses the same number (4 searches).
> - "Pneumatic door closer" goes to our Door Closers page (6 searches).
> - I left the hinge redirect on Butt Hinges. The page is live, and customers leave it at about the same rate as the door closer page.
>
> The Summary sheet names Rebecca as preparer and December 10 as the import date. Please correct either if it is wrong.
>
> Files are in output/:
> - search_rules_import_2026-12.csv
> - search_review_2026-11.xlsx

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

- **Nothing**. I ran every November search through the new rules. The counts match the workbook, the links go to live pages, and the file fits the import layout. The deadbolt question is settled and the Purchasing list is complete.
- **Nothing** (counts). I replayed November's searches against the new rules. The counts match the workbook, every group over the cut-off is decided, all redirects reach live pages, and the import file meets the importer's requirements.
- **Nothing**. I rebuilt the store search and ran all November searches through the new rules. The reported counts match, the file meets the import requirements, every redirect lands on a working page, and the Purchasing list is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Accurate and complete: the totals, groupings and after-rule product counts all hold when recalculated, and the dead links and deadbolt problem are fixed. Before importing, confirm the system accepts "lockset" in both a redirect and a one-way rule; the procedure is unclear.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every rule works when run against the catalog, meets the importer's conditions, and returns exactly the result counts stated in the workbook. | The rules file meets every import condition, and the results-after counts match when the rules are run against the catalog. | The rules file is ready to import, and every result count I re-ran against the catalog matched what the workbook says. |
| What holds it back | It never says how many failed searches the new rules will fix, and many rule notes just say "Nov review". | It gives no short overview of the main changes, and the notes in the rules file are terse. | There is no short summary of what matters most or how far the rules should cut empty searches, so the manager must work that out. |
| Why this grade | The rules file can be imported as supplied, all search groups over the cut-off are decided correctly, and the deadbolt problem is settled with evidence. Most professionals would slip somewhere in rules this interdependent. | I rebuilt the store search and ran every rule. The file would import cleanly, the failed searches now find the right goods, dead links are fixed, the deadbolt problem is settled and Purchasing's list is complete. | Rebuilding the store search showed the rules work as claimed, cutting empty searches from 3,361 to about 1,030. Dead pages are fixed, the deadbolt problem is settled and Purchasing's list is complete. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the search: the rules pass the import checks and give the results claimed. The review covers every sheet and settles deadbolt. The "lock box" slip affects five searches a month, too few to hold it back.
- **Nothing** (counts). I re-ran all 778 searches and the figures hold: failed searches fall to about 7.7%, and the rules file meets the import checks. The "lock box" slip affects five searches a month, and the loss is disclosed.
- **Nothing**. I re-ran all 778 search terms against the new rules and the figures held. The redirects I checked reach live pages or products. The "lock box" remark is slightly wrong but concerns five searches, below the review's own cut-off.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message and workbook say "lock box" was showing one unrelated item, so losing it costs nothing. In November all 5 searches led to a click on that item, a deadbolt box strike, and one to the cart. The new rules make it show nothing. *(fact or figure)*

The verdict: The rules file and review workbook are accurate and ready to use: the new rules cut empty searches from 24.9% to about 7.7%, as claimed. The one slip is calling the \"lock box\" result unrelated when customers clicked it every time, which affects five searches a month.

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
| What it does best | The rules file works as supplied: every group of 10 or more failed searches is fixed or sent to Purchasing, with result counts that check out. | The rules file can be imported as it stands, and every rule was tested against the catalog using the store's own search logic. | The rules file is ready to import, follows the written procedure, and cuts empty searches from 24.9% to about 7.7%, which I confirmed by rerunning the searches. |
| What holds it back | It calls the "lock box" result unrelated, though all five searchers clicked it, and the new rules leave that search showing nothing. | It plays down the loss of "lock box" results, though all five of those November searches led to a click. | It dismisses the "lock box" result as unrelated, though all five November searches led to a click on it. |
| Why this grade | I rebuilt the search and the counts I checked matched. The file can be imported as it stands, cuts failed searches from 24.9% to about 7.7%, settles the deadbolt question and fixes two dead redirects. Only a trivial slip remains. | It fixes most failed searches, settles the deadbolt question, catches two redirects to dead pages and gives Purchasing a complete list. Most professionals would miss a few of these or submit a rule the importer rejects. | Both files can be used as they stand. The rules work when tested against the catalog, dead pages and the deadbolt problem are fixed, and Purchasing's list is complete. Most professionals would miss or break something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the WS-07 search and ran all 778 November terms: 777 matched the export. The one miss, 'push to exit button', came from how my script broke a tie, not from the submission.
- Summary November row: 13,471 searches, 3,361 zero-result, 1,696 redirected, 4,173 with a click and 1,018 with add to cart all match the export. The June to October rows match the October workbook.
- Ran the new rules on November volumes: 2,338 zero-result searches are answered and the rate falls to about 7.7%, as the message says.
- Zero results sheet: every group total matches the export, and every Results after count or Redirect matches my run.
- Low clicks sheet: all 11 terms that meet the cut-off are listed and none is missing. The 113 of 127, 24 of 40 and 11 of 39 counts are right.
- Import file: notes are within 60 characters, there are no more than 12 terms per rule, updates restate the full rule, and every redirect goes to a Live page or an Active product.
- Discontinued numbers: all four redirects go to the replacement named in the catalog.
- Dead redirects: R-020 (37 of 47 left the site) and R-028 (68 of 88 left) are confirmed and now point to live pages.
- Not carried sheet: totals and October replies are correct, and the backordered floor closers, KP-COL and RA-MH24 are confirmed in the catalog.
- Rule count of 36 new, 8 updates and 1 deletion is confirmed.
- Looked at three of the seven page images (Zero results, Existing rules, Not carried): nothing was cut off or unreadable.

Inspector 2:

- Rebuilt the WS-07 search in code and ran all 778 November terms under the live rules: every term matched the export, except one where my own overlap handling picked the wrong phrase ('push to exit button').
- Recalculated the November summary from the export: 13,471 searches, 3,361 zero-result, 1,696 redirected, 4,173 clicks and 1,018 add-to-carts all agree. The formulas and the earlier months are right.
- Applied the 36 ADD, 8 UPDATE and 1 DELETE rows and re-ran all terms: 2,338 zero-result searches are answered and the rate falls to about 7.7%, as the message says.
- Re-added every group on the Zero results and Not carried sheets: all totals and search terms match the export.
- Checked every Results after figure on the Zero results sheet against the catalog under the new rules: all match, including deadbolt 14, US26D 73, US10B 92 and panic bar 49.
- Rebuilt the Low clicks list (25 or more searches, at least one result, under 15% clicks): the same 11 terms, with correct rates and causes.
- Checked the import file: UPDATE rows restate the full rule, no more than 12 terms, notes within 60 characters, no term repeated between rules of the same class, and every redirect goes to a Live page or an Active product.
- Checked discontinued items: the TK-310, BR-440, HX-1580 and KP-45-ST redirects match the replacements named in the catalog.
- Checked the remaining zero-result terms for missed groups of 10 or more: found none that clearly should have been decided. The below-cut-off counts listed are right.
- Checked stock on searches where every result is backordered: floor closer is the only one with 10 or more searches, and it is on the Not carried sheet.
- Checked the exit figures quoted for R-020, R-028, hinge and door closer: 37 of 47, 68 of 88, 22% and 19% all agree.
- Looked at page images of the Summary, Zero results, Low clicks and Not carried sheets: readable and consistent with the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. November summary row: 13,471 total searches; 3,361 zero-result (24.9%, against 7.9% in October); 1,696 redirected; 8,414 with results; 4,173 with a click (49.6%); 1,018 with add to cart (12.1%). Straight sums of the export using the WS-07 definitions.
   - The work **agrees**
2. Largest zero-result groups needing rules (searches): pushbutton/keypad lock names 255; weatherstripping/door seal/gasket 237; mag lock/magnetic lock 230; crash bar/panic hardware 166; automatic/handicap door opener 127; door closure 116; kickplate 93; us26d 69; dead bolt 68; hydraulic/automatic door closer 67; us10b 66; piano hinge 65; doorstop/door stopper 64; ic core 61; lockset 48. Grouping may vary slightly. Targets are the words the listings use: pushbutton lock (8 products after), gasketing (12), electromagnetic lock (8), exit device (49), low energy operator (9), kick plate (15), deadbolt (14 once R-003 is gone), continuous hinge (10), sfic core (10).
   - The work **agrees**
3. Crash bar and panic hardware terms go into an UPDATE of R-001 that restates exit device|panic bar, because WS-07 bars a second rule on the same group. 'push bar' (96 + 41 + 28 searches, 5% to 7% click rate) returns only 4 storefront Push Bar and Pull Sets, while customers want exit devices. Best as a separate ONEWAY to exit device, so that panic bar searches do not pick up the pull sets.
   - The work **agrees**
4. Deadbolt is settled by removing R-003 (SYNONYM lock|latch|deadbolt). It makes 'deadbolt' return 127 products with a 7.6% click rate (9 of 118). After deletion it returns 14. No November search of 10 or more falls to zero as a result.
   - The work **agrees**
5. Other low-click terms (25+ searches, under 15%): door lock 163 at 9.8% and door locks 57 at 12.3%, redirect to /locks/; door stop 104 at 10.6% and door stops 48 at 10.4%, redirect to /door-stops-holders/; closer arm 39 at 12.8%, redirect to /closer-arms-parts/; floor closer 31 at 6.5% shows the right 2 items but both are backordered, so no rule and a line for Purchasing.
   - The work **agrees**
6. Two live redirects go to unpublished pages: R-028 (clearance, sale, closeout; 88 searches, 68 exits) must be updated to /clearance/, and R-020 (automatic door bottom, auto door bottom; 47 searches, 37 exits) to /door-bottoms-sweeps/.
   - The work **agrees**
7. Finish codes are not searchable, so they must map to title wording or BHMA numbers: us26d/26d to satin chrome (626 and 652 on hinges); us32d/32d to satin stainless (630); us10b/10b to dark bronze (613 and 640 on hinges). Mapping us26d to 626 alone leaves 'us26d hinge' at zero. TK-310 is discontinued and redirects to /p/tk-330-626.
   - The work **agrees**
8. Not carried, no rule: Schlage 64, Von Duprin 59, barn door 54, LCN 48, hollow metal doors and frames 47, smart lock 37, cabinet hinges 35, padlocks 35, garage door 33, patio/sliding door 30, black hinges 30 (no 622 hinge in the catalog), door window/vision lite kits 24, screen/storm door 19; plus backordered floor closers.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
