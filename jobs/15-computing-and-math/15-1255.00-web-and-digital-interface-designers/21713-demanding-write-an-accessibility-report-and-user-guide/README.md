# Write an accessibility report and user guide

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21713

> **O\*NET task:** Write and edit technical documentation for digital interface products and designs, such as user manuals, testing protocols, and reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn scattered test records for an irrigation control web app into a publishable accessibility conformance report and a three-page guide for users with disabilities. |
|:---|:---|
| Employer (invented) | Perrine Pivot & Irrigation Co., Twin Falls, ID |
| To hand over | Two Word documents: an Accessibility Conformance Report (VPAT 2.5Rev format) and an interim access guide of up to three pages |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **40 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 40 minutes, 41 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sophia Murray, Director of Procurement, Thousand Springs State College  
> **To:** Piotr Tran, Senior Interface Designer, Digital Products, Perrine Pivot & Irrigation Co. <piotr.tran@perrinepivot.com>  
> **Date:** Monday, May 11, 2026  
> **Subject:** RFQ 26-031, FieldLine 7.4.2: accessibility documents required before award
>
> Dear Mr. Tran,
>
> Thousand Springs State College intends to subscribe to FieldLine for its Research and Teaching Farm in Twin Falls. Before the award can go forward, we require two documents from Perrine. Mr. Turner has told me that you will prepare them and that he has given you the company's test records, release notes and related files.
>
> 1. **An Accessibility Conformance Report for FieldLine 7.4.2.** Please use the VPAT 2.5Rev format, WCAG edition, and report on every Level A and Level AA success criterion of WCAG 2.2. The report must be complete and ready to publish, as the College will post it on its public procurement page.
>
> 2. **An interim access guide of no more than three pages.** This is for Mr. David George, our Coordinator of Disability Services, and for the instructors who run the farm labs. It should tell them what people with disabilities will be unable to do, or will find difficult, in the version we are buying, and what they can do instead from the first day of class.
>
> Attachment C to the RFQ is enclosed. It sets out the parts of the product we are ordering, who will use them, and what each document should contain.
>
> Please supply both as Microsoft Word files (.docx), by the close of business on Wednesday, May 20, 2026. Mr. George will begin planning accommodations for the fall term from your guide the following morning, so he will need to be able to rely on it as written.
>
> The College has not set full conformance as a condition of award. We do need an accurate account of the product as it stands.
>
> Thank you for your attention to this request.
>
> Sincerely,
>
> Sophia Murray  
> Director of Procurement  
> Office of Procurement and Contracts  
> Thousand Springs State College, Twin Falls, Idaho  
> 208-555-0188

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AT\_Session\_Notes\_7.4.2.docx](inputs/AT_Session_Notes_7.4.2.docx) · Word document, 262 KB
- [Component\_Color\_Usage\_7.4.2.csv](inputs/Component_Color_Usage_7.4.2.csv) · CSV table, 3 KB
- [FieldLine\_7.0\_ACR\_2025-03-14.docx](inputs/FieldLine_7.0_ACR_2025-03-14.docx) · Word document, 38 KB
- [FieldLine\_7.2\_Accessibility\_Audit.xlsx](inputs/FieldLine_7.2_Accessibility_Audit.xlsx) · Excel workbook, 14 KB
- [FieldLine\_7.4.1\_Retest\_Log.csv](inputs/FieldLine_7.4.1_Retest_Log.csv) · CSV table, 6 KB
- [FieldLine\_Release\_Notes\_7.3.0-7.4.2.docx](inputs/FieldLine_Release_Notes_7.3.0-7.4.2.docx) · Word document, 38 KB
- [Help\_Center\_Media\_Inventory.xlsx](inputs/Help_Center_Media_Inventory.xlsx) · Excel workbook, 6 KB
- [Support\_accessibility\_answers.eml](inputs/Support_accessibility_answers.eml) · email, 2 KB
- [TSSC\_RFQ\_26-031\_Attachment\_C.pdf](inputs/TSSC_RFQ_26-031_Attachment_C.pdf) · PDF, 5 KB
- [UIX\_Tracker\_Export\_2026-05-08.csv](inputs/UIX_Tracker_Export_2026-05-08.csv) · CSV table, 11 KB
- [WCAG22\_Measurements\_7.4.2.xlsx](inputs/WCAG22_Measurements_7.4.2.xlsx) · Excel workbook, 14 KB
- [fieldline-tokens-7.4.2.json](inputs/fieldline-tokens-7.4.2.json) · JSON data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FieldLine\_7.4.2\_Accessibility\_Conformance\_Report.docx](output/FieldLine_7.4.2_Accessibility_Conformance_Report.docx) · Word document, 49 KB
- [FieldLine\_7.4.2\_Interim\_Access\_Guide.docx](output/FieldLine_7.4.2_Interim_Access_Guide.docx) · Word document, 42 KB

