# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## google\_traffic\_memo.docx

[Open the file](output/google_traffic_memo.docx) · Word document, 82 KB

**To:** Amber Ruiz **From:** Online Store **Date:** September 21, 2026 **Ticket:** SR-0412

**The move cost us about 35% of our Google search visits, roughly 2,150 a week. That is about 58 orders, or \$7,000 to \$7,500 in sales, every week, and around \$70,000 since June 22.** Three mistakes in the move caused nearly all of it, and all three can be fixed in the 16 hours Kwame has. It has been stuck at this level since late July and is not coming back by itself.

*Visits from Google per week (Google’s own count, Search Console)*

(picture: Line chart of weekly Google visits, May to September. This year follows last year closely until the new site on June 23, then drops to about 3,900 a week while last year stays above 6,200.)

**Why not 57%?** Since the cookie banner went up July 14, Google Analytics misses about a third of our visitors. Google’s own count does not use cookies, and it is down 38% on last summer. A little of that is not the move: the how-to guides were already down 31% before June 23. That leaves 35%.

#### What caused it, biggest first

| **Cause**                       | **Visits lost a week** | **Share** | **What went wrong**                                                                                                                                                                   |
|---------------------------------|------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Category pages**           | 950                    | 44%       | Google is still blocked from all 48 old category addresses, so it cannot see they moved. And 30 of the new pages carry a hidden tag telling Google they are copies of the brand page. |
| **2. Old product addresses**    | 800                    | 37%       | 71 go to the homepage, which Google treats as a dead page. 43 go nowhere. 8 go to the wrong part.                                                                                     |
| **3. Products never published** | 400                    | 19%       | 22 products came over without a weight and have been off the site since June. Three of them are recalled valves and must stay off.                                                    |

Where a page moved properly, its traffic is up slightly, so the new site itself is fine. Counted in orders, causes 1 and 2 are about even, because product pages sell better than category pages. Another 24 addresses from our 2023 site are dead too. They are in the redirect file.

#### Where everybody is right and wrong

| **Who**    | **Right**                                                                                                                              | **Not right**                                                                                                                                                                                                             |
|------------|----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Kwame**  | The cookie banner does make Analytics look worse than it is.                                                                           | It cannot explain 23% fewer real orders, and the drop began three weeks before the banner. 67 old addresses go nowhere, not to the homepage. The August robots fix did not stick: the live file still blocks Google.      |
| **Robert** | AI answers probably are hurting the guides: shown just as often, same spot, fewer clicks. He was also right to ask for the robots fix. | Rankings did fall. Google changed what it reports last September, which makes the 28.7 look worse than it was. On phones, which that change did not touch, we went from 5.7 to 9.6. And guides bring in almost no orders. |
| **Dwight** | The phone score really is 38.                                                                                                          | That is a lab test. Real shoppers on our phone site pass all three of Google’s speed checks. The finder test was a tie, not a win (next page).                                                                            |
| **Ngozi**  | All of it. The part number problem is real (next page).                                                                                | Nothing to correct.                                                                                                                                                                                                       |

#### Kwame’s 16 hours, in this order

|     | **Job**                                                          | **Hours** | **Why, and what to watch**                                                                                                                 |
|-----|------------------------------------------------------------------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Unblock Google** from the old category addresses (reopen W-38) | 0.5       | Job 4 does little without it. Check the live file afterward, not just the ticket.                                                          |
| 2   | **Publish 19 of the 22 drafts** (W-58)                           | 3         | Back on sale the same day. **Do not publish 20388, 20391 or 47115.** Nick’s notes say the maker is pulling them because they can leak gas. |
| 3   | **Load the redirect file** (W-55)                                | 4         | After job 2, because some addresses land on those products. redirects_to_load.csv, 149 lines, ready to go.                                 |
| 4   | **Fix the hidden tag on 30 category pages** (W-52)               | 6         | Listed as “cosmetic.” It is not. Do the tag first, the share image and breadcrumbs only if there is time.                                  |
| 5   | **Put the front zeros back** on part numbers (W-63)              | 2         | 65 parts, listed in the workbook. Match by page, not by number.                                                                            |

That is 15.5 hours, with half an hour spare. It should all be live by the end of September. On October 5 we check in Search Console that Google has started visiting the old category addresses again, while there is still time to fix anything before the October 9 freeze. After that, Google takes weeks, sometimes months, to catch up.

#### What we are saying no to

- **Model finder (Dwight, 8 hours). Not yet.** On phones the test app only counted finder visitors once the finder had loaded, so about 2,000 people are missing from that side. That is what makes the rate look 22% better. Actual orders were 318 with the finder and 304 without, which is a tie. Fix the counting and run it again after the freeze.

- **Phone speed (Dwight, 14 hours).** It would use up nearly all the time on something real shoppers are not having trouble with.

- **FAQ and How-To markup (Robert, 6 hours).** Google stopped showing How-To boxes in 2023 and keeps FAQ boxes for big government and health sites.

- **Filter pages (Robert, 3 hours).** Not behind the drop, and doing both steps the same day would stop Google from ever seeing the instruction to remove them.

- **January:** other spellings in store search (first in line), Analytics behind the banner, shop by year menu, packing slip logo. The gift card page is worth having for the holidays if Leilani can copy last year’s herself before October 9.

#### Fatima’s October to December number

**Use \$356,000 in web sales, not last year’s \$455,000. That is 22% lower.** If nothing improves I am confident in it: orders have held at 75% to 79% of last year for eight straight weeks. How much comes back once the fixes are in is judgment, not measurement.

| **Web sales**                         | **October**   | **November**  | **December**  | **Total**     | **Against last year** |
|---------------------------------------|---------------|---------------|---------------|---------------|-----------------------|
| Last year                             | \$144,000     | \$157,000     | \$153,000     | \$455,000     |                       |
| **Nothing comes back (use this)**     | **\$113,000** | **\$123,000** | **\$120,000** | **\$356,000** | **22% lower**         |
| Fixes take hold slowly, my best guess | \$116,000     | \$133,000     | \$136,000     | \$386,000     | 15% lower             |

On October 1, buy stock for \$356,000 of sales and keep back enough to cover another \$30,000 of sales. Decide on November 2: if orders in the weeks of October 19 and 26 average 245 or more, release it. Last year those weeks averaged 297. With no recovery they would be about 228.

#### Ngozi’s search complaint is real

Nearly one store search in four comes up empty for something we sell. The part number emails are the clearest case: the import dropped the zero from the front of part numbers. Shoppers searched 27 of those numbers 690 times in eight weeks and got nothing, and all 27 are on the shelf. When a part number does work, 9 searches in 100 end in an order. Jobs 2 and 5 fix the numbers and the missing products. “Okeefe” without the apostrophe also finds nothing, and that one waits for January.

#### What I need from people

**Keith:** the list of weights to Kwame this morning. **Nick:** ten minutes on the “Redirect judgment calls” tab in the workbook, 14 parts to double-check before Kwame loads the file.

## google\_traffic\_numbers.xlsx

[Open the file](output/google_traffic_numbers.xlsx) · Excel workbook, 277 KB

**Sheet: Start here**

| Where every number in the memo comes from |   |   |   |
|---|---|---|---|
| Data through September 13, 2026. Every figure below is a live formula, so clicking it shows where it came from. The grey tabs at the end are the exports themselves. |   |   |   |
| In the memo | Number | How it is worked out | Tab |
| Search traffic lost because of the move | 0.3544 | Expected clicks this summer (last summer x the trend before the move) against actual | Traffic, part 2 |
| that is, clicks a week | 2147.67 | Same, divided by 8 weeks | Traffic, part 2 |
| Google clicks against last summer | -0.3821 | Search Console, Jul 20-Sep 13 against the same weeks last year | Traffic, part 1 |
| Analytics search visits against last summer | -0.5737 | The 57%. Inflated by the cookie banner | Traffic, part 3 |
| Orders lost a week | 58.3148 | Expected orders less actual orders, store order report | Sales |
| Sales lost a week, low | 6915.29 | Orders lost x average order | Sales |
| Sales lost a week, high | 7563.06 | Last summer's dollars x trend, less actual | Sales |
| Sales lost since June 22, low | 65900.2 | Week by week, 12 weeks | Sales |
| Sales lost since June 22, high | 71806.4 | Week by week, 12 weeks | Sales |
| Category pages, share of the loss | 0.4406 | Expected less actual clicks by group of pages | Causes |
| Old product addresses, share of the loss | 0.3726 | Same | Causes |
| Drafts, share of the loss | 0.1856 | Same. Includes 3 recalled valves that should stay down | Causes |
| Oct to Dec last year | 454648 | Weekly sales, split by days at the month ends | Holiday number |
| Oct to Dec if nothing comes back | 355795 | Last year x how we have run the last 8 weeks | Holiday number |
| Oct to Dec, middle case | 385816 | 10%, 30%, 50% of the gap won back in Oct, Nov, Dec. My judgment | Holiday number |
| November 2 check, orders a week | 245 | A quarter of the gap closed | Holiday number |
| Store searches that come up empty for something we sell | 0.2383 | Front zero, other spelling, or stuck in draft | Store search |
| Finder test orders, finder side less plain side | 14 | 318 against 304 | Finder test |
| Hours for Kwame | 15.5 | Out of 16 | Kwame hours |
| Lines in the redirect file | 149 | 82 changed, 67 added | Old addresses |
| What I assumed |   |   |   |
| •  Without the move, this summer would have followed the trend of the five weeks just before it. That is the only clean stretch: banner, finder test and move all came later. |   |   |   |
| •  Sales figures are net sales from the store report, all web orders, before cost of goods. |   |   |   |
| •  The redirect file assumes the 19 drafts are published first. |   |   |   |
| •  Statements about what Google changed (far-down results in 2025, How-To and FAQ boxes in 2023) are from public announcements, not our files. The September 2025 change is also plain to see in our own daily numbers. |   |   |   |
| •  Splitting the category loss between its two faults is an estimate: pages with only the robots problem lost 46%, pages with both lost 74%. |   |   |   |

**Sheet: Traffic**

