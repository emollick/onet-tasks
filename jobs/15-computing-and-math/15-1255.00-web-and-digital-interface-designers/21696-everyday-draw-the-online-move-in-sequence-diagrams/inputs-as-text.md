# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gate part for the online move-in.eml

[Open the file](inputs/Gate%20part%20for%20the%20online%20move-in.eml) · email, 3 KB

```
From: Willie Marquez <wmarquez@blacklandselfstorage.com>
To: Maxine Perez <mperez@blacklandselfstorage.com>
Cc: Arjun Morales <amorales@blacklandselfstorage.com>, Susan Williams <swilliams@blacklandselfstorage.com>
Date: Fri, 16 Oct 2026 14:22:08 -0500
Subject: Gate part for the online move-in

Maxine,

Sorry I missed Wednesday. Here is how the gate side should go. Arjun and I talked it through this morning and he has the calls in his inventory.

33 of our 38 stores are on GateLynk. Five still have the old keypads that somebody has to program standing in front of them:

  #04  Garland, Forest Ln
  #09  Mesquite, Military Pkwy
  #17  Duncanville, Camp Wisdom Rd
  #22  Lancaster, Pleasant Run Rd
  #31  Waxahachie, Hwy 77

UnitLedger knows which is which, it's the gateSystem field.

GateLynk stores: the Access Service asks GateLynk for a code for the unit, good from the move-in date. GateLynk makes up the code and sends it down to the controller at the gate. It is not live until the controller has confirmed, and then GateLynk tells us. Don't give the renter a code before that. We've had people sitting at the gate with a dead code and it's always a Saturday.

If we haven't heard in 10 minutes, check with GateLynk one time. If it says active, carry on as normal, the notice just got lost. If it's still pending, the store's internet is probably down and the manager does it by hand.

By hand (that case, and all five keypad stores): put a program_gate_code task on the store manager's list, and at the same time tell the renter we're getting the gate ready and the store will have it done soon. Keypad stores don't need the 10 minute wait, go straight to this. The manager programs a code at the controller, then closes the task in UnitLedger with the code typed in. That closing is what tells us it's done.

After that it's the same for everybody. Save the code on the move-in, then send the renter the code, with hours and directions to the unit. Email always goes, with the signed lease and receipt attached. A text goes too if they said yes to texts. Same rule for the "getting it ready" message, email always, text if they said yes. No attachments on that one.

If GateLynk wakes up later and sends us a code after we've already given the manager the task, ignore it. The manager's code is the one that counts.

Managers are in 9:30 to 6, closed Sunday. A task that comes in at night waits for morning. The "getting it ready" message has the store hours in it so that's covered.

Willie

Willie Marquez
Facilities and Access Manager
Blackland Self Storage
972-555-0163
```

## Integration\_Inventory\_v0.6.xlsx

[Open the file](inputs/Integration_Inventory_v0.6.xlsx) · Excel workbook, 14 KB

**Sheet: Systems**

| Integration inventory v0.6   \|   16 Oct 2026   \|   A. Morales |   |   |   |   |   |
|---|---|---|---|---|---|
| System | What it does | Ours / vendor | Our contact | Auth | Notes |
| Browser (rental site) | Public website, runs on the renter's phone or computer | Ours | Arjun Morales | Session cookie | About 7 in 10 rentals start on a phone |
| Rental API | Back end for the website. Holds the status of each online rental | Ours | Arjun Morales | n/a | Receives webhooks from VeriTally, InkLane, UnitLedger and Paycove |
| Access Service | Background worker. Sets up gate codes and tells the renter | Ours | Arjun Morales | n/a | New for online move-in. No screens. Own queue and own webhook addresses |
| UnitLedger | Property management system: units, holds, tenants, leases, ledgers, store task lists | Vendor | Sara Moreno | API key | System of record. Store managers work in it all day |
| VeriTally | Checks photo ID against a selfie | Vendor | Sara Moreno | OAuth client | Hosted capture page, opened full screen in a frame |
| InkLane | Lease e-signature | Vendor | Sara Moreno | OAuth client | Hosted signing page, opened in a frame |
| Paycove | Card payments | Vendor | Diane Kennedy | API key | Card fields on our pages are theirs, so we stay out of PCI scope |
| GateLynk | Cloud control for gates and keypads | Vendor | Willie Marquez | API key | Not at every store, see Willie's list |
| Gate controller | Box at the gate. Holds the live codes and runs the keypad | On site | Willie Marquez | n/a | Talks only to GateLynk, or is programmed by hand |
| Pingrove | Sends texts and emails | Vendor | Cheyenne Roberts | API key | Contact center uses it too |

