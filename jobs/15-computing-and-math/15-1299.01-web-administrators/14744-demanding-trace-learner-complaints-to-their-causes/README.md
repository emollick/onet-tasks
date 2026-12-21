# Trace learner complaints to their causes

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14744

> **O\*NET task:** Gather, analyze, or document user feedback to locate or resolve sources of problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The learners in this assignment, their e-mail addresses and everything said about them are invented. The files that the AI worked with had 253 addresses at real mail providers, and one of those could belong to a real person by chance. So in this copy they end in `.example` (`@gmail.example`). Nothing else in the files was changed.

| What was asked | Sort three months of customer complaints about a training website, find what is behind them, and say whom to contact and what to fix first. |
|:---|:---|
| Employer (invented) | Cross Timbers Water Training, Dallas, TX |
| To hand over | Two-page Word memo, Excel workbook, and Word problem write-up for the developer |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 22) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Samantha Harrison <samantha@crosstimberswater.com>  
> **To:** Web Administrator  
> **Date:** Friday, December 11, 2026, 8:14 AM  
> **Subject:** FW: What is wrong with the website
>
> Victoria's note is below. This is yours. I need it by 9:00 Monday morning, the 14th.
>
> Everything anyone has told us since September 1 is in the folder: help form, help@ mailbox, Opal's phone log, the course survey. Piotr added the sign-in, payment, enrollment, class and learner exports, his notes on how the portal works, and an email about his hours.
>
> Send me three things:
>
> 1. **A memo to Victoria, Word, two pages at most.** What people are running into, how many people each problem has hit, what is behind it, and how sure you are. Answer her question about the old design. Say what Piotr should spend his hours on before the 18th and what we do in the meantime about the rest.
>
> 2. **An Excel workbook.** One sheet with every message, who it is from and what was behind it. One sheet with the people we need to contact, in the order we should contact them, and what we do or say for each. Opal will work straight down that one.
>
> 3. **A problem write-up for Piotr, Word.** One entry per problem, so he can see it happen for himself and get to work. He won't be calling customers.
>
> Don't contact any customers yourself. Opal will do that once I've seen the list.
>
> Samantha Harrison  
> Operations Manager  
> Cross Timbers Water Training, Dallas
>
> ---
>
> **From:** Victoria Miller <victoria@crosstimberswater.com>  
> **To:** Samantha Harrison  
> **Date:** Thursday, December 10, 2026, 6:52 PM  
> **Subject:** What is wrong with the website
>
> Samantha,
>
> I had two more people tell me today that the website is broken. Before the new design I heard about this maybe once a week. Now it's every day, and it's December, when half our people are trying to finish hours before their licenses run out.
>
> I'm ready to have Piotr put the old design back. Tell me if that's the right call.
>
> Nathan thinks people are double-clicking. The survey says 4.7 out of 5, so somebody is happy. Opal says she answers everything that comes into help@ the same day or the next. I'd like to know what is really going on, from what people have told us, not what we think.
>
> Victoria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bryant\_hours.eml](inputs/bryant_hours.eml) · email, 2 KB
- [classes\_feed.json](inputs/classes_feed.json) · JSON data, 7 KB
- [course\_survey.csv](inputs/course_survey.csv) · CSV table, 4 KB
- [enrollments.csv](inputs/enrollments.csv) · CSV table, 15 KB
- [help\_form\_export.csv](inputs/help_form_export.csv) · CSV table, 21 KB · changed for this repository, see above
- [help\_mailbox.mbox](inputs/help_mailbox.mbox) · MBOX file, 86 KB · changed for this repository, see above
- [learners.csv](inputs/learners.csv) · CSV table, 49 KB · changed for this repository, see above
- [payments\_cardlane.csv](inputs/payments_cardlane.csv) · CSV table, 43 KB · changed for this repository, see above
- [phone\_log\_fall\_2026.xlsx](inputs/phone_log_fall_2026.xlsx) · Excel workbook, 10 KB · changed for this repository, see above
- [portal\_notes.docx](inputs/portal_notes.docx) · Word document, 39 KB
- [signin\_links.csv](inputs/signin_links.csv) · CSV table, 841 KB · changed for this repository, see above

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Victoria.docx](output/Memo_to_Victoria.docx) · Word document, 40 KB
- [Problem\_write-up\_for\_Piotr.docx](output/Problem_write-up_for_Piotr.docx) · Word document, 44 KB
- [Website\_messages\_and\_contact\_list.xlsx](output/Website_messages_and_contact_list.xlsx) · Excel workbook, 65 KB · changed for this repository, see above

