# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_sign\_in\_and\_code.png

[Open the file](inputs/01_sign_in_and_code.png) · picture, 34 KB

Picture, 1920 x 900 pixels (34 KB).

## 02\_home.png

[Open the file](inputs/02_home.png) · picture, 80 KB

Picture, 1920 x 1230 pixels (80 KB).

## 03\_quick\_order.png

[Open the file](inputs/03_quick_order.png) · picture, 64 KB

Picture, 1920 x 1110 pixels (64 KB).

## 04\_checkout\_over\_limit.png

[Open the file](inputs/04_checkout_over_limit.png) · picture, 79 KB

Picture, 1920 x 1140 pixels (79 KB).

## 05\_approve\_order.png

[Open the file](inputs/05_approve_order.png) · picture, 73 KB

Picture, 1920 x 1080 pixels (73 KB).

## 06\_edit\_user.png

[Open the file](inputs/06_edit_user.png) · picture, 65 KB

Picture, 1920 x 1140 pixels (65 KB).

## TradeDesk\_5.0\_release\_workbook.xlsx

[Open the file](inputs/TradeDesk_5.0_release_workbook.xlsx) · Excel workbook, 15 KB

**Sheet: Changes**

| TradeDesk 5.0 changes. Live Monday, March 23, 2026. M. Friedman, updated 3/16/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ID | Area | Type | What it does in 5.0 | How 4.3 did it | Who sees it | Status |
| TD-1102 | Sign-in | Changed | Sign in with your work email address. Usernames are gone. | Username, e.g. NHANSON | Customers | In 5.0 |
| TD-1103 | Sign-in | New | After the password, TradeDesk asks for a 6-digit code. It is sent by email; "Text me instead" sends it to the mobile number on the user's profile. Code expires in 10 minutes. "Trust this device for 30 days" skips the code on that device for 30 days. | No code | Customers | In 5.0 |
| TD-1104 | Sign-in | Changed | Passwords need at least 12 characters. No number or symbol rule any more. Anyone whose current password is shorter is asked to set a new one the first time they sign in to 5.0. | 8 characters with a number | Customers | In 5.0 |
| TD-1107 | Sign-in | Changed | 5 wrong passwords lock the account for 15 minutes. It unlocks by itself. "Forgot password?" also unlocks it right away. | 3 tries, then call the branch | Customers | In 5.0 |
| TD-1110 | Sign-in | Changed | Signed out after 30 minutes without activity. Cart is kept. | 15 minutes, cart kept | Customers | In 5.0 |
| TD-1121 | Navigation | Changed | Top tabs replaced by a menu down the left side: Home, Quick order, Products, Orders, Approvals, Quotes, Saved lists, Invoices, Company settings. People only see the pages their role can use. On a phone the menu is behind the Menu button, top left. | Tabs across the top | Customers | In 5.0 |
| TD-1122 | Navigation | Changed | My Account menu is gone. Profile (name, mobile number, password) and Sign out are under your name, top right. Users moved to Company settings. | My Account menu | Customers | In 5.0 |
| TD-1124 | Approvals | New | Order approvals. A buyer's order over their order limit, and every order from a requester, goes to the account's approvers instead of to us. All approvers who can approve that amount get an email; the first one to act decides it. You can't approve your own order. No decision in 5 business days = … | Did not exist | Customers | In 5.0 |
| TD-1130 | Quick order | Changed | Quick Order Pad renamed Quick order. 100 lines per order. You can paste a list (one item per line: item number, comma or tab, quantity) or upload a CSV with two columns, Item number and Quantity. Lines with errors stay put in red; the good lines still go to the cart. | 25 lines, typing only | Customers | In 5.0 |
| TD-1131 | Saved lists | Renamed | Templates are now Saved lists. Existing templates move over by themselves with the same names. New: a list can be shared with everyone on the account. | Templates, private only | Customers | In 5.0 |
| TD-1140 | Checkout | Changed | Checkout is one page with three parts: How do you want it?, Job and PO, Review. Button reads "Place order", or "Submit for approval" when the order needs approval. | 4 pages | Customers | In 5.0 |
| TD-1141 | Checkout | Renamed | Will Call = Branch pickup. Carondelet Truck = Local delivery. UPS / Freight = Carrier shipping. See Delivery tab for times and charges, some of which changed. |   | Customers | In 5.0 |
| TD-1143 | Checkout | New | Account admin can make the PO number required for the whole account. Off by default. | PO always optional | Customers | In 5.0 |
| TD-1144 | Checkout | New | Warning when the same PO number was used on this account in the last 90 days. Warning only, the order can still go in. |   | Customers | In 5.0 |
| TD-1145 | Checkout | New | Punchout from contractor accounting systems. |   | Customers | Moved to 5.1 |
| TD-1150 | Orders | Renamed | New order status names. See Statuses tab. |   | Customers | In 5.0 |
| TD-1151 | Orders | Changed | Order history goes back 24 months. | 12 months | Customers | In 5.0 |
| TD-1152 | Orders | New | Start a return online within 30 days of the order being completed. Unused, in original packaging. Special-order items can't be returned online; call the branch. | Call the branch | Customers | In 5.0 |
| TD-1156 | Orders | New | Text message alerts when an order status changes. (Email alerts are unchanged.) |   | Customers | Moved to 5.1 |
| TD-1160 | Users | Changed | Four roles. Field User is now Requester and can put orders together and submit them for approval. Accounts payable is new. See Roles tab. Existing Field Users become Requesters on go-live. | Account Admin, Buyer, Field User | Customers | In 5.0 |
| TD-1161 | Users | New | Order limit for each buyer. Limit is compared with the order total before tax, delivery included. Existing buyers start with no limit until an admin sets one. |   | Customers | In 5.0 |
| TD-1162 | Users | New | "Show prices" switch for requesters. Off by default. |   | Customers | In 5.0 |
| TD-1163 | Users | Changed | Admins invite users by email. Invitation link is good for 7 days and can be resent. | Admin set a temporary password | Customers | In 5.0 |
| TD-1170 | Invoices | Changed | Pay by bank account (ACH) or by card. Card payments up to \$5,000.00 each. No fee for either. | ACH only | Customers | In 5.0 |
| TD-1171 | Invoices | Removed | "Mail me a statement" is gone. Download a PDF statement for any month in the last 24. | Statement request link | Customers | In 5.0 |
| TD-1175 | Quotes | No change | Works as before. Requested from the cart, good for 30 days. Now in the left menu. |   | Customers | In 5.0 |
| TD-1176 | Products | No change | Search works as before. Stock by branch still shown on the product page. |   | Customers | In 5.0 |
| TD-1180 | Platform | Changed | Supported: current and previous version of Chrome, Edge, Firefox and Safari. Internet Explorer mode no longer works. | IE mode in Edge allowed | Customers | In 5.0 |
| TD-1190 | Platform | Changed | Product images served from CDN, 24h cache. |   | Internal | In 5.0 |
| TD-1191 | Service desk | New | "View as customer" for service reps. Session is logged. |   | Internal | In 5.0 |
| TD-1192 | Quick order | Removed | Print Fax Form removed. Branch fax lines go off March 31. |   | Customers | In 5.0 |

