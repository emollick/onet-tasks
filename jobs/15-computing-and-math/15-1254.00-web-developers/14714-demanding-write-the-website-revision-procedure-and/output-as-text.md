# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_R\_Boyd\_release\_rules.docx

[Open the file](output/Note_to_R_Boyd_release_rules.docx) · Word document, 38 KB

**To:** Raymond Boyd, Vice President, Customer Technology  
**From:** Web Developer, Customer Technology  
**Date:** April 30, 2026  
**Subject:** Your two rules for website changes, and what slips in May

**No to both rules.** The change log shows a different cause for each problem, and a limit of four changes per release deals with the one you saw. **Please tell Nathan Luna by tomorrow, Friday, May 1, that the Friday slots stay.** If the rule goes in, he gives them to the TMS team and they are gone for the quarter.

#### No releases on Fridays: no

Fridays do look worse: 9 of 42 Friday releases went wrong, against 8 of 82 on other days. But Friday releases were bigger, 5.1 changes on average against 2.9. At the same size, the day makes no difference:

| **Releases that went wrong, April 2025 to March 2026** | **Friday**    | **Other days** | **All**        |
|--------------------------------------------------------|---------------|----------------|----------------|
| **One to four changes**                                | 1 of 18 (6%)  | 4 of 70 (6%)   | 5 of 88 (6%)   |
| **Five or more changes**                               | 8 of 24 (33%) | 4 of 12 (33%)  | 12 of 36 (33%) |

Your three Fridays carried nine, ten and six changes. The rule would also cost us 8 of the 20 places left before Memorial Day. Fourteen changes have dates we cannot move, including the new bank page for invoice payments and the hazmat contact dispatch will require. Twelve places would not hold them.

#### Two approvers on every change: no

Of changes with one approver, 17 of 509 caused a failure (3.3%). With two, 11 of 205 did (5.4%). Changes that needed two waited 9.7 days on average, against 2.0, and 15 of our 42 emergencies were ordinary changes pushed through because the second signature was late.

Nobody approved the wrong liability wording in February. It was corrected on the live site on January 21, but not in the copy releases are built from, so the February 4 release put the old words back. It was wrong again and corrected again on April 9. That fix is missing from the same copy today, and the May 6 release would have undone it. It goes in first.

#### What I would do instead, from May 4

1.  No more than four changes in a release, and no two that touch the same page or script. At exactly four, 1 release in 18 went wrong. At five, 3 in 9.

2.  Before every release, a check that every fix already live is in it. It takes a minute.

3.  One approver, the owner of the page. Legal as well when the words touch liability, a service promise, a tariff or our terms.

#### What slips

**The Wichita same-day panel on the home page. Emily Burton, Marketing. From May 28 to June 3.** The 38,000 mailers carry the landing page address and an offer code, and both work from May 26, the day the mailers are posted. Nothing printed depends on the panel. Billing's month-end freeze also bars launches from May 27 to June 2, so May 28 was never open to it. The first trucks run June 1. Her launch-day news post moves to June 3 with it.

Three smaller items move from May 20 to June 5 because no outside date depends on them: the service page video block (Burton), terminal finder sorting (Homer Franklin) and the folding FAQ (Tiffany Cole).

Source: change log, 124 code releases and 714 changes. A failure is a release rolled back or corrected afterward. Emergency fixes are left out of the rates. In the approver figures, each failure counts once, against the change the log names as the cause.

## WEB-TEAM-ONLY\_do\_not\_post\_REQ-2618\_REQ-2631.docx

[Open the file](output/WEB-TEAM-ONLY_do_not_post_REQ-2618_REQ-2631.docx) · Word document, 39 KB

These two requests are left out of the posted schedule, WRP-03 and the note to Raymond Boyd. Until 2:00 p.m. on Thursday, May 28, the only people who may know are Homer Franklin, HR, Raymond Boyd, Katherine Duncan and the web developer. All times are Central. Approver for every line: Homer Franklin.

| **When**                         | **What happens**                                                                                                                                                                                                                                                                                                     | **Approval by**                                    | **Different from what was asked, and why**                                                                                                                                  |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **By Tue May 5, 2:00 p.m.**      | **Take the Joplin redirect out of main** (commit 6690cca, merged April 17). Revert it with a plain message: "Hold for later slot." Keep the branch off the server.                                                                                                                                                   | None needed                                        | Nobody asked for this. A release builds everything in main, so **the May 6 release would have sent Joplin's page to Springfield** a month early and told the whole company. |
| **Tue May 26, by 5:00 p.m.**     | REQ-2631. Notice text (from HR, ready May 22) queued on /terminals/joplin with publishAt 2026-05-28T14:30:00-05:00. Entry titled "REQ-2631" only. Not put on staging.                                                                                                                                                | Tue May 26, 2:00 p.m.                              | Queued because the freeze starts May 27. Entered as late as the freeze allows, because other CMS users may be able to see the queue.                                        |
| **Thu May 28, 2:20 p.m.**        | **Homer phones the web developer: the meeting is done. No call by 2:20, the entry is pulled** and published by hand when he does call.                                                                                                                                                                               | His call                                           | Added. A timer does not know whether a meeting ran late.                                                                                                                    |
| **Thu May 28, 2:30 p.m.**        | Notice goes live. Publish clears the page at the CDN. Read on a phone, Wi-Fi off, by 2:35.                                                                                                                                                                                                                           |                                                    |                                                                                                                                                                             |
| **Sat June 6, 12:01 a.m.**       | Page text changes to "closed; Springfield handles your freight from Monday, June 8", with a link. Queued Fri June 5, 2026-06-06T00:01:00-05:00, live 12:15 a.m. Same minute: Joplin comes out of the terminals table under /data, so the terminal finder and pickup form stop offering it. Purge that table by hand. | Wed June 3, 2:00 p.m.                              | Added. Customers need the page through the last day, and the first slot after that is Wednesday. This covers the gap. Nobody had asked for the terminals table.             |
| **Wed June 10, 10:00 a.m. slot** | REQ-2618. Redirect to /terminals/springfield-mo, sent as 301. Purge /terminals/joplin. Open on a phone: lands on Springfield.                                                                                                                                                                                        | Mon June 8, 2:00 p.m. (Homer is away June 9 to 11) | June 10, not June 5. The June 5 slot is 10:00 a.m., seven hours before the last pickup. 301 is right here: Joplin is not coming back.                                       |

**Slot count.** The June 10 slot carries two changes, not the one the posted schedule shows. Still under four.

**Weekly list.** Nothing about Joplin in the lists of May 4, 11, 18 or 26. The June 1 list may carry it.

#### To settle with Homer Franklin

1.  **When is Springfield told?** His email covers the Joplin meeting only. At 2:30 the notice is public, and Springfield staff could learn it from the website.

2.  **The redirect has been readable since April 17** by anyone who can open the code repository, Platform included, and may have been on staging. Reverting it does not remove it from the history. The request file also names Joplin in two titles. Retitle both before anyone else opens it.

3.  **Who covers if the web developer is out on May 28?** Opal Harris could do it, but only if he agrees she may be told.

## Website\_Revision\_Schedule\_May4-Jun26\_2026.xlsx

[Open the file](output/Website_Revision_Schedule_May4-Jun26_2026.xlsx) · Excel workbook, 28 KB

**Sheet: Schedule**

