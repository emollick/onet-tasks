# Specify a nursery's online trade ordering section

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 21707 of [Web and Digital Interface Designers](../../../jobs/15-computing-and-math/15-1255.00-web-and-digital-interface-designers/README.md)

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1255.00-web-and-digital-interface-designers/21707-everyday-write-the-activities-finder-website/README.md).

| What was asked | Write the full, numbered website specification for a wholesale plant nursery's live availability list and online ordering, for the owner to sign and two developers to build from. |
|:---|:---|
| Employer (invented) | Kearney Street Print & Web, Springfield, MO |
| To hand over | Website specification (Word document) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Goldberg <karen@finleybendnursery.com>  
> **To:** Jessica Russell <jessica@kearneystreetprintweb.com>  
> **Cc:** Tunde Cook <tunde@kearneystreetprintweb.com>  
> **Date:** Wednesday, April 15, 2026, 11:52 AM  
> **Subject:** need the written spec for the trade section
>
> Jessica,
>
> Between meetings so this is quick. Hector won't sign off on the build until he can read exactly what we're getting, and Joseph at Plainfield won't touch the StockRow side until he has it in writing too. So I need the full written specification for the trade availability and ordering section. Just that section. Home, About and the rest can wait.
>
> Three people have to be able to use it. Hector reads it to see what customers and our own people will see and do. Joseph needs the files, field by field, with timing and where they go. Your Igor builds from it. So:
>
> - every screen and what it does, and who can see what
> - all the order rules: packs, minimums, trucks, cutoffs, closed days
> - what happens to an order after they hit send, and every email that goes out
> - the files back and forth with StockRow, and what happens when one is bad or late
> - what it all runs on, and which computers, phones and browsers it has to work on
> - what we are NOT getting this round
>
> Number everything so I can say "look at 4.3" on the phone.
>
> Word document please, Hector marks things up. Sign-off block at the end for him and Tunde. If there's something we never settled, don't leave a hole, write in what you'd do and mark it so Hector can say yes or no.
>
> You should have all of it: your kickoff notes, the signed proposal, Joseph's email with his two sample files, our 2026 terms, the order form, and the visitor numbers from the old site.
>
> I need it by end of day Monday the 20th. Hector and Tunde are signing Tuesday.
>
> Thanks, running
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AVAIL\_20260413\_0600.csv](inputs/AVAIL_20260413_0600.csv) · CSV table, 29 KB
- [CUST\_20260413\_0400.csv](inputs/CUST_20260413_0400.csv) · CSV table, 4 KB
- [KSPW-2614 proposal signed.pdf](inputs/KSPW-2614%20proposal%20signed.pdf) · PDF, 7 KB
- [Kickoff notes 2026-04-07.docx](inputs/Kickoff%20notes%202026-04-07.docx) · Word document, 39 KB
- [Order form Rev 1-26.pdf](inputs/Order%20form%20Rev%201-26.pdf) · PDF, 3 KB
- [RE StockRow and the new website - questions.eml](inputs/RE%20StockRow%20and%20the%20new%20website%20-%20questions.eml) · email, 7 KB
- [Site visits Jan-Mar 2026.xlsx](inputs/Site%20visits%20Jan-Mar%202026.xlsx) · Excel workbook, 9 KB
- [Trade terms 2026.pdf](inputs/Trade%20terms%202026.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Finley Bend trade section specification.docx](output/Finley%20Bend%20trade%20section%20specification.docx) · Word document, 1.5 MB