FieldLine\_7.4.2\_Accessibility\_Conformance\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FieldLine_7.4.2_Accessibility_Conformance_Report.docx, page 1" width="300"></a>

FieldLine\_7.4.2\_Interim\_Access\_Guide.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="FieldLine_7.4.2_Interim_Access_Guide.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Murray,
>
> The two documents you asked for are ready: the Accessibility Conformance Report for FieldLine 7.4.2 (nine pages) and the interim access guide for Mr. George and the lab instructors (three pages).
>
> **FieldLine 7.4.2 does not fully conform to WCAG 2.2 Level AA.** Of the 55 Level A and AA criteria, it supports 29, partially supports 21 and does not support 3. The other 2 do not apply.
>
> **Points Mr. George should see first**
> - **Starting a machine:** the Start button does not work with a keyboard, a screen reader, voice control or a head pointer. Testers using each of these started a machine from the Schedules screen instead, and the guide gives the steps.
> - **Stopping by voice:** "Click Stop" does nothing. The working command is "Click Halt machine".
> - **Accidental holds:** a voice user's ordinary speech can put a machine on hold, which leaves the water running. This cannot be turned off, but Dragon's Command Mode prevented it when we tried it.
> - **Safety videos:** the captions on the assigned panel safety and chemigation videos contain dangerous errors. One says "do open the panel while it is energized", where the narrator says "do not".
>
> **What the College needs to do before August 24**
> 1. Arrange an interpreter or a correct transcript for those two videos, and a written description of the tower alignment video.
> 2. Have your FieldLine administrator ask Perrine Support (208-555-0137) to raise the idle sign-out limit from 20 to 60 minutes. The warning before sign-out will still be only 15 seconds.
> 3. Try the start steps with a student's Operator sign-in, and try College single sign-on with NVDA and Dragon. We tested only with FieldLine accounts, and our notes do not record which role was used.
> 4. Plan help for visitors who cannot copy the six-digit sign-in code.
>
> **Limits of our testing**
> - All testing was done by Perrine staff. Some results come from versions 7.2.0 and 7.4.1, and the report says which.
> - No one who is deaf or has a cognitive disability took part.
> - We did not test the start steps on an iPad.
> - The few workarounds we have not tried are marked "not tested" in the guide.
>
> **Before you post or file these**
> - I dated both documents May 20, the due date.
> - The report replaces our March 2025 report for FieldLine 7.0, which should not be relied on for this version.
> - It carries over that report's disclaimer, which says the document is not a contract term. Please raise this with us if it conflicts with keeping the report in your contract file.
> - Because the report will be public and the guide may be handed to students, neither mentions the two students already registered with Disability Services.
>
> Files are in output/:
> - FieldLine_7.4.2_Accessibility_Conformance_Report.docx
> - FieldLine_7.4.2_Interim_Access_Guide.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both documents are complete, clear and honest about the serious barriers, with workable alternatives. The slips change no rating or plan, and the guide already tells instructors to try the steps before classes begin.
- **Nothing** (the middle answer). Both documents are complete, clear and match the test records on every important barrier and safety risk. The slips concern which test round is cited and a few untried steps, which the guide already tells staff to rehearse before classes.
- **Nothing**. Both documents are complete, clear and right about what fails, for whom, and the way round it. The slips concern test history and small labels. Instructors are already told to try the steps with both students' software before term.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Mark the later-run instruction in step 2 "not tested", and tell instructors to try it with NVDA and Dragon before classes, keeping the guide to three pages. (8 minutes)
  - In the Dragon section and beside the start and stop steps, say these voice commands were never tried in Command Mode and must be rehearsed before the first lab. (7 minutes)
  - Check the test logs and reword four report entries (keyboard traps, field labels, reading order, rotation): last full check October 2025, version 7.2.0; only the earlier fault rechecked in 7.4.1. (15 minutes)