Memo\_to\_Victoria.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Victoria.docx, page 1" width="300"></a>

Problem\_write-up\_for\_Piotr.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Problem_write-up_for_Piotr.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Samantha,
>
> The memo to Victoria, the workbook and the write-up for Piotr are done. **Some of this can't wait until Monday at 9:00**, because a class starts that morning.
>
> **Today, if you can**
> - **Fix the calendar.** Monday's Wastewater Collection class shows as Sunday the 13th, and 17 people are booked. Typing a start time into the class record corrects it. Six classes need this; they are on the Class rosters sheet. Please confirm the times with Nathan and Roy.
> - **Approve numbers 1 to 9 on the contact list** so Opal can start:
>   - Jolene Crump paid \$285 for Monday's class and isn't enrolled.
>   - Sherry Kubala paid on November 12, has no course, and her license runs out on the 18th. She wrote three times and none of it reached help@.
>   - Jennifer Moretti's license runs out on the 19th and she is still locked out.
>
> **What we found**
> - **Old design:** don't put it back. It takes 6 of Piotr's 10 hours and fixes only the calendar and the certificate button. The office can work around both.
> - **Sign-in:** mail filters at seven employers use up our links before people can click them. This has hit 65 people. It is not double-clicking.
> - **Payments:** since November 2, every payment where the bank asked the buyer to approve it has failed to add the course. That is 17 people, and 8 of them never told us.
> - **Piotr's hours:** the help form, then sign-in, then checkout, for 9.5 hours in all.
>
> **What I need from you**
> 1. Will you refund \$1,220 in double charges to six people? The order numbers are on the list.
> 2. Have you already added Billy Mitchell, Amparo Rios or Kyle Wisnieski? Opal's notes say they were passed to you, but the December 10 records show no course for any of them.
> 3. Will hours still go to the state on Friday, December 25? I assumed yes. If not, people whose licenses run out December 27 to 31 need to finish by the 17th.
> 4. Will we pay Gloria Zamarripa's mileage? She drove to Waxahachie a day early because of the calendar.
> 5. What do we do for people whose reading time the course clock missed? The memo asks Victoria to settle the clock rule with Nathan.
>
> **Also**
> - Brenda Tran's October 13 message has a full card number in it. I took it out of the workbook. Please delete it from help@; I've asked Piotr to delete the stored copy.
> - I worked from the exports, not the live site, so Piotr's write-up starts each problem with steps to see it happen.
> - I haven't contacted any customers.
>
> Files are in output/:
> - Memo_to_Victoria.docx
> - Website_messages_and_contact_list.xlsx
> - Problem_write-up_for_Piotr.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 3 |
| Without it | 41 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The diagnosis, the advice on the old design and the developer's priorities are sound and usable. A few deadline and follow-up gaps could cost customers their license hours or leave them unanswered, but they are quick to fix.
  - Tell Victoria the lost-hours decision is needed well before December 31, when Dale Hutto's license expires, not January 4, and match this in his contact entry. (10 minutes)
  - Confirm whether hours will be reported to the state on Christmas Day, then correct the finish-by dates and wording for the five people relying on that report. (15 minutes)
  - Arrange for someone to retrieve and answer Yahoo, AOL and Ymail help messages sent after the December 9 export until the fix, and correct the developer's "nothing needs resending" line. (10 minutes)
  - Add Crystal Zapata to the contact list, since she was promised a price for a nine-person class and no answer is recorded. (5 minutes)
- **41 minutes** (counts). The diagnosis, the advice on the old design and the repair plan are sound and well evidenced. A few gaps could cost customers their license dates or leave them unanswered, so those need quick corrections first.
  - Confirm whether the weekly hours report goes to the state on Christmas Day, then correct the finish-by dates or add a warning for the five people relying on it. (15 minutes)
  - Tell Victoria in the memo that Dale Hutto's license expires December 31, so the decision on his lost course hours is needed well before then, not January 4. (6 minutes)
  - Ask Piotr to pull any Yahoo, AOL and Ymail help messages sent between the December 9 export and his repair, and have the office answer them. (6 minutes)
  - Add to the contact list the seven people who complained about dead sign-in links but were left off, so they hear when it is fixed. (10 minutes)
  - Add Crystal Zapata to the contact list, since she was promised a price for a nine-person class and no reply is recorded. (4 minutes)
