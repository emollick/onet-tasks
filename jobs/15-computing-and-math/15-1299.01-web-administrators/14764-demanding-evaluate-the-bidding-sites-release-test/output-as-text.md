# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RTR-07\_Evaluation\_Workbook.xlsx

[Open the file](output/RTR-07_Evaluation_Workbook.xlsx) · Excel workbook, 77 KB

**Sheet: Start here**

| RTR-07 evaluation: working papers |   |
|---|---|
| Goes with the report to Denise. Records through April 17, 2026. Nothing was run; this is all from the folder Brandon left. |   |
| Sheet | What it is for |
| Cases | All 103 cases: verdict, why, what to do, and what happens to each from 5.0 on. |
| Escapes | The 21 problems that reached the live site since 4.1 and how each got past the gate. |
| Gate day | The plan from 5.0 on: timetable, minute-by-minute list for Jin and Ethan, practice sale to set up. |
| Go rules | What green means from 5.0 on, and the wording to change in RTR-07. |
| Timothy items | All 15 quote items: buy or not, order, hours, week, and how we know each is done. |
| 5.0 dates | Day by day from April 27 to June 16, with the conditions for going on or going back. |
| Scoreboard | Section 7 of the routine, measure by measure, worked out again. |
| Fault exercise | Timothy's 25 faults, scored again. |
| Rules | The 40 bid rules and whether anything really checks them, now and after the plan. |
| Gate history | The 16 gates: what was tested, what shipped, ties, and the minutes really spent on the hand cases. |
| Tickets | All 86 tracker tickets and how I counted each. The scoreboard counts from here. |
| Assumptions | What I assumed, what I could not see, and questions for Paul and Timothy. |
| Do these first |   |
| Who | What |
| Paul, now | Two winners on one lot is still live. WEB-2532 was closed on the row lock in 4.11, but BID-014 has failed first try in 4 of the 7 full runs since, including each of the last three gates, and WEB-2646 came after it. Fix it in 5.0 and in the current version. Either one could be running the June 10 … |
| Web administrator, as soon as staging access is set up | Check the \$2,500 cap on a \$40,000 lot on the current version. premium.php was changed after the March 31 gate and shipped without a run (4.15). The browser cases that ran at 4.16 stop at \$8,000, and INV-009 was recorded in under a minute. The last after-hours edit to that file, June 24 last year, … |
| Web administrator, night of every sale until the tie fault is fixed | Look for lots with two equal top bids before anyone is told to collect. The earlier bid wins (R-17). |
| Paul, by Friday, May 15 | Show how we go back to the current version after May 20 invoices are out. If it cannot be done, 5.0 waits for June 16. |

**Sheet: Cases**

| Every case in the catalog, with a verdict |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verdict is on whether the case can catch the thing it is named for. Money rule = Class A in the Online Bid Rules. History counts all 16 gates since April 2025; browser cases had 24 full runs. "Failed first try" leaves out page timeouts. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Title | Method | Rule | Money rule | Planned min | Verdict | Why | What to do | How | From 5.0 on | What the history shows |
| ACC-001 | Sign in | Auto | R-01 | No |   | Good | Signs in and reads the bidder number. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| ACC-002 | Five wrong passwords lock the account | Auto | R-01 | No |   | Good | Real lockout, checked on the page and in the account record. Caught WEB-2230. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| ACC-003 | Registration will not go through with blanks | Auto | R-02 | No |   | Good | Every blank field must be flagged. Caught WEB-2543. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| ACC-004 | New bidder gets a unique bidder number | Auto | R-03 | No |   | Good | Registers two bidders and counts holders of the number. | Keep |   | Browser suite, every build | Never failed |
| ACC-005 | Terms accepted before first bid | Auto | R-04 | No |   | Good | Button off and bid refused at the server. | Keep |   | Browser suite, every build | Never failed |
| ACC-006 | Address change is kept | Auto | R-02 | No |   | Good | New address each run, read back after reload. Caught WEB-2335 and WEB-2619. | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs |
| ACC-007 | Saved lots show on account page | Auto | R-11 | No |   | Good | Saves a lot and finds it on the account page. Does not look at the star on the lot page (WEB-2672). | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs. 1 page timeout |
| ACC-008 | Signed out after 30 idle minutes | Auto | R-07 | No |   | Good | Moves the browser clock only, not the server session. Caught S-04, so good enough. | Keep |   | Browser suite, every build | Never failed |
| ACC-010 | Sign out ends the session | Auto | R-07 | No |   | Good | Account page asks for sign-in after sign-out. | Keep |   | Browser suite, every build | Never failed |
| ACC-011 | Password reset link works for an hour | Auto | R-05 | No |   | Skipped in code | Off since Oct 13, 2025. The reset link broke for everyone in 4.12 (WEB-2596) and nothing was looking. | Change | Do it by hand until T-11 is bought. Request a reset, open the link, set a password. | Web administrator, morning (5 min) | Skipped in 13 of 24 runs |
| ACC-012 | New bidder over \$50,000 is held for approval | Manual | R-06 | Yes | 15 | Good | One bid each side of \$50,000. Really run at all 16 gates. | Keep | Also stands in for BID-012. | Ethan, 3:00 pm | Really run at 16 gates |
| ACC-013 | Walk through registration form | Manual | R-02 | No | 12 | Repeat of a browser case | ACC-003 refuses the blanks. ACC-004 and NTF-001 register good ones. | Retire | Part of T-12. No need to automate it, it already is. | Not run | Really run at 16 gates |
| ACC-014 | Sign in, wrong password, lockout | Manual | R-01 | No | 10 | Repeat of a browser case | ACC-001 and ACC-002 do the same thing. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| ACC-015 | Office approval queue | Manual | R-06 | Yes | 12 | Good | Approve and decline both reach the bidder. Really run at all 16 gates. No browser twin. | Keep | Use the bid held in ACC-012. | Ethan, 3:17 pm | Really run at 16 gates |
| ADM-001 | New lot saves, edit log written | Auto | R-37 | No |   | Good | Lot saved, log shows who. Does not check the time in the log. | Keep |   | Browser suite, every build | Never failed |
| ADM-002 | Serial number required on powered equipment | Auto | R-37 | No |   | Good | Caught WEB-2675 at the April 14 gate. 4.16 shipped with it open, fix due in 4.17. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs. 1 page timeout |
| ADM-003 | Bidders cannot open sale office | Auto | R-37 | No |   | Good | Asks for the page as a bidder, expects 403. | Keep |   | Browser suite, every build | Never failed. 1 page timeout |
| ADM-004 | Spreadsheet import brings in every row | Auto | R-37 | No |   | Good | 120 in, 120 saved, none skipped. Caught WEB-2416. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| ADM-005 | Enter a lot, change it, read the edit log | Manual | R-37 | No | 18 | Repeat of a browser case | ADM-001 covers save and who. We lose the check on the log time (found WEB-2344, an hour off, Sev 4). | Retire | Part of T-12. Already automated apart from the time stamp. | Not run | Really run at 16 gates (1 failed) |
| ADM-006 | Upload 20 photos, reorder, set cover | Manual | R-10 | No | 20 | Good | Found a real problem (WEB-2242) and has no browser twin. Photos are not a money rule. | Run when touched | Run when a release touches photos or the uploader. 20 min from the spare time. | When photo code changes | Really run at 16 gates (1 failed) |
| ADM-007 | Withdraw a lot that already has bids | Manual | R-13 | No | 12 | Good | Found WEB-2526. No browser twin: CAT-012 starts from a lot that is already withdrawn. | Keep | Include the last part, lot off the invoice. WEB-2287 was that. | Jin, 3:22 pm | Really run at 16 gates (1 failed) |
| BID-001 | Place a bid through the confirm step | Auto | R-18 | No |   | Good | Amount on the confirm step, price and leader all checked. | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs |
| BID-002 | Bid below next increment refused | Auto | R-15 | Yes |   | Good | Refused with the right minimum, price unchanged. | Keep |   | Browser suite, every build | Never failed |
| BID-003 | Signed-out visitor sent to sign in | Auto | R-01 | No |   | Good | Checks the trip to sign-in, not the trip back to the lot. | Keep |   | Browser suite, every build | Never failed |
| BID-004 | Bid history hides names | Auto | R-21 | No |   | Good | Number shown, name not shown. Caught WEB-2255. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| BID-005 | Next bid follows the increment table | Auto | R-15 | Yes |   | Good, with a gap | Catalog says every band. The code tries \$4,000, \$7,500 and \$15,000, all mid-band, three bands of six. WEB-2634 was at exactly \$10,000 (also \$1,000, \$5,000, \$25,000). | Fix | T-08. Prices on, just under and just over each break: \$1,000, \$5,000, \$10,000, \$25,000, \$50,000. | Browser suite, every build | Never failed. 1 page timeout |
| BID-006 | Max bid goes up only as far as it has to | Auto | R-16 | Yes |   | Good | Price and leader both checked. Caught WEB-2385. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs. 1 page timeout |
| BID-007 | Raising your own max leaves price alone | Auto | R-16 | Yes |   | Good | Compares stored price before and after. | Keep |   | Browser suite, every build | Never failed |
| BID-008 | Reserve status on lot page | Auto | R-20 | Yes |   | Good, with a gap | Wording is checked. Nothing checks the second half of R-20, that the reserve figure never shows. | Keep | Jin looks for the figure on the lot page and in the lot feed during the unscripted time. | Browser suite, every build | Never failed |
| BID-009 | Placed bid cannot be withdrawn online | Auto | R-18 | No |   | Good | No control on the page and the server refuses. | Keep |   | Browser suite, every build | Never failed |
| BID-010 | Outbid banner appears without refresh | Auto | R-34 | Yes |   | Cannot fail | The check sits in a try/catch that logs "banner slow on staging, continuing". No banner at all still passes. | Fix | T-03. Take out the try/catch. | Browser suite, every build | Never failed |
| BID-011 | Bid count matches bids placed | Auto | R-21 | No |   | Cannot fail | Expects the row count to be 0 or more. It always is. | Fix | T-03. Expect the exact count the two max bids should produce. | Browser suite, every build | Never failed |
| BID-012 | Bid over approval limit is held | Auto | R-06 | Yes |   | Skipped in code | Off since July 18, 2025. The hold at \$50,000 is really checked by hand in ACC-012. | Change | Leave off until T-11 is bought. ACC-012 carries R-06. | Covered by ACC-012 | Skipped in 18 of 24 runs |
| BID-013 | Quick-bid button bids one increment | Auto | R-15 | Yes |   | Good | Stored price goes up one increment. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| BID-014 | Two bidders, same max, same moment | Auto | R-17 | Yes |   | Result ignored | The right check. Red on first try in 10 of 24 full runs, at 9 of 16 gates, each time with two "You are winning" badges. Retries turned every one green. The catalog calls it flaky. It is WEB-2277, WEB-2532 and WEB-2646. | Fix | T-02: retries off, 20 times each run, 20 of 20 needed. T-03: also check the stored leader is the earlier bid and only one winning email goes out. | Browser suite, every build (20 times) | Failed first try in 10 of 24 runs, 10 turned green by retry |
| BID-015 | Place a bid, read the confirm screen | Manual | R-18 | No | 10 | Repeat of a browser case | BID-001 checks the same amount on the same screen. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| BID-016 | Two desks, same lot, same max bid | Manual | R-17 | Yes | 20 | Repeat of a browser case | Two people cannot press inside the same second. It passed at all 16 gates while the fault was live. BID-014 does it properly. | Retire | Replaced by BID-014, 20 times. | Not run | Really run at 16 gates |
| BID-017 | Reserve wording on lot page | Manual | R-20 | Yes | 10 | Repeat of a browser case | BID-008 checks the same two wordings. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| BID-018 | Bid from a phone | Manual | R-22 | No | 20 | Good, with a gap | Only ever run on the office Galaxy. Android phones are 22% of sessions, iPhones 41% and iPads 5%. WEB-2357 was iPhone only. | Change | Run it on an iPhone, in Safari. NTF-005 keeps the Galaxy in use. | Ethan, 2:24 pm | Really run at 16 gates |
| CAT-001 | Lot page shows required facts | Auto | R-08 | No |   | Good | Make, model, year, serial, place and lot number. Does not check hours or miles. | Keep | One-line addition for hours when someone is next in the file. | Browser suite, every build | Failed first try in 1 of 24 runs |
| CAT-002 | Keyword search | Auto | R-09 | No |   | Good | Only matching lots. Caught WEB-2464. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs. 1 page timeout |
| CAT-003 | Category and make filters together | Auto | R-09 | No |   | Good | Exact count and no other makes. Caught WEB-2248. County is not checked here or anywhere (WEB-2453). | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| CAT-004 | Clear filters | Auto | R-09 | No |   | Good | Exact counts before and after. Caught WEB-2552. | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs |
| CAT-005 | Sort by closing order | Auto | R-11 | No |   | Good | Number order, 24 to a page. Caught WEB-2207 and WEB-2614. | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs |
| CAT-006 | Paging keeps the filter | Auto | R-11 | No |   | Good | Filter and exact count on page 2. Caught WEB-2444. | Keep |   | Browser suite, every build | Failed first try in 2 of 24 runs |
| CAT-007 | Photo gallery opens | Auto | R-10 | No |   | Cannot fail | Never waits for the gallery. The last line is true whether it opens or not. | Fix | One line: expect the gallery toBeVisible. Paul or the web administrator, no Timothy hours. | Browser suite, every build | Never failed. 1 page timeout |
| CAT-008 | Photo zoom | Auto | R-10 | No |   | Skipped in code | Off since June 20, 2025. No rule asks for zoom. | Retire | Take it out of the file. | Not run | Skipped in 19 of 24 runs |
| CAT-009 | Closing time shown with zone | Auto | R-12 | Yes |   | Good, with a gap | Runs in Central time only. 25% of bidders are in Mountain time. WEB-2349 was theirs. | Change | Hand check with a PC set to Mountain time until T-09 is bought. | Browser suite, every build. Mountain time by hand, web administrator (10 min) | Never failed. 1 page timeout |
| CAT-010 | Category counts add up | Auto | R-09 | No |   | Good | Nine categories that add to 120. Caught WEB-2369. | Keep | Needs the sample sale reloaded first or it fails on the count. | Browser suite, every build | Failed first try in 1 of 24 runs |
| CAT-011 | Search with no match | Auto | R-09 | No |   | Good | Message shown, no lots. Caught WEB-2226. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| CAT-012 | Withdrawn lot marked, takes no bids | Auto | R-13 | No |   | Good | Marked, and the server refuses the bid. | Keep |   | Browser suite, every build | Never failed |
| CAT-013 | Shared lot link | Auto | R-08 | No |   | Good | Opens the right lot. Caught WEB-2302. | Keep |   | Browser suite, every build | Failed first try in 1 of 24 runs |
| CAT-014 | Related lots listed | Auto | R-08 | No |   | Cannot fail | Expects the number of related lots to be 0 or more. Missed S-13. | Retire | No rule asks for related lots. If someone wants it kept, expect 1 to 4. | Not run | Never failed |
| CAT-015 | Search and filters by hand | Manual | R-09 | No | 15 | Repeat of a browser case | CAT-002, 003, 004 and 011 do it with exact counts. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| CAT-016 | Read five lot pages against the sheet | Manual | R-08 | No | 15 | Repeat of a browser case | CAT-001 does it, apart from hours or miles. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| CAT-017 | Sort and page through | Manual | R-11 | No | 10 | Repeat of a browser case | CAT-005 and CAT-006 do it. | Retire | Part of T-12. Already automated. | Not run | Really run at 16 gates |
| CAT-019 | Print the catalog PDF | Manual | R-08 | No | 12 | Good | Found WEB-2272 and WEB-2390, both cosmetic. No browser twin. | Run when touched | Run when the catalog template changes. 12 min from the spare time. | When the catalog PDF changes | Really run at 16 gates (2 failed) |

