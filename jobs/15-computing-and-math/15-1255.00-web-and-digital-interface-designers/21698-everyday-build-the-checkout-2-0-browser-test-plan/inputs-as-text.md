# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Checkout\_2.0\_functional\_spec\_v1.3.docx

[Open the file](inputs/Checkout_2.0_functional_spec_v1.3.docx) · Word document, 44 KB

| **Item**            | **Detail**                                                  |
|---------------------|-------------------------------------------------------------|
| **Version**         | 1.3, signed off November 5, 2026                            |
| **Release**         | R26.4, live Tuesday, December 8, 2026                       |
| **Site**            | harrowgatesupply.com (customer web) and branch counter mode |
| **Owner**           | Joan Espinoza, product manager, digital commerce            |
| **Design**          | Jose Yang                                                   |
| **Outside systems** | Dwight Owens, integrations                                  |

#### 1. Purpose and scope

Checkout 2.0 replaces the single long checkout page with four steps: Delivery, Payment, Review, Confirmation. It adds Harrowgate truck delivery as its own choice, live carrier rates, address checking and hosted card fields.

In scope: the four steps, the messages customers see when an outside system is slow or down, confirmation email and text, and counter mode on the branch tablets.

Not in scope: cart page, Quick Order Pad (R26.3), sign-in and registration, Order history, order status emails after the first confirmation, and the ERP screens.

#### 2. Who uses it

| **User**                     | **How they use checkout**                                                                                          |
|------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Contractor with terms**    | Signed in. Pays on account (Net 30) or by card. Often on a phone at a job site.                                    |
| **Cash customer**            | Signed in, account number starts with 900. Card only.                                                              |
| **Branch counter associate** | Enters an order for a customer at the counter on the branch tablet. Counter mode turns on from the tablet profile. |

There is no guest checkout.

#### 3. Breakpoints

| **Viewport width** | **Layout**                            | **Order summary**                                                   |
|--------------------|---------------------------------------|---------------------------------------------------------------------|
| **320 to 599 px**  | One column. Buttons full width.       | Bar fixed to the bottom with the total and a "Show details" control |
| **600 to 1023 px** | One column, centered, 640 px maximum. | Collapsed panel above the step, total always visible                |
| **1024 px and up** | Two columns.                          | Open panel on the right, stays in view while scrolling              |

Counter tablets are in a fixed landscape stand at 1180 by 820, so they get the two-column layout.

#### 4. Requirements

##### Delivery

| **ID**    | **Requirement**                                                                                                                                                                                                                                                                                                                                                                  |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-01** | Checkout opens on the Delivery step with every cart line, quantity and price carried over. A signed-out visitor is sent to Sign in first and comes back to Delivery with the cart unchanged.                                                                                                                                                                                     |
| **CO-02** | Three delivery methods are listed in this order: Branch pickup, Harrowgate truck, Ship by carrier. Branch pickup is preselected with the account's home branch. Harrowgate truck is listed only when the ship-to ZIP is in the truck zone (ZIPs starting 080, 081, 189, 190, 191, 193, 194 or 198). The account's saved ship-to is filled in; changing the ZIP updates the list. |
| **CO-03** | Branch pickup shows stock for each line at the chosen branch: "In stock", "2 of 6 today, rest by Fri, Dec 4" (the date comes from the ERP), or "Not at this branch" with a link to the nearest branch that has the full quantity. Following the link switches the pickup branch.                                                                                                 |
| **CO-04** | Pickup is promised for today when the order is placed before 3:00 pm branch time, and for the next branch business day from 3:00 pm on. Branch business days are Monday to Friday, less ERP holidays.                                                                                                                                                                            |
| **CO-05** | Harrowgate truck delivery costs \$25.00. There is no charge when merchandise is \$500.00 or more.                                                                                                                                                                                                                                                                                |
| **CO-06** | The ship-to form follows the field rules in section 6. A field is checked when the customer leaves it and again on Continue. Continue does not move on while any field is in error.                                                                                                                                                                                              |
| **CO-07** | On Continue, a truck or carrier ship-to is sent to the address service. Verified: go to Payment. Suggested: open a dialog (M-06) with "Use suggested" and "Keep what I typed". Missing unit: show M-07 at the Suite/unit field. Not found: show M-08 with a "Use it anyway" button.                                                                                              |
| **CO-08** | If the address service returns an error, accept the address as typed, go to Payment, and show M-09 on Review.                                                                                                                                                                                                                                                                    |
| **CO-09** | Ship by carrier lists up to three rates, lowest first, with the lowest preselected. When the order weighs more than 150 lb, one truck freight (LTL) rate is shown with a "Liftgate needed" checkbox that adds the liftgate charge to the total.                                                                                                                                  |
| **CO-10** | If the carrier service returns no rates, or has not answered in 8 seconds, show M-10, set the freight line to "To be confirmed" and let the customer go on.                                                                                                                                                                                                                      |
| **CO-11** | PO number is optional, except on accounts marked PO required. Up to 22 characters: letters, numbers, hyphens, slashes.                                                                                                                                                                                                                                                           |

##### Payment

| **ID**    | **Requirement**                                                                                                                                                                                                                                                        |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-12** | Accounts with terms see On account (preselected) and Card. Accounts without terms see Card only.                                                                                                                                                                       |
| **CO-13** | On account shows available credit. When the order total is over it, On account is disabled with M-11. When the account is on credit hold, On account is not listed and M-12 shows above the card fields.                                                               |
| **CO-14** | Card number, expiry and security code are Corvane hosted fields (an iframe). They use our font, border and error styles, space the number in fours, and show the card brand. Continue stores a token only; the card is authorized when the customer places the order.  |
| **CO-15** | If Corvane refuses the card, return to Payment with delivery details and PO number still filled in and the card fields empty. Declined or insufficient funds: M-13 above the card fields. Security code mismatch: M-14 at Security code. Expired card: M-15 at Expiry. |
| **CO-16** | If Corvane has not answered an authorization in 20 seconds, stop waiting, return to Payment and show M-16. No order is created.                                                                                                                                        |
| **CO-17** | If the hosted fields have not loaded in 10 seconds, show M-17 where they would be. On account stays usable.                                                                                                                                                            |

##### Review and place order

| **ID**    | **Requirement**                                                                                                                                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-18** | Review shows delivery, payment method (card brand and last four digits, or On account), PO number, lines, merchandise, freight, tax and total. Each block has an Edit link that opens its step with entries kept; Continue then returns to Review. |
| **CO-19** | Tax comes from the tax service: by ship-to address for truck and carrier, by branch address for pickup. Accounts with a certificate on file show "Tax exempt, certificate on file" and \$0.00.                                                     |
| **CO-20** | If the tax service returns an error, the total is labeled "Total before tax". On account orders show M-18 and can be placed. Card orders show M-19 and Place order is disabled.                                                                    |
| **CO-21** | Place order rechecks stock. If a line can no longer be filled as shown on Delivery, do not submit. Show M-20 at the top of Review with the new line status and a "Confirm changes" button that turns Place order back on.                          |
| **CO-22** | One order only. Place order is disabled with a spinner after the first press. Double-clicks, double-taps and a page refresh while submitting must not create a second order.                                                                       |
| **CO-23** | If the ERP has not accepted the order in 30 seconds, queue it and show the Confirmation page with M-21 in place of the order number.                                                                                                               |

##### Confirmation