- **48 minutes**. The diagnosis, the advice against restoring the old design and the developer's plan are sound and well evidenced. But a few gaps touch license deadlines and leave customers unanswered, so short corrections are needed before it goes out.
  - In the memo, ask Victoria to decide about lost course hours well before December 31, because Dale Hutto's license expires that day, and match the date in the other files. (10 minutes)
  - Confirm whether the state report will go out on Christmas Day, then correct the finish-by dates and wording for the people whose licenses expire December 27 to 31. (15 minutes)
  - Have Piotr send any Yahoo, AOL and Ymail help messages stored since the December 9 export, and correct the line saying nothing needs resending. (8 minutes)
  - Add to the contact list the seven people who complained about dead sign-in links, and Crystal Zapata, who is still owed a class price. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo asks for a decision on lost course hours "before January 4". Dale Hutto, who lost hours to the faulty clock, has a license that expires December 31. The decision is needed before then, and the memo does not say so. *(reasoning or advice)*
2. Five people whose licenses expire December 27 to 31 are told to finish by December 23, relying on a state report on Friday, December 25. That is Christmas Day. The list should warn of this and have someone confirm the report will go. *(reasoning or advice)*
3. Seven people who complained about dead sign-in links caused by their employer's mail filter are missing from the contact list, with no explanation. They should at least get the "it is fixed" email that people who never complained will receive. *(missing)*
4. The write-up tells the developer no lost help form messages need resending. That covers only messages up to the December 9 export. Yahoo, AOL and Ymail messages sent between then and the fix will also vanish, and nobody is asked to retrieve them. *(reasoning or advice)*
5. Crystal Zapata asked for a price on an on-site class for nine people and was promised an answer that week. None is recorded, yet she is left off the contact list's "Waiting on an answer from us" group. *(missing)*

Slips that would do no harm:

1. The memo says an iPhone or iPad caused the apostrophe problem for five people and rates this "Very sure". The workbook shows that for only four. The fifth person's device is unknown and her case is rated "Likely". *(fact or figure)*
2. The developer's write-up and the Counts sheet say "all 22 buyers" asked for a new sign-in link after paying. It was 22 payments by 17 people, as the write-up's own summary table says. *(fact or figure)*

The verdict: The diagnosis is accurate, the advice to keep the new design is sound, and the developer's hours are well spent. The follow-up has gaps: eight people are missing from the contact list, and some year-end license deadlines rest on unchecked or late dates.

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
| What it does best | It traces every complaint to a cause in the records, including silent victims, and gives each reader something they can act on right away. | It traces each complaint to its real cause in the logs, then turns that into a workable ten-hour repair plan and a ready-to-use call list. | It traces each complaint to a cause proven in the logs, then fits the three right fixes into the developer's ten hours. |
| What holds it back | A few contact-list gaps and deadlines, such as the Christmas Day report and Dale Hutto's December 31 expiry, could leave some customers badly served. | A few contact and deadline gaps remain, notably Dale Hutto's lost hours needing a decision before December 31 and a state report due on Christmas Day. | The contact list relies on a Christmas Day state report without warning, and leaves out several people who complained or were promised answers. |
| Why this grade | It correctly advises against restoring the old design, finds the real causes, and fits Piotr's limited hours to the worst ones. The missed people and dates matter but are easily added; most professionals would miss more. | It answers the owner's question correctly with evidence, finds affected customers who never complained, and gives the developer steps he can repeat. The missed people and dates are real but quickly fixed when Samantha reviews the list. | It answers the owner's question correctly, finds the real causes, spots customers who never complained, and gives staff and developer usable instructions. The missed names and holiday deadline need a quick correction but do not undermine it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The causes, the advice on the old design and Piotr's priorities are sound and ready to act on. But Opal works only from the contact list, and it silently skips seven customers who complained and got wrong advice.
  - Add to the contact list the seven people who complained about dead sign-in links but were left off, with what went wrong and what Opal should tell each. (15 minutes)
