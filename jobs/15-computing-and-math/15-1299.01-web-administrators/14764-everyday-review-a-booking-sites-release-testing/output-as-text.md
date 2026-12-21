# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Release\_Test\_Cases\_v4.0.xlsx

[Open the file](output/Release_Test_Cases_v4.0.xlsx) · Excel workbook, 55 KB

**Sheet: Start here**

| Revised release tests, version 4.0 |   |   |   |   |
|---|---|---|---|---|
| Boxelder Reservation Systems. For release R27.1, tested Monday, January 11, 2027. Goes with the written review. |   |   |   |   |
| Tab | What it has |   |   |   |
| Cases | The 43 revised cases, same columns as version 3.2. |   |   |   |
| Run plan | Who runs what, in what order, on January 11. What must be ready by 1:00 p.m. The payments to expect. |   |   |   |
| Test park setup | The test park sheet from version 3.2, with two lines added (shaded). |   |   |   |
| Functions | All 45 functions: the cases that test each one now and after the changes, and what is still not tested. |   |   |   |
| Faults | The 24 faults parks reported: why testing missed each, and the case for it now. Then five known and released. |   |   |   |
| Faults caught | The 14 faults testing did catch, so you can see the new set does not lose them. |   |   |   |
| Old cases | What happened to each of the 51 current cases. |   |   |   |
| Does it fit? |   |   |   |   |
|   | Cases | Planned minutes | Limit | Note |
| Whole set | 43 | 375 | 380 | Procedure limit for planned minutes. The 40 minutes for running failed cases again are on top, untouched. |
| Alice | 22 | 186 | 190 | Half of 380 each. |
| Bradley | 21 | 189 | 190 | Half of 380 each. |
| P1 cases | 21 | 200 | 210 | One tester alone has 210 minutes, so one person can still run every P1 case. |
| P2 cases | 17 | 140 |   |   |
| P3 cases | 5 | 35 |   | First to go if time runs short. |
| What R27.1 changes, and the cases that test it |   |   |   |   |
| Line in the release notes | Cases |   |   | What is not tested |
| 2027 rates and tax tables | TC-030, TC-031, TC-032, TC-103, TC-117 |   |   | Each park's own 2027 figures. These cases check the test park's. |
| Season opening page rebuilt | TC-104, TC-117 |   |   | How it holds up when many guests arrive at 8:00 a.m. |
| Update to the card form | TC-041, TC-043, TC-048, TC-106, TC-107, TC-108, TC-111, TC-116 |   |   | American Express. The test park has no test card for it. |
| Keyboard can leave the calendar | TC-101 |   |   |   |
| What I assumed. Matthew Russell to correct anything that is wrong before January 11 |   |   |   |   |
| The test park can be given its own opening date. January 15, 2027, 8:00 a.m. is used because it is the real one at Slate Prairie. |   |   |   |   |
| Once set, the staging clock runs on from that time, and holds, reset links, texts and reports all follow it. It is shared, so only Alice moves it. |   |   |   |   |
| The test park is cleared of old bookings, holds and blocks before each run. Version 3.2 also books the same sites every month. |   |   |   |   |
| The deposit on a group booking is the sum of what each unit would owe on its own. The function list says only "one deposit for the group". This affects TC-110. |   |   |   |   |
| The accounting export dates payments by the staging clock. |   |   |   |   |
| Minutes for new and changed cases are estimates, based on what similar cases took in the 2026 log. Nobody has run the new cases yet. Enter real minutes in the log on January 11 and correct the plan afterward. |   |   |   |   |
| Dates and amounts are for the 2027 season. The staging clock is set to the same dates every month, so they stay good until the test park moves to 2028. |   |   |   |   |
| Functions tested (45 on the list, 23 rated High) |   |   |   |   |
| Tested? | All, now | All, after | High, now | High, after |
| Yes | 14 | 41 | 3 | 20 |
| Part | 19 | 4 | 13 | 3 |
| No | 12 | 0 | 7 | 0 |
| Total | 45 | 45 | 23 | 23 |
| Why testing missed the faults that parks reported |   |   |   |   |
| Reason | All parks | Slate Prairie (SLP) | SLP, Severity 1 | What it means |
| No test | 10 | 5 | 4 | No case looked at that function, or at the new part of it. |
| Checked too little | 7 | 2 | 0 | A case ran and passed, but did not check the amount, date or figure that was wrong. |
| Wrong device | 4 | 1 | 1 | A case ran and passed on a Windows computer. The fault was on a phone or tablet. |
| Test not run | 3 | 1 | 0 | The right case was on the list and was skipped. |
| Total | 24 | 9 | 5 |   |
| What happened to the 51 current cases |   |   |   |   |
|   | Cases | Minutes they took |   | Note |
| Kept | 0 | 0 |   | None stayed exactly as it was. Each one that stays now gives the exact result, the device, or both. |
| Changed | 25 | 173 |   |   |
| Merged | 24 | 137 |   | Folded into another case. |
| Dropped | 2 | 16 |   | The function is no longer on the site. |
| Total | 51 | 326 |   | 25 changed and 18 new (TC-101 to TC-118) make the 43 in the revised set. |

**Sheet: Cases**