**Sheet: Calls**

| Calls (request and response) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ref | From | To | Method and path | What for | Sends | Success | Other answers | Used by | Notes |
| R-01 | Browser | Rental API | POST /rentals | Start a rental and hold a unit | facilityId, unitTypeId, moveInDate | 201 rentalId, unitNo, holdExpiresAt | 409 no\_units, alternatives\[\] | OMI |   |
| R-02 | Browser | Rental API | PUT /rentals/{id}/renter | Save renter details | name, address, email, mobile, smsConsent, activeDuty, altContact | 200 nextStep=id\_check | 403 cannot\_rent\_online | OMI |   |
| R-03 | Browser | Rental API | POST /rentals/{id}/id-check | Start one ID check attempt | (none) | 201 captureUrl, attemptNo |   | OMI | Call once for each attempt |
| R-04 | Browser | Rental API | GET /rentals/{id} | Where is this rental up to? | (none) | 200 status, attemptsLeft |   | OMI | Poll every 2 s while S3a or S5a is open. Also called once when the hold countdown on screen reaches zero. Values on Rental status sheet |
| R-05 | Browser | Rental API | GET /rentals/{id}/quote | Amount due today | protection=plan or own | 200 lines\[\], totalDue |   | OMI | Call again if the renter changes protection |
| R-06 | Browser | Rental API | POST /rentals/{id}/payment | Authorize the card and get the lease ready | cardToken, autopay (true/false) | 200 signingUrl | 402 declined, attemptsLeft | OMI |   |
| R-20 | Browser | Rental API | GET /account/balance | Balance for a signed-in renter | (none) | 200 balanceDue, dueDate |   | Bill pay | SD-11 |
| R-21 | Browser | Rental API | POST /account/payments | Pay a bill | cardToken, amount | 200 receiptNo | 402 declined | Bill pay | SD-11 |
| U-01 | Rental API | UnitLedger | POST /holds | Hold one unit of a type | facilityId, unitTypeId, minutes | 201 holdId, unitNo, expiresAt | 409 none\_available | OMI |   |
| U-02 | Rental API | UnitLedger | GET /facilities/{id}/availability | What else is free at this store | (none) | 200 unitTypes\[\] |   | OMI | Also feeds the public facility pages |
| U-03 | Rental API | UnitLedger | PATCH /holds/{id} | Move the hold end time | expiresAt | 200 expiresAt |   | OMI |   |
| U-04 | Rental API | UnitLedger | DELETE /holds/{id} | Release the hold | (none) | 204 |   | OMI |   |
| U-05 | Rental API | UnitLedger | GET /tenants | Look for an existing tenant | mobile, email | 200 match = none, good\_standing or do\_not\_rent; tenantId |   | OMI | Always 200, read the match field |
| U-06 | Rental API | UnitLedger | POST /tenants | Create a tenant | renter details | 201 tenantId |   | OMI | New renters |
| U-07 | Rental API | UnitLedger | PATCH /tenants/{id} | Update a tenant | renter details | 200 |   | OMI, Account | Returning renters: refresh address, consent and active duty |
| U-08 | Rental API | UnitLedger | POST /quotes | Price the move-in | holdId, moveInDate, protection | 200 lines\[\], totalDue |   | OMI | Prorated rent, admin fee, protection plan |
| U-09 | Rental API | UnitLedger | POST /move-ins | Post the move-in | holdId, tenantId, lease PDF | 201 leaseNo, ledgerId |   | OMI | Accepted up to 5 min after the hold ends |
| U-10 | Rental API | UnitLedger | POST /ledgers/{id}/payments | Post a payment | receiptNo, amount | 201 entryId |   | OMI, Bill pay |   |
| U-11 | Rental API | UnitLedger | PUT /ledgers/{id}/autopay | Turn on autopay | customerId | 200 |   | OMI, Account |   |
| U-12 | Rental API or Access Service | UnitLedger | POST /tasks | Put a task on the store manager's list | facilityId, type, rentalId or leaseNo | 201 taskId |   | OMI, Move-out | Types: finish\_in\_store, program\_gate\_code, inspect\_unit |
| U-13 | Access Service | UnitLedger | GET /move-ins/{leaseNo} | Get what is needed for a gate code | (none) | 200 unitNo, moveInDate, siteId, gateSystem, email, mobile, smsConsent, storeHours, leasePdf, receiptPdf |   | OMI | gateSystem = gatelynk or keypad |
| U-14 | Access Service | UnitLedger | PUT /move-ins/{leaseNo}/access | Record the gate code | gateCode, source | 200 |   | OMI | source = gatelynk or manual |
| U-15 | Rental API | UnitLedger | GET /ledgers/{id} | Ledger balance | (none) | 200 balanceDue, dueDate |   | Bill pay | SD-11 |
| U-16 | Rental API | UnitLedger | POST /move-outs | Give notice | leaseNo, date | 201 noticeId |   | Move-out | Phase 2 |
| U-17 | Rental API | UnitLedger | POST /transfers | Move to another unit | leaseNo, unitTypeId | 201 transferId | 409 none\_available | Transfer | Phase 2 |
| V-01 | Rental API | VeriTally | POST /sessions | Open an ID check session | reference = rentalId | 201 sessionId, captureUrl |   | OMI | One session for each attempt |
| V-02 | Browser | VeriTally | (hosted page) captureUrl | Renter photographs ID and takes a selfie | ID images, selfie | Frame closes, see E-02 |   | OMI | Images go straight to VeriTally, never through us |
| I-01 | Rental API | InkLane | POST /envelopes | Prepare the lease for signing | templateId, renter, unitNo, lines\[\] | 201 envelopeId, signingUrl |   | OMI |   |
| I-02 | Browser | InkLane | (hosted page) signingUrl | Renter reads and signs the lease | signature | Frame closes, see E-04 |   | OMI |   |
| I-03 | Rental API | InkLane | GET /envelopes/{id}/document | Get the signed lease | (none) | 200 lease PDF |   | OMI |   |
| I-04 | Rental API | InkLane | POST /envelopes/{id}/void | Cancel an unsigned lease | (none) | 200 |   | OMI |   |
| P-01 | Browser | Paycove | POST /tokens | Swap card details for a token | card number, expiry, CVV | 201 cardToken |   | OMI, Bill pay | Card data. Token can be used once |
| P-02 | Rental API | Paycove | POST /authorizations | Reserve the money | cardToken, amount | 201 authId | 402 declined | OMI | Authorization lasts 7 days |
| P-03 | Rental API | Paycove | POST /authorizations/{id}/capture | Take the money | (none) | 200 receiptNo |   | OMI |   |
| P-04 | Rental API | Paycove | POST /authorizations/{id}/void | Let the money go | (none) | 200 |   | OMI |   |
| P-05 | Rental API | Paycove | POST /customers | Keep the card on file | authId | 201 customerId |   | OMI, Account | Made from the authorization, so no second token |
| P-06 | Rental API | Paycove | POST /charges | Charge in one step | cardToken, amount | 201 receiptNo | 402 declined | Bill pay | SD-11 |
| P-07 | Rental API | Paycove | POST /refunds | Refund | receiptNo, amount | 201 refundId |   | Move-out | Phase 2 |
| G-01 | Access Service | GateLynk | POST /sites/{siteId}/codes | Ask for a gate code | unitNo, validFrom | 202 codeId, status=pending |   | OMI | 202 means queued. The code is not live yet |
| G-02 | Access Service | GateLynk | GET /codes/{id} | Check on a code | (none) | 200 status, gateCode |   | OMI | status = pending or active. gateCode only when active |
| G-03 | Access Service | GateLynk | DELETE /codes/{id} | Remove a code | (none) | 204 |   | Move-out | Phase 2 |
| N-01 | Access Service | Pingrove | POST /messages/sms | Send a text | mobile, templateId, fields | 202 messageId |   | OMI, Contact center | Only with smsConsent |
| N-02 | Access Service | Pingrove | POST /messages/email | Send an email | email, templateId, fields, attachments | 202 messageId |   | OMI, Contact center |   |