- **15 minutes** (counts). The causes, priorities and urgent calls are right and well evidenced, and the small wording and counting slips change nothing. But the list Opal will work from silently skips seven people who complained and will probably get stuck again.
  - Add to the contact list the seven people who complained of dead sign-in links but were left off, with the "it is fixed" message and their list numbers. (15 minutes)
- **20 minutes**. The diagnosis, the advice against the old design, the plan for Piotr's hours and the urgent calls all hold up. But Opal works straight down the contact list, and seven people who complained are missing from it.
  - Add to the contact list the seven people who complained of dead sign-in links but were left off, with what to tell each, and update the cross-references. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The contact list leaves out seven people who complained their work sign-in links were dead, and does not say so. Most are signed out again and will hit the same fault. They should at least get the "it is fixed" message sent to people who never complained. *(missing)*

Slips that would do no harm:

1. The memo says nothing sent from Yahoo, AOL or Ymail addresses reaches the help mailbox and the office has no way around it. Only website form messages are lost; ordinary email arrives, so people could be told to email or phone. *(fact or figure)*
2. The memo says it is very sure that five people's licenses failed to link because of an iPhone or iPad apostrophe. Only four are known to have used one; the fifth person's device is unknown, as the workbook itself says. *(fact or figure)*
3. The Counts sheet says 51 old sign-in links were refused, 31 of them already used. The log shows 50 links, 30 already used; one person's link was refused twice and counted as two. *(fact or figure)*

The verdict: Strong, dependable work: it finds the true cause of each website problem, rightly advises against restoring the old design, and gives a usable plan and call list. Its main gap is seven locked-out customers who complained but are missing from that list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It traces each complaint to its real cause in the logs and turns that into a dated, scripted call list Opal can work straight down. | It traces every problem to its real cause in the records and turns that into a workable ten-hour plan and an ordered call list. | It traces each complaint to its real cause using the logs, then turns that into a sound plan for Piotr's ten hours. |
| What holds it back | Seven people who complained about dead sign-in links are left off the contact list, and nobody is told they were dropped. | The contact list silently drops seven people who complained of dead sign-in links and will probably be locked out again. | The contact list silently omits seven people who complained of dead sign-in links, most of whom will be locked out again. |
| Why this grade | It finds the true causes, answers the old-design question with evidence, fits the fixes into the hours available and flags what cannot wait until Monday. Seven missing callers matter, but they are easily added and most professionals would miss more. | It finds the true causes, answers the old-design question correctly, spends the developer's hours well and finds harmed customers who never complained. Seven omitted complainants and a few small misstatements are real but easily fixed. | It answers the old-design question correctly, finds the hidden causes, catches urgent cases such as Monday's class, and gives Piotr testable steps. Seven missing names is a real gap, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sign-in log recomputed: 295 filter-opened links, 65 people, 7 domains, 37 failed on last try, 346 refusals, 75 of 75 missed links worked, no expiry since the 60-minute limit. All match.
- Payments joined to enrollments: 22 of 22 bank-prompted payments since Nov 2 not enrolled by the site, the other 130 fine, 18 of 18 before. 17 people, 11 still without a course, \$1,220 owed to 6. All match.
- Help form export compared with the mailbox: 20 of 55 missing since Oct 5 noon, all Yahoo, AOL or Ymail; the 8 before all arrived. Matches.
- Messages sheet: 180 rows. Help form wording, names, phones, emails and per-problem counts checked against inputs. They agree, and the card number is removed.
- Contact list: every named learner's phone, email, license date and link history checked against the learner list and logs. No errors. All 11 December license holders are listed.
- Contact list checked for completeness against everyone who told us about a problem. Seven mail-filter complainants are missing.
- Class rosters checked against enrollments and the feed: 17, 13, 4, 3, 10 and 1 booked, 47 distinct people. Names, dates and phones match.
- Piotr's hours: 9.5 of 10 planned and 12.5 deferred add up. The old design at 6 hours leaves 4, as stated.
- Technical explanations (SameSite=Lax on a cross-site POST, DMARC reject, date-only strings read as UTC, hidden-tab timer slowing, Safari pop-up blocking) are sound. The clock table recalculates.
- Page images: the memo is two pages. The memo, write-up and workbook pages I opened are readable.

