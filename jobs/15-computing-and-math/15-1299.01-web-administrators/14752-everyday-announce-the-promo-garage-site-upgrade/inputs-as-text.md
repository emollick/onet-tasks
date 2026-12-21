# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-260725-04\_change\_plan.docx

[Open the file](inputs/CHG-260725-04_change_plan.docx) · Word document, 39 KB

PELLAM GRAPHICS \| Hosted Storefronts

**StorePoint 9.1 upgrade: change plan**

CHG-260725-04 \| Approved July 10, 2026 \| Change owner: Harold Rodriguez

#### 1. What and why

Move all 41 hosted storefronts from StorePoint 8.4.6 to 9.1.2 over three weekends. 8.4 goes out of vendor support on August 31, 2026. Web addresses, login IDs, product catalogs, prices and print production are not changing.

#### 2. Waves

| **Wave** | **Weekend**      | **Storefronts**                             | **Status** |
|----------|------------------|---------------------------------------------|------------|
| 1        | July 18-19, 2026 | 9 (pilot clients)                           | Approved   |
| 2        | July 25-26, 2026 | 17, including PIT-0387 Pitstone Tire & Auto | Approved   |
| 3        | August 1-2, 2026 | 15                                          | Approved   |

#### 3. Wave 2 schedule

All times UTC. In July, Eastern is UTC-4 and Central is UTC-5.

| **UTC**          | **Step**                                       | **What a visitor gets**                                                            | **Owner**    |
|------------------|------------------------------------------------|------------------------------------------------------------------------------------|--------------|
| Sun 26-Jul 00:00 | Checkout and approvals switched off            | Can sign in, browse, look up orders and save designs. Cannot check out or approve. | Web admin    |
| Sun 26-Jul 02:00 | Sites offline; holding page on                 | Holding page only                                                                  | Web admin    |
| Sun 26-Jul 02:15 | Final database copy and migration              | Holding page only                                                                  | DBA          |
| Sun 26-Jul 07:30 | Smoke test, one order per storefront           | Holding page only                                                                  | QA           |
| Sun 26-Jul 09:30 | Go / no-go                                     | Holding page only                                                                  | H. Rodriguez |
| Sun 26-Jul 12:00 | Sites open on 9.1.2; checkout and approvals on | Everything                                                                         | Web admin    |
| Mon 27-Jul 10:00 | First nightly order-status sync finishes       | Statuses current for all carried-over orders                                       | Integration  |

If the call at 09:30 is no-go, sites reopen on 8.4.6 at 12:00 as they were. The web admin holds the LIVE notice and Harold tells account managers directly.

#### 4. What carries over

| **Item**                    | **Carried over?** | **Detail**                                                                                                       |
|-----------------------------|-------------------|------------------------------------------------------------------------------------------------------------------|
| Placed and approved orders  | Yes               | Anything checked out (and approved, if it needs approval) before checkout goes off prints and ships as normal.   |
| Orders waiting for approval | Yes, if recent    | Requests submitted before June 26, 2026 (30+ days old) are closed as Expired. The shop has to order again.       |
| Open carts                  | No                | Items in a cart that has not been checked out are gone.                                                          |
| Saved designs               | Yes               |                                                                                                                  |
| Uploaded mailing lists      | Yes               | Lists already in the account stay. See release note SP-9038 for new uploads.                                     |
| Order history               | Partly            | Per-site setting. Anything older than the site's start date cannot be seen or downloaded after the upgrade.      |
| Passwords                   | No                | Password accounts set a new one the first time they sign in (SP-9014). Single sign-on accounts are not affected. |
| Open invitations            | No                | Invites not yet accepted are re-sent by the help desk on Monday, July 27.                                        |

#### 5. Help desk cover

Storefront Help Desk: 704-555-0168, storefronthelp@pellamgraphics.com. Lead: Emma Bryant.

| **When**                              | **Hours (Eastern)**      |
|---------------------------------------|--------------------------|
| Normal                                | Monday-Friday, 7 AM-7 PM |
| Sunday, July 26                       | 8 AM-4 PM                |
| Monday, July 27 to Wednesday, July 29 | 7 AM-9 PM                |
| From Thursday, July 30                | Normal hours             |

#### 6. Sign-off

| **Name**         | **Role**                  | **Date**   |
|------------------|---------------------------|------------|
| Harold Rodriguez | Release manager           | 2026-07-10 |
| Emma Bryant      | Storefront Help Desk lead | 2026-07-09 |
| Lucas Lopez      | Database and hosting      | 2026-07-10 |
| Otis Matthews    | Account manager, Pitstone | 2026-07-10 |

## StorePoint\_9.1\_release\_notes.pdf

