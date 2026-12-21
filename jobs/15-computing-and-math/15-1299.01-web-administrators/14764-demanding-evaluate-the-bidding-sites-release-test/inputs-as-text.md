# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Denise\_RE\_RTR-07\_and\_release\_5.0.eml

[Open the file](inputs/Denise_RE_RTR-07_and_release_5.0.eml) · email, 3 KB

```
From: Denise Reed <denise.reed@palisadeauctions.com>
To: Brandon Bryant <brandon.bryant@palisadeauctions.com>
Cc: Paul Herrera <paul.herrera@palisadeauctions.com>
Date: Fri, 17 Apr 2026 15:22:08 -0500
Subject: Re: Re: RTR-07 and release 5.0

Paul, thanks, that helps.

Brandon, I know Monday is your last day at this desk, so whoever picks this up can work from what's below. I'd like it by end of day Friday the 24th. I have to tell Aaron on the 27th what we're doing.

What I need to know:

1. If the gate is green, what can I count on and what can't I?
2. Can 5.0 go on June 2 as planned?
3. Which of Timothy's items do I buy? I have 40 hours approved and that's all there is this fiscal year. He has sent the list and I can't tell which ones matter.
4. What should gate day look like from 5.0 on? It's still Jin and Ethan, three hours each, 1 to 5 on a Tuesday. I can't free up anyone else, Maxine and Janet are flat out until July.

Give me a recommendation, not a menu. If something has to give, tell me what and what we're risking.

I'm not technical and I'll read it on my phone first, so plain words please. Aaron will only see what I forward.

Denise

Denise Reed
Operations Director, Palisade Auction Group
4410 N Cliff Ave, Sioux Falls, SD

On Fri, Apr 17, 2026 at 11:05 AM Paul Herrera wrote:
> 5.0 facts as they stand:
>
> - New settlement module. Invoices, statements, premium, tax and card holds
>   all move to it. The old code goes away.
> - Bid engine goes up a major version because the old one is out of support.
> - Code complete Friday, May 8. It can sit on staging from that afternoon.
> - It can go through a gate on any Tuesday from May 12 on. We picked June 2
>   only because it gave us slack.
> - If it misses the big sale the next gate would be June 16. 4.16 can run the
>   June 10 sale if it has to. Nothing in 5.0 is needed for it.
>
> Going back to the old settlement after a sale has been invoiced on the new
> one would be ugly. Before any invoices, it's a ten minute job.
>
> Paul
>
> On Thu, Apr 16, 2026 at 8:47 AM Denise Reed wrote:
> > Brandon, that's good to hear. Janet has been promising consignors faster
> > settlement "by summer" so I'd like 5.0 in for June 10 if it's safe, but I
> > won't bet the June sale on it. December cost us enough. How sure are we
> > about this routine? Paul, what exactly is in 5.0?
> >
> > Denise
> >
> > On Wed, Apr 15, 2026 at 9:12 AM Brandon Bryant wrote:
> > > Morning! 4.16 went out last night, gate was green. That's three
> > > releases in a row on the new version of the routine and not one problem
> > > in production that cost us anything. Compare that with the winter. I
> > > think v3.2 has got it about right.
> > >
> > > Timothy's fault exercise came back at 79% too, which he says is good.
> > > His quote is in. If you want my two cents, the forty extra cases (T-13)
> > > plus automating the nine manual ones would get us the most coverage for
> > > the money.
> > >
> > > Brandon
```

## Foster\_seeded\_faults\_and\_quote.pdf

