# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## search-files-by-address.zip

[Open the file](output/search-files-by-address.zip) · ZIP archive, 16 KB

```
LOAD-ORDER.txt  (951 bytes)
shop.queensgatecaster.com/robots.txt  (199 bytes)
staging.queensgatecaster.com/robots.txt  (70 bytes)
www.miamivalleywheel.com/robots.txt  (223 bytes)
www.queensgatecaster.com/robots.txt  (693 bytes)
www.queensgatecaster.com/sitemap-catalog.xml  (14,255 bytes)
www.queensgatecaster.com/sitemap-guides.xml  (7,449 bytes)
www.queensgatecaster.com/sitemap-index.xml  (641 bytes)
www.queensgatecaster.com/sitemap-pages.xml  (2,824 bytes)
www.queensgatecaster.com/sitemap-pdfs.xml  (4,510 bytes)
www.queensgatecaster.com/sitemap-products-miami-valley.xml  (12,174 bytes)
www.queensgatecaster.com/sitemap-products.xml  (82,367 bytes)
www.tricountycart.com/robots.txt  (181 bytes)
www.tricountycart.com/sitemap-tricountycart.xml  (10,900 bytes)
```

## search-setup-memo.docx

[Open the file](output/search-setup-memo.docx) · Word document, 39 KB

**To** Diane Drummond, Folake Howard

**From** Benjamin Boudreaux

**Date** Wednesday, March 18, 2026

**Subject** Getting the new site into Google and Bing

The files are ready to load. Three things matter most: Folake takes the DNS lines **by noon today**, miamivalleywheel.com gets **renewed instead of lapsing**, and the old addresses stay **open to Google instead of blocked**. The last two change the cutover plan. Without them Miami Valley's traffic does not come with us.

#### What I decided

- **We send the real pages, not everything.** That is 991 of the 2,058 addresses on the main site and 101 of 126 on Tri-County's. Diane, you are half right: every real part page, guide and stand-alone PDF is in. What is out is mostly the same page at a second address (finish options, sort orders, cut sheets). Sending copies gets us no extra chances. It spends Google's visits on pages it will skip.

- **Riverbend's 58 town pages are out, and I want to hide them.** They are 95 to 98% identical and brought 127 clicks in a year. The six pages for our branches and the Louisville and Indianapolis routes brought 4,440, and those stay. Google has a spam rule against swap-the-town pages, and it can hurt the whole site.

- **The FS foodservice series stays out of search** until Robert confirms in writing that the NSF listing is back. The pages still open for the hospitals and the school district. Isabella has to hide those 16 items before she releases the Miami Valley batch, or the release makes them public to Google.

- **The retired sites stay open to crawlers.** Folake, the plan has "Disallow: /" on both. If Google cannot request an old address, it never sees the redirect, and the old ranking is lost rather than passed on. I understand the load worry: sort, per-page, view, load and brake combinations are blocked on the new site, as you asked.

- **Miami Valley's name and redirects stay for years, not through April.** The registration runs out April 30. After that the redirects stop and anyone can buy the name and its email.

- **Seven Miami Valley pages were missing from the redirect map,** including its busiest, the load calculator. They carry 28% of that site's Google clicks. The rows to add are in the workbook.

- **Riverbend loses its owner access** Thursday night, as soon as our own account is verified.

- **Staging gets a password.** About 210 staging pages are in Google. The current block keeps them there, because Google cannot come back and see that they should go.

- **Skip the \$299 offer.** Google and Bing are the two that matter, both are free, and Bing also feeds Yahoo and DuckDuckGo. Mark the emails as spam.

#### What I need, and by when

