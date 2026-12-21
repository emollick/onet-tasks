# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHK-388\_showroom\_pickup\_spec\_2026-03-17.docx

[Open the file](inputs/CHK-388_showroom_pickup_spec_2026-03-17.docx) · Word document, 107 KB

| **Owner**     | **Build**   | **Sprint**                    | **Points** | **Status**     |
|---------------|-------------|-------------------------------|------------|----------------|
| Samantha Ryan | Otis Torres | Sprint 7, March 23 to April 3 | 8          | Ready to build |

#### 1. Summary

Customers near a showroom can choose free pickup on the Shipping method step, on mobile and desktop. In February 14% of people who left at that step told the exit survey they would pick up instead. We expect pickup to keep about 60 to 75 mobile orders a month that now stop there. This assumes one in seven of February's 1,290 exits would consider pickup and a third to two fifths of them finish.

#### 2. What changes

| **Where**          | **Today**              | **New**                                                                 |
|--------------------|------------------------|-------------------------------------------------------------------------|
| Shipping method    | Delivery options only  | Pickup is the last option. Choosing it opens the two nearest showrooms. |
| Review             | Shows delivery address | Shows showroom address and ready time                                   |
| Confirmation email | Delivery text          | Pickup text, what to bring                                              |

#### 3. Mockup

(picture)

Shipping method, pickup chosen, 390 px wide.

#### 4. Copy

| **Where**    | **Text**                            | **Shown when**                          |
|--------------|-------------------------------------|-----------------------------------------|
| Option label | Showroom Pickup – choose a showroom | Always                                  |
| Price        | FREE                                | Always                                  |
| Ready time   | Ready today after 2 pm              | In stock there, ordered before noon     |
| Ready time   | Ready tomorrow after 10 am          | In stock there, ordered after noon      |
| Ready time   | Ready in 3 to 5 business days       | Not in stock there                      |
| Link         | See all showrooms                   | Always                                  |
| Error        | Choose a showroom to pick up from.  | Continue tapped with no showroom chosen |

#### 5. Fields

| **Field**                   | **Today** | **New**            | **Required** | **Rule**                                 |
|-----------------------------|-----------|--------------------|--------------|------------------------------------------|
| M01 Shipping Method         | Shown     | Add value "Pickup" | Yes          | Ground stays the default                 |
| M03 Showroom                |           | New, radio list    | With pickup  | Two nearest by ZIP, then all 19 by state |
| M02 Requested Delivery Date | Shown     | Hide               | No           | Hidden when pickup is chosen             |

#### 6. Rules

- Pickup is offered for every cart, freight items included.

- Freight charges come off the total when pickup is chosen and go back on if it is changed.

- If the stock check does not answer in 4 seconds, show "We will email you when it is ready" in place of the ready time.

- Sales tax uses the showroom address.

#### 7. Acceptance criteria

| **No.** | **Given**                             | **When**           | **Then**                                                     |
|---------|---------------------------------------|--------------------|--------------------------------------------------------------|
| 1       | A cart shipping to 98057              | The step opens     | Renton and Seattle SoDo are the two showrooms listed         |
| 2       | A freight cart with \$194.00 shipping | Pickup is chosen   | Shipping shows \$0.00 and the total drops by \$194.00        |
| 3       | Pickup is chosen, no showroom picked  | Continue is tapped | The error shows under the list and the page does not move on |
| 4       | The stock service is down             | Pickup is chosen   | The fallback text shows and the order can still be placed    |
| 5       | Any phone 360 px wide                 | The step opens     | No text is cut off and nothing scrolls sideways              |

#### 8. Not in this release

- Choosing pickup from the cart or product page

- Text message when ready

- Curbside pickup

## WEB-DR-07\_checkout\_data\_requirements\_v3.2.docx

[Open the file](inputs/WEB-DR-07_checkout_data_requirements_v3.2.docx) · Word document, 41 KB

WEB-DR-07, version 3.2, effective May 18, 2026. What freight, tax, credit, legal and customer care need from a web order, and what they do not. Field IDs match the form analytics export.

#### 1. Fields