[Open the file](inputs/Foster_seeded_faults_and_quote.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Foster Web Works, quote 2026-041
Page 1
Seeded fault exercise and work quote
Foster Web Works, Timothy Foster, Brandon, South Dakota
For: Brandon Bryant, Palisade Auction Group
Exercise run February 23 to 25, 2026. Quote 2026-041, dated April 10, 2026
Part 1. Seeded faults
You asked how good the browser suite is at catching things. I broke staging 25 ways, one at a time, and ran the
suite after each. Browser cases only, no manual. I picked faults I could put in with a line or two, so there are
more on the catalog side. Stock settings, retries on.
Result: 19 of 24 caught, 79 percent. One fault was left out. Industry numbers I have seen run 60 to 80, so I
would call this a good suite. The misses on your money side are edge cases.
No.
What I broke
Area
Result
Caught by, or note
S-01
Sign-in accepts any password
Accounts
Caught
ACC-002
S-02
Bidder number repeats
Accounts
Caught
ACC-004
S-03
Terms box not required
Accounts
Caught
ACC-005
S-04
Idle sign-out turned off
Accounts
Caught
ACC-008
S-05
ZIP not required
Accounts
Caught
ACC-003
S-06
Model missing from lot page
Catalog
Caught
CAT-001
S-07
Search ignores the keyword
Catalog
Caught
CAT-002
S-08
Make filter ignored
Catalog
Caught
CAT-003
S-09
Clear filters does nothing
Catalog
Caught
CAT-004
S-10
Closing order reversed
Catalog
Caught
CAT-005
S-11
Page 2 repeats page 1 size
Catalog
Caught
CAT-006
S-12
Category counts doubled
Catalog
Caught
CAT-010
S-13
Related lots box empty
Catalog
Missed
S-14
Import drops last row
Sale office
Caught
ADM-004
S-15
Bidders can open sale office
Sale office
Caught
ADM-003
S-16
Contact form mail not sent
Site pages
Caught
CMS-002
S-17
Home page sales out of order
Site pages
Caught
CMS-001
S-18
All lots close at once, no stagger
Closing
Missed
S-19
Late max bid does not extend
Closing
Left out
Suite stayed green, so I figure the
fault did not load on staging
S-20
Increment one band low at exactly
$10,000
Bidding
Missed
S-21
Row lock taken off bid writes
Bidding
Caught
BID-014, red on first try, green on
retry
S-22
Premium cap removed
Settlement
Missed
S-23
Exemption flag ignored
Settlement
Missed
S-24
Reserve-not-met lot sold
Closing
Caught
CLS-006
S-25
Invoice total drops a lot
Settlement
Caught
INV-004

--- page 2 of 2 ---
Foster Web Works, quote 2026-041
Page 2
Part 2. Work quote
Everything Brandon and I have talked about over the past year, priced by the hour. Take any or all. Hours are
firm. Rate per our agreement.
Item
Work
What you get
Hours
Needs
first
T-01
Release lock
Deploy job refuses any commit that does not have its own
complete browser run.
3
T-02
First-try reporting
Retries off for bidding, closing, settlement and payment
cases. BID-014 repeated 20 times each gate. First-try
failures shown in the report.
2
T-03
Assertion review,
bidding.spec.ts
Go through every check in the file and rewrite what needs it,
up to 6 cases.
6
T-04
Assertion review, INV
cases in settlement.spec.ts
Same for invoices and statements, up to 4 cases. If done
before 5.0 is code complete, allow 3 hours more to redo it
for the new pages.
6
T-05
Card processor sandbox
Real sandbox calls in the PAY cases, with a fresh test card
per run.
5
T-06
Staging like production
Redis queue with the same worker setup, second
application server.
5
T-07
Closing-night load test
2,000 signed-in bidders, bids arriving at closing-night rates
on staging, bid response times by percentile.
8
T-06
T-08
Edge-of-band data
Prices on, just under and just over each increment band and
the premium cap.
3
T-09
Phone and zone runs
iPhone (WebKit) and Android profiles, plus a Mountain time
run, for bidding and lot page cases.
4
T-10
Practice sale script
Thirty scripted bidders on a 40-lot sale that closes on
staging, invoices through to statements. Takes one of your
people 25 minutes to run each gate.
9
T-06
T-11
Bring back the four skipped
cases
ACC-011, BID-012, CAT-008, PAY-004.
3
T-12
Automate nine manual
cases
ACC-013, ACC-014, ADM-005, BID-015, BID-017,
CAT-015, CAT-016, CAT-017, CMS-005. Saves 110
minutes of manual time per gate.
14
T-13
Forty more catalog and
page cases
Gets the case count near 145 and closes R-14.
16
T-14
Pass-rate dashboard
Wall screen for the office.
6
T-15
Screenshot comparison
Every public page against last release. Replaces CMS-006
and CMS-009.
10
All fifteen come to 100 hours. I can start Monday, April 27, and give you up to 20 hours a week through Friday,
May 22. After that I am on another job until August.
```

## Online\_Bid\_Rules\_2026-01.pdf

[Open the file](inputs/Online_Bid_Rules_2026-01.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Online Bid Rules, January 2, 2026
Page 1
Online Bid Rules
Palisade Auction Group, Sioux Falls, South Dakota. Edition of January 2, 2026. Office copy.
These are the rules the site has to follow. The public version is in our Terms of Sale. Office questions go to
Maxine Ward (bidders) or Janet Petrov (settlement).
Class A means that getting it wrong changes who bought a lot, or what somebody owes or is owed. Under
section 9 of the Terms of Sale we make the bidder or consignor whole when that happens. Our errors, our
money.
Accounts
Rule
Class
Rule text
R-01
Bidders sign in with email and password. Five wrong passwords lock the account for 15 minutes.
R-02
Registration needs first and last name, phone, address, ZIP and email. Each new bidder gets a
welcome email.
R-03
Each bidder has one bidder number. It is never reused.
R-04
A bidder accepts the current terms before the first bid.
R-05
A password reset link works for 60 minutes.
R-06
A
Until the office approves a bidder, bids adding up to more than $50,000 in a sale are held.
R-07
A signed-in bidder is signed out after 30 idle minutes.
Catalog
Rule
Class
Rule text
R-08
Each lot page shows lot number, make, model, year, serial number, hours or miles, and location.
R-09
Lots can be searched by keyword and filtered by category, make, and county.
R-10
Each lot has at least four photos in the order the office sets.
R-11
Lots list in closing order unless the bidder picks another. Bidders can save lots.
R-12
A
Closing time is shown in the bidder's own time zone, with the zone named.
R-13
A withdrawn lot is marked, takes no bids, and comes off any invoice.
R-14
Results of past sales stay up for two years with prices and photos.

--- page 2 of 3 ---
Online Bid Rules, January 2, 2026
Page 2
Bidding
Rule
Class
Rule text
R-15
A
Bids follow the increment table below. The increment is set by the price the lot is sitting at.
R-16
A
A max bid is raised only as far as needed to stay one increment ahead.
R-17
A
If two max bids are the same, the one received first leads. A lot has one leader at any time.
R-18
The bidder sees and confirms the amount before it is placed. A placed bid cannot be withdrawn online.
R-19
A
No bid is accepted before a sale opens or after a lot closes.
R-20
A
Lot pages say whether the reserve has been met. They never show the reserve.
R-21
Bid history shows bidder numbers, never names.
R-22
Everything a bidder can do on a computer can be done on a current iPhone or Android phone.
Closing
Rule
Class
Rule text
R-23
A
Lots close in lot order, four a minute.
R-24
A
A bid of any kind in the last three minutes moves that lot's close to three minutes after the bid. This
repeats until three minutes pass with no bid.
R-25
A
A lot that closes under its reserve is a No sale. No one is told they won it.
R-26
A
On closing night the site takes a bid and answers within two seconds, however many bidders are on.
Settlement and payment
Rule
Class
Rule text
R-27
A
Buyer's premium is 10 percent of the hammer price, up to $2,500 per lot.
R-28
A
Sales tax follows the table for the pickup county. A buyer with a certificate on file pays none.
R-29
A
An invoice is the sum of its lots, premium and tax. A voided lot reverses all three.
R-30
A
A consignor is paid hammer less commission, hauling, advertising and any agreed charges.
R-31
A
One $500 card hold per bidder per sale. Holds on bidders who win nothing are released within one day.
R-32
A
Invoices over $5,000 are paid by wire or ACH. The payment page gives our account and the invoice
number as the reference.
R-33
Invoices and statements are ready within an hour of the last lot and can be seen only by their owner.
Notices
Rule
Class
Rule text
R-34
A
An outbid bidder is told on the page at once and by email or text within two minutes.
R-35
A
Only the winner gets a winning notice.
R-36
Sale announcements can be turned off with one click.

--- page 3 of 3 ---
Online Bid Rules, January 2, 2026
Page 3
Sale office and site
Rule
Class
Rule text
R-37
Every change to a lot is logged with who and when. Powered equipment needs a serial number.
R-38
Messages sent through the site reach the office.
R-39
The home page lists upcoming sales in date order.
R-40
Directions and a map are posted for every pickup yard.
Increment table (R-15)
Lot is sitting at
Next bid goes up by
Under $1,000
$25
$1,000 to $4,999
$50
$5,000 to $9,999
$100
$10,000 to $24,999
$250
$25,000 to $49,999
$500
$50,000 and over
$1,000
Example. A lot at $9,900 goes to $10,000. The next bid is $10,250.
```

## RTR-07\_Release\_Test\_Routine\_v3.2.docx

[Open the file](inputs/RTR-07_Release_Test_Routine_v3.2.docx) · Word document, 40 KB

Palisade Auction Group

**RTR-07 Release Test Routine for the Online Bidding Site**

| **Version** | **In force**   | **Written by**                    | **Approved**                     |
|-------------|----------------|-----------------------------------|----------------------------------|
| 3.2         | March 16, 2026 | Brandon Bryant, web administrator | Denise Reed, operations director |

#### 1. What this is for

Every release of palisadeauctions.com goes through this routine on staging before it goes live. If the gate is green the release ships that evening. If it is red it waits. No one ships around it.

It covers releases of the bidding site only. The accounting package, phones and office network have their own arrangements.

#### 2. Who does what

| **Who**                    | **Part**                                                                           |
|----------------------------|------------------------------------------------------------------------------------|
| Web administrator          | Starts the browser suite, reads results, makes the go or no-go call, keeps the log |
| Jin Rahman, sale clerk     | Manual cases                                                                       |
| Ethan Dunn, office systems | Manual cases                                                                       |
| Paul Herrera, developer    | On hand for fixes from 1:00 to 5:00 pm. Deploys at 7:00 pm                         |
| Timothy Foster, contractor | Looks after the suite code when asked                                              |

#### 3. Gate day

Gates are on Tuesdays. The office is quiet and there is a full day before Wednesday night closings.

1.  1:00 pm. Browser suite starts in CI against staging. 69 cases, 40 to 50 minutes.

2.  1:50 pm. Jin and Ethan start the manual cases from the top of the catalog and take the next one down as each finishes. They have until 4:50 pm.

3.  Anything that fails goes in the tracker as Found in: Release gate, with the case number.

4.  4:50 pm. Wrap up. Every case gets a result in the run history.

5.  5:00 pm. Go or no-go.

6.  7:00 pm. Paul deploys.

Hands-on time for the manual cases is about five hours between the two of them. (Jin and Ethan are each released from other work for three hours.)

#### 4. Results and the go decision

- The gate is green at a pass rate of 95 percent or better. Pass rate is cases passed over cases executed.

- Browser cases retry twice. If a case passes on any try it counts as passed.

- Cases skipped in code, or not run because time ran out, are not executed and do not count either way.

- All cases count the same.

#### 5. Fixes on gate day

- If a fix goes in during the gate and it is a big one, the browser suite is run again on the new build. The web administrator decides.

- If it is small, the failed case is run again and that is enough.

- Small changes after 5:00 pm can ride along with the release if the web administrator and Paul agree. Note them in the release log.

- Hotfixes between gates go straight out. Note them in the release log.

#### 6. Load check

Once a quarter CI runs a k6 script against the live site on a weekday morning. Passing is an average response under 500 ms with no errors. See Appendix C.

#### 7. Scoreboard

Releases 4.1 through 4.13, figures taken from the tracker and the catalog on March 13, 2026.

| **Measure**                                                             | **Result**     | **Target** |
|-------------------------------------------------------------------------|----------------|------------|
| Rules in the Online Bid Rules with at least one case                    | 39 of 40 (98%) | 95%        |
| Average gate pass rate                                                  | 96.9%          | 95%        |
| Share of problems caught at the gate (55 at the gate, 10 in production) | 85%            | 80%        |
| Cases in the catalog                                                    | 103            | 100        |
| Red gates                                                               | 0              | 0          |

#### 8. Keeping it current

A case is added when a rule is added. Cases are retired when a page goes away. The routine is looked at once a year in March.

#### Revision history

| **Version** | **Date**       | **Change**                                                                                                                                                                                                  |
|-------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | March 2025     | First version, manual list plus a starter suite.                                                                                                                                                            |
| 2.0         | May 6, 2025    | Retries turned on. The directions map kept failing for no reason and turning the board red.                                                                                                                 |
| 2.1         | August 2025    | Card hold cases rewritten for the new processor form.                                                                                                                                                       |
| 3.0         | September 2025 | Quarterly load check added. Catalog numbering settled.                                                                                                                                                      |
| 3.1         | January 2026   | New edition of the Online Bid Rules, rule numbers matched up.                                                                                                                                               |
| 3.2         | March 16, 2026 | Dropped the 45 minutes Jin spent at the start of each gate just using the site. No script, no expected results, cannot be repeated, and does not count toward coverage. Time goes back to the manual cases. |

#### Appendix A. Rule coverage by section

| **Section**            | **Rules**    | **Number of rules** | **With a case** | **Cases** |
|------------------------|--------------|---------------------|-----------------|-----------|
| Accounts               | R-01 to R-07 | 7                   | 7               | 17        |
| Catalog                | R-08 to R-14 | 7                   | 6               | 21        |
| Bidding                | R-15 to R-22 | 8                   | 8               | 18        |
| Closing                | R-23 to R-26 | 4                   | 4               | 8         |
| Settlement and payment | R-27 to R-33 | 7                   | 7               | 20        |
| Notices                | R-34 to R-36 | 3                   | 3               | 6         |
| Sale office and site   | R-37 to R-40 | 4                   | 4               | 12        |
| All                    |              | 40                  | 39              | 102       |

One case (CMS-007, the link click-through) is not tied to a rule.

#### Appendix B. Staging and production

|                                 | **Staging**                                       | **Production**                                                                                |
|---------------------------------|---------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Application servers             | 1                                                 | 2 behind a load balancer                                                                      |
| Database                        | Same engine and version, 4 GB                     | Same engine and version, 32 GB                                                                |
| Queue (email, text, photo jobs) | Runs jobs at once, inside the page request (sync) | Redis, 3 shared workers                                                                       |
| Page cache and CDN              | Off                                               | On for catalog, lot photos and public pages. Bids, sign-in and account pages are never cached |
| Card processor                  | Sandbox account                                   | Live account                                                                                  |
| Sample data                     | One sale, 120 lots, reloaded nightly              | Up to about 700 lots a sale                                                                   |
| Email                           | Caught in a staging mailbox                       | Sent                                                                                          |
| Late-bid extension              | 3 minutes                                         | 3 minutes                                                                                     |

#### Appendix C. Load check, first quarter 2026

Script load/catalog.js, run March 18, 2026, 10:15 am. 50 virtual users for five minutes, each opening the catalog, waiting three seconds and opening it again.

scenarios: (100.00%) 1 scenario, 50 max VUs, 5m30s max duration  
\* default: 50 looping VUs for 5m0s  
target: GET https://www.palisadeauctions.com/catalog  
  
checks.....................: 100.00% 4670 out of 4670  
http_req_duration..........: avg=212ms max=1.31s p(90)=297ms p(95)=341ms  
http_req_failed............: 0.00% 0 out of 4670  
http_reqs..................: 4670 15.5/s  
response header cf-cache-status: HIT 4611, MISS 59  
vus........................: 50 min=50 max=50

Previous quarters: 197 ms, 221 ms. Passed every time.

## RTR-07\_test\_catalog.xlsx

[Open the file](inputs/RTR-07_test_catalog.xlsx) · Excel workbook, 14 KB

**Sheet: Cases**

| Case | Area | Title | Method | Rule | Expected result | Planned min | Spec file | Last edited | Comment |
|---|---|---|---|---|---|---|---|---|---|
| ACC-001 | Accounts | Sign in | Auto | R-01 | Signed in, bidder number in the menu |   | accounts-catalog.spec.ts | 2025-03-11 |   |
| ACC-002 | Accounts | Five wrong passwords lock the account | Auto | R-01 | Locked 15 minutes, message shown |   | accounts-catalog.spec.ts | 2025-05-13 |   |
| ACC-003 | Accounts | Registration will not go through with blanks | Auto | R-02 | Each blank field flagged, stays on form |   | accounts-catalog.spec.ts | 2025-12-16 |   |
| ACC-004 | Accounts | New bidder gets a unique bidder number | Auto | R-03 | Number assigned, held by one account |   | accounts-catalog.spec.ts | 2025-03-12 |   |
| ACC-005 | Accounts | Terms accepted before first bid | Auto | R-04 | Bid button off and bid refused until accepted |   | accounts-catalog.spec.ts | 2025-03-12 |   |
| ACC-006 | Accounts | Address change is kept | Auto | R-02 | New address still there after reload |   | accounts-catalog.spec.ts | 2025-03-12 |   |
| ACC-007 | Accounts | Saved lots show on account page | Auto | R-11 | Saved lot listed |   | accounts-catalog.spec.ts | 2025-04-15 |   |
| ACC-008 | Accounts | Signed out after 30 idle minutes | Auto | R-07 | Back at sign-in page |   | accounts-catalog.spec.ts | 2025-03-20 |   |
| ACC-010 | Accounts | Sign out ends the session | Auto | R-07 | Account pages ask for sign-in |   | accounts-catalog.spec.ts | 2025-03-20 |   |
| ACC-011 | Accounts | Password reset link works for an hour | Auto | R-05 | Link opens new-password form |   | accounts-catalog.spec.ts | 2025-10-13 |   |
| ACC-012 | Accounts | New bidder over \$50,000 is held for approval | Manual | R-06 | Bid held at \$50,001 and above, office notified; \$50,000 goes through | 15 |   | 2025-03-28 | Two bids, one each side |
| ACC-013 | Accounts | Walk through registration form | Manual | R-02 | Blank and bad entries refused, good one goes through | 12 |   | 2025-03-28 |   |
| ACC-014 | Accounts | Sign in, wrong password, lockout | Manual | R-01 | Locks at five | 10 |   | 2025-03-28 |   |
| ACC-015 | Accounts | Office approval queue | Manual | R-06 | Approve and decline both reach the bidder | 12 |   | 2025-04-02 |   |
| ADM-001 | Sale office | New lot saves, edit log written | Auto | R-37 | Lot saved, log shows who |   | accounts-catalog.spec.ts | 2025-04-08 |   |
| ADM-002 | Sale office | Serial number required on powered equipment | Auto | R-37 | Save refused without serial |   | accounts-catalog.spec.ts | 2026-04-14 |   |
| ADM-003 | Sale office | Bidders cannot open sale office | Auto | R-37 | 403 |   | accounts-catalog.spec.ts | 2025-04-08 |   |
| ADM-004 | Sale office | Spreadsheet import brings in every row | Auto | R-37 | 120 in, 120 saved |   | accounts-catalog.spec.ts | 2025-04-09 |   |
| ADM-005 | Sale office | Enter a lot, change it, read the edit log | Manual | R-37 | Lot saved, log shows who and when | 18 |   | 2025-04-02 |   |
| ADM-006 | Sale office | Upload 20 photos, reorder, set cover | Manual | R-10 | All 20 in the order set | 20 |   | 2025-04-02 |   |
| ADM-007 | Sale office | Withdraw a lot that already has bids | Manual | R-13 | Bidding stops, bidders told, lot off invoices | 12 |   | 2025-04-02 |   |
| BID-001 | Bidding | Place a bid through the confirm step | Auto | R-18 | Confirm shows amount, bid stands, leader set |   | bidding.spec.ts | 2025-07-22 |   |
| BID-002 | Bidding | Bid below next increment refused | Auto | R-15 | Refused with the minimum stated |   | bidding.spec.ts | 2025-03-14 |   |
| BID-003 | Bidding | Signed-out visitor sent to sign in | Auto | R-01 | Sign-in page, returns to lot |   | bidding.spec.ts | 2025-03-14 |   |
| BID-004 | Bidding | Bid history hides names | Auto | R-21 | Bidder numbers only |   | bidding.spec.ts | 2025-06-03 |   |
| BID-005 | Bidding | Next bid follows the increment table | Auto | R-15 | Correct next bid in every band |   | bidding.spec.ts | 2025-03-14 | Three prices |
| BID-006 | Bidding | Max bid goes up only as far as it has to | Auto | R-16 | One increment over the runner-up |   | bidding.spec.ts | 2025-08-19 |   |
| BID-007 | Bidding | Raising your own max leaves price alone | Auto | R-16 | Price unchanged |   | bidding.spec.ts | 2025-03-14 |   |
| BID-008 | Bidding | Reserve status on lot page | Auto | R-20 | Not met, then met |   | bidding.spec.ts | 2025-03-18 |   |
| BID-009 | Bidding | Placed bid cannot be withdrawn online | Auto | R-18 | No control on page, request refused |   | bidding.spec.ts | 2025-03-18 |   |
| BID-010 | Bidding | Outbid banner appears without refresh | Auto | R-34 | Banner within 15 seconds |   | bidding.spec.ts | 2025-09-09 |   |
| BID-011 | Bidding | Bid count matches bids placed | Auto | R-21 | Count equals bids placed |   | bidding.spec.ts | 2025-06-03 |   |
| BID-012 | Bidding | Bid over approval limit is held | Auto | R-06 | Held, message shown |   | bidding.spec.ts | 2025-07-18 |   |
| BID-013 | Bidding | Quick-bid button bids one increment | Auto | R-15 | One increment up |   | bidding.spec.ts | 2025-07-22 |   |
| BID-014 | Bidding | Two bidders, same max, same moment | Auto | R-17 | One leader, the other told outbid |   | bidding.spec.ts | 2025-05-02 | Flaky, retries sort it |
| BID-015 | Bidding | Place a bid, read the confirm screen | Manual | R-18 | Amount shown is amount bid | 10 |   | 2025-04-03 |   |
| BID-016 | Bidding | Two desks, same lot, same max bid | Manual | R-17 | Earlier one leads, other told outbid | 20 |   | 2025-04-03 | Two desks side by side |
| BID-017 | Bidding | Reserve wording on lot page | Manual | R-20 | Not met, then met | 10 |   | 2025-04-03 |   |
| BID-018 | Bidding | Bid from a phone | Manual | R-22 | Search, bid, confirm, saved lots all work | 20 |   | 2025-04-03 | Office Galaxy, in the top drawer |
| CAT-001 | Catalog | Lot page shows required facts | Auto | R-08 | All facts shown |   | accounts-catalog.spec.ts | 2026-01-13 |   |
| CAT-002 | Catalog | Keyword search | Auto | R-09 | Only matching lots |   | accounts-catalog.spec.ts | 2025-11-04 |   |
| CAT-003 | Catalog | Category and make filters together | Auto | R-09 | 14 John Deere tractors |   | accounts-catalog.spec.ts | 2025-06-03 |   |
| CAT-004 | Catalog | Clear filters | Auto | R-09 | Full list back |   | accounts-catalog.spec.ts | 2025-03-11 |   |
| CAT-005 | Catalog | Sort by closing order | Auto | R-11 | Lots in number order |   | accounts-catalog.spec.ts | 2025-05-13 |   |
| CAT-006 | Catalog | Paging keeps the filter | Auto | R-11 | Page 2 still filtered |   | accounts-catalog.spec.ts | 2025-11-04 |   |
| CAT-007 | Catalog | Photo gallery opens | Auto | R-10 | Gallery shows |   | accounts-catalog.spec.ts | 2025-06-20 |   |
| CAT-008 | Catalog | Photo zoom | Auto | R-10 | Zoomed photo shows |   | accounts-catalog.spec.ts | 2025-06-20 |   |
| CAT-009 | Catalog | Closing time shown with zone | Auto | R-12 | Right local time and zone for the bidder |   | accounts-catalog.spec.ts | 2025-07-22 |   |
| CAT-010 | Catalog | Category counts add up | Auto | R-09 | Nine categories, 120 lots |   | accounts-catalog.spec.ts | 2025-08-19 |   |
| CAT-011 | Catalog | Search with no match | Auto | R-09 | No lots match |   | accounts-catalog.spec.ts | 2025-03-11 |   |
| CAT-012 | Catalog | Withdrawn lot marked, takes no bids | Auto | R-13 | Marked, bid refused |   | accounts-catalog.spec.ts | 2025-03-11 |   |
| CAT-013 | Catalog | Shared lot link | Auto | R-08 | Opens the right lot |   | accounts-catalog.spec.ts | 2025-07-22 |   |
| CAT-014 | Catalog | Related lots listed | Auto | R-08 | Up to four from same category |   | accounts-catalog.spec.ts | 2025-04-15 |   |
| CAT-015 | Catalog | Search and filters by hand | Manual | R-09 | Results match filters for category, make, keyword | 15 |   | 2025-03-27 |   |
| CAT-016 | Catalog | Read five lot pages against the sheet | Manual | R-08 | Facts match | 15 |   | 2025-03-27 |   |
| CAT-017 | Catalog | Sort and page through | Manual | R-11 | Order holds across pages | 10 |   | 2025-03-27 |   |
| CAT-019 | Catalog | Print the catalog PDF | Manual | R-08 | Prints, page breaks sensible | 12 |   | 2025-04-02 | CAT-018 dropped |
| CLS-001 | Closing | No bid accepted after close | Auto | R-19 | Refused, price unchanged |   | bidding.spec.ts | 2025-03-19 |   |
| CLS-002 | Closing | No bid accepted before opening | Auto | R-19 | Refused |   | bidding.spec.ts | 2025-03-19 |   |

… (44 more rows in the original file)

**Sheet: How to read this**

- RTR-07 test catalog, goes with the routine document v3.2
- Method: Auto runs in CI from the spec file named. Manual is done by Jin or Ethan on staging. Script is the k6 load check.
- Rule: number in Online Bid Rules, January 2026 edition.
- Planned min: hands-on minutes for one person, timed when the case was first written. Auto cases need nobody.
- Case numbers are not reused. Gaps are retired cases.
- Run in case order, top to bottom.

## accounts-catalog.spec.ts

[Open the file](inputs/accounts-catalog.spec.ts) · TypeScript code, 11 KB

```
// specs/accounts-catalog.spec.ts      ACC-*, ADM-*, CAT-*, CMS-*
// Helpers come from ./fixtures (see bidding.spec.ts for the common ones)

import { test, expect, signIn } from './fixtures';

test.describe('Accounts', () => {

  test('ACC-001 sign in', async ({ page }) => {
    await signIn(page, 'bidder.a');
    await expect(page.getByTestId('account-menu')).toContainText('Bidder 1001');
  });

  test('ACC-002 five wrong passwords lock the account', async ({ page, api }) => {
    await api.resetLockout('bidder.d');
    for (let i = 0; i < 5; i++) {
      await page.goto('/sign-in');
      await page.getByLabel('Email').fill('bidder.d@staging.palisadeauctions.com');
      await page.getByLabel('Password').fill('wrong-' + i);
      await page.getByRole('button', { name: 'Sign in' }).click();
    }
    await expect(page.getByRole('alert')).toContainText('locked for 15 minutes');
    expect((await api.user('bidder.d')).locked).toBe(true);
  });

  test('ACC-003 registration will not go through with blanks', async ({ page }) => {
    await page.goto('/register');
    await page.getByRole('button', { name: 'Register' }).click();
    for (const f of ['First name', 'Last name', 'Phone', 'Address', 'ZIP', 'Email'])
      await expect(page.getByLabel(f)).toHaveAttribute('aria-invalid', 'true');
    await expect(page).toHaveURL(/\/register$/);
  });

  test('ACC-004 new bidder gets a bidder number nobody else has', async ({ page, api }) => {
    const a = await api.registerThroughForm(page);
    const b = await api.registerThroughForm(page);
    expect(a.bidderNumber).toMatch(/^\d{4,5}$/);
    expect(a.bidderNumber).not.toBe(b.bidderNumber);
    expect(await api.countByBidderNumber(a.bidderNumber)).toBe(1);
  });

  test('ACC-005 terms must be accepted before the first bid', async ({ page, api }) => {
    const user = await api.registerThroughForm(page, { acceptTerms: false });
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByRole('button', { name: 'Review bid' })).toBeDisabled();
    expect(await api.tryBid(lot.id, user, 200)).toBe(403);
  });

  test('ACC-006 address change is kept', async ({ page, api }) => {
    const street = `${Date.now() % 9000} W Madison St`;
    await signIn(page, 'bidder.c');
    await page.goto('/account/profile');
    await page.getByLabel('Address').fill(street);
    await page.getByRole('button', { name: 'Save' }).click();
    await page.reload();
    await expect(page.getByLabel('Address')).toHaveValue(street);
  });

  test('ACC-007 saved lots show on the account page', async ({ page, api }) => {
    const lot = await api.seedLot({ title: '2014 Wishek 842N disc' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await page.getByRole('button', { name: 'Save lot' }).click();
    await page.goto('/account/saved');
    await expect(page.getByTestId('saved-lot').filter({ hasText: 'Wishek 842N' })).toBeVisible();
  });

  test('ACC-008 signed out after 30 idle minutes', async ({ page }) => {
    await page.clock.install();
    await signIn(page, 'bidder.a');
    await page.clock.fastForward('31:00');
    await page.goto('/account/profile');
    await expect(page).toHaveURL(/\/sign-in/);
  });

  test('ACC-010 sign out ends the session', async ({ page }) => {
    await signIn(page, 'bidder.a');
    await page.getByTestId('account-menu').click();
    await page.getByRole('link', { name: 'Sign out' }).click();
    await page.goto('/account/profile');
    await expect(page).toHaveURL(/\/sign-in/);
  });

  test.skip('ACC-011 password reset link works for an hour', async ({ page, api }) => {
    // mailbox polling keeps timing out, come back to this - BB 2025-10-13
    const link = await api.requestReset(page, 'bidder.b');
    await page.goto(link);
    await expect(page.getByLabel('New password')).toBeVisible();
  });
});

test.describe('Sale office', () => {

  test('ADM-001 new lot saves and shows in the edit log', async ({ page, api }) => {
    await signIn(page, 'office.1');
    const n = await api.createLotThroughForm(page, { make: 'John Deere', model: '8320R', year: 2012, hours: 5210 });
    await page.goto(`/office/lots/${n}`);
    await expect(page.getByLabel('Model')).toHaveValue('8320R');
    await expect(page.getByTestId('edit-log')).toContainText('office.1 created lot');
  });

  test('ADM-002 serial number is required on powered equipment', async ({ page }) => {
    await signIn(page, 'office.1');
    await page.goto('/office/lots/new');
    await page.getByLabel('Category').selectOption('Tractors');
    await page.getByRole('button', { name: 'Save lot' }).click();
    await expect(page.getByLabel('Serial number')).toHaveAttribute('aria-invalid', 'true');
  });

  test('ADM-003 bidders cannot open the sale office', async ({ page }) => {
    await signIn(page, 'bidder.a');
    const res = await page.goto('/office/lots');
    expect(res?.status()).toBe(403);
  });

  test('ADM-004 spreadsheet import brings in every row', async ({ page, api }) => {
    await signIn(page, 'office.1');
    const sale = await api.importSheet(page, 'fixtures/lots-120.xlsx');
    expect(await api.lotCount(sale.id)).toBe(120);
    await page.goto(`/office/sales/${sale.id}`);
    await expect(page.getByTestId('import-summary')).toHaveText('120 lots added, 0 skipped');
  });
});

test.describe('Catalog', () => {

  test('CAT-001 lot page shows the required facts', async ({ page, api }) => {
    const lot = await api.seedLot({ make: 'Case IH', model: '1255', year: 2017, serial: 'YGS017622', hours: 0, location: 'Canton, SD' });
    await page.goto(`/lots/${lot.id}`);
    for (const t of ['Case IH', '1255', '2017', 'YGS017622', 'Canton, SD', `Lot ${lot.number}`])
      await expect(page.getByTestId('lot-facts')).toContainText(t);
  });

  test('CAT-002 keyword search', async ({ page, api }) => {
    await api.seedLot({ title: 'Brandt 1370XL auger' });
    await page.goto('/catalog?q=brandt');
    await expect(page.getByTestId('lot-card').first()).toContainText('Brandt 1370XL');
    await expect(page.getByTestId('lot-card').filter({ hasNotText: /brandt/i })).toHaveCount(0);
  });

  test('CAT-003 category and make filters work together', async ({ page }) => {
    await page.goto('/catalog');
    await page.getByLabel('Category').selectOption('Tractors');
    await page.getByLabel('Make').selectOption('John Deere');
    await expect(page.getByTestId('result-count')).toHaveText('14 lots');
    await expect(page.getByTestId('lot-card').filter({ hasNotText: 'John Deere' })).toHaveCount(0);
  });

  test('CAT-004 clear filters brings everything back', async ({ page }) => {
    await page.goto('/catalog?category=tractors');
    await expect(page.getByTestId('result-count')).toHaveText('31 lots');
    await page.getByRole('button', { name: 'Clear filters' }).click();
    await expect(page.getByTestId('result-count')).toHaveText('120 lots');
  });

  test('CAT-005 sort by closing order', async ({ page }) => {
    await page.goto('/catalog?sort=closing');
    const nums = await page.getByTestId('lot-number').allTextContents();
    expect(nums).toHaveLength(24);
    expect(nums.map(Number)).toEqual([...nums.map(Number)].sort((a, b) => a - b));
  });

  test('CAT-006 paging keeps the filter', async ({ page }) => {
    await page.goto('/catalog?category=tractors');
    await page.getByRole('link', { name: 'Next' }).click();
    await expect(page).toHaveURL(/category=tractors.*page=2/);
    await expect(page.getByTestId('lot-card')).toHaveCount(7);
  });

  test('CAT-007 photo gallery opens', async ({ page, api }) => {
    const lot = await api.seedLot({ photos: 6 });
    await page.goto(`/lots/${lot.id}`);
    await page.getByTestId('thumb').first().click();
    expect(page.getByTestId('gallery')).toBeTruthy();
  });

  test.skip('CAT-008 photo zoom', async ({ page, api }) => {
    // zoom library swapped out, selectors all wrong - BB 2025-06-20
    const lot = await api.seedLot({ photos: 6 });
    await page.goto(`/lots/${lot.id}`);
    await page.getByTestId('thumb').first().dblclick();
    await expect(page.getByTestId('zoomed')).toBeVisible();
  });

  test('CAT-009 closing time is shown with the zone', async ({ page, api }) => {
    const lot = await api.seedLot({ closesAt: '2026-06-10T19:00:00-05:00' });
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('close-time')).toHaveText('Wed, Jun 10, 7:00 PM CDT');
  });

  test('CAT-010 category counts add up', async ({ page }) => {
    await page.goto('/catalog');
    const counts = await page.getByTestId('category-count').allTextContents();
    expect(counts.length).toBe(9);
    expect(counts.map(Number).reduce((a, b) => a + b, 0)).toBe(120);
  });

  test('CAT-011 search with no match', async ({ page }) => {
    await page.goto('/catalog?q=zzqqx');
    await expect(page.getByText('No lots match')).toBeVisible();
    await expect(page.getByTestId('lot-card')).toHaveCount(0);
  });

  test('CAT-012 withdrawn lot is marked and takes no bids', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', status: 'withdrawn' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('lot-status')).toHaveText('Withdrawn');
    expect(await api.tryBid(lot.id, 'bidder.a', 500)).toBe(409);
  });

  test('CAT-013 shared lot link opens the right lot', async ({ page, api }) => {
    const lot = await api.seedLot({ title: 'Kinze 3600 planter' });
    await page.goto(`/s/${lot.shareCode}`);
    await expect(page.getByRole('heading', { level: 1 })).toContainText('Kinze 3600');
  });

  test('CAT-014 related lots are listed', async ({ page, api }) => {
    const lot = await api.seedLot({ category: 'Tillage' });
    await page.goto(`/lots/${lot.id}`);
    const related = await page.getByTestId('related-lot').count();
    expect(related >= 0).toBe(true);
  });
});

test.describe('Site pages', () => {

  test('CMS-001 home page lists upcoming sales in date order', async ({ page, api }) => {
    const sales = await api.upcomingSales();
    await page.goto('/');
    await expect(page.getByTestId('sale-title')).toHaveText(sales.map(s => s.title));
  });

  test('CMS-002 contact form reaches the office mailbox', async ({ page, api }) => {
    const ref = `gate ${Date.now()}`;
    await page.goto('/contact');
    await page.getByLabel('Name').fill('Gate Check');
    await page.getByLabel('Email').fill('gate@staging.palisadeauctions.com');
    await page.getByLabel('Message').fill(ref);
    await page.getByRole('button', { name: 'Send' }).click();
    const mail = await api.waitForMail('office', 'Website message', { withinSec: 120 });
    expect(mail.body).toContain(ref);
  });

  test('CMS-003 terms page shows the current edition', async ({ page }) => {
    await page.goto('/terms');
    await expect(page.getByTestId('edition')).toHaveText('Edition of January 2, 2026');
  });

  test('CMS-004 map loads on the directions page', async ({ page }) => {
    await page.goto('/directions');
    const map = page.frameLocator('iframe[title="Map"]');
    await expect(map.getByRole('button', { name: 'Zoom in' })).toBeVisible({ timeout: 30_000 });
  });
});
```

## bidding.spec.ts

[Open the file](inputs/bidding.spec.ts) · TypeScript code, 11 KB

```
// specs/bidding.spec.ts      BID-* and CLS-*
// Helpers come from ./fixtures:
//   api.seedLot({...})        makes a lot on staging, returns { id, closesAt, ... }
//   api.placeMax(lot, user, $) places a max bid for another bidder straight through the bid service
//   api.lot(id)               reads the stored lot row (price, leader, status, closes_at) from the staging database
//   signIn(page, user)        signs in through the form
//   placeMax(page, $)         types a max bid and confirms it, as a bidder would
// Staging has four stock bidders: bidder.a to bidder.d

import { test, expect, signIn, placeMax } from './fixtures';

test.describe('Bidding', () => {

  test('BID-001 place a bid through the confirm step', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 500 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await page.getByLabel('Your bid').fill('525');
    await page.getByRole('button', { name: 'Review bid' }).click();
    await expect(page.getByTestId('confirm-amount')).toHaveText('$525');
    await page.getByRole('button', { name: 'Place bid' }).click();
    await expect(page.getByTestId('current-price')).toHaveText('$525');
    expect((await api.lot(lot.id)).leader).toBe('bidder.a');
  });

  test('BID-002 bid below the next increment is refused', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 2000, leader: 'bidder.b' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await page.getByLabel('Your bid').fill('2010');
    await page.getByRole('button', { name: 'Review bid' }).click();
    await expect(page.getByRole('alert')).toContainText('Minimum bid is $2,050');
    expect((await api.lot(lot.id)).price).toBe(2000);
  });

  test('BID-003 signed-out visitor is sent to sign in', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await page.goto(`/lots/${lot.id}`);
    await page.getByRole('button', { name: 'Sign in to bid' }).click();
    await expect(page).toHaveURL(/\/sign-in\?next=/);
  });

  test('BID-004 bid history shows bidder numbers, never names', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await api.placeMax(lot.id, 'bidder.b', 400);
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}/history`);
    const history = page.getByTestId('bid-history');
    await expect(history).toContainText('Bidder 1002');
    await expect(history).not.toContainText('Bergstrom');
  });

  for (const [price, next] of [[4000, 4050], [7500, 7600], [15000, 15250]]) {
    test(`BID-005 next bid after $${price} is $${next}`, async ({ page, api }) => {
      const lot = await api.seedLot({ opensAt: 'past', price, leader: 'bidder.b' });
      await signIn(page, 'bidder.a');
      await page.goto(`/lots/${lot.id}`);
      await expect(page.getByTestId('next-bid')).toHaveText(`$${next.toLocaleString('en-US')}`);
    });
  }

  test('BID-006 max bid goes up only as far as it has to', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await placeMax(page, 3000);
    await api.placeMax(lot.id, 'bidder.b', 2000);
    await page.reload();
    await expect(page.getByTestId('current-price')).toHaveText('$2,050');
    expect((await api.lot(lot.id)).leader).toBe('bidder.a');
  });

  test('BID-007 raising your own max does not raise the price', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await placeMax(page, 2000);
    const before = (await api.lot(lot.id)).price;
    await placeMax(page, 5000);
    expect((await api.lot(lot.id)).price).toBe(before);
  });

  test('BID-008 reserve status on the lot page', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000, reserve: 5000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('reserve')).toHaveText('Reserve not met');
    await api.placeMax(lot.id, 'bidder.b', 6000);
    await api.placeMax(lot.id, 'bidder.c', 5500);
    await page.reload();
    await expect(page.getByTestId('reserve')).toHaveText('Reserve met');
  });

  test('BID-009 a placed bid cannot be withdrawn online', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await placeMax(page, 200);
    await expect(page.getByTestId('my-bid')).toBeVisible();
    await expect(page.getByRole('button', { name: /retract|cancel bid|withdraw/i })).toHaveCount(0);
    expect(await api.tryDeleteBid(lot.id, 'bidder.a')).toBe(403);
  });

  test('BID-010 outbid banner appears without a refresh', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await placeMax(page, 1500);
    await api.placeMax(lot.id, 'bidder.b', 2500);
    try {
      await expect(page.getByTestId('outbid-banner')).toBeVisible({ timeout: 15_000 });
    } catch (e) {
      console.log('banner slow on staging, continuing');
    }
  });

  test('BID-011 bid count matches the bids placed', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 100 });
    await api.placeMax(lot.id, 'bidder.b', 300);
    await api.placeMax(lot.id, 'bidder.c', 400);
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}/history`);
    const rows = await page.getByTestId('bid-row').count();
    expect(rows).toBeGreaterThanOrEqual(0);
  });

  test.skip('BID-012 bid over the approval limit is held', async ({ page, api }) => {
    // needs a way to clear approvals between runs - BB 2025-07-18
    const lot = await api.seedLot({ opensAt: 'past', price: 48000 });
    await signIn(page, 'bidder.new');
    await page.goto(`/lots/${lot.id}`);
    await placeMax(page, 55000);
    await expect(page.getByRole('alert')).toContainText('waiting for office approval');
  });

  test('BID-013 quick-bid button bids one increment', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 2000, leader: 'bidder.b' });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await page.getByRole('button', { name: 'Bid $2,050' }).click();
    await page.getByRole('button', { name: 'Place bid' }).click();
    expect((await api.lot(lot.id)).price).toBe(2050);
  });

  test('BID-014 two bidders enter the same max at the same moment', async ({ browser, api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    const a = await (await browser.newContext()).newPage();
    const b = await (await browser.newContext()).newPage();
    await signIn(a, 'bidder.a');
    await signIn(b, 'bidder.b');
    await Promise.all([a.goto(`/lots/${lot.id}`), b.goto(`/lots/${lot.id}`)]);
    await Promise.all([placeMax(a, 5000), placeMax(b, 5000)]);
    await Promise.all([a.reload(), b.reload()]);
    const winning = await a.getByText('You are winning').count()
                  + await b.getByText('You are winning').count();
    expect(winning, '"You are winning" badges for one lot').toBe(1);
  });
});

test.describe('Closing', () => {

  test('CLS-001 no bid accepted after close', async ({ page, api }) => {
    const lot = await api.seedLot({ closesInSec: 20, price: 1000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await api.waitUntilClosed(lot.id);
    expect(await api.tryBid(lot.id, 'bidder.a', 2000)).toBe(409);
    expect((await api.lot(lot.id)).price).toBe(1000);
    await page.reload();
    await expect(page.getByLabel('Your bid')).toBeDisabled();
  });

  test('CLS-002 no bid accepted before the sale opens', async ({ page, api }) => {
    const lot = await api.seedLot({ opensAt: 'tomorrow', price: 1000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('bid-form')).toContainText('Bidding opens');
    expect(await api.tryBid(lot.id, 'bidder.a', 1500)).toBe(409);
  });

  test('CLS-003 max bid in the final three minutes extends the lot', async ({ page, api }) => {
    const lot = await api.seedLot({ closesInSec: 150, price: 3000 });
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await api.placeMax(lot.id, 'bidder.b', 4000);
    await placeMax(page, 4500);
    const extended = page.getByTestId('extended-badge');
    if (await extended.isVisible()) {
      const now = await api.lot(lot.id);
      expect(now.closes_at.getTime()).toBeGreaterThan(lot.closesAt.getTime());
    }
  });

  test('CLS-004 lots close in order, four a minute', async ({ page, api }) => {
    const sale = await api.seedSale({ lots: 12, firstCloseInSec: 60 });
    await page.goto(`/sales/${sale.id}?sort=closing`);
    for (let i = 0; i < 12; i++) {
      const closeTime = page.getByTestId('lot-card').nth(i).getByTestId('close-time');
      expect(closeTime).toBeTruthy();
    }
  });

  test('CLS-005 page shows Closed when the clock runs out', async ({ page, api }) => {
    const lot = await api.seedLot({ closesInSec: 15, price: 1000 });
    await page.goto(`/lots/${lot.id}`);
    await api.waitUntilClosed(lot.id);
    await expect(page.getByTestId('countdown')).toHaveText('Closed');
    await expect(page.getByRole('button', { name: 'Sign in to bid' })).toHaveCount(0);
  });

  test('CLS-006 reserve not met closes as No sale', async ({ page, api }) => {
    const lot = await api.seedLot({ closesInSec: 20, price: 1000, reserve: 9000, leader: 'bidder.b' });
    await api.waitUntilClosed(lot.id);
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('lot-status')).toHaveText('No sale');
    expect((await api.lot(lot.id)).status).toBe('no_sale');
    expect(await api.mailCount('bidder.b', 'You won')).toBe(0);
  });

  test('CLS-007 each late bid extends the lot again', async ({ page, api }) => {
    const lot = await api.seedLot({ closesInSec: 150, price: 3000 });
    let n = 0;
    await page.route(`**/api/lots/${lot.id}/state`, route =>
      route.fulfill({ json: { status: 'open', extended: true, extensions: ++n } }));
    await signIn(page, 'bidder.a');
    await page.goto(`/lots/${lot.id}`);
    await expect(page.getByTestId('extended-badge')).toBeVisible();
    await page.getByRole('button', { name: 'Refresh' }).click();
    await expect(page.getByTestId('extension-count')).not.toHaveText('0');
  });
});
```