| How much Google traffic we lost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: Search Console, daily clicks. It counts clicks on Google itself, so the cookie banner cannot touch it. Same weekdays both years. |   |   |   |   |   |   |   |
| 1. Google clicks, year over year |   |   |   |   |   |   |   |
|   | May 19-Jun 22 2025 | May 18-Jun 21 2026 | Change before the move | Jul 21-Sep 14 2025 | Jul 20-Sep 13 2026 | Change this summer | What it shows |
| All devices | 34911 | 33468 | -0.0413 | 50664 | 31303 | -0.3821 | The raw drop. Some of it was already happening before June 23. |
| Desktop | 14601 | 14022 | -0.0397 | 21315 | 13146 | -0.3833 |   |
| Phone | 18912 | 18109 | -0.0425 | 27323 | 16910 | -0.3811 |   |
| Tablet | 1398 | 1337 | -0.0436 | 2026 | 1247 | -0.3845 |   |
| of which how-to guides | 9067 | 6277 | -0.3077 | 13396 | 9242 | -0.3101 | Guides fell by the same 31% before and after the move. Not caused by it. |
| of which everything else | 25844 | 27191 | 0.0521 | 37268 | 22061 | -0.408 | Was growing about 5% until the move, then fell off. |
| 2. What we would have had without the move |   |   |   |   |   |   |   |
|   | Clicks, 8 weeks | Clicks a week |   |   |   |   |   |
| Guides: last summer x the trend before the move | 9273.93 | 1159.24 |   |   |   |   |   |
| Everything else: last summer x the trend before the move | 39210.4 | 4901.3 |   |   |   |   |   |
| Expected this summer | 48484.4 | 6060.54 |   |   |   |   |   |
| Actual this summer | 31303 | 3912.88 |   |   |   |   |   |
| Lost because of the move | 17181.4 | 2147.67 |   |   |   |   |   |
| Lost because of the move, percent | 0.3544 |   |   |   |   |   |   |
| Cross-check: one trend for the whole site | 0.3555 |   |   |   |   |   |   |
| Either way of doing it gives 35% to 36%. |   |   |   |   |   |   |   |
| 3. Why Google Analytics says 57% |   |   |   |   |   |   |   |
|   | Jul 21-Sep 14 2025 | Jul 20-Sep 13 2026 | Change |   |   |   | What it shows |
| Analytics visits from search (the 57%) | 52089 | 22204 | -0.5737 |   |   |   | Amber's number. It is what Analytics says, but Analytics is missing people. |
| Orders Analytics recorded, all channels | 1808 | 937 | -0.4817 |   |   |   |   |
| Orders the store really took | 1901 | 1464 | -0.2299 |   |   |   |   |
| Share of real orders Analytics saw | 0.9511 | 0.64 |   |   |   |   | The cookie banner went live Jul 14. Analytics now misses about a third. |
| Analytics search visits, corrected for that | 54768.4 | 34692.3 | -0.3666 |   |   |   | Corrected, Analytics lands close to Search Console's drop. |
| 4. Average position: why 28.7 to 10.4 is not an improvement |   |   |   |   |   |   |   |
| Average position (lower is better) | Summer 2025 | Oct 2025 to mid Jun 2026 | Summer 2026 |   |   |   | What it shows |
| All devices mixed | 28.6821 | 6.1703 | 10.3629 |   |   |   | Robert's 28.7 and 10.4. |
| Desktop | 36.4056 | 6.8596 | 11.5178 |   |   |   | Google stopped reporting far-down results around Sep 11-18, 2025. Like for like we went from 6.8 to 11.5: worse. |
| Phone | 5.6722 | 5.6909 | 9.5592 |   |   |   | Phones were never affected by that change. 5.7 to 9.6: worse. |
| Desktop impressions, week of Sep 1 2025 | 207357 |   |   |   |   |   |   |
| Desktop impressions, week of Sep 15 2025 | 56658 |   |   |   |   |   | Impressions fell by almost three quarters in two weeks, nine months before the move, and clicks did not drop. |
| Desktop clicks, week of Sep 1 2025 | 2705 |   |   |   |   |   |   |
| Desktop clicks, week of Sep 15 2025 | 2873 |   |   |   |   |   |   |
| 5. Is it AI answers? Phone searches by type |   |   |   |   |   |   |   |
|   | Clicks summer 2025 | Clicks summer 2026 | Change | Impressions change | Position 2025 | Position 2026 | What it shows |
| How-to question | 4273 | 2957 | -0.308 | -0.0011 | 2.9623 | 2.9565 | Shown as often, same spot, fewer clicks. This is what AI answers would look like, and Robert is right about it here. |
| Parts search | 10970 | 6012 | -0.452 | -0.1531 | 6.1406 | 11.9041 | Our position fell to page two. That is lost ranking, not AI. |
| Our own name | 1529 | 1547 | 0.0118 | 0.0917 | 1.3754 | 1.5225 | No change. |
| How-to questions, change BEFORE the move | 2893 | 1993 | -0.3111 |   |   |   | Columns here are May-Jun 2025 and May-Jun 2026. Already down 31%. |
| 6. Page speed, real shoppers on phones (Search Console, 28 days to Sep 12) |   |   |   |   |   |   |   |
|   | Ours | Google's "good" line | Pass? |   |   |   | What it shows |
| Main content shows up (seconds) | 2.2 | 2.5 | Pass |   |   |   | Lighthouse 38 is a lab test on a made-up slow phone. This is our actual visitors. |
| Responds to a tap (milliseconds) | 168 | 200 | Pass |   |   |   |   |
| Page jumps around (score) | 0.04 | 0.1 | Pass |   |   |   |   |
| 7. Week by week (chart) |   |   |   |   |   |   |   |
| Week starting | Clicks last year | Clicks this year | Change |   |   |   |   |
| 2026-05-18 | 6948 | 6847 | -0.0145 |   |   |   |   |
| 2026-05-25 | 6944 | 6611 | -0.048 |   |   |   |   |
| 2026-06-01 | 7042 | 6731 | -0.0442 |   |   |   |   |
| 2026-06-08 | 6995 | 6660 | -0.0479 |   |   |   |   |
| 2026-06-15 | 6982 | 6619 | -0.052 |   |   |   |   |
| 2026-06-22 | 6731 | 6178 | -0.0822 |   |   |   |   |
| 2026-06-29 | 6503 | 5149 | -0.2082 |   |   |   |   |
| 2026-07-06 | 6355 | 4553 | -0.2836 |   |   |   |   |
| 2026-07-13 | 6442 | 4213 | -0.346 |   |   |   |   |
| 2026-07-20 | 6304 | 3938 | -0.3753 |   |   |   |   |
| 2026-07-27 | 6221 | 3967 | -0.3623 |   |   |   |   |

… (6 more rows in the original file)

(1 chart on this sheet)

**Sheet: Causes**

| What caused it, biggest first |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: Search Console page report. Old address and new address of the same page are added together. "Expected" is last summer x the trend before the move (guides -31%, everything else +5%). |   |   |   |   |   |   |   |   |   |
| Group of pages | Clicks last summer | Expected this summer | Actual this summer | Lost | Lost a week | Share of the loss | Orders per 100 visits before | Orders lost, rough | Why |
| 1. Category pages | 11452 | 12048.9 | 4479 | 7569.88 | 946.235 | 0.4406 |   | 154.479 |   |
| Category, brand + part type (30) | 6734 | 7084.98 | 1817 | 5267.98 | 658.497 | 0.3066 | 2.0084 | 105.8 | Two faults at once. Google is still blocked from the old addresses so it never sees the redirect, and the new pages carry a hidden tag that says "I am just a copy of the brand page". |
| Category, brand or part type (18) | 4718 | 4963.9 | 2662 | 2301.9 | 287.738 | 0.134 | 2.1147 | 48.6787 | Only the first fault: old addresses blocked in robots.txt. They lost less, which is how we know the second fault adds to it. |
| 2. Old product addresses that go to the wrong place | 7513 | 7904.58 | 1502 | 6402.58 | 800.323 | 0.3726 |   | 174.131 |   |
| Product, sent to homepage | 4622 | 4862.9 | 952 | 3910.9 | 488.863 | 0.2276 | 2.7933 | 109.243 | 71 addresses. Google treats this as a dead page ("Soft 404" list, all 71). |
| Product, no redirect | 2131 | 2242.07 | 322 | 1920.07 | 240.009 | 0.1118 | 2.7167 | 52.1623 | 43 addresses that were out of stock on export day, so never made the list. |
| Product, sent to wrong part | 760 | 799.611 | 228 | 571.611 | 71.4514 | 0.0333 | 2.2263 | 12.726 | 8 addresses. Two part numbers became the same when the front zero was dropped. |
| 3. Products stuck in draft | 3101 | 3262.63 | 74 | 3188.63 | 398.578 | 0.1856 |   | 101.474 |   |
| Product, stuck in draft | 2583 | 2717.63 | 62 | 2655.63 | 331.953 | 0.1546 | 2.9782 | 79.0908 | 19 parts we have on the shelf and cannot sell online. |
| Product, recalled valve in draft | 518 | 544.998 | 12 | 532.998 | 66.6248 | 0.031 | 4.1995 | 22.3831 | 3 recalled valves. These should stay down, so do not expect this bit back. |
| 4. Everything else | 28598 | 25268.3 | 25248 | 20.2611 | 2.5326 | 0.0012 |   | 2.8455 |   |
| Product, redirect was right | 10622 | 11175.6 | 11302 | -126.377 | -15.7971 | -0.0074 | 3.0295 | -3.8286 | Where the move was done right, traffic is slightly up. The new site itself is fine. |
| Product, new item or replacement | 0 | 0 | 73 | -73 | -9.125 | -0.0042 | 0 | 0 | New part numbers Google found by itself. |
| Homepage | 3286 | 3457.27 | 3323 | 134.268 | 16.7835 | 0.0078 | 3.2772 | 4.4002 | No change. |
| Info page | 1294 | 1361.44 | 1308 | 53.4438 | 6.6805 | 0.0031 | 4.186 | 2.2372 | No change. |
| How-to guide | 13396 | 9273.93 | 9242 | 31.9265 | 3.9908 | 0.0019 | 0.115 | 0.0367 | Down 31% on last summer, but exactly on its trend from before the move. |
| Total | 50664 | 48484.4 | 31303 | 17181.4 | 2147.67 | 1 |   | 432.93 |   |
| Reading the orders column: lost visits x how often that kind of page led to an order before the move. It is rough, but the total comes out close to the order shortfall on the Sales tab, which was worked out a completely different way. By orders the first two causes are about level, because product … |   |   |   |   |   |   |   |   |   |
| What each cause looks like in the files |   |   |   |   |   |   |   |   |   |
| Google is still blocked from the old category pages | robots.txt, saved Sep 14: the section just for Googlebot still has "Disallow: /product-category/" and "/product-tag/". Ticket W-38 (Aug 12) says they were removed. Search Console lists all 48 old category pages as blocked, and Google last visited every one of them between Jun 9 and Jun 21, before … |   |   |   |   |   |   |   |   |
| New category pages tell Google to ignore them | Crawl of Sep 14: all 30 brand + part type pages name the brand page as the real one (Canonical Link column). Search Console lists the same 30 as "Alternate page with proper canonical tag". This is open ticket W-52, marked Cosmetic. |   |   |   |   |   |   |   |   |
| Homepage redirects | Live redirect file: 71 lines go to "/". Search Console lists the same 71 as Soft 404. |   |   |   |   |   |   |   |   |
| No redirect | 43 old product addresses and 24 addresses from the 2023 site are not in the live file. The crawl shows all 67 as 404. |   |   |   |   |   |   |   |   |
| Wrong part | 8 live redirects go to a different part, for example the Chambers push-button safety valve goes to an O'Keefe &amp; Merritt knob. |   |   |   |   |   |   |   |   |
| Draft | 22 product pages are in draft. The crawl shows all 22 as 404, and 22 old addresses redirect to them. |   |   |   |   |   |   |   |   |
| Dead 2023 links | 24 addresses, no clicks of their own in the report, but other sites link to them 249 times (linking sites added up). That credit is being thrown away, so they are in the redirect file too. |   |   |   |   |   |   |   |   |