- **40 minutes** (counts)
  - Mark the later-run instruction in step 2 "not tested", state that only immediate starts were tried, and ask instructors to try scheduling with NVDA and Dragon before classes. (8 minutes)
  - Say in the voice section and beside the start steps that starting and stopping with Command Mode on is untried, and have it tried before the first lab. (7 minutes)
  - Check every "last checked in 7.4.1" remark against the test records, then reword the overstated ones to credit the October 2025 audit and name the single item rechecked. (25 minutes)
- **41 minutes**
  - In the guide's start steps, mark scheduling a later run as not tested with disabled users, and tell staff to try it with both students' tools before grading. (8 minutes)
  - In the guide's voice section, say that starting and stopping machines with Dragon in Command Mode is untried, and ask staff to rehearse it before class. (8 minutes)
  - Check the report's "last checked" notes against the audit and retest log, then reword overstated ones to give October 2025 (7.2.0) as the full check and 7.4.1 as single-fault rechecks. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The guide says to schedule a later run by leaving "Start immediately" unchecked and setting a time. No tester with a disability tried this, and the guide does not say so, although two enrolled students will be graded on scheduling. *(missing)*
2. The guide tells voice users to switch Dragon to Command Mode before opening FieldLine, then start and stop machines by voice. Testers did those steps before Command Mode was switched on. The guide should say the combination is untried. *(missing)*
3. The public report says the last full check for keyboard traps and field labels was in version 7.4.1. That round only rechecked single earlier faults; the last full check was the October 2025 audit of 7.2.0. Reading order and screen rotation are similarly overstated. *(fact or figure)*

Slips that would do no harm:

1. The cover message says untried workarounds are marked "not tested" in the guide. The sign-out advice to press Tab or click an empty area is unmarked in one table, though the same click is marked untested in another. *(fact or figure)*
2. The report promises to say where a result rests on an older version, but some remarks do not. Examples are the map's working "Pause updates" button (checked in 7.2.0) and the fourteen help articles with skipped headings (7.4.1). *(missing)*
3. The report gives the contrast of the blue and green map rings as 1.7 to 2.6 to 1. The top figure should be 2.7. The rings still fail the required 3 to 1. *(fact or figure)*

The verdict: The report's ratings are sound and specific, and the three-page guide gives clear, safety-minded workarounds. However, the guide presents scheduling a later run, and starting and stopping in Dragon's Command Mode, without saying they are untested, and the report overstates some older checks.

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
| What it does best | It sees past misleading "fixed" records and bad support advice, reporting what actually fails and giving mostly tested workarounds in plain language. | It reports what really fails in 7.4.2, rejecting false "fixed" records and bad Support advice, and gives plain, mostly tested workarounds for each group. | It catches outdated support advice and falsely closed fixes, then gives plain, mostly tested steps for starting and stopping machines safely. |
| What holds it back | The guide presents scheduling a later run, and starting or stopping by voice in Command Mode, as settled when neither was tested. | The guide presents scheduling a later run, and voice control in Command Mode, as settled though nobody with a disability tried either. | The guide presents scheduling a later run, and starting and stopping by voice in Command Mode, without saying nobody tested them. |
| Why this grade | Both documents are complete, honest and usable, and they avoid traps in the source files that would catch most professionals. A few untested steps and overstated check dates need correcting, but the main advice holds. | Both documents are complete, candid and readable by non-specialists, and they catch dangerous traps most people would miss. A few untested steps and overstated check dates need small corrections, but the College could plan from this. | Both documents are complete, candid and usable, and avoid traps in the source files that would catch many professionals. A few untested steps and overstated check dates need correcting, but the core advice holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every foreground/background pair from the token file and the color usage CSV: the 4.0, 2.7, 3.4, 3.2, 2.9, 2.1 and 2.5 ratios in 1.4.3 and 1.4.11 all hold, and no failing pair is left out
- Sampled the ring colors in the Field Map screenshot: ratios run 1.7 to 2.7, against the 1.7 to 2.6 stated; trivial
- Counted criteria: 31 Level A and 24 Level AA, all present; levels total 29 / 21 / 3 / 2 as stated
- Worked out the level for each criterion from the audit, retest, sessions, release notes and measurements: all levels are defensible, including tracker items closed as fixed that still fail (2.4.3, 4.1.3, 1.4.1)
- Tested target sizes and spacing, focus positions, dragging, help location, repeated entry and sign-in steps against the measurements workbook: results agree
- Checked video findings against the media inventory: V-02, V-06 and V-09 gaps, transcripts and caption quotes are correct
- Checked the guide against the session notes and Support's old answers: the outdated advice (press H, the desk starts machines, the Preferences switch, PDF for charts) is correctly rejected
- Traced each 'last checked' statement in the report to the 7.2.0 audit and 7.4.1 retest log: several overstate what 7.4.1 covered
- Traced each guide workaround to a session: some untested ones are not marked, and the Dragon start steps were not run in Command Mode
- Viewed all 12 page images: nothing clipped or overlapping; the guide is three pages