## defects\_export\_2026-04-17.csv

[Open the file](inputs/defects_export_2026-04-17.csv) · CSV table, 17 KB

| Ticket | Opened | Opened by | Found in | Release | Severity | Area | Title | Description | Found by case | Status | Resolution | Duplicate of | Fixed in | Impact USD | Impact note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-2207 | 2025-04-22 14:27 | Jin Rahman | Release gate | 4.1 | Sev 3 | Catalog | Sort by closing order puts lot 10 ahead of lot 2 | Sorting as text, not number. | CAT-005 | Closed | Fixed |   | 4.2 |   |   |
| WEB-2213 | 2025-04-22 14:44 | Brandon Bryant | Release gate | 4.1 | Sev 3 | Site pages | Home page check failed |   | CMS-001 | Closed | Sale title wording changed on staging. Check updated, site OK. |   |   |   |   |
| WEB-2218 | 2025-04-22 16:42 | Jin Rahman | Release gate | 4.1 | Sev 4 | Site pages | Home page calendar has the wrong weekday for two sales | Dates right, weekdays from last year. | CMS-005 | Closed | Fixed |   | 4.2 |   |   |
| WEB-2224 | 2025-05-13 14:03 | Jin Rahman | Release gate | 4.2 | Sev 2 | Bidding | Back button after confirming puts the bid in twice | Used the back arrow on purpose. \$525 then \$550, both mine. |   | Closed | Fixed |   | 4.2 |   |   |
| WEB-2226 | 2025-05-13 14:05 | Ethan Dunn | Release gate | 4.2 | Sev 3 | Catalog | Search with no match shows the whole catalog | Should say No lots match. | CAT-011 | Closed | Fixed |   | 4.2 |   |   |
| WEB-2230 | 2025-05-13 14:12 | Ethan Dunn | Release gate | 4.2 | Sev 2 | Accounts | Lockout count starts over when the page is refreshed | You can guess forever if you refresh between tries. | ACC-002 | Closed | Fixed |   | 4.2 |   |   |
| WEB-2234 | 2025-05-13 14:28 | Brandon Bryant | Release gate | 4.2 | Sev 3 | Bidding | Place-bid check failed |   | BID-001 | Closed | Button renamed from Submit bid. Check updated, site OK. |   |   |   |   |
| WEB-2242 | 2025-05-13 15:23 | Ethan Dunn | Release gate | 4.2 | Sev 3 | Sale office | Photo 13 onward comes in upside down from iPad | Orientation tag ignored by the new uploader. | ADM-006 | Closed | Fixed |   | 4.2 |   |   |
| WEB-2246 | 2025-05-13 16:43 | Ethan Dunn | Release gate | 4.2 | Sev 3 |   | Photos upside down on lot 3 |   |   | Duplicate | Same as other | WEB-2242 |   |   |   |
| WEB-2248 | 2025-06-03 14:05 | Ethan Dunn | Release gate | 4.3 | Sev 3 | Catalog | Make filter drops out when category is changed | Counts show 31, not 14. | CAT-003 | Closed | Fixed |   | 4.3 |   |   |
| WEB-2255 | 2025-06-03 14:30 | Ethan Dunn | Release gate | 4.3 | Sev 3 | Bidding | Bid history shows last name for phone bidders | Came in with the speed-up, template used the wrong field. | BID-004 | Closed | Fixed |   | 4.3 |   |   |
| WEB-2262 | 2025-06-03 14:42 | Brandon Bryant | Release gate | 4.3 | Sev 4 | Accounts | Saved-lots check failed |   | ACC-007 | Closed | Test ID moved. Check updated, site OK. |   |   |   |   |
| WEB-2268 | 2025-06-03 15:16 | Ethan Dunn | Release gate | 4.3 | Sev 4 | Site pages | News page has no news since March |   |   | Not a bug | Content, not a bug. Passed to Aaron. |   |   |   |   |
| WEB-2272 | 2025-06-03 16:24 | Jin Rahman | Release gate | 4.3 | Sev 4 | Catalog | Catalog PDF cuts the last line on each page | Letter paper only. | CAT-019 | Closed | Fixed |   | 4.3 |   |   |
| WEB-2277 | 2025-06-11 20:03 | Maxine Ward | Production | 4.3 | Sev 1 | Bidding | Lot 318: two bidders both told they were winning | Both had entered a \$46,000 max within the same second. Both pages said You are winning and both got the email. |   | Closed, could not reproduce | Could not make it happen on staging by hand. Lot re-offered. Watching. |   |   | 11250 | Re-offered, lower hammer, freight refunded to one buyer |
| WEB-2281 | 2025-06-11 21:34 | Brandon Bryant | Production | 4.2 | Sev 1 | Closing | Nine lots closed without extending after a late max bid | Plain bids in the last three minutes extended the lot. A max bid that took the lead in the last three minutes did not. Nine lots hammered early, six bidders called that night. |   | Closed | Max-bid path never called the extension. In since 4.2 when max bids moved. Lots re-offered. |   | 4.4 | 18400 | Re-offer shortfall made good to consignors |
| WEB-2285 | 2025-06-12 16:08 | Maxine Ward | Support desk | 4.2 | Sev 1 | Closing | Lot closed on me at 7:41 | Caller had the top max, says clock never moved. |   | Duplicate | Same as other | WEB-2281 |   | 2100 | in the other ticket |
| WEB-2287 | 2025-06-24 14:11 | Jin Rahman | Release gate | 4.4 | Sev 2 | Settlement | Invoice charges premium on a withdrawn lot | Withdrew lot 9 after a bid and then closed the sale. |   | Closed | Fixed |   | 4.4 |   |   |
| WEB-2296 | 2025-06-24 14:23 | Brandon Bryant | Release gate | 4.4 | Sev 3 | Settlement | Invoice PDF check failed |   | INV-007 | Closed | File name format changed on purpose. Check updated, site OK. |   |   |   |   |
| WEB-2302 | 2025-06-24 14:32 | Jin Rahman | Release gate | 4.4 | Sev 3 | Catalog | Share link opens the sale, not the lot | Only when the lot number has a letter in it. | CAT-013 | Closed | Fixed |   | 4.5 |   |   |
| WEB-2304 | 2025-06-24 14:46 | Brandon Bryant | Release gate | 4.4 | Sev 3 | Settlement | Invoice total check failed |   | INV-004 | Closed | Page redesigned, check was looking for old heading. Updated, site OK. |   |   |   |   |
| WEB-2311 | 2025-07-17 14:34 | Janet Petrov | Support desk | 4.4 | Sev 2 | Settlement | Premium over \$2,500 on big lots | Eleven lots over \$25,000 were charged the full 10 percent. Buyer of the 8345R was charged \$14,200 premium. |   | Closed | Cap line lost in the June 24 edit of premium.php. Put back. |   | 4.5 | 6900 | Processor fees, goodwill credits, and Janet's overtime re-issuing |
| WEB-2316 | 2025-07-22 14:02 | Brandon Bryant | Release gate | 4.5 | Sev 3 | Bidding | Place-bid check failed |   | BID-001 | Closed | Confirm box moved in redesign. Check updated, site OK. |   |   |   |   |
| WEB-2323 | 2025-07-22 14:16 | Jin Rahman | Release gate | 4.5 | Sev 1 | Closing | Closed lot opens again if the office edits its description | Closed, sold, then Maxine fixed a typo and it took another bid. |   | Closed | Fixed |   | 4.5 |   |   |
| WEB-2326 | 2025-07-22 14:31 | Brandon Bryant | Release gate | 4.5 | Sev 3 | Bidding | Quick-bid check failed |   | BID-013 | Closed | Button text changed. Check updated, site OK. |   |   |   |   |
| WEB-2335 | 2025-07-22 14:45 | Ethan Dunn | Release gate | 4.5 | Sev 3 | Accounts | Address goes back to the old one after saving | Cache not cleared. | ACC-006 | Closed | Fixed |   | 4.5 |   |   |
| WEB-2344 | 2025-07-22 15:18 | Ethan Dunn | Release gate | 4.5 | Sev 4 | Sale office | Edit log time is an hour off | Daylight time. | ADM-005 | Closed | Fixed |   | 4.5 |   |   |
| WEB-2346 | 2025-07-22 16:01 | Ethan Dunn | Release gate | 4.5 | Sev 3 |   | Address will not save |   |   | Duplicate | Same as other | WEB-2335 |   |   |   |
| WEB-2349 | 2025-08-06 19:59 | Maxine Ward | Support desk | 4.5 | Sev 2 | Catalog | West River bidders an hour out on closing time | Close time printed as 7:00 PM MDT for a sale closing 7:00 Central. Bidders in Rapid City and Wyoming thought they had another hour. |   | Closed | Label used the bidder's zone, time did not. Converted both. |   | 4.6 | 3100 | Two lots re-offered |
| WEB-2357 | 2025-08-06 20:40 | Maxine Ward | Support desk | 4.5 | Sev 2 | Bidding | Cannot press Place bid on iPhone | Sticky bar sits on top of the button in Safari on iPhone. Fine on the office phone. |   | Closed | Safe-area padding added. |   | 4.6 | 4800 | Commission given up on three lots, estimate |
| WEB-2360 | 2025-08-07 16:02 | Maxine Ward | Support desk | 4.5 | Sev 2 | Bidding | iPhone will not bid |   |   | Duplicate | Same as other | WEB-2357 |   |   |   |
| WEB-2363 | 2025-08-19 14:03 | Brandon Bryant | Release gate | 4.6 | Sev 4 | Payments | Declined-card check failed |   | PAY-003 | Closed | Message reworded. Check updated, site OK. |   |   |   |   |
| WEB-2369 | 2025-08-19 14:11 | Ethan Dunn | Release gate | 4.6 | Sev 3 | Catalog | Category counts include withdrawn lots | Adds to 123. | CAT-010 | Closed | Fixed |   | 4.6 |   |   |
| WEB-2378 | 2025-08-19 14:24 | Jin Rahman | Release gate | 4.6 | Sev 3 | Accounts | Two tabs open, sign out in one, other still shows my bids |   |   | Closed | Fixed |   | 4.6 |   |   |
| WEB-2385 | 2025-08-19 14:46 | Ethan Dunn | Release gate | 4.6 | Sev 2 | Bidding | Max bid jumps straight to the full amount | Price went to \$3,000 when it should have been \$2,050. | BID-006 | Closed | Fixed |   | 4.6 |   |   |
| WEB-2390 | 2025-08-19 16:14 | Ethan Dunn | Release gate | 4.6 | Sev 4 | Catalog | Catalog PDF prints two blank pages at the end |   | CAT-019 | Closed | Fixed |   | 4.6 |   |   |
| WEB-2393 | 2025-08-28 14:54 | Janet Petrov | Production | 4.6 | Sev 1 | Payments | Card hold taken twice, 31 bidders | Second tap on Save card made a second \$500 hold at the processor. Some were there ten days. |   | Closed | Request now carries a one-time key. |   | 4.7 | 9600 | Fee refunds, overdraft claims, processor penalty |
| WEB-2400 | 2025-08-29 14:18 | Janet Petrov | Support desk | 4.6 | Sev 1 | Payments | Charged \$1,000 not \$500 |   |   | Duplicate | Same as other | WEB-2393 |   | 500 | in the other ticket |
| WEB-2409 | 2025-09-16 14:22 | Jin Rahman | Release gate | 4.7 | Sev 3 | Notices | Outbid email has the lot title of the previous lot | Only if you are outbid on two in the same minute. |   | Closed | Fixed |   | 4.8 |   |   |
| WEB-2416 | 2025-09-16 14:35 | Ethan Dunn | Release gate | 4.7 | Sev 3 | Sale office | Import skips rows with a blank model | 118 of 120 came in. | ADM-004 | Closed | Fixed |   | 4.8 |   |   |
| WEB-2421 | 2025-09-16 14:36 | Brandon Bryant | Release gate | 4.7 | Sev 4 | Notices | Welcome email check failed |   | NTF-001 | Closed | Subject line changed. Check updated, site OK. |   |   |   |   |
| WEB-2424 | 2025-09-16 15:45 | Ethan Dunn | Release gate | 4.7 | Sev 4 | Catalog | Can the photos be bigger? |   |   | Not a bug | Request. Parked. |   |   |   |   |
| WEB-2430 | 2025-09-24 21:28 | Maxine Ward | Support desk | 4.7 | Sev 2 | Notices | Outbid emails 25 to 40 minutes late | Six people said they were outbid and heard about it after the lot had closed. |   | Closed | Emails sat behind the photo jobs in the production queue. Given their own queue. |   | 4.8 | 2700 | Commission reduced on two lots |
| WEB-2439 | 2025-10-14 14:07 | Jin Rahman | Release gate | 4.8 | Sev 1 | Bidding | Other bidders' max amounts are in the lot feed | Opened the feed address in the browser. You can read everybody's ceiling. |   | Closed | Fixed |   | 4.8 |   |   |
| WEB-2444 | 2025-10-14 14:16 | Ethan Dunn | Release gate | 4.8 | Sev 3 | Catalog | Page 2 loses the category filter |   | CAT-006 | Closed | Fixed |   | 4.8 |   |   |
| WEB-2453 | 2025-10-17 15:18 | Ethan Dunn | Support desk | 4.8 | Sev 3 | Catalog | County filter: Lincoln shows Minnehaha lots | County list is off by one since the index rebuild. |   | Closed | Fixed lookup. |   | 4.9 |   |   |
| WEB-2459 | 2025-10-23 11:33 | Janet Petrov | Support desk | 4.8 | Sev 3 | Bidding | My bid was not accepted | Bid came in 40 seconds after the lot closed. |   | Not a bug | Explained, rule on closing |   |   |   |   |
| WEB-2464 | 2025-11-04 14:31 | Ethan Dunn | Release gate | 4.9 | Sev 3 | Catalog | Search for a make returns lots from closed sales |   | CAT-002 | Closed | Fixed |   | 4.9 |   |   |
| WEB-2471 | 2025-11-04 14:37 | Jin Rahman | Release gate | 4.9 | Sev 2 | Settlement | Lot lands on the wrong consignor's statement after renumbering | Renumbered 14 to 14A the way the office really does it. |   | Closed | Fixed |   | 4.9 |   |   |
| WEB-2477 | 2025-11-04 14:44 | Jin Rahman | Release gate | 4.9 | Sev 3 | Sale office | Renumbered lot loses its photos |   |   | Closed | Fixed |   | 4.9 |   |   |
| WEB-2484 | 2025-11-04 14:46 | Brandon Bryant | Release gate | 4.9 | Sev 4 | Catalog | Paging check failed |   | CAT-006 | Closed | Staging had 119 lots. Reloaded the sample sale, site OK. |   |   |   |   |
| WEB-2487 | 2025-11-04 16:11 | Ethan Dunn | Release gate | 4.9 | Sev 3 |   | Search shows last year's tractors |   |   | Duplicate | Same as other | WEB-2464 |   |   |   |
| WEB-2491 | 2025-11-13 11:07 | Janet Petrov | Production | 4.9 | Sev 2 | Settlement | Exempt farm buyers charged sales tax | 23 buyers with certificates on file were taxed. The exemption flag was not read from the new table. |   | Closed | Flag read restored, invoices re-issued. |   | 4.10 | 5200 | Refunds already remitted, staff time, two buyers credited |
| WEB-2498 | 2025-11-20 09:25 | Ethan Dunn | Support desk | 4.9 | Sev 4 | Site pages | Newsletter sign-up box does nothing in News |   |   | Closed | Script tag restored. |   | 4.10 |   |   |
| WEB-2507 | 2025-11-25 14:05 | Jin Rahman | Release gate | 4.10 | Sev 3 | Bidding | Bid box keeps the old minimum after somebody else bids | Says \$500 minimum when it is \$525. |   | Closed | Fixed |   | 4.10 |   |   |
| WEB-2515 | 2025-11-25 14:13 | Brandon Bryant | Release gate | 4.10 | Sev 3 | Catalog | Clear-filters check failed |   | CAT-004 | Closed | Staging had 121 lots. Reloaded the sample sale, site OK. |   |   |   |   |
| WEB-2520 | 2025-11-25 14:17 | Jin Rahman | Release gate | 4.10 | Sev 3 | Site pages | Home page lists January sales above December |   | CMS-001 | Closed | Fixed |   | 4.10 |   |   |
| WEB-2526 | 2025-11-25 15:22 | Ethan Dunn | Release gate | 4.10 | Sev 2 | Sale office | Withdrawn lot still takes bids until the page is refreshed | Two desks, I withdrew it and Ethan could still bid. | ADM-007 | Closed | Fixed |   | 4.10 |   |   |
| WEB-2532 | 2025-12-03 20:15 | Brandon Bryant | Production | 4.10 | Sev 1 | Bidding | Lots 122 and 407: two winners each | Same max from two bidders at the same second, twice in one night. Both pairs got the winning email. |   | Closed | Row lock added in 4.11. Closed. |   | 4.11 | 14300 | One buyer had already sent a truck from Pierre |