| **ID**    | **Requirement**                                                                                                                                                                                                                                                              |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-24** | Confirmation shows the order number, delivery or pickup details, branch name and phone, lines and total. Print gives one Letter page without header, navigation or buttons for orders of up to 10 lines.                                                                     |
| **CO-25** | A confirmation email goes to the account email within 2 minutes, and to a second address if one was entered on Review. Order number, lines and total match the Confirmation page.                                                                                            |
| **CO-26** | A pickup customer can ask for texts about the order by entering a mobile number on Review; the first one confirms the order. The number follows the rule in section 6. If the text provider rejects the number, the order still goes through and M-23 shows on Confirmation. |

##### Layout and behavior

| **ID**    | **Requirement**                                                                                                                                                                                              |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-27** | Layouts follow the breakpoints in section 3. No sideways scrolling and no cut-off content at any width from 320 px up.                                                                                       |
| **CO-28** | Turning a phone or tablet keeps the current step and everything entered, including the delivery method.                                                                                                      |
| **CO-29** | Phones and tablets open the number keypad for ZIP, phone, card number, expiry and security code. Name, address, phone and email fields accept browser autofill.                                              |
| **CO-30** | The browser Back button goes back one step with entries kept. From Confirmation, Back goes to Order history, never to Payment or Review.                                                                     |
| **CO-31** | After 28 minutes idle a customer sees M-24; "Stay signed in" resets the timer. At 30 minutes they are signed out. Signing back in returns to the same step with delivery details kept and card fields empty. |

##### Branch counter mode

| **ID**    | **Requirement**                                                                                                                                                                                                                      |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-32** | On a counter tablet the associate enters their associate ID and the customer's account number before Delivery. Both print on the Confirmation page. The card option reads "Take card at terminal" and the Corvane fields never load. |
| **CO-33** | After 5 minutes idle, counter mode goes back to the associate ID screen and clears the customer, address and PO number. No sign-out warning is shown.                                                                                |
| **CO-34** | Buttons, checkboxes and links in counter mode are at least 44 by 44 px. Nothing in checkout opens a new tab or leaves harrowgatesupply.com.                                                                                          |

##### Accessibility (WCAG 2.2 AA)

| **ID**    | **Requirement**                                                                                                                                                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CO-35** | The whole checkout, including the Corvane fields and the address dialog, can be completed with the keyboard alone. Focus is always visible, moves to the step heading when the step changes, and returns to Continue when the dialog closes. |
| **CO-36** | Errors are listed in a summary at the top of the step that links to each field, and are tied to their fields. Screen readers announce errors, freight rates loading and arriving, and changes to the total.                                  |
| **CO-37** | At 200% zoom all content and controls are usable. Text contrast is at least 4.5:1; field borders, icons and focus rings are at least 3:1.                                                                                                    |

#### 5. Messages

Text is final. Amounts, dates and reference numbers are filled in by the system.

| **ID**   | **Where**                               | **Text**                                                                                                                       |
|----------|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **M-01** | Any required field left blank           | Enter {field name}. (Example: Enter street address.)                                                                           |
| **M-02** | ZIP code                                | Enter a 5-digit ZIP code or ZIP+4.                                                                                             |
| **M-03** | Contact phone                           | Enter a 10-digit phone number.                                                                                                 |
| **M-04** | PO number blank, PO required            | This account needs a PO number.                                                                                                |
| **M-05** | PO number, other characters             | Use letters, numbers, hyphens and slashes only.                                                                                |
| **M-06** | Address dialog heading                  | Did you mean this address?                                                                                                     |
| **M-07** | Suite/unit                              | Add a suite, unit or floor number for this building.                                                                           |
| **M-08** | Address not found                       | We can't find this address. If it's a new job site, you can still use it.                                                      |
| **M-09** | Review, delivery block                  | Address not verified. Our branch will call if there's a question.                                                              |

… (the rest is in the original file)

## Checkout\_2.0\_wireframes\_v6.pdf

[Open the file](inputs/Checkout_2.0_wireframes_v6.pdf) · PDF, 22 KB

```
--- page 1 of 4 ---
Desktop, 1024 px and up: Delivery and Payment
Checkout 2.0 wireframes v6   J. Yang   Nov 4, 2026   1/4
Orange tags are spec requirement numbers. Order shown is sample data.
Step 1. Delivery
HARROWGATE PIPE & SUPPLY
1 Delivery
2 Payment
3 Review
4 Confirmation
Delivery
CO-01
CO-02
Branch pickup
014 Aramingo Ave. Ready today before 3:00 pm
CO-04
204417 Ball valve
In stock
118230 Circulator pump
In stock
Change branch
CO-03
Harrowgate truck
$25.00. Free at $500.00 or more
CO-05
Ship by carrier
Rates show after you enter the ship-to address
CO-09
Ship-to address (truck or carrier only)
CO-06
Company or recipient
Street address
Suite/unit
City
State
ZIP code
Contact phone
PO number (optional)
CO-11
Continue to payment
Order summary
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Merchandise
$487.50
Branch pickup
$0.00
Tax
At payment
Total
$487.50
CO-27
stays in view
Step 2. Payment
HARROWGATE PIPE & SUPPLY
1 Delivery
2 Payment
3 Review
4 Confirmation
Payment
On account, Net 30
Available credit $25,000.00
CO-13
Card
Visa, Mastercard, American Express, Discover
CO-12
Corvane hosted fields (iframe)
CO-14
Card number
Expiry (MM/YY)
Security code
Continue to review
Back to delivery
Dialog: address suggestion (opens over step 1)
CO-07
Did you mean this address?
You typed: 1822 Frankfrd Ave, Philadelphia, PA 19125
Suggested: 1822 Frankford Ave, Philadelphia, PA 19125
Use suggested
Keep what I typed
Order summary
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Merchandise
$487.50
Branch pickup
$0.00
Tax
$39.00
Total
$526.50
CO-27
stays in view

--- page 2 of 4 ---
Desktop, 1024 px and up: Review and Confirmation
Checkout 2.0 wireframes v6   J. Yang   Nov 4, 2026   2/4
Orange tags are spec requirement numbers. Order shown is sample data.
Step 3. Review
HARROWGATE PIPE & SUPPLY
1 Delivery
2 Payment
3 Review
4 Confirmation
Review your order
CO-18
Alert area: stock changed, tax not available,
address not verified
CO-20
CO-21
Delivery
Edit
Branch pickup, 014 Aramingo Ave
Ready today
Payment
Edit
On account, Net 30
PO number: 26-1147/B
Lines
Edit
2 lines, 12 pieces
Second email for confirmation (optional)
CO-25
Mobile number for texts (pickup only, optional)
CO-26
Place order
CO-22
disabled with spinner after first press
Order summary
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Merchandise
$487.50
Branch pickup
$0.00
Tax
$39.00
Total
$526.50
CO-19
Step 4. Confirmation
HARROWGATE PIPE & SUPPLY
1 Delivery
2 Payment
3 Review
4 Confirmation
Thank you. Your order is in.
Order number
S-8841207
CO-24
or, if the ERP has not answered:
CO-23
Order received. We'll email your order number shortly.
Your reference is WR-204518.
Pick up at
014 Aramingo Ave, Philadelphia, PA 19134
215-555-0114
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Print
Order history
CO-30
Order summary
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Merchandise
$487.50
Branch pickup
$0.00
Tax
$39.00
Total
$526.50

--- page 3 of 4 ---
Phone, 320 to 599 px
Checkout 2.0 wireframes v6   J. Yang   Nov 4, 2026   3/4
Orange tags are spec requirement numbers. Order shown is sample data.
Delivery, 393 px
HARROWGATE PIPE & SUPPLY
1 Delivery
2
3
4
Delivery
CO-01
CO-02
Branch pickup
014 Aramingo Ave. Ready today
CO-04
204417 Ball valve
In stock
118230 Circulator pump
In stock
Change branch
CO-03
Harrowgate truck
$25.00. Free at $500.00 or more
CO-05
Ship by carrier
Rates show after you enter the ship-to address
CO-09
Ship-to address
Company or recipient
Street address
Suite/unit
City
State
ZIP code
CO-29
Contact phone
PO number and Continue follow
Total $487.50
Show details
CO-27
fixed to bottom
Payment, 393 px
HARROWGATE PIPE & SUPPLY
1
2 Payment 3
4
Payment
On account, Net 30
Available credit $25,000.00
CO-13
Card
Visa, Mastercard, American Express, Discover
CO-12
Corvane hosted fields (iframe)
CO-14
Card number
Expiry (MM/YY)
Security code
Continue to review
Back to delivery
Total $526.50
Show details
CO-27
fixed to bottom
Review, 393 px
HARROWGATE PIPE & SUPPLY
1
2
3 Review
4
Review your order
Delivery
Edit
Branch pickup, 014 Aramingo Ave
Payment
Edit
On account, PO 26-1147/B
Lines
Edit
2 lines, 12 pieces
Second email (optional)
Mobile number for texts (optional)
Place order
CO-22
Total $526.50
Show details
CO-27
fixed to bottom
Confirmation, 393 px
HARROWGATE PIPE & SUPPLY
1
2
3
4
Thank you.
Your order is in.
S-8841207
CO-24
Pick up at
014 Aramingo Ave
215-555-0114
Print
Order history

--- page 4 of 4 ---
Branch counter tablet, 1180 by 820 landscape, counter mode
Checkout 2.0 wireframes v6   J. Yang   Nov 4, 2026   4/4
Orange tags are spec requirement numbers. Order shown is sample data.
Associate and customer
HARROWGATE PIPE & SUPPLY
CO-32
Start a counter order
Associate ID
Customer account number
Start order
CO-34
44 px minimum
CO-33
Screen returns here after 5 minutes idle
Payment, counter mode
HARROWGATE PIPE & SUPPLY
1 Delivery
2 Payment
3 Review
4 Confirmation
Payment
On account, Net 30
Available credit $25,000.00
CO-13
Take card at terminal
Run the card, then press Continue
CO-32
Continue to review
Order summary
204417  Ball valve 1/2 in.
Qty 10
$118.50
118230  Circulator pump
Qty 2
$369.00
Merchandise
$487.50
Branch pickup
$0.00
Tax
$39.00
Total
$526.50
Associate 7781 for account 104-2207
Tablet, 600 to 1023 px (customer iPad in portrait)
Delivery, 820 px
HARROWGATE PIPE & SUPPLY
Order summary
$487.50   Show
1 Delivery
2 Payment
3 Review
4 Confirmation
Delivery
Branch pickup
Harrowgate truck
Ship by carrier
Continue to payment
CO-27
Collapsed panel above the step. Content centered, 640 px maximum.
```