**Sheet: Events and webhooks**

| Events and webhooks (one way, sender does not wait) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | From | To | How | Event | Carries | Used by | Notes |
| E-01 | VeriTally | Rental API | POST /webhooks/veritally | idcheck.completed | sessionId, result = approved, unreadable or declined | OMI | Usually 5 to 20 s after the frame closes |
| E-02 | VeriTally | Browser | Frame message | capture\_closed | (nothing useful) | OMI | Only means the renter has finished with the camera |
| E-03 | InkLane | Rental API | POST /webhooks/inklane | envelope.completed or envelope.declined | envelopeId | OMI | This is the one that counts |
| E-04 | InkLane | Browser | Frame message | signing\_closed | (nothing useful) | OMI | Comes whether they signed or declined. Use it to close the frame and show S5a, nothing more |
| E-05 | UnitLedger | Rental API | POST /webhooks/unitledger | hold.expired | holdId | OMI | UnitLedger frees the unit itself. Ignore if status is already lease\_signed or moved\_in |
| E-06 | Rental API | Access Service | Queue | movein.completed | leaseNo | OMI | Rental API does not wait for anything back |
| E-07 | GateLynk | Gate controller | GateLynk's own link | Code push; controller confirms back | unitNo, gateCode, validFrom | OMI | Usually under a minute. Longer if the store's internet is down |
| E-08 | GateLynk | Access Service | POST /webhooks/gatelynk | code.active | codeId, gateCode | OMI | Sent once the controller has confirmed |
| E-09 | UnitLedger | Access Service | POST /webhooks/unitledger-tasks | task.completed | taskId, gateCode | OMI | Manager types the code in when closing the task |
| E-10 | Paycove | Rental API | POST /webhooks/paycove | dispute.opened | receiptNo, amount | Disputes | Goes to accounting by email today |