… (61 more rows in the original file)

**Sheet: Escapes**

| Problems that reached the live site since 4.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 in all: 10 logged as Production and 11 logged as Support desk. Duplicates (4) and calls that were not faults (2) are left out, and the dollars on duplicates are not added again. Cost is the tracker's own figure. WEB-2646 is the same fault as WEB-2532, counted as its own event because it hit … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Release it came in | Logged as | What happened | Rule | Money rule | Cost | Case that should have caught it | What that case did at the gate | How it got past | In a few words | What stops it next time | Timothy item |
| WEB-2277 | 2025-06-11 | 4.3 | Production | Lot 318: two bidders both told they were winning | R-17 | Yes | 11250 | BID-014, BID-016 | BID-014 failed first try on the shipped build (77fa1d8, June 3) and passed on retry. BID-016 passed by hand. | Failed first, retry turned it green | The gate saw this eight days before the sale. A retry counted it as a pass. Closed as "could not reproduce". | Ties tested 20 times with no retries, and the fault itself fixed. | T-02 |
| WEB-2281 | 2025-06-11 | 4.2 | Production | Nine lots closed without extending after a late max bid | R-24 | Yes | 18400 | CLS-003, CLS-007, CLS-009 | All three passed at 4.2. | Check could not fail | CLS-003 skips its own check when there is no extension. CLS-007 feeds itself the answer. CLS-009 used a plain bid, the fault was max bids only. Live from May 13 to the June 24 release. | Rewrite CLS-003 and CLS-007. CLS-009 uses a max bid as well. | T-03 |
| WEB-2311 | 2025-07-17 | 4.4 | Support desk | Premium over \$2,500 on big lots | R-27 | Yes | 6900 | INV-003, INV-009 | INV-003 passed on the earlier build. INV-009 was not run, out of time. | Changed after the full test | The cap line was lost in a premium.php edit at 5:40 pm, after the suite had finished. That build never had a browser run. INV-003 at \$8,000 would not have seen it anyway. | Only a tested build can go live (T-01) and the cap has its own price in the test (T-08). INV-009 really done. | T-01 + T-08 |
| WEB-2349 | 2025-08-06 | 4.5 | Support desk | West River bidders an hour out on closing time | R-12 | Yes | 3100 | CAT-009 | Passed at 4.5. | Not the bidder's phone or time zone | The suite only runs in Central time. A Mountain bidder saw 7:00 PM MDT for a 7:00 Central close. | Mountain time check by hand each gate. T-09 when there is money. | T-09 (by hand for now) |
| WEB-2357 | 2025-08-06 | 4.5 | Support desk | Cannot press Place bid on iPhone | R-22 | No | 4800 | BID-018 | Passed at 4.5 on the Galaxy. | Not the bidder's phone or time zone | Fault was in Safari on iPhone. No iPhone in the routine, by hand or in the suite. | BID-018 on an iPhone. T-09 when there is money. | T-09 (by hand for now) |
| WEB-2393 | 2025-08-28 | 4.6 | Production | Card hold taken twice, 31 bidders | R-31 | Yes | 9600 | PAY-002, PAY-005 | PAY-002 passed. PAY-005 recorded as passed in under a minute (planned 15). | Check could not fail | PAY-002 gets a made-up answer that always says 1 hold. PAY-005 would have shown two. | Real sandbox calls. PAY-005 really done. | T-05 |
| WEB-2430 | 2025-09-24 | 4.7 | Support desk | Outbid emails 25 to 40 minutes late | R-34 | Yes | 2700 | NTF-002, NTF-005 | NTF-002 passed. NTF-005 was not run, out of time. | Staging or load check not like the live site | Staging sends mail inside the page request. Production queues it, and it sat behind photo jobs. | Staging gets the same queue and workers. Run a photo import while NTF-002 runs. | T-06 |
| WEB-2453 | 2025-10-17 | 4.8 | Support desk | County filter: Lincoln shows Minnehaha lots | R-09 | No |   | None | CAT-015 covers category, make and keyword. Nothing covers county. | No case for it | R-09 names county as a filter. It was never written into a case. | Jin tries the county filter in the unscripted time. One-line case when someone is next in the file. | None |
| WEB-2491 | 2025-11-13 | 4.9 | Production | Exempt farm buyers charged sales tax | R-28 | Yes | 5200 | INV-005, INV-010 | INV-005 passed. INV-010 recorded as passed in under a minute (planned 18). | Check could not fail | INV-005 skips its own check when the exemption note is missing, and the note was missing because the flag was not read. | Rewrite INV-005. INV-010 really done. | T-04 |
| WEB-2498 | 2025-11-20 | 4.9 | Support desk | Newsletter sign-up box does nothing in News | None | No |   | None | No case for the sign-up box. | No case for it | Not a rule, low severity. CMS-007 clicks links, and at 4.9 was recorded in under a minute. | Accept it. | None |
| WEB-2532 | 2025-12-03 | 4.10 | Production | Lots 122 and 407: two winners each | R-17 | Yes | 14300 | BID-014, BID-016 | BID-014 failed first try in both runs on Nov 25, twice in a row on the shipped build (90be3d1). Passed on retry each time. | Failed first, retry turned it green | Release log: "Two retries, green." Eight days later two lots had two winners each. | Ties tested 20 times with no retries, and the fault itself fixed. The December row lock has not stopped the case failing. | T-02 |
| WEB-2534 | 2025-12-03 | 4.10 | Production | Bids timing out 7:02 to 7:13 pm as first lots closed | R-26 | Yes | 22000 | LOAD-01 | Passed on Dec 1: 221 ms, no errors. | Staging or load check not like the live site | The load check reads a saved catalog page. It never places a bid. The tracker notes that catalog pages stayed quick all through the trouble. | Load test that bids, on staging set up like the live site. | T-07 (needs T-06) |
| WEB-2564 | 2025-12-18 | 4.11 | Production | Last lot left out of invoice total | R-29 | Yes | 4100 | INV-004, INV-012 | INV-004 passed on the earlier build. INV-012 was not run, out of time. | Changed after the full test | An invoice template tidy went in with the fixes. Only the two failed cases were run again on the build that shipped. | Full browser run on every build that ships. | T-01 |
| WEB-2570 | 2026-01-05 | 4.11 | Support desk | Past sale results pages have no photos | R-14 | No |   | None | No case. The one rule the scoreboard lists as uncovered. | No case for it | Past results pages are not looked at. | Accept it. No money rule. T-13 would have, at 16 hours. | None |
| WEB-2596 | 2026-01-19 | 4.12 | Support desk | Password reset link says expired right away | R-05 | No |   | ACC-011 | Skipped in code since Oct 13, 2025. | Case switched off | A skipped case does not lower the pass rate, so nobody saw the gap. Nobody could reset a password. | By hand each gate, five minutes. T-11 when there is money. | T-11 (by hand for now) |
| WEB-2609 | 2026-01-23 | 4.12 | Production | Hauling not taken off consignor statements | R-30 | Yes | 7350 | INV-006, INV-011 | INV-006 passed. INV-011 recorded as passed in under a minute (planned 25, with a calculator). | Check could not fail | INV-006 compares the page with the service the page reads, so a wrong sum agrees with itself. | Rewrite INV-006 with the dollars written in. INV-011 really done. | T-04 |
| WEB-2634 | 2026-02-18 | 4.13 | Production | Next bid wrong at exactly \$10,000 | R-15 | Yes | 8600 | BID-005 | Passed at 4.13. | Right check, wrong prices | Prices tried were all mid-band. The fault was at exactly \$1,000, \$5,000, \$10,000 and \$25,000. | Prices on, under and over every break. | T-08 |
| WEB-2641 | 2026-02-18 | 4.13 | Production | Reserve-not-met lots marked Sold, winning emails sent | R-25 | Yes | 12700 | CLS-006, CLS-010 | Both passed on the earlier build. | Changed after the full test | The reserve label was reworded along with the fixes, in status\_label.php. Only the two failed cases were run again. CLS-006 would have caught it. | Full browser run on every build that ships. | T-01 |
| WEB-2646 | 2026-02-19 | 4.13 | Support desk | Lot 214: caller and another man both say they were winning | R-17 | Yes |   | BID-014, BID-016 | BID-014 passed on the one run at 4.13. It had failed first try at 4.12 and was green on retry. | Failed first, retry turned it green | Came and went as it always does. One run is not enough, and the earlier failures had been written off. Closed as "cannot reproduce" because of the row lock. | Reopen this ticket. Same fix as WEB-2532. | T-02 |
| WEB-2654 | 2026-02-20 | 4.13 | Support desk | Wire instructions give no reference number | R-32 | Yes | 1900 | PAY-006 | Not run at 4.13, out of time. | Hand case not run | PAY-006 is next to last in the list. | PAY-006 really done at every gate. | None (hand case) |
| WEB-2672 | 2026-04-02 | 4.14 | Support desk | Saved-lot star does not fill in until refresh | R-11 | No |   | None | ACC-007 checks the account page, not the star. | No case for it | Cosmetic. Fixed in 4.16. | Accept it. | None |
| Total |   |   |   |   |   |   | 132900 |   |   |   |   |   |   |
| How they got past |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Way through |   |   |   |   | Problems |   | Cost |   |   |   |   |   |   |
| Check could not fail |   |   |   |   | 4 |   | 40550 |   |   |   |   |   |   |
| Failed first, retry turned it green |   |   |   |   | 3 |   | 25550 |   |   |   |   |   |   |
| Staging or load check not like the live site |   |   |   |   | 2 |   | 24700 |   |   |   |   |   |   |
| Changed after the full test |   |   |   |   | 3 |   | 23700 |   |   |   |   |   |   |
| Right check, wrong prices |   |   |   |   | 1 |   | 8600 |   |   |   |   |   |   |
| Not the bidder's phone or time zone |   |   |   |   | 2 |   | 7900 |   |   |   |   |   |   |
| Hand case not run |   |   |   |   | 1 |   | 1900 |   |   |   |   |   |   |
| Case switched off |   |   |   |   | 1 |   | 0 |   |   |   |   |   |   |
| No case for it |   |   |   |   | 4 |   | 0 |   |   |   |   |   |   |
| Total |   |   |   |   | 21 |   | 132900 |   |   |   |   |   |   |
| Problems that cost money |   |   |   |   | 15 |   |   |   |   |   |   |   |   |
| Each problem is put under its main cause. WEB-2311 had two: the late edit, and no browser price above the cap. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Gate day**