## DC-07\_browser\_device\_support\_policy.docx

[Open the file](inputs/DC-07_browser_device_support_policy.docx) · Word document, 38 KB

DC-07, revision 4. Effective March 16, 2026. Owner: Winona Wells, manager, web design.

#### 1. How tiers are set

Tiers are reset for each release from the last three full calendar months of GA4. A combination is device category, operating system and browser. Add up its rows across screen resolutions and divide its Checkouts by total Checkouts.

| **Tier**   | **Share of checkouts** | **What we test**                                                                  |
|------------|------------------------|-----------------------------------------------------------------------------------|
| **Tier 1** | 5.0% or more           | Full set, on the current version                                                  |
| **Tier 2** | 1.0% up to 5.0%        | Core set, on the current version                                                  |
| **Tier 3** | Under 1.0%             | Not scheduled. List them in the plan. Fix reported defects if they block an order |

#### 2. Additions to the tiers

- Branch counter tablets are always Tier 1. Branch traffic is filtered out of GA4, so they never show in the share. Test them on a real counter tablet in counter mode.

- Every Tier 1 phone combination also gets the Core set on the previous major version of its operating system. Contractors keep phones a long time.

- Desktop browsers update themselves, so previous versions are not scheduled.

#### 3. Full set and Core set

The Full set is every case that applies to the combination. The Core set is the smallest group of cases that does all of the following:

- takes an order from start to confirmation by each delivery method

- pays by each payment method

- shows at least one failure from each outside system that the release gives its own handling

- checks the layout at the size being tested

Mark a case "does not apply" where the device cannot do it, such as rotation on a desktop or Corvane card fields in counter mode. Give the reason once in the case.

#### 4. Where to test

- Tier 1 phones and tablets: real devices from the lab. Other combinations can use the lab or BrowserStack.

- Use the most common screen resolution for the combination, or the closest the lab has.

- Every breakpoint in the spec is covered by at least one scheduled combination. The 320 px check is done on a desktop browser by narrowing the window or zooming to 400%.

#### 5. Accessibility cases

Target is WCAG 2.2 AA. Screen reader cases run on two pairs only: NVDA with Chrome on Windows, and VoiceOver with Safari on iPhone. Keyboard and zoom cases run on every Tier 1 desktop combination. They are part of the Full set.

#### 6. Two test cycles

Cycle 1 runs the Full set on Tier 1 and the Core set everywhere else. Cycle 2, on the release candidate, retests fixed defects and runs the Core set on every scheduled combination. On release morning, run a short check on the live site using Core steps that need no stub, and stop before Place order.

## R26.3\_test\_plan\_Quick\_Order.xlsx

[Open the file](inputs/R26.3_test_plan_Quick_Order.xlsx) · Excel workbook, 19 KB

**Sheet: Summary**

| R26.3 test plan: Quick Order Pad |   |
|---|---|
| Harrowgate Pipe &amp; Supply, digital commerce |   |
| Item | Detail |
| Release | R26.3, live Tue Sep 15, 2026, 5:30 am |
| Prepared by | Alejandra Bishop, Aug 27, 2026 |
| Reviewed by | Winona Wells, Aug 28, 2026 |
| What is tested | Quick Order Pad, customer web and counter mode, against spec v1.1 (QO-01 to QO-12) |
| What is not | Cart, checkout, sign-in, ERP screens |
| Coverage | 13 combinations. Share of checkouts from GA4, May to July 2026, tiers per DC-07 rev. 4. Tier 1 and Tier 2 together are 98.2% of checkouts |
| Cases | 16 cases, 6 of them Core |
| Runs | Cycle 1: 113. Cycle 2: 77, plus retests |
| Cycle 1 | Mon Aug 31 to Thu Sep 3, build 1 |
| Cycle 2 | Wed Sep 9 and Thu Sep 10, release candidate |
| Start when | Build is on staging, stubs answer, test accounts sign in, lab devices charged and on the listed versions |
| Done when | All scheduled runs have a result, no open severity 1 or 2 defects, severity 3 defects have an owner and a date |
| Severity | 1: cannot order. 2: wrong price, quantity or data, or no way round. 3: works with a way round. 4: cosmetic |
| Defects | Log in the tracker with case ID, combination ID, build, steps and a screenshot. Put the defect number in the run sheet |
| Not scheduled | Tier 3: Chrome on Android tablet, Safari in-app, Chrome OS, Firefox and Edge on Mac, Opera, Android WebView, Linux, Edge on iPhone, Firefox on Android |