| Website revision schedule, May 4 to June 26, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| www.quindarofreight.com. In order of when each change goes out. All times Central. Use the filter arrows to find your request. Shaded rows ride in a release slot. Slot counts and assumptions are on the next two tabs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Goes out | Day | Central time | Request | Change | Kind | In slot count | Approver | Approval in hand by | Waits on | What is done so that visitors get it | Different from what was asked, and why | If the date is missed | Done by | Page or file | Asked by |
| 2026-05-04 | Mon | 06:00 | REQ-2603 | Claims phone hours: 7:00 to 5:00 | Content | 0 | T. Cole | 2026-05-01 14:00 | Nothing | Queued Friday with publishAt 2026-05-04T06:00:00-05:00. Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. All three pages read on a phone by 7:00 a.m. | /claims/contact added. It gives phone hours too and would have contradicted the other two pages. | Publish by hand as soon as approved. | O. Harris | /contact; /claims; /claims/contact | T. Cole, Claims |
| 2026-05-04 | Mon | 06:00 | REQ-2652 | Contact page: claims hours | Duplicate | 0 | T. Cole (with REQ-2603) | 2026-05-01 14:00 | REQ-2603 | Nothing separate. Visitors get it with REQ-2603. | Closed into REQ-2603: same page, same hours, same day. Two people editing one page is how one of them gets undone. | See REQ-2603. | O. Harris | /contact | O. Harris, Customer Technology |
| 2026-05-05 | Tue | 07:40 | REQ-2648 (1 of 8) | Weekly fuel table, May 5 | Content | 0 | H. Carr (sending the table is the approval) | 2026-05-05 07:30 | Pricing sending the table by 7:30 a.m. | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. | Hand purge added. Publishing does not clear /data at the CDN, which can go on serving last week's table for up to 24 hours. | New percentage applies from 12:01 a.m. Wednesday. That is the real deadline. | O. Harris | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-05-06 | Wed | 10:00 | ADD-01 | Carry two live fixes into the release branch | Code | 0 | S. Boudreaux (confirms the live liability wording is hers) | 2026-05-05 14:00 | Must be done before the first release on May 6 | The April 9 liability wording and the April 21 quote form fix are live but are not in the branch releases are built from. Both are copied in by Tue May 5, 2:00 p.m. Both pages are read again after the release. | Without this line the May 6 release removes both fixes and the wrong liability wording comes back. Not counted in the slot: visitors have both already. | The May 6 release does not run until it is done. | Web developer | /claims/limits-of-liability; /quote | Added. Nobody asked. |
| 2026-05-06 | Wed | 10:00 | REQ-2602 | Careers: filter jobs by terminal | Code | 1 | O. Harris | 2026-05-05 14:00 | ADD-01 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. | As asked. | Next slot with a free place. No outside date. | Web developer with Platform | /careers/openings | O. Harris, Customer Technology |
| 2026-05-06 | Wed | 10:00 | REQ-2604 | Header menu: fax out, "File a claim online" and "Find a terminal" in | Code | 1 | T. Cole | 2026-05-05 14:00 | ADD-01. MyQuindaro gets it through ADD-03. | New header published at a new address, /shared/v2/header.js, and our templates pointed to it. A new address is the only thing a browser that has the old header will fetch. On our site: within 10 minutes. | The existing file is not edited. Browsers are told to keep it for a year, so regular visitors would not see the new menu (July and October 2025). MyQuindaro does not change with it: they must point to the new address. Goes early so the portal can make its May 19 release. | Takes a place on Fri May 8. Later than that misses the portal's May 12 noon cut-off. | Web developer with Platform | /shared/v2/header.js (new); all templates | T. Cole, Claims |
| 2026-05-06 | Wed | 10:00 | REQ-2616 | Footer: suite number and switchboard | Code | 1 | R. Boyd | 2026-05-05 14:00 | Built and tested as one with REQ-2604 | Moved into the same new /shared/v2 folder as the header, so returning visitors fetch it. Within 10 minutes. | Same footer, new address. The April build changed the old file, which browsers keep for a year. | Next slot with a free place. No outside date. | Web developer with Platform | /shared/v2 footer (new); every page | R. Boyd, Customer Technology |
| 2026-05-06 | Wed | 10:00 | REQ-2620 | Tracking page: print layout | Code | 1 | T. Cole | 2026-05-05 14:00 | ADD-01 | Nothing extra. /track is never stored, and the new style sheet has a new file name. Visitors have it when the release finishes. Printed once from a phone and once from a desk. | As asked. | Next slot with a free place. No outside date. | Web developer with Platform | /track | T. Cole, Claims |
| 2026-05-07 | Thu | 09:00 | REQ-2649 | Driver resources: eleven dead links | Content | 0 | O. Harris | 2026-05-06 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. All eleven links clicked on the live page. | As asked. | Next working day. | O. Harris | /careers/driver-resources | O. Harris, Customer Technology |
| 2026-05-07 | Thu | 09:30 | ADD-04 | Dated copies of tariffs 100-C, D, E and F | Content | 0 | H. Carr (dates of each edition) | 2026-05-06 14:00 | PDFs of C, D and E from T. Cole by Tue May 5. 100-F is taken from the live address. | Four new file names, so no old copy exists anywhere. Each opened once on a phone. | June 1 overwrites 100-F. Legal needs it kept on the site, complete and dated, because claims under it can run for years. 100-E was lost this way in January. | Must be done before June 1. 100-F first if the others are late. | O. Harris | /tariffs/qmf-100-f-effective-2026-01-05.pdf and one each for C, D, E | Added. Nobody asked. |
| 2026-05-08 | Fri | 10:00 | ADD-02 | Cache rules: tariff and download PDFs, and /data | Edge | 1 | N. Luna | 2026-05-07 14:00 | N. Luna at his desk. He is away May 14 to 22 and nobody else applies this file. | Browser life for /tariffs/\* and /downloads/\* goes from 14 days to 0, placed below the \*.pdf rule because the last match wins. /data/\* is added to what publishing clears. Both PDF folders are then purged. Confirmed by header check: max-age=0. | Browsers now keep our PDFs for 14 days and no purge reaches them. Copies already taken die out by Fri May 22. Without this, 100-G and the new insurance certificate would reach regular users up to two weeks late, as 100-F did in January. | Wed May 13 (REQ-2610 gives up its place). That is the last date that works: 14 days later is May 27. | N. Luna | edge-cache.yaml | Added. Nobody asked. |
| 2026-05-08 | Fri | 10:00 | REQ-2609 | Wichita same-day: allow the map image host | Edge | 1 | N. Luna | 2026-05-07 14:00 | N. Luna at his desk | Header applied by Platform, then pages purged so the CDN stops sending the old one. Map images load on a test page. | May 8, not May 20. Only N. Luna can apply it and he is away May 14 to 22. The outside addresses REQ-2619, 2622 and 2628 call are tested against the header on staging by Thu May 7, so any that are blocked go in the same edit. | Wed May 13 (REQ-2610 gives up its place). After that, June 3. | N. Luna | Security headers | E. Burton, Marketing |
| 2026-05-08 | Fri | 10:00 | REQ-2619 | Credit application: new form address | Code | 1 | H. Carr | 2026-05-07 14:00 | Nothing. Both addresses work until Fri May 15, 5:00 p.m. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. One test application sent and received. | A week early, to leave a second chance before the old address is turned off. | Fri May 15, 10:00 a.m. (REQ-2637 gives up its place). | Web developer with Platform | /credit-application | H. Carr, Pricing |
| 2026-05-08 | Fri | 10:00 | REQ-2622 | Map provider key | Code | 1 | H. Franklin | 2026-05-07 14:00 | Nothing. Both keys work until Mon May 18, 8:00 a.m. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Maps opened on /terminals and /pickup. | A week early, and kept out of the same release as REQ-2630. Both touch the pickup page, and that is how the form broke on November 14. | Fri May 15 (REQ-2637 gives up its place). | Web developer with Platform | Map component; /terminals; /pickup | N. Luna, Platform |
| 2026-05-11 | Mon | 09:00 | REQ-2607 | Notice of tariff change to 100-G | Content | 0 | H. Carr; S. Boudreaux (Legal); H. Franklin (alert bar line) | 2026-05-08 17:00 | Final wording from Pricing by Fri May 1. Legal has it by Tue May 5. | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Alert bar checked on a phone: it must not cover the tracking box. Alert line comes off Mon June 8, 8:00 a.m. | May 11, not May 18. Contract customers are owed 15 calendar days; May 18 is 14. The last legal day is Sun May 17. Legal is away from May 11, so her approval has to be in by May 8. | Fri May 15 at the latest. If Legal has not approved by May 8, H. Carr raises it with R. Boyd that day. | O. Harris | /tariffs/notice-100-g; /alerts | H. Carr, Pricing |
| 2026-05-11 | Mon | 09:15 | REQ-2636 | Banner on claims pages: fax line ending | Content | 0 | T. Cole | 2026-05-08 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Comes off with REQ-2634 step 1. | As asked. | Next working day. | O. Harris | /claims; /claims/fax | T. Cole, Claims |
| 2026-05-11 | Mon | 09:30 | REQ-2617 (step 1) | St. Joseph page: notice ahead of the move | Content | 0 | H. Franklin | 2026-05-08 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. | Added step. The redirect cannot go out before 10:00 a.m. on the 13th and freight moves that morning. The notice covers the gap and links to Kansas City. | By Tue May 12, 5:00 p.m. | O. Harris | /terminals/st-joseph | H. Franklin, Network Operations |
| 2026-05-12 | Tue | 07:40 | REQ-2648 (2 of 8) | Weekly fuel table, May 12 | Content | 0 | H. Carr (sending the table is the approval) | 2026-05-12 07:30 | Pricing sending the table by 7:30 a.m. | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. | Hand purge added. Publishing does not clear /data at the CDN, which can go on serving last week's table for up to 24 hours. | New percentage applies from 12:01 a.m. Wednesday. That is the real deadline. | O. Harris | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-05-13 | Wed | 10:00 | REQ-2617 (step 2) | St. Joseph page: send to Kansas City | Code | 1 | H. Franklin | 2026-05-12 14:00 | Nothing | Redirect sent as 302. /terminals/st-joseph purged by hand after the release. Opened on a phone: lands on Kansas City. | 302 (temporary), not 301. Browsers remember a 301 with no end date, and customers would still be sent to Kansas City after St. Joseph reopens on July 20. | Fri May 15 (REQ-2637 gives up its place). The notice stays up meanwhile. | Web developer with Platform | /terminals/st-joseph; redirects.json | H. Franklin, Network Operations |
| 2026-05-13 | Wed | 10:00 | REQ-2623 | "Pay an invoice" link: new bank page | Code | 1 | H. Carr | 2026-05-12 14:00 | Bank opens the new page Mon May 11. Not merged before the May 8 release has gone. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Link followed to the bank's page from /pay and from one page with the invoice block. | In the one window that works with a spare: new page opens May 11, old page shuts Sun May 17, midnight. | Fri May 15 (REQ-2637 gives up its place). Nothing after that. | Web developer with Platform | /pay; invoice block in templates | H. Carr, Pricing |
| 2026-05-13 | Wed | 10:00 | REQ-2630 | Pickup form: hazmat emergency contact | Code | 1 | H. Franklin | 2026-05-12 14:00 | Dispatch already accepts the new fields | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. One hazmat and one ordinary pickup submitted and cancelled with dispatch. | Two days early, for a spare slot before dispatch starts rejecting on Mon May 18. | Fri May 15 (REQ-2637 gives up its place). | Web developer with Platform | /pickup | H. Franklin, Network Operations |
| 2026-05-13 | Wed | 10:00 | REQ-2610 | Wichita same-day: landing page layout | Code | 1 | E. Burton | 2026-05-12 14:00 | Nothing | Layout only. Visitors see nothing until the text is published (REQ-2627, May 26). | Out before the month-end freeze (May 27 to June 2), when no code can go. | Fri May 15 or Wed May 20, ahead of any change with no outside date. | Web developer with Platform | /wichita-same-day | E. Burton, Marketing |
| 2026-05-14 | Thu | 09:00 | REQ-2644 | Leadership page | Content | 0 | R. Boyd | 2026-05-13 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Photo saved under a new file name, so nobody sees the old one. | Photo not saved over the old one: browsers keep pictures for 7 days. | Next working day. | O. Harris | /about/leadership | R. Boyd, Customer Technology |
| 2026-05-15 | Fri | 10:00 | REQ-2612 | Wichita same-day: quote box filled in from the mailer code | Code | 1 | E. Burton | 2026-05-14 14:00 | REQ-2610. Ready May 14, so it is approved the day it is ready. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. The printed code typed in on a phone; an ordinary quote run as well. | Out before the freeze. The code is printed on 38,000 mailers. | Wed May 20 (REQ-2606 gives up its place). Last slot before the mailers. | Web developer with Platform | /wichita-same-day; /quote | E. Burton, Marketing |
| 2026-05-15 | Fri | 10:00 | REQ-2628 | Newsletter sign-up: new version of the mail service | Code | 1 | E. Burton | 2026-05-14 14:00 | Nothing | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. One sign-up made and the welcome email received. | Early, for a spare slot before the old version stops Thu May 21. | Wed May 20 (REQ-2606 gives up its place). | Web developer with Platform | Sign-up block, every page | E. Burton, Marketing |
| 2026-05-15 | Fri | 10:00 | REQ-2633 | Claims: file online with photos | Code | 1 | T. Cole; S. Boudreaux (Legal, nine-month filing paragraph) | 2026-05-08 17:00 | Text to Legal by Tue May 5. T. Cole accepts the built page on staging by Thu May 14, 2:00 p.m. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. One test claim filed with two phone photos and found by Claims. | Legal added as approver: the filing paragraph limits our liability. She is away May 11 to 22. | Wed May 20 (REQ-2606 gives up its place). If Legal has not approved, the new upload goes with today's paragraph unchanged. | Web developer with Platform | /claims/file | T. Cole, Claims |
| 2026-05-15 | Fri | 10:00 | REQ-2637 | Old promotion pages: out of Google | Code | 1 | E. Burton | 2026-05-14 14:00 | Nothing | Noindex tag in the one template all 214 pages use; five pages checked. Google drops a page when it next reads it, so expect weeks, not minutes. | May 15, not May 6. Four changes with outside dates came first. | Wed May 20. First to give up its place. | Web developer with Platform | /lp/\* template | E. Burton, Marketing |
| 2026-05-18 | Mon | 08:00 | REQ-2615 | Memorial Day hours | Content | 0 | H. Franklin | 2026-05-15 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Alert bar checked on a phone. Alert line queued to come off 2026-05-26T05:00:00-05:00. | As asked, with a time for it to come down. | Same day. | O. Harris | /holidays; /alerts | O. Harris, Customer Technology |
| 2026-05-19 | Tue | 07:40 | REQ-2648 (3 of 8) | Weekly fuel table, May 19 | Content | 0 | H. Carr (sending the table is the approval) | 2026-05-19 07:30 | Pricing sending the table by 7:30 a.m. | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. | Hand purge added. Publishing does not clear /data at the CDN, which can go on serving last week's table for up to 24 hours. | New percentage applies from 12:01 a.m. Wednesday. That is the real deadline. | O. Harris | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-05-19 | Tue | 21:00 | ADD-03 | MyQuindaro: point to the new header | Portal (not our slot) | 0 | MyQuindaro portal team | 2026-05-12 12:00 | REQ-2604 live on May 6. Request to portal-team@quindarofreight.com the same day. | Portal release loads /shared/v2/header.js instead of /shared/v1/header.js. Opened signed in on a phone at 9:30 p.m. | This is how portal customers get the new claims menu, which is the part Claims cares about. Our own release does not reach them. | Next portal release is Tue June 16, after the fax line is dead. | Portal team; web developer checks | Portal page shell (theirs) | Added. Nobody asked. |
| 2026-05-20 | Wed | 10:00 | REQ-2611 | Wichita same-day: lane map | Code | 1 | E. Burton | 2026-05-19 14:00 | REQ-2609 and REQ-2610 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Page itself opens to the public May 26. | Out before the freeze. | Page opens with a still picture of the lane. Map follows June 3. | Web developer with Platform | /wichita-same-day | E. Burton, Marketing |
| 2026-05-20 | Wed | 10:00 | REQ-2625 (step 1) | Past tariffs page: layout | Code | 1 | H. Carr | 2026-05-19 14:00 | Nothing | Layout only. Visitors see it with step 2. | Split in three: layout, page, and the June 1 switch. | Same list published on an ordinary page layout. The tariffs are kept either way. | Web developer with Platform | Tariffs template | T. Cole, Claims |
| 2026-05-20 | Wed | 10:00 | REQ-2608 | Spanish driver pages: language tags | Code | 1 | O. Harris | 2026-05-19 14:00 | Nothing | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Each page names itself and the other. Search engines follow in days to weeks. | May 20, not May 13. Changes with outside dates came first. | First slot in June with a place. | Web developer with Platform | /careers/drivers; /es/careers/drivers | O. Harris, Customer Technology |
| 2026-05-20 | Wed | 10:00 | REQ-2606 | "Page not found": search and tracking box | Code | 1 | O. Harris | 2026-05-19 14:00 | Nothing | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. A made-up address opened on a phone and a shipment tracked from it. | May 20, not May 13. Changes with outside dates came first. | First slot in June with a place. | Web developer with Platform | 404 template | O. Harris, Customer Technology |
| 2026-05-21 | Thu | 10:00 | REQ-2625 (step 2) | Past tariffs page: published | Content | 0 | H. Carr; S. Boudreaux (Legal, editions and dates) | 2026-05-08 17:00 | ADD-04, and step 1 | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Every PDF on the list opened. | Legal added: which edition applies decides what we owe on a claim. | By Tue May 26, 2:00 p.m., before the freeze. | O. Harris | /tariffs/past | T. Cole, Claims |
| 2026-05-26 | Tue | 10:00 | REQ-2627 | Wichita same-day: page text and offer | Content | 0 | E. Burton; S. Boudreaux (Legal, service guarantee) | 2026-05-08 17:00 | REQ-2610, 2612. Text to Legal by Tue May 5. | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Address typed from the mailer, code entered, quote returned. | May 26, not May 28. The month-end freeze allows no launches May 27 to June 2, and mailers enter the post that day. Nothing on the site links to the page until June 3. Legal added: "guaranteed or it's free" promises a service level. | If Legal has not approved by May 8, the page opens without the guarantee sentence. It is added after Legal approves and the freeze ends. | O. Harris | /wichita-same-day | E. Burton, Marketing |
| 2026-05-26 | Tue | 16:45 | REQ-2648 (4 of 8) | Weekly fuel table, May 26 | Content | 0 | H. Carr (sending the table is the approval) | 2026-05-26 16:30 | The national average, which comes out Tuesday afternoon because Monday is a holiday | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. | Tuesday afternoon, not before 8:00 a.m. Hand purge added: in February, the last holiday week, the old figure was still up on Wednesday afternoon. | 12:01 a.m. Wed May 27 is the real deadline. O. Harris stays until it is checked. | O. Harris | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-05-29 | Fri | 17:00 | REQ-2634 (step 1) | "Fax a claim" page: line closed | Content | 0 | T. Cole | 2026-05-22 11:00 | REQ-2633 working | Queued by Fri May 22, noon, with publishAt 2026-05-29T17:00:00-05:00. Page says the line is closed and links to /claims/file; banner comes off /claims. Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Read on a phone by 5:20 p.m. | Split in two. No redirect can go out during the freeze, and the page is needed until the line closes. | Publish by hand. | Web developer | /claims/fax; /claims | T. Cole, Claims |
| 2026-06-01 | Mon | 00:01 | REQ-2601 | Rules Tariff QMF 100-G | Content | 0 | H. Carr; S. Boudreaux (Legal) | 2026-05-08 17:00 | Final PDF Fri May 1. ADD-02 (browsers) and ADD-04 (100-F kept) both done. | Queued by Fri May 22, noon, with publishAt 2026-06-01T00:01:00-05:00. The scheduler runs every 15 minutes, so it is live at 12:15 a.m. Publishing clears /tariffs at the CDN; ADD-02 makes browsers re-check. Opened at 12:20 a.m. on a phone and on a computer that had 100-F open. | Not "same as January". Overwriting and purging left regular users on 100-E for up to 11 days. The address stays, as Legal requires; 100-F is kept under its own name; the queue entry carries the Central time offset so it cannot go early. | If Legal has not approved by May 8, the only day left is Tue May 26, before the freeze. If the timer fails, publish by hand at 12:20 a.m. It must be right by 5:00 a.m. | Web developer | /tariffs/qmf-100-rules-tariff.pdf; dated copy /tariffs/qmf-100-g-effective-2026-06-01.pdf | H. Carr, Pricing |
| 2026-06-01 | Mon | 00:01 | ADD-05 | Charges table and accessorial summary: match 100-G | Content | 0 | H. Carr; S. Boudreaux (Legal) | 2026-05-08 17:00 | New figures from Pricing by Mon May 4. ADD-02. | Queued by Fri May 22, noon, with publishAt 2026-06-01T00:01:00-05:00. The scheduler runs every 15 minutes, so it is live at 12:15 a.m. Both checked at 12:20 a.m. | 100-G changes Items 166, 560, 720 and 910. These two repeat tariff charges and would contradict it from June 1. | Publish by hand at 12:20 a.m. | Web developer | /tariffs/accessorials; /downloads/accessorial-summary.pdf | Added. Nobody asked. |
| 2026-06-01 | Mon | 00:01 | REQ-2647 | FAQ: storage answer | Content | 0 | T. Cole; S. Boudreaux (Legal) | 2026-05-08 17:00 | REQ-2601 | Queued by Fri May 22, noon, with publishAt 2026-06-01T00:01:00-05:00. The scheduler runs every 15 minutes, so it is live at 12:15 a.m. Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. | June 1, not as soon as possible. The present answer is right until 100-G takes effect. Changing it now would misstate the tariff for four weeks. | Publish by hand at 12:20 a.m. | Web developer | /faq | T. Cole, Claims |
| 2026-06-01 | Mon | 00:01 | REQ-2625 (step 3) | Past tariffs page: 100-F moves to past, 100-G to current | Content | 0 | H. Carr; S. Boudreaux (Legal) | 2026-05-08 17:00 | REQ-2601 | Queued by Fri May 22, noon, with publishAt 2026-06-01T00:01:00-05:00. The scheduler runs every 15 minutes, so it is live at 12:15 a.m. Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. | Switches at the same minute as the tariff. | Publish by hand at 12:20 a.m. | Web developer | /tariffs/past | T. Cole, Claims |
| 2026-06-01 | Mon | 00:01 | REQ-2624 | Certificate of insurance, renewal | Content | 0 | S. Boudreaux | 2026-05-26 12:00 | New certificate from the broker (May 22), through Legal on the morning of Tue May 26. ADD-02. | Queued Tue May 26 by 3:00 p.m. with publishAt 2026-06-01T00:01:00-05:00; live at 12:15 a.m. Same name, because customers have the link. ADD-02 makes browsers re-check. Opened at 12:20 a.m. | Timed for the minute the old one runs out, and queued before the freeze begins on May 27. Without ADD-02, anyone who opened it in late May would file the expired one. | Publish by hand as soon as it is approved. | Web developer | /downloads/qmf-certificate-of-insurance.pdf; /about/insurance | S. Boudreaux, Legal |
| 2026-06-02 | Tue | 07:40 | REQ-2648 (5 of 8) | Weekly fuel table, June 2 | Content | 0 | H. Carr (sending the table is the approval) | 2026-06-02 07:30 | Pricing sending the table by 7:30 a.m. | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. | Hand purge added. Publishing does not clear /data at the CDN, which can go on serving last week's table for up to 24 hours. | New percentage applies from 12:01 a.m. Wednesday. That is the real deadline. | Web developer (O. Harris away) | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-06-03 | Wed | 10:00 | REQ-2613 | Home page panel for Wichita same-day | Code | 1 | E. Burton | 2026-06-02 14:00 | REQ-2627 live. Any guarantee wording is the text Legal approved. | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. | June 3, not May 28. The month-end freeze allows no launches May 27 to June 2, so May 28 was never open. Of the Wichita changes this is the one nothing printed depends on: the mailers carry the page address and the code, and both work from May 26. | Fri June 5. | Web developer with Platform | / | E. Burton, Marketing |
| 2026-06-03 | Wed | 10:00 | REQ-2614 (step 1) | Fuel page: read the new field, keep the old | Code | 1 | H. Carr | 2026-06-02 14:00 | Nothing | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Page tested on staging with one table in each format. | Two releases, not one. The new field is added beside the old and the page reads whichever arrives. A rename in one go cannot be rolled back: it blanked the accessorial table on March 13. | Fri June 5. Last slot before the new feed on June 9. | Web developer with Platform | content-model/fuel.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-06-03 | Wed | 10:00 | REQ-2634 (step 2) | "Fax a claim" page: send to online claims | Code | 1 | T. Cole | 2026-06-02 14:00 | Step 1 and REQ-2633 | Redirect sent as 301, because the page is not coming back. /claims/fax purged by hand. Opened on a phone: lands on /claims/file. | June 3, not May 29: no code in the freeze. Step 1 covers the gap. | Fri June 5. | Web developer with Platform | /claims/fax; redirects.json | T. Cole, Claims |
| 2026-06-03 | Wed | 11:45 | REQ-2632 | News post: the people behind Wichita same-day | Content | 0 | E. Burton | 2026-06-02 14:00 | REQ-2613 | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. | June 3, not May 28. News is not allowed in the freeze, and it now lands with the home page panel. | Same day. | Web developer (O. Harris away) | /news/wichita-crew | E. Burton, Marketing |
| 2026-06-04 | Thu | 10:00 | REQ-2639 | News release (embargoed; subject and address not shown here) | Content | 0 | E. Burton | 2026-06-03 14:00 | Embargo, 10:00 a.m. Central | Queued Wed June 3 with publishAt 2026-06-04T10:00:00-05:00. New address, so no old copy. Opened at 9:50 (must not be there) and 10:15 a.m. | As asked, with the Central time offset written in. Without it the entry would go at 5:00 a.m. | Publish by hand, never before 10:00. | Web developer (O. Harris away) | /news | E. Burton, Marketing |
| 2026-06-05 | Fri | 10:00 | REQ-2621 | Terminal finder: nearest first | Code | 1 | H. Franklin | 2026-06-04 14:00 | REQ-2622 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Three ZIP codes tried. | June 5, not May 20. No outside date, and May is full of changes that have one. | Next slot with a free place. No outside date. | Web developer with Platform | /terminals | H. Franklin, Network Operations |
| 2026-06-05 | Fri | 10:00 | REQ-2626 | FAQ: make answers fold | Code | 1 | T. Cole | 2026-06-04 14:00 | REQ-2647 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. | June 5, not May 20. No outside date, and May is full of changes that have one. | Next slot with a free place. No outside date. | Web developer with Platform | /faq | T. Cole, Claims |
| 2026-06-05 | Fri | 10:00 | REQ-2629 | Service pages: video block | Code | 1 | E. Burton | 2026-06-04 14:00 | Video host tested against the security header by Wed June 3 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. One video played on a phone. | June 5, not May 20. No outside date. If the security header blocks the video host, only N. Luna can open it and he is away May 14 to 22. | Next slot with a free place. No outside date. | Web developer with Platform | /services/\* | E. Burton, Marketing |
| 2026-06-08 | Mon | 09:00 | REQ-2650 | Home page picture | Content | 0 | E. Burton | 2026-06-05 14:00 | Nothing | New file name; home page and any other page using the old picture pointed to it. Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. | Not saved over the old file. Browsers keep pictures for 7 days, so regular visitors would go on seeing the old one. | Next working day. | O. Harris | /img/home/dock-crew-2026-06.jpg (new); / | E. Burton, Marketing |
| 2026-06-09 | Tue | 07:40 | REQ-2648 (6 of 8) | Weekly fuel table, June 9 | Content | 0 | H. Carr (sending the table is the approval) | 2026-06-09 07:30 | REQ-2614 step 1. First table with the new field, fuel\_surcharge\_pct. | Published under the same name, then /data/fuel-table.json purged by hand in the Platform console, then /fuel-surcharge read on a phone with Wi-Fi off: new percentage, new date. Web developer checks it too. | Hand purge added. Publishing does not clear /data at the CDN, which can go on serving last week's table for up to 24 hours. | New percentage applies from 12:01 a.m. Wednesday. That is the real deadline. | O. Harris | /data/fuel-table.json; /fuel-surcharge | H. Carr, Pricing |
| 2026-06-10 | Wed | 10:00 | REQ-2640 | Cookie notice: wording and "decline" button | Code | 1 | S. Boudreaux | 2026-06-09 14:00 | Final wording to Legal by Thu June 4 | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Decline pressed on a phone: no tracking request leaves the page. | As asked. | Fri June 12. REQ-2641 then moves to June 17. | Web developer with Platform | Cookie notice, every page | S. Boudreaux, Legal |
| 2026-06-12 | Fri | 08:00 | REQ-2635 | Juneteenth hours | Content | 0 | H. Franklin | 2026-06-08 14:00 | Nothing | Publishing clears the page at the CDN; browsers re-check pages on every visit. Visitors have it about 1 minute after. Says offices closed, terminals open. Alert line queued to come off 2026-06-20T05:00:00-05:00. | As asked. Approval is due four days ahead because H. Franklin is away June 9 to 11. | Same day. | O. Harris | /holidays; /alerts | O. Harris, Customer Technology |
| 2026-06-12 | Fri | 10:00 | REQ-2641 | Web analytics: replace the old tag | Code | 1 | E. Burton | 2026-06-11 14:00 | REQ-2640, so that "decline" governs the new tag from its first day | The release clears the page at the CDN and browsers re-check pages on every visit. Every visitor has it within 10 minutes of the release. Whole site searched for the old tag, /lp and pasted code included. Old vendor's dashboard must read zero by Mon June 15. | June 12, not June 30. The freeze starts June 26, so June 24 is the last slot before they bill another year. | June 17, then June 24. | Web developer with Platform | Every page | E. Burton, Marketing |

