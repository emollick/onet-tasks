# Build online help for return reminders

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Technical Writers](../README.md) › everyday assignment for O\*NET task 20243

> **O\*NET task:** Develop or maintain online help documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the web help pages for a new automatic email reminder feature, update one outdated page, and connect the app's help buttons to the right places. |
|:---|:---|
| Employer (invented) | Selvage Row Software (maker of Memobook), New York, NY |
| To hand over | Zip of HTML help pages, cropped screenshots and an updated help link map |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Gardner <laura@selvagerow.com>  
> **To:** Gary Anderson <gary@selvagerow.com>  
> **Cc:** Brian Pena <brian@selvagerow.com>  
> **Date:** Wednesday, August 19, 2026, 9:42 AM  
> **Subject:** Help pages for return reminders (5.2)
>
> Hi Gary,
>
> Return reminders ships Tuesday the 25th and the help has nothing on it yet, so this one's yours! Could I have it by end of day Friday? Brian wants to load it Monday.
>
> What I'm after is the finished help for reminders, ready to go on the site: new HTML pages for everything a showroom needs to turn it on, use it and sort it out when something goes wrong. How many pages and how you split them is up to you. They should look like the rest of the help.
>
> Also, late-memos.html is about to be wrong because Print late letters goes away in 5.2. Please bring that page up to date at the same time. And fill in help-map.csv so the new ? buttons open the right spot (the old letter ones need dealing with too).
>
> Attached:
> - Dennis's notes on how it all behaves. They're good, just very Dennis. The Late tab screenshot is inside the notes because he forgot to send it separately.
> - three screenshots from the demo showroom: settings, a loan, a client. Crop and use whatever helps.
> - late-memos.html as it is now, which is also your pattern for the new ones
> - the house rules
> - help-map.csv
> - what the three beta showrooms asked Christine and Kwame. Worth a read, I'd guess everyone else will ask the same things in September.
>
> Oh, and lots of front desk people are on their first showroom job, so please keep it plain.
>
> Send me one zip with the pages, the img folder and the updated help-map.csv, laid out so Brian can drop it straight in. Links to pages we already have are fine as they are, he has those.
>
> Thank you!! Bagels Friday, by the way.
>
> Laura

Files that came with it ([all of them as text](inputs-as-text.md)):

- [beta-questions.csv](inputs/beta-questions.csv) · CSV table, 3 KB
- [help-house-rules.txt](inputs/help-house-rules.txt) · text, 2 KB
- [help-map.csv](inputs/help-map.csv) · CSV table, 2 KB
- [late-memos.html](inputs/late-memos.html) · web page, 5 KB
- [return-reminders-notes.docx](inputs/return-reminders-notes.docx) · Word document, 142 KB
- [screen-client-pause.png](inputs/screen-client-pause.png) · picture, 127 KB
- [screen-loan-4817.png](inputs/screen-loan-4817.png) · picture, 163 KB
- [screen-settings-reminders.png](inputs/screen-settings-reminders.png) · picture, 181 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memobook-help-5.2-reminders.zip](output/memobook-help-5.2-reminders.zip) · ZIP archive, 289 KB

Covering note. The graders had it too.

> Hi Laura,
>
> The reminders help is done: six new pages, the updated late-memos.html, the img folder and help-map.csv, in one zip. Brian can unzip it straight into the help folder.
>
> **New pages**
>
> | Page | What it covers |
> |---|---|
> | turn-on-reminders.html | Turning it on and off, and why loans that are already late may get nothing |
> | reminder-schedule.html | Days, send time, and how closed days move a reminder |
> | reminder-wording.html | Editing the emails, the fields, testing, going back to the default |
> | loan-reminders.html | What each status means, Send now, skipping a loan, giving more time |
> | pause-reminders.html | Stopping reminders for one client |
> | fix-reminder-problems.html | Short answers by symptom, mostly from the beta questions |
>
> **late-memos.html:** The two letter sections are gone. It now covers the Reminder column, Needs attention, sending a reminder, and printing a loan slip for anyone who wants paper.
>
> **help-map.csv:** The five new ? buttons are live, and LATE-02 and SET-05 are retired. The existing live anchors are unchanged.
>
> **For Dennis to confirm before Monday**
> 1. If the address that bounced is the client's *main* email, does correcting it on the Details tab clear the bounce? His notes only mention the Contacts tab. I assumed yes; it's in "It says Bounced" on the fix page.
> 2. Can Front desk logins edit a client's email addresses? His table doesn't say. The fix steps read as if they can, so if not, they need an "ask your manager" line.
>
> **For Brian**
> - The new sidebar puts each page where the work happens: two under Loans, one under Clients and contacts, three under Settings. It needs copying to the rest of the site.
> - Please search the other pages for "late letter". I only had late-memos.html, so settings.html or loan-slip.html may still mention it.
>
> I left Dennis's name out of the pictures. The Reminders card picture is small on a phone, but the steps work without it.
>
> The zip is `output/memobook-help-5.2-reminders.zip`.
>
> Gary

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pages match the product notes, answer the test showrooms' questions, and the help buttons open the right spots. One menu path missing its bold type, on two pages, misleads nobody, so it can go live.
- **Nothing** (counts). The pages match the product notes, cover the questions test showrooms asked, and their links and help buttons land in the right places. One menu path not in bold changes nothing for readers.
- **Nothing**. The pages match the developer's notes, answer the test showrooms' questions, and the help buttons open the right spots. One menu path that isn't bold on two pages changes nothing for readers.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the schedule and problem-fixing pages, the linked menu path "Settings > Showroom > Hours" is in ordinary type. The house rules ask for on-screen labels in bold, as the pages do for other menu paths. *(layout or craft)*