**Sheet: Coverage**

| Browser and device coverage |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Device type | System | Browser | Share of checkouts | Tier | Set | Device | Screen |
| A1 | Desktop | Windows 11 | Chrome | 28.1% | Tier 1 | Full | LAB-01 | 1920x1080 |
| A2 | Desktop | Windows 11 | Edge | 20.4% | Tier 1 | Full | LAB-02 | 1920x1080 |
| A3 | Phone | iOS 26 | Safari | 18.6% | Tier 1 | Full | LAB-04 | 393x852 |
| A4 | Phone | Android 17 | Chrome | 13.9% | Tier 1 | Full | LAB-07 | 412x915 |
| A5 | Tablet, counter mode | iPadOS 26 | Safari | Always | Tier 1 | Full | LAB-10 | 1180x820 |
| B1 | Phone | iOS 18 | Safari | Previous OS | Tier 1 | Core | BrowserStack, iPhone 15 | 393x852 |
| B2 | Phone | Android 16 | Chrome | Previous OS | Tier 1 | Core | LAB-08 | 360x780 |
| C1 | Desktop | macOS 26 | Chrome | 4.7% | Tier 2 | Core | LAB-03 | 1440x900 |
| C2 | Desktop | macOS 26 | Safari | 3.8% | Tier 2 | Core | LAB-03 | 1440x900 |
| C3 | Phone | Android 16 | Samsung Internet | 3.1% | Tier 2 | Core | LAB-08 | 360x780 |
| C4 | Desktop | Windows 11 | Firefox | 2.1% | Tier 2 | Core | LAB-01 | 1920x1080 |
| C5 | Phone | iOS 26 | Chrome | 2.0% | Tier 2 | Core | LAB-04 | 393x852 |
| C6 | Tablet | iPadOS 26 | Safari | 1.5% | Tier 2 | Core | LAB-11 | 820x1180 |

**Sheet: Cases**

| Test cases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Case | Title | Requirement | Stub scenario | Set | Runs on | Test data | Steps | Expected result |
| QO-T01 | Add one line by SKU | QO-01, QO-03 | STK-01 | Core | All | Account 104-2207. SKU 204417, qty 10 | 1. Sign in and open Quick Order.<br>2. Type 204417 in the first SKU box and press Tab or Next.<br>3. Type 10 in Qty. | Description "Ball valve 1/2 in., lead-free brass" and \$11.85 fill in. Line total is \$118.50. Stock reads "In stock". |
| QO-T02 | Add ten lines | QO-01, QO-02 | STK-01 | Full | All | Account 104-2207. SKU 204417 and 650025, five lines each, qty 1 | 1. Open Quick Order.<br>2. Fill the first five lines, then press "Add 5 lines".<br>3. Fill the next five. | Five blank lines are added below without moving the page. All ten show a price. Subtotal is \$371.75. |
| QO-T03 | SKU not found | QO-04 | STK-01 | Core | All | Account 104-2207. SKU 999999 | 1. Type 999999 in a SKU box and leave the field. | Box turns red. Message under it: "We can't find that SKU. Check the number or search by name." Other lines are not changed. |
| QO-T04 | Search by name | QO-05 | STK-01 | Full | All | Account 104-2207. "ball valve" | 1. Type ball valve in a SKU box.<br>2. Pick the first result. | Up to eight results show after three letters. Picking one fills SKU, description and price. |
| QO-T05 | Part of the quantity in stock | QO-06 | STK-02 | Core | All | Account 104-2207, branch 014. SKU 118230, qty 6 | 1. Enter the SKU and quantity. | Stock reads "2 of 6 today" with a "See other branches" link. |
| QO-T06 | Not in stock at home branch | QO-06 | STK-03 | Full | All | Account 104-2207, branch 014. SKU 507702, qty 1 | 1. Enter the SKU and quantity.<br>2. Press "See other branches". | Stock reads "Not at this branch". Panel lists 022 Norristown first with 4 on hand. |
| QO-T07 | Upload a CSV | QO-07 | STK-01 | Core | All but A5: file upload is off in counter mode | Account 104-2207. File quick\_order\_12\_lines.csv | 1. Press "Upload list".<br>2. Choose the file. | Twelve lines load in file order. "12 lines added" shows above the table and is gone after 5 seconds. |
| QO-T08 | Upload a CSV with bad rows | QO-07, QO-04 | STK-01 | Full | All but A5: file upload is off in counter mode | Account 104-2207. File quick\_order\_errors.csv (rows 3 and 8 bad) | 1. Press "Upload list".<br>2. Choose the file. | Ten good lines load. Rows 3 and 8 are listed with "SKU not found" and "Quantity must be a whole number". |
| QO-T09 | Quantity limits | QO-08 | STK-01 | Full | All | Account 104-2207. SKU 204417. Qty 0, 1, 9999, 10000, 2.5 | 1. Enter each quantity in turn and leave the field. | 1 and 9999 are accepted. 0, 10000 and 2.5 show "Enter a whole number from 1 to 9999." |
| QO-T10 | Remove and undo | QO-09 | STK-01 | Full | All | Account 104-2207. Three lines from QO-T02 | 1. Press the remove icon on line 2.<br>2. Press "Undo" within 5 seconds. | Line 2 goes and the subtotal drops. Undo puts it back in the same place with the same quantity. |
| QO-T11 | Add all to cart | QO-10 | STK-01, STK-02 | Core | All | Account 104-2207. SKU 204417 qty 10, SKU 118230 qty 2 | 1. Enter both lines.<br>2. Press "Add all to cart".<br>3. Open the cart. | Cart has both lines. Merchandise is \$487.50. Quick Order is empty when you go back. |
| QO-T12 | Turn the device | QO-11 | STK-01 | Full | Phones and tablets. Not A5: fixed stand | Account 104-2207. Three lines | 1. Enter three lines in portrait.<br>2. Turn to landscape and back. | All entries stay. The line being edited is still on screen. |
| QO-T13 | Keyboard only | QO-12 | STK-01 | Full | Tier 1 desktops (A1, A2) | Account 104-2207. Two lines | 1. Unplug or ignore the mouse.<br>2. Add two lines, remove one, undo, and add to cart using Tab, Shift+Tab, Enter, Space and arrow keys. | Every control is reached in reading order. Focus ring is always visible. After remove, focus goes to Undo. |
| QO-T14 | Screen reader | QO-12 | STK-01 | Full | A1 with NVDA, A3 with VoiceOver | Account 104-2207. SKU 204417 and 999999 | 1. Turn on the screen reader.<br>2. Add the good SKU, then the bad one. | Each box is read with its label and line number. Description and stock are announced when they arrive. The error is announced and read again with the field. |
| QO-T15 | Layout | QO-11 | STK-01 | Core | All | Account 104-2207. Three lines | 1. Open Quick Order at the screen size listed in Coverage.<br>2. Scroll to the end.<br>3. On A1 only, narrow the window to 320 px. | Under 600 px each line is a card. From 600 px it is a table. No sideways scrolling. "Add all to cart" stays in view. |
| QO-T16 | Counter mode customer switch | QO-10 | STK-01 | Full | A5 only: counter mode | Associate 7781. Accounts 104-2207 and 900-0412 | 1. Start an order for 104-2207 and add one line.<br>2. Press "Change customer" and enter 900-0412. | "Clear these lines?" shows. Yes clears the table and loads the new account. No keeps the first customer. |

**Sheet: Run C1**