… (10 more rows and more columns in the original file)

**Sheet: Release slots**

| How many changes ride in each release slot |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Slots are 10:00 to 11:30 a.m. Central. Text changes (kind: Content) do not use a slot. |   |   |   |   |   |   |
| Most changes allowed in one slot |   |   | 4 | Why four: from April 2025 to March 2026, releases of one to four changes went wrong 5 times in 88 (6%). Releases of five or more went wrong 12 times in 36 (33%). Releases of exactly four: 1 in 18. Exactly five: 3 in 9. |   |   |
| Date | Day | Slot | Changes | What rides | Four or fewer? | Platform |
| 2026-05-06 | Wed | 10:00–11:30 | 4 | 2602 careers filter; 2604 header menu; 2616 footer; 2620 tracking print | Yes |   |
| 2026-05-08 | Fri | 10:00–11:30 | 4 | ADD-02 Cache rules for PDFs and /data; 2609 map image host; 2619 credit application; 2622 map key | Yes |   |
| 2026-05-13 | Wed | 10:00–11:30 | 4 | 2617 (step 2) St. Joseph redirect; 2623 invoice link; 2630 hazmat contact; 2610 Wichita layout | Yes | N. Luna in. His last day before May 26. |
| 2026-05-15 | Fri | 10:00–11:30 | 4 | 2612 mailer code; 2628 newsletter sign-up; 2633 claims photos; 2637 noindex on /lp | Yes | Duty engineer. Code only, no edge changes. |
| 2026-05-20 | Wed | 10:00–11:30 | 4 | 2611 lane map; 2625 (step 1) past tariffs layout; 2608 language tags; 2606 404 page | Yes | Duty engineer. Code only, no edge changes. |
| 2026-05-22 | Fri | None | 0 | — | — | No slot. Holiday weekend, duty desk closes at noon. |
| 2026-05-27 | Wed | None | 0 | — | — | No slot. Month-end freeze, May 27 to June 2. |
| 2026-05-29 | Fri | None | 0 | — | — | No slot. Month-end freeze. |
| 2026-06-03 | Wed | 10:00–11:30 | 3 | 2613 Wichita home page panel; 2614 (step 1) fuel field, add; 2634 (step 2) fax page redirect | Yes |   |
| 2026-06-05 | Fri | 10:00–11:30 | 3 | 2621 terminal finder; 2626 FAQ fold; 2629 video block | Yes |   |
| 2026-06-10 | Wed | 10:00–11:30 | 1 | 2640 cookie notice | Yes |   |
| 2026-06-12 | Fri | 10:00–11:30 | 3 | 2641 analytics; 2642 breadcrumbs; 2643 newsletter archive | Yes |   |
| 2026-06-17 | Wed | 10:00–11:30 | 2 | 2605 old header removed; 2645 picture loading | Yes |   |
| 2026-06-19 | Fri | None | 0 | — | — | No slot. Juneteenth, offices closed. |
| 2026-06-24 | Wed | 10:00–11:30 | 3 | 2614 (step 2) fuel field, drop; 2638 robots.txt; 2646 driver stories | Yes |   |
| 2026-06-26 | Fri | None | 0 | — | — | No slot. Month-end freeze, June 26 to July 2. |
| To the May freeze |   |   | 20 | Every place taken. 26 requests for a slot by the end of May, plus one added line, for 20 places. |   |   |
| All slots |   |   | 35 | Space left in June is for new requests and for anything that slips. Ask the web developer before promising a place. |   |   |
| Counts cover the changes listed in this workbook. The web developer keeps every slot at four or fewer in total. |   |   |   |   |   |   |