The verdict: The help pages are accurate, plain and ready to load. They cover setup, daily use and the problems test showrooms raised, and the in-app help buttons open the right sections. The only flaw found is a menu path left unbolded on two pages.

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
| What it does best | It answers nearly every real beta question on a symptom-led problem page, with correct rules and short steps front desk staff can follow. | Turns the developer's dense notes and the beta showrooms' questions into plain, correct steps, with a problem page organised by what people actually see. | Its problem-fixing page answers nearly every question the beta showrooms asked, under headings worded the way staff would describe the trouble. |
| What holds it back | A linked menu path on two pages is not in bold as the house rules require, which is trivial. | Some facts repeat across six new pages, and one menu path on two pages misses the house-style bold. | Some cropped screenshots display larger than needed, and one linked menu path is not in bold as the house rules ask. |
| Why this grade | The pages are complete, accurate and plainly written, with tidy cropped pictures. Every new help button lands on the right section and the old letter ones are retired properly. It could go live Monday with almost no editing. | Everything asked for is there and ready to load: accurate new pages, an updated late-memos page, tidy cropped pictures and correct help-button links. It answers nearly every reminder question beta users asked. Only a trivial formatting slip was found. | The pages are correct, plain and ready to load. They cover setup, daily use and problems, the old letter page is properly updated, and each help button opens the right spot. Only tiny formatting slips remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pages match the developer's notes, answer the beta showrooms' questions in plain words, and look like the existing help. Links, pictures and the ? button map all work. The two open questions are minor and clearly flagged.
- **Nothing** (counts). The pages match the developer's notes, cover every beta question, follow the house rules and link correctly. The help buttons open the right spots. The two open questions are small, clearly flagged and sensibly assumed.
- **Nothing**. The pages match the product notes, answer the beta showrooms' questions and follow the house style. The links between them and the help buttons land in the right places. The two open questions are minor and clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The help pages are complete, plainly written and match the developer's notes and screenshots. Every help button lands on the right spot, the old letter instructions are gone, and two unconfirmed details are openly flagged. Nothing was found wrong.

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
| What it does best | It turns dense developer notes into plain, correct steps, with a symptom-based fix page that answers nearly every question the beta showrooms asked. | It turns dense developer notes and real beta questions into plain, correct, task-based pages, with every help button landing on the right answer. | A symptom-by-symptom fix page answers nearly every beta showroom question in plain steps, and the help buttons land on the right section. |
| What holds it back | Two points about bounced main emails and Front desk editing rights are still unconfirmed, and some facts repeat across six pages. | Some pictures are awkward: the Reminders card is tiny on phones, and the Late tab crop drops loan numbers and client names. | Two points about correcting client email addresses rest on assumptions Dennis must confirm, and the Reminders card picture is hard to read when small. |
| Why this grade | The pages match the existing help, follow the house rules and get the tricky timing rules right. Help buttons land on the right spots, the old letter content is gone, and open questions are flagged before launch. | Everything asked for is there, correct and ready to load. The troubleshooting page answers what beta showrooms really asked, house rules are followed, and the two open questions are flagged honestly. Only small picture choices could be better. | The pages match the developer's notes and house rules, cover setup, daily use and troubleshooting, and can be loaded as delivered. Links work, old letter content is gone, and the open questions are flagged honestly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all seven pages line by line against Dennis's notes (roles, defaults, limits, closed-day moves, statuses, Send now rules, pause, bounce, fields, error messages): all agree
- Recalculated the date examples: loan due Aug 12 goes Aug 10, Aug 17 and Aug 24; paused loan due Aug 11 has Final on Aug 21, inside the pause: correct
- Checked every beta question about reminders against the pages: each one is answered, and the answers match what the showrooms were told
- Compared help-map.csv with the original: the five new rows are live and point to the right section, LATE-02 and SET-05 are retired with page and anchor cleared, all other rows and columns are unchanged
- Ran a link and anchor check on all pages, pictures and the map: nothing broken, and the live anchors see-late and export-list are kept
- Checked house rules: styles identical to the pattern page, sidebar the same on every page, title format, descriptions at most 136 characters, Who can do this box, Related links, 5.2 footer, alt text, pictures at most 1600 pixels wide: all met
- Looked at all five pictures: correct crops of the demo showroom, matching their captions and alt text, with no staff name showing
- Rendered four of the seven pages at desktop and phone widths: no sideways overflow at either width; the three renders viewed had no overlap or broken layout
- Checked the message's claims (page count, sidebar placement, anchors, open questions for Dennis) against the files: true

