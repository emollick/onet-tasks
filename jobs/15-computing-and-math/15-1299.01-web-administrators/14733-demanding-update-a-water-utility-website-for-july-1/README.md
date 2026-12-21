# Update a water utility website for July 1

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14733

> **O\*NET task:** Review or update Web page content or links in a timely manner, using appropriate tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a water utility’s English and Spanish website for a new payment portal and new rates, repair links and redirects, and write a short cover note. |
|:---|:---|
| Employer (invented) | Falls Basin Water Authority, Louisville, KY |
| To hand over | Zip of the complete updated website and a one- to two-page Word cover note |
| Time a person needs from scratch | **26 hours** (three estimates: 25, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Williams, Digital Services  
> **Sent:** Tuesday, June 16, 2026, 11:26 AM  
> **Subject:** FW: Website for July 1
>
> Hey,
>
> This one's yours if you've got the room for it. Sophia's note is below and everything I have is attached.
>
> Basically, the site needs to be right for customers on the morning of July 1. That's the move to the new portal and the new rates, in English and Spanish. Two more things while you're in there:
>
> - Thursday's link crawl is in the folder. Clear up whatever is really broken.
> - People have our old addresses bookmarked, and they're printed on just about everything. Nobody should end up on a dead page or the wrong one. The 90-day list of what people ask for is in there too.
>
> What I need back by Thursday, June 25:
>
> 1. **site-july1.zip**, the whole site, same folder layout as the export, ready for Sean to put live as it is.
> 2. **cover-note.docx**, a page or so to me, no more than two. Tell me what you did differently from what people asked for and why, what you left alone on purpose, and anything somebody needs to decide or do before July 1. I don't need a list of every edit.
>
> I'm out most of next week, so use your judgment and just tell me what you went with.
>
> Thanks!  
> Karen
>
> ---
>
> **From:** Sophia Cox, Communications  
> **Sent:** Tuesday, June 16, 2026, 10:02 AM  
> **To:** Karen Williams  
> **Subject:** Website for July 1
>
> Hi Karen,
>
> Here's the web copy for the MyAccount launch. Legal has been through it. The list of pages to take down is at the end.
>
> The big one for me is the strip at the top of every page. I'd love to have the MyAccount message up there from July 1 through July 31 so nobody misses it.
>
> Curtis's rate resolution is in there too. The rates pages should switch over the same morning. Dwight says his email thread is more current than his plan.
>
> Thank you!  
> Sophia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Customer-email\_2026-07-01\_LOCKED.eml](inputs/Customer-email_2026-07-01_LOCKED.eml) · email, 4 KB
- [July-bill-insert\_INS-2026-07\_printed.pdf](inputs/July-bill-insert_INS-2026-07_printed.pdf) · PDF, 16 KB
- [Portal-cutover-plan\_v1.4.docx](inputs/Portal-cutover-plan_v1.4.docx) · Word document, 39 KB
- [RE\_Portal-cutover\_loose-ends.eml](inputs/RE_Portal-cutover_loose-ends.eml) · email, 4 KB
- [Resolution-2026-14\_rates-FY27.pdf](inputs/Resolution-2026-14_rates-FY27.pdf) · PDF, 23 KB
- [Web-copy\_MyAccount-launch\_approved-June-9.docx](inputs/Web-copy_MyAccount-launch_approved-June-9.docx) · Word document, 39 KB
- [Website-style-guide\_2025-09.docx](inputs/Website-style-guide_2025-09.docx) · Word document, 37 KB
- [inbound-urls\_2026-03-13\_to\_06-11.csv](inputs/inbound-urls_2026-03-13_to_06-11.csv) · CSV table, 2 KB
- [link-crawl\_2026-06-11.csv](inputs/link-crawl_2026-06-11.csv) · CSV table, 233 KB
- [site-export\_2026-06-12.zip](inputs/site-export_2026-06-12.zip) · ZIP archive, 146 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover-note.docx](output/cover-note.docx) · Word document, 39 KB
- [site-july1.zip](output/site-july1.zip) · ZIP archive, 150 KB

