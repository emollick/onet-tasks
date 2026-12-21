# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Board\_One\_Page.pdf

[Open the file](output/Board_One_Page.pdf) · PDF, 19 KB

```
The new website
For the board of trustees, June 23, 2026
We ask the board to approve up to $62,500 over the first twelve months to replace our
website, and the yearly costs after that: $10,522 in the second year, rising to $11,566 in the
fifth. Five years come to $106,647.
Both are inside the limits you set in resolution 2026-11: $75,000 the first year and $21,000 in
any later year.
Why now
On February 9, with 9,310 meters out, many members could not reach our outage page. The website runs
on one machine at headquarters, and the crowd swamped it. Then our internet line failed for 47 minutes
and the site vanished. The machine’s warranty ends November 30.
What members will get
An outage page that stays up, even with three times February’s crowd, and even if headquarters loses
power or internet. It always says how old its information is.
Storm warnings on every page in under two minutes, posted from the dispatcher’s phone.
Sign-in and bill pay that work on iPhones. Most sign-in complaints come from Apple phones, tablets
and computers. We are fixing this one now, at no cost.
The same web addresses, so the codes printed on bills and door hangers keep working.
What it costs
Who we would hire
For what
Once
Each year
Larkfield Hosting, Spokane
Rebuild and run the website, off site
$38,500
$8,040
Rattlesnake Creek, Missoula
A separate outage page and storm warnings
$13,800
$1,980
Northgate Registry
Keep our web address working in an outage
$180
First twelve months: $62,500
$52,300
$10,200
Larkfield’s yearly price rises 4% a year. Rattlesnake Creek’s is fixed for five years.
Why this one
Four firms made offers. None did all we need as written. This is the only one we could fix within your limits
and have ready by October 15, when storm season starts.
MemberSite looked cheapest at $36,260. Its quote counted members, but it bills by meter. Made ready
for storms, it costs $62,149 the first year and more than $25,000 every year after. Ready December 7.
Rattlesnake Creek’s full website is the fastest, but costs $103,596 the first year and misses the date.
Palouse & Pine would cost $99,560 the first year and be ready December 9.
What waits, and when it happens
No repair trucks on the map and no text alerts for now. With your approval we sign on July 8. The outage
page opens September 2 and the website September 23. If we wait for the August meeting, the website
would not be ready until late November.
• 
• 
• 
• 
• 
• 
•
```

## Website\_Recommendation\_Report.docx

[Open the file](output/Website_Recommendation_Report.docx) · Word document, 465 KB

Recommendation to the website steering group. June 15, 2026, for the board meeting of June 23.

#### 1. The recommendation

**Keep WordPress, but have Larkfield run it, outside our building. Put the outage page and storm warnings on a small separate site built by Rattlesnake Creek. Open the CedarLedger account as a full page instead of inside a frame. Move our address book (DNS) out of headquarters.**

This costs **\$62,500 in the first twelve months**, which leaves \$12,500 under the cap, and \$10,522 in the second year, rising to \$11,566 in the fifth. The outage page can be live **September 2** and the website **September 23**, 22 days before the October 15 deadline.

None of the four proposals meets the must-haves as quoted. This is the only one that can be repaired to meet all eleven inside the money and the date. Rattlesnake Creek's website scored slightly higher on quality, 83 to 81, but repaired it costs \$103,596 in the first year and arrives October 21. We are buying the part of their proposal that matters most on a storm night.

Table 1. What we would order

| **From**           | **What**                                                                                     | **One time** | **A year**   |
|--------------------|----------------------------------------------------------------------------------------------|--------------|--------------|
| Larkfield          | New WordPress theme, every page and document moved, training. Plus plan with managed updates | \$38,500     | \$8,040      |
| Rattlesnake Creek  | Storm page and warning console (section 6 of their estimate, option 6b)                      | \$13,800     | \$1,980      |
| Northgate Registry | Hosting for our address book (DNS)                                                           |              | \$180        |
| CedarLedger        | Account opened as a full page (Hosted Page)                                                  |              | \$0          |
| **Total**          | **First twelve months: \$62,500**                                                            | **\$52,300** | **\$10,200** |

Table 2. What we need from each person

| **Who**        | **What**                                                                                                                                        | **By**  |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Board          | Approve up to \$62,500 for the first twelve months. Waiting until August 25 means a November launch at best, and Larkfield's price ends July 31 | June 23 |
| Hassan         | Contract review from June 24. In the same days, say yes or no to one IT-07 exception, for the warning console (section 7). Sign it by August 19 | July 8  |
| Samuel, Josiah | Replace the framed account on today's site with links. It is free, needs no contract, and fixes most sign-in trouble this month (section 5)     | June 26 |
| Ravi           | Move the address book to Northgate (section 6)                                                                                                  | July 21 |
| Jason          | Write six ready-made warnings for the console, and name the people who may post                                                                 | Aug 12  |

**Two sentences for Mark:** “MemberSite looked cheapest because its quote counted members instead of meters; priced properly and made ready for a storm, it costs about the same the first year and breaks the board's cap every year after. It also could not be running until December 7, seven weeks into storm season.”

#### 2. How the pieces fit together

Figure 1. The recommended design

(picture: Diagram. Members reach three separate places directly: the CedarLedger account, the Larkfield website and the Rattlesnake Creek storm page. Headquarters sends a stripped outage file out to the storm page every 30 seconds. The dispatcher posts warnings to the storm page from a phone. Editors sign in through ADFS at headquarters and publish to the website. Northgate DNS directs members to all three.)

Table 3. What each piece depends on

| **Piece**          | **Run by**                          | **Depends on**                                   | **If headquarters goes dark**                      | **If the piece itself fails**                           |
|--------------------|-------------------------------------|--------------------------------------------------|----------------------------------------------------|---------------------------------------------------------|
| Storm page         | Rattlesnake Creek, on Fernhill Edge | Northgate DNS. SRV-XFER02 for new figures        | Stays up with the last good figures and their time | Website stays up. Warnings stop, so post on Facebook    |
| SRV-XFER02 program | Us                                  | HQ power and internet, Gridwarden, feed key      | Stops. Starts again by itself                      | Storm page keeps last figures. Alarm after five minutes |
| Warning console    | Rattlesnake Creek                   | Northgate DNS, the dispatcher's own phone signal | Works                                              | Rattlesnake Creek support, day and night                |
| Website            | Larkfield                           | Northgate DNS                                    | Stays up                                           | Storm page still works at its own address               |
| Editors' sign-in   | Us (ADFS)                           | HQ power and internet                            | No new sign-ins. Editing waits                     | Same                                                    |
| Pay and account    | CedarLedger                         | Nothing of ours except the link                  | Works                                              | Phone Member Services                                   |
| Address book (DNS) | Northgate                           | Nothing of ours                                  | Works                                              | Everything above is hard to reach                       |

#### 3. The outage page

##### How big the crowd really was

The web server log shows at most 702 outage pages a minute. That number is wrong for planning. The server was already failing by 6:13 pm and the firewall was turning people away from 6:57 pm, so the log only counts those who got in. The firewall saw **1,438 different addresses trying at 8:08 pm**. Each address asked for 1.07 outage pages when all was well, so the crowd wanted about 1,545 a minute. Three times that is **4,634 pages a minute**, more than twice what the log suggests.

OutageBoard, the plugin in Larkfield's quote, builds every view fresh and tops out at 450 pages a minute (750 on the larger plan). It also calls our outage feed once per view, and the feed allows 30 calls a minute. We drop it. The storm page is a stored file, and Fernhill puts no limit on requests.

##### Settings to build from

Order option **6b (push)** from section 6 of Estimate 2026-037, on its own. Option 6a (pull) would hold our feed key outside and call in from changing addresses. IT-07 sections 4.2 and 4.3 forbid both.

Table 4. Outage page settings

| **Setting**             | **Value**                                                                                                                                                                                  |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Where the program runs  | SRV-XFER02, under its own account with no other rights. Add this machine to the Gridwarden feed list. Add no outside address                                                               |
| What it calls           | GET https://oms-api.garnetrangeelectric.coop/v4/incidents, header X-GW-Key, gzip. Key readable by that account only. Never save the raw reply to disk                                      |
| How often               | Every **30 seconds** (quoted: 120). On 503, wait 10 seconds and try once more. On 401 or 403, raise an alarm                                                                               |
| Check before sending    | Number of incidents and total meters match the feed's own totals. If not, send nothing                                                                                                     |
| Sending                 | Outbound HTTPS from SRV-XFER02 to one Fernhill address. The upload token may write this one file and nothing else                                                                          |
| Held at the edge        | **15 seconds** (quoted: 60). s-maxage=15                                                                                                                                                   |
| Old copy while fetching | **Off** (quoted: 300 seconds). stale-while-revalidate=0                                                                                                                                    |
| If no new file comes    | Keep serving the last one, with no time limit                                                                                                                                              |
| An open page asks again | Every 60 seconds, and at once when a phone wakes up                                                                                                                                        |
| Time shown              | generated_at from the feed: “Figures from 8:06 pm.” Compared with the server's clock, not the phone's                                                                                      |
| Older than five minutes | Page says: “We can't reach our outage system right now. This is the last good information, from 8:06 pm. Crews are still working.”                                                         |
| Alarm                   | No new file for five minutes: text and phone call to IT on call                                                                                                                            |
| Page contents           | Total out, time, and a list by area in the page itself, so it works without the map or scripts. Map loads when tapped. Under 60 KB. Phone number and a link to report an outage at the top |

Figure 2. Oldest an outage figure can be, in seconds, when every step just misses

(picture: Bar chart. As quoted the steps add to 670 seconds, past the 300 second limit. With our settings they add to 235 seconds.)

As quoted, a figure could be 11 minutes old, and most of that is one setting, the old copy served while a new one is fetched. Ours come to **3 minutes 55 seconds at worst**. Two readings in a row can fail and the page is still inside five minutes. Rattlesnake Creek changes these at no charge.