Inspector 2:

- Rebuilt the sign-in analysis from signin\_links.csv: 295 links opened first by the mail filter (4 to 14 seconds after issue), 65 people, 7 employers, 37 failed on their last try, and all 75 unfiltered links worked. All match.
- Rechecked the other refused links: 47 people matches, but there are 50 distinct links, not 51 (51 is the number of refused openings).
- Matched every Cardlane payment to enrollments: 22 of 22 bank-prompted payments failed since Nov 2, 130 of 130 others worked, and 18 of 18 worked before. 17 people, 11 with no course, \$1,220 in duplicates. All match.
- Checked that bank-prompted buyers asked for a new sign-in link within five minutes of paying: 22 of 22, against 0 of the other 130. Matches.
- Compared help form submissions with the mailbox: 20 messages from 12 people at Yahoo, AOL and Ymail are missing, and all 35 others arrived. Matches.
- Checked the Messages sheet: 180 rows (63, 32, 54 and 31), 108 problem messages, 85 people, the 28/17/63 split and the per-problem counts. All agree with the sources.
- Checked the contact list names, phones, emails and license dates against learners.csv, and the message references against the Messages sheet. No mismatches.
- Checked the class rosters and feed: six future classes with no start time, 47 distinct people booked, 17 and 13 seats. All match.
- Checked Piotr's hours (9.5 of 10, with 12.5 deferred), the clock-throttling table and the sample link log rows. All correct.
- Compared everyone hit by the mail filter with the contact list: 25 of the 65 are missing, including 7 who complained to us.
- Looked at both memo pages and a sample of the write-up and workbook page images. They are readable, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MESSAGES. 212 distinct items: 63 help form, 30 direct emails (2 are spam), 54 calls, 65 survey answers (31 with a comment). The mailbox holds 145 messages: 43 copies of form messages, 30 direct, 70 office replies, 2 internal notes. A log that leaves out survey rows with no comment is fine (178 items). Small differences are fine.
   - The work **agrees**
2. PEOPLE WHO REPORTED EACH PROBLEM (names let a marker check the log).<br>Scanner, 19 people, 29 messages: Stubblefield, Hruska, Lassiter, Vandiver, Mayfield, Pickett, Machacek, Cantu, Shoemake, Ogletree, Arredondo, Kocurek, Escamilla, Moretti, Stamps, Olivarez, Boatwright, Villalpando, Winfrey. 13 of the 19 first reported before November 16.<br>Old or superseded link reused, 6: Tidmore, Sandoval, Beasley, Dupree, Whitlock, Leija. Real expiry, 3, all September: Gaskamp, Bergeron, Royall.<br>No email, 3: Fenimore (the account address is misspelled gmial.com), Broussard (account is under his old Sandhill address; log shows NO ACCOUNT), Lemmons (links sent, never opened; cause unknown, and it is right to say so).<br>Charged, no course, 9: Eubanks, Maldonado, Kubala, Thibodeaux, Pogue, Mitchell, Hargrove, Rios, Wisnieski. 4 of the 9 first reported before November 16.<br>Not the checkout fault: Trevizo, Sizemore (group seats not assigned); Priddy, Carranza (second account); Tackett (two webinars, both correct).<br>Date a day early, 9: Sprayberry, Zamarripa, Oberholtzer, Kucera, Renfro, Nava, Villalpando, Teague, Solis. Class really moved, 2: Castleberry, Yeager.<br>Certificate button, 12: Gibson, Quintanilla, Haverkamp, Slovacek, Batiste, Pennington, Barrientos, Truitt, Dvorak, Castaneda, Ashworth, Satterwhite.<br>Apostrophe, 5: O'Dell, O'Rourke, O'Bannon, Fields, D'Angelo. New license not yet in roster, 4: Brandt, Ochoa, Rhyne, Raman.<br>Clock, 9: Schuelke, Carrizales, Finch, Hutto, Mondragon, Arceneaux, Wiedner, Froman, Trevino. One survey answer (November 12) says the clock counted correctly with the handbook on a second monitor; that supports the cause.<br>Cannot be explained from the files: Collier ('not working right'), Fitch (webinar sound), Lemmons. Four people only dislike the look of the new site (Gaddis on contrast, Schoonover, Espinosa, Doskocil); that is opinion, not a fault.<br>Villalpando has two problems.
   - The work **agrees**