| **Field**          | **Label**                         | **Who needs it or when**                          | **Notes**                                                                                             |
|--------------------|-----------------------------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| L01, A06           | Email                             | Every order                                       | Order confirmation and tracking go here.                                                              |
| L02, A07           | Password                          | Accounts only                                     |                                                                                                       |
| A08                | Confirm Password                  | Nobody                                            | A show/hide control is fine instead.                                                                  |
| A01, A02           | First and last name (account)     | Accounts only                                     | Can be taken from the order.                                                                          |
| A03                | Business Name (account)           | Permit and terms accounts                         | Must match the permit. Other accounts can be in a person's name.                                      |
| A04                | Business Type                     | Marketing                                         | Used to sort email lists. Can be asked after the order.                                               |
| A05                | Phone (account)                   | Nobody                                            | The order phone is used.                                                                              |
| A09                | How did you hear about us?        | Nobody                                            | Report stopped in 2024.                                                                               |
| A10                | Marketing opt-in                  | Marketing                                         | Must start unticked. Never a condition of ordering.                                                   |
| S01, S02           | First and last name               | Every delivery                                    | Stored separately. Please do not combine.                                                             |
| S03                | Company                           | Freight to a business address                     | Prints on the delivery receipt. Parcel and residential orders can leave it blank.                     |
| S04, S06, S07, S08 | Address line 1, city, state, ZIP  | Every delivery                                    | No PO boxes on freight.                                                                               |
| S05                | Address Line 2                    | Optional, every delivery                          | Suite or unit. Keep it visible or one tap away.                                                       |
| S09                | Phone                             | Freight deliveries                                | Carrier calls to book the appointment. Parcel does not need it, but the driver can use it if given.   |
| S10                | Ext.                              | Nobody                                            | Carriers cannot dial an extension. Can go in delivery instructions.                                   |
| S11                | Fax                               | Nobody                                            | Fax line shut off October 2023.                                                                       |
| S12, S13           | Delivery contact name and phone   | Freight, only if someone else will meet the truck | Otherwise we use S01, S02 and S09. Never needed for parcel.                                           |
| S14                | Address Type                      | Freight                                           | Business or residence. Sets the residential charge. Parcel carrier works it out itself.               |
| S15, S16           | Loading dock, liftgate            | Freight                                           | See section 2.                                                                                        |
| S17                | Limited access                    | Freight                                           | See section 2.                                                                                        |
| S18                | Receiving Hours                   | Freight, helpful but not required                 | Carrier confirms the time by phone.                                                                   |
| S19                | Delivery Instructions             | Optional, every delivery                          | 60 characters.                                                                                        |
| S20, S21           | Resale tick box and permit number | Permit orders                                     | See section 4. Number is required once the box is ticked.                                             |
| M01                | Shipping Method                   | Every order                                       | Ground is the default for parcel, LTL Freight for freight.                                            |
| M02                | Requested Delivery Date           | Nobody                                            | Not sent to any carrier.                                                                              |
| P01                | Payment Type                      | Accounts with approved terms                      | Everyone else can only pay by card.                                                                   |
| P02, P04, P05, P06 | Card number, expiration, CVV      | Card orders                                       | Expiration can be one MM/YY field.                                                                    |
| P03                | Name on Card                      | Nobody                                            | Not sent to the processor.                                                                            |
| P07                | PO Number                         | Terms orders                                      | Required for terms. Optional for card, some customers want it on the invoice.                         |
| P08                | Job Name / Reference              | Nobody                                            | Left over from the contract sales form.                                                               |
| P09 to P16         | Billing name, company, address    | Card orders                                       | Full billing address must be on the order. Same as shipping is fine. Company and line 2 can be blank. |
| P17                | Billing Phone                     | Nobody                                            |                                                                                                       |
| R01                | Freight inspection statement      | Freight deliveries                                | See section 5.                                                                                        |
| R02                | Agree to Terms of Sale            | Every order                                       | See section 5.                                                                                        |

#### 2. Freight deliveries (Timothy Carr)

One item marked F makes the whole cart freight. Small items ride on the same pallet. The freight price uses the total weight of everything in the cart and there is no separate parcel charge.

- We have to know how the order comes off the truck. A loading dock or a forklift on site: no liftgate. Neither one: liftgate must be on the order. Liftgate missing at a site with no dock or forklift is our most common delivery exception.

- Limited access means a school, church, military base, prison, farm, construction site, marina or pier, airport, or shared commissary kitchen. A residence is charged as residential, not limited access.

- Delivery is to the curb or dock. Carriers do not bring equipment inside.

- If the customer chooses showroom pickup, the delivery answers are ignored and nothing is charged.

| **Added charge** | **Amount** | **When**                   |
|------------------|------------|----------------------------|
| Liftgate         | \$65       | No dock and no forklift    |
| Residential      | \$95       | Address type is residence  |
| Limited access   | \$85       | Any site on the list above |

Charges add together. Any freight price shown before these questions are answered must say that delivery charges may be added.

#### 3. Shipping prices, from May 4, 2026

Zone 1: WA, OR, ID. Zone 2: MT, WY, CA, NV, UT. Zone 3: other lower 48 states and DC.

##### Parcel carts

| **Ship to**    | **Ground, merchandise under \$99** | **Ground, \$99 and over** | **2-Day**   |
|----------------|------------------------------------|---------------------------|-------------|
| Zone 1         | \$12.95                            | Free                      | \$36.95     |
| Zone 2         | \$16.95                            | Free                      | \$40.95     |
| Zone 3         | \$21.95                            | Free                      | \$45.95     |
| Alaska, Hawaii | \$34.95                            | \$34.95                   | Not offered |

##### Freight carts, before added charges

| **Total cart weight** | **Zone 1** | **Zone 2** | **Zone 3** |
|-----------------------|------------|------------|------------|
| Up to 150 lb          | \$89       | \$149      | \$219      |
| 151 to 300 lb         | \$129      | \$209      | \$299      |
| 301 to 600 lb         | \$189      | \$299      | \$429      |
| 601 to 1,000 lb       | \$269      | \$419      | \$589      |
| 1,001 to 2,000 lb     | \$399      | \$619      | \$869      |

- Free ground shipping never applies to a freight cart.

- Freight to Alaska or Hawaii, and any freight cart over 2,000 lb, is quote-only. The freight desk answers quote requests within one business day. These carts cannot be placed online for delivery. They can be placed for showroom pickup.

- Showroom pickup is free for every cart at all 19 showrooms.

#### 4. Sales tax, permits and terms (Latoya Rivera)

- Tax comes off only when the order is on an account and has a reseller permit number. AR checks the number against the business name on the account.

- Guest orders are always charged sales tax. A customer with a permit has to be told this, and told to sign in or create an account, before they get to Payment.