| Run sheet, cycle 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P pass, F fail with defect number. Gray: not scheduled or does not apply |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Title | A1 | A2 | A3 | A4 | A5 | B1 | B2 | C1 | C2 | C3 | C4 | C5 | C6 |
| QO-T01 | Add one line by SKU | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T02 | Add ten lines | P | P | P | P | P |   |   |   |   |   |   |   |   |
| QO-T03 | SKU not found | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T04 | Search by name | P | P | P | P | P |   |   |   |   |   |   |   |   |
| QO-T05 | Part of the quantity in stock | P | P | F QO-D03 | P | P | P | P | P | P | P | P | P | P |
| QO-T06 | Not in stock at home branch | P | P | P | P | P |   |   |   |   |   |   |   |   |
| QO-T07 | Upload a CSV | P | P | P | F QO-D04 |   | P | F QO-D04 | P | P | P | P | P | P |
| QO-T08 | Upload a CSV with bad rows | P | P | P | P |   |   |   |   |   |   |   |   |   |
| QO-T09 | Quantity limits | P | P | P | P | P |   |   |   |   |   |   |   |   |
| QO-T10 | Remove and undo | P | P | F QO-D05 | P | P |   |   |   |   |   |   |   |   |
| QO-T11 | Add all to cart | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T12 | Turn the device |   |   | F QO-D06 | P |   |   |   |   |   |   |   |   |   |
| QO-T13 | Keyboard only | F QO-D01 | F QO-D01 |   |   |   |   |   |   |   |   |   |   |   |
| QO-T14 | Screen reader | F QO-D02 |   | F QO-D02 |   |   |   |   |   |   |   |   |   |   |
| QO-T15 | Layout | P | P | P | P | F QO-D08 | P | P | P | P | F QO-D07 | P | P | P |
| QO-T16 | Counter mode customer switch |   |   |   |   | P |   |   |   |   |   |   |   |   |

**Sheet: Run C2**

| Run sheet, cycle 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P pass, F fail with defect number. Gray: not scheduled or does not apply |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Title | A1 | A2 | A3 | A4 | A5 | B1 | B2 | C1 | C2 | C3 | C4 | C5 | C6 |
| QO-T01 | Add one line by SKU | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T03 | SKU not found | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T05 | Part of the quantity in stock | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T07 | Upload a CSV | P | P | P | P |   | P | P | P | P | P | P | P | P |
| QO-T11 | Add all to cart | P | P | P | P | P | P | P | P | P | P | P | P | P |
| QO-T15 | Layout | P | P | P | P | P | P | P | P | P | P | P | P | P |

**Sheet: Schedule**

| Schedule by day and tester |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Estimates: desktop 7 min a run, phone and tablet 8 min, set-up 20 min per combination |   |   |   |   |   |   |   |   |
| Cycle | Date | Tester | Combination | Device | Cases | Runs | Est. hours | Notes |
| 1 | 2026-08-31 | Josiah Stewart | A1 | LAB-01 | T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T13, T15 | 13 | 1.9 | T14 by Ruben |
| 1 | 2026-08-31 | Josiah Stewart | A2 | LAB-02 | all scheduled | 13 | 1.9 |   |
| 1 | 2026-08-31 | Jose Yang | A3 | LAB-04 | T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T15 | 13 | 2.1 | T14 by Ruben |
| 1 | 2026-09-01 | Josiah Stewart | A4 | LAB-07 | all scheduled | 13 | 2.1 |   |
| 1 | 2026-09-01 | Josiah Stewart | C4 | LAB-01 | all scheduled | 6 | 1 |   |
| 1 | 2026-09-01 | Ruben Hughes | A1 | LAB-01 | T14 | 1 | 0.5 | NVDA |
| 1 | 2026-09-01 | Ruben Hughes | A3 | LAB-04 | T14 | 1 | 0.5 | VoiceOver |
| 1 | 2026-09-01 | Willie Burke | A5 | LAB-10 | all scheduled | 11 | 1.8 | Training counter |
| 1 | 2026-09-02 | Josiah Stewart | B1 | BrowserStack, iPhone 15 | all scheduled | 6 | 1.1 |   |
| 1 | 2026-09-02 | Josiah Stewart | B2 | LAB-08 | all scheduled | 6 | 1.1 |   |
| 1 | 2026-09-02 | Jose Yang | C1 | LAB-03 | all scheduled | 6 | 1 |   |
| 1 | 2026-09-02 | Jose Yang | C2 | LAB-03 | all scheduled | 6 | 1 |   |
| 1 | 2026-09-03 | Josiah Stewart | C3 | LAB-08 | all scheduled | 6 | 1.1 |   |
| 1 | 2026-09-03 | Josiah Stewart | C5 | LAB-04 | all scheduled | 6 | 1.1 |   |
| 1 | 2026-09-03 | Jose Yang | C6 | LAB-11 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-09 | Josiah Stewart | A1 | LAB-01 | all scheduled | 6 | 1 |   |
| 2 | 2026-09-09 | Josiah Stewart | A2 | LAB-02 | all scheduled | 6 | 1 |   |
| 2 | 2026-09-09 | Josiah Stewart | A4 | LAB-07 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-09 | Josiah Stewart | C4 | LAB-01 | all scheduled | 6 | 1 |   |
| 2 | 2026-09-09 | Jose Yang | A3 | LAB-04 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-09 | Jose Yang | C5 | LAB-04 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-09 | Willie Burke | A5 | LAB-10 | all scheduled | 5 | 1 |   |
| 2 | 2026-09-09 | Ruben Hughes | A1 | LAB-01 | Retest D01 | 1 | 0.2 |   |
| 2 | 2026-09-09 | Ruben Hughes | A1 | LAB-01 | Retest D02 | 1 | 0.2 |   |
| 2 | 2026-09-10 | Josiah Stewart | B1 | BrowserStack, iPhone 15 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-10 | Josiah Stewart | B2 | LAB-08 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-10 | Josiah Stewart | C3 | LAB-08 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-10 | Jose Yang | C1 | LAB-03 | all scheduled | 6 | 1 |   |
| 2 | 2026-09-10 | Jose Yang | C2 | LAB-03 | all scheduled | 6 | 1 |   |
| 2 | 2026-09-10 | Ruben Hughes | C6 | LAB-11 | all scheduled | 6 | 1.1 |   |
| 2 | 2026-09-10 | Josiah Stewart | A3, A4, A5 | LAB-04, LAB-07, LAB-10 | Retest D03 to D08 | 6 | 1.2 | Willie ran D08 |
| Live | 2026-09-15 | Josiah Stewart | A1, A4 | LAB-01, LAB-07 | T01, T11, T15 | 6 | 0.8 | 6:00 am. Live site, cart only |
| Live | 2026-09-15 | Jose Yang | A3 | LAB-04 | T01, T11, T15 | 3 | 0.4 | 6:00 am |

**Sheet: Traceability**

| Requirements and stub scenarios to cases |   |   |
|---|---|---|
| Type | ID | Cases |
| Requirement | QO-01 | QO-T01, QO-T02 |
| Requirement | QO-02 | QO-T02 |
| Requirement | QO-03 | QO-T01 |
| Requirement | QO-04 | QO-T03, QO-T08 |
| Requirement | QO-05 | QO-T04 |
| Requirement | QO-06 | QO-T05, QO-T06 |
| Requirement | QO-07 | QO-T07, QO-T08 |
| Requirement | QO-08 | QO-T09 |
| Requirement | QO-09 | QO-T10 |
| Requirement | QO-10 | QO-T11, QO-T16 |
| Requirement | QO-11 | QO-T12, QO-T15 |
| Requirement | QO-12 | QO-T13, QO-T14 |
| Stub scenario | STK-01 | QO-T01, QO-T02, QO-T03, QO-T04, QO-T07, QO-T08, QO-T09, QO-T10, QO-T11, QO-T12, QO-T13, QO-T14, QO-T15, QO-T16 |
| Stub scenario | STK-02 | QO-T05, QO-T11 |
| Stub scenario | STK-03 | QO-T06 |

