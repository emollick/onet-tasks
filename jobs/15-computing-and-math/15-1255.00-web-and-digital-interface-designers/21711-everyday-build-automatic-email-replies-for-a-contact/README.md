# Build automatic email replies for a contact form

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21711

> **O\*NET task:** Respond to user email inquiries, or set up automated systems to send responses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and build eight topic-specific automatic reply emails for a supply company's contact form, the rules that choose between them, and a proof for team sign-off. |
|:---|:---|
| Employer (invented) | Agua Fria Pipe & Supply, Phoenix, AZ (about 1,400 employees) |
| To hand over | Zip of eight HTML and plain-text email templates with a rules CSV, plus a PDF proof |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WEB-2217: Contact form auto-replies, one per topic**
>
> | | |
> |---|---|
> | Queue | Web Design |
> | Requested by | Jacqueline Yang, Digital Marketing |
> | Opened | Tue 3/10/2026, 11:52 AM |
> | Needed | Fri 3/13, noon |
> | Priority | High |
>
> Typing this between meetings, sorry.
>
> The new contact form has been in pilot since 2/23 and everybody still gets the old "Dear Valued Customer" thank-you. Joe's people are fielding "did you get my message" calls, and the branches get thanked for entries they typed in themselves at the counter. I want each topic to send its own reply: when a person will get back to them, what they can do right now, and what to send us so we don't go back and forth.
>
> Please build the full set so Jonathan can load it into Formlane and go live Monday 3/16:
>
> 1. **contact-autoreplies.zip**: the HTML and plain-text file for each of the eight emails in the topics sheet, plus **rules.csv** to import.
> 2. **autoreply-proofs.pdf**: all eight as the customer will see them, one per page, subject line showing, filled in from real pilot entries. I'm sending this to the owners for sign-off and none of them will open an HTML file.
>
> The owners wrote their own notes in the sheet. Those are notes, not copy. You write the copy, but keep their facts and times.
>
> Rules stuff: no auto-reply at all when counter staff entered it, whatever else is on the entry. Ingrid wants nothing sent for Careers. Ashley's goes to anyone who ticked the accessibility box.
>
> Attached:
> - contact-form-topics.xlsx (owner notes, links tab)
> - contact-form_export.json (the form as it is now)
> - pilot-submissions CSV (two weeks, 60 entries)
> - service email guide v2.1
> - Formlane help page on auto-replies
> - generic-ack_current.html (what goes out today)
> - the logo, for your proofs. It's already hosted, address is in the guide.
>
> Back at my desk after 3.
>
> JY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFPS\_service-email-guide\_v2.1.pdf](inputs/AFPS_service-email-guide_v2.1.pdf) · PDF, 6 KB
- [afps-logo-email.png](inputs/afps-logo-email.png) · picture, 14 KB
- [contact-form-topics.xlsx](inputs/contact-form-topics.xlsx) · Excel workbook, 10 KB
- [contact-form\_export.json](inputs/contact-form_export.json) · JSON data, 9 KB
- [formlane-help\_auto-replies.pdf](inputs/formlane-help_auto-replies.pdf) · PDF, 7 KB
- [generic-ack\_current.html](inputs/generic-ack_current.html) · web page, 1 KB
- [pilot-submissions\_2026-02-23\_to\_2026-03-06.csv](inputs/pilot-submissions_2026-02-23_to_2026-03-06.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [autoreply-proofs.pdf](output/autoreply-proofs.pdf) · PDF, 171 KB
- [contact-autoreplies.zip](output/contact-autoreplies.zip) · ZIP archive, 23 KB

autoreply-proofs.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="autoreply-proofs.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="autoreply-proofs.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Jacqueline, the proofs are ready to send to the owners, and the zip is ready for Jonathan to load.
>
> - **autoreply-proofs.pdf**: eight pages, one email each. The subject, preview line, reply-to and who gets it are at the top of each page.
> - **contact-autoreplies.zip**: the HTML and plain-text file for each of the eight emails, plus `rules.csv`.
>
> **Please look at this one today.** On 2/27 Lorraine Moss at Moss & Daughters (AF-10441, 623-555-0169) wrote that she'd had an email saying your bank info changed and to wire to a new account. The only automatic reply she got was the generic thank-you. Please check that Steven's team has called her. I used her entry for the billing proof, so he will see it there too.
>
> **How the rules run, first match wins**
> 1. Entered at the counter: nothing is sent.
> 2. Accessibility box ticked: Ashley's reply, whatever the topic, Careers included.
> 3. Careers: nothing is sent.
> 4. Everything else: that topic's own reply.
>
> I ran all 60 pilot entries through a copy of these rules. 51 get the right reply, and nine get nothing: seven counter entries and two Careers. The third Careers entry had the box ticked, so it gets Ashley's.
>
> **Wording for the owners to check**
> - **Steven and Eric:** Formlane can't change the text by date or list size. The billing heading says "1 or 2 business days" and the quote heading says "1 to 3". The exact rule is in the first paragraph of each.
> - **Tammy and Joe:** "Call the branch" fills in the branch the customer picked on the form. If they chose "Not sure", it gives the Order Desk number in Tammy's email and Customer Service in Joe's.
> - **Tammy, Maria, Jonathan and Steven:** these emails repeat back the order or account number the customer typed, or say "not given". Customers can then spot a wrong one, such as the pilot order number that was a digit short.
> - **You and Ashley:** the main button in these two is a phone number, because calling is the most useful thing to do right then.
>
> **For Jonathan**
> - Upload the zip, then import `rules.csv` from inside it.
> - A workspace admin has to switch the form from Single to Rules. Until then everyone still gets the old thank-you.
> - I checked the layout in Chrome at desktop and phone widths, in dark mode and with images off. I couldn't test in Formlane, Outlook or Gmail, or open the live links. Please send himself one of each before Monday and click through them.
>
> The proofs show real customer names and messages, so keep them internal.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight emails carry the owners' facts, times and phone numbers. The sending rules correctly skip counter entries and Careers, and the proofs are clear enough to send for sign-off.
- **Nothing** (counts). All eight emails, the import rules and the sign-off proofs are there. The owners' facts, times and phone numbers match their notes, and counter entries and Careers get no email. It can go to the owners now.
- **Nothing**. All eight emails keep the owners' facts, times and phone numbers. The sending rules correctly skip counter entries and Careers and put the accessibility box first. The proofs are clear and ready to send to owners for sign-off.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All eight emails carry the right reply times, warnings, phone numbers and links, and still read properly when a customer leaves a field blank. The sending rules gave the right result on all 60 pilot entries, and the proofs are ready for sign-off. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The sending rules are in the right order, and every owner's facts survive in short, plain copy that still reads properly when fields are blank. | The rules run in the right order, and every blank field or missing branch has a fallback, so the set can load and go live as is. | Rules fire in the right order, and every email keeps the owner's facts, reads properly with blank fields, and opens with the reply time. |
| What holds it back | Small rough edges only: some plain-text lines run past the wrap width, and the quote email's main button serves only oversized files. | A few emails pack in many short owner facts, so they read slightly clipped, with the team name repeated just above the sign-off. | Small finish slips: the header rule looks dark rather than copper in the proofs, and some plain-text lines run past the wrap width. |
| Why this grade | All eight emails, the import file and the proofs are complete, correct and ready to load. Staff entries, Careers and the accessibility box are handled properly, and the proofs tell owners who gets each email. | All eight emails, the import rules and the sign-off proofs are complete, match the owners' facts and follow the style guide. It handles traps many would miss, such as staff entries, accessibility overriding Careers, and blank order numbers. | All eight emails, the import file and the sign-off proofs are ready to use. Counter entries and Careers stay silent, accessibility requests route correctly, and the owners' times and warnings are intact. Only cosmetic slips remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight emails keep the owners' facts, times and phone numbers. The sending rules follow the request, and the proofs are clear enough to sign off. The one garbled sentence in the covering message is still understandable.
- **Nothing** (counts). All eight emails carry the owners' facts and times. The sending rules gave the right result on all 60 pilot entries, and the proofs are ready for sign-off. The one garbled sentence in the message is still understandable.
- **Nothing**. All eight emails carry the owners' facts, times and phone numbers. The sending rules follow the request and the proofs are clear. The one garbled sentence in the covering message is still understandable and changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The covering message tells Jacqueline "Please send himself one of each before Monday", which is garbled. It should ask her to have Jonathan send himself a test of each email and click the links. *(wording)*

The verdict: All eight emails, the sending rules and the proofs are complete, keep each team's facts and reply times, and send the right reply for all 60 pilot entries. The only fault is one garbled sentence in the covering message about test emails.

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
| What it does best | The sending rules run in the right order and were checked against all 60 pilot entries, with every owner's facts and times kept. | The sending rules are in the right order, checked against all 60 pilot entries, and every owner's facts and times survive in plain, short copy. | The sending rules are in the right order, and every email keeps the owners' facts while handling blank form fields sensibly. |
| What holds it back | The covering message has a garbled line asking for test sends, and the design is plain, with headings that only give a range for two topics. | The covering message has a garbled line about test sends, and the emails were not tested in Outlook or Gmail, which it admits. | The covering message garbles the request for Jonathan to send himself tests, and Outlook and Gmail were not tested. |
| Why this grade | Everything asked for is there and ready to load. The right people get the right email, the copy is short and true to the owners' notes, and it flags a possible payment fraud most would miss. | All eight emails, the rules file and the proofs are ready to use and follow the company guide. It also spotted a customer reporting possible payment fraud. The only confirmed slip is one muddled sentence in the covering note. | All eight emails, the rules file and the proofs are complete, correct and ready to load. It also spotted a customer's possible payment-fraud report that needed a call. The only confirmed slip is one garbled sentence in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 60 pilot entries through rules.csv, first match wins: 51 sent and 9 suppressed (7 counter, 2 Careers). AF-10459 (Careers, box ticked) gets the accessibility reply. This matches the message.
- Checked rules.csv against the Formlane help page: header order, field IDs, operators, stored values, template IDs, rule-name lengths and reply-to addresses are all correct.
- Filled in the subject lines: the longest is 47 characters (limit 50), with the reference number last in brackets.
- Compared every reply time, phone number, phone hour, must-say and what-to-send item in the eight emails with the owner notes: all agree, and no branch hours are printed.
- Checked every link and tel: address against the links tab and phone column: all correct.
- Checked merge fields: all are valid form or system fields, the blocked message field is not used, and fallbacks are under 40 characters.
- Counted body words: 124 to 177 in the HTML (limit 180). Preview lines run 68 to 80 characters (range 40 to 90).
- Rendered all eight HTML files at 320 px wide, and one in dark mode: no overflow or unreadable text, and the header stays white.
- Looked at all eight proof pages: names, reference numbers, branch phones, account and order numbers match the pilot CSV, and nothing is cut off.
- Compared the plain-text files with the HTML: same information, full web addresses on their own lines, filled-in lines wrap at about 72 characters.
- Checked the message's claims about Lorraine Moss (AF-10441) and the order number that is a digit short (AF-10450) against the CSV: both true.

Inspector 2:

- Ran all 60 pilot entries through rules.csv, first match wins: 51 are sent the right template. Nine get nothing (7 counter entries, 2 Careers). The ticked Careers entry gets the accessibility reply. This matches the message.
- Checked rules.csv against the Formlane help page: header order, operators, field IDs, stored values, template IDs, reply-to addresses and rule name lengths are all valid.
- Subject lines with the reference filled in run 30 to 47 characters (limit 50), bracket last. Preview lines run 68 to 80 characters (limit 40 to 90).
- Compared reply times, phones, hours, must-says and links in all eight emails with the topics sheet and links tab: all match, and no branch hours are printed.
- Body word counts run about 123 to 179, under the 180 limit. All 16 template files are present and under 90 KB, with styles inline and the logo at its hosted https address.
- Merge fields: every ID exists on the form or in the lookup, the blocked message field is not used, and fallbacks are under 40 characters. Filled with blanks, the sentences still read properly.
- Rendered order-status and general at phone width, and order-status and online-account in dark mode: all readable, with no overflow or lost text.
- Viewed all eight proof pages: one email per page, subject showing, and the names, references, account, order and branch details match the pilot CSV. The header rule looked grey in the page image but is copper #A8481F in the PDF.
- Compared the plain-text files with the HTML: same information, with full web addresses on their own lines.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Template set: 8 emails, 16 files (.html and .txt each) named order-status, online-account, quote, returns-warranty, billing, website, accessibility, general. From the Template ID column of the topics sheet; Careers has none.
   - The work **agrees**
2. rules.csv needs 10 rules in the 14-column Formlane format, first match wins, in this order: (1) entered\_by\_staff equals yes -> do\_not\_send; (2) accessibility\_request equals yes -> send accessibility; (3) careers -> do\_not\_send; then one send rule for each of the other 7 topic values. The relative order of 3 and the 7 topic rules does not matter, but 1 must precede 2 and both must precede every topic rule. (An explicit careers rule could be omitted since no match sends nothing.) Stored values are used, e.g. website\_feedback -> website, other -> general.
   - The work **agrees**
3. Running those rules on the 60 pilot entries: 51 get a reply, 9 get none. None: 7 counter-staff entries (AF-10415, 10426, 10437, 10449, 10458, 10463, 10469) and 2 Careers (AF-10418, 10434). Sent: order-status 13, billing 8, online-account 6, quote 6, returns-warranty 6, general 5, website 4, accessibility 3.
   - The work **agrees**
4. The accessibility reply goes to AF-10428 (picked online account), AF-10433 (picked website) and AF-10459 (picked Careers), because the box overrides the topic.
   - The work **agrees**
5. Reply times stated: order-status 4 business hours; online-account 1 business day; quote 1 business day for 25 lines or fewer, otherwise 3; returns-warranty 2 business days; billing 1 business day, 2 in the first 3 business days of a month; website read within 3 business days with no promise of a personal reply; accessibility 2 business days from a person; general 2 business days.
   - The work **agrees**
6. Sender: all from Agua Fria Pipe & Supply <webforms@aguafriapipe.com>; reply-to by template: orderdesk@, websupport@, quotes@, returns@, credit@, webteam@, accessibility@, service@ (all aguafriapipe.com). Subjects end with [{{submission\_id}}] and are 50 characters or fewer when filled in (AF-10xxx plus brackets takes 10).
   - The work **agrees**
7. Must-says present: billing says do not email card or bank numbers, and that remittance changes are never sent by email, call 602-555-0163 first; returns says nothing comes back before an RGA number, with no promise of approval or credit; online-account says never send a password; order-status says call the branch if picking up today and will call is held 5 business days. No branch hours are printed anywhere; phone hours carry 'Arizona time'.
   - The work **agrees**
8. Blank-safe merge fields: order\_number is optional and branch\_name/branch\_phone are blank for 'not\_sure' (AF-10420, 10439, 10451, 10466), so any use needs a fallback of 40 characters or fewer or wording that reads without it (e.g. {{branch\_phone|602-555-0100}}). The message field cannot be merged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
