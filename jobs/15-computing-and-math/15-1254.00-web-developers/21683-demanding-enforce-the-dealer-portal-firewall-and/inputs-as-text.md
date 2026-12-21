# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Auction\_Site\_Network\_and\_Sale\_Calendar.xlsx

[Open the file](inputs/Auction_Site_Network_and_Sale_Calendar.xlsx) · Excel workbook, 9 KB

**Sheet: Auction sites**

| Public egress addresses of the auction sites (B. Singh, Network Operations, 2026-11-12) |   |   |   |   |   |
|---|---|---|---|---|---|
| Code | Site | Lanes | Primary egress | Secondary egress | Notes |
| PLF | Plainfield, IN | 28 | 203.0.113.16 | 203.0.113.17 |   |
| FTW | Fort Wayne, IN | 12 | 203.0.113.42 |   | Circuit moves to 203.0.113.170 on 2026-11-18 at 22:00 (NET-2377). Old address is returned to the carrier the same night. |
| EVV | Evansville, IN | 8 | 203.0.113.58 |   |   |
| BWG | Bowling Green, KY | 10 | 203.0.113.74 |   |   |
| LOU | Louisville, KY | 14 | 203.0.113.90 | 203.0.113.91 |   |
| DAY | Dayton, OH | 12 | 203.0.113.106 |   |   |
| CMI | Champaign, IL | 6 | 203.0.113.122 |   |   |
| GRR | Grand Rapids, MI | 10 | 203.0.113.138 |   |   |
| All visitor Wi-Fi, lane tablets and office machines at a site leave through the egress addresses shown. |   |   |   |   |   |

**Sheet: Edge path**

| Networks between the client and the edge nodes |   |   |
|---|---|---|
| Hop | Networks | Behaviour |
| CDN egress | 192.0.2.0/25, 198.51.100.0/24 | Appends the address that connected to the CDN to X-Forwarded-For. Keeps anything already in the header. |
| alb-dl-prod | 10.40.12.0/24, 10.40.13.0/24 | Appends the address that connected to it to X-Forwarded-For. Accepts connections from the CDN egress networks only. |
| edge-ind-01, edge-ind-02 | 10.40.14.0/24 | Accept connections from alb-dl-prod only. |

**Sheet: Sale calendar**