**Sheet: Actuals**

| Actual times and notes |   |   |   |
|---|---|---|---|
| Filled in Sep 18, 2026 by Josiah Stewart. Times include logging the result. |   |   |   |
| Device type | Runs, both cycles | Minutes | Minutes per run |
| Desktop | 75 | 450 | 6 |
| Phone | 87 | 696 | 8 |
| Tablet | 28 | 252 | 9 |
| Set-up, per combination per cycle | 26 | 520 | 20 |
| Retest of a fixed defect, any device | 8 | 96 | 12 |
| Defects logged: 8 (QO-D01 to QO-D08). All closed before release. |   |   |   |
| Tablets took longer than planned because the counter is in use. Plan 9 minutes a run. |   |   |   |
| Sep 17, after release: the ERP stock lookup was slow for about 40 minutes and Quick Order showed blank lines. Our stubs only had normal answers, so no case covered it. Fixed in R26.3.1. |   |   |   |

## R26.4\_release\_calendar.xlsx

[Open the file](inputs/R26.4_release_calendar.xlsx) · Excel workbook, 7 KB

**Sheet: Dates**

| R26.4 release calendar |   |   |
|---|---|---|
| Joan Espinoza, updated Nov 5, 2026 |   |   |
| Date | What | Who |
| 2026-11-05 | Spec v1.3 signed off | Joan Espinoza |
| 2026-11-12 | Test plan to Winona, end of day | Alejandra Bishop |
| 2026-11-13 | Test plan review, 10:00 am | Winona Wells, Joan Espinoza |
| 2026-11-13 | Build 1 and stubs on staging, 5:00 pm | Brian Sorensen, Dwight Owens |
| 2026-11-16 | Cycle 1 starts | Testers |
| 2026-11-20 | Cycle 1 ends | Testers |
| 2026-11-23 | Defect review, 9:30 am. Fixes through Wed Nov 25 | Brian Sorensen |
| 2026-11-25 | Release candidate on staging, 5:00 pm | Brian Sorensen |
| 2026-11-26 | Thanksgiving. Office closed Thu and Fri |   |
| 2026-11-30 | Cycle 2 starts | Testers |
| 2026-12-02 | Cycle 2 ends | Testers |
| 2026-12-03 | Go or no-go, 2:00 pm | Joan Espinoza |
| 2026-12-08 | Release, 5:30 am. Live site check 6:00 to 7:00 am, before branches open | Brian Sorensen, testers |

**Sheet: Tester hours**

| Hours each tester can give |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Agreed with their managers. Hours include set-up, running cases and logging results. |   |   |   |   |   |   |   |   |   |   |   |
| Tester | Role | Mon Nov 16 | Tue Nov 17 | Wed Nov 18 | Thu Nov 19 | Fri Nov 20 | Mon Nov 30 | Tue Dec 1 | Wed Dec 2 | Tue Dec 8 | Notes |
| Josiah Stewart | QA analyst | 6 | 6 | 6 | 6 | 4 | 6 | 6 | 6 | 1 |   |
| Jose Yang | UX designer | 3 | 3 | 0 | 3 | 3 | 3 | 3 | 3 | 1 | At a vendor workshop Wed Nov 18 |
| Ruben Hughes | Content and accessibility specialist | 2 | 4 | 4 | 2 | 0 | 2 | 2 | 2 | 0 | Our only NVDA and VoiceOver user |
| Alejandra Bishop | Web designer | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |   |
| Willie Burke | Branch trainer, 014 Aramingo Ave | 0 | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 1 | LAB-10 only |

## device\_lab\_inventory\_2026-11.xlsx

[Open the file](inputs/device_lab_inventory_2026-11.xlsx) · Excel workbook, 7 KB

**Sheet: Devices**

| Device lab inventory |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HQ, 4th floor, cabinet B unless noted. Checked Nov 2, 2026 by Jose Yang. Screen size is in CSS px. |   |   |   |   |   |   |
| Tag | Device | System | Browsers installed | Screen | Status | Notes |
| LAB-01 | Dell Latitude 5440 with 24 in. monitor | Windows 11 | Chrome, Edge, Firefox | 1920x1080 | OK | NVDA installed |
| LAB-02 | Dell OptiPlex 7010 with 24 in. monitor | Windows 11 | Chrome, Edge, Firefox | 1920x1080 | OK |   |
| LAB-03 | MacBook Air 13 in. (M1) | macOS 27 | Safari, Chrome | 1440x900 | OK | Booked to photo team Mon Nov 16 and Tue Nov 17. Free from Wed Nov 18 |
| LAB-04 | iPhone 15 | iOS 27 | Safari, Chrome | 393x852 | OK | VoiceOver shortcut set to side button |
| LAB-05 | iPhone 14 | iOS 26 | Safari, Chrome | 390x844 | OK | Held on iOS 26. Do not update |
| LAB-06 | iPhone SE (3rd gen) | iOS 26 | Safari | 375x667 | OK | Smallest iPhone we have |
| LAB-07 | Google Pixel 8 | Android 17 | Chrome | 412x915 | OK |   |
| LAB-08 | Samsung Galaxy S23 | Android 16 | Chrome, Samsung Internet | 360x780 | OK | Held on Android 16. Do not update |
| LAB-09 | Samsung Galaxy A14 | Android 14 | Chrome, Samsung Internet |   | Retired | Battery swelling, Aug 2026. Awaiting recycling |
| LAB-10 | iPad (10th gen), counter profile | iPadOS 26 | Safari, counter mode | 1180x820 | OK | Kept at the training counter, 014 Aramingo Ave. Willie Burke has the key. Fixed landscape stand |
| LAB-11 | iPad Air 11 in. | iPadOS 27 | Safari | 820x1180 | OK | Customer mode |
| LAB-12 | Lenovo ThinkPad T480 | Windows 10 | Edge | 1366x768 | Not for web testing | Kept for the old ERP client |

**Sheet: Cloud**

| Cloud testing |   |
|---|---|
| Item | Detail |
| Service | BrowserStack Live, team plan |
| Sessions at once | 2 |
| What it has | Current and previous desktop browsers on Windows and macOS. Real iPhones, iPads, Pixels and Galaxys |
| Reaching staging | Local tunnel runs on LAB-02 and is always on. Testers sign in with SSO |
| Limits | No screen readers. Card fields and mailbox work normally |

## ga4\_tech\_checkouts\_2026-08\_to\_2026-10.csv

[Open the file](inputs/ga4_tech_checkouts_2026-08_to_2026-10.csv) · CSV table, 3 KB

