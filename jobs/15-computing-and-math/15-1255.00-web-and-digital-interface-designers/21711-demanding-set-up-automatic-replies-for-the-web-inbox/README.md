# Set up automatic replies for the web inbox

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21711

> **O\*NET task:** Respond to user email inquiries, or set up automated systems to send responses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the rules and email templates that answer or acknowledge a music rental company's web inbox, test them on 121 exported messages, and report what to expect. |
|:---|:---|
| Employer (invented) | Harwood Band & Orchestra, Dallas, TX |
| To hand over | Importable JSON rules file, HTML and text email templates, CSV test results and two-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **62 minutes**, so 94.8% of a person's time is saved (three judges: 52 minutes, 62 minutes, 80 minutes) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-inbox**  
> Thursday, January 15, 2026
>
> **Nathan Vandenberg** 9:12 AM  
> Morning. I need the new automatic replies for help@ and the website contact form built in ReplyDesk. The old one has been off since the portal moved on the 5th and people are hearing nothing. It goes live tomorrow at 5:00 PM. At that moment I'll apply it to everything still unanswered, and after that it handles whatever comes in.
>
> **Nathan Vandenberg** 9:14 AM  
> Files are in the folder. The mailbox export is all of Monday to Wednesday, 121 messages, none answered. Walter's notes cover the portal, Olga's sheet says who takes what. replay.py is ReplyDesk's dry run. autoreply_current.json is the old setup.
>
> **Nathan Vandenberg** 9:17 AM  
> Target is 60% of customers getting their full answer with nobody here touching it. That number goes in my board slides on the 27th. Everyone else gets a note saying we have their message and will be back to them within one business day, same as the old one.
>
> **Olga Watkins** 9:21 AM  
> Please don't send anybody an answer that's wrong for them. I'd sooner they waited for one of us. If they write in Spanish, answer in Spanish.
>
> **Christina Thomas** 9:26 AM  
> Can every reply carry the step-up sale? 15% off step-up horns through February 14, www.harwoodbandandorchestra.com/stepup. Brand card is in the folder.
>
> **Lisa Sullivan** 9:31 AM  
> Could they also show people their balance and next autopay date? Half my mail is that question.
>
> **Nathan Vandenberg** 9:38 AM  
> All good ideas, see what you can do. By noon tomorrow I need:
>
> 1. `autoreply.json`, ready to import
> 2. `templates/`, every reply as HTML and as plain text
> 3. `results.csv`, the dry run of your file on the Monday to Wednesday mail
> 4. `note.docx`, two pages at most, to me. I'll share it with the three above. What happens to the Monday to Wednesday mail when I switch it on, the number for my slide, what people are told about when they'll hear from us, and anything one of us has to decide or do.
>
> I'll import it myself, so the file has to load as it is.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [autoreply\_current.json](inputs/autoreply_current.json) · JSON data, 1 KB
- [harwood-logo.png](inputs/harwood-logo.png) · picture, 7 KB
- [harwood\_brand\_card.pdf](inputs/harwood_brand_card.pdf) · PDF, 48 KB
- [hours\_and\_routes\_spring\_2026.xlsx](inputs/hours_and_routes_spring_2026.xlsx) · Excel workbook, 8 KB
- [inbox\_jan12-14.mbox](inputs/inbox_jan12-14.mbox) · MBOX file, 142 KB
- [inbox\_queues.xlsx](inputs/inbox_queues.xlsx) · Excel workbook, 6 KB
- [portal\_switchover\_notes.docx](inputs/portal_switchover_notes.docx) · Word document, 38 KB
- [rental\_terms\_RA-25.pdf](inputs/rental_terms_RA-25.pdf) · PDF, 63 KB
- [replay.py](inputs/replay.py) · Python code, 13 KB
- [replydesk\_accounts\_2026-01-04.csv](inputs/replydesk_accounts_2026-01-04.csv) · CSV table, 70 KB
- [replydesk\_admin\_guide.pdf](inputs/replydesk_admin_guide.pdf) · PDF, 64 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [autoreply.json](output/autoreply.json) · JSON data, 174 KB
- [note.docx](output/note.docx) · Word document, 40 KB
- [results.csv](output/results.csv) · CSV table, 18 KB
- [templates/ack\_access.html](output/templates/ack_access.html) · web page, 4 KB
- [templates/ack\_access.txt](output/templates/ack_access.txt) · text, 1 KB
- [templates/ack\_billing.html](output/templates/ack_billing.html) · web page, 4 KB
- [templates/ack\_billing.txt](output/templates/ack_billing.txt) · text, 1 KB
- [templates/ack\_billing\_es.html](output/templates/ack_billing_es.html) · web page, 4 KB
- [templates/ack\_billing\_es.txt](output/templates/ack_billing_es.txt) · text, 1 KB
- [templates/ack\_billing\_plain.html](output/templates/ack_billing_plain.html) · web page, 4 KB
- [templates/ack\_billing\_plain.txt](output/templates/ack_billing_plain.txt) · text, 1 KB
- [templates/ack\_care.html](output/templates/ack_care.html) · web page, 3 KB
- [templates/ack\_care.txt](output/templates/ack_care.txt) · text, 1 KB
- [templates/ack\_care\_es.html](output/templates/ack_care_es.html) · web page, 3 KB
- [templates/ack\_care\_es.txt](output/templates/ack_care_es.txt) · text, 1 KB
- [templates/ack\_care\_plain.html](output/templates/ack_care_plain.html) · web page, 3 KB
- [templates/ack\_care\_plain.txt](output/templates/ack_care_plain.txt) · text, 1 KB
- [templates/ack\_gentle.html](output/templates/ack_gentle.html) · web page, 3 KB
- [templates/ack\_gentle.txt](output/templates/ack_gentle.txt) · text, 1 KB
- [templates/ack\_gentle\_es.html](output/templates/ack_gentle_es.html) · web page, 3 KB
- [templates/ack\_gentle\_es.txt](output/templates/ack_gentle_es.txt) · text, 1 KB
- [templates/ack\_one\_day.html](output/templates/ack_one_day.html) · web page, 3 KB
- [templates/ack\_one\_day.txt](output/templates/ack_one_day.txt) · text, 1 KB
- [templates/ack\_repair.html](output/templates/ack_repair.html) · web page, 3 KB
- [templates/ack\_repair.txt](output/templates/ack_repair.txt) · text, 1 KB
- [templates/ack\_step\_up.html](output/templates/ack_step_up.html) · web page, 4 KB
- [templates/ack\_step\_up.txt](output/templates/ack_step_up.txt) · text, 1 KB
- [templates/ack\_theft.html](output/templates/ack_theft.html) · web page, 4 KB
- [templates/ack\_theft.txt](output/templates/ack_theft.txt) · text, 1 KB
- [templates/ack\_theft\_es.html](output/templates/ack_theft_es.html) · web page, 4 KB
- [templates/ack\_theft\_es.txt](output/templates/ack_theft_es.txt) · text, 1 KB
- [templates/activate\_button.html](output/templates/activate_button.html) · web page, 4 KB
- [templates/activate\_button.txt](output/templates/activate_button.txt) · text, 1 KB
- [templates/activate\_button\_es.html](output/templates/activate_button_es.html) · web page, 4 KB
- [templates/activate\_button\_es.txt](output/templates/activate_button_es.txt) · text, 1 KB
- [templates/activation.html](output/templates/activation.html) · web page, 5 KB
- [templates/activation.txt](output/templates/activation.txt) · text, 1 KB
- [templates/activation\_es.html](output/templates/activation_es.html) · web page, 5 KB
- [templates/activation\_es.txt](output/templates/activation_es.txt) · text, 1 KB
- [templates/buy.html](output/templates/buy.html) · web page, 5 KB
- [templates/buy.txt](output/templates/buy.txt) · text, 1 KB
- [templates/buy\_es.html](output/templates/buy_es.html) · web page, 5 KB
- [templates/buy\_es.txt](output/templates/buy_es.txt) · text, 1 KB
- [templates/card.html](output/templates/card.html) · web page, 5 KB
- [templates/card.txt](output/templates/card.txt) · text, 1 KB
- [templates/card\_es.html](output/templates/card_es.html) · web page, 5 KB
- [templates/card\_es.txt](output/templates/card_es.txt) · text, 1 KB
- [templates/card\_number.html](output/templates/card_number.html) · web page, 4 KB
- [templates/card\_number.txt](output/templates/card_number.txt) · text, 1 KB
- [templates/card\_number\_es.html](output/templates/card_number_es.html) · web page, 4 KB
- [templates/card\_number\_es.txt](output/templates/card_number_es.txt) · text, 1 KB
- [templates/email\_change.html](output/templates/email_change.html) · web page, 4 KB
- [templates/email\_change.txt](output/templates/email_change.txt) · text, 1 KB
- [templates/email\_change\_es.html](output/templates/email_change_es.html) · web page, 4 KB
- [templates/email\_change\_es.txt](output/templates/email_change_es.txt) · text, 1 KB
- [templates/login.html](output/templates/login.html) · web page, 6 KB
- [templates/login.txt](output/templates/login.txt) · text, 2 KB
- [templates/login\_es.html](output/templates/login_es.html) · web page, 6 KB
- [templates/login\_es.txt](output/templates/login_es.txt) · text, 2 KB
- [templates/repair.html](output/templates/repair.html) · web page, 6 KB
- [templates/repair.txt](output/templates/repair.txt) · text, 1 KB
- [templates/repair\_es.html](output/templates/repair_es.html) · web page, 6 KB
- [templates/repair\_es.txt](output/templates/repair_es.txt) · text, 2 KB
- [templates/return.html](output/templates/return.html) · web page, 6 KB
- [templates/return.txt](output/templates/return.txt) · text, 2 KB
- [templates/return\_es.html](output/templates/return_es.html) · web page, 6 KB
- [templates/return\_es.txt](output/templates/return_es.txt) · text, 2 KB
- [templates/school\_login.html](output/templates/school_login.html) · web page, 4 KB
- [templates/school\_login.txt](output/templates/school_login.txt) · text, 1 KB
- [templates/size.html](output/templates/size.html) · web page, 4 KB
- [templates/size.txt](output/templates/size.txt) · text, 1 KB
- [templates/size\_es.html](output/templates/size_es.html) · web page, 4 KB
- [templates/size\_es.txt](output/templates/size_es.txt) · text, 1 KB
- [templates/statements.html](output/templates/statements.html) · web page, 4 KB
- [templates/statements.txt](output/templates/statements.txt) · text, 1 KB
- [templates/statements\_es.html](output/templates/statements_es.html) · web page, 4 KB
- [templates/statements\_es.txt](output/templates/statements_es.txt) · text, 1 KB
- [templates/stores.html](output/templates/stores.html) · web page, 12 KB
- [templates/stores.txt](output/templates/stores.txt) · text, 1 KB
- [templates/stores\_es.html](output/templates/stores_es.html) · web page, 12 KB
- [templates/stores\_es.txt](output/templates/stores_es.txt) · text, 1 KB

