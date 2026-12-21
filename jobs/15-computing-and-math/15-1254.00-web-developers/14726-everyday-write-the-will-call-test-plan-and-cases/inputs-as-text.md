# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Branch\_Table\_and\_Calendar.xlsx

[Open the file](inputs/Branch_Table_and_Calendar.xlsx) · Excel workbook, 8 KB

**Sheet: Branches**

| Branch table, as loaded on staging November 3, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Hours are counter hours, Central time. Branch operations owns this table (L. Burton). |   |   |   |   |   |   |   |   |   |   |
| Tax rates are fixed values for staging, so totals come out the same every time. They are not the live rates. |   |   |   |   |   |   |   |   |   |   |
| No. | Branch | Street | City | Counter phone | Mon to Fri | Saturday | Sunday | Will Call | Tax rate (staging) | Note |
| 01 | Pulaski | 4148 S Pulaski Rd | Chicago, IL 60632 | (773) 555-0110 | 6:30 AM to 5:00 PM | 7:00 AM to 12:00 PM | Closed | Y | 0.1025 |   |
| 02 | Elston | 2735 N Elston Ave | Chicago, IL 60647 | (773) 555-0124 | 6:00 AM to 4:30 PM | 7:00 AM to 12:00 PM | Closed | Y | 0.1025 |   |
| 03 | Cicero | 5921 W Ogden Ave | Cicero, IL 60804 | (708) 555-0131 | 6:30 AM to 5:00 PM | Closed | Closed | Y | 0.1075 |   |
| 04 | Skokie | 8130 Lawndale Ave | Skokie, IL 60076 | (847) 555-0146 | 7:00 AM to 5:00 PM | 8:00 AM to 1:00 PM | Closed | Y | 0.1025 |   |
| 05 | Elk Grove Showroom | 1260 Higgins Rd | Elk Grove Village, IL 60007 | (847) 555-0152 | 9:00 AM to 5:00 PM | 10:00 AM to 2:00 PM | Closed | N | 0.1 | Showroom only, no will call counter |
| 06 | Joliet | 1415 Plainfield Rd | Joliet, IL 60435 | (815) 555-0163 | 6:30 AM to 4:30 PM | 7:00 AM to 12:00 PM | Closed | Y | 0.0875 |   |
| 07 | Hammond | 7020 Calumet Ave | Hammond, IN 46324 | (219) 555-0177 | 6:30 AM to 5:00 PM | Closed | Closed | Y | 0.07 | Central time, same as the rest |
| 08 | Waukegan | 2208 Grand Ave | Waukegan, IL 60085 | (847) 555-0189 | 7:00 AM to 4:00 PM | Closed | Closed | N | 0.085 | Will call planned for spring 2027 |
| 90 | Bedford Park DC | 6600 W 73rd St | Bedford Park, IL 60638 |   | No counter | No counter | No counter | N |   | Warehouse. Transfers leave here overnight. |

**Sheet: Calendar**

| Holidays and short days, November 2026 to January 2027 |   |   |   |   |
|---|---|---|---|---|
| Any date not listed runs on normal hours. The DC works Monday to Friday. |   |   |   |   |
| Saturday, November 28, December 26 and January 2 are normal Saturdays. |   |   |   |   |
| Date | Day | Occasion | Branch counters | DC |
| 2026-11-11 | Wednesday | Veterans Day | Normal hours | Open |
| 2026-11-26 | Thursday | Thanksgiving | Closed | Closed |
| 2026-11-27 | Friday | Day after Thanksgiving | 7:00 AM to 12:00 PM, every will call branch | Closed |
| 2026-12-24 | Thursday | Christmas Eve | Close at 12:00 PM, normal opening time | Closed |
| 2026-12-25 | Friday | Christmas Day | Closed | Closed |
| 2026-12-31 | Thursday | Year-end count | Close at 12:00 PM, normal opening time | Closed |
| 2027-01-01 | Friday | New Year's Day | Closed | Closed |

## R4.9\_Quote\_to\_Order\_Test\_Cases.xlsx

[Open the file](inputs/R4.9_Quote_to_Order_Test_Cases.xlsx) · Excel workbook, 14 KB

**Sheet: Cases**