| # ---------------------------------------- |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Harrowgate Pipe &amp; Supply - harrowgatesupply.com (GA4) |   |   |   |   |   |   |
| # Tech by checkout - Free form |   |   |   |   |   |   |
| # 20260801-20261031 |   |   |   |   |   |   |
| # Filters: Internal traffic (HQ and branch networks) excluded |   |   |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |   |   |
| Device category | Operating system | Browser | Screen resolution | Sessions | Checkouts | Ecommerce purchases |
| Grand total |   |   |   | 347863 | 39528 | 26021 |
| desktop | Windows | Chrome | 1920x1080 | 37030 | 4919 | 3505 |
| mobile | iOS | Safari | 393x852 | 28459 | 2691 | 1594 |
| desktop | Windows | Edge | 1920x1080 | 24528 | 4222 | 3105 |
| mobile | Android | Chrome | 412x915 | 23238 | 1938 | 1063 |
| mobile | iOS | Safari | 390x844 | 20937 | 1995 | 1189 |
| desktop | Windows | Chrome | 1536x864 | 16236 | 2234 | 1636 |
| mobile | Android | Chrome | 360x800 | 14823 | 1232 | 694 |
| mobile | iOS | Safari | 430x932 | 10935 | 1023 | 573 |
| desktop | Windows | Edge | 1536x864 | 10644 | 1811 | 1294 |
| mobile | iOS | Safari | 402x874 | 10287 | 908 | 529 |
| desktop | Windows | Chrome | 1366x768 | 9964 | 1292 | 945 |
| mobile | Android | Chrome | 384x832 | 9421 | 778 | 452 |
| mobile | Android | Chrome | 360x780 | 7241 | 656 | 363 |
| desktop | Windows | Chrome | 2560x1440 | 6828 | 962 | 695 |
| desktop | Macintosh | Chrome | 1440x900 | 6768 | 791 | 548 |
| desktop | Windows | Chrome | 1280x720 | 5503 | 748 | 549 |
| mobile | Android | Samsung Internet | 360x780 | 5473 | 454 | 250 |
| desktop | Windows | Edge | 1366x768 | 5429 | 890 | 664 |
| mobile | iOS | Safari | 375x667 | 4960 | 445 | 251 |
| desktop | Macintosh | Safari | 1440x900 | 4731 | 533 | 352 |
| mobile | iOS | Safari | 414x896 | 4429 | 422 | 236 |
| mobile | Android | Chrome | 412x892 | 4303 | 359 | 198 |
| mobile | Android | Samsung Internet | 384x832 | 4157 | 354 | 187 |
| desktop | Macintosh | Chrome | 1512x982 | 3945 | 495 | 330 |
| desktop | Windows | Edge | 2560x1440 | 3866 | 649 | 497 |
| desktop | Macintosh | Chrome | 1470x956 | 3669 | 432 | 293 |
| desktop | Windows | Chrome | 1600x900 | 3661 | 473 | 333 |
| mobile | Android | Samsung Internet | 412x915 | 3556 | 281 | 156 |
| mobile | iOS | Chrome | 393x852 | 3424 | 322 | 191 |
| desktop | Windows | Firefox | 1920x1080 | 3339 | 429 | 288 |
| desktop | Macintosh | Safari | 1470x956 | 3308 | 376 | 251 |
| mobile | iOS | Chrome | 390x844 | 3248 | 280 | 157 |
| mobile | iOS | Chrome | 430x932 | 2980 | 259 | 146 |
| tablet | iOS | Safari | 820x1180 | 2721 | 277 | 173 |
| desktop | Macintosh | Safari | 1512x982 | 2663 | 309 | 204 |
| desktop | Macintosh | Chrome | 1728x1117 | 2656 | 323 | 231 |
| desktop | Windows | Edge | 1280x720 | 2442 | 410 | 314 |
| mobile | Android | Chrome | 393x873 | 2347 | 203 | 115 |
| desktop | Macintosh | Safari | 1728x1117 | 2150 | 250 | 168 |
| mobile | iOS | Safari (in-app) | 393x852 | 2127 | 108 | 42 |
| desktop | Macintosh | Chrome | 1920x1080 | 1907 | 234 | 163 |
| tablet | iOS | Safari | 810x1080 | 1888 | 198 | 121 |
| mobile | iOS | Safari (in-app) | 390x844 | 1664 | 88 | 35 |
| desktop | Windows | Edge | 1680x1050 | 1652 | 275 | 209 |
| tablet | Android | Chrome | 800x1280 | 1622 | 151 | 78 |
| mobile | Android | Android Webview | 412x915 | 1564 | 66 | 21 |
| desktop | Windows | Firefox | 1536x864 | 1347 | 173 | 123 |
| tablet | iOS | Safari | 834x1194 | 1204 | 129 | 84 |
| desktop | Windows | Firefox | 1366x768 | 1020 | 130 | 94 |
| desktop | Chrome OS | Chrome | 1366x768 | 1017 | 118 | 73 |
| tablet | Android | Chrome | 753x1205 | 954 | 92 | 51 |
| desktop | Macintosh | Firefox | 1440x900 | 729 | 84 | 55 |

… (7 more rows in the original file)

## staging\_stub\_catalogue\_R26.4.xlsx

[Open the file](inputs/staging_stub_catalogue_R26.4.xlsx) · Excel workbook, 13 KB

**Sheet: Scenarios**