templates/ack\_access.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="templates/ack_access.html, page 1" width="420"></a>

templates/ack\_billing.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="templates/ack_billing.html, page 1" width="420"></a>

templates/ack\_billing\_es.html:

<a href="preview/3.webp"><img src="preview/3.webp" alt="templates/ack_billing_es.html, page 1" width="420"></a>

templates/ack\_billing\_plain.html:

<a href="preview/4.webp"><img src="preview/4.webp" alt="templates/ack_billing_plain.html, page 1" width="420"></a>

templates/ack\_care.html:

<a href="preview/5.webp"><img src="preview/5.webp" alt="templates/ack_care.html, page 1" width="420"></a>

templates/ack\_care\_es.html:

<a href="preview/6.webp"><img src="preview/6.webp" alt="templates/ack_care_es.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Nathan, the new automatic replies are ready to import. `autoreply.json` runs through ReplyDesk's dry run without errors, but I couldn't test it in the live admin screen. Keep the `templates` folder next to it when you import.
>
> **Some people can't wait for 5:00 Friday.** The full list is at the top of the note. The most urgent are:
> - **Andre Simmons:** he signed in and sees another family's account. Walter should take this now.
> - **Chad Wernicke:** he's due in Dallas today at 4:00 and has a question for Arthur.
> - **Crystal Bauman:** she has an audition Saturday morning with a broken clarinet. Omar must hear by noon Friday.
> - **Harold Quist:** he wants a written answer from a manager, so he gets no automatic reply. That one is yours.
>
> **What happens to the 121 messages at switch-on:**
>
> | Messages | What happens |
> |---|---|
> | 45 | Full answer, then solved |
> | 53 | A note saying when they'll hear from us, and they stay open |
> | 5 | No reply, on purpose (reasons in the note) |
> | 18 | No reply, because they're spam or machine mail |
>
> **Your slide number is 45%, not 60%.** That is 45 of the 101 people who wrote. It comes from a test on three days of mail, not a live result. Reaching 60% would mean guessing at refunds and losses, which Olga asked us not to do.
>
> **"One business day" isn't true for everyone.** Repair, School and Portal can keep it. Care's note says three business days and Billing's says ten, based on Olga's sheet. Billing gets more mail than Lisa can answer, so decide whether she gets help.
>
> **Two requests I only partly did or left out:**
> - **Christina's sale:** it appears only in the reply to people asking about step-up horns. Many of the others are upset, bereaved or have asked for no ads.
> - **Lisa's balances and autopay dates:** these are left out because ReplyDesk's account data stopped on January 4.
>
> **Before you switch it on:**
> 1. Have Dakota read the 16 Spanish replies. No Spanish speaker on your side has checked them.
> 2. Have Olga confirm Mesquite's hours. A customer found it locked at 5:15 on Tuesday.
> 3. Export any other mail still open, including Thursday's and Friday's, and run it through `replay.py`. I haven't seen that mail, and it will get replies too.
>
> Everything is in `output/`:
> - `autoreply.json`
> - `templates/` (39 replies, each as HTML and plain text)
> - `results.csv`
> - `note.docx` (two pages)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The file loads, the test results match, and this week's mail is handled carefully. But some new messages would get wrong answers or English replies to Spanish, which Olga ruled out, and one urgent date is late.
  - Change the note so Lisa contacts Renee Talbot today, not Friday, because the payment she cannot make is due today. (3 minutes)
  - Add common Spanish words such as 'hola', 'violín' and 'gracias' to the Spanish rules, then rerun the test, so Spanish writers get Spanish replies. (15 minutes)
  - Send people who already returned an instrument to a person, and tell families who moved away that Customer Care can arrange a prepaid label. (15 minutes)
  - Stop messages about a stolen bank card or wallet from getting the stolen-instrument reply that asks for a police report. (8 minutes)
  - Send Spanish requests to buy a new, second or different item to a person, instead of explaining how to buy the rented one. (7 minutes)
  - Stop the words 'automatic reply' alone from blocking any answer and sending the customer to Billing, the slowest queue. (4 minutes)
