# Recommend changes to truck-scale ticketing software

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14653

> **O\*NET task:** Provide feedback and recommendations to developers on software usability and functionality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a two-week customer trial of scale house ticketing software and give the developer prioritized, specific recommendations for the next build. |
|:---|:---|
| Employer (invented) | Maumee Bay Scale & Systems, Inc., Toledo, OH |
| To hand over | Word document of recommendations with a proposed screen picture |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **22 minutes**, so 97.7% of a person's time is saved (three judges: 20 minutes, 22 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Larry Ross <larry.ross@maumeebayscale.com>  
> **To:** Tamika Duncan, Quality Assurance  
> **Cc:** Sean Mitchell; Olivia Mason  
> **Date:** Tuesday, March 17, 2026  
> **Subject:** FW: YardTicket 4.0 trial at our scale house
>
> Ms. Duncan,
>
> Please see Ms. Hollis's message below. Mr. Mitchell begins beta 3 on Monday, and I should like him to have your written feedback and recommendations on the ticket screen, including ticket voiding, by the end of Friday, March 20.
>
> Kindly prepare one Word document addressed to him. For each change you recommend, state what he should build, including the wording of any message, and the evidence for it. Place the changes in order of importance and show which belong in beta 3, within the hours he has available, and which should wait for 4.1. Where the operators have asked for something we should not do, please say so and why. Include a picture of the ticket screen as you propose it.
>
> Please also answer Ms. Hollis's two questions in the document. I shall write to her from what you provide.
>
> The demonstration build, screen pictures, trial log, Ms. Mason's visit notes, the requirements and Mr. Mitchell's notes are attached.
>
> Respectfully,  
> Larry Ross  
> Maumee Bay Scale & Systems, Inc., Toledo, Ohio
>
> ---
>
> **From:** Opal Hollis <ohollis@stonyridgestone.com>  
> **To:** Larry Ross  
> **Date:** Monday, March 16, 2026  
> **Subject:** YardTicket 4.0 trial at our scale house
>
> Mr. Ross,
>
> We have completed two weeks on the new version. The operators like parts of it, but they tell me it is slower than the old one and that they are redoing tickets. Our busy season begins in April.
>
> I have two questions. First, will these difficulties pass as the operators gain practice, or does the program need to change? Second, our March invoices go out on April 1. Are there tickets from the trial still on file that should have been voided? If so, I would appreciate the ticket numbers.
>
> Sincerely,  
> Opal Hollis  
> Scale House Supervisor, Stony Ridge Stone & Supply

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Beta2\_developer\_notes.txt](inputs/Beta2_developer_notes.txt) · text, 3 KB
- [Scale\_house\_visit\_notes\_Mar\_10-11.docx](inputs/Scale_house_visit_notes_Mar_10-11.docx) · Word document, 39 KB
- [StonyRidge\_event\_log\_2026-03-02\_to\_2026-03-13.csv](inputs/StonyRidge_event_log_2026-03-02_to_2026-03-13.csv) · CSV table, 247 KB
- [YardTicket\_4.0\_Requirements\_Sec3\_Ticket\_Screen.docx](inputs/YardTicket_4.0_Requirements_Sec3_Ticket_Screen.docx) · Word document, 37 KB
- [YardTicket\_4.0\_beta2\_demo.html](inputs/YardTicket_4.0_beta2_demo.html) · web page, 24 KB
- [YardTicket\_4.0\_beta2\_screens.pdf](inputs/YardTicket_4.0_beta2_screens.pdf) · PDF, 1.1 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [YardTicket\_4.0\_Beta2\_Ticket\_Screen\_Recommendations.docx](output/YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx) · Word document, 586 KB

