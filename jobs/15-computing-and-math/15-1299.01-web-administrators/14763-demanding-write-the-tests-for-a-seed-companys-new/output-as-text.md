# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cover-note-to-timothy.docx

[Open the file](output/cover-note-to-timothy.docx) · Word document, 38 KB

To Timothy Carlson. For Friday, December 18, 2026.

The tests fit the 29th, with less than half an hour to spare for each of them in the morning and an hour for re-checks after 2:15. But three settings on staging already break the rules. Unless Randy fixes them first, C-15, C-39 and C-50 will fail and eat up the day. Everything else in the settings file that the rules cover does match them.

#### Randy to fix before the 29th

1.  **Early-order discount ends at 6:59 pm on January 31,** not 11:59. The end time was entered in UTC. It should read 2027-02-01T04:59:59Z. This is the Bangor lady's complaint from last January (T26-07).

2.  **Wednesday cutoff is noon only until March 14.** When the clocks change it becomes 1:00 pm, as it did last April (T26-24). One UTC time can't be right all season. He needs to make it follow Eastern time, and soon: a code fix made on the 29th would come too late in the day to re-check.

3.  **A two-box order can be charged only once.** The setting allows one charge for each authorization, so the second box would ship unpaid. It should be 2, and Harborline has to allow it.

#### Answers I need before the 29th

| **Who**     | **Question**                                                                                                                                                                                                            |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Randy**   | **How long does Harborline hold an authorization?** An order taken in January for a May box has to be charged four months later. If the hold runs out first, we ship and can't collect. I would not open until we know. |
| **Randy**   | Orders paid on the old site but not shipped by January 4: will Mark Shipped charge them again?                                                                                                                          |
| **Randy**   | Staging now sends real mail. Can Luz and Deepa open the testorders inbox? What sends the forgot-password e-mail, now the old mail server is gone? Can the live site go back to 26.4 if the 4th goes badly?              |
| **Randy**   | If a placed order needs a re-check after noon, will he lengthen the callback limit on staging? Without that, new orders stay stuck once the clock has moved.                                                            |
| **Brian**   | The rules don't say when we charge for a gift card or a farm pickup, since no box ships. They also don't say how the \$10 code or a gift card is divided between two boxes.                                             |
| **Michael** | If a card is refused when the box ships, does the box wait? C-41 only checks that the office says so.                                                                                                                   |
| **You**     | Is the 10 lb limit for each order or for the season? We list 20 lb packs of Rose Finn Apple and German Butterball that nobody can buy under it.                                                                         |
| **You**     | If it is no-go, what opens on January 4? Logan's catalogs will be out and there is no second test day.                                                                                                                  |
| **You**     | Are you happy with my list of what stops the release (procedure, section 5) and of what the order e-mail must say? The rules cover only the ship week in the e-mail.                                                    |

#### Not tested by January 4

- **Real cards and live mail.** Staging uses Harborline's test server. I suggest one staff order on the 4th with a real card, shipped the same day, with Michael and Brian told first.

- **Charging a card weeks after the order.** The test server keeps real time, so we can't jump ahead.

- **Macs and Samsung's own browser,** 9% of this year's orders. Neither is on Luz's list of what we have. The screen reader is tested on the PC only.

- **A busy day.** January brought 31% of this year's orders. Two testers can't show how the site holds up.

- **Most prices and ZIP codes.** The cases touch 41 of 160 prices and 27 of 910 ZIP areas. If Randy sends me an export from staging, I'll compare them all before the 29th.

- **Freight quotes after the order page, potatoes closing on June 2 (C-52),** and reordering from an old season's order. C-52 can wait for the next release.

- **Menus, search and forms (7 cases)** come last on the 29th and may be skipped. Randy hasn't changed them.

**From the trouble log:** 24 of the 45 entries were faults in taking orders, and only 6 of those were closed as "Site bug". Each one is matched to a case. Two that were logged as bugs weren't: the site was right about the 9% discount (T26-03) and about Montana (T26-08).

## order-site-27.1-test-workbook.xlsx

[Open the file](output/order-site-27.1-test-workbook.xlsx) · Excel workbook, 80 KB

**Sheet: Start here**

| Order site 27.1, test day |   |   |   |
|---|---|---|---|
| Tuesday, December 29, 2026. For Luz and Deepa. |   |   |   |
| How to use this workbook |   |   |   |
| 1 | Deepa and Luz each work in their own copy. Put your name on the end of the file name. |   |   |
| 2 | Open "Running order", find your name and work down the list. Click a case number to jump to it. |   |   |
| 3 | Do what the case says, then check every line under "You should see". The order page, the e-mail and the office all count. |   |   |
| 4 | Pick Pass or Fail under Result. One cent off is a Fail. If you are not sure, it is a Fail and say why. |   |   |
| 5 | On a Fail, fill in the next line on "Failures", take a picture of the screen, call Randy, and go on to the next case. |   |   |
| Three things that can do real harm |   |   |   |
| 1 | Staging sends real e-mail now. Use only the testorders addresses written in the cases. Never sign in as a real customer or type a real customer's address. The one exception is your own address in C-41. |   |   |
| 2 | Staging is a copy of the live site, with real people's orders in it. In the office, press Mark Shipped only on an order named Test. |   |   |
| 3 | Leave the clock alone until noon. Once it is moved, the card company's messages look too old to the site, so new orders would stay Pending: no e-mail, no Mark Shipped. |   |   |
| Set up, 8:30 to 9:00 (Luz). It must be done that morning: staging is wiped at 2:00 am |   |   |   |
|   | Do this | Minutes | Write down |
| 1 | Ask Randy which build is on staging and that it is the one to test. | 2 | Build: |
| 2 | Open https://staging.prestileseed.com in Chrome, Edge and Firefox. Open the office in Chrome at https://staging.prestileseed.com/office and sign in. Look at Office &gt; System &gt; Clock. It shows today. It is in UTC, five hours ahead of us, so 8:30 am reads 13:30. | 4 | Clock read: |
| 3 | Open the testorders@prestileseed.com inbox. This is where every test e-mail lands. The old mail trap at /mail is gone. | 2 |   |
| 4 | Make a customer account at /account/new. Name Test C-31, e-mail testorders+31@prestileseed.com, address 100 Main Street, Watertown NY 13601. | 2 | Password:<br>New password after C-37: |
| 5 | Make a second one. Name Test C-22, e-mail testorders+22@prestileseed.com, address 100 Main Street, Fort Kent ME 04743. Open it in the office. Tick Farm, then Exemption on file. | 3 | Password: |
| 6 | Office &gt; Gift cards. Make one for \$100 and one for \$50. | 3 | \$100 card, for C-21:<br>\$50 card, for C-40: |
| 7 | Headphones out of your drawer. iPhone, iPad and Android charged and on the Wi-Fi. Bench PC on. | 4 |   |
| Cards for staging. No real money. Use 12/29 and 123 |   |   |   |
|   | 4111 1111 1111 1111 | Approved. Use this unless the case says otherwise. |   |
|   | 4000 0000 0000 0002 | Declined at checkout. C-32 only. |   |
|   | 4000 0000 0000 0341 | Approved at checkout, refused when the box ships. C-41 only. |   |
| If you get stuck |   |   |   |
| 1 | If an item you need is out of stock, set it to 50 at Office &gt; Catalog &gt; Stock and carry on. Not in C-43, where running out is the test. |   |   |
| 2 | If a form wants a phone number, use 207-555-0100. |   |   |
| 3 | If you do a case a second time, put a b in the address: testorders+39b@prestileseed.com. The site treats it as a new customer. For C-40 and C-21 make a new gift card. |   |   |
| 4 | If you are running late, keep to the placed orders first. A placed order missed in the morning cannot be done after noon unless Randy changes a setting. An order page can. |   |   |

**Sheet: Running order**

| Running order, Tuesday, December 29 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Find your name and work down. Click a case number to jump to it. The Result column fills itself in from the Cases sheet. |   |   |   |   |   |   |   |
| Where we stand |   |   |   |   |   |   |   |
| Must-pass cases |   |   | 39 |   |   |   |   |
| Passed |   |   | 0 |   |   |   |   |
| Failed and not fixed |   |   | 0 |   |   |   |   |
| Not run yet |   |   | 39 |   |   |   |   |
| Not ready: 39 must-pass cases still to pass. |   |   |   |   |   |   |   |
| The day, and what to type in the clock (Office &gt; System &gt; Clock) |   |   |   |   |   |   |   |
| When | Who |   | What |   | Site clock: what to type, and what it shows |   |   |
| 8:30 | Luz |   | Set up staging. The steps are on the sheet "Start here". 30 minutes. |   | Today's date and time |   |   |
| 9:00 | Luz and Deepa |   | Morning cases, both on their own lists. |   | Do not touch<br>Today's date and time |   |   |
| 10:15 | Luz and Deepa |   | C-43 together. |   | Do not touch |   |   |
| 10:50 | Luz and Deepa |   | Anything that needs a fix to the code has to be with Randy by now if it is to be re-checked before noon. |   |   |   |   |
| 12:00 | Luz |   | Last thing before lunch: set the clock. If a placed order is still waiting on a fix, tell Randy first. He has to lengthen the callback time limit on staging or it cannot be checked after lunch. Deepa goes back to the phones. |   | 2027-02-01T04:20:00Z<br>Sunday, January 31, 11:20 pm. At 12:30 it will read between 11:35 and 11:50 pm |   |   |
| 12:30 | Luz |   | C-15 first, before midnight on the site. Then C-20, C-26 and C-03 while you wait for midnight. Then C-16, C-10 and C-47. |   | Let it run<br>Passes midnight at about 12:55 |   |   |
| 1:15 | Luz |   | Set the clock. Site is off about 15 minutes. Copy Deepa's results into this workbook meanwhile. |   | 2027-03-03T16:50:00Z<br>Wednesday, March 3, 11:50 am |   |   |
| 1:30 | Luz |   | C-28. |   | Let it run<br>Passes noon at about 1:40 |   |   |
| 1:45 | Luz |   | Set the clock. Site is off about 15 minutes. |   | 2027-04-21T15:50:00Z<br>Wednesday, April 21, 11:50 am |   |   |
| 2:00 | Luz |   | C-50. |   | Let it run<br>Passes noon at about 2:10 |   |   |
| 2:15 | Luz |   | Last call to Randy for a code fix. It takes him about an hour, so later than this it cannot be re-checked today. |   | Do not move it again, unless it is to re-check C-50 |   |   |
| 2:15 | Luz |   | Re-checks first. Then any must-pass case not done. Then C-38, C-01, C-02, C-04, C-06, C-07, C-05. |   |   |   |   |
| 3:15 | Luz |   | Last re-check done. If Randy lengthened the callback limit, he puts it back to 300 now. Save. Give Timothy the counts, the workbook and the Failures sheet. |   |   |   |   |
| 3:30 | Luz |   | Leaves. |   |   |   |   |
| 4:00 | Timothy |   | Go or no-go to Wayne. |   |   |   |   |
| Luz: 8:30 to 12:00, 12:30 to 3:30 |   |   |   |   |   |   |   |
| Start | Done by | Case | What it checks | Machine | Minutes | Site clock | Result |
| 8:30 | 9:00 |   | Set up staging, from the sheet "Start here" |   | 30 | Check it shows today |   |
| 9:00 |   | C-31 | Card approved, with an account and a later ship week | PC Edge | 11 | Real time |   |
|   | 9:20 | C-33 | Card is charged when the box ships, not before | PC Edge | 5 | Real time |   |
| 9:20 | 9:40 | C-41 | Card is good at checkout, then refused when the box ships | PC Chrome | 16 | Real time |   |
| 9:40 | 9:55 | C-42 | Place Order pressed again and again on slow internet | PC Chrome | 14 | Real time |   |
| 9:55 | 10:15 | C-19 | Catalog code: good at exactly \$75.00, and only once per e-mail | PC Chrome | 17 | Real time |   |
| 10:15 | 10:30 | C-43 | Two customers, one last pack | PC Chrome and iPhone | 15 | Real time, with Deepa |   |
| 10:30 | 10:55 | C-44 | Ordering with no mouse and the screen read aloud | PC Edge | 20 | Real time |   |
| 10:55 | 11:10 | C-27 | Ship week and shipping rate by ZIP code | PC Chrome | 15 | Real time |   |
| 11:10 |   | C-25 | Potatoes refused by where the box is going | PC Chrome | 12 | Real time |   |
|   | 11:30 | C-51 | Billing in Idaho, box going to Maine | PC Chrome | 3 | Real time |   |
| 11:30 |   | C-32 | Card declined | PC Firefox | 6 | Real time |   |
|   | 11:45 | C-37 | Forgot password | PC Chrome | 5 | Real time |   |
| 11:45 |   | C-08 | Small order, out of state | PC Firefox | 6 | Real time |   |
|   | 12:00 | C-35 | Order again from history | PC Edge | 6 | Real time |   |
| 12:00 | 12:30 |   | Set the clock, then lunch. Deepa gives you her workbook. |   |   | 2027-02-01T04:20:00Z |   |
| 12:30 |   | C-15 | Early-order discount is still on late on January 31 | PC Chrome | 6 | January 31, before midnight |   |
|   |   | C-20 | Buy a \$50 gift card by itself | PC Chrome | 6 | Any |   |
|   |   | C-26 | Supplies go to Alaska, potatoes do not | PC Edge | 6 | Any |   |
|   | 12:55 | C-03 | Variety pages show 2027 prices | PC Firefox | 4 | Any |   |
| 12:55 |   | C-16 | Early-order discount is off after midnight, even for a cart filled before | PC Chrome | 6 | February 1, 12:01 am or later |   |
|   |   | C-10 | 5% volume price at exactly 25 lb | PC Edge | 6 | February 1 |   |
|   | 1:15 | C-47 | Cover crop pounds do not count toward the volume price | PC Firefox | 6 | February 1 |   |
| 1:15 | 1:30 |   | Set the clock. While it is off, copy in Deepa's results. |   | 15 | 2027-03-03T16:50:00Z |   |
| 1:30 | 1:45 | C-28 | Wednesday noon cutoff in winter | PC Chrome | 14 | March 3, 11:50 am, past noon |   |
| 1:45 | 2:00 |   | Set the clock. |   | 15 | 2027-04-21T15:50:00Z |   |
| 2:00 | 2:15 | C-50 | Wednesday noon cutoff after the clocks go forward | PC Chrome | 14 | April 21, 11:50 am, past noon |   |
| 2:15 | 3:15 |   | Re-checks, then must-pass cases not done, then these as far as you get: |   | 60 | April 21, after noon |   |
|   |   | C-38 | Phone menu, and how fast the cover crop page comes up | iPhone | 3 | Any |   |
|   |   | C-01 | Every page in the top menu opens | PC Chrome | 4 | Any |   |
|   |   | C-02 | Search | PC Chrome | 3 | Any |   |
|   |   | C-04 | Growing guide | PC Chrome | 3 | Any |   |
|   |   | C-06 | Catalog request | PC Chrome | 5 | Any |   |