| Staging stub catalogue, R26.4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Owner: Dwight Owens, integrations. Updated Nov 5, 2026. On staging from Fri Nov 13, 5:00 pm. Base URL https://staging.harrowgatesupply.com |   |   |   |   |   |
| Scenario | Outside system | Type | Trigger | What the stub returns | Answers in |
| STK-01 | ERP stock | Normal | SKU 204417, any quantity up to 100, any branch | 200. on\_hand 142 at every branch | 0.3 s |
| STK-02 | ERP stock | Alternate | SKU 118230, quantity 6, branch 014 | 200. on\_hand 2, balance\_due 2026-12-04 | 0.3 s |
| STK-03 | ERP stock | Alternate | SKU 507702, quantity 1, branch 014 | 200. on\_hand 0; nearest branch with stock 022 Norristown, on\_hand 4 | 0.3 s |
| STK-04 | ERP stock | Alternate | SKU 441106, quantity 5, branch 014 | First call (Delivery) on\_hand 40. Second call (Place order) on\_hand 3, balance\_due 2026-12-04. Resets when the cart is emptied | 0.3 s |
| ACC-01 | ERP account | Normal | Account 104-2207 | 200. terms NET30, credit\_available 25000.00 | 0.4 s |
| ACC-02 | ERP account | Alternate | Account 104-3318 | 200. terms NET30, credit\_available 150.00 | 0.4 s |
| ACC-03 | ERP account | Alternate | Account 104-5126 | 200. terms NET30, credit\_hold true | 0.4 s |
| ACC-04 | ERP account | Alternate | Account 900-0412 | 200. terms none | 0.4 s |
| ORD-01 | ERP order entry | Normal | Any PO number not listed here, or none | 201. order\_no S-88xxxxx | 1.5 s |
| ORD-02 | ERP order entry | Failure | PO number STUB-ORDTMO | No answer, connection held 60 s. The queue job then posts the order and order\_no goes out by email | 60 s |
| ORD-03 | ERP order entry | Alternate | Second submit with a web reference already used | 200. Returns the first order\_no, duplicate true. Submit count shows in the stub log | 0.5 s |
| ADR-01 | Address service | Normal | Any address not listed here. Use 2600 E Huntingdon St, Philadelphia, PA 19125 | 200. status verified | 0.6 s |
| ADR-02 | Address service | Alternate | 1822 Frankfrd Ave, Philadelphia, PA 19125 | 200. status corrected: 1822 Frankford Ave, Philadelphia, PA 19125 | 0.6 s |
| ADR-03 | Address service | Alternate | 1500 Walnut St, Philadelphia, PA 19102, Suite/unit blank | 200. status missing\_secondary. Returns verified once any unit is entered | 0.6 s |
| ADR-04 | Address service | Alternate | Lot 14 Meadow Run Dr, Collegeville, PA 19426 | 200. status not\_found | 0.6 s |
| ADR-05 | Address service | Failure | 503 Stub St, Philadelphia, PA 19134 | 503 Service Unavailable | 0.2 s |
| FRT-01 | Carrier rates | Normal | Ship by carrier, 150 lb or less, any ZIP not listed here | 200. Ground 14.20, Two day 31.75, Next day 58.10 | 1.2 s |
| FRT-02 | Carrier rates | Alternate | Ship by carrier, over 150 lb, any ZIP not listed here | 200. LTL 138.00, liftgate 65.00 | 1.8 s |
| FRT-03 | Carrier rates | Failure | Ship-to ZIP 16748. Use 40 Mill St, Shinglehouse, PA 16748 | 200. Empty rates list | 1.2 s |
| FRT-04 | Carrier rates | Failure | Ship-to ZIP 21853. Use 11790 Somerset Ave, Princess Anne, MD 21853 | Answers after 12 s with the FRT-01 rates | 12 s |
| TAX-01 | Tax service | Normal | Ship-to ZIP starting 191, or branch 014 | 200. rate 0.08 | 0.5 s |
| TAX-02 | Tax service | Alternate | Ship-to ZIP starting 08, or branch 031 | 200. rate 0.06625 | 0.5 s |
| TAX-03 | Tax service | Alternate | Ship-to ZIP starting 197, 198 or 199, or branch 047 | 200. rate 0 | 0.5 s |
| TAX-04 | Tax service | Alternate | Account 104-7745, any address | 200. exempt true, amount 0.00 | 0.5 s |
| TAX-05 | Tax service | Failure | Ship-to ZIP 18015. Use 77 W 4th St, Bethlehem, PA 18015 | 503 Service Unavailable | 0.2 s |
| PAY-01 | Corvane card payments | Normal | Card 4012 8800 0011 1107 | Token, then approved | 1.5 s |
| PAY-02 | Corvane card payments | Failure | Card 4012 8800 0011 1206 | Token, then declined: do\_not\_honor | 1.5 s |
| PAY-03 | Corvane card payments | Failure | Card 4012 8800 0011 1305 | Token, then declined: insufficient\_funds | 1.5 s |
| PAY-04 | Corvane card payments | Failure | Card 4012 8800 0011 1404 | Token, then declined: cvv\_mismatch | 1.5 s |
| PAY-05 | Corvane card payments | Failure | Card 4012 8800 0011 1503 | Token, then declined: expired\_card (issuer side, so use any future expiry) | 1.5 s |
| PAY-06 | Corvane card payments | Failure | Card 4012 8800 0011 1602 | Token, then no answer to authorization, connection held 45 s | 45 s |
| PAY-07 | Corvane card payments | Failure | Staging switch ?stub=pay-noload on the Payment step | Hosted fields script is blocked | n/a |
| MSG-01 | Email and text messages | Normal | Any email address | Accepted. Message lands in the staging mailbox | under 1 min |
| MSG-02 | Email and text messages | Alternate | Mobile 267-555-0118 | Accepted. Text lands in the staging mailbox, Texts tab | under 1 min |
| MSG-03 | Email and text messages | Failure | Mobile 267-555-0199 | 422. invalid\_destination | 0.4 s |

**Sheet: Accounts**

| Test accounts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Passwords are in the team vault under "Staging R26.4". Home branch for all: 014 Aramingo Ave. Saved ship-to for all: 2600 E Huntingdon St, Philadelphia, PA 19125. |   |   |   |   |   |   |   |
| Account | Business name | Terms | Available credit | PO required | Tax exempt | Scenario | Sign-in email |
| 104-2207 | Fenwick Mechanical LLC | Net 30 | 25000 | No | No | ACC-01 | test2207@harrowgatesupply.com |
| 104-3318 | R. Delgado Plumbing | Net 30 | 150 | No | No | ACC-02 | test3318@harrowgatesupply.com |
| 104-5126 | Northern Liberties Heating | Net 30, on hold |   | No | No | ACC-03 | test5126@harrowgatesupply.com |
| 900-0412 | Cash: T. Brennan | None |   | No | No | ACC-04 | test0412@harrowgatesupply.com |
| 104-6690 | Penrose Facilities Group | Net 30 | 25000 | Yes | No | as ACC-01 | test6690@harrowgatesupply.com |
| 104-7745 | St. Casimir Parish School | Net 30 | 25000 | No | Yes | as ACC-01, TAX-04 | test7745@harrowgatesupply.com |
| Counter mode: associate ID 7781 works with any account above. |   |   |   |   |   |   |   |

**Sheet: Items**

| Test items |   |   |   |   |
|---|---|---|---|---|
| Use these SKUs only. Others are not stubbed. |   |   |   |   |
| SKU | Description | Unit price | Weight, lb | Stock scenario |
| 204417 | Ball valve 1/2 in., lead-free brass | 11.85 | 0.6 | STK-01 |
| 118230 | Circulator pump, 1/25 hp, cast iron | 184.5 | 9 | STK-02 |
| 507702 | Gas water heater, 50 gal, atmospheric vent | 742 | 158 | STK-03 |
| 441106 | PEX-A tubing 1/2 in., 300 ft coil | 129 | 18 | STK-04 |
| 650025 | Thermostat, 1H/1C, programmable | 62.5 | 0.8 | as STK-01 |

**Sheet: Branches**

| Test branches |   |   |   |   |
|---|---|---|---|---|
| Branch | Name | Address | Phone | Tax rate |
| 014 | Aramingo Ave | 3400 Aramingo Ave, Philadelphia, PA 19134 | 215-555-0114 | 0.08 |
| 022 | Norristown | 815 E Main St, Norristown, PA 19401 | 610-555-0122 | 0.06 |
| 031 | Cherry Hill | 1990 Route 70 E, Cherry Hill, NJ 08003 | 856-555-0131 | 0.0663 |
| 047 | Wilmington | 700 S Market St, Wilmington, DE 19801 | 302-555-0147 | 0 |

**Sheet: Switches and notes**

| Staging switches and notes |   |
|---|---|
| Item | How it works |
| Branch clock | Add ?asof=2026-11-18T14:59 to the Delivery URL. The stub uses that time in place of now. Holidays loaded: Nov 26 and Dec 25, 2026. |
| Short idle timer | Add ?idle=fast. Customer warning at 60 seconds and sign-out at 90 seconds (live: 28 and 30 minutes). Counter reset at 30 seconds (live: 5 minutes). |
| Block card fields | Add ?stub=pay-noload on the Payment step (PAY-07). |
| Staging mailbox | https://mail.staging.harrowgatesupply.com. Emails and texts from staging land here, never at real addresses. Put a run ID in the second email to find yours. |
| Stub log | https://stubs.staging.harrowgatesupply.com/log. Shows each call with time, web reference and scenario. Use it to count order submits. |
| Two scenarios at once | Triggers combine. Example: account 104-2207 with ZIP 18015 gives ACC-01 and TAX-05. |
| Other tax ZIPs | Any ZIP not listed under TAX returns 6%. The stub applies the rate to merchandise only. |
| Stock at other branches | 118230, 507702 and 441106 return 4 on hand at branch 022 and 0 at 031 and 047. |
| Truck and carrier stock | Ships from the distribution center. Always available on staging, so stock lines show for pickup only. |
| Cards | Any future expiry and any 3-digit security code. All six numbers read as Visa. |
| Counter mode on staging | On by tablet profile. LAB-10 already points to staging. |