**Sheet: Rental status**

| Rental status (what GET /rentals/{id} returns) |   |   |   |
|---|---|---|---|
| status | Set when | Screen | Final? |
| held | Unit is on hold | S2 | No |
| id\_pending | An ID check attempt has started | S3 / S3a | No |
| id\_unreadable | VeriTally could not read the images, attempts left | S3b | No |
| id\_approved | VeriTally approved | S4 | No |
| counter | ID declined, or third unreadable attempt | S3c | Yes, online |
| payment\_blocked | Third declined card | S4b | Yes, online |
| payment\_authorized | Card authorized, lease ready to sign | S5 | No |
| lease\_signed | InkLane says the lease is complete | S5a | No |
| moved\_in | Move-in posted and money taken | S6 | Yes |
| lease\_declined | Renter declined the lease | S5b | Yes |
| expired | Hold ran out before the lease was signed | S5c | Yes |
| cannot\_rent | Tenant match came back do\_not\_rent | S2a | Yes |

## OMI\_Wireframes\_v4.pdf

[Open the file](inputs/OMI_Wireframes_v4.pdf) · PDF, 10 KB

```
--- page 1 of 2 ---
Online move-in wireframes, v4
Blackland Self Storage, Digital   |   D. Delgado   |   October 19, 2026
Sheet 1 of 2
S1  Choose a unit
Facility page, existing. Rent now starts the hold.
BLACKLAND
Richardson, Arapaho Rd
Open 9:30 to 6. Gate 6 am to 10 pm
5 x 10  Ground floor
$64 / month
Rent now
10 x 10  Climate controlled
$129 / month
Rent now
10 x 20  Drive up
$171 / month
Rent now
S1a  Just sold out
Size went while they were looking.
BLACKLAND
That size just went
These are free at the same store
today.
10 x 15  Climate controlled
$158 / month
Rent now
10 x 20  Drive up
$171 / month
Rent now
S2  Your details
Countdown shows on every screen from here to S5.
BLACKLAND
Unit held for 29:41
Your details
Full name
Home address
Email
Mobile
Emergency contact
Text me about my rental
I am on active military duty
Continue
S2a  Finish by phone
No reason given on this page.
BLACKLAND
Let's finish this by
phone
We can't complete this rental online.
Please call us and we will help.
Call 972-555-0140
S3  Check your ID
VeriTally page in a full-screen frame.
BLACKLAND
Unit held for 24:10
Check your ID
Take a photo of your ID, then a selfie.
Camera
Take photo
S3a  Checking
Until the result arrives.
BLACKLAND
Unit held for 22:55
Checking your ID
This usually takes less than half a
minute. Please keep this page open.
S3b  Try again
Shows attempts left.
BLACKLAND
Unit held for 22:31
We couldn't read that
Find better light and lay the card flat.
You have 2 tries left.
Try again
S3c  Finish at the store
Online flow ends here.
BLACKLAND
Your unit is saved
We need to see your ID in person.
We will hold the unit until close of the
next business day. The store
manager will call you.
Unit 2117
Get directions

--- page 2 of 2 ---
Online move-in wireframes, v4
Blackland Self Storage, Digital   |   D. Delgado   |   October 19, 2026
Sheet 2 of 2
S4  Pay today
Card boxes are Paycove fields.
BLACKLAND
Unit held for 29:58
Due today $131.40
Our protection plan
I have my own insurance
Card number
Expiry and CVV
Pay by autopay each month
Continue to lease
We won't charge you until you sign.
S4a  Card declined
S4 with a message. Tries left shown.
BLACKLAND
Unit held for 26:12
That card was declined
Try another card. You have 2 tries
left.
Card number
Expiry and CVV
Try this card
S4b  Pay by phone
After the third decline.
BLACKLAND
Unit held for 21:47
Let's sort this out by
phone
Your unit is still on hold. Call us
before the time runs out and we will
finish it with you.
Call 972-555-0140
S5  Sign your lease
InkLane page in a frame. Has its own Sign and Decline.
BLACKLAND
Unit held for 25:20
Sign your lease
Lease, 6 pages
Sign
Decline
S5a  Finishing up
After the signing frame closes.
BLACKLAND
Finishing up
We are saving your lease and taking
your payment. Please keep this page
open.
S5b  Lease declined
BLACKLAND
No problem
You have not been charged and the
unit has been let go.
Back to the store page
S5c  Time ran out
Can show from S2 on.
BLACKLAND
Your hold ran out
You have not been charged. The unit
may still be free.
Start again
S6  You're moved in
Does not wait for the gate code.
BLACKLAND
You're moved in
Unit 2117, second floor
Receipt 88-204417
Your gate code is on its way by email,
and by text if you asked for texts.
Don't set off until you have it.
Get directions
```

