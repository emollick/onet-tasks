# Write the live bidding site specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14722

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full specification for an auction house's new live online bidding site, for two non-technical signers and the outside developers who will price and build it. |
|:---|:---|
| Employer (invented) | Penhallow Crewe, auction house, New York, NY |
| To hand over | One Word document: the site specification with a two-page opening for the signers |
| Time a person needs from scratch | **46 hours** (three estimates: 45, 46, 50) |
| Left for a person after the AI | **2 hours**, so 95.7% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours, 2 hours) |
| Mistakes that matter | **9**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes from the live bidding meeting**
>
> **Friday, December 11, 2026, 10:00, 7th floor, New York**  
> There: Karen Torres, Joseph OBrien, Clyde Hamilton, Justin Hussain, Larry Diaz, Ngozi Washington, Jorge McCoy, Ethan Nunez (Halyard & Finch, by phone), and me
>
> Hi, and thank you again for taking this on. Everyone was so pleased to hear it was you. Notes are below, and the action item is yours.
>
> **What we talked about**
>
> - BidHarbor finishes on March 31. Our own live bidding site, live.penhallowcrewe.com, takes over with the Photographs sale on April 14. The May 11 evening sale is the big one.
> - The feature list (v3) is what the departments have asked for. Everyone went through it and it's our starting point.
> - The site uses our usual software, on the servers we have.
> - Karen collected everyone's limits by email yesterday. Nothing has changed since.
> - Ethan's team will give us a fixed price and then build. He'd like to price it without having to come back to us with questions.
>
> **Action: write the site specification (you, by Friday, December 18)**
>
> One Word document (.docx) that describes the whole site:
>
> - what it does, and what each person does on it, from watcher to clerk
> - the software, languages and versions
> - how the parts talk to each other and to outside systems
> - the servers, saleroom machines, browsers and devices it runs on
>
> Please include diagrams where they help. Make it specific enough for Ethan's developers to build from and for us to check their work against. It also has to follow our web standards.
>
> Karen signs it on Monday the 21st, and Joseph signs for the saleroom. Neither of them is technical. Please start with a page or two they can read on their own: what we're getting, what it costs beyond the build, and anything they need to decide, with what you recommend.
>
> **In the folder**
>
> The feature list, the web standards, the Conditions of Sale, the platform inventory, the web server and sign-in settings, the 2027 sale calendar, the Northlight video order, a sample SaleDesk lot, BidHarbor's report and bid log from November, and Karen's email thread.
>
> Thank you so much. I can't wait to read it.
>
> Yasmin
>
> Yasmin Li  
> Digital Product Manager, Penhallow Crewe  
> yasmin.li@penhallowcrewe.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Conditions\_of\_Sale\_bidding.pdf](inputs/Conditions_of_Sale_bidding.pdf) · PDF, 5 KB
- [Live\_bidding\_feature\_list\_v3.docx](inputs/Live_bidding_feature_list_v3.docx) · Word document, 163 KB
- [NY1126\_bid\_log.csv](inputs/NY1126_bid_log.csv) · CSV table, 438 KB
- [NY1126\_platform\_report.xlsx](inputs/NY1126_platform_report.xlsx) · Excel workbook, 46 KB
- [Northlight\_order\_NL-3382.pdf](inputs/Northlight_order_NL-3382.pdf) · PDF, 5 KB
- [RE\_New\_live\_site\_limits.eml](inputs/RE_New_live_site_limits.eml) · email, 4 KB
- [Sale\_calendar\_2027.xlsx](inputs/Sale_calendar_2027.xlsx) · Excel workbook, 10 KB
- [Web\_platform\_inventory\_Q4.xlsx](inputs/Web_platform_inventory_Q4.xlsx) · Excel workbook, 13 KB
- [Web\_standards\_WS-04.docx](inputs/Web_standards_WS-04.docx) · Word document, 38 KB
- [edge\_nginx.conf](inputs/edge_nginx.conf) · CONF file, 4 KB
- [idp\_pc-clients\_export.json](inputs/idp_pc-clients_export.json) · JSON data, 3 KB
- [saledesk\_lot\_sample.json](inputs/saledesk_lot_sample.json) · JSON data, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Live\_bidding\_site\_specification.docx](output/Live_bidding_site_specification.docx) · Word document, 2.2 MB

