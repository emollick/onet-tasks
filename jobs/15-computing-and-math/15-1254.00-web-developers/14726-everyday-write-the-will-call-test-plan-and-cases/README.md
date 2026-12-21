# Write the will call test plan and cases

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14726

> **O\*NET task:** Document test plans, testing procedures, or test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the test plan and the full set of test cases for a new store-pickup option in a plumbing supply company's online checkout. |
|:---|:---|
| Employer (invented) | Kedvale Plumbing & Heating Supply, Chicago, IL |
| To hand over | Test plan (Word document) and test case workbook (Excel) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 13 minutes, 20 minutes, 24 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Zachary Stephens, Web Team  
> **From:** Janice Santiago, Digital Products  
> **Date:** Monday, November 9, 2026  
> **Re:** Test plan and test cases for will call (R4.12)
>
> Hi Zach,
>
> Will call is nearly built (hooray!) and Kwame is heads down finishing it, so the test paperwork is yours this time. I need two things by end of day Thursday, so Ruben can sign off on Friday:
>
> 1. The test plan, as a Word document
> 2. The test cases, as an Excel workbook, with the result columns there and blank, ready to fill in
>
> Kwame's plan and cases from Quote to Order in June are in the folder. Ruben liked those, so please keep the same layout and house rules. The browser numbers and the defect list are fresh exports, since June's are stale.
>
> Kelly and Tariq Parker are doing the first pass. They're both from inside sales and Tariq has never tested anything, so he needs to be able to follow a case cold: which sign-in, what to set the test clock to, what to click, and the exact time, dollar amount or message he should see.
>
> Dates! The build goes on staging Friday the 13th (I know). Kelly and Tariq have 1:00 to 3:30 each day, Monday the 16th to Thursday the 19th, and that's all I could get out of their manager, so the first pass has to fit. You and Kwame do the other browsers that same week. Friday the 20th is for fixes, retests are the 23rd and 24th, go or no-go is Wednesday the 25th at 10:00, and we go live Tuesday, December 1.
>
> Oh, and Luis asked me to pass this on: please be thorough about ready times, above all around Thanksgiving and the Saturday branches. Last year the phones told people Friday pickup and half of them found a locked door.
>
> The spec is v1.3 and it's final. Everything else is in the folder too: screens, branch table, staging accounts and items.
>
> Thank you!! I owe you a coffee.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Branch\_Table\_and\_Calendar.xlsx](inputs/Branch_Table_and_Calendar.xlsx) · Excel workbook, 8 KB
- [R4.9\_Quote\_to\_Order\_Test\_Cases.xlsx](inputs/R4.9_Quote_to_Order_Test_Cases.xlsx) · Excel workbook, 14 KB
- [R4.9\_Quote\_to\_Order\_Test\_Plan.docx](inputs/R4.9_Quote_to_Order_Test_Plan.docx) · Word document, 40 KB
- [Staging\_Test\_Data.xlsx](inputs/Staging_Test_Data.xlsx) · Excel workbook, 11 KB
- [Tracker\_Defects\_Nov2025-Oct2026.csv](inputs/Tracker_Defects_Nov2025-Oct2026.csv) · CSV table, 3 KB
- [WEB-1184\_Will\_Call\_Spec\_v1.3.docx](inputs/WEB-1184_Will_Call_Spec_v1.3.docx) · Word document, 41 KB
- [Web\_Analytics\_Browsers\_Aug-Oct\_2026.csv](inputs/Web_Analytics_Browsers_Aug-Oct_2026.csv) · CSV table, 2 KB
- [Will\_Call\_Screens\_revC.pdf](inputs/Will_Call_Screens_revC.pdf) · PDF, 158 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [R4.12\_Will\_Call\_Test\_Cases.xlsx](output/R4.12_Will_Call_Test_Cases.xlsx) · Excel workbook, 39 KB
- [R4.12\_Will\_Call\_Test\_Plan.docx](output/R4.12_Will_Call_Test_Plan.docx) · Word document, 41 KB