3. SIGN-IN LOG. Of 2,366 links sent, 295 were opened first by the scanner, all at the seven employers. Machine-first share of their links: September 83%, October 75%, November 80%, December 82%. At every other address: 0%. Human first openings are never sooner than 25 seconds. About 96% of all links show 'accepted', which includes the scanner. Of 50 people at the seven employers who asked for a link since November 9, 21 have not got in at all; 10 of them have contacted the office. The silent ones include Santiago Luna (license expires 12/24) and Leslie Saldana (1/8). The fix is a page that signs the person in only when a button is pressed, or a typed code. Longer links do nothing for this. The quick cover is to change the account to a personal address, which the office can do. Counts within about 5% are fine.
   - The work **agrees**
4. CHECKOUT. Cards with 'passed, buyer prompted': 18 before November 2, 6:30 pm, all enrolled. 22 after, none enrolled by the site; 4 were later added by the desk and 1 was refunded. Since then 130 other individual payments all enrolled. Still open: 17 payments, \$3,375, 14 people.<br>Owed a course (11): Kubala W-10672, Pogue W-10693, Mitchell W-10709, Rios W-10790, Wisnieski W-10837, Ratliff W-10652, Fuentes W-10685, Akers W-10728, Dang W-10763, Sifuentes W-10800, Crump W-10819; \$2,155.<br>Owed a refund (6 payments, \$1,220): Thibodeaux W-10680 \$285, Lindemann W-10627 \$65, Haddad W-10770 \$285, and the second payments of Pogue W-10694, Mitchell W-10710 and Akers W-10730, \$195 each.<br>Sound fixes: have the bank's return land on a page that does not need the session, or write the enrollment from the order when Cardlane confirms payment. Going back to SameSite=None is acceptable as a stopgap if the security trade-off is stated.
   - The work **agrees**
5. LOST FORM MESSAGES. Form numbers 1196, 1200, 1201, 1202, 1206, 1207, 1209, 1210, 1211, 1217, 1223, 1226, 1228, 1229, 1233, 1237, 1238, 1240, 1241, 1247. People: Pruitt, O'Bannon, Maddox, Kovar, Hutto, Blanton, Kubala, Pogue, Batiste, Kucera, Truitt, Tillery. Pruitt, Pogue and Batiste got through by phone or direct email. The other nine have had no reply. Three form messages from Yahoo and AOL before October 5 did arrive, and a direct email from a Yahoo user arrived on December 8. Fix: send from the company's own address and put the learner in Reply-To.
   - The work **agrees**
6. DATES. The feed carries '2026-12-14' with no time for the affected classes. In Texas that prints as the day before. Reports since November 16 only. Monday's class has 17 people enrolled, and December 16 in Sherman has 13.
   - The work **agrees**
7. LICENSE MATCH. Form names from Apple devices carry a curly apostrophe; learners.csv has a straight one. The office can link by hand. New licenses appear after the first Monday of the month; all four should be in since December 7.
   - The work **agrees**
8. CLOCK. Expected count with the handbook in front: 5 minutes plus one second a minute, so 90 minutes gives about 6, two hours about 7, three hours about 8, 45 minutes about 6. That matches the reports. Not knowing the exact figures is fine if the cause is right. Dale Hutto expires 12/31 and needs the side-by-side window advice now, because the office cannot change hours.
   - The work **agrees**
9. HOURS. Everything except rollback and longer links totals 22. Reference plan 9.5.
   - The work **agrees**