| Gate day from 5.0 on |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Jin and Ethan, three hours each, as now. Browser cases move to the morning so the hand cases start on a build that is already clean. If a yellow case is not done, the gate is not green. |   |   |   |   |   |   |   |
| The day |   |   |   |   |   |   |   |
| From | To | Who | Min | What | Detail |   |   |
| 08:30 | 09:30 | CI | 60 | Browser suite on the build | About 45 minutes as now, plus about 15 for running BID-014 20 times. Reload the sample sale first: two gates failed on 119 and 121 lots. |   |   |
| 09:30 | 10:00 | Web admin | 30 | Read first-try results | Any money case red on first try goes to Paul. |   |   |
| 10:00 | 11:30 | Paul | 90 | Fixes | For 5.0 gates Paul is needed from 10:00, not 1:00. |   |   |
| 11:30 | 12:30 | CI | 60 | Browser suite again if anything was fixed | Whole suite, new build. Never only the failed cases. |   |   |
| 10:00 | 12:45 | Web admin | 165 | Short hand checks and set-up | CAT-009 with the PC on Mountain time (10), ACC-011 password reset (5), PAY-004 one receipt (5), CLS-008 watch 12 lots close (25, for 5.0 and whenever the bid engine changes). Then set up the practice sale below on the latest build. |   |   |
| 13:00 | 16:00 | Jin, Ethan | 180 | Hand cases | Lists below. |   |   |
| 15:45 | 15:45 | Paul | 0 | Last moment for a fix | Later than this there is no time to run the suite again, so the release waits a week. |   |   |
| 15:50 | 16:50 | CI | 60 | Browser suite again if anything was fixed since the last run | On the exact build that will ship. Reload the sample sale first. Jin or Ethan repeats the hand cases the fix touched, from the spare time. |   |   |
| 17:00 | 17:00 | Web admin | 0 | Go or no-go | See Go rules. |   |   |
| 19:00 | 19:15 | Paul | 15 | Deploy, then a quick look | The lock (T-01) checks the build. Web administrator signs in on the live site, opens a lot and an invoice. |   |   |
| Change-over between cases, minutes |   |   | 2 | Past gates ran about one minute between cases. Two here. |   |   |   |
| Minutes each person has |   |   | 180 |   |   |   |   |
| Jin Rahman |   |   |   |   |   |   |   |
| Case | Start | Finish | Min | What | Do | Right answer | Needs |
| JIN-01 | 13:00 | 13:45 | 45 | Use the site, no script | Whatever changed in the release. For 5.0: invoices, statements, card holds, then bidding. Look for the reserve figure and other bidders' maxes where they should not be. Try the county filter. | Anything found is in the tracker by 1:45. | Own work first, so there is still time to fix. Stops at 1:45. |
| INV-011 | 13:47 | 14:12 | 25 | Work out one consignor statement on paper | Practice sale, consignor with hauling and advertising. Calculator. | Matches to the cent. | Closed practice sale |
| INV-009 | 14:14 | 14:29 | 15 | Premium on a \$40,000 lot | Buyer 1. | \$2,500.00 | Closed practice sale |
| INV-010 | 14:31 | 14:49 | 18 | Exempt and taxable buyer side by side | Buyer 2 (exempt) and buyer 3. | Exempt \$0.00. Taxable matches the county table. | Certificate on file |
| INV-012 | 14:51 | 15:03 | 12 | Read a three-lot invoice | Buyer 3. | Lines, premium, tax and total add up. | Closed practice sale |
| INV-013 | 15:05 | 15:20 | 15 | Credit memo after a lot is voided | Void buyer 3's \$10,000 lot. | Lot, \$1,000 premium and its tax all come back. | After INV-012 |
| ADM-007 | 15:22 | 15:34 | 12 | Withdraw a lot that already has bids | Open lot with two bids. Leave a bidder page open without refreshing. | Bids stop at once, bidders told, lot off the invoice. | Open lot with bids |
| Case minutes |   |   | 142 |   |   |   |   |
| Change-overs |   |   | 12 |   |   |   |   |
| Spare, for repeats and "run when touched" cases |   |   | 26 |   |   |   |   |
| Ethan Dunn |   |   |   |   |   |   |   |
| Case | Start | Finish | Min | What | Do | Right answer | Needs |
| PAY-005 | 13:00 | 13:15 | 15 | Card hold on the processor sandbox | Double click Save card. | One \$500 hold in the processor's own screen. | Sandbox sign-in |
| CLS-009 | 13:17 | 13:37 | 20 | Late bids extend the lot | In the last three minutes: one plain bid, then one MAX bid. | Close moves to three minutes after each bid. | Open lot closing about 1:30 |
| NTF-006 | 13:39 | 13:51 | 12 | Read winner and loser emails | The lot that just closed. | Right lot, right person, one winner. | After CLS-009 |
| PAY-007 | 13:53 | 14:08 | 15 | Release holds for non-winners | Web administrator runs the release job. | Hold gone in the processor's screen for the bidder who won nothing. | After PAY-005, and a closed sale |
| PAY-006 | 14:10 | 14:22 | 12 | Wire and ACH instructions | Invoice over \$5,000. | Right account. Invoice number given as the reference. | Closed practice sale |
| BID-018 | 14:24 | 14:44 | 20 | Bid from a phone: iPhone | Safari on an iPhone. Search, bid, confirm, saved lots. | All work, every button can be pressed. | An iPhone on the desk |
| NTF-005 | 14:46 | 14:58 | 12 | Outbid notice opened on the Galaxy | Open the caught message on the phone, follow the link. | Sent within two minutes, link opens the right lot. | Mailbox open on the Galaxy |
| ACC-012 | 15:00 | 15:15 | 15 | New bidder over \$50,000 is held | One bid each side of \$50,000. | Over is held and the office told. \$50,000 goes through. | New bidder account |
| ACC-015 | 15:17 | 15:29 | 12 | Office approval queue | Approve one, decline one. | Both reach the bidder. | After ACC-012 |
| Case minutes |   |   | 133 |   |   |   |   |
| Change-overs |   |   | 16 |   |   |   |   |
| Spare, for repeats and "run when touched" cases |   |   | 31 |   |   |   |   |
| Yellow = done every time, or the release waits. BID-018 and ADM-007 count as money cases here. Their rules are not Class A, but the iPhone fault cost \$4,800 and withdrawn lots end up on invoices. |   |   |   |   |   |   |   |
| Spare time does not cover everything. If a fix after 1:45 touches invoices or statements, all five INV cases are due again (85 minutes) and the release waits. |   |   |   |   |   |   |   |
| Run when touched: ADM-006 (20 min, photo code), CAT-019 (12 min, catalog PDF). No more than one of these fits in a gate. |   |   |   |   |   |   |   |
| Practice sale to set up before 1:00 (web administrator, allow 45 minutes) |   |   |   |   |   |   |   |
| Who | Hammer | Premium | Tax | Lots | Set up | Right answer | Used by |
| Buyer 1 | 40000 | 2500 | Either | One lot at \$40,000 | Taxable or not, the premium is what matters. | Premium stops at \$2,500. | INV-009, PAY-006 |
| Buyer 2 | 12000 | 1200 | \$0.00 | One lot at \$12,000 | Certificate on file. | Tax \$0.00, exemption noted, total \$13,200. | INV-010 |
| Buyer 3 | 1000 | 100 | County table | Lot 1 of three, \$1,000 | Taxable, South Dakota pickup county. |   | INV-010, INV-012 |
| Buyer 3 | 10000 | 1000 | County table | Lot 2 of three, \$10,000. This is the one to void. | Same. | Void takes off \$10,000, \$1,000 premium and its tax. | INV-012, INV-013 |
| Buyer 3 | 25500 | 2500 | County table | Lot 3 of three, \$25,500 | Same. Just over the cap. | Premium is \$2,500, not \$2,550. | INV-012 |
| Buyer 3 total | 36500 | 3600 | County table | Before tax: hammer plus premium |   | \$40,100 before tax | INV-012 |
| Consignor |   |   |   | Owns all five lots. Hauling \$350, advertising \$120, commission at the rate in the agreement. |   |   | INV-011 |
| Bidder 4 |   |   |   | Has a card hold and wins nothing. |   |   | PAY-007 |
| Open lots |   |   |   | One closing about 1:30 for CLS-009 and NTF-006. One with two bids for ADM-007. One for BID-018 and NTF-005. One each side of \$50,000 for ACC-012. |   |   |   |

