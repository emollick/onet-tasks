# Write the Activities Finder website specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21707

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the build specification for a resort website's new activity search and booking pages, using approved wireframes, meeting notes, a booking system guide, traffic data and company web standards. |
|:---|:---|
| Employer (invented) | High Plateau Parks & Resorts, Flagstaff, AZ |
| To hand over | Website specification (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **45 minutes**, so 96.9% of a person's time is saved (three judges: nothing, 45 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marisol Andrews <marisol.andrews@highplateauresorts.com>  
> **Date:** Tuesday, April 14, 2026, 4:52 PM  
> **Subject:** Fwd: Activities Finder: what we need before sprint planning
>
> Hi! Forwarding this from Vernon. Could you write the specification for the Activities Finder? Joshua drew the wireframes but he's on the lobby kiosks now, so it's yours. Sorry, should have said so on Monday!
>
> One Word document (.docx), please. Vernon's developers will build from it and paste bits into tickets, and Olga's QA team will write their tests from it. I need it by end of day Friday the 17th.
>
> Everything's attached: wireframes, Cheyenne's meeting notes, Larry's activity list, Samir's Cairn stuff, Benjamin's browser numbers and Silvia's platform standards. The design is settled, so nothing to redraw. The on-screen messages (no results, Cairn down and so on) don't have wording yet, so write those as you go. Oh, and Larry will read the front part, so start with a page he can follow.
>
> Thank you!!  
> Marisol
>
> ---------- Forwarded message ----------  
> **From:** Vernon Gomez <vernon.gomez@highplateauresorts.com>  
> **Date:** Tuesday, April 14, 2026, 2:17 PM  
> **To:** Marisol Andrews  
> **Subject:** Activities Finder: what we need before sprint planning
>
> Marisol,
>
> We plan the sprint Monday the 20th. Two of my four developers weren't in either meeting, so the spec has to stand by itself. What we need in it:
>
> - What each screen does, part by part, using Joshua's part numbers
> - Where every piece of information comes from and how it's shown
> - How we talk to Cairn, and what happens when it's slow or down
> - Browsers and devices we have to support
> - The server software, languages and protocols it runs on
> - Accessibility, speed, search engine and analytics requirements
> - What happens to the old pages
> - What's not in this release
>
> Number the requirements, and write each one so Olga's people can tell whether it passed.
>
> Thanks,  
> Vernon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [activities-finder-meeting-notes.docx](inputs/activities-finder-meeting-notes.docx) · Word document, 40 KB
- [activities-finder-wireframes-v3.pdf](inputs/activities-finder-wireframes-v3.pdf) · PDF, 83 KB
- [activity-inventory\_2026-04-08.xlsx](inputs/activity-inventory_2026-04-08.xlsx) · Excel workbook, 18 KB
- [cairn-activities-api-v2.4.pdf](inputs/cairn-activities-api-v2.4.pdf) · PDF, 53 KB
- [cairn-sample-responses.json](inputs/cairn-sample-responses.json) · JSON data, 14 KB
- [ga4-tech-details\_2026-Q1.xlsx](inputs/ga4-tech-details_2026-Q1.xlsx) · Excel workbook, 8 KB
- [web-platform-standards-2026.docx](inputs/web-platform-standards-2026.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Activities-Finder-Specification.docx](output/Activities-Finder-Specification.docx) · Word document, 682 KB

Activities-Finder-Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Activities-Finder-Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Activities-Finder-Specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marisol,
>
> The Activities Finder specification is ready as one Word document of 34 pages. Page 1 is written for Larry. The other pages answer Vernon's list, in close to his order.
>
> There are 151 numbered requirements. Those for the screens use Joshua's part numbers, and each has a test next to it. Section 6.4 has the wording for every on-screen message. Appendix B gives Olga's team filter counts, list order and expected results for all 19 of Samir's sample departures.
>
> **Questions still open**
>
> None of these stops Monday's planning. The spec says what to build until each is answered.
>
> 1. **Larry and you:** Who writes the 40 long descriptions and the photo descriptions for screen readers? They aren't in Larry's list, and pages can't be published without them. I suggested May 8.
> 2. **Larry:** What is the cancellation policy text? Every activity page shows it.
> 3. **Larry:** Cairn's prices are before tax. Should the page say so?
> 4. **Samir:** What is Cairn's test checkout address? Without it, QA can't run a full trip to checkout and back on staging.
> 5. **Vernon:** Can the Sunday staging refresh be paused from May 10 to 22? Otherwise the May 17 refresh wipes QA's pages mid-test.
> 6. **You and Larry:** Does the old Things to Do page hold anything for the other 32 properties? It will redirect to a page that covers only six.
>
> **Choices to check**
>
> Where the notes and drawings were silent or disagreed, I picked an answer. All 12 are in section 2.2. These are the ones people are most likely to question:
>
> - **Private boats** say "Available" until they sell out, never "Only 2 left", because Cairn counts boats, not seats.
> - **Walk-up activities** keep their times when Cairn is down, because those times come from Drupal. The notes say "no times".
> - **After an activity's season ends**, its card says "Season ended" and the date. Neither meeting covered this.
>
> The suggested due dates, the one-second target for filter updates and the 50-calls-a-minute cap on our Cairn requests are also mine, so change them if they don't suit.
>
> I checked the layout in LibreOffice, not Word. If page numbers look off, right-click the contents list and choose Update Field.
>
> The file is `output/Activities-Finder-Specification.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 4 | 1 |
| Without it | 30 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It covers everything Vernon asked for, with numbered, testable requirements and expected results matching the source files. The confirmed slips affect a half-hour maintenance window, a rare end-of-season message and one test; the team can settle them while building.
- **Nothing** (the middle answer). It covers everything Vernon asked for, with numbered, testable requirements and finished message wording. The three faults are small edge cases the developers and testers can settle in passing. None stops sprint planning or building.
- **8 minutes**. The specification is complete, clear and accurate enough to plan and build from. One rule breaks a company standard that requires approval before building, while the document says no approval is needed. The other slips can stay.
  - Remove the Sunday exception from the failure-alert rule, or get Silvia Rahman's approval and correct the sentence saying nothing departs from company standards. (8 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **29 minutes**
  - Delete the Sunday exception from the alert rule (CAIRN-16) and its test, so section 9's no-departures statement holds; otherwise, list it there for Silvia's sign-off. (8 minutes)
  - Write a new message for activities with no departures left this season, limit the "Choose Later" message (M9) to when Later works, and update rule B6.2 and its test. (15 minutes)
  - Reword the CAIRN-3 test so all seven pages are opened within a minute, or so the scheduled four-minute background refresh is not counted as a failure. (6 minutes)
- **30 minutes** (counts)
  - Delete the Sunday exception from the alert requirement and its test (CAIRN-16), or keep it, request Silvia's sign-off and correct the "nothing departs" statement in section 9. (10 minutes)
  - Write a message for when no departures remain and Later is off, limit the "Choose Later" message to when Later works, and update rule B6.2 with a test. (15 minutes)
  - Reword the CAIRN-3 test so the pages are opened within a shorter time, such as three minutes, or so the scheduled four-minute background refresh is not counted. (5 minutes)
- **31 minutes**
  - In CAIRN-16, delete the Sunday-maintenance exception and reword its test so failures trigger the alert at any hour, which makes section 9's "nothing departs" statement true. (8 minutes)
  - Add a message for when no departures remain this season and Later is off, limit M9 to when Later works, and update the rule (B6.2) that names these messages. (15 minutes)
  - Reword the CAIRN-3 test to open all seven pages within a shorter window, such as three minutes after a fresh call, or to allow the four-minute background refresh. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The spec switches off the failure alert during Sunday maintenance, yet says nothing departs from the company's platform standard. The standard has no such exception, so this needs Silvia Rahman's sign-off before building starts, or should be removed. *(reasoning or advice)*
2. When an activity has no departures left at the end of its season, the page tells guests to "Choose Later to see more", but the Later button is switched off by then. A separate message is needed for that case. *(wording)*
3. One test allows at most one new call to the booking system in five minutes, but the spec also orders a refresh every four minutes. Correctly built software would sometimes fail, so the test needs a shorter window or must allow for the refresh. *(does not work)*

The verdict: A thorough, well-organized specification that developers and testers can work from, with accurate counts, browser figures and redirects. Three spots need fixing: an undeclared exception to company standards, a message pointing guests to a disabled button, and a test that correct software can fail.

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
| What it does best | Every numbered requirement has its own pass test, backed by worked answers from the real activity list and sample booking data. | Every numbered requirement has a concrete pass test beside it, backed by worked-out expected results from the real activity list and sample data. | Every requirement is numbered to the wireframe parts and paired with a concrete test, backed by worked expected results from the real sample data. |
| What holds it back | It mutes failure alerts during Sunday maintenance while claiming no departure from the platform standard, so a needed sign-off could be missed. | It claims full compliance with the platform standard while muting Sunday failure alerts, and one test and one end-of-season message contradict its own rules. | It silences failure alerts during Sunday maintenance while claiming no departure from the platform standard, so Silvia's sign-off would be missed. |
| Why this grade | It covers everything the developers asked for, gives testers checkable answers, and opens with a page Larry can follow. The three confirmed mistakes are real but each is a one-line fix that would not stop planning. | Developers and testers could start from this on Monday. It answers everything Vernon listed, spots gaps in the source files and writes all the messages. The confirmed mistakes are small, each fixable in a line or two. | Developers and testers could start from this on Monday. It covers everything Vernon listed, settles gaps in the notes openly and gives checkable answers. The three confirmed mistakes are each fixed by changing a line or two. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers everything Vernon asked for, with numbered, testable rules and worked test answers. The confirmed faults are small, stop neither planning nor building, and can be settled in normal sprint questions well before the June launch.
- **45 minutes** (counts). It covers everything Vernon asked for, clearly and testably, and planning could start from it. But the launch steps would open an empty page, one everyday case has no rule, and a needed sign-off is wrongly ruled out.
  - Add to the launch plan how and when the 40 activity pages, with text and photos, get onto the live site, so the Finder does not open empty. (25 minutes)
  - State what happens when a guest picks today after a walk-up activity's last start time, so it drops out instead of showing with no time. (10 minutes)
  - Correct the claim that nothing departs from company standards, and ask Silvia to approve silencing the failure alert during Sunday maintenance, or remove that exception. (10 minutes)
- **55 minutes**. The specification is thorough, clear and testable, and planning can rely on nearly all of it. A few short corrections are needed because the launch steps would open an empty page and one everyday case is undefined.
  - Add to the launch plan how and when the 40 activity pages, with text and photos, get onto the live site, and check they are published before opening. (30 minutes)
  - State what happens when a guest picks today after a walk-up activity's last start time, so it leaves the list, and add a test for it. (15 minutes)
  - Correct the claim that nothing departs from company standards, and ask Silvia to approve silencing the failure alert during Sunday maintenance, or remove that exception. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The launch plan never says how the 40 activity pages, with their text and photos, get onto the live site. An activity shows only if its page is published there, so following the steps as written opens an empty Finder. *(missing)*
2. If a guest picks today after a walk-up activity's last start time, the rules keep it in the list but leave it no time to show. It should drop out, as booked activities do, or have stated wording. *(reasoning or advice)*
3. The table gives 16 calls a minute to the booking system as the most the site will send. That is a five-minute average; a busy minute could pass the 50-call cap. The claim that about 18 lodges would fit is unsafe too. *(reasoning or advice)*
4. The document says nothing departs from the company's platform standard, so no sign-off is needed. But it switches off the failure alert during Sunday maintenance, which the standard does not allow for. Silvia should be asked to approve that. *(fact or figure)*

Slips that would do no harm:

1. One test allows a single new call to the booking system in five minutes, but another rule refreshes the same data every four minutes. A correct build could occasionally fail; the test window should be under four minutes. *(does not work)*

The verdict: A thorough, well-organized specification with testable requirements and accurate counts, browser figures and sample results. Before building, it needs a step for getting activity pages onto the live site, a rule for finished walk-ups, honest peak-call figures and one sign-off request.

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
| What it does best | Every numbered requirement has its own pass test, backed by worked answers for filters, list order and all 19 sample departures. | Every numbered requirement has a concrete pass test beside it, backed by worked answers from the real activity list and Cairn sample data. | Nearly every numbered requirement has a concrete pass test, with counts and expected results drawn from the supplied activity list and sample data. |
| What holds it back | The launch steps never say how the 40 activity pages reach the live site, and the peak booking-system call figure is really an average. | The launch steps never say how the 40 activity pages get onto the live site, and one departure from platform standards is wrongly denied. | The launch steps never say how the 40 activity pages reach the live site, so following them literally opens an empty Finder. |
| Why this grade | Developers and testers could start from it Monday. It answers every item asked, writes all the messages and flags open questions honestly. The launch gap and call-rate slip are real but fixable with a few lines before June. | Developers and testers could plan Monday's sprint from it. It covers everything Vernon listed, writes all the messages and flags open questions. The launch, walk-up and call-limit gaps are real but fixable with short edits before building finishes. | Developers and testers could start from this on Monday. It answers everything asked, settles gaps openly and words every message. The launch gap, call-limit figure and missed sign-off are real but fixable with short edits before June. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Filter counts (lodge, type, difficulty, age, duration and the combined ones) recomputed from Larry's 40 Live rows: all match A2 to A7 and Appendix B.1
- Appendix A names, addresses, booking channel and 12 weight limits compared with the inventory by script: no differences
- Appendix B.2 sort order worked out across MST and MDT with A to Z ties: correct
- Appendix B.3 and B.4 (19 sample departures at 6:30 AM Utah time, June 12) traced through table 6.1: correct
- Browser, iOS version and screen-width shares recomputed from GA4: correct, and the support levels follow the standard
- Requirement numbers counted: 151, all unique. Page count is 34 in LibreOffice. 12 judgment calls, as the message says
- All 11 old addresses have a redirect. Dates and weekdays, 1,236 views an hour and the 73-character title all check out
- Checkout link and return-address encoding checked against the Cairn guide: correct
- Call-rate table arithmetic: averages are right, but they are presented as a maximum
- Launch order traced against INFO-1 and the environments table: no step puts the activity pages into production
- Date-filter rules tested for walk-ups after today's last start time: the rules conflict
- Page images reviewed: layout readable, no overlaps, contents page numbers match

Inspector 2:

- Recounted every filter count in sections 4 and B.1 from Larry's list (40 Live rows): all correct, including the combined filters
- Rebuilt the B.2 soonest-departure order, with Utah and Arizona times compared as real moments: first 12 and last five are correct
- Worked all 19 sample departures through table 6.1 at 6:30 AM Utah time: B.3 and B.4 are correct
- Recalculated browser, iOS version and screen width shares from the GA4 export: shares and support levels are correct
- Checked the Cairn call budget (16 a minute, 124 a minute, about 18 lodges), the 13 blocks of 14 days and the 1,236 views an hour: correct
- Compared component names, server versions, limits and alert rules with EWP-STD-014: match, except the failure alert in CAIRN-16
- Compared parts A1 to A19, B1 to B15 and C1 to C11 with the wireframes: all covered
- Checked the 11 old addresses, the 40 new addresses, weight limits, walk-up times and dates: correct
- Counted requirements: 151 as claimed, no duplicate numbers; 12 judgment calls as claimed
- Rendered the document: 34 pages, contents page numbers match, nothing overlapping or cut off
- Read the rules against each other for edge cases and followed the launch steps in order: found the problems listed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Browser support, from sessions summed by browser and OS pair over 486,320. Full (2% or more): Safari iOS 39.65%, Chrome Android 16.84%, Chrome Windows 15.28%, Safari macOS 7.96%, Edge Windows 6.38%, Chrome macOS 4.14%, Safari in-app iOS 3.06%. Basic (0.5% to under 2%): Samsung Internet Android 1.70%, Chrome iOS 1.46%, Firefox Windows 1.16%, Android Webview 0.98%, Chrome on Chrome OS 0.61%. All others are under 0.5% and have no support level. Versions: current and previous major.
   - The work **agrees**
2. Oldest iOS covered is iOS 17: 11,580 sessions is 2.38% of all sessions, above the 2% rule. iOS 26 and 18 are the current and previous versions. iOS 16 is 0.89% and is out.
   - The work **agrees**
3. Content at launch: 40 Live activities of 43 listed (PAR-T02 retired, WAL-T02 and CDB-T01 back in 2027) at six properties. Seven types, four difficulty levels. By channel: 29 online, 4 phone only (KEN-R02, VRM-W03, VRM-R01, PAR-W04), 7 walk-up. Four have no photo and use the lodge default. Longest live title is 58 characters.
   - The work **agrees**
4. Availability wording: OPEN or LIMITED with 5 or more seats is 'Available'; 1 to 4 seats is 'Only N left'; FULL is 'Sold out'; HOLD is 'On hold for weather'; past bookingCutoffAt is 'Call to book'; WALKUP is 'No reservation needed'; season not started is 'Opens [date]'; nothing in 14 days in season is 'See dates'. CANCELLED cannot be booked. LIMITED alone must not trigger the few-seats label (PAR-W01 with 9 of 48 seats shows Available).
   - The work **agrees**
5. Cairn is called only from Drupal on the server, with the key in the X-Cairn-Key header from the vault, through an /api/ endpoint of our own. Departures are cached 5 minutes and activities 60 minutes in Redis; timeout is 3 seconds or less. Limits: 60 requests a minute, one property per departures request, 14 days per range. An all-lodge view therefore takes 6 departure requests when nothing is cached. Keeping the full 180 days warm is 13 blocks x 6 properties = 78 requests per 5 minutes, about 16 a minute, which fits.
   - The work **agrees**
6. April 9 decisions replace March 26: no price filter, and Load more by 12 in place of numbered pages of 10. With all 40 activities the list shows 12, 24, 36, then 40. Choices within a filter combine as OR and separate filters as AND. Durations of exactly 120 and 240 minutes fall in '2 to 4 hours'. The large screen updates at once; small and medium apply on Show results.
   - The work **agrees**
7. Times show in property local time with the zone: MST at the four Arizona lodges, MDT in summer at Paria Landing and Cedar Basin. Soonest-departure sort compares actual moments, so 8:00 AM MDT comes before 7:30 AM MST.
   - The work **agrees**
8. All 11 old addresses on the Old pages sheet get a one-hop 301: the landing page to /activities, the three lodge pages and six lodge PDFs to /activities filtered by that lodge, and the night sky PDF to /activities filtered to Night sky. Parts missing from Pinyon 4.2, chiefly the seven-day picker (B6) and departure row (B7), are named as new components with states and keyboard behavior.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/21707-write-the-activities-finder-website/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/21707-specify-a-nurserys-online-trade-ordering/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
