# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Katherine.md

[Open the file](output/Note_to_Katherine.md) · text, 4 KB

# Note to Katherine: house business, not for the report

Friday, May 22, 2026

Katherine,

The report and the workbook go with this. These are the things I kept out of the report, most urgent first.

## 1. The test site emailed real customers on Monday. Three need a call before Sunday.

From 8:55 am to 2:20 pm on Monday, May 18, the test site was running on a copy of the live database with the mail safeguard off. It sent 41 emails to 26 real customers.

**Three people were told they had been outbid, and it was only us testing.** Each got the email twice:

| Bidder no. | Lot | Time Monday |
|---|---|---|
| b3311 | 1187 | 9:55 am |
| b2870 | 1204 | 10:15 am |
| b3054 | 1212 | 10:40 am |

Those lots close Sunday, May 24 at 7 pm, going by the test copy. Please have someone:

- Check on the live site whether any of the three raised a bid after those times. If so, offer to take the raise off.
- Call all three and tell them to ignore the email.
- Go through the names Billy took. The phone rang twice on Monday afternoon with people asking about a lot in the live sale, and this may be why.

**The other 35 emails were "closing soon" reminders** to 25 customers (two of the three above got those too). A short apology would cover them. I can't see from the log where the links in them went. The addresses are in `mail_log_staging.csv`, Monday 9:55 to 10:43 am.

**Ask Chidi** to confirm that the copy of 1,863 customer records is off the test site, and not to load live data there again without the mail safeguard on. He said the test data is back. The log shows the safeguard was back on from 2:20 pm. He may not know the emails went out, because his notes don't mention them.

You may want to ask Patrick, as a lawyer, whether anything more is owed to those customers. I left it out of the report because it isn't about the Overbeck sale.

## 2. Things only you can do, by date

- **Today: get the Defects tab to Chidi tonight.** Without it there is no corrected version on Tuesday, and the answer is the current site.
- **Today: ask Patrick for Ronald's written consent to fixed closing times**, as a standby. The report says we need it, so it is better if he hears it from you first.
- **Today: read the report before it goes to Patrick.** It names the faults plainly and says where we'd fall short of our own rule.
- **Before Thursday: ask Patrick to check the exact wording on late bids.** His email says a late bid "extends the lot by three minutes". Our terms say the lot closes three minutes *after the bid*. Those aren't the same thing, and I haven't seen the agreement. I went with our terms.
- **Before Thursday: ask Chidi whether the Overbeck catalog can be loaded on both sites**, so either one can open Friday.
- **Before opening: a line in the sale terms** saying card payment may not be available. The printed terms say it is.

## 3. Ellen

Patrick says Ronald's sister Ellen is blind and plans to bid on the Rookwood. I didn't name her in the report because it may go to the other beneficiaries.

Today the new site would not tell her she'd been outbid. That fix is on Chidi's list and gets tested Thursday at 9. Nobody has tried the **current** site with a screen reader, so if we fall back to it, I can't say she could use it. I'd offer her phone bidding either way, through Patrick, next week.

## 4. Hours

The plan has five minutes to spare for Stephanie and Billy, and five for Martha. **If you can let me off the printed catalog for two hours on Wednesday,** I can run Chrome on Windows and the iPhone (DEV-01 and DEV-05). That takes the first item off the list you'd be accepting. I'd need to borrow Billy's iPhone while he's on the Galaxy at noon.

We also need Hector's Galaxy from noon to 1 on Wednesday, and your iMac here by 10:40 on Thursday.

## 5. A quiet word with a few people

- **Billy:** his count of 63 passed matches the sheets. The report says 35 because most of the rest went out of date or turned on records he couldn't see.
- **Martha:** her premium recheck wasn't a mistake. The old version was back on the site that morning and nobody told her. On the Kentucky penny, the site was right: our rules round each lot first. She should know before Wednesday, so she doesn't mark it wrong again.
- **Chidi:** two of his changes caused new trouble, and "nothing to run again" on the rounding change wasn't so. On the bid steps, our own test plan told him the wrong number. I'd ask him to write down everything he touches this time, however small.

Alan

## Site\_3.0\_Test\_Report.docx

[Open the file](output/Site_3.0_Test_Report.docx) · Word document, 43 KB

Friday, May 22, 2026  
For Katherine Nelson and Hector Hudson, Hopple Street Auction Gallery  
Copy to Patrick Ray, Ray & Lindqvist, for the Estate of Margaret Overbeck  
From Alan Ruiz

#### Recommendation

[TABLE]

The version tested has three faults that could give a lot to the wrong person or put a wrong amount on a price or an invoice. A fourth charges a card twice. It also breaks our written promise on access for people with disabilities in four places. The causes look small and we know what most of them are. One corrected version can be ready on Tuesday, May 26, and there are two mornings and an afternoon to check it.

Two good days would still not meet our own opening rule in full, because there are not enough hours to repeat every test. What would be missing is listed under "What you would be accepting". Katherine and Hector would have to accept that list knowingly. If they would rather not, the answer is the current site.

#### Where the new site stands

The test plan has 70 cases. Each is one thing to try and what should happen. Stephanie, Billy and Martha of our staff ran them from May 11 to May 20, along with Chidi, who builds the site. It was still being changed at the time, so we counted a pass only if nothing that case depends on has changed since. "Must pass" cases are the ones the plan marks P1.

|                       | **Cases** | **Pass that counts** | **Fail** | **Run, but out of date** | **Never run** | **Needed to open** |
|-----------------------|-----------|----------------------|----------|--------------------------|---------------|--------------------|
| **Must pass (P1)**    | 40        | 18                   | 8        | 12                       | 2             | All 40             |
| **Important (P2)**    | 25        | 15                   | 1        | 9                        | 0             | 23 of 25           |
| **Nice to have (P3)** | 5         | 2                    | 0        | 1                        | 2             | No minimum         |
| **All**               | 70        | 35                   | 9        | 22                       | 4             |                    |

The run sheets show 63 passes, so 35 needs explaining. Nine of the 63 turn out to be fails when checked against the printed rules, the site's own records, the card company's records and the pictures. Twenty are out of date because the site changed after they were run. One, the Android phone, was run on an iPhone. Going the other way, two cases marked as fails do meet the standard.

**What is in good shape.** Maximum bids, ties, reserves and staff taking a bid off all gave the right answer, apart from the bid step fault below. So did pausing the sale, the sale report and the winner emails. The site works in Chrome and Edge on Windows and Safari on an iPhone. With 150 people bidding at once it stayed up and pages loaded in time.

**What nobody has tried yet.** The site has never been run on a Mac or on an Android phone. Android phones were 31% of our visits last year and Macs were 12%.

#### What is wrong with it

These are in the order we want them fixed. The defect list in the workbook has the technical detail.