YardTicket\_4.0\_Beta2\_Ticket\_Screen\_Recommendations.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mr. Ross,
>
> The document for Mr. Mitchell is ready: nine pages, dated March 20. It lists nine changes for beta 3, in order of importance, using 29 of his 30 hours. Four more should wait for 4.1. Four operator requests are declined or changed, with reasons: typed weights, automatic fill-in of a truck's last customer, a dark screen and a touch screen. The picture of the proposed ticket screen is on page 2.
>
> **For Ms. Hollis (Section 6)**
>
> 1. **Will practice solve it? No, the program needs to change.** The operators did get faster, from a median of 52 seconds a ticket in the first week to 45 in the second. Our requirement is 40, and the old version took 34. The mistakes that make them redo tickets barely changed.
> 2. **Are there tickets that should have been voided? Yes, five:** 52073, 52142, 52266, 52333 and 52444, about 111 tons in all. Four are duplicates. The fifth is an overweight load that was sent back and ticketed again.
>
> **Before you write to her**
>
> - **The list covers March 2 through 13 only.** Her operators will use beta 2 until April 1, so there may be more. The document asks Mr. Mitchell for the rest of the March log at close on March 31, so it can be checked before she invoices.
> - **She should not wait for beta 3 to void the five tickets.** It arrives the same day her invoices go out. The demonstration shows only the current day's tickets, so Mr. Mitchell needs to tell you how to void older ones.
> - **The log cannot show a wrong customer that nobody noticed.** Her staff should check the customer names on the March tickets.
> - **Please ask her to confirm the weight limit on file for each truck.** The new overweight warning depends on those limits.
>
> **Two points on Mr. Mitchell's work**
>
> - I counted his four hours for adding or changing a check as including its message box. If the boxes are extra, the total is 31 hours and the ninth change moves to 4.1.
> - Testing the demonstration turned up a fault not in his notes. Pressing Enter while the overweight message is open saves the ticket again each time. The document tells him how to correct it.
>
> The document is in output/:
> - YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 22 minutes | 2 | 1 |
| Without it | 27 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It gives the developer a ranked, buildable plan within his hours and answers both customer questions correctly. The two design gaps concern rare situations that caused no trouble in the trial, and the half-second slip changes nothing.
- **Nothing** (the middle answer). The developer gets ranked, sized, buildable changes, and the customer gets both answers with the five ticket numbers. The two design gaps touch rare cases: one arose once in ten days, the other never. The half-second slip changes nothing.
- **22 minutes**. The priorities, evidence, hours and answers for the customer are sound and can be used. Two build instructions, followed literally, would lose a truck's empty weight or lead operators to a zero-pound ticket, so correct those first.
  - Change the overweight "Send Truck Back" instruction so a truck from the In Yard list returns there with its empty weight, instead of having it erased. (12 minutes)
  - Put the missing empty weight check ahead of the loaded weight check in the error messages, so following them cannot produce a zero-pound ticket. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - In the change 4 message table, move the empty-weight row above gross, so that message appears first, and add a test for a truck with no stored empty weight. (12 minutes)
  - Rewrite the Send Truck Back instruction in change 1 so a recalled truck returns to the In Yard list with its empty weight, and add a test for it. (15 minutes)
- **27 minutes** (counts)
  - In change 4, move the missing empty-weight message ahead of the missing gross message, say it is checked first, and add a test using a truck with no stored empty weight. (12 minutes)
  - Rewrite the Send Truck Back instruction so a truck recalled from the In Yard list returns there with its empty weight before the ticket clears, and add a matching test. (15 minutes)
- **27 minutes**
  - In change 4's message table, put the missing empty weight ahead of the missing gross weight, and add a pass test using a truck with no stored empty weight. (12 minutes)
  - Rewrite the Send Truck Back instruction in change 1 so a truck recalled from In Yard returns there with its empty weight and time, and add a matching pass test. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For a truck with no stored empty weight, the new error message says gross is missing and to capture. The program stores that capture as the empty weight, so following the message twice saves a 0 lb ticket. The empty weight should be checked first. *(reasoning or advice)*