| Release test cases, version 4.0 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Boxelder Reservation Systems, LLC. Run on staging against the test park (TESTPK). Run in the order on the Run plan. Pass means every amount, date and message matches. |   |   |   |   |   |   |   |   |   |
| Case ID | Area | Title | Priority | Test data | Steps | Expected result | Browser | Planned min | Last revised |
| TC-001 | Public pages | Home page, menus, footer and secure address | P2 | None | 1. Type the test park address with http:// in front. Open it.<br>2. Hold Ctrl and click every item in the main menu. Look at each tab, then close it.<br>3. Open Park Rules. Click the logo.<br>4. Scroll to the footer. Hold Ctrl and click every link and every social media icon. Look at each tab. | 1. Address changes to https and the padlock shows. Logo, picture and Book button show.<br>2. Each item opens the page it names. No blank page and no "page not found".<br>3. Home page opens.<br>4. Each link opens the page it names. Every icon is there and opens the park's page on that service. | Firefox / Windows | 13 | Dec 2026 |
| TC-005 | Public pages | Information pages, and editing them | P3 | manager1. About page | 1. Sign in as manager1. Open the About page for editing, add the word TEST at the end and save.<br>2. As a guest, open About and read to the bottom.<br>3. Take the word out and save. Reload About.<br>4. Open Park Rules.<br>5. Open Directions. | 1. Saves with no error.<br>2. TEST shows. All the text and the picture show; nothing is cut off or overlaps.<br>3. TEST is gone.<br>4. All the text shows.<br>5. The map shows the test park. | Chrome / Windows | 10 | Dec 2026 |
| TC-006 | Public pages | Photo gallery on a tablet | P3 | None | 1. Open Gallery. Tap three pictures, closing each one.<br>2. Open the first picture. Tap next through to the last picture.<br>3. On the last picture, tap previous. Go on back to the first. | 1. Each opens full size. Captions do not cover the picture.<br>2. Moves on one picture at a time.<br>3. Previous works on every picture, the last one included. | Safari / iPad | 6 | Dec 2026 |
| TC-010 | Public pages | Contact form | P3 | Name: Test Guest. Email: guest1 test inbox. Message: Test, and today's date | 1. Fill in the contact form and send.<br>2. Open the park test inbox.<br>3. Open the guest1 test inbox. | 1. Thank-you message shows.<br>2. The message has arrived, with the name, email and text as typed.<br>3. A copy has arrived. | Chrome / Windows | 7 | Dec 2026 |
| TC-101 | Public pages | Book with the keyboard only | P2 | RV-03, arrive Tue May 18, 2027, 2 nights, 2 adults. Do not touch the mouse | 1. From the home page, use Tab and Enter to reach Book and open the calendar pop-up.<br>2. Choose the dates with the arrow keys and Enter. Open the pop-up again and press Tab until you leave it. Open it once more and press Esc.<br>3. Go on by keyboard to search, choose RV-03 and reach guest … | 1. You can always see which item is selected.<br>2. Dates are set. Tab leaves the pop-up and Esc closes it.<br>3. Every step can be done without the mouse.<br>4. Narrator reads out the name of each field. | Chrome / Windows | 10 | Dec 2026 |
| TC-102 | Public pages | Consent banner and visit statistics | P3 | New private window | 1. Press F12 and open the Network tab. Tick Preserve log. Open the test park home page. Note the web addresses listed under Domain (right-click a column heading to show it).<br>2. Click Decline on the banner. Open Park Rules.<br>3. Close the window. Open a new private window the same way and click … | 1. Banner shows.<br>2. No new address appears.<br>3. One new address appears, the statistics service. It was not there before Accept. | Chrome / Windows | 5 | Dec 2026 |
| TC-020 | Search | Search by dates, party size and unit type | P1 | Arrive Tue Sept 28, 2027, 2 nights, 2 adults. For step 6: arrive Wed Sept 15, 1 night. Run after TC-041 | 1. In the search box on the home page, leave the dates empty and search.<br>2. In the same box enter Sept 28, 2 nights, 2 adults, RV. Search.<br>3. Open Book. Same dates and party, choose Cabin. Search.<br>4. Change the party to 5 adults. Search.<br>5. Change to 2 adults and Tent. Search.<br>6. … | 1. "Choose your dates" shows.<br>2. Twelve RV sites, RV-01 to RV-12.<br>3. Four cabins, C-1 to C-4.<br>4. No cabins (they sleep 4).<br>5. Six tent sites, T-01 to T-06.<br>6. RV-05 is not in the list, because TC-041 booked it. RV-04 is. | Safari / MacBook | 11 | Dec 2026 |
| TC-024 | Search | Availability calendar | P1 | RV-05. Run after TC-041 | 1. Open Availability and choose RV-05.<br>2. Step forward to September 2027, one month at a time.<br>3. Look at September 13 to 16. | 1. Opens on January 2027, the month on the staging clock, not the month before.<br>2. Month names run in order. September 1 is a Wednesday.<br>3. Nights of the 14th and 15th are grey. The 13th and 16th are open. | Edge / Windows | 7 | Dec 2026 |
| TC-025 | Search | Site map on a phone | P2 | RV-04 and RV-10 | 1. Open Site Map.<br>2. Tap the RV-04 pin. Close the card.<br>3. Pinch to zoom in. Tap the RV-10 pin. | 1. Map shows all the sites.<br>2. The RV-04 card opens: 30 ft, 30 amp.<br>3. The RV-10 card opens: 60 ft, 50 amp. | Safari / iPhone | 5 | Dec 2026 |
| TC-026 | Search | Filter by RV length and amperage; sort by price | P2 | Arrive Tue Sept 28, 2027, 2 nights, 2 adults | 1. Search for RV sites. Enter length 38 ft.<br>2. Change the length to 40 ft.<br>3. Change the length to 41 ft.<br>4. Clear the length. Tick 50 amp.<br>5. Untick 50 amp. Tick 30 amp.<br>6. Clear the filters. Search for any unit and sort by price. | 1. RV-05 to RV-12 only. No 30 ft site.<br>2. RV-05 to RV-12 (an exact fit is offered).<br>3. RV-09 to RV-12 only.<br>4. RV-05 to RV-12 only.<br>5. RV-01 to RV-04 only.<br>6. Lowest first: tents \$68.00, RV sites \$124.00, cabins \$236.00 for the stay before tax. | Chrome / Windows | 9 | Dec 2026 |
| TC-103 | Search | Minimum stay | P1 | 2 adults, 2027 dates | 1. RV, arrive Sat May 29, 1 night. Then Sat July 3, 1 night. Then Sat Sept 4, 1 night.<br>2. RV, arrive Fri May 28, 2 nights.<br>3. RV, arrive Fri May 28, 3 nights.<br>4. Cabin, arrive Mon July 12, 1 night.<br>5. RV, arrive Mon July 12, 1 night. | 1. Each is refused: "Minimum stay is 3 nights".<br>2. Refused, same message (the stay includes the Saturday).<br>3. RV sites are offered.<br>4. Refused: "Minimum stay is 2 nights".<br>5. RV sites are offered. | Chrome / Windows | 7 | Dec 2026 |
| TC-104 | Search | Season opening at 8:00 a.m. Mountain | P1 | Test park opening date: Fri Jan 15, 2027, 8:00 a.m. Stay: arrive Fri May 14, 2027, 2 nights, 2 adults, RV. desk1. Test Visa. Run first | 1. On the iPhone, open Settings, General, Date &amp; Time. Turn off Set Automatically and choose New York.<br>2. On the computer, open Admin, Test Tools. Set the staging clock to Jan 15, 2027, 7:55 a.m. Tell Bradley.<br>3. As a guest, search for the stay on the computer and on the iPhone.<br>4. In … | 1. Time zone is New York.<br>2. Clock is set.<br>3. Both show "Opens on" with January 15, 2027. Neither can book.<br>4. Staff can book early. \$65.53 is taken and the booking saves.<br>5. Both now list RV sites, without RV-01, and both reach guest details.<br>6. iPhone shows Mountain time. | Chrome / Windows and Safari / iPhone | 13 | Dec 2026 |
| TC-105 | Search | Waitlist | P3 | manager1. C-1, C-2 and C-4, nights of Oct 5, 6 and 7, 2027. guest2 test inbox. Run either side of TC-053 | 1. Part 1, before TC-053. As manager1, block the three cabins for those nights.<br>2. Signed out, search for a cabin, arrive Tue Oct 5, 3 nights. Leave the dates and the guest2 email on the waitlist.<br>3. Run TC-053, which frees C-3.<br>4. Part 2. Open the guest2 inbox. Then unblock the three … | 1. Blocks are saved.<br>2. No cabins are offered. The waitlist says the request is saved.<br>3. See TC-053.<br>4. A waitlist email has come for the Oct 5 dates. | Chrome / Windows | 7 | Dec 2026 |
| TC-117 | Search | First and last nights of the season | P2 | RV, 2 adults, 2027 dates | 1. Arrive Fri April 30, 2 nights.<br>2. Arrive Sat May 1, 1 night.<br>3. Arrive Fri Oct 15, 1 night.<br>4. Arrive Fri Oct 15, 2 nights. | 1. No sites offered.<br>2. Sites offered at \$62.00.<br>3. Sites offered at \$62.00.<br>4. No sites offered (the 16th is closed). | Chrome / Windows | 5 | Dec 2026 |
| TC-030 | Pricing | Nightly rates, taxes and deposit for each unit type | P1 | 2 adults, 2 nights each:<br>RV-04, arrive Thu June 10, 2027 (one off-peak night, one peak)<br>T-01, arrive Tue Sept 14<br>C-1, arrive Mon July 12 (peak) | 1. Choose RV-04 and open the booking summary.<br>2. Continue to payment and read the deposit. Do not pay.<br>3. Do the same for T-01.<br>4. Do the same for C-1. | 1. Nights \$62.00 and \$84.00, together \$146.00. State tax \$6.13. Tourism tax \$2.19. Total \$154.32.<br>2. Deposit \$65.53 (first night plus tax).<br>3. Nights \$68.00, state tax \$2.86, tourism tax \$1.02, total \$71.88. Deposit \$35.94.<br>4. Nights \$312.00, state tax \$13.10, tourism tax \$4.68, total … | Chrome / Windows | 12 | Dec 2026 |
| TC-031 | Pricing | Weekly rate and long-stay tax | P2 | RV-04, arrive Tue Sept 14, 2027, 2 adults | 1. Choose 7 nights (leave Sept 21). Open the booking summary.<br>2. Change to 27 nights (leave Oct 11).<br>3. Change to 28 nights (leave Oct 12). Do not go on to guest details. | 1. Six nights charged, \$372.00. State tax \$15.62. Tourism tax \$5.58. Total \$393.20.<br>2. 24 nights charged, \$1,488.00. State tax \$62.50. Tourism tax \$22.32. Total \$1,572.82.<br>3. 24 nights charged, \$1,488.00. No tax. Total \$1,488.00. | Chrome / Windows | 10 | Dec 2026 |
| TC-032 | Pricing | Discount code with add-ons | P2 | RV-04, arrive Tue June 1, 2027, 2 nights, 2 adults. Codes SPRING25 (expired) and SAVE10 | 1. Open the booking summary. Enter SPRING25 and apply.<br>2. Enter SAVE10 and apply.<br>3. Add 2 bundles of firewood, 1 pet and 1 extra vehicle.<br>4. Read the taxes and the total. | 1. The code is refused. Price does not change.<br>2. Discount line shows \$12.40 off the \$124.00 nightly charges.<br>3. Firewood \$16.00, pet \$10.00, extra vehicle \$12.00. The discount stays at \$12.40.<br>4. State tax \$6.28. Tourism tax \$2.24. Total \$158.12. (Tax is on \$149.60, the amount after the … | Firefox / Windows | 10 | Dec 2026 |
| TC-118 | Pricing | Full payment when arrival is within 7 days | P2 | RV-04, arrive Wed Sept 15, 2027, 2 nights, 2 adults. Staging clock: Sept 12, 2027, as left by TC-112 | 1. Choose RV-04 and go to payment.<br>2. Read the amount asked for. Do not pay. | 1. Payment page opens.<br>2. \$131.07, the whole stay, not \$65.53. | Chrome / Windows | 4 | Dec 2026 |
| TC-041 | Checkout | Book an RV site on an iPhone, Visa | P1 | guest1. RV-05, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Vehicle: Ford F-150, plate TEST41. Test Visa | 1. Sign in as guest1. Go to the home page and tap Book.<br>2. Open the date picker. Tap Sept 14, then Sept 16.<br>3. Enter 2 adults, RV. Search. Choose RV-05.<br>4. Fill in guest details and the vehicle. Continue.<br>5. Pay the deposit with the test Visa.<br>6. Write the booking number on the run … | 1. Booking page opens and fits the screen.<br>2. The picker closes by itself. Nothing covers Continue.<br>3. RV-05 is offered and can be chosen.<br>4. Payment page opens.<br>5. \$65.53 is asked for. Payment is approved and the confirmation page opens.<br>6. Booking number noted. | Safari / iPhone | 12 | Dec 2026 |
| TC-043 | Checkout | Book a tent site on an Android phone, Mastercard | P1 | guest2. T-03, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Test Mastercard. Run after TC-051 | 1. Sign in as guest2. Search for a tent site and choose T-03.<br>2. On guest details, leave everything empty. Tap Continue.<br>3. Fill in the details. Continue to payment.<br>4. Tap in the card number box so the keyboard opens. Type the card. With the keyboard still open, scroll to Pay.<br>5. Tap … | 1. T-03 is offered.<br>2. Every required field is marked. The page does not move on.<br>3. Payment page opens. Deposit is \$35.94.<br>4. The page scrolls and the whole Pay button can be seen and tapped.<br>5. Payment is approved. Confirmation page opens. | Chrome / Samsung phone | 13 | Dec 2026 |
| TC-046 | Checkout | Confirmation page and email agree | P1 | Booking from TC-041. guest1 test inbox | 1. Read the confirmation page.<br>2. Open the guest1 inbox and find the confirmation email.<br>3. Compare the email with the page, line by line. | 1. Booking number, RV-05, arrive Tue Sept 14, leave Thu Sept 16, paid \$65.53, balance due \$65.54.<br>2. Email arrived within 5 minutes of paying.<br>3. Number, site, both dates and both amounts are the same, at the top of the email and in the body. | Safari / iPhone | 6 | Dec 2026 |
| TC-048 | Checkout | Gift card, part payment, on a tablet | P2 | RV-08, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Email: guest2 inbox. Gift card GC-TEST-50 (good for one run a day). Test Visa.<br>For step 4: RV-03, arrive Tue Oct 12, 1 night | 1. Choose RV-08 and continue to payment, signed out.<br>2. Tap in the gift card box and type GC-TEST-50. Apply.<br>3. Pay the rest with the test Visa.<br>4. Start a second booking, RV-03. At payment, enter the same gift card. Do not pay. | 1. Deposit is \$65.53.<br>2. The box takes typing. \$50.00 comes off.<br>3. Card is charged \$15.53. Confirmation page opens.<br>4. The card has no money left and nothing comes off. | Safari / iPad | 12 | Dec 2026 |
| TC-106 | Checkout | Card declined, then a second card | P1 | guest1. C-2, arrive Tue Sept 14, 2027, 3 nights, 2 adults. Test Visa, declined. Then test Discover. Processor console | 1. Sign in as guest1. Choose C-2 and go to payment.<br>2. Pay with the declined Visa.<br>3. In Edge, search for a cabin for the same dates.<br>4. Back in Chrome, pay with the test Discover.<br>5. Open the processor console. Write the booking number on the run plan. | 1. Total \$374.18. Deposit \$187.09.<br>2. A message says the card was declined. The payment page stays open. No blank page.<br>3. C-2 is not offered. It is still on hold.<br>4. Approved. Confirmation page opens.<br>5. One payment of \$187.09, on the Discover. Nothing charged to the declined Visa. | Chrome / Windows | 13 | Dec 2026 |
| TC-107 | Checkout | Apple Pay | P1 | guest1. RV-06, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Processor console | 1. Signed in as guest1, choose RV-06 and go to payment.<br>2. Tap Apple Pay and approve.<br>3. Look in the processor console. Write the booking number on the run plan. | 1. The Apple Pay button shows.<br>2. \$65.53 is asked for. Confirmation page opens.<br>3. One payment of \$65.53. | Safari / iPhone | 8 | Dec 2026 |
| TC-108 | Checkout | Google Pay | P2 | guest2. RV-07, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Processor console | 1. Signed in as guest2, choose RV-07 and go to payment.<br>2. Tap Google Pay and approve.<br>3. Look in the processor console. | 1. The Google Pay button shows.<br>2. \$65.53 is asked for. Confirmation page opens.<br>3. One payment of \$65.53. | Chrome / Samsung phone | 7 | Dec 2026 |
| TC-109 | Checkout | Two guests want the same cabin | P1 | C-3, arrive Tue Oct 5, 2027, 3 nights, 2 adults. First guest: guest1 in Chrome. Second guest: signed out in Edge. Test Visa | 1. In both browsers, search for a cabin so that both lists show C-3.<br>2. In Chrome, choose C-3 and go to guest details. Stop there.<br>3. In Edge, choose C-3 from the list already on screen.<br>4. In Edge, search again.<br>5. In Chrome, pay the deposit with the test Visa.<br>6. In Edge, search … | 1. C-3 shows in both.<br>2. Guest details opens. The 15-minute hold has started.<br>3. Edge is refused. It cannot reach guest details for C-3.<br>4. C-1, C-2 and C-4 are offered. C-3 is not.<br>5. \$187.09 is approved. Confirmation page opens.<br>6. C-3 is still not offered. | Chrome / Windows and Edge | 10 | Dec 2026 |
| TC-110 | Checkout | Group booking, three kinds of unit | P2 | RV-12, T-04 and C-4, arrive Tue Sept 21, 2027, 3 nights. Email: guest2 inbox. Test Mastercard | 1. Start a group booking. Add the three units.<br>2. Read the price of each unit, then the totals.<br>3. Pay the deposit. Read the confirmation page. | 1. All three can be added.<br>2. RV-12 \$186.00, T-04 \$102.00, C-4 \$354.00. State tax \$26.96, tourism tax \$9.63, total \$678.59.<br>3. One payment of \$288.56: \$65.53 + \$35.94 + \$187.09. One booking lists all three units. | Chrome / Windows | 10 | Dec 2026 |
| TC-115 | Checkout | Hold ends after 15 minutes | P2 | T-06, arrive Tue Oct 5, 2027, 1 night, 2 adults. Check that Bradley has finished his bookings | 1. In Chrome, choose T-06 and go to guest details. Stop.<br>2. In Edge, search for a tent site for that night.<br>3. Set the staging clock forward 16 minutes. In Edge, search again and choose T-06.<br>4. In Chrome, click Continue. | 1. Guest details opens.<br>2. T-06 is not offered.<br>3. T-06 is offered, and guest details opens.<br>4. Chrome cannot go on to pay for T-06. | Chrome / Windows and Edge | 5 | Dec 2026 |
| TC-116 | Checkout | Card declined on an iPhone, then a second card | P2 | guest1. RV-11, arrive Tue Sept 21, 2027, 2 nights, 2 adults. Test Visa, declined. Then test Mastercard. Processor console | 1. Signed in as guest1, choose RV-11 and go to payment.<br>2. Pay with the declined Visa.<br>3. Pay with the test Mastercard.<br>4. Look in the processor console. | 1. Deposit is \$65.53.<br>2. A message says the card was declined. The payment page stays open. No blank page.<br>3. Approved. Confirmation page opens.<br>4. One payment of \$65.53, on the Mastercard. Nothing on the declined Visa. | Safari / iPhone | 8 | Dec 2026 |
| TC-051 | Guest account | Password reset and sign-in | P1 | guest2 and test inbox. Start when Alice has set the staging clock | 1. Click Forgot Password and enter the guest2 email.<br>2. Open the email and click the link.<br>3. Set a new password and write it on the run plan.<br>4. Sign in with it. Open My Bookings.<br>5. Click the link in the email a second time. | 1. Message says an email is on its way. It arrives.<br>2. The new password page opens. It does not say "expired".<br>3. Password is accepted.<br>4. Bookings list opens.<br>5. The link is refused (it works once only). | Edge / Windows | 10 | Dec 2026 |
| TC-053 | Guest account | Cancel 14 days or more before arrival | P1 | guest1. C-3 booking from TC-109 (arrives Oct 5, 2027). Card processor test console | 1. Sign in as guest1. Open the C-3 booking in My Bookings.<br>2. Cancel and confirm.<br>3. Open the processor console.<br>4. Search again for a cabin, arrive Oct 5, 3 nights. | 1. Booking shows \$187.09 paid.<br>2. Status shows Cancelled. Page says \$172.09 comes back and \$15.00 is kept.<br>3. One refund of \$172.09 to the test Visa used in TC-109.<br>4. C-3 is offered again. | Chrome / Windows | 8 | Dec 2026 |
| TC-054 | Guest account | Change dates to a dearer season | P1 | guest2. T-03 booking from TC-043 | 1. Sign in as guest2 and open the booking.<br>2. Change the dates to arrive Tue July 13, 2027, 2 nights. Read the new price before confirming.<br>3. Confirm. | 1. Sept 14 to 16, total \$71.88, paid \$35.94.<br>2. Nights \$88.00 at the peak rate. New total \$93.02 with tax.<br>3. New dates show. Paid \$35.94, balance due \$57.08. | Chrome / Windows | 8 | Dec 2026 |
| TC-111 | Guest account | Find a booking and pay the balance online | P1 | RV-05 booking from TC-041 (number from Alice). guest1. Test Visa. desk1 on the computer | 1. Signed out, open Find My Booking. Enter the number and the last name on the booking.<br>2. Sign in as guest1 and open the booking in My Bookings.<br>3. Pay the balance with the test Visa. Reload the page.<br>4. Open the guest1 inbox.<br>5. On the computer, sign in as desk1 and open the booking. … | 1. The RV-05 booking opens.<br>2. Balance due is \$65.54.<br>3. Payment is approved. After the reload the balance is \$0.00 and there is nothing left to pay.<br>4. A receipt for \$65.54 has come.<br>5. Staff also see a balance of \$0.00. The console shows one payment of \$65.54. | Samsung Internet / Samsung phone | 11 | Dec 2026 |
| TC-112 | Guest account | Cancel less than 14 days before arrival | P2 | guest1. C-2 booking from TC-106 and RV-06 booking from TC-107. Staging clock: Sat Sept 4, 2027, 9:00 a.m., then Sun Sept 12, 9:00 a.m. Processor console | 1. Set the clock to Sept 4 (10 days before). Sign in as guest1 and open the C-2 booking in My Bookings. Cancel and confirm.<br>2. Set the clock to Sept 12 (2 days before). Cancel the RV-06 booking the same way.<br>3. Look in the processor console. | 1. \$124.73 is kept (first night with its tax). \$62.36 comes back.<br>2. Page says nothing comes back. Status shows Cancelled.<br>3. One refund of \$62.36 to the test Discover. No refund for RV-06. | Chrome / Windows | 8 | Dec 2026 |
| TC-113 | Guest account | Arrival text message | P2 | RV-05 booking from TC-041 (guest1 has agreed to texts). Staging clock: Mon Sept 13, 2027, 2:55 p.m., then 3:01 p.m. | 1. Set the clock to 2:55 p.m. Wait one minute and look at the Samsung phone.<br>2. Set the clock to 3:01 p.m. Look at the phone again.<br>3. Read the text. | 1. No text yet.<br>2. The text arrives.<br>3. It is for RV-05, September 14, check-in 3:00 p.m. There is no text for RV-06 or C-2, which are cancelled. | Edge / Windows, text on Samsung phone | 6 | Dec 2026 |
| TC-060 | Park staff | Staff sign-in and roles | P1 | manager1, then desk1. Booking for RV-01 made in TC-104 | 1. Sign in at the staff address as manager1. Open Rates, then Reports. Open the RV-01 booking.<br>2. Sign out. Sign in as desk1. Open Bookings, then Arrivals.<br>3. Still as desk1, look for Rates. Open the RV-01 booking and look for a refund. | 1. All open. A refund can be chosen on the booking (do not make one).<br>2. Both open.<br>3. desk1 cannot open Rates and cannot make a refund. | Edge / Windows | 7 | Dec 2026 |
| TC-061 | Park staff | Arrivals list | P1 | manager1, then desk1. Staging clock: Tue Sept 14, 2027, 8:00 a.m. Run last | 1. Set the staging clock. Sign in as manager1 and open Arrivals.<br>2. Read each line.<br>3. Sign in as desk1 and open Arrivals.<br>4. Put the staging clock back to today's date and time. | 1. The list is not empty.<br>2. RV-05, balance \$0.00, Ford F-150, TEST41.<br>RV-07, balance \$65.54.<br>RV-08, balance \$65.54.<br>RV-10, balance \$141.64, RAM 1500, TEST63.<br>RV-06 and C-2 are not listed (cancelled in TC-112).<br>3. Same list.<br>4. Clock shows today. | Edge / Windows | 7 | Dec 2026 |
| TC-062 | Park staff | Block a site | P2 | manager1. RV-09, night of Wed Sept 15, 2027 only | 1. Block the site for that night.<br>2. As a guest, search for an RV site, arrive Tue Sept 14, 2 nights.<br>3. Open Availability for RV-09, September 2027.<br>4. Unblock. Repeat the search. | 1. Block is saved.<br>2. RV-09 is not offered: one of the two nights is blocked.<br>3. The 15th is grey. The 14th is open.<br>4. RV-09 is offered. | Edge / Windows | 8 | Dec 2026 |
| TC-063 | Park staff | Phone booking with a pet | P1 | desk1. RV-10, arrive Tue Sept 14, 2027, 2 nights, 2 adults. Caller: Test Caller. Vehicle: RAM 1500, plate TEST63. Pay on arrival | 1. Open New Booking. Enter the caller, stay and vehicle.<br>2. Add a pet. Read the total.<br>3. Save.<br>4. Open the staff calendar at September 14. | 1. RV-10 can be chosen.<br>2. Nights \$124.00, pet \$10.00, state tax \$5.63, tourism tax \$2.01, total \$141.64.<br>3. Saves and gives a booking number. Balance due \$141.64.<br>4. The booking is on RV-10 for the nights of the 14th and 15th. | Edge / Windows | 10 | Dec 2026 |
| TC-064 | Park staff | Daily payments report against the card processor | P1 | manager1. Processor console. Payments list on the run plan. Run after every payment and refund, before the clock moves to Jan 16 | 1. Open Reports, Daily Payments, for January 15, 2027.<br>2. Tick off each line against the payments list on the run plan.<br>3. Find the TC-053 refund.<br>4. Compare the net card total with the processor console. | 1. Report opens.<br>2. Every payment made today is there once, at the right amount. The \$50.00 gift card shows as a gift card.<br>3. \$172.09 shows as a refund and is taken off the total.<br>4. The two totals are the same, to the cent (\$935.31 if every payment case was run). | Edge / Windows | 8 | Dec 2026 |
| TC-066 | Park staff | Edit a rate | P1 | manager1. Tent, peak. T-03 booking from TC-054 | 1. Change the tent peak rate from \$44 to \$45 and save. Leave the page and open it again.<br>2. As a guest, search for a tent site, arrive Tue July 13, 2027, 1 night.<br>3. Open the T-03 booking.<br>4. Change the rate back to \$44 and save. Repeat the search. | 1. Rate still shows \$45.00.<br>2. Guest sees \$45.00.<br>3. Total is still \$93.02. Bookings already made do not change.<br>4. Guest sees \$44.00. | Edge / Windows | 9 | Dec 2026 |
| TC-068 | Park staff | Accounting and bookings exports | P2 | manager1. Staging clock: Sat Jan 16, 2027, 9:00 a.m. Run after TC-064 | 1. Set the staging clock. Run the Accounting Export for yesterday and open the file.<br>2. Compare the payments with the TC-064 report.<br>3. Run Export Bookings for this month and open the file.<br>4. Read the RV-05 row across. | 1. Charges, state sales tax, tourism tax and payments each have their own column. None is missing or empty.<br>2. Payments agree with the report.<br>3. One row per booking.<br>4. Each value sits under the right heading: RV-05, Sept 14, Sept 16. | Edge / Windows | 10 | Dec 2026 |
| TC-114 | Connections | ParkFinder feed, both ways | P1 | ParkFinder test listing. RV-02, arrive Tue Sept 21, 2027, 2 nights. Name: Test Finder. RV-05 booking from TC-041 | 1. Part 1. On the ParkFinder test listing, book RV-02. Note the time.<br>2. Run other cases for 15 minutes.<br>3. Part 2. On our site, search for an RV site for the same stay.<br>4. On ParkFinder, look at RV-05 for the nights of Sept 14 and 15. | 1. ParkFinder confirms the booking.<br>2. At least 15 minutes have passed.<br>3. RV-02 is not offered here.<br>4. RV-05 is closed there. | Chrome / Windows | 10 | Dec 2026 |
| Total |   |   |   |   |   |   |   | 375 |   |

**Sheet: Run plan**

| Run plan, Monday, January 11, 2027 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1:00 to 4:30 p.m. Click a case number to go to its steps. Enter results in the test log as usual. |   |   |   |   |   |   |   |   |   |   |
| Ready by 1:00 p.m. (Matthew Russell) |   |   |   |   |   |   |   |   |   |   |
| ☐ | Old test bookings, holds and blocks cleared from the test park. GC-TEST-50 back to \$50.00. |   |   |   |   |   |   |   |   |   |
| ☐ | Test park opening date for 2027 nights set to Friday, January 15, 2027, 8:00 a.m. Mountain. |   |   |   |   |   |   |   |   |   |
| ☐ | iPhone, iPad, Samsung phone and MacBook charged, up to date, signed out of the drawer until 4:30. Test wallets working on both phones. |   |   |   |   |   |   |   |   |   |
| ☐ | Alice and Bradley can both open the staging clock, the card processor test console, the guest1, guest2 and park inboxes and the ParkFinder test listing. |   |   |   |   |   |   |   |   |   |
| ☐ | Alice and Bradley off the phones, 1:00 to 4:30. |   |   |   |   |   |   |   |   |   |
| Alice (moves the staging clock) |   |   |   |   |   |   |   |   |   |   |
| Start | End | Case | Part | Title | Priority | Browser | Min | Staging clock | Notes | Booking no. or password |
| 13:00 | 13:13 | TC-104 |   | Season opening at 8:00 a.m. Mountain | P1 | Chrome / Windows and Safari / iPhone | 13 | Jan 15, 7:55 a.m., then 8:01 | Run first. Tell Bradley when the clock is set. |   |
| 13:13 | 13:25 | TC-041 |   | Book an RV site on an iPhone, Visa | P1 | Safari / iPhone | 12 | Jan 15, running on | Needs the iPhone. Give Bradley the booking number. |   |
| 13:25 | 13:31 | TC-046 |   | Confirmation page and email agree | P1 | Safari / iPhone | 6 | Jan 15, running on | Straight after TC-041. |   |
| 13:31 | 13:36 | TC-114 | Part 1 | ParkFinder feed, both ways | P1 | Chrome / Windows | 5 | Jan 15, running on | Note the time. |   |
| 13:36 | 13:44 | TC-107 |   | Apple Pay | P1 | Safari / iPhone | 8 | Jan 15, running on | Needs the iPhone. |   |
| 13:44 | 13:52 | TC-116 |   | Card declined on an iPhone, then a second card | P2 | Safari / iPhone | 8 | Jan 15, running on | Needs the iPhone. |   |
| 13:52 | 13:57 | TC-114 | Part 2 | ParkFinder feed, both ways | P1 | Chrome / Windows | 5 | Jan 15, running on | At least 15 minutes after part 1. |   |
| 13:57 | 14:10 | TC-106 |   | Card declined, then a second card | P1 | Chrome / Windows | 13 | Jan 15, running on | Uses Chrome and Edge. |   |
| 14:10 | 14:20 | TC-109 |   | Two guests want the same cabin | P1 | Chrome / Windows and Edge | 10 | Jan 15, running on |   |   |
| 14:20 | 14:32 | TC-030 |   | Nightly rates, taxes and deposit for each unit type | P1 | Chrome / Windows | 12 | Jan 15, running on |   |   |
| 14:32 | 14:39 | TC-103 |   | Minimum stay | P1 | Chrome / Windows | 7 | Jan 15, running on |   |   |
| 14:39 | 14:50 | TC-020 |   | Search by dates, party size and unit type | P1 | Safari / MacBook | 11 | Jan 15, running on | Needs the MacBook. |   |
| 14:50 | 14:55 | TC-105 | Part 1 | Waitlist | P3 | Chrome / Windows | 5 | Jan 15, running on | After TC-109. |   |
| 14:55 | 15:03 | TC-053 |   | Cancel 14 days or more before arrival | P1 | Chrome / Windows | 8 | Jan 15, running on |   |   |
| 15:03 | 15:05 | TC-105 | Part 2 | Waitlist | P3 | Chrome / Windows | 2 | Jan 15, running on |   |   |
| 15:05 | 15:10 | TC-025 |   | Site map on a phone | P2 | Safari / iPhone | 5 | Jan 15, running on | Needs the iPhone. |   |
| 15:10 | 15:18 | TC-062 |   | Block a site | P2 | Edge / Windows | 8 | Jan 15, running on |   |   |
| 15:18 | 15:26 | TC-064 |   | Daily payments report against the card processor | P1 | Edge / Windows | 8 | Jan 15, running on | Bradley must have finished TC-048 and TC-110. |   |
| 15:26 | 15:31 | TC-115 |   | Hold ends after 15 minutes | P2 | Chrome / Windows and Edge | 5 | Forward 16 minutes | Start the clock cases by 3:30 whatever is left. Check with Bradley first. |   |
| 15:31 | 15:41 | TC-068 |   | Accounting and bookings exports | P2 | Edge / Windows | 10 | Jan 16, 9:00 a.m. |   |   |
| 15:41 | 15:49 | TC-112 |   | Cancel less than 14 days before arrival | P2 | Chrome / Windows | 8 | Sept 4, 9:00 a.m., then Sept 12, 9:00 a.m. |   |   |
| 15:49 | 15:53 | TC-118 |   | Full payment when arrival is within 7 days | P2 | Chrome / Windows | 4 | Sept 12, as left |   |   |
| 15:53 | 15:59 | TC-113 |   | Arrival text message | P2 | Edge / Windows, text on Samsung phone | 6 | Sept 13, 2:55 p.m., then 3:01 | Needs the Samsung phone. |   |
| 15:59 | 16:06 | TC-061 |   | Arrivals list | P1 | Edge / Windows | 7 | Sept 14, 8:00 a.m., then back to today |   |   |
| Total |   |   |   |   |   |   | 186 |   | Then 20 minutes or more each for running failed cases again. |   |
| Bradley (does not touch the staging clock) |   |   |   |   |   |   |   |   |   |   |
| Start | End | Case | Part | Title | Priority | Browser | Min | Staging clock | Notes | Booking no. or password |
| 13:00 | 13:10 | TC-051 |   | Password reset and sign-in | P1 | Edge / Windows | 10 | Jan 15, set by Alice | Start when Alice says the clock is set. |   |
| 13:10 | 13:17 | TC-060 |   | Staff sign-in and roles | P1 | Edge / Windows | 7 | Jan 15, running on | Alice's RV-01 booking should be there by now. |   |
| 13:17 | 13:30 | TC-043 |   | Book a tent site on an Android phone, Mastercard | P1 | Chrome / Samsung phone | 13 | Jan 15, running on | Needs the Samsung phone. |   |
| 13:30 | 13:37 | TC-108 |   | Google Pay | P2 | Chrome / Samsung phone | 7 | Jan 15, running on | Needs the Samsung phone. |   |
| 13:37 | 13:48 | TC-111 |   | Find a booking and pay the balance online | P1 | Samsung Internet / Samsung phone | 11 | Jan 15, running on | Needs the Samsung phone and the booking number from Alice. |   |
| 13:48 | 13:56 | TC-054 |   | Change dates to a dearer season | P1 | Chrome / Windows | 8 | Jan 15, running on | After TC-043. |   |
| 13:56 | 14:05 | TC-066 |   | Edit a rate | P1 | Edge / Windows | 9 | Jan 15, running on | After TC-054. |   |
| 14:05 | 14:15 | TC-063 |   | Phone booking with a pet | P1 | Edge / Windows | 10 | Jan 15, running on |   |   |
| 14:15 | 14:22 | TC-024 |   | Availability calendar | P1 | Edge / Windows | 7 | Jan 15, running on |   |   |
| 14:22 | 14:32 | TC-110 |   | Group booking, three kinds of unit | P2 | Chrome / Windows | 10 | Jan 15, running on |   |   |
| 14:32 | 14:44 | TC-048 |   | Gift card, part payment, on a tablet | P2 | Safari / iPad | 12 | Jan 15, running on | Needs the iPad. Tell Alice when done: it is the last payment. |   |
| 14:44 | 14:54 | TC-032 |   | Discount code with add-ons | P2 | Firefox / Windows | 10 | Jan 15, running on |   |   |
| 14:54 | 15:04 | TC-031 |   | Weekly rate and long-stay tax | P2 | Chrome / Windows | 10 | Jan 15, running on |   |   |
| 15:04 | 15:14 | TC-101 |   | Book with the keyboard only | P2 | Chrome / Windows | 10 | Jan 15, running on |   |   |
| 15:14 | 15:19 | TC-117 |   | First and last nights of the season | P2 | Chrome / Windows | 5 | Jan 15, running on |   |   |
| 15:19 | 15:28 | TC-026 |   | Filter by RV length and amperage; sort by price | P2 | Chrome / Windows | 9 | Jan 15, running on | Tell Alice when done. After this she moves the clock. |   |
| 15:28 | 15:41 | TC-001 |   | Home page, menus, footer and secure address | P2 | Firefox / Windows | 13 | Any |   |   |
| 15:41 | 15:51 | TC-005 |   | Information pages, and editing them | P3 | Chrome / Windows | 10 | Any |   |   |
| 15:51 | 15:58 | TC-010 |   | Contact form | P3 | Chrome / Windows | 7 | Any |   |   |
| 15:58 | 16:04 | TC-006 |   | Photo gallery on a tablet | P3 | Safari / iPad | 6 | Any | Needs the iPad. |   |
| 16:04 | 16:09 | TC-102 |   | Consent banner and visit statistics | P3 | Chrome / Windows | 5 | Any |   |   |
| Total |   |   |   |   |   |   | 189 |   | Then 20 minutes or more each for running failed cases again. |   |
| If it runs late |   |   |   |   |   |   |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Test park setup**

| Test park setup (TESTPK) |   |   |
|---|---|---|
| Settings on staging, checked December 1, 2026. The shaded lines are new in version 4.0. |   |   |
| Kind | Item | Setting |
| Season | Open nights, 2027 | May 1 to October 15 |
| Season | Peak nights | June 11 to September 6. All other open nights are off-peak |
| Season | Opening date for 2027 nights | Friday, January 15, 2027, 8:00 a.m. Mountain. Matthew Russell to set before January 11 |
| Rate | RV, full hookup | Off-peak \$62.00, peak \$84.00 per night |
| Rate | Tent | Off-peak \$34.00, peak \$44.00 per night |
| Rate | Cabin | Off-peak \$118.00, peak \$156.00 per night |
| Rate | Weekly | Every 7th night free |
| Minimum stay | Holiday weekends, all units | 3 nights for any stay that includes the Saturday of Memorial Day (May 29), July 4 (July 3) or Labor Day (September 4) weekend |
| Minimum stay | Cabins, peak | 2 nights |
| Minimum stay | All other | 1 night |
| Tax | State sales tax | 4.2% |
| Tax | Tourism tax | 1.5% |
| Tax | Long stay | No tax at 28 nights or more |
| Add-on | Firewood | \$8.00 per bundle |
| Add-on | Pet fee | \$10.00 per stay |
| Add-on | Extra vehicle | \$6.00 per night |
| Discount | SAVE10 | 10% off nightly charges. May 1 to October 15, 2027 stays |
| Discount | SPRING25 | 15% off nightly charges. Expired June 1, 2025 |
| Deposit | RV and tent | First night plus tax |
| Deposit | Cabin | 50% of total with tax |
| Cancellation | Fee, 14 or more days out | \$15.00 |
| Check-in | All units | 3:00 p.m. Mountain |
| Site | RV-01 to RV-04 | 30 ft maximum, 30 amp |
| Site | RV-05 to RV-08 | 40 ft maximum, 50 amp |
| Site | RV-09 to RV-12 | 60 ft maximum, 50 amp |
| Site | T-01 to T-06 | Tent |
| Site | C-1 to C-4 | Cabin, sleeps 4 |
| Card | Test Visa, approved | 4111 1111 1111 1111, any future date, any code |
| Card | Test Mastercard, approved | 5555 5555 5555 4444 |
| Card | Test Discover, approved | 6011 1111 1111 1117 |
| Card | Test Visa, declined | 4000 0000 0000 0002 |
| Card | Test American Express | Not set up. Matthew Russell to ask the card processor for one. Once it is here, use it as the second card in TC-116 in place of the Mastercard |
| Card | Apple Pay, Google Pay | Test wallets are set up on the iPhone and the Samsung phone |
| Gift card | GC-TEST-50 | \$50.00, topped back up every night |
| Account | guest1, guest2 | Guest accounts with test inboxes. guest1 has agreed to texts; they go to the Samsung phone |
| Account | manager1 | Manager role |
| Account | desk1 | Front desk role |
| Tool | Staging date and time | Can be set forward or back under Admin, Test Tools. Affects the test park only |
| Tool | ParkFinder test listing | Connected to TESTPK since May 2026. Test bookings can be made from either side |
| Tool | Card processor test console | Lists every test payment and refund with its amount |

**Sheet: Functions**

| Functions against the cases that test them |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yes: a case checks what the function is there to do. Part: a case touches it but leaves out something that matters. No: no case. |   |   |   |   |   |   |   |   |   |
| No. | Group | Function | Importance | Cases now | Tested now | What is missing now | Cases after | Tested after | What is still not tested |
| F01 | Public pages | Home page and menus | Medium | TC-001, TC-002, TC-003, TC-004, TC-011 | Yes |   | TC-001 | Yes |   |
| F02 | Public pages | Information pages | Low | TC-005, TC-008, TC-009 | Yes |   | TC-005 | Yes |   |
| F03 | Public pages | Photo gallery | Low | TC-006, TC-007 | Yes |   | TC-006 | Yes |   |
| F04 | Public pages | Contact form | Low | TC-010 | Part | The sender's copy is not checked. | TC-010 | Yes |   |
| F05 | Public pages | Secure address | Medium | TC-014 | Yes |   | TC-001 | Yes |   |
| F06 | Public pages | Keyboard and screen reader use | Medium | None | No | No case. | TC-101 | Part | A full check against WCAG 2.1 level AA. That needs a specialist audit. |
| F07 | Public pages | Visit statistics tag and consent banner | Low | None | No | No case. | TC-102 | Yes |   |
| F10 | Search | Search by dates, party size and unit type | High | TC-020, TC-021, TC-022, TC-023, TC-028 | Part | Only checks that a list shows, not that taken sites are left off. | TC-020, TC-041, TC-062, TC-109 | Yes |   |
| F11 | Search | Availability calendar | High | TC-024 | Yes |   | TC-024, TC-062 | Yes |   |
| F12 | Search | Site map | Medium | TC-025 | Part | Computer only, never on a phone. | TC-025 | Yes |   |
| F13 | Search | Amperage and RV length filter | Medium | TC-026 | Part | RV length, added in August, is not checked. | TC-026 | Yes |   |
| F14 | Search | Minimum stay | High | None | No | No case. | TC-103 | Yes |   |
| F15 | Search | Season opening | High | None | No | No case. | TC-104, TC-117 | Yes | How the page holds up when many guests arrive at once. Two testers cannot show that. |
| F16 | Search | Waitlist | Low | None | No | No case. | TC-105 | Yes |   |
| F20 | Pricing | Nightly rates | High | TC-027, TC-030 | Part | Checks that a rate shows, not the amount. No stay across two seasons. | TC-030, TC-026, TC-066 | Yes |   |
| F21 | Pricing | Weekly rate | Medium | TC-031 | Yes |   | TC-031 | Yes |   |
| F22 | Pricing | Discount codes | Medium | TC-032 | Part | Does not check the tax after the discount or an expired code. | TC-032 | Yes |   |
| F23 | Pricing | Taxes | High | TC-033 | Part | Checks that tax lines show, not the amounts. No long stay. | TC-030, TC-031, TC-032 | Yes |   |
| F24 | Pricing | Add-ons | Medium | TC-034, TC-063 | Part | Firewood only. The pet amount and extra vehicle are not checked. | TC-032, TC-063 | Yes |   |
| F25 | Pricing | Deposit | High | TC-035 | Part | RV only. No tent, no cabin, no arrival within 7 days. | TC-030, TC-118, TC-106, TC-110 | Yes |   |
| F30 | Checkout | Hold on a site | High | None | No | No case. | TC-109, TC-115, TC-106 | Yes |   |
| F31 | Checkout | Guest details form | Medium | TC-040 | Yes |   | TC-043, TC-041 | Yes |   |
| F32 | Checkout | Card payment, approved | High | TC-041, TC-042, TC-043, TC-044 | Part | Four cases on one path, all in Chrome on Windows. No phone, no American Express. | TC-041, TC-043, TC-106, TC-116 | Part | American Express. The test park has no test card for it. |
| F33 | Checkout | Card payment, declined | High | None | No | No case. | TC-106, TC-116 | Yes |   |
| F34 | Checkout | Apple Pay and Google Pay | High | None | No | No case. | TC-107, TC-108 | Yes |   |
| F35 | Checkout | Gift cards | Medium | TC-048 | Part | Computer only. The balance left on the card is not checked. | TC-048 | Yes |   |
| F36 | Checkout | Confirmation page | High | TC-046 | Yes |   | TC-046 | Yes |   |
| F37 | Checkout | Confirmation email | High | TC-047 | Part | Checks that the email arrives. Nobody reads it. | TC-046 | Yes |   |
| F38 | Checkout | Group booking | Medium | None | No | No case. | TC-110 | Yes | More than three units in one group. |
| F40 | Guest account | Sign-in and password reset | High | TC-050, TC-051 | Part | Does not check that a used link is refused. | TC-051 | Part | That a link stops working after 60 minutes. |
| F41 | Guest account | Find a booking without an account | Medium | TC-052 | Yes |   | TC-111 | Yes |   |
| F42 | Guest account | Change dates | High | TC-054 | Part | Checks the dates, not the new price. | TC-054 | Part | Money back to the card when the new dates are cheaper. |
| F43 | Guest account | Cancel and refund | High | TC-053 | Part | Checks that it says Cancelled. The refund is not checked. | TC-053, TC-112 | Yes |   |
| F44 | Guest account | Pay balance online | High | None | No | No case. | TC-111 | Yes |   |
| F45 | Guest account | Arrival text message | Medium | None | No | No case. | TC-113 | Yes |   |
| F50 | Park staff | Staff sign-in and roles | High | TC-060 | Part | Manager only. Front desk limits are not checked. | TC-060 | Yes |   |
| F51 | Park staff | Arrivals list | High | TC-061 | Part | Balance and vehicle are not checked. | TC-061 | Yes |   |
| F52 | Park staff | Block a site | Medium | TC-062 | Yes |   | TC-062, TC-105 | Yes |   |
| F53 | Park staff | Phone booking | High | TC-063 | Part | The amount is not checked. Card is not used. | TC-063, TC-104 | Yes |   |
| F54 | Park staff | Edit rates | High | TC-066 | Yes |   | TC-066, TC-060 | Yes |   |
| F55 | Park staff | Daily payments report | High | TC-064 | Part | Checks that the report opens, not the figures. | TC-064 | Yes |   |
| F56 | Park staff | Export bookings to CSV | Low | TC-065 | Yes |   | TC-068 | Yes |   |
| F57 | Park staff | Accounting export | Medium | TC-068 | Yes |   | TC-068 | Yes |   |
| F58 | Park staff | Edit page text and pictures | Low | TC-067 | Yes |   | TC-005 | Yes |   |
| F60 | Connections | ParkFinder listing feed | High | None | No | No case. | TC-114 | Yes |   |
| TC-012 (Facebook tab) and TC-045 (mailed check) test nothing on this list. Both were taken off the site early in 2026. |   |   |   |   |   |   |   |   |   |

**Sheet: Faults**

| Faults that reached a park in 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the ticket export, all parks. Reports of a fault already on file are shown against the first ticket, not counted again. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Park | Severity | Release | What went wrong | Function | Why testing missed it | Nearest case that month | In more detail | Case that looks for it now | What that case does | Also reported by |
| BX-4128 | 2026-02-12 | HCR | 2 | R26.2 | Confirmation emails show arrival one day early. Confirmation page is right | F37 Confirmation email | Checked too little | TC-047, passed | The case only asks whether the email arrived. Nobody compared the date in it with the booking. | TC-046 | Compares both dates in the email with the confirmation page. | WHT (BX-4130) |
| BX-4141 | 2026-03-13 | BFK | 2 | R26.3 | Group of 4: all units charged at the first unit's rate. Cabins billed at the tent price | F38 Group booking | No test | None | Group booking was new in this release and went out with no case. | TC-110 | Books an RV site, a tent and a cabin together and checks each price. |   |
| BX-4142 | 2026-03-18 | SLP | 2 | R26.3 | With a discount code, tax is worked out on the price before the discount | F22 Discount codes | Checked too little | TC-032, passed<br>TC-033, passed | One case checks the discount and another checks that tax lines show. Neither works out the tax after a discount. | TC-032 | Gives the exact tax and total after the discount. |   |
| BX-4153 | 2026-04-18 | SLP | 1 | R26.4 | ParkFinder booking did not close the site here. Two families arrived for RV-22 | F60 ParkFinder listing feed | No test | None | ParkFinder was new and had no case. The test listing was not connected until May, a month after go-live. | TC-114 | Books on ParkFinder and checks the site closes here, then the reverse. | CLB (BX-4155) |
| BX-4154 | 2026-04-20 | WHT | 3 | R26.4 | iPhone: tapping a pin on the site map does nothing. Works on a computer | F12 Site map | Wrong device | TC-025, passed | The site map case passed on a Windows computer. The fault was on iPhones. | TC-025 | Taps two pins on the iPhone. |   |
| BX-4161 | 2026-05-13 | CLB | 2 | R26.5 | No Apple Pay button on iPhone | F34 Apple Pay and Google Pay | No test | None | Apple Pay was new and had no case, and nothing is tested on an iPhone. | TC-107 | Pays with Apple Pay on the iPhone. TC-108 does the same for Google Pay. |   |
| BX-4165 | 2026-05-15 | SLP | 2 | R26.5 | Memorial Day weekend taking 1-night stays. Our minimum is 3 | F14 Minimum stay | No test | None | No case has ever checked minimum stays, though this release moved every park's rules to a new table. | TC-103 | Tries one night on each holiday Saturday and expects a refusal. | SLP (BX-4168) |
| BX-4172 | 2026-05-19 | HCR | 2 | R26.5 | Cabin deposits coming in as one night, should be 50%. RV deposits fine | F25 Deposit | Checked too little | TC-035, passed | The deposit case uses an RV site, where one night is right. Cabins follow a different rule. | TC-030 | Gives the exact deposit for an RV site, a tent and a cabin. |   |
| BX-4183 | 2026-06-10 | SLP | 1 | R26.6 | iPhone: date picker stays open on top of Continue, cannot go further. 3 callers this morning | F10 Search by dates, party size and unit type | Wrong device | TC-020, passed<br>TC-041, passed | The date picker worked on a Windows computer. It stuck on iPhones. | TC-041 | Makes a whole booking on the iPhone and checks that the picker closes. | HCR (BX-4184); BFK (BX-4185) |
| BX-4189 | 2026-06-13 | PNV | 3 | R26.6 | Arrival text came an hour early and gives check-in as 4 p.m., ours is 3 p.m. | F45 Arrival text message | No test | None | Arrival texts were new and had no case. | TC-113 | Checks that no text comes early, then its time and wording. |   |
| BX-4205 | 2026-07-16 | SLP | 1 | R26.7 | C-3 sold twice for the same nights, bookings 2 minutes apart, both paid on the website | F30 Hold on a site | No test | None | No case puts two guests on the same unit. This release moved the start of the hold. | TC-109 | Two guests try for cabin C-3 at the same moment. Only one can get it. |   |
| BX-4209 | 2026-07-23 | BFK | 2 | R26.7 | Cancellations more than 14 days out refunded in full, \$15 fee not kept | F43 Cancel and refund | Checked too little | TC-053, passed | The case ends when the page says Cancelled. Nobody checked the refund. | TC-053 | Gives the exact refund, less \$15.00, and checks it at the card processor. | WHT (BX-4211) |
| BX-4210 | 2026-07-27 | CLB | 3 | R26.7 | iPad: cannot type in the gift card box. Fine on a laptop | F35 Gift cards | Wrong device | TC-048, passed | The gift card case passed on a Windows computer. The fault was on iPads. | TC-048 | Types in and uses the gift card on the iPad. |   |
| BX-4219 | 2026-08-12 | SLP | 1 | R26.8 | Card declined, then a blank page. Guest tried three times with a second card and was charged twice | F33 Card payment, declined | No test | None | Every card case uses a card that works. A declined test card was there to use and no case used it. | TC-106 | Declines one card, pays with another, and checks for one charge only. TC-116 repeats it on an iPhone. | PNV (BX-4223) |
| BX-4224 | 2026-08-17 | HCR | 2 | R26.8 | Daily payments report leaves out refunds, does not agree to the processor | F55 Daily payments report | Checked too little | TC-064, passed | The case ends when the report opens. Nobody compared it with the card processor. | TC-064 | Ticks off every payment and the refund, and compares the total with the processor. |   |
| BX-4225 | 2026-08-21 | WHT | 3 | R26.8 | Entered 38 ft in the new length filter and was offered a 30 ft site | F13 Amperage and RV length filter | No test | TC-026, passed | The length filter was new. The filter case covers amperage only, and was not changed. | TC-026 | Tries 38, 40 and 41 ft and lists the sites that should show. |   |
| BX-4235 | 2026-09-17 | SLP | 2 | R26.9 | Guest moved an October stay up to this Saturday and kept the October price | F42 Change dates | Checked too little | TC-054, passed | The case moves a stay by one night at the same rate, and checks the dates but not the price. | TC-054 | Moves a stay from September into July and checks the new price. |   |
| BX-4243 | 2026-09-24 | PNV | 3 | R26.9 | 30-night stay charged tax | F23 Taxes | Checked too little | TC-033, passed | The tax case uses a two-night stay. Nothing checks the 28-night rule. | TC-031 | Compares 27 nights, taxed, with 28 nights, not taxed. |   |
| BX-4248 | 2026-10-14 | SLP | 2 | R26.10 | Password reset link says expired as soon as it is opened | F40 Sign-in and password reset | Test not run | TC-051, skipped | The case would have found it. It was skipped: one tester, out of time. | TC-051 | Uses the link in the email and signs in. Now a must-run case in the first 10 minutes. | HCR (BX-4250) |
| BX-4253 | 2026-10-15 | BFK | 2 | R26.10 | Phone booking will not save when a pet is added | F53 Phone booking | Test not run | TC-063, skipped | The case adds a pet and would have found it. It was skipped: one tester, out of time. | TC-063 | Saves a phone booking with a pet. Must run before sign-off. |   |
| BX-4256 | 2026-10-19 | HCR | 3 | R26.10 | Accounting export has no tax columns since the update | F57 Accounting export | Test not run | TC-068, skipped | The case looks for the tax columns and would have found it. It was skipped: one tester, out of time. | TC-068 | Checks each tax column is there and filled in. Must run when the release changes the export. |   |
| BX-4264 | 2026-11-11 | SLP | 1 | R26.11 | Paid balance online, card charged, balance still shows as due. Front desk asked for it again | F44 Pay balance online | No test | None | Paying the balance online was new and had no case. | TC-111 | Pays the balance, then checks it is \$0.00 for the guest and the front desk. |   |
| BX-4268 | 2026-11-13 | CLB | 2 | R26.11 | Android phone: Pay button is hidden behind the keyboard and the page will not scroll | F32 Card payment, approved | Wrong device | TC-041, passed<br>TC-043, passed | The card cases passed on a Windows computer, which has no on-screen keyboard. | TC-043 | Makes a booking on the Android phone with the keyboard open and scrolls to Pay. |   |
| BX-4271 | 2026-11-25 | WHT | 3 | R26.11 | Keyboard only: once in the calendar pop-up the Tab key never gets out | F06 Keyboard and screen reader use | No test | None | No case uses the site without a mouse. The calendar pop-up was redrawn in this release. | TC-101 | Goes into and out of the calendar pop-up with the keyboard. |   |
| Severity is as recorded. BX-4268 is recorded as 2, but a guest who cannot reach Pay cannot pay, which the procedure calls Severity 1. BX-4271 was still open at export; the fix is due in R27.1. |   |   |   |   |   |   |   |   |   |   |   |   |
| Five more reached parks because they were found in testing and released anyway, noted "Minor, go ahead. Fix next release" |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Park | Severity | Release | What went wrong | Function | Why it reached parks | Case that found it | In more detail | Case that looks for it now | What stops it next time | Fixed |
| BX-4124 | 2026-02-09 | All | 4 | R26.2 | Gallery captions overlap the new larger pictures | F03 Photo gallery | Known, released anyway | TC-006 | Testing did not miss it. The sign-off rule lets a release go with a failed case. | TC-006 | Section 8 of the procedure: each open minor fault gets a fix date and parks are told in the release notes. | 2026-03-10 |
| BX-4179 | 2026-06-08 | All | 4 | R26.6 | CSV export headings shifted one column from the data | F56 Export bookings to CSV | Known, released anyway | TC-065 | Testing did not miss it. The sign-off rule lets a release go with a failed case. | TC-068 | Section 8 of the procedure: each open minor fault gets a fix date and parks are told in the release notes. | 2026-07-14 |
| BX-4200 | 2026-07-13 | All | 4 | R26.7 | About page text cut off below the picture | F02 Information pages | Known, released anyway | TC-005 | Testing did not miss it. The sign-off rule lets a release go with a failed case. | TC-005 | Section 8 of the procedure: each open minor fault gets a fix date and parks are told in the release notes. | 2026-08-11 |
| BX-4216 | 2026-08-10 | All | 4 | R26.8 | Gallery previous arrow does nothing on the last picture | F03 Photo gallery | Known, released anyway | TC-007 | Testing did not miss it. The sign-off rule lets a release go with a failed case. | TC-006 | Section 8 of the procedure: each open minor fault gets a fix date and parks are told in the release notes. | 2026-09-15 |
| BX-4260 | 2026-11-09 | All | 4 | R26.11 | Instagram icon link is missing | F01 Home page and menus | Known, released anyway | TC-011 | Testing did not miss it. The sign-off rule lets a release go with a failed case. | TC-001 | Section 8 of the procedure: each open minor fault gets a fix date and parks are told in the release notes. | 2026-11-18 |

**Sheet: Faults caught**

| Faults that testing caught in 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The new set still looks for every one. Five minor ones were known and released anyway, so parks had those too (shaded). |   |   |   |   |   |   |   |   |
| Ticket | Opened | Found by | Release | What went wrong | Severity | Released with it open? | Fixed | Case that looks for it now |
| BX-4116 | 2026-01-12 | TC-003 | R26.1 | Privacy link in footer gives page not found | 4 | No | Jan 12, 2026 (before release) | TC-001 |
| BX-4124 | 2026-02-09 | TC-006 | R26.2 | Gallery captions overlap the new larger pictures | 4 | Yes | Mar 10, 2026 (sign-off note: minor, fix next release) | TC-006 |
| BX-4138 | 2026-03-09 | TC-002 | R26.3 | New Groups link in main menu opens a blank page | 3 | No | Mar 9, 2026 (before release) | TC-001 |
| BX-4140 | 2026-03-09 | TC-032 | R26.3 | Discount code box returns "Something went wrong" for every code | 2 | No | Mar 9, 2026 (before release) | TC-032 |
| BX-4152 | 2026-04-13 | TC-010 | R26.4 | Contact form message never arrives at the park inbox | 3 | No | Apr 13, 2026 (before release) | TC-010 |
| BX-4160 | 2026-05-11 | TC-041, TC-042, TC-043, TC-044 | R26.5 | Card payments fail at the last step, any unit, any card. A booking with a gift card on it goes through | 1 | No | May 11, 2026 (before release) | TC-041 |
| BX-4179 | 2026-06-08 | TC-065 | R26.6 | CSV export headings shifted one column from the data | 4 | Yes | Jul 14, 2026 (sign-off note: minor, fix next release) | TC-068 |
| BX-4200 | 2026-07-13 | TC-005 | R26.7 | About page text cut off below the picture | 4 | Yes | Aug 11, 2026 (sign-off note: minor, fix next release) | TC-005 |
| BX-4203 | 2026-07-13 | TC-024 | R26.7 | Calendar opens on last month | 3 | No | Jul 13, 2026 (before release) | TC-024 |
| BX-4216 | 2026-08-10 | TC-007 | R26.8 | Gallery previous arrow does nothing on the last picture | 4 | Yes | Sep 15, 2026 (sign-off note: minor, fix next release) | TC-006 |
| BX-4230 | 2026-09-14 | TC-061 | R26.9 | Arrivals list is empty for a manager sign-in | 2 | No | Sep 14, 2026 (before release) | TC-061 |
| BX-4231 | 2026-09-14 | TC-003 | R26.9 | Footer Directions link opens About | 4 | No | Sep 14, 2026 (before release) | TC-001 |
| BX-4260 | 2026-11-09 | TC-011 | R26.11 | Instagram icon link is missing | 4 | Yes | Nov 18, 2026 (sign-off note: minor, fix next release) | TC-001 |
| BX-4263 | 2026-11-09 | TC-066 | R26.11 | Rate change does not save | 2 | No | Nov 9, 2026 (before release) | TC-066 |

**Sheet: Old cases**

| What happened to each current case |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Version 3.2, 51 cases. None was kept exactly as it was: every case that stays now gives the exact result to expect, the device, or both. |   |   |   |   |   |   |   |   |   |
| Case ID | Area | Title | Priority was | Min was | Failed in 2026 (releases) | What I did | Now in | Why | Priority now |
| TC-001 | Public pages | Home page loads | P1 | 4 | 0 | Changed | TC-001 | Now takes in the menu, logo, footer, icon and https checks, done in open tabs in one pass. | P2 |
| TC-002 | Public pages | Main menu links | P2 | 7 | 1 | Merged | TC-001 | Same pages, one pass. | P2 |
| TC-003 | Public pages | Footer links | P2 | 6 | 2 | Merged | TC-001 | Same pages, one pass. Now says each link must open the page it names. | P2 |
| TC-004 | Public pages | Logo returns to home page | P3 | 3 | 0 | Merged | TC-001 | One click. | P2 |
| TC-005 | Public pages | About page displays | P3 | 4 | 1 | Changed | TC-005 | Now takes in Park Rules, Directions and the staff page edit. | P3 |
| TC-006 | Public pages | Gallery opens | P2 | 6 | 1 | Changed | TC-006 | Now takes in the arrows. Moved to the iPad. | P3 |
| TC-007 | Public pages | Gallery arrows | P3 | 5 | 1 | Merged | TC-006 | Same screen. | P3 |
| TC-008 | Public pages | Directions page map | P3 | 4 | 0 | Merged | TC-005 | Low importance, one look. | P3 |
| TC-009 | Public pages | Park Rules page displays | P3 | 4 | 0 | Merged | TC-005 | Low importance, one look. | P3 |
| TC-010 | Public pages | Contact form | P2 | 7 | 1 | Changed | TC-010 | Adds the sender's copy. Lowered to P3 because the function is rated Low. | P3 |
| TC-011 | Public pages | Social media icons | P3 | 5 | 1 | Merged | TC-001 | The icons are in the footer. | P2 |
| TC-012 | Public pages | Facebook Book Now tab | P3 | 7 | 0 | Dropped |   | The Facebook tab was withdrawn in R26.3 (March). Marked N/A nine times since. |   |
| TC-014 | Public pages | http goes to https | P2 | 3 | 0 | Merged | TC-001 | One step. | P2 |
| TC-020 | Search | Search for an RV site | P1 | 7 | 0 | Changed | TC-020 | Now names the sites that should and should not show, for all unit types. Moved to the MacBook. | P1 |
| TC-021 | Search | Search for a cabin | P1 | 7 | 0 | Merged | TC-020 | Same search, different unit type. | P1 |
| TC-022 | Search | Search for a tent site | P1 | 7 | 0 | Merged | TC-020 | Same search, different unit type. | P1 |
| TC-023 | Search | Search from the home page box | P2 | 7 | 0 | Merged | TC-020 | Now the way in to the same search. | P1 |
| TC-024 | Search | Calendar month view | P2 | 8 | 1 | Changed | TC-024 | Names the opening month and the nights that should be grey. Raised to P1. | P1 |
| TC-025 | Search | Site map opens | P2 | 7 | 0 | Changed | TC-025 | Moved to the iPhone, where the April fault was. | P2 |
| TC-026 | Search | Filter by 50 amp | P2 | 6 | 0 | Changed | TC-026 | Adds RV length and the price sort. | P2 |
| TC-027 | Search | Sort by price | P3 | 5 | 0 | Merged | TC-026 | Same results page. | P2 |
| TC-028 | Search | Search with no dates | P3 | 4 | 0 | Merged | TC-020 | One click. | P1 |
| TC-030 | Pricing | Nightly rate shows | P1 | 6 | 0 | Changed | TC-030 | Gives exact rates, taxes and deposits for an RV site, a tent and a cabin. | P1 |
| TC-031 | Pricing | Weekly rate | P2 | 7 | 0 | Changed | TC-031 | Gives exact amounts. Adds the 28-night tax rule. | P2 |
| TC-032 | Pricing | Discount code | P2 | 7 | 1 | Changed | TC-032 | Adds tax after discount, all add-ons and an expired code. | P2 |
| TC-033 | Pricing | Tax shows | P1 | 6 | 0 | Merged | TC-030 | Same screen, and the amounts are now checked. | P1 |
| TC-034 | Pricing | Add firewood | P3 | 6 | 0 | Merged | TC-032 | Same screen. | P2 |
| TC-035 | Pricing | Deposit shows | P1 | 6 | 0 | Merged | TC-030 | Same path, now for every unit type. | P1 |
| TC-040 | Checkout | Required fields | P2 | 6 | 0 | Merged | TC-043 | Done on the way through a booking. | P1 |
| TC-041 | Checkout | Book an RV site, Visa | P1 | 10 | 1 | Changed | TC-041 | Moved to the iPhone, the most used device. | P1 |
| TC-042 | Checkout | Book a cabin, Visa | P1 | 10 | 1 | Merged | TC-106 | The cabin is now booked after a declined card. | P1 |
| TC-043 | Checkout | Book a tent site, Mastercard | P1 | 10 | 1 | Changed | TC-043 | Moved to the Android phone. Adds the required fields and the on-screen keyboard. | P1 |
| TC-044 | Checkout | Book an RV site, Discover | P1 | 10 | 1 | Merged | TC-106 | In May this case, TC-041, TC-042 and TC-043 all failed on one fault. Discover is now the second card in TC-106. | P1 |
| TC-045 | Checkout | Pay by mailed check | P2 | 9 | 0 | Dropped |   | Pay by mailed check was taken off the site in R26.2 (February). Marked N/A ten times since. |   |
| TC-046 | Checkout | Confirmation page | P1 | 4 | 0 | Changed | TC-046 | Now gives exact dates and amounts and takes in the email. | P1 |
| TC-047 | Checkout | Confirmation email | P1 | 5 | 0 | Merged | TC-046 | Only checked that an email arrived. It is now read against the page. | P1 |
| TC-048 | Checkout | Gift card, part payment | P2 | 10 | 0 | Changed | TC-048 | Moved to the iPad. Adds the balance left on the card. | P2 |
| TC-050 | Guest account | Guest sign-in | P1 | 5 | 0 | Merged | TC-051 | The reset ends with a sign-in. | P1 |
| TC-051 | Guest account | Password reset | P1 | 8 | 0 | Changed | TC-051 | Adds the second use of the link. Run in the first 10 minutes. | P1 |
| TC-052 | Guest account | Find a booking | P2 | 5 | 0 | Merged | TC-111 | Now the way in to paying the balance. | P1 |
| TC-053 | Guest account | Cancel a booking | P1 | 7 | 0 | Changed | TC-053 | Checks the refund to the cent, at the card processor. | P1 |
| TC-054 | Guest account | Change dates | P2 | 8 | 0 | Changed | TC-054 | Moves into peak season and checks the new price. Raised to P1. | P1 |
| TC-060 | Park staff | Staff sign-in | P1 | 4 | 0 | Changed | TC-060 | Adds what the front desk must not be able to do. | P1 |
| TC-061 | Park staff | Arrivals list | P1 | 6 | 1 | Changed | TC-061 | Checks balance and vehicle, for both staff roles. | P1 |
| TC-062 | Park staff | Block a site | P2 | 8 | 0 | Changed | TC-062 | Blocks one night of two and checks search and calendar. | P2 |
| TC-063 | Park staff | Phone booking | P1 | 10 | 0 | Changed | TC-063 | Adds the exact total with the pet fee. | P1 |
| TC-064 | Park staff | Daily payments report | P2 | 5 | 0 | Changed | TC-064 | Compares the report with the card processor. Raised to P1. | P1 |
| TC-065 | Park staff | Export bookings | P3 | 5 | 1 | Merged | TC-068 | Both exports in one sign-in. | P2 |
| TC-066 | Park staff | Edit a rate | P2 | 8 | 1 | Changed | TC-066 | Adds that bookings already made keep their price. Raised to P1. | P1 |
| TC-067 | Park staff | Edit page text | P3 | 6 | 0 | Merged | TC-005 | The page it edits is checked at the same time. | P3 |
| TC-068 | Park staff | Accounting export | P2 | 6 | 0 | Changed | TC-068 | Checks the columns are filled and agree with the report. Takes in the bookings export. | P2 |

## Release\_Testing\_Review.docx

[Open the file](output/Release_Testing_Review.docx) · Word document, 41 KB

Boxelder Reservation Systems booking site. For Teresa Zhou and Henry Coleman, Slate Prairie RV Park & Cabins. Copies to Matthew Russell and Julia Drummond. December 11, 2026.

#### Is the testing good enough? No.

Twenty-one serious faults (Severity 1 or 2) came with this year’s releases. Testing caught 4. The other 17 reached parks, and all five at Severity 1 hit Slate Prairie. The testers did what the procedure told them. The procedure and the test cases are the problem, and both can be put right with the same two testers on the same afternoon. The revised set is 43 cases and 375 planned minutes, against a limit of 380.

#### What it covers and what it misses

The site has 45 functions. The parks’ advisory group rates 23 of them High, meaning a failure loses bookings, gets money wrong or leaves a guest without a site.

|                   | **All 45, now** | **All 45, after** | **23 High, now** | **23 High, after** |
|-------------------|-----------------|-------------------|------------------|--------------------|
| Tested            | 14              | 41                | 3                | 20                 |
| Tested in part    | 19              | 4                 | 13               | 3                  |
| Not tested at all | 12              | 0                 | 7                | 0                  |

The seven High functions with no test are minimum stay, season opening, the 15-minute hold on a site, declined cards, Apple Pay and Google Pay, paying a balance online, and the ParkFinder feed. Six of the seven failed at a park this year. The seventh is season opening, which you depend on January 15.

From June to November, phones made up 64% of visits and 49% of online bookings. Every current test runs on a Windows computer. An iPhone, an iPad, an Android phone and a MacBook sit in the support desk drawer and are not used for testing.

#### How much it catches

|                               | **Came with a release** | **Caught in testing** | **Reached parks** | **Share caught** |
|-------------------------------|-------------------------|-----------------------|-------------------|------------------|
| Severity 1                    | 6                       | 1                     | 5                 | 17%              |
| Severity 2                    | 15                      | 3                     | 12                | 20%              |
| Severity 3                    | 10                      | 3                     | 7                 | 30%              |
| Severity 4 (looks or wording) | 7                       | 7                     | None reported     | 100%             |
| **All**                       | **38**                  | **14**                | **24**            | **37%**          |

Eight of the 14 catches were on the public pages, such as the gallery and footer. Five of the Severity 4 faults were released anyway as minor. The true share caught may be lower, since parks may not report everything. Your count of nine at Slate Prairie, five of them Severity 1, is right.

#### Why the faults got through

| **Reason**                          | **All parks** | **Yours** | **For example**                                                                                           |
|-------------------------------------|---------------|-----------|-----------------------------------------------------------------------------------------------------------|
| No test looked at that function     | 10            | 5         | Cabin C-3 was sold twice. No test ever had two guests try for one cabin.                                  |
| The test ran but checked too little | 7             | 2         | An October stay moved to September kept its October price. The test checked the new dates, not the price. |
| The test ran on the wrong device    | 4             | 1         | The date picker stuck on iPhones. It worked on the office computer.                                       |
| The right test was skipped          | 3             | 1         | The password reset link did not work. Its test was not run that month.                                    |

Of your five Severity 1 faults, four were in functions with no test at all. The fifth happened only on iPhones.

Behind these are three weaknesses in the procedure:

- **It does not follow the releases.** All 24 faults were in something that month’s release notes listed as new or changed. Nothing tells the testers to look there. No case has been revised since February 2025; the yearly review due in February 2026 does not appear to have been done.

- **The pass mark does not protect you.** A release goes out if 90% of the tests run have passed. In May no card payment worked, and 45 of 49 tests still passed: 92%. It was fixed that day, but the rule would have let it go.

- **Skipped tests are not counted.** In October one tester worked alone and 14 of 49 tests were skipped. The release was signed off at 100%. Three faults reached parks, and the tests for all three were among the 14.

#### What changes, and what the new tests cannot tell you

Each of the 24 faults now has a test that looks for it. Every test states the exact dollars, dates or message to expect. Guests’ bookings are made and paid for on an iPhone, an iPad, an Android phone and a computer. The workbook has the cases and a timed plan for January 11. Nobody has run the new cases yet, so some minutes may need correcting after that day. Better tests will catch more; they will not catch everything.

Four functions are still tested only in part: American Express cards (no test card is set up), refunds when a guest moves to cheaper dates, whether a password link stops working after 60 minutes, and full use by people with disabilities, which needs a specialist check.

Three things need action before January 15:

1.  **A rush at 8:00 a.m.** The opening page is rebuilt in this release “to handle more guests at once”. Two testers cannot imitate a crowd. Ask Matthew for the results of a load test before January 11. I found none in the folder.

2.  **Your own rates.** Testing uses a made-up test park, not yours. Confirm that your 2027 rates and taxes have been sent. From Tuesday, January 12, have someone check your rates, taxes, minimum stays, deposits and opening date on the live site. Staff can book before the opening.

3.  **A fallback.** Agree one with Matthew now. I recommend this: if R27.1 does not pass on January 11, fix it and test again that week. If it has not passed by noon on Thursday, January 14, move your opening date.

#### Changes to the procedure, for Matthew to paste in

Sections 1, 4 and 7 stay as they are. The cost falls on Matthew: an hour before each test, and going through the release notes each month.

##### Title block. Replace the version line with:

> Version 4.0, January 11, 2027. Owner: Matthew Russell

##### Section 2, When. Add at the end:

> From noon to 1:00 p.m. Matthew Russell gets the test park ready. He clears old bookings and blocks, checks the settings against the setup sheet, and hands the testers the four drawer devices, charged.

##### Section 3, Who. Replace “Cases are shared out and run in case number order” with:

> Cases are run in the order on the run plan. Testers are off the phones from 1:00 to 4:30 p.m.
>
> Both testers are named by the Wednesday before. If one is away, another member of the support desk takes the place. If only one tester is there on the day, that tester runs the P1 cases first, then the cases for anything the release changes. Section 8 still applies in full.

##### Section 5, Browsers and devices. Replace the first two paragraphs with:

> Each case names the browser and device to use. Testers use their own computers, which have Chrome, Edge and Firefox, and the iPhone, iPad, Samsung phone and MacBook from the support desk drawer. On test afternoons those four are for testing only.
>
> In every release, a booking is made and paid for on an iPhone, an Android phone, an iPad and a Windows computer. Matthew Russell checks this mix against the guest device counts every six months.

##### Section 6, Running the cases. Replace the whole section with:

> P1 means a failure could stop guests booking or paying, get money wrong, or leave a guest without a site. P2 is any other main function. P3 is information and appearance. If time is short, P3 cases are left out first. P1 cases are never left out.
>
> Follow the steps. Mark Pass only if every amount, date and message is exactly as written. A page that opens with the wrong figure is a Fail. Mark Skipped if the case was not run, and say why.
>
> Only the tester named on the run plan changes the staging clock.
>
> For a Fail, open a ticket and tell Matthew Russell. When he has put in a fix, run the failed case again, and any P1 case that uses the same page.

##### Section 8, Sign-off. Replace the whole section with:

> The release goes ahead only when all of these are true:

- Every P1 case, and every case for something this release changes, has been run. Any that failed has been run again after the fix.

- No Severity 1 or 2 fault is open.

- Each Severity 3 or 4 fault still open is on the sign-off sheet with a date for the fix, and parks are told of it in the release notes.

- Each skipped case is on the sign-off sheet with the reason. Skipped does not count as passed.

> The percentage passed is recorded but does not decide. If any point is not met by 4:30 p.m., the release does not go live on Tuesday. Matthew Russell tells the parks that afternoon and sets a new date. He signs the log.

##### Section 9, After release. Add at the end:

> When a fault from a release reaches a park, Matthew Russell records within five working days why testing missed it, and adds or changes a case before the next release.

##### Section 10, Keeping the cases current. Replace the whole section with:

> Before each release is frozen, Matthew Russell goes through the release notes line by line and writes down the case that tests each new or changed item. If there is none, he writes one. An item that has no case, or cannot be tested on staging, stays out of the release. When a function is taken off the site, its case is dropped.
>
> The planned minutes stay at 380 or less. To make room for a new case, a P3 or P2 case is shortened, merged or dropped. The version number changes whenever a case does. All cases are still reviewed each February, and the date is recorded.