| **Fault**                                          | **What happens**                                                                                                                                                                                                                                   | **What our rules say**                                                    | **Plan**                                                         |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------|
| **1. Late bids add too much time**                 | A bid came in at 1:26:43 with 17 seconds left. The lot closed at 1:30:00. It should have closed at 1:29:43. The earlier in the last three minutes the bid comes, the bigger the error. Someone could win with a bid that should have been refused. | The lot closes three minutes after the late bid.                          | Fix by Tuesday                                                   |
| **2. Wrong bid step at some prices**               | When the price is exactly \$200, the next bid shown is \$210. It should be \$225. It is wrong at \$500 too: one test lot stopped at \$525 instead of \$550. The change behind it was made everywhere one step gives way to the next.               | \$25 steps from \$200, \$50 steps from \$500, and so on.                  | Fix by Tuesday                                                   |
| **3. Sales tax a penny short**                     | Tax is cut off at the cent instead of rounded. Five of the nine invoices made on this version are a penny low.                                                                                                                                     | Each lot rounded to the nearest cent.                                     | Fix by Tuesday                                                   |
| **4. Screen reader is silent when you are outbid** | A red banner appears, but the screen reader does not say so. A blind bidder would not know they had lost the lead.                                                                                                                                 | Meets WCAG 2.2 AA, the access standard named in our consignor agreements. | Fix by Tuesday                                                   |
| **5. Keyboard users lose their place**             | Two links on the lot page sit hidden behind the bar at the bottom when you tab to them.                                                                                                                                                            | Same                                                                      | Fix by Tuesday                                                   |
| **6. Bid button is hard to read**                  | White lettering on the new green has a contrast of 4.2. The standard is 4.5.                                                                                                                                                                       | Same                                                                      | Fix by Tuesday                                                   |
| **7. Sign-up code cannot be pasted**               | New bidders have to copy a six-digit code by eye from an email.                                                                                                                                                                                    | Same                                                                      | Fix by Tuesday                                                   |
| **8. Bids are slow when it is very busy**          | With 150 bidders on, 89 of every 100 bids were answered within a second. With 100 on, it was 99. Our busiest night so far had 104.                                                                                                                 | 95 of every 100, with 150 on.                                             | Look for the cause. Change it only if the fix is small and sure. |
| **9. Card charged twice**                          | On a slow connection the pay page seemed stuck, so the tester pressed Pay again. The card was charged \$381.39 both times. The invoice just said Paid.                                                                                             | One invoice, one charge.                                                  | Card payment off when the sale opens. Fix in the week of June 1. |

##### Four reports that need no repair

- **Premium over \$5,000.** This was reported as still wrong on May 18. The check was done on an older version, before the repair was on the test site. A later invoice for a \$6,200 lot has the right premium, \$1,316.00. It will be tested again on Wednesday.

- **Kentucky tax.** The site's \$44.28 was right. Our rules round each lot and then add. Rounding once at the end gives \$44.29.

- **The countdown clock cannot be paused.** The access standard makes an exception for live events and names auctions as its example.

- **Small plus and minus buttons.** They are 28 pixels square. The level we promise asks for 24.

#### What has to be true by 2:00 on Thursday

1.  The corrected version is on the test site by 5:00 p.m. Tuesday, with faults 1 to 7 fixed and nothing else changed except, possibly, fault 8.

2.  All 24 cases given to Stephanie and Billy pass on that version.

3.  All nine invoice cases given to Martha pass on that version.

4.  In Tuesday night's 150-bidder run, fewer than 1 bid in 200 fails. If bids are still slower than our rule, Katherine and Hector have seen the figure and accept it.

5.  The mail record shows that everyone outbid in Wednesday's tests got one email, within 60 seconds.

6.  Card payment is off, and invoices say to call or send a check. Reminder emails to people watching a lot are off too. Our rules do not call for them and no case tests them.

7.  No new fault turns up that affects who wins, what they pay, or whether a group of people can bid.

8.  Katherine and Hector have agreed to the list below.

There is no second chance built in. Thursday's tests end at noon and no further version can be made before the sale. One failed case means the current site.

##### What you would be accepting

The plan says every P1 case and 23 of the 25 P2 cases must have a pass that counts before a sale opens. If everything goes well we will have 35 of the 40 and 5 of the 25.

| **Not done on the corrected version**                                                                      | **Why it may be acceptable**                                                                                                                                                                                                                         |
|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Chrome on Windows and Safari on iPhone, start to finish**                                                | Both passed on May 20. Most of Wednesday's bidding tests use Chrome on Windows, and an iPhone is the second bidder in four of them.                                                                                                                  |
| **Outbid email timed as its own test**                                                                     | The mail record gives the times. The last 11 all went out within 11 seconds.                                                                                                                                                                         |
| **Paying by card (two P1 cases)**                                                                          | Nobody can reach it while it is switched off. The Mac and Android tests will stop at the invoice for the same reason. It is still a change: our printed terms say an invoice up to \$5,000 can be paid by card on the site, so bidders must be told. |
| **20 of the 25 P2 cases, including Edge, Firefox, zooming in, password reset, and staff taking a bid off** | Twelve of them have a pass on today's version that the corrections will put out of date. Seven have only older passes. The last is button contrast (fault 6), where the new color can be checked by its numbers. This is the largest gap.            |

#### Who runs what

Every slot uses the hours people have given. Repeating every P1 case outside invoices and card payment would take Stephanie and Billy 15 hours between them. They have 13. The work that decides who wins and what they pay comes first. There are five minutes to spare in their 13 hours and five in Martha's three. The workbook has the minute-by-minute list and what a pass looks like.

[TABLE]

#### If the answer on Thursday is no

**Use the current site and open on time.** Its bid steps, premium and tax have been right since 2022, and bidders can still leave a maximum. But every lot closes at its printed time, with no extension for a late bid. There are no outbid emails. Mr. Ray has told us the sale was agreed on the footing that a late bid extends the lot, so this needs Mr. Williams's written consent. The current site was not part of this testing, and that includes how it works with a screen reader. Changing from one site to the other takes ten minutes, but the choice has to be made before bidding opens. Chidi will not change bidding or closing while a sale is open.

**If consent has not arrived, wait for it.** Bidding must be open for seven full days before the first lot closes on Sunday, June 7 at 6:00 p.m. So it can open as late as Sunday, May 31 at 6:00 p.m. Waiting buys time for a signature. It does not buy more testing, because nobody has hours between Thursday and Sunday.

**If consent is refused,** the closing date has to move. That takes a new notice and fourteen days. The new site could then be corrected again and tested in full first. We would recommend that over opening on a version that failed.

#### After the sale opens

Invoices go out on Monday, June 8, the morning after the last lot closes. In the week of June 1, Chidi will fix the double charge, and the five card cases (INV-10 to INV-14, 90 minutes) and the pay page on each kind of device will be run with someone watching the card company's records. Card payment goes back on only if all of them pass. If not, buyers call or send a check, as they do now.

**Access for bidders who use a screen reader.** If the new site opens, fault 4 will have been fixed and tested with a screen reader on Thursday morning. Whichever site we use, we suggest offering to take bids by phone from anyone who has trouble with the page.

##### What this report rests on

Nothing was run again for this report. It draws on the test plan, version 1.4 of the bidding rules, the run sheets and their pictures, and the records kept by the test site, the mail system, the card company and the 150-bidder run. Where the plan and the rules disagreed, the rules were followed. Three things in the rules have no case in the plan: refusing a bid that arrives after the close, the limit on a new bidder's bids across several lots, and the reminder for an unpaid invoice. A check on the first has been added to Thursday's schedule.

## Site\_3.0\_Test\_Results.xlsx