2. "Send Truck Back" simply clears the ticket. For an overweight truck recalled from the In Yard list, that erases its only empty weight, so it would have to be emptied and reweighed. The truck and its empty weight should return to the list. *(reasoning or advice)*

Slips that would do no harm:

1. The memo gives the best daily median ticket time as 41.5 seconds, on March 11. By its own counting method, which leaves out duplicate tickets, it is 41. The conclusion that no day reached 40 still holds. *(fact or figure)*

The verdict: A thorough, well-evidenced memo: it finds the right five tickets to void, fits its changes into 29 of 30 hours and answers both customer questions. Two build instructions mishandle trucks with no stored empty weight and need correcting before work starts.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every change has buildable instructions, exact message wording, counted log evidence and a pass test, and the plan fits the developer's 30 hours. | It turns the trial log into nine ranked, buildable changes within the 30 hours, each with exact wording, counted evidence and a pass test. | Every change comes with build instructions, exact message wording, counted trial evidence and a pass test, all fitted inside the developer's 30 hours. |
| What holds it back | Two instructions mishandle trucks without a stored empty weight: one message can lead to a zero-pound ticket, and one button erases the weight. | Two instructions mishandle trucks without a stored empty weight: one message can lead to a 0 lb ticket, and Send Truck Back erases the tare. | Two instructions mishandle trucks without a stored empty weight: one message can lead to a zero-pound ticket, and one button erases the recalled empty weight. |
| Why this grade | It answers everything asked, finds the right five tickets to void, and gives the developer a ranked, costed plan with pictures. Two flaws affect only the few trucks weighed empty first and are easily fixed during building. | It answers everything asked, finds the five tickets to void, fits the developer's hours and shows the proposed screens. The two design errors affect uncommon truck cases and are quickly corrected; most professionals would deliver less. | It answers everything asked, names the five tickets to void, and gives the developer clear, well-evidenced instructions with pictures. The two design gaps affect only less common trucks and are quickly corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The priorities, evidence, hours and answers for Ms. Hollis are sound and usable. Two build instructions, followed as written, would mishandle the five trucks with no stored empty weight, so they need short corrections before the developer starts.
  - Rewrite the Send Truck Back instruction so a truck with no empty weight on file returns to the In Yard list with that day's empty weight kept. (10 minutes)
  - Change the missing-weight messages and their order so trucks with no empty weight on file are asked for the empty weight first, not the loaded weight. (10 minutes)
- **22 minutes** (counts). The priorities, evidence, screen picture and answers for Ms. Hollis are ready to use. But the developer will build exactly what is written, and two instructions mishandle trucks with no empty weight on file. Both are quick corrections.
  - Change the "Send Truck Back" instruction so a truck with no empty weight on file returns to the In Yard list with that day's empty weight kept. (12 minutes)
  - Correct the missing-weight messages so a truck with no empty weight on file is asked for its empty weight first, not its loaded weight. (10 minutes)
- **25 minutes**. The priorities, evidence and answers for Ms. Hollis hold up. But the programmer will build exactly what is written, and two instructions mishandle the five trucks with no empty weight on file. Both are quick to correct.
  - Change the "Send Truck Back" instruction so a truck with no empty weight on file returns to the In Yard list with that day's empty weight kept, and add a test. (15 minutes)
  - In the missing-entry messages, ask for the empty weight before the loaded weight, and reword both so following them cannot save a 0 lb ticket. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For trucks with no empty weight on file, the new missing-weight message asks for the loaded weight first. The program stores that first weighing as the empty weight, so following the message twice saves a 0 lb ticket. The empty weight should be asked for first. *(does not work)*
2. The new "Send Truck Back" button wipes the whole ticket. Five trucks have no empty weight on file, so the one taken that day is lost and they must be emptied and reweighed. The button should return them to the In Yard list with that weight. *(reasoning or advice)*

Slips that would do no harm:

1. The best day's typical ticket time is given as 41.5 seconds on March 11. By the document's own counting method it is 41. The conclusion that no day reached the 40-second requirement still holds. *(fact or figure)*