**Sheet: Flows**

| Click paths, button names as on screen |   |   |
|---|---|---|
| Task | Who | Steps |
| Reset a password | Anyone | 1. Sign-in page: Forgot password?<br>2. Enter email, Send link.<br>3. Open the email within 1 hour, enter a new password twice, Save password. |
| Submit an order for approval | Buyer over limit, Requester | 1. Cart: Check out.<br>2. Fill in the page as usual. Notice in Review says it needs approval.<br>3. Submit for approval. Order shows in Orders as Awaiting approval.<br>4. Email comes when it is approved or sent back. |
| Approve or send back | Approver | 1. Open Approvals, or the link in the email.<br>2. Open the order.<br>3. Approve order, or type a note and Send back.<br>Approvers can't change lines or quantities. |
| Fix an order that was sent back | Person who ordered | 1. Orders, open the order marked Sent back. The note is at the top.<br>2. Edit and resubmit. Items go back in the cart.<br>3. Make the change, Check out again. Same order number is kept. |
| Withdraw an order that is waiting | Person who ordered | 1. Orders, open the order.<br>2. Cancel order. Only while it is Awaiting approval. After that call the branch. |
| Save and share a list | Admin, Buyer (Requesters can save, not share) | 1. Quick order or cart: Save as list. Name it, Save.<br>2. Saved lists, open the list, Share with company.<br>Use it: open the list, change quantities, Add all to cart. |
| Start a return | Admin, Buyer | 1. Orders, open the Completed order.<br>2. Start a return.<br>3. Tick items, enter quantity, pick a reason.<br>4. Pick Bring to branch or Driver pickup.<br>5. Submit return. You get a return number starting RA-. Write it on the box. |
| Pay invoices | Admin, Buyer, Accounts payable | 1. Invoices, tick the invoices.<br>2. Pay selected.<br>3. Pick Bank account or Card.<br>4. Pay now. Receipt goes to your email. |
| Download a statement | Admin, Buyer, Accounts payable | 1. Invoices, Statements.<br>2. Pick a month, Download PDF. |
| Invite a user | Admin | 1. Company settings, Users, Invite user.<br>2. Name, email, role. Order limit if buyer.<br>3. Send invitation. |
| Change or remove a user | Admin | 1. Company settings, Users, click the name.<br>2. Change role, order limit or switches, Save changes.<br>3. To remove: Deactivate user. Their orders stay in the history. |
| Require a PO number | Admin | 1. Company settings, Ordering rules.<br>2. Turn on Require a PO number on every order. Save changes. |