- An account must be able to add a permit number during checkout. Orders ship while AR checks it.

- Net 30 terms are for accounts with approved credit. Do not show the option to anyone else.

- Final tax is worked out from the full address and shown on Review. Anything earlier should say tax is added at review.

#### 5. Wording that is fixed (Lauren Valdez)

- Freight deliveries must tick a box before the order is placed. The box starts unticked. Wording may not change: "I will inspect my delivery and note any damage on the delivery receipt before signing."

- Terms of Sale no longer need a tick box (February 2026). This line must sit directly by the Place Order button with the link: "By placing this order you agree to our Terms of Sale."

- Any promise of free shipping must not appear on a cart it does not apply to.

#### 6. Approved

| **Name**      | **For**               | **Date**     |
|---------------|-----------------------|--------------|
| Timothy Carr  | Freight and Logistics | May 14, 2026 |
| Latoya Rivera | AR and Tax            | May 18, 2026 |
| Lauren Valdez | Legal                 | May 15, 2026 |
| Layla Warren  | Customer Care         | May 14, 2026 |

## checkout\_funnel\_may2026.xlsx

[Open the file](inputs/checkout_funnel_may2026.xlsx) · Excel workbook, 16 KB

**Sheet: KPIs**

| Mobile checkout KPIs |   |   |   |   |
|---|---|---|---|---|
| corlissdane.com, May 1-31, 2026. Pulled June 4 by P. Price. |   |   |   |   |
| KPI | How it is counted | May 2026 | Target or limit | By |
| Mobile checkout completion | Orders / checkout starts | 0.2371 | 0.3 | Sep 30, 2026 |
| Mobile cart-to-checkout | Checkout starts / cart views | 0.42 | 0.46 | Sep 30, 2026 |
| Mobile average order value | Merchandise revenue / orders | 412.109 | No lower than \$400 | Monthly |
| Freight delivery exceptions | Web freight orders needing a call-back or second delivery because access details were wrong or missing | 0.036 | No higher than 4.0% | Monthly |
| Reseller permit credit requests | Web orders where the customer asked for sales tax back afterwards | 41 | No more than 50 a month | Monthly |
| A checkout start is the first view of the step after Cart. Customers who are signed in are passed through the account step automatically and still count as a start and as reaching it. |   |   |   |   |
| Definitions stay the same after the Sprint 13 release. |   |   |   |   |

**Sheet: Funnel by device**

| Sessions reaching each step, May 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Step | Mobile | Mobile % of previous step | Desktop | Desktop % of previous step | Tablet | Tablet % of previous step |
| Cart view | 21480 |   | 17900 |   | 1312 |   |
| Checkout start (account step) | 9021 | 0.42 | 9666 | 0.54 | 630 | 0.4802 |
| Shipping address | 5232 | 0.58 | 7153 | 0.74 | 416 | 0.6603 |
| Shipping method | 4186 | 0.8001 | 6437 | 0.8999 | 358 | 0.8606 |
| Payment | 2805 | 0.6701 | 5214 | 0.81 | 269 | 0.7514 |
| Review | 2300 | 0.82 | 4745 | 0.91 | 236 | 0.8773 |
| Order placed | 2139 | 0.93 | 4555 | 0.96 | 224 | 0.9492 |
| Checkout completion (orders / checkout starts) |   | 0.2371 |   | 0.4712 |   | 0.3556 |
| Cart-to-checkout (checkout starts / cart views) |   | 0.42 |   | 0.54 |   | 0.4802 |
| Cart to order |   | 0.0996 |   | 0.2545 |   | 0.1707 |
| Tablets are served the desktop template. |   |   |   |   |   |   |

**Sheet: Mobile by cart type**

| Mobile, parcel-only carts and carts with at least one freight item |   |   |   |   |   |
|---|---|---|---|---|---|
| Step | Parcel only | % of previous step | Has freight item | % of previous step | Total |
| Cart view | 14820 |   | 6660 |   | 21480 |
| Checkout start (account step) | 6373 | 0.43 | 2648 | 0.3976 | 9021 |
| Shipping address | 3760 | 0.59 | 1472 | 0.5559 | 5232 |
| Shipping method | 3083 | 0.8199 | 1103 | 0.7493 | 4186 |
| Payment | 2313 | 0.7502 | 492 | 0.4461 | 2805 |
| Review | 1920 | 0.8301 | 380 | 0.7724 | 2300 |
| Order placed | 1795 | 0.9349 | 344 | 0.9053 | 2139 |
| Merchandise revenue | 333891 |   | 547610 |   | 881502 |
| Average order value | 186.012 |   | 1591.89 |   | 412.109 |
| 96 of the freight carts that reached Shipping method were quote-only (Alaska, Hawaii or over 2,000 lb) and could not go further except by pickup. |   |   |   |   |   |

**Sheet: Account step**

| Mobile, what happened at the account step |   |   |   |
|---|---|---|---|
| Group | Reached step | Went on to Shipping address | % through |
| Already signed in (passed through) | 1984 | 1984 | 1 |
| Tried to sign in | 2310 | 1610 | 0.697 |
| New customer or did not try to sign in | 4727 | 1638 | 0.3465 |
| Total | 9021 | 5232 | 0.58 |
| Asked for a password reset | 688 |   |   |
| of those, went on to Shipping address | 241 |   |   |
| Reset counts are included in the "Tried to sign in" row. |   |   |   |