**Sheet: Go rules**

| What green means from 5.0 on |   |   |
|---|---|---|
| Replaces sections 3 to 7 of RTR-07 v3.2. Rules 1 to 5 start with the 5.0 gates. |   |   |
|   | Rule | Why |
| 1 | Every browser case on a money rule passes first time on the exact build that will ship. Every hand case on a money rule is done that day and passes first time. If the build changes after a hand case, it is done again unless Paul writes down that the change cannot touch it. | A pass mark of 95 percent lets four or five cases fail, and it does not care which. |
| 2 | Not run, switched off or cut short counts as not passed on a money rule. BID-012 and PAY-004 are switched off in the suite, so their hand stand-ins must be done: ACC-012, and a receipt read in the morning. | Running out of time used to leave the score alone. Ten money cases have never been really done. |
| 3 | Two equal bids: BID-014 passes 20 times out of 20. | It comes and goes. One run proves little. |
| 4 | No second tries on money cases. A page timeout may be run again once, if the web administrator writes down why it was staging and not the site. | Expect these: 10 of the 24 full runs had a page timeout on a money case. "Expected 1, received 2" is never a timeout. |
| 5 | Only the tested build goes live. Any change, even one line, means the whole browser suite again and the hand cases it touches. Last fix at 3:45. | 4.4, 4.11, 4.13 and 4.15 shipped with untested changes (4.8 was a version number). Three of those five cost us \$23,700. |
| 6 | Emergency repairs between gates get the whole browser suite first, about an hour, and the hand cases they touch. | Hotfixes go straight out today. |
| 7 | Other failures do not hold a release by themselves. Each one is written down with an owner. If people cannot sign in, find a lot or open a page, it waits. | They matter, but they have not cost money. The exception was the iPhone button (WEB-2357, \$4,800), so BID-018 and ADM-007 are treated as money cases. |
| 8 | The web administrator decides. Only Denise can overrule a no, in writing. | One person, one answer. |
| 9 | A red gate is not a bad mark. Count problems that reached the live site, and what they cost. | A target of zero red gates rewards looking away. |
| Wording to change in RTR-07 |   |   |
|   | Section | Change |
|   | 3. Gate day | New timetable and lists (Gate day sheet). "From the top of the catalog" goes. |
|   | 4. Results and the go decision | Out: 95 percent, retries count as passes, not run does not count, all cases count the same. In: rules 1 to 4. |
|   | 5. Fixes on gate day | Out: small fixes re-run the failed case only, ride-alongs after 5:00, hotfixes straight out. In: rules 5 and 6. |
|   | 6. Load check | Replace with T-07, on staging, with bids. |
|   | 7. Scoreboard | Replace with three lines: problems that reached the live site and what they cost, money rules really checked, planted money faults caught. |
|   | 8. Keeping it current | Look at it after every problem that cost money, not once a year in March. Plant the money faults again twice a year. |
|   | Catalog | Retire 17 cases, fix or change the ones marked, add JIN-01. Correct BID-005: it does not check every band. |

**Sheet: Timothy items**

| Timothy's quote 2026-041: what to buy, and in what order |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 40 hours approved, nothing more this fiscal year. Buy T-01 to T-08, 38 hours, in the order shown. Timothy can do up to 20 hours a week from April 27 to May 22. Cost of past problems is the tracker figure for the faults each item goes after, not a promise of savings. |   |   |   |   |   |   |   |   |   |   |
| Item | Work | Hours | Buy? | Order | When | Running hours | Why | Past problems it goes after | What those cost | Done when |
| T-01 | Release lock | 3 | Buy | 1 | Apr 27 to May 1 | 3 | Five of 16 releases went out on a build that never had a full browser run, and hotfixes get none. | WEB-2564, WEB-2641 | 16800 | Deploy job refuses a build with no full run of its own. Try it with one. Must cover hotfixes too. |
| T-02 | First-try reporting | 2 | Buy | 2 | Apr 27 to May 1 | 5 | Retries hid the two-winner fault at 9 of 16 gates. | WEB-2277, WEB-2532, WEB-2646 | 25550 | BID-014 runs 20 times and one red is red. Ask him to include NTF-002 and NTF-003, which the quote leaves out. CMS-004 keeps its retries. |
| T-03 | Assertion review, bidding.spec.ts | 6 | Buy | 3 | Apr 27 to May 1 | 11 | Four closing and bidding cases on money rules cannot fail. | WEB-2281 | 18400 | BID-010, BID-011, CLS-003, CLS-004, CLS-007 rewritten, BID-014 also checks the stored leader and winning emails. That is his six. Plant S-18 and S-19 again: both must be red. |
| T-06 | Staging like production | 5 | Buy | 4 | Apr 27 to May 1 | 16 | Mail and photo jobs queue on the live site and not on staging. T-07 needs it. | WEB-2430 | 2700 | NTF-002 passes while a 120-lot photo import is running. |
| T-07 | Closing-night load test | 8 | Buy | 5 | May 4 to May 8 | 24 | The bid engine changes in 5.0. The load check we have never places a bid. | WEB-2534 | 22000 | 2,000 signed-in bidders, at least 1,200 bids a minute, no errors, slowest bids inside two seconds. First on 4.16 as a yardstick, then on 5.0 the week of May 11. |
| T-04 | Assertion review, INV cases | 6 | Buy | 6 | May 11 to May 15 | 30 | Tax and consignor statement cases cannot fail. After May 8, so it is written once, for the 5.0 pages. Earlier costs 3 hours more. | WEB-2491, WEB-2609 | 12550 | INV-003, INV-004, INV-005, INV-006 carry written-in dollars. Plant S-23 again: must be red. Take hauling off a statement: must be red. |
| T-05 | Card processor sandbox | 5 | Buy | 7 | May 11 to May 15 | 35 | Card holds move to the new module in 5.0 and every card case is answered by the test itself. | WEB-2393 | 9600 | Double click makes one hold at the sandbox. Ask him how he will stay under the rate limit that caused the mock. |
| T-08 | Edge-of-band data | 3 | Buy | 8 | May 11 to May 15 | 38 | Prices at the breaks and at the cap are where we have paid. | WEB-2634, WEB-2311 | 15500 | Plant S-20 and S-22 again: both must be red. |
| T-09 | Phone and zone runs | 4 | Next year, first |   |   |   | Worth having, does not fit. Covered by hand for 30 minutes a gate: BID-018 on an iPhone, CAT-009 in Mountain time. A real iPhone is also a better test of WEB-2357 than a pretend one. 5.0 does not change lot pages. | WEB-2349, WEB-2357 | 7900 |   |
| T-10 | Practice sale script | 9 | Next year, second |   |   |   | Good idea, 9 hours we do not have. The May 20 sale and the hand-worked practice sale stand in for it. |   | 0 |   |
| T-11 | Bring back the four skipped cases | 3 | Next year, third |   |   |   | ACC-011 and PAY-004 are done by hand in the morning, 10 minutes. ACC-012 covers BID-012. CAT-008 can go. | WEB-2596 | 0 |   |
| T-12 | Automate nine manual cases | 14 | No |   |   |   | All nine already have a browser case doing the same job. Stop doing them by hand and the 110 minutes come free. |   | 0 |   |
| T-13 | Forty more catalog and page cases | 16 | No |   |   |   | Raises the case count. The catalog side is already the strong side. R-14 is not a money rule. | WEB-2570 | 0 |   |
| T-14 | Pass-rate dashboard | 6 | No |   |   |   | Puts the number that misled us on the wall. |   | 0 |   |
| T-15 | Screenshot comparison | 10 | No |   |   |   | Looks, not money. CMS-006 and CMS-009 come out of gate day anyway. |   | 0 |   |
|   | To buy | 38 |   |   |   |   |   |   | 123100 |   |
|   | Approved | 40 |   |   |   |   |   |   |   |   |
|   | Held back | 2 |   |   |   |   |   |   |   |   |
|   | Whole quote | 100 |   |   |   |   |   |   | 131000 |   |
| Hours by week |   |   |   |   |   |   |   |   |   |   |
|   | Week | Hours | Limit |   | Items |   |   |   |   |   |
|   | Apr 27 to May 1 | 16 | 20 |   | T-01, T-02, T-03, T-06 |   |   |   |   |   |
|   | May 4 to May 8 | 8 | 20 |   | T-07 |   |   |   |   |   |
|   | May 11 to May 15 | 14 | 20 |   | T-04, T-05, T-08 |   |   |   |   |   |
|   | May 18 to May 22 | 2 | 20 |   | The 2 hours held back, if needed |   |   |   |   |   |
| The close calls |   |   |   |   |   |   |   |   |   |   |
| T-05 or T-09. Both fit in 40 hours with the rest, but not together (42). T-05 wins because 5.0 moves card holds and does not touch lot pages, and because a person with an iPhone covers most of T-09. |   |   |   |   |   |   |   |   |   |   |
| T-10 needs 9 hours and T-06. It could only come in by dropping the load test. The bid engine changes in 5.0 and nobody can check 2,000 bidders by hand, so the load test stays. |   |   |   |   |   |   |   |   |   |   |
| T-12 and T-13 were Brandon's pick, 30 of the 40 hours. The only past problem either would have met is WEB-2570, missing photos on old results, which cost nothing. |   |   |   |   |   |   |   |   |   |   |
| The 2 hours held back are for T-04 and T-05 running over on the 5.0 pages. If they are still there on May 20, use them for CAT-009 in Mountain time. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5.0 dates**