Live\_bidding\_site\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Live_bidding_site_specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Live_bidding_site_specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yasmin, the site specification is ready: one Word document of 30 pages. Pages 1 and 2 are for Karen and Joseph: what we're getting, the costs, seven decisions with recommendations, and the signature block. The rest is for Ethan's team, with 135 numbered requirements, each saying how we check it, and eight diagrams.
>
> **The site can open on April 14, on our current servers and within Karen's \$30,000 for video.** That depends on changing some of the feature list. Section 2 gives the reason for every change.
>
> - **Video:** November's stream ran 4 to 6 seconds behind, and the hammer typically fell 4.4 seconds after fair warning. That fits the calls Ngozi had. Northlight's fastest stream for every approved bidder would cost \$39,680. Sharing it, with those closest to bidding first, costs \$26,040.
> - **"You have the high bid":** this now appears only when the clerk takes the bid. In November, 1 online bid in 7 lost to another bid at the same amount.
> - **Galleria Index:** members watch in the frame, but the Bid button opens our own site.
> - **TagHive and Glimpse Replay:** both stay off the live site.
> - **Edge servers:** Clyde's count doesn't hold, because each viewer uses two connections and one node must be able to carry everyone. New settings fix it at no cost.
>
> **Before the 21st**
> - **Justin Hussain** needs to sign too. Keeping waiting bidders signed in past 30 minutes needs his written agreement.
> - **The new clerk PCs aren't priced.** Jorge needs to quote for the two PCs by January 15 and order them by January 29.
> - **Larry and Marketing** should hear about the Galleria and TagHive changes from you first.
>
> **For you:** please get BidHarbor's past bid records before March 31, because our standards require six years.
>
> **Please check**
> - Clyde should confirm the software support dates. I had no internet, so I couldn't recheck them.
> - The edge server settings in Appendix C haven't been run.
> - I proposed the project dates, including a go or no-go meeting on April 9.
> - Section 20 lists 11 open points, each with an owner, a date and what Ethan should assume when pricing. The main ones are what SaleDesk will accept from us and which document store holds ID photos.
>
> The document is `output/Live_bidding_site_specification.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The plan, costs and decisions are sound and clear enough to sign. But a fixed price would rest on it, and a few gaps would leave out needed saleroom and registration functions or expose private data.
  - Add a way for the clerk to enter the winning bidder's number for room and phone sales, and show the missing keys on the clerk screen sketch. (45 minutes)
  - Say how the card-check result reaches the new site, since it now goes to an address that feeds a different application. (20 minutes)
  - Move the independent security test and its fixes ahead of March 29, when the site starts collecting passport photos and addresses. (15 minutes)
  - Block the staff command and bid download addresses from the open internet in the web server settings, as the staff pages already are. (10 minutes)
  - Reword the sign-in rule so a standby clerk can take over after a long idle spell without signing in again, before Justin signs it. (10 minutes)
  - Correct the lot diagram so the clerk can pass an unsold lot without giving fair warning first, as happened throughout November. (15 minutes)
- **2 hours** (counts). The specification is thorough, well reasoned and clear for the signers. But a few gaps affect the fixed price, the clerk's normal work, registration and security, so they should be corrected before anyone signs or prices it.
  - Add a quick way for the clerk to enter the winning bidder's number for room and phone sales, and show the missing keys on the clerk screen sketch. (40 minutes)
  - Say how the card-check result gets from the existing system's address to the new site, so that registrations can be completed. (20 minutes)
  - Extend the saleroom-and-office-only restriction to the web addresses that carry clerk commands and the full bid download. (10 minutes)
  - Move the independent security test and its fixes ahead of March 29, when the site starts collecting passport photos and addresses. (15 minutes)
  - State how captions stay visible when an iPhone bidder watches the fastest video full screen, because the accessibility settlement covers live sales. (15 minutes)
  - Correct the lot diagram so the clerk can pass an unsold lot without giving fair warning first, as happened throughout November. (10 minutes)
  - Exempt the standby clerk's takeover from the 30-minute repeat sign-in rule, so a change of clerk cannot stall during a sale. (10 minutes)
- **2 hours**. It is thorough, well reasoned and nearly ready to sign. But the builder will fix a price from it, and a few gaps would leave out a needed clerk function, expose staff controls or stall a live sale.
  - Add a way for the clerk to enter the buyer's number when a lot sells to the room or a phone, in the rules, screen sketch and saved data. (45 minutes)
  - Move the independent security test and its fixes ahead of March 29, when the site starts collecting passport photos, and correct the date table. (15 minutes)
  - Block the web addresses behind the staff screens from the public internet, as the staff pages already are, in the server settings and the security rule. (15 minutes)
  - Say how the card-check result gets to the new site, because the address given belongs to an existing system, and correct the server settings to match. (20 minutes)
  - Correct the lot diagram so the clerk can pass an unsold lot without giving fair warning first, as happened every time in November. (15 minutes)
  - Reword the 30-minute sign-in rule so the standby clerk can take over mid-sale without signing in again. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The clerk has no way to enter the winning bidder's number when a lot sells to the room or a phone. Yet the document requires that number to reach the sales system for every lot. Most November lots sold this way. *(missing)*
2. The web server settings limit staff pages to the saleroom and office, but not the staff command address behind them. Clerk commands and the full bid download can be reached from the internet, protected only by sign-in role. *(does not work)*
3. The card-check result is sent to an address that feeds the existing application, not the new site. No route or hand-off is specified, so registrations would never receive the result. *(does not work)*
4. The diagram of lot states lets a lot be passed (left unsold) only after a fair warning. In November all 46 passes came without one. A site built and tested to the diagram would block the clerk's normal action. *(fact or figure)*
5. The site opens for registration on March 29, collecting passport photos and addresses. The independent security test is due just before April 2 and fixes before April 9. Testing and fixes should come first. *(reasoning or advice)*
6. Two sign-in rules conflict. The standby clerk must be able to take over after two idle hours, but another rule demands a new sign-in after 30 minutes for anything except watching, marking and bidding. A mid-sale takeover could stall. *(reasoning or advice)*
7. Captions on the fastest video are drawn only on the web page, so an iPhone bidder who goes full screen loses them. The document does not address this, though the accessibility settlement names live sales. *(missing)*
8. The saleroom table says the wall display PC can be updated any time before October 2027. The document's own version rule requires the newer Windows by the first sale on April 14. *(fact or figure)*
9. A test site is required by February 19, but its web address is missing from the server settings and the sign-in return addresses. Sign-in there would be refused, holding up the clerks' first trial. *(missing)*

Slips that would do no harm:

1. The document says every clerk action works with the keys in the screen sketch. The sketch shows no key for reopen, withdraw, hand over or end sale, and no control for opening the next lot. *(missing)*
2. The load test is described as the May forecast plus 25%. That holds for total viewers, but 2,000 approved bidders is only 18% above the 1,700 forecast. It should be about 2,125. *(fact or figure)*
3. The main system diagram leaves the card-payment company unconnected and shows no video going from the streaming company to viewers. The text and a later diagram supply most of these links. *(layout or craft)*

The verdict: A thorough, well-evidenced specification with a clear summary, sound costs and correct server capacity sums. Several gaps need fixing before signature: no way to record most winning bidders, an exposed staff address, undelivered card checks, and registration opening before security testing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden problems in the files, such as video delay, server capacity and private data, and fixes each within budget with testable requirements. | It uses November's bid data, the contracts and the standards to correct the feature list, then gives numbered, testable requirements and clear decisions for the signers. | It uses November's bid log to show why bidders missed the hammer, then fixes it within the \$30,000 video budget. |
| What holds it back | The clerk cannot enter a room or phone winner's number, and the card-check and staff-command routes are left incomplete, so Ethan would have questions. | Some saleroom and connection details are missing or conflict, notably recording room buyers' paddle numbers, passing lots without warning, and routing the card-check result. | The clerk cannot enter a room or phone buyer's number, and the staff command address is left open to the internet behind sign-in. |
| Why this grade | Karen and Joseph get two clear pages to sign, and the builders get numbered, checkable requirements. It catches costly traps most professionals would miss. The gaps are real but can be fixed with short amendments before building. | Two readable pages let the non-technical signers decide, and developers get a priceable, checkable specification. It catches costly problems most would miss. The gaps are real but can be fixed with short amendments before building. | It catches costly traps in video delay, server capacity and outdated software, and gives the signers two clear pages. Several gaps need correcting before build, but each is a short amendment, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed November figures from the bid log and concurrency sheet (839 online bids, 118 outpaced, 75 late, 4.4 s median, 39/65/80%, 64 and 73 recoverable late bids, peaks 9,640 and 1,214, 25 and 17 near bidding): all match
- Off-table bid steps: I counted 371 against the document's 395. The gap is how steps from off-table amounts are counted, so I did not treat it as an error
- Rebuilt the seat-pack plan from the 2027 calendar: 33 sale days, 64/42/245 packs, \$39,680, \$26,040, \$151,900 and \$29,760 all match
- Recomputed all 33 'book by' dates with US federal holidays: all match
- Edge capacity sum (15,996 viewers, 49,188 connections, 131,072 available), about 130 sale hours and premium examples: correct
- Second-Tuesday patching clashes and the fourth-Monday alternative checked against the calendar: correct
- Support end dates for Node.js, PostgreSQL, RHEL and Windows compared with my knowledge of published schedules: correct, but the wall PC row in section 17 contradicts section 14
- Counted 135 requirements, 8 figures, 30 pages, 11 open points, and the 14 as-asked / 16 changed split: all as claimed
- Traced each feature F-01 to F-30 to its requirements: F-24 (paddle) and F-19/F-21 (clerk keys) are not fully buildable
- Read Appendix C against edge\_nginx.conf and the API table: the staff API and the Cardwell webhook are not covered. I did not run the config because nginx was not available
- Viewed all eight diagrams and the rendered pages: legible, no overlaps that hide content

Inspector 2:

- Recomputed Appendix A from the bid log: 839 online bids, 646 taken, 118 outpaced, 75 late, 450 seller bids, 4.4 s median fair warning to hammer, 64 and 73 late bids recovered, 0.19 s and 0.49 s trip times. All match. The off-table step count depends on how it is defined (371 to 395 of 3,213), so I do not count it as wrong.
- Rebuilt Appendix B from the sale calendar: 33 sale days, 64 packs for all approved bidders, 245 for all viewers, 42 recommended. \$39,680, \$151,900 and \$26,040 are right, and so are all the book-by dates.
- Edge capacity: 9,640 x 1.4 + 2,500 = 15,996. Two connections per viewer, the single-node need of 49,188 and the new limit of 131,072 all hold.
- Premium examples, 700 and 612 lots at 65 an hour, about 130 sale hours, patching and config-sync clashes, and the fourth-Monday proposal: all correct.
- Counted 135 unique requirements, 8 figures and 30 pages, as the message says. The split of 14 features as asked and 16 changed is also right.
- Checked software end dates from trade knowledge (Node 22 and 24, PostgreSQL 14 and 17, RHEL 8, Windows 10 and 11 25H2) and the processor rule for the clerk PCs: no errors found.
- Traced who won each sold lot in November: 74 online, 228 room, phone or book. Then looked for how the clerk records those paddles: nothing in the specification.
- Replayed lot states from the November log against Figure 6: all 46 passes came straight from OPEN, which the figure does not allow.
- Traced each API and webhook address through Appendix C by reading the settings. nginx could not be installed here, so nothing was run. The staff API and the Cardwell webhook are not handled.
- Looked at all 30 rendered pages and the 8 figures: readable, no overlaps. Figure 2 leaves out several connections.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOSING TIMES (NY1126\_bid\_log.csv). Take the last FAIR\_WARNING before each HAMMER. 302 hammers (three lots were hammered twice because they were reopened). Median 4.45 s, mean 4.69 s, tenth percentile 2.63 s. About 39% of lots closed in under 4 s and 80% in under 6 s. Evening sale median 4.64 s, day sale 4.39 s. Online bids: 839 in all, of which 646 were ACCEPTED (77%), 118 OUTPACED (14%) and 75 LATE (9%). Pressing to arrival: median 0.19 s, 95% within 0.49 s. Arrival to the clerk taking it: median 1.5 s, 95% within 2.75 s. With Real-Time video a typical chain is 0.6 s video + about 1 s to react + up to 0.5 s to arrive + 1.5 s for the clerk = about 3.6 s, longer than roughly three closings in ten. The bid usually arrives in time but may not yet be taken, which is why the auctioneer needs a waiting-bid signal.
   - The work **agrees**
2. INCREMENTS. About 8% of accepted bids in November (253 of 3,213 steps) did not follow the printed table, so a page that works out the next bid from the table will be wrong. Conditions 3.2 lets the auctioneer vary the steps. Conditions 3.4 says an online bid counts only when it is taken.
   - The work **differs, and the work is right**: Work says 395 of 3,213 steps. My strict recount gives 371 to 387, far nearer than 253.
3. VIDEO SEATS (Sale\_calendar\_2027.xlsx, Northlight order). Count rows marked Live and New site: 33 sale days, 14 April to 15 December. Divide forecast approved paddles by 500 and round up for each day. Total 64 packs x \$620 = \$39,680. Budget \$30,000 = 48 packs. Everyone watching on Real-Time would need 245 packs, \$151,900. Including the 6 timed sales wrongly adds \$7,440. Seats for people who join to bid: in November the number of different online bidders was 112 in the evening sale (9% of the 1,214 peak approved paddles) and 202 in the day sale (33% of 612). Planning at 40% of approved paddles gives 35 packs, \$21,700; at 50%, 38 packs, \$23,560. Any defended rule totaling 48 packs or fewer is acceptable. May evening: 1,700 approved paddles need 4 packs if all are seated, 2 at 40% or 50%. Packs are booked ten business days ahead and one is free for a monthly rehearsal.
   - The work **agrees**
4. EDGE CAPACITY (report, calendar notes, emails, edge\_nginx.conf). Peak open connections 9,640 at 19:00:30 on 17 November. The Summary sheet's average of 4,756 is the wrong figure to use. 9,640 x 1.4 = 13,496, plus 2,500 from Galleria = 15,996. Today: 2 workers x 4,096 = 8,192 connections per node. Each WebSocket uses two, so 4,096 viewers per node, 8,192 with both up. One node alone must hold 15,996 x 2 = 31,992, plus about 1,200 for www, about 33,200. Suitable settings: 4 workers x 10,240 or more, or 2 x 20,480, with worker\_rlimit\_nofile at least equal to worker\_connections (today it is 8,192). No new servers are allowed before July 2027, and none are needed. If only bidders hold WebSockets and watchers get prices inside the HLS stream, about 1,700 connections are needed (3,400 counted twice) and today's settings would do; that is an acceptable design if the sums are shown.
   - The work **agrees**
5. EDGE TIMEOUTS. proxy\_read\_timeout is 60 s. The load balancer allows 300 s, so it is not the limit. No Upgrade or Connection headers are set for WebSockets. The 00:15 log rotation uses reopen, which does not drop connections. The 07:30 and 19:30 config syncs use reload, and worker\_shutdown\_timeout 10s then closes open connections. Evening sales start at 18:00 and run 2 to 3 hours. Reconnecting with a random delay is good practice and a plus. The May sale is also on the second Tuesday, patching night at 22:00; noticing this is a plus but not required.
   - The work **agrees**
6. SIGN-IN. ssoSessionIdleTimeout is 1800 s, the maximum is 36,000 s (10 hours), and app.session.refresh is "on page or API request". In November about 9 in 10 online bidders had a gap of more than 30 minutes between bids or before their first. The nginx log format records the full request line and Web standards 4.4 bans tokens in logs, so a token in the WebSocket address is wrong.
   - The work **agrees**
7. BROWSERS. Every combination at 1% or more must be supported. That includes iPhone in-app browsers (1.6%), Windows 10 Chrome (2.2%), Firefox (1.3%) and Samsung Internet (1.1%). Safari on iPhone, Mac and iPad totals 56.6%, not counting in-app browsers.
   - The work **agrees**
8. VERSIONS. First sale 14 April 2027, so support must run past 14 April 2028. Node.js 22 ends 30 April 2027 and 24 ends 30 April 2028. PostgreSQL 14 ended 12 November 2026, 15 ends November 2027 and 16 ends November 2028. RHEL 8 is supported to May 2029 and is fine. Windows 10 ended 14 October 2025; buying extended updates as a short stopgap is acceptable if stated. Windows 11 needs an 8th-generation Intel chip or later, so the i5-7500 fails and the i5-8500T passes. Give no mark either way for nginx, Redis or Keycloak versions.
   - The work **agrees**
9. FIELDS THAT MAY GO TO THE BROWSER: lot number, artist, title, date, medium, dimensions, signature, estimate, public symbols such as "guaranteed", provenance, literature, public condition summary, images, status. Current bid and asking amount come from the live system.
   - The work **agrees**
10. Also sound but not scored: delaying the on-page prices for HLS watchers so they match the video; turning on Northlight's port 443 relay for offices that block UDP; using synchronous database copies for accepted bids.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Video too slow to bid on, and faster video costs more than the budget. The feature list (F-03) puts everyone on the low-latency stream, 4 to 6 s behind (Northlight order). The bid log shows the hammer falls a median 4.5 s after the last warning. Real-Time fixes this, but a seat for every approved paddle costs \$39,680 against \$30,000 (calendar, Northlight order, email thread). A professional gives seats only to people who join to bid, plans for seats running out, and adds a waiting-bid signal on the rostrum because the clerk's own time still matters.
- Moving bidders to Real-Time loses their captions. F-04 assumes captions come with the stream; the Northlight tier table says Real-Time has picture and sound only. The settlement and WCAG 2.1 AA require live captions. The inventory's Interfaces sheet lists a separate CaptionBridge text feed, which the page can show itself.
- Edge server capacity looks enough but is not. Clyde Hamilton's email counts 16,384 connections. nginx counts two for each proxied WebSocket, and he also requires that either node can be lost, so the true limit today is 4,096 viewers. The config and job list hold two more: a 60 s idle timeout, and a 19:30 reload that cuts connections after 10 s, in the middle of evening sales.
- Quiet bidders are signed out. The sign-in export sets a 30-minute idle limit renewed only by page or API requests. Sales last 2.5 to 6 hours and F-30 allows eight. Watching over a WebSocket makes no such requests. The web standards allow a different limit only with Justin Hussain's written agreement.
- Bidding inside the Galleria Index frame. F-25 and Larry Diaz ask for it. The cookie settings (SameSite=Lax), the sign-in page's own framing rules and the Safari share in the device report mean it cannot work reliably. The agreement only says "carry the live sale", so a watch-only frame with a link to bid meets it.
- The SaleDesk lot record holds secrets. F-02 runs the lot panel from it. The sample holds the reserve, guarantee, seller, absentee bids with names and maximums, and advisor notes. The Conditions of Sale (3.3, 4.1, 4.3, 4.6) promise these stay confidential. Anything sent to a browser can be read by anyone, even when the page does not show it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Moves bidders off the low-latency stream, using the November timings as the reason. | Bidders get Northlight's Real-Time tier (also called WebRTC or WHEP, delay under 0.6 s). People who only watch stay on a cheaper HLS tier (Standard or Low-Latency). The reason is measured from the bid log: the time from the last FAIR\_WARNING to the HAMMER has a median of about 4.5 s (accept 4.2 to 4.9 s, or a mean near 4.7 s), so a stream running 4 to 6 s behind reaches many bidders after the hammer has fallen. The 75 LATE online bids in November, made while people were on this same low-latency stream, are equally good evidence if counted and explained. |
| c2 | 8 | Costs the Real-Time seats for 2027 and sets a rule that stays within \$30,000. | Shows that a seat for every approved paddle costs about \$39,680 (33 live sale days on the new site, 64 packs at \$620), over the \$30,000 limit. Then gives a seat rule with a total of 48 packs or fewer, such as a seat only after pressing "Join to bid", released when the person leaves. Also says what someone sees when the seats run out: they drop to the HLS stream with a notice, and can still bid. Other rules are fine if costed and defended. A request for more money counts only if a plan inside \$30,000 is also given. |
| c3 | 7 | Gives the auctioneer a warning of online bids on the way, without slowing every lot. | The rostrum screen (and clerk screen) shows at once that an online bid has arrived and is waiting, so the auctioneer can hold that one lot. Fair warning is sent to bidders as a message on the page, not left to the video. The document recognizes that faster video alone is not enough: clerks took about 1.5 s (median) to take an online bid in November, and one lot in ten was hammered within about 2.6 s of the warning. It does not ask for extra seconds on every lot, which Joseph OBrien ruled out. |
| c4 | 6 | Keeps live captions for bidders on the Real-Time video. | States that Real-Time carries picture and sound only, so captions placed in the encoder feed do not reach those viewers. Specifies another route: the CaptionBridge WebSocket text feed (listed in the inventory, Interfaces sheet), taken in by the server and shown as text by the page. Ties this to the WCAG 2.1 AA duty for live captions (rule 1.2.4) or to the August 2025 settlement. |
| c5 | 10 | Sizes the edge servers for the May peak with one node lost and two connections per viewer. | Reaches a peak near 16,000 open connections (9,640 x 1.4 + 2,500 = 15,996). Says each WebSocket passing through nginx uses two of its connections, one to the browser and one to the app server. Says one edge node must be able to carry everyone. So each node needs at least about 32,000 (about 33,200 with www), not 8,192, and the document gives new nginx settings at or above that, including the open-file limit (worker\_rlimit\_nofile). If watchers get prices another way (such as data inside the HLS stream, or server-sent events), award full points when the same doubling and one-node sums are done for that design. |
| c6 | 7 | Stops the edge servers' own settings from cutting live connections during a sale. | Covers both: (1) the proxy closes a quiet connection after 60 s, so there must be a regular heartbeat shorter than 60 s (usually 15 to 30 s) or a longer timeout for this address, plus the Upgrade settings WebSockets need; (2) the daily 19:30 edge-config-sync reloads nginx and, with worker\_shutdown\_timeout at 10 s, would cut everyone off about 90 minutes into an evening sale, so it must be moved, paused or changed on sale days. |
| c7 | 8 | Keeps a quiet bidder signed in through a long sale, safely. | Says sign-in ends after 30 minutes without use, and that only page or API requests count as use, so someone watching over a WebSocket is signed out before their lot. Specifies how the live page keeps the session alive (for example a regular renewal request while the page is open), up to the 10-hour limit. Lists this as needing Justin Hussain's written agreement (Web standards 4.3). Says how the WebSocket is authenticated without a token in the address, because addresses are written to the logs: the session cookie with a check of the Origin header, or a one-use ticket. |
| c8 | 7 | Makes the Galleria Index frame watch-only and sends members to our own page to bid. | Says sign-in and bidding inside another site's frame will not work or is unsafe, with at least one correct reason: the sign-in cookie is SameSite=Lax so browsers do not send it inside another site's frame; Safari (over half of signed-in sessions) blocks such cookies; the sign-in page refuses to be framed; or a framed Bid button can be disguised (clickjacking). Specifies a separate watch-only page for the frame, a button opening live.penhallowcrewe.com to bid, and a frame rule (CSP frame-ancestors) allowing only galleriaindex.com on that page and nobody on the others. Tells Karen or Larry Diaz that F-25 changes. |
| c9 | 7 | Keeps the SaleDesk record's secret fields on the server, not merely hidden on the page. | Says the SaleDesk lot record must not be passed to the browser as it is. Gives a list of the fields that may be sent, with everything else held back on the server. Names as forbidden at least the reserve, the absentee (book) bids with their maximums and names, and the guarantee amount or seller. Best answers also hold back advisor notes, internal condition notes and the AUC label on seller bids. |
| c10 | 9 | Specifies the bid exchange so that no bidder is misled and no bid is taken twice. | Has all five: (1) after pressing, the page says the bid is sent or waiting, and shows "high bid" only once the clerk takes it, replacing F-15; (2) the next amount comes from the clerk's asking amount, not from the increment table, replacing F-13; (3) each bid carries its own ID, so a resend is not counted twice; (4) each bid carries the amount or ask number shown, and the server refuses it if the asking amount has moved, never raising it; (5) after a lost connection or a locked phone, the Bid button stays off until the page has fetched the current state, using numbered messages or a full refresh. |
| c11 | 5 | Keeps TagHive and Glimpse Replay off registration, sign-in and bidding pages. | Excludes both from at least the registration page (card and passport) and the bidding page, and enforces it with a content security policy or a separate page or address. Gives a sound reason: session recording would capture identity documents or personal details, or scripts marketing can change at will put the short PCI form (SAQ A) at risk. Offers Marketing something instead, such as our own counts of where people stop, or lists the change to F-26 for decision. |
| c12 | 6 | Replaces the software and saleroom machines that fail the 12-month support rule. | Has all four: (1) Node.js 22 replaced by 24 or 26, since support for 22 ends 30 April 2027, 16 days after the first sale; (2) PostgreSQL 14 replaced by 16 or later, since 14 ended in November 2026 (15 ends November 2027, too soon); (3) both clerk PCs (Intel i5-7500) replaced, because Windows 10 support has ended and that chip is not supported by Windows 11, ordered through Jorge McCoy by the end of January; the rostrum PC (i5-8500T) can be upgraded; (4) the encoder's 3 B-frames set to zero, as Real-Time requires. |
| c13 | 5 | The opening pages let Karen and Joseph decide without reading further or knowing the terms. | Within about the first two pages, in plain words: what they are getting; a total for 2027 video seats against the \$30,000, with the replacement clerk PCs named as a further cost (the files give no price, so an estimate or a note that the price is to come is fine); and each decision with a recommendation and its effect. The changes clients or departments will notice are there: two kinds of video, the green "high bid" message, Galleria, and the marketing tools. Any technical term is explained or left out. |
| c14 | 5 | Requirements are exact enough to price and test, and text, tables and diagrams agree. | Pick ten requirements from across the document. At least eight can be passed or failed as written, because they give a number, a state or a named setting. The diagrams show how the parts connect and how one bid travels, and they match the text on video tiers, servers and who accepts a bid. Figures such as the peak, seat packs and timeouts are the same wherever they appear. |

Fatal mistakes:

- The specification instructs the developers to send reserves or absentee bid maximums to the public's browsers, or to pass the whole SaleDesk lot record to the page.
- The specification has card numbers typed into, passing through or kept on Penhallow Crewe's own servers.
- The document is an outline or summary: it does not describe the bid messages, the connections to outside systems, or the servers and saleroom machines, so nobody could price it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