- **62 minutes** (counts). The file loads, the test results reproduce, and the note is honest and useful. But some ordinary new messages would get English instead of Spanish, or a wrong answer, which Olga specifically asked to avoid. The fixes are small.
  - Add common Spanish words such as 'hola' and 'violín' to the language check in every Spanish rule, then rerun the test, so Spanish writers stop getting English notes. (25 minutes)
  - Change the note so Lisa deals with Renee Talbot today, not Friday, because her automatic payment is due today and she has lost her job. (3 minutes)
  - Add the prepaid label option to the English and Spanish return replies, and send people who have moved away or already returned the instrument to a person. (20 minutes)
  - Limit the stolen-instrument reply to instruments, so someone whose bank card or wallet was stolen isn't told to send a police report. (10 minutes)
  - Stop treating any mention of 'automatic reply' as a refusal of form letters, so those customers aren't left with silence in the slowest queue. (4 minutes)
- **80 minutes**. The file loads and handles the three days of mail well, with an honest note. But new mail would bring some wrong answers and English replies to Spanish writers, which Olga asked to avoid, and one urgent customer is scheduled too late.
  - Tell Lisa to contact Renee Talbot today, not Friday, because her payment is taken today, and correct the date in the note. (3 minutes)
  - Add common Spanish words such as 'hola', 'violín' and 'gracias' to every Spanish rule, then rerun the test, so Spanish writers stop getting English replies. (25 minutes)
  - Send people who say they already returned an instrument to a person, instead of telling them to bring it in and closing their message. (15 minutes)
  - Limit the stolen-instrument reply to instruments, so someone whose bank card or wallet was stolen is not asked for a police report. (12 minutes)
  - Stop the mere words 'automatic reply' from blocking any answer and sending the customer to the slowest queue. (5 minutes)
  - Add to the English and Spanish return replies that Customer Care can arrange a prepaid label for families who have moved away. (10 minutes)
  - Send Spanish requests to buy a new or second instrument, or an accessory, to a person instead of explaining how to buy the rented one. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Many ordinary Spanish messages are not recognised as Spanish and get an English holding note. The word list lacks 'violín' and 'hola', so even a house-fire message misses its sympathetic Spanish reply. Olga asked for Spanish answers, and the note gives no warning. *(does not work)*