**Sheet: Roles**

| Who can do what in 5.0 |   |   |   |   |
|---|---|---|---|---|
| Task | Account admin | Buyer | Requester | Accounts payable |
| Search products and see stock | Yes | Yes | Yes | No |
| See prices | Yes | Yes | Only if Show prices is on | On invoices only |
| Place orders | Yes, no limit | Yes, up to order limit. Over the limit goes to an approver | Every order goes to an approver | No |
| Approve orders | Yes, any amount | Only if Can approve orders is on, up to own order limit | No | No |
| Request quotes | Yes | Yes | No | No |
| Save lists | Yes | Yes | Yes | No |
| Share lists with the company | Yes | Yes | No | No |
| See orders | All on the account | All on the account | Own orders only | All on the account |
| Start returns | Yes | Yes | No | No |
| See and pay invoices | Yes | Yes | No | Yes |
| Manage users and company settings | Yes | No | No | No |

**Sheet: Statuses**

| Order statuses |   |   |
|---|---|---|
| 5.0 name | 4.3 name | Meaning |
| Awaiting approval | (new) | An approver on the customer's account has to approve it. We have not received it yet. |
| Sent back | (new) | Approver sent it back, or 5 business days passed. Needs a change or a resubmit. |
| Processing | Pending / In Process | We have the order and are pulling it. |
| Ready for pickup | Will Call Ready | At the branch counter. Held 5 business days. |
| Out for delivery | On Truck | On our truck today. |
| Shipped | Shipped | With the carrier. Tracking number is on the order page. |
| Completed | Invoiced | Picked up or delivered, and invoiced. |
| Canceled | Cancelled | Canceled. Nothing is billed. |
| Backordered (on a line, not the order) | B/O | That item is out of stock. Rest of the order goes ahead; expected date shown on the line. |

**Sheet: Delivery**

| Delivery choices, cutoffs are Monday to Friday, for items in stock |   |   |   |   |   |
|---|---|---|---|---|---|
| 5.0 name | 4.3 name | Order by | When | Charge | What changed |
| Branch pickup | Will Call | 3:00 p.m. | About 2 hours. After 3:00 p.m., ready at 6:30 a.m. next business day. | Free | Was 1:00 p.m. cutoff, ready in about 4 hours |
| Local delivery | Carondelet Truck | 4:00 p.m. | Next business day. Within 40 miles of a branch. | Free over \$500.00, otherwise \$35.00 | Was 2:00 p.m. cutoff; free over \$300.00, otherwise \$25.00 |
| Carrier shipping | UPS / Freight | 2:00 p.m. | Ships same business day. Freight is shown before you order. | Carrier rate | No change to cutoff |