… (27 more rows in the original file)

## gate\_run\_history.csv

[Open the file](inputs/gate_run_history.csv) · CSV table, 232 KB

| run\_id | release | build | case\_id | method | browser | attempt | started\_at | finished\_at | result | run\_by | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G-4.1-1 | 4.1 | 9c1e07a | ACC-001 | auto | chromium | 1 | 2025-04-22 13:00:11 | 2025-04-22 13:01:00 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-002 | auto | chromium | 1 | 2025-04-22 13:01:01 | 2025-04-22 13:01:49 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-003 | auto | chromium | 1 | 2025-04-22 13:01:50 | 2025-04-22 13:02:33 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-004 | auto | chromium | 1 | 2025-04-22 13:02:34 | 2025-04-22 13:03:12 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-005 | auto | chromium | 1 | 2025-04-22 13:03:13 | 2025-04-22 13:03:46 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-006 | auto | chromium | 1 | 2025-04-22 13:03:47 | 2025-04-22 13:04:15 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-007 | auto | chromium | 1 | 2025-04-22 13:04:16 | 2025-04-22 13:04:58 | failed | ci | page.goto: Timeout 30000ms exceeded |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-007 | auto | chromium | 2 | 2025-04-22 13:04:59 | 2025-04-22 13:05:31 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-008 | auto | chromium | 1 | 2025-04-22 13:05:32 | 2025-04-22 13:05:58 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-010 | auto | chromium | 1 | 2025-04-22 13:05:59 | 2025-04-22 13:06:45 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ACC-011 | auto | chromium | 1 | 2025-04-22 13:06:46 | 2025-04-22 13:07:38 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ADM-001 | auto | chromium | 1 | 2025-04-22 13:07:39 | 2025-04-22 13:07:54 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ADM-002 | auto | chromium | 1 | 2025-04-22 13:07:55 | 2025-04-22 13:08:54 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ADM-003 | auto | chromium | 1 | 2025-04-22 13:08:55 | 2025-04-22 13:09:47 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | ADM-004 | auto | chromium | 1 | 2025-04-22 13:09:48 | 2025-04-22 13:10:57 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-001 | auto | chromium | 1 | 2025-04-22 13:10:58 | 2025-04-22 13:11:26 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-002 | auto | chromium | 1 | 2025-04-22 13:11:27 | 2025-04-22 13:11:49 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-003 | auto | chromium | 1 | 2025-04-22 13:11:50 | 2025-04-22 13:12:10 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-004 | auto | chromium | 1 | 2025-04-22 13:12:11 | 2025-04-22 13:12:24 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-005 | auto | chromium | 1 | 2025-04-22 13:12:25 | 2025-04-22 13:13:19 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-006 | auto | chromium | 1 | 2025-04-22 13:13:20 | 2025-04-22 13:14:14 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-007 | auto | chromium | 1 | 2025-04-22 13:14:15 | 2025-04-22 13:14:53 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-008 | auto | chromium | 1 | 2025-04-22 13:14:54 | 2025-04-22 13:15:35 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-009 | auto | chromium | 1 | 2025-04-22 13:15:36 | 2025-04-22 13:16:21 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-010 | auto | chromium | 1 | 2025-04-22 13:16:22 | 2025-04-22 13:16:46 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-011 | auto | chromium | 1 | 2025-04-22 13:16:47 | 2025-04-22 13:17:07 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-012 | auto | chromium | 1 | 2025-04-22 13:17:08 | 2025-04-22 13:17:26 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-013 | auto | chromium | 1 | 2025-04-22 13:17:27 | 2025-04-22 13:17:43 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | BID-014 | auto | chromium | 1 | 2025-04-22 13:17:44 | 2025-04-22 13:18:26 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-001 | auto | chromium | 1 | 2025-04-22 13:18:27 | 2025-04-22 13:19:07 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-002 | auto | chromium | 1 | 2025-04-22 13:19:08 | 2025-04-22 13:19:41 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-003 | auto | chromium | 1 | 2025-04-22 13:19:42 | 2025-04-22 13:20:08 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-004 | auto | chromium | 1 | 2025-04-22 13:20:09 | 2025-04-22 13:20:38 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-005 | auto | chromium | 1 | 2025-04-22 13:20:39 | 2025-04-22 13:21:06 | failed | ci | Expected value and received value differ |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-005 | auto | chromium | 2 | 2025-04-22 13:21:07 | 2025-04-22 13:21:30 | failed | ci | Expected value and received value differ |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-005 | auto | chromium | 3 | 2025-04-22 13:21:31 | 2025-04-22 13:21:54 | failed | ci | Expected value and received value differ |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-006 | auto | chromium | 1 | 2025-04-22 13:21:55 | 2025-04-22 13:22:14 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-007 | auto | chromium | 1 | 2025-04-22 13:22:15 | 2025-04-22 13:22:33 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-008 | auto | chromium | 1 | 2025-04-22 13:22:34 | 2025-04-22 13:22:51 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-009 | auto | chromium | 1 | 2025-04-22 13:22:52 | 2025-04-22 13:23:48 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-010 | auto | chromium | 1 | 2025-04-22 13:23:49 | 2025-04-22 13:24:26 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-011 | auto | chromium | 1 | 2025-04-22 13:24:27 | 2025-04-22 13:25:05 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-012 | auto | chromium | 1 | 2025-04-22 13:25:06 | 2025-04-22 13:25:34 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-013 | auto | chromium | 1 | 2025-04-22 13:25:35 | 2025-04-22 13:26:03 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CAT-014 | auto | chromium | 1 | 2025-04-22 13:26:04 | 2025-04-22 13:26:25 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-001 | auto | chromium | 1 | 2025-04-22 13:26:26 | 2025-04-22 13:27:00 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-002 | auto | chromium | 1 | 2025-04-22 13:27:01 | 2025-04-22 13:27:44 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-003 | auto | chromium | 1 | 2025-04-22 13:27:45 | 2025-04-22 13:28:04 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-004 | auto | chromium | 1 | 2025-04-22 13:28:05 | 2025-04-22 13:28:48 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-005 | auto | chromium | 1 | 2025-04-22 13:28:49 | 2025-04-22 13:29:21 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-006 | auto | chromium | 1 | 2025-04-22 13:29:22 | 2025-04-22 13:30:02 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CLS-007 | auto | chromium | 1 | 2025-04-22 13:30:03 | 2025-04-22 13:30:30 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-001 | auto | chromium | 1 | 2025-04-22 13:30:31 | 2025-04-22 13:31:24 | failed | ci | Timeout 10000ms waiting for locator |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-001 | auto | chromium | 2 | 2025-04-22 13:31:25 | 2025-04-22 13:32:21 | failed | ci | Timeout 10000ms waiting for locator |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-001 | auto | chromium | 3 | 2025-04-22 13:32:22 | 2025-04-22 13:33:21 | failed | ci | Timeout 10000ms waiting for locator |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-002 | auto | chromium | 1 | 2025-04-22 13:33:22 | 2025-04-22 13:34:02 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-003 | auto | chromium | 1 | 2025-04-22 13:34:03 | 2025-04-22 13:34:41 | passed | ci |   |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-004 | auto | chromium | 1 | 2025-04-22 13:34:42 | 2025-04-22 13:35:43 | failed | ci | Timeout 30000ms waiting for iframe\[title="Map"\] |
| G-4.1-1 | 4.1 | 9c1e07a | CMS-004 | auto | chromium | 2 | 2025-04-22 13:35:44 | 2025-04-22 13:36:43 | failed | ci | Timeout 30000ms waiting for iframe\[title="Map"\] |