**Sheet: Cart page**

| Mobile cart page, 21,480 views |   |   |
|---|---|---|
| What they saw or did | Sessions | % of cart views |
| Saw promo code box | 18473 | 0.86 |
| Tapped promo code box | 3652 | 0.17 |
| Entered a code that worked | 804 | 0.0374 |
| Went on to checkout | 1132 | 0.0527 |
| Did not tap promo code box | 17828 | 0.83 |
| Went on to checkout | 7889 | 0.3673 |
| Saw "Frequently Bought Together" | 17184 | 0.8 |
| Tapped a product in either carousel | 623 | 0.029 |
| Saw order summary | 14392 | 0.67 |
| Saw Proceed to Checkout button | 13532 | 0.63 |
| Tapped Proceed to Checkout | 9021 | 0.42 |

**Sheet: Trend**

| Last six months |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Month | Mobile cart views | Mobile checkout starts | Mobile orders | Mobile cart-to-checkout | Mobile completion | Desktop checkout starts | Desktop orders | Desktop completion |
| Dec 2025 | 18240 | 7752 | 1907 | 0.425 | 0.246 | 8410 | 4012 | 0.4771 |
| Jan 2026 | 19874 | 8387 | 2021 | 0.422 | 0.241 | 9127 | 4317 | 0.473 |
| Feb 2026 | 19105 | 8120 | 1981 | 0.425 | 0.244 | 8894 | 4216 | 0.474 |
| Mar 2026 | 20966 | 8848 | 2123 | 0.422 | 0.2399 | 9571 | 4527 | 0.473 |
| Apr 2026 | 21102 | 8884 | 2123 | 0.421 | 0.239 | 9604 | 4536 | 0.4723 |
| May 2026 | 21480 | 9021 | 2139 | 0.42 | 0.2371 | 9666 | 4555 | 0.4712 |
| Showroom pickup (CHK-388) went live April 14. |   |   |   |   |   |   |   |   |

## exit\_survey\_may2026.csv

[Open the file](inputs/exit_survey_may2026.csv) · CSV table, 10 KB