The verdict: A thorough, well-evidenced plan that fits the 30 hours, names the right five tickets to void and answers both customer questions correctly. Two instructions need fixing before building: both mishandle the weights of trucks with no empty weight on file.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns the trial log into a ranked 29-hour build list with exact wording, evidence and pass tests, and correctly names the five tickets to void. | Every change has exact build instructions, message wording, a picture, log evidence and a pass test, ranked within the developer's 30 hours. | Every change has exact wording, a mock-up, log evidence and a pass test, and the five tickets to void are correctly identified. |
| What holds it back | For the few trucks without a stored empty weight, the Send Truck Back button and the missing-weight message would lose or mis-store that weight. | Two instructions mishandle trucks with no stored empty weight: one can lead to a 0 lb ticket, the other discards a weight already taken. | For the few trucks without a stored empty weight, two new instructions would lose that weight or lead to a zero-pound ticket. |
| Why this grade | Everything asked for is here, and the developer could start work from it. The void list matches the log. Two instructions fail for a handful of trucks, but both are quick to correct and the main advice stands. | It answers everything asked, finds the five tickets to void, and gives the developer buildable, well-evidenced changes. Two design faults affect only the few trucks without a stored empty weight and are easily corrected. | The developer could start building from it Monday, and both customer questions are answered correctly with useful cautions. Two design slips affect only a handful of trucks and are quickly fixed; most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The document says practice 'has not reduced the mistakes that make operators redo tickets'. The table leaves out the redo mistake that fell most: unsaved tickets erased with Clear. It should have been shown, although the answer that the program must change still stands.
  - Dropped: The 9 and 6 counts are right, but the drop is small, the total of 15 is disclosed, and the conclusion stands. No weekly split was requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Voidable tickets re-derived from the log: 52073, 52142, 52266, 52333 and 52444 are right, with correct details. Total is 111.14 tons, and I found no others.
- Overweight figures (61 messages, 39 gravel trains, 9 unwarned, 31 over own limit, 10 other semis on file): all match.
- Void box figures (27 tickets opened, 16 canceled first, 13 later voided, 6 and 10 by week): all match.
- Error 214 figures (74 tickets, 63 PO, 11 product, 32 repeated, median 36 s, 44 min, 206 PO loads): all match.
- Ticket time medians (49 s overall, 52 and 45 s by week, 422 loads, 40 s for clean tickets) match. The best-day figure does not.
- Customer figures (7 voids, 55 corrections, 49 within two lines, 82 of 440 repeat visits): all match.
- F2/F9, refused captures, Clear and lock counts and retyping medians: all match.
- Hours: the nine changes add to 29 and use the developer's own sizes.
- Contrast ratios recalculated for present and proposed colors: all as stated.
- Ran the demo in Chrome: pressing Enter twice on the overweight message gives three tickets for one load, as claimed.
- Ran the demo with a truck that has no stored tare, doing what the proposed change 4 messages say: it saved a 0 lb ticket.
- Viewed all nine page images: figures are legible and match the text.

Inspector 2:

- Recomputed ticket times from the log: 422 loads, median 49 s overall, 52 s in week 1 and 45 s in week 2. All match.
- Searched for repeat saves and for overweight loads that were re-ticketed: exactly 52073, 52142, 52266, 52333 and 52444 remain on file, 111.14 tons in all. Matches.
- Checked every overweight count (61 notices, 39 gravel trains within limit, 9 over limit with no message, 31 over their own limit, 10 other semis still on file). All match.
- Checked the void box (27 tickets, 16 with Cancel first, 13 voided later), refused saves (74; 63 PO and 11 product; 32 repeated), F2/F9 presses (194), refused captures (263) and erased tickets (15 by Clear, 9 by lock). All match.
- Checked the wrong-customer counts (7 voided, 55 corrected, 49 of those one or two lines away) and the repeat-visit figure (82 of 440). All match.
- Recalculated contrast ratios for the present and proposed colors. All match, and the proposed colors pass 4.5 to 1.
- Checked hours against the developer notes: total of 29, or 31 if the boxes are extra. Correct.
- Ran the demo: pressing Enter with the overweight notice open saves the ticket again each time. The claimed fault is real.
- Ran the demo with a loaded truck that has no stored tare, following the proposed change 4 messages: the result is a 0 lb net ticket.
- Ran the demo with EB77 recalled from In Yard, then cleared the ticket as 'Send Truck Back' would: the tare is lost and does not return.
- Viewed all nine pages and the mockups: readable, with figures that agree with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tickets still on file that should be void: 52073, 52142, 52266 and 52444 (second copies of 52072, 52141, 52265 and 52443: same truck, customer, product and weights, saved seconds apart, no VOID\_OK) and 52333 (DU21 sent back overweight on March 10, void box closed with Cancel, re-ticketed as 52339). Five tickets, 111.14 tons (85.45 duplicate plus 25.69). Void was also tried and closed with Cancel on 52073 and 52266.
   - The work **agrees**
2. Ticket time, stored-tare trucks, last TRUCK to SAVE\_OK: median 49 s over 422 tickets; week 1 52 s, week 2 45 s. Still above the 40 s requirement and the 34 s of release 3.6. The slowest operator, VF, is at 52 s in week 2.
   - The work **agrees**
3. Will practice cure it? Partly. Unused F2/F9 presses fell from 158 in week 1 to 36 in week 2. Others did not fade meaningfully: error 214 tickets 37 and 37, duplicate saves 6 and 5, Clear on an unsaved ticket 9 and 6, unfinished tickets lost to the lock 5 and 4, customer changed before saving 26 and 29, capture refused 125 and 138. The program needs to change.
   - The work **agrees**
4. Duplicates are a top priority: 11 duplicate saves, 7 voided and 4 not. Cause: the finished ticket stays on screen with Save & Print active, and the confirmation is small, pale and gone in 1.5 seconds. Fix: clear the form after saving and keep a visible 'Ticket nnnnn saved' message. This also ends the routine Clear click that feeds the 15 accidental clears.
   - The work **agrees**
5. The gross message breaks 3.2.9 and 3.2.10: it appears after saving and uses a fixed 80,000 lb. Of 61 notices, 39 were gravel trains within their 154,000 limit (false alarms) and 22 were real; 9 tickets over a lower truck limit got no notice (52025, 52046, 52144, 52253, 52267, 52369, 52430, 52466, 52480). 10 tickets were voided as overweight. Fix: warn at capture or before saving, against Max Gross (80,000 if blank), without blocking.
   - The work **agrees**
6. Error 214 hit 74 tickets (106 presses): 63 for PO, 11 for product; median about 36 s from first refusal to saved ticket. Requirement 3.2.6 says the missing entry must be named. Void box: 16 of 27 tickets on which it was opened had it closed with Cancel first; relabel, for example, 'Void ticket 52333?' with 'Void ticket' and 'Keep ticket'.
   - The work **agrees**
7. Beta 3 must fit 30 hours. One sound set is 26: after-save behavior 4, gross check 4, error 214 3, tabs and F2/F9 3, move Clear and darken labels 2, PO-required marker 1, motion wording 1, void wording 1, sort customers by name 1, find by name 6. Keeping a ticket through a lock (10) and last customer per truck (8) then go to 4.1. Other splits are acceptable if they fit and cover duplicates, gross warning, error 214 and void wording.
   - The work **agrees**
8. Requests to decline: typing weights by hand when the scale is slow to settle (3.2.2, 3.2.3), and touch screen, which is outside this release (3.3). Capture in motion must stay blocked and the five-minute lock must stay (3.2.12); dark scheme (12 hours) can wait. Label contrast is about 2.5 to 1 (#9AA7B0 on white) against the required 4.5 to 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