**Sheet: Messages**

| Messages customers can see |   |   |
|---|---|---|
| Message on screen | When it shows | What to do |
| That email and password don't match. | Wrong email or password, or still typing the old username | Use your email, not your old username. Forgot password? if needed. |
| Your account is locked for 15 minutes. | 5 wrong passwords | Wait, or use Forgot password? |
| That code has expired. Send a new one. | Code older than 10 minutes | Send a new code. Only the newest code works. |
| We can't find item \[number\]. Check the number or search for it. | Quick order line doesn't match an item | Common cause is the letter O for a zero. Try search. |
| This file has more than 100 lines. | CSV or pasted list too long | Split it in two and add each to the cart. |
| Enter a PO number to continue. | Admin has made PO required | Type the PO. Your admin controls this rule. |
| PO \[number\] was used on order \[number\]. | Same PO in last 90 days | OK to continue if you meant it. |
| This order is over your \[amount\] order limit. | Total above buyer's limit | Submit for approval, or ask your admin to change the limit. |
| Nobody on your account can approve this order. | Only happens if no active admin | Call the help line. |
| This order has already been decided. | Another approver got there first | Nothing to do. |
| Card payments are limited to \$5,000.00. | Card payment too large | Pay by bank account, or pay fewer invoices at a time. |
| This link has expired. | Invitation older than 7 days, or password link older than 1 hour | Ask your admin to resend the invitation, or use Forgot password? again. |

## TradeDesk\_Customer\_Guide\_4.3\_Rev6.docx

[Open the file](inputs/TradeDesk_Customer_Guide_4.3_Rev6.docx) · Word document, 133 KB

TD-UG-01, Rev 6, August 2024

Contents