| response\_id | submitted\_pt | device | page\_left\_from | cart\_type | cart\_value | main\_reason | comment |
|---|---|---|---|---|---|---|---|
| 50213 | 2026-05-01 00:24 | Mobile | Method | Freight | 2995.17 | Shipping cost | 194 to ship a fridge across town?? says free shipping over 99 at the top |
| 50214 | 2026-05-01 11:09 | Mobile | Method | Freight | 2223.95 | Shipping cost | Site says free shipping on orders 99+ then it adds freight at the very end. Not cool |
| 50217 | 2026-05-01 22:22 | Mobile | Account | Parcel | 306.94 | Had to create an account | just want to buy some sheet pans, dont need an account |
| 50220 | 2026-05-02 07:09 | Mobile | Account | Parcel | 150.28 | Had to create an account | why do you need my business type to sell me tongs |
| 50224 | 2026-05-02 20:18 | Mobile | Account | Parcel | 244.99 | Had to create an account | I'm on the line right now I don't have time to make a password with a symbol in it |
| 50227 | 2026-05-02 20:33 | Mobile | Account | Freight | 2928.20 | Had to create an account |   |
| 50229 | 2026-05-03 04:14 | Mobile | Cart | Freight | 824.05 | Shipping cost | No shipping price in the cart. I need to know before I sign up for anything |
| 50234 | 2026-05-03 06:20 | Mobile | Address | Parcel | 83.70 | Form was hard to fill out | asked me if I have a loading dock. I am buying 2 cases of deli cups |
| 50237 | 2026-05-03 16:50 | Mobile | Address | Parcel | 93.50 | Form was hard to fill out | wouldn't take my phone number |
| 50240 | 2026-05-03 19:27 | Mobile | Address | Freight | 1644.92 | Form was hard to fill out | Do I need the liftgate or not? no idea what limited access means |
| 50243 | 2026-05-03 22:01 | Mobile | Payment | Parcel | 153.62 | Payment problem | card number keeps erasing every time there is an error |
| 50246 | 2026-05-04 03:10 | Desktop | Method | Freight | 1964.75 | Shipping cost | freight more than I expected, going to compare with another vendor |
| 50248 | 2026-05-04 14:40 | Mobile | Account | Parcel | 62.82 | Had to create an account | forgot my password, reset email never showed up so I gave up |
| 50250 | 2026-05-04 15:47 | Mobile | Account | Parcel | 76.29 | Had to create an account |   |
| 50253 | 2026-05-05 01:26 | Mobile | Payment | Parcel | 112.89 | Form was hard to fill out | Had to type my address again for billing. I already did that |
| 50256 | 2026-05-05 21:10 | Mobile | Address | Parcel | 257.89 | Form was hard to fill out | it wants a company name. its for my home kitchen |
| 50259 | 2026-05-06 12:11 | Mobile | Method | Freight | 2636.59 | Shipping cost | Quoted \$129 on the phone last month for same thing, website says 194 |
| 50264 | 2026-05-06 17:23 | Mobile | Cart | Parcel | 235.48 | Just checking price | looking for a promo code, the box made me think there was one |
| 50266 | 2026-05-06 21:30 | Mobile | Cart | Parcel | 80.22 | Just checking price |   |
| 50270 | 2026-05-06 21:52 | Desktop | Cart | Freight | 3072.49 | Just checking price | building a list for a new location, will order in July |
| 50271 | 2026-05-07 12:01 | Mobile | Address | Freight | 838.22 | Could not use my reseller permit | where do I put my reseller permit? scrolled forever |
| 50274 | 2026-05-07 12:46 | Mobile | Account | Freight | 908.67 | Had to create an account | Third supplier site this week that wants an account. The other two let me check out as guest. |
| 50278 | 2026-05-07 14:22 | Mobile | Method | Freight | 2044.35 | Shipping cost |   |
| 50282 | 2026-05-08 02:52 | Mobile | Method | Freight | 1282.77 | Shipping cost | have a forklift so no need of liftgate but i ticked it and cant tell what it cost me |
| 50284 | 2026-05-08 12:00 | Mobile | Account | Parcel | 136.00 | Had to create an account | too many questions |
| 50288 | 2026-05-08 15:18 | Mobile | Payment | Parcel | 259.58 | Payment problem | no apple pay? |
| 50291 | 2026-05-09 08:42 | Mobile | Address | Parcel | 164.43 | Form was hard to fill out | Fax number? really? |
| 50294 | 2026-05-09 08:43 | Desktop | Payment | Freight | 1107.70 | Payment problem | Wanted to use Net 30, not approved yet |
| 50295 | 2026-05-09 14:57 | Mobile | Cart | Parcel | 303.47 | Shipping cost | how much is shipping to Yakima |
| 50300 | 2026-05-09 23:02 | Mobile | Cart | Freight | 1254.94 | Shipping cost | cant tell what shipping is |
| 50303 | 2026-05-10 09:43 | Mobile | Cart | Parcel | 210.90 | Other | could not find the checkout button, kept seeing more products |
| 50305 | 2026-05-10 10:17 | Mobile | Address | Parcel | 199.69 | Form was hard to fill out | phone number error. I typed it right. (509) and everything |
| 50307 | 2026-05-10 18:33 | Mobile | Method | Freight | 1210.47 | Delivery time | no idea when it would get here |
| 50310 | 2026-05-11 07:26 | Mobile | Account | Parcel | 238.21 | Had to create an account | Already have an account from the Tacoma store apparently but not online? |
| 50314 | 2026-05-12 23:33 | Mobile | Account | Parcel | 100.99 | Had to create an account | will just go to the showroom |
| 50316 | 2026-05-13 05:20 | Mobile | Payment | Parcel | 95.23 | Form was hard to fill out | keyboard comes up letters for the card number, annoying with gloves |
| 50320 | 2026-05-13 07:41 | Desktop | Method | Parcel | 41.60 | Shipping cost | 16.95 shipping on a 40 dollar order |
| 50322 | 2026-05-13 09:53 | Mobile | Method | Parcel | 9.75 | Shipping cost | \$12.95 to ship one ladle |
| 50325 | 2026-05-14 01:02 | Mobile | Cart | Freight | 876.29 | Just checking price | Getting prices for my boss |
| 50329 | 2026-05-14 15:45 | Mobile | Review | Freight | 3096.81 | Shipping cost | tax and freight together put me over budget |
| 50333 | 2026-05-14 20:53 | Mobile | Address | Parcel | 211.88 | Form was hard to fill out | says correct the highlighted fields but doesnt say whats wrong |
| 50334 | 2026-05-15 00:34 | Mobile | Account | Freight | 2070.99 | Had to create an account | Password rejected 3 times |
| 50337 | 2026-05-15 04:15 | Mobile | Cart | Freight | 2259.85 | Shipping cost | Please just show the freight in the cart |
| 50341 | 2026-05-15 09:10 | Mobile | Method | Freight | 1939.92 | Shipping cost | It shipped free last time I think? now its 194 |
| 50343 | 2026-05-15 10:26 | Mobile | Address | Freight | 2568.70 | Form was hard to fill out | don't know my receiving hours, we haven't opened yet |
| 50348 | 2026-05-15 13:40 | Mobile | Payment | Parcel | 30.08 | Payment problem |   |
| 50349 | 2026-05-16 11:49 | Desktop | Account | Parcel | 45.40 | Had to create an account | prefer guest checkout |
| 50353 | 2026-05-16 17:50 | Mobile | Account | Parcel | 232.92 | Had to create an account | prefer guest checkout |
| 50355 | 2026-05-16 20:51 | Mobile | Account | Parcel | 63.07 | Form was hard to fill out | It asked my name on the first page and then again on the next page |
| 50360 | 2026-05-17 02:13 | Mobile | Method | Freight | 829.23 | Shipping cost | Freight to Juneau just says call. Called and you were closed |
| 50361 | 2026-05-17 09:06 | Mobile | Cart | Parcel | 129.18 | Other | phone died |
| 50366 | 2026-05-18 08:06 | Desktop | Address | Freight | 3122.54 | Could not use my reseller permit | Permit box took my number but still not sure tax would come off |
| 50367 | 2026-05-18 08:28 | Mobile | Account | Parcel | 234.82 | Could not use my reseller permit | we have a resale permit, could not tell if you take it online |
| 50371 | 2026-05-19 05:00 | Mobile | Address | Freight | 2825.28 | Form was hard to fill out |   |
| 50375 | 2026-05-20 01:58 | Mobile | Method | Freight | 1598.10 | Just checking price | wanted to see what delivery was, not ready to buy |
| 50376 | 2026-05-20 12:18 | Mobile | Method | Freight | 1935.71 | Just checking price | only way to see the shipping price is go through all this |
| 50380 | 2026-05-20 12:37 | Mobile | Cart | Parcel | 273.13 | Just checking price | saving for later |
| 50382 | 2026-05-20 20:22 | Mobile | Payment | Freight | 3244.99 | Payment problem | card declined, limit. Will call |
| 50387 | 2026-05-20 22:55 | Mobile | Account | Parcel | 270.95 | Had to create an account | no |