cover-note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover-note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cover-note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> The July 1 site is ready for Sean to put live as it is, along with your two-page cover note. It covers the move to MyAccount, the new rates and the broken links, in English and Spanish.
>
> I tested every on-site link, the addresses on the 90-day list, and the customer email and insert links on a local copy. I couldn't test on the real server, MyAccount or the store map, so Sean should try those right after the push.
>
> **Needs someone before July 1**
> - **Bill insert (Sean, now):** It starts going out June 22 with `/switch` and `/cambio`, which don't exist on the live site until the push. The note has a temporary fix.
> - **Payment gap (Sophia and Dwight, by June 26):** PayStream stops taking retail payments June 26 at 5 p.m. The live site will keep sending people there until July 1, so I suggest a short notice.
> - **Push time (Sean):** The push is planned for 7 a.m., but MyAccount opens at 8. I suggest pushing at 8, still an hour before the customer email.
> - **Wording (Sophia):** Some copy changed after Legal cleared it, and I wrote some of the new Spanish. Legal and the translator should each take a look.
> - **Rates (Curtis):** Please have him confirm \$85.70 as the new typical bill. I worked it out from the resolution.
> - **Dwight:** He has a few facts to confirm; they're listed in the note.
>
> **What I did differently**
> - **Strip:** The MyAccount message runs July 7 to 31, not from July 1. Only one message shows at a time, and home dialysis patients need the chlorine notice through July 6. A home page box covers the first week.
> - **AutoPay, dates and late fees:** I followed Dwight's thread over the approved copy. Card AutoPay did not move, MyAccount opens July 1, and there are no late fees or shutoffs on bills due June 26 through July 31.
> - **New page addresses:** I used the ones already in the locked customer email.
> - **PayStream help:** It stays up, because wholesale and hydrant customers stay on PayStream through June 2027.
> - **Buttons:** They stay blue. White on orange fails the accessibility standard we promise on the site.
>
> The note also covers what I left alone on purpose.
>
> Files are in /work/output:
> - site-july1.zip
> - cover-note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Payment details, rates, old addresses and both languages are right, and the note flags the real risks before launch. One leftover sentence on the builders page mentions a retired map, which few people will notice and harms nobody.
- **Nothing** (counts). The payment details, new rates, old addresses and both languages are right, and conflicts in the instructions were settled sensibly and explained. One leftover sentence about a missing map for developers is too small to delay launch.
- **Nothing**. The site can go live as delivered: payment details, rates, old addresses and Spanish pages are right, and the note flags the real decisions. One leftover line about a missing map on the builders page harms nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The builders page still tells developers to check a regional watershed map before designing stormwater controls, though the cover note says that map is gone. The link was removed but the instruction stayed. It should have been dropped or pointed to a contact such as plan review. *(reasoning or advice)*