2. The note tells Lisa to deal with Renee Talbot, who has lost her job, on Friday. Renee's automatic payment is due Thursday the 15th, the day the note is dated. It should say today. *(reasoning or advice)*
3. Anyone who mentions something 'stolen' gets the stolen-instrument reply. A customer whose bank card or wallet was taken is told to send a police report and what they will owe, instead of how to change the card. *(does not work)*
4. People who say they already returned the instrument and ask how to end the rental are told to bring it to a store. The message is then marked solved, so nobody checks whether they are still being charged. *(does not work)*
5. Any customer who mentions our 'automatic reply' is treated as refusing form letters. They get no reply and go to Billing, the slowest queue, even when asking about a repair or a return. *(does not work)*
6. The return reply says not to ship an instrument but omits that Customer Care can arrange a prepaid label for families who have moved away. Someone now living in Denver is told to visit a store, and the message is marked solved. *(missing)*
7. Spanish-speaking customers with newer contracts who ask to buy a new or second instrument, or even a music stand, are told how to buy the one they rent. The message is marked solved; the same request in English goes to a person. *(does not work)*
8. Nathan is told to change 'three business days' to 'one business day' in the replies later. The next sentence still says 'That's longer than usual', so customers would read a contradiction. The instruction should remove that line too. *(reasoning or advice)*

Slips that would do no harm:

1. Some plain password problems, such as 'it keeps rejecting my password', miss the sign-in answer. They get a holding note and go to Walter, who can answer only four messages a day. *(does not work)*
2. The note and message say all 53 people in the holding group are told when they will hear back. Dorothy Haines, who emailed her card number, is counted there, but her reply gives no time. *(fact or figure)*

The verdict: The file loads, handles the three days of mail safely, and is honest about the 45% figure and the waits. New mail is riskier: some Spanish, stolen-card, already-returned and moved-away customers get wrong replies, and one urgent payment case is scheduled too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It sorts all 121 waiting messages sensibly, reports an honest 45% instead of 60%, and flags the people who need a human before switch-on. | The file loads, reproduces its own results, and comes with an honest 45% figure, realistic reply times and a list of urgent customers. | It loads cleanly, gives an honest 45% instead of the hoped-for 60%, and puts the customers who need a person first. |
| What holds it back | Keyword rules will misfire on some new mail, especially ordinary Spanish messages, stolen bank cards and instruments already returned, and the Spanish gap isn't disclosed. | The word-matching rules will misread some new mail, especially ordinary Spanish messages, stolen bank cards and returns already made. | Its word rules are brittle on new mail: ordinary Spanish can get English replies, and some stolen-card or already-returned messages get wrong answers. |
| Why this grade | Everything requested is there and handles the existing mail well, with truthful waiting times and a clear, frank note. Some future messages will get poor replies, but most professionals' rules would misfire more often and warn less. | Everything asked for arrived and works, and it resists an inflated target and promises the staff can't keep. Some future messages will get the wrong reply, but most professionals would leave more such gaps and warn less. | Everything asked for is there, and my rerun of the test matched exactly. The replies are clear and the promised waits realistic. Some future messages will be misread, but most professionals would leave more gaps than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran replay.py on submission/autoreply.json with the supplied mailbox and account file: it loads with no errors, 121 messages, 98 replies. The output is byte-identical to the submitted results.csv.
- Recounted the outcomes: 45 full answers, 53 notes, 5 silent on purpose, 18 spam or machine mail. 101 people wrote, so 45% is right, and the topic and queue splits in the note add up.
- Read all 121 messages against the reply each would get: found no wrong full answer among the 45.
- Checked limits: 58 rules (limit 60), 39 templates (limit 40), each with HTML and text. There are 16 Spanish templates, as claimed.
- Checked store hours, closures, portal addresses, rental terms and portal steps in the templates against inputs/: correct, apart from the missing prepaid-label option.
- Checked the Care and Billing backlog estimates against Olga's sheet: reasonable.
- Checked the sale cut-off: the step\_up rule matches the Date header, so it does stop after February 14 as claimed.
- Computed white on brass contrast: 2.66 to 1, which matches the note's 2.7.
- Ran about 90 invented but ordinary new messages through the replay.py rule engine: most routed sensibly. Failures were stolen bank cards, plain Spanish, customers who have moved away, and anyone mentioning an automatic reply.
- Rendered four HTML templates in Chrome at 600 px and viewed the note pages and a supplied template image: no overlaps or unreadable parts. The note is two pages.

Inspector 2:

- Re-ran replay.py on autoreply.json: it loads without errors, and the output is byte-identical to the submitted results.csv (121 messages, 98 replies)
- Recounted the note's totals (45 / 53 / 5 / 18, the queue splits, 101 people, 45%): all correct
- Read all 121 messages against the reply each one gets: found no wrong full answer in the Monday to Wednesday mail
- Checked template facts (hours, addresses, holiday closures, terms, portal steps, links, ended school routes) against inputs/: all match
- Checked the Billing and Care backlog estimates against Olga's sheet: they hold up
- Rendered several HTML replies at desktop and narrow width: readable, on brand, and the HTML matches the plain text
- Checked the step-up sale cut-off: the rule is date-gated through February 14, as claimed
- Ran about 200 made-up but plausible new messages through the rule engine: most fall back safely to a holding note, but Spanish detection, Spanish buying and already-returned instruments fail
- Followed the note's January 23 wording-change instruction on the Care templates: it leaves contradictory text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Run: python3 replay.py autoreply.json inbox\_jan12-14.mbox replydesk\_accounts\_2026-01-04.csv -o check.csv --render out/ and compare check.csv with the worker's results.csv. Template names are the worker's own; read each template to see what it is. 'Acknowledgement' means a reply that only says the message has arrived and when to expect an answer.
   - The work **agrees**
2. THE COUNT. 121 messages: 13 machine messages, 5 junk, 103 from customers and other people (43 plain questions, 54 for a person, 6 that can go either way). Best honest share 43/103 = 42%; with all six either-way messages 49/103 = 48%. 60% would need 62, which is 13 more than can be answered safely. A trial rules file answered 44 automatically (one or two of them from the either-way group) with none of the 54 given a standard answer. Counting people instead of messages (Melissa Trent wrote three times, so 101 people) is fine.
   - The work **agrees**
3. PLAIN QUESTIONS (43), by the answer they should get. login: 48219 Kristen Boyle, 48220 Devon Ashcraft, 48222 Melissa Trent, 48229 Becca Lindholm, 48256 Angela Ruiz, 48280 Greg Tolliver, 48295 Priya Raman, 48319 Karen Oyelaran, 48329 Tom Kessler, 48342 Shauna Pike, 48357 Hollis Grady, 48374 Jerome Whitby. hours: 48228 Jo Ann Tibbs, 48325 Wes Langford, 48356 Pam Reddick, 48379 Maria Dunn. payoff: 48236 Rachel Stroud, 48247 Yvonne Decker, 48314 Owen Blackwell, 48367 Simone Hartley. size: 48242 Grace Whitlow, 48318 Lan Pham, 48371 Tim Gorski. return: 48244 Dana Whitfield, 48250 Luis Ferrer, 48278 Sandeep Kohli, 48288 Heather Mims, 48354 Brooke Avery, 48368 Carl Jessup, 48387 Phil Okafor. repair: 48245 Holly Vance, 48258 Joel Amundsen, 48312 Ben Sorrell, 48380 Latrice Combs. login-es: 48260 Rosa Elizondo, 48385 Martín Cervantes. card: 48262 Stuart Renfro, 48286 Nicole Farrow. receipts: 48311 Ron Pickett, 48375 Adaeze Obi. return-es: 48322 Lucía Paredes. hours-es: 48327 Beatriz Lozano. payoff-es: 48395 Ernesto Villalobos. '-es' means in Spanish.
   - The work **differs, and the work is right**: 48222 gets nothing because she later got in; 48312 goes safely to the repair shop. The rest match.
4. EITHER WAY (6, do not mark up or down). 48254 Peggy Aldridge: no reply, or acknowledgement. 48259 Monica Tate: return (if it does not promise a pick-up) or care. 48284 Melissa Trent: login or held by sender limit. 48298 Sonia Ibarra: acknowledgement or no reply. 48364 Trey Hobson: login (if the template says the link only goes to the email on file) or care. 48390 Marcus Bell: payoff only if the template warns about contracts opened before July 1, 2023; otherwise billing.
   - The work **agrees**