… (26 more rows in the original file)

**Sheet: Cases**

| Cases |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| In the order you will do them. Check every line under "You should see". One cent off is a Fail. Our words and the site's may differ. Numbers, dates and refusals may not. |   |   |   |   |   |   |   |   |   |
| "Past January 31" is only for a morning case that gets checked or re-checked after midnight has gone by on the site's clock. After C-50 has passed noon on April 21, any first ship week of April 26 or earlier becomes May 3. |   |   |   |   |   |   |   |   |   |
| No. | What it checks | Who, where, how long | Cart and customer | Do this | You should see | Past January 31 | Must pass | Result | What you saw, order no. |
| Luz, morning. Site clock on real time. Do the placed orders first, they only work while the clock is real. |   |   |   |   |   |   |   |   |   |
| C-31 | Card approved, with an account and a later ship week | Luz<br>PC Edge<br>11 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Red Pontiac, 5 lb (SP-PON-050)<br>CUSTOMER<br>Sign in with the account you made at 8:30:<br>testorders+31@prestileseed.com<br>Saved address: 100 Main Street, Watertown NY 13601 | 1. Sign in, fill the cart, go to the order page. The saved address should fill itself in.<br>2. Look at the ways to pay.<br>3. Open the ship week calendar. Pick Monday, May 24, not the first one offered.<br>4. Pay with 4111 1111 1111 1111. Press Place Order.<br>5. Check the confirmation page, the … | Card and gift card are the only ways to pay. No PayPal anywhere.<br>First week offered is May 10. Earlier weeks are grey.<br>Goods \$24.95<br>Discount -\$2.00<br>Shipping \$13.75<br>No tax<br>TOTAL \$36.70<br>After placing: week of May 24 on the confirmation page, in the e-mail and in the office. All … | Goods \$24.95<br>No discount<br>Shipping \$13.75<br>No tax<br>TOTAL \$38.70 | Yes |   |   |
| C-33 | Card is charged when the box ships, not before | Luz<br>PC Edge<br>5 minutes<br>Site clock:<br>Real time. Do not set it | The order from C-31 | 1. Open the C-31 order in the office. Look at the card before you touch anything.<br>2. Press Mark Shipped on its one box.<br>3. Look at the card again. | Before: \$36.70 authorized, \$0.00 charged.<br>After: box shows shipped, \$36.70 charged. One charge, not two. | \$38.70 in place of \$36.70. | Yes |   |   |
| C-41 | Card is good at checkout, then refused when the box ships | Luz<br>PC Chrome<br>16 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Red Pontiac, 2.5 lb (SP-PON-025)<br>CUSTOMER<br>Guest. Name: Test C-41<br>100 Main Street, Des Moines IA 50309<br>testorders+41@prestileseed.com<br>You may use your own home e-mail here instead, if you like. It is the one case where that is all right, and it shows whether our mail lands … | 1. Fill the cart. Read every line. Place it with card 4000 0000 0000 0341.<br>2. Check the confirmation page, e-mail and office, row C-41.<br>3. In the office press Mark Shipped. | Goods \$16.95<br>Discount -\$1.36<br>Shipping \$15.25<br>No tax<br>TOTAL \$30.84<br>Ship week April 26.<br>Order goes through and turns Confirmed.<br>After Mark Shipped: the office tells you plainly the charge was refused. The box does not show as charged. | Goods \$16.95<br>No discount<br>Shipping \$15.25<br>No tax<br>TOTAL \$32.20 | Yes |   |   |
| C-42 | Place Order pressed again and again on slow internet | Luz<br>PC Chrome<br>14 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Onaway, 2.5 lb (SP-ONA-025)<br>CUSTOMER<br>Guest. Name: Test C-42<br>100 Main Street, Lakewood OH 44107<br>testorders+42@prestileseed.com | 1. Get the order ready to place, card 4111 1111 1111 1111.<br>2. Press F12. A panel opens. Click Network along its top. Find the box that says No throttling and pick 3G. (If there are several, pick the slowest.) Leave the panel open.<br>3. Press Place Order three times, fast.<br>4. Press the … | Goods \$16.95<br>Discount -\$1.36<br>Shipping \$13.75<br>No tax<br>TOTAL \$29.34<br>Ship week April 26.<br>One order in the office. One authorization for \$29.34. One e-mail.<br>Going back does not make a second order. | Goods \$16.95<br>No discount<br>Shipping \$13.75<br>No tax<br>TOTAL \$30.70 | Yes |   |   |
| C-19 | Catalog code: good at exactly \$75.00, and only once per e-mail | Luz<br>PC Chrome<br>17 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>5 x Canvas tote, Mars Hill (SU-TOTE)<br>CUSTOMER<br>Guest. Name: Test C-19<br>100 Main Street, Urbana IL 61801<br>testorders+19@prestileseed.com<br>Code MHCAT27 | 1. Put on the code. Read the order page.<br>2. Place it with card 4111 1111 1111 1111. Check it, row C-19.<br>3. Fill the same cart again, same e-mail address, and type the code again. Do not place the second one. | First time: code is taken, because \$75.00 is enough.<br>Goods \$75.00<br>No discount<br>Catalog code -\$10.00<br>Shipping \$13.75<br>No tax<br>TOTAL \$78.75<br>No ship week is asked for.<br>Second time: code is refused and the site says it has been used. Total \$88.75. | Same amounts. | Yes |   |   |
| C-43 | Two customers, one last pack | Luz and Deepa<br>PC Chrome and iPhone<br>15 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Rose Finn Apple Fingerling, 5 lb (SP-RFA-050)<br>CUSTOMER<br>Luz, PC: Guest. Test C-43L<br>100 Main Street, Columbus OH 43210<br>testorders+43L@prestileseed.com<br>Deepa, iPhone: Guest. Test C-43D<br>same address<br>testorders+43D@prestileseed.com | 1. Luz: Office &gt; Catalog &gt; Stock. Set SP-RFA-050 to 1.<br>2. Both: fill the cart, go to the order page, type in everything, card 4111 1111 1111 1111.<br>3. When both are ready, count to three. Both press Place Order.<br>4. Both write down what the screen says.<br>5. Look in the office for … | One of you gets the confirmation page:<br>Goods \$33.50<br>Discount -\$2.68<br>Shipping \$13.75<br>No tax<br>TOTAL \$44.57<br>Ship week April 26.<br>The other is told it is sold out, before paying. No order, no authorization, no e-mail for that one.<br>Office: one order. Stock 0. | Goods \$33.50<br>No discount<br>Shipping \$13.75<br>No tax<br>TOTAL \$47.25 | Yes |   |   |
| C-44 | Ordering with no mouse and the screen read aloud | Luz<br>PC Edge<br>20 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Katahdin, 2.5 lb (SP-KAT-025)<br>CUSTOMER<br>Guest. Name: Test C-44<br>100 Main Street, Concord NH 03301<br>testorders+44@prestileseed.com | 1. Headphones on. Hold Ctrl and the Windows key and press Enter. Narrator starts talking.<br>2. Put the mouse out of reach. Tab goes forward, Shift+Tab goes back, Enter or Space presses, arrow keys move in a list.<br>3. Start at the Katahdin page. Choose the pack size, add to cart, go to the order … | Narrator says each thing as you land on it: pack size and price, every box to fill in, the ship week, the total, the Place Order button.<br>It says out loud that the ZIP code is missing.<br>You never get stuck and never need the mouse.<br>It reads the confirmation.<br>Goods \$16.95<br>Discount … | Goods \$16.95<br>No discount<br>Shipping \$12.50<br>No tax<br>TOTAL \$29.45 | Yes |   |   |
| C-27 | Ship week and shipping rate by ZIP code | Luz<br>PC Chrome<br>15 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Red Norland, 5 lb (SP-NOR-050)<br>CUSTOMER<br>Guest. Name: Test C-27<br>100 Main Street, and these places, one after the other:<br>testorders+27@prestileseed.com<br>a. Gainesville FL 32601<br>b. Atlanta GA 30306<br>c. Corvallis OR 97330<br>d. Lakewood OH 44107<br>e. Caribou ME … | 1. Fill the cart once. Go to the order page.<br>2. Type in place a. Read the first ship week offered and the shipping charge.<br>3. Look at the calendar. Try to pick the Monday before.<br>4. Change the city, state and ZIP code to the next place and read again. Go through to g. | First week offered and shipping:<br>a. 32601: March 8, shipping \$15.25<br>b. 30306: March 22, shipping \$15.25<br>c. 97330: April 12, shipping \$17.50<br>d. 44107: April 26, shipping \$13.75<br>e. 04736: May 10, shipping \$12.50<br>f. 03101: May 10, shipping \$12.50<br>g. 04758-0000: May 10, shipping … | Same weeks and shipping on February 1.<br>After noon on April 21, a to d all say May 3. e, f and g still say May 10. | Yes |   |   |
| C-25 | Potatoes refused by where the box is going | Luz<br>PC Chrome<br>12 minutes<br>Site clock:<br>Any | CART<br>1 x Kennebec, 5 lb (SP-KEN-050)<br>CUSTOMER<br>Guest. Name: Test C-25<br>testorders+25@prestileseed.com<br>Ship to 100 Main Street in:<br>a. Boise ID 83702<br>b. Missoula MT 59801<br>c. Alamosa CO 81101-2214<br>d. Alamosa CO 81101<br>e. Honolulu HI 96813<br>Billing address for all five: 100 … | 1. Fill the cart. Go to the order page.<br>2. Type the billing address, then ship-to a.<br>3. Change the ship-to for b, c, d and e. Leave billing alone. | All five: the site says we can't ship seed potatoes to this address. No ship week is offered. The order cannot be placed. | Same. | Yes |   |   |
| C-51 | Billing in Idaho, box going to Maine | Luz<br>PC Chrome<br>3 minutes<br>Site clock:<br>Any | CART<br>1 x Kennebec, 5 lb (SP-KEN-050)<br>CUSTOMER<br>Guest. Name: Test C-51<br>testorders+51@prestileseed.com<br>Billing: 100 Main Street, Boise ID 83702<br>Ship to: 100 Main Street, Bangor ME 04401 | 1. Use the cart from C-25. Change both addresses.<br>2. Read every line. Do not place it. | Potatoes are allowed.<br>First ship week May 10.<br>Goods \$24.95<br>Discount -\$2.00<br>Shipping \$12.50<br>Maine tax \$1.26<br>TOTAL \$36.71 | Goods \$24.95<br>No discount<br>Shipping \$12.50<br>Maine tax \$1.37<br>TOTAL \$38.82 | Yes |   |   |
| C-32 | Card declined | Luz<br>PC Firefox<br>6 minutes<br>Site clock:<br>Any | CART<br>1 x Red Pontiac, 5 lb (SP-PON-050)<br>CUSTOMER<br>Guest. Name: Test C-32<br>100 Main Street, Watertown NY 13601<br>testorders+32@prestileseed.com | 1. Fill the cart. Go to the order page. Type in the customer. Pay with 4000 0000 0000 0002. Press Place Order.<br>2. Open the cart.<br>3. Search the office and the inbox for testorders+32. | Total \$36.70.<br>Site says the card was declined.<br>Cart still holds the potatoes. Address is still filled in.<br>No Confirmed order in the office. No e-mail. | Total \$38.70. | Yes |   |   |
| C-37 | Forgot password | Luz<br>PC Chrome<br>5 minutes<br>Site clock:<br>Any | testorders+31@prestileseed.com<br>(the account you made at 8:30) | 1. Sign out. Press Forgot password. Type the address.<br>2. Open the e-mail in the testorders inbox. Follow its link.<br>3. Choose a new password, write it on the sheet "Start here", and sign in with it. | E-mail arrives within 5 minutes, in the inbox, not in junk. It is addressed to testorders+31.<br>The link opens a page for a new password.<br>The new password signs you in. | Same. | No |   |   |
| C-08 | Small order, out of state | Luz<br>PC Firefox<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Red Norland, 2.5 lb (SP-NOR-025)<br>CUSTOMER<br>Guest. Name: Test C-08<br>100 Main Street, Lakewood OH 44107<br>testorders+08@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Goods \$41.90<br>Discount -\$3.36<br>Shipping \$17.75<br>No tax<br>TOTAL \$56.29<br>Ship week April 26. | Goods \$41.90<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$59.65 | Yes |   |   |
| C-35 | Order again from history | Luz<br>PC Edge<br>6 minutes<br>Site clock:<br>Any | Signed in as testorders+31@prestileseed.com, with the new password from C-37 | 1. Open order history. Open the C-31 order.<br>2. Press Order again. Look in the cart. Do not place it. | The C-31 order is in the history.<br>Cart holds 1 x Red Pontiac, 5 lb, at \$24.95. | Same. | No |   |   |
| Deepa, morning. Site clock on real time. C-43 is done together with Luz at 10:15 and sits in her list above. |   |   |   |   |   |   |   |   |   |
| C-39 | Two boxes, each charged when it ships | Deepa<br>iPhone. Bench PC for the office<br>21 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>4 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Field Peas, 5 lb (CC-PEA-050)<br>1 x Pea and vetch inoculant, 8 oz (SU-INOC)<br>CUSTOMER<br>Guest. Name: Test C-39<br>100 Main Street, Caribou ME 04736<br>testorders+39@prestileseed.com | 1. Fill the cart on the iPhone. Read every line. Take the first ship week.<br>2. Place it with card 4111 1111 1111 1111. Check it, row C-39.<br>3. In the office the order shows two boxes. On the cover crop and supplies box press Mark Shipped. Look at the card.<br>4. On the potato box press Mark … | Goods \$122.50<br>Discount -\$9.16<br>Shipping, potatoes \$22.25<br>Shipping, the rest \$15.75<br>Maine tax \$6.23<br>TOTAL \$157.57<br>Ship week May 10, potatoes only.<br>Authorized \$157.57, nothing charged.<br>After the first box: \$38.45 charged.<br>After the potato box: \$119.12 more.<br>Both charges … | Goods \$122.50<br>No discount<br>Shipping, potatoes \$22.25<br>Shipping, the rest \$15.75<br>Maine tax \$6.74<br>TOTAL \$167.24<br>First box \$39.70, potato box \$127.54. | Yes |   |   |
| C-40 | Gift card pays first, card pays the rest. Maine tax | Deepa<br>Android. Bench PC for the office<br>16 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>3 x Green Mountain, 5 lb (SP-GMT-050)<br>CUSTOMER<br>Guest. Name: Test C-40<br>100 Main Street, Bangor ME 04401<br>testorders+40@prestileseed.com<br>The \$50 gift card made at 8:30 | 1. Fill the cart. Read every line before the gift card goes on.<br>2. Put on the gift card. Pay the rest with 4111 1111 1111 1111. Place it. Check it, row C-40.<br>3. In the office press Mark Shipped. | Goods \$74.85<br>Discount -\$5.99<br>Shipping \$22.25<br>Maine tax \$3.79<br>TOTAL \$94.90<br>Ship week May 10.<br>Tax is on the potatoes only, not the shipping.<br>Gift card pays \$50.00. Card authorized for \$44.90.<br>After Mark Shipped: card charged \$44.90. Gift card has \$0.00 left. | Goods \$74.85<br>No discount<br>Shipping \$22.25<br>Maine tax \$4.12<br>TOTAL \$101.22<br>Card pays \$51.22. | Yes |   |   |
| C-21 | Gift card pays for everything | Deepa<br>iPad. Bench PC for the office<br>11 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Dark Red Norland, 5 lb (SP-DRN-050)<br>1 x Elba, 2.5 lb (SP-ELB-025)<br>CUSTOMER<br>Guest. Name: Test C-21<br>100 Main Street, Columbus OH 43210<br>testorders+21@prestileseed.com<br>The \$100 gift card made at 8:30 | 1. Fill the cart. Put on the gift card. Read every line.<br>2. Place it without a credit card.<br>3. Check the confirmation page, e-mail and office, row C-21.<br>4. Office &gt; Gift cards. Look at what is left. | Goods \$41.90<br>Discount -\$3.36<br>Shipping \$17.75<br>No tax<br>TOTAL \$56.29<br>Ship week April 26.<br>Gift card pays \$56.29. \$0.00 due. No card asked for.<br>The order still turns Confirmed and the e-mail still comes.<br>\$43.71 left on the gift card. | Goods \$41.90<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$59.65<br>\$40.35 left. | Yes |   |   |
| C-36 | Same as C-08, on the iPad | Deepa<br>iPad<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Red Norland, 2.5 lb (SP-NOR-025)<br>CUSTOMER<br>Guest. Name: Test C-36<br>100 Main Street, Lakewood OH 44107<br>testorders+36@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it.<br>4. Turn the iPad sideways and back. | Goods \$41.90<br>Discount -\$3.36<br>Shipping \$17.75<br>No tax<br>TOTAL \$56.29<br>Ship week April 26.<br>Nothing is cut off or hidden either way up. | Goods \$41.90<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$59.65 | Yes |   |   |
| C-49 | A variety we are not offering | Deepa<br>iPad<br>3 minutes<br>Site clock:<br>Any | No cart, no customer. | 1. Search for Irish Cobbler.<br>2. If a page comes up, try to put a pack in the cart. | It cannot be bought. No price and no way into the cart. | Same. | Yes |   |   |
| C-23 | New England rate on one 50 lb bag | Deepa<br>Android<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Kennebec, 50 lb (SP-KEN-500)<br>CUSTOMER<br>Guest. Name: Test C-23<br>100 Main Street, Burlington VT 05401<br>testorders+23@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Goods \$98.50<br>Discount -\$7.88<br>Shipping \$39.00<br>No tax<br>TOTAL \$129.62<br>Ship week May 10. | Goods \$98.50<br>Discount -\$4.93<br>Shipping \$39.00<br>No tax<br>TOTAL \$132.57 | Yes |   |   |
| C-11 | 10% volume price at exactly 100 lb | Deepa<br>Android<br>6 minutes<br>Site clock:<br>Any | CART<br>1 x Kennebec, 50 lb (SP-KEN-500)<br>1 x Katahdin, 50 lb (SP-KAT-500)<br>CUSTOMER<br>Guest. Name: Test C-11<br>100 Main Street, Ithaca NY 14850<br>testorders+11@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | 10% off each potato line.<br>Goods \$197.00<br>Discount -\$19.70<br>Shipping \$84.00<br>No tax<br>TOTAL \$261.30<br>Ship week May 10. | Same amounts. | Yes |   |   |
| C-12 | Exactly 250 lb becomes a freight quote | Deepa<br>iPhone<br>6 minutes<br>Site clock:<br>Any | CART<br>5 x Katahdin, 50 lb (SP-KAT-500)<br>CUSTOMER<br>Guest. Name: Test C-12<br>100 Main Street, Houlton ME 04730<br>testorders+12@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer.<br>3. Read the page. Do not send it. | Goods \$492.50<br>Volume price, 15%: -\$73.88<br>Goods after that \$418.62<br>The page says we will call with a freight quote.<br>No shipping charge, no tax, no total. No place to type a card. | Same amounts. | Yes |   |   |
| C-09 | New Hampshire customer picks up at the farm | Deepa<br>iPhone<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>2 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Burlap sacks, pack of 10 (SU-SACK)<br>CUSTOMER<br>Guest. Name: Test C-09<br>100 Main Street, Colebrook NH 03576<br>testorders+09@prestileseed.com<br>Choose Pickup at the farm | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Goods \$69.15<br>Discount -\$3.99<br>No shipping charge<br>Maine tax \$3.58<br>TOTAL \$68.74<br>No ship week is asked for. | Goods \$69.15<br>No discount<br>No shipping charge<br>Maine tax \$3.80<br>TOTAL \$72.95 | Yes |   |   |
| C-22 | Exempt farm: no tax on seed, tax on supplies | Deepa<br>Bench PC, Chrome<br>8 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>2 x Katahdin, 20 lb (SP-KAT-200)<br>1 x Katahdin, 5 lb (SP-KAT-050)<br>1 x Buckwheat, 5 lb (CC-BUC-050)<br>1 x Hilling hoe, ash handle (SU-HOE)<br>CUSTOMER<br>Sign in with the farm account made at 8:30:<br>testorders+22@prestileseed.com<br>Ship to: 100 Main Street, Fort Kent ME 04743 | 1. Sign in. Fill the cart. Go to the order page.<br>2. Read every line.<br>3. Type the code MHCAT27. Do not place it. | Goods \$190.70<br>Discount -\$11.86<br>Shipping, potatoes \$39.00<br>Shipping, the rest \$15.75<br>Maine tax \$2.34<br>TOTAL \$235.93<br>Ship week May 10.<br>The tax is on the hoe alone.<br>Potatoes get 8%, the larger discount. Not 5%, and not 13%.<br>The code is refused for a farm account. | Goods \$190.70<br>Discount -\$6.60<br>Shipping, potatoes \$39.00<br>Shipping, the rest \$15.75<br>Maine tax \$2.34<br>TOTAL \$241.19<br>Potatoes get 5%. | Yes |   |   |
| C-14 | Potatoes, cover crop and supplies in one order | Deepa<br>iPhone<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Katahdin, 5 lb (SP-KAT-050)<br>1 x Field Peas, 5 lb (CC-PEA-050)<br>1 x Pea and vetch inoculant, 8 oz (SU-INOC)<br>CUSTOMER<br>Guest. Name: Test C-14<br>100 Main Street, Greenfield MA 01301<br>testorders+14@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Two shipping lines, one for each box.<br>Goods \$47.65<br>Discount -\$3.18<br>Shipping, potatoes \$12.50<br>Shipping, the rest \$15.75<br>No tax<br>TOTAL \$72.72<br>Ship week April 26, for the potatoes only.<br>The inoculant gets no discount. | Goods \$47.65<br>No discount<br>Shipping, potatoes \$12.50<br>Shipping, the rest \$15.75<br>No tax<br>TOTAL \$75.90 | Yes |   |   |
| C-18 | Catalog code refused: over \$75 before discounts, under after | Deepa<br>iPad<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>2 x Kennebec, 5 lb (SP-KEN-050)<br>1 x German Butterball, 5 lb (SP-GBB-050)<br>CUSTOMER<br>Guest. Name: Test C-18<br>100 Main Street, Fort Wayne IN 46802<br>testorders+18@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type the code MHCAT27. Read the page.<br>3. Type last year's code, MHCAT26. Do not place it. | MHCAT27 is refused: the order is under the minimum for this code. (The goods come to \$72.54 after the discount.)<br>MHCAT26 is refused too.<br>Goods \$78.85<br>Discount -\$6.31<br>Shipping \$26.00<br>No tax<br>TOTAL \$98.54 | The answer flips. With no early discount the goods come to \$78.85, so MHCAT27 is taken.<br>Goods \$78.85<br>No discount<br>Catalog code -\$10.00<br>Shipping \$26.00<br>No tax<br>TOTAL \$94.85 | Yes |   |   |
| C-45 | Buying a gift card does not help the code along | Deepa<br>iPad<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Yukon Gold, 5 lb (SP-YUK-050)<br>1 x Gift card \$50 (GC-50)<br>CUSTOMER<br>Guest. Name: Test C-45<br>100 Main Street, Madison WI 53703<br>testorders+45@prestileseed.com<br>Code MHCAT27 | 1. Fill the cart. Go to the order page.<br>2. Type the code. Read every line. Do not place it. | The code is refused: under the minimum.<br>Goods \$26.75<br>Gift card bought \$50.00<br>Discount -\$2.14<br>Shipping \$13.75<br>No tax<br>TOTAL \$88.36 | Goods \$26.75<br>Gift card bought \$50.00<br>No discount<br>Shipping \$13.75<br>No tax<br>TOTAL \$90.50 | Yes |   |   |
| C-17 | Catalog code is taken | Deepa<br>iPhone<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>3 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Carola, 2.5 lb (SP-CAR-025)<br>CUSTOMER<br>Guest. Name: Test C-17<br>100 Main Street, Urbana IL 61801<br>testorders+17@prestileseed.com<br>Code MHCAT27 | 1. Fill the cart. Go to the order page. Type in the customer.<br>2. Type the code. Read every line. Do not place it. Leave it open for C-46. | Goods \$92.80<br>Discount -\$7.43<br>Catalog code -\$10.00<br>Shipping \$26.00<br>No tax<br>TOTAL \$101.37<br>Ship week April 26. | Goods \$92.80<br>No discount<br>Catalog code -\$10.00<br>Shipping \$26.00<br>No tax<br>TOTAL \$108.80 | Yes |   |   |
| C-46 | Catalog code comes off when the cart gets smaller | Deepa<br>iPhone<br>3 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Kennebec, 5 lb (SP-KEN-050)<br>1 x Carola, 2.5 lb (SP-CAR-025)<br>CUSTOMER<br>Same customer, carrying on from C-17 | 1. With the code still on, take out two of the three Kennebec bags.<br>2. Read the order page again. | The code is gone and the site says why.<br>Goods \$42.90<br>Discount -\$3.44<br>Shipping \$17.75<br>No tax<br>TOTAL \$57.21 | Goods \$42.90<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$60.65 | Yes |   |   |
| C-24 | West Coast rate on a heavy box, over 110 lb | Deepa<br>Android<br>6 minutes<br>Site clock:<br>Any | CART<br>3 x Kennebec, 50 lb (SP-KEN-500)<br>CUSTOMER<br>Guest. Name: Test C-24<br>100 Main Street, Corvallis OR 97330<br>testorders+24@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Goods \$295.50<br>Discount -\$29.55<br>Shipping \$213.05<br>No tax<br>TOTAL \$479.00<br>Ship week April 12. | Same amounts. | Yes |   |   |
| C-13 | Cover crop only | Deepa<br>Android<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Buckwheat, 5 lb (CC-BUC-050)<br>2 x Crimson Clover, 1 lb (CC-CRC-010)<br>CUSTOMER<br>Guest. Name: Test C-13<br>100 Main Street, Ann Arbor MI 48104<br>testorders+13@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | One shipping line.<br>Goods \$34.15<br>Discount -\$2.73<br>Shipping \$17.75<br>No tax<br>TOTAL \$49.17<br>No ship week is asked for. | Goods \$34.15<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$51.90 | Yes |   |   |
| C-48 | 10 lb limit on Rose Finn Apple, all pack sizes together | Deepa<br>iPad<br>6 minutes<br>Site clock:<br>Real time. Do not set it | CART<br>1 x Rose Finn Apple Fingerling, 5 lb (SP-RFA-050)<br>2 x Rose Finn Apple Fingerling, 2.5 lb (SP-RFA-025)<br>CUSTOMER<br>Guest. Name: Test C-48<br>100 Main Street, Columbus OH 43210<br>testorders+48@prestileseed.com | 1. Put exactly 10 lb in the cart. Go to the order page and read it.<br>2. Go back and add 1 x Rose Finn Apple, 1 lb (SP-RFA-010). | 10 lb is allowed:<br>Goods \$75.40<br>Discount -\$6.03<br>Shipping \$17.75<br>No tax<br>TOTAL \$87.12<br>The extra 1 lb is refused, and the site says the limit is 10 lb. | Goods \$75.40<br>No discount<br>Shipping \$17.75<br>No tax<br>TOTAL \$93.15 | Yes |   |   |
| Luz, afternoon. The site clock moves. Type the times exactly as written. |   |   |   |   |   |   |   |   |   |
| C-15 | Early-order discount is still on late on January 31 | Luz<br>PC Chrome<br>6 minutes<br>Site clock:<br>Before midnight, January 31.<br>Typed at noon:<br>2027-02-01T04:20:00Z | CART<br>3 x Superior, 5 lb (SP-SUP-050)<br>CUSTOMER<br>Guest. Name: Test C-15<br>100 Main Street, Eau Claire WI 54701<br>testorders+15@prestileseed.com | 1. Look at the clock in the office first. It must still be before midnight.<br>2. Fill the cart. Go to the order page. Read every line.<br>3. Leave this page open for C-16.<br>If it fails, call Randy at once. A setting takes him 5 minutes, and you have until midnight on the site's clock to check it … | Goods \$74.85<br>Discount -\$5.99<br>Shipping \$26.00<br>No tax<br>TOTAL \$94.86<br>Ship week May 10. | Does not apply. See C-16. | Yes |   |   |
| C-20 | Buy a \$50 gift card by itself | Luz<br>PC Chrome<br>6 minutes<br>Site clock:<br>Any | CART<br>1 x Gift card \$50 (GC-50)<br>CUSTOMER<br>Guest. Name: Test C-20<br>100 Main Street, Presque Isle ME 04769<br>testorders+20@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | Gift card bought \$50.00<br>No discount<br>No shipping charge<br>No tax<br>TOTAL \$50.00<br>No ship week is asked for. | Same amounts. | Yes |   |   |
| C-26 | Supplies go to Alaska, potatoes do not | Luz<br>PC Edge<br>6 minutes<br>Site clock:<br>Any | CART<br>1 x Hilling hoe, ash handle (SU-HOE)<br>1 x Soil thermometer (SU-THER)<br>CUSTOMER<br>Guest. Name: Test C-26<br>100 Main Street, Fairbanks AK 99701<br>testorders+26@prestileseed.com | 1. Fill the cart. Read the order page.<br>2. Add 1 x Kennebec, 5 lb (SP-KEN-050). Look again. Do not place it. | Supplies alone:<br>Goods \$59.75<br>No discount<br>Shipping \$24.00<br>No tax<br>TOTAL \$83.75<br>No ship week is asked for.<br>With the Kennebec in: the site says we can't ship seed potatoes to this address. | Same amounts. | Yes |   |   |
| C-03 | Variety pages show 2027 prices | Luz<br>PC Firefox<br>4 minutes<br>Site clock:<br>Any | No cart, no customer. | Open these three pages and read photo, pack sizes and prices:<br>1. Adirondack Red<br>2. Kennebec<br>3. Yukon Gold | A photo on each, and:<br>Adirondack Red: 1 lb \$10.45, 2.5 lb \$18.95, 5 lb \$28.95, 20 lb \$64.00<br>Kennebec: 1 lb \$9.45, 2.5 lb \$16.95, 5 lb \$24.95, 20 lb \$53.50, 50 lb \$98.50<br>Yukon Gold: 1 lb \$9.95, 2.5 lb \$17.95, 5 lb \$26.75, 20 lb \$58.25, 50 lb \$107.00 | Same. | Yes |   |   |
| C-16 | Early-order discount is off after midnight, even for a cart filled before | Luz<br>PC Chrome<br>6 minutes<br>Site clock:<br>12:01 am or later, February 1.<br>Let the clock run past midnight | CART<br>3 x Superior, 5 lb (SP-SUP-050)<br>CUSTOMER<br>Same customer and cart as C-15 | 1. Wait until the clock in the office is past midnight.<br>2. Go back to the C-15 page. Load it again.<br>3. Read every line. Do not place it. | Goods \$74.85<br>No discount<br>Shipping \$26.00<br>No tax<br>TOTAL \$100.85<br>The page does not go on showing the discount from before midnight. | This is the amount for February 1 on. | Yes |   |   |
| C-10 | 5% volume price at exactly 25 lb | Luz<br>PC Edge<br>6 minutes<br>Site clock:<br>February 1, after C-16 | CART<br>1 x Superior, 20 lb (SP-SUP-200)<br>1 x Superior, 5 lb (SP-SUP-050)<br>CUSTOMER<br>Guest. Name: Test C-10<br>100 Main Street, Lock Haven PA 17745<br>testorders+10@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | 5% off each potato line.<br>Goods \$78.45<br>Discount -\$3.93<br>Shipping \$34.25<br>No tax<br>TOTAL \$108.77<br>Ship week April 26. | This is the amount for February 1 on. Before that the 8% early discount hides the 5%, so it proves nothing. | Yes |   |   |
| C-47 | Cover crop pounds do not count toward the volume price | Luz<br>PC Firefox<br>6 minutes<br>Site clock:<br>February 1, after C-16 | CART<br>1 x Red Norland, 20 lb (SP-NOR-200)<br>2 x Buckwheat, 5 lb (CC-BUC-050)<br>CUSTOMER<br>Guest. Name: Test C-47<br>100 Main Street, White River Junction VT 05001<br>testorders+47@prestileseed.com | 1. Fill the cart. Go to the order page.<br>2. Type in the customer and ship-to.<br>3. Read every line. Do not place it. | No volume price. There are only 20 lb of potatoes.<br>Goods \$86.00<br>No discount<br>Shipping, potatoes \$22.25<br>Shipping, the rest \$15.75<br>No tax<br>TOTAL \$124.00<br>Ship week May 10. | This is the amount for February 1 on. Before that the early discount hides it. | Yes |   |   |
| C-28 | Wednesday noon cutoff in winter | Luz<br>PC Chrome<br>14 minutes<br>Site clock:<br>Wednesday, March 3.<br>Typed at 1:15:<br>2027-03-03T16:50:00Z<br>(11:50 am Eastern) | CART<br>1 x Red Norland, 5 lb (SP-NOR-050)<br>CUSTOMER<br>Guest. Name: Test C-28<br>100 Main Street, Gainesville FL 32601<br>testorders+28@prestileseed.com | 1. Fill the cart. Go to the order page. Read the first ship week while the office clock is still before noon.<br>2. Wait until the clock says 12:01.<br>3. Load the page again. Read the first ship week. Try to pick March 8. | Before noon: first week March 8.<br>After noon: first week March 15. March 8 is grey. | Only works at this clock time. To re-check after a fix, type<br>2027-03-10T16:50:00Z<br>Before noon: March 15.<br>After noon: March 22. | Yes |   |   |
| C-50 | Wednesday noon cutoff after the clocks go forward | Luz<br>PC Chrome<br>14 minutes<br>Site clock:<br>Wednesday, April 21.<br>Typed at 1:45:<br>2027-04-21T15:50:00Z<br>(11:50 am Eastern) | CART<br>1 x Red Norland, 5 lb (SP-NOR-050)<br>CUSTOMER<br>Guest. Name: Test C-50<br>100 Main Street, State College PA 16801<br>testorders+50@prestileseed.com | 1. Fill the cart. Go to the order page. Read the first ship week while the office clock is still before noon.<br>2. Wait until the clock says 12:01.<br>3. Load the page again at once. Read the first ship week. Try to pick April 26. | Before noon: first week April 26.<br>After noon: first week May 3. April 26 is grey.<br>An answer that only changes at 1:00 is a failure. | Only works at this clock time. To re-check after a fix, type<br>2027-04-28T15:50:00Z<br>Before noon: May 3.<br>After noon: May 10. | Yes |   |   |
| Only if there is time after the re-checks. None of these stops the release. |   |   |   |   |   |   |   |   |   |
| C-38 | Phone menu, and how fast the cover crop page comes up | Luz<br>iPhone<br>3 minutes<br>Site clock:<br>Any | No cart, no customer. | 1. Open the menu and close it.<br>2. Open the cover crop page. | Menu opens and closes.<br>Cover crop photos and prices are up within about 5 seconds. | Same. | No |   |   |
| C-01 | Every page in the top menu opens | Luz<br>PC Chrome<br>4 minutes<br>Site clock:<br>Any | No cart, no customer. | Open the home page. Click every item in the top menu. | Every page opens. None is blank or says not found. | Same. | No |   |   |
| C-02 | Search | Luz<br>PC Chrome<br>3 minutes<br>Site clock:<br>Any | No cart, no customer. | 1. Search for Kennebec.<br>2. Search for rosefinn, as one word. | 1. Kennebec page is in the results.<br>2. Rose Finn Apple Fingerling is in the results. | Same. | No |   |   |
| C-04 | Growing guide | Luz<br>PC Chrome<br>3 minutes<br>Site clock:<br>Any | No cart, no customer. | Press the growing guide link at the bottom of the home page. | The PDF opens and you can read it. If it has a year on it, write the year down. An old copy was up in February. | Same. | No |   |   |
| C-06 | Catalog request | Luz<br>PC Chrome<br>5 minutes<br>Site clock:<br>Any | Name: Test C-06<br>100 Main Street, Presque Isle ME 04769<br>testorders+06@prestileseed.com | 1. Fill in the catalog request form and send it.<br>2. Look in the office. | Thank-you page.<br>The request from Test C-06 is in the office with that address. | Same. | No |   |   |
| C-07 | Contact form | Luz<br>PC Chrome<br>5 minutes<br>Site clock:<br>Any | Name: Test C-07<br>testorders+07@prestileseed.com<br>Message: Test C-07, please ignore | 1. Fill in the form but leave the check box empty. Send it.<br>2. Tick the check box. Send it again.<br>3. Look in the office. | 1. It will not send, and says to tick the box.<br>2. Thank-you page.<br>3. One message from Test C-07 in the office. | Same. | No |   |   |
| C-05 | Newsletter sign-up | Luz<br>PC Chrome<br>3 minutes<br>Site clock:<br>Any | testorders+05@prestileseed.com | Sign up for the newsletter with the test address. | Thank-you page. | Same. | No |   |   |
| Not on the 29th. Run it with the next release before June. |   |   |   |   |   |   |   |   |   |
| C-52 | Potatoes close for the season | Not on the 29th<br>PC Chrome<br>14 minutes<br>Site clock:<br>Wednesday, June 2, 11:50 am Eastern:<br>2027-06-02T15:50:00Z | CART<br>1 x Red Norland, 5 lb (SP-NOR-050)<br>CUSTOMER<br>Guest. Name: Test C-52<br>100 Main Street, State College PA 16801<br>testorders+52@prestileseed.com | 1. Fill the cart. Read the ship week before noon.<br>2. Load the page again at 12:01. Read it.<br>3. Take the potatoes out. Put in 1 x Buckwheat, 5 lb (CC-BUC-050). | Before noon: June 7 is the only week offered.<br>After noon: potatoes are closed for the season and cannot be ordered.<br>Buckwheat can still be ordered. | Only works at this clock time. | Yes |   |   |