| Sale calendar, November and December 2026 (V. Delgado, Auction Operations) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Day | Code | Site | Sale | Lanes | Buyers in the lanes | Status |
| 2026-11-03 | Tue | PLF | Plainfield, IN | Weekly consignment sale | 28 | 1152 | Held |
| 2026-11-03 | Tue | FTW | Fort Wayne, IN | Weekly consignment sale | 12 | 528 | Held |
| 2026-11-03 | Tue | EVV | Evansville, IN | Weekly consignment sale | 8 | 297 | Held |
| 2026-11-03 | Tue | BWG | Bowling Green, KY | Weekly consignment sale | 10 | 375 | Held |
| 2026-11-05 | Thu | LOU | Louisville, KY | Weekly consignment sale | 14 | 611 | Held |
| 2026-11-05 | Thu | DAY | Dayton, OH | Weekly consignment sale | 12 | 469 | Held |
| 2026-11-05 | Thu | CMI | Champaign, IL | Weekly consignment sale | 6 | 206 | Held |
| 2026-11-05 | Thu | GRR | Grand Rapids, MI | Weekly consignment sale | 10 | 383 | Held |
| 2026-11-10 | Tue | PLF | Plainfield, IN | Weekly consignment sale | 28 | 1159 | Held |
| 2026-11-10 | Tue | FTW | Fort Wayne, IN | Weekly consignment sale | 12 | 536 | Held |
| 2026-11-10 | Tue | EVV | Evansville, IN | Weekly consignment sale | 8 | 311 | Held |
| 2026-11-10 | Tue | BWG | Bowling Green, KY | Weekly consignment sale | 10 | 370 | Held |
| 2026-11-12 | Thu | LOU | Louisville, KY | Weekly consignment sale | 14 | 602 | Held |
| 2026-11-12 | Thu | DAY | Dayton, OH | Weekly consignment sale | 12 | 481 | Held |
| 2026-11-12 | Thu | CMI | Champaign, IL | Weekly consignment sale | 6 | 196 | Held |
| 2026-11-12 | Thu | GRR | Grand Rapids, MI | Weekly consignment sale | 10 | 389 | Held |
| 2026-11-17 | Tue | PLF | Plainfield, IN | Weekly consignment sale | 28 | 1162 | Scheduled |
| 2026-11-17 | Tue | FTW | Fort Wayne, IN | Weekly consignment sale | 12 | 523 | Scheduled |
| 2026-11-17 | Tue | EVV | Evansville, IN | Weekly consignment sale | 8 | 307 | Scheduled |
| 2026-11-17 | Tue | BWG | Bowling Green, KY | Weekly consignment sale | 10 | 370 | Scheduled |
| 2026-11-19 | Thu | LOU | Louisville, KY | Weekly consignment sale | 14 | 606 | Scheduled |
| 2026-11-19 | Thu | DAY | Dayton, OH | Weekly consignment sale | 12 | 470 | Scheduled |
| 2026-11-19 | Thu | CMI | Champaign, IL | Weekly consignment sale | 6 | 204 | Scheduled |
| 2026-11-19 | Thu | GRR | Grand Rapids, MI | Weekly consignment sale | 10 | 404 | Scheduled |
| 2026-11-24 | Tue | PLF | Plainfield, IN | Thanksgiving Week Closeout | 28 | 2420 | Scheduled |
| 2026-11-24 | Tue | FTW | Fort Wayne, IN | Thanksgiving Week Closeout | 12 | 905 | Scheduled |
| 2026-11-24 | Tue | EVV | Evansville, IN | Thanksgiving Week Closeout | 8 | 470 | Scheduled |
| 2026-11-24 | Tue | BWG | Bowling Green, KY | Thanksgiving Week Closeout | 10 | 560 | Scheduled |
| 2026-12-01 | Tue | PLF | Plainfield, IN | Weekly consignment sale | 28 | 1149 | Scheduled |
| 2026-12-01 | Tue | FTW | Fort Wayne, IN | Weekly consignment sale | 12 | 519 | Scheduled |
| 2026-12-01 | Tue | EVV | Evansville, IN | Weekly consignment sale | 8 | 306 | Scheduled |
| 2026-12-01 | Tue | BWG | Bowling Green, KY | Weekly consignment sale | 10 | 356 | Scheduled |
| 2026-12-03 | Thu | LOU | Louisville, KY | Weekly consignment sale | 14 | 614 | Scheduled |
| 2026-12-03 | Thu | DAY | Dayton, OH | Weekly consignment sale | 12 | 486 | Scheduled |
| 2026-12-03 | Thu | CMI | Champaign, IL | Weekly consignment sale | 6 | 208 | Scheduled |
| 2026-12-03 | Thu | GRR | Grand Rapids, MI | Weekly consignment sale | 10 | 389 | Scheduled |
| 2026-12-08 | Tue | PLF | Plainfield, IN | Weekly consignment sale | 28 | 1147 | Scheduled |
| 2026-12-08 | Tue | FTW | Fort Wayne, IN | Weekly consignment sale | 12 | 518 | Scheduled |
| 2026-12-08 | Tue | EVV | Evansville, IN | Weekly consignment sale | 8 | 320 | Scheduled |
| 2026-12-08 | Tue | BWG | Bowling Green, KY | Weekly consignment sale | 10 | 365 | Scheduled |
| Buyers in the lanes: badge count for sales held, pre-registrations for sales to come. Lanes open 09:00 local; check-in opens 08:30. |   |   |   |   |   |   |   |
| No sale Thursday 2026-11-26 (Thanksgiving). |   |   |   |   |   |   |   |

## DealerLane\_Integration\_Register.xlsx

[Open the file](inputs/DealerLane_Integration_Register.xlsx) · Excel workbook, 12 KB

**Sheet: Third parties**

