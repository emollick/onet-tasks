# Complete the October website link check

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21701

> **O\*NET task:** Identify or maintain links to and from other Web sites and check links to ensure proper functioning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix outside links on two web pages, redirect retired addresses that other sites still use, and log every change and correction request. |
|:---|:---|
| Employer (invented) | Coyote Peak Technical Sales, Inc. (electronics manufacturers' representative), San Jose, CA |
| To hand over | Two corrected HTML pages, updated redirect file and Excel link log |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Isabella Franklin, Director of Marketing <ifranklin@coyotepeaktech.com>  
> **To:** Emeka Weaver, Web Designer <eweaver@coyotepeaktech.com>  
> **Cc:** Jeanette Kealoha <jkealoha@coyotepeaktech.com>  
> **Date:** Wednesday, October 14, 2026  
> **Subject:** October link check: line card and resources pages
>
> Dear Emeka,
>
> The link checker ran on Monday, and I would be grateful if you would complete the October link maintenance from its results. Please bring our outside links up to date, and see that links to us from other sites reach the right pages.
>
> Attached are the current line card and resources pages, the server's redirect file and our sitemap, both link reports, and the link maintenance standard. Jeanette's workbook lists our principals, the notices they have sent since July, and what she found on Tuesday when she opened the doubtful links by hand. Two changes deserve particular care: Veltrane Microwave is no longer a principal, and Tamsin Display Technology joined us on October 1.
>
> By the end of Friday, October 16, please send me:
>
> 1. The corrected line-card.html and resources.html, ready to upload.
> 2. The updated redirect file, as htaccess.txt.
> 3. The October link log, as an Excel workbook in the form the standard sets out. I shall write to the other sites myself from its second sheet, so each row there should give me the contact, the page and the exact address we want them to use.
>
> Please leave the design and wording of the two pages as they are, apart from what the link changes require. The files will go live on Monday morning, before Vernon Nelson begins his fall review meetings with the principals.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Isabella Franklin  
> Director of Marketing  
> Coyote Peak Technical Sales, Inc.  
> San Jose, California

Files that came with it ([all of them as text](inputs-as-text.md)):

- [htaccess.txt](inputs/htaccess.txt) · text, 2 KB
- [inbound\_links\_2026-10-12.csv](inputs/inbound_links_2026-10-12.csv) · CSV table, 11 KB
- [line-card.html](inputs/line-card.html) · web page, 19 KB
- [link\_maintenance\_standard.docx](inputs/link_maintenance_standard.docx) · Word document, 38 KB
- [outbound\_links\_2026-10-12.csv](inputs/outbound_links_2026-10-12.csv) · CSV table, 23 KB
- [principal\_web\_contacts.xlsx](inputs/principal_web_contacts.xlsx) · Excel workbook, 13 KB
- [resources.html](inputs/resources.html) · web page, 15 KB
- [sitemap.xml](inputs/sitemap.xml) · XML, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [htaccess.txt](output/htaccess.txt) · text, 3 KB
- [line-card.html](output/line-card.html) · web page, 19 KB
- [link\_log\_2026-10.xlsx](output/link_log_2026-10.xlsx) · Excel workbook, 13 KB
- [resources.html](output/resources.html) · web page, 13 KB

line-card.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="line-card.html, page 1" width="300"></a>

resources.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="resources.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Isabella,
>
> The two corrected pages, the updated redirect file and the October link log are ready for Monday. I could not open outside sites or run the redirect file on the live server from here. I checked every address against the reports, notices and sitemap, and traced each redirect rule on paper.
>
> **What changed**
> - **Our links:** 39 were changed, 11 removed and 3 added.
> - **Veltrane and Tamsin:** Veltrane is off both pages. Tamsin has a card with the approved copy and a place in the jump list. The count stays at 25 manufacturers: one left and one joined.
> - **Links removed with no replacement:**
>   - Brandt-Loomis cross-reference
>   - Fenwick sizing tool
>   - Everline galvanic chart
>   - Boardwright calculator
>   - West Coast Test and Measurement Group
> - **Halvorsen Components:** this entry is also gone, as Vernon asked. Trident Valley was already listed.
> - **Redirects:** every retired address that another site still links to now reaches a current page in one step. I also corrected two old rules. One sent the team page to an address that no longer exists, and the other went through a second retired address.
> - **Requests for you to send:** there are 22: 17 to change a link, 4 to add one (Ashgrove, Ridgefield, Sable River, Tamsin) and 1 asking Veltrane to remove our listing. As the standard directs, I left out the trade press articles and automated listing sites.
>
> **Before Monday**
> 1. **Please have someone click the 14 new addresses that came from principals' notices.** The checker tested only the old ones. They are the rows with "notice of" in the Reason column that have a new address. The Ashgrove core loss PDF matters most, because I built its address from their statement that file names stay the same.
> 2. **Please confirm that Vernon's reissued PDF line card is on the server.** Our sitemap still dates that file February 16, so it may still list Veltrane. The line card page links to it, and so will the redirect from the old 2024 PDF. Please hold the Trident Valley request until it is posted.
> 3. **Please check our RF & Microwave product page for Veltrane.** It was not among my files, though the sitemap shows it was updated October 1.
>
> **When writing to the other sites**
> - **Sable River:** look at their locator page first. Their site was too slow for the outbound check, so our listing may have been missed.
>
> **Assumptions**
> - I took `/about/team.html` as the replacement for the old people page, based on the sitemap.
> - I left Tolland's new price book portal off the pages because it is for reps only.
> - I dated the redirect file October 16. It needs to be uploaded as `.htaccess`.
>
> Files are in output/:
> - line-card.html
> - resources.html
> - htaccess.txt
> - link_log_2026-10.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both pages, the redirect file and the log match the link reports, principals' notices and house standard. Veltrane is gone, Tamsin is in, the count of 25 is right, and the requests to other sites are ready to send.
- **Nothing** (counts). Every broken, moved or outdated link was handled correctly on both pages. Veltrane is gone, Tamsin is in, old addresses lead straight to working pages, and the log gives Isabella everything she needs to write.
- **Nothing**. Every outdated link is corrected or removed as the company's standard requires, the departed and new manufacturers are handled properly, old addresses forward correctly, and the request list gives contacts and exact addresses ready for writing.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both pages, the redirect file and the link log follow the company's standard, the supplier notices and the hand checks, including the easily missed cases. The log matches the page changes row for row. No mistakes were found, and the files are ready to upload.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every link, redirect and outside request follows the standard, including traps such as session IDs, hidden "not found" pages and chained redirects. | Every link, redirect and request follows the written standard, including the traps: superseded PDFs, chained redirects, tracking codes and principals who do not link back. | Every link, redirect and outreach request follows the standard correctly, including the easily missed cases such as stripped session IDs, superseded PDFs and redirect chains. |
| What holds it back | There is no short cover note drawing out items to watch, such as the line card PDF that is still to be reissued. | No short cover note pulls out the few items needing her attention, such as the pending PDF line card; these sit in the log's notes. | There is no short cover note, so points like waiting for the reissued PDF sit only in the log's note column. |
| Why this grade | I checked the pages, redirects and log against the reports and notices and found no errors. The files can go live as they are, and the director can write her requests straight from the second sheet. | The pages, redirect file and log can be used as they are. I found no wrong address, missed link or missing request, where most professionals would slip on at least one or two of these many small rules. | Both pages, the redirect file and the log can be used as delivered. I found no wrong or missed links across roughly a hundred checked, where most professionals would slip on a few. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every link change, removal and redirect matches the reports, notices and house standard. Veltrane is gone, Tamsin is correctly added, and the request sheet is complete. The suggested pre-launch clicks are sensible precautions, not repairs.
- **Nothing** (counts). Every link change, redirect and request matches the reports, notices and company standard. The departed company is gone, the new one is correctly added, and the covering message flags the few things only the client can confirm.
- **Nothing**. Every link change matches the reports, notices and house standard. Veltrane is gone, Tamsin is in, old addresses forward in one step, and the request sheet is ready to write from. The suggested pre-launch checks are sensible precautions, not repairs.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both pages, the redirect file and the link log follow the company's standard, and every address matches the reports and notices. The covering message says plainly what could not be tested and what to check before Monday. No mistakes were found.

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
| What it does best | Every link, redirect and request matches the reports, notices and standard, including the traps such as superseded PDFs, fake "OK" pages and redirect chains. | Every link change, redirect and outreach request follows the reports, notices and house standard, including the traps most people would miss. | Every link, redirect and outreach request follows the standard correctly, including the traps such as session IDs, superseded PDFs and fake "not found" pages. |
| What holds it back | New addresses and redirect rules were never tested live, so someone must click 14 links before Monday's upload. | Redirects were only traced on paper, and the new addresses from principals' notices are left for someone else to click before Monday. | New addresses and redirects were not tested live, so someone must click 14 links before Monday; the message says so openly. |
| Why this grade | All four files can be used as delivered. I found no wrong address, missed link or missing request, where most professionals would slip on a few. The message also flags the PDF line card that may still list Veltrane. | All three deliverables are complete, correct and ready to use. The log gives exact contacts and addresses, and the message flags real risks such as the outdated PDF line card. Most professionals would miss a few of these details. | All 53 link changes, the redirects and the 22 requests match the source records, with no error found. It also warns that the PDF line card may still list the departed manufacturer. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every outbound row (122) with the checker report, notices and hand check: each keep, change and removal follows the standard, including the 302s kept and the sid and utm parameters stripped.
- Diffed both HTML pages against the originals: only link-driven edits, the Tamsin card, the Veltrane removal and the October 12 checked date. No stray wording or design changes.
- Line card: 25 cards and 25 jump entries, alphabetical, all anchors resolve, and the Tamsin copy matches the approved text.
- Outside links: all have target and rel attributes, and "(PDF)" appears only on links that open a PDF.
- Ran htaccess.txt on a local Apache with the sitemap's pages: every address in the inbound report, plus the other old rules, reached a 200 page in at most one redirect.
- Reconciled the Our links sheet with the HTML: 39 changed, 11 removed, 3 added. Old and new addresses and link text match, and notice dates are correct.
- Rebuilt the requests list from the inbound report and contacts workbook: 17 change, 4 add, 1 remove. Contacts, pages, addresses and quoted link text all match. Press, directory sites and lost links are correctly left out.
- Checked the claims in message.md (counts, 14 unique notice addresses, the two corrected old rules, the February 16 PDF date, the October 1 RF page date): all true.
- Viewed the rendered pages and pages 1 and 4 of the log: nothing overlapping or cut off in a way that loses information.

Inspector 2:

- Compared both HTML pages line by line with the originals: every change traces to the outbound report, a principal notice or the October 13 hand check. No stray edits found.
- Checked every outbound row against the standard: 302s, timeouts, certificate errors and 403/429 links that open by hand were kept. 301/308 links were moved to the final address, with sid and utm parameters removed.
- Veltrane no longer appears on either page. The Tamsin card has the approved copy, links and category, in alphabetical order. There are 25 cards and 25 jump entries, all anchors resolve, and the count of 25 is right.
- Markup: every outside link has target and rel, '(PDF)' appears exactly on links ending in .pdf, and both 'last checked' dates read October 12, 2026.
- Our links sheet: 53 rows (39 Changed, 11 Removed, 3 Added) match the actual differences between the old and new pages, and match the message.
- Redirect file, traced by reading (Apache not available): every retired address in the inbound report has a rule to a sitemap page in one hop. The people.html and norcal.html chains are fixed.
- Requests sheet: 22 rows (17 Change, 4 Add, 1 Remove). Contacts, pages and current addresses match the workbook and inbound report. Trade press, automated listings and lost links are correctly left out.
- Checked all active principals for an inbound link from their locator page: only Ashgrove, Ridgefield, Sable River and Tamsin lack one, as listed.
- Message claims (14 notice-supplied addresses, PDF line card dated February 16, RF page updated October 1, go-live October 19) all check out.
- Viewed the rendered line card page and log pages 1 and 4: no overlapping or missing content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Links on our pages: of 122 outside links checked, 39 are changed (23 on line-card.html, 16 on resources.html) and 11 removed (5 and 6); 3 are added for Tamsin. 72 are left as they are, so the pages end with 114 outside links and the first log sheet has 53 rows. Follows from the checker report, notices and hand check under section 2 of the standard.
   - The work **agrees**
2. Removed, line card: all 3 Veltrane links (whole card and jump-list entry), Brandt-Loomis cross-reference, Fenwick sizing tool. Removed, resources: Veltrane link budget calculator and AN-31, Boardwright trace width calculator (domain for sale), Everline galvanic chart, Halvorsen Components, West Coast Test and Measurement Group.
   - The work **agrees**
3. Addresses that a plain redirect or status check gets wrong: Pellworth CAD goes to /interconnect/library/cad on pellworthgroup.com, not the group home page; Norvick AC-DC loses ?sid=; Power Design West loses its utm\_ parameters; Lockhart relay selector (200 with a not-found title) goes to /relays/select; Ostrander flange reference goes to Rev. E and Ridgefield cross-reference to 2026 although the old PDFs still open.
   - The work **agrees**
4. Kept unchanged: 302 redirects (Ostrander catalog, Hallam UN 38.3, Bay Area RF and Microwave Expo) and links the checker could not open but the hand check could (two Tessaly, Corvane configurator, two Sable River, four Merrow, three Everline, Guadalupe River, Monterra).
   - The work **agrees**
5. Page edits beyond addresses: Tamsin card goes between Lockhart and Tolland with three links and the approved copy, plus a jump-list entry after Stavely; the count stays at 25 manufacturers (25 - 1 + 1); '(PDF)' is dropped from the Dunmore design guide on both pages because v5 is a web page; both 'Links last checked' dates become October 12, 2026, in text and datetime.
   - The work **agrees**
6. Nine dead addresses need redirects: /linecard.html to /line-card.html; /reps/nevada.php to /territory/northern-nevada.html; /products.php?cat=power to /products/power.html; /products.php?cat=emi to /products/thermal-emi.html (both need a query-string condition); /about/people.html to /about/team.html; /rfq.php to /request-a-quote.html; /downloads/CPT\_LineCard\_2024.pdf to /downloads/coyote-peak-line-card.pdf; /news/open-house-2022.php to /news/; /news/kestrel-appointment.php to /news/kestrel-rf-appointment.html.
   - The work **agrees**
7. Two existing redirect rules must be corrected: /team.php points at a page that no longer exists and should go to /about/team.html; /norcal.html takes two hops and should go straight to /territory/northern-california.html.
   - The work **agrees**
8. Second log sheet has 22 requests: 17 Change (Brandt-Loomis x2, Kestrel x2, Lockhart, Norvick, Corvane, Fenwick, Caldbeck, Quillon, Whitlow, Ostrander, Ambrose, Bayshore, Trident Valley, Monterra, NCERC), 1 Remove (Veltrane) and 4 Add (Ashgrove at its Lindholm locator page, Ridgefield, Sable River, Tamsin) using the Northern California territory page. Lost links, trade press articles, automated listing sites and http:// links get no request.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
