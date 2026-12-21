# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHK-401\_mobile\_checkout\_spec\_2026-06-10.docx

[Open the file](output/CHK-401_mobile_checkout_spec_2026-06-10.docx) · Word document, 2.6 MB

| **Owner**     | **Build**   | **Sprint**               | **Points** | **Status**                   |
|---------------|-------------|--------------------------|------------|------------------------------|
| Samantha Ryan | Otis Torres | Sprint 13, June 15 to 26 | 31 of 32   | For sprint planning, June 11 |

#### 1. Summary

Sprint 13 takes nine changes for 31 of 32 points, mobile only. We expect **mobile checkout completion to go from 23.7% in May to about 31% in September**, just past the 30% target, with a range of 29% to 35%. We expect **cart-to-checkout to go from 42.0% to about 44.5%**, range 42% to 47%, so 46% is more likely missed than met.

| **What is in**                                   | **Points** | **Why (May, mobile)**                                                                   |
|--------------------------------------------------|------------|-----------------------------------------------------------------------------------------|
| Guest checkout (401)                             | 8          | 3,789 people stopped at the account step, 55% of everyone lost after starting checkout  |
| Shipping price in the cart (402)                 | 8          | 55% of freight carts that reach Shipping Method stop there, where the price first shows |
| Fewer fields, plain freight questions (403, 410) | 6          | Required entries for a new customer drop from 39 to 12 (parcel) or 18 (freight)         |
| Checkout button up, promo box folded (408, 407)  | 3          | 37% of cart visits never saw the checkout button                                        |
| Billing same as shipping (404)                   | 2          | Every card customer starts with nine empty billing fields                               |
| Clear errors, number pad, autofill (409A, 413)   | 4          | Phone was rejected for 14% of people, and any payment error wiped the card number       |

| **What is waiting**                                                | **Why**                                                                                   |
|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| Apple Pay and Google Pay (405)                                     | Needs a card processor contract addendum, expected late July                              |
| Check as they type (409B), progress bar (414), email my cart (416) | Only 1 point left. 409B and 414 (7 points) should be first in after the July 20 freeze    |
| One-page checkout (412)                                            | 40 points, at least two sprints                                                           |
| Address lookup (406); chat (415)                                   | 406 gets suite numbers wrong in trial, \$400 a month. 415 is staffed weekdays 7 to 4 only |
| Permit photo upload (411); financing (417)                         | AR has nobody to watch the queue; no lender picked                                        |

| **Assumptions behind the forecast, at May traffic**                                    | **Low**       | **Expected**  | **High**      |
|----------------------------------------------------------------------------------------|---------------|---------------|---------------|
| Share of the 3,789 account-step losses who go on as guests                             | 25%           | 33%           | 40%           |
| How often those people finish, compared with today's customers at the same steps       | 50%           | 60%           | 75%           |
| Share of other losses we keep: address / freight at Shipping Method / payment          | 15 / 10 / 15% | 25 / 20 / 20% | 35 / 30 / 30% |
| Share of the 7,948 cart visits that never saw the button who now start                 | 5%            | 10%           | 15%           |
| Net share of freight starts that now stop in the cart, on seeing price or "quote only" | 15%           | 10%           | 5%            |
| **Mobile completion (target 30%)**                                                     | **28.8%**     | **31.0%**     | **34.6%**     |
| **Cart-to-checkout (target 46%)**                                                      | **42.0%**     | **44.5%**     | **46.9%**     |
| **Mobile orders a month (May: 2,139)**                                                 | **2,600**     | **2,960**     | **3,490**     |

These shares are our judgment, not test results. The two that matter most: 30% needs about one in four account-step losses to go on as guests, and 46% needs 14% of the never-saw-the-button visits to start. Showing freight prices early helps completion but holds cart-to-checkout down, because price shoppers now stop in the cart. Average order value (\$412, floor \$400) holds only if freight orders grow along with parcel. Working is in section 9.

#### 2. What changes