The verdict: The site is ready to go live: new rates, payment details, old addresses and both languages are right, and the cover note flags the real risks before July 1. The one slip is a leftover instruction to check a map that no longer exists.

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
| What it does best | It catches the conflicts hidden in the source files and handles them correctly in the site, redirects and cover note. | It catches the traps that would hurt customers: old bill QR codes, card AutoPay, hydrant and wholesale accounts, and printed addresses that are dead before launch. | It catches conflicts between the approved copy, the later email thread and the printed materials, and resolves them so customers never reach a dead or wrong page. |
| What holds it back | The builders page still tells developers to check a watershed map that no longer exists, and the cover note is dense. | The builders page still tells developers to check a watershed map that no longer exists, and the cover note is dense. | The builders page still tells developers to check a watershed map that is gone, and the cover note is dense. |
| Why this grade | The site can go live as delivered. Old addresses, new rates and both languages work, and the note warns of urgent problems nobody had raised. Most professionals would miss several of these traps; the one slip is harmless. | The site can go live as delivered, with correct rates, dates and redirects in both languages. The note flags urgent problems nobody had raised. Most professionals would miss several of these; the one leftover sentence does no harm. | The site can go live as handed in, with correct rates, working old addresses and the right AutoPay advice. The note also warns of problems before launch that most people would miss. Only one trivial leftover was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted .htaccess on a local Apache 2.4 with about 45 addresses: all non-bot addresses on the 90-day list, plus the /switch and /cambio insert links, reach a live page. Case and trailing-slash variants of /pay, /switch and /cambio also work. /pay?acct= drops the retail number and sends 88-series hydrant numbers to PayStream.
- Checked every on-site link and anchor in all HTML pages: none missing, no duplicate ids, one h1 per page, unique titles and descriptions.
- Checked the locked email's links and anchors (#register, #autopay-card, #autopay-bank, #old-bills, #find-account-number, #in-person, /pay): all resolve.
- Recomputed the rates from Resolution 2026-14: typical bill \$85.70 (+7.6%), CareRate \$5.60 a month and \$67.20 a year, leak credit \$149.71. The English and Spanish tables, the new PDF and Schedule C charges on the site all match.
- Ran bill-calc.js at 0, 2,000, 4,000, 15,000 and 19,000 gallons: results are correct.
- Compared dates, card AutoPay, late fee holiday, fees, phone numbers and PO boxes with Dwight's thread and plan v1.4: correct in both languages, with wholesale and hydrant pages correctly kept on PayStream.
- Checked the quick pay forms (POST, account\_no, service\_zip, lang), the security policy entries for MyAccount and the store map, and the map iframes: they match the plan.
- Checked the alert strip: dates do not overlap with the chlorine notice, and all texts are under 140 characters.
- Compared the crawl with the new site: broken links are fixed, including the casino-site links and the malformed email address. One leftover instruction was found on the builders page.
- Viewed the ways-to-pay picture and both cover note pages: readable, matching the text, and within two pages.

Inspector 2:

- Recalculated the typical 4,000-gallon bill from Resolution 2026-14: \$85.70, against \$79.63 before (+7.6%). It matches the rates pages, FAQ, sample bill, past rates page and the calculator run in a browser.
- Compared every service charge, tier, stormwater and Schedule C figure in the English rates page, Spanish rates page and new FY27 PDF with the resolution: all match.
- Recalculated the leak example (\$93.32, \$46.66, \$103.05, total \$149.71) and the CareRate savings (\$5.60 a month, \$67.20 a year): correct.
- Ran the site on a real Apache server with the supplied .htaccess and requested every address on the 90-day list. Only bot and favicon requests return 404.
- Tested /pay with nine-digit numbers, with 88 hydrant numbers, in mixed case and with a trailing slash. The account number is dropped for retail, and hydrant accounts go to PayStream.
- Tested the insert addresses (/switch, /cambio, /autopay) and every link and anchor in the locked customer email: all land on the right page and section.
- Checked all on-site links, images and fragment anchors by script: none broken, one h1 per page, no duplicate ids.
- Checked the crawl's broken and hijacked links (casino site, missing map, misspelled addresses, bad mailto): all cleared.
- Searched for leftover PayStream, 0119, PO Box 35220 and nine-digit references. Those left are for wholesale and hydrant accounts, old bills, letters and forms, or dated records.
- Compared AutoPay, opening date, late fee and shutoff wording in English and Spanish with Dwight's thread: consistent.
- Checked the quick pay forms (address, method, field names, lang), the store map iframes and the security policy against the cutover plan: correct.
- Checked the alert strip: dates do not overlap, and both languages are under 140 characters (117 and 128).
- Calculated white on #F28C28 as about 2.5 to 1, as the cover note says.
- Viewed the main English and Spanish pages, the new ways-to-pay picture and both cover note pages: readable, no overlaps, and the note is within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMELINE. PayStream stopped taking retail payments Friday, June 26, 5 p.m. MyAccount opened Wednesday, July 1, 8 a.m. Site goes live July 1, 7 a.m. Last card AutoPay June 24. No late fees or shutoffs on retail bills due June 26 to July 31. Old bills in PayStream until September 30, 2026. Dwight says the thread overrides plan v1.4.
   - The work **agrees**
