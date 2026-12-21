# Write the Activities Finder website specification

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 21707 of [Web and Digital Interface Designers](../../../jobs/15-computing-and-math/15-1255.00-web-and-digital-interface-designers/README.md)

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1255.00-web-and-digital-interface-designers/21707-everyday-write-the-activities-finder-website/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Write the build specification for a resort website's new activity search and booking pages, using approved wireframes, meeting notes, a booking system guide, traffic data and company web standards. |
|:---|:---|
| Employer (invented) | High Plateau Parks & Resorts, Flagstaff, AZ |
| To hand over | Website specification (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: 25 minutes, 25 minutes, 28 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [activities-finder-specification.docx](output/activities-finder-specification.docx) · Word document, 2.0 MB

activities-finder-specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="activities-finder-specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="activities-finder-specification.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Marisol, the Activities Finder specification is ready: one Word document, 35 pages, with 275 numbered requirements. Page 1 is the plain summary for Larry. After that it follows Vernon's list, with Joshua's five drawings included and all the on-screen messages written. At the back I added the 40 activity addresses and worked examples for Olga's team.
>
> **Answers I need**
>
> None of these stops Monday's planning. Section 1.2 has the full list, with what gets built if nobody answers.
>
> 1. **Who writes the page text?** Larry's list has short summaries, but no long descriptions or photo descriptions for the 40 activities. The cancellation policy wording is missing too. All of it is due by the May 22 content freeze, and nobody is assigned.
> 2. **Can the code go live, switched off, by May 6?** The staging site is overwritten from the live site every Sunday, so anything editors type there during testing would be lost. Vernon and Silvia should settle this on Monday.
> 3. **Can testers try the trip to Cairn checkout and back?** Samir's guide gives no test checkout address. For now, the plan is one real check on launch morning.
> 4. **Is there a date for the Milky Way Photo Workshop photo?** The other three missing photos have shoots booked.
>
> **Choices to check**
>
> Neither meeting covered some points, so I decided them. Those requirements are marked "Set here", and section 1.3 lists the main ones. These are the ones you or Larry may want to change:
>
> - **Season over:** the card stays in the list and says "Season ended" with the date.
> - **Tax:** the booking box says prices do not include tax, because Cairn's prices don't.
> - **Private boats:** they never say "Only 1 left", because Cairn counts boats there, not seats.
> - **Children's ages:** the age a guest enters is never sent to Google Analytics.
>
> I checked the page layout in LibreOffice, not Word. If a page number in the contents looks off, right-click the contents and choose Update Field.
>
> The file is `output/activities-finder-specification.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The document covers everything asked for and can be built and tested from. But one card rule overrides a meeting decision, affecting seven activities on launch day, and two others clash when a guest picks a later date.
  - Make activities whose season has not started show "Opens" and the date, as the April 9 meeting decided, and correct the related rules and the list of choices. (20 minutes)
  - State that the "Opens" and "See dates" card rules apply only when no date is picked, so they stop clashing with the rule for a picked date. (5 minutes)
- **25 minutes** (counts). The specification is thorough, clear and covers everything asked. But one card rule overturns a meeting decision, giving seven wrong cards on launch day, and two rules clash when guests pick later dates. Both are quick text fixes.
  - Make activities whose season has not started always show "Opens" and the date, as the April 9 meeting decided, and correct the related rules and the claim that no meeting covered it. (20 minutes)
  - State that the "Opens" and "See dates" card rules apply only when the guest has not picked a date, so they stop contradicting the picked-date rule. (5 minutes)
- **28 minutes**. It covers everything asked for, in numbered requirements that can be tested. But one card rule reverses a meeting decision, so seven activities would be wrong at launch, and two related rules conflict. Both are quick wording fixes.
  - Make activities whose season hasn't started show "Opens" and the date even within 14 days, as the April 9 meeting decided, and correct the note saying no meeting covered it. (20 minutes)
  - State that the "Opens" and "See dates" card rules apply only when the guest has not picked a date, so they stop contradicting the picked-date rule. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Activities opening within 14 days show their first departure instead of "Opens [date]", and the document says no meeting covered this. The April 9 meeting decided they say "Opens" and the date. Seven activities would be wrong on launch day. *(fact or figure)*
2. Two card rules say to show "Opens July 1" or "See dates" when nothing runs in the next 14 days. Another says a picked date shows that day's times. For dates further ahead they conflict; the first two should apply only with no date picked. *(reasoning or advice)*

Slips that would do no harm:

1. An example says opening all seven Paria Landing pages within 5 minutes makes one call to the booking system. A background job calls every 4 minutes, so two can occur, and a test based on the example could fail a correct build. *(reasoning or advice)*
2. The sample reply for the boat cruise's departures on June 12 leaves out the 12:30 PM sailing and the other six days, without saying it is shortened. The booking system's sample data has three sailings that day. *(missing)*
3. The analytics section says four of the listed events answer Benjamin's four questions. It takes five, because pressing Book and pressing Call are recorded as separate events. *(fact or figure)*

The verdict: A thorough, numbered, testable specification that covers everything asked, with accurate counts, browser levels, redirects and worked examples. Its main faults are in the card rules: one overrides a meeting decision while calling it undecided, and two conflict for dates over 14 days ahead.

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
| What it does best | Numbered, sourced, testable requirements cover everything Vernon asked for, with finished message wording and worked examples QA can check the build against. | Every wireframe part, data field, outage case and message becomes a numbered, sourced, testable rule, with worked examples QA can check against. | Turns scattered notes, wireframes and guides into numbered, sourced, testable requirements, with ready-to-use message wording and a careful plan for booking-system failures. |
| What holds it back | It changes the agreed "Opens [date]" rule for activities starting within 14 days and wrongly says no meeting covered it. | Cards for activities opening within 14 days skip the agreed "Opens [date]" wording, and two card rules conflict when a later date is picked. | It overrides the April 9 "Opens [date]" decision for activities opening within 14 days and wrongly says no meeting covered it. |
| Why this grade | Developers and testers could start from this on Monday. It misreads one meeting decision and leaves one card rule ambiguous, but the first is openly listed as a choice and both are quick fixes. Most professionals would deliver less. | It covers everything Vernon listed, in rules developers can build and testers can check, plus a clear front page for Larry. The "Opens" mistake is real, but it is listed openly as a choice and quickly corrected. | Developers and testers could start from this on Monday. It answers every item Vernon listed, in far more usable detail than usual. The "Opens" mistake is real, but it is listed openly as a choice and quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the inventory: 40 live activities. Counts by lodge, type, difficulty, age and duration in B.1 and REL-02 all match, as do 12 weight limits, 7 walk-ups and 4 missing photos.
- Simulated the soonest-departure sort for June 10, 4:00 PM Arizona time, with Easy and Moderate picked: 31 results, and the first 12 match B.2 and the wireframes.
- Traced Samir's sample departures against the badge, cutoff and sort rules: every row in B.3 and B.4 is right.
- Recalculated GA4 shares by browser and operating system pair: all 12 rows, the levels, the iOS 17 and 16 shares and the width split are right.
- Checked Cairn call arithmetic (1.6, 16 and 99 a minute; 13 blocks), the 14-day range, checkout parameters, URL encoding and response codes against the API guide: right.
- Checked dates and weekdays, launch window, staging refreshes, the 180-day example, 1,236 views an hour and the 1,930 call target: right.
- Compared the requirements with both meetings' decisions and the platform standards: April 9 decisions are followed where the two meetings disagree.
- Checked all 11 old addresses, activity addresses, title lengths (73 characters for the one exception) and summary lengths: right.
- Rendered all 35 pages: contents page numbers match, all five wireframe sheets are present, and nothing is cut off or overlapping.
- Checked Vernon's eight requested topics, numbered requirements, message wording and a front page for Larry: all present.

Inspector 2:

- Recounted the inventory by code: 40 live activities, per-lodge counts, 7 walk-ups, 4 phone-only, 12 weight limits, 4 missing photos. All match.
- Recomputed every filter count in B.1 (lodge, type, difficulty, age, duration). All match.
- Recomputed the browser/OS shares, support levels, iOS version shares and width shares from GA4. All match.
- Worked through B.2 (first 12 cards, with MST/MDT ordering and ties) against the inventory and sheets 1 and 2. Correct.
- Worked through the B.3 and B.4 tables against the Cairn sample departures, cutoffs and statuses. Correct.
- Checked call-rate arithmetic (1.6, 16 and 99 a minute), the 13 blocks, the 180-day date, 1,236 views an hour and the 1,930 calls. Correct.
- Checked all 11 old addresses and their redirect targets, release weekdays and Sunday refresh dates. Correct.
- Checked server stack, security, performance, accessibility, SEO and analytics rules against EWP-STD-014. No conflict found.
- Checked the checkout link parameters, encoding, response codes and API limits against the Cairn guide. Correct.
- Compared the card-state rules with the April 9 decisions and with the part-by-part rules. Two problems found, listed below.
- Rendered all 35 pages: contents page numbers are right, all five wireframes are present and readable, nothing overlaps.
- Checked title and description lengths, including the 73-character Vermilion Cliffs title. Correct.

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
   - The work **differs, and the work is wrong**: Activities opening within 14 days show a departure, not "Opens". Its private-boat exception to "Only N left" is sound.
5. Cairn is called only from Drupal on the server, with the key in the X-Cairn-Key header from the vault, through an /api/ endpoint of our own. Departures are cached 5 minutes and activities 60 minutes in Redis; timeout is 3 seconds or less. Limits: 60 requests a minute, one property per departures request, 14 days per range. An all-lodge view therefore takes 6 departure requests when nothing is cached. Keeping the full 180 days warm is 13 blocks x 6 properties = 78 requests per 5 minutes, about 16 a minute, which fits.
   - The work **agrees**
6. April 9 decisions replace March 26: no price filter, and Load more by 12 in place of numbered pages of 10. With all 40 activities the list shows 12, 24, 36, then 40. Choices within a filter combine as OR and separate filters as AND. Durations of exactly 120 and 240 minutes fall in '2 to 4 hours'. The large screen updates at once; small and medium apply on Show results.
   - The work **agrees**
7. Times show in property local time with the zone: MST at the four Arizona lodges, MDT in summer at Paria Landing and Cedar Basin. Soonest-departure sort compares actual moments, so 8:00 AM MDT comes before 7:30 AM MST.
   - The work **agrees**
8. All 11 old addresses on the Old pages sheet get a one-hop 301: the landing page to /activities, the three lodge pages and six lodge PDFs to /activities filtered by that lodge, and the night sky PDF to /activities filtered to Night sky. Parts missing from Pinyon 4.2, chiefly the seven-day picker (B6) and departure row (B7), are named as new components with states and keyboard behavior.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
