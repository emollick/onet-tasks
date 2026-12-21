# Build a web-based interpreter desk aid

[All jobs](../../../README.md) › [Education](../../README.md) › [Instructional Coordinators](../README.md) › everyday assignment for O\*NET task 22443

> **O\*NET task:** Design learning products, including Web-based aids or electronic performance support systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and build a single-page browser tool that tells clinic front desk staff which interpreter to use, how to get one, and what to record. |
|:---|:---|
| Employer (invented) | Columbia Road Interpreters Cooperative, Washington, DC |
| To hand over | Working web page (one HTML file) with a printable backup sheet |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **25 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 20 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket CR-2217**  
> **Queue:** Training and instructional design  
> **Opened by:** Hannah Santiago, Client Services, Columbia Road Interpreters Cooperative  
> **Opened:** Tuesday, November 10, 2026  
> **Due:** Wednesday, November 18, 2026, noon  
> **Client:** Eastern Branch Community Health (four clinics, Washington, DC)  
> **Subject:** Build the interpreter desk aid
>
> Eastern Branch has signed off on a browser aid for its front desks. Please build it.
>
> Their desk staff had our two-hour class in September and still ring Tyler's support line for things the procedure answers. They don't need another course. They need something to use while the patient is standing there.
>
> **Deliver:** one working HTML file, `interpreter-desk-aid.html`, ready for Walter Harris to post.
>
> **It has to:**
>
> - Take the clinic, language, kind of visit and time, for a patient here now or a visit later, and say which type of interpreter to use. If staff can't get that one, take them to the next.
> - Show how to get that interpreter, what to say, and what to type in the appointment note and the chart.
> - For in-person, work out whether there is enough notice and give the earliest possible date. Write the request email for them to copy. Same email for scheduled phone.
> - Give quick help for: language not known, patient says no, family member wants to interpret, call or tablet goes wrong, cancelling.
> - Print a paper backup for when the network is down. One sheet, both sides at most.
>
> Rules come from the procedure, Rev. 4. Don't add any. Languages, hours and closure days come from Mei Franklin's coverage table. She reissues it every quarter and will edit the file herself in a text editor, so keep that data in one labeled block she can follow.
>
> Glenda Mejia runs it with her staff on Thursday, November 19, so it must be finished, not a mock-up. Her email has the cases she'll use.
>
> **Attached:**
>
> - Desk procedure, Rev. 4
> - Language coverage table, Q4
> - Support line log, September and October
> - Glenda's email
> - Intranet page rules
> - Eastern Branch logo

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-11-09\_mejia\_desk-aid-needs.eml](inputs/2026-11-09_mejia_desk-aid-needs.eml) · email, 2 KB
- [EBCH-LA-02\_interpreter-desk-procedure\_rev4.docx](inputs/EBCH-LA-02_interpreter-desk-procedure_rev4.docx) · Word document, 43 KB
- [IS-WEB-07\_intranet-page-rules.pdf](inputs/IS-WEB-07_intranet-page-rules.pdf) · PDF, 30 KB
- [eastern-branch-logo.png](inputs/eastern-branch-logo.png) · picture, 42 KB
- [language-coverage-table\_2026-Q4.xlsx](inputs/language-coverage-table_2026-Q4.xlsx) · Excel workbook, 10 KB
- [support-line-log\_sep-oct-2026.csv](inputs/support-line-log_sep-oct-2026.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [interpreter-desk-aid.html](output/interpreter-desk-aid.html) · web page, 142 KB

interpreter-desk-aid.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="interpreter-desk-aid.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Hannah, the desk aid is finished: `interpreter-desk-aid.html`, one file of 146 KB, ready for Walter to post. I tested it in Chrome at the desk-computer and iPad screen sizes. I didn't have Edge, Outlook or an iPad, so have someone open it on one of each before the 19th and try **Open in Outlook** and the print button.
>
> **Glenda's cases.** She clicks **Set day and time** to set when they are asking. **Start over** returns the page to the computer's clock.
>
> | Case | Answer |
> |---|---|
> | 1. Amharic, NP | In person. Earliest date is Mon 11/30, if the email goes before 3:00 PM Tue 11/24 |
> | 2. Tigrinya, DM-ED | Tablet. In person isn't possible before Thu 12/3. Never phone |
> | 3. ASL, billing question | Tablet. Never phone |
> | 4. K'iche', booking | Call the Support line, who will try for a call-back within 30 minutes |
> | 5. Vietnamese, FU, Saturday | Phone. No Vietnamese video on Saturdays |
> | 6. Spanish, CONS | In person, with 20 minutes left to send the email. The daughter, 15, may not interpret |
>
> I also checked about 29,000 made-up combinations against a separate version of the rules, and they all matched. The nine notice examples I took from the procedure and the support log matched too.
>
> **For Mei:** her data is at the top of the file, with instructions and the same columns as her table. She can paste rows from Excel. If a line can't be read, a red box gives its line number. After each update, Walter needs to repost the file and the clinics need to reprint the paper backup.
>
> **Please confirm with Janet Garza or Mei. The procedure is silent or unclear here:**
> 1. Does the 3:00 PM cut-off apply to scheduled phone requests? I assumed yes.
> 2. Can a visit start at the exact minute video hours end? I allowed it, and the page shows a warning.
> 3. If video freezes in a long or complex visit, such as NP or CONS, section 11 says carry on by phone. Section 4.2 says phone only if the clinician agrees. I kept the clinician's agreement.
> 4. What is the cut-off for cancelling a scheduled phone call? None is given, so the page says to ask Support.
> 5. What if the patient's language isn't in the table? The page says to call Support.
> 6. How do staff send a request when the network is down? The paper sheet lists what the email needs, but there is no other way to send it.
>
> **Contact for problems:** the footer sends page problems to Tyler's Support line. Tell me if it should be someone else.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 1 |
| Without it | 35 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six of the client's test cases give the right answer, and the backup prints on two sides. The two faults appear only when a call or visit goes wrong, and staff still end up at the Support line.
- **Nothing** (the middle answer). All six of Glenda's test cases give the right answer, and the paper backup fits two sides. The two wrong hints concern rare breakdowns and still lead staff to the Support line, so nobody is left stuck.
- **Nothing**. All six of Glenda's test cases give the right answer, the data matches, and the backup prints on two sides. The two slips affect rare breakdowns, and staff still end up at the Support line.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - On the main screen's next-step button, when sign language is selected, tell staff to reconnect a frozen video once, then call the Support line if that fails. (10 minutes)
  - In the "goes wrong" help for these four languages, replace every instruction to use the instant phone line with calling the Support line for a call-back, then check each language. (20 minutes)
- **35 minutes** (counts)
  - Reword the main screen's next-step button so that, for sign language, staff end a frozen video, reconnect once, and call the Support line only if that fails. (10 minutes)
  - For the four book-ahead languages, change the help's frozen-video, no-interpreter and late-interpreter advice from using the instant phone line to calling Support for a call-back, then test each. (25 minutes)
- **35 minutes**
  - For sign language patients, reword the main screen's frozen-video button to say reconnect once, then call the Support line if that fails, and check it on screen. (10 minutes)
  - For the four book-ahead languages, rewrite the help's frozen-video, late-interpreter and phone-trouble advice to say call Support for a call-back, match the paper sheet, and test each language. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For a deaf patient using sign language, the main screen says that if the video freezes, go straight to the Support line. The procedure says reconnect once first. The page's own Quick help and paper sheet have this right, so it contradicts itself. *(missing)*
2. With K'iche', Wolof, Mam or Bambara selected, the "Call or tablet goes wrong" help tells staff to use the instant phone line. Phone interpreters for these languages must be booked ahead, so staff should call the Support line for a call-back. *(reasoning or advice)*

The verdict: A finished, working desk aid that answers all six test cases correctly, with sound date calculations, ready-to-copy emails and a two-sided paper backup. Two fallback instructions are wrong: frozen sign-language video, and trouble with languages whose phone interpreters must be booked.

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
| What it does best | It answers all six of Glenda's test cases correctly, including cut-offs and holidays, with the steps, wording, codes and request email ready to use. | It picks the right interpreter and works out notice dates, cut-offs and holidays correctly, then writes the request email and note ready to copy. | It answers all six of Glenda's test cases correctly, including holiday and 3 PM cut-off dates, with ready-to-copy emails, notes and chart codes. |
| What holds it back | Some trouble-shooting advice is wrong for sign language and for the four languages whose phone interpreters must be booked ahead. | Some help for when things go wrong is off: the sign-language screen skips the reconnect step, and four rarer languages are pointed to the instant phone line. | Two troubleshooting prompts are wrong: frozen sign-language video skips the reconnect step, and four booked-phone languages are sent to the instant phone line. |
| Why this grade | It is a finished, working tool that gets every planned test case right, prints on two sides and has easily edited data. The two errors affect uncommon breakdowns and still mostly lead staff to help. | The five staff test cases I ran all gave correct answers, the paper backup fits two sides, and the quarterly data is easy to edit. Two wrong fallback instructions need quick fixes but affect uncommon situations. | A finished, working tool that gets the hard date rules right, prints on one sheet and is easy to update. The two wrong prompts affect uncommon situations, still lead to help, and are quick to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The page works, its language data matches the source table, and the test cases I ran gave correct answers. The frozen-video wording and small print on the paper sheet are minor; staff would still reach a proper interpreter.
- **Nothing** (the middle answer). All six of the client's test cases give correct answers, and the page, emails and two-sided paper sheet work. The small print and the skipped reconnect step for Deaf patients are minor: staff still reach the right help.
- **Nothing**. All six of the client's test cases give the right answer, with working emails, notes and scripts. The paper sheet fits two sides and follows the procedure's own wording. The remaining faults are small and leave nobody stuck.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Add "only if the clinician agrees, otherwise call Support" for new-patient, consent and similar visits to the frozen-video line in general quick help and on the paper sheet, then check the printout still fits. (12 minutes)
  - For sign language patients here now, reword the prompt under the main answer to say reconnect once if video freezes, then call the Support line, and check other languages are unchanged. (8 minutes)
- **25 minutes** (counts)
  - Add "new patient, consent and similar visits: only if the clinician agrees, otherwise call Support" to the frozen-video line in the general quick help and paper sheet, then check it still prints on two sides. (15 minutes)
  - For sign language patients here now, reword the prompt under the main answer to say reconnect once if video freezes, then call the Support line if that fails, and test it. (10 minutes)
- **30 minutes**
  - Add "only if the clinician agrees" for new-patient, consent and similar visits to the video-failure and late-interpreter lines in general help and paper sheet; recheck it prints on two sides. (20 minutes)
  - For sign-language patients here now, reword the button beside the main answer to say reconnect once, then call the Support line if that fails; check it on screen. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For new-patient, consent and similar visits, the paper sheet and the general quick help say to switch to phone when video freezes, without asking the clinician. The message says that condition was kept, but it appears only after a visit type is chosen. *(reasoning or advice)*
2. For a Deaf patient here now, the main answer sends staff straight to the Support line if video freezes. The procedure says to reconnect once first, as the page's own quick help does. *(missing)*

Slips that would do no harm:

1. The paper backup prints very small: about 7.7-point text, with language names near 10 point for patients to point at. Over an inch at the foot of each side is left blank, so the type could be larger. *(layout or craft)*

The verdict: The desk aid works and gives the right interpreter, dates and wording for all six of Glenda's test cases. Its weak spot is frozen video: the paper sheet omits the clinician's agreement, and the sign language answer skips reconnecting once. The paper print is also small.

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
| What it does best | It gives the right interpreter, deadline, email, script and chart entry for all six of Glenda's test cases within a few clicks. | All six of Glenda's test cases give the right interpreter, dates, ready-to-copy email and chart codes, quickly and in the staff's own words. | It answers all six of the client's test cases correctly, with dates, a ready-to-copy email and exact chart entries on one quick screen. |
| What holds it back | Advice for a frozen video call differs between the main answer, quick help and paper sheet, and the paper backup prints very small. | When video freezes, general help and the paper sheet omit the clinician's agreement, and the Deaf-patient answer skips the one reconnect try. | Advice for frozen video is inconsistent: the Deaf-patient screen skips the reconnect step, and the paper sheet omits the clinician's agreement before switching to phone. |
| Why this grade | It is a finished, working tool that handles every test case correctly, including holidays and the 3 PM cut-off. The frozen-video slips are narrow and quickly fixed. Most professionals would deliver something less complete and less tested. | It is a finished, working tool that answers every test case correctly, is easy for the client to update, and flags unclear rules honestly. The video-freeze slips and small print are quick fixes. | It is a finished, working tool: the notice dates are right, staff see plain words, and the data block is easy to update. The frozen-video slips are real but narrow, and the small-print paper sheet is still usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out Glenda's six cases by hand from Rev. 4 and the Q4 table, then ran each in Chrome: all six answers, dates, deadlines and notes are right
- Compared the page's decision logic with my own version of sections 4.2, 4.3 and 7.1 over 1,785,000 combinations: 0 mismatches
- Compared all 30 language rows and 19 closure days with the workbook: they match
- Pasted tab-separated rows in place of the language data: read correctly; broke two lines: the red box named the right line
- Ran scheduled phone, K'iche' now, booked no-show, Mam walk-in, Spanish NP fallback, Swahili PT and ASL later: all follow the procedure
- Read the request email, subject line and mailto link against section 7.2: complete and correct
- Opened all five quick-help panels: text matches sections 2, 3, 7.3, 10 and 11, except the clinician point reported
- Checked page rules: no outside requests, visible controls at least 44 px high, logo and footer present, 146 KB
- Printed the paper backup to PDF: two Letter pages, but at very small type
- Viewed the page and the patient language list at desk and iPad portrait sizes: readable, nothing overlaps

Inspector 2:

- Coverage data block compared cell by cell with the xlsx: 30 languages and 19 closure days match; the four clinics' phones and hours read and match
- Glenda's six cases run in Chrome with the asking time set: all six give the correct type, earliest date, deadline and note
- Type selection checked against my own version of sections 4.2, 4.3 and 7.1 over 421,800 combinations: no differences
- Booked-interpreter, no-show and 'go to next' paths clicked through: order is correct, but the ASL video-freeze wording is wrong
- Request email, subject line, REQ/CONF notes, chart codes, reply time and cancel deadline checked against sections 4.3, 7 and 9: correct
- All five quick-help panels read against sections 2, 3, 7.3, 10 and 11: correct, apart from the missing clinician condition noted below
- Paper backup printed to PDF: two letter pages, readable, nothing cut off
- Data block edited with a bad row and a tab-separated Excel-style row: the red box gave the right line number and the pasted row was read
- Viewed at 1093 px wide (desk PC at 125% scaling) and 810 px iPad portrait: no overlap, touch targets at least 44 px, language list readable
- Intranet rules: single 146 KB file, no outside loads, no storage, no PIN, logo and footer present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Glenda's case 1 (Amharic, NP, BR, Mon Nov 30 10:00 AM, asked Mon Nov 23 4:10 PM): on-site, just in time. After the 3:00 PM cut-off the request counts as Tue Nov 24; 2 business days are Wed Nov 25 and Mon Nov 30 because Nov 26 and 27 are closure days. Earliest on-site is Mon Nov 30. Note INTERP: AMH-OS REQ; email subject ON-SITE REQUEST - BR - 2026-11-30 - AMH.
   - The work **agrees**
2. Case 2 (Tigrinya, DM-ED, CH, Wed Dec 2 2:00 PM, asked Tue Nov 24 10:30 AM): video. On-site needs 5 business days (Nov 25, Nov 30, Dec 1, 2, 3), so earliest on-site is Thu Dec 3. Tigrinya video runs Mon, Wed, Fri 9 to 5. Note INTERP: TIR-VI. If video fails, Support line, never phone.
   - The work **agrees**
3. Case 3 (ASL, billing question, MP, now, Thu Nov 19 9:20 AM): video, available 24 hours; never phone; fallback is the Support line. Chart entry ASE-VI-[five-digit ID].
   - The work **agrees**
4. Case 4 (K'iche', booking an appointment at BR, now, Thu Nov 19 11:05 AM): Support line, 202-555-0143, which tries for a call-back within 30 minutes, because K'iche' phone is scheduled only and a desk task has no video step. A colleague with a K'iche' Q badge would also be allowed. Chart entry after the call-back QUC-PH-[ID].
   - The work **agrees**
5. Case 5 (Vietnamese, FU, BW, Sat Dec 5 10:00 AM, asked Mon Nov 30 1:00 PM): phone on demand, nothing to book. Video comes first for a routine visit, but Vietnamese video is Mon-Fri only. Note INTERP: VIE-PH.
   - The work **agrees**
6. Case 6 (Spanish, CONS, MP, Mon Nov 23 9:00 AM, asked Fri Nov 20 2:40 PM): on-site. Asked before 3:00 PM, so 1 business day gives earliest Mon Nov 23. The 15-year-old daughter may not interpret. Note INTERP: SPA-OS REQ; email subject ON-SITE REQUEST - MP - 2026-11-23 - SPA.
   - The work **agrees**
7. The data block holds all 30 languages and 19 closure dates from the Q4 table. Bambara, K'iche', Mam and Wolof have scheduled phone only; those four plus Igbo, Nepali, Somali and Yoruba have no video; Bambara and Mam have no on-site.
   - The work **agrees**
8. From the intranet rules: one self-contained file of 1 MB or less, no outside requests, no browser storage, no patient identifiers, no clinic PIN, logo top left, footer with title, EBCH-LA-02 Rev. 4, data date November 2, 2026 and a contact. The printed backup fits one sheet, two sides.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