| **Where**                 | **Today**                                               | **New**                                                                                                                   | **Ticket** |
|---------------------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------|
| Cart, top banner          | "Free shipping on orders \$99+" on every cart           | Free ground offer on parcel carts only. Freight, quote-only, Alaska and Hawaii carts get the free pickup banner           | 402        |
| Cart, order of the page   | Promo box, two carousels, then summary and button       | Items, summary and button, promo link, carousels. A bar with the button stays at the bottom of the screen                 | 407, 408   |
| Cart, shipping            | "Calculated at checkout"                                | ZIP box gives a live price, or says the cart is quote-only                                                                | 402        |
| First step                | Sign in or fill in a 10-field account form              | Email and CONTINUE AS GUEST. Sign in and create account sit behind links                                                  | 401        |
| Shipping Address, parcel  | 21 fields, 14 required                                  | 10 fields, 6 required                                                                                                     | 403        |
| Shipping Address, freight | Same 21 fields                                          | Address and phone, then three questions with the charge beside each answer. Liftgate is worked out from the answer        | 403, 410   |
| Reseller permit           | Last two fields on a long form, for everyone            | At the top of Shipping Address for signed-in customers. Guests are told twice that tax is charged and how to use a permit | 401, 403   |
| Shipping Method           | Price with no breakdown, delivery date box              | Says what the freight price includes. Date box is gone                                                                    | 403        |
| Payment                   | 17 fields. Billing starts empty. Net 30 shows to all    | Card fields, optional PO number, billing same as shipping. Net 30 shows to approved accounts only                         | 403, 404   |
| Review Order              | Two tick boxes on every order                           | Inspection box on freight deliveries only. Terms of Sale is a line by the button                                          | 403        |
| Confirmation              | No offer                                                | Guests can add a password to make an account                                                                              | 401        |
| Errors                    | One message at the top. Page jumps. Card number is lost | A clear message under each field. Nothing typed is lost                                                                   | 409A       |
| Phone keyboard            | Letters for every field                                 | Number pad for phone, ZIP and card. Autofill works. Brackets and dashes are accepted                                      | 413        |

401, 403 and 410 have to go live together. Guest checkout without the tax notice breaks the tax rule, and hiding the freight fields without the new questions loses the liftgate answer. If the sprint runs short, drop 407 first.

Examples throughout use two carts shipping to 98118. **Freight:** one Norvik 48" refrigerator, one case of sheet pans, two food pans; 265 lb, \$2,305.10. **Parcel:** the same sheet pans and food pans, \$116.10.

#### 3. Mockups

All are 390 px wide. Page footers are unchanged and not shown. Copy in section 4 is final; if a mockup and section 4 differ, section 4 wins.

##### Cart

[TABLE]

[TABLE]

[TABLE]

##### Your Email (first step)

Same for freight and parcel. Signed-in customers skip it, as today.

[TABLE]

##### Shipping Address

[TABLE]

[TABLE]

##### Shipping Method

[TABLE]

[TABLE]

##### Payment

Same for freight and parcel.

[TABLE]

[TABLE]

##### Review Order

[TABLE]

##### Confirmation

[TABLE]

##### More error states

[TABLE]

#### 4. Copy

Curly brackets are filled in by the system. Labels, links and buttons not listed here keep today's wording, including all showroom pickup text from CHK-388. A red asterisk still marks required fields.