| Getting 5.0 in without betting the June sale on it |   |   |   |
|---|---|---|---|
| June 2 would make June 10 the first sale ever invoiced on the new module. There is no sale in between. May 20 is 68 lots, about \$90,000, all ours. |   |   |   |
| Date | Who | What | If not |
| Mon, Apr 27 | Denise | Tells Aaron. Buys T-01 to T-08. Moves 5.0 from June 2 to May 19. | Each lost week costs up to 20 of Timothy's hours. He is gone after May 22. |
| Apr 27 to May 1 | Timothy | T-01, T-02, T-03, T-06 (16 hours). |   |
| By Fri, May 1 | Paul | Says what he found on the tie fault, and when each version gets the fix. | Sale-night tie check stays on. If ties still fail on May 19 the gate is red, even though the live version has the same fault. No exceptions at the first gate under the new rules. |
| May 4 to May 8 | Timothy | T-07 (8 hours). Runs it on the current version first. That version has handled 1,885 bidders live (March 4), so it is the yardstick. |   |
| Fri, May 8 | Paul | 5.0 code complete and on staging. | If it is not on staging by Tuesday, May 12, stop. 5.0 goes to June 16. |
| May 11 to May 15 | Timothy | T-04, T-05, T-08 (14 hours). Load test run on 5.0. |   |
| Tue, May 12 | Jin, Ethan, Paul, web admin | Practice gate on 5.0 with the full hand list. Nothing goes live. Timothy's invoice and card cases will not be ready yet. | This is what finds trouble while there is still a week to fix it. Skip it and May 19 is a first try. |
| Fri, May 15 | Paul | Shows on staging how we go back after invoices are out, and what happens to card holds, open lots and max bids already in place when 5.0 goes live the night before a closing. | No way back, no May 19. 5.0 waits for June 16. |
| Tue, May 19 | All | The real gate. Green: 5.0 goes live at 7:00 pm. | Red: May 20 and June 10 run on the current version. 5.0 goes to June 16. Not June 2, which puts us back where we started. |
| Wed, May 20 | Paul, web admin | 68-lot sale on 5.0. Both on hand for closing. Before invoices go out, going back is a ten minute job. Hold the invoice emails until every invoice has been checked against a spreadsheet. | If anything is wrong before invoices, go back that night. |
| Thu, May 21, and Fri, May 22 | Web admin | Every statement checked. Card holds gone for bidders who won nothing, seen in the processor's screen. | Any wrong dollar amount: fix, and it has to pass the June 2 gate. |
| Tue, Jun 2 | Denise, web admin, Paul | Decide. 5.0 stays for June 10 only if all four are true: every May 20 invoice, hold and statement was right, or was fixed and has been gated; the load test passed on 5.0; ties pass 20 of 20; nothing Sev 1 or Sev 2 is open. | Go back to the current version, with the tie fix, through this gate. |
| Wed, Jun 10 | All | June Machinery, 640 lots, about \$6.1M. On 5.0, the arithmetic on every consignor statement goes through a spreadsheet before anyone is paid. | May 20 lots are all ours, so commission and hauling for outside consignors will be new that night. |
| Tue, Jun 16 | All | Next gate for 5.0 if it missed May 19 or was taken back. | Its first sale would be July 15, 310 lots, about \$2.9M. No small sale comes before that one, so plan a practice sale on staging. |

**Sheet: Scoreboard**

| Section 7, worked out again |   |   |   |
|---|---|---|---|
| Same releases as the original, 4.1 through 4.13, unless it says otherwise. Formulas count from the Tickets, Rules and Fault exercise sheets. |   |   |   |
| Measure | As published | Worked out again | What I make of it |
| Problems caught at the gate | 55 | 35 | The 55 is every ticket logged at a gate. It includes 13 where the check or staging was wrong and the site was fine, 4 duplicates and 3 that were not faults. |
| Problems that reached the live site | 10 | 20 | The 10 leaves out everything logged as Support desk. Ten of those were real, the premium cap and the iPhone button among them. |
| Share caught at the gate | 0.85 | 0.6364 | The target is 80 percent. Counted properly, the routine misses it. |
| Rules with at least one case | 39 of 40 | 22 of 40 | A case existing is not the same as a rule being checked. Worked out again: rules with a case that can fail and is really run. |
| of which money rules | Not shown | 6 of 19 | The number that matters. |
| Average gate pass rate | 0.969 | 0.9497 | Worked out again on first tries, same gates. Not much lower, and that is the point: a score made of 100 equal cases hardly moves when the money ones fail. It also leaves out cases nobody ran. Drop it. |
| Cases in the catalog | 103 | 52 | Size is not quality. Worked out again: cases I would call good as they stand. Drop the target of 100, it rewards padding. |
| Red gates | 0 | 9 | A target of zero red gates is a target for not finding things. Worked out again, all 16 gates: those where the two-winner case failed first try. On top of that, no gate had all its money cases done, so none of the 16 would be green under the new rules. |
| "Three releases in a row on v3.2 and nothing that cost us" |   |   |   |
| True, and it tells us nothing yet. 4.14, 4.15 and 4.16 have met one online sale: April 8, 44 lots, \$18,720, 85 bidders, paid by cash or check at pickup. No online invoice, no big closing. The last big sale, March 4, ran on 4.13 with its hotfix. |   |   |   |
| In those three gates the two-winner case failed first try every time, the ten money hand cases were recorded in under a minute twice and not reached once, and 4.15 shipped with an untested premium change. |   |   |   |
| v3.2 also dropped Jin's 45 minutes. Since then no gate has found anything above Sev 3. |   |   |   |
| What each way of looking has found at the gate, all 16 gates |   |   |   |
| How found | Real problems | Sev 1 and 2 | Time it took |
| Browser case | 20 | 2 | No staff time. 40 to 50 minutes of machine time a run. |
| Hand case | 6 | 1 | About 76 hours of Jin and Ethan over 16 gates. |
| Jin, no script | 11 | 6 | About 10 hours over 13 gates. |
| Quote these instead |   |   |   |
| Measure |   | Now | In plain words |
| Real problems the gate caught, 4.1 to 4.13 |   | 0.6364 | Of every three real problems, the gate stops about two. |
| Money rules really checked |   | 6 of 19 |   |
| Planted money faults caught |   | 2 of 8 |   |
| Cost of what got through since 4.1 |   | 132900 | Tracker figures, duplicates out. |

**Sheet: Fault exercise**

| Timothy's fault exercise, scored again |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A fair and useful exercise, and it should be repeated. The 79 percent should not be quoted. 17 of the 25 faults were on the catalog, accounts and page side because those are quick to plant; that side was already strong. |   |   |   |   |   |   |   |   |
| No. | What was broken | Area | Money rule | His result | Caught by | My result | Why I differ, or why it was missed | Fixed by |
| S-01 | Sign-in accepts any password | Accounts | No | Caught | ACC-002 | Caught |   |   |
| S-02 | Bidder number repeats | Accounts | No | Caught | ACC-004 | Caught |   |   |
| S-03 | Terms box not required | Accounts | No | Caught | ACC-005 | Caught |   |   |
| S-04 | Idle sign-out turned off | Accounts | No | Caught | ACC-008 | Caught |   |   |
| S-05 | ZIP not required | Accounts | No | Caught | ACC-003 | Caught |   |   |
| S-06 | Model missing from lot page | Catalog | No | Caught | CAT-001 | Caught |   |   |
| S-07 | Search ignores the keyword | Catalog | No | Caught | CAT-002 | Caught |   |   |
| S-08 | Make filter ignored | Catalog | No | Caught | CAT-003 | Caught |   |   |
| S-09 | Clear filters does nothing | Catalog | No | Caught | CAT-004 | Caught |   |   |
| S-10 | Closing order reversed | Catalog | No | Caught | CAT-005 | Caught |   |   |
| S-11 | Page 2 repeats page 1 size | Catalog | No | Caught | CAT-006 | Caught |   |   |
| S-12 | Category counts doubled | Catalog | No | Caught | CAT-010 | Caught |   |   |
| S-13 | Related lots box empty | Catalog | No | Missed |   | Missed | CAT-014 cannot fail. | Not worth fixing |
| S-14 | Import drops last row | Sale office | No | Caught | ADM-004 | Caught |   |   |
| S-15 | Bidders can open sale office | Sale office | No | Caught | ADM-003 | Caught |   |   |
| S-16 | Contact form mail not sent | Site pages | No | Caught | CMS-002 | Caught |   |   |
| S-17 | Home page sales out of order | Site pages | No | Caught | CMS-001 | Caught |   |   |
| S-18 | All lots close at once, no stagger | Closing | R-23 | Missed |   | Missed | CLS-004 cannot fail. It is not an edge case, no closing time is ever read. | T-03 |
| S-19 | Late max bid does not extend | Closing | R-24 | Left out |   | Missed | I count it. CLS-003 and CLS-007 stay green whether a late max bid extends the lot or not, so a green suite says nothing about whether the fault loaded. It is the same fault as WEB-2281, which cost \$18,400. | T-03 |
| S-20 | Increment one band low at exactly \$10,000 | Bidding | R-15 | Missed |   | Missed | BID-005 uses mid-band prices. Bidders hit the same fault on Feb 18 (WEB-2634). | T-08 |
| S-21 | Row lock taken off bid writes | Bidding | R-17 | Caught | BID-014, on first try only | Missed | Red, then green on retry is a green gate. BID-014 does the same with no fault planted (4.12, 4.14, 4.15, 4.16), so the red cannot be credited to this fault either. | T-02 and Paul's fix |
| S-22 | Premium cap removed | Settlement | R-27 | Missed |   | Missed | INV-003 is at \$8,000. Same as WEB-2311. | T-08 |
| S-23 | Exemption flag ignored | Settlement | R-28 | Missed |   | Missed | INV-005 skips its own check. Same as WEB-2491. | T-04 |
| S-24 | Reserve-not-met lot sold | Closing | R-25 | Caught | CLS-006 | Caught |   |   |
| S-25 | Invoice total drops a lot | Settlement | R-29 | Caught | INV-004 | Caught |   |   |
| Score |   | Caught | Out of | Share |   |   | How |   |
| As he reported it |   | 19 | 24 | 0.7917 |   |   | Leaves out S-19, counts S-21. |   |
| All 25 |   | 18 | 25 | 0.72 |   |   | S-19 and S-21 both count as missed. |   |
| Money faults |   | 2 | 8 | 0.25 |   |   | S-18 to S-25. |   |
| Everything else |   | 16 | 17 | 0.9412 |   |   | S-01 to S-17. |   |
| His score was counted over 24. Adding S-19 back makes 25, and moving S-21 to missed takes 19 down to 18. |   |   |   |   |   |   |   |   |
| "The misses on your money side are edge cases": they are not. Six of the eight money faults got through, and five of the six have also happened on the live site since June (S-19, S-20, S-21, S-22, S-23). |   |   |   |   |   |   |   |   |
| "Industry numbers run 60 to 80" is his own recollection and does not say which faults. The mix matters more than the number. |   |   |   |   |   |   |   |   |