**Sheet: Notes and assumptions**

| Notes and assumptions |   |
|---|---|
| How to read the schedule |   |
| Content | Text, pictures, PDFs and tables on any page layout that exists. Published from the CMS at the time shown. No slot. |
| Code | Page layouts, scripts, redirects, the header and footer. Goes out only in a Wednesday or Friday slot. |
| Edge | CDN rules and security headers. Goes out in a slot, and only when N. Luna is at his desk. |
| Portal | MyQuindaro. Its own team and its own release nights, May 19 and June 16. |
| Approval in hand by | The approver's email has arrived by then. If not, the change gives up its date and takes the next one open. "Legal" beside a name means that approval is needed as well as the page owner's. |
| ADD lines | Work nobody asked for that another request depends on. |
| Numbers not listed | REQ-2651 was withdrawn April 22. REQ-2618 and REQ-2631 are kept in the web team's file. |
| Dates that cannot move |   |
| Fri May 8, 5:00 p.m. | Legal's last day before May 26. Seven lines need her by then: REQ-2601, 2607, 2625, 2627, 2633, 2647 and ADD-05. She needs three working days, so final text reaches her by Tue May 5. |
| Tue May 12, noon | Portal team's cut-off for the new header (ADD-03). |
| Wed May 13 | Last slot for any edge change until June 3 (ADD-02, REQ-2609). |
| Tue May 26, 5:00 p.m. | Last moment to queue anything that must change between May 27 and June 2. |
| Wed June 24 | Last slot before the June freeze (REQ-2641). |
| Assumptions. Tell the web developer if one is wrong. |   |
| Friday slots | May 8, May 15, June 5 and June 12 stay available. If they are withdrawn, this schedule is reissued. |
| Ready dates | Every change is ready on the date given in the request list. One that is not ready by 2:00 p.m. the working day before its slot moves. |
| Header and footer | Both live in the shared bundle MyQuindaro also loads from, so both go to the new address together. |
| Alert bar | It can show two lines at once from May 18 to 26 (tariff notice and Memorial Day). If it cannot, Memorial Day takes the bar and the tariff line returns May 26. The notice page itself stays up throughout. |
| Liability page and 100-G | The limits of liability page is assumed not to state the used machinery maximum (Item 166). The web developer checks on Mon May 4. If it does, the sentence is moved to where it can be changed on June 1 without a release. That goes in the May 20 slot and REQ-2606 moves to June. |
| Insurance certificate | The renewal starts where the old one ends, at midnight on May 31. |
| Past tariffs | Pricing can supply the dates each edition was in effect. The site's record only confirms 100-F, from January 5, 2026. |
| Fuel number, May 26 | It arrives by 4:30 p.m. In the February holiday week the table was published at 4:40. |
| Order in May | Changes with a date set by someone outside the web team went first, then changes already built, then the rest. "Must" and "High" on a request were not enough without a reason behind the date. |
| Giving up a place | If a May change with an outside date fails, it takes the place of one without: REQ-2637 first, then REQ-2606, then REQ-2608. |