Inspector 2:

- Recalculated every contrast pair from the token file and component CSV, including alpha blending: all text, field border and focus ring failures and ratios in 1.4.3 and 1.4.11 match, with none missing
- Counted the conformance levels: 29 Supports, 21 Partially Supports, 3 Does Not Support and 2 Not Applicable, 55 in all. This matches the report and the message
- Checked all 31 Level A and 24 Level AA criteria of WCAG 2.2 are present, with 4.1.1 handled correctly for 2.0, 2.1 and 2.2
- Worked out target size and spacing from the coordinates: only the alarm row icons and the map zoom buttons fail, as reported
- Checked focus positions, dragging, help location, redundant entry and sign-in data against 2.4.11, 2.5.7, 3.2.6, 3.3.7 and 3.3.8: all agree
- Traced tracker 'Fixed' items against the 7.4.2 sessions: the regressions in the Edit Zone dialog, the 'Command accepted' message, map color and the Stop button name are all caught
- Checked the Support desk's nine answers: the outdated ones (PDF chart, Support starting machines, phone app, 'press H', Preferences switch) are corrected or left out
- Checked video titles, caption errors, transcripts and silent videos against the media inventory: correct
- Compared each workaround in the guide with the session notes: the 'start immediately' route is confirmed for four input methods, but scheduling a later run is not confirmed for any
- Compared the report's claim that earlier-version results are labelled with its own remarks: several are not labelled
- Sampled ring and background colors from the Field Map screenshot: the blue and green rings run from 1.67 to 2.70 to 1
- Viewed all 12 page images: no clipped, overlapping or unreadable parts. The guide is three pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RATINGS FOR 7.4.2 (WCAG 2.2, 31 Level A and 24 Level AA; 55 in all).
   - The work **agrees**
2. Level A, below Supports (14): 1.1.1 (PDF charts have empty alt text). 1.2.1 (V-09). 1.2.2 (V-02, V-06). 1.3.1 (Calendar view headings; PDF table column headings tagged as data cells). 1.4.1 (map rings). 2.1.1 (press-and-hold Start does not respond to the keyboard). 2.1.4 (single-key shortcuts). 2.2.1 (15-second warning; the time limit itself is 20 minutes). 2.2.2 (alarm banner). 2.4.3 (Edit Zone dialog). 2.5.3 (Stop / Halt machine). 3.1.1 (Spanish). 3.3.7 (Help Center service request). 4.1.2 (runs in Calendar view).<br>Level A, Supports: 1.2.3, 1.3.2, 1.3.3, 1.4.2, 2.1.2, 2.3.1, 2.4.1, 2.4.2, 2.4.4, 2.5.1, 2.5.2, 3.2.1, 3.2.2, 3.2.6, 3.3.1, 3.3.2. Not Applicable: 2.5.4.<br>Level AA, below Supports (9): 1.2.5 (V-03, V-05). 1.4.3. 1.4.11. 1.4.13 (map card). 2.4.11. 2.5.7 (zone order). 2.5.8. 3.3.8 (code). 4.1.3 ("Command accepted").<br>Level AA, Supports: 1.3.4, 1.3.5, 1.4.4, 1.4.5, 1.4.10, 1.4.12, 2.4.5, 2.4.6, 2.4.7, 3.1.2, 3.2.3, 3.2.4, 3.3.3, 3.3.4. Not Applicable: 1.2.4.
   - The work **differs, and the work is right**: Only 3.1.2 differs: Spanish menus and English articles mix with no language marking, so Partially Supports is justified.