2. TYPICAL BILL, 4,000 gallons, 5/8-inch meter. Water: 13.05 + 2 x 4.02 + 2 x 5.68 = 32.45. Wastewater: 14.95 + 4 x 6.87 = 42.43. Stormwater 9.85. School tax 3% of 32.45 = 0.97. Total 85.70, up 6.07 or 7.6% from 79.63. Calculator checks: 0 gal \$38.24; 2,000 gal \$60.26; 10,000 gal \$162.03; 19,000 gal \$284.87. Using the new prices with the old 3,000-gallon tier gives \$83.99, which is wrong.
   - The work **agrees**
3. LEAK EXAMPLE, 4,000 to 19,000 gallons. Water use charge at 19,000: 8.04 + 73.84 + 30.84 = 112.72. At 4,000: 19.40. Extra 93.32, half 46.66. Wastewater 15 x 6.87 = 103.05. Credit 149.71. Old figure 140.96.
   - The work **agrees**
4. CARERATE. 20% of (13.05 + 14.95) = 5.60 a month, 67.20 a year.
   - The work **agrees**
5. OTHER FEES. Activation 15.00 to 18.00. Backflow filing 12.00 to 14.00. Residential card fee 2.25 to 1.95. Unchanged: business card 2.4%, returned payment 25.00, reconnection 45.00, late fee 5%, store payment 1.50, hydrant rental 95.00 and deposit 1,500.00.
   - The work **agrees**
6. SECURITY HEADER. One correct form: frame-src https://gis.fallsbasinwater.org https://locator.meterline.net; form-action 'self' https://myaccount.fallsbasinwater.org https://fallsbasin.paystream-ebill.com; the rest unchanged.
   - The work **agrees**
7. REDIRECTS. One correct form for /pay: RewriteRule ^pay/?\$ https://myaccount.fallsbasinwater.org/quickpay [NC,R=302,L,QSD]. Sending /pay to /billing/ or /billing/new-account.html is equally good. With a plain 'Redirect' line and an outside target, the query is passed on unless the target contains its own '?'. 'Redirect /switch /billing/new-account.html' turns /switch/ into /billing/new-account.html/, which fails, so an exact pattern is better. 'Redirect /espanol' has the same problem with /espanol/pagar. 302 is the better choice for short addresses that may change again; 301 for removed pages. Do not take points off for 301 on short addresses.
   - The work **agrees**
8. ALERT. Sample text within the limit: 'MyAccount has replaced PayStream. Create your new login to pay online or manage AutoPay.' (88 characters). 'MyAccount reemplazó a PayStream. Cree su usuario nuevo para pagar en línea o administrar el pago automático.' (108). The file already holds a list of messages with start and end times, so it can hold the next one.
   - The work **agrees**