**Sheet: Sales**

| What it is costing in sales |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: store order reports (not Analytics). Same 8 weeks as the Traffic tab. |   |   |   |   |   |   |   |
|   | May 19-Jun 22 2025 | May 18-Jun 21 2026 | Change before the move | Jul 21-Sep 14 2025 | Jul 20-Sep 13 2026 | Change this summer |   |
| Orders | 1288 | 1308 | 0.0155 | 1901 | 1464 | -0.2299 |   |
| Net sales | 147278 | 155424 | 0.0553 | 221844 | 173609 | -0.2174 |   |
| Average order | 114.347 | 118.826 | 0.0392 | 116.699 | 118.585 | 0.0162 |   |
| Lost because of the move | 8 weeks | A week |   |   |   |   |   |
| Orders we would expect (last summer x trend before the move) | 1930.52 | 241.315 |   |   |   |   |   |
| Orders we got | 1464 | 183 |   |   |   |   |   |
| Orders lost | 466.519 | 58.3148 |   |   |   |   |   |
| Sales lost, counted from orders (orders lost x average order) | 55322.3 | 6915.29 |   |   |   |   |   |
| Sales lost, counted from dollars (last summer x trend, less actual) | 60504.5 | 7563.06 |   |   |   |   |   |
| The memo says about \$7,000 to \$7,500 a week, which is these two methods. Simply comparing with last summer, with no trend, gives about \$6,000. |   |   |   |   |   |   |   |
| Is it really search? Orders by channel, corrected for what Analytics misses |   |   |   |   |   |   |   |
|   | Analytics, summer 2025 | Corrected |   | Analytics, summer 2026 | Corrected | Change in corrected |   |
| Search | 1092 | 1148.17 |   | 454 | 709.345 | -0.3822 | Nearly all of the loss is here. |
| Everything else (direct, email, ads, social, referral) | 716 | 752.83 |   | 483 | 754.655 | 0.0024 | Flat. Assumes the banner hides every channel equally. |
| Week by week since the move |   |   |   |   |   |   |   |
| Week starting | Orders last year | Orders this year | Change | Net sales last year | Net sales this year | Change | Orders lost (vs trend) |
| 2026-06-22 | 252 | 255 | 0.0119 | 29168.5 | 29091.5 | -0.0026 | 0.913 |
| 2026-06-29 | 243 | 230 | -0.0535 | 26620.9 | 26757.4 | 0.0051 | 16.7733 |
| 2026-07-06 | 237 | 210 | -0.1139 | 26945.5 | 24993.4 | -0.0724 | 30.6801 |
| 2026-07-13 | 239 | 200 | -0.1632 | 27653.8 | 24349.9 | -0.1195 | 42.7112 |
| 2026-07-20 | 234 | 184 | -0.2137 | 28215.4 | 21780.6 | -0.2281 | 53.6335 |
| 2026-07-27 | 233 | 183 | -0.2146 | 25235.5 | 22021.6 | -0.1274 | 53.618 |
| 2026-08-03 | 236 | 180 | -0.2373 | 28072.3 | 21398.9 | -0.2377 | 59.6646 |
| 2026-08-10 | 238 | 184 | -0.2269 | 27127 | 21587.1 | -0.2042 | 57.6957 |
| 2026-08-17 | 233 | 181 | -0.2232 | 29040.5 | 20865.8 | -0.2815 | 55.618 |
| 2026-08-24 | 233 | 183 | -0.2146 | 26309.7 | 21055.5 | -0.1997 | 53.618 |
| 2026-08-31 | 244 | 182 | -0.2541 | 29659.6 | 21419.1 | -0.2778 | 65.7888 |
| 2026-09-07 | 250 | 187 | -0.252 | 28184.1 | 23480.6 | -0.1669 | 66.882 |
| Total since the move | 2872 | 2359 | -0.1786 | 332233 | 278801 | -0.1608 | 557.596 |
| Sales lost since the move, counted from orders | 65900.2 |   |   |   |   |   |   |
| Sales lost since the move, counted from dollars | 71806.4 |   |   |   |   |   |   |

**Sheet: Holiday number**

| October to December, for Fatima |   |   |   |   |   |
|---|---|---|---|---|---|
| Last year's web sales by day range, scaled to how we are running now. Yellow cells can be changed. |   |   |   |   |   |
| 1. Last year, October 1 to December 31 |   |   |   |   |   |
| Week starting | Net sales | Days in Oct | Days in Nov | Days in Dec |   |
| 2025-09-29 | 30957.8 | 5 | 0 | 0 |   |
| 2025-10-06 | 32005.4 | 7 | 0 | 0 |   |
| 2025-10-13 | 31047 | 7 | 0 | 0 |   |
| 2025-10-20 | 34872.2 | 7 | 0 | 0 |   |
| 2025-10-27 | 34156 | 5 | 2 | 0 |   |
| 2025-11-03 | 37829.4 | 0 | 7 | 0 |   |
| 2025-11-10 | 35470.6 | 0 | 7 | 0 |   |
| 2025-11-17 | 38384.8 | 0 | 7 | 0 |   |
| 2025-11-24 | 35928.2 | 0 | 7 | 0 |   |
| 2025-12-01 | 37801.6 | 0 | 0 | 7 |   |
| 2025-12-08 | 35144.5 | 0 | 0 | 7 |   |
| 2025-12-15 | 35991 | 0 | 0 | 7 |   |
| 2025-12-22 | 30286.7 | 0 | 0 | 7 |   |
| 2025-12-29 | 31774.3 | 0 | 0 | 3 |   |
| Orders report is weekly, so weeks that cross a month are split by days |   |   |   |   |   |
| 2. How we are running against last year |   |   |   |   |   |
| Net sales, last 8 weeks, as a share of last year | 0.7826 |   |   |   | Used for the forecast. |
| Orders, last 8 weeks, as a share of last year | 0.7701 |   |   |   |   |
| Net sales, last 4 weeks, as a share of last year | 0.767 |   |   |   | Slightly worse than the 8 weeks. Not recovering by itself. |
| Best single week for sales, as a share of last year | 0.8726 |   |   |   |   |
| Worst single week for sales, as a share of last year | 0.7185 |   |   |   |   |
| 3. Share of the gap we win back (judgment, change these) |   |   |   |   |   |
|   | Oct | Nov | Dec |   |   |
| Nothing comes back | 0 | 0 | 0 |   | What we know today. |
| Fixes work slowly | 0.1 | 0.3 | 0.5 |   | My middle case. Google usually needs weeks to months to re-read moved pages, so December gets more than October. |
| Fixes work fast | 0.25 | 0.6 | 0.8 |   | Possible, not something to buy stock against. |
| 4. The numbers |   |   |   |   |   |
|   | Oct | Nov | Dec | Oct to Dec | Against last year |
| Last year | 144434 | 157372 | 152841 | 454648 | 0 |
| Nothing comes back | 113030 | 123155 | 119609 | 355795 | -0.2174 |
| Fixes work slowly | 116171 | 133420 | 136225 | 385816 | -0.1514 |
| Fixes work fast | 120881 | 143685 | 146195 | 410762 | -0.0965 |
| Middle case less "nothing comes back": sales to hold in reserve |   |   |   | 30021.4 |   |
| 5. The check on November 2 |   |   |   |   |   |
| Orders a week, weeks of Oct 19 and Oct 26 | Number |   |   |   |   |
| Last year, average of those two weeks | 296.5 |   |   |   |   |
| If nothing has come back | 228.341 |   |   |   |   |
| Release the reserve at or above this | 245 |   |   |   | A quarter of the gap closed by then, on the way to the middle case. |
| How sure: the first line is solid, because orders have sat between 75% and 79% of last year for eight straight weeks. The other two are judgment about how fast Google reacts. Before the move we were running a little AHEAD of last year, so last year's number was a fair guess until June. It is not … |   |   |   |   |   |

**Sheet: Who said what**

