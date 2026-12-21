# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Parts\_store\_specification.docx

[Open the file](output/Parts_store_specification.docx) · Word document, 90 KB

Maitland Roe Equipment, for Salmon River Digital

| **To**        | Jonathan Padilla, Technical Lead, Salmon River Digital                                                     |
|---------------|------------------------------------------------------------------------------------------------------------|
| **From**      | Charlotte Aguilar, Maitland Roe Equipment                                                                  |
| **Status**    | Draft of 20 May 2026 for checking by Folake Cole (Parts), Henry Smith (Finance) and Sophia Stallworth (IT) |
| **Timetable** | To Salmon River by 22 May 2026 · fixed price by 5 June 2026 · store opens Tuesday 15 September 2026        |

This document says what the parts store must do: finding a part, the product page, prices, cart, checkout, payment and security. Please price every Must as one fixed sum and each Should on its own line. Later items are not in this quote, but nothing you build should block them.

Nothing in the open list (section 12) should hold up your price. Each open item says what to build if the answer is late.

Contents

[**How to read this document 2**](#how-to-read-this-document)

[**1. Scope 2**](#scope)

[**2. Finding a part and the product page 4**](#finding-a-part-and-the-product-page)

> [2.1 Search and browse 4](#search-and-browse)
>
> [2.2 Product page 5](#product-page)
>
> [2.3 Search engines and structured data 6](#search-engines-and-structured-data)
>
> [2.4 Google product feed 7](#google-product-feed)

[**3. Prices 8**](#prices)

> [3.1 Order of calculation, list price to total 9](#order-of-calculation-list-price-to-total)

[**4. Cart and checkout 9**](#cart-and-checkout)

> [4.1 Cart 9](#cart)
>
> [4.2 Checkout 10](#checkout)
>
> [4.3 Fields 11](#fields)
>
> [4.4 Guest and account 12](#guest-and-account)

[**5. Shipping and pickup 13**](#shipping-and-pickup)

> [5.1 Shipping 13](#shipping)
>
> [5.2 Pickup 14](#pickup)

[**6. Sales tax and the farm exemption 15**](#sales-tax-and-the-farm-exemption)

> [6.1 Sales tax 15](#sales-tax)
>
> [6.2 Farm exemption, New York 16](#farm-exemption-new-york)

[**7. Payment, orders and messages 17**](#payment-orders-and-messages)

> [7.1 Payment 17](#payment)
>
> [7.2 Orders and statuses 18](#orders-and-statuses)
>
> [7.3 Link with the DMS 19](#link-with-the-dms)

[**8. Wording 19**](#wording)

> [8.1 On the screen 19](#on-the-screen)
>
> [8.2 Emails 22](#emails)
>
> [8.3 Text messages (Should) 23](#text-messages-should)

[**9. Analytics 24**](#analytics)

[**10. Security, privacy, accessibility and speed 25**](#security-privacy-accessibility-and-speed)

> [10.1 Card data and the checkout page 25](#card-data-and-the-checkout-page)
>
> [10.2 Accounts, staff access and customer data 26](#accounts-staff-access-and-customer-data)
>
> [10.3 Privacy 27](#privacy)
>
> [10.4 Accessibility and devices 27](#accessibility-and-devices)
>
> [10.5 Speed and uptime 27](#speed-and-uptime)

[**11. Worked examples 28**](#worked-examples)

[**12. Open items 37**](#open-items)

[**Appendix A. Search terms that must work 38**](#appendix-a.-search-terms-that-must-work)

[**Appendix B. Words that mean the same 40**](#appendix-b.-words-that-mean-the-same)

#### How to read this document

- **ID.** Every behavior has its own number. Quote it in your price and in test reports.

- **Priority.** Must = working on launch day. Should = priced separately. Later = not in this quote; design with it in mind.

- **Check.** How both teams agree the item is done. Where a check names a part, use the 11 May 2026 item list and stock.

- **From.** Where the rule comes from (key below). “Set here” means the company had no rule, so this document chose one.

- **Wording.** M, E and TX numbers are the exact words customers see, all in section 8. Text in {braces} is filled in by the store.

| **From**     | **Source**                                                                                                 |
|--------------|------------------------------------------------------------------------------------------------------------|
| **PP §**     | Parts policy PP-31 revision 2, Online parts sales: commercial rules (Folake Cole), with the section number |
| **Tax**      | Sales tax on online parts orders, memo of 7 May 2026 (Henry Smith)                                         |
| **IT**       | Sophia Stallworth’s email of 12 May 2026                                                                   |
| **UX**       | Prototype sessions, 5 and 6 May 2026 (Emily Mensah)                                                        |
| **SR**       | Jonathan Padilla’s email of 8 May 2026                                                                     |
| **Mtg**      | Parts store catch-up, 13 May 2026 (Ann Novak)                                                              |
| **Data**     | Launch item list of 11 May 2026, or the April 2026 site search export                                      |
| **Set here** | No company rule. Chosen in this document.                                                                  |

| **Word**                          | **What it means here**                                                                                                  |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| **Web price**                     | Our selling price for one unit, after the category discount and the MAP floor                                           |
| **MAP**                           | The lowest price the manufacturer lets us advertise                                                                     |
| **Merchandise**                   | The prices charged for the parts. No core charges, battery payments, shipping or tax.                                   |
| **Core charge**                   | Refundable deposit on a remanufactured part, returned when the old part comes back                                      |
| **Battery payment**               | New York return payment of \$5.00 on each lead-acid battery                                                             |
| **DC**                            | The Watertown distribution center. Everything that ships, ships from here.                                              |
| **Ship class**                    | P parcel, O oversize, H aerosol, F freight, C counter pickup only                                                       |
| **Farm part**                     | An item marked Farm Elig = Y on the item list                                                                           |
| **Business day**                  | Monday to Friday, except the holidays in SHP-15. All times are New York time.                                           |
| **{branch}, {phone} in messages** | The branch the customer chose. If none, the branch nearest the ZIP code they gave. If neither, Watertown, 315-555-0120. |

#### 1. Scope

| **In the launch**                                                         | **Not in the launch**                                               |
|---------------------------------------------------------------------------|---------------------------------------------------------------------|
| 152 parts on the launch item list                                         | The rest of the catalog                                             |
| Delivery in New York, Vermont and Pennsylvania; pickup at all 16 branches | Other states                                                        |
| Guest checkout, with accounts for people who want or need one             | Maitland Roe charge accounts and customer-specific prices           |
| Card, Apple Pay and Google Pay                                            | Saved cards, promo codes, gift cards                                |
| One delivery method and one address or branch for each order              | Splitting an order between shipping and pickup, or between branches |
| Part number and word search                                               | Parts diagrams and look-up by machine serial number                 |
| New York farm exemption (Form ST-125)                                     | Vermont and Pennsylvania farm exemptions online                     |

[TABLE]

Later: not in this quote

| **ID**     | **Priority** | **Requirement**                                                    | **What to allow for**                                                    | **From** |
|------------|--------------|--------------------------------------------------------------------|--------------------------------------------------------------------------|----------|
| **LTR-01** | **Later**    | Maitland Roe charge accounts and prices for one customer.          | Payment types and prices can be added without rebuilding checkout.       | PP §1    |
| **LTR-02** | **Later**    | One order split between shipping and pickup, or between branches.  | Each order line can hold its own source.                                 | PP §1    |
| **LTR-03** | **Later**    | Parts diagrams and look-up by machine serial number.               | A part can be linked to many machines.                                   | PP §1    |
| **LTR-04** | **Later**    | Vermont and Pennsylvania farm exemptions.                          | Certificate type and state are data, not fixed in code.                  | PP §1    |
| **LTR-05** | **Later**    | Other states and the rest of the catalog.                          | Zones, rates and categories are settings.                                | PP §1    |
| **LTR-06** | **Later**    | Promo codes and gift cards.                                        | The order calculation has a place for an order discount.                 | PP §1    |
| **LTR-07** | **Later**    | Parts with a core charge and pickup-only parts in Google listings. | The feed rule in FED-01 is a setting.                                    | PP §7    |
| **LTR-08** | **Later**    | Apple Pay and Google Pay buttons on the product page and cart.     | Delivery limits and farm questions can be asked before the wallet opens. | Set here |

#### 2. Finding a part and the product page

##### 2.1 Search and browse

In April 2026, 2,394 of 4,739 site searches found nothing. Customers typed a part number we do sell in 1,550 of those: 1,167 with a space or hyphen out of place, 370 using a number that has since been replaced, and 13 with the brand letters left off. The rest were plain words (469) or questions about the store (375). Appendix A lists all 83 failed terms with the result each must give.

[TABLE]

##### 2.2 Product page

[TABLE]

##### 2.3 Search engines and structured data

[TABLE]

| **Structured data field**               | **Value**                                                                                |
|-----------------------------------------|------------------------------------------------------------------------------------------|
| **name · sku · mpn · brand**            | Web Title · Part No. · Part No. · Brand                                                  |
| **gtin12**                              | GTIN from the item list. Left out when blank.                                            |
| **image · description**                 | The part’s photos · the product description                                              |
| **offers: price · priceCurrency · url** | Web price for one unit · USD · the permanent address                                     |
| **offers: availability**                | InStock when at least one can ship (DC stock less 2 is 1 or more). Otherwise OutOfStock. |
| **offers: itemCondition**               | NewCondition                                                                             |
| **BreadcrumbList**                      | Home, category, part                                                                     |

##### 2.4 Google product feed

[TABLE]

| **Feed field**                      | **Value**                                                                                                                                     |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **id · mpn · title · brand**        | Part No. · Part No. · Web Title · Brand                                                                                                       |
| **gtin**                            | GTIN, or left out when blank                                                                                                                  |
| **description · link · image_link** | Product description · permanent address · main photo                                                                                          |
| **price**                           | Web price for one unit, before tax, such as “11.66 USD”                                                                                       |
| **availability**                    | in_stock when at least one can ship, otherwise out_of_stock. Branch stock does not count.                                                     |
| **condition**                       | new                                                                                                                                           |
| **product_type**                    | Our category name, such as “Filters”                                                                                                          |
| **shipping_weight**                 | Packed weight, such as “0.7 lb”                                                                                                               |
| **shipping_label**                  | parcel, oversize, aerosol or freight, from the ship class. Marketing uses it with the weight to enter the section 5 rates in Merchant Center. |
| **return_policy_label**             | faulty_only for categories ELE and LUB, otherwise standard                                                                                    |

#### 3. Prices

| **Cat** | **Category**                 | **Web discount** | **Cat** | **Category**              | **Web discount** |
|---------|------------------------------|------------------|---------|---------------------------|------------------|
| FLT     | Filters                      | 10%              | BAT     | Batteries                 | None             |
| BLT     | Belts                        | 8%               | LUB     | Oils, fluids and aerosols | 5%               |
| WRP     | Wear parts, blades and glass | 5%               | TIR     | Tires and wheels          | 5%               |
| HYD     | Hydraulics and linkage       | 5%               | LGP     | Lawn and garden parts     | 8%               |
| ELE     | Electrical                   | None             | TOY     | Toys and models           | 10%              |
| RMN     | Remanufactured               | None             |         |                           |                  |

[TABLE]

##### 3.1 Order of calculation, list price to total

| **Step** | **What to do**                                                                                                                                                                                                                                        | **Example**                                                       |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| 1        | Web price = list price × (1 − category discount). Round to the cent.                                                                                                                                                                                  | T03, NV239682: 27.45 × 0.90 = 24.705, so 24.71                    |
| 2        | If that is below MAP, use MAP. This is the web price.                                                                                                                                                                                                 | 24.71 is above MAP 24.16: stays 24.71                             |
| 3        | If the line quantity is at or above the case quantity: web price × 0.95. Round to the cent.                                                                                                                                                           | 12 units: 24.71 × 0.95 = 23.4745, so 23.47                        |
| 4        | If that is below MAP, use MAP. This is the price charged for each unit.                                                                                                                                                                               | Below MAP: 24.16                                                  |
| 5        | Line total = price charged × quantity.                                                                                                                                                                                                                | 24.16 × 12 = 289.92                                               |
| 6        | **Merchandise** = sum of the line totals.                                                                                                                                                                                                             | 289.92 + 237.00 = 526.92                                          |
| 7        | **Core charges** = core charge × quantity, each line. **Battery payments** = \$5.00 × each battery.                                                                                                                                                   | T02: one core, 45.00. T08: two batteries, 10.00                   |
| 8        | **Shipping** from section 5: freight charge, or Ground or Express by total weight. Make Ground free if merchandise is \$150.00 or more. Then add \$18.00 for each oversize piece. Freight takes no oversize charge and is never free. Pickup is 0.00. | T06: Ground 39.95 is free at 278.50, plus 18.00 oversize = 18.00  |
| 9        | **Taxable amount** = line totals and core charges of every line that is not farm exempt. If there is at least one such line, add all of the shipping. Never add battery payments.                                                                     | T05: toy 17.96 + shipping 18.95 = 36.91. Knives 55.81 are exempt. |
| 10       | **Tax** = taxable amount × the rate, once for the whole order. Round to the cent, half a cent up.                                                                                                                                                     | T05: 36.91 × 8% = 2.9528, so 2.95                                 |
| 11       | **Total** = merchandise + core charges + battery payments + shipping + tax.                                                                                                                                                                           | T05: 73.77 + 0 + 0 + 18.95 + 2.95 = 95.67                         |

#### 4. Cart and checkout

##### 4.1 Cart

[TABLE]

##### 4.2 Checkout

Checkout has two steps. **Delivery** asks, in this order: email; ship or pick up; address or branch; delivery method; phone; farm exemption. **Review and Pay** shows the whole order, then billing address and payment.

[TABLE]

##### 4.3 Fields

| **Field**                         | **Required** | **What it accepts**                                                                                                                                                                                         | **Error wording**                                                                                  |
|-----------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| **Delivery step**                 |              |                                                                                                                                                                                                             |                                                                                                    |
| Email                             | Yes          | One address, up to 254 characters                                                                                                                                                                           | Enter an email address like name@example.com.                                                      |
| Ship or Pick up                   | Yes          | One choice                                                                                                                                                                                                  | Choose shipping or pickup.                                                                         |
| First name, last name             | Yes          | 1 to 40 characters each                                                                                                                                                                                     | Enter your first name. / Enter your last name.                                                     |
| Farm or company                   | No           | Up to 60 characters                                                                                                                                                                                         | Use 60 characters or fewer.                                                                        |
| Street address (ship)             | Yes          | 3 to 60 characters, no PO box                                                                                                                                                                               | Enter your street address. For a PO box: M-20                                                      |
| Apartment or unit (ship)          | No           | Up to 40 characters                                                                                                                                                                                         | Use 40 characters or fewer.                                                                        |
| City (ship)                       | Yes          | 2 to 40 characters                                                                                                                                                                                          | Enter your city.                                                                                   |
| State (ship)                      | Yes          | New York, Vermont or Pennsylvania from a list, with “Another state” as the last choice                                                                                                                      | Choose your state. For “Another state”: M-21                                                       |
| ZIP code (ship)                   | Yes          | 5 digits, or 5 + 4. Must be in the state chosen. Number pad.                                                                                                                                                | Enter a 5-digit ZIP code. If it doesn’t match the state: M-22                                      |
| Branch (pickup)                   | Yes          | One branch that can supply the order                                                                                                                                                                        | Choose a branch.                                                                                   |
| Who will collect it (pickup)      | Yes          | “Me” (already chosen) or “Someone else”, then a name of 2 to 80 characters                                                                                                                                  | Enter the name of the person collecting the order.                                                 |
| Phone                             | Yes          | 10-digit US number. Spaces, dots, dashes, brackets and +1 are accepted and removed. Number pad. Help text: “We call only if there’s a problem with your order.” For freight, add “and to arrange delivery”. | Enter a 10-digit phone number, like 315-555-0120.                                                  |
| Unloading (freight)               | Yes          | One choice: Loading dock, Forklift, Both, or Neither                                                                                                                                                        | Tell us how you can unload a pallet.                                                               |
| Text me about this order          | No           | Tick box, not ticked. Shown only if ORD-10 is bought.                                                                                                                                                       |                                                                                                    |
| ST-125 file (signed in, New York) | No           | PDF, JPG or PNG, up to 10 MB                                                                                                                                                                                | M-35 or M-36                                                                                       |
| Farm use                          | No           | Tick box, not ticked. If it stays empty, the order is taxed.                                                                                                                                                |                                                                                                    |
| **Review and Pay**                |              |                                                                                                                                                                                                             |                                                                                                    |
| Billing name and address          | Yes          | Same limits as above. Any US state, PO boxes allowed.                                                                                                                                                       | Same as above                                                                                      |
| Card number                       | Yes          | Visa, Mastercard, American Express or Discover. Braintree field, number pad.                                                                                                                                | Check the card number.                                                                             |
| Expiry date                       | Yes          | MM/YY, this month or later. Braintree field.                                                                                                                                                                | Check the expiry date.                                                                             |
| Security code                     | Yes          | 3 digits, or 4 for American Express. Braintree field.                                                                                                                                                       | Check the security code. It’s 3 digits on the back, or 4 on the front of an American Express card. |
| **Elsewhere**                     |              |                                                                                                                                                                                                             |                                                                                                    |
| Quantity                          | Yes          | Whole number, 1 to 999, within the stock limit in section 4.1                                                                                                                                               | Enter a whole number of 1 or more.                                                                 |
| Password                          | Yes          | 12 to 128 characters, any kind                                                                                                                                                                              | Use 12 characters or more.                                                                         |
| Search box                        |              | Up to 100 characters                                                                                                                                                                                        |                                                                                                    |

##### 4.4 Guest and account

|                             | **Guest**                             | **Account**                                     |
|-----------------------------|---------------------------------------|-------------------------------------------------|
| **To check out**            | Email only, no password               | Sign in with email and password                 |
| **Name and address**        | Typed each time                       | Saved addresses offered; a new one can be typed |
| **New York farm exemption** | Never. Guest orders are always taxed. | Yes, with an approved ST-125                    |
| **Orders**                  | Looked up with order number and email | Listed in the account                           |
| **Cancel online**           | Yes, until picking starts             | Yes, until picking starts                       |
| **Cart kept**               | 30 days on the same device            | Until the customer empties it, on any device    |
| **Saved cards**             | No                                    | No                                              |

| **ID**     | **Priority** | **Requirement**                                                                                                                                         | **Pass/fail check**                                           | **From** |
|------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|----------|
| **ACT-01** | **Must**     | An account needs first name, last name, email, phone and password. Farm or company name is optional.                                                    | Account made with those five fields.                          | Set here |
| **ACT-02** | **Must**     | The account shows orders with their status, saved addresses, and the ST-125 with its status: In review, Approved, or Turned down with the reason.       | T11 customer sees “In review”.                                | Tax      |
| **ACT-03** | **Must**     | Password reset is by a link that works once, for one hour. The store never says whether an email address has an account, at sign-in, reset or checkout. | Reset for a known and an unknown address gives the same M-50. | Set here |

#### 5. Shipping and pickup

##### 5.1 Shipping

Shipping rates

[TABLE]

Which shipping options show. Work down the list and stop at the first line that fits.

|     | **If the order…**                            | **Ship shows**                     | **Cost**                                                       | **Message** |
|-----|----------------------------------------------|------------------------------------|----------------------------------------------------------------|-------------|
| 1   | has a class C part, or a part with no weight | Off. Pickup only.                  |                                                                | M-12        |
| 2   | weighs over 500 lb                           | Off. Pickup, or phone for a quote. |                                                                | M-13        |
| 3   | has a class F part, or weighs over 150 lb    | Freight only                       | Flat \$145.00 or \$195.00. No oversize charge, never free.     | M-19        |
| 4   | has a class O part                           | Ground. Express off.               | Ground rate (free from \$150.00) + \$18.00 each oversize piece | M-16, M-18  |
| 5   | has a class H part                           | Ground. Express off.               | Ground rate (free from \$150.00)                               | M-15        |
| 6   | weighs over 20 lb                            | Ground. Express off.               | Ground rate (free from \$150.00)                               | M-17        |
| 7   | is anything else                             | Ground and Express                 | Ground rate (free from \$150.00). Express rate, never free.    |             |

[TABLE]

##### 5.2 Pickup

Ready times

| **Where the parts come from** | **Order placed**                  | **Ready**                                                             |
|-------------------------------|-----------------------------------|-----------------------------------------------------------------------|
| Every line from the branch    | By 3:00:00 pm on a business day   | By 5:00 pm the same day                                               |
| Every line from the branch    | Later, or on a weekend or holiday | 10:00 am the next business day                                        |
| Any line from the DC          | By 2:00:00 pm on a business day   | Noon on the 2nd business day after the order                          |
| Any line from the DC          | Later on a business day           | Noon on the 3rd business day after the order                          |
| Any line from the DC          | On a weekend or holiday           | Same as an order placed late on the last business day before (SHP-15) |

[TABLE]

#### 6. Sales tax and the farm exemption

##### 6.1 Sales tax

[TABLE]

##### 6.2 Farm exemption, New York

In the prototype, “Tax exempt?” was a tick box, and people ticked it for the wrong reasons. It is replaced by a short panel on the Delivery step that says what is needed and what happens next.

[TABLE]

#### 7. Payment, orders and messages

##### 7.1 Payment

[TABLE]

##### 7.2 Orders and statuses

| **Status**                      | **Set by**                                 | **Payment**      | **Message to customer**                                    | **Cancel online?** |
|---------------------------------|--------------------------------------------|------------------|------------------------------------------------------------|--------------------|
| **Received**                    | Store, when the order is placed            | Authorized       | E-01 or E-02                                               | Yes                |
| **Waiting for release**         | Store, total over \$2,500.00               | Authorized       | E-01 or E-02 with E-03 added                               | Yes                |
| **Released (goes to Received)** | Parts manager                              | Authorized       | E-04                                                       | Yes                |
| **Picking**                     | DC or branch staff                         | Authorized       | None                                                       | No                 |
| **Shipped**                     | DC staff, with carrier and tracking number | Charged          | E-06                                                       | No                 |
| **Ready for pickup**            | Branch staff                               | Charged          | E-07, and TX-1 if bought. Day 5: E-08, and TX-2 if bought. | No                 |
| **Picked up**                   | Branch staff                               | Charged          | E-10                                                       | No                 |
| **Not collected**               | Store, after day 10                        | Refunded in full | E-09                                                       | No                 |
| **Canceled**                    | Customer, a parts manager, or the store    | Released         | E-11, or E-12 if the authorization ran out                 |                    |

[TABLE]

##### 7.3 Link with the DMS

[TABLE]

#### 8. Wording

Use these words as written. Part titles, money and dates are filled in by the store. Phone numbers can be tapped to call. Field errors are in section 4.3.

##### 8.1 On the screen

Finding a part and the product page

| **ID**   | **When it shows**                                                | **Words**                                                                                                                                                                       |
|----------|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **M-01** | Search finds nothing                                             | We couldn’t find “{search}”. Check the number on the part, or try one or two words, like “oil filter”. Need a hand? Call {branch} Parts at {phone}.                             |
| **M-02** | No part matches every word, so model words were dropped          | We don’t have a part listed for exactly “{search}”. These are the closest. Check the fit before you order, or call {branch} Parts at {phone} with your model and serial number. |
| **M-03** | Spelling was corrected                                           | Showing results for “{corrected}”.                                                                                                                                              |
| **M-04** | An old part number was searched, and on the new part’s page      | {old number} has been replaced by {part number}. This is the part we sell now.                                                                                                  |
| **M-05** | Product page, nothing available to ship                          | Not available to ship right now. Call {branch} Parts at {phone} and we’ll help you find one.                                                                                    |
| **M-06** | Product page, neither the chosen branch nor the DC can supply it | Not available for pickup at {branch} right now. See other branches below, or call {branch} Parts at {phone}.                                                                    |

… (the rest is in the original file)