… (27 more rows in the original file)

## form\_fields\_mobile\_may2026.csv

[Open the file](inputs/form_fields_mobile_may2026.csv) · CSV table, 4 KB

| step | field\_id | label | control | required | sessions\_shown | pct\_filled | avg\_seconds\_in\_field | pct\_with\_error | last\_field\_before\_leaving |
|---|---|---|---|---|---|---|---|---|---|
| Cart | C01 | Quantity | dropdown | N | 21480 | 100 | 2.1 | 0 |   |
| Cart | C02 | Promo Code | text | N | 21480 | 17.0 | 14.6 | 78.0 |   |
| Account: sign in | L01 | Email | text | Y | 2310 | 97.4 | 7.2 | 4.4 | 88 |
| Account: sign in | L02 | Password | password | Y | 2310 | 91.0 | 12.8 | 27.3 | 546 |
| Account: create | A01 | First Name | text | Y | 4727 | 71.6 | 4.1 | 0.4 | 61 |
| Account: create | A02 | Last Name | text | Y | 4727 | 70.4 | 4.0 | 0.4 | 58 |
| Account: create | A03 | Business Name | text | Y | 4727 | 64.9 | 8.7 | 6.8 | 301 |
| Account: create | A04 | Business Type | dropdown | Y | 4727 | 57.2 | 11.9 | 3.9 | 344 |
| Account: create | A05 | Phone | text | Y | 4727 | 52.6 | 9.8 | 15.1 | 197 |
| Account: create | A06 | Email | text | Y | 4727 | 49.8 | 8.4 | 4.0 | 122 |
| Account: create | A07 | Password | password | Y | 4727 | 45.1 | 21.7 | 31.6 | 402 |
| Account: create | A08 | Confirm Password | password | Y | 4727 | 39.0 | 11.3 | 19.4 | 171 |
| Account: create | A09 | How did you hear about us? | dropdown | N | 4727 | 8.8 | 6.0 | 0 | 24 |
| Account: create | A10 | Marketing opt-in (ticked by default) | tick box | N | 4727 | 61.3 | 0.6 | 0 | 6 |
| Shipping address | S01 | First Name | text | Y | 5232 | 96.2 | 3.9 | 0.3 | 18 |
| Shipping address | S02 | Last Name | text | Y | 5232 | 96.0 | 3.8 | 0.3 | 9 |
| Shipping address | S03 | Company | text | Y | 5232 | 88.1 | 8.8 | 11.3 | 112 |
| Shipping address | S04 | Address Line 1 | text | Y | 5232 | 93.7 | 12.6 | 1.9 | 41 |
| Shipping address | S05 | Address Line 2 | text | N | 5232 | 17.5 | 5.5 | 0 | 12 |
| Shipping address | S06 | City | text | Y | 5232 | 92.8 | 5.2 | 0.6 | 14 |
| Shipping address | S07 | State | dropdown | Y | 5232 | 92.5 | 6.1 | 1.1 | 16 |
| Shipping address | S08 | ZIP | text | Y | 5232 | 92.3 | 4.4 | 4.0 | 22 |
| Shipping address | S09 | Phone | text | Y | 5232 | 89.9 | 10.3 | 14.2 | 131 |
| Shipping address | S10 | Ext. | text | N | 5232 | 2.7 | 3.6 | 0 | 3 |
| Shipping address | S11 | Fax | text | N | 5232 | 1.4 | 9.4 | 0.5 | 19 |
| Shipping address | S12 | Delivery Contact Name | text | Y | 5232 | 86.9 | 8.0 | 5.2 | 64 |
| Shipping address | S13 | Delivery Contact Phone | text | Y | 5232 | 85.6 | 10.1 | 10.9 | 71 |
| Shipping address | S14 | Address Type | dropdown | Y | 5232 | 85.0 | 7.7 | 2.8 | 38 |
| Shipping address | S15 | Loading Dock? | dropdown | Y | 5232 | 83.8 | 13.9 | 6.6 | 118 |
| Shipping address | S16 | Liftgate service | tick box | N | 5232 | 9.6 | 10.8 | 0 | 47 |
| Shipping address | S17 | Limited Access Location? | dropdown | Y | 5232 | 82.2 | 16.4 | 7.1 | 97 |
| Shipping address | S18 | Receiving Hours | text | Y | 5232 | 81.1 | 14.2 | 8.3 | 86 |
| Shipping address | S19 | Delivery Instructions | text | N | 5232 | 11.2 | 15.3 | 0 | 10 |
| Shipping address | S20 | Purchase is for resale (tax exempt) | tick box | N | 5232 | 6.3 | 8.9 | 0 | 15 |
| Shipping address | S21 | Reseller Permit Number | text | N | 5232 | 5.1 | 24.8 | 3.2 | 23 |
| Shipping method | M01 | Shipping Method | radio | Y | 4186 | 100 | 9.6 | 0 | 212 |
| Shipping method | M02 | Requested Delivery Date | date | N | 4186 | 18.7 | 12.2 | 2.2 | 57 |
| Payment | P01 | Payment Type | radio | Y | 2805 | 100 | 4.9 | 0 | 31 |
| Payment | P02 | Card Number | text | Y | 2805 | 91.4 | 18.8 | 7.2 | 74 |
| Payment | P03 | Name on Card | text | Y | 2805 | 90.6 | 6.2 | 0.9 | 12 |
| Payment | P04 | Exp. Month | dropdown | Y | 2805 | 90.2 | 5.0 | 1.4 | 8 |
| Payment | P05 | Exp. Year | dropdown | Y | 2805 | 90.0 | 4.9 | 2.0 | 7 |
| Payment | P06 | Security Code (CVV) | text | Y | 2805 | 89.3 | 9.1 | 4.2 | 33 |
| Payment | P07 | PO Number | text | N | 2805 | 14.2 | 7.9 | 0 | 11 |
| Payment | P08 | Job Name / Reference | text | N | 2805 | 2.9 | 10.5 | 0 | 9 |
| Payment | P09 | Billing First Name | text | Y | 2805 | 86.8 | 3.7 | 0.6 | 44 |
| Payment | P10 | Billing Last Name | text | Y | 2805 | 86.6 | 3.6 | 0.6 | 6 |
| Payment | P11 | Billing Company | text | Y | 2805 | 84.9 | 6.4 | 6.9 | 28 |
| Payment | P12 | Billing Address Line 1 | text | Y | 2805 | 84.4 | 11.2 | 2.3 | 35 |
| Payment | P13 | Billing Address Line 2 | text | N | 2805 | 12.0 | 4.7 | 0 | 3 |
| Payment | P14 | Billing City | text | Y | 2805 | 83.9 | 4.9 | 0.7 | 7 |
| Payment | P15 | Billing State | dropdown | Y | 2805 | 83.7 | 5.8 | 0.9 | 6 |
| Payment | P16 | Billing ZIP | text | Y | 2805 | 83.6 | 4.1 | 4.9 | 9 |
| Payment | P17 | Billing Phone | text | Y | 2805 | 82.7 | 8.8 | 11.7 | 38 |
| Review | R01 | Freight inspection statement | tick box | Y | 2300 | 96.2 | 6.9 | 3.8 | 14 |
| Review | R02 | Agree to Terms of Sale | tick box | Y | 2300 | 95.0 | 4.4 | 5.3 | 11 |