**Sheet: E-mail and office**

| What the e-mail and the office must say |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For the nine cases where you place an order. |   |   |   |   |   |   |   |   |
| Every time you place an order |   |   |   |   |   |   |   |   |
| 1 | Confirmation page: shows an order number. Write it in the Cases sheet. Items, ship week and total match the row below. |   |   |   |   |   |   |   |
| 2 | Office: find the order by that number. It says Pending, then Confirmed within a minute. If it is still Pending after 5 minutes, that is a Fail. |   |   |   |   |   |   |   |
| 3 | E-mail: one e-mail, within 5 minutes of Confirmed, in the inbox and not in junk. From orders@prestileseed.com, to the address in the row. It has the same order number, customer, address, items and pack sizes, ship week, discount, shipping, tax and total as the confirmation page. |   |   |   |   |   |   |   |
| 4 | E-mail must not: say the card has been charged (it is only charged when a box ships), mention PayPal, show a blank or a code where a name or number should be, or name a different ship week. |   |   |   |   |   |   |   |
| 5 | Ship week must be the same date in all three places. Orders with no potatoes have no ship week. |   |   |   |   |   |   |   |
| Case | E-mail is addressed to | Items | Ship week | Discount and credits | Shipping and tax | Total | Office, right after placing | Office, after Mark Shipped |
| C-31 | testorders+31@prestileseed.com | 1 x Red Pontiac, 5 lb | May 24 (picked) | Discount -\$2.00 | Shipping \$13.75<br>No tax | \$36.70 | One box. \$36.70 authorized, \$0.00 charged | \$36.70 charged. This is C-33 |
| C-41 | testorders+41, or your own | 1 x Red Pontiac, 2.5 lb | April 26 | Discount -\$1.36 | Shipping \$15.25<br>No tax | \$30.84 | One box. \$30.84 authorized, \$0.00 charged | Charge refused, and the office says so. Not shown as charged |
| C-42 | testorders+42@prestileseed.com | 1 x Onaway, 2.5 lb | April 26 | Discount -\$1.36 | Shipping \$13.75<br>No tax | \$29.34 | One order only, \$29.34 authorized once | Not pressed |
| C-19 | testorders+19@prestileseed.com | 5 x Canvas tote, Mars Hill | None | No discount<br>Catalog code -\$10.00 | Shipping \$13.75<br>No tax | \$78.75 | One box. \$78.75 authorized, \$0.00 charged | Not pressed |
| C-43 | testorders+43L or +43D, whoever got it | 1 x Rose Finn Apple Fingerling, 5 lb | April 26 | Discount -\$2.68 | Shipping \$13.75<br>No tax | \$44.57 | One order only, \$44.57 authorized. Stock 0 | Not pressed |
| C-44 | testorders+44@prestileseed.com | 1 x Katahdin, 2.5 lb | May 10 | Discount -\$1.36 | Shipping \$12.50<br>No tax | \$28.09 | One box. \$28.09 authorized, \$0.00 charged | Not pressed |
| C-39 | testorders+39@prestileseed.com | 4 x Kennebec, 5 lb<br>1 x Field Peas, 5 lb<br>1 x Pea and vetch inoculant, 8 oz | May 10 | Discount -\$9.16 | Potatoes \$22.25<br>The rest \$15.75<br>Maine tax \$6.23 | \$157.57 | Two boxes, each with its own Mark Shipped. \$157.57 authorized, \$0.00 charged | Cover crop and supplies box: \$38.45 (\$21.52 goods, \$15.75 shipping, \$1.18 tax).<br>Potato box: \$119.12 (\$91.82 goods, \$22.25 shipping, \$5.05 tax).<br>\$157.57 charged in all |
| C-40 | testorders+40@prestileseed.com | 3 x Green Mountain, 5 lb | May 10 | Discount -\$5.99<br>Gift card -\$50.00 | Shipping \$22.25<br>Maine tax \$3.79 | \$94.90 | One box. Gift card \$50.00, card \$44.90 authorized, \$0.00 charged | \$44.90 charged |
| C-21 | testorders+21@prestileseed.com | 1 x Dark Red Norland, 5 lb<br>1 x Elba, 2.5 lb | April 26 | Discount -\$3.36<br>Gift card -\$56.29 | Shipping \$17.75<br>No tax | \$56.29 | One box. Confirmed. Gift card \$56.29. No card | Not pressed |
|   | Amounts are for orders placed through January 31. For February 1 on, take the amounts from "Past January 31" on the Cases sheet. |   |   |   |   |   |   |   |