… (2,274 more rows in the original file)

## playwright.config.ts

[Open the file](inputs/playwright.config.ts) · TypeScript code, 1 KB

```
import { defineConfig, devices } from '@playwright/test';

// Palisade bidding site - browser suite
// CI starts this at 1:00 pm on gate day:  npx playwright test
// 2025-03-11 BB  first version
// 2025-05-06 BB  retries 0 -> 2, the map test was turning the whole board red
// 2026-03-16 BB  no change for RTR-07 v3.2

export default defineConfig({
  testDir: './specs',
  timeout: 180_000,
  expect: { timeout: 10_000 },
  fullyParallel: false,
  workers: 1,
  retries: 2,
  reporter: [['list'], ['json', { outputFile: 'gate-results.json' }]],
  use: {
    baseURL: process.env.BASE_URL ?? 'https://staging.palisadeauctions.com',
    locale: 'en-US',
    timezoneId: 'America/Chicago',
    screenshot: 'only-on-failure',
    trace: 'on-first-retry',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
});
```

## releases\_and\_sales.xlsx

[Open the file](inputs/releases_and_sales.xlsx) · Excel workbook, 10 KB

**Sheet: Release log**

| Release | Gate date | What changed | Cases executed | Pass rate % | Decision | Commit shipped | Notes |
|---|---|---|---|---|---|---|---|
| 4.1 | 2025-04-22 | Catalog sort, saved lots | 88 | 96.6 | Go | 9c1e07a | Clean run apart from sort order (next release). |
| 4.2 | 2025-05-13 | Bid service: max bids moved to new code path. Photo uploader. | 102 | 96.1 | Go | b07c913 | Lockout and double-submit fixed same afternoon, suite run again on the fixed build. |
| 4.3 | 2025-06-03 | Bid service speed-up ahead of June consignment. Filters. | 88 | 95.5 | Go | 77fa1d8 | Fixes in, second run green after retry. |
| 4.4 | 2025-06-24 | Invoice page redesign, share links | 87 | 96.6 | Go | c38e615 | Jin spotted premium on withdrawn lots after the suite had finished. Paul fixed it in premium.php about 5:40, I looked at one invoice and it was right, shipped 7:05 pm. |
| 4.5 | 2025-07-22 | Lot page redesign with sticky bar, close-time labels | 100 | 96 | Go | 2ae94d0 | Reopened-lot fix, suite run again on fixed build. |
| 4.6 | 2025-08-19 | Card hold screen moved to new processor form, category counts | 100 | 96 | Go | d4410fb | Suite run again on fixed build. |
| 4.7 | 2025-09-16 | Email templates, lot import | 86 | 97.7 | Go | 6ba2e19 | Nothing that had to hold the release. |
| 4.8 | 2025-10-14 | Catalog index rebuild, lot feed | 84 | 98.8 | Go | a0c26f3 | Max-amount fix in, suite run again. Version string in the footer was still 4.7 so Paul bumped that (one line) and shipped. |
| 4.9 | 2025-11-04 | Tax tables by pickup county, exemption certificates, statement renumbering | 98 | 98 | Go | c7109be | Late start, staging was down until 1:30ish. Suite run again on fixed build. |
| 4.10 | 2025-11-25 | Bidding page refresh rate, home page sale list | 98 | 96.9 | Go | 90be3d1 | Suite run again on fixed build. Two retries, green. |
| 4.11 | 2025-12-16 | Invoice line layout, registration form | 84 | 97.6 | Go | e26b0f4 | Two failures fixed, plus line-wrap tidy in the invoice template while Paul was in there. Re-ran the failed ones on the new build, all pass. Shipped 7:20 pm, sale next day. Hotfix 4.11.1 went out Dec 18. |
| 4.12 | 2026-01-13 | Consignor statement layout, sign-in pages | 98 | 96.9 | Go | 687d2ab | Suite run again on fixed build. |
| 4.13 | 2026-02-10 | Increment table moved to database, lot status labels | 84 | 97.6 | Go | 5b7f1c2 | Two failures fixed. Maxine wanted the reserve label reworded so that went in too (status\_label.php). Re-ran the failed ones, all pass, shipped 7:10 pm. Hotfix 4.13.1 went out Feb 19. |
| 4.14 | 2026-03-17 | Terms page, footer, form styling | 98 | 98 | Go | 73c8e0b | First gate on v3.2. Smooth. |
| 4.15 | 2026-03-31 | Saved-lot notes, invoice footer text | 85 | 98.8 | Go | f82d163 | Green at 4:55. Janet asked for premium to round to the cent per lot rather than per invoice, so Paul put that in premium.php after the gate. Tiny. Shipped 7:00 pm. |
| 4.16 | 2026-04-14 | Serial number checks, image compression | 98 | 99 | Go | 20e6bd9 | Green. Third clean one in a row on v3.2. |