**Sheet: Rules**

| Is each bid rule really checked? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yes = at least one case can fail for the right reason and is really run. Partly = a piece of the rule is. No = nothing dependable. This is my reading of the code and the run history. |   |   |   |   |   |   |
| Rule | Money rule | Rule text | Cases | Now | What is missing now | After the plan |
| R-01 | No | Bidders sign in with email and password. Five wrong passwords lock the account for 15 minutes. | ACC-001, ACC-002, ACC-014, BID-003 | Yes |   | Yes |
| R-02 | No | Registration needs first and last name, phone, address, ZIP and email. Each new bidder gets a welcome email. | ACC-003, ACC-006, ACC-013, NTF-001 | Yes |   | Yes |
| R-03 | No | Each bidder has one bidder number. It is never reused. | ACC-004 | Yes |   | Yes |
| R-04 | No | A bidder accepts the current terms before the first bid. | ACC-005, CMS-003 | Yes |   | Yes |
| R-05 | No | A password reset link works for 60 minutes. | ACC-011 | No | Only case is switched off. | Yes, by hand |
| R-06 | Yes | Until the office approves a bidder, bids adding up to more than \$50,000 in a sale are held. | ACC-012, ACC-015, BID-012 | Yes | By hand only (ACC-012, ACC-015). BID-012 is switched off. | Yes, by hand |
| R-07 | No | A signed-in bidder is signed out after 30 idle minutes. | ACC-008, ACC-010 | Yes |   | Yes |
| R-08 | No | Each lot page shows lot number, make, model, year, serial number, hours or miles, and location. | CAT-001, CAT-013, CAT-014, CAT-016, CAT-019 | Yes | Hours or miles not checked by the suite. | Yes |
| R-09 | No | Lots can be searched by keyword and filtered by category, make, and county. | CAT-002, CAT-003, CAT-004, CAT-010, CAT-011, CAT-015 | Partly | County filter has no case. | Partly |
| R-10 | No | Each lot has at least four photos in the order the office sets. | ADM-006, CAT-007, CAT-008 | Partly | Photo order by hand only. Gallery case cannot fail. Four-photo minimum not checked. | Partly |
| R-11 | No | Lots list in closing order unless the bidder picks another. Bidders can save lots. | ACC-007, CAT-005, CAT-006, CAT-017 | Yes |   | Yes |
| R-12 | Yes | Closing time is shown in the bidder's own time zone, with the zone named. | CAT-009 | Partly | Central time only. | Yes, Mountain by hand |
| R-13 | No | A withdrawn lot is marked, takes no bids, and comes off any invoice. | ADM-007, CAT-012 | Yes |   | Yes |
| R-14 | No | Results of past sales stay up for two years with prices and photos. | None | No | No case. | No |
| R-15 | Yes | Bids follow the increment table below. The increment is set by the price the lot is sitting at. | BID-002, BID-005, BID-013 | Partly | Mid-band prices only, three bands of six. | Yes |
| R-16 | Yes | A max bid is raised only as far as needed to stay one increment ahead. | BID-006, BID-007 | Yes |   | Yes |
| R-17 | Yes | If two max bids are the same, the one received first leads. A lot has one leader at any time. | BID-014, BID-016 | No | The check fails and the retry hides it. | Yes |
| R-18 | No | The bidder sees and confirms the amount before it is placed. A placed bid cannot be withdrawn online. | BID-001, BID-009, BID-015 | Yes |   | Yes |
| R-19 | Yes | No bid is accepted before a sale opens or after a lot closes. | CLS-001, CLS-002, CLS-005 | Yes |   | Yes |
| R-20 | Yes | Lot pages say whether the reserve has been met. They never show the reserve. | BID-008, BID-017 | Partly | Wording checked. Nothing checks that the reserve figure stays hidden. | Partly, Jin looks for it |
| R-21 | No | Bid history shows bidder numbers, never names. | BID-004, BID-011 | Yes | BID-004 carries it. BID-011 cannot fail. | Yes |
| R-22 | No | Everything a bidder can do on a computer can be done on a current iPhone or Android phone. | BID-018 | Partly | Android by hand. iPhone never. | Yes, iPhone by hand |
| R-23 | Yes | Lots close in lot order, four a minute. | CLS-004, CLS-008 | Yes | By hand only (CLS-008). CLS-004 cannot fail. | Yes |
| R-24 | Yes | A bid of any kind in the last three minutes moves that lot's close to three minutes after the bid. This repeats until three minutes pass with no bid. | CLS-003, CLS-007, CLS-009 | Partly | Plain bid by hand. Max bid never. | Yes |
| R-25 | Yes | A lot that closes under its reserve is a No sale. No one is told they won it. | CLS-006, CLS-010 | Yes |   | Yes |
| R-26 | Yes | On closing night the site takes a bid and answers within two seconds, however many bidders are on. | LOAD-01 | No | The load check places no bids. | Partly, staging is smaller than the live site |
| R-27 | Yes | Buyer's premium is 10 percent of the hammer price, up to \$2,500 per lot. | INV-003, INV-009 | Partly | 10 percent checked at \$8,000. The \$2,500 cap never. | Yes |
| R-28 | Yes | Sales tax follows the table for the pickup county. A buyer with a certificate on file pays none. | INV-005, INV-010 | No | INV-005 cannot fail, INV-010 never really done. | Yes |
| R-29 | Yes | An invoice is the sum of its lots, premium and tax. A voided lot reverses all three. | INV-004, INV-012, INV-013 | Partly | Adding up is checked. Tax and voided lots never. | Yes |
| R-30 | Yes | A consignor is paid hammer less commission, hauling, advertising and any agreed charges. | INV-006, INV-011 | No | INV-006 cannot fail, INV-011 never really done. | Yes |
| R-31 | Yes | One \$500 card hold per bidder per sale. Holds on bidders who win nothing are released within one day. | PAY-001, PAY-002, PAY-003, PAY-005, PAY-007 | No | Processor is made up in the suite. PAY-005 and PAY-007 never really done. | Yes |
| R-32 | Yes | Invoices over \$5,000 are paid by wire or ACH. The payment page gives our account and the invoice number as the reference. | PAY-004, PAY-006 | No | PAY-004 switched off, PAY-006 never really done. | Yes, by hand |
| R-33 | No | Invoices and statements are ready within an hour of the last lot and can be seen only by their owner. | INV-001, INV-002, INV-007, INV-008 | Yes | Privacy is checked. The one-hour limit is not. | Yes |
| R-34 | Yes | An outbid bidder is told on the page at once and by email or text within two minutes. | BID-010, NTF-002, NTF-005 | Partly | Email checked, but staging sends at once. Banner case cannot fail. Text never checked. | Partly, text depends on Paul |
| R-35 | Yes | Only the winner gets a winning notice. | NTF-003, NTF-006 | Yes |   | Yes |
| R-36 | No | Sale announcements can be turned off with one click. | NTF-004 | Yes |   | Yes |
| R-37 | No | Every change to a lot is logged with who and when. Powered equipment needs a serial number. | ADM-001, ADM-002, ADM-003, ADM-004, ADM-005 | Yes |   | Yes |
| R-38 | No | Messages sent through the site reach the office. | CMS-002, CMS-006, CMS-008 | Yes |   | Yes |
| R-39 | No | The home page lists upcoming sales in date order. | CMS-001, CMS-005 | Yes |   | Yes |
| R-40 | No | Directions and a map are posted for every pickup yard. | CMS-004, CMS-009 | Yes |   | Yes |
| Count |   |   |   | All 40 | 19 money rules | Money rules after the plan |
| Yes |   |   |   | 22 | 6 | 16 |
| Partly |   |   |   | 10 | 7 | 3 |
| No |   |   |   | 8 | 6 | 0 |

**Sheet: Gate history**