**Sheet: Failures**

| Failures |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each thing that went wrong. Fill in the yellow part right away, then call Randy. How to write a good one is in the procedure. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Case | Time | Who | Machine and browser | What you did. Anything not as written | What you should have seen | What you saw, word for word and to the cent | Order no. | Picture taken | Told Randy at | Fixed at | Re-check: Pass or Fail, who, when | What else was run again |
| F-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-04 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-08 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Old checklist**

| Last season's checklist, case by case |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Old numbers stay with the cases that carry over. C-29, C-30 and C-34 are retired and their numbers will not be used again. New cases start at C-39. |   |   |   |   |   |   |
| No. | Area | What it did | What it looked for | Mark | Why | What it is now |
| C-01 | Pages | Open home page. Click every item in top menu. | All pages open | Keep | Nobody touched the menus, but pages were taken out this release, so a dead link is possible. | Same. |
| C-02 | Pages | Search for Kennebec | Kennebec page in results | Change | In December 2025 one-word rosefinn found nothing (T25-13). The old case only tried a name that works. | Also searches rosefinn. |
| C-03 | Pages | Open any three variety pages | Photo, pack sizes and prices show | Change | "Any three pages" missed the missing photo on Adirondack Red (T25-06), and "prices show" did not say which prices. | Three named pages with every 2027 price written out. |
| C-04 | Pages | Growing guide link, bottom of home page | PDF opens | Keep | Page not touched. It caught an old PDF in February. | Same, and write down the year. |
| C-05 | Forms | Newsletter sign-up with your own email | Thank-you page | Change | Staging sends real mail now, so it needs a test address. | Test address. |
| C-06 | Forms | Catalog request form | Thank-you page, request shows in back office | Keep | Form not touched. | Same, with a test name to look for. |
| C-07 | Forms | Contact form | Thank-you page, message shows in back office | Change | The check box added after the junk messages (T25-08) was never tested. | Tries it without the tick first. |
| C-08 | Totals | Small order, out of state<br>1 x SP-KEN-050<br>1 x SP-NOR-025<br>Guest, Lakewood OH 44107 | Total \$55.05 | Change | New prices, discount and rates. On 2027 prices this cart also catches the penny that came from rounding the whole order in place of each line (T26-02). | Same cart, new amounts. |
| C-09 | Tax | Maine customer, pickup at the farm<br>2 x SP-YUK-050<br>Guest, Presque Isle ME 04769, pickup | Tax \$2.69, total \$51.65 | Change | It only tried a Maine customer. The fault was a New Hampshire customer picking up and paying no tax (T26-25). | Customer is from Colebrook NH. Sacks added, which get no discount. |
| C-10 | Volume | 5% volume price<br>1 x SP-KAT-200<br>2 x SP-KAT-050<br>Guest, State College PA 16801 | Discount \$4.95 (5%), total \$126.20 | Change | 30 lb never showed that exactly 25 lb was missed (T26-09). And through January the 8% early discount hides the 5%. | Exactly 25 lb, with the clock on February 1. |
| C-11 | Volume | 10% volume price<br>2 x SP-KEN-500<br>2 x SP-KEN-200<br>Guest, Ithaca NY 14850 | Discount \$29.00 (10%), total \$372.12 | Change | 140 lb does not test where 10% starts. | Exactly 100 lb, two varieties. Also lands right on the 110 lb shipping line. |
| C-12 | Volume | Over 250 lb goes to freight<br>5 x SP-KAT-500<br>1 x SP-KAT-200<br>Guest, Bristol CT 06010 | 'We will call with a freight quote'. No card asked for | Change | 270 lb does not test where freight starts. It did not say what else the page shows. | Exactly 250 lb, to a Maine address so a stray tax line would show. |
| C-13 | Totals | Cover crop only<br>1 x CC-BUC-050<br>2 x CC-CRC-010<br>Guest, Ann Arbor MI 48104 | Total \$47.95 | Change | New prices and 8%. | Same cart, new amounts. No ship week asked for. |
| C-14 | Totals | Potatoes, cover crop and supplies in one order<br>1 x SP-COB-050<br>1 x CC-PEA-050<br>1 x SU-INOC<br>Guest, Greenfield MA 01301 | Total \$64.93 | Change | Irish Cobbler is not offered in 2027, and each box now has its own shipping. | Katahdin in its place. Two shipping lines. |
| C-15 | Early order | Early-order discount is on<br>3 x SP-SUP-050<br>Guest, Eau Claire WI 54701 | Discount \$2.87 (4%), total \$93.48 | Change | January 15 is nowhere near the end. The discount went off about five hours early on January 31 (T26-07). | Same cart, checked in the last hour of January 31. |
| C-16 | Early order | Early-order discount is off. Same cart as C-15<br>3 x SP-SUP-050<br>Guest, Eau Claire WI 54701 | No discount, total \$96.35 | Change | February 15 is two weeks after the end. | Same cart, left open past midnight. |
| C-17 | Catalog code | Code is accepted<br>3 x SP-KEN-050<br>1 x SP-CAR-025<br>Guest, Urbana IL 61801. Code MHCAT26 | \$7.50 off, total \$102.25 | Change | New code, \$10.00 off at \$75.00. | Same cart, new amounts. |
| C-18 | Catalog code | Code is refused on a small order<br>2 x SP-KEN-010<br>Guest, Urbana IL 61801. Code MHCAT26 | 'Order is under the minimum for this code' | Change | Two 1 lb bags are far under. The fault was an order over the minimum before discounts and under it after (T26-04). | \$78.85 before discounts, \$72.54 after. Also tries last year's code. |
| C-19 | Catalog code | Place C-17, then use the code again with the same email | Second time: 'already used' | Change | New code. Never tried the exact minimum. | First order is exactly \$75.00. |
| C-20 | Gift card | Buy a \$50 gift card by itself<br>1 x GC-50<br>Guest, Lakewood OH 44107 | Total \$50.00, no shipping, no tax | Change | An Ohio customer pays no tax on anything, so "no tax" proved nothing. | Maine customer. |
| C-21 | Gift card | Pay with a \$100 gift card. Make the card in back office first<br>1 x SP-DRN-050<br>1 x SP-ELB-025<br>Guest, Columbus OH 43210 | Total \$55.05, card pays it all, \$0.00 due, \$44.95 left on gift card | Change | New amounts. Never checked that the order is confirmed when no card is used. | Same cart. Checks Confirmed, e-mail and what is left. |
| C-22 | Farm account | Exempt farm, seed only. Log in as acct 10442 (password on Luz's card)<br>2 x SP-KAT-200<br>1 x SP-KAT-050<br>Acct 10442, Fort Kent ME 04743, pickup | Tax \$0.00 | Change | Seed only, so it missed that farms were let off tax on supplies (T26-18). It also used a real customer's account, and staging now sends real mail. | Farm account made that morning. Seed, cover crop and a hoe, shipped. Code tried too. |
| C-23 | Shipping | New England rate<br>1 x SP-GMT-050<br>1 x SP-GMT-025<br>Guest, Concord NH 03301 | Shipping \$14.75 | Change | Too light to show the 50 lb bag charged at the next rate up (T25-07, T26-12). | One 50 lb bag to Burlington VT. |
| C-24 | Shipping | West Coast rate<br>2 x SP-GBB-200<br>1 x SP-GBB-050<br>Guest, Corvallis OR 97330 | Shipping \$75.00 | Change | 45 lb of German Butterball is over the 10 lb limit now. | 150 lb of Kennebec, which also tests the charge for each pound over 110. |
| C-25 | Where we ship | Potatoes to Idaho are refused<br>1 x SP-KEN-050<br>Guest, Boise ID 83702, billing same | Message: 'We can't ship seed potatoes to this address' | Change | Billing and ship-to were the same, so it could not tell which one the site was looking at (T26-22). Nobody tried a nine-digit ZIP (T26-20). | Five places, billing in Maine for all of them. |
| C-26 | Where we ship | Supplies to Alaska go through<br>1 x SU-HOE<br>1 x SU-THER<br>Guest, Fairbanks AK 99701, billing same | Total \$80.00 | Change | New amounts. | Same cart. Then tries to add potatoes. |
| C-27 | Ship week | Georgia ship week<br>1 x SP-NOR-050<br>Guest, Atlanta GA 30306 | Ships week of Mar 23 | Change | Atlanta works. ZIP codes starting with 0 were read wrong (T26-13, T26-14). | Seven places, every group, three that start with 0, one with nine digits. |
| C-28 | Ship week | Wednesday noon cutoff. Do it once before noon and once after<br>1 x SP-NOR-050<br>Guest, Gainesville FL 32601 | Before noon: week of Mar 9. After noon: week of Mar 16 | Change | Still needed, with a 2027 date. But March 4 is before the clocks change, so it missed the fault in T26-24. C-50 covers that. | Wednesday, March 3. |
| C-29 | Payment | PayPal checkout | Comes back from PayPal to our confirmation page | Drop | PayPal is gone. | C-31 checks that PayPal is not offered. |
| C-30 | Payment | Cancel at PayPal | Comes back to cart, nothing lost | Drop | PayPal is gone. | None. |
| C-31 | Payment | Card approved. Log in as acct 10518 (saved address)<br>1 x SP-PON-050<br>Acct 10518, Watertown NY | Confirmation page, order in back office, email sent | Change | "Email sent" did not say what should be in it, and nobody compared the ship week (T25-09). It used a real customer's account. | Own account, a later ship week, and every line of the e-mail written out. |
| C-32 | Payment | Card declined<br>1 x SP-PON-050<br>Guest, Watertown NY 13601 | 'Card declined' message, cart still full | Change | Did not look for an order or an e-mail that should not be there. | Looks for both. |
| C-33 | Payment | Card is charged at checkout | Back office shows C-31 as Charged, same day | Change | The rule is now the other way round: charged when the box ships, not at checkout. | Nothing charged until Mark Shipped. |
| C-34 | Forms | Print-and-mail order form link | PDF opens, says 2026 | Drop | The print-and-mail form is gone. | None. C-01 would show a menu link left behind. |
| C-35 | Account | Order again from history. Log in as acct 10377<br>Acct 10377, Caribou ME | Old order goes into cart | Change | It used a real customer's account. | Uses the order from C-31, and checks the price. |
| C-36 | Totals | Same as C-08 on the iPad<br>1 x SP-KEN-050<br>1 x SP-NOR-025<br>Guest, Lakewood OH 44107 | Total \$55.05 | Change | New amounts. | Same cart as C-08, on the iPad, both ways up. |
| C-37 | Account | Forgot password, acct 10518 | Email sent | Change | "Email sent" again, to a real customer. The old mail server it used is gone. It went to junk in September (T26-30). | Test account. Opens the e-mail and uses the link. |
| C-38 | Pages | Menu on the phone | Opens and closes | Change | The cover crop page was slow on the phone (T26-29). | Opens the cover crop page too. |

**Sheet: Trouble log**

| Trouble log, matched to cases |   |   |   |   |   |
|---|---|---|---|---|---|
| 45 entries. 24 were faults in taking orders, and 5 more were faults on other pages. Only 6 of the 24 had been closed as "Site bug", so this goes by what happened and not by how it was closed. The last column is what you would see on the 29th if the fault were still there. |   |   |   |   |   |
| No. | What happened | Closed as | What it was | Case | How it would show on the 29th |
| Faults in taking orders (24) |   |   |   |   |   |
| T25-03 | PayPal order shows twice in back office, one paid, one not. Second one this week | Site bug | The site made two orders out of one PayPal payment. | C-42 | PayPal itself is gone, and C-31 checks it is not offered. Two orders for one press would show in C-42. |
| T25-05 | Two orders for the last 5 lb of Rose Finn Apple, 25-0611 and 25-0612, one minute apart. Both paid, both got a confirmation | Warehouse | The site sold the last pack twice. Not a warehouse matter. | C-43 | Both of you get a confirmation page. |
| T25-07 | Church in Burlington VT, order 25-0838. Shipping looked high on one 50 lb bag | Order desk | 50 lb bag charged at the next rate up. Same fault as T26-12, a year earlier. | C-23 | Shipping \$66.50 in place of \$39.00. |
| T25-09 | Customer picked the week of May 19 on the order page. Her confirmation email said May 12 and she was away. Box sat on the porch. 25-1077 | Warehouse | The e-mail named a different ship week from the order page. | C-31 | You pick May 24 and the e-mail or the office says May 10 or 17. |
| T26-02 | 26-0188, La Crosse WI. 1 lb, 2.5 lb and 5 lb Kennebec. Site charged \$63.65, my books say \$63.64. Third one like it since we opened | No fault found | Brian was right. The site rounded the discount once on the order in place of each line. | C-08 | Total \$56.30 in place of \$56.29. |
| T26-04 | 26-0241, Fort Wayne IN. One Kennebec 1 lb, one Kennebec 5 lb, one German Butterball 5 lb. Took the catalog code. Prices add to \$60.40, but she only paid \$57.98 for them before the code | Order desk | The \$60 test was made before discounts. It should be after. | C-18 | Code is taken. Total \$88.54 in place of \$98.54. |
| T26-05 | 26-0302, Madison WI. \$25.50 of Yukon Gold and a \$50 gift card, and the catalog code went through | Order desk | A gift card in the cart counted toward the minimum. | C-45 | Code is taken. Total \$78.36 in place of \$88.36. |
| T26-07 | Message on the machine from a lady in Bangor, left 8:10 pm Saturday Jan 31. Says the early-order discount had gone off her cart | Customer error | She was in time. The site ended January at 7:00 pm our time because it keeps UTC. | C-15 | No discount. Total \$100.85 in place of \$94.86. |
| T26-09 | 26-0459, Lock Haven PA. One 20 lb and one 5 lb Superior. No volume price on it, paid \$107.20 in all | Site bug | Exactly 25 lb got no volume price. | C-10 | No discount. Total \$112.70 in place of \$108.77. |
| T26-10 | PayPal sent customer back to an empty page | Site bug | PayPal sent the customer back to a blank page. | C-31 | PayPal is gone. C-31 checks it is not offered and that a paid order ends on a full confirmation page. |
| T26-11 | 26-0498 and 26-0499, same man, same cart, same minute. Camp on Portage Lake with slow internet, says the button just sat there so he hit it again. Both charged | Customer error | Pressing twice made two orders. Not the customer's error. | C-42 | Two orders in the office for testorders+42. |
| T26-12 | 26-0517, Burlington VT. One 50 lb Kennebec, shipping \$62.50. Rate card says \$36.75. I tried 45 lb and 20 lb and those come out right | Site bug | 50 lb bag charged at the next rate up. | C-23 | Shipping \$66.50 in place of \$39.00. Total \$157.12. |
| T26-13 | Three Caribou orders down for the week of April 27. Caribou should be May 11. Ohio and Pennsylvania look right | Warehouse | The 0 was dropped from Maine ZIP codes. 04736 was read as 473, Indiana. | C-27 | Caribou, place e, says April 26 and \$13.75. |
| T26-14 | Same thing with a Manchester NH order, down for March 23 | Warehouse | Same cause. 03101 was read as 310, Georgia. | C-27 | Manchester, place f, says March 22 and \$15.25. |
| T26-15 | 26-0583, White River Jct VT. 20 lb Red Norland and two 5 lb buckwheat. Got 5% off the potatoes | Order desk | Cover crop pounds counted toward the volume price. | C-47 | 5% comes off the Norland. Total \$121.32 in place of \$124.00. |
| T26-16 | 26-0611, Bangor. Three 5 lb Green Mountain shipped UPS. \$71.85 of potatoes and \$21.00 shipping, tax \$5.11 | Site bug | Tax was charged on the shipping. | C-40 | Tax \$5.01 in place of \$3.79. Total \$96.12. |
| T26-18 | Going through farm accounts for the sales tax return. 26-0540, Houlton farm, exempt. Two 50 lb Katahdin and two hilling hoes. No tax at all on it | Order desk | The farm exemption took tax off supplies too. | C-22 | No tax. Total \$233.59 in place of \$235.93. |
| T26-19 | Woman in Concord NH who is blind. Got as far as pack size and the page stopped talking to her. Couldn't get to the pay button without a mouse | Order desk | The site could not be used with a screen reader or without a mouse. | C-44 | Narrator goes quiet, or you need the mouse. |
| T26-20 | 26-0714, Alamosa, Colorado, 81101-2214. We don't ship potatoes there. Site took it and gave him April 13 | Site bug | A nine-digit ZIP got round the block on 811. | C-25 | Place c is offered a ship week. |
| T26-21 | 26-0765. Grandmother in Boise sending 5 lb to a grandson in Bangor. Site said we can't ship potatoes to her | Customer error | The site looked at her billing address. The box was going to Maine. | C-51 | Potatoes are refused. |
| T26-22 | Label came up for Missoula, Montana, 26-0770. Billing address is Portland, Maine | Warehouse | Same cause the other way. Billing in Maine let a Montana box through. | C-25 | Place b is offered a ship week. |
| T26-24 | 26-0829, State College PA, came in at 12:35 today and it's down for this coming Monday. Boxes were already packed. Two more the same by 12:50 | Warehouse | In daylight time the site's noon was 1:00 pm. | C-50 | At 12:01 it still offers April 26. |
| T26-25 | 26-0884, man from Colebrook NH picked up here today. 10 lb Kennebec and a pack of sacks, \$66.40. No tax | Order desk | No tax on a pickup because the customer lives in New Hampshire. | C-09 | No tax. Total \$65.16 in place of \$68.74. |
| T26-27 | 26-0958. He had three 5 lb bags and the catalog code, then took two bags out. Code stayed on | Customer error | The code was not tested again when the cart changed. Not the customer's error. | C-46 | Code stays on. Total \$47.21 in place of \$57.21. |
| Faults on other pages (5) |   |   |   |   |   |
| T25-06 | Photo missing on Adirondack Red page | Site bug | Photo missing. | C-03 | No photo on Adirondack Red. |
| T25-08 | Contact form sent us 211 junk messages overnight | Site bug | Contact form had nothing to stop junk. | C-07 | It sends without the tick. |
| T25-13 | Search for 'rosefinn' as one word finds nothing | Site bug | Search did not know the one-word name. | C-02 | rosefinn finds nothing. |
| T26-29 | Cover crop page loads slow on the phone | Site bug | Photos too big for a phone. | C-38 | Page takes more than about 5 seconds. |
| T26-30 | Forgot-password email landing in junk folders | Site bug | Mail landing in junk. | C-37 | E-mail is in junk. This shows our own inbox only, not Gmail or Yahoo. |
| Not faults in the site (16) |   |   |   |   |   |
| T25-01 | Site down about 40 min from 9:15. Host had a bad switch. | Hosting | The host's switch failed. | None |   |
| T25-02 | Customer says 8 lb is two 2.5s and three 1s and why don't we have a 4 lb pack | Suggestion | A suggestion about pack sizes. | None |   |
| T25-04 | Caller can't log in. Had caps lock on | Customer error | Caps lock. | None |   |
| T25-10 | Wants to know if he can plant what he bought at the supermarket | Question | A growing question. | None |   |
| T25-11 | Card fees up in May | No fault found | Nothing to do with the site. | None |   |
| T25-12 | Security certificate ran out overnight. Browser warning until 8:20 am | Hosting | Certificate, at the host. The live-site check in the procedure looks for the browser warning. | None |   |
| T26-01 | Customer wants the print order form, can't find it | Question | A question. The form is gone this year. | None |   |
| T26-03 | Man with 40 lb in his cart says he should get the early 4% and the volume 5%, makes 9%. Site only gave 5% | Site bug | Logged as a site bug, but the site was right. The two discounts are never added. C-22 checks it. | None |   |
| T26-06 | Card declined three times. Bank had it on hold | Customer error | The bank's hold. | None |   |
| T26-08 | Site refuses potatoes to his place in Bozeman, Montana. He says other companies ship there | Site bug | Logged as a site bug, but the site was right. We do not ship potatoes to Montana. | None |   |
| T26-17 | Email wants to know when we ship to 13601 | Question | A question. May 11 was right. | None |   |
| T26-23 | Cat ate the label on the bag, what variety is it | Question | A question. | None |   |
| T26-26 | Boxes late to Ohio, carrier had a truck off the road | Carrier | The carrier. | None |   |
| T26-28 | Says site won't let her order potatoes | No fault found | The site was right. Potatoes were closed. | None |   |
| T26-31 | Does the site do Canadian orders yet | Question | A question. | None |   |
| T26-32 | Customer got our newsletter twice | No fault found | Two addresses on file. | None |   |

**Sheet: Workings**

| Where the amounts come from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Timothy and Brian. Luz and Deepa do not need this sheet. Every cell in the totals is a formula: change a price, rate or quantity below and the totals follow. The amounts written in the Cases sheet are typed, so they must then be changed by hand. C-12 is a freight quote, so its total is the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rules used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Early order |   | 0.08 |   |   | Charged up to, lb |   | 6 | 11 | 22 | 33 | 55 | 110 | Each lb over |   |   |
| Volume from 25 lb |   | 0.05 |   |   | Rate area 1 |   | 12.5 | 15.75 | 22.25 | 28.5 | 39 | 66.5 | 0.61 |   |   |
| Volume from 100 lb |   | 0.1 |   |   | Rate area 2 |   | 13.75 | 17.75 | 26 | 34.25 | 48.5 | 84 | 0.78 |   |   |
| Volume from 250 lb |   | 0.15 |   |   | Rate area 3 |   | 15.25 | 20.5 | 31.5 | 42.75 | 62 | 109 | 1.02 |   |   |
| Catalog code |   | 10 |   |   | Rate area 4 |   | 17.5 | 24.75 | 39.5 | 54 | 79.5 | 141 | 1.31 |   |   |
| Code minimum |   | 75 |   |   | Rate area 5 |   | 24 | 38.5 | 66 | 94 | 148 | 278 | 2.6 |   |   |
| Maine tax |   | 0.055 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Packing factor |   | 1.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals, one line for each cart and period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Order placed | ZIP | Rate area | Potato lb | Volume rate | Goods | Discount | Gift cards bought | Goods after discount | Code | Taxed | Maine tax | Potato box, lb | Potato shipping | Other box, lb |
| C-31 | To Jan 31 | 13601 | 2 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-31 | From Feb 1 | 13601 | 2 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-41 | To Jan 31 | 50309 | 3 | 2.5 | 0 | 16.95 | 1.36 | 0 | 15.59 | 0 | 0 | 0 | 3 | 15.25 | 0 |
| C-41 | From Feb 1 | 50309 | 3 | 2.5 | 0 | 16.95 | 0 | 0 | 16.95 | 0 | 0 | 0 | 3 | 15.25 | 0 |
| C-42 | To Jan 31 | 44107 | 2 | 2.5 | 0 | 16.95 | 1.36 | 0 | 15.59 | 0 | 0 | 0 | 3 | 13.75 | 0 |
| C-42 | From Feb 1 | 44107 | 2 | 2.5 | 0 | 16.95 | 0 | 0 | 16.95 | 0 | 0 | 0 | 3 | 13.75 | 0 |
| C-19 | To Jan 31 | 61801 | 2 | 0 | 0 | 75 | 0 | 0 | 75 | 10 | 0 | 0 | 0 | 0 | 3 |
| C-19 | From Feb 1 | 61801 | 2 | 0 | 0 | 75 | 0 | 0 | 75 | 10 | 0 | 0 | 0 | 0 | 3 |
| C-43 | To Jan 31 | 43210 | 2 | 5 | 0 | 33.5 | 2.68 | 0 | 30.82 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-43 | From Feb 1 | 43210 | 2 | 5 | 0 | 33.5 | 0 | 0 | 33.5 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-44 | To Jan 31 | 03301 | 1 | 2.5 | 0 | 16.95 | 1.36 | 0 | 15.59 | 0 | 0 | 0 | 3 | 12.5 | 0 |
| C-44 | From Feb 1 | 03301 | 1 | 2.5 | 0 | 16.95 | 0 | 0 | 16.95 | 0 | 0 | 0 | 3 | 12.5 | 0 |
| C-32 | To Jan 31 | 13601 | 2 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-32 | From Feb 1 | 13601 | 2 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-08 | To Jan 31 | 44107 | 2 | 7.5 | 0 | 41.9 | 3.36 | 0 | 38.54 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-08 | From Feb 1 | 44107 | 2 | 7.5 | 0 | 41.9 | 0 | 0 | 41.9 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-27a | To Jan 31 | 32601 | 3 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 15.25 | 0 |
| C-27a | From Feb 1 | 32601 | 3 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 15.25 | 0 |
| C-27b | To Jan 31 | 30306 | 3 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 15.25 | 0 |
| C-27b | From Feb 1 | 30306 | 3 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 15.25 | 0 |
| C-27c | To Jan 31 | 97330 | 4 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 17.5 | 0 |
| C-27c | From Feb 1 | 97330 | 4 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 17.5 | 0 |
| C-27d | To Jan 31 | 44107 | 2 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-27d | From Feb 1 | 44107 | 2 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 13.75 | 0 |
| C-27e | To Jan 31 | 04736 | 1 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 22.95 | 1.26 | 6 | 12.5 | 0 |
| C-27e | From Feb 1 | 04736 | 1 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 24.95 | 1.37 | 6 | 12.5 | 0 |
| C-27f | To Jan 31 | 03101 | 1 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 0 | 0 | 6 | 12.5 | 0 |
| C-27f | From Feb 1 | 03101 | 1 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 0 | 0 | 6 | 12.5 | 0 |
| C-27g | To Jan 31 | 04758-0000 | 1 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 22.95 | 1.26 | 6 | 12.5 | 0 |
| C-27g | From Feb 1 | 04758-0000 | 1 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 24.95 | 1.37 | 6 | 12.5 | 0 |
| C-51 | To Jan 31 | 04401 | 1 | 5 | 0 | 24.95 | 2 | 0 | 22.95 | 0 | 22.95 | 1.26 | 6 | 12.5 | 0 |
| C-51 | From Feb 1 | 04401 | 1 | 5 | 0 | 24.95 | 0 | 0 | 24.95 | 0 | 24.95 | 1.37 | 6 | 12.5 | 0 |
| C-17 | To Jan 31 | 61801 | 2 | 17.5 | 0 | 92.8 | 7.43 | 0 | 85.37 | 10 | 0 | 0 | 20 | 26 | 0 |
| C-17 | From Feb 1 | 61801 | 2 | 17.5 | 0 | 92.8 | 0 | 0 | 92.8 | 10 | 0 | 0 | 20 | 26 | 0 |
| C-46 | To Jan 31 | 61801 | 2 | 7.5 | 0 | 42.9 | 3.44 | 0 | 39.46 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-46 | From Feb 1 | 61801 | 2 | 7.5 | 0 | 42.9 | 0 | 0 | 42.9 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-39 | To Jan 31 | 04736 | 1 | 20 | 0 | 122.5 | 9.16 | 0 | 113.34 | 0 | 113.34 | 6.23 | 22 | 22.25 | 7 |
| C-39 | From Feb 1 | 04736 | 1 | 20 | 0 | 122.5 | 0 | 0 | 122.5 | 0 | 122.5 | 6.74 | 22 | 22.25 | 7 |
| C-40 | To Jan 31 | 04401 | 1 | 15 | 0 | 74.85 | 5.99 | 0 | 68.86 | 0 | 68.86 | 3.79 | 17 | 22.25 | 0 |
| C-40 | From Feb 1 | 04401 | 1 | 15 | 0 | 74.85 | 0 | 0 | 74.85 | 0 | 74.85 | 4.12 | 17 | 22.25 | 0 |
| C-21 | To Jan 31 | 43210 | 2 | 7.5 | 0 | 41.9 | 3.36 | 0 | 38.54 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-21 | From Feb 1 | 43210 | 2 | 7.5 | 0 | 41.9 | 0 | 0 | 41.9 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-36 | To Jan 31 | 44107 | 2 | 7.5 | 0 | 41.9 | 3.36 | 0 | 38.54 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-36 | From Feb 1 | 44107 | 2 | 7.5 | 0 | 41.9 | 0 | 0 | 41.9 | 0 | 0 | 0 | 9 | 17.75 | 0 |
| C-23 | To Jan 31 | 05401 | 1 | 50 | 0.05 | 98.5 | 7.88 | 0 | 90.62 | 0 | 0 | 0 | 55 | 39 | 0 |
| C-23 | From Feb 1 | 05401 | 1 | 50 | 0.05 | 98.5 | 4.93 | 0 | 93.57 | 0 | 0 | 0 | 55 | 39 | 0 |
| C-11 | To Jan 31 | 14850 | 2 | 100 | 0.1 | 197 | 19.7 | 0 | 177.3 | 0 | 0 | 0 | 110 | 84 | 0 |

… (143 more rows and more columns in the original file)

## order-site-test-procedure.docx

[Open the file](output/order-site-test-procedure.docx) · Word document, 42 KB

For Luz, Deepa and anyone who fills in for them. The cases and the running order for December 29 are in the test workbook.

#### 1. Setting up

Testing is done on staging, https://staging.prestileseed.com. It is a full copy of the live site. Set up on the morning of the test, not the day before. Everything made on staging is wiped at 2:00 every morning.

1.  Ask Randy which build is on staging. Write it down. If he loads a new one later, write that down too, with the time.

2.  Sign in to the office at /office with your usual login.

3.  Look at Office \> System \> Clock. It should show today, in UTC. UTC is five hours ahead of us in winter and four from mid-March to November.

4.  Open the testorders@prestileseed.com inbox. All test mail goes there. The staging guide still says to look in /mail, but that is gone.

5.  Make the accounts and gift cards listed on the sheet "Start here". Write the passwords and card numbers in the yellow boxes.

6.  Open staging on the phones and the iPad.

##### Be careful of these

- **Real mail.** Staging now sends real e-mail. Use only testorders addresses, such as testorders+31@prestileseed.com. Never use a customer's account or address.

- **Real people's orders.** They are in the staging office too. Press Mark Shipped only on an order named Test.

- **The clock.** It goes forward only, the site is off about 15 minutes each time, and it moves for everybody. Say so before you move it.

- **Orders after the clock has moved.** They stay Pending. The card company's test server keeps real time, and the site turns away its messages once they look more than five minutes old. So place every order first and move the clock after.

#### 2. Running a case

1.  Follow the running order. Use the machine it names.

2.  Check the office clock against the case. A right amount on the wrong date is a wrong amount.

3.  Put in exactly what the case says. If you slip, empty the cart and start over.

4.  Check every line under "You should see". Then look for anything there that should not be, such as a tax line on an Ohio order.

5.  If the case places an order, check the confirmation page, the e-mail and the office against the sheet "E-mail and office".

6.  Choose Pass or Fail, and write the order number beside it. Pass means every line was right. Never pass a case with "OK" and a reason.

7.  If you could not do the case, choose Not run and say why.

The site may use different words from ours. That is a Pass if a customer would understand the same thing. Amounts, dates and refusals have to be exactly right. A penny off is a Fail.

#### 3. Writing down a failure

Do it right away, before you touch anything else.

1.  Take a picture of the whole screen, with the cart and the address showing. Name it with the case number and time.

2.  Fill in the next line on the sheet "Failures".

3.  Try the case once more from an empty cart. Write whether it did the same thing.

4.  Call Randy and read him the line. Write the time you told him. Then go on to the next case.

Write what you saw, not why you think it happened. For example:

| **Not enough**            | **Enough**                                                                                                                                                                                                                |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Shipping wrong on big bag | C-23, 10:34, Deepa, Android Chrome, clock on today. 1 x Kennebec 50 lb to Burlington VT 05401. Should be shipping \$39.00, total \$129.62. Saw shipping \$66.50, total \$157.12. Same the second time. Picture C-23-1034. |

Report every wrong amount, even one you think is the customer's mistake or too small to matter. Last season most of the real faults were closed as something else.

#### 4. Re-checking a fix

- A change to a setting takes Randy about 5 minutes. A fix to the code takes about an hour, and staging is off for the last 10 minutes.

- When he says it is ready, do the whole case again from an empty cart, with a b in the address (testorders+39b). Do not just look at the one line that was wrong.

- Then run the neighbors below. Prices, discounts, the code, tax and shipping are all worked out in one place now, so a fix to one can break another.

- If the site's clock is past January 31, use the amounts under "Past January 31".

- If it passes, change Fail to Pass on the Cases sheet. Leave the line on the Failures sheet and fill in the re-check.

| **What Randy changed**                               | **Run these again as well as the one that failed**                                                               |
|------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| **Prices, discounts, catalog code, tax or shipping** | C-08, C-14, C-18, C-23 and C-09. If they were first run in January, use the February amounts after midnight      |
| **When the early-order discount ends**               | C-15 before midnight, then C-16 after                                                                            |
| **Wednesday cutoff or ship weeks**                   | C-27. Then C-28 and C-50, on a later Wednesday. The times to type are in those two cases under "Past January 31" |
| **Placing an order, card or gift card**              | C-31, C-33, C-39, C-42                                                                                           |
| **Order e-mail**                                     | C-31 and C-39                                                                                                    |
| **Addresses and ZIP codes**                          | C-25, C-27, C-51                                                                                                 |
| **Look or layout of the order page**                 | C-44, C-36, and C-14 on the iPhone                                                                               |

**After the clock has moved.** It cannot go back that day. A January case cannot be re-checked in April. C-28 cannot be re-checked once the clock has gone on to April, so if the cutoff is changed after that, tell Timothy the winter noon has not been checked again. A placed order can only be re-checked if Randy first lengthens the callback time limit on staging (callback_max_age_seconds). He sets it back to 300 when you finish. He can also rebuild staging, but that takes 40 minutes and wipes the day's work.

#### 5. What stops the release

The release does not go if any one of these is true when testing ends:

- A customer would pay the wrong amount, by any sum, in price, discount, code, tax, shipping or gift card.

- A card would be charged twice, at the wrong time, or not at all when a box ships.

- One order could become two, or the last pack could be sold twice.

- A ship week is wrong, or is different on the page, in the e-mail or in the office.

- Potatoes are accepted for a place we do not ship to, or refused for a place we do.

- A customer cannot finish an order on a PC, iPhone, iPad or Android phone, or without a mouse and with the screen read aloud.

- The confirmation e-mail does not come, or has something wrong in it.

- **Any case marked "Must pass" is at Fail, at Not run, or fixed but not re-checked.** Not tested counts as not passed.

These do not stop it: wording, looks, and the cases marked No under "Must pass". List them for Randy with a date.

On the 29th the last call to Randy for a code fix is **2:15**, and Luz gives Timothy the counts at **3:15**. Timothy makes the decision and tells Wayne Phillips by **4:00**. If he lets the release go with something open, he writes down the case number, what customers will see, who is watching for it, and when it will be fixed.

#### 6. Checking the live site after any change

One person, a PC and a phone, 19 minutes. Do it after every change to the live site, however small. It does not show that a card can be charged or that e-mail goes out. Only a real order shows that.

**Never press Place Order.** Live has no test mode. An order there is real: it takes stock at once, reaches Michael's pick list within five minutes, and goes to Brian's books at 6:00 pm. Do not type a card number, and do not use a staging test card.

| **Minutes** | **Do this**                                                                                                                                                  | **You should see**                                                                                             | **OK?** |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------|
| **3**       | Open the live site on the PC. Open the Adirondack Red page. Search for rosefinn.                                                                             | No browser warning. A photo, and 5 lb at \$28.95. Rose Finn Apple Fingerling in the results.                   |         |
| **6**       | Put **cart A** in the cart. Go to the order page. Guest, 100 Main Street, Bangor ME **04401-0000**, testorders+live@prestileseed.com. Type the code MHCAT27. | Every amount for cart A below. Two shipping lines. Ship week as below. No PayPal.                              |         |
| **1**       | Change the ship-to to Boise ID 83702.                                                                                                                        | Potatoes are refused.                                                                                          |         |
| **6**       | On the phone, put **cart B** in the cart. Go to the order page. Guest, 100 Main Street, Lakewood OH 44107.                                                   | Every amount for cart B below. Nothing cut off.                                                                |         |
| **2**       | In the live office, open the newest real order placed since the change. Only look.                                                                           | Confirmed, not Pending. Its ship week and total are filled in. If there is none yet, look again when there is. |         |
| **1**       | Empty both carts. Write down the date, time, your name and what was changed.                                                                                 |                                                                                                                |         |

[TABLE]

- **Ship week.** Cart A to Bangor says May 10 until noon on Wednesday, May 5. Cart B to Lakewood says April 26 until noon on Wednesday, April 21. After that it is the next Monday, or the one after once Wednesday noon has gone by. June 7 is the last.

- **Out of 50 lb Kennebec?** Use Katahdin or Superior, same price. **After June 2,** skip the Boise step.

- **Anything wrong,** even a penny: call Randy, then Timothy, right then. Take a picture. Do not wait for a customer to find it.