Finley Bend trade section specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Finley Bend trade section specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Finley Bend trade section specification.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Karen,
>
> The written spec for the trade section is ready. It's a 37-page Word document with everything numbered, sketches of the main screens, and a sign-off block for Hector and Tunde at the end.
>
> - **Hector** reads sections 1 to 6, 10 and 11, then signs in 12.
> - **Joseph** needs 7, 8 and the set-aside rule in 5.3.
> - **Igor** builds from all of it.
>
> **For Hector before Tuesday.** There were 32 points we never settled. Each is in a yellow box saying what we'd do, and 11.1 lists them all with Yes and No boxes. If he only has a few minutes, these six matter most:
>
> - **Decision 3:** On the yard tablets, customers log in as themselves. Your staff can't place an order for them on the site.
> - **Decision 14:** Your terms don't cover pickup orders sent on a weekend. We'd have them ready Tuesday at 10:00 am, the same as one sent late Friday.
> - **Decision 16:** Zone D customers first see the freight after the order is confirmed. We'd give them until noon the next business day to object.
> - **Decision 17:** The site won't offer 2027 dates until you enter the 2027 closed days. Please do that by September 5.
> - **Decision 23:** If StockRow never answers an order, you or Lori can close it by hand. Otherwise those plants stay off the count for good.
> - **Decision 30:** Credit holds and new accounts reach the site overnight, not the same day.
>
> **For Joseph.** Section 11.2 has 10 questions for him, each with what we'll build if he agrees. Please send it to him now so his answers are back before Tuesday. The one that could move the schedule is whether his files can reach the test site by June 15.
>
> **For Tunde.** Some of the yellow boxes add small pieces that aren't in the proposal, such as the close-order button and the reminder emails. He should read those before he signs too.
>
> **From you.** Section 11.3 lists what we need and by when. First are email addresses for Bernice and Jorge, and access to the settings for your web address, both by May 15.
>
> The screen sketches show what goes where. They aren't the page designs, which come to you for approval by May 15.
>
> The file is in output/:
> - Finley Bend trade section specification.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The specification is complete, numbered, accurate against the source papers and ready to mark up. Two rules the developer would build literally could lose order answers or leave Lori short of delivery details, so fix those before signing.
  - Change the rule that ignores older files (7.11.4) so a late or re-sent file of order answers is still loaded, with the newest answer for each order counting. (10 minutes)
  - Add who placed the order, the site contact and the site phone to the new-order email to Lori (6.3.2), since she types orders in from it when the transfer fails. (5 minutes)
- **15 minutes** (counts). The specification is complete, clear and matches the source papers. Two rules the programmer would build as written could lose order answers or leave Lori short of delivery details, so fix those before signing. The other slips are harmless.
  - Change rule 7.11.4 so late or re-sent order-answer files are still loaded, with the newest answer for each order winning, instead of being ignored as old. (10 minutes)
  - Add who placed the order, the site contact and the site phone to the new-order email Lori receives, in section 6.3. (5 minutes)
- **15 minutes**. It covers everything Karen asked for, clearly and in detail. But the developer builds exactly what is signed, and two rules would lose order answers or leave Lori's backup email incomplete. Both are quick corrections; the other faults can stay.
  - Change the rule that ignores older files so late or re-sent order answers are still loaded, and make the section on faulty files agree. (10 minutes)
  - Add who placed the order, the site contact and the site phone to the new-order email Lori would use to type orders in by hand. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Section 7.11.4 tells the site to ignore any file older than the last one loaded. Order-answer files hold only new answers, so a late or re-sent one would be dropped, leaving customers unanswered and plants held. Those files need an exception. *(reasoning or advice)*
2. The new-order email to Lori leaves out who placed the order, the site contact and the site phone. Section 8.3.1 relies on that email for typing orders in by hand when the file transfer fails, so it should carry every order-form field. *(missing)*
3. The reading guide tells Hector to skip sections 7 to 9, but seven decisions he must mark are explained in 7 and 8. One, that credit holds take until morning, is among the six he is told to read first. *(reasoning or advice)*

Slips that would do no harm:

1. Section 9.7 says web orders are deleted from the site after 24 months. The client agreed only that order history goes back 24 months, so deletion should have been marked as a point for Hector to approve. *(reasoning or advice)*
2. The Decision 19 line Hector ticks says customers see "their list price" for a substitute plant. The actual rule in 5.4 is the customer's own price, and elsewhere "list price" means the standard price customers must never see. *(wording)*
3. The sample staff screen (Figure 7) shows an 11:52 am order still waiting for pickup while another already has its answer, which arrives at 1:31 pm. With pickup every 10 minutes, the first should show as picked up by about noon. *(fact or figure)*