| The 16 gates |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Money hand cases = INV-009 to 013, NTF-005 and 006, PAY-005 to 007: 151 planned minutes. Not one has ever taken longer than a minute. The plan asked for 512 minutes of hand cases from two people with 360. |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Gate | Build tested last, in full | Build shipped | Shipped build had a full run? | What changed after the full run | Money hand cases, out of 10 | Two-winner case failed first try? | First-try pass rate | Full runs, ties red first try | Minutes Jin, no script | Minutes of hand cases | Money hand cases, minutes in all |
| 4.1 | 2025-04-22 | 9c1e07a | 9c1e07a | Yes |   | Out of time | No | 0.9432 | 0 of 1 | 43 | 272 | 0 |
| 4.2 | 2025-05-13 | b07c913 | b07c913 | Yes |   | Recorded, under a minute each | No | 0.9412 | 0 of 2 | 46 | 283 | 5.9 |
| 4.3 | 2025-06-03 | 77fa1d8 | 77fa1d8 | Yes |   | Out of time | Yes | 0.9318 | 1 of 2 | 44 | 273 | 0 |
| 4.4 | 2025-06-24 | 0d93be4 | c38e615 | No | Premium fix in premium.php. Lost the cap: WEB-2311. | Out of time | No | 0.9425 | 0 of 1 | 44 | 276 | 0 |
| 4.5 | 2025-07-22 | 2ae94d0 | 2ae94d0 | Yes |   | Recorded, under a minute each | Yes | 0.95 | 1 of 2 | 46 | 279 | 4.8 |
| 4.6 | 2025-08-19 | d4410fb | d4410fb | Yes |   | Recorded, under a minute each | Yes | 0.96 | 1 of 2 | 47 | 279 | 6.1 |
| 4.7 | 2025-09-16 | 6ba2e19 | 6ba2e19 | Yes |   | Out of time | No | 0.9535 | 0 of 1 | 43 | 273 | 0 |
| 4.8 | 2025-10-14 | 15d7ea8 | a0c26f3 | No | Version number in the footer. Harmless. | Out of time | Yes | 0.9524 | 1 of 2 | 48 | 274 | 0 |
| 4.9 | 2025-11-04 | c7109be | c7109be | Yes |   | Recorded, under a minute each | No | 0.9796 | 0 of 2 | 43 | 263 | 5.2 |
| 4.10 | 2025-11-25 | 90be3d1 | 90be3d1 | Yes |   | Recorded, under a minute each | Yes | 0.9388 | 2 of 2 | 47 | 284 | 5.9 |
| 4.11 | 2025-12-16 | da1873e | e26b0f4 | No | Two fixes and an invoice template tidy. Two cases run. WEB-2564. | Out of time | No | 0.9405 | 0 of 1 | 46 | 278 | 0 |
| 4.12 | 2026-01-13 | 687d2ab | 687d2ab | Yes |   | Recorded, under a minute each | Yes | 0.949 | 1 of 2 | 48 | 281 | 5 |
| 4.13 | 2026-02-10 | ae3059d | 5b7f1c2 | No | Two fixes and a label reworded in status\_label.php. Two cases run. WEB-2641. | Out of time | No | 0.9643 | 0 of 1 | 46 | 272 | 0 |
| 4.14 | 2026-03-17 | 73c8e0b | 73c8e0b | Yes |   | Recorded, under a minute each | Yes | 0.9694 | 1 of 1 |   | 350 | 5.1 |
| 4.15 | 2026-03-31 | c490af7 | f82d163 | No | Premium rounding in premium.php. Still not checked above \$8,000. | Out of time | Yes | 0.9529 | 1 of 1 |   | 297 | 0 |
| 4.16 | 2026-04-14 | 20e6bd9 | 20e6bd9 | Yes |   | Recorded, under a minute each | Yes | 0.9694 | 1 of 1 |   | 352 | 5.2 |
| Total |   |   |   | 5 of 16 did not |   | 8 of 16 out of time | 9 of 16 | 0.9524 | 10 of 24 | 591 | 4586 | 43.2 |
| Minutes recorded on each money hand case, next to the plan |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Planned min | Gates out of time | Gates under a minute | Longest, seconds | Title |   |   |   |   |   |   |   |
| INV-009 | 15 | 8 | 8 | 44 | Premium on a \$40,000 lot |   |   |   |   |   |   |   |
| INV-010 | 18 | 8 | 8 | 46 | Exempt buyer and taxable buyer side by side |   |   |   |   |   |   |   |
| INV-011 | 25 | 8 | 8 | 48 | Work out one consignor statement on paper |   |   |   |   |   |   |   |
| INV-012 | 12 | 8 | 8 | 43 | Read a three-lot invoice |   |   |   |   |   |   |   |
| INV-013 | 15 | 8 | 8 | 48 | Credit memo after a lot is voided |   |   |   |   |   |   |   |
| NTF-005 | 12 | 8 | 8 | 48 | Outbid email and text on a real phone |   |   |   |   |   |   |   |
| NTF-006 | 12 | 8 | 8 | 47 | Read winner and loser emails |   |   |   |   |   |   |   |
| PAY-005 | 15 | 8 | 8 | 48 | Card hold on the processor sandbox |   |   |   |   |   |   |   |
| PAY-006 | 12 | 8 | 8 | 47 | Wire and ACH instructions |   |   |   |   |   |   |   |
| PAY-007 | 15 | 8 | 8 | 39 | Release holds for non-winners |   |   |   |   |   |   |   |
| In 4.9 the gate started half an hour late and CLS-010 and CMS-005 were also recorded in under a minute. |   |   |   |   |   |   |   |   |   |   |   |   |
| I read this as the plan failing two people, not two people failing the plan. They did about three hours each every time. The list was eight and a half hours long and the money cases were at the bottom. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tickets**

| All 86 tickets and how I counted them |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the April 17 tracker export. "Check or staging at fault" means the ticket itself says the site was OK. "Jin, no script" means found at a gate with no case number, during the 45 minutes dropped in v3.2. |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Found in | Release | Release no. after 4. | Severity | Title | Counted as | How found | Case | Cost, duplicates out |
| WEB-2207 | 2025-04-22 | Release gate | 4.1 | 1 | Sev 3 | Sort by closing order puts lot 10 ahead of lot 2 | Real problem | Browser case | CAT-005 |   |
| WEB-2213 | 2025-04-22 | Release gate | 4.1 | 1 | Sev 3 | Home page check failed | Check or staging at fault | Browser case | CMS-001 |   |
| WEB-2218 | 2025-04-22 | Release gate | 4.1 | 1 | Sev 4 | Home page calendar has the wrong weekday for two sales | Real problem | Hand case | CMS-005 |   |
| WEB-2224 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 2 | Back button after confirming puts the bid in twice | Real problem | Jin, no script |   |   |
| WEB-2226 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 3 | Search with no match shows the whole catalog | Real problem | Browser case | CAT-011 |   |
| WEB-2230 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 2 | Lockout count starts over when the page is refreshed | Real problem | Browser case | ACC-002 |   |
| WEB-2234 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 3 | Place-bid check failed | Check or staging at fault | Browser case | BID-001 |   |
| WEB-2242 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 3 | Photo 13 onward comes in upside down from iPad | Real problem | Hand case | ADM-006 |   |
| WEB-2246 | 2025-05-13 | Release gate | 4.2 | 2 | Sev 3 | Photos upside down on lot 3 | Duplicate | No case number |   |   |
| WEB-2248 | 2025-06-03 | Release gate | 4.3 | 3 | Sev 3 | Make filter drops out when category is changed | Real problem | Browser case | CAT-003 |   |
| WEB-2255 | 2025-06-03 | Release gate | 4.3 | 3 | Sev 3 | Bid history shows last name for phone bidders | Real problem | Browser case | BID-004 |   |
| WEB-2262 | 2025-06-03 | Release gate | 4.3 | 3 | Sev 4 | Saved-lots check failed | Check or staging at fault | Browser case | ACC-007 |   |
| WEB-2268 | 2025-06-03 | Release gate | 4.3 | 3 | Sev 4 | News page has no news since March | Not a bug | No case number |   |   |
| WEB-2272 | 2025-06-03 | Release gate | 4.3 | 3 | Sev 4 | Catalog PDF cuts the last line on each page | Real problem | Hand case | CAT-019 |   |
| WEB-2277 | 2025-06-11 | Production | 4.3 | 3 | Sev 1 | Lot 318: two bidders both told they were winning | Real problem | Live site |   | 11250 |
| WEB-2281 | 2025-06-11 | Production | 4.2 | 2 | Sev 1 | Nine lots closed without extending after a late max bid | Real problem | Live site |   | 18400 |
| WEB-2285 | 2025-06-12 | Support desk | 4.2 | 2 | Sev 1 | Lot closed on me at 7:41 | Duplicate | Live site |   |   |
| WEB-2287 | 2025-06-24 | Release gate | 4.4 | 4 | Sev 2 | Invoice charges premium on a withdrawn lot | Real problem | Jin, no script |   |   |
| WEB-2296 | 2025-06-24 | Release gate | 4.4 | 4 | Sev 3 | Invoice PDF check failed | Check or staging at fault | Browser case | INV-007 |   |
| WEB-2302 | 2025-06-24 | Release gate | 4.4 | 4 | Sev 3 | Share link opens the sale, not the lot | Real problem | Browser case | CAT-013 |   |
| WEB-2304 | 2025-06-24 | Release gate | 4.4 | 4 | Sev 3 | Invoice total check failed | Check or staging at fault | Browser case | INV-004 |   |
| WEB-2311 | 2025-07-17 | Support desk | 4.4 | 4 | Sev 2 | Premium over \$2,500 on big lots | Real problem | Live site |   | 6900 |
| WEB-2316 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 3 | Place-bid check failed | Check or staging at fault | Browser case | BID-001 |   |
| WEB-2323 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 1 | Closed lot opens again if the office edits its description | Real problem | Jin, no script |   |   |
| WEB-2326 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 3 | Quick-bid check failed | Check or staging at fault | Browser case | BID-013 |   |
| WEB-2335 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 3 | Address goes back to the old one after saving | Real problem | Browser case | ACC-006 |   |
| WEB-2344 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 4 | Edit log time is an hour off | Real problem | Hand case | ADM-005 |   |
| WEB-2346 | 2025-07-22 | Release gate | 4.5 | 5 | Sev 3 | Address will not save | Duplicate | No case number |   |   |
| WEB-2349 | 2025-08-06 | Support desk | 4.5 | 5 | Sev 2 | West River bidders an hour out on closing time | Real problem | Live site |   | 3100 |
| WEB-2357 | 2025-08-06 | Support desk | 4.5 | 5 | Sev 2 | Cannot press Place bid on iPhone | Real problem | Live site |   | 4800 |
| WEB-2360 | 2025-08-07 | Support desk | 4.5 | 5 | Sev 2 | iPhone will not bid | Duplicate | Live site |   |   |
| WEB-2363 | 2025-08-19 | Release gate | 4.6 | 6 | Sev 4 | Declined-card check failed | Check or staging at fault | Browser case | PAY-003 |   |
| WEB-2369 | 2025-08-19 | Release gate | 4.6 | 6 | Sev 3 | Category counts include withdrawn lots | Real problem | Browser case | CAT-010 |   |
| WEB-2378 | 2025-08-19 | Release gate | 4.6 | 6 | Sev 3 | Two tabs open, sign out in one, other still shows my bids | Real problem | Jin, no script |   |   |
| WEB-2385 | 2025-08-19 | Release gate | 4.6 | 6 | Sev 2 | Max bid jumps straight to the full amount | Real problem | Browser case | BID-006 |   |
| WEB-2390 | 2025-08-19 | Release gate | 4.6 | 6 | Sev 4 | Catalog PDF prints two blank pages at the end | Real problem | Hand case | CAT-019 |   |
| WEB-2393 | 2025-08-28 | Production | 4.6 | 6 | Sev 1 | Card hold taken twice, 31 bidders | Real problem | Live site |   | 9600 |
| WEB-2400 | 2025-08-29 | Support desk | 4.6 | 6 | Sev 1 | Charged \$1,000 not \$500 | Duplicate | Live site |   |   |
| WEB-2409 | 2025-09-16 | Release gate | 4.7 | 7 | Sev 3 | Outbid email has the lot title of the previous lot | Real problem | Jin, no script |   |   |
| WEB-2416 | 2025-09-16 | Release gate | 4.7 | 7 | Sev 3 | Import skips rows with a blank model | Real problem | Browser case | ADM-004 |   |
| WEB-2421 | 2025-09-16 | Release gate | 4.7 | 7 | Sev 4 | Welcome email check failed | Check or staging at fault | Browser case | NTF-001 |   |
| WEB-2424 | 2025-09-16 | Release gate | 4.7 | 7 | Sev 4 | Can the photos be bigger? | Not a bug | No case number |   |   |
| WEB-2430 | 2025-09-24 | Support desk | 4.7 | 7 | Sev 2 | Outbid emails 25 to 40 minutes late | Real problem | Live site |   | 2700 |
| WEB-2439 | 2025-10-14 | Release gate | 4.8 | 8 | Sev 1 | Other bidders' max amounts are in the lot feed | Real problem | Jin, no script |   |   |
| WEB-2444 | 2025-10-14 | Release gate | 4.8 | 8 | Sev 3 | Page 2 loses the category filter | Real problem | Browser case | CAT-006 |   |
| WEB-2453 | 2025-10-17 | Support desk | 4.8 | 8 | Sev 3 | County filter: Lincoln shows Minnehaha lots | Real problem | Live site |   |   |
| WEB-2459 | 2025-10-23 | Support desk | 4.8 | 8 | Sev 3 | My bid was not accepted | Not a bug | Live site |   |   |
| WEB-2464 | 2025-11-04 | Release gate | 4.9 | 9 | Sev 3 | Search for a make returns lots from closed sales | Real problem | Browser case | CAT-002 |   |
| WEB-2471 | 2025-11-04 | Release gate | 4.9 | 9 | Sev 2 | Lot lands on the wrong consignor's statement after renumbering | Real problem | Jin, no script |   |   |
| WEB-2477 | 2025-11-04 | Release gate | 4.9 | 9 | Sev 3 | Renumbered lot loses its photos | Real problem | Jin, no script |   |   |
| WEB-2484 | 2025-11-04 | Release gate | 4.9 | 9 | Sev 4 | Paging check failed | Check or staging at fault | Browser case | CAT-006 |   |
| WEB-2487 | 2025-11-04 | Release gate | 4.9 | 9 | Sev 3 | Search shows last year's tractors | Duplicate | No case number |   |   |
| WEB-2491 | 2025-11-13 | Production | 4.9 | 9 | Sev 2 | Exempt farm buyers charged sales tax | Real problem | Live site |   | 5200 |
| WEB-2498 | 2025-11-20 | Support desk | 4.9 | 9 | Sev 4 | Newsletter sign-up box does nothing in News | Real problem | Live site |   |   |
| WEB-2507 | 2025-11-25 | Release gate | 4.10 | 10 | Sev 3 | Bid box keeps the old minimum after somebody else bids | Real problem | Jin, no script |   |   |
| WEB-2515 | 2025-11-25 | Release gate | 4.10 | 10 | Sev 3 | Clear-filters check failed | Check or staging at fault | Browser case | CAT-004 |   |
| WEB-2520 | 2025-11-25 | Release gate | 4.10 | 10 | Sev 3 | Home page lists January sales above December | Real problem | Browser case | CMS-001 |   |