## WRP-03\_Website\_Revision\_Procedure.docx

[Open the file](output/WRP-03_Website_Revision_Procedure.docx) · Word document, 47 KB

In force Monday, May 4, 2026. Replaces WRP-02. Covers every change to www.quindarofreight.com. All times are Central.

**Making a content change today?** Go to section 4. **Something is wrong on the site?** Go to section 8.

#### 1. Which kind of change is it?

| **Kind**      | **What it covers**                                                                                                                                                                  | **When it goes out**                                                                            | **Who does it**                              |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|----------------------------------------------|
| **Content**   | Text and pictures on any page layout that exists, new pages included. Alert bar, notices, hours. PDFs under /tariffs and /downloads. Tables under /data (fuel, transit, terminals). | Any working day, at a set time. No slot.                                                        | Opal Harris. Web developer when she is away. |
| **Code**      | Page layouts, components, scripts, styles. Anything under /shared. redirects.json, robots.txt, content-model/\*.json.                                                               | A release slot: Wednesday or Friday, 10:00 to 11:30 a.m., on the dates in the release calendar. | Web developer, with Platform.                |
| **Edge**      | edge-cache.yaml and the security headers. Includes anything that loads from an outside address the site has not used before.                                                        | A release slot when Nathan Luna is at his desk.                                                 | Nathan Luna. Nobody else.                    |
| **Emergency** | Only what is on the list in section 8.                                                                                                                                              | At once.                                                                                        | Section 8.                                   |