## mobile\_checkout\_screens\_2026-06-05.pdf

[Open the file](inputs/mobile_checkout_screens_2026-06-05.pdf) · PDF, 711 KB

```
--- page 1 of 8 ---
Screen 1  Cart
Signed out. One freight item (grey F badge) plus two small items. All carts use this page.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   1 of 8
Top of page
Scrolled down

--- page 2 of 8 ---
Screen 2  Sign in or create account
Customers who are already signed in skip this screen.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   2 of 8
Top of page
Scrolled down

--- page 3 of 8 ---
Screen 3  Shipping address
Same fields for every cart, freight or not. Nothing is carried over from the account form.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   3 of 8
Top of page
Scrolled down

--- page 4 of 8 ---
Screen 4  Shipping method
First place a shipping price appears. This cart: freight with liftgate ticked on screen 3. Parcel carts show Ground and 2-Day in place of LTL Freight.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   4 of 8

--- page 5 of 8 ---
Screen 5  Payment
Billing address starts empty for everyone.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   5 of 8
Top of page
Scrolled down

--- page 6 of 8 ---
Screen 6  Review order
Both tick boxes show on every order.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   6 of 8

--- page 7 of 8 ---
Screen 7  Confirmation
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   7 of 8

--- page 8 of 8 ---
Screen 8  Error state, shipping address
After tapping Continue with Company blank and the phone typed as shown. The page jumps to the top. Payment errors look the same and also clear the card number and CVV.
corlissdane.com mobile template, 390 px wide, captured 5 June 2026   |   8 of 8
```

## sprint13\_checkout\_candidates.xlsx

[Open the file](inputs/sprint13_checkout_candidates.xlsx) · Excel workbook, 10 KB

**Sheet: Candidates**