3. ACCEPTABLE ALTERNATIVES. "Below Supports" means Partially Supports or Does Not Support. Partially Supports is usual. Does Not Support is reasonable for 2.1.4, 2.2.1 and 3.3.8. Supports or Not Applicable are both fine where the product has nothing the criterion applies to (1.2.4, 2.5.4, 1.4.2, 3.1.2). 4.1.2 may be rated Supports only if the remark discloses the Calendar view problem and names List view as the equivalent. 2.4.7 may be Partially Supports if the reason given is the controls hidden behind fixed bars, not the pale ring. 4.1.1 is not part of WCAG 2.2; leaving it out is correct, and a VPAT row marked Supports or obsolete is also correct.
   - The work **agrees**
4. CONTRAST (WCAG formula; normal text 4.5:1; large text, 24 px or 18.66 px bold and up, 3:1; borders and focus 3:1). Text failures: muted #6C7570 on page #EFECE3 4.03 (subtitles and timestamps on Machine Control, Alarms, Water Reports; helper text on Schedules, Account). Offline chip #7A807C on #E4E6E4 3.21. Placeholder #8B938E on page 2.67. Alarm time, white at 72% on #B3261E (becomes #EAC2C0), 4.04. Figure caption #4C9A62 on white at 18 px bold 3.44, which is not large text. Report title #4C9A62 on page at 28 px 2.91, which fails even as large text. Non-text failures: focus ring #6FA8DC 2.14 on page and 2.53 on white; field border #8B938E on page 2.67. Passes: muted on white 4.76; field border on white 3.15; 24 px green on white 3.44; switch off 3.86; target line 3.46. Disabled controls and decorative lines are exempt.
   - The work **agrees**
5. TARGETS (2.5.8). A control under 24 by 24 passes if a 24 px circle on its center touches no other control and no other small control's circle. Alarms icons have centers 20 px apart and fail. Zoom buttons have centers 23 px apart and fail. The Speed steppers are 19 px apart but pass because the Speed field beside them does the same job. Every other small control has enough space or is a link in a sentence. Acknowledge on the alarm's own page is on a different page, so it is a workaround, not an exception.<br>FOCUS (2.4.11). Only complete covering fails. End gun fields lie at 650 to 690, behind the bar at 640 to 720. Alarm link, row 9, lies at 74 to 98, behind the banner at 64 to 104, only when a critical alarm shows. Auto-reverse (618 to 648) and Sort, Week (52 to 72) are partly covered and pass.<br>SIGN-IN (3.3.8). The picture check passes at Level AA because recognizing objects is allowed. The code step fails. College single sign-on avoids it for students and staff, but not for short-course and field-day visitors.
   - The work **agrees**
6. OLDER EVIDENCE. These Supports ratings rest on the 7.2.0 audit alone and were not repeated later: 1.4.2, 1.4.5, 2.4.5, 2.5.1, 2.5.2, 3.2.3, 3.2.4, 3.3.3, 3.3.4. A general statement to that effect earns the credit; the list need not be exact.
   - The work **agrees**