| R4.9 Quote to Order: test cases |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First pass is on Chrome, Windows. Set B is repeated on every full-pass browser, set S on every smoke browser (see plan, section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Priority 1: an order, a price or an account is wrong if this fails. Priority 2: the customer is blocked or confused but can get through. Priority 3: minor. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Req | Title | Priority | Set | Setup and test data | Steps | Expected result | Est. min | Tester | Date run | Result | Notes | Defect |
| 49-01 | QO-01 | My Quotes lists open quotes | 1 | B, S | Sign in as brannigan.admin. Test clock Mon, Jun 1, 2026 9:00 AM. | 1. Open Account, My Quotes. | Q-20418, Q-20431 and Q-20440 are listed, newest first, each with date, expiry date and total. Q-20418 shows expiry Jun 12, 2026 and total \$1,116.00. | 6 | Kelly | 2026-06-01 | Pass |   |   |
| 49-02 | QO-01 | Quotes from another account are not shown | 1 |   | Sign in as trilake.admin. | 1. Open My Quotes.<br>2. Paste the address of Brannigan quote Q-20418 into the browser. | 1. Only Tri-Lake quotes are listed.<br>2. "We can't find that quote." No Brannigan details appear. | 8 | Mary | 2026-06-01 | Pass |   |   |
| 49-03 | QO-01 | Account with no quotes | 3 |   | Sign in as calumet.admin. | 1. Open My Quotes. | "You have no open quotes." and a "Request a quote" link. | 4 | Mary | 2026-06-01 | Pass |   |   |
| 49-04 | QO-02 | Order a whole quote, bill to account | 1 | B, S | brannigan.admin, quote Q-20418 (60 x BV-075-LF at \$18.60 quoted). | 1. Open Q-20418.<br>2. Press Order this quote.<br>3. Continue through checkout, Delivery, Bill to my account.<br>4. Press Place Order. | 2. Cart holds 60 x BV-075-LF at \$18.60, subtotal \$1,116.00.<br>3. Delivery charge \$0.00.<br>4. Confirmation shows a 9-million order number and "From quote Q-20418". | 12 | Kelly | 2026-06-01 | Pass |   |   |
| 49-05 | QO-02 | Order a quote with items already in the cart | 2 |   | brannigan.admin. Put 1 x WAX-STD in the cart first. Quote Q-20431. | 1. Open Q-20431, press Order this quote.<br>2. Choose Keep both. | 1. Box asks "Keep both" or "Replace cart".<br>2. Cart has WAX-STD and the quote lines. | 8 | Kelly | 2026-06-01 | Pass |   |   |
| 49-06 | QO-02 | Replace the cart with a quote | 2 |   | As above. | 1. Open Q-20431, press Order this quote.<br>2. Choose Replace cart. | Cart has the quote lines only. WAX-STD is gone. | 6 | Kelly | 2026-06-01 | Pass |   |   |
| 49-07 | QO-02 | Discontinued item on a quote | 2 |   | trilake.admin, quote Q-20427 (one line discontinued since quoting). | 1. Open Q-20427, press Order this quote. | Discontinued line is marked "No longer available" and left out. Other lines go to the cart. | 8 | Mary | 2026-06-01 | Fail | Whole quote refused, no message | WEB-1131 |
| 49-08 | QO-03 | Order some lines of a quote | 1 | B | brannigan.admin, quote Q-20440 (4 lines). | 1. Open Q-20440.<br>2. Untick lines 2 and 4.<br>3. Press Order selected lines.<br>4. Place the order.<br>5. Go back to Q-20440. | 3. Only lines 1 and 3 in the cart.<br>5. Lines 1 and 3 show Ordered. Lines 2 and 4 can still be ordered. | 12 | Kelly | 2026-06-02 | Pass |   |   |
| 49-09 | QO-03 | Lower a quantity on a quote line | 1 |   | brannigan.admin, Q-20431 line 1 (quoted qty 20). | 1. Change line 1 to 12.<br>2. Press Order selected lines and place the order.<br>3. Reopen the quote. | 1. Line total follows the quantity.<br>3. Line 1 shows 8 left. | 10 | Kelly | 2026-06-02 | Pass |   |   |
| 49-10 | QO-03 | Quantity above the quoted quantity | 2 |   | brannigan.admin, Q-20418 line 1 (quoted qty 60). | 1. Enter 61. Press Order selected lines.<br>2. Enter 60. Press it again. | 1. "You can order up to 60 at this price." Nothing goes to the cart.<br>2. Cart has 60. | 8 | Kelly | 2026-06-02 | Pass |   |   |
| 49-11 | QO-03 | Zero, blank and letters in quantity | 3 |   | As above. | 1. Enter 0. 2. Clear the box. 3. Type abc. Press Order selected lines each time. | 0 leaves the line out. Blank and abc show "Enter a whole number." | 6 | Kelly | 2026-06-02 | Pass |   |   |
| 49-12 | QO-04 | Last day of a quote | 1 |   | brannigan.admin, Q-20418 (expires Jun 12). Test clock Fri, Jun 12, 2026 11:59 PM. | 1. Open Q-20418. | Order this quote is available. | 5 | Mary | 2026-06-02 | Pass |   |   |
| 49-13 | QO-04 | Day after a quote expires | 1 | B | brannigan.admin, Q-20418. Test clock Sat, Jun 13, 2026 12:00 AM. | 1. Open Q-20418.<br>2. Press Ask us to re-quote. | 1. Status Expired, no order button.<br>2. "Thanks, we'll be in touch." Mail to quotes desk lands in the staging inbox. | 7 | Mary | 2026-06-02 | Fail | Order button still there until 5:00 AM. UTC time read as local, per Kwame | WEB-1132 |
| 49-14 | QO-04 | Quote expires while in the cart | 2 |   | brannigan.admin, Q-20418 in cart. Test clock Jun 12, then Jun 13. | 1. With the quote in the cart, move the test clock to Jun 13.<br>2. Open the cart. | "This quote has expired. Prices are now your account prices." Prices change. | 10 | Mary | 2026-06-02 | Pass |   |   |
| 49-15 | QO-05 | Quoted price holds when list price changes | 1 |   | trilake.admin, Q-20427. Jonathan raises WH40-NG to \$640.00 in the ERP simulator beforehand. | 1. Order the quote.<br>2. Check the cart price of WH40-NG. | Cart shows the quoted \$589.00, not \$640.00. | 10 | Mary | 2026-06-03 | Pass |   |   |
| 49-16 | QO-05 | Extra quantity of a quoted item | 2 |   | trilake.admin, Q-20427 in cart. | 1. From the catalog, add 1 more WH40-NG. | Separate cart line at account price. Quote line is unchanged. | 8 | Mary | 2026-06-03 | Pass |   |   |
| 49-17 | QO-06 | PO number and job name carry over | 1 | B | trilake.admin, Q-20436 (PO TL-8841, job Lee St). | 1. Order the quote.<br>2. Go to review. | PO number TL-8841 and job name Lee St are filled in and can be edited. | 8 | Mary | 2026-06-03 | Pass |   |   |
| 49-18 | QO-06 | PO required and none on the quote | 2 |   | trilake.admin, Q-20427 (no PO). | 1. Order the quote.<br>2. Leave PO blank, press Continue. | "Enter a PO number. Your account requires one." | 6 | Mary | 2026-06-03 | Pass |   |   |
| 49-19 | QO-07 | Buyer at the order limit | 1 |   | brannigan.buyer (limit \$1,500.00), Q-20445 total \$1,500.00. | 1. Order the quote.<br>2. Go to review. | Place Order is available. | 8 | Kelly | 2026-06-03 | Pass |   |   |
| 49-20 | QO-07 | Buyer over the order limit | 1 | B | brannigan.buyer, Q-20446 total \$1,502.15. | 1. Order the quote.<br>2. Go to review. | Place Order is off. "This order is over your limit. Ask an admin on your account to order it." | 8 | Kelly | 2026-06-03 | Pass |   |   |
| 49-21 | QO-07 | View-only user | 2 |   | brannigan.view. | 1. Open Q-20431. | Quote can be read. No order button. | 4 | Kelly | 2026-06-03 | Pass |   |   |
| 49-22 | QO-08 | Status after ordering part, then the rest | 2 |   | brannigan.admin, Q-20440 as left by 49-08 (same day). | 1. Look at the status in My Quotes.<br>2. Order lines 2 and 4.<br>3. Look again. | 1. Partly ordered.<br>3. Ordered, and no order button. | 10 | Kelly | 2026-06-02 | Fail | Stays Partly ordered until the page is reloaded twice | WEB-1134 |
| 49-23 | RG | WEB-0968: promo code survives sign-out | 2 |   | Any admin. | 1. Add a promo code. 2. Sign out. 3. Sign in as another account. | No promo code in the second account's cart. | 6 | Mary | 2026-06-04 | Pass |   |   |
| 49-24 | RG | WEB-0989: ship-to list cut off after 25 addresses | 2 |   | trilake.admin (31 addresses). | 1. Open the ship-to list in checkout. | All 31 show. | 5 | Mary | 2026-06-04 | Pass |   |   |
| 49-25 | RG | WEB-1021: delivery charge added twice | 1 |   | brannigan.admin, 10 x BV-075-LF. | 1. Go to review. 2. Change quantity to 9, then 10. | Delivery charge is \$35.00 throughout. | 6 | Mary | 2026-06-04 | Pass |   |   |
| 49-26 | RG | WEB-1038: double click on Place Order | 1 |   | brannigan.admin, any small cart. | 1. At review, double-click Place Order. 2. Open My Orders. | One order only. | 6 | Kelly | 2026-06-04 | Pass |   |   |
| 49-27 | RG | WEB-1052: cart emptied after time-out | 1 |   | Any admin, 3 items in cart. | 1. Leave it for 31 minutes. 2. Sign back in. | Cart still has 3 items. | 8 | Kelly | 2026-06-04 | Pass | Started it before lunch |   |
| 49-28 | RG | WEB-1067: tax on exempt account | 1 |   | wscs.admin, 5 x STRAP-34-100. | 1. In checkout change the ship-to. 2. Go to review. | Tax is \$0.00. | 6 | Mary | 2026-06-04 | Pass |   |   |
| 49-29 | RG | WEB-1083: delivery date lost on iPhone | 1 |   | iPhone, Safari. brannigan.admin. | 1. Pick a delivery date. 2. Go on to payment. 3. Go back. | Delivery date is still there. | 7 | Kelly | 2026-06-04 | Pass | Run on the iPhone |   |
| 49-30 | RG | WEB-1119: line total over 999 | 2 |   | brannigan.admin. | 1. Put 1,000 x ELB-12-90 in the cart. | Line total is \$950.00 straight away. | 4 | Kelly | 2026-06-04 | Pass |   |   |

**Sheet: Coverage**

| Requirement to case |   |   |   |
|---|---|---|---|
| Req | Requirement | Cases | Count |
| QO-01 | My Quotes list | 49-01, 49-02, 49-03 | 3 |
| QO-02 | Order a whole quote | 49-04, 49-05, 49-06, 49-07 | 4 |
| QO-03 | Order part of a quote | 49-08, 49-09, 49-10, 49-11 | 4 |
| QO-04 | Expired quotes | 49-12, 49-13, 49-14 | 3 |
| QO-05 | Quoted prices | 49-15, 49-16 | 2 |
| QO-06 | PO number and job name | 49-17, 49-18 | 2 |
| QO-07 | Order limits and roles | 49-19, 49-20, 49-21 | 3 |
| QO-08 | Quote status | 49-22 | 1 |
| RG | Regression (past defects) | 49-23, 49-24, 49-25, 49-26, 49-27, 49-28, 49-29, 49-30 | 8 |
| Total |   |   | 30 |

**Sheet: Browsers**

| Browser runs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Browser | Case | Title | Run by | Date run | Result | Notes |
| Edge, Windows | 49-01 | My Quotes lists open quotes | Kwame | 2026-06-04 | Pass |   |
| Edge, Windows | 49-04 | Order a whole quote, bill to account | Kwame | 2026-06-04 | Pass |   |
| Edge, Windows | 49-08 | Order some lines of a quote | Kwame | 2026-06-04 | Pass |   |
| Edge, Windows | 49-13 | Day after a quote expires | Kwame | 2026-06-04 | Fail | Same as WEB-1132 |
| Edge, Windows | 49-17 | PO number and job name carry over | Kwame | 2026-06-04 | Pass |   |
| Edge, Windows | 49-20 | Buyer over the order limit | Kwame | 2026-06-04 | Pass |   |
| Safari, iPhone | 49-01 | My Quotes lists open quotes | Zachary | 2026-06-03 | Pass |   |
| Safari, iPhone | 49-04 | Order a whole quote, bill to account | Zachary | 2026-06-03 | Pass |   |
| Safari, iPhone | 49-08 | Order some lines of a quote | Zachary | 2026-06-03 | Pass |   |
| Safari, iPhone | 49-13 | Day after a quote expires | Zachary | 2026-06-03 | Fail | Same as WEB-1132 |
| Safari, iPhone | 49-17 | PO number and job name carry over | Zachary | 2026-06-03 | Pass |   |
| Safari, iPhone | 49-20 | Buyer over the order limit | Zachary | 2026-06-03 | Pass |   |
| Chrome, Android | 49-01 | My Quotes lists open quotes | Zachary | 2026-06-03 | Pass |   |
| Chrome, Android | 49-04 | Order a whole quote, bill to account | Zachary | 2026-06-03 | Pass |   |
| Chrome, Android | 49-08 | Order some lines of a quote | Zachary | 2026-06-03 | Pass |   |
| Chrome, Android | 49-13 | Day after a quote expires | Zachary | 2026-06-03 | Fail | Same as WEB-1132 |
| Chrome, Android | 49-17 | PO number and job name carry over | Zachary | 2026-06-03 | Pass |   |
| Chrome, Android | 49-20 | Buyer over the order limit | Zachary | 2026-06-03 | Pass |   |
| Safari, Mac | 49-01 | My Quotes lists open quotes | Kwame | 2026-06-04 | Pass |   |
| Safari, Mac | 49-04 | Order a whole quote, bill to account | Kwame | 2026-06-04 | Pass |   |
| Safari, Mac | 49-08 | Order some lines of a quote | Kwame | 2026-06-04 | Pass |   |
| Safari, Mac | 49-13 | Day after a quote expires | Kwame | 2026-06-04 | Fail | Same as WEB-1132 |
| Safari, Mac | 49-17 | PO number and job name carry over | Kwame | 2026-06-04 | Pass |   |
| Safari, Mac | 49-20 | Buyer over the order limit | Kwame | 2026-06-04 | Pass |   |
| Chrome, Mac | 49-01 | My Quotes lists open quotes | Kwame | 2026-06-04 | Pass |   |
| Chrome, Mac | 49-04 | Order a whole quote, bill to account | Kwame | 2026-06-04 | Pass |   |
| Firefox, Windows | 49-01 | My Quotes lists open quotes | Kwame | 2026-06-04 | Pass |   |
| Firefox, Windows | 49-04 | Order a whole quote, bill to account | Kwame | 2026-06-04 | Pass |   |

**Sheet: Retests**

| Retests after fixes |   |   |   |   |
|---|---|---|---|---|
| Case | Defect | Date | Tester | Result |
| 49-07 | WEB-1131 | 2026-06-08 | Mary | Pass |
| 49-13 | WEB-1132 | 2026-06-08 | Mary | Pass |
| 49-22 | WEB-1134 | 2026-06-09 | Kelly | Pass (reran 49-08 first) |

## R4.9\_Quote\_to\_Order\_Test\_Plan.docx

[Open the file](inputs/R4.9_Quote_to_Order_Test_Plan.docx) · Word document, 40 KB

**Test Plan: R4.9 Quote to Order**

| Feature      | Quote to Order (WEB-1096)           |
|--------------|-------------------------------------|
| Version      | 1.1, May 27, 2026                   |
| Written by   | Kwame Ward                          |
| Cases        | R4.9_Quote_to_Order_Test_Cases.xlsx |
| Release date | Tuesday, June 16, 2026              |

#### 1. What we are testing

Customers with an open quote can turn all or part of it into an order on the website. We are testing that the right lines, quantities and quoted prices reach the order, that expired quotes cannot be ordered, and that nothing we already had in cart and checkout has broken.

#### 2. What we are not testing

- How the quotes desk writes a quote in the ERP. Nothing changed there.

- Load. A few dozen quotes a day is well inside what checkout already carries.

- Guest checkout. Quotes need a sign-in.

#### 3. How we are testing it

By hand, on staging, from written cases. There are 30 cases: 22 for the new feature and 8 regression cases. Kelly and Mary run the first pass on Chrome for Windows. The web team repeats the B and S cases on the other browsers.

House rule on regression: every Severity 1 and Severity 2 defect fixed in Cart or Checkout in the last 12 months gets one case, named with its defect number.

The unit tests run on every build and are not covered here.

| **Area**                       | **Cases** | **Priority 1** | **Minutes** |
|--------------------------------|-----------|----------------|-------------|
| My Quotes list (QO-01)         | 3         | 2              | 18          |
| Order a whole quote (QO-02)    | 4         | 1              | 34          |
| Order part of a quote (QO-03)  | 4         | 2              | 36          |
| Expired quotes (QO-04)         | 3         | 2              | 22          |
| Quoted prices (QO-05)          | 2         | 1              | 18          |
| PO number and job name (QO-06) | 2         | 1              | 14          |
| Order limits and roles (QO-07) | 3         | 2              | 20          |
| Quote status (QO-08)           | 1         | 0              | 10          |
| Regression (past defects)      | 8         | 5              | 48          |
| Total                          | 30        | 16             | 220         |

#### 4. Environment and test data

Staging, with the test clock for expiry dates, the ERP simulator for price changes and the staging mail page. Accounts 10442 Brannigan and 11807 Tri-Lake carry the quotes. 12660 West Suburban Charter Schools is the tax-exempt account. Orders and stock go back to their starting point at 2:00 AM, so cases that build on each other have to be run the same day. Cases 49-08 and 49-22 are the pair to watch.

#### 5. Browsers and devices

House rule: take checkout sessions for the last three full months. A browser and operating system pair with 5% or more gets the full pass (all B cases). From 2% up to 5% gets the smoke pass (S cases). Under 2% is not tested. Shares below are February to April 2026.

| **Browser and system** | **Share of checkout sessions** | **Pass**              | **Device**           |
|------------------------|--------------------------------|-----------------------|----------------------|
| Chrome, Windows        | 36.2%                          | First pass, all cases | Office PCs           |
| Safari, iPhone         | 17.4%                          | Full                  | Web team iPhone 14   |
| Edge, Windows          | 15.9%                          | Full                  | Office PCs           |
| Chrome, Android        | 12.3%                          | Full                  | Web team Pixel 7     |
| Safari, Mac            | 6.1%                           | Full                  | Web team MacBook Air |
| Chrome, Mac            | 4.4%                           | Smoke                 | Web team MacBook Air |
| Firefox, Windows       | 3.3%                           | Smoke                 | Office PCs           |

That is 6 B cases on four browsers and 2 S cases on two, about 4.1 hours for the web team. We also have an iPad (9th generation) on the shelf, not needed this time.

#### 6. People and dates

| **When**                  | **What**                                                                               | **Who**                               |
|---------------------------|----------------------------------------------------------------------------------------|---------------------------------------|
| Fri, May 29               | Build on staging. Web team runs the S cases as a check before handing over.            | Kwame                                 |
| Mon, Jun 1 to Thu, Jun 4  | First pass, 10:00 to 11:00 AM each day (the estimates leave room for logging failures) | Kelly Khoury, Mary Andrews            |
| Wed, Jun 3 and Thu, Jun 4 | Browser passes                                                                         | Kwame, Zachary Stephens               |
| Fri, Jun 5                | Fixes                                                                                  | Kwame                                 |
| Mon, Jun 8 and Tue, Jun 9 | Retests, and any regression case near a fix                                            | Kelly, Mary                           |
| Wed, Jun 10, 10:00 AM     | Go or no-go                                                                            | Ruben Herrera, Janice Santiago, Kwame |
| Tue, Jun 16               | Live                                                                                   | Kwame, Jonathan Papadakis             |

#### 7. Start and stop rules

We start when the build is on staging, the S cases pass, test accounts sign in, and stock and quotes match the data sheet.

We stop and send the build back if an S case fails, or if staging is down for more than half a day.

We are done, and can go live, when:

- Every Priority 1 case has been run and passes.

- Every other case has been run, and at least 90% of them pass.

- No Severity 1 or 2 defect is open.

- Each open Severity 3 or 4 defect has an owner and a release.

#### 8. Defects

Log each failure in the tracker the same day, under component Quotes, Cart or Checkout, with the case number, browser, test clock setting, steps and a screenshot. Put the WEB number in the case sheet. Kwame looks at new ones at 4:00 PM each day.

| **Severity** | **Meaning**                                                                  | **Fix by**              |
|--------------|------------------------------------------------------------------------------|-------------------------|
| 1            | Wrong order, wrong charge, data shown to the wrong account, or checkout down | Same day                |
| 2            | A customer cannot finish, or the order needs a person to correct it          | Before retest           |
| 3            | Wrong or confusing, with a way round it                                      | Before release if small |
| 4            | Looks or wording                                                             | Any release             |

#### 9. Risks

| **Risk**                                      | **What we are doing about it**                             |
|-----------------------------------------------|------------------------------------------------------------|
| Time zones around midnight on the expiry date | Cases on both sides of midnight                            |
| Mary is needed for month end on June 1        | She starts at 10:30 that day. Her cases are the short ones |
| Quote lines for items dropped since quoting   | One case with a discontinued item                          |

#### 10. Sign-off

| **Name**        | **Role**               | **Date**     |
|-----------------|------------------------|--------------|
| Ruben Herrera   | Director of E-commerce | May 28, 2026 |
| Janice Santiago | Digital Products       | May 28, 2026 |

## Staging\_Test\_Data.xlsx

[Open the file](inputs/Staging_Test_Data.xlsx) · Excel workbook, 11 KB

**Sheet: Staging notes**

| Staging: how it works |   |
|---|---|
| Kept by J. Papadakis. Last updated November 6, 2026. |   |
| Item | Notes |
| Address | https://staging.kedvalesupply.com (office network or VPN) |
| Build | R4.12 release candidate 1 goes on staging Friday, November 13, by end of day. Later builds go on between 7:00 and 8:00 AM. |
| Reset | Every night at 2:00 AM orders are wiped and stock goes back to the numbers on the Items sheet. During the day, orders do use up stock, and everyone shares the same stock. |
| Test clock | Yellow box at the top of every page. Click it, type any date and time from November 1, 2026 to January 31, 2027, press Set. It applies to your own sign-in only and stays put (it does not tick) until you change it or sign out. Ready times, cut-offs and "today" all follow it. |
| ERP simulator | https://staging.kedvalesupply.com/erp-sim. Look up an order to move it to Picking, Ready or Picked up. Look up an item to change stock at one location. "Run scheduled jobs" runs the hold reminder and end-of-hold jobs for the date and time on your test clock. |
| Email | Nothing leaves staging. All mail lands in https://staging.kedvalesupply.com/mail, newest first. |
| Texts | Same idea, https://staging.kedvalesupply.com/texts |
| Pick ticket | Open the order in the ERP simulator and press "View pick ticket". |
| Cards | Approved: 4111 1111 1111 1111. Declined: 4000 0000 0000 0002. Any future expiry, any 3-digit code. |
| Time-out | Sign-ins end after 30 minutes idle, same as live. The test clock goes back to real time when you sign out. |
| Passwords | In the team vault under "Staging test users". Kelly and Tariq have access. |
| Problems | Jonathan Papadakis, ext. 214 |

**Sheet: Accounts**

| Test accounts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Account | Name | Home branch | Default ship-to | Ship-to tax rate (staging) | PO required | Tax exempt | Credit status | Note |
| 10442 | Brannigan Mechanical LLC | 01 Pulaski | Oak Lawn, IL | 0.1 | N | N | Good standing |   |
| 11807 | Tri-Lake Plumbing &amp; Sewer | 04 Skokie | Evanston, IL | 0.1025 | Y | N | Good standing |   |
| 12015 | Northwest Comfort Heating &amp; Air | 05 Elk Grove Showroom | Schaumburg, IL | 0.1 | N | N | Good standing | Home branch has no will call |
| 12660 | West Suburban Charter Schools, Facilities | 03 Cicero | Berwyn, IL | Exempt | Y | Y | Good standing |   |
| 13093 | Rock Run Builders Inc | 06 Joliet | Joliet, IL | 0.0875 | N | N | Credit hold | Put on hold for testing. Leave it that way |
| 13378 | Calumet Property Services LLC | 07 Hammond | Munster, IN | 0.07 | N | N | Good standing | Contract price on BV-075-LF: \$16.75 |
| 09921 | DO NOT USE old R4.6 account | 01 Pulaski |   |   |   |   | Locked | Locked since R4.9 |

**Sheet: Users**

| Test users |   |   |   |
|---|---|---|---|
| Sign in with the user name plus @test.kedvalesupply.com |   |   |   |
| Account | User name | Role | Order limit |
| 10442 | brannigan.admin | Admin | No limit |
| 10442 | brannigan.buyer | Buyer | 1500 |
| 10442 | brannigan.view | View only | Cannot order |
| 11807 | trilake.admin | Admin | No limit |
| 11807 | trilake.buyer | Buyer | 750 |
| 12015 | nwcomfort.admin | Admin | No limit |
| 12660 | wscs.admin | Admin | No limit |
| 12660 | wscs.buyer | Buyer | 2500 |
| 13093 | rockrun.admin | Admin | No limit |
| 13378 | calumet.admin | Admin | No limit |

**Sheet: Items**

| Test items and stock after the nightly reset |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities are what is available to sell at each location. Branches 05 and 08 are left off because they have no will call. |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Description | Price | Will call OK | 01 Pulaski | 02 Elston | 03 Cicero | 04 Skokie | 06 Joliet | 07 Hammond | 90 DC | Note |
| STRAP-34-100 | Pipe strap, 3/4 in, galvanized, box of 100 | 25 | Y | 400 | 400 | 200 | 300 | 200 | 200 | 2000 | Handy for round totals |
| ELB-12-90 | Elbow, 1/2 in copper, 90 deg | 0.95 | Y | 1200 | 900 | 800 | 1000 | 600 | 800 | 20000 |   |
| WAX-STD | Wax ring, standard, with bolts | 2.15 | Y | 150 | 120 | 90 | 140 | 60 | 80 | 1800 |   |
| BV-075-LF | Ball valve, 3/4 in, lead free, sweat | 18.6 | Y | 24 | 30 | 12 | 18 | 10 | 16 | 300 |   |
| PX12-100R | PEX tubing, 1/2 in x 100 ft coil, red | 41.75 | Y | 35 | 28 | 20 | 30 | 15 | 22 | 240 |   |
| CU34L-10 | Copper tube, 3/4 in Type L, 10 ft | 38.4 | Y | 60 | 40 | 50 | 45 | 30 | 40 | 900 |   |
| PVC4-10 | PVC pipe, 4 in Sch 40, 10 ft | 27.35 | Y | 40 | 0 | 36 | 30 | 24 | 30 | 500 | None at Elston, no rack space |
| CEM-PVC-QT | PVC cement, quart | 11.4 | Y | 48 | 48 | 36 | 48 | 24 | 36 | 600 |   |
| TSTAT-T4 | Thermostat, programmable, T4 | 94.5 | Y | 10 | 8 | 6 | 12 | 4 | 6 | 75 |   |
| SUMP-13 | Sump pump, 1/3 HP, submersible | 189 | Y | 6 | 0 | 3 | 5 | 2 | 4 | 40 |   |
| WH40-NG | Water heater, 40 gal, natural gas | 612 | Y | 4 | 3 | 2 | 2 | 1 | 2 | 26 |   |
| FLT1620-12 | Air filter, 16x20x1, case of 12 | 58.8 | Y | 0 | 0 | 0 | 0 | 0 | 0 | 5 | Closeout, DC stock only |
| TMV-34 | Thermostatic mixing valve, 3/4 in | 142 | Y | 1 | 0 | 0 | 0 | 0 | 0 | 0 | Last one, not being reordered |
| BI2-21 | Black steel pipe, 2 in x 21 ft | 96.8 | N | 12 | 0 | 10 | 0 | 14 | 12 | 180 | Delivery only (length) |
| BLR-100 | Boiler, gas, 100 MBH, cast iron | 2480 | N | 0 | 0 | 0 | 0 | 0 | 0 | 7 | Delivery only (freight) |

## Tracker\_Defects\_Nov2025-Oct2026.csv

[Open the file](inputs/Tracker_Defects_Nov2025-Oct2026.csv) · CSV table, 3 KB

| Key | Created | Resolved | Component | Severity | Summary | Resolution | Fixed in |
|---|---|---|---|---|---|---|---|
| WEB-1014 | 2025-11-04 | 2025-11-20 | Search | 3 | Part number search ignores dashes | Fixed | R4.6.2 |
| WEB-1021 | 2025-11-12 | 2025-11-19 | Checkout | 2 | Delivery charge added twice when quantity is changed on the review page | Fixed | R4.6.2 |
| WEB-1026 | 2025-11-19 | 2025-12-02 | Checkout | 4 | State list not in alphabetical order | Fixed | R4.6.3 |
| WEB-1033 | 2025-12-01 | 2025-12-03 | Checkout | 2 | Order total wrong on review | Duplicate |   |
| WEB-1038 | 2025-12-09 | 2025-12-11 | Checkout | 1 | Double click on Place Order creates two orders | Fixed | R4.6.3 |
| WEB-1044 | 2025-12-18 | 2026-01-13 | Product pages | 3 | Spec sheet PDF link opens blank tab in Firefox | Fixed | R4.7 |
| WEB-1052 | 2026-01-08 | 2026-01-14 | Cart | 2 | Cart emptied when the session times out and the user signs back in | Fixed | R4.7 |
| WEB-1058 | 2026-01-20 | 2026-02-10 | Account | 2 | New user invite email goes out with no link | Fixed | R4.7.1 |
| WEB-1063 | 2026-01-29 | 2026-02-10 | Cart | 3 | Remove button needs two taps on small phones | Fixed | R4.7.1 |
| WEB-1067 | 2026-02-03 | 2026-02-10 | Checkout | 2 | Tax charged to exempt accounts when the ship-to is changed at step 2 | Fixed | R4.7.1 |
| WEB-1071 | 2026-02-12 | 2026-02-26 | Checkout | 2 | Customer says saved card missing | Cannot reproduce |   |
| WEB-1077 | 2026-02-24 | 2026-03-17 | Search | 2 | Search returns nothing for terms with a # sign | Fixed | R4.8 |
| WEB-1083 | 2026-03-05 | 2026-03-17 | Checkout | 2 | Delivery date lost on iPhone Safari when going back from payment | Fixed | R4.8 |
| WEB-1090 | 2026-03-19 | 2026-04-07 | My Orders | 3 | Order history sorts by text, so Oct comes before Sep | Fixed | R4.8.1 |
| WEB-1104 | 2026-04-02 | 2026-04-21 | Product pages | 4 | Trade-size fractions wrap onto two lines | Fixed | R4.8.1 |
| WEB-1119 | 2026-04-14 | 2026-04-21 | Cart | 2 | Quantity over 999 shows the old line total until reload | Fixed | R4.8.1 |
| WEB-1131 | 2026-06-01 | 2026-06-05 | Quotes | 2 | Quote with a discontinued item is refused with no message | Fixed | R4.9 |
| WEB-1132 | 2026-06-02 | 2026-06-05 | Quotes | 2 | Expired quote can be ordered until 5 AM (UTC time read as local) | Fixed | R4.9 |
| WEB-1134 | 2026-06-02 | 2026-06-05 | Quotes | 3 | Quote status stays Partly ordered after last line is ordered | Fixed | R4.9 |
| WEB-1147 | 2026-06-18 | 2026-06-24 | Checkout | 2 | PO number dropped from the pick ticket when it contains a slash | Fixed | R4.9.1 |
| WEB-1152 | 2026-07-06 | 2026-07-08 | Checkout | 1 | Declined card still creates an order in the ERP | Fixed | R4.9.2 |
| WEB-1155 | 2026-07-14 | 2026-07-28 | Account | 3 | Phone number field strips leading 1 | Fixed | R4.10 |
| WEB-1160 | 2026-07-22 | 2026-08-19 | Checkout | 3 | Tab order skips the Change link beside ship-to | Fixed | R4.10 |
| WEB-1166 | 2026-08-04 | 2026-08-19 | Checkout | 2 | Buyer over their limit can place the order by pressing Enter on review | Fixed | R4.10 |
| WEB-1170 | 2026-08-13 | 2026-09-22 | Search | 3 | Category filter resets after Back | Fixed | R4.11 |
| WEB-1173 | 2026-08-20 |   | Product pages | 4 | Boiler photos slow on first load | Open |   |
| WEB-1179 | 2026-09-02 | 2026-09-22 | Cart | 2 | Contract price falls back to list price after a quantity change | Fixed | R4.11 |
| WEB-1191 | 2026-09-24 | 2026-10-13 | My Orders | 2 | Reorder button adds delivery-only items with no price | Fixed | R4.11.1 |
| WEB-1196 | 2026-10-06 | 2026-10-13 | Checkout | 3 | Review page shows ship-to ZIP without leading zero | Fixed | R4.11.1 |
| WEB-1203 | 2026-10-21 |   | Cart | 4 | Cart badge shows 99+ for 99 items | Open |   |

## WEB-1184\_Will\_Call\_Spec\_v1.3.docx

[Open the file](inputs/WEB-1184_Will_Call_Spec_v1.3.docx) · Word document, 41 KB

**Will Call on the Web: Feature Spec**

| Epic             | WEB-1184                                                                                             |
|------------------|------------------------------------------------------------------------------------------------------|
| Release          | R4.12, going live Tuesday, December 1, 2026                                                          |
| Version          | 1.3, November 5, 2026                                                                                |
| Owner            | Janice Santiago, Digital Products                                                                    |
| Development lead | Kwame Ward                                                                                           |
| Reviewed by      | Luis Burton (branch operations), Jonathan Papadakis (ERP and IT), Mary Andrews (accounts receivable) |
| Goes with        | Will_Call_Screens_revC.pdf, Branch_Table_and_Calendar.xlsx                                           |

#### 1. Why we are doing this

Our counters take roughly 310 will call orders a week by phone. The contractor waits on hold, the counter person keys the order, and about one in nine gets a wrong PO number or the wrong branch. With this release a customer who is signed in can place the same order on kedvalesupply.com, see when it will be ready, and walk up to the counter.

#### 2. What is in and what is out

In: signed-in customers, the six branches that offer will call, stock at the branch, and transfers from the Bedford Park warehouse.

Out of this release: guest checkout, splitting one order between will call and delivery, splitting a pickup into two trips, curbside, choosing a pickup time, paying at the counter, and the two branches marked N in the branch table.

#### 3. Terms

| **Term**      | **Meaning**                                                                                                              |
|---------------|--------------------------------------------------------------------------------------------------------------------------|
| Counter hours | The hours a branch counter is open on a given date, from the branch table, as changed by the calendar.                   |
| DC            | The Bedford Park warehouse (location 90). It has no counter.                                                             |
| Working day   | Monday to Friday, except dates the calendar shows as DC closed. A branch can be open on a day that is not a working day. |
| Home branch   | The branch on the customer's account.                                                                                    |
| Order time    | The time the order is placed, to the minute, Central time. All branches, Hammond included, run on Central.               |
| Subtotal      | Merchandise only, before delivery charge and tax.                                                                        |

#### 4. Requirements

##### WC-01 Choosing will call

> a\. Step 2 of checkout offers Delivery and Will Call. Delivery is selected when the page first opens.
>
> b\. Choosing Will Call hides the ship-to address and delivery date and shows the pickup fields. Going back to Delivery brings the ship-to back as it was.
>
> c\. The choice, the branch and the pickup fields are kept if the customer goes back to the cart and returns in the same session.

##### WC-02 Branch picker

> a\. Lists only branches marked Will Call Y, in branch number order, with street address and today's counter hours, or "Closed today".
>
> b\. The home branch is already selected if it offers will call. If it does not, the picker reads "Choose a branch", no ready time shows, and Continue is off until a branch is chosen.
>
> c\. Changing the branch updates stock messages, ready time, hold date and tax without reloading the page.

##### WC-03 Stock check

> a\. If the branch has the full quantity of a line, the line reads "In stock at {branch}".
>
> b\. If the branch is short and the DC can cover the shortage, the line reads "Transfer from our warehouse" and the whole order takes the transfer ready time (WC-05).
>
> c\. If branch stock plus DC stock is less than the quantity, the line reads "Not available for will call. We can have {n} ready at {branch}.", where n is branch stock plus DC stock. If n is zero the line reads "Not available for will call at {branch}." Continue is off until the line is reduced or removed, or Delivery is chosen.
>
> d\. Stock is checked again when Place Order is pressed. If the result has changed, the customer is returned to step 2 with the new result and the message "Stock changed while you were checking out. Please check your pickup details." No order is created and no card is charged.

##### WC-04 Ready time, everything in stock at the branch

> a\. The ready time is the order time plus 2 counter hours, rounded up to the next quarter hour. A time already on the quarter hour stays as it is.
>
> b\. If the order is placed when the counter is closed, or with less than 2 hours left before closing, it is treated as placed when the counter next opens. Exactly 2 hours before closing is in time.

##### WC-05 Ready time, transfer

> a\. An order placed on a working day at or before 3:00 PM is ready at 10:00 AM on the next working day.
>
> b\. An order placed after 3:00 PM, or on a day that is not a working day, is treated as placed on the next working day, so it is ready at 10:00 AM on the working day after that.

##### WC-06 Hold period

> a\. We hold the order through the fifth working day after the ready date. The ready date itself is not counted. The hold date shows under the ready time.
>
> b\. If the order is still Ready on the third working day, a reminder email goes out at 8:00 AM.
>
> c\. If it is still Ready at 8:00 PM on the hold date, the order is set to Cancelled, the stock goes back, and any card payment is refunded.

##### WC-07 Delivery-only items

> a\. An item marked delivery only reads "This item is delivery only." when Will Call is selected, whatever the stock. Continue is off until the line is removed or Delivery is chosen.

##### WC-08 Pickup contact

> a\. Pickup name is required, 2 to 40 characters.
>
> b\. Mobile number is required, 10 digits. Spaces, dashes, dots and parentheses are accepted and ignored.
>
> c\. "Text me when it's ready" is a checkbox and starts unchecked.

##### WC-09 PO number

> a\. The PO number is required when the account is marked PO required, otherwise optional. The label shows which.
>
> b\. Up to 20 characters: letters, numbers, hyphen and slash. The PO number appears on the confirmation, the emails and the counter pick ticket exactly as typed.

##### WC-10 Charges and tax

> a\. Will call orders have no delivery charge. Delivery orders keep today's rule: \$35.00 when the subtotal is under \$500.00, free at \$500.00 and over.
>
> b\. Will call orders are taxed at the rate for the pickup branch. Delivery orders are taxed at the ship-to rate, as today. Tax is on the subtotal only, rounded to the nearest cent, half a cent up.
>
> c\. Tax-exempt accounts pay no tax at any branch.

##### WC-11 Payment

> a\. Accounts in good standing can use "Bill to my account" or a card.
>
> b\. Accounts on credit hold can use will call, but "Bill to my account" is not shown and the payment step reads "Your account is set to card payment. Questions? Call (773) 555-0100."

##### WC-12 Order limits and approval

> a\. When a Buyer's subtotal is over their order limit, "Send for approval" replaces "Place Order". This is for will call orders only. Delivery orders over the limit stay blocked as they are today. A subtotal equal to the limit does not need approval. Admins have no limit. View-only users cannot check out, as today.
>
> b\. The order is created as Pending approval. The confirmation shows "We'll confirm your ready time when the order is approved." in place of the ready time and hold date. Stock is not set aside yet.
>
> c\. An Admin on the account approves or declines from My Orders. Declined orders become Cancelled. When an Admin approves, stock is checked again, the status becomes Received, and the ready time is worked out from the time of approval. The buyer gets the confirmation email then.

##### WC-13 Confirmation and messages

> a\. The confirmation page shows order number, status, branch name, address, counter phone, ready time, hold date, pickup contact, PO number if given, and total.
>
> b\. A confirmation email with the same details goes to the user who placed the order.
>
> c\. When the order becomes Ready, an email goes out. A text goes out too if the customer asked for one.

##### WC-14 Status and cancelling

> a\. My Orders shows the status in section 6.
>
> b\. "Cancel order" shows while the order is Pending approval or Received. From Picking on it is gone, and the order page reads "Call the branch to change this order." with the counter phone.

##### WC-15 Keyboard, screen reader and small screens

> a\. Step 2 meets WCAG 2.1 AA. Everything can be reached and used with the keyboard alone, with visible focus.
>
> b\. Field errors are tied to their fields and focus moves to the first error when Continue is pressed. A change of ready time is announced without moving focus.
>
> c\. The page works at 320 pixels wide with no sideways scrolling.

#### 5. Messages for the pickup fields

These show under the field after Continue is pressed.

| **Field**     | **When**                                | **Message**                                                   |
|---------------|-----------------------------------------|---------------------------------------------------------------|
| Pickup name   | Empty, 1 character, or over 40          | Enter the name of the person picking up (2 to 40 characters). |
| Mobile number | Empty, or not 10 digits                 | Enter a 10-digit mobile number.                               |
| PO number     | Empty on a PO required account          | Enter a PO number. Your account requires one.                 |
| PO number     | Over 20 characters, or other characters | Use up to 20 letters, numbers, hyphens or slashes.            |

#### 6. Order status

| **Status**       | **Set by**                              | **Can move to**                    |
|------------------|-----------------------------------------|------------------------------------|
| Pending approval | Website                                 | Received, Cancelled                |
| Received         | Website                                 | Picking, Cancelled                 |
| Picking          | ERP, when the pick ticket prints        | Ready                              |
| Ready            | ERP, when the counter stages the order  | Picked up, Cancelled (end of hold) |
| Picked up        | ERP, when the counter closes the ticket | None                               |
| Cancelled        | Website, or the end-of-hold job         | None                               |

#### 7. Examples

Worked through with Luis on October 29.

| **Branch** | **Order placed**      | **Stock**     | **Ready**             | **Held through** |
|------------|-----------------------|---------------|-----------------------|------------------|
| Pulaski    | Tue, Nov 10, 9:20 AM  | All at branch | Tue, Nov 10, 11:30 AM | Tue, Nov 17      |
| Pulaski    | Tue, Nov 17, 3:10 PM  | All at branch | Wed, Nov 18, 8:30 AM  | Wed, Nov 25      |
| Pulaski    | Thu, Nov 12, 11:00 AM | Transfer      | Fri, Nov 13, 10:00 AM | Fri, Nov 20      |

#### 8. Changes

| **Version** | **Date**     | **Who**     | **What**                                                                                                         |
|-------------|--------------|-------------|------------------------------------------------------------------------------------------------------------------|
| 1.0         | Sep 14, 2026 | J. Santiago | First draft                                                                                                      |
| 1.1         | Oct 2, 2026  | J. Santiago | Added order limits and approval (WC-12) after call with Mary                                                     |
| 1.2         | Oct 30, 2026 | J. Santiago | Luis: transfer cut-off moved from 4:00 PM to 3:00 PM. Hold lengthened from 3 working days to 5. Examples redone. |
| 1.3         | Nov 5, 2026  | K. Ward     | Wording of messages matched to screens rev C. Status table added.                                                |

## Web\_Analytics\_Browsers\_Aug-Oct\_2026.csv

[Open the file](inputs/Web_Analytics_Browsers_Aug-Oct_2026.csv) · CSV table, 2 KB

| month | device\_category | operating\_system | browser | sessions | checkout\_sessions |
|---|---|---|---|---|---|
| 2026-08 | desktop | Windows | Chrome | 18674 | 2352 |
| 2026-08 | desktop | Windows | Edge | 7625 | 1203 |
| 2026-08 | mobile | iOS | Safari | 19620 | 1304 |
| 2026-08 | mobile | Android | Chrome | 12858 | 827 |
| 2026-08 | desktop | macOS | Chrome | 3135 | 408 |
| 2026-08 | desktop | macOS | Safari | 3447 | 300 |
| 2026-08 | tablet | iPadOS | Safari | 2309 | 204 |
| 2026-08 | desktop | Windows | Firefox | 1252 | 106 |
| 2026-08 | mobile | Android | Samsung Internet | 2197 | 100 |
| 2026-08 | mobile | iOS | Chrome | 1673 | 84 |
| 2026-08 | desktop | ChromeOS | Chrome | 415 | 50 |
| 2026-08 | tablet | Android | Chrome | 494 | 28 |
| 2026-08 | desktop | Linux | Chrome | 234 | 21 |
| 2026-08 | desktop | Linux | Firefox | 133 | 14 |
| 2026-08 | mobile | iOS | (in-app browser) | 923 | 14 |
| 2026-09 | desktop | Windows | Chrome | 19184 | 2304 |
| 2026-09 | desktop | Windows | Edge | 8069 | 1203 |
| 2026-09 | mobile | iOS | Safari | 20706 | 1373 |
| 2026-09 | mobile | Android | Chrome | 13414 | 842 |
| 2026-09 | desktop | macOS | Chrome | 3212 | 416 |
| 2026-09 | desktop | macOS | Safari | 3593 | 298 |
| 2026-09 | tablet | iPadOS | Safari | 2289 | 207 |
| 2026-09 | desktop | Windows | Firefox | 1294 | 105 |
| 2026-09 | mobile | Android | Samsung Internet | 2282 | 101 |
| 2026-09 | mobile | iOS | Chrome | 1724 | 85 |
| 2026-09 | desktop | ChromeOS | Chrome | 424 | 48 |
| 2026-09 | tablet | Android | Chrome | 485 | 28 |
| 2026-09 | desktop | Linux | Chrome | 233 | 21 |
| 2026-09 | desktop | Linux | Firefox | 137 | 14 |
| 2026-09 | mobile | iOS | (in-app browser) | 971 | 14 |
| 2026-10 | desktop | Windows | Chrome | 20073 | 2451 |
| 2026-10 | desktop | Windows | Edge | 8209 | 1207 |
| 2026-10 | mobile | iOS | Safari | 21412 | 1409 |
| 2026-10 | mobile | Android | Chrome | 13644 | 894 |
| 2026-10 | desktop | macOS | Chrome | 3397 | 417 |
| 2026-10 | desktop | macOS | Safari | 3718 | 304 |
| 2026-10 | tablet | iPadOS | Safari | 2468 | 208 |
| 2026-10 | desktop | Windows | Firefox | 1336 | 108 |
| 2026-10 | mobile | Android | Samsung Internet | 2311 | 103 |
| 2026-10 | mobile | iOS | Chrome | 1778 | 88 |
| 2026-10 | desktop | ChromeOS | Chrome | 444 | 52 |
| 2026-10 | tablet | Android | Chrome | 500 | 30 |
| 2026-10 | desktop | Linux | Chrome | 234 | 22 |
| 2026-10 | desktop | Linux | Firefox | 142 | 15 |
| 2026-10 | mobile | iOS | (in-app browser) | 999 | 14 |

## Will\_Call\_Screens\_revC.pdf

[Open the file](inputs/Will_Call_Screens_revC.pdf) · PDF, 158 KB

```
--- page 1 of 4 ---
Screen 1. Will Call selected, everything in stock at the branch
WEB-1184 Will Call, checkout screens, rev C, Nov 4, 2026, K. Ward
KEDVALE Plumbing & Heating Supply
STAGING   Test clock: Tue, Nov 10, 2026 9:20 AM   Brannigan Mechanical LLC
1 Cart
2 How do you want to get it?
3 Payment
4 Review and place order
▾
How do you want to get it?
Delivery
Will Call
Pickup branch
01 Pulaski, 4148 S Pulaski Rd, Chicago. Today 6:30 AM to 5:00 PM
Ready Tue, Nov 10 at 11:30 AM
We'll hold it through Tue, Nov 17.
Item
Qty
Will call
BV-075-LF Ball valve, 3/4 in, lead free
10
In stock at Pulaski
STRAP-34-100 Pipe strap, box of 100
2
In stock at Pulaski
Who is picking up?
Pickup name
Ray Brannigan
Mobile number
(312) 555-0142
☑ Text me when it's ready
PO number (optional)
Order summary
Merchandise
$236.00
Delivery charge
$0.00
Tax
$24.19
Total
$260.19
Continue
Delivery is the selected option when the page first opens. The home branch on the account is filled in if it offers will call. Changing branch updates the green box, the line messages and
the tax in place.

--- page 2 of 4 ---
Screen 2. Will Call selected, one line short at the branch
WEB-1184 Will Call, checkout screens, rev C, Nov 4, 2026, K. Ward
KEDVALE Plumbing & Heating Supply
STAGING   Test clock: Thu, Nov 12, 2026 11:00 AM   Brannigan Mechanical LLC
1 Cart
2 How do you want to get it?
3 Payment
4 Review and place order
▾
How do you want to get it?
Delivery
Will Call
Pickup branch
01 Pulaski, 4148 S Pulaski Rd, Chicago. Today 6:30 AM to 5:00 PM
Ready Fri, Nov 13 at 10:00 AM
We'll hold it through Fri, Nov 20.
Item
Qty
Will call
TSTAT-T4 Thermostat, programmable, T4
12
Transfer from our warehouse
STRAP-34-100 Pipe strap, box of 100
2
In stock at Pulaski
Who is picking up?
Pickup name
Ray Brannigan
Mobile number
(312) 555-0142
☐ Text me when it's ready
PO number (optional)
Order summary
Merchandise
$1,184.00
Delivery charge
$0.00
Tax
$121.36
Total
$1,305.36
Continue
One short line moves the whole order to the transfer time. There are no split pickups. The box is amber for a transfer and green when everything is at the branch.

--- page 3 of 4 ---
Screen 3. Lines that cannot be picked up, and field errors
WEB-1184 Will Call, checkout screens, rev C, Nov 4, 2026, K. Ward
KEDVALE Plumbing & Heating Supply
STAGING   Test clock: Tue, Nov 10, 2026 9:20 AM   Tri-Lake Plumbing & Sewer
1 Cart
2 How do you want to get it?
3 Payment
4 Review and place order
▾
How do you want to get it?
Delivery
Will Call
Pickup branch
04 Skokie, 8130 Lawndale Ave, Skokie. Today 7:00 AM to 5:00 PM
Item
Qty
Will call
FLT1620-12 Air filter, 16x20x1, case of 12
6
Not available for will call. We can have 5 ready at Skokie.
BLR-100 Boiler, gas, 100 MBH, cast iron
1
This item is delivery only.
WAX-STD Wax ring, standard, with bolts
4
In stock at Skokie
Who is picking up?
Pickup name
J
⚠ Enter the name of the person picking up (2 to 40
characters).
Mobile number
847-555-01
⚠ Enter a 10-digit mobile number.
☐ Text me when it's ready
PO number (required)
⚠ Enter a PO number. Your account requires one.
Order summary
Merchandise
$2,841.40
Delivery charge
$0.00
Tax
$291.24
Total
$3,132.64
Continue
Drawn together to save a page. In use, the line problems switch Continue off, and the three field errors appear only after Continue is pressed with the lines already fixed. No ready time is
shown while a line has a problem.

--- page 4 of 4 ---
Screen 4. Confirmation, and step 2 on a phone
WEB-1184 Will Call, checkout screens, rev C, Nov 4, 2026, K. Ward
KEDVALE Plumbing & Heating Supply
STAGING   Test clock: Tue, Nov 10, 2026 9:20 AM   Brannigan
Thanks, your order is in.
Order 9004417   Status: Received
Ready Tue, Nov 10 at 11:30 AM
We'll hold it through Tue, Nov 17.
Pick up at
Pulaski branch, will call counter
4148 S Pulaski Rd, Chicago, IL 60632
(773) 555-0110
Picking up
Ray Brannigan, (312) 555-0142
Text when ready: Yes
Total
$260.19, billed to your account
Cancel order
▾
KEDVALE
☰
How do you want to get it?
Delivery
Will Call
Pickup branch
01 Pulaski, 4148 S Pulaski Rd
Ready Tue, Nov 10 at 11:30 AM
We'll hold it through Tue, Nov 17.
2 items, in stock at Pulaski
Pickup name
Ray Brannigan
Mobile number
(312) 555-0142
☑ Text me when it's ready
PO number (optional)
Continue
On a phone the options stack, the item list folds to one line when nothing is wrong, and the order summary sits below Continue. Same fields and same messages as desktop.
```