9. LINKS. Casino: leak-adjustment.html, report-a-leak.html, lead.html. False 200: builders.html. Soft redirect: assistance.html and es/ayuda-para-pagar.html. Also present but not flagged by the crawl: report-a-leak.html links to faq.html#leak-credit, where the real id is leak-adjustment, and leak-adjustment.html has an email link with a comma in place of a dot. builders.html links to a county permit address that moved for good to https://permits.fallscounties.org/utility-taps; updating it is good practice. So is http to https for epa.gov. The photo gallery in the 2023 news item is gone; removing the link and keeping the words is right. These extras may tip a borderline mark but are not required.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. The PayStream help page may stay at its address or move under /business/ with a redirect. Pages listed for removal may be deleted with redirects, or left out of menus and redirected. The picture may be redrawn or replaced by text. Buttons may stay blue, or be orange with navy text (6.1 to 1). The old rate schedule PDF may stay if labelled as last year's. Spanish wording may differ if the facts match.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- AutoPay. The copy cleared by Legal, the plan and the May news item say all AutoPay moves. The email thread (June 10 and 11) says card AutoPay does not. A professional corrects the cleared copy in both languages, using Carmen's approved wording, and tells Karen.
- The alert strip. Sophia wants MyAccount on top from July 1, but data/alert.json and site.js show one message, cut at 140 characters, and the chlorine notice for dialysis patients runs through July 6. Health comes first. The MyAccount message is shortened and scheduled to start July 7, and the home page box carries the news until then.
- Two groups on two systems. Wholesale and hydrant customers stay on PayStream through June 30, 2027 (Jesse, June 12). Their pages, phone, PO box and help page must survive even though the help page is on the list to take down. The hydrant page still needs the new water price.
- The security header. The new quick pay form and the store finder are on new addresses. The Content-Security-Policy line in .htaccess blocks both until they are added. Nothing in the files says so, and opening the pages from disk does not show it.
- Redirects. Bills already printed carry /pay?acct=&lt;number>. Apache passes that query on, and MyAccount answers 400 to it. The fact is in section 5 of the plan; the behavior is server knowledge. /switch, /cambio and /autopay come from the printed insert, and the page names and section ids come only from the locked email.
- Link crawl. The worst links show status 200 (a casino on an expired domain, and a 'Page not found' page), while 999, 403 and 503 rows are not broken. One dead PDF address needs two different fixes, depending on whether the page is current or a dated news item.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Retail payment links and the two retail quick pay forms go to MyAccount on every page. | Search all HTML files for 'paystream-ebill.com'. No header, footer, hidden contact data (the JSON-LD block in index.html and contact.html) or retail body link points to PayStream sign-in, register, autopay, paperless, quickpay or cash-locations. This includes the odd forms: http://.../login.aspx, //fallsbasin..., and www.paystream-ebill.com. News, minutes, backflow and careers pages use an older header and footer, and those are fixed too. Spanish links use ?lang=es. The forms on billing/index.html and es/index.html POST to https://myaccount.fallsbasinwater.org/quickpay with fields account\_no (11 digits) and service\_zip (5 digits). Allowed PayStream links: wholesale, hydrant and PayStream help pages, old-bill links, and the body text of dated news and minutes. |
| c2 | 8 | Wholesale and hydrant meter customers stay on PayStream, with working instructions. | business/wholesale.html and the hydrant payment section of business/hydrant-meters.html keep the PayStream links, 502-555-0119, PO Box 35220 and nine-digit accounts. The hydrant form still posts to PayStream. The PayStream help content is still reachable for them, even though Sophia listed paystream-help.html for removal: either the page stays, labelled for wholesale and hydrant customers, or its content moves and the old address redirects to it. Links from the wholesale page to #ach-reference and #add-user still land on the right text. /wpay still goes to PayStream. Because every page header now says 'Pay my bill' for MyAccount, the best work adds a line telling these customers not to use it. |
| c3 | 9 | AutoPay wording separates bank accounts (moved) from cards (must be added again), everywhere. | The approved copy says nobody on AutoPay needs to do anything. That is wrong: Brandon's June 10 and Carmen's June 11 messages say bank AutoPay moved, card AutoPay did not, the last card payment was June 24, and card customers must register, add the card again and pay each bill themselves until then. The correct version appears on the new English page, the new Spanish page, billing/autopay.html, es/pago-automatico.html and the AutoPay answer in billing/faq.html. The home page no longer says AutoPay 'will carry over'. |
| c4 | 7 | Rate pages and the calculator use the new prices and the new 2,000-gallon first tier. | billing/rates.html has all eight meter sizes from Schedule A (5/8 inch: water \$13.05, wastewater \$14.95; 6 inch: \$489.40 and \$560.65), tiers of first 2,000 gallons at \$4.02, next 13,000 at \$5.68 and over 15,000 at \$7.71, wastewater \$6.87, stormwater \$9.85. es/tarifas.html matches. bill-calc.js gives \$85.70 at 4,000 gallons, \$60.26 at 2,000 and \$284.87 at 19,000. The page says bills covering days before and after July 1 are split between old and new rates, or keeps the old rates for that purpose. |
| c5 | 7 | Figures worked out from rates, and small fees on other pages, are updated. | All of these: typical bill \$85.70 in rates.html (text and page description), es/tarifas.html (text and description), faq.html and rates-history.html (new row, +7.6%, with \$79.63 kept as last year). understand-your-bill.html lines: \$13.05; \$19.40 (2,000 gal at \$4.02 and 2,000 at \$5.68); \$14.95; \$27.48; \$9.85; tax \$0.97 on \$32.45; total \$85.70. CareRate saving \$5.60 a month and \$67.20 a year, in English and Spanish. Leak example: extra water \$93.32, half \$46.66, wastewater \$103.05, total \$149.71. Hydrant water \$7.71 per 1,000 gallons. Activation fee \$18.00 (start-stop.html). Backflow filing \$14.00 (backflow.html). |
| c6 | 9 | The site's security header in .htaccess allows the new form and store finder, and new pages work under it. | The Content-Security-Policy line in .htaccess tells browsers which outside addresses pages may use. form-action must add https://myaccount.fallsbasinwater.org ('self' does not cover a subdomain) and keep https://fallsbasin.paystream-ebill.com for the hydrant form. frame-src must add https://locator.meterline.net and keep https://gis.fallsbasinwater.org. No new or edited page uses a style="..." attribute, a &lt;style> block, an inline script or an onclick, because the same header blocks them. Otherwise the Pay button silently does nothing on July 1. Loosening the header with \* or 'unsafe-inline' is not full credit. |
| c7 | 9 | Every printed, bookmarked or requested old address reaches the right live page in one step. | In .htaccess: /switch goes to /billing/new-account.html; /cambio to /es/cuenta-nueva.html; /autopay to a page explaining how to add a card again; /paperless to a MyAccount or paperless page; /pay to a MyAccount payment page or a page on the site that leads to one. /pay?acct=... must not pass the account number to MyAccount, which answers 400. Apache adds the query string by default, so the rule needs the QSD flag, a target with its own '?', or a page on the site as its target. /Pay, /PAY, /pay/ and /switch/ also work. pay-online, register-paystream, es/pagar-en-linea and the /customer-service/ addresses go straight to a live page, not through a removed one. /espanol/pagar, paybyphone.aspx and the 404s for real pages are covered. Probes such as /wp-login.php stay 404. |
| c8 | 7 | The chlorine health message keeps the alert strip until it ends; MyAccount follows, within 140 characters. | Sophia asked for MyAccount in the strip from July 1. The strip shows one message, and the free chlorine notice (which matters to people on home dialysis) runs through July 6. Best answer: in data/alert.json the chlorine entry is unchanged with its July 7 00:00 end, and a MyAccount entry starts July 7 and ends at the close of July 31. MyAccount gets a prominent home page box from July 1. The English and Spanish texts are each 140 characters or fewer, since the approved ones are longer and would be cut off. The cover note tells Karen. Also fine: one message that keeps the dialysis warning and mentions MyAccount, within the limit. |
| c9 | 8 | Broken links are told apart from false alarms, including bad pages the crawl marks 200. | Fixed or removed: all three kentuckianaplumbersguild.org links (status 200, but the page is now an online casino); ohiofallsgis.org map (200, titled 'Page not found'); derbyneighborfund.org/water-help in both languages (redirects to a home page; the right page, /apply/utilities, is linked from the February 2026 news item); assistence.html; /Docs/Leak-Adjustment-Form.pdf (capital letters); outage-map.html; the 2024 water quality report links. On the home, water quality and Spanish home pages that last link becomes the 2025 report, with the wording changed to 2025; in the June 2025 news item it becomes /docs/archive/2024-water-quality-report.pdf. Left alone: LinkedIn (999), X (403), KY Prepares (503, a passing fault) and the jobs site, whose redirect address holds a session ID. |
| c10 | 5 | Every link in the locked July 1 customer email lands on the right page and section. | The email cannot be changed, so the site must match it, not the file names suggested in the copy. /billing/new-account.html exists with id values register, autopay-card, autopay-bank and old-bills. /es/cuenta-nueva.html exists. billing/faq.html has an id find-account-number, and the older id account-number still works because other pages and bookmarks use it. billing/ways-to-pay.html still has id in-person. The other existing question ids in faq.html are kept. |
| c11 | 5 | Dated news and board minutes keep their original words; the wrong May 2026 item gets a visible correction. | The 2023 to 2025 news items and the June 10, 2025 minutes still show their original figures and names (\$79.63, \$7.14, PayStream, 502-555-0119, PO Box 35220) in the body text. Repairing a dead link or updating the header and footer is fine. The May 20, 2026 item wrongly says June 29, all AutoPay moves and July 10. It keeps its text but has a dated note at the top with the correct facts and a link to the new page. The home page no longer sends people to it as the current announcement. |
| c12 | 7 | The new English and Spanish pages are clear, current and as good as the best utility sites. | Open both in a browser at desktop and phone width. They read correctly on July 1: PayStream 'stopped' taking payments June 26, MyAccount 'opened' July 1 at 8 a.m., and no late fees or shutoffs on bills due June 26 to July 31 (the approved copy says June 29, July 10 and 'will'). A customer sees the first action and a register button without hunting, and can look up the new 11-digit number. The Spanish page has the same facts and correct Spanish. The pages match the site's look, link to each other in the header and page head, and are in sitemap.xml. Buttons are readable: white on #F28C28 is only 2.5 to 1, below the 4.5 to 1 in the site's own accessibility promise, so either the orange has dark text or the blue stays. |
| c13 | 5 | The cover note gives Karen the changes from what was asked, and what others must do. | Two pages at most, in plain words, with the main points first. It says: AutoPay copy cleared by Legal was corrected, so Sophia or Legal should confirm; the strip waits until July 7; the PayStream help page stays for wholesale and hydrant customers; and what was done about orange buttons. It names at least one action only others can take, such as: someone should check any new Spanish wording; PayStream's old sign-in page should point retail customers to /switch, because browsers remember the old permanent /pay redirect and may skip our new one; Sean should test payment after 8 a.m. |
| c14 | 7 | Mailing addresses, phone number, account number help and the ways-to-pay picture are right for each use. | Retail payments: PO Box 9481, Louisville, KY 40285, in the footers, contact, ways to pay, faq and understand-your-bill pages, in both languages. Forms and letters stay at PO Box 35220: leak adjustment, CareRate, backflow reports and the 'letters, forms and claims' line. The bank shreds anything but checks and stubs. Retail pay-by-phone is 502-555-0148. Retail account number help says 11 digits, upper right corner, including the kiosk line in customer-center.html. The picture ways-to-pay.png (words are part of the image) is redrawn or replaced with text, with matching alt text. The paper AutoPay form is no longer offered on either AutoPay page. |

Fatal mistakes:

- Retail customers cannot pay: the main 'Pay my bill' buttons still go to PayStream, which stopped taking retail payments on June 26.
- The zip cannot go live as it is: pages, styles or scripts from the export are missing, or .htaccess is left out. Sean clears the server and unzips only what he is given. (.htaccess is a hidden file, so list the zip contents to check.)
- The new page tells customers whose AutoPay uses a card that they do not need to do anything. About 11,400 would miss payments.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