[1. Before you start 2](#before-you-start)

[2. Log in 2](#log-in)

[3. The Home page 2](#the-home-page)

[4. Find products 3](#find-products)

[5. Order with the Quick Order Pad 3](#order-with-the-quick-order-pad)

[6. Templates 4](#templates)

[7. Check out 4](#check-out)

[8. Quotes 5](#quotes)

[9. Track your orders 6](#track-your-orders)

[10. Invoices and payments 6](#invoices-and-payments)

[11. Manage users 6](#manage-users)

[12. Messages and what to do 7](#messages-and-what-to-do)

[13. Get help 7](#get-help)

#### 1. Before you start

TradeDesk is the online ordering site for Carondelet Supply trade accounts. Use it to check stock and your prices, place orders, get quotes, and pay invoices at any hour.

Go to **tradedesk.carondeletsupply.com**. You need:

- A Carondelet Supply trade account. If you don't have one, ask at any branch counter.

- A username. Your account admin or your branch sets this up.

- Chrome, Edge, Firefox, or Safari. Internet Explorer mode in Edge also works.

##### How to read this guide

Words in **bold** are the names of tabs, buttons, and boxes as they appear on the screen. The black numbers on each picture match the table under it.

#### 2. Log in

1.  Go to tradedesk.carondeletsupply.com.

2.  Enter your **Username** and **Password**.

3.  Click **Log In**.

Passwords need at least 8 characters, including one number. After three wrong tries your account locks. Call your branch to unlock it.

TradeDesk logs you out after 15 minutes without activity. Anything in your cart is still there when you log back in.

##### Change your password

1.  Point to **My Account**, top right, and click **Change Password**.

2.  Enter your old password, then the new one twice.

3.  Click **Save**.

Forgot it? Call your branch. They will give you a temporary password over the phone.

#### 3. The Home page

You land on the Home page after you log in.

(picture: TradeDesk 4.3 Home page with tabs across the top, a table of three recent orders, and a My Branch box on the right.)

Figure 1. The Home page

| **No.** | **What it is**                                                                           |
|---------|------------------------------------------------------------------------------------------|
| 1       | Tabs. Click one to change pages.                                                         |
| 2       | **My Account** menu. Change your password or, if you are an account admin, manage users. |
| 3       | Your three latest orders with their status. Click an order number to open it.            |
| 4       | **My Branch**. The branch whose stock you see and where Will Call orders go.             |

#### 4. Find products

1.  Type an item number, manufacturer part number, or name in the search box on the **Products** tab.

2.  Click a product to open its page. You see your price, and the stock at each branch.

3.  Enter a quantity and click **Add to Cart**.

If the branch shows 0, look at the list below it. Any branch can transfer stock, usually by the next business day.

#### 5. Order with the Quick Order Pad

The Quick Order Pad is the fastest way to order when you know the item numbers. It holds 25 lines.

(picture: Quick Order Pad with two lines filled in and buttons for Add to Cart, Save as Template, and Print Fax Form.)

Figure 2. The Quick Order Pad

| **No.** | **What it is**                                             |
|---------|------------------------------------------------------------|
| 1       | **Item \#**. Carondelet item number, with the dash.        |
| 2       | **Qty**. Number of selling units.                          |
| 3       | **Add to Cart**. Moves every line to your cart.            |
| 4       | **Save as Template**. Keeps the list to use again.         |
| 5       | **Print Fax Form**. Prints the list to fax to your branch. |

1.  Click the **Order Pad** tab.

2.  Type an item number and a quantity on each line. The description fills in when you leave the box.

3.  Click **Add to Cart**.

#### 6. Templates

Save a template for jobs you do over and over, such as a water heater swap. Templates are private to the person who made them.

1.  Fill in the Quick Order Pad.

2.  Click **Save as Template**, type a name, and click **OK**.

3.  To use it later, click the **Templates** tab, then the name, then **Add to Cart**.

#### 7. Check out

Checkout has four pages: Shipping, Job Info, Review, and Confirm.

(picture: First checkout page with choices for Will Call, Carondelet Truck, and UPS or freight, a Ship To box, and a Next button.)

Figure 3. Checkout page 1, Shipping

| **No.** | **What it is**                                           |
|---------|----------------------------------------------------------|
| 1       | Pick Will Call, our truck, or UPS / freight.             |
| 2       | **Ship To**. Pick a job address. Not used for Will Call. |
| 3       | **Next \>\>**. Goes to Job Info.                         |

1.  Click **Cart**, then **Checkout**.

2.  On **Shipping**, pick how you want the order and click **Next \>\>**.

3.  On **Job Info**, pick a job and enter a PO number if you use them. Click **Next \>\>**.

4.  On **Review**, check the items and the total. Click **Next \>\>**.

5.  On **Confirm**, click **Submit Order**. You see an order number starting with W-, and we email you a copy.

The total does not include tax. Tax is added on your invoice.

##### Delivery choices

| **Choice**       | **Order by** | **When you get it**                            | **Charge**                            |
|------------------|--------------|------------------------------------------------|---------------------------------------|
| Will Call        | 1:00 p.m.    | Ready in about 4 hours. Held 5 business days.  | Free                                  |
| Carondelet Truck | 2:00 p.m.    | Next business day, within 40 miles of a branch | Free over \$300.00, otherwise \$25.00 |
| UPS / Freight    | 2:00 p.m.    | Ships the same business day                    | Carrier rate, shown on Review         |

Times are Monday to Friday, for items in stock.

#### 8. Quotes

Ask for a quote when you need a price on a large quantity or a special-order item. Quotes are good for 30 days.

1.  Put the items in your cart.

2.  Click **Request Quote** and type anything we should know, such as the job and the date you need it.

3.  We email you when the quote is ready, usually within one business day.

4.  Click the **Quotes** tab, open the quote, and click **Order This Quote**.

#### 9. Track your orders

The **Orders** tab lists every order on your account for the last 12 months. Search by order number, PO, or job. Click an order number to see its lines.

| **Status**      | **What it means**                                            |
|-----------------|--------------------------------------------------------------|
| Pending         | We have your order but have not started on it.               |
| In Process      | We are pulling your order.                                   |
| Will Call Ready | Your order is at the branch counter.                         |
| On Truck        | Your order is on our truck today.                            |
| Shipped         | Your order is with UPS or a freight carrier.                 |
| Invoiced        | You have the order and we have billed it.                    |
| Cancelled       | The order was cancelled. Nothing is billed.                  |
| B/O (on a line) | That item is out of stock. The rest of the order goes ahead. |

We email you when your order is ready at Will Call, on the truck, or shipped.

##### Order the same thing again

Open the order and click **Reorder**. The items go to your cart at today's prices.

##### Return something

Call the branch you ordered from. Have your order number ready.

#### 10. Invoices and payments

Account admins and buyers can see and pay invoices.

1.  Click the **Invoices** tab.

2.  Tick each invoice you want to pay and click **Pay Selected**.

3.  Pick your bank account, or click **Add Bank Account**.

4.  Click **Pay Now**.

We take payment by bank account (ACH) only. For a paper statement, click **Mail Me a Statement**.

#### 11. Manage users

Only account admins can do this.

(picture: My Account Users page listing three users with their role, whether they are active, an Edit link for each, and an Add User button.)

Figure 4. The Users page

| **No.** | **What it is**                                   |
|---------|--------------------------------------------------|
| 1       | **Role**. See the table below.                   |
| 2       | **Edit**. Change the role, or turn the user off. |
| 3       | **Add User**. Opens a blank form.                |

| **Role**      | **Can do**                                                       |
|---------------|------------------------------------------------------------------|
| Account Admin | Everything, including users and payments                         |
| Buyer         | Search, order, get quotes, pay invoices                          |
| Field User    | Search products and build templates. Cannot see prices or order. |

1.  Point to **My Account** and click **Users**.

2.  Click **Add User**.

3.  Enter a username, name, email, role, and temporary password.

4.  Click **Save**. Tell the person their username and temporary password.

When someone leaves your company, click **Edit** next to their name and clear **Active** the same day.

#### 12. Messages and what to do

| **Message**                          | **What to do**                                                                  |
|--------------------------------------|---------------------------------------------------------------------------------|
| Invalid username or password         | Check caps lock and try again. You have three tries.                            |
| Account locked. Contact your branch. | Call your branch to unlock it.                                                  |
| Item \# not on file                  | Check the number, including the dash. Or search on the Products tab.            |
| Max lines exceeded                   | The Quick Order Pad holds 25 lines. Add these to your cart, then start another. |
| Session expired                      | Log in again. Your cart is still there.                                         |

#### 13. Get help

TradeDesk help line: **314-555-0142**, Monday to Friday, 7:00 a.m. to 4:30 p.m.

Email: **tradedesk@carondeletsupply.com**

For stock, deliveries, and returns, call your branch. All branches are open Monday to Friday 6:00 a.m. to 5:00 p.m. and Saturday 7:00 a.m. to noon.

| **Branch**         | **Address**                             | **Phone**    | **Fax**      |
|--------------------|-----------------------------------------|--------------|--------------|
| Vandeventer (main) | 3350 S. Vandeventer Ave., St. Louis, MO | 314-555-0110 | 314-555-0111 |
| North Broadway     | 8120 N. Broadway, St. Louis, MO         | 314-555-0114 | 314-555-0115 |
| Fenton             | 1475 Horan Dr., Fenton, MO              | 636-555-0118 | 636-555-0119 |
| St. Peters         | 620 Salt River Ct., St. Peters, MO      | 636-555-0122 | 636-555-0123 |
| Arnold             | 2260 Tenbrook Rd., Arnold, MO           | 636-555-0126 | 636-555-0127 |
| Belleville         | 5311 W. Main St., Belleville, IL        | 618-555-0130 | 618-555-0131 |
| Granite City       | 1904 Nameoki Rd., Granite City, IL      | 618-555-0134 | 618-555-0135 |

##### Revision history

| **Rev** | **Date**    | **TradeDesk** | **What changed**                            |
|---------|-------------|---------------|---------------------------------------------|
| 4       | March 2022  | 4.0           | New guide for the rebuilt site              |
| 5       | June 2023   | 4.2           | Added quotes. New Invoices section.         |
| 6       | August 2024 | 4.3           | Field User role. Granite City branch added. |