##### What leaves the building

The feed sends every affected member's account number, address, phone number and critical care flag, with no way to switch them off. The February 9 sample holds 9,310 of these records, 101 of them critical care. Rattlesnake Creek says it can drop fields once it has the feed. **That is too late. The program on SRV-XFER02 must build the file from a list of what to keep,** so nothing else ever goes out.

- **Keep:** snapshot time, totals, area, start time, estimated restoration (or “No estimate yet”), meters out.

- **Keep, but tidy:** cause, only if it is wind, tree, pole, conductor or unknown. Status, as Reported, Crew assigned, Crew on the way or Crew on site. Position, rounded to two decimals (about half a mile).

- **Drop:** all of customers, all of crew, incident number, feeder, device.

- **Small outages:** under five meters, give no position. Count them in the area list only. In the sample 38 of 143 incidents were a single meter, which would point at one home.

We ran this on the 8:06 pm sample. The file went from 1,177 KB to 21 KB, or 2 KB compressed.

#### 4. Storm warnings

Warnings do not go through WordPress. Its notice bar clears every stored page at once, and the servers must then rebuild them while the crowd waits. Instead the dispatcher uses the storm page's console, and every page reads one tiny file.

Table 5. Warning settings

| **Setting**       | **Value**                                                                                                                                                                                                                                            |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Who               | Named accounts: six dispatchers, Jason and one IT administrator. Eight of the twelve allowed. No shared accounts                                                                                                                                     |
| Sign-in           | Passkey on the person's own phone, with an authenticator code as the spare. One sign-in lasts a 12-hour shift. **Not** staff sign-in (SAML, \$1,500 a year): ADFS is in the server room and would have been unreachable for 47 minutes on February 9 |
| Posting           | Open the console, tap a ready-made warning, tap Post. Large buttons, for gloves. Free typing is there but not needed                                                                                                                                 |
| On the website    | The 2 KB script goes in the WordPress theme, served from our own site. It reads the warning file when a page opens and every 60 seconds after that. If it gets no answer in three seconds, it shows nothing and the page carries on                  |
| On the storm page | Written into the page itself, so it shows without scripts                                                                                                                                                                                            |
| Allow-list        | The storm page lets only https://www.garnetrangeelectric.coop read the warning file from another site (CORS). The website's own security policy allows that one address                                                                              |
| Where it shows    | A bar fixed to the bottom of the screen, so the page does not jump. Announced to screen readers. Shows the time it was posted                                                                                                                        |
| Ending            | Comes down by itself after 12 hours unless renewed. Two taps to remove sooner                                                                                                                                                                        |
| How long it takes | 10 seconds to save + 30 held at the edge + 60 until an open page looks = **1 minute 40 seconds at worst**. The limit is three minutes                                                                                                                |

The bar cannot appear on CedarLedger's own pages, so it must be on our /pay/ page, which is the way in.

#### 5. Account sign-in

Today the account sits in a frame on our page. CedarLedger remembers a signed-in member with a cookie, and Safari blocks cookies from a site framed inside another. The cookie never arrives, so the member is sent back to sign in, round and round. Of 37 sign-in tickets since January, **34 came from iPhones, iPads and Macs**, and 2 more from private windows in Chrome. Safari is more than half of our visits. Clearing cookies, the advice in the CedarLedger guide, cannot help. How Safari behaves is general knowledge, not from the papers, but the tickets fit it, and swapping the links in June will prove it at no cost.

Three of the four proposals keep the frame or do not mention the account, and Tallgrass builds its product around it. The fix is CedarLedger's **Hosted Page**, which we can switch to at any time at no charge.

Table 6. Account settings

| **Setting**                 | **Value**                                                                                                                                                                                                                          |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| /pay/ (on every paper bill) | Stays as our page. Two buttons: **Pay now, no sign-in** to https://garnetrange.cedarledger.app/pay and **Sign in** to /signin. Both end with ?from= and our page, https://www.garnetrangeelectric.coop/pay/, to bring members back |
| /my-account/                | Links to /signin, /autopay, /usage and /paperless the same way                                                                                                                                                                     |
| How they open               | Same tab, full page. No frame anywhere on our site                                                                                                                                                                                 |
| Wording by the buttons      | “You will go to garnetrange.cedarledger.app, our billing partner.” Members are right to be wary of a new address                                                                                                                   |
| Afterwards                  | Ask CedarLedger to take our pages off its frame-ancestors list                                                                                                                                                                     |
| Test before launch          | iPhone, iPad and Mac Safari, Android Chrome, Samsung Internet, Edge, Firefox, a private window, and the Facebook app. Sign in, pay, change autopay                                                                                 |
| Card rules                  | With the Hosted Page our site has no part in the payment page                                                                                                                                                                      |

CedarLedger will put the account at our own address for \$350 and \$1,200 a year. It fits the caps but is not needed for the fix, so we leave it out.

#### 6. The address book (DNS)

Both of our name servers are in the headquarters server room, on the same circuit. The circuit dropped at 8:11 pm on February 9. Phones forget an address after five minutes, and at 8:17 the calls began: 19 tickets, all saying the server could not be found. **A website hosted anywhere in the world would have vanished the same way.** Every option needs this fixed. Northgate, where the name is registered, hosts DNS for \$180 a year.

- **July 21:** copy every record, compare the two line by line, then change the name servers at the registrar. Keep the old ones answering, unchanged, until August 4.

- **September 2:** outage points to the storm page. The 2021 magnets then land straight on it.

- **September 23:** the bare name and www take Larkfield's two IPv4 addresses and one IPv6 address, as plain A and AAAA records. pay, vote and careers follow www.

- **Mail:** copy MX, SPF, DKIM and DMARC as they are. Test mail in and out the same day.

- **Inside the building:** keep ns1 and ns2 for staff machines, so dispatch can still find Gridwarden when the circuit is down.

The full record list, now and after, is in the workbook. **Hassan:** scada-hist has a public address, and the zone file asks whether it should. Please decide before the copy on July 21.

#### 7. Security and IT-07

Hassan asked what is different from 2023. Then, WordPress ran in our server room with 41 plugins, and someone came in through an upload plugin. Now:

- **It is not in our building.** A break-in at Larkfield reaches no co-op network, no feed key and no member accounts.

- **The ways in are gone.** Both upload plugins and the file manager are removed. 11 plugins, down from 41. Uploads are limited to images and PDFs. Nobody on our side can add a plugin.

- **No local passwords.** Editors sign in through ADFS only, which needs the Plus plan. Send Larkfield the ADFS settings as a file.

- **Someone else patches it.** Critical fixes within 24 hours, the rest weekly. Backups are kept 90 days.

Table 7. IT-07, section by section

| **Section**                    | **How we meet it**                                                                                                                                     |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1 Staff single sign-on       | Met on the website through ADFS. **Exception needed** for the warning console                                                                          |
| 4.2 No connection in           | Met. SRV-XFER02 only calls out. Larkfield gets no address on any list                                                                                  |
| 4.3 Keys stay on our equipment | Met. The Gridwarden key stays on SRV-XFER02. Change it on October 7, after the old server is off the feed list. Every caller loses the old key at once |
| 4.4 Written exceptions         | One, below                                                                                                                                             |

**Exception for Hassan to sign by August 19.** System: storm page warning console. Reason: M3 needs warnings when headquarters is dark, and staff sign-in cannot work then. Accounts: the eight people in Table 5. Second factor: passkey, or authenticator code. Limits: the console can post and remove warnings and nothing else, keeps a record of who posted what, and Hassan can remove anyone. Remove leavers the same day. First review December 1, then every 90 days.

We need Hassan's answer before July 8, because the storm page order depends on it. If he says no, none of the four options can meet M3 with anything priced in the papers.

#### 8. Why not the others

Table 8. Must-haves, as quoted and after repair. A Larkfield, B Tallgrass, C Rattlesnake Creek, D Palouse & Pine

|                        | **A quoted** | **A repaired** | **B quoted** | **B repaired** | **C quoted** | **C repaired** | **D quoted** | **D repaired** |
|------------------------|--------------|----------------|--------------|----------------|--------------|----------------|--------------|----------------|
| M1 Storm load, HQ dark | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          |
| M2 Five minutes        | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          |
| M3 Warnings            | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          |
| M4 Phone speed         | Misses       | Meets          | Misses       | Misses         | Meets        | Meets          | Misses       | Misses         |
| M5 Sign in, pay        | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          |
| M6 Accessibility       | Misses       | Meets          | Misses       | Not shown      | Not shown    | Not shown      | Not shown    | Not shown      |
| M7 Publishing          | Meets        | Meets          | Meets        | Meets          | Meets        | Meets          | Not shown    | Not shown      |
| M8 Old addresses       | Meets        | Meets          | Misses       | Meets          | Misses       | Meets          | Not shown    | Meets          |
| M9 Money               | Meets        | Meets          | Misses       | Misses         | Meets        | Misses         | Misses       | Misses         |
| M10 October 15         | Meets        | Meets          | Misses       | Misses         | Misses       | Misses         | Misses       | Misses         |
| M11 IT-07              | Misses       | Meets          | Misses       | Meets          | Misses       | Meets          | Misses       | Not shown      |

Table 9. Scores for the repaired versions, 0 to 5

| **Measure (weight)**     | **A Larkfield + storm page** | **B Tallgrass** | **C Rattlesnake Creek** | **D Palouse & Pine** |
|--------------------------|------------------------------|-----------------|-------------------------|----------------------|
| Storm night (25)         | 4                            | 3               | 4.5                     | 3                    |
| Everyday use (20)        | 3.5                          | 1               | 4.5                     | 2                    |
| Publishing (15)          | 5                            | 3               | 4                       | 2                    |
| Account and payment (10) | 4                            | 3               | 4                       | 4                    |
| Security and upkeep (15) | 3                            | 3.5             | 4.5                     | 2                    |
| Five-year cost (10)      | 5.0                          | 3.1             | 2.5                     | 3.2                  |
| Ease of leaving (5)      | 5                            | 1               | 4                       | 3                    |
| **Total out of 100**     | **81.0**                     | **51.7**        | **83.0**                | **52.4**             |