## Online\_Move-In\_Workshop\_Notes\_2026-10-14.docx

[Open the file](inputs/Online_Move-In_Workshop_Notes_2026-10-14.docx) · Word document, 38 KB

Wednesday, October 14, 2026, 1:00 to 3:30 pm, Stemmons office, large conference room

Present: Maxine Perez (Digital), Arjun Morales (Web development), Susan Williams (Store operations), Sara Moreno (Leasing and compliance), Cheyenne Roberts (Contact center), Diane Kennedy (Accounting). Willie Marquez (Facilities and access) was at the Lancaster store and will send the gate part by email. Dylan Delgado on PTO.

Goal: a renter can pick a unit, show ID, pay, sign and get a gate code without going to the counter. Screens are the OMI set, S1 to S6.

#### 1. Hold and verify (S1 to S3)

- Renter taps Rent now on a unit size. We hold a real unit right then, for 30 minutes, and the countdown shows from S2 on.

- If that size has just sold out, we show the other sizes free at the same store (S1a). Picking one starts over with a new hold.

- Renter fills in the details page. We look them up in UnitLedger by mobile and email. New people get a tenant record. Returning tenants in good standing keep the record they have and we update it.

- If the match comes back do not rent, we let the unit go and show S2a with the contact center number. Sara: the page must not say why, and the reason must not be sent to the browser at all.