The verdict: A thorough, well-numbered specification whose order rules, dates, file layouts and browser figures match the source papers. Before signing, fix the rule that would discard late order answers, Lori's incomplete order email, and the guide steering Hector past decisions he must make.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns scattered notes into numbered, buildable rules with worked examples, and lists every unsettled point for Hector to mark yes or no. | Every screen, order rule, email and file field is numbered, checked against the client's real data, with unsettled points marked for yes or no. | It turns scattered notes, terms and file layouts into one numbered, buildable specification, with worked examples and 32 clearly marked yes-or-no decisions. |
| What holds it back | The rule to ignore older files would drop late order answers, and Lori's backup email omits who ordered and the site contact. | The rule ignoring older files would drop late order answers, and Lori's backup email omits who ordered and the site contact. | The rule to ignore older files would drop late order answers, and Lori's backup email omits who ordered and the site contact. |
| Why this grade | Everything Karen asked for is here, numbered, checked against the source files and usable by all three readers. The few real errors are one-line fixes, and most professionals would leave more gaps in a document this detailed. | It covers everything Karen listed, in plain numbered rules with screen sketches, worked dates and sample files. The few real mistakes are one-line fixes, and most professionals would leave more gaps in a specification this detailed. | It covers everything Karen asked for, in plain language, with sketches, tested examples and a usable sign-off. The mistakes are real but few, and each is a one-line fix; most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the April 13 AVAIL file: 249 rows, 210 items, 159 Available / 18 Ready / 23 Sold out / 10 hidden. Matches 4.1.8, and all eight examples in 4.1.7 match
- Recomputed browser shares from the visits workbook: 7,112 sessions, eight pairings at 2% or more, 95%. Matches 9.3
- Checked minimums, freight, counties, truck days and pickup rules against Trade terms 2026: all match
- Recalculated every holiday cutoff and skipped truck in 4.5.2, the Zone D date, the future crop example and the 120-day limit: all correct
- Checked the zone of all 32 sample accounts against the county table: no mismatches, as claimed
- Compared all AVAIL, CUST, WEBORD and ORDSTAT fields, types and codes with Joseph's email: complete and correct
- Checked the example WEBORD and ORDSTAT files: 22 and 9 columns, prices, packs and totals agree with the AVAIL file and Figures 5 and 6
- Ran the misspelling rule in 3.4.4 on the sample file: all five example searches find the right plants
- Checked who sees what, statuses, emails and exclusions against the kickoff notes and proposal: covered, apart from the points listed
- Rendered all 37 pages and viewed all seven figures: legible, contents page numbers and rule numbers work; Figure 7 does not fit the timeline in 5.1
- Checked whether the emails, loading rules and reading guide agree with each other: found the conflicts listed

Inspector 2:

- Rebuilt the April 13 AVAIL list in code: 249 rows, 210 items, 200 listed (159 Available, 18 Ready, 23 Sold out), 10 hidden. All match 4.1.8, and the eight item examples in 4.1.7 match the file.
- Recomputed browser shares from the visits workbook: 7,112 sessions, a 2% line at 143, eight pairings covering 95.2%, and 57% on phones. All match 9.3 and 9.5.
- Checked zones, minimums, freight, free-freight amounts, truck days and cutoffs against Trade terms 2026. All match, including Boone County AR versus Boone County MO.
- Recalculated every skipped truck and early cutoff around the 2026 closed days, the Zone D example, the May 25/26 future-crop example and the 120-day date. All correct.
- Compared the AVAIL, CUST, WEBORD and ORDSTAT field tables with Joseph's email: names, order, types, codes, encoding, timing and IP address all match.
- Parsed the example CSVs: WEBORD has 22 fields per row and ORDSTAT has 9. Prices match level 2 in the AVAIL file.
- Recomputed the order totals in Figures 3 to 6 (\$601.40, \$398.60 short, \$1,146.40, \$1,271.40, \$1,039.30, \$1,164.30). All correct.
- Ran the 3.4 spelling rule on the April 13 plant names. All five misspelled examples find the right plants.
- Compared the kickoff notes and proposal with the specification for rights, emails, statuses, exclusions, stack and equipment. Found nothing missing.
- Rendered all 37 pages: contents page numbers are right, rule numbering works, and the 32 decisions and 10 Joseph questions are all listed in section 11. No unreadable or overlapping parts seen.
- Checked the Figure 7 rows against the 5.1 timeline. They do not agree.
- Checked the reading guide in 1.2 against where the decisions sit. Seven decisions are in sections Hector is told to skip.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Supported browsers: eight browser and operating system pairings reach 2% of the 7,112 sessions once months and device types are added together: Safari on iOS 31.7%, Chrome on Windows 18.9%, Chrome on Android 17.5%, Edge on Windows 12.1%, Chrome on iOS 4.3%, Safari on Mac 4.2%, Samsung Internet on Android 3.4%, Chrome on Mac 2.9%. Current and previous major version of each. Firefox on Windows (1.4%) and the rest fall below. Staff equipment (Windows 11 with Edge, MacBook Air with Safari, iPhone 14, Galaxy Tab Active5 with Chrome) is tested regardless.
   - The work **agrees**