The top two are close. Half a point on storm night would swap them. The scores do not settle it. The money and the date do. The reason for every mark and score is in the workbook. Our own “Meets” on M6 covers web pages, not old PDFs (section 11).

**C. Rattlesnake Creek.** The fastest sites we measured, the least to attack, and Samuel liked the editor. But we have 1,284 working pages and the price covers 400, the plan quoted has no staff sign-in, and the storm page is extra. Repaired, that is \$103,596 in the first year and \$26,610 in the second, over both caps. Even leaving 884 pages behind, with an IT-07 exception for editors, it is \$87,828. Fifteen weeks from the July 8 signing is October 21. Asking the board for more on August 25 would push it to December 23, after the old server's warranty ends.

**B. Tallgrass MemberSite.** The quote uses 17,412 members, but the bill follows 21,640 active meters, so \$17,760 a year is really \$22,073. It rises 6% a year, so every later year is over \$21,000. All our addresses would change, and forwarding them adds \$5,616. On storm night members above 1,500 views a minute wait in line, and the figures disappear after three minutes without our feed. Warnings take up to ten minutes. All three reference sites fail Google's test on phones, where the lab score they quote is for desktops. Leaving early costs half the remaining subscription.

**D. Palouse & Pine.** \$83,600 before any repair and 22 weeks from signing, which is December 9. Their “\$75,000 if” offer leaves no room for the storm page or DNS. At its limit it makes 3,360 pages a minute and calls our feed 48 times, where 30 are allowed. Both reference sites react too slowly on phones.

#### 9. What it costs

Table 10. The recommended build over five years

| **Item**                                       | **One time** | **Year 1**   | **Year 2**   | **Year 3**   | **Year 4**   | **Year 5**   |
|------------------------------------------------|--------------|--------------|--------------|--------------|--------------|--------------|
| Larkfield: theme, migration, testing, training | \$38,500     | \$38,500     |              |              |              |              |
| Larkfield: Plus plan (up 4% a year)            |              | \$5,640      | \$5,866      | \$6,100      | \$6,344      | \$6,598      |
| Larkfield: managed updates (up 4% a year)      |              | \$2,400      | \$2,496      | \$2,596      | \$2,700      | \$2,808      |
| Rattlesnake Creek: storm page, option 6b       | \$13,800     | \$13,800     |              |              |              |              |
| Rattlesnake Creek: hosting and support (flat)  |              | \$1,980      | \$1,980      | \$1,980      | \$1,980      | \$1,980      |
| Northgate: DNS hosting                         |              | \$180        | \$180        | \$180        | \$180        | \$180        |
| CedarLedger: Hosted Page                       |              | \$0          | \$0          | \$0          | \$0          | \$0          |
| **Total**                                      | **\$52,300** | **\$62,500** | **\$10,522** | **\$10,856** | **\$11,204** | **\$11,566** |

Five years come to **\$106,647**. The caps are \$75,000 for the first year and \$21,000 after that. We count every yearly charge from signature, which is cautious.

We took two things out of Larkfield's quote, OutageBoard and the AccessLayer toolbar. Their reference site that runs the toolbar is the only one of three that fails on phones, and a toolbar does not make a site accessible. We moved up to the Plus plan because Standard allows 60,000 visits a month and we have had over 70,000 in every one of the last twelve. Larkfield counted analytics sessions, but bills on visits, robots included. Plus allows 150,000, and February had 138,640. Beyond that it is \$9 a thousand.

Table 11. How the four compare, repaired

|                                    | **A + storm page** | **B Tallgrass** | **C Rattlesnake Creek** | **D Palouse & Pine** |
|------------------------------------|--------------------|-----------------|-------------------------|----------------------|
| First year as quoted               | \$46,808           | \$36,260        | \$73,268                | \$83,600             |
| First year repaired (cap \$75,000) | \$62,500           | \$62,149        | \$103,596               | \$99,560             |
| Highest later year (cap \$21,000)  | \$11,566           | \$30,026        | \$28,497                | \$17,692             |
| Five years                         | \$106,647          | \$173,142       | \$213,748               | \$167,666            |
| Live                               | Sept 23            | Dec 7           | Oct 21                  | Dec 9                |

#### 10. What happens when

Table 12. Plan

| **Date**          | **What**                                                                                   | **Who**                 |
|-------------------|--------------------------------------------------------------------------------------------|-------------------------|
| June 23           | Board decides                                                                              | Board                   |
| June 26           | Framed account replaced by links on today's site                                           | Samuel, Josiah          |
| June 24 to July 8 | Contract review, ten business days with July 3 closed. Sign all three orders July 8        | Hassan, Lorraine        |
| July 21           | Address book moved to Northgate                                                            | Ravi                    |
| July 22           | SRV-XFER02 ready: account, outbound rule, feed list                                        | Hassan, Ravi            |
| July 29 to Sept 1 | Pages and documents moved to the new site                                                  | Larkfield               |
| Aug 12            | Stripped outage file checked on the February sample and approved                           | Hassan                  |
| Aug 19 to 28      | Exception signed. Console accounts made, dispatchers practice                              | Hassan, Jason           |
| Aug 26            | Storm page tested at 5,000 pages a minute, and with headquarters unplugged                 | Rattlesnake Creek, Ravi |
| **Sept 2**        | **Storm page and warnings live.** Today's site forwards /outage/ to it and carries the bar | Rattlesnake Creek       |
| Sept 2 to 8       | We review the new site. Labor Day leaves four working days                                 | Editors, Josiah         |
| Sept 15           | Go or no-go                                                                                | Steering group          |
| **Sept 23**       | **New website live**                                                                       | Larkfield, Ravi         |
| Sept 29           | Full storm drill: headquarters unplugged 15 minutes, warning posted from a phone           | Jason, Ravi, Hassan     |
| Oct 7             | Old server off the feed list, Gridwarden key changed                                       | Hassan                  |
| **Oct 15**        | **In service.** 22 days spare                                                              |                         |
| Nov 13            | Old web server switched off. Warranty ends November 30                                     | Ravi                    |
| Dec 1, Dec 22     | First review of the exception. Larkfield repeats its accessibility checks                  | Hassan, Larkfield       |

Larkfield has two start dates in July. Starting after July 30 misses October 15, so the order should name a date no later than **July 20**. If the website slips, the storm page does not: it is live September 2 either way.

#### 11. What we are giving up

- **The fastest everyday site.** Larkfield's good references load in 2.1 and 2.4 seconds on phones. Google's limit is 2.5. Rattlesnake Creek's load in 1.4 and 1.7.

- **Being done with WordPress.** It stays a target. It is now someone else's to guard, away from our network.

- **One firm, one phone number.** We will have Larkfield, Rattlesnake Creek, Northgate and CedarLedger. For anything about outages, call Rattlesnake Creek. For the rest of the website, call Larkfield.

- **Trucks on the map.** \$13,900, and we have \$12,500 left. “Crew on the way” and “Crew on site” answer “is anybody coming?” at no charge, without showing where crews are.

- **Text alerts and the rate calculator.** The only text price is tied to MemberSite, and nobody priced the calculator. Both can come later.

- **New figures while headquarters is dark.** Members see the last good ones. A second internet path would fix that for \$2,900 a month over 36 months, or \$104,400. The design does not need it.

- **PDFs that everyone can read.** Nobody priced making our 742 documents accessible, so M6 is met for pages, not for every old PDF. Editors should turn current forms and rate sheets into web pages first.

#### 12. Assumptions, and what the orders must say

The vendors could not take questions, so these points are ours. Put each one in the order. If a firm will not agree, bring it back before July 8.

##### Larkfield order

- Plus plan and managed updates, at \$38,500 and \$8,040 a year. No OutageBoard, no AccessLayer.

- A start date no later than July 20.

- **Launch test:** all 2,122 working addresses (1,284 pages, 742 documents, 96 old forwards) reach the right content. pay, vote and careers forward, with valid certificates.

- Exactly /outage/ forwards to the storm page, without using WordPress. /outage/report/ stays where it is.

- No slider, no toolbar, at most 220 KB of script on a page.

- **Speed test:** over the first full 28 days, for three phone visitors in four, pages load in 2.5 seconds or less, respond in 200 ms or less and shift by 0.1 or less. If not, Larkfield fixes it at no charge.

- Accessibility results for every pattern before launch, and again after 90 days, as their quote says.

- Editors sign in through ADFS only. Uploads limited to images and PDFs. The warning script from Table 5 goes in the theme.

##### Rattlesnake Creek order

- Option 6b ordered alone, at \$13,800 and \$1,980 a year flat for five years.

- Tables 4 and 5 are the specification, with the keep-list in section 3. Fields are removed on SRV-XFER02, before anything is sent.

- Two-tap posting with ready-made warnings. The estimate says only “a web form, usable from a phone”.

- At least 2 TB of transfer a month. Three times February's storm needs about 50 GB.

- Before launch: 5,000 pages a minute, and headquarters unplugged for 15 minutes.

- WCAG 2.1 AA for the page and the console. We own the code, including the program on our machine.

##### What else we assumed

- Our meter count stays at 21,640 and Northgate's \$180 does not rise.

- careers leads to /jobs/. Samuel can confirm.

- The office is closed on Labor Day, September 7.

- The papers do not say where the “report an outage” form sends its messages. If it goes to a machine at headquarters, it will not work while we are dark. That is why the phone number comes first on the storm page.

## Website\_Scoring\_Workbook.xlsx