| Sprint 13 (June 15 to June 26), mobile checkout candidates |   |   |   |   |
|---|---|---|---|---|
| Checkout team capacity set aside: 32 points. Sized by O. Torres, June 8. Site freeze for the ERP cutover is July 1 to July 20. |   |   |   |   |
| Ticket | Change | Points | What the points cover | Notes |
| CHK-401 | Guest checkout | 8 | Replaces the account step for anyone signed out. First step becomes email plus a sign-in link. Offer to create an account moves to the confirmation page (password only, the rest comes from the order). The create-account form stays behind a link on the first step, with whatever fields the spec lists. | Guest orders already exist in the order system, just switched off on web. |
| CHK-402 | Shipping estimate in cart | 8 | ZIP box in the cart order summary, price from the live rate service for parcel and freight, all messages around it, and swapping the top banner by cart type. ZIP carries into the address step. | Rate service needs ZIP and cart contents only. Takes about a second. |
| CHK-403 | Field clean-up | 3 | Hide, reorder, relabel, default or make optional any field on the address, method, payment and review steps. Includes showing a field only for certain carts or customers. Covers text next to fields. | Needs one final field list. Changing it mid-sprint costs us a day. |
| CHK-404 | Billing same as shipping | 2 | Tick box on Payment, on by default. Unticking opens the billing fields. | For pickup orders there is no shipping address, so billing opens. |
| CHK-405 | Apple Pay and Google Pay | 13 | Wallet buttons on cart and payment. | Needs an addendum to our card processor contract. Finance expects it late July. |
| CHK-406 | Address lookup as you type | 5 | Suggests addresses from line 1. | About \$400 a month. Suite numbers in food halls and malls come back wrong in our trial. |
| CHK-407 | Fold away promo code box | 1 | Text link that opens the box when tapped. |   |
| CHK-408 | Move checkout button up | 2 | Order summary and button go directly under the items, above promo and carousels. Includes a button that stays at the bottom of the screen while scrolling. |   |
| CHK-409A | Rewrite error messages | 2 | New text for every code on the Error strings tab, shown under the field it belongs to. Keeps what was typed, card number included. | Still checks only when they tap Continue. |
| CHK-409B | Check fields as they type | 5 | Checks each field when the customer leaves it. | On top of 409A. Not useful without it. |
| CHK-410 | Freight delivery questions | 3 | Puts address type, dock, liftgate and limited access in one block, shows charges beside the answers, adds liftgate from the answer instead of a separate tick box. | Block only. Hiding it for parcel carts is in 403. |
| CHK-411 | Upload reseller permit photo | 8 | Photo upload in checkout, goes to an AR queue. | AR would need someone to watch the queue. Latoya has not staffed it. |
| CHK-412 | One-page checkout | 40 | Rebuild of all steps on a single page. | At least two sprints. |
| CHK-413 | Right keyboard and autofill | 2 | Number pad for phone, ZIP and card fields, autofill tags on name, address and card. Accepts phone numbers with brackets, dashes or spaces. |   |
| CHK-414 | Step progress bar | 2 | Shows step name and number on every checkout page. |   |
| CHK-415 | Chat button in checkout | 5 | Existing chat tool on checkout pages. | Care covers chat 7 am to 4 pm PT on weekdays. |
| CHK-416 | Email me this cart | 5 | Sends a link that reopens the cart. | Link lasts 30 days. |
| CHK-417 | Equipment financing offer | 13 | Monthly payment shown on carts over \$1,500. | Lender not picked yet. |

**Sheet: Platform notes**

| Area | Note |
|---|---|
| Templates | Mobile has its own template. Nothing above touches desktop or tablet. |
| Width | Design at 390 px. Must hold at 360 px. |
| Steps | Order of steps is fixed: account or email, address, method, payment, review. Changing the order or merging steps is CHK-412. |
| Conditions we can use | cart type (parcel, freight, quote-only); signed in or guest; approved for terms or not; ship-to state; address type; pickup or delivery. |
| Text lengths | Buttons up to 24 characters. Error messages up to 90. Banner up to 48. Link text inside an error message is not supported. |
| Guest email already on an account | The order goes through as guest. Please do not write a message that tells people an account exists for that email. Security asked for this. |
| Saved details | Signed-in customers get their saved name, address and phone filled in on the address step once 401 is live. |
| Rate service | Returns a price, or Q for quote-only carts, or no answer. We give up after 6 seconds. It prices base shipping until the delivery questions are answered, then adds the charges. |
| Freight quote form | corlissdane.com/freight-quote. We can open it with the cart and ZIP filled in. |
| Error codes | E-201 can have different text for each field. All the others are one message per code. |
| Account offer on confirmation | Uses the order email. Password rule is 8 or more characters from this release, no symbol needed. Business Type can be asked here if we want it. |

**Sheet: Error strings**

| Code | Where | When it fires | Text today |
|---|---|---|---|
| E-101 | Email | Not a valid email format | Invalid input. |
| E-102 | Confirm Password | Does not match | Password mismatch error. |
| E-103 | Password | Fails the password rule | Password does not meet complexity requirements. |
| E-104 | Sign in | Email and password do not match an account | Authentication failed. |
| E-201 | Any required field | Left blank | Please correct the highlighted fields. |
| E-202 | Phone fields | Not 10 digits, or has anything but digits | Please correct the highlighted fields. |
| E-203 | ZIP | Not 5 digits | Please correct the highlighted fields. |
| E-204 | ZIP and State | ZIP is not in that state | State/postal code validation failure. |
| E-205 | Address Line 1 | PO box on a freight order | Address type not permitted for selected ship method. |
| E-210 | Shipping price | Rate service gives no answer | Unable to retrieve rates (504). |
| E-211 | Shipping price | Quote-only cart | Call for rate. |
| E-301 | Card Number | Fails number check | Please correct the highlighted fields. |
| E-302 | Expiration | Date has passed | Please correct the highlighted fields. |
| E-303 | CVV | Wrong length | Please correct the highlighted fields. |
| E-304 | Payment | Card declined by bank | Transaction declined. Code 05. |
| E-305 | Payment | Processor gives no answer. Card has not been charged. | Unexpected error. Try again. |
| E-306 | Billing address | Street number or ZIP does not match the bank | AVS mismatch. |
| E-401 | Review tick box | Freight inspection box not ticked | Please correct the highlighted fields. |
| E-402 | Review tick box | Terms of Sale box not ticked | Please correct the highlighted fields. |
| E-501 | Promo code | Code not found | Invalid input. |
| E-502 | Promo code | Code has expired | Invalid input. |
