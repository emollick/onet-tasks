# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R4.12\_Will\_Call\_Test\_Cases.xlsx

[Open the file](output/R4.12_Will_Call_Test_Cases.xlsx) · Excel workbook, 39 KB

**Sheet: Cases**

| R4.12 Will Call: test cases |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First pass is on Chrome, Windows. Set B is repeated on every full-pass browser, set S on every smoke browser (see plan, section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Priority 1: an order, a price or an account is wrong if this fails. A wrong ready time, hold date or branch is a wrong order. Priority 2: the customer is blocked or confused but can get through. Priority 3: minor. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First time testing? Read the "Start here" tab, then work down your list on the "Run order" tab. Numbers under Expected result match the step numbers. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Req | Title | Priority | Set | Setup and test data | Steps | Expected result | Est. min | Tester | Date run | Result | Notes | Defect |
| 412-01 | WC-01 | Delivery is selected first; switch to Will Call and back | 2 | B | Sign in as brannigan.admin.<br>Test clock Tue, Nov 10, 2026 9:20 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Write down the ship-to address and the delivery date.<br>2. Choose Will Call.<br>3. Choose Delivery. | 1. Delivery is already selected. Ship-to address and delivery date show.<br>2. Ship-to address and delivery date are gone. Pickup branch, Pickup name, Mobile number, "Text me when it's ready" and PO number show. The text box is not ticked.<br>3. The same ship-to address and delivery date are back. | 8 |   |   |   |   |   |
| 412-02 | WC-01 | Will call details kept after going back to the cart | 2 | B | Sign in as brannigan.admin.<br>Test clock Tue, Nov 10, 2026 9:20 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston.<br>2. Enter Pickup name Ray Brannigan, mobile (312) 555-0142, PO number BR-114. Tick "Text me when it's ready".<br>3. Go back to the cart (1 Cart at the top of the page).<br>4. Go on to step 2 again. | 4. Will Call is still selected, branch is 02 Elston, and the name, mobile number, PO number and tick are all still there. | 7 |   |   |   |   |   |
| 412-03 | WC-02 | Branch list: six branches, in order, with weekday hours | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 10, 2026 9:20 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call.<br>2. Open the Pickup branch list and compare every line. | 1. Pickup branch is already 01 Pulaski, the home branch.<br>2. Six branches, in this order:<br>01 Pulaski, 4148 S Pulaski Rd, Chicago. Today 6:30 AM to 5:00 PM<br>02 Elston, 2735 N Elston Ave, Chicago. Today 6:00 AM to 4:30 PM<br>03 Cicero, 5921 W Ogden Ave, Cicero. Today 6:30 AM to 5:00 PM<br>04 … | 7 |   |   |   |   |   |
| 412-04 | WC-02 | Branch list: hours on a normal Saturday and Sunday | 1 |   | Sign in as brannigan.admin.<br>Test clock Sat, Nov 14, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Open the Pickup branch list.<br>2. Set the test clock to Sun, Nov 15, 2026 9:00 AM. Open the list again. | 1. 01 Pulaski, 4148 S Pulaski Rd, Chicago. Today 7:00 AM to 12:00 PM<br>02 Elston, 2735 N Elston Ave, Chicago. Today 7:00 AM to 12:00 PM<br>03 Cicero, 5921 W Ogden Ave, Cicero. Closed today<br>04 Skokie, 8130 Lawndale Ave, Skokie. Today 8:00 AM to 1:00 PM<br>06 Joliet, 1415 Plainfield Rd, Joliet. … | 7 |   |   |   |   |   |
| 412-05 | WC-02 | Branch list: hours Thanksgiving Day, Friday and Saturday | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Nov 26, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Open the Pickup branch list.<br>2. Set the test clock to Fri, Nov 27, 2026 9:00 AM. Open the list again.<br>3. Set the test clock to Sat, Nov 28, 2026 9:00 AM. Open the list again. | 1. All six branches read "Closed today".<br>2. All six branches read "Today 7:00 AM to 12:00 PM", Cicero and Hammond included.<br>3. 01 Pulaski, 4148 S Pulaski Rd, Chicago. Today 7:00 AM to 12:00 PM<br>02 Elston, 2735 N Elston Ave, Chicago. Today 7:00 AM to 12:00 PM<br>03 Cicero, 5921 W Ogden Ave, … | 9 |   |   |   |   |   |
| 412-06 | WC-02 | Home branch does not offer will call | 2 |   | Sign in as nwcomfort.admin.<br>Test clock Tue, Nov 10, 2026 9:20 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call.<br>2. Choose branch 02 Elston. | 1. Pickup branch reads "Choose a branch". No ready time shows. Continue is off.<br>2. Box: "Ready Tue, Nov 10 at 11:30 AM" and "We'll hold it through Tue, Nov 17." Continue is on. | 7 |   |   |   |   |   |
| 412-07 | WC-02 | Change the branch: stock, ready time, hold date and tax all follow | 1 | B, S | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 1:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 01 Pulaski. Read the line, the box and the order summary.<br>2. Change the branch to 02 Elston.<br>3. Change the branch to 07 Hammond. | 1. "In stock at Pulaski". Green box: "Ready Tue, Nov 17 at 3:00 PM" and "We'll hold it through Tue, Nov 24." Merchandise \$54.70, Delivery charge \$0.00, Tax \$5.61, Total \$60.31.<br>2. "Transfer from our warehouse". Amber box: "Ready Wed, Nov 18 at 10:00 AM" and "We'll hold it through Wed, Nov 25." … | 9 |   |   |   |   |   |
| 412-08 | WC-03 | Last unit at the branch, then one more | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 24 x BV-075-LF, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 01 Pulaski. (Pulaski has 24.)<br>2. Go back to the cart, change the quantity to 25, go on to step 2 again. | 1. "In stock at Pulaski". Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll hold it through Tue, Nov 24."<br>2. "Transfer from our warehouse". Box: "Ready Wed, Nov 18 at 10:00 AM" and "We'll hold it through Wed, Nov 25." | 7 |   |   |   |   |   |
| 412-09 | WC-03 | One short line moves the whole order to the transfer time (spec example 3) | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Nov 12, 2026 11:00 AM.<br>Cart: 12 x TSTAT-T4, 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 01 Pulaski. (Pulaski has 10 of TSTAT-T4.) | 1. TSTAT-T4 reads "Transfer from our warehouse". STRAP-34-100 reads "In stock at Pulaski". One box for the order: "Ready Fri, Nov 13 at 10:00 AM" and "We'll hold it through Fri, Nov 20." Merchandise \$1,184.00, Delivery charge \$0.00, Tax \$121.36, Total \$1,305.36. | 6 |   |   |   |   |   |
| 412-10 | WC-03 | Most we can supply, then one more | 1 | B | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 79 x TSTAT-T4, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 06 Joliet. (Joliet has 4, the warehouse has 75.)<br>2. Go back to the cart, change the quantity to 80, go on to step 2 again.<br>3. Choose Delivery.<br>4. Choose Will Call again. Go back to the cart, change the quantity to 79, go … | 1. "Transfer from our warehouse". Box: "Ready Wed, Nov 18 at 10:00 AM" and "We'll hold it through Wed, Nov 25." Continue is on.<br>2. "Not available for will call. We can have 79 ready at Joliet." No ready time shows. Continue is off.<br>3. Continue is on.<br>4. As at step 1, and Continue is on. | 9 |   |   |   |   |   |
| 412-11 | WC-03 | None at the branch or the warehouse | 2 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 1 x TMV-34, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 03 Cicero.<br>2. Change the branch to 01 Pulaski. (Pulaski has the last one.)<br>3. Change the branch back to 03 Cicero. Go back to the cart, add 2 x STRAP-34-100 and remove TMV-34. Go on to step 2. | 1. "Not available for will call at Cicero." No ready time shows. Continue is off.<br>2. "In stock at Pulaski". Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll hold it through Tue, Nov 24." Continue is on.<br>3. STRAP-34-100 reads "In stock at Cicero". Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll … | 7 |   |   |   |   |   |
| 412-12 | WC-03 | Stock drops before Place Order: order moves to transfer | 1 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x SUMP-13, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-301. Continue.<br>2. Pay by card 4111 1111 1111 1111. Continue to review. Do not press Place Order yet.<br>3. In a second tab open the ERP simulator. Look up … | 1. "In stock at Skokie". Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll hold it through Tue, Nov 24."<br>4. Back at step 2 with the message "Stock changed while you were checking out. Please check your pickup details." The line reads "Transfer from our warehouse". Box: "Ready Wed, Nov 18 at 10:00 … | 12 |   |   |   |   |   |
| 412-13 | WC-03 | Stock runs out before Place Order: will call is refused | 1 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 1 x SUMP-13, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 03 Cicero. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-302. Continue.<br>2. Choose Bill to my account. Continue to review. Do not press Place Order yet.<br>3. In a second tab open the ERP simulator. Look up … | 1. "In stock at Cicero". Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll hold it through Tue, Nov 24."<br>4. Back at step 2 with the message "Stock changed while you were checking out. Please check your pickup details." The line reads "Not available for will call at Cicero." No ready time shows. … | 12 |   |   |   |   |   |
| 412-14 | WC-04 | Two hours on, rounded up to the quarter hour | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 9:15 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Tue, Nov 17, 2026 9:16 AM. Read the box again.<br>3. Set the test clock to Tue, Nov 17, 2026 9:31 AM. Read the box again. | 1. "Ready Tue, Nov 17 at 11:15 AM" and "We'll hold it through Tue, Nov 24." 9:15 plus 2 hours is already on the quarter, so it stays.<br>2. "Ready Tue, Nov 17 at 11:30 AM" and "We'll hold it through Tue, Nov 24."<br>3. "Ready Tue, Nov 17 at 11:45 AM" and "We'll hold it through Tue, Nov 24." | 7 |   |   |   |   |   |
| 412-15 | WC-04 | Last in-time minute on a weekday, and just after (spec example 2) | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 3:00 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Tue, Nov 17, 2026 3:01 PM. Read the box again.<br>3. Set the test clock to Tue, Nov 17, 2026 3:10 PM. Read the box again. | 1. "Ready Tue, Nov 17 at 5:00 PM" and "We'll hold it through Tue, Nov 24." Exactly 2 hours before closing is in time.<br>2. "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25."<br>3. "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25." | 7 |   |   |   |   |   |
| 412-16 | WC-04 | Elston and Joliet close at 4:30 PM | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 2:30 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Change the branch to 06 Joliet. Read the box.<br>3. Set the test clock to Tue, Nov 17, 2026 2:31 PM. Read the box.<br>4. Change the branch to 02 Elston. Read the box. | 1. Elston: "Ready Tue, Nov 17 at 4:30 PM" and "We'll hold it through Tue, Nov 24."<br>2. Joliet: "Ready Tue, Nov 17 at 4:30 PM" and "We'll hold it through Tue, Nov 24."<br>3. Joliet: "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25."<br>4. Elston: "Ready Wed, Nov 18 at 8:00 AM" … | 8 |   |   |   |   |   |
| 412-17 | WC-04 | Cicero, Skokie and Hammond close at 5:00 PM Central | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 3:00 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 03 Cicero. Read the box under the branch.<br>2. Change the branch to 04 Skokie. Read the box.<br>3. Change the branch to 07 Hammond. Read the box.<br>4. Set the test clock to Tue, Nov 17, 2026 3:01 PM. Read the box.<br>5. Change … | 1. Cicero: "Ready Tue, Nov 17 at 5:00 PM" and "We'll hold it through Tue, Nov 24."<br>2. Skokie: "Ready Tue, Nov 17 at 5:00 PM" and "We'll hold it through Tue, Nov 24."<br>3. Hammond: "Ready Tue, Nov 17 at 5:00 PM" and "We'll hold it through Tue, Nov 24." Hammond runs on Central time. Wed here … | 9 |   |   |   |   |   |
| 412-18 | WC-04 | Orders placed overnight and before opening | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 11:59 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Wed, Nov 18, 2026 12:00 AM. Read the box.<br>3. Set the test clock to Wed, Nov 18, 2026 5:00 AM. Change the branch to 04 Skokie. Read the box.<br>4. Set the … | 1. Pulaski: "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25."<br>2. Pulaski: "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25."<br>3. Skokie: "Ready Wed, Nov 18 at 9:00 AM" and "We'll hold it through Wed, Nov 25."<br>4. Pulaski: "Ready Wed, Nov 18 at 8:30 … | 8 |   |   |   |   |   |
| 412-19 | WC-04 | Friday afternoon: which branches open Saturday | 1 |   | Sign in as brannigan.admin.<br>Test clock Fri, Nov 13, 2026 3:30 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Change the branch to 02 Elston. Read the box.<br>3. Change the branch to 03 Cicero. Read the box.<br>4. Change the branch to 04 Skokie. Read the box.<br>5. Change the branch to 06 … | 1. Pulaski: "Ready Sat, Nov 14 at 9:00 AM" and "We'll hold it through Fri, Nov 20."<br>2. Elston: "Ready Sat, Nov 14 at 9:00 AM" and "We'll hold it through Fri, Nov 20."<br>3. Cicero: "Ready Mon, Nov 16 at 8:30 AM" and "We'll hold it through Mon, Nov 23." Cicero is closed Saturday.<br>4. Skokie: … | 11 |   |   |   |   |   |
| 412-20 | WC-04 | Saturday morning: last in-time minute, and just after | 1 |   | Sign in as brannigan.admin.<br>Test clock Sat, Nov 14, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Sat, Nov 14, 2026 10:01 AM. Read the box.<br>3. Change the branch to 02 Elston. Read the box.<br>4. Change the branch to 06 Joliet. Read the box.<br>5. Set … | 1. Pulaski: "Ready Sat, Nov 14 at 12:00 PM" and "We'll hold it through Fri, Nov 20."<br>2. Pulaski: "Ready Mon, Nov 16 at 8:30 AM" and "We'll hold it through Mon, Nov 23."<br>3. Elston: "Ready Mon, Nov 16 at 8:00 AM" and "We'll hold it through Mon, Nov 23."<br>4. Joliet: "Ready Mon, Nov 16 at 8:30 … | 10 |   |   |   |   |   |
| 412-21 | WC-04 | Saturday and Sunday orders when the counter is closed | 1 |   | Sign in as brannigan.admin.<br>Test clock Sat, Nov 14, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 03 Cicero. Read the box under the branch.<br>2. Change the branch to 07 Hammond. Read the box.<br>3. Set the test clock to Sun, Nov 15, 2026 1:00 PM. Read the box.<br>4. Change the branch to 01 Pulaski. Read the box. | 1. Cicero: "Ready Mon, Nov 16 at 8:30 AM" and "We'll hold it through Mon, Nov 23."<br>2. Hammond: "Ready Mon, Nov 16 at 8:30 AM" and "We'll hold it through Mon, Nov 23."<br>3. Hammond: "Ready Mon, Nov 16 at 8:30 AM" and "We'll hold it through Mon, Nov 23."<br>4. Pulaski: "Ready Mon, Nov 16 at 8:30 … | 8 |   |   |   |   |   |
| 412-22 | WC-04 | Wednesday before Thanksgiving: in time, then too late | 1 | B | Sign in as brannigan.admin.<br>Test clock Wed, Nov 25, 2026 3:00 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Wed, Nov 25, 2026 3:01 PM. Read the box again. | 1. "Ready Wed, Nov 25 at 5:00 PM" and "We'll hold it through Fri, Dec 4."<br>2. "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4." Thursday is closed and Friday opens at 7:00 AM. | 7 |   |   |   |   |   |
| 412-23 | WC-04 | Wednesday before Thanksgiving, 4:00 PM: every branch | 1 |   | Sign in as brannigan.admin.<br>Test clock Wed, Nov 25, 2026 4:00 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Change the branch to 02 Elston. Read the box.<br>3. Change the branch to 03 Cicero. Read the box.<br>4. Change the branch to 04 Skokie. Read the box.<br>5. Change the branch to 06 … | 1. Pulaski: "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4."<br>2. Elston: "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4." Not 8:00 AM: Elston opens an hour later than usual that Friday.<br>3. Cicero: "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it … | 11 |   |   |   |   |   |
| 412-24 | WC-04 | Order placed on Thanksgiving Day | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Nov 26, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Thu, Nov 26, 2026 6:00 PM. Read the box again. | 1. "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4."<br>2. "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4." | 6 |   |   |   |   |   |
| 412-25 | WC-04 | Friday after Thanksgiving: before opening and up to 10:00 AM | 1 |   | Sign in as brannigan.admin.<br>Test clock Fri, Nov 27, 2026 6:15 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Fri, Nov 27, 2026 8:20 AM. Read the box.<br>3. Set the test clock to Fri, Nov 27, 2026 10:00 AM. Read the box.<br>4. Change the branch to 07 Hammond. Read the … | 1. Elston: "Ready Fri, Nov 27 at 9:00 AM" and "We'll hold it through Fri, Dec 4." Elston is not open yet; that day it opens at 7:00 AM.<br>2. Elston: "Ready Fri, Nov 27 at 10:30 AM" and "We'll hold it through Fri, Dec 4."<br>3. Elston: "Ready Fri, Nov 27 at 12:00 PM" and "We'll hold it through Fri, … | 9 |   |   |   |   |   |
| 412-26 | WC-04 | Friday after Thanksgiving, 10:01 AM: every branch | 1 |   | Sign in as brannigan.admin.<br>Test clock Fri, Nov 27, 2026 10:01 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Change the branch to 02 Elston. Read the box.<br>3. Change the branch to 03 Cicero. Read the box.<br>4. Change the branch to 04 Skokie. Read the box.<br>5. Change the branch to 06 … | 1. Pulaski: "Ready Sat, Nov 28 at 9:00 AM" and "We'll hold it through Fri, Dec 4."<br>2. Elston: "Ready Sat, Nov 28 at 9:00 AM" and "We'll hold it through Fri, Dec 4."<br>3. Cicero: "Ready Mon, Nov 30 at 8:30 AM" and "We'll hold it through Mon, Dec 7." Cicero is closed Saturday.<br>4. Skokie: … | 11 |   |   |   |   |   |
| 412-27 | WC-04 | Weekend after Thanksgiving runs on normal weekend hours | 1 |   | Sign in as brannigan.admin.<br>Test clock Sat, Nov 28, 2026 11:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 04 Skokie. Read the box under the branch.<br>2. Set the test clock to Sat, Nov 28, 2026 10:00 AM. Change the branch to 01 Pulaski. Read the box.<br>3. Set the test clock to Sat, Nov 28, 2026 10:01 AM. Read the box.<br>4. Change … | 1. Skokie: "Ready Sat, Nov 28 at 1:00 PM" and "We'll hold it through Fri, Dec 4."<br>2. Pulaski: "Ready Sat, Nov 28 at 12:00 PM" and "We'll hold it through Fri, Dec 4."<br>3. Pulaski: "Ready Mon, Nov 30 at 8:30 AM" and "We'll hold it through Mon, Dec 7."<br>4. Cicero: "Ready Mon, Nov 30 at 8:30 AM" … | 9 |   |   |   |   |   |
| 412-28 | WC-04 | Christmas Eve: counters close at 12:00 PM | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Dec 24, 2026 5:30 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Thu, Dec 24, 2026 10:00 AM. Change the branch to 01 Pulaski. Read the box.<br>3. Set the test clock to Thu, Dec 24, 2026 10:01 AM. Read the box.<br>4. Change … | 1. Elston: "Ready Thu, Dec 24 at 8:00 AM" and "We'll hold it through Tue, Jan 5." Opening time is the normal 6:00 AM.<br>2. Pulaski: "Ready Thu, Dec 24 at 12:00 PM" and "We'll hold it through Tue, Jan 5."<br>3. Pulaski: "Ready Sat, Dec 26 at 9:00 AM" and "We'll hold it through Tue, Jan 5." … | 10 |   |   |   |   |   |
| 412-29 | WC-04 | New Year's Eve and New Year's Day | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Dec 31, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Thu, Dec 31, 2026 10:01 AM. Read the box.<br>3. Change the branch to 07 Hammond. Read the box.<br>4. Set the test clock to Fri, Jan 1, 2027 9:00 AM. Change … | 1. Pulaski: "Ready Thu, Dec 31 at 12:00 PM" and "We'll hold it through Fri, Jan 8."<br>2. Pulaski: "Ready Sat, Jan 2 at 9:00 AM" and "We'll hold it through Fri, Jan 8."<br>3. Hammond: "Ready Mon, Jan 4 at 8:30 AM" and "We'll hold it through Mon, Jan 11." Hammond is closed Saturday.<br>4. Pulaski: … | 9 |   |   |   |   |   |
| 412-30 | WC-04 | Closing cut-off passes between step 2 and Place Order | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 2:55 PM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 01 Pulaski. Enter Pickup name Ray Brannigan, mobile (312) 555-0142. Read the box.<br>2. Continue. Choose Bill to my account. Continue to review.<br>3. Set the test clock to Tue, Nov 17, 2026 3:05 PM. Press Place Order.<br>4. Open the … | 1. Box: "Ready Tue, Nov 17 at 5:00 PM" and "We'll hold it through Tue, Nov 24."<br>3. Confirmation shows "Ready Wed, Nov 18 at 8:30 AM" and "We'll hold it through Wed, Nov 25." The time counts from when the order is placed, not from step 2.<br>4. The email shows the same ready time and hold date. | 10 |   |   |   |   |   |
| 412-31 | WC-05 | Transfer: weekday cut-off: 3:00 PM, then 3:01 PM | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Tue, Nov 17, 2026 3:01 PM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Wed, Nov 18 at 10:00 AM" and "We'll hold it through Wed, Nov 25."<br>2. "Ready Thu, Nov 19 at 10:00 AM" and "We'll hold it through Mon, Nov 30." | 7 |   |   |   |   |   |
| 412-32 | WC-05 | Transfer: orders just before and just after midnight | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 11:59 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Wed, Nov 18, 2026 12:00 AM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Thu, Nov 19 at 10:00 AM" and "We'll hold it through Mon, Nov 30."<br>2. "Ready Thu, Nov 19 at 10:00 AM" and "We'll hold it through Mon, Nov 30." Same as step 1: a Wednesday order before 3:00 PM. | 6 |   |   |   |   |   |
| 412-33 | WC-05 | Transfer: Friday cut-off and the weekend | 1 |   | Sign in as brannigan.admin.<br>Test clock Fri, Nov 13, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Fri, Nov 13, 2026 3:01 PM. Read the box again.<br>3. Set the test clock to Sat, Nov 14, 2026 9:00 AM. Read the box again.<br>4. Set the test clock to Sun, Nov … | 1. Line reads "Transfer from our warehouse". Box: "Ready Mon, Nov 16 at 10:00 AM" and "We'll hold it through Mon, Nov 23." Not Saturday: the warehouse works Monday to Friday.<br>2. "Ready Tue, Nov 17 at 10:00 AM" and "We'll hold it through Tue, Nov 24."<br>3. "Ready Tue, Nov 17 at 10:00 AM" and … | 9 |   |   |   |   |   |
| 412-34 | WC-05 | Transfer: Veterans Day is a normal working day | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 10, 2026 2:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Wed, Nov 11, 2026 2:00 PM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Wed, Nov 11 at 10:00 AM" and "We'll hold it through Wed, Nov 18."<br>2. "Ready Thu, Nov 12 at 10:00 AM" and "We'll hold it through Thu, Nov 19." | 6 |   |   |   |   |   |
| 412-35 | WC-05 | Transfer: Tuesday before Thanksgiving | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 24, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Tue, Nov 24, 2026 3:01 PM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Wed, Nov 25 at 10:00 AM" and "We'll hold it through Fri, Dec 4."<br>2. "Ready Mon, Nov 30 at 10:00 AM" and "We'll hold it through Mon, Dec 7." Counts as a Wednesday order. The next working day after that is Monday. | 7 |   |   |   |   |   |
| 412-36 | WC-05 | Transfer: Wednesday before Thanksgiving | 1 | B | Sign in as brannigan.admin.<br>Test clock Wed, Nov 25, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Wed, Nov 25, 2026 3:01 PM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Mon, Nov 30 at 10:00 AM" and "We'll hold it through Mon, Dec 7." Not Friday: the branch is open but the warehouse is closed.<br>2. "Ready Tue, Dec 1 at 10:00 AM" and "We'll hold it through Tue, Dec 8." | 7 |   |   |   |   |   |
| 412-37 | WC-05 | Transfer: orders placed Thanksgiving Day to the Monday after | 1 |   | Sign in as brannigan.admin.<br>Test clock Thu, Nov 26, 2026 10:00 AM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Fri, Nov 27, 2026 9:00 AM. Read the box again.<br>3. Set the test clock to Sat, Nov 28, 2026 9:00 AM. Read the box again.<br>4. Set the test clock to Sun, Nov … | 1. Line reads "Transfer from our warehouse". Box: "Ready Tue, Dec 1 at 10:00 AM" and "We'll hold it through Tue, Dec 8."<br>2. "Ready Tue, Dec 1 at 10:00 AM" and "We'll hold it through Tue, Dec 8."<br>3. "Ready Tue, Dec 1 at 10:00 AM" and "We'll hold it through Tue, Dec 8."<br>4. "Ready Tue, Dec 1 … | 11 |   |   |   |   |   |
| 412-38 | WC-05 | Transfer: Christmas | 1 |   | Sign in as brannigan.admin.<br>Test clock Wed, Dec 23, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Wed, Dec 23, 2026 3:01 PM. Read the box again.<br>3. Set the test clock to Thu, Dec 24, 2026 9:00 AM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Mon, Dec 28 at 10:00 AM" and "We'll hold it through Wed, Jan 6." Not Thursday or Saturday: the warehouse is closed Dec 24 and 25 and on weekends.<br>2. "Ready Tue, Dec 29 at 10:00 AM" and "We'll hold it through Thu, Jan 7."<br>3. "Ready Tue, … | 8 |   |   |   |   |   |
| 412-39 | WC-05 | Transfer: New Year | 1 |   | Sign in as brannigan.admin.<br>Test clock Wed, Dec 30, 2026 3:00 PM.<br>Cart: 2 x PVC4-10, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 02 Elston. Read the box under the branch.<br>2. Set the test clock to Wed, Dec 30, 2026 3:01 PM. Read the box again.<br>3. Set the test clock to Thu, Dec 31, 2026 9:00 AM. Read the box again. | 1. Line reads "Transfer from our warehouse". Box: "Ready Mon, Jan 4 at 10:00 AM" and "We'll hold it through Mon, Jan 11."<br>2. "Ready Tue, Jan 5 at 10:00 AM" and "We'll hold it through Tue, Jan 12."<br>3. "Ready Tue, Jan 5 at 10:00 AM" and "We'll hold it through Tue, Jan 12." | 8 |   |   |   |   |   |
| 412-40 | WC-06 | Hold dates across Thanksgiving | 1 |   | Sign in as brannigan.admin.<br>Test clock Wed, Nov 18, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Thu, Nov 19, 2026 9:00 AM. Read the box again.<br>3. Set the test clock to Fri, Nov 20, 2026 9:00 AM. Read the box again.<br>4. Set the test clock to Mon, Nov … | 1. "Ready Wed, Nov 18 at 11:00 AM" and "We'll hold it through Wed, Nov 25."<br>2. "Ready Thu, Nov 19 at 11:00 AM" and "We'll hold it through Mon, Nov 30." Nov 26 and 27 do not count.<br>3. "Ready Fri, Nov 20 at 11:00 AM" and "We'll hold it through Tue, Dec 1."<br>4. "Ready Mon, Nov 23 at 11:00 AM" … | 8 |   |   |   |   |   |
| 412-41 | WC-06 | Hold dates across Christmas and New Year | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Dec 22, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read the box under the branch.<br>2. Set the test clock to Wed, Dec 23, 2026 9:00 AM. Read the box again.<br>3. Set the test clock to Mon, Dec 28, 2026 9:00 AM. Read the box again. | 1. "Ready Tue, Dec 22 at 11:00 AM" and "We'll hold it through Mon, Jan 4." Dec 24, 25 and 31 and Jan 1 do not count.<br>2. "Ready Wed, Dec 23 at 11:00 AM" and "We'll hold it through Tue, Jan 5."<br>3. "Ready Mon, Dec 28 at 11:00 AM" and "We'll hold it through Wed, Jan 6." | 7 |   |   |   |   |   |
| 412-42 | WC-06 | Reminder email on the third working day, 8:00 AM | 2 |   | Sign in as trilake.admin.<br>Test clock Mon, Nov 23, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else.<br>Do not run while anyone else has an order at Ready. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-310. Continue. Choose Bill to my account. Continue, then press Place Order. Write down the order number.<br>2. In the ERP simulator move the order to … | 1. Confirmation shows "Ready Mon, Nov 23 at 11:00 AM" and "We'll hold it through Wed, Dec 2."<br>3. No reminder for this order. Nov 26 and 27 are not working days.<br>4. Still no reminder.<br>5. One reminder for this order, sent to trilake.admin. | 15 |   |   |   |   |   |
| 412-43 | WC-06 | Not picked up by 8:00 PM on the hold date: cancelled, stock back, card refunded | 1 |   | Sign in as trilake.admin.<br>Test clock Mon, Nov 23, 2026 9:00 AM.<br>Cart: 2 x TSTAT-T4, nothing else.<br>Do not run while anyone else has an order at Ready. | 1. In the ERP simulator look up TSTAT-T4 and write down the Skokie stock. (12 after the nightly reset.)<br>2. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-311. Continue. Pay by card 4111 1111 1111 1111. … | 2. Merchandise \$189.00, Delivery charge \$0.00, Tax \$19.37, Total \$208.37. Confirmation shows "Ready Mon, Nov 23 at 11:00 AM" and "We'll hold it through Wed, Dec 2."<br>3. Stock is down by 2 (12 to 10).<br>4. Still Ready.<br>5. Cancelled.<br>6. Stock is back to the number from step 1 (12). The card … | 16 |   |   |   |   |   |
| 412-44 | WC-06 | Picked-up order gets no reminder and is not cancelled | 2 |   | Sign in as trilake.admin.<br>Test clock Mon, Nov 23, 2026 9:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else.<br>Do not run while anyone else has an order at Ready. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-312. Continue. Choose Bill to my account. Continue, then press Place Order.<br>2. In the ERP simulator move the order to Picking, Ready, then Picked … | 3. No reminder for this order.<br>4. Still Picked up. | 10 |   |   |   |   |   |
| 412-45 | WC-07 | Delivery-only items block will call, even when the branch has them | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 1 x BI2-21, 1 x BLR-100, 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 01 Pulaski. (Pulaski has 12 of BI2-21.)<br>2. Choose Delivery.<br>3. Choose Will Call. Go back to the cart, remove BI2-21 and BLR-100, go on to step 2. | 1. BI2-21 and BLR-100 both read "This item is delivery only." STRAP-34-100 reads "In stock at Pulaski". No ready time shows. Continue is off.<br>2. Continue is on.<br>3. Box: "Ready Tue, Nov 17 at 12:00 PM" and "We'll hold it through Tue, Nov 24." Continue is on. | 9 |   |   |   |   |   |
| 412-46 | WC-08 | Pickup name: 2 to 40 characters | 2 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Leave Pickup name empty. Enter mobile (847) 555-0199, PO number TL-320. Press Continue.<br>2. Enter J. Press Continue.<br>3. Copy this name from here and paste it in (41 characters): Bartholomew Christopherson-Vandenberg III<br>Press … | 1 to 3. Each time, under Pickup name: "Enter the name of the person picking up (2 to 40 characters)." The page stays on step 2.<br>4. Goes on to step 3, Payment.<br>5. Goes on to step 3, Payment. | 8 |   |   |   |   |   |
| 412-47 | WC-08 | Mobile number: what is accepted and what is not | 2 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Enter pickup name Lee Novak, PO number TL-321. Leave Mobile number empty. Press Continue.<br>2. Enter 847-555-01. Press Continue.<br>3. Enter 1-847-555-0199 (11 digits). Press Continue.<br>4. Enter 847-555-019A. Press Continue.<br>5. Enter … | 1 to 4. Each time, under Mobile number: "Enter a 10-digit mobile number." The page stays on step 2.<br>5 and 6. Each one goes on to step 3, Payment. | 10 |   |   |   |   |   |
| 412-48 | WC-09 | PO number required or optional, by account | 2 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Enter Pickup name Lee Novak, mobile (847) 555-0199. Leave PO number empty. Press Continue.<br>2. Sign out. Sign in as brannigan.buyer. Set the test clock to Tue, Nov 17, 2026 10:00 AM again. Put 2 x STRAP-34-100 in the cart.<br>3. Open the … | 1. Label reads "PO number (required)". Under it: "Enter a PO number. Your account requires one." The page stays on step 2.<br>3. Label reads "PO number (optional)". Goes on to step 3, Payment. | 8 |   |   |   |   |   |
| 412-49 | WC-09 | PO number: 20 characters, and characters not allowed | 2 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Enter Pickup name Lee Novak, mobile (847) 555-0199. Paste this PO number (21 characters): TL-2026/1117-Skokie12<br>Press Continue.<br>2. Enter TL#322. Press Continue.<br>3. Enter TL 322 (with a space). Press Continue.<br>4. Paste this PO … | 1 to 3. Each time, under PO number: "Use up to 20 letters, numbers, hyphens or slashes." The page stays on step 2.<br>4. Goes on to step 3, Payment. | 7 |   |   |   |   |   |
| 412-50 | WC-09 | PO number comes through exactly as typed | 1 |   | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number 00-tl/Lee-St/B. Continue. Choose Bill to my account. Continue, then press Place Order.<br>2. Open the confirmation email in staging mail.<br>3. In the ERP … | 1. PO number on the confirmation is 00-tl/Lee-St/B: same zeros, small letters, hyphens and slashes.<br>2. Same in the email.<br>3. Same on the pick ticket. | 10 |   |   |   |   |   |
| 412-51 | WC-10 | Delivery charge: none for will call, \$35.00 for delivery under \$500.00 | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 19 x STRAP-34-100, 26 x ELB-12-90, nothing else. | 1. Open the cart and go on to step 2. Leave Delivery selected, ship-to Oak Lawn. Read the order summary.<br>2. Choose Will Call, branch 01 Pulaski. Read the order summary.<br>3. Choose Delivery. Go back to the cart, remove ELB-12-90 and make it 20 x STRAP-34-100. Go on to step 2. | 1. Merchandise \$499.70, Delivery charge \$35.00, Tax \$49.97, Total \$584.67.<br>2. Merchandise \$499.70, Delivery charge \$0.00, Tax \$51.22, Total \$550.92.<br>3. Merchandise \$500.00, Delivery charge \$0.00, Tax \$50.00, Total \$550.00. Delivery is free at exactly \$500.00. | 9 |   |   |   |   |   |
| 412-52 | WC-10 | Tax follows the pickup branch, all six | 1 |   | Sign in as brannigan.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 20 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Choose branch 01 Pulaski. Read Tax and Total.<br>2. Change the branch to 02 Elston.<br>3. Change the branch to 03 Cicero.<br>4. Change the branch to 04 Skokie.<br>5. Change the branch to 06 Joliet.<br>6. Change the branch to 07 Hammond. | 1. Pulaski: Tax \$51.25, Total \$551.25.<br>2. Elston: Tax \$51.25, Total \$551.25.<br>3. Cicero: Tax \$53.75, Total \$553.75.<br>4. Skokie: Tax \$51.25, Total \$551.25.<br>5. Joliet: Tax \$43.75, Total \$543.75.<br>6. Hammond: Tax \$35.00, Total \$535.00. | 9 |   |   |   |   |   |
| 412-53 | WC-10 | Half a cent of tax rounds up | 1 |   | Sign in as calumet.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x BV-075-LF, nothing else.<br>Contract price on this account is \$16.75. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 07 Hammond. Read the order summary.<br>2. Change the branch to 01 Pulaski. | 1. Merchandise \$33.50, Delivery charge \$0.00, Tax \$2.35, Total \$35.85. (7% of \$33.50 is \$2.345.)<br>2. Merchandise \$33.50, Delivery charge \$0.00, Tax \$3.43, Total \$36.93. | 6 |   |   |   |   |   |
| 412-54 | WC-10 | Tax-exempt account pays no tax at any branch | 1 |   | Sign in as wscs.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 5 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 03 Cicero. Read the order summary.<br>2. Change the branch to 01 Pulaski, then 07 Hammond. | 1. Merchandise \$125.00, Delivery charge \$0.00, Tax \$0.00, Total \$125.00.<br>2. The same at both branches. | 6 |   |   |   |   |   |
| 412-55 | WC-11 | Good standing: account or card, pay by card | 1 | B | Sign in as trilake.admin.<br>Test clock Tue, Nov 17, 2026 10:00 AM.<br>Cart: 2 x STRAP-34-100, nothing else. | 1. Open the cart and go on to step 2. Choose Will Call. Branch is 04 Skokie. Enter Pickup name Lee Novak, mobile (847) 555-0199, PO number TL-330. Continue.<br>2. Look at the payment choices. Choose card and enter 4111 1111 1111 1111, any future expiry, any 3-digit code. Continue.<br>3. Press Place … | 2. "Bill to my account" and card are both offered.<br>3. Confirmation with Status: Received and total \$55.13. Payment shows as card, not your account. | 9 |   |   |   |   |   |

… (28 more rows in the original file)

**Sheet: Coverage**

| Requirement to case |   |   |   |
|---|---|---|---|
| Req | Requirement | Cases | Count |
| WC-01 | Choosing will call | 412-01, 412-02 | 2 |
| WC-02 | Branch picker | 412-03, 412-04, 412-05, 412-06, 412-07 | 5 |
| WC-03 | Stock check | 412-08, 412-09, 412-10, 412-11, 412-12, 412-13 | 6 |
| WC-04 | Ready time, in stock at the branch | 412-14, 412-15, 412-16, 412-17, 412-18, 412-19, 412-20, 412-21, 412-22, 412-23, 412-24, 412-25, 412-26, 412-27, 412-28, 412-29, 412-30 | 17 |
| WC-05 | Ready time, transfer | 412-31, 412-32, 412-33, 412-34, 412-35, 412-36, 412-37, 412-38, 412-39 | 9 |
| WC-06 | Hold period | 412-40, 412-41, 412-42, 412-43, 412-44 | 5 |
| WC-07 | Delivery-only items | 412-45 | 1 |
| WC-08 | Pickup contact | 412-46, 412-47 | 2 |
| WC-09 | PO number | 412-48, 412-49, 412-50 | 3 |
| WC-10 | Charges and tax | 412-51, 412-52, 412-53, 412-54 | 4 |
| WC-11 | Payment | 412-55, 412-56 | 2 |
| WC-12 | Order limits and approval | 412-57, 412-58, 412-59, 412-60, 412-61, 412-62, 412-63, 412-64 | 8 |
| WC-13 | Confirmation and messages | 412-65, 412-66, 412-67 | 3 |
| WC-14 | Status and cancelling | 412-68, 412-69 | 2 |
| WC-15 | Keyboard, screen reader, small screens | 412-70, 412-71, 412-72, 412-73 | 4 |
| RG | Regression (past defects) | 412-74, 412-75, 412-76, 412-77, 412-78, 412-79, 412-80, 412-81, 412-82, 412-83 | 10 |
| Total |   |   | 83 |
| Every clause of the spec to case |   |   |   |
| A case can appear more than once here, because one case can check several clauses. |   |   |   |
| Clause | What it says | Cases | Count |
| WC-01a | Delivery and Will Call offered, Delivery first | 412-01 | 1 |
| WC-01b | Switching hides and brings back ship-to | 412-01 | 1 |
| WC-01c | Choice and fields kept after going to the cart | 412-02 | 1 |
| WC-02a | Will call branches only, in order, with today's hours | 412-03, 412-04, 412-05 | 3 |
| WC-02b | Home branch selected, or "Choose a branch" | 412-03, 412-06 | 2 |
| WC-02c | Changing branch updates everything in place | 412-07 | 1 |
| WC-03a | Full quantity at the branch | 412-07, 412-08 | 2 |
| WC-03b | Branch short, warehouse covers it | 412-07, 412-08, 412-09, 412-10 | 4 |
| WC-03c | Branch plus warehouse not enough, or none | 412-10, 412-11 | 2 |
| WC-03d | Stock checked again at Place Order | 412-12, 412-13 | 2 |
| WC-04a | Plus 2 counter hours, up to the quarter hour | 412-14, 412-25, 412-30 | 3 |
| WC-04b | Counter closed, or under 2 hours to closing | 412-15, 412-16, 412-17, 412-18, 412-19, 412-20, 412-21, 412-22, 412-23, 412-24, 412-25, 412-26, 412-27, 412-28, 412-29, 412-30 | 16 |
| WC-05a | Transfer ordered by 3:00 PM on a working day | 412-09, 412-31, 412-32, 412-33, 412-34, 412-35, 412-36, 412-37, 412-38, 412-39, 412-61, 412-66 | 12 |
| WC-05b | Transfer ordered later, or on a non-working day | 412-31, 412-32, 412-33, 412-35, 412-36, 412-37, 412-38, 412-39 | 8 |
| WC-06a | Held through the fifth working day | 412-14, 412-15, 412-22, 412-31, 412-36, 412-40, 412-41 | 7 |
| WC-06b | Reminder on the third working day, 8:00 AM | 412-42, 412-44 | 2 |
| WC-06c | Cancelled at 8:00 PM on the hold date | 412-43, 412-44 | 2 |
| WC-07a | Delivery-only items | 412-45 | 1 |
| WC-08a | Pickup name | 412-46, 412-71 | 2 |
| WC-08b | Mobile number | 412-47, 412-71 | 2 |
| WC-08c | Text box starts unticked | 412-01, 412-67 | 2 |
| WC-09a | PO number required or optional | 412-48, 412-71 | 2 |
| WC-09b | PO number format, and shown as typed | 412-49, 412-50 | 2 |
| WC-10a | Delivery charge | 412-51, 412-65 | 2 |
| WC-10b | Tax rate and rounding | 412-07, 412-51, 412-52, 412-53, 412-65, 412-66 | 6 |
| WC-10c | Tax-exempt accounts | 412-54 | 1 |
| WC-11a | Good standing: account or card | 412-55 | 1 |
| WC-11b | Credit hold: card only | 412-56 | 1 |
| WC-12a | Order limit and roles | 412-57, 412-58, 412-63, 412-64, 412-82 | 5 |
| WC-12b | Pending approval | 412-58, 412-68 | 2 |
| WC-12c | Approve or decline | 412-59, 412-60, 412-61, 412-62 | 4 |
| WC-13a | Confirmation page | 412-65, 412-66 | 2 |
| WC-13b | Confirmation email | 412-65, 412-66 | 2 |
| WC-13c | Ready email and text | 412-67 | 1 |
| WC-14a | Status in My Orders | 412-68, 412-69 | 2 |
| WC-14b | Cancel order | 412-68, 412-69 | 2 |
| WC-15a | Keyboard and WCAG 2.1 AA | 412-70, 412-73 | 2 |
| WC-15b | Errors, focus, announcements | 412-46, 412-70, 412-71, 412-73 | 4 |

… (4 more rows in the original file)

**Sheet: Browsers**

| Browser runs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Browser | Case | Title | Run by | Date run | Result | Notes |
| Safari, iPhone | 412-01 | Delivery is selected first; switch to Will Call and back |   |   |   |   |
| Safari, iPhone | 412-02 | Will call details kept after going back to the cart |   |   |   |   |
| Safari, iPhone | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Safari, iPhone | 412-10 | Most we can supply, then one more |   |   |   |   |
| Safari, iPhone | 412-22 | Wednesday before Thanksgiving: in time, then too late |   |   |   |   |
| Safari, iPhone | 412-36 | Transfer: Wednesday before Thanksgiving |   |   |   |   |
| Safari, iPhone | 412-55 | Good standing: account or card, pay by card |   |   |   |   |
| Safari, iPhone | 412-58 | Buyer over the limit sends for approval |   |   |   |   |
| Safari, iPhone | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Safari, iPhone | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |
| Edge, Windows | 412-01 | Delivery is selected first; switch to Will Call and back |   |   |   |   |
| Edge, Windows | 412-02 | Will call details kept after going back to the cart |   |   |   |   |
| Edge, Windows | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Edge, Windows | 412-10 | Most we can supply, then one more |   |   |   |   |
| Edge, Windows | 412-22 | Wednesday before Thanksgiving: in time, then too late |   |   |   |   |
| Edge, Windows | 412-36 | Transfer: Wednesday before Thanksgiving |   |   |   |   |
| Edge, Windows | 412-55 | Good standing: account or card, pay by card |   |   |   |   |
| Edge, Windows | 412-58 | Buyer over the limit sends for approval |   |   |   |   |
| Edge, Windows | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Edge, Windows | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |
| Chrome, Android | 412-01 | Delivery is selected first; switch to Will Call and back |   |   |   |   |
| Chrome, Android | 412-02 | Will call details kept after going back to the cart |   |   |   |   |
| Chrome, Android | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Chrome, Android | 412-10 | Most we can supply, then one more |   |   |   |   |
| Chrome, Android | 412-22 | Wednesday before Thanksgiving: in time, then too late |   |   |   |   |
| Chrome, Android | 412-36 | Transfer: Wednesday before Thanksgiving |   |   |   |   |
| Chrome, Android | 412-55 | Good standing: account or card, pay by card |   |   |   |   |
| Chrome, Android | 412-58 | Buyer over the limit sends for approval |   |   |   |   |
| Chrome, Android | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Chrome, Android | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |
| Chrome, Mac | 412-01 | Delivery is selected first; switch to Will Call and back |   |   |   |   |
| Chrome, Mac | 412-02 | Will call details kept after going back to the cart |   |   |   |   |
| Chrome, Mac | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Chrome, Mac | 412-10 | Most we can supply, then one more |   |   |   |   |
| Chrome, Mac | 412-22 | Wednesday before Thanksgiving: in time, then too late |   |   |   |   |
| Chrome, Mac | 412-36 | Transfer: Wednesday before Thanksgiving |   |   |   |   |
| Chrome, Mac | 412-55 | Good standing: account or card, pay by card |   |   |   |   |
| Chrome, Mac | 412-58 | Buyer over the limit sends for approval |   |   |   |   |
| Chrome, Mac | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Chrome, Mac | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |
| Safari, Mac | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Safari, Mac | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Safari, Mac | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |
| Safari, iPad | 412-07 | Change the branch: stock, ready time, hold date and tax all follow |   |   |   |   |
| Safari, iPad | 412-65 | Place a will call order, in stock, billed to account (spec example 1) |   |   |   |   |
| Safari, iPad | 412-71 | Field errors: where they show and where the cursor goes |   |   |   |   |

**Sheet: Retests**

| Retests after fixes |   |   |   |   |
|---|---|---|---|---|
| Case | Defect | Date | Tester | Result |

**Sheet: Start here**

| Start here: how to run a case |   |
|---|---|
| What | How |
| Your list | "Run order" tab. Filter Tester to your name and work down. Click a case number to jump to it on the "Cases" tab. Cases stand alone, so if one is blocked, go on to the next. |
| 1. Sign in | https://staging.kedvalesupply.com, in Chrome, on the office network or VPN. User name is the one in the case plus @test.kedvalesupply.com (for example brannigan.admin@test.kedvalesupply.com). Passwords are in the team vault under "Staging test users". |
| 2. Set the test clock | Click the yellow box at the top of the page, type the date and time from the case, press Set. The clock does not tick. It goes back to the real time when you sign out, and you are signed out after 30 minutes idle. Look at the yellow box before you read any ready time: if the clock is wrong, the … |
| 3. Fill the cart | Empty the cart, then put in only what the case lists, in those quantities. |
| 4. Do the steps | Do them in order. Checkout has four steps across the top of the page: 1 Cart, 2 How do you want to get it?, 3 Payment, 4 Review and place order. "Step 2" in a case means that second page. "The box" is the colored box under the branch with the ready time and hold date: green when everything is at … |
| After changing the clock | Check that Will Call and the branch are still selected, and choose them again if not. If the box has not changed, reload the page once and write in Notes that you had to. |
| 5. Compare | Check every part against Expected result: day, date, time, cents, and the words inside quotation marks. The numbers match the step numbers. Short reasons such as (Cicero is closed Saturday) are there to help you and are not on the page. |
| 6. Write it down | Fill in Tester, Date run and Result. Pass: everything matched. Fail: anything did not match, even by a minute or a cent. Blocked: you could not run it. For a fail or a block, write what you saw in Notes. |
| 7. Log a fail | The same day, in the tracker, component Will Call, Cart or Checkout. Give the case number, browser, test clock setting, steps and a screenshot with the yellow box in view. Put the WEB number in Defect. Then carry on; do not stop to work out why. |
| Your sign-ins | Tariq: brannigan.admin, calumet.admin, nwcomfort.admin.<br>Kelly: brannigan.buyer, brannigan.view, rockrun.admin, trilake.admin, trilake.buyer, wscs.admin.<br>Use only your own. Two people on one sign-in can change each other's cart. |
| Stock is shared | Place an order only when the case says so, and only in the quantities given. Everyone uses the same stock, and some cases need an exact number. Orders are wiped and stock is put back at 2:00 AM. |
| ERP simulator | https://staging.kedvalesupply.com/erp-sim. Look up an order to move it on, an item to see or change stock. If a case changes stock, do the last step that puts it back, even when the case fails. "Run scheduled jobs" acts on every order on staging, so press it only in 412-42, 412-43 and 412-44. |
| Mail and texts | https://staging.kedvalesupply.com/mail and https://staging.kedvalesupply.com/texts, newest first. Nothing leaves staging, so any phone number in a case is safe to use. |
| Test cards | Approved 4111 1111 1111 1111. Declined 4000 0000 0000 0002. Any future expiry, any 3-digit code. |
| What it should look like | Will\_Call\_Screens\_revC.pdf, pages 1 to 4. |
| Stuck? | The case or the result: Zachary Stephens. Staging itself: Jonathan Papadakis, ext. 214. |

**Sheet: Run order**

| Run order for the first pass |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Estimated minutes, out of 150 a day each. Tariq: Mon 104, Tue 106, Wed 104, Thu 98. Kelly: Mon 93, Tue 92, Wed 74, Thu 48. |   |   |   |   |   |   |   |   |
| The time left over each day is for logging failures. Anything not finished moves to the next day; Thursday has the most room. |   |   |   |   |   |   |   |   |
| Tester | Day | Order | Case | Title | Sign-in | Priority | Est. min | Watch for |
| Tariq | Mon 16 | 1 | 412-01 | Delivery is selected first; switch to Will Call and back | brannigan.admin | 2 | 8 | A short one to get used to the clock and the cart |
| Tariq | Mon 16 | 2 | 412-65 | Place a will call order, in stock, billed to account (spec example 1) | brannigan.admin | 1 | 13 |   |
| Tariq | Mon 16 | 3 | 412-03 | Branch list: six branches, in order, with weekday hours | brannigan.admin | 1 | 7 |   |
| Tariq | Mon 16 | 4 | 412-07 | Change the branch: stock, ready time, hold date and tax all follow | brannigan.admin | 1 | 9 |   |
| Tariq | Mon 16 | 5 | 412-14 | Two hours on, rounded up to the quarter hour | brannigan.admin | 1 | 7 |   |
| Tariq | Mon 16 | 6 | 412-15 | Last in-time minute on a weekday, and just after (spec example 2) | brannigan.admin | 1 | 7 |   |
| Tariq | Mon 16 | 7 | 412-19 | Friday afternoon: which branches open Saturday | brannigan.admin | 1 | 11 |   |
| Tariq | Mon 16 | 8 | 412-20 | Saturday morning: last in-time minute, and just after | brannigan.admin | 1 | 10 |   |
| Tariq | Mon 16 | 9 | 412-22 | Wednesday before Thanksgiving: in time, then too late | brannigan.admin | 1 | 7 |   |
| Tariq | Mon 16 | 10 | 412-23 | Wednesday before Thanksgiving, 4:00 PM: every branch | brannigan.admin | 1 | 11 |   |
| Tariq | Mon 16 | 11 | 412-36 | Transfer: Wednesday before Thanksgiving | brannigan.admin | 1 | 7 |   |
| Tariq | Mon 16 | 12 | 412-31 | Transfer: weekday cut-off: 3:00 PM, then 3:01 PM | brannigan.admin | 1 | 7 |   |
| Tariq | Tue 17 | 1 | 412-05 | Branch list: hours Thanksgiving Day, Friday and Saturday | brannigan.admin | 1 | 9 |   |
| Tariq | Tue 17 | 2 | 412-24 | Order placed on Thanksgiving Day | brannigan.admin | 1 | 6 |   |
| Tariq | Tue 17 | 3 | 412-25 | Friday after Thanksgiving: before opening and up to 10:00 AM | brannigan.admin | 1 | 9 |   |
| Tariq | Tue 17 | 4 | 412-26 | Friday after Thanksgiving, 10:01 AM: every branch | brannigan.admin | 1 | 11 |   |
| Tariq | Tue 17 | 5 | 412-27 | Weekend after Thanksgiving runs on normal weekend hours | brannigan.admin | 1 | 9 |   |
| Tariq | Tue 17 | 6 | 412-35 | Transfer: Tuesday before Thanksgiving | brannigan.admin | 1 | 7 |   |
| Tariq | Tue 17 | 7 | 412-37 | Transfer: orders placed Thanksgiving Day to the Monday after | brannigan.admin | 1 | 11 |   |
| Tariq | Tue 17 | 8 | 412-33 | Transfer: Friday cut-off and the weekend | brannigan.admin | 1 | 9 |   |
| Tariq | Tue 17 | 9 | 412-28 | Christmas Eve: counters close at 12:00 PM | brannigan.admin | 1 | 10 |   |
| Tariq | Tue 17 | 10 | 412-29 | New Year's Eve and New Year's Day | brannigan.admin | 1 | 9 |   |
| Tariq | Tue 17 | 11 | 412-38 | Transfer: Christmas | brannigan.admin | 1 | 8 |   |
| Tariq | Tue 17 | 12 | 412-39 | Transfer: New Year | brannigan.admin | 1 | 8 |   |
| Tariq | Wed 18 | 1 | 412-08 | Last unit at the branch, then one more | brannigan.admin | 1 | 7 |   |
| Tariq | Wed 18 | 2 | 412-09 | One short line moves the whole order to the transfer time (spec example 3) | brannigan.admin | 1 | 6 |   |
| Tariq | Wed 18 | 3 | 412-10 | Most we can supply, then one more | brannigan.admin | 1 | 9 |   |
| Tariq | Wed 18 | 4 | 412-11 | None at the branch or the warehouse | brannigan.admin | 2 | 7 |   |
| Tariq | Wed 18 | 5 | 412-16 | Elston and Joliet close at 4:30 PM | brannigan.admin | 1 | 8 |   |
| Tariq | Wed 18 | 6 | 412-17 | Cicero, Skokie and Hammond close at 5:00 PM Central | brannigan.admin | 1 | 9 |   |
| Tariq | Wed 18 | 7 | 412-18 | Orders placed overnight and before opening | brannigan.admin | 1 | 8 |   |
| Tariq | Wed 18 | 8 | 412-21 | Saturday and Sunday orders when the counter is closed | brannigan.admin | 1 | 8 |   |
| Tariq | Wed 18 | 9 | 412-30 | Closing cut-off passes between step 2 and Place Order | brannigan.admin | 1 | 10 | Change the clock on the review page, not before |
| Tariq | Wed 18 | 10 | 412-66 | Place a transfer order over Thanksgiving | brannigan.admin | 1 | 12 |   |
| Tariq | Wed 18 | 11 | 412-40 | Hold dates across Thanksgiving | brannigan.admin | 1 | 8 |   |
| Tariq | Wed 18 | 12 | 412-32 | Transfer: orders just before and just after midnight | brannigan.admin | 1 | 6 |   |
| Tariq | Wed 18 | 13 | 412-34 | Transfer: Veterans Day is a normal working day | brannigan.admin | 1 | 6 |   |
| Tariq | Thu 19 | 1 | 412-76 | WEB-1052: cart emptied after time-out | nwcomfort.admin | 1 | 9 | Start it first, in an Incognito window, then carry on |
| Tariq | Thu 19 | 2 | 412-02 | Will call details kept after going back to the cart | brannigan.admin | 2 | 7 |   |
| Tariq | Thu 19 | 3 | 412-04 | Branch list: hours on a normal Saturday and Sunday | brannigan.admin | 1 | 7 |   |
| Tariq | Thu 19 | 4 | 412-41 | Hold dates across Christmas and New Year | brannigan.admin | 1 | 7 |   |
| Tariq | Thu 19 | 5 | 412-45 | Delivery-only items block will call, even when the branch has them | brannigan.admin | 1 | 9 |   |
| Tariq | Thu 19 | 6 | 412-51 | Delivery charge: none for will call, \$35.00 for delivery under \$500.00 | brannigan.admin | 1 | 9 |   |
| Tariq | Thu 19 | 7 | 412-52 | Tax follows the pickup branch, all six | brannigan.admin | 1 | 9 |   |
| Tariq | Thu 19 | 8 | 412-75 | WEB-1038: double click on Place Order creates two orders | brannigan.admin | 1 | 9 |   |
| Tariq | Thu 19 | 9 | 412-79 | WEB-1119: line total wrong when quantity is over 999 | brannigan.admin | 2 | 5 |   |
| Tariq | Thu 19 | 10 | 412-74 | WEB-1021: delivery charge added twice | brannigan.admin | 1 | 7 |   |
| Tariq | Thu 19 | 11 | 412-83 | WEB-1179: contract price falls back to list after a quantity change | calumet.admin | 1 | 7 |   |
| Tariq | Thu 19 | 12 | 412-53 | Half a cent of tax rounds up | calumet.admin | 1 | 6 |   |
| Tariq | Thu 19 | 13 | 412-06 | Home branch does not offer will call | nwcomfort.admin | 2 | 7 | Only after 412-76 is finished: same sign-in |
| Kelly | Mon 16 | 1 | 412-71 | Field errors: where they show and where the cursor goes | trilake.admin | 2 | 6 |   |
| Kelly | Mon 16 | 2 | 412-55 | Good standing: account or card, pay by card | trilake.admin | 1 | 9 |   |
| Kelly | Mon 16 | 3 | 412-69 | Status through to Picked up; no cancelling from Picking on | trilake.admin | 1 | 12 | Uses the ERP simulator |
| Kelly | Mon 16 | 4 | 412-57 | Buyer exactly at the order limit, then just over | brannigan.buyer | 1 | 8 |   |
| Kelly | Mon 16 | 5 | 412-58 | Buyer over the limit sends for approval | trilake.buyer | 1 | 12 | Uses the ERP simulator |
| Kelly | Mon 16 | 6 | 412-59 | Admin approves: ready time counts from the approval | trilake.buyer | 1 | 12 | Two windows, one for each sign-in |

… (27 more rows in the original file)

## R4.12\_Will\_Call\_Test\_Plan.docx

[Open the file](output/R4.12_Will_Call_Test_Plan.docx) · Word document, 41 KB

**Test Plan: R4.12 Will Call**

| Feature      | Will Call on the web (WEB-1184), spec v1.3 |
|--------------|--------------------------------------------|
| Version      | 1.0, November 12, 2026                     |
| Written by   | Zachary Stephens                           |
| Cases        | R4.12_Will_Call_Test_Cases.xlsx            |
| Release date | Tuesday, December 1, 2026                  |

#### 1. What we are testing

A signed-in customer can place a will call order on the website, see when it will be ready, and pick it up at one of six branches. We are testing that the ready time and hold date are right for every branch and every kind of day, that stock, tax, charges and approvals are right, and that nothing we already had in cart and checkout has broken.

Ready times get the most cases. Last year customers were told Friday pickup after Thanksgiving and found a locked door, so there are cases for each day from the Tuesday before Thanksgiving to the Monday after, for Saturdays at all six branches, and for Christmas and New Year.

#### 2. What we are not testing

- What the spec leaves out of this release: guest checkout, splitting an order or a pickup, curbside, choosing a pickup time, paying at the counter, and will call at Elk Grove and Waukegan. We only check that those two branches are not offered.

- What the counter does in the ERP. We use the ERP simulator to move orders along.

- Live tax rates. Staging has fixed rates, so this shows that the right branch's rate is used, not that the rate itself is right.

- Load. About 310 will call orders a week is small next to what checkout already carries.

- A full accessibility audit. We check step 2 by keyboard, screen reader, contrast, zoom and at 320 pixels.

#### 3. How we are testing it

By hand, on staging, from written cases. There are 83 cases: 73 for the new feature and 10 regression cases. Kelly and Tariq run 81 of them as the first pass on Chrome for Windows. The web team runs the other two, 412-73 (screen reader) and 412-78 (iPhone only), and repeats the B and S cases on the other browsers.

House rule on regression: every Severity 1 and Severity 2 defect fixed in Cart or Checkout in the last 12 months gets one case, named with its defect number. The October export gives ten. WEB-1033 (a duplicate) and WEB-1071 (could not be reproduced) were never fixed, so they get none.

A wrong ready time, hold date or branch counts as a wrong order, so those cases are Priority 1. That is why the share of Priority 1 is higher than in June.

The unit tests run on every build and are not covered here.

| **Area**                                       | **Cases** | **Priority 1** | **Minutes** |
|------------------------------------------------|-----------|----------------|-------------|
| Choosing will call (WC-01)                     | 2         | 0              | 15          |
| Branch picker (WC-02)                          | 5         | 4              | 39          |
| Stock check (WC-03)                            | 6         | 5              | 53          |
| Ready time, in stock at the branch (WC-04)     | 17        | 17             | 150         |
| Ready time, transfer (WC-05)                   | 9         | 9              | 69          |
| Hold period (WC-06)                            | 5         | 3              | 56          |
| Delivery-only items (WC-07)                    | 1         | 1              | 9           |
| Pickup contact (WC-08)                         | 2         | 0              | 18          |
| PO number (WC-09)                              | 3         | 1              | 25          |
| Charges and tax (WC-10)                        | 4         | 4              | 30          |
| Payment (WC-11)                                | 2         | 2              | 18          |
| Order limits and approval (WC-12)              | 8         | 7              | 78          |
| Confirmation and messages (WC-13)              | 3         | 2              | 39          |
| Status and cancelling (WC-14)                  | 2         | 1              | 24          |
| Keyboard, screen reader, small screens (WC-15) | 4         | 0              | 44          |
| Regression (past defects)                      | 10        | 9              | 79          |
| Total                                          | 83        | 65             | 746         |

#### 4. Environment and test data

Staging, with the test clock for order times, the ERP simulator for stock and order status, and the staging mail and texts pages. Every case gives its own sign-in, clock setting and cart, and no case depends on another.

10442 Brannigan (Pulaski) carries most ready times, and its Buyer has a \$1,500.00 limit. 11807 Tri-Lake (Skokie) carries approvals: PO required, Buyer limit \$750.00. 12015 Northwest Comfort has a home branch with no will call. 12660 West Suburban Charter Schools is tax exempt, 13093 Rock Run is on credit hold, and 13378 Calumet (Hammond) has a contract price.

Orders and stock go back to their starting point at 2:00 AM. During the day everyone uses the same stock, so the cases that need an exact number use items no other case orders, and the cases that do place orders use items with plenty. Kelly and Tariq each have their own sign-ins, so they do not change each other's cart. The web team does its browser runs in the mornings for the same reason.

The test clock goes back to real time when a sign-in ends, and a sign-in ends after 30 minutes idle. Check the yellow box before believing a wrong time.

#### 5. Browsers and devices

House rule: take checkout sessions for the last three full months. A browser and operating system pair with 5% or more gets the full pass (all B cases). From 2% up to 5% gets the smoke pass (S cases). Under 2% is not tested. Shares below are August to October 2026, out of 21,396 checkout sessions.

| **Browser and system** | **Share of checkout sessions** | **Pass**              | **Device**              |
|------------------------|--------------------------------|-----------------------|-------------------------|
| Chrome, Windows        | 33.2%                          | First pass, all cases | Office PCs              |
| Safari, iPhone         | 19.1%                          | Full                  | Web team iPhone 14      |
| Edge, Windows          | 16.9%                          | Full                  | Office PCs              |
| Chrome, Android        | 12.0%                          | Full                  | Web team Pixel 7        |
| Chrome, Mac            | 5.8%                           | Full                  | Web team MacBook Air    |
| Safari, Mac            | 4.2%                           | Smoke                 | Web team MacBook Air    |
| Safari, iPad           | 2.9%                           | Smoke                 | Web team iPad (9th gen) |

That is 10 B cases on four browsers and 3 S cases on two, about 6.7 hours for the web team. Since June, Chrome on Mac has moved up to full, Safari on Mac has moved down to smoke, and the iPad comes off the shelf. Firefox on Windows (1.5%) and Samsung Internet (1.4%) are under 2% and not tested.

#### 6. People and dates

| **When**                    | **What**                                                                                                                      | **Who**                                        |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Fri, Nov 13                 | Build on staging by end of day.                                                                                               | Kwame                                          |
| Mon, Nov 16, morning        | Web team runs the S cases as a check before handing over, and checks branch hours, the calendar and stock against the sheets. | Zachary, Kwame                                 |
| Mon, Nov 16 to Thu, Nov 19  | First pass, 1:00 to 3:30 PM each day. Monday starts with 20 minutes on how to run a case.                                     | Kelly Khoury, Tariq Parker                     |
| Tue, Nov 17, morning        | Browser passes: iPhone, Android, iPad                                                                                         | Zachary                                        |
| Wed, Nov 18, morning        | Browser passes: Edge, then both Mac browsers                                                                                  | Kwame                                          |
| Thu, Nov 19, morning        | 412-73, 412-78 and any browser runs left                                                                                      | Zachary                                        |
| Fri, Nov 20                 | Fixes                                                                                                                         | Kwame                                          |
| Mon, Nov 23 and Tue, Nov 24 | Retests, and any regression case near a fix                                                                                   | Zachary                                        |
| Wed, Nov 25, 10:00 AM       | Go or no-go                                                                                                                   | Ruben Herrera, Janice Santiago, Kwame, Zachary |
| Tue, Dec 1                  | Live                                                                                                                          | Kwame, Jonathan Papadakis                      |

The first pass is estimated at 719 minutes: 412 for Tariq and 307 for Kelly. They have 1,200 minutes between them, and no day is booked over 106 of its 150 minutes. The rest is for Monday's walk-through, logging failures, and a first-time tester needing longer. The Run order tab has each person's list by day, ready times first.

#### 7. Start and stop rules

We start when the build is on staging, the S cases pass, test accounts sign in, and stock, branch hours and the calendar match the data sheets.

We stop and send the build back if an S case fails, or if staging is down for more than half a day.

We are done, and can go live, when:

- Every Priority 1 case has been run and passes.

- Every other case has been run, and at least 90% of them pass.

- No Severity 1 or 2 defect is open.

- Each open Severity 3 or 4 defect has an owner and a release.

#### 8. Defects

Log each failure in the tracker the same day, under component Will Call (Kwame to add it), Cart or Checkout, with the case number, browser, test clock setting, steps and a screenshot. Put the WEB number in the case sheet. Kwame looks at new ones at 4:00 PM each day. A fix made during the week goes on staging between 7:00 and 8:00 the next morning.

| **Severity** | **Meaning**                                                                                                 | **Fix by**              |
|--------------|-------------------------------------------------------------------------------------------------------------|-------------------------|
| 1            | Wrong order, wrong charge, wrong ready time or hold date, data shown to the wrong account, or checkout down | Same day                |
| 2            | A customer cannot finish, or the order needs a person to correct it                                         | Before retest           |
| 3            | Wrong or confusing, with a way round it                                                                     | Before release if small |
| 4            | Looks or wording                                                                                            | Any release             |

#### 9. Risks

| **Risk**                                                                           | **What we are doing about it**                                                                                          |
|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| A customer is sent to a closed counter on a short day, holiday or Saturday         | Cases 412-04, 412-05, 412-19 to 412-29, 412-33 and 412-35 to 412-39, covering all six branches                          |
| We go live after Thanksgiving, so the first real short days are December 24 and 31 | Christmas and New Year cases are Priority 1 too. Luis to confirm the December hours with the branches before December 1 |
| Kelly and Tariq are not available after November 19                                | Zachary does the retests. Kwame does not retest his own fixes                                                           |
| The build lands late on the 13th, or the S cases fail on Monday                    | If the first pass starts on Tuesday, three days still hold 900 minutes against 719                                      |
| A late fix. After go or no-go only Monday, November 30 is left before we go live   | No fixes after November 24 without Ruben's say. Otherwise move the date                                                 |
| The reminder and end-of-hold jobs act on every order on staging                    | Only Kelly runs them, on Wednesday, when no other order is at Ready                                                     |
| Time zones, as in WEB-1132 in June                                                 | Cases on both sides of midnight and of each cut-off, and Hammond checked on Central time                                |

The spec is final, but it leaves these points open. Each needs an answer before go or no-go.

| **Point**                                                                                                                                          | **What the cases do**                                                | **Who decides** |
|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|-----------------|
| An order placed exactly 2 hours before closing is ready at the minute the counter closes. On Friday, November 27 and December 24 that is 12:00 PM. | Expect it, because WC-04 asks for it (412-25, 412-28).               | Janice, Luis    |
| The cut-off passes while the customer is checking out. Step 2 said today, the confirmation says tomorrow. The spec gives no warning message.       | Expect the later time on the confirmation (412-30), with no warning. | Janice          |
| At approval, branch and warehouse together can no longer cover the order.                                                                          | No case. There is no expected result.                                | Janice, Kwame   |
| When a card is charged on an order waiting for approval.                                                                                           | No case.                                                             | Janice, Mary    |
| When a customer cancels, whether stock goes back and the card is refunded. The spec says so only for the end of the hold.                          | Check the status only (412-68).                                      | Janice          |
| If the counter stages an order late, whether the hold counts from the promised date or the real one.                                               | Keep both on the same day, so the answer does not matter.            | Janice, Luis    |
| Where a card refund shows on staging. The staging notes do not say.                                                                                | 412-43 looks in the ERP simulator. Needed by Wednesday the 18th.     | Jonathan        |
| The phone drawing (screen 4) shows no branch hours in the picker. WC-02 asks for them.                                                             | Expect the hours on phones as well.                                  | Kwame           |

#### 10. Sign-off

| **Name**        | **Role**               | **Date** |
|-----------------|------------------------|----------|
| Ruben Herrera   | Director of E-commerce |          |
| Janice Santiago | Digital Products       |          |