**Sheet: Online sales**

| Closing date | Sale | Lots | Hammer total \$ | Peak signed-in bidders | Invoiced and paid online | Comment |
|---|---|---|---|---|---|---|
| 2025-06-11 | June Machinery Consignment | 612 | 5912400 | 1480 | Yes |   |
| 2025-07-16 | Haug Farms Retirement, Colton | 214 | 2188750 | 690 | Yes |   |
| 2025-08-06 | August Machinery Consignment | 548 | 4730100 | 1325 | Yes |   |
| 2025-08-27 | Truck and Trailer | 163 | 1644900 | 540 | Yes |   |
| 2025-09-24 | Shop and Small Equipment | 96 | 141300 | 310 | Yes |   |
| 2025-10-22 | Fall Hunting and Shop | 71 | 88450 | 265 | Yes |   |
| 2025-11-12 | Tveit Brothers Retirement, Lennox | 287 | 3406000 | 910 | Yes |   |
| 2025-12-03 | December Machinery Consignment | 704 | 7815600 | 1910 | Yes |   |
| 2025-12-17 | Year-End Machinery | 655 | 6942250 | 1740 | Yes |   |
| 2026-01-21 | DeBoer Retirement, Parker | 342 | 4120800 | 1085 | Yes |   |
| 2026-02-18 | Winter Consignment | 588 | 5377900 | 1560 | Yes |   |
| 2026-03-04 | Spring Machinery Consignment | 731 | 8204500 | 1885 | Yes |   |
| 2026-04-08 | Antiques and Estate Collectibles, Garretson | 44 | 18720 | 85 | No, paid by cash or check at pickup |   |
| 2026-05-20 | Shop Tools and Misc. Equipment | 68 | 90,000 est. |   | Yes | Small, all ours. Invoices and card holds online as usual |
| 2026-06-10 | June Machinery Consignment | 640 | 6.1M est. |   | Yes | Biggest of the half. 212 consignors signed as of 4/17 |
| 2026-07-15 | Summer Retirement (two families) | 310 | 2.9M est. |   | Yes | Contract signed for one so far |
| 2026-08-05 | August Machinery Consignment | 560 | 4.9M est. |   | Yes |   |

