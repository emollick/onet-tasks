# Write requirements for the interpreter request form

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14702

> **O\*NET task:** Analyze user needs to determine technical requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn user conversations, a quarter's request log and vendor documentation into a signed-off technical requirements document for a small interpreting agency's new web request form. |
|:---|:---|
| Employer (invented) | Judah Street Interpreting, LLC, San Francisco, CA |
| To hand over | Technical requirements document (Word) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **45 minutes**, so 96.6% of a person's time is saved (three judges: nothing, 45 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Request form: meeting notes**  
> Wednesday 14 October 2026, 10:00–10:50  
> Present: Rosa, Tyrone, Nicole, Justin, me  
> Notes: Mei Drummond, operations
>
> **Decided**
>
> 1. The Request an Interpreter form is replaced, not patched. It stays on our WordPress site.
> 2. Requests go straight into Rosterline. Nobody retypes them.
> 3. No client logins in this release.
> 4. Target: fewer than 10% of web requests need a follow-up. The starting figure comes from the Q3 log, not from memory.
> 5. Live Monday 11 January 2027.
> 6. If it isn't in the signed requirements, it doesn't get built.
>
> **Action: Justin**
>
> Technical requirements document, Word (.docx), to me by noon Wednesday 21 October. Rosa signs it on Thursday. You build from it and Nicole accepts the form against it, so it has to be complete. It contains:
>
> - What each group of users needs, with the evidence. Where the log or the analytics have a count, give the count. "Often" is not a number.
> - Numbered requirements. Each has a priority, the need it answers, and a condition Nicole can mark pass or fail.
> - Every field on the new form: label, type, when it is required, what is accepted, and the Rosterline field it feeds. Include the values we send that the user never sees.
> - Rush, short notice, after-hours, minimums and teams, exactly as the form must apply them. The 2026 terms govern.
> - Patient privacy, security, accessibility, browsers and devices, speed, and what happens when Rosterline is down. Figures, not intentions.
> - What people asked for that we are not doing in January, and why.
>
> Where the files leave a choice, make it, say why in a line, and mark it for Rosa's initials. I don't want a list of open questions.
>
> Rosa and Nicole don't read code. Write it so they can follow every line they are agreeing to.
>
> **Files**
>
> - web-requests_2026-Q3.xlsx
> - user-conversations_Sept-2026.docx
> - request-form_current.html
> - request-page-analytics_2026-Q3.xlsx
> - rosterline-jobs-api_v2.3.pdf
> - service-terms_2026.docx
> - site-and-hosting.txt

Files that came with it ([all of them as text](inputs-as-text.md)):

- [request-form\_current.html](inputs/request-form_current.html) · web page, 3 KB
- [request-page-analytics\_2026-Q3.xlsx](inputs/request-page-analytics_2026-Q3.xlsx) · Excel workbook, 8 KB
- [rosterline-jobs-api\_v2.3.pdf](inputs/rosterline-jobs-api_v2.3.pdf) · PDF, 11 KB
- [service-terms\_2026.docx](inputs/service-terms_2026.docx) · Word document, 38 KB
- [site-and-hosting.txt](inputs/site-and-hosting.txt) · text, 2 KB
- [user-conversations\_Sept-2026.docx](inputs/user-conversations_Sept-2026.docx) · Word document, 40 KB
- [web-requests\_2026-Q3.xlsx](inputs/web-requests_2026-Q3.xlsx) · Excel workbook, 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [technical-requirements\_request-form\_v1.0.docx](output/technical-requirements_request-form_v1.0.docx) · Word document, 75 KB