A request that is part code and part content becomes two lines: code first, content after. The MyQuindaro portal is not ours. Send its changes to portal-team@quindarofreight.com by noon on the Tuesday before its release.

#### 2. Taking in a request

Requests come to web-requests@quindarofreight.com. Opal logs each one in the web team's request file by 4:00 p.m. that working day and replies with its REQ number, kind and date. Work starts only when the request has:

1.  The page address, and the exact final text or file.

2.  The date **and clock time** visitors must have it, and what happens if they do not.

3.  The earliest moment anyone may see it. If it is secret until then, mark it **HOLD**, write down who may know, and follow section 9.

4.  The date and time it comes down, if it is temporary.

5.  For code: any outside address it calls. If there is one, Nathan Luna is told that day, because the security header may block it.

Then check three things: is the same change already in the list (close one into the other); is the approver away (release calendar, "People away"); is the date inside a freeze (section 6).

#### 3. Approval

**One approver: the owner of the page.** Approval is an email that quotes the REQ number and has the final text or file in it. It is due by **2:00 p.m. on the working day before** the change goes out or is queued. For the weekly fuel table, Pricing sending the table is the approval.

| **Pages**                                                                                                              | **Approver**                                               | **When away** |
|------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|---------------|
| / (home), /news, /services, /lp, /newsletter, campaign pages                                                           | Emily Burton                                               | Opal Harris   |
| /tariffs, /fuel-surcharge, /data/fuel-table.json, /credit-application, /pay                                            | Helen Carr                                                 | Nobody        |
| /claims, /contact, /faq                                                                                                | Tiffany Cole                                               | Nobody        |
| /terminals, /pickup, /alerts, /holidays                                                                                | Homer Franklin                                             | Nobody        |
| /terms, /privacy, cookie notice, /about/insurance and the certificate PDF                                              | Stephanie Boudreaux                                        | Nobody        |
| /careers, /es/careers                                                                                                  | Opal Harris                                                | Nobody        |
| /about (except insurance), footer                                                                                      | Raymond Boyd                                               | Opal Harris   |
| /track, /quote, 404 page, templates, redirects, robots.txt. The web developer builds these, so the requester approves. | The requester, or Nathan Luna if that is the web developer | Nathan Luna   |
| edge-cache.yaml, security headers                                                                                      | Nathan Luna                                                | Nobody        |