**Sheet: Bidder devices**

| Closing nights, Dec 2025 to Mar 2026 (four machinery sales) |   |
|---|---|
| Device and browser | Share of signed-in sessions % |
| iPhone, Safari | 41 |
| Android phone, Chrome | 22 |
| Windows, Chrome | 19 |
| Windows, Edge | 8 |
| iPad, Safari | 5 |
| Mac, Safari | 3 |
| Other | 2 |
| Bidder time zone | Share % |
| Central | 69 |
| Mountain | 25 |
| Other | 6 |

## settlement.spec.ts

[Open the file](inputs/settlement.spec.ts) · TypeScript code, 7 KB

```
// specs/settlement.spec.ts      INV-*, PAY-*, NTF-*
// Helpers come from ./fixtures (see bidding.spec.ts for the common ones). Also used here:
//   api.closedSale({...})     makes a closed sale on staging with the hammer prices given and runs the invoice job
//   api.statement(id)         reads a consignor statement from the settlement service, the one the statement page reads
//   api.waitForMail(user, subject, { withinSec })  polls the staging mailbox, throws if nothing arrives in time
//   usd(n)                    formats 1234.5 as $1,234.50

import { test, expect, signIn, usd } from './fixtures';

test.describe('Invoices and statements', () => {

  test('INV-001 each buyer gets one invoice after close', async ({ api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1200, 300], 'bidder.b': [450] });
    const invoices = await api.invoices(sale.id);
    expect(invoices.map(i => i.buyer).sort()).toEqual(['bidder.a', 'bidder.b']);
  });

  test('INV-002 buyer cannot open another buyer\'s invoice', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.b': [450] });
    const [inv] = await api.invoices(sale.id);
    await signIn(page, 'bidder.a');
    const res = await page.goto(`/account/invoices/${inv.id}`);
    expect(res?.status()).toBe(404);
  });

  test('INV-003 buyer\'s premium on the invoice', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [8000] });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByTestId('premium')).toHaveText('$800.00');
  });

  test('INV-004 several lots on one invoice add up', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000, 2000, 3500], taxable: false });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByTestId('invoice-line')).toHaveCount(3);
    await expect(page.getByTestId('hammer-total')).toHaveText('$6,500.00');
    await expect(page.getByTestId('premium')).toHaveText('$650.00');
    await expect(page.getByTestId('invoice-total')).toHaveText('$7,150.00');
  });

  test('INV-005 buyer with an exemption certificate pays no sales tax', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.exempt': [12000] });
    await signIn(page, 'bidder.exempt');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    await expect(page.getByRole('heading', { name: 'Invoice' })).toBeVisible();
    if (await page.getByTestId('exempt-note').count() > 0) {
      await expect(page.getByTestId('sales-tax')).toHaveText('$0.00');
    }
  });

  test('INV-006 consignor statement: hammer less commission and charges', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [10000], consignor: 'consignor.1', hauling: 350 });
    const st = await api.statement(sale.statementIds[0]);
    await signIn(page, 'consignor.1');
    await page.goto(`/account/statements/${st.id}`);
    await expect(page.getByTestId('commission')).toHaveText(usd(st.commission));
    await expect(page.getByTestId('charges')).toHaveText(usd(st.charges));
    await expect(page.getByTestId('net-to-consignor')).toHaveText(usd(st.net));
  });

  test('INV-007 invoice downloads as a PDF', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000] });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/invoice`);
    const [file] = await Promise.all([
      page.waitForEvent('download'),
      page.getByRole('link', { name: 'Download PDF' }).click(),
    ]);
    expect(file.suggestedFilename()).toMatch(/^PAG-\d{4}-\d+\.pdf$/);
  });

  test('INV-008 consignor cannot open another consignor\'s statement', async ({ page, api }) => {
    const sale = await api.closedSale({ 'bidder.a': [1000], consignor: 'consignor.1' });
    await signIn(page, 'consignor.2');
    const res = await page.goto(`/account/statements/${sale.statementIds[0]}`);
    expect(res?.status()).toBe(404);
  });
});