technical-requirements\_request-form\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="technical-requirements_request-form_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="technical-requirements_request-form_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mei,
>
> The requirements document is ready for Rosa to sign on Thursday. It runs to 23 pages and has 59 numbered requirements, each with a pass test Nicole can mark. It also has every form field, the charge rules worked through in 24 examples, and nine test requests.
>
> **What Rosa needs to do:** initial the 22 choices on pages 2–4, then sign on page 20. Each choice has its reason beside it.
>
> **What to know before she signs**
>
> 1. **The target is reachable, but tight.** In Q3, 216 of 424 web requests needed a follow-up (51%). Even if every new field works, 6.6% to 8.0% would still need a call. Those are clients who change the job after sending and people who don't know which language is needed.
>
> 2. **Patient privacy is the biggest risk (D-2).** Baywater won't sign a privacy agreement (a BAA), so the new form passes requests to Rosterline and stores nothing. The details still cross Baywater's server for a few seconds. I've required a written answer from someone qualified in HIPAA by 13 November. If the answer is no, the launch date and cost need another look.
>
> 3. **Three problems exist now and shouldn't wait for January:**
>    - The website holds 11,842 old entries with patient details in plain text.
>    - The automatic reply e-mails every field, patient names included, back to whoever filled in the form.
>    - Two former temps can still log in. Their logins and the automatic reply can be switched off today.
>
>    Please also ask the HIPAA adviser whether the years of storage have to be reported.
>
> **Choices you may want to look at first**
> - **Account names (D-8):** anyone who types an Ocean Avenue e-mail address will see the names of its two accounts.
> - **Holiday list (D-17):** Nicole would need to enter next year's holidays by 1 October instead of in January.
> - **Old entries (D-4):** the copy is kept for one year in a Google Drive folder only you and Rosa can open.
>
> **What I assumed**
> - The working dates before 11 January are mine; please check them with Justin and Nicole.
> - If the service terms change for 2027, Justin needs the new figures by 18 December.
> - Nicole needs to be able to see Rosterline's test copy before she starts testing on 30 November.
> - Rosa's surname isn't in the files, so add it to the signature block.
>
> The document is `output/technical-requirements_request-form_v1.0.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 5 | 1 |
| Without it | 28 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Thorough, accurate and clear enough to sign and build from. Because only what is signed gets built, three short rules on privacy approval, e-mail wording and Deaf clients' phone numbers should be corrected first.
  - Make the pre-launch privacy check pass only if the adviser approves the set-up, or the alternative host is already in place, not merely when an answer exists. (5 minutes)
  - Write neutral wording for the two-interpreter charge in the confirmation e-mail, so it no longer reveals sign language, and adjust the rule that repeats charge messages word for word. (10 minutes)
  - Say what a Deaf person booking an on-site visit for themselves enters for the required contact phone, such as the venue's front desk, and add a hint and test. (10 minutes)
- **28 minutes** (counts). The document is thorough, follows the files closely and can be built from. Three binding rules would block some Deaf clients, contradict each other on privacy, or let a 'no' pass, so fix them before signature.
  - Give people booking on-site who cannot or will not use a phone a way past the compulsory contact number, and adjust the matching rule and test. (15 minutes)
  - Write neutral wording for the two-interpreter charge in the confirmation e-mail, so it no longer reveals that the language is sign language. (8 minutes)
  - Change the pre-launch privacy check so it passes only on a written yes, or once the alternative host is in place. (5 minutes)
- **28 minutes**. The document is thorough, matches the files and can be built from. Three rules would lead to a wrong result if signed as written, and each takes only a few sentences to fix. The other faults are harmless.
  - Give people booking an on-site visit without a phone, especially Deaf clients, a way past the compulsory contact number, and match the related rule and test. (15 minutes)
  - Write a neutral two-interpreter charge message for the confirmation e-mail, because the present wording names sign language and breaks the document's own privacy rule. (8 minutes)
  - Change the pre-launch privacy check so it passes only if the adviser approves, or the alternative host is already in place. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The privacy check before launch passes as soon as a dated written answer exists, even if the answer is 'no'. It should require an approval, or the alternative host to be in place. *(reasoning or advice)*
2. The confirmation e-mail must never reveal the language, yet must repeat the charge messages word for word. The two-interpreter message names ASL, so both rules cannot be met for long ASL bookings. A neutral wording is needed. *(reasoning or advice)*
3. The document says a phone number is required only for voice, text or video relay. Every on-site request also demands a contact phone, so a Deaf person booking on-site who chooses e-mail is still stopped. It offers no way round this. *(reasoning or advice)*
4. 'Must' means the form cannot go live without it, but several Must items, such as spam levels, real-visitor speed and deleting old entries, can only be passed on or after launch day. They need a separate after-launch check. *(reasoning or advice)*
5. The holiday-list reminder goes out on Mondays, but its test expects the e-mail on 1 October 2027, a Friday. A correctly built form would fail. The test date should be Monday 4 October 2027. *(fact or figure)*

Slips that would do no harm:

1. Section 2 defines a follow-up as contact the desk starts, while the starting figure also counts changes clients make after sending. The definitions should match, though the final report is told to use the starting figure's method. *(wording)*
2. The needs table covers clinics, legal offices and schools but leaves out business, housing and community clients without saying so. They made 33 of the 424 requests, and 15 of those needed a follow-up. *(missing)*

The verdict: A thorough, plainly written requirements document whose counts, charge rules and form fields match the source files. A few rules contradict each other or have tests that cannot work as written, including the privacy approval check, and these should be fixed before signing.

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
| What it does best | It turns the service terms, request log and booking-system rules into plain, numbered requirements with worked test cases that a non-technical person can mark pass or fail. | It turns the log, terms and Rosterline rules into a complete, plain-English specification with worked test cases Nicole can mark herself. | Every field, charge rule and requirement is pinned to counted evidence, with worked test cases a non-technical person can mark pass or fail. |
| What holds it back | A few acceptance checks are faulty: the privacy check passes on any written answer, and the confirmation e-mail's charge wording can reveal the language. | A few acceptance tests misfire: the privacy check passes even on a "no", and some launch-blocking items can only be checked after launch. | A few acceptance conditions fail as written, notably the privacy check, which passes even if the adviser's answer is no. |
| Why this grade | Everything requested is there, with real counts, every form field, exact charging rules and reasoned choices to initial. The faults found are a handful of wording and test fixes; most professionals would leave larger gaps. | Everything requested is here, with counted evidence, every field mapped, 22 reasoned choices to initial and 24 worked rule cases. The confirmed mistakes are real but few, and each is fixed by rewording a line or two. | It delivers everything requested in plain words, with real counts, decided choices and 24 checked rule cases. The confirmed faults are a handful of lines, fixable before signing; most professionals would leave larger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers everything asked for, follows the 2026 terms, and can be signed, built from and tested. The remaining slips are small and easily settled during building. The covering message already flags the urgent privacy problems.
- **45 minutes** (counts). The document is thorough, clear and nearly ready to sign. But signing fixes its wording, and as written it could pass a failed privacy check, leave patient details exposed until January, and give an overconfident forecast.
  - Change the privacy-law check so it passes only if the adviser approves the design, or the alternative route through a compliant host is built and working. (10 minutes)
  - Give early dates for switching off the automatic e-mails that expose patient names and for removing the 11,842 stored entries, and match them throughout the document. (20 minutes)
  - Correct the follow-up forecast: say it assumes the 31 people who typed only "Chinese" will know which language, and that otherwise it is about 15%, missing the target. (15 minutes)
- **65 minutes**. The document is thorough and matches the company's terms and systems. But it will be signed and followed literally, and its privacy safeguards, launch rule and main forecast need short corrections before Rosa signs.
  - Give early dates, in the document itself, for stopping the automatic e-mails that expose patient names and for removing the 11,842 stored patient entries, instead of waiting until January. (20 minutes)
  - Change the privacy-law check so it passes only if the adviser approves the design, or the alternative route has been built and shown working. (10 minutes)
  - Split the launch-critical items that can only be fully checked after launch into a before-launch check and a later check, so the form can go live. (20 minutes)
  - Correct the follow-up forecast to say it assumes people who typed only "Chinese" will know which language, and show the roughly 15% result if they do not. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The covering message says the e-mails exposing patient names and the 11,842 stored patient entries shouldn't wait for January. The document to be signed leaves both until the January launch or just after. It should give each an early date. *(reasoning or advice)*
2. The forecast that only 6.6% to 8.0% of requests would still need a call leaves out 31 people who typed just "Chinese". It never says it assumes they will know which language. If none do, the figure is about 15%, above the 10% target. *(reasoning or advice)*
3. "Must" items are defined as things the form cannot launch without, but four of them can only be fully checked days or weeks after launch. Read literally, the form could never go live. They need separate before-launch and after-launch checks. *(reasoning or advice)*
4. The privacy-law check passes as soon as a written answer exists, even if the answer is "no". It should require an answer approving the design, or proof that the alternative route has been built. *(reasoning or advice)*
5. The holiday reminder goes out on Mondays, but its test sets the date to 1 October 2027, a Friday, and expects the e-mail. A correctly built form would be marked as failing. The test should use Monday 4 October. *(fact or figure)*

Slips that would do no harm:

1. The "Same as me" button copies a name of up to 80 characters into a box that holds 60, and the document does not say what happens to a longer name. The limits should match. *(does not work)*

The verdict: A thorough, readable requirements document whose counts, charge rules and worked examples hold up against the files. Before signing, fix the late dates for stopping current patient-data leaks, the optimistic follow-up forecast, and several pass tests that cannot work as written.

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
| What it does best | It turns every field, charge rule and failure case into plain-language requirements with exact tests that a non-technical person can mark pass or fail. | It turns every field, charge rule and failure case into a plain-language line that Nicole can test, backed by counts from the log. | Every form field, hidden value and charge rule is pinned down and matched to plain-language tests Nicole can actually run. |
| What holds it back | Some acceptance tests are faulty, and the document leaves the current patient-data exposure running until January although the message calls it urgent. | The document leaves the live patient-data exposures until January, and its privacy check passes on any written answer, even a "no". | Privacy handling is loose: the HIPAA check passes on any written answer, and today's patient-data exposure gets no early fix date. |
| Why this grade | It covers everything asked, with counts from the files, reasoned choices to initial and worked test cases. A few tests and dates need correcting, but these are short edits; most professionals would deliver something thinner and less checkable. | It covers everything asked, in words non-coders can follow, with worked charge examples and real evidence. The faults are a few lines to correct before signing, and most professionals would hand in something thinner with more gaps. | It delivers everything the meeting asked for, with real counts, exact rules and testable requirements in plain English. The confirmed faults need a few line edits before signing, and most professionals would leave larger gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the Q3 log: 216 of 424 requests needing follow-up, 338 contacts, all 12 reason counts, splits by setting and mode, duplicates, series, files, ASL, time zones and medians. All match.
- Applied the rush, 4-desk-hour and after-hours rules to all 424 rows: 30 rush, 24 after-hours, 13 short notice (5 received when the desk was closed). All 7 rate disputes checked. All match.
- Recomputed the 28 to 34 (6.6% to 8.0%) residual. The arithmetic is right, but it leaves out the 31 requests typed only as "Chinese". Counting them gives 64 (15.1%).
- Checked the analytics figures: phone and desktop starts and sends, the table 6.2 visit counts, and 1,026 of 1,038 (98.8%). All match.
- Compared the field table with Rosterline API v2.3: every field is covered, and limits, prefixes, allowed values and language codes are right. One small mismatch in the "Same as me" copy.
- Worked through the 24 rule cases and T-1 to T-9: weekdays, holidays, counted hours, UTC conversion and the March clock change. All correct.
- Compared the holiday list, minimums, team rule and certification table with the 2026 terms. They match.
- Recomputed the contrast figures (2.05, 2.57, 2.32). They match the stated 2.1, 2.6 and 2.3.
- Rendered the document: 23 pages, contents page numbers correct, no overlapping or cut-off tables.
- Compared message.md with the document: the counts of 59 requirements, 22 choices, 24 cases and 9 tests are right. The urgency about stored entries and the auto-reply is not carried into the dates.
- Checked the priority definition against each pass condition. Several Must items can only be tested after launch.

Inspector 2:

- Recounted the whole Q3 log (424 requests: 216 with follow-ups, 338 calls, all 12 reason counts, setting, mode, account, time zone, files, series, duplicates, medians, spam gaps): all match the document
- Recomputed rush, short-notice and after-hours for every Q3 request from the 2026 terms: 30, 13 and 24, as stated; all 7 charge disputes were rush or after-hours
- Recomputed the 'how close is the target' range: 28 to 34 requests, 6.6% to 8.0%, correct
- Checked all 24 Appendix A cases against the terms and the 2027 calendar: all correct
- Checked Appendix B conversions to universal time, including the March 2027 clock change: correct
- Checked form fields, limits, prefixes and codes against the Rosterline API 2.3: every field is covered and lengths fit
- Checked browser table and phone/desktop conversion against the analytics: 1,026 of 1,038 visits, correct
- Computed contrast of the present form's colors: about 2.05, 2.57 and 2.32, as stated after rounding
- Rendered the document: 23 pages, contents page numbers right, 59 requirements, 22 choices, no clipped or overlapping text
- Read each pass test against its own requirement, the priority definitions and the dates: found the problems listed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: 216 of 424 Q3 web requests (50.9%) needed a follow-up. Requests carrying each reason: DUR 59, LANG 46, ADDR 38, REF 31, CONT 27, LINK 22, CHG 21, DUP 13, MODE 11, CERT 10, TZ 9, RATE 7. Only CHG (21 requests, 5.0%) is outside the form's control, so under 10% (at most 42 of 424) is reachable if length, language, address, contact, reference, link, mode, credential, time zone, charge notices and duplicate protection are all covered.
   - The work **agrees**
2. Conditional fields follow the log: ADDR and CONT occur only on ONSITE jobs, LINK only on VIDEO, REF only on LEG and EDU, CERT only on LEG. So site fields are required when on-site; link source when video (link itself may follow); dial number when telephone; claim/matter/PO asked for legal and education with an 'it's coming' choice for legal (billing\_ref\_pending); length always, 15-600 min in 15s. 'Chinese' was typed 39 times: 16 Cantonese, 8 Toishanese, 15 Mandarin. The form must separate these (Toishanese = yue + dialect) and offer 'not sure' = und plus a note.
   - The work **agrees**
3. Charge rules from the terms: rush when under 24 hours, skipping Saturdays, Sundays and holidays, 30%, exactly 24 h not rush; website refuses fewer than 4 desk hours (Mon-Fri 8-6); after-hours 1.5x for any part outside 8-6 Mon-Fri, judged in Pacific time even for other zones, rush added on top; minimums 2 h on-site, 1 h video, 30 min phone, but the expected length is sent; ASL over 90 min = interpreters\_needed 2. Rosterline does not calculate rush or after\_hours, so the form must send them. Applied to Q3: 30 rush, of which 13 were under 4 desk hours and would be refused; 24 after-hours; 16 ASL jobs over 90 min.
   - The work **agrees**
4. Time zones: 13 Q3 requests were outside Pacific. The form asks the zone, stores the IANA name and converts using the offset on the appointment date. Example: 10:00 New York on 12 Jan 2027 is 15:00Z and 7:00 Pacific, so after-hours. A 10:00 Pacific weekly series is 18:00Z on 9 Mar 2027 and 17:00Z on 16 Mar 2027.
   - The work **agrees**
5. Series and files: 73 of 424 requests belonged to 11 series, longest 12 dates. Rosterline takes one job per date and 60 calls a minute; 12 dates with 3 files each is 1 + 12 + 36 = 49 calls, and 14 dates is the most that fits (57). Files: 41 emailed, largest 9.6 MB; accept PDF/DOCX/JPG/PNG, 10 MB each, 3 per job. Host limits must rise from 8M to at least 10M per file and above 30M per post. One idempotency key per date prevents duplicates (13 in Q3).
   - The work **agrees**
6. Privacy: the host will not sign a BAA, Rosterline and Google Workspace have. So patient/client names, notes and files must not be kept in WordPress, its database, backups, logs (422 replies repeat the sent values), URLs or the requester's confirmation e-mail. The 11,842 stored entries need exporting or purging, including the 30-day backups, and two former temps' Editor logins removed. If Rosterline is down: limited retries with the same key, then tell the requester plainly it was not sent, keep their entries on the page and give the phone/text number; no queue of patient data on the site.
   - The work **agrees**
7. Accessibility, devices, speed: WCAG 2.1 AA at least (district vendor agreement), visible labels, no reCAPTCHA or other outside script. Mobile start-to-submit is 80/180 = 44% against 267/316 = 84% on desktop; 71 sessions were 360 px wide and 241 were 1366 px, so it must work from 360 px or narrower. Edge/Chrome 138+, Firefox 140+, Safari 17+ and Samsung Internet 28+ cover 1,026 of 1,038 sessions (98.8%). LCP is now 4.8 s on mobile; a 2.5 s target at the 75th percentile is the usual standard.
   - The work **agrees**
8. Not in January: live availability, changing/cancelling online and booking history are not available in API 2.3 (section 9); login and copy-last-booking are ruled out by the meeting. The calendar file is met by setting notify\_requester to true. Account matching by e-mail domain gives one account for 264 of 424 requests (62.3%); Ocean Avenue's 142 requests match two accounts and 18 individual requests match none, so those need an UNASSIGNED route or a staff-kept lookup by address, without showing account names to the public.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