[Open the file](output/Site_3.0_Test_Results.xlsx) · Excel workbook, 34 KB

**Sheet: Results**

| Where every case stands on rc4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rc4 is the build on the test site now, and the one planned for opening. Columns J and K say what happens to each case on rc5, the corrected build. Counts and key are on the last tab. |   |   |   |   |   |   |   |   |   |   |   |
| Case | What it checks | Rule | Priority | Stands on rc4 | Run it goes by | Build really on | Sheet says | What this goes by | On rc5 | When, or why not | Defect |
| REG-01 | Register a new bidder | R1.1 | P1 | Pass counts | 5/13 3:10 pm, Stephanie | rc2 | pass | Code 058833, zero in front, was accepted. Sign-up has not changed since rc2. | Rerun | Wed 5/27, 9:00 am, Stephanie | HS-101 |
| REG-02 | Old code is refused | R1.1 | P2 | Pass counts | 5/14 11:05 am, Stephanie | rc2 | pass | App log shows the code refused as expired 11 minutes after sign-up. Sign-up has not changed since rc2. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| REG-03 | Lock after bad passwords | R1.3 | P2 | No pass that counts | 5/11 9:55 am, Stephanie | rc1 | pass | Pass was on rc1. Sign-up and sign-in changed in rc2, so it has to be run again. | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. |   |
| REG-04 | Reset a password | R1.4 | P2 | Pass counts | 5/14 11:30 am, Stephanie | rc2 | pass | App log shows the old password refused and the new one accepted. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| REG-05 | Sign out when idle | R1.5 | P3 | Never run | None | none | not done | Nobody has run it. | Not rerun | Still never run. P3, no hours left. |   |
| REG-06 | New bidder limit | R1.2 | P1 | Pass counts | 5/13 3:35 pm, Stephanie | rc2 | pass | \$2,600 on one lot refused, reason "limit". The case uses one lot only; the limit across several lots added together has no case. | Rerun | Thu 5/28, 11:45 am, Stephanie |   |
| REG-07 | Approve a bidder | R1.2 | P2 | Pass counts | 5/13 3:45 pm, Stephanie | rc2 | pass | Approved in staff screens, then \$2,600 accepted. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| BID-01 | First bid on a lot | R2.2 | P1 | Pass counts | 5/14 9:10 am, Stephanie | rc2 | pass | Lot T-115: opened at \$100, stayed at \$100 with a \$180 maximum. | Rerun | Wed 5/27, 12:50 pm, Stephanie |   |
| BID-02 | Bid under the lowest allowed | R2.1 | P1 | Pass counts | 5/14 9:18 am, Stephanie | rc2 | pass | Lot T-116: \$155 refused, lowest allowed \$160. | Rerun | Wed 5/27, 12:50 pm, Billy |   |
| BID-03 | Bid with cents | R2.1 | P2 | No pass that counts | 5/11 10:25 am, Stephanie | rc1 | pass | Pass was on rc1. Maximum bids and bid steps both changed in rc2. | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. |   |
| BID-04 | Steps under \$50 | R2.1 | P1 | No pass that counts | 5/11 10:32 am, Stephanie | rc1 | pass | Pass was on rc1. Maximum bids and bid steps both changed in rc2. | Rerun | Wed 5/27, 9:50 am, Stephanie |   |
| BID-05 | Steps from \$50 up to \$2,500 | R2.1 | P1 | Pass counts | 5/14 9:30 am, Stephanie | rc2 | pass | \$130, \$345, \$750 and \$1,600 all right. None of these prices sits on the edge of a step, so this case does not catch HS-104. | Rerun | Wed 5/27, 9:25 am, Stephanie |   |
| BID-06 | Steps over \$2,500 | R2.1 | P2 | No pass that counts | 5/11 10:40 am, Stephanie | rc1 | pass | Pass was on rc1. Maximum bids and bid steps both changed in rc2. | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. |   |
| BID-07 | Next bid when the price is right on \$200 | R2.1 | P1 | Fail | 5/13 2:10 pm, Stephanie | rc2 | pass | At \$200 the site asks for \$210. Rule R2.1 puts \$200 in the \$25 step, so it should ask for \$225. The plan says \$210, but the rules win where the two differ. The bid steps have not changed since rc2, so rc4 still does this. | Rerun | Wed 5/27, 9:15 am, Stephanie | HS-104 |
| BID-08 | Lower bid against a maximum | R2.3 | P1 | Pass counts | 5/14 10:00 am, Stephanie and Billy | rc2 | pass | Lot T-121: A stays in front at \$325. | Rerun | Wed 5/27, 11:30 am, Stephanie and Billy |   |
| BID-09 | Lower bid against a maximum, bigger lot | R2.3 | P1 | Fail | 5/14 10:12 am, Stephanie and Billy | rc2 | pass | Lot T-122: B bid \$500 and the price went to \$525. The step at \$500 is \$50, so it should be \$550. Same fault as BID-07. | Rerun | Wed 5/27, 11:00 am, Stephanie and Billy | HS-104 |
| BID-10 | Not enough room for a full step | R2.3 | P1 | Pass counts | 5/14 10:25 am, Stephanie and Billy | rc2 | pass | Lot T-123: A stays in front at \$310, not more. | Rerun | Wed 5/27, 11:45 am, Stephanie and Billy |   |
| BID-11 | Two equal maximums | R2.4 | P1 | Pass counts | 5/13 2:30 pm, Stephanie and Billy | rc2 | pass | Lot T-113: first bidder keeps it at \$450. | Rerun | Wed 5/27, 11:15 am, Stephanie and Billy | HS-103 |
| BID-12 | Leader raises own maximum | R2.5 | P2 | No pass that counts | 5/11 11:00 am, Stephanie | rc1 | pass | Pass was on rc1. Maximum bids and bid steps both changed in rc2. | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. |   |
| BID-13 | Reserve is reached | R2.6 | P1 | Pass counts | 5/18 9:55 am, Stephanie | rc2 | pass | Price went to the \$180 reserve, "Reserve met". Sheet says rc3, but the app log shows rc2 was up that morning. Still counts: nothing it touches has changed since rc2. | Rerun | Thu 5/28, 11:30 am, Stephanie |   |
| BID-14 | Reserve not reached | R2.6 | P2 | No pass that counts | 5/18 10:15 am, Stephanie | rc2 | pass | Sheet says rc3, but the app log shows rc2 was up that morning. The bid panel changed in rc3, so this pass does not count. The grey-button fix (HS-108) has never been checked. | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. Billy checks the grey button (HS-108) during BID-02. | HS-108 |
| BID-15 | Staff take a bid off | R2.7 | P2 | Pass counts | 5/14 10:40 am, Stephanie and Billy | rc2 | pass | Lot T-124: bid taken off, price back to \$60 with the other bidder in front. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| BID-16 | Three bidders, odd amounts | R2.3 | P2 | Pass counts | 5/18 10:40 am, Stephanie and Billy | rc2 | pass | Maximums of 137, 163 and 160: the 163 leads at \$163. Sheet says rc3, log says rc2. Still counts: nothing it touches has changed since rc2. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| CLS-01 | Bid with about two minutes left | R3.2 | P1 | No pass that counts | 5/14 1:20 pm, Billy and Stephanie | rc2 | pass | Pass was on rc2 and was right then. Closing was changed in rc4. Expect it to fail on rc4, because the CLS-02 fault applies to every late bid. | Rerun | Wed 5/27, 10:30 am, Stephanie and Billy | HS-112 |
| CLS-02 | Bid in the last 30 seconds | R3.2 | P1 | Fail | 5/19 1:20 pm, Billy and Stephanie | rc4 | pass | Lot T-139: bid at 1:26:43 with 17 seconds left. Rule R3.2 says it should close three minutes after the bid, 1:29:43. It closed at 1:30:00. The three minutes were added to the old closing time. App log and picture 2 agree. | Rerun | Wed 5/27, 10:00 am, Stephanie and Billy | HS-112 |
| CLS-03 | Bid with more than three minutes left | R3.2 | P1 | Pass counts | 5/19 1:45 pm, Billy | rc4 | pass | Lot T-140: bid with 3:06 left, closing time did not move. | Rerun | Thu 5/28, 11:40 am, Billy |   |
| CLS-04 | Only the one lot moves | R3.2 | P1 | Pass counts | 5/19 2:10 pm, Billy and Stephanie | rc4 | pass | The lots either side closed on time, which is what the case asks. The middle lot (T-142) did not: bid at 2:17:18, closed 2:21:30, should have been 2:20:18. | Rerun | Thu 5/28, 9:40 am, Stephanie and Billy | HS-112 |
| CLS-05 | Lots close 30 seconds apart | R3.1 | P1 | No pass that counts | 5/15 9:30 am, Billy | rc2 | pass | Pass was on rc2. Closing changed in rc4. | Rerun | Thu 5/28, 11:10 am, Billy |   |
| CLS-06 | Reserve not met at close | R3.4 | P1 | No pass that counts | 5/15 10:15 am, Billy | rc2 | pass | Pass was on rc2. Closing changed in rc4. | Rerun | Thu 5/28, 10:40 am, Billy |   |
| CLS-07 | Winner and price at close | R3.4 | P1 | Pass counts | 5/19 2:45 pm, Billy and Stephanie | rc4 | pass | Lot T-144: sold at \$245, matches the last price on the page. | Rerun | Thu 5/28, 10:10 am, Stephanie and Billy |   |
| INV-01 | Premium, small lot | R4.1 | P1 | No pass that counts | 5/18 10:05 am, Martha | rc2 | pass | Sheet says rc3, but the app log shows rc2 was up that morning. Premium changed in rc3 and rounding in rc4. | Rerun | Wed 5/27, 2:05 pm, Martha |   |
| INV-02 | Premium at \$5,000 | R4.1 | P2 | No pass that counts | 5/18 10:35 am, Martha | rc2 | pass | Sheet says rc3, but the app log shows rc2 was up that morning. Premium changed in rc3 and rounding in rc4. | Rerun | Wed 5/27, 3:30 pm, Martha |   |
| INV-03 | Premium over \$5,000 | R4.1 | P1 | No pass that counts | 5/18 10:20 am, Martha | rc2 | fail | The fail was on rc2, before the fix went on: picture 1 says "build 3.0.0-rc2" at the foot of the page. The fix looks good: on rc4, invoice STG-5047 (\$6,200 lot) has premium \$1,316.00, which is right. The case itself has not been run on rc3 or rc4. | Rerun | Wed 5/27, 1:00 pm, Martha | HS-107 |
| INV-04 | Ohio tax | R4.2 | P1 | No pass that counts | 5/18 2:45 pm, Martha | rc3 | pass | Pass was on rc3. Rounding changed in rc4 and now rounds tax down. Expect \$25.21 on rc4 instead of \$25.22. | Rerun | Wed 5/27, 1:15 pm, Martha | HS-118 |
| INV-05 | Kentucky tax, several lots | R4.2 | P1 | No pass that counts | 5/18 3:00 pm, Martha | rc3 | fail | The site was right. Rule R4.2 rounds each lot, then adds: 6.22 + 10.61 + 22.69 + 4.76 = \$44.28. The \$44.29 comes from working out tax on the whole invoice at once. That was rc3, though. Rounding changed in rc4 and the same invoice would now come to \$44.27. | Rerun | Wed 5/27, 1:35 pm, Martha | HS-111, HS-118 |
| INV-06 | Indiana tax | R4.2 | P1 | No pass that counts | 5/18 3:25 pm, Martha | rc3 | pass | Pass was on rc3. Rounding changed in rc4. | Rerun | Wed 5/27, 2:50 pm, Martha | HS-118 |
| INV-07 | Resale certificate | R4.2 | P1 | No pass that counts | 5/18 3:40 pm, Martha | rc3 | pass | Pass was on rc3. Rounding changed in rc4, and tax uses it. | Rerun | Wed 5/27, 3:10 pm, Martha |   |
| INV-08 | Other states | R4.2 | P2 | No pass that counts | 5/18 3:55 pm, Martha | rc3 | pass | Pass was on rc3. Rounding changed in rc4, and tax uses it. | Rerun | Wed 5/27, 3:40 pm, Martha |   |
| INV-09 | One invoice for the whole sale | R4.3 | P1 | No pass that counts | 5/18 4:10 pm, Martha | rc3 | pass | Pass was on rc3. Rounding changed in rc4. Expect tax on some lines to be a penny short on rc4. | Rerun | Wed 5/27, 2:20 pm, Martha | HS-118 |
| INV-10 | Pay an invoice by card | R4.4 | P1 | Pass counts | 5/20 10:20 am, Billy | rc4 | pass | Charge of \$190.69 matches the invoice, and the gateway agrees. The invoice total itself is a penny short (should be \$190.70): see HS-118. | Switched off | Card payment is off when the sale opens. Run the week of June 1, after HS-117 is fixed. | HS-118 |
| INV-11 | Pay on a slow connection | R4.4 | P1 | Fail | 5/20 10:30 am, Billy | rc4 | pass | Charged twice. The card gateway has two good charges of \$381.39 for invoice STG-5044, at 10:32:32 and 10:33:14, and neither was refunded. The invoice page only says Paid, so it could not be seen from there. | Switched off | Card payment is off when the sale opens. Run the week of June 1, after HS-117 is fixed. | HS-117 |
| INV-12 | Card is declined | R4.4 | P2 | Pass counts | 5/20 10:45 am, Billy | rc4 | pass | Gateway shows one declined and one good charge on STG-5045. | Switched off | Card payment is off when the sale opens. Run the week of June 1 with INV-10 and INV-11. |   |
| INV-13 | Invoice over \$5,000 | R4.4 | P2 | Pass counts | 5/20 11:00 am, Billy | rc4 | pass | Invoice of \$8,102.24: no card button, wire details shown. | Switched off | Card payment is off when the sale opens. Run the week of June 1 with INV-10 and INV-11. |   |
| INV-14 | Refund | R4.6 | P3 | Pass counts | 5/20 11:10 am, Billy | rc4 | pass | Gateway shows \$98.63 refunded in full on STG-5049. | Switched off | Card payment is off when the sale opens. Run the week of June 1 with INV-10 and INV-11. |   |
| NTF-01 | Outbid email arrives in time | R5.1 | P1 | No pass that counts | 5/18 9:40 am, Stephanie | rc2 | pass | Sheet says rc3, but the app log shows rc2 was up that morning. Email changed in rc3. Good sign: all 11 outbid emails since rc3 went back on went out within 11 seconds, one each. | Not rerun | No time for it as its own case. Read the times off the mail log after Wednesday's two-person bidding cases. That is evidence, not a run. |   |
| NTF-02 | One email for each outbid | R5.2 | P2 | Pass counts | 5/18 3:30 pm, Billy | rc3 | pass | One email, on rc3. The mail log agrees. Email has not changed since. | Carries over | Nothing it touches changes in rc5. | HS-109 |
| NTF-03 | Winner email | R5.3 | P1 | Pass counts | 5/19 9:10 am, Billy | rc3 | pass | Three winner emails sent, link works. Email has not changed since rc3. | Carries over | Nothing it touches changes in rc5. |   |
| NTF-04 | No email when raising own maximum | R5.2 | P3 | Never run | None | none | not done | Nobody has run it. | Not rerun | Still never run. P3, no hours left. |   |
| ACC-01 | Scanner on the lot page | R6.1 | P2 | No pass that counts | 5/18 4:45 pm, Stephanie | rc3 | pass | Pass was on rc3. The button color changed in rc4. Expect the scanner to flag it now (HS-121). | Not rerun | No pass on rc4 either. rc5 changes parts it uses. No hours left. | HS-121 |
| ACC-02 | Bid with the keyboard only | R6.1 | P1 | Fail | 5/19 2:30 pm, Stephanie | rc4 | pass | "Watch this lot" and "Shipping info" are completely hidden behind the bottom bar when you tab to them (picture 3). WCAG 2.2 AA, 2.4.11 Focus Not Obscured, does not allow that. | Rerun | Wed 5/27, 12:00 pm, Stephanie | HS-120 |
| ACC-03 | Outbid while using a screen reader | R6.1 | P1 | Fail | 5/18 4:00 pm, Stephanie and Billy | rc3 | pass | NVDA said nothing when the bidder was outbid. You have to go looking for the banner. WCAG 2.2 AA, 4.1.3 Status Messages, says it has to be announced. | Rerun | Thu 5/28, 9:00 am, Stephanie and Billy | HS-119 |
| ACC-04 | Text contrast | R6.1 | P2 | Fail | 5/19 3:15 pm, Stephanie | rc4 | pass | White on the new green (#2E8B57) measures 4.2 to 1. At 16 px bold it needs 4.5 (WCAG 1.4.3). Everything else in picture 4 passes. | Not rerun | Fix goes into rc5. No hours to measure the whole page again, so the new button color is judged by its numbers. | HS-121 |
| ACC-05 | Countdown clock | R6.1 | P2 | Pass counts | 5/18 4:25 pm, Stephanie | rc3 | fail | The standard makes an exception for a live event and names an auction as the example (WCAG 2.2.1, real-time exception). The clock meets it. What was seen was right; it is not a fault. | Not rerun | rc5 changes parts it uses. No hours left. | HS-114 |
| ACC-06 | Size of the bid buttons | R6.1 | P2 | Pass counts | 5/19 3:40 pm, Stephanie | rc4 | fail | 28 x 28 is enough. AA asks for 24 x 24 (WCAG 2.5.8). 44 x 44 is the AAA figure (2.5.5), which we have not promised. | Not rerun | rc5 changes parts it uses. No hours left. | HS-115 |
| ACC-07 | Zoomed in to 400% | R6.1 | P2 | Pass counts | 5/19 4:00 pm, Stephanie | rc4 | pass | Run on rc4. No notes on the sheet. | Not rerun | rc5 changes parts it uses. No hours left. |   |
| ACC-08 | Sign in and emailed code | R6.1 | P1 | Fail | 5/14 2:30 pm, Stephanie | rc2 | pass | The code box blocks paste and the browser is not offered the code, so it has to be copied by eye. WCAG 2.2 AA, 3.3.8 Accessible Authentication, does not allow that. | Rerun | Wed 5/27, 12:30 pm, Stephanie | HS-122 |
| ACC-09 | Form mistakes are explained | R6.1 | P2 | Pass counts | 5/14 3:00 pm, Stephanie | rc2 | pass | Red words under each box. Sign-up has not changed since rc2. | Not rerun | rc5 changes parts it uses. No hours left. |   |

… (13 more rows in the original file)

**Sheet: Defects**

| Defects, in the order to fix them |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Chidi. Put 1 to 7 in rc5, then look at 8. Put in nothing that is not on this list, and write down every part touched, however small. All seven are needed to open. If any cannot go in, say so before Tuesday. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | When | ID | Severity was | Severity now | Status | Part | Defect | What is wrong | Evidence | What to do | Done when | Cases to rerun |
| 1 | 1. In rc5, by Tuesday 5 pm | HS-112 | Critical | Critical | Reopen | closing | Late bid pushes the close too far | A bid in the last three minutes adds three minutes to the old closing time. It should set the close to three minutes after the bid (R3.2). Lots stay open up to three minutes too long per late bid, so a bid that should be refused can win. | rc4, T-139: bid 1:26:43, closed 1:30:00, should be 1:29:43. T-142: bid 2:17:18, closed 2:21:30, should be 2:20:18. App log "lot.extend", 5/19 17:26:42Z and 18:17:18Z. | New close = time the server took the bid + 3:00. Not close\_was + 3:00. rc2 had this sum right (T-125). Keep the rc4 change that stopped the last-seconds bid being skipped. | A bid at 0:17, one at 2:00 and a second late bid on the same lot each give a close exactly 3:00 after the bid. | CLS-01 to CLS-07 |
| 2 | 1. In rc5, by Tuesday 5 pm | HS-104 | Critical | Critical | Reopen | increments | Bid step is wrong when the price is right on the edge of a band | The site was right in rc1 and the plan was wrong. R2.1 puts \$200 in the \$25 step, so the next bid is \$225. The rc2 change made every band wrong at its edge, and it can make the hammer price wrong too. | rc2, T-112 and T-113: \$200, next bid \$210. T-122: second maximum exactly \$500, price went to \$525, should be \$550. Nothing in increments has changed since. | Take the rc2 compare change back out, on all bands. A band starts at its own lowest price. Plan case BID-07 should read \$225. | Next bid at \$50 is \$60. At \$200, \$225. At \$500, \$550. At \$1,000, \$1,100. At \$2,500, \$2,750. At \$5,000, \$5,500. At \$10,000, \$11,000. Please check all seven yourself before Tuesday; only \$200 and \$500 get tested here. | BID-01, 02, 04, 05, 07 to 11, 13; REG-06 |
| 3 | 1. In rc5, by Tuesday 5 pm | HS-118 | New | Critical | Open | money | Sales tax is rounded down | Since the rc4 tidy-up of the rounding helper, tax is cut off at the cent. R4.2 says nearest cent, half a cent goes up. | Same \$145 lot: tax 13.80 on rc1 (STG-5015), 13.79 on rc4 (STG-5043). 5 of the 9 invoices made on rc4 are a penny short: STG-5043, 5044, 5045, 5047, 5049. | Put rc3's helper back. Leave the tax code alone: each lot rounded, then added, is right. | \$145 Ohio gives 13.80. \$290 Ohio gives 27.60. \$205 Kentucky gives 15.01. \$6,200 Ohio gives 586.25. | INV-01 to INV-09 |
| 4 | 1. In rc5, by Tuesday 5 pm | HS-119 | New | Serious | Open | bidbox | Screen reader is not told about being outbid | The red banner appears but NVDA says nothing. Breaks R6.1 (WCAG 2.2 AA, 4.1.3 Status Messages). This is the one a blind bidder most needs. | ACC-03, rc3, 5/18 4:00 pm. The bid panel has not changed since. | Put the banner text in a live region that is already on the page when it loads (role="alert", or aria-live="assertive"). Include the new price. Announce once per outbid, and keep the ticking clock out of it. | With NVDA on and focus left in the bid box, it says "You've been outbid" and the price by itself. | ACC-03 |
| 5 | 1. In rc5, by Tuesday 5 pm | HS-120 | New | Serious | Open | bidbox | Bottom bar hides what the keyboard is on | Tabbing to "Watch this lot" or "Shipping info" puts them completely behind the sticky bar. Breaks R6.1 (WCAG 2.2 AA, 2.4.11 Focus Not Obscured). | ACC-02, rc4, 5/19 2:30 pm, and picture 3. | Set scroll-padding-bottom on the page to the height of the bar, or a little more. | Every control is in view when you tab to it, at desktop and phone width. | ACC-02 |
| 6 | 1. In rc5, by Tuesday 5 pm | HS-121 | New | Serious | Open | theme | New green on the Bid button is too light for white text | White on #2E8B57 is 4.2 to 1. It needs 4.5 at 16 px bold. Breaks R6.1 (WCAG 2.2 AA, 1.4.3 Contrast). Came in with HS-113. | ACC-04, rc4, 5/19, picture 4. Worked out from the color numbers. | Darken it. #267A4B is close to the same green and gives 5.29. Change it on the main button and in the bottom bar. | White text on the new color is 4.5 or better. Send Katherine the color, since she picked this one. | ACC-04, ACC-01 |
| 7 | 1. In rc5, by Tuesday 5 pm | HS-122 | New | Serious | Open | accounts | Sign-up code has to be typed by eye | The box blocks paste and the browser is not offered the code. Breaks R6.1 (WCAG 2.2 AA, 3.3.8 Accessible Authentication). | ACC-08, rc2, 5/14 2:30 pm. Sign-up has not changed since. | Allow paste. Add autocomplete="one-time-code". Keep treating the code as text, so zeros in front survive (HS-101). Touch nothing else in sign-up. | Code can be pasted. A code starting with 0 still works. | REG-01, ACC-08, REG-06 |
| 8 | 1. In rc5, by Tuesday 5 pm | HS-123 | New | Serious | Open | Not known. Plan lists proxy | Bids are slow with 150 bidders on | R8.1 needs 95 of 100 bids answered in 1.0 second. With 150 on it was 89 of 100. With 100 on it was 99 of 100. The 0.83 s in the notes is every request at every step, not bids at 150. | loadtest\_0519.csv, POST rows, bidders\_on = 150: 425 of 476 within 1.0 s, 95th percentile 1.23 s, slowest 3.19 s. | Look for the cause after the seven above are in. Change something only if it is small and you are sure of it. If not, leave it and say so on Tuesday. A slow bid is better than a wrong one. | Load script Tuesday evening: POST rows at 150 only, 95% or more within 1.0 s, errors under 1 in 200. | PERF-01, PERF-02 |
| 9 | 2. Week of June 1 | HS-117 | Minor | Critical | Open. Switch pay\_online off before opening | checkout | Pressing Pay twice charges the card twice | On a slow line the page gave up after 25 seconds. The first charge had already gone through. The second press charged it again. Breaks R4.4: one invoice, one charge. | Gateway: two good charges of \$381.39 on STG-5044, 14:32:32Z and 14:33:14Z, neither refunded. App log: pay.timeout 14:32:54Z. | Keep it out of rc5: nobody has hours to test it before the sale. Use one gateway idempotency key per invoice. Turn the button off while waiting. After a timeout, ask the gateway what happened before offering Pay again. | Slow 3G, Pay pressed twice: one charge in the gateway, seen by Martha. Only then switch pay\_online back on. | INV-10 to INV-14, and the pay step on each browser |
| 10 | 3. No work, just recheck | HS-107 | Critical | Critical | Fixed, to be checked | premium | Premium over \$5,000 | No more work. The 5/18 recheck was done while rc2 was on staging, before the fix was there. | Picture 1 footer says rc2. On rc4, STG-5047: \$6,200 lot, premium \$1,316.00, which is right. | Nothing. Do not change the premium code. | \$7,400 lot gives \$1,532.00. | INV-03 |
| 11 | 3. No work, just recheck | HS-108 | Moderate | Moderate | Fixed, to be checked | bidbox | Bid button stays grey after a bad amount is corrected | Fixed in rc3, never checked. | Run sheet 5/18 10:15 am: "didn't try the grey button thing". rc2 was up then anyway. | Nothing. | Button comes back once the amount is corrected. Billy looks at this during BID-02. | BID-14 |
| 12 | 4. Not a fault, close | HS-111 | Critical | None | Close, not a fault | tax | Kentucky tax "a penny short" | The site is right. R4.2 rounds each lot and then adds. | 6.22 + 10.61 + 22.69 + 4.76 = \$44.28 (STG-5026, rc3). | Do not "fix" this. HS-118 is the real rounding fault. | INV-05 gives \$44.28. | INV-05 |
| 13 | 4. Not a fault, close | HS-114 | Serious | None | Close, not a fault | bidbox | Countdown cannot be paused | WCAG 2.2.1 makes an exception for real-time events and gives an auction as the example. | ACC-05, rc3, 5/18 4:25 pm. | Nothing. |   | ACC-05 |
| 14 | 4. Not a fault, close | HS-115 | Serious | None | Close, not a fault | bidbox | Plus and minus buttons are 28 x 28 | AA needs 24 x 24 (WCAG 2.5.8). 44 x 44 is the AAA figure. | ACC-06, rc4, picture 5. | Nothing now. Bigger would be kinder on a phone; think about it after the sale. |   | ACC-06 |
| 15 | 5. Leave until after the sale | HS-105 | Minor | Minor | Open | catalog | Phone photos come in sideways | Turn them before loading. | ADM-01, rc1. | Leave it. Changing the catalog would undo the passes on ADM-04 and PERF-03. |   | ADM-01 |
| 16 | 5. Leave until after the sale | HS-110 | Minor | Minor | Open | theme | Logo blurry on iPhone | Looks only. | DEV-05, rc4. | Leave it. |   | DEV-05 |
| 17 | 5. Leave until after the sale | HS-116 | Minor | Minor | Open | bidbox | Clock wraps to two lines in Firefox | Looks only. | DEV-03, rc3. | Leave it. |   | DEV-03 |
| 18 | 6. Already closed | HS-101 | Serious | Closed | Closed | accounts | Sign-up code starting with 0 refused | Fixed in rc2. | REG-01, rc2. | Nothing. See HS-122: keep zeros working. |   | REG-01 |
| 19 | 6. Already closed | HS-102 | Minor | Closed | Closed | accounts | "Adress" on the register page | Fixed in rc2. | Defect log. | Nothing. |   |   |
| 20 | 6. Already closed | HS-103 | Critical | Closed | Closed | proxy | Two equal maximums, second bidder won | Fixed in rc2. | BID-11, rc2, T-113. | Nothing. |   | BID-11 |
| 21 | 6. Already closed | HS-106 | Moderate | Closed | Closed | catalog | Search missed lot numbers with a dash | Fixed in rc3. | ADM-04, rc3. | Nothing. |   | ADM-04 |
| 22 | 6. Already closed | HS-109 | Moderate | Closed | Closed | notify | Two outbid emails each time | Fixed in rc3. Emails sent twice on the morning of 5/18 were from rc2. | NTF-02, rc3, and the mail log. | Nothing. |   | NTF-02 |
| 23 | 6. Already closed | HS-113 | Minor | Closed | Closed | theme | Bid button green looked muddy | Changed in rc4, but the new green is too light. See HS-121. | ACC-04, rc4. | See HS-121. |   |   |
| HS-118 to HS-123 are new numbers given here. Severity follows ground rules 4 to 6 in the test plan. Times ending in Z are UTC; all others are Cincinnati time. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Wednesday and Thursday, case by case |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All on rc5, with card payment (pay\_online) and reminder emails (closing\_soon) switched off. Before each case, read the build number at the foot of the page and write it down. If it is not rc5, stop. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Start | End | Minutes | Case | What it checks | Priority | Tester | Second tester | Set-up | A pass looks like | Build seen | Pass or fail | What you saw |
| 2026-05-26 | 19:00 | 20:30 | 90 | PERF-01 | Bids are answered quickly | P1 | Chidi |   | Load script up to 150 bidders, rc5 | At 150 bidders, at least 95% of bids (POST rows only) answered in 1.0 s or less. |   |   |   |
| 2026-05-26 | 19:00 | 20:30 | 0 | PERF-02 | Bids do not error out | P1 | Chidi |   | Same run | At 150 bidders, fewer than 1 bid in 200 fails with a server error. |   |   |   |
| 2026-05-26 | 19:00 | 20:30 | 0 | PERF-03 | Lot pages load quickly | P2 | Chidi |   | Same run | At 150 bidders, at least 95% of lot pages back in 2.0 s or less. |   |   |   |
| 2026-05-27 | 09:00 | 09:15 | 15 | REG-01 | Register a new bidder | P1 | Stephanie |   | Chrome on Windows. Paste the code this time (HS-122). Keep the account for REG-06. | Code accepted, account made and signed in. |   |   |   |
| 2026-05-27 | 09:15 | 09:25 | 10 | BID-07 | Next bid when the price is right on \$200 | P1 | Stephanie |   | Chrome on Windows | At \$200 the next lowest bid is \$225. The plan says \$210; go by the rules. |   |   |   |
| 2026-05-27 | 09:25 | 09:50 | 25 | BID-05 | Steps from \$50 up to \$2,500 | P1 | Stephanie |   | Chrome on Windows | \$130, \$345, \$750 and \$1,600. |   |   |   |
| 2026-05-27 | 09:50 | 10:00 | 10 | BID-04 | Steps under \$50 | P1 | Stephanie |   | Chrome on Windows | \$15, then \$20. |   |   |   |
| 2026-05-27 | 10:00 | 10:30 | 30 | CLS-02 | Bid in the last 30 seconds | P1 | Stephanie | Billy | Write down the clock time of the bid to the second. If time allows, bid late again on the same lot. | Lot closes three minutes after the bid, not three minutes after the old close. A second late bid moves it again. |   |   |   |
| 2026-05-27 | 10:30 | 11:00 | 30 | CLS-01 | Bid with about two minutes left | P1 | Stephanie | Billy | Write down the clock time of the bid to the second. | Clock goes to 3:00. If it goes to about 5:00, that is the rc4 fault. |   |   |   |
| 2026-05-27 | 11:00 | 11:15 | 15 | BID-09 | Lower bid against a maximum, bigger lot | P1 | Stephanie | Billy | Billy on his iPhone | A in front at \$550. |   |   |   |
| 2026-05-27 | 11:15 | 11:30 | 15 | BID-11 | Two equal maximums | P1 | Stephanie | Billy | Billy on his iPhone | A in front at \$450. B told they are outbid. |   |   |   |
| 2026-05-27 | 11:30 | 11:45 | 15 | BID-08 | Lower bid against a maximum | P1 | Stephanie | Billy | Billy on his iPhone | A in front at \$325. |   |   |   |
| 2026-05-27 | 11:45 | 12:00 | 15 | BID-10 | Not enough room for a full step | P1 | Stephanie | Billy | Billy on his iPhone | A in front at \$310, not more. |   |   |   |
| 2026-05-27 | 12:00 | 12:30 | 30 | ACC-02 | Bid with the keyboard only | P1 | Stephanie |   | Keyboard only. Tab through every control. | Every control can be seen when you are on it, including Watch this lot and Shipping info. |   |   |   |
| 2026-05-27 | 12:00 | 12:50 | 50 | DEV-06 | Chrome, Android phone | P1 | Billy |   | Hector's Galaxy, Chrome. Ask him for it at noon. | Sign in, search, bid, get outbid, open the invoice. All works and looks right. Card button should be missing. |   |   |   |
| 2026-05-27 | 12:30 | 12:50 | 20 | ACC-08 | Sign in and emailed code | P1 | Stephanie |   | Keyboard only | Code can be pasted, or the browser offers it. |   |   |   |
| 2026-05-27 | 12:50 | 13:00 | 10 | BID-01 | First bid on a lot | P1 | Stephanie |   | Chrome on Windows | Price \$100, bidder in front. |   |   |   |
| 2026-05-27 | 12:50 | 13:00 | 10 | BID-02 | Bid under the lowest allowed | P1 | Billy |   | After the refusal, correct the amount to \$160 (checks HS-108 at the same time). | \$155 refused, lowest is \$160. Bid button comes back once the amount is corrected. |   |   |   |
| 2026-05-27 | 13:00 | 13:15 | 15 | INV-03 | Premium over \$5,000 | P1 | Martha |   | Look at the foot of the page first: it must say rc5. | Premium \$1,532.00. |   |   |   |
| 2026-05-27 | 13:15 | 13:35 | 20 | INV-04 | Ohio tax | P1 | Martha |   |   | Premium \$58.30, tax \$25.22, total \$348.52. |   |   |   |
| 2026-05-27 | 13:35 | 14:05 | 30 | INV-05 | Kentucky tax, several lots | P1 | Martha |   | Same four lots: \$85, \$145, \$310, \$65. Tax each lot, round, then add. | Tax 6.22 + 10.61 + 22.69 + 4.76 = \$44.28. Total \$782.38. |   |   |   |
| 2026-05-27 | 14:05 | 14:20 | 15 | INV-01 | Premium, small lot | P1 | Martha |   |   | Premium \$74.80. |   |   |   |
| 2026-05-27 | 14:20 | 14:50 | 30 | INV-09 | One invoice for the whole sale | P1 | Martha |   | Same five lots: \$45, \$120, \$75, \$360, \$1,150, Ohio. Check there is no card button and it says to call or send a check. | One invoice, five lines. Tax \$166.53, total \$2,301.53. |   |   |   |
| 2026-05-27 | 14:50 | 15:10 | 20 | INV-06 | Indiana tax | P1 | Martha |   |   | Premium \$90.20, tax \$35.01, total \$535.21. |   |   |   |
| 2026-05-27 | 15:10 | 15:30 | 20 | INV-07 | Resale certificate | P1 | Martha |   |   | No tax. Certificate number prints. |   |   |   |
| 2026-05-27 | 15:30 | 15:40 | 10 | INV-02 | Premium at \$5,000 | P2 | Martha |   |   | Premium \$1,100.00. |   |   |   |
| 2026-05-27 | 15:40 | 15:55 | 15 | INV-08 | Other states | P2 | Martha |   |   | No tax. |   |   |   |
| 2026-05-28 | 09:00 | 09:40 | 40 | ACC-03 | Outbid while using a screen reader | P1 | Stephanie | Billy | Stephanie on NVDA, Billy outbids her. Do not go looking for the banner. | NVDA says you have been outbid without being asked. |   |   |   |
| 2026-05-28 | 09:40 | 10:10 | 30 | CLS-04 | Only the one lot moves | P1 | Stephanie | Billy | Write down the clock time of the bid to the second. | Lots either side close on time. Middle lot closes three minutes after its bid. |   |   |   |
| 2026-05-28 | 10:10 | 10:40 | 30 | CLS-07 | Winner and price at close | P1 | Stephanie | Billy | Once it closes, try one more bid from a page left open (rule R3.3). | Winner and price match the page. The bid after the close is refused. |   |   |   |
| 2026-05-28 | 10:40 | 11:30 | 50 | DEV-04 | Safari, Mac | P1 | Stephanie |   | Katherine's iMac, Safari | Sign in, search, bid, get outbid, open the invoice. All works and looks right. Card button should be missing. |   |   |   |
| 2026-05-28 | 10:40 | 11:10 | 30 | CLS-06 | Reserve not met at close | P1 | Billy |   |   | Lot shows Passed, no winner. |   |   |   |
| 2026-05-28 | 11:10 | 11:40 | 30 | CLS-05 | Lots close 30 seconds apart | P1 | Billy |   |   | Six lots, 30 seconds apart. |   |   |   |
| 2026-05-28 | 11:30 | 11:45 | 15 | BID-13 | Reserve is reached | P1 | Stephanie |   |   | Price goes to the reserve, \$180. "Reserve met". |   |   |   |
| 2026-05-28 | 11:40 | 12:00 | 20 | CLS-03 | Bid with more than three minutes left | P1 | Billy |   | Bid with a little over 3:00 left. | Closing time does not move. |   |   |   |
| 2026-05-28 | 11:45 | 11:55 | 10 | REG-06 | New bidder limit | P1 | Stephanie |   | Use the account made in REG-01. | \$2,600 refused. Message gives the \$2,500 limit. |   |   |   |
| Hours: booked against what people have |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | From | To | Has (min) | Person | Booked (min) | Spare (min) |   |   |   |   |   |   |   |
| 2026-05-27 | 09:00 | 13:00 | 240 | Stephanie | 240 | 0 |   |   |   |   |   |   |   |
| 2026-05-27 | 10:00 | 13:00 | 180 | Billy | 180 | 0 |   |   |   |   |   |   |   |
| 2026-05-27 | 13:00 | 16:00 | 180 | Martha | 175 | 5 |   |   |   |   |   |   |   |
| 2026-05-28 | 09:00 | 12:00 | 180 | Stephanie | 175 | 5 |   |   |   |   |   |   |   |
| 2026-05-28 | 09:00 | 12:00 | 180 | Billy | 180 | 0 |   |   |   |   |   |   |   |
| All |   |   | 960 |   | 950 | 10 |   |   |   |   |   |   |   |
| Bring: Hector's Galaxy at noon Wednesday; Katherine's iMac by 10:40 Thursday. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alan reads the mail log Wednesday afternoon: every outbid email from the two-person cases sent within 60 seconds, one each (stands in for NTF-01). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| There is no time for second tries. Report a fail to Katherine the moment it is seen; do not wait for Thursday. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not on this schedule: DEV-01, DEV-05, NTF-01, 18 P2 cases and 3 P3 cases, for lack of hours; five cases rc5 does not touch; and INV-10 to INV-14, which wait for the card fix. The Results tab gives the reason for each. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of June 1, after HS-117 is fixed and before invoices go out Monday, June 8: INV-10, 11, 12, 13 and 14 (90 minutes, Martha watching the card gateway), then the pay step on each browser. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Counts and key**

| Counts on rc4, and what the words mean |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are worked out from the Results tab. |   |   |   |   |   |   |   |
| Priority | Cases | Pass counts | Fail | No pass that counts | Never run | Needed to open | Short by |
| P1 | 40 | 18 | 8 | 12 | 2 | 40 | 22 |
| P2 | 25 | 15 | 1 | 9 | 0 | 23 | 8 |
| P3 | 5 | 2 | 0 | 1 | 2 | none | none |
| All | 70 | 35 | 9 | 22 | 4 |   |   |
| From 63 passes on the run sheets to 35 that count |   |   |   |   |   |   |   |
| 63 | Passed on the sheets |   |   |   |   |   |   |
| -9 | Evidence shows a fail |   |   |   |   |   |   |
| -1 | Wrong kind of phone (DEV-06) |   |   |   |   |   |   |
| -20 | Out of date: a part it uses changed after the run |   |   |   |   |   |   |
| 2 | Marked fail, but meets the standard (ACC-05, ACC-06) |   |   |   |   |   |   |
| 35 | Pass counts on rc4 |   |   |   |   |   |   |
| What the words mean |   |   |   |   |   |   |   |
| Pass counts | Passed on rc4, or on an earlier build with nothing it uses changed since (ground rule 2 in the test plan). |   |   |   |   |   |   |
| Fail | The evidence shows the site breaks the rule on rc4, whatever the sheet says. |   |   |   |   |   |   |
| No pass that counts | Was run, but something it uses changed afterward. Not known to be broken; not known to work. |   |   |   |   |   |   |
| Never run | Nobody has run it, or not on the right device. |   |   |   |   |   |   |
| Build really on | From the app log. On Monday 5/18 rc2 was on the test site from 8:55 am to 2:20 pm. Seven runs that morning were written down as rc3: NTF-01, BID-13, BID-14, BID-16, INV-01, INV-02, INV-03. |   |   |   |   |   |   |
| Rerun | On the Schedule tab. |   |   |   |   |   |   |
| Carries over | Nothing it uses changes in rc5, so the pass still counts. |   |   |   |   |   |   |
| Not rerun | Will have no pass that counts on rc5 when the decision is made. |   |   |   |   |   |   |
| Switched off | Card payment is off at opening, so bidders cannot reach it. |   |   |   |   |   |   |
| rc5 assumes | Changes to bid steps, closing, rounding, bid panel, colors and sign-up only. If anything else changes, more cases need rerunning. |   |   |   |   |   |   |