- **Legal approves as well** when the words state or limit our liability, promise a service level ("guaranteed", "or it's free", "by 5 p.m."), or change tariff or terms wording. Stephanie Boudreaux gets the final text three full working days before the approval is due.

- **Pages with different owners:** each owner approves their own page.

- **"Nobody" means nobody.** Get the approval before that person leaves, or the change waits for them.

- **No approval by the deadline:** the change gives up its date. A late signature is never an emergency. Last year 15 of our 42 emergencies were exactly that.

#### 4. Content change, step by step

One person can do all of this. You need the CMS, the Platform console and a phone.

1.  **Find the approval email.** Does it carry the same REQ number and the same words or file you are about to publish? Is Legal's there too, if section 3 calls for it? If not, stop and reply to the requester.

2.  **Save what is there now.** Copy the live text, or download the live file. Email it to web-requests@quindarofreight.com with the subject "REQ-\_\_\_\_ BEFORE". This is what you put back if it goes wrong.

3.  **Find the path in the table in section 5.** It tells you whether to keep the file name or use a new one.

4.  **Make the change in the CMS and preview it** at desk width and phone width. On a phone, the alert bar must not cover the tracking box or the pickup button.

5.  **Now or later?** Now: press Publish. Later: fill in publishAt exactly as section 6 shows, save, and reopen the entry to see that the time and the -05:00 are still there. Do steps 6 to 9 when it fires.

6.  **Purge, if section 5 says to.** Platform console \> Edge \> Purge by path. Type the path, for example /data/fuel-table.json. It takes about 20 seconds.

7.  **Wait two minutes, then look as a visitor does.** Phone, Wi-Fi off, the public address. Never the CMS: it shows you the new version whether or not anyone else has it. Read the changed words. For a PDF, read the edition and date on page 1. Then open it on an office computer that had the old version open before.

8.  **Right?** Reply to the requester and the approver: "REQ-\_\_\_\_ is live. At \[time\] I saw \[the new words\] at \[address\]." Enter the same in the change log. The change is not finished until this is sent.

9.  **Wrong?** Purge the path once more, wait two minutes, look again. Still wrong: section 8. Do not keep republishing.

10. **Temporary?** Queue the version that takes it down now, while you are in the page.

##### Every Tuesday: the fuel table

7:30 table in from Pricing. 7:40 publish. 7:42 purge /data/fuel-table.json. 7:45 read /fuel-surcharge on a phone: this week's percentage and date. Done by 8:00. When Monday is a federal holiday the number comes Tuesday afternoon: same steps, same day, however late. The new percentage applies from 12:01 a.m. Wednesday.

#### 5. What it takes for visitors to get it

Two stored copies stand between the CMS and a visitor: the CDN's copy and the one in the visitor's own browser. **A purge clears the CDN. Nothing we have clears a browser.** Where browsers keep a file, only a new file name reaches people who have been here before.

| **What you changed**                | **CDN keeps it** | **Browser keeps it**                                    | **What you do**                                                                                                                                                                                                                                                                 |
|-------------------------------------|------------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Page text, /alerts, /holidays**   | 10 min           | No                                                      | Same address. Publish clears that page. Other pages that show the same block follow within 10 minutes.                                                                                                                                                                          |
| **Anything under /data**            | 24 hours         | No                                                      | Same name. **Purge the path by hand every time.** Publish has not been clearing it. That, not a late publish, is what showed customers last week's fuel percentage.                                                                                                             |
| **PDFs under /tariffs, /downloads** | 24 hours         | 14 days. From May 8, when Platform changes the rule, no | **From May 22:** same name; Publish clears the CDN. **Before May 22** (14 days for copies already taken to die out): do not replace a PDF under its old name. If the header check below still shows max-age=1209600, the rule was not changed: use a new name and link to that. |
| **Pictures under /img**             | 30 days          | 7 days                                                  | **Never save over a picture.** New name with the month, dock-crew-2026-06.jpg, and point the page at it.                                                                                                                                                                        |
| **Anything under /shared**          | 1 year           | 1 year                                                  | **Never edit a file here.** Publish in a new folder (/shared/v2/), point our templates at it, and ask the portal team to point MyQuindaro at it. Delete the old folder after seven days with no requests for it.                                                                |
| **Scripts and styles in /assets**   | 1 year           | 1 year                                                  | Nothing. The build gives each one a new name.                                                                                                                                                                                                                                   |
| **A redirect**                      | 10 min           | A 301: no limit                                         | **302** for anything that is coming back. **301** only for good, after the target has been opened and read. Purge the old path.                                                                                                                                                 |
| **Retiring a page**                 |                  |                                                         | Replace its text at the moment it ends, with a link to where to go instead. Redirect it in the next slot. Do not delete it first.                                                                                                                                               |

Header check (web developer): curl -sI https://www.quindarofreight.com/\[path\]. Read last-modified (is it the new file?), age (seconds the CDN has held it) and max-age (seconds a browser will).

##### Tariffs