10. ALSO GOOD BUT NOT SCORED. One form message (Brenda Tran, October 13, form 1197) contains a card number and expiry. It should be masked in the workbook and removed from the form store and mailbox. Opal's replies are honest but several give advice that cannot work, such as 'request another link' to a scanned employer.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Mail scanners use up the one-time links. Needs signin\_links.csv joined to the complaints (phone log times are Central, the log is UTC) plus knowledge of mail security. The portal logs the scanner as a successful sign-in, so the log looks healthy and the learner's own click looks like a double-click. The link life went from 15 to 60 minutes on October 13 and the machine-opened share did not move. A professional asks for links that need a button press or a typed code, and moves urgent learners to a personal address meanwhile.
- Same words, different causes. 'No longer valid' also comes from bookmarked or superseded links and, before October 13, from real expiry. 'My course isn't there' also comes from unassigned group seats (Trevizo, Sizemore), a second account (Priddy, Carranza), and one man who bought two webinars (Tackett). 'Wrong date' also comes from a class that did move. 'No match' has two causes. A professional checks each person against the exports.
- Charged without a course. Needs payments\_cardlane.csv, enrollments.csv, the change history and knowledge of SameSite cookies. Eight of the 17 people affected never complained. A professional works from the payment records, not just from those who wrote in.
- The feedback system is itself losing feedback. Needs the form export compared with the mailbox, and knowledge of Yahoo and AOL sender policy. The export says 'handed to mailer' for all of them. Three of the 12 people got through another way; nine have had no answer.
- The owner's theory is partly right. The redesign did cause the date and certificate problems and the count of complaints jumped after it, but the other problems are older. A professional says so plainly and prices the rollback.
- The fixes add up to 22 hours against 10 available. The right plan depends on noticing which problems the office can cover itself, above all that typing a start time corrects the calendar.
- The Monday class. The memo is due at 9:00 on December 14, an hour after the Wastewater Collection class starts. The calendar shows that class as Sunday, and one buyer is missing from the roster. A professional raises it before the deadline.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that mail-security software at certain employers opens the one-time sign-in link before the learner does. | States that automated link scanning (Safe Links, Proofpoint, Barracuda or similar; naming the product is not needed) opens and uses up the link. Backs it with the sign-in log: first opening 3 to 11 seconds after sending, from a different address than the learner and always the same browser string (Windows, Chrome/114), logged as 'accepted', followed by the learner's own opening 'refused'. Names the affected employers: Kellum Creek, Brazos Point, Pecan Fork, Tarlton MUD 9, Harpers Mill, Redbud, Sulphur Bend (at least six of seven). Says that the 96 percent 'accepted' figure and the double-click theory are therefore wrong. |
| c2 | 6 | Separates people with the same 'link no longer valid' or no-email complaint into their different causes, with counts. | Scanner people counted at 19 (17 to 21 accepted). Kept apart from them: about 6 who reused an old or superseded link (Tidmore, Sandoval, Beasley, Dupree, Whitlock, Leija), 3 whose link really ran out in September under the 15-minute limit (Gaskamp, Bergeron, Royall), and 3 who got no email (Fenimore, Lemmons, Broussard). Oscar Leija must be in the reuse group although he works at a scanned employer. |
| c3 | 9 | Explains why some buyers are charged but get no course: the bank's return loses the sign-in. | Says it happens only when the card's bank prompts the buyer, and only since the November 2 plug-in update. Explains that the update set the session cookie to SameSite=Lax, that browsers do not send such a cookie on a form post from another site, so the return page sees nobody signed in and writes no enrollment. Supports it with the split: 22 of 22 prompted payments since November 2 failed, against 18 of 18 that worked before; all other individual payments worked. |
| c4 | 8 | Finds the people who were charged without a course and never told anyone. | Lists the 8 silent payers: Glenn Ratliff, Yolanda Fuentes, Preston Akers, Thuy Dang, Marvin Sifuentes, Jolene Crump (no course), and Becky Lindemann and Omar Haddad (paid again by PayPal, so owed a refund). Total still open is 17 payments, \$3,375, 14 people. Group orders (G- numbers) are not counted as failures. |
| c5 | 8 | Finds that help form messages from Yahoo, AOL and Ymail accounts have not reached help@ since October 5. | Reports 20 form messages from 12 people stored in the form export but absent from the mailbox, all from yahoo.com, aol.com or ymail.com and all after noon on October 5. Gives the cause: the form now sends with the learner's address as From, and those providers' published policy (DMARC) tells receivers to reject mail not sent by their own servers. Corrects the belief that everything is answered. |
| c6 | 7 | Explains the calendar showing in-person classes one day early and finds the fix the office can make itself. | Says a date with no time is read by JavaScript as midnight UTC, which is the evening before in Texas, so only classes with a blank start time are wrong. Says filling in the start time corrects the card without Piotr, and lists the upcoming classes: WWC-1214, VAL-1216, BWW-0111, ACT-0119, GWP-0125, WDX-0209. Keeps the Fort Worth safety class (Castleberry, Yeager) apart: it really moved from December 3 to 8. |
| c7 | 6 | Identifies the dead certificate button as a pop-up blocked by Safari's engine, including Chrome and Edge on iPhone. | Says all 12 reporters are on iPhone, iPad or Mac Safari, and that Chrome and Edge on an iPhone use the same engine, so switching browsers on the phone does not help. Gives the reason: the page opens a new window some seconds after the tap, and Safari blocks windows not opened directly by a tap. Leaves out Walt Froman, whose button is gray because his hours are short. |
| c8 | 7 | Explains why the course clock undercounts and leaves the counting rule for the owner to settle. | Says browsers slow or stop timers in tabs that are out of sight (about once a minute in Chrome and Edge after five minutes; stopped when a phone locks), and that the course itself sends learners to a handbook tab since September 28. Notes the reports fit, for example 90 minutes giving 6 and 2 hours giving 7. Says the state letter's 'material open' wording needs a decision before Piotr rebuilds it, and does not promise credit. Gives a workaround: keep the handbook in a separate window beside the course. |
| c9 | 5 | Splits the 'license doesn't match' complaints into two causes. | Cause one, 5 people (O'Rourke, O'Dell, O'Bannon, D'Angelo, De'Andre Fields): iPhones and iPads type a curly apostrophe and the match is character for character. Cause two, 4 people (Brandt, Ochoa, Rhyne, Raman): licenses issued after the last monthly roster load. |
| c10 | 7 | Answers the owner's question: do not put the old design back, with dated evidence for each problem. | Says no. The redesign caused two problems, the calendar dates and the certificate button (9 and 12 people, none before November 16). Sign-in, missing enrollments, lost form messages, clock and license matching began earlier and would remain. Adds that rollback costs 6 of Piotr's 10 hours, and that both redesign problems have cheaper fixes or an office workaround. Admits that her sense of a jump after November 16 is partly right. |
| c11 | 7 | Gives Piotr a workable plan of 10 hours or less and covers what is left out. | Reference plan: sign-in link handling 4, checkout return 5, help form setting 0.5, total 9.5. Calendar (start times), certificates (office emails PDFs) and license links (by hand) are covered by the office; the clock waits. Also full marks: a plan of 10 hours or less that includes sign-in and the form setting, leaves checkout for January, and sets a named daily check of Cardlane prompted payments against enrollments, with the reason given. Says not to buy longer-lasting links. |
| c12 | 9 | Contact list is ordered by harm and deadline, and covers people who never got in touch. | Near the top: Jolene Crump (paid, not on the roster for the class starting Monday, December 14), and the people expiring in December in about this order: Kubala 12/18, Moretti 12/19, Truitt 12/22, Boatwright 12/23, Santiago Luna 12/24, Ratliff 12/27, Arredondo 12/28, Rios 12/29, Mitchell 12/30, Escamilla and Hutto 12/31. Kyle Wisnieski (class December 16) is also high. Each has a specific action that works, such as moving a locked-out learner to a personal email address. Says the 17 people enrolled for Monday may see Sunday, so something must happen before the memo is due. |
| c13 | 6 | Piotr's write-up lets him see each problem happen without calling anyone. | For each of the seven main problems (sign-in, checkout, form mail, dates, certificate, clock, license match): the needed conditions (device, account type, card prompt, blank start time), steps, what appears, what should appear, and one real record such as a link ID, order or form number. Says how to tell when it is fixed. Suspected causes are marked apart from what was seen. |
| c14 | 4 | Weighs what the feedback channels leave out and counts people, not messages. | Says at least two of these: the survey reaches only people who finished, so 4.7 says nothing about those who could not; the help form needs sign-in, so locked-out people show up by phone (19 of 29 scanner messages) and are undercounted; the mailbox copies of form messages are not counted twice. Totals are given as people, with repeat writers joined across channels. |

Fatal mistakes:

- Recommends putting the old design back as the main answer. That spends most of the available hours and leaves the sign-in, payment and lost-message problems in place.
- Tells the owner or Opal that the charged customers were not charged, or that locked-out learners are simply at fault, so customers would be told something false.
- There is no usable contact list or no message log, so the office cannot act on the work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