- Everyone does the ID check, returning or not (Sara). It is on VeriTally's page. When the camera part is finished we show S3a and wait for the result.

- Approved: we reset the hold to a fresh 30 minutes and go on to payment. Susan wants people to have the full time for the lease.

- Unreadable: they can try again. Three attempts in all, counting the first.

- Declined, or a third unreadable: they finish at the store. We extend the hold to close of the next business day, put a finish_in_store task on the store manager's list, and show S3c. No text or email; the manager phones them.

#### 2. Lease and pay (S4 to S6)

- S4 shows what is due today. Renter picks our protection plan or says they have their own insurance, and the total updates if they switch. Our plan is picked by default.

- Card next. Diane wants the card authorized before the lease goes out, so nobody signs a lease on a dead card. We do not take the money yet.

- Declined card: try another, three tries in all. After the third we stop and show S4b with the contact center number. We leave the hold running so Cheyenne's team can finish it by phone.

- Card good: lease opens in InkLane (S5). Renter reads and signs on the page. When the page closes we show S5a while we finish up.

- Once InkLane confirms the lease is signed, we get the signed copy, post the move-in in UnitLedger with it, and only then take the money and post the payment. Diane was firm on this order: no move-in, no charge.

- If they ticked autopay on S4, we keep the card on file and turn autopay on. This comes after the first payment has posted.

- Then we hand off to the gate code job and show S6. S6 does not wait for the code. It says the code is on its way.

- If the renter declines the lease: let the card authorization go, let the unit go, show S5b.

- If the hold runs out before they sign: let the authorization go and cancel the lease if we have got that far, show S5c. UnitLedger frees the unit itself.

#### 3. Gate access (after S6)

- Willie to send. Susan's only request: the renter must hear something from us either way, and the store manager must know if there is something to do by hand.

#### Decisions

| **No.** | **Decision**                                                                                                                                                                                  | **Who**         |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| D1      | Hold is 30 minutes, reset once to a fresh 30 when ID is approved.                                                                                                                             | Susan           |
| D2      | ID check for everyone. Three attempts.                                                                                                                                                        | Sara            |
| D3      | Authorize, sign, post the move-in, then capture. In that order.                                                                                                                               | Diane           |
| D4      | Three card tries, then the contact center.                                                                                                                                                    | Diane, Cheyenne |
| D5      | A hold can run out at any point from S2 on. Draw it once, in the lease and pay diagram, because that is where money is involved. Put a note on the hold and verify diagram that points to it. | Arjun           |
| D6      | Three diagrams: SD-14 Hold and verify, SD-15 Lease and pay, SD-16 Gate access.                                                                                                                | Maxine, Arjun   |
| D7      | A signed-in shortcut for existing renters is phase 2. So are transfers and move-out. Leave them off.                                                                                          | Maxine          |