| **Where**                                      | **Text**                                                                                                                                                  | **Shown when**                                                                   |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| **Cart**                                       |                                                                                                                                                           |                                                                                  |
| Banner                                         | FREE GROUND SHIPPING \$99+ IN THE LOWER 48                                                                                                                | Parcel cart, no ZIP yet or ZIP outside Alaska and Hawaii                         |
| Banner                                         | FREE PICKUP AT ALL 19 SHOWROOMS                                                                                                                           | Freight cart, quote-only cart, or parcel cart with an Alaska or Hawaii ZIP       |
| Under the last item                            | Items marked F ship by freight. Everything in this cart ships together on one pallet for one price.                                                       | Freight cart                                                                     |
| Bottom bar, above its button                   | Subtotal                                                                                                                                                  | Always, with the merchandise subtotal. No shipping price in the bar              |
| ZIP box label                                  | ZIP code for shipping price                                                                                                                               | Always                                                                           |
| ZIP box button                                 | GET PRICE                                                                                                                                                 | Always                                                                           |
| Shipping row, right side                       | Getting price...                                                                                                                                          | From the tap until the price or a message shows                                  |
| Shipping row, right side                       | Enter your ZIP                                                                                                                                            | No ZIP yet                                                                       |
| Shipping row, left side                        | Ground to {ZIP}                                                                                                                                           | Parcel price returned                                                            |
| Shipping row, left side                        | LTL Freight to {ZIP}                                                                                                                                      | Freight price returned                                                           |
| Shipping row, right side                       | FREE                                                                                                                                                      | Price returned is \$0.00                                                         |
| Under the shipping row                         | 2-Day and free showroom pickup are choices at checkout.                                                                                                   | Parcel price returned, not Alaska or Hawaii                                      |
| Under the shipping row                         | Free showroom pickup is a choice at checkout.                                                                                                             | Parcel price returned, Alaska or Hawaii                                          |
| Under the shipping row                         | Delivery charges may be added: liftgate \$65, residence \$95, limited access \$85. We ask at checkout. Free showroom pickup is also a choice there.       | Freight price returned                                                           |
| Tax row                                        | Sales tax                                                                                                                                                 | Always. Also on Shipping Method                                                  |
| Tax row, right side                            | Added at review                                                                                                                                           | Always. Also on Shipping Method                                                  |
| Total row                                      | Total before shipping and tax                                                                                                                             | No ZIP, no price, or quote-only                                                  |
| Total row                                      | Total before tax                                                                                                                                          | Price returned. Also on Shipping Method                                          |
| Main button and bottom bar button              | PROCEED TO CHECKOUT                                                                                                                                       | Always                                                                           |
| Under E-210                                    | You can still check out. You will see the price before you pay.                                                                                           | Rate service gives no answer                                                     |
| Shipping row, right side                       | By quote                                                                                                                                                  | Quote-only cart                                                                  |
| Button under E-211                             | REQUEST FREIGHT QUOTE                                                                                                                                     | Quote-only cart. Also on Shipping Method                                         |
| Under the quote button                         | We answer within one business day.                                                                                                                        | Quote-only cart. Also on Shipping Method                                         |
| Link under the main button                     | Have a promo code?                                                                                                                                        | Always. Replaces the Promo Code heading and open box                             |
| Promo box, hint text                           | Enter promo code                                                                                                                                          | After the link is tapped                                                         |
| Promo box button                               | APPLY                                                                                                                                                     | After the link is tapped                                                         |
| **Your Email (was Sign In or Create Account)** |                                                                                                                                                           |                                                                                  |
| Page title                                     | Your Email                                                                                                                                                | Signed out                                                                       |
| Field label                                    | Email                                                                                                                                                     | Always                                                                           |
| Under the field                                | Your order confirmation and tracking go here.                                                                                                             | Always                                                                           |
| Button                                         | CONTINUE AS GUEST                                                                                                                                         | Sign-in and create-account forms closed                                          |
| Line under the button                          | Already have an account?                                                                                                                                  | Sign-in form closed                                                              |
| Link                                           | Sign in                                                                                                                                                   | Sign-in form closed                                                              |
| Small heading                                  | Buying for resale?                                                                                                                                        | Always                                                                           |
| Text under it                                  | Guest orders are always charged sales tax. To use your reseller permit, sign in or create an account before you pay.                                      | Always                                                                           |
| Link                                           | Create an account                                                                                                                                         | Create-account form closed                                                       |
| Field label                                    | Password                                                                                                                                                  | Sign-in or create-account form open. Also on Confirmation                        |
| Link inside the password box                   | Show                                                                                                                                                      | Password hidden. Reads "Hide" when the password is showing                       |
| Link                                           | Forgot password?                                                                                                                                          | Sign-in form open                                                                |
| Button                                         | SIGN IN                                                                                                                                                   | Sign-in form open                                                                |
| Link                                           | Continue as guest instead                                                                                                                                 | Sign-in or create-account form open                                              |
| Small heading                                  | Create an account                                                                                                                                         | Create-account form open                                                         |
| Text under it                                  | We take your name and address from your order.                                                                                                            | Create-account form open                                                         |
| Under the password box                         | 8 or more characters.                                                                                                                                     | Create-account form open. Also on Confirmation                                   |
| Field label                                    | Business Name (optional)                                                                                                                                  | Create-account form open                                                         |
| Under the field                                | Needed to use a reseller permit. It must match the permit.                                                                                                | Create-account form open                                                         |
| Tick box                                       | Send me deals, new products and event invitations                                                                                                         | Create-account form open. Also on Confirmation. Starts unticked                  |
| Button                                         | CREATE ACCOUNT                                                                                                                                            | Create-account form open. Also on Confirmation                                   |
| **Shipping Address**                           |                                                                                                                                                           |                                                                                  |
| Note under the title                           | Buying for resale? Guest orders are always charged sales tax. Sign in or create an account to use your permit.                                            | Guest. "Sign in" and "create an account" are links                               |
| Tick box under the title                       | I am buying this for resale                                                                                                                               | Signed in                                                                        |
| Field label                                    | Reseller Permit Number                                                                                                                                    | Resale box ticked                                                                |
| Field label                                    | Business Name on the Permit                                                                                                                               | Resale box ticked                                                                |
| Under those two fields                         | Sales tax comes off this order. We check the permit while your order ships.                                                                               | Resale box ticked                                                                |
| Field label                                    | Company (optional)                                                                                                                                        | Parcel and quote-only carts                                                      |
| Field label                                    | Address Line 2 (optional)                                                                                                                                 | Always                                                                           |
| Under the field                                | Suite or unit                                                                                                                                             | Always                                                                           |
| Field label                                    | Phone                                                                                                                                                     | Freight cart                                                                     |
| Under the field                                | The carrier calls this number to book your delivery.                                                                                                      | Freight cart                                                                     |
| Field label                                    | Phone (optional)                                                                                                                                          | Parcel and quote-only carts                                                      |
| Under the field                                | Only for the driver, if needed.                                                                                                                           | Parcel cart                                                                      |
| Tick box                                       | Someone else will meet the truck                                                                                                                          | Freight cart                                                                     |
| Field label                                    | Their Name                                                                                                                                                | That box ticked                                                                  |
| Field label                                    | Their Phone                                                                                                                                               | That box ticked                                                                  |
| Heading                                        | Freight Delivery                                                                                                                                          | Freight cart                                                                     |
| Text under it                                  | Delivery is to the curb or dock. Carriers do not bring items inside. If you choose showroom pickup next, none of these charges apply.                     | Freight cart                                                                     |
| Question 1                                     | What kind of address is this?                                                                                                                             | Freight cart                                                                     |
| Answer                                         | Business                                                                                                                                                  | Freight cart                                                                     |
| Answer                                         | Residence                                                                                                                                                 | Freight cart                                                                     |
| Field label                                    | Company                                                                                                                                                   | Question 1 is Business                                                           |
| Under the field                                | Prints on your delivery receipt.                                                                                                                          | Question 1 is Business                                                           |
| Question 2                                     | How will it come off the truck?                                                                                                                           | Freight cart                                                                     |
| Answer                                         | Loading dock                                                                                                                                              | Freight cart                                                                     |
| Answer                                         | Forklift on site                                                                                                                                          | Freight cart                                                                     |
| Answer                                         | Neither. Send a liftgate.                                                                                                                                 | Freight cart                                                                     |
| Under question 2                               | A liftgate lowers the pallet from the truck to the ground.                                                                                                | Freight cart                                                                     |
| Question 3                                     | Is it one of these places?                                                                                                                                | Freight cart, question 1 is not Residence                                        |
| Under question 3                               | School, church, military base, prison, farm, construction site, marina or pier, airport, or shared commissary kitchen. Carriers call this limited access. | Freight cart, question 1 is not Residence                                        |
| Answer                                         | No                                                                                                                                                        | Freight cart, question 1 is not Residence                                        |
| Answer                                         | Yes                                                                                                                                                       | Freight cart, question 1 is not Residence                                        |
| Beside an answer                               | No charge                                                                                                                                                 | Loading dock, Forklift on site, Business, No                                     |
| Beside an answer                               | \+ \$65                                                                                                                                                   | Neither. Send a liftgate.                                                        |
| Beside an answer                               | \+ \$95                                                                                                                                                   | Residence                                                                        |
| Beside an answer                               | \+ \$85                                                                                                                                                   | Yes                                                                              |
| Field label                                    | Receiving Hours (optional)                                                                                                                                | Freight cart                                                                     |
| Under the field                                | Not sure? The carrier confirms the time by phone.                                                                                                         | Freight cart                                                                     |
| Field label                                    | Delivery Instructions (optional)                                                                                                                          | Always                                                                           |
| Under the field                                | Up to 60 characters                                                                                                                                       | Always                                                                           |
| Button                                         | CONTINUE                                                                                                                                                  | Address, Shipping Method and Payment                                             |
| **Shipping Method**                            |                                                                                                                                                           |                                                                                  |
| Option                                         | Ground                                                                                                                                                    | Parcel cart                                                                      |
| Option                                         | 2-Day                                                                                                                                                     | Parcel cart, not Alaska or Hawaii                                                |
| Option                                         | LTL Freight                                                                                                                                               | Freight cart                                                                     |
| Under LTL Freight                              | Includes {charges}.                                                                                                                                       | One or more charges apply. Example: "Includes liftgate \$65 and residence \$95." |
| Under LTL Freight                              | No delivery charges added.                                                                                                                                | No charges apply                                                                 |
| Under LTL Freight                              | The carrier calls you to book a delivery time.                                                                                                            | Freight cart                                                                     |
| Option                                         | Showroom Pickup – choose a showroom                                                                                                                       | Always. No change                                                                |
| Button under E-210                             | TRY AGAIN                                                                                                                                                 | Rate service gives no answer                                                     |
| **Payment**                                    |                                                                                                                                                           |                                                                                  |
| Option                                         | Credit Card                                                                                                                                               | Accounts with approved terms only                                                |
| Option                                         | Net 30 Terms                                                                                                                                              | Accounts with approved terms only                                                |
| Field label                                    | Card Number                                                                                                                                               | Paying by card                                                                   |

… (the rest is in the original file)