| **Who**          | **What**                                                                                                                                 | **By**                                         |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **Folake**       | Put the five DNS lines in tomorrow's window, and add our two lines to the new Miami Valley zone file                                     | Today, noon                                    |
| **Folake**       | Staging: password on first, then swap its robots.txt                                                                                     | Today                                          |
| **Folake, Gary** | Renew miamivalleywheel.com, auto-renew on, lock it (it is in Gary's account)                                                             | Fri 3/20                                       |
| **Folake**       | Load the files from the zip: Tri-County Friday, main site and shop before cutover, Miami Valley before its move                          | Fri 3/20; Tue 3/24, 5 pm; Thu 3/26, 6 pm       |
| **Folake**       | Tell me what 203.0.113.24 is. The bare queensgatecaster.com points there. If it is the old www server, the April 10 wipe breaks it       | Wed 4/1, noon                                  |
| **Diane**        | Yes or no: hide the 58 town pages                                                                                                        | Fri 3/20                                       |
| **Diane**        | Yes or no: take down the distributor price list and the Miami Valley dealer discount schedule. Both are set to be public on the new site | Fri 3/20                                       |
| **Diane**        | Be at your phone for the sign-in codes while we click through the accounts                                                               | Thu 3/19, 6:30 pm; Wed 3/25 and Fri 3/27, 9 am |

I will chase the rest: Gary calls Gem City today with two records, Isabella handles the page settings and the redirect rows, and Robert tells us by Friday whether the 2026 catalog or line card shows the FS series as NSF-listed. If either does, it comes out too.

#### What to expect

- **First week.** Google and Bing read the sitemaps within a few days. Some new pages show up, and some searches still show old addresses that forward.

- **Weeks two to six.** Old addresses swap for new ones. Clicks and positions will jump around, and a dip is normal after a move this size. I would not change anything because of it.

- **By late May.** Most of the move should have settled. If clicks are still well down then, something is wrong and I will go find it. The three old sites averaged about 14,400 Google clicks a month, so that is the number to hold us to.

- **Miami Valley will look short.** The FS pages were 17% of its clicks, and they stay dark until after the April 9 audit at the earliest.

- **Not every page will get in.** A sitemap is an invitation, not a guarantee. Google will also list a thousand or more addresses as "not indexed." Those are the copies we left out on purpose.

I will report March 30, April 24 and May 22.

## search-setup-workbook.xlsx

[Open the file](output/search-setup-workbook.xlsx) · Excel workbook, 153 KB

**Sheet: Start here**

| Search setup for the new site: working file |   |   |   |   |
|---|---|---|---|---|
| Queensgate Caster &amp; Wheel, Wednesday, March 18, 2026. Goes with the memo and search-files-by-address.zip. |   |   |   |   |
| Address counts | In the sitemap | Left out | Total | Where to see them |
| www.queensgatecaster.com | 991 | 1067 | 2058 | Tab "URLs www" |
| www.tricountycart.com | 101 | 25 | 126 | Tab "URLs Tri-County" |
| Both | 1092 | 1092 | 2184 |   |
| Tab |   |   |   | What it is for |
| Steps |   |   |   | Everything in date order, with who does it and how to tell it worked |
| DNS records |   |   |   | Exact records to add or pull, for Folake to paste. First cutoff is today at noon |
| Click-through |   |   |   | Three sit-down sessions for Diane and Ben in the live accounts, click by click |
| First ten |   |   |   | The ten pages to push by hand on launch morning, in order |
| Redirects to add |   |   |   | Seven Miami Valley pages that are missing from redirect map v7 |
| Hide or take down |   |   |   | 78 pages and files for Isabella to change in Harborline |
| Robots choices |   |   |   | What was kept from Harborline's starter file, what was dropped, and why |
| URLs www |   |   |   | All 2,058 addresses from the main site export, in or out, with the reason |
| URLs Tri-County |   |   |   | All 126 addresses from the Tri-County export, in or out, with the reason |
| Why addresses were left out or put in | www | Tri-County | Both | In plain words |
| In: Part | 634 | 0 | 634 | Live part pages |
| In: Miami Valley part | 112 | 0 | 112 | Imported parts; go Visible when the batch is released 3/23 |
| In: Cart | 0 | 75 | 75 | Tri-County's own carts, on their site |
| In: Guide | 60 | 10 | 70 | Articles |
| In: Series | 54 | 0 | 54 | Series pages |
| In: Category | 49 | 8 | 57 | Category pages |
| In: PDF | 34 | 1 | 35 | Documents with no matching web page |
| In: Page | 20 | 7 | 27 | Home, services, tools, company pages |
| In: Filter landing page | 22 | 0 | 22 | The 22 wheel/mount pages with their own copy |
| In: Branch or route page | 6 | 0 | 6 | Cincinnati, Dayton, Florence, Columbus, plus the Louisville and Indianapolis routes |
| Out: Part option page | 420 | 0 | 420 | Finish, brake and set-of-4 versions of a part |
| Out: Filter or sort view | 236 | 0 | 236 | Same list, different order |
| Out: Cut sheet PDF | 152 | 0 | 152 | Repeats the part page |
| Out: Town page | 58 | 0 | 58 | Riverbend's 58 near-copies |
| Out: Redirect | 44 | 4 | 48 | Forwards elsewhere |
| Out: Tag archive | 38 | 0 | 38 | Lists of links |
| Out: Upper-case duplicate | 26 | 0 | 26 | Same page, different capitals |
| Out: Tri-County cart | 22 | 0 | 22 | Main page is on tricountycart.com |
| Out: Miami Valley duplicate | 22 | 0 | 22 | Same part as one of ours |
| Out: FS hold | 16 | 0 | 16 | Robert's NSF hold |
| Out: Gone | 13 | 0 | 13 | Deleted pages |
| Out: Cart, account, search, thank-you | 12 | 3 | 15 | Working pages |
| Out: Archive page | 0 | 9 | 9 | Date, author and topic lists on Tri-County's blog |
| Out: Queensgate caster | 0 | 9 | 9 | Main page is on queensgatecaster.com |
| Out: Author archive | 4 | 0 | 4 | Lists of links |
| Out: Confidential PDF | 2 | 0 | 2 | Dealer pricing |
| Out: Test or copy page | 2 | 0 | 2 | Build leftovers |
| Total | 2058 | 126 | 2184 |   |
| Assumptions and open questions |   |   |   |   |
| Cleared for search on Robert's word: the washdown-caster article and Tri-County's stainless carts are in. He did not mention the 2026 full line catalog or the line card, and I cannot see inside them. They are in unless he says they show the FS series as NSF-listed. |   |   |   |   |
| Dates in the sitemaps are when the content last changed (content\_updated\_at), not modified\_at, which a bulk save set to March 9-12 on every row. 53 imported parts have no content date, so they carry none. |   |   |   |   |
| Clicks are Google clicks, March 2025 through February 2026, from Isabella's Search Console pull, credited to the new address each old page forwards to. |   |   |   |   |
| The bare name queensgatecaster.com points to 203.0.113.24 and nothing in the cutover plan changes that. If that machine is the old www server, the bare name stops working when it is wiped on April 10. Folake to confirm (Steps, 4/1). |   |   |   |   |
| The sitemaps are fixed files. Once the automatic one is off, new or deleted pages do not update themselves. Ben reissues them monthly from a fresh URL export. |   |   |   |   |

**Sheet: Steps**

| Steps, in date order |   |   |   |   |   |
|---|---|---|---|---|---|
| Amber = has a hard deadline or an order that matters. Click paths for the Google and Bing steps are in the "Click-through" tab. |   |   |   |   |   |
| # | When | Who | What | It worked if | Done |
| Before launch |   |   |   |   |   |
| 1 | Wed 3/18, by noon | Folake | Take the 3/19 DNS request (5 lines) from "DNS records". Add the 2 Miami Valley lines to the new zone file now, so they load with it on 3/26. | Both are in your queue before the noon cutoff. |   |
| 2 | Wed 3/18 | Folake | Staging: turn on Require password first. Then replace the staging robots.txt with the one in the zip. Give Isabella the password for content training.<br>Do not use the Hidden setting to clear staging: it copies to the live site at cutover. | A private browser window asks for a password on any staging page. |   |
| 3 | Wed 3/18 | Gary | One phone call to Gem City: (a) add the 2 records in section B of "DNS records"; (b) lower the one-day TTL on @ and www to one hour, if they will, so fewer people are sent to the dead server after the 26th. They need three business days. | Gem City confirms the records are live by Mon 3/23. |   |
| 4 | By Thu 3/19, 5 pm | Isabella | Export what the old Search Console properties still hold (queries, pages, links, sitemaps) for www, shop and Miami Valley. Her access ends when Riverbend's does. | Files are saved on our drive. |   |
| 5 | Thu 3/19, 6-8 pm | Folake, Ben, Diane | DNS window. Folake adds 4 records. Ben and Diane verify with Google and Bing (Session 1). Folake pulls Riverbend's record last. Diane needs her phone for the codes. | Google and Bing both say verified for queensgatecaster.com and tricountycart.com. Riverbend is no longer an owner. |   |
| 6 | By Fri 3/20 | Gary, Folake | Renew miamivalleywheel.com for several years, turn auto-renew on and lock it. It is in Gary's registrar account and runs out April 30. | Registrar shows an expiry of 2028 or later. |   |
| 7 | By Fri 3/20 | Isabella | Set the 16 FS items to Hidden on the page or file itself (tab "Hide or take down", first 16 rows). The page setting beats the batch, so this has to be done before the batch is released. | Each shows Hidden with source "page". The page still opens from its link. |   |
| 8 | By Fri 3/20 | Diane | Yes or no on hiding the 58 town pages and taking down the 2 dealer price PDFs. | Isabella has your answer. |   |
| 9 | By Fri 3/20 | Robert | Say whether the 2026 full line catalog and line card show the FS series as NSF-listed. | If yes: Isabella hides the file and Ben takes it out of sitemap-pdfs.xml. |   |
| 10 | Fri 3/20 | Folake, then Ben | Folake saves the two Tri-County files in the WordPress root. Ben submits that sitemap to Google and Bing. | tricountycart.com/robots.txt shows the new Sitemap line. Google reports 101 pages discovered. |   |
| 11 | Mon 3/23, morning | Isabella | Only after the FS pages show Hidden: release batch MVW-0227. Then hide the town pages and clear the other items in "Hide or take down". | A fresh URL export shows 134 batch parts index,follow and 14 FS parts noindex. |   |
| 12 | Mon 3/23 | Isabella | Add the 7 rows in "Redirects to add" to the MVW tab and upload it as v8. | All 7 test as a 301 to the right page. |   |
| 13 | Mon 3/23 | Ben | Verify miamivalleywheel.com with Google and Bing from the Gem City records. Ask Google to take the old FS pages out of results now. | Verified. Removal requests show "Processing", then "Temporarily removed". |   |
| 14 | Tue 3/24, by 5 pm | Folake | Load the www and shop folders from the zip. Turn off Automatic sitemap. | Seven files show in Site root. Both robots.txt boxes are saved. |   |
| Launch week |   |   |   |   |   |
| 15 | Tue 3/24, 9 pm | Folake | www and shop cut over (the two CNAME changes already planned, nothing else). | Cutover plan. |   |
| 16 | Tue 3/24, after cutover | Ben, Folake | Check the live site while William is on call:<br>1. www.queensgatecaster.com/robots.txt is our version<br>2. /sitemap-index.xml opens<br>3. Home page and one part page have no noindex<br>4. /casters/foodservice-nsf/ opens and does have noindex<br>5. /catalog/list.cfm?cat=12&amp;view=all lands on … | All seven pass. If the live site shows noindex, call William that night. |   |
| 17 | Wed 3/25, 9 am | Ben, Diane | Session 2: submit the www sitemap to Google and Bing, push the first ten pages in order. | Google says "Success" and 991 pages discovered (can take a few days). |   |
| 18 | Wed 3/25 | Folake | Turn on IndexNow. Do not press "Send all": it would push every Visible page, including the ones left out here. | Switch shows On. |   |
| 19 | Thu 3/26, before 6 pm | Folake | Paste the Miami Valley robots.txt. Confirm the new zone file has our two records. | Both are saved before the window. |   |
| 20 | Thu 3/26, 6-8 pm | Folake | Miami Valley moves. Please keep the redirect service open to crawlers: no "Disallow: /". | From a phone off the office network: https://www.miamivalleywheel.com/tools/load-calculator.html lands on our load calculator, no certificate warning. |   |
| 21 | Fri 3/27, 9 am | Ben, Diane | Session 3: tell Google that Miami Valley moved (Change of Address). If Google cannot see the redirects yet, try again Mon 3/30. The nameserver change can take 48 hours. | Google shows "This site is moving to www.queensgatecaster.com". |   |
| After launch |   |   |   |   |   |
| 22 | Mon 3/30 | Ben | First look: pages found, errors, anything FS showing in Google or Bing. Search "site:queensgatecaster.com NSF" and "site:staging.queensgatecaster.com". | No FS or staging pages. Report to Diane. |   |
| 23 | Wed 4/1, by noon | Folake | Say what 203.0.113.24 is. If it is the old www server, put a new record for the bare name in the 4/2 window, before the April 10 wipe. | http://queensgatecaster.com still lands on the new site after April 10. |   |
| 24 | Thu 4/9, then when Robert writes | Isabella, Ben | FS audit day. Nothing changes until Robert says in writing that the listing is back. Then: set the 16 items to Visible, Ben adds them to the sitemaps, cancels the Google removals and pushes the foodservice page by hand. | Foodservice page shows up in Google again. |   |
| 25 | Fri 4/24 | Ben | One-month report: clicks against last year's monthly average, pages indexed by sitemap, 404s on old addresses. Reissue sitemaps. | Diane has it. |   |
| 26 | Fri 5/22 | Ben | Two-month report. Reissue sitemaps. | Diane has it. |   |
| 27 | After mid-May | Folake, Gary | Move miamivalleywheel.com from Gary's registrar account to ours, once the move has settled. | Listed under QCW-IT. |   |
| 28 | Keep | Folake | Leave the redirects and all verification records in place. Google asks for at least 180 days; plan on years. Parts catalogs and old POs will keep using the old links. | They are not on anyone's cleanup list. |   |

**Sheet: DNS records**

| DNS records to add or pull |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copy from the "Zone line" column. Host names are relative to the zone. Add these next to the existing TXT records; do not replace SPF or anything else. |   |   |   |   |   |   |   |   |
| A. Thu 3/19 window, 6-8 pm. Request due Wed 3/18, noon. Please add 1-4 first, then pull 5 once Ben says we are verified. |   |   |   |   |   |   |   |   |
| # | Action | Zone | Host | Type | Value | TTL | Zone line | What it is for |
| 1 | ADD | queensgatecaster.com | @ | TXT | google-site-verification=TzCc38rXfr9MKlK4yIafPvzXx8ZXFeMUOZUV4YZQYuN | 3600 | @  3600  IN  TXT  "google-site-verification=TzCc38rXfr9MKlK4yIafPvzXx8ZXFeMUOZUV4YZQYuN" | Google, our webteam account |
| 2 | ADD | queensgatecaster.com | d390e998b0f6a0ba9fa90abeb568129e | CNAME | verify.bing.com | 3600 | d390e998b0f6a0ba9fa90abeb568129e  3600  IN  CNAME  verify.bing.com. | Bing, our webteam account |
| 3 | ADD | tricountycart.com | @ | TXT | google-site-verification=aNFrjYgisOgAO1542pCp1NELWMKPnwV6BONkVBxZcXE | 3600 | @  3600  IN  TXT  "google-site-verification=aNFrjYgisOgAO1542pCp1NELWMKPnwV6BONkVBxZcXE" | Google, our webteam account |
| 4 | ADD | tricountycart.com | 32757efe6f130fd4c7728655dbfa06df | CNAME | verify.bing.com | 3600 | 32757efe6f130fd4c7728655dbfa06df  3600  IN  CNAME  verify.bing.com. | Bing, our webteam account |
| 5 | PULL | queensgatecaster.com | @ | TXT | google-site-verification=YyQxbbR7rCprw40P3rNup7RhtF4zCwbE6d\_WX8i-sWb | 3600 | @  3600  IN  TXT  "google-site-verification=YyQxbbR7rCprw40P3rNup7RhtF4zCwbE6d\_WX8i-sWb" | Riverbend's owner access to www and shop. Pull it last. If verifying hits a snag, pull it anyway; nothing of ours depends on it. |
| B. Miami Valley, today's zone at Gem City Internet. Gary phones it in Wed 3/18; live by Mon 3/23. |   |   |   |   |   |   |   |   |
| # | Action | Zone | Host | Type | Value | TTL | Zone line | What it is for |
| 6 | ADD | miamivalleywheel.com (Gem City) | @ | TXT | google-site-verification=yVxM\_P01AcQqcxm5ZMAP5q9EAuMuQgoNvjCR0GMAXX1 | default | @  IN  TXT  "google-site-verification=yVxM\_P01AcQqcxm5ZMAP5q9EAuMuQgoNvjCR0GMAXX1" | Lets us verify before the old server goes, so there is no gap |
| 7 | ADD | miamivalleywheel.com (Gem City) | 1c4439db5f78a7f70f88b82625abbfbc | CNAME | verify.bing.com | default | 1c4439db5f78a7f70f88b82625abbfbc  IN  CNAME  verify.bing.com. | Same, for Bing |
| C. Miami Valley, our new zone file. Loads Thu 3/26. Request due Wed 3/25, noon; better to add it to the file now. |   |   |   |   |   |   |   |   |
| # | Action | Zone | Host | Type | Value | TTL | Zone line | What it is for |
| 8 | ADD | miamivalleywheel.com (new zone) | @ | TXT | google-site-verification=yVxM\_P01AcQqcxm5ZMAP5q9EAuMuQgoNvjCR0GMAXX1 | 3600 | @  3600  IN  TXT  "google-site-verification=yVxM\_P01AcQqcxm5ZMAP5q9EAuMuQgoNvjCR0GMAXX1" | Same value as 6. Without it we lose the account the night the nameservers change. |
| 9 | ADD | miamivalleywheel.com (new zone) | 1c4439db5f78a7f70f88b82625abbfbc | CNAME | verify.bing.com | 3600 | 1c4439db5f78a7f70f88b82625abbfbc  3600  IN  CNAME  verify.bing.com. | Same value as 7 |
| D. Leave alone |   |   |   |   |   |   |   |   |
| # | Action | Zone | Host | Type | Value | TTL | Zone line | What it is for |
|   | KEEP | queensgatecaster.com | @ | TXT | google-site-verification=rq2NcrnkXKRB3Ud7TPXuSN2Q08fM3C0SegPE5KkgNse | 3600 | @  3600  IN  TXT  "google-site-verification=rq2NcrnkXKRB3Ud7TPXuSN2Q08fM3C0SegPE5KkgNse" | Looks like Riverbend's but is not. This is the 2019 Workspace mail record. |
|   | KEEP | queensgatecaster.com | @ | TXT | MS=ms66645767 | 3600 | @  3600  IN  TXT  "MS=ms66645767" | Microsoft account record |
|   | KEEP | all four zones | various | MX, TXT |   |   |   | Mail, SPF, DKIM and DMARC are not touched by any of this |
|   | KEEP | all | see 1-4, 8, 9 |   |   |   |   | Leave our own records in for good. Google and Bing re-check them. |
| E. Registrations |   |   |   |   |   |   |   |   |
|   | Action | Name | Account |   | Now |   | What to do | Why |
|   | RENEW | miamivalleywheel.com | MVW-GMORGAN (Gary) |   | Runs out April 30, 2026. Auto-renew off, unlocked. |   | By Fri 3/20: renew for several years, auto-renew on, lock. Move to QCW-IT after mid-May. | If it lapses, every Miami Valley redirect stops and anyone can buy the name, along with its email. |
|   | YOUR CALL | miamivalleycasters.com | MVW-GMORGAN (Gary) |   | Runs out May 19, 2026. Never used. |   | Renew only if you want to keep others off the name. | Makes no difference to search. |
| F. Question for Folake |   |   |   |   |   |   |   |   |
| queensgatecaster.com (no www) points to 203.0.113.24, and nothing in the plan changes it. Is that the old www server? If so it needs a new home before the April 10 wipe. Next chance is the 4/2 window. |   |   |   |   |   |   |   |   |
| Do shop, www.miamivalleywheel.com and miamivalleywheel.com get HTTPS certificates on Harborline's redirect service the night they switch? Google's links to them are https. Please ask William. |   |   |   |   |   |   |   |   |

**Sheet: Click-through**

| Click-through for the live accounts |   |   |   |   |
|---|---|---|---|---|
| Sign in as webteam@queensgatecaster.com each time. The codes go to Diane's phone, so she needs to be in all three sessions. |   |   |   |   |
| Step | Where | Click | Type or paste this, exactly | Done |
| Session 1: Thu 3/19, start when Folake says the four records are in (about 6:30 pm) |   |   |   |   |
| S1.1 | Google Search Console | Property list (top left) &gt; Add property &gt; Domain. Check the TXT value it shows matches record 1 in "DNS records", then Verify. | queensgatecaster.com |   |
| S1.2 | Google Search Console | Add property &gt; Domain &gt; Verify (record 3). | tricountycart.com |   |
| S1.3 | Google Search Console | Add property &gt; URL prefix, once for each address. They verify on their own because the domain is ours. | https://www.queensgatecaster.com/<br>https://shop.queensgatecaster.com/ |   |
| S1.4 | Bing Webmaster Tools | Sites &gt; Add a site &gt; choose the CNAME option &gt; Verify. Do both. Enter the bare names, so Bing offers the same CNAME host as records 2 and 4. Skip "Import from Google Search Console": it ties the Bing account to the Google one. | queensgatecaster.com<br>tricountycart.com |   |
| S1.5 | Phone or chat | Tell Folake we are verified. She pulls Riverbend's record. |   |   |
| S1.6 | Google Search Console | On the www and shop properties: Settings &gt; Users and permissions. Remove seo@riverbenddigitalagency.com if it is still listed. Check for other owners we do not know. |   |   |
| S1.7 | Google Search Console | Same screen on the domain properties: add Isabella as Full user. | ijohnson@queensgatecaster.com |   |
| S1.8 | Google Search Console | On queensgatecaster.com: Indexing &gt; Removals &gt; New request &gt; "Remove all URLs with this prefix". This clears the staging pages from results for about six months; the staging password keeps them out after that. | https://staging.queensgatecaster.com/ |   |
| Ben on his own: Fri 3/20 and Mon 3/23 (Diane only needed if it asks for a code) |   |   |   |   |
| Ben.1 | Google Search Console, Bing | Fri 3/20, after the files are up. Google: tricountycart.com &gt; Indexing &gt; Sitemaps. Bing: Sitemaps &gt; Submit sitemap. | https://www.tricountycart.com/sitemap-tricountycart.xml |   |
| Ben.2 | Google Search Console | Mon 3/23, after Gem City confirms. Add property &gt; Domain &gt; Verify (record 6). Then add the two URL-prefix properties. | miamivalleywheel.com<br>https://www.miamivalleywheel.com/<br>https://miamivalleywheel.com/ |   |
| Ben.3 | Google Search Console | Miami Valley property &gt; Indexing &gt; Removals &gt; New request. First line: this URL only. Second line: "Remove all URLs with this prefix". | https://www.miamivalleywheel.com/products/foodservice.html<br>https://www.miamivalleywheel.com/products/fs- |   |
| Ben.4 | Bing Webmaster Tools | Add site &gt; CNAME &gt; Verify (record 7). Then Block URLs: the 15 old addresses in "Hide or take down", column F. | miamivalleywheel.com |   |
| Session 2: Wed 3/25, 9 am, launch morning |   |   |   |   |
| S2.1 | Google Search Console | queensgatecaster.com (domain property) &gt; Indexing &gt; Sitemaps. Paste the index only; Google finds the other six from it. | https://www.queensgatecaster.com/sitemap-index.xml |   |
| S2.2 | Bing Webmaster Tools | queensgatecaster.com &gt; Sitemaps &gt; Submit sitemap. | https://www.queensgatecaster.com/sitemap-index.xml |   |
| S2.3 | Google Search Console | URL inspection (search bar at top) &gt; paste &gt; Test live URL &gt; should say it can be indexed &gt; Request indexing. Repeat for all ten, in order. | Addresses in "First ten" |   |
| S2.4 | Google Search Console | URL inspection &gt; Test live URL on the foodservice page. It should say noindex was found. Do not request indexing. | https://www.queensgatecaster.com/casters/foodservice-nsf/ |   |
| S2.5 | Google Search Console | Optional: shop property &gt; Settings &gt; Change of address &gt; pick the www property. If Google will not take it, skip it; the redirects do the job. | https://www.queensgatecaster.com/ |   |
| Session 3: Fri 3/27, 9 am, morning after Miami Valley moves |   |   |   |   |
| S3.1 | Any browser | Open both. Each should land on our site with no warning. | https://www.miamivalleywheel.com/<br>https://www.miamivalleywheel.com/tools/load-calculator.html |   |
| S3.2 | Google Search Console | Open the https://www.miamivalleywheel.com/ property &gt; Settings &gt; Change of address &gt; New site: pick the www property &gt; Validate &gt; Confirm move. Use the www property, not the domain one: Google moves only the exact host you pick. | https://www.queensgatecaster.com/ |   |
| S3.3 | Google Search Console | Same again from the https://miamivalleywheel.com/ property. | https://www.queensgatecaster.com/ |   |
| S3.4 | Google Search Console | If validation fails, stop and retry Mon 3/30. Most likely the nameserver change has not reached Google. |   |   |
| S3.5 | Bing Webmaster Tools | Nothing to file. Bing picks the move up from the redirects. |   |   |

**Sheet: First ten**

| The ten pages to push by hand, in order |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Picked by how many Google clicks ride on an address that changes. Google already knows pages whose address stays the same, so they do not need the push. The home page is first because everything else is found from it. |   |   |   |   |   |   |
| Order | Address to paste | Main site clicks | Old shop clicks | Miami Valley clicks | Total, 12 months | Why it is here |
| 1 | https://www.queensgatecaster.com/ | 21740 | 1630 | 5175 | 28545 | Front door for all three old sites |
| 2 | https://www.queensgatecaster.com/resources/caster-load-calculator/ | 0 | 0 | 6250 | 6250 | Miami Valley's most-visited page. Its redirect is missing from map v7 (see "Redirects to add") |
| 3 | https://www.queensgatecaster.com/casters/plate-mount/ | 2480 | 1310 | 920 | 4710 | Biggest category, new address for all three sites |
| 4 | https://www.queensgatecaster.com/wheels/polyurethane-on-iron/ | 1720 | 940 | 1050 | 3710 | Second biggest category |
| 5 | https://www.queensgatecaster.com/casters/stem-mount/ | 1240 | 880 | 760 | 2880 | Category, new address for all three |
| 6 | https://www.queensgatecaster.com/casters/heavy-duty/ | 1510 | 610 | 430 | 2550 | Category, new address for all three |
| 7 | https://www.queensgatecaster.com/casters/plate-mount/series-21/qc-21-0520-ph-s/ | 690 | 720 | 860 | 2270 | Most-clicked part page across the three sites. Includes 860 clicks from Miami Valley's MV-421-5, which names this as its main page |
| 8 | https://www.queensgatecaster.com/wheels/pallet-jack/ | 0 | 0 | 2050 | 2050 | Miami Valley's biggest wheel category |
| 9 | https://www.queensgatecaster.com/casters/heavy-duty/mv-880-8-forged/ | 0 | 0 | 1890 | 1890 | Miami Valley's top part. Only after batch MVW-0227 is released; if it is not, push /casters/leveling/ instead |
| 10 | https://www.queensgatecaster.com/services/wheel-repair/ | 0 | 0 | 1730 | 1730 | Miami Valley's repair page moves here. Its redirect is missing from map v7 too |
|   | Ten pages together | 29380 | 6090 | 21115 | 56585 |   |
| Big pages left off, and why |   |   |   |   |   |   |
|   | https://www.queensgatecaster.com/casters/foodservice-nsf/ |   |   |   |   | 3,480 Miami Valley clicks, but on Robert's NSF hold. First in line the day he clears it. |
|   | https://www.queensgatecaster.com/resources/how-to-measure-a-caster/ |   |   |   |   | 7,810 clicks, but the address does not change. Already in Google. |
|   | https://www.queensgatecaster.com/resources/caster-wheel-hardness-chart/ |   |   |   |   | 5,230 clicks, same reason. |
|   | https://www.queensgatecaster.com/resources/swivel-vs-rigid-casters/ |   |   |   |   | 2,240 clicks, same reason. |
|   | https://www.queensgatecaster.com/contact/ |   |   |   |   | 2,493 clicks, same reason. |
| Next three, if you have pushes left on Thu 3/26 |   |   |   |   |   |   |
|   | https://www.queensgatecaster.com/casters/leveling/ | 0 | 990 | 530 | 1520 |   |
|   | https://www.queensgatecaster.com/casters/heavy-duty/series-44/qc-44-0620-pi-s/ | 1180 | 0 | 0 | 1180 |   |
|   | https://www.queensgatecaster.com/resources/caster-interchange-chart/ | 0 | 0 | 980 | 980 |   |

**Sheet: Redirects to add**

| Seven Miami Valley pages missing from redirect map v7 |   |   |   |   |
|---|---|---|---|---|
| Found by checking every page in the Search Console pull against the map. As it stands these return a 404 on March 26. Together they are 10,560 of Miami Valley's 37,443 clicks (28%). Columns A-D match the map's MVW tab, so Isabella can paste them in. |   |   |   |   |
| old\_url | new\_url | code | note | Clicks, 12 months |
| https://www.miamivalleywheel.com/tools/load-calculator.html | https://www.queensgatecaster.com/resources/caster-load-calculator/ | 301 | Miami Valley's top page | 6250 |
| https://www.miamivalleywheel.com/repair.html | https://www.queensgatecaster.com/services/wheel-repair/ | 301 |   | 1730 |
| https://www.miamivalleywheel.com/tools/interchange-chart.html | https://www.queensgatecaster.com/resources/caster-interchange-chart/ | 301 |   | 980 |
| https://www.miamivalleywheel.com/tools/stem-size-guide.html | https://www.queensgatecaster.com/resources/stem-size-guide/ | 301 |   | 620 |
| https://www.miamivalleywheel.com/custom-wheels.html | https://www.queensgatecaster.com/services/custom-wheels/ | 301 |   | 410 |
| https://www.miamivalleywheel.com/dayton-will-call.html | https://www.queensgatecaster.com/locations/dayton-oh/ | 301 | Dayton branch and will call | 330 |
| https://www.miamivalleywheel.com/faq.html | https://www.queensgatecaster.com/resources/caster-faq/ | 301 | Closest match; check the answers carry over | 240 |
| Total |   |   |   | 10560 |
| Every other page in the pull, on all three old sites, is on the map or keeps its address. All 1,075 rows in v7 land on a live page. |   |   |   |   |
| That check only covers pages that got at least one search showing in 12 months. Gary should say if any other Miami Valley page or PDF is in use. |   |   |   |   |

**Sheet: Hide or take down**

| Pages and files for Isabella to change in Harborline |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hidden adds noindex; the page still opens from its link. None of these may be blocked in robots.txt, because a blocked page's noindex is never read. FS rows first, and before the batch release. |   |   |   |   |   |   |
| # | Why | Address | Change | By | Old Miami Valley address (keeps working, forwards here) | Clicks, 12 months |
| 1 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/foodservice.html | 3480 |
| 2 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-3-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-310-3-poly.html | 197 |
| 3 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-4-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-310-4-poly.html | 171 |
| 4 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-5-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-310-5-poly.html | 277 |
| 5 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-312-4-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-312-4-poly.html | 308 |
| 6 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-312-5-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-312-5-poly.html | 187 |
| 7 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-315-5-resin/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-315-5-resin.html | 228 |
| 8 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-315-6-resin/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-315-6-resin.html | 271 |
| 9 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-320-4-rubber/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-320-4-rubber.html | 284 |
| 10 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-320-5-rubber/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-320-5-rubber.html | 268 |
| 11 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-322-5-rubber/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-322-5-rubber.html | 169 |
| 12 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-330-5-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-330-5-poly.html | 232 |
| 13 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-330-6-poly/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-330-6-poly.html | 77 |
| 14 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-340-4-resin/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-340-4-resin.html | 279 |
| 15 | FS hold | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-340-5-resin/ | Set to Hidden on the page itself | Fri 3/20 | https://www.miamivalleywheel.com/products/fs-340-5-resin.html | 42 |
| 16 | FS hold | https://www.queensgatecaster.com/files/foodservice-fs-series-brochure.pdf | Set file to Hidden | Fri 3/20 |   | 0 |
| 17 | Confidential PDF | https://www.queensgatecaster.com/files/2026-distributor-net-price-list.pdf | Take the file down (Hidden only keeps it out of search) | Mon 3/23, Diane to OK |   | 0 |
| 18 | Confidential PDF | https://www.queensgatecaster.com/files/mvw-dealer-discount-schedule.pdf | Take the file down (Hidden only keeps it out of search) | Mon 3/23, Diane to OK |   | 0 |
| 19 | Test or copy page | https://www.queensgatecaster.com/casters/plate-mount/copy-of-series-21/ | Unpublish | Mon 3/23 |   | 0 |
| 20 | Test or copy page | https://www.queensgatecaster.com/resources/template-test-do-not-publish/ | Unpublish | Mon 3/23 |   | 0 |
| 21 | Town page | https://www.queensgatecaster.com/locations/batavia-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 22 | Town page | https://www.queensgatecaster.com/locations/batesville-in/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 23 | Town page | https://www.queensgatecaster.com/locations/beavercreek-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 24 | Town page | https://www.queensgatecaster.com/locations/blue-ash-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 25 | Town page | https://www.queensgatecaster.com/locations/centerville-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 4 |
| 26 | Town page | https://www.queensgatecaster.com/locations/chillicothe-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 0 |
| 27 | Town page | https://www.queensgatecaster.com/locations/circleville-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 28 | Town page | https://www.queensgatecaster.com/locations/columbus-in/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 4 |
| 29 | Town page | https://www.queensgatecaster.com/locations/covington-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 30 | Town page | https://www.queensgatecaster.com/locations/delaware-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 31 | Town page | https://www.queensgatecaster.com/locations/dublin-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 0 |
| 32 | Town page | https://www.queensgatecaster.com/locations/erlanger-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 4 |
| 33 | Town page | https://www.queensgatecaster.com/locations/fairborn-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 34 | Town page | https://www.queensgatecaster.com/locations/fairfield-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 6 |
| 35 | Town page | https://www.queensgatecaster.com/locations/frankfort-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 6 |
| 36 | Town page | https://www.queensgatecaster.com/locations/franklin-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 37 | Town page | https://www.queensgatecaster.com/locations/georgetown-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 38 | Town page | https://www.queensgatecaster.com/locations/greensburg-in/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 0 |
| 39 | Town page | https://www.queensgatecaster.com/locations/grove-city-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 40 | Town page | https://www.queensgatecaster.com/locations/hamilton-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 41 | Town page | https://www.queensgatecaster.com/locations/harrison-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 0 |
| 42 | Town page | https://www.queensgatecaster.com/locations/hebron-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 6 |
| 43 | Town page | https://www.queensgatecaster.com/locations/hillsboro-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 44 | Town page | https://www.queensgatecaster.com/locations/independence-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 45 | Town page | https://www.queensgatecaster.com/locations/kettering-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 6 |
| 46 | Town page | https://www.queensgatecaster.com/locations/lancaster-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 0 |
| 47 | Town page | https://www.queensgatecaster.com/locations/lawrenceburg-in/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 4 |
| 48 | Town page | https://www.queensgatecaster.com/locations/lebanon-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 49 | Town page | https://www.queensgatecaster.com/locations/lexington-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 50 | Town page | https://www.queensgatecaster.com/locations/lima-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 51 | Town page | https://www.queensgatecaster.com/locations/loveland-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 6 |
| 52 | Town page | https://www.queensgatecaster.com/locations/madison-in/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 53 | Town page | https://www.queensgatecaster.com/locations/mansfield-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 3 |
| 54 | Town page | https://www.queensgatecaster.com/locations/marysville-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 55 | Town page | https://www.queensgatecaster.com/locations/mason-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 2 |
| 56 | Town page | https://www.queensgatecaster.com/locations/maysville-ky/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 1 |
| 57 | Town page | https://www.queensgatecaster.com/locations/middletown-oh/ | Set to Hidden (bulk edit) | Mon 3/23, Diane to OK |   | 4 |

… (21 more rows in the original file)

**Sheet: Robots choices**

| What was kept from Harborline's starter robots.txt |   |   |   |
|---|---|---|---|
| The finished files are in the zip, one per address. |   |   |   |
| Address | Line | Decision | Why |
| www.queensgatecaster.com | Crawl-delay: 5 (and 10 for Bing) | Dropped | Google ignores it. The Bing group held only this line, and a crawler with its own group skips the general one, so Bing would have had no other rules. |
| www.queensgatecaster.com | Disallow: /cart/ /checkout/ /account/ /search/ /compare/ | Kept | Nothing there for searchers, and it saves requests. |
| www.queensgatecaster.com | Disallow: /api/ | Narrowed | Now only /api/cart/ and /api/account/. The spec tables and price breaks load from /api/catalog/; blocked, Google would see part pages without specs. |
| www.queensgatecaster.com | Disallow: /assets/ | Dropped | Google and Bing need the styles and scripts to see the page as a visitor does. |
| www.queensgatecaster.com | Disallow: /tag/ and /author/ | Dropped | Already noindex, which only works if the page can be read. 21 of the tag pages showed up in Google in the past year and need to drop out. |
| www.queensgatecaster.com | Disallow: /\*? | Replaced | It would block the 22 filter landing pages and every old /catalog/...cfm?... address, which carry the old catalog's redirects. Now blocks only sort, per\_page, view, load and brake, as Folake asked. All 236 filter combinations in the export are covered. |
| www.queensgatecaster.com | Allow: /catalog/list.cfm and item.cfm | Added | Old category addresses end in &amp;view=all and would otherwise be caught by the view rule. |
| www.queensgatecaster.com | Googlebot group | Dropped | With its own group, Googlebot would have skipped every filter rule in the general one. |
| www.queensgatecaster.com | Sitemap: https://queensgatecaster.com/sitemap.xml | Replaced | Wrong address (no www) and it pointed to the automatic sitemap, which lists filters, options and unreleased imports and cannot be edited. Now points to our index. |
| shop.queensgatecaster.com | Disallow: / (cutover plan, section 5) | Not used | Blocking stops Google from seeing the redirects, so the old rankings would not pass to the new pages and old addresses could linger without a description. Open is the faster way out. Old filter addresses get a quick 404 and no longer touch a database. |
| www.miamivalleywheel.com | Disallow: / (cutover plan, section 5) | Not used | Same, and Google's Change of Address check needs to follow the redirects. |
| www.tricountycart.com | WordPress rules | Kept | Only the Sitemap line changes. The automatic WordPress sitemap does not know our nine shared casters belong to queensgatecaster.com. |
| staging.queensgatecaster.com | Disallow: / | Replaced | Staging got into Google anyway, about 210 pages. The block stops Google from returning to find out it should drop them. The password does that job. |
| portal.queensgatecaster.com | Disallow: / | No change | Run by the vendor. |

**Sheet: URLs www**

| Every address in the main site export (2,058) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Filter on any column. "Reason group" matches the counts on "Start here". |   |   |   |   |   |   |   |   |   |   |
| Address | In or out | Reason group | Why | Change needed | Sitemap file | Content date | Page type | Status | Robots setting on 3/13 | Clicks, 12 months |
| https://www.queensgatecaster.com/locations/cincinnati-oh/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2026-02-12 | location | 200 | index,follow | 1615 |
| https://www.queensgatecaster.com/locations/columbus-oh/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2025-12-03 | location | 200 | index,follow | 465 |
| https://www.queensgatecaster.com/locations/dayton-oh/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2026-02-12 | location | 200 | index,follow | 1020 |
| https://www.queensgatecaster.com/locations/florence-ky/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2025-11-18 | location | 200 | index,follow | 540 |
| https://www.queensgatecaster.com/locations/indianapolis-in/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2025-12-09 | location | 200 | index,follow | 388 |
| https://www.queensgatecaster.com/locations/louisville-ky/ | In | Branch or route page | Original content about a branch or delivery route we actually run. | None | sitemap-pages.xml | 2025-10-21 | location | 200 | index,follow | 412 |
| https://www.queensgatecaster.com/accessories/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-24 | category | 200 | index,follow | 165 |
| https://www.queensgatecaster.com/accessories/axles-bushings/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-18 | category | 200 | index,follow | 375 |
| https://www.queensgatecaster.com/accessories/bearings/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-23 | category | 200 | index,follow | 577 |
| https://www.queensgatecaster.com/accessories/brakes/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-20 | category | 200 | index,follow | 272 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-19 | category | 200 | index,follow | 408 |
| https://www.queensgatecaster.com/accessories/stem-sockets/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-23 | category | 200 | index,follow | 197 |
| https://www.queensgatecaster.com/accessories/swivel-locks/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-03-12 | category | 200 | index,follow | 400 |
| https://www.queensgatecaster.com/accessories/toe-guards/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-02 | category | 200 | index,follow | 530 |
| https://www.queensgatecaster.com/carts/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-23 | category | 200 | index,follow | 524 |
| https://www.queensgatecaster.com/carts/dollies/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-09 | category | 200 | index,follow | 247 |
| https://www.queensgatecaster.com/carts/drum-dollies/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-16 | category | 200 | index,follow | 269 |
| https://www.queensgatecaster.com/carts/platform-trucks/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-09 | category | 200 | index,follow | 295 |
| https://www.queensgatecaster.com/carts/tri-county/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-16 | category | 200 | index,follow | 0 |
| https://www.queensgatecaster.com/carts/utility-carts/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-17 | category | 200 | index,follow | 328 |
| https://www.queensgatecaster.com/casters/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-30 | category | 200 | index,follow | 324 |
| https://www.queensgatecaster.com/casters/container/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-03-12 | category | 200 | index,follow | 208 |
| https://www.queensgatecaster.com/casters/heavy-duty/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-02 | category | 200 | index,follow | 2550 |
| https://www.queensgatecaster.com/casters/high-temperature/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-23 | category | 200 | index,follow | 521 |
| https://www.queensgatecaster.com/casters/hollow-kingpin/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-03 | category | 200 | index,follow | 434 |
| https://www.queensgatecaster.com/casters/hospital-quiet/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-16 | category | 200 | index,follow | 402 |
| https://www.queensgatecaster.com/casters/kingpinless/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-02 | category | 200 | index,follow | 325 |
| https://www.queensgatecaster.com/casters/leveling/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-06 | category | 200 | index,follow | 1520 |
| https://www.queensgatecaster.com/casters/light-duty/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-09 | category | 200 | index,follow | 297 |
| https://www.queensgatecaster.com/casters/low-profile/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-28 | category | 200 | index,follow | 363 |
| https://www.queensgatecaster.com/casters/medium-duty/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-25 | category | 200 | index,follow | 107 |
| https://www.queensgatecaster.com/casters/plate-mount/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-06 | category | 200 | index,follow | 4710 |
| https://www.queensgatecaster.com/casters/pneumatic/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-23 | category | 200 | index,follow | 423 |
| https://www.queensgatecaster.com/casters/shock-absorbing/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-11-24 | category | 200 | index,follow | 320 |
| https://www.queensgatecaster.com/casters/stainless-steel/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-16 | category | 200 | index,follow | 300 |
| https://www.queensgatecaster.com/casters/stem-mount/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-26 | category | 200 | index,follow | 2880 |
| https://www.queensgatecaster.com/casters/twin-wheel/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-10 | category | 200 | index,follow | 129 |
| https://www.queensgatecaster.com/casters/v-groove/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-13 | category | 200 | index,follow | 317 |
| https://www.queensgatecaster.com/locations/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-12 | category | 200 | index,follow | 0 |
| https://www.queensgatecaster.com/resources/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-26 | category | 200 | index,follow | 0 |
| https://www.queensgatecaster.com/wheels/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-10 | category | 200 | index,follow | 612 |
| https://www.queensgatecaster.com/wheels/cast-iron/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-13 | category | 200 | index,follow | 433 |
| https://www.queensgatecaster.com/wheels/flanged/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-23 | category | 200 | index,follow | 362 |
| https://www.queensgatecaster.com/wheels/forged-steel/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-25 | category | 200 | index,follow | 557 |
| https://www.queensgatecaster.com/wheels/hard-rubber/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-12 | category | 200 | index,follow | 541 |
| https://www.queensgatecaster.com/wheels/mold-on-rubber/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-20 | category | 200 | index,follow | 456 |
| https://www.queensgatecaster.com/wheels/nylon/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-12-10 | category | 200 | index,follow | 169 |
| https://www.queensgatecaster.com/wheels/pallet-jack/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-23 | category | 200 | index,follow | 2050 |
| https://www.queensgatecaster.com/wheels/phenolic/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-19 | category | 200 | index,follow | 461 |
| https://www.queensgatecaster.com/wheels/pneumatic/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-28 | category | 200 | index,follow | 530 |
| https://www.queensgatecaster.com/wheels/polyolefin/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-15 | category | 200 | index,follow | 308 |
| https://www.queensgatecaster.com/wheels/polyurethane-on-iron/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-11-27 | category | 200 | index,follow | 3710 |
| https://www.queensgatecaster.com/wheels/solid-polyurethane/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-01-13 | category | 200 | index,follow | 440 |
| https://www.queensgatecaster.com/wheels/thermoplastic-rubber/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2026-02-23 | category | 200 | index,follow | 522 |
| https://www.queensgatecaster.com/wheels/v-groove/ | In | Category | Live category page, its own main address. | None | sitemap-catalog.xml | 2025-11-26 | category | 200 | index,follow | 554 |
| https://www.queensgatecaster.com/casters/?mount=hollow-kingpin&amp;wheel=thermoplastic-rubber | In | Filter landing page | Merchandised wheel/mount page with its own title, intro and main address. | None | sitemap-catalog.xml | 2026-01-16 | filter-landing | 200 | index,follow | 0 |
| https://www.queensgatecaster.com/casters/?mount=plate&amp;wheel=forged-steel | In | Filter landing page | Merchandised wheel/mount page with its own title, intro and main address. | None | sitemap-catalog.xml | 2026-01-23 | filter-landing | 200 | index,follow | 0 |

… (2,001 more rows in the original file)

**Sheet: URLs Tri-County**

| Every address in the Tri-County export (126) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Filter on any column. "Reason group" matches the counts on "Start here". |   |   |   |   |   |   |   |   |   |
| Address | In or out | Reason group | Why | Change needed | Sitemap file | Content date | Page type | Status | Robots setting on 3/13 |
| https://www.tricountycart.com/custom-carts/tc-cu100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-12-04 | product | 200 | index,follow |
| https://www.tricountycart.com/custom-carts/tc-cu105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2026-01-16 | product | 200 | index,follow |
| https://www.tricountycart.com/custom-carts/tc-cu110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-09-04 | product | 200 | index,follow |
| https://www.tricountycart.com/custom-carts/tc-cu115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-08-19 | product | 200 | index,follow |
| https://www.tricountycart.com/custom-carts/tc-cu120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-05-19 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-05-30 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-12-08 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-05-07 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-05-19 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-12-19 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy125/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-03-10 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy130/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-03-04 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy135/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-07-19 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy140/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-09-10 | product | 200 | index,follow |
| https://www.tricountycart.com/cylinder-carts/tc-cy145/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-12-07 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-04-08 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2019-08-06 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-06-27 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-04-30 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-08-26 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh125/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-08-23 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh130/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2023-06-07 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh135/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-12-31 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh140/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-10-13 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh145/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-02-24 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh150/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-08-25 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh155/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-09-09 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh160/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2023-01-09 | product | 200 | index,follow |
| https://www.tricountycart.com/shelf-trucks/tc-sh165/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-12-18 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-11-29 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-01-17 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-08-14 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-08-26 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2023-11-21 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st125/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-11-04 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st130/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-10-02 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st135/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2023-12-08 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st140/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-08-22 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st145/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-06-15 | product | 200 | index,follow |
| https://www.tricountycart.com/stainless-carts/tc-st150/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-05-18 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-07-20 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-01-13 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-01-03 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2019-12-20 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-11-28 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti125/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-07-25 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti130/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-01-13 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti135/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-01-31 | product | 200 | index,follow |
| https://www.tricountycart.com/tilt-trucks/tc-ti140/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2019-09-03 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut100/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-10-22 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut105/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2025-11-24 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut110/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2026-01-23 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut115/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2023-01-13 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut120/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2021-02-02 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut125/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2024-08-23 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut130/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2022-04-19 | product | 200 | index,follow |
| https://www.tricountycart.com/utility-carts/tc-ut135/ | In | Cart | Live page, its own main address. | None | sitemap-tricountycart.xml | 2020-11-17 | product | 200 | index,follow |

… (69 more rows in the original file)