[Open the file](inputs/StorePoint_9.1_release_notes.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
StorePoint 9.1.2 Release Notes  |  Fernhollow Software
Page 1
StorePoint 9.1 Release Notes
Fernhollow Software | Version 9.1.2 (build 91207) | June 22, 2026 | For hosting partners and site operators
These notes cover upgrades from 8.4.x. Where a setting is named, the feature only appears on a storefront that has it
turned on. "Orderer" and "approver" are the standard storefront roles.
1. Changes that affect an upgrade
Ref
Change
Setting
SP-9014
Local password store re-hashed. 8.4 password hashes cannot be migrated. Each
local-password account sets a new password at first sign-in: user enters their login ID,
gets a 6-digit code at the contact email on the account, and enters the code with a new
password. Codes last 15 minutes. Last 5 passwords are refused. SAML single sign-on
accounts are unaffected.
auth.*,
password.min_length
SP-9017
Cart sessions dropped. Rows in cart_session are not migrated. saved_design rows
are.
-
SP-9021
One-click approval tokens invalidated. Approve/Reject links in approval emails sent
by 8.4 return "link expired". The request itself stays in the Approvals list and can be
actioned there. Emails sent by 9.1 carry new links, which ask the approver to sign in.
approvals.enabled
SP-9022
Stale approval requests. Requests pending 30 days or more at migration are closed
as Expired.
approvals.enabled
SP-9025
URL scheme. /catalog/* becomes /shop/*. No redirects are provided for category or
item pages. The home page, /signin and /updates/* keep their addresses.
-
SP-9028
Order history start date. Orders before the operator's start date are archived and are
not visible to storefront users, including invoices and proofs.
orders.history_visible_fr
om
SP-9030
Browser support. Chrome and Edge 120 or later, Firefox 121 or later, Safari 16.4 or
later (Mac, iPhone, iPad). Older browsers get a "browser not supported" page.
Chrome, Edge and Firefox at these versions need Windows 10 or later.
-
SP-9033
Saved cards. Tokens held with the previous payment gateway are removed; buyers
re-enter cards.
payment.credit_card
SP-9036
Sender address. System mail (order confirmations, approval requests, sign-in codes)
moves to the notices@ address on the operator's mail subdomain. Recipients with
strict junk filters should allow the new address.
mail.from_address
SP-9038
Mailing-list upload formats. .xls (Excel 97-2003) is no longer accepted. Use .xlsx or
.csv.
direct_mail.list_upload
SP-9040
Orders API v1 removed. Move to v2 before upgrading.
api.orders
SP-9041
cXML punchout. Shared secrets must be re-issued to buyers' procurement systems.
punchout.cxml
SP-9044
Idle timeout. Default lowered from 60 to 30 minutes.
session.idle_timeout_mi
nutes
2. New in 9.1
Ref
Feature
Role
Setting
SP-9102
One-page checkout. Shipping, payment method and review on
one screen in place of four.
Orderer
checkout.one_page
SP-9105
Order Again. Button in Order History that puts a past order in the
cart with the same items, quantities and personalization.
Orderer
orders.order_again

--- page 2 of 3 ---
StorePoint 9.1.2 Release Notes  |  Fernhollow Software
Page 2
Ref
Feature
Role
Setting
SP-9108
On-screen proofs. Proofs open in the page, with zoom. Replaces
the pop-up window and download.
Orderer
proof.inline_viewer
SP-9111
Co-op balance in cart. Shows remaining co-op funds beside the
order total before checkout.
Orderer
funds.coop_balance_in_cart
SP-9113
Delivery estimate. Expected delivery date shown per item in the
cart.
Orderer
checkout.delivery_estimate
SP-9116
Back-in-stock alerts. Email when a stocked item is available
again.
Orderer
inventory.backorder_alerts
SP-9120
Approvals on a phone. Approvals list and order detail, with proof,
laid out for small screens.
Approver
approvals.mobile
SP-9121
Approve several at once. Tick boxes and a single Approve button.
Approver
approvals.bulk_approve
SP-9123
Backup approver. Under My Account > Approvals, name another
approver and a date range. Requests go to both people in that
period.
Approver
approvals.backup_approver
SP-9126
Spanish storefront. Language switch in the page header.
All
language_packs
SP-9129
Reward points. Earn and spend points at checkout.
Orderer
rewards.points
SP-9131
Live chat. Chat button on every page in support hours.
All
support.live_chat
SP-9134
Address check. Postal validation of typed ship-to addresses.
Orderer
shipto.free_entry
3. Fixed
Ref
Fix
SP-8871
Proof window blocked by browser pop-up blockers (resolved by SP-9108).
SP-8890
Two confirmation emails sent when the Place Order button was clicked twice.
SP-8902
Co-op usage report totals off by one day at month end.
SP-8915
Operator catalog import stalled on files over 50 MB.
SP-8931
Kit component images missing in print-ready export.
4. Operator and hosting notes
Ref
Note
SP-9201
Java 21 runtime required. Java 11 is no longer supported.
SP-9204
Search index must be rebuilt after migration; allow 40 minutes per 100,000 items.
SP-9207
Session store moves from database to Redis 7.2.
SP-9210
Content-Security-Policy is enforced by default. Review custom theme scripts.
SP-9213
Role editor added under Operator > Access.
SP-9218
TLS 1.2 is the minimum for inbound and outbound connections.
SP-9222
Order webhooks retry for 24 hours (was 4).

--- page 3 of 3 ---
StorePoint 9.1.2 Release Notes  |  Fernhollow Software
Page 3
5. Known issues in 9.1.2
Ref
Issue
Workaround
Fix due
KI-311
Orders placed before the upgrade show "In
production" until the first nightly status sync, even if
shipped.
None needed. Shipments are not
affected.
By design
KI-318
Order Again is greyed out for orders that contain a
kit.
Order the kit from its item page.
9.1.4, September
KI-322
Proof zoom looks blurry in Safari on iPad. Printed
output is not affected.
View at 100%, or use a computer.
9.1.3, August
KI-325
Punchout sessions time out at 20 minutes.
Return cart sooner.
9.1.3, August
KI-327
Approve-several count is wrong when the list is
filtered.
Clear the filter first.
9.1.3, August
KI-330
Co-op balance in the cart can take up to an hour to
reflect the last order.
Wait an hour before placing a second
co-op order if funds are close.
9.1.4, September
```

## customer\_notices\_howto\_v3-2.docx

[Open the file](inputs/customer_notices_howto_v3-2.docx) · Word document, 39 KB

PELLAM GRAPHICS \| Hosted Storefronts

**Customer notices: how we do them**

Web team how-to \| Version 3.2, May 2026 \| Kept by Jesse Williams

For planned changes to a client storefront. One set of files per client. Account manager and client look them over before anything goes out.

#### 1. The set

| **File**            | **What it is**                                  |
|---------------------|-------------------------------------------------|
| email_shop.html     | Email to people who order                       |
| email_approver.html | Email to people who approve                     |
| updates_page.html   | Full write-up for the storefront's Updates page |
| banners.json        | Site banners and the holding page               |
| send_list.csv       | Who gets which email                            |

#### 2. Emails

- Complete HTML file. Table layout, 600 px wide, inline CSS. No scripts, forms, web fonts or background images. The mail tool makes the plain-text copy itself.

- Subject goes in \<title\>, 60 characters or fewer. Preheader is the first thing in \<body\>, hidden, 90 characters or fewer.

- Merge fields come from the send list columns, written {{name}}. No other logic is available in the mail tool.

- Aim for 250 words or fewer of body text. Details belong on the Updates page; link to it.

- Never link to a sign-in or password page from a notice. Tell people to go to the storefront the way they usually do.

- Only images are the client logo (hosted address is in their brand sheet), with alt text.

- Footer: why they got it, plus help desk phone, email and hours. Service notices carry no unsubscribe link.

#### 3. Updates page

- HTML fragment that drops into the page template. Start at \<h2\>. The template already has the header, footer, \<h1\>, fonts and colors.

- Allowed tags: h2 h3 p ul ol li strong em a table thead tbody tr th td. No style or class attributes, no scripts. Give headings an id if you want to link to them.

- Goes live with the email and stays up after the change, so it has to read correctly both before and after. Use dates, not "tomorrow" or "next week".

- Only describe things that are switched on for that client (check the settings export).

- Known issues people may run into go here, with what to do about them.

- Address for this round: https://\<client\>.pellamstorefronts.com/updates/july-2026. No sign-in needed. The address is the same before and after an upgrade.

#### 4. Banners and holding page

One JSON file with four notices, in this order. The site shows whichever one is inside its start and end time, so each should start exactly when the one before it ends.

| **id**       | **Shows**                                                  | **Starts**             | **Ends**                                        |
|--------------|------------------------------------------------------------|------------------------|-------------------------------------------------|
| BEFORE       | Banner, every page                                         | When the email is sent | Checkout goes off                               |
| CHECKOUT_OFF | Banner, every page                                         | Checkout goes off      | Site goes offline                               |
| HOLDING      | Full holding page; nothing else on the site can be reached | Site goes offline      | Site reopens                                    |
| LIVE         | Banner, every page                                         | Site reopens           | 11:59 PM Eastern on the Friday after the change |

- Times are UTC, ISO 8601 with a Z.

- **level** is info, warning or outage. Use outage only for HOLDING.

- **title** 60 characters or fewer. **message** 160 or fewer, except HOLDING, which can run to 400.

- **link_url** and **link_text**: the Updates page, or null on both for HOLDING because the Updates page is down too.

- Plain text only, no HTML.

Entry from the March set, for the format:

> {  
> "site_id": "HBR-0112",  
> "notices": \[  
> {  
> "id": "BEFORE",  
> "level": "info",  
> "title": "Maintenance Saturday night, March 14",  
> "message": "The site will be down from 10 PM Saturday to 6 AM Sunday, Eastern time. Please check out before then.",  
> "link_url": "https://harborline.pellamstorefronts.com/updates/march-2026",  
> "link_text": "See the details",  
> "start_utc": "2026-03-05T15:00:00Z",  
> "end_utc": "2026-03-15T02:00:00Z"  
> }  
> \]  
> }

#### 5. Send list

- CSV, UTF-8, header row: **email,version,name**. version is SHOP or APPROVER. name is the location_name from the user export.

- Every Active account gets the notice, whatever its promo email choice. That setting is for marketing only.

- Leave out Disabled and Pending accounts, and our own Vendor Support logins.

- One row per address per version. Two counter logins that share a shop mailbox get one email. Someone with both an ordering and an approving login gets both emails.

- Sort by version, then email.

## march\_field\_line\_calls.xlsx

[Open the file](inputs/march_field_line_calls.xlsx) · Excel workbook, 7 KB

**Sheet: Mar 13-17**

| Date | Time (ET) | Shop | State | What they asked | What we told them |
|---|---|---|---|---|---|
| 2026-03-13 | 08:31 | 0310 | AL | Is this email real or a phishing thing | Told them it's real |
| 2026-03-13 | 12:35 | 0165 | NC | Got the email, what am I supposed to do | Nothing really |
| 2026-03-13 | 14:36 | 0276 | TN | What does UTC mean |   |
| 2026-03-13 | 16:04 | 0288 | TN | What time is that here? We're Central | Looked it up, told them 9 PM Sat to 5 AM Sun |
| 2026-03-14 | 14:44 | 0121 | NC | What's a cipher suite | Ha. Ignore it |
| 2026-03-14 | 15:17 | 0332 | AL | It says re-authenticate. Is that a new login | Same login |
| 2026-03-16 | 08:13 | 0199 | SC | Is the site down for good? Page just says 503 | Told them back Sunday morning |
| 2026-03-16 | 09:07 | 0225 | SC | Tried to order Saturday night, error page | Told them to try Sunday |
| 2026-03-16 | 10:13 | 0307 | TN | Had a cart full of service menus, all gone | Had to rebuild it |
| 2026-03-16 | 10:34 | 0244 | GA | Did the order I put in Friday go through | Checked w/ Otis, yes |
| 2026-03-16 | 10:35 | 0300 | TN | Who do we call about the site? Email doesn't say | Gave Pellam help desk # |
| 2026-03-16 | 11:16 | 0339 | AL | Do I need a new password | No, not this time |
| 2026-03-16 | 11:57 | 0285 | TN | Deleted the email, thought it was spam. When is it down | Already over |
| 2026-03-16 | 11:59 | 0267 | TN | Cart emptied. Was going to finish Monday | Rebuild it |
| 2026-03-16 | 12:25 | 0352 | KY | Do I have to clear cookies, I don't know how | Walked them through it |
| 2026-03-16 | 14:18 | 0293 | TN | Cart gone, 2 hrs of banners | Sent to Otis |
| 2026-03-16 | 14:39 | 0341 | KY | What time Central | 9 PM Sat |
| 2026-03-16 | 14:46 | Triad DM | NC | Approval link from last week, does it still work | Worked |
| 2026-03-16 | 16:00 | 0262 | TN | Is this a scam, sender isn't Pitstone | It's real |
| 2026-03-16 | 16:01 | 0117 | NC | Did we lose our saved designs | No, still there |
| 2026-03-16 | 16:05 | 0233 | VA | Who sent this |   |
| 2026-03-16 | 16:07 | 0175 | NC | Is my order lost? No confirmation email | It was in junk |
| 2026-03-16 | 16:55 | 0257 | GA | Site looks the same, did it happen? | Yes |
| 2026-03-17 | 08:15 | 0354 | KY | Says my order is still In production but the box is sitting here | Cleared up later that day |
| 2026-03-17 | 08:43 | 0150 | NC | Counter PC is old, will it still work | Seemed OK |
| 2026-03-17 | 09:05 | 0197 | SC | Will my mailer still go out on time | Yes, printing not affected |
| 2026-03-17 | 10:43 | 0228 | VA | Do prices change with the new version | No |
| 2026-03-17 | 13:08 | 0234 | VA | Can't see the proof, window won't open | Pop-up blocker |

## march\_notice\_as\_sent.eml

[Open the file](inputs/march_notice_as_sent.eml) · email, 3 KB

```
From: StorePoint Notifications <noreply@pellamstorefronts.com>
To: shop0142@pitstonetire.com
Date: Thu, 12 Mar 2026 16:47:10 -0400
Subject: SCHEDULED MAINTENANCE NOTIFICATION - PIT-0387 - StorePoint 8.4.6 (CHG-260314-02)

Dear Valued User,

Please be advised that the StorePoint platform will undergo scheduled maintenance from 2026-03-15 02:00 UTC to 2026-03-15 10:00 UTC. During this window all application tiers will be unavailable.

The following items are in scope for this release:

  * Application of cumulative update 8.4.6 to all web and application nodes
  * Deprecation of legacy cipher suites
  * Session persistence layer purge (active cart sessions will be invalidated)
  * Remediation of SAML assertion clock skew
  * Database index maintenance and storage vMotion
  * Misc. bug fixes and performance enhancements

Users may experience degraded performance following the maintenance window while caches are repopulated. End users are advised to clear their browser cache and cookies and re-authenticate.

Please direct any inquiries to your organization's designated representative.

Regards,
StorePoint Operations
```

## pitstone\_brand\_sheet.pdf

[Open the file](inputs/pitstone_brand_sheet.pdf) · PDF, 4 KB

```
THE PROMO GARAGE
by Pitstone Tire & Auto
The Promo Garage: one-page brand sheet
For anything our shops read. Pitstone Tire & Auto, Field Marketing and Brand. Updated February 2026. Questions:
Ama Kim, akim@pitstonetire.com
How we sound
Like a good service writer: friendly, quick, straight. Say the important thing first. People read this at the counter with a
customer waiting. Short sentences, everyday words. One exclamation point per piece, tops.
Words
Say
Not
the Promo Garage
the storefront, the portal, StorePoint, the platform
shop
store, location, unit
district manager, franchise owner
DM, FO, field leadership, approver (fine on a button name)
Storefront Help Desk (the official name of the Pellam
team)
IT, the vendor
sign in
log in, log on, authenticate
Saturday, July 25 at 8 PM Eastern / 7 PM Central
07/25 20:00, 8:00pm EST
co-op funds
CF, MDF
Color
Pit Navy
#1F2D3D
Brake Orange
#C2410C
Amber
#F59E5B
Shop Floor
#F4F1EC
Text
#2B2B2B
Navy for headers, with white type. Orange for buttons and links. Amber is for trim only, never for type. Text color on
white or Shop Floor.
Type and logo
Arial, or Helvetica if Arial is missing. Body 16 px or larger on screen. Sentence case for headings and buttons.
Logo for email, 236 x 52 px: https://pitstone.pellamstorefronts.com/assets/promo-garage-logo.png
Alt text: The Promo Garage by Pitstone Tire & Auto. The logo has its own navy background.
Sign-off
Emails to shops and field are signed "The Promo Garage team". No personal names.
```

## pitstone\_site\_settings.json

[Open the file](inputs/pitstone_site_settings.json) · JSON data, 4 KB

```
{
  "storefront": {
    "site_id": "PIT-0387",
    "name": "The Promo Garage",
    "client": "Pitstone Tire & Auto",
    "home_url": "https://pitstone.pellamstorefronts.com",
    "exported": "2026-07-13T15:42:08Z",
    "exported_by": "omatthews",
    "platform_now": "StorePoint 8.4.6",
    "platform_after": "StorePoint 9.1.2",
    "upgrade_wave": 2
  },
  "note": "now = live today. after = signed-off value that goes on with 9.1. null = setting does not exist in 8.4.",
  "settings": [
    {
      "area": "sign_in",
      "key": "auth.shop_orderer",
      "now": "password",
      "after": "password"
    },
    {
      "area": "sign_in",
      "key": "auth.franchise_approver",
      "now": "password",
      "after": "password"
    },
    {
      "area": "sign_in",
      "key": "auth.district_approver",
      "now": "saml_sso",
      "after": "saml_sso"
    },
    {
      "area": "sign_in",
      "key": "auth.hq",
      "now": "saml_sso",
      "after": "saml_sso"
    },
    {
      "area": "sign_in",
      "key": "password.min_length",
      "now": 8,
      "after": 12
    },
    {
      "area": "sign_in",
      "key": "session.idle_timeout_minutes",
      "now": 60,
      "after": 30
    },
    {
      "area": "checkout",
      "key": "checkout.one_page",
      "now": null,
      "after": true
    },
    {
      "area": "checkout",
      "key": "payment.shop_account",
      "now": true,
      "after": true
    },
    {
      "area": "checkout",
      "key": "payment.coop_fund",
      "now": true,
      "after": true
    },
    {
      "area": "checkout",
      "key": "payment.credit_card",
      "now": false,
      "after": false
    },
    {
      "area": "checkout",
      "key": "funds.coop_balance_in_cart",
      "now": null,
      "after": true
    },
    {
      "area": "checkout",
      "key": "shipto.free_entry",
      "now": false,
      "after": false
    },
    {
      "area": "checkout",
      "key": "checkout.delivery_estimate",
      "now": null,
      "after": true
    },
    {
      "area": "ordering",
      "key": "orders.order_again",
      "now": null,
      "after": true
    },
    {
      "area": "ordering",
      "key": "orders.kits",
      "now": true,
      "after": true
    },
    {
      "area": "ordering",
      "key": "orders.history_visible_from",
      "now": "2021-02-01",
      "after": "2024-07-01"
    },
    {
      "area": "ordering",
      "key": "proof.inline_viewer",
      "now": null,
      "after": true
    },
    {
      "area": "ordering",
      "key": "saved_designs",
      "now": true,
      "after": true
    },
    {
      "area": "ordering",
      "key": "direct_mail.list_upload",
      "now": true,
      "after": true
    },
    {
      "area": "ordering",
      "key": "inventory.backorder_alerts",
      "now": null,
      "after": false
    },
    {
      "area": "approvals",
      "key": "approvals.enabled",
      "now": true,
      "after": true
    },
    {
      "area": "approvals",
      "key": "approvals.threshold_usd",
      "now": 250,
      "after": 250
    },
    {
      "area": "approvals",
      "key": "approvals.mobile",
      "now": null,
      "after": true
    },
    {
      "area": "approvals",
      "key": "approvals.backup_approver",
      "now": null,
      "after": true
    },
    {
      "area": "approvals",
      "key": "approvals.bulk_approve",
      "now": null,
      "after": false
    },
    {
      "area": "integration",
      "key": "punchout.cxml",
      "now": false,
      "after": false
    },
    {
      "area": "integration",
      "key": "api.orders",
      "now": false,
      "after": false
    },
    {
      "area": "site",
      "key": "language_packs",
      "now": [
        "en-US"
      ],
      "after": [
        "en-US"
      ]
    },
    {
      "area": "site",
      "key": "rewards.points",
      "now": false,
      "after": false
    },
    {
      "area": "site",
      "key": "support.live_chat",
      "now": null,
      "after": false
    },
    {
      "area": "site",
      "key": "mail.from_address",
      "now": "noreply@pellamstorefronts.com",
      "after": "notices@mail.pellamstorefronts.com"
    }
  ]
}
```

## pitstone\_users\_2026-07-13.csv

[Open the file](inputs/pitstone_users_2026-07-13.csv) · CSV table, 39 KB

| user\_id | login\_id | contact\_email | role | location\_name | shop\_no | city | state | time\_zone | district | ownership | status | sign\_in | last\_login | promo\_emails |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20417 | shop0101 | shop0101@pitstonetire.com | Shop Orderer | Shop 0101 Charlotte | 0101 | Charlotte | NC | America/New\_York | Metrolina | Union County Tire LLC | Active | Password | 2026-07-05 | N |
| 20420 | shop0102 | shop0102@pitstonetire.com | Shop Orderer | Shop 0102 Charlotte | 0102 | Charlotte | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-07-10 | N |
| 20423 | shop0103 | shop0103@pitstonetire.com | Shop Orderer | Shop 0103 Charlotte | 0103 | Charlotte | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-07-10 | Y |
| 20426 | shop0106 | shop0106@pitstonetire.com | Shop Orderer | Shop 0106 Gastonia | 0106 | Gastonia | NC | America/New\_York | Metrolina | Union County Tire LLC | Active | Password | 2026-07-05 | N |
| 20429 | shop0109 | shop0109@pitstonetire.com | Shop Orderer | Shop 0109 Concord | 0109 | Concord | NC | America/New\_York | Metrolina | Lake Wylie Auto Group | Active | Password | 2026-06-02 | N |
| 20432 | shop0112 | shop0112@pitstonetire.com | Shop Orderer | Shop 0112 Kannapolis | 0112 | Kannapolis | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-07-10 | N |
| 20435 | shop0113 | shop0113@pitstonetire.com | Shop Orderer | Shop 0113 Matthews | 0113 | Matthews | NC | America/New\_York | Metrolina | Company | Disabled | Password | 2026-02-15 | Y |
| 20438 | shop0113-c2 | shop0113@pitstonetire.com | Shop Orderer | Shop 0113 Matthews | 0113 | Matthews | NC | America/New\_York | Metrolina | Company | Disabled | Password | 2025-10-15 | Y |
| 20441 | shop0116 | shop0116@pitstonetire.com | Shop Orderer | Shop 0116 Monroe | 0116 | Monroe | NC | America/New\_York | Metrolina | Lake Wylie Auto Group | Active | Password | 2026-07-12 | Y |
| 20444 | shop0117 | shop0117@pitstonetire.com | Shop Orderer | Shop 0117 Huntersville | 0117 | Huntersville | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-06-21 | Y |
| 20447 | shop0120 | shop0120@pitstonetire.com | Shop Orderer | Shop 0120 Mooresville | 0120 | Mooresville | NC | America/New\_York | Metrolina | Lake Wylie Auto Group | Active | Password | 2026-06-20 | N |
| 20450 | shop0121 | shop0121@pitstonetire.com | Shop Orderer | Shop 0121 Belmont | 0121 | Belmont | NC | America/New\_York | Metrolina | Union County Tire LLC | Active | Password | 2026-07-10 | N |
| 20453 | shop0122 | shop0122@pitstonetire.com | Shop Orderer | Shop 0122 Shelby | 0122 | Shelby | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-07-11 | Y |
| 20456 | shop0124 | shop0124@pitstonetire.com | Shop Orderer | Shop 0124 Albemarle | 0124 | Albemarle | NC | America/New\_York | Metrolina | Company | Disabled | Password | 2025-03-25 | Y |
| 20459 | shop0125 | shop0125@pitstonetire.com | Shop Orderer | Shop 0125 Indian Trail | 0125 | Indian Trail | NC | America/New\_York | Metrolina | Company | Active | Password | 2026-07-09 | Y |
| 20462 | shop0126 | shop0126@pitstonetire.com | Shop Orderer | Shop 0126 Greensboro | 0126 | Greensboro | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-06-11 | Y |
| 20465 | shop0128 | shop0128@pitstonetire.com | Shop Orderer | Shop 0128 Greensboro | 0128 | Greensboro | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-07-10 | N |
| 20468 | shop0129 | shop0129@pitstonetire.com | Shop Orderer | Shop 0129 Winston-Salem | 0129 | Winston-Salem | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-07-04 | Y |
| 20471 | shop0132 | shop0132@pitstonetire.com | Shop Orderer | Shop 0132 Winston-Salem | 0132 | Winston-Salem | NC | America/New\_York | Triad | Company | Active | Password | 2026-07-04 | N |
| 20474 | shop0133 | shop0133@pitstonetire.com | Shop Orderer | Shop 0133 High Point | 0133 | High Point | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-07-13 | N |
| 20477 | shop0134 | shop0134@pitstonetire.com | Shop Orderer | Shop 0134 Burlington | 0134 | Burlington | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-05-22 | N |
| 20480 | shop0135 | shop0135@pitstonetire.com | Shop Orderer | Shop 0135 Asheboro | 0135 | Asheboro | NC | America/New\_York | Triad | Company | Active | Password | 2026-07-04 | N |
| 20483 | shop0136 | shop0136@pitstonetire.com | Shop Orderer | Shop 0136 Lexington | 0136 | Lexington | NC | America/New\_York | Triad | Company | Active | Password | 2026-06-17 | Y |
| 20486 | shop0137 | shop0137@pitstonetire.com | Shop Orderer | Shop 0137 Thomasville | 0137 | Thomasville | NC | America/New\_York | Triad | Company | Active | Password | 2026-07-02 | Y |
| 20489 | shop0137-c2 | shop0137@pitstonetire.com | Shop Orderer | Shop 0137 Thomasville | 0137 | Thomasville | NC | America/New\_York | Triad | Company | Active | Password | 2026-06-26 | Y |
| 20492 | shop0138 | shop0138@pitstonetire.com | Shop Orderer | Shop 0138 Reidsville | 0138 | Reidsville | NC | America/New\_York | Triad | Deep River Tire &amp; Lube | Active | Password | 2026-07-02 | Y |
| 20495 | shop0141 | shop0141@pitstonetire.com | Shop Orderer | Shop 0141 Kernersville | 0141 | Kernersville | NC | America/New\_York | Triad | Company | Disabled | Password | 2025-08-14 | N |
| 20498 | shop0142 | shop0142@pitstonetire.com | Shop Orderer | Shop 0142 Raleigh | 0142 | Raleigh | NC | America/New\_York | Triangle | Company | Active | Password | 2026-06-26 | Y |
| 20501 | shop0143 | shop0143@pitstonetire.com | Shop Orderer | Shop 0143 Raleigh | 0143 | Raleigh | NC | America/New\_York | Triangle | Company | Active | Password | 2026-07-12 | Y |
| 20504 | shop0146 | shop0146@pitstonetire.com | Shop Orderer | Shop 0146 Durham | 0146 | Durham | NC | America/New\_York | Triangle | Company | Active | Password | 2026-06-02 | Y |
| 20507 | shop0148 | shop0148@pitstonetire.com | Shop Orderer | Shop 0148 Cary | 0148 | Cary | NC | America/New\_York | Triangle | Neuse Auto Partners | Active | Password | 2026-07-09 | Y |
| 20510 | shop0150 | shop0150@pitstonetire.com | Shop Orderer | Shop 0150 Garner | 0150 | Garner | NC | America/New\_York | Triangle | Neuse Auto Partners | Active | Password | 2026-07-11 | N |
| 20513 | shop0152 | shop0152@pitstonetire.com | Shop Orderer | Shop 0152 Wake Forest | 0152 | Wake Forest | NC | America/New\_York | Triangle | Neuse Auto Partners | Active | Password | 2026-06-22 | Y |
| 20516 | shop0152-c2 | shop0152@pitstonetire.com | Shop Orderer | Shop 0152 Wake Forest | 0152 | Wake Forest | NC | America/New\_York | Triangle | Neuse Auto Partners | Active | Password | 2026-07-10 | Y |
| 20519 | shop0153 | shop0153@pitstonetire.com | Shop Orderer | Shop 0153 Sanford | 0153 | Sanford | NC | America/New\_York | Triangle | Company | Active | Password | 2026-07-09 | Y |
| 20522 | shop0155 | shop0155@pitstonetire.com | Shop Orderer | Shop 0155 Henderson | 0155 | Henderson | NC | America/New\_York | Triangle | Company | Active | Password | 2026-07-07 | N |
| 20525 | shop0156 | shop0156@pitstonetire.com | Shop Orderer | Shop 0156 Clayton | 0156 | Clayton | NC | America/New\_York | Triangle | Neuse Auto Partners | Active | Password | 2026-06-28 | N |
| 20528 | shop0159 | shop0159@pitstonetire.com | Shop Orderer | Shop 0159 Apex | 0159 | Apex | NC | America/New\_York | Triangle | Company | Active | Password | 2026-07-09 | Y |
| 20531 | shop0160 | shop0160@pitstonetire.com | Shop Orderer | Shop 0160 Hickory | 0160 | Hickory | NC | America/New\_York | Foothills | Catawba Forks Auto | Active | Password | 2026-07-10 | N |
| 20534 | shop0162 | shop0162@pitstonetire.com | Shop Orderer | Shop 0162 Morganton | 0162 | Morganton | NC | America/New\_York | Foothills | Brown Mountain Tire Inc | Active | Password | 2026-07-11 | N |
| 20537 | shop0165 | shop0165@pitstonetire.com | Shop Orderer | Shop 0165 Lenoir | 0165 | Lenoir | NC | America/New\_York | Foothills | Company | Active | Password | 2026-07-07 | N |
| 20540 | shop0166 | shop0166@pitstonetire.com | Shop Orderer | Shop 0166 Statesville | 0166 | Statesville | NC | America/New\_York | Foothills | Company | Disabled | Password | 2025-07-22 | Y |
| 20543 | shop0168 | shop0168@pitstonetire.com | Shop Orderer | Shop 0168 Asheville | 0168 | Asheville | NC | America/New\_York | Foothills | Catawba Forks Auto | Active | Password | 2026-05-23 | Y |
| 20546 | shop0169 | shop0169@pitstonetire.com | Shop Orderer | Shop 0169 Hendersonville | 0169 | Hendersonville | NC | America/New\_York | Foothills | Company | Active | Password | 2026-06-30 | Y |
| 20549 | shop0169-c2 | shop0169@pitstonetire.com | Shop Orderer | Shop 0169 Hendersonville | 0169 | Hendersonville | NC | America/New\_York | Foothills | Company | Active | Password | 2026-06-25 | Y |
| 20552 | shop0170 | shop0170@pitstonetire.com | Shop Orderer | Shop 0170 Forest City | 0170 | Forest City | NC | America/New\_York | Foothills | Catawba Forks Auto | Active | Password | 2026-06-29 | Y |
| 20555 | shop0170-c2 | shop0170@pitstonetire.com | Shop Orderer | Shop 0170 Forest City | 0170 | Forest City | NC | America/New\_York | Foothills | Catawba Forks Auto | Disabled | Password | 2025-10-29 | Y |
| 20558 | shop0171 | shop0171@pitstonetire.com | Shop Orderer | Shop 0171 Wilkesboro | 0171 | Wilkesboro | NC | America/New\_York | Foothills | Company | Active | Password | 2026-06-27 | Y |
| 20561 | shop0171-c2 | shop0171@pitstonetire.com | Shop Orderer | Shop 0171 Wilkesboro | 0171 | Wilkesboro | NC | America/New\_York | Foothills | Company | Active | Password | 2026-07-06 | N |
| 20564 | shop0172 | shop0172@pitstonetire.com | Shop Orderer | Shop 0172 Boone | 0172 | Boone | NC | America/New\_York | Foothills | Company | Active | Password | 2026-06-02 | Y |
| 20567 | shop0174 | shop0174@pitstonetire.com | Shop Orderer | Shop 0174 Wilmington | 0174 | Wilmington | NC | America/New\_York | Coastal | Company | Active | Password | 2026-07-12 | Y |
| 20570 | shop0175 | shop0175@pitstonetire.com | Shop Orderer | Shop 0175 Jacksonville | 0175 | Jacksonville | NC | America/New\_York | Coastal | Company | Active | Password | 2026-06-29 | N |
| 20573 | shop0175-c2 | shop0175@pitstonetire.com | Shop Orderer | Shop 0175 Jacksonville | 0175 | Jacksonville | NC | America/New\_York | Coastal | Company | Disabled | Password | 2025-11-30 | Y |
| 20576 | shop0178 | shop0178@pitstonetire.com | Shop Orderer | Shop 0178 New Bern | 0178 | New Bern | NC | America/New\_York | Coastal | Company | Active | Password | 2026-06-13 | Y |
| 20579 | shop0179 | shop0179@pitstonetire.com | Shop Orderer | Shop 0179 Greenville | 0179 | Greenville | NC | America/New\_York | Coastal | Cape Fear Service Group | Active | Password | 2026-06-22 | N |
| 20582 | shop0180 | shop0180@pitstonetire.com | Shop Orderer | Shop 0180 Fayetteville | 0180 | Fayetteville | NC | America/New\_York | Coastal | Company | Active | Password | 2026-06-29 | Y |
| 20585 | shop0182 | shop0182@pitstonetire.com | Shop Orderer | Shop 0182 Lumberton | 0182 | Lumberton | NC | America/New\_York | Coastal | Company | Active | Password | 2026-07-11 | Y |
| 20588 | shop0184 | shop0184@pitstonetire.com | Shop Orderer | Shop 0184 Goldsboro | 0184 | Goldsboro | NC | America/New\_York | Coastal | Company | Active | Password | 2026-07-07 | Y |
| 20591 | shop0186 | shop0186@pitstonetire.com | Shop Orderer | Shop 0186 Kinston | 0186 | Kinston | NC | America/New\_York | Coastal | Company | Active | Password | 2026-07-05 | N |

… (179 more rows in the original file)