## SD-11\_Online\_Bill\_Pay\_v1.2.pdf

[Open the file](inputs/SD-11_Online_Bill_Pay_v1.2.pdf) · PDF, 4 KB

```
SD-11  Online bill pay
Blackland Self Storage, Digital
Version
1.2
Date
25 Aug 2026
Drawn by
A. Morales
Status
Approved
Sheet
1 of 1
ref
SD-09 Account sign-in (renter is signed in from here on)
1. Opens "Pay my bill"
2. GET /account/balance
3. GET /ledgers/{id}
4. 200 balanceDue, dueDate
5. 200 balanceDue, dueDate
B1 Pay my bill
6. Enters card, taps Pay
7. POST /tokens  [PCI]
8. 201 cardToken
9. POST /account/payments
10. POST /charges
alt
[card approved]
11. 201 receiptNo
12. POST /ledgers/{id}/payments
13. 201 entryId
14. 200 receiptNo
B2 Receipt
[card declined]
15. 402 declined
16. 402 declined
B3 Try another card
Renter
Browser
Rental site
Rental API
UnitLedger
Property management
Paycove
Card payments
Notes
Card data goes from the browser straight to Paycove. The Rental API only ever sees cardToken.
A declined card leaves the ledger untouched. The renter can try again from B3 as often as they like.
Change log: v1.0 14 Apr 2026 first issue.  v1.1 2 Jun 2026 sign-in moved out to SD-09.  v1.2 25 Aug 2026 B3 added.
```

## Sequence\_Diagram\_Conventions.docx

[Open the file](inputs/Sequence_Diagram_Conventions.docx) · Word document, 37 KB

Blackland Self Storage, Digital. Arjun Morales, September 2, 2026. SD-11 Online bill pay is drawn this way if you want to see it on a page.

##### Page

- 11 x 17 landscape. No text under 8 pt when printed. If a diagram gets too long, carry on to another sheet (mark them 1 of 2, 2 of 2 and so on) and do not shrink it.

- Title block with the SD number, name, version, date, drawn by, status and sheet. First issue for review is v0.1, status Draft.

- Notes along the bottom: business rules that do not fit on an arrow, and anything still open.

##### Lifelines

- People on the left, then our own systems, then everyone else's. Eight at most on one diagram.

- People are stick figures. Ours are blue boxes, outside systems are gray boxes. Use the system names in the integration inventory.

- Only show systems that send or receive something on that diagram.

##### Messages

| **What**                                | **Line**                | **Label**                                                                           |
|-----------------------------------------|-------------------------|-------------------------------------------------------------------------------------|
| Request that waits for an answer        | Solid, filled arrowhead | Method and path as in the inventory. For a person, a few plain words: Taps Rent now |
| Answer                                  | Dashed, open arrowhead  | Status code and the fields the next step uses                                       |
| One-way event, webhook or queue message | Solid, open arrowhead   | Event name, with the result if there is one                                         |

- Number every message in order from 1, straight down the page and across sheets. Each diagram starts again at 1.

- Put \[PCI\] after any message that carries card details and \[ID\] after any that carries ID images.

- We answer every webhook with a bare 200. Do not draw those.

- Our step that sends nothing to anybody (changing a status, counting tries) is a short arrow from a lifeline to itself. Use it only where it helps.

##### Frames

- alt for either/or, opt for maybe, loop for repeats, par for at the same time. Put the condition in square brackets.

- Use break for an exit that ends the flow, so the main path stays on the left margin and is not buried in an alt.

- No more than two frames deep.

- ref for another diagram, with its SD number.

##### Screens

- Each time the renter sees a different screen, put a note on the Browser lifeline with the screen number and name.

##### Leave out

- Timeouts, 5xx errors and retries after them. They work the same everywhere and are in WEB-ERR-02.

- Anything inside an outside system that we cannot see, except where we have to wait for it.