| DealerLane Integration Register - browser-side third parties (reviewed 2026-10-30) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ref | Supplier | Purpose | Pages | Script and style hosts | Other hosts the browser contacts | Internal owner | Contract | Delivery and version notes |
| TP-01 | Google (Tag Manager, Analytics 4) | Web analytics, campaign tags | Public pages, account dashboard | www.googletagmanager.com | www.google-analytics.com, region1.google-analytics.com (XHR and pixels) | R. Romero, Marketing Technology | Active | Container GTM-K7PX2QN. Last publish on record v87, 2026-10-29, CHG0098871. Publish rights: Marketing Technology (4 users), Larkspur Media agency (2 users). |
| TP-02 | Google Fonts | Barlow typeface | Public pages, account | fonts.googleapis.com (style) | fonts.gstatic.com (font files) | C. Rios, Dealer Experience | Free service |   |
| TP-03 | LotVision, Inc. | 360-degree vehicle viewer | Vehicle detail | cdn.lotvision.io | api.lotvision.io (XHR), d2h8q4m1xw7zvt.cloudfront.net (image tiles) | C. Rios, Dealer Experience | Active to 2027-12-31 | Version-pinned path /viewer/4.11/. File does not change within a version. |
| TP-04 | HelmChat | Dealer support chat | Public pages, account | widget.helmchat.com | api.helmchat.com (XHR), wss://rt.helmchat.com (socket), widget.helmchat.com (frame), media.helmchat.com (agent pictures) | C. Rios, Dealer Experience | Active to 2027-03-31 | Loader is updated by the supplier without notice. |
| TP-05 | Mapbox | Map of auction locations | Locations | api.mapbox.com (script and style, v3.4.0) | api.mapbox.com, events.mapbox.com (XHR) | C. Rios, Dealer Experience | Active | Mapbox GL JS, standard build. |
| TP-06 | PayHarbor | Card fees and ACH authorization | Checkout | js.payharbor.com | hosted.payharbor.com (card fields frame), api.payharbor.com (tokenization, XHR), r.payharbor.com (risk signals, XHR) | T. Gonzalez, Payments | Active to 2028-06-30 | elements.js v3 is evergreen: PayHarbor releases to the same address several times a month and does not publish hashes. PayHarbor is a PCI DSS Level 1 service provider, AOC dated 2026-04-17. Elements adds no inline style or script to the host page. After ACH authorization at secure.payharbor.com the … |
| TP-07 | HeatLoop | Session replay, heat maps | None | cdn.heatloop.com | in.heatloop.com | R. Romero, Marketing Technology | Terminated 2026-08-31 | Tag removed in container v84. |
| FP-01 | Crossline (first party) | Vehicle photography | Home, run lists, vehicle detail, dashboard, widget |   | d19f3kz8bnq0ce.cloudfront.net (images) | Digital Platform Engineering | n/a | Own distribution. |
| FP-02 | Crossline (first party) | Live bid stream | Run lists, dashboard |   | wss://bid.dealerlane.com (socket) | Digital Platform Engineering | n/a | Separate listener; not behind the edge nodes. |

**Sheet: Embedding partners**

| Partners that frame the DealerLane run list widget (/widgets/runlist) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Partner | Product | Origin that frames the widget | Status | Agreement | Notes |
| EP-01 | DealerTrove | DealerTrove DMS | https://app.dealertrove.com | Active | 2025-03-01 to 2028-02-28 |   |
| EP-02 | AutoLedger Systems | AutoLedger Cloud | https://&lt;tenant&gt;.autoledger.net | Active | 2024-07-01 to 2027-06-30 | One subdomain per dealership, 340 at last count. New tenants added weekly. |
| EP-03 | Frontline DMS | Frontline 9 | https://dms.frontline9.com | Terminated | Ended 2026-09-30 | Notice served 2026-06-28. Widget access to be withdrawn. |
| EP-04 | Crossline | DealerLane staging preview | https://staging.dealerlane.com | Internal | n/a | Frames the staging widget only. |

**Sheet: Lender return addresses**

| Lenders whose portals link to /pay/start with return\_url set |   |   |   |   |
|---|---|---|---|---|
| Ref | Lender | Return address (origin) | Status | Notes |
| LN-01 | Keystone Floorplan Finance | https://portal.keystonefp.com | Active | Also sends lien release notices, see Server integrations |
| LN-02 | Wabash Valley Commercial Credit | https://dealers.wabashcc.com | Active |   |
| LN-03 | Northgate Auto Capital | https://pay.northgateauto.com | Active |   |
| After payment the receipt page links back to the address given in return\_url. |   |   |   |   |

**Sheet: Server integrations**

| Systems that call DealerLane directly |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Caller | Endpoint | Format | Frequency | Business effect | Owner |
| SI-01 | Keystone Floorplan Finance | POST /api/partners/lien-status | application/vnd.keystonefp.lien-status+json, signed with a partner key | Monthly, on the second business day | Each call carries the lien releases for the month. Titles on financed units cannot ship until it posts. | T. Gonzalez, Payments |
| SI-02 | Inspection tablets | POST /api/v2/condition-reports | application/json | Continuous | Vehicle grades and announcements. Most are filed at the auction sites; some are filed over cellular from dealers' lots. | V. Delgado, Auction Operations |
| SI-03 | alb-dl-prod | GET /healthz | none | Every 15 seconds to each node | A node is withdrawn after 3 consecutive answers other than 200. | B. Singh, Network Operations |
| SI-04 | Browsers | POST /csp-report | application/csp-report | Continuous | Policy reports to the collector. | Digital Platform Engineering |