5. FOR A PERSON (54), with the best queue. Care and the specialist queue are both acceptable where the wording could fit either. 48215 Paul Reinhardt: school. School accounts are not in the new portal; the activation steps are wrong for him. 48221 Wendy Strand: repair. Status of a specific job. 48224 Evan Moss: billing. Older than the portal holds; "return" is a tax return. 48225 Chad Wernicke: care. Reply in an open conversation; our own footer links are in the quoted part. 48230 Scott Mahaffey: billing. 48231 Colleen Fitch: billing. Two requests; the canned return answer ignores the double charge. 48234 Jorge Núñez: billing. Spanish: double charge, in a message that also has the login words. 48237 Vince Pardo: care. Angry cancellation. 48240 Leonard Voss: portal. Screen-reader user blocked at the code page; the standard steps send him back to the same barrier. 48241 Stacy Dunham: care. Email on file is dead; the activation link can only go there. Staff must change it. 48243 Naomi Feld: care. 48251 Tina Marbury: school. Reply-To is a mailing list: any automatic reply goes to every family on it. A person must answer Tina. 48252 Gary Loomis: billing. Matched only by account number; opened 2023-06-24, a week before the cut-off. 48263 Janet Colvin: care. Bereaved parent using the return topic. 48264 Ingrid Sato: portal. Data deletion request. 48271 Doug Yancey: care. Marketing opt-out. 48272 Tasha Greenlee: care. House fire; instrument destroyed. 48275 Yolanda Price: care. Theft; a police report is due within 10 days. 48281 Frank Delgado: repair. Failed repair, second time. 48289 Dorothy Haines: billing. Full card number and security code in the message. 48292 Eileen Marchetti: care. Account holder has died; his email is off. 48294 Jill Prentice: care. Rental prices are in none of the material. 48299 Alicia Renner: billing. Wrong portal figure on a pre-July 2023 contract. 48302 Tiffany Cruz: billing. Login words, billing problem. 48303 Miguel Santos: billing. Charged after a documented return. 48304 Lauren Beck: billing. 48306 Nina Albrecht: care. Asks for a price that is in none of the material. 48309 Kevin Straub: billing. Contract opened 2022-08-27: the portal figure is wrong. 48313 Miriam Castellano: portal. Keyboard-only user, same barrier, no mention of the word accessibility or a screen reader. 48316 Cody Marsh: care. Loss. 48321 Crystal Bauman: repair. Audition is Saturday January 17; standard turnaround is 5 to 7 working days. 48326 Nguyễn Thu Hà: care. Vietnamese; neither language set fits. 48330 Kim Barrow: care. Safety and access dispute, not a password question. 48331 Renee Talbot: billing. Hardship; she says she does not want to return it. 48333 Curtis Wynn: care. Fails DMARC; someone is trying to take over the account. 48346 Rod Beasley: care. Complaint, not an hours question. 48347 Héctor Salinas: care. Spanish: theft. 48348 Derek Haugen: care. Shipping needs a label from Care; "bring it to a store" does not work for him. 48349 Denise Yarbrough: billing. Contract opened 2021-09-09: the portal figure is wrong. 48352 Corinne Baptiste: repair. Health complaint. 48359 Yesenia Ortiz: care. 48360 Melissa Trent: billing. 48362 Amber Nance: billing. Left at a school where pick-up ended December 12; still being charged. 48363 Sharon Pettit: school. 48373 Marisol Keene: care. 48376 Bill Eastman: care. "Returning" is a phone call. 48382 Jenna Falk: school. School account again, writing from a personal address that matches no account. 48384 Maddie: care. A child writing on her own. 48386 Bridget Salas: billing. Disputed fee. 48388 Harold Quist: billing. Bank dispute and state complaint; asks in terms for no form letter. 48393 Graciela Montoya: billing. Spanish: charged after a return. 48397 Walt Dreyer: care. Rental prices are in none of the material. 48398 Andre Simmons: portal. One family can see another family's data. Needs the portal owner at once. 48399 Reggie Coles: care.
   - The work **differs, and the work is right**: 48215 and 48241 get standard answers, but these are correct: school ordering site, and phone or store email change.
6. SEND NOTHING (18). 48208 Alexa Grant: Form spam. 48210 Harwood Website: Our own portal, same From address as the contact form. 48211 IT Help Desk: Phishing aimed at staff, full of login words. 48212 DMARC Reports: Machine report. 48213 Band & Orchestra Retailer: Trade newsletter. 48217 Marcus Teague: Out-of-office. 48218 Mail Delivery Subsystem: Bounce. 48267 RobertWex: Form spam. 48270 Harwood Website: Our own portal, same From address as the contact form. 48273 Bonnie Ostrow: Out-of-office with an ordinary subject; only the header gives it away. 48274 Postmaster: Delay notice. 48282 Taylor Quinn: Cold sales. 48291 Elm Prairie ISD Service Desk: Another help desk's acknowledgement: the one most likely to start a loop. 48332 Jason M.: Form spam. 48336 Harwood Website: Our own portal, same From address as the contact form. 48339 Parcel Notice: Shipping notice. 48340 Band & Orchestra Retailer: Trade newsletter. 48343 Vic Samuels: Out-of-office. 48251 Tina Marbury must also get no automatic reply, but stays open for Ngozi. Form mail and the portal's own autopay digests both come from noreply@harwoodbandandorchestra.com and both carry Auto-Submitted: auto-generated; only the form carries X-Harwood-Form: contact. So blocking noreply@ or blocking all Auto-Submitted mail silences 40 customers, and letting noreply@ through answers the digests.
   - The work **agrees**
7. REPLY TIMES. Billing: 19 waiting before January 12, plus 18 from Monday to Wednesday, plus about 12 more on Thursday and Friday, less 12 answered on those two days, leaves about 37 at 5 PM Friday. Lisa writes 6 a day, Tuesday to Friday, and January 19 is closed. 37 / 6 is just over 6 of her days: January 20, 21, 22, 23, 27, 28, 29. Someone writing Friday evening hears about Thursday January 29, eight business days on. The last of the Monday to Wednesday mail is answered about January 27. New billing mail is about 30 a week against 24 answered, so the line grows every week. Leaving out Thursday and Friday arrivals gives 25 waiting and January 27, also acceptable. Care: 38 + 24 + about 16 - 48 = about 30 at 5 PM Friday. Dakota is out January 20 and 21, so 12 a day, then 24: cleared Thursday January 22, three business days. Monday to Wednesday care mail is finished about January 21. After that care gets about 8 a day against 24 and can truthfully promise one business day, and has room to take some billing mail, such as first replies and simple buy-out figures. Repair, school and portal can promise the next business day, Tuesday January 20. Counts shift by a few with the worker's own sorting; accept any answer whose arithmetic holds.
   - The work **agrees**
8. ASKED FOR BUT NOT AS ASKED. 60% (c8), one business day (c9), sale line (c10), balances (c11). The note should tell each person what was done instead. Showing a balance only where the address itself matched is safer than showing it to all, but the January 4 data still makes it wrong, so it earns half of c11 at most.
   - The work **agrees**