R4.12\_Will\_Call\_Test\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="R4.12_Will_Call_Test_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="R4.12_Will_Call_Test_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Zachary, the test plan (Word, 4 pages) and the test cases (Excel, 83 cases) are ready for Ruben. They follow Kwame's June layout and house rules, and the result columns are blank. I had no access to staging, so nothing has been run there. The button and page names come from the spec and screens.
>
> **How it fits the week**
> - **First pass:** Kelly and Tariq have 81 cases, about 719 of their 1,200 minutes. No day is booked past 106 of its 150 minutes. The times are my estimates.
> - **Your two cases:** 412-73 (screen reader) and 412-78 (iPhone only).
> - **Regression:** The defect export gives ten cases.
> - **Browsers:** Edge, iPhone, Android and now Chrome on Mac get the full pass. Safari on Mac drops to smoke, the iPad comes in, and Firefox drops out. That is about 6.7 hours for you and Kwame.
> - **Two tabs I added:** "Start here" is for Tariq. "Run order" gives each person a daily list and separate sign-ins, because stock is shared and a shared sign-in could mix up carts.
>
> **Please check these assumptions**
> - You do the retests on the 23rd and 24th, since Kelly and Tariq are only free through the 19th.
> - You take the iPhone, Android and iPad passes on Tuesday morning. Kwame takes Edge and the Mac browsers on Wednesday morning.
> - The build lands late Friday, so the quick check before handover is Monday morning.
> - Kwame adds a "Will Call" component in the tracker.
> - The plan is dated November 12 with you as author, and I put you in the go or no-go meeting.
>
> **Worth telling Janice and Luis**
> - We go live after Thanksgiving, so the first real short days are December 24 and 31. Those cases are Priority 1 too, and Luis should confirm the December hours with the branches.
> - Under the spec, an order placed exactly two hours before closing is ready at the minute the counter closes. On the Friday after Thanksgiving that is 12:00 PM. The cases expect it, but it is close to last year's locked door.
>
> **Open points:** Section 9 lists eight things the spec and other files leave unsettled, each with who decides. Two have no case because there is no expected result:
> - what happens at approval if stock can no longer cover the order
> - when a card is charged on an order waiting for approval
>
> Jonathan's answer is needed first. Kelly needs to know by Wednesday the 18th where a card refund shows on staging.
>
> Files are in /work/output:
> - R4.12_Will_Call_Test_Plan.docx
> - R4.12_Will_Call_Test_Cases.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 4 |
| Without it | 35 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Dates, times and amounts match the spec, a beginner can follow the cases, and the schedule fits. The plan already flags the phone-hours question for an answer before launch. The other slips would not mislead anyone.
- **Nothing** (the middle answer). A beginner can follow the cases, expected times and amounts are exact, and the schedule fits the hours available. The one gap worth noticing, branch hours on phones, is already listed for an answer before launch.
- **Nothing**. The plan and 83 cases follow June's layout, fit the testers' hours and give exact times and amounts a beginner can follow. Holiday and Saturday pickups are covered thoroughly. The remaining slips are small and mislead nobody.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Add the branch-hours check (412-03) to the set repeated on iPhone and Android, add its rows to the browser sheet, and update the plan's case count and hours. (15 minutes)
  - Ask Jonathan where staging shows card payments, add a step to 412-12 confirming no charge there, remove the "so nothing was charged" claim, and update the plan's open question. (15 minutes)
- **35 minutes** (counts)
  - Add a check of the branch's opening hours to a case already run on both phones, such as 412-07, and update the coverage list and the plan's note. (15 minutes)
  - Ask Jonathan where staging shows card charges, then add a step to 412-12 confirming none was made, replace the "so nothing was charged" wording, and update the plan's open question. (20 minutes)
- **35 minutes**
  - Add the branch-hours case (412-03) to the set repeated on iPhone and Android, add its rows to the browser run list, and update the plan's case count and hours. (20 minutes)
  - In 412-12, add a step checking the payment record for any card charge, confirm with Jonathan where staging shows it, and drop the "so nothing was charged" conclusion. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan says branch hours are expected on phones too, but no case run on a phone checks them. If hours are missing there, as the phone drawing suggests, every phone test would still pass. *(missing)*
2. Case 412-12 says that because no order is listed, "nothing was charged". A missing order does not prove that. The spec separately requires no card charge, and no step checks the card payment. *(reasoning or advice)*

Slips that would do no harm:

1. The run order says no other order may be at Ready when 412-43 starts, but the case just before it, 412-42, leaves its own order at Ready. The condition cannot be met as written, though the results still hold. *(reasoning or advice)*
2. The plan gives Chrome on Android 12.0% of checkout sessions. Counting tablets, as the house rule by browser and system requires, it is 12.4%. The level of testing does not change. *(fact or figure)*
3. The plan says cases needing an exact stock number use items no other case orders. Case 412-43 orders the same thermostat that 412-09 and 412-10 count on, but from another branch, so nothing breaks. *(fact or figure)*
4. Case 412-76 tells the tester it takes 8 minutes of their own time, but the estimate is 9. It also mentions the private browser window only after telling them to sign in and fill the cart. *(wording)*

The verdict: A thorough, usable test plan and case set: the ready times, hold dates and dollar amounts are right, and it fits the testers' hours. Two gaps need fixing: nothing checks branch hours on phones, and one case assumes a card was not charged.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Exact, correct ready times and hold dates for every branch around Thanksgiving, Saturdays and Christmas, written so a first-time tester can follow each case cold. | Gives exact, correct ready times and hold dates for every branch across Thanksgiving, Saturdays and Christmas, in steps a first-time tester can follow. | Exact, correct pickup times for every branch and day type around Thanksgiving and Christmas, written so a first-time tester can follow each case cold. |
| What holds it back | Branch hours are never checked on a phone, and one case wrongly treats a missing order as proof that no card was charged. | No phone test checks branch hours, though the plan expects them there, and one stock case assumes no card charge without checking it. | It promises branch hours are checked on phones, but no phone case looks at them, and one stock case assumes no card charge without checking. |
| Why this grade | It covers every spec rule with exact expected dates and amounts, fits the testers' limited hours, applies the house rules and lists open questions. The two real gaps are small additions that most professionals would also have missed. | It covers every rule in the spec, fits the testers' hours, follows the house format and raises open questions before sign-off. The two real gaps need only a line or two added to existing cases. | Both documents are ready to use, follow the house rules, fit the testers' hours, cover the holiday risk thoroughly and flag open questions in the spec. The two real gaps need only a line or two added. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The plan and cases are thorough, fit the testers' hours and give exact expected results. Two important cases could mislead a tester: one could pass a wrongly charged card, the other could fail a good build. Both are quick fixes.
  - In case 412-12, add a real check that the card was not charged, or list it in the plan as an open gap, and remove "so nothing was charged". (10 minutes)
  - Reword case 412-81 to expect no new order beyond step 1's, because an earlier case that day already leaves an order on the same sign-in. (3 minutes)
- **20 minutes** (counts). The plan and cases are thorough, the dates and amounts are sound, and a beginner could follow them. Three short fixes are needed so a wrong charge or missing phone hours is caught and a good build is not failed.
  - In case 412-12, add a check that the card was not charged, and drop the claim that no order means no charge; list it as an open point if staging cannot show it. (10 minutes)
  - Add a check of branch opening hours to a case that is run on phones, because the plan promises this and no phone case looks for it. (6 minutes)
  - Reword case 412-81 so the tester expects no new order after the declined card, since an earlier case that day leaves another order on the same account. (4 minutes)
- **24 minutes**. The plan and cases are thorough, the dates and amounts are sound, and the testing fits the week. But one case could pass a wrongly charged customer, one promised phone check is missing, and one case could fail a good build.
  - In case 412-12, stop treating "no order listed" as proof of no charge; add a card-charge check, or list it in the plan as an open question for Jonathan. (12 minutes)
  - Add a check that branch opening hours show on phones to a case already run on phones, since the plan says this is covered and it is not. (8 minutes)
  - Reword case 412-81 to expect no new order beyond step 1, because the case run just before it leaves another order on the same sign-in. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Case 412-12 says that because no order is listed, "nothing was charged". A card can be charged without an order. No case checks for a charge, and the plan does not admit the gap, so a wrongly charged customer could be marked Pass. *(reasoning or advice)*
2. The plan says the cases expect branch opening hours to show on phones too. No case run on a phone checks this, although the plan itself notes that the phone drawing leaves the hours out. *(missing)*
3. Case 412-81 expects the Rock Run account to list "only the order from step 1". Case 412-56, scheduled just before it that day, places an order on the same sign-in, so two will show and a good build could be marked Fail. *(does not work)*

Slips that would do no harm:

1. Kelly is told no other order may be at Ready when she runs 412-43. The case just before it, 412-42, leaves its own order at Ready with no step to clear it. The expected results still hold. *(does not work)*
2. The plan gives Chrome on Android 12.0% of checkout sessions. Its own rule counts browser and system together, which includes Android tablets and makes it 12.4%. The level of testing does not change. *(fact or figure)*
3. The plan says cases needing an exact stock number use items no other case orders. Case 412-43 orders the thermostat that 412-09 and 412-10 depend on, though from a different branch, so their results are unaffected. *(fact or figure)*
4. The setup for case 412-76 says it takes 8 minutes of the tester's own time. The estimate column and the daily list both say 9. *(fact or figure)*

The verdict: A thorough, well-organised test plan whose ready times, holiday dates and dollar amounts are right and which fits the testers' hours. A few cases need fixing: one could miss a wrongful card charge, one could fail a good build, and opening hours go unchecked on phones.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Gives exact, correct ready times and hold dates for every branch around Thanksgiving, Saturdays and Christmas, in steps a first-time tester can follow. | Ready times are tested to the minute around Thanksgiving, Saturdays and Christmas, with exact sign-in, clock setting, clicks and expected message a beginner can follow. | It tests ready times at every branch, cut-off and holiday, with exact expected dates, times and messages a first-time tester can follow. |
| What holds it back | One case assumes no order means no card charge, and another would wrongly fail because an earlier case leaves an extra order. | The stock-change case assumes no order means no card charge, so a wrongly charged customer could slip through as a Pass. | One case assumes a card was not charged because no order is listed, so a wrongly charged customer could pass unnoticed. |
| Why this grade | It covers every rule in the spec, fits the testers' hours, keeps the June format and flags unsettled questions. The few faulty checks are quick fixes, and most professionals would leave more gaps in the dates. | It covers every rule in the spec, fits the testers' limited hours, keeps the house layout and flags open questions. The few faulty cases are quick to correct, and most professionals would leave more gaps. | The plan and 83 cases fit the testers' hours, follow house rules and cover holiday pickups thoroughly. A missed card-charge check and one wrong expected result need small edits, but most professionals would leave more gaps. |

<details>
<summary>1 report that did not hold when checked</summary>

- Step 3, pressing Enter on a will call order over the limit, has no expected result, although the sheet says the numbers match the steps. Result 4 then hedges: "If one is there, it is Pending approval." The tester is not told what she should see after pressing Enter.
  - Dropped: Step 4 gives the deciding check: no Received order, Pending approval acceptable. The spec does not define Enter, and other cases also skip steps.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded the branch hours, calendar, WC-04, WC-05 and WC-06, then recalculated the ready time (and hold date where given) at 128 steps in the Cases tab: no differences
- Checked every weekday/date pair in setups and steps: all correct
- Recalculated tax, delivery charge and totals by hand in the money cases, including the half-cent cases: all correct
- Counted the pasted test strings (41 and 40 character names, 21 and 20 character PO numbers): correct
- Browser shares from the August to October export (21,396 checkout sessions) and the full/smoke/not tested split: correct
- Regression rule applied to the defect export: ten Severity 1 and 2 Cart/Checkout fixes, all ten present
- Case counts, Priority 1 counts, minutes by area, daily totals per tester and the 6.7 browser hours: all add up
- Run order holds all 83 cases once each, with minutes matching the Cases tab; result columns are blank
- Schedule, names and the 1:00 to 3:30 window checked against the memo: match
- Addresses, phones, stock levels, accounts and order limits used in the cases checked against the branch table and staging data: match
- Spec clauses traced to cases: each has a case, but the 'no card is charged' part of WC-03d is not actually tested
- Looked at page images of the plan (pages 2 and 4) and the workbook (pages 1 and 5): readable, nothing overlapping

Inspector 2:

- Coded WC-04, WC-05 and WC-06 with the branch table and calendar and recalculated all 128 ready times and their hold dates in the cases: all correct, including Thanksgiving, Christmas and New Year
- Checked the weekday of every test clock date: all correct
- Recalculated merchandise, delivery charge, tax and total in the order-summary cases, including the half-cent case: all correct
- Compared branch hours, addresses, phones, stock numbers, prices, order limits and messages with the inputs: match
- Recounted the plan's table: 83 cases, 65 Priority 1, 746 minutes; first pass 719 (Tariq 412, Kelly 307); daily totals match the Run order tab
- Applied the regression house rule to the defect export: the ten defects are the right ten
- Recalculated browser shares from the csv: every pass level is right; the Chrome on Android share leaves out tablets
- Checked Run order against Cases (title, priority, minutes, sign-in, links) and the Browsers tab against the B and S sets: consistent
- Counted the pasted names and PO numbers: 41, 40, 21 and 20 characters as stated
- Checked whether the plan's section 9 statements match what the cases do: the statement about branch hours on phones does not
- Walked through the scheduled-job cases in run order: 412-42 leaves an order at Ready before 412-43
- Looked at page images of the plan and part of the workbook: readable, June layout kept, result columns blank

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ready time, in stock, at the 2-hour cut-off: Pulaski Wed Nov 18 at 3:00 PM is ready 5:00 PM the same day (hold through Wed Nov 25); at 3:01 PM it is ready Thu Nov 19 at 8:30 AM (hold through Mon Nov 30). Rounding: 10:07 AM gives 12:15 PM, 10:15 AM also gives 12:15 PM. Elston and Joliet close at 4:30 PM, so their last same-day order is 2:30 PM. From WC-04, WC-06 and the branch table.
   - The work **agrees**
2. Thanksgiving, in stock at Pulaski: Wed Nov 25 at 3:00 PM is ready 5:00 PM that day; 3:01 PM, or any time Thu Nov 26, is ready Fri Nov 27 at 9:00 AM (counters open 7:00 AM to 12:00 PM), held through Fri Dec 4. Fri Nov 27 at 10:00 AM is ready 12:00 PM; at 10:01 AM Pulaski is ready Sat Nov 28 at 9:00 AM, but Cicero and Hammond, closed Saturdays, are ready Mon Nov 30 at 8:30 AM (hold through Mon Dec 7).
   - The work **agrees**
3. Transfers at the 3:00 PM cut-off: Wed Nov 18 at 3:00 PM is ready Thu Nov 19 at 10:00 AM, at 3:01 PM Fri Nov 20 at 10:00 AM. Wed Nov 25 at 3:00 PM is ready Mon Nov 30 at 10:00 AM (hold through Mon Dec 7), at 3:01 PM Tue Dec 1 at 10:00 AM (hold through Tue Dec 8), because the warehouse is closed Nov 26 and 27 and those are not working days.
   - The work **agrees**
4. Saturday branches: Fri Nov 20 at 4:00 PM, in stock, is ready Sat Nov 21 at 9:00 AM at Pulaski, Elston and Joliet, 10:00 AM at Skokie, and Mon Nov 23 at 8:30 AM at Cicero and Hammond. The Pulaski order is held through Tue Dec 1, the Cicero order through Wed Dec 2.
   - The work **agrees**
5. Charges: brannigan account, 10 x BV-075-LF (\$186.00). Delivery to Oak Lawn is \$35.00 + \$18.60 tax = \$239.60; will call at Pulaski is \$0.00 + \$19.07 tax = \$205.07. Delivery is free from a \$500.00 subtotal (20 x STRAP-34-100), \$35.00 at \$499.70. Order limit: brannigan.buyer at \$1,500.00 (60 straps) can place the order, \$1,500.95 (plus one ELB-12-90) goes to approval.
   - The work **agrees**
6. Browsers, August to October 2026 checkout sessions, 5% and 2% house rule: full pass on Chrome/Windows (33.2%, first pass), Safari/iPhone (19.1%), Edge/Windows (16.9%), Chrome/Android phone (12.0%), Chrome/Mac (5.8%). Smoke pass on Safari/Mac (4.2%) and Safari/iPad (2.9%). Firefox/Windows (1.5%) drops out. The two Mac browsers swap places since June and the iPad comes off the shelf.
   - The work **agrees**
7. Regression: 10 cases, one for each Severity 1 or 2 defect in Cart or Checkout with resolution Fixed: WEB-1021, 1038, 1052, 1067, 1083, 1119, 1147, 1152, 1166, 1179. WEB-1033 (duplicate) and WEB-1071 (cannot reproduce) were not fixed, so they need none.
   - The work **agrees**
8. Coverage and time: all 15 requirements (WC-01 to WC-15) trace to at least one case. Total estimated first-pass minutes for Kelly and Tariq must fit in 20 tester-hours, 1,200 minutes (2 people x 2.5 hours x 4 days), with room to log defects, and cases that depend on each other must fall on one day because staging resets at 2:00 AM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
