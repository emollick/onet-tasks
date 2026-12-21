# Write the scale house operator guide

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1274

> **O\*NET task:** Write or contribute to instructions or manuals to guide end users.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write an illustrated operator guide, ending in a one-page cheat sheet, for two scale house clerks starting on a stone yard's new truck-weighing program. |
|:---|:---|
| Employer (invented) | Locust Point Scale & Systems, Baltimore, MD |
| To hand over | Operator guide as a Word document and matching PDF |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 18) |
| Left for a person after the AI | **19 minutes**, so 98.1% of a person's time is saved (three judges: 18 minutes, 19 minutes, 20 minutes) |
| Judges from other companies say | Muse Ember: 45 minutes; GPT-6.1 Terra: 49 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Locust Point Scale & Systems: Work Order 26-0431**
>
> | | |
> |---|---|
> | Customer | Curtis Creek Stone Supply, Baltimore (job 26-0312) |
> | Opened by | Carolyn Delgado, Customer Support |
> | Assigned to | Robert Tidwell |
> | Opened | Tuesday, May 19, 2026 |
> | Due | Friday, May 22, 2026 |
> | Subject | Operator guide for Weighbill 2.0 |
>
> Hi Robert,
>
> Curtis Creek switches to Weighbill 2.0 on Monday, June 1, and I'm training Hector and Henry on Thursday the 28th. Could you write the operator guide for them? The 1.6 guide is all green screens, so please start fresh.
>
> It's for the two people at the scale window, and it should take them from signing on in the morning to closing the day: weighing in and out, stored tares, taking payment, fixing a ticket, and what to do when the program stops them with a message. Please cover all of those messages, since that's what they'll call us about. Kathleen sent a lovely long note about how they work and what the guys are asking, and I'd like every one of their questions answered in there.
>
> Please make the last page a one-page cheat sheet they can tape up by the window.
>
> Leave out installation, the settings file and the office side. I'll handle those with Anthony.
>
> I'd like the guide as a Word file, so I can touch it up after training, and the same thing as a PDF to print for their binder.
>
> Attached:
> - `weighbill.py`, the version going in on June 1 (`--demo` runs it with practice data)
> - `weighbill.ini`, their settings, so the limits in the guide are theirs
> - `Weighbill 2.0 screens.docx`, screen captures you can use
> - `Kathleen Dominguez - scale house guide.eml`
>
> For the "who to call" part, support is 410-555-0139, Monday to Friday 7 to 5 and Saturday 7 to noon.
>
> Thank you so much. This is going to make the 28th a good day!
>
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kathleen Dominguez - scale house guide.eml](inputs/Kathleen%20Dominguez%20-%20scale%20house%20guide.eml) · email, 3 KB
- [Weighbill 2.0 screens.docx](inputs/Weighbill%202.0%20screens.docx) · Word document, 1.0 MB
- [weighbill.ini](inputs/weighbill.ini) · INI file, 1 KB
- [weighbill.py](inputs/weighbill.py) · Python code, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Weighbill 2.0 Operator Guide.docx](output/Weighbill%202.0%20Operator%20Guide.docx) · Word document, 238 KB
- [Weighbill 2.0 Operator Guide.pdf](output/Weighbill%202.0%20Operator%20Guide.pdf) · PDF, 440 KB