| Each theory against the numbers |   |   |   |   |
|---|---|---|---|---|
| Who | What they said | Verdict | What the numbers show | Where to look |
| Amber | Search visits are down 57% | Half right | That is what Analytics shows, but Analytics has missed about a third of visitors since the cookie banner of Jul 14. Google's own count is down 38% on last summer, and 35% of what we should have had is down to the move. | Traffic, parts 1 to 3 |
| Kwame | It is mostly the cookie banner | Partly right | It explains the gap between 57% and 38%. It does not explain the rest: Search Console does not use cookies, clicks started falling the week of Jun 22, three weeks before the banner, and real orders are down 23%. | Traffic, parts 1, 3 and 7 |
| Kwame | Every old address forwards or goes to the homepage | Not right | 67 old addresses have no redirect at all, 22 forward to a page that is not published, 8 go to the wrong part. And the 71 that go to the homepage count as dead pages to Google. | Old addresses |
| Kwame | Robots is fixed since August | Not right | The ticket was closed, but the live file on Sep 14 still has both lines, in the section just for Google. Google has not been back to an old category page since Jun 21. Robert's crawl could not show this because it was set to ignore robots.txt. | Causes, evidence list |
| Kwame | W-52 is cosmetic | Not right | Those "head tags" tell Google the 30 brand + part type pages are copies. They are the worst hit category pages, down 74% on expected. | Causes |
| Robert | We did not lose rankings, position went from 28.7 to 10.4 | Not right | Google stopped reporting far-down desktop results in mid September 2025, which flatters the average. On phones, never affected, we went from 5.7 to 9.6. Searches for parts went from about 6 to about 12, which is page two. | Traffic, parts 4 and 5 |
| Robert | It is AI answers | Right about guides only | Guide searches: shown as often, same spot, 31% fewer clicks. But that was already 31% before the move, and guides led to 7 orders in 5 weeks out of 727 from search. | Traffic, part 5; Data Analytics landing |
| Robert | Put the hours into FAQ and How-To markup | No | Google stopped showing How-To boxes in 2023 and now keeps FAQ boxes to well-known government and health sites. (From Google's public announcements, not from our files.) | Kwame hours |
| Robert | Unblock the old categories (W-38) | Right | He asked for the right thing in August. It did not stick. | Causes, evidence list |
| Dwight | Phone score is 38, fix speed first | Not right | 38 is a lab test. Real shoppers on phones pass all three of Google's speed checks. | Traffic, part 6 |
| Dwight | The finder won, up 22% at 98% confidence | Not proven | His arithmetic is right but the visitor count is not. On phones the finder side is missing about 2,000 visitors because the app only counts them once the finder has loaded. Orders were 318 to 304, a coin toss. | Finder test |
| Ngozi | People type the part number and get nothing, and we have it | Right | All 27 searched numbers that start with zero come up empty, all 27 are in stock. 690 searches in 8 weeks. Another 593 searches were for parts stuck in draft. | Store search |
| Fatima | Web sales at last year's number for Oct to Dec | Too high | Running 22% under last year, flat for 8 weeks. | Holiday number |

**Sheet: Kwame hours**

| What Kwame does with 16 hours, and what waits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hours are his own estimates from the ticket list. Start Monday Sep 21. Nothing changes on the site after Friday Oct 9. |   |   |   |   |   |   |
| Doing, in this order |   |   |   |   |   |   |
| Order | Ticket | Job | Hours | Running total | How to do it | Why here |
| 1 | W-38, reopen | Let Google back onto the old category addresses | 0.5 | 0.5 | In robots.txt, in the "User-agent: Googlebot" section, delete the lines "Disallow: /product-category/" and "Disallow: /product-tag/". Then open the live file in a browser and check they are really gone. In Search Console ask for the file to be re-read. | Half an hour and it unlocks all 48 category redirects. Job 4 does little without it. Hours from W-38, which logged 0.5. |
| 2 | W-58 | Publish 19 of the 22 drafts | 3 | 3.5 | Weights from Keith's clipboard, then publish. NOT 20388, 20391 or 47115: recalled, gas leak risk. List is on the Drafts tab. | Back on sale the same day. Has to come before job 3, because three of the corrected redirects land on drafts. |
| 3 | W-55 | Load the corrected redirects | 4 | 7.5 | Load redirects\_to\_load.csv (149 lines) as is. Then click through, starting with the judgment calls and the 2023 links. | 122 old product addresses and 24 old links fixed in one go, plus the three recalled valves moved to a safe page. |
| 4 | W-52 | Category pages name themselves as the real page | 6 | 13.5 | On the 30 brand + part type pages, the canonical tag must be the page's own address. Do that first. Share image and breadcrumb text only if time is left. | Biggest single loss. Needs job 1 done first to pay off. |
| 5 | W-63 | Put the front zeros back on part numbers | 2 | 15.5 | 65 live parts, listed on the Part numbers tab with page address. Match on the page address, not the number: 8 pairs of parts now share a number. | Stops the empty searches Ngozi gets emails about. No effect on Google. |
|   |   | Left over for anything that runs long | 0.5 | 16 | If job 1 to 4 run over, job 5 is the one to shorten. |   |
| Not doing |   |   |   |   |   |   |
|   | Ticket | Job | Hours |   | Why not | When |
|   | W-64 | Other spellings in store search | 4 |   | Real problem: 18 spellings, 1,158 searches in 8 weeks, "okeefe" without the apostrophe finds nothing. It just does not fit in what is left, and the part numbers fix more per hour. | First thing in January, or before Oct 9 if someone in the store can do it without Kwame |
|   | W-47 | Model finder on all pages | 8 |   | Test did not prove it sells more. Orders were 318 to 304. | Retest after the freeze, counting both sides when the page opens |
|   | W-41 | Speed up the phone site | 14 |   | Real shoppers already pass Google's speed checks. Would eat nearly all 16 hours. | Not needed |
|   | W-44 | FAQ and How-To markup | 6 |   | Google no longer shows these for a store like ours, and guides hardly lead to orders. | Drop it |
|   | W-60 | Filter pages in Google | 3 |   | Not behind the drop. As written it would also backfire: if you block the pages the same day, Google can never read the "leave this out" note. | January. Note first, block only after they are gone |
|   | W-61 | Analytics consent mode | 4 |   | Would make Analytics better, brings in no customers. Until then use Search Console for traffic and the order report for sales. | January |
|   | W-67 | Gift card page | 2 |   | Nice to have. If Leilani copies last year's page in the page editor herself before Oct 9 it needs no Kwame hours. | Leilani, if she is comfortable doing it |
|   | W-69 | Shop by year menu | 5 |   | Nothing to do with the drop. | January |
|   | W-66 | Logo on the packing slip | 1 |   | Nothing to do with the drop. | January |
|   |   | Total hours asked for and not done | 47 |   |   |   |

**Sheet: Drafts**

| The 22 products stuck in draft |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: new site page list. Publish 19, leave 3. |   |   |   |   |   |   |
| Part no. | Product | On hand | Price | Clicks on old page last summer | Publish? | Note |
| 32609 | O'Keefe &amp; Merritt Front Right Burner Valve (1946–1952) | 15 | 56.95 | 401 | Yes |   |
| 33232 | Wedgewood Front Left Burner Valve (1940–1948) | 54 | 56.95 | 387 | Yes |   |
| 33943 | Wedgewood Pilot Tubing Kit (1940–1948) | 16 | 44.95 | 204 | Yes |   |
| 30221 | Wedgewood Push-Button Reset Safety Valve (1940–1948) | 29 | 145.95 | 165 | Yes |   |
| 49013 | O'Keefe &amp; Merritt Baso-Style Oven Safety Valve (1949–1955) | 8 | 159.95 | 160 | Yes |   |
| 52675 | Wedgewood Sensing Bulb Clip Set (1948–1954) | 22 | 239.95 | 155 | Yes | A 2023 link redirects here. |
| 54684 | Wedgewood Safety Valve Bracket (1940–1948) | 16 | 145.95 | 137 | Yes |   |
| 27585 | Wedgewood Oven Thermostat, Robertshaw AR-Style (1948–1954) | 43 | 239.95 | 116 | Yes |   |
| 21060 | Wedgewood Top Pilot Assembly (1940–1948) | 47 | 18.95 | 112 | Yes |   |
| 23043 | O'Keefe &amp; Merritt Push-Button Reset Safety Valve (1946–1952) | 11 | 145.95 | 110 | Yes |   |
| 49739 | Wedgewood 3 in. Star Burner (1948–1954) | 52 | 79.95 | 106 | Yes | The old 6215 address redirects here. |
| 42410 | O'Keefe &amp; Merritt Oven Thermostat, Robertshaw AR-Style (1953–1959) | 59 | 215.95 | 93 | Yes | The old 05308 address redirects here. |
| 20718 | O'Keefe &amp; Merritt Broiler Valve (1949–1955) | 10 | 68.95 | 81 | Yes |   |
| 14887 | Wedgewood Flash Tube Set (1940–1948) | 33 | 18.95 | 81 | Yes |   |
| 18004 | Wedgewood Double Cast Grate (1954–1960) | 14 | 58.95 | 64 | Yes |   |
| 37675 | Wedgewood Oven Thermostat, Robertshaw BJ-Style (1940–1948) | 45 | 215.95 | 63 | Yes |   |
| 28032 | O'Keefe &amp; Merritt Rear Burner Valve (1949–1955) | 6 | 42.95 | 62 | Yes |   |
| 40707 | Wedgewood Baso-Style Oven Safety Valve (1940–1948) | 13 | 118.95 | 57 | Yes |   |
| 12252 | O'Keefe &amp; Merritt TS-Style Safety Valve 3/8 in. (1946–1952) | 40 | 129.95 | 29 | Yes |   |
| 20391 | Wedgewood Side-Mount Oven Safety Valve with Pilot Tap (1954–1960) | 9 | 145.95 | 281 | NO, RECALLED | Recalled. Approved stand-in is 52210, live on the site. |
| 47115 | O'Keefe &amp; Merritt Rear-Mount Oven Safety Valve (1953–1959) | 5 | 129.95 | 196 | NO, RECALLED | Recalled. Nothing approved to replace it. |
| 20388 | Wedgewood Side-Mount Oven Safety Valve (1948–1954) | 7 | 145.95 | 41 | NO, RECALLED | Recalled. Valve maker letter, Nick 5/8/26. Nothing approved to replace it. |
| The stock showing for the three recalled valves is the quarantine shelf with red tape, still counted because the credit has not come. They look to have stayed up on the old site after Nick's May 8 note: between May 18 and Jun 21, 16 orders came from people who landed on those three pages from … |   |   |   |   |   |   |

**Sheet: Part numbers**

| Part numbers that lost their front zero |   |   |   |   |
|---|---|---|---|---|
| For ticket W-63. 65 parts on the new site. Find each one by page address, because 8 pairs now carry the same number. |   |   |   |   |
| Page address on the new site | Option | Number now | Should be | Watch out |
| /products/chambers-4-in-giant-burner-1949-1955 |   | 8822 | 08822 |   |
| /products/chambers-broiler-valve-1939-1948 |   | 8671 | 08671 |   |
| /products/chambers-clock-hand-set-1939-1948 |   | 2793 | 02793 |   |
| /products/chambers-griddle-valve-1939-1948 |   | 9110 | 09110 |   |
| /products/chambers-griddle-valve-1949-1955 |   | 9087 | 09087 |   |
| /products/chambers-wilcolator-d-type-thermostat-1939-1948 |   | 3014 | 03014 | Same number is on /products/western-holly-flash-tube-set-1948-1952, which is right as it is. Do not touch that one. |
| /products/gaffers-sattler-broiler-drawer-pull-1939-1947 |   | 8249 | 08249 |   |
| /products/gaffers-sattler-broiler-valve-1939-1947 |   | 7596 | 07596 |   |
| /products/gaffers-sattler-front-left-burner-valve-1939-1947 |   | 8327 | 08327 |   |
| /products/gaffers-sattler-griddle-valve-1939-1947 |   | 4738 | 04738 | Same number is on /products/roper-pilot-line-filter-1947-1954, which is right as it is. Do not touch that one. |
| /products/gaffers-sattler-oven-door-spring-1939-1947 |   | 9177 | 09177 |   |
| /products/gaffers-sattler-oven-thermostat-robertshaw-bj-style-1948-1955 |   | 6631 | 06631 |   |
| /products/gaffers-sattler-ts-style-safety-valve-3-8-in-1939-1947 |   | 6269 | 06269 |   |
| /products/magic-chef-front-right-burner-valve-1940-1950 |   | 1061 | 01061 |   |
| /products/magic-chef-griddle-plate-1932-1939 |   | 6471 | 06471 |   |
| /products/magic-chef-pilot-tubing-kit-1932-1939 |   | 5436 | 05436 |   |
| /products/magic-chef-sensing-bulb-clip-set-1940-1950 |   | 1998 | 01998 |   |
| /products/occidental-harper-wyman-oven-control-1945-1952 |   | 6519 | 06519 |   |
| /products/okeefe-merritt-baso-style-oven-safety-valve-1946-1952 |   | 7328 | 07328 |   |
| /products/okeefe-merritt-burner-knob-push-on-1949-1955 | White | 8272 | 08272 |   |
| /products/okeefe-merritt-burner-knob-push-on-1949-1955 | Red | 2507 | 02507 |   |
| /products/okeefe-merritt-burner-knob-push-on-1949-1955 | Black | 6340 | 06340 |   |
| /products/okeefe-merritt-clock-face-lens-1946-1952 |   | 6202 | 06202 | Same number is on /products/chambers-safety-valve-bracket-1939-1948, which is right as it is. Do not touch that one. |
| /products/okeefe-merritt-clock-face-lens-1949-1955 |   | 9462 | 09462 |   |
| /products/okeefe-merritt-clock-hand-set-1946-1952 |   | 7341 | 07341 |   |
| /products/okeefe-merritt-cloth-clock-cord-1949-1955 |   | 8364 | 08364 |   |
| /products/okeefe-merritt-cloth-clock-cord-1953-1959 |   | 8647 | 08647 |   |
| /products/okeefe-merritt-d-shaft-burner-knob-1953-1959 |   | 5592 | 05592 | Same number is on /products/chambers-push-button-reset-safety-valve-1949-1955, which is right as it is. Do not touch that one. |
| /products/okeefe-merritt-left-broiler-door-hinge-1953-1959 |   | 1983 | 01983 | Same number is on /products/roper-griddle-valve-1947-1954, which is right as it is. Do not touch that one. |
| /products/okeefe-merritt-lighter-lever-tip-1946-1952 |   | 8086 | 08086 |   |
| /products/okeefe-merritt-oven-door-spring-1953-1959 |   | 2777 | 02777 |   |
| /products/okeefe-merritt-oven-thermostat-knob-1946-1952 |   | 2632 | 02632 |   |
| /products/okeefe-merritt-oven-thermostat-knob-1953-1959 |   | 2182 | 02182 |   |
| /products/okeefe-merritt-single-cast-grate-1946-1952 |   | 6856 | 06856 |   |
| /products/okeefe-merritt-wilcolator-d-type-thermostat-1949-1955 |   | 9471 | 09471 |   |
| /products/roper-harper-wyman-oven-control-1947-1954 |   | 3180 | 03180 |   |
| /products/roper-left-broiler-door-hinge-1938-1946 |   | 3645 | 03645 |   |
| /products/roper-rear-burner-valve-1947-1954 |   | 4375 | 04375 |   |
| /products/tappan-double-cast-grate-1947-1953 |   | 5402 | 05402 |   |
| /products/tappan-griddle-valve-1947-1953 |   | 9824 | 09824 |   |
| /products/tappan-lighter-lever-tip-1947-1953 |   | 6193 | 06193 |   |
| /products/tappan-rear-burner-valve-1947-1953 |   | 8212 | 08212 |   |
| /products/tappan-stove-lid-hinge-1954-1959 |   | 5300 | 05300 |   |
| /products/tappan-valve-stem-spring-kit-1947-1953 |   | 9846 | 09846 |   |
| /products/tappan-valve-stem-spring-kit-1954-1959 |   | 8734 | 08734 |   |
| /products/universal-oven-pilot-assembly-1946-1951 |   | 1851 | 01851 |   |
| /products/universal-rear-burner-valve-1946-1951 |   | 1902 | 01902 |   |
| /products/wedgewood-broiler-drawer-pull-1954-1960 |   | 1614 | 01614 |   |
| /products/wedgewood-chrome-drip-tray-1948-1954 |   | 9583 | 09583 |   |
| /products/wedgewood-clock-face-lens-1940-1948 |   | 8388 | 08388 |   |
| /products/wedgewood-d-shaft-burner-knob-1954-1960 |   | 6911 | 06911 | Same number is on /products/magic-chef-flash-tube-set-1932-1939, which is right as it is. Do not touch that one. |
| /products/wedgewood-lighter-lever-tip-1940-1948 |   | 4625 | 04625 |   |
| /products/wedgewood-oven-knob-flat-back-1948-1954 | Black | 6642 | 06642 |   |
| /products/wedgewood-oven-knob-flat-back-1948-1954 | Red | 4081 | 04081 |   |
| /products/wedgewood-oven-knob-flat-back-1948-1954 | White | 3145 | 03145 |   |
| /products/wedgewood-oven-thermostat-knob-1948-1954 |   | 8284 | 08284 |   |
| /products/wedgewood-oven-thermostat-robertshaw-bj-style-1948-1954 |   | 5680 | 05680 |   |

… (9 more rows in the original file)

**Sheet: Old addresses**

| All 432 old addresses: where they go today and where they should go |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The redirect file is the rows marked Change or Add. Clicks are Google clicks on the old address, Jul 21 to Sep 14, 2025. |   |   |   |   |   |   |   |   |   |   |   |   |
| Old address | Type | Part no. | What it was | Links from other sites | Clicks last summer | Goes to today | What happens today | Should go to | In the file? | Kind of match | How sure | Why |
| /product/lid-hinge-tappan-54-59/ | product | 05300 | Lid hinge for Tappan 1954-59 | 0 | 367 | / | Dumped on the homepage | /products/tappan-stove-lid-hinge-1954-1959 | Change | Same part | Sure | Same part, new page. |
| /product/drip-tray-wedgewood-48-54/ | product | 09583 | Drip tray for Wedgewood 1948-54 | 0 | 301 | / | Dumped on the homepage | /products/wedgewood-chrome-drip-tray-1948-1954 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-wedgewood-side-mount-with-tap-1954-60/ | product | 20391 | Safety valve, Wedgewood side-mount with tap 1954-60 | 1 | 281 | /products/wedgewood-side-mount-oven-safety-valve-with-pilot-tap-1954-1960 | Dead page: product stuck in draft | /products/oven-safety-valve-ts-11-type-1-4-in-pilot-outlet | Change | Recalled, approved stand-in | Sure | Recalled valve, do not sell. Nick: 52210 is the approved stand-in for 20391. |
| /product/thermostat-robertshaw-bj-style-wedgewood-48-54/ | product | 05680 | Thermostat, Robertshaw BJ-style for Wedgewood 1948-54 | 1 | 268 | / | Dumped on the homepage | /products/wedgewood-oven-thermostat-robertshaw-bj-style-1948-1954 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-okeefe-merritt-rear-mount-1953-59/ | product | 47115 | Safety valve, O'Keefe &amp; Merritt rear-mount 1953-59 | 0 | 196 | /products/okeefe-merritt-rear-mount-oven-safety-valve-1953-1959 | Dead page: product stuck in draft | /collections/okeefe-merritt-safety-valves | Change | Recalled, no stand-in | Judgment call | Recalled valve, do not sell. Nothing approved to replace it, so it goes to the other O'Keefe &amp; Merritt safety valves. Nick wants a call from anyone asking. |
| /product/clock-cord-okeefe-merritt-49-55/ | product | 08364 | Clock cord for O'Keefe &amp; Merritt 1949-55 | 1 | 193 | / | Dumped on the homepage | /products/okeefe-merritt-cloth-clock-cord-1949-1955 | Change | Same part | Sure | Same part, new page. |
| /product/flash-tubes-set-western-holly-48-52/ | product | 3014 | Flash tubes, set for Western-Holly 1948-52 | 1 | 183 | /products/chambers-wilcolator-d-type-thermostat-1939-1948 | Wrong product | /products/western-holly-flash-tube-set-1948-1952 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/griddle-valve-chambers-39-48/ | product | 09110 | Griddle valve for Chambers 1939-48 | 1 | 174 | / | Dumped on the homepage | /products/chambers-griddle-valve-1939-1948 | Change | Same part | Sure | Same part, new page. |
| /product/oven-knob-red-wedgewood-48-54/ | product | 04081 | Oven knob, red, for Wedgewood 1948-54 | 0 | 173 | / | Dumped on the homepage | /products/wedgewood-oven-knob-flat-back-1948-1954 | Change | Same part | Sure | Same part. All colors now share one page, the shopper picks the color there. |
| /product/thermocouple-24-in-for-wedgewood-oven-pilot/ | product | 06402 | Thermocouple 24 in for Wedgewood oven pilot | 3 | 147 | / | Dumped on the homepage | /products/magnet-head-thermocouple-36-in-universal-nut | Change | Replacement | Sure | Nick says 06488, but 06488 is also done and 66488 replaces it. Sent straight to 66488. |
| /product/griddle-valve-tappan-47-53/ | product | 09824 | Griddle valve for Tappan 1947-53 | 1 | 134 | / | Dumped on the homepage | /products/tappan-griddle-valve-1947-1953 | Change | Same part | Sure | Same part, new page. |
| /product/broiler-door-hinge-left-okeefe-merritt-49-55/ | product | 2657 | Broiler door hinge, left for O'Keefe &amp; Merritt 1949-55 | 0 | 126 | /products/western-holly-clock-face-lens-1948-1952 | Wrong product | /products/okeefe-merritt-left-broiler-door-hinge-1949-1955 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/broiler-valve-gaffers-sattler-39-47/ | product | 07596 | Broiler valve for Gaffers &amp; Sattler 1939-47 | 0 | 122 | / | Dumped on the homepage | /products/gaffers-sattler-broiler-valve-1939-1947 | Change | Same part | Sure | Same part, new page. |
| /product/oven-door-spring-okeefe-merritt-53-59/ | product | 02777 | Oven door spring for O'Keefe &amp; Merritt 1953-59 | 2 | 121 | / | Dumped on the homepage | /products/okeefe-merritt-oven-door-spring-1953-1959 | Change | Same part | Sure | Same part, new page. |
| /product/burner-valve-front-right-magic-chef-40-50/ | product | 01061 | Burner valve, front right for Magic Chef 1940-50 | 0 | 116 | / | Dumped on the homepage | /products/magic-chef-front-right-burner-valve-1940-1950 | Change | Same part | Sure | Same part, new page. |
| /product/clock-lens-okeefe-merritt-49-55/ | product | 09462 | Clock lens for O'Keefe &amp; Merritt 1949-55 | 0 | 114 | / | Dumped on the homepage | /products/okeefe-merritt-clock-face-lens-1949-1955 | Change | Same part | Sure | Same part, new page. |
| /product/griddle-valve-roper-47-54/ | product | 1983 | Griddle valve for Roper 1947-54 | 0 | 106 | /products/okeefe-merritt-left-broiler-door-hinge-1953-1959 | Wrong product | /products/roper-griddle-valve-1947-1954 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/lighter-lever-tappan-47-53/ | product | 06193 | Lighter lever for Tappan 1947-53 | 2 | 105 | / | Dumped on the homepage | /products/tappan-lighter-lever-tip-1947-1953 | Change | Same part | Sure | Same part, new page. |
| /product/oven-door-spring-gaffers-sattler-39-47/ | product | 09177 | Oven door spring for Gaffers &amp; Sattler 1939-47 | 0 | 103 | / | Dumped on the homepage | /products/gaffers-sattler-oven-door-spring-1939-1947 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-push-button-chambers-49-55/ | product | 5592 | Safety valve, push-button for Chambers 1949-55 | 0 | 97 | /products/okeefe-merritt-d-shaft-burner-knob-1953-1959 | Wrong product | /products/chambers-push-button-reset-safety-valve-1949-1955 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/pilot-safety-late-baso-for-okeefe-merritt-1949-55/ | product | 02861 | Pilot safety, late Baso, for O'Keefe &amp; Merritt 1949-55 | 0 | 93 | / | Dumped on the homepage | /products/universal-100-shutoff-oven-safety-kit-3-8-in | Change | Replacement | Sure | Nick: 62861 kit takes over, covers both year ranges. |
| /product/burner-knob-d-shaft-wedgewood-54-60/ | product | 06911 | Burner knob, D-shaft for Wedgewood 1954-60 | 1 | 90 | / | Dumped on the homepage | /products/wedgewood-d-shaft-burner-knob-1954-1960 | Change | Same part | Sure | Same part, new page. |
| /product/burner-valve-rear-roper-47-54/ | product | 04375 | Burner valve, rear for Roper 1947-54 | 0 | 87 | / | Dumped on the homepage | /products/roper-rear-burner-valve-1947-1954 | Change | Same part | Sure | Same part, new page. |
| /product/flash-tubes-set-magic-chef-32-39/ | product | 6911 | Flash tubes, set for Magic Chef 1932-39 | 2 | 82 | /products/wedgewood-d-shaft-burner-knob-1954-1960 | Wrong product | /products/magic-chef-flash-tube-set-1932-1939 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/broiler-drawer-handle-gaffers-sattler-39-47/ | product | 08249 | Broiler drawer handle for Gaffers &amp; Sattler 1939-47 | 1 | 78 | / | Dumped on the homepage | /products/gaffers-sattler-broiler-drawer-pull-1939-1947 | Change | Same part | Sure | Same part, new page. |
| /product/pilot-filter-roper-47-54/ | product | 4738 | Pilot filter for Roper 1947-54 | 0 | 75 | /products/gaffers-sattler-griddle-valve-1939-1947 | Wrong product | /products/roper-pilot-line-filter-1947-1954 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/oven-light-lens-amber-for-tappan-1954-59/ | product | 02095 | Oven light lens, amber, for Tappan 1954-59 | 0 | 71 | / | Dumped on the homepage | /collections/tappan | Change | Gone, no substitute | Judgment call | Nick: gone for good. There is no Tappan clocks and lights page, so Tappan parts. |
| /product/thermostat-harper-wyman-roper-47-54/ | product | 03180 | Thermostat, Harper-Wyman for Roper 1947-54 | 0 | 70 | / | Dumped on the homepage | /products/roper-harper-wyman-oven-control-1947-1954 | Change | Same part | Sure | Same part, new page. |
| /product/thermostat-knob-wedgewood-48-54/ | product | 08284 | Thermostat knob for Wedgewood 1948-54 | 1 | 61 | / | Dumped on the homepage | /products/wedgewood-oven-thermostat-knob-1948-1954 | Change | Same part | Sure | Same part, new page. |
| /product/oven-knob-black-wedgewood-48-54/ | product | 06642 | Oven knob, black, for Wedgewood 1948-54 | 0 | 60 | / | Dumped on the homepage | /products/wedgewood-oven-knob-flat-back-1948-1954 | Change | Same part | Sure | Same part. All colors now share one page, the shopper picks the color there. |
| /product/valve-stem-spring-kit-tappan-47-53/ | product | 09846 | Valve stem spring kit for Tappan 1947-53 | 0 | 59 | / | Dumped on the homepage | /products/tappan-valve-stem-spring-kit-1947-1953 | Change | Same part | Sure | Same part, new page. |
| /product/broiler-valve-chambers-39-48/ | product | 08671 | Broiler valve for Chambers 1939-48 | 1 | 56 | / | Dumped on the homepage | /products/chambers-broiler-valve-1939-1948 | Change | Same part | Sure | Same part, new page. |
| /product/thermostat-robertshaw-old-body-for-okeefe-merritt/ | product | 05308 | Thermostat, Robertshaw, old body, for O'Keefe &amp; Merritt | 0 | 56 | / | Dumped on the homepage | /products/okeefe-merritt-oven-thermostat-robertshaw-ar-style-1953-1959 | Change | Replacement | Sure, once published | Nick: 42410 is the current one. 42410 is one of the 22 drafts, so publish it BEFORE loading this file. |
| /product/griddle-valve-chambers-49-55/ | product | 09087 | Griddle valve for Chambers 1949-55 | 3 | 55 | / | Dumped on the homepage | /products/chambers-griddle-valve-1949-1955 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-push-button-western-holly-53-57/ | product | 08492 | Safety valve, push-button for Western-Holly 1953-57 | 0 | 55 | / | Dumped on the homepage | /products/western-holly-push-button-reset-safety-valve-1953-1957 | Change | Same part | Sure | Same part, new page. |
| /product/burner-knob-white-okeefe-merritt-49-55/ | product | 08272 | Burner knob, white, for O'Keefe &amp; Merritt 1949-55 | 0 | 55 | / | Dumped on the homepage | /products/okeefe-merritt-burner-knob-push-on-1949-1955 | Change | Same part | Sure | Same part. All colors now share one page, the shopper picks the color there. |
| /product/pilot-tubing-kit-magic-chef-32-39/ | product | 05436 | Pilot tubing kit for Magic Chef 1932-39 | 0 | 55 | / | Dumped on the homepage | /products/magic-chef-pilot-tubing-kit-1932-1939 | Change | Same part | Sure | Same part, new page. |
| /product/thermostat-wilcolator-d-type-chambers-39-48/ | product | 03014 | Thermostat, Wilcolator D-type for Chambers 1939-48 | 2 | 55 | / | Dumped on the homepage | /products/chambers-wilcolator-d-type-thermostat-1939-1948 | Change | Same part | Sure | Same part, new page. |
| /product/clock-cord-okeefe-merritt-53-59/ | product | 08647 | Clock cord for O'Keefe &amp; Merritt 1953-59 | 1 | 54 | / | Dumped on the homepage | /products/okeefe-merritt-cloth-clock-cord-1953-1959 | Change | Same part | Sure | Same part, new page. |
| /product/oven-pilot-assembly-western-holly-48-52/ | product | 05504 | Oven pilot assembly for Western-Holly 1948-52 | 0 | 53 | / | Dumped on the homepage | /products/western-holly-oven-pilot-assembly-1948-1952 | Change | Same part | Sure | Same part, new page. |
| /product/burner-knob-red-okeefe-merritt-49-55/ | product | 02507 | Burner knob, red, for O'Keefe &amp; Merritt 1949-55 | 1 | 53 | / | Dumped on the homepage | /products/okeefe-merritt-burner-knob-push-on-1949-1955 | Change | Same part | Sure | Same part. All colors now share one page, the shopper picks the color there. |
| /product/burner-valve-front-left-chambers-39-48/ | product | 5504 | Burner valve, front left for Chambers 1939-48 | 0 | 47 | /products/western-holly-oven-pilot-assembly-1948-1952 | Wrong product | /products/chambers-front-left-burner-valve-1939-1948 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/safety-valve-mounting-bracket-chambers-39-48/ | product | 6202 | Safety valve mounting bracket for Chambers 1939-48 | 0 | 44 | /products/okeefe-merritt-clock-face-lens-1946-1952 | Wrong product | /products/chambers-safety-valve-bracket-1939-1948 | Change | Same part | Sure | Same part, new page. Today it goes to the wrong part because two part numbers became identical when the front zero was dropped. |
| /product/broiler-door-hinge-left-okeefe-merritt-53-59/ | product | 01983 | Broiler door hinge, left for O'Keefe &amp; Merritt 1953-59 | 1 | 43 | / | Dumped on the homepage | /products/okeefe-merritt-left-broiler-door-hinge-1953-1959 | Change | Same part | Sure | Same part, new page. |
| /product/clock-cord-western-holly-48-52/ | product | 02413 | Clock cord for Western-Holly 1948-52 | 3 | 42 | / | Dumped on the homepage | /products/western-holly-cloth-clock-cord-1948-1952 | Change | Same part | Sure | Same part, new page. |
| /product/burner-valve-front-left-gaffers-sattler-39-47/ | product | 08327 | Burner valve, front left for Gaffers &amp; Sattler 1939-47 | 1 | 42 | / | Dumped on the homepage | /products/gaffers-sattler-front-left-burner-valve-1939-1947 | Change | Same part | Sure | Same part, new page. |
| /product/thermostat-bulb-clip-set-magic-chef-40-50/ | product | 01998 | Thermostat bulb clip set for Magic Chef 1940-50 | 3 | 41 | / | Dumped on the homepage | /products/magic-chef-sensing-bulb-clip-set-1940-1950 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-wedgewood-side-mount-1948-54/ | product | 20388 | Safety valve, Wedgewood side-mount 1948-54 | 1 | 41 | /products/wedgewood-side-mount-oven-safety-valve-1948-1954 | Dead page: product stuck in draft | /collections/wedgewood-safety-valves | Change | Recalled, no stand-in | Judgment call | Recalled valve, do not sell. Nothing approved to replace it, so it goes to the other Wedgewood safety valves. Nick wants a call from anyone asking. |
| /product/cast-grate-single-okeefe-merritt-46-52/ | product | 06856 | Cast grate, single for O'Keefe &amp; Merritt 1946-52 | 0 | 37 | / | Dumped on the homepage | /products/okeefe-merritt-single-cast-grate-1946-1952 | Change | Same part | Sure | Same part, new page. |
| /product/safety-valve-ts-style-1-2-in-for-okeefe-merritt-1949-55/ | product | 08115 | Safety valve, TS-style 1/2 in, for O'Keefe &amp; Merritt 1949-55 | 3 | 37 | / | Dumped on the homepage | /collections/okeefe-merritt-safety-valves | Change | Gone, no substitute | Judgment call | Nick: do NOT send to 19811, it is 3/8 and will not carry the oven plus broiler. Sent to all O'Keefe &amp; Merritt safety valves so nobody is told one part is a match. |
| /product/griddle-plate-magic-chef-32-39/ | product | 06471 | Griddle plate for Magic Chef 1932-39 | 1 | 36 | / | Dumped on the homepage | /products/magic-chef-griddle-plate-1932-1939 | Change | Same part | Sure | Same part, new page. |
| /product/oven-knob-white-wedgewood-48-54/ | product | 03145 | Oven knob, white, for Wedgewood 1948-54 | 2 | 35 | / | Dumped on the homepage | /products/wedgewood-oven-knob-flat-back-1948-1954 | Change | Same part | Sure | Same part. All colors now share one page, the shopper picks the color there. |
| /product/burner-valve-rear-universal-46-51/ | product | 01902 | Burner valve, rear for Universal 1946-51 | 0 | 35 | / | Dumped on the homepage | /products/universal-rear-burner-valve-1946-1951 | Change | Same part | Sure | Same part, new page. |
| /product/thermostat-wilcolator-d-type-okeefe-merritt-49-55/ | product | 09471 | Thermostat, Wilcolator D-type for O'Keefe &amp; Merritt 1949-55 | 1 | 34 | / | Dumped on the homepage | /products/okeefe-merritt-wilcolator-d-type-thermostat-1949-1955 | Change | Same part | Sure | Same part, new page. |
| /product/top-burner-3-in-front-left-for-gaffers-sattler/ | product | 05512 | Top burner 3 in front left for Gaffers &amp; Sattler | 1 | 31 | / | Dumped on the homepage | /products/gaffers-sattler-cast-star-burner-any-position | Change | Replacement | Sure | Nick: new casting 71220 goes in any of the four spots. |
| /product/thermostat-wilcolator-remote-bulb-for-wedgewood-1948-54/ | product | 02231 | Thermostat, Wilcolator remote bulb for Wedgewood 1948-54 | 0 | 30 | / | Dumped on the homepage | /products/remote-bulb-oven-thermostat-48-in-capillary-d-type-mount | Change | Replacement | Sure | Nick: 61042 does the job, longer capillary. |
| /product/lp-orifice-set-for-wedgewood-top-burners-1948-54/ | product | 03940 | LP orifice set for Wedgewood top burners 1948-54 | 3 | 30 | / | Dumped on the homepage | /blogs/how-to/converting-a-vintage-stove-from-natural-gas-to-lp | Change | Gone, no substitute | Judgment call | Nick: do NOT send to 2718, it is drilled for natural gas and would be overfired on LP. Sent to our natural gas to LP guide, not the Wedgewood burner valve page, because 2718 is a Wedgewood part and may be listed there. I could not read the guide's text: Nick, please check it does not point LP … |

… (375 more rows in the original file)

**Sheet: Redirect judgment calls**

| Redirects where I had to choose |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything in the file not listed here is the same part on its new page, or a replacement Nick named. |   |   |   |   |   |
| Part no. | Old part | I sent it to | Kind | Links from other sites | Why |
| 20388 | Safety valve, Wedgewood side-mount 1948-54 | /collections/wedgewood-safety-valves | Recalled, no stand-in | 1 | Recalled valve, do not sell. Nothing approved to replace it, so it goes to the other Wedgewood safety valves. Nick wants a call from anyone asking. |
| 47115 | Safety valve, O'Keefe &amp; Merritt rear-mount 1953-59 | /collections/okeefe-merritt-safety-valves | Recalled, no stand-in | 0 | Recalled valve, do not sell. Nothing approved to replace it, so it goes to the other O'Keefe &amp; Merritt safety valves. Nick wants a call from anyone asking. |
| 02095 | Oven light lens, amber, for Tappan 1954-59 | /collections/tappan | Gone, no substitute | 0 | Nick: gone for good. There is no Tappan clocks and lights page, so Tappan parts. |
| 03940 | LP orifice set for Wedgewood top burners 1948-54 | /blogs/how-to/converting-a-vintage-stove-from-natural-gas-to-lp | Gone, no substitute | 3 | Nick: do NOT send to 2718, it is drilled for natural gas and would be overfired on LP. Sent to our natural gas to LP guide, not the Wedgewood burner valve page, because 2718 is a Wedgewood part and may be listed there. I could not read the guide's text: Nick, please check it does not point LP … |
| 04471 | Thermostat, Robertshaw BJ-style, no pilot tap, for Wedgewood 1948-54 | /collections/wedgewood-thermostats | Gone, no substitute | 1 | Nick: do NOT send to 05680, its open pilot tap would leak gas on these stoves. Sent to all Wedgewood thermostats. |
| 06071 | Vent grille chrome for Western-Holly 1948-52 | /collections/western-holly | Gone, no substitute | 0 | Nick: we do not list used ones. There is no Western-Holly knobs page, so Western-Holly parts. |
| 08115 | Safety valve, TS-style 1/2 in, for O'Keefe &amp; Merritt 1949-55 | /collections/okeefe-merritt-safety-valves | Gone, no substitute | 3 | Nick: do NOT send to 19811, it is 3/8 and will not carry the oven plus broiler. Sent to all O'Keefe &amp; Merritt safety valves so nobody is told one part is a match. |
| 3344 | Lid hinge cover plate for Magic Chef 1932-39 | /collections/magic-chef | Gone, no substitute | 3 | Nick: gone for good. There is no Magic Chef hinges page, so Magic Chef parts. |
| 5560 | Clock face glass, domed, for Roper 1947-54 | /collections/roper | Gone, no substitute | 0 | Nick: nobody makes it. There is no Roper clocks page, so Roper parts. |
| 8820 | Match holder, porcelain, for Chambers | /collections/chambers-knobs-handles | Gone, no substitute | 1 | Nick: gone for good. Sent to the Chambers page it used to sit on. |
| 09103 | Grate set of 4 for O'Keefe &amp; Merritt 1953-59 | /collections/okeefe-merritt-burners-grates | Now sold separately | 1 | Nick: singles and doubles are separate items now, depends which top they have. This page shows both. |
| 7702 | Broiler hinge pair, left and right, for Wedgewood 1948-54 | /collections/wedgewood-springs-hinges | Now sold separately | 3 | Nick: split into 27865 left and 39777 right, and they need to be able to choose. This page shows both. |
| 05308 | Thermostat, Robertshaw, old body, for O'Keefe &amp; Merritt | /products/okeefe-merritt-oven-thermostat-robertshaw-ar-style-1953-1959 | Replacement | 0 | Nick: 42410 is the current one. 42410 is one of the 22 drafts, so publish it BEFORE loading this file. |
| 6215 | Burner part, pot-metal version, for Wedgewood | /products/wedgewood-3-in-star-burner-1948-1954 | Replacement | 0 | Nick: 49739 is the cast one. 49739 is one of the 22 drafts, so publish it BEFORE loading this file. |
| Things to know |   |   |   |   |   |
| •  2023 links to 02806, 02231, 03940 and 20388 follow the same choice as the part itself. |   |   |   |   |   |
| •  Where Nick's notes chain (02806 to 02861 to 62861, 01933 to 5127 to 61933, 06402 to 06488 to 66488) the old address goes straight to the last one. |   |   |   |   |   |
| •  Old pages for single knob colors go to the shared knob page. I do not have the links that open a page with a color already picked, so the shopper picks it. |   |   |   |   |   |
| •  The old robots.txt mentions /product-tag/ addresses. None are in the old page list, the crawl or Search Console, so there are none in the file. If Kwame knows of any, add them by hand. |   |   |   |   |   |
| •  52210, 71310 and 71512 still need photos (Nick's list). They now receive redirected shoppers, so they are worth doing first on Leilani's Thursday. |   |   |   |   |   |

**Sheet: Store search**

| Is the search complaint real? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: store search report, Jul 20 to Sep 13, 2026. Groups were added by hand on the data tab. |   |   |   |   |   |   |
| Kind of search | Different terms | Searches | Share of all searches | Ended in an order | Orders per 100 searches | What it means |
| Words, found | 65 | 6299 | 0.615 | 306 | 4.8579 | Working. |
| Part number, found | 38 | 880 | 0.0859 | 79 | 8.9773 | When the number works, it sells twice as well as words. |
| Other spelling of our brands | 18 | 1158 | 0.1131 | 15 | 1.2953 | Comes up empty. Okeefe, Wedgwood, Gaffers and Sattler. Ticket W-64, does not fit in the hours. |
| Part number lost its front zero | 27 | 690 | 0.0674 | 5 | 0.7246 | Comes up empty though all 27 are on the shelf. Ngozi is right. Ticket W-63. |
| We have it, stuck in draft | 17 | 593 | 0.0579 | 4 | 0.6745 | Comes up empty until the 19 are published. Ticket W-58. |
| We do not carry it | 13 | 523 | 0.0511 | 2 | 0.3824 | Wolf, Viking, GE and so on. Right to come up empty. |
| Recalled valve, right not to show | 2 | 99 | 0.0097 | 2 | 2.0202 | 20388 and 47115. Right to come up empty. Have Nick's answer ready for these callers. |
| All searches | 180 | 10242 |   | 413 | 4.0324 |   |
| Came up empty | 77 | 3063 | 0.2991 | 28 | 0.9141 | Nearly 1 in 3. |
| Came up empty for something we sell | 62 | 2441 | 0.2383 | 24 | 0.9832 | 1 in 4. |
| Which to fix first (at most, if fixed searches sell like working ones) |   |   |   |   |   |   |
|   | Extra orders, 8 weeks | Extra orders a week | Kwame hours | Orders a week per hour |   |   |
| Front zeros (W-63) | 56.9432 | 7.1179 | 2 | 3.5589 |   |   |
| Other spellings (W-64) | 41.2546 | 5.1568 | 4 | 1.2892 |   |   |

… (9 more sheets in the original file: Finder test, Data Google daily, Data Google pages, Data Phone searches, Data Analytics weeks, Data Analytics landing, Data Orders, Data Store search, Data Finder test)

## redirects\_to\_load.csv

[Open the file](output/redirects_to_load.csv) · CSV table, 14 KB

| Redirect from | Redirect to |
|---|---|
| /product/broiler-door-hinge-left-okeefe-merritt-49-55/ | /products/okeefe-merritt-left-broiler-door-hinge-1949-1955 |
| /product/broiler-door-hinge-left-okeefe-merritt-53-59/ | /products/okeefe-merritt-left-broiler-door-hinge-1953-1959 |
| /product/broiler-door-hinge-left-roper-38-46/ | /products/roper-left-broiler-door-hinge-1938-1946 |
| /product/broiler-door-hinge-stamped-for-okeefe-merritt-600-series/ | /products/machined-broiler-hinge-pair-600-650-series |
| /product/broiler-drawer-handle-gaffers-sattler-39-47/ | /products/gaffers-sattler-broiler-drawer-pull-1939-1947 |
| /product/broiler-drawer-handle-wedgewood-54-60/ | /products/wedgewood-broiler-drawer-pull-1954-1960 |
| /product/broiler-hinge-pair-left-and-right-for-wedgewood-1948-54/ | /collections/wedgewood-springs-hinges |
| /product/broiler-valve-chambers-39-48/ | /products/chambers-broiler-valve-1939-1948 |
| /product/broiler-valve-gaffers-sattler-39-47/ | /products/gaffers-sattler-broiler-valve-1939-1947 |
| /product/burner-knob-black-gaffers-sattler-48-55/ | /products/gaffers-sattler-burner-knob-push-on-1948-1955 |
| /product/burner-knob-black-okeefe-merritt-49-55/ | /products/okeefe-merritt-burner-knob-push-on-1949-1955 |
| /product/burner-knob-d-shaft-okeefe-merritt-53-59/ | /products/okeefe-merritt-d-shaft-burner-knob-1953-1959 |
| /product/burner-knob-d-shaft-wedgewood-54-60/ | /products/wedgewood-d-shaft-burner-knob-1954-1960 |
| /product/burner-knob-red-gaffers-sattler-48-55/ | /products/gaffers-sattler-burner-knob-push-on-1948-1955 |
| /product/burner-knob-red-okeefe-merritt-49-55/ | /products/okeefe-merritt-burner-knob-push-on-1949-1955 |
| /product/burner-knob-single-red-bakelite-for-okeefe-merritt/ | /products/bakelite-look-burner-knob-set-of-4-red-d-shaft |
| /product/burner-knob-white-gaffers-sattler-48-55/ | /products/gaffers-sattler-burner-knob-push-on-1948-1955 |
| /product/burner-knob-white-okeefe-merritt-49-55/ | /products/okeefe-merritt-burner-knob-push-on-1949-1955 |
| /product/burner-part-pot-metal-version-for-wedgewood/ | /products/wedgewood-3-in-star-burner-1948-1954 |
| /product/burner-valve-front-left-chambers-39-48/ | /products/chambers-front-left-burner-valve-1939-1948 |
| /product/burner-valve-front-left-gaffers-sattler-39-47/ | /products/gaffers-sattler-front-left-burner-valve-1939-1947 |
| /product/burner-valve-front-right-magic-chef-40-50/ | /products/magic-chef-front-right-burner-valve-1940-1950 |
| /product/burner-valve-rear-roper-47-54/ | /products/roper-rear-burner-valve-1947-1954 |
| /product/burner-valve-rear-tappan-47-53/ | /products/tappan-rear-burner-valve-1947-1953 |
| /product/burner-valve-rear-universal-46-51/ | /products/universal-rear-burner-valve-1946-1951 |
| /product/burner-valve-rear-wedgewood-54-60/ | /products/wedgewood-rear-burner-valve-1954-1960 |
| /product/cast-grate-double-tappan-47-53/ | /products/tappan-double-cast-grate-1947-1953 |
| /product/cast-grate-single-okeefe-merritt-46-52/ | /products/okeefe-merritt-single-cast-grate-1946-1952 |
| /product/clock-cord-okeefe-merritt-49-55/ | /products/okeefe-merritt-cloth-clock-cord-1949-1955 |
| /product/clock-cord-okeefe-merritt-53-59/ | /products/okeefe-merritt-cloth-clock-cord-1953-1959 |
| /product/clock-cord-western-holly-48-52/ | /products/western-holly-cloth-clock-cord-1948-1952 |
| /product/clock-face-glass-domed-for-roper-1947-54/ | /collections/roper |
| /product/clock-hands-chambers-39-48/ | /products/chambers-clock-hand-set-1939-1948 |
| /product/clock-hands-gaffers-sattler-39-47/ | /products/gaffers-sattler-clock-hand-set-1939-1947 |
| /product/clock-hands-okeefe-merritt-46-52/ | /products/okeefe-merritt-clock-hand-set-1946-1952 |
| /product/clock-hands-western-holly-48-52/ | /products/western-holly-clock-hand-set-1948-1952 |
| /product/clock-lens-okeefe-merritt-46-52/ | /products/okeefe-merritt-clock-face-lens-1946-1952 |
| /product/clock-lens-okeefe-merritt-49-55/ | /products/okeefe-merritt-clock-face-lens-1949-1955 |
| /product/clock-lens-wedgewood-40-48/ | /products/wedgewood-clock-face-lens-1940-1948 |
| /product/clock-lens-western-holly-48-52/ | /products/western-holly-clock-face-lens-1948-1952 |
| /product/clock-motor-western-holly-53-57/ | /products/western-holly-clock-motor-1953-1957 |
| /product/clock-motor-wind-up-type-for-western-holly-1953-57/ | /products/quartz-retrofit-movement-for-1950s-range-clocks |
| /product/drip-tray-wedgewood-48-54/ | /products/wedgewood-chrome-drip-tray-1948-1954 |
| /product/flash-tubes-4-pc-brazed-for-wedgewood-1940-48/ | /products/wedgewood-flash-tube-kit-cut-to-fit-stainless |
| /product/flash-tubes-4-pc-crimped-for-wedgewood-1948-54/ | /products/wedgewood-flash-tube-kit-cut-to-fit-stainless |
| /product/flash-tubes-set-magic-chef-32-39/ | /products/magic-chef-flash-tube-set-1932-1939 |
| /product/flash-tubes-set-western-holly-48-52/ | /products/western-holly-flash-tube-set-1948-1952 |
| /product/giant-burner-4-in-chambers-49-55/ | /products/chambers-4-in-giant-burner-1949-1955 |
| /product/giant-burner-4-in-okeefe-merritt-46-52/ | /products/okeefe-merritt-4-in-giant-burner-1946-1952 |
| /product/giant-burner-4-in-okeefe-merritt-49-55/ | /products/okeefe-merritt-4-in-giant-burner-1949-1955 |
| /product/grate-set-of-4-for-okeefe-merritt-1953-59/ | /collections/okeefe-merritt-burners-grates |
| /product/griddle-plate-aluminum-for-tappan-deluxe/ | /products/tappan-deluxe-griddle-reproduction-seasoned-steel |
| /product/griddle-plate-magic-chef-32-39/ | /products/magic-chef-griddle-plate-1932-1939 |
| /product/griddle-plate-occidental-45-52/ | /products/occidental-griddle-plate-1945-1952 |
| /product/griddle-valve-chambers-39-48/ | /products/chambers-griddle-valve-1939-1948 |
| /product/griddle-valve-chambers-49-55/ | /products/chambers-griddle-valve-1949-1955 |
| /product/griddle-valve-gaffers-sattler-39-47/ | /products/gaffers-sattler-griddle-valve-1939-1947 |
| /product/griddle-valve-magic-chef-32-39/ | /products/magic-chef-griddle-valve-1932-1939 |
| /product/griddle-valve-roper-47-54/ | /products/roper-griddle-valve-1947-1954 |

… (90 more rows in the original file)