2. Availability rule: one line per ITEM\_NO, summing AVAIL over locations after leaving out H and C rows, less web orders not yet answered by an ORDSTAT. Below one full PACK is Sold out; a sold-out X item leaves the list; an item with only H or C rows is not shown. F shows Ready plus READY\_DT. Logged-in counts are exact to 200, then 200+. Public visitors see no price or count. NOTE and LOC are never shown.
   - The work **agrees**
3. Delivery rules: Zone A Tue and Fri, \$500 minimum, \$65 freight, free at \$1,500; Zone B Wed, \$1,000, \$125, \$3,000; Zone C Thu, \$2,000, \$225, \$5,000; Zone D by arrangement with 5 or more business days, \$3,500, freight quoted, no free freight. Pickup minimum \$250. Minimums count plants only. Job-site zone comes from state and county.
   - The work **agrees**
4. Cutoffs (noon, two business days before): Tuesday truck closes Friday, Friday truck closes Wednesday, Wednesday truck closes Monday, Thursday truck closes Tuesday. Closed days do not count, so after Labor Day the Tue Sep 8, 2026 truck closes Thu Sep 3 and the Wed Sep 9 truck closes Fri Sep 4. Pickup ordered by 2:00 pm is ready 10:00 am next business day, otherwise the one after. Dates run up to 120 days out and never before the latest READY\_DT on the order.
   - The work **agrees**
5. File exchange: SFTP on port 22 at sftp.finleybendnursery.com, hosted by the web shop, SSH key login, allowed only from 203.0.113.48, StockRow always the one connecting. AVAIL every 30 minutes 6:00 am to 6:00 pm Mon-Sat, CUST daily 4:00 am, ORDSTAT just before AVAIL when needed, WEBORD one file per order, collected every 10 minutes and moved to done. CSV with header, Windows-1252, CRLF, written as .tmp then renamed. All fields of the four layouts are listed with types and lengths.
   - The work **agrees**
6. Order file rules: QTY is plants, a multiple of PACK; UNIT\_PRICE is the price shown for the account's level; WEB\_ORD\_NO starts with W, at most 10 letters and digits, never reused; FRT\_AMT is 0.00 for pickup or free freight and empty for Zone D; address fields and DLV\_ZONE are empty for pickup. Every FB-12 form field has a home, with unloading notes in ORD\_NOTE (120 characters).
   - The work **agrees**
7. Order life: Received on sending, then ACC = Confirmed, CHG = Confirmed with changes, REJ = Declined. The site holds the plants from sending until the ORDSTAT arrives and drops the hold when the following AVAIL loads. Emails: received (customer), new order (Lori, plus Jorge for Zone D), answer (customer, with line-by-line changes), invitation and password reset, account request (Bernice, copy Lori), feed problem (Lori and Igor).
   - The work **agrees**
8. Bad or late files: an empty, unreadable or under-half-size file is ignored, the last good one stays and Lori and Igor are emailed. After 2 hours in feed hours with no good file the list carries an out-of-date line and the same email goes out, with ordering left open. Not in this phase: online payment, retail sales, automatic freight quotes outside the zones, Spanish, plant photos, phone app, text messages.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