test.describe('Card holds and payments', () => {

  test.beforeEach(async ({ page }) => {
    // sandbox kept rate-limiting us
    await page.route('**/gateway/holds', route =>
      route.fulfill({ status: 201, json: { id: 'hold_1', status: 'authorized', amount: 50000, holds: 1 } }));
  });

  test('PAY-001 card is authorized for the $500 hold', async ({ page }) => {
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4242 4242 4242 4242');
    await page.getByRole('button', { name: 'Save card' }).click();
    await expect(page.getByTestId('hold-status')).toHaveText('Authorized $500.00');
  });

  test('PAY-002 one hold per bidder per sale', async ({ page }) => {
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4242 4242 4242 4242');
    await page.getByRole('button', { name: 'Save card' }).dblclick();
    await expect(page.getByTestId('hold-count')).toHaveText('1 hold');
  });

  test('PAY-003 declined card shows the call-the-office message', async ({ page }) => {
    await page.route('**/gateway/holds', route =>
      route.fulfill({ status: 402, json: { error: 'card_declined' } }));
    await signIn(page, 'bidder.c');
    await page.goto('/account/card');
    await page.getByLabel('Card number').fill('4000 0000 0000 0002');
    await page.getByRole('button', { name: 'Save card' }).click();
    await expect(page.getByRole('alert')).toContainText('Your card was declined. Call the office at 605-555-0142');
    await expect(page.getByTestId('hold-status')).toHaveCount(0);
  });

  test.skip('PAY-004 receipt shows payment method and reference', async ({ page, api }) => {
    // receipt page being redone - BB 2025-09-30
    const sale = await api.closedSale({ 'bidder.a': [1000] });
    await api.recordPayment(sale.id, 'bidder.a', { method: 'wire', ref: 'W-88213' });
    await signIn(page, 'bidder.a');
    await page.goto(`/account/sales/${sale.id}/receipt`);
    await expect(page.getByTestId('payment-ref')).toHaveText('W-88213');
  });
});

test.describe('Notices', () => {

  test('NTF-001 welcome email after registering', async ({ page, api }) => {
    const user = await api.registerThroughForm(page);
    const mail = await api.waitForMail(user, 'Welcome to Palisade', { withinSec: 120 });
    expect(mail.body).toContain(user.bidderNumber);
  });

  test('NTF-002 outbid email arrives within two minutes', async ({ api }) => {
    const lot = await api.seedLot({ opensAt: 'past', price: 1000 });
    await api.placeMax(lot.id, 'bidder.a', 1500);
    await api.placeMax(lot.id, 'bidder.b', 2500);
    const mail = await api.waitForMail('bidder.a', 'You have been outbid', { withinSec: 120 });
    expect(mail.body).toContain(`Lot ${lot.number}`);
  });

  test('NTF-003 winning notice goes to the winner and nobody else', async ({ api }) => {
    const lot = await api.seedLot({ closesInSec: 20, price: 1000 });
    await api.placeMax(lot.id, 'bidder.a', 1500);
    await api.placeMax(lot.id, 'bidder.b', 2500);
    await api.waitUntilClosed(lot.id);
    await api.waitForMail('bidder.b', 'You won', { withinSec: 120 });
    expect(await api.mailCount('bidder.a', 'You won')).toBe(0);
  });

  test('NTF-004 unsubscribe stops sale announcements', async ({ page, api }) => {
    const link = await api.unsubscribeLink('bidder.d');
    await page.goto(link);
    await expect(page.getByRole('heading')).toHaveText('You are unsubscribed');
    expect((await api.user('bidder.d')).announcements).toBe(false);
  });
});
```