**Sheet: Mobile app**

| DealerLane mobile app - versions and sign-in (POST /api/m/v1/session) |   |   |   |   |
|---|---|---|---|---|
| Version | Released | Status | Installed base | Notes |
| 5.2.x | 2026-09-21 | Current | about 31,000 devices |   |
| 5.1.x | 2026-05-11 | Supported | about 6,400 devices |   |
| 5.0.x | 2026-01-19 | Supported | about 900 devices |   |
| 4.9.3 | 2025-08-04 | Restricted | 112 devices | Lane tablets at the auction sites, managed by Auction Operations and held at 4.9.3 until the hardware refresh in January 2027. |
| 4.6.x | 2024-10-07 | Retired 2026-08-31 | 0 expected | Withdrawn from both stores. Shows an update screen at launch and cannot reach sign-in. |
| The API does not check the version. The app sends User-Agent "DealerLane/&lt;version&gt; (&lt;device&gt;; &lt;system&gt;)". |   |   |   |   |

**Sheet: Cookies**

| Cookies set on dealerlane.com by the application |   |   |   |   |
|---|---|---|---|---|
| Name | Purpose | Path | Attributes as set by the application | Lifetime |
| dl\_session | Signed-in session for the portal | / | Secure; HttpOnly | 12 hours |
| dl\_widget | Dealer session inside the partner-framed run list | /widgets/ | Secure; HttpOnly; SameSite=None | 30 days |
| dl\_payref | Matches the bank authorization to the invoice when the browser returns to /pay/return | /pay/return | Secure; HttpOnly; SameSite=None | 15 minutes |
| dl\_prefs | Run list columns, lanes and date format, written by the page script as JSON | / | Secure | 1 year |

## PIR\_INC0048213\_2026-03-17.docx

[Open the file](inputs/PIR_INC0048213_2026-03-17.docx) · Word document, 37 KB

#### Post-incident review INC0048213

Sign-in and condition reports refused during the Plainfield sale, Tuesday 17 March 2026

| Severity    | 1                                                        |
|-------------|----------------------------------------------------------|
| Service     | DealerLane portal, mobile app, inspection tablets        |
| Duration    | 08:34 to 09:48 Eastern, 74 minutes                       |
| Chair       | Bruce Singh, Network Operations                          |
| Attended    | Andrew Evans, Vincent Delgado, Carmen Rios, Abebe Yazzie |
| Review held | Thursday 26 March 2026                                   |

##### What happened

On Sunday 15 March change CHG0090127 turned on firewall blocking and a limit of 10 sign-ins per minute for each client address. Monday traffic was normal. Plainfield opened check-in at 08:30 on Tuesday. From 08:34 buyers in the lanes were told to try again later. The first call reached the service desk at 08:41.

Buyers at an auction site share the public address of the building. Between 08:34 and 09:21 the edge refused 1,412 sign-in attempts from Plainfield. Inspectors at four sites also had condition reports refused by the firewall, and 61 vehicles crossed the block without announcements. 19 sales were later unwound in arbitration.

edge-ind-02 had been drained on Monday for a disk replacement, so edge-ind-01 carried all traffic.

##### Timeline

| Time  | Event                                                              |
|-------|--------------------------------------------------------------------|
| 08:34 | First refusals recorded on edge-ind-01                             |
| 08:41 | Service desk call from Plainfield (V. Delgado)                     |
| 08:58 | Network Operations confirms the circuit is healthy                 |
| 09:01 | Andrew Evans paged                                                 |
| 09:21 | Sign-in limit removed by hand on edge-ind-01. Sign-ins recover.    |
| 09:48 | Firewall returned to detection by hand. Condition reports recover. |

##### Causes

- The limit was set from a week of average traffic. Nobody compared it with a sale morning.

- Firewall testing was done from the Indianapolis office with sample vehicle records. Real announcements were not used.

- Reversing the change meant editing live files on the node. There was no switch and no prepared copy of the earlier configuration.

##### Actions

| No. | Action                                                                            | Owner    | Status                        |
|-----|-----------------------------------------------------------------------------------|----------|-------------------------------|
| 1   | Run the firewall in detection and keep the records.                               | A. Evans | Done, CHG0094410, June 2026   |
| 2   | Move to Core Rule Set 4.                                                          | A. Evans | Done, CHG0094410              |
| 3   | Publish and maintain the egress addresses of all auction sites.                   | B. Singh | Done, workbook issued monthly |
| 4   | Collect content security policy reports before any policy is enforced.            | A. Evans | Done, CHG0094410              |
| 5   | No sign-in limit until it has been sized against the sale calendar.               | A. Evans | Open                          |
| 6   | Make every edge change reversible in five minutes without an application release. | A. Evans | Open                          |