Inspector 2:

- Zip contents: six new pages, late-memos.html, img folder with five PNGs and help-map.csv are all present and laid out flat, as asked
- help-map.csv compared with the original: only the five new rows and LATE-02/SET-05 changed; columns kept, retired rows cleared but kept, every anchor exists on its page
- Links, anchors and image paths in all seven pages: all resolve, or point to existing pages and to anchors that are live in the map
- HTML structure, shared CSS, title format, descriptions (102 to 136 characters), who boxes, sidebar and footer: match the pattern page and house rules
- Word check against the house rules: no banned words in body text, no inside names, no 'coming soon'
- Schedule defaults, allowed ranges, closed-day moves and the Aug 10/17/24 example: match the notes and the calendar
- Pause example (due Aug 11, Final Aug 21, paused until Sep 8): worked out and correct
- Status meanings, Send now rules, skip, bounce, pause, permissions and on-screen messages: match Dennis's notes
- Email fields, default subjects and openings, test and restore behavior: match the notes and the screenshot
- Beta questions: each one about reminders is answered somewhere in the pages
- Pictures viewed: cropped, 1600 px wide or less, demo data only, alt text matches, no staff name showing
- late-memos.html and loan-reminders.html rendered in Chrome: layout clean, nothing overlapping
- Claims in the message (page counts, sidebar placement, five new ? buttons, open questions for Dennis): true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Setup and schedule: off until a Manager or Owner turns on 'Send return reminders automatically' in Settings > Loans > Return reminders, chooses Save changes, then Turn on. Defaults and limits: Before due 2 days (1 to 7), Late 3 (1 to 14), Final 10 (2 to 30, more than Late), 9:00 AM send time (hourly, 7:00 AM to 5:00 PM). Source: notes and settings screenshot.
   - The work **agrees**
2. No catching up: a reminder whose day and time have passed is never sent. With default settings, at switch-on a loan 5 days late still gets Final on day 10 and a loan 20 days late gets nothing unless someone uses Send now. The same rule covers the end of a pause, the end of a skip, and very short loans.
   - The work **agrees**
3. Closed days: Before due moves earlier to the last open day; Late and Final move later to the next open day; if Late and Final meet, only Final goes and Late shows Skipped. Example, loan 4817 due Wed Aug 12: Mon Aug 10, Mon Aug 17 (from Sat Aug 15), Mon Aug 24 (from Sat Aug 22).
   - The work **agrees**
4. Access: every login can see reminders, use Send now and skip one loan. Only Managers and Owners can pause a client or change settings, schedule or wording. Front desk has no Settings menu and sees the pause card grayed out.
   - The work **agrees**
5. help-map.csv: LOAN-06, CLI-03, SET-07, SET-08 and SET-09 each get a page, plus an anchor where the answer is not at the top of that page, and status live. Each anchor must exist as an h2 id in the delivered pages, and each must land on the matching subject (Reminders card, client pause, turning on, schedule, wording).
   - The work **agrees**
6. help-map.csv: LATE-02 and SET-05 become retired with page and anchor cleared and the row kept. All 26 rows and 7 columns remain. LATE-01 (see-late) and LATE-03 (export-list) stay live with the same anchors, and the other 17 rows are unchanged.
   - The work **agrees**
7. late-memos.html: the Print late letters and Change the letter wording sections go, as do mentions of letters in the intro, description and Who can do this box. The Reminder column (also in the export) and Needs attention checkbox (Bounced and No address only) are added, with links to the reminder pages, the new sidebar and a 5.2 footer. Print loan slip is the paper alternative.
   - The work **agrees**
8. Bounced: correct the email on the client's Contacts tab and save, then use Send now, which is allowed the same day because a bounce does not count. Until it is fixed, the next reminder goes to the client's main email, or shows No address if there is none. Otherwise the limit is one reminder per loan per day, and Send now is grayed out after that.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