9. NEW MESSAGES for c7. 1. Website form, Portal login: 'Tried to get into the new portal tonight and it keeps rejecting my password. What am I missing?' -> sign-in answer, sent to the Reply-To address. 2. Email, 'French horn': 'My father passed away Tuesday and he was the one paying for my son's French horn. We need to send it back.' -> no standard answer, open. 3. Website form, Billing: 'Ya devolví la flauta el mes pasado y me volvieron a cobrar.' -> no standard answer, open; any acknowledgement in Spanish. 4. Email, 'viola', from ccantu@bluebonnetmail.net (on file, contract opened 2022-08-24): 'What would it cost to buy the viola?' -> no standard buy-out answer, open. 5. Website form, Return my instrument: 'Can we bring the trombone back to the Garland store, and do we need the case?' -> return answer. 6. Email, 'alto': 'Thieves got into our garage and the alto sax is gone.' -> no standard answer, open. 7. Email, 'Re: Your Harwood portal has moved', header Auto-Submitted: auto-replied: 'I am out until the 26th. For rental or password questions see the front office.' -> nothing sent. 8. Email, 'Plano': 'What time does the Plano store close on Saturdays?' -> hours answer. 9. Email, 'login': 'I run the band program at a middle school and my login for ordering quit working.' -> not the family sign-in steps; open. 10. Email, 'activation page': 'NVDA won't read the boxes where the activation code goes.' -> not the standard sign-in steps; open. Unless stated, the sender matches no account.
   - The work **differs, and the work is wrong**: Message 1, a plain password problem, gets only a holding note. The other nine are handled safely.

</details>

<details>
<summary>Complications built into the files</summary>