… (29 more rows in the original file)

… (1 more sheets in the original file: Assumptions)

## RTR-07\_Report\_to\_Denise.docx

[Open the file](output/RTR-07_Report_to_Denise.docx) · Word document, 41 KB

Release test routine RTR-07, release 5.0 and the June 10 sale. For Denise Reed, ahead of April 27. Based on our records through April 17, 2026, and the test code. I haven’t run the site or seen 5.0.

#### The short answer

Every release goes through a test day called the gate. Green means it goes live that evening, red means it waits. Is that good enough to decide?

**Not yet.** The routine is good at catching broken pages and weak at catching mistakes that cost money. It has passed all 16 releases since last April. In that time 21 problems still reached the live site, and 15 of them cost us \$132,900.

It can be made good enough before June 10, with the 40 hours you have approved and the same three hours each from Jin and Ethan. I recommend:

1.  **A green gate:** don’t rely on it for money yet. Starting with 5.0, a release waits unless every money check is done and right the first time.

2.  **Release 5.0:** not June 2. Put it through the gate on May 19, so the small May 20 sale runs on it before the big one does.

3.  **Timothy:** buy items T-01 to T-08, 38 hours. Keep the last 2 hours in hand. Buy nothing else this year.

4.  **Gate day:** same people, same hours, a shorter list with the money checks on it, and no exceptions.

##### Two things that can’t wait for 5.0

Two bidders who enter the same top bid at the same moment can still both be told they won. It happened on June 11 and on two lots on December 3, and a caller reported it again after the February 18 sale. It was marked fixed in December, but our own test for it failed at each of the last three gates. It passed when tried again, so it was counted as a pass. Paul needs to fix it in 5.0 and in the version we run today, because either one could be running June 10. Until he does, I’ll look for tied lots on the night of each sale, before anyone sends a truck.

I’ll also check the \$2,500 premium cap on today’s version as soon as Paul gets me into the test site. That part of the code was changed after the March 31 gate and nobody has checked the cap since.

#### 1. If the gate is green, what can you count on?

**You can count on this,** as long as nothing was changed after the test:

- People can sign in, register, search and open lot pages.

- The office can enter and import lots.

- An ordinary bid goes in at the right amount, and no bid is taken after a lot closes.

- A lot that misses its reserve shows No sale, and only the winner gets the winning email.

**You can’t count on this.** Each of these has gone wrong on the live site in the past year:

- A late maximum bid keeping the lot open, or one winner when two bids tie.

- The right next bid at price steps such as \$10,000.

- The \$2,500 premium cap, tax exemptions, and hauling taken off consignor statements.

- One card hold per bidder, and wire instructions with the invoice number on them.

- iPhones, which are 41% of our bidding sessions, and closing times for the 25% of bidders on Mountain time.

- Bids going through on a busy closing night.

##### How the money problems got through

- **The hand checks on money have never really been done.** Ten checks on invoices, statements, card holds and notices sit near the bottom of the list. At half the gates time ran out first. At the other half each was marked passed in under a minute, including one that calls for 25 minutes with a calculator. The list was 8½ hours of work for 6 hours of people. That is the plan’s fault, not Jin’s or Ethan’s.

- **Some automatic checks can’t fail.** 11 of the 69 pass whatever the site does. Eight of those are on money.

- **A second try wipes out the first failure.** That is how the two-winner problem kept passing.

- **What went live wasn’t always what was tested.** Five of the 16 releases were changed after the full test. Three of those five cost us \$23,700.

**What I recommend:** until the 5.0 gate, read green as “the pages work” and no more. From then on, green should mean every money check was done and right the first time, and nothing changed afterward.

##### The numbers you have been giving Aaron

Please stop using these. They count effort, not safety.

- **“85% of problems caught” is really 64%.** The 55 “caught” included 20 that were duplicates, false alarms or out-of-date tests. The 10 “missed” left out 10 more that came in as support calls.

- **“98% of rules covered”** means a test exists, not that it works. Of the 19 rules that decide who bought a lot or who owes what, 6 are properly checked.

- **“No red gates” and “three clean releases”** don’t show much. The scoring hardly notices a money failure. The last three releases have met one online sale: 44 lots, paid for at pickup.

- **Timothy’s 79% is really 72%,** 18 of 25. He left out one fault the tests missed, and counted one that was only caught on the first of two tries. On faults that cost money the tests caught **2 of 8**. The exercise itself was worth doing, and we should repeat it.

#### 2. Can 5.0 go on June 2? No.

June 2 would make June 10, our biggest sale of the half at about \$6.1 million, the first one ever invoiced on the new system. There is no sale in between. May 20 is 68 lots, about \$90,000, and the lots are all ours. That is the place to find out.

- **May 12:** full practice gate on 5.0. Nothing goes live.

- **May 19:** the real gate. If it is green, 5.0 goes live that evening.

- **May 20:** the small sale. Paul can switch back in ten minutes until invoices go out. I’ll check every invoice, statement and card hold by hand.

- **June 2:** you decide. 5.0 stays for June 10 only if the May 20 money came out right, it has handled 2,000 pretend bidders on the test site, and ties come out right every time. Otherwise we go back to today’s version, with the tie fix, that evening.

**If May 19 is red,** 5.0 waits for June 16 and June 10 runs on today’s version. We don’t try again on June 2.

**What we’re risking.** A bad May 20 means putting right up to 68 lots. Going back once those invoices are out would be messy, so Paul has to show by May 15 how he would do it. If he can’t, 5.0 waits for June 16. May 20 also won’t prove consignor payments, so on June 10 I’ll check the arithmetic on every statement before anyone is paid.

#### 3. Which of Timothy’s items do you buy?

The first eight on his list, 38 hours, in this order:

|     | **Item** | **What it does**                                      | **Hours** |
|-----|----------|-------------------------------------------------------|-----------|
| 1   | T-01     | Only the version that was tested can go live          | 3         |
| 2   | T-02     | No second tries on money checks; ties tested 20 times | 2         |
| 3   | T-03     | Repair the bidding and closing checks that can’t fail | 6         |
| 4   | T-06     | Make the test site work like the live one             | 5         |
| 5   | T-07     | Closing night with 2,000 pretend bidders              | 8         |
| 6   | T-04     | Repair the invoice and statement checks               | 6         |
| 7   | T-05     | Test card holds with the card company’s test system   | 5         |
| 8   | T-08     | Test right at the price steps and the premium cap     | 3         |
|     |          | **Total**                                             | **38**    |

The kinds of fault these go after account for \$123,100 of the \$132,900. The last three wait until 5.0 is finished on May 8. Doing T-04 earlier would cost 3 more hours.

**Not these.** Brandon favored T-12 and T-13, which would take 30 of the 40 hours. Nothing they cover has cost us money. The nine hand checks in T-12 are already done automatically, so we can simply stop doing them and save 110 minutes a gate for free. T-14 and T-15 are nice to have.

**What has to give:** T-09 (iPhones and Mountain time) and T-10 (a scripted practice sale) don’t fit. We’ll check an iPhone and Mountain time by hand at each gate, and May 20 is our practice sale. They come first next year.

#### 4. What should gate day look like from 5.0 on?

- **Morning:** the automatic checks run first, so Paul has time to fix things before anyone sits down.

- **1:00 to 4:00, Jin:** 45 minutes using the site with no script, then invoices, statements and a withdrawn lot.

- **1:00 to 4:00, Ethan:** card holds, late bids, notices, wire instructions, new-bidder approval, and bidding from an iPhone.

- **3:45:** last moment for a fix. Later than that, the release waits a week.

- **5:00:** go or no-go. One money check wrong, skipped or unfinished means no.

Each list takes about 2½ hours, which leaves about half an hour each for repeats. Emergency repairs between gates get the full automatic run first, about an hour.

Jin’s unscripted 45 minutes was dropped in March. Bring it back. It found 11 real problems in 13 gates, including the two most serious any gate has caught. All the other hand checks together found 6 in 16.

**What has to give:** proofreading, clicking every link, and hand checks that repeat automatic ones. The risk is a typo or a dead link. Expect some red gates too. A red gate means the routine is working.

#### What I need from you by April 27

- **Approve T-01 to T-08.** Timothy can start that day and is gone after May 22.

- **Move 5.0 to May 19,** and give me Jin and Ethan on both May 12 and May 19, with Paul on hand from 10:00 in the morning.

- **Tell Paul the two-winner fix comes first.**

- **Find an iPhone** we can use on gate days. Borrowed is fine.

- **Ask Janet not to promise** consignors the faster settlement for June 10 yet.