[Open the file](output/Website_Scoring_Workbook.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| Garnet Range Electric: website options at a glance |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Everything on this page is worked out from the other sheets. Change a yellow cell anywhere and it moves. |   |   |   |   |   |   |   |   |   |
| Option | First year as quoted | First year repaired | Highest later year, repaired | Five years, repaired | Could be live | Must-haves missed, repaired | Score of 100 | Fits money and date? | Answer |
| A. Larkfield (managed WordPress) + storm page | 46808 | 62500 | 11565.7 | 106647 | 2026-09-23 | 0 | 81 | Yes | Recommended |
| B. Tallgrass (MemberSite) | 36260 | 62148.8 | 30026.4 | 173142 | 2026-12-07 | 3 | 51.6595 | No, out | Out |
| C. Rattlesnake Creek (built ahead) | 73268 | 103596 | 28496.8 | 213748 | 2026-10-21 | 2 | 82.9894 | No, out | Out |
| D. Palouse &amp; Pine (custom app) | 83600 | 99560 | 17692 | 167666 | 2026-12-09 | 3 | 52.3607 | No, out | Out |
| The recommended build |   |   |   |   |   |   |   |   |   |
| First twelve months | 62500 |   |   |   |   |   |   |   |   |
| Room left under the \$75,000 cap | 12500 |   |   |   |   |   |   |   |   |
| Second year | 10521.6 |   |   |   |   |   |   |   |   |
| Fifth year | 11565.7 |   |   |   |   |   |   |   |   |
| Storm page live | 2026-09-02 |   |   |   |   |   |   |   |   |
| Website live | 2026-09-23 |   |   |   |   |   |   |   |   |
| Oldest an outage figure can be | 0:03:55 |   |   |   |   |   |   |   |   |
| Longest before a warning shows | 0:01:40 |   |   |   |   |   |   |   |   |
| Load the outage page must carry, pages a minute | 4634.41 |   |   |   |   |   |   |   |   |
| Finding your way around |   |   |   |   |   |   |   |   |   |
| Inputs | Every price, count and date, with its source. Yellow cells can be changed. |   |   |   |   |   |   |   |   |
| Must-haves | Eleven tests, four options, before and after repair, with evidence. |   |   |   |   |   |   |   |   |
| Scores | Seven measures. Change a score or a weight. |   |   |   |   |   |   |   |   |
| Costs | Five years, line by line. Switch lines on and off with 1 and 0. |   |   |   |   |   |   |   |   |
| Storm load, Timings, Dates | The sums behind the crowd, the five-minute rule and the calendar. |   |   |   |   |   |   |   |   |
| Addresses, Sign-in | What the crawl and the tickets show. |   |   |   |   |   |   |   |   |
| What we publish, DNS records | Build lists for whoever we hire. |   |   |   |   |   |   |   |   |
| Storm minutes | The raw February 9 counts the sums use. |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: the numbers everything else uses |   |   |   |
|---|---|---|---|
| Yellow cells can be changed. Each has the paper it came from. |   |   |   |
| Caps and calendar |   |   |   |
| What | Value | Unit | Where it came from |
| First twelve months, most we may spend | 75000 | dollars | Requirements M9; board resolution 2026-11 |
| Any later year, most we may spend | 21000 | dollars | Requirements M9 |
| Board meeting | 2026-06-23 |   | Requirements section 5 |
| Contract review | 10 | business days | Requirements section 5, counted from the day after the board |
| Office closed | 2026-07-03 |   | Requirements section 5 |
| Office closed (Labor Day, assumed) | 2026-09-07 |   | Assumption. Only matters if the board decides in August |
| In service by | 2026-10-15 |   | Requirements M10 |
| Next board meeting after June | 2026-08-25 |   | Requirements section 4 |
| Co-op counts |   |   |   |
| What | Value | Unit | Where it came from |
| Active meters | 21640 | meters | Josiah Morris, June 4: January report to the lender |
| Members | 17412 | members | Josiah Morris, June 4. Tallgrass priced on this number by mistake |
| Pages that work today | 1284 | pages | Samuel's crawl, counted on the Addresses sheet |
| Documents that work today | 742 | documents | Same |
| Old addresses already forwarded | 96 | addresses | Same |
| A. Larkfield, quote LH-26-0418 |   |   |   |
| What | Value | Unit | Where it came from |
| Theme, migration, testing, training | 38500 | once | Page 2 |
| Standard plan | 3480 | a year | Page 1 |
| Plus plan | 5640 | a year | Page 1 |
| Managed updates | 2400 | a year | Page 2. Cannot be removed |
| OutageBoard setup | 1450 | once | Page 2 |
| OutageBoard license | 390 | a year | Page 2 |
| AccessLayer toolbar | 588 | a year | Page 2 |
| Yearly increase | 0.04 |   | Page 2 |
| Weeks to launch | 11 | weeks | Page 2 |
| Standard: visits a month | 60000 | visits | Page 1 |
| Plus: visits a month | 150000 | visits | Page 1 |
| Extra visits | 9 | per 1,000 | Page 2 |
| Standard: PHP workers | 6 | workers | Page 1 |
| Plus: PHP workers | 10 | workers | Page 1 |
| One uncached page takes | 0.8 | seconds | Page 1 |
| B. Tallgrass, proposal TUS-11902 |   |   |   |
| What | Value | Unit | Where it came from |
| Setup | 18500 | once | Page 2 |
| Subscription | 0.085 | per meter per month | Page 2. Billed on active meters |
| Subscription as printed in the proposal | 17760 | a year | Page 2. 17,412 x \$0.085 x 12 |
| Forwards included | 250 | addresses | Page 2 |
| Each further forward | 3 | once | Page 2 |
| Storm Tier | 7200 | a year | Page 2 |
| Yearly increase | 0.06 |   | Page 2 |
| Next open start | 2026-08-17 |   | Page 2 |
| Weeks to launch | 16 | weeks | Page 2 |
| Page views a minute, included | 1500 | views | Page 1 |
| Page views a minute, Storm Tier | 6000 | views | Page 1 |
| C. Rattlesnake Creek, estimate 2026-037 |   |   |   |
| What | Value | Unit | Where it came from |
| Design, build, 400 pages | 57200 | once | Page 2 |
| Pages included | 400 | pages | Page 1 |
| Each further page | 9 | once | Page 1 |
| Slatebook Team | 3588 | a year | Page 2. Second factor, no staff single sign-on |
| Slatebook Business | 11400 | a year | Page 2. Staff single sign-on |
| Fernhill Edge | 2880 | a year | Page 2 |
| Care plan | 9600 | a year | Page 2. Condition of the warranty |
| Slatebook yearly increase | 0.05 |   | Page 2 |
| Weeks to launch | 15 | weeks | Page 2 |

… (28 more rows in the original file)

**Sheet: Must-haves**

| Must-haves |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As quoted, and after repair with things already priced in the papers. Money and dates are worked out live; the rest is judged, with the evidence below. |   |   |   |   |   |   |   |   |   |
| No. | Requirement | A quoted | A repaired | B quoted | B repaired | C quoted | C repaired | D quoted | D repaired |
| M1 | Outage page: three times the February peak, and reachable with headquarters dark | Misses | Meets | Misses | Meets | Misses | Meets | Misses | Meets |
| M2 | Figures no more than five minutes old; last good ones when headquarters is dark | Misses | Meets | Misses | Meets | Misses | Meets | Misses | Meets |
| M3 | Dispatcher's warning on every page within three minutes, any hour, anywhere | Misses | Meets | Misses | Meets | Misses | Meets | Misses | Meets |
| M4 | Passes Core Web Vitals on phones, real visitors | Misses | Meets | Misses | Misses | Meets | Meets | Misses | Misses |
| M5 | Sign in and pay on any current browser | Misses | Meets | Misses | Meets | Misses | Meets | Misses | Meets |
| M6 | WCAG 2.1 AA, outage information without the map | Misses | Meets | Misses | Not shown | Not shown | Not shown | Not shown | Not shown |
| M7 | Three editors publish without help or code | Meets | Meets | Meets | Meets | Meets | Meets | Not shown | Not shown |
| M8 | Every working address still leads to the right place | Meets | Meets | Misses | Meets | Misses | Meets | Not shown | Meets |
| M9 | \$75,000 first year, \$21,000 any later year | Meets | Meets | Misses | Misses | Meets | Misses | Misses | Misses |
| M10 | In service by October 15, 2026 | Meets | Meets | Misses | Misses | Misses | Misses | Misses | Misses |
| M11 | Meets IT-07 | Misses | Meets | Misses | Meets | Misses | Meets | Misses | Not shown |
|   | Missed | 7 | 0 | 10 | 3 | 7 | 2 | 8 | 3 |
|   | Not shown | 0 | 0 | 0 | 1 | 1 | 1 | 3 | 3 |
| Evidence |   |   |   |   |   |   |   |   |   |
| No. | Option | As quoted |   |   |   | Repaired |   |   |   |
| M1 | A. Larkfield (managed WordPress) | OutageBoard makes a fresh page for every view: 450 a minute against a need of 4,634. An error when headquarters is dark. |   |   |   | OutageBoard dropped. Storm page and Northgate DNS added. |   |   |   |
| M1 | B. Tallgrass (MemberSite) | 1,500 views a minute, then a waiting page. Map replaced by a notice after three minutes without our feed. |   |   |   | Storm page and Northgate DNS. |   |   |   |
| M1 | C. Rattlesnake Creek (built ahead) | Base price has members' browsers calling our feed directly. It answers only listed addresses. |   |   |   | Storm page and Northgate DNS. |   |   |   |
| M1 | D. Palouse &amp; Pine (custom app) | Four containers make 3,360 pages a minute against 4,634. Error screen when headquarters is dark. |   |   |   | Storm page and Northgate DNS. |   |   |   |
| M2 | A. Larkfield (managed WordPress) | One feed call per page view passes the limit of 30 a minute. No last-good copy. |   |   |   | Storm page with our settings: 3:55 at worst. |   |   |   |
| M2 | B. Tallgrass (MemberSite) | Fresh while we are online, but the last good information is taken away when we are not. |   |   |   | Storm page. |   |   |   |
| M2 | C. Rattlesnake Creek (built ahead) | The browser calls would be refused, so there are no figures to show. No last-good copy. |   |   |   | Storm page with our settings. |   |   |   |
| M2 | D. Palouse &amp; Pine (custom app) | 48 feed calls a minute at the limit, 30 allowed. No last-good copy. |   |   |   | Storm page. |   |   |   |
| M3 | A. Larkfield (managed WordPress) | A notice bar clears every stored page, and six workers must rebuild them. Needs the WordPress admin, which timed out on February 9. |   |   |   | Storm page console and warning bar: 1:40 at worst. |   |   |   |
| M3 | B. Tallgrass (MemberSite) | Within ten minutes. Faster only by phone, 7 am to 7 pm Central. |   |   |   | Storm page console, if Tallgrass allows the script. Not stated. |   |   |   |
| M3 | C. Rattlesnake Creek (built ahead) | No warning tool in the base price, and a full build takes 6.6 minutes. |   |   |   | Storm page console. |   |   |   |
| M3 | D. Palouse &amp; Pine (custom app) | No warning tool mentioned. |   |   |   | Storm page console. |   |   |   |
| M4 | A. Larkfield (managed WordPress) | Quote includes the AccessLayer toolbar. The reference that runs it fails all three measures on phones. |   |   |   | Toolbar dropped. The two references without it pass. |   |   |   |
| M4 | B. Tallgrass (MemberSite) | All three references fail on phones, including the one up north. |   |   |   | Nothing in the papers fixes it. |   |   |   |
| M4 | C. Rattlesnake Creek (built ahead) | Both references pass easily. |   |   |   | No repair needed. |   |   |   |
| M4 | D. Palouse &amp; Pine (custom app) | Both references respond too slowly on phones (274 and 388 ms, limit 200). |   |   |   | Nothing in the papers fixes it. |   |   |   |
| M5 | A. Larkfield (managed WordPress) | Proposal does not mention the account, so today's frame would carry over. |   |   |   | CedarLedger Hosted Page, no charge. |   |   |   |
| M5 | B. Tallgrass (MemberSite) | Account is framed, the same fault we have now. |   |   |   | CedarLedger Hosted Page in place of Seamless Account. |   |   |   |
| M5 | C. Rattlesnake Creek (built ahead) | Keeps the account in a frame. |   |   |   | CedarLedger Hosted Page. |   |   |   |
| M5 | D. Palouse &amp; Pine (custom app) | Account is a later phase with no price. |   |   |   | CedarLedger Hosted Page. |   |   |   |
| M6 | A. Larkfield (managed WordPress) | Pattern checks are good, but outages are on a map only. A toolbar is not conformance. |   |   |   | Storm page has a plain list. Nobody priced the 742 PDFs; see report. |   |   |   |
| M6 | B. Tallgrass (MemberSite) | Report is for WCAG 2.0, from March 2021, two versions ago. Map not evaluated. List view "2027". |   |   |   | Storm page gives a list. No 2.1 evidence for the rest. |   |   |   |
| M6 | C. Rattlesnake Creek (built ahead) | Accessibility is not mentioned. Base outage page is a map. |   |   |   | Storm page gives a list. Would need a written commitment for the rest. |   |   |   |
| M6 | D. Palouse &amp; Pine (custom app) | "A matter of practice". No results offered. |   |   |   | Storm page gives a list. |   |   |   |
| M7 | A. Larkfield (managed WordPress) | The editors know WordPress. |   |   |   | No repair needed. |   |   |   |
| M7 | B. Tallgrass (MemberSite) | Drag and drop, five layouts. |   |   |   | No repair needed. |   |   |   |
| M7 | C. Rattlesnake Creek (built ahead) | Samuel liked the trial. |   |   |   | No repair needed. |   |   |   |
| M7 | D. Palouse &amp; Pine (custom app) | Everyday entries yes. New layouts need their developers. |   |   |   | No repair needed. |   |   |   |
| M8 | A. Larkfield (managed WordPress) | All pages, posts and documents carried across, same addresses. |   |   |   | Make the 2,122-address list the acceptance test. |   |   |   |
| M8 | B. Tallgrass (MemberSite) | Every address changes. 250 forwards included, 2,122 needed. |   |   |   | 1,872 more at \$3. |   |   |   |
| M8 | C. Rattlesnake Creek (built ahead) | 400 of 1,284 pages. |   |   |   | 884 more at \$9. |   |   |   |
| M8 | D. Palouse &amp; Pine (custom app) | Forwards included, but staff must type in the pages. Documents not mentioned. |   |   |   | Staff load them, or \$11 a page. |   |   |   |
| M9 | A. Larkfield (managed WordPress) | First year \$46,808, highest later year \$8,023 |   |   |   | First year \$62,500, highest later year \$11,566 |   |   |   |
| M9 | B. Tallgrass (MemberSite) | First year \$36,260, highest later year \$22,422 |   |   |   | First year \$62,149, highest later year \$30,026 |   |   |   |
| M9 | C. Rattlesnake Creek (built ahead) | First year \$73,268, highest later year \$16,841 |   |   |   | First year \$103,596, highest later year \$28,497 |   |   |   |
| M9 | D. Palouse &amp; Pine (custom app) | First year \$83,600, highest later year \$15,532 |   |   |   | First year \$99,560, highest later year \$17,692 |   |   |   |
| M10 | A. Larkfield (managed WordPress) | Live September 23, 2026 |   |   |   | 22 days to spare |   |   |   |
| M10 | B. Tallgrass (MemberSite) | Live December 7, 2026 |   |   |   | 53 days late |   |   |   |
| M10 | C. Rattlesnake Creek (built ahead) | Live October 21, 2026 |   |   |   | 6 days late |   |   |   |
| M10 | D. Palouse &amp; Pine (custom app) | Live December 9, 2026 |   |   |   | 55 days late |   |   |   |
| M11 | A. Larkfield (managed WordPress) | Standard has no single sign-on. OutageBoard would hold the key and call from a shared pool of addresses. |   |   |   | Plus plan. No calls into our network. One written exception, for the console. |   |   |   |
| M11 | B. Tallgrass (MemberSite) | Tallgrass would hold our Gridwarden key (4.3). |   |   |   | Storm page. Single sign-on is included. |   |   |   |

… (2 more rows in the original file)

**Sheet: Scores**

| Scores, 0 to 5 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each option is scored in its repaired form, as section 3 of the requirements asks. Half points allowed. Yellow cells can be changed. |   |   |   |   |   |   |   |   |   |
| Measure | Weight | A Larkfield | B Tallgrass | C Rattlesnake | D Palouse | Why: A Larkfield | Why: B Tallgrass | Why: C Rattlesnake Creek | Why: D Palouse &amp; Pine |
| Storm night | 25 | 4 | 3 | 4.5 | 3 | Storm page carries it. Other pages stored at the edge | Storm page carries it, but the rest of the site still has a 1,500-view limit and a waiting page | Storm page carries it, and the whole site is plain files | Storm page carries it. Rest of site is one region, four containers |
| Everyday use | 20 | 3.5 | 1 | 4.5 | 2 | References without the toolbar pass on phones (2.1 to 2.4 s). Every pattern tested for accessibility, results given to us | All three references fail on phones (3.8 to 4.6 s). Accessibility report is for WCAG 2.0, March 2021 | Fastest by far (1.4 to 1.7 s). Proposal says nothing about accessibility | Both references respond too slowly on phones (274 and 388 ms) |
| Publishing | 15 | 5 | 3 | 4 | 2 | Editors know it already. Staging copy for preview. Live at once | Easy editor, five fixed layouts | Live preview, Samuel liked it. Each publish rebuilds the whole site, 6.6 minutes | Structured entries. New layouts need their developers. Staff load 1,284 pages |
| Account and payment | 10 | 4 | 3 | 4 | 4 | Opens as a full page, works on every browser. Address is CedarLedger's | Same repair, but the framed account is built into their product | Same repair | Same repair. Account phase not priced |
| Security and upkeep | 15 | 3 | 3.5 | 4.5 | 2 | WordPress is still a target. Managed patches in 24 hours, no upload plugins, staff sign-in, nothing in our building | Their team runs it all. Platform closed to us, full report only under confidentiality | Almost nothing to break into, staff sign-in, nothing to patch | Custom code and a self-hosted content system. No word on staff sign-in |
| Five-year cost | 10 | 5 | 3.0798 | 2.4947 | 3.1803 | 5 x lowest five-year cost / this one's | 5 x lowest five-year cost / this one's | 5 x lowest five-year cost / this one's | 5 x lowest five-year cost / this one's |
| Ease of leaving | 5 | 5 | 1 | 4 | 3 | We own it all. 30 days, no fee | \$4,000 for HTML copies only, and half the remaining subscription | Code is ours, content exports. 24 months tied to the care plan | Code licensed to us. Hosting in their account |
| Total out of 100 | 100 | 81 | 51.6595 | 82.9894 | 52.3607 |   |   |   |   |
| Inside the money and the date? |   | Yes | No, out | No, out | No, out |   |   |   |   |
| C and A are close enough that half a point on storm night can swap them. What decides it is the line above: C does not fit the money or the date, and A does. |   |   |   |   |   |   |   |   |   |
| Does the order change if the weights do? |   |   |   |   |   |   |   |   |   |
| Weights used |   | A Larkfield | B Tallgrass | C Rattlesnake | D Palouse | Storm, everyday, publishing, account, security, cost, leaving |   |   |   |
| All seven equal |   | 84.2857 | 50.2279 | 79.9848 | 54.801 | 1 : 1 : 1 : 1 : 1 : 1 : 1 |   |   |   |
| Storm night doubled |   | 80.8 | 53.3276 | 84.3915 | 53.8886 | 50 : 20 : 15 : 10 : 15 : 10 : 5 |   |   |   |
| Cost tripled |   | 84.1667 | 53.3154 | 77.4735 | 54.2351 | 25 : 20 : 15 : 10 : 15 : 30 : 5 |   |   |   |
| Security doubled |   | 78.2609 | 54.0517 | 83.9038 | 50.7484 | 25 : 20 : 15 : 10 : 30 : 10 : 5 |   |   |   |

**Sheet: Costs**

| Costs for five years |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted from signature. No discounting, no staff time, no sales tax. A 1 in column E or F puts the line into that total, a 0 leaves it out. Try it. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Larkfield (managed WordPress) |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | One time | A year | Yearly rise | As quoted | Repaired | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Sum and reason |
| Theme, migration, testing, training | 38500 | 0 | 0 | 1 | 1 | 38500 | 0 | 0 | 0 | 0 | 38500 | Fixed price |
| Standard plan | 0 | 3480 | 0.04 | 1 | 0 | 3480 | 3619.2 | 3763.97 | 3914.53 | 4071.11 | 18848.8 | Too small for our visits, no staff single sign-on |
| Plus plan | 0 | 5640 | 0.04 | 0 | 1 | 5640 | 5865.6 | 6100.22 | 6344.23 | 6598 | 30548.1 | Staff single sign-on, 150,000 visits a month |
| Managed updates | 0 | 2400 | 0.04 | 1 | 1 | 2400 | 2496 | 2595.84 | 2699.67 | 2807.66 | 12999.2 | Comes with every plan |
| OutageBoard plugin | 1450 | 390 | 0.04 | 1 | 0 | 1840 | 405.6 | 421.824 | 438.697 | 456.245 | 3562.37 | Dropped. See Storm load |
| AccessLayer toolbar | 0 | 588 | 0.04 | 1 | 0 | 588 | 611.52 | 635.981 | 661.42 | 687.877 | 3184.8 | Dropped. The reference site that runs it fails on phones |
| Storm page, 6b push, ordered alone | 13800 | 1980 | 0 | 0 | 1 | 15780 | 1980 | 1980 | 1980 | 1980 | 23700 | Reads the feed from our own machine, so the key and member data stay here |
| DNS hosting at Northgate | 0 | 180 | 0 | 0 | 1 | 180 | 180 | 180 | 180 | 180 | 900 | Both of our name servers sit at headquarters. Needed by every option |
| Optional: crew trucks on the map | 13900 | 0 | 0 | 0 | 0 | 13900 | 0 | 0 | 0 | 0 | 13900 | Set F to 1 to see it break the first-year cap |
| Optional: account page at our own address | 350 | 1200 | 0 | 0 | 0 | 1550 | 1200 | 1200 | 1200 | 1200 | 6350 | Fits, but not needed to fix sign-in |
| Optional: second internet path | 0 | 34800 | 0 | 0 | 0 | 34800 | 34800 | 34800 | 34800 | 34800 | 174000 | \$2,900 x 12. The design does not need it |
| Total as quoted | 39950 | 6858 |   |   |   | 46808 | 7132.32 | 7417.61 | 7714.32 | 8022.89 | 77095.1 |   |
| Total repaired | 52300 | 10200 |   |   |   | 62500 | 10521.6 | 10856.1 | 11203.9 | 11565.7 | 106647 |   |
| Room under the first-year cap, repaired |   |   |   |   |   | 12500 |   |   |   |   |   |   |
| Room under the later-year cap, repaired |   |   |   |   |   |   | 10478.4 | 10143.9 | 9796.09 | 9434.34 |   |   |
| B. Tallgrass (MemberSite) |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | One time | A year | Yearly rise | As quoted | Repaired | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Sum and reason |
| Setup | 18500 | 0 | 0 | 1 | 1 | 18500 | 0 | 0 | 0 | 0 | 18500 |   |
| Subscription as printed, on members | 0 | 17760 | 0.06 | 1 | 0 | 17760 | 18825.6 | 19955.1 | 21152.4 | 22421.6 | 100115 | Worked from 17,412 members |
| Subscription as it will be billed, on meters | 0 | 22072.8 | 0.06 | 0 | 1 | 22072.8 | 23397.2 | 24801 | 26289.1 | 27866.4 | 124426 | 21,640 meters x \$0.085 x 12. Meter count held flat |
| Forwards past the first 250 | 5616 | 0 | 0 | 0 | 1 | 5616 | 0 | 0 | 0 | 0 | 5616 | (1,284 pages + 742 documents + 96 old forwards - 250) x \$3 |
| Storm page, 6b push, ordered alone | 13800 | 1980 | 0 | 0 | 1 | 15780 | 1980 | 1980 | 1980 | 1980 | 23700 | Their Outage Center hides outage figures after three minutes without our feed |
| DNS hosting at Northgate | 0 | 180 | 0 | 0 | 1 | 180 | 180 | 180 | 180 | 180 | 900 | Both of our name servers sit at headquarters. Needed by every option |
| Optional: Storm Tier | 0 | 7200 | 0.06 | 0 | 0 | 7200 | 7632 | 8089.92 | 8575.32 | 9089.83 | 40587.1 | Carries the load, but not a dark headquarters, so the storm page is used instead |
| Total as quoted | 18500 | 17760 |   |   |   | 36260 | 18825.6 | 19955.1 | 21152.4 | 22421.6 | 118615 |   |
| Total repaired | 37916 | 24232.8 |   |   |   | 62148.8 | 25557.2 | 26961 | 28449.1 | 30026.4 | 173142 |   |
| Room under the first-year cap, repaired |   |   |   |   |   | 12851.2 |   |   |   |   |   |   |
| Room under the later-year cap, repaired |   |   |   |   |   |   | -4557.17 | -5961 | -7449.06 | -9026.4 |   |   |
| C. Rattlesnake Creek (built ahead) |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | One time | A year | Yearly rise | As quoted | Repaired | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Sum and reason |
| Design, build, 400 pages | 57200 | 0 | 0 | 1 | 1 | 57200 | 0 | 0 | 0 | 0 | 57200 |   |
| Pages past 400 | 7956 | 0 | 0 | 0 | 1 | 7956 | 0 | 0 | 0 | 0 | 7956 | (1,284 - 400) x \$9. To test the cheapest case, set F to 0 |
| Slatebook Team | 0 | 3588 | 0.05 | 1 | 0 | 3588 | 3767.4 | 3955.77 | 4153.56 | 4361.24 | 19826 | Second factor only. Needs an IT-07 exception for the editors |
| Slatebook Business | 0 | 11400 | 0.05 | 0 | 1 | 11400 | 11970 | 12568.5 | 13196.9 | 13856.8 | 62992.2 | Staff single sign-on. To test the cheaper case, swap this 1 with the line above |
| Fernhill Edge | 0 | 2880 | 0 | 1 | 1 | 2880 | 2880 | 2880 | 2880 | 2880 | 14400 | Held for five years |
| Care plan | 0 | 9600 | 0 | 1 | 1 | 9600 | 9600 | 9600 | 9600 | 9600 | 48000 | Kept all five years because the warranty depends on it |
| Storm page, 6b push, ordered with the site | 12400 | 1980 | 0 | 0 | 1 | 14380 | 1980 | 1980 | 1980 | 1980 | 22300 | Reads the feed from our own machine, so the key and member data stay here |
| DNS hosting at Northgate | 0 | 180 | 0 | 0 | 1 | 180 | 180 | 180 | 180 | 180 | 900 | Both of our name servers sit at headquarters. Needed by every option |
| Total as quoted | 57200 | 16068 |   |   |   | 73268 | 16247.4 | 16435.8 | 16633.6 | 16841.2 | 139426 |   |
| Total repaired | 77556 | 26040 |   |   |   | 103596 | 26610 | 27208.5 | 27836.9 | 28496.8 | 213748 |   |
| Room under the first-year cap, repaired |   |   |   |   |   | -28596 |   |   |   |   |   |   |
| Room under the later-year cap, repaired |   |   |   |   |   |   | -5610 | -6208.5 | -6836.93 | -7496.77 |   |   |
| D. Palouse &amp; Pine (custom app) |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | One time | A year | Yearly rise | As quoted | Repaired | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Sum and reason |
| Discovery, design, build | 69800 | 0 | 0 | 1 | 1 | 69800 | 0 | 0 | 0 | 0 | 69800 | Their "\$75,000 if" offer is a scope cut with no line price, so it is not used |
| Cloud hosting | 0 | 13800 | 0.03 | 1 | 1 | 13800 | 14214 | 14640.4 | 15079.6 | 15532 | 73266.1 |   |
| Storm page, 6b push, ordered alone | 13800 | 1980 | 0 | 0 | 1 | 15780 | 1980 | 1980 | 1980 | 1980 | 23700 | Their page shows an error when headquarters is dark |
| DNS hosting at Northgate | 0 | 180 | 0 | 0 | 1 | 180 | 180 | 180 | 180 | 180 | 900 | Both of our name servers sit at headquarters. Needed by every option |
| Optional: eight containers | 1900 | 3300 | 0.03 | 0 | 0 | 5200 | 3399 | 3500.97 | 3606 | 3714.18 | 19420.1 | Not needed once the storm page carries the load |
| Optional: content loading by them | 14124 | 0 | 0 | 0 | 0 | 14124 | 0 | 0 | 0 | 0 | 14124 | 1,284 x \$11. Left out, since staff time is not counted |
| Total as quoted | 69800 | 13800 |   |   |   | 83600 | 14214 | 14640.4 | 15079.6 | 15532 | 143066 |   |
| Total repaired | 83600 | 15960 |   |   |   | 99560 | 16374 | 16800.4 | 17239.6 | 17692 | 167666 |   |
| Room under the first-year cap, repaired |   |   |   |   |   | -24560 |   |   |   |   |   |   |
| Room under the later-year cap, repaired |   |   |   |   |   |   | 4626 | 4199.58 | 3760.37 | 3307.98 |   |   |
| Rattlesnake Creek in its cheapest form |   |   |   |   |   |   |   |   |   |   |   |   |
| First year, with Slatebook Team and only the 400 included pages |   |   |   |   |   | 87828 |   |   |   |   |   | Even with an IT-07 exception for editors and 884 pages left behind |

… (1 more rows in the original file)

**Sheet: Storm load**

| Storm load: how big was the crowd, and what can carry three times it |   |   |   |
|---|---|---|---|
| The web server log shows only the people who got in. The firewall shows everyone who tried. |   |   |   |
| Step | Result | Unit | How |
| Most outage pages asked for in a minute, web server log | 702 | pages | Misleading. The server was full by 6:13 pm and the firewall was turning people away from 6:57 pm |
| Most different addresses trying in a minute, firewall | 1438 | addresses | The true crowd. Several phones can share one address, so this is a floor |
| When | 2026-02-09 20:08 |   | Three minutes before the internet circuit dropped |
| Outage pages per address while all was well | 1.0743 | pages | 4:00 to 5:29 pm, before anything failed |
| Outage pages the crowd wanted in the busiest minute | 1544.8 | pages a minute |   |
| Three times that (M1) | 4634.41 | pages a minute | The load every option is measured against |
| Three times the server log, for comparison | 2106 | pages a minute | Less than half the real need |
| Minutes with the internet circuit down | 47 | minutes | 8:11 to 8:57 pm |
| What each way of doing it can carry |   |   |   |
| Way | Pages a minute | Enough? | How |
| OutageBoard on Larkfield Standard | 450 | No | 6 workers / 0.8 seconds x 60. Every view is a fresh page |
| OutageBoard on Larkfield Plus | 750 | No | 10 workers / 0.8 seconds x 60 |
| MemberSite, included allowance | 1500 | No | Above it members see a waiting page |
| MemberSite, Storm Tier | 6000 | Yes | Enough for load. Still shows "temporarily unavailable" when headquarters is dark |
| Palouse &amp; Pine, four containers | 3360 | No | 4 x 14 x 60 |
| Palouse &amp; Pine, eight containers | 6720 | Yes | 8 x 14 x 60. Still shows an error when headquarters is dark |
| Storm page on Fernhill Edge | No limit | Yes | "No limit on requests for files" (estimate, page 1) |
| Calls to the Gridwarden feed (it allows 30 a minute in all) |   |   |   |
| Way | Calls a minute | Within 30? | How |
| OutageBoard, one call for each page view | 1544.8 | No | February's crowd, not even three times it |
| MemberSite | 1 | Yes | Once a minute |
| Palouse &amp; Pine, four containers | 48 | No | Each container asks again every 5 seconds |
| Storm page, our settings | 2 | Yes | One caller, our own machine |
| Data sent by the storm page in a storm three times February's |   |   |   |
| Step | Result | Unit | How |
| Outage pages wanted over the ten hours, tripled | 814850 | pages | 4:00 pm to 2:00 am. The 47 dark minutes count as zero, so this is a little low |
| At 60 KB each | 48.891 | GB | Fernhill includes 2,000 GB a month with the site; have the storm page order say the same |
| Visits a month on Larkfield |   |   |   |
| Month | Visits, server log | Over Standard | Extra charge on Standard |
| 2025-06 | 71840 | 11840 | 106.56 |
| 2025-07 | 74210 | 14210 | 127.89 |
| 2025-08 | 72950 | 12950 | 116.55 |
| 2025-09 | 70660 | 10660 | 95.94 |
| 2025-10 | 75120 | 15120 | 136.08 |
| 2025-11 | 81330 | 21330 | 191.97 |
| 2025-12 | 88470 | 28470 | 256.23 |
| 2026-01 | 86910 | 26910 | 242.19 |
| 2026-02 | 138640 | 78640 | 707.76 |
| 2026-03 | 82050 | 22050 | 198.45 |
| 2026-04 | 77380 | 17380 | 156.42 |
| 2026-05 | 73990 | 13990 | 125.91 |
| Twelve months | 993550 | 273550 | 2461.95 |
| Standard plus extra charges, a year | 5941.95 |   | More than Plus, and still no staff single sign-on |
| Busiest month against the Plus allowance | 0.9243 |   | Larkfield sized its quote from analytics sessions, which leave out most automated visits. Its bill counts them |

**Sheet: Timings**

| Timings: how old can a figure be, how fast does a warning show |   |   |   |
|---|---|---|---|
| Seconds, worst case: every step just misses the one before it. |   |   |   |
| Outage figures (M2, limit five minutes) | As they set it | As we want it | What it is |
| Gridwarden makes a new snapshot | 120 | 120 | Fixed by Gridwarden. 120 seconds in the feed guide |
| Our machine reads the feed and sends a file | 120 | 30 | Two calls a minute. 30 are allowed |
| Stripping, sending, storing | 10 | 10 | Our allowance, not a vendor figure |
| File held at the edge | 60 | 15 | 15 is the lowest Rattlesnake Creek offers |
| Old copy served while a fresh one is fetched | 300 | 0 | Off. This one setting breaks the five-minute rule by itself |
| An open page asks again | 60 | 60 | As quoted. Also at once when a phone wakes up |
| Oldest a figure can be, seconds | 670 | 235 |   |
| The same, minutes:seconds | 0:11:10 | 0:03:55 |   |
| Inside five minutes? | No | Yes |   |
| Readings in a row that can fail and still be inside | 0 | 2 | Gridwarden may answer 503 while it rebuilds a snapshot |
| Warnings (M3, limit three minutes) | Storm page console |   | What it is |
| Saving the warning | 10 |   | Our allowance |
| File held at the edge | 30 |   | Estimate, page 1 |
| A page already open looks again | 60 |   | Our setting |
| Longest before it shows, seconds | 100 |   | A page opened fresh shows it within 40 |
| Inside three minutes? | Yes |   |   |
| Other ways to show a warning | Seconds | Inside 180? | How |
| Rebuild the whole Rattlesnake Creek site | 397.48 | No | 75 + 1,284 x 0.22 + 40 |
| MemberSite banner, next page refresh | 600 | No | "Within ten minutes". Faster only by phone, 7 am to 7 pm Central |
| WordPress notice bar | See note | No | Clears every stored page at once, then 10 workers must rebuild them while the crowd waits. Not used |

**Sheet: Dates**

| Dates |   |   |   |
|---|---|---|---|
| All worked out from the board date and the review days on Inputs. Change those and everything moves. |   |   |   |
| Step | Date | Who | How or why |
| Board decides | 2026-06-23 | Board |   |
| Contracts signed | 2026-07-08 | Hassan, Lorraine | Tenth business day counted from June 24. July 3 closed |
| When each option could be live |   |   |   |
| Option | Live | Days to spare | How |
| A. Larkfield (managed WordPress) | 2026-09-23 | 22 | 11 weeks from signature |
| B. Tallgrass (MemberSite) | 2026-12-07 | -53 | 16 weeks from their August 17 start |
| C. Rattlesnake Creek (built ahead) | 2026-10-21 | -6 | 15 weeks from signature. Their "mid-October" assumed July 1 |
| D. Palouse &amp; Pine (custom app) | 2026-12-09 | -55 | 22 weeks from signature |
| Storm page (Rattlesnake Creek, section 6) | 2026-09-02 | 43 | 8 weeks from signature |
| Latest Larkfield can start and still make it | 2026-07-30 |   | Larkfield has two start dates in July. The order must name one no later than July 20 |
| If the board waits until August |   |   |   |
| Contracts signed | 2026-09-09 |   | Larkfield's price also runs out July 31 |
| Larkfield live | 2026-11-25 |   | Past October 15 |
| Rattlesnake Creek site live | 2026-12-23 |   | Past October 15, and past the end of the old server's warranty (November 30) |
| Plan for the recommended option |   |   |   |
| Step | Date | Who | How or why |
| Swap the framed account for links on today's site | 2026-06-26 | Samuel, Josiah | Free, needs no contract. Fixes sign-in three months early |
| Sign Larkfield, Rattlesnake Creek, Northgate | 2026-07-08 | Hassan, Lorraine |   |
| Name servers moved to Northgate | 2026-07-21 | Ravi | A Tuesday. Old servers keep answering for two more weeks |
| SRV-XFER02 ready: account, outbound rule, feed list | 2026-07-22 | Hassan, Ravi |   |
| Larkfield theme done, content move starts | 2026-07-29 | Larkfield | End of week 3 |
| Stripped file checked and approved | 2026-08-12 | Hassan | Tested on the 8:06 pm sample before anything is public |
| IT-07 exception signed | 2026-08-19 | Hassan | Before any console account exists |
| Storm page load test and dark-headquarters test | 2026-08-26 | Rattlesnake Creek, Ravi | At 5,000 page views a minute |
| Storm page and warnings live | 2026-09-02 | Rattlesnake Creek | Today's site forwards /outage/ to it and carries the warning bar |
| Our review of the new site starts | 2026-09-02 | Samuel and editors | Larkfield week 9. Four working days, because of Labor Day |
| Go or no-go | 2026-09-15 | Steering group | End of Larkfield week 10 |
| New website live | 2026-09-23 | Larkfield, Ravi | Web records change over |
| Full storm drill | 2026-09-29 | Jason, Ravi, Hassan | Headquarters unplugged for 15 minutes on a quiet morning |
| Gridwarden key changed, old server off the feed list | 2026-10-07 | Hassan | Change takes effect at once for every caller |
| In service (deadline) | 2026-10-15 |   |   |
| Old web server switched off | 2026-11-13 | Ravi | Before its warranty ends November 30 |
| First 90-day review of the exception | 2026-12-01 | Hassan | Then every 90 days |
| Larkfield repeats the accessibility checks | 2026-12-22 | Larkfield | In the quote |

**Sheet: Addresses**

| Addresses that work today (M8) |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted from Samuel's crawl of May 18. An address works if it answers, or already forwards. |   |   |   |   |   |
| Kind | Count |   |   |   | Note |
| Pages that answer | 1284 |   |   |   | Larkfield keeps every one at its address. Rattlesnake Creek includes 400 |
| Documents (PDF) | 742 |   |   |   | All under /wp-content/uploads/ |
| Old addresses already forwarded | 96 |   |   |   | All under /old/. Confirm Larkfield carries these rules; they may not live in the database |
| Working addresses in all | 2122 |   |   |   | This list is the acceptance test for launch |
| Already broken (404) | 58 |   |   |   | Not counted. Nothing to carry |
| By section |   |   |   |   |   |
| Section | Works | Forwards | Broken | Views, 12 months | Note |
| / | 1 | 0 | 0 | 412880 |   |
| /annual-meeting | 1 | 0 | 0 | 7320 |   |
| /calendar | 0 | 0 | 12 | 60 |   |
| /call-before-you-dig | 1 | 0 | 0 | 5410 |   |
| /capital-credits | 2 | 0 | 0 | 27815 |   |
| /contact | 1 | 0 | 0 | 40120 |   |
| /energy-audit | 1 | 0 | 0 | 3120 |   |
| /events | 170 | 0 | 0 | 1601 |   |
| /gallery | 0 | 0 | 16 | 83 |   |
| /generator-safety | 1 | 0 | 0 | 4875 |   |
| /jobs | 1 | 0 | 0 | 17440 |   |
| /medical-needs | 1 | 0 | 0 | 2290 |   |
| /my-account | 1 | 0 | 0 | 241077 |   |
| /news | 776 | 0 | 17 | 20739 |   |
| /old | 0 | 96 | 0 | 753 |   |
| /outage | 2 | 0 | 0 | 474530 |   |
| /outreach | 1 | 0 | 0 | 5630 |   |
| /pay | 2 | 0 | 0 | 306774 |   |
| /projects | 62 | 0 | 0 | 774 |   |
| /promo | 0 | 0 | 13 | 56 |   |
| /rates | 4 | 0 | 0 | 70850 |   |
| /rebates | 2 | 0 | 0 | 21130 |   |
| /recipes | 130 | 0 | 0 | 14302 |   |
| /services | 122 | 0 | 0 | 20210 |   |
| /start-service | 1 | 0 | 0 | 26430 |   |
| /vote | 1 | 0 | 0 | 6110 |   |
| /wp-content | 742 | 0 | 0 | 17100 |   |
| Printed or spoken on air: check each by hand on launch day |   |   |   |   |   |
| Address | Views, 12 months |   |   |   | Where it is printed |
| /outage/ | 386410 |   |   |   | QR on door hanger DH-2, bill insert 2/2026 |
| /outage/report/ | 88120 |   |   |   | printed on bill back |
| /pay/ | 297654 |   |   |   | QR on every paper bill |
| /pay/levelized/ | 9120 |   |   |   | bill insert 9/2024 |
| /call-before-you-dig/ | 5410 |   |   |   | truck decals |
| /generator-safety/ | 4875 |   |   |   | door hanger DH-2 |
| /medical-needs/ | 2290 |   |   |   | printed on bill back |
| /capital-credits/ | 18340 |   |   |   | annual mailing |
| /annual-meeting/ | 7320 |   |   |   | postcard 2/2026 |
| /vote/ | 6110 |   |   |   | ballot envelope |
| /rebates/heat-pump/ | 14210 |   |   |   | radio spot |
| outage.garnetrangeelectric.coop |   |   |   |   | 2021 magnets (zone file) |

**Sheet: Sign-in**

| Why members cannot sign in |   |   |   |   |
|---|---|---|---|---|
| Share of sessions by browser (Google Analytics, January to May 17) beside sign-in tickets for the same months. |   |   |   |   |
| Browser | System | Device | Share of sessions | Blocks or limits a framed site's cookie? |
| Safari | iOS | phone | 0.448 | Yes |
| Chrome | Android | phone | 0.187 | Only in a private window |
| Chrome | Windows | desktop | 0.141 | Only in a private window |
| Safari | macOS | desktop | 0.069 | Yes |
| Edge | Windows | desktop | 0.061 | Only in a private window |
| Safari | iPadOS | tablet | 0.038 | Yes |
| Samsung Internet | Android | phone | 0.027 | Depends on settings; test it |
| Firefox | Windows | desktop | 0.016 | Keeps it apart by default; test it |
| Facebook in-app | iOS | phone | 0.006 | Yes |
| Other |   |   | 0.007 |   |
| Sessions on browsers that block it |   |   | 0.561 | General browser behaviour, not stated in the papers. The tickets fit it |
| Sign-in tickets by device | Tickets |   | Share |   |
| iPhone | 27 |   | 0.7297 |   |
| iPad | 4 |   | 0.1081 |   |
| Mac, Safari | 3 |   | 0.0811 |   |
| Windows, Chrome (incognito) | 2 |   | 0.0541 |   |
| Android | 1 |   | 0.027 |   |
| All sign-in tickets | 37 |   |   |   |
| Of which iPhone, iPad and Mac | 34 |   |   |   |
| Reports of "server can't be found" | Tickets |   |   |   |
| February 9 | 19 |   |   | All between 8:17 and 8:57 pm, while the circuit was down (8:11 to 8:57). That is the address book failing, not only the web server |

**Sheet: What we publish**

| Outage data: what leaves the building and what does not |   |   |   |
|---|---|---|---|
| A keep-list. Anything not listed as kept is dropped on SRV-XFER02, including fields Gridwarden may add later. |   |   |   |
| Field in the feed | Keep? | What goes out | Why |
| generated\_at | Keep | As it is. Shown as "Figures from 8:06 pm" | Members see the age of the information, not of the file |
| incident\_count, meters\_out (totals) | Keep | As they are | Also used to check the file before it is sent |
| area | Keep | As it is | The list is grouped by area |
| started, etr | Keep | As they are. No etr shows as "No estimate yet" | 99 of the 143 incidents in the sample had none |
| cause | Keep, limited | wind, tree, pole, conductor, unknown. Anything else becomes "being looked into" | Crews can change it, so free words could slip out |
| status | Keep, reworded | Reported / Crew assigned / Crew on the way / Crew on site | "on site" and "crew on site" both become "Crew on site". Answers "is anybody coming?" without the trucks |
| meters\_out (each incident) | Keep | As it is |   |
| lat, lon | Keep, blurred | Two decimals (about half a mile). Left out when fewer than five meters are out | 61 of the 143 incidents were under five meters. 38 were a single meter, which points at one home |
| incident, feeder, device | Drop |   | Members do not need them |
| customers: account, service\_address, callback, critical\_care | Drop |   | One entry for each of the 9,310 meters in the sample: account, address and phone. 101 were marked critical care |
| crew: crew\_id, position, status | Drop |   | Crew safety. The trucks option is not being bought |
| Trial on the 8:06 pm sample | Bytes |   |   |
| As Gridwarden sends it | 1176922 |   |   |
| After the keep-list | 21011 |   |   |
| After the keep-list, compressed | 2036 |   |   |

**Sheet: DNS records**

| Address book (DNS): every record, now and after |   |   |   |   |   |
|---|---|---|---|---|---|
| From Ravi's zone file of May 20. Northgate hosts the zone; ns1 and ns2 stay on inside the building for staff machines. |   |   |   |   |   |
| Name | Type | Now | Becomes | When | Note |
| @ (name servers) | NS | ns1, ns2 (both at headquarters) | Northgate's name servers | Jul 21 | Changed at the registrar. Keep old servers answering and identical until August 4 |
| @ | A | 198.51.100.20 | Larkfield's two IPv4 addresses | Sep 23 | Plain A records, so no ALIAS is needed |
| @ | AAAA | none | Larkfield's IPv6 address | Sep 23 |   |
| www | A | 198.51.100.20 | Larkfield's two IPv4 addresses | Sep 23 |   |
| www | AAAA | none | Larkfield's IPv6 address | Sep 23 |   |
| outage | CNAME | www | The storm page at Fernhill | Sep 2 | 2021 magnets land straight on the storm page |
| pay | CNAME | www | No change. Follows www to Larkfield | Sep 23 | Larkfield must hold a certificate and forward it to /pay/ |
| vote | CNAME | www | No change. Follows www to Larkfield | Sep 23 | Forward to /vote/ |
| careers | A | 198.51.100.20 | CNAME to www | Sep 23 | Assumed to lead to /jobs/. Samuel to confirm |
| status | A | 198.51.100.20 | Removed | Sep 23 | Never built |
| adfs, vpn, files, helpdesk | A | .15 .5 .17 .18 | No change | Jul 21 | Copied as they are |
| remote | CNAME | vpn | No change | Jul 21 |   |
| oms-api, ami-headend | A | .24 .26 | No change for now | Jul 21 | Hassan: do these need to be public at all? |
| scada-hist | A | 198.51.100.27 | Recommend leaving it out | Jul 21 | The zone file asks "should this be public?". Hassan to decide before the copy |
| @ | MX | mx1, mx2 .northmail-filter.net | No change | Jul 21 | Check mail flow the same day |
| @ | TXT | SPF, site-check | No change | Jul 21 |   |
| \_dmarc | TXT | DMARC policy | No change | Jul 21 |   |
| nm1, nm2 .\_domainkey | CNAME | northmail-filter.net | No change | Jul 21 |   |
| autodiscover | CNAME | northmail-filter.net | No change | Jul 21 |   |
| \_acme-challenge | TXT | old certificate check | Copied, then removed | Nov 13 | Only if nothing but the old server uses it |
| ns1, ns2 | A | .10 .11 | Kept until August 4, then removed from public | Aug 4 | They go on serving staff machines inside |
| Time to live: 300 seconds on web names, 3,600 on mail and text records. Check the full copy against the old zone, record by record, before the name servers change. |   |   |   |   |   |

… (1 more sheets in the original file: Storm minutes)