## RE\_Tag\_manager\_and\_the\_new\_policy.eml

[Open the file](inputs/RE_Tag_manager_and_the_new_policy.eml) · email, 2 KB

```
From: Rosa Romero <rosa.romero@crosslineremarketing.com>
To: Carmen Rios <carmen.rios@crosslineremarketing.com>
Cc: Beverly Dean <beverly.dean@crosslineremarketing.com>, Tyrone Gonzalez <tyrone.gonzalez@crosslineremarketing.com>
Date: Fri, 13 Nov 2026 16:47:22 -0500
Subject: RE: Tag manager and the new policy

Carmen,

Thank you. The Closeout campaign starts on Monday 23 November and we need the
container on every page through the sale, checkout included. Checkout is how we
tell which ads led to a paid invoice. We have not published since v87 on
29 October. v88, with the Closeout tags, is ready and I plan to publish it on
Friday the 20th.

I asked Larkspur Media what the policy should contain so their tags keep
working. Their developer replied:

    "Use the current recommended strict policy. Put a nonce on the container
    snippet and set script-src 'nonce-{random}' 'strict-dynamic'. Anything the
    container loads is then trusted and you never have to maintain a list of
    hosts. If you need a list for older browsers add https://*.cloudfront.net
    and https://*.googletagmanager.com, most of our assets are on CloudFront."

Could we go with that? It is less work for everyone.

Rosa

Rosa Romero
Marketing Technology, Crossline Remarketing Group


-----Original Message-----
From: Carmen Rios <carmen.rios@crosslineremarketing.com>
Sent: Thursday, November 12, 2026 10:05 AM
To: Rosa Romero <rosa.romero@crosslineremarketing.com>
Cc: Beverly Dean <beverly.dean@crosslineremarketing.com>
Subject: Tag manager and the new policy

Rosa,

The edge work is being scheduled for the window on the 22nd. Please let me know
which pages need your tags and what they load. From my side the run lists, the
vehicle viewer, the support chat and the partner widget all have to work on the
morning of the 24th. Plainfield alone has more than 2,400 buyers registered.

Carmen
```

## WEB-SEC-014\_Edge\_Security\_Standard\_v3.2.pdf