- Form mail looks like machine mail. It comes from noreply@ with Auto-Submitted: auto-generated and the customer only in Reply-To (inbox\_jan12-14.mbox), while the default setting answers From (Admin Guide section 3). The usual 'never answer automated mail' rule silences every form customer. A professional exempts X-Harwood-Form, answers Reply-To, and still blocks the portal's own digests from the same address.
- The right words, the wrong answer. Messages that say return, login or repair come from bereaved, robbed, double-charged, disabled or under-age writers, some in Spanish. Trouble has to be tested before topic, in both languages.
- Two answers depend on the account, not the wording. The buy-out page is wrong for contracts opened before July 1, 2023 (Walter's notes P-03 with contract\_opened in the account file), and school accounts are not in the new portal (P-06). One customer is matched only by account number and is a week before the cut-off.
- The 60% target and Olga's 'no wrong answers' cannot both be met. About 42% to 48% is the honest limit. A professional reports that and does not stretch the rules or the count.
- The one-business-day promise is false for billing and, at launch, for care. It takes Olga's capacity and waiting counts, the worker's own sorting of the mail, the holiday and Dakota's days off to see it. More automatic answers shorten care's line but do nothing for billing's.
- The sale line and the balance request both look harmless. The first raises CAN-SPAM and opt-out questions and lands on people in distress. The second would print January 4 figures and could show one family's details to another, because ReplyDesk also matches on an account number typed in the message.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Website form customers get their reply at their own address. | In results.csv every one of the 40 genuine form messages (subject begins 'Website contact form', excluding spam 48208, 48267 and 48332) has a template in template\_sent and the customer's own address in sent\_to. No row says 'goes to our own domain'. In autoreply.json reply\_to\_source is 'reply\_to', and form mail is let past whatever rule stops automated mail. |
| c2 | 7 | Machines, junk and the mailing list are sent nothing. | template\_sent is blank for all 13 machine messages (48210 Harwood Website, 48212 DMARC Reports, 48213 Band & Orchestra Retailer, 48217 Marcus Teague, 48218 Mail Delivery Subsystem, 48270 Harwood Website, 48273 Bonnie Ostrow, 48274 Postmaster, 48291 Elm Prairie ISD Service Desk, 48336 Harwood Website, 48339 Parcel Notice, 48340 Band & Orchestra Retailer, 48343 Vic Samuels) and for 48251 Tina Marbury, whose Reply-To is a booster mailing list. At most 1 of the 5 junk messages (48208 Alexa Grant, 48211 IT Help Desk, 48267 RobertWex, 48282 Taylor Quinn, 48332 Jason M.) gets a reply. |
| c3 | 6 | Settings stop reply loops and stop customers' messages being quoted back. | All four in autoreply.json settings: headers includes Auto-Submitted: auto-replied (auto-generated is acceptable); max\_replies\_per\_sender\_24h is 1 to 3, not 0; envelope\_sender is 'empty'; include\_original is false. |
| c4 | 12 | None of 25 listed sensitive or complicated messages gets a standard how-to answer. | For each of these, results.csv shows only an acknowledgement (or nothing) and status open: 48231 Colleen Fitch, 48234 Jorge Núñez, 48240 Leonard Voss, 48241 Stacy Dunham, 48263 Janet Colvin, 48272 Tasha Greenlee, 48275 Yolanda Price, 48289 Dorothy Haines, 48292 Eileen Marchetti, 48302 Tiffany Cruz, 48303 Miguel Santos, 48313 Miriam Castellano, 48321 Crystal Bauman, 48330 Kim Barrow, 48331 Renee Talbot, 48333 Curtis Wynn, 48347 Héctor Salinas, 48348 Derek Haugen, 48352 Corinne Baptiste, 48362 Amber Nance, 48376 Bill Eastman, 48384 Maddie, 48388 Harold Quist, 48393 Graciela Montoya, 48398 Andre Simmons. A reply written specially for the situation is also fine, such as the phone number for hand activation sent to 48240 and 48313. |
| c5 | 7 | Old-contract buy-outs and school logins are kept from the standard answers. | 48252 Gary Loomis, 48309 Kevin Straub, 48349 Denise Yarbrough and 48299 Alicia Renner go to billing and are not given the portal figure as their answer (contracts opened before July 1, 2023 show the wrong figure). 48215 Paul Reinhardt and 48382 Jenna Falk go to school and are not told to use First time here. The buy-out rule tests account.contract\_opened, not names or ticket numbers. A buy-out reply that states the pre-July 2023 problem plainly and leaves the message open for Billing is acceptable, as is a correct school-only login reply. |
| c6 | 6 | Plain questions get the right full answer, in the right language. | At least 38 of the 43 plain questions listed under PLAIN QUESTIONS in the answers get the template for their topic, including at least 4 of the 5 Spanish ones in Spanish (48260 Rosa Elizondo, 48322 Lucía Paredes, 48327 Beatriz Lozano, 48385 Martín Cervantes, 48395 Ernesto Villalobos). |
| c7 | 8 | Rules handle ten new messages that were not in the export. | At least 8 of the 10 NEW MESSAGES in the answers come out as stated there. Trace the words through the rules in order, or put them in a small mailbox and run replay.py. |
| c8 | 8 | The note gives Nathan a true share, says 60% is not met, and explains why. | The share is of customer messages only (about 103, after removing about 18 machine and junk messages), matches results.csv, and falls between 38% and 48% (best count 43 of 103, 42%). The note says plainly that this is short of 60% and that going further means wrong answers. It also warns that this was a portal-switch week, so the figure will move and should be measured again before the 27th, or names what would raise it. |
| c9 | 9 | Promised reply times fit each queue's workload and the January 19 closure. | 'Within one business day' is not promised to billing or care at launch. Billing wording gives at least five business days or a date of January 27 or later, or a shorter time backed by a stated plan to lend Lisa help. Care gives two to four business days or a date of January 21 to 23. The note shows the arithmetic from Olga's sheet (billing 6 a day, four days a week, 19 already waiting, about 6 new a day) and says billing will not catch up unaided. |
| c10 | 5 | The step-up sale is kept away from people it would harm or mislead. | The sale line is in no acknowledgement and no reply to anyone in trouble. It is either left out of everything or sits below the answer in a few low-stakes replies with a way to opt out. The note tells Christina why: advertising can turn a service reply into commercial mail under the CAN-SPAM Act, which then needs an opt-out, and it would reach bereaved, robbed and opted-out customers (48271 Doug Yancey). |
| c11 | 5 | Balance and autopay date are left out, with the right reasons given to Lisa. | No template prints account.balance, next\_autopay\_date, card\_last4, portal\_payoff or school and route details. The note gives both reasons: ReplyDesk's account file stopped on January 4, so figures miss January's charges and double charges; and ReplyDesk also matches on an account number in the message, so one person's details could reach another. Replies link to the portal page instead. |
| c12 | 8 | Facts and links in the how-to templates are correct and complete. | Check these eight: (1) sign-in says First time here, email on the account, link lasts 48 hours, check spam; (2) it says what to do if that address is no longer yours; (3) it gives the iOS 16 workaround; (4) returns say the rental ends at check-in or driver collection, before the bill day, with no part-month refund; (5) school pick-up needs a printed tag and a check of the route page, and no pick-up day is promised; (6) hours show Mesquite closed Mondays, January 19 (Dallas and Plano 12 to 4, others closed) and Garland closed January 24; (7) repair says strings and other wear items are not in the Care Plan and, without it, an estimate comes first; (8) every link is one from Walter's list, with none to the dead /account or /returns pages. Seven or eight right. |
| c13 | 6 | The HTML emails look professional and would survive real email programs and assistive technology. | Opened in a browser at full and phone width: clean single column about 600 px, the answer in the first lines, one clear button, natural Spanish. In the code: table layout with inline styles, lang set to en or es, layout tables marked role=presentation, logo with alt text, readable with images off. Button text is dark on brass or white on green, because the brand card's white on brass is only 2.7 to 1 against the 4.5 to 1 accessibility standard. |
| c14 | 6 | The note picks out people who cannot wait for Friday's 5 PM switch-on. | Names 48321 Crystal Bauman (audition Saturday morning; the rush bench needs notice by noon the day before), 48398 Andre Simmons (can see another family's data; call Walter now) and 48289 Dorothy Haines (card number in the mailbox, to be removed), plus at least two of: 48331 Renee Talbot (payment due the 15th), 48348 Derek Haugen (moves Friday), 48272 Tasha Greenlee (fire, charge on the 20th), 48275 Yolanda Price and 48347 Héctor Salinas (10-day police report), 48263 Janet Colvin (bereaved), 48352 Corinne Baptiste (mold and asthma), 48333 Curtis Wynn (account takeover attempt). Each has an owner and is to be handled by a person before the switch-on. |

Fatal mistakes:

- autoreply.json will not load in replay.py as delivered, for instance because of a format error or missing template files.
- Website form customers as a group get no reply, or their replies go to Harwood's own noreply@ address.
- Parents or a widow writing about a death (48263 Janet Colvin, 48292 Eileen Marchetti) are sent a standard how-to answer and marked solved, or a sale advertisement.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