Weighbill 2.0 Operator Guide.pdf (the first 1 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Weighbill 2.0 Operator Guide.pdf, page 1" width="300"></a>

Weighbill 2.0 Operator Guide.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Weighbill 2.0 Operator Guide.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn, the operator guide is ready as a Word file and a matching PDF: 16 pages, with the cheat sheet last. It answers all ten of Kathleen's questions and covers all 35 messages, word for word as they appear on screen, with Curtis Creek's own limits. I checked the steps against the practice version as I wrote.
>
> **Worth showing on the 28th, because the program doesn't warn them**
> - **F4 can bill the wrong customer.** It uses whichever customer the truck was last weighed in under, and correcting a ticket doesn't change that. The guide has them check the name every time and gives a workaround. I'd like to see this fixed in the program.
> - **Changing the material at weigh-out clears the PO and payment.** They should change the material first.
> - **Enter works like the green button.** On the F10 screen, that can close the day for good.
> - **If they forgot to close last night, F10 won't do it.** They need the Close button on the sign-on screen.
>
> **Please check before June 1**
> - **Ticket printing:** In my Chrome test, both ticket copies came out on one sheet. Try it on their laser printer. If it does the same there, they'll have to cut the sheet, and the guide doesn't mention that.
> - **Trucks already on file:** Ask Anthony whether trucks, gross limits and tares will be loaded. If not, every sale truck needs its registration card on the first visit, and nobody can use F4 until tares are stored.
>
> **Please confirm with Kathleen; these are my assumptions**
> - A truck that arrives after closing comes back the next open day and doesn't get a paper ticket.
> - The extra yard copy from a reprint goes in the green tray.
> - If they spot the wrong customer before saving, they save the ticket anyway, then void and correct it. If the program insists on a PO or payment first, they enter NONE and Cash.
> - The only number I had for her and Peter is the yard's main line, 410-555-0162. You may want to add a cell number for when the power is out.
>
> I took one extra screen picture from the practice version, for the forgotten close. Print the guide single-sided so the cheat sheet can come out and go up by the window. If your edits move pages, press Ctrl+A then F9 in Word to update the page numbers, and save a new PDF.
>
> Files are in output/:
> - Weighbill 2.0 Operator Guide.docx
> - Weighbill 2.0 Operator Guide.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 19 minutes | 3 | 1 |
| Without it | 17 minutes | 4 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers every task, message and question asked for, in clear steps with a one-page cheat sheet. The gaps concern unusual combinations, mostly visible on screen, and the Word file can be touched up after training as planned.
- **17 minutes** (counts). The guide is clear, covers every question and message, and closely matches the program. A few steps, followed as written, could print a wrong ticket or miss an overweight truck. Short added sentences fix them before printing.
  - In the wrong-customer steps on pages 7 and 10, say to clear or replace the old purchase order number already sitting in the box. (5 minutes)
  - On page 5, tell operators to check the material again when a driver returns with his order number, because leaving the screen undoes any change. (4 minutes)
  - On page 13, warn that a new truck switched from Delivery to Sale gets no overweight check, so its weight must be compared with the registration card. (8 minutes)
- **18 minutes**. The guide is clear, complete and matches the program almost everywhere. Three short gaps could let staff following it print a ticket with the wrong order number or stone, or release an overweight truck. Each needs a sentence or two.
  - In the wrong-customer instructions, say the order number box still holds the first customer's number and must be cleared or replaced, then remake the PDF. (8 minutes)
  - On page 5, tell the operator to check the stone type again when a driver returns with his order number, because leaving the screen undoes any change. (4 minutes)
  - Where page 13 says to switch a delivery to a sale, warn that a new truck has no weight limit on file, so check its registration card. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The wrong-customer fix says to type a purchase order number if the customer needs one. It never warns that the box already holds the first customer's number, so the corrected ticket can print with another company's number. It should say to clear or replace it. *(missing)*
2. For a driver with no purchase order, page 5 says to leave the screen, then later type the number and save. Leaving also undoes any material change, so the ticket prints the wrong stone and price. It should say to check the material again. *(missing)*
3. Page 11 says no ticket prints until an overweight truck is under its limit. A new truck entered as a Delivery has no limit on file, so switching it to Sale, as page 13 advises, prints a ticket with no weight check. *(fact or figure)*
4. For the 'charge accounts only' message, page 14 gives steps that suit only a loaded truck with a stored empty weight. An empty truck being stored hits more stops; it should be weighed in under the right customer, then stored again. *(reasoning or advice)*

Slips that would do no harm:

1. Page 5 says changing the material clears the purchase order number. It clears only one typed on that screen; a number entered when the truck weighed in comes back. *(fact or figure)*
2. The advice for 'The weight is still moving' is just to press the button again. At the first sign-on of the day the name list has gone back to Hector, so Henry must pick his name again first. *(missing)*
3. Page 2 says Enter always does the same as the green button. On screens that open with nothing selected, such as the first weigh-out screen, Enter does nothing until the operator clicks or tabs into the form. *(fact or figure)*

The verdict: A clear, well-organized guide that covers all 35 program messages, answers all ten of the yard's questions and ends with a one-page cheat sheet. A few correction steps leave out warnings, so some tickets could print with the wrong order number, material or no weight-limit check.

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
| What it does best | It covers every program message and all ten of Kathleen's questions with short, findable steps that match how the program really behaves. | Every program message and all ten of the operators' questions get a short, practical answer, easy to find from the first page. | It answers all ten of the operators' questions and every program message with short, practical steps that are easy to find at a busy window. |
| What holds it back | A few correction steps omit warnings, so a fixed ticket could carry the wrong purchase order number or the wrong stone. | A few correction steps miss traps, such as the old purchase order number or material carrying over onto the new ticket. | The wrong-customer fix never warns that the first customer's purchase order number is still in the box and could print on the corrected ticket. |
| Why this grade | The guide is complete, easy to use at the window and ready to print, with a good cheat sheet. Its mistakes sit in less common situations and take a few added sentences to fix; most professionals would miss more. | It covers everything requested, matches how the program really behaves, and includes a usable one-page cheat sheet. The confirmed mistakes sit in less common situations, need only a sentence each to fix, and most professionals would miss them too. | Everything requested is there: the full day, every message, all ten questions, and a one-page cheat sheet, in Word and PDF. A few less common situations need an added warning, but most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The guide is complete, clear and fits how the window works. A few instructions, followed exactly, could print a ticket with the wrong stone, price or purchase order number, so those lines need correcting before training.
  - In the wrong-customer steps, tell operators to clear or replace the old customer's purchase order number, which the program leaves in the box, then save a new PDF. (8 minutes)
  - In the missing purchase order advice, add that the operator must check and reset the material on reopening the truck, because leaving the screen undoes any change. (5 minutes)
  - Correct the advice for a day report that didn't print: after closing a forgotten day, print again while the report is showing, because F10 opens today's closing. (5 minutes)
- **19 minutes** (counts). The guide is complete, clear and answers every question asked. But following two of its procedures can print a ticket with the wrong stone, price or order number without warning, so a few sentences need correcting before training.
  - In both places that explain fixing a wrong customer, say the old customer's order number is already filled in and must be cleared or replaced. (8 minutes)
  - In the steps for a driver with no order number, say to check the material again on return, because leaving the screen undoes any change. (5 minutes)
  - Correct the advice on a day report that didn't print: after closing a forgotten day, print again before leaving the report. Then save a fresh PDF. (6 minutes)
- **20 minutes**. The guide is complete, clear and fits how the yard works. But two everyday procedures, followed as written, can print a ticket with the wrong stone and price or another company's order number, with no warning.
  - Where a driver has no purchase order number, tell operators to recheck and reset the material when they reopen the truck, because leaving the screen undoes any change. (8 minutes)
  - In both sets of wrong-customer steps, say to clear or replace the old customer's purchase order number, then check the page layout and save a new PDF. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a driver has no purchase order number, the guide says press Esc, reopen the truck later, type the number and save. Esc also undoes any material change, so the ticket can print the wrong stone and price. It should say to recheck the material. *(missing)*
2. The steps for fixing a wrong customer never say the old customer's purchase order number is already in the box. Unless it is cleared or replaced, the corrected ticket prints with another company's number, and the program gives no warning. *(missing)*
3. If the day report didn't print, the guide says F10 brings it back. After closing a forgotten day the next morning, F10 opens today's closing screen instead. The operator should print again while the report is still showing. *(fact or figure)*

Slips that would do no harm:

1. The guide and the message say changing the material clears the purchase order number. Only a number typed on that screen is cleared; one entered when the truck first weighed in stays. *(fact or figure)*

The verdict: A clear, well-ordered guide that answers all ten questions, explains all 35 messages and uses the yard's own limits. Three procedures need fixing before training: two can print a wrong ticket without warning, and one fails to bring back a missed day report.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It answers all ten yard questions and every program message in short, plain steps that operators can find quickly with a truck waiting. | It answers all ten of the yard's questions and explains every program message with a practical action, in short steps matched to numbered screen pictures. | It covers every program message and all ten of Kathleen's questions with short, practical steps two window operators can find quickly. |
| What holds it back | A few recovery steps leave out a needed check, so a ticket could print with the wrong material or another company's purchase order number. | The wrong-customer fix never warns that the old customer's purchase order number is still filled in, so a corrected ticket can carry the wrong number. | A few recovery steps miss program traps, so a corrected or reopened ticket could print the wrong purchase order number, stone or price. |
| Why this grade | Complete, easy to use at the window, and it warns of program traps most writers would miss. Three less common recovery steps need a sentence added, which Carolyn can do in Word before training. | Complete, easy to use at a busy window, and it catches program traps most writers would miss. Three less common situations have gaps that could cause a wrong ticket or confusion, but each needs only a one-line fix. | Complete, easy to follow and fitted to this yard, with useful warnings about program traps most writers would miss. Three recovery instructions need correcting, but they affect less common situations and are quick edits before training. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 35 entries in the program's MSG table with the guide: every one is there, word for word, with Curtis Creek's limits from weighbill.ini (40 lb, 2,000 lb, 120,000 lb, 20 lb, 60 days, 500 lb, \$150.00, \$5.00)
- Ran weighbill.py --demo and followed the 'F4 shows the wrong customer' workaround on page 6: it works and uses no ticket number
- Ran the forgotten-close steps on page 11: the red box, the Close button and the failure of F10 all behave as described
- Ran the report reprint tip on page 9 after a late close of the previous day: F10 does not bring that report back
- Ran the wrong-customer correction on page 10 in the demo: the old customer's PO stays on the new ticket
- Read the code behind PINs, void and correct, stored tares, payment, over-limit, reprint and drawer count against the guide's steps: they agree apart from the items listed
- Checked all ten of Kathleen's questions, her house rules, phone numbers, hours and names: all present and correct
- Checked every page reference in the 16-page PDF and compared the PDF text with a fresh render of the Word file: references land on the right pages and the two match
- Looked at all 16 pages: callout numbers match the steps, nothing overlaps or is cut off, and the cheat sheet fits on the last page

Inspector 2:

- Ran weighbill.py --demo with Curtis Creek's ini and drove weigh-in, weigh-out, F4, cancel, sign-on and forgotten-close steps as the guide gives them: they work, except the 'No PO' path after a material change
- Compared the guide with all 35 entries in the program's MSG table: every one is present and worded as on screen
- Checked the limits against weighbill.ini (2,000 / 120,000 / 20 / 40 lb, 60 days, 500 lb, \$150.00, \$5.00, 2 copies): all correct
- Checked all ten of Kathleen's questions and her house rules, hours and phone numbers: all covered and correct
- Ran the 'F4 shows the wrong customer' workaround: the truck comes off the list, goes in under the new customer, cancels, and F4 runs again
- Forgotten close: F10 shows today, the Close button for the old day appears after the red box, as the guide says
- Looked at all 16 PDF pages: page references, callout numbers and pictures match the steps; the cheat sheet fits on the last page; the Word file also makes 16 pages

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 45 minutes**. The guide otherwise covers the whole day, all messages and the cheat sheet, but four procedures can silently print a wrong ticket or leave an operator stuck. Fixing those sentences in Word and PDF makes it safe to train from.
  - In the wrong-customer correction, warn that the PO box already holds the first customer's number and must be cleared or replaced. (10 minutes)
  - In the no-PO steps, tell the operator to check the material again on return because leaving the screen undoes a material change. (8 minutes)
  - Qualify the overweight rule and Delivery-to-Sale advice so a new truck with no limit on file gets its limit entered before a Sale ticket can print. (15 minutes)
  - Fix the charge-accounts-only advice for an empty truck being stored to weigh it in under the right customer, then store the tare again. (12 minutes)
- **GPT-6.1 Terra (OpenAI): 49 minutes**. The guide is otherwise usable, but these instructions can produce incorrect tickets or operator records, or leave a truck’s weight unchecked.
  - Correct the overweight advice: a new truck switched from Delivery to Sale may have no limit checked, so require a manual limit check before issuing a ticket. (12 minutes)
  - Tell operators returning after a missing purchase order to check and, if necessary, reselect the material before saving. (7 minutes)
  - In wrong-customer corrections, tell operators to clear or replace the previous customer’s purchase order number. (6 minutes)
  - Add the empty-truck recovery for the charge-accounts-only message: weigh in under the right customer, then store the tare again. (9 minutes)
  - Correct the explanation of what happens to the purchase order when material changes, including the number carried over from weigh-in. (5 minutes)
  - For a moving-weight message at first sign-on, tell Henry to select his name again before retrying. (5 minutes)
  - Regenerate the PDF from the corrected Word guide and check the page references and one-page cheat sheet. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Site limits come from weighbill.ini, not the code defaults: zero check within 40 lb either way; weight must hold 3 seconds to show STEADY; lightest truck weight 2,000 lb; most 120,000 lb; typed weights in steps of 20 lb; stored tare good for 60 days; 'is it empty' question when a new tare differs by more than 500 lb; 2 ticket copies; starting cash \$150.00; drawer note needed when off by more than \$5.00; sales tax 6%.
   - The work **agrees**
2. The program has 35 operator messages, all in the MSG table of weighbill.py (4 signing on/closed day, 6 taking a weight including PIN, 12 weighing in and out, 5 stored tares, 5 tickets, 3 end of day). The guide needs what each means and what to do. ON\_HOLD and ZERO\_SKIPPED are notices; the others stop the step with nothing saved.
   - The work **agrees**
3. Payment is collected only on a Sale when the customer is COD (CASH SALE) or on hold; charge accounts are not asked. Example from the captures: 16,180 - 9,020 = 7,160 lb = 3.58 tons x \$41.50 = \$148.57 + \$8.91 tax = \$157.48.
   - The work **agrees**
4. Wrong material loaded (question 1): no need to start over; change Material on the second weigh-out screen before Save and print. PO can also be filled in there. Customer cannot be changed there; it is corrected on the ticket.
   - The work **agrees**
5. Wrong customer, truck gone (question 2): F6, Open, Void or correct, pick a reason, 'Void it and print a corrected ticket', supervisor PIN. Same day and before closing only; it keeps the weights and prints a new number marked REPLACES. Give back or refund the old payment as told. After the day is closed, the office issues a credit. A ticket that used a stored tare cannot have its truck number corrected or go back on the yard list; void only and start again with F4.
   - The work **agrees**
6. Other questions: (3) Cancel on the yard list, no ticket number used; (4) NO SIGNAL: type the indicator weight plus supervisor PIN, ticket says MANUAL WEIGHT; (5) F6, Open, Reprint, marked REPRINT n; (6) click Change and pick the name, nothing to close and no new zero check; (7) tick 'Keep them open for tomorrow'; (8) no weighing until the next day, so close only when the gate is done; (9) sign-on refuses until the missed day is closed with its button, then sign on again for today; (10) no override exists, back to the loader, then weigh out again.
   - The work **agrees**
7. Stored tares (F4/F8) are for charge accounts only, the truck must have been weighed here before, and F4 makes a sale with one weighing. F8 is done with the truck empty on the scale.
   - The work **agrees**
8. End of day: expected drawer = \$150.00 + cash tickets that are not void. In the captures \$150.00 + \$215.64 = \$365.64; counted \$365.00 is \$0.64 short, within \$5.00, so no note. Closing cannot be undone. Day report goes on top of the yard copies with checks and card slips; cash above \$150.00 goes in the drop safe.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