/tariffs/qmf-100-rules-tariff.pdf is printed on our bills of lading. The address never changes and always opens the tariff in effect at that moment. Before it is replaced: (1) save the outgoing edition under its own name, qmf-100-f-effective-2026-01-05.pdf, and list it on /tariffs/past; (2) have the notice of change live at least 15 calendar days before the effective date; (3) queue the new PDF, and every page that repeats its figures, for the same minute. Old editions are never deleted.

#### 6. Timed publishing and the month-end freeze

The scheduler works in UTC, not Central, and looks every 15 minutes: on the hour, :15, :30 and :45. Always write date, time and offset. Example, for 12:01 a.m. on June 1:

| **What you type in publishAt** | **When visitors get it**             |
|--------------------------------|--------------------------------------|
| 2026-06-01                     | **Wrong.** 7:00 p.m. Sunday, May 31  |
| 2026-06-01T00:01:00            | **Wrong.** 7:15 p.m. Sunday, May 31  |
| 2026-06-01T00:01:00-05:00      | **Right.** 12:15 a.m. Monday, June 1 |

- The offset is -05:00 through October 31, 2026, and -06:00 from November 1, 2026 to March 13, 2027.

- "Not before 10:00": type 10:00. "There by 10:00": type 9:30.

- The schedule names who looks at the page when it fires. They look within 20 minutes, whatever the hour.

**Freeze:** the last three business days of the month and the first two of the next. Next: May 27 to June 2, and June 26 to July 2. No code and no edge changes. The only content that may go out is content that takes effect on a date inside the freeze: tariff, fuel, hours, terminal and service notices, insurance. No news, campaigns or launches. Everything allowed is approved and queued by 5:00 p.m. the working day before the freeze starts; queued entries still fire. The fuel table is the one exception to queueing.

#### 7. Code and edge releases

- **Four changes at most in a slot**, edge changes included. From April 2025 to March 2026, releases of one to four changes went wrong 5 times in 88. Releases of five or more went wrong 12 times in 36.

- **Two changes that touch the same page, script, style or component do not share a slot**, unless they were built and tested as one. Six releases broke that way last year.

- **main holds the next slot's changes and nothing else.** A release builds everything in main, so merging is releasing. Work for later slots stays on its own branch.

- **Never rename or drop a content-model field in one release.** First release: add the new field, and have the page read either. Second release, at least a week later: drop the old one. Copy the old field's values to the request first.

[TABLE]

#### 8. When it goes wrong

**It is an emergency only if:** visitors cannot track, quote, book a pickup, pay or file a claim; or the site shows a wrong price, liability figure, service promise, phone number or hours; or something is showing before it may be seen; or security is at risk. Anything else is a request.

| **What you see**                                                      | **What you do**                                                                                                                                                                                                                                |
|-----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Old version still there after a second purge**                      | Call the Platform on-call desk: "The edge is not letting go of \[path\]." Do not republish.                                                                                                                                                    |
| **Wrong words or file published**                                     | Put back your BEFORE copy, publish, purge the path, look on a phone. Then tell the approver.                                                                                                                                                   |
| **A page is wrong on something in the list above, and it is content** | Opal fixes it at once by section 4, with the page owner's yes by phone. If the owner cannot be reached, put back the last approved text.                                                                                                       |
| **Something is out too early**                                        | Unpublish it in the CMS and purge the path. Then phone the requester.                                                                                                                                                                          |
| **Site or a form broken after a release**                             | Call the web developer. No answer in 10 minutes: call the Platform on-call desk and say, "Roll www back to the build before today's release." They run make rollback, which takes about 7 minutes.                                             |
| **A table or block is blank after a release**                         | **Rollback will not bring it back.** It restores the build only, not CMS content, content-model fields or edge settings. The web developer restores the field and pastes in the saved values.                                                  |
| **An edge or security header change broke something**                 | Rollback does not touch it. Nathan Luna puts back the previous version of the file and purges. Edge changes go only when he is at his desk, and he stays until the 10:45 decision. If he cannot be found, the Platform on-call desk finds him. |
| **Site broken and nobody released anything**                          | Call the Platform on-call desk.                                                                                                                                                                                                                |

##### Hotfix (web developer; Nathan Luna if absent)

1.  Branch from production. Fix that one thing. Deploy from production. Look at it on a phone.

2.  **Within the hour, copy the fix into main** (git cherry-pick -x \[commit\], then push) and run the git cherry check in section 7. A fix left out of main is undone by the next release. That is how the liability page went wrong again.

3.  Get the page owner's approval by email by noon the next working day. Liability, tariff and terms wording: put back the last text Legal approved. Nobody writes new text in an emergency.

##### After a rollback (web developer, the same day)

1.  **Before anyone ships a hotfix,** set the production branch back: git push --force origin refs/tags/before-2026-05-06:refs/heads/production. Rollback changes what is running, not the branch, so a hotfix would put the bad release back.

2.  Take the broken change out of main, or the next release sends it again. It returns in a later slot, as one of that slot's four.

If a customer or an executive saw it, the web developer writes a one-page review within five working days. It says which copy or branch was wrong, and which line of this procedure changes.

#### 9. Telling people, and HOLD

Every Monday at 8:00 a.m. (Tuesday if Monday is a holiday), Opal posts the week's changes at Departments \> Customer Technology \> Website and emails them to ALL-TERMINALS. The list comes from the posted schedule and nowhere else.

**A HOLD item is never in the posted schedule, the weekly list, an email subject, a commit message or a branch name.** It is kept in the web team's file. It is not merged to main until the hold has ended. Its queue entry is titled with the REQ number only, and it does not go on staging, where others can see it. **On the day, the requester phones the web developer once the people affected have been told. No call by 10 minutes before the time: pull the entry.** An embargoed item may be listed as "news item" with its time and nothing else. When the hold ends, the next weekly list may carry it. On Friday by 4:00 p.m. the web developer reads the coming list for anything on HOLD before Opal sends it.

#### 10. Contacts

| **Who**                    | **For**                                                         | **Email**                        | **Phone** |
|----------------------------|-----------------------------------------------------------------|----------------------------------|-----------|
| **Web developer:** name    | Code, hotfixes, HOLD items. Content when Opal is away.          | web-requests@quindarofreight.com | fill in   |
| **Opal Harris**            | Content, requests, weekly list. Purges.                         | oharris@quindarofreight.com      | fill in   |
| **Nathan Luna**            | Edge and security headers. Code when the web developer is away. | nluna@quindarofreight.com        | fill in   |
| **Platform on-call desk**  | Rollback, purge not working, site down. 24 hours.               |                                  | fill in   |
| **MyQuindaro portal team** | Portal menu and pages.                                          | portal-team@quindarofreight.com  |           |

Away dates, slots and freezes are in the release calendar. Away in May and June: Stephanie Boudreaux May 11 to 22; Nathan Luna May 14 to 22; Opal Harris June 1 to 5; Homer Franklin June 9 to 11; Tiffany Cole June 15 to 19.

**Assumed, to be confirmed by May 4:** the Platform on-call desk can run make rollback at any hour; the CMS can unpublish a page and cancel a queued entry; staging can be loaded with the whole of main on request.

#### Revisions

| **No.**    | **Date**       | **Change**                                                                                                                                                                                                                                                                                                          |
|------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **WRP-01** | June 2019      | First issue.                                                                                                                                                                                                                                                                                                        |
| **WRP-02** | March 13, 2023 | Weekly train moved from Thursday to Friday. CMS section added.                                                                                                                                                                                                                                                      |
| **WRP-03** | May 4, 2026    | Rewritten. **Three WRP-02 instructions are withdrawn because following them caused the failures:** saving pictures over the old ones and purging; putting only a date in publishAt; removing old tariffs from the site. New: four changes a slot, the main and production check, the purge table, HOLD, the freeze. |