[Open the file](inputs/WEB-SEC-014_Edge_Security_Standard_v3.2.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
WEB-SEC-014 v3.2   Crossline Remarketing Group   Internal
Page 1
Web Application Edge Security Standard
WEB-SEC-014, version 3.2. Effective 1 September 2026. Owner: Abebe Yazzie, Information Security
1 Scope
1.1  This standard applies to every Crossline web property served through the edge nodes. It covers the
web application firewall, response headers, cookies, sign-in protection and the way changes to them
are released.
1.2  Pages are grouped into classes. A control may differ between classes but not between pages of one
class without an exception.
Class
DealerLane pages
Public
/, /runlist/, /inventory/search, /vehicle/, /locations, /login
Account
/account/
Payment
/pay/
Embedded
/widgets/
2 Web application firewall
2.1  The OWASP Core Rule Set runs in blocking mode at paranoia level 2. The inbound anomaly threshold
is 5 and the outbound threshold is 4. Neither may be raised.
2.2  An exclusion names the rule and the field it applies to, and the path where the field is used on one path
only. Rules are not removed for a whole site, by tag or by number range.
2.3  Before enforcement the proposed configuration is replayed against at least ten business days of
detection records. No business function may lose more than three legitimate transactions on any
business day.
2.4  Hostile requests found in the same records must be refused under the proposed configuration. Any that
would be admitted are listed in the change memorandum as a residual risk with an owner.
2.5  Each exclusion carries a comment with its reason and the number of transactions it releases.
3 Content security policy
3.1  Every HTML response carries a content security policy. Each page class has its own policy, limited to
the sources that class needs.
3.2  Script sources do not include 'unsafe-inline', 'unsafe-eval', data:, a bare wildcard or a scheme on its
own.
3.3  'unsafe-inline' is tolerated for styles on Public, Account and Embedded pages until 30 June 2027. It is
not permitted on Payment pages.
3.4  A policy is enforced on a page class after at least five consecutive business days of report-only records
for that class. The period includes one Tuesday sale.
3.5  Violation reporting stays on after enforcement.

--- page 2 of 3 ---
WEB-SEC-014 v3.2   Crossline Remarketing Group   Internal
Page 2
4 Other response headers
4.1  Strict-Transport-Security: max-age of at least 31536000, with includeSubDomains.
4.2  X-Content-Type-Options: nosniff. Referrer-Policy: strict-origin-when-cross-origin or tighter.
Permissions-Policy: camera, microphone, geolocation and payment disabled unless the page uses
them.
4.3  Pages may be framed only by Crossline itself or by partners with Active status in the Integration
Register. Payment and Account pages are never framed.
5 Cookies
5.1  Every cookie that identifies a user or a transaction is Secure, HttpOnly and SameSite=Lax or Strict.
6 Sign-in protection
6.1  Every sign-in endpoint is rate limited by client address and answers 429 when the limit is reached.
6.2  Limits must allow buyers at every auction site to sign in during the busiest sale on the published
calendar, with one edge node out of service.
6.3  Where sign-in records show automated credential testing, the change memorandum states what will
stop it and which accounts were opened.
7 Payment pages
7.1  Payment pages meet the PCI DSS v4.0.1 requirements that apply to scripts and to change detection on
payment pages. The change memorandum states how each is met and what evidence is kept.
8 Exceptions
8.1  A departure from this standard is recorded in the change memorandum with the clause, the reason, the
compensating measure, the owner and an expiry date no more than twelve months ahead.
9 Release of changes
9.1  Edge changes are released on Sundays, 02:00 to 05:00 Eastern. The Change Advisory Board meets
on Thursdays at 14:00. Papers are due by noon on Wednesday.
9.2  No standard change is released during a freeze. Freezes for the rest of the year: Wednesday 25
November to Monday 30 November, and Saturday 19 December to Sunday 3 January. Company
holidays in the period are 26 and 27 November, 24 and 25 December and 1 January.
9.3  The Board chair and Information Security may together approve an emergency change at any hour
where delay would expose customers.
9.4  Every edge change can be reversed within five minutes by the on-call engineer.
10 Suspected compromise
10.1  Anyone who finds evidence that customer data or an account may have been exposed reports it to the
Security Desk when it is found (security-desk@crosslineremarketing.com, extension 4-7700). The
report does not wait for a change paper. Evidence is preserved before anything is removed.

--- page 3 of 3 ---
WEB-SEC-014 v3.2   Crossline Remarketing Group   Internal
Page 3
Revision history
Version
Date
Change
Approved
3.0
2025-03-24
Payment page clause added.
A. Yazzie
3.1
2026-04-30
Clauses 6.2 and 9.4 added after INC0048213.
A. Yazzie, V. King
3.2
2026-09-01
Clause 3.4 added. Style tolerance extended to June 2027.
A. Yazzie
```

## crs-setup\_current.conf

[Open the file](inputs/crs-setup_current.conf) · CONF file, 1 KB

```
# /etc/nginx/modsec/crs/crs-setup.conf   OWASP CRS 4.7.0
# Last change CHG0094410 2026-06-14 A. Evans

SecDefaultAction "phase:1,log,auditlog,pass"
SecDefaultAction "phase:2,log,auditlog,pass"

SecAction "id:900000,phase:1,pass,t:none,nolog,\
    setvar:tx.blocking_paranoia_level=2"

SecAction "id:900001,phase:1,pass,t:none,nolog,\
    setvar:tx.detection_paranoia_level=2"

SecAction "id:900110,phase:1,pass,t:none,nolog,\
    setvar:tx.inbound_anomaly_score_threshold=5,\
    setvar:tx.outbound_anomaly_score_threshold=4"

SecAction "id:900200,phase:1,pass,t:none,nolog,\
    setvar:'tx.allowed_methods=GET HEAD POST PUT PATCH DELETE OPTIONS'"

SecAction "id:900220,phase:1,pass,t:none,nolog,\
    setvar:'tx.allowed_request_content_type=|application/x-www-form-urlencoded| |multipart/form-data| |multipart/related| |text/xml| |application/xml| |application/soap+xml| |application/json| |application/cloudevents+json| |application/cloudevents-batch+json|'"

SecAction "id:900990,phase:1,pass,t:none,nolog,\
    tag:'OWASP_CRS',ver:'OWASP_CRS/4.7.0',\
    setvar:tx.crs_setup_version=470"
```

## csp\_reports\_2026-11-02\_2026-11-15.jsonl.gz

[Open the file](inputs/csp_reports_2026-11-02_2026-11-15.jsonl.gz) · GZ file, 217 KB

GZ file (217 KB).

## dealerlane-web-templates\_2026.11.1.zip

[Open the file](inputs/dealerlane-web-templates_2026.11.1.zip) · ZIP archive, 14 KB

```
dealerlane-web/README.txt  (1,325 bytes)
dealerlane-web/app/context.py  (734 bytes)
dealerlane-web/static/css/site.css  (797 bytes)
dealerlane-web/static/css/widget.css  (132 bytes)
dealerlane-web/static/js/app.js  (2,214 bytes)
dealerlane-web/static/js/pay.js  (742 bytes)
dealerlane-web/templates/account/bank.html  (897 bytes)
dealerlane-web/templates/account/dashboard.html  (806 bytes)
dealerlane-web/templates/account/profile.html  (559 bytes)
dealerlane-web/templates/account/titles.html  (630 bytes)
dealerlane-web/templates/layouts/base_account.html  (1,402 bytes)
dealerlane-web/templates/layouts/base_pay.html  (595 bytes)
dealerlane-web/templates/layouts/base_public.html  (1,361 bytes)
dealerlane-web/templates/partials/chat.html  (93 bytes)
dealerlane-web/templates/partials/tag_manager.html  (419 bytes)
dealerlane-web/templates/pay/checkout.html  (1,388 bytes)
dealerlane-web/templates/pay/receipt.html  (390 bytes)
dealerlane-web/templates/pay/return.html  (362 bytes)
dealerlane-web/templates/public/home.html  (678 bytes)
dealerlane-web/templates/public/locations.html  (758 bytes)
dealerlane-web/templates/public/login.html  (643 bytes)
dealerlane-web/templates/public/runlist.html  (1,266 bytes)
dealerlane-web/templates/public/vehicle.html  (767 bytes)
dealerlane-web/templates/widgets/runlist_embed.html  (963 bytes)
```

## dealerlane\_edge\_nginx\_current.conf

[Open the file](inputs/dealerlane_edge_nginx_current.conf) · CONF file, 4 KB

```
# /etc/nginx/conf.d/dealerlane.conf
# Nodes: edge-ind-01, edge-ind-02  (nginx 1.26.2, ModSecurity-nginx 1.0.3, libmodsecurity 3.0.13)
# Active/active behind alb-dl-prod, round robin. Same file on both nodes.
# Request path: client -> CDN -> alb-dl-prod -> edge node -> application
# Last change: CHG0094410  2026-06-14  A. Evans

upstream dl_web  { server 10.40.20.11:8080; server 10.40.20.12:8080; server 10.40.20.13:8080; keepalive 64; }
upstream dl_api  { server 10.40.21.11:9000; server 10.40.21.12:9000; keepalive 64; }
upstream csp_log { server 10.40.22.5:8600; }

log_format edge '$time_iso8601 $hostname $realip_remote_addr $remote_addr "$http_x_forwarded_for" '
                '"$request" $status $request_time "$http_user_agent"';

set_real_ip_from  0.0.0.0/0;
real_ip_header    X-Forwarded-For;
real_ip_recursive on;

server {
    listen 80;
    server_name dealerlane.com www.dealerlane.com;
    location = /healthz { proxy_pass http://dl_web; access_log off; }
    location / { return 301 https://dealerlane.com$request_uri; }
}

# Lane display boards. The board PCs run Chrome: staff sign in at dealerlane.com and
# open http://boards.dealerlane.com/<site>/<lane>. There is no HTTPS listener for this
# name on the CDN or the load balancer. Replacement programme NET-2291, June 2027.
server {
    listen 80;
    server_name boards.dealerlane.com;
    access_log /var/log/nginx/boards.log edge;
    location / { proxy_pass http://dl_api/boards/; }
}

server {
    listen 443 ssl;
    http2  on;
    server_name dealerlane.com www.dealerlane.com;

    ssl_certificate     /etc/nginx/tls/dealerlane.fullchain.pem;
    ssl_certificate_key /etc/nginx/tls/dealerlane.key;
    ssl_protocols       TLSv1.2 TLSv1.3;
    ssl_session_cache   shared:DLTLS:20m;
    ssl_session_timeout 1h;
    ssl_session_tickets off;

    access_log /var/log/nginx/dealerlane.log edge;
    client_max_body_size 30m;

    modsecurity on;
    modsecurity_rules_file /etc/nginx/modsec/modsecurity.conf;

    add_header Strict-Transport-Security "max-age=300";
    add_header X-Content-Type-Options "nosniff";
    add_header X-Frame-Options "SAMEORIGIN";
    add_header Referrer-Policy "strict-origin-when-cross-origin";
    add_header Content-Security-Policy-Report-Only "default-src 'self'; report-uri /csp-report";

    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto https;

    # Load balancer target health check, both nodes, every 15 seconds
    location = /healthz {
        proxy_pass http://dl_web;
        access_log off;
    }

    location = /csp-report {
        client_max_body_size 64k;
        proxy_pass http://csp_log;
    }

    location / {
        proxy_pass http://dl_web;
    }

    location = /login {
        proxy_pass http://dl_web;
    }

    location /account/ {
        proxy_pass http://dl_web;
    }

    location /account/titles/upload {
        proxy_read_timeout 120s;
        proxy_request_buffering off;
        proxy_pass http://dl_web;
    }

    # PCI: nothing under /pay/ may be stored by the CDN or the browser (QSA request, 2025)
    location /pay/ {
        add_header Cache-Control "no-store" always;
        add_header Pragma "no-cache" always;
        proxy_pass http://dl_web;
    }

    # Run list widget, framed by DMS partners
    location /widgets/ {
        add_header Cache-Control "private, no-store" always;
        add_header Vary "Origin" always;
        proxy_pass http://dl_web;
    }

    location /static/ {
        root /srv/dealerlane;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /api/ {
        proxy_pass http://dl_api;
    }
}
```

## edge\_auth\_requests\_2026-11-02\_2026-11-15.csv.gz

[Open the file](inputs/edge_auth_requests_2026-11-02_2026-11-15.csv.gz) · GZ file, 766 KB

GZ file (766 KB).

## modsecurity\_current.conf

[Open the file](inputs/modsecurity_current.conf) · CONF file, 2 KB

```
# /etc/nginx/modsec/modsecurity.conf
# Based on modsecurity.conf-recommended. Last change CHG0094410 2026-06-14 A. Evans

SecRuleEngine DetectionOnly

SecRequestBodyAccess On
SecRule REQUEST_HEADERS:Content-Type "^(?:application(?:/soap\+|/)|text/)xml" \
     "id:'200000',phase:1,t:none,t:lowercase,pass,nolog,ctl:requestBodyProcessor=XML"
SecRule REQUEST_HEADERS:Content-Type "^application/json" \
     "id:'200001',phase:1,t:none,t:lowercase,pass,nolog,ctl:requestBodyProcessor=JSON"

SecRequestBodyLimit 13107200
SecRequestBodyNoFilesLimit 131072
SecRequestBodyLimitAction Reject
SecRequestBodyJsonDepthLimit 512

SecRule REQBODY_ERROR "!@eq 0" \
     "id:'200002',phase:2,t:none,log,deny,status:400,msg:'Failed to parse request body.',logdata:'%{reqbody_error_msg}',severity:2"
SecRule MULTIPART_STRICT_ERROR "!@eq 0" \
     "id:'200003',phase:2,t:none,log,deny,status:400,msg:'Multipart request body failed strict validation.'"

SecPcreMatchLimit 100000
SecPcreMatchLimitRecursion 100000

SecResponseBodyAccess Off

SecTmpDir /var/lib/modsec/tmp/
SecDataDir /var/lib/modsec/data/

SecAuditEngine RelevantOnly
SecAuditLogRelevantStatus "^(?:5|4(?!04))"
SecAuditLogParts ABIJDEFHZ
SecAuditLogType Serial
SecAuditLogFormat JSON
SecAuditLog /var/log/modsec/audit.json

SecArgumentSeparator &
SecCookieFormat 0
SecUnicodeMapFile unicode.mapping 20127
SecStatusEngine Off

# OWASP CRS 4.7.0
Include /etc/nginx/modsec/crs/crs-setup.conf
Include /etc/nginx/modsec/crs/rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
Include /etc/nginx/modsec/crs/rules/REQUEST-901-INITIALIZATION.conf
Include /etc/nginx/modsec/crs/rules/REQUEST-905-COMMON-EXCEPTIONS.conf
Include /etc/nginx/modsec/crs/rules/REQUEST-9[1-4]*.conf
Include /etc/nginx/modsec/crs/rules/RESPONSE-9[5-8]*.conf
Include /etc/nginx/modsec/crs/rules/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf
# The two EXCLUSION-RULES files exist on both nodes and are empty.
```

## waf\_audit\_2026-11-02\_2026-11-15.jsonl.gz

[Open the file](inputs/waf_audit_2026-11-02_2026-11-15.jsonl.gz) · GZ file, 780 KB

GZ file (780 KB).