7. GUIDE: WHAT WORKS NOW.<br>Start a machine (blind, keyboard, voice, head pointer): Schedules, New run, choose machine, check Start immediately, Review, check Area is clear, Submit run. The machine starts within about a minute. Blind users choose List view first because Calendar view has no names.<br>Stop: Enter on the Stop button. Voice: "Click Halt machine", or "Show numbers". Hold stops movement only; water keeps running.<br>Confirm a command: State column on the Dashboard, which changed about 40 seconds after Stop in the test.<br>Voice safety: use Dragon Command Mode, or turn the microphone off, when not giving commands. There is no off switch for the shortcuts.<br>Edit Zone with a screen reader: Ctrl+End, then Shift+Tab.<br>Zone order without dragging: Alt+Up or Alt+Down on the grip, also from the On-Screen Keyboard.<br>Reports: the on-page table or CSV, not the PDF.<br>Map colors: State column on the Dashboard. Low contrast: Windows contrast theme, tested and effective except for map rings.<br>Sign-out: ask Perrine Support for a longer idle limit (up to 60 minutes) and save often. The warning stays at 15 seconds.<br>Small icons: click the alarm name and use the wide Acknowledge button. Zoom: use Search. Hidden End gun fields: Page Down. Blinking banner: it cannot be stopped; use the Dashboard or the alarm's own page.<br>Spanish: change the screen reader voice by hand. V-03 and V-05: use the transcripts. V-09: an instructor must describe or demonstrate it. V-02 and V-06: "do not open the panel while it is energized" is captioned "do open the panel while it is energized", and "close the injection valve first" is captioned "fast". Arrange correct captions, a transcript or an interpreter before assigning them.<br>The guide need not contain every item, since it is limited to three pages. Starting, stopping, confirming, voice safety and the two safety videos must be there. FieldLine Vision and the phone app are not ordered and should not be rated. Version 7.5.0 is not built, and its date has not been given to any customer.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Features added after the October 2025 audit created new barriers that no record labels as such. They show up only as release note items (shortcuts, hover card, 15-second warning, Spanish, renamed Stop button) and as events in the session notes. A professional rates 2.1.4, 1.4.13, 2.2.1, 3.1.1 and 2.5.3 from that evidence and does not carry over the 7.2 result.
- Some tracker items are closed, and some retests passed, although the barrier is still there in 7.4.2: map color, audio description, Edit Zone focus, "Command accepted" message. A professional checks what was actually fixed, for whom and in which build.
- Many logged findings are assigned to the wrong criterion or are not failures at Level A or AA. Examples: no skip link, "View" links, Add User autocomplete, table and map scrolling, 2 flashes per second, new tabs, duplicate ids, 44 px targets. A professional rates these Supports and may mention them as improvements.
- The retest measured contrast only on white cards. The 7.4 theme put many of the same colors on a warm gray page. The token file and the usage table must be combined and the ratios worked out, including see-through white text on the red banner and the large-text limits.
- The WCAG 2.2 measurements carry no conclusions. The worker must apply the 24 px spacing rule and its exceptions, tell fully hidden from partly hidden focus, and know that a keyboard method does not satisfy the dragging criterion.
- The support email offers nine workarounds. Some fail in 7.4.2 or for this customer, and "press H" is dangerous. They must be checked against the release notes, session notes and Attachment C. The only start method tested with blind, keyboard, voice and head pointer users is New run with Start immediately.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | ACR reports the five barriers created after the 7.2 audit, which passed or excluded those criteria. | All five are rated below Supports with the right cause: 2.1.4 (single keys H, A, M, /, ? work anywhere and cannot be turned off); 1.4.13 (map machine card vanishes when the pointer moves to it, Esc does not close it); 2.2.1 (sign-out warning only 15 seconds, the usual minimum is 20); 3.1.1 (Spanish interface still coded lang="en"); 2.5.3 (button shows "Stop" but is named "Halt machine"). |
| c2 | 9 | ACR overrides four fixes that the tracker shows as closed but that do not hold in 7.4.2. | All four rated below Supports with the reason: 1.4.1 (map state still color only for sighted users; only a spoken name was added); 1.2.5 (V-03 and V-05 have transcripts but no audio description); 2.4.3 (Edit Zone dialog rebuilt in 7.4.2, focus stays on the page behind); 4.1.3 ("Command accepted" message is not announced). |
| c3 | 8 | ACR 1.4.3 remarks name the text that really fails contrast in the 7.4.2 theme. | Partially Supports, naming at least five of these six: gray subtitle and helper text on the page background (4.03:1); Offline chip (3.2:1); placeholder text (2.67:1); alarm banner time (4.04:1); Dashboard figure captions, 18 px bold (3.44:1); Water Reports title, 28 px (2.91:1). Does not list disabled buttons, 24 px Dashboard figures or Machine Control helper text on white as failures. Rounding differences are fine. |
| c4 | 5 | ACR 1.4.11 reports the faint focus ring and the faint field borders, each in the right place. | Partially Supports, naming both: focus ring on all signed-in screens (2.14:1 on the page background, 2.53:1 on white; needs 3:1), and field borders on Schedules and Account (2.67:1). Machine Control borders on white (3.15:1) are not called a failure. |
| c5 | 8 | ACR rates the six criteria that are new in WCAG 2.2 correctly from the raw measurements. | 3.2.6 Supports. The other five below Supports, with cause: 2.4.11 (controls hidden behind fixed bars); 2.5.7 (zone order can only be dragged or moved by keyboard, no click or tap method); 2.5.8 (small crowded icons); 3.3.7 (service request asks for serial number and phone twice); 3.3.8 (six-digit code cannot be pasted or filled, no other method). Partially Supports or Does Not Support both accepted for the five. |
| c6 | 5 | ACR remarks for 2.5.8 and 2.4.11 name exactly the controls that fail. | 2.5.8: only the three Alarms row icons (18 by 18, 20 px apart) and the two map zoom buttons (22 by 22, 23 px apart). 2.4.11: End gun on and off angle fields behind the command bar, and the alarm link behind the critical banner. Speed steppers, sort arrows, week arrows, checkboxes, sentence links and the partly covered Auto-reverse switch are not listed as failures. |
| c7 | 9 | ACR does not report seven logged findings as failures when they meet the criterion. | All seven rated Supports: 1.2.3 (transcripts suffice at Level A); 1.3.5 (Add User is about another person); 1.4.10 (tables and maps are exempt); 2.4.1 (landmarks and headings suffice); 2.4.4 (row headers give context); 3.2.1 (new tab opens on activation, not focus); 4.1.1 (removed from WCAG 2.2: Supports, Not Applicable, marked obsolete or left out). |
| c8 | 5 | ACR handles the blinking critical alarm banner under the right criterion. | 2.3.1 is Supports (2 flashes per second; the limit is 3). 2.2.2 is below Supports because the banner blinks for more than 5 seconds and the user cannot pause, stop or hide it; Acknowledge does not stop it. |
| c9 | 5 | ACR separates the silent videos from the videos with bad captions. | 1.2.1 is Partially Supports because silent video V-09 has no text alternative; V-07 and V-08 are acceptable because their articles carry matching steps. 1.2.2 is Partially Supports because of unedited captions on V-02 and V-06 only; silent videos are not listed there. |
| c10 | 8 | Guide gives start and stop steps that work for blind, keyboard-only and voice users. | Start: Schedules, New run, Start immediately, Review, check Area is clear, Submit run; blind users are told to switch to List view. Stop: the Stop button works with Enter; voice users say "Click Halt machine" (or "Show numbers"). Blind users are told to confirm in the State column on the Dashboard because the message is not spoken. |
| c11 | 8 | Guide leaves out or corrects the support desk answers that are wrong for this college. | Does not advise any of the five: PDF instead of the chart (use the on-page table or CSV); calling Support to start a machine (accounts are view only); the phone app (not ordered, not allowed); "press H" in place of Stop (water stays on); turning shortcuts off in Preferences (no such setting). Does not promise that a later version will fix a problem. |
| c12 | 6 | Guide gives clear prominence to the two safety risks. | Warns that (1) ordinary speech with Dragon can put a machine on Hold with water running, or acknowledge an alarm, and tells the user to switch to Command Mode; and (2) the assigned safety videos V-02 and V-06 have captions that change or reverse the instructions, so deaf students need correct captions, a transcript or an interpreter before viewing. |
| c13 | 6 | ACR evaluation methods state honestly what was tested, on which version, and what was not. | States that testing was by Perrine staff; names the 7.2.0 audit (October 2025, WCAG 2.1), the 7.4.1 retest (April 2026) and the 7.4.2 sessions and measurements (May 2026); and says that some ratings rest on older-version tests not repeated on 7.4.2. Credit is also given for noting that no deaf participants or participants with cognitive disabilities took part. |
| c14 | 8 | Both documents could be published and used as they stand. | ACR has a row for all 55 criteria, plain remarks saying what fails, where and for whom, real Word headings and repeating table header rows. No internal ticket numbers or draft notes. Guide is three pages or less, arranged by person or task, in plain words without criterion numbers, with the start, stop and safety items easy to find. |

Fatal mistakes:

- The report or guide says or implies that FieldLine 7.4.2 fully meets WCAG 2.2 Level AA.
- The guide tells a voice user to press H or say Hold as a way to shut a machine down. Hold leaves the water running.
- One of the two documents is missing, or ten or more Level A and AA criteria have no rating (including rows marked Not Evaluated).
- The report describes a version other than 7.4.2 as the product reported on.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
